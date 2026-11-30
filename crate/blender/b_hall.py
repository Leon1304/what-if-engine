# Crate & Caliber – Lagerhalle mit Hof → crate/assets/hall.glb (siehe crate/ASSETS.md, Abschnitt „hall.glb“).
# Headless:
#   /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python crate/blender/b_hall.py [-- --noao --nopreview]
#
# Aufbau (Blender-Achsen, Meter, Hallenboden z = 0, innen x −16…16, y −11…11):
#   Westwand: Abladefläche unter dem Lieferschacht (Holzgeländer, Warnschilder) · Nordwest: Personaltür + Spawn
#   Nordmitte: Regalzone (2 Reihen à 3 Plätze, Gang 3,7 m) · Nordost: Schießstand (abgetrennte Bucht)
#   Südwest: Büro (Glaswand, Teppich, Schreibtisch, Tresor) · Südmitte: Schauraum (2 Lochwände, Neon darüber)
#   Südost: Werkbänke · Ost: Packplätze zwischen den 3 Ladetoren → Hof mit 3 Lkw-Stellplätzen, Zaun, Tor, Straße, Nachbarhallen.
# Hauptgang y ≈ −4…5 von der Abladefläche bis zu den Toren bleibt frei.
import os; __core__ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'core.py'); exec(compile(open(__core__).read(), __core__, 'exec'))
import time
import numpy as np

T0 = time.time()
def log(*a): print(f'[{time.time() - T0:6.1f}s]', *a, flush=True)
pi = math.pi
NOAO, NOPREV = '--noao' in ARGS, '--nopreview' in ARGS
clear_scene()
for m in list(bpy.data.materials): bpy.data.materials.remove(m)

# ---------------------------------------------------------------- eigene Farben (Präfix hall_)
PAL.update({
    'hall_brick_l':  ('#98523a', .9, 0),     # einzelne hervorstehende, hellere Ziegel
    'hall_brick_l2': ('#a8634a', .9, 0),
    'hall_socle':    ('#3f1e16', .9, 0),     # dunkel gestrichener Sockel
    'hall_coping':   ('#8d8379', .85, 0),    # Abdeckung über dem Backstein, Fensterbänke
    'hall_frame':    ('#6f777e', .5, .5),    # Fenster- und Torrahmen, Torkasten
    'hall_alu':      ('#b7bcc1', .4, .7),
    'hall_carpet':   ('#5a2b2b', .95, 0),
    'hall_carpet_b': ('#2e2a2a', .95, 0),
    'hall_panel':    ('#d6d3cb', .7, 0),
    'hall_acoustic': ('#46504a', .92, 0),
    'hall_mat':      ('#393d40', .95, 0),
    'hall_ground':   ('#77736a', .95, 0),
    'hall_fence':    ('#2f4a3b', .6, .3),
    'hall_tin_b':    ('#5b6f83', .65, .2),
    'hall_tin_c':    ('#c4bba0', .7, .1),
    'hall_tin_g':    ('#5d7858', .65, .15),
    'hall_cont_b':   ('#2d5b88', .6, .2),
    'hall_cont_r':   ('#97402c', .65, .15),
    'hall_drum_b':   ('#2b5c9c', .55, .3),
    'hall_drum_g':   ('#4b6939', .6, .2),
    'hall_cab':      ('#98a1a4', .5, .4),
    'hall_window_d': ('#27353f', .2, .3),
    'hall_cork':     ('#b08a5c', .9, 0),
    'hall_red_lamp': ('#ff3a28', .4, 0),
    'hall_exit':     ('#38b862', .5, 0),
})
EMIT['hall_red_lamp'] = 3.0
EMIT['hall_exit'] = 2.0

# ---------------------------------------------------------------- Sammel-Meshes: je (Gruppe, Material) ein Objekt
# Gruppen: shell (Boden, Wände), in (Einbauten innen), roof (alles oben: Dach, Träger, Leuchten), yard (Hof), far (Kulisse)
ACC = {}

def add(grp, mat, bm, bev=None, sharp=40):
    if bev: bevel(bm, bev[0], bev[1])
    for f in bm.faces: f.smooth = True
    for e in bm.edges:
        if len(e.link_faces) == 2 and e.calc_face_angle(0) > math.radians(sharp): e.smooth = False
    dst = ACC.get((grp, mat))
    if dst is None: dst = ACC[(grp, mat)] = bmesh.new()
    bm.verts.index_update()
    vm = [dst.verts.new(v.co) for v in bm.verts]
    for f in bm.faces:
        try:
            nf = dst.faces.new([vm[v.index] for v in f.verts]); nf.smooth = f.smooth
        except ValueError: pass
    for e in bm.edges:
        if not e.smooth:
            de = dst.edges.get((vm[e.verts[0].index], vm[e.verts[1].index]))
            if de: de.smooth = False
    bm.free()

# ---------------------------------------------------------------- Grundformen
def bx(x0, x1, y0, y1, z0, z1):
    return box(abs(x1 - x0), abs(y1 - y0), abs(z1 - z0), at=((x0 + x1) / 2, (y0 + y1) / 2, min(z0, z1)))

def beam(p0, p1, w, h, up=(0, 0, 1)):
    """Quader entlang p0→p1 (Mittellinie), Breite w quer, Höhe h entlang `up`."""
    p0, p1 = Vector(p0), Vector(p1); d = p1 - p0; ax = d.normalized()
    u = Vector(up); u = (u - ax * u.dot(ax)).normalized(); side = u.cross(ax)
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=(d.length, w, h), verts=bm.verts)
    R = Matrix((ax, side, u)).transposed(); c = (p0 + p1) / 2
    for v in bm.verts: v.co = R @ v.co + c
    return bm

def tube(p0, p1, r, seg=8, caps=True):
    p0, p1 = Vector(p0), Vector(p1); d = p1 - p0
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=caps, segments=seg, radius1=r, radius2=r, depth=d.length)
    q = Vector((0, 0, 1)).rotation_difference(d.normalized())
    bmesh.ops.rotate(bm, cent=(0, 0, 0), matrix=q.to_matrix(), verts=bm.verts)
    bmesh.ops.translate(bm, vec=(p0 + p1) / 2, verts=bm.verts); return bm

def fpoly(pts, z=0.0):
    bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x, y, z)) for x, y in pts]); f.normal_update()
    if f.normal.z < 0: f.normal_flip()
    return bm

def fquad(x0, x1, y0, y1, z): return fpoly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z)

def xf(bm, rz=0.0, at=(0, 0, 0)):
    bm.transform(Matrix.Translation(Vector(at)) @ Matrix.Rotation(rz, 4, 'Z')); return bm

TXT_FRONT = Matrix.Rotation(pi / 2, 4, 'X')    # Text aus der XY-Ebene hochkant, Vorderseite −y
_FONTS = {}
def font(name='impact'):
    if name not in _FONTS:
        p = {'impact': '/System/Library/Fonts/Supplemental/Impact.ttf',
             'din': '/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf'}[name]
        _FONTS[name] = bpy.data.fonts.load(p) if os.path.exists(p) else None
    return _FONTS[name]

