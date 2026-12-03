# Crate & Caliber – vorberechnetes indirektes Licht (Lightmaps) für hall/hall2/lab/shop. Headless, nie live:
#   node crate/tools/gi.mjs prep        (entpackte GLB-Kopien nach work/crate-gi/src)
#   /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python crate/blender/bake_gi.py -- [--only hall,lab] [--samples 512] [--quick]
#   node crate/tools/gi.mjs apply       (UV2 in die echten GLBs, Karten als JPEG nach crate/assets/gi/)
# Ablauf: alle vier Gebäude importieren (gemeinsame Weltkoordinaten), Empfänger (große statische Flächen) je Datei auf einen
# gemeinsamen Lightmap-Atlas abwickeln (Smart UV, gleiche Texeldichte, Rand 8 px), dann mit Cycles getrennte Kanäle backen:
#   sky   – Himmel (direkt + indirekt): weiches Fensterlicht, dunkle Ecken, Farbbluten
#   sun   – Sonne nur indirekt (Mittel aus 9/12:40/16:24 Uhr; die direkte Sonne rechnet das Spiel mit Schatten selbst)
#   lamp  – Echtzeit-Lampen nur indirekt + übrige Innenlampen direkt und indirekt
#   night – Außenlampen (Straße, Hof, Rampe) nur indirekt (direkt: light.js), nur hall; das Spiel blendet sie mit light.lampK ein
# Ergebnis je Datei: work/crate-gi/bake/<f>_<kanal>.f32 (RGBA float, Zeilen unten zuerst), <f>_uv.bin (je Dreieck Ecken + UV), <f>_meta.json.
# Die GLBs selbst exportiert Blender NICHT neu (gi.mjs schreibt nur TEXCOORD_1 hinein) → Marken, col-Quader, Props bleiben unberührt.
import bpy, bmesh, os, sys, json, math, time
import numpy as np
from mathutils import Vector, Matrix

HERE = os.path.dirname(os.path.abspath(__file__))
CRATE = os.path.dirname(HERE); REPO = os.path.dirname(CRATE)
SRC = os.path.join(REPO, 'work', 'crate-gi', 'src'); OUT = os.path.join(REPO, 'work', 'crate-gi', 'bake')
os.makedirs(OUT, exist_ok=True)
ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
def arg(name, default):
    return ARGS[ARGS.index(name) + 1] if name in ARGS else default
