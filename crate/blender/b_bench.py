# Crate & Caliber – große Werkbank, niedriger Packplatz, Sammelkiste → crate/assets/bench.glb
#   p_workbench  Werkbank 3,2 × 1,0 m, Platte 0,92 m, Lochwand bis 2,36 m mit 6 Waffenhaltern (m_hang_0..5), Lampen-Ausleger,
#                Schraubstock (m_vise), Ablagen (m_tray links, m_out rechts), Abstellplatz der Sammelkiste (m_tote, Boden links vorn)
#   p_packlow    niedriger Packplatz ≈ 2,0 × 1,25 m: Rollentisch 0,30 m (m_case), Stehtisch mit Abroller, Etikettendrucker, Waage, Stretchfolie
#   p_tote       Sammelkiste 1,20 × 0,58 × 0,38 m, oben offen, hohl (m_inside, m_grip_l, m_grip_r, m_pour)
#   p_returns    Leergut-Rückgabe: Gitterbox 1,0 × 0,75 × 0,85 m mit Schild „EMPTIES RETURN“ (m_in Einwurf, m_pile Stapelplatz innen)
# Vorgaben: crate/ASSETS.md (Look, Achsen, props.glb, Physik). Bedienseite −y, Ursprung Mitte unten, col-Quader als Kinder (Prop col = 1).
#   /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python crate/blender/b_bench.py [-- --nopreview]
# Der Teil bis „@@ENDE_HILFEN“ wird von b_decor.py mitbenutzt.
import os; __core__ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'core.py'); exec(compile(open(__core__).read(), __core__, 'exec'))

PI = math.pi
PAL.update({
    'bench_steel':  ('#4a4f55', .4, .75),   # Stahlplatte, Winkelstahl
    'bench_burn':   ('#2a211b', .95, 0),    # Brandflecken, Ölflecken
    'bench_hook':   ('#f2b31d', .5, 0),     # gummierte Hakenspitzen
    'bench_frame':  ('#33393f', .5, .45),   # Gestell Werkbank (Anthrazit)
    'bench_drawer': ('#9aa3a8', .5, .35),   # Schubladenblock Mitte (Lichtgrau)
    'bench_red':    ('#b5392d', .5, .2),    # Schubladenblock rechts
    'bench_mat':    ('#3d5a4b', .85, 0),    # Arbeitsmatte
    'bench_orange': ('#e8871e', .55, .2),   # Ablageschale, Akzente
    'bench_vise':   ('#3f6286', .45, .5),   # Schraubstock
    'bench_plank':  ('#946638', .75, 0),    # zweiter Holzton der Platte
    'bench_coffee': ('#3b2414', .2, 0),     # Kaffee
    'bench_mug':    ('#d9473a', .45, 0),    # Kaffeebecher
    'bench_sponge': ('#d8c25a', .9, 0),     # Lötschwamm
    'bench_tote':   ('#4f6f8c', .6, 0),     # Sammelkiste (Kunststoff blaugrau)
    'bench_tote_d': ('#3a536b', .65, 0),
    'bench_film':   ('#cfe2ea', .15, 0),    # Stretchfolie
    'bench_lcd':    ('#9fd27a', .3, 0),     # Waagen-Anzeige
    'bench_bin':    ('#2f6fb0', .6, 0),     # Kleinteilekästen
    'bench_green':  ('#3c9a4a', .5, 0),
})
EMIT.update({'bench_lcd': 1.2})

# ================================================================ Geometrie-Hilfen (wie b_props.py)
AX = {'X': Vector((1, 0, 0)), 'Y': Vector((0, 1, 0)), 'Z': Vector((0, 0, 1))}

def frange(a, b, s):
    out = []; x = a
    while x <= b + 1e-6: out.append(round(x, 5)); x += s
    return out

def R(bm, a, axis='Z', cent=(0, 0, 0)):
    bmesh.ops.rotate(bm, cent=cent, matrix=Matrix.Rotation(a, 3, axis), verts=bm.verts); return bm

def B(sx, sy, sz, x=0, y=0, z=0, rz=0): return box(sx, sy, sz, at=(x, y, z), rz=rz)
def BX(x0, x1, y0, y1, z0, z1): return box(abs(x1 - x0), abs(y1 - y0), abs(z1 - z0), at=((x0 + x1) / 2, (y0 + y1) / 2, min(z0, z1)))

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

def circ(r, z, seg=16, cx=0, cy=0): return [Vector((cx + r * math.cos(2 * PI * i / seg), cy + r * math.sin(2 * PI * i / seg), z)) for i in range(seg)]

def rrect(w, d, z, r, seg=3, cx=0, cy=0):
    """Ring eines Rechtecks w × d mit Eckenradius r (seg Punkte je Ecke), gegen den Uhrzeigersinn."""
    pts = []
    for qx, qy, a0 in ((1, 1, 0), (-1, 1, PI / 2), (-1, -1, PI), (1, -1, 1.5 * PI)):
        ccx, ccy = cx + qx * (w / 2 - r), cy + qy * (d / 2 - r)
        for i in range(seg):
            a = a0 + (PI / 2) * i / (seg - 1); pts.append(Vector((ccx + r * math.cos(a), ccy + r * math.sin(a), z)))
    return pts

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

def sag(p, q, d, n=8):
    p, q = Vector(p), Vector(q); return [p.lerp(q, i / n) - Vector((0, 0, d * 4 * (i / n) * (1 - i / n))) for i in range(n + 1)]

def plate(pts, o, u, v, n, t):
    """Flaches Polygon pts [(a, b)] in der Ebene o + a·u + b·v, um t entlang n aufgedickt (t = 0: nur eine Fläche, Normale n)."""
    o, u, v, n = map(Vector, (o, u, v, n)); bm = bmesh.new()
    f = bm.faces.new([bm.verts.new(o + u * a + v * b) for a, b in pts])
    if t:
        ex = bmesh.ops.extrude_face_region(bm, geom=[f])
        bmesh.ops.translate(bm, vec=n * t, verts=[x for x in ex['geom'] if isinstance(x, bmesh.types.BMVert)])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    else:
        f.normal_update()
        if f.normal.dot(n) < 0: f.normal_flip()
    return bm

def dots_y(pts, y, sx, sz=None):
    """Kleine Quadrate (Löcher, Schlitze, Skalen) auf einer Fläche, die nach −y schaut."""
    sz = sz or sx; bm = bmesh.new()
    for x, z in pts: bm.faces.new([bm.verts.new((x + dx, y, z + dz)) for dx, dz in ((-sx, -sz), (sx, -sz), (sx, sz), (-sx, sz))])
    return bm

def dots_z(pts, z, sx, sy=None, rot=0.0):
    """Flache Rechtecke auf einer waagerechten Fläche (Flecken, Kratzer), Normale +z; rot = Drehung je Rechteck (Liste oder Zahl)."""
    sy = sy or sx; bm = bmesh.new()
    for i, (x, y) in enumerate(pts):
        a = rot[i] if isinstance(rot, (list, tuple)) else rot; c, s = math.cos(a), math.sin(a)
        bm.faces.new([bm.verts.new((x + dx * c - dy * s, y + dx * s + dy * c, z)) for dx, dy in ((-sx, -sy), (sx, -sy), (sx, sy), (-sx, sy))])
    return bm

def disc(r, z, seg=10, cx=0, cy=0, squash=1.0, wob=0.0, seed=0):
    """Flacher, leicht unregelmäßiger Fleck (Normale +z)."""
    rnd = random.Random(seed); bm = bmesh.new()
    bm.faces.new([bm.verts.new((cx + r * (1 + rnd.uniform(-wob, wob)) * math.cos(2 * PI * i / seg),
                                cy + r * squash * (1 + rnd.uniform(-wob, wob)) * math.sin(2 * PI * i / seg), z)) for i in range(seg)])
    return bm

def rivet(c, nrm, r=.012):
    bm = dome(r, seg=6, rings=2, h=r * .6)
    if nrm == '-y': R(bm, PI / 2, 'X')
    elif nrm == '+y': R(bm, -PI / 2, 'X')
    elif nrm == '+x': R(bm, PI / 2, 'Y')
    elif nrm == '-x': R(bm, -PI / 2, 'Y')
    elif nrm == '-z': R(bm, PI, 'X')
    return move(bm, c)

class Kit:
    """Sammelt Einzelteile (je eigenes Material/Fase) und fügt sie am Ende zu einem Mesh zusammen."""
    def __init__(s, name): s.name, s.o = name, []
    def __call__(s, bm, mat, bev=None, sharp=40):
        if not bm.verts: bm.free(); return None
        o = obj('_k', bm, mat, bev=bev, sharp=sharp); s.o.append(o); return o
    def done(s, name, parent, pivot=(0, 0, 0), **props):
        o = join(s.o, name); s.o = []; pv = Vector(pivot)
        if pv.length: o.data.transform(Matrix.Translation(-pv)); o.location = pv
        o.parent = parent
        for kk, v in props.items(): o[kk] = v if isinstance(v, (int, float, str)) else json.dumps(v)
        return o

def col(parent, sx, sy, sz, c, rz=0.0, rx=0.0):
    """Unsichtbarer Physik-Quader <parent>.col_<n> (8 Ecken, keine Fase). c = Mitte in Modell-Koordinaten."""
    n = sum(1 for ch in parent.children if ch.get('col'))
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=bm.verts)
    if rx: R(bm, rx, 'X')
    if rz: R(bm, rz, 'Z')
    off = parent.location if parent.parent else Vector()
    move(bm, Vector(c) - off)
    me = bpy.data.meshes.new(f'{parent.name}.col_{n}'); bm.to_mesh(me); bm.free(); me.materials.append(M('frame_dark'))
    o = bpy.data.objects.new(f'{parent.name}.col_{n}', me); bpy.context.scene.collection.objects.link(o)
    o.parent = parent; o['col'] = 1; o.hide_render = True
    return o

def colx(parent, x0, x1, y0, y1, z0, z1): return col(parent, x1 - x0, y1 - y0, z1 - z0, ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))

# ---------------------------------------------------------------- Text als Mesh
FONTS = {'impact': '/System/Library/Fonts/Supplemental/Impact.ttf', 'din': '/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf',
         'black': '/System/Library/Fonts/Supplemental/Arial Black.ttf', 'typewriter': '/System/Library/Fonts/Supplemental/Courier New Bold.ttf',
         'marker': '/System/Library/Fonts/Supplemental/Brush Script.ttf'}
