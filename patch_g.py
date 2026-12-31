p='pixel.blood'; s=open(p).read()
def rep(old, new):
    global s
    assert old in s, "MISSING: " + old[:70]
    s = s.replace(old, new, 1)

rep('''    pub moving: bool = false
    pub mv_ox: i64 = 0
    pub mv_oy: i64 = 0
}''', '''    pub moving: bool = false
    pub mv_ox: i64 = 0
    pub mv_oy: i64 = 0
    pub panning: bool = false
    pub pan_x: f32 = 0.0
    pub pan_y: f32 = 0.0
    pub pan_lx: i32 = 0
    pub pan_ly: i32 = 0
}''')
rep('''        moving: false
        mv_ox: 0
        mv_oy: 0
    }
}''', '''        moving: false
        mv_ox: 0
        mv_oy: 0
        panning: false
        pan_x: 0.0
        pan_y: 0.0
        pan_lx: 0
        pan_ly: 0
    }
}''')
rep('pub const TOOL_NAMES: [str; 8] = ["PENCIL ", "ERASER ", "FILL ", "PICKER ", "LINE ", "RECT ", "ELLIPSE ", "SELECT "]',
    'pub const TOOL_NAMES: [str; 9] = ["PENCIL ", "ERASER ", "FILL ", "PICKER ", "LINE ", "RECT ", "ELLIPSE ", "SELECT ", "GRADIENT "]')
# gradient: BAYER + commit in begin/move_to
rep('''    if t == 4u8 || t == 5u8 || t == 6u8 {
        a.dragging = true
        let f = a.cel(a.sel, a.cur)
        if t == 4u8 { a.stroke_line(mut f, c, r, c, r, a.color) }
        else if t == 5u8 { a.stroke_rect(mut f, c, r, c, r, a.color) }
        else { a.stroke_ellipse(mut f, c, r, c, r, a.color) }''', '''    if t == 4u8 || t == 5u8 || t == 6u8 || t == 8u8 {
        a.dragging = true
        let f = a.cel(a.sel, a.cur)
        if t == 4u8 { a.stroke_line(mut f, c, r, c, r, a.color) }
        else if t == 5u8 { a.stroke_rect(mut f, c, r, c, r, a.color) }
        else if t == 6u8 { a.stroke_ellipse(mut f, c, r, c, r, a.color) }
        else { a.stroke_gradient(mut f, c, r, c, r) }''')
rep('''    } else if t == 6u8 {
        let f = a.snap.clone()
        a.stroke_ellipse(mut f, a.sc, a.sr, c, r, a.color)
        a.set_cel(a.sel, a.cur, move f)
    }''', '''    } else if t == 6u8 {
        let f = a.snap.clone()
        a.stroke_ellipse(mut f, a.sc, a.sr, c, r, a.color)
        a.set_cel(a.sel, a.cur, move f)
    } else if t == 8u8 {
        let f = a.snap.clone()
        a.stroke_gradient(mut f, a.sc, a.sr, c, r)
        a.set_cel(a.sel, a.cur, move f)
    }''')
extra = '''
pub const BAYER: [u8; 16] = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5]

/// Dithered linear gradient from the drag start (colour) to the drag end (BG), whole sprite.
pub fn App.stroke_gradient(a: App, mut f: Vec<u8>, x0: i64, y0: i64, x1: i64, y1: i64) {
    let w = a.w.to_i64()
    let h = a.h.to_i64()
    let dx = (x1 - x0).to_f32()
    let dy = (y1 - y0).to_f32()
    let len2 = dx * dx + dy * dy
    let y = 0i64
    while y < h {
        let x = 0i64
        while x < w {
            let px = (x - x0).to_f32()
            let py = (y - y0).to_f32()
            let t = if len2 <= 0.0 { 0.0 } else { std.f32.clamp((px * dx + py * dy) / len2, 0.0, 1.0) }
            let th = (BAYER[((y & 3i64) * 4i64 + (x & 3i64)).to_u64()].to_f32() + 0.5) / 16.0
            let v = if t > th { a.bg } else { a.color }
            set_px(mut f, w, h, x, y, v)
            x += 1
        }
        y += 1
    }
}
'''
s = s + extra
open(p,'w').write(s)

p='main.blood'; s=open(p).read()
rep('''    PalEdit(str)
    Noop''', '''    PalEdit(str)
    PanStart(i32, i32)
    PanMove(i32, i32)
    PanEnd
    Noop''')
