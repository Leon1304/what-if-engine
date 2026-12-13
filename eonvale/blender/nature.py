# Gelände, Wasser, Bäume und alles Kleine in der Landschaft. Nummern = Arten aus layout.scatter().
from parts import *
import layout as Y
def crown(k, pts, c, c2, sub=1, rough=.12):
    for (x, y, z, r) in pts: k.blob(mix(c, c2, k.R()), (x, y, z), (r * k.R(.92, 1.08), r * k.R(.78, .92), r * k.R(.92, 1.08)), sub, rough)
def spruce(k, h, r, n, c, c2):
    k.ao = .8; k.rod(BARK, (0, -.1, 0), (0, h * .4, 0), .075, 7, .7)
    for i in range(n):                                                  # Astkränze mit hängenden Spitzen
        f = i / n; y = h * (.16 + .84 * f); rr = r * (1 - f) ** .85 + .05; m = 9; hh = h / n * 1.75; V = [(0, y + hh, 0)]; cc = mix(c, c2, f)
        for j in range(m * 2): a = j / m / 2 * TAU + i * .5; q = rr * (k.R(.94, 1.1) if j % 2 == 0 else k.R(.66, .76)); V.append((math.cos(a) * q, y - (.08 if j % 2 == 0 else -.03) * h * .5, math.sin(a) * q))
        V.append((0, y + hh * .12, 0)); k.add(V, [(0, 1 + (j + 1) % (2 * m), 1 + j) for j in range(2 * m)], cc, jit=.09); k.add(V, [(1 + j, 1 + (j + 1) % (2 * m), len(V) - 1) for j in range(2 * m)], tint(cc, .55))
def n0(k): spruce(k, 2.15, .72, 6, 0x3a6b42, 0x5d9152)
def n1(k): spruce(k, 1.75, .78, 5, 0x44784a, 0x76a45c)
def n2(k): spruce(k, 2.6, .66, 7, 0x32603f, 0x4f8550)
def oak(k, c, c2, w=1., h=1.):
    k.ao = .9; k.tube(BARK, [(0, -.1, 0), (.03, .3 * h, 0), (-.02, .62 * h, .02), (.0, .95 * h, 0)], [.13, .09, .075, .05], 7); [k.rod(BARK, (0, .5 * h, 0), (math.cos(a) * .36 * w, .95 * h, math.sin(a) * .36 * w), .045, 5, .6) for a in (.4, 2.4, 4.3)]; [k.rod(BARK, (0, .02, 0), (math.cos(a) * .2, -.04, math.sin(a) * .2), .05, 5, .5) for a in (0, 1.6, 3.2, 4.7)]
    crown(k, [(math.cos(a) * .36 * w, 1.02 * h + (i % 2) * .16, math.sin(a) * .36 * w, .36) for i, a in enumerate([j / 6 * TAU for j in range(6)])] + [(0, 1.42 * h, 0, .42), (.12, 1.2 * h, .1, .42), (-.14, 1.28 * h, -.08, .38)], c, c2, 1, .13)
def n3(k): oak(k, 0x548a3a, 0x86b24c)
def n4(k): oak(k, 0x6b9a3c, 0xa4bf52, 1.12, .86)
def n5(k):                                                              # Birke
    k.ao = .8; k.rod(0xece6da, (0, -.1, 0), (.06, 1.5, .02), .06, 7, .5); [k.box(0x3a3430, (.0 + y * .04, y, .045), (.07, .02, .03), (0, k.R(-1, 1), 0), b=0) for y in (.15, .35, .5, .75, .9)]; crown(k, [(.0, 1.0, .0, .28), (.2, 1.2, .08, .26), (-.16, 1.25, -.06, .27), (.06, 1.5, .0, .28), (.1, 1.78, .02, .2), (-.04, 1.1, .2, .22)], 0x8fb84a, 0xb9d062)
def n6(k): oak(k, 0xe8a0b8, 0xf6cdd8, .85, .78); [k.ball(0xf6cdd8, (k.R(-.6, .6), .0, k.R(-.6, .6)), .025, 0) for _ in range(9)]      # blühender Baum
def n10(k):
    k.ao = 0
    for i in range(9): a = i * .7 + k.R(0, .4); q = k.R(.02, .07); h = k.R(.1, .2); w = .014; x, z = math.cos(a) * q, math.sin(a) * q; e = (x * 2.1, h, z * 2.1); k.add([(x - math.sin(a) * w, -.02, z + math.cos(a) * w), (x + math.sin(a) * w, -.02, z - math.cos(a) * w), e], [(0, 1, 2), (2, 1, 0)], mix(0x7fae48, 0xb4cf68, k.R()))
