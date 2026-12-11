"""Công cụ của P3 (nhật ký): bảng lỗi cho model_defect_report.md, theo dõi ngân sách, nháp phiếu lỗi.

Mọi số đều đọc từ tệp thật của nhóm, không tự điền gì:

    # Bảng class × khoảng cách × lô (mục 2 của model_defect_report.md)
    python src/p3_report.py table data --flags ket-qua/flags.csv --audit ket-qua/audit_log.csv

    # Ngân sách: số lượt đã mở theo lô so với kế hoạch trong audit_plan.md
    python src/p3_report.py budget ket-qua/audit_log.csv --plan lo1=7 lo2=7 lo3=7 lo4=7 lo5=6 lo6=6

    # Nháp phiếu lỗi: gom bằng chứng của một lô + một mã vào ket-qua/tickets/TK-1.md
    python src/p3_report.py ticket data --lot lo4 --code E2 --no 1 --flags ket-qua/flags.csv \
        --audit ket-qua/audit_log.csv --report ket-qua/batch_report.json --fix-log ket-qua/fix_log.csv \
        --out ket-qua/tickets/TK-1.md

box_id trong flags.csv và audit_log.csv là p<n> của pre-label gốc (data/lo<n>/prelabel.json),
nên bảng mặc định đọc pre-label gốc. Các ô <...> còn lại trong phiếu là phần người viết phải tự điền
(điều nhìn thấy trên camera, đề nghị cho đội model).
"""

import argparse
from collections import Counter, defaultdict
import csv
import json
import math
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from batch_checks import SIZES, find_lots, read_lot  # noqa: E402

BANDS = (("< 15 m", 0, 15), ("15–30 m", 15, 30), ("30–50 m", 30, 50.0001))
BOX_CODES = {f"E{i}" for i in range(1, 9)}
LOT_CODES = {"L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE"}


def band(box):
    r = math.hypot(box["x"], box["y"])
    return next(name for name, low, high in BANDS if low <= r < high)


def read_csv(path):
    if not path:
        return []
    with Path(path).open(newline="", encoding="utf-8-sig") as handle:
        return [{k: (v or "").strip() for k, v in row.items()} | {"_line": n}
                for n, row in enumerate(csv.DictReader(handle), 2)]


def load_boxes(data, fixed=None):
    return {name: {(b["frame"], b["box_id"]): b for b in read_lot(path)}
            for name, (_, path) in find_lots(data, fixed).items()}


def cell(bad, total):
    return f"{bad}/{total} ({bad / total:.0%})" if total else "–"


def cmd_table(args):
    lots = load_boxes(args.data, args.fixed)
    flagged = defaultdict(set)   # (lot, class, band) -> {(frame, box_id)}
    for row in read_csv(args.flags):
        box = lots.get(row["lot"], {}).get((row["frame"], row["box_id"]))
        if box:
            flagged[row["lot"], box["label"], band(box)].add((row["frame"], row["box_id"]))
    confirmed = defaultdict(set)
    opened = defaultdict(set)
    for row in read_csv(args.audit):
        box = lots.get(row["lot"], {}).get((row["frame"], row["box_id"]))
        if not box or row.get("opened") != "Y":
            continue
        key = (row["lot"], box["label"], band(box))
        opened[key].add((row["frame"], row["box_id"]))
        if row.get("code") in BOX_CODES:
            confirmed[key].add((row["frame"], row["box_id"]))

    src = "flags.csv" + (" + audit_log.csv" if args.audit else "")
    print(f"| Batch | Class | {' | '.join(n for n, *_ in BANDS)} | Nguồn số |")
    print("|---|---|" + "---:|" * len(BANDS) + "---|")
    for lot, boxes in lots.items():
        total = Counter((b["label"], band(b)) for b in boxes.values())
        for cls in SIZES:
            if not any(total[cls, n] for n, *_ in BANDS):
                continue
            cells = []
            for name, *_ in BANDS:
                text = cell(len(flagged[lot, cls, name]), total[cls, name])
                if opened[lot, cls, name]:
                    text += f"; mở {len(opened[lot, cls, name])}, sai {len(confirmed[lot, cls, name])}"
                cells.append(text)
            print(f"| {lot} | {cls} | {' | '.join(cells)} | {src} |")
    print("\nÔ = box có cờ script / tổng box của nhóm đó (bán kính 50 m); "
          "'mở a, sai b' = số box đã mở trong audit_log.csv và số box xác nhận có mã E.")

    if args.audit:
        codes = Counter((r["lot"], r["code"]) for r in read_csv(args.audit)
                        if r.get("opened") == "Y" and r.get("code") in BOX_CODES)
        if codes:
            print("\n| Batch | Mã | Số box xác nhận khi mở |\n|---|---|---:|")
            for (lot, code), n in sorted(codes.items()):
                print(f"| {lot} | {code} | {n} |")


def cmd_budget(args):
    rows = [r for r in read_csv(args.audit_log) if r.get("opened") == "Y"]
    plan = {}
    for item in args.plan or ():
        lot, _, n = item.partition("=")
        plan[lot] = int(n)
    by_lot = Counter(r["lot"] for r in rows)
    by_who = Counter(r["reviewer"] for r in rows)
    missing = [r["_line"] for r in rows if not r.get("reviewer")]
    print(f"Đã mở {len(rows)}/40, còn {40 - len(rows)}.")
    print("| Lô | Đã mở | Kế hoạch | Lệch |\n|---|---:|---:|---:|")
    for lot in sorted(set(by_lot) | set(plan)):
        p = plan.get(lot)
        diff = "" if p is None else f"{by_lot[lot] - p:+d}"
        print(f"| {lot} | {by_lot[lot]} | {'' if p is None else p} | {diff} |")
    print("Theo người: " + ", ".join(f"{w}={n}" for w, n in sorted(by_who.items())))
    over = [lot for lot in plan if by_lot[lot] > plan[lot]]
    if over:
        print(f"CẦN GHI 'thay đổi <hh:mm>: ...' trong audit_plan.md cho: {', '.join(over)}")
    if missing:
        print(f"Dòng thiếu reviewer: {missing}")
    if len(rows) > 40:
        print(f"VƯỢT NGÂN SÁCH {len(rows) - 40} lượt (mỗi 5 lượt trừ 1 điểm).")


