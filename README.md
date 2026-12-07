# Music Video & Kinetic Mograph Edit (Native AE 2024) — Agent Skill

An open **Agent Skill** (`music-video`) for building **100% native, editable 16bpc Adobe After Effects 2024** music videos, anime MV openings, 2.5D pop-up illustration dioramas, and beat-synced kinetic typography / UI mograph edits — enforced by a **mandatory frame-by-frame motion, optical-flow, and consecutive-strip forensic QA gate** so first-shot renders land studio-ready.

---

## Rendered Proofs (100% Native After Effects 2024, 16bpc, 0 Expression Errors)

### 1. Kinetic UI & Typography Mograph Edit (`1080×1080 @ 24fps`, 11.71s)
Modular 6-scene AE 2024 remake study featuring Retina Chrome CDP UI plates, Three.js WebGL cel-shaded 3D Mazda RX-7 FD3S crane-up orbit, exact Newton-Raphson AE Cubic Bezier curves, circular battery-ring → Apple Watch match-cut, convex fisheye bulge (`Reverse=0`), 3D hinged flips, and crisp zero-smear macro Reminders whip-pans.

> **Reference Source**: [Instagram Reel `Df1T5x7R5ge`](https://www.instagram.com/p/Df1T5x7R5ge/) by **[@motion_blend.mb](https://www.instagram.com/motion_blend.mb/)** / **@fxfront7**

<p align="center">
  <a href="./assets/ig_mograph_1080sq24.mp4">
    <img src="./assets/ig_mograph_preview.gif" alt="Native AE 2024 1080x1080 24fps kinetic UI mograph edit animated preview" width="460" />
  </a>
</p>

<p align="center">
  <a href="./assets/ig_mograph_1080sq24.mp4"><strong>▶ Watch Full 1080×1080 24fps MP4 (with Synced Audio, 4.08 MB)</strong></a>
  &nbsp;·&nbsp;
  <a href="https://github.com/aoisaki01/music-video-skill/raw/main/assets/ig_mograph_1080sq24.mp4">⬇ Direct Download MP4</a>
  &nbsp;·&nbsp;
  <a href="https://www.instagram.com/p/Df1T5x7R5ge/">↗ Original Reference</a>
</p>

<details>
<summary><strong>View 26-Pair Reference-vs-Remake Visual QA Sheets</strong></summary>
<p align="center">
  <img src="./assets/ig_mograph_qa_part1.png" alt="Side-by-side Ref vs Remake QA sheet part 1" width="780" />
  <br/><br/>
  <img src="./assets/ig_mograph_qa_part2.png" alt="Side-by-side Ref vs Remake QA sheet part 2" width="780" />
</p>
</details>

### 2. True 2.5D Pop-Up Illustration Diorama (`1920×1080 @ 30fps`, 5.00s)
`1,140px` physical Z-depth stage (`Z = +620` wide backdrop to `Z = -520` foreground bokeh), bottom-hinged cardboard `Rotate X` pop-up unfolds, sweeping `±14°` yaw / `±6°` pitch 3D camera orbit, volumetric 3D light shafts, and cinema rack-focus.

> **Reference Source**: [Genshin Impact — Story Teaser: *"What Still Lies Unwritten"* (`iJkJXR6pV5U`, first 5s)](https://www.youtube.com/watch?v=iJkJXR6pV5U) by **HoYoverse / Genshin Impact**

<p align="center">
  <a href="./assets/genshin_25d_1080p30.mp4">
    <img src="./assets/genshin_25d_preview.gif" alt="Native AE 2024 1080p30 2.5D pop-up diorama animated preview" width="600" />
  </a>
</p>

<p align="center">
  <a href="./assets/genshin_25d_1080p30.mp4"><strong>▶ Watch Full 1920×1080 30fps MP4 (4.54 MB)</strong></a>
  &nbsp;·&nbsp;
  <a href="https://github.com/aoisaki01/music-video-skill/raw/main/assets/genshin_25d_1080p30.mp4">⬇ Direct Download MP4</a>
  &nbsp;·&nbsp;
  <a href="https://www.youtube.com/watch?v=iJkJXR6pV5U">↗ Original Reference</a>
</p>

<details>
<summary><strong>View 12-Frame 2.5D Parallax Proof Sheet</strong></summary>
<p align="center">
  <img src="./assets/genshin_25d_qa_sheet.png" alt="12-frame 2.5D diorama proof sheet" width="780" />
</p>
</details>

---

## What's Inside (`skills/music-video/`)

- **Exact AE Graph Editor Cubic Bezier Motion Engine (`references/ae-bezier-motion-and-vfx.md`)**
  - Pure ES3 6-step Newton-Raphson `cubicBez` solver (`gWhip`, `gSilk`, `gOut`, `gIn`, `gSoft`) eliminating 1-frame power-curve teleports and frozen holds.
  - Unidirectional smooth `beatPump` momentum (zero oscillating earthquake vibration), calibrated scene `shutterAngle`, verified AE 2024 matchNames (`ADBE Glo2`, `ADBE Optics Compensation` convex `Reverse=0`, `ADBE Radial Blur` Spin/Zoom, `ADBE Invert`), anti-overglow 16bpc rules, and parenting-first child transform safety.
- **3 Proven MV Style Blueprints (`references/style-archetypes.md`)**
  - **Archetype A — Kinetic Typography & OS/UI Mograph Edit**: Retina Chrome CDP HTML/CSS/SVG plates with embedded local `@font-face` + Three.js WebGL 3D hero sequences.
  - **Archetype B — 2.5D Pop-Up Storybook / Illustration Diorama**: Polygon + GrabCut cutouts audited over checkerboard, wide edge-safe backdrops, bottom-hinged `Rotate X` unfolds, sweeping 3D camera orbits, and rack-focus.
  - **Archetype C — Anime / Vocalist Cinematic MV Opening**: Bespoke painterly backdrops (`image-generator`), 3D astrolabe/clockwork rings, tapered silhouette transitions, and restrained 16bpc luminescence.
- **Mandatory 3-Gate Forensic Motion & Visual QA Protocol (`references/forensic-qa-and-motion-audit.md`)**
  - **Gate 1 (`scripts/forensic_ref_audit.py`)**: Extracts contact sheets, 1-frame-per-frame transition strips, zoomed hero text crops, AND frame-by-frame motion energy / optical-flow `(dx, dy)` / luminance telemetry *before* writing AE code.
  - **Gate 2**: Visual checkerboard audit of every plate, cutout, and 3D sequence *before* running AE build.
  - **Gate 3 (`scripts/verify_remake_motion.py`)**: Generates 24–30 pair Ref-vs-Remake QA sheets, 16-frame **consecutive** motion comparison strips, and quantitative `stiff_frames` / `overshake_jump_frames` checks *before* delivering to the user.
- **Clean Headless AE 2024 Runner (`scripts/run_batch_ops.jsx`)**: Builds fresh blank `.aep` projects cleanly without polluting the user's open AE session and scans `0` expression errors automatically.

---

## Install as an Agent Skill

### Option 1: Via `skills` CLI (Antigravity, Claude Code, Codex, Cursor, etc.)
```bash
npx skills add aoisaki01/music-video-skill
```

### Option 2: Manual Install
Clone this repo and copy `skills/music-video` into your agent skills folder:
```bash
git clone https://github.com/aoisaki01/music-video-skill.git
# Example for Antigravity on Windows:
# Copy skills/music-video -> %USERPROFILE%\.gemini\config\skills\music-video
```

---

## Prerequisites

- **Adobe After Effects 2024** with [**ae-mcp**](https://github.com/aoisaki01/ae-mcp) (headless `cliClient.js` or live CEP Bridge on `127.0.0.1:49152`)
- **Node.js 20+** and **Google Chrome / Chromium** (Retina HTML/CSS/SVG plates & WebGL 3D sequences)
- **Python 3.10+** with `opencv-python`, `pillow`, and `numpy` (for `forensic_ref_audit.py` & `verify_remake_motion.py`)
- **FFmpeg, FFprobe & yt-dlp** on `PATH`

---

## Credits & Attribution

Rendered demos in `assets/` are non-commercial technical motion-study proofs demonstrating native AE 2024 skill workflows. All original concept/art/audio rights belong to their respective creators:
- Kinetic UI Mograph Edit reference: [Instagram `Df1T5x7R5ge`](https://www.instagram.com/p/Df1T5x7R5ge/) — `@motion_blend.mb` / `@fxfront7`
- 2.5D Pop-Up Diorama reference: [YouTube `iJkJXR6pV5U`](https://www.youtube.com/watch?v=iJkJXR6pV5U) — *Genshin Impact* (HoYoverse)

---

## License

MIT © [Carlos Susanto (aoisaki01)](https://github.com/aoisaki01)
