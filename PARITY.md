# PixelForge vs Aseprite — parity checklist

Aseprite is a large C++ application; this is an honest gap analysis of the clone (as of 2026-12-31).
✅ done · 🟡 partial · ❌ missing

## Canvas & colour

| Aseprite | PixelForge |
|---|---|
| Arbitrary sprite size, resize canvas | ❌ fixed 32×32 (`W`/`H` constants) |
| Indexed (≤256), RGBA, grayscale modes | 🟡 indexed 16-colour PICO-8 palette only (fixed) |
| Palette editor, load/save palettes | ❌ |
| Background colour, transparent index | ✅ transparent = slot 0, BG swatch |
| Checkerboard transparency | ✅ (theme-defined) |
| Tile mode, pixel grid options | ❌ grid on zoom ≥ 8 only |

## Layers

| Aseprite | PixelForge |
|---|---|
| Layers per frame, cel per (layer, frame) | ✅ up to 4 layers |
| Add / delete / select layer | ✅ |
| Visibility toggle | ✅ |
| Layer groups, rename, reorder, opacity, blend modes (indexed mode disables blending) | ❌ |
| Merge / flatten | ❌ |

## Frames & animation

| Aseprite | PixelForge |
|---|---|
| Add (duplicate), delete, select frame | ✅ up to 10 frames |
| Reorder frames | 🟡 `<<` / `>>` swap current frame only |
| Playback at FPS | ✅ 1–60 FPS |
| Onion skin | 🟡 previous frame ghost only (no next, no opacity/frames count) |
| Frame tags, ranges, reverse, timeline zoom | ❌ |
| Floating preview window | ❌ |

## Tools

| Aseprite | PixelForge |
|---|---|
| Pencil / eraser / bucket / eyedropper / line / rect / ellipse / rect select | ✅ |
| Brush size | ✅ 1–4 px (header 1–4 / keys) |
| X symmetry | ✅ SYM / M |
| Filled shapes | ✅ FILL / F |
| Selection: copy / cut / paste / clear / nudge | ✅ (delete, arrows, Ctrl+C/X/V) |
| Selection clips drawing | ✅ |
| Drag to move selection, resize, rotate, flip selection | ❌ (arrows nudge only) |
| Lasso, magic wand, move tool, gradient, shading ink | ❌ |
| Custom brushes | ❌ |

## View

| Aseprite | PixelForge |
|---|---|
| Zoom | ✅ auto fit + manual steps (`+` `-` `0`) |
| Pan | ❌ |
| Dark / light UI | ✅ pixel themes (T) |

## Undo / redo

| Aseprite | PixelForge |
|---|---|
| Undo / redo every operation incl. layer/frame structure | ✅ whole-document snapshots |
| Non-linear undo history | ❌ linear stacks |

## Files & export

| Aseprite | PixelForge |
|---|---|
| Native `.ase` / `.aseprite` | ❌ (own `.pxf` format instead) |
| Export current frame PNG | ✅ |
| Sprite sheet / PNG sequence | ✅ (`spritesheet.png`, `sprite_N.png`; no JSON atlas) |
| Open PNG as sprite | ✅ (RGB/RGBA 8-bit, top-left 32×32, nearest palette) |
| GIF / JPG / BMP / TGA, import sprite sheet | ❌ |
| Save path control | ✅ SAVE TO field + full-path status |

## Workflow / app

| Aseprite | PixelForge |
|---|---|
| Native Windows exe (GUI, icon) | ✅ CI-built `PixelForge.exe` + sha256 release on tag |
| WebAssembly showcase | ✅ GitHub Pages |
| Keyboard shortcut sheet | ✅ F1 / ? |
| Preferences (checker, grid, autosave) | ❌ |
| Lua scripting, CLI, extensions | ❌ |

## Summary

Roughly: the editing loop (pixels, 8 tools, selection basics, layers, frames, playback, onion,
undo, PNG export/import, .pxf, themes, exe + wasm CI) is in place. The big remaining chunks are:
variable sprite size + palette editor, drag/transform selection + lasso/wand/brush tools, pan,
preview window + frame tags, the Aseprite-compatible `.ase` reader/writer + GIF, preferences,
and scripting/CLI.
