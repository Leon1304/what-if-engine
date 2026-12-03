# Crate & Caliber – woodcrate.glb: Holzkisten für Waffen und Munition (Lagerware, mit Stapler/Hubwagen fahrbar),
# Bodenmarkierung und Schild des Füllplatzes (Leon 02.12.2026: „Holzkisten für Waffen und Munition, mit dem Gabelstapler in Halle 2“).
#   /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python crate/blender/b_woodcrate.py [-- --nopreview]
#   danach (aus crate/): node tools/compress.mjs assets/woodcrate.glb
# Achsen Blender: x = Länge, y hinten (Vorderseite mit Schablonenschrift = −y), z oben. Ursprung jeder Wurzel = Mitte Unterseite.
#
# Wurzeln:
#   wcrate_w   Waffenkiste (5 Gewehre bis 1,1 m nebeneinander/in 2 Lagen), Innenraum 1,22 × 0,90 × 0,34 m
#   wcrate_a   Munitionskiste (12 Schachteln jeder Sorte, auch .50 BMG und 40 mm, in Lagen), Innenraum 0,78 × 0,54 × 0,44 m
#     Kinder: <name>.body (Bretter, Leisten, Streben, Eisenwinkel, Griffe, Kufen mit Gabeltaschen, Schablonenschrift, Brandzeichen, Splitter)
#             <name>.lid  (Teil 'lid', Ursprung = Scharnierlinie hinten oben, Achse x, Prop open = Öffnungswinkel)
#     Marken: m_inside (Mitte Innenboden; w, d, h = nutzbarer Innenraum) · m_fork (Mitte der Gabeltaschen vorn, Unterkante; w = Abstand der Taschen,
#             pw/ph = Taschenbreite/-höhe) · m_grip_l/m_grip_r (Seilgriffe) · m_label (Etikett vorn) · m_top (Deckel oben Mitte)
#     col: Kufen (je Kufe 3 Quader + Brücken über den Taschen), Boden, 4 Wände; Deckel: <name>.lid.col_0
#   wcrate_mark_w / wcrate_mark_a   Bodenmarkierung des Füllplatzes (Linien, Eckwinkel, Anfahrfeld mit Schraffur + Gabelpfeilen, Bodenschrift),
#                                    Ursprung = Kistenmitte; Marke m_sign = Standplatz des Schilds
#   wcrate_sign_w / wcrate_sign_a   Standschild (Fuß mit Gummipuffern, Vierkantrohr, Schild mit Schrift/Symbol); col: Fuß + Rohr
import os; __core__ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'core.py'); exec(compile(open(__core__).read(), __core__, 'exec'))

PAL.update({
    'wcr_wood':    ('#b98b57', .78, 0),     # Kiefer, frisch gehobelt
    'wcr_wood_l':  ('#c99d69', .78, 0),     # helleres Brett
    'wcr_wood_d':  ('#8f653b', .82, 0),     # Leisten / Kufen (älteres Holz)
    'wcr_grain':   ('#7d5631', .85, 0),     # Maserung, Astlöcher
    'wcr_raw':     ('#e0c394', .9, 0),      # frische Bruchkante (Splitter)
    'wcr_burn':    ('#3a2414', .9, 0),      # Brandzeichen
    'wcr_iron':    ('#3d3f42', .5, .7),     # Eisenwinkel, Bänder
    'wcr_nail':    ('#8a8d91', .4, .85),    # Nagel-/Nietköpfe
    'wcr_rope':    ('#b59a68', .95, 0),     # Hanfseil
    'wcr_ink':     ('#1d1c1a', .9, 0),      # Schablonenfarbe
    'wcr_yellow':  ('#d9a520', .7, 0),      # Farbband Munition
    'wcr_red':     ('#a3302a', .7, 0),
    'wcr_floor_y': ('#e8b422', .7, 0),      # Bodenfarbe (Markierung)
    'wcr_floor_k': ('#1e1e20', .75, 0),
    'wcr_floor_w': ('#e7e4da', .7, 0),
    'wcr_sign':    ('#f0c030', .55, 0),     # Schildblech
    'wcr_post':    ('#2c3036', .5, .6),
    'wcr_rubber':  ('#161718', .92, 0),
})

QUICK = '--nopreview' in ARGS
OPEN = -1.85    # Öffnungswinkel des Deckels (rx) – Prop open fürs Spiel
FONT_IMPACT = '/System/Library/Fonts/Supplemental/Impact.ttf'
FONT_DIN = '/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf'
H = math.pi / 2

# ================================================================ Hilfen (wie b_mods.py, eigene Kopie: keine Abhängigkeit)
def cb(sx, sy, sz, cx=0, cy=0, cz=0):
    """Quader sx × sy × sz mit Mittelpunkt (cx, cy, cz)."""
    return box(sx, sy, sz, at=(cx, cy, cz - sz / 2))

def rot(bm, rx=0, ry=0, rz=0, c=(0, 0, 0)):
    for ax, a in (('X', rx), ('Y', ry), ('Z', rz)):
        if a: bmesh.ops.rotate(bm, cent=c, matrix=Matrix.Rotation(a, 3, ax), verts=bm.verts)
    return bm

def orient(bm, facing):
    return {'+z': lambda: bm, '-z': lambda: rot(bm, rx=math.pi), '-y': lambda: rot(bm, rx=H), '+y': lambda: rot(bm, rx=-H),
            '+x': lambda: rot(bm, ry=H), '-x': lambda: rot(bm, ry=-H)}[facing]()

