# Crate & Caliber – Lagerhalle mit Hof → crate/assets/hall.glb (siehe crate/ASSETS.md, Abschnitt „hall.glb“).
# Headless:
#   /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python crate/blender/b_hall.py [-- --noao --nopreview]
#
# Aufbau (Blender-Achsen, Meter, Hallenboden z = 0, innen x −16…16, y −11…11):
#   Westwand: Abladefläche unter dem Lieferschacht (Stahl-Schutzgitter, Riffelblech-Wanne, Poller, Arbeitsleuchte light_drop) · Nordwest: Personaltür + Spawn
#   Nordmitte: Regalzone – 3 Gänge A/B/C (je 2,4 m) à 2 Regale (Front zum Gang), Quergang davor, Stirnseiten-Schilder sign_rack_<n>
#   Nordost: Schießstand (abgetrennte Bucht)
#   Südwest: Büro (Glaswand, Teppich, Schreibtisch, Tresor) · Südmitte: Schauraum (2 Lochwände, Neon darüber)
#   Südost: Werkbänke · Ost: Packplätze zwischen den 3 Ladetoren → Hinterhof mit 3 Lkw-Stellplätzen (Fahrwege |y−yc| < 1,6 m bis x 76 frei),
#   Sichtschutzzäune, Schiebetor, Bäume, Container; Straße mit Seitenstraße (Lkw-Ausfahrt), Nachbarhallen, Mietshaus, Werkstatt, Skyline.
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
    # Abladefläche, Hof, Kulisse
    'hall_plate':    ('#c3c7ca', .42, .35),  # Riffelblech (hell: schwarze Mods aus dem Schacht gut sichtbar, Leon 04.12.2026)
    'hall_mat_g':    ('#8a8f94', .9, 0),     # graue Gummimatte auf der Abladefläche
    'hall_oil':      ('#22201d', .16, .3),   # Ölflecken (glänzend)
    'hall_puddle':   ('#4b5661', .03, .45),  # Pfützen (spiegelnd)
    'hall_crack':    ('#1e1f21', .95, 0),
    'hall_asph_p':   ('#2e3033', .9, 0),     # Asphalt-Flicken
    'hall_rust':     ('#8a4b2b', .85, .2),
    'hall_tape':     ('#b9b6ad', .55, .1),   # Gewebeband
    'hall_tarp_k':   ('#232b28', .85, 0),    # Sichtschutzplane
    'hall_mesh':     ('#9aa1a6', .45, .7),   # verzinkter Draht
    'hall_post':     ('#6e767b', .5, .6),
    'hall_leaf_a':   ('#557f36', .8, 0), 'hall_leaf_b': ('#78983f', .8, 0), 'hall_leaf_c': ('#8c8a3c', .8, 0), 'hall_pine': ('#2e5741', .8, 0),
    'hall_bark':     ('#5a4535', .9, 0), 'hall_ivy': ('#3e6a30', .75, 0), 'hall_ivy_l': ('#5b8a3a', .75, 0), 'hall_weed': ('#6f8c3f', .85, 0),
    'hall_soil':     ('#3a2b20', .95, 0),
    'hall_gr_p':     ('#d23a8c', .6, 0), 'hall_gr_c': ('#2fb3c6', .6, 0), 'hall_gr_g': ('#96cc3a', .6, 0), 'hall_gr_o': ('#ec7a2a', .6, 0), 'hall_gr_v': ('#7a4ac8', .6, 0),
    'hall_van':      ('#cfc7b2', .6, .1),
    'hall_skip':     ('#d9861e', .6, .15),
    'hall_brick_b':  ('#8c4a33', .9, 0), 'hall_brick_g': ('#6b5a52', .9, 0), 'hall_plaster': ('#bfb39b', .9, 0),
    'hall_tin_k':    ('#3d4247', .6, .3),
    'hall_lamp':     ('#33403d', .5, .5),
    'hall_wood_old': ('#8a7a62', .9, 0),
    'hall_window_l': ('#ffcf80', .4, 0),     # beleuchtetes Fenster (emit)
    'hall_neon_b':   ('#4ad0ff', .4, 0),
    'hall_walk':     ('#3f9a4a', .75, 0),    # Fußwege (grün), Leon 02.12.2026: Vorschlag A
    'hall_fill':     ('#7d55ad', .7, 0),     # Füllplätze Holzkisten (violett)
    'hall_pvc':      ('#9fc2c8', .3, 0),     # PVC-Streifen (Halle 2)
})
EMIT['hall_window_l'] = 1.6
EMIT['hall_neon_b'] = 3.0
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
ROOF_A = math.atan2(RIDGE - EAVE, HY)
def zr(t): return RIDGE - (RIDGE - EAVE) * abs(t) / HY          # Oberkante Binder / Unterkante Pfette bei Abstand t vom First
def rn(side): return Vector((0, side * math.sin(ROOF_A), math.cos(ROOF_A)))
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
OPEN['W'] += [(-6.6, -5.75, 1.0, 2.2, 'lwin')]                    # Büro-Fenster (vorher −8,6…−6,6; dahinter liegt jetzt der Geheimraum, Stütze bei −5,5)
# Geheimraum hinter der Büro-Westwand (Leon 02.12.2026, Inneneinrichtung + Geheimtür vom Vault-Agenten): lichte 4,0 × 3,0 m in der Südostecke
# von Halle 2 (x −20,36…−16,36, y −10,94…−7,94), Wandöffnung 1,0 × 2,1 m in der Büro-Westwand (y −9,2…−8,2), sonst keine Tür, kein Fenster
VX0, VX1, VY0, VY1, VH, VT = -19.36, -16.36, -10.94, -6.94, 2.75, .2   # 3,0 tief (W–O) × 4,0 breit (S–N): Tür in der 4-m-Wand (vault.glb)
VD0, VD1, VDH = -9.44, -8.44, 2.1                                        # Öffnung mittig in der Raumbreite
OPEN['W'].append((VD0, VD1, 0.0, VDH, 'vault'))
# Personentür zum Lkw-Hof (Leon 02.12.2026): Ostwand nördlich der Stütze y 9,4 (Streifen hinter der Schießstand-Bucht),
# von Anfang an offen (Leon 03.12.2026: keine Zone mehr; Gang zwischen Bauzaun Tor 3 und Schießstand-Bucht bleibt frei),
# lichte 1,0 × 2,1 m (y 9,75…10,75), Blatt schlägt nach außen auf, Band an der Nordseite; außen ebenerdig auf dem Gehweg nördlich der Lkw-Spur 3
PD0, PD1, PDH = 9.75, 10.75, 2.1
OPEN['E'].append((-PD1 - .06, -PD0 + .06, 0.0, PDH + .06, 'pdoor'))
# Personentür zum Grundstück Süd (Ausbau lot_south, EMPIRE.md): Büro-Südwand in der Südwestecke zwischen Tresor und Pinnwand,
# lichte 1,0 × 2,1 m (x −14,85…−13,85), Blatt schlägt nach außen (Süden) auf, Band an der Ostseite; abgeschlossen bis zum Kauf (Prop lock_until)
LD0, LD1, LDH = -14.85, -13.85, 2.1
OPEN['S'].append((-LD1 - .06, -LD0 + .06, 0.0, LDH + .06, 'ldoor'))      # Südwand: s = −x
LD_APRON = (LD0 - 1.0, -14.36, LD1 + 1.0, -11.36)                         # außen 3 × 3 m frei (Estate-Agent nimmt dort die Hecke weg)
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
    dock = [(h[0], h[1], h[3]) for h in OPEN[w] if h[2] == 0.0 and (h[1] - h[0] > 3 or h[4] in ('vault', 'pdoor', 'ldoor'))]  # Tore, Durchbruch, Geheimraum, Personentüren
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

# Abladefläche (Markierungen liegen auf der Riffelblech-Wanne, Abschnitt „Abladefläche“), Regalzone (Abschnitt „Regalzone“)
PC = Vector((-12.3, 2.6)); PR = 2.5
# Werkstatt, Fahr- und Fußwege, Füllplätze: Abschnitt „Hallen-Ordnung (Vorschlag A)“ weiter unten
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
    plate = {'danger': 'paint_w', 'keepout': 'paint_w', 'yellow': 'sign_y', 'red': 'sign_red', 'white': 'paint_w', 'green': 'hall_exit', 'purple': 'hall_fill', 'walk': 'hall_walk'}[style]
    put(plate, bx(-wdt / 2, wdt / 2, 0, .012, -hgt / 2, hgt / 2))
    def txt(body, size, z, m, maxw):
        b = text_bm(body, size, maxw); b.transform(Matrix.Translation((0, -.004, z)) @ TXT_FRONT); put(m, b)
    if style in ('danger', 'keepout'):
        put('sign_red', bx(-wdt / 2 + .03, wdt / 2 - .03, -.002, 0, hgt / 2 - .03 - hgt * .42, hgt / 2 - .03))
        txt(lines[0], hgt * .3, hgt / 2 - .03 - hgt * .21, 'paint_w', wdt * .82)
        txt(lines[1], hgt * .28, -hgt * .2, 'hazard_k', wdt * .86)
    else:
        tm = {'yellow': 'hazard_k', 'red': 'paint_w', 'white': 'sign_red', 'green': 'paint_w', 'purple': 'paint_w', 'walk': 'paint_w'}[style]
        if style == 'yellow':
            for b in (bx(-wdt / 2 + .025, wdt / 2 - .025, -.002, 0, hgt / 2 - .05, hgt / 2 - .025),
                      bx(-wdt / 2 + .025, wdt / 2 - .025, -.002, 0, -hgt / 2 + .025, -hgt / 2 + .05)): put('hazard_k', b)
        n = len(lines)
        for i, ln in enumerate(lines):
            txt(ln, hgt * (.5 if n == 1 else .32), (0 if n == 1 else (hgt * .2 if i == 0 else -hgt * .2)), tm, wdt * .86)
    for m, b in bms:
        b.transform(Matrix.Translation(Vector(at)) @ Matrix.Rotation(rz, 4, 'Z'))
        add(grp, m, b, (.004, 1) if m == plate and len(b.verts) == 8 else None)

def drum(x, y, m, grp='in', tilt=0):
    add(grp, m, cyl(.29, .88, at=(x, y, 0), seg=14), (.012, 1))
    for z in (.29, .59):
        add(grp, m, cyl(.3, .025, at=(x, y, z), seg=14))
    add(grp, 'steel_grey', cyl(.035, .015, at=(x + .14, y + .05, .88), seg=8))
    add(grp, 'steel_grey', cyl(.025, .015, at=(x - .15, y - .04, .88), seg=8))
    col(f'col_drum_{int(x * 10)}_{int(y * 10)}', x - .3, x + .3, y - .3, y + .3, 0, .9)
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
# ---------------------------------------------------------------- kleine Bauhelfer (Flecken, Platten, Abplatzer, Klebeband)
def strip(grp, mat, p, q, w, z):
    p, q = Vector((p[0], p[1])), Vector((q[0], q[1])); d = q - p
    if d.length < 1e-6: return
    d.normalize(); n = Vector((-d.y, d.x)) * w / 2
    add(grp, mat, fpoly([p - n, q - n, q + n, p + n], z))
def blob(grp, mat, cx, cy, r, z, seed, n=11, k=.26, sy=1.0, rot=0.0):
    rr = random.Random(seed); pts = []
    for i in range(n):
        a = 2 * pi * i / n; f = 1 + rr.uniform(-k, k); x, y = math.cos(a) * r * f, math.sin(a) * r * f * sy
        pts.append((cx + x * math.cos(rot) - y * math.sin(rot), cy + x * math.sin(rot) + y * math.cos(rot)))
    add(grp, mat, fpoly(pts, z))
def slab(grp, mat, pts, z0, z1, bev=None):
    """Senkrecht extrudiertes Polygon (Grundriss pts, z0…z1)."""
    bm = bmesh.new(); top = [bm.verts.new((x, y, z1)) for x, y in pts]; bot = [bm.verts.new((x, y, z0)) for x, y in pts]
    bm.faces.new(top); bm.faces.new(bot[::-1])
    for i in range(len(pts)):
        j = (i + 1) % len(pts)
        try: bm.faces.new((bot[i], bot[j], top[j], top[i]))
        except ValueError: pass
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); add(grp, mat, bm, bev)
def chips_box(grp, rr, x, y, hx, hy, z0, z1, n, mats=('steel_grey', 'hall_rust')):
    """Abgeplatzte Farbe auf einem senkrechten Quader (Mitte x, y, halbe Breiten hx, hy)."""
    for _ in range(n):
        side = rr.choice(((1, 0), (-1, 0), (0, 1), (0, -1))); z = rr.uniform(z0 + .03, z1 - .05)
        w, h = rr.uniform(.012, .03), rr.uniform(.015, .05)
        if side[0]:
            xx = x + side[0] * (hx + .001); add(grp, rr.choice(mats), bx(xx - .0015, xx + .0015, y - w + rr.uniform(-hy, hy) * .6, y + w + rr.uniform(-hy, hy) * .6, z, z + h))
        else:
            yy = y + side[1] * (hy + .001); c = x + rr.uniform(-hx, hx) * .6; add(grp, rr.choice(mats), bx(c - w, c + w, yy - .0015, yy + .0015, z, z + h))
def chips_cyl(grp, rr, x, y, r, z0, z1, n, mats=('steel_grey', 'hall_rust', 'frame_dark')):
    for _ in range(n):
        a = rr.uniform(0, 2 * pi); z = rr.uniform(z0 + .02, z1 - .06); w, h = rr.uniform(.012, .035), rr.uniform(.015, .06)
        add(grp, rr.choice(mats), xf(bx(-.002, .002, -w, w, z, z + h), a, (x + math.cos(a) * (r + .001), y + math.sin(a) * (r + .001), 0)))
def tape(grp, M4, x, z, ang, ln=.16, w=.045, d=-.006):
    """Klebeband-Streifen (lokal: Schild-Ebene x/z, Vorderseite −y) → Matrix M4."""
    b = bx(-ln / 2, ln / 2, d - .0015, d, -w / 2, w / 2); b.transform(Matrix.Translation((x, 0, z)) @ Matrix.Rotation(ang, 4, 'Y')); b.transform(M4)
    add(grp, 'hall_tape', b)
def bollard(grp, x, y, name, h=1.05, r=.1, rr=None):
    for z0, z1, m in ((0, .3, 'hazard_y'), (.3, .45, 'hazard_k'), (.45, .75, 'hazard_y'), (.75, .9, 'hazard_k'), (.9, h, 'hazard_y')):
        add(grp, m, cyl(r, z1 - z0, at=(x, y, z0), seg=12))
    add(grp, 'hazard_y', dome(r, at=(x, y, h), seg=12, rings=3, h=.06))
    add(grp, 'steel_grey', cyl(r + .06, .02, at=(x, y, 0), seg=12))
    for k in range(4): add(grp, 'frame_dark', cyl(.014, .03, at=(x + math.cos(k * pi / 2 + .4) * (r + .035), y + math.sin(k * pi / 2 + .4) * (r + .035), .02), seg=6))
    if rr: chips_cyl(grp, rr, x, y, r, .05, h, 9)
    col(f'col_bollard_{name}', x - r - .01, x + r + .01, y - r - .01, y + r + .01, 0, h + .05)

# ---------------------------------------------------------------- Abladefläche: Stahl-Schutzgitter, Riffelblech-Wanne, Poller, Arbeitsleuchte
log('Abladefläche')
RN, RS, RE = PC.y + PR + .45, PC.y - PR - .45, PC.x + PR + .2      # 5.55, −0.35, −9.6 (Gang zum Nordwest-Bereich bleibt)
BELT_X = -11.0                                                       # Förderband verlässt die Abladefläche nach Norden (Lücke im Nordgitter)
CH0, CH1 = Vector((BELT_X + .45, RN)), Vector((RE, 4.2))             # schräge Nordost-Ecke
GH = 1.5                                                             # Gitterhöhe
rd = random.Random(21)
def gpost(p, h=None):
    if h is None: h = GH + .06
    x, y = p.x, p.y
    add('in', 'steel_grey', bx(x - .1, x + .1, y - .1, y + .1, 0, .012), (.004, 1))
    for dx in (-.07, .07):
        for dy in (-.07, .07): add('in', 'frame_dark', cyl(.013, .028, at=(x + dx, y + dy, .012), seg=6))
    z = .012; k = 0
    while z < h - 1e-6:
        e = min(z + .25, h); add('in', 'hazard_y' if k % 2 == 0 else 'hazard_k', bx(x - .035, x + .035, y - .035, y + .035, z, e)); z = e; k += 1
    add('in', 'frame_dark', bx(x - .043, x + .043, y - .043, y + .043, h, h + .02), (.006, 1))
    chips_box('in', rd, x, y, .035, .035, .05, h, rd.randint(2, 5))
def gpanel(u0, u1, rz, org, tilt=0.0, mat='frame_dark', h=None):
    """Gitterfeld (lokal x = u entlang der Linie, Mitte y = 0), Rahmen + Drahtgitter 10 cm + gelb-schwarzes Trittblech. h = Gitterhöhe (Standard GH)."""
    z0, z1 = .15, (GH if h is None else h) - .03; parts = []
    for a, b, c, d in ((u0, u1, z0, z0 + .035), (u0, u1, z1 - .035, z1), (u0, u0 + .035, z0, z1), (u1 - .035, u1, z0, z1)):
        parts.append((mat, bx(a, b, -.013, .013, c, d), (.004, 1)))
    u = u0 + .11
    while u < u1 - .06: parts.append((mat, tube((u, 0, z0 + .03), (u, 0, z1 - .03), .0045, 4, caps=False), None)); u += .11
    z = z0 + .11
    while z < z1 - .06: parts.append((mat, tube((u0 + .03, .007, z), (u1 - .03, .007, z), .0045, 4, caps=False), None)); z += .11
    u = u0; k = 0
    while u < u1 - 1e-6:
        e = min(u + .2, u1); parts.append(('hazard_y' if k % 2 == 0 else 'hazard_k', bx(u, e, -.008, .008, .02, .15), None)); u = e; k += 1
    for uu in (u0 + .01, u1 - .01):                                          # Klemmschellen am Pfosten
        for zz in (z0 + .1, z1 - .12): parts.append(('steel_grey', bx(uu - .03, uu + .03, -.025, .025, zz, zz + .05), None))
    if rd.random() < .4:                                                     # Rost an der Unterkante
        a = rd.uniform(u0 + .1, u1 - .5); parts.append(('hall_rust', bx(a, a + rd.uniform(.15, .4), -.0145, .0145, z0, z0 + .036), None))
    T = Matrix.Translation(Vector((org[0], org[1], 0))) @ Matrix.Rotation(rz, 4, 'Z') @ Matrix.Rotation(tilt, 4, 'X')
    for m, b, bev in parts: b.transform(T); add('in', m, b, bev)
def gfence(p0, p1, name, gap=None, posts=None, h=None, gaps=None):
    """Gitterwand p0 → p1; gap = (u0, u1) bzw. gaps = [(u0, u1), …] Durchgänge (Abstand ab p0), h = Gitterhöhe (Standard GH = 1,5 m)."""
    p0, p1 = Vector(p0), Vector(p1); L = (p1 - p0).length; d = (p1 - p0) / L; rz = math.atan2(d.y, d.x); H_ = GH if h is None else h
    G_ = sorted(gaps or ([gap] if gap else [])); parts = []; a0 = 0.0
    for g0, g1 in G_: parts.append((a0, g0)); a0 = g1
    parts.append((a0, L)); parts = [(a, b) for a, b in parts if b - a > .12]
    for a, b in parts:
        if posts: us = [a] + [u for u in posts if a + .3 < u < b - .3] + [b]
        else:
            n = max(1, math.ceil((b - a) / 2.0)); us = [a + (b - a) * i / n for i in range(n + 1)]
        for u in us: gpost(p0 + d * u, H_ + .06)
        for ua, ub in zip(us, us[1:]):
            gpanel(ua + .045, ub - .045, rz, p0, rd.uniform(-.03, .03) if rd.random() < .35 else 0.0, 'hall_mesh' if rd.random() < .25 else 'frame_dark', H_)
        c = p0 + d * ((a + b) / 2); colr(f'col_{name}_{int(a * 10)}', c.x, c.y, (b - a) + .1, .1, 0, H_ + .05, rz)
gfence((-15.88, RN), (CH0.x, CH0.y), 'gfence_n')                              # Vorschlag A: Band + Sortierer im Käfig, Kettenlücke geschlossen
gfence(CH0, CH1, 'gfence_ne')
gfence((-15.88, RS), (RE, RS), 'gfence_s', posts=[1.88, 3.56, 5.03])            # Pfosten bei x ≈ −10,85 (Kabel zum Pult)
gfence((RE, RS), (RE, CH1.y), 'gfence_e', gap=(1.75, 4.15))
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
# Schilder am Gitter
sign('in', (-13.66, RN + .035, 1.0), pi, .62, .44, 'danger', ('DANGER', 'FALLING GOODS'))
sign('in', (-13.6, RS - .035, 1.0), 0, .62, .44, 'keepout', ('RESTRICTED', 'KEEP OUT'))
_dn = (CH1 - CH0).normalized(); _nn = Vector((-_dn.y, _dn.x)) if -_dn.y > 0 else Vector((_dn.y, -_dn.x)); _cm = (CH0 + CH1) / 2 + _nn * .035
sign('in', (_cm.x, _cm.y, 1.0), math.atan2(_nn.x, -_nn.y), .56, .4, 'danger', ('DANGER', 'KEEP OUT'))
# abgeklebtes Schild „NO QUESTIONS – STAND CLEAR“ (Ostseite, neben dem Zugang) + Klebeband an den Ecken
for (sy, sz, rzz) in ((.55, 1.02, pi / 2), (-14.62, 1.0, 0.0)):
    if rzz: at = (RE + .035, sy, sz); W_, H_ = .78, .5
    else: at = (sy, RS - .035, sz); W_, H_ = .78, .5
    sign('in', at, rzz, W_, H_, 'yellow', ('NO QUESTIONS', 'STAND CLEAR'))
    M4 = Matrix.Translation(Vector(at)) @ Matrix.Rotation(rzz, 4, 'Z')
    for tx, tz, ang in ((-W_ / 2 + .02, H_ / 2 - .02, .7), (W_ / 2 - .02, H_ / 2 - .02, -.7), (-W_ / 2 + .02, -H_ / 2 + .02, -.7), (W_ / 2 - .02, -H_ / 2 + .02, .7)):
        tape('in', M4, tx, tz, ang)
    tape('in', M4, .12, -.02, .08, ln=.3, w=.05, d=-.0075)                   # quer über einen alten Aufdruck
# Klemmbrett mit Lieferschein am Ostgitter (südlich vom Zugang)
cb = Vector((RE + .03, 1.12, 1.28))
add('in', 'frame_dark', tube(cb + Vector((-.02, 0, .2)), cb + Vector((.01, 0, .2)), .006, 6))
add('in', 'wood_d', bx(cb.x, cb.x + .012, cb.y - .115, cb.y + .115, cb.z - .17, cb.z + .17), (.003, 1))
add('in', 'paper', xf(bx(-.004, .0, -.1, .1, cb.z - .155, cb.z + .13), .0, (cb.x + .016, cb.y, 0)))
add('in', 'paper', xf(bx(-.004, .0, -.098, .098, cb.z - .15, cb.z + .1), .0, (cb.x + .019, cb.y + .004, 0)))
for k in range(7): add('in', 'hazard_k', bx(cb.x + .0195, cb.x + .021, cb.y - .08, cb.y + rd.uniform(-.02, .08), cb.z + .05 - k * .03, cb.z + .055 - k * .03))
add('in', 'chrome', bx(cb.x + .008, cb.x + .03, cb.y - .05, cb.y + .05, cb.z + .13, cb.z + .17), (.004, 1))
add('in', 'sign_red', tube((cb.x + .025, cb.y + .09, cb.z - .1), (cb.x + .025, cb.y + .1, cb.z + .06), .005, 6))
# Riffelblech-Wanne (Tränenblech, 8 mm, Rand hochgekantet), Gefahrenkante, Ölflecken, Gummimatten
TX0, TX1, TY0, TY1 = -15.86, RE - .06, RS + .06, RN - .06
_off = .085
TRAY = [(TX0, TY0), (TX1, TY0), (TX1, CH1.y - _off * 1.2), (CH0.x - _off * 1.2, TY1), (TX0, TY1)]
slab('in', 'hall_plate', TRAY, 0, .008, (.003, 1))
def in_tray(x, y, m):
    if not (TX0 + m < x < TX1 - m and TY0 + m < y < TY1 - m): return False
    return (Vector((x, y)) - CH0).dot(Vector((_dn.y, -_dn.x)) if Vector((_dn.y, -_dn.x)).dot(Vector((1, 1))) > 0 else -Vector((_dn.y, -_dn.x))) < -m
stud = bmesh.new()
for i in range(int((TX1 - TX0) / .27) + 1):
    for j in range(int((TY1 - TY0) / .27) + 1):
        x, y = TX0 + .135 + i * .27, TY0 + .135 + j * .27
        if not in_tray(x, y, .36): continue
        a = pi / 4 if (i + j) % 2 else -pi / 4; ca, sa = math.cos(a), math.sin(a)
        P4 = [Vector((x + ca * u - sa * v, y + sa * u + ca * v, .008)) for u, v in ((.045, 0), (0, .012), (-.045, 0), (0, -.012))]
        vs = [stud.verts.new(p) for p in P4]; top = stud.verts.new((x, y, .0115))
        for k in range(4): stud.faces.new((vs[k], vs[(k + 1) % 4], top))
add('in', 'hall_plate', stud)
for (a, b) in ((TRAY[4], TRAY[0]), (TRAY[0], TRAY[1]), (TRAY[3], TRAY[4])):                   # hochgekanteter Rand an Wand/Gitter
    pa, pb = Vector(a), Vector(b); d = (pb - pa).normalized(); n = Vector((-d.y, d.x)) * .05
    slab('in', 'hall_plate', [pa, pb, pb + n, pa + n], .006, .04, (.006, 1))
ZT = .0125
def inset(poly, dist):
    P = [Vector(p) for p in poly]; n = len(P); area = sum(P[i].x * P[(i + 1) % n].y - P[(i + 1) % n].x * P[i].y for i in range(n))
    sgn = 1 if area > 0 else -1; L = []
    for i in range(n):
        a, b = P[i], P[(i + 1) % n]; d = (b - a).normalized(); nn = Vector((-d.y, d.x)) * sgn; L.append((a + nn * dist, d))
    out = []
    for i in range(n):
        (p1, d1), (p2, d2) = L[i - 1], L[i]; den = d1.x * d2.y - d1.y * d2.x
        t = ((p2.x - p1.x) * d2.y - (p2.y - p1.y) * d2.x) / den; out.append(p1 + d1 * t)
    return out
def clip_convex(poly, clip):
    """Sutherland–Hodgman: Polygon poly an konvexem Polygon clip (gleicher Umlaufsinn egal) beschneiden."""
    C = [Vector(p) for p in clip]; ar = sum(C[i].x * C[(i + 1) % len(C)].y - C[(i + 1) % len(C)].x * C[i].y for i in range(len(C))); sg = 1 if ar > 0 else -1
    out = [Vector((p.x, p.y)) for p in poly]
    for i in range(len(C)):
        a, b = C[i], C[(i + 1) % len(C)]; inside = lambda p: sg * ((b.x - a.x) * (p.y - a.y) - (b.y - a.y) * (p.x - a.x)) >= -1e-9
        src, out = out, []
        for j in range(len(src)):
            p, q = src[j], src[(j + 1) % len(src)]
            if inside(q):
                if not inside(p): out.append(_isect(p, q, a, b))
                out.append(q)
            elif inside(p): out.append(_isect(p, q, a, b))
        if not out: break
    return out
def _isect(p, q, a, b):
    d1, d2 = q - p, b - a; den = d1.x * d2.y - d1.y * d2.x; t = ((a.x - p.x) * d2.y - (a.y - p.y) * d2.x) / den; return p + d1 * t
# Gefahrenstreifen rund um die Wanne: je Kante nur im eigenen Trapez (Gehrung an den Ecken) – vorher ragten schwarze Spitzen über den
# Rand hinaus und Streifen zweier Kanten lagen an den Ecken übereinander (flackerten)
HW = .11; ins = inset(TRAY, .3); outer = inset(TRAY, .3 - HW); inner = inset(TRAY, .3 + HW)
for i in range(len(ins)):
    a, b = ins[i], ins[(i + 1) % len(ins)]; quad = [outer[i], outer[(i + 1) % len(ins)], inner[(i + 1) % len(ins)], inner[i]]
    p0, p1 = Vector(a), Vector(b); L = (p1 - p0).length; d = (p1 - p0) / L; n = Vector((-d.y, d.x)); sl = HW * 2 * .8; k_ = -2
    while k_ * .4 < L + .4:
        t0 = k_ * .4; pts = [p0 + d * t0 - n * HW, p0 + d * (t0 + .4) - n * HW, p0 + d * (t0 + .4 + sl) + n * HW, p0 + d * (t0 + sl) + n * HW]
        cp = clip_convex(pts, quad)
        if len(cp) >= 3 and abs(sum(cp[j].x * cp[(j + 1) % len(cp)].y - cp[(j + 1) % len(cp)].x * cp[j].y for j in range(len(cp)))) > 1e-5:
            add('in', 'hazard_y' if k_ % 2 == 0 else 'hazard_k', fpoly(cp, ZT))
        k_ += 1
for sx in (-1, 1):
    for sy in (-1, 1):
        cx, cy = PC.x + sx * (PR - .45), PC.y + sy * (PR - .45)
        for (x0_, y0_, x1_, y1_) in ((cx, cy, cx - sx * .7, cy), (cx, cy - sy * .045, cx, cy - sy * .7)):   # Eckwinkel nur innerhalb der Streifen (schräge Ecke)
            p0_, p1_ = Vector((x0_, y0_)), Vector((x1_, y1_)); d_ = (p1_ - p0_).normalized(); n_ = Vector((-d_.y, d_.x)) * .045
            cp = clip_convex([p0_ - n_, p1_ - n_, p1_ + n_, p0_ + n_], inset(TRAY, .3 + HW + .04))
            if len(cp) >= 3: add('in', 'hazard_y', fpoly(cp, ZT))
floor_text('in', 'paint_w', 'DROP ZONE', .55, PC.x + 1.32, PC.y, pi / 2, z=ZT + .0005, maxw=3.2)
yline(PC.x - 1.0, PC.y, PC.x + .5, PC.y, .06, 'paint_w', z=ZT); yline(PC.x - .25, PC.y - .75, PC.x - .25, PC.y + .75, .06, 'paint_w', z=ZT)
# (keine Ölflecken auf der Wanne mehr – wirkten wie schwarze Kanten im Boden; Leon 04.12.2026)
def rubber_mat(x0, x1, y0, y1, rz=0.0, at=None, mat='rubber'):
    c = Vector((((x0 + x1) / 2), (y0 + y1) / 2)); hx, hy = (x1 - x0) / 2, (y1 - y0) / 2
    bms = [bx(-hx, hx, -hy, hy, 0, .012)]
    yy = -hy + .06
    while yy < hy - .05: bms.append(bx(-hx + .04, hx - .04, yy - .012, yy + .012, .012, .02)); yy += .07
    for k, b in enumerate(bms):
        add('in', mat, xf(b, rz, at or (c.x, c.y, ZT - .004 if at is None else 0)), (.004, 1) if k == 0 else None)
