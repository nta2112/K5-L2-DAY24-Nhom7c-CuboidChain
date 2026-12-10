"""Audit lead (VietAnh): gom nhat ky cac phan viec va sinh bang cho member_report.

Hai lenh:

  merge   Gop nhieu file nhat ky (moi phan viec / moi nguoi mot file) thanh
          ket-qua/audit_log_r<N>.csv, kiem du cot, ma loi, muc, nguon loi va
          bo dong trung lap.
  report  Doc audit_log_r1.csv + schedule.csv, in ra Bang 1 (ma loi x tac gia)
          va Bang 2 (loi bi bo lot x nguoi kiem) dang Markdown, cung cach dem
          voi scripts/audit_report.py, kem mat do loi tren 10 hop neu co snapshot.

Vi du:
  python ket-qua/gom_audit.py merge ket-qua/audit_log_r1.csv local/audit_L2.csv local/audit_L3.csv --round 1 --out ket-qua/audit_log_r1.csv
  python ket-qua/gom_audit.py report ket-qua/audit_log_r1.csv --schedule ket-qua/schedule.csv --snapshots ket-qua/snapshots --round 1
"""

import argparse
import csv
from collections import Counter, defaultdict
from pathlib import Path

COLS_R1 = ["round", "lat", "frame", "box_id", "class", "tac_gia", "nguoi_kiem", "luot",
           "ma_loi", "muc", "da_sua", "nguon_loi", "ghi_chu"]
COLS_R2 = COLS_R1 + ["co_bi_script_co"]
CODES = [f"E{i}" for i in range(1, 9)]
MUC = {"nhe", "chinh", "nang"}
NGUON = {"T", "K1", "PL"}


def read_csv(path):
    with Path(path).open(newline="", encoding="utf-8-sig") as fh:
        return list(csv.DictReader(fh))


def validate(row, where, rnd):
    errs = []
    cols = COLS_R2 if rnd == 2 else COLS_R1
    for c in cols:
        if c == "box_id" and row.get("ma_loi") == "E5":
            continue  # E5 (thieu vat) co the khong co box_id
        if not (row.get(c) or "").strip():
            errs.append(f"{where}: thieu cot '{c}'")
    if row.get("ma_loi") and row["ma_loi"] not in CODES:
        errs.append(f"{where}: ma_loi '{row['ma_loi']}' khong thuoc E1-E8")
    if row.get("muc") and row["muc"] not in MUC:
        errs.append(f"{where}: muc '{row['muc']}' phai la nhe/chinh/nang")
    if row.get("nguon_loi") and row["nguon_loi"] not in NGUON:
        errs.append(f"{where}: nguon_loi '{row['nguon_loi']}' phai la T/K1/PL")
    if row.get("luot") and row["luot"] not in {"2", "3"}:
        errs.append(f"{where}: luot '{row['luot']}' phai la 2 (K1) hoac 3 (K2)")
    if row.get("luot") == "2" and row.get("nguon_loi") == "K1":
        errs.append(f"{where}: luot 2 khong the co nguon_loi=K1")
    if row.get("round") and row["round"] != str(rnd):
        errs.append(f"{where}: round={row['round']} khac --round {rnd}")
    return errs


def cmd_merge(args):
    cols = COLS_R2 if args.round == 2 else COLS_R1
    seen, out, errs = set(), [], []
    for path in args.inputs:
        for i, row in enumerate(read_csv(path), start=2):
            row = {c: (row.get(c) or "").strip() for c in cols}
            if not any(row.values()):
                continue
            errs += validate(row, f"{path}:{i}", args.round)
            key = tuple(row[c] for c in cols if c != "ghi_chu")
            if key in seen:
                continue
            seen.add(key)
            out.append(row)
    if errs:
        print("\n".join(errs))
        if not args.force:
            raise SystemExit(f"{len(errs)} loi, chua ghi file. Sua roi chay lai (hoac --force).")
    out.sort(key=lambda r: (r["lat"], int(r["luot"] or 0), r["frame"], r["box_id"]))
    with Path(args.out).open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(out)
    by_lat = Counter(r["lat"] for r in out)
    print(f"Da ghi {len(out)} dong vao {args.out}: " + ", ".join(f"{k}={v}" for k, v in sorted(by_lat.items())))


def box_counts(snap_dir, rnd, schedule):
    """So hop trong snapshot _T cua moi phan viec (mau so cho 'loi / 10 hop')."""
    res = {}
    if not snap_dir:
        return res
    for lat in schedule:
        p = Path(snap_dir) / f"r{rnd}_{lat}_T.csv"
        if p.exists():
            res[lat] = len(read_csv(p))
    return res


