# Crate & Caliber – eigene Hände in der Ich-Sicht (hands.glb): zwei Arme in dunkler Lederjacke mit taktischen Handschuhen.
#   /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python crate/blender/b_hands.py [-- --nopreview]
#   danach: node crate/tools/compress.mjs crate/assets/hands.glb
#
# Aufbau je Seite (Wurzel-Empty fp_r / fp_l, Props side = r|l). Alle Teile unrotiert, Ursprung = Drehpunkt, Prop part = Teilname.
# Maße in three.js-Achsen gedacht (x rechts, y oben, z zum Betrachter): Finger zeigen nach −z, Handfläche nach −y,
# Daumen der rechten Hand nach −x (linke Hand gespiegelt).
#   upper   Oberarm, Drehpunkt Ellenbogen, Ärmel reicht +z bis zur Schulter (UA = 0,30 m)
#   fore    Unterarm, Drehpunkt Handgelenk, Ärmel reicht +z bis zum Ellenbogen (FA = 0,27 m)
#   hand    Handrücken/Handfläche mit Bündchen und Klettverschluss, Drehpunkt Handgelenk
#     thumb1 → thumb2 · index1 → index2 · middle1 → middle2 · ring1 → ring2 · pinky1 → pinky2
#     (Glied 1 = Grundglied, Drehpunkt Fingerknöchel; Glied 2 = Mittel- und Endglied, Drehpunkt Mittelgelenk)
#   Beugen: Drehung um lokales x, negativ = Fingerspitze zur Handfläche (nach −y). Daumen: Prop axis (Beugeachse, three.js).
#   Marken am Handteil: m_grip (Mitte der geschlossenen Faust, Griffpunkt), m_palm (Mitte Handfläche, 2 cm unter der Fläche).
import os; __core__ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'core.py'); exec(compile(open(__core__).read(), __core__, 'exec'))

PI = math.pi
PAL.update({
    'hand_leather':   ('#4f3626', .5, 0),     # Lederjacke dunkelbraun
    'hand_leather_d': ('#2a1d15', .56, 0),     # Nähte, Paspel, Ellenbogen-Einsatz
    'hand_zip':       ('#6e6658', .38, .8),    # Reißverschluss am Ärmel (Altmessing)
    'hand_glove':     ('#585d64', .8, 0),     # Handschuh-Oberseite (Kunstfaser, dunkelgrau)
    'hand_glove_d':   ('#32353a', .64, 0),     # Knöchelschale, Polster (Gummi)
    'hand_palm':      ('#8a7458', .88, 0),      # Handfläche/Fingerkuppen (Kunstleder, sandbraun)
    'hand_cuff':      ('#2a2c2f', .9, 0),      # Neopren-Bündchen
    'hand_velcro':    ('#4a5038', .88, 0),     # Klettlasche oliv
    'hand_stitch':    ('#6f6c66', .9, 0),      # Ziernaht
    'hand_tab':       ('#e07a1f', .6, 0),      # Zuglasche orange
})

UA, FA = .30, .27
G = .0016                                       # Handschuh-Zugabe

# ---------------------------------------------------------------- Geometrie (three.js-Achsen, am Ende nach Blender gedreht)
T3B = Matrix(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1)))   # (x, y, z) three → (x, −z, y) Blender
def V(*a): return Vector(a[0] if len(a) == 1 else a)
def xf(bm, m): bmesh.ops.transform(bm, matrix=m, verts=bm.verts); return bm
def mv(bm, v): bmesh.ops.translate(bm, vec=Vector(v), verts=bm.verts); return bm

def loft(rings, p0=None, p1=None):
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
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return bm

def frame(t, ref):
    t = Vector(t).normalized(); u = Vector(ref); u = (u - t * u.dot(t)).normalized(); return t, u, t.cross(u)

def sup(c, p): return math.copysign(abs(c) ** (2.0 / p), c)

