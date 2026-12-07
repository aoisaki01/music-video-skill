# Proven Music Video & Mograph Style Archetypes

Choose the archetype matching the song or reference video (or blend them across acts inside modular precomps).

---

## Archetype A — Kinetic Typography & OS/UI Mograph Edit (IG Reels / TikTok / Lyric Edit)

**Visual Signature**: Crisp `1080×1080` or `1080×1920 @ 24/30/60fps` Apple/OS-inspired UI worlds (Photos, Home Screen Widgets, Watch Face, Dark Notes, Reminders, Terminal, Spotlight) fused with bold condensed/geometric kinetic lyrics, 3D WebGL hero inserts, circular match-cuts, convex fisheye bulges, and minimalist monochrome outro tags.

- **Asset Pipeline**:
  - Render pixel-exact Retina HTML/CSS/SVG UI plates via headless Chrome CDP (`deviceScaleFactor: 1` on `2x`-sized canvases, e.g., `2400px` Reminders board for `280%` macro camera tours; `1200×1200` separate circular gauges/rings for `400%` dive match-cuts).
  - Export individual per-letter PNG plates on uniform-height canvases so baselines align automatically while each character animates independently (tracking compression, slide-out, stagger pop, upward lift).
  - Render stylized 3D vehicles/objects (e.g. cel-shaded white Mazda RX-7 FD3S) as deterministic 1080p transparent RGBA frame sequences in headless Chrome Three.js WebGL (`MeshBasicMaterial` procedural gradient/reflection textures for dark tinted glass so studio lights never wash windows white!).
- **Motion Grammar**:
  - **Zero dead pauses**: Overlapping `gSilk` / `gOut` Cubic Bezier curves so UI pans glide smoothly every frame.
  - **Physical OS transitions**: App swipe-up reveal (`gIn` Y-slide), circular gauge dive + `+92°` clockwise spin match-cut into round watch face (`Spin + Zoom Radial Blur + Convex Fisheye Reverse=0`), 3D top-hinged badge flip (`Rotate X: -92° → 0°`), convex fisheye impact bulge keeping top toolbars curved inside frame, 1-frame crisp white flash cuts, and exact beat-locked `ADBE Invert` outro cuts.
  - **Crisp UI motion blur**: Keep `shutterAngle: 48–60` on readable macro card tours; apply dreamy `ADBE Gaussian Blur 2` + warm brightness pop (`beatPump`) on vocal drops.

---

## Archetype B — 2.5D Pop-Up Storybook / Illustration Diorama MV

**Visual Signature**: Lush illustrated art brought alive in true physical 3D depth (`1920×1080 @ 30fps`) with sweeping 3D camera yaw/pitch/roll orbits, cardboard bottom-hinged pop-up folds, volumetric 3D light shafts passing *between* planes, and cinema rack-focus.

- **Asset Pipeline**:
  - Extract foreground/midground/hero cutouts using tight polygon masks + `cv2.grabCut` directly on clean frames (never raw temporal frame-diffs that leak rectangular parallax shadows), and audit every cutout over a bright checkerboard before AE build.
  - Extend background and foreground frame canvases wide (`3200×1800` backdrop, `2600×1640` foreground arch) via edge-aware cloning/inpainting so `±15°` 3D camera yaw orbits never show black borders.
  - Paint separate volumetric light shafts and 3-depth floating dust/sparkle overlays (`ADD` blend) placed physically between Z-planes.
- **Motion Grammar**:
  - **Wide physical Z-span (`900–1,200px`)**: Far backdrop `Z = +620` → Rear props `Z = +310` → 3D light shafts `Z = +195` → Mid props `Z = +145` → Hero character `Z = 0` → Foreground framing arch `Z = -260` → Lens bokeh motes `Z = -520`.
  - **Bottom-hinged pop-ups**: Set `anchorPoint` at bottom floor crease (`[w/2, h, 0]`) and unfold via `ADBE Rotate X: -94° → 0°` with gentle overshoot (`easeOutBack`), plus crisp directional `ADBE Drop Shadow`.
  - **Sweeping 3D orbit + rack focus**: Sweep `Rotate Y` across `±10–14°`, `Rotate X` across `±4–6°`, subtle banking `Rotate Z` into turns, and rack `ADBE Gaussian Blur 2` from sharp background (`0 → 4.2px`) onto the emerging hero subject.

---

## Archetype C — Anime / Vocalist Cinematic MV Opening

**Visual Signature**: Ultrawide (`2560×1200` or `1920×1080 @ 24fps`) celestial/atmospheric anime MV intros mixing bold geometric openers, painted sanctuaries/planets, 3D astrolabe/clockwork rings, fine tremor/flicker energy, tapered shape-wipe transitions, and editorial serif/display title lockups (`Cinzel` / `Cormorant Garamond`).

- **Asset Pipeline**:
  - **Zero cheap flat SVG architecture**: Whenever a scene needs painterly sanctuary columns, glowing reflective marble floors, celestial skies, or illustrated backdrops, paint bespoke full-res artwork via the `image-generator` subagent rather than approximating 3D halls with flat SVG rectangles.
  - For organic fluid/ribbon transitions, render tapered closed silhouette plates with subtle `ADBE Turbulent Displace` rather than thick open Bezier strokes (which produce blunt round caps and ugly miter kinks).
  - Give glowing radial rays/orbs spacious canvases (`1800×1800`) and circular radial masks so `CC Radial Fast Blur` never hits straight layer bounds.
- **Motion Grammar**:
  - **Fine high-craft tremor, never goofy pulsing**: Prefer subtle crisp micro-flicker and fine horizontal light flares over heavy rhythmic scaling ("kedat-kedut").
  - **Restrained 16bpc luminescence**: One single subtle master halation pass (`threshold 240–245`, `intensity 0.12–0.16`) paired with rich dark contrast so spotlights, golden spears, butterflies, and serif title cards gleam cleanly without washing out.