rep('pub const ICONS: [str; 64] = [', 'pub const ICONS: [str; 72] = [')
rep('''    "##.##.##",
    "#......#",
    "#......#",
    "........",
    "........",
    "#......#",
    "#......#",
    "##.##.##",
]''', '''    "##.##.##",
    "#......#",
    "#......#",
    "........",
    "........",
    "#......#",
    "#......#",
    "##.##.##",
    "........",
    "#.......",
    "##......",
    ".##.....",
    ".###....",
    "..###...",
    "..####..",
    "...#####",
]''')
rep('''    c.line(ui.canvas.Pt.new(0.0, 18.0), ui.canvas.Pt.new(42.0, 18.0), ui.canvas.StrokeStyle { width: 36.0, ink: bg })
    paint_icon(mut c, t, 13.0, 10.0, 16.0, ink)''', '''    c.line(ui.canvas.Pt.new(0.0, 16.0), ui.canvas.Pt.new(42.0, 16.0), ui.canvas.StrokeStyle { width: 32.0, ink: bg })
    paint_icon(mut c, t, 13.0, 8.0, 16.0, ink)''')
rep('''        let i = 0u64
        while i < 8u64 {''', '''        let i = 0u64
        while i < 9u64 {''')
rep('''            v.canvas("t\${i}", ui.Size { w: 42.0, h: 36.0 }) { mut c, _ =>''', '''            v.canvas("t\${i}", ui.Size { w: 42.0, h: 32.0 }) { mut c, _ =>''')
# pan: center_pane offsets
rep('priv fn center_pane(mut v: ui.View<Msg>, k: Skin, a: App, comp: Vec<u8>, ghost: Vec<u8>, zp: f32) {',
    'priv fn center_pane(mut v: ui.View<Msg>, k: Skin, a: App, comp: Vec<u8>, ghost: Vec<u8>, zp: f32, cw: f32, ch: f32) {')
rep('''    v.col("center", ui.Box { h: .Fill, w: .Fill, style: pane, align: .Center, justify: .Center }) { mut v =>
        v.stack("sprite", ui.Box { w: .Fixed(spw), h: .Fixed(sph) }) { mut v =>''', '''    let maxx = if cw > spw { cw - spw } else { 0.0 }
    let maxy = if ch > sph { ch - sph } else { 0.0 }
    let offx = std.f32.clamp((cw - spw) * 0.5 + a.pan_x, 0.0, maxx)
    let offy = std.f32.clamp((ch - sph) * 0.5 + a.pan_y, 0.0, maxy)
    v.col("center", ui.Box { h: .Fill, w: .Fill, style: pane, align: .Start, justify: .Start }) { mut v =>
        if offy > 0.0 { v.spacer("spy", 1.0, offy) }
        v.row("sprow", ui.Box { align: .Start }) { mut v =>
        if offx > 0.0 { v.spacer("spx", offx, 1.0) }
        v.stack("sprite", ui.Box { w: .Fixed(spw), h: .Fixed(sph) }) { mut v =>''')
rep('''                _ => .Pass
            }
        })
    }
}

priv fn side_col''', '''                .Up { .. } => {
                    if a.panning { .Send(.PanEnd) } else { .Pass }
                }
                _ => .Pass
            }
        })
        }
    }
}

priv fn side_col''')
rep('''                .Move => {
                    let col = std.f32.floor(ev.x / zp).to_i64()''', '''                .Move => {
                    if a.panning { .Send(.PanMove((ev.x + ev.rect.x).to_i32(), (ev.y + ev.rect.y).to_i32())) } else {
                    let col = std.f32.floor(ev.x / zp).to_i64()''')
rep('''                    if nc == a.hc && nr == a.hr { .Pass } else { .Send(.Hover(nc, nr)) }
                }''', '''                    if nc == a.hc && nr == a.hr { .Pass } else { .Send(.Hover(nc, nr)) }
                    }
                }''')
rep('''                    } else { .Pass }
                }''', '''                    } else if button is .Middle {
                        .Send(.PanStart((ev.x + ev.rect.x).to_i32(), (ev.y + ev.rect.y).to_i32()))
                    } else { .Pass }
                }''')
rep('center_pane(mut v, k, a, comp, ghost, zp)', 'center_pane(mut v, k, a, comp, ghost, zp, cw, ch)')
rep('''        .PalEdit(s) => {
            if parse_hex(s) is .Some(v) { a.pal[a.color.to_u64()] = v }
        }
        .Noop => ()''', '''        .PalEdit(s) => {
            if parse_hex(s) is .Some(v) { a.pal[a.color.to_u64()] = v }
        }
        .PanStart(x, y) => {
            a.panning = true
            a.pan_lx = x
            a.pan_ly = y
        }
        .PanMove(x, y) => {
            if a.panning {
                a.pan_x += (x - a.pan_lx).to_f32()
                a.pan_y += (y - a.pan_ly).to_f32()
                a.pan_lx = x
                a.pan_ly = y
            }
        }
        .PanEnd => a.panning = false
        .Noop => ()''')
rep('''    v.key(ui.KeyIn.Char { ch: '0' }, ui.Mods {}, .ZoomStep(0))''', '''    v.key(ui.KeyIn.Char { ch: '0' }, ui.Mods {}, .ZoomStep(0))
    v.key(ui.KeyIn.Char { ch: '9' }, ui.Mods {}, .Tool(8u8))''')
open(p,'w').write(s)
print('G ok')
