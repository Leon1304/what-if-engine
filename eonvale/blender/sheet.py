# Kontaktbogen zum Ansehen: Blender -b --factory-startup --python sheet.py -- ausgabe.png spalten "home_0_1_0,home_0_2_0,…" [zoom]
import sys, os, bpy, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_all as B
from mathutils import Euler
out, cols, names = sys.argv[sys.argv.index('--') + 1:][:3]; zoom = float((sys.argv[sys.argv.index('--') + 4:] + ['1'])[0]); cols = int(cols); names = [n for p in names.split(',') for n in ([p] if '+' in p else B.match(p))]
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; col = sc.collection; step = 4.8 * zoom; tot = 0
for i, n in enumerate(names):
    x, z = (i % cols) * step, (i // cols) * step
    for n in n.split('+'):
        k, o = B.make(n, col); tot += k.tris()
        for ob in [o] + [q for q in col.objects if q.get('m') == n and q.get('part')]: ob.location.x += x; ob.location.y -= z
        print(n, k.tris())
W, H = (cols - 1) * step, ((len(names) - 1) // cols) * step
me = bpy.data.meshes.new('b'); me.from_pydata([(-50, 50, -.02), (90, 50, -.02), (90, -90, -.02), (-50, -90, -.02)], [], [(3, 2, 1, 0)]); g = bpy.data.objects.new('b', me); col.objects.link(g); m = bpy.data.materials.new('b'); m.use_nodes = True; next(x for x in m.node_tree.nodes if x.type == 'BSDF_PRINCIPLED').inputs['Base Color'].default_value = (.24, .38, .1, 1); me.materials.append(m)
L = bpy.data.lights.new('s', 'SUN'); L.energy = 3.6; L.color = (1, .95, .85); L.angle = .03; s = bpy.data.objects.new('s', L); s.rotation_euler = Euler((.75, .1, .7)); col.objects.link(s)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; next(x for x in w.node_tree.nodes if x.type == 'BACKGROUND').inputs[0].default_value = (.55, .68, .85, 1)
c = bpy.data.cameras.new('c'); c.type = 'ORTHO'; cam = bpy.data.objects.new('c', c); col.objects.link(cam); sc.camera = cam; a = math.radians(52); rows = (len(names) - 1) // cols + 1; D = 60; cam.location = (W / 2, -H / 2 - math.cos(a) * D, math.sin(a) * D + .5); cam.rotation_euler = (PI2 - a if (PI2 := math.pi / 2) else 0, 0, 0)
px = 300 if cols > 4 else 380; sc.render.resolution_x = cols * px; sc.render.resolution_y = int((rows * math.sin(a) * step + 1.6 * zoom) / (step * cols) * cols * px); c.ortho_scale = max(step * cols, step * cols * sc.render.resolution_y / sc.render.resolution_x)
for e in ('BLENDER_EEVEE', 'BLENDER_EEVEE_NEXT'):
    try: sc.render.engine = e; break
    except TypeError: pass
sc.eevee.taa_render_samples = 16; sc.view_settings.view_transform = 'Standard'; sc.render.filepath = out; bpy.ops.render.render(write_still=True); print('TRIS', tot)
