# Crate & Caliber – gemeinsame Blender-Hilfen für alle Bauskripte (crate/blender/b_*.py). Headless:
#   /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python crate/blender/b_weapons.py [-- --preview]
# In einem Bauskript ganz oben:
#   import os; __core__ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'core.py'); exec(compile(open(__core__).read(), __core__, 'exec'))
#
# LOOK (verbindlich, siehe crate/ASSETS.md): stilisiertes Low Poly mit WEICHEN Kanten – jede Kante gefast (bevel 2 Segmente),
# glatt schattiert mit harten Kanten nur über ~40° (obj() macht das), satte Flächenfarben aus der Palette PAL (keine Texturen),
# Ambient Occlusion als Vertexfarbe 'AO' (bake_lib()), dazu „gemalte“ Abnutzung per wear() (dunkler unten/an Kanten).
# Achsen: Blender x rechts, y hinten, z oben. glTF/three.js: x, y=oben, z=vorn (Blender -y).
import bpy, bmesh, math, os, sys, json, random
from mathutils import Vector, Matrix

HERE = os.path.dirname(os.path.abspath(globals().get('__core__') or globals().get('__file__', 'crate/blender/core.py')))
CRATE = os.path.dirname(HERE)
REPO = os.path.dirname(CRATE)
ASSETS = os.path.join(CRATE, 'assets')
PREVIEW = os.path.join(REPO, 'work', 'crate-preview')
_h = os.path.join(REPO, 'tools', 'blender_asset.py')
_g = {'__file__': _h}; exec(compile(open(_h).read(), _h, 'exec'), _g)
# aus tools/blender_asset.py übernommen (alle geben bmesh zurück, Platzierung über at=):
box, cyl, torus, prism, recess, bevel, dome, jitter, rotz, move, rect_pts, arch_pts = (_g[k] for k in
    ('box', 'cyl', 'torus', 'prism', 'recess', 'bevel', 'dome', 'jitter', 'rotz', 'move', 'rect_pts', 'arch_pts'))
bake_ao = _g['bake_ao']; _lin = _g['_lin']

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []

# ---------------------------------------------------------------- Palette (sRGB hex, Rauheit, Metall)
PAL = {
    # Waffen
    'gun_black':  ('#1f2124', .62, .25),   # mattschwarzer Kunststoff/Metall
    'gun_metal':  ('#3a3d42', .45, .7),    # brüniertes Metall (Lauf, Verschluss)
    'gun_steel':  ('#8c9096', .35, .85),   # blankes Metall (Revolver, Bolzen)
    'gun_tan':    ('#b4935f', .7, 0),      # Sandfarbe (FDE)
    'gun_od':     ('#4e5838', .72, 0),     # Oliv
    'gun_wood':   ('#8b5a32', .55, 0),     # Holz (Schaft, Griffschalen)
    'gun_wood_d': ('#5e3a1f', .55, 0),
    'gun_orange': ('#e07a1f', .55, 0),     # Akzent (Schieber, Abzug, Magazinboden)
    'gun_red':    ('#c4372c', .55, 0),
    'brass':      ('#c9a24a', .35, .9),
    'lens':       ('#3d6f8f', .08, .2),
    'lens_red':   ('#b3242a', .1, .1),
    'rubber':     ('#141516', .9, 0),
    # Kisten, Verpackung
    'case_od':    ('#3c4630', .68, 0),     # olivgrüne Hartschalenkiste
    'case_od_l':  ('#55603f', .7, 0),
    'case_tan':   ('#b8915a', .68, 0),
    'case_black': ('#24262a', .7, 0),
    'latch':      ('#7d8288', .4, .8),
    'cardboard':  ('#b98a55', .9, 0),
    'cardboard_d':('#8f6538', .9, 0),
    'paper':      ('#ece4cf', .9, 0),
    'stencil':    ('#e3d9b8', .8, 0),
    'cash':       ('#9cbf8a', .85, 0),
    'cash_band':  ('#d8c48a', .8, 0),
    'gold':       ('#e3b23c', .3, 1.0),
    # Halle
    'brick':      ('#7b3b2a', .9, 0),      # Backstein unten
    'brick_d':    ('#5a2a1e', .9, 0),
    'mortar':     ('#9a6a55', .95, 0),
    'tin_red':    ('#a5443a', .7, .15),    # Wellblech oben
    'roof':       ('#3a434e', .6, .3),     # Dachblech
    'steel_blue': ('#2f4a66', .5, .6),     # Stahlträger, Regale
    'steel_grey': ('#6d737a', .45, .7),
    'concrete':   ('#cfcdc8', .38, 0),     # heller, leicht glänzender Boden
    'concrete_d': ('#a9a6a0', .5, 0),
    'asphalt':    ('#3b3d40', .9, 0),
    'hazard_y':   ('#e7b21e', .6, 0),
    'hazard_k':   ('#1d1d1f', .6, 0),
    'paint_w':    ('#e8e6df', .6, 0),
    'wood':       ('#a87a49', .75, 0),     # Paletten, Geländer, Werkbankplatte
    'wood_d':     ('#7b5532', .8, 0),
    'pegboard':   ('#e9e7e1', .7, 0),
    'frame_dark': ('#2b2e33', .5, .4),
    'glass':      ('#a9c9d6', .05, 0),
    'sign_red':   ('#b8312b', .6, 0),
    'sign_y':     ('#f0c432', .6, 0),
    'green_door': ('#4f6a4a', .6, .1),
    'truck_tan':  ('#a88d5e', .65, .1),
    'truck_od':   ('#56603e', .65, .1),
    'tire':       ('#1b1c1e', .92, 0),
    'chrome':     ('#c9ccd0', .2, 1.0),
    'light_warm': ('#ffe2a8', .5, 0),      # Leuchtflächen (emit)
    'screen':     ('#4fb0e0', .3, 0),
    'neon':       ('#ff5a3c', .4, 0),
}
EMIT = {'light_warm': 3.0, 'screen': 1.5, 'neon': 4.0}
ALPHA = {'glass': .35}          # durchsichtige Materialien (Alpha, BLENDED); Skripte ergänzen z. B. 'lab_film'

