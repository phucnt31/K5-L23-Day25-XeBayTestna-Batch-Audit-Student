"""P5 · T1 helper: chạy 3 lệnh `prelabel.py cost` rồi điền bảng vào ket-qua/prelabel_report.md.

Dùng (ở gốc repo Day 25, venv đã bật):
    python src/p5_t1_table.py --frame sSSfII
Cần sẵn: local/t1_pre.csv, local/t1_final.csv, local/day24_v1.csv.
Chỉ điền ô còn trống; chạy lại không ghi đè dòng đã có số (thêm --force để ghi đè).
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "ket-qua" / "prelabel_report.md"
PAIRS = [
    ("pre-label → bản bạn sửa", "local/t1_pre.csv", "local/t1_final.csv"),
    ("pre-label → Day 24 v1", "local/t1_pre.csv", "local/day24_v1.csv"),
    ("bản bạn sửa → Day 24 v1", "local/t1_final.csv", "local/day24_v1.csv"),
]


def cost(a, b, frame):
    for f in (a, b):
        if not (ROOT / f).is_file():
            sys.exit(f"Thiếu {f}")
    out = subprocess.run([sys.executable, "scripts/prelabel.py", "cost", a, b, "--frame", frame],
                         cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    if out.returncode:
        sys.exit(out.stderr or out.stdout)
    return json.loads(out.stdout)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frame", required=True, help="frame Day 24, dạng sSSfII")
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()
    if not re.fullmatch(r"s\d{2}f\d{2}", args.frame):
        sys.exit("--frame phải có dạng sSSfII, ví dụ s01f02")
    text = REPORT.read_text(encoding="utf-8")
    results = []
    for label, a, b in PAIRS:
        r = cost(a, b, args.frame)
        results.append((label, r))
        row = f"| {label} | {r['kept']} | {r['edited']} | {r['deleted']} | {r['added']} | {r['chi_phi_sua']} |"
        pat = re.compile(r"^\| " + re.escape(label) + r" \|.*$", re.M)
        cur = pat.search(text)
        if cur and (args.force or set(cur.group(0).replace(label, "")) <= set("| \r")):
            text = pat.sub(row, text, count=1)
        print(row)
        print("   ", json.dumps(r, ensure_ascii=False))
    text = text.replace("<sSSfII>", args.frame)
    r = results[0][1]
    if r["final"] and "tiết kiệm được: <…>" in text:
        text = text.replace("tiết kiệm được: <…>",
                            f"tiết kiệm được: {r['final']} − {r['chi_phi_sua']} = "
                            f"{round(r['final'] - r['chi_phi_sua'], 2)} đơn vị công ({r['tiet_kiem']:.0%}) "
                            f"trên {r['final']} box cuối")
    REPORT.write_text(text, encoding="utf-8", newline="")
    print(f"Đã cập nhật {REPORT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
