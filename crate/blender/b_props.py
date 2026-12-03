# Crate & Caliber – Einrichtung (props.glb): Regal, Werkbank, Packplatz, Büro, Tresor, Lieferschacht, Lochwand, Schießstand,
# Lkw, Rolltor, Leuchtschild, Hallenleuchte. Vorgaben: crate/ASSETS.md, Abschnitt „props.glb“ und „Physik (Rapier)“.
#   /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python crate/blender/b_props.py [-- --nopreview]
import os; __core__ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'core.py'); exec(compile(open(__core__).read(), __core__, 'exec'))

PI = math.pi
PAL.update({
    'prop_orange': ('#e8871e', .55, .2),   # Traversen, Akzente
    'prop_red':    ('#b5392d', .5, .2),    # Werkzeugschrank
    'prop_vise':   ('#3f6286', .45, .5),   # Schraubstock
    'prop_mat':    ('#3d5a4b', .85, 0),    # Arbeitsmatte
    'prop_wood2':  ('#946638', .75, 0),    # zweiter Holzton (Leimholz, Ladefläche)
    'prop_desk':   ('#cfc8b8', .55, 0),    # Bürotischplatte
    'prop_keycap': ('#d9d6cc', .6, 0),
    'prop_fabric': ('#363d45', .9, 0),     # Bürostuhl
    'prop_safe':   ('#2e4a3f', .38, .45),  # Tresor-Lack
    'prop_felt':   ('#6b1f26', .95, 0),    # Tresor-Innenfutter
    'prop_lens':   ('#f2ead0', .1, 0),     # Scheinwerferglas (aus)
    'prop_amber':  ('#f08a1c', .3, 0),     # Blinker, Rundumleuchte
    'prop_tail':   ('#c0221d', .3, 0),     # Rücklicht
    'prop_panel':  ('#5b6670', .85, 0),    # Schallschutzplatten Schießstand
    'prop_lane':   ('#55595c', .8, 0),     # Gummiboden der Bahn
    'prop_sand':   ('#b89c6c', .95, 0),    # Kugelfang-Sandbett
    'prop_board':  ('#1d2025', .6, .2),    # Rückwand Leuchtschild
    'prop_enamel': ('#2f5d4a', .35, .1),   # Emaille-Lampenschirm
    'prop_shutter':('#8c949b', .45, .6),   # Rolltor-Lamellen
    'prop_tape':   ('#c9a467', .45, 0),    # Packband
    'prop_bin':    ('#2f6fb0', .6, 0),     # Kleinteilekästen
    'prop_green':  ('#3c9a4a', .5, 0),     # Taster
    'prop_console':('#b9bdb5', .55, .15),  # Schaltpult-Gehäuse (Lichtgrau)
    'prop_face':   ('#3a3f45', .65, .2),   # Bedienfeld-Platte
    'prop_knob':   ('#d3271d', .3, 0),     # roter Hebelknauf
    'prop_lcd':    ('#17261d', .2, 0),     # Zählwerk-Fenster
    'prop_seg':    ('#4f7a3a', .4, 0),     # Zählwerk-Segmente (aus)
    'prop_sig_g':  ('#35e06a', .3, 0),     # Signalsäule grün (Teil lamp, Spiel schaltet das Leuchten)
    'prop_sig_y':  ('#ffbf1a', .3, 0),     # Signalsäule gelb
})
EMIT.update({'prop_sig_g': 2.5, 'prop_sig_y': 2.5})

# ================================================================ Geometrie-Hilfen
AX = {'X': Vector((1, 0, 0)), 'Y': Vector((0, 1, 0)), 'Z': Vector((0, 0, 1))}

def frange(a, b, s):
    out = []; x = a
    while x <= b + 1e-6: out.append(round(x, 5)); x += s
    return out

def R(bm, a, axis='Z', cent=(0, 0, 0)):
    bmesh.ops.rotate(bm, cent=cent, matrix=Matrix.Rotation(a, 3, axis), verts=bm.verts); return bm

def B(sx, sy, sz, x=0, y=0, z=0, rz=0): return box(sx, sy, sz, at=(x, y, z), rz=rz)
def BX(x0, x1, y0, y1, z0, z1): return box(abs(x1 - x0), abs(y1 - y0), abs(z1 - z0), at=((x0 + x1) / 2, (y0 + y1) / 2, min(z0, z1)))

def CY(r, L, c, axis='Z', seg=12, r2=None):
    at = Vector(c) - AX[axis] * L / 2; return cyl(r, L, at=tuple(at), seg=seg, r2=r2, axis=axis)

def bar(p, q, w, th, nh=(0, -1, 0)):
    """Kantstab von p nach q: Breite w, Dicke th (Dicke zeigt Richtung nh)."""
    p, q = Vector(p), Vector(q); t = (q - p).normalized(); a = Vector(nh); a = (a - t * a.dot(t)).normalized(); b = a.cross(t)
    bm = box(w, th, (q - p).length)
    bmesh.ops.transform(bm, matrix=Matrix((b, a, t)).transposed().to_4x4(), verts=bm.verts)
    return move(bm, p)

def rod(p, q, r, seg=6):
    p, q = Vector(p), Vector(q); d = q - p; bm = cyl(r, d.length, seg=seg)
    t = d.normalized(); a = Vector((0, 0, 1)) if abs(t.z) < .95 else Vector((1, 0, 0)); a = (a - t * a.dot(t)).normalized(); b = a.cross(t)
    bmesh.ops.transform(bm, matrix=Matrix((b, a, t)).transposed().to_4x4(), verts=bm.verts)
    return move(bm, p)

def loft(rings, cap0=False, cap1=False, loop=False, recalc=True, flip=False):
    bm = bmesh.new(); vs = [[bm.verts.new(p) for p in r] for r in rings]; n = len(vs[0])
    pairs = list(zip(vs, vs[1:])) + ([(vs[-1], vs[0])] if loop else [])
    for a, b in pairs:
        for i in range(n):
            f = (a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]); bm.faces.new(f[::-1] if flip else f)
    if cap0: bm.faces.new(vs[0][::-1])
    if cap1: bm.faces.new(vs[-1])
    if recalc: bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm

def circ(r, z, seg=16, cx=0, cy=0): return [Vector((cx + r * math.cos(2 * PI * i / seg), cy + r * math.sin(2 * PI * i / seg), z)) for i in range(seg)]
def rr(w, d, z, cx=0, cy=0): return [Vector(p) for p in ((cx - w / 2, cy - d / 2, z), (cx + w / 2, cy - d / 2, z), (cx + w / 2, cy + d / 2, z), (cx - w / 2, cy + d / 2, z))]

def rshell(w0, d0, w1, d1, z0, z1, t):
    """Hohler Rechteck-Schacht/Trichter (Wandstärke t) von z0 (w0 × d0) nach z1 (w1 × d1), oben/unten offen."""
    return loft([rr(w0, d0, z0), rr(w1, d1, z1), rr(w1 - 2 * t, d1 - 2 * t, z1), rr(w0 - 2 * t, d0 - 2 * t, z0)], loop=True)

def tube(pts, r, seg=6):
    """Kabel/Rohr entlang einer Punktfolge (parallel transportierter Querschnitt)."""
    pts = [Vector(p) for p in pts]; rings = []; u = None
    for i, p in enumerate(pts):
        t = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
        if u is None:
            ref = Vector((0, 0, 1)) if abs(t.z) < .9 else Vector((1, 0, 0)); u = t.cross(ref).normalized()
        else: u = (u - t * u.dot(t)).normalized()
        v = t.cross(u); rings.append([p + (u * math.cos(2 * PI * j / seg) + v * math.sin(2 * PI * j / seg)) * r for j in range(seg)])
    return loft(rings, True, True)

def sag(p, q, d, n=8):
    p, q = Vector(p), Vector(q); return [p.lerp(q, i / n) - Vector((0, 0, d * 4 * (i / n) * (1 - i / n))) for i in range(n + 1)]