rubber_mat(-10.55, -9.72, 1.55, 3.65, mat='hall_mat_g')
rubber_mat(-.45, .45, -.32, .32, -.2, (-10.68, -1.78, .0))                       # Standplatz am Schaltpult
# Rammschutz-Poller mit abgeplatzter Farbe (außen an den Ecken)
bollard('in', -9.85, 5.0, 'drop_ne', rr=rd); bollard('in', -9.75, -.72, 'drop_se', rr=rd)
# verschnürte Lieferkisten auf Paletten, leere Paletten (Westrand innerhalb des Gitters)
def crate(x, y, z, sx, sy, sz, rz, seed, grp='in', strap='hazard_k'):
    rr = random.Random(seed); out = []
    out.append(('wood', bx(-sx / 2, sx / 2, -sy / 2, sy / 2, 0, sz), (.012, 2)))
    for (a, b) in ((-sx / 2, -sx / 2 + .05), (sx / 2 - .05, sx / 2)):                      # Eckleisten
        for (c, d) in ((-sy / 2 - .006, -sy / 2 + .04), (sy / 2 - .04, sy / 2 + .006)):
            out.append(('wood_d', bx(a, b, c, d, .0, sz), (.006, 1)))
    for zz in (sz * .33, sz * .66):                                                       # Brettfugen
        for sgn in (-1, 1): out.append(('wood_d', bx(-sx / 2 + .05, sx / 2 - .05, sgn * (sy / 2 + .001) - .002, sgn * (sy / 2 + .001) + .002, zz - .006, zz + .006), None))
    for su in (-sx * .28, sx * .28):                                                     # Spannbänder rundum
        out += [(strap, bx(su - .018, su + .018, -sy / 2 - .006, sy / 2 + .006, sz, sz + .006), None),
                (strap, bx(su - .018, su + .018, -sy / 2 - .006, -sy / 2, 0, sz), None), (strap, bx(su - .018, su + .018, sy / 2, sy / 2 + .006, 0, sz), None)]
        out.append(('steel_grey', bx(su - .03, su + .03, -sy / 2 - .012, -sy / 2 - .004, sz * .5, sz * .5 + .05), None))
    st = text_bm(rr.choice(('FRAGILE', 'NO 7', 'MACHINE PARTS', 'THIS SIDE UP', 'C-14')), .08, sx * .6); st.transform(Matrix.Translation((0, -sy / 2 - .007, sz * .5)) @ TXT_FRONT)
    out.append(('stencil', st, None))
    for m, b, bev in out: add(grp, m, xf(b, rz, (x, y, z)), bev)
random.seed(31)
pallet('in', -15.32, .72, 0, pi / 2)
crate(-15.32, .44, .144, .62, .56, .62, pi / 2 + .03, 1); crate(-15.3, 1.06, .144, .52, .5, .62, pi / 2 - .02, 2); crate(-15.33, .74, .77, .7, .86, .48, pi / 2 + .05, 3)
colr('col_drop_crates_a', -15.32, .72, .84, 1.24, 0, 1.27, 0)
pallet_stack('in', -15.32, 2.55, 4, pi / 2, 'drop_pallets')
pallet('in', -15.32, 4.45, 0, pi / 2)
crate(-15.32, 4.12, .144, .6, .6, .7, pi / 2, 4); crate(-15.31, 4.75, .144, .58, .5, .5, pi / 2 + .04, 5)
colr('col_drop_crates_b', -15.32, 4.45, .84, 1.24, 0, .85, 0)
# abgeschirmte Arbeitsleuchte (Südwestecke, Mast an der Wand verschraubt) → Marke light_drop
LP = Vector((-15.62, -.14))
add('in', 'steel_grey', bx(LP.x - .09, LP.x + .09, LP.y - .09, LP.y + .09, 0, .012), (.004, 1))
add('in', 'hall_frame', tube((LP.x, LP.y, 0), (LP.x, LP.y, 2.92), .035, 10))
for zz in (1.1, 2.45):
    add('in', 'steel_grey', bx(-15.94, LP.x, LP.y - .025, LP.y + .025, zz - .025, zz + .025), (.004, 1))
    add('in', 'steel_grey', bx(-15.94, -15.92, LP.y - .07, LP.y + .07, zz - .07, zz + .07))
    for dy in (-.045, .045): add('in', 'frame_dark', cyl(.012, .02, at=(-15.915, LP.y + dy, zz), seg=6, axis='X'))
LH = Vector((LP.x + .18, LP.y + .14, 2.86)); LA = Vector((PC.x, PC.y, 0)); ld = (LA - LH).normalized()
add('in', 'hall_frame', tube((LP.x, LP.y, 2.92), LH - ld * .12, .025, 8))
add('in', 'frame_dark', beam(LH - ld * .16, LH + ld * .08, .36, .28, up=(0, 0, 1)), (.012, 1))
add('in', 'light_warm', beam(LH + ld * .08, LH + ld * .085, .3, .22, up=(0, 0, 1)))
_side = ld.cross(Vector((0, 0, 1))).normalized(); _up = _side.cross(ld).normalized()
for sgn in (-1, 1):                                                           # Abschirmklappen
    add('in', 'frame_dark', beam(LH + ld * .08 + _up * sgn * .15, LH + ld * .26 + _up * sgn * .2, .36, .012, up=_up), (.003, 1))
    add('in', 'frame_dark', beam(LH + ld * .08 + _side * sgn * .19, LH + ld * .22 + _side * sgn * .24, .012, .26, up=_up), (.003, 1))
for k in range(4): add('in', 'frame_dark', beam(LH + ld * .085 + _up * (-.09 + k * .06), LH + ld * .09 + _up * (-.09 + k * .06), .3, .008, up=_up))
add('in', 'rubber', tube((LP.x + .04, LP.y, 2.8), (LP.x + .04, LP.y, .3), .009, 6))
col('col_droplamp', LP.x - .06, LP.x + .06, LP.y - .06, LP.y + .06, 0, 2.95)
# Überwachungskamera an der Westwand, auf die Zone gerichtet
CC = Vector((-15.6, 5.15, 2.95)); cdv = (Vector((PC.x, PC.y, .4)) - CC).normalized()
add('in', 'steel_grey', bx(-15.94, -15.91, CC.y - .07, CC.y + .07, CC.z - .1, CC.z + .1), (.004, 1))
add('in', 'hall_frame', tube((-15.91, CC.y, CC.z), CC - cdv * .14, .02, 8))
add('in', 'paint_w', beam(CC - cdv * .16, CC + cdv * .16, .12, .12, up=(0, 0, 1)), (.012, 1))
add('in', 'paint_w', beam(CC - cdv * .1 + Vector((0, 0, .075)), CC + cdv * .22 + Vector((0, 0, .075)), .16, .012, up=(0, 0, 1)), (.003, 1))
add('in', 'lens', tube(CC + cdv * .16, CC + cdv * .175, .04, 10))
add('in', 'hall_red_lamp', tube(CC + cdv * .14 + Vector((0, 0, .045)) + _side * 0, CC + cdv * .165 + Vector((0, 0, .045)), .008, 6))
add('in', 'rubber', tube((-15.91, CC.y + .05, CC.z - .05), (-15.91, CC.y + .05, 3.2), .007, 5))
# Kabelbündel zum Schaltpult: Wandkasten → Schutzrohr auf dem Gitter-Obergurt (Rohrschellen) → Pfosten → Pult-Rückseite
CZ = GH + .1; CY_ = RS - .06
add('in', 'steel_grey', tube((-15.72, CY_, 3.2), (-15.72, CY_, CZ + .12), .028, 8))            # vom Kabelkanal der Westwand herab
add('in', 'steel_grey', tube((-15.72, CY_, CZ + .12), (-15.6, CY_, CZ), .028, 8))
add('in', 'frame_dark', bx(-15.76, -15.68, CY_ - .04, CY_ + .04, 2.6, 2.64))
JB = Vector((-14.0, CY_ - .1, 1.2))                                                               # Verteilerkasten am Gitter
add('in', 'hall_cab', bx(JB.x - .17, JB.x + .17, JB.y - .09, JB.y + .05, JB.z - .18, JB.z + .18), (.01, 1))
add('in', 'hazard_y', bx(JB.x - .05, JB.x + .05, JB.y - .093, JB.y - .09, JB.z + .05, JB.z + .13))
add('in', 'steel_grey', tube((JB.x, JB.y, JB.z + .18), (JB.x, CY_, CZ - .03), .02, 8))
add('in', 'steel_grey', tube((-15.6, CY_, CZ), (-10.95, CY_, CZ), .028, 8, caps=False))
add('in', 'steel_grey', tube((-10.95, CY_, CZ), (-10.85, CY_ - .02, CZ - .1), .028, 8))
add('in', 'steel_grey', tube((-10.85, CY_ - .02, CZ - .1), (-10.85, CY_ - .02, .45), .028, 8))
x = -15.3
while x < -11.0:
    add('in', 'frame_dark', bx(x - .025, x + .025, CY_ - .04, CY_ + .04, CZ - .045, CZ + .045)); add('in', 'frame_dark', bx(x - .03, x + .03, CY_ - .005, CY_ + .055, GH + .02, CZ - .03))
    for dz in (-.03, .03): add('in', 'chrome', cyl(.008, .015, at=(x, CY_ - .045, CZ + dz), seg=6, axis='Y'))
    x += .9 + rd.uniform(-.15, .15)
for zz in (.7, 1.2): add('in', 'frame_dark', bx(-10.89, -10.81, CY_ - .07, CY_ + .03, zz - .025, zz + .025))
BUN = [Vector((-10.85, CY_ - .02, .45)), Vector((-10.93, -.5, .06)), Vector((-11.1, -.62, .025)), Vector((-11.02, -.78, .025)), Vector((-10.86, -.74, .1)), Vector((-10.8, -.68, .32))]
for k, (dx, dz, m) in enumerate(((-.025, 0, 'rubber'), (.0, .028, 'sign_y'), (.025, 0, 'rubber'))):
    o = Vector((dx, 0, dz))
    for a, b in zip(BUN, BUN[1:]): add('in', m, tube(a + o, b + o, .013, 6))
for a, b in zip(BUN[1:], BUN[2:]): add('in', 'frame_dark', tube(a.lerp(b, .5) + Vector((-.04, 0, .014)), a.lerp(b, .5) + Vector((.04, 0, .014)), .016, 6))

# ---------------------------------------------------------------- Regalzone (Nord): 3 Gänge A/B/C à 2 Regale (Front zum Gang), Stirnseiten-Schilder
log('Regalzone')
RK_Y0, RK_Y1 = 7.72, 10.82; RK_YC = (RK_Y0 + RK_Y1) / 2; RD = .425
RACKS = [(1, -8.695, pi / 2, 'A'), (2, -5.445, -pi / 2, 'A'), (3, -4.495, pi / 2, 'B'), (4, -1.245, -pi / 2, 'B'),
         (5, -.295, pi / 2, 'C'), (6, 2.955, -pi / 2, 'C')]                 # rz: Bedienseite (lokale −y) nach +x (pi/2) bzw. −x (−pi/2)
AISLES = {'A': -7.07, 'B': -2.87, 'C': 1.33}                                # Gangmitte x, Gänge je 2,4 m zwischen den Regalfronten
GY = 7.55                                                                     # Anfahrschutz + Schildpfosten vor den Stirnseiten
SIGNS = []
for n, x, rz, a in RACKS:
    sg = 1 if rz > 0 else -1; xf_ = x + sg * RD
    yline(xf_ + sg * .08, RK_Y0 - .12, xf_ + sg * .08, RK_Y1 + .03, .1)      # Gangkante gelb
    for cy, dy in ((RK_Y0, 1), (RK_Y1, -1)):                                   # Ecken des Regalplatzes (weiß)
        for cx, dx in ((x - RD, 1), (x + RD, -1)):
            yline(cx, cy, cx + dx * .32, cy, .05, 'paint_w'); yline(cx, cy - dy * .025, cx, cy + dy * .32, .05, 'paint_w')
    floor_text('in', 'paint_w', f'{n:02d}', .34, xf_ + sg * .45, 8.4, 0)
    floor_text('in', 'paint_w', f'{n:02d}', .5, x, RK_YC, -sg * pi / 2)       # Nummer auf dem freien Regalplatz
for a, ax in AISLES.items():
    floor_text('in', 'hazard_y', a, .9, ax, 7.98, 0)
    for yy in (9.0, 10.2): arrow(ax, yy, pi / 2, .55, 'paint_w')
# Anfahrschutz an den Stirnseiten (Pfosten + gelb-schwarzer Holm), je Regal ein Schildpfosten mit Nummer und leerem Bilderrahmen
GUARDS = [(-9.12, -8.27), (-5.87, -4.07), (-1.67, .13), (2.53, 3.38)]
for i, (xa, xb) in enumerate(GUARDS):
    for xp in (xa + .05, xb - .05):
        add('in', 'hazard_y', bx(xp - .05, xp + .05, GY - .05, GY + .05, 0, .44), (.008, 1))
        add('in', 'steel_grey', bx(xp - .09, xp + .09, GY - .09, GY + .09, 0, .012), (.003, 1))
        for dx in (-.065, .065): add('in', 'frame_dark', cyl(.012, .025, at=(xp + dx, GY - .065, .012), seg=6))
        chips_box('in', rd, xp, GY, .05, .05, .03, .44, 3)
    u = xa; k = 0
    while u < xb - 1e-6:
        e = min(u + .2, xb); add('in', 'hazard_y' if k % 2 == 0 else 'hazard_k', bx(u, e, GY - .085, GY - .05, .2, .38)); u = e; k += 1
    add('in', 'steel_grey', bx(xa, xb, GY - .05, GY + .03, .2, .22)); add('in', 'steel_grey', bx(xa, xb, GY - .05, GY + .03, .36, .38))
    for _ in range(2):
        c = rd.uniform(xa + .2, xb - .2); add('in', 'steel_grey', bx(c - rd.uniform(.02, .06), c + rd.uniform(.02, .06), GY - .088, GY - .084, rd.uniform(.22, .3), rd.uniform(.3, .36)))
    col(f'col_rguard_{i}', xa, xb, GY - .09, GY + .09, 0, .44)
def rack_sign(n, x, aisle):
    yf = GY - .032                                                            # Rückseite der Tafel (Pfosten-Südseite)
    add('in', 'frame_dark', bx(x - .03, x + .03, GY - .03, GY + .03, .38, 2.3), (.006, 1))
    add('in', 'frame_dark', bx(x - .036, x + .036, GY - .036, GY + .036, 2.3, 2.32))
    B0, B1 = 1.3, 2.28
    add('in', 'hazard_k', bx(x - .33, x + .33, yf - .014, yf, B0, B1), (.006, 1))
    add('in', 'sign_y', bx(x - .31, x + .31, yf - .016, yf - .014, 1.97, 2.26))
    t = text_bm(f'{n:02d}', .22); t.transform(Matrix.Translation((x, yf - .017, 2.115)) @ TXT_FRONT); add('in', 'hazard_k', t)
    t = text_bm(f'AISLE {aisle}', .06, .5); t.transform(Matrix.Translation((x, yf - .015, 1.9)) @ TXT_FRONT); add('in', 'paint_w', t)
    FW, FH, FZ = .5, .4, 1.6                                                  # leerer Bilderrahmen: hier zeigt das Spiel das Warenbild
    for b in (bx(x - FW / 2 - .025, x + FW / 2 + .025, yf - .026, yf - .014, FZ + FH / 2, FZ + FH / 2 + .025),
              bx(x - FW / 2 - .025, x + FW / 2 + .025, yf - .026, yf - .014, FZ - FH / 2 - .025, FZ - FH / 2),
              bx(x - FW / 2 - .025, x - FW / 2, yf - .026, yf - .014, FZ - FH / 2, FZ + FH / 2),
              bx(x + FW / 2, x + FW / 2 + .025, yf - .026, yf - .014, FZ - FH / 2, FZ + FH / 2)):
        add('in', 'hall_alu', b, (.004, 1))
    add('in', 'paper', bx(x - FW / 2, x + FW / 2, yf - .018, yf - .014, FZ - FH / 2, FZ + FH / 2))
    for sx_ in (-.3, .3):
        for sz_ in (B0 + .04, B1 - .04): add('in', 'chrome', cyl(.01, .004, at=(x + sx_, yf - .0145, sz_), seg=6, axis='Y'))
    SIGNS.append((f'sign_rack_{n}', (x, yf - .02, FZ), {'w': FW, 'h': FH, 'rack': n, 'aisle': aisle}))
    col(f'col_rsign_{n}', x - .04, x + .04, GY - .05, GY + .04, .44, 2.3)
for n, x, rz, a in RACKS: rack_sign(n, x, a)
# abgehängte Gangschilder A / B / C über den Gangmündungen (beidseitig beschriftet)
for a, ax in AISLES.items():
    yy, z0, z1 = 7.62, 3.2, 3.82
    add('in', 'sign_y', bx(ax - .62, ax + .62, yy - .035, yy + .035, z0, z1), (.012, 2))
    for sgn in (-1, 1):
        yb = yy + sgn * .036
        add('in', 'hazard_k', bx(ax - .6, ax + .6, min(yb, yb + sgn * .002), max(yb, yb + sgn * .002), z1 - .05, z1 - .025))
        add('in', 'hazard_k', bx(ax - .6, ax + .6, min(yb, yb + sgn * .002), max(yb, yb + sgn * .002), z0 + .025, z0 + .05))
        R = Matrix.Rotation(0 if sgn < 0 else pi, 4, 'Z')
        t = text_bm(a, .44); t.transform(Matrix.Translation((ax, yb + sgn * .002, (z0 + z1) / 2 + .02)) @ R @ TXT_FRONT); add('in', 'hazard_k', t)
        lo, hi = [f'{n:02d}' for n, x, rz, aa in RACKS if aa == a]
        for s_, body in ((-.4, lo), (.4, hi)):
            t = text_bm(body, .16); t.transform(Matrix.Translation((ax + s_, yb + sgn * .002, (z0 + z1) / 2)) @ R @ TXT_FRONT); add('in', 'hazard_k', t)
    for s_ in (-.5, .5):
        add('roof', 'frame_dark', tube((ax + s_, yy, z1), (ax + s_, yy, zr(yy) + .16), .006, 4, caps=False))
        add('in', 'chrome', torus(.025, .006, at=(ax + s_, yy, z1 + .02), seg=8, seg2=4, axis='Y'))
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
OFFX, OFFY = -10.6, -6.0                          # Nordwand (vorher −4,6; 1,4 m an die Pausenecke abgegeben, Leon 04.12.2026)
partition('x', OFFY, -15.94, OFFX, [(-12.3, -11.1)], 'office_n')
partition('y', OFFX, -10.94, OFFY + .04, (), 'office_e')
for x in (-12.3, -11.1): add('in', 'hall_alu', bx(x - .05, x + .05, OFFY - .06, OFFY + .06, 0, 2.5), (.006, 1))
sign('in', (-11.7, OFFY - .07, 2.3), pi, .7, .16, 'white', ('OFFICE',))
add('in', 'hall_carpet_b', bx(-15.65, -11.35, -9.85, -6.75, 0, .01), (.004, 1))
add('in', 'hall_carpet', bx(-15.5, -11.5, -9.7, -6.9, .01, .014))
# Aktenschrank, Pinnwand, Uhr
fc = bx(-11.65, -11.15, -10.92, -10.32, 0, 1.32); add('in', 'hall_cab', fc, (.01, 1))
for i in range(4):
    z = .08 + i * .31
    add('in', 'hall_frame', bx(-11.6, -11.2, -10.335, -10.315, z + .02, z + .29), (.004, 1))
    add('in', 'hall_alu', bx(-11.47, -11.33, -10.32, -10.29, z + .2, z + .23))
col('col_filing', -11.65, -11.15, -10.92, -10.32, 0, 1.32)
w = 'S'; CB = 13.28                              # Pinnwand (s = −x) zwischen Grundstückstür und Monitorwand (decor.glb, x −12,8…−11,2)
wadd('in', 'hall_frame', w, bx(CB - .4, CB + .4, -.1, -.06, 1.05, 2.05), (.008, 1))
wadd('in', 'hall_cork', w, bx(CB - .35, CB + .35, -.11, -.1, 1.1, 2.0))
rr = random.Random(3)
for i in range(5):
    s = CB + rr.uniform(-.24, .24); z = rr.uniform(1.25, 1.85)
    dd = -.1105 - i * .0025                                                     # jeder Zettel eigene Tiefe (überlappen sich, kein Flimmern)
    wadd('in', rr.choice(('paper', 'paper', 'sign_y', 'hall_panel')), w, bx(s - .1, s + .1, dd - .002, dd, z - .14, z + .14))
w = 'W'
P = WP('W', -7.85, 2.05, -.06)                    # Bürouhr zwischen Serverplatz und Geheimtür
add('in', 'paint_w', tube((P.x, P.y, P.z), (P.x + .04, P.y, P.z), .17, 16))
add('in', 'frame_dark', tube((P.x + .02, P.y, P.z), (P.x + .055, P.y, P.z), .19, 16, caps=False))
add('in', 'hazard_k', beam((P.x + .045, P.y, P.z), (P.x + .045, P.y - .1, P.z + .03), .012, .012))
add('in', 'hazard_k', beam((P.x + .045, P.y, P.z), (P.x + .045, P.y + .02, P.z + .14), .01, .01))
# Bürolampe (Pendel)
add('roof', 'frame_dark', tube((-13.6, -8.0, 2.95), (-13.6, -8.0, zr(-8.0) + .16), .006, 4, caps=False))
add('in', 'hall_drum_g', cyl(.3, .2, at=(-13.6, -8.0, 2.75), seg=14, r2=.08))
add('in', 'light_warm', cyl(.26, .01, at=(-13.6, -8.0, 2.745), seg=14))
# zweite Bürolampe über Tresor/Geheimtür (Büro war zu dunkel: rote Wände, eine Pendelleuchte)
add('roof', 'frame_dark', tube((-14.3, -9.9, 2.95), (-14.3, -9.9, zr(-9.9) + .16), .006, 4, caps=False))
add('in', 'hall_drum_g', cyl(.26, .18, at=(-14.3, -9.9, 2.77), seg=14, r2=.07))
add('in', 'light_warm', cyl(.22, .01, at=(-14.3, -9.9, 2.765), seg=14))

# ---------------------------------------------------------------- Geheimraum (Rohbau) hinter der Büro-Westwand
# Innenausbau, Geheimtür (drehbares Regal) und Schalter liefert der Vault-Agent. Hier: Boden, zwei eigene Wände (West, Nord; Süd = Wand Halle 2,
# Ost = Westwand Halle 1), Decke, Laibung der Wandöffnung, nackte Glühbirne. Außen (Halle-2-Seite) als Fachbodenregal vor einer Mauer getarnt.
log('Geheimraum, Personentür')
rv = random.Random(91)
add('in', 'concrete_d', bx(VX0, VX1, VY0, VY1, 0, .012), (.004, 1))                       # Estrich
for i in range(5): add('in', 'hall_crack', fquad(VX0 + rv.uniform(.3, 2.3), VX0 + rv.uniform(.3, 2.3) + .5, VY0 + rv.uniform(.3, 3.6), VY0 + rv.uniform(.3, 3.6) + .012, .013))
for nm, b in (('w', (VX0 - VT, VX0, VY0, VY1 + VT)), ('n', (VX0 - VT, VX1, VY1, VY1 + VT))):
    wb = bx(*b, 0, VH + .18); add('in', 'hall_plaster', wb, (.006, 1))
    col(f'col_vault_{nm}', *b, 0, VH + .18)
# Außenseite (Halle 2) wie die übrige Hallenwand verkleidet (Leon 03.12.2026: kein Block mehr): Backstein bis 2,6 m mit dunklem Sockel und
# Abdeckung, darüber rotes Trapezblech bis unter das Dach von Halle 2, Stahlstütze an der Ecke – wirkt wie ein Wandvorsprung (Treppenhaus/Technik)
XWc, NYc = VX0 - VT, VY1 + VT                                                              # Außenflächen West / Nord (Putzwand)
def h2top(y): return 7.4 - 1.2 * abs(y) / 11.0 + .155                                      # Dachunterseite Halle 2 (RIDGE 7,4 / EAVE 6,2)
CLAD = (('W', lambda s_, t_, n_: Vector((XWc - n_, s_, t_)), VY0, NYc, (-1, 0, 0), lambda s_: h2top(s_)),
        ('N', lambda s_, t_, n_: Vector((s_, NYc + n_, t_)), XWc, VX1 + .08, (0, 1, 0), lambda s_: h2top(NYc)))
for k_, (w_, P_, a_, b_, D_, top_) in enumerate(CLAD):
    def Po(o, P_=P_): return lambda s_, t_, n_: P_(s_, t_, o + n_)
    add('shell', 'tin_red', sheet(Po(.012), a_, b_, 2.6, top_, (), .25, .035, TL, D_))   # vor der Putzwand (kein Z-Flimmern)
    add('shell', 'brick', sheet(Po(.06), a_, b_ + (.06 if w_ == 'W' else 0), 0, 2.6, (), .8, 0, BL, D_))
    add('shell', 'hall_socle', sheet(Po(.064), a_, b_ + (.064 if w_ == 'W' else 0), 0, lambda s_, k_=k_: wave(s_, 21 + k_), (), .3, 0, (), D_))
CO_ = .11                                                                                  # Abdeckung über dem Backstein
add('shell', 'hall_coping', bx(XWc - CO_, XWc, VY0, NYc + CO_, 2.6, 2.69), (.02, 2))
add('shell', 'hall_coping', bx(XWc, VX1 + .08, NYc, NYc + CO_, 2.6, 2.69), (.02, 2))
add('shell', 'steel_blue', bx(XWc - .13, XWc + .07, NYc - .07, NYc + .13, 0, h2top(NYc)), (.008, 1))   # Eckstütze
add('shell', 'steel_blue', bx(XWc - .19, XWc + .1, NYc - .1, NYc + .19, 0, .025), (.006, 1))          # Fußplatte
for dx_, dy_ in ((-.15, .15), (-.15, -.06), (.05, .15)): add('shell', 'steel_grey', cyl(.018, .04, at=(XWc + dx_, NYc + dy_, .025), seg=6))
add('in', 'concrete_d', bx(VX0 - VT, VX1, VY0, VY1 + VT, VH, VH + .18), (.01, 1))          # Decke (Betonplatte)
col('col_vault_roof', VX0 - VT, VX1, VY0, VY1 + VT, VH, VH + .18)
for k in range(3):                                                                         # Schalungsfugen unter der Decke
    x = VX0 + .6 + k * .9; add('in', 'frame_dark', bx(x - .006, x + .006, VY0, VY1, VH - .004, VH))
# Laibung der Öffnung in der Büro-Westwand (Putz, Stahlsturz, Schwelle), Mitte y = −8,94
for y0_, y1_ in ((VD0 - .02, VD0), (VD1, VD1 + .02)): wadd('in', 'hall_plaster', 'W', bx(y0_, y1_, BRI, BRO, 0, VDH))
wadd('in', 'hall_plaster', 'W', bx(VD0, VD1, BRI, BRO, VDH, VDH + .02))
wadd('in', 'steel_grey', 'W', bx(VD0 - .15, VD1 + .15, BRO - .12, BRO, VDH + .02, VDH + .14), (.006, 1))
wadd('in', 'concrete_d', 'W', bx(VD0, VD1, BRI, BRO, 0, .012))
# (Licht, Lüftung, Kabelrinne innen liefert vault.glb – hier nur der Rohbau)
# Tarnung außen (Halle 2): Fachbodenregal vor der Westwand (zum Querweg), Kartons; Nordwand (zum Stapler-Ladeplatz): Feuerlöscher-Kasten, Schlauchhaken
SX0, SX1, SY0, SY1 = VX0 - VT - .53, VX0 - VT - .07, VY0 + .1, VY1 + VT - .1         # vor dem Backstein (.06)
for y in (SY0, SY0 + (SY1 - SY0) / 3, SY0 + 2 * (SY1 - SY0) / 3, SY1):
    for x in (SX0 + .03, SX1 - .03): add('in', 'steel_blue', bx(x - .025, x + .025, y - .03, y + .03, 0, 2.6), (.004, 1))
for z in (.12, .75, 1.38, 2.0, 2.58):
    add('in', 'steel_grey', bx(SX0, SX1, SY0, SY1, z - .025, z), (.004, 1))
    if z > 2.5: continue
    y = SY0 + .05
    while y < SY1 - .35:
        w_ = rv.uniform(.35, .6); h_ = rv.uniform(.28, .55); d_ = rv.uniform(.3, .4)
        if rv.random() < .85: add('in', rv.choice(('hall_cab', 'paper', 'case_od', 'wood')) if rv.random() < .25 else 'hall_tarp_k' if rv.random() < .1 else 'paper',
                                  bx(SX1 - .04 - d_, SX1 - .04, y, min(y + w_, SY1 - .05), z, z + h_), (.01, 1))
        y += w_ + rv.uniform(.03, .12)
col('col_vault_shelf', SX0, SX1, SY0 - .03, SY1 + .03, 0, 2.62)
for i in range(3): crate(rv.uniform(VX0 + .2, VX1 - 1.2), rv.uniform(VY0 + .3, VY1 - .8), VH + .18, rv.uniform(.7, 1.1), rv.uniform(.5, .8), rv.uniform(.35, .6), rv.uniform(-.2, .2), 300 + i)
NY = VY1 + VT + .06                                                                        # Außenseite Nordwand (Backstein-Verkleidung)
add('in', 'sign_red', bx(-19.3, -18.9, NY, NY + .08, 1.0, 1.6), (.006, 1))                  # Feuerlöscher-Kasten
add('in', 'paint_w', bx(-19.25, -18.95, NY + .08, NY + .085, 1.42, 1.55))
add('in', 'hall_frame', bx(-18.7, -18.6, NY, NY + .14, 1.5, 1.6))
for a in range(10):
    t_ = a / 10 * 2 * pi; add('in', 'rubber', cyl(.02, .045, at=(-18.65 + .17 * math.cos(t_), NY + .07, 1.35 + .17 * math.sin(t_)), seg=6, axis='Y'))