def cmd_ticket(args):
    if args.code not in BOX_CODES | LOT_CODES:
        sys.exit(f"--code phải là E1–E8 hoặc L-*, không phải {args.code}")
    lots = load_boxes(args.data)
    boxes = lots.get(args.lot)
    if boxes is None:
        sys.exit(f"không thấy {args.lot} trong {args.data}")
    flag_rows = [r for r in read_csv(args.flags) if r["lot"] == args.lot and r["code"] == args.code]
    audit = [r for r in read_csv(args.audit) if r["lot"] == args.lot and r.get("opened") == "Y"]
    hit = [r for r in audit if r.get("code") == args.code]
    ok = [r for r in audit if r.get("code") == "OK"]
    fixes = [r for r in read_csv(args.fix_log) if r["lot"] == args.lot]
    report = []
    if args.report:
        report = [e for e in json.loads(Path(args.report).read_text(encoding="utf-8"))
                  if e.get("lot") == args.lot and e.get("flag")]

    keys = {(r["frame"], r["box_id"]) for r in flag_rows + hit} & boxes.keys()
    classes = Counter(boxes[k]["label"] for k in keys)
    examples = list(dict.fromkeys(f"{r['frame']}:{r['box_id']}" for r in hit + flag_rows))[:5]
    evidence = []
    for e in report:
        nums = ", ".join(f"{k}={v}" for k, v in e.get("evidence", {}).items())
        evidence.append(f"batch_report.json: {e['type']} ({e.get('rule', '')}) {nums}")
    if flag_rows:
        evidence.append(f"flags.csv: {len(flag_rows)} box mã {args.code} trên {len(boxes)} box của lô")
    if audit:
        lines = ", ".join(str(r["_line"]) for r in hit) or "không có"
        evidence.append(f"audit_log.csv: mở {len(audit)} box, {len(hit)} xác nhận {args.code} "
                        f"(dòng {lines}), {len(ok)} OK")
    evidence.append("<điều nhìn thấy trên camera / view bên ở frame …, không đính kèm ảnh>")
    done = "; ".join(f"{r['param']}={r['value']} ({r['scope']}, {r['n_boxes']} box, "
                     f"trước {r['before']} → sau {r['after']}, xác minh {r['rechecked']})" for r in fixes)
    level = "nang" if args.code.startswith("L-") and args.code != "L-NONE" else "<nang | chinh | nhe>"

    text = f"""# TK-{args.no} · {args.title or f'{args.code} ở {args.lot}'}

- **Mã:** TK-{args.no}
- **Batch:** {args.lot}
- **Mức:** {level}
- **Trạng thái:** mở
- **Kiểu:** {args.code}
- **Hiện tượng:** {len(flag_rows)} box script gắn {args.code}, {len(hit)}/{len(audit)} box mở xác nhận; class: {', '.join(f'{c} {n}' for c, n in classes.most_common()) or '<…>'}. <một câu mô tả có số>
- **Bằng chứng:** {'; '.join(evidence)}
- **Ví dụ:** {', '.join(examples) or '<frame:p<n>>'}
- **Tác động:** <bao nhiêu box, class nào, ảnh hưởng gì nếu Release>
- **Đề nghị:** <đội model nên sửa gì>
- **Đã làm:** {done or 'chưa sửa trong ' + args.lot + '_fixed.json'}. <còn lại gì>
"""
    if args.out:
        if args.out.exists() and not args.force:
            sys.exit(f"{args.out} đã có, thêm --force để ghi đè")
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text, encoding="utf-8")
        print(f"-> {args.out}", file=sys.stderr)
    else:
        print(text)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)
    t = sub.add_parser("table", help="bảng class × khoảng cách × lô")
    t.add_argument("data", type=Path)
    t.add_argument("--fixed", type=Path, help="đọc lo<n>_fixed.json (box_id phải khớp tệp này)")
    t.add_argument("--flags", type=Path, required=True)
    t.add_argument("--audit", type=Path)
    t.set_defaults(func=cmd_table)
    b = sub.add_parser("budget", help="ngân sách 40 lượt so với kế hoạch")
    b.add_argument("audit_log", type=Path)
    b.add_argument("--plan", nargs="*", help="lo1=7 lo2=7 … theo audit_plan.md")
    b.set_defaults(func=cmd_budget)
    k = sub.add_parser("ticket", help="nháp phiếu lỗi từ số liệu thật")
    k.add_argument("data", type=Path)
    k.add_argument("--lot", required=True)
    k.add_argument("--code", required=True)
    k.add_argument("--no", type=int, required=True)
    k.add_argument("--title")
    k.add_argument("--flags", type=Path)
    k.add_argument("--audit", type=Path)
    k.add_argument("--report", type=Path)
    k.add_argument("--fix-log", type=Path)
    k.add_argument("--out", type=Path)
    k.add_argument("--force", action="store_true")
    k.set_defaults(func=cmd_ticket)
    args = parser.parse_args()
    try:
        args.func(args)
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")


if __name__ == "__main__":
    main()
