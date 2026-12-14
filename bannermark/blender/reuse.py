# Übernommene Gebäude aus Eonvale (Stufe 1 und 3), ergänzt um Fahnen in Spielerfarbe
import importlib.util, os; from common import *
_s = importlib.util.spec_from_file_location('eonvale_build', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'eonvale', 'blender', 'build_all.py')); E = importlib.util.module_from_spec(_s); _s.loader.exec_module(E)
PLOT = {'home': (3., 3.), 'tower': (3., 3.), 'know': (3., 3.), 'arms': (3., 3.), 'store': (4.5, 3.), 'wood': (4.5, 3.), 'stone': (4.5, 3.)}
def top(k, x, z):
    """Höchster Punkt des Modells nahe (x, z)"""
    return max([p[1] for p in k.L[''][0] if abs(p[0] - x) < .3 and abs(p[2] - z) < .3] + [0])
def wrap(n):
    q = n.split('_')
    def f(k):
        hit = next((m.ALL[n] for m in E.LIFE if n in m.ALL), None)
        hit(k) if hit else getattr(E.AGES[int(q[1])], q[0])(k, int(q[2]), int(q[3]))
        W, D = PLOT[q[0]]; knob = BONE if q[1] == '0' else GOLD; big = q[2] == '3'; V = [p for p in k.L[''][0]]; hi = max(V, key=lambda p: p[1])
        if q[0] == 'tower': mast(k, (hi[0], hi[1] - .12, hi[2]), .75, .72, .46, knob=knob)
        else: mast(k, (-W / 2 + .16, 0, D / 2 - .16), 1.5 if big else 1.3, .72, .48, knob=knob); big and mast(k, (hi[0], hi[1] - .1, hi[2]), .6, .62, .4, knob=knob)
    return f
ALL = {f'home_{a}_{l}_{v}': wrap(f'home_{a}_{l}_{v}') for a in range(3) for l in (1, 3) for v in range(3)} | {f'{t}_{a}_{l}_0': wrap(f'{t}_{a}_{l}_0') for t in ('tower', 'know', 'arms', 'store', 'wood', 'stone') for a in range(3) for l in (1, 3)}
