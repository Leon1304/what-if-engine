# Crate & Caliber – Personal (staff.glb): vier eigene stilisierte Low-Poly-Figuren
#   f_stocker (Lagerist: orange Warnweste, Arbeitshose mit Knieschonern, Lederhandschuhe, Funkgerät)
#   f_fitter  (Monteur: blauer Overall, hochgekrempelte Ärmel, Schutzbrille auf der Stirn, Uhr)
#   f_packer  (Packerin: graue Kapuzenjacke, graue Latzschürze, Cutter am Gürtel, Turnschuhe)
#   f_trucker (Fahrer: rote Blousonjacke, Schirmmütze, Vollbart, Klemmbrett-Halter am Gürtel)
#   f_chemist (Laborant, Labor 2.0: weißer Schutzanzug mit Kapuze, Atemschutzmaske mit pinken Filtern, Schutzbrille, blaue Nitrilhandschuhe, gelbe Gummistiefel)
# Vorgaben: crate/AUSBAU.md Abschnitt 5 „staff.glb“, crate/ASSETS.md (Look, Achsen, Teile mit Drehpunkt).
#   /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python crate/blender/b_staff.py [-- --nopreview]
#
# Aufbau je Figur (Wurzel-Empty f_<rolle>, Ursprung zwischen den Füßen auf dem Boden, Blick nach −y; Props kind, role, height):
#   hips (Hüftmitte, Wurzel-Teil) ─ torso (untere Wirbelsäule) ─ head (Halsansatz)          [+ Marke m_head_top]
#                                 │                            ├ arm_l / arm_r (Schulter) ─ forearm_l / forearm_r (Ellenbogen, inkl. Hand)
#                                 │                            │                                                   [+ Marken m_hand_l / m_hand_r]
#                                 │                            └ Marke m_carry (vor der Brust)
#                                 └ leg_l / leg_r (Hüftgelenk) ─ shin_l / shin_r (Knie, inkl. Schuh)
#   _l = linke Körperseite der Figur = +x (Blick −y). Ruhepose: aufrecht, Arme hängen 9° abgespreizt, Ellenbogen 8° gebeugt.
#   Alle Teile unrotiert (lokale Achsen = Modellachsen). Drehung um lokales x (three.js: x): positiv = oberes Ende nach vorn /
#   unteres Ende nach hinten → Bein/Arm vorschwingen x < 0, Knie beugen shin x > 0, Ellenbogen beugen forearm x < 0,
#   Oberkörper/Kopf nicken torso/head x > 0. Arm seitlich heben: arm_l um y negativ / arm_r um y positiv (three.js: um z).
#   Jedes Gelenk ist eine Kugelkappe um den Drehpunkt, die in das Nachbarteil hineinragt → beim Beugen keine Lücken.
import os; __core__ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'core.py'); exec(compile(open(__core__).read(), __core__, 'exec'))

PI = math.pi
PAL.update({
    'staff_skin_a':   ('#e3b48f', .62, 0),     # Haut hell
    'staff_skin_b':   ('#c8906a', .62, 0),     # Haut mittel
    'staff_skin_c':   ('#8a583b', .6, 0),      # Haut dunkel
    'staff_skin_d':   ('#f1caa8', .62, 0),     # Haut sehr hell
    'staff_eye':      ('#1c1e23', .2, 0),
    'staff_eye_w':    ('#f6f3ec', .25, 0),     # Lichtpunkt im Auge
    'staff_lip':      ('#8e4b3e', .6, 0),
    'staff_hair_dk':  ('#3b2a20', .72, 0),     # dunkelbraun
    'staff_hair_bk':  ('#1e1b1a', .68, 0),     # schwarz
    'staff_hair_au':  ('#8f4a26', .7, 0),      # rotbraun
    'staff_hair_gy':  ('#857b72', .74, 0),     # grau meliert
    'staff_vest':     ('#ff7814', .6, 0),      # Warnweste
    'staff_reflect':  ('#cdd3d7', .28, .35),   # Reflexstreifen
    'staff_shirt':    ('#2e3a4e', .86, 0),     # Langarmshirt navy
    'staff_pants':    ('#454a52', .86, 0),     # Arbeitshose anthrazit
    'staff_pants_d':  ('#2b2e33', .86, 0),     # Knieschoner, Verstärkungen, Nähte
    'staff_glove':    ('#c99a5b', .8, 0),      # Lederhandschuh
    'staff_glove_d':  ('#7d5632', .8, 0),
    'staff_overall':  ('#2f63aa', .8, 0),
    'staff_overall_d':('#22487e', .8, 0),
    'staff_hoodie':   ('#a3a8ae', .92, 0),
    'staff_hoodie_d': ('#83888e', .92, 0),     # Bündchen
    'staff_apron':    ('#4a5159', .82, 0),     # Schürze (Canvas)
    'staff_leather':  ('#8a5a33', .62, 0),
    'staff_belt':     ('#2c2522', .6, 0),
    'staff_jeans':    ('#3e5a7e', .86, 0),
    'staff_jeans_d':  ('#2c4260', .86, 0),
    'staff_jacket':   ('#9a302b', .78, 0),
    'staff_jacket_d': ('#2b2c30', .82, 0),     # Bund, Kragen, Bündchen
    'staff_cap':      ('#25344e', .76, 0),
    'staff_patch':    ('#f0a020', .6, 0),      # Logo-Aufnäher
    'staff_boot':     ('#2c2d30', .55, 0),     # Sicherheitsschuh schwarz
    'staff_boot_br':  ('#6f4529', .58, 0),     # Arbeitsstiefel braun
    'staff_sole':     ('#1d1d1f', .9, 0),
    'staff_sole_l':   ('#e7e3db', .8, 0),      # helle Turnschuhsohle
    'staff_sneaker':  ('#5d6773', .82, 0),
    'staff_lace':     ('#d9cfbb', .9, 0),
    'staff_white':    ('#ecebe6', .8, 0),
    'staff_cutter':   ('#f2c11d', .45, 0),
    'staff_radio':    ('#25282c', .55, .1),
    'staff_suit':     ('#eceae0', .78, 0),     # Schutzanzug (Laborant)
    'staff_suit_d':   ('#c9c6b8', .8, 0),      # Nähte, Gummizüge, Reißverschlussleiste
    'staff_nitrile':  ('#3f7fd6', .45, 0),     # Nitrilhandschuh
    'staff_wellie':   ('#e8c22a', .5, 0),      # Gummistiefel
    'staff_filter':   ('#e0559a', .5, 0),      # Atemfilter
    'staff_mask':     ('#2a2d31', .55, 0),
})

# ================================================================ Gelenke (Modellkoordinaten, linke Seite; rechts = x gespiegelt)
HIPS  = Vector((0, .005, .95))       # Hüftmitte (Wurzel-Teil)
SPINE = Vector((0, 0, 1.02))         # untere Wirbelsäule
NECK  = Vector((0, .008, 1.452))     # Halsansatz
SH    = Vector((.183, 0, 1.395))     # Schulter
HIP   = Vector((.092, .005, .905))   # Hüftgelenk
KNEE  = Vector((.09, 0, .50))        # Knie
UA, ABD, BEND = .285, math.radians(9), math.radians(8)
R_UP = Matrix.Rotation(-ABD, 4, 'Y')                       # Oberarm hängt 9° abgespreizt
R_FO = R_UP @ Matrix.Rotation(-BEND, 4, 'X')              # Unterarm zusätzlich 8° nach vorn
ELB  = SH + (R_UP @ Vector((0, 0, -UA)))                    # Ellenbogen
M_UP = Matrix.Translation(SH) @ R_UP                        # lokal (Achse −z ab Drehpunkt) → Modell
M_FO = Matrix.Translation(ELB) @ R_FO

def mx(v): return Vector((-v.x, v.y, v.z))                  # rechte Seite

# ================================================================ Geometrie-Hilfen
def sup(c, p): return math.copysign(abs(c) ** (2.0 / p), c)

def interp(tbl, x):
    if x <= tbl[0][0]: return tbl[0][1]
    for (a, va), (b, vb) in zip(tbl, tbl[1:]):
        if x <= b: return va + (vb - va) * (x - a) / (b - a)
    return tbl[-1][1]

def phi(t):
    """Winkel vom Vorne (t = −π/2) aus, 0 … π."""
    return abs(((t + PI / 2) + PI) % (2 * PI) - PI)

def ftab(tbl): return lambda t: interp(tbl, phi(t))

class Prof:
    """Querschnitts-Profil entlang z: Zeilen (z, rx, ry_vorn, ry_hinten, cx, cy), Superellipse p. pt(z, t): Punkt auf der Fläche
    (t = Winkel, −π/2 = vorn/−y, 0 = +x), nrm(): Außennormale, ps(): Punkt um off entlang der Normalen abgehoben."""
    def __init__(s, rows, p=2.0): s.rows = sorted(rows, key=lambda r: r[0]); s.p = p
    def par(s, z):
        R = s.rows
        if z <= R[0][0]: return R[0][1:]
        if z >= R[-1][0]: return R[-1][1:]
        for a, b in zip(R, R[1:]):
            if z <= b[0]:
                f = (z - a[0]) / (b[0] - a[0]); return tuple(x + (y - x) * f for x, y in zip(a[1:], b[1:]))
    def pt(s, z, t, off=0.0):
        rx, ryf, ryb, cx, cy = s.par(z); c, sn = math.cos(t), math.sin(t)
        return Vector((cx + (rx + off) * sup(c, s.p), cy + ((ryf if sn < 0 else ryb) + off) * sup(sn, s.p), z))
    def nrm(s, z, t):
        e = 1e-3; a = s.pt(z, t + e) - s.pt(z, t - e); b = s.pt(z + e, t) - s.pt(z - e, t); n = a.cross(b)
        if n.length < 1e-9:
            rx, ryf, ryb, cx, cy = s.par(z); n = Vector((math.cos(t), math.sin(t), 0))
        return n.normalized()
    def ps(s, z, t, off=0.0): return s.pt(z, t) + s.nrm(z, t) * off

def xf(bm, m): bmesh.ops.transform(bm, matrix=m, verts=bm.verts); return bm
def mv(bm, v): bmesh.ops.translate(bm, vec=Vector(v), verts=bm.verts); return bm
def mirror(bm):
    bmesh.ops.scale(bm, vec=(-1, 1, 1), verts=bm.verts); bmesh.ops.reverse_faces(bm, faces=bm.faces); return bm