def tube(pts, rads, n=10, ref=(0, 1, 0), caps=(3, 3), p=2.0):
    """Schlauch entlang pts (three-Achsen), rads je Punkt (r) oder (r_seite, r_oben[, r_unten]); runde Kappen mit caps Ringen."""
    pts = [Vector(q) for q in pts]; L = len(pts); rings = []
    def rr(i): r = rads[i]; return (r, r, r) if not isinstance(r, (tuple, list)) else (r[0], r[1], r[2] if len(r) > 2 else r[1])
    def ring(c, t, u, w, ra, rb, rc, k=1.0):
        out = []
        for j in range(n):
            a = 2 * PI * j / n; ca, sa = math.cos(a), math.sin(a)
            out.append(c + w * sup(ca, p) * ra * k + u * sup(sa, p) * (rb if sa >= 0 else rc) * k)
        return out
    fr = []
    for i, q in enumerate(pts):
        t = (pts[min(i + 1, L - 1)] - pts[max(i - 1, 0)]).normalized()
        t, u, w = frame(t, ref); fr.append((t, u, w))
    t0, u0, w0 = fr[0]; ra, rb, rc = rr(0)
    for k in range(caps[0], 0, -1):
        ph = PI / 2 * k / (caps[0] + 1); rings.append(ring(pts[0] - t0 * ra * math.sin(ph) * .9, t0, u0, w0, ra, rb, rc, math.cos(ph)))
    for i, q in enumerate(pts):
        t, u, w = fr[i]; ra, rb, rc = rr(i); rings.append(ring(q, t, u, w, ra, rb, rc))
    t1, u1, w1 = fr[-1]; ra, rb, rc = rr(L - 1)
    for k in range(1, caps[1] + 1):
        ph = PI / 2 * k / (caps[1] + 1); rings.append(ring(pts[-1] + t1 * ra * math.sin(ph) * .9, t1, u1, w1, ra, rb, rc, math.cos(ph)))
    p0 = pts[0] - t0 * rr(0)[0] * .9 if caps[0] else None; p1 = pts[-1] + t1 * rr(L - 1)[0] * .9 if caps[1] else None
    return loft(rings, p0, p1)

def ell(c, r, u=10, v=6, m=None):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=u, v_segments=v, radius=1.0)
    bmesh.ops.scale(bm, vec=r, verts=bm.verts)
    if m is not None: xf(bm, m)
    return mv(bm, c)

def rbox(sx, sy, sz, c=(0, 0, 0), m=None):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=bm.verts)
    if m is not None: xf(bm, m)
    return mv(bm, c)

def cyl3(r, h, c=(0, 0, 0), seg=10, m=None, r2=None):
    """Zylinder entlang z (three), Mitte c."""
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=h)
    if m is not None: xf(bm, m)
    return mv(bm, c)

def section(zs, prof, n=14, p=2.4):
    """Körper entlang z (three) aus Querschnitten: prof(z) → (rx, ry_oben, ry_unten, cx, cy)."""
    rings = []
    for z in zs:
        rx, ryt, ryb, cx, cy = prof(z)
        rings.append([Vector((cx + sup(math.cos(2 * PI * j / n), p) * rx, cy + sup(math.sin(2 * PI * j / n), p) * (ryt if math.sin(2 * PI * j / n) >= 0 else ryb), z)) for j in range(n)])
    return loft(rings)

def lerp_tab(tbl, z):
    if z <= tbl[0][0]: return tbl[0][1:]
    for a, b in zip(tbl, tbl[1:]):
        if z <= b[0]: f = (z - a[0]) / (b[0] - a[0]); return tuple(x + (y - x) * f for x, y in zip(a[1:], b[1:]))
    return tbl[-1][1:]

def RX(a): return Matrix.Rotation(a, 4, 'X')
def RY(a): return Matrix.Rotation(a, 4, 'Y')
def RZ(a): return Matrix.Rotation(a, 4, 'Z')