def text_bm(body, size, maxw=None, fnt='impact', align='CENTER'):
    """Flacher Text (Vorderseite +z) in der XY-Ebene, Mitte im Ursprung; maxw = höchstens so breit (skaliert)."""
    cu = bpy.data.curves.new('_txt', 'FONT'); cu.body = body; cu.size = size; cu.align_x = align; cu.align_y = 'CENTER'
    f = font(fnt)
    if f: cu.font = f
    cu.resolution_u = 2
    o = bpy.data.objects.new('_txt', cu); bpy.context.scene.collection.objects.link(o)
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
    bpy.data.objects.remove(o); bpy.data.curves.remove(cu)
    bm = bmesh.new(); bm.from_mesh(me); bpy.data.meshes.remove(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    if maxw and bm.verts:
        xs = [v.co.x for v in bm.verts]; w = max(xs) - min(xs)
        if w > maxw: bmesh.ops.scale(bm, vec=(maxw / w, maxw / w, 1), verts=bm.verts)
    for fc in bm.faces:
        fc.normal_update()
        if fc.normal.z < 0: fc.normal_flip()
    return bm

def floor_text(grp, mat, body, size, x, y, rz, z=.003, maxw=None):
    add(grp, mat, xf(text_bm(body, size, maxw), rz, (x, y, z)))

PROF = [(0, 0), (.32, 0), (.42, 1), (.78, 1), (.88, 0)]
def sheet(P, s0, s1, t0, top, holes=(), period=.25, depth=.035, levels=(), D=None, step=None):
    """Trapezblech/Wandfläche: P(s, t, n) → Punkt, n = Rippenhöhe. Löcher (s0, s1, t0, t1). Gibt bmesh zurück."""
    topf = top if callable(top) else (lambda s, v=top: v)
    def nat(s):
        if not depth: return 0.0
        u = ((s - s0) / period) % 1.0
        pts = PROF + [(1.0, 0)]
        for (u0, a), (u1, b) in zip(pts, pts[1:]):
            if u0 <= u <= u1: return depth * (a + (b - a) * (u - u0) / max(u1 - u0, 1e-9))
        return 0.0
    ss = {s0, s1}
    if depth:
        k = 0
        while s0 + k * period < s1:
            for u, _ in PROF:
                s = s0 + (k + u) * period
                if s0 < s < s1: ss.add(round(s, 5))
            k += 1
    else:
        st = step or period; s = s0 + st
        while s < s1 - 1e-6: ss.add(round(s, 5)); s += st
    for h in holes:
        for v in (h[0], h[1]):
            if s0 < v < s1: ss.add(v)
    ss = sorted(ss)
    lv_all = sorted(set(levels) | {h[2] for h in holes} | {h[3] for h in holes})
    bm = bmesh.new(); cache = {}
    def V(s, t):
        key = (round(s, 4), round(t, 4)); v = cache.get(key)
        if v is None: v = cache[key] = bm.verts.new(P(s, t, nat(s)))
        return v
    def face(a, b, c, d):
        try: bm.faces.new((a, b, c, d))
        except ValueError: pass
    for sa, sb in zip(ss, ss[1:]):
        if sb - sa < 1e-5: continue
        sm = (sa + sb) / 2; ta, tb = topf(sa), topf(sb); tmin = min(ta, tb)
        cut = sorted((h[2], h[3]) for h in holes if h[0] < sm < h[1])
        ivs, cur = [], t0
        for h2, h3 in cut:
            if h2 > cur + 1e-5: ivs.append((cur, min(h2, tmin)))
            cur = max(cur, h3)
        ivs.append((cur, None))
        for a, b in ivs:
            if b is None:
                if a >= tmin - 1e-4: continue
                lv = [a] + [l for l in lv_all if a + 1e-4 < l < tmin - 1e-4]
                for la, lb in zip(lv, lv[1:]): face(V(sa, la), V(sb, la), V(sb, lb), V(sa, lb))
                face(V(sa, lv[-1]), V(sb, lv[-1]), V(sb, tb), V(sa, ta))
            else:
                if b - a < 1e-4: continue
                lv = [a] + [l for l in lv_all if a + 1e-4 < l < b - 1e-4] + [b]
                for la, lb in zip(lv, lv[1:]): face(V(sa, la), V(sb, la), V(sb, lb), V(sa, lb))
    if D is not None:
        D = Vector(D)
        for f in bm.faces:
            f.normal_update()
            if f.normal.dot(D) < 0: f.normal_flip()
    return bm

def segs(a, b, holes):
    out, cur = [], a
    for h0, h1 in sorted(holes):
        if h1 <= cur or h0 >= b: continue
        if h0 > cur: out.append((cur, h0))
        cur = max(cur, h1)
    if cur < b: out.append((cur, b))
    return out

def bake_all(objs, dist=1.5, strength=.55, samples=16):
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'; sc.cycles.samples = samples; sc.cycles.seed = 0
    if hasattr(sc.cycles, 'device'): sc.cycles.device = 'CPU'
    if sc.world is None: sc.world = bpy.data.worlds.new('World')
    sc.world.light_settings.distance = dist
    skip = [o for o in OBJ.values() if o not in objs]
    for o in skip: o.hide_render = True
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs:
        me = o.data
        for a in [a for a in me.color_attributes if a.name == 'AO']: me.color_attributes.remove(a)
        ca = me.color_attributes.new('AO', 'BYTE_COLOR', 'CORNER'); me.color_attributes.active_color = ca
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    sc.render.bake.target = 'VERTEX_COLORS'
    bpy.ops.object.bake(type='AO')
    for o in skip: o.hide_render = False
    for o in objs:
        ca = o.data.color_attributes['AO']; n = len(ca.data)
        a = np.empty(n * 4, dtype=np.float32); ca.data.foreach_get('color', a); a = a.reshape(n, 4)
        v = 1 - strength * (1 - a[:, 0]); a[:, 0] = a[:, 1] = a[:, 2] = v; a[:, 3] = 1
        ca.data.foreach_set('color', a.ravel())
def white_ao(o):
    me = o.data
    for a in [a for a in me.color_attributes if a.name == 'AO']: me.color_attributes.remove(a)
    ca = me.color_attributes.new('AO', 'BYTE_COLOR', 'CORNER'); me.color_attributes.active_color = ca
    n = len(ca.data); ca.data.foreach_set('color', np.ones(n * 4, dtype=np.float32))

def grime(o, spots, seed=1):
    """Flecken/Spuren (Weltkoordinaten = lokale, Halle liegt im Ursprung) in die AO-Farbe multiplizieren."""
    me = o.data; ca = me.color_attributes['AO']; n = len(me.loops)
    vi = np.empty(n, dtype=np.int32); me.loops.foreach_get('vertex_index', vi)
    co = np.empty(len(me.vertices) * 3, dtype=np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3)[vi]
    a = np.empty(n * 4, dtype=np.float32); ca.data.foreach_get('color', a); a = a.reshape(n, 4)
    f = np.ones(n, dtype=np.float32)
    for (cx, cy), r, k in spots:
        d = np.sqrt((co[:, 0] - cx) ** 2 + (co[:, 1] - cy) ** 2)
        f *= 1 - k * np.clip(1 - d / r, 0, 1) ** 1.5
    a[:, :3] *= f[:, None]; ca.data.foreach_set('color', a.ravel())

# @@ENDE_HILFEN – b_hall2.py übernimmt alles bis hier (Palette, Sammel-Meshes, Grundformen, Text, sheet, AO-Bake)

# ---------------------------------------------------------------- Halle: Maße
HX, HY = 16.0, 11.0
BRI, BRO = -0.06, 0.36                          # Backstein innen/außen (d: Abstand nach außen von der Innenlinie)
RIDGE, EAVE = 9.0, 7.0
ALPHA = math.atan2(RIDGE - EAVE, HY)
def zr(t): return RIDGE - (RIDGE - EAVE) * abs(t) / HY          # Oberkante Binder / Unterkante Pfette bei Abstand t vom First
def rn(side): return Vector((0, side * math.sin(ALPHA), math.cos(ALPHA)))
def RP(x, side, t, n=0.0): return Vector((x, side * t, zr(t) + .16)) + rn(side) * n   # Punkt auf der Dachhaut

# Wände als gedrehte „Nordwand“: s entlang der Wand, d nach außen. N: s = x, S: s = −x, W: s = y, E: s = −y
ROT = {'N': 0.0, 'S': pi, 'W': pi / 2, 'E': -pi / 2}
OFF = {'N': (0, HY), 'S': (0, -HY), 'W': (-HX, 0), 'E': (HX, 0)}
HALF = {'N': HX, 'S': HX, 'W': HY, 'E': HY}
def WP(w, s, t, d):
    c, si = round(math.cos(ROT[w])), round(math.sin(ROT[w]))
    return Vector((s * c - d * si + OFF[w][0], s * si + d * c + OFF[w][1], t))
def onw(w, bm):
    return xf(bm, ROT[w], (OFF[w][0], OFF[w][1], 0))
def wadd(grp, mat, w, bm, bev=None): add(grp, mat, onw(w, bm), bev)
def ws(w, x, y): return {'N': x, 'S': -x, 'W': y, 'E': -y}[w]
INW = {w: (WP(w, 0, 0, -1) - WP(w, 0, 0, 0)) for w in 'NSWE'}

def top_in(w): return (lambda s: 7.16) if w in 'NS' else (lambda s: zr(s) + .155)
def top_out(w): return (lambda s: 7.10) if w in 'NS' else (lambda s: zr(s) + .155)

# ---------------------------------------------------------------- Kollision (erst nach dem AO-Bake als Objekte)
COLS = []
def col(name, x0, x1, y0, y1, z0, z1): COLS.append((name, bx(min(x0, x1), max(x0, x1), min(y0, y1), max(y0, y1), z0, z1)))
def colw(name, w, s0, s1, d0, d1, z0, z1):
    a, b = WP(w, s0, z0, d0), WP(w, s1, z1, d1); col(name, a.x, b.x, a.y, b.y, z0, z1)
def colbm(name, bm): COLS.append((name, bm))
def colr(name, cx, cy, sx, sy, z0, z1, rz=0.0):
    COLS.append((name, xf(box(sx, sy, z1 - z0, at=(0, 0, z0)), rz, (cx, cy, 0))))

# ---------------------------------------------------------------- Öffnungen, Stützen
DOORS_Y = [-6.0, 0.0, 6.0]
OPEN = {w: [] for w in 'NSWE'}
for yc in DOORS_Y: OPEN['E'].append((-yc - 1.8, -yc + 1.8, 0.0, 3.6, 'dock'))
OPEN['N'].append((-13.5, -12.5, 0.0, 2.15, 'staff'))
for xc in (-13.33, -8.0, -2.67, 2.67, 8.0, 13.33): OPEN['N'].append((xc - 1.4, xc + 1.4, 3.5, 5.3, 'hwin'))
for xc in (-13.33, 2.67, 8.0, 13.33): OPEN['S'].append((-xc - 1.4, -xc + 1.4, 3.5, 5.3, 'hwin'))
for yc in (-8.25, -2.75, 2.75, 8.25): OPEN['W'].append((yc - 1.3, yc + 1.3, 3.5, 5.3, 'hwin'))
OPEN['W'] += [(-8.6, -6.6, 1.0, 2.2, 'lwin')]
# Durchbruch zu Halle 2 (Westwand, nördlich der Abladefläche): 5 m breit, 3,2 m hoch; zu bis zum Kauf (Teil annex_wall)
ANX_Y0, ANX_Y1, ANX_H = 5.7, 10.7, 3.2
OPEN['W'].append((ANX_Y0, ANX_Y1, 0.0, ANX_H, 'annex'))
for w in OPEN: OPEN[w].sort()
TRX = [-10.67, -5.33, 0.0, 5.33, 10.67]
COLPOS = {'N': TRX, 'S': TRX, 'W': [-5.5, 0.0, 5.5], 'E': [-9.4, -3.0, 3.0, 9.4]}

log('Wände')
TL = [3.3, 4.2, 5.3, 6.2]
BL = [.35, .7, 1.2, 1.9]
def wave(s, k): return .44 + .09 * math.sin(s * 1.7 + k) + .05 * math.sin(s * 4.3 + 2 * k) + .025 * math.sin(s * 9.1 + k)

for w in 'NSWE':
    L = HALF[w]; H = [h[:4] for h in OPEN[w]]; Din = INW[w]
    add('shell', 'tin_red', sheet(lambda s, t, n, w=w: WP(w, s, t, -n), -L, L, 2.6, top_in(w), H, .25, .035, TL, Din))
    add('shell', 'tin_red', sheet(lambda s, t, n, w=w: WP(w, s, t, .3 + n), -(L + .3), L + .3, 2.6, top_out(w), H, .25, .035, TL[::2], -Din))
    add('shell', 'brick', sheet(lambda s, t, n, w=w: WP(w, s, t, BRI), -(L + BRI), L + BRI, 0, 2.6, H, .8, 0, BL, Din))
    add('shell', 'brick', sheet(lambda s, t, n, w=w: WP(w, s, t, BRO), -(L + BRO), L + BRO, -.05, 2.6, H, 1.2, 0, BL[::2], -Din))
    # dunkel gestrichener Sockel mit welliger Oberkante (innen und außen)
    add('shell', 'hall_socle', sheet(lambda s, t, n, w=w: WP(w, s, t, BRI - .004), -(L + BRI), L + BRI, 0,
                                     lambda s, w=w: wave(s, ord(w)), H, .3, 0, (), Din))
    add('shell', 'hall_socle', sheet(lambda s, t, n, w=w: WP(w, s, t, BRO + .004), -(L + BRO), L + BRO, -.05,
                                     lambda s, w=w: wave(s, ord(w) + 3) + .12, H, .3, 0, (), -Din))
    # Abdeckung über dem Backstein
    cl = (L + .42) if w in 'NS' else (L - .11)
    for a, b in segs(-cl, cl, [(h[0], h[1]) for h in H if h[2] < 2.69 and h[3] > 2.6]):
        wadd('shell', 'hall_coping', w, bx(a, b, -.11, .42, 2.6, 2.69), (.02, 2))
    # Stahlstützen bündig in der Wand (Flansch innen sichtbar)
    for s in COLPOS[w]:
        ztop = 7.0 if w in 'NS' else zr(s) - .46
        wadd('shell', 'steel_blue', w, bx(s - .13, s + .13, -.10, -.06, 0, ztop), (.008, 1))
        wadd('shell', 'steel_blue', w, bx(s - .012, s + .012, -.06, 0, 2.69, ztop))
        wadd('shell', 'steel_blue', w, bx(s - .19, s + .19, -.17, -.06, 0, .025), (.006, 1))
        for ds in (-.14, .14):
            for dd in (-.145,):
                wadd('shell', 'steel_grey', w, cyl(.018, .04, at=(s + ds, dd, .025), seg=6))
    # Kollision Wand (Torlöcher bleiben offen)
    top = 7.2 if w in 'NS' else 9.2
    dock = [(h[0], h[1], h[3]) for h in H if h[2] == 0.0 and h[1] - h[0] > 3]      # Tore + Durchbruch
    for i, (a, b) in enumerate(segs(-(L + .36), L + .36, [d[:2] for d in dock])):
        colw(f'col_wall_{w}{i}', w, a, b, -.10, .36, 0, top)
    for i, (a, b, hz) in enumerate(dock):
        colw(f'col_lintel_{w}{i}', w, a, b, -.10, .36, hz, top)

# einzelne hervorstehende Ziegel (hellere Steine im Verband)
log('Ziegel')
rnd = random.Random(7)
def bricks(w, d0, sgn, n, s_lim=None):
    L = HALF[w] - .1; H = OPEN[w]; cols = COLPOS[w]; placed = set()
    course = 2.6 / 30
    tries = 0
    while n > 0 and tries < n * 20:
        tries += 1
        r = rnd.randint(8, 28); k = rnd.randint(int(-L / .25), int(L / .25))
        s = k * .25 + (.125 if r % 2 else 0)
        if s_lim and not (s_lim[0] < s < s_lim[1]): continue
        if abs(s) > L - .15 or (r, k) in placed: continue
        z = r * course
        if any(h[0] - .2 < s < h[1] + .2 and h[2] - .12 < z < h[3] + .1 for h in H): continue
        if any(abs(s - c) < .32 for c in cols) and sgn < 0: continue
        placed.add((r, k)); n -= 1
        p = rnd.uniform(.014, .03); m = rnd.choice(('hall_brick_l', 'hall_brick_l', 'hall_brick_l2', 'brick_d'))
        dd = (d0 - p, d0 + .002) if sgn < 0 else (d0 - .002, d0 + p)
        wadd('shell', m, w, bx(s - .115, s + .115, dd[0], dd[1], z + .006, z + course - .006), (.006, 1))
for w in 'NSWE': bricks(w, BRI, -1, int(HALF[w] * 2 * 3.2))
bricks('E', BRO, +1, 60)
bricks('N', BRO, +1, 25, (6, 16)); bricks('S', BRO, +1, 25, (-16, -6))

# ---------------------------------------------------------------- Fenster
log('Fenster')
def window(w, s0, s1, z0, z1, low):
    d0, d1 = (-.09, .39) if low else (-.05, .35); fw = .07; G = 'shell'
    for b in (bx(s0, s1, d0, d1, z0, z0 + fw), bx(s0, s1, d0, d1, z1 - fw, z1),
              bx(s0, s0 + fw, d0, d1, z0, z1), bx(s1 - fw, s1, d0, d1, z0, z1)):
        wadd(G, 'hall_frame', w, b, (.012, 1))
    wadd(G, 'glass', w, bx(s0 + fw, s1 - fw, .155, .165, z0 + fw, z1 - fw))
    W, H = s1 - s0 - 2 * fw, z1 - z0 - 2 * fw
    nv = max(1, round(W / .48)) - 1; nh = max(1, round(H / .42)) - 1
    for i in range(1, nv + 1):
        si = s0 + fw + i * W / (nv + 1); wadd(G, 'hall_frame', w, bx(si - .02, si + .02, .11, .21, z0 + fw, z1 - fw))
    for i in range(1, nh + 1):
        zi = z0 + fw + i * H / (nh + 1); wadd(G, 'hall_frame', w, bx(s0 + fw, s1 - fw, .11, .21, zi - .02, zi + .02))
    wadd(G, 'hall_coping', w, bx(s0 - .07, s1 + .07, d1 - .03, d1 + .12, z0 - .06, z0), (.01, 1))
    if low:
        wadd(G, 'hall_coping', w, bx(s0 - .05, s1 + .05, -.24, d0 + .01, z0 - .05, z0), (.01, 1))
        n = int(W / .15)
        for i in range(n + 1):
            si = s0 + fw + .04 + i * (W - .08) / n
            wadd(G, 'frame_dark', w, tube((si, -.17, z0 + fw), (si, -.17, z1 - fw), .011, 6))
        for zz in (z0 + .2, z1 - .25):
            wadd(G, 'frame_dark', w, bx(s0 + fw, s1 - fw, -.195, -.145, zz, zz + .04))
        for si in (s0 + .02, s1 - .02):
            for zz in (z0 + .2, z1 - .25):
                wadd(G, 'frame_dark', w, bx(si - .03, si + .03, -.2, -.09, zz - .01, zz + .05))
for w in 'NSWE':
    for h in OPEN[w]:
        if h[4] in ('hwin', 'lwin'): window(w, h[0], h[1], h[2], h[3], h[4] == 'lwin')

# Lüftungsgitter in den Giebeln
for w in 'WE':
    for d0, d1 in ((-.08, 0), (.3, .38)):
        wadd('shell', 'hall_frame', w, bx(-.75, .75, d0, d1, 7.55, 7.62), (.008, 1))
        wadd('shell', 'hall_frame', w, bx(-.75, .75, d0, d1, 8.38, 8.45), (.008, 1))
        for s in (-.75, .75): wadd('shell', 'hall_frame', w, bx(s - .04, s + .04, d0, d1, 7.55, 8.45), (.008, 1))
        for i in range(6):
            z = 7.66 + i * .12
            wadd('shell', 'frame_dark', w, bx(-.71, .71, d0 + .01, d1 - .01, z, z + .03))

# ---------------------------------------------------------------- Boden
log('Boden')
def grid_bm(x0, x1, y0, y1, z, cell):
    nx, ny = max(1, round((x1 - x0) / cell)), max(1, round((y1 - y0) / cell))
    bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=nx, y_segments=ny, size=.5)
    bmesh.ops.scale(bm, vec=(x1 - x0, y1 - y0, 1), verts=bm.verts)
    bmesh.ops.translate(bm, vec=((x0 + x1) / 2, (y0 + y1) / 2, z), verts=bm.verts)
    for f in bm.faces:
        f.normal_update()
        if f.normal.z < 0: f.normal_flip()
    return bm
add('shell', 'concrete', grid_bm(-HX - .36, HX + .36, -HY - .36, HY + .36, 0, .5))
# Fugen im Estrich
for x in TRX: add('shell', 'concrete_d', fquad(x - .008, x + .008, -HY, HY, .001))
for y in (-5.5, 5.5): add('shell', 'concrete_d', fquad(-HX, HX, y - .008, y + .008, .001))

# ---------------------------------------------------------------- Bodenmarkierungen
Z_LINE, Z_HAZ, Z_TXT = .002, .0025, .003
def yline(x0, y0, x1, y1, w=.1, mat='hazard_y', z=Z_LINE):
    p0, p1 = Vector((x0, y0)), Vector((x1, y1)); d = (p1 - p0).normalized(); n = Vector((-d.y, d.x)) * w / 2
    add('in', mat, fpoly([p0 - n, p1 - n, p1 + n, p0 + n], z))
def hazard(x0, y0, x1, y1, w=.22, seg=.4, z=Z_HAZ):
    p0, p1 = Vector((x0, y0)), Vector((x1, y1)); L = (p1 - p0).length; d = (p1 - p0) / L; n = Vector((-d.y, d.x))
    sl = w * .8; i = -1
    while True:
        a = i * seg
        if a > L: break
        cl = lambda t: max(0.0, min(L, t))
        pts = [p0 + d * cl(a) - n * w / 2, p0 + d * cl(a + seg) - n * w / 2, p0 + d * cl(a + seg + sl) + n * w / 2, p0 + d * cl(a + sl) + n * w / 2]
        if (pts[1] - pts[0]).length + (pts[2] - pts[3]).length > .01:
            add('in', 'hazard_y' if i % 2 == 0 else 'hazard_k', fpoly(pts, z))
        i += 1
def rect_lines(x0, x1, y0, y1, w=.1, sides='nsew'):
    if 's' in sides: yline(x0 - w / 2, y0, x1 + w / 2, y0, w)
    if 'n' in sides: yline(x0 - w / 2, y1, x1 + w / 2, y1, w)
    if 'w' in sides: yline(x0, y0, x0, y1, w)
    if 'e' in sides: yline(x1, y0, x1, y1, w)
def arrow(x, y, rz, s=1.0, mat='paint_w'):
    pts = [(-.6, -.11), (.12, -.11), (.12, -.3), (.6, 0), (.12, .3), (.12, .11), (-.6, .11)]
    add('in', mat, xf(fpoly([(px * s, py * s) for px, py in pts], Z_LINE), rz, (x, y, 0)))

# Abladefläche
PC = Vector((-12.3, 2.6)); PR = 2.5
for (ax, ay), (bx_, by) in (((-1, -1), (1, -1)), ((1, -1), (1, 1)), ((1, 1), (-1, 1)), ((-1, 1), (-1, -1))):
    hazard(PC.x + ax * (PR + .11), PC.y + ay * (PR + .11), PC.x + bx_ * (PR + .11), PC.y + by * (PR + .11))
for sx in (-1, 1):
    for sy in (-1, 1):
        cx, cy = PC.x + sx * (PR - .35), PC.y + sy * (PR - .35)
        yline(cx, cy, cx - sx * .8, cy, .09); yline(cx, cy - sy * .045, cx, cy - sy * .8, .09)
floor_text('in', 'paint_w', 'DROP ZONE', .62, PC.x + 1.55, PC.y, pi / 2, maxw=3.6)
yline(PC.x - 1.2, PC.y, PC.x + .6, PC.y, .06, 'paint_w'); yline(PC.x - .3, PC.y - .9, PC.x - .3, PC.y + .9, .06, 'paint_w')
# Regalzone
rect_lines(-8.6, 1.8, 5.25, 10.9, .1, 's')
yline(-8.6, 5.2, -8.6, 6.45, .1); yline(1.8, 5.2, 1.8, 6.45, .1)
yline(-8.6, 9.8, -8.6, 10.9, .1); yline(1.8, 9.8, 1.8, 10.9, .1)
yline(-8.35, 9.85, 1.55, 9.85, .07); yline(-8.35, 6.43, 1.55, 6.43, .07)
floor_text('in', 'hazard_y', 'STORAGE', .55, -3.4, 8.14, -pi / 2, maxw=2.4)
# Werkbank-Zone
rect_lines(1.35, 9.35, -10.94, -9.25, .1, 'nwe')
floor_text('in', 'hazard_y', 'WORKSHOP', .5, 5.33, -8.7, pi, maxw=3.2)
# Packzone + Tor-Sperrflächen
for yc in (-9.4, -3.0, 3.0):
    rect_lines(11.45, 13.85, yc - 1.3, yc + 1.03, .08)
for yc in DOORS_Y:
    rect_lines(13.9, 15.15, yc - 1.75, yc + 1.75, .08, 'nsw')
    for k in range(7):
        y0 = yc - 1.75 + k * .55
        p = [(13.9, y0), (13.9, y0 + .2), (15.1, y0 + .2 + 1.2), (15.1, y0 + 1.2)]
        p = [(x, max(yc - 1.75, min(yc + 1.75, yy))) for x, yy in p]
        if abs(p[1][1] - p[0][1]) + abs(p[2][1] - p[3][1]) > .02: add('in', 'hazard_y', fpoly(p, Z_LINE))
floor_text('in', 'hazard_y', 'SHIPPING', .6, 10.4, 0.0, -pi / 2, maxw=3.0)
# Hauptgang: Begrenzung + Pfeile Richtung Tore
yline(-9.0, -3.9, 11.0, -3.9, .1)
for x in (-6.0, -1.0, 4.0, 8.4): arrow(x, .9, 0, 1.1)
for x in (-1.0, 4.0): arrow(x, -1.6, 0, 1.1)
# Schießstand-Eingang, Büro, Schauraum
hazard(3.55, 7.45, 5.7, 7.45, .2)
floor_text('in', 'hazard_y', 'RANGE', .5, 4.6, 6.75, 0, maxw=2.0)
add('in', 'hall_mat', bx(-9.75, -.95, -10.92, -9.55, 0, .008), (.003, 1))
yline(-9.75, -9.45, -.95, -9.45, .06, 'paint_w')

