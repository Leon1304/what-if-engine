# Baut alle Modelle von Bannermark und schreibt GLBs nach bannermark/assets/raw.      danach: node bannermark/tools/pack.mjs
#   Blender -b --factory-startup --python bannermark/blender/build_all.py [-- nur=common,b0]
import sys, os, bpy, zlib, importlib, math; HERE = os.path.dirname(os.path.abspath(__file__)); EON = os.path.join(HERE, '..', '..', 'eonvale', 'blender'); sys.path.insert(0, EON); sys.path.insert(0, HERE)
from kit import Kit, export
M = {}; SEA = set()
for m in ('halls', 'war', 'works', 'walls', 'neutral', 'units', 'tribes', 'tribes2', 'nations', 'empires', 'sea', 'props'):
    if not os.path.exists(os.path.join(HERE, m + '.py')): continue
    try: q = importlib.import_module(m).ALL
    except Exception as e: print('FEHLER in', m + '.py:', repr(e), flush=True); continue
    M |= q; SEA |= set(q) if m in ('sea', 'props') else set()
if os.path.exists(os.path.join(HERE, 'reuse.py')): M |= importlib.import_module('reuse').ALL
def names(): return list(M)
def match(p): return [n for n in names() if n == p or (p.endswith('*') and n.startswith(p[:-1]))]
def make(n, coll):
    k = Kit(zlib.crc32(n.encode()) % 9973); M[n](k); return k, k.build(n, coll)
def group(n):
    q = n.split('_')
    if n in SEA: return 'extra'
    if n in ('wonder', 'castle_2', 'siege_2', 'gtower'): return 'b2'
    if q[0] == 'work': return 'b' + str(int(q[1]) - 1)
    if len(q[0]) == 2 and q[0][0] == 'n' and q[0][1].isdigit() and len(q) > 1: return q[0]          # Bauten eines Volkes: n<volk>_<art>_<stufe>
    if q[0] == 'hall': return 'n' + q[2]
    if q[0] in ('uniq', 'fhome'): return 'n' + q[1]
    if q[0] in ('hall', 'barracks', 'range', 'stable', 'market', 'temple', 'farm', 'home', 'tower', 'know', 'arms', 'store', 'wood', 'stone', 'harbor'): return 'b' + q[1]
    return 'common'
if __name__ == '__main__':
    only = next((a[4:].split(',') for a in sys.argv if a.startswith('nur=')), None); bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; raw = os.path.join(HERE, '..', 'assets', 'raw'); os.makedirs(raw, exist_ok=True); C = {}; tot = {}
    for n in names():
        g = group(n)
        if only and g not in only: continue
        if g not in C: C[g] = bpy.data.collections.new(g); sc.collection.children.link(C[g])
        k, o = make(n, C[g]); tot[g] = tot.get(g, 0) + k.tris(); V = [(p, q) for nm, L in k.L.items() for p in L[0] for q in [k.parts.get(nm, {'p': (0, 0, 0)})['p']]]; X = [p[0] + q[0] for p, q in V]; Z = [p[2] + q[2] for p, q in V]; Y = [p[1] + q[1] for p, q in V]
        print('MODELL', n, g, k.tris(), 'x %.2f..%.2f z %.2f..%.2f y..%.2f' % (min(X), max(X), min(Z), max(Z), max(Y)), 't', any(m == 't' for L in k.L.values() for m in L[3]), flush=True)
        for q in C[g].objects:
            if q.get('part') and q.parent is None and q.get('m') == n: q.parent = o
    for g, c in C.items(): export(os.path.join(raw, g + '.glb'), c); print('GLB', g, len([o for o in c.objects if not o.get('part')]), 'Modelle', tot[g], 'Dreiecke')
