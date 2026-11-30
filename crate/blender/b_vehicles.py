# Crate & Caliber – Fahrzeuge (vehicles.glb): Sackkarre, Hubwagen, Gabelstapler, schwerer Lkw, gepanzerter Lkw.
# Vorgaben: crate/AUSBAU.md Abschnitt 5 „vehicles.glb“, crate/ASSETS.md (Look, Achsen, Physik-col, Teile mit Drehpunkt).
#   /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python crate/blender/b_vehicles.py [-- --nopreview] [v_cart …]
#
# Konventionen (wie p_truck in b_props.py): Front/Fahrtrichtung +x, oben +z, Ursprung Mitte unten (Bounding Box, z = 0 Boden).
# Bewegliche Teile = Kind-Mesh mit Prop `part`, Ursprung auf dem Drehpunkt; Props beschreiben Achse/Weg in Blender-Achsen
# (Blender y = three.js −z, Blender z = three.js y). Marken an beweglichen Teilen hängen am Teil (wandern mit).
#   v_cart     Sackkarre: wheel_l / wheel_r (Ursprung Nabe, axis y), m_grip, m_load_0 / m_load_1 (rz = π/2: Kiste quer, 1,30 m entlang y)
#   v_jack     Hubwagen: forks (Heben = +z um Prop lift = 0,12), handle (Gelenk, dreht um y; Prop pull = Winkel ganz unten), m_grip (am Griff), m_fork (am forks)
#   v_forklift Stapler: mast (neigt um y, Prop tilt = [hinten, vorn] rad), darin carriage (+z bis Prop lift, Gabel oben dann 4,4 m) und
#              mast2 (Innenmast, +z = carriage-Hub × Prop ratio 0,5); steer (Lenkrad, dreht um eigene lokale z), wheel_0..3 (0/1 vorn, 2/3 hinten lenkt),
#              m_seat, m_eye (~2,05 m), m_fork (am carriage)
#   p_truck_heavy / p_truck_armor: wie p_truck (wheel_<n>, gate, light_l/r, bed_<n>)
import os; __core__ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'core.py'); exec(compile(open(__core__).read(), __core__, 'exec'))
from mathutils import Euler

PI = math.pi
PAL.update({
    'veh_red':    ('#b8312a', .45, .35),   # Sackkarre: Stahlrohr rot lackiert
    'veh_black':  ('#1f2124', .55, .35),   # schwarz lackierter Stahl (Schaufel, Fahrerschutzdach, Fahrgestell)
    'veh_blue':   ('#2c5d97', .45, .3),    # Hubwagen
    'veh_yellow': ('#eab21d', .45, .15),   # Gabelstapler
    'veh_mast':   ('#2a2c30', .45, .55),   # Hubmast
    'veh_fork':   ('#3b3e42', .4, .75),    # Gabelzinken
    'veh_seat':   ('#232528', .85, 0),     # Sitzbezug
    'veh_poly':   ('#b8452b', .6, 0),      # Polyurethan-Rollen
    'veh_rim':    ('#d4d1c8', .45, .3),    # Felgen Stapler
    'veh_amber':  ('#f08a1c', .3, 0),      # Blinker, Rundumleuchte
    'veh_tail':   ('#c0221d', .3, 0),      # Rücklicht
    'veh_lens':   ('#f2ead0', .1, 0),      # Scheinwerferglas
    'veh_wood2':  ('#946638', .75, 0),     # zweiter Holzton Ladefläche
    'veh_armor':  ('#4b5143', .6, .35),    # Panzerstahl
    'veh_armor_d':('#353930', .6, .4),     # Panzerstahl dunkel (Läden, Boden)
    'veh_orange': ('#e0701e', .55, 0),     # Sicherheitsgurt, Akzente
    'veh_lpg':    ('#d9dcd8', .4, .3),     # Gasflasche
    'veh_green':  ('#3c9a4a', .5, 0),      # Taster
})

# ================================================================ Geometrie-Hilfen (aus b_props.py kopiert)
AX = {'X': Vector((1, 0, 0)), 'Y': Vector((0, 1, 0)), 'Z': Vector((0, 0, 1))}

def frange(a, b, s):
    out = []; x = a
    while x <= b + 1e-6: out.append(round(x, 5)); x += s
    return out

def lin(a, b, n): return [a + (b - a) * i / (n - 1) for i in range(n)] if n > 1 else [(a + b) / 2]

def R(bm, a, axis='Z', cent=(0, 0, 0)):
    bmesh.ops.rotate(bm, cent=cent, matrix=Matrix.Rotation(a, 3, axis), verts=bm.verts); return bm

def B(sx, sy, sz, x=0, y=0, z=0, rz=0): return box(sx, sy, sz, at=(x, y, z), rz=rz)
def BX(x0, x1, y0, y1, z0, z1): return box(abs(x1 - x0), abs(y1 - y0), abs(z1 - z0), at=((x0 + x1) / 2, (y0 + y1) / 2, min(z0, z1)))
def BS(x0, x1, s, a, b, z0, z1): return BX(x0, x1, *sorted((s * a, s * b)), z0, z1)   # Quader auf Seite s (y von s·a bis s·b)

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

def bend(pts, rad=.05, n=3):
    """Polylinie mit gerundeten Ecken (Rohrbögen)."""
    pts = [Vector(p) for p in pts]; out = [pts[0]]
    for i in range(1, len(pts) - 1):
        a, b, c = pts[i - 1], pts[i], pts[i + 1]
        d0, d1 = (a - b), (c - b); r_ = min(rad, d0.length * .45, d1.length * .45)
        p0, p1 = b + d0.normalized() * r_, b + d1.normalized() * r_
        for j in range(n + 1):
            t = j / n; out.append((p0 * (1 - t) + b * t) * (1 - t) + (b * (1 - t) + p1 * t) * t)
    out.append(pts[-1]); return out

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

def rivet(c, nrm, r=.012):
    bm = dome(r, seg=6, rings=2, h=r * .6)
    if nrm == '-y': R(bm, PI / 2, 'X')
    elif nrm == '+y': R(bm, -PI / 2, 'X')
    elif nrm == '+x': R(bm, PI / 2, 'Y')
    elif nrm == '-x': R(bm, -PI / 2, 'Y')
    elif nrm == '-z': R(bm, PI, 'X')
    return move(bm, c)

def bolt(c, nrm, r=.012):
    """Sechskant-Schraubenkopf (6 Ecken) auf einer Fläche."""
    bm = cyl(r, r * .7, seg=6)
    if nrm == '-y': R(bm, PI / 2, 'X')
    elif nrm == '+y': R(bm, -PI / 2, 'X')
    elif nrm == '+x': R(bm, PI / 2, 'Y')
    elif nrm == '-x': R(bm, -PI / 2, 'Y')
    elif nrm == '-z': R(bm, PI, 'X')
    return move(bm, c)

def label(k, o, u, v, n, w, h, base='paint_w'):
    """Typenschild: helle Platte mit drei dunklen Schriftzeilen."""
    k(plate([(0, 0), (w, 0), (w, h), (0, h)], o, u, v, n, .002), base)
    for f, lw in ((.74, .8), (.5, .55), (.28, .65)):
        k(plate([(w * .1, h * (f - .06)), (w * (.1 + lw), h * (f - .06)), (w * (.1 + lw), h * (f + .06)), (w * .1, h * (f + .06))], o, u, v, n, .0034), 'frame_dark')

def arcband(cx, cz, rad, y0, y1, a0, a1, n=10, t=.015):
    """Gebogenes Blech (Kotflügel-Innenschale) um die y-Achse durch (cx, cz)."""
    rings = []
    for i in range(n + 1):
        a = a0 + (a1 - a0) * i / n; ca, sa = math.cos(a), math.sin(a); ro = rad + t
        rings.append([Vector((cx + rad * ca, y0, cz + rad * sa)), Vector((cx + ro * ca, y0, cz + ro * sa)),
                      Vector((cx + ro * ca, y1, cz + ro * sa)), Vector((cx + rad * ca, y1, cz + rad * sa))])
    return loft(rings, True, True)

def wpos(o):
    """Weltposition eines (unrotierten) Bauobjekts aus der Kette der Ortsangaben."""
    p = Vector()
    while o: p += o.location; o = o.parent
    return p

class Kit:
    """Sammelt Einzelteile (je eigenes Material/Fase) und fügt sie am Ende zu einem Mesh zusammen.
    done(): Ursprung auf pivot (Weltkoordinaten), auch für Teile in Teilen; rot = Euler des Teils (Mesh wird in Teil-Koordinaten gebracht)."""
    def __init__(s, name): s.name, s.o = name, []
    def __call__(s, bm, mat, bev=None, sharp=40):
        o = obj('_k', bm, mat, bev=bev, sharp=sharp); s.o.append(o); return o
    def done(s, name, parent, pivot=(0, 0, 0), rot=None, **props):
        o = join(s.o, name); s.o = []; pv = Vector(pivot)
        mw = Matrix.Translation(pv) @ (Euler(rot).to_matrix().to_4x4() if rot else Matrix())
        o.data.transform(mw.inverted())
        o.parent = parent; o.location = pv - wpos(parent)
        if rot: o.rotation_euler = rot
        for kk, v in props.items(): o[kk] = v if isinstance(v, (int, float, str)) else json.dumps(v)
        return o

def col(parent, sx, sy, sz, c, rz=0.0, rx=0.0, ry=0.0):
    """Unsichtbarer Physik-Quader <parent>.col_<n> (8 Ecken, keine Fase). c = Mitte in Welt-/Modell-Koordinaten."""
    n = sum(1 for ch in parent.children if ch.get('col'))
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=bm.verts)
    if rx: R(bm, rx, 'X')
    if ry: R(bm, ry, 'Y')
    if rz: R(bm, rz, 'Z')
    move(bm, Vector(c) - wpos(parent))
    me = bpy.data.meshes.new(f'{parent.name}.col_{n}'); bm.to_mesh(me); bm.free(); me.materials.append(M('frame_dark'))
    o = bpy.data.objects.new(f'{parent.name}.col_{n}', me); bpy.context.scene.collection.objects.link(o)
    o.parent = parent; o['col'] = 1; o.hide_render = True
    return o

def colx(parent, x0, x1, y0, y1, z0, z1):
    x0, x1 = sorted((x0, x1)); y0, y1 = sorted((y0, y1)); z0, z1 = sorted((z0, z1))
    return col(parent, x1 - x0, y1 - y0, z1 - z0, ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))

def mk(name, at, parent, rz=0.0, **props):
    """Marke in Weltkoordinaten an ein (auch bewegliches) Teil hängen."""
    return mark(name, tuple(Vector(at) - wpos(parent)), parent, rz=rz, **props)

def gwheel(name, parent, c, rad, wid, side, rim, tread=16, seg=18, nuts=5, lip=True, tseg=2, **props):
    """Luft-/Vollgummireifen mit Profil, Felge in einer Mulde, Nabe, Radmuttern. Ursprung = Nabe, dreht um y."""
    k = Kit(name); c = Vector(c); s = side
    th = rad * .085; bw = 2 * PI * rad / tread * .48
    t = CY(rad - th * .45, wid, c, 'Y', seg=seg); recess(t, (0, s, 0), rad * .26, wid * .22); k(t, 'tire', bev=(rad * .1, tseg))
    for j in range(tread):
        a = 2 * PI * j / tread; dy = wid * .2 if j % 2 else -wid * .2
        bm = box(bw, wid * .46, th, at=(0, dy, rad - th)); R(bm, .32 if j % 2 else -.32, 'Z', cent=(0, dy, 0)); R(bm, a, 'Y'); k(move(bm, c), 'tire')
    yd = s * (wid / 2 - wid * .22)                     # Muldenboden
    k(CY(rad * .7, .024, c + Vector((0, yd + s * .007, 0)), 'Y', seg=seg), rim, bev=(.004, 1))
    if lip: k(torus(rad * .69, rad * .045, at=tuple(c + Vector((0, yd + s * .02, 0))), seg=seg, seg2=4, axis='Y'), rim)
    k(CY(rad * .3, .03, c + Vector((0, yd + s * .025, 0)), 'Y', seg=10), 'frame_dark', bev=(.004, 1))
    k(CY(rad * .14, .03, c + Vector((0, yd + s * .04, 0)), 'Y', seg=8), 'gun_steel', bev=(.003, 1))
    for j in range(nuts):
        a = 2 * PI * j / nuts; k(CY(rad * .045, .02, c + Vector((math.cos(a) * rad * .21, yd + s * .043, math.sin(a) * rad * .21)), 'Y', seg=6), 'steel_grey')
    k(CY(rad * .03, rad * .12, c + Vector((rad * .5, yd + s * .03, rad * .2)), 'Y', seg=6), 'rubber')   # Ventil
    w = k.done(name, parent, pivot=tuple(c), part='wheel', axis='y', radius=round(rad, 3), **props)
    col(w, rad * 1.414, wid, rad * 1.414, tuple(c))      # einbeschriebener Quader wie p_truck (dreht ohne Überstand)
    return w