# ---------------------------------------------------------------- Personentüren: Hoftür (Ostwand, y 9,75…10,75) + Grundstückstür (Büro-Südwand, x −14,85…−13,85)
# Stahlzarge, Blatt (Teil door_yard / door_lot, Band außen, schlägt nach außen auf), Schwelle, Notausgangsschild + Leuchte innen,
# Außenleuchte, Obentürschließer, Panikstange innen, Drücker + Schließzylinder außen, Trittschutzblech, Gebrauchsspuren
def wallmat(w): return Matrix.Translation((OFF[w][0], OFF[w][1], 0)) @ Matrix.Rotation(ROT[w], 4, 'Z')
HX_, HY_ = 16.31, PD1 - .01                                                                # Drehpunkt der Hoftür (Welt, Blender)
L0, L1 = 16.255, 16.305                                                                    # Blattdicke (x)
def person_door(w, s0, s1, H, leaf, rr, words):
    """Zarge/Schwelle/Schild/Leuchten in Wand w (lichte s0…s1, Band bei s0 außen) + Blatt: leaf(m, bm, bev) bekommt die Blatt-Teile im Rahmen der Hoftür."""
    sm = (s0 + s1) / 2
    for b in (bx(s0 - .06, s0, -.12, .42, 0, H + .06), bx(s1, s1 + .06, -.12, .42, 0, H + .06), bx(s0 - .06, s1 + .06, -.12, .42, H, H + .06)):
        wadd('shell', 'frame_dark', w, b, (.008, 1))
    wadd('shell', 'steel_grey', w, bx(s0, s1, -.12, .42, 0, .015), (.004, 1))              # Schwelle (Riffelblech, ebenerdig)
    for k in range(6): wadd('shell', 'frame_dark', w, bx(s0 + .05 + k * .16, s0 + .1 + k * .16, -.1, .4, .015, .018))
    wadd('in', 'hall_exit', w, bx(sm - .2, sm + .2, -.2, -.07, H + .2, H + .38), (.008, 1))
    plate_text('in', w, 'EXIT', .12, sm, H + .29, -.205, 'paint_w')
    wadd('in', 'frame_dark', w, bx(s0 + .05, s0 + .12, -.13, -.06, .9, 1.25), (.003, 1))  # Lichtschalter/Taster innen
    wadd('in', 'hall_oil', w, bx(s0 + .07, s0 + .1, -.135, -.13, 1.0, 1.2))
    # Außenleuchte (Wandkasten mit Gitter) + Lichtmarke
    wadd('shell', 'frame_dark', w, bx(sm - .12, sm + .12, .42, .58, H + .3, H + .52), (.01, 1))
    wadd('shell', 'light_warm', w, bx(sm - .1, sm + .1, .58, .6, H + .33, H + .49))
    for k in range(3): wadd('shell', 'frame_dark', w, bx(sm - .11, sm + .11, .6, .615, H + .35 + k * .06, H + .36 + k * .06))
    # Blatt: Ursprung = Band (außen, Nordseite der Hoftür), Blatt läuft nach Süden; Bleche, Sicken, Rost unten, Kratzer
    dy = leaf
    lf = bx(L0, L1, PD0 + .01, PD1 - .01, .01, PDH - .005); recess(lf, (1, 0, 0), .1, .01); recess(lf, (-1, 0, 0), .1, .01)
    dy('green_door', lf, (.006, 1))
    dy('steel_grey', bx(L0 - .004, L1 + .004, PD0 + .04, PD1 - .04, .02, .3), (.003, 1))      # Trittschutzblech beidseitig
    dy('hall_rust', bx(L1 + .004, L1 + .006, PD0 + .1, PD1 - .2, .02, .12))
    for k in range(3): dy('hall_rust', bx(L1 + .004, L1 + .007, PD0 + .2 + k * .23, PD0 + .26 + k * .23, .3, .3 + rr.uniform(.1, .3)))
    for zz in (.3, 1.05, 1.9): dy('steel_grey', bx(L1 - .01, L1 + .025, PD1 - .06, PD1 - .005, zz, zz + .12), (.003, 1))      # Bänder
    # Panikstange innen (Halle-Seite = −x)
    dy('hall_alu', tube((L0 - .07, PD0 + .1, 1.0), (L0 - .07, PD1 - .15, 1.0), .02, 8))
    for q in (PD0 + .1, PD1 - .15): dy('hall_alu', bx(L0 - .09, L0, q - .03, q + .03, .96, 1.04), (.003, 1))
    # Drücker + Schließzylinder außen
    dy('chrome', bx(L1, L1 + .05, PD0 + .07, PD0 + .1, .98, 1.02))
    dy('chrome', tube((L1 + .05, PD0 + .085, 1.0), (L1 + .05, PD0 + .23, 1.0), .011, 8))
    dy('chrome', cyl(.016, .012, at=(L1 + .006, PD0 + .085, .9), seg=10, axis='X'))
    dy('frame_dark', bx(L1, L1 + .003, PD0 + .06, PD0 + .11, .86, 1.06))
    # Obentürschließer (innen, Gleitschiene am Blatt, Körper an der Zarge)
    dy('hall_alu', bx(L0 - .06, L0, PD0 + .25, PD0 + .72, PDH - .14, PDH - .06), (.006, 1))
    dy('frame_dark', bx(L0 - .05, L0, PD0 + .2, PD0 + .8, PDH - .045, PDH - .02))
    wadd('in', 'hall_alu', w, bx(s1 - .45, s1 - .15, -.18, -.12, H + .01, H + .08), (.004, 1))
    # Gebrauchsspuren: Schuhabrieb unten, Fingerspuren am Drücker, Aufkleber außen
    dy('hall_oil', bx(L1 + .006, L1 + .008, PD0 + .15, PD0 + .55, .05, .22))
    dy('hall_oil', bx(L0 - .008, L0 - .006, PD0 + .3, PD1 - .3, .06, .25))
    dy('paint_w', bx(L1 + .005, L1 + .007, PD0 + .3, PD1 - .3, 1.45, 1.6))
    door_txt = text_bm(words, .06); door_txt.transform(Matrix.Translation((L1 + .009, (PD0 + PD1) / 2, 1.525)) @ Matrix.Rotation(pi / 2, 4, 'Z') @ TXT_FRONT)
    dy('hazard_k', door_txt)
person_door('E', -PD1, -PD0, PDH, lambda m, bm, bev=None: add('door_yard', m, bm, bev), rv, 'STAFF ONLY')
# Gehweg außen an der Hoftür: Fußmatte (Gitterrost), gelbe Markierung „KEEP CLEAR“, Schmutzspuren
add('in', 'frame_dark', bx(16.4, 17.3, PD0 + .05, PD1 - .05, 0, .02), (.004, 1))
for k in range(8): add('in', 'steel_grey', bx(16.42, 17.28, PD0 + .1 + k * .1, PD0 + .12 + k * .1, .02, .025))
add('in', 'hazard_y', fquad(17.35, 17.45, PD0 - .3, PD1 + .3, .003)); add('in', 'hazard_y', fquad(16.4, 17.45, PD0 - .4, PD0 - .3, .003))
floor_text('in', 'hazard_y', 'KEEP CLEAR', .16, 17.75, (PD0 + PD1) / 2, pi / 2, maxw=1.1)
# Grundstückstür (Teil door_lot): dieselbe Tür in der Südwand; Blatt aus dem Rahmen der Hoftür verschoben (Band an der Ostseite = s0, öffnet nach Süden)
assert abs((LD1 - LD0) - (PD1 - PD0)) < 1e-6 and LDH == PDH
M_LD = wallmat('S') @ Matrix.Translation((PD1 - LD1, 0, 0)) @ wallmat('E').inverted()
person_door('S', -LD1, -LD0, LDH, lambda m, bm, bev=None: add('door_lot', m, bm.transform(M_LD) or bm, bev), random.Random(71), 'PRIVATE')
# außen: Fußmatte (Gitterrost) auf dem Kiesstreifen, innen: Schmutzfangmatte auf dem Büroboden
wadd('in', 'frame_dark', 'S', bx(-LD1 + .05, -LD0 - .05, .42, 1.3, -.012, .02), (.004, 1))
for k in range(8): wadd('in', 'steel_grey', 'S', bx(-LD1 + .1 + k * .1, -LD1 + .12 + k * .1, .44, 1.28, .02, .025))
wadd('in', 'rubber', 'S', bx(-LD1 + .06, -LD0 - .06, -.95, -.15, 0, .012), (.004, 1))
for k in range(5): wadd('in', 'hall_mat', 'S', bx(-LD1 + .12, -LD0 - .12, -.88 + k * .14, -.8 + k * .14, .012, .014))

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
RCH, RCHY = 1.3, .65                                                           # Südost-Ecke abgeschrägt (1,3 m West, 0,65 m Nord): Gang zur Hoftür
def panel_diag(p0, p1, name):
    """Schallschutzwand schräg von p0 nach p1 (wie panel_wall, lokal entlang x gebaut und gedreht)."""
    p0, p1 = Vector(p0), Vector(p1); L = (p1 - p0).length; rz = math.atan2(p1.y - p0.y, p1.x - p0.x); M_ = (p0, rz)
    def put(m, b, bev=None): add('in', m, xf(b, rz, (p0.x, p0.y, 0)), bev)
    p = bx(.05, L - .05, -.04, .04, .08, 2.3); recess(p, (0, -1, 0), .1, -.015); recess(p, (0, 1, 0), .1, -.015); put('hall_acoustic', p, (.01, 1))
    for u in (0.0, L): put('steel_grey', bx(u - .05, u + .05, -.05, .05, 0, 2.42), (.008, 1))
    put('hall_frame', bx(0, L, -.06, .06, 2.3, 2.42), (.01, 1)); put('hazard_k', bx(0, L, -.045, .045, 0, .08))
    c = (p0 + p1) / 2; colr(f'col_{name}', c.x, c.y, L, .12, 0, 2.45, rz)
panel_wall('y', RX0, RY0, 10.92, 'range_w')
panel_wall('x', RY0, 5.7, RX1 - RCH, 'range_s')
panel_diag((RX1 - RCH, RY0), (RX1, RY0 + RCHY), 'range_se')
panel_wall('y', RX1, RY0 + RCHY, 10.92, 'range_e')
sign('in', (4.6, RY0 - .1, 2.72), 0, 1.2, .34, 'red', ('LIVE FIRE',))
add('in', 'hall_frame', bx(4.0, 4.06, RY0 - .1, RY0 - .07, 2.42, 2.9)); add('in', 'hall_frame', bx(5.14, 5.2, RY0 - .1, RY0 - .07, 2.42, 2.9))
add('in', 'hall_frame', bx(5.62, 5.78, RY0 - .08, RY0 + .08, 2.42, 2.5))
add('in', 'hall_red_lamp', dome(.08, at=(5.7, RY0, 2.5), seg=10, rings=3, h=.1))
sign('in', (10.0, RY0 - .07, 1.6), 0, .62, .44, 'danger', ('WARNING', 'EAR PROTECTION'))

# ---------------------------------------------------------------- Hallen-Ordnung (Vorschlag A, Leon 02.12.2026)
# Stapler nur auf der Nordachse (y 4,4…7,45, Tor 3 ⇄ Durchbruch Halle 2) und in der Dock-Vorzone (x 8,4…11,6); Süden/Westen = Fußgänger.
# Werkstatt x −0,4…8,4 / y −11…−4,6 mit 1,8-m-Gitter (Durchgänge West 1,5 m, Nord 1,5 m, Ost 2,2 m); Füllplätze Holzkisten, Bereitstellung,
# Parkplatz an der Nordachse; grüne Fußwege, Zebrastreifen, Poller an den Ecken, Geländer an den Verladebändern.
# Freizuhalten für das spätere Zubringerband A2 (Sortierer → Montage-Automat, Hochband 2,5 m lichte Höhe): Stützenpunkte A2_POSTS.
log('Hallen-Ordnung')
NA_Y0, NA_Y1 = 4.4, 7.45                     # Nordachse
DZ_X0, DZ_X1 = 8.4, 11.6                     # Dock-Vorzone
FW_X0, FW_X1 = -9.45, -7.9                   # Fußweg West
FS_Y0, FS_Y1 = -4.45, -2.9                   # Fußweg Süd
CO_Y0, CO_Y1 = -.4, 1.45                     # Quergang Mitte (Fußweg zwischen Füllplätzen und Deko-Streifen)
CONN = (-2.2, 2.0)                           # Nord–Süd-Fußwege (Mitte x) zwischen Quergang und Fußweg Süd
WS_X0, WS_X1, WS_Y0, WS_Y1 = -.4, 8.4, -10.94, -4.6    # Werkstatt
WS_GAP_W, WS_GAP_N, WS_GAP_E = (-8.2, -6.7), (6.6, 8.1), (-7.8, -5.6)
WS_ZX = 3.47                                 # Bauzaun z_workshop: Westteil (Werkbank 1, Montage-Automat, Mod-Lehre) frei, Ostteil Zone
FILLS = {'w': (-2.4, 'WEAPONS', 'WEAPON CRATES'), 'a': (.6, 'AMMO', 'AMMO CRATES')}     # Mitte x; Fläche x ± 1,3, y 1,45…4,3
FILL_Y, FILL_SPARE_Y = 3.72, 1.95
STAGE = [3.2, 4.5, 5.8, 7.1]; STAGE_Y = 3.6  # Paletten-Bereitstellung (Großlieferungen), 0,8 × 1,2 m quer zur Achse
PARK = (-7.8, -3.75, 1.45, 4.3)              # Parkplatz Halle 1 (Stapler bis zum Kauf von Halle 2, Hubwagen, Sackkarre, Paletten)
A2_POSTS = [(-9.6, .2), (-7.2, .2), (-6.0, -1.4), (-3.4, -1.4), (-1.0, -1.4), (1.0, -1.4), (1.0, -2.6), (1.0, -5.0)]
A2_STEEP = ((-11.6, .2), (-9.45, .2))        # Steilförderer im Käfig
def zebra(x0, x1, y0, y1, along='x', w=.4, gap=.4, z=Z_LINE):
    """Zebrastreifen: Balken parallel zur Fahrtrichtung (along), quer dazu im Abstand w + gap."""
    if along == 'x':
        y = y0 + gap / 2
        while y + w <= y1 - gap / 4: add('in', 'paint_w', fquad(x0, x1, y, y + w, z)); y += w + gap
    else:
        x = x0 + gap / 2
        while x + w <= x1 - gap / 4: add('in', 'paint_w', fquad(x, x + w, y0, y1, z)); x += w + gap
def dashed(x0, y0, x1, y1, w=.08, mat='paint_w', dash=.5, gap=.4):
    p0, p1 = Vector((x0, y0)), Vector((x1, y1)); L = (p1 - p0).length; d = (p1 - p0) / L; u = 0.0
    while u < L - .05:
        a, b = p0 + d * u, p0 + d * min(L, u + dash); yline(a.x, a.y, b.x, b.y, w, mat); u += dash + gap
def walk_line(x0, y0, x1, y1, cuts=()):
    """Grüne Fußweg-Randlinie, unterbrochen an cuts = [(u0, u1), …] (Abstand ab Anfang)."""
    p0, p1 = Vector((x0, y0)), Vector((x1, y1)); L = (p1 - p0).length; d = (p1 - p0) / L; a = 0.0
    for c0, c1 in sorted(cuts) + [(L, L)]:
        if c0 - a > .05: q0, q1 = p0 + d * a, p0 + d * c0; yline(q0.x, q0.y, q1.x, q1.y, .08, 'hall_walk')
        a = max(a, c1)
def walk_sign(x, y, rz, s=1.0):
    """Fußgänger-Piktogramm (grün) auf dem Boden: Kreis-Kopf, Körper, Beine im Schritt, dazu WALK."""
    pts = []
    add('in', 'hall_walk', xf(cyl(.09 * s, .001, at=(0, .42 * s, 0), seg=14), rz, (x, y, Z_TXT)))
    for a_, b_, w_ in (((0, .3), (0, .02), .09), ((0, .02), (-.14, -.3), .08), ((0, .02), (.15, -.28), .08), ((0, .26), (-.16, .08), .06), ((0, .26), (.17, .1), .06)):
        p0, p1 = Vector(a_) * s, Vector(b_) * s; dd = (p1 - p0).normalized(); n = Vector((-dd.y, dd.x)) * w_ * s / 2
        add('in', 'hall_walk', xf(fpoly([p0 - n, p1 - n, p1 + n, p0 + n], 0), rz, (x, y, Z_TXT)))
    floor_text('in', 'hall_walk', 'WALK', .16 * s, x + math.cos(rz) * 0 - math.sin(rz) * (-.5 * s), y + math.sin(rz) * 0 + math.cos(rz) * (-.5 * s), rz, z=Z_TXT)

# --- Nordachse: gelbe Randlinien (an den Überwegen unterbrochen), Pfeile, Schrift, Zebrastreifen an den Regalgängen und am Fußweg West
ZEB = [(FW_X0 + .05, FW_X1 - .05)] + [(ax - .7, ax + .7) for ax in AISLES.values()] + [(-1.55, -.15)]
def cut_x(x0, x1): return [(a - x0, b - x0) for a, b in ZEB if b > x0 and a < x1]
walk = []
for x0, x1 in ((-9.6, DZ_X0),):
    cs = cut_x(x0, x1); a = x0
    for c0, c1 in sorted(cs) + [(x1 - x0, x1 - x0)]:
        if x0 + c0 - a > .05: yline(a, NA_Y0, x0 + c0, NA_Y0, .1)
        a = x0 + c1
a = -9.12
for c0, c1 in sorted(cut_x(-9.12, RX0)) + [(RX0 + 9.12, RX0 + 9.12)]:
    if -9.12 + c0 - a > .05: yline(a, NA_Y1, -9.12 + c0, NA_Y1, .1)
    a = -9.12 + c1
for a_, b_ in ZEB: zebra(a_, b_, NA_Y0 + .05, NA_Y1 - .05, 'x')
for x in (-5.0, 3.0, 6.9): arrow(x, 5.35, 0, 1.0); arrow(x, 6.5, pi, 1.0)
floor_text('in', 'hazard_y', 'FORKLIFT ROUTE', .42, 5.0, 5.92, 0, maxw=2.8)
floor_text('in', 'hazard_y', 'HALL 2', .42, -5.0, 5.92, pi, maxw=1.6)
# --- Dock-Vorzone (Nord–Süd vor den Packplätzen): Westkante gelb, Zebra am Fußweg Süd, Pfeile
for y0, y1 in ((-7.8, FS_Y0 + .05), (FS_Y1 - .05, NA_Y0)): yline(DZ_X0, y0, DZ_X0, y1, .1)
zebra(DZ_X0 + .05, DZ_X1 - .05, FS_Y0 + .05, FS_Y1 - .05, 'y')
for y in (-6.4, -1.0, 2.6): arrow(9.45, y, pi / 2, .9); arrow(10.55, y, -pi / 2, .9)
floor_text('in', 'hazard_y', 'DOCK ZONE', .42, 10.0, -5.6 + 4.6, pi / 2, maxw=2.4)
# --- Fußwege (grün): West, Süd, Quergang Mitte, zwei Nord–Süd-Verbindungen; Piktogramme
walk_line(FW_X0, -3.9, FW_X0, NA_Y0, cuts=[(4.05, 6.15)])            # Westkante (Käfig-Zugang y 1,4…3,8 bleibt offen → Lücke)
walk_line(FW_X1, CO_Y1, FW_X1, NA_Y0)
walk_line(FW_X1, FS_Y1, FW_X1, CO_Y0)
walk_line(-8.0, FS_Y0, WS_X0 - .1, FS_Y0); walk_line(WS_X0 + .05, FS_Y0, DZ_X0, FS_Y0, cuts=[(WS_GAP_N[0] - WS_X0 - .05, WS_GAP_N[1] - WS_X0 - .05)])
walk_line(-7.75, FS_Y1, DZ_X0, FS_Y1, cuts=[(c - .75 + 7.75, c + .75 + 7.75) for c in CONN])
walk_line(-7.75, CO_Y0, DZ_X0, CO_Y0, cuts=[(c - .75 + 7.75, c + .75 + 7.75) for c in CONN])
for c in CONN:
    walk_line(c - .75, FS_Y1, c - .75, CO_Y0); walk_line(c + .75, FS_Y1, c + .75, CO_Y0)
    walk_sign(c, -1.65, 0, .9)
walk_sign(-8.67, -1.0, 0, .9); walk_sign(-8.67, 3.3, pi, .9); walk_sign(-5.4, -3.67, -pi / 2, .85); walk_sign(4.6, -3.67, -pi / 2, .85); walk_sign(-4.6, .52, -pi / 2, .85)
# --- Füllplätze Holzkisten: violetter Rahmen, Kistenplatz (gelb), Leerkisten-Platz (gestrichelt), Schrift, Poller an der Nordachse
for k_, (fx, word, title) in FILLS.items():
    x0, x1, y0, y1 = fx - 1.3, fx + 1.3, 1.45, 4.3
    for a_ in ((x0, x1, y0, y0 + .08), (x0, x1, y1 - .08, y1), (x0, x0 + .08, y0, y1), (x1 - .08, x1, y0, y1)): add('in', 'hall_fill', fquad(*a_, Z_LINE))
    for i in range(6):                                                     # Schraffur in den Nordecken (Gabel-Anfahrt)
        o = .1 + i * .14
        for sx_ in (1, -1):
            cx_ = x0 if sx_ > 0 else x1
            add('in', 'hall_fill', xf(fpoly([(0, -.02), (o, -.02), (o - .05 * 0, .02), (0, .02)], Z_LINE), 0, (cx_ + sx_ * 0, y1 - o, 0)) if False else fpoly([(cx_, y1 - o), (cx_ + sx_ * o, y1 - .001), (cx_ + sx_ * (o + .06), y1 - .001), (cx_, y1 - o - .06)], Z_LINE))
    dashed(fx - .55, FILL_SPARE_Y - .4, fx + .55, FILL_SPARE_Y - .4, .05); dashed(fx - .55, FILL_SPARE_Y + .4, fx + .55, FILL_SPARE_Y + .4, .05)
    floor_text('in', 'hall_fill', 'EMPTY', .14, fx, FILL_SPARE_Y, 0, z=Z_TXT)
    floor_text('in', 'hall_fill', f'FILL · {word}', .22, fx, 2.7, 0, z=Z_TXT, maxw=2.2)
FILL_SIGN = []                                                              # Schilder (Pfosten an der Südkante, Vorderseite zum Quergang)
# --- Bereitstellung Paletten (Großlieferungen) + Parkplatz Halle 1
rect_lines(STAGE[0] - .7, STAGE[-1] + .7, 1.45, 4.3, .08)
for i, x in enumerate(STAGE, 1):
    dashed(x - .45, STAGE_Y - .65, x + .45, STAGE_Y - .65, .05); dashed(x - .45, STAGE_Y + .65, x + .45, STAGE_Y + .65, .05)
    dashed(x - .45, STAGE_Y - .65, x - .45, STAGE_Y + .65, .05); dashed(x + .45, STAGE_Y - .65, x + .45, STAGE_Y + .65, .05)
    floor_text('in', 'paint_w', f'S{i}', .22, x, STAGE_Y - .95, 0, z=Z_TXT)
floor_text('in', 'hazard_y', 'STAGING', .3, (STAGE[0] + STAGE[-1]) / 2, 1.85, 0, maxw=2.6)
rect_lines(PARK[0], PARK[1], PARK[2], PARK[3], .08)
add('in', 'hall_mat', fquad(PARK[0] + .06, PARK[1] - .06, PARK[2] + .06, PARK[3] - .06, .0015))
floor_text('in', 'paint_w', 'PARKING', .3, (PARK[0] + PARK[1]) / 2, 1.85 + .9, 0, z=Z_TXT, maxw=2.2)
# --- Poller an den Ecken zur Nordachse (Füllplätze, Parkplatz, Bereitstellung, Dock-Vorzone) und an der Werkstatt
# (kein Poller an der Ostecke des Parkplatzes: dort fährt der Stapler vorwärts heraus und biegt zur Nordachse ab)
for i, (x, y) in enumerate(((PARK[0] - .05, 4.25), (FILLS['a'][0] + 1.4, 4.25), (DZ_X0 - .12, 4.25),
                            (DZ_X0 + .18, WS_Y1 + .15), (DZ_X0 + .18, WS_GAP_E[1] + .12), (DZ_X0 + .18, WS_GAP_E[0] - .12), (WS_X0 - .15, WS_Y1 + .15))):
    bollard('in', x, y, f'ord_{i}', rr=rd)
# --- Werkstatt: 1,8-m-Gitterwände (Stil Abladefläche) mit drei Durchgängen, Bodenbeschichtung, Arbeitsflächen, Schilder
WGH = 1.8
gfence((WS_X0, WS_Y0), (WS_X0, WS_Y1), 'wfence_w', gaps=[(WS_GAP_W[0] - WS_Y0, WS_GAP_W[1] - WS_Y0)], h=WGH)
gfence((WS_X0, WS_Y1), (WS_X1, WS_Y1), 'wfence_n', gaps=[(WS_GAP_N[0] - WS_X0, WS_GAP_N[1] - WS_X0)], h=WGH)
gfence((WS_X1, WS_Y1), (WS_X1, WS_Y0), 'wfence_e', gaps=[(WS_Y1 - WS_GAP_E[1], WS_Y1 - WS_GAP_E[0])], h=WGH)
add('in', 'hall_mat', fquad(WS_X0 + .08, WS_X1 - .08, WS_Y0 + .02, WS_Y1 - .08, .0012))           # dunkle Werkstatt-Beschichtung
for x0_, x1_ in ((-.1, 3.3), (3.6, 7.0)): rect_lines(x0_, x1_, -9.6, -7.4, .05, 'nsew') if False else None
dashed(-.1, -7.4, 3.3, -7.4, .05); dashed(3.6, -7.4, 7.0, -7.4, .05)                               # Arbeitsfläche 2,2 m vor den Werkbänken
floor_text('in', 'hazard_y', 'WORKSHOP', .42, 5.3, -8.5, pi, maxw=2.6)
floor_text('in', 'paint_w', 'WORK AREA', .18, 1.6, -8.0, pi, z=Z_TXT, maxw=1.6)
for x_, y_, rz_ in ((WS_X0 - .035, -6.0, -pi / 2), (5.0, WS_Y1 + .035, pi), (WS_X1 + .035, -8.9, pi / 2)):
    sign('in', (x_, y_, 1.25), rz_, .62, .4, 'yellow', ('WORKSHOP', 'STAFF ONLY'))
sign('in', (WS_X1 + .035, -4.95, 1.25), pi / 2, .56, .4, 'danger', ('CAUTION', 'FORKLIFTS'))
# --- Füllplatz-Schilder: Pfosten an der Südwestecke, Tafel violett, Vorderseite nach Süden (Quergang)
for k_, (fx, word, title) in FILLS.items():
    sg_ = -1 if k_ == 'w' else 1; px_, py_ = fx + sg_ * 1.18, 1.56                   # Pfosten an der Außenecke (Mitte bleibt Durchgang)
    add('in', 'steel_grey', bx(px_ - .09, px_ + .09, py_ - .09, py_ + .09, 0, .012), (.003, 1))
    add('in', 'frame_dark', bx(px_ - .03, px_ + .03, py_ - .03, py_ + .03, .012, 1.92), (.005, 1))
    sign('in', (px_ - sg_ * .34, py_ - .045, 1.62), 0, .76, .5, 'purple', ('FILL STATION', title))
    col(f'col_fillsign_{k_}', px_ - .05, px_ + .05, py_ - .05, py_ + .05, 0, 1.95)
# --- Verladebänder: Geländer 1,1 m zur Torgasse (Torgasse 2,8 m), gelb, mit Fußleiste + Pfosten
LOAD_Y1 = {1: -7.45, 2: -1.45, 3: 4.55}
def railing(p0, p1, name, h=1.1):
    p0, p1 = Vector(p0), Vector(p1); L = (p1 - p0).length; d = (p1 - p0) / L; n_ = max(1, math.ceil(L / 1.2))
    for i in range(n_ + 1):
        q = p0 + d * (L * i / n_)
        add('in', 'hazard_y', cyl(.03, h, at=(q.x, q.y, 0), seg=10), (.004, 1)); add('in', 'steel_grey', cyl(.07, .012, at=(q.x, q.y, 0), seg=10))
        for k in range(3): add('in', 'frame_dark', cyl(.009, .02, at=(q.x + .05 * math.cos(k * 2.1), q.y + .05 * math.sin(k * 2.1), .012), seg=5))
    for z_, r_ in ((h, .028), (h * .55, .022)): add('in', 'hazard_y', tube((p0.x, p0.y, z_), (p1.x, p1.y, z_), r_, 10), (.004, 1))
    nn = Vector((-d.y, d.x)) * .012
    add('in', 'hazard_k', fpoly([p0 - nn, p1 - nn, p1 + nn, p0 + nn], 0) if False else beam((p0.x, p0.y, .07), (p1.x, p1.y, .07), .025, .14), (.003, 1))
    c = (p0 + p1) / 2; colr(f'col_{name}', c.x, c.y, L + .06, .08, 0, h + .03, math.atan2(d.y, d.x))
for bay, y1 in LOAD_Y1.items(): railing((13.45, y1 + .45), (15.5, y1 + .45), f'rail_load_{bay}')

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
# Feuerwehr-Schlauchkasten (Nordwand am Ende von Gang A)
w = 'N'; hs = AISLES['A']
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
extinguisher('N', -13.88);   # rechts neben dem Sicherungskasten (spot_fusebox −14,55) extinguisher('W', -3.15); extinguisher('S', -11.6); extinguisher('E', -3.0 + .35)
w = 'W'
wadd('in', 'paint_w', w, bx(-2.0, -1.6, -.075, -.065, 2.15, 2.5), (.003, 1))        # über dem Whiteboard (Pausenwand y −2,95…−1,75, z 1,0…1,8)
plate_text('in', w, 'NO', .1, -1.8, 2.41, -.077, 'sign_red'); plate_text('in', w, 'SMOKING', .075, -1.8, 2.22, -.077, 'sign_red', .34)
wadd('in', 'sign_red', w, bx(-1.96, -1.64, -.08, -.077, 2.31, 2.33))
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

drum(13.95, 10.45, 'hall_drum_g'); drum(13.95, 9.8, 'sign_red')    # an der Schießstand-Wand (Weg zur Personentür frei)

random.seed(11)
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
# Aufteilung (Konsumgüter, 04.12.2026): Nordrand am Geländer = Automatenreihe (spot_vend_*, kommen mit dem Ausbau „Pausenecke“,
# Rücken bei y −0,62 vor der Abladefläche), Mitte = Tisch, Westwand = Protein-Kühlschrank (spot_fridge, Front nach Osten) · kurze Küchenzeile
# mit Kaffeemaschine · Wasserspender · Mülleimer/Whiteboard · Spind,
# (Pausenecke seit 04.12.2026 1,4 m tiefer: Bürowand bei y −6,0)
# Südrand an der Bürowand = Dartbahn (Scheibe an der Westwand, Abwurflinie 2,37 m davor), Katzenkorb am Ostende.
TB = Vector((-13.9, -3.6))                        # Tischmitte (lang in y; 1,5 m Luft vor den Automaten)
add('in', 'hall_carpet_b', bx(-15.2, -12.65, TB.y - .93, TB.y + .93, 0, .008), (.003, 1))
add('in', 'wood', bx(TB.x - .4, TB.x + .4, TB.y - .6, TB.y + .6, .72, .76), (.012, 2))
add('in', 'frame_dark', bx(TB.x - .36, TB.x + .36, TB.y - .56, TB.y + .56, .68, .72))
for sx in (-1, 1):
    for sy in (-1, 1):
        add('in', 'steel_grey', tube((TB.x + sx * .33, TB.y + sy * .52, 0), (TB.x + sx * .33, TB.y + sy * .52, .7), .022, 8))
        add('in', 'rubber', cyl(.026, .015, at=(TB.x + sx * .33, TB.y + sy * .52, 0), seg=8))