def M(key):
    """Material aus der Palette (gleicher Name in allen GLBs → three.js fasst gleiche Materialien zusammen)."""
    hexc, rough, metal = PAL[key]
    m = _g['mat'](key, hexc, rough, metal, emit=hexc if key in EMIT else None, ei=EMIT.get(key, 1.0))
    if key in ALPHA:
        b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Alpha'].default_value = ALPHA[key]
        try: m.surface_render_method = 'BLENDED'
        except Exception: pass
    return m

# ---------------------------------------------------------------- Objekte
def obj(name, bm, mat, parent=None, sharp=40, bev=None):
    """bmesh → Objekt. bev=(breite, segmente) fast vorher alle Kanten über 30° (Standard für harte Formen: (.004, 2) bei Waffen,
    (.01–.02, 2) bei Möbeln/Halle). Glatt schattiert, Kanten über `sharp` Grad bleiben hart."""
    if bev: bevel(bm, bev[0], bev[1])
    for f in bm.faces: f.smooth = True
    for e in bm.edges:
        if len(e.link_faces) == 2 and e.calc_face_angle(0) > math.radians(sharp): e.smooth = False
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    me.materials.append(M(mat) if isinstance(mat, str) else mat)
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    if parent: o.parent = parent
    return o

def join(objs, name):
    """Mehrere Objekte (auch mit verschiedenen Materialien) zu einem Mesh; Eltern/Ursprung des ersten bleiben."""
    objs = [o for o in objs if o and o.type == 'MESH']
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    if len(objs) > 1: bpy.ops.object.join()
    objs[0].name = name; objs[0].data.name = name
    return objs[0]

def root(name, at=(0, 0, 0), **props):
    """Leeres Wurzelobjekt eines Assets; props → userData in three.js."""
    e = bpy.data.objects.new(name, None); e.empty_display_type = 'PLAIN_AXES'; e.empty_display_size = .2; e.location = at
    for k, v in props.items(): e[k] = v if isinstance(v, (int, float, str)) else json.dumps(v)
    bpy.context.scene.collection.objects.link(e); return e

def mark(name, at, parent=None, rz=0.0, **props):
    """Übergabepunkt (Empty) relativ zum Eltern-Objekt: Halterungen m_*, Plätze spot_*, Lichter light_* …"""
    e = bpy.data.objects.new(name, None); e.empty_display_type = 'ARROWS'; e.empty_display_size = .08
    e.location = at; e.rotation_euler = (0, 0, rz); e['mark'] = 1
    for k, v in props.items(): e[k] = v if isinstance(v, (int, float, str)) else json.dumps(v)
    bpy.context.scene.collection.objects.link(e)
    if parent: e.parent = parent
    return e