def loft_rings(rings, p0=None, p1=None, recalc=True):
    """Ringe (gleiche Punktzahl) verbinden; p0/p1 = Polpunkt unten/oben (sonst flacher Deckel)."""
    bm = bmesh.new(); vs = [[bm.verts.new(p) for p in r] for r in rings]; n = len(vs[0])
    for a, b in zip(vs, vs[1:]):
        for i in range(n): bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    if p0 is not None:
        v = bm.verts.new(p0)
        for i in range(n): bm.faces.new((vs[0][(i + 1) % n], vs[0][i], v))
    else: bm.faces.new(vs[0][::-1])
    if p1 is not None:
        v = bm.verts.new(p1)
        for i in range(n): bm.faces.new((vs[-1][i], vs[-1][(i + 1) % n], v))
    else: bm.faces.new(vs[-1])
    if recalc: bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm

def solid(P, zs, n=12, p0=None, p1=None, off=0.0):
    """Geschlossener Körper aus dem Profil P an den Höhen zs (aufsteigend), Pole p0 (unten) / p1 (oben) als z-Wert oder Punkt."""
    def pole(q):
        if q is None or isinstance(q, Vector): return q
        rx, ryf, ryb, cx, cy = P.par(q); return Vector((cx, cy, q))
    return loft_rings([[P.pt(z, -PI / 2 + 2 * PI * i / n, off) for i in range(n)] for z in zs], pole(p0), pole(p1))

def patch(P, t0, t1, nt, zlo, zhi, nz, off, closed=False, lip=.006, pole=None, sink=.004):
    """Aufgesetzte Fläche (Haare, Bart, Weste, Taschen, Bänder …) auf Profil P: Spalten t0…t1, Zeilen zlo(t)…zhi(t),
    um off entlang der Normalen abgehoben; die Ränder sind um sink in den Körper eingezogen (weiche Kante, kein Spalt).
    pole = z-Wert: oben mit einem Polpunkt schließen (Haarkappe, Mütze)."""
    Z = lambda f, t: f(t) if callable(f) else f
    if closed: cols = [(t0 + (t1 - t0) * i / nt, False) for i in range(nt)]
    else:
        la = min(lip / .1, (t1 - t0) * .2)
        cols = [(t0, True)] + [(t0 + la + (t1 - t0 - 2 * la) * i / (nt - 1), False) for i in range(nt)] + [(t1, True)]
    bm = bmesh.new(); grid = []
    for t, ce in cols:
        a, b = Z(zlo, t), Z(zhi, t); h = max(b - a, 1e-4); l = min(lip / h, .3)
        top = 1.0 if pole is not None else 1 - l
        ease = (lambda u: 1 - (1 - u) ** 1.6) if pole is not None else (lambda u: u)   # zum Pol hin dichter (Wölbung)
        fr = [(0.0, True)] + [(l + (top - l) * ease(j / (nz - 1)), False) for j in range(nz)] + ([] if pole is not None else [(1.0, True)])
        grid.append([bm.verts.new(P.ps(a + h * f, t, -sink if (ce or re) else off)) for f, re in fr])
    nc = len(grid); nr = len(grid[0])
    for i in range(nc if closed else nc - 1):
        g0, g1 = grid[i], grid[(i + 1) % nc]
        for j in range(nr - 1): bm.faces.new((g0[j], g1[j], g1[j + 1], g0[j + 1]))
    if pole is not None:
        rx, ryf, ryb, cx, cy = P.par(pole); pv = bm.verts.new((cx, cy, pole + off))
        for i in range(nc if closed else nc - 1): bm.faces.new((grid[i][-1], grid[(i + 1) % nc][-1], pv))
    return bm

def sheet(rows_out, rows_in):
    """Dicke Platte aus Reihen (je Reihe Punkte über die Breite): außen rows_out, innen rows_in → geschlossener Körper."""
    return loft_rings([list(o) + list(reversed(i)) for o, i in zip(rows_out, rows_in)])

def sweep(pts, rads, n=8, ref=None, cap=True):
    """Schlauch entlang pts; rads = Radius oder (ra, rb) je Punkt (rb in Richtung ref)."""
    pts = [Vector(p) for p in pts]; L = len(pts); rings = []; u = None
    for i, p in enumerate(pts):
        t = (pts[min(i + 1, L - 1)] - pts[max(i - 1, 0)]).normalized()
        if u is None:
            r0 = Vector(ref) if ref else (Vector((0, 0, 1)) if abs(t.z) < .9 else Vector((1, 0, 0)))
            u = (r0 - t * r0.dot(t)).normalized()
        else: u = (u - t * u.dot(t)).normalized()
        v = t.cross(u); ra, rb = rads[i] if isinstance(rads[i], (tuple, list)) else (rads[i], rads[i])
        rings.append([p + v * math.cos(2 * PI * k / n) * ra + u * math.sin(2 * PI * k / n) * rb for k in range(n)])
    return loft_rings(rings)

HARD = set()   # ids der kantigen Bauteile (Quader, Zylinder) – alles andere wird ganz weich schattiert

def ell(c, r, u=10, v=6, m=None):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=u, v_segments=v, radius=1.0)
    bmesh.ops.scale(bm, vec=r, verts=bm.verts)
    if m is not None: xf(bm, m)
    return mv(bm, c)

def rb(sx, sy, sz, c=(0, 0, 0), m=None):
    """Quader (Mitte c), vorher mit Matrix m gedreht; Fase über obj(..., bev=)."""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=bm.verts)
    if m is not None: xf(bm, m)
    HARD.add(id(bm)); return mv(bm, c)

def cy(r, h, c=(0, 0, 0), seg=10, m=None, r2=None):
    """Zylinder entlang lokal z (Mitte c), mit m gedreht."""
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=h)
    if m is not None: xf(bm, m)
    HARD.add(id(bm)); return mv(bm, c)

def face_to(n, up=(0, 0, 1)):
    """Drehung, die die Vorderseite (−y) eines Bauteils in Richtung n stellt (z bleibt möglichst oben)."""
    yv = -Vector(n).normalized(); xv = yv.cross(Vector(up))
    if xv.length < 1e-6: xv = Vector((1, 0, 0))
    xv.normalize(); zv = xv.cross(yv)
    return Matrix((xv, yv, zv)).transposed().to_4x4()

def onsurf(P, z, t, off, bm):
    """Bauteil (vorn = −y, Mitte im Ursprung) auf die Fläche von P stellen."""
    return mv(xf(bm, face_to(P.nrm(z, t))), P.ps(z, t, off))

# ================================================================ Teile
class Part:
    """Sammelt Meshes eines beweglichen Teils; done() fügt zusammen, setzt den Ursprung exakt auf den Drehpunkt."""
    def __init__(s, fig, pn, pivot, parent):
        s.fig, s.pn, s.pv, s.parent, s.o, s.obj = fig, pn, Vector(pivot), parent, [], None
    def __call__(s, bm, mat, bev=None, sharp=None):
        if sharp is None: sharp = 60 if id(bm) in HARD else 180
        HARD.discard(id(bm)); s.o.append(obj('_k', bm, mat, bev=bev, sharp=sharp)); return s
    def done(s):
        o = join(s.o, f'{s.fig}.{s.pn}'); o.data.transform(Matrix.Translation(-s.pv))
        if isinstance(s.parent, Part): o.parent = s.parent.obj; o.location = s.pv - s.parent.pv
        else: o.parent = s.parent; o.location = s.pv
        o['part'] = s.pn; s.obj = o; return o
    def mark(s, name, at, **props): return mark(name, tuple(Vector(at) - s.pv), s.obj, **props)

class Side:
    """Bauteile einer Körperseite: Geometrie wird für links gebaut (lokal → Modell über m) und für rechts gespiegelt."""
    def __init__(s, part, side, m=None): s.p, s.s, s.m = part, side, m
    def __call__(s, bm, mat, bev=None, sharp=None, local=True):
        if local and s.m is not None: xf(bm, s.m)
        if s.s < 0: mirror(bm)
        s.p(bm, mat, bev=bev, sharp=sharp); return s

# ---------------------------------------------------------------- Profile
TOR = Prof([(.96, .125, .085, .085, 0, 0), (1.00, .142, .095, .092, 0, 0), (1.05, .150, .100, .093, 0, 0),
            (1.12, .153, .104, .093, 0, 0), (1.20, .162, .112, .096, 0, -.004), (1.27, .172, .118, .100, 0, -.006),
            (1.33, .178, .114, .102, 0, -.004), (1.385, .176, .100, .096, 0, 0), (1.42, .152, .082, .086, 0, .005),
            (1.448, .092, .062, .068, 0, .008), (1.466, .058, .050, .055, 0, .008)], p=2.35)
TOR_Z = [.96, 1.00, 1.06, 1.17, 1.27, 1.33, 1.385, 1.42, 1.448, 1.466]
PEL = Prof([(.80, .07, .05, .05, 0, .01), (.84, .140, .088, .094, 0, .012), (.89, .168, .100, .108, 0, .010),
            (.95, .168, .100, .108, 0, .006), (1.00, .152, .096, .100, 0, 0), (1.05, .140, .090, .090, 0, 0),
            (1.09, .125, .080, .080, 0, 0)], p=2.2)
PEL_Z = [.80, .84, .89, .95, 1.00, 1.05, 1.09]
HEAD = Prof([(1.500, .048, .030, .032, 0, -.046), (1.523, .077, .054, .057, 0, -.025), (1.553, .096, .082, .082, 0, -.010),
             (1.593, .102, .098, .095, 0, -.005), (1.638, .107, .106, .105, 0, -.002), (1.683, .106, .104, .108, 0, .002),
             (1.723, .097, .093, .102, 0, .006), (1.753, .078, .073, .086, 0, .008), (1.773, .050, .046, .057, 0, .010),
             (1.783, .022, .020, .026, 0, .010)], p=2.15)
HEAD_Z = [1.500, 1.523, 1.553, 1.593, 1.638, 1.683, 1.723, 1.753, 1.773, 1.783]
HEAD_TOP = 1.787
NECKP = Prof([(1.40, .056, .054, .056, 0, .008), (1.47, .050, .048, .052, 0, .008), (1.53, .047, .045, .050, 0, .012),
              (1.60, .045, .040, .048, 0, .014)])