col('col_break_table', TB.x - .4, TB.x + .4, TB.y - .6, TB.y + .6, 0, .76)
# Tassen, Pizzakarton, Zeitung
# Tassen an den Ecken; Tischmitte frei für die Geburtstagstorte (spot_cake), Nordende für das Radio (spot_radio_break)
for (dx, dy, m) in ((-.22, -.38, 'paint_w'), (.24, .2, 'sign_red'), (.24, -.38, 'hall_drum_b')):
    add('in', m, cyl(.04, .09, at=(TB.x + dx, TB.y + dy, .76), seg=10), (.006, 1))
    add('in', m, torus(.026, .008, at=(TB.x + dx + .045, TB.y + dy, .805), seg=8, seg2=4, axis='Y'))
    add('in', 'hall_drum_g' if m == 'paint_w' else 'hall_carpet_b', cyl(.034, .002, at=(TB.x + dx, TB.y + dy, .84), seg=10))
add('in', 'paper', xf(bx(-.1, .1, -.14, .14, .76, .766), .35, (TB.x - .22, TB.y + .12, 0)), (.002, 1))   # Lieferschein am Tischrand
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
STAFF = [(-14.72, TB.y + .35, pi / 2), (-14.72, TB.y - .35, pi / 2), (-13.08, TB.y + .35, -pi / 2), (-13.08, TB.y - .35, -pi / 2)]
for (x, y, rz), m in zip(STAFF, ('hall_drum_b', 'sign_red', 'hall_drum_b', 'hall_drum_g')):
    chair(x, y, rz, m)                    # Sitzrichtung = lokale −y (zum Tisch), Lehne hinten
# Spind (Westwand)
LK0, LK1 = -3.85, -2.95                          # (vorher −4,45…−3,55; Platz für die Dartbahn)
add('in', 'hall_cab', bx(-15.94, -15.44, LK0, LK1, .08, 1.88), (.012, 2))
add('in', 'frame_dark', bx(-15.92, -15.46, LK0 + .02, LK1 - .02, 0, .08))
for i in range(2):
    y0 = LK0 + .03 + i * .435
    d = bx(-15.445, -15.43, y0, y0 + .41, .12, 1.84); add('in', 'hall_drum_g', d, (.004, 1))
    for k in range(4): add('in', 'frame_dark', bx(-15.432, -15.426, y0 + .1, y0 + .31, 1.62 + k * .04, 1.64 + k * .04))
    for k in range(3): add('in', 'frame_dark', bx(-15.432, -15.426, y0 + .1, y0 + .31, .22 + k * .04, .24 + k * .04))
    add('in', 'chrome', bx(-15.43, -15.4, y0 + .33, y0 + .36, .95, 1.15), (.004, 1))
    add('in', 'paint_w', bx(-15.43, -15.427, y0 + .12, y0 + .29, 1.45, 1.52))
add('in', 'sign_y', dome(.15, at=(-15.7, LK0 + .65, 1.88), seg=12, rings=4, h=.13), (.004, 1))
add('in', 'sign_y', cyl(.18, .015, at=(-15.7, LK0 + .65, 1.88), seg=12))
col('col_locker', -15.94, -15.42, LK0, LK1, 0, 1.88)
# Küchenzeile: Unterschrank mit Kühlschrank, Arbeitsplatte, Kaffeemaschine, Mikrowelle, Tassen
KC0, KC1 = -1.62, -1.25                          # (vorher −1,55…−0,55; Nordende jetzt Protein-Kühlschrank spot_fridge, Mikrowelle entfällt)
add('in', 'hall_panel', bx(-15.94, -15.42, KC0, KC1, .08, .88), (.01, 2))
add('in', 'frame_dark', bx(-15.92, -15.44, KC0 + .02, KC1 - .02, 0, .08))
add('in', 'hall_panel', bx(-15.425, -15.41, KC0 + .03, KC1 - .03, .1, .86), (.004, 1))   # eine Schranktür
add('in', 'chrome', bx(-15.41, -15.39, KC1 - .09, KC1 - .06, .62, .82))
for k in range(3): add('in', 'frame_dark', bx(-15.413, -15.408, KC0 + .08, KC0 + .22, .2 + k * .03, .21 + k * .03))   # Lüftungsschlitze
add('in', 'wood_d', bx(-15.94, -15.38, KC0 - .02, KC1 + .02, .88, .92), (.008, 1))
# Kaffeemaschine: eigenes Modell p_coffee (consume.glb) auf spot_coffee (Mitte der Arbeitsplatte)
add('in', 'paint_w', cyl(.05, .22, at=(-15.86, KC0 + .07, .92), seg=12))   # Küchenrolle hinter der Maschine
col('col_kitchen', -15.94, -15.38, KC0 - .02, KC1 + .02, 0, .92)
sign('in', (-15.92, -1.0, 2.12), pi / 2, .9, .2, 'white', ('BREAK AREA',))   # über dem Kühlschrank
# Mülleimer
add('in', 'steel_grey', cyl(.19, .62, at=(-15.62, -2.32, 0), seg=14, r2=.21), (.01, 1))
add('in', 'frame_dark', cyl(.22, .04, at=(-15.62, -2.32, .62), seg=14), (.006, 1))
col('col_bin_break', -15.84, -15.4, -2.54, -2.1, 0, .66)
# Dartbahn: Abwurflinie (Oche) auf dem Boden, 2,37 m vor der Scheibenfläche (Scheibe p_dartboard an der Westwand, Fläche bei x ≈ −15,88)
DART_Y, OCHE_X = -5.35, -15.88 + 2.37
add('in', 'hazard_y', bx(OCHE_X - .025, OCHE_X + .025, DART_Y - .3, DART_Y + .3, 0, .004))
add('in', 'paint_w', bx(OCHE_X + .03, OCHE_X + .2, DART_Y + .2, DART_Y + .28, 0, .003))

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
            yb = side * 9.3; zb = zr(9.3) - .45 / math.cos(ROOF_A)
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
                         [2, 4, 6, 8, 10], D=-rn(side)))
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
for a, ax in AISLES.items(): fixture(ax, RK_YC, 5.0, 'y', 2.4)                    # je Gang eine Lichtband-Leuchte
LIGHTS.append(('light_racks', (AISLES['B'], RK_YC, 4.9), '#fff1d6', 600, 'point', None))
fixture(12.4, 0.0, 6.0, 'y'); LIGHTS.append(('light_pack', (12.4, 0.0, 5.9), '#ffe2a8', 800, 'point', None))
fixture(RANGE_X, 9.3, 3.6, 'x', 3.0); LIGHTS.append(('light_range', (RANGE_X, 9.3, 3.5), '#fff6e8', 400, 'point', None))
# Gang zur Hoftür (Leon 03.12.2026: „Lampe umsetzen“, war bei neuem Spiel zu dunkel): Feuchtraum-Langfeldleuchte mit Schutzkorb,
# an Gewindestangen von der Pfette abgehängt, schräg über dem Knick zwischen Bauzaun Tor 3 und Schießstand-Ecke (lokal entlang x gebaut, dann gedreht)
def cage_batten(cx, cy, z, rz, ln=1.5, grp='in'):
    P = lambda b, m, bev=None: add(grp, m, xf(b, rz, (cx, cy, 0)), bev)
    hl, hw = ln / 2, .085
    P(bx(-hl, hl, -hw, hw, z + .05, z + .13), 'hall_frame', (.02, 2))                         # Wanne (Gehäuse), oben gerundet
    P(bx(-hl + .02, hl - .02, -hw + .012, hw - .012, z + .13, z + .145), 'hall_frame', (.006, 1))   # Deckelsicke
    for k in (-1, 1):                                                                          # Endkappen mit Schraubverschluss
        P(bx(k * hl - .025, k * hl + .025, -hw - .008, hw + .008, z + .035, z + .14), 'frame_dark', (.008, 1))
        P(cyl(.012, .02, at=(k * (hl + .02), 0, z + .085), seg=8, axis='X'), 'steel_grey')
    for k in (-1, 1):                                                                          # Reflektorflanken (Blech, schräg)
        P(beam((-hl + .04, k * .07, z + .045), (hl - .04, k * .07, z + .045), .008, .07, up=(0, -k * .45, 1)), 'steel_grey', (.002, 1))
    P(bx(-hl + .05, hl - .05, -.045, .045, z + .02, z + .05), 'light_warm')                    # opale Abdeckung (leuchtet)
    for k in range(7):                                                                         # Spannklammern
        x = -hl + .12 + k * (ln - .24) / 6
        P(bx(x - .012, x + .012, -hw - .01, hw + .01, z + .025, z + .06), 'steel_grey', (.003, 1))
    # Schutzkorb: Längsstäbe + Bügel
    for yy, zz in ((-.07, z - .005), (0, z - .03), (.07, z - .005)):
        P(tube((-hl + .05, yy, zz), (hl - .05, yy, zz), .004, 4), 'frame_dark')
    for k in range(9):
        x = -hl + .06 + k * (ln - .12) / 8
        for (y0, z0), (y1, z1) in (((-.08, z + .05), (-.07, z - .005)), ((-.07, z - .005), (0, z - .03)), ((0, z - .03), (.07, z - .005)), ((.07, z - .005), (.08, z + .05))):
            P(tube((x, y0, z0), (x, y1, z1), .0035, 4, caps=False), 'frame_dark')
    # Abhängung: Gewindestangen zur Pfette, Klemmen, Kabel mit Durchhang, Abzweigdose oben
    top = zr(cy) + .16
    for k in (-1, 1):
        x = k * (hl - .22)
        P(tube((x, 0, z + .145), (x, 0, top), .005, 6), 'steel_grey')
        P(bx(x - .03, x + .03, -.035, .035, z + .145, z + .17), 'frame_dark', (.004, 1))
        P(cyl(.014, .03, at=(x, 0, z + .17), seg=6), 'steel_grey')
        P(bx(x - .05, x + .05, -.06, .06, top - .05, top - .02), 'steel_grey', (.004, 1))
    xs = -(hl - .22) - .12
    P(tube((xs, .03, z + .14), (xs - .05, .03, (z + top) / 2), .006, 5), 'rubber')
    P(tube((xs - .05, .03, (z + top) / 2), (xs, .03, top - .12), .006, 5), 'rubber')
    P(bx(xs - .06, xs + .06, -.03, .09, top - .14, top - .05), 'hall_frame', (.006, 1))
DAX, DAY, DAZ = 14.25, 8.0, 3.15
cage_batten(DAX, DAY, DAZ, math.radians(38), 1.5)
LIGHTS.append(('light_door_aisle', (DAX, DAY, DAZ - .08), '#fff1d6', 450, 'point', None))
LIGHTS.append(('light_office', (-13.6, -8.0, 2.6), '#ffd99a', 480, 'point', None))
LIGHTS.append(('light_office_2', (-14.3, -9.9, 2.62), '#ffd99a', 330, 'point', None))   # zweite Bürolampe (Tresor, Geheimtür)
LIGHTS.append(('light_door_yard', (16.95, (PD0 + PD1) / 2, PDH + .3), '#ffd9a0', 160, 'point', None))      # Außenleuchte Personentür
LIGHTS.append(('light_door_lot', ((LD0 + LD1) / 2, -11.95, LDH + .3), '#ffd9a0', 160, 'point', None))        # Außenleuchte Grundstückstür
LIGHTS.append(('light_pad', (-15.3, PC.y, 5.75), '#fff1d6', 1500, 'spot', (PC.x, PC.y, 0)))

# ---------------------------------------------------------------- Hof als Hinterhof: rissiger Asphalt, Sichtschutzzäune, Schiebetor, Bäume …
log('Hof')
G = 'yard'
LANE_X0, LANE_X1 = 17.5, 76.0                         # Lkw fahren vom Stellplatz (x 21,2) 48 m nach +x – dieser Streifen bleibt frei
LANES = [(yc - 1.58, yc + 1.58) for yc in DOORS_Y]    # Spiegel ±1,44 m
YG = 8.35                                             # Torpfosten der Hofeinfahrt bei y = ±8,35 (Öffnung 16,5 m)
rh = random.Random(31)
def lane_hit(x, y, m=0.0): return LANE_X0 - m < x < LANE_X1 + m and any(a - m < y < b + m for a, b in LANES)

# --- Pflanzen-Bausteine
def ico(r, at, sub=2, seed=0, jit=.14, sz=1.0, sx=1.0):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r); rr = random.Random(seed)
    for v in bm.verts:
        v.co *= 1 + rr.uniform(-jit, jit); v.co.z *= sz; v.co.x *= sx
        if v.co.z < -r * .55 * sz: v.co.z = -r * .55 * sz + (v.co.z + r * .55 * sz) * .3      # unten abgeflacht
    bmesh.ops.translate(bm, vec=Vector(at), verts=bm.verts); return bm
LEAF = ('hall_leaf_a', 'hall_leaf_b', 'hall_leaf_a', 'hall_leaf_c')
def tuft(grp, x, y, s, seed, mat=None, z=0.0):
    rr = random.Random(seed); bm = bmesh.new()
    for i in range(rr.randint(4, 7)):
        a = rr.uniform(0, 2 * pi); l = s * rr.uniform(.55, 1.15); lean = rr.uniform(.15, .6); w = s * rr.uniform(.07, .14)
        c = Vector((x + rr.uniform(-.25, .25) * s, y + rr.uniform(-.25, .25) * s, z)); d = Vector((math.cos(a), math.sin(a), 0)); n = Vector((-d.y, d.x, 0))
        tip = c + d * lean * l + Vector((0, 0, l))
        v = [bm.verts.new(c - n * w), bm.verts.new(c + n * w), bm.verts.new(tip)]; bm.faces.new(v)
        v = [bm.verts.new(c - n * w), bm.verts.new(c + n * w), bm.verts.new(tip)]; bm.faces.new(v[::-1])
    add(grp, mat or rr.choice(('hall_weed', 'hall_weed', 'hall_leaf_b', 'hall_leaf_c')), bm)
def bush(grp, x, y, r, seed, z=0.0):
    rr = random.Random(seed)
    for k in range(rr.randint(2, 3)):
        a = rr.uniform(0, 2 * pi); rk = r * rr.uniform(.6, .9)
        add(grp, rr.choice(LEAF), ico(rk, (x + math.cos(a) * r * .45, y + math.sin(a) * r * .45, z + rk * .45), 2, rr.randint(0, 9999), .16, .75))
    for k in range(rr.randint(2, 4)): tuft(grp, x + rr.uniform(-r, r), y + rr.uniform(-r, r), .25, rr.randint(0, 9999), z=z)
def tree(grp, x, y, h, r, seed, kind='leaf', name=None, colh=2.2):
    rr = random.Random(seed)
    if kind == 'pine':
        add(grp, 'hall_bark', cyl(.14, h * .4, at=(x, y, 0), seg=7, r2=.08))
        n = 4
        for i in range(n):
            z0 = h * (.18 + .19 * i); rk = r * (1 - i / (n + .4)); c = cyl(rk, h * (.36 - .03 * i), at=(x + rr.uniform(-.06, .06), y + rr.uniform(-.06, .06), z0), seg=9, r2=.03)
            jitter(c, .06 * rk, seed=rr.randint(0, 999)); add(grp, 'hall_pine' if i % 2 == 0 else 'hall_leaf_a', c)
    elif kind == 'poplar':
        add(grp, 'hall_bark', cyl(.13, h * .45, at=(x, y, 0), seg=7, r2=.08))
        for i, (zf, rf) in enumerate(((.42, .9), (.62, .8), (.8, .55))):
            add(grp, LEAF[(seed + i) % 4], ico(r * rf, (x + rr.uniform(-.1, .1), y + rr.uniform(-.1, .1), h * zf), 2, rr.randint(0, 9999), .12, 1.6))
    else:
        dx1, dy1 = rr.uniform(-.25, .25), rr.uniform(-.25, .25); dx2, dy2 = dx1 + rr.uniform(-.3, .3), dy1 + rr.uniform(-.3, .3)
        P0, P1, P2 = Vector((x, y, 0)), Vector((x + dx1, y + dy1, h * .3)), Vector((x + dx2, y + dy2, h * .55))
        add(grp, 'hall_bark', tube(P0 - Vector((0, 0, .05)), P1, .2, 8)); add(grp, 'hall_bark', tube(P1, P2, .14, 7))
        add(grp, 'hall_bark', cyl(.27, .12, at=(x, y, -.02), seg=8, r2=.18))
        crowns = [(P2 + Vector((0, 0, h * .18)), r)]
        for k in range(rr.randint(2, 3)):
            a = rr.uniform(0, 2 * pi) + k * 2.2; crowns.append((P2 + Vector((math.cos(a) * r * .62, math.sin(a) * r * .62, h * rr.uniform(.02, .2))), r * rr.uniform(.55, .72)))
        for k, (c, rk) in enumerate(crowns):
            if k: add(grp, 'hall_bark', tube(P1.lerp(P2, .7), c - (c - P2).normalized() * rk * .6, .06, 5))
            add(grp, LEAF[(seed + k) % 4], ico(rk, c, 2, rr.randint(0, 9999), .15, .82))
    if name: col(f'col_tree_{name}', x - .22, x + .22, y - .22, y + .22, 0, colh)
def planter(grp, x, y, sx, sy, seed, name, kind='bush'):
    add(grp, 'concrete', bx(x - sx / 2, x + sx / 2, y - sy / 2, y + sy / 2, 0, .55), (.03, 2))
    add(grp, 'hall_soil', bx(x - sx / 2 + .07, x + sx / 2 - .07, y - sy / 2 + .07, y + sy / 2 - .07, .55, .56))
    rr = random.Random(seed)
    for _ in range(3): add(grp, 'hall_rust', bx(x - sx / 2 - .002, x - sx / 2, y + rr.uniform(-sy / 3, sy / 3), y + rr.uniform(-sy / 3, sy / 3) + .1, rr.uniform(.05, .2), rr.uniform(.3, .5)))
    if kind == 'tree': tree(grp, x, y, 4.2, 1.2, seed, 'leaf')
    else: bush(grp, x, y, min(sx, sy) * .45, seed, z=.5)
    for _ in range(3): tuft(grp, x + rr.uniform(-sx / 3, sx / 3), y + rr.uniform(-sy / 3, sy / 3), .25, rr.randint(0, 999), z=.56)
    col(f'col_planter_{name}', x - sx / 2, x + sx / 2, y - sy / 2, y + sy / 2, 0, .6)

# --- Boden: Betonrampe, rissiger Asphalt (Flicken, Risse mit Unkraut, Pfützen, Ölflecken)
add(G, 'concrete_d', grid_bm(16.36, 19.0, -20, 20, 0, 1.0))
add(G, 'asphalt', grid_bm(19.0, 42.0, -20, 20, 0, 1.0))
add(G, 'asphalt', grid_bm(42.0, 44.0, -YG, YG, 0, 1.0))
for i in range(9):
    x0, y0 = rh.uniform(20, 38), rh.uniform(-18, 16); w, l = rh.uniform(1.2, 3.5), rh.uniform(1.0, 2.6)
    add(G, 'hall_asph_p', xf(fquad(-w / 2, w / 2, -l / 2, l / 2, .0012), rh.uniform(-.2, .2), (x0, y0, 0)))
for i in range(30):
    x0, y0 = rh.uniform(19.5, 41.5), rh.uniform(-19.5, 19.5); a = rh.uniform(0, 2 * pi)
    rr = random.Random(100 + i); pts = [Vector((x0, y0))]
    for k in range(rr.randint(4, 10)):
        a += rr.uniform(-.7, .7); pts.append(pts[-1] + Vector((math.cos(a), math.sin(a))) * rr.uniform(.35, .9))
        if rr.random() < .25:
            b = a + rr.choice((-1, 1)) * rr.uniform(.6, 1.2); strip(G, 'hall_crack', pts[-1], pts[-1] + Vector((math.cos(b), math.sin(b))) * rr.uniform(.3, .7), .022, .0016)
    for k, (p, q) in enumerate(zip(pts, pts[1:])): strip(G, 'hall_crack', p, q, .055 - .03 * k / len(pts), .0016)
    for p in pts[1:]:
        if rr.random() < .35 and not lane_hit(p.x, p.y, .3): tuft(G, p.x, p.y, rr.uniform(.12, .28), rr.randint(0, 1 << 20))
# Unkraut an Wand- und Zaunfüßen, in der Fuge Rampe/Asphalt
for i in range(70):
    side = rh.random()
    if side < .3: x, y = rh.uniform(16.45, 16.6), rh.uniform(-11.2, 11.2)
    elif side < .5: x, y = rh.uniform(18.95, 19.05), rh.uniform(-19.8, 19.8)
    elif side < .75: x, y = rh.uniform(16.6, 41.6), rh.choice((rh.uniform(19.55, 19.85), rh.uniform(-19.85, -19.55)))
    else: x, y = rh.uniform(41.55, 41.85), rh.choice((rh.uniform(YG + .5, 19.8), rh.uniform(-19.8, -YG - .5)))
    if (16.3 < x < 17.1 and any(abs(y - yc) < 2.3 for yc in DOORS_Y)) or lane_hit(x, y, .3): continue
    tuft(G, x, y, rh.uniform(.15, .35), rh.randint(0, 1 << 20))
# Pfützen (glänzend) und Ölflecken
for i, (x, y, r, sy_) in enumerate(((23.4, -3.1, 1.1, .5), (31.0, 2.6, 1.6, .45), (36.5, -4.4, .8, .7), (27.5, 9.8, 1.3, .5), (20.4, -11.2, .9, .6),
                                    (38.8, 11.0, 1.0, .5), (33.0, -16.0, .7, .8), (40.6, 3.4, .9, .4), (25.2, 3.3, .55, .8), (29.6, -9.3, .9, .5))):
    blob(G, 'hall_puddle', x, y, r, .003, 300 + i, n=14, k=.22, sy=sy_, rot=rh.uniform(0, pi))
for yc in DOORS_Y:
    for dx in (1.6, 5.4):
        blob(G, 'hall_oil', 21.2 + dx, yc + rh.uniform(-.4, .4), rh.uniform(.22, .42), .0035, rh.randint(0, 9999), n=12, k=.34, sy=rh.uniform(.5, .9))
for i in range(5): blob(G, 'hall_oil', rh.uniform(20, 41), rh.uniform(-19, 19), rh.uniform(.15, .35), .0035, rh.randint(0, 9999), n=10, k=.3)
# alte Markierungen (verblasst, teils weg)
for y in (-9.0, -3.0, 3.0, 9.0):
    x = 19.4
    while x < 27.5:
        e = min(x + rh.uniform(.6, 1.8), 27.5); add(G, 'paint_w', fquad(x, e, y - .06, y + .06, .002)); x = e + rh.uniform(.05, .5)
for n, yc in enumerate(DOORS_Y, 1):
    add(G, 'paint_w', xf(text_bm(str(n), 1.3), -pi / 2, (26.4, yc, .0025)))
    add(G, 'hazard_y', fquad(19.3, 19.45, yc - 2.4, yc + 2.4, .002))
add(G, 'hazard_y', fquad(18.94, 19.06, -20, 20, .002))
for y in (-2.0, 2.0): add(G, 'paint_w', xf(fpoly([(-.6, -.11), (.12, -.11), (.12, -.3), (.6, 0), (.12, .3), (.12, .11), (-.6, .11)], .002), 0, (35.0, y, 0)))

# --- Zäune: Stahlpfosten + Maschendraht, dunkle Sichtschutzplane, teils Wellblech; oben Stacheldraht bzw. NATO-Draht
TIN = ('tin_red', 'hall_tin_b', 'hall_tin_g', 'hall_tin_c', 'hall_tin_k', 'hall_rust', 'tin_red', 'hall_tin_k')
FH_ = 2.15
def chainlink(W, u0, u1, z0, z1, v=0.0):
    """Maschendraht als diagonales Drahtgitter (W(u, v, z) → Welt)."""
    st = .17; c = u0 - (z1 - z0)
    while c < u1:
        for sgn in (1, -1):
            # Linie u = c + (z - z0) (sgn = 1) bzw. u = c + (z1 - z) … geclippt
            pts = []
            for t in [i / 8 for i in range(9)]:
                z = z0 + (z1 - z0) * t; u = (c + (z - z0)) if sgn > 0 else (c + (z1 - z))
                if u0 <= u <= u1: pts.append(W(u, v, z))
            if len(pts) >= 2: add(G, 'hall_mesh', tube(pts[0], pts[-1], .0045, 3, caps=False))
        c += st
def yfence(p0, p1, kind, name, out, razor=False, torn=(), barbs=True, nofoot=()):
    p0, p1 = Vector((p0[0], p0[1], 0)), Vector((p1[0], p1[1], 0)); L = (p1 - p0).length; d = (p1 - p0) / L; nrm = Vector((-d.y, d.x, 0)); rz = math.atan2(d.y, d.x)
    if nrm.to_2d().dot(Vector(out)) < 0: nrm = -nrm                     # nrm zeigt nach außen (weg vom Hof)
    def W(u, v, z): return Vector((p0.x + d.x * u + nrm.x * v, p0.y + d.y * u + nrm.y * v, z))
    m = max(1, math.ceil(L / 2.5)); us = [L * i / m for i in range(m + 1)]
    for i, u in enumerate(us):
        c = W(u, 0, 0)
        add(G, 'hall_post', cyl(.038, FH_ + .12, at=(c.x, c.y, 0), seg=8))
        if i not in nofoot and i - len(us) not in nofoot: add(G, 'concrete_d', cyl(.14, .07, at=(c.x, c.y, -.02), seg=8))   # nofoot: Pfosten am Torpfeiler
        add(G, 'frame_dark', dome(.044, at=(c.x, c.y, FH_ + .12), seg=8, rings=2, h=.03))
        if barbs and not razor: add(G, 'hall_post', beam(W(u, 0, FH_ + .05), W(u, .3, FH_ + .38), .03, .03, up=(0, 0, 1)))
    add(G, 'hall_post', tube(W(0, 0, FH_), W(L, 0, FH_), .022, 6, caps=False))
    add(G, 'hall_post', tube(W(0, 0, .12), W(L, 0, .12), .006, 4, caps=False))
    if kind == 'tarp':
        segs_ = [(0, L)]
        for ta, tb in torn: segs_ = [s for a, b in segs_ for s in ((a, min(b, ta)), (max(a, tb), b)) if s[1] - s[0] > .05]
        for a, b in segs_:
            n = max(2, int((b - a) / .42)); us_ = [a + (b - a) * i / n for i in range(n + 1)]
            for side, off in ((1, -.035), (-1, -.04)):
                bm = bmesh.new(); rows = []
                for u in us_:
                    frac = (u % 2.5) / 2.5; sag = .06 * math.sin(pi * frac); wv = .018 * math.sin(u * 5.3) + .01 * math.sin(u * 13.1)
                    rows.append([bm.verts.new(W(u, off + wv, z)) for z in (.1, .9, 1.6, FH_ - .05 - sag)])
                for r0, r1 in zip(rows, rows[1:]):
                    for k in range(3):
                        q = (r0[k], r1[k], r1[k + 1], r0[k + 1]); bm.faces.new(q if side > 0 else q[::-1])
                for f in bm.faces:
                    f.normal_update()
                    if f.normal.to_2d().dot(nrm.to_2d()) * side > 0: f.normal_flip()
                add(G, 'hall_tarp_k', bm)
            u = a + .25
            while u < b - .1:
                add(G, 'steel_grey', tube(W(u, -.05, FH_ - .1), W(u, -.03, FH_ - .1), .012, 6))
                add(G, 'hazard_k', tube(W(u, -.045, FH_ - .1), W(u, .02, FH_ + .005), .005, 4)); u += .5
        for ta, tb in torn:                                                   # aufgerissen: Lappen hängt herab, Draht sichtbar
            chainlink(W, ta, tb, .12, FH_)
            bm = bmesh.new(); v = [bm.verts.new(W(ta + .05, -.05, FH_ - .1)), bm.verts.new(W(ta + .05, -.12, .7)), bm.verts.new(W(ta + (tb - ta) * .6, -.07, 1.3))]
            bm.faces.new(v); v2 = [bm.verts.new(p.co + nrm * .004) for p in v]; bm.faces.new(v2[::-1]); add(G, 'hall_tarp_k', bm)
    elif kind == 'mesh':
        chainlink(W, 0, L, .12, FH_)
    elif kind == 'tin':
        u = -.04; k = rh.randint(0, 7)
        while u < L - .05:
            w = min(rh.uniform(.85, 1.05), L + .04 - u); ztop = FH_ + rh.uniform(-.08, .1); dv = rh.uniform(-.012, .012); m = TIN[k % len(TIN)]; k += 1
            for sgn in (1, -1):
                add(G, m, sheet(lambda s, t, n_, sgn=sgn, dv=dv: W(s, -.06 + dv + sgn * .003 + n_ * .9, t), u, u + w, .03, ztop, (), .2, .028, (), D=nrm * sgn))
            add(G, 'chrome', cyl(.011, .012, at=tuple(W(u + .08, -.09 + dv, 1.75)), seg=5))
            add(G, 'chrome', cyl(.011, .012, at=tuple(W(u + w - .08, -.09 + dv, .4)), seg=5))
            if rh.random() < .5:                                               # Roststreifen
                for _ in range(rh.randint(1, 3)):
                    s_ = rh.uniform(u + .1, u + w - .1); add(G, 'hall_rust', beam(W(s_, -.094 + dv, rh.uniform(1.0, 1.9)), W(s_, -.094 + dv, rh.uniform(.1, .6)), .002, rh.uniform(.03, .08), up=tuple(-nrm)))
            u += w - .07
        for zz in (.4, 1.75): add(G, 'hall_post', beam(W(0, -.11, zz), W(L, -.11, zz), .04, .06, up=(0, 0, 1)))
    if razor:                                                                 # NATO-Draht als Spirale über dem Zaun
        turns = int(L / .28); pts = []
        for i in range(turns * 6 + 1):
            a = i / 6 * 2 * pi; u = i / 6 * .28
            pts.append(W(u, .05 + math.cos(a) * .2, FH_ + .32 + math.sin(a) * .2))
        for a_, b_ in zip(pts, pts[1:]): add(G, 'hall_mesh', tube(a_, b_, .005, 3, caps=False))
        for u in us: add(G, 'hall_post', beam(W(u, 0, FH_ + .05), W(u, .05, FH_ + .5), .025, .025, up=(0, 0, 1)))
    elif barbs:
        for k, (vv, zz) in enumerate(((.15, FH_ + .21), (.3, FH_ + .37))):
            add(G, 'hall_mesh', tube(W(0, vv, zz), W(L, vv, zz), .004, 3, caps=False))
            u = .2 + k * .2
            while u < L:
                q = W(u, vv, zz); add(G, 'hall_mesh', beam(q - d * .03 + Vector((0, 0, .02)), q + d * .03 - Vector((0, 0, .02)), .006, .006)); u += .65
    c = W(L / 2, 0, 0); colr(f'col_yfence_{name}', c.x, c.y, L + .1, .2, 0, 2.6, rz)
    return W
