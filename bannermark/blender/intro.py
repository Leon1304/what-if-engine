# Kriegstisch für das Startbild (js/intro.js): Eichentisch, Requisiten, Wachssiegel mit Schriftzug, Petschaft und alle Papiermodelle, die aus der Karte wachsen.
#   /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python bannermark/blender/intro.py            alles (Netze + Licht backen)
#   … -- netze     nur Netze und Papiermodelle neu schreiben, ohne zu backen (geht nur, solange die Requisiten gleich bleiben)
#   … -- tisch | requisiten    nur das eine Licht rechnen (lassen sich nebeneinander starten)
#   … -- bild x.png    Prüfbild der Tischszene aus Cycles
# Maße: Kartenfeld 10 × 10 um den Ursprung (= ganze Spielkarte), Pergament x ±6,6, vorn bis y = −8,4. Blender z hoch, vorn = −y; geschrieben wird für three.js (x, z, −y).
import bpy, bmesh, math, random, json, gzip, os, sys, struct
import numpy as np
from mathutils import Vector, Matrix, noise
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', 'assets'); ARG = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
PI, TAU = math.pi, math.tau; random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene

# ---------- Baukasten ----------
def obj(name, bm, mat=None, smooth=False, loc=(0, 0, 0), rot=(0, 0, 0)):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); S.collection.objects.link(o); o.location = loc; o.rotation_euler = rot
    if mat: me.materials.append(mat)
    for p in me.polygons: p.use_smooth = smooth
    return o
def lathe(prof, n=40, wob=0, seed=0):
    """Drehkörper aus [(Radius, Höhe)…]; wob verbeult ihn leicht"""
    bm = bmesh.new(); R = []
    for r, z in prof:
        ring = []
        for i in range(n):
            a = i / n * TAU; q = r * (1 + wob * noise.noise(Vector((math.cos(a) * 1.4, math.sin(a) * 1.4, z * 1.3 + seed)))); ring.append(bm.verts.new((math.cos(a) * q, math.sin(a) * q, z)))
        R.append(ring)
    for a, b in zip(R, R[1:]):
        for i in range(n): bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    for ring, r in ((R[0], prof[0][0]), (R[-1], prof[-1][0])):
        if r > 1e-4: bm.faces.new(ring)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); return bm
def box(w, d, h, bev=.03, seg=2):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=(w, d, h), verts=bm.verts); bmesh.ops.translate(bm, vec=(0, 0, h / 2), verts=bm.verts)
    if bev: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bev, segments=seg, profile=.6, affect='EDGES')
    return bm
def tube(pts, rad, n=10):
    bm = bmesh.new(); R = []; P = [Vector(p) for p in pts]
    for i, p in enumerate(P):
        t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); u = t.cross(Vector((0, 0, 1)) if abs(t.z) < .9 else Vector((1, 0, 0))).normalized(); v = t.cross(u); r = rad(i / (len(P) - 1)) if callable(rad) else rad
        R.append([bm.verts.new(p + (u * math.cos(k / n * TAU) + v * math.sin(k / n * TAU)) * max(r, 1e-3)) for k in range(n)])
    for a, b in zip(R, R[1:]):
        for i in range(n): bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    bm.faces.new(R[0]); bm.faces.new(R[-1]); return bm

def mat(name, col, rough=.5, metal=0, noise_s=6, var=.25, bump=.1, sss=0, coat=0, col2=None, emit=0):
    m = bpy.data.materials.new(name); m.use_nodes = True; T = m.node_tree; N, L = T.nodes, T.links; b = next(n for n in N if n.type == 'BSDF_PRINCIPLED'); rgb = lambda h: tuple(((h >> s & 255) / 255) ** 2.2 for s in (16, 8, 0)) + (1,)
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = noise_s; nz.inputs['Detail'].default_value = 8; tc = N.new('ShaderNodeTexCoord'); L.new(tc.outputs['Object'], nz.inputs['Vector'])
    r = N.new('ShaderNodeValToRGB'); a, z = rgb(col), rgb(col2) if col2 else None; r.color_ramp.elements[0].position = .3; r.color_ramp.elements[1].position = .7; r.color_ramp.elements[0].color = z or tuple(v * (1 - var) for v in a[:3]) + (1,); r.color_ramp.elements[1].color = a if col2 else tuple(min(1, v * (1 + var)) for v in a[:3]) + (1,)
    L.new(nz.outputs['Fac'], r.inputs['Fac']); L.new(r.outputs['Color'], b.inputs['Base Color']); b.inputs['Metallic'].default_value = metal; b.inputs['Coat Weight'].default_value = coat
    mr = N.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value = max(.03, rough - .14); mr.inputs['To Max'].default_value = min(1, rough + .18); L.new(nz.outputs['Fac'], mr.inputs['Value']); L.new(mr.outputs['Result'], b.inputs['Roughness'])
    if sss: b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (.5, .2, .08); b.inputs['Subsurface Scale'].default_value = .5
    if emit: b.inputs['Emission Color'].default_value = a; b.inputs['Emission Strength'].default_value = emit
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .05; n2 = N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = noise_s * 5; n2.inputs['Detail'].default_value = 6; L.new(tc.outputs['Object'], n2.inputs['Vector']); L.new(n2.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs['Normal'], b.inputs['Normal']); return m

BRASS, IRON, STEEL = mat('brass', 0xc9943f, .3, 1, 3, .3), mat('iron', 0x4a4744, .5, 1, 4), mat('steel', 0xb9bdc4, .22, 1, 2, .15, .04)
GOLDM, SILVER, WAXW = mat('goldm', 0xf0b83e, .24, 1, 5, .2), mat('silver', 0xc8c6c0, .28, 1, 5, .25), mat('waxw', 0xf0dcae, .4, 0, 2, .08, .06, .6)
RED, GREEN, BLUE = mat('red', 0x7a2018, .5, 0, 7, .4, .35), mat('green', 0x27452f, .55, 0, 7, .4, .35), mat('blue', 0x22344f, .55, 0, 7, .4, .35)
PAGE, PARCH, WOOD = mat('page', 0xd8c49a, .8, 0, 14, .2, .3), mat('parch', 0xd3b27a, .8, 0, 2.5, .3, .3), mat('woodp', 0x5b3218, .38, 0, 5, .4, .2, 0, .3)
DARK, FEATH, LEATH, CARD = mat('dark', 0x0d0f14, .08, 0, 4, .2, .02, 0, 1), mat('feath', 0xe9e2d0, .7, 0, 5, .12, .3), mat('leath', 0x4b2716, .55, 0, 9, .4, .5), mat('card', 0xe8d7ac, .7, 0, 6, .1)