def recenter(r):
    """Ursprung = Mitte der sichtbaren Bounding Box in x, auf der Symmetrieachse (y = 0) und am Boden (z = 0, Reifen stehen auf)."""
    bpy.context.view_layer.update()
    ms = [o for o in _desc(r) if o.type == 'MESH' and not o.get('col')]
    pts = [o.matrix_world @ Vector(c) for o in ms for c in o.bound_box]
    cx = (min(p.x for p in pts) + max(p.x for p in pts)) / 2; cy = (min(p.y for p in pts) + max(p.y for p in pts)) / 2
    cz = min(p.z for p in pts)
    for ch in r.children: ch.location.x -= round(cx, 4)
    bpy.context.view_layer.update()

# ================================================================ v_cart – Sackkarre
def build_cart():
    r = root('v_cart', kind='cart', slots=2, crate='1.30x0.80x0.62'); k = Kit('cart')
    RY, TR = .24, .016
    for s in (-1, 1):
        y = s * RY
        rail = bend([(-.02, y, .03), (-.02, y, 1.2), (-.09, y, 1.36), (-.36, y, 1.49)], .08, 3)
        k(tube(rail, TR, 7), 'veh_red')
        k(tube([(-.21, y, 1.418), (-.37, y, 1.495)], .021, 7), 'rubber')   # Griffgummi
        k(CY(.022, .008, (-.37, y, 1.495), 'X', seg=8), 'rubber')
        for z in (.42, .82): k(bolt((-.002, y, z), '+x', .009), 'gun_steel')
        # Radhalter (Knotenblech) und Kufe für Treppen
        k(plate([(-.036, .02), (-.036, .34), (-.175, .19), (-.175, .085)], (0, s * .262, 0), (1, 0, 0), (0, 0, 1), (0, s, 0), .008), 'veh_red', bev=(.002, 1))
        k(tube(bend([(-.025, s * .2, .9), (-.13, s * .2, .62), (-.205, s * .2, .34), (-.2, s * .2, .2)], .06, 2), .011, 6), 'veh_black')
        k(rod((-.025, s * .2, .9), (-.02, y, .92), .009, 6), 'veh_black')
        k(rod((-.2, s * .2, .2), (-.15, s * .2, .14), .009, 6), 'veh_black')
    for z, rr_ in ((.4, .013), (.8, .013), (1.18, .014)):
        k(rod((-.02, -RY, z), (-.02, RY, z), rr_, 6), 'veh_red')
    k(rod((-.26, -RY, 1.445), (-.26, RY, 1.445), .013, 6), 'veh_red')       # Querholm zwischen den Griffen
    # Schild zwischen den Holmen
    k(BX(-.032, -.02, -.13, .13, .96, 1.08), 'veh_red', bev=(.003, 1))
    label(k, (-.02, -.11, .975), (0, 1, 0), (0, 0, 1), (1, 0, 0), .22, .09)
    for y in (-.115, .115): k(bolt((-.018, y, 1.065), '+x', .006), 'gun_steel')
    # Schaufel mit Rückwinkel, Warnstreifen
    sh = BX(-.04, .42, -.31, .31, 0, .012)
    for v in sh.verts:
        if v.co.x > .4 and v.co.z > .006: v.co.x -= .012
    k(sh, 'veh_black', bev=(.003, 1))
    k(BX(-.04, -.006, -.29, .29, .012, .09), 'veh_black', bev=(.004, 1))
    for y in (-.26, -.13, 0, .13, .26): k(BX(.0, .3, y - .006, y + .006, .012, .0145), 'frame_dark')   # Sicken
    hazard(k, (.34, -.31, .012), (0, 1, 0), (1, 0, 0), (0, 0, 1), .62, .06, sw=.045)
    for y in (-.2, .2): k(bolt((-.006, y, .06), '+x', .008), 'gun_steel')
    # Achse mit Splinten
    k(rod((-.14, -.39, .13), (-.14, .39, .13), .011, 8), 'gun_steel')
    for s in (-1, 1):
        k(CY(.016, .012, (-.14, s * .378, .13), 'Y', seg=8), 'gun_steel'); k(torus(.007, .002, at=(-.14, s * .386, .14), seg=6, seg2=3, axis='X'), 'gun_steel')
        k(CY(.022, .03, (-.14, s * .27, .13), 'Y', seg=8), 'veh_red')
    for nm, s in (('l', 1), ('r', -1)): gwheel(f'v_cart.wheel_{nm}', r, (-.14, s * .33, .13), .13, .085, s, 'veh_red', tread=12, seg=14, nuts=4, lip=False, tseg=1)
    k.done('v_cart.body', r)
    mk('m_grip', (-.27, 0, 1.455), r)
    mk('m_load_0', (.4, 0, .012), r, rz=PI / 2, w=1.3, d=.8, h=.62)
    mk('m_load_1', (.4, 0, .632), r, rz=PI / 2, w=1.3, d=.8, h=.62)
    colx(r, -.04, .42, -.31, .31, 0, .012)            # Schaufel
    colx(r, -.045, -.004, -.27, .27, .012, 1.22)      # Rahmen (Anlage der Kisten)
    colx(r, -.38, -.04, -.27, .27, 1.2, 1.5)          # Griffe
    return r

# ================================================================ v_jack – Hubwagen
FY = .19   # Gabelmitten ±y (Europalette Schmalseite: Öffnungen 227,5 mm, Mitte ±186 mm)
def build_jack():
    r = root('v_jack', kind='jack', lift=.12, fork_len=1.15); k = Kit('jack')
    B_ = 'veh_blue'
    # --- Körper (bleibt am Boden): Pumpe, Lenkrollen, Lastrollen mit Schubstangen
    k(CY(.056, .3, (-.13, 0, .33), seg=14), B_, bev=(.006, 1))
    k(CY(.068, .05, (-.13, 0, .455), seg=14), B_, bev=(.008, 1))
    k(CY(.04, .03, (-.13, 0, .175), seg=12), 'frame_dark')
    for s in (-1, 1):
        k(BS(-.19, -.07, s, .1, .114, .03, .19), 'frame_dark', bev=(.003, 1))   # Lenkgabel
        k(BS(-.2, -.06, s, .07, .114, .16, .18), 'frame_dark')
        k(bolt((-.13, s * .114, .085), '+y' if s > 0 else '-y', .01), 'gun_steel')
        k(CY(.085, .046, (-.13, s * .055, .085), 'Y', seg=16), 'veh_poly', bev=(.01, 1))
        k(CY(.05, .05, (-.13, s * .055, .085), 'Y', seg=10), 'frame_dark')
        k(BS(-.18, -.08, s, .055, .07, .48, .58), B_, bev=(.004, 1))          # Gelenkwangen der Deichsel
    k(rod((-.13, -.12, .085), (-.13, .12, .085), .01, 6), 'gun_steel')
    k(rod((-.13, -.085, .53), (-.13, .085, .53), .012, 8), 'gun_steel')
    for s in (-1, 1): k(CY(.016, .01, (-.13, s * .088, .53), 'Y', seg=6), 'gun_steel')
    k(BX(-.19, -.07, -.07, .07, .46, .48), B_, bev=(.003, 1))
    k(rod((-.2, -.04, .3), (-.2, -.04, .44), .008, 6), 'gun_steel')       # Ablassventil-Gestänge
    k(tube([(-.075, .04, .25), (-.03, .07, .27), (-.03, .07, .33), (-.075, .045, .36)], .009, 6), 'rubber')   # Hydraulikschlauch
    k(CY(.012, .02, (-.13, .056, .42), 'Y', seg=6), 'frame_dark')
    for yc in (-FY, FY):
        k(rod((-.02, yc, .052), (.84, yc, .052), .01, 6), 'gun_steel')       # Schubstange im Gabelkanal
        for x in (.88, .98):
            k(CY(.036, .066, (x, yc, .04), 'Y', seg=12), 'veh_poly', bev=(.006, 1))
            k(CY(.012, .14, (x, yc, .04), 'Y', seg=6), 'gun_steel')
        for s in (-1, 1): k(BX(.83, 1.03, yc + s * .066, yc + s * .072, .02, .07), 'frame_dark', bev=(.002, 1))
        k(BX(.83, .86, yc - .066, yc + .066, .05, .07), 'frame_dark')
    k.done('v_jack.body', r)
    # --- Gabeln (heben um 0,12 m): Gabelkanäle, Spitzen mit Einfahrrollen, Rückwand, Hubchassis
    f = Kit('forks')
    for yc in (-FY, FY):
        ch = BX(0, 1.0, yc - .08, yc + .08, .035, .085); recess(ch, (0, 0, -1), .006, .043); f(ch, B_, bev=(.003, 1))
        f(loft([[Vector((1.0, yc - .08, .035)), Vector((1.0, yc + .08, .035)), Vector((1.0, yc + .08, .085)), Vector((1.0, yc - .08, .085))],
                [Vector((1.15, yc - .045, .028)), Vector((1.15, yc + .045, .028)), Vector((1.15, yc + .045, .058)), Vector((1.15, yc - .045, .058))]],
               True, True), B_, bev=(.006, 2))
        f(CY(.018, .07, (1.1, yc, .026), 'Y', seg=8), 'veh_poly')
        for s in (-1, 1): f(BX(1.07, 1.13, yc + s * .042, yc + s * .048, .018, .05), 'frame_dark')
        f(BX(.06, .5, yc - .081, yc + .081, .0849, .0861), 'frame_dark')          # Antirutsch-Streifen
        for x in (.2, .6): f(BX(x, x + .2, yc - .081, yc + .081, .086, .0875), 'hazard_k')
    f(BX(-.035, 0, -.29, .29, .035, .3), B_, bev=(.006, 2))                       # Rückwand
    hazard(f, (.0005, -.27, .11), (0, 1, 0), (0, 0, 1), (1, 0, 0), .54, .16, sw=.045)
    f(BX(-.25, -.035, -.21, .21, .19, .3), B_, bev=(.01, 2))                      # Hubchassis um die Pumpe
    f(BX(-.2, -.06, -.07, .07, .3, .315), 'frame_dark')
    label(f, (-.21, -.2105, .21), (1, 0, 0), (0, 0, 1), (0, -1, 0), .12, .07)
    for s in (-1, 1):
        for z in (.23, .27): f(bolt((-.03, s * .2105, z), '+y' if s > 0 else '-y', .007), 'gun_steel')
    forks = f.done('v_jack.forks', r, pivot=(0, 0, .085), part='forks', axis='z', lift=.12)
    for yc in (-FY, FY): colx(forks, 0, 1.15, yc - .08, yc + .08, .035, .085)
    colx(forks, -.25, 0, -.29, .29, .035, .3)
    mk('m_fork', (.575, 0, .085), forks, w=.54, l=1.15)
    # --- Deichsel (Gelenk bei x −0,13, z 0,53): Flachstäbe, Rohr, D-Griff mit Hebel
    h = Kit('handle')
    for s in (-1, 1): h(bar((-.13, s * .042, .5), (-.13, s * .03, .86), .045, .012, nh=(0, 1, 0)), B_, bev=(.002, 1))
    h(BX(-.16, -.1, -.045, .045, .82, .88), B_, bev=(.005, 1))
    h(rod((-.13, 0, .86), (-.13, 0, 1.08), .017, 10), B_)
    h(BX(-.15, -.11, -.03, .03, .6, .66), 'frame_dark', bev=(.003, 1))              # Pumpkolben-Kopf
    h(tube(bend([(-.13, -.02, 1.07), (-.13, -.14, 1.13), (-.13, -.14, 1.25), (-.13, .14, 1.25), (-.13, .14, 1.13), (-.13, .02, 1.07)], .035, 2), .015, 8), B_)
    h(tube([(-.13, -.1, 1.25), (-.13, .1, 1.25)], .021, 10), 'rubber', bev=(.003, 1))
    h(bar((-.13, .05, 1.19), (-.13, -.06, 1.21), .022, .01, nh=(1, 0, 0)), 'veh_red', bev=(.002, 1))   # Hebel heben/neutral/senken
    h(CY(.008, .03, (-.13, .05, 1.19), 'X', seg=6), 'gun_steel')
    handle = h.done('v_jack.handle', r, pivot=(-.13, 0, .53), part='handle', axis='y', pull=-1.25)
    col(handle, .06, .3, .76, (-.13, 0, .9))
    mk('m_grip', (-.13, 0, 1.25), handle)
    colx(r, -.22, -.04, -.13, .13, 0, .56)              # Pumpe + Lenkrollen
    for yc in (-FY, FY): colx(r, .83, 1.03, yc - .07, yc + .07, 0, .035)   # Lastrollen
    return r

