# AE 2024 Bezier Motion Engine, Verified MatchNames & Headless Gotchas

Authoritative technical reference for building zero-error, buttery-smooth `16bpc` Adobe After Effects 2024 music videos and kinetic mograph edits.

---

## 1. Exact AE Graph Editor Cubic Bezier Library (Pure ES3)

High-exponent symmetric power functions (`0.5 * (2u)^4.8`) freeze the first/last 30% of short 6–8 frame moves at 24fps and teleport in 1 frame. Use this pure-ES3 6-step Newton-Raphson Cubic Bezier solver to replicate genuine After Effects Speed Graph influence handles:

```js
const EXPR = `
function clamp01(v){ return Math.max(0, Math.min(1, v)); }
function lerp(a, b, u){ return a + (b - a) * u; }

function cubicBez(u, x1, y1, x2, y2){
  u = clamp01(u);
  if (u <= 0) return 0;
  if (u >= 1) return 1;
  var cx = 3 * x1, bx = 3 * (x2 - x1) - cx, ax = 1 - cx - bx;
  var cy = 3 * y1, by = 3 * (y2 - y1) - cy, ay = 1 - cy - by;
  var t = u;
  for (var i = 0; i < 6; i++) {
    var xEst = ((ax * t + bx) * t + cx) * t - u;
    var dx = (3 * ax * t + 2 * bx) * t + cx;
    if (Math.abs(dx) < 1e-5) break;
    t = clamp01(t - xEst / dx);
  }
  return ((ay * t + by) * t + cy) * t;
}
function bez(t, t0, t1, x1, y1, x2, y2){
  return cubicBez((t - t0) / (t1 - t0), x1, y1, x2, y2);
}

// Proven AE Graph Editor Presets:
function gWhip(t, t0, t1){ return bez(t, t0, t1, 0.72, 0.0, 0.18, 1.0); } // snappy whip + long silky glide tail
function gSilk(t, t0, t1){ return bez(t, t0, t1, 0.42, 0.0, 0.22, 1.0); } // zero-stop Easy-Ease continuous tour
function gOut(t, t0, t1) { return bez(t, t0, t1, 0.12, 1.0, 0.24, 1.0); } // instant punch + long velvety decay tail
function gIn(t, t0, t1)  { return bez(t, t0, t1, 0.68, 0.0, 0.90, 0.25); } // smooth exponential ramp-up exit
function gSoft(t, t0, t1){ return bez(t, t0, t1, 0.35, 0.0, 0.35, 1.0); } // fluid symmetrical drift

function bell(t, t0, dur, p){
  var u = (t - t0) / dur;
  if (u <= 0 || u >= 1) return 0;
  return Math.pow(Math.sin(u * Math.PI), p || 1.6);
}

// Unidirectional smooth beat pump (clean push + velvety exponential settle — zero earthquake jitter)
function beatPump(t, t0, riseDur, decayRate){
  var dt = t - t0;
  if (dt <= 0 || dt > 0.95) return 0;
  var rd = riseDur || 0.06;
  var r = clamp01(dt / rd);
  return (r * r * (3 - 2 * r)) * Math.exp(-Math.max(0, dt - rd) * (decayRate || 6.8));
}
`;
```

### Additive Camera Motion Pattern (Zero Piecewise Velocity Kinks)
Build multi-beat camera trajectories by **summing** smooth Bezier deltas onto a base coordinate instead of branching `if (t < t1) ... else if (t < t2) ...`:

```js
var x = 540
  + (42 - 540)   * gOut(t,  tPanStart,  tPanEnd)
  + (180 - 42)   * gSilk(t, tPullStart, tPullEnd)
  + (1820 - 180) * gSilk(t, tWhipStart, tWhipEnd);
```
Every delta guarantees C² smooth acceleration and continuous overlap between consecutive beats — eliminating mechanical dead pauses.

---

## 2. Real 3D Camera Rig & Perspective Compensation

### Rig Setup Order (CRITICAL)
1. Create `Cam_Rig` Null at `[CX, CY, 0]` (`threeDLayer: true`, `anchorPoint: [50, 50, 0]`).
2. Create `Cinema_Cam` (`centerPoint: [CX, CY]`, `zoom: CAM_ZOOM`, `position: [CX, CY, -CAM_ZOOM]`, `anchorPoint: [CX, CY, 0]`).
3. **Parent `Cinema_Cam` to `Cam_Rig` BEFORE attaching any expressions to `Cam_Rig`!** Attaching expressions first bakes the `t=0` offset into the camera permanently.

### Z-Axis Sign & Perspective-Compensated Placement
- Moving `Cam_Rig.Position[2]` to **`+Z` zooms IN** (closer to `Z = 0`); **`-Z` zooms OUT**.
- Keep `Cam_Rig.Position[2] < CAM_ZOOM + nearestLayerZ - 120` so the camera never clips behind foreground layers.
- To place a 2.5D diorama plate at arbitrary depth `Z` so it aligns 1:1 with screen coordinates `(cx, cy)` when the camera is neutral:
  ```js
  const k = (CAM_ZOOM + z) / CAM_ZOOM;
  const x3d = CX + (cx - CX) * k;
  const y3d = CY + (cy - CY) * k;
  const scale3d = 100 * k;
  ```
