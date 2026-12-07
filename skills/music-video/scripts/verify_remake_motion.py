#!/usr/bin/env python3
"""
Pre-Delivery Motion & Visual Parity Verification Harness for AE 2024 Music Videos.
Generates:
  1. Side-by-side Ref (LEFT) vs Remake (RIGHT) QA sheets across evenly + peak-sampled frames
  2. Consecutive 16-frame Ref-vs-Remake motion comparison strips around top transition peaks
  3. Quantitative motion-energy report flagging STIFF dead-frames and OVER-SHAKE / JUMP frames

Usage:
  python verify_remake_motion.py --ref ref/ref.mp4 --remake out/final.mp4 --out qa/
"""
import argparse, math, os
import cv2
import numpy as np
from PIL import Image, ImageDraw


def read_frames(path, target_size=360):
    cap = cv2.VideoCapture(path)
    if not cap.isOpened():
        raise SystemExit(f"Could not open video: {path}")
    fps = cap.get(cv2.CAP_PROP_FPS) or 24.0
    raw = []
    small = []
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        raw.append(fr)
        small.append(cv2.resize(fr, (target_size, target_size)))
    cap.release()
    return raw, small, fps


def build_side_by_side(ref_raw, out_raw, indices, fps, out_path, cols=3, tw=270):
    h0, w0 = ref_raw[0].shape[:2]
    th = max(80, int(tw * h0 / w0))
    pair_w = tw * 2 + 4
    pad, hdr = 10, 22
    rows = math.ceil(len(indices) / cols)
    canvas = Image.new("RGB", (cols * (pair_w + pad) + pad, rows * (th + hdr + pad) + pad), (18, 19, 24))
    dr = ImageDraw.Draw(canvas)
    for k, fi in enumerate(indices):
        r, c = divmod(k, cols)
        x = pad + c * (pair_w + pad)
        y = pad + r * (th + hdr + pad)
        r_im = Image.fromarray(cv2.cvtColor(ref_raw[fi], cv2.COLOR_BGR2RGB)).resize((tw, th), Image.Resampling.LANCZOS)
        o_im = Image.fromarray(cv2.cvtColor(out_raw[fi], cv2.COLOR_BGR2RGB)).resize((tw, th), Image.Resampling.LANCZOS)
        canvas.paste(r_im, (x, y + hdr))
        canvas.paste(o_im, (x + tw + 4, y + hdr))
        dr.text((x + 4, y + 4), f"REF f{fi:03d} ({fi / fps:.2f}s)", fill=(255, 220, 120))
        dr.text((x + tw + 8, y + 4), "REMAKE", fill=(120, 245, 175))
    canvas.save(out_path)
    print("Wrote", out_path)


def build_consec_strip(ref_small, out_small, start, end, out_path, tw=180):
    cnt = end - start + 1
    im = Image.new("RGB", (cnt * (tw + 4) + 4, 2 * (tw + 20) + 8), (16, 16, 20))
    dr = ImageDraw.Draw(im)
    for k, fi in enumerate(range(start, end + 1)):
        x = 4 + k * (tw + 4)
        im.paste(Image.fromarray(cv2.cvtColor(ref_small[fi], cv2.COLOR_BGR2RGB)).resize((tw, tw)), (x, 20))
        im.paste(Image.fromarray(cv2.cvtColor(out_small[fi], cv2.COLOR_BGR2RGB)).resize((tw, tw)), (x, tw + 40))
        dr.text((x + 3, 3), f"REF f{fi}", fill=(255, 220, 120))
        dr.text((x + 3, tw + 23), f"OUR f{fi}", fill=(130, 240, 180))
    im.save(out_path)
    print("Wrote", out_path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ref", required=True)
    ap.add_argument("--remake", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--pairs", type=int, default=24, help="Total Ref-vs-Remake comparison frames")
    args = ap.parse_args()

    os.makedirs(args.out, exist_ok=True)
    ref_raw, ref_sm, fps = read_frames(args.ref)
    out_raw, out_sm, _ = read_frames(args.remake)
    n = min(len(ref_raw), len(out_raw))

    # Motion energy diagnostic
    stiff = 0
    jumps = 0
    ref_diffs = []
    report = []
    for i in range(1, n):
        rd = float(np.mean(np.abs(ref_sm[i].astype(np.float32) - ref_sm[i - 1].astype(np.float32))))
        od = float(np.mean(np.abs(out_sm[i].astype(np.float32) - out_sm[i - 1].astype(np.float32))))
        ref_diffs.append((i, rd, od))
        flag = ""
        if rd > 14.0 and od < rd * 0.45:
            stiff += 1
            flag = " <-- STIFF"
        elif od > rd * 1.9 and od > 14.0:
            jumps += 1
            flag = " <-- OVER-SHAKE/JUMP"
        report.append(f"f{i:03d} ({i/fps:5.2f}s): REF={rd:5.1f} | OUR={od:5.1f}{flag}\n")

    rep_path = os.path.join(args.out, "motion_parity_report.txt")
    with open(rep_path, "w", encoding="utf-8") as f:
        f.writelines(report)
    print(f"MOTION_AUDIT: frames={n}, stiff_frames={stiff}, overshake_jump_frames={jumps} -> {rep_path}")

    # Pick strategic comparison frames (evenly spaced + top motion peaks)
    even = [int(round(k * (n - 1) / max(1, args.pairs - 1))) for k in range(args.pairs)]
    half = math.ceil(len(even) / 2)
    build_side_by_side(ref_raw, out_raw, even[:half], fps, os.path.join(args.out, "qa_side_by_side_part1.png"))
    build_side_by_side(ref_raw, out_raw, even[half:], fps, os.path.join(args.out, "qa_side_by_side_part2.png"))

    # Auto-pick top 4 non-overlapping high-motion windows for 16-frame consecutive motion strips
    peaks = []
    for fi, rd, od in sorted(ref_diffs, key=lambda x: x[1], reverse=True):
        if all(abs(fi - p) >= 24 for p in peaks):
            peaks.append(fi)
        if len(peaks) >= 4:
            break
    for k, p in enumerate(sorted(peaks)):
        lo = max(0, p - 6)
        hi = min(n - 1, lo + 15)
        build_consec_strip(ref_sm, out_sm, lo, hi, os.path.join(args.out, f"motion_strip_{k + 1}_f{lo:03d}_f{hi:03d}.png"))


if __name__ == "__main__":
    main()
