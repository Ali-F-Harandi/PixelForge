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

## Stage 2 — Document model: layers × frames

- [ ] Layers per frame: name, visibility, opacity; add / delete / duplicate / reorder
- [ ] Layer panel + frame timeline cells (Aseprite timeline grid)
- [ ] Composite rendering (bottom → top) of the current frame
- [ ] Undo/redo covers layer and frame structure edits, not only pixels

## Stage 3 — Tools and editing

- [ ] Rectangular selection: copy / cut / paste / clear / move
- [ ] Filled rectangle and ellipse (+ ellipse outline)
- [ ] Brush size 1–4 px, X-symmetry
- [ ] Replace-colour and shading tools
- [ ] Pan and zoom controls (wheel, `+`/`-`/`0`, fit to window)
- [ ] Right-click sets the secondary (background) colour

## Stage 4 — Files and formats

- [ ] Project file `.pxf` (zlib-compressed binary: size, frames, layers, palette)
- [ ] New sprite dialog (16×16, 32×32, 64×64, custom), resize canvas
- [ ] Open PNG as a sprite (inflate + unfilter decoder)
- [ ] Export: current frame PNG, sprite sheet, PNG sequence

## Stage 5 — Animation workflow

- [ ] Onion skin (previous / next frame ghost)
- [ ] Frame reorder, duplicate, reverse; per-sprite FPS
- [ ] Floating playback preview
- [ ] Timeline zoom and frame range

## Stage 6 — Polish and release

- [ ] Preferences (checker colours, grid, autosave)
- [ ] Pixel light/dark themes
- [ ] Release workflow: push tag `v*` → GitHub Release with `PixelForge.exe` and the EXE checksum
- [ ] README showcase with an animated GIF

## Working agreement

- `blood test` and `blood lint` must be clean before every push.
- Every push to `main` triggers `windows-build`; the artifact `PixelForge-windows-x64` is the exe.
- Blood stays pinned at `0.0.27` (manifest `toolchain` note in README when upgraded).