- **Bottom-hinged cardboard / 3D card fold**: Set `anchorPoint: [width / 2, height, 0]` (or `[width / 2, topEdge, 0]` for top-hinged downward flip like `[NOW]`), position at the crease, and animate `ADBE Rotate X` from `-92° → 0°`.

---

## 3. Verified AE 2024 Native Effect MatchNames & Scales

Always apply effects onto a 2D adjustment layer created with `ae_layer_add_solid({ compId, name, color: "#ffffff", width: W, height: H, duration: DUR, adjustmentLayer: true })` (note: there is NO `ae_layer_add_adjustment` command in AE MCP).

| Effect | MatchName | Verified Parameter MatchNames & Notes |
|---|---|---|
| **Glow** | `ADBE Glo2` | `-0002` Threshold (**ALWAYS `0..255` even in 16bpc** — `92% = 235`, `95% = 242`!), `-0003` Radius (`24–48`), `-0004` Intensity (`0.12–0.38`) |
| **Optics Compensation** | `ADBE Optics Compensation` | `-0001` Field Of View (`0..90`), `-0002` Reverse Lens Distortion (**`0` = convex barrel fisheye bulge** keeping top/edge UI curved inside frame; **`1` = concave pincushion stretch**) |
| **Radial Blur** | `ADBE Radial Blur` | `-0001` Amount (`0..60`), `-0003` Type (**`1` = Spin**, **`2` = Zoom**), `-0004` Antialiasing (`1` = Draft/Fast, `2` = High) |
| **Directional Blur** | `ADBE Motion Blur` | `-0001` Direction (`0` = vertical, `90` = horizontal), `-0002` Blur Length |
| **Gaussian Blur** | `ADBE Gaussian Blur 2` | `-0001` Blurriness, `-0003` Repeat Edge Pixels (`1`) |
| **CC Radial Fast Blur** | `CC Radial Fast Blur` | `-0001` Center `[x, y]`, `-0002` Amount (`0..100`), `-0003` Zoom (`1` = Standard, `2` = Brightest) — requires roomy canvas bounds (`1800×1800`) to avoid box-edge clip |
| **Brightness & Contrast** | `ADBE Brightness & Contrast 2` | `-0001` Brightness, `-0002` Contrast |
| **Turbulent Displace** | `ADBE Turbulent Displace` | `-0002` Amount, `-0003` Size, `-0005` Complexity, `-0006` Evolution |
| **Motion Tile** | `ADBE Tile` | `-0001` Tile Center, `-0004` Output Width, `-0005` Output Height, `-0006` Mirror Edges (`1`) |
| **Drop Shadow** | `ADBE Drop Shadow` | `-0001` Color `[r,g,b,1]`, `-0002` Opacity (`0..255`), `-0003` Direction, `-0004` Distance, `-0005` Softness |
| **Invert** | `ADBE Invert` | Hard instant color inversion (e.g. off-white outro → pure black) |
| **Tint** | `ADBE Tint` | `-0001` Map Black, `-0002` Map White, `-0003` Amount |

### Anti-Overglow & Shutter Calibration Rules
- **Single-pass glow discipline**: Never stack `ADBE Glo2` on individual bright layers AND on a master adjustment layer — bright backgrounds (`> 90%` luma) will clip pure white. Keep master halation at threshold `236–244`, intensity `0.12–0.28`, or gate glow intensity dynamically with `beatPump(...)` only on beat flashes.
- **Scene-calibrated `shutterAngle`**:
  - Crisp Apple/iOS UI macro whip tours (where icons stay legible mid-pan): `shutterAngle: 45–60`, zero extra directional blur.
  - Kinetic typography / clean mograph: `shutterAngle: 110–135`, light velocity blur (`24–38px`).
  - Sweeping 2.5D dioramas / high-speed anime MVs: `shutterAngle: 180–220`.

---

## 4. Hard-Won AE MCP & Headless Gotchas

1. **Parent FIRST, THEN set local child transform**: In AE, calling `ae_layer_set_transform({ position: [160, 154] })` *before* `ae_layer_set_parent_and_matte` writes world coordinates and then shifts the layer off-screen when parented to a `[750, 560]` card. Always call `ae_layer_set_parent_and_matte` first when placing children in parent-local coordinates!
2. **Never `$.evalFile` AE MCP host scripts inside `run_batch_ops.jsx`**: `runHeadlessJsx` already initializes `AEMCP.handlers` on a blank project. Re-evaluating host files causes exit code 1 (`resultJson: null`). Copy `scripts/run_batch_ops.jsx` verbatim.
3. **Solid `startTime` quirk**: `ae_layer_update_switches` does not reliably shift `startTime` on newly created solids. Create solids with `duration: compDur` and trim them cleanly with `inPoint` and `outPoint`.
4. **Transparent precomp overlap transitions**: When Scene A glides off left while Scene B simultaneously glides in from right on shared pure black (e.g., Apple Watch → Mazda RX-7), omit the opaque black solid inside Scene A so its alpha remains transparent over a shared black base in `00_MAIN`.
5. **Local fonts via `@font-face` in headless Chrome**: Embed local `.otf`/`.ttf` files from `%LOCALAPPDATA%\Microsoft\Windows\Fonts` as base64 `data:font/otf;base64,...` URLs inside Chrome CDP plates for 100% deterministic typography offline.
