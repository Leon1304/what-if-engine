#!/usr/bin/env python3
"""Oberflächen der Gebäude aus Material Maker (kostenlos, MIT, https://www.materialmaker.org).
Schreibt je Material einen Graphen (*.ptex, in Material Maker zu öffnen), lässt ihn ausgeben und packt alles in assets/relief.webp:
je Lage eine Zeile, nebeneinander Helligkeit | Neigung x | Neigung y (512 × 512, unterste Bildzeile zuerst, wie die Grafikkarte zählt). Reihenfolge wie die Lagen 6–11 in js/assets.js.
   python3 blender/material/build.py "<Pfad>/Material Maker.app/Contents/MacOS/Material Maker" [ordner für Zwischenbilder]
"""
import json, os, subprocess, sys, tempfile
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); N = 512
def grad(*p): return {"type": "Gradient", "interpolation": 1, "points": [{"pos": a, "r": v, "g": v, "b": v, "a": 1} for a, v in p]}
class G:
    def __init__(s): s.n = []; s.c = []
    def add(s, typ, par=None, **ins):
        name = f'n{len(s.n)}'; s.n.append({"name": name, "type": typ, "parameters": par or {}, "node_position": {"x": 220 * (len(s.n) % 7), "y": 200 * (len(s.n) // 7)}, "seed_int": 0})
        for port, src in ins.items(): f, p = src if isinstance(src, tuple) else (src, 0); s.c.append({"from": f, "from_port": p, "to": name, "to_port": int(port[1:])})
        return name
    def tone(s, src, *p): return s.add('colorize', {"gradient": grad(*p)}, i0=src)
    def mix(s, a, b, k, typ=0): return s.add('blend', {"blend_type": typ, "amount": k}, i0=a, i1=b)      # a über b: 0 normal, 2 mal, 4 überlagern
    def save(s, f, tone, height):
        s.n.append({"name": "Material", "type": "material", "parameters": {"albedo_color": {"r": 1, "g": 1, "b": 1, "a": 1, "type": "Color"}, "metallic": 0, "roughness": 1, "normal": 1, "ao": 1, "depth_scale": 1, "emission_energy": 0, "sss": 0, "size": 9}, "node_position": {"x": 1700, "y": 0}, "seed_int": 0})
        s.c += [{"from": tone, "from_port": 0, "to": "Material", "to_port": 0}, {"from": height, "from_port": 0, "to": "Material", "to_port": 6}]
        json.dump({"name": f, "node_position": {"x": 0, "y": 0}, "parameters": {}, "seed_int": 0, "type": "graph", "label": "Graph", "shortdesc": "", "longdesc": "", "connections": s.c, "nodes": s.n}, open(os.path.join(HERE, f + '.ptex'), 'w'), indent=1)
def noise(g, x, y, it=5, p=.6): return g.add('perlin', {"scale_x": x, "scale_y": y, "iterations": it, "persistence": p})
def blocks(f, pat, warp, rough, lo, hi):
    g = G(); b = pat(g); w = g.add('warp', {"mode": 0, "amount": warp, "eps": .05}, i0=b, i1=noise(g, 5, 5, 4)); fine = noise(g, 14, 14, 6, .75); big = noise(g, 4, 4, 5, .7)
    h = g.mix(fine, w, rough, 2); t = g.mix(g.tone(big, (0, lo), (1, hi)), g.tone((b, 1), (0, lo), (1, hi)), .45); t = g.mix(fine, t, .35, 4); t = g.mix(g.tone(w, (0, .58), (.35, 1), (1, 1)), t, 1, 2); g.save(f, t, h)
def quader(): blocks('quader', lambda g: g.add('bricks', {"pattern": 0, "repeat": 1, "rows": 6, "columns": 4, "row_offset": .5, "mortar": .045, "bevel": .14, "round": .12, "corner": .1}), .035, .3, .42, .66)
def bruch(): blocks('bruchstein', lambda g: g.add('bricks', {"pattern": 0, "repeat": 1, "rows": 10, "columns": 4, "row_offset": .37, "mortar": .055, "bevel": .26, "round": .3, "corner": .2}), .11, .42, .36, .7)
def bretter():
    g = G(); b = g.add('bricks', {"pattern": 0, "repeat": 1, "rows": 8, "columns": 1, "row_offset": .43, "mortar": .025, "bevel": .1, "round": 0, "corner": 0}); fib = g.add('warp', {"mode": 0, "amount": .05, "eps": .05}, i0=noise(g, 3, 60, 5, .7), i1=noise(g, 4, 6, 3))
    h = g.mix(fib, b, .4, 2); t = g.mix(g.tone(fib, (.2, .3), (.8, .72)), g.tone((b, 1), (0, .36), (1, .66)), .5); g.save('bretter', g.mix(g.tone(b, (0, .45), (.3, 1), (1, 1)), t, 1, 2), h)
def stroh():
    g = G(); a = g.add('warp', {"mode": 0, "amount": .04, "eps": .05}, i0=noise(g, 70, 5, 5, .75), i1=noise(g, 6, 4, 3)); r = g.add('bricks', {"pattern": 0, "repeat": 1, "rows": 4, "columns": 1, "row_offset": 0, "mortar": .02, "bevel": .5, "round": 0, "corner": 0})
    g.save('stroh', g.mix(g.tone(r, (0, .72), (.5, 1), (1, 1)), g.tone(a, (.2, .26), (.8, .78)), 1, 2), g.mix(r, a, .35))
def ziegel():
    g = G(); wave = g.add('pattern', {"mix": 0, "x_wave": 5, "x_scale": 10, "y_wave": 4, "y_scale": 1}); step = g.add('pattern', {"mix": 0, "x_wave": 4, "x_scale": 1, "y_wave": 3, "y_scale": 7}); b = g.add('bricks', {"pattern": 0, "repeat": 1, "rows": 7, "columns": 10, "row_offset": 0, "mortar": .05, "bevel": .1, "round": 0, "corner": 0}); f = noise(g, 16, 16, 5, .7)
    h = g.mix(f, g.mix(wave, step, .55), .14); t = g.mix(g.tone(noise(g, 4, 4, 5, .7), (0, .34), (1, .7)), g.tone((b, 1), (0, .32), (1, .72)), .35); t = g.mix(f, t, .25, 4); t = g.mix(g.tone(wave, (0, .5), (.45, 1), (1, 1)), t, 1, 2); g.save('ziegel', g.mix(g.tone(b, (0, .6), (.4, 1), (1, 1)), t, 1, 2), h)
def putz():
    g = G(); a = noise(g, 5, 5, 7, .72); f = noise(g, 30, 30, 5, .8); g.save('putz', g.mix(g.tone(f, (0, .42), (1, .6)), g.tone(a, (0, .4), (1, .62)), .35), g.mix(f, a, .5))
L = [(quader, 'quader', 3.2), (bretter, 'bretter', 2.2), (bruch, 'bruchstein', 3.6), (stroh, 'stroh', 1.6), (ziegel, 'ziegel', 4.), (putz, 'putz', .9)]
if __name__ == '__main__':
    app = sys.argv[1]; tmp = sys.argv[2] if len(sys.argv) > 2 else tempfile.mkdtemp(); os.makedirs(tmp, exist_ok=True)
    for f, _, _ in L: f()
    r = subprocess.run([app, '--export-material', '--target', 'Godot/Godot 4 ORM', '--size', str(N), '-o', tmp] + [os.path.join(HERE, n + '.ptex') for _, n, _ in L], capture_output=True, text=True, timeout=120)
    W = np.zeros((N * len(L), N * 3), np.uint8)
    for i, (_, n, k) in enumerate(L):
        t = np.asarray(Image.open(f'{tmp}/{n}_albedo.png').convert('L'), float); h = np.asarray(Image.open(f'{tmp}/{n}_heightmap.png').convert('L'), float) / 255
        h = sum(np.roll(np.roll(h, a, 0), b, 1) * w for a, b, w in [(0, 0, .4), (1, 0, .15), (-1, 0, .15), (0, 1, .15), (0, -1, .15)]); t = np.clip(t * 122 / max(1, t.mean()), 0, 255)
        dx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * k; dy = (np.roll(h, 1, 0) - np.roll(h, -1, 0)) * k; W[i * N:i * N + N] = np.hstack([t, np.clip(128 - dx * 127, 0, 255), np.clip(128 - dy * 127, 0, 255)]).astype(np.uint8)[::-1]; print(n, 'Helligkeit', round(t.std(), 1), 'Relief', round(float(np.abs(dx).mean()), 3))
    out = os.path.join(HERE, '../../assets/relief.webp'); Image.fromarray(W).save(out, quality=82, method=6); Image.fromarray(W).resize((768, 1536)).save(tmp + '/alle.png'); print(os.path.getsize(out) // 1024, 'KB')