# ================================================================ v_forklift – Gabelstapler
MP = Vector((.5, 0, .33))        # Drehpunkt Hubmast (Neigen um y)
CP = Vector((.695, 0, .05))      # Gabelträger: Gabelrücken oben (Hub = +z)
def build_forklift():
    r = root('v_forklift', kind='forklift', capacity=2500); k = Kit('fl')
    Y, K = 'veh_yellow', 'veh_black'
    # --- Fahrgestell, Achsen
    k(BX(-.36, .36, -.3, .3, .14, .46), K, bev=(.01, 1))
    k(CY(.09, .6, (0, 0, .33), 'Y', seg=12), K)
    for s in (-1, 1):
        k(CY(.13, .05, (0, s * .285, .33), 'Y', seg=14), 'frame_dark', bev=(.008, 1))       # Bremstrommel
        k(BS(.3, .46, s, .22, .3, .24, .42), K, bev=(.008, 1))                               # Mastlager
        k(BS(-1.53, -1.37, s, .0, .26, .2, .3), K, bev=(.008, 1))                            # Lenkachse
        k(CY(.035, .12, (-1.45, s * .27, .26), seg=8), 'gun_steel')                          # Achsschenkel
    k(rod((-1.37, -.24, .22), (-1.37, .24, .22), .014, 6), 'gun_steel')                      # Spurstange
    k(CY(.06, .14, (-1.45, 0, .3), 'X', seg=10), 'frame_dark')                               # Lenkzylinder
    # --- Kotflügel vorn (flach, mit Innenschale, Trittfläche)
    for s in (-1, 1):
        k(BS(-.38, .36, s, .3, .58, .72, .76), Y, bev=(.012, 2))
        k(arcband(0, .33, .37, *sorted((s * .31, s * .57)), math.radians(10), math.radians(170), 10, .014), 'frame_dark')
        k(BS(-.28, .28, s, .35, .53, .76, .765), 'frame_dark')
        for x in frange(-.24, .24, .06): k(BS(x - .012, x + .012, s, .36, .52, .765, .771), 'frame_dark')
        k(BS(-.3, .0, s, .56, .63, .36, .39), K, bev=(.004, 1))                              # Trittstufe
        for x in (-.26, -.04): k(BS(x - .012, x + .012, s, .55, .58, .39, .74), K)
        k(BS(.34, .36, s, .3, .58, .45, .72), Y, bev=(.004, 1))
    # --- Fahrerplatz: Boden, Pedale, Armaturenträger, Lenksäule, Hebel
    k(BX(-.36, .12, -.3, .3, .46, .5), 'frame_dark', bev=(.004, 1))
    for x in frange(-.32, .08, .05): k(BX(x - .01, x + .01, -.27, .27, .5, .505), 'frame_dark')
    for y, w_ in ((-.13, .07), (.02, .09), (.15, .09)):
        k(bar((.02, y, .51), (.1, y, .62), w_, .02, nh=(-1, 0, 1)), 'rubber', bev=(.003, 1))
    k(BX(.12, .29, -.28, .28, .5, 1.0), Y, bev=(.03, 2))
    k(BX(.1, .3, -.3, .3, 1.0, 1.06), 'frame_dark', bev=(.012, 2))
    k(bar((.13, -.12, 1.07), (.19, -.12, 1.09), .14, .02, nh=(-.3, 0, 1)), 'frame_dark')
    k(bar((.13, -.12, 1.08), (.185, -.12, 1.097), .12, .012, nh=(-.3, 0, 1)), 'screen')     # Anzeige
    k(CY(.012, .02, (.2, .12, 1.065), seg=8), 'gun_steel'); k(B(.004, .03, .008, .2, .12, 1.075), 'gun_steel')   # Zündschloss
    for y in (.05, .09): k(CY(.01, .012, (.15, y, 1.06), seg=8), 'veh_green')
    label(k, (.12, .2905, .62), (1, 0, 0), (0, 0, 1), (0, 1, 0), .14, .09)
    label(k, (.29, -.2905, .62), (-1, 0, 0), (0, 0, 1), (0, -1, 0), .14, .09)
    sn = Vector((-math.sin(.52), 0, math.cos(.52))); hub = Vector((.02, 0, 1.32))
    k(rod(hub - sn * .36, hub - sn * .05, .03, 10), K)
    k(rod(hub - sn * .38, hub - sn * .26, .05, 10), 'rubber')   # Faltenbalg
    for i, y in enumerate((-.2, -.24, -.28)):
        k(rod((.2, y, 1.06), (.15, y, 1.24), .008, 6), 'gun_steel')
        k(dome(.022, at=(.15, y, 1.232), seg=8, rings=3), 'veh_red' if i == 0 else 'rubber')
    # Lenkrad (Teil steer, dreht um eigene lokale z)
    st = Kit('steer'); mw = Matrix.Translation(hub) @ Matrix.Rotation(-.52, 4, 'Y')
    for bm, m_ in ((torus(.165, .018, seg=22, seg2=6, axis='Z'), 'rubber'), (CY(.045, .05, (0, 0, -.01), seg=12), 'frame_dark'),
                   (CY(.03, .012, (0, 0, .03), seg=10), 'veh_yellow'), (CY(.012, .06, (.13, -.06, .03), seg=8), 'rubber')):
        bmesh.ops.transform(bm, matrix=mw, verts=bm.verts); st(bm, m_)
    for a in (PI / 2, PI * 7 / 6, PI * 11 / 6):
        bm = bar((math.cos(a) * .04, math.sin(a) * .04, 0), (math.cos(a) * .155, math.sin(a) * .155, -.012), .03, .012, nh=(0, 0, 1))
        bmesh.ops.transform(bm, matrix=mw, verts=bm.verts); st(bm, 'frame_dark')
    st.done('v_forklift.steer', r, pivot=tuple(hub), rot=(0, -.52, 0), part='steer', axis='z')
    # --- Motorhaube, Seitenwände mit Lüftung, Sitz
    k(BX(-1.15, -.36, -.56, .56, .3, .95), Y, bev=(.03, 2))
    k(BX(-1.15, -.36, -.54, .54, .95, 1.02), Y, bev=(.02, 2))
    k(BX(-1.12, -.4, -.48, .48, 1.02, 1.025), 'frame_dark')
    for s in (-1, 1):
        for x in frange(-1.0, -.6, .05): k(BS(x - .012, x + .012, s, .558, .565, .55, .82), 'frame_dark')
        for z in (.5, .9): k(bolt((-.4, s * .561, z), '+y' if s > 0 else '-y', .01), 'gun_steel')
        k(BS(-1.15, -.36, s, .555, .565, .3, .34), K)
    k(BX(-.66, -.3, -.2, .2, 1.02, 1.08), 'frame_dark', bev=(.008, 1))
    k(BX(-.72, -.26, -.25, .25, 1.08, 1.17), 'veh_seat', bev=(.035, 2))
    k(bar((-.69, 0, 1.13), (-.76, 0, 1.64), .46, .1, nh=(1, 0, .14)), 'veh_seat', bev=(.03, 2))
    for s in (-1, 1):
        k(bar((-.6, s * .27, 1.13), (-.66, s * .27, 1.36), .1, .04, nh=(0, 1, 0)), 'veh_seat', bev=(.012, 1))
        k(tube([(-.7, s * .25, 1.22), (-.6, s * .26, 1.17), (-.46, s * .255, 1.16)], .012, 4), 'veh_orange')   # Gurt
    k(BX(-.5, -.44, -.26, -.24, 1.13, 1.18), 'veh_red')                                               # Gurtschloss
    # --- Gegengewicht (gerundet hinten), Unterteil, Stoßfänger, Leuchten, Kupplung
    rad = .2; pts = [(-1.15, -.56), (-1.15, .56)]
    pts += [(-1.95 + rad + rad * math.cos(PI / 2 + PI / 2 * i / 4), .56 - rad + rad * math.sin(PI / 2 + PI / 2 * i / 4)) for i in range(5)]
    pts += [(-1.95 + rad + rad * math.cos(PI + PI / 2 * i / 4), -.56 + rad + rad * math.sin(PI + PI / 2 * i / 4)) for i in range(5)]
    k(plate(pts[::-1], (0, 0, .56), (1, 0, 0), (0, 1, 0), (0, 0, 1), .66), Y, bev=(.04, 2))
    k(BX(-1.95, -1.15, -.25, .25, .2, .56), K, bev=(.02, 1))
    for s in (-1, 1): k(BS(-1.93, -1.15, s, .47, .56, .36, .56), K, bev=(.015, 1))
    k(BX(-1.98, -1.74, -.56, .56, .2, .56), K, bev=(.03, 2))
    hazard(k, (-1.955, .32, .66), (0, -1, 0), (0, 0, 1), (-1, 0, 0), .64, .14, sw=.07)
    k(BX(-1.995, -1.96, -.09, .09, .3, .5), 'frame_dark', bev=(.006, 1))
    k(CY(.022, .3, (-1.99, 0, .42), seg=8), 'gun_steel'); k(torus(.035, .008, at=(-1.99, 0, .58), seg=10, seg2=4, axis='X'), 'gun_steel')
    for s in (-1, 1):
        k(BX(-1.93, -1.88, s * .3 - .07, s * .3 + .07, 1.07, 1.14), 'frame_dark', bev=(.006, 1))
        k(BX(-1.935, -1.93, s * .3 - .06, s * .3 - .005, 1.08, 1.13), 'veh_tail'); k(BX(-1.935, -1.93, s * .3 + .005, s * .3 + .06, 1.08, 1.13), 'veh_amber')
    for x in frange(-1.85, -1.3, .055): k(BX(x - .015, x + .015, -.36, .36, 1.219, 1.224), 'frame_dark')   # Kühlergitter oben
    # Gasflasche quer auf dem Gegengewicht
    k(CY(.16, .7, (-1.26, 0, 1.4), 'Y', seg=16), 'veh_lpg', bev=(.06, 2))
    for y in (-.22, .22):
        k(arcband(-1.26, 1.4, .162, y - .025, y + .025, PI * .9, PI * 2.1, 10, .008), 'frame_dark')
        k(BX(-1.42, -1.1, y - .025, y + .025, 1.22, 1.27), 'frame_dark')
    k(CY(.03, .05, (-1.26, .37, 1.45), 'Y', seg=8), 'gun_steel'); k(tube([(-1.26, .4, 1.45), (-1.2, .45, 1.35), (-1.1, .45, 1.1), (-1.0, .5, .9)], .01, 6), 'rubber')
    # --- Fahrerschutzdach
    for s in (-1, 1):
        k(BS(-1.0, -.92, s, .46, .54, 1.02, 2.2), K, bev=(.01, 1))
        k(bar((.28, s * .5, .76), (.06, s * .5, 2.2), .07, .07, nh=(0, 1, 0)), K, bev=(.01, 1))
        k(BS(.18, .36, s, .44, .56, .76, .8), K, bev=(.006, 1))
        k(BS(-1.04, -.88, s, .44, .56, 1.02, 1.05), K, bev=(.006, 1))
        k(BS(-1.02, .12, s, .48, .55, 2.16, 2.24), K, bev=(.008, 1))
        k(BS(.04, .14, s, .45, .56, 1.95, 2.0), K)                                         # Arbeitsscheinwerfer-Halter
        k(BX(.1, .18, s * .5 - .06, s * .5 + .06, 1.98, 2.08), 'frame_dark', bev=(.008, 1))
        k(BX(.18, .185, s * .5 - .05, s * .5 + .05, 1.99, 2.07), 'veh_lens')
        mk(f'light_{"l" if s > 0 else "r"}', (.19, s * .5, 2.03), r, color='#fff2d0', power=120, kind='spot')
    k(BX(-1.02, -.94, -.55, .55, 2.16, 2.24), K, bev=(.008, 1)); k(BX(.04, .12, -.55, .55, 2.16, 2.24), K, bev=(.008, 1))
    for x in frange(-.86, -.06, .1): k(BX(x - .018, x + .018, -.48, .48, 2.18, 2.22), K)
    k(tube([(.235, .45, 1.15), (.2, .45, 1.2), (.15, .45, 1.6), (.13, .46, 1.66)], .016, 6), 'rubber')   # Haltegriff
    k(tube([(.08, .54, 2.0), (.12, .7, 2.06)], .01, 6), K); k(BX(.1, .14, .66, .8, 1.98, 2.12), 'frame_dark', bev=(.008, 1)); k(BX(.095, .1, .67, .79, 1.99, 2.11), 'glass')
    k(CY(.06, .04, (-.98, 0, 2.26), seg=12), 'frame_dark'); k(dome(.055, at=(-.98, 0, 2.28), seg=12, rings=4, h=.1), 'veh_amber')
    for a in range(4): k(rod((-.98 + .062 * math.cos(a * PI / 2), .062 * math.sin(a * PI / 2), 2.28), (-.98 + .04 * math.cos(a * PI / 2), .04 * math.sin(a * PI / 2), 2.39), .004, 4), 'frame_dark')
    # Neigezylinder (Gehäuse am Körper), Hubschlauch
    for s in (-1, 1):
        k(rod((.06, s * .36, 1.0), (.3, s * .36, 1.02), .042, 10), K); k(CY(.025, .1, (.06, s * .36, 1.0), 'Y', seg=8), 'gun_steel')
    k(tube([(.27, 0, .55), (.33, 0, .38), (.38, 0, .2)], .014, 6), 'rubber')
    k.done('v_forklift.body', r)
    # --- Hubmast (neigt um y) mit Innenmast und Gabelträger
    m = Kit('mast'); MK = 'veh_mast'
    for s in (-1, 1):
        m(BS(.44, .56, s, .44, .46, .08, 2.5), MK, bev=(.005, 1))
        for x0, x1 in ((.44, .46), (.54, .56)): m(BS(x0, x1, s, .38, .46, .08, 2.5), MK, bev=(.004, 1))
        m(CY(.05, .1, (.5, s * .35, .33), 'Y', seg=10), MK, bev=(.006, 1))
        m(rod((.28, s * .36, 1.02), (.44, s * .36, 1.04), .022, 8), 'chrome'); m(BS(.42, .46, s, .32, .4, .98, 1.08), MK)
        m(tube([(.43, s * .3, .2), (.42, s * .3, 1.2), (.42, s * .3, 2.35)], .011, 6), 'rubber')
        for z in (.6, 1.4, 2.2): m(bolt((.5, s * .462, z), '+y' if s > 0 else '-y', .012), 'gun_steel')
    m(CY(.03, .9, (.5, 0, .33), 'Y', seg=8), 'gun_steel')
    m(BX(.44, .48, -.44, .44, 2.42, 2.5), MK, bev=(.006, 1)); m(BX(.44, .47, -.44, .44, .6, .68), MK, bev=(.006, 1))
    m(BX(.44, .48, -.44, .44, .08, .16), MK, bev=(.006, 1))
    m(CY(.042, 2.3, (.395, 0, 1.3), seg=12), MK, bev=(.006, 1)); m(BX(.38, .44, -.05, .05, .1, .16), MK)
    m(BX(.39, .44, -.04, .04, 2.44, 2.48), MK)
    label(m, (.44, -.1, 1.7), (0, 1, 0), (0, 0, 1), (-1, 0, 0), .2, .12)
    mast = m.done('v_forklift.mast', r, pivot=tuple(MP), part='mast', axis='y', tilt=[-.08, .07])
    colx(mast, .44, .56, -.46, .46, .08, 2.5)
    # Innenmast (Prop ratio: Hub = carriage-Hub × 0,5)
    m2 = Kit('mast2')
    for s in (-1, 1):
        m2(BS(.45, .55, s, .3, .32, .17, 2.62), MK, bev=(.004, 1))
        for x0, x1 in ((.45, .47), (.53, .55)): m2(BS(x0, x1, s, .3, .37, .17, 2.62), MK, bev=(.003, 1))
        m2(CY(.06, .03, (.5, s * .18, 2.56), 'Y', seg=12), 'frame_dark', bev=(.004, 1))      # Kettenrollen
        for z in lin(.7, 2.5, 26): m2(BS(.505, .525, s, .15, .21, z, z + .045), 'frame_dark')   # Kette
    m2(BX(.38, .55, -.37, .37, 2.55, 2.62), MK, bev=(.006, 1))
    m2(rod((.395, 0, .2), (.395, 0, 2.55), .024, 10), 'chrome')
    m2(BX(.45, .48, -.3, .3, .25, .32), MK)
    mast2 = m2.done('v_forklift.mast2', mast, pivot=(.5, 0, .17), part='mast2', axis='z', ratio=.5, follow='carriage')
    colx(mast2, .45, .55, -.37, .37, 2.3, 2.62)
    # Gabelträger mit Lastschutzgitter und Gabeln
    c = Kit('carriage')
    c(BX(.58, .65, -.5, .5, .2, .32), MK, bev=(.008, 1)); c(BX(.58, .65, -.5, .5, .62, .74), MK, bev=(.008, 1))
    hazard(c, (.6505, -.5, .64), (0, 1, 0), (0, 0, 1), (1, 0, 0), 1.0, .08, sw=.06)
    for s in (-1, 1):
        c(BS(.55, .65, s, .26, .3, .2, .78), MK, bev=(.006, 1))
        for z in (.28, .52):
            c(BS(.5, .56, s, .27, .3, z - .03, z + .03), MK); c(CY(.012, .08, (.5, s * .31, z), 'Y', seg=6), 'gun_steel'); c(CY(.028, .05, (.5, s * .345, z), 'Y', seg=10), 'gun_steel')
    for y in (-.5, -.25, 0, .25, .5): c(BX(.6, .64, y - .02, y + .02, .74, 1.32), MK, bev=(.005, 1))
    c(BX(.6, .64, -.52, .52, 1.3, 1.36), MK, bev=(.006, 1)); c(BX(.6, .64, -.5, .5, 1.0, 1.04), MK)
    for yc in (-.28, .28):
        c(BX(.65, .695, yc - .05, yc + .05, .05, .8), 'veh_fork', bev=(.006, 1))
        c(BX(.575, .695, yc - .05, yc + .05, .74, .8), 'veh_fork', bev=(.006, 1)); c(BX(.575, .6, yc - .05, yc + .05, .66, .8), 'veh_fork', bev=(.004, 1))
        c(BX(.6, .65, yc - .05, yc + .05, .17, .2), 'veh_fork', bev=(.004, 1))
        c(CY(.012, .04, (.62, yc, .81), seg=6), 'veh_red')                                  # Arretierung
        c(loft([[Vector(p) for p in ((.65, yc - .05, .005), (.65, yc + .05, .005), (.65, yc + .05, .05), (.65, yc - .05, .05))],
                [Vector(p) for p in ((1.6, yc - .05, .005), (1.6, yc + .05, .005), (1.6, yc + .05, .05), (1.6, yc - .05, .05))],
                [Vector(p) for p in ((1.845, yc - .04, .005), (1.845, yc + .04, .005), (1.845, yc + .04, .018), (1.845, yc - .04, .018))]], True, True), 'veh_fork', bev=(.004, 1))
        c(plate([(.695, .05), (.76, .05), (.695, .115)], (0, yc - .049, 0), (1, 0, 0), (0, 0, 1), (0, 1, 0), .098), 'veh_fork')
    label(c, (.6505, .3, .22), (0, 1, 0), (0, 0, 1), (1, 0, 0), .14, .09)
    car = c.done('v_forklift.carriage', mast, pivot=tuple(CP), part='carriage', axis='z', lift=4.35, top=4.4)
    colx(car, .55, .65, -.52, .52, .17, 1.36)
    for yc in (-.28, .28): colx(car, .65, 1.845, yc - .05, yc + .05, .005, .05)
    mk('m_fork', (1.27, 0, .05), car, w=.66, l=1.15)
    # --- Räder, Marken, Kollision
    gwheel('v_forklift.wheel_0', r, (0, .42, .33), .33, .22, 1, 'veh_rim', tread=20, seg=20, nuts=6, idx=0, drive=1)
    gwheel('v_forklift.wheel_1', r, (0, -.42, .33), .33, .22, -1, 'veh_rim', tread=20, seg=20, nuts=6, idx=1, drive=1)
    gwheel('v_forklift.wheel_2', r, (-1.45, .36, .26), .26, .18, 1, 'veh_rim', tread=18, seg=18, nuts=5, idx=2, steer=1)
    gwheel('v_forklift.wheel_3', r, (-1.45, -.36, .26), .26, .18, -1, 'veh_rim', tread=18, seg=18, nuts=5, idx=3, steer=1)
    mk('m_seat', (-.48, 0, 1.17), r); mk('m_eye', (-.38, 0, 2.05), r)
    colx(r, -1.98, .36, -.56, .56, .2, .5)            # Fahrgestell
    colx(r, -1.98, -.36, -.56, .56, .5, 1.02)          # Haube/Seiten
    colx(r, -1.98, -1.15, -.56, .56, 1.02, 1.22)       # Gegengewicht
    colx(r, .12, .3, -.3, .3, .5, 1.06)                # Armaturenträger
    for s in (-1, 1):
        colx(r, -.38, .36, s * .3, s * .58, .5, .76)  # Kotflügel
        colx(r, -1.0, -.92, s * .46, s * .54, 1.02, 2.2)
        col(r, .07, .07, 1.46, (.17, s * .5, 1.48), ry=-math.atan2(.22, 1.44))
    colx(r, -1.02, .14, -.55, .55, 2.16, 2.24)         # Schutzdach
    colx(r, -.72, -.26, -.25, .25, 1.02, 1.17)         # Sitz
    return r

