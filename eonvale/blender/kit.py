# Baukasten für alle Modelle von Eonvale (läuft in Blender). Gebaut wird in Spielachsen: x rechts, y hoch, z zur Kamera, Vorderseite +z.
# Farben liegen als Ecken-Farbe im Netz (keine Texturen), Kanten sind gefast und heller, Umgebungsschatten (AO) wird eingerechnet.
# Drei Materialien: 'v' Farbe · 'g' leuchtet (Fenster, Glut) · 't' wird im Spiel eingefärbt (Kleidung).
import bpy, bmesh, math, random, json
from contextlib import contextmanager
from mathutils import Matrix, Vector, Euler
from mathutils.bvhtree import BVHTree
PI = math.pi; TAU = PI * 2
_T = {}
def lin(x): return ((x + .055) / 1.055) ** 2.4 if x > .04045 else x / 12.92
def rgb(h): return tuple(lin((h >> s & 255) / 255) for s in (16, 8, 0)) if isinstance(h, int) else h
def mix(a, b, t): a, b = rgb(a), rgb(b); return tuple(x + (y - x) * t for x, y in zip(a, b))
def tint(h, f): return tuple(min(1, x * f) for x in rgb(h))
def _hull(pts):
    bm = bmesh.new(); [bm.verts.new(p) for p in pts]; r = bmesh.ops.convex_hull(bm, input=bm.verts); bmesh.ops.delete(bm, geom=list({g for g in r['geom_interior'] + r['geom_unused'] if isinstance(g, bmesh.types.BMVert)}), context='VERTS')
    bm.verts.index_update(); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); o = [tuple(v.co) for v in bm.verts], [[v.index for v in f.verts] for f in bm.faces]; bm.free(); return o
def _ico(d):
    if d not in _T:
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=d, radius=1); bm.verts.index_update(); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); _T[d] = [tuple(v.co) for v in bm.verts], [[v.index for v in f.verts] for f in bm.faces]; bm.free()
    return _T[d]
def rot(r): return Matrix.Rotation(r[0], 4, 'X') @ Matrix.Rotation(r[1], 4, 'Y') @ Matrix.Rotation(r[2], 4, 'Z')