THIGH = Prof([(.455, .030, .030, .030, .09, 0), (.475, .049, .050, .050, .09, 0), (.50, .058, .060, .058, .09, 0),
              (.56, .062, .064, .062, .09, 0), (.66, .071, .075, .073, .091, 0), (.76, .079, .083, .083, .093, .002),
              (.84, .085, .087, .091, .093, .004), (.905, .088, .088, .092, .092, .005), (.95, .074, .072, .076, .092, .005),
              (.98, .045, .045, .047, .092, .005)], p=2.1)
THIGH_Z = [.455, .475, .50, .56, .66, .76, .84, .905, .95, .98]

def shin_prof(low):
    rows = [(.545, .026, .026, .026, .09, 0), (.53, .044, .044, .046, .09, 0), (.50, .055, .055, .057, .09, 0),
            (.45, .058, .057, .066, .09, .002), (.38, .056, .055, .064, .09, .003), (.30, .051, .050, .055, .09, .004),
            (.22, .047, .046, .049, .09, .005)]
    rows += [(.16, .049, .048, .050, .09, .006), (.105, .052, .052, .053, .09, .008)] if low else \
            [(.17, .056, .056, .058, .09, .006), (.125, .060, .060, .061, .09, .007)]
    return Prof(rows, p=2.1)

UPPER = Prof([(-.322, .020, .020, .020, 0, 0), (-.305, .037, .037, .037, 0, 0), (-.285, .046, .046, .046, 0, 0),
              (-.20, .049, .050, .049, 0, 0), (-.12, .053, .055, .053, 0, 0), (-.05, .057, .058, .058, 0, 0),
              (0, .059, .059, .059, 0, 0), (.025, .052, .052, .052, 0, 0), (.045, .032, .032, .032, 0, 0)])
UPPER_Z = [-.322, -.305, -.285, -.20, -.12, -.05, 0, .025, .045]
FORE = Prof([(-.245, .030, .028, .028, 0, 0), (-.20, .034, .033, .033, 0, 0), (-.14, .040, .039, .039, 0, 0),
             (-.06, .045, .043, .043, 0, 0), (0, .044, .044, .044, 0, 0), (.018, .041, .041, .041, 0, 0),
             (.036, .030, .030, .030, 0, 0)])
FORE_Z = [-.245, -.20, -.14, -.06, 0, .018, .036]

# ================================================================ Figuren
FIGS = {
    'f_stocker': dict(role='stocker', label='Stocker', skin='staff_skin_b', hair='staff_hair_dk', top='staff_shirt', sleeve=0.0,
                      pants='staff_pants', pants_d='staff_pants_d', shoe='boot', shoe_mat='staff_boot', hand='glove',
                      brow=(-.002, .0), nose=1.0),
    'f_fitter':  dict(role='fitter', label='Fitter', skin='staff_skin_d', hair='staff_hair_au', top='staff_overall', sleeve=.002,
                      pants='staff_overall', pants_d='staff_overall_d', shoe='boot', shoe_mat='staff_boot_br', hand='rolled',
                      brow=(.003, .002), nose=1.12),
    'f_packer':  dict(role='packer', label='Packer', skin='staff_skin_c', hair='staff_hair_bk', top='staff_hoodie', sleeve=.006,
                      pants='staff_jeans', pants_d='staff_jeans_d', shoe='sneaker', shoe_mat='staff_sneaker', hand='bare',
                      brow=(-.003, .003), nose=.92),
    'f_trucker': dict(role='trucker', label='Trucker', skin='staff_skin_a', hair='staff_hair_gy', top='staff_jacket', sleeve=.007,
                      pants='staff_jeans', pants_d='staff_jeans_d', shoe='boot', shoe_mat='staff_boot_br', hand='bare',
                      brow=(.0, -.003), nose=1.05),
    'f_chemist': dict(role='chemist', label='Chemist', skin='staff_skin_b', hair='staff_hair_bk', top='staff_suit', sleeve=.009,
                      pants='staff_suit', pants_d='staff_suit_d', shoe='boot', shoe_mat='staff_wellie', hand='nitrile',
                      brow=(.002, .0), nose=.98),
}

# ---------------------------------------------------------------- Becken (hips)
def build_hips(f, F, r):
    K = Part(f, 'hips', HIPS, r); role = F['role']
    K(solid(PEL, PEL_Z, 12, .79, 1.105), F['pants'])
    # Hosenschlitz, Eingrifftaschen, Gesäßtaschen
    K(patch(PEL, -PI / 2 - .05, -PI / 2 + .05, 2, .885, .975, 3, .003, lip=.004), F['pants_d'])
    for s in (1, -1):
        if role != 'packer': K(sweep([PEL.ps(z, -PI / 2 + s * a, .003) for z, a in ((.972, .52), (.94, .68), (.905, .86), (.885, 1.02))], [.0035] * 4, n=5), F['pants_d'])
        K(patch(PEL, PI / 2 - s * .46 - .2, PI / 2 - s * .46 + .2, 3, .875, .95, 2, .005, lip=.005), F['pants'])
        K(sweep([PEL.ps(.951, PI / 2 - s * .46 + u * .19, .006) for u in (-1, 0, 1)], [.003] * 3, n=4), F['pants_d'])
    if role == 'chemist':   # Schutzanzug: Gummizug in der Taille (Falten), kein Gürtel
        K(patch(PEL, -PI / 2, 3 * PI / 2, 22, .975, 1.01, 2, .007, closed=True), 'staff_suit_d')
        for i in range(8): K(onsurf(PEL, .992, -PI / 2 + i * 2 * PI / 8, .011, rb(.006, .004, .03)), 'staff_suit_d')
    elif role == 'fitter':
        K(patch(PEL, -PI / 2, 3 * PI / 2, 22, .975, 1.02, 2, .006, closed=True), 'staff_overall_d')            # Gummibund
        for s in (1, -1): K(onsurf(PEL, .997, -PI / 2 + s * 1.25, .008, cy(.008, .006, m=Matrix.Rotation(PI / 2, 4, 'X'))), 'latch')
    else:
        K(patch(PEL, -PI / 2, 3 * PI / 2, 20, .975, 1.025, 2, .010, closed=True), 'staff_belt')               # Gürtel
        K(onsurf(PEL, 1.0, -PI / 2, .014, rb(.054, .010, .044)), 'latch', bev=(.004, 1))                     # Schnalle
        K(onsurf(PEL, 1.0, -PI / 2, .019, rb(.034, .006, .026)), 'staff_belt', bev=(.003, 1))
        for a in (-PI / 2 + .62, -PI / 2 - .62, -.15, -PI + .15, PI / 2):
            K(onsurf(PEL, 1.0, a, .015, rb(.014, .007, .058)), F['pants'])                   # Gürtelschlaufen
    if role == 'stocker':   # Funkgerät hinten links am Gürtel
        m = face_to(PEL.nrm(.95, .55))
        c = PEL.ps(.95, .55, .034)
        K(mv(xf(rb(.056, .032, .1), m), c), 'staff_radio', bev=(.006, 1))
        K(mv(xf(rb(.044, .004, .05, (0, -.017, .012)), m), c), 'staff_pants_d')                            # Gitter
        K(mv(xf(cy(.006, .07, (.016, 0, .085), seg=6), m), c), 'rubber')                                          # Antenne
        K(mv(xf(cy(.008, .012, (-.014, 0, .056), seg=8), m), c), 'gun_orange')                                    # Drehknopf
        K(mv(xf(rb(.03, .006, .07, (0, .02, .0)), m), c), 'latch')                                         # Gürtelclip
    if role == 'packer':    # Cutter im Lederholster vorn links am Gürtel
        t = -PI / 2 + .78; m = face_to(PEL.nrm(.95, t)); c = PEL.ps(.95, t, .026)
        K(mv(xf(rb(.05, .022, .085), m), c), 'staff_leather', bev=(.005, 1))
        K(mv(xf(rb(.05, .006, .03, (0, .012, .048)), m), c), 'staff_leather')                              # Schlaufe über den Gürtel
        K(mv(xf(rb(.03, .016, .07, (0, -.002, .068)), m), c), 'staff_cutter', bev=(.005, 1))
        K(mv(xf(rb(.032, .018, .022, (0, -.002, .06)), m), c), 'rubber')                                   # Griffzone
        K(mv(xf(rb(.012, .004, .016, (0, -.002, .108)), m), c), 'gun_steel')                               # Klinge
        K(mv(xf(rb(.008, .006, .016, (.008, -.011, .088)), m), c), 'gun_metal')                             # Schieber
        for z in (-.02, .02): K(mv(xf(cy(.003, .004, (0, -.012, z), seg=5, m=Matrix.Rotation(PI / 2, 4, 'X')), m), c), 'latch')
    if role == 'trucker':   # Klemmbrett im Halter hinten rechts am Gürtel
        t = PI - .85; m = face_to(PEL.nrm(.93, t)); c = PEL.ps(.93, t, .018)
        K(mv(xf(rb(.09, .016, .11, (0, 0, .03)), m), c), 'staff_leather', bev=(.006, 1))                   # Halter
        K(mv(xf(rb(.07, .008, .03, (0, .010, .09)), m), c), 'staff_leather')                               # Gürtelschlaufe
        for x in (-.032, .032): K(mv(xf(cy(.004, .004, (x, -.009, .055), seg=5, m=Matrix.Rotation(PI / 2, 4, 'X')), m), c), 'latch')
        b = Matrix.Rotation(.08, 4, 'Y')
        K(mv(xf(xf(rb(.17, .006, .23, (0, -.014, -.02)), b), m), c), 'cardboard_d')         # Brett
        K(mv(xf(xf(rb(.15, .002, .19, (0, -.018, -.035)), b), m), c), 'paper')                             # Formular
        for i in range(4): K(mv(xf(xf(rb(.1 - (i % 2) * .03, .001, .006, (-.015 + (i % 2) * .015, -.0195, .02 - i * .034)), b), m), c), 'staff_pants_d')
        K(mv(xf(xf(rb(.07, .012, .028, (0, -.016, .085)), b), m), c), 'chrome', bev=(.004, 1))             # Klemme
    return K