# ================================================================ Lkw (Stil und Maße wie p_truck in b_props.py)
RW = .52
def twheel(name, r, i, cx, cy):
    """Lkw-Rad wie p_truck (Felgenscheibe minimal vor der Reifenflanke)."""
    k = Kit('wheel'); s = 1 if cy > 0 else -1; c = Vector((cx, cy, RW))
    k(CY(RW, .34, c, 'Y', seg=20), 'tire', bev=(.06, 2))
    for j in range(20):
        a = 2 * PI * j / 20; dy = .08 if j % 2 else -.08
        bm = box(.075, .15, .03, at=(0, dy, RW - .012)); R(bm, .3 if j % 2 else -.3, 'Z', cent=(0, dy, 0)); R(bm, a, 'Y'); k(move(bm, c), 'tire')
    k(torus(.3, .022, at=tuple(c + Vector((0, s * .167, 0))), seg=18, seg2=5, axis='Y'), 'truck_od')
    k(CY(.29, .03, c + Vector((0, s * .158, 0)), 'Y', seg=18), 'truck_od')
    k(CY(.11, .06, c + Vector((0, s * .18, 0)), 'Y', seg=12), 'frame_dark', bev=(.01, 1))
    k(CY(.06, .04, c + Vector((0, s * .22, 0)), 'Y', seg=10), 'gun_steel', bev=(.008, 1))
    for j in range(8):
        a = 2 * PI * j / 8; k(CY(.016, .03, c + Vector((math.cos(a) * .15, s * .18, math.sin(a) * .15)), 'Y', seg=6), 'steel_grey')
    w = k.done(f'{name}.wheel_{i}', r, pivot=tuple(c), part='wheel', idx=i, axis='y', radius=RW)
    col(w, .74, .34, .74, tuple(c))
    return w