yfence((16.4, 11.4), (16.4, 20.0), 'tin', 'nw', (-1, 0))
yfence((16.4, 20.0), (29.9, 20.0), 'tin', 'n1', (0, 1))
yfence((29.9, 20.0), (42.0, 20.0), 'tarp', 'n2', (0, 1), torn=((4.2, 5.4),))
yfence((42.0, 20.0), (42.0, YG + 2.6), 'tarp', 'ne', (1, 0), razor=True, torn=((7.0, 8.0),))
yfence((42.0, YG + 2.6), (42.0, YG + .12), 'mesh', 'ne_g', (1, 0), razor=True)
yfence((42.0, -YG - .12), (42.0, -YG - 2.6), 'mesh', 'se_g', (1, 0), razor=True)
yfence((42.0, -YG - 2.6), (42.0, -20.0), 'tarp', 'se', (1, 0), razor=True)
# Zaun s2 mit Lücke für den Hinterhofladen (shop.glb, x 32,4…37,4): Zaunfeld dort als Teil `fence_shop` (Spiel blendet es beim Kauf aus).
# Zufallsfolge wie beim früheren Einzelaufruf (Probelauf in eine Wegwerf-Gruppe), damit die übrige Hof-Deko unverändert bleibt.
_rs0 = rh.getstate(); _G0 = G; G = '_s2probe'; _nc = len(COLS)
yfence((42.0, -20.0), (28.1, -20.0), 'tin', 's2', (0, -1))
_rs1 = rh.getstate(); del COLS[_nc:]
for _k in [k for k in ACC if k[0] == '_s2probe']: ACC.pop(_k).free()
G = _G0; rh.setstate(_rs0)
SHOP_GAP = (32.4, 37.4)
yfence((42.0, -20.0), (SHOP_GAP[1], -20.0), 'tin', 's2', (0, -1))
yfence((SHOP_GAP[0], -20.0), (28.1, -20.0), 'tin', 's2b', (0, -1))
G = 'fence_shop'; _nc = len(COLS)
yfence((SHOP_GAP[1], -20.0), (SHOP_GAP[0], -20.0), 'tin', 'shop', (0, -1))
FENCE_SHOP_COL = COLS[_nc:]; del COLS[_nc:]
G = _G0; rh.setstate(_rs1)
yfence((28.1, -20.0), (16.4, -20.0), 'tarp', 's1', (0, -1), torn=((3.0, 3.9),))
# Zaun sw mit Lücke für das Tor zum Grundstück Süd (estate.glb, Öffnung y −18,4…−13,2, Klinkerpfeiler y −18,84…−18,40 / −13,20…−12,76):
# Zaun endet 4,5 cm vor den Pfeilern (Endpfosten ohne Betonfuß); Zufallsfolge wie beim früheren Einzelaufruf (Probelauf wie bei s2)
GP_S, GP_N = -18.84, -12.76                                                    # Außenkanten der Torpfeiler (b_estate.py: GY0 − .44, GY1 + .44)
_rs0 = rh.getstate(); _G0 = G; G = '_swprobe'; _nc = len(COLS)
yfence((16.4, -20.0), (16.4, -11.4), 'tin', 'sw', (-1, 0))
_rs1 = rh.getstate(); del COLS[_nc:]
for _k in [k for k in ACC if k[0] == '_swprobe']: ACC.pop(_k).free()
G = _G0; rh.setstate(_rs0)
yfence((16.4, -20.0), (16.4, GP_S - .045), 'tin', 'sw', (-1, 0), nofoot=(-1,))
yfence((16.4, GP_N + .045), (16.4, -11.4), 'tin', 'sw2', (-1, 0), nofoot=(0,))
rh.setstate(_rs1)
# Hofeinfahrt: Torpfosten, Schiebetor (beide Flügel offen hinter dem Zaun geparkt), Kette mit Schloss, Schilder
for sg in (1, -1):
    py = sg * YG
    add(G, 'frame_dark', bx(41.9, 42.1, py - .1, py + .1, 0, 2.55), (.012, 2))
    add(G, 'frame_dark', bx(41.86, 42.14, py - .14, py + .14, 2.55, 2.58), (.006, 1))
    add(G, 'concrete_d', bx(41.75, 42.25, py - .25, py + .25, -.02, .06), (.02, 1))
    for z0, z1, m in ((0, .3, 'hazard_y'), (.3, .6, 'hazard_k'), (.6, .9, 'hazard_y'), (.9, 1.2, 'hazard_k')):
        add(G, m, bx(41.895, 42.105, py - .105, py + .105, z0 + .06, z1 + .06))
    chips_box(G, rh, 42.0, py, .105, .105, .06, 2.4, 8)
    col(f'col_gatepost_{"ns"[sg < 0]}', 41.88, 42.12, py - .12, py + .12, 0, 2.6)
    # Torflügel (Stabgitter mit Spitzen, Laufschiene, Rollen) – geparkt außen vor dem Zaun
    y0, y1 = sg * (YG + .25), sg * (YG + 8.3); ya, yb = min(y0, y1), max(y0, y1); X = 42.4
    for zz in (.12, 2.0): add(G, 'frame_dark', bx(X - .03, X + .03, ya, yb, zz, zz + .07), (.008, 1))
    for yy in (ya, yb): add(G, 'frame_dark', bx(X - .035, X + .035, yy - .035, yy + .035, .1, 2.1), (.008, 1))
    yy = ya + .14
    while yy < yb - .07:
        add(G, 'frame_dark', bx(X - .011, X + .011, yy - .011, yy + .011, .19, 2.16))
        add(G, 'frame_dark', xf(cyl(.022, .09, at=(0, 0, 0), seg=4, r2=.001), pi / 4, (X, yy, 2.16))); yy += .17
    add(G, 'frame_dark', beam((X, ya + .1, .2), (X, yb - .1, 2.0), .02, .05, up=(1, 0, 0)))
    add(G, 'steel_grey', bx(X - .05, X + .05, ya - .4, yb + .4, 0, .04), (.006, 1))
    for yy in (ya + .5, yb - .5): add(G, 'tire', cyl(.07, .05, at=(X, yy, .04 + .07), seg=10, axis='X'))
    add(G, 'hazard_y', bx(X - .04, X + .04, yb - .5 if sg > 0 else ya + .3, yb - .3 if sg > 0 else ya + .5, .9, 1.25))
# Kette mit Vorhängeschloss am Nordpfosten (herabhängend)
cpts = [Vector((41.85, YG + .12, 1.15)) + Vector((0, .05 * i, -.42 * math.sin(pi * i / 14))) for i in range(15)]
for i, p in enumerate(cpts):
    add(G, 'steel_grey', torus(.035, .009, at=tuple(p), seg=6, seg2=3, axis='X' if i % 2 else 'Z'))
pl = cpts[-1] + Vector((0, 0, -.08)); add(G, 'brass', bx(pl.x - .03, pl.x + .03, pl.y - .045, pl.y + .045, pl.z - .09, pl.z), (.008, 1))
add(G, 'chrome', torus(.03, .007, at=(pl.x, pl.y, pl.z + .02), seg=8, seg2=3, axis='X'))
for i, p in enumerate(cpts[:4]): add(G, 'steel_grey', torus(.035, .009, at=(41.85, YG + .25 + .06 * i, 1.15 - .55 * i / 4), seg=6, seg2=3, axis='Z' if i % 2 else 'X'))
sign(G, (42.13, YG, 1.75), pi / 2, .5, .36, 'red', ('PRIVATE', 'NO TRESPASSING'))
sign(G, (42.13, -YG, 1.75), pi / 2, .46, .36, 'yellow', ('BEWARE', 'OF DOG'))
sign(G, (41.87, -YG, 1.75), -pi / 2, .44, .3, 'white', ('CCTV', 'IN OPERATION'))
# unsichtbare Sperre in der Einfahrt (Lkw sind kinematisch und fahren hindurch; der Spieler bleibt im Hof)
col('col_gate_line', 41.9, 42.1, -YG + .1, YG - .1, 0, 2.6)
# Kamera am Südpfosten
CG = Vector((41.95, -YG + .1, 2.7))
add(G, 'hall_frame', tube((42.0, -YG, 2.58), CG, .02, 6))
add(G, 'paint_w', beam(CG + Vector((.05, .02, -.02)), CG + Vector((-.25, .2, -.12)), .12, .12, up=(0, 0, 1)), (.012, 1))
add(G, 'lens', tube(CG + Vector((-.25, .2, -.12)), CG + Vector((-.27, .215, -.13)), .04, 10))

# --- Container (Bestand), Schuttmulde, Paletten, alter Transporter, Bürocontainer, Feuertonne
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
    door = bx(x1 - .08, x1 - .02, y0 + .1, y1 - .1, z0 + .12, z0 + Hc - .14)
    recess(door, (1, 0, 0), .12, .02); add(G, m, door, (.006, 1))
    add(G, 'frame_dark', bx(x1 - .02, x1, cyy - .01, cyy + .01, z0 + .12, z0 + Hc - .14))
    for yy in (y0 + .45, cyy - .3, cyy + .3, y1 - .45):
        add(G, 'steel_grey', tube((x1 + .03, yy, z0 + .15), (x1 + .03, yy, z0 + Hc - .17), .022, 6))
    rr = random.Random(name)
    for _ in range(5):                                                       # Rostflecken an der Südseite
        s_ = rr.uniform(x0 + .3, x1 - .6); add(G, 'hall_rust', bx(s_, s_ + rr.uniform(.2, .6), y0 - .07, y0 - .066, z0 + rr.uniform(.12, .3), z0 + rr.uniform(.5, 1.6)))
    colr(f'col_cont_{name}', cxx, cyy, x1 - x0, y1 - y0, z0, z0 + Hc)
container(33.2, 17.35, 0, 'hall_cont_b', name='a'); container(33.2, 14.85, 0, 'hall_cont_r', name='b')
container(33.4, 17.3, 2.59, 'hall_cont_r', name='c')
def graffiti(grp, M4, size, seed, words=None, maxw=None):
    """Graffiti-Tag (Text als Mesh) mit schwarzer Kontur, Hintergrund-Blase und Farbnasen; M4: Fassaden-Matrix (lokal x/y in der Wand, +z nach außen)."""
    rr = random.Random(seed); body = rr.choice(words or TAGS); c1, c2 = rr.sample(GRC, 2); rot = rr.uniform(-.14, .14)
    R = Matrix.Rotation(rot, 4, 'Z')
    t = text_bm(body, size, maxw); xs = [v.co.x for v in t.verts]; ys = [v.co.y for v in t.verts]; w = max(xs) - min(xs); h = max(ys) - min(ys)
    t.transform(Matrix.Translation((0, 0, .02)) @ R); t.transform(M4); add(grp, c1, t)
    o = text_bm(body, size * 1.08, (maxw * 1.08) if maxw else None); o.transform(Matrix.Translation((.025, -.025, .012)) @ R); o.transform(M4); add(grp, 'hazard_k', o)
    pts = []
    for i in range(16):
        a = 2 * pi * i / 16; f = 1 + rr.uniform(-.08, .12); pts.append((math.cos(a) * (w * .62 + .05) * f, math.sin(a) * (h * .9 + .06) * f))
    b = fpoly(pts, .006); b.transform(R); b.transform(M4); add(grp, c2, b)
    for _ in range(rr.randint(2, 5)):
        x = rr.uniform(-w * .45, w * .45); l = rr.uniform(.08, .35)
        d_ = bx(x - .012, x + .012, -h * .5 - l, -h * .4, .016, .021); d_.transform(R); d_.transform(M4); add(grp, c1, d_)
TAGS = ['KRZ', 'ZONE 7', 'R.I.P', 'DUKE', 'KAOS', 'NO COPS', 'SNK', 'VEX', '187', 'GHOST', 'CREW', 'MOB', 'RAT', 'X13', 'OMEN']
GRC = ['hall_gr_p', 'hall_gr_c', 'hall_gr_g', 'hall_gr_o', 'hall_gr_v', 'paint_w', 'sign_y']
def wallM(o, n, a, z):
    """Matrix: lokale x entlang der Fassade (rechts von außen gesehen), lokale y = oben, lokale z = Außennormale n; Ursprung o."""
    n = Vector((n[0], n[1], 0)).normalized(); u = Vector((-n.y, n.x, 0))
    R = Matrix(((u.x, 0, n.x, 0), (u.y, 0, n.y, 0), (0, 1, 0, 0), (0, 0, 0, 1)))
    return Matrix.Translation(Vector(o) + u * a + Vector((0, 0, z))) @ R