# ---------------------------------------------------------------- Teile
class Part:
    """Sammelt Meshes (three-Achsen, Modellkoordinaten) eines Teils; done(): spiegeln (links), nach Blender drehen, Ursprung auf den Drehpunkt."""
    def __init__(s, side, name, pivot, parent, **props):
        s.side, s.name, s.pv, s.parent, s.props, s.o = side, name, Vector(pivot), parent, props, []
    def add(s, bm, mat, bev=None, sharp=50, paint=None):
        if s.side == 'l': bmesh.ops.scale(bm, vec=(-1, 1, 1), verts=bm.verts); bmesh.ops.reverse_faces(bm, faces=bm.faces)
        xf(bm, T3B)
        o = obj('_k', bm, mat, bev=bev, sharp=sharp)
        if paint:   # zweite Farbe je Fläche: paint = (material, pred(x, y, z) in three-Achsen, rechte Hand)
            m2, pred = paint; o.data.materials.append(M(m2))
            sx = -1 if s.side == 'l' else 1
            for pg in o.data.polygons:
                c = pg.center; x, y, z = c.x * sx, c.z, -c.y
                if pred(x, y, z): pg.material_index = 1
        s.o.append(o); return s
    def done(s):
        name = f'fp_{s.side}_{s.name}'
        o = join(s.o, name)
        pv = s.pv.copy()
        if s.side == 'l': pv.x = -pv.x
        pb = T3B @ pv
        o.data.transform(Matrix.Translation(-pb))
        if isinstance(s.parent, Part):
            ppv = s.parent.pv.copy()
            if s.side == 'l': ppv.x = -ppv.x
            o.parent = s.parent.obj; o.location = pb - T3B @ ppv
        else: o.parent = s.parent; o.location = pb
        o['part'] = s.name
        for k, v in s.props.items(): o[k] = v if isinstance(v, (int, float, str)) else json.dumps(v)
        s.obj = o; return o
    def mark(s, name, at):
        p = Vector(at) - s.pv
        if s.side == 'l': p.x = -p.x
        return mark(name, tuple(T3B @ p), s.obj)

# ---------------------------------------------------------------- Ärmel (Lederjacke)
SLEEVE = [(.032, .0415, .0375, .0365, 0, .002), (.05, .042, .038, .037, 0, .002), (.08, .0425, .0385, .0375, 0, .002),
          (.12, .044, .040, .038, 0, .002), (.18, .047, .043, .041, 0, .003), (.24, .050, .046, .044, 0, .004), (.29, .052, .048, .046, 0, .004)]

