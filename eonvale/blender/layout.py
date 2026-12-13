# Kartenplan des Tals – reine Mathematik, ohne bpy. Einzige Quelle für Gelände (terrain.py), Bauregeln (js/map.js → sim.js) und Bepflanzung (scene.js).
# Achsen wie im Spiel: x rechts, y hoch, z zur Kamera.   python3 eonvale/blender/layout.py  → schreibt js/map.js und zeigt den Plan
import math, random, json, os
C, W, H = 1.5, 36, 24                       # Zellgröße, Spalten, Zeilen
X0, Z0 = -W * C / 2, -H * C / 2             # linke obere Ecke
PLAZA, BRIDGE_Z = (-1.5, .75), .75
MON = [(17.6, -11.2, 3.3), (-6.2, -12.8, 3.5), (-12.4, 12.9, 3.6)]
EVENT = (0.2, 13.6, 2.2)
POND = (18.6, 9.4, 2.7)
BR = .55                                    # halbe Bachbreite
def hsh(a, b, s=0):
    v = math.sin(a * 127.1 + b * 311.7 + s * 74.7) * 43758.5453; return v - math.floor(v)
def sm(a, b, v):
    t = min(1, max(0, (v - a) / (b - a))); return t * t * (3 - 2 * t)
def lerp(a, b, t): return a + (b - a) * t
def noise(x, z, s=0):
    i, j = math.floor(x), math.floor(z); u, v = sm(0, 1, x - i), sm(0, 1, z - j)
    return lerp(lerp(hsh(i, j, s), hsh(i + 1, j, s), u), lerp(hsh(i, j + 1, s), hsh(i + 1, j + 1, s), u), v)
def fbm(x, z, s=0): return noise(x, z, s) * .6 + noise(x * 2.1, z * 2.1, s + 1) * .28 + noise(x * 4.3, z * 4.3, s + 2) * .12
def river(z): return 7 + math.sin(z * .2) * 1.6 + math.sin(z * .47 + 1) * .5
RW = 1.35
def brook(x): return 8.3 + math.sin(x * .33 + .6) * 1.0
def edge(x, z):                              # < 1 im Tal, > 1 Berge; leicht unregelmäßig
    return math.hypot(x / 27.5, z / (19.2 if z > 0 else 18.2)) + (fbm(x * .16 + 5, z * .16, 3) - .5) * .16
def d_river(x, z): return abs(x - river(z)) - RW
def d_brook(x, z): return abs(z - brook(x)) - BR if x < river(brook(x)) else 99
def d_pond(x, z): return math.hypot((x - POND[0]) / 1.25, z - POND[1]) - POND[2] * (.9 + noise(x, z, 8) * .2)
BLOBS = {                                    # Wald, Fels, Erz, Ackerboden: (x, z, Radius)
    'T': [(-17.5, -9.5, 5.6), (-11.5, -8.8, 2.6), (22.5, -4.5, 3.4), (-21, 12.8, 3.6), (11.6, 14.2, 3.6), (1.2, -9.5, 2.0), (21.5, 13.2, 2.6)],
    'r': [(-22.6, .6, 2.2), (-19.4, 4.4, 1.2), (12.4, -8.0, 1.5), (23.2, 3.4, 1.7), (-6.6, 14.8, .9)],
    'o': [(-23.4, -4.6, 1.5), (11.2, -14.4, 1.5), (24.4, 7.8, 1.3)],
    's': [(14.6, -1.6, 4.6), (14.0, 4.4, 3.6), (-11.5, 4.6, 3.1), (-4.5, 5.2, 1.9), (-12.6, -3.2, 2.2)],
}
def blob(k, x, z): return max(1 - math.hypot(x - a, z - b) / r + (fbm(x * .5, z * .5, 11) - .5) * .5 for a, b, r in BLOBS[k])
def reserved(x, z):
    d = min([math.hypot(x - a, z - b) - r for a, b, r in MON] + [math.hypot(x - PLAZA[0], z - PLAZA[1]) - 2.5, math.hypot(x - EVENT[0], z - EVENT[1]) - EVENT[2]])
    return min(d, max(abs(x - river(BRIDGE_Z)) - 2.9, abs(z - BRIDGE_Z) - .75))
