# Neuer Bildstil: Belagerungsgeräte der Himmelsflotte (Volk 51) aus stilgkit.py: Halbhülle als Rammdach, Kupfernase, Luftschrauben, Tuchflügel, Messingläufe, kleine Ballone an der Blide
#   Blender -b --factory-startup --python bannermark/blender/stilg_51.py [-- bild.png ram …]      danach: node bannermark/tools/pack.mjs sg51
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilextra_besondere import z_fluegel
from stilextra_ostasien import flachzeichen
HO, HO2, HO3, ME, KU, CR, WE, GR, SE = 0xa87a4a, 0x8a6038, 0x5d3f28, 0xd8aa48, 0xa8703f, 0xe8dcc0, 0xfaf6ea, 0x707c88, 0xcbb68a
A = Art(holz=HO, holz2=HO2, holz3=HO3, eisen=GR, zier=ME, rad='speichen', speichen=8, radfarbe=HO, schild='rund', rand=ME, zeichen=flachzeichen(z_fluegel), fahne='zungen')
def schraube(k, p, r=.2, n=4, ry=0, c=0xc99a62, rx=0):
    """Luftschraube: Messingnabe, geschwungene Blätter"""
    with k.at(p, ry, 1, rx):
        for i in range(n):
            a = .5 + i * TAU / n; u, v = (math.sin(a), math.cos(a)), (math.cos(a), -math.sin(a)); w = r * .17; O = [(u[0] * t * r + v[0] * f * w, u[1] * t * r + v[1] * f * w) for t, f in ((.1, -.4), (.5, -.95), (.97, -.5), (1., .3), (.55, 1.), (.1, .4))]; F = sum(x[0] * y[1] - y[0] * x[1] for x, y in zip(O, O[1:] + O[:1])); platte(k, tint(c, 1 + .1 * (i % 2)), O if F > 0 else O[::-1], .016)
        dreh(k, ME, [(r * .17, -.03), (r * .17, .03), (0, r * .3)], 9, r=(PI / 2, 0, 0))
def kopf_nase(k, A):
    """Rammkopf: Kupfernase eines Luftschiffs mit Messingringen und vier kurzen Leitblechen"""
    dreh(k, [ME, KU, KU, ME, KU, ME, ME], [(.15, -.02), (.2, .0), (.2, .1), (.19, .16), (.17, .2), (.1, .34), (.06, .4), (0, .46)], 14, r=(PI / 2, 0, 0)); [platte(k, ME, [(.17, -.04), (.27, -.06), (.27, .05), (.17, .14)], .02, (0, 0, 0), (PI / 2, 0, a) if False else (PI / 2, a, 0)) for a in (.78, 2.35, 3.93, 5.5)] if False else None
    for i in range(4): a = PI / 4 + i * PI / 2; k.beam(ME, (math.sin(a) * .2, math.cos(a) * .2, .02), (math.sin(a) * .13, math.cos(a) * .13, .32), .025, .05, .0)
def huellendach(k, y=.5, L=1.3, r=.44, H=.62):
    """Halbe Luftschiffhülle als Schutzdach über der Ramme, Bahnen in Spielerfarbe und Weiß, Messingspanten"""
    X = (-1, -.93, -.72, -.36, 0, .36, .72, .93, 1); f = lambda t: max(.0, 1 - abs(t) ** 3.2) ** .5; n = 8; P = lambda t, a, o=0.: ((r * (.55 + .45 * f(t)) + o) * math.cos(a), y + (H * (.35 + .65 * f(t)) + o) * math.sin(a), L / 2 * t)
    for q in (T, WE):
        V, F, C = [], [], []
        for i in range(n):
            if (i % 2 == 0) != (q == T): continue
            for j in range(8):
                a, b = PI * i / n, PI * (i + 1) / n
                for o_, s in ((0, 1), (-.015, -1)): o = len(V); V += [P(X[j], a, o_), P(X[j], b, o_), P(X[j + 1], b, o_), P(X[j + 1], a, o_)]; F.append((o, o + 1, o + 2, o + 3)[::-s]); C.append(tint(q, .95 + .08 * (j % 2)) if s > 0 else tint(q, .6))
        faces(k, V, F, C, 't' if q == T else 'v')
    for t in (-.98, -.5, 0, .5, .98): rohr(k, ME, [(*P(t, PI * i / 8, .01), .016, .016) for i in range(9)], 5, 1, up=(0, 0, 1))
    for e in (1, -1): balken(k, HO2, (e * r * .98, y, -L / 2 * .95), (e * r * .98, y, L / 2 * .95), .06); [balken(k, HO2, (e * r * .9, .2, z), (e * r * .96, y, z), .06) for z in (-.45, .45)]