def wear(o, bottom=.25, edge=.0, seed=1, amount=.18):
    """„Gemalte“ Abnutzung in die Vertexfarbe 'AO' multiplizieren: unten dunkler (bottom = Höhe des Verlaufs in m, lokal),
    leichte Fleckigkeit. Nach bake_lib() aufrufen (sonst überschreibt der Bake)."""
    me = o.data
    ca = me.color_attributes.get('AO') or me.color_attributes.new('AO', 'BYTE_COLOR', 'CORNER')
    me.color_attributes.active_color = ca
    zs = [v.co.z for v in me.vertices]; z0 = min(zs) if zs else 0
    rnd = random.Random(seed)
    spots = [(Vector((rnd.uniform(-3, 3), rnd.uniform(-3, 3), rnd.uniform(0, 3))), rnd.uniform(.3, 1.2)) for _ in range(12)]
    for li, loop in enumerate(me.loops):
        co = me.vertices[loop.vertex_index].co
        f = 1.0
        if bottom > 0: f *= 1 - amount * max(0, 1 - (co.z - z0) / bottom)
        for c, r in spots:
            d = (co - c).length
            if d < r: f *= 1 - .06 * (1 - d / r)
        c0 = ca.data[li].color if len(ca.data) > li else (1, 1, 1, 1)
        ca.data[li].color = (c0[0] * f, c0[1] * f, c0[2] * f, 1)

# ---------------------------------------------------------------- AO + Export
def _desc(o): return [o] + [d for c in o.children for d in _desc(c)]

def bake_lib(roots, strength=.55, dist=.25, samples=24):
    """AO je Mesh eines Assets (die anderen Teile desselben Assets werfen mit Schatten). dist: Waffen .05–.1, Möbel .3, Halle 1.5."""
    for r in roots:
        meshes = [o for o in _desc(r) if o.type == 'MESH']
        for o in meshes: bake_ao(o, strength=strength, dist=dist, samples=samples, keep=meshes)

def _shrink_keep(path):
    """Komprimieren (dedup, prune, quantize) – Marken (leere Knoten mit extras) bleiben erhalten (keepLeaves/keepExtras)."""
    import shutil, subprocess
    node = shutil.which('node') or next((p for p in ('/opt/homebrew/bin/node', '/usr/local/bin/node') if os.path.exists(p)), None)
    if not node or not os.path.isdir(os.path.join(REPO, 'node_modules', '@gltf-transform')): print('shrink skipped'); return
    js = """import fs from 'fs'; import { NodeIO } from '@gltf-transform/core'; import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { dedup, prune, quantize } from '@gltf-transform/functions';
const f = process.argv[1], io = new NodeIO().registerExtensions(ALL_EXTENSIONS), kb0 = fs.statSync(f).size >> 10;
const doc = await io.read(f);
await doc.transform(dedup(), prune({ keepLeaves: true, keepExtras: true }), quantize({ quantizePosition: 14, quantizeNormal: 10, quantizeColor: 8 }));
await io.write(f, doc); console.log('shrink (Marken bleiben): ' + kb0 + ' KB -> ' + (fs.statSync(f).size >> 10) + ' KB');"""
    r_ = subprocess.run([node, '--input-type=module', '-e', js, path], cwd=REPO, capture_output=True, text=True)
    print(r_.stdout.strip() or r_.stderr.strip()[-400:])

def _pivot_guard(roots):
    """Bewegliche Teile (Prop part) ohne Kinder bekommen ein leeres Kind 'pv_…' – sonst verschiebt quantize() ihren Drehpunkt."""
    for r in roots:
        for o in _desc(r):
            if o is r or not o.get('part') or o.children: continue
            e = bpy.data.objects.new('pv_' + o.name.replace('.', '_'), None); e['pivot'] = 1; e.empty_display_size = .02
            bpy.context.scene.collection.objects.link(e); e.parent = o

