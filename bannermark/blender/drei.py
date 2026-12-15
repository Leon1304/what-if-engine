# Gemeinsame Grundrisse für die Völker 14 Nordmänner (nord.py), 15 Mongolen (steppe.py) und 18 Ägypter (nil.py).
# Jedes dieser Module ist ein Baukasten mit denselben Namen (base, haus, dach, zaun, fahne, licht, vorrat, schild, ross, waffen) und trägt sich in K ein.
# Die Gebäudearten unten bauen sich daraus; was ein Volk ganz eigen baut (Tempel, Turm, Burg, Hafen, Mauern), steht in dessen Modul und geht vor.
# Maße wie tribes2.py: Zelle 1,5, Vorderseite +z, Bauplatz 3×3 Zellen = ±2,2, Hof vorn, Haupthaus hinten.
from tribes2 import *
import tribes2 as T2
from war import catapult_
from settle import trestle, dummy, grindstone, rackw
from sea import fq, lathe, ropeline, Hull, shell, stem, sheet_, oars, yard_, lift, crest, pennon, dais
from nations import nag, stp, lg, lat, kessel, karre
K = {}
def mt(c): return 't' if c == T else 'v'
def q4(k, c, P, m=None, jit=None): k.add(P, [(0, 1, 2, 3), (3, 2, 1, 0)], c, m or mt(c), jit=jit)          # Fläche, von beiden Seiten sichtbar
def seewasser(k, f): k.cull = False; k.ao = .9; k.aos = .62
def platz(k, p, w, d, c, y=.035, n=12):
    """Festgetretener Platz (Exerzierplatz, Markt): flache, unregelmäßige Scheibe"""
    with k.at(p):
        P = [(math.cos(a) * w / 2 * k.R(.94, 1.03) / max(abs(math.cos(a)), abs(math.sin(a)) * w / d) ** .25, math.sin(a) * d / 2 * k.R(.94, 1.03) / max(abs(math.sin(a)), abs(math.cos(a)) * d / w) ** .25) for a in [(i + .5) / n * TAU for i in range(n)]]
        k.add([(x, 0, z) for x, z in P] + [(x * .96, y, z * .96) for x, z in P], [tuple(range(2 * n - 1, n - 1, -1))] + [(i, n + i, n + (i + 1) % n, (i + 1) % n)[::-1] for i in range(n)], c, jit=.04)
def kiste(k, p, s=.28, ry=0, c=WOOD2): crate(k, p, s, ry)
def sack_(k, p, c=0xd8c08a, s=1.): sack(k, p, c, s)
# ---------- Kaserne: Haupthaus hinten, Übungsplatz mit Puppen, Waffenständer, Schilde, Fahnen ----------
def barracks(k, f, l):
    N = K[f]; N.base(k); w = 3.7 if l else 3.15
    N.haus(k, l, (0, 0, -1.3), w, 1.35); platz(k, (0, 0, .85), 2.6 + .3 * l, 1.6, N.SAND)
    for x, z, r in ((-.7, .7, .2), (.65, 1.1, -.3), (0, .55, 0))[:2 + l]: dummy(k, (x, .03, z), 0 if not l else 1, r)
    N.waffen(k, (-1.85, 0, .9), PI / 2 - .12, 4); N.waffen(k, (1.85, 0, .85), -PI / 2 + .1, 4)
    [N.schild(k, (-.45 + i * .45, .26, 1.98), .17, 0, -.3) for i in range(3)]; [N.fahne(k, (g * 1.5, 0, 2.02), 1.75 + .2 * l) for g in (1, -1)]; N.licht(k, (1.95, 0, 1.9), .9)
    if l: N.vorrat(k, (-1.7, 0, -.25), 2); N.licht(k, (-1.95, 0, 1.9), .9)
    k.mark('spots', (0, .05, 1.0), PI)
# ---------- Schießplatz: Haus und Schutzdach hinten, Zielscheiben vorn ----------
def range_(k, f, l):
    N = K[f]; N.base(k); N.haus(k, l, (-1.05, 0, -1.45), 1.95, 1.05); N.dach(k, l, (1.2, 0, -1.45), 1.75, 1.1, .95)
    N.waffen(k, (1.2, 0, -1.55), 0, 4, 'bow'); n = 4 if l else 3
    for i in range(n): x = -1.5 + 3.0 * i / (n - 1); N.ziel(k, (x, 0, .05 - (i % 2) * .12), .12 * (n / 2 - .5 - i) * .6, 1.15); k.box(0xe8dcc0, (x, .035, 1.45), (.55, .02, .08), b=0); N.koecher(k, (x + .32, 0, 1.55))
    [N.fahne(k, (g * 2.02, 0, 1.75 if g < 0 else -.45), 1.8 + .15 * l) for g in (1, -1)]; N.zaun(k, [(-1.2, 2.1), (1.3, 2.1)], .3); N.vorrat(k, (1.75, 0, 1.6), 3); [hayb(k, (-1.98, y, z), r) for y, z, r in ((0, .9, PI / 2), (0, .5, PI / 2 + .2), (.24, .7, PI / 2 + .1))][: 2 + l]
    k.mark('spots', (0, 0, 1.5), PI)