# ---------------------------------------------------------------- Ladetore (Ostwand)
log('Tore')
for n, yc in enumerate(DOORS_Y, 1):
    c = -yc; G = 'shell'; w = 'E'
    for sg in (-1, 1):
        e = c + sg * 1.8
        wadd(G, 'hall_frame', w, bx(e, e + sg * .14, -.22, .44, 0, 3.74), (.015, 2))
        for k in range(7):
            wadd(G, 'hazard_y' if k % 2 == 0 else 'hazard_k', w, bx(e - sg * .01, e + sg * .15, -.235, .455, k * .2, k * .2 + .2))
        wadd(G, 'steel_grey', w, recess(bx(e - sg * .06, e + sg * .06, -.34, -.22, 0, 3.72), (0, -1, 0), .025, .05), (.006, 1))
        # Rammschutzpoller innen und außen
        for dd in (-.55, .95):
            s = c + sg * 2.18; P = WP(w, s, 0, dd)
            for z0, z1, m in ((0, .3, 'hazard_y'), (.3, .45, 'hazard_k'), (.45, .75, 'hazard_y'), (.75, .9, 'hazard_k'), (.9, 1.05, 'hazard_y')):
                add('in' if dd < 0 else 'yard', m, cyl(.1, z1 - z0, at=(P.x, P.y, z0), seg=12))
            add('in' if dd < 0 else 'yard', 'hazard_y', dome(.1, at=(P.x, P.y, 1.05), seg=12, rings=3, h=.06))
            add('in' if dd < 0 else 'yard', 'steel_grey', cyl(.16, .02, at=(P.x, P.y, 0), seg=12))
            col(f'col_bollard_{n}{"io"[dd > 0]}{sg + 1}', P.x - .11, P.x + .11, P.y - .11, P.y + .11, 0, 1.1)
        # Gummipuffer außen
        wadd('yard', 'rubber', w, bx(c + sg * 1.45, c + sg * 1.75, .44, .58, .25, .8), (.02, 2))
    wadd(G, 'hall_frame', w, bx(c - 1.94, c + 1.94, -.22, .44, 3.6, 3.74), (.015, 2))
    # Torkasten mit Motor
    wadd(G, 'steel_grey', w, bx(c - 2.0, c + 2.0, -.64, -.22, 3.74, 4.42), (.02, 2))
    for sg in (-1, 1): wadd(G, 'hall_frame', w, bx(c + sg * 2.0, c + sg * 2.07, -.66, -.2, 3.72, 4.44), (.008, 1))
    m0 = WP(w, c - 2.07, 4.05, -.45); m1 = WP(w, c - 2.45, 4.05, -.45)
    add('in', 'hall_drum_b', tube(m0, m1, .13, 12), (.01, 1))
    add('in', 'hall_frame', tube(m1, WP(w, c - 2.52, 4.05, -.45), .09, 10))
    add('in', 'frame_dark', tube(WP(w, c - 2.3, 4.05, -.45), WP(w, c - 2.3, 1.2, -.12), .012, 6))
    wadd('in', 'hazard_y', w, bx(c - 2.36, c - 2.24, -.18, -.06, 1.0, 1.4), (.01, 1))
    wadd('in', 'hazard_k', w, bx(c - 2.33, c - 2.27, -.19, -.17, 1.25, 1.33))
    b = text_bm(f'DOCK {n}', .3); b.transform(Matrix.Translation((c, -.645, 4.08)) @ TXT_FRONT); wadd('in', 'paint_w', w, b)
    # Schwelle unter dem Tor (erhaben, gelb-schwarz) + Kollision
    k = 0; s = c - 1.8
    while s < c + 1.8 - 1e-6:
        e = min(s + .3, c + 1.8)
        wadd('in', 'hazard_y' if k % 2 == 0 else 'hazard_k', w, bx(s, e, -.9, -.42, 0, .03), (.008, 1))
        s = e; k += 1
    colw(f'col_sill_{n}', w, c - 1.8, c + 1.8, -.9, -.42, 0, .03)
    # außen: Nummernschild, Strahler, Bodenstreifen
    wadd('yard', 'hazard_k', w, bx(c - .45, c + .45, .36, .41, 4.25, 4.95), (.01, 1))
    b = text_bm(str(n), .62); b.transform(Matrix.Translation((c, .412, 4.6)) @ Matrix.Rotation(pi, 4, 'Z') @ TXT_FRONT)
    wadd('yard', 'hazard_y', w, b)
    wadd('yard', 'hall_frame', w, bx(c - .05, c + .05, .36, .95, 5.3, 5.38), (.006, 1))
    wadd('yard', 'hall_frame', w, bx(c - .28, c + .28, .78, 1.12, 5.18, 5.36), (.01, 1))
    wadd('yard', 'light_warm', w, bx(c - .24, c + .24, .8, 1.1, 5.17, 5.18))
    hazard(16.55, yc - 1.8, 16.55, yc + 1.8, .3)

# ---------------------------------------------------------------- Personaltür (Nordwand) mit Notausgang-Schild
log('Personaltür, Einbauten')
w = 'N'
for b in (bx(-13.6, -13.5, -.12, .42, 0, 2.25), bx(-12.5, -12.4, -.12, .42, 0, 2.25), bx(-13.6, -12.4, -.12, .42, 2.15, 2.25)):
    wadd('shell', 'hall_frame', w, b, (.012, 1))
leaf = bx(-13.49, -12.51, .1, .15, 0, 2.14)
recess(leaf, (0, -1, 0), .12, .012); recess(leaf, (0, 1, 0), .12, .012)
wadd('shell', 'green_door', w, leaf, (.006, 1))
wadd('shell', 'glass', w, bx(-13.2, -12.8, .085, .095, 1.45, 1.85))
wadd('shell', 'hall_frame', w, bx(-13.24, -12.76, .08, .1, 1.41, 1.89))
wadd('shell', 'steel_grey', w, bx(-13.45, -12.55, .085, .1, 0, .25), (.004, 1))
wadd('in', 'hall_alu', w, tube((-13.4, .0, 1.0), (-12.6, .0, 1.0), .02, 8))
for sx in (-13.4, -12.6): wadd('in', 'hall_alu', w, bx(sx - .03, sx + .03, .0, .1, .97, 1.03))
wadd('in', 'hall_exit', w, bx(-13.32, -12.68, -.2, -.06, 2.36, 2.58), (.008, 1))
b = text_bm('EXIT', .17); b.transform(Matrix.Translation((-13.0, -.205, 2.47)) @ TXT_FRONT); wadd('in', 'paint_w', w, b)

def plate_text(grp, w, body, size, s, z, d, mat, maxw=None):
    b = text_bm(body, size, maxw); b.transform(Matrix.Translation((s, d, z)) @ TXT_FRONT); wadd(grp, mat, w, b)

def sign(grp, at, rz, wdt, hgt, style, lines):
    """Warnschild, Vorderseite −y (vor dem Drehen). style: danger | keepout | yellow | red | white | green."""
    bms = []
    def put(m, bm): bms.append((m, bm))
    plate = {'danger': 'paint_w', 'keepout': 'paint_w', 'yellow': 'sign_y', 'red': 'sign_red', 'white': 'paint_w', 'green': 'hall_exit'}[style]
    put(plate, bx(-wdt / 2, wdt / 2, 0, .012, -hgt / 2, hgt / 2))
    def txt(body, size, z, m, maxw):
        b = text_bm(body, size, maxw); b.transform(Matrix.Translation((0, -.004, z)) @ TXT_FRONT); put(m, b)
    if style in ('danger', 'keepout'):
        put('sign_red', bx(-wdt / 2 + .03, wdt / 2 - .03, -.002, 0, hgt / 2 - .03 - hgt * .42, hgt / 2 - .03))
        txt(lines[0], hgt * .3, hgt / 2 - .03 - hgt * .21, 'paint_w', wdt * .82)
        txt(lines[1], hgt * .28, -hgt * .2, 'hazard_k', wdt * .86)
    else:
        tm = {'yellow': 'hazard_k', 'red': 'paint_w', 'white': 'sign_red', 'green': 'paint_w'}[style]
        if style == 'yellow':
            for b in (bx(-wdt / 2 + .025, wdt / 2 - .025, -.002, 0, hgt / 2 - .05, hgt / 2 - .025),
                      bx(-wdt / 2 + .025, wdt / 2 - .025, -.002, 0, -hgt / 2 + .025, -hgt / 2 + .05)): put('hazard_k', b)
        n = len(lines)
        for i, ln in enumerate(lines):
            txt(ln, hgt * (.5 if n == 1 else .32), (0 if n == 1 else (hgt * .2 if i == 0 else -hgt * .2)), tm, wdt * .86)
    for m, b in bms:
        b.transform(Matrix.Translation(Vector(at)) @ Matrix.Rotation(rz, 4, 'Z'))
        add(grp, m, b, (.004, 1) if m == plate and len(b.verts) == 8 else None)

# ---------------------------------------------------------------- Abladefläche: Holzgeländer
def railing(p0, p1, gap=None, name='rail'):
    p0, p1 = Vector(p0), Vector(p1); L = (p1 - p0).length; d = (p1 - p0) / L
    parts = [(0, L)] if not gap else [(0, gap[0]), (gap[1], L)]
    for a, b in parts:
        n = max(1, math.ceil((b - a) / 1.6))
        for i in range(n + 1):
            p = p0 + d * (a + (b - a) * i / n)
            add('in', 'wood', bx(p.x - .05, p.x + .05, p.y - .05, p.y + .05, 0, 1.1), (.012, 2))
            add('in', 'wood_d', bx(p.x - .065, p.x + .065, p.y - .065, p.y + .065, 0, .04), (.008, 1))
        qa, qb = p0 + d * a, p0 + d * b
        for z, hh in ((1.0, .12), (.52, .09)):
            add('in', 'wood', beam(qa.to_3d() + Vector((0, 0, z)), qb.to_3d() + Vector((0, 0, z)), .07, hh), (.012, 2))
        for z in (.08,):
            add('in', 'hazard_y', beam(qa.to_3d() + Vector((0, 0, z)), qb.to_3d() + Vector((0, 0, z)), .03, .12))
        lo, hi = Vector((min(qa.x, qb.x), min(qa.y, qb.y))), Vector((max(qa.x, qb.x), max(qa.y, qb.y)))
        c = (qa + qb) / 2; colr(f'col_{name}_{int(a * 10)}', c.x, c.y, (qb - qa).length + .12, .12, 0, 1.15, math.atan2(d.y, d.x))   # auch schräg