def t_chassis(k, WX, XR, xcm):
    for y in (-.42, .42): k(BX(XR + .1, 3.15, y - .04, y + .04, .62, .86), 'frame_dark', bev=(.006, 1))
    for x in xcm: k(BX(x - .04, x + .04, -.42, .42, .66, .82), 'frame_dark')
    for x in WX:
        k(CY(.06, 1.62, (x, 0, RW), 'Y', seg=10), 'frame_dark'); k(CY(.17, .32, (x, 0, RW), 'X', seg=12), 'frame_dark', bev=(.02, 1))
        for y in (-.42, .42):
            for j in range(3): k(BX(x - .48 + j * .09, x + .48 - j * .09, y - .035, y + .035, .58 + j * .018, .596 + j * .018), 'frame_dark')
            k(BX(x - .06, x + .06, y - .045, y + .045, .56, .62), 'gun_steel')
            for dx in (-.46, .46): k(BX(x + dx - .03, x + dx + .03, y - .05, y + .05, .58, .66), 'frame_dark')   # Federböcke
    k(BX(1.2, 1.95, -.25, .25, .62, .98), 'frame_dark', bev=(.02, 1))
    k(rod((1.2, 0, .74), (WX[1] + .15, 0, .58), .04, 8), 'gun_steel'); k(rod((WX[1] - .15, 0, .55), (WX[2] + .15, 0, .55), .04, 8), 'gun_steel')

def t_side_items(k, second_box=True):
    """Tank rechts, Batteriekasten links, Trittstufen, Auspuff (wie p_truck)."""
    k(CY(.24, .9, (.95, -.75, .76), 'X', seg=16), 'steel_grey', bev=(.02, 2))
    for x in (.7, 1.2): k(torus(.245, .012, at=(x, -.75, .76), seg=16, seg2=4, axis='X'), 'frame_dark')
    k(CY(.045, .04, (1.25, -.75, 1.0), seg=10), 'frame_dark')
    for x in (.7, 1.2): k(BX(x - .03, x + .03, -.55, -.42, .62, .9), 'frame_dark')
    k(BX(.5, 1.3, .55, .98, .55, .95), 'truck_od', bev=(.012, 2)); k(BX(.48, 1.32, .54, 1.0, .93, .97), 'truck_od', bev=(.008, 1))
    for x in (.7, 1.1): k(B(.06, .01, .05, x, .99, .85), 'latch')
    for s in (-1, 1):
        for z in (.58, .86): k(BX(1.42, 1.95, s * .98, s * 1.14, z, z + .035), 'steel_grey', bev=(.004, 1))
        for x in (1.44, 1.93): k(BX(x - .015, x + .015, s * 1.0, s * 1.12, .58, 1.0), 'frame_dark')
    k(CY(.055, 2.0, (.64, .98, 1.95)), 'frame_dark'); k(CY(.065, .08, (.64, .98, 2.97), r2=.075), 'frame_dark')
    k(B(.15, .05, .8, .64, 1.04, 1.4), 'steel_grey', bev=(.004, 1))
    for z in (1.1, 1.9, 2.6): k(BX(.6, .75, .94, 1.0, z, z + .03), 'gun_steel')
    k(CY(.13, .55, (.64, .82, .78), 'Y', seg=12), 'frame_dark', bev=(.02, 1))

def t_cab_std(k, r):
    """Kabine, Innenraum, Motorhaube, Grill, Kotflügel, Scheinwerfer, Stoßstange (wie p_truck)."""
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
        k(tube([(2.0, s * 1.05, 2.4), (2.06, s * 1.3, 2.42), (2.06, s * 1.36, 2.4)], .012), 'frame_dark')
        k(tube([(2.0, s * 1.05, 1.95), (2.06, s * 1.3, 2.0), (2.06, s * 1.36, 2.05)], .012), 'frame_dark')
        k(BX(2.0, 2.09, s * 1.32, s * 1.44, 1.98, 2.45), 'frame_dark', bev=(.012, 1)); k(BX(1.994, 2.0, s * 1.33, s * 1.43, 2.0, 2.43), 'glass')
    for y0, y1 in ((-.97, -.04), (.04, .97)): k(BX(2.03, 2.045, y0, y1, 1.87, 2.59), 'glass')
    for z0, z1 in ((1.85, 1.875), (2.585, 2.61)): k(BX(2.025, 2.05, -.97, .97, z0, z1), 'rubber')
    k(BX(.75, .8, -.97, .97, 1.84, 2.61), 'truck_tan'); k(BX(.744, .75, -.4, .4, 2.05, 2.45), 'glass')
    k(BX(2.05, 2.22, -1.0, 1.0, 2.58, 2.61), 'truck_od', bev=(.006, 1))
    for y in (-.4, 0, .4): k(B(.03, .08, .03, 2.06, y, 2.74), 'veh_amber', bev=(.006, 1))
    k(CY(.03, .03, (.85, -.95, 2.755), seg=8), 'frame_dark'); k(CY(.005, 1.0, (.85, -.95, 3.27), seg=6), 'frame_dark')
    k(BX(1.75, 1.98, -.97, .97, 1.55, 1.85), 'frame_dark', bev=(.01, 1))
    for y in (-.5, .5):
        k(BX(1.0, 1.45, y - .3, y + .3, 1.3, 1.42), 'gun_od', bev=(.03, 2)); k(BX(.82, .96, y - .3, y + .3, 1.42, 2.1), 'gun_od', bev=(.03, 2))
    st = torus(.19, .018, seg=16, seg2=5, axis='X'); R(st, -.6, 'Y'); k(move(st, (1.62, .5, 1.95)), 'frame_dark')
    k(rod((1.62, .5, 1.95), (1.85, .5, 1.62), .025, 8), 'frame_dark'); k(rod((1.5, 0, 1.0), (1.42, .05, 1.5), .012, 6), 'frame_dark')
    hb = BX(2.05, 3.2, -.6, .6, 1.05, 1.82)
    for v in hb.verts:
        if v.co.x > 3 and v.co.z > 1.7: v.co.z -= .07
    k(hb, 'truck_tan', bev=(.035, 2))
    k(BX(2.05, 3.14, -.006, .006, 1.815, 1.825), 'frame_dark')
    for s in (-1, 1):
        for i in range(5): k(BX(2.3 + i * .12, 2.38 + i * .12, s * .6, s * .608, 1.42, 1.66), 'frame_dark')
        k(B(.06, .012, .04, 2.95, s * .606, 1.7), 'latch')
    gr = BX(3.2, 3.29, -.6, .6, .98, 1.76); recess(gr, (1, 0, 0), .05, .045); k(gr, 'truck_od', bev=(.012, 1))
    for y in frange(-.48, .48, .12): k(BX(3.22, 3.27, y - .02, y + .02, 1.03, 1.71), 'frame_dark', bev=(.004, 1))
    for y in (-.36, .36): k(tube([(3.42, y, .86), (3.42, y, 1.55), (3.3, y, 1.76)], .022, 8), 'frame_dark')
    k(rod((3.42, -.4, 1.5), (3.42, .4, 1.5), .02, 8), 'frame_dark')
    for s in (-1, 1):
        k(BX(1.98, 3.27, s * .6, s * 1.2, 1.18, 1.25), 'truck_od', bev=(.015, 2))
        k(BX(3.18, 3.27, s * .6, s * 1.2, .9, 1.2), 'truck_od', bev=(.012, 1))
        k(BX(2.0, 3.2, s * .58, s * .62, .9, 1.2), 'truck_od')
        k(BX(1.95, 2.02, s * .62, s * 1.2, .95, 1.22), 'truck_od', bev=(.008, 1))
        k(BX(1.9, 1.92, s * .8, s * 1.12, .35, .95), 'rubber')
        hc = Vector((3.2, s * .88, 1.42))
        k(CY(.12, .14, hc, 'X', seg=16), 'frame_dark', bev=(.015, 1)); k(B(.08, .1, .06, 3.15, s * .88, 1.25), 'frame_dark')
        k(torus(.115, .014, at=tuple(hc + Vector((.07, 0, 0))), seg=16, seg2=4, axis='X'), 'chrome')
        k(CY(.105, .02, hc + Vector((.065, 0, 0)), 'X', seg=16), 'veh_lens')
        for dz in (-.06, 0, .06): k(rod((3.33, s * .76, 1.42 + dz), (3.33, s * 1.0, 1.42 + dz), .007, 6), 'frame_dark')
        k(B(.06, .1, .06, 3.22, s * 1.12, 1.25), 'frame_dark', bev=(.006, 1)); k(B(.012, .08, .045, 3.255, s * 1.12, 1.258), 'veh_amber')
    mark('light_l', (3.29, .88, 1.42), r, rz=PI / 2, color='#fff2d0', power=200, kind='spot')
    mark('light_r', (3.29, -.88, 1.42), r, rz=PI / 2, color='#fff2d0', power=200, kind='spot')
    k(BX(3.28, 3.5, -1.2, 1.2, .6, .86), 'truck_od', bev=(.02, 2))
    k(CY(.09, .5, (3.4, 0, .95), 'Y', seg=14), 'steel_grey'); k(CY(.075, .22, (3.4, .37, .94), 'Y', seg=12), 'frame_dark', bev=(.01, 1))
    for y in (-.27, .27): k(BX(3.32, 3.48, y - .015, y + .015, .86, 1.05), 'frame_dark')
    k(torus(.035, .01, at=(3.52, 0, .9), seg=10, seg2=4, axis='Y'), 'frame_dark')
    for y in (-.7, .7):
        k(torus(.05, .015, at=(3.53, y, .7), seg=12, seg2=5, axis='Y'), 'sign_red'); k(CY(.02, .14, (3.53, y, .75), 'Y', seg=8), 'gun_steel')
    k(BX(3.5, 3.505, -.62, -.22, .65, .8), 'paint_w'); k(BX(3.505, 3.507, -.6, -.24, .7, .75), 'frame_dark')

def t_bed_base(k, XR, deck='wood'):
    """Längsträger, Querträger, Boden der Pritsche (x von XR bis 0,55)."""
    for y in (-.42, .42): k(BX(XR, .55, y - .06, y + .06, .86, 1.0), 'truck_od')
    for x in lin(XR + .1, .45, max(2, round((.35 - XR) / .475) + 1)): k(BX(x - .04, x + .04, -1.2, 1.2, 1.0, 1.15), 'truck_od', bev=(.006, 1))
    k(BX(XR, .55, -1.2, 1.2, 1.15, 1.2), 'truck_od', bev=(.008, 1))
    if deck == 'wood':
        nb = 9; pw = 2.3 / nb
        for i in range(nb): k(BX(XR + .04, .48, -1.15 + i * pw + .004, -1.15 + (i + 1) * pw - .004, 1.2, 1.25), 'wood' if i % 2 else 'veh_wood2', bev=(.004, 1))
    else:
        k(BX(XR + .04, .48, -1.15, 1.15, 1.2, 1.25), 'veh_armor_d', bev=(.004, 1))
        for y in lin(-1.0, 1.0, 9): k(BX(XR + .08, .44, y - .004, y + .004, 1.25, 1.2515), 'frame_dark')

def t_bed_std_sides(k, XR, top=1.8):
    for s in (-1, 1):
        k(BX(XR, .55, s * 1.15, s * 1.2, 1.15, top), 'truck_od', bev=(.01, 2))
        k(BX(XR - .02, .57, s * 1.14, s * 1.235, top - .03, top + .02), 'truck_od', bev=(.01, 2))
        if top > 1.85: k(BX(XR - .01, .56, s * 1.2, s * 1.228, 1.56, 1.6), 'truck_od', bev=(.006, 1))
        k(BX(XR - .02, .57, s * 1.2, s * 1.235, 1.13, 1.2), 'truck_od', bev=(.006, 1))
        for x in frange(XR + .25, .4, .45): k(BX(x - .025, x + .025, s * 1.2, s * 1.232, 1.2, top - .03), 'truck_od', bev=(.006, 1))
        n = max(3, round((.55 - XR) / 1.35))
        for x in lin(XR + .7, -.05, n): k(CY(.022, .12, (x, s * 1.22, 1.16), 'X', seg=8), 'frame_dark')
        for x in lin(XR + .45, -.4, n): k(BX(x - .04, x + .04, s * 1.235, s * 1.255, top - .2, top - .16), 'frame_dark')
        for x in lin(XR + .45, -.4, n): k(torus(.03, .007, at=(x, s * 1.12, 1.27), seg=8, seg2=4, axis='X'), 'gun_steel')
    k(BX(.48, .55, -1.2, 1.2, 1.15, top + .15), 'truck_od', bev=(.012, 2))
    for y in frange(-1.0, 1.0, .25): k(rod((.515, y, top + .15), (.515, y, top + .5), .016, 6), 'truck_od')
    k(tube([(.515, -1.18, top + .1), (.515, -1.16, top + .5), (.515, 1.16, top + .5), (.515, 1.18, top + .1)], .025, 8), 'truck_od')

