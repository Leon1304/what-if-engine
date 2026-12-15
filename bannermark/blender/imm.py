# Gemeinsame Bauteile der Völker 16 Inka, 17 Mexica, 19 Mali (inka.py, mexica.py, mali.py, volk_imm.py, annex_imm.py).
# Maße und Achsen wie überall: y hoch, Vorderseite +z, Zelle 1,5, Mensch .62. T = Spielerfarbe (Material t).
from common import *
from nations import mt, pl, qd, bx, lat, disc, rng, sck, jug, crt, lg, stp, brt, bar, beet, kessel, heil, karre, net, steg, see, poll, boxen, nag, trough, stand_, spr, rf, wf, cf, pf, slope, swd, axe, book, lamp, lampost, rad, onager, sand
from empires import bod, pfl, stu
import re
V3 = __import__('mathutils').Vector
# ---------- Grundkörper ----------
def stumpf(k, c, p, w0, d0, w1, d1, h, ry=0, m=None, unten=False, jit=None):
    """Pyramidenstumpf (geböschte Wand, Plattform): unten w0 × d0, oben w1 × d1, Höhe h; p = Mitte unten"""
    with k.at(p, ry):
        V = [(-w0 / 2, 0, d0 / 2), (w0 / 2, 0, d0 / 2), (w0 / 2, 0, -d0 / 2), (-w0 / 2, 0, -d0 / 2), (-w1 / 2, h, d1 / 2), (w1 / 2, h, d1 / 2), (w1 / 2, h, -d1 / 2), (-w1 / 2, h, -d1 / 2)]
        F = [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)] + ([(3, 2, 1, 0)] if unten else []); k.add(V, F, c, m or mt(c), jit=jit)
def zyl(k, c, p, r0, r1, h, n=10, m=None, ry=0., cap=True):
    """Kegelstumpf, Mitte unten"""
    lat(k, [(r0, 0), (r1, h)], c, n, p, ry, cap, m)
def flach(k, c, P, y, m=None, jit=.03):
    """Ebene Fläche (Umriss in x/z, gegen den Uhrzeigersinn von oben gesehen) in Höhe y"""
    k.add([(x, y, z) for x, z in P], [tuple(range(len(P)))[::-1]], c, m or mt(c), jit=jit)
def wasser(k, p, w, d, c=0x4f9fb4, c2=0x7cc4d8, y=.03, rand=None):
    y = max(y, .065)                                                  # Boden der Bauplätze liegt bei .042
    """Wasserfläche mit hellem Mittelstreifen, rand = Farbe der Einfassung"""
    x, _, z = p; bx(k, c, (x, y - .02, z), (w, .02, d)); bx(k, c2, (x, y + .001, z), (w * .6, .004, d * .45))
    if rand: [bx(k, rand, (x, 0, z + e * (d / 2 + .04)), (w + .16, y + .05, .08)) for e in (1, -1)]; [bx(k, rand, (x + e * (w / 2 + .04), 0, z), (.08, y + .05, d)) for e in (1, -1)]
def tuch(k, p, w, h, ry=0, c=T, c2=None, n=1, z=.02):
    """Wandbehang: n senkrechte Bahnen im Wechsel c/c2; p = Mitte oben"""
    with k.at(p, ry):
        for i in range(n): q = c if i % 2 == 0 or not c2 else c2; x0, x1 = -w / 2 + w * i / n, -w / 2 + w * (i + 1) / n; k.add([(x0, 0, z), (x1, 0, z), (x1, -h, z + .02), (x0, -h, z + .02)], [(3, 2, 1, 0), (0, 1, 2, 3)], q, mt(q), jit=.02)
def wimpel(k, a, b, n=7, sag=.2, C=(T, 0xf2ead6)):
    """Leine mit dreieckigen Wimpeln zwischen a und b"""
    P = [V3(a).lerp(V3(b), i / n) - V3((0, sag * math.sin(i / n * PI), 0)) for i in range(n + 1)]; k.tube(ROPE, [tuple(q) for q in P], .01, 3)
    for i in range(n): c = C[i % len(C)]; m = (P[i] + P[i + 1]) / 2; k.add([tuple(P[i]), tuple(P[i + 1]), (m.x, m.y - .13, m.z)], [(0, 1, 2), (2, 1, 0)], c, mt(c), jit=.02)
def leute(k, p, ry=0, c=T, haut=0x9a6a44, s=1.):
    """Stehende kleine Figur als Zier (Händler, Wache am Stand)"""
    with k.at(p, ry, s): lat(k, [(.07, 0), (.09, .2), (.06, .34)], [c], 6, m=mt(c)); k.ball(haut, (0, .4, 0), .055, 0)
def topf(k, p, s=1., c=TERRA, c2=None, art=0):
    """Tonware: 0 bauchig, 1 Krug mit Hals, 2 flache Schale"""
    P = ([(.06, 0), (.12, .08), (.1, .18), (.05, .22), (.06, .25)], [(.05, 0), (.1, .1), (.08, .2), (.03, .26), (.045, .32)], [(.05, 0), (.13, .05), (.15, .08)])[art]
    lat(k, P, [c] + [c2 or tint(c, 1.12)] * (len(P) - 2), 7, p, k.R(), 0x2a1d16 if art < 2 else c, s=s)
def ballen(k, p, s=1., c=0xe9dcc0, b=T):
    """Verschnürter Warenballen"""
    with k.at(p, k.R(0, 3), s): bx(k, c, (0, 0, 0), (.3, .18, .22)); bx(k, b, (0, -.002, 0), (.06, .185, .225)); bx(k, ROPE, (0, -.002, 0), (.305, .185, .03))
def korb(k, p, s=1., fill=0xd0342c, c=0xc9a45c):
    lat(k, [(.08, 0), (.12, .1), (.13, .14)], c, 7, p, k.R(), False, s=s); fill and k.ball(fill, (p[0], p[1] + .13 * s, p[2]), (.1 * s, .04 * s, .1 * s), 0, .2)
def feuerstelle(k, p, s=1.):
    with k.at(p, 0, s): [bx(k, mix(STONE, STONE3, k.R()), (math.cos(i / 6 * TAU) * .16, 0, math.sin(i / 6 * TAU) * .16), (.09, .06, .09), (0, k.R(0, 3), 0)) for i in range(6)]; [k.rod(BARK, (math.cos(a) * .12, .02, math.sin(a) * .12), (-math.cos(a) * .03, .12, -math.sin(a) * .03), .022, 4) for a in (0, 2.1, 4.2)]; k.ball(EMBER, (0, .04, 0), .065, 0, .2, m='g'); k.mark('fire', (0, .08, 0)); k.mark('smoke', (0, .3, 0))
def fahnenmast(k, p, h=1.5, w=.6, l=.4, kind='swallow', ry=0, knob=GOLD): mast(k, p, h, w, l, kind, ry, knob=knob)