# ---------- Tisch ----------
TX, TY = 38, 27      # Fläche der Tischplatte, Mitte (0, −.5)
def table():
    bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=.5); bmesh.ops.scale(bm, vec=(TX, TY, 1), verts=bm.verts); uv = bm.loops.layers.uv.new('UVMap')
    for f in bm.faces:
        for l in f.loops: l[uv].uv = (l.vert.co.x / TX + .5, l.vert.co.y / TY + .5)
    m = bpy.data.materials.new('table'); m.use_nodes = True; T = m.node_tree; N, L = T.nodes, T.links; b = next(n for n in N if n.type == 'BSDF_PRINCIPLED')
    tc = N.new('ShaderNodeTexCoord'); br = N.new('ShaderNodeTexBrick'); br.offset = .37; br.inputs['Scale'].default_value = 1; br.inputs['Brick Width'].default_value = 17; br.inputs['Row Height'].default_value = 2.7; br.inputs['Mortar Size'].default_value = .035; br.inputs['Mortar Smooth'].default_value = .6; br.inputs['Color1'].default_value = (.0, .0, .0, 1); br.inputs['Color2'].default_value = (1, 1, 1, 1); br.inputs['Mortar'].default_value = (.5, .5, .5, 1); L.new(tc.outputs['Object'], br.inputs['Vector'])
    # Maserung: entlang der Bretter gestreckt, je Brett verschoben, mit Verzug um die Äste
    sh = N.new('ShaderNodeVectorMath'); sh.operation = 'MULTIPLY_ADD'; sh.inputs[1].default_value = (31, 17, 9); L.new(br.outputs['Color'], sh.inputs[0]); L.new(tc.outputs['Object'], sh.inputs[2])
    mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.16, 1.5, 1); L.new(sh.outputs[0], mp.inputs['Vector']); g1 = N.new('ShaderNodeTexNoise'); g1.inputs['Scale'].default_value = 1.6; g1.inputs['Detail'].default_value = 5; g1.inputs['Distortion'].default_value = 1.1; L.new(mp.outputs[0], g1.inputs['Vector'])
    sn = N.new('ShaderNodeMath'); sn.operation = 'MULTIPLY'; sn.inputs[1].default_value = 46; L.new(g1.outputs['Fac'], sn.inputs[0]); s2 = N.new('ShaderNodeMath'); s2.operation = 'SINE'; L.new(sn.outputs[0], s2.inputs[0])
    mp2 = N.new('ShaderNodeMapping'); mp2.inputs['Scale'].default_value = (.5, 16, 1); L.new(sh.outputs[0], mp2.inputs['Vector']); g2 = N.new('ShaderNodeTexNoise'); g2.inputs['Scale'].default_value = 1.8; g2.inputs['Detail'].default_value = 9; L.new(mp2.outputs[0], g2.inputs['Vector'])
    ad = N.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = .12; L.new(s2.outputs[0], ad.inputs[0]); L.new(g2.outputs['Fac'], ad.inputs[2]); rp = N.new('ShaderNodeValToRGB'); E = rp.color_ramp.elements; E[0].position, E[0].color = .28, (.022, .0095, .004, 1); E[1].position, E[1].color = .74, (.24, .115, .047, 1); e = E.new(.5); e.color = (.105, .046, .018, 1); L.new(ad.outputs[0], rp.inputs['Fac'])
    tn = N.new('ShaderNodeMapRange'); tn.inputs['To Min'].default_value = .6; tn.inputs['To Max'].default_value = 1.25; L.new(br.outputs['Color'], tn.inputs['Value']); mu = N.new('ShaderNodeMix'); mu.data_type = 'RGBA'; mu.blend_type = 'MULTIPLY'; mu.inputs['Factor'].default_value = 1; A = [i for i in mu.inputs if i.type == 'RGBA']; L.new(rp.outputs['Color'], A[0]); L.new(tn.outputs['Result'], A[1]); O = [o for o in mu.outputs if o.type == 'RGBA'][0]
    dk = N.new('ShaderNodeMix'); dk.data_type = 'RGBA'; D = [i for i in dk.inputs if i.type == 'RGBA']; L.new(br.outputs['Fac'], dk.inputs['Factor']); L.new(O, D[0]); D[1].default_value = (.004, .002, .001, 1); L.new([o for o in dk.outputs if o.type == 'RGBA'][0], b.inputs['Base Color'])
    ro = N.new('ShaderNodeMapRange'); ro.inputs['To Min'].default_value = .5; ro.inputs['To Max'].default_value = .24; L.new(g2.outputs['Fac'], ro.inputs['Value']); L.new(ro.outputs['Result'], b.inputs['Roughness'])
    # Kratzer und Dellen
    vo = N.new('ShaderNodeTexNoise'); vo.inputs['Scale'].default_value = .9; vo.inputs['Detail'].default_value = 3; L.new(tc.outputs['Object'], vo.inputs['Vector']); h = N.new('ShaderNodeMath'); h.operation = 'MULTIPLY_ADD'; h.inputs[1].default_value = .5; L.new(vo.outputs['Fac'], h.inputs[0]); L.new(ad.outputs[0], h.inputs[2]); h2 = N.new('ShaderNodeMath'); h2.operation = 'MULTIPLY_ADD'; h2.inputs[1].default_value = -2.2; L.new(br.outputs['Fac'], h2.inputs[0]); L.new(h.outputs[0], h2.inputs[2]); bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .55; bp.inputs['Distance'].default_value = .09; L.new(h2.outputs[0], bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal'])
    o = obj('table', bm, m); o.location = (0, -.5, 0); return o

# ---------- Requisiten ----------
FLAMES = []
def candle(x, y, h, r=.5, dish=1.15, seed=0):
    obj('dish', lathe([(dish * .55, 0), (dish * .9, .04), (dish, .16), (dish * 1.03, .26), (dish * .97, .27), (dish * .9, .15), (r * 1.5, .1), (r * 1.25, .16), (r * 1.2, .5), (r * 1.32, .56), (r * 1.3, .62), (r * 1.05, .62)], 48), BRASS, True, (x, y, 0))
    ha = [(math.cos(a) * .38 + dish + .3, 0, math.sin(a) * .34 + .32) for a in [i / 14 * TAU for i in range(15)]]; obj('ring', tube(ha, .06, 8), BRASS, True, (x, y, 0), (0, 0, seed * 1.7 + 2.4))
    bm = lathe([(r, .45), (r * .99, h * .5), (r * 1.0, h - .12), (r * .93, h), (r * .74, h - .02), (r * .6, h - .12), (r * .2, h - .16), (0.0, h - .16)], 40, .07, seed); obj('wax', bm, WAXW, True, (x, y, 0))
    for i in range(9):      # Wachstropfen
        a = seed + i * 2.4 + random.random(); l = random.uniform(.25, .8) * h * .7; q = r * 1.0; P = [(math.cos(a) * q * (.86 if k == 0 else 1), math.sin(a) * q * (.86 if k == 0 else 1), h + .01 - l * k / 6) for k in range(7)]; obj('drip', tube(P, lambda t: .05 + .055 * t * t + (.02 if t > .8 else 0), 8), WAXW, True, (x, y, 0)); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=.115); obj('drop', bm, WAXW, True, (x + P[-1][0], y + P[-1][1], P[-1][2]))
    obj('wick', tube([(0, 0, h - .2), (.01, 0, h - .02), (.05, .01, h + .14)], .028, 6), DARK, True, (x, y, 0)); FLAMES.append((x + .04, y, h + .1))