# ---------------------------------------------------------------- Oberkörper (torso)
def build_torso(f, F, hips):
    K = Part(f, 'torso', SPINE, hips); role = F['role']; top = F['top']
    K(solid(TOR, TOR_Z, 12, .93, 1.47), top)
    if role == 'stocker':
        K(torus(.06, .009, at=(0, .008, 1.458), seg=12, seg2=4, axis='Z'), top)                              # Rundkragen
        vz = ftab([(0, 1.29), (.22, 1.35), (.45, 1.425), (.7, 1.444), (PI, 1.448)])
        K(patch(TOR, -PI / 2, 3 * PI / 2, 16, 1.03, vz, 6, .013, closed=True), 'staff_vest')               # Warnweste
        K(patch(TOR, -PI / 2 - .035, -PI / 2 + .035, 2, 1.032, 1.292, 6, .016, lip=.003), 'staff_pants_d')  # Reißverschluss
        for z0 in (1.10, 1.20):
            K(patch(TOR, -PI / 2, 3 * PI / 2, 16, z0, z0 + .036, 2, .018, closed=True, lip=.004), 'staff_reflect')
        for s in (1, -1):
            for tc, zt in ((-PI / 2 + s * .56, 1.41), (PI / 2 - s * .56, 1.44)):
                K(patch(TOR, tc - .085, tc + .085, 2, 1.238, zt, 4, .018, lip=.004), 'staff_reflect')
            t = -PI / 2 + s * .6
            K(onsurf(TOR, 1.07, t, .018, rb(.075, .01, .06)), 'staff_vest', bev=(.004, 1))                # Taschen unten
            K(onsurf(TOR, 1.098, t, .022, rb(.08, .008, .02)), 'staff_vest')
        t = -PI / 2 - .36                                                                                  # Ausweis rechts
        K(onsurf(TOR, 1.305, t, .02, rb(.04, .004, .056)), 'staff_white', bev=(.002, 1))
        K(onsurf(TOR, 1.31, t, .0225, rb(.02, .001, .024)), 'staff_shirt')
        K(onsurf(TOR, 1.338, t, .021, rb(.01, .006, .012)), 'chrome')
        K(onsurf(TOR, 1.31, -PI / 2 + .36, .023, cy(.005, .07, seg=6)), 'gun_red')  # Stift
    if role == 'fitter':
        K(patch(TOR, -PI / 2 - .03, -PI / 2 + .03, 2, 1.0, 1.415, 8, .005, lip=.003), 'staff_overall_d')    # Reißverschluss
        K(onsurf(TOR, 1.385, -PI / 2, .012, rb(.012, .006, .024)), 'latch', bev=(.003, 1))
        K(patch(TOR, -PI / 2 + .3, 3 * PI / 2 - .3, 18, 1.405, 1.5, 2, .013), 'staff_overall_d')             # Kragen
        for s in (1, -1):
            K(onsurf(TOR, 1.425, -PI / 2 + s * .3, .012, rb(.05, .008, .045, m=Matrix.Rotation(s * .5, 4, 'Y'))), 'staff_overall_d', bev=(.004, 1))
        t = -PI / 2 + .5                                                                                   # Brusttasche + Stifte
        K(onsurf(TOR, 1.25, t, .009, rb(.08, .012, .09)), top, bev=(.004, 1))
        K(onsurf(TOR, 1.29, t, .016, rb(.084, .01, .028)), 'staff_overall_d', bev=(.003, 1))
        for dx, mat in ((-.02, 'gun_red'), (-.006, 'staff_white')):
            m = face_to(TOR.nrm(1.29, t)); c = TOR.ps(1.29, t, .007)
            K(mv(xf(cy(.0055, .07, (dx, 0, .02)), m), c), mat); K(mv(xf(rb(.003, .004, .03, (dx, -.0065, .035)), m), c), 'chrome')
        t = -PI / 2 - .5                                                                                   # Namensschild
        K(onsurf(TOR, 1.28, t, .007, rb(.075, .004, .026)), 'staff_white', bev=(.002, 1))
        K(onsurf(TOR, 1.28, t, .0095, rb(.05, .001, .006)), 'staff_overall_d')
        K(onsurf(TOR, 1.30, PI / 2, .006, rb(.10, .004, .10, m=Matrix.Rotation(PI / 4, 4, 'Y'))), 'staff_patch', bev=(.004, 1))   # Logo hinten
    if role == 'packer':
        K(patch(TOR, -PI / 2, 3 * PI / 2, 16, 1.03, 1.066, 2, .006, closed=True), 'staff_hoodie_d')         # Bund
        hood = [(.075, -.035, 1.41), (.105, .015, 1.44), (.085, .075, 1.468), (.0, .112, 1.478)]
        hood = [Vector(p) for p in hood]; hood = hood + [mx(p) for p in reversed(hood[:-1])]
        rads = [(.026, .02), (.042, .03), (.05, .036), (.055, .04), (.05, .036), (.042, .03), (.026, .02)]
        K(sweep(hood, rads, n=8, ref=(0, 0, 1)), top)                                                    # Kapuze (liegt im Nacken)
        K(sweep([p + Vector((0, .004, .006)) for p in hood[1:-1]], [(.03, .02), (.036, .026), (.04, .028), (.036, .026), (.03, .02)], n=6, ref=(0, 0, 1)), 'staff_hoodie_d')
        # Schürze (Latz + Rock in einem Stück, hängt am Bund)
        zs = [1.33, 1.24, 1.15, 1.08, 1.0, .95, .86, .76]
        ro, ri = [], []
        for z in zs:
            w = .56 if z > 1.16 else interp([(.76, .74), (.9, .86), (1.03, .9), (1.16, .58)], z)
            ts = [-PI / 2 - w + 2 * w * i / 6 for i in range(7)]
            if z >= 1.06: P, off = TOR, .014
            else: P, off = PEL, .024
            zz = max(z, .95); fl = (.95 - z) / .19 if z < .95 else 0
            o = [P.ps(zz, t, off) + Vector((P.nrm(zz, t).x * .04 * fl, -.09 * fl, z - zz)) for t in ts]   # Rock hängt steif nach vorn
            ro.append(o); ri.append([p - (P.nrm(zz, t) * .006 if z >= .95 else Vector((0, -.006, 0))) for p, t in zip(o, ts)])
        K(sheet(ro, ri), 'staff_apron', sharp=60)
        K(patch(TOR, -PI / 2, 3 * PI / 2, 16, 1.062, 1.082, 2, .02, closed=True, lip=.004), 'staff_apron')  # Bänder
        bow = TOR.ps(1.072, PI / 2, .024)
        for s in (1, -1):
            K(ell(bow + Vector((s * .03, .01, .006)), (.03, .01, .016), 6, 4, Matrix.Rotation(s * .3, 4, 'Y')), 'staff_apron')
            K(sweep([bow + Vector((s * .008, .004, 0)), bow + Vector((s * .02, .012, -.05)), bow + Vector((s * .03, .012, -.11))], [(.012, .003)] * 3, n=6, ref=(0, 1, 0)), 'staff_apron')
        K(ell(bow + Vector((0, .006, 0)), (.012, .01, .013), 6, 3), 'staff_apron')
        for s in (1, -1):                                                                                  # Nackenband
            a = TOR.ps(1.325, -PI / 2 + s * .5, .016)
            K(sweep([a, a + Vector((s * -.01, .02, .07)), Vector((s * .068, .03, 1.468)), Vector((s * .05, .075, 1.478)), Vector((0, .085, 1.48))],
                    [(.011, .003)] * 5, n=4, ref=(0, -1, .3)), 'staff_apron')
        K(onsurf(TOR, 1.22, -PI / 2, .021, rb(.11, .008, .08)), 'staff_apron', bev=(.004, 1))               # Latztasche
        for dx, mat in ((-.03, 'gun_red'), (-.018, 'staff_cap'), (.025, 'staff_cutter')):
            m = face_to(TOR.nrm(1.25, -PI / 2)); c = TOR.ps(1.25, -PI / 2, .02)
            K(mv(xf(cy(.006, .06, (dx, 0, .02), seg=6), m), c), mat)
        for s in (1, -1):                                                                                  # Kordeln
            a = Vector((s * .03, -.07, 1.42))
            K(sweep([a, a + Vector((0, -.03, -.04)), a + Vector((s * .004, -.075, -.12))], [.004] * 3, n=5), 'staff_white')
            K(cy(.006, .022, a + Vector((s * .004, -.075, -.13)), seg=6), 'staff_hoodie_d')
    if role == 'chemist':
        K(patch(TOR, -PI / 2 - .05, -PI / 2 + .05, 2, 1.0, 1.44, 8, .008, lip=.004), 'staff_suit_d')        # Abdeckleiste
        K(onsurf(TOR, 1.425, -PI / 2 + .03, .012, rb(.012, .006, .03)), 'latch', bev=(.003, 1))           # Zipper
        K(patch(TOR, -PI / 2 + .18, 3 * PI / 2 - .18, 18, 1.41, 1.49, 2, .014), 'staff_suit')              # Kapuzenansatz/Kragen
        t = -PI / 2 + .52                                                                                    # Klebeband mit Namen
        K(onsurf(TOR, 1.3, t, .01, rb(.1, .004, .03)), 'hazard_y', bev=(.002, 1))
        K(onsurf(TOR, 1.3, t, .0125, rb(.07, .001, .008)), 'staff_mask')
        K(onsurf(TOR, 1.28, -PI / 2 - .5, .01, rb(.06, .004, .06)), 'staff_suit_d', bev=(.003, 1))         # Ausweis-Hülle
        K(onsurf(TOR, 1.282, -PI / 2 - .5, .0125, rb(.045, .001, .03)), 'staff_white')
        K(onsurf(TOR, 1.27, PI / 2, .008, rb(.16, .004, .05)), 'staff_filter', bev=(.003, 1))              # Rücken: Leuchtstreifen
        for z in (1.14, 1.06):                                                                               # Knitterfalten
            K(patch(TOR, -PI / 2 + .9, -PI / 2 + 1.5, 3, z, z + .012, 2, .006, lip=.003), 'staff_suit_d')
    if role == 'trucker':
        K(patch(TOR, -PI / 2, 3 * PI / 2, 22, 1.03, 1.085, 2, .014, closed=True), 'staff_jacket_d')         # Strickbund
        K(patch(TOR, -PI / 2 + .2, 3 * PI / 2 - .2, 18, 1.40, 1.50, 2, .016), 'staff_jacket_d')            # Stehkragen
        K(patch(TOR, -PI / 2 - .025, -PI / 2 + .025, 2, 1.07, 1.44, 8, .012, lip=.003), 'staff_jacket_d')   # Reißverschluss
        K(onsurf(TOR, 1.40, -PI / 2, .018, rb(.012, .006, .026)), 'latch', bev=(.003, 1))
        K(torus(.054, .006, at=(0, .006, 1.462), seg=12, seg2=4, axis='Z'), 'staff_white')                 # T-Shirt-Kragen
        for s in (1, -1):
            t = -PI / 2 + s * .52
            K(onsurf(TOR, 1.235, t, .014, rb(.09, .012, .095)), 'staff_jacket', bev=(.004, 1))            # Brusttaschen
            K(onsurf(TOR, 1.282, t, .02, rb(.096, .01, .032)), 'staff_jacket_d')
            K(onsurf(TOR, 1.276, t, .026, cy(.007, .005, seg=6, m=Matrix.Rotation(PI / 2, 4, 'X'))), 'latch')
        K(onsurf(TOR, 1.27, PI / 2, .008, cy(.05, .004, seg=8, m=Matrix.Rotation(PI / 2, 4, 'X'))), 'staff_patch')  # Logo hinten
        K(onsurf(TOR, 1.27, PI / 2, .011, cy(.032, .004, seg=8, m=Matrix.Rotation(PI / 2, 4, 'X'))), 'staff_cap')
    return K