def t_under(k, WX, heavy=False):
    """Kanisterhalter, Staukasten, Schmutzfänger unter der Pritsche (wie p_truck)."""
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
    if heavy:   # zweiter Tank statt Staukasten
        k(CY(.24, .8, (-.15, .75, .76), 'X', seg=16), 'steel_grey', bev=(.02, 2))
        for x in (-.4, .1): k(torus(.245, .012, at=(x, .75, .76), seg=16, seg2=4, axis='X'), 'frame_dark'); k(BX(x - .03, x + .03, .42, .55, .62, .9), 'frame_dark')
        k(CY(.045, .04, (.15, .75, 1.0), seg=10), 'frame_dark')
    else:
        k(BX(-.6, .3, .6, 1.1, .55, .98), 'truck_od', bev=(.012, 2))
        for x in (-.4, .1): k(B(.06, .01, .05, x, 1.105, .88), 'latch')
    for s in (-1, 1): k(BX(WX[-1] - .61, WX[-1] - .59, s * .78, s * 1.12, .25, .85), 'rubber')

def t_rear(k, XR):
    k(BX(XR - .07, XR + .1, -1.15, 1.15, .62, .86), 'frame_dark', bev=(.01, 1))
    for s in (-1, 1):
        k(BX(XR - .11, XR - .07, s * .78, s * 1.06, .66, .82), 'frame_dark', bev=(.006, 1))
        k(BX(XR - .115, XR - .105, s * .8, s * .92, .69, .79), 'veh_tail'); k(BX(XR - .115, XR - .105, s * .94, s * 1.04, .69, .79), 'veh_amber')
    k(torus(.05, .014, at=(XR - .17, 0, .74), seg=12, seg2=5, axis='Z'), 'frame_dark'); k(BX(XR - .15, XR - .07, -.08, .08, .7, .78), 'frame_dark')
    k(BX(XR - .075, XR - .07, .25, .6, .64, .8), 'paint_w')
    k(BX(XR - .077, XR - .075, .27, .58, .69, .75), 'frame_dark')

def t_gate_std(r, name, XR, top=1.8):
    g = Kit('gate')
    g(BX(XR, XR + .04, -1.15, 1.15, 1.25, top), 'truck_od', bev=(.01, 2))
    for y in frange(-.9, .9, .45): g(BX(XR - .025, XR, y - .025, y + .025, 1.28, top - .03), 'truck_od', bev=(.006, 1))
    g(BX(XR - .03, XR + .01, -1.15, 1.15, top - .04, top), 'truck_od', bev=(.006, 1))
    if top > 1.85: g(BX(XR - .028, XR, -1.15, 1.15, 1.56, 1.6), 'truck_od', bev=(.006, 1))
    for y in (-1.1, 1.1): g(BX(XR - .03, XR, y - .03, y + .03, top - .14, top - .06), 'latch')
    for y in (-.8, 0, .8): g(CY(.022, .2, (XR + .02, y, 1.25), 'Y', seg=8), 'frame_dark')
    for i in range(3): g(BX(XR - .028, XR - .026, -.35 + i * .25, -.25 + i * .25, 1.45, 1.55), 'stencil')
    gate = g.done(f'{name}.gate', r, pivot=(XR + .02, 0, 1.25), part='gate', axis='y', open=-1.57)
    col(gate, .06, 2.3, top - 1.25, (XR + .02, 0, (top + 1.25) / 2))
    return gate

def toolbox(k, x0, x1, s):
    k(BS(x0, x1, s, .72, 1.12, .5, .95), 'truck_od', bev=(.012, 2))
    k(BS(x0 - .01, x1 + .01, s, 1.1, 1.125, .9, .96), 'truck_od', bev=(.006, 1))
    for x in (x0 + .12, x1 - .12): k(B(.06, .012, .05, x, s * 1.124, .86), 'latch')
    for x in (x0 + .1, x1 - .1): k(BS(x - .02, x + .02, s, .42, .72, .7, .75), 'frame_dark')
    label(k, (x0 + .25, s * 1.1205, .62), (1, 0, 0), (0, 0, 1), (0, s, 0), .16, .1)

# ---------------------------------------------------------------- p_truck_heavy
def build_truck_heavy():
    name = 'p_truck_heavy'; r = root(name, kind='truck', slots=6); k = Kit('th')
    WX = [2.45, -2.05, -3.2]; XR = -4.15
    t_chassis(k, WX, XR, [XR + .15, -2.62, -1.0, .2, 1.0, 2.9])
    t_side_items(k); t_cab_std(k, r)
    # Extras: Leuchtenbalken, Drucklufthörner, Sonnenblende-Halter, Dachgepäck
    k(BX(1.72, 1.86, -.78, .78, 2.74, 2.8), 'frame_dark', bev=(.01, 1))
    for y in (-.6, -.2, .2, .6):
        k(BX(1.82, 1.9, y - .1, y + .1, 2.76, 2.86), 'frame_dark', bev=(.01, 1)); k(BX(1.9, 1.905, y - .085, y + .085, 2.77, 2.85), 'veh_lens')
    for y, L in ((.45, .42), (.62, .34)):
        k(CY(.035, L, (1.2 + L / 2, y, 2.81), 'X', seg=10, r2=.06), 'chrome'); k(BX(1.2, 1.26, y - .02, y + .02, 2.74, 2.8), 'frame_dark')
    # Pritsche 6 Plätze
    t_bed_base(k, XR); t_bed_std_sides(k, XR, top=2.0); t_under(k, WX, heavy=True); t_rear(k, XR)
    for s in (-1, 1):
        toolbox(k, -1.38, -.75, s)
        for z in (.52, .78): k(BS(-1.42, .45, s, 1.14, 1.18, z, z + .05), 'steel_grey', bev=(.005, 1))   # Seitenschutz
        for x in (-1.4, -.6, .4): k(BS(x - .025, x + .025, s, .45, 1.15, .6, .66), 'frame_dark'); k(BS(x - .02, x + .02, s, 1.13, 1.15, .5, .85), 'frame_dark')
        for x in lin(XR + .4, .2, 5): k(BS(x - .03, x + .03, s, 1.235, 1.245, 1.135, 1.18), 'veh_amber')   # Seitenmarkierungsleuchten
    bx = [-.34, -1.81, -3.28]
    for n, (x, y) in enumerate((x, y) for x in bx for y in (.45, -.45)): mark(f'bed_{n}', (x, y, 1.25), r)
    k.done(f'{name}.body', r)
    t_gate_std(r, name, XR, top=2.0)
    for i, (x, y) in enumerate((x, y) for x in WX for y in (.98, -.98)): twheel(name, r, i, x, y)
    colx(r, XR, .55, -1.2, 1.2, 1.0, 1.25)
    for s in (-1, 1): colx(r, XR, .55, s * 1.15, s * 1.24, 1.25, 2.02)
    colx(r, .47, .56, -1.2, 1.2, 1.25, 2.5)
    colx(r, .72, 2.08, -1.07, 1.07, .9, 2.75); colx(r, 2.08, 3.55, -1.2, 1.2, .6, 1.8)
    colx(r, XR - .15, 2.08, -1.2, 1.2, .1, 1.0)
    return r