def book(x, y, z, w, d, h, m, rz):
    M = Matrix.Translation((x, y, z)) @ Matrix.Rotation(rz, 4, 'Z')
    for zz in (0, h - .07): o = obj('cover', box(w, d, .07, .025), m); o.matrix_world = M @ Matrix.Translation((0, 0, zz))
    bm = box(w - .16, d - .2, h - .13, .01, 1); o = obj('pages', bm, PAGE); o.matrix_world = M @ Matrix.Translation((.05, 0, .065))
    sp = [(-w / 2 - math.sin(t / 8 * PI) * .13, 0, h * t / 8) for t in range(9)]; bm = bmesh.new(); V = [[bm.verts.new((p[0], s * d / 2, p[2])) for p in sp] for s in (-1, 1)]; [bm.faces.new((V[0][i], V[0][i + 1], V[1][i + 1], V[1][i])) for i in range(8)]; bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.05); o = obj('spine', bm, m, True); o.matrix_world = M
    for q in (-.32, -.05, .32): o = obj('band', tube([(p[0] - .02, q * d, p[2]) for p in sp], .035, 6), GOLDM, True); o.matrix_world = M
    for sx, sy in ((1, 1), (1, -1)): o = obj('corner', box(.34, .34, .05, .02), BRASS); o.matrix_world = M @ Matrix.Translation((sx * (w / 2 - .15), sy * (d / 2 - .15), h - .035))
def scroll(x, y, z, l, r, rz, band=RED):
    M = Matrix.Translation((x, y, z + r)) @ Matrix.Rotation(rz, 4, 'Z'); bm = bmesh.new(); n = 64; V = []
    for i in range(n + 1): a = i / n * TAU * 2.6; q = r * (.42 + .58 * i / n); V.append([bm.verts.new((s * l / 2, math.cos(a) * q, math.sin(a) * q)) for s in (-1, 1)])
    [bm.faces.new((V[i][0], V[i][1], V[i + 1][1], V[i + 1][0])) for i in range(n)]; bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.025); o = obj('scroll', bm, PARCH, True); o.matrix_world = M
    o = obj('ribbon', tube([(0, math.cos(a) * r * 1.03, math.sin(a) * r * 1.03) for a in [i / 24 * TAU for i in range(25)]], .055, 6), band, True); o.matrix_world = M
def coin(x, y, z, r=.3, m=GOLDM, rx=0, rz=0):
    o = obj('coin', lathe([(0.0, .0), (r * .97, 0), (r, .015), (r, .055), (r * .97, .07), (r * .84, .07), (r * .8, .05), (r * .38, .05), (r * .3, .075), (0.0, .085)], 28), m, False, (x, y, z), (rx, 0, rz)); [setattr(p, 'use_smooth', False) for p in o.data.polygons]
def compass(x, y, rz):
    R = 1.15; M = Matrix.Translation((x, y, 0)) @ Matrix.Rotation(rz, 4, 'Z'); add = lambda n, bm, m, s=True, T=Matrix(): setattr(obj(n, bm, m, s), 'matrix_world', M @ T)
    add('body', lathe([(R * .8, 0), (R * .98, .06), (R * 1.04, .2), (R * 1.04, .36), (R, .42), (R * .9, .42), (R * .87, .34), (0.0, .34)], 56), BRASS); add('face', lathe([(0.0, .345), (R * .87, .345), (R * .87, .35), (0.0, .35)], 48), CARD)
    for i in range(16):
        a = i / 16 * TAU; l = R * (.74 if i % 4 == 0 else .5 if i % 2 == 0 else .3); w = .13 if i % 4 == 0 else .08; bm = bmesh.new(); f = [bm.verts.new(p) for p in ((0, 0, .358), (w, w * 1.4, .358), (0, l, .358), (-w, w * 1.4, .358))]
        bm.faces.new(f); add('rose', bm, RED if i % 4 == 0 else DARK, False, Matrix.Rotation(a, 4, 'Z'))
    for s, m in ((1, RED), (-1, STEEL)): bm = bmesh.new(); f = [bm.verts.new(p) for p in ((-.1, 0, .43), (.1, 0, .43), (0, s * R * .78, .43), (0, 0, .48))]; [bm.faces.new((f[a], f[b], f[c])) for a, b, c in ((0, 2, 3), (2, 1, 3), (0, 1, 2))]; add('needle', bm, m, False, Matrix.Rotation(.6, 4, 'Z'))
    add('pin', lathe([(.09, .35), (.09, .5), (0.0, .54)], 16), BRASS)
    lid = Matrix.Translation((0, R * 1.03, .4)) @ Matrix.Rotation(1.95, 4, 'X') @ Matrix.Translation((0, -R, 0)); add('lid', lathe([(0.0, .1), (R * .5, .09), (R * .95, .03), (R * 1.03, -.05), (R * 1.03, -.13), (R * .96, -.12), (R * .9, -.02), (0.0, .04)], 56), BRASS, True, lid)