# ---------------------------------------------------------------- Kopf (head)
HL = {   # Haaransatz je Frisur (Winkel vom Gesicht aus → Höhe)
    'crop': [(0, 1.712), (.5, 1.703), (.9, 1.68), (1.08, 1.62), (1.25, 1.62), (1.36, 1.672), (1.8, 1.672), (2.05, 1.625), (2.5, 1.588), (PI, 1.575)],
    'part': [(0, 1.708), (.5, 1.70), (.9, 1.678), (1.08, 1.63), (1.25, 1.63), (1.36, 1.672), (1.8, 1.672), (2.05, 1.63), (2.5, 1.59), (PI, 1.578)],
    'long': [(0, 1.70), (.4, 1.695), (.85, 1.67), (1.12, 1.62), (1.3, 1.65), (1.38, 1.672), (1.8, 1.672), (2.1, 1.60), (2.5, 1.56), (PI, 1.55)],
    'short': [(0, 1.712), (.5, 1.705), (.9, 1.682), (1.08, 1.63), (1.25, 1.63), (1.36, 1.674), (1.8, 1.674), (2.05, 1.63), (2.5, 1.59), (PI, 1.58)],
}
BEARD_TOP = [(0, 1.548), (.3, 1.552), (.55, 1.575), (.85, 1.60), (1.1, 1.63), (1.4, 1.645)]

def build_head(f, F, torso):
    K = Part(f, 'head', NECK, torso); role = F['role']; skin = F['skin']; hair = F['hair']
    K(solid(NECKP, [1.40, 1.47, 1.53, 1.60], 8, 1.395, 1.605), skin)
    K(solid(HEAD, HEAD_Z, 16, Vector((0, -.03, 1.493)), HEAD_TOP), skin)
    for s in (1, -1):
        te = -PI / 2 + s * .40
        m = Matrix.Rotation(te + PI / 2, 4, 'Z')
        e = HEAD.ps(1.645, te, -.0015)
        K(ell(e, (.0125, .009, .0165), 8, 4, m), 'staff_eye')                                           # Augen
        K(ell(e + (m @ Vector((-s * .0035, -.0085, .0055))), (.0036, .002, .0036), 5, 3), 'staff_eye_w')
        bs, bt = F['brow']
        pts = [HEAD.ps(1.681 + .0045 * (1 - u * u) + bt * u + bs, -PI / 2 + s * (.40 + u * .16), .003) for u in (-1, -.35, .35, 1)]
        K(sweep(pts, [(.0045, .0035), (.0062, .004), (.0058, .004), (.004, .003)], n=5, ref=(0, 0, 1)), hair)  # Brauen
        ea = HEAD.pt(1.632, 0 if s > 0 else PI)
        if role != 'chemist': K(ell(ea + Vector((s * .004, .004, 0)), (.012, .024, .034), 6, 4, Matrix.Rotation(-.12, 4, 'X')), skin)    # Ohren (Laborant: unter der Kapuze)
        if role == 'packer': K(ell(ea + Vector((s * .008, -.004, -.034)), (.0045, .0045, .0045), 5, 3), 'gold')
    ns = F['nose']
    K(ell(HEAD.ps(1.613, -PI / 2, .002), (.0145 * ns, .02, .026 * ns), 8, 5, Matrix.Rotation(.25, 4, 'X')), skin)   # Nase
    K(ell(HEAD.ps(1.598, -PI / 2, .014 * ns), (.0135 * ns, .012, .0115), 6, 4), skin)
    if role != 'chemist': K(sweep([HEAD.ps(1.566 + .004 * u * u, -PI / 2 + u * .22, .001) for u in (-1, -.5, 0, .5, 1)], [.0028, .0034, .0036, .0034, .0028], n=6), 'staff_lip')
    # Frisuren / Bärte / Kopfbedeckung
    style = {'stocker': 'crop', 'fitter': 'part', 'packer': 'long', 'trucker': 'short', 'chemist': 'short'}[role]
    hoff = {'crop': .011, 'part': .016, 'long': .015, 'short': .009}[style]
    if role == 'chemist': K(patch(HEAD, -PI / 2 - .7, -PI / 2 + .7, 6, ftab(HL[style]), 1.73, 2, hoff, lip=.005), hair)   # nur der Haaransatz unter der Kapuze
    else: K(patch(HEAD, -PI / 2, 3 * PI / 2, 16, ftab(HL[style]), 1.783, 6 if role != 'trucker' else 3, hoff, closed=True, pole=HEAD_TOP, lip=.007), hair)
    top_z = HEAD_TOP + hoff
    if role == 'stocker':
        K(ell(Vector((.01, -.055, 1.768)), (.055, .04, .016), 6, 4, Matrix.Rotation(-.35, 4, 'X')), hair)          # Tolle
        K(patch(HEAD, -PI / 2 - 1.35, -PI / 2 + 1.35, 12, 1.50, ftab(BEARD_TOP), 3, .006), hair)                  # kurzer Bart
        K(ell(Vector((0, -.06, 1.508)), (.03, .02, .016), 6, 4), hair)
        K(sweep([HEAD.ps(1.583 - .006 * abs(u) ** 1.4, -PI / 2 + u * .3, .004) for u in (-1, -.5, 0, .5, 1)], [(.004, .003), (.0055, .004), (.006, .004), (.0055, .004), (.004, .003)], n=5, ref=(0, 0, 1)), hair)
    if role == 'fitter':
        K(ell(Vector((-.03, -.03, 1.77)), (.06, .07, .02), 8, 4, Matrix.Rotation(.25, 4, 'Y')), hair)          # Scheitel-Volumen
        K(sweep([HEAD.ps(1.584 - .014 * abs(u) ** 1.6, -PI / 2 + u * .34, .006) for u in (-1, -.6, -.2, .2, .6, 1)],
                [(.005, .004), (.009, .006), (.01, .007), (.01, .007), (.009, .006), (.005, .004)], n=6, ref=(0, 0, 1)), hair)  # Schnurrbart
        # Schutzbrille auf der Stirn: Band rundum, zwei Gläser
        K(patch(HEAD, -PI / 2, 3 * PI / 2, 16, ftab([(0, 1.725), (PI, 1.672)]), ftab([(0, 1.745), (PI, 1.692)]), 2, .019, closed=True, lip=.004), 'rubber')
        for s in (1, -1):
            t = -PI / 2 + s * .33; n = HEAD.nrm(1.74, t); m = face_to(n) @ Matrix.Rotation(PI / 2, 4, 'X')
            c = HEAD.ps(1.74, t, .032)
            K(mv(xf(cy(.027, .02, r2=.024, seg=8), m), c), 'rubber')
            K(mv(xf(cy(.022, .004, (0, 0, .011), seg=8), m), c), 'lens')
            K(mv(xf(torus(.023, .003, seg=8, seg2=3, axis='Z'), m), c + n * .011), 'gun_orange')
        K(sweep([HEAD.ps(1.742, -PI / 2 + u * .08, .04) for u in (-1, 0, 1)], [.005] * 3, n=6), 'rubber')
        top_z = HEAD_TOP + .03
    if role == 'packer':
        K(ell(Vector((0, .088, 1.732)), (.052, .045, .048), 8, 5), hair)                                         # Dutt
        K(torus(.034, .008, at=(0, .06, 1.73), seg=10, seg2=4, axis='Y'), 'staff_patch')
        K(ell(Vector((-.045, -.06, 1.735)), (.055, .035, .028), 8, 5, Matrix.Rotation(-.5, 4, 'Y') @ Matrix.Rotation(-.3, 4, 'X')), hair)  # Pony
        for s in (1, -1): K(sweep([HEAD.ps(z, -PI / 2 + s * 1.02, .012) for z in (1.69, 1.65, 1.61, 1.585)], [.012, .011, .008, .004], n=5), hair)  # Strähnen
        top_z = HEAD_TOP + hoff
    if role == 'trucker':
        K(patch(HEAD, -PI / 2 - 1.35, -PI / 2 + 1.35, 12, 1.50, ftab(BEARD_TOP), 3, .02), hair)                   # Vollbart
        K(ell(Vector((0, -.066, 1.51)), (.05, .036, .036), 6, 4), hair)
        K(sweep([HEAD.ps(1.584 - .016 * abs(u) ** 1.5, -PI / 2 + u * .33, .008) for u in (-1, -.6, -.2, .2, .6, 1)],
                [(.006, .005), (.01, .007), (.011, .008), (.011, .008), (.01, .007), (.006, .005)], n=6, ref=(0, 0, 1)), hair)
        cz = ftab([(0, 1.708), (1.4, 1.69), (PI, 1.668)])
        K(patch(HEAD, -PI / 2, 3 * PI / 2, 20, cz, 1.783, 3, .026, closed=True, pole=HEAD_TOP, lip=.006), 'staff_cap')   # Mütze
        K(patch(HEAD, -PI / 2 - .3, -PI / 2 + .3, 4, 1.724, 1.758, 2, .029, lip=.004), 'staff_patch')            # Aufnäher
        K(patch(HEAD, -PI / 2 - .2, -PI / 2 + .2, 3, 1.734, 1.748, 2, .031, lip=.003), 'staff_cap')
        K(ell(Vector((0, .01, HEAD_TOP + .028)), (.012, .012, .007), 6, 3), 'staff_cap')                         # Knopf
        K(patch(HEAD, PI / 2 - .2, PI / 2 + .2, 3, cz, lambda t: cz(t) + .03, 2, .029, lip=.004), 'staff_jacket_d')  # Verschluss
        ro, ri = [], []                                                                                            # Schirm
        us = [-1 + 2 * i / 8 for i in range(9)]
        for k, fr in enumerate((0, .5, 1)):
            row = []
            for u in us:
                t = -PI / 2 + u * .98; base = HEAD.ps(cz(t) + .002, t, .024)
                d = HEAD.nrm(cz(t), t); d = Vector((d.x, d.y, 0)).normalized()
                L = .088 * (1 - u * u) ** .55 + .006
                row.append(base + d * L * fr + Vector((0, 0, -.012 * fr * fr - .004 * fr)))
            ro.append(row); ri.append([p + Vector((0, 0, -.007)) for p in row])
        K(sheet(ro, ri), 'staff_cap', sharp=50)
        top_z = HEAD_TOP + .035
    if role == 'chemist':
        # Kapuze: Kappe oben, Seiten/hinten bis zum Hals, Gesicht frei (vorn ±0,78 rad unter 1,715 m), Gummizug um das Gesicht
        K(patch(HEAD, -PI / 2, 3 * PI / 2, 14, 1.712, 1.783, 3, .024, closed=True, pole=HEAD_TOP, lip=.006), 'staff_suit')
        K(patch(HEAD, -PI / 2 + .78, 3 * PI / 2 - .78, 12, 1.50, 1.716, 4, .024, lip=.006), 'staff_suit')
        K(patch(NECKP, -PI / 2 + .5, 3 * PI / 2 - .5, 10, 1.42, 1.53, 2, .03, lip=.005), 'staff_suit')
        rim = [HEAD.ps(z, -PI / 2 + u * .8, .022) for z, u in ((1.51, -1), (1.6, -1.02), (1.69, -.95), (1.722, -.5), (1.728, 0), (1.722, .5), (1.69, .95), (1.6, 1.02), (1.51, 1))]
        K(sweep(rim, [(.008, .006)] * len(rim), n=4), 'staff_suit_d')
        K(patch(HEAD, -PI / 2 + .9, 3 * PI / 2 - .9, 8, 1.59, 1.604, 2, .027, lip=.003), 'staff_mask')     # Maskenband hinten
        # Atemschutzmaske: Körper über Mund/Nase, zwei Filter seitlich, Ausatemventil
        mc = HEAD.ps(1.578, -PI / 2, .028)
        K(ell(mc, (.048, .034, .042), 8, 5, Matrix.Rotation(.2, 4, 'X')), 'staff_mask')
        K(ell(mc + Vector((0, -.03, -.012)), (.018, .01, .018), 8, 4), 'rubber')
        for s_ in (1, -1):
            d = Vector((s_ * .8, -.6, -.08)).normalized(); c = mc + Vector((s_ * .04, -.012, -.006))
            m = face_to(d) @ Matrix.Rotation(PI / 2, 4, 'X')
            K(mv(xf(cy(.026, .028, (0, 0, .014), seg=10), m), c), 'staff_filter')
            K(mv(xf(cy(.02, .004, (0, 0, .03), seg=10), m), c), 'staff_mask')
            for k in range(2): K(mv(xf(torus(.0265, .0025, at=(0, 0, .009 + k * .01), seg=10, seg2=3, axis='Z'), m), c), 'staff_suit_d')
        # Schutzbrille: Rahmen + Scheibe vor beiden Augen, Band über der Kapuze
        K(patch(HEAD, -PI / 2 + .7, 3 * PI / 2 - .7, 8, 1.632, 1.652, 2, .028, lip=.003), 'staff_mask')
        gc = HEAD.ps(1.645, -PI / 2, .022)
        go = [gc + Vector((u * .07, .012 * u * u, .022 * (1 - abs(u)) ** .3 - .006)) for u in (-1, -.5, 0, .5, 1)]
        K(sweep(go, [(.02, .008), (.022, .008), (.017, .008), (.022, .008), (.02, .008)], n=4, ref=(0, -1, 0)), 'rubber')
        K(sweep([p + Vector((0, -.008, 0)) for p in go], [(.016, .002)] * 5, n=4, ref=(0, -1, 0)), 'lens')
        top_z = HEAD_TOP + .03
    K.top_z = top_z
    return K