def n11(k): k.ao = 0; c = k.pick(FLOWERS); [flower(k, (k.R(-.16, .16), 0, k.R(-.16, .16)), 0xf4f0e8 if i % 3 else 0xf2b705, k.R(.1, .18)) for i in range(6)]; [plant(k, (k.R(-.12, .12), 0, k.R(-.12, .12)), .07, LEAF, 3) for _ in range(2)]
def n12(k): k.ao = .4; bush(k, (0, 0, 0), .26)
def n13(k):
    k.ao = 0
    for i in range(8): a = i / 8 * TAU + k.R(0, .3); m = (math.cos(a) * .14, .17, math.sin(a) * .14); e = (math.cos(a) * .28, .07, math.sin(a) * .28); k.beam(0x4f8a44, (0, 0, 0), m, .05, .012, 0); k.beam(0x69a250, m, e, .07, .012, 0)
def n14(k): k.ao = .15; [(k.rod(0xf0e6d2, (x, 0, z), (x, .1 * s, z), .022 * s, 6), k.cyl(0xc8402e, (x, .09 * s, z), .07 * s, .055 * s, 8, .45), [k.ball(0xf7f0e0, (x + math.cos(a) * .04 * s, .13 * s, z + math.sin(a) * .04 * s), .011 * s, 0) for a in (0, 2, 4)]) for x, z, s in ((0, 0, 1.2), (.11, .05, .8), (-.06, .1, .65))]
def n15(k): k.ao = 0; [k.rod(0x7a9a4a, (x, -.2, z), (x * 1.3, h, z * 1.3), .01, 3, .5) for x, z, h in [(k.R(-.12, .12), k.R(-.12, .12), k.R(.25, .5)) for _ in range(8)]]; [k.cyl(0x6b4426, (x, .32, z), .018, .11, 5) for x, z in ((.06, .02), (-.05, .05), (0, -.07))]
def n16(k): k.ao = 0; [k.cyl(mix(0x4f8f4a, 0x7fb45a, k.R()), (x, -.262, z), r, .012, 7, .96) for x, z, r in ((0, 0, .15), (.24, .08, .11), (-.12, .2, .12))]; [k.cone(0xf6d4e2, (math.cos(a) * .03, -.25, math.sin(a) * .03), .025, .07, 4, (math.sin(a) * .6, 0, -math.cos(a) * .6)) for a in (0, 1.2, 2.5, 3.8, 5)]; k.ball(0xf2c84a, (0, -.22, 0), .02, 0)
def n17(k): k.ao = .6; k.rock(STONE, (0, -.05, 0), (.5, .62, .42), 18); k.rock(STONE2, (.36, -.05, .2), (.26, .3, .24), 12); k.rock(STONE3, (-.34, -.05, .16), (.2, .2, .2), 11); [k.blob(0x7f9a4a, (x, y, z), (.12, .03, .1), 0, .2) for x, y, z in ((0, .5, 0), (.36, .2, .2))]
def n18(k): k.ao = .6; k.rock(0x7a6a62, (0, -.05, 0), (.42, .6, .38), 17); k.rock(0x8a7a70, (.3, -.05, .14), (.24, .3, .22), 12); [k.rock(k.pick([0xd07a3c, 0xe09a4a]), (math.cos(a) * .34, k.R(.1, .36), math.sin(a) * .3), k.R(.05, .09), 8) for a in (.3, 1.4, 2.5, 3.6, 4.6, 5.6)]
def n19(k): k.ao = .3; k.rock(STONE, (0, -.04, 0), (.26, .2, .22), 13); k.rock(STONE2, (.22, -.03, .1), (.12, .1, .11), 9)
def n20(k): k.ao = .4; log(k, (0, 0, 0), 1.5, .13, 0); k.rod(BARK, (.2, .15, .05), (.35, .38, .2), .035, 5, .6); [k.blob(0x7f9a4a, (x, .24, .02), (.17, .035, .09), 0, .2) for x in (-.4, .1, .5)]; [k.cyl(0xd9a05a, (x, .16, .12), .05, .015, 7) for x in (-.2, -.1)]
def n21(k): k.ao = .4; bush(k, (0, 0, 0), .24); [k.ball(0xc0303a, (math.cos(a) * .2, k.R(.1, .28), math.sin(a) * .2), .034, 0) for a in [k.R(0, TAU) for _ in range(12)]]
def n30(k): k.rod(BARK, (0, -.05, 0), (0, .16, 0), .11, 8, .92); k.cyl(CUT, (0, .158, 0), .095, .01, 8)                      # Baumstumpf (gefällter Wald)