def dagger(x, y, rz):
    M = Matrix.Translation((x, y, .16)) @ Matrix.Rotation(rz, 4, 'Z'); add = lambda n, bm, m, s=True, T=Matrix(): setattr(obj(n, bm, m, s), 'matrix_world', M @ T)
    bm = bmesh.new(); L = [(0, .26), (.6, .25), (2.6, .2), (3.3, .13), (3.8, 0)]; top = []; ed = []
    for u, w in L: top.append((bm.verts.new((u, 0, .05 if w else 0)), bm.verts.new((u, 0, -.05 if w else 0)))); ed.append((bm.verts.new((u, w, 0)), bm.verts.new((u, -w, 0))))
    for i in range(4):
        for k in (0, 1):
            for s in (0, 1): bm.faces.new((top[i][k], top[i + 1][k], ed[i + 1][s], ed[i][s]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4); add('blade', bm, STEEL, False)
    add('guard', tube([(-.05 - abs(t) * .22, t * .85, 0) for t in [i / 8 - 1 for i in range(17)]], lambda t: .1 + .07 * abs(t * 2 - 1) ** 3, 12), BRASS); add('grip', tube([(-.12 - i * .16, 0, 0) for i in range(10)], lambda t: .125 + .035 * math.sin(t * PI), 14), LEATH)
    for i in range(12): add('wire', tube([(-.2 - i * .115, math.cos(a) * .15, math.sin(a) * .15) for a in [k / 12 * TAU for k in range(13)]], .014, 5), GOLDM)
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=12, radius=.24); add('pommel', bm, BRASS, True, Matrix.Translation((-1.72, 0, 0))); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=.12); add('gem', bm, RED, False, Matrix.Translation((-1.72, 0, .18)))
def ink(x, y):
    obj('well', lathe([(.62, 0), (.68, .06), (.68, .55), (.5, .8), (.3, .88), (.3, 1.02), (.38, 1.06), (.38, 1.14), (.27, 1.14), (.25, .9), (0.0, .9)], 8), DARK, False, (x, y, 0)); obj('collar', lathe([(.32, .86), (.42, .92), (.32, 1.0)], 32), BRASS, True, (x, y, 0))
    P = [Vector((x + .05, y, .5)) + Vector((.32, .25, 1)) * (3.6 * t) + Vector((.9 * t * t, -.1 * t, -.5 * t * t)) for t in [i / 20 for i in range(21)]]; obj('quill', tube(P, lambda t: .045 * (1 - t) + .008, 6), FEATH, True)
    for s in (-1, 1):      # Federfahne: einzelne Bärte mit Lücken
        bm = bmesh.new()
        for i in range(60):
            t = .3 + .7 * i / 60; k = min(20, int(t * 20)); p = P[k].lerp(P[min(20, k + 1)], t * 20 - k); w = .36 * math.sin(min(1, (t - .28) / .5) * PI / 2) * (1 - max(0, t - .82) * 4.6) * (1 + .12 * math.sin(i * 1.7)); u = (P[min(20, k + 1)] - P[max(0, k - 1)]).normalized(); d = Vector((.55, -.83, .1)) * s; q = p + d * w + u * w * .8; f = [bm.verts.new(v) for v in (p, p + u * .075, q + u * .05, q)]; bm.faces.new(f)
        obj('vane', bm, FEATH)
def goblet(x, y):
    obj('goblet', lathe([(.72, 0), (.74, .06), (.5, .16), (.17, .3), (.13, .6), (.24, .74), (.24, .82), (.13, .95), (.16, 1.12), (.5, 1.32), (.72, 1.7), (.76, 2.2), (.72, 2.5), (.67, 2.5), (.7, 2.2), (.66, 1.75), (.62, 1.72), (0.0, 1.72)], 48), SILVER, True, (x, y, 0)); obj('wine', lathe([(0.0, 2.12), (.69, 2.12), (.69, 2.13), (0.0, 2.13)], 32), mat('wine', 0x3a0610, .06, 0, 3, .1, 0, 0, 1), True, (x, y, 0))
    for i in range(8): a = i / 8 * TAU; bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=.09); obj('stud', bm, RED if i % 2 else GOLDM, True, (x + math.cos(a) * .755, y + math.sin(a) * .755, 2.02))

def props():
    candle(-8.6, 4.4, 3.1, .52, 1.25, 1); candle(-10.6, 2.7, 2.0, .46, 1.05, 3); candle(9.6, 6.2, 2.5, .5, 1.15, 5)
    book(-10.2, -2.3, 0, 4.0, 3.0, .72, GREEN, .22); book(-10.05, -2.2, .72, 3.6, 2.7, .55, RED, -.12); book(-10.3, -2.3, 1.27, 3.1, 2.3, .46, BLUE, .42)
    ink(-8.6, -6.2); scroll(-2.6, 7.7, 0, 6.2, .36, .1); scroll(-1.5, 8.55, 0, 5.4, .33, -.06, GREEN); scroll(-2.0, 8.12, .58, 5.0, .3, .16)
    goblet(9.2, 3.0); compass(9.1, -1.1, -.35); dagger(10.1, -8.4, 1.88)
    for i in range(7): coin(8.0 + random.uniform(-.03, .03), -3.55 + random.uniform(-.03, .03), i * .072, .3, GOLDM, 0, i)
    for i in range(4): coin(8.75, -3.85, i * .072, .28, SILVER, 0, i * 2)
    for x, y, m in ((9.5, -3.4, GOLDM), (9.9, -4.2, GOLDM), (8.3, -4.5, SILVER), (10.5, -3.7, GOLDM), (7.6, -4.15, GOLDM), (11.0, -4.6, SILVER)): coin(x, y, 0, .3 if m is GOLDM else .27, m, 0, x * 9)
    coin(8.42, -3.5, .17, .3, GOLDM, .55, 1.4); coin(10.05, -3.55, .06, .3, GOLDM, .2, .3)
    return [o for o in S.objects if o.type == 'MESH' and o.name != 'table']

# ---------- Wachssiegel mit Schriftzug und Petschaft ----------
def seal():
    W, D = 5.7, 1.75; n, m = 96, 9; bm = bmesh.new(); R = []
    def edge(a): c, s = math.cos(a), math.sin(a); e = 3.2; r = (abs(c) ** e + abs(s) ** e) ** (-1 / e); k = 1 + .055 * noise.noise(Vector((c * 2.2, s * 2.2, 3))) + .03 * noise.noise(Vector((c * 6, s * 6, 9))); return c * r * W / 2 * k, s * r * D / 2 * k
    prof = [(1.0, 0), (1.015, .07), (.985, .16), (.945, .21), (.9, .2), (.87, .12), (.85, .1), (.6, .1), (.3, .1)]      # Wulst außen, Fläche innen
    for f, z in prof: R.append([bm.verts.new((edge(i / n * TAU)[0] * (1 - (1 - f) * D / W * 1.5) if f < 1 else edge(i / n * TAU)[0] * f, edge(i / n * TAU)[1] * f, z + (.02 * noise.noise(Vector((i * .23, z * 9, 1))) if .1 < z else 0))) for i in range(n)])
    for a, b in zip(R, R[1:]): [bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i])) for i in range(n)]
    bm.faces.new(R[-1]); o = obj('seal', bm, None, True)
    # Tropfen am Rand
    P = [o]
    for a, d, r in ((.35, 1.12, .16), (2.4, 1.1, .2), (3.7, 1.16, .13), (5.3, 1.13, .17), (5.65, 1.22, .08)): x, y = edge(a); P.append(obj('blob', lathe([(r, 0), (r * 1.02, r * .3), (r * .7, r * .6), (0.0, r * .68)], 18, .1, a), None, True, (x * d, y * d, 0)))
    cu = bpy.data.curves.new('t', 'FONT'); cu.body = 'BANNERMARK'; cu.align_x, cu.align_y = 'CENTER', 'CENTER'; cu.size = .86; cu.space_character = 1.09; cu.extrude = .05; cu.bevel_depth = .017; cu.bevel_resolution = 1; cu.resolution_u = 4
    for f in ('/System/Library/Fonts/Supplemental/Iowan Old Style.ttc', '/System/Library/Fonts/Palatino.ttc', '/System/Library/Fonts/Supplemental/Copperplate.ttc'):
        try: cu.font = bpy.data.fonts.load(f); print('Schrift', f); break
        except RuntimeError: pass
    t = bpy.data.objects.new('t', cu); S.collection.objects.link(t); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get())); w = max(v.co.x for v in me.vertices) - min(v.co.x for v in me.vertices); k = 4.62 / w; c = sum((max(v.co.y for v in me.vertices), min(v.co.y for v in me.vertices))) / 2; me.transform(Matrix.Translation((0, -c * k, .13)) @ Matrix.Diagonal((k, k, 1, 1))); bpy.data.objects.remove(t); l = bpy.data.objects.new('letters', me); S.collection.objects.link(l)
    for p in me.polygons: p.use_smooth = False
    # Petschaft: Messingplatte mit gedrechseltem Holzgriff
    pl = box(W * .93, D * .86, .34, .07, 3); a = obj('plate', pl, None, False, (0, 0, 0)); st = [a]
    st.append(obj('neck', lathe([(1.05, .32), (.9, .42), (.42, .6), (.34, .9), (.5, 1.02), (.5, 1.14), (.36, 1.24)], 40), None, True)); h = obj('handle', lathe([(.34, 1.2), (.5, 1.34), (.62, 1.8), (.5, 2.4), (.36, 2.8), (.46, 3.1), (.66, 3.5), (.62, 3.95), (.36, 4.2), (0.0, 4.26)], 40), None, True)
    return P, [l], st, [h]