def plate(pts, o, u, v, n, t):
    """Flaches Polygon pts [(a, b)] in der Ebene o + a·u + b·v, um t entlang n aufgedickt."""
    o, u, v, n = map(Vector, (o, u, v, n)); bm = bmesh.new()
    f = bm.faces.new([bm.verts.new(o + u * a + v * b) for a, b in pts])
    ex = bmesh.ops.extrude_face_region(bm, geom=[f])
    bmesh.ops.translate(bm, vec=n * t, verts=[x for x in ex['geom'] if isinstance(x, bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return bm

def clip(poly, x0, x1, y0, y1):
    for ax, val, ge in ((0, x0, True), (0, x1, False), (1, y0, True), (1, y1, False)):
        out = []
        for i in range(len(poly)):
            a, b = poly[i - 1], poly[i]
            ia = a[ax] >= val if ge else a[ax] <= val; ib = b[ax] >= val if ge else b[ax] <= val
            if ia != ib:
                t = (val - a[ax]) / (b[ax] - a[ax]); out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
            if ib: out.append(b)
        poly = out
        if len(poly) < 3: return []
    return poly

def stripes(w, h, sw=.1, off=0.0):
    polys = []; x = -h - (off % (2 * sw))
    while x < w:
        c = clip([(x, 0), (x + sw, 0), (x + sw + h, h), (x + h, h)], 0, w, 0, h)
        if len(c) >= 3: polys.append(c)
        x += 2 * sw
    return polys

def hazard(k, o, u, v, n, w, h, sw=.1, off=0.0, t=.003, base=True):
    """Gelb-schwarze Warnstreifen auf eine Fläche (o = Ecke, u entlang der Breite w, v nach oben h, n nach außen)."""
    if base: k(plate([(0, 0), (w, 0), (w, h), (0, h)], o, u, v, n, t), 'hazard_y')
    for p in stripes(w, h, sw, off): k(plate(p, o, u, v, n, t + .0015), 'hazard_k')

def dots_y(pts, y, sx, sz=None):
    """Kleine Quadrate (Löcher, Schlitze, Skalen) auf einer Fläche, die nach −y schaut."""
    sz = sz or sx; bm = bmesh.new()
    for x, z in pts: bm.faces.new([bm.verts.new((x + dx, y, z + dz)) for dx, dz in ((-sx, -sz), (sx, -sz), (sx, sz), (-sx, sz))])
    return bm

def rivet(c, nrm, r=.012):
    bm = dome(r, seg=6, rings=2, h=r * .6)
    if nrm == '-y': R(bm, PI / 2, 'X')
    elif nrm == '+y': R(bm, -PI / 2, 'X')
    elif nrm == '+x': R(bm, PI / 2, 'Y')
    elif nrm == '-x': R(bm, -PI / 2, 'Y')
    elif nrm == '-z': R(bm, PI, 'X')
    return move(bm, c)

class Kit:
    """Sammelt Einzelteile (je eigenes Material/Fase) und fügt sie am Ende zu einem Mesh zusammen."""
    def __init__(s, name): s.name, s.o = name, []
    def __call__(s, bm, mat, bev=None, sharp=40):
        o = obj('_k', bm, mat, bev=bev, sharp=sharp); s.o.append(o); return o
    def done(s, name, parent, pivot=(0, 0, 0), **props):
        o = join(s.o, name); s.o = []; pv = Vector(pivot)
        if pv.length: o.data.transform(Matrix.Translation(-pv)); o.location = pv
        o.parent = parent
        for kk, v in props.items(): o[kk] = v
        return o

def col(parent, sx, sy, sz, c, rz=0.0, rx=0.0):
    """Unsichtbarer Physik-Quader <parent>.col_<n> (8 Ecken, keine Fase). c = Mitte in Modell-Koordinaten."""
    n = sum(1 for ch in parent.children if ch.get('col'))
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=bm.verts)
    if rx: R(bm, rx, 'X')
    if rz: R(bm, rz, 'Z')
    off = parent.location if parent.parent else Vector()
    move(bm, Vector(c) - off)
    me = bpy.data.meshes.new(f'{parent.name}.col_{n}'); bm.to_mesh(me); bm.free(); me.materials.append(M('frame_dark'))
    o = bpy.data.objects.new(f'{parent.name}.col_{n}', me); bpy.context.scene.collection.objects.link(o)
    o.parent = parent; o['col'] = 1; o.hide_render = True
    return o

def colx(parent, x0, x1, y0, y1, z0, z1): return col(parent, x1 - x0, y1 - y0, z1 - z0, ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))

# ================================================================ p_rack
def build_rack():
    r = root('p_rack', kind='rack'); k = Kit('rack')
    UX = [-1.515, 0.0, 1.515]; UY = [-0.39, 0.39]; LV = [0.12, 0.88, 1.64]; FX = [-.7575, .7575]   # Leon 02.12.2026: 2 breite Fächer je Ebene (Gewehre bis 1,1 m passen)
    for x in UX:
        for y in UY:
            k(B(.07, .07, 2.4, x, y, 0), 'steel_blue', bev=(.008, 2))
            k(B(.15, .13, .012, x, y, 0), 'steel_grey', bev=(.004, 1))
            for dx in (-.052, .052): k(CY(.014, .014, (x + dx, y, .019), seg=6), 'steel_grey')
            k(B(.074, .074, .016, x, y, 2.4), 'rubber', bev=(.005, 1))
        # Lochung der Pfosten (vorn und hinten)
        pts = [(x + dx, z) for z in frange(.2, 2.32, .06) for dx in (-.016, .016)]
        k(dots_y(pts, -.39 - .035 - .0015, .005, .011), 'frame_dark')
        # Rahmenverband (Seitenrahmen)
        for z in (.08, 2.3): k(B(.03, .71, .035, x, 0, z), 'steel_blue', bev=(.004, 1))
        zs = [.115, .55, .98, 1.41, 1.84, 2.3]
        for i in range(len(zs) - 1):
            y0, y1 = (-.355, .355) if i % 2 == 0 else (.355, -.355)
            k(bar((x, y0, zs[i]), (x, y1, zs[i + 1]), .03, .022, nh=(1, 0, 0)), 'steel_blue')
    BW = 1.44                                                       # lichte Fachbreite zwischen den Pfosten (1,515 − 2 × 0,035)
    for L in LV:
        for f, bx in enumerate(FX):
            for y in UY:
                k(B(BW, .05, .11, bx, y, L - .11), 'prop_orange', bev=(.01, 1))
                for sx in (-1, 1):
                    cx = bx + sx * (BW / 2 - .008)
                    k(B(.016, .062, .15 if L > .2 else .12, cx, y, max(L - .13, 0)), 'steel_grey')
                    if y < 0: k(CY(.007, .008, (cx, y - .035, L - .07), 'Y', seg=6), 'steel_grey')
            pw = (BW - .008) / 4
            for i in range(4):
                k(B(pw - .004, .73, .025, bx - BW / 2 + .004 + pw * (i + .5), 0, L - .025), 'wood' if (i + f) % 2 else 'prop_wood2', bev=(.004, 1))
            for dx in (-.48, 0, .48): k(B(.03, .73, .03, bx + dx, 0, L - .055), 'steel_grey')
            # Fach-Etikett mit Strichcode
            k(B(.15, .004, .055, bx - .5, -.39 - .027, L - .088), 'paper', bev=(.002, 1))
            k(dots_y([(bx - .55 + i * .012, L - .06) for i in range(9) if i % 3 != 1], -.39 - .0295, .003, .014), 'frame_dark')
            k(B(.03, .004, .03, bx - .45, -.39 - .028, L - .076), 'sign_y')
            # Rückwand-Strebe (Absturzsicherung hinten) und seitliche Fachgitter (Ware bleibt im Fach)
            k(B(BW, .03, .04, bx, .39, L + .28), 'steel_blue', bev=(.004, 1))
            for sx in (-1, 1):
                gx = bx + sx * (BW / 2 - .012)
                for zz in (L + .12, L + .26): k(B(.012, .7, .012, gx, 0, zz), 'steel_grey', bev=(.003, 1))
                for yy in (-.3, 0, .3): k(B(.008, .008, .3, gx, yy, L), 'steel_grey')
            # Fach-Beleuchtung: LED-Profil unter dem nächsten Boden (oben: an einer Quertraverse), Licht-Marke darunter
            zt = (LV[LV.index(L) + 1] - .11 - .006) if L != LV[-1] else 2.28
            if L == LV[-1]: k(B(BW, .04, .04, bx, -.34, 2.3), 'steel_blue', bev=(.004, 1))
            k(B(BW - .14, .036, .02, bx, -.32, zt - .02), 'steel_grey', bev=(.004, 1))
            k(B(BW - .16, .022, .004, bx, -.32, zt - .024), 'light_warm')
            for sx in (-1, 1): k(B(.02, .04, .03, bx + sx * (BW / 2 - .08), -.32, zt - .025), 'frame_dark', bev=(.003, 1))
            mark(f'light_slot_{LV.index(L)}_{f}', (bx, -.18, zt - .06), r, color='#ffe3bd', power=1)
            mark(f'slot_{LV.index(L)}_{f}', (bx, 0, L), r, w=1.40, d=0.72, h=0.62)
    # Traglast-Schild am linken Rahmen
    k(B(.006, .32, .26, -1.553, 0, 1.25), 'sign_y', bev=(.003, 1))
    k(B(.008, .3, .03, -1.553, 0, 1.47), 'hazard_k')
    for i in range(3): k(B(.008, .2, .018, -1.553, 0, 1.3 + i * .05), 'hazard_k')
    for y in (-.13, .13): k(CY(.008, .02, (-1.556, y, 1.44), 'X', seg=6), 'steel_grey')
    body = k.done('p_rack.body', r)
    for L in LV: col(r, 3.1, .85, .11, (0, 0, L - .055))
    for x in UX: col(r, .07, .85, 2.4, (x, 0, 1.2))
    for L in LV: col(r, 3.1, .04, .05, (0, .39, L + .30))
    for L in LV:                                                      # seitliche Fachgitter
        for bx in FX:
            for sx in (-1, 1): col(r, .02, .72, .3, (bx + sx * (1.44 / 2 - .012), 0, L + .15))
    return r

# ================================================================ p_bench
def build_bench():
    r = root('p_bench', kind='bench'); k = Kit('bench'); T = .92
    n = 10; bw = .8 / n
    for i in range(n): k(B(2.0, bw - .003, .05, 0, -.4 + bw * (i + .5), T - .05), 'wood' if i % 3 else 'prop_wood2', bev=(.004, 1))
    for x in (-.95, .95):
        for y in (-.35, .35):
            k(B(.06, .06, T - .06, x, y, .01), 'steel_blue', bev=(.006, 2))
            k(CY(.03, .012, (x, y, .006), seg=10), 'rubber')
    for y in (-.35, .35):
        k(B(1.84, .04, .08, 0, y, T - .13), 'steel_blue', bev=(.005, 1)); k(B(1.84, .04, .05, 0, y, .13), 'steel_blue', bev=(.005, 1))
    for x in (-.95, .95):
        k(B(.04, .64, .08, x, 0, T - .13), 'steel_blue', bev=(.005, 1)); k(B(.04, .64, .05, x, 0, .13), 'steel_blue', bev=(.005, 1))
    k(B(1.86, .66, .025, 0, 0, .18), 'wood_d', bev=(.004, 1))
    # Schubladenschrank rechts
    k(BX(.32, .9, -.33, .33, .205, T - .135), 'prop_red', bev=(.01, 2))
    for z0, z1 in ((.22, .38), (.39, .55), (.56, .77)):
        k(BX(.34, .88, -.345, -.33, z0, z1), 'prop_red', bev=(.005, 1))
        zc = (z0 + z1) / 2 + .03
        k(rod((.5, -.38, zc), (.72, -.38, zc), .008, 8), 'chrome')
        for x in (.5, .72): k(rod((x, -.345, zc), (x, -.38, zc), .006, 6), 'chrome')
        k(B(.08, .003, .035, .61, -.347, zc - .07), 'paper')
    # Werkzeugkiste + Karton unten
    k(B(.5, .26, .2, -.5, 0, .205), 'prop_orange', bev=(.012, 2)); k(B(.51, .27, .02, -.5, 0, .35), 'frame_dark', bev=(.004, 1))
    k(rod((-.62, 0, .43), (-.38, 0, .43), .012, 8), 'frame_dark')
    for x in (-.62, -.38): k(rod((x, 0, .405), (x, 0, .43), .01, 6), 'frame_dark')
    for x in (-.7, -.3): k(B(.04, .006, .05, x, -.133, .3), 'latch')
    k(B(.34, .3, .22, .0, .05, .205), 'cardboard', bev=(.006, 1)); k(B(.345, .06, .002, .0, .05, .425), 'prop_tape')
    # Lochwand mit Rahmen und Lichtleiste
    for x in (-.97, .97): k(B(.05, .05, 2.05 - T, x, .375, T), 'steel_blue', bev=(.005, 1))
    k(B(1.99, .05, .05, 0, .375, 2.0), 'steel_blue', bev=(.005, 1))
    k(BX(-.945, .945, .37, .385, T, 1.995), 'pegboard', bev=(.003, 1))
    k(dots_y([(x, z) for x in frange(-.91, .91, .065) for z in frange(.99, 1.95, .065)], .3685, .0045), 'frame_dark')
    k(B(1.8, .16, .05, 0, .29, 2.0), 'frame_dark', bev=(.006, 1)); k(CY(.016, 1.6, (0, .29, 1.992), 'X', seg=8), 'light_warm')
    for x in (-.8, .8): k(B(.03, .1, .03, x, .34, 2.01), 'frame_dark')
    def peg(x, z, L=.05):
        k(rod((x, .37, z), (x, .37 - L, z), .004, 6), 'chrome'); k(rod((x, .37 - L, z), (x, .37 - L - .005, z + .012), .004, 6), 'chrome')
    # Hammer
    k(B(.032, .024, .3, -.82, .35, 1.17), 'wood', bev=(.006, 1)); k(B(.032, .026, .08, -.82, .35, 1.17), 'rubber', bev=(.006, 1))
    k(B(.14, .032, .036, -.82, .35, 1.47), 'gun_metal', bev=(.005, 1)); k(B(.03, .03, .05, -.89, .35, 1.47), 'gun_metal', bev=(.004, 1))
    peg(-.86, 1.45); peg(-.78, 1.45)
    # Schraubendreher in Halteleiste
    k(B(.24, .05, .016, -.6, .345, 1.6), 'frame_dark', bev=(.003, 1))
    for i, (x, c) in enumerate(((-.68, 'gun_orange'), (-.63, 'sign_red'), (-.58, 'hazard_y'), (-.53, 'prop_bin'))):
        k(CY(.014, .11, (x, .34, 1.676), seg=8), c, bev=(.004, 1)); k(CY(.004, .14, (x, .34, 1.55), seg=6), 'gun_steel')
    # Maulschlüssel-Satz
    for i in range(5):
        x = -.42 + i * .05; L = .13 + i * .025; ztop = 1.5
        k(B(.016, .006, L, x, .362, ztop - L), 'gun_steel', bev=(.002, 1))
        k(torus(.016 + i * .002, .005, at=(x, .362, ztop + .012), seg=10, seg2=4, axis='Y'), 'gun_steel')
        k(B(.04 + i * .004, .006, .025, x, .362, ztop - L - .02), 'gun_steel'); peg(x, ztop + .012, .03)
    # Zange
    for s in (-1, 1):
        k(bar((-.08 + s * .025, .36, 1.22), (-.08 + s * .004, .36, 1.39), .014, .008), 'sign_red', bev=(.003, 1))
        k(bar((-.08 + s * .004, .36, 1.39), (-.08 - s * .006, .36, 1.46), .012, .008), 'gun_metal')
    k(CY(.008, .02, (-.08, .36, 1.39), 'Y', seg=8), 'gun_steel'); peg(-.1, 1.45); peg(-.06, 1.45)
    # Bügelsäge
    k(B(.34, .012, .016, .2, .36, 1.82), 'gun_steel'); k(B(.012, .012, .12, .03, .36, 1.71), 'gun_steel')
    k(B(.012, .012, .12, .37, .36, 1.71), 'gun_steel'); k(B(.34, .004, .02, .2, .36, 1.71), 'steel_grey')
    k(B(.03, .025, .1, .015, .36, 1.62), 'prop_orange', bev=(.006, 1)); peg(.1, 1.81); peg(.3, 1.81)
    # Maßband, Klemmbrett
    k(B(.07, .035, .07, .2, .35, 1.36), 'hazard_y', bev=(.01, 2)); k(CY(.018, .006, (.2, .332, 1.395), 'Y'), 'frame_dark'); peg(.2, 1.44)
    k(B(.18, .008, .25, .02, .362, 1.02), 'wood_d', bev=(.003, 1)); k(B(.16, .004, .2, .02, .356, 1.03), 'paper')
    k(B(.06, .012, .025, .02, .355, 1.25), 'gun_steel', bev=(.003, 1)); peg(.02, 1.29)
    for i in range(5): k(B(.12, .002, .006, .02, .353, 1.18 - i * .03), 'frame_dark')
    # Ablage mit Kleinteilekästen
    k(B(.5, .14, .015, .65, .3, 1.55), 'steel_grey', bev=(.003, 1))
    for x in (.45, .85): k(bar((x, .37, 1.47), (x, .24, 1.55), .015, .01, nh=(1, 0, 0)), 'steel_grey')
    for i in range(4):
        bm = B(.11, .12, .075, .5 + i * .1, .3, 1.565); recess(bm, (0, 0, 1), .008, .06); k(bm, 'prop_bin', bev=(.004, 1))
        k(B(.06, .003, .02, .5 + i * .1, .239, 1.6), 'paper')
    # Steckdosenleiste + Kabel
    k(B(.36, .04, .045, .56, .35, .935), 'paint_w', bev=(.006, 1))
    k(dots_y([(.42 + i * .07, .957) for i in range(5)], .3295, .01), 'frame_dark'); k(B(.02, .003, .015, .72, .329, .95), 'sign_red')
    # Schraubstock (Mitte hinten)
    vy = .19
    k(B(.18, .2, .025, 0, vy, T), 'prop_vise', bev=(.006, 1)); k(CY(.085, .025, (0, vy, T + .0375)), 'prop_vise', bev=(.005, 1))
    k(B(.12, .26, .07, 0, vy - .01, T + .05), 'prop_vise', bev=(.012, 2))
    k(B(.19, .07, .1, 0, vy + .09, T + .1), 'prop_vise', bev=(.012, 2)); k(B(.19, .07, .09, 0, vy - .06, T + .1), 'prop_vise', bev=(.012, 2))
    k(B(.18, .012, .05, 0, vy + .05, T + .15), 'gun_steel'); k(B(.18, .012, .05, 0, vy - .02, T + .15), 'gun_steel')
    k(dots_y([(x, T + .175) for x in frange(-.08, .08, .02)], vy - .0265, .003, .02), 'frame_dark')
    k(B(.1, .06, .03, 0, vy + .1, T + .2), 'gun_steel', bev=(.006, 1))
    k(CY(.014, .16, (0, vy - .14, T + .135), 'Y', seg=8), 'gun_steel')
    k(CY(.006, .22, (0, vy - .2, T + .135), 'X', seg=6), 'gun_steel')
    for x in (-.11, .11): k(CY(.013, .02, (x, vy - .2, T + .135), 'X', seg=8), 'gun_steel')
    # Arbeitsmatte, Teileschale, Ablagematte
    k(B(.9, .36, .005, 0, -.13, T), 'prop_mat', bev=(.002, 1))
    for x in frange(-.4, .4, .1): k(B(.002, .3, .001, x, -.13, T + .005), 'paint_w')
    k(B(.44, .32, .006, -.7, -.08, T), 'prop_orange', bev=(.002, 1))
    for (sx, sy, x, y) in ((.44, .012, -.7, -.234), (.44, .012, -.7, .074), (.012, .32, -.914, -.08), (.012, .32, -.486, -.08)):
        k(B(sx, sy, .04, x, y, T), 'prop_orange', bev=(.004, 1))
    k(B(.44, .36, .008, .72, -.1, T), 'rubber', bev=(.003, 1))
    # Ölkanne, Lappen
    k(CY(.045, .1, (.62, .25, T + .05), seg=12), 'sign_red', bev=(.006, 1)); k(CY(.02, .04, (.62, .25, T + .12), seg=8, r2=.008), 'gun_steel')
    k(rod((.62, .25, T + .13), (.53, .2, T + .17), .004, 6), 'gun_steel')
    k(jitter(B(.18, .13, .025, .4, .22, T), .006, seed=3), 'paper', bev=(.008, 1))
    # Klemmleuchte links hinten
    lx, ly = -.42, .33
    k(B(.05, .06, .08, lx, ly, T - .03), 'frame_dark', bev=(.005, 1))
    j1 = Vector((lx, ly, T + .06)); j2 = Vector((lx + .06, ly - .18, T + .5)); j3 = Vector((lx + .26, ly - .38, T + .52))
    k(rod(j1, j2, .009, 8), 'gun_orange'); k(rod(j2, j3, .009, 8), 'gun_orange')
    for j in (j1, j2): k(CY(.018, .03, j, 'X', seg=8), 'frame_dark')
    k(rod(j3, j3 + Vector((0, 0, -.04)), .008, 6), 'frame_dark')
    shade = j3 + Vector((0, 0, -.14))
    k(cyl(.08, .11, at=tuple(shade), seg=14, r2=.03), 'gun_orange', bev=(.004, 1))
    k(CY(.072, .006, shade - Vector((0, 0, .003)), seg=14), 'light_warm')
    k(tube([j1 + Vector((0, .02, -.02)), (lx + .02, .355, T + .02), (-.1, .358, T + .02), (.2, .356, T + .03), (.4, .352, .94)], .005, 6), 'rubber')
    mark('m_tray', (-.7, -.08, T + .006), r); mark('m_vise', (0, -.13, T + .005), r); mark('m_out', (.72, -.1, T + .008), r)
    mark('light_bench', tuple(shade - Vector((0, 0, .02))), r, color='#ffe2a8', power=60, kind='spot')
    k.done('p_bench.body', r)
    colx(r, -1, 1, -.4, .4, T - .05, T); colx(r, -.98, .98, -.38, .38, 0, T - .05); colx(r, -1, 1, .33, .4, T, 2.05)
    colx(r, -.1, .1, vy - .1, vy + .13, T, T + .22)
    return r

# ================================================================ p_pack
def pallet(k, x, y, z=0.0, rz=0.0):
    parts = []
    for py in (-.33, 0, .33): parts.append((B(1.2, .1, .022, 0, py, 0), 'wood_d'))
    for px in (-.53, 0, .53):
        for py in (-.33, 0, .33): parts.append((B(.145, .1, .078, px, py, .022), 'wood_d'))
        parts.append((B(.145, .8, .022, px, 0, .1), 'wood'))
    for i, py in enumerate((-.3275, -.165, 0, .165, .3275)): parts.append((B(1.2, .145 if i % 2 == 0 else .1, .022, 0, py, .122), 'wood'))
    for bm, m in parts:
        if rz: R(bm, rz)
        k(move(bm, (x, y, z)), m, bev=(.004, 1))

def build_pack():
    r = root('p_pack', kind='pack'); k = Kit('pack'); H = .80
    for x in (-.8, .8):
        for y in (-.45, .45):
            k(B(.06, .06, H - .09, x, y, .01), 'steel_blue', bev=(.006, 2)); k(CY(.03, .012, (x, y, .006), seg=10), 'rubber')
    for y in (-.5, .5): k(B(1.76, .05, .1, 0, y, H - .08), 'prop_orange', bev=(.006, 2))
    for x in (-.82, .82): k(B(.05, 1.0, .06, x, 0, H - .09), 'steel_blue', bev=(.005, 1))
    for y in (-.45, .45): k(B(1.54, .04, .04, 0, y, .24), 'steel_blue', bev=(.004, 1))
    for x in frange(-.78, .78, .12):
        k(CY(.026, .93, (x, 0, H - .026), 'Y', seg=12), 'steel_grey', bev=(.004, 1))
        for y in (-.472, .472): k(CY(.01, .02, (x, y, H - .026), 'Y', seg=6), 'frame_dark')
    k(B(.05, .9, .07, .86, 0, H), 'prop_orange', bev=(.008, 2))
    k(B(.054, .004, .05, .86, -.452, H + .01), 'hazard_k')
    pallet(k, 0, 0, 0)
    for i in range(6):
        k(B(1.1 - (i % 2) * .02, .72 - (i % 3) * .01, .028, (i % 2) * .01 - .005, (i % 3) * .006, .144 + i * .028), 'cardboard' if i % 2 else 'cardboard_d', bev=(.003, 1))
    for x in (-.35, .35): k(B(.03, .74, .175, x, 0, .143), 'frame_dark')
    # Rückwand-Galgen mit Ablage
    for x in (-.82, .82): k(B(.05, .05, 1.78, x, .53, 0), 'steel_blue', bev=(.005, 1))
    k(B(1.69, .05, .05, 0, .53, 1.73), 'steel_blue', bev=(.005, 1))
    k(B(1.4, .26, .02, .15, .585, 1.25), 'wood', bev=(.004, 1))
    for x in (-.5, .8): k(bar((x, .55, 1.12), (x, .7, 1.25), .02, .012, nh=(1, 0, 0)), 'steel_blue')
    # Etikettendrucker
    k(B(.22, .22, .14, .5, .585, 1.27), 'paint_w', bev=(.014, 2)); k(B(.226, .226, .03, .5, .585, 1.38), 'frame_dark', bev=(.006, 1))
    k(B(.12, .01, .006, .5, .474, 1.33), 'frame_dark'); k(B(.08, .06, .002, .5, .445, 1.33), 'paper')
    k(B(.06, .004, .035, .44, .474, 1.29), 'screen'); k(CY(.008, .006, (.56, .473, 1.305), 'Y', seg=8), 'prop_green')
    k(tube([(.62, .65, 1.28), (.7, .65, 1.26), (.8, .56, 1.2), (.82, .505, 1.0), (.82, .505, .2)], .005), 'rubber')
    # Klebebandrollen, Packpapier-Rolle
    for i, (x, z) in enumerate(((.1, 1.27), (.1, 1.32), (-.05, 1.27))):
        k(CY(.055, .048, (x, .6, z + .024), seg=14), 'prop_tape', bev=(.004, 1)); k(CY(.038, .05, (x, .6, z + .024), seg=12), 'cardboard_d')
    k(CY(.07, 1.3, (-.05, .6, 1.58), 'X', seg=14), 'cardboard', bev=(.006, 1)); k(CY(.012, 1.6, (0, .6, 1.58), 'X', seg=6), 'gun_steel')
    for x in (-.8, .8): k(B(.02, .12, .04, x, .57, 1.56), 'steel_blue')
    k(B(.9, .002, .2, -.1, .53, 1.36), 'cardboard')
    # Klemmbrett am Pfosten
    k(B(.18, .008, .24, -.62, .5, 1.12), 'wood_d', bev=(.003, 1)); k(B(.16, .004, .2, -.62, .495, 1.13), 'paper')
    k(B(.06, .012, .025, -.62, .494, 1.34), 'gun_steel')
    for i in range(5): k(B(.12, .002, .006, -.62, .492, 1.28 - i * .03), 'frame_dark')
    # Seitenablage mit Klebebandabroller (vorn rechts)
    k(B(.3, .4, .015, 1.0, -.22, H - .025), 'steel_grey', bev=(.003, 1)); k(bar((.83, -.4, H - .2), (1.1, -.4, H - .025), .02, .012, nh=(0, 1, 0)), 'steel_grey')
    gx, gy, gz = 1.0, -.22, H - .01
    k(B(.04, .14, .03, gx, gy, gz), 'frame_dark', bev=(.006, 1))
    k(bar((gx, gy - .02, gz + .02), (gx, gy - .03, gz + .16), .03, .03), 'sign_red', bev=(.006, 1))
    k(CY(.06, .05, (gx, gy + .06, gz + .1), 'X', seg=14), 'prop_tape', bev=(.004, 1)); k(CY(.04, .052, (gx, gy + .06, gz + .1), 'X', seg=12), 'cardboard_d')
    k(B(.05, .01, .05, gx, gy + .125, gz + .03), 'gun_steel'); k(dots_y([(gx - .02 + i * .01, gz + .055) for i in range(5)], gy + .119, .003), 'frame_dark')
    mark('m_case', (0, 0, H), r)
    k.done('p_pack.body', r)
    colx(r, -.6, .6, -.4, .4, 0, .33); colx(r, -.88, .88, -.53, .53, H - .1, H); colx(r, -.85, .85, -.48, .48, .33, H - .1)
    colx(r, -.85, .85, .5, .72, H, 1.78); colx(r, .85, 1.15, -.42, -.02, H - .03, H + .2)
    return r

# ================================================================ p_desk
def build_desk():
    r = root('p_desk', kind='desk'); k = Kit('desk'); T = .75
    k(B(1.6, .8, .03, 0, 0, T - .03), 'prop_desk', bev=(.008, 2)); k(B(1.61, .81, .008, 0, 0, T - .034), 'frame_dark', bev=(.003, 1))
    k(B(.06, .72, .035, -.76, 0, 0), 'frame_dark', bev=(.006, 1)); k(B(.06, .06, T - .07, -.76, 0, .035), 'frame_dark', bev=(.006, 1))
    k(B(.05, .7, .03, -.76, 0, T - .06), 'frame_dark', bev=(.004, 1))
    k(BX(.3, .78, -.37, .37, 0, T - .035), 'steel_grey', bev=(.01, 2))
    for z0, z1 in ((.02, .4), (.41, .56), (.57, .7)):
        k(BX(.31, .77, -.382, -.37, z0, z1), 'steel_grey', bev=(.004, 1))
        k(rod((.48, -.4, z1 - .04), (.6, -.4, z1 - .04), .007, 8), 'frame_dark')
        for x in (.48, .6): k(rod((x, -.382, z1 - .04), (x, -.4, z1 - .04), .005, 6), 'frame_dark')
    k(CY(.01, .01, (.72, -.385, .68), 'Y', seg=8), 'chrome')
    k(BX(-.73, .3, .33, .35, .3, T - .035), 'steel_grey', bev=(.004, 1))
    k(tube([(.0, .36, T - .04), (.05, .37, .5), (.0, .37, .2), (-.3, .3, .01)], .015, 8), 'frame_dark')
    # Monitor
    k(B(.24, .17, .012, 0, .2, T), 'frame_dark', bev=(.004, 1)); k(B(.05, .03, .3, 0, .24, T + .01), 'frame_dark', bev=(.006, 1))
    k(BX(-.3, .3, .15, .19, T + .12, T + .48), 'frame_dark', bev=(.01, 2)); k(B(.32, .07, .2, 0, .2, T + .2), 'frame_dark', bev=(.02, 2))
    k(CY(.006, .004, (.26, .149, T + .135), 'Y', seg=8), 'prop_green')
    scr = obj('p_desk.screen', BX(-.282, .282, .147, .151, T + .14, T + .465), 'screen', parent=r)
    mark('m_screen', (0, .146, T + .3025), r, w=.564, h=.325)
    # Tastatur, Maus
    kb = B(.44, .15, .02, 0, -.17, T); R(kb, .05, 'X', cent=(0, -.17, T)); k(kb, 'frame_dark', bev=(.005, 1))
    for row in range(5):
        y = -.225 + row * .028; z = T + .02 + row * .0014
        keys = 15 if row < 4 else 1
        for i in range(keys):
            if row == 4: k(B(.16, .022, .012, -.03, y, z), 'prop_keycap', bev=(.002, 1)); break
            k(B(.022, .022, .012, -.196 + i * .028, y, z), 'prop_keycap')
    k(B(.26, .22, .003, .34, -.15, T), 'prop_mat', bev=(.002, 1))
    ms = dome(.032, at=(.36, -.15, T + .003), seg=10, rings=3, h=.028); bmesh.ops.scale(ms, vec=(1, 1.6, 1), verts=ms.verts)
    k(ms, 'frame_dark')
    k(tube([(.36, -.1, T + .01), (.34, 0, T + .005), (.2, .25, T + .005), (.15, .35, T)], .003), 'frame_dark')
    # PC-Tower
    k(BX(-.66, -.46, -.25, .25, .02, .47), 'frame_dark', bev=(.012, 2))
    for x in (-.64, -.48):
        for y in (-.22, .22): k(CY(.012, .02, (x, y, .01), seg=8), 'rubber')
    k(dots_y([(x, z) for x in frange(-.63, -.49, .02) for z in frange(.08, .3, .02)], -.2515, .004), 'gun_metal')
    k(CY(.012, .006, (-.56, -.253, .42), 'Y', seg=10), 'gun_steel'); k(CY(.004, .004, (-.6, -.254, .42), 'Y', seg=6), 'screen')
    for x in (-.53, -.5): k(B(.012, .002, .005, x, -.253, .38), 'rubber')
    # Lampe, Ordner, Papiere, Tasse, Telefon
    k(CY(.07, .02, (.62, .25, T + .01), seg=14), 'frame_dark', bev=(.004, 1))
    a1 = Vector((.62, .25, T + .02)); a2 = Vector((.58, .3, T + .38)); a3 = Vector((.42, .12, T + .45))
    k(rod(a1, a2, .008, 8), 'chrome'); k(rod(a2, a3, .008, 8), 'chrome'); k(CY(.015, .025, a2, 'X', seg=8), 'frame_dark')
    k(cyl(.07, .1, at=tuple(a3 - Vector((0, 0, .1))), seg=14, r2=.025), 'prop_enamel', bev=(.004, 1))
    k(CY(.062, .006, a3 - Vector((0, 0, .102)), seg=14), 'light_warm')
    for i, c in enumerate(('sign_red', 'prop_bin', 'gun_od', 'frame_dark')):
        k(B(.05, .28, .31, -.72 + i * .055, .2, T), c, bev=(.006, 1)); k(B(.03, .003, .12, -.72 + i * .055, .059, T + .14), 'paper')
        k(CY(.012, .004, (-.72 + i * .055, .058, T + .06), 'Y', seg=8), 'gun_steel')
    for i in range(4):
        bm = B(.21, .297, .004, -.4, -.05, T + i * .004); R(bm, .08 * (i - 1.5), cent=(-.4, -.05, 0)); k(bm, 'paper')
    k(CY(.04, .1, (.5, -.05, T + .05), seg=14), 'paint_w', bev=(.006, 1)); k(CY(.034, .002, (.5, -.05, T + .09), seg=12), 'wood_d')
    k(torus(.028, .007, at=(.545, -.05, T + .05), seg=10, seg2=5, axis='Y'), 'paint_w')
    k(B(.18, .2, .05, -.35, .25, T), 'frame_dark', bev=(.012, 2)); k(B(.2, .06, .035, -.35, .2, T + .05), 'frame_dark', bev=(.012, 2))
    k(dots_y([(-.38 + (i % 3) * .03, T + .02 + (i // 3) * .012) for i in range(9)], .149, .006, .004), 'prop_keycap')
    # Bürostuhl (vor dem Tisch, leicht gedreht)
    cx, cy, a = .05, -.62, .25
    def ch(bm, m, bev=None):
        R(bm, a, 'Z'); k(move(bm, (cx, cy, 0)), m, bev=bev)
    for i in range(5):
        ang = 2 * PI * i / 5; e = Vector((math.cos(ang) * .3, math.sin(ang) * .3, .07))
        ch(bar((0, 0, .1), e, .04, .03, nh=(0, 0, 1)), 'frame_dark', (.006, 1))
        ch(CY(.025, .03, e + Vector((0, 0, -.045)), 'Y', seg=10), 'rubber')
    ch(CY(.04, .08, (0, 0, .1), seg=10), 'frame_dark'); ch(CY(.022, .3, (0, 0, .25), seg=10), 'chrome')
    ch(B(.3, .3, .03, 0, 0, .4), 'frame_dark', bev=(.006, 1)); ch(B(.48, .46, .08, 0, 0, .43), 'prop_fabric', bev=(.03, 2))
    ch(bar((0, -.2, .43), (0, -.26, .62), .06, .025), 'frame_dark', bev=(.005, 1))
    bk = B(.44, .07, .5, 0, -.27, .6); R(bk, -.12, 'X', cent=(0, -.27, .6)); ch(bk, 'prop_fabric', (.03, 2))
    for s in (-1, 1):
        ch(B(.03, .04, .2, s * .23, -.02, .45), 'frame_dark', bev=(.005, 1)); ch(B(.06, .26, .03, s * .23, .02, .65), 'rubber', bev=(.01, 2))
    k.done('p_desk.body', r)
    colx(r, -.8, .8, -.4, .4, 0, T); colx(r, -.32, .32, .14, .26, T, T + .48)
    col(r, .62, .62, 1.0, (cx, cy - .04, .5), rz=a)
    return r

# ================================================================ p_safe
def build_safe():
    r = root('p_safe', kind='safe'); k = Kit('safe')
    X, Y0, Y1, H, t = .45, -.30, .35, 1.5, .07
    body = BX(-X, X, Y0, Y1, .04, H); recess(body, (0, -1, 0), t, .55); k(body, 'prop_safe', bev=(.012, 2))
    k(BX(-.42, .42, -.27, .32, 0, .045), 'frame_dark', bev=(.006, 1))
    for z in (.5, 1.0):
        for sx in (-1, 1): k(BX(sx * X, sx * (X + .003), Y0 + .02, Y1 - .02, z, z + .01), 'brass')
        k(BX(-X + .02, X - .02, Y1, Y1 + .003, z, z + .01), 'brass')
    for sx in (-1, 1): k(BX(sx * X, sx * (X + .01), -.1, .2, .1, .14), 'frame_dark', bev=(.004, 1))
    zf = .04 + t
    k(BX(-.38, .38, -.29, .25, zf, zf + .015), 'prop_felt'); k(BX(-.38, .38, .235, .25, zf, H - t), 'prop_felt')
    for z in (.55, 1.0):
        k(BX(-.38, .38, -.28, .235, z, z + .02), 'steel_grey', bev=(.004, 1))
        for x in (-.37, .37): k(BX(x - .01, x + .01, -.2, .2, z - .025, z), 'steel_grey')
    for x in (-.25, .25): k(CY(.018, .01, (x, .1, zf + .015), seg=6), 'gun_steel')
    for z in (.47, 1.27): k(CY(.022, .12, (-.445, -.33, z + .06)), 'chrome'); k(BX(-.452, -.44, -.33, -.3, z, z + .12), 'prop_safe')
    for z in (.2, 1.3): k(rod((X, .0, z), (X + .035, .0, z), .01, 6), 'gun_steel')
    mark('m_shelf_0', (0, -.02, zf + .015), r); mark('m_shelf_1', (0, -.02, .57), r); mark('m_shelf_2', (0, -.02, 1.02), r)
    k.done('p_safe.body', r)
    # Tür (Scharnier links vorn)
    d = Kit('safedoor')
    dp = BX(-.43, .43, -.355, -.30, .055, 1.49); recess(dp, (0, -1, 0), .07, .012); d(dp, 'prop_safe', bev=(.012, 2))
    d(BX(-.37, .37, -.30, -.25, zf + .01, H - t - .01), 'prop_safe', bev=(.006, 1))
    d(BX(-.35, .35, -.252, -.248, zf + .04, H - t - .04), 'gun_metal')
    for z in (.3, .62, .94, 1.26): d(CY(.02, .1, (.4, -.275, z), 'X', seg=10), 'chrome')
    for z in (.35, 1.15): d(CY(.022, .12, (-.445, -.33, z)), 'chrome'); d(BX(-.445, -.4, -.345, -.315, z - .06, z + .06), 'prop_safe')
    wc = Vector((.12, -.36, .74))
    d(CY(.045, .05, wc + Vector((0, -.02, 0)), 'Y', seg=12), 'chrome', bev=(.004, 1))
    for i in range(3):
        a = PI / 2 + 2 * PI * i / 3; e = wc + Vector((math.cos(a) * .13, -.04, math.sin(a) * .13))
        d(rod(wc + Vector((0, -.04, 0)), e, .011, 8), 'chrome'); d(CY(.022, .05, e, 'Y', seg=10), 'frame_dark', bev=(.005, 1))
    dc = Vector((.12, -.36, 1.08))
    d(CY(.08, .012, dc + Vector((0, -.006, 0)), 'Y', seg=20), 'chrome'); d(CY(.064, .03, dc + Vector((0, -.02, 0)), 'Y', seg=20), 'frame_dark', bev=(.006, 1))
    d(CY(.028, .03, dc + Vector((0, -.045, 0)), 'Y', seg=12), 'chrome', bev=(.004, 1))
    d(dots_y([(dc.x + math.cos(2 * PI * i / 20) * .052, dc.z + math.sin(2 * PI * i / 20) * .052) for i in range(20)], dc.y - .0351, .002, .004), 'paint_w')
    d(B(.006, .004, .012, dc.x, dc.y - .09, dc.z + .074), 'sign_red')
    d(CY(.025, .01, (.12, -.36, .45), 'Y', seg=12), 'brass'); d(B(.006, .004, .02, .12, -.366, .44), 'frame_dark')
    d(B(.24, .006, .08, .12, -.358, 1.3), 'brass', bev=(.002, 1))
    for i in range(3): d(B(.18 - i * .04, .002, .006, .12, -.3615, 1.36 - i * .02), 'gun_metal')
    for x in (-.37, .37):
        for z in (.12, 1.42): d(CY(.012, .008, (x, -.356, z), 'Y', seg=8), 'chrome')
    for (x0, x1, z0, z1) in ((-.34, .34, .145, .152), (-.34, .34, 1.393, 1.4), (-.34, -.333, .145, 1.4), (.333, .34, .145, 1.4)):
        d(BX(x0, x1, -.3435, -.3405, z0, z1), 'brass')
    door = d.done('p_safe.door', r, pivot=(-.445, -.33, 0), part='door', hinge='left', axis='z', open=-1.75)
    col(door, .86, .1, 1.44, (0, -.305, .77))
    colx(r, -X, -X + t, Y0, Y1, 0, H); colx(r, X - t, X, Y0, Y1, 0, H); colx(r, -X + t, X - t, Y1 - .1, Y1, 0, H)
    colx(r, -X + t, X - t, Y0, Y1 - .1, H - t, H); colx(r, -X + t, X - t, Y0, Y1 - .1, 0, zf + .015)
    for z in (.55, 1.0): colx(r, -X + t, X - t, Y0 + .02, Y1 - .1, z, z + .02)
    return r

# ================================================================ p_chute
def build_chute():
    r = root('p_chute', kind='chute'); k = Kit('chute')
    Z0, ZC, ZF, ZT = 3.2, 3.6, 6.2, 7.0; W, D, t = 1.5, 1.05, .04; CW, CD = 1.62, 1.17
    k(rshell(CW, CD, CW, CD, Z0, ZC, .1), 'hazard_y', bev=(.012, 2))
    def band(w, d, z0, h, out=.0):
        off = 0.0
        for o, u, n, L in (((-w / 2, -d / 2, z0), (1, 0, 0), (0, -1, 0), w), ((w / 2, -d / 2, z0), (0, 1, 0), (1, 0, 0), d),
                           ((w / 2, d / 2, z0), (-1, 0, 0), (0, 1, 0), w), ((-w / 2, d / 2, z0), (0, -1, 0), (-1, 0, 0), d)):
            hazard(k, Vector(o) + Vector(n) * out, u, (0, 0, 1), n, L, h, .11, off, base=False); off += L
    band(CW, CD, Z0 + .04, .32)
    k(rshell(W, D, W, D, ZC, ZF, t), 'hazard_y', bev=(.008, 2))
    band(W, D, 4.9, .3)
    k(rshell(W, D, 2.1, 1.6, ZF, ZT, t), 'hazard_y', bev=(.008, 2))
    k(rshell(2.3, 1.8, 2.3, 1.8, ZT, ZT + .06, .2), 'frame_dark', bev=(.008, 1))
    for z in (ZC, 4.6, 5.6, ZF):
        k(rshell(W + .08, D + .08, W + .08, D + .08, z - .03, z + .03, .06), 'frame_dark', bev=(.006, 1))
        for x in frange(-W / 2 + .06, W / 2 - .06, .18):
            k(rivet((x, -(D + .08) / 2, z), '-y'), 'steel_grey'); k(rivet((x, (D + .08) / 2, z), '+y'), 'steel_grey')
        for y in frange(-D / 2 + .06, D / 2 - .06, .18):
            k(rivet(((W + .08) / 2, y, z), '+x'), 'steel_grey'); k(rivet((-(W + .08) / 2, y, z), '-x'), 'steel_grey')
    for sx in (-1, 1):
        for sy in (-1, 1): k(B(.06, .06, ZF - ZC, sx * W / 2, sy * D / 2, ZC), 'frame_dark', bev=(.005, 1))
    for x in frange(-W / 2 + .1, W / 2 - .1, .2):
        for z in (Z0 + .02, ZC - .02): k(rivet((x, -CD / 2, z), '-y', .01), 'steel_grey')
    for o_, n_, ax in (((0, -D / 2), '-y', 'x'), ((0, D / 2), '+y', 'x'), ((W / 2, 0), '+x', 'y'), ((-W / 2, 0), '-x', 'y')):
        nv = {'-y': (0, -1, 0), '+y': (0, 1, 0), '+x': (1, 0, 0), '-x': (-1, 0, 0)}[n_]
        for z0, z1 in ((ZC + .03, 4.57), (4.63, 4.9), (5.2, 5.57), (5.63, ZF - .03)):
            if n_ == '-y' and z0 < 4.6: continue
            c = Vector((o_[0], o_[1], 0)) + Vector(nv) * .006
            k(BX(c.x - (.02 if ax == 'x' else .006), c.x + (.02 if ax == 'x' else .006), c.y - (.006 if ax == 'x' else .02), c.y + (.006 if ax == 'x' else .02), z0, z1), 'hazard_y', bev=(.004, 1))
            for z in frange(z0 + .08, z1 - .05, .16): k(rivet(tuple(c + Vector(nv) * .006 + Vector((0, 0, z))), n_, .009), 'steel_grey')
    # Warnschild mit Pfeil
    k(B(.4, .008, .5, 0, -D / 2 - .004, 3.85), 'paint_w', bev=(.004, 1))
    k(B(.36, .01, .02, 0, -D / 2 - .005, 4.31), 'sign_red'); k(B(.36, .01, .02, 0, -D / 2 - .005, 3.87), 'sign_red')
    k(plate([(-.05, .2), (.05, .2), (.05, .09), (.11, .09), (0, -.06), (-.11, .09), (-.05, .09)], (0, -D / 2 - .009, 3.96), (1, 0, 0), (0, 0, 1), (0, -1, 0), .004), 'hazard_k')
    for x in (-.16, .16):
        for z in (3.9, 4.3): k(rivet((x, -D / 2 - .009, z), '-y', .008), 'steel_grey')
    # Rundumleuchte + Kabelrohr
    bx = CW / 2
    k(B(.1, .14, .03, bx + .05, 0, 3.62), 'frame_dark', bev=(.004, 1)); k(CY(.05, .04, (bx + .07, 0, 3.67), seg=12), 'frame_dark')
    k(dome(.045, at=(bx + .07, 0, 3.69), seg=12, rings=3, h=.08), 'prop_amber'); k(CY(.047, .03, (bx + .07, 0, 3.705), seg=12), 'prop_amber')
    k(tube([(bx + .03, .05, 3.64), (W / 2 + .03, .08, 3.75), (W / 2 + .03, .08, 6.1), (W / 2 + .2, .08, 6.6), (1.12, .08, ZT)], .012), 'frame_dark')
    # Abhängung (Streben zur Decke)
    for s in (-1, 1):
        k(rod((s * (W / 2 + .03), 0, 5.6), (s * 1.45, 0, ZT + .05), .018, 8), 'frame_dark')
        k(B(.2, .2, .02, s * 1.45, 0, ZT + .04), 'frame_dark', bev=(.004, 1))
        k(B(.06, .1, .12, s * (W / 2 + .03), 0, 5.54), 'frame_dark', bev=(.004, 1))
    for x in (-.55, -.2, .2, .55): k(B(.1, .05, .05, x, CD / 2 + .02, Z0 + .02), 'frame_dark', bev=(.004, 1))
    mark('m_drop', (0, 0, Z0), r)
    k.done('p_chute.body', r)
    # Klappe (Scharnier hinten an der Mündung, öffnet nach unten)
    f = Kit('flap'); hy = CD / 2
    f(BX(-CW / 2 + .01, CW / 2 - .01, -hy + .01, hy - .02, Z0 - .03, Z0 - .006), 'steel_grey', bev=(.006, 1))
    hazard(f, (-CW / 2 + .02, hy - .03, Z0 - .03), (1, 0, 0), (0, -1, 0), (0, 0, -1), CW - .04, CD - .05, .11, base=True)
    for x in (-.4, .4): f(B(.05, CD - .12, .03, x, -.02, Z0 - .006), 'frame_dark', bev=(.004, 1))
    for x in (-.5, .0, .5): f(CY(.022, .22, (x, hy, Z0 - .018), 'X', seg=10), 'gun_steel')
    f(rod((0, -hy + .02, Z0 - .02), (0, -hy - .04, Z0 - .02), .01, 6), 'gun_steel'); f(CY(.02, .2, (0, -hy - .04, Z0 - .02), 'X', seg=8), 'rubber')
    flap = f.done('p_chute.flap', r, pivot=(0, hy, Z0 - .018), part='flap', axis='x', open=1.45)
    col(flap, CW, CD, .03, (0, 0, Z0 - .02))
    colx(r, -CW / 2, CW / 2, -CD / 2, -CD / 2 + .1, Z0, ZT); colx(r, -CW / 2, CW / 2, CD / 2 - .1, CD / 2, Z0, ZT)
    colx(r, -CW / 2, -CW / 2 + .1, -CD / 2 + .1, CD / 2 - .1, Z0, ZT); colx(r, CW / 2 - .1, CW / 2, -CD / 2 + .1, CD / 2 - .1, Z0, ZT)
    return r

# ================================================================ p_chute_panel
# Schaltpult für den Lieferschacht: Standfuß, schräges Bedienfeld (24°), Instrumentenbrücke hinten, großer Hebel (Teil lever,
# Drehachse x, pull = Winkel bis „gezogen“, positiv = Knauf kommt zum Spieler), Signalsäule grün/gelb (Teil lamp).
PANEL_FA = math.radians(24); PANEL_F0 = Vector((0, -.30, .90)); PANEL_FL = .44 / math.cos(PANEL_FA)
PANEL_BZ = .90 + .44 * math.tan(PANEL_FA)
PANEL_FM = Matrix.Translation(PANEL_F0) @ Matrix.Rotation(PANEL_FA, 4, 'X')                       # Bedienfeld: x quer, y die Schräge hoch, z Normale
PANEL_BM = Matrix.Translation((0, .14, PANEL_BZ)) @ Matrix.Rotation(math.atan2(1.25 - PANEL_BZ, .03), 4, 'X')   # Instrumentenbrücke
PANEL_BL = math.hypot(.03, 1.25 - PANEL_BZ)
LEVER_R0, LEVER_PULL = .30, 1.05

def onm(bm, M):
    bmesh.ops.transform(bm, matrix=M, verts=bm.verts); return bm

def ball(r, c, seg=14):
    b1 = dome(r, seg=seg, rings=5); b2 = dome(r, seg=seg, rings=5); R(b2, PI, 'X')
    bm = bmesh.new(); me = bpy.data.meshes.new('_tmp')
    for b in (b1, b2):
        bmesh.ops.delete(b, geom=[f for f in b.faces if len(f.verts) > 4], context='FACES_ONLY')
        b.to_mesh(me); bm.from_mesh(me); b.free()
    bpy.data.meshes.remove(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    return move(bm, c)

def quads(rects, z):
    """Flache Rechtecke (cx, cy, w, h[, rz]) in der Ebene z, Normale +z – Skalen, Segmente, Schrift-Linien (2 Dreiecke je Stück)."""
    bm = bmesh.new()
    for r_ in rects:
        cx, cy, w, h = r_[:4]; a = r_[4] if len(r_) > 4 else 0.0; ca, sa = math.cos(a), math.sin(a)
        bm.faces.new([bm.verts.new((cx + dx * ca - dy * sa, cy + dx * sa + dy * ca, z)) for dx, dy in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2))])
    return bm

def ring_on(c, R_, r_, d, seg=10):
    """Ring (Torus) um die Achse d (Einheitsvektor in der y-z-Ebene) bei c – Rillen am Griff, Wellschlauch."""
    bm = torus(R_, r_, seg=seg, seg2=3, axis='Z'); R(bm, -math.atan2(d.y, d.z), 'X'); return move(bm, c)

def gauge(k, M, x, y, ang, seed=0):
    """Manometer auf einer Fläche (lokal z = Normale): Chromring, Zifferblatt, Skala mit rotem Bereich, Zeiger, Glas."""
    f = lambda bm: onm(bm, M)
    k(f(cyl(.058, .028, at=(x, y, .004), seg=16)), 'chrome', bev=(.004, 1))
    k(f(cyl(.05, .002, at=(x, y, .032), seg=16)), 'paint_w')
    tk = [(x + math.cos(a) * .041, y + math.sin(a) * .041, .0028, .011 if i % 2 == 0 else .007, a - PI / 2) for i, a in ((i, math.radians(225 - i * 33.75)) for i in range(9))]
    k(f(quads(tk[:7] + [(x, y - .022, .018, .003)], .0342)), 'frame_dark')
    k(f(quads(tk[7:] + [(x + math.cos(a) * .033, y + math.sin(a) * .033, .012, .004, a - PI / 2) for a in (math.radians(225 - (6.5 + i * .5) * 33.75) for i in range(3))], .0342)), 'gun_red')
    nb = box(.0035, .04, .0012, at=(0, .016, .0355)); rotz(nb, ang); k(f(move(nb, (x, y, 0))), 'gun_red')
    k(f(cyl(.006, .006, at=(x, y, .034), seg=8)), 'frame_dark')
    k(f(cyl(.051, .0015, at=(x, y, .043), seg=12)), 'glass')
    k(f(cyl(.01, .008, at=(x, y - .058, .004), seg=6)), 'brass')

def build_chute_panel():
    r = root('p_chute_panel', kind='chutepanel'); k = Kit('chpanel')
    F = lambda bm: onm(bm, PANEL_FM); Bm = lambda bm: onm(bm, PANEL_BM); FL, BL = PANEL_FL, PANEL_BL
    # ---- Fußplatte mit Ankerschrauben, Sockel mit Warnstreifen, Säule mit Tür
    k(B(.74, .52, .03, 0, .03, 0), 'frame_dark', bev=(.006, 1))
    for sx in (-1, 1):
        for sy in (-1, 1):
            c = (sx * .31, .03 + sy * .2, .03)
            k(cyl(.026, .012, at=c, seg=6), 'gun_steel'); k(cyl(.012, .03, at=c, seg=6), 'steel_grey')
    k(BX(-.22, .22, -.16, .26, .03, .13), 'frame_dark', bev=(.008, 1))
    hazard(k, (-.2, -.16, .045), (1, 0, 0), (0, 0, 1), (0, -1, 0), .4, .07, .035)
    k(BX(-.19, .19, -.13, .24, .13, .74), 'prop_console', bev=(.01, 2))
    door = BX(-.165, .165, -.137, -.13, .17, .70); k(door, 'prop_console', bev=(.003, 1))
    for z in (.25, .6): k(CY(.009, .05, (-.168, -.139, z), 'Z', seg=8), 'gun_steel')
    k(CY(.02, .012, (.13, -.143, .45), 'Y', seg=10), 'chrome', bev=(.002, 1)); k(B(.01, .012, .045, .13, -.152, .4275), 'frame_dark', bev=(.002, 1))
    for i in range(6): k(B(.22, .004, .009, 0, -.1385, .22 + i * .028), 'frame_dark')
    k(plate([(0, 0), (.065, 0), (.0325, .056)], (-.14, -.1372, .56), (1, 0, 0), (0, 0, 1), (0, -1, 0), .001), 'hazard_y')
    k(B(.0055, .001, .022, -.1075, -.1384, .572), 'hazard_k'); k(B(.0055, .001, .0055, -.1075, -.1384, .564), 'hazard_k')
    k(B(.09, .002, .045, .06, -.138, .6), 'stencil')
    for i in range(3): k(B(.07 - i * .015, .001, .004, .055, -.1392, .633 - i * .011), 'frame_dark')
    for sx in (-1, 1):
        for i in range(5): k(B(.004, .2, .01, sx * .1915, .055, .32 + i * .035), 'frame_dark')
        for y in (-.09, .2): k(rivet((sx * .19, y, .66), '+x' if sx > 0 else '-x', .007), 'steel_grey')
    # ---- Pultkopf: Profil (y, z) längs x extrudiert – Vorderkante, schräges Bedienfeld, Instrumentenbrücke hinten
    prof = [(-.30, .76), (-.26, .72), (.28, .72), (.30, .74), (.30, 1.23), (.28, 1.25), (.17, 1.25), (.14, PANEL_BZ), (-.30, .90)]
    k(plate(prof, (-.45, 0, 0), (0, 1, 0), (0, 0, 1), (1, 0, 0), .9), 'prop_console', bev=(.012, 2))
    for sx in (-1, 1):
        x = sx * .4505
        for i in range(6): k(B(.004, .16, .008, x, .06, .8 + i * .022), 'frame_dark')
        for (y, z) in ((-.26, .77), (.26, 1.2)): k(rivet((sx * .45, y, z), '+x' if sx > 0 else '-x', .007), 'steel_grey')
    k(F(B(.86, FL - .05, .004, 0, FL / 2 - .005, 0)), 'prop_face', bev=(.002, 1))
    for (x, s) in ((-.415, .03), (.415, .03), (-.415, FL - .04), (.415, FL - .04)): k(F(cyl(.007, .004, at=(x, s, .004), seg=6)), 'chrome')
    # ---- Hebelkulisse rechts: Seitenwangen, Endstücke, Ratschenzähne, Warnstreifen, PULL-Pfeil
    XL, S0, S1, SP = .25, .09, .40, .245; SM = (S0 + S1) / 2
    for sx in (-1, 1): k(F(B(.035, S1 - S0, .045, XL + sx * .0325, SM, .004)), 'frame_dark', bev=(.006, 1))
    for s in (S0 + .015, S1 - .015): k(F(B(.1, .03, .045, XL, s, .004)), 'frame_dark', bev=(.006, 1))
    k(F(B(.03, S1 - S0 - .06, .012, XL, SM, .004)), 'rubber')
    for i in range(11): k(F(B(.012, .011, .008, XL - .021, S0 + .04 + i * .021, .049)), 'gun_steel')
    for j, m in enumerate(('hazard_y', 'hazard_k')): k(F(quads([(XL + .0325, S0 + .02 + i * .034 + .017, .03, .034) for i in range(j, 8, 2)], .0495)), m)
    k(F(plate([(-.03, 0), (.03, 0), (.03, .035), (.05, .035), (0, .07), (-.05, .035), (-.03, .035)], (XL, S0 - .005, .0046), (-1, 0, 0), (0, -1, 0), (0, 0, 1), .001)), 'paint_w')
    for i in range(3): k(F(jitter(B(.03 + i * .012, .02, .0008, XL - .045 + i * .045, S0 - .045 + i * .01, .0042, rz=.3 * i), .004, seed=7 + i, scale_z=0)), 'gun_steel')
    # ---- Not-Aus (links hinten), Taster, Kippschalter, Schlüsselschalter, Leuchtmelder, Wahlschalter
    ex, es = -.33, .34
    k(F(B(.12, .12, .006, ex, es, .004)), 'hazard_y', bev=(.003, 1))
    k(F(quads([(ex + math.cos(a * PI / 2) * .047, es + math.sin(a * PI / 2) * .047, .03, .004, a * PI / 2 + PI / 2) for a in range(4)], .0102)), 'hazard_k')
    k(F(cyl(.034, .018, at=(ex, es, .01), seg=12)), 'frame_dark')
    k(F(cyl(.022, .02, at=(ex, es, .028), seg=12)), 'gun_red')
    k(F(cyl(.044, .012, at=(ex, es, .046), seg=16)), 'gun_red', bev=(.004, 1)); k(F(dome(.044, at=(ex, es, .058), seg=16, rings=3, h=.016)), 'gun_red')
    for x, c in ((-.37, 'prop_green'), (-.30, 'prop_bin')):
        k(F(cyl(.026, .01, at=(x, .12, .004), seg=12)), 'gun_steel'); k(F(cyl(.019, .014, at=(x, .12, .012), seg=12)), c, bev=(.003, 1))
        k(F(B(.05, .018, .002, x, .068, .004)), 'paper'); k(F(quads([(x, .068, .03, .004)], .0062)), 'frame_dark')
    for i, x in enumerate((-.21, -.14, -.07)):
        k(F(B(.04, .056, .004, x, .13, .004)), 'gun_steel'); k(F(cyl(.011, .008, at=(x, .13, .008), seg=6)), 'chrome')
        tl = .3 if i != 1 else -.3; tip = Vector((x, .13 + math.sin(tl) * .032, .016 + math.cos(tl) * .032))
        k(F(rod((x, .13, .014), tip, .0042, 6)), 'chrome'); k(F(rod(tip - (tip - Vector((x, .13, .014))).normalized() * .008, tip, .0062, 6)), 'chrome')
        k(F(B(.036, .014, .002, x, .085, .004)), 'paper'); k(F(quads([(x, .085, .02, .003)], .0062)), 'frame_dark')
    k(F(cyl(.024, .01, at=(.03, .13, .004), seg=12)), 'chrome'); k(F(cyl(.016, .01, at=(.03, .13, .014), seg=12)), 'gun_steel')
    k(F(B(.006, .004, .03, .03, .13, .022)), 'brass'); k(F(B(.022, .004, .02, .03, .13, .05)), 'brass')
    k(F(cyl(.003, .001, at=(.03, .13, .024), seg=6)), 'frame_dark')
    for i, (x, c) in enumerate(((-.37, 'prop_green'), (-.31, 'prop_amber'), (-.25, 'lens_red'))):
        k(F(cyl(.016, .006, at=(x, .235, .004), seg=10)), 'gun_steel'); k(F(dome(.012, at=(x, .235, .01), seg=10, rings=3, h=.01)), c)
    wx, ws = -.1, .27
    k(F(cyl(.034, .002, at=(wx, ws, .004), seg=16)), 'paint_w')
    k(F(quads([(wx + math.sin(a) * .028, ws + math.cos(a) * .028, .004, .012, -a) for a in (-.8, .8)], .0062)), 'frame_dark')
    k(F(cyl(.022, .014, at=(wx, ws, .006), seg=12)), 'frame_dark'); k(F(B(.014, .05, .018, wx, ws, .01, rz=.8)), 'frame_dark', bev=(.004, 1))
    k(F(B(.004, .02, .001, wx - math.sin(.8) * .012, ws + math.cos(.8) * .012, .028, rz=.8)), 'paint_w')
    # ---- Instrumentenbrücke: 2 Manometer, Zählwerk, Summer, Klebeband-Beschriftung
    k(Bm(B(.86, BL - .02, .004, 0, BL / 2, 0)), 'prop_face', bev=(.002, 1))
    gauge(k, PANEL_BM, -.29, .078, -.7); gauge(k, PANEL_BM, -.13, .078, .45)
    k(Bm(B(.2, .09, .02, .1, .078, .004)), 'frame_dark', bev=(.004, 1)); k(Bm(B(.16, .055, .003, .1, .078, .024)), 'prop_lcd')
    for d in range(3):
        cx = .1 + (d - 1) * .042; seg = [(0, .02, .016, .003), (0, -.02, .016, .003), (0, 0, .016, .003), (-.009, .01, .003, .016), (.009, .01, .003, .016), (-.009, -.01, .003, .016), (.009, -.01, .003, .016)]
        k(Bm(quads([(cx + dx, .078 + dy * .9, w, h) for (dx, dy, w, h) in seg], .0275)), 'prop_seg')
    k(Bm(B(.12, .016, .002, .1, .14, .004)), 'paper'); k(Bm(quads([(.1, .14, .07, .003)], .0062)), 'frame_dark')
    k(Bm(cyl(.03, .025, at=(.3, .078, .004), seg=12)), 'frame_dark', bev=(.003, 1))
    for i in range(3): k(Bm(B(.036 - i * .008, .004, .002, .3, .07 + i * .008, .029)), 'gun_metal')
    k(F(B(.11, .022, .001, .12, .035, .004, rz=.04)), 'prop_tape'); k(F(quads([(.115, .036, .07, .003, .06), (.1, .029, .04, .003, .02)], .0052)), 'frame_dark')
    # ---- Typenschild „CHUTE CONTROL“ an der Vorderkante, Kratzer, Klebeband
    k(B(.46, .004, .072, 0, -.302, .792), 'stencil', bev=(.002, 1))
    k(B(.44, .001, .004, 0, -.3045, .796), 'hazard_k'); k(B(.44, .001, .004, 0, -.3045, .856), 'hazard_k')
    tb = text_mesh('CHUTE CONTROL', .39, 0, 0)
    zs = [v.co.z for v in tb.verts]; move(tb, (0, -.3052, .827 - (min(zs) + max(zs)) / 2)); k(tb, 'hazard_k')
    for sx in (-1, 1):
        for z in (.802, .852): k(rivet((sx * .215, -.304, z), '-y', .005), 'chrome')
    sc = quads([(x, z, w, .003, a) for (x, z, w, a) in ((.2, .885, .07, .05), (.27, .878, .04, -.08), (.31, .889, .05, .03), (-.36, .87, .03, .1))], 0); R(sc, PI / 2, 'X'); k(move(sc, (0, -.3008, 0)), 'steel_grey')
    k(B(.1, .002, .026, -.34, -.301, .805), 'prop_tape')
    tl_ = quads([(-.345, .82, .06, .004), (-.35, .81, .04, .004)], 0); R(tl_, PI / 2, 'X'); k(move(tl_, (0, -.3022, 0)), 'frame_dark')
    # ---- Kabelschlauch vom Pultkopf zum Boden + Bodendose, Signalsäulen-Fuß, Schmutzflecken
    pts = [(.3, .2, .72), (.305, .215, .62), (.31, .24, .42), (.31, .255, .2), (.31, .255, .1)]
    k(tube(pts, .016, 8), 'rubber')
    for i in range(5):
        z = .6 - i * .1; j = next(j for j in range(len(pts) - 1) if pts[j + 1][2] <= z)
        a, b = Vector(pts[j]), Vector(pts[j + 1]); c = a.lerp(b, (a.z - z) / (a.z - b.z))
        k(ring_on(c, .0175, .0045, (a - b).normalized(), 6), 'rubber')
    k(cyl(.024, .028, at=(.3, .2, .692), seg=6), 'gun_steel'); k(cyl(.028, .02, at=(.31, .255, .085), seg=6), 'gun_steel')
    k(BX(.25, .37, .2, .3, .03, .085), 'frame_dark', bev=(.006, 1)); k(B(.1, .08, .003, .31, .25, .085), 'hazard_y')
    for x in (.27, .35): k(cyl(.006, .004, at=(x, .25, .088), seg=6), 'chrome')
    for i, (x, y, rr_) in enumerate(((-.25, -.18, .05), (.2, -.2, .035), (-.05, .27, .04))): k(jitter(cyl(rr_, .001, at=(x, y, .03), seg=8), .008, seed=i + 2, scale_z=0), 'wood_d')
    k(B(.07, .002, .012, -.12, -.1625, .1, rz=.1), 'rubber'); k(B(.05, .002, .01, .1, -.1625, .07, rz=-.08), 'rubber')
    k(cyl(.034, .025, at=(.36, .23, 1.25), seg=12), 'frame_dark', bev=(.003, 1))
    # Rückseite: verschraubter Servicedeckel mit Lüftungsschlitzen und Prüfplakette
    k(BX(-.36, .36, .30, .304, .8, 1.16), 'prop_console', bev=(.002, 1))
    for (x, z) in ((-.33, .83), (.33, .83), (-.33, 1.13), (.33, 1.13)): k(CY(.008, .004, (x, .306, z), 'Y', seg=6), 'chrome')
    sl = quads([(.2, .9 + i * .025, .22, .008) for i in range(6)], 0); R(sl, PI / 2, 'X'); R(sl, PI, 'Z'); k(move(sl, (0, .3045, 0)), 'frame_dark')
    k(B(.08, .002, .05, .2, .304, 1.0), 'paper'); k(CY(.014, .001, (.2, .3055, 1.03), 'Y', seg=8), 'prop_green')
    mark('m_lamp', (.36, .23, 1.335), r); mark('m_stand', (0, -.85, 0), r)
    k.done('p_chute_panel.body', r)
    # ---- Teil lever: Drehpunkt in der Kulisse (Achse x), Ruhelage leicht nach hinten geneigt
    P = PANEL_FM @ Vector((XL, SP, .03)); d = Vector((0, math.sin(LEVER_R0), math.cos(LEVER_R0))); e = Vector((0, -math.cos(LEVER_R0), math.sin(LEVER_R0)))
    lv = Kit('lever')
    lv(CY(.03, .052, P, 'X', seg=12), 'frame_dark', bev=(.004, 1)); lv(CY(.012, .074, P, 'X', seg=6), 'gun_steel')
    lv(rod(P, P + d * .31, .013, 8), 'gun_steel')
    lv(rod(P + d * .06, P + d * .085, .02, 10), 'frame_dark')
    lv(rod(P + d * .2, P + d * .3, .019, 10), 'rubber')
    for t_ in (.215, .245, .275): lv(ring_on(P + d * t_, .0195, .003, d, 8), 'rubber')
    lv(ball(.042, P + d * .335, 12), 'prop_knob')
    lv(rod(P + d * .19 + e * .028, P + d * .28 + e * .028, .006, 6), 'chrome')
    for t_ in (.19, .28): lv(rod(P + d * t_, P + d * t_ + e * .028, .0045, 6), 'chrome')
    lv(rod(P + d * .09 + e * .012, P + d * .19 + e * .012, .0035, 6), 'gun_steel')
    lv.done('p_chute_panel.lever', r, pivot=tuple(P), part='lever', axis='x', pull=LEVER_PULL)
    mark('m_lever', tuple(P + d * .335), r)
    # ---- Teil lamp: Signalsäule (unten grün, oben gelb), Ursprung am Fuß
    lp = Kit('lamp'); c0 = Vector((.36, .23, 1.275))
    lp(cyl(.03, .05, at=tuple(c0), seg=14), 'prop_sig_g', bev=(.003, 1))
    lp(cyl(.032, .006, at=tuple(c0 + Vector((0, 0, .05))), seg=14), 'frame_dark')
    lp(cyl(.03, .05, at=tuple(c0 + Vector((0, 0, .056))), seg=14), 'prop_sig_y', bev=(.003, 1))
    lp(cyl(.032, .006, at=tuple(c0 + Vector((0, 0, .106))), seg=14), 'frame_dark')
    lp(dome(.032, at=tuple(c0 + Vector((0, 0, .112))), seg=14, rings=3, h=.016), 'frame_dark')
    lp.done('p_chute_panel.lamp', r, pivot=tuple(c0), part='lamp')
    # ---- Physik: Sockel, Pultkopf (3 Stufen), Hebelbereich (damit der Blick auf den Knauf das Pult trifft)
    colx(r, -.37, .37, -.23, .29, 0, .03); colx(r, -.22, .22, -.16, .26, .03, .74)
    colx(r, -.45, .45, -.30, .30, .72, .90); colx(r, -.45, .45, -.08, .30, .90, 1.06); colx(r, -.45, .45, .14, .30, 1.06, 1.25)
    colx(r, .19, .31, -.22, .12, .9, 1.42)
    return r

# ================================================================ p_pegwall
def build_pegwall():
    r = root('p_pegwall', kind='pegwall'); k = Kit('peg'); Z0, Z1 = .5, 2.4
    k(BX(-1.6, 1.6, -.025, .04, Z0, Z0 + .07), 'wood_d', bev=(.01, 2)); k(BX(-1.6, 1.6, -.025, .04, Z1 - .07, Z1), 'wood_d', bev=(.01, 2))
    k(BX(-1.6, -1.53, -.025, .04, Z0 + .07, Z1 - .07), 'wood_d', bev=(.01, 2)); k(BX(1.53, 1.6, -.025, .04, Z0 + .07, Z1 - .07), 'wood_d', bev=(.01, 2))
    k(BX(-1.53, 1.53, 0, .015, Z0 + .07, Z1 - .07), 'pegboard', bev=(.003, 1))
    k(dots_y([(x, z) for x in frange(-1.49, 1.49, .0764) for z in frange(Z0 + .11, Z1 - .1, .0764)], -.0012, .005), 'frame_dark')
    k(B(3.2, .004, .02, 0, -.027, Z1 - .045), 'prop_orange')
    for sx in (-1, 1):
        for sz in (Z0 + .035, Z1 - .035):
            k(CY(.01, .006, (sx * 1.565, -.028, sz), 'Y', seg=8), 'chrome')
    for x in (-1.3, 1.3):
        k(BX(x - .03, x + .03, .04, .1, 0, Z1 + .08), 'frame_dark', bev=(.006, 1))
        k(BX(x - .04, x + .04, -.25, .45, 0, .04), 'frame_dark', bev=(.006, 1))
        for y in (-.22, .42): k(CY(.03, .01, (x, y, .005), seg=10), 'rubber')
        k(bar((x, .07, .04), (x, .07, .3), .04, .01, nh=(1, 0, 0)), 'frame_dark')
        k(rod((x, .07, Z1 + .06), (x, -.14, Z1 + .1), .01, 6), 'frame_dark')
    k(B(3.0, .12, .045, 0, -.15, Z1 + .08), 'frame_dark', bev=(.006, 1)); k(CY(.012, 2.8, (0, -.15, Z1 + .075), 'X', seg=8), 'light_warm')
    for i in range(12):
        row, c = divmod(i, 2); x = -.78 if c == 0 else .78; z = 2.11 - row * .29
        for dx in (-.32, .32):
            k(B(.03, .004, .05, x + dx, -.002, z - .085), 'frame_dark')
            k(rod((x + dx, .0, z - .06), (x + dx, -.1, z - .06), .006, 6), 'frame_dark')
            k(rod((x + dx, -.1, z - .06), (x + dx, -.11, z - .03), .006, 6), 'frame_dark')
        tx = x + (-.62 if c == 0 else .62)
        k(B(.07, .004, .04, tx, -.003, z - .03), 'paper', bev=(.001, 1)); k(B(.07, .005, .01, tx, -.003, z - .03), 'sign_red')
        k(dots_y([(tx - .02 + j * .013, z - .005) for j in range(4)], -.0055, .004, .002), 'frame_dark')
        mark(f'hook_{i}', (x, -.07, z), r)
    k.done('p_pegwall.body', r)
    colx(r, -1.6, 1.6, -.03, .1, Z0, Z1 + .1)
    for x in (-1.3, 1.3): colx(r, x - .04, x + .04, -.25, .45, 0, Z0)
    return r

# ================================================================ p_range
def build_range():
    r = root('p_range', kind='range'); k = Kit('range'); Wl = .75; L = 3.85
    k(BX(-Wl, Wl, -2.65, 3.45, 0, .012), 'prop_lane', bev=(.004, 1))
    for y in frange(-1.65, 3.0, 1.0): k(B(1.4, .04, .002, 0, y, .012), 'paint_w')
    k(B(1.5, .06, .003, 0, -3.1, 0), 'sign_y')
    for s in (-1, 1):
        x = s * (Wl + .03)
        k(BX(x - .03, x + .03, -L, -2.6, 0, 2.2), 'prop_panel', bev=(.01, 2))
        k(BX(x - .04, x + .04, -L - .01, -2.59, 2.2, 2.24), 'wood', bev=(.006, 1))
        k(BX(x - .035, x + .035, -L - .02, -L + .05, 0, 2.2), 'frame_dark', bev=(.006, 1))
        k(BX(x - .036, x + .036, -3.55, -2.95, 1.35, 1.9), 'glass')
        for (y0, y1, z0, z1) in ((-3.58, -2.92, 1.32, 1.35), (-3.58, -2.92, 1.9, 1.93), (-3.58, -3.55, 1.35, 1.9), (-2.95, -2.92, 1.35, 1.9)):
            k(BX(x - .04, x + .04, y0, y1, z0, z1), 'frame_dark')
        # Seitenwände der Bahn mit Latten
        k(BX(x - .03, x + .03, -2.6, L, 0, 2.2), 'prop_panel', bev=(.01, 2))
        k(BX(x - .04, x + .04, -2.6, L, 2.2, 2.24), 'wood', bev=(.006, 1))
        k(BX(x - s * .035, x - s * .045, -2.6, 3.45, 0, .12), 'rubber')
        for y in frange(-2.1, 3.4, .55): k(BX(x - s * .03, x - s * .05, y - .03, y + .03, .12, 2.15), 'wood', bev=(.004, 1))
        for y in frange(-3.3, 3.6, 1.15): k(BX(x + s * .03, x + s * .08, y - .04, y + .04, 0, 2.2), 'frame_dark', bev=(.006, 1))
        k(BX(x + s * .03, x + s * .05, -L, L, 1.05, 1.12), 'frame_dark'); k(BX(x + s * .03, x + s * .04, -L, L, 0, .15), 'rubber')
    # Ablage
    k(BX(-Wl, Wl, -3.05, -2.65, 1.0, 1.045), 'wood', bev=(.008, 2)); k(BX(-Wl, Wl, -3.07, -3.03, .99, 1.07), 'wood_d', bev=(.006, 1))
    k(BX(-.6, .6, -3.0, -2.7, 1.045, 1.05), 'prop_mat')
    k(BX(-Wl, Wl, -2.7, -2.65, 0, 1.0), 'prop_panel', bev=(.006, 1))
    for x in (-.5, .5): k(bar((x, -2.68, .7), (x, -3.0, .99), .03, .02, nh=(1, 0, 0)), 'frame_dark')
    # Steuerkasten, Gehörschutz
    k(B(.06, .16, .24, -Wl + .03, -3.35, 1.25), 'frame_dark', bev=(.008, 1)); k(B(.004, .1, .05, -Wl + .062, -3.35, 1.42), 'screen')
    for i, c in enumerate(('prop_green', 'sign_red', 'hazard_y')): k(CY(.014, .02, (-Wl + .07, -3.39 + i * .04, 1.33), 'X', seg=10), c)
    k(tube([(-Wl + .03, -3.35, 1.49), (-Wl + .02, -3.35, 1.8), (-Wl + .02, -3.2, 2.15)], .006), 'rubber')
    k(rod((Wl, -3.5, 1.72), (Wl - .06, -3.5, 1.72), .006, 6), 'chrome')
    k(torus(.08, .012, at=(Wl - .05, -3.5, 1.64), seg=14, seg2=5, axis='X'), 'frame_dark')
    for dy in (-.08, .08): k(CY(.048, .045, (Wl - .05, -3.5 + dy, 1.57), 'Y', seg=12), 'sign_red', bev=(.01, 1))
    # Lichtleiste über der Kabine
    k(BX(-.72, .72, -3.3, -3.05, 2.12, 2.2), 'frame_dark', bev=(.006, 1)); k(CY(.016, 1.3, (0, -3.17, 2.112), 'X', seg=8), 'light_warm')
    # Prallbretter
    for y in (-1.6, .4, 2.3):
        bm = B(1.5, .6, .04, 0, y, 2.0); R(bm, -.5, 'X', cent=(0, y, 2.02)); k(bm, 'wood', bev=(.006, 1))
        k(BX(-Wl - .06, Wl + .06, y - .035, y + .035, 2.2, 2.27), 'frame_dark', bev=(.005, 1))
    # Laufschiene der Scheibe
    k(BX(-.03, .03, -2.95, 3.45, 2.12, 2.16), 'frame_dark', bev=(.004, 1))
    for y in (-1.6, .4, 2.3): k(B(.02, .02, .06, 0, y, 2.16), 'frame_dark')
    k(B(.2, .2, .15, 0, -2.95, 2.01), 'frame_dark', bev=(.01, 1)); k(CY(.06, .05, (.12, -2.95, 2.085), 'X', seg=12), 'steel_grey')
    # Kugelfang
    k(BX(-Wl, Wl, 3.45, L, 0, 2.2), 'frame_dark', bev=(.01, 2))
    for i in range(7):
        bm = B(1.48, .32, .014, 0, 3.4, .2 + i * .29); R(bm, .65, 'X', cent=(0, 3.4, .2 + i * .29)); k(bm, 'steel_grey', bev=(.004, 1))
    for s in (-1, 1): k(BX(s * (Wl - .02), s * Wl, 3.2, 3.46, .1, 2.2), 'frame_dark')
    bm = BX(-Wl + .02, Wl - .02, 3.0, 3.45, 0, .32)
    for v in bm.verts:
        if v.co.y < 3.2 and v.co.z > .2: v.co.z = .04
    k(jitter(bm, .006, seed=7), 'prop_sand', bev=(.01, 1))
    hazard(k, (-Wl, 3.44, 2.06), (1, 0, 0), (0, 0, 1), (0, -1, 0), 2 * Wl, .12, .08)
    mark('m_shooter', (0, -3.45, 0), r, rz=PI)
    mark('m_target', (0, 3.27, 1.35), r)
    k.done('p_range.body', r)
    # Zielscheibe am Laufwagen
    g = Kit('target'); ty = 3.3
    g(B(.1, .16, .07, 0, ty, 2.05), 'frame_dark', bev=(.008, 1))
    for dy in (-.05, .05): g(CY(.02, .07, (0, ty + dy, 2.135), 'X', seg=8), 'steel_grey')
    g(CY(.006, .36, (0, ty, 1.69), seg=6), 'gun_steel'); g(B(.5, .025, .03, 0, ty, 1.66), 'frame_dark', bev=(.004, 1))
    for x in (-.2, .2): g(B(.03, .03, .03, x, ty, 1.635), 'gun_steel')
    g(BX(-.23, .23, ty - .01, ty + .01, 1.05, 1.66), 'cardboard_d', bev=(.003, 1)); g(BX(-.21, .21, ty - .014, ty - .01, 1.07, 1.63), 'paper')
    for i, (rad, m) in enumerate(((.18, 'frame_dark'), (.14, 'paper'), (.1, 'frame_dark'), (.06, 'paper'), (.025, 'sign_red'))):
        g(CY(rad, .002, (0, ty - .015 - i * .0012, 1.35), 'Y', seg=24), m)
    rnd = random.Random(5)
    g(dots_y([(rnd.uniform(-.12, .12), 1.35 + rnd.uniform(-.12, .12)) for _ in range(9)], ty - .0225, .005), 'rubber')
    tgt = g.done('p_range.target', r, pivot=(0, ty, 2.12), part='target', axis='y', travel=-5.6)
    col(tgt, .46, .03, .61, (0, ty, 1.355))
    for s in (-1, 1):
        colx(r, s * Wl, s * (Wl + .07), -L, -2.6, 0, 2.24); colx(r, s * Wl, s * (Wl + .07), -2.6, L, 0, 2.24)
    colx(r, -Wl, Wl, -3.07, -2.65, 0, 1.07); colx(r, -Wl, Wl, 3.0, L, 0, 2.2)
    return r

# ================================================================ p_truck
RW = .52
def wheel(r, i, cx, cy):
    k = Kit('wheel'); s = 1 if cy > 0 else -1; c = Vector((cx, cy, RW))
    k(CY(RW, .34, c, 'Y', seg=20), 'tire', bev=(.06, 2))
    for j in range(20):
        a = 2 * PI * j / 20; dy = .08 if j % 2 else -.08
        bm = box(.075, .15, .03, at=(0, dy, RW - .012)); R(bm, .3 if j % 2 else -.3, 'Z', cent=(0, dy, 0)); R(bm, a, 'Y'); k(move(bm, c), 'tire')
    k(torus(.3, .022, at=tuple(c + Vector((0, s * .165, 0))), seg=18, seg2=5, axis='Y'), 'truck_od')
    k(CY(.29, .03, c + Vector((0, s * .155, 0)), 'Y', seg=18), 'truck_od')
    k(CY(.11, .06, c + Vector((0, s * .18, 0)), 'Y', seg=12), 'frame_dark', bev=(.01, 1))
    k(CY(.06, .04, c + Vector((0, s * .22, 0)), 'Y', seg=10), 'gun_steel', bev=(.008, 1))
    for j in range(8):
        a = 2 * PI * j / 8; k(CY(.016, .03, c + Vector((math.cos(a) * .15, s * .18, math.sin(a) * .15)), 'Y', seg=6), 'steel_grey')
    w = k.done(f'p_truck.wheel_{i}', r, pivot=tuple(c), part='wheel', idx=i, axis='y', radius=RW)
    col(w, .74, .34, .74, tuple(c))
    return w

def build_truck():
    r = root('p_truck', kind='truck'); k = Kit('truck')
    WX = [2.45, -1.3, -2.45]
    # Fahrgestell
    for y in (-.42, .42): k(BX(-3.35, 3.15, y - .04, y + .04, .62, .86), 'frame_dark', bev=(.006, 1))
    for x in (-3.3, -2.0, -.5, 1.0, 2.9): k(BX(x - .04, x + .04, -.42, .42, .66, .82), 'frame_dark')
    for x in WX:
        k(CY(.06, 1.62, (x, 0, RW), 'Y', seg=10), 'frame_dark'); k(CY(.17, .32, (x, 0, RW), 'X', seg=12), 'frame_dark', bev=(.02, 1))
        for y in (-.42, .42):
            for j in range(3): k(BX(x - .48 + j * .09, x + .48 - j * .09, y - .035, y + .035, .58 + j * .018, .596 + j * .018), 'frame_dark')
            k(BX(x - .06, x + .06, y - .045, y + .045, .56, .62), 'gun_steel')
    k(BX(1.2, 1.95, -.25, .25, .62, .98), 'frame_dark', bev=(.02, 1))
    k(rod((1.2, 0, .74), (-1.15, 0, .58), .04, 8), 'gun_steel'); k(rod((-1.45, 0, .55), (-2.3, 0, .55), .04, 8), 'gun_steel')
    # Tank rechts, Batteriekasten links, Trittstufen
    k(CY(.24, .9, (.95, -.75, .76), 'X', seg=16), 'steel_grey', bev=(.02, 2))
    for x in (.7, 1.2): k(torus(.245, .012, at=(x, -.75, .76), seg=16, seg2=4, axis='X'), 'frame_dark')
    k(CY(.045, .04, (1.25, -.75, 1.0), seg=10), 'frame_dark')
    for x in (.7, 1.2): k(BX(x - .03, x + .03, -.55, -.42, .62, .9), 'frame_dark')
    k(BX(.5, 1.3, .55, .98, .55, .95), 'truck_od', bev=(.012, 2)); k(BX(.48, 1.32, .54, 1.0, .93, .97), 'truck_od', bev=(.008, 1))
    for x in (.7, 1.1): k(B(.06, .01, .05, x, .99, .85), 'latch')
    for s in (-1, 1):
        for z in (.58, .86): k(BX(1.42, 1.95, s * .98, s * 1.14, z, z + .035), 'steel_grey', bev=(.004, 1))
        for x in (1.44, 1.93): k(BX(x - .015, x + .015, s * 1.0, s * 1.12, .58, 1.0), 'frame_dark')
    # Auspuff hinter der Kabine
    k(CY(.055, 2.0, (.64, .98, 1.95)), 'frame_dark'); k(CY(.065, .08, (.64, .98, 2.97), r2=.075), 'frame_dark')
    hs = B(.15, .05, .8, .64, 1.04, 1.4); k(hs, 'steel_grey', bev=(.004, 1))
    for z in (1.1, 1.9, 2.6): k(BX(.6, .75, .94, 1.0, z, z + .03), 'gun_steel')
    k(CY(.13, .55, (.64, .82, .78), 'Y', seg=12), 'frame_dark', bev=(.02, 1))
    # Kabine
    k(BX(.75, 2.05, -1.05, 1.05, 1.0, 1.85), 'truck_tan', bev=(.03, 2))
    k(BX(.8, 2.0, -1.0, 1.0, .9, 1.0), 'frame_dark')
    k(BX(.72, 2.08, -1.07, 1.07, 2.6, 2.74), 'truck_tan', bev=(.04, 2))
    for y0, y1 in ((-1.05, -.97), (-.04, .04), (.97, 1.05)): k(BX(1.98, 2.05, y0, y1, 1.84, 2.61), 'truck_tan', bev=(.01, 1))
    for s in (-1, 1):
        k(BX(.75, 1.12, s * .97, s * 1.05, 1.84, 2.61), 'truck_tan', bev=(.01, 1))
        k(BX(.75, 2.05, s * 1.05, s * 1.056, 1.82, 1.87), 'truck_od')
        k(BX(1.12, 1.98, s * 1.03, s * 1.045, 1.87, 2.59), 'glass')
        for z0, z1 in ((1.85, 1.875), (2.585, 2.61)): k(BX(1.12, 1.98, s * 1.025, s * 1.05, z0, z1), 'rubber')
        for x0, x1 in ((1.975, 1.985), (1.115, 1.125)): k(BX(x0, x1, s * 1.05, s * 1.054, 1.02, 1.83), 'frame_dark')
        k(BX(1.12, 1.98, s * 1.05, s * 1.054, 1.02, 1.03), 'frame_dark')
        k(BX(1.2, 1.32, s * 1.05, s * 1.075, 1.71, 1.74), 'chrome')
        for z in (1.25, 1.65): k(CY(.018, .1, (1.985, s * 1.058, z)), 'frame_dark')
        k(rod((1.06, s * 1.09, 1.35), (1.06, s * 1.09, 2.1), .014, 8), 'chrome')
        for z in (1.35, 2.1): k(rod((1.06, s * 1.05, z), (1.06, s * 1.09, z), .01, 6), 'chrome')
        # Spiegel
        k(tube([(2.0, s * 1.05, 2.4), (2.06, s * 1.3, 2.42), (2.06, s * 1.36, 2.4)], .012), 'frame_dark')
        k(tube([(2.0, s * 1.05, 1.95), (2.06, s * 1.3, 2.0), (2.06, s * 1.36, 2.05)], .012), 'frame_dark')
        k(BX(2.0, 2.09, s * 1.32, s * 1.44, 1.98, 2.45), 'frame_dark', bev=(.012, 1)); k(BX(1.994, 2.0, s * 1.33, s * 1.43, 2.0, 2.43), 'glass')
    for y0, y1 in ((-.97, -.04), (.04, .97)): k(BX(2.03, 2.045, y0, y1, 1.87, 2.59), 'glass')
    for z0, z1 in ((1.85, 1.875), (2.585, 2.61)): k(BX(2.025, 2.05, -.97, .97, z0, z1), 'rubber')
    k(BX(.75, .8, -.97, .97, 1.84, 2.61), 'truck_tan'); k(BX(.744, .75, -.4, .4, 2.05, 2.45), 'glass')
    k(BX(2.05, 2.22, -1.0, 1.0, 2.58, 2.61), 'truck_od', bev=(.006, 1))
    for y in (-.4, 0, .4): k(B(.03, .08, .03, 2.06, y, 2.74), 'prop_amber', bev=(.006, 1))
    k(CY(.03, .03, (.85, -.95, 2.755), seg=8), 'frame_dark'); k(CY(.005, 1.0, (.85, -.95, 3.27), seg=6), 'frame_dark')
    # Innenraum
    k(BX(1.75, 1.98, -.97, .97, 1.55, 1.85), 'frame_dark', bev=(.01, 1))
    for y in (-.5, .5):
        k(BX(1.0, 1.45, y - .3, y + .3, 1.3, 1.42), 'gun_od', bev=(.03, 2)); k(BX(.82, .96, y - .3, y + .3, 1.42, 2.1), 'gun_od', bev=(.03, 2))
    st = torus(.19, .018, seg=16, seg2=5, axis='X'); R(st, -.6, 'Y'); k(move(st, (1.62, .5, 1.95)), 'frame_dark')
    k(rod((1.62, .5, 1.95), (1.85, .5, 1.62), .025, 8), 'frame_dark'); k(rod((1.5, 0, 1.0), (1.42, .05, 1.5), .012, 6), 'frame_dark')
    # Motorhaube
    hb = BX(2.05, 3.2, -.6, .6, 1.05, 1.82)
    for v in hb.verts:
        if v.co.x > 3 and v.co.z > 1.7: v.co.z -= .07
    k(hb, 'truck_tan', bev=(.035, 2))
    k(BX(2.05, 3.14, -.006, .006, 1.815, 1.825), 'frame_dark')
    for s in (-1, 1):
        for i in range(5): k(BX(2.3 + i * .12, 2.38 + i * .12, s * .6, s * .608, 1.42, 1.66), 'frame_dark')
        k(B(.06, .012, .04, 2.95, s * .606, 1.7), 'latch')
    # Kühlergrill
    gr = BX(3.2, 3.29, -.6, .6, .98, 1.76); recess(gr, (1, 0, 0), .05, .045); k(gr, 'truck_od', bev=(.012, 1))
    for y in frange(-.48, .48, .12): k(BX(3.22, 3.27, y - .02, y + .02, 1.03, 1.71), 'frame_dark', bev=(.004, 1))
    for y in (-.36, .36): k(tube([(3.42, y, .86), (3.42, y, 1.55), (3.3, y, 1.76)], .022, 8), 'frame_dark')
    k(rod((3.42, -.4, 1.5), (3.42, .4, 1.5), .02, 8), 'frame_dark')
    # Kotflügel vorn, Scheinwerfer
    for s in (-1, 1):
        k(BX(1.98, 3.27, s * .6, s * 1.2, 1.18, 1.25), 'truck_od', bev=(.015, 2))
        k(BX(3.18, 3.27, s * .6, s * 1.2, .9, 1.2), 'truck_od', bev=(.012, 1))
        k(BX(2.0, 3.2, s * .58, s * .62, .9, 1.2), 'truck_od')
        k(BX(1.95, 2.02, s * .62, s * 1.2, .95, 1.22), 'truck_od', bev=(.008, 1))
        k(BX(1.9, 1.92, s * .8, s * 1.12, .35, .95), 'rubber')
        hc = Vector((3.2, s * .88, 1.42))
        k(CY(.12, .14, hc, 'X', seg=16), 'frame_dark', bev=(.015, 1)); k(B(.08, .1, .06, 3.15, s * .88, 1.25), 'frame_dark')
        k(torus(.115, .014, at=tuple(hc + Vector((.07, 0, 0))), seg=16, seg2=4, axis='X'), 'chrome')
        k(CY(.105, .02, hc + Vector((.065, 0, 0)), 'X', seg=16), 'prop_lens')
        for dz in (-.06, 0, .06): k(rod((3.33, s * .76, 1.42 + dz), (3.33, s * 1.0, 1.42 + dz), .007, 6), 'frame_dark')
        k(B(.06, .1, .06, 3.22, s * 1.12, 1.25), 'frame_dark', bev=(.006, 1)); k(B(.012, .08, .045, 3.255, s * 1.12, 1.258), 'prop_amber')
    mark('light_l', (3.29, .88, 1.42), r, rz=PI / 2, color='#fff2d0', power=200, kind='spot')
    mark('light_r', (3.29, -.88, 1.42), r, rz=PI / 2, color='#fff2d0', power=200, kind='spot')
    # Stoßstange, Seilwinde, Abschleppösen
    k(BX(3.28, 3.5, -1.2, 1.2, .6, .86), 'truck_od', bev=(.02, 2))
    k(CY(.09, .5, (3.4, 0, .95), 'Y', seg=14), 'steel_grey'); k(CY(.075, .22, (3.4, .37, .94), 'Y', seg=12), 'frame_dark', bev=(.01, 1))
    for y in (-.27, .27): k(BX(3.32, 3.48, y - .015, y + .015, .86, 1.05), 'frame_dark')
    k(torus(.035, .01, at=(3.52, 0, .9), seg=10, seg2=4, axis='Y'), 'frame_dark')
    for y in (-.7, .7):
        k(torus(.05, .015, at=(3.53, y, .7), seg=12, seg2=5, axis='Y'), 'sign_red'); k(CY(.02, .14, (3.53, y, .75), 'Y', seg=8), 'gun_steel')
    k(BX(3.5, 3.505, -.62, -.22, .65, .8), 'paint_w'); k(BX(3.505, 3.507, -.6, -.24, .7, .75), 'frame_dark')
    # Pritsche
    for y in (-.42, .42): k(BX(-3.45, .55, y - .06, y + .06, .86, 1.0), 'truck_od')
    for x in frange(-3.35, .45, .475): k(BX(x - .04, x + .04, -1.2, 1.2, 1.0, 1.15), 'truck_od', bev=(.006, 1))
    k(BX(-3.45, .55, -1.2, 1.2, 1.15, 1.2), 'truck_od', bev=(.008, 1))
    nb = 9; pw = 2.3 / nb
    for i in range(nb): k(BX(-3.41, .48, -1.15 + i * pw + .004, -1.15 + (i + 1) * pw - .004, 1.2, 1.25), 'wood' if i % 2 else 'prop_wood2', bev=(.004, 1))
    for s in (-1, 1):
        k(BX(-3.45, .55, s * 1.15, s * 1.2, 1.15, 1.8), 'truck_od', bev=(.01, 2))
        k(BX(-3.47, .57, s * 1.14, s * 1.235, 1.77, 1.82), 'truck_od', bev=(.01, 2))
        k(BX(-3.47, .57, s * 1.2, s * 1.235, 1.13, 1.2), 'truck_od', bev=(.006, 1))
        for x in frange(-3.2, .4, .45): k(BX(x - .025, x + .025, s * 1.2, s * 1.232, 1.2, 1.77), 'truck_od', bev=(.006, 1))
        for x in (-2.75, -1.4, -.05): k(CY(.022, .12, (x, s * 1.22, 1.16), 'X', seg=8), 'frame_dark')
        for x in (-3.0, -1.7, -.4): k(BX(x - .04, x + .04, s * 1.235, s * 1.255, 1.6, 1.64), 'frame_dark')
        for x in (-3.0, -1.7, -.4): k(torus(.03, .007, at=(x, s * 1.12, 1.27), seg=8, seg2=4, axis='X'), 'gun_steel')
        k(BX(-3.05, -3.03, s * .78, s * 1.12, .25, .85), 'rubber')
    k(BX(.48, .55, -1.2, 1.2, 1.15, 1.95), 'truck_od', bev=(.012, 2))
    for y in frange(-1.0, 1.0, .25): k(rod((.515, y, 1.95), (.515, y, 2.3), .016, 6), 'truck_od')
    k(tube([(.515, -1.18, 1.9), (.515, -1.16, 2.3), (.515, 1.16, 2.3), (.515, 1.18, 1.9)], .025, 8), 'truck_od')
    # Reserverad, Kasten, Kanister unter der Pritsche
    k(BX(-.5, .2, -1.12, -.72, .46, .5), 'frame_dark', bev=(.004, 1))
    for x in (-.5, .2): k(BX(x - .02, x + .02, -1.12, -.42, .46, .9), 'frame_dark')
    for x in (-.32, -.08):
        k(BX(x - .085, x + .085, -1.1, -.74, .5, .95), 'gun_od', bev=(.02, 2))
        for a, b in (((x - .06, -1.1, .55), (x + .06, -1.1, .9)), ((x + .06, -1.1, .55), (x - .06, -1.1, .9))):
            k(bar(a, b, .025, .012, nh=(0, -1, 0)), 'gun_od')
        for dy in (-.08, 0, .08): k(rod((x, -.92 + dy, .95), (x, -.92 + dy, .99), .008, 6), 'gun_od')
        k(BX(x - .015, x + .015, -1.02, -.82, .985, 1.0), 'gun_od')
        k(CY(.025, .04, (x, -.78, .97), seg=8), 'frame_dark')
    k(BX(-.45, .15, -1.115, -1.105, .78, .82), 'frame_dark')
    k(BX(-.6, .3, .6, 1.1, .55, .98), 'truck_od', bev=(.012, 2))
    for x in (-.4, .1): k(B(.06, .01, .05, x, 1.105, .88), 'latch')
    # Heck: Querträger, Leuchten, Anhängerkupplung
    k(BX(-3.52, -3.35, -1.15, 1.15, .62, .86), 'frame_dark', bev=(.01, 1))
    for s in (-1, 1):
        k(BX(-3.56, -3.52, s * .78, s * 1.06, .66, .82), 'frame_dark', bev=(.006, 1))
        k(BX(-3.565, -3.555, s * .8, s * .92, .69, .79), 'prop_tail'); k(BX(-3.565, -3.555, s * .94, s * 1.04, .69, .79), 'prop_amber')
    k(torus(.05, .014, at=(-3.62, 0, .74), seg=12, seg2=5, axis='Z'), 'frame_dark'); k(BX(-3.6, -3.52, -.08, .08, .7, .78), 'frame_dark')
    k(BX(-3.525, -3.52, .25, .6, .64, .8), 'paint_w')
    for n, (x, y) in enumerate(((-.73, .45), (-.73, -.45), (-2.17, .45), (-2.17, -.45))): mark(f'bed_{n}', (x, y, 1.25), r)
    k.done('p_truck.body', r)
    # Bordwand hinten (klappbar)
    g = Kit('gate')
    g(BX(-3.45, -3.41, -1.15, 1.15, 1.25, 1.8), 'truck_od', bev=(.01, 2))
    for y in frange(-.9, .9, .45): g(BX(-3.475, -3.45, y - .025, y + .025, 1.28, 1.77), 'truck_od', bev=(.006, 1))
    g(BX(-3.48, -3.44, -1.15, 1.15, 1.76, 1.8), 'truck_od', bev=(.006, 1))
    for y in (-1.1, 1.1): g(BX(-3.48, -3.45, y - .03, y + .03, 1.66, 1.74), 'latch')
    for y in (-.8, 0, .8): g(CY(.022, .2, (-3.43, y, 1.25), 'Y', seg=8), 'frame_dark')
    for i in range(3): g(BX(-3.478, -3.476, -.35 + i * .25, -.25 + i * .25, 1.45, 1.55), 'stencil')
    gate = g.done('p_truck.gate', r, pivot=(-3.43, 0, 1.25), part='gate', axis='y', open=-1.57)
    col(gate, .06, 2.3, .55, (-3.43, 0, 1.525))
    for i, (x, y) in enumerate(((WX[0], .98), (WX[0], -.98), (WX[1], .98), (WX[1], -.98), (WX[2], .98), (WX[2], -.98))): wheel(r, i, x, y)
    colx(r, -3.45, .55, -1.2, 1.2, 1.0, 1.25)
    for s in (-1, 1): colx(r, -3.45, .55, *sorted((s * 1.15, s * 1.24)), 1.25, 1.82)
    colx(r, .47, .56, -1.2, 1.2, 1.25, 2.3)
    colx(r, .72, 2.08, -1.07, 1.07, .9, 2.75); colx(r, 2.08, 3.55, -1.2, 1.2, .6, 1.8)
    colx(r, -3.6, 2.08, -1.2, 1.2, .1, 1.0)
    return r

# ================================================================ p_shutter
def build_shutter():
    r = root('p_shutter', kind='shutter', w=3.6, h=3.6); k = Kit('shut')
    for i in range(35):
        z = -.1 * (i + 1)
        k(BX(-1.78, 1.78, -.018, .018, z, z + .1), 'prop_shutter', bev=(.01, 1))
        if i in (30, 31):
            k(dots_y([(x, z + .05) for x in frange(-1.6, 1.6, .1)], -.0185, .03, .007), 'frame_dark')
        else:
            k(BX(-1.76, 1.76, -.023, -.018, z + .035, z + .065), 'prop_shutter')
        for s in (-1, 1): k(BX(s * 1.76, s * 1.8, -.02, .02, z + .01, z + .09), 'frame_dark')
    k(BX(-1.8, 1.8, -.03, .03, -3.585, -3.5), 'steel_grey', bev=(.01, 1)); k(BX(-1.79, 1.79, -.02, .02, -3.6, -3.585), 'rubber')
    hazard(k, (-1.75, -.03, -3.575), (1, 0, 0), (0, 0, 1), (0, -1, 0), 3.5, .065, .08)
    for x in (-.9, .9): k(tube([(x - .08, -.033, -3.54), (x - .08, -.09, -3.54), (x + .08, -.09, -3.54), (x + .08, -.033, -3.54)], .012, 8), 'chrome')
    k(CY(.025, .02, (0, -.04, -3.545), 'Y', seg=12), 'chrome'); k(B(.004, .004, .02, 0, -.0505, -3.555), 'frame_dark')
    k.done('p_shutter.body', r)
    col(r, 3.6, .07, 3.6, (0, 0, -1.8))
    return r

# ================================================================ p_neon
def text_mesh(s, width, depth, bevel):
    fp = '/System/Library/Fonts/Supplemental/Arial Black.ttf'
    cu = bpy.data.curves.new('neon_txt', 'FONT'); cu.body = s
    if os.path.exists(fp):
        try: cu.font = bpy.data.fonts.load(fp)
        except Exception as e: print('font fallback:', e)
    cu.align_x = 'CENTER'; cu.resolution_u = 3; cu.size = 1.0
    to = bpy.data.objects.new('neon_txt', cu); bpy.context.scene.collection.objects.link(to)
    def ev():
        dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(to.evaluated_get(dg)); return me
    me = ev(); xs = [v.co.x for v in me.vertices]; w0 = max(xs) - min(xs); bpy.data.meshes.remove(me)
    cu.size = width / w0; cu.extrude = depth; cu.bevel_depth = bevel; cu.bevel_resolution = 1
    me = ev(); bm = bmesh.new(); bm.from_mesh(me); bpy.data.meshes.remove(me)
    bpy.data.objects.remove(to, do_unlink=True)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    R(bm, PI / 2, 'X'); return bm

def islands(bm):
    bm.faces.ensure_lookup_table(); seen = set(); out = []
    for f in bm.faces:
        if f.index in seen: continue
        stack = [f]; grp = []; seen.add(f.index)
        while stack:
            g = stack.pop(); grp.append(g)
            for e in g.edges:
                for h in e.link_faces:
                    if h.index not in seen: seen.add(h.index); stack.append(h)
        out.append(grp)
    return out

def build_neon():
    r = root('p_neon', kind='neon'); k = Kit('neon')
    bd = BX(-1.6, 1.6, 0, .06, 0, .76); recess(bd, (0, -1, 0), .05, .012); k(bd, 'prop_board', bev=(.015, 2))
    for sx in (-1, 1):
        for z in (.05, .71): k(CY(.014, .01, (sx * 1.555, -.004, z), 'Y', seg=8), 'chrome')
        for z in (.1, .66): k(BX(sx * 1.45, sx * 1.55, .06, .1, z - .03, z + .03), 'frame_dark')
    tb = text_mesh('CRATE & CALIBER', 2.55, .012, .006)
    zs = [v.co.z for v in tb.verts]; move(tb, (0, -.035, .43 - (min(zs) + max(zs)) / 2))
    groups = islands(tb); stand = []
    for grp in groups:
        cs = [f.calc_center_median() for f in grp if f.normal.y < -.9]
        if not cs: continue
        xs = [c.x for c in cs]; zz = [c.z for c in cs]; m = Vector(((min(xs) + max(xs)) / 2, 0, (min(zz) + max(zz)) / 2))
        best = min(cs, key=lambda c: (c.x - m.x) ** 2 + (c.z - m.z) ** 2); stand.append(best)
    k(tb, 'neon')
    for c in stand: k(CY(.008, .03, (c.x, -.015, c.z), 'Y', seg=6), 'frame_dark')
    k(CY(.012, 2.7, (0, -.035, .17), 'X', seg=8), 'neon')
    for sx in (-1, 1):
        k(CY(.016, .05, (sx * 1.375, -.035, .17), 'X', seg=8), 'frame_dark')
        k(torus(.05, .009, at=(sx * 1.45, -.035, .43), seg=16, seg2=5, axis='Y'), 'neon')
        k(rod((sx * 1.45 - .075, -.035, .43), (sx * 1.45 + .075, -.035, .43), .006, 6), 'neon')
        k(rod((sx * 1.45, -.035, .355), (sx * 1.45, -.035, .505), .006, 6), 'neon')
    for x in (-.9, -.3, .3, .9): k(BX(x - .012, x + .012, -.05, 0, .15, .19), 'frame_dark')
    k(B(.24, .06, .1, 1.3, -.03, .025), 'frame_dark', bev=(.008, 1))
    k(dots_y([(1.22 + i * .02, .075) for i in range(8)], -.0605, .004, .02), 'gun_metal')
    k(tube([(1.19, -.03, .08), (1.12, -.035, .12), (1.05, -.035, .16)], .006), 'rubber')
    k.done('p_neon.body', r)
    col(r, 3.2, .12, .76, (0, .0, .38))
    return r

# ================================================================ p_lamp
def build_lamp():
    r = root('p_lamp', kind='lamp'); k = Kit('lamp')
    o = [(.30, 0), (.27, .07), (.11, .22)]; i_ = [(.285, .002), (.255, .07), (.1, .21)]
    k(loft([circ(a, z, 24) for a, z in o], recalc=False), 'prop_enamel')
    k(loft([circ(a, z, 24) for a, z in i_], recalc=False, flip=True), 'paint_w')
    k(torus(.293, .011, at=(0, 0, .002), seg=24, seg2=5, axis='Z'), 'prop_enamel')
    k(CY(.07, .1, (0, 0, .26), seg=14), 'frame_dark', bev=(.01, 1)); k(CY(.04, .05, (0, 0, .33), seg=10), 'frame_dark', bev=(.006, 1))
    k(CY(.035, .06, (0, 0, .2), seg=12), 'frame_dark')
    b1 = dome(.06, at=(0, 0, .12), seg=12, rings=4); b2 = dome(.06, at=(0, 0, 0), seg=12, rings=4); R(b2, PI, 'X'); move(b2, (0, 0, .12))
    k(b1, 'light_warm'); k(b2, 'light_warm')
    for a in range(4):
        ang = a * PI / 2; k(rod((math.cos(ang) * .2, math.sin(ang) * .2, .1), (math.cos(ang) * .05, math.sin(ang) * .05, .02), .004, 6), 'frame_dark')
    k(torus(.06, .004, at=(0, 0, .02), seg=12, seg2=4, axis='Z'), 'frame_dark')
    for a in range(12):
        ang = 2 * PI * a / 12; c = Vector((math.cos(ang) * .17, math.sin(ang) * .17, .165))
        bm = B(.012, .05, .004, 0, 0, 0); R(bm, -.82, 'X'); R(bm, ang - PI / 2); k(move(bm, c), 'frame_dark')
    k(torus(.075, .008, at=(0, 0, .215), seg=14, seg2=4, axis='Z'), 'gun_steel')
    k(CY(.007, 1.4, (0, 0, 1.055), seg=6), 'rubber')
    k(CY(.075, .04, (0, 0, 1.755), seg=16), 'frame_dark', bev=(.008, 1))
    k(torus(.02, .005, at=(0, 0, 1.79), seg=8, seg2=4, axis='Y'), 'gun_steel')
    mark('light_0', (0, 0, .12), r, color='#ffe2a8', power=400, kind='point')
    k.done('p_lamp.body', r)
    col(r, .62, .62, .36, (0, 0, .18))
    return r

# ================================================================ Bau, Prüfung, Export, Vorschau
def _shrink_keep(path):
    """Wie core._shrink, aber prune() behält Marken (leere Blatt-Knoten mit extras). Teile haben alle ein Kind (col),
    damit quantize() ihren Drehpunkt nicht verschiebt (das Mesh wandert dann in einen eigenen Kind-Knoten)."""
    import shutil, subprocess
    node = shutil.which('node') or next((p for p in ('/opt/homebrew/bin/node', '/usr/local/bin/node') if os.path.exists(p)), None)
    if not node or not os.path.isdir(os.path.join(REPO, 'node_modules', '@gltf-transform')): print('shrink skipped'); return
    js = """import fs from 'fs'; import { NodeIO } from '@gltf-transform/core'; import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { dedup, prune, quantize } from '@gltf-transform/functions';
const f = process.argv[1], io = new NodeIO().registerExtensions(ALL_EXTENSIONS), kb0 = fs.statSync(f).size >> 10;
const doc = await io.read(f);
await doc.transform(dedup(), prune({ keepLeaves: true, keepExtras: true }), quantize({ quantizePosition: 14, quantizeNormal: 10, quantizeColor: 8 }));
await io.write(f, doc); console.log('shrink (Marken bleiben): ' + kb0 + ' KB -> ' + (fs.statSync(f).size >> 10) + ' KB');"""
    r_ = subprocess.run([node, '--input-type=module', '-e', js, path], cwd=REPO, capture_output=True, text=True)
    print(r_.stdout.strip() or r_.stderr.strip()[-400:])
_g['_shrink'] = _shrink_keep

clear_scene()
BUILD = [build_rack, build_bench, build_pack, build_desk, build_safe, build_chute, build_chute_panel, build_pegwall, build_range, build_truck,
         build_shutter, build_neon, build_lamp]
roots = [b() for b in BUILD]

REQ = {
    'p_rack': [f'slot_{a}_{b}' for a in range(3) for b in range(2)],
    'p_bench': ['m_tray', 'm_vise', 'm_out'], 'p_pack': ['m_case'], 'p_desk': ['p_desk.screen', 'm_screen'],
    'p_safe': ['p_safe.door', 'm_shelf_0', 'm_shelf_1', 'm_shelf_2', 'p_safe.door.col_0'],
    'p_chute': ['p_chute.flap', 'm_drop', 'p_chute.flap.col_0'], 'p_chute_panel': ['p_chute_panel.lever', 'p_chute_panel.lamp', 'm_lever', 'm_lamp', 'm_stand'],
    'p_pegwall': [f'hook_{i}' for i in range(12)],
    'p_range': ['p_range.target', 'm_shooter', 'm_target'],
    'p_truck': [f'p_truck.wheel_{i}' for i in range(6)] + [f'p_truck.wheel_{i}.col_0' for i in range(6)] + [f'bed_{i}' for i in range(4)] + ['light_l', 'light_r', 'p_truck.gate.col_0'],
    'p_shutter': [], 'p_neon': [], 'p_lamp': ['light_0'],
}
MINCOL = {'p_rack': 10, 'p_bench': 4, 'p_pack': 2, 'p_safe': 7, 'p_chute': 4, 'p_chute_panel': 5, 'p_truck': 7}
PARTS = {'p_safe.door': 'door', 'p_chute.flap': 'flap', 'p_chute_panel.lever': 'lever', 'p_chute_panel.lamp': 'lamp', 'p_range.target': 'target', 'p_truck.gate': 'gate', **{f'p_truck.wheel_{i}': 'wheel' for i in range(6)}}

def check():
    bad = []
    for r in roots:
        names = {o.name: o for o in _desc(r)}
        for n in REQ[r.name]:
            if n not in names: bad.append(f'{r.name}: fehlt {n}')
        cols = [o for o in names.values() if o.get('col')]
        if not any(o.parent == r for o in cols): bad.append(f'{r.name}: kein col-Quader')
        if len([o for o in cols if o.parent == r]) < MINCOL.get(r.name, 1): bad.append(f'{r.name}: zu wenige col-Quader')
        for o in cols:
            if len(o.data.vertices) != 8 or not o.name.startswith(o.parent.name + '.col_'): bad.append(f'{o.name}: kein 8-Ecken-Quader/Name')
        for o in names.values():
            if o.type == 'EMPTY' and o is not r and not o.get('mark'): bad.append(f'{o.name}: Empty ohne mark')
            if o.type == 'MESH' and '_k' in o.name: bad.append(f'{o.name}: Rest-Objekt')
    for n, p in PARTS.items():
        o = bpy.data.objects.get(n)
        if not o or o.get('part') != p: bad.append(f'{n}: Prop part != {p}')
    if bpy.data.objects['p_desk.screen'].data.materials[0].name != 'screen': bad.append('p_desk.screen: Material')
    if 'neon' not in [m.name for m in bpy.data.objects['p_neon.body'].data.materials]: bad.append('p_neon: Material neon fehlt')
    if {'prop_sig_g', 'prop_sig_y'} - {m.name for m in bpy.data.objects['p_chute_panel.lamp'].data.materials}: bad.append('p_chute_panel.lamp: Materialien prop_sig_g/y fehlen')
    print('CHECK', 'OK' if not bad else 'FEHLER'); [print('  ', b) for b in bad]
    return not bad

def stats():
    for r in roots:
        ms = [o for o in _desc(r) if o.type == 'MESH' and not o.get('col')]
        tris = sum(len(p.vertices) - 2 for o in ms for p in o.data.polygons)
        pts = [o.matrix_world @ Vector(c) for o in ms for c in o.bound_box]
        lo = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts))); hi = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
        d = hi - lo; ncol = len([o for o in _desc(r) if o.get('col')])
        print(f'STAT {r.name:10s} {tris:6d} tris  {d.x:.2f} x {d.y:.2f} x {d.z:.2f} m  z {lo.z:.2f}..{hi.z:.2f}  col {ncol}')

bpy.context.view_layer.update()
ok = check(); stats()
for r in roots:
    ms = [o for o in _desc(r) if o.type == 'MESH' and not o.get('col')]
    dist = .5 if r.name == 'p_truck' else .3
    for i, o in enumerate(ms):
        bake_ao(o, strength=.55, dist=dist, samples=24, keep=ms)
        wear(o, bottom=.35 if r.name != 'p_truck' else .6, seed=i + 1)
export_lib(roots, 'props')

if '--nopreview' not in ARGS:
    VIEWS = {
        'p_rack': [((-2.9, -4.9, 2.1), (0, 0, 1.1), 35)],
        'p_bench': [((-1.5, -2.7, 1.9), (0, .05, 1.15), 35)],
        'p_pack': [((-1.7, -2.6, 2.0), (0, 0, .85), 35)],
        'p_desk': [((-1.7, -2.6, 1.7), (0, -.2, .7), 35)],
        'p_safe': [((-1.1, -2.3, 1.5), (0, 0, .75), 35), ((1.0, -2.6, 1.5), (-.1, 0, .7), 35)],
        'p_chute': [((-4.2, -7.6, 2.2), (0, 0, 4.7), 30), ((-2.2, -3.2, 1.5), (0, 0, 3.3), 30)],
        'p_chute_panel': [((-1.25, -1.85, 1.75), (0, 0, .9), 35), ((-1.25, -1.85, 1.75), (0, 0, .9), 35), ((.25, -.95, 1.62), (.02, .02, 1.06), 35), ((1.6, 1.3, 1.5), (0, 0, .7), 35), ((2.2, -.35, 1.2), (0, -.1, 1.0), 35)],
        'p_pegwall': [((-1.7, -4.2, 1.8), (0, 0, 1.4), 35)],
        'p_range': [((.35, -3.75, 1.65), (0, 3.3, 1.25), 24), ((-3.0, -7.4, 4.6), (0, -.5, .6), 30)],
        'p_truck': [((7.2, -6.2, 2.9), (0, 0, 1.3), 35), ((-7.5, -5.0, 3.6), (-.5, 0, 1.2), 35)],
        'p_shutter': [((-2.4, -6.2, 2.0), (0, 0, 1.8), 35)],
        'p_neon': [((-.9, -3.3, .9), (0, 0, .4), 35)],
        'p_lamp': [((-1.1, -1.9, 2.0), (0, 0, 1.75), 35), ((-.8, -1.3, .3), (0, 0, 1.4), 35)],
    }
    only = [a for a in ARGS if a.startswith('p_')]
    for r in roots:
        if only and r.name not in only: continue
        for o in [x for q in roots for x in _desc(q)]: o.hide_render = True
        for o in _desc(r): o.hide_render = bool(o.get('col'))
        r.location = (0, 0, {'p_shutter': 3.6, 'p_lamp': 1.4}.get(r.name, 0)); bpy.context.view_layer.update()
        for vi, (eye, tgt, lens) in enumerate(VIEWS[r.name]):
            if r.name == 'p_safe' and vi == 1: bpy.data.objects['p_safe.door'].rotation_euler.z = -1.75
            if r.name == 'p_truck' and vi == 1: bpy.data.objects['p_truck.gate'].rotation_euler.y = -1.57
            if r.name == 'p_chute_panel': bpy.data.objects['p_chute_panel.lever'].rotation_euler.x = LEVER_PULL if vi in (1, 4) else 0
            preview(f'props-{r.name[2:]}' + (f'-{vi + 1}' if vi else ''), eye, tgt, lens=lens, res=(1100, 680))
        r.location = (0, 0, 0)
print('DONE', 'CHECK OK' if ok else 'CHECK FEHLER')
