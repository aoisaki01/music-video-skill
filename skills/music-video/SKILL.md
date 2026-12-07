---
name: music-video
description: >-
  Native Adobe After Effects 2024 (16bpc) music videos, anime MV openings, 2.5D pop-up
  illustration dioramas, and beat-synced kinetic typography / UI mograph edits (TikTok, IG
  Reels, YouTube MV style) via headless AE MCP or live CEP Bridge. Use when creating or
  remaking a music video, lyric edit, anime MV intro, 2.5D parallax diorama, or kinetic
  mograph edit from a reference video or song — enforces a mandatory frame-by-frame motion,
  optical-flow, and consecutive-strip forensic QA gate before delivering to the user.
---

# Music Video & Kinetic Mograph Edit (Native AE 2024)

Produce studio-grade, 100% native, editable **Adobe After Effects 2024** (`16bpc`, `0` expression errors) music videos, anime MV openings, 2.5D pop-up dioramas, and kinetic UI/typography mograph edits.

This skill exists to ship **first-shot studio parity** — diagnosing every curve, transition, effect, cutout, and timing offset **before** handing off a render so the user never has to coach through multiple revision rounds.

## Core Craft Laws

- **True AE Graph Editor curves, zero power-curve dead zones**: Drive every camera move and transition with exact Newton-Raphson **Cubic Beziers** (`gWhip`, `gSilk`, `gOut`, `gIn`, `gSoft`) — never high-exponent symmetric power curves (`u^4.8`) that freeze for 4 frames and teleport in 1.
- **Unidirectional momentum, zero oscillating earthquake shake**: Create beat weight with smooth one-way `beatPump` pulses (fast rise + long velvety exponential settle) and continuous purposeful drift. Avoid sinusoidal back-and-forth vibration (`sin(dt * 30)`) or seasick circular wobble unless the reference explicitly vibrates.
- **Real 2.5D depth & expressive 3D camera**: Separate foreground, midground, and extended backdrop planes across generous Z-depth (`400–1,140px+`), drive real `Cam_Rig` Position + `Rotate Y / X / Z` orbits, and pad edge canvases wide so orbits never expose black corners.
- **Controlled 16bpc optics, zero overglow**: Work in `16bpc`, calibrate `ADBE Glo2` threshold on `0..255` (`234–245`) with a single whisper glow pass (never stacked per-layer + master glows), match reference motion-blur crispness (low `shutterAngle: 45–60` on clean UI whips, higher `120–190` on cinematic sweeps), and use `ADBE Optics Compensation` with `Reverse = 0` for convex fisheye bulges that keep edge UI curved and visible.
- **Fresh project hygiene**: Build remakes and new MVs in a clean headless AE session via `run_batch_ops.jsx` so the user's open AE project is never polluted, and save to both `C:/Users/Carlos/Documents/<name>.aep` and the workspace backup.

## Disclosed References & Scripts

Read only what the current stage requires:
- Exact ES3 Cubic Bezier math, verified AE 2024 effect matchNames, 3D camera rig, parenting-first rule, and headless runner gotchas → [ae-bezier-motion-and-vfx.md](./references/ae-bezier-motion-and-vfx.md)
- Three proven MV style blueprints (Kinetic UI/Type + WebGL 3D, 2.5D Pop-Up Diorama, Anime MV Opening) → [style-archetypes.md](./references/style-archetypes.md)
- Mandatory Pre-Build, Pre-AE, and Pre-Delivery Forensic Motion & Visual QA Checklist → [forensic-qa-and-motion-audit.md](./references/forensic-qa-and-motion-audit.md)
- Pre-build reference extractor (contact sheets, hero crops, 1-frame transition strips, optical-flow & luma telemetry) → [forensic_ref_audit.py](./scripts/forensic_ref_audit.py)
- Pre-delivery verification harness (26-pair Ref-vs-Remake QA sheets, consecutive frame motion strips, stiff/jump metrics) → [verify_remake_motion.py](./scripts/verify_remake_motion.py)
- Clean 35-line headless AE 2024 batch executor (`$ref:N` resolution + automatic `ae_expression_scan_errors`) → [run_batch_ops.jsx](./scripts/run_batch_ops.jsx)