# ---------------------------------------------------------------- p_truck_armor
def build_truck_armor():
    name = 'p_truck_armor'; r = root(name, kind='truck', slots=4, armor=1); k = Kit('ta')
    A, D = 'veh_armor', 'veh_armor_d'
    WX = [2.45, -1.3, -2.45]; XR = -3.45
    t_chassis(k, WX, XR, [-3.3, -2.0, -.5, 1.0, 2.9])
    t_side_items(k)
    # --- Panzerkabine: unten senkrecht, oben eingezogen (schräge Front, schräge Seiten)
    k(BX(.72, 2.12, -1.08, 1.08, .95, 1.82), A, bev=(.03, 2))
    lo = [Vector(p) for p in ((.72, -1.08, 1.82), (2.12, -1.08, 1.82), (2.12, 1.08, 1.82), (.72, 1.08, 1.82))]
    hi = [Vector(p) for p in ((.76, -.96, 2.66), (1.98, -.96, 2.66), (1.98, .96, 2.66), (.76, .96, 2.66))]
    k(loft([lo, hi], False, True), A, bev=(.025, 2))
    k(BX(.82, 1.9, -.88, .88, 2.66, 2.72), A, bev=(.02, 2))
    k(BX(.8, 2.0, -1.0, 1.0, .9, .95), 'frame_dark')
    # Frontscheiben (schräge Fläche) mit Gittern
    Uf = Vector((-.14, 0, .84)).normalized(); Nf = Vector((.84, 0, .14)).normalized()
    Of = lambda y, d, o=0: Vector((2.12, y, 1.82)) + Uf * d + Nf * o
    k(bar(Of(0, .03, .01), Of(0, .82, .01), .2, .02, Nf), A, bev=(.004, 1))
    for yc in (-.45, .45):
        k(bar(Of(yc, .12, .012), Of(yc, .7, .012), .74, .024, Nf), 'frame_dark', bev=(.004, 1))
        k(bar(Of(yc, .16, .026), Of(yc, .66, .026), .64, .008, Nf), 'glass')
        for dy in (-.3, -.15, 0, .15, .3): k(rod(Of(yc + dy, .1, .075), Of(yc + dy, .72, .075), .009, 6), D)
        for d in (.22, .42, .62): k(rod(Of(yc - .36, d, .082), Of(yc + .36, d, .082), .009, 6), D)
        for dy in (-.34, .34):
            for d in (.12, .7): k(bar(Of(yc + dy, d, .02), Of(yc + dy, d, .09), .03, .03, Uf), D)
    for y in (-.86, -.04, .04, .86):
        for d in (.06, .78): k(rivet(Of(y, d, .0), '+x', .014), D)
    # Sehschlitze in den schrägen Seitenflächen, Türen mit Scharnieren und Nieten
    for s in (-1, 1):
        Us = Vector((0, -s * .12, .84)).normalized(); Ns = Vector((0, s * .84, .12)).normalized()
        Os = lambda x, d, o=0: Vector((x, s * 1.08, 1.82)) + Us * d + Ns * o
        k(bar(Os(1.1, .36, .012), Os(1.96, .36, .012), .46, .024, Ns), D, bev=(.006, 1))
        for d in (.28, .44): k(bar(Os(1.18, d, .026), Os(1.88, d, .026), .035, .008, Ns), 'glass')
        k(bar(Os(.8, .4, .012), Os(1.0, .4, .012), .2, .024, Ns), D, bev=(.004, 1)); k(bar(Os(.83, .4, .026), Os(.97, .4, .026), .03, .008, Ns), 'glass')
        for x in (1.13, 1.93):
            for d in (.15, .58): k(rivet(Os(x, d, .024), '+y' if s > 0 else '-y', .012), D)
        nrm = '+y' if s > 0 else '-y'
        for x0, x1 in ((1.08, 1.1), (1.96, 1.98)): k(BS(x0, x1, s, 1.08, 1.086, 1.0, 1.8), 'frame_dark')
        k(BS(1.08, 1.98, s, 1.08, 1.086, 1.0, 1.02), 'frame_dark')
        for z in (1.18, 1.62): k(CY(.028, .14, (2.0, s * 1.1, z), seg=8), D, bev=(.004, 1))
        k(BS(1.18, 1.34, s, 1.08, 1.11, 1.6, 1.65), 'latch', bev=(.004, 1))
        for x in frange(1.16, 1.9, .148):
            for z in (1.07, 1.74): k(rivet((x, s * 1.08, z), nrm, .013), D)
        for z in lin(1.14, 1.68, 4): k(rivet((.8, s * 1.08, z), nrm, .013), D)
        k(tube([(2.0, s * 1.02, 2.15), (2.06, s * 1.3, 2.18), (2.06, s * 1.36, 2.15)], .014), 'frame_dark')
        k(BX(2.0, 2.09, s * 1.32, s * 1.44, 1.9, 2.25), D, bev=(.012, 1)); k(BX(1.994, 2.0, s * 1.33, s * 1.43, 1.92, 2.23), 'glass')
        for z in lin(1.95, 2.2, 3): k(rod((2.1, s * 1.31, z), (2.1, s * 1.45, z), .006, 4), D)
    # Dach: Luke, Suchscheinwerfer, Antennen
    k(CY(.3, .05, (1.25, .3, 2.745), seg=16), A, bev=(.012, 1)); k(CY(.26, .02, (1.25, .3, 2.78), seg=16), D)
    k(CY(.02, .16, (1.0, .3, 2.75), 'Y', seg=8), D); k(tube([(1.3, .18, 2.79), (1.38, .18, 2.84), (1.46, .18, 2.79)], .012), 'gun_steel')
    k(CY(.05, .12, (1.75, -.55, 2.78), seg=10), 'frame_dark'); k(CY(.09, .16, (1.8, -.55, 2.92), 'X', seg=14), D, bev=(.01, 1))
    k(CY(.08, .02, (1.885, -.55, 2.92), 'X', seg=14), 'veh_lens')
    for y in (-.8, .8): k(CY(.03, .04, (.86, y, 2.74), seg=8), 'frame_dark'); k(CY(.005, 1.1, (.86, y, 3.31), seg=6), 'frame_dark')
    for y in (-.4, 0, .4): k(B(.03, .08, .03, 1.92, y, 2.72), 'veh_amber', bev=(.006, 1))
    # --- Panzerhaube: Lamellen vorn, Gitter auf der Schräge, Wartungsklappe
    k(prism([(2.1, .95), (3.42, .95), (3.42, 1.38), (3.2, 1.7), (2.1, 1.8)], 1.44, y=-.72), A, bev=(.03, 2))
    k(BX(3.415, 3.426, -.62, .62, 1.0, 1.34), 'frame_dark')
    for z in lin(1.03, 1.3, 6): k(bar((3.43, -.6, z), (3.43, .6, z), .045, .012, nh=(1, 0, -.6)), A)
    Uh = Vector((-.22, 0, .32)).normalized(); Nh = Vector((.32, 0, .22)).normalized()
    k(bar(Vector((3.4, 0, 1.4)) + Nh * .006, Vector((3.22, 0, 1.68)) + Nh * .006, 1.2, .014, Nh), 'frame_dark')
    for y in lin(-.55, .55, 9): k(rod(Vector((3.42, y, 1.38)) + Nh * .03, Vector((3.2, y, 1.7)) + Nh * .03, .01, 6), D)
    k(bar((2.4, 0, 1.775), (3.0, 0, 1.725), .9, .02, nh=(.09, 0, 1)), D, bev=(.005, 1))
    for x in (2.5, 2.9): k(CY(.02, .1, (x, -.44, 1.76), 'Y', seg=6), 'gun_steel')
    for s in (-1, 1):
        nrm = '+y' if s > 0 else '-y'
        for x in frange(2.25, 3.15, .15): k(rivet((x, s * .72, 1.55), nrm, .013), D)
        for i in range(4): k(BS(2.4 + i * .14, 2.48 + i * .14, s, .72, .726, 1.3, 1.5), 'frame_dark')
        # Kotflügel, Scheinwerfer im Käfig, Blinker
        k(BS(2.0, 3.42, s, .72, 1.2, 1.18, 1.26), A, bev=(.015, 2))
        k(BS(3.3, 3.42, s, .72, 1.2, .9, 1.18), A, bev=(.012, 1))
        k(BS(2.0, 2.06, s, .74, 1.2, .95, 1.22), A, bev=(.008, 1))
        k(BS(1.9, 1.92, s, .8, 1.12, .35, .95), 'rubber')
        hc = Vector((3.3, s * .95, 1.36))
        k(CY(.1, .12, hc, 'X', seg=14), 'frame_dark', bev=(.012, 1)); k(CY(.09, .02, hc + Vector((.06, 0, 0)), 'X', seg=14), 'veh_lens')
        for z in (1.31, 1.36, 1.41): k(rod((3.42, s * .83, z), (3.42, s * 1.07, z), .007, 5), D)
        for y in (.83, 1.07): k(tube([(3.22, s * y, 1.27), (3.42, s * y, 1.27), (3.42, s * y, 1.47), (3.22, s * y, 1.47)], .01, 5), D)
        k(B(.04, .08, .05, 3.42, s * 1.14, 1.2), 'veh_amber', bev=(.006, 1))
    mark('light_l', (3.37, .95, 1.36), r, rz=PI / 2, color='#fff2d0', power=200, kind='spot')
    mark('light_r', (3.37, -.95, 1.36), r, rz=PI / 2, color='#fff2d0', power=200, kind='spot')
    # Rammstoßstange mit Schubbügel, Seilwinde, Abschleppösen
    k(BX(3.42, 3.66, -1.22, 1.22, .56, .9), A, bev=(.025, 2))
    for y in (-.45, .45): k(BX(3.6, 3.68, y - .04, y + .04, .9, 1.5), A, bev=(.01, 1))
    k(rod((3.64, -.49, 1.46), (3.64, .49, 1.46), .035, 10), A); k(rod((3.64, -.45, 1.2), (3.64, .45, 1.2), .025, 8), A)
    k(CY(.09, .5, (3.54, 0, .99), 'Y', seg=14), 'steel_grey')
    for y in (-.75, .75): k(torus(.05, .015, at=(3.69, y, .7), seg=12, seg2=5, axis='Y'), 'sign_red'); k(CY(.02, .14, (3.68, y, .75), 'Y', seg=8), 'gun_steel')
    for x in frange(3.48, 3.62, .07):
        for y in (-1.15, 1.15): k(rivet((x, y, .9), '+z', .012), D)
    k(BX(3.66, 3.665, -.62, -.22, .62, .78), 'paint_w'); k(BX(3.665, 3.667, -.6, -.24, .67, .73), 'frame_dark')
    # Panzerschürzen über Tank/Batterie
    for s in (-1, 1):
        nrm = '+y' if s > 0 else '-y'
        k(BS(.42, 1.36, s, 1.1, 1.14, .5, .98), A, bev=(.01, 1))
        for x in lin(.48, 1.3, 5):
            for z in (.56, .92): k(rivet((x, s * 1.14, z), nrm, .012), D)
    # --- Pritsche mit hohen Panzerbordwänden, Schießscharten
    t_bed_base(k, XR, deck='steel'); t_under(k, WX); t_rear(k, XR)
    ports = (XR + 1.0, XR + 2.5)
    for s in (-1, 1):
        nrm = '+y' if s > 0 else '-y'
        k(BS(XR, .55, s, 1.15, 1.23, 1.15, 2.45), A, bev=(.015, 2))
        k(BS(XR - .02, .57, s, 1.13, 1.25, 2.42, 2.48), A, bev=(.01, 1))
        k(BS(XR - .02, .57, s, 1.2, 1.25, 1.13, 1.2), A, bev=(.006, 1))
        for x in lin(XR + .3, .3, 7):
            if min(abs(x - p) for p in ports) > .25: k(BS(x - .04, x + .04, s, 1.23, 1.26, 1.2, 2.42), A, bev=(.006, 1))
        for x in frange(XR + .15, .45, .3):
            for z in (1.3, 2.34):
                if min(abs(x - p) for p in ports) > .2 or z < 2: k(rivet((x, s * 1.23, z), nrm, .013), D)
        for p in ports:
            k(BS(p - .16, p + .16, s, 1.23, 1.25, 1.84, 2.12), D, bev=(.006, 1))
            k(CY(.018, .3, (p, s * 1.26, 2.12), 'X', seg=6), 'gun_steel'); k(BS(p - .03, p + .03, s, 1.25, 1.28, 1.86, 1.9), 'latch')
        for i in range(3): k(BS(XR + 1.6 + i * .2, XR + 1.75 + i * .2, s, 1.2305, 1.232, 1.55, 1.75), 'stencil')
        for x in lin(XR + .5, .1, 4): k(torus(.03, .007, at=(x, s * 1.12, 1.27), seg=8, seg2=4, axis='X'), 'gun_steel')
    k(BX(.48, .56, -1.23, 1.23, 1.15, 2.62), A, bev=(.015, 2))
    for y in lin(-1.1, 1.1, 8): k(rivet((.48, y, 2.5), '-x', .013), D)
    for n, (x, y) in enumerate(((-.73, .45), (-.73, -.45), (-2.17, .45), (-2.17, -.45))): mark(f'bed_{n}', (x, y, 1.25), r)
    k.done(f'{name}.body', r)
    # Panzer-Heckklappe (klappt nach unten)
    g = Kit('gate')
    g(BX(XR, XR + .05, -1.15, 1.15, 1.25, 2.43), A, bev=(.012, 2))
    for z in (1.5, 2.1): g(BX(XR - .03, XR, -1.1, 1.1, z, z + .07), A, bev=(.006, 1))
    for y in (-1.1, 1.1): g(BX(XR - .035, XR, y - .03, y + .03, 2.26, 2.36), 'latch')
    g(rod((XR - .05, -1.05, 2.31), (XR - .05, 1.05, 2.31), .016, 8), 'gun_steel')
    for y in (-.7, 0, .7): g(BX(XR - .06, XR - .03, y - .03, y + .03, 2.27, 2.35), D)
    for y in (-.8, 0, .8): g(CY(.026, .22, (XR + .025, y, 1.25), 'Y', seg=8), 'frame_dark')
    for y in lin(-1.05, 1.05, 8):
        for z in (1.33, 1.95): g(rivet((XR, y, z), '-x', .013), D)
    for i in range(3): g(BX(XR - .002, XR, -.35 + i * .25, -.25 + i * .25, 1.68, 1.82), 'stencil')
    hazard(g, (XR - .001, .6, 1.62), (0, 1, 0), (0, 0, 1), (-1, 0, 0), .4, .25, sw=.06)
    gate = g.done(f'{name}.gate', r, pivot=(XR + .025, 0, 1.25), part='gate', axis='y', open=-1.57)
    col(gate, .06, 2.3, 1.18, (XR + .025, 0, 1.84))
    for i, (x, y) in enumerate((x, y) for x in WX for y in (.98, -.98)): twheel(name, r, i, x, y)
    colx(r, XR, .55, -1.2, 1.2, 1.0, 1.25)
    for s in (-1, 1): colx(r, XR, .55, s * 1.15, s * 1.26, 1.25, 2.48)
    colx(r, .47, .57, -1.23, 1.23, 1.25, 2.62)
    colx(r, .72, 2.12, -1.1, 1.1, .9, 2.76); colx(r, 2.1, 3.68, -1.22, 1.22, .56, 1.75)
    colx(r, XR - .15, 2.1, -1.2, 1.2, .1, 1.0)
    return r

# ================================================================ Bau, Prüfung, Export, Vorschau
clear_scene()
BUILD = [build_cart, build_jack, build_forklift, build_truck_heavy, build_truck_armor]
roots = [b() for b in BUILD]
for r_ in roots: recenter(r_)

base = lambda n: n.split('.')[0] if n.split('.')[-1].isdigit() else n
REQ = {
    'v_cart': ['v_cart.wheel_l', 'v_cart.wheel_r', 'v_cart.wheel_l.col_0', 'v_cart.wheel_r.col_0', 'm_grip', 'm_load_0', 'm_load_1'],
    'v_jack': ['v_jack.forks', 'v_jack.handle', 'v_jack.forks.col_0', 'v_jack.forks.col_1', 'v_jack.handle.col_0', 'm_grip', 'm_fork'],
    'v_forklift': ['v_forklift.mast', 'v_forklift.mast2', 'v_forklift.carriage', 'v_forklift.steer', 'v_forklift.mast.col_0', 'v_forklift.carriage.col_0',
                   'v_forklift.carriage.col_1', 'v_forklift.carriage.col_2', 'm_seat', 'm_eye', 'm_fork']
                  + [f'v_forklift.wheel_{i}' for i in range(4)] + [f'v_forklift.wheel_{i}.col_0' for i in range(4)],
    'p_truck_heavy': [f'p_truck_heavy.wheel_{i}' for i in range(6)] + [f'p_truck_heavy.wheel_{i}.col_0' for i in range(6)] + [f'bed_{i}' for i in range(6)]
                     + ['light_l', 'light_r', 'p_truck_heavy.gate', 'p_truck_heavy.gate.col_0'],
    'p_truck_armor': [f'p_truck_armor.wheel_{i}' for i in range(6)] + [f'p_truck_armor.wheel_{i}.col_0' for i in range(6)] + [f'bed_{i}' for i in range(4)]
                     + ['light_l', 'light_r', 'p_truck_armor.gate', 'p_truck_armor.gate.col_0'],
}
MINCOL = {'v_cart': 3, 'v_jack': 3, 'v_forklift': 12, 'p_truck_heavy': 7, 'p_truck_armor': 7}
PARTS = {'v_cart.wheel_l': 'wheel', 'v_cart.wheel_r': 'wheel', 'v_jack.forks': 'forks', 'v_jack.handle': 'handle',
         'v_forklift.mast': 'mast', 'v_forklift.mast2': 'mast2', 'v_forklift.carriage': 'carriage', 'v_forklift.steer': 'steer',
         **{f'v_forklift.wheel_{i}': 'wheel' for i in range(4)},
         **{f'{t}.wheel_{i}': 'wheel' for t in ('p_truck_heavy', 'p_truck_armor') for i in range(6)},
         'p_truck_heavy.gate': 'gate', 'p_truck_armor.gate': 'gate'}
