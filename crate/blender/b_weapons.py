# Crate & Caliber – alle Waffen aus crate/js/data.js (WEAPONS) → crate/assets/weapons.glb (Vorgaben: crate/ASSETS.md „weapons.glb“).
#   /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python crate/blender/b_weapons.py [-- --fast] [-- --nopreview]
# Jede Waffe: Wurzel w_<id> (Props cls, name), Bauteile w_<id>.<teil> (Prop part), Marken m_optic/m_muzzle/m_under/m_side/m_mag.
# Lage: Mündung +x, oben +z, linke Seite −y, Ursprung = Griffpunkt (Mitte Pistolengriff hinter dem Abzug, Höhe Abzugszunge).
# Alle Entwürfe sind erfunden (eigene Silhouetten, stilisiert, echte Proportionen in m).
import os; __core__ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'core.py'); exec(compile(open(__core__).read(), __core__, 'exec'))
import re
from math import sin, cos, radians as rad, degrees as deg, pi, hypot, tan

FAST = '--fast' in ARGS
NOPREV = '--nopreview' in ARGS

PAL.update({
    'wpn_hole':     ('#0c0d0f', .85, 0),     # Öffnungen, Schlitze, Mündungen
    'wpn_grip':     ('#17181a', .9, 0),      # gummierte Griffflächen
    'wpn_bakelite': ('#8a3f1d', .45, 0),     # Bakelit-Magazin (Kestrel)
    'wpn_tan_d':    ('#8c6f45', .78, 0),
    'wpn_od_d':     ('#384028', .78, 0),
    'wpn_steel_d':  ('#62666c', .4, .85),
    'wpn_gm':       ('#2a2c30', .5, .55),    # Stahl dunkel (Rahmen, Trommel)
})

# ---------------------------------------------------------------- Daten
def parse_weapons():
    src = open(os.path.join(CRATE, 'js', 'data.js')).read()
    blk = src[src.index('export const WEAPONS'):src.index('export const WEAPON_IDS')]
    out = {}
    for m in re.finditer(r"(\w+):\s*\{\s*name:\s*'([^']+)',\s*cls:\s*'(\w+)'.*?L:\s*([\d.]+),\s*H:\s*([\d.]+),\s*D:\s*([\d.]+).*?mounts:\s*\[([^\]]*)\](.*?)\}", blk):
        out[m[1]] = dict(name=m[2], cls=m[3], L=float(m[4]), H=float(m[5]), D=float(m[6]),
                         mounts=re.findall(r"'(\w+)'", m[7]), nomag='nomag: true' in m[8])
    return out
W = parse_weapons()
CLASSES = ['pistol', 'smg', 'rifle', 'shotgun', 'precision', 'heavy']

# ---------------------------------------------------------------- Formen (bmesh, Waffen-Koordinaten)
BEV = (.003, 2)      # Standardfase großer Teile
MED = (.002, 2)
SM = (.001, 1)       # Kleinteile

def tf(bm, ry=0, rx=0, rz=0, at=(0, 0, 0), piv=(0, 0, 0)):
    for ang, ax in ((rx, 'X'), (ry, 'Y'), (rz, 'Z')):
        if ang: bmesh.ops.rotate(bm, cent=piv, matrix=Matrix.Rotation(rad(ang), 3, ax), verts=bm.verts)
    if any(at): bmesh.ops.translate(bm, vec=Vector(at), verts=bm.verts)
    return bm

def S(pts, w, y=0.0):
    """Seitenprofil [(x, z)…] über die Breite w (mittig um y) extrudiert."""
    return prism(pts, w, y - w / 2)

def SY(pts, x0, x1):
    """Querschnitt [(y, z)…] von x0 bis x1 extrudiert."""
    bm = prism(pts, x1 - x0, 0)
    for v in bm.verts: v.co = Vector((x0 + v.co.y, v.co.x, v.co.z))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return bm

def B(x, z, lx, lz, w, y=0.0):
    return box(lx, w, lz, at=(x, y, z - lz / 2))

def CX(r, x0, x1, z, y=0.0, seg=12, r2=None): return cyl(r, x1 - x0, at=(x0, y, z), seg=seg, r2=r2, axis='X')
def CY(r, y0, y1, x, z, seg=10): return cyl(r, y1 - y0, at=(x, y0, z), seg=seg, axis='Y')
def CZ(r, z0, z1, x, y=0.0, seg=10, r2=None): return cyl(r, z1 - z0, at=(x, y, z0), seg=seg, r2=r2)

def lathe(prof, z, y=0.0, seg=12, phase=None):
    """Drehkörper um die x-Achse (y, z): prof = [(x, r)…]; Facetten zeigen nach ±y/±z."""
    bm = bmesh.new(); ph = pi / seg if phase is None else phase; rings = []
    for x, r in prof:
        if r < 1e-6: rings.append([bm.verts.new((x, y, z))]); continue
        rings.append([bm.verts.new((x, y + r * cos(ph + 2 * pi * k / seg), z + r * sin(ph + 2 * pi * k / seg))) for k in range(seg)])
    for a, b in zip(rings, rings[1:]):
        for k in range(seg):
            if len(a) == 1 and len(b) == 1: break
            if len(a) == 1: bm.faces.new((a[0], b[k], b[(k + 1) % seg]))
            elif len(b) == 1: bm.faces.new((a[k], a[(k + 1) % seg], b[0]))
            else: bm.faces.new((a[k], a[(k + 1) % seg], b[(k + 1) % seg], b[k]))
    if len(rings[0]) > 1: bm.faces.new(rings[0][::-1])
    if len(rings[-1]) > 1: bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return bm

