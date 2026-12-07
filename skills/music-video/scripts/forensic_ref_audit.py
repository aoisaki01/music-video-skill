#!/usr/bin/env python3
"""
Pre-Build Forensic Reference Video Auditor for AE 2024 Music Videos & Mograph Edits.
Extracts all frames, contact sheets, 1-frame-per-frame transition strips around detected
cuts/motion peaks, and frame-by-frame motion energy / optical-flow / luminance telemetry.

Usage:
  python forensic_ref_audit.py --ref path/to/ref.mp4 --out path/to/ref_dir
"""
import argparse, math, os
import cv2
import numpy as np
from PIL import Image, ImageDraw


def save_grid(frames, indices, fps, out_path, cols=6, thumb_w=260):
    if not indices:
        return
    h0, w0 = frames[0].shape[:2]
    thumb_h = max(60, int(thumb_w * h0 / w0))
    rows = math.ceil(len(indices) / cols)
    pad, hdr = 6, 20
    sheet = Image.new("RGB", (cols * (thumb_w + pad) + pad, rows * (thumb_h + hdr + pad) + pad), (16, 16, 20))
    dr = ImageDraw.Draw(sheet)
    for k, fi in enumerate(indices):
        r, c = divmod(k, cols)
        x = pad + c * (thumb_w + pad)
        y = pad + r * (thumb_h + hdr + pad)
        im = Image.fromarray(cv2.cvtColor(frames[fi], cv2.COLOR_BGR2RGB)).resize((thumb_w, thumb_h), Image.Resampling.LANCZOS)
        sheet.paste(im, (x, y + hdr))
        dr.text((x + 4, y + 3), f"f{fi:03d} ({fi / fps:.2f}s)", fill=(242, 242, 246))
    sheet.save(out_path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ref", required=True, help="Path to reference video")
    ap.add_argument("--out", required=True, help="Output directory for frames, sheets, and telemetry")
    ap.add_argument("--max-sheets-frames", type=int, default=72, help="Approx frames across overview contact sheets")
    args = ap.parse_args()

    os.makedirs(args.out, exist_ok=True)
    frames_dir = os.path.join(args.out, "frames")
    os.makedirs(frames_dir, exist_ok=True)

    cap = cv2.VideoCapture(args.ref)
    if not cap.isOpened():
        raise SystemExit(f"Could not open video: {args.ref}")
    fps = cap.get(cv2.CAP_PROP_FPS) or 24.0
    frames = []
    idx = 0
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        frames.append(fr)
        cv2.imwrite(os.path.join(frames_dir, f"f_{idx:04d}.png"), fr)
        idx += 1
    cap.release()
    n = len(frames)
    h, w = frames[0].shape[:2]
    print(f"Extracted {n} frames ({w}x{h} @ {fps:.3f}fps, {n / fps:.3f}s) -> {frames_dir}")

    # Frame-by-frame motion energy, optical-flow phase correlation, and luminance telemetry
    grays = [cv2.cvtColor(f, cv2.COLOR_BGR2GRAY) for f in frames]
    telemetry_lines = [f"# Forensic Motion Telemetry: {w}x{h} @ {fps:.3f}fps, {n} frames ({n/fps:.3f}s)\n"]
    diffs = []
    for i in range(1, n):
        d = float(np.mean(np.abs(grays[i].astype(np.float32) - grays[i - 1].astype(np.float32))))
        luma = float(np.mean(grays[i]))
        (dx, dy), _ = cv2.phaseCorrelate(grays[i - 1].astype(np.float32), grays[i].astype(np.float32))
        diffs.append((i, d, luma, dx, dy))
        telemetry_lines.append(f"f{i:03d} ({i/fps:6.3f}s): luma={luma:5.1f} diff={d:5.1f} shift=({dx:+6.1f},{dy:+6.1f})\n")

    telem_path = os.path.join(args.out, "motion_telemetry.txt")
    with open(telem_path, "w", encoding="utf-8") as f:
        f.writelines(telemetry_lines)
    print("Wrote", telem_path)

    # Overview contact sheets (24 frames per sheet)
    step = max(1, math.ceil(n / args.max_sheets_frames))
    sampled = list(range(0, n, step))
    if sampled[-1] != n - 1:
        sampled.append(n - 1)
    for s_idx in range(0, len(sampled), 24):
        out_p = os.path.join(args.out, f"contact_sheet_{s_idx // 24 + 1}.png")
        save_grid(frames, sampled[s_idx : s_idx + 24], fps, out_p, cols=6, thumb_w=270)
        print("Wrote", out_p)

    # Detect non-overlapping top transition/motion spike clusters and save 1-frame-per-frame strips
    ranked = sorted(diffs, key=lambda x: x[1], reverse=True)
    peaks = []
    for fi, d, luma, dx, dy in ranked:
        if all(abs(fi - p) >= 18 for p in peaks):
            peaks.append(fi)
        if len(peaks) >= 6:
            break
    peaks.sort()
    print("Top detected transition/motion peaks:", [(p, round(p / fps, 3)) for p in peaks])
    for k, p in enumerate(peaks):
        lo = max(0, p - 7)
        hi = min(n - 1, p + 8)
        out_p = os.path.join(args.out, f"strip_peak_{k + 1}_f{p:03d}.png")
        save_grid(frames, list(range(lo, hi + 1)), fps, out_p, cols=8, thumb_w=210)
        print("Wrote", out_p)


if __name__ == "__main__":
    main()
