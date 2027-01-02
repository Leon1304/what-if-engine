"""Besondere Orte der Landschaften Oasen, Kirschblütental, Kaiserstraße, Vulkanebene (ob_, bb_, eb_, lb_) im neuen Stil, siehe stilu_orte.py"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from stilu_orte import *
@frei
def schwung_(k, w, d, y, h, up=.28, c=0, c2=0, over=.5, n=9, p=(0, 0)): walmdach(k, (p[0], y, p[1]), w, d, h * 1.1, 0, over, D_MOENCH.neu(c=[0x5d6c7c, 0x536171, 0x6d7d8e], br=.3, la=.42, unter=0x2c343d), 1.45, up, 0x3f4a56, first=0x3f4a56)
def dachrest_(k, w, d, y, h, weg, c=0, c2=0):
    """Halb eingefallenes Satteldach, First entlang x: dicke Sparren, große Ziegel (Scheune: Stroh) nur dort, wo das Dach noch hält"""
    stroh = bool(c) and hsv(c)[0] * 360 > 30; n = max(5, round(w / .42)); m = max(3, n // 2 + 1); k.rod(EICHE2, (-w / 2 - .05, y + h, 0), (w / 2 + .05, y + h, 0), .075, 6); a = math.atan2(h, d / 2); L = math.hypot(d / 2, h) * 1.13; rows = 4; q = L / rows; W = w / n
    for s in (1, -1):
        [k.beam(EICHE, (-w / 2 + .05 + (w - .1) * i / m, y - .02, s * d / 2), (-w / 2 + .05 + (w - .1) * i / m, y + h, 0), .1, .1, .02) for i in range(m + 1)]
        for j in range(rows):
            for i in range(n):
                x = -w / 2 + (i + .5 + (.12 if j % 2 else -.12)) * W; f = (j + .5) / rows
                if weg(x / (w / 2), s) and k.R() < 1.1 - .5 * f: continue
                u = W * .49; t = .085; T = [(-u, 0), (u, 0), (u, q * .9), (u * .55, q * 1.2), (-u * .55, q * 1.2), (-u, q * .9)]; z = lambda v: (L * j / rows + v); pt = lambda X, v, o: (x + X, y + h + .05 - math.sin(a) * z(v) + math.cos(a) * (o + .035 * v / q), s * (math.cos(a) * z(v) + math.sin(a) * (o + .035 * v / q)))
                V = [pt(X, v, t) for X, v in T] + [pt(X, v, 0) for X, v in T]; F = [(0, 1, 2, 3, 4, 5)] + [(6 + e, 6 + (e + 1) % 6, (e + 1) % 6, e) for e in range(1, 5)]; F = [tuple(reversed(g)) for g in F] if s > 0 else F; k.add(V, F, mix(0xd9b25e, 0xe8cb82, k.R()) if stroh else mix(TON2, 0xd4714a, k.R()), jit=.04)
TEXT = [('0xc78a4a', '0x3a8fa6'), ('[0xffa53a, GLUT, 0xff8428]', '[0xb85a0c, 0xc4640f, 0xb0540a]'), ('0x383336, 0xff6a1c', '0x383336, 0xb04c0a'), ('0x8a4430', '0x785e58'), ('0x7a5042', '0x6a534e'), ('0x8a5442', '0x785e58'), ('k.R(.34, .62)', 'k.R(.62, 1.0)'), ('bh=.3, weg', 'bh=.42, weg'), ('d + k.R(-.02, .02)), b=.018)', 'd + k.R(-.02, .02)), b=.045)'), ('SAND, SAND2, SAND3, SHADE = 0xd8a873, 0xe6c090, 0xc08c5a, 0x8a5f3c', 'SAND, SAND2, SAND3, SHADE = 0xe2bd8c, 0xf0d3a6, 0xcda578, 0x8a5f3c')]
if __name__ == '__main__': satz('lands_b', teile={'schwung': schwung_, 'dachrest': frei(dachrest_)}, text=TEXT)