# ---------- Papiermodelle: gefaltete Flächen, jede Kante mit Tusche nachgezogen ----------
INK, CREAM, STONE, STONE2, SNOW, ROOF, BARK, LEAF, PINE, STRAW, GOLDC, WHITE = 0x3a2413, 0xf0dfb6, 0xc9bda6, 0xa89a84, 0xfbf5e6, 0xffffff, 0x7a5232, 0x7fa046, 0x4f7a43, 0xd9b25c, 0xf0b830, 0xf6ecd2
class Paper:
    """Sammelt Flächen mit Farbe; team=True nimmt später die Farbe des Volkes an"""
    def __init__(s, line=.012, ang=24): s.V, s.F, s.C, s.line, s.ang = [], [], [], line, ang; s.ex = []
    def add(s, V, F, c, team=False):
        o = len(s.V); s.V += [Vector(v) for v in V]; s.F += [tuple(o + i for i in f) for f in F]; s.C += [(c, team)] * len(F); return s
    def box(s, x, y, z, w, d, h, c, team=False, t=1.0):
        a, b = w / 2, d / 2; return s.add([(x - a, y - b, z), (x + a, y - b, z), (x + a, y + b, z), (x - a, y + b, z), (x - a * t, y - b * t, z + h), (x + a * t, y - b * t, z + h), (x + a * t, y + b * t, z + h), (x - a * t, y + b * t, z + h)], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], c, team)
    def gable(s, x, y, z, w, d, h, c=ROOF, team=True, wall=CREAM, o=.05):
        a, b = w / 2, d / 2; s.add([(x - a, y - b, z), (x - a, y + b, z), (x - a, y, z + h), (x + a, y - b, z), (x + a, y + b, z), (x + a, y, z + h)], [(0, 2, 1), (3, 4, 5)], wall); q = h / b
        return s.add([(x - a - o, y - b - o, z - o * q), (x + a + o, y - b - o, z - o * q), (x + a + o, y, z + h + .01), (x - a - o, y, z + h + .01), (x - a - o, y + b + o, z - o * q), (x + a + o, y + b + o, z - o * q)], [(0, 1, 2, 3), (3, 2, 5, 4)], c, team)
    def cone(s, x, y, z, r, h, n, c, team=False, r2=0, rot=0):
        A = [(x + math.cos(rot + i / n * TAU) * r, y + math.sin(rot + i / n * TAU) * r, z) for i in range(n)]
        if r2: B = [(x + math.cos(rot + i / n * TAU) * r2, y + math.sin(rot + i / n * TAU) * r2, z + h) for i in range(n)]; return s.add(A + B, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n, 2 * n))], c, team)
        return s.add(A + [(x, y, z + h)], [(i, (i + 1) % n, n) for i in range(n)], c, team)
    def flag(s, x, y, z, h, w=.22, c=ROOF): s.box(x, y, z, .018, .018, h, INK); return s.add([(x, y, z + h), (x + w * .5, y - .03, z + h * .96), (x + w, y + .02, z + h * .84), (x + w * .5, y - .03, z + h * .72), (x, y, z + h * .66)], [(0, 1, 3, 4), (1, 2, 3)], c, True)
    def crown(s, x, y, z, r, n, c, k=.05):      # Zinnen
        for i in range(n): a = (i + .5) / n * TAU; s.box(x + math.cos(a) * r, y + math.sin(a) * r, z, k, k, k * 1.3, c)
        return s
    def done(s):
        """→ Netz mit Farben; Tuschekanten als schmale Dreiecksstäbe"""
        bm = bmesh.new(); vs = [bm.verts.new(v) for v in s.V]; bm.verts.index_update(); T = []; pos, nor, col = [], [], []
        def tri(p, c, a):
            nn = (p[1] - p[0]).cross(p[2] - p[0]); nn = nn.normalized() if nn.length > 1e-12 else Vector((0, 0, 1))
            for q in p: pos.append(q); nor.append(nn); col.append(c + (a,))
        rgb = lambda h: (h >> 16 & 255, h >> 8 & 255, h & 255); E = {}
        key = lambda v: (round(v.x, 4), round(v.y, 4), round(v.z, 4))
        for f, (c, t) in zip(s.F, s.C):
            P = [s.V[i] for i in f]; nn = Vector((0, 0, 0)); [nn.__iadd__((P[i] - P[0]).cross(P[(i + 1) % len(P)] - P[0])) for i in range(1, len(P) - 1)]; nn.normalize(); [tri((P[0], P[i], P[i + 1]), rgb(c), 255 if t else 0) for i in range(1, len(P) - 1)]
            for i in range(len(P)): a, b = key(P[i]), key(P[(i + 1) % len(P)]); E.setdefault((min(a, b), max(a, b)), []).append(nn)
        bm.free(); L = s.line
        for (a, b), ns in E.items():
            if L <= 0 or (len(ns) == 2 and ns[0].angle(ns[1], 0) < math.radians(s.ang)) or (a[2] < .002 and b[2] < .002): continue
            a, b = Vector(a), Vector(b); d = b - a
            if d.length < L * 2: continue
            m = sum(ns, Vector()).normalized() if sum(ns, Vector()).length > .01 else Vector((0, 0, 1)); d.normalize(); u = d.cross(m).normalized(); o = m * L * .35; Q = [u * L * .5, -u * L * .5, m * L * .7]
            for i, j in ((0, 2), (2, 1)): p, q = Q[i], Q[j]; tri((a + p, b + p, b + q), rgb(INK), 0); tri((a + p, b + q, a + q), rgb(INK), 0)
        return np.array(pos, 'f4'), np.array(nor, 'f4'), np.array(col, 'u1')