graffiti(G, wallM((33.2, 14.84, 0), (0, -1), 3.2, 1.3), .55, 11)
graffiti(G, wallM((39.27, 14.85, 0), (1, 0), 1.2, 1.1), .45, 12)
# Schuttmulde mit Bauschutt (Südhof)
def skip(x, y, rz, name):
    out = []; L0, W0, L1, W1, Hh = 1.75, .85, 2.05, 1.0, 1.25
    def shell(o):
        bm = bmesh.new(); bot = [bm.verts.new((sx * (L0 + o), sy * (W0 + o), .12 + (0 if o > 0 else .06))) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        top = [bm.verts.new((sx * (L1 + o), sy * (W1 + o), Hh)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        for i in range(4):
            j = (i + 1) % 4; bm.faces.new((bot[i], bot[j], top[j], top[i]) if o > 0 else (top[i], top[j], bot[j], bot[i]))
        bm.faces.new(bot[::-1] if o > 0 else bot); return bm
    out.append(('hall_skip', shell(.0), None)); out.append(('hall_skip', shell(-.04), None))
    for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        pass
    for sgy in (-1, 1): out.append(('hall_skip', bx(-L1 - .02, L1 + .02, sgy * (W1 + .02) - .04, sgy * (W1 + .02) + .04, Hh - .08, Hh + .02), (.01, 1)))
    for sgx in (-1, 1): out.append(('hall_skip', bx(sgx * (L1 + .02) - .04, sgx * (L1 + .02) + .04, -W1, W1, Hh - .08, Hh + .02), (.01, 1)))
    for k in range(-3, 4):
        xx = k * .5
        for sgy in (-1, 1): out.append(('hall_skip', bx(xx - .04, xx + .04, sgy * (W0 + .04) - .05, sgy * (W0 + .04) + .03, .14, Hh - .1), None))
    for sgx in (-1, 1):
        out.append(('frame_dark', bx(sgx * L0 * .8 - .08, sgx * L0 * .8 + .08, -W0, W0, 0, .14), None))
        for sgy in (-1, 1): out.append(('steel_grey', cyl(.09, .14, at=(sgx * 1.2, sgy * (W1 + .02), .8), seg=10, axis='Y'), None))
    rr = random.Random(5)
    for _ in range(16):
        m = rr.choice(('concrete_d', 'concrete', 'brick', 'hall_plaster', 'wood_d', 'hall_wood_old', 'cardboard'))
        sx_, sy_, sz_ = rr.uniform(.2, .7), rr.uniform(.2, .6), rr.uniform(.1, .35)
        b = bx(-sx_ / 2, sx_ / 2, -sy_ / 2, sy_ / 2, -sz_ / 2, sz_ / 2); b.transform(Matrix.Rotation(rr.uniform(-.6, .6), 4, 'X') @ Matrix.Rotation(rr.uniform(-.6, .6), 4, 'Y'))
        b.transform(Matrix.Translation((rr.uniform(-1.5, 1.5), rr.uniform(-.7, .7), rr.uniform(.85, 1.2)))); out.append((m, b, None))
    for k in range(3):
        b = bx(-1.0, 1.0, -.05, .05, -.01, .01); b.transform(Matrix.Rotation(rr.uniform(-.5, .5), 4, 'Y') @ Matrix.Rotation(rr.uniform(-1, 1), 4, 'Z'))
        b.transform(Matrix.Translation((rr.uniform(-.8, .8), rr.uniform(-.4, .4), 1.25 + k * .04))); out.append(('hall_wood_old', b, None))
    for m, b, bev in out: add(G, m, xf(b, rz, (x, y, 0)), bev)
    colr(f'col_skip_{name}', x, y, 2 * L1 + .1, 2 * W1 + .1, 0, 1.3, rz)
skip(25.0, -18.8, -.02, 'a')                       # Südhof hinten am Zaun: Zufahrt vom Grundstückstor (y −18,4…−13,2) nach Osten bleibt frei; ≥ 0,2 m vor den Paletten (x 27,28)
random.seed(5)
pallet_stack(G, 27.9, -19.0, 4, 0, 'pal_yard_s1'); pallet_stack(G, 29.25, -19.05, 2, .05, 'pal_yard_s2')
pallet(G, 30.5, -19.62, 0, 0, tilt=Matrix.Rotation(1.3, 4, 'X')); col('col_pal_lean_s', 29.9, 31.1, -19.85, -19.3, 0, 1.2)
pallet_stack(G, 18.1, 18.9, 4, 0, 'pal_yard'); pallet_stack(G, 21.6, 19.0, 2, .04, 'pal_yard_n1'); pallet_stack(G, 23.0, 19.05, 5, -.03, 'pal_yard_n2')
pallet(G, 24.35, 19.62, 0, 0, tilt=Matrix.Rotation(1.35, 4, 'X')); col('col_pal_lean', 23.75, 24.95, 19.35, 19.85, 0, 1.2)
def wheelie(x, y, m):
    add(G, m, xf(prism([(-.3, 0), (.3, 0), (.34, 1.0), (-.34, 1.0)], .7, y=-.35), 0, (x, y, .05)), (.02, 2))
    add(G, m, bx(x - .37, x + .37, y - .4, y + .38, 1.05, 1.1), (.015, 1))
    add(G, 'tire', cyl(.1, .06, at=(x - .3, y + .3, .1), seg=10, axis='X')); add(G, 'tire', cyl(.1, .06, at=(x + .24, y + .3, .1), seg=10, axis='X'))
    col(f'col_wheelie_{int(x * 10)}', x - .38, x + .38, y - .4, y + .4, 0, 1.1)
# Mülltonnen + Fässer in der Südwestecke hinter dem Strahlermast (vorher vor dem heutigen Grundstückstor)
wheelie(18.05, -19.2, 'hall_drum_g'); wheelie(18.9, -19.2, 'hall_drum_g'); wheelie(19.75, -19.2, 'hall_cont_b')
drum(20.5, -19.4, 'hall_drum_b', G); drum(21.15, -19.45, 'sign_red', G)
# alter Transporter (statisch, Plattfuß, Rost)
def van(x, y, rz):
    out = []; P = lambda *a: out.append(a)
    body = bx(-2.55, 1.55, -1.0, 1.0, .42, 2.35); recess(body, (0, -1, 0), .15, .01); recess(body, (0, 1, 0), .15, .01); P('hall_van', body, (.08, 2))
    hood = bmesh.new(); vv = []
    for sy in (-.98, .98): vv.append([hood.verts.new(p) for p in ((1.55, sy, .42), (2.45, sy, .42), (2.45, sy, 1.05), (1.95, sy, 1.25), (1.55, sy, 2.2))])
    for i in range(5):
        j = (i + 1) % 5; hood.faces.new((vv[0][i], vv[0][j], vv[1][j], vv[1][i]))
    hood.faces.new(vv[0]); hood.faces.new(vv[1][::-1]); bmesh.ops.recalc_face_normals(hood, faces=hood.faces); P('hall_van', hood, (.05, 2))
    ws = bmesh.new(); q = [ws.verts.new(p) for p in ((1.97, -.85, 1.27), (1.97, .85, 1.27), (1.6, .85, 2.12), (1.6, -.85, 2.12))]; ws.faces.new(q); ws.normal_update()
    for f in ws.faces:
        if f.normal.x < 0: f.normal_flip()
    ws.transform(Matrix.Translation((.012, 0, 0))); P('hall_window_d', ws, None)
    for sy in (-1, 1):
        P('hall_window_d', bx(.85, 1.5, sy * 1.0 - .006, sy * 1.0 + .006, 1.35, 2.0), None)
        P('frame_dark', bx(.75, .78, sy * 1.0 - .008, sy * 1.0 + .008, .5, 2.2), None)
        P('frame_dark', bx(-1.2, -1.17, sy * 1.0 - .008, sy * 1.0 + .008, .5, 2.2), None)
        P('frame_dark', bx(1.55, 1.75, sy * 1.12, sy * 1.12 + .02, 1.5, 1.75), (.01, 1)); P('frame_dark', beam((1.55, sy * 1.0, 1.6), (1.55, sy * 1.12, 1.62), .03, .03), None)
        for xw in (-1.7, 1.6):
            flat = (xw > 0 and sy > 0)
            P('tire', cyl(.38, .26, at=(xw, sy * .87, .38 if not flat else .31), seg=14, axis='Y'), (.03, 1))
            P('steel_grey', cyl(.2, .03, at=(xw, sy * 1.005, .38 if not flat else .3), seg=10, axis='Y'), None)
            P('hall_van', bx(xw - .5, xw + .5, sy * 1.0 - .02, sy * 1.0 + .02, .42, .5), None)
        for _ in range(4):
            a = rh.uniform(-2.3, 2.2); P('hall_rust', bx(a, a + rh.uniform(.15, .5), sy * 1.0 - .009 + (sy > 0) * .015, sy * 1.0 + .009 - (sy < 0) * .015, .44, rh.uniform(.55, .9)), None)
    P('frame_dark', bx(2.42, 2.55, -1.02, 1.02, .38, .62), (.02, 1)); P('frame_dark', bx(-2.68, -2.55, -1.02, 1.02, .38, .58), (.02, 1))
    P('frame_dark', bx(2.44, 2.47, -.6, .6, .7, .98), None)
    for sy in (-.72, .72): P('light_warm', bx(2.44, 2.47, sy - .14, sy + .14, .78, .95), None); P('sign_red', bx(-2.58, -2.55, sy - .1, sy + .1, 1.0, 1.4), None)
    for k in range(5): P('frame_dark', bx(-2.0 + k * .9 - .02, -2.0 + k * .9 + .02, -.95, .95, 2.35, 2.4), None)
    for sy in (-.9, .9): P('frame_dark', bx(-2.4, 1.3, sy - .02, sy + .02, 2.4, 2.44), None)
    P('hall_alu', beam((-2.2, .45, 2.48), (1.0, .45, 2.48), .4, .04, up=(0, 0, 1)), None)
    P('frame_dark', bx(-2.585, -2.555, -.98, .98, .5, 2.25), None)
    return out
VX, VY, VRZ = 28.6, 12.85, .07
for m, b, bev in van(VX, VY, VRZ):
    b.transform(Matrix.Translation((VX, VY, 0)) @ Matrix.Rotation(VRZ, 4, 'Z') @ Matrix.Rotation(-.018, 4, 'X')); add(G, m, b, bev)
_vn = Vector((math.sin(VRZ), -math.cos(VRZ))); graffiti(G, wallM((VX + _vn.x * 1.012, VY + _vn.y * 1.012, 0), _vn, -.6, 1.35), .42, 21, maxw=2.2)
colr('col_van', VX, VY, 5.3, 2.15, 0, 2.45, VRZ)
# Bürocontainer (Portakabin) mit vergitterten Fenstern, Treppe aus Paletten, Klimagerät, Schild
def portacabin(x0, x1, y0, y1, h=2.6):
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    add(G, 'frame_dark', bx(x0, x1, y0, y1, 0, .14), (.01, 1))
    for (a, b, c, d, D) in ((x0, x1, y0, y0, (0, -1, 0)), (x0, x1, y1, y1, (0, 1, 0))):
        add(G, 'hall_tin_c', sheet(lambda s, t, n, c=c, D=D: Vector((s, c + D[1] * n, t)), x0 + .08, x1 - .08, .14, h - .12, [(x0 + .9, x0 + 2.2, 1.0, 1.9)] if D[1] > 0 else [], .3, .025, (), D=D))
    for xx, D in ((x0, (-1, 0, 0)), (x1, (1, 0, 0))):
        holes = [(cy - .45, cy + .45, .2, 2.15)] if D[0] < 0 else [(y0 + .7, y0 + 1.8, 1.0, 1.9)]
        add(G, 'hall_tin_c', sheet(lambda s, t, n, xx=xx, D=D: Vector((xx + D[0] * n, s, t)), y0 + .08, y1 - .08, .14, h - .12, holes, .3, .025, (), D=D))
    for (a, b) in ((x0, x0 + .1), (x1 - .1, x1)):
        for (c, d) in ((y0, y0 + .1), (y1 - .1, y1)): add(G, 'frame_dark', bx(a, b, c, d, 0, h), (.008, 1))
    add(G, 'frame_dark', bx(x0 - .04, x1 + .04, y0 - .04, y1 + .04, h - .12, h), (.012, 1)); add(G, 'roof', bx(x0 + .05, x1 - .05, y0 + .05, y1 - .05, h - .02, h + .02))
    add(G, 'hall_window_l', bx(x0 + .9, x0 + 2.2, y1 + .005, y1 + .01, 1.0, 1.9))
    add(G, 'hall_window_d', bx(x1 - .005, x1 + .001, y0 + .7, y0 + 1.8, 1.0, 1.9))
    for k in range(9): add(G, 'frame_dark', bx(x0 + .95 + k * .14, x0 + .97 + k * .14, y1 + .03, y1 + .05, .98, 1.92))
    for k in range(8): add(G, 'frame_dark', bx(x1 + .02, x1 + .04, y0 + .75 + k * .14, y0 + .77 + k * .14, .98, 1.92))
    door = bx(x0 - .04, x0 + .02, cy - .44, cy + .44, .16, 2.12); recess(door, (-1, 0, 0), .1, .012); add(G, 'hall_cab', door, (.008, 1))
    add(G, 'chrome', bx(x0 - .07, x0 - .04, cy + .3, cy + .36, 1.0, 1.06))
    random.seed(77); pallet(G, x0 - .7, cy, 0, pi / 2); add(G, 'concrete_d', bx(x0 - .55, x0 - .1, cy - .25, cy + .25, 0, .3), (.02, 1))
    add(G, 'hall_frame', bx(x0 - .2, x0, cy - .2, cy + .2, 2.3, 2.38)); add(G, 'light_warm', bx(x0 - .19, x0 - .01, cy - .16, cy + .16, 2.295, 2.3))
    add(G, 'hall_cab', bx(x1 - .9, x1 - .2, y1 + .02, y1 + .32, 1.95, 2.4), (.015, 1))
    add(G, 'frame_dark', cyl(.13, .01, at=(x1 - .55, y1 + .325, 2.17), seg=12, axis='Y'))
    add(G, 'frame_dark', tube((x1 - .3, y1 + .3, 1.95), (x1 - .3, y1 + .3, .2), .012, 5))
    add(G, 'paint_w', cyl(.32, .05, at=(x1 - .5, cy, h + .4), seg=14, r2=.25, axis='X')); add(G, 'frame_dark', tube((x1 - .45, cy, h), (x1 - .48, cy, h + .35), .02, 6))
    b = text_bm('OFFICE', .2); b.transform(Matrix.Translation((x0 - .045, cy, 2.36)) @ Matrix.Rotation(-pi / 2, 4, 'Z') @ TXT_FRONT); add(G, 'sign_red', b)
    graffiti(G, wallM((x1, y1 + .02, 0), (0, 1), 1.1, 1.0), .32, 31, maxw=1.4)
    col('col_portacabin', x0 - .05, x1 + .05, y0 - .05, y1 + .05, 0, h + .1)
    col('col_portacabin_step', x0 - 1.1, x0, cy - .62, cy + .62, 0, .15)
PCX0, PCX1, PCY0, PCY1 = 36.4, 40.6, -13.9, -11.0
portacabin(PCX0, PCX1, PCY0, PCY1)
# Treffpunkt vor dem Container: Feuertonne (Marke light_fire_yard), Kabeltrommel als Tisch, Plastikstühle, Kippen
FB = Vector((33.9, -12.2))
add(G, 'hall_rust', cyl(.29, .88, at=(FB.x, FB.y, 0), seg=14), (.012, 1))
for z in (.29, .59): add(G, 'hall_rust', cyl(.3, .025, at=(FB.x, FB.y, z), seg=14))
for k in range(10):
    a = k * 2 * pi / 10 + .3; z = .2 + (k % 3) * .18; add(G, 'hazard_k', xf(bx(-.002, .002, -.035, .035, z, z + .06), a, (FB.x + math.cos(a) * .291, FB.y + math.sin(a) * .291, 0)))
add(G, 'hazard_k', cyl(.27, .01, at=(FB.x, FB.y, .8), seg=14))
for k in range(5):
    a = k * 1.3; add(G, 'hall_wood_old', beam((FB.x + math.cos(a) * .2, FB.y + math.sin(a) * .2, .72), (FB.x - math.cos(a) * .05, FB.y - math.sin(a) * .05, 1.02), .05, .05))
col('col_firebarrel', FB.x - .3, FB.x + .3, FB.y - .3, FB.y + .3, 0, .9)
LIGHTS.append(('light_fire_yard', (FB.x, FB.y, 1.0), '#ff8a3a', 300, 'point', None))
cx_, cy_ = 35.1, -13.35
for sx_ in (-.27, .22): add(G, 'wood', cyl(.42, .05, at=(cx_ + sx_, cy_, .42), seg=16, axis='X'), (.008, 1))
add(G, 'wood_d', cyl(.18, .44, at=(cx_ - .22, cy_, .42), seg=12, axis='X'))
add(G, 'wood', cyl(.5, .04, at=(cx_, cy_, .84), seg=16), (.008, 1)); add(G, 'wood_d', cyl(.18, .42, at=(cx_, cy_, .42), seg=10))
for (dx, dy) in ((.12, .1), (-.15, -.05)): add(G, 'hall_drum_g', cyl(.035, .12, at=(cx_ + dx, cy_ + dy, .88), seg=8))
add(G, 'paint_w', cyl(.05, .015, at=(cx_ - .05, cy_ + .2, .88), seg=10))
col('col_cabletable', cx_ - .5, cx_ + .5, cy_ - .5, cy_ + .5, 0, .9)
def mono_chair(x, y, rz, m='paint_w'):
    bms = [(m, bx(-.22, .22, -.2, .22, .42, .46), (.02, 1)), (m, beam((-.0, .2, .46), (0, .27, .88), .44, .03, up=(0, -1, 0)), (.01, 1))]
    for sx in (-1, 1):
        for sy in (-1, 1): bms.append((m, tube((sx * .19, sy * .17, .43), (sx * .23, sy * .21, 0), .022, 6), None))
    for mm, b, bev in bms: add(G, mm, xf(b, rz, (x, y, 0)), bev)
    colr(f'col_mchair_{int(x * 10)}_{int(-y * 10)}', x, y, .5, .5, 0, .88, rz)
mono_chair(34.3, -13.9, 2.6); mono_chair(35.6, -12.2, -1.2, 'hall_drum_g')
for k in range(12): add(G, 'paint_w', xf(cyl(.004, .03, at=(0, 0, 0), seg=4, axis='X'), rh.uniform(0, pi), (rh.uniform(33.2, 36.0), rh.uniform(-14.4, -11.6), .004)))
# Hof-Pflanzen: Kübel an der Rampe, Bäume und Büsche (innen an den Zäunen und dahinter), Efeu an der Hallenwand
planter(G, 17.75, 13.4, 1.1, 1.1, 4, 'yn', 'tree')                     # Südkübel (17,75/−13,4) weg: Zufahrt zum Grundstückstor
planter(G, 35.2, -10.3, 1.6, .6, 5, 'cab'); planter(G, 40.9, 9.6, .8, .8, 6, 'gate_n')
tree(G, 40.3, 17.6, 5.2, 1.6, 7, 'leaf', 'ne'); tree(G, 39.9, -18.5, 6.0, 1.4, 8, 'pine', 'se')
for i, (x, y, r) in enumerate(((26.0, 19.25, .55), (27.4, 19.3, .7), (31.0, 19.3, .5), (22.15, -19.4, .45), (31.5, -19.25, .55), (39.5, 19.2, .5),
                                (41.2, -15.6, .6), (41.3, 14.2, .55), (17.0, 15.8, .5), (17.0, -16.5, .55), (36.0, -14.6, .45))):
    if i == 9: continue                                                   # (17,0/−16,5) weg: liegt vor dem Grundstückstor
    bush(G, x, y, r, 50 + i)
for i, (x, y, h, r, k) in enumerate(((20.5, 22.0, 6.5, 1.9, 'leaf'), (25.8, 22.6, 7.5, 1.4, 'poplar'), (31.2, 21.9, 6.0, 1.8, 'leaf'), (37.5, 22.2, 7.0, 1.6, 'pine'),
                                     (19.0, -22.2, 6.8, 2.0, 'leaf'), (25.4, -22.0, 7.0, 1.5, 'pine'), (32.0, -22.4, 6.2, 1.8, 'leaf'), (38.6, -22.0, 7.6, 1.3, 'poplar'),
                                     (12.5, 14.4, 6.4, 1.4, 'leaf'), (11.5, 19.0, 7.2, 1.4, 'poplar'))):     # Bäume in der Gasse (13/−14,6, 8,5/−18) weg: Grundstück Süd
    tree(G, x, y, h, r, 60 + i, k)
def ivy(grp, M4, a0, a1, ztop, seed, dens=1.0):
    """Efeu: Ranken vom Boden hoch, Rautenblätter flach vor der Wand (M4: lokale x entlang, y hoch, z Normale)."""
    rr = random.Random(seed); bm_l = {'hall_ivy': bmesh.new(), 'hall_ivy_l': bmesh.new()}; st = bmesh.new()
    for k in range(max(2, int((a1 - a0) * 1.6))):
        a = rr.uniform(a0, a1); z = 0.0; zt = rr.uniform(.45, 1.0) * ztop; prev = Vector((a, 0, .02))
        while z < zt:
            z += rr.uniform(.22, .4); a = min(a1, max(a0, a + rr.uniform(-.22, .22))); cur = Vector((a, z, .02))
            t = tube(prev, cur, .011, 4, caps=False); st_add = t; st_add.transform(M4)
            add(grp, 'hall_bark', st_add); prev = cur
            for _ in range(int(rr.randint(5, 9) * dens)):
                la, lz = a + rr.uniform(-.38, .38), z + rr.uniform(-.28, .18)
                if lz < .03 or not (a0 - .3 < la < a1 + .3): continue
                s = rr.uniform(.06, .12); r_ = rr.uniform(0, 2 * pi); dd = rr.uniform(.03, .08); m = rr.choice(('hall_ivy', 'hall_ivy', 'hall_ivy_l'))
                bm = bm_l[m]; cr, sr = math.cos(r_), math.sin(r_)
                pts = [Vector((la + cr * s, lz + sr * s, dd)), Vector((la - sr * s * .6, lz + cr * s * .6, dd + .015)), Vector((la - cr * s, lz - sr * s, dd)), Vector((la + sr * s * .6, lz - cr * s * .6, dd - .01))]
                v = [bm.verts.new(M4 @ p) for p in pts]; f = bm.faces.new(v)
                f.normal_update(); nn = (M4.to_3x3() @ Vector((0, 0, 1)))
                if f.normal.dot(nn) < 0: f.normal_flip()
    for m, bm in bm_l.items(): add(grp, m, bm)
for yc0, yc1, sd in ((8.15, 9.3, 1), (-11.1, -8.15, 2)):   # nördlicher Streifen endet vor der Personentür (y 9,75…10,75)
    ivy(G, wallM((16.37, 0, 0), (1, 0), 0, 0), yc0, yc1, 3.6, 90 + sd)
ivy(G, wallM((16.4, 0, 0), (1, 0), 0, 0), 11.6, 13.8, 2.0, 95)   # endet vor dem Müllcontainer (spot_dumpster y 14,0…16,0)
# Hof-Strahler (Masten mit je 2 Scheinwerfern) – Marken light_yard_*
def flood_pole(x, y, aims, name, h=6.4):
    add(G, 'concrete_d', cyl(.26, .3, at=(x, y, 0), seg=10), (.02, 1))
    add(G, 'hall_post', cyl(.09, h, at=(x, y, 0), seg=10, r2=.065))
    add(G, 'frame_dark', bx(x - .5, x + .5, y - .04, y + .04, h - .1, h - .02))
    for i, aim in enumerate(aims):
        hp = Vector((x + (-.38 if i == 0 else .38), y, h - .1)); dv = (Vector(aim) - hp).normalized()
        add(G, 'frame_dark', beam(hp - dv * .12, hp + dv * .1, .42, .3, up=(0, 0, 1)), (.015, 1))
        add(G, 'light_warm', beam(hp + dv * .1, hp + dv * .105, .36, .24, up=(0, 0, 1)))
        LIGHTS.append((f'light_yard_{name}{"ab"[i]}' if len(aims) > 1 else f'light_yard_{name}', tuple(hp + dv * .2), '#ffe6c0', 1800, 'spot', tuple(aim)))
    add(G, 'hall_cab', bx(x - .12, x + .12, y - .2, y - .1, 1.2, 1.6), (.01, 1))
    col(f'col_flood_{name}', x - .14, x + .14, y - .14, y + .14, 0, h)
flood_pole(41.1, 12.4, [(31.0, 4.0, 0), (36.0, 16.0, 0)], '1')
flood_pole(41.1, -16.4, [(31.0, -5.0, 0), (36.0, -13.0, 0)], '2')
flood_pole(17.3, -19.6, [(25.0, -13.0, 0)], '3', h=5.6)                     # Südwestecke (vorher 17,3/−16,4, vor dem Grundstückstor)
for n, yc in enumerate(DOORS_Y, 1):
    LIGHTS.append((f'light_dock_{n}', (17.1, yc, 5.15), '#fff1d6', 900, 'spot', (21.0, yc, 0)))
# Fassadenschild außen
w = 'E'
wadd(G, 'hazard_k', w, bx(-2.2, 2.2, .335, .37, 5.6, 6.5), (.01, 1))
b = text_bm('UNIT 7', .55); b.transform(Matrix.Translation((0, .372, 6.05)) @ Matrix.Rotation(pi, 4, 'Z') @ TXT_FRONT); wadd(G, 'paint_w', w, b)
graffiti(G, wallM((16.36, -3.0, 0), (1, 0), 0, 1.3), .45, 41, ['NO COPS', 'KRZ'], 1.5)
graffiti(G, wallM((16.36, 3.0, 0), (1, 0), 0, 1.4), .42, 42, ['ZONE 7', 'DUKE'], 1.5)

# ---------------------------------------------------------------- Kulisse: Straße, Seitenstraße, Nachbarhallen, Backsteinhäuser
log('Kulisse')
G = 'far'
SS = 7.6                                              # Seitenstraße (Fahrwege der Lkw) |y| < 7,6 ab x 54
add('far', 'asphalt', grid_bm(44, 52, -110, 110, 0, 4.0))
add('far', 'asphalt', grid_bm(52, 140, -SS, SS, 0, 4.0))
def curb_walk(x0, x1, y0, y1, edge):
    add('far', 'concrete', bx(x0, x1, y0, y1, -.03, .12))
    if edge == 'x0': add('far', 'concrete_d', bx(x0, x0 + .18, y0, y1, -.03, .13), (.03, 2))
    if edge == 'x1': add('far', 'concrete_d', bx(x1 - .18, x1, y0, y1, -.03, .13), (.03, 2))
    if edge == 'y0': add('far', 'concrete_d', bx(x0, x1, y0, y0 + .18, -.03, .13), (.03, 2))
    if edge == 'y1': add('far', 'concrete_d', bx(x0, x1, y1 - .18, y1, -.03, .13), (.03, 2))
    L = (x1 - x0) if edge in ('y0', 'y1') else (y1 - y0); k = 1
    while k * 1.5 < L:                                                         # Plattenfugen
        if edge in ('y0', 'y1'): add('far', 'hall_crack', fquad(x0 + k * 1.5 - .012, x0 + k * 1.5 + .012, y0, y1, .122))
        else: add('far', 'hall_crack', fquad(x0, x1, y0 + k * 1.5 - .012, y0 + k * 1.5 + .012, .122))
        k += 1
curb_walk(42.0, 44.0, YG, 110, 'x1'); curb_walk(42.0, 44.0, -110, -YG, 'x1')
curb_walk(52.0, 54.6, SS, 110, 'x0'); curb_walk(52.0, 54.6, -110, -SS, 'x0')
curb_walk(54.6, 140, SS, SS + 2.0, 'y0'); curb_walk(54.6, 140, -SS - 2.0, -SS, 'y1')
add('far', 'hall_ground', grid_bm(-120, 160, -110, 110, -.03, 10.0))
y = -108.0
while y < 108:
    if not (-SS - 1 < y < SS + 1): add('far', 'paint_w', fquad(47.93, 48.07, y, y + 3, .002))
    y += 6
x = 58.0
while x < 138: add('far', 'paint_w', fquad(x, x + 3, -.07, .07, .002)); x += 6
for i in range(7): add('far', 'paint_w', fquad(52.5, 53.8, -6.5 + i * 1.9, -6.5 + i * 1.9 + .55, .0021))       # Zebrastreifen über die Seitenstraße? (auf dem Gehweg-Absenker)
# Straßenlaternen – Marken light_street_*
SL = []
def street_lamp(x, y, rz, h=7.2):
    add('far', 'concrete_d', cyl(.22, .12, at=(x, y, .1), seg=10))
    add('far', 'hall_lamp', cyl(.16, .9, at=(x, y, .1), seg=10, r2=.11))
    add('far', 'hall_lamp', cyl(.1, h - 1.0, at=(x, y, 1.0), seg=10, r2=.065))
    a = Vector((math.cos(rz), math.sin(rz), 0)); P0 = Vector((x, y, h))
    pts = [P0, P0 + a * .4 + Vector((0, 0, .25)), P0 + a * 1.1 + Vector((0, 0, .35)), P0 + a * 1.75 + Vector((0, 0, .25))]
    for p, q in zip(pts, pts[1:]): add('far', 'hall_lamp', tube(p, q, .045, 6))
    hp = pts[-1] + a * .25
    add('far', 'hall_lamp', xf(bx(-.38, .38, -.17, .17, -.05, .1), rz, hp), (.03, 1))
    add('far', 'light_warm', xf(bx(-.32, .32, -.12, .12, -.056, -.05), rz, hp))
    add('far', 'hall_cab', xf(bx(-.06, .06, -.12, .12, 2.3, 2.6), rz, (x, y, 0)))
    SL.append(tuple(hp - Vector((0, 0, .15))))
for yy in (13.0, 34.0, 56.0, -13.0, -34.0, -56.0): street_lamp(43.25, yy, 0.0)
for yy in (22.0, 45.0, -22.0, -45.0): street_lamp(53.2, yy, pi)
for xx in (66.0, 92.0, 118.0): street_lamp(xx, SS + 1.35, -pi / 2)
for xx in (79.0, 105.0, 131.0): street_lamp(xx, -SS - 1.35, pi / 2)
for i, p in enumerate(SL, 1): LIGHTS.append((f'light_street_{i}', p, '#ffcf8a', 1400, 'point', None))
# Straßenbäume in Baumscheiben, Hydrant, Mülltonnen, Poller
for i, (x, y) in enumerate(((43.2, 24.0), (43.2, -24.0), (43.2, 45.0), (43.2, -45.0), (53.3, 33.0), (53.3, -33.0), (60.0, SS + 1.55), (85.0, -SS - 1.55), (72.0, -SS - 1.55), (99.0, SS + 1.55))):
    add('far', 'hall_soil', bx(x - .6, x + .6, y - .6, y + .6, .1, .125)); add('far', 'frame_dark', bx(x - .62, x + .62, y - .62, y + .62, .1, .121))
    tree('far', x, y, rh.uniform(5.5, 7.5), 1.15 if abs(y) < 10 else rh.uniform(1.4, 1.9), 120 + i, 'leaf' if i % 3 else 'poplar')
for (x, y) in ((43.4, 10.0), (53.0, -11.2)):
    add('far', 'sign_red', cyl(.12, .6, at=(x, y, .12), seg=10), (.01, 1)); add('far', 'sign_red', dome(.12, at=(x, y, .72), seg=10, rings=3, h=.1))
    add('far', 'sign_red', cyl(.05, .12, at=(x, y, .5), seg=8, axis='X'))
for (x, y, m) in ((43.3, 18.5, 'hall_drum_g'), (43.3, 19.3, 'hall_cont_b'), (53.2, 15.0, 'hall_drum_g'), (53.2, -17.0, 'frame_dark')):
    add('far', m, xf(prism([(-.3, 0), (.3, 0), (.34, 1.0), (-.34, 1.0)], .7, y=-.35), pi / 2, (x, y, .17)), (.02, 1))
    add('far', m, bx(x - .38, x + .38, y - .37, y + .4, 1.22, 1.27))

# --- Gebäude-Baukasten (Fassaden; nur die Seiten zum Hof/zur Straße bekommen Fenster und Details)
class Face:
    def __init__(s, o, n, L): s.o = Vector((o[0], o[1], 0)); s.n = Vector((n[0], n[1], 0)).normalized(); s.u = Vector((-s.n.y, s.n.x, 0)); s.L = L
    def P(s, a, z, d=0.0): return s.o + s.u * a + s.n * d + Vector((0, 0, z))
    def box(s, a0, a1, z0, z1, d0, d1):
        p, q = s.P(a0, z0, d0), s.P(a1, z1, d1); return bx(min(p.x, q.x), max(p.x, q.x), min(p.y, q.y), max(p.y, q.y), z0, z1)
    def M(s, a, z, d=0.0): return wallM(s.P(a, 0, d), s.n, 0, z)
def faces_of(x0, x1, y0, y1):                        # Fassaden eines Quaders: s, n, e, w (Ursprung links von außen gesehen)
    return {'s': Face((x0, y0), (0, -1), x1 - x0), 'n': Face((x1, y1), (0, 1), x1 - x0), 'e': Face((x1, y0), (1, 0), y1 - y0), 'w': Face((x0, y1), (-1, 0), y1 - y0)}
def win(F, a, z, w, h, detail=True, lit=False, ac=False, grp='far', frame='hall_coping', bars=False):
    if detail:
        add(grp, frame, F.box(a, a + w, z, z + h, 0, .035))                                   # Rahmen (Platte), Glas davor eingesetzt
        add(grp, 'hall_window_l' if lit else 'hall_window_d', F.box(a + .07, a + w - .07, z + .07, z + h - .07, .035, .045))
        add(grp, frame, F.box(a + w / 2 - .025, a + w / 2 + .025, z + .07, z + h - .07, .045, .065)); add(grp, frame, F.box(a + .07, a + w - .07, z + h * .62, z + h * .62 + .05, .045, .065))
        add(grp, 'hall_coping', F.box(a - .08, a + w + .08, z - .08, z, 0, .14))
        add(grp, 'hall_brick_l', F.box(a - .06, a + w + .06, z + h, z + h + .16, 0, .03))
    else:
        add(grp, 'hall_window_l' if lit else 'hall_window_d', F.box(a + .06, a + w - .06, z + .06, z + h - .06, -.01, .03))
    if bars:
        k = a + .15
        while k < a + w - .1: add(grp, 'frame_dark', F.box(k - .012, k + .012, z + .05, z + h - .05, .08, .1)); k += .16
    if ac:
        add(grp, 'paint_w', F.box(a + w * .2, a + w * .8, z + .02, z + .45, .02, .55), (.015, 1))
        add(grp, 'frame_dark', F.box(a + w * .25, a + w * .75, z + .08, z + .4, .55, .56))
def fire_escape(F, a0, a1, z_first, floors, fh, grp='far'):
    for i in range(floors):
        z = z_first + i * fh
        add(grp, 'frame_dark', F.box(a0, a1, z - .06, z, 0, 1.0))
        add(grp, 'frame_dark', beam(F.P(a0, z + 1.0, .98), F.P(a1, z + 1.0, .98), .04, .04))
        add(grp, 'frame_dark', beam(F.P(a0, z + .5, .98), F.P(a1, z + .5, .98), .025, .025))
        for aa in (a0, a1): add(grp, 'frame_dark', beam(F.P(aa, z + 1.0, .02), F.P(aa, z + 1.0, .98), .04, .04))
        k = a0
        while k <= a1 + .01: add(grp, 'frame_dark', beam(F.P(k, z, .98), F.P(k, z + 1.0, .98), .025, .025)); k += .55
        for aa in (a0 + .3, a1 - .3): add(grp, 'frame_dark', beam(F.P(aa, z - .7, .02), F.P(aa, z - .05, .9), .05, .05))
        if i < floors - 1:                                                     # Treppe zur nächsten Plattform
            s0, s1 = (a0 + .3, a1 - .7) if i % 2 == 0 else (a1 - .3, a0 + .7)
            for dd in (.12, .82): add(grp, 'frame_dark', beam(F.P(s0, z + .05, dd), F.P(s1, z + fh, dd), .04, .16))
            n = int(fh / .3)
            for k in range(1, n):
                t = k / n; aa = s0 + (s1 - s0) * t; add(grp, 'hall_lamp', F.box(aa - .1, aa + .1, z + fh * t - .02, z + fh * t, .14, .8))
            add(grp, 'frame_dark', beam(F.P(s0, z + 1.0, .86), F.P(s1, z + fh + 1.0, .86), .03, .03))
    # hochgezogene Leiter unter der untersten Plattform
    for dd in (.3, .7): add(grp, 'frame_dark', beam(F.P(a1 - .5, z_first - .1, dd), F.P(a1 - .5, z_first - 1.8, dd), .03, .03))
    for k in range(6): add(grp, 'frame_dark', beam(F.P(a1 - .5, z_first - .3 - k * .28, .3), F.P(a1 - .5, z_first - .3 - k * .28, .7), .02, .02))
def roller_door(F, a, w, h, grp='far', mat='hall_tin_k'):
    add(grp, 'hall_frame', F.box(a - .15, a + w + .15, 0, h + .1, 0, .08))
    add(grp, mat, F.box(a, a + w, 0, h, .02, .05))
    for k in range(1, int(h / .3)): add(grp, 'frame_dark', F.box(a, a + w, k * .3 - .015, k * .3, .05, .06))
    add(grp, 'hall_frame', F.box(a - .1, a + w + .1, h, h + .45, .05, .4), (.02, 1))
    for aa in (a - .35, a + w + .2): add(grp, 'hazard_y', F.box(aa, aa + .15, 0, 1.0, .1, .25))
def downpipe(F, a, h, grp='far'):
    add(grp, 'hall_frame', tube(F.P(a, .1, .12), F.P(a, h, .12), .055, 8))
    add(grp, 'hall_frame', tube(F.P(a, .12, .12), F.P(a, .03, .35), .055, 8))
    for z in (1.5, 3.0, 4.5, 6.0, 7.5, 9.0, 10.5):
        if z < h - .3: add(grp, 'frame_dark', F.box(a - .07, a + .07, z, z + .04, 0, .14))
def ac_box(F, a, z, grp='far'):
    add(grp, 'paint_w', F.box(a, a + .8, z, z + .6, 0, .35), (.015, 1))
    c = F.P(a + .45, z + .3, .351); add(grp, 'frame_dark', tube(c, c + F.n * .005, .2, 12))
    for k in range(3): add(grp, 'hall_frame', F.box(a + .1 + k * .25, a + .15 + k * .25, z - .1, z, 0, .3))
    add(grp, 'rubber', tube(F.P(a + .75, z + .1, .2), F.P(a + .75, z - .5, .1), .012, 5))
def whirly(x, y, z, grp='far'):
    add(grp, 'hall_alu', cyl(.14, .35, at=(x, y, z), seg=10)); add(grp, 'hall_alu', cyl(.28, .35, at=(x, y, z + .35), seg=12, r2=.2))
    add(grp, 'hall_alu', dome(.2, at=(x, y, z + .7), seg=12, rings=3, h=.15))
    for k in range(12): a = k * pi / 6; add(grp, 'steel_grey', beam((x + math.cos(a) * .27, y + math.sin(a) * .27, z + .37), (x + math.cos(a + .4) * .22, y + math.sin(a + .4) * .22, z + .68), .01, .05, up=(0, 0, 1)))
def brick_courses(F, a0, a1, z0, z1, rr, n=40, grp='far'):
    for _ in range(n):
        a = rr.uniform(a0 + .2, a1 - .5); z = rr.uniform(z0 + .1, z1 - .1); add(grp, rr.choice(('hall_brick_l', 'hall_brick_l2', 'brick_d')), F.box(a, a + .23, z, z + .075, 0, rr.uniform(.012, .025)))

def ind_hall(x0, x1, y0, y1, h, ridge, mat, face, sign_txt, doors, seed, stair=None, graffs=2):
    """Nachbarhalle (Satteldach, First entlang x) mit Backsteinsockel, Wellblech, Rolltoren, Fensterband, Rinne, Fallrohren, Klimageräten, Dachlüftern."""
    rr = random.Random(seed); F_ = faces_of(x0, x1, y0, y1); F = F_[face]
    add('far', 'brick_d', bx(x0 - .05, x1 + .05, y0 - .05, y1 + .05, 0, 2.4)); add('far', 'hall_coping', bx(x0 - .1, x1 + .1, y0 - .1, y1 + .1, 2.4, 2.5))
    add('far', mat, bx(x0, x1, y0, y1, 2.5, h))
    cy = (y0 + y1) / 2; bm = bmesh.new(); vs = []
    for xx in (x0 - .4, x1 + .4): vs.append([bm.verts.new((xx, y0 - .4, h - .1)), bm.verts.new((xx, cy, ridge)), bm.verts.new((xx, y1 + .4, h - .1))])
    bm.faces.new((vs[0][0], vs[1][0], vs[1][1], vs[0][1])); bm.faces.new((vs[0][1], vs[1][1], vs[1][2], vs[0][2]))
    bm.faces.new((vs[0][0], vs[0][1], vs[0][2])); bm.faces.new((vs[1][2], vs[1][1], vs[1][0]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); add('far', 'roof', bm)
    for xx in (x0, x1):
        g = bmesh.new(); a, b_, c = g.verts.new((xx, y0, h)), g.verts.new((xx, y1, h)), g.verts.new((xx, cy, ridge - .1)); g.faces.new((a, b_, c)); bmesh.ops.recalc_face_normals(g, faces=g.faces)
        add('far', mat, g)
    sg = F.n
    add('far', mat, sheet(lambda s, t, n: F.P(s, t, .01 + n), 0, F.L, 2.5, h, [(d0, d1, 0, 4.7) for d0, d1 in doors], .3, .04, [5.2], D=tuple(sg)))
    brick_courses(F, 0, F.L, .1, 2.35, rr, 18)
    for d0, d1 in doors: roller_door(F, d0, d1 - d0, 4.5)
    a = doors[-1][1] + 1.2
    while a + 2.4 < F.L - .6:
        win(F, a, 5.4, 2.2, 1.1, True, rr.random() < .2, frame='hall_frame'); a += 3.0
    add('far', 'hall_frame', F.box(-.3, F.L + .3, h - .15, h + .05, 0, .25), (.02, 1))                # Rinne
    for a in (.25, F.L * .5, F.L - .25): downpipe(F, a, h - .1)
    for k in range(3): ac_box(F, rr.uniform(1, F.L - 2), rr.uniform(2.8, 4.0))
    sx = sign_txt[2]
    add('far', 'paint_w', F.box(sx - 3.6, sx + 3.6, h - 1.95, h - .45, .06, .14), (.02, 1))
    add('far', 'hall_frame', F.box(sx - 3.65, sx + 3.65, h - 2.0, h - 1.95, .06, .2))
    t = text_bm(sign_txt[0], .75, 6.7); t.transform(F.M(sx, h - 1.2, .145)); add('far', sign_txt[1], t)
    for k in range(3): whirly(x0 + (x1 - x0) * (k + .7) / 3.4, cy + rr.uniform(-.5, .5), ridge - .3)
    for k in range(3):
        xx = x0 + (x1 - x0) * (k + .5) / 3; add('far', 'glass', bx(xx - 1.2, xx + 1.2, cy - 2.5 if face == 'n' else cy + .3, cy - .3 if face == 'n' else cy + 2.5, h + .9, h + 1.0))
    add('far', 'hall_cab', bx(x0 + 4, x0 + 6.2, cy - .8, cy + .8, ridge - .6, ridge + .7), (.03, 1))
    for g in range(graffs): graffiti('far', F.M(rr.uniform(2, F.L - 4), rr.uniform(.9, 1.4), .02), rr.uniform(.5, .8), seed * 10 + g)
    for _ in range(4): tuft('far', *(F.P(rr.uniform(.5, F.L - .5), 0, .15).to_2d()), rr.uniform(.2, .4), rr.randint(0, 9999))
    if stair:                                                                # Außentreppe zur Bürotür im OG
        a0, a1 = stair; zt = 3.0
        add('far', 'hall_window_d', F.box(a1 - .1, a1 + .9, zt, zt + 2.1, .02, .05)); add('far', 'hall_frame', F.box(a1 - .15, a1 + .95, zt + 2.1, zt + 2.2, 0, .08))
        add('far', 'frame_dark', F.box(a1 - .3, a1 + 1.2, zt - .06, zt, 0, 1.1))
        for dd in (.1, 1.0): add('far', 'frame_dark', beam(F.P(a0, 0, dd), F.P(a1 - .3, zt, dd), .05, .18))
        for k in range(1, 16):
            t = k / 16; aa = a0 + (a1 - .3 - a0) * t; add('far', 'hall_lamp', F.box(aa - .12, aa + .12, zt * t - .03, zt * t, .12, .98))
        add('far', 'frame_dark', beam(F.P(a0, 1.0, 1.05), F.P(a1 + 1.2, zt + 1.0, 1.05), .035, .035))
        add('far', 'sign_red', F.box(a1 + .1, a1 + .7, zt + 2.3, zt + 2.6, .03, .06))
ind_hall(10.0, 41.0, 24.0, 42.0, 8.0, 10.6, 'hall_tin_b', 's', ('NORTHGATE FREIGHT', 'steel_blue', 21.0), [(4.0, 8.5), (11.0, 15.5)], 3, stair=(20.0, 24.0))
# KESTREL (Süd): seit Grundstück Süd nur noch x 18…39 (Westgiebel hinter der Ostmauer des Grundstücks); Rolltor a 12,5…16,5 neben dem Klimagerät, Schild darüber
ind_hall(18.0, 39.0, -42.0, -24.0, 7.5, 9.8, 'hall_tin_c', 'n', ('KESTREL SUPPLY CO.', 'sign_red', 13.0), [(12.5, 16.5)], 4, stair=(4.0, 8.0))
# --- Backstein-Mietshaus gegenüber (Ecke Seitenstraße): Läden mit Rollgittern, Feuertreppen, Klimageräte, Wassertank auf dem Dach
def tenement(x0, x1, y0, y1, floors, mat, seed, fronts, shops, escapes, tank=True, gf=4.2, fh=3.2, lit=.25):
    rr = random.Random(seed); h = gf + floors * fh; FF = faces_of(x0, x1, y0, y1)
    add('far', mat, bx(x0, x1, y0, y1, 0, h))
    add('far', 'hall_socle', bx(x0 - .03, x1 + .03, y0 - .03, y1 + .03, 0, .5))
    add('far', 'hall_coping', bx(x0 - .15, x1 + .15, y0 - .15, y1 + .15, h, h + .3), (.02, 1))
    add('far', mat, bx(x0, x1, y0, y1, h + .3, h + .9))
    add('far', 'hall_coping', bx(x0 - .05, x1 + .05, y0 - .05, y1 + .05, h + .9, h + 1.0))
    for fk in fronts:
        F = FF[fk]
        for k in range(floors + 1): add('far', 'hall_coping', F.box(-.1, F.L + .1, gf + k * fh - .2, gf + k * fh - .1, 0, .08))
        nwin = max(1, int((F.L - 1.0) / 2.6)); step = (F.L - 1.0) / nwin
        for fl in range(floors):
            z = gf + fl * fh + .7
            for k in range(nwin):
                a = .5 + k * step + (step - 1.3) / 2
                win(F, a, z, 1.3, 1.85, True, rr.random() < lit, ac=rr.random() < .2, frame='hall_coping')
        brick_courses(F, 0, F.L, .6, h - .5, rr, int(F.L * 1.2))
        for _ in range(2): downpipe(F, rr.choice((.3, F.L - .3)), h)
    for fk, a, w, txt, tm in shops:                                          # Ladenfront mit Rollgitter + Schild
        F = FF[fk]
        add('far', 'frame_dark', F.box(a - .2, a + w + .2, 0, 3.4, 0, .12))
        add('far', 'hall_tin_k', F.box(a, a + w, .02, 2.9, .1, .14))
        for k in range(1, 10): add('far', 'frame_dark', F.box(a, a + w, k * .3, k * .3 + .02, .14, .15))
        add('far', 'hall_frame', F.box(a - .1, a + w + .1, 2.9, 3.3, .1, .4), (.02, 1))
        add('far', 'hazard_k', F.box(a - .2, a + w + .2, 3.45, 4.0, 0, .18), (.02, 1))
        t = text_bm(txt, .38, w + .2); t.transform(F.M(a + w / 2, 3.72, .185)); add('far', tm, t)
        graffiti('far', F.M(a + w / 2, 1.5, .15), .45, rr.randint(0, 999))
    for fk, a0, a1 in escapes: fire_escape(FF[fk], a0, a1, gf + .1, floors, fh)
    if tank:
        cx, cy = x0 + (x1 - x0) * .7, y0 + (y1 - y0) * .6; zt = h + 1.0
        for dx in (-.9, .9):
            for dy in (-.9, .9): add('far', 'frame_dark', beam((cx + dx, cy + dy, zt), (cx + dx * .8, cy + dy * .8, zt + 2.0), .1, .1))
        add('far', 'frame_dark', bx(cx - 1.2, cx + 1.2, cy - 1.2, cy + 1.2, zt + 2.0, zt + 2.12))
        add('far', 'hall_wood_old', cyl(1.15, 2.6, at=(cx, cy, zt + 2.12), seg=14), (.03, 1))
        for z in (.4, 1.3, 2.2): add('far', 'frame_dark', cyl(1.17, .05, at=(cx, cy, zt + 2.12 + z), seg=14))
        add('far', 'roof', cyl(1.25, .8, at=(cx, cy, zt + 4.72), seg=14, r2=.06))
    for k in range(2):
        cx = x0 + (x1 - x0) * rr.uniform(.15, .45); cy = y0 + (y1 - y0) * rr.uniform(.2, .8)
        add('far', mat, bx(cx - .5, cx + .5, cy - .35, cy + .35, h + 1.0, h + 2.6)); add('far', 'hall_coping', bx(cx - .58, cx + .58, cy - .43, cy + .43, h + 2.6, h + 2.75))
    add('far', 'hall_cab', bx(x0 + 2, x0 + 4, y0 + 2, y0 + 3.4, h + 1.0, h + 2.2), (.03, 1))
    add('far', 'frame_dark', tube((x0 + 6, y0 + 3, h + 1.0), (x0 + 6, y0 + 3, h + 4.5), .03, 5))
    add('far', 'paint_w', cyl(.45, .06, at=(x0 + 5, y0 + 1.2, h + 1.8), seg=14, r2=.36, axis='Y'))
    return h
tenement(54.8, 78.0, SS + 2.2, 34.0, 3, 'hall_brick_b', 7, ('w', 's'),
         [('w', 3.0, 4.0, 'PAWN & GOLD', 'neon'), ('w', 12.5, 4.5, 'LIQUOR', 'hall_neon_b'), ('s', 5.0, 4.0, 'CHECKS CASHED', 'sign_y'), ('s', 14.0, 3.6, 'LAUNDRY', 'paint_w')],
         [('w', 7.6, 10.6), ('w', 18.4, 21.4), ('s', 10.0, 13.0)])
# Autowerkstatt / Schrotthändler gegenüber (Süd), niedriger Backsteinbau mit Rolltoren
def garage(x0, x1, y0, y1, h, mat, seed, doors, sign_txt, front='n', side='w'):
    rr = random.Random(seed); FF = faces_of(x0, x1, y0, y1)
    add('far', mat, bx(x0, x1, y0, y1, 0, h)); add('far', 'hall_coping', bx(x0 - .12, x1 + .12, y0 - .12, y1 + .12, h, h + .25), (.02, 1))
    add('far', 'hall_socle', bx(x0 - .03, x1 + .03, y0 - .03, y1 + .03, 0, .45))
    for fk in (front, side):
        F = FF[fk]; brick_courses(F, 0, F.L, .5, h - .3, rr, int(F.L * 1.0))
        for _ in range(2): graffiti('far', F.M(rr.uniform(1.5, F.L - 2.5), rr.uniform(1.0, 1.8), .02), rr.uniform(.6, .9), rr.randint(0, 999))
        downpipe(F, .3, h); downpipe(F, F.L - .3, h)
    F = FF[front]
    for a, w in doors: roller_door(F, a, w, 3.8, mat='hall_tin_c' if rr.random() < .5 else 'hall_tin_k')
    a = doors[-1][0] + doors[-1][1] + 1.0
    while a + 1.6 < F.L - .5: win(F, a, 1.2, 1.4, 1.4, True, rr.random() < .3, bars=True, frame='hall_frame'); a += 2.4
    add('far', 'paint_w', F.box(2.0, F.L - 2.0, h - .1, h + 1.4, .05, .15), (.02, 1))
    t = text_bm(sign_txt, .8, F.L - 5); t.transform(F.M(F.L / 2, h + .65, .155)); add('far', 'sign_red', t)
    Fs = FF[side]; a = 1.5
    while a + 1.6 < Fs.L - 1.0: win(Fs, a, 1.6, 1.4, 1.2, True, False, bars=True, frame='hall_frame'); a += 3.2
    for k in range(6):                                                       # Reifenstapel
        x, y = Fs.P(Fs.L * .5 + (k // 3) * 1.0, 0, .7).to_2d()
        add('far', 'tire', cyl(.36, .25, at=(x, y, (k % 3) * .25), seg=14)); add('far', 'frame_dark', cyl(.2, .26, at=(x, y, (k % 3) * .25 - .005), seg=10))
    ac_box(Fs, rr.uniform(1, Fs.L - 2), h - 1.2)
    # Stacheldraht auf der Brüstung
    for fk in (front, side):
        F = FF[fk]; add('far', 'hall_mesh', tube(F.P(0, h + .5, .05), F.P(F.L, h + .5, .05), .005, 3, caps=False))
        k = 0.0
        while k < F.L: add('far', 'hall_post', beam(F.P(k, h + .25, .05), F.P(k, h + .65, .25), .025, .025)); k += 2.5
garage(54.8, 82.0, -34.0, -SS - 2.2, 6.5, 'hall_brick_g', 9, [(3.0, 4.2), (9.0, 4.2), (15.0, 4.2)], 'RIVERSIDE AUTO & SALVAGE')
# weitere Häuser an der Seitenstraße (Fassaden zur Straße), Rückseiten der Häuser hinter den Hallen, Silhouetten
def block(x0, x1, y0, y1, h, mat, seed, fronts, fh=3.1, lit=.2, cap='hall_coping', detail=False):
    rr = random.Random(seed); FF = faces_of(x0, x1, y0, y1)
    add('far', mat, bx(x0, x1, y0, y1, 0, h)); add('far', cap, bx(x0 - .1, x1 + .1, y0 - .1, y1 + .1, h, h + .3), (.02, 1) if detail else None)
    for fk in fronts:
        F = FF[fk]; nf = int((h - 1.0) / fh); nwin = max(1, int((F.L - .8) / 2.4)); step = (F.L - .8) / nwin
        for fl in range(nf):
            for k in range(nwin): win(F, .4 + k * step + (step - 1.2) / 2, .9 + fl * fh, 1.2, 1.7, detail, rr.random() < lit, ac=detail and rr.random() < .15)
        if detail: brick_courses(F, 0, F.L, .4, h - .4, rr, int(F.L * .8))
    for k in range(rr.randint(1, 3)):
        cx = rr.uniform(x0 + 1.5, x1 - 1.5); cy = rr.uniform(y0 + 1.5, y1 - 1.5); add('far', 'hall_cab', bx(cx - .8, cx + .8, cy - .6, cy + .6, h + .3, h + 1.3))
block(80.5, 98.0, SS + 2.2, 26.0, 10.0, 'hall_plaster', 11, ('s', 'w'), detail=True)
block(100.0, 120.0, SS + 2.2, 30.0, 17.0, 'brick', 12, ('s',))
block(122.0, 138.0, SS + 2.2, 26.0, 12.5, 'hall_brick_g', 13, ('s',))
block(84.0, 104.0, -30.0, -SS - 2.2, 8.0, 'hall_brick_b', 14, ('n', 'w'), detail=True)
block(106.0, 124.0, -32.0, -SS - 2.2, 13.0, 'hall_plaster', 15, ('n',))
block(126.0, 138.0, -26.0, -SS - 2.2, 9.5, 'brick', 16, ('n',))
block(141.0, 156.0, -16.0, 16.0, 19.0, 'hall_brick_g', 24, ('w',), fh=3.4)                 # Abschluss der Seitenstraße (Querbau)
block(54.8, 78.0, 36.0, 60.0, 11.0, 'hall_brick_g', 17, ('w',)); block(54.8, 76.0, -60.0, -36.0, 9.0, 'hall_plaster', 18, ('w',))
block(12.0, 41.0, 46.0, 66.0, 10.0, 'brick', 19, ('e',)); block(10.0, 38.0, -66.0, -46.0, 12.0, 'hall_brick_b', 20, ('e',))
# hinter den Hallen (Nord und Süd): Rückseiten von Wohnhäusern mit Feuertreppen, Garagen
tenement(-38.0, -6.0, 16.0, 30.0, 2, 'hall_brick_b', 21, ('s',), [], [('s', 9.0, 12.0), ('s', 22.0, 25.0)], tank=False, gf=3.4, fh=3.1, lit=.15)
block(-4.0, 9.0, 15.0, 22.0, 5.0, 'hall_brick_g', 22, ('s', 'e'), fh=4.0, detail=True)
block(-38.0, 4.0, -54.0, -38.0, 9.5, 'hall_brick_g', 23, ('n',), detail=True)        # hinter der Grundstücksmauer (vorher y −30…−15, wo jetzt Grundstück Süd liegt)
for i, (x, y, h, r, k) in enumerate(((-20.0, 13.7, 5.8, 1.2, 'leaf'), (-30.0, 13.7, 7.0, 1.2, 'poplar'), (-10.0, -13.2, 5.8, 1.2, 'leaf'), (-26.0, -13.2, 6.0, 1.3, 'pine'), (4.0, 13.4, 5.2, 1.1, 'leaf'))):
    if i in (2, 3): continue                                              # Gassenbäume (−10/−13,2, −26/−13,2) weg: Grundstück Süd (estate.glb)
    tree('far', x, y, h, r, 140 + i, k)
# Skyline in der Ferne (einfache Türme mit Fensterbändern)
for i, (x0, x1, y0, y1, h) in enumerate(((112, 128, 34, 50, 34.0), (124, 136, -52, -38, 26.0), (-70, -56, 40, 54, 30.0), (-80, -64, -50, -36, 22.0), (96, 108, 60, 72, 42.0), (60, 74, -84, -72, 28.0))):
    add('far', 'hall_tin_k' if i % 2 else 'hall_brick_g', bx(x0, x1, y0, y1, 0, h))
    for z in range(4, int(h) - 2, 3):
        for (a, b, c, d) in (((x0 - .05, x1 + .05, y0 - .05, y0 + .05),) if y0 > 0 else ((x0 - .05, x1 + .05, y1 - .05, y1 + .05),)) + (((x0 - .05, x0 + .05, y0, y1),) if x0 > 0 else ((x1 - .05, x1 + .05, y0, y1),)):
            add('far', 'hall_window_d' if (z + i) % 4 else 'hall_window_l', bx(a, b, c, d, z, z + 1.2))
    add('far', 'frame_dark', tube((x0 + 3, y0 + 3, h), (x0 + 3, y0 + 3, h + 6), .1, 5))

# Prüfung: Lkw-Fahrwege frei (keine Geometrie zwischen 5 cm und 4,3 m Höhe, keine col außer der Einfahrtssperre)
LANE_BAD = []
for (grp, mat), bm in ACC.items():
    if grp not in ('yard', 'far'): continue
    for v in bm.verts:
        if .05 < v.co.z < 4.3 and lane_hit(v.co.x, v.co.y): LANE_BAD.append((grp, mat, tuple(round(c, 2) for c in v.co))); break
for name, cb in COLS:
    if name == 'col_gate_line': continue
    xs = [v.co.x for v in cb.verts]; ys = [v.co.y for v in cb.verts]
    if max(xs) > LANE_X0 and min(xs) < LANE_X1 and any(min(ys) < b and max(ys) > a for a, b in LANES): LANE_BAD.append(('col', name, (min(xs), min(ys))))
for b in LANE_BAD: print('FAHRWEG BELEGT:', b)
log('Fahrwege frei' if not LANE_BAD else f'{len(LANE_BAD)} Fahrweg-Konflikte')
# Prüfung: Grundstück Süd (x −36,5…16,4, y −36…−11) liefert estate.glb (auch den verwilderten Vorher-Zustand). hall.glb darf dort nur
# Anbauten der Hallenwand (bis 0,7 m davor), den Hofzaun am Ostrand und die Fußmatte vor der Grundstückstür haben.
LOT_BAD = []
def lot_ok(grp, x, y, z):
    return (y > -11.7 and grp in ('shell', 'roof', 'in', 'door_lot')) or (x > 16.0 and grp in ('yard', 'fence_shop')) or \
           (grp == 'in' and LD_APRON[0] < x < LD_APRON[2] and y > LD_APRON[1] and z < .05)
for (grp, mat), bm in ACC.items():
    for v in bm.verts:
        x, y, z = v.co
        if -36.45 < x < 16.35 and -35.95 < y < -11.42 and z > .005 and not lot_ok(grp, x, y, z): LOT_BAD.append((grp, mat, (round(x, 2), round(y, 2), round(z, 2)))); break
for name, cb in COLS:
    xs = [v.co.x for v in cb.verts]; ys = [v.co.y for v in cb.verts]
    if min(xs) < 16.0 and max(xs) > -36.45 and min(ys) < -11.7 and max(ys) > -35.95: LOT_BAD.append(('col', name, (round(min(xs), 2), round(min(ys), 2))))
for b in LOT_BAD: print('GRUNDSTÜCK BELEGT:', b)
log('Grundstück Süd frei' if not LOT_BAD else f'{len(LOT_BAD)} Objekte im Grundstück Süd')
# Prüfung: Zufahrt vom Grundstückstor (x 16,4, y −18,4…−13,2) geradeaus nach Osten und weiter nach Norden bis zum Lkw-Fahrweg 1 (y −7,58) frei:
# keine Geometrie über 0,45 m (Gras darf), keine col
GATE_BAD = []; GATE_R = [(16.45, 26.0, -17.6, -14.0), (18.5, 26.0, -14.0, -7.58)]
def gate_hit(x, y): return any(a < x < b and c < y < d for a, b, c, d in GATE_R)
for (grp, mat), bm in ACC.items():
    if grp not in ('yard', 'far', 'fence_shop'): continue
    for v in bm.verts:
        if .45 < v.co.z < 4.3 and gate_hit(v.co.x, v.co.y): GATE_BAD.append((grp, mat, tuple(round(c, 2) for c in v.co))); break
for name, cb in COLS:
    xs = [v.co.x for v in cb.verts]; ys = [v.co.y for v in cb.verts]
    if any(min(xs) < b and max(xs) > a and min(ys) < d and max(ys) > c for a, b, c, d in GATE_R): GATE_BAD.append(('col', name, (round(min(xs), 2), round(min(ys), 2))))
for b in GATE_BAD: print('ZUFAHRT BELEGT:', b)
log('Zufahrt Grundstückstor frei' if not GATE_BAD else f'{len(GATE_BAD)} Zufahrt-Konflikte')

# ---------------------------------------------------------------- Objekte bauen
log('Objekte')
hall = root('hall', kind='hall', size=json.dumps([32, 22]), floor=0.0)
OBJ = {}; ANXP = []; FSHP = []; DYP = []; DLP = []
for (grp, mat), bm in ACC.items():
    me = bpy.data.meshes.new(f'hall_{grp}_{mat}'); bm.to_mesh(me); bm.free()
    if grp == 'fence_shop':
        me.materials.append(M(mat)); o = bpy.data.objects.new(me.name, me); bpy.context.scene.collection.objects.link(o); FSHP.append(o); continue
    if grp == 'annex':
        me.materials.append(M(mat)); o = bpy.data.objects.new(me.name, me); bpy.context.scene.collection.objects.link(o); ANXP.append(o); continue
    if grp in ('door_yard', 'door_lot'):
        me.materials.append(M(mat)); o = bpy.data.objects.new(me.name, me); bpy.context.scene.collection.objects.link(o); (DYP if grp == 'door_yard' else DLP).append(o); continue
    me.materials.append(M(mat))
    o = bpy.data.objects.new(me.name, me); bpy.context.scene.collection.objects.link(o); o.parent = hall
    o['grp'] = grp
    OBJ[(grp, mat)] = o
ACC.clear()
# annex_wall: ein Mesh, Ursprung oben Mitte der Öffnung (Spiel fährt es hoch / blendet es aus), Kind von hall
# fence_shop: Zaunfeld in der Lücke für den Laden, Ursprung unten Mitte, Kind von hall (Spiel blendet es beim Kauf von shop aus)
FSH = join(FSHP, 'hall.fence_shop'); FSH_O = Vector(((SHOP_GAP[0] + SHOP_GAP[1]) / 2, -20.0, 0.0))
FSH.data.transform(Matrix.Translation(-FSH_O)); FSH.location = FSH_O; FSH.parent = hall
FSH['part'] = 'fence_shop'; FSH['hide_if'] = 'shop'
ANX = join(ANXP, 'annex_wall'); ANX_O = Vector((-16.0, ANX_C, ANX_H))
ANX.data.transform(Matrix.Translation(-ANX_O)); ANX.location = ANX_O; ANX.parent = hall
ANX['part'] = 'annex_wall'; ANX['w'] = ANX_Y1 - ANX_Y0; ANX['h'] = ANX_H; ANX['upgrade'] = 'hall2'
# door_yard: Blatt der Personentür, Ursprung = Drehpunkt (Band außen, Nordseite), Drehachse z, öffnet um +open rad (nach außen, halldoor.js)
DY = join(DYP, 'hall.door_yard'); DY_O = Vector((HX_, HY_, 0.0))
DY.data.transform(Matrix.Translation(-DY_O)); DY.location = DY_O; DY.parent = hall
DY['part'] = 'door_yard'; DY['axis'] = 'z'; DY['open'] = 1.62; DY['w'] = PD1 - PD0; DY['h'] = PDH
# door_lot: Blatt der Grundstückstür (Büro-Südwand), Ursprung = Drehpunkt (Band außen, Ostseite), öffnet um +open rad nach außen (Süden);
# lock_until: abgeschlossen, bis der Ausbau lot_south gekauft ist (halldoor.js)
DL = join(DLP, 'hall.door_lot'); DL_O = M_LD @ Vector((HX_, HY_, 0.0))
DL.data.transform(Matrix.Translation(-DL_O)); DL.location = DL_O; DL.parent = hall
DL['part'] = 'door_lot'; DL['axis'] = 'z'; DL['open'] = 1.62; DL['w'] = LD1 - LD0; DL['h'] = LDH; DL['lock_until'] = 'lot_south'
tris = {'annex': sum(len(p.vertices) - 2 for p in ANX.data.polygons)}
for (grp, mat), o in OBJ.items():
    n = sum(len(p.vertices) - 2 for p in o.data.polygons); tris[grp] = tris.get(grp, 0) + n
log('Dreiecke je Gruppe:', tris, 'gesamt', sum(tris.values()))
if '--tris' in ARGS:  # Diagnose: größte Teil-Meshes
    for (g_, m_), o_ in sorted(OBJ.items(), key=lambda kv: -sum(len(p.vertices) - 2 for p in kv[1].data.polygons))[:140]:
        print('  TRIS', g_, m_, sum(len(p.vertices) - 2 for p in o_.data.polygons))

# ---------------------------------------------------------------- AO (ein gemeinsamer Bake, Glas/Leuchtflächen werfen keinen Schatten)
glassy = {'glass', 'light_warm', 'hall_red_lamp', 'hall_exit', 'hall_window_l', 'hall_neon_b'}
if NOAO:
    for o in OBJ.values(): white_ao(o)
    white_ao(ANX)
    white_ao(FSH); white_ao(DY); white_ao(DL)
else:
    log('AO-Bake …')
    ANX.hide_render = True
    bake_all([o for (g, m), o in OBJ.items() if m not in glassy and g != 'far'], dist=1.5)
    ANX.hide_render = False
    bake_all([ANX], dist=.4)
    bake_all([FSH], dist=.4); bake_all([DY], dist=.3); bake_all([DL], dist=.3)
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
    *[(f'spot_rack_{n}', (x, RK_YC, 0), rz, {'aisle': a}) for n, x, rz, a in RACKS],
    ('spot_bench_1', (1.65, -10.25, 0), pi, {}), ('spot_bench_2', (5.3, -10.25, 0), pi, {}),     # Vorschlag A: Werkstatt mit 2,2 m Arbeitsfläche davor
    ('spot_pack_1', (13.0, -3.0, 0), -pi / 2, {}), ('spot_pack_2', (13.0, 3.0, 0), -pi / 2, {}), ('spot_pack_3', (13.0, -9.4, 0), -pi / 2, {}),
    ('spot_desk', (-13.9, -8.0, 0), 0.0, {}), ('spot_safe', (-15.5, -10.1, 0), pi / 2, {}),
    ('spot_chute', (PC.x, PC.y, 0), pi / 2, {'mouth': 3.2, 'ceil': CH_Z}),
    ('spot_pad', (PC.x, PC.y, 0), pi / 2, {'r': PR}),
    ('spot_pegwall_1', (-8.0, -10.43, 0), pi, {}), ('spot_pegwall_2', (-2.67, -10.43, 0), pi, {}),
    ('spot_range', (RANGE_X, 9.3, 0), -pi / 2, {'len': 8.0, 'bay': json.dumps([RX0, RY0, RX1, 10.94])}),
    ('spot_neon', (-5.33, -10.84, 3.9), pi, {}),
]
for n, yc in enumerate(DOORS_Y, 1):
    SPOTS.append((f'spot_bay_{n}', (21.2, yc, 0), 0.0, {}))
    SPOTS.append((f'spot_shutter_{n}', (15.73, yc, 3.6), -pi / 2, {'w': 3.6, 'h': 3.6}))
SPOTS.append(('spot_gate', (41.6, YG - 4.6, 0), 0.0, {}))      # Rundumleuchte des Spiels (x + 0,4; y + 4,6; 2,6 m Mast) sitzt so auf dem Nordpfosten der Einfahrt
# Schaltpult des Lieferschachts (p_chute_panel): südlich vor dem Geländer der Abladefläche, Bedienseite nach Süden zum Spieler.
# Leicht nach Osten gedreht: vom Standplatz (Marke m_stand, 0,85 m davor) liegen Schachtmündung und Haufen ~28° links vom Pult,
# der Blick geht an der Instrumentenbrücke vorbei über die Pultecke; Hebel rechts. Rückseite ≥ 0,15 m vor dem Geländer,
# Abstand zum Laufweg C0–ST (y ≈ −2,2) ≥ 0,8 m, Band/Tore/Eingang (Ostseite) bleiben frei.
SPOTS.append(('spot_chute_panel', (-10.85, -0.95, 0), -0.2, {}))
# Vorschlag A: Füllplätze Holzkisten (Marke = Kistenmitte, lokale −y = Vorderseite zum Quergang im Süden, Stapler nimmt von der Nordachse),
# Leerkisten-Platz dahinter, Paletten-Bereitstellung, Leergut (Gitterbox am Fußweg West), Recycling-Station (Einwurf zum Fußweg Süd),
# Packroboter-Arme hinter den Packplätzen an der Wand
for k_, (fx, word, title) in FILLS.items():
    SPOTS.append((f'spot_fill_{k_}', (fx, FILL_Y, 0), 0.0, {'foot': json.dumps([1.5, 1.1]), 'area': json.dumps([fx - 1.3, 1.45, fx + 1.3, 4.3])}))
    SPOTS.append((f'spot_fill_{k_}_spare', (fx, FILL_SPARE_Y, 0), 0.0, {}))
for i, x in enumerate(STAGE, 1): SPOTS.append((f'spot_stage_{i}', (x, STAGE_Y, 0), pi / 2, {'pallet': 1}))
SPOTS.append(('spot_returns', (-7.5, -1.1, 0), -pi / 2, {'foot': json.dumps([1.0, .75])}))
SPOTS.append(('spot_recycle', (-3.6, -5.35, 0), pi, {'foot': json.dumps([1.6, 1.2]), 'stand': 1.0}))   # westlich vor der Werkstatt (Westdurchgang 3,5 m), Einwurf nach Norden zum Fußweg Süd
# Geheimraum (Vault-Agent): Raummitte am Boden, lokale +z (three) = Blender −y zeigt zur Geheimtür (Osten) → rz = π/2;
# w = Breite quer zur Blickrichtung (Nord–Süd 3,0 m), d = Tiefe (West–Ost 4,0 m), h = lichte Höhe
SPOTS.append(('spot_vault', ((VX0 + VX1) / 2, (VY0 + VY1) / 2, 0), pi / 2, {'w': VY1 - VY0, 'd': VX1 - VX0, 'h': VH, 'private': 1,
              'room': json.dumps([VX0, VX1, VY0, VY1, 0, VH])}))
SPOTS.append(('spot_vault_door', (-16.15, (VD0 + VD1) / 2, 0), pi / 2, {'w': VD1 - VD0, 'h': VDH, 'd': .42,
              't': .42, 'opening': json.dumps([-16.36, -15.94, VD0, VD1, 0, VDH])}))
# Personentür zum Hof: Mitte der Öffnung am Boden, +z (three) zeigt nach außen (Hof); Teil door_yard
SPOTS.append(('spot_door_yard', (16.15, (PD0 + PD1) / 2, 0), pi / 2, {'w': PD1 - PD0, 'h': PDH,
              'opening': json.dumps([15.94, 16.36, PD0, PD1, 0, PDH])}))
# Grundstückstür (Büro-Südwand): Mitte der Öffnung am Boden, +z (three) = Blender −y zeigt nach außen (Grundstück); Teil door_lot
SPOTS.append(('spot_door_lot', ((LD0 + LD1) / 2, -11.15, 0), 0.0, {'w': LD1 - LD0, 'h': LDH, 'lock_until': 'lot_south',
              'opening': json.dumps([LD0, LD1, -11.36, -10.94, 0, LDH]), 'apron': json.dumps(list(LD_APRON))}))
# Müllcontainer (Verteidigungs-Agent, 2,0 × 1,2 × 1,3 m, Deckel klappt nach hinten): Gehweg nördlich hinter dem Pflanzkübel, Rücken an der
# Wand des Nachbargebäudes, Front (+z three) nach Osten zum Hof; 4,75 m von der Personentür (verdeckt sie nicht), weit weg von Tor 3 und den Lkw-Spuren
SPOTS.append(('spot_dumpster', (17.0, 15.0, 0), pi / 2, {'w': 2.0, 'd': 1.2, 'h': 1.3, 'foot': json.dumps([2.0, 1.2])}))
# Putzecke (Verteidigungs-Agent: p_sink 0,62 × 0,5 m, Eimer + Mopp daneben): Südwand im Stichgang zwischen Werkstatt und Packplatz 3, Front nach Norden
SPOTS.append(('spot_sink', (9.6, -10.62, 0), pi, {'foot': json.dumps([1.5, .6])}))   # Ursprung = Beckenmitte (0,32 m vor der Wandfläche, wie der Ersatzplatz)
# Hallen-Ereignisse (EVENTS-HALL.md): Sicherungskasten Nordwand neben der Personaltür, Notleuchten über Fluchttüren/-wegen
SPOTS.append(('spot_fusebox', (-14.55, 10.88, 0), 0.0, {}))
for n_, at_, rz_ in ((1, (-12.4, 10.88, 2.55), 0.0), (2, (-15.88, -1.3, 2.7), pi / 2), (3, (15.88, 9.35, 2.45), -pi / 2), (4, (15.62, -3.0, 4.2), -pi / 2)):
    SPOTS.append((f'spot_emerg_{n_}', at_, rz_, {}))
# Pausenecke: Radio am Nordende des Tisches (Front zu den Stühlen), Torte in der Tischmitte, Whiteboard an der Westwand, Katzenkorb + Napf vor der Bürowand
SPOTS.append(('spot_radio_break', (TB.x, TB.y + .42, .76), 0.0, {}))
SPOTS.append(('spot_cake', (TB.x, TB.y - .02, .76), 0.0, {}))
SPOTS.append(('spot_whiteboard', (-15.93, -2.2, .6), pi / 2, {'w': 1.2, 'h': .8}))       # über Wasserspender und Mülleimer
SPOTS.append(('spot_catbed', (-12.6, -4.72, 0), 0.0, {}))
SPOTS.append(('spot_catbowl', (-12.55, -4.1, 0), 0.0, {}))
# Konsumgüter (consume.js / consume.glb): Automatenreihe am Geländer (Front −y zum Tisch), Küchenzeile, Westwand, Dart
SPOTS.append(('spot_fridge', (-15.63, -.935, 0), pi / 2, {}))   # an der Westwand, Front nach Osten (Rücken an der Wand)
SPOTS.append(('spot_vend_cig', (-14.11, -.88, 0), 0.0, {}))
SPOTS.append(('spot_vend_drink', (-13.19, -1.02, 0), 0.0, {}))
SPOTS.append(('spot_vend_snack', (-12.2, -1.02, 0), 0.0, {}))
SPOTS.append(('spot_coffee', (-15.68, (KC0 + KC1) / 2, .92), pi / 2, {}))
SPOTS.append(('spot_water', (-15.68, -1.88, 0), pi / 2, {}))   # 3 cm Luft zur Küchenzeile
SPOTS.append(('spot_dartboard', (-15.94, DART_Y, 0), pi / 2, {}))
SPOTS.append(('spot_oche', (OCHE_X, DART_Y, 0), pi / 2, {}))
SPOTS.append(('spot_whisky', (-11.4, -10.62, 1.32), pi / 2, {}))
SPOTS.append(('spot_firstaid', (.45, WS_Y1 + .055, 1.05), pi, {}))         # Erste-Hilfe-Wandschrank außen am Werkstattgitter, zum Fußweg Süd
# Büro: Radio oben auf dem Tresor
SPOTS.append(('spot_radio_office', (-15.5, -10.1, 1.5), pi / 2, {}))
for n_, yc_ in ((1, -3.0), (2, 3.0), (3, -9.4)): SPOTS.append((f'spot_packbot_{n_}', (14.45, yc_, 0), -pi / 2, {'pack': f'spot_pack_{n_}'}))
for name, at, rz, props in SPOTS: mark(name, at, hall, rz, **props)
# Stirnseiten-Schilder der Regale: Marke = Mitte des leeren Bilderrahmens (Bildfläche w × h, Vorderseite lokale −y = Süden, zum Quergang)
for name, at, pr in SIGNS: mark(name, at, hall, 0.0, **pr)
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
_cb = bx(L0 - .02, L1 + .02, PD0 + .01, PD1 - .01, 0, PDH); _cb.transform(Matrix.Translation(-DY_O))   # col des Türblatts (Kind des Teils, dreht mit)
_me = bpy.data.meshes.new('hall.door_yard.col_0'); _cb.to_mesh(_me); _cb.free()
_co = bpy.data.objects.new('hall.door_yard.col_0', _me); bpy.context.scene.collection.objects.link(_co); _co.parent = DY
_co['col'] = 1; _co['of'] = 'door_yard'; _co.hide_render = True; _co.display_type = 'WIRE'
_cb = bx(L0 - .02, L1 + .02, PD0 + .01, PD1 - .01, 0, PDH); _cb.transform(Matrix.Translation(-DL_O) @ M_LD)   # col des Grundstückstür-Blatts
_me = bpy.data.meshes.new('hall.door_lot.col_0'); _cb.to_mesh(_me); _cb.free()
_co = bpy.data.objects.new('hall.door_lot.col_0', _me); bpy.context.scene.collection.objects.link(_co); _co.parent = DL
_co['col'] = 1; _co['of'] = 'door_lot'; _co.hide_render = True; _co.display_type = 'WIRE'
for _nm, _bm in FENCE_SHOP_COL:                                  # col des Zaunfelds als Kind des Teils (Spiel entfernt ihn beim Kauf)
    _bm.transform(Matrix.Translation(-FSH_O)); _me = bpy.data.meshes.new('hall.fence_shop.col_0'); _bm.to_mesh(_me); _bm.free()
    _co = bpy.data.objects.new('hall.fence_shop.col_0', _me); bpy.context.scene.collection.objects.link(_co); _co.parent = FSH
    _co['col'] = 1; _co['of'] = 'fence_shop'; _co.hide_render = True; _co.display_type = 'WIRE'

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
    # Regale 3–6 (Gänge B und C): eine Linie quer vor den Gangmündungen, vom Rücken von Regal 2 bis an die Schießstand-Wand (Gang A frei)
    'z_racks': [(-4.9, 7.3, S_), (-2.5, 7.3, S_), (-.1, 7.3, S_), (2.3, 7.3, S_)],
    # Schießstand-Bucht: ein Feld vor dem Eingang (Lücke 3,5…5,7 m)
    'z_range': [(4.7, 7.3, S_)],
    # Werkstatt (Werkbank 2, Montageautomat, Mod-Roboter, Druckluft): Rechteck x 5,6…10,4, y −10,7…−5,9 an der Südwand
    # Vorschlag A: Ostteil der Werkstatt (Werkbank 2, Mod-Roboter, Druckluft); Linie x = WS_ZX zwischen den Werkbänken + Felder in Nord-/Ostdurchgang
    'z_workshop': [(WS_ZX, WS_Y0 + (WS_Y1 - WS_Y0) * (i + .5) / 3, W_, (WS_Y1 - WS_Y0) / 3) for i in range(3)] +
                  [((WS_GAP_N[0] + WS_GAP_N[1]) / 2, WS_Y1, N_, WS_GAP_N[1] - WS_GAP_N[0]), (WS_X1, (WS_GAP_E[0] + WS_GAP_E[1]) / 2, E_, WS_GAP_E[1] - WS_GAP_E[0])],
    # Tor 2 + Packplatz 2: Süd- und Westlinie, Schrägfeld bis an die Linie von z_dock3
    'z_dock2': [(14.15, -1.65, S_), (11.75, -1.65, S_), (10.55, -.45, W_), (10.55, 1.95, W_),
                diag((10.55, 3.15), endp((10.55, 3.15), .9), (-.4, 1))],
    # Tor 3 (y 4,2…7,8) + Packplatz 3 (Südost, y −10,5…−8,5): zwei Gruppen. Nordlinie bei y 6,45 bis an das Tor: zwischen ihr und der
    # Schießstand-Bucht bleibt ein Gang (≥ 1 m) zur Hoftür frei, auch ohne Ausbau (Leon 03.12.2026)
    'z_dock3': [(14.15, 4.2, S_), (11.75, 4.2, S_), (10.55, 5.325, W_, 2.25), (11.75, 6.45, N_), (14.4, 6.45, N_, 2.9),
                (15.55, 7.125, W_, 1.35),     # kurzes Feld vor dem Nordteil des Rolltors (Gang führt nicht ans geschlossene Tor)
                (11.9, -7.9, N_), (14.3, -7.9, N_), (10.7, -9.1, W_)],
    # Schauraum (beide Lochwände + Neon): Frontlinie vor den Lochwänden, Ostlinie bis zur Südwand; Westseite = Büro-Glaswand
    'z_showroom': [(-9.3, -8.45, N_), (-6.9, -8.45, N_), (-4.5, -8.45, N_), (-2.1, -8.45, N_), (-.9, -9.65, E_)],
}
for zid, fl in ZONES.items():
    for i, (x, y, rz, *L_) in enumerate(fl, 1): mark(f'zone_{zid}_{i}', (x, y, 0), hall, rz, zone=zid, len=round(L_[0] if L_ else 2.4, 3))

# Maschinen- und Parkplätze (rz wie bei allen Marken: Bedienseite = lokale −y; foot = [Breite lokal x, Tiefe lokal y] freigehaltene Grundfläche)
BELT = [(-12.3, 3.9), (-12.3, 1.3)]                                 # Vorschlag A: gerade Nord → Süd unter der Schachtmündung, Sortierer am Südende im Käfig
for i, (x, y) in enumerate(BELT):
    nx, ny = BELT[min(i + 1, len(BELT) - 1)]; px, py = BELT[max(i - 1, 0)]
    dx, dy = (nx - x, ny - y) if i < len(BELT) - 1 else (x - px, y - py)
    mark(f'spot_belt_{i}', (x, y, 0), hall, math.atan2(dy, dx), top=.8, w=.7,
         kind='start' if i == 0 else 'end' if i == len(BELT) - 1 else 'corner')
LOADERS = {1: ('spot_pack_3', -8.5, LOAD_Y1[1]), 2: ('spot_pack_1', -2.2, LOAD_Y1[2]), 3: ('spot_pack_2', 3.8, LOAD_Y1[3])}   # an der Torlaibung, Geländer zur Torgasse
LOAD_X1 = 15.6
for bay, (pk, y0, y1) in LOADERS.items():
    pts = [(13.0, y0), (13.0, y1), (LOAD_X1, y1)]
    for i, (x, y) in enumerate(pts):
        a = pts[min(i + 1, 2)]; b = pts[max(i - 1, 0)]
        dx, dy = (a[0] - x, a[1] - y) if i < 2 else (x - b[0], y - b[1])
        mark(f'spot_loader_{bay}_{i}', (x, y, 0), hall, math.atan2(dy, dx), top=.8, w=.7, bay=bay, pack=pk,
             kind='start' if i == 0 else 'end' if i == 2 else 'corner')
MACH = [
    ('spot_sorter', (-12.3, .6, 0), -pi / 2, {'foot': [1.4, 1.2], 'top': .8}),          # Vorschlag A: im Käfig am Bandende, Durchlauf lokal +x (= Süden), Auswurf nach Osten
    ('spot_assembler', (1.7, -5.8, 0), 0.0, {'foot': [2.0, 1.4]}),                       # Trichter (lokal x −0,7) bei x 1,0 = Abwurf des späteren Zubringerbands A2
    ('spot_modbot', (5.1, -5.8, 0), 0.0, {'foot': [2.4, 1.6], 'reach': 1.3}),            # IN-Ablage zum Montage-Automaten, 1,2 m Gang dazwischen
    ('spot_air', (7.85, -10.55, 0), pi, {'foot': [.6, .6]}),
    ('spot_jig', (.03, -8.88, 0), pi / 2, {'foot': [1.3, .6]}),                          # Mod-Lehre: eigener Platz an der Westwand (Westteil, ohne Bauzaun)
    ('spot_server', (-15.38, -6.75, 0), pi / 2, {'foot': [.7, 1.0]}),
    ('spot_forklift', (-5.75, 3.65, 0), 0.0, {'foot': [3.9, 1.2]}),                       # Parkplatz Halle 1 (nach Kauf von Halle 2: spot_forklift_h2 an der Ladestation)
    ('spot_cart', (-5.55, 1.95, 0), 0.0, {'foot': [.6, .6]}),                            # Front nach Süden zum Fußweg (vorher nach Osten: schob den Palettenstapel um)
    ('spot_jack', (-6.85, 2.15, 0), 0.0, {'foot': [1.6, .7]}),
    ('spot_pallets', (-4.4, 2.15, 0), pi / 2, {'foot': [1.2, .8], 'n': 6}),
]
for i, (x, y, rz) in enumerate(STAFF, 1): MACH.append((f'spot_staff_{i}', (x, y, 0), rz, {'pose': 'sit', 'seat': .46}))
for name, at, rz, pr in MACH: mark(name, at, hall, rz, **pr)

# Laufwege-Netz: nav_<n>, Prop links = JSON-Liste der Nachbarn (beidseitig), station = was hier bedient wird, zone = gesperrt bis Ausbau
NAV = [  # key, (x, y), station, zone   (Reihenfolge = Nummer nav_<i>: bestehende Schlüssel behalten ihre Nummer – shop.glb nutzt nav_60/61, hall2.glb nav_7)
    ('C1', (-8.67, 2.6), None, None), ('PAD', (-10.6, 2.6), 'pad', None), ('G', (-9.12, 5.95), None, None),
    ('SO', (-10.4, .75), 'sorter', None), ('N1', (-10.1, 8.0), None, None), ('W1', (-14.0, 8.2), None, None),
    ('SD', (-13.0, 9.9), 'spawn', None), ('HX', (-15.25, ANX_C), 'hall2', 'hall2'),
    # Regalzone: Gangmündungen an der Nordachse (Zebrastreifen), Gang A frei, Gänge B/C hinter dem Bauzaun
    ('XA', (AISLES['A'], 6.0), None, None), ('R1', (AISLES['A'] - .4, RK_YC), 'rack_1', None), ('R2', (AISLES['A'] + .4, RK_YC), 'rack_2', None),
    ('XB', (AISLES['B'], 6.0), None, None), ('GB', (AISLES['B'], 8.1), None, 'z_racks'),
    ('R3', (AISLES['B'] - .4, RK_YC), 'rack_3', 'z_racks'), ('R4', (AISLES['B'] + .4, RK_YC), 'rack_4', 'z_racks'),
    ('XC', (AISLES['C'], 6.0), None, None), ('GC', (AISLES['C'], 8.1), None, 'z_racks'),
    ('R5', (AISLES['C'] - .4, RK_YC), 'rack_5', 'z_racks'), ('R6', (AISLES['C'] + .4, RK_YC), 'rack_6', 'z_racks'),
    ('PS', (-8.67, .6), None, None),
    ('C3b', (-.85, 3.0), None, None), ('C2', (-5.0, .6), None, None), ('C3', (CONN[0], .6), None, None), ('C4', (CONN[1], .6), None, None),
    ('C5', (10.0, .6), None, None), ('C6', (10.0, 5.9), None, None), ('RGo', (4.6, 6.2), None, None), ('RG', (4.6, 8.6), 'range', 'z_range'),
    ('C0', (-8.67, -2.0), None, None), ('ST', (-12.2, -2.4), 'staff', None), ('OD', (-11.7, -3.7), None, None),
    ('OI', (-11.7, -6.8), 'office', None), ('OF', (-12.5, -9.4), None, None), ('DK', (-13.9, -9.75), 'desk', None),
    ('SF', (-14.4, -10.05), 'safe', None), ('SV', (-14.35, -6.75), 'server', None),
    ('SR', (-5.33, -6.2), None, None), ('PW1', (-8.0, -9.45), 'pegwall_1', 'z_showroom'), ('PW2', (-2.67, -9.45), 'pegwall_2', 'z_showroom'),
    ('SB', (CONN[0], -3.67), None, None), ('B1', (1.65, -9.1), 'bench_1', None), ('K', (CONN[1], -3.67), None, None),
    ('ASM', (1.75, -7.35), 'assembler', None), ('B2', (5.3, -9.1), 'bench_2', 'z_workshop'),
    ('AIR', (7.5, -9.6), 'air', 'z_workshop'), ('MB', (5.1, -7.35), 'modbot', 'z_workshop'),
    ('Q', (10.0, -3.67), None, None), ('P1', (11.75, -3.0), 'pack_1', None), ('J', (12.0, -5.0), None, None),
    ('T1', (14.3, -6.0), 'dock_1', None), ('O1', (17.0, -6.0), 'bay_1', None), ('P3', (11.75, -9.4), 'pack_3', 'z_dock3'),
    ('D2', (11.75, .6), None, 'z_dock2'), ('P2', (11.75, 3.0), 'pack_2', 'z_dock2'), ('T2', (14.3, 0.0), 'dock_2', 'z_dock2'),
    ('O2', (17.0, 0.0), 'bay_2', 'z_dock2'), ('D3', (11.6, 5.7), None, 'z_dock3'), ('T3', (14.3, 6.0), 'dock_3', 'z_dock3'),
    ('O3', (17.0, 6.0), 'bay_3', 'z_dock3'),
    # Hof: Gehwege seitlich der Fahrwege (Süd: zum Bürocontainer/zur Einfahrt, Nord: zum Transporter)
    ('YS0', (18.1, -9.0), None, None), ('YS1', (27.0, -9.0), None, None), ('YS2', (35.4, -9.0), None, None), ('YG', (40.6, -9.2), None, None),
    ('YN0', (18.1, 9.0), None, 'z_dock3'), ('YN1', (25.0, 9.7), None, 'z_dock3'), ('YN2', (31.5, 10.0), None, 'z_dock3'),
    # Vorschlag A (neu): Fußweg Süd, Quergang Mitte, Überweg Mitte, Werkstatt-Durchgänge
    ('SW', (-6.5, -3.67), None, None), ('CM', (-.85, .6), None, None), ('XM', (-.85, 6.0), None, None),
    ('WG', (-1.3, -7.45), None, None), ('NO', (7.35, -3.67), None, None), ('NI', (7.35, -5.3), None, 'z_workshop'),
    ('EG', (7.6, -6.7), None, 'z_workshop'), ('EO', (10.0, -6.7), None, None),
    # Geheimraum: Knoten vor der Öffnung (Büro) + Raummitte; Sackgasse (nie Durchgang), Station 'vault' (Razzia geht nicht hinein)
    ('VD', (-15.3, (VD0 + VD1) / 2), 'vault_door', None), ('VT', ((VX0 + VX1) / 2, (VD0 + VD1) / 2), 'vault', None),
    # Personentür zum Hof: innen im Streifen hinter der Schießstand-Bucht, außen auf dem Gehweg; von Anfang an offen (keine Zone)
    ('DI', (15.2, 10.25), 'door_yard', None), ('DS', (14.75, 8.75), None, None), ('DO', (17.3, 10.25), 'door_yard', None),
    ('DU', (18.75, 13.6), 'dumpster', None),
    # Gang zur Hoftür zwischen Bauzaun Tor 3 (y 6,45) und Schießstand-Bucht (y 7,6)
    ('DW', (10.2, 7.0), None, None), ('DA', (12.3, 7.0), None, None),
    # Grundstückstür (Büro-Südwand): innen vor der Tür (vom Büro-Knoten OF), außen auf dem Kiesstreifen; außen gesperrt bis lot_south
    ('LI', (-14.2, -10.35), 'door_lot', None), ('LO', ((LD0 + LD1) / 2, -12.3), 'door_lot', 'lot_south'),
]
EDGES = ('C1-PAD C1-G C1-PS PS-C0 PS-C2 G-N1 G-XA N1-W1 W1-SD W1-HX PAD-SO '
         'XA-R1 XA-R2 XA-XB XB-GB GB-R3 GB-R4 XB-XM XM-XC XC-GC GC-R5 GC-R6 XC-RGo RGo-RG RGo-C6 '
         'C2-C3 C3-CM CM-C4 CM-C3b C3b-XM C4-C5 C5-C6 C3-SB C4-K '
         'C0-ST C0-OD ST-OD OD-OI OI-OF OF-DK DK-SF OI-SV '
         'C0-SW SW-SB SB-K K-NO NO-Q SW-SR SR-PW1 SR-PW2 SR-WG WG-ASM ASM-B1 '
         'NO-NI NI-EG EG-MB MB-B2 EG-AIR EG-EO EO-Q EO-J '
         'C5-Q Q-P1 P1-J J-T1 T1-O1 J-P3 C5-D2 D2-P2 D2-T2 T2-O2 C6-D3 D3-T3 T3-O3 '
         'O1-YS0 YS0-YS1 YS1-YS2 YS2-YG O3-YN0 YN0-YN1 YN1-YN2 '
         'DK-VD VD-VT T3-DS DS-DI DI-DO DO-YN0 DO-DU YN0-DU C6-DW DW-DA DA-DS RGo-DW OF-LI LI-LO').split()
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

# ---------------------------------------------------------------- hall_free.json: Flächen, die Deko (decor.glb) nicht belegen darf (Blender-Achsen)
def _foot_rect(at, rz, x0, x1, y0, y1, m=.1):
    c, s_ = math.cos(rz), math.sin(rz); P = [(at[0] + x * c - y * s_, at[1] + x * s_ + y * c) for x in (x0, x1) for y in (y0, y1)]
    return [round(min(p[0] for p in P) - m, 2), round(min(p[1] for p in P) - m, 2), round(max(p[0] for p in P) + m, 2), round(max(p[1] for p in P) + m, 2)]
FREE = []
def free(name, r): FREE.append({'name': name, 'r': [round(v, 2) for v in r]})
for a, ax in AISLES.items(): free(f'aisle_{a}', (ax - 1.2, GY - .15, ax + 1.2, 10.94))
free('vault', (VX0 - VT - .7, VY0, VX1, VY1 + VT + .7)); free('vault_door', (-15.94, VD0 - .3, -14.6, VD1 + .3))
free('door_yard', (13.6, PD0 - 1.2, 15.94, 10.94)); free('door_aisle', (10.55, 6.55, 13.6, 7.55)); free('door_yard_out', (16.36, PD0 - .5, 19.0, 13.0))
free('door_lot', (LD0 - .25, -10.94, LD1 + .3, -9.5)); free('door_lot_out', LD_APRON)      # Grundstückstür: innen vor der Tür, außen 3 × 3 m
free('north_axis', (-9.6, NA_Y0, 16.0, NA_Y1)); free('dock_zone', (DZ_X0, -7.8, DZ_X1, NA_Y0))          # Vorschlag A: Stapler-Fahrwege
free('walk_west', (FW_X0, -3.9, FW_X1, NA_Y0)); free('walk_south', (-8.0, FS_Y0, DZ_X0, FS_Y1)); free('walk_mid', (FW_X1, CO_Y0, DZ_X0, CO_Y1))
for c in CONN: free(f'walk_conn_{c}', (c - .75, FS_Y1, c + .75, CO_Y0))
free('workshop', (WS_X0 - .1, WS_Y0, WS_X1 + .1, WS_Y1 + .1)); free('parking_h1', PARK[0:1] + PARK[2:3] + PARK[1:2] + PARK[3:4])
for k_, (fx, *_r) in FILLS.items(): free(f'fill_{k_}', (fx - 1.3, 1.45, fx + 1.3, 4.3))
free('staging', (STAGE[0] - .7, 1.45, STAGE[-1] + .7, 4.3))
for i, (x, y) in enumerate(A2_POSTS): free(f'a2_post_{i}', (x - .35, y - .35, x + .35, y + .35))          # Zubringerband A2: Stützen
free('a2_steep', (A2_STEEP[0][0] - .2, A2_STEEP[0][1] - .5, A2_STEEP[1][0] + .2, A2_STEEP[1][1] + .5))
free('recycle_stand', (-4.4, -4.75, -2.8, -3.75)); free('returns_stand', (-8.6, -1.6, -7.8, -.6))
for bay, y1 in LOAD_Y1.items(): free(f'gate_lane_{bay}', (13.4, y1 + .4, 16.0, y1 + .45 + 2.8))
for i, (xa, xb) in enumerate(GUARDS): free(f'rack_end_{i}', (xa - .1, GY - .4, xb + .1, GY + .15))
free('drop_zone', (-15.94, RS - .25, RE + .25, RN + .25)); free('drop_zone_ne', (-10.8, 3.9, -9.4, 5.9))
free('chute_panel_stand', (-11.45, -2.25, -10.1, -.3))
free('break_vend', (-15.3, -1.95, -11.72, -1.45)); free('dart_lane', (-15.86, DART_Y - .32, -13.1, DART_Y + .32))   # vor den Automaten / Wurfbahn freihalten
free('yard', (16.36, -20.0, 42.0, 20.0)); free('truck_lanes', (16.36, LANES[0][0], LANE_X1, LANES[-1][1]))
FK = {'rack': (-1.59, 1.59, -.455, .455), 'bench': (-1.7, 1.7, -1.4, .5), 'pack': (-1.05, 1.1, -1.3, .62), 'desk': (-.805, .805, -1.037, .405),
      'safe': (-.467, .485, -1.0, .353), 'pegwall': (-1.6, 1.6, -1.0, .45), 'range': (-.86, .86, -3.87, 3.85), 'bay': (-3.8, 3.8, -1.6, 1.6),
      'spawn': (-.6, .6, -.6, .6), 'neon': (-1.9, 1.9, -.2, .2), 'chute': (-PR, PR, -PR, PR)}
for name, at, rz, pr in SPOTS + MACH:
    k = 'chutepanel' if name == 'spot_chute_panel' else name.split('_')[1]
    if k == 'shutter': free(name, (at[0] - 1.9, at[1] - 1.9, at[0] + .3, at[1] + 1.9)); continue
    if k in ('chutepanel', 'neon'): continue          # Neon hängt in 3,9 m an der Wand, Boden darunter bleibt frei
    if k in FK: free(name, _foot_rect(at, rz, *FK[k]))
    elif pr.get('foot'): fw, fd = json.loads(pr['foot']) if isinstance(pr['foot'], str) else pr['foot']; free(name, _foot_rect(at, rz, -fw / 2, fw / 2, -fd / 2 - .6, fd / 2))
    elif name.startswith('spot_staff'): free(name, _foot_rect(at, rz, -.35, .35, -.6, .35))
for grp, pts in (('belt', BELT),) + tuple((f'loader_{b}', [(13.0, y0), (13.0, y1), (LOAD_X1, y1)]) for b, (pk, y0, y1) in LOADERS.items()):
    for (ax_, ay_), (bx_, by_) in zip(pts, pts[1:]): free(f'{grp}', (min(ax_, bx_) - .45, min(ay_, by_) - .45, max(ax_, bx_) + .45, max(ay_, by_) + .45))
for zid, fl in ZONES.items():
    for i, (x, y, rz, *L_) in enumerate(fl, 1): hl = (L_[0] if L_ else 2.4) / 2 + .05; free(f'zone_{zid}_{i}', _foot_rect((x, y), rz, -hl, hl, -.35, .35, 0))
DECO_KEEP = (-10.45, -8.1, -8.0, -3.9)                    # Büro/Lounge-Deko des Deko-Agenten: nicht sperren
def _hits_deco(a, b):
    for t in [i / 20 for i in range(21)]:
        x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
        if DECO_KEEP[0] < x < DECO_KEEP[2] and DECO_KEEP[1] < y < DECO_KEEP[3]: return True
    return False
POS = {k: p for k, p, *_r in NAV}; PATHS = []
for e in EDGES:
    a, b = e.split('-')
    if _hits_deco(POS[a], POS[b]): continue
    PATHS.append({'name': f'{NAVN[a]}-{NAVN[b]}', 'p': [round(POS[a][0], 2), round(POS[a][1], 2), round(POS[b][0], 2), round(POS[b][1], 2)], 'w': 1.2})
with open(os.path.join(HERE, 'hall_free.json'), 'w') as fh_:
    json.dump({'info': 'Crate & Caliber – Flächen, die Deko (decor.glb) NICHT belegen darf. Blender-Achsen (x Ost, y Nord), Meter, Hallenboden z = 0. '
               'rects: [x0, y0, x1, y1] (achsparallel, inkl. Arbeitsfläche vor Möbeln/Maschinen). paths: nav-Kanten als Strecken mit Breite w (Gang ≥ 1,2 m). '
               'Erzeugt von crate/blender/b_hall.py.', 'rects': FREE, 'paths': PATHS}, fh_, indent=1)
log(len(FREE), 'freie Flächen,', len(PATHS), 'Wege → hall_free.json')
with open(os.path.join(HERE, 'hall_doors.json'), 'w') as fh_:      # für b_estate.py (Hecken/Laternen vor der Tür weglassen)
    json.dump({'info': 'Crate & Caliber – Personentüren von hall.glb nach außen (Blender-Achsen x Ost, y Nord, Meter). x0/x1 = lichte Öffnung, '
               'y = Innenkante Südwand, h = lichte Höhe, apron = außen freizuhaltende Fläche [x0, y0, x1, y1]. Erzeugt von crate/blender/b_hall.py.',
               'door_lot': {'x0': LD0, 'x1': LD1, 'y': -11.0, 'h': LDH, 'apron': [round(v, 2) for v in LD_APRON], 'wall_out': -11.36,
                            'hinge': 'east', 'opens': 'out'}}, fh_, indent=1)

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
PROPMAP = {'rack': 'p_rack', 'bench': 'p_workbench', 'pack': 'p_packlow', 'desk': 'p_desk', 'safe': 'p_safe', 'chute': 'p_chute',
           'pegwall': 'p_pegwall', 'range': 'p_range', 'bay': 'p_truck', 'shutter': 'p_shutter', 'neon': 'p_neon', 'chutepanel': 'p_chute_panel'}
pp = os.path.join(ASSETS, 'props.glb')
if os.path.exists(pp):
    before = set(bpy.data.objects)
    for fn in ('props.glb', 'bench.glb', 'auto.glb'):
        if os.path.exists(os.path.join(ASSETS, fn)): bpy.ops.import_scene.gltf(filepath=os.path.join(ASSETS, fn))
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
# Platzhalter nur für die Vorschau: Bauzaunfelder (orange Plane), Band + Sortierer, nav-Netz (Draufsicht)
PREVX = []; PFEN = []
def fencevis(v):
    for o in PFEN: o.hide_render = not v
M_F, M_T = pmat('fence', '#9aa0a6'), pmat('tarp', '#e8762b')
for zid, fl in ZONES.items():
    for x, y, rz, *_L in fl:
        for b, m in ((bx(-1.18, 1.18, -.015, .015, 1.95, 2.0), M_F), (bx(-1.15, 1.15, -.01, 0, .3, 1.8), M_T), (bx(-1.2, -1.1, -.03, .03, 0, 2.0), M_F), (bx(1.1, 1.2, -.03, .03, 0, 2.0), M_F)):
            b.transform(Matrix.Translation((x, y, 0)) @ Matrix.Rotation(rz, 4, 'Z')); PREVX.append(pobj('_fence', b, m)); PFEN.append(PREVX[-1])
if 'p_sorter' in (proots if os.path.exists(pp) else {}):
    c = dup(proots['p_sorter']); c.matrix_world = Matrix.Translation((-12.3, .6, 0)) @ Matrix.Rotation(-pi / 2, 4, 'Z'); PREAL.extend(x for x in walk(c) if x.type == 'MESH' and 'col' not in x.name)
M_B = pmat('belt', '#2a6fd6')
for (ax_, ay_), (bx_, by_) in zip(BELT, BELT[1:]):
    d = Vector((bx_ - ax_, by_ - ay_)); L = d.length; b = bx(-.35, L + .35, -.35, .35, .68, .8); b.transform(Matrix.Translation((ax_, ay_, 0)) @ Matrix.Rotation(math.atan2(d.y, d.x), 4, 'Z'))
    PREVX.append(pobj('_belt', b, M_B))
NAVV = []
M_N, M_NZ = pmat('nav', '#ff1d1d'), pmat('navz', '#ff9a1d')
for m in (M_N, M_NZ):
    b_ = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b_.inputs['Emission Color'].default_value = b_.inputs['Base Color'].default_value; b_.inputs['Emission Strength'].default_value = 2.0
POSZ = {k: (p, z) for k, p, st_, z in NAV}
for e in EDGES:
    a, b = e.split('-'); (pa, za), (pb, zb) = POSZ[a], POSZ[b]
    NAVV.append(pobj('_nave', beam((pa[0], pa[1], .08), (pb[0], pb[1], .08), .08, .03), M_NZ if (za or zb) else M_N))
for k, (p, z) in POSZ.items(): NAVV.append(pobj('_navn', cyl(.16, .06, at=(p[0], p[1], .05), seg=10), M_NZ if z else M_N))
def navvis(v):
    for o in NAVV: o.hide_render = not v
navvis(False)
shot('hall-tore', (-3.0, -1.2, 1.65), (16, .5, 2.2))
shot('hall-schacht', (-2.5, -1.0, 1.65), (-14, 3.2, 2.6))
shot('hall-pult', (-10.56, -1.75, 1.65), (-12.3, 2.6, 1.2))                     # Blick vom Schaltpult auf Mündung und Haufen
shot('hall-pult-2', (-7.4, -3.6, 2.2), (-11.2, .2, .7))
shot('hall-buero', (-6.8, -2.6, 1.65), (-13.5, -8.5, 1.3))
shot('hall-regale', (-9.6, 5.3, 1.65), (1.5, 9.6, 1.4), lens=22)
shot('hall-regale-2', (AISLES['A'], 5.6, 1.65), (AISLES['A'], 11.0, 1.5), lens=24)
fencevis(False)
shot('hall-regale-3', (AISLES['B'] + .5, 6.0, 1.65), (AISLES['B'] - .4, 10.5, 1.8), lens=22)
shot('hall-regale-schild', (AISLES['A'] + .2, 6.1, 1.65), (-5.2, 7.55, 1.75), lens=28)
fencevis(True)
shot('hall-drop', (-7.6, 2.0, 1.75), (-13.6, 2.6, 1.2), lens=22)
shot('hall-hof', (34.0, -9.2, 1.65), (16, 1.5, 3.2), lens=22)
shot('hall-hof-2', (17.6, 2.6, 1.7), (44, -1.0, 2.6), lens=22)
shot('hall-hof-3', (24.0, -5.0, 1.7), (30.0, 22.0, 4.0), lens=22)
shot('hall-strasse', (43.4, -11.5, 1.7), (70.0, 12.0, 6.0), lens=22)
shot('hall-strasse-2', (48.0, 4.0, 1.7), (40.0, -40.0, 5.0), lens=24)
shot('hall-werkbank', (1.0, -2.5, 1.65), (9.5, -10.8, 1.2))
shot('hall-range', (0.5, 3.0, 1.65), (11, 10.5, 1.4))
shot('hall-schauraum', (-3.0, -4.0, 1.65), (-5.6, -11.0, 2.6))
shot('hall-spawn', (-13.0, 9.3, 1.65), (-11.0, -2.0, 1.2), stand=False)
navvis(True)
shot('hall-top', (0, -.001, 60), (0, 0, 0), res=(1400, 1000), roof=False, ortho=34.5, labels=True, sun=(.3, .2, .4))
shot('hall-top-hof', (13, -.001, 80), (13, 0, 0), res=(1400, 1000), roof=False, ortho=64, labels=True, sun=(.3, .2, .4))
navvis(False)
shot('hall-aussen', (62, -48, 24), (12, 0, 3), lens=30)
shot('hall-aussen-2', (70, 40, 30), (25, -2, 2), lens=28)
log('fertig')