def export_lib(roots, filename, ao=True):
    """Alle Assets (Wurzel + Nachkommen) in crate/assets/<filename>.glb. Custom Properties → userData, Vertexfarbe 'AO' → COLOR_0."""
    _pivot_guard(roots)
    os.makedirs(ASSETS, exist_ok=True); out = os.path.join(ASSETS, filename + '.glb')
    bpy.ops.object.select_all(action='DESELECT')
    for r in roots:
        for o in _desc(r): o.select_set(True)
    kw = dict(filepath=out, export_format='GLB', use_selection=True, export_apply=True, export_yup=True, export_normals=True,
              export_texcoords=False, export_materials='EXPORT', export_vertex_color='ACTIVE' if ao else 'NONE', export_all_vertex_colors=False,
              export_animations=False, export_cameras=False, export_lights=False, export_extras=True)
    props = {p.identifier for p in bpy.ops.export_scene.gltf.get_rna_type().properties}
    bpy.ops.export_scene.gltf(**{k: v for k, v in kw.items() if k in props})
    _shrink_keep(out)
    tris = sum(len(p.vertices) - 2 for r in roots for o in _desc(r) if o.type == 'MESH' for p in o.data.polygons)
    print(f'EXPORT {out}: {len(roots)} assets, {tris} tris, {os.path.getsize(out) // 1024} KB')
    return out

# ---------------------------------------------------------------- Vorschau (zum Selbst-Ansehen mit dem Read-Werkzeug)
def preview(name, eye, target, lens=35, res=(1280, 720), sun=(.9, .3, .25), engine='EEVEE', ground=True):
    """Rendert work/crate-preview/<name>.png im Spiel-Look (warme Sonne, helle Umgebung, AO). engine='WORKBENCH' als schnelle Notlösung."""
    sc = bpy.context.scene; os.makedirs(PREVIEW, exist_ok=True)
    # AO-Vertexfarbe in den Materialien sichtbar machen (nur für die Vorschau; immer NACH export_lib aufrufen)
    for m in bpy.data.materials:
        if not m.use_nodes or m.get('_prev_ao'): continue
        nt = m.node_tree; b = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
        if not b or b.inputs['Base Color'].is_linked: continue
        a = nt.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'AO'
        mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs['Factor'].default_value = 1
        mx.inputs[6].default_value = b.inputs['Base Color'].default_value[:]
        nt.links.new(a.outputs['Color'], mx.inputs[7]); nt.links.new(mx.outputs[2], b.inputs['Base Color']); m['_prev_ao'] = 1
    if ground and not bpy.data.objects.get('_prev_ground'):
        gb = bmesh.new(); bmesh.ops.create_grid(gb, x_segments=1, y_segments=1, size=60); g = obj('_prev_ground', gb, 'concrete'); g['nogame'] = 1
    try: sc.render.engine = 'BLENDER_EEVEE' if engine == 'EEVEE' else 'BLENDER_WORKBENCH'
    except TypeError: sc.render.engine = 'BLENDER_WORKBENCH'
    sc.render.resolution_x, sc.render.resolution_y = res; sc.render.film_transparent = False
    if sc.world is None: sc.world = bpy.data.worlds.new('World')
    sc.world.use_nodes = True
    bg = next((n for n in sc.world.node_tree.nodes if n.type == 'BACKGROUND'), None)
    if bg: bg.inputs[0].default_value = (.55, .6, .68, 1); bg.inputs[1].default_value = 1.1
    if sc.render.engine == 'BLENDER_WORKBENCH':
        sc.display.shading.light = 'STUDIO'; sc.display.shading.color_type = 'MATERIAL'; sc.display.shading.show_shadows = True
        sc.display.shading.show_cavity = True
    s = bpy.data.objects.get('_prev_sun')
    if not s:
        s = bpy.data.objects.new('_prev_sun', bpy.data.lights.new('_prev_sun', 'SUN')); sc.collection.objects.link(s)
        s.data.energy = 3.5; s.data.color = (1, .93, .82); s['nogame'] = 1
        try: s.data.angle = .12
        except Exception: pass
    s.rotation_euler = sun
    cam = bpy.data.objects.get('_prev_cam')
    if not cam:
        cam = bpy.data.objects.new('_prev_cam', bpy.data.cameras.new('_prev_cam')); sc.collection.objects.link(cam); cam['nogame'] = 1
    cam.data.lens = lens; cam.data.clip_start = .01; cam.data.clip_end = 500; sc.camera = cam
    cam.location = eye; cam.rotation_euler = (Vector(target) - Vector(eye)).to_track_quat('-Z', 'Y').to_euler()
    try: sc.view_settings.view_transform = 'AgX'
    except Exception: pass
    sc.render.filepath = os.path.join(PREVIEW, name + '.png'); bpy.ops.render.render(write_still=True)
    print('PREVIEW', sc.render.filepath)

def clear_scene():
    for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
    for coll in (bpy.data.meshes, bpy.data.materials, bpy.data.lights, bpy.data.cameras):
        for d in list(coll):
            if d.users == 0: coll.remove(d)