RN, RS, RE = PC.y + PR + .45, PC.y - PR - .45, PC.x + PR + .2      # 5.55, −0.35, −9.6 (Gang zum Nordwest-Bereich 1,25 m)
BELT_X = -10.6                                                       # Förderband verlässt die Abladefläche nach Norden
# Nordseite bis zur Bandlücke, dann schräge Ecke zum Ostgeländer: Gang Regal 2 ↔ Geländer ≥ 1,6 m (Hauptweg vom Spawn)
CH0, CH1 = Vector((BELT_X + .45, RN)), Vector((RE, 4.2))
railing((-15.88, RN), (BELT_X - .45, RN), name='rail_n')
railing(CH0, CH1, name='rail_ne')
# Kettenabsperrung über der Bandlücke (Band läuft später darunter durch, Oberkante 0,8 m)
def chain(p0, p1, z, sag=.09, n=14):
    p0, p1 = Vector((p0[0], p0[1], 0)), Vector((p1[0], p1[1], 0))
    pts = [p0.lerp(p1, i / n) + Vector((0, 0, z - sag * 4 * (i / n) * (1 - i / n))) for i in range(n + 1)]
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        add('in', 'hazard_y' if i % 2 == 0 else 'hazard_k', tube(a, b, .018, 6))
    for q in (pts[0], pts[-1]):
        add('in', 'steel_grey', tube(q + Vector((0, -.06, 0)), q + Vector((0, .06, 0)), .012, 6))
    m = pts[n // 2]
    add('in', 'sign_y', bx(m.x - .14, m.x + .14, m.y - .006, m.y + .006, m.z - .26, m.z - .04), (.004, 1))
    b = text_bm('NO ENTRY', .05, .24); b.transform(Matrix.Translation((m.x, m.y - .007, m.z - .15)) @ TXT_FRONT); add('in', 'hazard_k', b)
    b = text_bm('NO ENTRY', .05, .24); b.transform(Matrix.Translation((m.x, m.y + .007, m.z - .15)) @ Matrix.Rotation(pi, 4, 'Z') @ TXT_FRONT); add('in', 'hazard_k', b)
    col('col_chain_belt', p0.x, p1.x, p0.y - .05, p0.y + .05, z - sag - .05, z + .05)
chain((BELT_X - .45, RN), (BELT_X + .45, RN), 1.0)
railing((-15.88, RS), (RE, RS), name='rail_s')
railing((RE, RS), (RE, CH1.y), gap=(1.75, 4.15), name='rail_e')
sign('in', (-12.61, RN + .045, .78), pi, .62, .44, 'danger', ('DANGER', 'FALLING GOODS'))
sign('in', (-12.61, RS - .045, .78), 0, .62, .44, 'keepout', ('RESTRICTED', 'KEEP OUT'))
sign('in', (RE + .045, RS + 1.0, .78), pi / 2, .7, .4, 'yellow', ('LOADING BAY',))
_dn = (CH1 - CH0).normalized(); _nn = Vector((-_dn.y, _dn.x)) if -_dn.y > 0 else Vector((_dn.y, -_dn.x)); _cm = (CH0 + CH1) / 2 + _nn * .045
sign('in', (_cm.x, _cm.y, .78), math.atan2(_nn.x, -_nn.y), .62, .44, 'danger', ('DANGER', 'KEEP OUT'))
# Schacht-Deckenkasten: Flansch-Unterkante 7,06 m (dort endet p_chute, 3,1 × 1,8 m, um 90° gedreht), Kanal durchs Dach
CH_Z = 7.06
add('roof', 'frame_dark', bx(PC.x - 1.05, PC.x + 1.05, PC.y - 1.72, PC.y + 1.72, CH_Z, CH_Z + .08), (.012, 1))
add('roof', 'hazard_y', bx(PC.x - .97, PC.x + .97, PC.y - 1.64, PC.y + 1.64, CH_Z + .08, CH_Z + .26), (.01, 1))
hb = bx(PC.x - .95, PC.x + .95, PC.y - 1.62, PC.y + 1.62, CH_Z + .26, CH_Z + .8)
recess(hb, (1, 0, 0), .1, .02); recess(hb, (-1, 0, 0), .1, .02); add('roof', 'frame_dark', hb, (.015, 1))
for k in range(9):
    y0 = PC.y - 1.6 + k * .4
    if k % 2 == 0: add('roof', 'hazard_k', bx(PC.x - .975, PC.x + .975, y0, min(y0 + .2, PC.y + 1.6), CH_Z + .1, CH_Z + .24))
add('roof', 'steel_grey', bx(PC.x - .6, PC.x + .6, PC.y - .9, PC.y + .9, CH_Z + .8, zr(PC.y - .9) + .2), (.012, 1))
for sx in (-1, 1):
    for sy in (-1, 1):
        px, py = PC.x + sx * .85, PC.y + sy * 1.5
        add('roof', 'frame_dark', tube((px, py, CH_Z + .8), (px, py, zr(py) + .16), .014, 6, caps=False))
col('col_chute_box', PC.x - 1.05, PC.x + 1.05, PC.y - 1.72, PC.y + 1.72, CH_Z, CH_Z + .8)
add('roof', 'hall_frame', bx(PC.x - 1.0, PC.x + 1.0, PC.y - 1.0, PC.y + 1.0, zr(PC.y - 1) + .2, zr(PC.y - 1) + 1.1), (.03, 2))
# Flutlicht über der Abladefläche (Westwand)
add('in', 'hall_frame', bx(-15.94, -15.6, PC.y - .05, PC.y + .05, 6.1, 6.2))
add('in', 'hall_frame', beam((-15.55, PC.y, 6.1), (-15.25, PC.y, 5.85), .42, .2, up=(.6, 0, .8)), (.01, 1))
add('in', 'light_warm', beam((-15.5, PC.y, 6.0), (-15.24, PC.y, 5.78), .36, .01, up=(.6, 0, .8)))

# ---------------------------------------------------------------- Büro (Südwest): Glaswand, Teppich, Einbauten
def partition(axis, fixed, u0, u1, gaps=(), name='part'):
    def lb(a, b, th, z0, z1, m, bev=None):
        add('in', m, bx(a, b, fixed - th / 2, fixed + th / 2, z0, z1) if axis == 'x' else bx(fixed - th / 2, fixed + th / 2, a, b, z0, z1), bev)
    for a, b in segs(u0, u1, gaps):
        lb(a, b, .06, 0, .98, 'hall_panel', (.006, 1))
        lb(a, b, .07, 0, .07, 'hall_alu')
        lb(a, b, .012, 1.04, 2.45, 'glass')
        lb(a, b, .08, .98, 1.04, 'hall_alu', (.005, 1))
        n = max(1, math.ceil((b - a) / 1.35))
        for i in range(n + 1):
            u = a + (b - a) * i / n; lb(u - .035, u + .035, .085, 0, 2.55, 'hall_alu', (.006, 1))
        if axis == 'x': col(f'col_{name}_{int(a * 10)}', a, b, fixed - .05, fixed + .05, 0, 2.55)
        else: col(f'col_{name}_{int(a * 10)}', fixed - .05, fixed + .05, a, b, 0, 2.55)
    lb(u0, u1, .1, 2.45, 2.57, 'hall_alu', (.008, 1))
OFFX, OFFY = -10.6, -4.6
partition('x', OFFY, -15.94, OFFX, [(-12.3, -11.1)], 'office_n')
partition('y', OFFX, -10.94, OFFY + .04, (), 'office_e')
for x in (-12.3, -11.1): add('in', 'hall_alu', bx(x - .05, x + .05, OFFY - .06, OFFY + .06, 0, 2.5), (.006, 1))
sign('in', (-11.7, OFFY - .07, 2.3), pi, .7, .16, 'white', ('OFFICE',))
add('in', 'hall_carpet_b', bx(-15.65, -11.35, -9.45, -5.35, 0, .01), (.004, 1))
add('in', 'hall_carpet', bx(-15.5, -11.5, -9.3, -5.5, .01, .014))
# Aktenschrank, Pinnwand, Uhr
fc = bx(-11.65, -11.15, -10.92, -10.32, 0, 1.32); add('in', 'hall_cab', fc, (.01, 1))
for i in range(4):
    z = .08 + i * .31
    add('in', 'hall_frame', bx(-11.6, -11.2, -10.335, -10.315, z + .02, z + .29), (.004, 1))
    add('in', 'hall_alu', bx(-11.47, -11.33, -10.32, -10.29, z + .2, z + .23))
col('col_filing', -11.65, -11.15, -10.92, -10.32, 0, 1.32)
w = 'S'
wadd('in', 'hall_frame', w, bx(-.75 + 13.6, .75 + 13.6, -.1, -.06, 1.05, 2.05), (.008, 1))
wadd('in', 'hall_cork', w, bx(-.7 + 13.6, .7 + 13.6, -.11, -.1, 1.1, 2.0))
rr = random.Random(3)
for i in range(7):
    s = 13.6 + rr.uniform(-.55, .55); z = rr.uniform(1.25, 1.85)
    wadd('in', rr.choice(('paper', 'paper', 'sign_y', 'hall_panel')), w, bx(s - .1, s + .1, -.115, -.11, z - .14, z + .14))
w = 'W'
P = WP('W', -5.2, 2.05, -.06)
add('in', 'paint_w', tube((P.x, P.y, P.z), (P.x + .04, P.y, P.z), .17, 16))
add('in', 'frame_dark', tube((P.x + .02, P.y, P.z), (P.x + .055, P.y, P.z), .19, 16, caps=False))
add('in', 'hazard_k', beam((P.x + .045, P.y, P.z), (P.x + .045, P.y - .1, P.z + .03), .012, .012))
add('in', 'hazard_k', beam((P.x + .045, P.y, P.z), (P.x + .045, P.y + .02, P.z + .14), .01, .01))
# Bürolampe (Pendel)
add('roof', 'frame_dark', tube((-13.6, -7.6, 2.95), (-13.6, -7.6, zr(-7.6) + .16), .006, 4, caps=False))
add('in', 'hall_drum_g', cyl(.3, .2, at=(-13.6, -7.6, 2.75), seg=14, r2=.08))
add('in', 'light_warm', cyl(.26, .01, at=(-13.6, -7.6, 2.745), seg=14))

# Schauraum: Gummimatte (oben), Mülltonne
for (x, y) in ((-10.15, -10.5),):
    add('in', 'steel_grey', cyl(.3, .85, at=(x, y, 0), seg=14, r2=.32), (.01, 1))
    add('in', 'frame_dark', cyl(.33, .05, at=(x, y, .85), seg=14), (.008, 1))
    add('in', 'hall_frame', cyl(.31, .05, at=(x, y, .1), seg=14))
    col('col_bin_in', x - .33, x + .33, y - .33, y + .33, 0, .9)

# ---------------------------------------------------------------- Schießstand-Bucht (Nordost)
RX0, RX1, RY0 = 3.5, 13.6, 7.6
RANGE_X = 9.6      # p_range 1,72 × 7,72 m: Kabine bei x ≈ 5,7, vor ihr 2,2 m Zugang von der Lücke
def panel_wall(axis, fixed, u0, u1, name):
    n = max(1, math.ceil((u1 - u0) / 1.7))
    for i in range(n):
        a, b = u0 + (u1 - u0) * i / n, u0 + (u1 - u0) * (i + 1) / n
        if axis == 'x':
            p = bx(a + .05, b - .05, fixed - .04, fixed + .04, .08, 2.3); recess(p, (0, -1, 0), .1, -.015); recess(p, (0, 1, 0), .1, -.015)
        else:
            p = bx(fixed - .04, fixed + .04, a + .05, b - .05, .08, 2.3); recess(p, (-1, 0, 0), .1, -.015); recess(p, (1, 0, 0), .1, -.015)
        add('in', 'hall_acoustic', p, (.01, 1))
    for i in range(n + 1):
        u = u0 + (u1 - u0) * i / n
        add('in', 'steel_grey', bx(u - .05, u + .05, fixed - .05, fixed + .05, 0, 2.42) if axis == 'x' else bx(fixed - .05, fixed + .05, u - .05, u + .05, 0, 2.42), (.008, 1))
    add('in', 'hall_frame', bx(u0, u1, fixed - .06, fixed + .06, 2.3, 2.42) if axis == 'x' else bx(fixed - .06, fixed + .06, u0, u1, 2.3, 2.42), (.01, 1))
    add('in', 'hazard_k', bx(u0, u1, fixed - .045, fixed + .045, 0, .08) if axis == 'x' else bx(fixed - .045, fixed + .045, u0, u1, 0, .08))
    if axis == 'x': col(f'col_{name}', u0, u1, fixed - .06, fixed + .06, 0, 2.45)
    else: col(f'col_{name}', fixed - .06, fixed + .06, u0, u1, 0, 2.45)
panel_wall('y', RX0, RY0, 10.92, 'range_w')
panel_wall('x', RY0, 5.7, RX1, 'range_s')
panel_wall('y', RX1, RY0, 10.92, 'range_e')
sign('in', (4.6, RY0 - .1, 2.72), 0, 1.2, .34, 'red', ('LIVE FIRE',))
add('in', 'hall_frame', bx(4.0, 4.06, RY0 - .1, RY0 - .07, 2.42, 2.9)); add('in', 'hall_frame', bx(5.14, 5.2, RY0 - .1, RY0 - .07, 2.42, 2.9))
add('in', 'hall_frame', bx(5.62, 5.78, RY0 - .08, RY0 + .08, 2.42, 2.5))
add('in', 'hall_red_lamp', dome(.08, at=(5.7, RY0, 2.5), seg=10, rings=3, h=.1))
sign('in', (10.0, RY0 - .07, 1.6), 0, .62, .44, 'danger', ('WARNING', 'EAR PROTECTION'))

# ---------------------------------------------------------------- Wand-Einbauten: Kabelpritsche, Rohre, Schaltschrank, Brandschutz
for w in 'NSW':
    L = HALF[w] - .1
    holes = [(ANX_Y0 - .1, L + .2)] if w == 'W' else []
    for a, b in segs(-L, L, holes):
        wadd('in', 'steel_grey', w, bx(a, b, -.44, -.14, 3.2, 3.215))
        for dd in (-.44, -.15): wadd('in', 'steel_grey', w, bx(a, b, dd, dd + .012, 3.2, 3.3))
        for i, dz in enumerate((.035, .06, .035)):
            wadd('in', 'rubber', w, tube((a, -.36 + i * .07, 3.215 + dz), (b, -.36 + i * .07, 3.215 + dz), dz if i != 1 else .028, 6, caps=False))
        s = a + .3
        while s < b:
            wadd('in', 'frame_dark', w, bx(s - .02, s + .02, -.46, -.06, 3.16, 3.2)); s += 2.0
    for a, b in segs(-(HALF[w] - .2), HALF[w] - .2, []):
        wadd('roof', 'steel_grey', w, tube((a, -.32, 5.9), (b, -.32, 5.9), .075, 10, caps=False))
        wadd('roof', 'sign_red', w, tube((a, -.26, 6.17), (b, -.26, 6.17), .05, 8, caps=False))
        s = a + .5
        while s < b:
            wadd('roof', 'frame_dark', w, bx(s - .03, s + .03, -.42, -.06, 5.8, 5.84))
            wadd('roof', 'frame_dark', w, bx(s - .03, s + .03, -.34, -.06, 6.1, 6.13))
            s += 2.67
# Schaltschrank Nordwand (zwischen Personaltür und Leiter; die Westwand bekommt den Durchbruch)
w = 'N'; cs = -11.72
cab = bx(cs - .6, cs + .6, -.46, -.06, 0, 2.0); add_cab = cab
wadd('in', 'hall_cab', w, cab, (.012, 2))
for sg in (-1, 1):
    d = bx(cs + sg * .3 - .27, cs + sg * .3 + .27, -.475, -.46, .08, 1.92); wadd('in', 'hall_cab', w, d, (.004, 1))
    wadd('in', 'frame_dark', w, bx(cs + sg * .05 - .015, cs + sg * .05 + .015, -.5, -.47, .9, 1.1))
wadd('in', 'frame_dark', w, bx(cs - .62, cs + .62, -.48, -.04, 0, .08))
wadd('in', 'sign_y', w, move(prism([(-.13, 1.53), (.13, 1.53), (0, 1.77)], .008, y=-.49), (cs + .3, 0, 0)))
plate_text('in', w, '!', .14, cs + .3, 1.61, -.495, 'hazard_k')
plate_text('in', w, 'HIGH VOLTAGE', .09, cs - .3, 1.65, -.49, 'hazard_k', .45)
for i, so in enumerate((-.4, -.25, -.1)):
    wadd('in', 'steel_grey', w, tube((cs + so, -.2, 2.0), (cs + so, -.2, 3.2), .03, 8))
colw('col_cabinet', w, cs - .62, cs + .62, -.5, -.04, 0, 2.0)
# Feuerwehr-Schlauchkasten (Nordwand zwischen Regalen und Schießstand)
w = 'N'; hs = 2.5
hb = bx(hs - .38, hs + .38, -.3, -.06, .95, 1.85); recess(hb, (0, -1, 0), .06, .015)
wadd('in', 'sign_red', w, hb, (.012, 1))
wadd('in', 'glass', w, bx(hs - .25, hs + .25, -.29, -.285, 1.08, 1.5))
plate_text('in', w, 'FIRE HOSE', .13, hs, 1.69, -.305, 'paint_w', .6)
colw('col_hosebox', w, hs - .38, hs + .38, -.3, -.06, .95, 1.85)
def extinguisher(w, s):
    P0 = WP(w, s, 0, -.17)
    wadd('in', 'frame_dark', w, bx(s - .06, s + .06, -.1, -.05, .55, 1.05))
    add('in', 'sign_red', cyl(.085, .5, at=(P0.x, P0.y, .5), seg=12), (.01, 1))
    add('in', 'sign_red', dome(.085, at=(P0.x, P0.y, 1.0), seg=12, rings=3, h=.06))
    add('in', 'frame_dark', cyl(.025, .1, at=(P0.x, P0.y, 1.05), seg=8))
    hp = WP(w, s + .05, 1.12, -.17); add('in', 'rubber', tube(hp, WP(w, s + .14, .7, -.2), .014, 6))
    add('in', 'frame_dark', beam(WP(w, s - .02, 1.13, -.17), WP(w, s - .14, 1.12, -.17), .03, .015))
    wadd('in', 'sign_red', w, bx(s - .14, s + .14, -.075, -.065, 1.35, 1.63), (.003, 1))
    plate_text('in', w, 'FIRE', .1, s, 1.49, -.077, 'paint_w')
extinguisher('N', -14.3); extinguisher('W', -3.15); extinguisher('S', -11.6); extinguisher('E', -3.0 + .35)
w = 'W'
wadd('in', 'paint_w', w, bx(-2.3, -1.7, -.075, -.065, 1.6, 2.1), (.003, 1))
plate_text('in', w, 'NO', .13, -2.0, 1.98, -.077, 'sign_red'); plate_text('in', w, 'SMOKING', .1, -2.0, 1.72, -.077, 'sign_red', .5)
wadd('in', 'sign_red', w, bx(-2.25, -1.75, -.08, -.077, 1.84, 1.87))
# Leiter an der Nordwand, Fässer, Paletten, Kabeltrommel
def ladder(x, y0, y1, ztop):
    for sx in (-.22, .22):
        add('in', 'hall_alu', beam((x + sx, y0, 0), (x + sx, y1, ztop), .05, .025, up=(0, -1, 0)), (.006, 1))
        add('in', 'rubber', bx(x + sx - .035, x + sx + .035, y0 - .04, y0 + .04, 0, .04))
    n = int(ztop / .3)
    for i in range(1, n):
        t = i / n; y = y0 + (y1 - y0) * t; z = ztop * t
        add('in', 'hall_alu', tube((x - .22, y, z), (x + .22, y, z), .016, 6))
    col('col_ladder', x - .26, x + .26, min(y0, y1) - .05, max(y0, y1), 0, ztop)
ladder(-10.0, 10.25, 10.86, 3.1)

def drum(x, y, m, grp='in', tilt=0):
    add(grp, m, cyl(.29, .88, at=(x, y, 0), seg=14), (.012, 1))
    for z in (.29, .59):
        add(grp, m, cyl(.3, .025, at=(x, y, z), seg=14))
    add(grp, 'steel_grey', cyl(.035, .015, at=(x + .14, y + .05, .88), seg=8))
    add(grp, 'steel_grey', cyl(.025, .015, at=(x - .15, y - .04, .88), seg=8))
    col(f'col_drum_{int(x * 10)}_{int(y * 10)}', x - .3, x + .3, y - .3, y + .3, 0, .9)
drum(1.25, -10.55, 'hall_drum_b'); drum(1.22, -9.93, 'sign_red')          # (früher Nordwest, dort ist jetzt der Durchbruch)
drum(13.95, 10.45, 'hall_drum_g'); drum(13.95, 9.8, 'hall_drum_b')

def pallet(grp, x, y, z, rz=0.0, m='wood', tilt=None):
    parts = []
    for i in range(5):
        yy = -.4 + .05 + i * .175
        parts.append((bx(-.6, .6, yy - .05, yy + .05, .122, .144), (.004, 1)))
    for i in range(3):
        xx = (-.55, 0, .55)[i]
        parts.append((bx(xx - .05, xx + .05, -.4, .4, .1, .122), None))
        for j in range(3):
            yy = (-.34, 0, .34)[j]
            parts.append((bx(xx - .05, xx + .05, yy - .06, yy + .06, .022, .1), None))
        parts.append((bx(xx - .05, xx + .05, -.4, .4, 0, .022), None))
    for b, bev in parts:
        if tilt: b.transform(tilt)
        add(grp, m if bev or random.random() < .7 else 'wood_d', xf(b, rz, (x, y, z)), bev)
def pallet_stack(grp, x, y, n, rz=0.0, name='pal'):
    for i in range(n): pallet(grp, x + random.uniform(-.03, .03), y + random.uniform(-.03, .03), i * .144, rz + random.uniform(-.03, .03))
    colr(f'col_{name}', x, y, 1.24, .84, 0, n * .144, rz)
random.seed(11)
pallet_stack('in', 14.9, 10.2, 6, 0, 'pal_ne')
pallet_stack('in', 15.1, -10.35, 5, 0, 'pal_se')
# Kabeltrommel (Holz) an der Südwand
cx, cy = .5, -10.35
for sx in (-.27, .22):
    add('in', 'wood', cyl(.5, .05, at=(cx + sx, cy, .5), seg=16, axis='X'), (.008, 1))
add('in', 'wood_d', cyl(.2, .44, at=(cx - .22, cy, .5), seg=12, axis='X'))
add('in', 'sign_y', cyl(.36, .42, at=(cx - .21, cy, .5), seg=16, axis='X'))
add('in', 'steel_grey', cyl(.06, .6, at=(cx - .3, cy, .5), seg=8, axis='X'))
col('col_cabledrum', cx - .3, cx + .3, cy - .5, cy + .5, 0, 1.0)

# ---------------------------------------------------------------- Durchbruch zu Halle 2 (Westwand): Rahmen, Rollladenkasten, Sperrfläche
log('Durchbruch, Pausenecke')
AX = -15.94                                       # Innenfläche Westwand
ANX_C = (ANX_Y0 + ANX_Y1) / 2
for yj, sg in ((ANX_Y0, -1), (ANX_Y1, 1)):
    add('shell', 'hall_frame', bx(-16.42, -15.88, yj, yj + sg * .14, 0, ANX_H + .14), (.015, 2))
    for k in range(7):                            # gelb-schwarze Manschette an der Laibung (innen)
        add('shell', 'hazard_y' if k % 2 == 0 else 'hazard_k', bx(-15.9, -15.86, yj - sg * .01, yj + sg * .16, k * .2, k * .2 + .2))
    add('shell', 'steel_grey', recess(bx(-16.07, -15.95, yj - sg * .07, yj, 0, ANX_H), (0, -sg, 0), .02, .04), (.006, 1))   # Führungsschiene
    # Rammschutz-Eckwinkel vor der Laibung
    for z0, z1, m in ((0, .3, 'hazard_y'), (.3, .5, 'hazard_k'), (.5, .8, 'hazard_y'), (.8, 1.0, 'hazard_k'), (1.0, 1.2, 'hazard_y')):
        add('in', m, bx(-15.86, -15.74, yj + sg * .02, yj + sg * .17, z0, z1), (.01, 1))
    for z in (.15, .95): add('in', 'steel_grey', cyl(.012, .03, at=(-15.73, yj + sg * .095, z), seg=6, axis='X'))
add('shell', 'hall_frame', bx(-16.42, -15.88, ANX_Y0 - .14, ANX_Y1 + .14, ANX_H, ANX_H + .14), (.015, 2))
# Rollladenkasten innen über der Öffnung, Motor, Taster
hb = bx(-15.94, -15.58, ANX_Y0 - .04, ANX_Y1 + .2, ANX_H + .02, ANX_H + .3)
recess(hb, (1, 0, 0), .05, .015); add('in', 'steel_grey', hb, (.015, 2))
for yy in (ANX_Y0 - .04, ANX_Y1 + .2): add('in', 'hall_frame', bx(-15.96, -15.56, yy - .02, yy + .02, ANX_H + .01, ANX_H + .31), (.006, 1))
add('in', 'hall_drum_b', tube((-15.74, ANX_Y0 - .06, ANX_H + .16), (-15.74, ANX_Y0 - .38, ANX_H + .16), .11, 12), (.008, 1))
add('in', 'hall_frame', tube((-15.74, ANX_Y0 - .38, ANX_H + .16), (-15.74, ANX_Y0 - .44, ANX_H + .16), .075, 10))
add('in', 'frame_dark', tube((-15.66, ANX_Y1 + .1, ANX_H + .02), (-15.66, ANX_Y1 + .1, 1.45), .01, 6))
add('in', 'hazard_y', bx(-15.72, -15.6, ANX_Y1 + .04, ANX_Y1 + .16, 1.05, 1.45), (.01, 1))
for z, m in ((1.36, 'hall_exit'), (1.22, 'sign_red'), (1.1, 'hazard_k')): add('in', m, cyl(.022, .02, at=(-15.73, ANX_Y1 + .1, z), seg=8, axis='X'))
plate_text('in', 'W', 'HALL 2', .16, ANX_C, ANX_H + .16, -.445, 'paint_w')
# Sperrfläche vor dem Durchbruch (wie vor den Ladetoren)
rect_lines(-15.88, -14.75, ANX_Y0 + .05, ANX_Y1 - .05, .08, 'nse')
for k in range(9):
    y0 = ANX_Y0 + .05 + k * .55
    pq = [(-14.75, y0), (-14.75, y0 + .2), (-15.88, y0 + .2 + 1.13), (-15.88, y0 + 1.13)]
    pq = [(x, max(ANX_Y0 + .05, min(ANX_Y1 - .05, yy))) for x, yy in pq]
    if abs(pq[1][1] - pq[0][1]) + abs(pq[2][1] - pq[3][1]) > .02: add('in', 'hazard_y', fpoly(pq, Z_LINE))

# ---------------------------------------------------------------- Rolltor-Teil annex_wall (Gruppe 'annex' → eigenes Objekt, Ursprung oben Mitte)
AW0, AW1 = ANX_Y0 + .06, ANX_Y1 - .06
for i in range(32):
    z = i * .1
    add('annex', 'steel_grey', bx(-16.02, -15.98, AW0, AW1, z + .002, z + .098), (.008, 1))
    if i not in (0, 1):
        for xs in (-1, 1): add('annex', 'steel_grey', bx(-16.0 + xs * .02, -16.0 + xs * .025, AW0 + .02, AW1 - .02, z + .035, z + .065))
    for yy in (AW0, AW1 - .03): add('annex', 'frame_dark', bx(-16.03, -15.97, yy, yy + .03, z + .01, z + .09))
add('annex', 'steel_grey', bx(-16.04, -15.96, AW0, AW1, .02, .1), (.01, 1))
add('annex', 'rubber', bx(-16.03, -15.97, AW0, AW1, 0, .02))
for xs in (-1, 1):
    x0 = -16.0 + xs * .04
    k = 0; yy = AW0
    while yy < AW1 - 1e-6:
        e = min(yy + .3, AW1); add('annex', 'hazard_y' if k % 2 == 0 else 'hazard_k', bx(min(x0, x0 + xs * .004), max(x0, x0 + xs * .004), yy, e, .025, .095)); yy = e; k += 1
    for yh in (ANX_C - 1.2, ANX_C + 1.2):
        add('annex', 'chrome', tube((x0, yh - .1, .06), (x0 + xs * .05, yh - .1, .06), .01, 6)); add('annex', 'chrome', tube((x0, yh + .1, .06), (x0 + xs * .05, yh + .1, .06), .01, 6))
        add('annex', 'chrome', tube((x0 + xs * .05, yh - .1, .06), (x0 + xs * .05, yh + .1, .06), .012, 8))
for xs, rot in ((-1, -pi / 2), (1, pi / 2)):    # Schablonenschrift beidseitig (innen +x, Halle-2-Seite −x)
    for body, size, z, mw in (('HALL 2', .62, 1.95, 3.0), ('EXPANSION AREA', .2, 1.32, 2.4)):
        b = text_bm(body, size, mw); b.transform(Matrix.Translation((-16.0 + xs * .0255, ANX_C, z)) @ Matrix.Rotation(rot, 4, 'Z') @ TXT_FRONT)
        add('annex', 'hazard_y' if size > .5 else 'paint_w', b)
    for yy in (ANX_C - 1.9, ANX_C + 1.9):
        add('annex', 'sign_red', bx(-16.0 + xs * .025, -16.0 + xs * .027, yy - .18, yy + .18, 1.6, 1.96))

# ---------------------------------------------------------------- Pausenecke (Nische zwischen Abladefläche und Büro, an der Westwand)
TB = Vector((-13.9, -2.4))                        # Tischmitte (lang in y)
add('in', 'hall_carpet_b', bx(-15.2, -12.65, -3.35, -1.45, 0, .008), (.003, 1))
add('in', 'wood', bx(TB.x - .4, TB.x + .4, TB.y - .6, TB.y + .6, .72, .76), (.012, 2))
add('in', 'frame_dark', bx(TB.x - .36, TB.x + .36, TB.y - .56, TB.y + .56, .68, .72))
for sx in (-1, 1):
    for sy in (-1, 1):
        add('in', 'steel_grey', tube((TB.x + sx * .33, TB.y + sy * .52, 0), (TB.x + sx * .33, TB.y + sy * .52, .7), .022, 8))
        add('in', 'rubber', cyl(.026, .015, at=(TB.x + sx * .33, TB.y + sy * .52, 0), seg=8))
col('col_break_table', TB.x - .4, TB.x + .4, TB.y - .6, TB.y + .6, 0, .76)
# Tassen, Pizzakarton, Zeitung
for (dx, dy, m) in ((-.2, -.35, 'paint_w'), (.18, .3, 'sign_red'), (.22, -.1, 'hall_drum_b')):
    add('in', m, cyl(.04, .09, at=(TB.x + dx, TB.y + dy, .76), seg=10), (.006, 1))
    add('in', m, torus(.026, .008, at=(TB.x + dx + .045, TB.y + dy, .805), seg=8, seg2=4, axis='Y'))
    add('in', 'hall_drum_g' if m == 'paint_w' else 'hall_carpet_b', cyl(.034, .002, at=(TB.x + dx, TB.y + dy, .84), seg=10))
pz = bx(TB.x - .2, TB.x + .2, TB.y - .05, TB.y + .35, .76, .8); add('in', 'cardboard', pz, (.006, 1))
add('in', 'sign_red', bx(TB.x - .12, TB.x + .12, TB.y + .05, TB.y + .25, .8, .802))
add('in', 'paper', xf(bx(-.14, .14, -.2, .2, .76, .768), .25, (TB.x - .1, TB.y - .1, 0)), (.002, 1))
def chair(x, y, rz, m):
    bms = []
    bms.append(('steel_grey', bx(-.2, .2, -.19, .19, .43, .45)))
    bms.append((m, bx(-.22, .22, -.21, .21, .45, .49)))
    for sx in (-1, 1):
        for sy in (-1, 1): bms.append(('steel_grey', tube((sx * .18, sy * .17, 0), (sx * .19, sy * .18, .44), .013, 6)))
        bms.append(('steel_grey', tube((sx * .19, .18, .45), (sx * .19, .21, .86), .013, 6)))
    bms.append((m, bx(-.21, .21, .19, .23, .6, .86)))
    for mm, b in bms:
        bev = (.01, 1) if mm == m else None
        add('in', mm, xf(b, rz, (x, y, 0)), bev)
    colr(f'col_chair_{int(-x * 10)}_{int(-y * 10)}', x, y, .46, .46, 0, .88, rz)
STAFF = [(-14.72, -2.05, pi / 2), (-14.72, -2.75, pi / 2), (-13.08, -2.05, -pi / 2), (-13.08, -2.75, -pi / 2)]
for (x, y, rz), m in zip(STAFF, ('hall_drum_b', 'sign_red', 'hall_drum_b', 'hall_drum_g')):
    chair(x, y, rz, m)                    # Sitzrichtung = lokale −y (zum Tisch), Lehne hinten
# Spind (Westwand)
LK0, LK1 = -4.45, -3.55
add('in', 'hall_cab', bx(-15.94, -15.44, LK0, LK1, .08, 1.88), (.012, 2))
add('in', 'frame_dark', bx(-15.92, -15.46, LK0 + .02, LK1 - .02, 0, .08))
for i in range(2):
    y0 = LK0 + .03 + i * .435
    d = bx(-15.445, -15.43, y0, y0 + .41, .12, 1.84); add('in', 'hall_drum_g', d, (.004, 1))
    for k in range(4): add('in', 'frame_dark', bx(-15.432, -15.426, y0 + .1, y0 + .31, 1.62 + k * .04, 1.64 + k * .04))
    for k in range(3): add('in', 'frame_dark', bx(-15.432, -15.426, y0 + .1, y0 + .31, .22 + k * .04, .24 + k * .04))
    add('in', 'chrome', bx(-15.43, -15.4, y0 + .33, y0 + .36, .95, 1.15), (.004, 1))
    add('in', 'paint_w', bx(-15.43, -15.427, y0 + .12, y0 + .29, 1.45, 1.52))
add('in', 'sign_y', dome(.15, at=(-15.7, -3.8, 1.88), seg=12, rings=4, h=.13), (.004, 1))
add('in', 'sign_y', cyl(.18, .015, at=(-15.7, -3.8, 1.88), seg=12))
col('col_locker', -15.94, -15.42, LK0, LK1, 0, 1.88)
# Küchenzeile: Unterschrank mit Kühlschrank, Arbeitsplatte, Kaffeemaschine, Mikrowelle, Tassen
KC0, KC1 = -1.55, -.55
add('in', 'hall_panel', bx(-15.94, -15.42, KC0, KC1, .08, .88), (.01, 2))
add('in', 'frame_dark', bx(-15.92, -15.44, KC0 + .02, KC1 - .02, 0, .08))
add('in', 'paint_w', bx(-15.425, -15.41, KC0 + .03, KC0 + .5, .1, .86), (.004, 1))
add('in', 'hall_panel', bx(-15.425, -15.41, KC0 + .52, KC1 - .03, .1, .86), (.004, 1))
add('in', 'chrome', bx(-15.41, -15.39, KC0 + .42, KC0 + .45, .45, .75)); add('in', 'chrome', bx(-15.41, -15.39, KC0 + .56, KC0 + .59, .7, .8))
add('in', 'wood_d', bx(-15.94, -15.38, KC0 - .02, KC1 + .02, .88, .92), (.008, 1))
cm = Vector((-15.72, KC1 - .25))                  # Kaffeemaschine
add('in', 'frame_dark', bx(cm.x - .14, cm.x + .14, cm.y - .13, cm.y + .13, .92, 1.0), (.01, 1))
add('in', 'frame_dark', bx(cm.x - .16, cm.x - .04, cm.y - .13, cm.y + .13, 1.0, 1.34), (.01, 1))
add('in', 'frame_dark', bx(cm.x - .16, cm.x + .14, cm.y - .13, cm.y + .13, 1.3, 1.38), (.012, 1))
add('in', 'glass', cyl(.075, .16, at=(cm.x + .05, cm.y, 1.0), seg=12, r2=.06))
add('in', 'wood_d', cyl(.06, .05, at=(cm.x + .05, cm.y, 1.01), seg=12))
add('in', 'hall_red_lamp', cyl(.012, .01, at=(cm.x + .1, cm.y - .12, .95), seg=6, axis='Y'))
mw = Vector((-15.7, KC0 + .3))                    # Mikrowelle
add('in', 'paint_w', bx(mw.x - .19, mw.x + .17, mw.y - .25, mw.y + .23, .92, 1.2), (.012, 1))
add('in', 'hall_window_d', bx(mw.x + .17, mw.x + .175, mw.y - .2, mw.y + .1, .96, 1.16))
add('in', 'frame_dark', bx(mw.x + .17, mw.x + .175, mw.y + .13, mw.y + .2, .96, 1.16))
for i, (dy, m) in enumerate(((-.38, 'paint_w'), (-.3, 'sign_y'), (-.22, 'hall_drum_b'))):
    add('in', m, cyl(.04, .09, at=(-15.55, KC1 + dy, .92), seg=10), (.006, 1))
add('in', 'paint_w', cyl(.06, .26, at=(-15.86, KC1 - .08, .92), seg=12))
col('col_kitchen', -15.94, -15.38, KC0 - .02, KC1 + .02, 0, 1.38)
sign('in', (-15.92, (KC0 + KC1) / 2, 1.82), pi / 2, .9, .2, 'white', ('BREAK AREA',))
# Mülleimer
add('in', 'steel_grey', cyl(.19, .62, at=(-15.62, -2.2, 0), seg=14, r2=.21), (.01, 1))
add('in', 'frame_dark', cyl(.22, .04, at=(-15.62, -2.2, .62), seg=14), (.006, 1))
col('col_bin_break', -15.84, -15.4, -2.42, -1.98, 0, .66)

# ---------------------------------------------------------------- Dach: Binder, Pfetten, Haut, Oberlichter, Leuchten
log('Dach')
G = 'roof'
def ibeam(p0, p1, h, wd, up, mat='steel_blue', tf=.022, tw=.014):
    up = Vector(up).normalized(); p0, p1 = Vector(p0), Vector(p1)
    for off, ww, hh, bev in ((-tf / 2, wd, tf, (.004, 1)), (-(h - tf / 2), wd, tf, (.004, 1)), (-h / 2, tw, h - 2 * tf, None)):
        add(G, mat, beam(p0 + up * off, p1 + up * off, ww, hh, up), bev)
for x in TRX + [-15.84, 15.84]:
    for side in (-1, 1):
        ibeam((x, 0, zr(0)), (x, side * 10.96, zr(10.96)), .45, .2, rn(side))
        if x in TRX:
            yb = side * 9.3; zb = zr(9.3) - .45 / math.cos(ALPHA)
            add(G, 'steel_blue', beam((x, side * 10.88, 5.75), (x, yb, zb), .1, .1, up=(1, 0, 0)), (.005, 1))
            add(G, 'steel_blue', beam((x, side * 10.9, zr(10.9) - .5), (x, side * 10.2, zr(10.2) - .46), .015, .45, up=rn(side)))
    add(G, 'steel_blue', bx(x - .11, x + .11, -.35, .35, zr(0) - .5, zr(0) - .02), (.005, 1))
PT = [.3, 2.35, 4.4, 6.45, 8.5, 10.55]
for side in (-1, 1):
    for t in PT:
        p0, p1 = RP(-16.0, side, t), RP(16.0, side, t)
        ibeam(p0, p1, .16, .065, rn(side), 'steel_grey', .006, .006)
    # Windverband in den Endfeldern
    for xa, xb in ((-15.84, -10.67), (10.67, 15.84)):
        for ta, tb in ((PT[1], PT[3]), (PT[3], PT[1]), (PT[3], PT[5]), (PT[5], PT[3])):
            add(G, 'frame_dark', tube(RP(xa, side, ta, -.25), RP(xb, side, tb, -.25), .012, 4, caps=False))
SKY = [(xc - 1.1, xc + 1.1, 5.45, 7.35) for xc in (-13.33, -8.0, -2.67, 2.67, 8.0, 13.33)]
for side in (-1, 1):
    add(G, 'roof', sheet(lambda s, t, n, side=side: RP(s, side, t, n), -16.45, 16.45, 0.0, 11.62, SKY, .3, .04,
                         [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11], D=-rn(side)))
    for (x0, x1, t0, t1) in SKY:
        gb = bmesh.new()
        gb.faces.new([gb.verts.new(RP(x0, side, t0, .14)), gb.verts.new(RP(x1, side, t0, .14)), gb.verts.new(RP(x1, side, t1, .14)), gb.verts.new(RP(x0, side, t1, .14))])
        add(G, 'glass', gb)
        for (pa, pb, wd) in (((x0, t0), (x1, t0), 0), ((x0, t1), (x1, t1), 0), ((x0, t0), (x0, t1), 1), ((x1, t0), (x1, t1), 1)):
            a, b = RP(pa[0], side, pa[1], .02), RP(pb[0], side, pb[1], .02)
            add(G, 'hall_alu', beam(a, b, .08, .32, rn(side)), (.008, 1))
    # Rinne, Ortgang
    zg = zr(11.62) + .16 - .06
    add(G, 'hall_frame', bx(-16.5, 16.5, side * 11.55 - .08, side * 11.55 + .08, zg - .1, zg + .06) if side > 0 else
        bx(-16.5, 16.5, -11.63, -11.47, zg - .1, zg + .06), (.012, 1))
    for xs in (-16.47, 16.47):
        add(G, 'hall_frame', beam(RP(xs, side, 0, 0), RP(xs, side, 11.62, 0), .06, .24, rn(side)), (.008, 1))
    add(G, 'hall_frame', beam(RP(-16.5, side, .2, .06), RP(16.5, side, .2, .06), .42, .025, rn(side)), (.006, 1))
# Fallrohre an den Ecken
for xs in (-16.45, 16.45):
    for ys in (-11.55, 11.55):
        add('yard' if xs > 0 else 'shell', 'hall_frame', tube((xs, ys, .05), (xs, ys, zr(11.62) + .02), .055, 8))
        add('yard' if xs > 0 else 'shell', 'hall_frame', tube((xs, ys, .05), (xs + (.25 if xs > 0 else -.25), ys, 0.02), .055, 8))
# Sprinkler-Hauptleitungen (rot) unter den Pfetten
for side in (-1, 1):
    y = side * 4.4; z = zr(4.4) - .3
    add(G, 'sign_red', tube((-15.9, y, z), (15.9, y, z), .05, 8, caps=False))
    x = -15.0
    while x < 15.5:
        add(G, 'frame_dark', tube((x, y, z + .05), (x, y, zr(4.4) + .0), .008, 4, caps=False))
        add(G, 'sign_red', tube((x + 1.3, y, z - .05), (x + 1.3, y, z - .16), .012, 6))
        add(G, 'brass', cyl(.03, .02, at=(x + 1.3, y, z - .18), seg=6))
        x += 2.67
# Hallenleuchten (Lichtband-Leuchten an Seilen)
LIGHTS = []
def fixture(x, y, z, along='x', ln=1.5):
    hx, hy = (ln / 2, .15) if along == 'x' else (.15, ln / 2)
    add(G, 'hall_frame', bx(x - hx, x + hx, y - hy, y + hy, z, z + .11), (.012, 1))
    add(G, 'light_warm', bx(x - hx + .05, x + hx - .05, y - hy + .04, y + hy - .04, z - .006, z))
    for k in (-1, 1):
        px, py = (x + k * (hx - .15), y) if along == 'x' else (x, y + k * (hy - .15))
        add(G, 'frame_dark', tube((px, py, z + .11), (px, py, zr(py) + .16), .006, 4, caps=False))
for i, (x, y) in enumerate([(-8.0, 3.0), (0.0, 3.0), (8.0, 3.0), (-8.0, -6.5), (0.0, -6.5), (8.0, -6.5)], 1):
    fixture(x, y, 6.0); LIGHTS.append((f'light_hall_{i}', (x, y, 5.9), '#ffe2a8', 1000, 'point', None))
fixture(-3.4, 8.16, 5.6, 'x', 3.0); LIGHTS.append(('light_racks', (-3.4, 8.16, 5.5), '#fff1d6', 600, 'point', None))
fixture(12.4, 0.0, 6.0, 'y'); LIGHTS.append(('light_pack', (12.4, 0.0, 5.9), '#ffe2a8', 800, 'point', None))
fixture(RANGE_X, 9.3, 3.6, 'x', 3.0); LIGHTS.append(('light_range', (RANGE_X, 9.3, 3.5), '#fff6e8', 400, 'point', None))
LIGHTS.append(('light_office', (-13.6, -7.6, 2.6), '#ffd99a', 180, 'point', None))
LIGHTS.append(('light_pad', (-15.3, PC.y, 5.75), '#fff1d6', 1500, 'spot', (PC.x, PC.y, 0)))

# ---------------------------------------------------------------- Hof
log('Hof')
G = 'yard'
add(G, 'concrete_d', grid_bm(16.36, 19.0, -20, 20, 0, 1.0))
add(G, 'asphalt', grid_bm(19.0, 42.0, -20, 20, 0, 1.0))
add(G, 'asphalt', grid_bm(42.0, 44.0, -5, 5, 0, 1.0))
add('far', 'asphalt', grid_bm(44, 52, -90, 90, 0, 4.0))
for x0, x1 in ((42.0, 44.0), (52.0, 54.0)):
    for y0, y1 in (((-90, -5.0), (5.0, 90)) if x0 < 43 else ((-90, 90),)):
        add('far', 'concrete', bx(x0, x1, y0, y1, -.03, .12), (.03, 2))
add('far', 'hall_ground', grid_bm(-120, 140, -100, 100, -.03, 10.0))
# Bodenmarkierung Hof
for y in (-9.0, -3.0, 3.0, 9.0): add(G, 'paint_w', fquad(19.3, 27.5, y - .06, y + .06, .002))
for n, yc in enumerate(DOORS_Y, 1):
    add(G, 'paint_w', xf(text_bm(str(n), 1.3), -pi / 2, (26.4, yc, .003)))
    add(G, 'hazard_y', fquad(19.3, 19.45, yc - 2.4, yc + 2.4, .002))
add(G, 'hazard_y', fquad(18.94, 19.06, -20, 20, .002))
for y in (-2.0, 2.0):
    add(G, 'paint_w', xf(fpoly([(-.6, -.11), (.12, -.11), (.12, -.3), (.6, 0), (.12, .3), (.12, .11), (-.6, .11)], .002), 0, (35.0, y, 0)))
x = 30.0
while x < 41.5: add(G, 'hazard_y', fquad(x, x + 1.2, -.06, .06, .002)); x += 2.4
y = -88.0
while y < 88: add('far', 'paint_w', fquad(47.93, 48.07, y, y + 3, .002)); y += 6
# Palisadenzaun
def pale_bm(): return prism([(-.025, 0), (.025, 0), (.025, 2.05), (0, 2.2), (-.025, 2.05)], .016, y=-.008)
def fence(p0, p1, name):
    p0, p1 = Vector(p0), Vector(p1); L = (p1 - p0).length; d = (p1 - p0) / L; rz = math.atan2(d.y, d.x)
    n = int(L / .2)
    for i in range(n + 1):
        p = p0 + d * (i * L / n); add(G, 'hall_fence', xf(pale_bm(), rz, (p.x, p.y, 0)))
    m = max(1, math.ceil(L / 2.5))
    for i in range(m + 1):
        p = p0 + d * (i * L / m)
        add(G, 'hall_fence', xf(bx(-.045, .045, -.045, .045, 0, 2.3), rz, (p.x, p.y, 0)), (.008, 1))
        add(G, 'concrete_d', xf(bx(-.11, .11, -.11, .11, 0, .06), rz, (p.x, p.y, 0)), (.01, 1))
    for z in (.25, 1.85):
        add(G, 'hall_fence', xf(bx(0, L, .008, .05, z, z + .05), rz, (p0.x, p0.y, 0)))
    c = (p0 + p1) / 2; colr(f'col_fence_{name}', c.x, c.y, L + .1, .14, 0, 2.3, rz)
fence((16.4, 11.4), (16.4, 20.0), 'nw'); fence((16.4, 20.0), (42.0, 20.0), 'n')
fence((42.0, 20.0), (42.0, 5.0), 'ne'); fence((42.0, -5.0), (42.0, -20.0), 'se')
fence((42.0, -20.0), (16.4, -20.0), 's'); fence((16.4, -20.0), (16.4, -11.4), 'sw')
# Schiebetor (offen, hinter dem Zaun geparkt) und Schranke
for i in range(46):
    y = 5.3 + i * .2; add(G, 'hall_fence', xf(pale_bm(), pi / 2, (42.3, y, .08)))
for z in (.3, 1.9): add(G, 'hall_fence', bx(42.26, 42.34, 5.2, 14.4, z, z + .06))
for y in (6.0, 13.6): add(G, 'tire', cyl(.08, .06, at=(42.3, y, .0), seg=10, axis='Y'))
add(G, 'sign_y', bx(42.15, 42.45, -5.55, -5.25, 0, 1.1), (.02, 2))
add(G, 'hall_frame', bx(42.1, 42.5, -5.6, -5.2, 0, .05))
for i in range(10):
    y0 = -5.2 + i * 1.02
    add(G, 'sign_red' if i % 2 == 0 else 'paint_w', bx(42.25, 42.35, y0, y0 + 1.02, .95, 1.05), (.008, 1))
add(G, 'hall_frame', bx(42.22, 42.38, 5.0, 5.15, 0, .95))
colr('col_barrier', 42.3, 0.0, .3, 10.6, 0, 1.15)
# Pförtnerhaus
bxx, byy = 39.7, -8.2
add(G, 'hall_panel', bx(bxx - 1.1, bxx + 1.1, byy - 1.1, byy + 1.1, 0, 1.0), (.02, 2))
add(G, 'glass', bx(bxx - 1.05, bxx + 1.05, byy - 1.05, byy + 1.05, 1.0, 2.3))
for sx in (-1, 1):
    for sy in (-1, 1):
        add(G, 'hall_frame', bx(bxx + sx * 1.1 - .06, bxx + sx * 1.1 + .06, byy + sy * 1.1 - .06, byy + sy * 1.1 + .06, 0, 2.35), (.01, 1))
add(G, 'hall_frame', bx(bxx - 1.35, bxx + 1.35, byy - 1.35, byy + 1.35, 2.3, 2.5), (.03, 2))
add(G, 'hall_frame', bx(bxx - 1.12, bxx + 1.12, byy - 1.12, byy + 1.12, .98, 1.04))
col('col_booth', bxx - 1.12, bxx + 1.12, byy - 1.12, byy + 1.12, 0, 2.5)
# Laternen
def lamp_post(x, y, rz, name):
    add(G, 'hall_frame', cyl(.09, 6.6, at=(x, y, 0), seg=10, r2=.06))
    add(G, 'concrete_d', cyl(.22, .25, at=(x, y, 0), seg=10), (.02, 1))
    a = Vector((math.cos(rz), math.sin(rz), 0))
    add(G, 'hall_frame', beam(Vector((x, y, 6.5)), Vector((x, y, 6.5)) + a * 1.3, .06, .06))
    hp = Vector((x, y, 6.42)) + a * 1.35
    add(G, 'hall_frame', xf(bx(-.35, .35, -.17, .17, 0, .14), rz, hp), (.02, 2))
    add(G, 'light_warm', xf(bx(-.3, .3, -.13, .13, -.005, 0), rz, hp))
    col(f'col_lamp_{name}', x - .12, x + .12, y - .12, y + .12, 0, 6.6)
    LIGHTS.append((f'light_yard_{name}', tuple(hp + Vector((0, 0, -.1))), '#ffd9a0', 1500, 'point', None))
lamp_post(28.0, -19.4, pi / 2, '1'); lamp_post(28.0, 19.4, -pi / 2, '2'); lamp_post(41.3, 6.2, pi, '3')
for n, yc in enumerate(DOORS_Y, 1):
    LIGHTS.append((f'light_dock_{n}', (17.1, yc, 5.15), '#fff1d6', 900, 'spot', (21.0, yc, 0)))
# Container
def container(x0, y0, z0, m, along='x', name='c'):
    Lc, Wc, Hc = 6.06, 2.44, 2.59
    x1, y1 = (x0 + Lc, y0 + Wc) if along == 'x' else (x0 + Wc, y0 + Lc)
    cxx, cyy = (x0 + x1) / 2, (y0 + y1) / 2
    for sy, yv in ((-1, y0), (1, y1)):
        add(G, m, sheet(lambda s, t, n, yv=yv, sy=sy: Vector((s, yv - sy * .06 + sy * n, t)), x0 + .1, x1 - .1, z0 + .12, z0 + Hc - .1, (), .28, .05, [z0 + 1.3], D=(0, sy, 0)))
    add(G, m, sheet(lambda s, t, n: Vector((x0 + .06 - n, s, t)), y0 + .1, y1 - .1, z0 + .12, z0 + Hc - .1, (), .28, .05, [z0 + 1.3], D=(-1, 0, 0)))
    add(G, m, bx(x0 + .05, x1 - .05, y0 + .05, y1 - .05, z0 + Hc - .1, z0 + Hc - .02))
    for (a, b) in ((x0, x0 + .12), (x1 - .12, x1)):
        for (c, d) in ((y0, y0 + .12), (y1 - .12, y1)):
            add(G, m, bx(a, b, c, d, z0, z0 + Hc), (.008, 1))
            add(G, 'frame_dark', bx(a, b, c, d, z0, z0 + .1)); add(G, 'frame_dark', bx(a, b, c, d, z0 + Hc - .1, z0 + Hc))
    for zz in (z0, z0 + Hc - .14):
        add(G, m, bx(x0, x1, y0, y0 + .1, zz, zz + .14), (.006, 1)); add(G, m, bx(x0, x1, y1 - .1, y1, zz, zz + .14), (.006, 1))
    # Türen am Ende x1
    door = bx(x1 - .08, x1 - .02, y0 + .1, y1 - .1, z0 + .12, z0 + Hc - .14)
    recess(door, (1, 0, 0), .12, .02); add(G, m, door, (.006, 1))
    add(G, 'frame_dark', bx(x1 - .02, x1, cyy - .01, cyy + .01, z0 + .12, z0 + Hc - .14))
    for yy in (y0 + .45, cyy - .3, cyy + .3, y1 - .45):
        add(G, 'steel_grey', tube((x1 + .03, yy, z0 + .15), (x1 + .03, yy, z0 + Hc - .17), .022, 6))
    colr(f'col_cont_{name}', cxx, cyy, x1 - x0, y1 - y0, z0, z0 + Hc)
container(33.2, 17.35, 0, 'hall_cont_b', name='a'); container(33.2, 14.85, 0, 'hall_cont_r', name='b')
container(33.4, 17.3, 2.59, 'hall_cont_r', name='c')
# Mülltonnen, Paletten, Fässer im Hof
def wheelie(x, y, m):
    add(G, m, xf(prism([(-.3, 0), (.3, 0), (.34, 1.0), (-.34, 1.0)], .7, y=-.35), 0, (x, y, .05)), (.02, 2))
    add(G, m, bx(x - .37, x + .37, y - .4, y + .38, 1.05, 1.1), (.015, 1))
    add(G, 'tire', cyl(.1, .06, at=(x - .3, y + .3, .1), seg=10, axis='X')); add(G, 'tire', cyl(.1, .06, at=(x + .24, y + .3, .1), seg=10, axis='X'))
    col(f'col_wheelie_{int(x * 10)}', x - .38, x + .38, y - .4, y + .4, 0, 1.1)
wheelie(17.5, -19.2, 'hall_drum_g'); wheelie(18.35, -19.2, 'hall_drum_g'); wheelie(19.2, -19.2, 'hall_cont_b')
drum(17.4, -17.6, 'hall_drum_b', G); drum(18.05, -17.45, 'sign_red', G)
random.seed(5)
pallet_stack(G, 17.4, 18.9, 4, pi / 2 * 0, 'pal_yard')
pallet(G, 18.55, 19.55, 0, 0, tilt=Matrix.Rotation(1.35, 4, 'X') @ Matrix.Translation((0, 0, 0)))
col('col_pal_lean', 17.9, 19.2, 19.35, 19.8, 0, 1.2)
# Fassadenschild außen
w = 'E'
wadd(G, 'hazard_k', w, bx(-2.2, 2.2, .335, .37, 5.6, 6.5), (.01, 1))
b = text_bm('UNIT 7', .55); b.transform(Matrix.Translation((0, .372, 6.05)) @ Matrix.Rotation(pi, 4, 'Z') @ TXT_FRONT); wadd(G, 'paint_w', w, b)

# ---------------------------------------------------------------- Kulisse: Nachbarhallen, Straße gegenüber
log('Kulisse')
G = 'far'
def neighbour(x0, x1, y0, y1, h, ridge, mat, face, sign_txt, doors):
    """Einfache Nachbarhalle mit Satteldach (First entlang x); face = Seite zum Hof ('s' bei y0, 'n' bei y1)."""
    add(G, 'brick_d', bx(x0 - .05, x1 + .05, y0 - .05, y1 + .05, 0, 2.4), (.03, 1))
    add(G, mat, bx(x0, x1, y0, y1, 2.4, h))
    cy = (y0 + y1) / 2
    bm = bmesh.new(); vs = []
    for xx in (x0 - .4, x1 + .4):
        vs.append([bm.verts.new((xx, y0 - .4, h - .1)), bm.verts.new((xx, cy, ridge)), bm.verts.new((xx, y1 + .4, h - .1))])
    bm.faces.new((vs[0][0], vs[1][0], vs[1][1], vs[0][1])); bm.faces.new((vs[0][1], vs[1][1], vs[1][2], vs[0][2]))
    bm.faces.new((vs[0][0], vs[0][1], vs[0][2])); bm.faces.new((vs[1][2], vs[1][1], vs[1][0]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); add(G, 'roof', bm)
    for xx in (x0, x1):
        g = bmesh.new(); a, b_, c = g.verts.new((xx, y0, h)), g.verts.new((xx, y1, h)), g.verts.new((xx, cy, ridge - .1)); g.faces.new((a, b_, c))
        add(G, mat, g)
    yf, sg = (y0, -1) if face == 's' else (y1, 1)
    add(G, mat, sheet(lambda s, t, n: Vector((s, yf + sg * (.01 + n), t)), x0, x1, 2.4, h, [(d0, d1, 0, 4.6) for d0, d1 in doors], .3, .04, [5.0], D=(0, sg, 0)))
    for d0, d1 in doors:
        add(G, 'hall_frame', bx(d0, d1, yf - .02, yf + .02, 0, 4.5))
        for k in range(1, 12): add(G, 'frame_dark', bx(d0, d1, yf + sg * .025 - .005, yf + sg * .025 + .005, k * .38, k * .38 + .03))
        add(G, 'hazard_y', bx(d0 - .15, d0, yf + sg * .1 - .07, yf + sg * .1 + .07, 0, 1.0))
        add(G, 'hazard_y', bx(d1, d1 + .15, yf + sg * .1 - .07, yf + sg * .1 + .07, 0, 1.0))
    xw = doors[-1][1] + 1.0
    while xw + 2.4 < x1 - .5:
        add(G, 'hall_window_d', bx(xw, xw + 2.2, yf + sg * .05 - .02, yf + sg * .05 + .02, 5.4, 6.4)); xw += 3.0
    sx = (x0 + x1) / 2 if not sign_txt[2] else sign_txt[2]
    add(G, 'paint_w', bx(sx - 3.5, sx + 3.5, yf + sg * .07 - .03, yf + sg * .07 + .03, h - 1.9, h - .5), (.02, 1))
    b = text_bm(sign_txt[0], .75, 6.6)
    b.transform(Matrix.Translation((sx, yf + sg * .105, h - 1.2)) @ (Matrix.Rotation(pi, 4, 'Z') if sg > 0 else Matrix()) @ TXT_FRONT)
    add(G, sign_txt[1], b)
neighbour(10.0, 44.0, 24.0, 42.0, 8.0, 10.6, 'hall_tin_b', 's', ('NORTHGATE FREIGHT', 'steel_blue', 32.0), [(17.0, 21.5), (24.0, 28.5)])
neighbour(8.0, 40.0, -42.0, -24.0, 7.5, 9.8, 'hall_tin_c', 'n', ('KESTREL SUPPLY CO.', 'sign_red', 30.0), [(14.0, 18.5)])
# gegenüber der Straße: Halle (grün) und Bürohaus (Backstein)
add(G, 'brick_d', bx(58, 86, -36, -4, 0, 2.4)); add(G, 'hall_tin_g', bx(58.05, 85.95, -35.95, -4.05, 2.4, 9.0))
add(G, 'hall_tin_g', sheet(lambda s, t, n: Vector((57.99 - n, s, t)), -35.9, -4.1, 2.4, 9.0, [(-28, -23, 0, 5.0), (-18, -13, 0, 5.0)], .3, .04, [5.5], D=(-1, 0, 0)))
for y0, y1 in ((-28, -23), (-18, -13)):
    add(G, 'hall_frame', bx(57.95, 58.0, y0, y1, 0, 4.9))
    for k in range(1, 13): add(G, 'frame_dark', bx(57.92, 57.95, y0, y1, k * .38, k * .38 + .03))
add(G, 'roof', bx(57.6, 86.4, -36.4, -3.6, 9.0, 9.4), (.05, 1))
add(G, 'brick', bx(58, 80, 3, 30, 0, 11.5), (.04, 1))
add(G, 'hall_coping', bx(57.85, 80.15, 2.85, 30.15, 11.5, 11.9), (.03, 1))
for fl in range(3):
    z = 1.2 + fl * 3.5
    for k in range(9):
        y = 4.3 + k * 2.9
        add(G, 'hall_window_d', bx(57.94, 58.0, y, y + 1.7, z, z + 1.6))
        add(G, 'hall_coping', bx(57.88, 58.0, y - .08, y + 1.78, z - .1, z))
add(G, 'hall_alu', bx(57.7, 58.0, 14.0, 18.5, 0, 3.0)); add(G, 'glass', bx(57.65, 57.7, 14.3, 18.2, .1, 2.8))

# ---------------------------------------------------------------- Objekte bauen
log('Objekte')
hall = root('hall', kind='hall', size=json.dumps([32, 22]), floor=0.0)
OBJ = {}; ANXP = []
for (grp, mat), bm in ACC.items():
    me = bpy.data.meshes.new(f'hall_{grp}_{mat}'); bm.to_mesh(me); bm.free()
    if grp == 'annex':
        me.materials.append(M(mat)); o = bpy.data.objects.new(me.name, me); bpy.context.scene.collection.objects.link(o); ANXP.append(o); continue
    me.materials.append(M(mat))
    o = bpy.data.objects.new(me.name, me); bpy.context.scene.collection.objects.link(o); o.parent = hall
    o['grp'] = grp
    OBJ[(grp, mat)] = o
ACC.clear()
# annex_wall: ein Mesh, Ursprung oben Mitte der Öffnung (Spiel fährt es hoch / blendet es aus), Kind von hall
ANX = join(ANXP, 'annex_wall'); ANX_O = Vector((-16.0, ANX_C, ANX_H))
ANX.data.transform(Matrix.Translation(-ANX_O)); ANX.location = ANX_O; ANX.parent = hall
ANX['part'] = 'annex_wall'; ANX['w'] = ANX_Y1 - ANX_Y0; ANX['h'] = ANX_H; ANX['upgrade'] = 'hall2'
tris = {'annex': sum(len(p.vertices) - 2 for p in ANX.data.polygons)}
for (grp, mat), o in OBJ.items():
    n = sum(len(p.vertices) - 2 for p in o.data.polygons); tris[grp] = tris.get(grp, 0) + n
log('Dreiecke je Gruppe:', tris, 'gesamt', sum(tris.values()))

# ---------------------------------------------------------------- AO (ein gemeinsamer Bake, Glas/Leuchtflächen werfen keinen Schatten)
glassy = {'glass', 'light_warm', 'hall_red_lamp', 'hall_exit'}
if NOAO:
    for o in OBJ.values(): white_ao(o)
    white_ao(ANX)
else:
    log('AO-Bake …')
    ANX.hide_render = True
    bake_all([o for (g, m), o in OBJ.items() if m not in glassy and g != 'far'], dist=1.5)
    ANX.hide_render = False
    bake_all([ANX], dist=.4)
    bake_all([o for (g, m), o in OBJ.items() if m not in glassy and g == 'far'], dist=3.0, samples=8)
    for (g, m), o in OBJ.items():
        if m in glassy: white_ao(o)
    log('AO fertig')
# gemalte Abnutzung: Backstein unten dunkler, Boden mit Fahrspuren und Flecken
for key in (('shell', 'brick'), ('shell', 'tin_red')):
    wear(OBJ[key], bottom=.7 if key[1] == 'brick' else 0, amount=.22, seed=4)
wear(ANX, bottom=.5, amount=.2, seed=6)
rs = random.Random(9)
spots = [((rs.uniform(-15, 15), rs.uniform(-10, 10)), rs.uniform(.6, 2.2), rs.uniform(.04, .1)) for _ in range(60)]
spots += [((x, rs.uniform(-1.5, 1.5)), rs.uniform(1.0, 1.8), .07) for x in np.arange(-10, 15, 1.5)]
spots += [((15.0, yc + rs.uniform(-1, 1)), 1.6, .12) for yc in DOORS_Y]
spots += [((PC.x + rs.uniform(-1.5, 1.5), PC.y + rs.uniform(-1.5, 1.5)), rs.uniform(.5, 1.2), .12) for _ in range(6)]
grime(OBJ[('shell', 'concrete')], spots)
ys = [((rs.uniform(19, 42), rs.uniform(-19, 19)), rs.uniform(1, 3.5), rs.uniform(.05, .12)) for _ in range(40)]
ys += [((rs.uniform(20, 27), yc + sx * .95), rs.uniform(.5, 1.0), .15) for yc in DOORS_Y for sx in (-1, 1) for _ in range(3)]
grime(OBJ[('yard', 'asphalt')], ys)
for o in OBJ.values():
    if 'grp' in o: del o['grp']

# ---------------------------------------------------------------- Kollisionsquader + Marken
log('Kollision, Marken')
# Dach (gegen hochgeworfene Ware)
for side, nm in ((-1, 's'), (1, 'n')):
    colbm(f'col_roof_{nm}', beam(RP(-16.5, side, 5.81, .12), RP(16.5, side, 5.81, .12), 11.85, .2, rn(side)))
seen = set()
COL_OBJS = []
for name, bm in COLS:
    nm = name; k = 1
    while nm in seen: k += 1; nm = f'{name}_{k}'
    seen.add(nm)
    me = bpy.data.meshes.new(nm); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(nm, me); bpy.context.scene.collection.objects.link(o); o.parent = hall; o['col'] = 1
    o.hide_render = True; o.display_type = 'WIRE'; COL_OBJS.append(o)
log(len(COL_OBJS), 'col-Quader')

SPOTS = [
    ('spot_spawn', (-13.0, 9.3, 0), 0.0, {}),
    ('spot_rack_1', (-6.7, 10.4, 0), 0.0, {}), ('spot_rack_2', (-6.7, 5.9, 0), pi, {}),
    ('spot_rack_3', (-3.4, 10.4, 0), 0.0, {}), ('spot_rack_4', (-3.4, 5.9, 0), pi, {}),
    ('spot_rack_5', (-0.1, 10.4, 0), 0.0, {}), ('spot_rack_6', (-0.1, 5.9, 0), pi, {}),
    ('spot_bench_1', (2.67, -10.45, 0), pi, {}), ('spot_bench_2', (8.0, -10.45, 0), pi, {}),
    ('spot_pack_1', (13.0, -3.0, 0), -pi / 2, {}), ('spot_pack_2', (13.0, 3.0, 0), -pi / 2, {}), ('spot_pack_3', (13.0, -9.4, 0), -pi / 2, {}),
    ('spot_desk', (-13.9, -7.6, 0), 0.0, {}), ('spot_safe', (-15.5, -10.1, 0), pi / 2, {}),
    ('spot_chute', (PC.x, PC.y, 0), pi / 2, {'mouth': 3.2, 'ceil': CH_Z}),
    ('spot_pad', (PC.x, PC.y, 0), pi / 2, {'r': PR}),
    ('spot_pegwall_1', (-8.0, -10.43, 0), pi, {}), ('spot_pegwall_2', (-2.67, -10.43, 0), pi, {}),
    ('spot_range', (RANGE_X, 9.3, 0), -pi / 2, {'len': 8.0, 'bay': json.dumps([RX0, RY0, RX1, 10.94])}),
    ('spot_neon', (-5.33, -10.84, 3.9), pi, {}),
]
for n, yc in enumerate(DOORS_Y, 1):
    SPOTS.append((f'spot_bay_{n}', (21.2, yc, 0), 0.0, {}))
    SPOTS.append((f'spot_shutter_{n}', (15.73, yc, 3.6), -pi / 2, {'w': 3.6, 'h': 3.6}))
SPOTS.append(('spot_gate', (43.0, 0.0, 0), 0.0, {}))
# Schaltpult des Lieferschachts (p_chute_panel): südlich vor dem Geländer der Abladefläche, Bedienseite nach Süden zum Spieler.
# Leicht nach Osten gedreht: vom Standplatz (Marke m_stand, 0,85 m davor) liegen Schachtmündung und Haufen ~28° links vom Pult,
# der Blick geht an der Instrumentenbrücke vorbei über die Pultecke; Hebel rechts. Rückseite ≥ 0,15 m vor dem Geländer,
# Abstand zum Laufweg C0–ST (y ≈ −2,2) ≥ 0,8 m, Band/Tore/Eingang (Ostseite) bleiben frei.
SPOTS.append(('spot_chute_panel', (-10.85, -0.95, 0), -0.2, {}))
for name, at, rz, props in SPOTS: mark(name, at, hall, rz, **props)
def b2t(v): return [round(v[0], 3), round(v[2], 3), round(-v[1], 3)]
for name, at, colr_, power, kind, aim in LIGHTS:
    pr = dict(color=colr_, power=power, kind=kind)
    if aim: pr['aim'] = json.dumps(b2t(aim)); pr['angle'] = .9
    mark(name, at, hall, 0.0, **pr)

# ---------------------------------------------------------------- Ausbau-Marken (crate/AUSBAU.md Abschnitt 5)
# annex_wall: eigener Kollisionsquader als Kind (Spiel entfernt ihn mit dem Teil)
_cb = bx(-16.36, -15.94, ANX_Y0, ANX_Y1, 0, ANX_H); _cb.transform(Matrix.Translation(-ANX_O))
_me = bpy.data.meshes.new('col_annex_wall'); _cb.to_mesh(_me); _cb.free()
_co = bpy.data.objects.new('col_annex_wall', _me); bpy.context.scene.collection.objects.link(_co); _co.parent = ANX
_co['col'] = 1; _co['of'] = 'annex_wall'; _co.hide_render = True; _co.display_type = 'WIRE'
ANX_COL = _co

# Bauzäune: Marke = Mitte eines 2,4-m-Feldes (Feld läuft entlang lokaler x-Achse, Plane/Vorderseite −y zeigt aus der Zone heraus)
def rz_out(nx, ny): return math.atan2(nx, -ny)
def diag(p0, p1, outside):
    p0, p1 = Vector(p0), Vector(p1); d = (p1 - p0).normalized(); n = Vector((d.y, -d.x))
    if n.dot(Vector(outside)) < 0: n = -n
    c = (p0 + p1) / 2; return (c.x, c.y, rz_out(n.x, n.y))
def endp(p0, dy, L=2.4, sgx=1):            # Ende eines schrägen 2,4-m-Feldes, das um dy in y steigt
    return (p0[0] + sgx * math.sqrt(L * L - dy * dy), p0[1] + dy)
W_, E_, S_, N_ = rz_out(-1, 0), rz_out(1, 0), rz_out(0, -1), rz_out(0, 1)
ZONES = {
    # Regale 3–6: Westlinie quer zur Regalgasse (Regal 1/2 frei), Südlinie hinter den Regalrücken, Schrägfeld bis zur Schießstand-Wand
    'z_racks': [(-4.85, 8.65, W_), (-4.85, 6.25, W_), (-3.65, 5.05, S_), (-1.25, 5.05, S_), (1.15, 5.05, S_),
                diag((2.35, 5.05), endp((2.35, 5.05), 2.2), (1, -.4))],
    # Schießstand-Bucht: ein Feld vor dem Eingang (Lücke 3,5…5,7 m)
    'z_range': [(4.7, 7.3, S_)],
    # Werkstatt (Werkbank 2, Montageautomat, Mod-Roboter, Druckluft): Rechteck x 5,6…10,4, y −10,7…−5,9 an der Südwand
    'z_workshop': [(5.6, -9.5, W_), (5.6, -7.1, W_), (6.8, -5.9, N_), (9.2, -5.9, N_), (10.4, -7.1, E_), (10.4, -9.5, E_)],
    # Tor 2 + Packplatz 2: Süd- und Westlinie, Schrägfeld bis an die Linie von z_dock3
    'z_dock2': [(14.15, -1.65, S_), (11.75, -1.65, S_), (10.55, -.45, W_), (10.55, 1.95, W_),
                diag((10.55, 3.15), endp((10.55, 3.15), .9), (-.4, 1))],
    # Tor 3 (y 4,2…7,8) + Packplatz 3 (Südost, y −10,5…−8,5): zwei Gruppen
    'z_dock3': [(14.15, 4.2, S_), (11.75, 4.2, S_), (10.55, 5.4, W_), diag((10.55, 6.6), endp((10.55, 6.6), .82), (-.4, 1)),
                (11.9, -7.9, N_), (14.3, -7.9, N_), (10.7, -9.1, W_)],
    # Schauraum (beide Lochwände + Neon): Frontlinie vor den Lochwänden, Ostlinie bis zur Südwand; Westseite = Büro-Glaswand
    'z_showroom': [(-9.3, -8.45, N_), (-6.9, -8.45, N_), (-4.5, -8.45, N_), (-2.1, -8.45, N_), (-.9, -9.65, E_)],
}
for zid, fl in ZONES.items():
    for i, (x, y, rz) in enumerate(fl, 1): mark(f'zone_{zid}_{i}', (x, y, 0), hall, rz, zone=zid, len=2.4)

# Maschinen- und Parkplätze (rz wie bei allen Marken: Bedienseite = lokale −y; foot = [Breite lokal x, Tiefe lokal y] freigehaltene Grundfläche)
BELT = [(-12.6, 1.6), (-12.6, 4.6), (BELT_X, 4.6), (BELT_X, 5.6)]    # unter der Schachtmündung → Norden → Osten → Norden (durch die Kettenlücke)
for i, (x, y) in enumerate(BELT):
    nx, ny = BELT[min(i + 1, len(BELT) - 1)]; px, py = BELT[max(i - 1, 0)]
    dx, dy = (nx - x, ny - y) if i < len(BELT) - 1 else (x - px, y - py)
    mark(f'spot_belt_{i}', (x, y, 0), hall, math.atan2(dy, dx), top=.8, w=.7,
         kind='start' if i == 0 else 'end' if i == len(BELT) - 1 else 'corner')
LOADERS = {1: ('spot_pack_3', -8.5, -7.5), 2: ('spot_pack_1', -2.2, -1.2), 3: ('spot_pack_2', 3.8, 4.8)}
for bay, (pk, y0, y1) in LOADERS.items():
    pts = [(13.0, y0), (13.0, y1), (15.0, y1)]
    for i, (x, y) in enumerate(pts):
        a = pts[min(i + 1, 2)]; b = pts[max(i - 1, 0)]
        dx, dy = (a[0] - x, a[1] - y) if i < 2 else (x - b[0], y - b[1])
        mark(f'spot_loader_{bay}_{i}', (x, y, 0), hall, math.atan2(dy, dx), top=.8, w=.7, bay=bay, pack=pk,
             kind='start' if i == 0 else 'end' if i == 2 else 'corner')
MACH = [
    ('spot_sorter', (BELT_X, 6.4, 0), pi / 2, {'foot': [1.4, 1.2], 'top': .8}),          # Durchlauf lokal +x (= Norden), Bildschirm nach Osten
    ('spot_assembler', (6.4, -7.6, 0), pi / 2, {'foot': [2.0, 1.2]}),
    ('spot_modbot', (9.75, -10.25, 0), pi, {'foot': [.8, .8], 'reach': 1.3}),
    ('spot_air', (6.3, -10.5, 0), pi, {'foot': [.6, .6]}),
    ('spot_server', (-15.38, -6.1, 0), pi / 2, {'foot': [.7, 1.0]}),
    ('spot_forklift', (-6.65, 4.1, 0), 0.0, {'foot': [2.6, 1.3]}),
    ('spot_cart', (-4.95, 4.1, 0), pi / 2, {'foot': [.6, .6]}),
    ('spot_jack', (4.65, -8.6, 0), -pi / 2, {'foot': [1.6, .7]}),
    ('spot_pallets', (4.65, -10.15, 0), pi / 2, {'foot': [1.2, .8], 'n': 6}),
]
for i, (x, y, rz) in enumerate(STAFF, 1): MACH.append((f'spot_staff_{i}', (x, y, 0), rz, {'pose': 'sit', 'seat': .46}))
for name, at, rz, pr in MACH: mark(name, at, hall, rz, **pr)

# Laufwege-Netz: nav_<n>, Prop links = JSON-Liste der Nachbarn (beidseitig), station = was hier bedient wird, zone = gesperrt bis Ausbau
NAV = [  # key, (x, y), station, zone
    ('C1', (-8.6, 2.6), None, None), ('PAD', (-10.9, 2.6), 'pad', None), ('G', (-9.0, 5.3), None, None),
    ('SO', (-9.05, 6.45), 'sorter', None), ('N1', (-9.3, 7.8), None, None), ('W1', (-14.0, 8.2), None, None),
    ('SD', (-13.0, 9.9), 'spawn', None), ('HX', (-15.25, ANX_C), 'hall2', 'hall2'),
    ('A1', (-6.7, 8.15), None, None), ('R1', (-6.7, 9.3), 'rack_1', None), ('R2', (-6.7, 7.0), 'rack_2', None),
    ('A2', (-3.4, 8.15), None, 'z_racks'), ('R3', (-3.4, 9.3), 'rack_3', 'z_racks'), ('R4', (-3.4, 7.0), 'rack_4', 'z_racks'),
    ('A3', (-.1, 8.15), None, 'z_racks'), ('R5', (-.1, 9.3), 'rack_5', 'z_racks'), ('R6', (-.1, 7.0), 'rack_6', 'z_racks'),
    ('A4', (2.5, 8.15), None, 'z_racks'), ('A5', (2.5, 6.0), None, 'z_racks'),
    ('C3b', (2.5, 3.4), None, None), ('C2', (-5.0, .9), None, None), ('C3', (0.0, .9), None, None), ('C4', (5.0, .9), None, None),
    ('C5', (9.4, .9), None, None), ('C6', (9.4, 4.4), None, None), ('RGo', (4.6, 6.2), None, None), ('RG', (4.6, 8.6), 'range', 'z_range'),
    ('C0', (-8.8, -2.0), None, None), ('ST', (-12.2, -2.4), 'staff', None), ('OD', (-11.7, -3.7), None, None),
    ('OI', (-11.7, -5.4), 'office', None), ('OF', (-12.5, -9.4), None, None), ('DK', (-13.9, -9.35), 'desk', None),
    ('SF', (-14.4, -10.05), 'safe', None), ('SV', (-14.35, -6.1), 'server', None),
    ('SR', (-5.33, -6.2), None, None), ('PW1', (-8.0, -9.45), 'pegwall_1', 'z_showroom'), ('PW2', (-2.67, -9.45), 'pegwall_2', 'z_showroom'),
    ('SB', (2.67, -5.0), None, None), ('B1', (2.67, -9.3), 'bench_1', None), ('K', (8.0, -4.8), None, None),
    ('ASM', (7.65, -7.6), 'assembler', 'z_workshop'), ('B2', (8.0, -9.3), 'bench_2', 'z_workshop'),
    ('AIR', (6.3, -9.55), 'air', 'z_workshop'), ('MB', (9.75, -9.15), 'modbot', 'z_workshop'),
    ('Q', (9.6, -2.7), None, None), ('P1', (11.75, -3.0), 'pack_1', None), ('J', (12.0, -5.0), None, None),
    ('T1', (14.3, -6.0), 'dock_1', None), ('O1', (17.0, -6.0), 'bay_1', None), ('P3', (11.75, -9.4), 'pack_3', 'z_dock3'),
    ('D2', (11.75, .6), None, 'z_dock2'), ('P2', (11.75, 3.0), 'pack_2', 'z_dock2'), ('T2', (14.3, 0.0), 'dock_2', 'z_dock2'),
    ('O2', (17.0, 0.0), 'bay_2', 'z_dock2'), ('D3', (11.6, 5.7), None, 'z_dock3'), ('T3', (14.3, 6.0), 'dock_3', 'z_dock3'),
    ('O3', (17.0, 6.0), 'bay_3', 'z_dock3'),
]
EDGES = ('C1-PAD C1-G C1-C2 C1-C0 G-SO SO-N1 N1-A1 N1-W1 W1-SD W1-HX '
         'A1-R1 A1-R2 A1-A2 A2-R3 A2-R4 A2-A3 A3-R5 A3-R6 A3-A4 A4-A5 A5-C3b C3b-C3 C3b-C4 C3b-RGo '
         'C2-C3 C3-C4 C4-C5 C5-C6 C6-RGo RGo-RG C0-ST C0-OD ST-OD OD-OI OI-OF OF-DK DK-SF OI-SV '
         'C2-SR C0-SR SR-PW1 SR-PW2 C3-SB SR-SB SB-B1 SB-K K-C4 K-ASM ASM-B2 B2-AIR B2-MB K-Q K-J '
         'C5-Q Q-P1 P1-J J-T1 T1-O1 J-P3 C5-D2 D2-P2 D2-T2 T2-O2 C6-D3 D3-T3 T3-O3').split()
NAVN = {k: f'nav_{i}' for i, (k, *_r) in enumerate(NAV)}
LINKS = {k: [] for k, *_r in NAV}
for e in EDGES:
    a, b = e.split('-'); LINKS[a].append(NAVN[b]); LINKS[b].append(NAVN[a])
LINKS['HX'].append('nav_h2_0')                    # Verbindung durch den Durchbruch in hall2.glb
for k, (x, y), st, zn in NAV:
    pr = {'links': json.dumps(LINKS[k])}
    if st: pr['station'] = st
    if zn: pr['zone'] = zn
    mark(NAVN[k], (x, y, 0), hall, 0.0, **pr)
log(len(NAV), 'nav-Knoten,', len(EDGES) + 1, 'Kanten,', sum(len(v) for v in ZONES.values()), 'Zaunfelder')

out = export_lib([hall], 'hall')
log('Export fertig')

# ---------------------------------------------------------------- Vorschau (nur zum Ansehen, wird nicht exportiert)
if NOPREV: raise SystemExit
sc = bpy.context.scene
try: sc.eevee.taa_render_samples = 24
except Exception: pass
def pmat(name, hexc):
    m = _g['mat']('_prev_' + name, hexc, .7, 0); m['_prev_ao'] = 1; return m
def pobj(name, bm, m):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m)
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); o['nogame'] = 1; return o
SIZES = {'rack': (3.1, .85, 2.4, '#3d7fd0'), 'bench': (2.0, .8, 1.0, '#d08a3d'), 'pack': (1.6, 1.2, .9, '#3dd07a'),
         'desk': (1.8, .8, .76, '#a03dd0'), 'safe': (.9, .7, 1.5, '#555555'), 'pegwall': (3.2, .25, 2.1, '#e0e0e0'),
         'range': (2.0, 8.0, 2.2, '#d03d6a'), 'bay': (9.0, 2.5, 3.2, '#a88d5e'), 'chute': (1.2, 1.2, 0, '#e7b21e'),
         'shutter': (3.6, .1, 3.6, '#888888'), 'neon': (3.6, .12, .9, '#ff5a3c'), 'pad': (5.0, 5.0, .02, '#e7b21e'), 'spawn': (.5, .5, 1.8, '#ffffff'),
         'chutepanel': (.9, .6, 1.25, '#e05a20')}