def height(x, z):
    e = edge(x, z); h = (fbm(x * .22, z * .22, 1) - .5) * .5
    if e > .97:
        top = lerp(11.5, 4.2, sm(-6, 15, z)) * (.5 + fbm(x * .14 + 9, z * .14, 4))
        r = (e - .97) / .75; st = math.floor(r * 5 + noise(x * .5, z * .5, 6) * .9) / 5; h += (lerp(r, st, .62) if r < 1.2 else r) * top + (fbm(x * .6, z * .6, 7) - .45) * sm(1, 1.2, e) * 1.6
    for k, up in (('r', .9), ('o', 1.3)):
        b = blob(k, x, z)
        if b > .1: h += sm(.1, .75, b) * up * (.6 + noise(x * 1.1, z * 1.1, 9) * .8)
    h *= sm(-.3, 1.2, reserved(x, z)) if reserved(x, z) < 1.2 else 1
    h = lerp(-.16, h, sm(-.1, .9, d_brook(x, z))) if d_brook(x, z) < .9 else h
    dp = d_pond(x, z); h = lerp(-.7, h, sm(-.7, .7, dp)) if dp < .7 else h
    dr = d_river(x, z); h = lerp(-.95, h, sm(-.55, .7, dr)) if dr < .7 else h
    if d_brook(x, z) < 0 and dr > 0: h -= .22
    return h
def cell(i, j):                              # Bodenart einer Zelle
    x, z = X0 + (i + .5) * C, Z0 + (j + .5) * C; pts = [(x + a * C * .36, z + b * C * .36) for a in (-1, 0, 1) for b in (-1, 0, 1)]
    if abs(z - BRIDGE_Z) < .8 and abs(x - river(BRIDGE_Z)) < 2.9: return 'b'
    if sum(d_river(*p) < .15 for p in pts) >= 3 or sum(d_pond(*p) < .1 for p in pts) >= 3: return 'w'
    if max(edge(*p) for p in pts) > 1.0: return 'x'
    if sum(reserved(*p) < 0 for p in pts) >= 2: return 'p'
    if sum(d_brook(*p) < .1 for p in pts) >= 2: return 'k'
    if blob('o', x, z) > .18: return 'o'
    if blob('r', x, z) > .18: return 'r'
    if blob('T', x, z) > .2: return 'T'
    if blob('s', x, z) > .12: return 's'
    return '.'