# ---------- Reiterhof: Stall mit Pferden, Koppel, Tränke ----------
def stall3(k, f, l, p, w, d, n):
    N = K[f]; x0, _, z0 = p; N.dach(k, l, p, w, d, 1.0)
    for i in range(n + 1): x = x0 - w / 2 + .1 + (w - .2) * i / n; k.box(N.HOLZ, (x, 0, z0 - .05), (.07, .55, d * .72), b=0)
    for i in range(n): x = x0 - w / 2 + .1 + (w - .2) * (i + .5) / n; k.box(STRAW, (x, 0, z0 + .05), (w / n - .2, .06, d * .7), b=0); N.ross(k, (x, .05, z0 - .02), 0, i + 2 * l, 1.0); k.box(N.HOLZ2, (x, .3, z0 + d * .34), (w / n - .12, .07, .05), b=0)
def stable(k, f, l):
    N = K[f]; N.base(k)
    if l: N.haus(k, 1, (-1.28, 0, -1.4), 1.6, 1.2); stall3(k, f, l, (.98, 0, -1.35), 2.2, 1.15, 3)
    else: stall3(k, f, l, (0, 0, -1.4), 3.5, 1.2, 4)
    R = 2.08; N.zaun(k, [(-R, -.2), (-R, 2.05), (-.4, 2.05)]); N.zaun(k, [(.55, 2.05), (R, 2.05), (R, -.2)]); N.ross(k, (-1.05, 0, .75), 1.1, 1, 1.12); N.ross(k, (.35, 0, 1.15), -2.1, 3, 1.1); l and N.ross(k, (-.55, 0, 1.6), 2.5, 4, 1.05)
    k.box(N.HOLZ, (1.6, 0, .65), (.34, .24, .95), b=0); k.box(0x4fa8bf, (1.6, .2, .65), (.24, .05, .84), b=0); [hayb(k, (-1.62, y, z), PI / 2 + r) for y, z, r in ((0, 1.2, 0), (0, 1.55, .1), (.24, 1.38, -.1))]
    [N.fahne(k, (g * 2.05, 0, 2.08), 1.75 + .15 * l) for g in (1, -1)]; N.vorrat(k, (-1.75, 0, -.35), 2); k.mark('spots', (0, 0, .5), PI)
# ---------- Markt: Stände mit Waren, Karren, Säcke ----------
WAREN = [0xd0342c, 0xe6a52e, 0x7fae4a, 0x8e6bd8, 0xd8c08a, 0xc86a3a]
def market(k, f, l):
    N = K[f]; N.base(k); platz(k, (0, 0, .2), 3.6, 3.0, N.SAND)
    if l: N.haus(k, 1, (0, 0, -1.55), 2.6, 1.05)
    P = ((-1.35, -.05, .25), (1.35, -.05, -.25), (-1.3, 1.35, .1), (1.3, 1.35, -.1)) if l else ((-1.3, -1.1, 0), (1.3, -1.1, 0), (-1.3, .7, .2), (1.3, .7, -.2))
    for i, (x, z, r) in enumerate(P): N.stand(k, (x, 0, z), r, i)
    cart(k, (0, 0, .9 if l else -1.2), PI / 2 + .3, None); [sack_(k, (x, 0, z), c) for x, z, c in ((-.3, .05, 0xd8c08a), (-.1, -.12, 0xe6c88a), (.35, 1.75, 0xd8c08a))]; N.vorrat(k, (.5, 0, -.1 if l else .2), 2)
    [N.fahne(k, (g * 2.05, 0, 2.05), 1.8 + .2 * l) for g in (1, -1)]; N.licht(k, (0, 0, 2.0), .95); k.mark('spots', (0, 0, .6), PI)