QUICK = '--quick' in ARGS
FILES = ['hall', 'hall2', 'lab', 'shop']
ONLY = arg('--only', ','.join(FILES)).split(',')
SAMPLES = int(arg('--samples', 64 if QUICK else 320))
RES = {'hall': 2048, 'hall2': 2048, 'lab': 1024, 'shop': 1024}
if QUICK: RES = {k: v // 2 for k, v in RES.items()}
MARGIN = 8          # Pixel Rand zwischen den Inseln (reicht für 3 Mip-Stufen)

# ---------------------------------------------------------------- Empfänger (welche Meshes eine Lightmap bekommen)
NOLM = {'glass', 'light_warm', 'neon', 'screen', 'hall_exit', 'hall_red_lamp', 'shop_led', 'lab_led_g', 'lab_ledbar', 'lab_film', 'hall_neon_b', 'shop_neon_p'}
YARD = {'asphalt', 'concrete', 'concrete_d', 'hall_crack', 'hall_puddle', 'hall_oil', 'hall_asph_p', 'paint_w', 'hall_soil', 'hall_plaster', 'brick', 'hall_ground'}
FLOOR_MARK = {'paint_w', 'hazard_y', 'hazard_k', 'hall_tape', 'hall_mat', 'hall_oil'}
SHOP_INT = {'shop_plaster', 'shop_dado', 'brick', 'hall_socle', 'paint_w'}
SHOP_EXT = {'brick', 'brick_d', 'hall_brick_l', 'hall_brick_l2', 'mortar', 'hall_coping', 'paint_w', 'shop_paint', 'shop_paint_d'}
SHOP_ALLEY = {'concrete', 'concrete_d', 'paint_w', 'hall_soil'}

def base_name(n):
    import re
    return re.sub(r'\.\d\d\d$', '', n)

def receiver(f, o):
    if o.type != 'MESH' or o.get('col') or o.parent is None: return False
    n = base_name(o.name)
    if any(p.get('part') for p in parents(o)): return False        # bewegliche/optionale Teile behalten Vertex-AO
    if f == 'lab' and n in ('lab.wing', 'lab.backdoor'): return True # Labor 2.0: Anbau + altes Hintertür-Wandstück (statisch, ein-/ausgeblendet)
    if f in ('hall', 'hall2'):
        parts = n.split('_', 2)
        if len(parts) < 3 or parts[0] != f: return False
        g, mat = parts[1], parts[2]
        if mat in NOLM: return False
        if g == 'shell': return True
        if g == 'roof': return mat == 'roof'
        if g == 'in': return mat in FLOOR_MARK
        if g == 'yard': return mat in YARD
        return False
    if f == 'lab': return n in ('lab.shell', 'lab.ext')
    if f == 'shop':
        parts = n.split('_', 2)
        if len(parts) < 3 or parts[0] != 'shop': return False
        g, mat = parts[1], parts[2]
        if mat in NOLM: return False
        return (g == 'shell') or (g == 'int' and mat in SHOP_INT) or (g == 'ext' and mat in SHOP_EXT) or (g == 'alley' and mat in SHOP_ALLEY)
    return False

def parents(o):
    out = []; p = o.parent
    while p: out.append(p); p = p.parent
    return out

# ---------------------------------------------------------------- Lichter wie im Spiel (light.js, zones.js, lab.js, shop.js)
# Echtzeit-Lampen (im Spiel als PointLight/SpotLight) → nur indirekt backen; alle anderen direkt + indirekt.
RT = {'hall': {'light_hall_1', 'light_hall_2', 'light_hall_3', 'light_hall_4', 'light_hall_5', 'light_hall_6', 'light_pad', 'light_racks', 'light_pack', 'light_office', 'light_office_2', 'light_door_aisle'},
      'hall2': {'light_h2_1', 'light_h2_3', 'light_h2_5', 'light_h2_7'},
      'lab': {'light_lab_1', 'light_lab_4', 'light_lab_2'},
      'shop': {'light_shop_1', 'light_shop_alley'}}
def candela(f, n, ud):
    pw = float(ud.get('power', 600))
    if f == 'hall':
        if n.startswith('light_hall'): return 24
        if n in RT['hall']: return 70 if ud.get('kind') == 'spot' else min(18, pw / 55)
        return min(36, pw / 50)
    if f == 'hall2': return 9 * min(3, pw / 300) if pw < 300 else 27
    if f in ('lab', 'shop'): return 6 * min(3, pw / 60)
    return 10
def hexcol(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c]
HALL_IN = lambda p: abs(p.x) < 16.1 and abs(p.y) < 11.1

# ---------------------------------------------------------------- Szene
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'
    prefs = bpy.context.preferences.addons['cycles'].preferences
    try:
        prefs.compute_device_type = 'METAL'; prefs.get_devices()
        for d in prefs.devices: d.use = d.type == 'METAL'
        sc.cycles.device = 'GPU'
    except Exception as e: print('[gi] kein Metal:', e)
    sc.cycles.samples = SAMPLES; sc.cycles.use_denoising = False
    sc.cycles.max_bounces = 6; sc.cycles.diffuse_bounces = 4; sc.cycles.glossy_bounces = 0; sc.cycles.transmission_bounces = 2; sc.cycles.transparent_max_bounces = 8
    sc.cycles.sample_clamp_indirect = 8
    w = bpy.data.worlds.new('gi'); sc.world = w
    try: w.use_nodes = True
    except Exception: pass
    return sc

def import_all():
    files = {}
    for f in FILES:
        before = set(bpy.data.objects)
        bpy.ops.import_scene.gltf(filepath=os.path.join(SRC, f + '.glb'), merge_vertices=False, import_shading='NORMALS')
        files[f] = [o for o in bpy.data.objects if o not in before]
        print(f'[gi] {f}: {len(files[f])} Objekte')
    return files

def bake_materials():
    """Alle Materialien auf diffuse Grundfarbe (ohne Glanz/Leuchten) umstellen, Glas durchsichtig."""
    for m in bpy.data.materials:
        try:
            if not m.use_nodes: m.use_nodes = True
        except Exception: pass
        nt = m.node_tree; p = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
        col = list(p.inputs['Base Color'].default_value)[:3] if p else [.6, .6, .6]
        alpha = p.inputs['Alpha'].default_value if p else 1
        nm = base_name(m.name)
        for n in list(nt.nodes): nt.nodes.remove(n)
        out = nt.nodes.new('ShaderNodeOutputMaterial')
        if nm in ('glass', 'lab_film') or alpha < .5:
            sh = nt.nodes.new('ShaderNodeBsdfTransparent')
        else:
            sh = nt.nodes.new('ShaderNodeBsdfPrincipled')
            sh.inputs['Base Color'].default_value = (*[min(.85, c) for c in col], 1)
            sh.inputs['Roughness'].default_value = 1.0; sh.inputs['Metallic'].default_value = 0.0
            for k in ('Specular IOR Level', 'Specular'):
                if k in sh.inputs: sh.inputs[k].default_value = .2
        nt.links.new(sh.outputs[0], out.inputs['Surface'])
        img = nt.nodes.new('ShaderNodeTexImage'); img.name = 'gi_target'; img.select = True; nt.nodes.active = img

def add_ground():
    """Großer Boden außerhalb des Modells (sonst kommt von unten Himmelslicht)."""
    me = bpy.data.meshes.new('gi_ground'); bm = bmesh.new()
    s = 400; vs = [bm.verts.new((x, y, -.03)) for x, y in ((-s, -s), (s, -s), (s, s), (-s, s))]; bm.faces.new(vs); bm.to_mesh(me); bm.free()
    m = bpy.data.materials.new('gi_ground')
    try: m.use_nodes = True
    except Exception: pass
    p = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); p.inputs['Base Color'].default_value = (.09, .085, .08, 1); p.inputs['Roughness'].default_value = 1
    me.materials.append(m); o = bpy.data.objects.new('gi_ground', me); bpy.context.scene.collection.objects.link(o); return o