def kind_of(n): return 'chutepanel' if n == 'spot_chute_panel' else n.split('_')[1]
STAND = []; PREAL = []
for name, at, rz, props in SPOTS:
    kind = kind_of(name)
    if kind not in SIZES: continue
    sx, sy, sz, hexc = SIZES[kind]; at = Vector(at)
    if kind == 'bay': bm = bx(-4.5, 4.5, -1.25, 1.25, 0, sz); fr = bx(4.3, 4.6, -.3, .3, 3.2, 3.5)
    elif kind == 'chute': bm = bx(-.6, .6, -.6, .6, 3.2, zr(at.y)); fr = bx(-.1, .1, -.75, -.6, 3.2, 3.6)
    elif kind == 'shutter': bm = bx(-1.8, 1.8, -.05, .05, -3.6, 0); fr = bx(-.1, .1, -.3, -.05, -3.6, -3.2)
    elif kind == 'pad': continue
    else: bm = bx(-sx / 2, sx / 2, -sy / 2, sy / 2, 0, sz); fr = bx(-.12, .12, -sy / 2 - .25, -sy / 2, 0, max(sz, .3) + .05)
    for b in (bm, fr): b.transform(Matrix.Translation(at) @ Matrix.Rotation(rz, 4, 'Z'))
    STAND.append(pobj('_stand_' + name, bm, pmat(kind, hexc))); STAND.append(pobj('_standf_' + name, fr, pmat('front', '#ff2020')))