# ---------------------------------------------------------------- Arme
def build_arm(f, F, torso, s):
    sfx = 'l' if s > 0 else 'r'; pv = SH if s > 0 else mx(SH)
    K = Part(f, 'arm_' + sfx, pv, torso); S = Side(K, s, M_UP); role = F['role']; e = F['sleeve']
    S(solid(UPPER, UPPER_Z, 8, -.33, .056, off=e), F['top'])
    if role == 'trucker':
        S(patch(UPPER, -PI / 2 - .35, -PI / 2 + .35, 3, -.13, -.07, 2, e + .004, lip=.004), 'staff_patch')     # Ärmel-Aufnäher
        S(patch(UPPER, -PI / 2 - .25, -PI / 2 + .25, 3, -.12, -.08, 2, e + .006, lip=.003), 'staff_cap')
    if role == 'fitter':
        S(patch(UPPER, 0 - .45, 0 + .45, 4, -.12, -.05, 2, e + .004, lip=.004), 'staff_white')                 # Flagge/Abzeichen
        S(patch(UPPER, 0 - .3, 0 + .3, 3, -.105, -.065, 2, e + .006, lip=.003), 'staff_overall_d')
    return K

def hand(S, mat, glove):
    g = .0018 if glove else 0
    P = Prof([(-.336, .012 + g, .034 + g, .034 + g, -.004, 0), (-.322, .018 + g, .043 + g, .043 + g, -.004, 0),
              (-.29, .021 + g, .045 + g, .045 + g, -.003, 0), (-.255, .019 + g, .037 + g, .037 + g, -.002, 0),
              (-.228, .016 + g, .026 + g, .026 + g, -.001, 0)], p=2.6)
    # Handfläche zeigt zum Körper (−x lokal), Daumen nach vorn (−y)
    S(solid(P, [-.336, -.322, -.29, -.255, -.228], 8, Vector((-.004, 0, -.34)), Vector((-.001, 0, -.222))), mat)
    for y, L, rr in ((-.031, .072, .0098), (-.011, .08, .0102), (.009, .075, .0098), (.027, .06, .0088)):
        rr += g
        pts = [(-.003, y, -.315), (-.006, y * 1.03, -.315 - .4 * L), (-.014, y * 1.05, -.315 - .75 * L), (-.024, y * 1.06, -.315 - L), (-.028, y * 1.06, -.315 - L - .004)]
        S(sweep([pts[0], pts[1], pts[3], pts[4]], [rr, rr * .95, rr * .8, rr * .35], n=4), mat)
    S(sweep([(-.004, -.026, -.242), (-.014, -.047, -.268), (-.026, -.055, -.304), (-.03, -.054, -.313)],
            [.0125 + g, .0112 + g, .0088 + g, .004], n=5), mat)

def build_forearm(f, F, arm, s):
    sfx = 'l' if s > 0 else 'r'; pv = ELB if s > 0 else mx(ELB)
    K = Part(f, 'forearm_' + sfx, pv, arm); S = Side(K, s, M_FO); role = F['role']; e = F['sleeve']; skin = F['skin']
    kind = F['hand']
    if kind == 'rolled':     # hochgekrempelt: Stoff bis knapp unter den Ellenbogen, darunter Haut
        S(solid(FORE, FORE_Z, 8, None, .05, off=0), skin)
        S(solid(FORE, [-.05, 0, .018, .036], 8, None, .05, off=e + .003), F['top'])
        S(torus(.05, .013, at=(0, 0, -.048), seg=8, seg2=4, axis='Z'), F['top'])
    else:
        S(solid(FORE, FORE_Z, 8, None, .05, off=e), F['top'])
        cuff = {'stocker': F['top'], 'packer': 'staff_hoodie_d', 'trucker': 'staff_jacket_d', 'chemist': 'staff_suit_d'}[role]
        if kind not in ('glove', 'nitrile'): S(solid(Prof([(-.245, .033, .031, .031, 0, 0), (-.235, .036, .035, .035, 0, 0), (-.20, .039, .038, .038, 0, 0), (-.19, .036, .035, .035, 0, 0)]),
                [-.245, -.235, -.20, -.19], 8, off=e), cuff)
    if kind == 'glove':
        S(solid(Prof([(-.262, .03, .032, .032, -.001, 0), (-.25, .036, .04, .04, 0, 0), (-.215, .042, .043, .043, 0, 0), (-.205, .039, .04, .04, 0, 0)]),
                [-.262, -.25, -.215, -.205], 8), 'staff_glove_d')
        hand(S, 'staff_glove', True)
        S(rb(.006, .05, .028, (.018, 0, -.282)), 'staff_glove_d')                                 # Handrücken-Polster
        S(rb(.004, .03, .012, (.02, -.01, -.248)), 'staff_glove_d')                                              # Klett
    elif kind == 'nitrile':   # langer Nitrilhandschuh, Stulpe über dem Ärmel (abgeklebt)
        S(solid(Prof([(-.262, .03, .032, .032, -.001, 0), (-.25, .034, .037, .037, 0, 0), (-.17, .043, .045, .045, 0, 0), (-.15, .047, .048, .048, 0, 0)]),
                [-.262, -.25, -.17, -.15], 8), 'staff_nitrile')
        S(torus(.047, .006, at=(0, 0, -.152), seg=10, seg2=3, axis='Z'), 'staff_nitrile')
        S(solid(Prof([(-.15, .05, .05, .05, 0, 0), (-.125, .049, .049, .049, 0, 0)]), [-.15, -.125], 8), 'hazard_y')   # Klebeband
        hand(S, 'staff_nitrile', True)
    else:
        hand(S, skin, False)
    if s > 0 and role in ('fitter', 'trucker'):   # Armbanduhr links
        S(torus(.033, .0045, at=(0, 0, -.212), seg=8, seg2=3, axis='Z'), 'staff_radio')
        S(cy(.012, .007, (.034, 0, -.212), seg=8, m=Matrix.Rotation(PI / 2, 4, 'Y')), 'gun_steel')
        S(cy(.0095, .002, (.038, 0, -.212), seg=8, m=Matrix.Rotation(PI / 2, 4, 'Y')), 'lens')
    hm = M_FO @ Vector((-.025, -.006, -.29))
    K.hand_at = hm if s > 0 else mx(hm)
    return K