def mountain(seed, peaks):
    p = Paper(.012, 26); n, m = 13, 5; R = random.Random(seed); H = lambda x, y: max(0, max(h * max(0, 1 - math.hypot(x - a, y - b) / r) ** .92 for a, b, h, r in peaks)); G = [[None] * n for _ in range(m + 1)]
    for j in range(m + 1):
        for i in range(n):
            a = (i + .5 * (j % 2)) / n * TAU; r = (1 - j / m) * (1 + .1 * R.uniform(-1, 1)) * .56; x, y = math.cos(a) * r, math.sin(a) * r; z = 0 if j == 0 else H(x, y) * (1 + .22 * R.uniform(-1, 1)); G[j][i] = (x, y, z)
    for j in range(m):
        for i in range(n):
            k = (i + 1) % n; A, B, C, D = G[j][i], G[j][k], G[j + 1][i], G[j + 1][k]
            for t in (((A, B, C), (B, D, C)) if j % 2 == 0 else ((A, B, D), (A, D, C))):
                z = sum(q[2] for q in t) / 3; p.add(t, [(0, 1, 2)], SNOW if z > .47 else STONE if R.random() > .35 else STONE2)
    return p
def models():
    M = {}
    M['mt0'] = mountain(3, [(0, 0, .78, .6), (.2, -.12, .5, .4)]); M['mt1'] = mountain(8, [(-.17, .05, .66, .45), (.2, 0, .8, .45)]); M['mt2'] = mountain(21, [(0, .05, .6, .6), (-.24, -.12, .42, .34), (.26, .1, .44, .32)])
    p = Paper(.016, 20); p.box(0, 0, 0, .07, .07, .2, BARK); [p.cone(0, 0, z, r, h, 6, PINE if i % 2 else 0x5d8a4a, rot=i * .5) for i, (z, r, h) in enumerate(((.14, .3, .42), (.38, .235, .38), (.62, .165, .38)))]; M['tr0'] = p
    p = Paper(.016, 34); p.box(0, 0, 0, .07, .07, .34, BARK); R = random.Random(4); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=.32); V = [v.co * R.uniform(.88, 1.1) + Vector((0, 0, .56)) for v in bm.verts]; F = [tuple(v.index for v in f.verts) for f in bm.faces]; [p.add([V[i] for i in f], [(0, 1, 2)], LEAF if R.random() > .4 else 0x95b255) for f in F]; bm.free(); M['tr1'] = p
    def house(w, d, h, r, ch=True): p = Paper(.014); p.box(0, 0, 0, w, d, h, CREAM); p.gable(0, 0, h, w, d, r); p.box(w * .1, -d / 2 - .004, 0, .13, .01, .2, BARK); [p.box(w * x, -d / 2 - .004, h * .45, .09, .01, .1, INK) for x in (-.3, .36)]; ch and p.box(w * .28, d * .22, h + r * .2, .09, .09, r * .95, STONE); return p
    M['ho0'] = house(.72, .52, .3, .3); p = house(.6, .5, .42, .34); p.box(.42, .06, 0, .3, .38, .24, CREAM); p.add([(.27, -.17, .24), (.62, -.17, .22), (.62, .29, .22), (.27, .29, .36), (.27, -.17, .36)], [(4, 1, 2, 3)], ROOF, True); M['ho1'] = p
    p = Paper(.014); p.box(0, 0, 0, 1.0, .46, .34, STONE); p.gable(0, 0, .34, 1.0, .46, .3); p.box(-.5, 0, 0, .3, .3, .62, STONE); p.cone(-.5, 0, .62, .24, .3, 4, ROOF, True, rot=PI / 4); [p.box(x, -.235, .1, .08, .01, .14, INK) for x in (-.15, .1, .35)]; p.flag(.48, 0, .6, .34); M['bar'] = p
    p = Paper(.014); p.box(0, 0, 0, 1.15, 1.15, .1, STONE2); p.box(0, .05, .1, .56, .5, .62, CREAM); p.gable(0, .05, .72, .56, .5, .34)
    for x in (-.45, .45):
        for y in (-.45, .45): p.cone(x, y, .1, .17, .68, 8, STONE, r2=.155); p.crown(x, y, .78, .13, 6, STONE); p.cone(x, y, .8, .15, .34, 8, ROOF, True)
    for x, y, w, d in ((0, -.45, .62, .1), (0, .45, .62, .1), (-.45, 0, .1, .62), (.45, 0, .1, .62)): p.box(x, y, .1, w, d, .36, STONE)
    p.box(0, -.505, .1, .2, .012, .26, INK); [p.box(-.24 + i * .12, -.45, .46, .06, .1, .07, STONE) for i in range(5)]; p.flag(0, .05, 1.04, .46, .34); [p.box(x, -.205, .42, .08, .01, .14, INK) for x in (-.14, .14)]; M['cas'] = p
    p = Paper(.014); p.cone(0, 0, 0, .2, .8, 8, STONE, r2=.165); p.cone(0, 0, .78, .23, .1, 8, STONE2, r2=.23); p.crown(0, 0, .88, .19, 7, STONE, .07); p.cone(0, 0, .9, .16, .34, 8, ROOF, True); p.box(0, -.186, .3, .06, .02, .16, INK); p.flag(0, 0, 1.2, .3); M['tow'] = p
    p = Paper(.014, 14); p.box(0, 0, 0, 1.1, 1.1, .12, STONE2); p.cone(0, 0, .12, .44, .4, 12, CREAM, r2=.44); [p.cone(0, 0, .52 + a, r, b, 12, GOLDC, r2=r2) for a, b, r, r2 in ((0, .16, .42, .38), (.16, .13, .38, .26), (.29, .08, .26, .1))]; p.cone(0, 0, .89, .05, .22, 6, GOLDC); [(p.cone(x, y, .12, .08, .62, 6, CREAM, r2=.07), p.cone(x, y, .74, .1, .2, 6, ROOF, True)) for x in (-.45, .45) for y in (-.45, .45)]; [p.box(math.sin(a) * .43, -math.cos(a) * .43, .12, .1, .05, .24, INK) for a in (-.6, 0, .6)]; M['dom'] = p
    p = Paper(.014); [p.cone(x, y, 0, .3, h, 8, ROOF if i % 2 else CREAM, i % 2 == 1, r2=.04) for i, (x, y, h) in enumerate(((-.26, .06, .5), (.28, .1, .56)))]; p.box(0, -.3, 0, .7, .2, .14, BARK); p.flag(.28, .1, .54, .26); M['ten'] = p
    p = Paper(.014); p.cone(0, 0, 0, .26, .46, 8, CREAM, r2=.23); p.cone(0, 0, .46, .3, .3, 8, STRAW); p.box(.36, .02, 0, .3, .3, .26, CREAM); p.gable(.36, .02, .26, .3, .3, .16); M['mil'] = p
    p = Paper(.014, 10); n = 10; A = [(math.cos(PI * i / n), .16 + .26 * math.sin(PI * i / n)) for i in range(n + 1)]
    for i in range(n): (a, b), (c, d) = A[i], A[i + 1]; p.add([(a, -.24, b), (c, -.24, d), (c, .24, d), (a, .24, b), (a, -.24, max(0, b - .22)), (c, -.24, max(0, d - .22)), (a, .24, max(0, b - .22)), (c, .24, max(0, d - .22))], [(0, 1, 2, 3), (4, 5, 1, 0), (3, 2, 7, 6)], STONE)
    [p.box(math.cos(PI * i / n), s * .23, A[i][1], .05, .05, .1, STONE2) for i in range(1, n) for s in (-1, 1)]; M['bri'] = p
    p = Paper(.014); p.cone(0, 0, 0, .34, .1, 8, STONE2, r2=.3); p.cone(0, 0, .1, .22, .1, 8, STONE, r2=.2); p.box(0, 0, .2, .2, .2, .7, STONE, t=.62); p.cone(0, 0, .9, .09, .16, 4, GOLDC, rot=PI / 4); M['mar'] = p
    p = Paper(.012); R = random.Random(2); [p.cone(math.cos(i * 2.4) * .2 * (i > 0), math.sin(i * 2.4) * .2 * (i > 0), 0, .11, R.uniform(.22, .5), 5, GOLDC, rot=i) for i in range(7)]; M['gol'] = p
    # Soldaten wie ausgeschnittene Bogenfiguren auf einem Sockel
    def man(p, x=0, y=0, z=0, spear=True, k=1.0):
        p.box(x, y, z + .02, .16 * k, .09 * k, .2 * k, 0x6b4a30); p.box(x, y, z + .2 * k, .2 * k, .11 * k, .24 * k, ROOF, True, .9); p.cone(x, y, z + .45 * k, .07 * k, .1 * k, 6, 0xe6b98c, r2=.07 * k); p.cone(x, y, z + .53 * k, .1 * k, .12 * k, 6, STEELC)
        p.cone(x - .13 * k, y - .09 * k, z + .32 * k, .005, .001, 6, STONE)
        if spear: p.box(x + .15 * k, y - .03 * k, z + .02, .02 * k, .02 * k, .78 * k, BARK); p.cone(x + .15 * k, y - .03 * k, z + .8 * k, .035 * k, .12 * k, 4, STEELC)
        a = [(x - .1 * k + math.cos(i / 8 * TAU) * .11 * k, y - .085 * k, z + .3 * k + math.sin(i / 8 * TAU) * .13 * k) for i in range(8)]; p.add(a, [tuple(range(8))], ROOF, True); return p
    STEELC = 0xb9c0c8; p = Paper(.012); p.cone(0, 0, 0, .19, .025, 8, BARK, r2=.17); M['sol'] = man(p)
    p = Paper(.012); p.cone(0, 0, 0, .19, .025, 8, BARK, r2=.17); man(p, spear=False); p.box(.15, -.03, .02, .022, .022, 1.15, BARK); p.add([(.15, -.03, 1.16), (.36, -.07, 1.12), (.56, -.01, 1.14), (.48, -.02, .98), (.56, 0, .82), (.36, -.07, .8), (.15, -.03, .82)], [(0, 1, 5, 6), (1, 2, 3, 4, 5)], ROOF, True); M['ban'] = p
    p = Paper(.012); p.box(0, 0, 0, .6, .2, .025, BARK); [p.box(x, y, .02, .05, .05, .26, 0x6b4426) for x in (-.18, .18) for y in (-.05, .05)]; p.box(0, 0, .26, .5, .17, .19, 0x8a5a34); p.add([(.18, -.06, .4), (.3, -.06, .36), (.42, -.05, .66), (.3, -.05, .72), (.18, .06, .4), (.3, .06, .36), (.42, .05, .66), (.3, .05, .72), (.52, 0, .56)], [(0, 1, 2, 3), (4, 7, 6, 5), (3, 2, 6, 7), (1, 8, 2), (5, 6, 8), (0, 3, 7, 4), (2, 8, 6)], 0x8a5a34); p.add([(-.25, 0, .44), (-.4, 0, .36), (-.38, 0, .14), (-.3, 0, .2)], [(0, 1, 2, 3)], INK); p.box(0, 0, .44, .2, .19, .03, ROOF, True); man(p, -.02, 0, .3, True, .92); M['rid'] = p
    p = Paper(.014, 16); H = [(-.62, 0, .34), (-.5, .15, .24), (.3, .17, .2), (.72, 0, .36), (.3, -.17, .2), (-.5, -.15, .24)]; B = [(-.45, 0, 0), (-.4, .07, 0), (.3, .08, 0), (.52, 0, 0), (.3, -.08, 0), (-.4, -.07, 0)]; p.add(H + B, [(6 + i, 6 + (i + 1) % 6, (i + 1) % 6, i) for i in range(6)] + [tuple(range(6))], 0x9a6a3c); p.box(0, 0, .2, .03, .03, .95, BARK); p.add([(.03, -.36, .42), (.03, .36, .42), (.2, .3, .72), (.2, -.3, .72), (.04, .32, 1.02), (.04, -.32, 1.02)], [(0, 1, 2, 3), (3, 2, 4, 5)], ROOF, True); M['shi'] = p
    return M