def build_fore(side, root):
    K = Part(side, 'fore', (0, 0, 0), root)
    H0 = .032                                    # Ärmelsaum (Handschuh-Bündchen mit Klett bleibt sichtbar)
    prof = lambda z: lerp_tab(SLEEVE, z)
    # Grundkörper mit leichten Stauchfalten (Leder schiebt sich am Handgelenk zusammen)
    def fold(z):
        rx, ryt, ryb, cx, cy = prof(z)
        f = 1 + .05 * max(0, math.sin((z - H0) / .026 * PI)) * max(0, min(1, 1 - (z - .13) / .05))
        return (rx * f, ryt * f, ryb * f, cx, cy)
    zz = sorted(set([H0, H0 + .006] + [H0 + .008 + .0065 * i for i in range(16)] + [.145, .18, .21, .24, .265, .29]))
    K.add(section(zz, fold, n=16, p=2.15), 'hand_leather')
    # Saum: dunkle Paspel am Ärmelende, innen dunkle Öffnung (Bündchen des Handschuhs steckt darin)
    rx, ryt, ryb, _, cy = fold(H0)
    K.add(section([H0 - .003, H0 + .006], lambda z: (rx + .0012, ryt + .0012, ryb + .0012, 0, cy), n=16, p=2.15), 'hand_leather_d', bev=(.0012, 1))
    K.add(section([H0 - .0035, H0 - .0028], lambda z: (rx - .004, ryt - .004, ryb - .004, 0, cy), n=16, p=2.15), 'hand_cuff')
    # Reißverschluss an der Außenseite des Ärmelsaums (rechter Arm: +x, Kleinfingerseite) mit Zipper
    zx = lambda z: fold(z)[0]
    K.add(rbox(.003, .011, .064, (zx(.06) + .0006, .003, H0 + .033)), 'hand_leather_d', bev=(.001, 1))
    for i in range(13):
        z = H0 + .004 + i * .0047
        K.add(rbox(.0022, .0042, .0026, (zx(z) + .0022, .003, z)), 'hand_zip')
    K.add(rbox(.0028, .0055, .013, (zx(H0) + .0035, .0, H0 + .009)), 'hand_zip', bev=(.0008, 1))     # Zipper
    K.add(tube([(zx(H0) + .0042, -.0005, H0 + .0025), (zx(H0) + .0046, -.0015, H0 - .0045)], [.0014, .0012], n=6, caps=(1, 1)), 'hand_zip')
    # Steppnähte rundum, Unterarm-Naht (Unterseite), Längsnaht oben
    for z in (.105, .16):
        K.add(section([z - .0012, z + .0012], lambda q, z=z: (fold(z)[0] + .001, fold(z)[1] + .001, fold(z)[2] + .001, 0, fold(z)[4]), n=16, p=2.15), 'hand_leather_d')
    K.add(tube([(-.004, -.038, H0 + .006), (-.006, -.039, .1), (-.008, -.042, .2), (-.008, -.046, .285)], [.0022] * 4, n=5, caps=(1, 1)), 'hand_leather_d')
    K.add(tube([(.0, .0395, H0 + .01), (.0, .041, .11), (.0, .0445, .2), (.0, .048, .285)], [.0014] * 4, n=5, caps=(1, 1)), 'hand_leather_d')
    K.add(ell((0, .0, .292), (.05, .046, .028), 12, 6), 'hand_leather')
    return K

def build_upper(side, root):
    K = Part(side, 'upper', (0, 0, FA), root)
    # reicht 16 cm über die Schulter hinaus (rund geschlossen): beim weiten Greifen rückt die Schulter vor, das Ende bleibt außerhalb des Bildes
    tbl = [(FA - .03, .051, .048, .046, 0, .004), (FA + .03, .055, .052, .05, 0, .004), (FA + .15, .06, .057, .055, 0, .002), (FA + UA, .064, .061, .06, 0, 0),
           (FA + UA + .12, .068, .064, .063, 0, 0), (FA + UA + .16, .06, .057, .056, 0, 0)]
    K.add(section([FA - .03, FA + .03, FA + .09, FA + .15, FA + .22, FA + UA, FA + UA + .08, FA + UA + .12, FA + UA + .16], lambda z: lerp_tab(tbl, z), n=14, p=2.1), 'hand_leather')
    K.add(ell((0, 0, FA + UA + .16), (.06, .057, .04), 12, 6), 'hand_leather')
    K.add(ell((0, .004, FA), (.053, .051, .05), 12, 8), 'hand_leather')                           # Ellenbogen
    K.add(ell((0, .014, FA + .008), (.038, .042, .042), 10, 6), 'hand_leather_d')                 # Ellenbogen-Einsatz
    K.add(tube([(0, -.049, FA + .02), (0, -.053, FA + .16), (0, -.061, FA + UA)], [.0022] * 3, n=5, caps=(1, 1)), 'hand_leather_d')
    return K