## 6-Stage Production Workflow (With Mandatory Forensic Gates)

### Stage 1 — Forensic Reference & Beat Extraction (Before Writing Code)
1. Download or locate the reference video/audio (`yt-dlp` → `ref/ref.mp4`) and extract `48kHz` stereo WAV (`assets/ref_audio.wav`). Probe exact `width×height`, `fps`, `nb_frames`, and `duration` via `ffprobe`.
2. Run [forensic_ref_audit.py](./scripts/forensic_ref_audit.py) on `ref/ref.mp4` to generate:
   - Full-clip contact sheets (`~4–6 fps`),
   - **1-frame-per-frame transition strips** around every detected cut/motion spike,
   - Full-resolution zoomed hero crops of small text, icons, widgets, and credits,
   - **Frame-by-frame motion energy (`diff`), optical-flow `(dx, dy)` velocity curves, and luminance spikes (`luma`)**.
3. Read ALL generated contact sheets, hero crops, and transition strips via `read_file`. Classify the exact archetype (see [style-archetypes.md](./references/style-archetypes.md)) and document:
   - Exact frame index of every cut, word pop, zoom/pan start, peak velocity frame, and hold decay tail,
   - Exact motion blur character per scene (razor-sharp zero-blur UI whip vs soft Gaussian bloom vs radial spin/zoom vs directional blur),
   - Exact typography/fonts, hex palette, and every UI/prop detail.
- **Done when**: Every frame window from `f000` to `fEnd` has measured start/peak/end frame numbers, optical-flow velocity profiles, and an asset manifest.

### Stage 2 — Asset Production & Mandatory Pre-AE Visual Audit
Produce crisp HD/Retina assets suited to the style archetype (never upscale low-res screenshots or use flat SVG substitutes for painterly/3D subjects):
- **UI, Typography & Vector Icons**: Render at 1:1–2.2× Retina resolution via headless Chrome CDP (`Emulation.setDefaultBackgroundColorOverride` alpha 0) using local `@font-face` embedded from `%LOCALAPPDATA%\Microsoft\Windows\Fonts` (e.g. `Coolvetica Rg`, `Impact`, `Roboto`) with generous transparent shadow padding (`+90px` H / `+110px` V). Separate macro-zoomed elements (rings, icons, letters) onto oversized `1200–2400px` plates so `400%` camera dives stay razor-sharp.
- **Stylized 3D Vehicles / Props**: Render deterministic RGBA frame sequences in headless Chrome Three.js WebGL (`--use-gl=angle --use-angle=swiftshader`) matching the exact camera orbit and cel-shading contrast, and verify side-by-side against reference frames.
- **2.5D Illustration Cutouts & Painterly Backdrops**: Use tight polygon masks + `cv2.grabCut` (never raw temporal frame-diffs that leak parallax boxes), pad backdrops wide (`3200×1800` / `2000×2000`) for `±15°` 3D orbits, or generate bespoke painterly plates via `image-generator` where illustrations/environments demand real brushwork.
- **Mandatory Pre-AE Audit**: Build a checkerboard preview sheet (`qa/plates_audit.png`) + side-by-side 3D/cutout comparison (`qa/3d_or_cutout_audit.png`) and inspect BOTH via `read_file`. Fix clipped shadows, faint glass contrast, wrong fonts, or alpha box leaks **before** touching AE.
- **Done when**: Every plate, cutout, and 3D sequence passes visual checkerboard inspection with zero defects.