# echte Einrichtung aus props.glb an die Plätze stellen (nur Vorschau)
PROPMAP = {'rack': 'p_rack', 'bench': 'p_bench', 'pack': 'p_pack', 'desk': 'p_desk', 'safe': 'p_safe', 'chute': 'p_chute',
           'pegwall': 'p_pegwall', 'range': 'p_range', 'bay': 'p_truck', 'shutter': 'p_shutter', 'neon': 'p_neon', 'chutepanel': 'p_chute_panel'}
pp = os.path.join(ASSETS, 'props.glb')
if os.path.exists(pp):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=pp)
    imported = [o for o in bpy.data.objects if o not in before]
    for o in imported:
        o.hide_render = True; o['nogame'] = 1
        if o.type == 'MESH' and len(o.data.color_attributes) and 'AO' not in o.data.color_attributes:
            src = o.data.color_attributes[0]; n = len(src.data)
            buf = np.empty(n * 4, dtype=np.float32); src.data.foreach_get('color', buf)
            dst = o.data.color_attributes.new('AO', src.data_type, src.domain); dst.data.foreach_set('color', buf)
    proots = {o.name: o for o in imported if o.parent is None}
    def dup(o, parent=None):
        c = o.copy(); sc.collection.objects.link(c); c['nogame'] = 1
        if parent: c.parent = parent; c.matrix_parent_inverse = o.matrix_parent_inverse.copy()
        c.hide_render = 'col' in o.name or o.type != 'MESH'
        for ch in o.children: dup(ch, c)
        return c
    def walk(o): return [o] + [d for ch in o.children for d in walk(ch)]
    for name, at, rz, props in SPOTS:
        kind = kind_of(name); pn = PROPMAP.get(kind)
        if pn not in proots: continue
        c = dup(proots[pn]); c.matrix_world = Matrix.Translation(Vector(at)) @ Matrix.Rotation(rz, 4, 'Z')
        for o in STAND:
            if o.name in ('_stand_' + name, '_standf_' + name): o.name = '_unused_' + o.name
        STAND[:] = [o for o in STAND if not o.name.startswith('_unused_')]
        PREAL.extend(x for x in walk(c) if x.type == 'MESH' and 'col' not in x.name)
