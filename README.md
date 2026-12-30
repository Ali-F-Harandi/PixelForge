# PixelForge — a pixel-art studio in Blood

[![windows-build](https://github.com/Ali-F-Harandi/PixelForge/actions/workflows/windows-build.yml/badge.svg)](https://github.com/Ali-F-Harandi/PixelForge/actions/workflows/windows-build.yml)
[![roadmap](https://img.shields.io/badge/roadmap-ROADMAP.md-ff6b4a)](ROADMAP.md)

![demo](docs/demo.gif)

A small, Aseprite-inspired pixel-art editor written in [Blood](https://github.com/anomalyco/blood)
(v0.0.27) on the built-in native `ui` library. One window, one executable.

▶ **Live WebAssembly build:** https://ali-f-harandi.github.io/PixelForge/ (deployed on every push)

Every push to `main` runs the **windows-build** workflow:

- `windows` job — `blood test`, then a Windows x64 build of `PixelForge.exe`: uploaded as the
  `PixelForge-windows-x64` artifact and published to **GitHub Releases** (`nightly` from `main`,
  the tag name on `v*` tags).
- `web` job — builds `pixel.web` to `wasm32-unknown-unknown` (`web/surface.wasm`), stages the
  `ui.web` JS host + WebGPU shader, and deploys to **GitHub Pages**.

The stage plan lives in [ROADMAP.md](ROADMAP.md).

![preview](screenshot.png)

## What it does

- **32×32 canvas** with a transparency checkerboard, rendered as GPU quads and auto-zoomed to the
  window (4×–26×, re-fits on resize).
- **Tools** — Pencil (`B`), Eraser (`E`), Flood fill (`G`), Colour picker (`I`), Line (`L`),
  Rectangle outline (`R`). Drag on the canvas: pencil/eraser/lines interpolate with Bresenham,
  line and rectangle show a live preview while you drag.
- **Palette** — the 16 PICO-8 colours plus transparent; click a swatch to pick, the current colour
  and its hex code show above the grid.
- **Layers** — up to 4 layers per sprite: add / delete / select / hide, composited bottom → top;
  undo snapshots cover layer and frame edits too.
- **Frames & timeline** — up to 10 frames, `+` duplicates the current frame, `✕` deletes it, click a
  numbered chip to switch, `▶` plays the animation at 12 fps (`Space` toggles playback).
- **Undo / Redo** — one step per stroke (line/rect = one step), 64 entries deep
  (`Ctrl+Z` / `Ctrl+Y`, or `⌘Z` / `⌘Y`).
- **Save PNG** — writes the current frame as a 32×32 RGBA PNG (zlib IDAT built with
  `std.compress.deflate` + `std.hash.crc32`) to `sprite.png` next to the working directory
  (`Ctrl+S`, or the **Save PNG** button).

## Run

```sh
export PATH="$HOME/.blood/bin:$PATH"
blood test          # 13 tests: pixel ops, undo, frames, PNG, window wiring
blood run pixel.main
```

On Windows the same source builds as a GUI-subsystem exe with an embedded icon:

```powershell
blood build pixel.main --target windows-x64 -o PixelForge.exe
```

WebAssembly (browser) build:

```sh
blood build pixel.web --cdylib --target wasm32-unknown-unknown -o web/surface.wasm
# then copy ui.web's js/{abi,trap,host,window,render,editor}.js and ui/linux/shaders.wgsl.inc -> web/ui.wgsl
```

## Files

- `pixel.blood` — the model: palette, pixel buffer ops (line, rect, flood fill), the PNG encoder,
  the `App` state (frames, colour, tool, undo/redo, timeline).
- `main.blood` — the `ui` app: skin, header, tool column, canvas bands + drag mapping, palette
  grid, timeline, `draw`, `on`, `start` and `main`.
- `pixel_tests.blood` — 11 model tests, including a real PNG written to disk.
- `main_tests.blood` — 2 headless window tests (dispatch paint/undo/frames; small-window layout).
- `demo.blood` — `pixel.demo.main`: a seeded sprite (animated heart, 3 frames) used for the screenshot.
- `assets/icon.ico` — pixel-art "P" icon (16–256 px).
