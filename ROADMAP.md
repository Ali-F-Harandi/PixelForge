# PixelForge roadmap

PixelForge is an [Aseprite](https://github.com/aseprite/aseprite)-inspired pixel-art editor written in
[Blood](https://github.com/anomalyco/blood). Aseprite itself is a large C++ application (layers, colour
profiles, Lua scripting, many file formats), so the clone is built in stages. Each stage is a coherent
pull of work that ends with tests, a green **windows-build** workflow run, and an updated
`PixelForge.exe` artifact.

Legend: `[x]` done · `[ ]` planned

## Stage 0 — Prototype (done)

- [x] 32×32 canvas rendered with GPU quads (32 canvas bands), transparency checkerboard, auto zoom 4×–26×
- [x] Tools: pencil, eraser, flood fill, colour picker, line, rectangle outline (Bresenham, live preview)
- [x] 16-colour PICO-8 palette + transparent, current colour swatch with hex
- [x] Frames: add (duplicate), delete, select, 12 fps playback
- [x] Undo / redo per stroke
- [x] Export current frame to PNG (own encoder: `std.compress.deflate` zlib + CRC32)
- [x] Single exe: Win32 + Direct3D 12 + DirectWrite, icon, GUI subsystem, static CRT
- [x] GitHub Actions `windows-build`: test, build, upload `PixelForge.exe` on every push

## Stage 1 — Pixel UI/UX (Aseprite look) — done

Goal: the application itself looks like a pixel-art tool, not a generic app.

- [x] Flat panels: 0-radius corners, 1-px borders, no drop shadows; Aseprite-style dark greys
  (`#1e1e28` / `#2a2a36` / accent `#ff6b4a`)
- [x] Pixel typography: small monospaced labels, tight line heights, tabular numerals in the status bar
- [x] Left tool rail: 8×8 pixel-art tool icons drawn as canvas bitmaps, accent active state, tool name in the status bar
- [x] FG/BG colour swatches under the tool rail (click BG or press `X` to swap)
- [x] Bottom status bar: cursor `x, y` cell, sprite size, zoom, frame `n/total`, fps, tool
- [x] Canvas cursor: highlighted cell under the pointer; pixel grid overlay when zoom ≥ 8
- [x] Shortcut cheat-sheet panel (`F1`, `?`, Esc to close)
- [x] WebAssembly build (`pixel.web` + `ui.web`) deployed to GitHub Pages by CI
  - known web quirks (to fix): browser text clips by ~1 character; the tool-rail canvas icons do not paint in the web host
- [x] CI publishes `PixelForge.exe` to GitHub Releases (`nightly` on main, tag name on `v*` tags)
- Done when: screenshots show the pixel-style UI, all tests pass, CI artifact builds.

## Stage 2 — Document model: layers × frames — done

- [x] Layers per frame: name, visibility; add (up to 4) / delete; all undoable
- [x] Layer panel in the sidebar (eye toggle, name button = select, `+ LAYER`, `DEL`)
- [x] Cel storage layer-major (`layer * frames + frame`); frames duplicate/delete across every layer
- [x] Composite rendering (bottom → top, hidden layers skipped) of the current frame
- [x] Undo/redo keeps whole-document snapshots, so layer and frame structure edits undo too
- [x] Stage 1.1 fixes: hover highlight matches the pointer (InputEvent x/y are node-relative, no rect
  subtraction); canvas pixels and tool icons are drawn with strokes so the WebAssembly renderer
  paints them; labels get trailing padding so the browser host does not clip them
- [ ] Layer opacity, rename, reorder; per-layer timeline grid (Stage 2.1)

## Stage 3 — Tools and editing — in progress

- [x] Rectangular selection (SELECT tool): marquee drag, Ctrl+C / Ctrl+X / Ctrl+V, Delete clears,
  arrow keys nudge the selected pixels (undoable)
- [x] Ellipse outline tool (in addition to line and rect)
- [x] Right-click picks the secondary (BG) colour
- [x] Web: PNG download in the browser (`png_write` wasm export + Download button), hover messages
  only when the cell changes (was rebuilding on every pointer move), and one overlay canvas for
  grid + hover + selection instead of per-row grid strokes (web lag fix)
- [x] Filled rectangle / ellipse (FILL toggle / `F`), brush size 1–4 px (header buttons or `1`–`4`), X-symmetry (SYM / `M`)
- [x] Selection clips drawing (paint only inside the marquee)
- [ ] Replace-colour and shading tools
- [ ] Pan and zoom controls (wheel, +/-/0, fit to window)

## Stage 4 — Files and formats — in progress

- [x] Project file `.pxf`: PFX1 + zlib(32x32, frames, layers, names, visibility, cels) — save + open, round-trip tested
- [x] Export: current frame PNG, sprite sheet (`spritesheet.png`, frames side by side), PNG sequence (`sprite_N.png`)
- [x] Open PNG as a sprite: 8-bit RGB/RGBA decode (inflate + PNG filters 0–4), nearest-palette mapping, top-left 32x32
- [x] FILE row in the UI: PNG · SHEET · SEQ · SAVE PXF · OPEN PXF · OPEN PNG
- [x] Variable sprite size: `w`/`h` (8–64) on every pixel op, NEW 16/32/64 and RESIZE 16/32/64 buttons, .pxf stores w,h, PNG import keeps the file's size
- [ ] Project palette stored in the .pxf (currently the fixed PICO-8 palette)

## Stage 5 — Animation workflow — in progress

- [x] Onion skin toggle (ONION button): previous frame ghost drawn under empty cells at 30% blend
- [x] Per-sprite FPS (1–60) with -/+ buttons; playback uses 1000/fps ms
- [x] Frame reorder: << / >> move the current frame across every layer (undoable)
- [x] Save path UX: SAVE TO field (defaults to the launch folder, shown in full) and every SAVE/OPEN
  status message now includes the full path it used
- [ ] Floating playback preview
- [ ] Frame duplicate button, reverse, timeline zoom / frame range

## Stage 6 — Polish and release — in progress

- [x] Pixel light theme (header LIGHT/DARK button or `T` key)
- [x] Release workflow: push tag `v*` -> GitHub Release with `PixelForge.exe` + `PixelForge.exe.sha256`
  (main pushes keep updating the `nightly` pre-release)
- [x] `docs/demo.gif` animated showcase in the README
- [ ] Preferences (checker colours, grid, autosave)
- [ ] Brush size, X-symmetry, pan/zoom, filled shapes (left from Stage 3)
- [ ] New sprite sizes 16/64/custom + resize (left from Stage 4)

## Parity backlog

See [PARITY.md](PARITY.md) for the full feature-by-feature comparison with Aseprite and what remains
(main gaps: variable sprite size, palette editor, drag/transform selection, lasso/wand, pan,
preview window, .ase format, GIF, preferences, scripting).

## Working agreement

- `blood test` and `blood lint` must be clean before every push.
- Every push to `main` triggers `windows-build`; the artifact `PixelForge-windows-x64` is the exe.
- Blood stays pinned at `0.0.27` (manifest `toolchain` note in README when upgraded).