def md_table(header, rows):
    lines = ["| " + " | ".join(header) + " |", "| " + " | ".join("---" for _ in header) + " |"]
    lines += ["| " + " | ".join(str(x) for x in r) + " |" for r in rows]
    return "\n".join(lines)


def cmd_report(args):
    audit = read_csv(args.audit)
    sched = {r["lat"]: r for r in read_csv(args.schedule)}
    boxes = box_counts(args.snapshots, args.round, sched)

    # Bang 1: loi do tac gia gay ra (nguon_loi = T), dem mot lan moi hop/ma loi
    by_author = defaultdict(Counter)
    # Bang 2: loi K2 (luot 3) moi bat duoc ma K1 da bo lot (nguon T hoac PL)
    missed = defaultdict(Counter)
    caused = Counter()  # loi do K1 gay them (nguon_loi = K1)
    a_keys, m_keys = set(), set()
    for r in audit:
        lat = r["lat"]
        if lat not in sched:
            raise SystemExit(f"Phan viec {lat} khong co trong lich {args.schedule}")
        key = (r["round"], lat, r["frame"], r["box_id"], r["ma_loi"], r["nguon_loi"])
        has_id = bool(r["box_id"].strip())
        if r["nguon_loi"] == "T" and (not has_id or key not in a_keys):
            by_author[sched[lat]["T"]][r["ma_loi"]] += 1
            a_keys.add(key) if has_id else None
        if r["luot"] == "3" and r["nguon_loi"] in {"T", "PL"} and (not has_id or key not in m_keys):
            missed[sched[lat]["K1"]][r["ma_loi"]] += 1
            m_keys.add(key) if has_id else None
        if r["nguon_loi"] == "K1":
            caused[sched[lat]["K1"]] += 1

    people = [sched[l]["T"] for l in sorted(sched)]
    rows1 = []
    for p in people:
        lat = next(l for l in sched if sched[l]["T"] == p)
        c = by_author[p]
        tot = sum(c.values())
        dens = f"{tot * 10 / boxes[lat]:.2f}" if boxes.get(lat) else "chua co snapshot"
        rows1.append([f"{p} ({lat})"] + [c[e] for e in CODES] + [tot, boxes.get(lat, "-"), dens])
    rows2 = []
    for p in people:
        lat = next(l for l in sched if sched[l]["K1"] == p)
        c = missed[p]
        rows2.append([f"{p} (K1 {lat})"] + [c[e] for e in CODES] + [sum(c.values()), caused[p]])

    lats_in_log = Counter(r["lat"] for r in audit)
    print(f"Nguon: {Path(args.audit).name} ({len(audit)} dong; theo phan viec: "
          + ", ".join(f"{k}={v}" for k, v in sorted(lats_in_log.items())) + ")\n")
    print("## Bang 1 - Ma loi x tac gia (nguon_loi = T)\n")
    print(md_table(["Tac gia"] + CODES + ["Tong", "So hop _T", "Loi / 10 hop"], rows1))
    print("\n## Bang 2 - Loi bi bo lot x nguoi kiem (K1 bo, K2 moi bat)\n")
    print(md_table(["Nguoi kiem"] + CODES + ["Tong bo lot", "Gay them"], rows2))
    missing = [l for l in sorted(sched) if l not in lats_in_log]
    if missing:
        print(f"\nCANH BAO: nhat ky chua co dong nao cua {', '.join(missing)}.")
    mism = [r for r in audit if r["luot"] == "2" and r["nguoi_kiem"] != sched[r["lat"]]["K1"]]
    if mism:
        print(f"CANH BAO: {len(mism)} dong luot 2 co nguoi_kiem khac K1 trong lich "
              f"(vd {mism[0]['lat']} {mism[0]['frame']} #{mism[0]['box_id']}: "
              f"{mism[0]['nguoi_kiem']} != {sched[mism[0]['lat']]['K1']}).")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("merge")
    m.add_argument("inputs", nargs="+")
    m.add_argument("--round", type=int, choices=[1, 2], required=True)
    m.add_argument("--out", required=True)
    m.add_argument("--force", action="store_true")
    r = sub.add_parser("report")
    r.add_argument("audit")
    r.add_argument("--schedule", required=True)
    r.add_argument("--snapshots")
    r.add_argument("--round", type=int, choices=[1, 2], default=1)
    args = ap.parse_args()
    cmd_merge(args) if args.cmd == "merge" else cmd_report(args)


if __name__ == "__main__":
    main()
