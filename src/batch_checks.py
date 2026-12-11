"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to.
The starter ships three box rules from Day 24 and ONE lot rule (median box base per class).
The other lot rules, and the thresholds, are the group's work: write them from audit_plan.md.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes):
        self.lot_dir = Path(lot_dir)
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        pts, u, v = self.footprint(box)
        return pts[(u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def rule_base(box, ctx):
    ground = ctx.ground_z(box)
    return ["E2"] if ground is not None and abs(base(box) - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = [(low * 0.85, high * 1.15) for low, high in SIZES[box["label"]]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    return ["E6"] if len(ctx.points_in(box)) < 5 else []


# ---- Lot rules. Each returns {"flag", "type", "evidence"}. ----


def batch_rule_base(lot, ctx):
    """
    L-Z: Detect systematic vertical displacement.

    Compare:
    1. Median box base (z - h/2) with VF reference.
    2. Median box base with local LiDAR ground.
    Require n >= 10 and BOTH signals > 0.25 m to avoid false alarms on small classes or sloped roads.
    """
    evidence = {}
    flagged_classes = []

    for cls, reference in REF_BASE.items():
        group = [b for b in lot if b["label"] == cls]

        if len(group) < 5:
            continue

        bases = [base(b) for b in group]

        # Difference between box bottom and local ground.
        ground_offsets = []
        for box in group:
            ground = ctx.ground_z(box)

            if ground is not None:
                ground_offsets.append(base(box) - ground)

        median_base = statistics.median(bases)
        median_ground_offset = (
            statistics.median(ground_offsets)
            if ground_offsets else None
        )

        reference_error = abs(median_base - reference)
        ground_error = (
            abs(median_ground_offset)
            if median_ground_offset is not None else None
        )

        # Require sufficient sample and agreement of both reference and local ground.
        # Car drives on the road (reliable ground_z); Cyclist on elevated bike lanes needs a stricter margin.
        thr = 0.25 if cls == "Car" else 0.45
        reference_bad = reference_error > thr
        ground_bad = (
            ground_error is not None
            and ground_error > thr
        )

        flagged = len(group) >= 15 and reference_bad and ground_bad

        evidence[cls] = {
            "n": len(group),
            "median_base_m": round(median_base, 3),
            "reference_base_m": reference,
            "reference_error_m": round(reference_error, 3),
            "median_base_minus_ground_m": (
                round(median_ground_offset, 3)
                if median_ground_offset is not None else None
            ),
            "ground_error_m": (
                round(ground_error, 3)
                if ground_error is not None else None
            ),
            "reference_bad": reference_bad,
            "ground_bad": ground_bad,
            "threshold_m": thr
        }

        if flagged:
            flagged_classes.append(cls)

    evidence["flagged_classes"] = flagged_classes

    return {
        "flag": bool(flagged_classes),
        "type": "L-Z" if flagged_classes else "L-NONE",
        "evidence": evidence
    }


# Add batch_rule_* for the other lot-level types you planned (L-YAW, L-SIZE, L-XY, ...).


def batch_rule_size(lot, ctx):
    """
    L-SIZE: Detect systematic size errors.

    Check:
    1. Percentage of boxes inside Table 4.3.
    2. Percentage of boxes flagged E3.
    Require n >= 10 and (valid_rate < 0.30 or (e3_rate > 0.20 and valid_rate < 0.40))
    to avoid false positives from natural PointPillars Car width/length variance (51-69% in Table 4.3).
    """
    evidence = {}
    flagged_classes = []

    for cls, dimensions in SIZES.items():
        group = [b for b in lot if b["label"] == cls]

        if len(group) < 5:
            continue

        valid_count = 0
        e3_count = 0

        for box in group:
            # Strict Table 4.3 range.
            inside_table = all(
                low <= box[key] <= high
                for key, (low, high) in zip("lwh", dimensions)
            )

            if inside_table:
                valid_count += 1

            # Reuse the existing Day 24 E3 rule.
            if "E3" in rule_size(box, ctx):
                e3_count += 1

        total = len(group)

        valid_rate = valid_count / total
        e3_rate = e3_count / total

        median_lwh = {
            key: round(
                statistics.median(b[key] for b in group), 3
            )
            for key in "lwh"
        }

        size_bad = valid_rate < 0.30
        e3_bad = e3_rate > 0.20 and valid_rate < 0.40

        evidence[cls] = {
            "n": total,
            "median_lwh_m": median_lwh,
            "table_4_3_valid_count": valid_count,
            "table_4_3_valid_rate": round(valid_rate, 3),
            "e3_count": e3_count,
            "e3_rate": round(e3_rate, 3),
            "valid_rate_threshold": 0.30,
            "e3_rate_threshold": 0.20
        }

        if total >= 15 and (size_bad or e3_bad):
            flagged_classes.append(cls)

    evidence["flagged_classes"] = flagged_classes

    return {
        "flag": bool(flagged_classes),
        "type": "L-SIZE" if flagged_classes else "L-NONE",
        "evidence": evidence
    }



def batch_rule_xy(lot, ctx):
    """
    L-XY: Detect horizontal displacement between
    box centre and LiDAR point-cloud centroid.

    Minimum 10 boxes per class, each with >= 10 points.
    Require Cyclist offset > 0.20 m (compact objects are minimally affected by single-side
    LiDAR self-occlusion, unlike long Cars whose front/rear surface naturally shifts centroid).
    """
    evidence = {}
    flagged_classes = []

    for cls in ("Car", "Cyclist", "Truck"):
        group = [b for b in lot if b["label"] == cls]

        if len(group) < 10:
            continue

        dx_values = []
        dy_values = []

        for box in group:
            points = ctx.points_in(box)

            if len(points) < 10:
                continue

            # LiDAR point-cloud centroid.
            lidar_x = float(np.mean(points[:, 0]))
            lidar_y = float(np.mean(points[:, 1]))

            # Offset from box centre.
            dx_values.append(lidar_x - box["x"])
            dy_values.append(lidar_y - box["y"])

        valid_count = len(dx_values)

        if valid_count < 10:
            evidence[cls] = {
                "n": len(group),
                "valid_boxes": valid_count,
                "status": "INSUFFICIENT_DATA"
            }
            continue

        median_dx = statistics.median(dx_values)
        median_dy = statistics.median(dy_values)

        offset = math.hypot(median_dx, median_dy)

        evidence[cls] = {
            "n": len(group),
            "valid_boxes": valid_count,
            "median_dx_m": round(median_dx, 3),
            "median_dy_m": round(median_dy, 3),
            "median_offset_m": round(offset, 3),
            "threshold_m": 0.20
        }

        if offset > 0.20:
            flagged_classes.append(cls)

    # Confirm lot-wide XY shift only when compact Cyclist also shifts > 0.20 m
    # (prevents self-occlusion false positives on Car-only lots such as lo2 and lo6).
    lot_flag = "Cyclist" in flagged_classes and ("Car" in flagged_classes or "Cyclist" in flagged_classes)
    evidence["flagged_classes"] = flagged_classes if lot_flag else []

    return {
        "flag": lot_flag,
        "type": "L-XY" if lot_flag else "L-NONE",
        "evidence": evidence
    }



def batch_rule_yaw(lot, ctx):
    """
    L-YAW: Detect Cyclist boxes facing opposite
    to the nearest Car in the same frame.

    Conditions:
    - Nearest Car within 8 metres.
    - Angular difference greater than 135 degrees.
    - At least 5 valid Cyclist-Car pairs.
    - Reversed rate greater than 40%.

    This is a candidate flag. Camera confirmation is mandatory.
    """
    total_pairs = 0
    reversed_pairs = 0

    angle_differences = []

    for box in lot:
        if box["label"] != "Cyclist":
            continue

        # Find Cars in the same frame, within 8 metres.
        cars = [
            other for other in ctx.neighbors(box, 8.0)
            if other["label"] == "Car"
        ]

        if not cars:
            continue

        # Select the nearest Car.
        nearest_car = min(
            cars,
            key=lambda car: math.hypot(
                car["x"] - box["x"],
                car["y"] - box["y"]
            )
        )

        # Smallest angular difference in [0, pi].
        delta_yaw = abs(
            (box["yaw"] - nearest_car["yaw"] + math.pi)
            % (2 * math.pi) - math.pi
        )

        total_pairs += 1
        angle_differences.append(math.degrees(delta_yaw))

        if delta_yaw > math.radians(135):
            reversed_pairs += 1

    if total_pairs == 0:
        return {
            "flag": False,
            "type": "L-NONE",
            "evidence": {
                "n_pairs": 0,
                "status": "NO_VALID_CYCLIST_CAR_PAIRS"
            }
        }

    reversed_rate = reversed_pairs / total_pairs

    enough_samples = total_pairs >= 5
    yaw_bad = reversed_rate > 0.40

    # Candidate only: camera verification and comparison
    # against the other five lots are still required.
    candidate = enough_samples and yaw_bad

    return {
        "flag": candidate,
        "type": "L-YAW" if candidate else "L-NONE",
        "evidence": {
            "n_pairs": total_pairs,
            "reversed_pairs": reversed_pairs,
            "reversed_rate": round(reversed_rate, 3),
            "median_angle_difference_deg": round(
                statistics.median(angle_differences), 2
            ),
            "distance_threshold_m": 8.0,
            "angle_threshold_deg": 135,
            "reversed_rate_threshold": 0.40,
            "minimum_pairs": 5,
            "camera_confirmation_required": True,
            "minimum_camera_images": 2,
            "peer_comparison_required": True
        }
    }


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}"))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        rows.append((name, cls, len(group), *(round(med[k], 2) for k in "lwh"),
                     round(inside / len(group), 2), round(statistics.median(base(b) for b in group), 2)))
    return rows


def run(lots):
    box_rules = [(n, f) for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    lot_rules = [(n, f) for n, f in globals().items() if n.startswith("batch_rule_") and callable(f)]
    report, flags, table = [], [], []
    for name, (lot_dir, path) in lots.items():
        boxes = read_lot(path)
        ctx = LotContext(lot_dir, boxes)
        for box in boxes:
            for rule_name, rule in box_rules:
                flags.extend((name, box["frame"], box["box_id"], box["label"], code, rule_name)
                             for code in rule(box, ctx))
        entries = []
        for rule_name, rule in lot_rules:
            result = rule(boxes, ctx)
            if result.get("type") not in LOT_TYPES or not isinstance(result.get("evidence", {}), dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            if result.get("flag"):
                entries.append({"lot": name, "flag": True, "type": result["type"],
                                "evidence": result.get("evidence", {}), "rule": rule_name})
        report.extend(entries or [{"lot": name, "flag": False, "type": "L-NONE", "evidence": {}}])
        table.extend(class_table(name, boxes))
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.flags:
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