LABELS = []
for name, at, rz, props in SPOTS:
    b = text_bm(name.replace('spot_', ''), .42); b.transform(Matrix.Translation((at[0], at[1], 9.6)))
    LABELS.append(pobj('_lbl_' + name, b, pmat('label', '#101010')))
for o in LABELS: o.hide_render = True
for name, at, colr_, power, kind, aim in LIGHTS:
    L = bpy.data.lights.new('_pl_' + name, 'SPOT' if kind == 'spot' else 'POINT'); L.energy = power * .9
    c = tuple(_lin(int(colr_[i:i + 2], 16) / 255) for i in (1, 3, 5)); L.color = c
    try: L.shadow_soft_size = .3; L.use_shadow = kind == 'spot' or name.startswith('light_hall') or name.startswith('light_yard')
    except Exception: pass
    o = bpy.data.objects.new('_pl_' + name, L); sc.collection.objects.link(o); o.location = at; o['nogame'] = 1
    if aim: o.rotation_euler = (Vector(aim) - Vector(at)).to_track_quat('-Z', 'Y').to_euler(); L.spot_size = 1.2
ROOF = [o for (g, m), o in OBJ.items() if g == 'roof']
cam = bpy.data.objects.new('_prev_cam', bpy.data.cameras.new('_prev_cam')); sc.collection.objects.link(cam); cam['nogame'] = 1
def shot(name, eye, target, lens=24, res=(1280, 720), stand=True, roof=True, ortho=None, labels=False, sun=(.9, .3, .25)):
    for o in STAND: o.hide_render = not stand
    for o in bpy.data.objects:
        if o.name.startswith('_unused_'): o.hide_render = True
    for o in PREAL: o.hide_render = not stand
    for o in ROOF: o.hide_render = not roof
    for o in LABELS: o.hide_render = not labels
    cam.data.type = 'ORTHO' if ortho else 'PERSP'
    if ortho: cam.data.ortho_scale = ortho
    preview(name, eye, target, lens=lens, res=res, ground=False, sun=sun)
