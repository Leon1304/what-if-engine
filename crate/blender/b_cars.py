# Crate & Caliber – Luxusautos (cars.glb): Vantage GT (coupe), Bulldog 770 (muscle), Atlas Prestige (suv), Stiletto X (hyper).
# Vorgaben: crate/ASSETS.md (Look, Achsen, Physik-col, Teile mit Drehpunkt), Konventionen wie b_vehicles.py (Gabelstapler, Lkw).
# Namen fiktiv, eigene Entwürfe (kein Nachbau realer Modelle, keine echten Logos). Daten: crate/js/data.js LUX_CARS.
#   nice -n 10 /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python crate/blender/b_cars.py [-- --nopreview] [--noao] [coupe muscle …]
#
# Lage: Front/Fahrtrichtung +x, oben +z, Ursprung Mitte unten (Bounding Box, z = 0 Boden). Fahrerseite links = +y (Linkslenker).
# Wurzel `car_<id>` (Props kind='car', id, name, plate, wheelbase, track, track_r, wheel_r, wheel_r_r, drive, doors).
# Bewegliche Teile (Kind-Mesh, Ursprung = Drehpunkt; Achsen/Winkel in Blender-Achsen wie b_vehicles):
#   car_<id>.wheel_0..3   part='wheel' (0/1 vorn, lenken: steer=1; 2/3 hinten), axis='y', idx, radius, drive; col-Kind (eingeschriebener Quader)
#   car_<id>.brake_0..3   part='brake_<i>' Bremssattel: dreht NICHT mit dem Rad, lenkt bei 0/1 mit (axis='z', wheel=i, steer)
#   car_<id>.steer        part='steer' Lenkrad, dreht um seine lokale z (= Lenksäule, zeigt zum Fahrer)
#   car_<id>.door_l / _r  part='door_l' / 'door_r'; Props axis ('z' Drehtür, 'x' Flügeltür beim Stiletto), open (rad, ganz offen),
#                         kind ('swing' | 'gull'); col-Kind dreht mit; Türscheibe als Kind '<door>.glass' (Material glass)
# Marken (Empties, Kinder der Wurzel): m_seat (Hüftpunkt Fahrer), m_eye (Augenpunkt), m_exit_l (Aussteigepunkt links neben der Fahrertür, z = 0),
#   light_head_l/r (kind spot, aim three.js-Richtung), light_tail_l/r (kind point), m_exhaust_<n> (Endrohr-Mündung, Prop dir = Blender-Richtung).
# Kollision: Kinder `car_<id>.col_<n>` (Prop col = 1, 8-Ecken-Quader) + je Rad/Tür ein col-Kind.
# Glas: eigenes Kind `car_<id>.glass` (Frontscheibe, Heck- und Seitenscheiben); Innenraum durch das Glas sichtbar.
import os; __core__ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'core.py'); exec(compile(open(__core__).read(), __core__, 'exec'))
from mathutils import Euler
from types import SimpleNamespace as NS
import bisect

PI = math.pi
PAL.update({
    'car_green':   ('#1a4634', .22, .45),   # British-Green (Vantage GT)
    'car_orange':  ('#e0621c', .24, .3),    # Orange (Bulldog 770)
    'car_black':   ('#131518', .18, .5),    # Schwarz metallic (Atlas Prestige)
    'car_red':     ('#b4121b', .2, .35),    # Rot (Stiletto X)
    'car_champ':   ('#c8b38c', .26, .85),   # Champagner (Zierteile SUV)
    'car_carbon':  ('#1b1d20', .3, .35),    # Sichtcarbon
    'car_carbon2': ('#2a2d31', .32, .35),   # Carbon heller (Webmuster)
    'car_gloss':   ('#0c0d0f', .12, .2),    # Klavierlack schwarz (Säulen, Blenden)
    'car_trim':    ('#141517', .62, 0),     # schwarzer Kunststoff, Dichtungen
    'car_under':   ('#26272a', .9, .1),     # Unterboden
    'car_gap':     ('#060607', .95, 0),     # Fugen, Löcher
    'car_lens':    ('#eef3f6', .04, 0),     # klares Lampenglas
    'car_led':     ('#f1f6ff', .3, 0),      # LED weiß (leuchtet)
    'car_tail':    ('#e3121c', .3, 0),      # Rücklicht (leuchtet)
    'car_tail_d':  ('#5e0a10', .14, .1),    # Rücklicht-Glas unbeleuchtet
    'car_amber':   ('#ff8a1c', .3, 0),      # Blinker
    'car_refl':    ('#dde1e5', .1, 1.0),    # Reflektor
    'car_disc':    ('#7f8389', .38, .85),   # Bremsscheibe
    'car_ccb':     ('#3b3d40', .55, .25),   # Keramikscheibe
    'car_mirror':  ('#dfe4ea', .03, 1.0),   # Spiegelglas
    'car_plate':   ('#f0efe9', .55, 0),
    'car_plate_b': ('#2147a8', .5, 0),
    'car_carpet':  ('#232426', .95, 0),
    'car_dash':    ('#1b1c1e', .72, 0),
    'car_alu':     ('#b8bcc1', .28, .9),
    'car_dial':    ('#0b0c0e', .4, 0),
    'car_needle':  ('#ff4a1c', .4, 0),
    'car_ticks':   ('#e8eef5', .4, 0),
    'car_screen':  ('#2d6ea6', .3, 0),
    'car_lea_tan': ('#9c5f31', .55, 0),     # Leder cognac
    'car_lea_blk': ('#1d1e20', .6, 0),
    'car_lea_crm': ('#d4c8ae', .6, 0),
    'car_lea_red': ('#7a1016', .55, 0),
    'car_alc':     ('#252629', .92, 0),     # Alcantara
    'car_st_crm':  ('#ece2c9', .6, 0),      # Nähte
    'car_st_org':  ('#e0621c', .6, 0),
    'car_st_red':  ('#d3202a', .6, 0),
    'car_st_brn':  ('#4f2f19', .6, 0),
    'car_wood':    ('#5a3018', .25, 0),     # Wurzelholz lackiert
    'car_head_l':  ('#cbc3b2', .9, 0),      # Dachhimmel hell
    'car_head_d':  ('#2b2c2f', .9, 0),
    'car_rim_s':   ('#c3c7cc', .22, .9),    # Felge Silber
    'car_rim_b':   ('#1c1e21', .3, .6),     # Felge Schwarz
    'car_rim_g':   ('#45494e', .26, .85),   # Felge Graphit
    'car_rim_c':   ('#a8957a', .26, .85),   # Felge Champagner
    'car_barrel':  ('#55595e', .45, .7),
    'car_cal_br':  ('#a8772a', .4, .5),     # Bremssättel
    'car_cal_r':   ('#c4161c', .35, .2),
    'car_cal_y':   ('#f0bf1a', .35, .2),
    'car_cal_k':   ('#26272b', .35, .4),
})
EMIT.update({'car_led': 4.0, 'car_tail': 2.6, 'car_amber': 1.4, 'car_needle': 1.5, 'car_ticks': 1.2, 'car_screen': 1.4})
ALPHA.update({'car_lens': .16})

ONLY = [a for a in ARGS if not a.startswith('-')]
NOAO = '--noao' in ARGS
G = .004             # halbes Spaltmaß der Türen (Fuge 8 mm)

# ================================================================ Geometrie-Hilfen (wie b_vehicles.py)
AX = {'X': Vector((1, 0, 0)), 'Y': Vector((0, 1, 0)), 'Z': Vector((0, 0, 1))}
def lin(a, b, n): return [a + (b - a) * i / (n - 1) for i in range(n)] if n > 1 else [(a + b) / 2]
def R(bm, a, axis='Z', cent=(0, 0, 0)):
    bmesh.ops.rotate(bm, cent=cent, matrix=Matrix.Rotation(a, 3, axis), verts=bm.verts); return bm
def BX(x0, x1, y0, y1, z0, z1): return box(abs(x1 - x0), abs(y1 - y0), abs(z1 - z0), at=((x0 + x1) / 2, (y0 + y1) / 2, min(z0, z1)))
def CY(r, L, c, axis='Z', seg=12, r2=None):
    at = Vector(c) - AX[axis] * L / 2; return cyl(r, L, at=tuple(at), seg=seg, r2=r2, axis=axis)
def XF(bm, M_): bmesh.ops.transform(bm, matrix=M_, verts=bm.verts); return bm

def rod(p, q, r, seg=6):
    p, q = Vector(p), Vector(q); d = q - p; bm = cyl(r, d.length, seg=seg)
    t = d.normalized(); a = Vector((0, 0, 1)) if abs(t.z) < .95 else Vector((1, 0, 0)); a = (a - t * a.dot(t)).normalized(); b = a.cross(t)
    bmesh.ops.transform(bm, matrix=Matrix((b, a, t)).transposed().to_4x4(), verts=bm.verts)
    return move(bm, p)

def bar(p, q, w, th, nh=(0, -1, 0)):
    p, q = Vector(p), Vector(q); t = (q - p).normalized(); a = Vector(nh); a = (a - t * a.dot(t)).normalized(); b = a.cross(t)
    bm = box(w, th, (q - p).length)
    bmesh.ops.transform(bm, matrix=Matrix((b, a, t)).transposed().to_4x4(), verts=bm.verts)
    return move(bm, p)