# ---------- Gelände ----------
def color(x, z, h, k):
    g = Y.fbm(x * .35, z * .35, 15); c = mix(0x82ad4c, 0xa3c261, g); w = Y.fbm(x * 1.1, z * 1.1, 16); c = mix(c, 0x6f9c42, max(0, w - .55) * 1.6); e = Y.edge(x, z)
    s = Y.blob('s', x, z); c = mix(c, mix(0xa98350, 0x97733f, w), Y.sm(0, .28, s) * .8); t = Y.blob('T', x, z); c = mix(c, mix(0x56803a, 0x74683a, w), Y.sm(0, .35, t) * .8)
    r = max(Y.blob('r', x, z), Y.blob('o', x, z)); c = mix(c, mix(0xa8a091, 0x8f897d, w), Y.sm(.05, .3, r)); p = Y.reserved(x, z); c = mix(c, mix(0xb79d6b, 0xa98f5f, w), (1 - Y.sm(-.5, .45, p)) * .75)
    d = min(Y.d_river(x, z), Y.d_pond(x, z)); c = mix(c, 0xd9c48c, (1 - Y.sm(.1, .75, d)) * .95); c = mix(c, 0x9a8a62, 1 - Y.sm(-.1, .45, Y.d_brook(x, z)))
    if e > 1.02: c = mix(c, mix(0x9c9283, 0x857c70, w), Y.sm(2.2, 4.5, h + w)); c = mix(c, 0xf2f4f7, Y.sm(6.6, 7.8, h + w * 1.4))
    if d < -.2: c = mix(c, 0x6f8f86, Y.sm(.2, .8, -d))
    return c
def ground(k):
    k.ao = 0; G = Y.heights(); st, x0, z0, nx, nz = (G[q] for q in ('st', 'x0', 'z0', 'nx', 'nz')); Hh = [v / 100 for v in G['h']]; P = lambda i, j: (x0 + i * st, Hh[j * nx + i], z0 + j * st)
    import kit; v, f, col, mat = k.L['']
    def face(q): 
        a = [(p[0] + 0.) for p in q]; x, z = sum(p[0] for p in q) / len(q), sum(p[2] for p in q) / len(q); h = sum(p[1] for p in q) / len(q); A, B, C_ = q[0], q[1], q[2]; n = ((B[1] - A[1]) * (C_[2] - A[2]) - (B[2] - A[2]) * (C_[1] - A[1]), (B[2] - A[2]) * (C_[0] - A[0]) - (B[0] - A[0]) * (C_[2] - A[2]), (B[0] - A[0]) * (C_[1] - A[1]) - (B[1] - A[1]) * (C_[0] - A[0])); L = math.sqrt(sum(t * t for t in n)) or 1; c = color(x, z, h, k); slope = abs(n[1]) / L
        if Y.edge(x, z) > 1.0: c = mix(c, 0x948a7c, Y.sm(.8, .55, slope) if False else max(0, min(1, (.82 - slope) / .25)))
        b = len(v); v.extend(q); f.append([b, b + 1, b + 2]); j = 1 + k.R(-.035, .035); col.append(tuple(min(1, t * j) for t in c)); mat.append('v')
    for j in range(nz - 1):
        for i in range(nx - 1): a, b, c, d = P(i, j), P(i + 1, j), P(i + 1, j + 1), P(i, j + 1); face((a, d, b)); face((b, d, c))          # gleiche Diagonale wie ground() in scene.js
    S = 1.5; x1, z1 = x0 + (nx - 1) * st, z0 + (nz - 1) * st                 # Berge außen, gröber; Randpunkte liegen auf dem feinen Netz
    X = [x0 - 24 + i * S for i in range(16)] + [x0 + i * S for i in range(int(round((x1 - x0) / S)) + 1)] + [x1 + (i + 1) * S for i in range(16)]; Z = [z0 - 24 + i * S for i in range(16)] + [z0 + i * S for i in range(int(round((z1 - z0) / S)) + 1)] + [z1 + (i + 1) * S for i in range(8)]
    for j in range(len(Z) - 1):
        for i in range(len(X) - 1):
            if x0 - .01 < (X[i] + X[i + 1]) / 2 < x1 + .01 and z0 - .01 < (Z[j] + Z[j + 1]) / 2 < z1 + .01: continue
            q = [(X[a], Y.height(X[a], Z[b]) - (0 if x0 - .01 <= X[a] <= x1 + .01 and z0 - .01 <= Z[b] <= z1 + .01 else 0), Z[b]) for a, b in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))]; face((q[0], q[3], q[1])); face((q[1], q[3], q[2]))
def water(k):
    """Wasserfläche nur dort, wo das Gelände tief genug liegt; Rot = flach (Ufer), Blau = tief"""
    k.ao = 0; st = .5; v, f, col, mat = k.L['']
    for j in range(int(58 / st)):
        for i in range(int(66 / st)):
            x, z = -33 + i * st, -28 + j * st; H = [Y.height(x + a * st, z + b * st) for a, b in ((0, 0), (0, 1), (1, 1), (1, 0))]
            if min(H) > -.24: continue
            b = len(v); v.extend((x + p * st, -.27, z + q * st) for p, q in ((0, 0), (0, 1), (1, 1), (1, 0))); m = sum(H) / 4; d = max(0, min(1, (-.27 - m) / .5)); c = tuple(p + (q - p) * d for p, q in zip(rgb(0x7fc3cf), rgb(0x2f7f9f))); f += [[b, b + 1, b + 2], [b, b + 2, b + 3]]; col += [c, c]; mat += ['v', 'v']
from kit import rgb
ALL = {n: f for n, f in list(globals().items()) if n[0] == 'n' and n[1:].isdigit()}; ALL['ground'] = ground; ALL['water'] = water