_FONT_CACHE = {}
def _font_bm(body, font, res, shear, offset, extrude, bevel_d):
    cu = bpy.data.curves.new('_txt', 'FONT'); cu.body = body; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.resolution_u = res
    if font not in _FONT_CACHE:
        p = FONTS.get(font); _FONT_CACHE[font] = bpy.data.fonts.load(p) if p and os.path.exists(p) else None
    if _FONT_CACHE[font]: cu.font = _FONT_CACHE[font]
    cu.shear = shear; cu.offset = offset; cu.extrude = extrude; cu.bevel_depth = bevel_d; cu.bevel_resolution = 1 if bevel_d else 0
    to = bpy.data.objects.new('_txt', cu); bpy.context.scene.collection.objects.link(to)
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(to.evaluated_get(dg))
    bpy.data.objects.remove(to, do_unlink=True); bpy.data.curves.remove(cu)
    bm = bmesh.new(); bm.from_mesh(me); bpy.data.meshes.remove(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    return bm

def text_bm(body, height=None, width=None, font='impact', extrude=0.0, bevel_d=0.0, res=2, shear=0.0, grow=0.0):
    """Text als Mesh in der x-z-Ebene, Vorderseite −y, Mitte (Bounding Box) im Ursprung. height = Höhe der Bounding Box,
    width = höchstens so breit. extrude = 0 → flache Fläche (Decal), sonst Tiefe nach +y. grow > 0: Kontur (dickere Buchstaben,
    gleicher Maßstab wie ohne grow – für Graffiti-Umrandungen; Anteil der Texthöhe)."""
    base = _font_bm(body, font, res, shear, 0.0, extrude / 2 if extrude else 0, bevel_d)
    if not base.verts: return base
    xs = [v.co.x for v in base.verts]; ys = [v.co.y for v in base.verts]
    w0, h0 = max(xs) - min(xs), max(ys) - min(ys); cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    bm = base
    if grow:
        base.free(); bm = _font_bm(body, font, res, shear, grow * h0, extrude / 2 if extrude else 0, bevel_d)
    s = 1.0
    if height: s = height / h0
    if width and w0 * s > width: s = width / w0
    bmesh.ops.translate(bm, vec=(-cx, -cy, 0), verts=bm.verts)
    bmesh.ops.scale(bm, vec=(s, s, s), verts=bm.verts)
    if not extrude:
        for f in bm.faces:
            f.normal_update()
            if f.normal.z < 0: f.normal_flip()
    R(bm, PI / 2, 'X')                  # +z → −y (Vorderseite), Text-oben → +z
    if extrude: move(bm, (0, extrude / 2, 0))
    return bm

def bm_size(bm):
    xs = [v.co.x for v in bm.verts]; zs = [v.co.z for v in bm.verts]
    return (max(xs) - min(xs), max(zs) - min(zs)) if bm.verts else (0, 0)

# ---------------------------------------------------------------- AO (eigener Bake: wahlweise ohne Bodenplatte, z. B. für Wand- und Deckenteile)
def ao(o, keep=(), dist=.3, strength=.55, samples=24, ground=True):
    if not ground: return _ao_noground(o, keep, dist, strength, samples)
    return bake_ao(o, strength=strength, dist=dist, samples=samples, keep=keep)

def _ao_noground(o, keep, dist, strength, samples):
    scn = bpy.context.scene; prev = scn.render.engine
    try: scn.render.engine = 'CYCLES'
    except TypeError: return False
    scn.cycles.samples = samples; scn.cycles.seed = 0
    if hasattr(scn.cycles, 'device'): scn.cycles.device = 'CPU'
    if scn.world is None: scn.world = bpy.data.worlds.new('World')
    scn.world.light_settings.distance = dist
    hidden = [x for x in scn.objects if x is not o and x not in keep and not x.hide_render]
    for x in hidden: x.hide_render = True
    try:
        me = o.data
        for a in [a for a in me.color_attributes if a.name == 'AO']: me.color_attributes.remove(a)
        ca = me.color_attributes.new('AO', 'BYTE_COLOR', 'CORNER'); me.color_attributes.active_color = ca
        bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
        scn.render.bake.target = 'VERTEX_COLORS'; bpy.ops.object.bake(type='AO')
        ca = me.color_attributes['AO']
        for d in ca.data:
            v = 1 - strength * (1 - d.color[0]); d.color = (v, v, v, 1)
    finally:
        for x in hidden: x.hide_render = False
        scn.render.engine = prev
    return True

def white_ao(o):
    me = o.data
    for a in [a for a in me.color_attributes if a.name == 'AO']: me.color_attributes.remove(a)
    ca = me.color_attributes.new('AO', 'BYTE_COLOR', 'CORNER'); me.color_attributes.active_color = ca
    for d in ca.data: d.color = (1, 1, 1, 1)

def mesh_tris(objs): return sum(len(p.vertices) - 2 for o in objs if o.type == 'MESH' and not o.get('col') for p in o.data.polygons)

def check_cols(roots):
    bad = []
    for r in roots:
        for o in _desc(r):
            if o.get('col') and (len(o.data.vertices) != 8 or '.col_' not in o.name): bad.append(f'{o.name}: kein 8-Ecken-Quader/Name')
            if o.type == 'EMPTY' and o is not r and not o.get('mark') and not o.get('pivot'): bad.append(f'{o.name}: Empty ohne mark')
            if o.type == 'MESH' and o.name.startswith('_k'): bad.append(f'{o.name}: Rest-Objekt')
    return bad

def import_glb(path, prefix):
    """GLB zur Vorschau/Prüfung laden; Materialien und Objekte bekommen ein Präfix (damit M() eigene Materialien anlegt)."""
    before_o, before_m = set(bpy.data.objects), set(bpy.data.materials)
    bpy.ops.import_scene.gltf(filepath=path)
    new = [o for o in bpy.data.objects if o not in before_o]
    for m in bpy.data.materials:
        if m not in before_m: m.name = prefix + m.name
    for o in new: o['_orig'] = o.name; o.name = prefix + o.name; o['nogame'] = 1
    return new

def prev_ao_materials():
    """Wie preview(): AO-Vertexfarbe in den eigenen Materialien sichtbar machen."""
    for m in bpy.data.materials:
        if not m.use_nodes or m.get('_prev_ao') or m.name.startswith(('H_', 'W_', 'K_')): continue
        nt = m.node_tree; b = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
        if not b or b.inputs['Base Color'].is_linked: continue
        a = nt.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'AO'
        mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs['Factor'].default_value = 1
        mx.inputs[6].default_value = b.inputs['Base Color'].default_value[:]
        nt.links.new(a.outputs['Color'], mx.inputs[7]); nt.links.new(mx.outputs[2], b.inputs['Base Color']); m['_prev_ao'] = 1

# @@ENDE_HILFEN

# ================================================================ p_workbench
T = .92                      # Plattenoberkante
HANG_X = (-.75, .75)         # Spalten der Waffenhalter (Waffe bis 1,1 m: x ±0,195…±1,305)
HANG_Z = (1.24, 1.66, 2.08)  # Reihen (Mitte der Waffe; Hüllhöhe ±0,2 m)
HANG_Y = .385                # Mitte der hängenden Waffe (Lochwand-Vorderseite y = 0,44)
PB_Y = .44                   # Vorderseite Lochwand
TOTE_AT = (-.875, -.33, 0.0)
TRAY_AT = (-1.06, -.12)        # offenes Tablett auf der Platte (Mitte; Tablett lang 0,86 × 0,42)
MOD_AT = (.62, .2)             # Mod-Schale (3 × 2 Mulden) rechts hinter dem Schraubstock
BAY_Z = (.055, .225, .395, .565)  # Oberkante der 4 Tablett-Fächer (rechter Unterbau)
BAY_X = 1.015; BAY_H = .15
EMPTY_AT = (.14, -.02)         # Leergut-Stapel (quer, Mitte Unterbau)   # Abstellplatz der Sammelkiste (linkes Fach unter der Platte, steht 0,1 m vor)

def build_workbench():
    r = root('p_workbench', kind='bench', w=3.2, d=1.0, top=T)
    k = Kit('wb'); rnd = random.Random(11)
    # ---- Platte: Leimholz-Bohlen + Winkelstahl vorn/hinten + Stahlplatte rechts
    n = 12; bw = .96 / n
    for i in range(n):
        y = -.48 + bw * (i + .5); x0 = -1.58 + rnd.uniform(0, .01); x1 = 1.58 - rnd.uniform(0, .01)
        k(BX(x0, x1, y - bw / 2 + .0015, y + bw / 2 - .0015, T - .065, T), 'wood' if i % 3 else 'bench_plank', bev=(.005, 1))
    for y0, y1 in ((-.5, -.48), (.48, .5)):
        k(BX(-1.6, 1.6, y0, y1, T - .075, T + .003), 'bench_steel', bev=(.003, 1))
    k(BX(-1.6, 1.6, -.5, -.44, T - .09, T - .075), 'bench_steel', bev=(.003, 1))
    for x in frange(-1.45, 1.45, .58): k(CY(.008, .004, (x, -.5015, T - .035), 'Y', seg=8), 'gun_steel')
    for sx in (-1, 1): k(BX(sx * 1.6 - (.02 if sx > 0 else 0), sx * 1.6 + (0 if sx > 0 else .02), -.5, .5, T - .075, T + .003), 'bench_steel', bev=(.003, 1))
    # Stahlplatte (Ausgabe rechts) mit Senkschrauben
    k(BX(.82, 1.55, -.45, .1, T, T + .008), 'bench_steel', bev=(.003, 1))
    for x in (.86, 1.51):
        for y in (-.41, .06): k(CY(.008, .002, (x, y, T + .009), seg=8), 'frame_dark')
    # Gebrauchsspuren: Brandflecken, Ölflecken, Kratzer, Bohrlöcher, Farbkleckse
    for (x, y, rr_, sq) in ((-.35, .05, .045, .7), (.45, -.32, .03, 1.0), (-.95, .32, .05, .6), (.62, .18, .025, 1.0), (-1.45, -.38, .035, .8)):
        k(disc(rr_, T + .0006, 9, x, y, sq, .25, seed=int(x * 100)), 'bench_burn')
    for (x, y, rr_) in ((.2, .3, .06), (-.6, -.4, .04), (1.25, .3, .05)):
        k(disc(rr_, T + .0005, 10, x, y, .8, .35, seed=int(y * 100)), 'bench_burn')
    sc = [(rnd.uniform(-1.5, .75), rnd.uniform(-.44, .4)) for _ in range(16)]
    k(dots_z(sc, T + .0007, .05, .0018, [rnd.uniform(-.6, .6) for _ in sc]), 'wood_d')
    k(dots_z([(1.0 + rnd.uniform(-.1, .45), rnd.uniform(-.4, .05)) for _ in range(8)], T + .0087, .04, .0012,
             [rnd.uniform(-.4, .4) for _ in range(8)]), 'chrome')
    k(dots_z([(-.18, .37), (-.12, .37), (.95, .41), (-1.3, .4)], T + .0007, .005), 'frame_dark')
    k(disc(.018, T + .0007, 8, -.25, -.44, 1, .3, seed=5), 'bench_orange'); k(disc(.01, T + .0007, 8, -.21, -.42, 1, .3, seed=6), 'bench_orange')
    # ---- Gestell: 6 Beine (Vierkantrohr), Zarge, hintere/seitliche Fußstreben
    LX = (-1.53, -.22, 1.53)
    for x in LX:
        for y in (-.43, .43):
            k(B(.06, .06, T - .085, x, y, .02), 'bench_frame', bev=(.006, 2))
            k(B(.1, .1, .012, x, y, .008), 'bench_frame', bev=(.003, 1)); k(CY(.035, .01, (x, y, .005), seg=8), 'rubber')
            k(CY(.008, .016, (x + .035, y, .02), seg=6), 'gun_steel')
    for y in (-.43, .43): k(B(3.0, .04, .09, 0, y, T - .165), 'bench_frame', bev=(.005, 1))
    for x in LX: k(B(.04, .8, .09, x, 0, T - .165), 'bench_frame', bev=(.005, 1))
    k(B(3.0, .04, .05, 0, .43, .12), 'bench_frame', bev=(.004, 1))
    for x in (-1.53, 1.53): k(B(.04, .8, .05, x, 0, .12), 'bench_frame', bev=(.004, 1))
    # ---- Unterbau (Leon 02.12.2026): Mitte Leergut-Fach (leere Tabletts quer gestapelt), rechts 4 Tablett-Fächer übereinander
    # Leergut-Fach x −0,19…0,47: Boden-Gitter, Seitenwand rechts, Schild „EMPTIES“ an der Zarge
    k(BX(-.19, .47, -.42, .42, .02, .035), 'bench_steel', bev=(.003, 1))
    for x in frange(-.15, .43, .058): k(BX(x - .006, x + .006, -.41, .41, .035, .043), 'frame_dark')
    k(BX(.47, .52, -.43, .43, .02, T - .175), 'bench_frame', bev=(.005, 1))                        # Trennwand Leergut | Fächer
    k(B(.26, .006, .05, .14, -.452, T - .145), 'hazard_y', bev=(.002, 1))
    k(move(text_bm('EMPTIES', height=.03, font='din'), (.14, -.4555, T - .133)), 'frame_dark')
    # Tablett-Fächer x 0,52…1,53: 4 Böden (Winkelprofil + Blech), Rückwand, vorn Nummernschild und orange Anschlagleiste
    k(BX(.52, 1.53, .4, .43, .02, T - .175), 'bench_steel', bev=(.003, 1))                         # Rückwand
    for i, zb in enumerate(BAY_Z):
        k(BX(.53, 1.5, -.42, .4, zb - .014, zb), 'bench_steel', bev=(.003, 1))
        k(BX(.53, 1.5, -.435, -.42, zb - .03, zb + .012), 'bench_orange', bev=(.003, 1))           # Anschlagleiste
        for x in (.58, 1.45): k(CY(.006, .004, (x, -.437, zb - .01), 'Y', seg=8), 'frame_dark')
        k(B(.07, .004, .032, .66, -.438, zb - .024), 'paper', bev=(.001, 1))
        k(move(text_bm(str(i + 1), height=.022, font='din'), (.66, -.4405, zb - .008)), 'frame_dark')
        k(B(.06, .003, .004, 1.36, -.437, zb - .004), 'bench_lcd')                                 # Status-LED-Leiste
        mark(f'm_bay_{i}', (BAY_X, -.01, zb), r, w=.95, d=.8, h=round(BAY_H, 3))
    k(B(.36, .006, .05, 1.02, -.452, T - .145), 'hazard_y', bev=(.002, 1))
    k(move(text_bm('PARTS TRAYS', height=.03, font='din'), (1.02, -.4555, T - .133)), 'frame_dark')
    # ---- Lochwand mit Rahmen, Ablage oben, Lampen-Ausleger
    Z0, Z1 = T + .035, 2.36
    for x in (-1.575, 1.575):
        k(BX(x - .025, x + .025, .44, .49, T, Z1 + .06), 'bench_frame', bev=(.005, 1))
    k(BX(-1.6, 1.6, .44, .49, Z1, Z1 + .06), 'bench_frame', bev=(.005, 1))
    k(BX(-1.55, 1.55, PB_Y, PB_Y + .016, Z0, Z1), 'pegboard', bev=(.003, 1))
    holes = [(x, z) for x in frange(-1.485, 1.485, .09) for z in frange(Z0 + .05, Z1 - .04, .09)]
    k(dots_y(holes, PB_Y - .0012, .0045), 'frame_dark')
    k(BX(-1.55, 1.55, PB_Y - .003, PB_Y, Z1 - .03, Z1 - .012), 'bench_orange')
    # Ablage oben (Kleinteilekästen, Kartons)
    k(BX(-1.6, 1.6, .28, .5, Z1 + .06, Z1 + .08), 'bench_steel', bev=(.004, 1))
    for x in (-1.2, 0, 1.2): k(bar((x, .47, Z1 - .08), (x, .3, Z1 + .06), .02, .012, nh=(1, 0, 0)), 'bench_frame')
    for i in range(6):
        bx_ = -1.45 + i * .13
        bm = B(.12, .17, .09, bx_, .39, Z1 + .08); recess(bm, (0, 0, 1), .008, .07); k(bm, 'bench_bin' if i % 3 else 'bench_orange', bev=(.004, 1))
        k(B(.06, .003, .025, bx_, .304, Z1 + .13), 'paper')
    k(B(.36, .2, .16, .35, .39, Z1 + .08), 'cardboard', bev=(.006, 1)); k(B(.365, .06, .002, .35, .39, Z1 + .24), 'cash_band')
    k(B(.28, .18, .12, .72, .39, Z1 + .08), 'cardboard_d', bev=(.006, 1)); k(B(.2, .002, .08, .72, .299, Z1 + .1), 'paper')
    k(B(.3, .16, .1, 1.3, .39, Z1 + .08), 'case_od', bev=(.01, 2)); k(B(.08, .02, .015, 1.3, .305, Z1 + .15), 'latch')
    # Lampen-Ausleger: zwei Arme von den Pfostenköpfen nach vorn, Leuchtbalken quer über der Bank
    LY, LZ = -.22, 2.2
    for sx in (-1, 1):
        x = sx * 1.575
        k(B(.07, .07, .05, x, .465, Z1 + .06), 'frame_dark', bev=(.006, 1))
        k(bar((x, .45, Z1 + .085), (x, LY + .03, LZ + .03), .035, .025, nh=(1, 0, 0)), 'bench_frame', bev=(.004, 1))
        k(CY(.022, .05, (x, .45, Z1 + .085), 'X', seg=10), 'frame_dark')
        k(CY(.02, .05, (x, LY + .03, LZ + .03), 'X', seg=10), 'frame_dark')
    k(BX(-1.56, 1.56, LY - .07, LY + .07, LZ, LZ + .055), 'bench_orange', bev=(.012, 2))
    k(BX(-1.5, 1.5, LY - .05, LY + .05, LZ - .006, LZ), 'light_warm')
    for x in frange(-1.35, 1.35, .3): k(BX(x - .004, x + .004, LY - .055, LY + .055, LZ - .008, LZ - .004), 'frame_dark')
    k(tube([(1.575, .45, Z1 + .1), (1.5, .3, LZ + .06), (1.3, LY + .02, LZ + .056)], .006), 'rubber')
    k(tube([(1.6, .49, Z1 + .02), (1.62, .49, 1.6), (1.6, .49, T - .02), (1.53, .44, .6)], .006), 'rubber')
    mark('light_bench', (0, LY, LZ - .02), r, color='#ffe2a8', power=90, kind='spot', aim=json.dumps([0, -1, 0]))
    # ---- Waffenhalter: 6 Hakenpaare (gummierte Spitzen), Nummernschild je Platz
    for i in range(6):
        row, c = divmod(i, 2); xc, zc = HANG_X[c], HANG_Z[row]
        for dx in (-.3, .3):
            hx = xc + dx; hz = zc - .07
            k(B(.035, .006, .06, hx, PB_Y - .003, hz - .03), 'frame_dark', bev=(.002, 1))
            k(rod((hx, PB_Y, hz), (hx, .325, hz), .006, 5), 'gun_steel')
            k(rod((hx, .325, hz), (hx, .318, hz + .035), .006, 5), 'gun_steel')
            k(CY(.009, .03, (hx, .32, hz + .028), seg=6), 'bench_hook')
        tx = xc - .5 if c == 0 else xc + .5
        k(B(.05, .004, .035, tx, PB_Y - .004, zc - .17), 'paper', bev=(.001, 1))
        k(move(text_bm(str(i + 1), height=.022, font='din'), (tx, PB_Y - .0065, zc - .1525)), 'frame_dark')
        mark(f'm_hang_{i}', (xc, HANG_Y, zc), r, w=1.1, h=.4)
    # ---- Werkzeug in der Mittelspalte (x −0,17…0,17) und an den Rändern
    def peg(x, z, L=.05):
        k(rod((x, PB_Y, z), (x, PB_Y - L, z), .004, 6), 'chrome'); k(rod((x, PB_Y - L, z), (x, PB_Y - L - .005, z + .012), .004, 6), 'chrome')
    k(B(.3, .05, .016, 0, PB_Y - .025, 2.15), 'frame_dark', bev=(.003, 1))           # Schraubendreher-Leiste
    for i, (x, cl) in enumerate(((-.11, 'gun_orange'), (-.055, 'sign_red'), (0, 'hazard_y'), (.055, 'bench_bin'), (.11, 'bench_green'))):
        k(CY(.013, .1, (x, PB_Y - .025, 2.217), seg=8), cl, bev=(.004, 1)); k(CY(.004, .13, (x, PB_Y - .025, 2.1), seg=6), 'gun_steel')
    for i in range(5):                                                               # Maulschlüssel
        x = -.12 + i * .06; L = .12 + i * .02; zt = 1.98
        k(B(.016, .006, L, x, PB_Y - .008, zt - L), 'gun_steel', bev=(.002, 1))
        k(torus(.015 + i * .002, .005, at=(x, PB_Y - .008, zt + .012), seg=8, seg2=4, axis='Y'), 'gun_steel')
        k(B(.036 + i * .004, .006, .024, x, PB_Y - .008, zt - L - .02), 'gun_steel'); peg(x, zt + .012, .03)
    for s in (-1, 1):                                                                # Zange
        k(bar((-.06 + s * .022, PB_Y - .01, 1.48), (-.06 + s * .004, PB_Y - .01, 1.63), .013, .008), 'sign_red', bev=(.003, 1))
        k(bar((-.06 + s * .004, PB_Y - .01, 1.63), (-.06 - s * .006, PB_Y - .01, 1.69), .011, .008), 'gun_metal')
    k(CY(.008, .02, (-.06, PB_Y - .01, 1.63), 'Y', seg=8), 'gun_steel'); peg(-.08, 1.68); peg(-.04, 1.68)
    k(B(.035, .03, .16, .08, PB_Y - .02, 1.5), 'frame_dark', bev=(.006, 1)); k(CY(.006, .12, (.08, PB_Y - .02, 1.72), seg=6), 'gun_steel'); peg(.08, 1.7)   # Feile
    k(B(.18, .008, .22, 0, PB_Y - .006, 1.07), 'wood_d', bev=(.003, 1)); k(B(.16, .004, .18, 0, PB_Y - .012, 1.08), 'paper')   # Klemmbrett
    k(B(.06, .012, .025, 0, PB_Y - .013, 1.27), 'gun_steel', bev=(.003, 1)); peg(0, 1.31)
    for i in range(5): k(B(.12, .002, .006, 0, PB_Y - .0145, 1.22 - i * .028), 'frame_dark')
    # linker Rand: Hammer + Fäustel; rechter Rand: Maßband, Putzstock-Satz, Akkuschrauber
    k(B(.03, .024, .3, -1.43, PB_Y - .02, 1.25), 'wood', bev=(.006, 1)); k(B(.032, .026, .08, -1.43, PB_Y - .02, 1.25), 'rubber', bev=(.006, 1))
    k(B(.13, .032, .036, -1.43, PB_Y - .02, 1.55), 'gun_metal', bev=(.005, 1)); peg(-1.47, 1.53); peg(-1.39, 1.53)
    k(B(.028, .022, .26, -1.43, PB_Y - .02, 1.75), 'gun_wood', bev=(.006, 1)); k(CY(.03, .1, (-1.43, PB_Y - .02, 2.03), 'X', seg=10), 'sign_red', bev=(.005, 1)); peg(-1.47, 2.0); peg(-1.39, 2.0)
    k(B(.07, .035, .07, 1.43, PB_Y - .02, 1.15), 'hazard_y', bev=(.01, 2)); k(CY(.018, .006, (1.43, PB_Y - .04, 1.185), 'Y'), 'frame_dark'); peg(1.43, 1.24)
    for j, dx in enumerate((-.03, -.01, .01, .03)): k(CY(.004, .5 - j * .05, (1.43 + dx, PB_Y - .015, 1.6 + j * .02), seg=6), 'brass' if j % 2 else 'gun_steel')
    k(B(.1, .02, .012, 1.43, PB_Y - .02, 1.88), 'frame_dark'); peg(1.43, 1.9)
    k(B(.06, .06, .12, 1.43, PB_Y - .04, 2.0), 'gun_orange', bev=(.01, 2)); k(B(.055, .09, .05, 1.43, PB_Y - .06, 2.12), 'gun_orange', bev=(.01, 2))
    k(B(.065, .05, .04, 1.43, PB_Y - .04, 1.96), 'frame_dark', bev=(.006, 1))
    # ---- auf der Platte (Leon 02.12.2026: aufgeräumt): Tablett-Feld links, Matte + Schraubstock Mitte, Mod-Schale, Ablage rechts
    tx, ty = TRAY_AT
    for (sx, sy, x, y) in ((.94, .012, tx, ty - .25), (.94, .012, tx, ty + .25), (.012, .5, tx - .47, ty), (.012, .5, tx + .47, ty)):   # aufgemalter Rahmen
        k(B(sx, sy, .0012, x, y, T), 'hazard_y')
    for i in range(7): k(B(.05, .012, .0013, tx - .3 + i * .1, ty - .275, T), 'frame_dark' if i % 2 else 'hazard_y')
    k(move(text_bm('PARTS TRAY', height=.032, font='din'), (tx + .3, ty - .31, T + .0008)), 'paint_w')
    for sx in (-1, 1):                                                                               # Anschlagwinkel hinten
        k(BX(tx + sx * .43 - .025, tx + sx * .43 + .025, ty + .232, ty + .27, T, T + .03), 'bench_steel', bev=(.004, 1))
    k(B(1.0, .42, .005, 0, -.24, T), 'bench_mat', bev=(.002, 1))
    k(dots_z([(x, -.24) for x in frange(-.4, .4, .1)], T + .0055, .001, .19), 'paint_w')
    k(dots_z([(0, y) for y in (-.42, -.06)], T + .0055, .45, .001), 'paint_w')
    vy = .12                                                                         # Schraubstock
    k(B(.18, .2, .025, 0, vy, T), 'bench_vise', bev=(.006, 1)); k(CY(.085, .025, (0, vy, T + .0375)), 'bench_vise', bev=(.005, 1))
    k(B(.12, .26, .07, 0, vy - .01, T + .05), 'bench_vise', bev=(.012, 2))
    k(B(.19, .07, .1, 0, vy + .09, T + .1), 'bench_vise', bev=(.012, 2)); k(B(.19, .07, .09, 0, vy - .06, T + .1), 'bench_vise', bev=(.012, 2))
    k(B(.18, .012, .05, 0, vy + .05, T + .15), 'gun_steel'); k(B(.18, .012, .05, 0, vy - .02, T + .15), 'gun_steel')
    k(dots_y([(x, T + .175) for x in frange(-.08, .08, .02)], vy - .0265, .003, .02), 'frame_dark')
    k(B(.1, .06, .03, 0, vy + .1, T + .2), 'gun_steel', bev=(.006, 1))
    k(CY(.014, .16, (0, vy - .14, T + .135), 'Y', seg=8), 'gun_steel'); k(CY(.006, .22, (0, vy - .2, T + .135), 'X', seg=6), 'gun_steel')
    for x in (-.11, .11): k(CY(.013, .02, (x, vy - .2, T + .135), 'X', seg=8), 'gun_steel')
    for x in (-.07, .07): k(CY(.012, .012, (x, vy, T + .006), seg=8), 'gun_steel')
    # Mod-Schale: orange Spritzguss, 3 × 2 Mulden (m_mod_0..5), Schild „MODS“
    mx, my = MOD_AT; cw = .13
    k(B(3 * cw + .03, 2 * cw + .03, .012, mx, my, T), 'bench_orange', bev=(.004, 2))
    for i in range(6):
        c, rw = i % 3, i // 3; x = mx + (c - 1) * cw; y = my + (.5 - rw) * cw
        bm = B(cw - .008, cw - .008, .045, x, y, T + .01); recess(bm, (0, 0, 1), .007, .036); k(bm, 'bench_orange', bev=(.004, 1))
        k(B(cw - .024, cw - .024, .002, x, y, T + .02), 'mod_foam' if 'mod_foam' in PAL else 'frame_dark')
        mark(f'm_mod_{i}', (x, y, T + .022), r)
    k(B(.1, .004, .03, mx, my - cw - .0035, T + .032), 'paper', bev=(.001, 1))
    k(move(text_bm('MODS', height=.02, font='din'), (mx, my - cw - .0058, T + .047)), 'frame_dark')
    # Ablage rechts: Stahlplatte bleibt (fertige Waffen/abgenommene Mods), Lappen + Ölflasche als einzige Kleinteile
    k(CY(.025, .12, (1.45, .36, T + .06), seg=10), 'gun_metal', bev=(.004, 1)); k(CY(.008, .04, (1.45, .36, T + .14), seg=8, r2=.004), 'bench_orange')
    for i in range(4): k(CY(.004, .012, (.25 + i * .05, -.02 - (i % 2) * .03, T + .006), seg=6), 'gun_steel')
    mark('m_tray', (TRAY_AT[0], TRAY_AT[1], T + .0015), r, w=.92, d=.48); mark('m_vise', (0, -.24, T + .005), r); mark('m_out', (1.185, -.17, T + .008), r); mark('m_empty', (EMPTY_AT[0], EMPTY_AT[1], .043), r, rz=PI / 2, h=round(T - .2 - .043, 3))
    mark('m_tote', TOTE_AT, r, w=1.2, d=.58)
    body = k.done('p_workbench.body', r)
    # ---- Physik
    colx(r, -1.6, 1.6, -.5, .5, T - .09, T + .003)                          # Platte
    colx(r, -1.57, -1.49, -.47, .47, 0, T - .09)                            # linke Beine (Fach für die Sammelkiste bleibt frei)
    colx(r, -.26, -.18, -.47, .47, 0, T - .09)                              # mittlere Beine
    colx(r, -.19, .47, -.42, .42, 0, .043)                                  # Leergut-Fach (Boden)
    colx(r, .47, .52, -.43, .43, 0, T - .09)                                # Trennwand
    colx(r, 1.49, 1.57, -.47, .47, 0, T - .09)                              # rechte Beine
    colx(r, .52, 1.53, .4, .45, 0, T - .09)                                 # Rückwand Fächer
    for zb in BAY_Z: colx(r, .53, 1.5, -.42, .4, zb - .014, zb)             # Fachböden (Tabletts liegen fest darauf)
    colx(r, -1.5, -.26, .41, .45, .1, .17)                                  # hintere Fußstrebe
    colx(r, -1.6, 1.6, .44, .5, T, Z1 + .08)                                # Lochwand
    colx(r, -1.6, 1.6, .28, .5, Z1 + .06, Z1 + .26)                         # Ablage oben
    colx(r, -.11, .11, vy - .1, vy + .14, T, T + .22)                       # Schraubstock
    colx(r, -1.6, 1.6, LY - .07, LY + .07, LZ - .01, LZ + .06)              # Leuchtbalken
    return r

# ================================================================ p_packlow
def pallet_low(k, x, y, z=0.0):
    for py in (-.33, 0, .33): k(B(1.2, .1, .022, x, y + py, z), 'wood_d', bev=(.004, 1))

def build_packlow():
    r = root('p_packlow', kind='pack', w=2.0, d=1.25, top=.30); k = Kit('pl'); H = .30; rnd = random.Random(5)
    X0, X1 = -1.0, .36
    # ---- Rollentisch: Rahmen (orange Seitenwangen), 13 Rollen, Füße, Endanschlag links, Warnstreifen
    for y in (-.45, .45):
        k(BX(X0, X1, y - .025, y + .025, H - .09, H - .005), 'bench_orange', bev=(.006, 2))
        for x in frange(X0 + .08, X1 - .05, .105): k(CY(.009, .01, (x, y + math.copysign(.026, y), H - .035), 'Y', seg=6), 'frame_dark')
    for x in (X0 + .04, (X0 + X1) / 2, X1 - .04):
        for y in (-.43, .43):
            k(B(.05, .05, H - .1, x, y, .02), 'bench_frame', bev=(.005, 1)); k(B(.09, .09, .012, x, y, .008), 'bench_frame', bev=(.003, 1))
            k(CY(.03, .01, (x, y, .004), seg=10), 'rubber')
        k(B(.04, .86, .04, x, 0, .08), 'bench_frame', bev=(.004, 1))
    k(bar((X0 + .04, -.43, .1), ((X0 + X1) / 2, .43, H - .1), .035, .02, nh=(0, 0, 1)), 'bench_frame')
    k(bar(((X0 + X1) / 2, -.43, H - .1), (X1 - .04, .43, .1), .035, .02, nh=(0, 0, 1)), 'bench_frame')
    for x in frange(X0 + .07, X1 - .05, .105):
        k(CY(.025, .86, (x, 0, H - .025), 'Y', seg=12), 'steel_grey', bev=(.004, 1))
        for y in (-.432, .432): k(CY(.012, .01, (x, y, H - .025), 'Y', seg=8), 'frame_dark')
    k(BX(X0 - .02, X0 + .03, -.45, .45, H - .04, H + .07), 'bench_orange', bev=(.008, 2))         # Endanschlag (links)
    for i, yy in enumerate(frange(-.42, .42, .12)):
        k(BX(X0 - .021, X0 - .019, yy - .03, yy + .03, H - .03, H + .06), 'hazard_k' if i % 2 else 'hazard_y')
    for x in (X0 + .3, X1 - .3):
        k(B(.3, .004, .03, x, -.476, H - .06), 'hazard_y'); k(B(.06, .005, .03, x, -.476, H - .06), 'hazard_k')
    k(B(.12, .004, .05, -.33, -.476, H - .075), 'paper'); k(dots_y([(-.37 + i * .012, H - .05) for i in range(7)], -.4785, .003, .015), 'frame_dark')
    # flache Kartonzuschnitte unter dem Rollentisch
    for i in range(4): k(B(1.1 - i * .03, .7, .012, -.32 + i * .01, rnd.uniform(-.02, .02), .1 + i * .013), 'cardboard' if i % 2 else 'cardboard_d', bev=(.002, 1))
    # ---- Stehtisch rechts (0,45…1,0 × −0,6…0,6, Platte 0,95)
    TX0, TX1, TT = .45, 1.0, .95
    k(BX(TX0, TX1, -.6, .6, TT - .035, TT), 'wood', bev=(.006, 1)); k(BX(TX0 - .004, TX1 + .004, -.604, .604, TT - .045, TT - .035), 'bench_steel', bev=(.003, 1))
    for x in (TX0 + .03, TX1 - .03):
        for y in (-.57, .57):
            k(B(.04, .04, TT - .06, x, y, .015), 'bench_frame', bev=(.005, 1)); k(CY(.028, .01, (x, y, .005), seg=10), 'rubber')
    k(BX(TX0 + .01, TX1 - .01, -.58, .58, .22, .24), 'wood_d', bev=(.004, 1))
    for y in (-.57, .57): k(BX(TX0 + .05, TX1 - .05, y - .015, y + .015, TT - .12, TT - .06), 'bench_frame')
    # untere Ablage: Klebebandrollen, Stretchfolie liegend, Etikettenrollen, Kartons
    for i, (x, y) in enumerate(((.58, -.42), (.58, -.3), (.7, -.42))):
        k(CY(.055, .048, (x, y, .264), seg=14), 'cash_band', bev=(.004, 1)); k(CY(.038, .05, (x, y, .265), seg=12), 'cardboard_d')
    k(CY(.06, .45, (.75, .1, .3), 'Y', seg=14), 'bench_film', bev=(.006, 1)); k(CY(.022, .47, (.75, .1, .3), 'Y', seg=8), 'cardboard')
    k(B(.38, .3, .2, .72, .4, .24), 'cardboard', bev=(.006, 1)); k(B(.385, .06, .002, .72, .4, .44), 'cash_band')
    # Waage (vorn): Plattform + Anzeige
    wx, wy = .68, -.32
    k(B(.32, .3, .04, wx, wy, TT), 'paint_w', bev=(.008, 2)); k(B(.29, .27, .012, wx, wy, TT + .04), 'gun_steel', bev=(.004, 1))
    k(bar((wx + .19, wy - .06, TT + .01), (wx + .19, wy - .06, TT + .2), .06, .03, nh=(1, 0, 0)), 'paint_w', bev=(.006, 1))
    k(B(.004, .05, .025, wx + .174, wy - .06, TT + .15), 'bench_lcd')
    for j in range(3): k(CY(.006, .006, (wx + .173, wy - .085 + j * .025, TT + .12), 'X', seg=8), 'bench_green' if j == 0 else 'frame_dark')
    # Klebebandabroller (Handabroller) mitte
    gx, gy, gz = .62, .05, TT
    k(B(.05, .16, .03, gx, gy, gz), 'frame_dark', bev=(.006, 1))
    k(bar((gx, gy - .03, gz + .02), (gx, gy - .04, gz + .17), .032, .03), 'sign_red', bev=(.006, 1))
    k(CY(.062, .052, (gx, gy + .065, gz + .1), 'X', seg=14), 'cash_band', bev=(.004, 1)); k(CY(.04, .054, (gx, gy + .065, gz + .1), 'X', seg=12), 'cardboard_d')
    k(B(.054, .01, .05, gx, gy + .135, gz + .03), 'gun_steel'); k(dots_y([(gx - .02 + i * .01, gz + .055) for i in range(5)], gy + .129, .003), 'frame_dark')
    # Etikettendrucker hinten
    px, py = .78, .35
    k(B(.22, .24, .15, px, py, TT), 'paint_w', bev=(.014, 2)); k(B(.226, .246, .03, px, py, TT + .12), 'frame_dark', bev=(.006, 1))
    k(B(.12, .01, .006, px, py - .122, TT + .07), 'frame_dark'); k(B(.08, .07, .002, px - .02, py - .155, TT + .07), 'paper')
    k(B(.06, .004, .035, px - .06, py - .122, TT + .02), 'screen'); k(CY(.008, .006, (px + .06, py - .123, TT + .04), 'Y', seg=8), 'bench_green')
    k(tube([(px + .08, py + .12, TT + .03), (px + .1, py + .2, TT + .02), (TX1 - .03, .57, TT - .1), (TX1 - .03, .57, .3)], .005), 'rubber')
    # Klemmbrett, Cuttermesser, Marker, Etiketten-Stapel
    k(B(.2, .27, .008, .58, .22, TT), 'wood_d', bev=(.003, 1)); k(B(.17, .22, .003, .58, .21, TT + .008), 'paper')
    for i in range(5): k(B(.12, .006, .001, .57, .27 - i * .03, TT + .011), 'frame_dark')
    k(B(.025, .1, .015, .9, -.05, TT), 'hazard_y', bev=(.005, 1)); k(B(.012, .02, .003, .9, -.11, TT + .006), 'gun_steel')
    k(CY(.007, .12, (.9, .1, TT + .007), 'Y', seg=8), 'frame_dark')
    for i in range(4): k(B(.1, .06, .003, .5 + i * .003, -.1 + i * .004, TT + i * .003), 'paper')
    # Stretchfolien-Abroller am rechten Tischrand (stehende Rolle auf Dorn)
    sx_, sy_ = 1.02, -.42
    k(B(.06, .06, .02, sx_ - .02, sy_, TT - .1), 'bench_frame'); k(CY(.01, .58, (sx_, sy_, TT + .12), seg=8), 'gun_steel')
    k(CY(.06, .42, (sx_, sy_, TT + .15), seg=16), 'bench_film', bev=(.006, 1)); k(CY(.024, .44, (sx_, sy_, TT + .15), seg=10), 'cardboard')
    k(plate([(0, 0), (.1, -.03), (.13, .3), (0, .3)], (sx_ - .055, sy_ - .02, TT - .07), (0, -1, 0), (0, 0, 1), (-1, 0, 0), 0), 'bench_film')
    mark('m_case', (-.33, 0, H), r, w=1.3, d=.8, clear=1.7)
    k.done('p_packlow.body', r)
    colx(r, X0 - .02, X1, -.475, .475, 0, H)                         # Rollentisch (Auflage = Oberkante 0,30)
    colx(r, X0 - .02, X0 + .03, -.45, .45, H, H + .07)              # Endanschlag
    colx(r, TX0 - .005, TX1 + .005, -.605, .605, TT - .045, TT)     # Tischplatte
    colx(r, TX0 + .01, TX1 - .01, -.59, .59, 0, TT - .045)          # Unterbau Tisch
    colx(r, .78 - .11, .78 + .11, .35 - .12, .35 + .12, TT, TT + .15)
    return r

# ================================================================ p_tote
TW0, TD0, TW1, TD1, TH = 1.13, .51, 1.20, .58, .38        # außen unten / oben, Höhe

def build_tote():
    r = root('p_tote', kind='tote', w=TW1, d=TD1, h=TH); k = Kit('tote'); rnd = random.Random(3)
    tb, ti = .035, .014                                      # Bodenstärke, Wandstärke
    def wall_pt(sx, sy, z, inset=0.0):                        # Punkt auf der Außenwand (sx, sy ∈ [−1, 1])
        f = z / TH; w = TW0 + (TW1 - TW0) * f - 2 * inset; d = TD0 + (TD1 - TD0) * f - 2 * inset
        return Vector((sx * w / 2, sy * d / 2, z))
    # Wanne: außen unten → außen oben (unter dem Rand) → Rand → innen oben → innen unten
    rings = [rrect(TW0 - .02, TD0 - .02, 0, .035, 3), rrect(TW0, TD0, .012, .045, 3),
             rrect(TW0 + (TW1 - TW0) * .88, TD0 + (TD1 - TD0) * .88, TH * .88, .05, 3),
             rrect(TW1 + .02, TD1 + .02, TH * .88, .055, 3), rrect(TW1 + .02, TD1 + .02, TH - .01, .055, 3),
             rrect(TW1 + .008, TD1 + .008, TH, .05, 3), rrect(TW1 - 2 * ti, TD1 - 2 * ti, TH, .04, 3),
             rrect(TW0 - 2 * ti, TD0 - 2 * ti, tb, .03, 3)]
    k(loft(rings, cap0=True, cap1=True), 'bench_tote')
    # Rippen außen an den Längsseiten (schräg mit der Wand), Verstärkungsband, Stapelfüße
    for sy in (-1, 1):
        for fx in (-.78, -.5, -.24, .24, .5, .78) if sy > 0 else (-.78, -.5, .5, .78):
            p0 = wall_pt(fx, sy, .03); p1 = wall_pt(fx, sy, TH * .86)
            o = Vector((0, sy * .008, 0))
            k(bar(p0 + o, p1 + o, .022, .016, nh=(0, sy, 0)), 'bench_tote_d', bev=(.004, 1))
    for sx in (-1, 1):
        for sy in (-1, 1):
            k(B(.1, .07, .02, sx * (TW0 / 2 - .07), sy * (TD0 / 2 - .055), -.0), 'bench_tote_d', bev=(.006, 1))
    # Grifflöcher an den Stirnseiten (dunkle Aussparung außen + innen, Griffleiste)
    for sx in (-1, 1):
        xo = wall_pt(sx, 0, .3).x; xi = xo - sx * ti
        for xx, nx in ((xo + sx * .0015, sx), (xi - sx * .0015, -sx)):
            pts = [(px_ * 1.0, pz_) for px_, pz_ in [(.11 * math.copysign(1, math.cos(a)) + .028 * math.cos(a), .028 * math.sin(a)) for a in [i * 2 * PI / 12 for i in range(12)]]]
            k(plate(pts, (xx, 0, .3), (0, 1, 0), (0, 0, 1), (nx, 0, 0), 0), 'rubber')
        k(bar((xo + sx * .006, -.15, .255), (xo + sx * .006, .15, .255), .02, .012, nh=(sx, 0, 0)), 'bench_tote_d', bev=(.004, 1))
    # Etikettenfeld vorn: Rahmen, Papier mit Strichcode und Farbstreifen, Kratzer
    fy = wall_pt(0, -1, .22).y - .002
    k(plate([(-.17, -.07), (.17, -.07), (.17, .07), (-.17, .07)], (0, fy, .22), (1, 0, 0), (0, 0, 1), (0, -1, 0), .002), 'bench_tote_d')
    k(plate([(-.15, -.055), (.15, -.055), (.15, .055), (-.15, .055)], (0, fy - .0025, .22), (1, 0, 0), (0, 0, 1), (0, -1, 0), 0), 'paper')
    k(plate([(-.15, .03), (.15, .03), (.15, .055), (-.15, .055)], (0, fy - .003, .22), (1, 0, 0), (0, 0, 1), (0, -1, 0), 0), 'sign_y')
    k(dots_y([(-.12 + i * .011, .185) for i in range(16) if i % 3 != 2], fy - .0032, .0035, .022), 'frame_dark')
    k(move(text_bm('PARTS', height=.016, font='din'), (.09, fy - .0034, .2625)), 'frame_dark')
    k(move(text_bm('C&C 07', height=.045, width=.3, font='impact'), (0, wall_pt(0, -1, .085).y - .0015, .085)), 'paint_w')
    for sy in (-1, 1):
        for i in range(5):
            fx = rnd.uniform(-.85, .85); z = rnd.uniform(.05, .32); p = wall_pt(fx, sy, z) + Vector((0, sy * .0025, 0))
            a = rnd.uniform(-.5, .5); L = rnd.uniform(.03, .08)
            k(plate([(-L, -.0015), (L, -.0015), (L, .0015), (-L, .0015)], p, (math.cos(a), 0, math.sin(a)), (-math.sin(a), 0, math.cos(a)), (0, sy, 0), 0), 'bench_tote_d')
    # Innenboden: Rippen-Muster
    for x in frange(-.45, .45, .15): k(BX(x - .006, x + .006, -.2, .2, tb, tb + .006), 'bench_tote_d')
    mark('m_inside', (0, 0, tb), r, w=TW0 - 2 * ti, d=TD0 - 2 * ti, h=TH - tb)
    for nm, sx in (('m_grip_l', -1), ('m_grip_r', 1)): mark(nm, (wall_pt(sx, 0, .3).x, 0, .3), r, rz=(PI / 2 if sx > 0 else -PI / 2))
    mark('m_pour', (0, -(TD1 / 2 + .02), TH), r, w=TW1)
    k.done('p_tote.body', r)
    colx(r, -TW0 / 2, TW0 / 2, -TD0 / 2, TD0 / 2, 0, tb)                                   # Boden
    colx(r, -TW1 / 2, TW1 / 2, -TD1 / 2 - .01, -TD1 / 2 + .025, 0, TH)                    # Wand vorn
    colx(r, -TW1 / 2, TW1 / 2, TD1 / 2 - .025, TD1 / 2 + .01, 0, TH)                      # Wand hinten
    colx(r, -TW1 / 2 - .01, -TW1 / 2 + .025, -TD1 / 2, TD1 / 2, 0, TH)                    # Wand links
    colx(r, TW1 / 2 - .025, TW1 / 2 + .01, -TD1 / 2, TD1 / 2, 0, TH)                      # Wand rechts
    return r

# ================================================================ p_returns – Leergut-Rückgabe (Gitterbox)
# Verzinkte Gitterbox 1,0 × 0,75 × 0,85 m auf Kufen mit gepressten Füßen, gelbe Winkel-Eckpfosten mit Stapelkegeln, Drahtgitter-Wände,
# Wellblechboden, vordere Klappe (halbe Höhe) 150° nach vorn heruntergeklappt und an zwei Ketten gehalten, Schild „EMPTIES RETURN“ über der
# Rückwand mit Pfand-Hinweis. Marken: m_in (Einwurf oben, w/d), m_pile (Boden innen, w/d/h: dort stapelt das Spiel die leeren Tabletts).
PAL.update({
    'bench_galv':  ('#8d949a', .42, .8),    # verzinkter Stahl
    'bench_wire':  ('#a3a9ae', .38, .85),   # Drahtgitter
    'bench_ylw':   ('#e3ad17', .55, .15),   # gelbe Eckpfosten
    'bench_rust':  ('#7b3f1c', .95, 0),     # Rost, Rostfahnen
})
RW, RD, RH = 1.0, .75, .85      # außen Breite × Tiefe × Höhe (ohne Schild)
RZF = .165                       # Oberkante Wellblechboden
RFH = .485                       # Scharnierlinie der Frontklappe (halbe Höhe)
RFL = RH - RFH                   # Klappenlänge
RFA = math.radians(150)          # Klappe 150° nach vorn heruntergeklappt (halb offen, Ketten halten sie)
RSIGN = 1.21                     # Oberkante Schild

def build_returns():
    r = root('p_returns', kind='returns', w=RW, d=RD, h=RH); k = Kit('ret'); rnd = random.Random(21)
    X0, X1, Y0, Y1 = -RW / 2, RW / 2, -RD / 2, RD / 2
    WS, wt = .05, .0032                                                            # Maschenweite, halbe Drahtstärke
    # ---- Kufen (Flachstahl längs) mit je drei gepressten Füßen, Nieten
    for y in (Y0 + .05, Y1 - .05):
        sy = -1 if y < 0 else 1
        k(BX(X0 + .01, X1 - .01, y - .035, y + .035, 0, .014), 'bench_galv', bev=(.003, 1))
        for x in (X0 + .07, 0, X1 - .07):
            bm = BX(x - .055, x + .055, y - .045, y + .045, .014, .128); recess(bm, (0, sy, 0), .014, .007); k(bm, 'bench_galv', bev=(.005, 1))
            for dx in (-.03, .03): k(CY(.006, .004, (x + dx, y + sy * .0465, .1), 'Y', seg=6), 'frame_dark')
        if y < 0: k(dots_y([(rnd.uniform(-.4, .4), .007) for _ in range(5)], y - .0355, .02, .004), 'bench_rust')
    # ---- Bodenrahmen (Rechteckrohr) und Wellblechboden
    k(BX(X0, X1, Y0, Y0 + .04, .125, .17), 'bench_galv', bev=(.004, 1)); k(BX(X0, X1, Y1 - .04, Y1, .125, .17), 'bench_galv', bev=(.004, 1))
    k(BX(X0, X0 + .04, Y0 + .04, Y1 - .04, .125, .17), 'bench_galv', bev=(.004, 1)); k(BX(X1 - .04, X1, Y0 + .04, Y1 - .04, .125, .17), 'bench_galv', bev=(.004, 1))
    k(BX(X0 + .035, X1 - .035, Y0 + .035, Y1 - .035, .145, .155), 'bench_galv')
    for x in frange(-.42, .42, .06): k(BX(x - .012, x + .012, Y0 + .04, Y1 - .04, .155, RZF), 'bench_galv')
    # Gebrauchsspuren am Boden: Rostflecken, Etiketten-Fetzen, Klebebandrest
    for i, (x, y, rr_) in enumerate(((-.3, .15, .05), (.22, -.2, .035), (.35, .22, .045), (-.12, -.25, .03), (.05, .05, .025))):
        k(disc(rr_, RZF + .0006, 9, x, y, .8, .35, seed=40 + i), 'bench_rust')
    k(dots_z([(.28, .02), (-.36, -.12)], RZF + .0008, .035, .022, [.4, -.7]), 'paper')
    k(dots_z([(-.05, .26)], RZF + .0009, .06, .009, [.2]), 'cash_band')
    # ---- Eckpfosten: gelbe Winkelprofile, Stapelkegel oben, abgeplatzte Farbe und Rostfahnen
    for sx in (-1, 1):
        for sy in (-1, 1):
            cx, cy = sx * RW / 2, sy * RD / 2
            k(BX(cx - sx * .065, cx, cy - sy * .008, cy, .125, RH), 'bench_ylw', bev=(.003, 1))
            k(BX(cx - sx * .008, cx, cy - sy * .065, cy, .125, RH), 'bench_ylw', bev=(.003, 1))
            k(BX(cx - sx * .07, cx, cy - sy * .07, cy, RH - .01, RH), 'bench_galv', bev=(.003, 1))                        # Kopfplatte
            k(CY(.021, .045, (cx - sx * .034, cy - sy * .034, RH + .0225), seg=10, r2=.011), 'bench_galv', bev=(.003, 1))  # Stapelkegel
            if sy < 0:   # Vorderseite: Niete, abgeplatzte Farbe, Rostfahne unter dem Niet
                for z in (.2, .5, .78): k(CY(.006, .004, (cx - sx * .035, cy - .0005, z), 'Y', seg=6), 'gun_steel')
                k(dots_y([(cx - sx * .035 + rnd.uniform(-.018, .018), rnd.uniform(.25, .8)) for _ in range(4)], cy - .0006, .006, .009), 'bench_galv')
                k(dots_y([(cx - sx * .03, .17)], cy - .0007, .004, .03), 'bench_rust')
    # ---- obere Rahmenrohre (hinten, links, rechts), Mittelriegel vorn mit Scharnieren
    k(BX(X0 + .05, X1 - .05, Y1 - .03, Y1, RH - .03, RH), 'bench_galv', bev=(.004, 1))
    k(BX(X0, X0 + .03, Y0 + .05, Y1 - .05, RH - .03, RH), 'bench_galv', bev=(.004, 1)); k(BX(X1 - .03, X1, Y0 + .05, Y1 - .05, RH - .03, RH), 'bench_galv', bev=(.004, 1))
    k(BX(X0 + .05, X1 - .05, Y0, Y0 + .03, RFH - .035, RFH - .01), 'bench_galv', bev=(.004, 1))
    for x in (-.33, 0, .33):
        k(CY(.011, .07, (x, Y0 - .004, RFH - .005), 'X', seg=10), 'bench_galv', bev=(.002, 1))
        k(B(.05, .012, .03, x, Y0 - .002, RFH - .04), 'bench_galv', bev=(.002, 1))
    # ---- Drahtgitter (senkrechte Drähte außen, waagerechte innen), Versteifungen
    def grid_y(x0, x1, z0, z1, y, inn):                                            # Wand in der x-z-Ebene bei y; inn = Richtung nach innen
        for x in frange(x0, x1, WS): k(BX(x - wt, x + wt, y - wt, y + wt, z0, z1), 'bench_wire')
        for z in frange(z0 + .03, z1 - .015, WS): k(BX(x0 - .01, x1 + .01, y + inn * .0062 - wt, y + inn * .0062 + wt, z - wt, z + wt), 'bench_wire')
    def grid_x(y0, y1, z0, z1, x, inn):                                            # Wand in der y-z-Ebene bei x
        for y in frange(y0, y1, WS): k(BX(x - wt, x + wt, y - wt, y + wt, z0, z1), 'bench_wire')
        for z in frange(z0 + .03, z1 - .015, WS): k(BX(x + inn * .0062 - wt, x + inn * .0062 + wt, y0 - .01, y1 + .01, z - wt, z + wt), 'bench_wire')
    grid_y(X0 + .05, X1 - .05, .17, RH - .03, Y1 - .015, -1)                        # hinten
    grid_x(Y0 + .05, Y1 - .05, .17, RH - .03, X0 + .015, 1)                         # links
    grid_x(Y0 + .05, Y1 - .05, .17, RH - .03, X1 - .015, -1)                        # rechts
    grid_y(X0 + .05, X1 - .05, .17, RFH - .035, Y0 + .015, 1)                       # vorn unten (fest)
    for x in (-.2, .2): k(BX(x - .016, x + .016, Y1 - .006, Y1 + .002, .17, RH - .03), 'bench_galv', bev=(.002, 1))
    for sx in (-1, 1): k(BX(sx * (RW / 2 - .006), sx * (RW / 2 + .002), -.016, .016, .17, RH - .03), 'bench_galv', bev=(.002, 1))
    # Delle im rechten Seitengitter (verbogene Drähte) + Rost an Kreuzungen
    k(rod((X1 - .012, -.1, .4), (X1 - .03, -.06, .46), .0035, 5), 'bench_wire'); k(rod((X1 - .03, -.06, .46), (X1 - .012, -.02, .52), .0035, 5), 'bench_wire')
    k(dots_y([(rnd.uniform(-.4, .4), rnd.uniform(.2, .8)) for _ in range(10)], Y1 - .0185, .005, .005), 'bench_rust')
    # ---- Frontklappe: eigener Rahmen + Gitter, um RFA nach vorn heruntergeklappt (Scharnier bei RFH)
    hinge = Vector((0, Y0 - .004, RFH - .005))
    def fl(bm): R(bm, RFA, 'X'); return move(bm, hinge)
    FW = RW / 2 - .07
    k(fl(CY(.012, 2 * FW, (0, 0, 0), 'X', seg=10)), 'bench_galv', bev=(.002, 1))
    for xs in (-FW, FW): k(fl(BX(xs - .015, xs + .015, -.015, .015, 0, RFL)), 'bench_galv', bev=(.004, 1))
    k(fl(BX(-FW, FW, -.015, .015, RFL - .03, RFL)), 'bench_galv', bev=(.004, 1))
    for x in frange(-FW + .04, FW - .04, WS): k(fl(BX(x - wt, x + wt, -wt, wt, .01, RFL - .02)), 'bench_wire')
    for z in frange(.045, RFL - .04, WS): k(fl(BX(-FW, FW, .0062 - wt, .0062 + wt, z - wt, z + wt)), 'bench_wire')
    # Innenseite der Klappe (zeigt jetzt schräg nach vorn oben): gelbes Schild, Text oben = zum Scharnier
    k(fl(BX(-.25, .25, .0095, .0135, .06, .3)), 'sign_y', bev=(.002, 1))
    for (a, b, c, d) in ((-.25, .25, .06, .072), (-.25, .25, .288, .3), (-.25, -.238, .06, .3), (.238, .25, .06, .3)):
        k(fl(BX(a, b, .0135, .0147, c, d)), 'hazard_k')
    def flap_text(s, h, z, font='din', mat='hazard_k'):
        bm = text_bm(s, height=h, width=.44, font=font, res=1); R(bm, PI, 'X'); k(fl(move(bm, (0, .0152, z))), mat)
    flap_text('EMPTY TRAYS ONLY', .042, .125, 'impact'); flap_text('LEERE TABLETTS · NO WEAPONS', .026, .19)
    flap_text('PICK-UP WITH NEXT DELIVERY', .024, .245)
    for x in (-.22, .22):
        for z in (.085, .275): k(fl(CY(.006, .004, (x, .0155, z), 'Y', seg=6)), 'gun_steel')
    # Ketten: vom Eckpfosten oben zur Klappenspitze (halten sie bei 150°)
    tip = lambda xs: Vector((xs, Y0 - .004 - math.sin(RFA) * (RFL - .015), RFH - .005 + math.cos(RFA) * (RFL - .015)))
    for sx in (-1, 1):
        a = Vector((sx * (RW / 2 - .035), Y0 - .002, .66)); b = tip(sx * (FW - .002)); n = 9
        for i in range(n + 1):
            p = a.lerp(b, i / n) - Vector((0, .012 * math.sin(math.pi * i / n), 0))
            k(torus(.0105, .0028, at=tuple(p), seg=6, seg2=3, axis='X' if i % 2 else 'Y'), 'gun_steel')
        k(B(.02, .012, .03, sx * (RW / 2 - .035), Y0 - .006, .645), 'bench_galv', bev=(.002, 1))   # Ösenblech
    # ---- Schild über der Rückwand: „EMPTIES RETURN“, „LEERGUT · DEPOSIT“, Pfand-Band
    for x in (-.38, .38):
        k(BX(x - .015, x + .015, Y1 - .03, Y1 - .012, RH - .06, RSIGN - .02), 'bench_galv', bev=(.003, 1))
        k(B(.036, .004, .012, x, Y1 - .033, RH - .02), 'rubber')                                       # Kabelbinder
    yF = Y1 - .05
    k(BX(-.47, .47, yF, yF + .016, .9, RSIGN), 'sign_y', bev=(.004, 1))
    for (a, b, c, d) in ((-.455, .455, RSIGN - .018, RSIGN - .008), (-.455, -.445, .985, RSIGN - .008), (.445, .455, .985, RSIGN - .008)):
        k(BX(a, b, yF - .0012, yF, c, d), 'hazard_k')
    k(move(text_bm('EMPTIES RETURN', height=.078, width=.8, font='impact'), (0, yF - .002, 1.122)), 'hazard_k')
    k(move(text_bm('LEERGUT  ·  DEPOSIT', height=.042, width=.6, font='din'), (0, yF - .002, 1.035)), 'hazard_k')
    for x in (-.37, .37): k(plate([(-.028, .02), (.028, .02), (0, -.026)], (x, yF - .0015, 1.035), (1, 0, 0), (0, 0, 1), (0, -1, 0), 0), 'hazard_k')
    k(BX(-.47, .47, yF - .0022, yF, .9, .985), 'hazard_k')
    k(move(text_bm('$15 / TRAY   ·   $25 / LONG TRAY', height=.034, width=.84, font='din'), (0, yF - .0035, .943)), 'sign_y')
    for x in (-.44, .44):
        for z in (.925, RSIGN - .03): k(CY(.0065, .004, (x, yF - .002, z), 'Y', seg=6), 'gun_steel')
    k(dots_y([(.3, 1.17), (-.2, 1.0), (.41, .99)], yF - .0024, .012, .004), 'paint_w')                   # Kratzer
    # ---- Seite rechts (zum Schaltpult): Typenschild + Lieferschein in Klarsichthülle
    k(B(.003, .1, .034, X1 + .0005, -.2, .131), 'chrome', bev=(.001, 1))                             # Typenschild am Bodenrahmen
    bm = text_bm('C&C  GB-07', height=.012, font='din'); R(bm, PI / 2, 'Z'); k(move(bm, (X1 + .0025, -.2, .155)), 'frame_dark')
    for dz in (.137, .142): k(BX(X1 + .002, X1 + .0024, -.235, -.165, dz, dz + .0015), 'frame_dark')
    for dy in (-.245, -.155): k(CY(.004, .003, (X1 + .002, -.2 + dy + .2, .148), 'X', seg=6), 'gun_steel')
    k(B(.003, .17, .13, X1 + .001, .13, .36), 'paper'); k(B(.002, .18, .14, X1 + .003, .13, .355), 'bench_film')
    for i in range(5): k(BX(X1 + .0026, X1 + .0029, .07, .2 - (i % 2) * .04, .46 - i * .02, .4615 - i * .02), 'frame_dark')
    for z in (.37, .48): k(B(.008, .012, .012, X1 + .004, .045, z), 'rubber')                         # Kabelbinder der Hülle
    # ---- Marken
    mark('m_in', (0, 0, RH), r, w=round(RW - .08, 3), d=round(RD - .08, 3))
    mark('m_pile', (0, .02, RZF), r, w=round(RW - .1, 3), d=round(RD - .1, 3), h=round(RH - RZF, 3))
    k.done('p_returns.body', r)
    # ---- Physik: Boden, drei Wände, vordere Brüstung, Klappe (schräg), Schild
    colx(r, X0, X1, Y0, Y1, 0, RZF)
    colx(r, X0 + .03, X1 - .03, Y1 - .03, Y1, RZF, RH)
    colx(r, X0, X0 + .03, Y0, Y1, RZF, RH)
    colx(r, X1 - .03, X1, Y0, Y1, RZF, RH)
    colx(r, X0 + .03, X1 - .03, Y0, Y0 + .03, RZF, RFH)
    col(r, 2 * FW + .03, .03, RFL, hinge + Vector((0, -math.sin(RFA) * RFL / 2, math.cos(RFA) * RFL / 2)), rx=RFA)
    colx(r, -.47, .47, yF, Y1 - .01, RH, RSIGN)
    return r

# ================================================================ Bau, Prüfung, Export, Vorschau
if True:
    if True:
        clear_scene()
        for m in list(bpy.data.materials): bpy.data.materials.remove(m)
        roots = [build_workbench(), build_packlow(), build_tote(), build_returns()]
        bpy.context.view_layer.update()
        REQ = {'p_workbench': ['m_tray', 'm_vise', 'm_out', 'm_tote', 'light_bench'] + [f'm_hang_{i}' for i in range(6)],
               'p_packlow': ['m_case'], 'p_tote': ['m_inside', 'm_grip_l', 'm_grip_r', 'm_pour'], 'p_returns': ['m_in', 'm_pile']}
        BUDGET = {'p_workbench': 14500, 'p_packlow': 8000, 'p_tote': 3000, 'p_returns': 9000}
        MINCOL = {'p_workbench': 6, 'p_packlow': 3, 'p_tote': 5, 'p_returns': 7}
        bad = check_cols(roots)
        for r in roots:
            names = {o.name for o in _desc(r)}
            bad += [f'{r.name}: fehlt {n}' for n in REQ[r.name] if n not in names]
            nc = len([o for o in r.children if o.get('col')])
            if nc < MINCOL[r.name]: bad.append(f'{r.name}: nur {nc} col-Quader')
            t = mesh_tris(_desc(r))
            if t > BUDGET[r.name]: bad.append(f'{r.name}: {t} Dreiecke > {BUDGET[r.name]}')
        # Waffen-Hüllen (1,1 × 0,4 m) dürfen sich nicht überlappen und nicht in Platte/Schraubstock/Leuchte ragen
        hs = [bpy.data.objects[f'm_hang_{i}'].location for i in range(6)]
        for i in range(6):
            for j in range(i + 1, 6):
                if abs(hs[i].x - hs[j].x) < 1.1 and abs(hs[i].z - hs[j].z) < .4: bad.append(f'm_hang_{i}/{j} überlappen')
            if hs[i].z - .2 < T + .1: bad.append(f'm_hang_{i} zu tief')
            if hs[i].z + .2 > 2.36: bad.append(f'm_hang_{i} über der Lochwand')
            if abs(hs[i].x) + .55 > 1.55: bad.append(f'm_hang_{i} ragt seitlich heraus')
        # Sammelkiste passt in ihr Fach (zwischen linkem und mittlerem Bein, unter der Zarge)
        tx, ty, _ = TOTE_AT
        if tx - TW1 / 2 < -1.501 or tx + TW1 / 2 > -.249 or TH > T - .17: bad.append('m_tote: Sammelkiste passt nicht ins Fach')
        if ty - TD1 / 2 < -.62: bad.append('m_tote: steht zu weit im Laufweg')
        # Leergut-Box: langes Tablett (0,86 × 0,42) passt zwischen die Seitenwände, Klappe ragt höchstens 0,2 m nach vorn
        if RW - .06 < .88 or RD - .06 < .44: bad.append('p_returns: Innenraum zu klein für ein langes Tablett')
        if math.sin(RFA) * RFL > .2: bad.append('p_returns: Klappe ragt zu weit in den Laufweg')
        # Packplatz: über der Kiste (1,30 × 0,80, Deckel braucht 1,7 m) nichts
        mc = bpy.data.objects['m_case'].location
        body = bpy.data.objects['p_packlow.body']
        for v in body.data.vertices:
            c = v.co
            if abs(c.x - mc.x) < .64 and abs(c.y - mc.y) < .39 and mc.z + .01 < c.z < mc.z + 1.7: bad.append('p_packlow: Geometrie über der Kiste'); break
        print('CHECK', 'OK' if not bad else 'FEHLER'); [print('  ', b) for b in bad]
        for r in roots:
            ms = [o for o in _desc(r) if o.type == 'MESH' and not o.get('col')]
            pts = [o.matrix_world @ Vector(c) for o in ms for c in o.bound_box]
            lo = [min(p[i] for p in pts) for i in range(3)]; hi = [max(p[i] for p in pts) for i in range(3)]
            print(f'STAT {r.name:12s} {mesh_tris(ms):6d} tris  {hi[0]-lo[0]:.2f} x {hi[1]-lo[1]:.2f} x {hi[2]-lo[2]:.2f} m  col {len([o for o in r.children if o.get("col")])}')
        for r in roots:
            ms = [o for o in _desc(r) if o.type == 'MESH' and not o.get('col')]
            for i, o in enumerate(ms):
                ao(o, keep=ms, dist=.3 if r.name != 'p_tote' else .15, strength=.55)
                wear(o, bottom=.35 if r.name != 'p_tote' else .12, seed=i + 7)
        export_lib(roots, 'bench')

        if '--nopreview' not in ARGS:
            ASSETS_ = os.path.join(CRATE, 'assets')
            weps = import_glb(os.path.join(ASSETS_, 'weapons.glb'), 'W_')
            mods = import_glb(os.path.join(ASSETS_, 'mods.glb'), 'K_')
            prev_ao_materials()
            for o in weps + mods: o.hide_render = True
            def wroot(nm, lst): return next(o for o in lst if o.get('_orig') == nm)
            def descg(o): return [o] + [d for c in o.children for d in descg(c)]
            def show(o, at, rot=(0, 0, 0), center=True):
                bpy.context.view_layer.update()
                o.rotation_euler = rot; o.location = (0, 0, 0); bpy.context.view_layer.update()
                ds = [d for d in descg(o) if d.type == 'MESH' and not d.get('col')]
                pts = [d.matrix_world @ Vector(c) for d in ds for c in d.bound_box]
                cen = Vector([(min(p[i] for p in pts) + max(p[i] for p in pts)) / 2 for i in range(3)]) if center else Vector()
                if center == 'bottom': cen.z = min(p.z for p in pts)
                o.location = Vector(at) - cen
                for d in descg(o): d.hide_render = bool(d.get('col'))
            wb, pl, tt, rt = roots
            for r_ in roots:
                for o in _desc(r_): o.hide_render = True
            # 1) Werkbank mit 6 hängenden Gewehren
            for o in _desc(wb): o.hide_render = bool(o.get('col'))
            wb.location = (0, 0, 0)
            longs = ['w_reaper', 'w_longshot', 'w_anvil', 'w_marksman', 'w_brute', 'w_sabre']
            for i, nm in enumerate(longs): show(wroot(nm, weps), bpy.data.objects[f'm_hang_{i}'].matrix_world.translation)
            tt.location = Vector(TOTE_AT); bpy.context.view_layer.update()
            for o in _desc(tt): o.hide_render = bool(o.get('col'))
            show(wroot('w_kestrel', weps), tt.location + Vector((0, 0, .13)), rot=(0, 0, .25))
            show(wroot('w_hornet', weps), tt.location + Vector((-.2, .05, .2)), rot=(.3, 0, -.4))
            preview('bench-workbench', (-1.9, -3.3, 1.95), (0, .1, 1.35), lens=30, res=(1280, 800))
            preview('bench-workbench-2', (1.2, -1.7, 1.75), (.2, .3, 1.55), lens=30, res=(1280, 800))
            preview('bench-workbench-3', (-1.0, -1.6, 1.25), (-.4, .2, .7), lens=30, res=(1280, 800))
            for o in weps: o.hide_render = True
            for o in _desc(wb): o.hide_render = True
            # 2) Sammelkiste allein mit Waffen drin
            tt.location = (0, 0, 0); bpy.context.view_layer.update()
            show(wroot('w_kestrel', weps), (0, 0, .13), rot=(0, 0, .25)); show(wroot('w_hornet', weps), (-.2, .05, .2), rot=(.3, 0, -.4))
            show(wroot('w_falcon', weps), (.1, -.05, .25), rot=(-.25, .1, -.15))
            preview('bench-tote', (-1.1, -1.5, 1.2), (0, 0, .2), lens=35, res=(1100, 760))
            for o in weps: o.hide_render = True
            for o in _desc(tt): o.hide_render = True
            # 3) Packplatz mit Auftragskiste
            for o in _desc(pl): o.hide_render = bool(o.get('col'))
            case = wroot('case_contract', mods)
            show(case, bpy.data.objects['m_case'].matrix_world.translation, center='bottom')
            preview('bench-packlow', (-1.6, -2.6, 1.9), (0, 0, .55), lens=32, res=(1280, 800))
            case.hide_render = True
            for o in descg(case): o.hide_render = True
            preview('bench-packlow-2', (1.9, -1.9, 1.7), (.3, 0, .6), lens=32, res=(1280, 800))
            # 4) Leergut-Rückgabe mit drei leeren Tabletts im Stapel
            for o in _desc(pl): o.hide_render = True
            for o in _desc(rt): o.hide_render = bool(o.get('col'))
            mp = bpy.data.objects['m_pile'].matrix_world.translation
            for i, nm in enumerate(('kit_tray_long', 'kit_tray', 'kit_tray')):
                try: show(wroot(nm, mods), mp + Vector((0, 0, i * .104)), rot=(0, 0, (-.05, .04, -.02)[i]), center='bottom')
                except StopIteration: pass
            preview('bench-returns', (-1.3, -1.9, 1.55), (0, 0, .55), lens=35, res=(1100, 800))
            preview('bench-returns-2', (1.6, -1.1, 1.1), (0, 0, .5), lens=35, res=(1100, 800))
        print('DONE', 'CHECK OK' if not bad else 'CHECK FEHLER')