# ---------- Waffenschmiede (2×2): Werkstatt, Esse, Amboss, Ständer ----------
def arms(k, f, l=0):
    N = K[f]; N.base(k, 2.88, 2.88, 10); N.dach(k, 0, (-.45, 0, -.8), 1.75, 1.05, .95); N.esse(k, (.85, 0, -.72)); anvil(k, (.35, 0, .3), .3)
    k.cyl(N.HOLZ, (.95, 0, .42), .16, .28, 8); k.cyl(0x4fa8bf, (.95, .27, .42), .135, .015, 8); table(k, (-.5, 0, -.7), .9, .36, .36); [k.rod(STEEL, (-.8 + i * .16, .39, -.82), (-.75 + i * .16, .39, -.55), .018, 4) for i in range(4)]
    N.waffen(k, (-.75, 0, .55), .25, 3); [N.schild(k, (-.8 + i * .44, .2, 1.22), .19, 0, -.3) for i in range(2)]; N.fahne(k, (-1.3, 0, 1.22), 1.7); N.vorrat(k, (1.05, 0, 1.1), 2, .95); grindstone(k, (.2, 0, -.15), .4)
    [k.ball(0x2a2624, (.45 + k.R(-.12, .12), .05, -.35 + k.R(-.08, .08)), .06, 0) for _ in range(4)]; k.mark('spots', (.1, 0, .5), .4)
# ---------- Haus der Gelehrten (2×2) ----------
def know(k, f, l=0):
    N = K[f]; N.base(k, 2.88, 2.88, 10); N.haus(k, 1, (-.1, 0, -.5), 1.95, 1.1); N.wissen(k); N.fahne(k, (-1.32, 0, 1.22), 1.65); k.mark('spots', (0, 0, .95), PI)
# ---------- Belagerungswerk: Werkstatt, halbfertiges Wurfgerät, Stämme ----------
def siege(k, f, l=0):
    N = K[f]; N.base(k); N.haus(k, 0, (-1.15, 0, -1.4), 1.85, 1.15); N.dach(k, 1, (1.05, 0, -1.35), 2.0, 1.25, 1.2)
    catapult_(k, (.95, .0, -1.3), PI / 2, .78, .8); catapult_(k, (-.35, .0, .75), -.4, .85, 1.)
    stp(k, (1.35, 0, 1.0), 3, 4, 1.25, .1, .2); [wheel(k, (x, .25, z), .25, PI / 2 + r) for x, z, r in ((-1.75, .55, .2), (-1.75, .95, -.1))]; [trestle(k, x, 1.65, .36, .5, 0) for x in (.35, 1.0)]; lg(k, (.68, .46, 1.65), 1.2, .1, 0)
    N.vorrat(k, (-1.6, 0, -.25), 2); [N.fahne(k, (g * 2.05, 0, 2.05), 1.8) for g in (1, -1)]; N.licht(k, (-1.95, 0, 1.6), .9); k.mark('spots', (.2, 0, .4), PI)
# ---------- Vorratslager, Holzplatz, Steingrube (3×2) ----------
def store(k, f, l=0):
    N = K[f]; N.base(k, 4.4, 2.88, 11); N.speicher(k)
    [sack_(k, (x, 0, z), c, 1.15) for x, z, c in ((.75, .95, 0xd8c08a), (1.05, .78, 0xe6c88a), (1.0, 1.12, 0xc8a46a))]; N.vorrat(k, (1.55, 0, 1.0), 2); [N.fahne(k, (g * 2.05, 0, 1.22), 1.6) for g in (1, -1)]; k.mark('spots', (.2, 0, .9), PI)
def wood(k, f, l=0):
    N = K[f]; N.base(k, 4.4, 2.88, 11); N.dach(k, 0, (-1.0, 0, -.72), 2.1, 1.15, 1.0); [T2.planks_(k, (-1.5 + i * 1.0, 0, -.72), 5 - 2 * i, .5, .9) for i in range(2)]; T2.logs_(k, (1.25, 0, -.72), 3, 4, 1.35, .12, 0)
    [trestle(k, x, .55, .36, .5, 0) for x in (-.45, .45)]; log(k, (0, .47, .55), 1.45, .12, 0); T2.saw2(k, (.1, .3, .55), PI / 2, .8); k.cyl(BARK, (1.35, 0, .7), .2, .28, 8, .92); k.cyl(CUT, (1.35, .27, .7), .18, .02, 8); k.rod(WOOD2, (1.33, .3, .7), (1.62, .62, .78), .022, 4); k.box(STEEL, (1.31, .27, .69), (.05, .16, .12), (0, .2, -.7), b=0)
    [k.box(mix(CUT, WOOD, k.R(0, .5)), (1.35 + math.cos(a) * .34, .0, .7 + math.sin(a) * .34), (.22, .07, .08), (0, a, 0), b=0) for a in (.6, 1.7, 2.9, 4.2, 5.3)]; T2.chip(k, -.7, .7, .25, .95, 10); N.vorrat(k, (-1.55, 0, .55), 2)
    [N.fahne(k, (g * 2.05, 0, 1.22), 1.6) for g in (1, -1)]; k.box(T, (-1.25, 0, 1.05), (.55, .16, .3), b=0, m='t'); k.box(0x5a4632, (-1.25, .16, 1.05), (.47, .01, .22), b=0); [k.rod(STEEL if i % 2 else WOOD2, (-1.4 + i * .1, .17, 1.05), (-1.36 + i * .1, .4, 1.0), .016, 4) for i in range(4)]; k.mark('spots', (0, 0, 1.0), PI)