class Kit:
    def __init__(s, seed=1):
        s.r = random.Random(seed * 7919 + 13); s.st = [Matrix()]; s.L = {'': ([], [], [], [])}; s.cur = ''; s.parts = {}; s.smoke = []; s.spots = []; s.fire = []; s.jit = .07; s.ao = 1.3; s.aos = .72; s.cull = True      # cull: Flächen, die unten im Boden stecken, weglassen (nicht bei Getragenem)
    def R(s, a=0., b=1.): return a + (b - a) * s.r.random()
    def pick(s, l): return s.r.choice(l)
    @contextmanager
    def at(s, p=(0, 0, 0), ry=0, sc=1, rx=0, rz=0):
        S = sc if isinstance(sc, (tuple, list)) else (sc, sc, sc); s.st.append(s.st[-1] @ Matrix.Translation(p) @ rot((rx, ry, rz)) @ Matrix.Diagonal((*S, 1))); yield s; s.st.pop()
    @contextmanager
    def part(s, name, p, spin=None, **kw):
        """Bewegliches Teil mit eigenem Drehpunkt p; spin = Drehachse × Tempo (rad/s)"""
        o, s.cur = s.cur, name; s.L.setdefault(name, ([], [], [], [])); w = s.st[-1] @ Vector(p); s.parts[name] = {'p': [round(x, 4) for x in w], **({'spin': spin} if spin else {}), **kw}; s.st.append(Matrix()); yield s; s.st.pop(); s.cur = o
    def mark(s, l, p, ry=0):
        w = s.st[-1] @ Vector(p); getattr(s, l).append([round(x, 3) for x in w] + ([round(ry + s.st[-1].to_euler('XYZ').y, 2)] if l == 'spots' else []))
    def add(s, V, F, c, m='v', M=None, light=(), jit=None):
        v, f, col, mat = s.L[s.cur]; n = len(v); M = s.st[-1] @ M if M is not None else s.st[-1]; c = rgb(c); j = s.jit if jit is None else jit; k0 = 1 + s.R(-j, j) * .6; flip = M.determinant() < 0
        v.extend((M @ Vector(p))[:] for p in V)
        for i, q in enumerate(F):
            k = k0 * (1 + s.R(-j, j) * .5) * (1.16 if i in light else 1); f.append([n + a for a in (reversed(q) if flip else q)]); col.append(tuple(min(1, x * k) for x in c)); mat.append(m)
    # ---------- Grundkörper: p = Mitte unten ----------
    def box(s, c, p, d, r=(0, 0, 0), b=None, m='v', jit=None):
        w, h, t = d[0] / 2, d[1], d[2] / 2; M = Matrix.Translation(p) @ rot(r); e = min(w * 2, h, t * 2)
        if b is None: b = min(.035, e * .18) if e > .07 else 0
        if not b:
            V = [(-w, 0, -t), (w, 0, -t), (w, 0, t), (-w, 0, t), (-w, h, -t), (w, h, -t), (w, h, t), (-w, h, t)]; return s.add(V, [(0, 1, 2, 3), (4, 7, 6, 5), (3, 2, 6, 7), (1, 0, 4, 5), (2, 1, 5, 6), (0, 3, 7, 4)], c, m, M, jit=jit)
        V = []; 
        for sy in (0, 1):                                   # gefaste Kanten: je Ecke drei Punkte
            for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                y = h if sy else 0; yi = y - b if sy else b; V += [(sx * (w - b), y, sz * (t - b)), (sx * w, yi, sz * (t - b)), (sx * (w - b), yi, sz * t)]
        i = lambda y, k, q: (y * 4 + k % 4) * 3 + q; F = [tuple(i(0, k, 0) for k in range(4)), tuple(i(1, k, 0) for k in (3, 2, 1, 0))]
        F += [(i(0, 3, 2), i(0, 2, 2), i(1, 2, 2), i(1, 3, 2)), (i(0, 1, 2), i(0, 0, 2), i(1, 0, 2), i(1, 1, 2)), (i(0, 2, 1), i(0, 1, 1), i(1, 1, 1), i(1, 2, 1)), (i(0, 0, 1), i(0, 3, 1), i(1, 3, 1), i(1, 0, 1))]; main = len(F)
        F += [(i(1, 3, 0), i(1, 3, 2), i(1, 2, 2), i(1, 2, 0)), (i(1, 1, 0), i(1, 1, 2), i(1, 0, 2), i(1, 0, 0)), (i(1, 2, 0), i(1, 2, 1), i(1, 1, 1), i(1, 1, 0)), (i(1, 0, 0), i(1, 0, 1), i(1, 3, 1), i(1, 3, 0))]
        for a, (q1, q2) in enumerate(((1, 2), (2, 1), (1, 2), (2, 1))): F.append((i(0, a, q1), i(0, a, q2), i(1, a, q2), i(1, a, q1)) if a in (1, 3) else (i(0, a, q2), i(0, a, q1), i(1, a, q1), i(1, a, q2)))
        for a in range(4): F.append((i(1, a, 0), i(1, a, 1), i(1, a, 2)) if a in (1, 3) else (i(1, a, 0), i(1, a, 2), i(1, a, 1)))
        c0 = (0, h / 2, 0); G = []
        for q in F:                                         # Ausrichtung sichern
            A, B, C = (Vector(V[q[k]]) for k in (0, 1, 2)); n = (B - A).cross(C - A); G.append(q if n.dot(A - Vector(c0)) > 0 else tuple(reversed(q)))
        s.add(V, G, c, m, M, range(main, len(G)), jit)
    def cyl(s, c, p, r, h, n=8, top=1., rot_=(0, 0, 0), m='v', b=0, jit=None, ph=0., sq=1.):
        V, F = [], []; rings = [(r, 0)] + ([(r * top, h - b), (r * top - b, h)] if b else [(r * top, h)]); light = []
        for (q, y) in rings: V += [(math.cos(ph + a / n * TAU) * q, y, math.sin(ph + a / n * TAU) * q * sq) for a in range(n)]
        for k in range(len(rings) - 1):
            for a in range(n):
                if k == 1: light.append(len(F))
                F.append((k * n + (a + 1) % n, k * n + a, (k + 1) * n + a, (k + 1) * n + (a + 1) % n)) if rings[k + 1][0] > 1e-4 else F.append((k * n + (a + 1) % n, k * n + a, (k + 1) * n + a))
        if rings[-1][0] > 1e-4: F.append(tuple(reversed([(len(rings) - 1) * n + a for a in range(n)])))
        F.append(tuple(range(n))); s.add(V, F, c, m, Matrix.Translation(p) @ rot(rot_), light, jit)
    def cone(s, c, p, r, h, n=8, rot_=(0, 0, 0), m='v', jit=None, ph=0.): s.cyl(c, p, r, h, n, 1e-5, rot_, m, 0, jit, ph)
    def ball(s, c, p, d, sub=1, rough=0., r=None, m='v', jit=None):
        V, F = _ico(sub); d = d if isinstance(d, (tuple, list)) else (d, d, d); s.add([tuple(x * (1 + s.R(-rough, rough)) for x in v) for v in V], F, c, m, Matrix.Translation(p) @ rot(r if r else (s.R(0, 3), s.R(0, 3), 0) if d[0] == d[1] == d[2] or rough else (0, 0, 0)) @ Matrix.Diagonal((*d, 1)), (), jit)
    def blob(s, c, p, d, sub=1, rough=.08, m='v', jit=None):
        """Unregelmäßige, aber gerade stehende Kugel (Laub, Tiere, Erde)"""
        V, F = _ico(sub); s.add([tuple(x * (1 + s.R(-rough, rough)) for x in v) for v in V], F, c, m, Matrix.Translation(p) @ Matrix.Diagonal((*d, 1)), (), jit)
    def rock(s, c, p, d, n=13, ry=None):
        d = d if isinstance(d, (tuple, list)) else (d, d * .75, d); P = []
        for _ in range(n): a, b = s.R(0, TAU), s.R(-.25, 1); q = math.sqrt(max(0, 1 - b * b)) ; P.append((math.cos(a) * q * d[0] * s.R(.82, 1.06), b * d[1], math.sin(a) * q * d[2] * s.R(.82, 1.06)))
        P += [(math.cos(a) * d[0] * .9, -.2 * d[1], math.sin(a) * d[2] * .9) for a in (0, 1.2, 2.5, 3.8, 5)]; V, F = _hull(P); s.add(V, F, c, 'v', Matrix.Translation(p) @ rot((0, s.R(0, 6) if ry is None else ry, 0)), jit=.12)
    def rod(s, c, a, b, r=.04, n=6, top=1., m='v', jit=None):
        a, b = Vector(a), Vector(b); d = b - a; q = Vector((0, 1, 0)).rotation_difference(d.normalized()).to_matrix().to_4x4(); V = []; h = d.length
        for (k, y) in ((r, 0), (r * top, h)): V += [(math.cos(i / n * TAU) * k, y, math.sin(i / n * TAU) * k) for i in range(n)]
        s.add(V, [((i + 1) % n, i, n + i, n + (i + 1) % n) for i in range(n)] + [tuple(range(n)), tuple(reversed(range(n, 2 * n)))], c, m, Matrix.Translation(a) @ q, jit=jit)
    def beam(s, c, a, b, w=.1, d=.1, b_=None, m='v'):
        a, b = Vector(a), Vector(b); e = b - a; y = e.normalized(); x = y.cross(Vector((0, 0, 1))); x = Vector((1, 0, 0)) if x.length < .05 else x.normalized(); z = x.cross(y)
        s.st.append(s.st[-1] @ Matrix.Translation(a) @ Matrix((x, y, z)).transposed().to_4x4()); s.box(c, (0, 0, 0), (w, e.length, d), b=b_, m=m); s.st.pop()
    def tube(s, c, P, r, n=5, m='v'):
        for i in range(len(P) - 1): s.rod(c, P[i], P[i + 1], r if not isinstance(r, list) else r[i], n, 1 if not isinstance(r, list) else r[i + 1] / r[i], m)
    def poly(s, c, P, h, p=(0, 0, 0), r=(0, 0, 0), m='v'):
        """Umriss in x/z (gegen den Uhrzeigersinn von oben) als Platte der Dicke h"""
        n = len(P); V = [(x, 0, z) for x, z in P] + [(x, h, z) for x, z in P]; A = sum(P[i][0] * P[(i + 1) % n][1] - P[(i + 1) % n][0] * P[i][1] for i in range(n)); up = tuple(range(n, 2 * n)); F = [tuple(reversed(up)) if A > 0 else up, tuple(range(n)) if A > 0 else tuple(reversed(range(n)))]
        for i in range(n): q = (i, n + i, n + (i + 1) % n, (i + 1) % n); F.append(tuple(reversed(q)) if A < 0 else q)
        s.add(V, F, c, m, Matrix.Translation(p) @ rot(r))
    def tri(s, c, P, m='v'): s.add(P, [(0, 1, 2), (2, 1, 0)] if len(P) == 3 else [(0, 1, 2, 3), (3, 2, 1, 0)], c, m)
    def gablewall(s, c, p, w, h, d):
        """Giebeldreieck (Breite w entlang x, Dicke d)"""
        s.add([(-w / 2, 0, -d / 2), (w / 2, 0, -d / 2), (0, h, -d / 2), (-w / 2, 0, d / 2), (w / 2, 0, d / 2), (0, h, d / 2)], [(3, 4, 5), (1, 0, 2), (4, 1, 2, 5), (0, 3, 5, 2), (0, 1, 4, 3)], c, 'v', Matrix.Translation(p))
    # ---------- Fertig: Netz mit Farben und Schatten ----------
    def build(s, name, coll):
        root = None; every = [(tuple(p), q) for v, f, _, _ in s.L.values() for p, q in [(0, 0)] * 0]
        V0, F0 = [], []
        for nm, (v, f, _, _) in s.L.items():
            o = s.parts.get(nm, {'p': (0, 0, 0)})['p']; n = len(V0); V0 += [(x + o[0], y + o[1], z + o[2]) for x, y, z in v]; F0 += [[n + i for i in q] for q in f]
        G = 40; n = len(V0); T = BVHTree.FromPolygons([Vector(p) for p in V0 + [(-G, -.03, -G), (-G, -.03, G), (G, -.03, G), (G, -.03, -G)]], F0 + ([[n, n + 1, n + 2, n + 3]] if s.ao else []), epsilon=0) if s.ao and F0 else None
        D = [(math.cos(i * 2.39996) * math.sqrt(1 - ((i + .5) / 14) ** 2 * .9), (i + .5) / 14, math.sin(i * 2.39996) * math.sqrt(1 - ((i + .5) / 14) ** 2 * .9)) for i in range(14)]
        for nm, (v, f, col, mat) in s.L.items():
            if not f: continue
            o = Vector(s.parts.get(nm, {'p': (0, 0, 0)})['p']); P = [Vector(p) for p in v]; keep = [i for i, q in enumerate(f) if s.parts.get(nm) or not s.cull or not all(P[a].y < .012 for a in q) or (P[q[1]] - P[q[0]]).cross(P[q[2]] - P[q[0]]).y > 0]; me = bpy.data.meshes.new(name + nm)
            me.from_pydata([(p.x, -p.z, p.y) for p in P], [], [f[i] for i in keep]); M = sorted({mat[i] for i in keep}); [me.materials.append(material(m)) for m in M]; ca = me.color_attributes.new('Color', 'FLOAT_COLOR', 'CORNER'); me.color_attributes.active_color = ca; buf = []
            for i, pl in zip(keep, me.polygons):
                pl.material_index = M.index(mat[i]); q = f[i]; a, b, c_ = P[q[0]], P[q[1]], P[q[2]]; N = (b - a).cross(c_ - a); N = N.normalized() if N.length > 1e-12 else Vector((0, 1, 0)); X = N.orthogonal().normalized(); Y = N.cross(X); mid = sum((P[k] for k in q), Vector()) / len(q)
                for k in q:
                    w = 1.
                    if T and mat[i] != 'g':
                        e = P[k] + o + (mid - P[k]) * .06 + N * .012; h = 0.
                        for dx, dy, dz in D:
                            hit = T.ray_cast(e, X * dx + N * dy + Y * dz, s.ao)
                            if hit[0] is not None: h += (1 - hit[3] / s.ao) ** .7
                        w = 1 - s.aos * min(1, h / 14 * 1.35)
                    cc = col[i]; buf += [cc[0] * w, cc[1] * w * (.985 + .015 * w), cc[2] * w * (.96 + .04 * w), 1.]      # Schatten leicht warm
            ca.data.foreach_set('color', buf); ob = bpy.data.objects.new(name + ('__' + nm if nm else ''), me); coll.objects.link(ob); ob['m'] = name
            if nm: ob['part'] = nm; ob['p'] = [round(x, 4) for x in o]; ob.location = (o.x, -o.z, o.y); sp = s.parts[nm].get('spin'); ob['spin'] = list(sp) if sp else [0., 0., 0.]
            else:
                for k in ('smoke', 'spots', 'fire'):
                    if getattr(s, k): ob[k] = json.dumps(getattr(s, k))
                root = ob
        return root
    def tris(s): return sum(len(q) - 2 for L in s.L.values() for q in L[1])

def material(n):
    m = bpy.data.materials.get(n)
    if m: return m
    m = bpy.data.materials.new(n); m.use_nodes = True; N = m.node_tree; b = next(x for x in N.nodes if x.type == 'BSDF_PRINCIPLED'); a = N.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'Color'; N.links.new(a.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .9
    if n == 'g': N.links.new(a.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 1.5
    return m
def export(path, coll):
    """Alle Objekte einer Sammlung in eine GLB (ohne Normalen: die Szene schattiert flach)"""
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in coll.objects]
    kw = dict(filepath=path, export_format='GLB', use_selection=True, export_yup=True, export_apply=True, export_extras=True, export_normals=False, export_texcoords=False, export_materials='EXPORT', export_vertex_color='ACTIVE', export_all_vertex_colors=False, export_active_vertex_color_when_no_material=True, export_animations=False, export_cameras=False, export_lights=False, export_skins=False, export_morph=False)
    ok = {p.identifier for p in bpy.ops.export_scene.gltf.get_rna_type().properties}; bpy.ops.export_scene.gltf(**{k: v for k, v in kw.items() if k in ok})