def loft(rings, cap0=False, cap1=False, loop=True):
    bm = bmesh.new(); vs = [[bm.verts.new(p) for p in r] for r in rings]; n = len(vs[0])
    for a, b in zip(vs, vs[1:]):
        for i in range(n if loop else n - 1): bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    if cap0: bm.faces.new(vs[0][::-1])
    if cap1: bm.faces.new(vs[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm

def tube(pts, r, seg=6):
    pts = [Vector(p) for p in pts]; rings = []; u = None
    for i, p in enumerate(pts):
        t = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
        if u is None:
            ref = Vector((0, 0, 1)) if abs(t.z) < .9 else Vector((1, 0, 0)); u = t.cross(ref).normalized()
        else: u = (u - t * u.dot(t)).normalized()
        v = t.cross(u); rings.append([p + (u * math.cos(2 * PI * j / seg) + v * math.sin(2 * PI * j / seg)) * r for j in range(seg)])
    return loft(rings, True, True)

def plate(pts, o, u, v, n, t):
    o, u, v, n = map(Vector, (o, u, v, n)); bm = bmesh.new()
    f = bm.faces.new([bm.verts.new(o + u * a + v * b) for a, b in pts])
    ex = bmesh.ops.extrude_face_region(bm, geom=[f])
    bmesh.ops.translate(bm, vec=n * t, verts=[x for x in ex['geom'] if isinstance(x, bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return bm

def arcband(cx, cz, rad, y0, y1, a0, a1, n=10, t=.015):
    rings = []
    for i in range(n + 1):
        a = a0 + (a1 - a0) * i / n; ca, sa = math.cos(a), math.sin(a); ro = rad + t
        rings.append([Vector((cx + rad * ca, y0, cz + rad * sa)), Vector((cx + ro * ca, y0, cz + ro * sa)),
                      Vector((cx + ro * ca, y1, cz + ro * sa)), Vector((cx + rad * ca, y1, cz + rad * sa))])
    return loft(rings, True, True)

def rrect(w, h, r, n=3):
    """Abgerundetes Rechteck (Mitte 0), Punkte gegen den Uhrzeigersinn."""
    r = min(r, w / 2 - 1e-4, h / 2 - 1e-4); pts = []
    for cx, cy, a0 in ((w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, PI / 2), (-w / 2 + r, -h / 2 + r, PI), (w / 2 - r, -h / 2 + r, 1.5 * PI)):
        for i in range(n + 1): a = a0 + PI / 2 * i / n; pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts

def wpos(o):
    p = Vector()
    while o: p += o.location; o = o.parent
    return p

class Kit:
    """Sammelt Einzelteile (je eigenes Material/Fase) und fügt sie am Ende zu einem Mesh zusammen (wie b_vehicles.py)."""
    def __init__(s, name): s.name, s.o = name, []
    def __call__(s, bm, mat, bev=None, sharp=40):
        if bm is None or not len(bm.verts): return None
        o = obj('_k', bm, mat, bev=bev, sharp=sharp); s.o.append(o); return o
    def done(s, name, parent, pivot=(0, 0, 0), rot=None, **props):
        o = join(s.o, name); s.o = []; pv = Vector(pivot)
        mw_ = Matrix.Translation(pv) @ (Euler(rot).to_matrix().to_4x4() if rot else Matrix())
        o.data.transform(mw_.inverted())
        o.parent = parent; o.location = pv - (wpos(parent) if parent else Vector())
        if rot: o.rotation_euler = rot
        for kk, v in props.items(): o[kk] = v if isinstance(v, (int, float, str)) else json.dumps(v)
        return o

def col(parent, sx, sy, sz, c, rz=0.0, rx=0.0, ry=0.0):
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
    return mark(name, tuple(Vector(at) - wpos(parent)), parent, rz=rz, **props)

# ---------------------------------------------------------------- Text als Mesh (wie b_bench.py)
FONTS = {'din': '/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf', 'black': '/System/Library/Fonts/Supplemental/Arial Black.ttf',
         'futura': '/System/Library/Fonts/Supplemental/Futura.ttc'}
_FONT_CACHE = {}
def text_bm(body, height=None, width=None, font='din', extrude=0.0):
    """Text als Mesh in der x-z-Ebene, Vorderseite −y, Mitte im Ursprung (height = Höhe der Bounding Box, width = höchstens)."""
    cu = bpy.data.curves.new('_txt', 'FONT'); cu.body = body; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.resolution_u = 2
    if font not in _FONT_CACHE:
        p = FONTS.get(font); _FONT_CACHE[font] = bpy.data.fonts.load(p) if p and os.path.exists(p) else None
    if _FONT_CACHE[font]: cu.font = _FONT_CACHE[font]
    cu.extrude = extrude / 2 if extrude else 0
    to = bpy.data.objects.new('_txt', cu); bpy.context.scene.collection.objects.link(to)
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(to.evaluated_get(dg))
    bpy.data.objects.remove(to, do_unlink=True); bpy.data.curves.remove(cu)
    bm = bmesh.new(); bm.from_mesh(me); bpy.data.meshes.remove(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    xs = [v.co.x for v in bm.verts]; ys = [v.co.y for v in bm.verts]
    w0, h0 = max(xs) - min(xs), max(ys) - min(ys); cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    sc = height / h0 if height else 1
    if width and w0 * sc > width: sc = width / w0
    bmesh.ops.translate(bm, vec=(-cx, -cy, 0), verts=bm.verts); bmesh.ops.scale(bm, vec=(sc, sc, sc), verts=bm.verts)
    if not extrude:
        for f in bm.faces:
            f.normal_update()
            if f.normal.z < 0: f.normal_flip()
    R(bm, PI / 2, 'X')
    if extrude: move(bm, (0, extrude / 2, 0))
    return bm

# ---------------------------------------------------------------- Kurven (monotone kubische Interpolation)
def spl(pts):
    pts = sorted(pts); xs = [p[0] for p in pts]; ys = [p[1] for p in pts]; n = len(pts)
    if n == 1: return lambda x: ys[0]
    d = [(ys[i + 1] - ys[i]) / (xs[i + 1] - xs[i]) for i in range(n - 1)]
    m = [d[0]] + [0 if d[i - 1] * d[i] <= 0 else (d[i - 1] + d[i]) / 2 for i in range(1, n - 1)] + [d[-1]]
    for i in range(n - 1):
        if d[i] == 0: m[i] = m[i + 1] = 0; continue
        a, b = m[i] / d[i], m[i + 1] / d[i]; q = a * a + b * b
        if q > 9: t = 3 / math.sqrt(q); m[i] = t * a * d[i]; m[i + 1] = t * b * d[i]
    def f(x):
        if x <= xs[0]: return ys[0]
        if x >= xs[-1]: return ys[-1]
        i = min(bisect.bisect_right(xs, x) - 1, n - 2); h = xs[i + 1] - xs[i]; t = (x - xs[i]) / h
        return ((2 * t ** 3 - 3 * t * t + 1) * ys[i] + (t ** 3 - 2 * t * t + t) * h * m[i] + (-2 * t ** 3 + 3 * t * t) * ys[i + 1]
                + (t ** 3 - t * t) * h * m[i + 1])
    return f

# ---------------------------------------------------------------- Flächen sammeln (Lofts mit Besitzer + Material)
class Faces:
    """Vielecke je (Besitzer, Material); gleiche Ecken werden verschweißt, entartete Flächen fallen weg."""
    def __init__(s): s.d = {}
    def add(s, key, pts): s.d.setdefault(key, []).append([tuple(p) for p in pts])
    def build(s):
        out = {}
        for key, polys in s.d.items():
            bm = bmesh.new(); cache = {}
            def V(p):
                kk = (round(p[0], 5), round(p[1], 5), round(p[2], 5)); v = cache.get(kk)
                if v is None: v = cache[kk] = bm.verts.new(kk)
                return v
            for poly in polys:
                vs = []
                for p in poly:
                    v = V(p)
                    if v not in vs: vs.append(v)
                if len(vs) >= 3 and bm.faces.get(vs) is None:
                    try: bm.faces.new(vs)
                    except ValueError: pass
            bm.faces.ensure_lookup_table()
            bad = [f for f in bm.faces if f.calc_area() < 1e-9]
            if bad: bmesh.ops.delete(bm, geom=bad, context='FACES')
            bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS')
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
            out[key] = bm
        return out

# ---------------------------------------------------------------- Auflagen auf gekrümmten Flächen (Lampen, Fugen, Streifen …)
def _pn(F, u, v, out, e=2e-4):
    p = Vector(F(u, v)); du = Vector(F(u + e, v)) - Vector(F(u - e, v)); dv = Vector(F(u, v + e)) - Vector(F(u, v - e))
    n = du.cross(dv)
    n = Vector(out).normalized() if n.length < 1e-12 else n.normalized()
    if n.dot(Vector(out)) < 0: n = -n
    return p, n

def _grid(F, u0, u1, v0, v1, nu, nv, off, out):
    return [[(lambda pn: pn[0] + pn[1] * off)(_pn(F, u0 + (u1 - u0) * i / nu, v0 + (v1 - v0) * j / nv, out)) for j in range(nv + 1)] for i in range(nu + 1)]

def patch(F, u0, u1, v0, v1, nu, nv, off=.0015, out=(0, 0, 1)):
    """Flächenstück F(u, v) über [u0,u1]×[v0,v1], um off entlang der Normalen (Richtung out) abgehoben."""
    g = _grid(F, u0, u1, v0, v1, nu, nv, off, out); bm = bmesh.new()
    vs = [[bm.verts.new(p) for p in row] for row in g]
    for i in range(nu):
        for j in range(nv): bm.faces.new((vs[i][j], vs[i + 1][j], vs[i + 1][j + 1], vs[i][j + 1]))
    _orient(bm, out); return bm

def slab(F, u0, u1, v0, v1, nu, nv, off0, off1, out=(0, 0, 1)):
    """Geschlossene Auflage mit Dicke (Unterseite off0, Oberseite off1) – Linsen, Leisten, Rahmen."""
    a = _grid(F, u0, u1, v0, v1, nu, nv, off0, out); b = _grid(F, u0, u1, v0, v1, nu, nv, off1, out)
    rings = []
    ring_idx = [(i, 0) for i in range(nu + 1)] + [(nu, j) for j in range(1, nv + 1)] + [(i, nv) for i in range(nu - 1, -1, -1)] + [(0, j) for j in range(nv - 1, 0, -1)]
    bm = bmesh.new(); va = [[bm.verts.new(p) for p in row] for row in a]; vb = [[bm.verts.new(p) for p in row] for row in b]
    for i in range(nu):
        for j in range(nv):
            bm.faces.new((vb[i][j], vb[i + 1][j], vb[i + 1][j + 1], vb[i][j + 1])); bm.faces.new((va[i][j], va[i][j + 1], va[i + 1][j + 1], va[i + 1][j]))
    for k_ in range(len(ring_idx)):
        (i0, j0), (i1, j1) = ring_idx[k_], ring_idx[(k_ + 1) % len(ring_idx)]
        bm.faces.new((va[i0][j0], va[i1][j1], vb[i1][j1], vb[i0][j0]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return bm

def _orient(bm, out):
    bm.normal_update(); o = Vector(out)
    flip = [f for f in bm.faces if f.normal.dot(o) < 0]
    if flip and len(flip) > len(bm.faces) / 2: bmesh.ops.reverse_faces(bm, faces=list(bm.faces))

def frame_at(p, n, up=(0, 0, 1)):
    """Matrix: lokales +x = n (aus der Fläche heraus), lokales z ≈ up, Ursprung p."""
    n = Vector(n).normalized(); u = Vector(up); u = (u - n * u.dot(n))
    if u.length < 1e-6: u = Vector((0, 1, 0)) - n * n.y
    u.normalize(); y = u.cross(n)
    return Matrix.Translation(Vector(p)) @ Matrix((n, y, u)).transposed().to_4x4()

# ================================================================ Karosserie aus Querschnitten (Loft entlang x)
# Querschnitt rechts (y ≥ 0), 18 Punkte von unten Mitte bis oben Mitte:
#   0 Unterboden Mitte · 1/2 Radhaus-Innenwand (unten/oben) · 3–5 Schweller (5 = Türunterkante) · 6–11 Flanke bis Schulter (11)
#   geschlossen (Haube/Deck): 12–17 Oberseite bis Mitte · Innenraum: 12/13 Fensterbrüstung, 14/15 Türverkleidung, 16/17 Boden
# Türzone = Kanten 5…14 im Türbereich (eigenes Teil, echte Fugen).
# Greenhouse (Dach, Säulen, Scheiben) als zweiter Loft von x_c (Windlauf) bis x_r (Heckscheibenfuß), 9 Punkte:
#   0 Brüstung · 1–3 Seitenscheibe bis Dachkante (3) · 4 Regenrinne · 5 Säulenband · 6–8 Dach/Scheibe bis Mitte
class Car:
    def __init__(s, S):
        s.__dict__.update(S)
        s.hwb = spl(S['hwb']); s.zbf = spl(S['zb']); s.zshf = spl(S['zsh']); s.ztf = spl(S['ztop'])
        s.zcf = spl(S['gh_zc']); s.zef = spl(S['gh_ze']); s.yef = spl(S['gh_ye'])
        s.xn, s.xt = S['L'] / 2, -S['L'] / 2
        s.yinf = s.trf / 2 - s.wf / 2 - .065; s.yinr = s.trr / 2 - s.wr / 2 - .045
        s.Raf, s.Rar = s.rf + s.ra, s.rr + s.ra
        s.arches = [(s.xf, s.rf, s.Raf, s.yinf), (s.xr, s.rr, s.Rar, s.yinr)]
        s.R = 'car_' + s.id
        s.thin = S.get('door_thin', 0.0)
        s.xs = s.mk_xs()

    # ---------------------------------------------------------------- Querschnitt
    def rp(s, x):
        hw = s.hwb(x); zb = s.zbf(x); zsh = s.zshf(x); zt = s.ztf(x)
        if x > s.xn - s.Rf:
            dx = min(x - (s.xn - s.Rf), s.Rf); u = 1 - math.sqrt(max(0., 1 - (dx / s.Rf) ** 2))
            hw -= s.Rf * u; zt -= s.Rvt[0] * u; zsh -= s.Rvt[0] * u * .9; zb += s.Rvb[0] * u
        elif x < s.xt + s.Rr:
            dx = min((s.xt + s.Rr) - x, s.Rr); u = 1 - math.sqrt(max(0., 1 - (dx / s.Rr) ** 2))
            hw -= s.Rr * u; zt -= s.Rvt[1] * u; zsh -= s.Rvt[1] * u * .9; zb += s.Rvb[1] * u
        zlo = zb + s.dlo; zw = zb; yin = None
        for xc, zc, Ra, yi in s.arches:
            d = abs(x - xc)
            if d < Ra: zw = max(zw, zc + math.sqrt(Ra * Ra - d * d)); yin = yi
        arch = yin is not None
        if not arch: yin = hw - s.in_lo - .14
        return NS(hw=hw, zb=zb, zlo=zlo, zsh=zsh, zt=zt, zm=zlo + (zsh - zlo) * s.zmf, zw=zw, yin=yin, arch=arch)

    def sy(s, P, z):
        if z <= P.zm: t = (P.zm - z) / max(.01, P.zm - P.zlo); return P.hw - s.in_lo * t * t
        t = (z - P.zm) / max(.01, P.zsh - P.zm); return P.hw - s.in_sh * t * t

    def side(s, x, z): return s.sy(s.rp(x), z)
    def is_cab(s, x): return s.x_r + .001 < x < s.x_c - .001

    def top_z(s, x, y):
        """Oberseite (Haube/Deck) an (x, |y|)."""
        P = s.rp(x); ysh = s.sy(P, P.zsh); y2, z2 = ysh - .03, P.zsh + .014; y = abs(y)
        if y <= y2: return P.zt + (z2 - P.zt) * (y / y2) ** s.crown
        return z2 + (P.zsh - z2) * min(1, (y - y2) / .03)

    def ring(s, x, door=False):
        P = s.rp(x); ysh = s.sy(P, P.zsh)
        pts = [(0, P.zb), (P.yin, P.zb), (P.yin, P.zw)]
        zr0 = max(P.zlo, P.zw); zr1 = max(s.zdb, zr0)
        for z in (zr0, (zr0 + zr1) / 2, zr1): pts.append((s.sy(P, z), z))
        for f in (.17, .34, .5, .67, .84, 1.0): z = zr1 + (P.zsh - zr1) * f; pts.append((s.sy(P, z), z))
        if not s.is_cab(x):
            y2, z2 = ysh - .03, P.zsh + .014
            pts.append((y2, z2))
            for f in (.78, .56, .34, .14): pts.append((y2 * f, P.zt + (z2 - P.zt) * f ** s.crown))
            pts.append((0, P.zt))
        else:
            yi = (lambda y: min(y, P.yin - .025)) if P.arch else (lambda y: y)
            pts += [(ysh - .02, P.zsh + .01), (ysh - .068, P.zsh + .005), (ysh - .08, P.zsh - .07),
                    (yi(ysh - .095), s.zdb + .03), (yi(ysh - .11), s.zfloor), (0, s.zfloor)]
        if door and s.thin:
            z7 = pts[7][1] + G; pts[7] = (s.sy(P, z7), z7)
        elif door:
            z5 = pts[5][1] + G; pts[5] = (s.sy(P, z5), z5); pts[15] = (pts[15][0], pts[15][1] + G)
        return pts

    # ---------------------------------------------------------------- dünne Tür (door_thin): Schale + Seitenkasten
    # Tür = Außenhaut ab Ringpunkt 7 (Türunterkante) bis Schulter + Brüstung + Innenverkleidung im Abstand door_thin;
    # Schweller/Seitenkasten (Punkte 3–7) und breite Schwellerauflage bleiben an der Karosserie.
    def y_in(s, x, z):
        """Innenfläche der dünnen Tür auf Höhe z (waagerecht so weit versetzt, dass die Wand door_thin dick ist)."""
        P = s.rp(x); e = .002; d = (s.sy(P, z + e) - s.sy(P, z - e)) / (2 * e)
        return s.sy(P, z) - s.thin * math.sqrt(1 + d * d)

    def sill(s, x):
        """Schweller im Türbereich: Außenkante (Punkt 7) → Auflage innen → Innenwand → Boden (Punkte 15–17 wie der Ring)."""
        R_ = s.ring(x); z7 = R_[7][1]; (ya, za_), (yb, zb_) = R_[14], R_[15]
        yi = ya + (yb - ya) * (za_ - z7) / (za_ - zb_)
        return [R_[7], (yi, z7), R_[15], R_[16], R_[17]]

    def dring(s, x):
        """Geschlossener Querschnitt der dünnen Tür (12 Punkte): außen 7…11, Brüstung, innen zurück nach unten."""
        R_ = s.ring(x, True); P = s.rp(x); ysh = s.sy(P, P.zsh); o = R_[7:12]
        inner = [(s.y_in(x, z), z) for _, z in o[:4]]
        return o + [(ysh - .02, P.zsh + .01), (ysh - .052, P.zsh + .006), (ysh - .058, P.zsh - .03)] + inner[::-1]

    def mk_xs(s):
        req = {s.x_c, s.x_c - .002, s.x_r, s.x_r + .002, s.xd0 + G, s.xd0 - G, s.xd1 + G, s.xd1 - G, s.x_wt, s.x_rt, s.xd1 + G + .035, s.xn, s.xt}
        for a, b, kd in s.zones: req |= {a, b}
        xs = set(req)
        for i in range(11):
            ph = PI / 2 * i / 10; xs.add(s.xn - s.Rf + s.Rf * math.sin(ph)); xs.add(s.xt + s.Rr - s.Rr * math.sin(ph))
        x = s.xt + s.Rr
        while x < s.xn - s.Rf: xs.add(x); x += .065
        for x in lin(s.x_wt, s.x_c, 9) + lin(s.x_r, s.x_rt, 7): xs.add(x)
        for xc, zc, Ra, yi in s.arches:
            for i in range(-9, 10): xs.add(xc + Ra * math.sin(PI / 2 * i / 10))
            for sg in (-1, 1): xs.add(xc + sg * (Ra + .0012)); xs.add(xc + sg * (Ra - .0012))
        out = []
        for x in sorted(xs):
            if not (s.xt - 1e-9 <= x <= s.xn + 1e-9): continue
            if out and x - out[-1] < .0006 and x not in req:
                continue
            if out and x - out[-1] < .0006 and out[-1] not in req: out[-1] = x; continue
            out.append(x)
        return out

    def ikind(s, xa, xb):
        ca, cb = s.is_cab(xa), s.is_cab(xb)
        if ca != cb: return 'bulk'
        if not ca: return 'closed'
        xm = (xa + xb) / 2
        if abs(xm - s.xd0) < G or abs(xm - s.xd1) < G: return 'gap'
        if s.xd1 + G < xm < s.xd0 - G: return 'door'
        return 'cab'

    def mat_j(s, j, cab):
        if j <= 2: return 'car_under'
        if j <= 4: return s.rocker
        if j <= 10 or not cab: return s.paint
        return {11: 'car_trim', 12: 'car_trim', 13: s.lea2, 14: s.lea2, 15: 'car_dash', 16: 'car_carpet'}[j]

    def body_assign(s, j, kind, xm):
        if kind == 'bulk': return ('body', 'car_trim' if xm > 0 else 'car_carpet') if j >= 11 else None
        cab = kind != 'closed'
        if cab and 5 <= j <= 14:
            if kind == 'gap': return None
            if kind == 'door': return ('door', s.mat_j(j, True))
        return ('body', s.mat_j(j, cab))

    def build_body(s, F):
        xs = s.xs; rings = [s.ring(x) for x in xs]
        dr = {x: (s.dring(x) if s.thin else s.ring(x, True)) for x in xs if s.xd1 - G - 1e-6 <= x <= s.xd0 + G + 1e-6}
        sl = {x: s.sill(x) for x in dr} if s.thin else {}
        smat = [s.rocker, s.trim, 'car_dash', 'car_carpet']
        dmat = [s.paint] * 4 + ['car_trim', 'car_trim'] + [s.lea2] * 4 + [s.trim, 'car_trim']
        for sd in (1, -1):
            dn = 'door_l' if sd > 0 else 'door_r'
            P3 = lambda R_, x, j: (x, sd * R_[j][0], R_[j][1])
            for i in range(len(xs) - 1):
                xa, xb = xs[i], xs[i + 1]; kind = s.ikind(xa, xb); A, B = rings[i], rings[i + 1]
                if s.thin and kind in ('door', 'gap'):
                    for j in range(7):      # Unterboden, Radhaus, Schweller, Seitenkasten bis zur Türunterkante
                        F.add(('body', s.mat_j(j, True)), [P3(A, xa, j), P3(A, xa, j + 1), P3(B, xb, j + 1), P3(B, xb, j)])
                    SA, SB = sl[xa], sl[xb]
                    for j in range(4): F.add(('body', smat[j]), [P3(SA, xa, j), P3(SA, xa, j + 1), P3(SB, xb, j + 1), P3(SB, xb, j)])
                    if kind == 'door':
                        DA, DB = dr[xa], dr[xb]; n = len(DA)
                        for j in range(n):
                            F.add((dn, dmat[j]), [P3(DA, xa, j), P3(DA, xa, (j + 1) % n), P3(DB, xb, (j + 1) % n), P3(DB, xb, j)])
                    continue
                for j in range(17):
                    a = s.body_assign(j, kind, (xa + xb) / 2)
                    if not a: continue
                    own, mat = a
                    A_, B_ = (dr[xa], dr[xb]) if own == 'door' else (A, B)
                    F.add((dn if own == 'door' else own, mat), [P3(A_, xa, j), P3(A_, xa, j + 1), P3(B_, xb, j + 1), P3(B_, xb, j)])
                if kind == 'door':
                    F.add(('body', 'car_trim'), [P3(A, xa, 5), P3(A, xa, 15), P3(B, xb, 15), P3(B, xb, 5)])
                    F.add((dn, 'car_trim'), [P3(dr[xa], xa, 5), P3(dr[xa], xa, 15), P3(dr[xb], xb, 15), P3(dr[xb], xb, 5)])
            if s.thin:
                for x in (s.xd0 + G, s.xd1 - G):      # Stirnflächen der Säulen über dem Schweller
                    R_ = s.ring(x); F.add(('body', s.trim), [P3(R_, x, j) for j in range(7, 15)] + [P3(sl[x], x, 1)])
                for x in (s.xd0 - G, s.xd1 + G):      # Türkanten (Schale, 5 cm)
                    D = dr[x]
                    for a, b, c, d in ((0, 1, 10, 11), (1, 2, 9, 10), (2, 3, 8, 9), (3, 4, 7, 8), (4, 5, 6, 7)):
                        F.add((dn, s.paint), [P3(D, x, a), P3(D, x, b), P3(D, x, c), P3(D, x, d)])
                continue
            for x in (s.xd0 + G, s.xd1 - G):
                R_ = s.ring(x); F.add(('body', s.paint), [P3(R_, x, j) for j in range(5, 16)])
            for x in (s.xd0 - G, s.xd1 + G):
                F.add((dn, s.paint), [P3(dr[x], x, j) for j in range(5, 16)])
        for x in (xs[0], xs[-1]):
            R_ = s.ring(x); F.add(('body', s.paint), [(x, y, z) for y, z in R_] + [(x, -y, z) for y, z in R_[-2:0:-1]])

    # ---------------------------------------------------------------- Greenhouse
    def gparams(s, x):
        P = s.rp(x); ysh = s.sy(P, P.zsh); yb, zb_ = ysh - .045, P.zsh + .009
        ze = max(s.zef(x), zb_); zc = max(s.zcf(x), ze); ye = min(s.yef(x), yb)
        return yb, zb_, ye, ze, zc

    def gtop(s, x, y):
        yb, zb_, ye, ze, zc = s.gparams(x); y = min(abs(y), ye)
        return zc - (zc - ze) * (y / ye) ** s.ghp if ye > 1e-4 else zc

    def gring(s, x):
        yb, zb_, ye, ze, zc = s.gparams(x); pts = []
        for f in (0, 1 / 3, 2 / 3, 1):
            pts.append((yb + (ye - yb) * f + s.bow * math.sin(PI * f) * (ze - zb_), zb_ + (ze - zb_) * f))
        tz = lambda y: zc - (zc - ze) * (y / ye) ** s.ghp if ye > 1e-4 else zc
        y4 = ye - .018; pts.append((y4, tz(y4) + .006))
        y5 = max(ye - s.pw, ye * .5); pts.append((y5, tz(y5)))
        pts += [(y5 * .6, tz(y5 * .6)), (y5 * .28, tz(y5 * .28)), (0, zc)]
        return pts

    def gzone(s, xm): return 'ws' if xm > s.x_wt else ('rear' if xm < s.x_rt else 'roof')

    def side_kind(s, xm):
        for xh, xl, kd in s.zones:
            if xl <= xm <= xh: return kd
        return 'paint'

    def gh_assign(s, j, xm, lr):
        z = s.gzone(xm)
        if j <= 2:
            if abs(xm - s.xd0) < G or abs(xm - s.xd1) < G: return None
            if s.xd1 + G < xm < s.xd0 - G:
                if s.frame and xm < s.xd1 + G + .035: return ('door_' + lr, 'car_gloss')
                return ('dglass_' + lr, 'glass')
            return {'glass': ('glass', 'glass'), 'black': ('body', 'car_gloss'), 'paint': ('body', s.paint)}[s.side_kind(xm)]
        if j <= 4: return ('body', {'ws': s.apil, 'roof': s.roof, 'rear': s.cpil}[z])
        if z == 'roof': return ('body', s.roof)
        if z == 'rear' and not s.rear_glass: return ('body', s.paint)
        return ('glass', 'glass')

    def build_gh(s, F):
        xs = [x for x in s.xs if s.x_r - 1e-6 <= x <= s.x_c + 1e-6]; rings = [s.gring(x) for x in xs]
        for sd in (1, -1):
            lr = 'l' if sd > 0 else 'r'
            P3 = lambda R_, x, j: (x, sd * R_[j][0], R_[j][1])
            for i in range(len(xs) - 1):
                xa, xb = xs[i], xs[i + 1]; xm = (xa + xb) / 2; A, B = rings[i], rings[i + 1]
                for j in range(8):
                    a = s.gh_assign(j, xm, lr)
                    if not a: continue
                    F.add(a, [P3(A, xa, j), P3(A, xa, j + 1), P3(B, xb, j + 1), P3(B, xb, j)])
                    # Innenverkleidung: Dachhimmel unter dem Dach, Säulen innen
                    inner = None
                    if j >= 3 and a[1] != 'glass': inner = lambda p: (p[0], p[1] * .97, p[2] - .028)
                    elif j <= 2 and a[0] == 'body': inner = lambda p: (p[0], p[1] - sd * .022, p[2])
                    if inner: F.add(('body', s.head), [inner(P3(A, xa, j)), inner(P3(B, xb, j)), inner(P3(B, xb, j + 1)), inner(P3(A, xa, j + 1))])
                # Türrahmen oben (Rahmentüren)
                if s.frame and s.xd1 + G < xm < s.xd0 - G:
                    q = lambda R_, f: (R_[2][0] + (R_[3][0] - R_[2][0]) * f, R_[2][1] + (R_[3][1] - R_[2][1]) * f)
                    pa, pb = q(A, .86), q(B, .86)
                    F.add(('door_' + lr, 'car_gloss'), [(xa, sd * (pa[0] + .004), pa[1]), (xa, sd * (A[3][0] + .004), A[3][1]),
                                                        (xb, sd * (B[3][0] + .004), B[3][1]), (xb, sd * (pb[0] + .004), pb[1])])

# ================================================================ Rotationskörper (Reifen, Felgenbett, Scheiben)
def revolve(prof, seg, closed=False, shift=None, cap=False):
    """prof = [(rho, y)] um die y-Achse (Punkt = (rho·cos a, y, rho·sin a)); shift(i, j) → Zusatzwinkel/Radius je Ecke (Profil)."""
    bm = bmesh.new(); vs = []
    for i in range(seg):
        a = 2 * PI * i / seg; row = []
        for j, (rho, y) in enumerate(prof):
            da, dr = shift(i, j) if shift else (0, 0)
            row.append(bm.verts.new(((rho + dr) * math.cos(a + da), y, (rho + dr) * math.sin(a + da))))
        vs.append(row)
    n = len(prof)
    for i in range(seg):
        a, b = vs[i], vs[(i + 1) % seg]
        for j in range(n if closed else n - 1): bm.faces.new((a[j], b[j], b[(j + 1) % n], a[(j + 1) % n]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm

# ================================================================ Räder (Reifen mit Profil und Flanke, Speichenfelge, Bremsscheibe) + Bremssattel
def cwheel(C, i, c, r, w, sd, steer, drive):
    name = f'{C.R}.wheel_{i}'; k = Kit('wh'); c = Vector(c)
    rim_r = r * C.rimf; h = r - rim_r; NSg = 40
    # --- Reifen: Flanken + Lauffläche (Längsrillen, Querrillen an den Schultern, V-Profil)
    sw = [(rim_r + .006, -.44), (rim_r + h * .3, -.5), (rim_r + h * .62, -.515), (r - h * .17, -.49), (r - h * .045, -.455)]
    tr = [(-.40, 0), (-.31, 0), (-.295, 1), (-.225, 1), (-.21, 0), (-.05, 0), (-.035, 1), (.035, 1), (.05, 0), (.21, 0), (.225, 1), (.295, 1), (.31, 0), (.40, 0)]
    prof, kinds = [], []
    for rho, y in sw: prof.append((rho, y * w)); kinds.append(0)
    for y, g in tr: prof.append((r - (.009 if g else 0), y * w)); kinds.append(2 if g else 1)
    for rho, y in sw[::-1]: prof.append((rho, -y * w)); kinds.append(0)
    def sh(ii, j):
        if kinds[j] == 0: return 0, 0
        y = prof[j][1] / w; da = .07 * abs(y)
        dr = -.007 if (kinds[j] == 1 and ii % 2 and abs(y) > .2) else 0
        return da, dr
    prof = [(rho, sd * y) for rho, y in prof]
    t = revolve(prof, NSg, shift=sh); k(move(t, c), 'tire')
    k(move(torus(rim_r + h * .5, .0035, seg=NSg, seg2=3, axis='Y'), c + Vector((0, sd * w * .515, 0))), 'tire')   # Felgenschutz-Wulst
    # --- Felge
    yo, yh = sd * w * .44, sd * (w * .5 - .085)
    k(move(torus(rim_r + .003, .0105, seg=NSg, seg2=6, axis='Y'), c + Vector((0, yo + sd * .004, 0))), C.rim)
    k(move(revolve([(rim_r - .022, yo), (rim_r + .004, yo + sd * .004)], NSg), c), C.rim)
    k(move(revolve([(rim_r - .012, yo - sd * .006), (rim_r - .02, -sd * w * .3), (rim_r - .022, -sd * w * .43), (rim_r - .004, -sd * w * .46)], NSg), c), 'car_barrel')
    spokes = C.spokes; ns = spokes['n']; rh = .078; ro = rim_r - .016
    def spoke(ang, wa, wb, d, bend=0.0):
        rings = []
        for tt in (0, .45, 1):
            rho = rh + (ro - rh) * tt; yy = yh + (yo - yh) * (tt ** .7) + sd * .004
            ww = wa + (wb - wa) * tt; a = ang + bend * tt
            ca, sa = math.cos(a), math.sin(a); tg = Vector((-sa, 0, ca)); rd = Vector((ca, 0, sa)); ax = Vector((0, sd, 0))
            pts = [(-ww / 2, -d / 2), (-ww / 2, d * .2), (-ww * .25, d / 2), (ww * .25, d / 2), (ww / 2, d * .2), (ww / 2, -d / 2)]
            rings.append([rd * rho + Vector((0, yy, 0)) + tg * u + ax * v for u, v in pts])
        return move(loft(rings, True, True), c)
    for j in range(ns):
        a0 = 2 * PI * j / ns
        if spokes['kind'] == 'double':
            for dd in (-1, 1): k(spoke(a0 + dd * .085, .036, .022, .026, bend=dd * .03), C.rim)
        elif spokes['kind'] == 'y':
            k(spoke(a0, .05, .036, .03), C.rim)
            for dd in (-1, 1): k(spoke(a0 + dd * .16, .02, .022, .022, bend=dd * .04), C.rim)
        elif spokes['kind'] == 'split':
            for dd in (-1, 1): k(spoke(a0 + dd * .06, .03, .026, .028), C.rim)
        else: k(spoke(a0, spokes.get('w', .055), spokes.get('w2', .042), .034), C.rim)
    k(move(revolve([(0, yh + sd * .01), (.05, yh + sd * .01), (.075, yh + sd * .002), (.085, yh - sd * .03)], 20), c), C.rim)
    if spokes.get('lock'):
        k(move(CY(.034, .03, (0, yh + sd * .02, 0), 'Y', seg=6), c), C.rim_acc if hasattr(C, 'rim_acc') else 'car_cal_r', bev=(.003, 1))
        k(move(CY(.016, .036, (0, yh + sd * .02, 0), 'Y', seg=12), c), 'car_alu')
    else:
        k(move(CY(.03, .012, (0, yh + sd * .014, 0), 'Y', seg=16), c), 'car_gloss', bev=(.002, 1))
        k(move(torus(.024, .0025, at=(0, yh + sd * .02, 0), seg=16, seg2=3, axis='Y'), c), 'chrome')
        for jj in range(5):
            a = 2 * PI * jj / 5 + .3; k(move(CY(.0105, .018, (.056 * math.cos(a), yh + sd * .01, .056 * math.sin(a)), 'Y', seg=6), c), 'gun_steel')
    # --- Bremsscheibe (dreht mit), Topf, Bohrungen
    dr_ = rim_r - .058; yd = sd * (-.012)
    k(move(revolve([(dr_, yd - sd * .014), (dr_, yd + sd * .014), (.1, yd + sd * .014), (.1, yd - sd * .014)], 32, closed=True), c), C.disc)
    k(move(revolve([(.104, yd + sd * .014), (.09, yh - sd * .01)], 20), c), 'car_barrel')
    for jj in range(24):
        a = 2 * PI * jj / 24; rr_ = dr_ * (.66 if jj % 2 else .84)
        k(move(CY(.0055, .003, (rr_ * math.cos(a), yd + sd * .0145, rr_ * math.sin(a)), 'Y', seg=5), c), 'car_gap')
    wo = k.done(name, C.root, pivot=tuple(c), part='wheel', axis='y', radius=round(r, 3), idx=i, steer=int(steer), drive=int(drive))
    col(wo, r * 1.414, w, r * 1.414, tuple(c))
    # --- Bremssattel (eigenes Teil: lenkt mit, dreht nicht)
    b = Kit('cal'); a0 = 2.05 if i < 2 else 1.95
    b(move(arcband(0, 0, dr_ - .062, yd - .042, yd + .042, a0, a0 + .72, 6, .078), c), C.cal, bev=(.006, 2))
    for aa in (a0 + .12, a0 + .6):
        b(move(CY(.008, .006, ((dr_ - .02) * math.cos(aa), yd + sd * .044, (dr_ - .02) * math.sin(aa)), 'Y', seg=6), c), 'gun_steel')
    am = a0 + .36; b(move(BX(-.03, .03, -.002, .002, -.008, .008), c + Vector(((dr_ - .025) * math.cos(am), yd + sd * .0435, (dr_ - .025) * math.sin(am)))), 'car_ticks')
    b.done(f'{C.R}.brake_{i}', C.root, pivot=tuple(c), part=f'brake_{i}', axis='z', wheel=i, steer=int(steer))
    return wo

# ================================================================ Innenraum
def steering(C, hub, rad=.175):
    st = Kit('steer'); a = C.col_tilt; M_ = Matrix.Translation(Vector(hub)) @ Matrix.Rotation(a, 4, 'Y')
    parts = [(torus(rad, .017, seg=30, seg2=7, axis='Z'), C.wheel_mat),
             (torus(rad, .0022, at=(0, 0, .016), seg=30, seg2=3, axis='Z'), C.stitch),
             (CY(.052, .05, (0, 0, -.01), seg=16), 'car_lea_blk'),
             (CY(.03, .004, (0, 0, .041), seg=12), 'chrome'),
             (CY(.022, .005, (0, 0, .042), seg=12), C.paint),
             (box(.022, .006, .012, at=(rad, 0, -.006)), C.stitch)]
    for bm, m_ in parts: st(XF(bm, M_), m_)
    for ang in (PI / 2, -PI / 2, PI):
        bm = bar((math.cos(ang) * .045, math.sin(ang) * .045, 0), (math.cos(ang) * (rad - .01), math.sin(ang) * (rad - .01), -.008), .042 if ang != PI else .03, .016, nh=(0, 0, 1))
        st(XF(bm, M_), C.trim if ang != PI else 'car_lea_blk', bev=(.004, 1))
    if C.paddles:
        for sg in (-1, 1): st(XF(box(.07, .012, .1, at=(.02, sg * .1, -.06)), M_), 'car_alu', bev=(.003, 1))
    for sg in (-1, 1):
        for zz in (.012, .03): st(XF(CY(.006, .005, (zz - .02, sg * .075, .03), seg=6), M_), 'car_alu')
    return st.done(f'{C.R}.steer', C.root, pivot=tuple(hub), rot=(0, a, 0), part='steer', axis='z')

def seat(k, C, hx, hy, hz, w=.52, style='sport', lea=None, lea2=None, base=True, recline=.36, head=True):
    lea = lea or C.lea; lea2 = lea2 or C.lea2; st_ = C.stitch; out = []
    wi = w * .56
    def add(bm, m_, bev=None, back=False): out.append((bm, m_, bev, back))
    # Sitzfläche: Mittelbahn, Wangen, Nähte
    add(BX(-.06, .40, -wi / 2, wi / 2, -.15, -.05), lea, (.022, 2))
    for sg in (-1, 1):
        add(BX(-.08, .42, sg * wi / 2, sg * (w / 2), -.16, -.02 if style == 'sport' else -.04), lea2, (.026, 2))
        add(BX(-.04, .38, sg * wi / 2 - .002, sg * wi / 2 + .002, -.0515, -.047), st_)
    for xx in (.05, .17, .29): add(BX(xx - .0012, xx + .0012, -wi / 2 + .01, wi / 2 - .01, -.0508, -.0485), st_)
    if style == 'quilt':
        for yy in (-wi / 6, wi / 6): add(BX(-.03, .37, yy - .0012, yy + .0012, -.0508, -.0485), st_)
    # Lehne (senkrecht gebaut, dann geneigt)
    add(BX(-.2, -.1, -wi / 2, wi / 2, -.04, .56), lea, (.022, 2), True)
    for sg in (-1, 1):
        add(BX(-.21, -.06 if style == 'sport' else -.08, sg * wi / 2, sg * (w / 2), -.04, .5 if style == 'sport' else .54), lea2, (.026, 2), True)
        add(BX(-.1015, -.0985, sg * wi / 2 - .002, sg * wi / 2 + .002, 0, .52), st_, None, True)
    for zz in (.1, .22, .34, .46): add(BX(-.1008, -.0985, -wi / 2 + .01, wi / 2 - .01, zz - .0012, zz + .0012), st_, None, True)
    if style == 'quilt':
        for yy in (-wi / 6, wi / 6): add(BX(-.1008, -.0985, yy - .0012, yy + .0012, .02, .52), st_, None, True)
    if head:
        if style == 'sport':
            add(BX(-.21, -.11, -w * .3, w * .3, .55, .78), lea2, (.03, 2), True)
            add(BX(-.212, -.108, -w * .1, w * .1, .62, .68), 'car_gap', None, True)          # Gurtdurchlass
            add(BX(-.1095, -.1065, -w * .18, w * .18, .70, .72), st_, None, True)
        else:
            for sg in (-1, 1): add(rod((-.17, sg * .08, .55), (-.17, sg * .08, .64), .006, 6), 'car_alu', None, True)
            add(BX(-.22, -.11, -w * .28, w * .28, .63, .8), lea, (.035, 2), True)
    piv = (-.13, 0, -.04)
    for bm, m_, bev, back in out:
        if back: R(bm, -recline, 'Y', cent=piv)
        k(move(bm, (hx, hy, hz)), m_, bev=bev)
    if base:
        k(BX(hx - .05, hx + .36, hy - w * .38, hy + w * .38, C.zfloor, hz - .15), 'car_trim', bev=(.01, 1))
        for sg in (-1, 1): k(BX(hx - .25, hx + .45, hy + sg * .18 - .012, hy + sg * .18 + .012, C.zfloor, C.zfloor + .03), 'gun_steel', bev=(.003, 1))
        k(BX(hx + .1, hx + .2, hy + w / 2 + .005, hy + w / 2 + .02, hz - .14, hz - .1), 'car_trim', bev=(.004, 1))   # Verstellhebel

def dial(k, c, r_, n=9, a0=-2.4, a1=2.4, needle=.6):
    """Rundinstrument auf einer Fläche, Blickrichtung −x (zum Fahrer)."""
    c = Vector(c)
    k(CY(r_, .008, c + Vector((.004, 0, 0)), 'X', seg=20), 'car_dial')
    k(torus(r_, .0045, at=tuple(c), seg=20, seg2=4, axis='X'), 'car_alu')
    for i in range(n):
        a = a0 + (a1 - a0) * i / (n - 1)
        k(box(.002, .004, r_ * .22, at=tuple(c + Vector((-.001, math.sin(a) * r_ * .7, math.cos(a) * r_ * .7 - r_ * .11)))), 'car_ticks')
    a = needle; p = c + Vector((-.003, 0, 0))
    k(bar(p, p + Vector((0, math.sin(a) * r_ * .78, math.cos(a) * r_ * .78)), .005, .002, nh=(-1, 0, 0)), 'car_needle')
    k(CY(r_ * .12, .006, p + Vector((-.002, 0, 0)), 'X', seg=8), 'car_alu')

def dashboard(k, C):
    xc, zf = C.x_c, C.zfloor; P = C.rp(C.x_c - .3); zt = C.zshf(xc) - .01; xf = xc - C.dash_d
    wd = C.sy(P, P.zsh) - .095; hy = C.hip[1]
    pts = [(xc + .01, zt - .03), (xf + .11, zt + .012), (xf + .025, zt - .015), (xf, zt - .1), (xf + .035, zt - .3), (xf + .16, zt - .37),
           (xc - .03, zf + .26), (xc + .01, zf + .26)]
    k(plate(pts, (0, -wd, 0), (1, 0, 0), (0, 0, 1), (0, 1, 0), 2 * wd), C.dash_mat, bev=(.018, 2))
    # Zierleiste über die ganze Breite
    k(BX(xf - .006, xf + .004, -wd + .02, wd - .02, zt - .175, zt - .13), C.trim, bev=(.004, 1))
    k(BX(xf - .007, xf - .005, -wd + .03, wd - .03, zt - .128, zt - .125), 'chrome')
    # Lüftungsdüsen
    for yy in (-wd + .1, -.11, .11, wd - .1):
        k(BX(xf - .008, xf + .01, yy - .065, yy + .065, zt - .118, zt - .062), 'car_trim', bev=(.005, 1))
        for zz in lin(zt - .108, zt - .072, 4): k(BX(xf - .012, xf - .006, yy - .058, yy + .058, zz - .003, zz + .003), 'car_alu')
    # Instrumententräger über dem Lenkrad
    k(BX(xf - .02, xf + .13, hy - .17, hy + .17, zt - .07, zt + .045), C.dash_mat, bev=(.02, 2))
    k(BX(xf - .021, xf - .018, hy - .165, hy + .165, zt - .065, zt + .04), 'car_dial')
    if C.cluster == 'analog':
        for dy, nd in ((-.075, .4), (.075, -1.2)): dial(k, (xf - .026, hy + dy, zt - .012), .046, needle=nd)
        k(BX(xf - .024, xf - .02, hy - .022, hy + .022, zt - .04, zt + .02), 'car_screen')
    else:
        k(BX(xf - .024, xf - .02, hy - .15, hy + .15, zt - .055, zt + .03), 'car_screen')
        for dy in (-.08, .08): k(torus(.036, .003, at=(xf - .026, hy + dy, zt - .012), seg=18, seg2=3, axis='X'), 'car_ticks')
    # Mittelbildschirm
    sw_ = .13 if C.screen == 'small' else .17
    k(BX(xf - .012, xf + .002, -sw_, sw_, zt - .055 if C.screen != 'top' else zt + .02, zt - .002 if C.screen != 'top' else zt + .13), 'car_gloss', bev=(.006, 1))
    k(BX(xf - .0135, xf - .011, -sw_ + .01, sw_ - .01, zt - .05 if C.screen != 'top' else zt + .028, zt - .007 if C.screen != 'top' else zt + .122), 'car_screen')
    # Handschuhfach-Fuge, Startknopf, Warnblinker
    gy = -wd * .55
    for zz in (zt - .2, zt - .3): k(BX(xf + .028, xf + .036 if zz < zt - .25 else xf + .006, gy - .2, gy + .2, zz - .0015, zz + .0015), 'car_gap')
    k(CY(.012, .01, (xf - .006, hy - .2, zt - .2), 'X', seg=12), 'car_cal_r')
    k(BX(xf - .009, xf, -.02, .02, zt - .195, zt - .18), 'car_cal_r')
    # Lenksäule
    k(rod((xf + .05, hy, zt - .14), C.wheel_hub, .035, 10), 'car_trim')
    # Pedale
    zp = zf + .05; px = xc - .12
    for dy in ((-.13, -.02, .1) if C.manual else (-.06, .08)):
        k(bar((px - .03, hy + dy, zp), (px + .01, hy + dy, zp + .11), .05 if dy != .08 else .09, .012, nh=(-1, 0, .3)), 'car_alu', bev=(.003, 1))
        k(rod((px + .01, hy + dy, zp + .11), (px + .05, hy + dy, zp + .3), .008, 6), 'car_trim')
    k(BX(px - .02, px + .06, hy - .28, hy - .2, zf, zf + .09), 'car_trim', bev=(.008, 1))       # Fußstütze
    for yy in (hy, -hy): k(BX(xc - .55, xc - .12, yy - .19, yy + .19, zf, zf + .006), 'car_trim', bev=(.004, 1))   # Fußmatten

def console(k, C):
    xf = C.x_c - C.dash_d; zt = C.zshf(C.x_c) - .01; hx, hy, hz = C.hip; zf = C.zfloor; cw = .095
    pts = [(xf + .04, zt - .27), (xf + .04, zf), (hx - .3, zf), (hx - .3, hz + .15), (hx - .02, hz + .15), (hx + .03, hz + .09), (xf - .06, zt - .27)]
    k(plate(pts, (0, -cw, 0), (1, 0, 0), (0, 0, 1), (0, 1, 0), 2 * cw), C.lea2, bev=(.015, 2))
    k(plate([(hx - .29, hz + .15), (hx - .03, hz + .15), (hx - .03, hz + .18), (hx - .29, hz + .18)], (0, -cw - .005, 0), (1, 0, 0), (0, 0, 1), (0, 1, 0), 2 * cw + .01), C.lea, bev=(.012, 2))   # Armlehne
    for sg in (-1, 1): k(BX(hx - .28, hx - .04, sg * (cw + .006) - .0015, sg * (cw + .006) + .0015, hz + .163, hz + .167), C.stitch)
    # Zierblende oben mit Schalthebel, Becherhaltern, Drehknopf
    zz0 = hz + .09; zz1 = zt - .27; x0, x1 = hx + .03, xf - .06
    top = lambda t: (x0 + (x1 - x0) * t, zz0 + (zz1 - zz0) * t)
    a, b = top(.0), top(1.0)
    k(bar((a[0], 0, a[1] + .004), (b[0], 0, b[1] + .004), 2 * cw - .02, .008, nh=(-(b[1] - a[1]), 0, (b[0] - a[0]))), C.trim, bev=(.003, 1))
    g = top(.55); k(rod((g[0], 0, g[1]), (g[0] - .03, 0, g[1] + .12), .009, 8), 'chrome' if C.manual else 'car_trim')
    if C.manual:
        k(dome(.028, at=(g[0] - .03, 0, g[1] + .115), seg=12, rings=5, h=.05), 'car_gloss')
        k(cyl(.04, .03, at=(g[0], 0, g[1]), seg=10, r2=.015), 'car_lea_blk')      # Schaltsack
    else:
        k(BX(g[0] - .07, g[0] + .03, -.028, .028, g[1] + .1, g[1] + .14), C.lea, bev=(.012, 2))
        k(BX(g[0] - .04, g[0] + .0, -.03, .03, g[1] + .135, g[1] + .142), 'chrome')
    for t in (.2, .32):
        p = top(t); k(CY(.033, .01, (p[0], -.045 if t < .3 else .045, p[1] + .005), seg=14), 'car_gap')
        k(torus(.034, .003, at=(p[0], -.045 if t < .3 else .045, p[1] + .01), seg=14, seg2=3, axis='Z'), 'chrome')
    p = top(.8); k(CY(.022, .02, (p[0], 0, p[1] + .01), seg=14), 'car_alu', bev=(.003, 1))
    for dy in (-.05, -.025, .025, .05): k(BX(p[0] - .012, p[0] + .012, dy - .009, dy + .009, p[1] + .006, p[1] + .014), 'car_trim', bev=(.002, 1))

def door_card_thin(k, C, sd):
    """Innenverkleidung der dünnen Tür (door_thin): Armlehne mit Naht und Fensterhebern, Türöffner in Griffmulde,
    Lautsprecher, Carbon-Einlage mit Alu-Rahmen, Zugschlaufe – alles auf der Innenfläche C.y_in."""
    out = (0, -sd, 0); Fi = lambda x, z: (x, sd * C.y_in(x, z), z)
    x0, x1 = C.xd1 + G + .04, C.xd0 - G - .05
    z7 = lambda x: C.ring(x, True)[7][1]; zs = lambda x: C.zshf(x)
    za = C.zdb + (C.zshf((x0 + x1) / 2) - C.zdb) * .56
    # Armlehne: Polster als Loft entlang x (oben fast waagerecht, unten schräg zur Wand), Enden verjüngt
    xa, xb = x0 + .1, x0 + .62; zl, zh = za - .045, za + .022; rings = []
    for i, x in enumerate(lin(xa, xb, 9)):
        f = 1 - .55 * (abs(i - 4) / 4) ** 4
        wl, wa, wh = C.y_in(x, zl), C.y_in(x, za), C.y_in(x, zh)
        pr = [(wl + .004, zl), (wl - .03 * f, zl + .012), (wa - .058 * f, za + .002), (wh - .06 * f, zh - .006), (wh - .052 * f, zh), (wh + .004, zh)]
        rings.append([Vector((x, sd * y, z)) for y, z in pr])
    k(loft(rings, True, True), C.lea, sharp=50)
    xm_ = (xa + xb) / 2; wh = C.y_in(xm_, zh)
    k(rod((xa + .04, sd * (wh - .046), zh + .0012), (xb - .04, sd * (wh - .046), zh + .0012), .0022, 4), C.stitch)          # Naht
    for j, dx in enumerate((.07, .115)):                                                                                       # Fensterheber
        x = xb - dx; w_ = C.y_in(x, zh)
        k(BX(x - .016, x + .016, sd * (w_ - .042), sd * (w_ - .02), zh - .002, zh + .007), 'car_alu', bev=(.002, 1))
    # Griffmulde mit Türöffner (über dem vorderen Ende der Armlehne)
    xg = xb + .08; zg = za + .09
    k(patch(Fi, xg - .07, xg + .07, zg - .028, zg + .028, 4, 2, .0015, out), 'car_gap')
    k(slab(Fi, xg - .055, xg + .045, zg - .009, zg + .009, 4, 1, .002, .016, out), 'car_alu')
    k(slab(Fi, xg + .035, xg + .05, zg - .016, zg + .016, 1, 1, .002, .02, out), 'car_alu')
    # Lautsprecher vorn unten
    xs_ = x1 - .14; zs_ = (z7(xs_) + za) / 2 + .02; p, n = _pn(Fi, xs_, zs_, out); Mx = frame_at(p, n)
    k(XF(cyl(.066, .006, seg=20, axis='X'), Mx), 'car_trim', bev=(.002, 1))
    k(XF(cyl(.056, .009, seg=20, axis='X'), Mx), 'car_gap')
    k(XF(torus(.058, .004, at=(.009, 0, 0), seg=20, seg2=3, axis='X'), Mx), 'car_alu')
    for dz in lin(-.04, .04, 5):
        w_ = math.sqrt(max(0, .05 ** 2 - dz * dz))
        k(XF(BX(.009, .012, -w_, w_, dz - .003, dz + .003), Mx), 'car_trim')
    d_ = dome(.016, seg=10, rings=3, h=.008); R(d_, PI / 2, 'Y'); move(d_, (.012, 0, 0)); k(XF(d_, Mx), 'car_alu')
    # Carbon-Einlage (heller gewebt) mit Alu-Rahmen zwischen Armlehne und Brüstung
    ca, cb = x0 + .1, xg - .1; zc0, zc1 = zh + .03, min(zs(ca), zs(cb)) - .065
    k(slab(Fi, ca, cb, zc0, zc1, 8, 2, .0005, .004, out), 'car_carbon2')
    for a, b, c_, d in ((ca - .006, cb + .006, zc0 - .006, zc0), (ca - .006, cb + .006, zc1, zc1 + .006), (ca - .006, ca, zc0, zc1), (cb, cb + .006, zc0, zc1)):
        k(slab(Fi, a, b, c_, d, max(1, int((b - a) / .1)), 1, .0005, .006, out), 'car_alu')
    # Lederpolster unter der Brüstung mit Ziernaht
    k(slab(Fi, x0, x1, zc1 + .02, zs(x1) - .045, 10, 1, .0005, .008, out), C.lea)
    # Zugschlaufe zum Herunterziehen der Flügeltür (hinten oben)
    xz = x0 + .03
    k(slab(Fi, xz, xz + .028, za + .07, zc1 + .015, 1, 3, .006, .011, out), 'car_cal_r')
    for zz in (za + .07, zc1 + .015): k(slab(Fi, xz - .004, xz + .032, zz - .008, zz + .006, 1, 1, .004, .014, out), 'car_alu')

def kick_plate(k, C, sd, txt):
    """Alu-Einstiegsleiste mit Schriftzug auf der breiten Schwellerauflage (nur bei dünnen Türen)."""
    xa, xb = C.xd1 + .05, C.xd0 - .1
    def Fs(x, y):
        S_ = C.sill(x); return (x, sd * y, S_[0][1])
    ya = lambda x: C.sill(x)[1][0] + .025
    yb = lambda x: C.sill(x)[0][0] - C.thin - .02
    y0, y1 = max(ya(xa), ya(xb)), min(yb(xa), yb(xb)); yc = (y0 + y1) / 2; y0, y1 = yc - .04, yc + .04
    k(slab(Fs, xa, xb, y0, y1, 8, 1, .0, .003, (0, 0, 1)), 'car_rim_g')
    for yy in (y0 + .008, y1 - .008): k(slab(Fs, xa + .02, xb - .02, yy - .0015, yy + .0015, 8, 1, .003, .0042, (0, 0, 1)), 'car_red')
    xm = (xa + xb) / 2; zm_ = C.sill(xm)[0][1]; sl_ = (C.sill(xm + .1)[0][1] - C.sill(xm - .1)[0][1]) / .2
    t = text_bm(txt, height=.024, font='futura', extrude=.0012); R(t, PI, 'Z'); R(t, PI / 2, 'X')
    if sd < 0: R(t, PI, 'Z')
    R(t, -math.atan(sl_), 'Y'); k(move(t, (xm, sd * (y0 + y1) / 2, zm_ + .0042)), 'car_alu')

def door_card(k, C, sd):
    """Türverkleidung innen (am Türteil): Armlehne, Griffschale, Lautsprecher, Fensterheber."""
    if C.thin: return door_card_thin(k, C, sd)
    x0, x1 = C.xd1 + .08, C.xd0 - .12; xm = (x0 + x1) / 2; P = C.rp(xm); ysh = C.sy(P, P.zsh)
    yi = ysh - .088; za = C.zdb + (P.zsh - C.zdb) * .55
    s = sd
    k(BX(x0 + .05, x1 - .02, s * (yi - .06), s * (yi + .004), za - .03, za + .02), C.lea, bev=(.015, 2))     # Armlehne
    k(BX(x0 + .06, x1 - .03, s * (yi - .058), s * (yi - .055), za + .004, za + .008), C.stitch)
    k(BX(x1 - .2, x1 - .08, s * (yi - .03), s * (yi + .002), za + .05, za + .085), 'chrome', bev=(.006, 1))          # Türöffner
    k(BX(x0 + .1, x0 + .34, s * (yi - .045), s * (yi - .02), za + .022, za + .026), 'car_trim')                    # Fensterheber
    for xx in (x0 + .14, x0 + .2, x0 + .26): k(BX(xx - .018, xx + .018, s * (yi - .05), s * (yi - .03), za + .02, za + .03), 'car_alu', bev=(.002, 1))
    zsp = C.zdb + .1
    k(CY(.07, .012, (x1 - .16, s * (yi + .002), zsp), 'Y', seg=16), 'car_trim', bev=(.003, 1))
    k(torus(.07, .004, at=(x1 - .16, s * (yi - .01), zsp), seg=16, seg2=3, axis='Y'), 'car_alu')
    k(BX(x0 + .02, x1 - .02, s * (yi - .006), s * (yi + .002), za + .1, za + .104), C.trim)

# ================================================================ Außen: Lampen, Grill, Kennzeichen, Fugen, Anbauteile
def corner_F(C, sd, front=True):
    """Flanke um die gerundete Ecke vorn/hinten: u = Winkel φ (0 = Seite, π/2 = Stirn), v = z."""
    if front: X = lambda ph: C.xn - C.Rf + C.Rf * math.sin(ph)
    else: X = lambda ph: C.xt + C.Rr - C.Rr * math.sin(ph)
    return lambda ph, z: (X(ph), sd * C.side(X(ph), z), z)

def side_F(C, sd): return lambda x, z: (x, sd * C.side(x, z), z)
def top_F(C): return lambda x, y: (x, y, C.top_z(x, y))
def roof_F(C): return lambda x, y: (x, y, C.gtop(x, y))
def cap_F(C, front=True):
    x0 = C.xn if front else C.xt
    return lambda y, z: (x0, y, z)

def sub(F, u0, u1, za, zb):
    """Lampenform: u ∈ [0,1] → F-Parameter zwischen u0 und u1, v ∈ [0,1] zwischen za(u) und zb(u)."""
    return lambda u, v: F(u0 + (u1 - u0) * u, za(u) + (zb(u) - za(u)) * v)

def lampshape(F, u0, u1, z0a, z0b, z1a, z1b):
    return sub(F, u0, u1, lambda u: z0a + (z0b - z0a) * u, lambda u: z1a + (z1b - z1a) * u)

def lamp(k, L, out, nu=10, nv=3, kind='head', style=None, frame='car_trim'):
    """Leuchte auf einer Fläche L(u, v), u, v ∈ [0, 1]: Gehäuse, Reflektoren/Projektoren, LED-Leisten, Klarglas, Rahmen. Gibt die Mitte zurück."""
    style = style or {}
    if kind == 'head':
        k(patch(L, 0, 1, 0, 1, nu, nv, .0015, out), 'car_gloss')
        for u in style.get('proj', (.3, .62)):
            p, n = _pn(L, u, .5, out); Mx = frame_at(p, n)
            k(XF(cyl(.034, .006, seg=16, r2=.02, axis='X'), Mx), 'car_refl')
            k(XF(cyl(.016, .006, at=(.004, 0, 0), seg=12, axis='X'), Mx), 'car_gloss')
            b_ = dome(.013, seg=12, rings=3, h=.007); R(b_, PI / 2, 'Y'); move(b_, (.006, 0, 0)); k(XF(b_, Mx), 'car_led')
        for ua, ub, va, vb in style.get('led', ((.05, .95, .08, .22),)):
            k(slab(L, ua, ub, va, vb, max(2, int(nu * (ub - ua))), 1, .0015, .0055, out), 'car_led')
        for ua, ub, va, vb in style.get('amber', ((.82, .97, .3, .7),)):
            k(slab(L, ua, ub, va, vb, 2, 1, .0015, .005, out), 'car_amber')
    else:
        k(patch(L, 0, 1, 0, 1, nu, nv, .0015, out), 'car_tail_d')
        for ua, ub, va, vb in style.get('bars', ((.04, .96, .3, .5), (.04, .96, .62, .78))):
            k(slab(L, ua, ub, va, vb, max(2, int(nu * (ub - ua))), 1, .0015, .006, out), 'car_tail')
        for ua, ub, va, vb in style.get('rev', ()):
            k(slab(L, ua, ub, va, vb, 2, 1, .0015, .005, out), 'car_refl')
    k(slab(L, 0, 1, 0, 1, nu, nv, .0012, .011, out), 'car_lens')
    if frame:
        for a, b, c_, d in ((-.025, 1.025, -.09, 0), (-.025, 1.025, 1, 1.09), (-.025, 0, 0, 1), (1, 1.025, 0, 1)):
            k(slab(L, a, b, c_, d, max(1, int(nu * (b - a))), 1, .0005, .006, out), frame)
    p, n = _pn(L, .5, .5, out)
    return p + n * .012

def frame_loop(k, o, u, v, n, outer, inner, d, mat, bev=None):
    """Rahmen zwischen zwei gleich langen 2D-Umrissen (Ebene o + a·u + b·v), Tiefe d entlang n."""
    o, u, v, n = map(Vector, (o, u, v, n)); bm = bmesh.new()
    P = lambda a, b, dd: bm.verts.new(o + u * a + v * b + n * dd)
    oa = [P(a, b, 0) for a, b in outer]; ob = [P(a, b, d) for a, b in outer]; ia = [P(a, b, 0) for a, b in inner]; ib = [P(a, b, d) for a, b in inner]
    m = len(outer)
    for i in range(m):
        j = (i + 1) % m
        bm.faces.new((ob[i], ob[j], ib[j], ib[i])); bm.faces.new((oa[i], oa[j], ob[j], ob[i])); bm.faces.new((ia[i], ib[i], ib[j], ia[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); k(bm, mat, bev=bev)

def grille(k, C, x0, yc, zc, w, h, rad, pattern='hex', frame='chrome', base='car_gloss', front=True, fw=.022, depth=.02, cell=.042):
    """Kühlergrill / Lufteinlass auf der Stirnfläche (Ebene x = x0): Rahmen, dunkler Grund, Waben/Lamellen."""
    sg = 1 if front else -1; n = (sg, 0, 0); u = (0, -sg, 0) if front else (0, sg, 0); v = (0, 0, 1)
    o = (x0, yc, zc)
    k(plate(rrect(w, h, rad, 3), o, u, v, n, .004), base)
    if frame: frame_loop(k, (x0 + sg * .002, yc, zc), u, v, n, rrect(w + 2 * fw, h + 2 * fw, rad + fw, 3), rrect(w, h, rad, 3), depth, frame, bev=None)
    iw, ih = w / 2 - .01, h / 2 - .01
    if pattern == 'hex':
        rr_ = cell * .5; dx = cell * 1.0; dz = cell * .87; row = 0; z = -ih + rr_ * .8
        while z < ih - rr_ * .6:
            off = dx / 2 if row % 2 else 0; yy = -iw + rr_ + off
            while yy < iw - rr_ * .8:
                bm = cyl(rr_ * .82, depth * .6, seg=6, axis='X'); R(bm, PI / 6, 'X')
                k(move(bm, (x0 + (0 if front else -depth * .6), yc + yy, zc + z)), 'car_trim' if base == 'car_gloss' else 'car_gloss')
                yy += dx
            z += dz; row += 1
    elif pattern == 'hbars':
        for z in lin(-ih + .012, ih - .012, max(2, int(h / .034))):
            k(box(depth * .8, 2 * iw, .009, at=(x0 + sg * depth * .3, yc, zc + z - .0045)), frame or 'car_trim', bev=(.002, 1))
    elif pattern == 'vbars':
        for yy in lin(-iw + .012, iw - .012, max(3, int(w / .045))):
            k(box(depth * .8, .01, 2 * ih, at=(x0 + sg * depth * .3, yc + yy, zc - ih)), frame or 'car_trim', bev=(.002, 1))
    elif pattern == 'mesh':
        for z in lin(-ih + .01, ih - .01, max(2, int(h / .028))):
            k(box(depth * .5, 2 * iw, .004, at=(x0 + sg * depth * .2, yc, zc + z - .002)), 'car_trim')
        for yy in lin(-iw + .01, iw - .01, max(3, int(w / .028))):
            k(box(depth * .5, .004, 2 * ih, at=(x0 + sg * depth * .2, yc + yy, zc - ih)), 'car_trim')

def plate_num(k, C, front=True, zc=.4):
    """Kennzeichen (fiktiv) mit Halter auf der Stirn-/Heckfläche."""
    sg = 1 if front else -1; x0 = (C.xn if front else C.xt) + sg * .004
    W, H = .52, .112
    k(box(.012, W + .03, H + .03, at=(x0 + sg * .004, 0, zc - H / 2 - .015)), 'car_trim', bev=(.004, 1))
    k(box(.004, W, H, at=(x0 + sg * .011, 0, zc - H / 2)), 'car_plate')
    yb = -W / 2 + .02 if front else W / 2 - .02
    k(box(.002, .04, H - .006, at=(x0 + sg * .0135, yb if front else -yb, zc - H / 2 + .003)), 'car_plate_b')
    t = text_bm(C.plate, height=.075, width=W - .1, font='din'); R(t, PI / 2 if front else -PI / 2, 'Z')
    k(move(t, (x0 + sg * .0138, .02 if front else -.02, zc)), 'car_trim')
    for yy in (-W / 2 + .05, W / 2 - .05): k(CY(.006, .004, (x0 + sg * .0145, yy, zc + H / 2 - .015), 'X', seg=6), 'chrome')

def badge_text(k, C, txt, x0, y, z, h, front=False, mat='chrome', font='futura'):
    sg = 1 if front else -1; t = text_bm(txt, height=h, font=font, extrude=.003); R(t, PI / 2 if front else -PI / 2, 'Z')
    k(move(t, (x0 + sg * .002, y, z)), mat)

def emblem(k, x0, z, front=True, r_=.035, mat='chrome', inner='car_gloss'):
    """Fiktives Markenzeichen: Raute im Ring."""
    sg = 1 if front else -1
    k(torus(r_, .0045, at=(x0 + sg * .004, 0, z), seg=20, seg2=4, axis='X'), mat)
    k(CY(r_ - .002, .004, (x0 + sg * .002, 0, z), 'X', seg=20), inner)
    k(plate([(0, r_ * .7), (r_ * .45, 0), (0, -r_ * .7), (-r_ * .45, 0)], (x0 + sg * .0045, 0, z), (0, 1, 0), (0, 0, 1), (sg, 0, 0), .003), mat)

def groove(k, F, u0, u1, v0, v1, nu, nv, out, mat='car_gap', off=.0011):
    k(patch(F, u0, u1, v0, v1, nu, nv, off, out), mat)

def mirror(k, C, sd, x0, at_belt=True):
    """Außenspiegel: Fuß am Türdreieck, Arm, Gehäuse in Wagenfarbe, Spiegelglas, Blinker."""
    P = C.rp(x0); ysh = C.sy(P, P.zsh); zb = P.zsh
    base = Vector((x0, sd * (ysh - .01), zb + .005)); hc = Vector((x0 + .035, sd * min(ysh + .115, 1.02 - .1), zb + .1))
    k(BX(x0 - .07, x0 + .05, sd * (ysh - .05), sd * (ysh + .005), zb - .01, zb + .05), 'car_gloss', bev=(.008, 1))
    k(bar(base + Vector((0, 0, .03)), hc - Vector((0, sd * .05, .01)), .035, .018, nh=(0, 0, 1)), C.mirror_mat, bev=(.006, 1))
    hb = BX(hc.x - .05, hc.x + .06, hc.y - .1, hc.y + .1, hc.z - .055, hc.z + .055); k(hb, C.mirror_mat, bev=(.03, 2))
    k(BX(hc.x - .053, hc.x - .049, hc.y - .085, hc.y + .085, hc.z - .043, hc.z + .043), 'car_mirror')
    k(BX(hc.x + .02, hc.x + .061, sd * (abs(hc.y) + .04) - .03 * sd, sd * (abs(hc.y) + .095), hc.z - .05, hc.z - .035), 'car_amber')
    return hc

def handle(k, C, sd, x, z, style='flush'):
    F = side_F(C, sd); out = (0, sd, 0)
    k(patch(F, x - .085, x + .085, z - .02, z + .02, 6, 1, .0012, out), 'car_gap')
    k(slab(F, x - .075, x + .075, z - .012, z + .012, 6, 1, .0005, .011 if style != 'flush' else .006, out), 'chrome' if style != 'paint' else C.paint)
    if style == 'paint': k(slab(F, x + .045, x + .065, z - .008, z + .008, 1, 1, .006, .008, out), 'chrome')

def wipers(k, C):
    xb = C.x_c - .05
    for y0, L_ in ((-.42, .58), (.06, .5)):
        y1 = y0 + L_; zz = lambda y: C.gtop(xb, y) + .012
        k(bar((xb, y0, zz(y0)), (xb, y1, zz(y1)), .02, .012, nh=(-.35, 0, 1)), 'car_trim', bev=(.002, 1))
        k(bar((xb + .01, y0 + .02, zz(y0) + .004), (xb + .01, y1 - .02, zz(y1) + .004), .006, .008, nh=(-.35, 0, 1)), 'rubber')
        k(rod((C.x_c - .015, y0 + .03, C.gtop(C.x_c - .015, y0) + .005), (xb + .005, (y0 + y1) / 2, zz((y0 + y1) / 2) + .012), .006, 6), 'car_trim')
        k(CY(.014, .02, (C.x_c - .015, y0 + .03, C.gtop(C.x_c - .015, y0)), seg=8), 'car_trim')

def cowl(k, C):
    yb, zb_, ye, ze, zc = C.gparams(C.x_c - .03); yl = ye - C.pw + .01
    F = roof_F(C)
    k(slab(F, C.x_c - .065, C.x_c + .002, -yl, yl, 3, 12, .0005, .009, (0, 0, 1)), 'car_trim')
    for yy in lin(-yl + .05, yl - .05, 14): k(slab(F, C.x_c - .055, C.x_c - .01, yy - .008, yy + .008, 1, 1, .009, .0115, (0, 0, 1)), 'car_gap')

def interior_top(k, C):
    """Innenspiegel, Sonnenblenden, Dachkonsole."""
    x = C.x_wt - .07; zc = C.gtop(x, 0) - .03
    k(rod((x + .03, 0, zc), (x - .02, 0, zc - .06), .008, 6), 'car_trim')
    k(BX(x - .045, x - .01, -.13, .13, zc - .1, zc - .045), 'car_trim', bev=(.012, 2))
    k(BX(x - .047, x - .044, -.12, .12, zc - .095, zc - .05), 'car_mirror')
    for sg in (-1, 1):
        yv = sg * .35; zv = C.gtop(x, yv) - .035
        k(BX(x - .17, x - .01, yv - .17, yv + .17, zv - .02, zv), C.head, bev=(.008, 1))
    k(BX(x - .2, x - .04, -.1, .1, zc - .03, zc + .005), 'car_trim', bev=(.01, 1))
    k(BX(x - .17, x - .07, -.06, .06, zc - .033, zc - .029), 'car_ticks')

def underbody(k, C):
    zb = C.zbf(0) + .002; hw = C.hwb(0) - C.in_lo - .2
    k(BX(C.xr + .5, C.xf - .5, -.09, .09, zb - .002, zb + .06), 'car_under', bev=(.01, 1))               # Tunnel
    for xx in (C.xf, C.xr):
        k(BX(xx - .2, xx + .2, -hw + .1, hw - .1, zb + .01, zb + .1), 'car_under', bev=(.015, 1))         # Achsträger
        k(rod((xx, -hw + .05, zb + .2), (xx, hw - .05, zb + .2), .03, 8), 'gun_metal')                    # Antriebswelle/Stabi
    k(BX(C.xr + .45, C.xr + 1.0, -.45, .45, zb, zb + .14), 'car_under', bev=(.02, 1))                     # Tank
    for xx in lin(C.xr + .6, C.xf - .6, 5): k(BX(xx - .02, xx + .02, -hw, hw, zb - .004, zb + .02), 'car_trim')   # Querstreben

def exhaust(k, C, tips):
    """Endrohre: tips = [(y, z, r, form)], form 'round' | 'oval' | 'square'. Leitung unter dem Wagen bis zum Mittelschalldämpfer."""
    marks = []
    zb = C.zbf(C.xr) + .02
    for i, (y, z, r_, kind) in enumerate(tips):
        xe = C.xt - .025; x0 = C.xt + .25
        if kind == 'square':
            k(BX(xe, x0, y - r_, y + r_, z - r_ * .7, z + r_ * .7), 'chrome', bev=(.008, 2)); k(BX(xe - .002, xe + .04, y - r_ + .006, y + r_ - .006, z - r_ * .7 + .006, z + r_ * .7 - .006), 'car_gap')
        else:
            sc = (1, 1, .65) if kind == 'oval' else (1, 1, 1)
            t = CY(r_, x0 - xe, ((xe + x0) / 2, 0, 0), 'X', seg=16); bmesh.ops.scale(t, vec=sc, verts=t.verts); k(move(t, (0, y, z)), 'chrome', bev=(.004, 1))
            t = CY(r_ - .006, .05, (xe + .02, 0, 0), 'X', seg=16); bmesh.ops.scale(t, vec=sc, verts=t.verts); k(move(t, (-.002, y, z)), 'car_gap')
        k(tube([(x0 - .02, y, z), (x0 + .2, y * .9, zb), (C.xr - .2, y * .6, zb - .01), (C.xr + .4, y * .3, zb)], .03, 8), 'gun_metal')
        marks.append((f'm_exhaust_{i}', (xe, y, z)))
    k(BX(C.xr - .55, C.xr - .15, -.4, .4, zb - .03, zb + .1), 'gun_metal', bev=(.03, 2))               # Endschalldämpfer
    return marks

# ================================================================ Zusammenbau je Auto
def build_car(C):
    hx, hy, hz = C.hip
    r = C.root = root(C.R, kind='car', id=C.id, plate=C.plate, cost=C.cost, wheelbase=round(C.xf - C.xr, 3), track=C.trf, track_r=C.trr,
                      wheel_r=C.rf, wheel_r_r=C.rr, drive=C.drive, doors=C.door)
    r['name'] = C.name
    F = Faces(); C.build_body(F); C.build_gh(F)
    kb, kg = Kit('b'), Kit('g'); kd = {'l': Kit('dl'), 'r': Kit('dr')}; kdg = {'l': Kit('gl'), 'r': Kit('gr')}
    C.kb, C.kd = kb, kd
    for (own, mat), bm in sorted(F.build().items()):
        {'body': kb, 'glass': kg}.get(own, kd[own[-1]] if own.startswith('door_') else kdg.get(own[-1]))(bm, mat)
    # --- Innenraum
    xf = C.x_c - C.dash_d; zt = C.zshf(C.x_c) - .01
    C.wheel_hub = (xf - C.wheel_dx, hy, zt - C.wheel_dz)
    dashboard(kb, C); console(kb, C); interior_top(kb, C)
    for sd in (1, -1): seat(kb, C, hx, sd * hy, hz, w=C.seat_w, style=C.seat_style)
    C.rear_seats(kb, C)
    # --- Außen
    wipers(kb, C); cowl(kb, C); underbody(kb, C)
    ex = exhaust(kb, C, C.tips)
    lights = C.exterior(kb, C)
    for sd in (1, -1):
        lr = 'l' if sd > 0 else 'r'
        door_card(kd[lr], C, sd)
        handle(kd[lr], C, sd, C.xd1 + C.handle_dx, C.zshf(C.xd1 + C.handle_dx) - .085, C.handle_style)
        if C.door == 'swing': mirror(kd[lr], C, sd, C.xd0 - .1)
        else: mirror(kb, C, sd, C.x_c + .02)
    if C.extra: C.extra(C, kb, kd)
    body = kb.done(C.R + '.body', r)
    kg.done(C.R + '.glass', r)
    # --- Türen
    for sd in (1, -1):
        lr = 'l' if sd > 0 else 'r'
        if C.door == 'swing':
            xh = C.xd0 - G - .012; R_ = C.ring(xh, True); yh = max(p[0] for p in R_[5:12]) - .004
            piv = (xh, sd * yh, (C.zdb + C.zshf(xh)) / 2); props = dict(part='door_' + lr, axis='z', open=round(-1.15 * sd, 3), kind='swing')
        else:
            xh = (C.xd0 + C.xd1) / 2; yb, zb_, ye, ze, zc = C.gparams(xh)
            piv = (xh, sd * (ye - .01), ze); props = dict(part='door_' + lr, axis='x', open=round(C.gull_open * sd, 3), kind='gull')
        d = kd[lr].done(f'{C.R}.door_{lr}', r, pivot=piv, **props)
        kdg[lr].done(f'{C.R}.door_{lr}.glass', d, pivot=piv)
        xm = (C.xd0 + C.xd1) / 2; P = C.rp(xm); ysh = C.sy(P, P.zsh)
        colx(d, C.xd1 + G + .01, C.xd0 - G - .01, sd * (ysh - .09), sd * (C.sy(P, P.zm) - .005), C.zdb + .01, P.zsh)
    # --- Räder, Lenkrad
    for i, (x, tr, rr_, ww, st, dv) in enumerate(((C.xf, C.trf, C.rf, C.wf, 1, C.drive != 'rwd'), (C.xf, C.trf, C.rf, C.wf, 1, C.drive != 'rwd'),
                                                    (C.xr, C.trr, C.rr, C.wr, 0, True), (C.xr, C.trr, C.rr, C.wr, 0, True))):
        sd = 1 if i % 2 == 0 else -1
        cwheel(C, i, (x, sd * tr / 2, rr_), rr_, ww, sd, st, dv)
    steering(C, C.wheel_hub, C.wheel_rad)
    # --- Kollision (Karosserie in wenigen Quadern, innerhalb der Außenhaut)
    def rng(a, b, n=14): return lin(min(a, b), max(a, b), n)
    def lowbox(xa, xb):
        xs_ = rng(xa, xb); z0 = max(C.rp(x).zb for x in xs_) + .01
        z1 = min(min(C.rp(x).zsh, C.top_z(x, 0) if not C.is_cab(x) else 9) for x in xs_) - .015
        yy = min(C.sy(C.rp(x), (z0 + z1) / 2) for x in xs_) - .02
        colx(r, xa, xb, -yy, yy, z0, z1)
    segs = [C.xn - .03, C.xn - .42, C.x_c, C.x_r, C.xt + .42, C.xt + .03]
    for a, b in zip(segs, segs[1:]): lowbox(a, b)
    def ghbox(xa, xb):
        xs_ = rng(xa, xb); z0 = max(C.zshf(x) for x in xs_); z1 = min(C.gparams(x)[3] for x in xs_) - .01
        yy = min(C.gparams(x)[2] for x in xs_) - .01
        if z1 > z0 + .05: colx(r, xa, xb, -yy, yy, z0, z1)
    ghbox(C.x_wt + .02, C.x_rt - .02); ghbox((C.x_wt + C.x_c) / 2, C.x_wt + .02); ghbox(C.x_rt - .02, (C.x_rt + C.x_r) / 2)
    # --- Marken
    mk('m_seat', (hx, hy, hz), r); mk('m_eye', (hx - .11, hy, hz + C.eye_h), r)
    mk('m_exit_l', (hx + .15, 1.55, 0), r)
    for nm, p, pr in lights: mk(nm, tuple(p), r, **pr)
    for nm, p in ex: mk(nm, p, r, aim=json.dumps([-1, 0, 0]))
    return r

# ================================================================ gemeinsame Außen-Bausteine je Auto
def head_pair(k, C, shape, style, front=True, kind='head'):
    """shape(sd) → Leuchtenfläche L(u, v); gibt Lichtmarken zurück."""
    out_ = []
    for sd in (1, -1):
        L = shape(sd); o = ((1 if front else -1) * .6, sd, 0)
        p = lamp(k, L, o, kind=kind, style=style, nu=style.get('nu', 10), nv=style.get('nv', 3), frame=style.get('frame', 'car_trim'))
        lr = 'l' if sd > 0 else 'r'
        if kind == 'head': out_.append((f'light_head_{lr}', p, dict(color='#f4f6ff', power=300, kind='spot', aim=json.dumps([1, -.06, 0]), angle=.6)))
        else: out_.append((f'light_tail_{lr}', p, dict(color='#ff2a20', power=25, kind='point')))
    return out_

def body_grooves(k, C, hood_x, hood_y, trunk_x, trunk_y, trunk_z, bump_f=None, bump_r=None, fuel=None):
    T = top_F(C)
    if hood_x:
        groove(k, T, hood_x - .003, hood_x + .003, -hood_y, hood_y, 1, 16, (0, 0, 1))
        for sg in (-1, 1): groove(k, T, C.x_c + .02, hood_x, sg * hood_y - .003, sg * hood_y + .003, 16, 1, (0, 0, 1))
    if trunk_x:
        groove(k, T, trunk_x - .003, trunk_x + .003, -trunk_y, trunk_y, 1, 16, (0, 0, 1))
        xe = C.xt + .02
        for sg in (-1, 1): groove(k, T, xe, trunk_x, sg * trunk_y - .003, sg * trunk_y + .003, 14, 1, (0, 0, 1))
        Fr = cap_F(C, False); zt = C.top_z(C.xt, trunk_y) - .01
        groove(k, Fr, -trunk_y, trunk_y, trunk_z - .003, trunk_z + .003, 12, 1, (-1, 0, 0))
        for sg in (-1, 1): groove(k, Fr, sg * trunk_y - .003, sg * trunk_y + .003, trunk_z, zt, 1, 3, (-1, 0, 0))
    for sd in (1, -1):
        S = side_F(C, sd)
        for xb in (bump_f, bump_r):
            if xb is None: continue
            P = C.rp(xb); groove(k, S, xb - .003, xb + .003, P.zlo + .02, P.zsh - .04, 1, 6, (0, sd, 0))
    if fuel:
        x, z = fuel; S = side_F(C, 1)
        k(patch(S, x - .075, x + .075, z - .075, z + .075, 3, 3, .0009, (0, 1, 0)), 'car_gap')
        k(slab(S, x - .069, x + .069, z - .069, z + .069, 3, 3, .0005, .0022, (0, 1, 0)), C.paint)

def side_vent(k, C, x0, x1, z0, z1, n=3, mat='chrome'):
    for sd in (1, -1):
        S = side_F(C, sd); o = (0, sd, 0)
        k(patch(S, x0, x1, z0, z1, 4, 2, .0012, o), 'car_gap')
        for zz in lin(z0 + .015, z1 - .015, n): k(slab(S, x0 + .01, x1 - .01, zz - .005, zz + .005, 4, 1, .001, .009, o), mat)

def rear_bucket_pair(k, C, x, z, y, w=.44, rec=.45, head=True):
    for sd in (1, -1): seat(k, C, x, sd * y, z, w=w, style=C.seat_style, base=False, recline=rec, head=head)
    k(BX(x - .1, x + .3, -y - w / 2, y + w / 2, C.zfloor, z - .15), 'car_trim', bev=(.01, 1))
    k(BX(x - .22, x + .25, -.09, .09, z - .15, z + .02), C.lea2, bev=(.015, 2))

def bench(k, C, x, z, half, n=3, rec=.32, headrests=True):
    w = 2 * half / n
    for i in range(n):
        y = -half + w * (i + .5); seat(k, C, x, y, z, w=w + .01, style=C.seat_style, base=False, recline=rec, head=headrests)
    k(BX(x - .1, x + .36, -half, half, C.zfloor, z - .15), 'car_trim', bev=(.01, 1))

# ================================================================ Vantage GT – Grand-Tourer-Coupé (lange Haube, Frontmotor, 2+2)
def coupe_ext(k, C):
    L = []
    Fc = lambda sd: corner_F(C, sd, True)
    L += head_pair(k, C, lambda sd: lampshape(Fc(sd), .22, 1.18, .585, .545, .652, .6),
                   {'proj': (.35, .6), 'led': ((.04, .96, .06, .2),), 'amber': ((.04, .2, .3, .8),), 'nu': 12})
    Rc = lambda sd: corner_F(C, sd, False)
    L += head_pair(k, C, lambda sd: lampshape(Rc(sd), .15, 1.25, .8, .79, .865, .83),
                   {'bars': ((.03, .97, .25, .42), (.03, .97, .62, .8)), 'rev': ((.75, .9, .45, .58),), 'nu': 12}, front=False, kind='tail')
    xn = C.xn
    grille(k, C, xn, 0, .465, .76, .17, .06, 'hbars', frame='chrome', depth=.025)
    for sg in (-1, 1): grille(k, C, xn, sg * .47, .345, .14, .06, .025, 'hex', frame='car_gloss', fw=.008, depth=.012, cell=.022)
    k(box(.06, 1.1, .02, at=(xn - .02, 0, C.zbf(xn) + C.Rvb[0] - .005)), 'car_gloss', bev=(.006, 1))     # Frontlippe
    plate_num(k, C, True, .345)
    emblem(k, xn, .585, True, .03)
    # Heck: Diffusor, Kennzeichen, Schriftzug
    xt = C.xt
    k(BX(xt - .01, xt + .35, -.62, .62, C.zbf(xt) + C.Rvb[1] - .01, C.zbf(xt) + C.Rvb[1] + .05), 'car_gloss', bev=(.008, 1))
    for yy in lin(-.4, .4, 5): k(BX(xt - .012, xt + .3, yy - .006, yy + .006, C.zbf(xt) + C.Rvb[1] - .045, C.zbf(xt) + C.Rvb[1]), 'car_gloss')
    plate_num(k, C, False, .56)
    badge_text(k, C, 'VANTAGE GT', xt, -.38, .64, .025)
    emblem(k, xt, .715, False, .028)
    k(BX(xt - .002, xt + .004, -.5, .5, .755, .76), 'chrome')                                         # Chromleiste
    body_grooves(k, C, hood_x=xn - .33, hood_y=.6, trunk_x=C.x_r - .06, trunk_y=.56, trunk_z=.72, bump_f=C.xf + C.Raf + .1, bump_r=C.xr - C.Rar - .12, fuel=(-1.45, .78))
    side_vent(k, C, .72, .98, .5, .64, 3)
    for sd in (1, -1):    # Schwellerleiste
        k(slab(side_F(C, sd), C.xf - C.Raf - .02, C.xr + C.Rar + .02, C.zbf(0) + C.dlo + .01, C.zbf(0) + C.dlo + .045, 12, 1, 0, .006, (0, sd, 0)), 'car_gloss')
    # Haifischflosse
    xa = C.x_rt + .1; za = C.gtop(xa, 0)
    k(loft([[Vector((xa + .1, -.012, za - .005)), Vector((xa + .1, .012, za - .005)), Vector((xa + .1, 0, za + .005))],
            [Vector((xa - .06, -.022, C.gtop(xa - .06, 0) - .005)), Vector((xa - .06, .022, C.gtop(xa - .06, 0) - .005)), Vector((xa - .03, 0, C.gtop(xa - .06, 0) + .06))]], True, True), 'car_gloss')
    k(slab(roof_F(C), C.x_rt - .02, C.x_rt + .01, -.15, .15, 1, 4, .0005, .006, (0, 0, 1)), 'car_tail')     # 3. Bremsleuchte
    return L

def coupe_rear(k, C): rear_bucket_pair(k, C, -1.12, .34, .33, w=.44, rec=.42, head=False)

COUPE = dict(
    id='coupe', name='Vantage GT', plate='C&C 085', cost=85000, L=4.72, drive='rwd',
    hwb=[(2.36, .93), (2.0, .935), (1.47, .945), (1.0, .94), (.3, .93), (-.4, .925), (-.9, .935), (-1.33, .95), (-1.9, .945), (-2.36, .92)],
    Rf=.30, Rr=.26, Rvt=(.07, .05), Rvb=(.07, .09),
    zb=[(2.36, .22), (2.0, .15), (1.6, .13), (-1.7, .13), (-2.05, .17), (-2.36, .26)], dlo=.065, zdb=.33,
    zsh=[(2.36, .66), (2.1, .72), (1.47, .80), (1.0, .82), (.3, .86), (-.5, .88), (-1.33, .93), (-1.9, .93), (-2.36, .9)],
    ztop=[(2.36, .68), (2.1, .74), (1.5, .82), (.9, .862), (.3, .876), (-1.62, .95), (-2.0, .95), (-2.36, .925)],
    in_lo=.07, in_sh=.10, zmf=.42, crown=2.0,
    x_c=.30, x_r=-1.62, xd0=.24, xd1=-.86, door='swing', frame=False,
    gh_zc=[(.30, .88), (0, 1.05), (-.42, 1.255), (-.7, 1.295), (-1.0, 1.27), (-1.3, 1.15), (-1.62, .955)],
    gh_ze=[(.30, .874), (0, 1.03), (-.42, 1.22), (-.7, 1.252), (-1.0, 1.228), (-1.3, 1.11), (-1.62, .944)],
    gh_ye=[(.30, .80), (-.1, .72), (-.42, .645), (-.8, .63), (-1.2, .65), (-1.62, .76)],
    pw=.075, bow=.05, ghp=2.2, x_wt=-.42, x_rt=-1.02, rear_glass=True,
    zones=[(.30, .244, 'paint'), (-.864, -.93, 'black'), (-.93, -1.22, 'glass'), (-1.22, -1.62, 'paint')],
    paint='car_green', rocker='car_green', roof='car_green', apil='car_green', cpil='car_green', mirror_mat='car_green',
    xf=1.47, xr=-1.33, trf=1.60, trr=1.58, rf=.345, rr=.35, wf=.245, wr=.285, ra=.05, rimf=.735,
    spokes={'kind': 'double', 'n': 5}, rim='car_rim_s', cal='car_cal_br', disc='car_disc',
    zfloor=.22, hip=(-.55, .37, .40), eye_h=.66, seat_w=.5, seat_style='quilt',
    lea='car_lea_tan', lea2='car_lea_blk', stitch='car_st_brn', trim='car_wood', head='car_head_l', dash_mat='car_dash', wheel_mat='car_lea_blk',
    dash_d=.32, wheel_dx=.08, wheel_dz=.17, wheel_rad=.175, col_tilt=-1.2, paddles=True, cluster='analog', screen='small', manual=False,
    handle_dx=.2, handle_style='flush',
    tips=[(-.52, .27, .042, 'oval'), (-.42, .27, .042, 'oval'), (.42, .27, .042, 'oval'), (.52, .27, .042, 'oval')],
    exterior=coupe_ext, rear_seats=coupe_rear, extra=None,
)

def stripe_set(k, C, ys, mat='car_gloss'):
    """Rennstreifen über Haube, Dach und Deck (Auflage, folgt der Fläche)."""
    T, Rf_ = top_F(C), roof_F(C)
    for y0, y1 in ys:
        for a, b in ((C.x_c + .015, C.xn - .03), (C.xt + .03, C.x_r - .015)):
            k(patch(T, a, b, y0, y1, max(4, int((b - a) / .06)), 2, .0018, (0, 0, 1)), mat)
        k(patch(Rf_, C.x_rt + .01, C.x_wt - .01, y0, y1, 10, 2, .0018, (0, 0, 1)), mat)

def lamp_cap(C, sd, ya, yb, z0a, z0b, z1a, z1b, front=True):
    """Leuchte auf der Stirn-/Heckfläche (u läuft von innen nach außen)."""
    return lampshape(cap_F(C, front), sd * ya, sd * yb, z0a, z0b, z1a, z1b)

# ================================================================ Bulldog 770 – Muscle-Car (breit, Lufthutze, Doppelstreifen, dicke Endrohre)
def muscle_ext(k, C):
    L = []; xn, xt = C.xn, C.xt
    L += head_pair(k, C, lambda sd: lamp_cap(C, sd, .47, .74, .6, .6, .7, .69),
                   {'proj': (.28, .7), 'led': ((.03, .97, .05, .14), (.03, .97, .86, .95)), 'amber': ((.4, .58, .3, .7),), 'nu': 8, 'nv': 2, 'frame': 'chrome'})
    grille(k, C, xn, 0, .645, .84, .13, .02, 'mesh', frame='car_gloss', fw=.02, depth=.02)
    grille(k, C, xn, 0, .41, 1.12, .1, .035, 'hbars', frame='car_gloss', fw=.012, depth=.018)
    k(BX(xn - .1, xn + .03, -.8, .8, C.zbf(xn) + C.Rvb[0] - .02, C.zbf(xn) + C.Rvb[0] + .01), 'car_gloss', bev=(.008, 1))
    plate_num(k, C, True, .53); emblem(k, xn, .74, True, .034)
    for sg in (-1, 1):   # Haubenstifte
        x = xn - .1; y = sg * .55; k(CY(.016, .012, (x, y, C.top_z(x, y) + .004), seg=12), 'chrome', bev=(.002, 1))
    segs = [(i / 6 + .012, (i + 1) / 6 - .012, .18, .82) for i in range(6)]
    L += head_pair(k, C, lambda sd: lamp_cap(C, sd, .06, .8, .79, .79, .875, .875, False),
                   {'bars': segs, 'rev': ((.02, .14, .2, .8),), 'nu': 12, 'nv': 2, 'frame': 'chrome'}, front=False, kind='tail')
    emblem(k, xt, .835, False, .03)
    plate_num(k, C, False, .62); badge_text(k, C, 'BULLDOG 770', xt, -.45, .7, .028, font='black')
    k(BX(xt - .03, xt + .3, -.82, .82, C.zbf(xt) + C.Rvb[1] - .015, C.zbf(xt) + C.Rvb[1] + .04), 'car_gloss', bev=(.008, 1))
    zt = C.top_z(xt + .05, 0)
    k(BX(xt + .005, xt + .13, -.74, .74, zt - .005, zt + .035), 'car_gloss', bev=(.01, 2))        # Heckspoiler-Lippe
    body_grooves(k, C, hood_x=xn - .12, hood_y=.66, trunk_x=C.x_r - .05, trunk_y=.64, trunk_z=.72, bump_f=C.xf + C.Raf + .08, bump_r=C.xr - C.Rar - .1, fuel=(-1.95, .8))
    # Lufthutze (nach vorn offen)
    rings = []; x0, x1 = .78, 1.55
    for x in lin(x0, x1, 8):
        h = .075 * ((x - x0) / (x1 - x0)) ** .7 + .002; zz = lambda y: C.top_z(x, y) - .004
        rings.append([Vector((x, -.17, zz(.17))), Vector((x, -.13, zz(.13) + h)), Vector((x, .13, zz(.13) + h)), Vector((x, .17, zz(.17)))])
    k(loft(rings, False, True), 'car_gloss', sharp=30)
    zf = C.top_z(x1, 0); k(BX(x1 - .02, x1 + .002, -.12, .12, zf + .01, zf + .066), 'car_gap')
    for yy in lin(-.1, .1, 5): k(BX(x1 - .015, x1 + .003, yy - .004, yy + .004, zf + .01, zf + .066), 'car_trim')
    stripe_set(k, C, ((.19, .34), (-.34, -.19)))
    for sd in (1, -1):    # Seitenschriftzug
        S = side_F(C, sd); k(slab(S, C.xf - C.Raf - .45, C.xf - C.Raf - .05, .5, .515, 6, 1, .0005, .004, (0, sd, 0)), 'chrome')
    return L

def muscle_rear(k, C): bench(k, C, -1.2, .37, .56, n=2, rec=.36, headrests=False)

MUSCLE = dict(
    id='muscle', name='Bulldog 770', plate='C&C 770', cost=110000, L=5.0, drive='rwd',
    hwb=[(2.5, .93), (2.3, .945), (1.55, .955), (1.0, .945), (.4, .935), (-.4, .935), (-.95, .95), (-1.4, .975), (-2.1, .97), (-2.5, .95)],
    Rf=.16, Rr=.16, Rvt=(.05, .05), Rvb=(.08, .10),
    zb=[(2.5, .26), (2.15, .16), (1.8, .14), (-1.9, .14), (-2.2, .18), (-2.5, .28)], dlo=.07, zdb=.34,
    zsh=[(2.5, .80), (2.3, .82), (1.55, .85), (.45, .88), (-.5, .89), (-1.4, .92), (-2.0, .93), (-2.5, .93)],
    ztop=[(2.5, .82), (2.3, .86), (1.5, .885), (.45, .896), (-1.8, .98), (-2.2, .985), (-2.5, .97)],
    in_lo=.06, in_sh=.07, zmf=.5, crown=3.0,
    x_c=.45, x_r=-1.80, xd0=.38, xd1=-.92, door='swing', frame=False,
    gh_zc=[(.45, .905), (.1, 1.12), (-.22, 1.335), (-.55, 1.365), (-.95, 1.33), (-1.4, 1.15), (-1.8, .99)],
    gh_ze=[(.45, .898), (.1, 1.1), (-.22, 1.30), (-.55, 1.325), (-.95, 1.29), (-1.4, 1.11), (-1.8, .975)],
    gh_ye=[(.45, .83), (0, .76), (-.22, .70), (-.6, .685), (-1.0, .70), (-1.8, .80)],
    pw=.08, bow=.04, ghp=2.6, x_wt=-.22, x_rt=-.95, rear_glass=True,
    zones=[(.45, .384, 'paint'), (-.924, -.98, 'black'), (-.98, -1.25, 'glass'), (-1.25, -1.8, 'paint')],
    paint='car_orange', rocker='car_orange', roof='car_orange', apil='car_orange', cpil='car_orange', mirror_mat='car_orange',
    xf=1.55, xr=-1.40, trf=1.62, trr=1.60, rf=.35, rr=.36, wf=.255, wr=.315, ra=.055, rimf=.74,
    spokes={'kind': 'single', 'n': 5, 'w': .062, 'w2': .05}, rim='car_rim_b', cal='car_cal_r', disc='car_disc',
    zfloor=.23, hip=(-.42, .38, .40), eye_h=.68, seat_w=.52, seat_style='sport',
    lea='car_lea_blk', lea2='car_lea_blk', stitch='car_st_org', trim='car_alu', head='car_head_d', dash_mat='car_dash', wheel_mat='car_lea_blk',
    dash_d=.34, wheel_dx=.08, wheel_dz=.17, wheel_rad=.185, col_tilt=-1.15, paddles=False, cluster='analog', screen='small', manual=True,
    handle_dx=.22, handle_style='chrome',
    tips=[(-.64, .3, .055, 'square'), (.64, .3, .055, 'square')],
    exterior=muscle_ext, rear_seats=muscle_rear, extra=None,
)

# ================================================================ Atlas Prestige – Luxus-SUV (kastig-edel, Chrom, Dachreling)
def suv_ext(k, C):
    L = []; xn, xt = C.xn, C.xt
    L += head_pair(k, C, lambda sd: lamp_cap(C, sd, .5, .77, .855, .87, .925, .935),
                   {'proj': (.25, .45, .65), 'led': ((.03, .97, .78, .92),), 'amber': ((.8, .97, .1, .45),), 'nu': 8, 'nv': 2, 'frame': 'chrome'})
    grille(k, C, xn, 0, .735, .86, .26, .03, 'vbars', frame='chrome', fw=.03, depth=.03)
    for sg in (-1, 1): grille(k, C, xn, sg * .56, .56, .2, .08, .02, 'hex', frame='chrome', fw=.008, depth=.012, cell=.026)
    k(BX(xn - .06, xn + .02, -.5, .5, C.zbf(xn) + C.Rvb[0] - .02, C.zbf(xn) + C.Rvb[0] + .06), 'car_champ', bev=(.01, 2))   # Unterfahrschutz
    plate_num(k, C, True, .565); emblem(k, xn, .8, True, .045, mat='chrome', inner='car_black')
    L += head_pair(k, C, lambda sd: lamp_cap(C, sd, .58, .8, .9, .9, 1.08, 1.08, False),
                   {'bars': ((.06, .94, .72, .84), (.06, .94, .18, .3), (.06, .2, .3, .72)), 'rev': ((.5, .9, .4, .6),), 'nu': 6, 'nv': 3, 'frame': 'chrome'}, front=False, kind='tail')
    k(slab(cap_F(C, False), -.58, .58, 1.06, 1.075, 12, 1, .001, .006, (-1, 0, 0)), 'car_tail')     # Lichtband
    plate_num(k, C, False, .76); badge_text(k, C, 'ATLAS PRESTIGE', xt, 0, .975, .03, font='futura')
    k(BX(xt - .05, xt + .02, -.55, .55, C.zbf(xt) + C.Rvb[1] - .02, C.zbf(xt) + C.Rvb[1] + .05), 'car_champ', bev=(.01, 2))
    body_grooves(k, C, hood_x=xn - .06, hood_y=.7, trunk_x=None, trunk_y=0, trunk_z=0, bump_f=C.xf + C.Raf + .08, bump_r=None, fuel=(-1.95, .95))
    Fr = cap_F(C, False)       # Heckklappe
    groove(k, Fr, -.82, .82, .64 - .003, .64 + .003, 14, 1, (-1, 0, 0))
    for sg in (-1, 1): groove(k, Fr, sg * .82 - .003, sg * .82 + .003, .64, 1.13, 1, 4, (-1, 0, 0))
    for sd in (1, -1):
        S = side_F(C, sd); o = (0, sd, 0)
        groove(k, S, -1.02 - .003, -1.02 + .003, .64, C.zshf(-1.02) - .01, 1, 5, o)               # Fondtür hinten
        groove(k, S, -1.02, -.53, .632, .638, 6, 1, o)
        handle(k, C, sd, -.82, C.zshf(-.82) - .085, 'chrome')
        k(slab(S, C.xf - C.Raf, C.xr + C.Rar, C.zdb + .05, C.zdb + .075, 14, 1, .0, .006, o), 'chrome')   # Chromleiste
        k(slab(S, 1.12, 1.32, .86, .93, 3, 1, .001, .007, o), 'car_gloss')                          # Kiemen
        for zz in (.88, .91): k(slab(S, 1.14, 1.3, zz - .004, zz + .004, 3, 1, .007, .01, o), 'chrome')
        # Trittbrett zwischen den Radhäusern
        y0 = C.sy(C.rp(0), C.zbf(0) + C.dlo) - .02
        k(BX(C.xr + C.Rar + .03, C.xf - C.Raf - .03, sd * (y0 - .12), sd * (y0 + .02), .29, .32), 'car_champ', bev=(.012, 2))
        for xx in lin(C.xr + C.Rar + .1, C.xf - C.Raf - .1, 6): k(BX(xx - .1, xx + .1, sd * (y0 - .1), sd * y0, .32, .325), 'rubber')
        for xx in (C.xr + C.Rar + .3, C.xf - C.Raf - .3): k(BX(xx - .03, xx + .03, sd * (y0 - .14), sd * (y0 - .1), .32, .4), 'car_trim')
        # Fensterlinie in Chrom (Brüstung)
        for a_, b_ in ((C.xd1 - .01, C.x_r + .1),):
            xs_ = lin(b_, a_, 16); pts = [(x, sd * (C.sy(C.rp(x), C.zshf(x)) - .012), C.zshf(x) + .014) for x in xs_]
            k(tube(pts, .006, 5), 'chrome')
    # Dachreling
    for sd in (1, -1):
        y = sd * (C.gparams(-1.0)[2] - .07); xs_ = lin(-2.2, -.1, 14)
        k(tube([(x, y, C.gtop(x, y) + .055) for x in xs_], .014, 8), 'car_alu')
        for x in (-2.15, -1.15, -.15): k(BX(x - .05, x + .05, y - .015, y + .015, C.gtop(x, y) - .01, C.gtop(x, y) + .055), 'car_gloss', bev=(.008, 1))
    # Dachspoiler an der Heckklappe
    x = C.x_rt; z = C.gtop(x, 0)
    k(BX(x - .16, x + .12, -.72, .72, z - .005, z + .025), 'car_black', bev=(.01, 2))
    k(BX(x - .158, x - .14, -.2, .2, z + .0, z + .018), 'car_tail')
    return L

def suv_rear(k, C):
    bench(k, C, -1.28, .74, .58, n=3, rec=.3, headrests=True)
    k(BX(-1.62, -1.5, -.12, .12, .62, .8), C.lea2, bev=(.02, 2))
    k(BX(-2.4, -1.66, -.62, .62, C.zfloor, C.zfloor + .02), 'car_carpet', bev=(.004, 1))       # Ladeboden
    k(BX(-2.4, -1.72, -.6, .6, 1.1, 1.115), 'car_trim', bev=(.004, 1))                         # Laderaumabdeckung

SUV = dict(
    id='suv', name='Atlas Prestige', plate='C&C 140', cost=140000, L=4.98, drive='awd',
    hwb=[(2.525, .92), (2.3, .94), (1.55, .965), (1.0, .955), (.5, .945), (-.5, .945), (-1.0, .955), (-1.45, .965), (-2.2, .955), (-2.525, .93)],
    Rf=.14, Rr=.12, Rvt=(.05, .04), Rvb=(.12, .14),
    zb=[(2.525, .36), (2.2, .24), (1.9, .22), (-1.9, .22), (-2.2, .26), (-2.525, .38)], dlo=.08, zdb=.47,
    zsh=[(2.525, .98), (2.3, 1.01), (1.55, 1.05), (.62, 1.09), (-1.0, 1.12), (-2.2, 1.14), (-2.525, 1.12)],
    ztop=[(2.525, 1.0), (2.3, 1.04), (1.5, 1.075), (.62, 1.098), (-2.42, 1.16), (-2.525, 1.14)],
    in_lo=.05, in_sh=.09, zmf=.45, crown=3.0,
    x_c=.62, x_r=-2.42, xd0=.55, xd1=-.52, door='swing', frame=True,
    gh_zc=[(.62, 1.10), (.3, 1.42), (-.12, 1.76), (-.5, 1.79), (-1.5, 1.79), (-2.2, 1.77), (-2.3, 1.74), (-2.42, 1.165)],
    gh_ze=[(.62, 1.094), (.3, 1.40), (-.12, 1.72), (-.5, 1.75), (-1.5, 1.75), (-2.2, 1.735), (-2.3, 1.70), (-2.42, 1.15)],
    gh_ye=[(.62, .84), (-.12, .79), (-1.5, .79), (-2.42, .80)],
    pw=.085, bow=.03, ghp=3.0, x_wt=-.12, x_rt=-2.30, rear_glass=True,
    zones=[(.62, .554, 'paint'), (-.524, -.6, 'black'), (-.6, -1.02, 'glass'), (-1.02, -1.1, 'black'), (-1.1, -2.15, 'glass'), (-2.15, -2.42, 'paint')],
    paint='car_black', rocker='car_champ', roof='car_black', apil='car_gloss', cpil='car_black', mirror_mat='car_black',
    xf=1.55, xr=-1.45, trf=1.64, trr=1.64, rf=.405, rr=.405, wf=.275, wr=.275, ra=.07, rimf=.70,
    spokes={'kind': 'split', 'n': 6}, rim='car_rim_c', cal='car_cal_k', disc='car_disc',
    zfloor=.40, hip=(-.32, .40, .74), eye_h=.72, seat_w=.54, seat_style='quilt',
    lea='car_lea_crm', lea2='car_lea_blk', stitch='car_st_brn', trim='car_wood', head='car_head_l', dash_mat='car_dash', wheel_mat='car_lea_blk',
    dash_d=.38, wheel_dx=.08, wheel_dz=.2, wheel_rad=.19, col_tilt=-1.05, paddles=False, cluster='digital', screen='top', manual=False,
    handle_dx=.2, handle_style='chrome',
    tips=[(-.58, .47, .045, 'square'), (.58, .47, .045, 'square')],
    exterior=suv_ext, rear_seats=suv_rear, extra=None,
)

# ================================================================ Stiletto X – Mittelmotor-Hypercar (Flügeltüren, Heckflügel, Diffusor, Carbon)
def hyper_ext(k, C):
    L = []; xn, xt = C.xn, C.xt
    Fc = lambda sd: corner_F(C, sd, True)
    L += head_pair(k, C, lambda sd: lampshape(Fc(sd), .12, 1.0, .53, .47, .575, .5),
                   {'proj': (.3, .5, .7), 'led': ((.03, .97, .72, .9),), 'amber': ((.03, .14, .15, .6),), 'nu': 12, 'nv': 2})
    grille(k, C, xn, 0, .29, 1.0, .11, .03, 'hex', frame='car_carbon', fw=.012, depth=.016, cell=.026)
    k(BX(xn - .14, xn + .035, -.66, .66, C.zbf(xn) + C.Rvb[0] - .025, C.zbf(xn) + C.Rvb[0] - .005), 'car_carbon', bev=(.006, 1))   # Splitter
    for sg in (-1, 1): k(BX(xn - .12, xn + .03, sg * .63 - .01, sg * .63 + .01, C.zbf(xn) + C.Rvb[0] - .005, C.zbf(xn) + C.Rvb[0] + .06), 'car_carbon')
    plate_num(k, C, True, .27); emblem(k, xn, .375, True, .026)
    T = top_F(C)
    for sg in (-1, 1):      # Haubenentlüftung
        k(patch(T, 1.35, 1.75, sg * .1, sg * .36, 4, 3, .0013, (0, 0, 1)), 'car_gap')
        for yy in lin(.13, .33, 5): k(slab(T, 1.37, 1.73, sg * yy - .006, sg * yy + .006, 4, 1, .0013, .01, (0, 0, 1)), 'car_carbon')
    # Heck: Lichtband, Diffusor, Gitter
    L += head_pair(k, C, lambda sd: lamp_cap(C, sd, .08, .86, .76, .76, .79, .79, False),
                   {'bars': ((.0, 1.0, .2, .8),), 'nu': 12, 'nv': 1, 'frame': 'car_carbon'}, front=False, kind='tail')
    for sd in (1, -1):
        k(slab(corner_F(C, sd, False), .1, 1.2, .72, .74, 8, 1, .0012, .007, (-.6, sd, 0)), 'car_tail')
    grille(k, C, xt, 0, .53, 1.5, .18, .02, 'mesh', frame='car_carbon', base='car_gloss', front=False, fw=.012, depth=.016)
    zd = C.zbf(xt) + C.Rvb[1]
    k(BX(xt - .03, xt + .7, -.75, .75, zd - .07, zd - .05), 'car_carbon', bev=(.005, 1))
    for yy in lin(-.65, .65, 6): k(plate([(0, 0), (.5, 0), (.5, .02), (0, .14)], (xt - .03, yy - .006, zd - .2), (1, 0, 0), (0, 0, 1), (0, 1, 0), .012), 'car_carbon')
    plate_num(k, C, False, .53); badge_text(k, C, 'STILETTO X', xt, 0, .69, .028, font='futura')
    # Seitliche Lufteinlässe vor den Hinterrädern
    for sd in (1, -1):
        S = side_F(C, sd); o = (0, sd, 0)
        k(patch(S, -.74, -.36, .42, .7, 6, 4, .0012, o), 'car_gap')
        for zz in lin(.46, .66, 4): k(slab(S, -.72, -.38, zz - .006, zz + .006, 6, 1, .001, .014, o), 'car_carbon')
        k(slab(S, -.76, -.34, .70, .725, 6, 1, .0, .012, o), 'car_carbon')
    # Seitenkasten unter der Flügeltür: Carbon-Schwert, das in den Lufteinlass läuft; Einstiegsleiste auf dem Schweller
    for sd in (1, -1):
        S = side_F(C, sd); o = (0, sd, 0)
        k(slab(lampshape(S, .62, -.36, .325, .31, .345, .415), 0, 1, 0, 1, 14, 2, .0, .013, o), 'car_carbon')
        k(slab(lampshape(S, .5, -.36, .35, .35, .352, .408), 0, 1, 0, 1, 12, 1, .0, .006, o), 'car_gap')
        kick_plate(k, C, sd, 'STILETTO X')
    # Motorabdeckung mit Lamellen
    T = top_F(C)
    for xx in lin(-.8, -1.6, 9): k(slab(T, xx - .025, xx + .025, -.42, .42, 1, 8, .001, .016, (0, 0, 1)), 'car_carbon')
    # Heckflügel auf Pylonen
    xw, zw = xt + .26, 1.12; ch = .30
    for sg in (-1, 1):
        y = sg * .45; zb_ = C.top_z(xw, y)
        k(plate([(-.12, 0), (.1, 0), (.03, zw - zb_ - .01), (-.07, zw - zb_ - .01)], (xw, y - .008, zb_ - .01), (1, 0, 0), (0, 0, 1), (0, 1, 0), .016), 'car_carbon', bev=(.003, 1))
    af = [(.5, .0), (.35, .03), (.1, .045), (-.2, .035), (-.5, .01), (-.5, -.005), (-.2, -.01), (.2, -.015), (.45, -.008)]
    ring_ = lambda y: [Vector((xw + ch * a_, y, zw + ch * b_ + (ch * .25) * (.5 - a_) * .15)) for a_, b_ in af]
    k(loft([ring_(-.86), ring_(.86)], True, True), 'car_carbon', sharp=35)
    for sg in (-1, 1):
        k(plate([(-.2, -.06), (.2, -.03), (.2, .08), (-.22, .1)], (xw, sg * .865 - .004, zw), (1, 0, 0), (0, 0, 1), (0, 1, 0), .008), 'car_carbon', bev=(.002, 1))
    k(BX(xw - .005, xw + .005, -.84, .84, zw + .046, zw + .052), 'car_red')
    return L

def hyper_rear(k, C):
    x = C.x_r + .02
    k(BX(x, x + .06, -.55, .55, C.zfloor, .62), 'car_carbon', bev=(.01, 1))               # Brandschott
    k(BX(x + .06, x + .3, -.45, .45, .42, .46), 'car_carbon', bev=(.008, 1))              # Ablage
    for sg in (-1, 1): k(BX(x + .06, x + .1, sg * .2 - .02, sg * .2 + .02, .46, .8), 'car_alu', bev=(.006, 1))   # Überrollbügel-Andeutung

HYPER = dict(
    id='hyper', name='Stiletto X', plate='C&C 001', cost=450000, L=4.70, drive='rwd',
    hwb=[(2.35, .90), (2.0, .95), (1.5, .97), (1.0, .94), (.5, .90), (-.3, .92), (-.8, .97), (-1.2, .985), (-1.9, .97), (-2.35, .93)],
    Rf=.38, Rr=.22, Rvt=(.05, .03), Rvb=(.05, .06),
    zb=[(2.35, .14), (2.1, .11), (1.8, .10), (-1.8, .10), (-2.1, .13), (-2.35, .20)], dlo=.06, zdb=.27,
    zsh=[(2.35, .44), (2.15, .54), (1.85, .68), (1.5, .80), (1.1, .74), (.9, .74), (.3, .79), (-.5, .86), (-1.2, .92), (-1.9, .90), (-2.35, .86)],
    ztop=[(2.35, .45), (2.15, .52), (1.8, .58), (1.4, .64), (.92, .72), (-.62, 1.0), (-1.2, .97), (-1.9, .93), (-2.35, .90)],
    in_lo=.06, in_sh=.17, zmf=.4, crown=2.0,
    x_c=.92, x_r=-.62, xd0=.86, xd1=-.30, door='gull', frame=True, door_thin=.05, gull_open=1.75,
    gh_zc=[(.92, .735), (.5, .93), (.02, 1.10), (-.2, 1.12), (-.35, 1.10), (-.62, 1.005)],
    gh_ze=[(.92, .73), (.5, .91), (.02, 1.075), (-.2, 1.09), (-.35, 1.07), (-.62, .99)],
    gh_ye=[(.92, .69), (.4, .62), (0, .57), (-.35, .57), (-.62, .62)],
    pw=.07, bow=.03, ghp=2.2, x_wt=.02, x_rt=-.35, rear_glass=True,
    zones=[(.92, .864, 'paint'), (-.304, -.62, 'paint')],
    paint='car_red', rocker='car_carbon', roof='car_carbon', apil='car_carbon', cpil='car_red', mirror_mat='car_carbon',
    xf=1.5, xr=-1.2, trf=1.66, trr=1.62, rf=.345, rr=.36, wf=.255, wr=.325, ra=.045, rimf=.74,
    spokes={'kind': 'y', 'n': 5, 'lock': True}, rim='car_rim_g', rim_acc='car_cal_y', cal='car_cal_y', disc='car_ccb',
    zfloor=.14, hip=(-.02, .33, .24), eye_h=.64, seat_w=.48, seat_style='sport',
    lea='car_alc', lea2='car_lea_blk', stitch='car_st_red', trim='car_carbon', head='car_alc', dash_mat='car_dash', wheel_mat='car_alc',
    dash_d=.38, wheel_dx=.08, wheel_dz=.17, wheel_rad=.165, col_tilt=-1.25, paddles=True, cluster='digital', screen='small', manual=False,
    handle_dx=.16, handle_style='paint',
    tips=[(-.1, .33, .042, 'round'), (.1, .33, .042, 'round')],
    exterior=hyper_ext, rear_seats=hyper_rear, extra=None,
)

SPECS = {'coupe': COUPE, 'muscle': MUSCLE, 'suv': SUV, 'hyper': HYPER}

# ================================================================ MAIN: Bau, Prüfung, AO, Export, Vorschau
def recenter(r):
    bpy.context.view_layer.update()
    ms = [o for o in _desc(r) if o.type == 'MESH' and not o.get('col')]
    pts = [o.matrix_world @ Vector(c) for o in ms for c in o.bound_box]
    cx = (min(p.x for p in pts) + max(p.x for p in pts)) / 2
    for ch in r.children: ch.location.x -= round(cx, 4)
    bpy.context.view_layer.update()
    return round(cx, 4)

def bbox(objs):
    pts = [o.matrix_world @ Vector(c) for o in objs for c in o.bound_box]
    return (Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts))),
            Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts))))
def tris_of(r): return sum(len(p.vertices) - 2 for o in _desc(r) if o.type == 'MESH' and not o.get('col') for p in o.data.polygons)
base = lambda n: n.split('.')[0] if n.split('.')[-1].isdigit() else n
LIM = dict(W=2.05, L=5.1, H=1.9, tri=(30000, 62000))

def col_boxes(r, deep=True):
    """Weltquader (min, max) aller col-Kinder (achsparallel; Rad-cols sind achsparallel gebaut)."""
    out = []
    for o in _desc(r):
        if o.get('col'):
            ps = [o.matrix_world @ v.co for v in o.data.vertices]
            out.append((o, Vector((min(p.x for p in ps), min(p.y for p in ps), min(p.z for p in ps))), Vector((max(p.x for p in ps), max(p.y for p in ps), max(p.z for p in ps)))))
    return out

def check(cars):
    bpy.context.view_layer.update(); bad = []
    for C in cars:
        r = C.root; nm = r.name
        ms = [o for o in _desc(r) if o.type == 'MESH' and not o.get('col')]
        lo, hi = bbox(ms); d = hi - lo
        if d.y > LIM['W']: bad.append(f'{nm}: Breite {d.y:.3f} > {LIM["W"]}')
        if d.x > LIM['L']: bad.append(f'{nm}: Länge {d.x:.3f} > {LIM["L"]}')
        if d.z > LIM['H']: bad.append(f'{nm}: Höhe {d.z:.3f} > {LIM["H"]}')
        if not -.006 <= lo.z <= .003 or abs(lo.x + hi.x) > .01 or abs(lo.y + hi.y) > .02: bad.append(f'{nm}: Ursprung nicht Mitte unten ({lo}, {hi})')
        t = tris_of(r)
        if not LIM['tri'][0] <= t <= LIM['tri'][1]: bad.append(f'{nm}: {t} Dreiecke außerhalb {LIM["tri"]}')
        names = {base(o.name) for o in _desc(r)}
        req = [f'{nm}.wheel_{i}' for i in range(4)] + [f'{nm}.brake_{i}' for i in range(4)] + [f'{nm}.door_l', f'{nm}.door_r', f'{nm}.steer', f'{nm}.glass', f'{nm}.body',
               'm_seat', 'm_eye', 'm_exit_l', 'light_head_l', 'light_head_r', 'light_tail_l', 'light_tail_r', 'm_exhaust_0']
        for q in req:
            if q not in names: bad.append(f'{nm}: fehlt {q}')
        for o in _desc(r):
            if o.type == 'EMPTY' and o is not r and not o.get('mark') and not o.get('pivot'): bad.append(f'{o.name}: Empty ohne mark')
            if o.type == 'MESH' and (o.name.startswith('_') or '_k' in o.name.split('.')[-1]): bad.append(f'{o.name}: Rest-Objekt')
            if o.get('col') and len(o.data.vertices) != 8: bad.append(f'{o.name}: kein 8-Ecken-Quader')
        # col-Quader nicht größer als das Auto
        for o, a, b in col_boxes(r):
            if a.x < lo.x - .01 or a.y < lo.y - .01 or a.z < lo.z - .01 or b.x > hi.x + .01 or b.y > hi.y + .01 or b.z > hi.z + .01: bad.append(f'{o.name}: col ragt über das Auto')
        # Räder: auf dem Boden, Ursprung Nabe, im Radhaus
        for i in range(4):
            w = bpy.data.objects[f'{nm}.wheel_{i}']; l2, h2 = bbox([w]); c = w.matrix_world.translation
            if not -.006 <= l2.z <= .003: bad.append(f'{w.name}: steht nicht auf z = 0 ({l2.z:.4f})')
            if abs((l2.x + h2.x) / 2 - c.x) > .006 or abs((l2.z + h2.z) / 2 - c.z) > .006: bad.append(f'{w.name}: Ursprung nicht auf der Nabe')
            xc, zc, Ra, yin = C.arches[0 if i < 2 else 1]; n_out = 0
            for v in w.data.vertices:
                p = w.matrix_world @ v.co; P = C.rp(p.x + C.shift)
                inside_arch = (p.x - c.x) ** 2 + (p.z - c.z) ** 2 <= (Ra - .005) ** 2 or p.z < P.zlo
                if not inside_arch or abs(p.y) < yin - .004 or abs(p.y) > P.hw + .025: n_out += 1
            if n_out: bad.append(f'{w.name}: {n_out} Ecken ragen durch das Radhaus')
        # Türen: offen ohne Karosserie zu schneiden (grob: Ecken gegen Karosserie-col, außer am Scharnier)
        body_cols = [(a, b) for o, a, b in col_boxes(r) if o.parent == r]
        for lr in 'lr':
            d_ = bpy.data.objects[f'{nm}.door_{lr}']; piv = d_.matrix_world.translation.copy(); ax = d_['axis']; ang = d_['open']
            Rm = Matrix.Rotation(ang, 3, ax.upper()); hits = 0
            for o in [d_] + list(d_.children):
                if o.type != 'MESH' or o.get('col'): continue
                for v in o.data.vertices:
                    p = o.matrix_world @ v.co; q = piv + Rm @ (p - piv)
                    if (p - piv).length < .14 if ax == 'z' else False: continue
                    if ax == 'z' and Vector((p.x - piv.x, p.y - piv.y)).length < .14: continue
                    if ax == 'x' and Vector((p.y - piv.y, p.z - piv.z)).length < .1: continue
                    P = C.rp(q.x + C.shift)
                    if C.xd1 - C.shift - .01 < q.x < C.xd0 - C.shift + .01 and abs(q.y) > C.sy(P, P.zsh) - .12 and q.z > C.zdb - .01: continue   # Türöffnung
                    for a, b in body_cols:
                        if a.x + .02 < q.x < b.x - .02 and a.y + .02 < q.y < b.y - .02 and a.z + .02 < q.z < b.z - .02:
                            hits += 1
                            if hits <= 3: print('   HIT', o.name, tuple(round(t, 3) for t in p), '->', tuple(round(t, 3) for t in q))
                            break
            if hits: bad.append(f'{d_.name}: {hits} Ecken schneiden beim Öffnen die Karosserie')
        # Aussteigepunkt außerhalb aller col, Auge unter dem Dach
        ex = next(o for o in _desc(r) if base(o.name) == 'm_exit_l').matrix_world.translation
        for o, a, b in col_boxes(r):
            if a.x - .25 < ex.x < b.x + .25 and a.y - .25 < ex.y < b.y + .25 and a.z - .05 < ex.z < b.z: bad.append(f'm_exit_l in/zu nah an {o.name}')
        if ex.y < hi.y + .2: bad.append(f'{nm}: m_exit_l nicht neben der Tür ({ex.y:.2f})')
        ey = next(o for o in _desc(r) if base(o.name) == 'm_eye').matrix_world.translation
        if C.gtop(ey.x, ey.y) - .04 < ey.z: bad.append(f'{nm}: Auge zu nah am Dach')
    objs = {o for C in cars for o in _desc(C.root)}
    for o in bpy.data.objects:
        if o not in objs: bad.append(f'Rest-Objekt {o.name}')
    print('CHECK', 'OK' if not bad else 'FEHLER'); [print('  ', b) for b in bad]
    return not bad

def stats(cars):
    for C in cars:
        r = C.root; ms = [o for o in _desc(r) if o.type == 'MESH' and not o.get('col')]
        lo, hi = bbox(ms); d = hi - lo; ncol = len([o for o in _desc(r) if o.get('col')])
        print(f'STAT {r.name:11s} {tris_of(r):6d} tris  L {d.x:.3f} x B {d.y:.3f} x H {d.z:.3f} m  col {ncol}')
        for o in _desc(r):
            if o.get('part'): print(f'  PART {o.name:24s} pivot {tuple(round(v, 3) for v in o.matrix_world.translation)}  ' +
                                    ' '.join(f'{kk}={o[kk]}' for kk in o.keys() if kk != 'part' and not kk.startswith('_')))
            elif o.type == 'EMPTY' and o.get('mark'): print(f'  MARK {o.name:16s} {tuple(round(v, 3) for v in o.matrix_world.translation)}')
        if '--tris' in ARGS:
            for o in ms: print('   TRIS', o.name, sum(len(p.vertices) - 2 for p in o.data.polygons))

clear_scene()
ids = [i for i in SPECS if not ONLY or i in ONLY]
CARS = []
for i in ids:
    C = Car(SPECS[i]); build_car(C); C.shift = recenter(C.root); CARS.append(C)
ok = check(CARS); stats(CARS)
if not NOAO:
    for C in CARS:
        ms = [o for o in _desc(C.root) if o.type == 'MESH' and not o.get('col')]
        keep = [o for o in ms if not o.name.endswith('.glass')]
        for j, o in enumerate(ms):
            bake_ao(o, strength=.5, dist=.35, samples=20, keep=keep)
            wear(o, bottom=.12, seed=j + 1, amount=.06)
else:
    for C in CARS:
        for o in _desc(C.root):
            if o.type == 'MESH':
                ca = o.data.color_attributes.new('AO', 'BYTE_COLOR', 'CORNER')
                for d_ in ca.data: d_.color = (1, 1, 1, 1)
export_lib([C.root for C in CARS], 'cars')

RES = (1280, 760) if '--final' in ARGS else (900, 534)
def pv(name, eye, tgt, lens=40):
    preview(name, eye, tgt, lens=lens, res=RES, sun=(.95, .25, .9))

if '--nopreview' not in ARGS:
    try: bpy.context.scene.eevee.taa_render_samples = 32 if '--final' in ARGS else 16
    except Exception: pass
    for o in bpy.data.objects:
        if o.name.endswith('.glass'): o.visible_shadow = False
    allr = [C.root for C in CARS]
    for C in CARS:
        for o in [x for q in allr for x in _desc(q)]: o.hide_render = True
        for o in _desc(C.root): o.hide_render = bool(o.get('col'))
        L_ = C.L; pre = 'cars-' + C.id
        pv(pre + '-front', (L_ * .95, -L_ * .72, 1.55), (.15, 0, .55))
        pv(pre + '-heck', (-L_ * .95, L_ * .7, 1.65), (-.2, 0, .6))
        pv(pre + '-seite', (0, -L_ * 1.45, .75), (0, 0, .6), lens=40)
        d = bpy.data.objects[f'{C.R}.door_l']; d.rotation_euler[{'x': 0, 'y': 1, 'z': 2}[d['axis']]] = d['open']
        hx, hy, hz = C.hip
        if C.door == 'gull': pv(pre + '-innen', (hx - .6, 2.1, hz + .85), (hx + .3, 0, hz + .15), lens=24)
        else: pv(pre + '-innen', (hx - .9, 2.0, hz + 1.25), (hx + .25, 0, hz + .15), lens=24)
        if '--cockpit' in ARGS:
            ey = next(o for o in _desc(C.root) if base(o.name) == 'm_eye').matrix_world.translation
            pv(pre + '-cockpit', tuple(ey), tuple(ey + Vector((1, -.15, -.25))), lens=18)
        if C.door == 'gull':       # beide Flügeltüren offen, von vorn schräg
            d2 = bpy.data.objects[f'{C.R}.door_r']; d2.rotation_euler[{'x': 0, 'y': 1, 'z': 2}[d2['axis']]] = d2['open']
            pv(pre + '-tueren', (L_ * .9, -L_ * .55, 1.75), (0, 0, .7), lens=32)
            pv(pre + '-tueren2', (-.2, -3.2, 1.25), (0, 0, .75), lens=28)
            d2.rotation_euler = (0, 0, 0)
        d.rotation_euler = (0, 0, 0)
    if len(CARS) > 1:
        offs = {}
        for i, C in enumerate(CARS):
            offs[C.id] = (len(CARS) - 1 - i - (len(CARS) - 1) / 2) * 2.7; C.root.location.y = offs[C.id]
        for o in [x for q in allr for x in _desc(q)]: o.hide_render = bool(o.get('col'))
        pv('cars-alle', (8.4, -6.4, 2.9), (0, -.3, .55), lens=34)
        for C in CARS: C.root.location.y = 0
print('DONE', 'CHECK OK' if ok else 'CHECK FEHLER')
sys.exit(0 if ok else 1)
