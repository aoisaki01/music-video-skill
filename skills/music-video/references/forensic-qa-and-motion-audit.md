# Mandatory First-Shot Forensic QA & Motion Audit Protocol

**Core rule**: Never deliver a render to the user after checking only a few scattered still frames. Still frames hide frozen cameras, 1-frame power-curve teleports, oscillating sine shake, muddy blur smears, and timing drift. Complete **ALL THREE** forensic gates before handoff.

---

## Gate 1 — Pre-Build Reference Motion & Detail Audit (Before Writing AE Code)

Run `scripts/forensic_ref_audit.py --ref ref/ref.mp4 --out ref/` and inspect ALL generated images with `read_file`:

1. **Full-clip contact sheets (`contact_sheet_*.png`)**: Map every scene cut, color palette shift, and typography beat.
2. **1-frame-per-frame transition strips (`strip_*.png`)**: Inspect every rapid transition (swipes, match-cut spins, fisheye bulges, 3D flips, card whips) at full native frame rate so you see exact entry/peak/settle frame indices.
3. **Full-res hero & zoomed micro-text crops (`hero_fullres_grid.png`)**: Verify every exact string, number, icon, ticker, widget label, and credit line — zero guessed or garbled text.
4. **Optical-flow & motion-energy telemetry (`motion_telemetry.txt`)**: Read the measured frame-to-frame `diff`, `(dx, dy)` phase-correlation shift, and `luma` curves to classify each scene's **exact** motion DNA BEFORE coding:
   - Does the camera keep moving across holds (continuous `gOut` / `gSilk` drift), or hold steady?
   - Does a beat hit use a **dreamy Gaussian bloom + exposure decay** (luma spikes `+50–60` decaying smoothly over 6–8 frames) or a directional whip?
   - Does a rapid UI pan stay **razor-sharp** (zero blur, `shutterAngle <= 60`) or smear?
   - Does an exit ramp accelerate smoothly over 7–11 frames (`gIn`) rather than snapping in 3 frames?

---

## Gate 2 — Pre-AE Asset & Cutout Audit (Before Running AE Builder)

Inspect `qa/plates_audit.png` (over dark/mid checkerboard) and any `qa/3d_vs_ref_audit.png` via `read_file`:

- [ ] **Alpha & shadows**: Zero rectangular clipping around `box-shadow`, glow, or cutout edges.
- [ ] **Typography & contrast**: Exact font weight/width (e.g. `Impact` slab vs skinny condensed; bold watch complications), crisp kerning, legible over final background.
- [ ] **3D / cutout silhouette parity**: Side-by-side comparison of 3D WebGL angles or GrabCut cutouts matches reference silhouette, glass contrast, and camera angle before importing into AE.
- [ ] **Oversized canvas margin**: Any backdrop or card zoomed `> 200%` or rotated `±15–95°` has high-res oversized source pixels (`1200–3200px`) so zero pixelation or black edges occur.

---

## Gate 3 — Pre-Delivery Video Motion & Visual QA Gate (Before Replying to User!)

Run `scripts/verify_remake_motion.py --ref ref/ref.mp4 --remake out/<final>.mp4 --out qa/` and visually inspect **EVERY** output sheet via `read_file`:

### A. 24–30 Pair Side-by-Side Frame QA Sheets (`qa_side_by_side_part*.png`)
Check EVERY hero hold AND EVERY mid-transition frame against these 8 zero-tolerance failure modes:
1. **Missing or shifted child layers**: Verify every parented text/icon/ring appears at exact local coordinates (`parentLayerId` applied BEFORE `setTransform`).
2. **Scale & framing parity**: Hero text, widgets, watch face, and 2×2 grids match reference screen fill (no clipped side letters, no tiny undersized badges).
3. **Transition mid-frame accuracy**: Airplane crosses hero prop on the exact frame; battery ring dives dead-center at `+92°`; watch swirl remains legible (`Spin 10–14`, not `46`); convex fisheye (`Reverse=0`) bends top UI bars without kicking them off-screen; watch exits cleanly without smudging the incoming scene.
4. **Overglow / whiteout check**: Zero clipped-white floors, blown-out widgets, or washed-out highlights.
5. **Edge & bounds check**: Zero black borders during 3D yaw/roll orbits, zero straight mask-box lines on blurs/glows.

### B. Consecutive Frame-by-Frame Motion Strips (`motion_strip_*.png`) & Motion Metrics
Inspect 12–22 **consecutive** frames side-by-side (REF top row vs REMAKE bottom row) on every major transition/whip/flash/flip, plus `stiff_frames` and `overshake_jump_frames`:
- [ ] **Zero frozen dead zones**: Camera and hero subjects visibly progress on every frame where the reference moves (no 4–10 frame JPEG freezes followed by 1-frame teleports).
- [ ] **Zero ugly oscillating shake**: No frame-to-frame back-and-forth bouncing jitter (`sin(dt * 30)`). Beat hits feel smooth, heavy, and unidirectional (`beatPump` + velvety `gOut`).
- [ ] **Motion blur parity**: Clean UI whip tours remain sharp like reference (no heavy `ADBE Motion Blur` smudge over readable icons); flashes match soft dreamy bloom vs sharp directional blur.
- [ ] **Timing lock within `<= 1` frame**: Pan starts, letter pops, flashes, 3D flips, and hard invert cuts land on the exact reference/audio beat frame.

**Self-Correction Rule**: If ANY item in Gate 3 fails, diagnose the exact root cause, fix the script, re-render, and re-inspect the updated QA sheets and consecutive strips **internally** before delivering to the user.