ROWS = [''.join(cell(i, j) for i in range(W)) for j in range(H)]
def at(x, z):
    i, j = int((x - X0) // C), int((z - Z0) // C); return ROWS[j][i] if 0 <= i < W and 0 <= j < H else 'x'
def scatter():
    """Bepflanzung: [Art, x, z, Größe, Drehung, Höhe]. Bäume 0–8, Rest siehe KIND. Deterministisch."""
    R = random.Random(11); out = []; tree = []
    def far(L, x, z, d): return all((q[1] - x) ** 2 + (q[2] - z) ** 2 > d * d for q in L)
    for _ in range(30000):                   # Bäume: Wald dicht, Hänge licht, Wiese vereinzelt
        x, z = R.uniform(-40, 40), R.uniform(-30, 27); e = edge(x, z); c = at(x, z); t = blob('T', x, z)
        if min(d_river(x, z), d_pond(x, z)) < .6 or d_brook(x, z) < .5 or reserved(x, z) < .5 or height(x, z) > 6.5 or max(blob('r', x, z), blob('o', x, z)) > .05: continue
        p = .95 if t > .2 and c == 'T' else .5 if e > 1.03 and fbm(x * .13, z * .13, 5) > .42 else .06 if e > 1 else .011 if c == '.' else 0
        if R.random() > p or not far(tree, x, z, 1.02 if t > .2 else 1.5): continue
        pine = z < -7 or height(x, z) > 1.6; k = R.choice([0, 0, 1, 2]) if pine and R.random() < .8 else R.choice([3, 3, 4, 5, 6]); tree.append([k, round(x, 2), round(z, 2), round(R.uniform(.8, 1.35) * (1.08 if t > .2 else 1), 2), round(R.uniform(0, 6.28), 2)])
        if len(tree) >= 620: break
    def many(kind, n, ok, d, lo, hi, tries=24000):
        L = []
        for _ in range(tries):
            x, z = R.uniform(-30, 30), R.uniform(-21, 22)
            if height(x, z) < 5 and ok(x, z) and far(L, x, z, d): L.append([kind, round(x, 2), round(z, 2), round(R.uniform(lo, hi), 2), round(R.uniform(0, 6.28), 2)])
            if len(L) >= n: break
        out.extend(L)
    dry = lambda x, z: min(d_river(x, z), d_pond(x, z), d_brook(x, z)) > .25 and reserved(x, z) > .1
    many(10, 900, lambda x, z: dry(x, z) and edge(x, z) < 1.25 and at(x, z) in '.Tx' and fbm(x * .3, z * .3, 21) > .42, .45, .7, 1.3)            # Grasbüschel
    many(11, 170, lambda x, z: dry(x, z) and at(x, z) in '.s' and fbm(x * .35, z * .35, 31) > .56, .4, .7, 1.2)                                    # Blumen
    many(12, 60, lambda x, z: dry(x, z) and at(x, z) in '.Ts' and fbm(x * .4, z * .4, 41) > .5, 1.6, .7, 1.25)                                     # Büsche
    many(13, 80, lambda x, z: dry(x, z) and at(x, z) == 'T', .6, .7, 1.2)                                                                            # Farne
    many(14, 22, lambda x, z: dry(x, z) and at(x, z) == 'T', 1.6, .7, 1.2)                                                                           # Pilze
    many(15, 120, lambda x, z: -.35 < min(d_river(x, z), d_pond(x, z)) < .3 and abs(z - BRIDGE_Z) > 1.6, .35, .7, 1.3)                             # Schilf
    many(16, 26, lambda x, z: d_pond(x, z) < -.5 or (d_river(x, z) < -.75 and z > 9), .7, .7, 1.2)                                                  # Seerosen
    many(17, 60, lambda x, z: max(blob('r', x, z), 0) > .16, .75, .6, 1.35)                                                                          # Felsblöcke (Stein)
    many(18, 26, lambda x, z: blob('o', x, z) > .16, .8, .7, 1.3)                                                                                    # Erzfelsen
    many(19, 130, lambda x, z: reserved(x, z) > .3 and (edge(x, z) > 1.01 or -.2 < min(d_river(x, z), d_brook(x, z)) < .5), .9, .3, 1.5)           # Steine am Hang und Ufer
    many(20, 12, lambda x, z: dry(x, z) and at(x, z) == 'T', 2.5, .8, 1.1)                                                                           # umgestürzte Stämme
    many(21, 16, lambda x, z: dry(x, z) and at(x, z) in 's' and x > 8, 1.5, .8, 1.15)                                                                # Beerensträucher
    many(21, 8, lambda x, z: dry(x, z) and at(x, z) in 's' and x < 0, 1.5, .8, 1.1)
    for q in tree + out: q.append(round(height(q[1], q[2]), 2))
    return tree, out
def heights(st=.5, x1=31.5, z0=-21.75, z1=22.5):
    nx, nz = int(x1 * 2 / st) + 1, int((z1 - z0) / st) + 1
    return {'st': st, 'x0': -x1, 'z0': z0, 'nx': nx, 'nz': nz, 'h': [int(round(height(-x1 + i * st, z0 + j * st) * 100)) for j in range(nz) for i in range(nx)]}
if __name__ == '__main__':
    tree, deco = scatter(); print('\n'.join(ROWS)); print(len(tree), 'Bäume', len(deco), 'Kleines', {k: sum(r.count(k) for r in ROWS) for k in '.sTrowkpbx'})
    o = {'C': C, 'W': W, 'H': H, 'X0': X0, 'Z0': Z0, 'rows': ROWS, 'plaza': PLAZA, 'bridge': [river(BRIDGE_Z), BRIDGE_Z], 'mon': MON, 'event': EVENT, 'pond': POND, 'rw': RW, 'river': [round(river(-30 + i), 2) for i in range(58)], 'brook': [round(brook(X0 + (i + .5) * C), 2) for i in range(W)], 'tree': tree, 'deco': deco, 'ground': heights()}
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'js', 'map.js')
    with open(p, 'w') as f: f.write('// Erzeugt von blender/layout.py – nicht von Hand ändern. Bodenarten: . Wiese  s Acker  T Wald  r Fels  o Erz  w Wasser  k Bach  b Brücke  p Platz/Bauwerk  x Berg\nexport default ' + json.dumps(o, separators=(',', ':')) + ';\n')
    print(os.path.getsize(p) // 1024, 'KB')