def arc(cx, cz, r, a0, a1, n=6):
    return [(cx + r * cos(rad(a0 + (a1 - a0) * i / n)), cz + r * sin(rad(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]

def band(path, th):
    """Linienzug [(x, z)…] → geschlossener Umriss mit Dicke th (Bügel, Streben, Abzüge)."""
    L, R = [], []
    for i, (x, z) in enumerate(path):
        a = path[max(i - 1, 0)]; b = path[min(i + 1, len(path) - 1)]
        dx, dz = b[0] - a[0], b[1] - a[1]; l = hypot(dx, dz) or 1
        nx, nz = -dz / l, dx / l
        L.append((x + nx * th / 2, z + nz * th / 2)); R.append((x - nx * th / 2, z - nz * th / 2))
    return L + R[::-1]

def stad(x, z, lx, lz, n=2):
    """Langloch-Umriss (x, z) mittig."""
    r = min(lx, lz) / 2
    if lx >= lz:
        return arc(x + lx / 2 - r, z, r, -90, 90, n) + arc(x - lx / 2 + r, z, r, 90, 270, n)
    return arc(x, z + lz / 2 - r, r, 0, 180, n) + arc(x, z - lz / 2 + r, r, 180, 360, n)

def rect(x0, z0, x1, z1): return [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]

# ---------------------------------------------------------------- Waffe
class Gun:
    def __init__(s, wid, at):
        d = W[wid]; s.id = wid; s.d = d
        s.root = root('w_' + wid, at=at, cls=d['cls']); s.root['name'] = d['name']
        s.P = {}; s.M = {}; s.mmag = None

    def add(s, part, mat, bm, bev=BEV, ang=35):
        if bev: bevel(bm, bev[0], bev[1], angle=ang)
        s.P.setdefault(part, []).append((bm, mat)); return bm

    def mark(s, k, at): s.M[k] = tuple(at)

    def build(s):
        objs = []
        for part, pieces in s.P.items():
            big = bmesh.new(); mats = []
            for bm, m in pieces:
                if m not in mats: mats.append(m)
                mi = mats.index(m)
                for f in bm.faces: f.material_index = mi; f.smooth = True
                for e in bm.edges:
                    e.smooth = not (len(e.link_faces) == 2 and e.calc_face_angle(0) > rad(40))
                tmp = bpy.data.meshes.new('_tmp'); bm.to_mesh(tmp); bm.free(); big.from_mesh(tmp); bpy.data.meshes.remove(tmp)
            name = f'w_{s.id}.{part}'
            off = Vector(s.mmag) if part == 'mag' else Vector((0, 0, 0))
            if part == 'mag': bmesh.ops.translate(big, vec=-off, verts=big.verts)
            me = bpy.data.meshes.new(name); big.to_mesh(me); big.free()
            for m in mats: me.materials.append(M(m))
            o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
            o.parent = s.root; o.location = off; o['part'] = part; objs.append(o)
            # gewichtete Normalen: große Flächen bleiben eben, Fasen weich (kein Glanz-Verlauf über lange N-Ecken)
            md = o.modifiers.new('wn', 'WEIGHTED_NORMAL'); md.mode = 'FACE_AREA'; md.keep_sharp = True; md.weight = 100
            bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_apply(modifier='wn')
        for k, at in s.M.items(): mark(k, at, parent=s.root)
        return objs

# ---------------------------------------------------------------- Bausteine
def dk(g, part, pts, y, d=.0012, mat='wpn_hole'):
    """Dunkle Öffnung/Schlitz als dünne Fläche auf der Seite bei y."""
    g.add(part, mat, S(pts, d, y), bev=None)

def dk2(g, part, pts, hw, d=.0012, mat='wpn_hole'):
    for y in (-hw, hw): dk(g, part, pts, y, d, mat)

def screw(g, part, x, z, hw, r=.0026, mat='gun_steel', both=True):
    for sy in ((-1, 1) if both else (-1,)):
        y0 = sy * hw
        g.add(part, mat, CY(r, min(y0, y0 + sy * .0014), max(y0, y0 + sy * .0014), x, z, seg=8), bev=None)

def pin(g, part, x, z, hw, r=.0021, mat='gun_steel'):
    g.add(part, mat, CY(r, -hw - .0009, hw + .0009, x, z, seg=8), bev=None)

def rail(g, part, x0, x1, z, y=0.0, face='top', w=.021, mat='gun_black', pitch=.0115):
    """Picatinny-Schiene mit Querrippen (Höhe .0092). face top/bottom/left."""
    pieces = [SY([(-w * .36, -.0004), (w * .36, -.0004), (w * .36, .0036), (-w * .36, .0036)], x0, x1)]
    if x1 - x0 > .25: pitch = max(pitch, .013)
    n = max(1, int((x1 - x0 - .003) / pitch))
    off = x0 + ((x1 - x0) - ((n - 1) * pitch + .0055)) / 2
    for i in range(n):
        xa = off + i * pitch
        pieces.append(SY([(-w / 2 + .002, .003), (w / 2 - .002, .003), (w / 2, .0058), (w / 2 - .0022, .0092),
                          (-w / 2 + .0022, .0092), (-w / 2, .0058)], xa, xa + .0055))
    for bm in pieces:
        if face == 'bottom': tf(bm, rx=180)
        elif face == 'left': tf(bm, rx=90)
        tf(bm, at=(0, y, z)); g.add(part, mat, bm, bev=None)

def grip(g, x, z, rake=18, L=.095, wt=.032, wb=.03, w=.03, mat='gun_black', panel='wpn_grip', grooves=0, hump=.004,
         ribs=6, part='receiver', cap=None, backribs=0):
    """Pistolengriff: Oberkante Mitte bei (x, z), nach hinten geneigt (rake°)."""
    hw, hb = wt / 2, wb / 2
    front = [(hw, .006)]
    for i in range(1, grooves * 2 + 1):
        t = i / (grooves * 2 + 1); zz = -L * (.1 + .8 * t)
        front.append((hw + (hb - hw) * t + (.0028 if i % 2 else -.0012), zz))
    pts = front + [(hb, -L + .004), (hb - .004, -L), (-hb - .001, -L), (-hb - .003, -L + .004), (-hb, -L * .55),
                   (-hw - hump, -L * .22), (-hw - hump * .6, -L * .06), (-hw, .006)]
    pcs = [(mat, S(pts, w), BEV)]
    if panel:
        pp = [(hw - .0065, -L * .12), (hb - .0055, -L * .88), (-hb + .005, -L * .88), (-hw + .004 - hump * .6, -L * .16)]
        pcs.append((panel, S(pp, w + .003), (.0012, 1)))
        for i in range(ribs):
            t = (i + .5) / ribs; zz = -L * (.18 + .66 * t)
            xf = hw - .009 + (hb - hw) * (.12 + .76 * t); xb = -hw + .008 - hump * .5
            pcs.append((panel, B((xf + xb) / 2, zz, xf - xb, .0016, w + .0048), None))
    for i in range(backribs):
        zz = -L * (.2 + .6 * i / max(1, backribs - 1))
        pcs.append(('wpn_hole', B(-hb - .0008 - (hw - hb) * (1 - (i / max(1, backribs - 1))) * .5, zz, .0024, .0012, w * .8), None))
    if cap: pcs.append((cap, B(-.001, -L + .0015, wb + .004, .005, w + .002), MED))
    for m, bm, bv in pcs: tf(bm, ry=rake, at=(x, 0, z)); g.add(part, m, bm, bv)
    return (x - L * sin(rad(rake)), z - L * cos(rad(rake)))   # Mitte Unterkante (für Magazin im Griff)

def guard(g, xb, xf, zt, zb, r=.01, th=.005, w=.013, mat='gun_black', part='receiver'):
    path = [(xf - .001, zt + .002), (xf, zb + r)] + arc(xf - r, zb + r, r, 0, -90, 4)[1:] + [(xb, zb), (xb - .004, zb + .003)]
    g.add(part, mat, S(band(path, th), w), bev=SM)

def trigger(g, x, zt, L=.02, mat='gun_black', part='receiver', w=.0065):
    path = [(x + .001, zt + .003), (x - .0005, zt - L * .45), (x + .0012, zt - L * .85), (x + .0045, zt - L)]
    g.add(part, mat, S(band(path, .0055), w), bev=SM)

def mag(g, xm, zm, L=.15, d=.06, w=.024, bend=0, tilt=0, top=.02, mat='gun_black', base='gun_orange', ribs=True,
        basez=.011, n=10, window=False):
    """Magazin am Schacht (xm, zm) = m_mag, hängt nach −z. tilt/bend in Grad (+ = Boden nach vorn)."""
    g.mmag = (xm, 0, zm); g.mark('m_mag', (xm, 0, zm))
    if abs(bend) < 8: n = min(n, 5)
    t0 = rad(tilt)
    def phi(s): return t0 + rad(bend) * max(0, s) / L
    cs = [(-top, (-top * sin(t0), top * cos(t0)))]
    p = [0.0, 0.0]; s = 0.0; ds = L / n; cs.append((0.0, (0.0, 0.0)))
    for i in range(n):
        for _ in range(4):
            f = phi(s + ds / 8); p[0] += ds / 4 * sin(f); p[1] -= ds / 4 * cos(f); s += ds / 4
        cs.append((s, (p[0], p[1])))
    def off(c, s, k): f = phi(s); return (c[0] + cos(f) * k, c[1] + sin(f) * k)
    back = [off(c, s_, -d / 2) for s_, c in cs]; front = [off(c, s_, d / 2) for s_, c in cs]
    pcs = [(mat, S(back + front[::-1], w), BEV)]
    if ribs:
        for k in (-d * .26, d * .26):
            path = [off(c, s_, k) for s_, c in cs if .012 < s_ < L - .02]
            if len(path) >= 2: pcs.append((mat, S(band(path, .004), w + .003), SM))
    if window:
        for s_, c in cs[3:-3:2]:
            pcs.append(('wpn_hole', S(stad(*off(c, s_, -d * .05), .0035, .0035, 2), .001, -w / 2 - .0012), None))
    sL, cL = cs[-1]; bm = B(0, -basez / 2 - .001, d + .008, basez, w + .006); tf(bm, ry=-deg(phi(sL)), at=(cL[0], 0, cL[1]))
    pcs.append((base, bm, MED))
    bm = B(0, -basez - .001, d * .6, .003, w * .6); tf(bm, ry=-deg(phi(sL)), at=(cL[0], 0, cL[1])); pcs.append((base, bm, SM))
    for m, bm, bv in pcs: tf(bm, at=(xm, 0, zm)); g.add('mag', m, bm, bv)

def facets(g, part, x0, x1, zc, r, angles, lz=.004, seg=12, mat='wpn_hole', yc=0.0):
    """Langlöcher/Nuten auf Facetten eines Drehkörpers (Winkel in Grad: 180 = links −y, 90 = oben)."""
    for a in angles:
        bm = S(stad((x0 + x1) / 2, zc, x1 - x0, lz), .0012, yc - r * cos(pi / seg))
        tf(bm, rx=a - 180, piv=(0, yc, zc)); g.add(part, mat, bm, bev=None)

def fold_rear(g, x, z, part='sight', mat='gun_black'):
    g.add(part, mat, B(x, z + .004, .026, .008, .022), SM)
    g.add(part, mat, S([(x - .007, z + .007), (x + .007, z + .007), (x + .004, z + .026), (x - .004, z + .026)], .018), SM)
    g.add(part, 'gun_metal', torus(.0042, .0016, at=(x, 0, z + .021), seg=8, seg2=4, axis='X'), bev=None)
    g.add(part, 'gun_metal', CY(.003, -.013, .013, x - .003, z + .006, seg=8), bev=None)

def fold_front(g, x, z, part='sight', mat='gun_black'):
    g.add(part, mat, B(x, z + .004, .024, .008, .022), SM)
    g.add(part, mat, S([(x - .009, z + .007), (x + .009, z + .007), (x + .004, z + .03), (x - .004, z + .03)], .02), SM)
    g.add(part, 'gun_metal', B(x, z + .027, .003, .012, .0035), SM)
    g.add(part, 'wpn_hole', B(x, z + .022, .0085, .009, .0205), bev=None)

def swivel(g, part, x, z, mat='gun_metal', R=.008):
    g.add(part, mat, torus(R, .0016, at=(x, 0, z - R), seg=10, seg2=4, axis='Y'), bev=None)
    g.add(part, mat, CZ(.0035, z - .003, z + .003, x, seg=8), bev=None)

def qd(g, part, x, z, y, mat='gun_metal'):
    sy = -1 if y < 0 else 1
    g.add(part, mat, CY(.0055, min(y, y + sy * .003), max(y, y + sy * .003), x, z, seg=10), bev=None)
    g.add(part, 'wpn_hole', CY(.003, min(y, y + sy * .0035), max(y, y + sy * .0035), x, z, seg=8), bev=None)

def flash_hider(g, x0, x1, zb, r=.011, mat='gun_black', part='barrel', n=3):
    g.add(part, mat, lathe([(x0, r * .8), (x0 + .004, r), (x1 - .003, r), (x1, r * .85), (x1, r * .5), (x1 - .001, 0.0)], zb), MED)
    facets(g, part, x0 + .008, x1 - .004, zb, r, [180, 120, 240, 60, 0, 300][:n * 2], lz=.0028)

def thread(g, x0, x1, zb, r, part='barrel', mat='gun_metal'):
    prof = []; k = 0; x = x0
    while x < x1 - 1e-4:
        prof.append((x, r if k % 2 == 0 else r * .9)); x += .002; k += 1
    prof.append((x1, r * .9)); prof.append((x1, r * .55)); prof.append((x1 - .0005, 0.0))
    g.add(part, mat, lathe(prof, zb, seg=10), bev=None)

def muzzle_dark(g, x, zb, r, part='barrel'):
    g.add(part, 'wpn_hole', CX(r, x - .0005, x + .0006, zb, seg=10), bev=None)

# ---------------------------------------------------------------- AR-Familie (Falcon, Marksman): Unter-/Obergehäuse
def ar_core(g, k=1.0, wl=.022, wu=.026, lowmat='gun_black', upmat='gun_black', accent='gun_red', zg=.013):
    def P(pts): return [(x * k, z * k) for x, z in pts]
    low = P([(-.075, .046), (.125, .046), (.129, .040), (.124, .024), (.120, -.002), (.113, -.010), (.054, -.010), (.049, -.002),
             (.047, zg / k), (-.018, zg / k), (-.055, .019), (-.075, .028)])
    g.add('receiver', lowmat, S(low, wl))
    # Magazinschacht-Rippen, Abzugsbügel-Ohren, Stifte
    dk2(g, 'receiver', P(rect(.058, -.006, .108, -.003)), wl / 2, mat='wpn_gm')
    for x, z in ((-.062, .037), (.116, .037), (.0, .026), (.03, .026)): pin(g, 'receiver', x * k, z * k, wl / 2)
    # Sicherungshebel (links, Akzent) + Verschlussfang
    g.add('receiver', accent, CY(.0055, -wl / 2 - .002, -wl / 2, -.012 * k, .031 * k, seg=10), bev=None)
    g.add('receiver', accent, S(band([(-.012 * k, .031 * k), (-.026 * k, .036 * k)], .004), .0016, -wl / 2 - .0026), bev=None)
    g.add('receiver', lowmat, S([(.044 * k, .022 * k), (.05 * k, .022 * k), (.052 * k, .04 * k), (.046 * k, .042 * k)], .003, -wl / 2 - .001), SM)
    # Magazinknopf rechts, Schutzrippe links
    g.add('receiver', 'gun_metal', CY(.004, wl / 2, wl / 2 + .003, .043 * k, .026 * k, seg=10), bev=None)
    # Obergehäuse
    up = P([(-.075, .046), (.128, .046), (.128, .084), (-.075, .084)])
    g.add('receiver', upmat, S(up, wu))
    hu = wu / 2
    dk(g, 'receiver', P(rect(-.018, .054, .044, .073)), hu)                    # Auswurffenster rechts
    g.add('receiver', 'gun_metal', S(P(rect(.02, .053, .046, .074)), .0016, hu + .0012), SM)   # Staubschutzdeckel
    g.add('receiver', upmat, CY(.0065, hu, hu + .012, -.03 * k, .072 * k, seg=10), SM)          # Vorschubhilfe
    g.add('receiver', upmat, S(P([(-.03, .084), (-.018, .084), (-.018, .074), (-.03, .07)]), .006, hu + .002), SM)  # Hülsenabweiser
    dk(g, 'receiver', P(rect(-.07, .052, .12, .0535)), -hu, d=.0008)          # Trennfuge links
    # Spannhebel hinten
    g.add('receiver', upmat, B(-.083 * k, .078 * k, .018, .008, .034), MED)
    g.add('receiver', accent, B(-.087 * k, .078 * k, .007, .009, .006, y=-.016), SM)
    # Puffer-Mutter
    g.add('receiver', 'gun_metal', lathe([(-.083 * k, .018), (-.075 * k, .018), (-.075 * k, .012)], .058 * k), SM)

def buffer_stock(g, zb, x0, x1, mat='gun_black', body=None, pad='rubber'):
    g.add('stock', mat, lathe([(x0, .0155), (x1, .0155), (x1 - .002, .012), (x1 - .002, 0.0)], zb, seg=12), MED)
    for i in range(5): g.add('stock', 'wpn_hole', B(x0 - .055 - i * .018, zb - .0157, .004, .0012, .01), bev=None)

# ================================================================ PISTOLEN
def vexp9(g):
    zb = .032; ws, wf = .024, .022
    sl = [(-.058, .019), (.12, .019), (.12, .040), (.113, .047), (-.052, .047), (-.058, .041)]
    g.add('receiver', 'gun_metal', S(sl, ws))
    for i in range(6): dk2(g, 'receiver', rect(-.054 + i * .0055 - .0009, .025, -.058 + i * .0055 + .0009, .044), ws / 2, d=.0011)
    for i in range(4): dk2(g, 'receiver', rect(.088 + i * .0055 - .0009, .025, .088 + i * .0055 + .0009, .044), ws / 2, d=.0011)
    g.add('receiver', 'wpn_hole', B(.022, .0471, .04, .0014, .013, y=.003), bev=None)                  # Auswurf oben
    g.add('receiver', 'gun_steel', B(.016, .0474, .026, .0016, .0115, y=.003), bev=SM)                 # Laufhaube
    g.add('receiver', 'gun_black', B(-.024, .0476, .034, .0018, .018), bev=SM)                         # Optik-Deckplatte
    for x in (-.035, -.013): g.add('receiver', 'gun_steel', CZ(.0018, .048, .0492, x, seg=8), bev=None)
    g.mark('m_optic', (-.024, 0, .0494))
    # Rahmen (Polymer)
    fr = [(-.06, .019), (.113, .019), (.117, .013), (.112, .004), (.058, .004), (.052, .008), (-.04, .009), (-.062, .010), (-.066, .014)]
    g.add('receiver', 'gun_black', S(fr, wf))
    for x in (.08, .094): g.add('receiver', 'wpn_hole', B(x, .004, .0035, .0012, .016), bev=None)     # Schienen-Querschlitze
    g.add('receiver', 'gun_black', S(rect(.066, .007, .11, .017), .002, -wf / 2 - .0008), SM)          # Seitenleiste
    g.mark('m_side', (.088, -wf / 2 - .0018, .012))
    g.add('receiver', 'gun_metal', S([(.006, .019), (.034, .019), (.03, .023), (.012, .023)], .002, -wf / 2 - .002), SM)   # Schlittenfang
    g.add('receiver', 'gun_metal', S(rect(.044, .014, .05, .018), .002, -wf / 2 - .001), SM)          # Zerlegehebel
    for x in (.026, -.028): pin(g, 'receiver', x, .013, wf / 2)
    bot = grip(g, .003, .009, rake=18, L=.082, wt=.034, wb=.031, w=.03, panel='wpn_grip', grooves=2, ribs=7)
    guard(g, .012, .064, .005, -.019, r=.009, th=.0055, w=.013)
    trigger(g, .03, .006, L=.019, mat='gun_orange')
    g.add('receiver', 'gun_black', B(.012, .002, .007, .007, .004, y=-.0155), SM)                    # Magazinknopf
    # Lauf (Gewinde vorn)
    g.add('barrel', 'gun_steel', CX(.0066, -.03, .116, zb, seg=12), MED)
    thread(g, .116, .127, zb, .0066)
    muzzle_dark(g, .127, zb, .0045)
    g.mark('m_muzzle', (.127, 0, zb))
    # Visier
    for y in (-.0055, .0055): g.add('sight', 'gun_black', B(-.05, .0505, .007, .007, .006, y=y), SM)
    g.add('sight', 'gun_black', B(-.05, .0485, .008, .003, .019), SM)
    g.add('sight', 'gun_black', B(.107, .0495, .007, .005, .004), SM)
    g.add('sight', 'gun_orange', B(.1038, .0505, .0008, .002, .0025), bev=None)
    mag(g, bot[0] + .001, bot[1] + .002, L=.008, d=.028, w=.021, tilt=-18, top=.075, base='gun_orange', ribs=False, basez=.009)

def duke45(g):
    zb = .031; ws, wf = .022, .021
    sl = [(-.066, .018), (.13, .018), (.13, .038), (.124, .044), (-.059, .044), (-.066, .039)]
    g.add('receiver', 'gun_steel', S(sl, ws))
    for i in range(8): dk2(g, 'receiver', rect(-.062 + i * .005 - .0008, .022, -.062 + i * .005 + .0008, .040), ws / 2, d=.001, mat='wpn_steel_d')
    dk(g, 'receiver', rect(.003, .03, .042, .041), ws / 2)
    dk(g, 'receiver', rect(-.04, .0185, .124, .0195), -ws / 2, d=.0007)
    # Rahmen schwarz
    fr = [(-.066, .018), (.128, .018), (.132, .012), (.127, .006), (.072, .006), (.066, .009), (-.04, .009), (-.072, .008), (-.079, .013), (-.069, .018)]
    g.add('receiver', 'gun_black', S(fr, wf))
    g.add('receiver', 'gun_black', S(rect(.082, .007, .122, .016), .002, -wf / 2 - .0008), SM)
    g.mark('m_side', (.102, -wf / 2 - .0018, .0115))
    # Hahn (Ring), Daumensicherung, Fanghebel
    g.add('receiver', 'gun_metal', S([(-.062, .022), (-.068, .022), (-.077, .039), (-.074, .047), (-.066, .045), (-.062, .034)], .007), SM)
    g.add('receiver', 'wpn_hole', S(stad(-.0705, .039, .005, .006, 3), .0074), bev=None)
    g.add('receiver', 'gun_metal', S([(-.058, .019), (-.04, .021), (-.036, .027), (-.05, .027), (-.06, .024)], .0025, -wf / 2 - .0018), SM)
    g.add('receiver', 'gun_metal', S([(.0, .02), (.03, .02), (.036, .025), (.006, .026)], .0025, -wf / 2 - .0018), SM)
    g.add('receiver', 'gun_steel', CY(.0028, -wf / 2 - .004, -wf / 2, .03, .023, seg=8), bev=None)
    pin(g, 'receiver', -.05, .012, wf / 2); pin(g, 'receiver', .032, .012, wf / 2)
    bot = grip(g, .002, .009, rake=16, L=.086, wt=.033, wb=.031, w=.03, panel=None, grooves=0, backribs=8, hump=.002)
    # Holzschalen mit Rauten und Schrauben
    L, rk = .086, rad(16)
    for sy in (-1, 1):
        for mt, sc, dd in (('gun_wood_d', 1.0, .0024), ('gun_wood', .86, .0036)):
            pp = [(.012 * sc, -.008), (.011 * sc, -.078), (-.013 * sc, -.078), (-.014 * sc, -.008)]
            bm = S(pp, dd, sy * (.015 + dd / 2 - .0008)); tf(bm, ry=16, at=(.002, 0, .009)); g.add('grip', mt, bm, SM)
        for zz in (-.02, -.068):
            bm = S([(0, zz - .006), (.006, zz), (0, zz + .006), (-.006, zz)], .002, sy * .0172); tf(bm, ry=16, at=(.002, 0, .009)); g.add('grip', 'gun_wood_d', bm, SM)
            bm = CY(.0028, min(sy * .0178, sy * .0192), max(sy * .0178, sy * .0192), 0, zz, seg=8); tf(bm, ry=16, at=(.002, 0, .009)); g.add('grip', 'gun_steel', bm, bev=None)
    guard(g, .013, .07, .005, -.018, r=.012, th=.0045, w=.012)
    g.add('receiver', 'gun_steel', S([(.026, .006), (.033, .006), (.033, -.013), (.028, -.013)], .0065), SM)   # flacher Abzug
    g.add('receiver', 'wpn_hole', S(stad(.0305, -.004, .003, .009), .007), bev=None)
    g.add('receiver', 'gun_steel', CY(.0035, -.0168, -.0145, .014, .0, seg=10), bev=None)                      # Magazinknopf
    # Lauf + Buchse
    g.add('barrel', 'gun_steel', CX(.0065, -.03, .133, zb, seg=12), MED)
    g.add('barrel', 'gun_steel', lathe([(.129, .0085), (.134, .0088), (.135, .007)], zb), SM)
    thread(g, .134, .143, zb, .006)
    muzzle_dark(g, .143, zb, .0045)
    g.mark('m_muzzle', (.143, 0, zb))
    g.add('sight', 'gun_black', S([(-.056, .044), (-.042, .044), (-.046, .05), (-.056, .051)], .02), SM)
    g.add('sight', 'wpn_hole', B(-.051, .0496, .016, .004, .003), bev=None)
    g.add('sight', 'gun_black', S([(.11, .044), (.12, .044), (.118, .05), (.113, .05)], .0035), SM)
    mag(g, bot[0] + .001, bot[1] + .002, L=.006, d=.027, w=.019, tilt=-16, top=.078, mat='gun_metal', base='gun_black', ribs=False, basez=.008)
    g.add('mag', 'rubber', B(bot[0] - .002, bot[1] - .011, .022, .004, .016), SM)

def hammer357(g):
    zb = .040; za = .0275; hw = .016
    # Rahmen (Stahl)
    fr = [(-.03, .012), (.004, .007), (.004, .058), (-.012, .059), (-.026, .052), (-.034, .03)]
    g.add('receiver', 'gun_steel', S(fr, .03))
    g.add('receiver', 'gun_steel', S([(-.006, .049), (.058, .049), (.058, .059), (-.006, .059)], .02))          # Oberbrücke
    g.add('receiver', 'gun_steel', S([(.045, .007), (.06, .012), (.06, .059), (.045, .059)], .026))              # Vorderrahmen
    g.add('receiver', 'gun_steel', S([(.0, .004), (.06, .004), (.06, .011), (.0, .011)], .024))                  # Kran unten
    for x, z in ((-.018, .045), (-.02, .02), (.052, .02)): screw(g, 'receiver', x, z, .015 if x < 0 else .013)
    g.add('receiver', 'gun_steel', S(rect(-.024, .022, .002, .05), .002, -.016), SM)                              # Seitenplatte
    g.add('receiver', 'wpn_steel_d', S([(-.022, .032), (-.006, .032), (-.006, .038), (-.022, .038)], .004, -.017), SM)  # Trommelriegel
    for i in range(4): g.add('receiver', 'wpn_hole', B(-.019 + i * .004, .035, .0012, .005, .0012, y=-.0192), bev=None)
    # Hahn
    g.add('receiver', 'gun_metal', S([(-.008, .03), (-.022, .03), (-.03, .052), (-.044, .064), (-.04, .07), (-.024, .059), (-.01, .05)], .008), SM)
    for i in range(3): g.add('receiver', 'wpn_hole', B(-.038 + i * .004, .066 - i * .003, .0012, .004, .0085), bev=None)
    trigger(g, .022, .006, L=.02, mat='gun_steel', w=.008)
    guard(g, -.004, .052, .006, -.022, r=.016, th=.0045, w=.012, mat='gun_steel')
    # Griff (Holz, Fingermulden) mit Medaillon
    grip(g, -.004, .008, rake=24, L=.09, wt=.034, wb=.036, w=.036, mat='gun_wood', panel=None, grooves=3, hump=.006, part='grip', cap=None)
    for sy in (-1, 1):
        bm = CY(.0045, min(sy * .0178, sy * .0195), max(sy * .0178, sy * .0195), 0, -.05, seg=10); tf(bm, ry=24, at=(-.004, 0, .008)); g.add('grip', 'gun_steel', bm, bev=None)
    bm = S([(.011, -.012), (.013, -.075), (-.013, -.08), (-.014, -.016)], .0372); tf(bm, ry=24, at=(-.004, 0, .008)); g.add('grip', 'gun_wood_d', bm, SM)
    # Lauf mit Unterzug und Lüftungsschiene
    g.add('barrel', 'gun_steel', lathe([(.058, .0095), (.205, .0092), (.205, .006)], zb, seg=12), MED)
    g.add('barrel', 'gun_steel', S([(.058, .022), (.203, .025), (.205, .029), (.205, .039), (.058, .039)], .016))
    g.add('barrel', 'gun_steel', S(rect(.058, .047, .203, .0525), .008), MED)
    for i in range(9): dk2(g, 'barrel', rect(.068 + i * .015, .0485, .076 + i * .015, .0505), .0041, d=.001)
    g.add('barrel', 'gun_steel', CX(.0032, .204, .207, .028, seg=8), bev=None)
    muzzle_dark(g, .2055, zb, .0045)
    g.add('barrel', 'gun_steel', S([(.188, .0525), (.2, .0525), (.2, .061), (.196, .061)], .0045), SM)        # Korn-Rampe
    g.add('barrel', 'gun_red', B(.1965, .058, .0012, .004, .002), bev=None)
    rail(g, 'barrel', .09, .13, .0525, w=.016)
    g.mark('m_optic', (.11, 0, .0617))
    g.add('sight', 'gun_black', S([(-.008, .059), (.012, .059), (.012, .064), (-.004, .066), (-.008, .064)], .014), SM)
    g.add('sight', 'wpn_hole', B(-.006, .0645, .004, .004, .003), bev=None)
    # Trommel (Teil extra): 6 Kammern, Kanneluren
    g.add('extra', 'gun_steel', lathe([(.005, .014), (.006, .018), (.008, .019), (.041, .019), (.043, .017), (.044, .013), (.044, .006)], za, seg=18), MED, ang=25)
    for a in range(0, 360, 60):
        bm = S(stad(.0245, za, .02, .0055), .0012, -.0188 * cos(pi / 18)); tf(bm, rx=a + 30, piv=(0, 0, za)); g.add('extra', 'wpn_steel_d', bm, bev=None)
        bm = CX(.0048, .0438, .0446, za + .0125 * sin(rad(a)), y=.0125 * cos(rad(a)), seg=10); g.add('extra', 'wpn_hole', bm, bev=None)
    g.add('extra', 'gun_steel', CX(.0042, .044, .056, za, seg=10), SM)

def viper(g):
    zb = .045; w = .032; hw = w / 2
    up = [(-.09, .026), (.13, .026), (.13, .064), (.125, .070), (-.085, .070), (-.09, .065)]
    g.add('receiver', 'gun_black', S(up, w))
    for i in range(3): dk2(g, 'receiver', stad(.078 + i * .016, .036, .011, .006), hw)
    dk(g, 'receiver', stad(.015, .056, .07, .005), -hw)                                      # Spannschlitz links
    g.add('receiver', 'gun_red', CY(.0055, -hw - .012, -hw - .004, .036, .056, seg=10), SM)
    g.add('receiver', 'gun_black', CY(.003, -hw - .005, -hw, .036, .056, seg=8), bev=None)
    dk(g, 'receiver', rect(.0, .043, .045, .06), hw)
    for x in (-.075, -.03, .11): pin(g, 'receiver', x, .033, hw)
    g.add('receiver', 'gun_black', S([(-.09, .03), (-.095, .034), (-.095, .062), (-.09, .065)], .026), MED)        # Endkappe
    g.add('receiver', 'gun_metal', torus(.006, .0017, at=(-.0995, 0, .056), seg=10, seg2=4, axis='Y'), bev=None)
    rail(g, 'receiver', -.083, .124, .070)
    g.mark('m_optic', (.02, 0, .0792))
    # Unterteil mit Handstopp
    lo = [(-.06, .026), (.13, .026), (.13, .019), (.121, .012), (.118, -.03), (.112, -.036), (.099, -.036), (.095, -.003), (.084, .010), (-.06, .010)]
    g.add('receiver', 'gun_black', S(lo, .028))
    for i in range(4): g.add('receiver', 'wpn_grip', B(.1185, -.004 - i * .007, .0025, .0018, .024), bev=None)
    rail(g, 'receiver', .077, .124, .045, y=-hw, face='left', w=.018)
    g.mark('m_side', (.1, -hw - .0092, .045))
    bot = grip(g, .004, .011, rake=10, L=.088, wt=.034, wb=.032, w=.032, grooves=0, ribs=7)
    guard(g, .015, .072, .011, -.018, r=.01, th=.0055, w=.014)
    trigger(g, .032, .011, L=.019, mat='gun_red')
    g.add('receiver', 'gun_red', CY(.0045, -.018, -.0155, -.01, .018, seg=10), bev=None)
    g.add('receiver', 'gun_red', S(band([(-.01, .018), (-.022, .022)], .0035), .0015, -.0185), bev=None)
    g.add('barrel', 'gun_metal', lathe([(.12, .0105), (.138, .0105), (.14, .008), (.184, .0075)], zb, seg=12), MED)
    thread(g, .184, .2, zb, .0075)
    muzzle_dark(g, .2, zb, .0048)
    g.mark('m_muzzle', (.2, 0, zb))
    fold_rear(g, -.07, .079); fold_front(g, .112, .079)
    mag(g, bot[0] + .001, bot[1] + .002, L=.085, d=.03, w=.024, tilt=-10, top=.08, base='gun_red', window=True)

# ================================================================ MASCHINENPISTOLEN
def hornet(g):
    zb = .05; hw = .019
    sec = [(-.017, .025), (.017, .025), (.019, .03), (.019, .058), (.014, .072), (.006, .077), (-.006, .077), (-.014, .072), (-.019, .058), (-.019, .03)]
    g.add('receiver', 'gun_black', SY(sec, -.075, .17))
    for z in (.064,): g.add('receiver', 'gun_black', S(band([(-.06, z), (.15, z)], .004), .041), SM)
    dk(g, 'receiver', rect(-.01, .048, .04, .062), hw)
    for x in (-.06, -.02, .135): pin(g, 'receiver', x, .035, hw)
    g.add('receiver', 'gun_black', S([(-.03, .025), (.06, .025), (.062, .006), (-.03, .006)], .026), MED)          # Abzugsgehäuse
    g.add('receiver', 'gun_black', S([(.058, .026), (.104, .026), (.104, -.004), (.1, -.008), (.06, -.008), (.057, -.004)], .03), MED)
    g.add('receiver', 'gun_tan', CY(.0055, -.017, -.013, -.012, .016, seg=10), bev=None)
    g.add('receiver', 'gun_tan', S(band([(-.012, .016), (-.026, .02)], .004), .0016, -.0178), bev=None)
    rail(g, 'receiver', -.045, .15, .077)
    g.mark('m_optic', (.05, 0, .0862))
    # Spannrohr + Spannhebel links
    g.add('receiver', 'gun_black', lathe([(.17, .0105), (.25, .0105), (.252, .008)], .066, seg=12), MED)
    dk(g, 'receiver', stad(.2, .066, .06, .004), -.0105)
    g.add('receiver', 'gun_black', CY(.0028, -.034, -.009, .236, .067, seg=8), bev=None)
    g.add('receiver', 'gun_tan', CY(.0058, -.042, -.033, .236, .067, seg=10), SM)
    bot = grip(g, .004, .007, rake=15, L=.095, wt=.032, wb=.03, w=.03, grooves=1, ribs=7)
    guard(g, .016, .056, .007, -.017, r=.01, th=.005, w=.014)
    trigger(g, .03, .007, L=.019, mat='gun_tan')
    # Handschutz (tan) mit Handstopp
    hs = [(-.021, .028), (.021, .028), (.024, .034), (.024, .06), (.019, .07), (-.019, .07), (-.024, .06), (-.024, .034)]
    g.add('handguard', 'gun_tan', SY(hs, .104, .262))
    g.add('handguard', 'gun_tan', S([(.252, .028), (.272, .028), (.276, .02), (.271, .006), (.262, .006), (.252, .022)], .042), MED)
    for i in range(4): dk2(g, 'handguard', stad(.125 + i * .021, .057, .014, .0055), .024)
    for i in range(5): g.add('handguard', 'wpn_tan_d', B(.12 + i * .007, .028, .0025, .0014, .04), bev=None)
    rail(g, 'handguard', .17, .232, .028, face='bottom', w=.019)
    g.mark('m_under', (.201, 0, .028 - .0092))
    rail(g, 'handguard', .175, .235, .047, y=-.024, face='left', w=.017)
    g.mark('m_side', (.205, -.024 - .0092, .047))
    g.add('barrel', 'gun_metal', lathe([(.262, .008), (.27, .011), (.298, .011), (.3, .0075)], zb, seg=12), MED)
    for a in (180, 60, 300):
        bm = B(.284, zb, .02, .003, .004, y=-.0118); tf(bm, rx=a - 180, piv=(0, 0, zb)); g.add('barrel', 'gun_metal', bm, SM)
    thread(g, .3, .32, zb, .0075)
    muzzle_dark(g, .32, zb, .0048)
    g.mark('m_muzzle', (.32, 0, zb))
    # Visier: Lochtrommel hinten, Ringkorn vorn
    g.add('sight', 'gun_black', B(-.063, .081, .018, .008, .02), MED)
    g.add('sight', 'gun_metal', CY(.0085, -.011, .011, -.063, .091, seg=10), SM)
    g.add('sight', 'wpn_hole', CY(.0025, -.0115, .0115, -.063, .094, seg=8), bev=None)
    g.add('sight', 'gun_black', S([(.236, .07), (.256, .07), (.256, .082), (.24, .082)], .018), MED)
    g.add('sight', 'gun_black', torus(.009, .0018, at=(.248, 0, .09), seg=12, seg2=4, axis='X'), bev=None)
    g.add('sight', 'gun_metal', B(.248, .087, .003, .009, .0025), SM)
    # Klappschaft (Skelett)
    g.add('stock', 'gun_black', S(rect(-.091, .022, -.075, .074), .03), MED)
    g.add('stock', 'gun_metal', CZ(.004, .018, .078, -.083, seg=10), bev=None)
    g.add('stock', 'gun_black', S(band([(-.09, .066), (-.172, .07)], .009), .016), SM)
    g.add('stock', 'gun_black', S(band([(-.09, .03), (-.172, -.03)], .009), .016), SM)
    g.add('stock', 'gun_black', S(band([(-.17, .074), (-.17, -.038)], .009), .022), SM)
    g.add('stock', 'rubber', S([(-.174, .078), (-.18, .078), (-.181, -.04), (-.174, -.042)], .03), MED)
    for i in range(4): g.add('stock', 'wpn_hole', B(-.1815, .06 - i * .03, .0012, .004, .02), bev=None)
    mag(g, .081, -.008, L=.13, d=.034, w=.023, tilt=4, bend=7, top=.03, base='gun_tan')

def stinger(g):
    zb = .036; w = .036; hw = w / 2
    up = [(-.06, .045), (.17, .045), (.2, .05), (.2, .095), (-.055, .095), (-.06, .09)]
    g.add('receiver', 'gun_black', S(up, w))
    lo = [(-.05, .045), (.2, .045), (.205, .036), (.18, -.005), (.145, -.018), (.096, -.018), (.085, -.008), (.075, .012), (-.03, .012), (-.05, .03)]
    g.add('receiver', 'gun_black', S(lo, w - .004))
    for sy in (-1, 1): g.add('receiver', 'gun_orange', S(band([(.197, .041), (.178, .003), (.146, -.011)], .006), .0012, sy * (hw - .0014)), bev=None)
    dk(g, 'receiver', [(-.03, .06), (.03, .06), (.045, .082), (-.03, .082)], -hw, mat='wpn_gm')
    dk(g, 'receiver', stad(.1, .075, .12, .005), -hw)
    g.add('receiver', 'gun_orange', CY(.006, -hw - .012, -hw - .002, .15, .075, seg=10), SM)
    g.add('receiver', 'gun_black', CY(.003, -hw - .003, -hw, .15, .075, seg=8), bev=None)
    for x, z in ((-.04, .06), (.06, .03), (.16, .03)): pin(g, 'receiver', x, z, hw)
    g.add('receiver', 'gun_orange', CY(.0055, -hw - .002, -hw + .001, -.012, .028, seg=10), bev=None)
    g.add('receiver', 'gun_orange', S(band([(-.012, .028), (-.026, .033)], .004), .0016, -hw - .0026), bev=None)
    rail(g, 'receiver', -.05, .198, .095)
    g.mark('m_optic', (.06, 0, .1042))
    bot = grip(g, .005, .012, rake=12, L=.092, wt=.033, wb=.031, w=.032, grooves=0, ribs=7)
    guard(g, .017, .07, .012, -.016, r=.01, th=.0055, w=.015)
    trigger(g, .034, .012, L=.02, mat='gun_orange')
    # Laufmantel
    sh = [(-.019, .022), (.019, .022), (.021, .026), (.021, .078), (.017, .083), (-.017, .083), (-.021, .078), (-.021, .026)]
    g.add('handguard', 'gun_black', SY(sh, .2, .275))
    for i in range(3): dk2(g, 'handguard', [(.21 + i * .02, .065), (.222 + i * .02, .065), (.226 + i * .02, .075), (.214 + i * .02, .075)], .021)
    rail(g, 'handguard', .21, .27, .022, face='bottom', w=.019)
    g.mark('m_under', (.24, 0, .022 - .0092))
    rail(g, 'handguard', .21, .27, .045, y=-.021, face='left', w=.017)
    g.mark('m_side', (.24, -.021 - .0092, .045))
    g.add('barrel', 'gun_metal', lathe([(.27, .0085), (.292, .0085), (.293, .0075)], zb, seg=12), MED)
    thread(g, .292, .31, zb, .0075)
    muzzle_dark(g, .31, zb, .005)
    g.mark('m_muzzle', (.31, 0, zb))
    fold_rear(g, -.04, .1042); fold_front(g, .185, .1042)
    # Schaft (eckig, Klappgelenk)
    g.add('stock', 'gun_metal', S(rect(-.074, .05, -.06, .088), .03), MED)
    st = [(-.074, .09), (-.255, .09), (-.262, .086), (-.262, -.036), (-.255, -.04), (-.235, -.03), (-.17, .012), (-.12, .03), (-.074, .042)]
    g.add('stock', 'gun_black', S(st, .03))
    dk2(g, 'stock', [(-.12, .045), (-.2, .045), (-.2, .015)], .015)
    dk2(g, 'stock', [(-.215, .07), (-.24, .07), (-.24, -.012), (-.22, .0)], .015)
    g.add('stock', 'rubber', S(rect(-.25, .09, -.15, .097), .024), MED)
    g.add('stock', 'rubber', S([(-.262, .089), (-.27, .09), (-.271, -.035), (-.262, -.037)], .032), MED)
    qd(g, 'stock', -.24, .03, -.015)
    mag(g, .12, -.018, L=.125, d=.036, w=.026, top=.03, base='gun_orange', window=True)

def ratchet(g):
    zb = .05; w = .046; hw = w / 2
    rc = [(-.07, .02), (.17, .02), (.175, .03), (.175, .085), (-.065, .085), (-.07, .08)]
    g.add('receiver', 'gun_od', S(rc, w))
    dk2(g, 'receiver', [(-.055, .03), (.15, .03), (.15, .075), (-.045, .075), (-.055, .066)], hw, d=.0016, mat='wpn_od_d')
    for x in (-.03, .07, .13): screw(g, 'receiver', x, .07, hw + .0008, mat='gun_metal')
    dk(g, 'receiver', rect(.0, .05, .05, .068), hw + .0008)
    g.add('receiver', 'gun_black', CY(.003, -hw - .006, -hw, .155, .076, seg=8), bev=None)
    g.add('receiver', 'gun_black', CY(.0065, -hw - .013, -hw - .005, .155, .076, seg=10), SM)
    g.add('receiver', 'gun_orange', CY(.006, -hw - .002, -hw + .001, -.01, .03, seg=10), bev=None)
    g.add('receiver', 'gun_orange', S(band([(-.01, .03), (-.025, .035)], .004), .0016, -hw - .0026), bev=None)
    g.add('receiver', 'gun_od', S([(.062, .021), (.108, .021), (.108, -.003), (.103, -.008), (.066, -.008), (.062, -.003)], .036), MED)
    g.add('receiver', 'gun_black', B(.06, .0, .004, .012, .03), SM)
    rail(g, 'receiver', -.06, .172, .085)
    g.mark('m_optic', (.05, 0, .0942))
    bot = grip(g, .004, .021, rake=12, L=.1, wt=.034, wb=.032, w=.032, mat='gun_od', panel='wpn_od_d', grooves=2, ribs=6)
    guard(g, .016, .062, .021, -.017, r=.012, th=.0075, w=.018, mat='gun_od')
    trigger(g, .031, .02, L=.02, mat='gun_black')
    # Handschutz
    hs = [(-.021, .024), (.021, .024), (.023, .03), (.023, .085), (-.023, .085), (-.023, .03)]
    g.add('handguard', 'gun_od', SY(hs, .175, .262))
    for i in range(3): dk2(g, 'handguard', stad(.19 + i * .022, .07, .016, .006), .023)
    rail(g, 'handguard', .19, .255, .024, face='bottom', w=.019)
    g.mark('m_under', (.222, 0, .024 - .0092))
    rail(g, 'handguard', .2, .255, .046, y=-.023, face='left', w=.017)
    g.mark('m_side', (.228, -.023 - .0092, .046))
    rail(g, 'handguard', .176, .258, .085)
    g.add('barrel', 'gun_metal', lathe([(.262, .0085), (.3, .0085), (.3, .007)], zb, seg=12), MED)
    flash_hider(g, .3, .32, zb, r=.0105)
    g.mark('m_muzzle', (.32, 0, zb))
    fold_rear(g, -.05, .0942); fold_front(g, .245, .0942)
    # Seitenklappschaft mit Daumenloch
    g.add('stock', 'gun_black', S(rect(-.085, .03, -.07, .082), .036), MED)
    g.add('stock', 'gun_metal', CZ(.0045, .026, .086, -.078, seg=10), bev=None)
    g.add('stock', 'gun_od', S(band([(-.084, .077), (-.214, .077)], .012), .022), SM)
    g.add('stock', 'gun_od', S(band([(-.084, .036), (-.13, -.006), (-.214, -.026)], .012), .022), SM)
    g.add('stock', 'gun_od', S(band([(-.15, .074), (-.15, -.012)], .01), .02), SM)
    g.add('stock', 'gun_od', S(band([(-.21, .082), (-.21, -.036)], .012), .026), SM)
    g.add('stock', 'rubber', S([(-.214, .086), (-.226, .086), (-.228, -.042), (-.214, -.042)], .03), MED)
    g.add('stock', 'rubber', S(rect(-.205, .083, -.155, .089), .02), SM)
    swivel(g, 'stock', -.19, -.03)
    mag(g, .085, -.008, L=.13, d=.033, w=.024, bend=10, top=.03, base='gun_orange')

# ================================================================ STURMGEWEHRE
def kestrel(g):
    zb = .055; w = .028; hw = w / 2
    g.add('receiver', 'gun_black', S([(-.10, .015), (.15, .015), (.15, .07), (-.10, .07)], w))
    dc = [(-.0145, .066), (.0145, .066), (.0145, .074), (.011, .082), (.004, .085), (-.004, .085), (-.011, .082), (-.0145, .074)]
    g.add('receiver', 'gun_black', SY(dc, -.106, .13), MED)
    g.add('receiver', 'gun_metal', CX(.0035, -.112, -.104, .079, seg=8), bev=None)
    g.add('receiver', 'gun_black', S(rect(-.10, .015, .15, .03), w + .002), MED)       # Unterkante verstärkt
    g.add('receiver', 'gun_black', S(rect(.1, .03, .15, .066), w + .0025), MED)        # vorderes Lager
    for x, z in ((-.09, .022), (-.06, .022), (.11, .02), (.14, .02), (.11, .06), (.14, .06), (.04, .022), (.0, .022)):
        g.add('receiver', 'gun_metal', CY(.0022, -hw - .0026, hw + .0026, x, z, seg=8), bev=None)
    g.add('receiver', 'gun_black', S(rect(-.045, .032, .03, .056), .0035, -hw - .0012), SM)    # Seitenmontage
    for x in (-.035, .02): screw(g, 'receiver', x, .044, hw + .003, both=False)
    dk(g, 'receiver', rect(-.02, .048, .06, .064), hw)                                          # Auswurf rechts
    g.add('receiver', 'gun_steel', S(band([(.07, .056), (.09, .056)], .006), .01, hw + .006), SM)   # Spannhebel rechts
    g.add('receiver', 'gun_metal', S(band([(-.02, .045), (.07, .052)], .007), .003, hw + .002), SM)   # Sicherungshebel rechts
    rail(g, 'receiver', -.075, .03, .085, w=.019)
    g.mark('m_optic', (-.022, 0, .0942))
    g.add('receiver', 'gun_metal', S([(.052, .015), (.06, .015), (.058, -.006), (.052, -.006)], .012), SM)   # Magazinhalter
    bot = grip(g, .004, .016, rake=20, L=.098, wt=.03, wb=.028, w=.028, mat='gun_wood_d', panel=None, grooves=0, part='grip', cap='gun_black')
    for i in range(6):
        bm = B(-.0, -.02 - i * .011, .022, .0018, .0295); tf(bm, ry=20, at=(.004, 0, .016)); g.add('grip', 'gun_wood', bm, bev=None)
    guard(g, .015, .06, .015, -.014, r=.008, th=.004, w=.012)
    trigger(g, .03, .015, L=.02, mat='gun_metal')
    # Holzschaft + Kappe
    st = [(-.10, .065), (-.13, .063), (-.335, .035), (-.338, .03), (-.338, -.098), (-.33, -.105), (-.12, .006), (-.10, .018)]
    g.add('stock', 'gun_wood', S(st, .036))
    g.add('stock', 'gun_black', S([(-.338, .035), (-.345, .035), (-.345, -.104), (-.338, -.106)], .038), MED)
    g.add('stock', 'gun_black', S(rect(-.13, .02, -.1, .063), .0295), MED)
    for x in (-.12, -.11): screw(g, 'stock', x, .042, .0152)
    g.add('stock', 'gun_metal', torus(.008, .0017, at=(-.3, -.018, -.07), seg=10, seg2=4, axis='Y'), bev=None)
    dk2(g, 'stock', stad(-.24, .0, .06, .006), .018, mat='gun_wood_d')
    # Handschutz unten + oben (Holz)
    lh = [(.15, .03), (.17, .026), (.34, .026), (.36, .03), (.36, .068), (.15, .068)]
    g.add('handguard', 'gun_wood', S(lh, .044))
    dk2(g, 'handguard', stad(.255, .041, .15, .006), .022, mat='gun_wood_d')
    g.add('handguard', 'gun_black', SY(rect(-.024, .022, .024, .07), .15, .16), MED)
    g.add('handguard', 'gun_black', SY(rect(-.024, .022, .024, .07), .357, .367), MED)
    uh = [(-.017, .072), (.017, .072), (.017, .084), (.011, .093), (-.011, .093), (-.017, .084)]
    g.add('handguard', 'gun_wood', SY(uh, .19, .355))
    for i in range(3): dk2(g, 'handguard', stad(.24 + i * .035, .082, .014, .005), .0172, mat='gun_wood_d')
    rail(g, 'handguard', .225, .295, .026, face='bottom', w=.019)
    g.mark('m_under', (.26, 0, .026 - .0092))
    g.add('handguard', 'gun_black', S(rect(.24, .036, .3, .06), .003, -.0235), SM)
    g.mark('m_side', (.27, -.025, .048))
    # Lauf, Gasrohr, Korn, Mündungsbremse
    g.add('barrel', 'gun_metal', lathe([(.15, .0095), (.37, .009), (.515, .0085), (.515, .006)], zb, seg=12), MED)
    g.add('barrel', 'gun_metal', lathe([(.15, .0095), (.395, .0095), (.395, .006)], .082, seg=10), SM)
    g.add('barrel', 'gun_metal', S([(.38, .033), (.412, .033), (.412, .045), (.41, .072), (.402, .09), (.38, .09)], .022), MED)
    g.add('barrel', 'gun_steel', CX(.003, .37, .5, .039, seg=8), bev=None)
    g.add('barrel', 'gun_black', S([(.462, .033), (.495, .033), (.495, .066), (.488, .069), (.47, .069), (.462, .063)], .022), MED)
    g.add('barrel', 'gun_black', S([(.505, .043), (.515, .043), (.515, .066), (.505, .066)], .01), SM)
    g.add('barrel', 'gun_black', lathe([(.515, .0105), (.536, .0105), (.545, .008), (.545, .006)], zb, seg=12), MED)
    dk(g, 'barrel', stad(.53, zb + .003, .01, .004), -.0105)
    muzzle_dark(g, .545, zb, .0055)
    g.mark('m_muzzle', (.545, 0, zb))
    # Visier
    g.add('sight', 'gun_black', S([(.15, .07), (.19, .07), (.19, .086), (.16, .092), (.15, .09)], .024), MED)
    g.add('sight', 'gun_metal', S([(.155, .09), (.2, .093), (.2, .097), (.155, .096)], .014), SM)
    g.add('sight', 'gun_black', B(.18, .096, .008, .006, .016), SM)
    for y in (-.008, .008): g.add('sight', 'gun_black', S([(.472, .068), (.486, .068), (.482, .088), (.476, .088)], .003, y), SM)
    g.add('sight', 'gun_metal', CZ(.0018, .068, .085, .479, seg=8), bev=None)
    mag(g, .085, .015, L=.19, d=.046, w=.024, tilt=6, bend=30, top=.02, mat='wpn_bakelite', base='gun_black')
    g.add('mag', 'gun_metal', B(.11, .009, .006, .006, .02), SM)

def falcon(g):
    zb = .058
    ar_core(g, accent='gun_red')
    rail(g, 'receiver', -.072, .125, .084)
    g.mark('m_optic', (.02, 0, .0932))
    bot = grip(g, .006, .014, rake=22, L=.1, wt=.032, wb=.03, w=.028, grooves=1, ribs=7)
    guard(g, .018, .05, .013, -.018, r=.008, th=.005, w=.014)
    trigger(g, .03, .013, L=.019, mat='gun_metal')
    hs = [(-.021, .040), (-.015, .034), (.015, .034), (.021, .040), (.021, .078), (.015, .084), (-.015, .084), (-.021, .078)]
    g.add('handguard', 'gun_black', SY(hs, .132, .43))
    g.add('handguard', 'gun_metal', lathe([(.128, .0185), (.134, .0185), (.134, .012)], zb), SM)
    for row in (.067, .051):
        for i in range(5): dk2(g, 'handguard', stad(.16 + i * .052, row, .024, .0068, 2), .021)
    for i in range(5): g.add('handguard', 'wpn_hole', B(.17 + i * .05, .034, .022, .0012, .007), bev=None)
    rail(g, 'handguard', .134, .428, .084)
    rail(g, 'handguard', .25, .33, .034, face='bottom')
    g.mark('m_under', (.29, 0, .034 - .0092))
    rail(g, 'handguard', .27, .33, .059, y=-.021, face='left', w=.019)
    g.mark('m_side', (.30, -.021 - .0092, .059))
    qd(g, 'handguard', .405, .045, -.021)
    g.add('barrel', 'gun_metal', lathe([(.128, .0095), (.53, .009), (.53, .006)], zb, seg=12), MED)
    flash_hider(g, .53, .56, zb, r=.0112)
    g.mark('m_muzzle', (.56, 0, zb))
    fold_rear(g, -.058, .0932); fold_front(g, .41, .0932)
    buffer_stock(g, zb, -.083, -.26)
    st = [(-.17, .078), (-.298, .084), (-.302, .08), (-.302, -.038), (-.295, -.042), (-.255, -.022), (-.205, .028), (-.17, .040)]
    g.add('stock', 'gun_black', S(st, .032))
    dk2(g, 'stock', [(-.215, .035), (-.27, .035), (-.27, -.008)], .016)
    g.add('stock', 'rubber', S([(-.302, .084), (-.312, .083), (-.312, -.036), (-.302, -.04)], .036), MED)
    for i in range(5): g.add('stock', 'wpn_hole', B(-.3125, .065 - i * .023, .0012, .006, .028), bev=None)
    g.add('stock', 'gun_black', B(-.19, .039, .03, .006, .012), SM)
    qd(g, 'stock', -.28, .06, -.016)
    mag(g, .084, -.010, L=.155, d=.058, w=.019, bend=13, tilt=2, top=.045, mat='gun_tan', base='gun_black')

def sabre(g):
    zb = .06; w = .03; hw = w / 2
    g.add('receiver', 'gun_black', S([(-.11, .025), (.17, .025), (.17, .08), (-.10, .08), (-.11, .073)], w))
    g.add('receiver', 'gun_black', S(band([(-.095, .066), (.16, .066)], .005), w + .0025), SM)
    g.add('receiver', 'gun_black', S(band([(-.095, .036), (.05, .036)], .004), w + .002), SM)
    for x in (-.09, .155): pin(g, 'receiver', x, .05, hw)
    dk(g, 'receiver', rect(-.03, .045, .04, .062), hw)
    g.add('receiver', 'gun_black', lathe([(.165, .011), (.44, .011), (.442, .009)], .085, seg=12), MED)    # Spannrohr
    dk(g, 'receiver', stad(.33, .085, .05, .0045), -.0108)
    g.add('receiver', 'gun_black', CY(.003, -.028, -.009, .31, .087, seg=8), bev=None)
    g.add('receiver', 'gun_black', CY(.0065, -.036, -.027, .31, .087, seg=10), SM)
    g.add('receiver', 'gun_od', S([(-.055, .025), (.055, .025), (.055, .008), (-.035, .008), (-.055, .015)], .026), MED)   # Griffstück
    g.add('receiver', 'gun_black', S([(.056, .026), (.112, .026), (.112, .002), (.106, -.003), (.06, -.003), (.056, .002)], .03), MED)
    g.add('receiver', 'gun_orange', S([(.048, .004), (.054, .004), (.052, -.012), (.047, -.012)], .016), SM)
    g.add('receiver', 'gun_orange', CY(.0055, -.016, -.013, -.02, .017, seg=10), bev=None)
    g.add('receiver', 'gun_orange', S(band([(-.02, .017), (-.034, .022)], .004), .0016, -.0172), bev=None)
    pin(g, 'receiver', -.045, .016, .013); pin(g, 'receiver', .03, .016, .013)
    rail(g, 'receiver', -.075, .13, .08)
    g.mark('m_optic', (.03, 0, .0892))
    bot = grip(g, .005, .009, rake=18, L=.1, wt=.032, wb=.03, w=.029, mat='gun_od', panel='wpn_od_d', grooves=2, ribs=6)
    guard(g, .018, .052, .009, -.019, r=.009, th=.0055, w=.015, mat='gun_od')
    trigger(g, .031, .009, L=.02, mat='gun_black')
    hs = [(-.024, .033), (.024, .033), (.026, .039), (.026, .068), (.02, .074), (-.02, .074), (-.026, .068), (-.026, .039)]
    g.add('handguard', 'gun_od', SY(hs, .17, .4))
    g.add('handguard', 'gun_od', SY([(-.027, .032), (.027, .032), (.027, .075), (-.027, .075)], .395, .405), MED)
    for i in range(6): g.add('handguard', 'wpn_hole', CY(.0042, -.0275, .0275, .2 + i * .028, .056, seg=8), bev=None)
    for i in range(6): dk2(g, 'handguard', stad(.214 + i * .028, .043, .014, .005), .026, mat='wpn_od_d')
    rail(g, 'handguard', .25, .33, .033, face='bottom')
    g.mark('m_under', (.29, 0, .033 - .0092))
    rail(g, 'handguard', .3, .36, .053, y=-.026, face='left', w=.018)
    g.mark('m_side', (.33, -.026 - .0092, .053))
    g.add('barrel', 'gun_metal', lathe([(.17, .0098), (.58, .0094), (.58, .007)], zb, seg=12), MED)
    flash_hider(g, .58, .63, zb, r=.0125)
    g.mark('m_muzzle', (.63, 0, zb))
    g.add('sight', 'gun_black', S([(.43, .05), (.456, .05), (.456, .094), (.43, .094)], .02), MED)
    g.add('sight', 'gun_black', torus(.011, .0022, at=(.447, 0, .104), seg=12, seg2=4, axis='X'), bev=None)
    g.add('sight', 'gun_metal', B(.447, .1, .003, .012, .0025), SM)
    g.add('sight', 'gun_black', B(-.095, .086, .02, .008, .02), MED)
    g.add('sight', 'gun_metal', CY(.0105, -.011, .011, -.095, .097, seg=10), SM)
    for a in range(0, 360, 90):
        g.add('sight', 'wpn_hole', CY(.0024, -.0115, .0115, -.095 + .0068 * cos(rad(a + 20)), .097 + .0068 * sin(rad(a + 20)), seg=6), bev=None)
    st = [(-.11, .078), (-.34, .078), (-.344, .074), (-.344, -.07), (-.336, -.076), (-.25, -.036), (-.15, .01), (-.11, .025)]
    g.add('stock', 'gun_od', S(st, .038))
    dk2(g, 'stock', stad(-.22, .05, .17, .006), .019, mat='wpn_od_d')
    dk2(g, 'stock', stad(-.26, .015, .12, .006), .019, mat='wpn_od_d')
    g.add('stock', 'gun_black', S(rect(-.118, .026, -.108, .079), .033), MED)
    g.add('stock', 'rubber', S([(-.344, .078), (-.354, .077), (-.354, -.07), (-.344, -.075)], .04), MED)
    swivel(g, 'stock', -.31, -.058)
    mag(g, .084, .0, L=.135, d=.054, w=.026, bend=4, tilt=3, top=.025, mat='gun_metal', base='gun_black')

def vanguard(g):
    zb = .065; w = .052; hw = w / 2
    sh = [(.195, .02), (.195, .088), (.19, .093), (-.345, .093), (-.355, .088), (-.355, -.05), (-.345, -.058), (-.29, -.055),
          (-.17, -.02), (-.14, -.002), (-.065, -.002), (-.05, .012), (.0, .018)]
    g.add('receiver', 'gun_tan', S(sh, w), bev=(.004, 2))
    dk2(g, 'receiver', [(-.33, -.035), (-.18, -.006), (-.16, .07), (-.33, .07)], hw, d=.0016, mat='wpn_tan_d')
    dk(g, 'receiver', stad(.09, .078, .16, .005), -hw)
    g.add('receiver', 'gun_black', CY(.0032, -hw - .006, -hw, .16, .078, seg=8), bev=None)
    g.add('receiver', 'gun_black', CY(.0068, -hw - .013, -hw - .005, .16, .078, seg=10), SM)
    dk(g, 'receiver', rect(-.14, .055, -.075, .075), hw)
    for x in (-.3, -.2, -.05, .1, .17): screw(g, 'receiver', x, .085 if x < 0 else .03, hw + .0008, mat='gun_metal')
    g.add('receiver', 'gun_black', S([(-.142, -.002), (-.06, -.002), (-.06, .006), (-.142, .006)], w + .002), SM)
    g.add('receiver', 'gun_black', S([(-.058, .0), (-.05, .0), (-.052, -.012), (-.058, -.012)], .02), SM)
    g.add('receiver', 'rubber', S([(-.348, .093), (-.26, .093), (-.26, .1), (-.268, .106), (-.342, .106), (-.348, .1)], .04), MED)
    g.add('receiver', 'rubber', S([(-.355, .09), (-.363, .09), (-.364, -.054), (-.355, -.056)], w - .004), MED)
    g.add('receiver', 'gun_metal', torus(.007, .0017, at=(-.33, -hw - .003, -.04), seg=10, seg2=4, axis='Y'), bev=None)
    g.add('receiver', 'gun_black', CY(.0055, -hw - .002, -hw + .001, -.24, .045, seg=10), bev=None)
    bot = grip(g, .004, .018, rake=12, L=.093, wt=.033, wb=.031, w=.032, mat='gun_tan', panel='wpn_tan_d', grooves=1, ribs=6)
    g.add('receiver', 'gun_tan', S(band([(.064, .02), (.072, .0), (.07, -.055), (.058, -.072), (.03, -.08), (.0, -.078)], .008), .026), SM)
    trigger(g, .03, .018, L=.02, mat='gun_black')
    g.add('receiver', 'gun_black', CY(.005, -.017, .017, -.01, .03, seg=10), bev=None)
    hg = [(-.024, .022), (.024, .022), (.026, .03), (.026, .093), (-.026, .093), (-.026, .03)]
    g.add('handguard', 'gun_tan', SY(hg, .195, .265))
    for i in range(3): dk2(g, 'handguard', stad(.21 + i * .02, .072, .006, .03), .026)
    rail(g, 'handguard', .205, .26, .022, face='bottom', w=.019)
    g.mark('m_under', (.232, 0, .022 - .0092))
    rail(g, 'handguard', .2, .26, .05, y=-.026, face='left', w=.018)
    g.mark('m_side', (.23, -.026 - .0092, .05))
    rail(g, 'receiver', -.25, .262, .093)
    g.mark('m_optic', (-.02, 0, .1022))
    g.add('barrel', 'gun_metal', lathe([(.265, .0095), (.33, .009), (.33, .006)], zb, seg=12), MED)
    flash_hider(g, .33, .36, zb, r=.011)
    g.mark('m_muzzle', (.36, 0, zb))
    fold_rear(g, -.235, .1022); fold_front(g, .245, .1022)
    mag(g, -.1, -.002, L=.15, d=.058, w=.022, bend=12, top=.04, mat='gun_black', base='gun_tan', window=True)

# ================================================================ SCHROTFLINTEN
def brute(g):
    zb = .045; w = .032; hw = w / 2
    g.add('receiver', 'gun_black', S([(-.08, .012), (.14, .012), (.14, .066), (.13, .072), (-.06, .072), (-.08, .062)], w))
    for z in (.027, .057): g.add('receiver', 'gun_metal', S(rect(-.045, z - .0015, .11, z + .0015), .0014, -hw - .0004), bev=None)
    g.add('receiver', 'gun_metal', S([(.0, .036), (.05, .036), (.056, .042), (.05, .048), (.0, .048), (-.006, .042)], .0014, -hw - .0004), bev=None)
    for x in (-.035, .1): pin(g, 'receiver', x, .02, hw + .001)
    dk(g, 'receiver', rect(-.01, .035, .07, .06), hw)
    g.add('receiver', 'wpn_hole', B(.08, .012, .07, .0012, .022), bev=None)
    g.add('receiver', 'gun_metal', S([(.06, .012), (.075, .012), (.072, .0), (.064, .0)], .004, -.006), SM)
    g.add('receiver', 'gun_metal', CY(.0035, -.011, .011, .012, .008, seg=8), bev=None)
    g.add('receiver', 'gun_red', CY(.0036, -.0115, -.008, .012, .008, seg=8), bev=None)
    rail(g, 'receiver', -.05, .12, .072)
    g.mark('m_optic', (.035, 0, .0812))
    guard(g, .012, .072, .012, -.018, r=.012, th=.005, w=.013)
    trigger(g, .032, .012, L=.02, mat='gun_steel')
    g.add('barrel', 'gun_metal', lathe([(.14, .014), (.152, .014), (.155, .0115), (.66, .011), (.66, .0085)], zb, seg=12), MED)
    muzzle_dark(g, .66, zb, .0085)
    g.add('barrel', 'brass', CZ(.0022, zb + .01, zb + .015, .654, seg=8), bev=None)
    g.add('barrel', 'gun_metal', CX(.0105, .14, .6, .019, seg=12), MED)
    g.add('barrel', 'gun_black', lathe([(.6, .0115), (.632, .0115), (.634, .009)], .019, seg=12), MED)
    for i in range(4): g.add('barrel', 'wpn_hole', lathe([(.606 + i * .006, .0117), (.608 + i * .006, .0117)], .019, seg=12), bev=None)
    g.add('barrel', 'gun_metal', torus(.007, .0017, at=(.625, 0, .002), seg=10, seg2=4, axis='Y'), bev=None)
    g.add('barrel', 'gun_black', S([(.583, .007), (.6, .007), (.6, .056), (.583, .056)], .026), MED)
    g.add('handguard', 'gun_metal', B(.18, .022, .08, .006, .036), SM)
    fe = [(.22, .006), (.40, .006), (.405, .012), (.405, .034), (.40, .04), (.22, .04), (.215, .034), (.215, .012)]
    g.add('handguard', 'gun_wood', S(fe, .044))
    for i in range(9): g.add('handguard', 'gun_wood_d', SY(rect(-.0225, .009, .0225, .037), .232 + i * .018, .2365 + i * .018), bev=None)
    g.mark('m_side', (.31, -.0235, .023))
    st = [(-.08, .06), (-.11, .05), (-.322, .042), (-.326, .037), (-.326, -.103), (-.32, -.108), (-.11, -.026), (-.072, -.03),
          (-.06, -.088), (-.034, -.093), (-.022, -.087), (.012, .006), (.016, .012), (-.08, .012)]
    g.add('stock', 'gun_wood', S(st, .038))
    for sy in (-1, 1):
        g.add('stock', 'gun_wood_d', S([(-.004, -.01), (-.02, -.074), (-.045, -.072), (-.05, -.035), (-.04, -.01)], .002, sy * .019), SM)
    g.add('stock', 'gun_black', S([(-.061, -.09), (-.033, -.095), (-.032, -.1), (-.06, -.096)], .03), SM)
    g.add('stock', 'gun_black', S([(-.326, .041), (-.33, .041), (-.33, -.106), (-.326, -.108)], .04), SM)
    g.add('stock', 'rubber', S([(-.33, .042), (-.345, .04), (-.346, -.104), (-.33, -.108)], .042), MED)
    for x in (-.26,): swivel(g, 'stock', x, -.08)
    screw(g, 'stock', -.07, .04, .019, mat='gun_steel')

def coach(g):
    zb = .04; w = .05; hw = w / 2
    ac = [(.025, .0), (.13, .0), (.137, .008), (.137, .054), (.13, .058), (.03, .058), (.025, .052)]
    g.add('receiver', 'gun_steel', S(ac, w))
    for sy in (-1, 1):
        g.add('receiver', 'wpn_steel_d', S(stad(.08, .028, .085, .036, 4), .0012, sy * (hw + .0002)), bev=None)
        g.add('receiver', 'gun_steel', S(stad(.08, .028, .075, .028, 4), .0014, sy * (hw + .0006)), SM)
        for i in range(5):
            a = rad(i * 72); g.add('receiver', 'wpn_steel_d', CY(.0022, min(sy * hw, sy * (hw + .002)), max(sy * hw, sy * (hw + .002)), .08 + .022 * cos(a), .028 + .008 * sin(a), seg=6), bev=None)
    g.add('receiver', 'gun_steel', CY(.012, -hw + .002, hw - .002, .13, .014, seg=12), MED)
    for sy in (-1, 1):
        g.add('receiver', 'gun_metal', S([(.036, .036), (.022, .036), (.017, .05), (.008, .061), (-.003, .066), (-.004, .072), (.006, .074),
                                          (.018, .068), (.03, .057), (.04, .047)], .008, sy * .016), SM)
        for i in range(3): g.add('receiver', 'wpn_hole', B(-.0005 + i * .0035, .0705 - i * .0015, .0012, .005, .0085, y=sy * .016), bev=None)
        g.add('receiver', 'gun_steel', CY(.0035, min(sy * .019, sy * .026), max(sy * .019, sy * .026), .03, .045, seg=8), bev=None)
    g.add('receiver', 'gun_steel', S([(.03, .058), (.07, .058), (.068, .063), (.034, .063)], .016), SM)
    g.add('receiver', 'gun_steel', S(band([(.04, .063), (.022, .066), (.012, .064)], .005), .008, .008), SM)
    g.add('receiver', 'gun_steel', S([(.025, .052), (-.015, .046), (-.015, .052), (.025, .058)], .012), SM)
    for x, y in ((.058, -.005), (.07, .005)):
        g.add('receiver', 'gun_steel', S(band([(x, .002), (x - .002, -.008), (x + .002, -.015)], .004), .006, y), SM)
    g.add('receiver', 'gun_steel', S(band([(.03, .0), (.035, -.02), (.09, -.022), (.105, -.008), (.11, .0)], .004), .012), SM)
    for sy in (-1, 1):
        g.add('barrel', 'gun_metal', lathe([(.137, .0115), (.69, .0098), (.69, .007)], zb, y=sy * .0112, seg=12), MED)
        g.add('barrel', 'wpn_hole', CX(.0074, .6895, .6906, zb, y=sy * .0112, seg=10), bev=None)
    g.add('barrel', 'gun_metal', SY([(-.007, .048), (.007, .048), (.004, .0535), (-.004, .0535)], .137, .69), SM)
    g.add('barrel', 'gun_metal', SY([(-.006, .029), (.006, .029), (.006, .036), (-.006, .036)], .137, .69), bev=None)
    g.add('barrel', 'brass', CZ(.002, .053, .0575, .683, seg=8), bev=None)
    fe = [(.14, .006), (.33, .016), (.345, .024), (.345, .031), (.14, .031)]
    g.add('handguard', 'gun_wood', S(fe, .04))
    for sy in (-1, 1): g.add('handguard', 'gun_wood_d', S(rect(.2, .012, .3, .027), .0016, sy * .0205), SM)
    g.add('handguard', 'gun_steel', S(rect(.33, .006, .342, .018), .012), SM)
    st = [(.025, .05), (.0, .046), (-.04, .042), (-.25, .03), (-.255, .026), (-.255, -.10), (-.248, -.106), (-.06, -.012), (-.01, -.01), (.025, .0)]
    g.add('stock', 'gun_wood', S(st, .036))
    for sy in (-1, 1): g.add('stock', 'gun_wood_d', S([(.018, .004), (-.03, -.004), (-.035, .036), (.018, .044)], .0016, sy * .018), SM)
    g.add('stock', 'gun_wood_d', S([(-.255, .03), (-.265, .03), (-.265, -.1), (-.255, -.106)], .038), MED)
    swivel(g, 'stock', -.2, -.077)

def riot(g):
    zb = .055; w = .038; hw = w / 2
    g.add('receiver', 'gun_black', S([(-.10, .02), (.17, .02), (.175, .03), (.175, .085), (-.095, .085), (-.10, .08)], w))
    for z in (.06, .04): g.add('receiver', 'gun_black', S(band([(-.085, z), (.04, z)], .004), w + .0025), SM)
    dk(g, 'receiver', rect(.0, .055, .07, .077), hw)
    dk(g, 'receiver', stad(.12, .07, .07, .0055), -hw)
    g.add('receiver', 'gun_red', CY(.0065, -hw - .012, -hw - .003, .15, .07, seg=10), SM)
    g.add('receiver', 'gun_black', CY(.003, -hw - .004, -hw, .15, .07, seg=8), bev=None)
    for x in (-.08, .02, .16): pin(g, 'receiver', x, .03, hw)
    g.add('receiver', 'gun_black', S([(.048, .021), (.142, .021), (.142, .0), (.136, -.004), (.054, -.004), (.048, .0)], .048), MED)
    g.add('receiver', 'gun_red', S([(.04, .004), (.047, .004), (.045, -.012), (.04, -.012)], .018), SM)
    rail(g, 'receiver', -.09, .172, .085)
    g.mark('m_optic', (.04, 0, .0942))
    g.add('receiver', 'gun_red', CY(.0055, -.016, -.013, -.012, .028, seg=10), bev=None)
    g.add('receiver', 'gun_red', S(band([(-.012, .028), (-.027, .032)], .004), .0016, -.0172), bev=None)
    bot = grip(g, .004, .02, rake=16, L=.1, wt=.034, wb=.032, w=.032, grooves=2, ribs=7)
    guard(g, .016, .045, .02, -.016, r=.009, th=.006, w=.016)
    trigger(g, .03, .02, L=.02, mat='gun_red')
    hs = [(-.024, .03), (.024, .03), (.028, .04), (.028, .072), (.022, .085), (-.022, .085), (-.028, .072), (-.028, .04)]
    g.add('handguard', 'gun_black', SY(hs, .175, .41))
    for sy in (-1, 1): g.add('handguard', 'gun_red', S(band([(.19, .036), (.395, .036)], .005), .0014, sy * .0283), bev=None)
    for i in range(7): dk2(g, 'handguard', [(.19 + i * .03, .05), (.205 + i * .03, .05), (.214 + i * .03, .068), (.199 + i * .03, .068)], .028)
    rail(g, 'handguard', .176, .405, .085)
    rail(g, 'handguard', .26, .34, .03, face='bottom')
    g.mark('m_under', (.3, 0, .03 - .0092))
    rail(g, 'handguard', .28, .34, .055, y=-.028, face='left', w=.019)
    g.mark('m_side', (.31, -.028 - .0092, .055))
    g.add('barrel', 'gun_metal', lathe([(.405, .0125), (.52, .0122), (.52, .009)], zb, seg=12), MED)
    g.add('barrel', 'gun_black', lathe([(.52, .016), (.574, .016), (.574, .011), (.57, 0.0)], zb, seg=12), MED)
    for i in range(3): facets(g, 'barrel', .528 + i * .013, .536 + i * .013, zb, .016, [180, 0, 90], lz=.008)
    for a in (180, 90, 0, 270):
        bm = B(.578, zb, .008, .006, .006, y=-.0125); tf(bm, rx=a - 180, piv=(0, 0, zb)); g.add('barrel', 'gun_black', bm, SM)
    g.mark('m_muzzle', (.582, 0, zb))
    fold_rear(g, -.075, .0942); fold_front(g, .39, .0942)
    g.add('stock', 'gun_black', S(rect(-.118, .022, -.1, .082), .034), MED)
    g.add('stock', 'gun_black', S(band([(-.11, .078), (-.37, .08)], .016), .028), SM)
    g.add('stock', 'gun_black', S(band([(-.11, .03), (-.37, -.058)], .016), .028), SM)
    g.add('stock', 'gun_black', S(band([(-.25, .078), (-.25, -.015)], .012), .024), SM)
    g.add('stock', 'gun_black', S(rect(-.375, -.07, -.362, .09), .034), MED)
    g.add('stock', 'rubber', S([(-.375, .092), (-.385, .09), (-.386, -.068), (-.375, -.072)], .038), MED)
    g.add('stock', 'rubber', S(rect(-.33, .084, -.17, .091), .024), SM)
    qd(g, 'stock', -.36, .05, -.017)
    mag(g, .095, -.004, L=.15, d=.085, w=.042, bend=6, tilt=3, top=.02, base='gun_red')

# ================================================================ PRÄZISION
def longshot(g):
    zb = .05
    st = [(.33, .040), (.33, .022), (.30, .012), (.12, .008), (.09, .004), (.012, .004), (-.01, -.07), (-.035, -.075), (-.05, -.06),
          (-.09, -.03), (-.20, -.06), (-.37, -.112), (-.375, -.107), (-.375, .072), (-.36, .078), (-.23, .078), (-.12, .066),
          (-.08, .050), (-.07, .034), (.12, .034)]
    g.add('stock', 'gun_tan', S(st, .04), bev=(.004, 2))
    for sy in (-1, 1):
        g.add('stock', 'wpn_tan_d', S([(-.004, -.008), (-.024, -.062), (-.048, -.054), (-.04, -.006)], .0016, sy * .0202), SM)
        g.add('stock', 'wpn_tan_d', S(rect(.16, .016, .3, .03), .0016, sy * .0202), SM)
    g.add('stock', 'gun_black', S([(-.375, .074), (-.38, .074), (-.38, -.11), (-.375, -.112)], .042), SM)
    g.add('stock', 'rubber', S([(-.38, .076), (-.394, .073), (-.395, -.108), (-.38, -.113)], .042), MED)
    swivel(g, 'stock', -.3, -.088); swivel(g, 'stock', .29, .013)
    g.add('stock', 'gun_black', S([(-.24, .078), (-.13, .068), (-.13, .072), (-.24, .082)], .03), SM)
    rail(g, 'stock', .2, .27, .01, face='bottom', w=.019)
    g.mark('m_under', (.235, 0, .01 - .0092))
    g.add('receiver', 'gun_metal', lathe([(-.075, .015), (-.07, .0165), (.115, .0165), (.12, .0145)], zb, seg=14), MED)
    dk(g, 'receiver', rect(-.02, .042, .05, .06), .0166)
    g.add('receiver', 'gun_black', lathe([(-.108, .006), (-.104, .011), (-.075, .013), (-.075, .009)], zb, seg=12), MED)
    g.add('receiver', 'gun_metal', CY(.0035, .012, .042, -.045, zb, seg=8), bev=None)
    bm = CY(.0035, .0, .02, 0, 0, seg=8); tf(bm, rx=-40, at=(-.045, .042, zb)); g.add('receiver', 'gun_metal', bm, bev=None)
    g.add('receiver', 'gun_black', CY(.0085, .048, .064, -.045, zb - .016, seg=12), MED)
    g.add('receiver', 'gun_black', B(.025, .064, .16, .006, .016), MED)
    rail(g, 'receiver', -.065, .112, .066)
    g.mark('m_optic', (.02, 0, .0752))
    for x in (-.06, .1): screw(g, 'receiver', x, .042, .0168)
    g.add('receiver', 'gun_black', S(rect(.0, .001, .095, .006), .026), SM)
    for x in (.006, .088): g.add('receiver', 'gun_steel', CZ(.003, -.0005, .0012, x, seg=8), bev=None)
    guard(g, .012, .072, .004, -.022, r=.011, th=.005, w=.013)
    trigger(g, .032, .004, L=.018, mat='gun_steel')
    g.add('receiver', 'gun_orange', S([(-.075, .043), (-.065, .043), (-.067, .048), (-.075, .048)], .005, .017), SM)
    g.add('barrel', 'gun_metal', lathe([(.12, .014), (.2, .0135), (.215, .0115), (.62, .0108), (.66, .0098), (.66, .007)], zb, seg=12), MED)
    facets(g, 'barrel', .24, .58, zb, .0108, [0, 60, 120, 180, 240, 300], lz=.0036)
    g.add('barrel', 'gun_black', lathe([(.66, .0102), (.698, .0102), (.7, .008), (.7, .005)], zb, seg=12), MED)
    for i in range(4): g.add('barrel', 'wpn_hole', lathe([(.666 + i * .007, .0104), (.668 + i * .007, .0104)], zb, seg=12), bev=None)
    muzzle_dark(g, .7, zb, .0045)
    g.mark('m_muzzle', (.7, 0, zb))
    mag(g, .052, .004, L=.022, d=.042, w=.024, top=.03, base='gun_orange', ribs=False, basez=.007)

def marksman(g):
    zb = .062; k = 1.07
    ar_core(g, k=k, wl=.024, wu=.028, accent='gun_orange')
    rail(g, 'receiver', -.077, .136, .084 * k)
    g.mark('m_optic', (.03, 0, .084 * k + .0092))
    bot = grip(g, .006, .014, rake=16, L=.1, wt=.033, wb=.031, w=.029, mat='gun_od', panel='wpn_od_d', grooves=2, ribs=6)
    guard(g, .018, .054, .013, -.019, r=.009, th=.005, w=.015)
    trigger(g, .031, .013, L=.019, mat='gun_metal')
    hs = [(-.023, .038), (-.019, .034), (.019, .034), (.023, .038), (.023, .085), (.019, .0899), (-.019, .0899), (-.023, .085)]
    g.add('handguard', 'gun_od', SY(hs, .14, .53))
    g.add('handguard', 'gun_metal', lathe([(.137, .02), (.143, .02), (.143, .014)], zb), SM)
    for i in range(5):
        dk2(g, 'handguard', stad(.18 + i * .07, .062, .048, .01, 2), .023)
    rail(g, 'handguard', .145, .528, .09)
    rail(g, 'handguard', .3, .4, .034, face='bottom')
    g.mark('m_under', (.35, 0, .034 - .0092))
    rail(g, 'handguard', .41, .47, .062, y=-.023, face='left', w=.019)
    g.mark('m_side', (.44, -.023 - .0092, .062))
    qd(g, 'handguard', .5, .05, -.023)
    g.add('barrel', 'gun_metal', lathe([(.14, .011), (.70, .011), (.70, .007)], zb, seg=12), MED)
    br = [(-.012, zb - .015), (.012, zb - .015), (.015, zb - .012), (.015, zb + .012), (.012, zb + .015), (-.012, zb + .015), (-.015, zb + .012), (-.015, zb - .012)]
    g.add('barrel', 'gun_black', SY(br, .70, .745))
    for i in range(3): dk2(g, 'barrel', stad(.71 + i * .012, zb, .006, .022, 2), .015)
    g.add('barrel', 'wpn_hole', CX(.006, .7445, .7455, zb, seg=10), bev=None)
    g.mark('m_muzzle', (.745, 0, zb))
    fold_rear(g, -.06, .084 * k + .0092); fold_front(g, .5, .0992)
    st = [(-.088, .088), (-.28, .088), (-.285, .083), (-.285, -.06), (-.278, -.066), (-.25, -.066), (-.235, -.04), (-.23, -.005),
          (-.19, .02), (-.12, .03), (-.088, .036)]
    g.add('stock', 'gun_od', S(st, .036))
    dk2(g, 'stock', [(-.12, .045), (-.2, .045), (-.2, .074), (-.12, .074)], .018, mat='wpn_od_d')
    g.add('stock', 'gun_black', S([(-.22, .088), (-.12, .088), (-.12, .098), (-.135, .104), (-.215, .104), (-.22, .1)], .03), SM)
    for x in (-.2, -.14): g.add('stock', 'gun_metal', CZ(.003, .084, .09, x, seg=8), bev=None)
    g.add('stock', 'gun_orange', CY(.006, -.03, -.018, -.17, .094, seg=10), SM)
    g.add('stock', 'gun_black', S(rect(-.293, -.062, -.285, .086), .036), MED)
    g.add('stock', 'rubber', S([(-.293, .084), (-.302, .082), (-.302, -.058), (-.293, -.062)], .036), MED)
    g.add('stock', 'gun_black', CZ(.008, -.09, -.066, -.265, seg=10), SM)
    for i in range(2): g.add('stock', 'wpn_hole', CZ(.0083, -.082 + i * .006, -.0805 + i * .006, -.265, seg=10), bev=None)
    qd(g, 'stock', -.26, .06, -.018)
    mag(g, .09, -.011, L=.12, d=.07, w=.021, bend=4, top=.045, base='gun_orange')

def reaper(g):
    zb = .07; w = .056; hw = w / 2
    g.add('receiver', 'gun_black', S([(-.13, .035), (.22, .035), (.225, .045), (.225, .11), (-.125, .11), (-.13, .103)], w), bev=(.004, 2))
    for i in range(3): dk2(g, 'receiver', stad(-.07 + i * .1, .09, .07, .012, 3), hw)
    g.add('receiver', 'gun_black', S(band([(-.12, .07), (.21, .07)], .006), w + .003), SM)
    for x in (-.115, .21): pin(g, 'receiver', x, .052, hw, r=.003)
    g.add('receiver', 'wpn_gm', S([(-.09, .036), (.16, .036), (.16, .015), (.154, .01), (.06, .01), (.055, .016), (.03, .016), (-.06, .017), (-.09, .025)], .044), MED)
    g.add('receiver', 'gun_black', CY(.0045, .028, .05, -.06, .085, seg=8), bev=None)
    g.add('receiver', 'gun_black', CY(.009, .046, .062, -.06, .085, seg=12), MED)
    g.add('receiver', 'gun_tan', CY(.006, -.028, -.024, -.03, .028, seg=10), bev=None)
    rail(g, 'receiver', -.12, .22, .11)
    g.mark('m_optic', (.05, 0, .1192))
    bot = grip(g, .005, .016, rake=18, L=.1, wt=.034, wb=.032, w=.032, mat='gun_black', panel='gun_tan', grooves=2, ribs=0)
    guard(g, .017, .054, .015, -.02, r=.01, th=.006, w=.016)
    trigger(g, .032, .015, L=.02, mat='gun_metal')
    hs = [(-.028, .04), (.028, .04), (.03, .045), (.03, .098), (.026, .102), (-.026, .102), (-.03, .098), (-.03, .045)]
    g.add('handguard', 'gun_black', SY(hs, .225, .5))
    for row in (.06, .084):
        for i in range(7): g.add('handguard', 'wpn_hole', CY(.0055, -.0305, .0305, .25 + i * .035 + (.0175 if row > .07 else 0), row, seg=8), bev=None)
    rail(g, 'handguard', .225, .495, .102)
    g.add('barrel', 'gun_metal', lathe([(.5, .018), (.76, .016), (.76, .012)], zb, seg=12), MED)
    facets(g, 'barrel', .52, .74, zb, .0165, [0, 60, 120, 180, 240, 300], lz=.005)
    br = [(-.035, zb - .02), (.035, zb - .02), (.038, zb - .015), (.038, zb + .015), (.035, zb + .02), (-.035, zb + .02), (-.038, zb + .015), (-.038, zb - .015)]
    g.add('barrel', 'wpn_steel_d', SY(br, .76, .83), bev=(.004, 2))
    for i in range(3): dk2(g, 'barrel', rect(.768 + i * .02, zb - .013, .782 + i * .02, zb + .013), .038, d=.0014)
    g.add('barrel', 'wpn_hole', CX(.008, .8295, .8306, zb, seg=10), bev=None)
    g.mark('m_muzzle', (.83, 0, zb))
    g.add('extra', 'gun_black', S(rect(.46, .03, .49, .04), .05), MED)
    for sy in (-1, 1):
        g.add('extra', 'gun_black', CX(.0065, .29, .47, .028, y=sy * .018, seg=10), SM)
        g.add('extra', 'rubber', B(.285, .028, .018, .02, .014, y=sy * .018), MED)
    fold_rear(g, -.1, .1192); fold_front(g, .47, .1112)
    st = [(-.13, .105), (-.255, .105), (-.26, .1), (-.26, -.078), (-.252, -.084), (-.225, -.084), (-.215, -.035), (-.18, -.012), (-.14, .02), (-.13, .035)]
    g.add('stock', 'gun_black', S(st, .05), bev=(.004, 2))
    dk2(g, 'stock', [(-.16, .045), (-.215, .045), (-.215, .09), (-.17, .09)], .025, mat='wpn_gm')
    dk2(g, 'stock', [(-.22, -.02), (-.245, -.02), (-.245, .03)], .025, mat='wpn_gm')
    g.add('stock', 'gun_tan', S([(-.25, .105), (-.15, .105), (-.15, .116), (-.16, .124), (-.245, .124), (-.25, .119)], .044), MED)
    g.add('stock', 'gun_tan', S([(-.26, .104), (-.274, .1), (-.275, -.08), (-.26, -.086)], .054), MED)
    g.add('stock', 'gun_black', CZ(.007, -.11, -.084, -.238, seg=10), MED)
    g.add('stock', 'rubber', CZ(.011, -.118, -.106, -.238, seg=12), MED)
    mag(g, .107, .01, L=.12, d=.094, w=.04, top=.02, base='gun_tan')

# ================================================================ SCHWER
def anvil(g):
    zb = .065; w = .05; hw = w / 2
    g.add('receiver', 'gun_black', S([(-.12, .025), (.2, .025), (.205, .035), (.205, .10), (-.115, .10), (-.12, .095)], w), bev=(.004, 2))
    for i in range(6):
        for z in (.033, .092): g.add('receiver', 'gun_metal', CY(.0022, -hw - .0012, hw + .0012, -.1 + i * .055, z, seg=6), bev=None)
    g.add('receiver', 'wpn_hole', S(rect(.05, .074, .115, .096), .002, -hw - .0002), bev=None)
    g.add('receiver', 'gun_metal', S([(.048, .06), (.117, .06), (.117, .074), (.048, .074)], .012, -hw - .004), SM)
    dk(g, 'receiver', rect(.0, .045, .07, .066), hw)
    g.add('receiver', 'gun_black', S([(-.05, .10), (.17, .10), (.175, .105), (.175, .122), (-.045, .122), (-.05, .115)], .046))
    g.add('receiver', 'gun_orange', B(-.054, .112, .006, .014, .028), SM)
    rail(g, 'receiver', -.04, .168, .122)
    g.mark('m_optic', (.06, 0, .1312))
    g.add('receiver', 'gun_black', CY(.006, -hw - .012, -hw, .14, .045, seg=10), SM)
    bot = grip(g, .005, .025, rake=18, L=.1, wt=.034, wb=.032, w=.032, grooves=2, ribs=7)
    guard(g, .017, .06, .025, -.016, r=.012, th=.006, w=.017)
    trigger(g, .033, .025, L=.022, mat='gun_metal')
    sh = [(-.02, .075), (.02, .075), (.022, .09), (.012, .098), (-.012, .098), (-.022, .09)]
    g.add('handguard', 'gun_black', SY(sh, .205, .44))
    for i in range(7): dk(g, 'handguard', stad(.225 + i * .03, .089, .016, .006), -.0205)
    lh = [(-.026, .02), (.026, .02), (.028, .03), (.028, .058), (-.028, .058), (-.028, .03)]
    g.add('handguard', 'gun_black', SY(lh, .205, .43))
    for i in range(8): g.add('handguard', 'gun_black', B(.23 + i * .025, .02, .006, .004, .05), SM)
    rail(g, 'handguard', .3, .36, .04, y=-.028, face='left', w=.018)
    g.mark('m_side', (.33, -.028 - .0092, .04))
    g.add('barrel', 'gun_metal', lathe([(.205, .0135), (.73, .0125), (.73, .009)], zb, seg=12), MED)
    g.add('barrel', 'gun_metal', CX(.008, .43, .48, .045, seg=10), MED)
    g.add('barrel', 'gun_black', S([(.46, .032), (.495, .032), (.495, .078), (.46, .078)], .03), MED)
    flash_hider(g, .73, .78, zb, r=.0135)
    g.mark('m_muzzle', (.78, 0, zb))
    g.add('sight', 'gun_black', S([(.69, .075), (.712, .075), (.708, .1), (.694, .1)], .006), SM)
    g.add('sight', 'gun_black', SY([(-.016, .052), (.016, .052), (.016, .078), (-.016, .078)], .69, .712), MED)
    g.add('extra', 'gun_black', SY([(-.016, .056), (.016, .056), (.016, .08), (-.016, .08)], .28, .31), MED)
    g.add('extra', 'gun_black', S(band([(.27, .08), (.285, .118), (.345, .124), (.37, .1)], .011), .022), SM)
    g.add('extra', 'rubber', S(band([(.29, .123), (.34, .128)], .008), .026), SM)
    g.add('extra', 'gun_black', CZ(.008, .022, .034, .49, seg=10), SM)
    for sy in (-1, 1):
        g.add('extra', 'gun_black', CX(.006, .49, .69, .03, y=sy * .016, seg=10), SM)
        g.add('extra', 'rubber', B(.695, .03, .014, .016, .012, y=sy * .016), MED)
    g.add('stock', 'gun_black', S(rect(-.137, .03, -.118, .095), .04), MED)
    g.add('stock', 'gun_black', S(band([(-.135, .088), (-.26, .086)], .014), .026), SM)
    g.add('stock', 'gun_black', S(band([(-.135, .036), (-.26, -.03)], .016), .03), SM)
    g.add('stock', 'gun_black', S(band([(-.2, .085), (-.2, .002)], .01), .022), SM)
    g.add('stock', 'gun_black', S(rect(-.268, -.055, -.256, .1), .04), MED)
    g.add('stock', 'rubber', S([(-.268, .1), (-.276, .098), (-.276, -.052), (-.268, -.056)], .042), MED)
    g.add('stock', 'rubber', S(rect(-.25, .091, -.16, .098), .026), SM)
    # Gurtkasten (Teil mag) mit Gurt
    xm, zm = .1, .025
    g.mmag = (xm, 0, zm); g.mark('m_mag', (xm, 0, zm))
    bx = [(-.068, -.004), (.068, -.004), (.072, -.012), (.072, -.16), (.065, -.167), (-.065, -.167), (-.072, -.16), (-.072, -.012)]
    pcs = [('gun_od', S(bx, .09, -.008), (.004, 2)),
           ('wpn_od_d', S(rect(-.074, -.03, .074, -.024), .093, -.008), SM),
           ('wpn_od_d', S(rect(-.074, -.15, .074, -.144), .093, -.008), SM),
           ('stencil', S(rect(-.045, -.08, .045, -.06), .0012, -.0535), None),
           ('gun_metal', B(.0, -.04, .02, .012, .006, y=-.055), SM),
           ('rubber', S(band([(-.04, -.05), (-.03, -.04), (.03, -.04), (.04, -.05)], .008), .006, -.058), SM)]
    for i in range(6):
        zz = .005 + i * .011
        pcs.append(('brass', CX(.0045, -.03, .02, zz, y=-.034, seg=8), None))
        pcs.append(('gun_metal', lathe([(.02, .0045), (.028, .0035), (.034, 0.0)], zz, y=-.034, seg=8), None))
        pcs.append(('gun_metal', B(-.005, zz, .03, .003, .012, y=-.033), None))
    for m, bm, bv in pcs: tf(bm, at=(xm, 0, zm)); g.add('mag', m, bm, bv)

def thumper(g):
    za = .028; zb = .06
    g.add('receiver', 'gun_od', S([(-.07, .012), (.04, .012), (.056, -.025), (.056, .095), (-.06, .095), (-.07, .085)], .05), bev=(.004, 2))
    dk2(g, 'receiver', [(-.055, .03), (.03, .03), (.04, .08), (-.055, .08)], .025, d=.0016, mat='wpn_od_d')
    for x, z in ((-.045, .04), (.025, .04), (-.045, .075), (.03, .075)): screw(g, 'receiver', x, z, .026, mat='gun_metal')
    g.add('receiver', 'gun_od', S(rect(.04, .086, .215, .1), .03))
    g.add('receiver', 'gun_od', SY([(-.03, za - .05), (.03, za - .05), (.052, za - .02), (.052, za + .02), (.03, za + .062), (-.03, za + .062), (-.052, za + .02), (-.052, za - .02)], .19, .212), bev=(.004, 2))
    g.add('receiver', 'gun_metal', lathe([(.212, .009), (.22, .009), (.222, .006)], za, seg=10), SM)
    rail(g, 'receiver', -.058, .21, .1)
    g.mark('m_optic', (.08, 0, .1092))
    g.add('receiver', 'gun_orange', CY(.006, -.03, -.025, -.01, .03, seg=10), bev=None)
    grip(g, .005, .012, rake=15, L=.098, wt=.034, wb=.032, w=.032, mat='gun_od', panel='wpn_od_d', grooves=2, ribs=6)
    guard(g, .017, .052, .012, -.02, r=.01, th=.0055, w=.016, mat='gun_od')
    trigger(g, .031, .012, L=.02, mat='gun_black')
    # Trommel
    g.add('extra', 'gun_black', lathe([(.057, .042), (.059, .049), (.062, .051), (.184, .051), (.187, .049), (.189, .042), (.189, .01)], za, seg=18), MED, ang=25)
    for a in range(0, 360, 60):
        bm = S(stad(.123, za, .1, .012, 3), .0014, -.051 * cos(pi / 18)); tf(bm, rx=a + 30, piv=(0, 0, za)); g.add('extra', 'wpn_steel_d', bm, bev=None)
        g.add('extra', 'wpn_hole', CX(.014, .1885, .1895, za + .03 * sin(rad(a + 90)), y=.03 * cos(rad(a + 90)), seg=12), bev=None)
    g.add('extra', 'gun_metal', CX(.008, .045, .2, za, seg=10), SM)
    # Lauf, Vordergriff
    g.add('barrel', 'gun_od', lathe([(.212, .03), (.232, .03), (.234, .027), (.418, .027), (.42, .03), (.44, .03), (.44, .022), (.43, .0)], zb, seg=16), MED, ang=30)
    g.add('barrel', 'wpn_hole', CX(.021, .4395, .4405, zb, seg=14), bev=None)
    for i in range(6): g.add('barrel', 'wpn_od_d', lathe([(.25 + i * .02, .0275), (.256 + i * .02, .0275)], zb, seg=16), bev=None)
    g.add('handguard', 'gun_od', SY([(-.03, .028), (.03, .028), (.033, .04), (.033, .065), (-.033, .065), (-.033, .04)], .315, .352), MED)
    g.add('handguard', 'gun_orange', S([(.318, .03), (.348, .03), (.352, -.058), (.346, -.066), (.32, -.066), (.315, -.058)], .03))
    for i in range(4): g.add('handguard', 'gun_black', B(.3165, -.01 - i * .012, .004, .004, .026), bev=None)
    g.add('sight', 'gun_od', S([(.41, .087), (.43, .087), (.426, .104), (.414, .104)], .006), SM)
    g.add('sight', 'gun_od', SY([(-.012, .085), (.012, .085), (.012, .09), (-.012, .09)], .405, .435), SM)
    g.add('sight', 'gun_black', S([(-.04, .11), (.0, .11), (-.004, .118), (-.036, .118)], .02), SM)
    g.add('sight', 'gun_black', S([(.0, .04), (.03, .04), (.03, .07), (.024, .075), (.0, .07)], .004, -.03), SM)
    g.add('sight', 'gun_orange', B(.026, .07, .004, .004, .004, y=-.0335), bev=None)
    # Schaft
    g.add('stock', 'gun_black', lathe([(-.07, .014), (-.205, .014), (-.207, .01)], .07, seg=12), MED)
    st = [(-.17, .085), (-.268, .088), (-.272, .084), (-.272, -.03), (-.265, -.034), (-.235, -.02), (-.19, .04), (-.17, .05)]
    g.add('stock', 'gun_od', S(st, .034))
    dk2(g, 'stock', [(-.205, .035), (-.255, .035), (-.255, -.005)], .017, mat='wpn_od_d')
    g.add('stock', 'rubber', S([(-.272, .088), (-.282, .087), (-.282, -.028), (-.272, -.032)], .036), MED)
    qd(g, 'stock', -.25, .065, -.017)

BUILD = dict(vexp9=vexp9, duke45=duke45, hammer357=hammer357, viper=viper, hornet=hornet, stinger=stinger, ratchet=ratchet,
             kestrel=kestrel, falcon=falcon, sabre=sabre, vanguard=vanguard, brute=brute, coach=coach, riot=riot,
             longshot=longshot, marksman=marksman, reaper=reaper, anvil=anvil, thumper=thumper)

# ---------------------------------------------------------------- Aufbau
clear_scene()
COLX = {'pistol': 0.0, 'smg': 1.6, 'rifle': 3.4, 'shotgun': 5.4, 'precision': 7.6, 'heavy': 10.0}
DZ = {'pistol': .26, 'smg': .36, 'rifle': .4, 'shotgun': .36, 'precision': .42, 'heavy': .48}
roots, guns = [], {}
for cls in CLASSES:
    ids = [i for i in W if W[i]['cls'] == cls]
    for j, wid in enumerate(ids):
        g = Gun(wid, (COLX[cls], 0, .4 + j * DZ[cls]))
        BUILD[wid](g); g.objs = g.build(); roots.append(g.root); guns[wid] = g
bpy.context.view_layer.update()

# ---------------------------------------------------------------- Prüfung
def tris_of(o): return sum(len(p.vertices) - 2 for p in o.data.polygons)
bad = []
print('\nWAFFE        tris   L(soll)        H      D     parts')
for wid, g in guns.items():
    d = W[wid]; kids = [c for c in g.root.children]
    meshes = [c for c in kids if c.type == 'MESH']
    marks = {c.name for c in kids if c.type == 'EMPTY'}
    mk = {re.sub(r'\.\d+$', '', n) for n in marks}
    for m in d['mounts']:
        if 'm_' + m not in mk: bad.append(f'{wid}: Marke m_{m} fehlt')
    parts = {o['part'] for o in meshes}
    if not d['nomag']:
        if 'mag' not in parts: bad.append(f'{wid}: Teil .mag fehlt')
        if 'm_mag' not in mk: bad.append(f'{wid}: Marke m_mag fehlt')
        mo = bpy.data.objects.get(f'w_{wid}.mag'); mm = next((c for c in kids if c.type == 'EMPTY' and c.name.startswith('m_mag')), None)
        if mo and mm and (mo.location - mm.location).length > 1e-6: bad.append(f'{wid}: .mag-Ursprung != m_mag')
    for m in mk:
        if m != 'm_mag' and m[2:] not in d['mounts']: bad.append(f'{wid}: überzählige Marke {m}')
    if 'receiver' not in parts: bad.append(f'{wid}: receiver fehlt')
    vs = [o.matrix_local @ v.co for o in meshes for v in o.data.vertices]
    lo = Vector((min(v.x for v in vs), min(v.y for v in vs), min(v.z for v in vs))); hi = Vector((max(v.x for v in vs), max(v.y for v in vs), max(v.z for v in vs)))
    L = hi.x - lo.x; t = sum(tris_of(o) for o in meshes)
    if abs(L / d['L'] - 1) > .05: bad.append(f'{wid}: Länge {L:.3f} statt {d["L"]}')
    if not 2000 <= t <= 6000: bad.append(f'{wid}: {t} Dreiecke (' + ', '.join(f"{o['part']} {tris_of(o)}" for o in meshes) + ')')
    g.tris = t
    print(f'{wid:11s} {t:5d}  {L:.3f}({d["L"]:.2f})  {hi.z - lo.z:.3f}({d["H"]:.2f})  {hi.y - lo.y:.3f}({d["D"]:.3f})  {",".join(sorted(parts))}')
print('CHECK', 'OK' if not bad else 'FEHLER:\n  ' + '\n  '.join(bad))

# ---------------------------------------------------------------- AO, Abnutzung, Export
# Nach export_lib (core: dedup/prune mit Marken/quantize + Drehpunkt-Schutz): Blender-Namenssuffixe der Marken entfernen
# (m_optic.003 → m_optic; Blender erzwingt eindeutige Namen, im GLB hat jede Waffe ihr eigenes m_optic …).
RENAME_JS = """
import { NodeIO } from '@gltf-transform/core'; import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
const f = process.argv[1], io = new NodeIO().registerExtensions(ALL_EXTENSIONS), doc = await io.read(f); let n = 0;
for (const nd of doc.getRoot().listNodes()) { const m = /^(m_[a-z]+)\\.\\d+$/.exec(nd.getName()); if (m) { nd.setName(m[1]); n++; } }
await io.write(f, doc); console.log('marks renamed: ' + n);
"""
def rename_marks(path):
    import shutil, subprocess
    node = shutil.which('node') or next((q for q in ('/opt/homebrew/bin/node', '/usr/local/bin/node') if os.path.exists(q)), None)
    if not node: print('rename skipped (no node)'); return
    r = subprocess.run([node, '--input-type=module', '-e', RENAME_JS, path], cwd=REPO, capture_output=True, text=True)
    print(r.stdout.strip() or 'rename: ' + r.stderr.strip()[-300:])

allm = [o for g in guns.values() for o in g.objs]
if FAST:
    for o in allm:
        ca = o.data.color_attributes.new('AO', 'BYTE_COLOR', 'CORNER')
        for dd in ca.data: dd.color = (1, 1, 1, 1)
else:
    bake_lib(roots, strength=.6, dist=.06, samples=24)
for i, o in enumerate(allm): wear(o, bottom=.05, seed=i + 3, amount=.1)
out = export_lib(roots, 'weapons')
rename_marks(out)

# ---------------------------------------------------------------- Vorschau
def wbox(objs):
    vs = [o.matrix_world @ v.co for o in objs for v in o.data.vertices]
    return (Vector((min(v.x for v in vs), min(v.y for v in vs), min(v.z for v in vs))), Vector((max(v.x for v in vs), max(v.y for v in vs), max(v.z for v in vs))))

if not NOPREV:
    lens = 50; hf = 2 * tan(math.atan(18 / lens))
    only = [a for a in ARGS if a.startswith('cls=')]
    for cls in CLASSES:
        if only and cls not in only[0]: continue
        objs = [o for g in guns.values() if g.d['cls'] == cls for o in g.objs]
        lo, hi = wbox(objs); c = (lo + hi) / 2; size = max(hi.x - lo.x, (hi.z - lo.z) * 4 / 3) * 1.12
        preview(f'weapons-{cls}', (c.x, c.y - size / hf, c.z), (c.x, c.y, c.z), lens=lens, res=(1600, 1200), sun=(.9, .3, -.4))
    for wid, dirv, k in (('kestrel', (-.3, -1, .25), 1.15), ('falcon', (.25, -1, .3), 1.15), ('hammer357', (-.3, -1, .3), 1.9),
                         ('anvil', (.2, -1, .5), 1.2), ('coach', (.25, -1, .45), .75), ('reaper', (.3, -1, .3), 1.1)):
        if only and wid not in only[0]: continue
        g = guns[wid]; lo, hi = wbox(g.objs); c = (lo + hi) / 2; dv = Vector(dirv).normalized()
        preview(f'weapons-close-{wid}', tuple(c + dv * (hi.x - lo.x) * k), tuple(c), lens=40, res=(1400, 900), sun=(.9, .3, -.4))