# ---------------------------------------------------------------- Hand (rechte Hand, Handrücken oben)
PALM = [(.050, .034, .027, .025, 0, .001), (.03, .036, .028, .026, 0, .001), (.012, .0365, .024, .021, 0, .001),
        (-.004, .038, .0205, .017, -.002, .0), (-.025, .041, .0195, .0165, -.003, .0), (-.05, .0435, .0185, .016, -.002, .0),
        (-.072, .0455, .0172, .015, -.001, .0), (-.086, .0455, .0158, .0135, 0, .0), (-.094, .0435, .0125, .0110, 0, .0),
        (-.1, .039, .0075, .0065, 0, .0)]
TOP = lambda z: lerp_tab(PALM, z)[1] + lerp_tab(PALM, z)[4]          # Oberkante Handrücken bei z
FING = {  # x, y, z am Knöchel, Länge Grundglied, Mittel+End, Radius
    'index':  (-.0305, .0015, -.091, .043, .046, .0097),
    'middle': (-.0102, .0018, -.094, .047, .050, .0101),
    'ring':   (.0104, .0015, -.092, .044, .047, .0096),
    'pinky':  (.0298, .0005, -.085, .034, .038, .0086),
}
THUMB0 = Vector((-.029, -.006, -.012))                         # Daumen-Sattelgelenk
TD1 = Vector((-.62, -.30, -.73)).normalized()                  # Richtung Grundglied
TL1, TL2 = .052, .034
THUMB1 = THUMB0 + TD1 * TL1
TD2 = (TD1 + Vector((.18, -.04, -.12))).normalized()

def build_hand(side, root):
    H = Part(side, 'hand', (0, 0, 0), root)
    zs = [r[0] for r in PALM] + [-.015, -.038, -.061, -.079]
    def prof(z):   # Handrücken leicht gewölbt (Mitte etwas höher), Handfläche flacher
        rx, ryt, ryb, cx, cy = lerp_tab(PALM, z); return (rx, ryt, ryb, cx, cy)
    # Handschuh-Körper: oben grau, Handfläche (unten) sandbraun
    H.add(section(sorted(zs), prof, n=18, p=2.2), 'hand_glove', paint=('hand_palm', lambda x, y, z: y < -.006 and z < -.006))
    # Daumenballen (füllt die Lücke zum Daumen)
    H.add(ell((-.024, -.008, -.03), (.017, .014, .03), 10, 6, RY(-.35)), 'hand_palm')
    H.add(ell((.028, -.009, -.045), (.012, .009, .032), 8, 5), 'hand_palm')                                     # Kleinfingerballen
    # Neopren-Bündchen und Klettriegel ums Handgelenk
    # (kurz: steckt nur wenige mm im Ärmel, damit es beim Abknicken des Handgelenks nicht herausragt)
    H.add(section([.008, .016, .03, .037, .041], lambda z: (.0385 - (.005 if z > .039 else .002 if z > .035 else 0), .0305 - (.004 if z > .039 else 0), .0285 - (.004 if z > .039 else 0), 0, .002), n=16, p=2.4), 'hand_cuff', bev=None)
    H.add(section([.012, .0135, .0305, .032], lambda z: (.0405 if .013 < z < .031 else .0395, .0325 if .013 < z < .031 else .0315, .0300 if .013 < z < .031 else .029, 0, .002), n=16, p=2.4), 'hand_velcro')
    # Lasche auf dem Handrücken (Klett) mit Ziernaht und oranger Zuglasche
    H.add(rbox(.046, .0042, .022, (.006, .033, .022), RZ(-.06)), 'hand_velcro', bev=(.0016, 2))
    H.add(rbox(.040, .0012, .0012, (.006, .0355, .0128), RZ(-.06)), 'hand_stitch')
    H.add(rbox(.040, .0012, .0012, (.006, .0355, .0312), RZ(-.06)), 'hand_stitch')
    H.add(rbox(.007, .003, .016, (.033, .032, .022), RZ(-.25)), 'hand_tab', bev=(.0012, 1))
    # Handrücken-Polster (zwei gesteppte Kissen) und Mittelnaht
    for x in (-.0165, .0145):
        H.add(rbox(.025, .007, .038, (x, TOP(-.045) - .0004 - abs(x) * .12, -.045), RX(-.03) @ RY(-math.copysign(.12, x))), 'hand_glove_d', bev=(.003, 2))
    H.add(rbox(.0018, .0012, .034, (-.001, TOP(-.045) - .0001, -.045), RX(-.03)), 'hand_stitch')
    # Knöchelschale: gebogene Hartschale über alle vier Knöchel, je Knöchel ein Höcker, Lüftungsschlitze
    t0 = TOP(-.084)
    arc = [(-.04, t0 - .006, -.081), (-.03, t0 + .0005, -.084), (-.01, t0 + .002, -.086), (.011, t0 + .0016, -.085), (.03, t0 - .001, -.081), (.038, t0 - .006, -.077)]
    H.add(tube(arc, [(.0125, .0048)] * 6, n=8, ref=(0, 1, 0), caps=(1, 1), p=2.6), 'hand_glove_d')
    for nm, (x, y, z, l1, l2, r) in FING.items():
        H.add(ell((x, t0 + .0042, z + .006), (.0078, .0048, .0082), 8, 5), 'hand_glove_d')       # Höcker je Knöchel
    for x in (-.0205, -.0, .0205):                                                                 # Lüftungsschlitze zwischen den Höckern
        H.add(rbox(.0026, .0022, .0075, (x, t0 + .0047, -.0855)), 'hand_cuff')
    H.add(tube([(-.041, t0 - .007, -.0705), (-.02, t0 + .0004, -.0735), (.012, t0 + .0004, -.0725), (.039, t0 - .007, -.0665)], [.0009] * 4, n=4, caps=(1, 1)), 'hand_stitch')
    # Fingeransätze (verdeckt die Gelenkspalte beim Beugen)
    for nm, (x, y, z, l1, l2, r) in FING.items():
        H.add(ell((x, y - .001, z + .004), (r + G + .0015, r + G + .001, .012), 10, 6), 'hand_glove', paint=('hand_palm', lambda x, y, z: y < -.004))
    return H