def stone(k, f, l=0):
    N = K[f]; N.base(k, 4.4, 2.88, 10); A, B = N.FELS, N.FELS2
    for x, w, h, z, d in ((-1.55, .95, 1.15, -.95, .85), (-.65, .95, 1.5, -1.0, .8), (.2, .85, 1.2, -1.05, .7), (-1.25, .9, .62, -.4, .6), (-.35, .9, .78, -.5, .6), (.45, .6, .5, -.6, .55)): k.box(mix(A, B, k.R(0, .8)), (x, 0, z), (w, h, d), (0, k.R(-.06, .06), 0), b=.05); k.box(N.KRONE, (x, h - .015, z - .02), (w * .86, .03, d * .8), b=0)
    [k.rock(mix(A, B, k.R()), (x, .06, z), r, 9) for x, z, r in ((-1.95, .1, .2), (.85, -.2, .15), (-.9, .15, .13), (.15, .05, .12))]
    [k.box(mix(A, B, .3), (x, y, z), (.4, .24, .3), (0, r, 0), b=.02) for x, y, z, r in ((-1.2, 0, .95, .1), (-.76, 0, .9, -.08), (-.98, .24, .92, .2), (-.3, 0, 1.0, .3))]; N.dach(k, 0, (1.45, 0, -.62), 1.35, 1.05, .9); table(k, (1.45, 0, -.65), .8, .4, .34); k.box(B, (1.4, .34, -.65), (.34, .2, .26), (0, .2, 0), b=.02)
    with k.at((.35, 0, .45), -.75):                                     # Hebebaum mit Block
        c = N.HOLZ; [k.rod(c, (g * .3, 0, .1), (0, 1.5, 0), .05, 5) for g in (1, -1)]; k.rod(c, (0, 0, -.55), (0, 1.5, 0), .05, 5); k.beam(c, (0, 1.38, -.3), (0, 1.58, .55), .07, .07, 0); k.rod(ROPE, (0, 1.54, .5), (0, .78, .5), .014, 4); k.box(A, (0, .5, .5), (.3, .22, .26), b=.02)
    cart(k, (1.3, 0, .75), .5, None); [k.rock(mix(A, B, k.R()), (1.3 + k.R(-.15, .15), .32, .75 + k.R(-.1, .1)), .1, 7) for _ in range(3)]; [N.fahne(k, (g * 2.05, 0, 1.22), 1.6) for g in (1, -1)]; k.mark('spots', (-.4, 0, .5), PI)
# ---------- Verzeichnis ----------
ARTEN = {'barracks': (barracks, 2), 'range': (range_, 2), 'stable': (stable, 2), 'market': (market, 2), 'temple': (None, 2), 'tower': (None, 2), 'arms': (arms, 1), 'know': (know, 1), 'siege': (siege, 1), 'castle': (None, 1), 'store': (store, 1), 'wood': (wood, 1), 'stone': (stone, 1), 'harbor': (None, 1)}
def alle(f, G):
    """Alle Gebäude des Volks f. G = Namensraum seines Moduls: dort definierte b_<art>(k, l) gehen den Grundrissen hier vor.
    Dazu hall_0..2, fhome_<stufe><variante> (a, b, c), uniq, walls_c, walls_a, gates aus G"""
    o = {}
    for a, (fn, n) in ARTEN.items():
        own = G.get('b_' + a)
        for l in range(n): o[f'n{f}_{a}_{l}'] = (lambda g, l: lambda k: g(k, l))(own, l) if own else (lambda g, l: lambda k: g(k, f, l))(fn, l)
    o |= {f'hall_{a}_{f}': G[f'hall_{a}'] for a in range(3)} | {f'uniq_{f}': G['uniq']} | {f'n{f}_{n}': G[n] for n in ('walls_c', 'walls_a', 'gates')}
    o |= {f'fhome_{f}_{s}' + ('' if v == 'a' else '_' + v): G[f'home_{s}{v}'] for s in range(3) for v in 'abc'}
    return o