# ---------- Schreiben ----------
DATA, BLOB = {}, bytearray()
def put(a, al=4):
    while len(BLOB) % al: BLOB.append(0)
    o = len(BLOB); BLOB.extend(a.tobytes()); return o
def write(name, pos, nor, col=None, uv=None):
    """Gleiche Ecken zusammenlegen, in 16/8 Bit schreiben (three.js: y hoch)"""
    pos = np.stack([pos[:, 0], pos[:, 2], -pos[:, 1]], 1); nor = np.stack([nor[:, 0], nor[:, 2], -nor[:, 1]], 1); k = float(np.abs(pos).max()) or 1; P = np.round(pos / k * 32767).astype('i2'); Nn = np.round(nor * 127).astype('i1'); C = [P, Nn.astype('i2')]
    if col is not None: C.append(col.astype('i2'))
    if uv is not None: U = np.round(np.clip(uv, 0, 1) * 65535).astype('u2'); C.append(U.astype('i4'))
    A = np.concatenate([c.astype('i4') for c in C], 1); _, first, inv = np.unique(A, axis=0, return_index=True, return_inverse=True); order = np.argsort(first); rank = np.empty_like(order); rank[order] = np.arange(len(order)); idx = rank[inv.reshape(-1)]; first = first[order]; n = len(first)
    d = DATA[name] = {'n': n, 'k': k, 'p': put(np.concatenate([P[first], np.zeros((n, 1), 'i2')], 1)), 'm': put(np.concatenate([Nn[first], np.zeros((n, 1), 'i1')], 1)), 'i': put(idx.astype('u2' if n < 65536 else 'u4')), 'c': int(len(idx)), 'w': 2 if n < 65536 else 4}
    if col is not None: d['v'] = put(col[first])
    if uv is not None: d['u'] = put(U[first])