# ---------------------------------------------------------------- Beine
def build_leg(f, F, hips, s):
    sfx = 'l' if s > 0 else 'r'; pv = HIP if s > 0 else mx(HIP)
    K = Part(f, 'leg_' + sfx, pv, hips); S = Side(K, s); role = F['role']
    S(solid(THIGH, THIGH_Z, 8, .44, .995), F['pants'])
    if role == 'stocker':   # Beintaschen außen
        S(onsurf(THIGH, .69, 0, .012, rb(.11, .022, .13)), F['pants'], bev=(.006, 1))
        S(onsurf(THIGH, .745, 0, .022, rb(.115, .012, .035)), F['pants_d'], bev=(.004, 1))
        for dx in (-.03, .03): S(onsurf(THIGH, .745, 0, .03, cy(.005, .004, (dx, 0, 0), seg=6, m=Matrix.Rotation(PI / 2, 4, 'X'))), 'staff_radio')
    if role == 'fitter' and s < 0:   # Werkzeugtasche rechts + Schraubenschlüssel
        S(onsurf(THIGH, .70, -.15, .012, rb(.1, .022, .14)), F['pants'], bev=(.006, 1))
        S(onsurf(THIGH, .70, -.15, .024, rb(.05, .004, .14)), F['pants_d'], bev=(.002, 1))
        m = face_to(THIGH.nrm(.70, -.15)); c = THIGH.ps(.70, -.15, .02)
        S(mv(xf(rb(.016, .006, .11, (.025, 0, .08)), m), c), 'gun_steel', bev=(.003, 1))
        S(mv(xf(torus(.016, .006, at=(.025, 0, .14), seg=10, seg2=4, axis='Y'), m), c), 'gun_steel')
    if role == 'packer' or role == 'trucker':   # Jeans: Außennaht
        S(patch(THIGH, -.03, .03, 2, .48, .86, 4, .002, lip=.003), F['pants_d'])
    return K

def boot(S, mat, low):
    x = .09
    def ysec(secs, n=8, p=4.0):
        rings = []
        for y, w, z0, z1 in secs:
            zc, h = (z0 + z1) / 2, (z1 - z0) / 2
            rings.append([Vector((x + w * sup(math.cos(2 * PI * i / n), p), y, zc + h * sup(math.sin(2 * PI * i / n), p))) for i in range(n)])
        return loft_rings(rings)
    sole_m = 'staff_sole_l' if low else 'staff_sole'
    S(ysec([(.084, .024, .004, .03), (.074, .043, .0, .034), (.0, .046, .0, .031), (-.12, .054, .0, .031),
            (-.19, .046, .002, .036), (-.218, .022, .009, .039)], p=3.2), sole_m)
    if low:
        S(ysec([(.074, .03, .028, .072), (.062, .043, .026, .088), (.01, .048, .026, .091), (-.06, .05, .026, .082),
                (-.13, .051, .026, .066), (-.188, .042, .028, .056), (-.212, .02, .033, .047)], p=2.6), mat)
        S(ell(Vector((x, -.178, .043)), (.047, .04, .022), 8, 4), 'staff_sole_l')                    # Zehenkappe
        for k in range(3):
            yy = -.035 - k * .028; zz = interp([(-.1, .078), (-.035, .089)], yy)
            S(rb(.05, .007, .006, (x, yy, zz + .004), Matrix.Rotation(-.35, 4, 'X')), 'staff_lace')
        for sd in (1, -1):   # Seitenstreifen
            S(sweep([(x + sd * .049, .03, .05), (x + sd * .051, -.03, .06), (x + sd * .053, -.08, .05)], [(.004, .012)] * 3, n=5, ref=(sd, 0, 0)), 'staff_patch')
        S(torus(.046, .008, at=(x, .018, .09), seg=8, seg2=4, axis='Z'), mat)
        return
    S(ysec([(.072, .028, .03, .085), (.06, .042, .03, .118), (.01, .049, .03, .126), (-.06, .05, .03, .098),
            (-.13, .051, .03, .074), (-.19, .042, .03, .061), (-.214, .02, .035, .048)], p=2.6), mat)
    S(solid(Prof([(.07, .047, .048, .05, x, .012), (.13, .049, .049, .051, x, .012), (.165, .05, .05, .052, x, .012)]), [.07, .13, .165], 8), mat)
    S(ell(Vector((x, -.176, .046)), (.05, .046, .03), 8, 4), 'staff_sole')                                     # Zehenkappe
    S(rb(.07, .03, .05, (x, .068, .06), Matrix.Rotation(-.15, 4, 'X')), 'staff_sole')          # Fersenkappe
    S(rb(.05, .012, .11, (x, -.045, .118), Matrix.Rotation(.45, 4, 'X')), mat)                 # Lasche
    for k in range(4):
        yy = -.03 - k * .022; zz = .14 - k * .017
        S(rb(.06, .006, .006, (x, yy - .012, zz), Matrix.Rotation(-.5, 4, 'X')), 'staff_lace')

def build_shin(f, F, leg, s):
    sfx = 'l' if s > 0 else 'r'; pv = KNEE if s > 0 else mx(KNEE)
    K = Part(f, 'shin_' + sfx, pv, leg); S = Side(K, s); role = F['role']; low = F['shoe'] == 'sneaker'
    P = shin_prof(low)
    zs = [r[0] for r in P.rows]
    S(solid(P, zs, 8, None, .555), F['pants'])
    if role == 'stocker':   # Knieschoner
        S(ell(P.ps(.49, -PI / 2, .012), (.05, .022, .07), 8, 5, Matrix.Rotation(-.1, 4, 'X')), 'staff_pants_d')
    if role == 'fitter':    # Knieverstärkung
        S(patch(P, -PI / 2 - .9, -PI / 2 + .9, 6, .42, .54, 3, .005, lip=.004), F['pants_d'])
    if role in ('packer', 'trucker'):
        S(patch(P, -PI / 2, 3 * PI / 2, 10, zs[0] + .001, zs[0] + .014, 2, .003, closed=True, lip=.003), F['pants_d'])  # Saum
    if role == 'chemist':   # Gummistiefel: Schaft bis unters Knie, Anzug darüber gestülpt
        S(patch(P, -PI / 2, 3 * PI / 2, 10, zs[0] + .001, .33, 3, .012, closed=True, lip=.004), F['shoe_mat'])
        S(patch(P, -PI / 2, 3 * PI / 2, 10, .33, .36, 2, .02, closed=True, lip=.004), F['pants'])
        S(patch(P, -PI / 2, 3 * PI / 2, 10, .12, .135, 2, .015, closed=True, lip=.003), 'staff_mask')
    boot(S, F['shoe_mat'], low)
    return K

# ---------------------------------------------------------------- Zusammenbau
def col(r, sx, sy, sz, c):
    n = sum(1 for ch in r.children if ch.get('col'))
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=bm.verts); mv(bm, c)
    me = bpy.data.meshes.new(f'{r.name}.col_{n}'); bm.to_mesh(me); bm.free(); me.materials.append(M('frame_dark'))
    o = bpy.data.objects.new(f'{r.name}.col_{n}', me); bpy.context.scene.collection.objects.link(o)
    o.parent = r; o['col'] = 1; o.hide_render = True; return o

def build_fig(f):
    F = FIGS[f]; r = root(f, kind='staff', role=F['role'], label=F['label'])
    P = {}
    P['hips'] = build_hips(f, F, r); P['hips'].done()
    P['torso'] = build_torso(f, F, P['hips']); P['torso'].done()
    P['head'] = build_head(f, F, P['torso']); P['head'].done()
    for s, x in ((1, 'l'), (-1, 'r')):
        P['arm_' + x] = build_arm(f, F, P['torso'], s); P['arm_' + x].done()
        P['forearm_' + x] = build_forearm(f, F, P['arm_' + x], s); P['forearm_' + x].done()
        P['leg_' + x] = build_leg(f, F, P['hips'], s); P['leg_' + x].done()
        P['shin_' + x] = build_shin(f, F, P['leg_' + x], s); P['shin_' + x].done()
    P['forearm_l'].mark('m_hand_l', P['forearm_l'].hand_at)
    P['forearm_r'].mark('m_hand_r', P['forearm_r'].hand_at)
    P['torso'].mark('m_carry', CARRY)
    P['head'].mark('m_head_top', (0, .01, P['head'].top_z))
    r['height'] = round(P['head'].top_z, 3)
    return r, P

CARRY = Vector((0, -.33, 1.16))   # wird nach dem Bau aus der Trage-Pose bestimmt (Mitte zwischen den Handflächen)
HIER = {'hips': None, 'torso': 'hips', 'head': 'torso', 'arm_l': 'torso', 'arm_r': 'torso', 'forearm_l': 'arm_l', 'forearm_r': 'arm_r',
        'leg_l': 'hips', 'leg_r': 'hips', 'shin_l': 'leg_l', 'shin_r': 'leg_r'}
PIV = {'hips': HIPS, 'torso': SPINE, 'head': NECK, 'arm_l': SH, 'arm_r': mx(SH), 'forearm_l': ELB, 'forearm_r': mx(ELB),
       'leg_l': HIP, 'leg_r': mx(HIP), 'shin_l': KNEE, 'shin_r': mx(KNEE)}