def tuchfluegel(k):
    """Schutzschirm: zwei gespreizte Tuchflügel an Holzrippen"""
    balken(k, HO2, (-.34, .05, 0), (.34, .05, 0), .05); balken(k, HO2, (0, .05, 0), (0, .46, 0), .06); k.ball(ME, (0, .49, 0), .04)
    for e in (1, -1):
        for i, (a, b) in enumerate((((.06, .12, .06, .46), (.2, .1, .24, .54)), ((.2, .1, .24, .54), (.34, .1, .42, .5)))): O = [(e * a[0], a[1]), (e * b[0], b[1] + .02), (e * b[2], b[3]), (e * a[2], a[3])]; platte(k, T if i == 0 else WE, O if e > 0 else O[::-1], .012, (0, 0, 0), m='t' if i == 0 else 'v')
        for a in ((.06, .1, .06, .46), (.2, .06, .25, .57), (.34, .06, .43, .53)): balken(k, HO, (e * a[0], a[1], .015), (e * a[2], a[3], .015), .024)
def bug(k): schraube(k, (0, .1, .08), .19, 4)
def ballone(k):
    """Zwei kleine Ballone ziehen am Gestell der Blide"""
    for e in (1, -1):
        for i in range(8):
            R = [(.03, 1.34), (.085, 1.41), (.12, 1.5), (.1, 1.58), (0, 1.63)]; a, b = i * TAU / 8, (i + 1) * TAU / 8; c = T if i % 2 == 0 else WE; V, F = [], []
            for j in range(4): Q = [(e * .3 + math.sin(w) * R[q][0], R[q][1], math.cos(w) * R[q][0]) for q, w in ((j, a), (j, b), (j + 1, b), (j + 1, a))][:3 if j == 3 else 4]; o = len(V); V += Q; F.append(tuple(range(o, o + len(Q))))
            faces(k, V, F, [rgb(c)] * 4, 't' if c == T else 'v')
        rohr(k, SE, [(e * .22, 1.18, 0, .007, .007), (e * .3, 1.34, 0, .007, .007)], 4, 1)
def heck(k): schraube(k, (0, .0, -.06), .2, 4, PI)
GER = dict(
    ram=lambda k: (ramme(k, A, kopf_nase, None, seite='tuch', H=.5, mast=(0, -.5), stamm=HO, ms=.8, B=.38), huellendach(k)),
    cat=lambda k: katapult(k, A, 'joch', 'tuch', tuchfluegel, 'korb', geschoss='topf', arm=0xc99a62),
    bal=lambda k: speerschleuder(k, A, 'stahl', 'saeule', bogenfarbe=ME, bug=bug),
    treb=lambda k: blide(k, A, 'saeule', 'korb', 'tuch', 'stein', arm=0xc99a62, haspel='rad', extra=ballone),
    can=lambda k: kanone(k, A, 'stab', ME, KU, lafette_='wangen', lc=HO, seite='schild'),
    bomb=lambda k: bombarde(k, A, 'vase', KU, ME, bett='schlitten', lc=HO, seite='tuch', am_rohr=None),
    how=lambda k: haubitze(k, A, 'glocke', ME, KU, lafette_='kasten', lc=HO, seite='schild'),
    gat=lambda k: drehkanone(k, A, 6, ME, schild_='fluegel', lc=HO, trichter='trommel'))
if __name__ == '__main__': los(51, GER)
