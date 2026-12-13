# Baut alle Modelle und das Gelände, schreibt GLBs nach eonvale/assets/raw und eine .blend zum Ansehen.
#   Blender -b --factory-startup --python eonvale/blender/build_all.py [-- nur=home_0]      danach: node eonvale/tools/pack.mjs
import sys, os, bpy, zlib, importlib; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from kit import Kit, export
AGES = [importlib.import_module(m) for m in ('age0', 'age1', 'age2') if os.path.exists(os.path.join(HERE, m + '.py'))]
LIFE = [importlib.import_module(m) for m in ('nature', 'life', 'extra', 'settle') if os.path.exists(os.path.join(HERE, m + '.py'))]
TYPES = [['home', 'food', 'wood', 'stone', 'know', 'tower'], ['home', 'food', 'wood', 'stone', 'know', 'tower'], ['home', 'food', 'wood', 'stone', 'know', 'tower', 'mill', 'bakery', 'mine', 'smith']]
def names():  # alle Modellnamen
    o = [f'{t}_{a}_{l}_{v}' for a, m in enumerate(AGES) for t in TYPES[a] if hasattr(m, t) for l in (1, 2, 3) for v in range(3 if t == 'home' else 2)]
    for a, m in enumerate(AGES): o += [f'{n}_{a}' for n in getattr(m, 'MORE', [])]
    for m in LIFE: o += list(m.ALL)
    return o
def match(p): return [n for n in names() if n == p or (p.endswith('*') and n.startswith(p[:-1]))]
def make(n, coll):
    k = Kit(zlib.crc32(n.encode()) % 9973); q = n.split('_')
    for m in LIFE:
        if n in m.ALL: m.ALL[n](k); return k, k.build(n, coll)
    m = AGES[int(q[1])]; (getattr(m, q[0])(k, int(q[2]), int(q[3])) if len(q) == 4 else getattr(m, q[0])(k)); return k, k.build(n, coll)

def group(n):
    """In welche Datei ein Modell gehört: common (immer) oder age0–2 (wird mit dem Zeitalter geladen)"""
    q = n.split('_')
    if n.startswith('mon2'): return 'age2'
    if n.startswith('mon') or n in ('ground', 'water', 'scaffold') or (n[0] == 'n' and n[1:].isdigit()) or q[0] in ('t', 'c'): return 'common'
    if q[0] in ('scaf', 'found', 'cart') or n == 'a_donkey': return 'common'
    if q[0] in ('post', 'bord', 'man', 'hero', 'arm', 'leg', 'guard', 'archer', 'shield', 'plaza', 'bridge', 'foot', 'boat', 'link', 'ruin') or len(q) == 4: return 'age' + q[1]
    if n in ('foe_wolf', 'foe_tribe', 'a_deer', 'a_boar', 'ev_mammoth', 'ev_meteor', 'ev_salmon', 'ev_wanderers'): return 'age0'
    if n in ('foe_pirate', 'foe_ship', 'foe_horde', 'foe_horse', 'a_goat', 'ev_games', 'ev_treasure', 'ev_quake', 'ev_drought', 'ev_oracle', 'ev_sage'): return 'age1'
    if n in ('foe_knight', 'foe_ram', 'foe_dragon', 'a_cow', 'a_dog', 'ev_fair', 'ev_rats', 'ev_taxes', 'ev_minstrel'): return 'age2'
    return 'common'
if __name__ == '__main__':
    import math
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; raw = os.path.join(HERE, '..', 'assets', 'raw'); os.makedirs(raw, exist_ok=True); C = {}; tot = {}
    for n in names():
        g = group(n); C.setdefault(g, bpy.data.collections.new(g)); g in [c.name for c in sc.collection.children] or sc.collection.children.link(C[g]); k, o = make(n, C[g]); tot[g] = tot.get(g, 0) + k.tris()
        for q in C[g].objects:
            if q.get('part') and q.parent is None and q.get('m') == n: q.parent = o
    for g, c in C.items(): export(os.path.join(raw, g + '.glb'), c); print('GLB', g, len([o for o in c.objects if not o.get('part')]), 'Modelle', tot[g], 'Dreiecke')
    # Zum Ansehen in Blender: alle Modelle als Raster nebeneinander, je Datei eine Sammlung, Gelände in der Mitte
    y = -40
    for g, c in C.items():
        i = 0
        for o in [o for o in c.objects if not o.parent]:
            if o['m'] in ('ground', 'water'): continue
            o.location = (-60 + (i % 24) * 6, y - (i // 24) * 6, 0); i += 1
        y -= (i // 24 + 2) * 6
    L = bpy.data.lights.new('Sonne', 'SUN'); L.energy = 3.5; s = bpy.data.objects.new('Sonne', L); s.rotation_euler = (.75, .1, .7); sc.collection.objects.link(s); bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, 'eonvale.blend'), compress=True); print('BLEND', os.path.getsize(os.path.join(HERE, 'eonvale.blend')) >> 10, 'KB')
