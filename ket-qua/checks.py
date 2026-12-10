"""Flag cuboids for review using a local VF point cloud and a snapshot CSV.

Nhom7c (K5-L2), Day 24, Script Lead: An.
3 starter rules (R_DAY, R_SIZE, R_PTS) + 5 custom rules:
  - R_OVERLAP (E6): hai hop chong lan BEV-IoU > 0.30 (hop trung)
  - R_GROUND_GHOST (E6): hop ma trung mat dat (rat it diem noi tren mat duong)
  - R_YAW_PCA (E1): huong yaw lech > 30 do so voi truc chinh cum diem LiDAR
  - R_CENTER_OFFSET (E7): hop lech tam (mot dau trong va diem vat the tran ra ngoai dau kia)
  - R_OCCLUDED (E8): xe bi che khuat lon (>30% chieu dai hoac >65% be rong khong co diem) nhung occluded=0
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}

# Neu Coach cong bo Don A o phut 145 (pham vi 30 m, siet sai so kich thuoc),
# chi can doi MAX_RANGE = 30.0 va SIZE_TOL theo yeu cau.
MAX_RANGE = 50.0
SIZE_TOL = {
    "Car": 0.15,
    "Truck": 0.15,
    "Bus": 0.15,
    "Cyclist": 0.15,
    "Pedestrian": 0.15,
}


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes

    def signed_footprint(self, box):
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return c * dx + s * dy, -s * dx + c * dy

    def footprint(self, box):
        u, v = self.signed_footprint(box)
        return abs(u), abs(v)

    def points_in_box(self, box):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        return self.points[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                           & (abs(z - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def size_range(self, cls):
        tol = SIZE_TOL.get(cls, 0.15)
        return tuple((low * (1.0 - tol), high * (1.0 + tol)) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [other for other in self.boxes if other["id"] != box["id"]
                and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius]


# Geometry helpers for custom rules

def _bev_corners(box):
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    hl, hw = box["l"] / 2.0, box["w"] / 2.0
    # Counter-clockwise corners
    local = ((hl, -hw), (hl, hw), (-hl, hw), (-hl, -hw))
    return [(box["x"] + c * u - s * v, box["y"] + s * u + c * v) for u, v in local]


def _poly_area(poly):
    if len(poly) < 3:
        return 0.0
    area = 0.0
    for i in range(len(poly)):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % len(poly)]
        area += x1 * y2 - x2 * y1
    return abs(area) * 0.5


def _clip_polygon(subject, clip):
    """Sutherland-Hodgman clipping of two CCW convex 2D polygons."""
    output = list(subject)
    for i in range(len(clip)):
        if not output:
            return []
        ax, ay = clip[i]
        bx, by = clip[(i + 1) % len(clip)]
        ex, ey = bx - ax, by - ay

        def inside(p):
            return ex * (p[1] - ay) - ey * (p[0] - ax) >= -1e-9

        def intersect(p1, p2):
            dx, dy = p2[0] - p1[0], p2[1] - p1[1]
            denom = ex * dy - ey * dx
            if abs(denom) < 1e-12:
                return p2
            t = ((p1[0] - ax) * ey - (p1[1] - ay) * ex) / denom
            return (p1[0] + t * dx, p1[1] + t * dy)

        inp = output
        output = []
        s_pt = inp[-1]
        for e_pt in inp:
            if inside(e_pt):
                if not inside(s_pt):
                    output.append(intersect(s_pt, e_pt))
                output.append(e_pt)
            elif inside(s_pt):
                output.append(intersect(s_pt, e_pt))
            s_pt = e_pt
    return output


def bev_iou(box_a, box_b):
    r_sum = 0.5 * (math.hypot(box_a["l"], box_a["w"]) + math.hypot(box_b["l"], box_b["w"]))
    if math.hypot(box_a["x"] - box_b["x"], box_a["y"] - box_b["y"]) >= r_sum:
        return 0.0
    inter = _poly_area(_clip_polygon(_bev_corners(box_a), _bev_corners(box_b)))
    if inter <= 0.0:
        return 0.0
    union = box_a["l"] * box_a["w"] + box_b["l"] * box_b["w"] - inter
    return inter / union if union > 0.0 else 0.0


# Starter rules (3)

def rule_day(box, ctx):
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if ground is not None and abs(bottom - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = ctx.size_range(box["cls"])
    return ["E3"] if any(not low <= box[axis] <= high
                          for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_pts(box, ctx):
    # Few points are a reason to inspect E6, including when a real object is occluded.
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


# Custom rules - Nhom7c (5 rules, tong 8 luat)

def rule_overlap(box, ctx):
    """E6: Hai hop chong lan nhau qua 0.30 BEV-IoU (hop trung tu pre-label/sua nham)."""
    max_search = max(box["l"], box["w"]) + 10.0
    for other in ctx.neighbors(box, max_search):
        if bev_iou(box, other) > 0.30:
            return ["E6"]
    return []


def rule_ground_ghost(box, ctx):
    """E6: Hop co >= 5 diem nhung hau het la diem mat duong (hop ma chup len mat dat)."""
    pts = ctx.points_in_box(box)
    if len(pts) < 5:
        return []
    ground = ctx.ground_z(box)
    if ground is None:
        return []
    above = int(np.count_nonzero(pts[:, 2] > ground + 0.25))
    if above < 3 or (len(pts) >= 12 and (above / len(pts)) < 0.15):
        return ["E6"]
    return []


def rule_yaw_pca(box, ctx):
    """E1: Truc chinh cum diem LiDAR cua xe lech > 30 do so voi huong yaw cua hop."""
    if box["cls"] not in {"Car", "Truck", "Bus"} or box["l"] < box["w"] * 1.4:
        return []
    z_all = ctx.points[:, 2]
    ground = ctx.ground_z(box)
    z_low = (ground + 0.25) if ground is not None else (box["z"] - box["h"] / 2 + 0.25)
    z_high = box["z"] + box["h"] / 2
    valid_z = (z_all > z_low) & (z_all <= z_high)

    # Lay cum diem quanh tam hop trong ban kinh chua tron chieu dai xe (khong cat theo hop dang bi xoay sai)
    dx = ctx.points[:, 0] - box["x"]
    dy = ctx.points[:, 1] - box["y"]
    radius = math.hypot(box["l"] / 2.0, box["w"] / 2.0) + 0.2
    near_mask = valid_z & ((dx * dx + dy * dy) <= radius * radius)

    # Loai diem thuoc hop lan can
    for other in ctx.neighbors(box, radius + max(box["l"], box["w"])):
        ou, ov = ctx.footprint(other)
        oz = abs(z_all - other["z"])
        near_mask &= ~((ou <= other["l"] / 2 + 0.1) & (ov <= other["w"] / 2 + 0.1) & (oz <= other["h"] / 2 + 0.1))

    pts = ctx.points[near_mask]
    if len(pts) < 25:
        return []

    # Dam bao cum diem thuoc ve chinh vat the trong hop (khong phai tuong/hang rao ben canh)
    u, v = ctx.footprint(box)
    in_box_count = int(np.count_nonzero(near_mask & (u <= box["l"] / 2) & (v <= box["w"] / 2)))
    if in_box_count / len(pts) < 0.35:
        return []

    xy = pts[:, :2] - pts[:, :2].mean(axis=0)
    cov = np.cov(xy, rowvar=False)
    eigvals, eigvecs = np.linalg.eigh(cov)
    if eigvals[0] <= 1e-6 or (eigvals[1] / eigvals[0]) < 3.5:
        return []
    axis = eigvecs[:, 1]
    proj = xy @ axis
    span = float(proj.max() - proj.min())
    # Chi bat khi chieu dai cum diem ro rang la than xe (> 1.25*w va <= 1.35*l)
    if not (box["w"] * 1.25 < span <= box["l"] * 1.35):
        return []
    heading = np.array([math.cos(box["yaw"]), math.sin(box["yaw"])])
    cos_ang = min(1.0, abs(float(axis @ heading)))
    angle_deg = math.degrees(math.acos(cos_ang))
    return ["E1"] if angle_deg > 30.0 else []


def rule_center_offset(box, ctx):
    """E7: Tam hop bi lech (mot phia hop rong >= 0.35 m va diem vat the tran ra phia doi dien)."""
    u_all, v_all = ctx.signed_footprint(box)
    z_all = ctx.points[:, 2]
    ground = ctx.ground_z(box)
    z_low = (ground + 0.25) if ground is not None else (box["z"] - box["h"] / 2 + 0.25)
    z_high = box["z"] + box["h"] / 2
    valid_z = (z_all > z_low) & (z_all <= z_high)

    hl, hw = box["l"] / 2.0, box["w"] / 2.0
    in_mask = valid_z & (abs(u_all) <= hl) & (abs(v_all) <= hw)
    if int(np.count_nonzero(in_mask)) < 20:
        return []

    u_in = u_all[in_mask]
    v_in = v_all[in_mask]

    # Loai tru diem thuoc cac hop lan can de tranh bao nham o bai do xe sat nhau
    other_mask = np.zeros(len(ctx.points), dtype=bool)
    for other in ctx.neighbors(box, max(box["l"], box["w"]) + 2.0):
        ou, ov = ctx.footprint(other)
        oz = abs(z_all - other["z"])
        other_mask |= (ou <= other["l"] / 2 + 0.1) & (ov <= other["w"] / 2 + 0.1) & (oz <= other["h"] / 2 + 0.1)

    free_z = valid_z & (~other_mask)

    # Kiem tra lech doc than (truc u): 1 dau trong > 0.35 m va dau kia co >= 15 diem tran ra ngoai [hl, hl+0.8]
    gap_pos_u = hl - float(u_in.max())
    gap_neg_u = float(u_in.min()) - (-hl)
    if gap_neg_u > 0.35:
        spill = int(np.count_nonzero(free_z & (u_all > hl + 0.05) & (u_all <= hl + 0.8) & (abs(v_all) <= hw)))
        if spill >= 15:
            return ["E7"]
    if gap_pos_u > 0.35:
        spill = int(np.count_nonzero(free_z & (u_all < -hl - 0.05) & (u_all >= -hl - 0.8) & (abs(v_all) <= hw)))
        if spill >= 15:
            return ["E7"]

    # Kiem tra lech ngang (truc v): 1 ben trong > 0.35 m va ben kia co >= 15 diem tran ra ngoai [hw, hw+0.7]
    gap_pos_v = hw - float(v_in.max())
    gap_neg_v = float(v_in.min()) - (-hw)
    if gap_neg_v > 0.35:
        spill = int(np.count_nonzero(free_z & (v_all > hw + 0.05) & (v_all <= hw + 0.7) & (abs(u_all) <= hl)))
        if spill >= 15:
            return ["E7"]
    if gap_pos_v > 0.35:
        spill = int(np.count_nonzero(free_z & (v_all < -hw - 0.05) & (v_all >= -hw - 0.7) & (abs(u_all) <= hl)))
        if spill >= 15:
            return ["E7"]

    return []


def rule_occluded(box, ctx):
    """E8: Xe (Car/Truck/Bus) bi che khuat lon tren LiDAR nhung chua bat occluded=1."""
    if box["occluded"] or box["cls"] not in {"Car", "Truck", "Bus"}:
        return []
    u_all, v_all = ctx.signed_footprint(box)
    z_all = ctx.points[:, 2]
    ground = ctx.ground_z(box)
    z_low = (ground + 0.25) if ground is not None else (box["z"] - box["h"] / 2 + 0.25)
    z_high = box["z"] + box["h"] / 2
    hl, hw = box["l"] / 2.0, box["w"] / 2.0
    in_mask = (z_all > z_low) & (z_all <= z_high) & (abs(u_all) <= hl) & (abs(v_all) <= hw)
    n_pts = int(np.count_nonzero(in_mask))
    if not (5 <= n_pts <= 150):
        return []
    u_in, v_in = u_all[in_mask], v_all[in_mask]
    gap_u = max(hl - float(u_in.max()), float(u_in.min()) + hl)
    gap_v = max(hw - float(v_in.max()), float(v_in.min()) + hw)
    if (gap_u / box["l"]) > 0.30 or (gap_v / box["w"]) > 0.65:
        return ["E8"]
    return []


# IO and CLI (tuong thich scripts/script_eval.py va scripts/bev_viz.py)

def load_snapshot(path):
    boxes = {}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path}: thiếu cột snapshot")
        for row in reader:
            f, ident = row["frame"], row["id"]
            key = f, ident
            box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (key in seen or not ident or row["class"] not in SIZES
                    or not all(map(math.isfinite, box.values()))
                    or min(box["l"], box["w"], box["h"]) <= 0
                    or row["occluded"] not in {"0", "1"}):
                raise ValueError(f"{path}:{reader.line_num}: hộp không hợp lệ hoặc trùng ID")
            seen.add(key)
            if math.hypot(box["x"], box["y"]) <= MAX_RANGE:
                boxes.setdefault(f, []).append(dict(box, frame=f, id=ident, cls=row["class"],
                                                    occluded=row["occluded"] == "1"))
    return boxes


def load_points(data_dir, frame):
    match = re.fullmatch(r"s(\d{2})f(\d{2})", frame)
    if match is None:
        raise ValueError(f"Frame không hợp lệ: {frame}")
    seq, idx = match.groups()
    files = sorted((data_dir / f"sequence_{seq}" / "lidar").glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"Không tìm thấy BIN VF cho {frame}")
    path = files[int(idx)]
    if not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: kích thước BIN không hợp lệ")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def compare_flags(flags, boxes, audit):
    """Quick check on one snapshot. Only meaningful when the audit errors still exist in it;
    on a K2 snapshot they were already fixed, so recall would be near zero by construction."""
    comparable = {(box["frame"], box["id"]) for frame in boxes.values() for box in frame}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {"khop": hits, "audit_so_duoc": len(observed), "audit_ngoai_mau": len(keys - observed),
            "co_duy_nhat": len(raised), "recall": hits / len(observed) if observed else None,
            "precision": hits / len(raised) if raised else None}


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(("frame", "box_id", "ma_loi", "luat"))
    writer.writerows(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--audit", type=Path,
                        help="Chỉ để thử nhanh trên MỘT snapshot chưa sửa. Recall/precision cho báo cáo: "
                             "dùng scripts/script_eval.py (chạy trên snapshot T và K1, không phải K2)")
    parser.add_argument("--out", type=Path, help="Ghi cờ CSV UTF-8 trực tiếp vào tệp")
    args = parser.parse_args()
    rules = [(f"R_{name[5:].upper()}", rule) for name, rule in globals().items()
             if name.startswith("rule_") and callable(rule)]
    try:
        boxes = load_snapshot(args.snapshot)
        flags = []
        for frame, rows in boxes.items():
            ctx = Context(load_points(args.data_vf, frame), rows)
            for box in rows:
                for label, rule in rules:
                    flags.extend((frame, box["id"], code, label) for code in rule(box, ctx))
        summary = {"cuboid": sum(map(len, boxes.values())), "co": len(flags)}
        if args.audit:
            summary.update(compare_flags(flags, boxes, args.audit))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