shot('hall-tore', (-3.0, -1.2, 1.65), (16, .5, 2.2))
shot('hall-schacht', (-2.5, -1.0, 1.65), (-14, 3.2, 2.6))
shot('hall-pult', (-10.56, -1.75, 1.65), (-12.3, 2.6, 1.2))                     # Blick vom Schaltpult auf Mündung und Haufen
shot('hall-pult-2', (-7.4, -3.6, 2.2), (-11.2, .2, .7))
shot('hall-buero', (-6.8, -2.6, 1.65), (-13.5, -8.5, 1.3))
shot('hall-regale', (-10.6, 8.1, 1.65), (2, 8.1, 1.3))
shot('hall-hof', (37.0, -14.0, 1.65), (16, 1.5, 3.2))
shot('hall-werkbank', (1.0, -2.5, 1.65), (9.5, -10.8, 1.2))
shot('hall-range', (0.5, 3.0, 1.65), (11, 10.5, 1.4))
shot('hall-schauraum', (-3.0, -4.0, 1.65), (-5.6, -11.0, 2.6))
shot('hall-spawn', (-13.0, 9.3, 1.65), (-11.0, -2.0, 1.2), stand=False)
shot('hall-top', (0, -.001, 60), (0, 0, 0), res=(1400, 1000), roof=False, ortho=34.5, labels=True, sun=(.3, .2, .4))
shot('hall-top-hof', (13, -.001, 80), (13, 0, 0), res=(1400, 1000), roof=False, ortho=64, labels=True, sun=(.3, .2, .4))
shot('hall-aussen', (62, -48, 24), (12, 0, 3), lens=30)
log('fertig')