def arrays(objs, uv=False):
    dg = bpy.context.evaluated_depsgraph_get(); P, Nn, U = [], [], []
    for o in objs:
        me = o.evaluated_get(dg).to_mesh(); me.calc_loop_triangles(); M = o.matrix_world; R = M.to_3x3(); lay = me.uv_layers.active.data if uv else None; cn = me.corner_normals
        for t in me.loop_triangles:
            for l, v in zip(t.loops, t.vertices):
                P.append(M @ me.vertices[v].co); Nn.append((R @ Vector(cn[l].vector)).normalized())
                if uv: U.append(lay[l].uv[:])
    return np.array(P, 'f4'), np.array(Nn, 'f4'), np.array(U, 'f4') if uv else None

# ---------- Licht und Backen ----------
def lights():
    S.render.engine = 'CYCLES'; S.cycles.samples = 256; S.cycles.use_denoising = True; w = S.world = bpy.data.worlds.new('w'); w.use_nodes = True; next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND').inputs[0].default_value = (.03, .034, .05, 1)
    S.cycles.device = 'CPU'; S.render.use_persistent_data = True      # Prozessor: reicht in 1–2 Minuten, ohne die Metal-Kerne erst minutenlang zu übersetzen
    for x, y, z in FLAMES: l = bpy.data.lights.new('f', 'POINT'); l.energy = 760; l.color = (1, .56, .22); l.shadow_soft_size = .16; o = bpy.data.objects.new('f', l); o.location = (x, y, z + .55); S.collection.objects.link(o)
    for e, c, p, s, tgt in ((900, (1, .74, .46), (-3, 1, 15), 9, (0, -1, 0)), (1100, (.42, .58, 1), (17, 8, 10), 6, (2, 0, 0))): l = bpy.data.lights.new('a', 'AREA'); l.energy = e; l.color = c; l.size = s; o = bpy.data.objects.new('a', l); o.location = p; o.rotation_euler = (Vector(tgt) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); S.collection.objects.link(o)
    c = bpy.data.cameras.new('c'); c.angle = math.radians(44); o = bpy.data.objects.new('c', c); o.location = (0, -20, 19); o.rotation_euler = (Vector((0, -.6, 0)) - o.location).to_track_quat('-Z', 'Y').to_euler(); S.collection.objects.link(o); S.camera = o; S.view_settings.view_transform = 'Standard'
def ppm(name, a):
    a = np.clip(a, 0, None); a = a / (1 + a * .28); a = np.where(a < .0031308, a * 12.92, 1.055 * np.power(np.maximum(a, 1e-6), 1 / 2.4) - .055); h, w = a.shape[:2]; open(os.path.join(OUT, 'raw', name + '.ppm'), 'wb').write(b'P6\n%d %d\n255\n' % (w, h) + (np.clip(a, 0, 1) * 255 + .5).astype('u1').tobytes()); print('Licht fertig', name)
def bake(o, name, w, h, smp):
    img = bpy.data.images.new(name, w, h, float_buffer=True)
    for m in o.data.materials: N = m.node_tree.nodes; t = N.new('ShaderNodeTexImage'); t.image = img; N.active = t; t.select = True
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o; S.cycles.samples = smp; b = S.render.bake; b.margin = 8; b.view_from = 'ACTIVE_CAMERA'; bpy.ops.object.bake(type='COMBINED')
    a = np.array(img.pixels[:], 'f4').reshape(h, w, 4)[::-1, :, :3]; ppm(name, a)
def above(name, w, smp):
    """Tisch von oben fotografiert, Requisiten nur als Schatten und Widerschein: entrauscht und damit schnell"""
    prop.visible_camera = False; c = bpy.data.cameras.new('o'); c.type = 'ORTHO'; c.ortho_scale = TX; o = bpy.data.objects.new('o', c); o.location = (0, -.5, 40); S.collection.objects.link(o); S.camera = o; R = S.render; R.resolution_x, R.resolution_y = w, round(w * TY / TX); R.resolution_percentage = 100; R.image_settings.file_format = 'OPEN_EXR'; R.image_settings.color_mode = 'RGB'; f = os.path.join(OUT, 'raw', 'table.exr'); R.filepath = f; S.cycles.samples = smp; bpy.ops.render.render(write_still=True); i = bpy.data.images.load(f); i.colorspace_settings.name = 'Non-Color'; w, h = i.size; ppm(name, np.array(i.pixels[:], 'f4').reshape(h, w, -1)[::-1, :, :3])

tab = table(); P = props(); bpy.context.view_layer.update()
bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in P]; bpy.context.view_layer.objects.active = P[0]
for o in P:      # Objektkoordinaten der Materialien bleiben gleichmäßig: Lage ins Netz schreiben
    o.data.transform(o.matrix_world); o.matrix_world = Matrix()
bpy.ops.object.join(); prop = bpy.context.view_layer.objects.active; prop.name = 'props'; UVF = os.path.join(OUT, 'raw', 'intro_uv.npy')
lights()
if ARG[:1] == ['bild']: S.render.resolution_x, S.render.resolution_y = 1280, 720; S.cycles.samples = 24; S.render.filepath = os.path.abspath(ARG[1]); bpy.ops.render.render(write_still=True); sys.exit()
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=.0015, area_weight=.2); bpy.ops.object.mode_set(mode='OBJECT')
if ARG[:1] in ([], ['requisiten']): bake(prop, 'intro_props', 2048, 2048, 24)
if ARG[:1] in ([], ['tisch']): above('intro_table', 2048, 24)
if ARG[:1] in (['requisiten'], ['tisch']): sys.exit()
p, n, u = arrays([prop], True); u[:, 1] = 1 - u[:, 1]; write('props', p, n, None, u); p, n, u = arrays([tab], True); u[:, 1] = 1 - u[:, 1]; write('table', p, n, None, u)
for k, L in zip(('seal', 'letters', 'stamp', 'handle'), seal()): bpy.context.view_layer.update(); p, n, _ = arrays(L); write(k, p, n)
for k, m in models().items(): write(k, *m.done())
H = json.dumps({'m': DATA, 'fl': [(round(x, 3), round(z, 3), round(-y, 3)) for x, y, z in FLAMES]}).encode(); H += b' ' * (-len(H) % 4); raw = struct.pack('<I', len(H)) + H + bytes(BLOB); z = gzip.compress(raw, 9); open(os.path.join(OUT, 'intro.bin'), 'wb').write(z)
print('intro.bin', len(z) >> 10, 'KB', {k: v['c'] // 3 for k, v in DATA.items()})