def finger(side, H, nm):
    x, y, z, l1, l2, r = FING[nm]
    r += G
    P1 = Part(side, nm + '1', (x, y, z), H)
    a, b = Vector((x, y, z)), Vector((x, y - .0015, z - l1))
    P1.add(tube([a, (a + b) / 2, b], [(r * 1.04, r * .94, r * .9), (r, r * .9, r * .86), (r * .95, r * .86, r * .82)], n=10, caps=(2, 2), p=2.3),
           'hand_glove', paint=('hand_palm', lambda X, Y, Z, y=y: Y < y - .0035))
    # Polster auf dem Grundglied + Naht
    P1.add(rbox(.0088, .0032, l1 * .42, (x, y + r * .9, z - l1 * .52)), 'hand_glove_d', bev=(.0013, 2))
    P1.add(rbox(.0012, .001, l1 * .4, (x + r * .9, y + .001, z - l1 * .5)), 'hand_stitch')
    P2 = Part(side, nm + '2', tuple(b), P1)
    c = b + Vector((0, -.002, -l2 * .55)); d = c + Vector((0, -.0055, -l2 * .45))
    P2.add(tube([b, c, d], [(r * .95, r * .86, r * .82), (r * .9, r * .82, r * .78), (r * .8, r * .7, r * .66)], n=10, caps=(2, 3), p=2.3),
           'hand_glove', paint=('hand_palm', lambda X, Y, Z, z=c.z: Y < (b.y - .003) or Z < z - .009))
    P2.add(rbox(.0075, .0026, l2 * .26, (x, b.y + r * .8, b.z - l2 * .27)), 'hand_glove_d', bev=(.0011, 2))   # Mittelglied-Polster
    return P1, P2