_FONTS = {}
def text(s, size, facing='-y', at=(0, 0, 0), font=FONT_IMPACT, align='CENTER', maxw=None, rz=0.0):
    """Flacher Schriftzug (Mesh), lesbar von der Seite facing aus; maxw = höchstens so breit."""
    if font not in _FONTS: _FONTS[font] = bpy.data.fonts.load(font) if os.path.exists(font) else None
    cu = bpy.data.curves.new('_t', 'FONT'); cu.body = s; cu.size = size; cu.align_x = align; cu.align_y = 'CENTER'; cu.resolution_u = 1
    if _FONTS[font]: cu.font = _FONTS[font]
    ob = bpy.data.objects.new('_t', cu); bpy.context.scene.collection.objects.link(ob); bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bm = bmesh.new(); bm.from_mesh(me)
    bpy.data.objects.remove(ob); bpy.data.curves.remove(cu); bpy.data.meshes.remove(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    if maxw and bm.verts:
        xs = [v.co.x for v in bm.verts]; w = max(xs) - min(xs)
        if w > maxw: bmesh.ops.scale(bm, vec=(maxw / w, maxw / w, 1), verts=bm.verts)
    if rz: rot(bm, rz=rz)
    if facing == '-y': rot(bm, rx=H)
    elif facing == '+y': rot(bm, rx=H, rz=math.pi)
    elif facing == '+x': rot(bm, rx=H, rz=H)
    elif facing == '-x': rot(bm, rx=H, rz=-H)
    return move(bm, at)

def nail(at, facing, r=.0045, h=.0015):
    """Nagel-/Nietkopf (flacher Zylinder), gebaut nach +z, dann gedreht."""
    bm = cyl(r, h, seg=6); orient(bm, facing); return move(bm, at)

def rivet(at, facing, r=.0065):
    bm = dome(r, seg=7, rings=2, h=r * .55); orient(bm, facing); return move(bm, at)

class B:
    """Sammelt Teile (bmesh, Material, Fase) und fügt sie zu einem Mesh zusammen."""
    def __init__(s): s.p = []
    def __call__(s, bm, mat, bev=None): s.p.append((bm, mat, bev)); return bm
    def make(s, name, parent, loc=(0, 0, 0), off=None, **props):
        objs = []
        for i, (bm, mat, bev) in enumerate(s.p):
            if off: move(bm, off)
            if bev and bev[1] > 1 and bm.verts:
                xs = [v.co for v in bm.verts]
                if max(max(c[k] for c in xs) - min(c[k] for c in xs) for k in range(3)) < .025: bev = (bev[0], 1)
            objs.append(obj(f'{name}#{i}', bm, mat, bev=bev))
        o = join(objs, name); o.parent = parent; o.location = loc
        for k, v in props.items(): o[k] = v
        s.p = []; return o

def col(name, parent, sx, sy, sz, c, off=(0, 0, 0)):
    """Unsichtbarer Kollisionsquader (8 Ecken, keine Fase), Prop col = 1."""
    bm = cb(sx, sy, sz, c[0] + off[0], c[1] + off[1], c[2] + off[2])
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.parent = parent; o['col'] = 1
    return o

def bake_asset(r, dist, strength=.55, samples=24):
    scn = bpy.context.scene; bpy.context.view_layer.update()
    meshes = [o for o in _desc(r) if o.type == 'MESH' and not o.get('col')]
    z0 = min((o.matrix_world @ v.co).z for o in meshes for v in o.data.vertices)
    prev = scn.render.engine; scn.render.engine = 'CYCLES'; scn.cycles.samples = samples; scn.cycles.seed = 0
    if hasattr(scn.cycles, 'device'): scn.cycles.device = 'CPU'
    if scn.world is None: scn.world = bpy.data.worlds.new('World')
    scn.world.light_settings.distance = dist
    gbm = bmesh.new(); bmesh.ops.create_grid(gbm, x_segments=1, y_segments=1, size=50); move(gbm, (r.matrix_world.translation.x, r.matrix_world.translation.y, z0 - .002))
    gme = bpy.data.meshes.new('_ao_ground'); gbm.to_mesh(gme); gbm.free(); g = bpy.data.objects.new('_ao_ground', gme); scn.collection.objects.link(g)
    hidden = [x for x in scn.objects if x is not g and x not in meshes and not x.hide_render]
    for x in hidden: x.hide_render = True
    try:
        for o in meshes:
            me = o.data
            for a in [a for a in me.color_attributes if a.name == 'AO']: me.color_attributes.remove(a)
            ca = me.color_attributes.new('AO', 'BYTE_COLOR', 'CORNER'); me.color_attributes.active_color = ca
            bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
            scn.render.bake.target = 'VERTEX_COLORS'; bpy.ops.object.bake(type='AO')
            ca = me.color_attributes['AO']
            for d in ca.data: v = 1 - strength * (1 - d.color[0]); d.color = (v, v, v, 1)
    finally:
        for x in hidden: x.hide_render = False
        bpy.data.objects.remove(g, do_unlink=True); bpy.data.meshes.remove(gme); scn.render.engine = prev

# ================================================================ Holz-Bauteile
def board(b, sx, sy, sz, c, mat, rnd, face=None, grain=2, knot=0.0):
    """Brett (Quader mit Fase) + Maserung als feine dunkle Absätze auf der Sichtfläche face ('-y', '+y', '-x', '+x', '+z')."""
    jit = (rnd.uniform(-.0012, .0012), rnd.uniform(-.0012, .0012), rnd.uniform(-.0008, .0008))   # Maserungsabsätze: Bretter stehen leicht vor/zurück
    b(cb(sx, sy, sz, c[0] + jit[0] * (face in ('-x', '+x')), c[1] + jit[1] * (face in ('-y', '+y')), c[2] + (jit[2] if face == '+z' else 0)), mat, (.003, 2))
    if not face: return
    ax = {'-y': 1, '+y': 1, '-x': 0, '+x': 0, '+z': 2}[face]; sg = -1 if face[0] == '-' else 1
    dims = [sx, sy, sz]
    if face in ('-x', '+x'): long = 1 if sy >= sz else 2
    if face in ('-y', '+y'): long = 0 if sx >= sz else 2
    if face == '+z': long = 0 if sx >= sy else 1
    across = [k for k in range(3) if k != ax and k != long][0]
    surf = c[ax] + sg * (dims[ax] / 2 + .0006)
    for g in range(grain):   # Maserungslinien (leicht schräg, unterschiedlich lang)
        L = dims[long] * rnd.uniform(.35, .8); w = rnd.uniform(.0025, .005)
        o = [0, 0, 0]; o[long] = c[long] + rnd.uniform(-1, 1) * (dims[long] - L) / 2; o[across] = c[across] + rnd.uniform(-.32, .32) * dims[across]; o[ax] = surf
        s = [0, 0, 0]; s[long] = L; s[across] = w; s[ax] = .0012
        b(cb(*s, *o), 'wcr_grain')
    if knot and rnd.random() < knot:   # Astloch
        o = [0, 0, 0]; o[long] = c[long] + rnd.uniform(-.35, .35) * dims[long]; o[across] = c[across] + rnd.uniform(-.2, .2) * dims[across]; o[ax] = surf - sg * .0004
        k = cyl(rnd.uniform(.009, .014), .0014, seg=9); bmesh.ops.scale(k, vec=(1.5, 1, 1), verts=k.verts)
        orient(k, face if face != '+z' else '+z'); b(move(k, tuple(o)), 'wcr_grain')

def batten(b, a, bnd, mat='wcr_wood_d', bev=(.004, 2)):
    """Leiste als Quader von Punkt a nach Punkt bnd (Mittellinie) mit Querschnitt (breite, dicke) – auch schräg (Diagonalstrebe)."""
    p0, p1, (w, t, nrm) = Vector(a), Vector(bnd[0]), bnd[1]
    d = p1 - p0; L = d.length
    bm = cb(L, t, w) if nrm in ('-y', '+y') else cb(t, L, w) if nrm in ('-x', '+x') else cb(L, w, t)
    if nrm in ('-y', '+y'): rot(bm, ry=-math.atan2(d.z, d.x))
    elif nrm in ('-x', '+x'): rot(bm, rx=math.atan2(d.z, d.y))
    else: rot(bm, rz=math.atan2(d.y, d.x))
    b(move(bm, tuple((p0 + p1) / 2)), mat, bev)

# ================================================================ Holzkiste
SPEC = {
    'w': dict(IW=1.22, ID=.90, IH=.34, runners=(-.40, 0, .40), stencil='C&C ARMS', sub='5 × LONG ARMS  •  LOT 26-12', no='No. 0417', ammo=False),
    'a': dict(IW=.78, ID=.54, IH=.44, runners=(-.20, .20), stencil='AMMO', sub='CTG ASSORTED  •  12 BOXES', no='No. 0821', ammo=True),
}
T = .022        # Brettstärke
RH, RW = .12, .09   # Kufen: Höhe, Breite
PX, PW, PH = .225, .30, .095   # Gabeltaschen: Mitte ±x, Breite, Höhe
LT = .02        # Leistenstärke (außen)

def wood_crate(r, k):
    S = SPEC[k]; n = r.name; rnd = random.Random(7 if k == 'w' else 11)
    IW, ID, IH = S['IW'], S['ID'], S['IH']
    BX, BY = IW + 2 * T, ID + 2 * T              # Außenmaß der Bretter
    OX, OY = BX + 2 * LT, BY + 2 * LT            # mit Leisten
    FZ = RH + T                                   # Innenboden
    WT = FZ + IH                                  # Oberkante Wände
    b = B()
    # ---------- Kufen mit Gabeltaschen (längs x, je Kufe: Enden + Mitte voll hoch, über den Taschen eine Brücke)
    xs = [(-OX / 2, -PX - PW / 2), (-PX + PW / 2, PX - PW / 2), (PX + PW / 2, OX / 2)]
    for y in S['runners']:
        for x0, x1 in xs: b(cb(x1 - x0, RW, RH, (x0 + x1) / 2, y, RH / 2), 'wcr_wood_d', (.006, 2))
        for sx in (-1, 1):
            b(cb(PW, RW, RH - PH, sx * PX, y, PH + (RH - PH) / 2), 'wcr_wood_d', (.004, 2))
            b(cb(PW + .02, RW + .004, .004, sx * PX, y, PH - .002), 'wcr_iron', (.001, 1))      # Verschleißblech in der Tasche
            for sy in (-1, 1): b(nail((sx * PX + rnd.uniform(-.1, .1), y + sy * (RW / 2 + .0004), RH - .012), '-y' if sy < 0 else '+y', r=.004), 'wcr_nail')
        for x in (-OX / 2 + .04, 0, OX / 2 - .04):   # Nägel von oben durch den Boden in die Kufe
            for dx in (-.015, .015): b(nail((x + dx, y, FZ), '+z', r=.0042, h=.0012), 'wcr_nail')
    # Gabelpfeile (Schablone) auf der vorderen Kufe über jeder Tasche
    y0 = S['runners'][0] - RW / 2
    for sx in (-1, 1):
        pts = [(-.026, 0), (.026, 0), (0, -.019)]
        b(move(rot(prism(pts, .0008), rz=math.pi), (sx * PX, y0 - .0002, RH - .003)), 'wcr_yellow' if S['ammo'] else 'wcr_ink')
    # ---------- Boden (Bretter quer über die Kufen)
    nb = max(4, round(BY / .16)); bw = (BY - (nb - 1) * .004) / nb
    for i in range(nb):
        board(b, BX, bw, T, (0, -BY / 2 + bw / 2 + i * (bw + .004), RH + T / 2), 'wcr_wood' if i % 2 else 'wcr_wood_l', rnd, '+z', grain=2, knot=.3)
    # ---------- Wände aus waagerechten Brettern mit Fugen
    nr = 3 if IH < .4 else 4; wh = (WT - RH - (nr - 1) * .0035) / nr
    for i in range(nr):
        zc = RH + wh / 2 + i * (wh + .0035)
        for sy in (-1, 1): board(b, BX, T, wh, (0, sy * (BY / 2 - T / 2), zc), 'wcr_wood_l' if (i + (sy > 0)) % 2 else 'wcr_wood', rnd, '-y' if sy < 0 else '+y', grain=3, knot=.45)
        for sx in (-1, 1): board(b, T, ID, wh, (sx * (BX / 2 - T / 2), 0, zc), 'wcr_wood' if i % 2 else 'wcr_wood_l', rnd, '-x' if sx < 0 else '+x', grain=2, knot=.3)
    # ---------- Leisten außen: Rahmen an allen vier Seiten, Diagonalstreben hinten (V) und an den Enden
    zb, zt = RH + .03, WT - .03
    for sy in (-1, 1):
        yy = sy * (BY / 2 + LT / 2); f = '-y' if sy < 0 else '+y'
        for sx in (-1, 1): batten(b, (sx * (BX / 2 - .035), yy, RH), ((sx * (BX / 2 - .035), yy, WT), (.07, LT, f)))      # Eckleisten senkrecht
        batten(b, (-BX / 2 + .07, yy, zb), ((BX / 2 - .07, yy, zb), (.06, LT, f)))                                       # unten
        batten(b, (-BX / 2 + .07, yy, zt), ((BX / 2 - .07, yy, zt), (.06, LT, f)))                                       # oben
        if sy > 0:   # hinten: Λ-Streben
            for sx in (-1, 1): batten(b, (sx * (BX / 2 - .09), yy + .001, zb + .02), ((0 + sx * .05, yy + .001, zt - .02), (.06, LT * .9, f)))
        elif k == 'w':   # vorn (Waffenkiste): Mittelleiste
            batten(b, (0, yy, zb + .03), ((0, yy, zt - .03), (.07, LT, f)))
    for sx in (-1, 1):
        xx = sx * (BX / 2 + LT / 2); f = '-x' if sx < 0 else '+x'
        for sy in (-1, 1): batten(b, (xx, sy * (BY / 2 + LT - .035), RH), ((xx, sy * (BY / 2 + LT - .035), WT), (.07, LT, f)))
        batten(b, (xx, -BY / 2 + .05, zb), ((xx, BY / 2 - .05, zb), (.06, LT, f)))
        batten(b, (xx, -BY / 2 + .05, zt), ((xx, BY / 2 - .05, zt), (.06, LT, f)))
        batten(b, (xx + sx * .001, -sx * (BY / 2 - .08), zb + .03), ((xx + sx * .001, sx * (BY / 2 - .08), zt - .03), (.06, LT * .9, f)))   # Diagonale
        # Seilgriff: zwei Klötze + Seilschlaufe, Knoten innen sichtbar
        gz = WT - .1
        for sy in (-1, 1):
            b(cb(.03, .05, .06, sx * (BX / 2 + LT + .015), sy * .12, gz), 'wcr_wood_d', (.005, 2))
            for dz in (-.018, .018): b(nail((sx * (BX / 2 + LT + .03 + .0004), sy * .12, gz + dz), f, r=.004), 'wcr_nail')
        rope = torus(.11, .011, seg=16, seg2=6, axis='X'); bmesh.ops.scale(rope, vec=(1, 1, .45), verts=rope.verts)
        rope = move(rope, (sx * (BX / 2 + LT + .036), 0, gz - .03))
        b(rope, 'wcr_rope')
        for sy in (-1, 1): b(cyl(.016, .012, at=(sx * (BX / 2 - T) - (.012 if sx > 0 else 0), sy * .12, gz), axis='X', seg=8), 'wcr_rope')   # Knoten innen
        mark('m_grip_' + ('l' if sx < 0 else 'r'), (sx * (BX / 2 + LT + .05), 0, gz - .05), r)
    # ---------- Eisenwinkel an den 4 senkrechten Kanten (oben + unten), Nieten
    cx, cy = OX / 2 + .0015, OY / 2 + .0015
    for sx in (-1, 1):
        for sy in (-1, 1):
            for zc, top in ((RH + .055, False), (WT - .055, True)):
                b(cb(.003, .1, .1, sx * cx, sy * (cy - .05), zc), 'wcr_iron', (.0012, 1))
                b(cb(.1, .003, .1, sx * (cx - .05), sy * cy, zc), 'wcr_iron', (.0012, 1))
                if top: b(cb(.1, .1, .003, sx * (cx - .05), sy * (cy - .05), WT + .0015), 'wcr_iron', (.0012, 1))
                for d in (.025, .072):
                    b(rivet((sx * (cx + .0015), sy * (cy - d), zc + (.025 if d < .05 else -.02)), '+x' if sx > 0 else '-x'), 'wcr_nail')
                    b(rivet((sx * (cx - d), sy * (cy + .0015), zc + (-.02 if d < .05 else .025)), '+y' if sy > 0 else '-y'), 'wcr_nail')
                b(cb(.104, .006, .006, sx * (cx - .05), sy * (cy + .001), zc - .047), 'wcr_burn')   # Rostrand unten
    # Nägel in den Leisten (vorn/hinten)
    for sy in (-1, 1):
        f = '-y' if sy < 0 else '+y'; yy = sy * (BY / 2 + LT + .0004)
        for x in [-BX / 2 + .21 + i * (BX - .42) / max(1, round((BX - .42) / .25)) for i in range(round((BX - .42) / .25) + 1)]:
            for z in (zb, zt): b(nail((x + rnd.uniform(-.01, .01), yy, z + rnd.uniform(-.01, .01)), f), 'wcr_nail')
        for sx in (-1, 1):
            for z in (RH + .14, WT - .14) if WT - RH > .3 else (RH + .16,): b(nail((sx * (BX / 2 - .035), yy, z), f), 'wcr_nail')
    # ---------- Schablonenschrift, Brandzeichen, Splitter, Kerben
    fy = -(BY / 2) - .0008
    if S['ammo']:   # Farbband + Gefahrgut-Raute
        b(cb(BX - .16, .0012, .085, 0, -(BY / 2) - .0005, RH + (WT - RH) * .62), 'wcr_yellow')
        b(text(S['stencil'], .085, '-y', (0, fy - .0008, RH + (WT - RH) * .62), font=FONT_IMPACT, maxw=BX * .5), 'wcr_ink')
        dia = rot(cb(.075, .001, .075), ry=math.pi / 4); b(move(dia, (BX / 2 - .17, fy - .0006, RH + (WT - RH) * .3)), 'wcr_red')
        b(text('1.4S', .024, '-y', (BX / 2 - .17, fy - .0012, RH + (WT - RH) * .3), font=FONT_DIN), 'wcr_raw')
        b(text(S['sub'], .026, '-y', (-.06, fy, RH + (WT - RH) * .3), font=FONT_DIN, maxw=BX * .55), 'wcr_ink')
        b(text(S['no'], .03, '-y', (0, fy, WT - .085), font=FONT_DIN), 'wcr_ink')
    else:
        b(text(S['stencil'], .095, '-y', (-BX * .245, fy, RH + (WT - RH) * .58), font=FONT_IMPACT, maxw=BX * .36), 'wcr_ink')
        b(text(S['no'], .05, '-y', (BX * .25, fy, RH + (WT - RH) * .62), font=FONT_DIN), 'wcr_ink')
        b(text(S['sub'], .026, '-y', (-BX * .245, fy, RH + (WT - RH) * .3), font=FONT_DIN, maxw=BX * .36), 'wcr_ink')
        b(text('THIS SIDE UP', .022, '-y', (BX * .25, fy, RH + (WT - RH) * .32), font=FONT_DIN), 'wcr_ink')
        for sx in (-1, 1): b(move(rot(prism([(-.012, 0), (.012, 0), (0, .022)], .0008), rz=math.pi), (BX * .25 + sx * .1, fy + .0007, RH + (WT - RH) * .31)), 'wcr_ink')
    # Rückseite: kleinere Schrift unten in der Mitte (zwischen den Λ-Streben), Brandzeichen oben rechts, Behandlungsstempel oben links
    by = BY / 2 + .0008
    b(text('CRATE & CALIBER  •  ' + S['no'], .03, '+y', (0, by, RH + (WT - RH) * .25), font=FONT_DIN, maxw=BX * .5), 'wcr_ink')
    ring = torus(.055, .006, seg=20, seg2=4, axis='Y'); bmesh.ops.scale(ring, vec=(1, .25, 1), verts=ring.verts)
    b(move(ring, (BX / 2 - .16, by - .0002, WT - .13)), 'wcr_burn')
    b(text('C&C', .045, '+y', (BX / 2 - .16, by + .0002, WT - .13), font=FONT_IMPACT), 'wcr_burn')
    b(text('KD  •  HT', .022, '+y', (-(BX / 2 - .17), by, WT - .12), font=FONT_DIN), 'wcr_burn')
    # Splitter/Abplatzer: helle Bruchflächen an Kanten, dunkle Risse in Brettern
    chips = [((-BX / 2 + .2, -(OY / 2) - .0008, WT - .004), '-y'), ((BX / 2 - .35, -(OY / 2) - .0008, RH + .005), '-y'),
             ((OX / 2 + .0008, BY / 2 - .25, WT - .004), '+x'), ((-.1, BY / 2 + .0008, RH + (WT - RH) * .45), '+y')]
    for (x, y, z), f in chips:
        pts = [(-.035, 0), (.03, 0), (.005, -.018), (-.012, -.012)] if z > RH + .1 else [(-.03, 0), (.04, 0), (.01, .016)]
        bm = prism(pts, .0012)
        if f == '-y': bmesh.ops.scale(bm, vec=(1, -1, 1), verts=bm.verts); bmesh.ops.reverse_faces(bm, faces=bm.faces)
        elif f == '+x': rot(bm, rz=-H)
        b(move(bm, (x, y, z)), 'wcr_raw')
    for (x, z, L, a) in ((-BX * .3, RH + (WT - RH) * .72, .2, .04), (BX * .12, RH + (WT - RH) * .4, .14, -.03)):
        bm = cb(L, .0012, .003); rot(bm, ry=a); b(move(bm, (x, -(BY / 2) - .0009, z)), 'wcr_burn')   # Riss
    # Kerben (Stoßstellen) an den Eckleisten unten
    for sx in (-1, 1):
        bm = prism([(-.02, 0), (.02, 0), (0, .025)], .003); bmesh.ops.scale(bm, vec=(1, -1, 1), verts=bm.verts); bmesh.ops.reverse_faces(bm, faces=bm.faces)
        b(move(bm, (sx * (BX / 2 - .035), -(BY / 2 + LT) - .0008, RH + .01)), 'wcr_raw')
    # Scharnierteile am Körper (hinten) und Krampe der Überfalle (vorn)
    piv = Vector((0, BY / 2 + LT + .012, WT + .004))
    hx = [-BX * .3, BX * .3]
    for x in hx:
        b(cb(.06, .004, .12, x, BY / 2 + LT + .002, WT - .06), 'wcr_iron', (.0012, 1))
        for dz in (-.03, -.09): b(rivet((x, BY / 2 + LT + .0045, WT + dz), '+y', .006), 'wcr_nail')
        b(cyl(.009, .03, at=(x - .045, piv.y, piv.z), axis='X', seg=10), 'wcr_iron')
        b(cyl(.009, .03, at=(x + .015, piv.y, piv.z), axis='X', seg=10), 'wcr_iron')
    b(cb(.06, .005, .07, 0, -(BY / 2 + LT) - .0025, WT - .05), 'wcr_iron', (.0012, 1))
    for dx in (-.02, .02): b(rivet((dx, -(BY / 2 + LT) - .005, WT - .07), '-y', .0055), 'wcr_nail')
    stp = torus(.013, .0035, seg=10, seg2=4, axis='Y'); b(move(stp, (0, -(BY / 2 + LT) - .012, WT - .03)), 'wcr_iron')   # Krampe (Bügel)
    body = b.make(n + '.body', r)

    # ---------- Deckel (Ursprung = Scharnierlinie hinten oben)
    l = B(); z0 = WT
    nl = max(4, round(BY / .17)); lw = (BY + .012 - (nl - 1) * .004) / nl
    for i in range(nl):
        board(l, BX + .012, lw, T, (0, -(BY + .012) / 2 + lw / 2 + i * (lw + .004), z0 + T / 2), 'wcr_wood_l' if i % 2 else 'wcr_wood', rnd, '+z', grain=3, knot=.4)
    cleats = [-(BX / 2 - .07), 0, BX / 2 - .07] if k == 'w' else [-(BX / 2 - .07), BX / 2 - .07]
    for x in cleats:
        batten(l, (x, -BY / 2 + .01, z0 + T + .009), ((x, BY / 2 - .01, z0 + T + .009), (.07, .018, '+z')))
        for y in [-BY / 2 + .06 + i * (BY - .12) / 3 for i in range(4)]: l(nail((x + rnd.uniform(-.012, .012), y, z0 + T + .018), '+z'), 'wcr_nail')
        batten(l, (x, -ID / 2 + .006, z0 - .009), ((x, ID / 2 - .006, z0 - .009), (.05, .018, '+z')))   # Gratleiste innen (hält den Deckel in der Öffnung)
    if k == 'w':   # Diagonale auf dem Deckel zwischen den Gratleisten
        for sx in (-1, 1): batten(l, (sx * (BX / 2 - .12), -BY / 2 + .06, z0 + T + .008), ((sx * .05, BY / 2 - .06, z0 + T + .008), (.06, .016, '+z')))
    # Eisenkappen an den Deckelecken
    for sx in (-1, 1):
        for sy in (-1, 1):
            l(cb(.09, .09, .003, sx * (BX / 2 - .039), sy * (BY / 2 - .039), z0 + T + .0015 + .018), 'wcr_iron', (.0012, 1))
            l(cb(.003, .09, .05, sx * (BX / 2 + .0075), sy * (BY / 2 - .039), z0 + .015), 'wcr_iron', (.0012, 1))
            l(cb(.09, .003, .05, sx * (BX / 2 - .039), sy * (BY / 2 + .0075), z0 + .015), 'wcr_iron', (.0012, 1))
            for d in (.02, .06): l(rivet((sx * (BX / 2 - d), sy * (BY / 2 - .06 + .04 * (d > .03)), z0 + T + .021), '+z', .005), 'wcr_nail')
    # Scharnierbänder (Deckelseite) und Überfalle vorn
    for x in hx:
        l(cb(.05, .26, .004, x, BY / 2 - .1, z0 + T + .02), 'wcr_iron', (.0012, 1))
        for y in (BY / 2 - .04, BY / 2 - .12, BY / 2 - .2): l(rivet((x, y, z0 + T + .022), '+z', .0055), 'wcr_nail')
        l(cyl(.009, .03, at=(x - .015, piv.y, piv.z), axis='X', seg=10), 'wcr_iron')
        l(cb(.05, .02, .004, x, BY / 2 + LT, z0 + T + .02), 'wcr_iron')
        l(cyl(.0035, .1, at=(x - .05, piv.y, piv.z), axis='X', seg=6), 'wcr_nail')   # Bolzen
    l(cb(.05, .14, .004, 0, -BY / 2 + .05, z0 + T + .02), 'wcr_iron', (.0012, 1))
    l(cb(.05, .004, .11, 0, -(BY / 2 + LT) - .009, z0 + T - .03), 'wcr_iron', (.0012, 1))      # Überfalle (hängt über die Krampe)
    l(cb(.022, .006, .03, 0, -(BY / 2 + LT) - .009, z0 + T - .06), 'wcr_ink')                  # Schlitz
    for y in (-BY / 2 + .02, -BY / 2 + .09): l(rivet((0, y, z0 + T + .022), '+z', .0055), 'wcr_nail')
    # Deckelschrift
    if k == 'w':
        l(text('C&C', .12, '+z', (-BX * .27, -.04, z0 + T + .0008), font=FONT_IMPACT), 'wcr_ink')
        l(text('ARMS  •  HANDLE WITH CARE', .03, '+z', (BX * .24, .02, z0 + T + .0008), font=FONT_DIN, maxw=BX * .36), 'wcr_ink')
    else:
        l(cb(BX - .2, .07, .0012, 0, -.05, z0 + T + .0006), 'wcr_yellow')
        l(text('AMMO', .06, '+z', (0, -.05, z0 + T + .0014), font=FONT_IMPACT), 'wcr_ink')
        l(text('KEEP DRY  •  NO OPEN FLAME', .022, '+z', (0, .1, z0 + T + .0008), font=FONT_DIN, maxw=BX * .7), 'wcr_ink')
    for (x, y) in ((BX / 2 - .25, -BY / 2 + .02),):   # Splitter an der Deckelvorderkante
        bm = prism([(-.03, 0), (.025, 0), (0, -.014)], .0012); rot(bm, rx=-H); b2 = move(bm, (x, y, z0 + T + .0006)); l(b2, 'wcr_raw')
    lido = l.make(n + '.lid', r, loc=tuple(piv), off=tuple(-piv), part='lid', axis='x', open=OPEN)
    # ---------- Marken + Kollision
    mark('m_inside', (0, 0, FZ), r, w=round(IW - .02, 3), d=round(ID - .02, 3), h=round(IH - .02, 3))
    mark('m_fork', (0, -OY / 2, 0), r, w=PX * 2, pw=PW, ph=PH, l=round(OY, 3))
    mark('m_label', (BX * .25 if k == 'w' else -BX * .3, -(BY / 2 + LT) - .001, RH + (WT - RH) * .3 if k == 'w' else WT - .085), r)
    mark('m_top', (0, 0, WT + T + .018), r)
    ci = 0
    def C(sx, sy, sz, c):
        nonlocal ci; col(f'{n}.col_{ci}', r, sx, sy, sz, c); ci += 1
    for y in S['runners']:
        for x0, x1 in xs: C(x1 - x0, RW, RH, ((x0 + x1) / 2, y, RH / 2))
        for sx in (-1, 1): C(PW, RW, RH - PH, (sx * PX, y, PH + (RH - PH) / 2))
    C(OX, OY, T, (0, 0, RH + T / 2))                                                     # Boden (inkl. Leisten unten)
    hw = WT - FZ
    for sy in (-1, 1): C(OX, T + LT, hw, (0, sy * (BY / 2 - T / 2 + LT / 2), FZ + hw / 2))   # vorn/hinten
    for sx in (-1, 1): C(T + LT, ID, hw, (sx * (BX / 2 - T / 2 + LT / 2), 0, FZ + hw / 2))   # Enden
    col(n + '.lid.col_0', lido, OX, OY, T + .018, (0, 0, (T + .018) / 2), off=tuple(Vector((0, 0, WT)) - piv))
    r['size'] = json.dumps([round(OX, 3), round(WT + T + .018, 3), round(OY, 3)])
    return [body, lido], (OX, OY)

# ================================================================ Bodenmarkierung des Füllplatzes
def floor_mark(r, k, OX, OY):
    b = B(); m = .12; W, D = OX + 2 * m, OY + 2 * m; lw, z = .06, .0
    t = .0025
    def L(sx, sy, cx, cy, mat='wcr_floor_y'): b(cb(sx, sy, t, cx, cy, z + t / 2), mat, (.0008, 1))
    for sy in (-1, 1): L(W, lw, 0, sy * (D / 2 - lw / 2))
    for sx in (-1, 1): L(lw, D - 2 * lw, sx * (W / 2 - lw / 2), 0)
    # Eckwinkel schwarz-gelb (innen)
    for sx in (-1, 1):
        for sy in (-1, 1):
            L(.22, .04, sx * (W / 2 - lw - .13), sy * (D / 2 - lw - .03), 'wcr_floor_k'); L(.04, .18, sx * (W / 2 - lw - .03), sy * (D / 2 - lw - .13), 'wcr_floor_k')
    # Anfahrfeld vorn (−y): Schraffur gelb/schwarz + Gabelpfeile + Bodenschrift
    fd = .9; y0 = -D / 2 - fd
    L(W, .035, 0, y0 + .0175);
    for sx in (-1, 1): L(.035, fd, sx * (W / 2 - .0175), y0 + fd / 2)
    n = int(W / .16)
    for i in range(n):   # Schrägstreifen
        x = -W / 2 + .1 + i * (W - .2) / max(1, n - 1)
        bm = cb(.05, .2, t); rot(bm, rz=.6); b(move(bm, (x, y0 + .14, z + t / 2)), 'wcr_floor_k' if i % 2 else 'wcr_floor_y', (.0008, 1))
    for sx in (-1, 1):   # Gabelpfeile auf die Taschen zu
        x = sx * PX
        L(.07, .16, x, y0 + fd - .2, 'wcr_floor_w')
        tri = prism([(-.07, 0), (.07, 0), (0, .09)], t); rot(tri, rx=-H); b(move(tri, (x, y0 + fd - .12, z + t)), 'wcr_floor_w')
    lbl = 'WEAPON CRATES' if k == 'w' else 'AMMO CRATES'
    b(move(text(lbl, .13, '+z', (0, 0, 0), font=FONT_IMPACT, maxw=W - .3), (0, y0 + .33, z + t + .0004)), 'wcr_floor_y')
    b(move(text('FILL HERE  •  FORKS FROM THIS SIDE', .05, '+z', (0, 0, 0), font=FONT_DIN, maxw=W - .3), (0, y0 + .45, z + t + .0004)), 'wcr_floor_y')
    b.make(r.name + '.paint', r)
    mark('m_sign', (-W / 2 + .5, D / 2 + .3, 0), r, rz=0.0)   # hinter der Markierung (links), Schild blickt nach vorn (−y)

# ================================================================ Standschild
def sign(r, k):
    b = B()
    b(cb(.42, .32, .025, 0, 0, .0125), 'wcr_post', (.006, 2))                        # Fußplatte
    for sx in (-1, 1):
        for sy in (-1, 1): b(cyl(.025, .012, at=(sx * .17, sy * .12, -.006), seg=10), 'wcr_rubber', (.002, 1))   # Gummipuffer
    b(cb(.12, .12, .05, 0, 0, .05), 'wcr_post', (.006, 2))                          # Rohrschuh
    for sx in (-1, 1): b(nail((sx * .045, -.0605, .05), '-y', r=.006, h=.004), 'wcr_nail')
    b(cb(.05, .05, 1.58, 0, 0, .025 + .79), 'wcr_post', (.005, 2))                  # Vierkantrohr
    b(cyl(.028, .006, at=(0, 0, 1.605), seg=8), 'wcr_rubber')                       # Kappe
    # Schild 0,62 × 0,42 mit Bördelrand, zwei Schellen
    pz = 1.32; b(cb(.62, .012, .42, 0, -.035, pz), 'wcr_sign', (.004, 2))
    b(cb(.6, .004, .4, 0, -.0425, pz), 'wcr_floor_k', (.002, 1))
    b(cb(.57, .003, .37, 0, -.0455, pz), 'wcr_sign', (.0015, 1))
    for dz in (-.12, .12):
        b(cb(.07, .03, .025, 0, -.015, pz + dz), 'wcr_iron', (.003, 1))
        for sx in (-1, 1): b(nail((sx * .025, -.048, pz + dz), '-y', r=.006, h=.003), 'wcr_nail')
    lbl, sub = (('WEAPON', 'CRATES') if k == 'w' else ('AMMO', 'CRATES'))
    b(text(lbl, .1, '-y', (.09, -.0475, pz + .08), font=FONT_IMPACT, maxw=.32), 'wcr_ink')
    b(text(sub, .07, '-y', (.09, -.0475, pz - .02), font=FONT_IMPACT, maxw=.32), 'wcr_ink')
    b(text('FILL STATION  •  MAX ' + ('5 GUNS' if k == 'w' else '12 BOXES'), .03, '-y', (0, -.0475, pz - .13), font=FONT_DIN, maxw=.5), 'wcr_ink')
    ix = -.16 if k == 'w' else -.2   # Symbol links: Gewehr bzw. Patrone
    if k == 'w':
        for (sx, sz, x, z, a) in ((.15, .022, -.16, pz + .03, 0), (.05, .04, -.252, pz + .018, -.2), (.024, .045, -.19, pz - .005, .3), (.024, .04, -.14, pz - .003, 0)):
            bm = cb(sx, .002, sz); rot(bm, ry=a); b(move(bm, (x, -.0478, z)), 'wcr_ink')
    else:
        for dx in (-.03, 0, .03):
            b(cb(.022, .002, .09, ix + dx, -.0478, pz - .005), 'wcr_ink')
            tip = prism([(-.011, 0), (.011, 0), (0, .03)], .002); bmesh.ops.scale(tip, vec=(1, -1, 1), verts=tip.verts); bmesh.ops.reverse_faces(tip, faces=tip.faces)
            b(move(tip, (ix + dx, -.0468, pz + .04)), 'wcr_ink')
    b.make(r.name + '.body', r)
    col(r.name + '.col_0', r, .42, .32, .1, (0, 0, .05))
    col(r.name + '.col_1', r, .06, .06, 1.6, (0, 0, .8))
    col(r.name + '.col_2', r, .62, .05, .42, (0, -.03, pz))

# ================================================================ Aufbau
clear_scene()
ROOTS, LIDS, SIZE = [], [], {}
for k in ('w', 'a'):
    r = root('wcrate_' + k, kind='wcrate', crate=k, cap=5 if k == 'w' else 12); ROOTS.append(r)
    (body, lid), sz = wood_crate(r, k); LIDS.append(lid); SIZE[k] = sz
for k in ('w', 'a'):
    r = root('wcrate_mark_' + k, kind='wcmark'); floor_mark(r, k, *SIZE[k]); ROOTS.append(r)
    r = root('wcrate_sign_' + k, kind='wcsign'); sign(r, k); ROOTS.append(r)

POS = {'wcrate_w': (0, 0, 0), 'wcrate_a': (2.2, 0, 0), 'wcrate_mark_w': (0, 3, 0), 'wcrate_mark_a': (2.6, 3, 0), 'wcrate_sign_w': (-1.4, 5.2, 0), 'wcrate_sign_a': (4.0, 5.2, 0)}
for r in ROOTS: r.location = POS[r.name]
# ---------- AO (Deckel offen gebacken: Innenraum bekommt echte AO) + Abnutzung
for lid in LIDS: lid.rotation_euler.x = OPEN
for r in ROOTS:
    if r.get('kind') == 'wcmark': continue
    bake_asset(r, .3 if r.get('kind') == 'wcrate' else .2, strength=.6)
for lid in LIDS: lid.rotation_euler.x = 0
for i, r in enumerate(ROOTS):
    for o in _desc(r):
        if o.type != 'MESH' or o.get('col'): continue
        if r.get('kind') == 'wcmark':
            ca = o.data.color_attributes.new('AO', 'BYTE_COLOR', 'CORNER')
            for d in ca.data: d.color = (1, 1, 1, 1)
            wear(o, bottom=0, seed=i + 3, amount=.25)
        elif o.get('part') == 'lid': wear(o, bottom=0, seed=i + 20, amount=.2)
        else: wear(o, bottom=.22, seed=i + 40, amount=.28)

for r in ROOTS: r.location = (0, 0, 0)
export_lib(ROOTS, 'woodcrate')
for r in ROOTS:
    tris = sum(len(p.vertices) - 2 for o in _desc(r) if o.type == 'MESH' and not o.get('col') for p in o.data.polygons)
    print(f'TRIS {r.name}: {tris}')
for r in ROOTS: r.location = POS[r.name]
for o in bpy.data.objects:
    if o.get('col'): o.hide_render = True

if not QUICK:
    gb = bmesh.new(); bmesh.ops.create_grid(gb, x_segments=1, y_segments=1, size=60); g = obj('_prev_ground', gb, 'concrete'); g['nogame'] = 1
    ca = g.data.color_attributes.new('AO', 'BYTE_COLOR', 'CORNER')
    for d in ca.data: d.color = (1, 1, 1, 1)
    preview('woodcrate-front', (1.1, -3.6, 1.7), (1.1, 0, .3), lens=40)
    preview('woodcrate-back', (2.6, 3.2, 1.6), (1.1, 0, .3), lens=40)
    preview('woodcrate-under', (-.4, -2.0, .25), (0, 0, .1), lens=35)
    for lid in LIDS: lid.rotation_euler.x = OPEN
    preview('woodcrate-open', (1.1, -2.6, 2.4), (1.1, 0, .25), lens=40)
    for lid in LIDS: lid.rotation_euler.x = 0
    preview('woodcrate-spot', (1.3, -1.8, 4.2), (1.3, 3.4, 0), lens=30)