MARKS = {'m_hand_l': 'forearm_l', 'm_hand_r': 'forearm_r', 'm_carry': 'torso', 'm_head_top': 'head'}

# Posen (nur für Vorschau/Prüfung; Radiant, Euler XYZ je Teil)
POSE_WALK = {'leg_l': (-.48, 0, 0), 'shin_l': (.12, 0, 0), 'leg_r': (.36, 0, 0), 'shin_r': (.55, 0, 0),
             'arm_l': (.42, 0, 0), 'forearm_l': (-.2, 0, 0), 'arm_r': (-.45, 0, 0), 'forearm_r': (-.45, 0, 0),
             'torso': (.06, 0, 0), 'head': (-.04, 0, 0)}
POSE_CARRY = {'arm_l': (-.62, .14, 0), 'forearm_l': (-1.05, 0, 0), 'arm_r': (-.62, -.14, 0), 'forearm_r': (-1.05, 0, 0),
              'torso': (-.05, 0, 0), 'head': (.05, 0, 0), 'leg_l': (-.25, 0, 0), 'shin_l': (.3, 0, 0), 'leg_r': (.12, 0, 0), 'shin_r': (.15, 0, 0)}
POSE_SQUAT = {'leg_l': (-1.45, 0, 0), 'shin_l': (1.95, 0, 0), 'leg_r': (-1.2, 0, 0), 'shin_r': (2.2, 0, 0),
              'torso': (.35, 0, 0), 'arm_l': (-1.1, .1, 0), 'forearm_l': (-.9, 0, 0), 'arm_r': (-.5, 0, 0), 'forearm_r': (-1.5, 0, 0)}

def pose(P, d):
    for k, p in P.items(): p.obj.rotation_euler = d.get(k, (0, 0, 0))
    bpy.context.view_layer.update()

clear_scene()
FIG = {}
for f in FIGS: FIG[f] = build_fig(f)
roots = [FIG[f][0] for f in FIGS]

# m_carry aus der Trage-Pose: Mitte zwischen den Handflächen, zurück in die Ruhelage des Oberkörpers
_r, _P = FIG['f_stocker']; pose(_P, POSE_CARRY)
hl = bpy.data.objects[[o.name for o in _desc(_r) if o.name.startswith('m_hand_l')][0]].matrix_world.translation.copy()
hr = bpy.data.objects[[o.name for o in _desc(_r) if o.name.startswith('m_hand_r')][0]].matrix_world.translation.copy()
tm = _P['torso'].obj.matrix_world.copy(); mid = tm.inverted() @ ((hl + hr) / 2)
pose(_P, {})
CARRY = mid + SPINE; GRIP = (hl - hr).length
for f in FIGS:
    for o in _desc(FIG[f][0]):
        if o.name.startswith('m_carry'): o.location = mid
print(f'CARRY m_carry (Modell) = {tuple(round(v, 3) for v in CARRY)}, Abstand der Handflächen in der Trage-Pose {GRIP:.3f} m')

# ---------------------------------------------------------------- Prüfung
def check():
    bad = []
    for f in FIGS:
        r, P = FIG[f]; names = {o.name: o for o in _desc(r)}
        for pn, par in HIER.items():
            o = names.get(f'{f}.{pn}')
            if not o: bad.append(f'{f}: Teil {pn} fehlt'); continue
            if o.get('part') != pn: bad.append(f'{f}.{pn}: Prop part')
            want = r if par is None else names.get(f'{f}.{par}')
            if o.parent != want: bad.append(f'{f}.{pn}: Eltern {o.parent.name if o.parent else None} statt {want.name if want else None}')
            w = o.matrix_world.translation - r.matrix_world.translation
            if (w - PIV[pn]).length > 1e-5: bad.append(f'{f}.{pn}: Drehpunkt {tuple(round(v, 4) for v in w)} statt {tuple(PIV[pn])}')
            if any(abs(a) > 1e-9 for a in o.rotation_euler): bad.append(f'{f}.{pn}: nicht in Ruhepose')
        for mn, par in MARKS.items():
            ms = [o for o in names.values() if o.type == 'EMPTY' and o.name.split('.')[0] == mn]
            if len(ms) != 1: bad.append(f'{f}: Marke {mn} {len(ms)}×'); continue
            if not ms[0].get('mark') or ms[0].parent != names.get(f'{f}.{par}'): bad.append(f'{f}: Marke {mn} falsch eingehängt')
        cols = [o for o in names.values() if o.get('col')]
        if len(cols) < 2: bad.append(f'{f}: zu wenige col-Quader')
        for o in cols:
            if len(o.data.vertices) != 8 or o.parent != r or not o.name.startswith(f + '.col_'): bad.append(f'{o.name}: col falsch')
        for o in names.values():
            if o.type == 'EMPTY' and o is not r and not (o.get('mark') or o.get('pivot')): bad.append(f'{o.name}: Empty ohne mark')
            if o.type == 'MESH' and o.name.startswith('_k'): bad.append(f'{o.name}: Rest-Objekt')
        tris = sum(len(p.vertices) - 2 for o in names.values() if o.type == 'MESH' and not o.get('col') for p in o.data.polygons)
        if tris > 6000: bad.append(f'{f}: {tris} Dreiecke > 6000')
    print('CHECK', 'OK' if not bad else 'FEHLER'); [print('  ', b) for b in bad]
    return not bad

def stats():
    for f in FIGS:
        r, P = FIG[f]; ms = [o for o in _desc(r) if o.type == 'MESH' and not o.get('col')]
        tris = sum(len(p.vertices) - 2 for o in ms for p in o.data.polygons)
        pts = [o.matrix_world @ Vector(c) for o in ms for c in o.bound_box]
        lo = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts))); hi = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
        print(f'STAT {f:10s} {tris:5d} tris  {hi.x - lo.x:.2f} x {hi.y - lo.y:.2f} x {hi.z - lo.z:.3f} m  z {lo.z:.3f}..{hi.z:.3f}')
    b2t = lambda v: [round(v[0], 4), round(v[2], 4), round(-v[1], 4)]
    print('JOINTS (Blender x,y,z | three.js x,y,z):')
    for pn in HIER: print(f'  {pn:10s} {tuple(round(v, 4) for v in PIV[pn])} | {b2t(PIV[pn])}')

# ---------------------------------------------------------------- Bake, Export
bpy.context.view_layer.update()
bake_lib(roots, strength=.5, dist=.15, samples=24)
for f in FIGS:
    for i, o in enumerate([o for o in _desc(FIG[f][0]) if o.type == 'MESH']):
        wear(o, bottom=.05, seed=i + 3, amount=.1)
for f in FIGS:
    r = FIG[f][0]
    col(r, .34, .26, .9, (0, .0, .45)); col(r, .44, .3, .58, (0, .0, 1.18)); col(r, .25, .27, .34, (0, -.005, 1.64))
ok = check(); stats()
export_lib(roots, 'staff')

# ---------------------------------------------------------------- Vorschau (nach export_lib)
if '--nopreview' not in ARGS:
    for o in bpy.data.objects:
        if o.get('col'): o.hide_render = True
    def place(xs):
        for f, x in zip(FIGS, xs):
            if x is None:
                for o in _desc(FIG[f][0]): o.hide_render = True
            else:
                FIG[f][0].location = (x, 0, 0)
                for o in _desc(FIG[f][0]): o.hide_render = bool(o.get('col'))
        bpy.context.view_layer.update()
    place([-1.6, -.8, 0, .8, 1.6])
    preview('staff-front', (0, -6.0, 1.0), (0, 0, .92), lens=40, res=(1600, 900))
    preview('staff-oblique', (-3.3, -4.6, 1.75), (0, 0, .95), lens=38, res=(1600, 900), sun=(.9, .2, -.5))
    place([-1.24, -.62, 0, .62, 1.24])
    preview('staff-faces', (0, -3.0, 1.66), (0, 0, 1.64), lens=45, res=(1600, 600))
    preview('staff-back', (1.8, 5.4, 1.5), (0, 0, .95), lens=40, res=(1600, 900), sun=(.9, .2, 2.6))
    preview('staff-heads-back', (.4, 2.6, 2.3), (0, 0, 1.66), lens=45, res=(1600, 600), sun=(.9, .2, 2.6))
    # Laufpose (Lagerist) und Trage-Pose (Packerin) einzeln
    place([None, None, None, None, 0])                                   # Laborant einzeln (Gesicht/Maske, schräg)
    preview('staff-chemist', (-1.1, -2.4, 1.5), (0, 0, 1.05), lens=40, res=(1000, 1000))
    preview('staff-chemist-face', (-.35, -1.0, 1.66), (0, 0, 1.62), lens=50, res=(900, 700))
    place([0, None, None, None, None]); pose(FIG['f_stocker'][1], POSE_WALK)
    preview('staff-walk', (-2.3, -2.6, 1.25), (0, 0, .9), lens=40, res=(1100, 900))
    preview('staff-walk-side', (-3.4, -.2, 1.0), (0, 0, .85), lens=40, res=(1100, 900), sun=(.9, .2, -1.2))
    pose(FIG['f_stocker'][1], POSE_SQUAT)
    preview('staff-squat', (-2.6, -1.4, .95), (0, -.1, .72), lens=40, res=(1100, 900), sun=(.9, .2, -.9))
    pose(FIG['f_stocker'][1], {})
    place([None, None, 0, None, None]); _r, _P = FIG['f_packer']; pose(_P, POSE_CARRY)
    tm = _P['torso'].obj.matrix_world
    bx = obj('_prev_box', box(GRIP - .01, .34, .2, at=(0, 0, -.1)), 'cardboard', bev=(.01, 2)); bx['nogame'] = 1
    ca = bx.data.color_attributes.new('AO', 'BYTE_COLOR', 'CORNER')
    for d in ca.data: d.color = (1, 1, 1, 1)
    bx.matrix_world = tm @ Matrix.Translation(mid)
    preview('staff-carry', (-2.0, -2.4, 1.55), (0, -.15, 1.0), lens=40, res=(1100, 900))
    bx.hide_render = True
    preview('staff-carry-arms', (1.1, -1.5, 1.45), (0, -.2, 1.15), lens=45, res=(1100, 900), sun=(.9, .2, .6))
    pose(_P, {})
print('DONE', 'CHECK OK' if ok else 'CHECK FEHLER')
