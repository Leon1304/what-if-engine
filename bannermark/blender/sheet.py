# Übersichtsbild: Blender -b --factory-startup --python sheet.py -- ausgabe.png spalten "hall_0_0,hall_0_1,…" abstand [px] [spielerfarbe hex]
import sys, os, bpy, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_all as B, kit
from mathutils import Euler, Matrix
A = sys.argv[sys.argv.index('--') + 1:]; out, cols, names = A[:3]; step = float(A[3]) if len(A) > 3 else 6.6; px = int(A[4]) if len(A) > 4 else 420; col_ = int(A[5], 16) if len(A) > 5 else 0x2e6fd0; yaw = math.radians(float(A[6])) if len(A) > 6 else 0; cols = int(cols); names = [n for p in names.split(',') for n in ([p] if '+' in p else B.match(p))]
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; col = sc.collection; tot = 0
for i, n in enumerate(names):
    x, z = (i % cols) * step, (i // cols) * step
    for n in n.split('+'):
        k, o = B.make(n, col); tot += k.tris()
        for ob in [o] + [q for q in col.objects if q.get('m') == n and q.get('part')]:
            if ob: ob.matrix_world = Matrix.Translation((x, -z, 0)) @ Matrix.Rotation(yaw, 4, 'Z') @ Matrix.Translation(ob.location)
        print(n, k.tris())
for m in bpy.data.materials: m.use_backface_culling = True               # wie im Spiel: Rückseiten unsichtbar
tm = bpy.data.materials.get('t')
if tm:                                                                  # Spielerfarbe zeigen
    N = tm.node_tree; b = next(x for x in N.nodes if x.type == 'BSDF_PRINCIPLED'); a = next(x for x in N.nodes if x.type == 'VERTEX_COLOR'); m = N.nodes.new('ShaderNodeMix'); m.data_type = 'RGBA'; m.blend_type = 'MULTIPLY'; m.inputs['Factor'].default_value = 1
    c = [s for s in m.inputs if s.type == 'RGBA']; N.links.new(a.outputs['Color'], c[0]); c[1].default_value = (*kit.rgb(col_), 1); N.links.new([s for s in m.outputs if s.type == 'RGBA'][0], b.inputs['Base Color'])
W, H = (cols - 1) * step, ((len(names) - 1) // cols) * step
me = bpy.data.meshes.new('b'); me.from_pydata([(-90, 90, -.02), (120, 90, -.02), (120, -120, -.02), (-90, -120, -.02)], [], [(3, 2, 1, 0)]); g = bpy.data.objects.new('b', me); col.objects.link(g); m = bpy.data.materials.new('b'); m.use_backface_culling = True; m.use_nodes = True; next(x for x in m.node_tree.nodes if x.type == 'BSDF_PRINCIPLED').inputs['Base Color'].default_value = (.24, .38, .1, 1); me.materials.append(m)
L = bpy.data.lights.new('s', 'SUN'); L.energy = 3.6; L.color = (1, .95, .85); L.angle = .03; s = bpy.data.objects.new('s', L); s.rotation_euler = Euler((.75, .1, .7)); col.objects.link(s)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; next(x for x in w.node_tree.nodes if x.type == 'BACKGROUND').inputs[0].default_value = (.55, .68, .85, 1)
c = bpy.data.cameras.new('c'); c.type = 'ORTHO'; cam = bpy.data.objects.new('c', c); col.objects.link(cam); sc.camera = cam; a = math.radians(50); rows = (len(names) - 1) // cols + 1; D = 80; up = step * .14; cam.location = (W / 2, -H / 2 - math.cos(a) * D, math.sin(a) * D + up); cam.rotation_euler = (math.pi / 2 - a, 0, 0)
sc.render.resolution_x = cols * px; sc.render.resolution_y = int((rows * math.sin(a) * step + step * .42) / (step * cols) * cols * px); c.ortho_scale = max(step * cols, step * cols * sc.render.resolution_y / sc.render.resolution_x)
for e in ('BLENDER_EEVEE', 'BLENDER_EEVEE_NEXT'):
    try: sc.render.engine = e; break
    except TypeError: pass
sc.eevee.taa_render_samples = 16; sc.view_settings.view_transform = 'Standard'; sc.render.filepath = out; bpy.ops.render.render(write_still=True); print('TRIS', tot)