def add_shutters(hall_objs):
    """Rolltore im Bake geschlossen (offen kommt die Sonne in Echtzeit herein)."""
    out = []
    for e in hall_objs:
        if e.type != 'EMPTY' or not base_name(e.name).startswith('spot_shutter_'): continue
        me = bpy.data.meshes.new('gi_shutter'); bm = bmesh.new()
        bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=(3.6, .06, 3.6), verts=bm.verts); bmesh.ops.translate(bm, vec=(0, 0, -1.8), verts=bm.verts)
        bm.to_mesh(me); bm.free()
        m = bpy.data.materials.get('gi_shutter') or bpy.data.materials.new('gi_shutter')
        try: m.use_nodes = True
        except Exception: pass
        p = next((n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)
        if p: p.inputs['Base Color'].default_value = (.35, .36, .38, 1)
        me.materials.append(m); o = bpy.data.objects.new('gi_shutter', me); bpy.context.scene.collection.objects.link(o)
        mw = e.matrix_world.copy(); loc, rot, _ = mw.decompose(); o.matrix_world = Matrix.LocRotScale(loc, rot, Vector((1, 1, 1)))
        # Ausrichtung sicherstellen: Tor liegt in der Wandebene (Wand quer zu x bei den Docks)
        print('[gi] Rolltor', e.name, [round(x, 2) for x in o.matrix_world.translation], 'bbox', [tuple(round(c, 2) for c in (o.matrix_world @ Vector(v))) for v in (o.bound_box[0], o.bound_box[6])])
        out.append(o)
    return out

def world_sky(strength):
    w = bpy.context.scene.world; nt = w.node_tree
    for n in list(nt.nodes): nt.nodes.remove(n)
    out = nt.nodes.new('ShaderNodeOutputWorld'); bg = nt.nodes.new('ShaderNodeBackground')
    if strength > 0:
        # Verlauf Horizont → Zenit (wie world.js-Himmel), unten dunkler Boden
        tc = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ'); ramp = nt.nodes.new('ShaderNodeValToRGB')
        nt.links.new(tc.outputs['Generated'], sep.inputs[0])
        cr = ramp.color_ramp; cr.elements[0].position = .5; cr.elements[0].color = (.20, .19, .17, 1)
        cr.elements[1].position = 1.0; cr.elements[1].color = (*hexcol('#5d9be0'), 1)
        e = cr.elements.new(.52); e.color = (*hexcol('#dfe9ee'), 1)
        e = cr.elements.new(.7); e.color = (*hexcol('#a8cdef'), 1)
        nt.links.new(sep.outputs['Z'], ramp.inputs[0]); nt.links.new(ramp.outputs[0], bg.inputs['Color'])
    else: bg.inputs['Color'].default_value = (0, 0, 0, 1)
    bg.inputs['Strength'].default_value = strength
    nt.links.new(bg.outputs[0], out.inputs['Surface'])

SUN_HOURS = (9.0, 12.7, 16.4)
def sun_at(h):
    """wie Light.sunAt (light.js): Höhe/Richtung in Grad (Aufgang 6:40, Mittag 12:40, Untergang 18:40)"""
    d = h - 6.7; el = 50 * math.sin(math.pi * d / 12) if 0 <= d <= 12 else -30 * math.sin(math.pi * (((d - 12) % 24 + 24) % 24) / 12)
    return el, max(-110, min(110, (h - 12.7) / 6 * 90))

def sun_lights():
    """Drei Sonnen (Vormittag, Mittag, Nachmittag) wie light.js, Stärke je ein Drittel."""
    out = []; d2r = math.pi / 180
    for h in SUN_HOURS:
        elD, az = sun_at(h); el = elD * d2r; th = az * d2r
        T = Vector((-math.sin(th) * math.cos(el), math.sin(el), math.cos(th) * math.cos(el)))      # three.js
        Tb = Vector((T.x, -T.z, T.y)).normalized()                                                  # Blender
        k = min(1, max(0, (el - 8 * d2r) / (28 * d2r))); k = k * k * (3 - 2 * k)
        L = bpy.data.lights.new('gi_sun', 'SUN'); L.energy = (1.7 + (3.9 - 1.7) * k) / 3; L.angle = 1.5 * d2r
        L.color = (1, .55 + .35 * k, .3 + .44 * k)
        o = bpy.data.objects.new('gi_sun', L); bpy.context.scene.collection.objects.link(o)
        o.rotation_euler = Tb.to_track_quat('Z', 'Y').to_euler(); out.append(o)
    return out

def lamp_lights(f, objs):
    """light_*-Marken → Cycles-Lampen: {'rt': [...], 'in': [...], 'night': [...]}"""
    out = {'rt': [], 'in': [], 'night': []}
    for e in objs:
        n = base_name(e.name)
        if e.type != 'EMPTY' or not n.startswith('light_'): continue
        if f == 'hall2' and e.get('upgrade') == 'gallery': continue
        ud = {k: e[k] for k in e.keys() if k in ('power', 'kind', 'color', 'aim', 'angle')}
        I = candela(f, n, ud); kind = 'SPOT' if ud.get('kind') == 'spot' else 'POINT'
        p = e.matrix_world.translation
        grp = 'rt' if (n in RT.get(f, ()) or e.get('rt')) else ('night' if f == 'hall' and not HALL_IN(p) else 'in')
        # Innenlampen ohne Echtzeit-Licht: Deckenleuchte strahlt nach unten (Flächenlicht) → keine Lichtflecken an der Decke direkt darüber
        if kind == 'POINT' and grp == 'in': kind = 'AREA'
        L = bpy.data.lights.new('gi_' + n, kind); L.color = hexcol(ud.get('color', '#ffd9a0'))
        if kind == 'AREA': L.shape = 'DISK'; L.size = .5; L.energy = math.pi * I * 1.3
        else: L.energy = 4 * math.pi * I; L.shadow_soft_size = .12
        o = bpy.data.objects.new('gi_' + n, L); bpy.context.scene.collection.objects.link(o); o.location = p - Vector((0, 0, .08 if kind == 'AREA' else 0))
        if kind == 'SPOT':
            L.spot_size = 2 * float(ud.get('angle', .9)) * .62; L.spot_blend = .75
            try: a = json.loads(ud.get('aim')); tgt = Vector((a[0], -a[2], a[1]))
            except Exception: tgt = o.location - Vector((0, 0, 3))
            o.rotation_euler = (o.location - tgt).to_track_quat('Z', 'Y').to_euler()
        out[grp].append(o)
    return out

# ---------------------------------------------------------------- UV-Atlas über ebene Stellvertreter-Flächen
# Die Gebäude bestehen aus Einzelteilen (Steine, Pflaster, Trapezblech, Fasen) → Smart UV ergäbe Zehntausende Inseln. Stattdessen:
#  1. Flächen der Empfänger nach Achse (±x/±y/±z, bis 35° Abweichung) und Ebene (Abstand, 12 cm Toleranz, max. 25 cm tief)
#     gruppieren und räumlich trennen (Raster 0,75 m) → je Gruppe ≥ AMIN m² ein ebenes Rechteck („Stellvertreter“) knapp vor der
#     vordersten Fläche. Nur diese Rechtecke kommen in den Atlas (Regal-Packer, gleiche Texeldichte) und werden gebacken
#     (für Strahlen unsichtbar, die echte Geometrie wirft Schatten und Licht).
#  2. Jede Fläche bekommt die UV ihres Rechtecks (Projektion); übrige Flächen (Steinkanten, Fasen, kleine Teile) die des nächsten
#     Rechtecks mit passender Seite. So sehen Stein und Fuge, Rippe und Tal dasselbe weiche Licht wie die Wand dahinter.
NY = {}
# Innenräume (Blender-Achsen: x, y = −z in three.js, z oben): x0, x1, y0, y1, Höhe bis
INTERIOR = [(-16.2, 16.2, -11.2, 11.2, 8.6), (-37.2, -16.0, -11.8, 11.8, 8.6), (-49.5, -34.8, -4.8, 4.8, 4.0), (32.8, 37.8, -21.2, -15.2, 3.6)]
AMIN = .5; AXT = math.cos(math.radians(35)); DTOL = .12; DMAX = .25; CELL = .75
AX = [(Vector((1, 0, 0)), Vector((0, 1, 0)), Vector((0, 0, 1))), (Vector((0, 1, 0)), Vector((1, 0, 0)), Vector((0, 0, 1))), (Vector((0, 0, 1)), Vector((1, 0, 0)), Vector((0, 1, 0)))]   # (Achse, u, v)

def pack(rects, res, margin):
    """Regal-Packer: rects = [(w, h)] in Metern → (px/m, [(x, y, gedreht)] in px)."""
    def tryfit(s):
        out = [None] * len(rects); order = sorted(range(len(rects)), key=lambda i: -min(rects[i]))
        x = y = rowh = 0
        for i in order:
            w, h = rects[i]; rot = h > w
            if rot: w, h = h, w
            W, H = math.ceil(w * s) + 2 * margin, math.ceil(h * s) + 2 * margin
            if W > res: return None
            if x + W > res: x = 0; y += rowh; rowh = 0
            if y + H > res: return None
            out[i] = (x + margin, y + margin, rot); x += W; rowh = max(rowh, H)
        return out
    lo, hi = .5, 400.0
    for _ in range(32):
        mid = (lo + hi) / 2
        if tryfit(mid): lo = mid
        else: hi = mid
    return lo, tryfit(lo)

def unwrap(f, recv, res):
    t = time.time()
    F = []   # je Fläche: (obj, poly index, Weltpunkte, Normale, Fläche, Mitte)
    for o in recv:
        if o.data.users > 1: o.data = o.data.copy()
        while o.data.uv_layers: o.data.uv_layers.remove(o.data.uv_layers[0])
        uv = o.data.uv_layers.new(name='lm'); o.data.uv_layers.active = uv; uv.active_render = True
        mw = o.matrix_world; P = [mw @ v.co for v in o.data.vertices]
        for poly in o.data.polygons:
            v = [P[i] for i in poly.vertices]; c = (v[1] - v[0]).cross(v[2] - v[0]); ar = c.length / 2
            F.append((o, poly.index, v, c.normalized() if ar > 1e-12 else Vector((0, 0, 1)), ar, (v[0] + v[1] + v[2]) / 3))
    # 1. Gruppen nach Achse/Seite und Ebene
    byKey = {}
    for k, (o, pi, v, n, ar, c) in enumerate(F):
        if ar < 1e-10: continue
        for ai, (e, _, _) in enumerate(AX):
            d = n.dot(e)
            if abs(d) >= AXT: byKey.setdefault((ai, 1 if d > 0 else -1), []).append(k); break
    proxies = []   # {ai, sg, d, min, size, faces}
    for (ai, sg), ks in byKey.items():
        e, U, V = AX[ai]
        ks.sort(key=lambda k: F[k][5].dot(e)); layers = []; cur = []; d0 = None; dl = None
        for k in ks:
            d = F[k][5].dot(e)
            if cur and (d - dl > DTOL or d - d0 > DMAX): layers.append(cur); cur = []
            if not cur: d0 = d
            cur.append(k); dl = d
        if cur: layers.append(cur)
        for L in layers:
            # räumlich trennen: Flächen, die sich ein Rasterfeld teilen, gehören zusammen
            par = list(range(len(L)))
            def find(x):
                while par[x] != x: par[x] = par[par[x]]; x = par[x]
                return x
            cells = {}
            for j, k in enumerate(L):
                us = [p.dot(U) for p in F[k][2]]; vs = [p.dot(V) for p in F[k][2]]
                for cu in range(math.floor(min(us) / CELL), math.floor(max(us) / CELL) + 1):
                    for cv in range(math.floor(min(vs) / CELL), math.floor(max(vs) / CELL) + 1):
                        q = cells.setdefault((cu, cv), j)
                        if q != j: par[find(j)] = find(q)
            grp = {}
            for j, k in enumerate(L): grp.setdefault(find(j), []).append(k)
            for g in grp.values():
                if sum(F[k][4] for k in g) < AMIN: continue
                pts = [p for k in g for p in F[k][2]]
                us = [p.dot(U) for p in pts]; vs = [p.dot(V) for p in pts]; ds = [p.dot(e) for p in pts]
                d = (max(ds) + .004) if sg > 0 else (min(ds) - .004)
                proxies.append({'ai': ai, 'sg': sg, 'd': d, 'min': (min(us) - .02, min(vs) - .02), 'size': (max(us) - min(us) + .04, max(vs) - min(vs) + .04), 'faces': g})
    # Texeldichte: innen voll, außen (Hof, Fassaden) und Dachoberseiten weniger
    for P_ in proxies:
        e, U, V = AX[P_['ai']]; c = U * (P_['min'][0] + P_['size'][0] / 2) + V * (P_['min'][1] + P_['size'][1] / 2) + e * P_['d']
        inside = any(b[0] <= c.x <= b[1] and b[2] <= c.y <= b[3] and c.z <= b[4] for b in INTERIOR)
        P_['dens'] = 1.0 if inside else (.3 if P_['ai'] == 2 and P_['sg'] > 0 and P_['d'] > 3.5 else .5)
    s, place = pack([(P_['size'][0] * P_['dens'], P_['size'][1] * P_['dens']) for P_ in proxies], res, MARGIN // 2 + 1)
    for P_, pl in zip(proxies, place): P_['pl'] = pl
    def uvOn(P_, p):
        e, U, V = AX[P_['ai']]; x0, y0, rot = P_['pl']
        sc = s * P_['dens']
        a = min(max(p.dot(U) - P_['min'][0], 0), P_['size'][0]) * sc; b = min(max(p.dot(V) - P_['min'][1], 0), P_['size'][1]) * sc
        if rot: a, b = b, P_['size'][0] * sc - a
        return ((x0 + a) / res, (y0 + b) / res)
    # 2. Zuordnung Fläche → Stellvertreter
    owner = {}
    for pi_, P_ in enumerate(proxies):
        for k in P_['faces']: owner[k] = pi_
    from mathutils.bvhtree import BVHTree
    pv = []; pf = []
    for P_ in proxies:
        e, U, V = AX[P_['ai']]; a0, b0 = P_['min']; a1, b1 = a0 + P_['size'][0], b0 + P_['size'][1]; b_ = len(pv)
        pv += [U * a + V * b + e * P_['d'] for a, b in ((a0, b0), (a1, b0), (a1, b1), (a0, b1))]
        pf.append((b_, b_ + 1, b_ + 2, b_ + 3) if (U.cross(V).dot(e) * P_['sg']) > 0 else (b_ + 3, b_ + 2, b_ + 1, b_))
    bvh = BVHTree.FromPolygons(pv, pf); nfol = 0
    for k, (o, pi, v, n, ar, c) in enumerate(F):
        j = owner.get(k)
        if j is None:
            nfol += 1; best = None
            for loc, pn, idx, dist in bvh.find_nearest_range(c, 1.2):
                if idx is None: continue
                sc = dist + (0 if pn.dot(n) > -.2 else 6)
                if best is None or sc < best[0]: best = (sc, idx)
            if best is None:
                loc, pn, idx, dist = bvh.find_nearest(c); best = (dist, idx)
            j = best[1]
        uvd = o.data.uv_layers['lm'].data
        for li, p in zip(o.data.polygons[pi].loop_indices, v): uvd[li].uv = uvOn(proxies[j], p)
    # 3. Stellvertreter-Meshes (Bake-Ziele, für Strahlen unsichtbar)
    me = bpy.data.meshes.new('gi_proxy_' + f); me.from_pydata([tuple(p) for p in pv], [], pf); me.update()
    uvl = me.uv_layers.new(name='lm')
    for j, P_ in enumerate(proxies):
        poly = me.polygons[j]
        for li in poly.loop_indices: uvl.data[li].uv = uvOn(P_, me.vertices[me.loops[li].vertex_index].co)
    mat = bpy.data.materials.get('gi_proxy') or bpy.data.materials.new('gi_proxy')
    try: mat.use_nodes = True
    except Exception: pass
    nt = mat.node_tree
    if not nt.nodes.get('gi_target'):
        img = nt.nodes.new('ShaderNodeTexImage'); img.name = 'gi_target'; nt.nodes.active = img
    me.materials.append(mat)
    po = bpy.data.objects.new('gi_proxy_' + f, me); bpy.context.scene.collection.objects.link(po)
    for k_ in ('visible_camera', 'visible_diffuse', 'visible_glossy', 'visible_transmission', 'visible_shadow', 'visible_volume_scatter'):
        try: setattr(po, k_, False)
        except Exception: pass
    area = sum(P_['size'][0] * P_['size'][1] for P_ in proxies)
    print(f'[gi] {f}: {len(recv)} Empfänger, {len(proxies)} Stellvertreter ({area:.0f} m²), {nfol} von {len(F)} Flächen zugeordnet über Nähe, '
          f'{s:.1f} px/m ({100 / s:.1f} cm je Texel), {time.time() - t:.1f} s')
    big = sorted(proxies, key=lambda P_: -P_['size'][0] * P_['size'][1])[:6]
    print('[gi]   größte:', ', '.join(f"{'xyz'[P_['ai']]}{'+' if P_['sg'] > 0 else '-'} {P_['size'][0]:.1f}×{P_['size'][1]:.1f}" for P_ in big))
    # Normalen-Karte (three.js-y der Stellvertreter: 1 Boden, 0 Wand, −1 Decke) für den Abzug des flachen Himmelslichts im Spiel
    ny = np.zeros((res, res, 4), dtype=np.float32); nm = np.zeros((res, res), dtype=bool)
    for P_ in proxies:
        x0, y0, rot = P_['pl']; w, h = P_['size'][0] * s * P_['dens'], P_['size'][1] * s * P_['dens']
        if rot: w, h = h, w
        xa, ya, xb, yb = int(round(x0)), int(round(y0)), int(math.ceil(x0 + w)), int(math.ceil(y0 + h))
        ny[ya:yb, xa:xb, 0] = .5 + .5 * (P_['sg'] if P_['ai'] == 2 else 0); nm[ya:yb, xa:xb] = True
    NY[f] = (ny, nm)
    return s, po

def export_uv(f, recv):
    """Je Empfänger: Dreiecke in Importreihenfolge, je Ecke (x, y, z) in glTF-Weltachsen + (u, v)."""
    data = []; meta = []; off = 0
    for o in recv:
        me = o.data; mw = o.matrix_world; uvd = me.uv_layers['lm'].data; n = 0
        arr = []
        for p in me.polygons:
            if len(p.loop_indices) != 3: raise RuntimeError(f'{o.name}: Fläche mit {len(p.loop_indices)} Ecken')
            for li in p.loop_indices:
                v = mw @ me.vertices[me.loops[li].vertex_index].co; u = uvd[li].uv
                arr += (v.x, v.z, -v.y, u.x, u.y)
            n += 1
        meta.append({'name': base_name(o.name), 'tris': n, 'offset': off}); off += len(arr); data.append(np.array(arr, dtype=np.float32))
    np.concatenate(data).tofile(os.path.join(OUT, f'{f}_uv.bin'))
    return meta

# ---------------------------------------------------------------- Backen
def set_targets(img):
    for m in bpy.data.materials:
        if not m.node_tree: continue
        n = m.node_tree.nodes.get('gi_target')
        if n: n.image = img; m.node_tree.nodes.active = n

def bake(recv, img, passes, margin):
    bpy.ops.object.select_all(action='DESELECT')
    for o in recv: o.select_set(True)
    bpy.context.view_layer.objects.active = recv[0]
    sc = bpy.context.scene; b = sc.render.bake
    b.use_pass_direct = 'DIRECT' in passes; b.use_pass_indirect = 'INDIRECT' in passes; b.use_pass_color = False
    b.margin = margin; b.margin_type = 'EXTEND'; b.use_clear = True; b.target = 'IMAGE_TEXTURES'
    t = time.time()
    bpy.ops.object.bake(type='DIFFUSE', pass_filter=set(passes), margin=margin, use_clear=True)
    px = np.empty(img.size[0] * img.size[1] * 4, dtype=np.float32); img.pixels.foreach_get(px)
    print(f'[gi]   bake {sorted(passes)} {time.time() - t:.1f} s')
    return px.reshape(img.size[1], img.size[0], 4)

def coverage(recv, img):
    """Maske der belegten Texel (Emissions-Bake ohne Rand)."""
    saved = {}
    for m in bpy.data.materials:
        if not m.node_tree: continue
        nt = m.node_tree; out = next((n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'), None)
        if not out or not out.inputs['Surface'].links: continue
        saved[m.name] = out.inputs['Surface'].links[0].from_socket
        em = nt.nodes.new('ShaderNodeEmission'); em.name = 'gi_cov'; em.inputs['Strength'].default_value = 1; em.inputs['Color'].default_value = (1, 1, 1, 1)
        nt.links.new(em.outputs[0], out.inputs['Surface'])
    bpy.ops.object.select_all(action='DESELECT')
    for o in recv: o.select_set(True)
    bpy.context.view_layer.objects.active = recv[0]
    sc = bpy.context.scene; s0 = sc.cycles.samples; sc.cycles.samples = 1
    bpy.ops.object.bake(type='EMIT', margin=0, use_clear=True)
    sc.cycles.samples = s0
    px = np.empty(img.size[0] * img.size[1] * 4, dtype=np.float32); img.pixels.foreach_get(px)
    for m in bpy.data.materials:
        if m.name in saved:
            nt = m.node_tree; out = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'); nt.links.new(saved[m.name], out.inputs['Surface'])
            nt.nodes.remove(nt.nodes['gi_cov'])
    return px.reshape(img.size[1], img.size[0], 4)[..., 0] > .5

def blur3(a):
    """3×3-Binomialfilter (separierbar) auf H×W×C."""
    p = np.pad(a, ((1, 1), (1, 1), (0, 0)), mode='edge')
    h = p[:, :-2] * .25 + p[:, 1:-1] * .5 + p[:, 2:] * .25
    return h[:-2] * .25 + h[1:-1] * .5 + h[2:] * .25

def clean(img, mask, iters=1):
    """Rauschen innerhalb der Inseln glätten (maskiert, keine Nachbarinseln), dann Inseln in den leeren Raum ausdehnen."""
    rgb = img[..., :3].copy(); m = mask[..., None].astype(np.float32)
    for _ in range(iters):
        num = blur3(rgb * m); den = blur3(m)
        rgb = np.where(m > 0, num / np.maximum(den, 1e-6), rgb)
    # Ausdehnen: leere Texel bekommen den Mittelwert belegter Nachbarn (Rand für Mipmaps, keine schwarzen Säume)
    filled = m.copy(); cur = rgb * filled
    for _ in range(48):
        num = blur3(cur); den = blur3(filled)
        new = den > 1e-6
        grow = (filled[..., 0] == 0) & new[..., 0]
        if not grow.any(): break
        cur = np.where(grow[..., None], num / np.maximum(den, 1e-6), cur); filled = np.where(grow[..., None], 1.0, filled)
    if (filled == 0).any():
        mean = cur[filled[..., 0] > 0].mean(axis=0); cur = np.where(filled > 0, cur, mean)
    out = np.ones_like(img); out[..., :3] = cur
    return out

def run():
    sc = reset()
    files = import_all()
    bake_materials()
    ground = add_ground()
    shutters = add_shutters(files['hall'])
    suns = sun_lights()
    lamps = {f: lamp_lights(f, files[f]) for f in FILES}
    all_lights = suns + [o for f in FILES for g in lamps[f].values() for o in g]
    VIS = {'hall': ('hall', 'hall2'), 'hall2': ('hall', 'hall2'), 'lab': ('hall', 'hall2', 'lab'), 'shop': ('hall', 'hall2', 'shop')}
    for f in ONLY:
        res = RES[f]; t0 = time.time()
        recv = [o for o in files[f] if receiver(f, o)]
        if not recv: print('[gi] keine Empfänger in', f); continue
        # Sichtbarkeit: nur die Gebäude, die in diesem Fall stehen (Laden ersetzt den Bauzaun fence_shop)
        for g in FILES:
            for o in files[g]:
                if o.type != 'MESH': continue
                hide = g not in VIS[f]
                if f == 'shop' and any('fence_shop' in x.name for x in [o] + parents(o)): hide = True
                if g == 'shop' and not any(base_name(p.name) == 'shop' for p in [o] + parents(o)): hide = True   # p_shop_* (Ausbauten) weglassen
                if g == 'lab' and any(base_name(p.name) == 'lab.yard' for p in [o] + parents(o)): hide = True    # Gerümpel außen (steht im Anbau)
                o.hide_render = hide
        px, proxy = unwrap(f, recv, res)
        meta_objs = export_uv(f, recv)
        recv = [proxy]   # gebacken werden nur die Stellvertreter-Flächen
        img = bpy.data.images.new(f'gi_{f}', res, res, float_buffer=True, alpha=True); img.colorspace_settings.name = 'Non-Color'
        set_targets(img)
        mask = coverage(recv, img)
        def only_lights(ls):
            for o in all_lights: o.hide_render = o not in ls
        chans = {}
        # Himmel
        only_lights([]); world_sky(1.0)
        chans['sky'] = bake(recv, img, {'DIRECT', 'INDIRECT'}, MARGIN)
        world_sky(0)
        # Sonne (nur indirekt)
        only_lights(suns); chans['sun'] = bake(recv, img, {'INDIRECT'}, MARGIN)
        # Lampen: alle indirekt + Nicht-Echtzeit-Innenlampen direkt
        L = lamps[f]
        if L['rt'] or L['in']:
            only_lights(L['rt'] + L['in']); a = bake(recv, img, {'INDIRECT'}, MARGIN)
            if L['in']: only_lights(L['in']); a = a + bake(recv, img, {'DIRECT'}, MARGIN)
            chans['lamp'] = a
        if L['night']:
            only_lights(L['night']); chans['night'] = bake(recv, img, {'INDIRECT'}, MARGIN)   # direkt rechnet light.js (12 nächste Außenlampen)
        only_lights([])
        ny, nm = NY[f]; c = clean(ny, nm, iters=0); c.astype(np.float32).tofile(os.path.join(OUT, f'{f}_ny.f32'))
        for ch, a in chans.items():
            c = clean(a, mask, iters=2 if SAMPLES >= 256 else 4)
            c.astype(np.float32).tofile(os.path.join(OUT, f'{f}_{ch}.f32'))
            print(f'[gi]   {f}_{ch}: Mittel {c[mask][:, :3].mean():.4f}, max {c[mask][:, :3].max():.3f}')
        json.dump({'file': f, 'res': res, 'channels': list(chans.keys()) + ['ny'], 'objects': meta_objs, 'pxPerM': round(px, 1), 'samples': SAMPLES},
                  open(os.path.join(OUT, f'{f}_meta.json'), 'w'), indent=1)
        print(f'[gi] {f} fertig in {time.time() - t0:.0f} s')

run()