def thumb(side, H):
    P1 = Part(side, 'thumb1', tuple(THUMB0), H, axis=[.55, -.62, -.56])
    r = .0118 + G
    P1.add(tube([THUMB0 - TD1 * .004, THUMB0 + TD1 * TL1 * .5, THUMB1], [(r * 1.25, r * 1.1), (r * 1.08, r * .98), (r * .95, r * .88)], n=10, ref=(0, 1, .3), caps=(2, 2), p=2.3),
           'hand_glove', paint=('hand_palm', lambda X, Y, Z: Y < -.012 and X > -.045))
    P1.add(rbox(.011, .0032, .022, THUMB0 + TD1 * TL1 * .62 + Vector((-.005, .009, 0)), RY(-.7) @ RX(.25)), 'hand_glove_d', bev=(.0012, 2))
    P2 = Part(side, 'thumb2', tuple(THUMB1), P1, axis=[.55, -.62, -.56])
    e = THUMB1 + TD2 * TL2
    P2.add(tube([THUMB1, THUMB1 + TD2 * TL2 * .5, e], [(r * .95, r * .88), (r * .9, r * .8), (r * .76, r * .66)], n=10, ref=(0, 1, .3), caps=(2, 3), p=2.3),
           'hand_glove', paint=('hand_palm', lambda X, Y, Z: Y < -.03 or Z < e.z + .012))
    return P1, P2

ROOTS = []
for side in ('r', 'l'):
    R = root('fp_' + side, side=side, ua=UA, fa=FA)
    parts = [build_fore(side, R), build_upper(side, R)]
    H = build_hand(side, R); parts.append(H)
    for p in parts: p.done()
    H.mark('m_grip', (-.004, -.026, -.06)); H.mark('m_palm', (0, -.036, -.045))
    for nm in FING:
        a, b = finger(side, H, nm); a.done(); b.done()
    a, b = thumb(side, H); a.done(); b.done()
    ROOTS.append(R)

# Markierungen am Handteil erst nach done()
bpy.context.view_layer.update()
bake_lib(ROOTS, strength=.6, dist=.035, samples=24)
for R in ROOTS:
    for o in _desc(R):
        if o.type == 'MESH': wear(o, bottom=0, seed=hash(o.name) % 97, amount=0)
export_lib(ROOTS, 'hands')

# ---------------------------------------------------------------- Vorschau
if '--nopreview' not in ARGS:
    bpy.data.objects['fp_l'].location = (-.16, 0, 0); bpy.data.objects['fp_r'].location = (.16, 0, 0)
    for R in ROOTS: R.location.z = .25
    bpy.context.view_layer.update()
    preview('hands-fps', (0, -.42, .5), (0, .1, .2), lens=24, res=(1280, 800), ground=True)
    preview('hands-top', (.16, .02, .62), (.16, .06, .25), lens=50, res=(1280, 800), ground=True)
    preview('hands-close', (.30, .26, .40), (.16, .05, .25), lens=50, res=(1280, 800), ground=True)
    preview('hands-side', (.75, .02, .32), (.16, .02, .25), lens=50, res=(1280, 800), ground=True)
    preview('hands-below', (.1, .1, .02), (.16, .0, .25), lens=35, res=(1280, 800), ground=False)
    # Faust (rechts) zur Gelenk-Prüfung
    for nm in ('index', 'middle', 'ring', 'pinky'):
        bpy.data.objects[f'fp_r_{nm}1'].rotation_euler = (-1.35, 0, 0)
        bpy.data.objects[f'fp_r_{nm}2'].rotation_euler = (-1.45, 0, 0)
    bpy.data.objects['fp_r_hand'].rotation_euler = (0, -.4, 0)
    bpy.context.view_layer.update()
    preview('hands-fist', (.5, -.2, .5), (.16, .05, .25), lens=45, res=(1280, 800), ground=True)
print('DONE')