BUDGET = {'v_cart': 3000, 'v_jack': 5000, 'v_forklift': 18000, 'p_truck_heavy': 22000, 'p_truck_armor': 22000}

def tris_of(r): return sum(len(p.vertices) - 2 for o in _desc(r) if o.type == 'MESH' and not o.get('col') for p in o.data.polygons)
def bbox(objs):
    pts = [o.matrix_world @ Vector(c) for o in objs for c in o.bound_box]
    return (Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts))),
            Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts))))
def mw(r, n): return next(o for o in _desc(r) if base(o.name) == n).matrix_world.translation

def check():
    bpy.context.view_layer.update(); bad = []
    for r in roots:
        names = {base(o.name) if o.type == 'EMPTY' else o.name: o for o in _desc(r)}
        for n in REQ[r.name]:
            if n not in names: bad.append(f'{r.name}: fehlt {n}')
        cols = [o for o in _desc(r) if o.get('col')]
        if len([o for o in cols if o.parent == r]) < MINCOL[r.name]: bad.append(f'{r.name}: zu wenige col-Quader')
        for o in cols:
            if len(o.data.vertices) != 8 or not o.name.startswith(o.parent.name + '.col_'): bad.append(f'{o.name}: kein 8-Ecken-Quader/Name')
        for o in _desc(r):
            if o.type == 'EMPTY' and o is not r and not o.get('mark'): bad.append(f'{o.name}: Empty ohne mark')
            if o.type == 'MESH' and '_k' in o.name: bad.append(f'{o.name}: Rest-Objekt')
        if tris_of(r) > BUDGET[r.name]: bad.append(f'{r.name}: {tris_of(r)} Dreiecke > Budget {BUDGET[r.name]}')
        lo, hi = bbox([o for o in _desc(r) if o.type == 'MESH' and not o.get('col')])
        if not -.02 <= lo.z <= .002 or abs(lo.x + hi.x) > .01: bad.append(f'{r.name}: Ursprung nicht Mitte unten ({lo}, {hi})')
        # Räder: Ursprung = Nabe (Mitte der Bounding Box), Radunterkante auf z = 0
        for o in _desc(r):
            if o.get('part') == 'wheel':
                l2, h2 = bbox([o]); c = (l2 + h2) / 2
                if abs(c.x - o.matrix_world.translation.x) > .005 or abs(c.z - o.matrix_world.translation.z) > .012: bad.append(f'{o.name}: Ursprung nicht auf Nabe')
                if not -.02 <= l2.z <= .002: bad.append(f'{o.name}: steht nicht auf dem Boden ({l2.z:.3f})')
    for n, p in PARTS.items():
        o = bpy.data.objects.get(n)
        if not o or o.get('part') != p: bad.append(f'{n}: Prop part != {p}')
    # Hubwagen: Gabeln passen in die Europalette (Einfahrhöhe 0,1 m), 1,15 m lang, heben 0,12 m
    jk = bpy.data.objects['v_jack']; fk = bpy.data.objects['v_jack.forks']
    l2, h2 = bbox([fk]); fz = mw(jk, 'm_fork').z
    if fz > .1: bad.append(f'v_jack: Gabel oben {fz:.3f} > 0,1')
    if abs((h2.x - fk.matrix_world.translation.x) - 1.15) > .01: bad.append(f'v_jack: Gabellänge {(h2.x - fk.matrix_world.translation.x):.3f}')
    if l2.y < -.30 + 0 or h2.y > .30: bad.append('v_jack: Gabeln/Rückwand breiter als 0,6 m')
    for yc in (FY, -FY):
        if not (.0725 + .002 < abs(yc) - .08 and abs(yc) + .08 < .3 - .002): bad.append('v_jack: Gabel trifft Palettenklotz')
    # Stapler: Augenhöhe, Gabel unten, Teile-Hierarchie
    fl = bpy.data.objects['v_forklift']
    if abs(mw(fl, 'm_eye').z - 2.05) > .03: bad.append('v_forklift: m_eye nicht ~2,05 m')
    if mw(fl, 'm_fork').z > .06: bad.append('v_forklift: Gabel liegt nicht unten')
    if bpy.data.objects['v_forklift.carriage'].parent.name != 'v_forklift.mast': bad.append('v_forklift: carriage nicht im mast')
    bd = bpy.data.objects['v_forklift.body']
    roof = min(v.z for v in (bd.matrix_world @ vv.co for vv in bd.data.vertices) if v.z > 2.1 and abs(v.y) < .56 and abs(v.x - mw(fl, 'm_eye').x) < 1.2)
    if roof - mw(fl, 'm_eye').z < .08: bad.append(f'v_forklift: Schutzdach zu nah am Auge ({roof:.2f})')
    # Lkw: Kistenplätze auf der Ladefläche und innerhalb der Bordwände (Kiste 1,30 × 0,80)
    for t, n in (('p_truck_heavy', 6), ('p_truck_armor', 4)):
        tr = bpy.data.objects[t]; g = bpy.data.objects[f'{t}.gate']
        for i in range(n):
            p = mw(tr, f'bed_{i}')
            if abs(p.z - 1.25) > .005: bad.append(f'{t}: bed_{i} z {p.z:.3f}')
            if p.x - .65 < g.matrix_world.translation.x + .03 or abs(p.y) + .4 > 1.15: bad.append(f'{t}: bed_{i} ragt über die Pritsche')
        ps = sorted(mw(tr, f'bed_{i}').x for i in range(0, n, 2))
        if any(b - a < 1.32 for a, b in zip(ps, ps[1:])): bad.append(f'{t}: Kistenplätze überlappen')
    print('CHECK', 'OK' if not bad else 'FEHLER'); [print('  ', b) for b in bad]
    return not bad

def stats():
    for r in roots:
        ms = [o for o in _desc(r) if o.type == 'MESH' and not o.get('col')]
        lo, hi = bbox(ms); d = hi - lo; ncol = len([o for o in _desc(r) if o.get('col')])
        parts = [f"{o.name.split('.', 1)[1]}" for o in _desc(r) if o.get('part')]
        print(f'STAT {r.name:14s} {tris_of(r):6d} tris  {d.x:.2f} x {d.y:.2f} x {d.z:.2f} m  col {ncol}  parts {", ".join(parts)}')
    for r in roots:
        for o in _desc(r):
            if o.type == 'EMPTY' and o.get('mark'): print(f'  MARK {r.name:14s} {o.name:10s} {tuple(round(v, 3) for v in o.matrix_world.translation)}  an {o.parent.name}')
            if o.get('part'): print(f'  PART {o.name:24s} pivot {tuple(round(v, 3) for v in o.matrix_world.translation)}  ' +
                                    ' '.join(f'{kk}={o[kk]}' for kk in o.keys() if kk not in ('part',) and not kk.startswith('_')))

ok = check(); stats()
if '--tris' in ARGS:
    for r in roots:
        for o in _desc(r):
            if o.type == 'MESH' and not o.get('col'): print('  TRIS', o.name, sum(len(p.vertices) - 2 for p in o.data.polygons))
for r in roots:
    ms = [o for o in _desc(r) if o.type == 'MESH' and not o.get('col')]
    truck = r.name.startswith('p_truck')
    for i, o in enumerate(ms):
        bake_ao(o, strength=.55, dist=.5 if truck else .25, samples=24, keep=ms)
        wear(o, bottom=.6 if truck else .25, seed=i + 1)
export_lib(roots, 'vehicles')

def proxy_crate(name, at, rz):
    """Vorschau-Kiste 1,30 × 0,80 × 0,62 (nur zum Prüfen der Kistenplätze, nicht im GLB)."""
    k = Kit('crate'); k(box(1.3, .8, .62), 'case_od', bev=(.02, 2))
    for x in (-.45, 0, .45): k(box(.06, .82, .5, at=(x, 0, .06)), 'case_od_l', bev=(.008, 1))
    o = k.done(name, None); o.location = at; o.rotation_euler.z = rz; o['nogame'] = 1
    ca = o.data.color_attributes.new('AO', 'BYTE_COLOR', 'CORNER')
    for d in ca.data: d.color = (1, 1, 1, 1)
    return o

if '--nopreview' not in ARGS:
    VIEWS = {
        'v_cart': [('veh-cart', (1.9, -2.15, 1.2), (0, 0, .72), 35, None), ('veh-cart-2', (-2.4, -2.6, 1.9), (.1, 0, .6), 35, 'load')],
        'v_jack': [('veh-jack', (2.3, -2.0, 1.25), (0, 0, .5), 35, None), ('veh-jack-2', (-1.6, -2.3, 1.4), (.1, 0, .35), 35, 'lift')],
        'v_forklift': [('veh-forklift', (6.4, -5.2, 3.6), (.3, 0, 2.1), 35, 'lift'), ('veh-forklift-2', (-4.6, -3.6, 2.8), (0, 0, 1.0), 35, None)],
        'p_truck_heavy': [('veh-truck-heavy', (8.6, -7.2, 3.2), (0, 0, 1.3), 35, None), ('veh-truck-heavy-2', (-8.4, -5.6, 4.6), (-.6, 0, 1.2), 35, 'gate')],
        'p_truck_armor': [('veh-truck-armor', (7.6, -6.6, 3.1), (0, 0, 1.4), 35, None), ('veh-truck-armor-2', (-7.6, -5.0, 4.8), (-.5, 0, 1.3), 35, 'gate')],
    }
    only = [a for a in ARGS if a.startswith(('v_', 'p_'))]
    for r in roots:
        if only and r.name not in only: continue
        for o in [x for q in roots for x in _desc(q)]: o.hide_render = True
        for o in _desc(r): o.hide_render = bool(o.get('col'))
        for fn, eye, tgt, lens, mode in VIEWS[r.name]:
            extra = []
            if mode == 'lift' and r.name == 'v_forklift':
                bpy.data.objects['v_forklift.carriage'].location.z += 2.2; bpy.data.objects['v_forklift.mast2'].location.z += 1.1
                bpy.data.objects['v_forklift.mast'].rotation_euler.y = -.06; bpy.data.objects['v_forklift.steer'].rotation_euler.z = .6
                bpy.context.view_layer.update(); extra.append(proxy_crate('_pc0', mw(r, 'm_fork'), PI / 2))
            if mode == 'lift' and r.name == 'v_jack':
                bpy.data.objects['v_jack.forks'].location.z += .12; bpy.data.objects['v_jack.handle'].rotation_euler.y = -.9
            if mode == 'load':
                bpy.context.view_layer.update()
                for i in range(2):
                    p = mw(r, f'm_load_{i}'); extra.append(proxy_crate(f'_pc{i}', p, PI / 2))
            if mode == 'gate':
                bpy.data.objects[f'{r.name}.gate'].rotation_euler.y = -1.57; bpy.context.view_layer.update()
                for i in range(r['slots']): extra.append(proxy_crate(f'_pc{i}', mw(r, f'bed_{i}'), 0))
            preview(fn, eye, tgt, lens=lens, res=(1100, 680))
            for o in extra: bpy.data.objects.remove(o, do_unlink=True)
            if mode == 'lift' and r.name == 'v_forklift':
                bpy.data.objects['v_forklift.carriage'].location.z -= 2.2; bpy.data.objects['v_forklift.mast2'].location.z -= 1.1
                bpy.data.objects['v_forklift.mast'].rotation_euler.y = 0; bpy.data.objects['v_forklift.steer'].rotation_euler.z = 0
            if mode == 'lift' and r.name == 'v_jack':
                bpy.data.objects['v_jack.forks'].location.z -= .12; bpy.data.objects['v_jack.handle'].rotation_euler.y = 0
            if mode == 'gate': bpy.data.objects[f'{r.name}.gate'].rotation_euler.y = 0
print('DONE', 'CHECK OK' if ok else 'CHECK FEHLER')