### Stage 3 — Modular 16bpc Native AE 2024 Build
1. Copy [run_batch_ops.jsx](./scripts/run_batch_ops.jsx) verbatim into the project folder (do not `$.evalFile` AE MCP host files inside it — `runHeadlessJsx` preloads `AEMCP.handlers`).
2. Write `build_<project>.mjs` using the modular Scene Precomp pattern:
   - Call `ae_project_set_settings({ bitsPerChannel: 16 })`.
   - Organize project folders (`01_Comps`, `02_Retina_Plates`, `03_3D_or_Cutouts`, `04_Audio`).
   - Build one dedicated 3D-camera Precomp per distinct scene/shot (each with `Cam_Rig` Null + parented `Cinema_Cam` + calibrated `shutterAngle` + scene-specific optics adjustment layer), then assemble in `00_MAIN_<Name>` with cross-scene physical transitions (swipe-ups, match-cut spins, transparent overlap glides, 1-frame flash cuts, defocus washes), beat markers, and `ref_audio.wav`.
   - **Parenting-First Rule**: Whenever a child layer uses `parentLayerId` (e.g. text on a widget, gauge ring on a card, camera on `Cam_Rig`), call `ae_layer_set_parent_and_matte` **BEFORE** setting local child `position` or attaching parent expressions.
   - Follow every curve, effect matchName, and anti-overglow rule in [ae-bezier-motion-and-vfx.md](./references/ae-bezier-motion-and-vfx.md).
3. Run via `runHeadlessJsx`, verify `expressionScan.totalErrors === 0`, and save `.aep` to `C:/Users/Carlos/Documents/<name>.aep` + workspace backup.
- **Done when**: Fresh `.aep` saves cleanly with `0` expression errors.

### Stage 4 — Render Master MP4
1. Render workspace backup `.aep` via `aerender.exe -project "<backup.aep>" -comp "00_MAIN_<Name>" -RStemplate "Best Settings" -OMtemplate "High Quality" -mfr ON 100 -output "<raw.mov>"`.
2. Encode H.264 High + AAC `48kHz` stereo (`ffmpeg -y -i "<raw.mov>" -c:v libx264 -preset slow -crf 15 -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart "<final.mp4>"`; raise CRF to `18–20` if keeping file `< 20 MB`), delete `.mov`, and verify streams via `ffprobe`.
- **Done when**: `ffprobe` confirms target resolution, exact frame count & FPS, and stereo `48000 Hz` AAC audio.

### Stage 5 — Mandatory Pre-Delivery Forensic Motion & Visual QA Loop (NEVER SKIP!)
**Never deliver the first render to the user without passing this gate.**
1. Run [verify_remake_motion.py](./scripts/verify_remake_motion.py) against `ref/ref.mp4` and `out/<final>.mp4` (or self-audit key frames & motion curves for original non-remake MVs) to produce:
   - **24–30 pair Side-by-Side Frame QA Sheets** covering every hero hold AND every mid-transition frame,
   - **Consecutive Frame-by-Frame Motion Strips** (12–22 consecutive frames) for every major transition, whip-pan, beat flash, bulge, and 3D flip,
   - Quantitative `stiff_frames` and `overshake_jump_frames` motion-energy diff report.
2. Open and visually inspect ALL side-by-side QA sheets AND ALL consecutive motion strips via `read_file` against the ruthless rubric in [forensic-qa-and-motion-audit.md](./references/forensic-qa-and-motion-audit.md).
3. **Iterate silently until spotless**: Fix every defect found (missing parented layers, frozen dead-frames, excessive motion blur smear, timing offsets `>= 2` frames, overglow clipping, edge cropping, weak parallax), rebuild, re-render, and re-inspect the affected strips.
- **Done when**: Every inspected pair & consecutive motion strip matches reference framing, fluidity, blur crispness, and VFX character with zero visual or motion defects.

### Stage 6 — Clean Handoff
Deliver a concise summary with clickable `file:///` links to:
- Final H.264 MP4 (with resolution, FPS, duration, size),
- Brand-new `.aep` in `C:/Users/Carlos/Documents/` + workspace backup,
- Verified side-by-side QA sheets and consecutive motion strips.
