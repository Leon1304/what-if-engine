# Volk 42 Niederländer (Republik der Vereinigten Niederlande, 16./17. Jahrhundert), frei nach der Geschichte: Stolphöfe unter hohen Reetpyramiden, grün gestrichene Holzhäuser von der Zaan mit weißen
# Leisten, später Backstein mit weißen Bändern, Treppen-, Hals- und Glockengiebel, blaugrau glasierte Pfannen, Speicher mit Kranbalken. Dazu Kanäle, Zugbrücken, Schleuse, Poldermühlen, Tulpenbeete in
# Streifen, Käse, schwarzbunte Kühe, Kopfweiden, Sternschanze mit Erdwällen. Zeichen: ein goldenes Pfeilbündel auf Spielerfarbe. Spielerfarbe in Läden, Türen, Fahnen, Mühlensegeln, Giebelfeldern, Booten.
# Haupthallen, Wohnhäuser (je Stufe drei Varianten), Volksbau Schleuse mit Windmühle, alle Bauten, Mauern, Tor.
from preussen import *
from schweiz import kuh
from civic import fluegel, gitterfl
ROS, ROS2, ROS3, WB, WB2, GELB = 0xc07146, 0xa35a36, 0xd08a5e, 0xf7f3e8, 0xdfd8c6, 0xd9a85c          # Backstein (warm), weiße Bänder, gelber Geeltjes-Ziegel
GRZ, GRZ2, TEER, TEER2, BLST, BLST2 = 0x2f6b52, 0x255743, 0x2e3036, 0x444850, 0x8b949a, 0x737c83      # Zaangrün, geteertes Holz, Blaustein
EIC, EIC2, DEL, POL, KLI, KLI2, KLB = 0x86694a, 0x5f4a35, 0xb09672, 0x86a052, 0xb59a84, 0x9c8370, 0xa39a86   # Eiche, Dielen, Polderwiese, Klinkerpflaster, Klei
WAS, WAS2, ERD, ERD2, GRA, GRA2 = 0x3f8494, 0x74b0ba, 0x6d5138, 0x7f6146, 0x7a9a48, 0x90ac58          # Kanalwasser, Erde, Grassoden
HUT, LED, SRG, SRG2 = 0x26242a, 0x7a5436, 0x9fb7bd, 0x7f9aa2                                          # Filz, Leder, Blei
DB = (0x4e6072, 0x42525f, 0x637686, .3, .045, .02)                      # blaugrau glasierte Pfannen
DO = (0xd0703c, 0xb95c30, 0xe08850, .3, .045, .03)                      # orangerote Pfannen
REET = (0xb59c68, 0x9d8556, 0x86714a, .35, .08, .3)                     # Reet
STF = lambda u, i: .12 < u < .2 or .8 < u < .88
# ====================================================================== Zeichen, Fahnen, Figuren
def pfeile42(k, p, s=.2, ry=0, c=GOLD, n=5):
    """Pfeilbündel: gespreizte Pfeile, in der Mitte vom Band gehalten; s = halbe Höhe"""
    with k.at(p, ry):
        for i in range(n):
            a = (i - (n - 1) / 2) * .27; S, C_ = math.sin(a), math.cos(a); q = lambda u, v: (u * C_ + v * S, v * C_ - u * S, .004 + i * .0016); g = .045 * s / .5; k.add([q(-g, -.85 * s), q(g, -.85 * s), q(g, .72 * s), q(-g, .72 * s)], [(0, 1, 2, 3)], c, jit=.03); k.add([q(-g * 3, .62 * s), q(g * 3, .62 * s), q(0, 1.05 * s)], [(0, 1, 2)], tint(c, 1.1), jit=0); k.add([q(-g * 2.4, -1.0 * s), q(0, -.84 * s), q(g * 2.4, -1.0 * s), q(g * 2.4, -.7 * s), q(0, -.56 * s), q(-g * 2.4, -.7 * s)], [(0, 1, 4, 5), (1, 2, 3, 4)], WB, jit=0)
        qd(k, WB, (0, -.13 * s, .015), (.42 * s, .2 * s))
def schild42(k, p, r=.15, ry=0, c=T):
    """Wappenstein: weißer Rahmen, Feld in Spielerfarbe, Pfeilbündel"""
    with k.at(p, ry): pl(k, WB, (0, -r * 1.15, 0), (r * 2.2, r * 2.3, .03)); qd(k, c, (0, -r * 1.0, .032), (r * 1.85, r * 2.0)); pfeile42(k, (0, 0, .034), r * .8)
def flagge42(k, p, h=1.7, w=.56, l=.4, ry=0, r=.024):
    """Fahne in Spielerfarbe mit weißem Mittelstreifen und Pfeilbündel im Obereck; weht beim rechten Mast nach innen"""
    x, y, z = p; ry = PI if not ry and x > .95 else ry; k.rod(WB, p, (x, y + h, z), r, 6, .7); k.ball(GOLD, (x, y + h + .03, z), .042, 0)
    with k.at((x, y + h - l - .05, z), ry):
        X = [(0, 0), (w * .34, .035), (w * .67, -.02), (w, .04)]
        for a, b in zip(X, X[1:]):
            for y0, y1, c in ((0, .36, T), (.36, .64, WB), (.64, 1, T)): k.add([(a[0], y0 * l, a[1]), (b[0], y0 * l, b[1]), (b[0], y1 * l, b[1]), (a[0], y1 * l, a[1])], [(0, 1, 2, 3), (3, 2, 1, 0)], c, mt(c), jit=0)
        for e in (1, -1): V = [(w * .17 - .115, l * .5 - .13, .03 * e + .017), (w * .17 + .115, l * .5 - .13, .03 * e + .017), (w * .17 + .115, l * .5 + .13, .03 * e + .017), (w * .17 - .115, l * .5 + .13, .03 * e + .017)]; k.add(V, [(0, 1, 2, 3) if e > 0 else (3, 2, 1, 0)], T, 't', jit=0); pfeile42(k, (w * .17, l * .5, .017 + e * .036), .105, 0 if e > 0 else PI, n=3)
def behang42(k, p, w=.26, h=.66, ry=0):
    """Wandtuch in Spielerfarbe mit weißem Band und Pfeilbündel"""
    with k.at(p, ry): k.rod(EIC2, (-w / 2 - .04, .01, .025), (w / 2 + .04, .01, .025), .017, 4); qd(k, WB, (0, -h, .03), (w, h)); qd(k, T, (0, -h * .97, .034), (w * .86, h * .97)); qd(k, WB, (0, -h * .88, .036), (w * .86, .05)); pfeile42(k, (0, -h * .42, .037), w * .4, n=3)
def lt42(k, p, ry=0, c=T, s=1., art='mann', haut=HAUT, feder=None):
    """Zierfigur: breitkrempiger Hut, weißer Kragen; art mann, frau (Haube, Schürze), musk (Muskete geschultert), pike"""
    with k.at(p, ry, s):
        if art == 'frau': lat(k, [(.1, 0), (.105, .03), (.055, .22), (.065, .34)], [c, c, c], 7); k.add([(-.045, .03, .108), (.045, .03, .108), (.03, .22, .062), (-.03, .22, .062)], [(0, 1, 2, 3)], WB, jit=0); k.ball(haut, (0, .4, 0), .053, 0); k.ball(WB, (0, .418, -.016), (.066, .058, .062), 0)
        else:
            lat(k, [(.05, 0), (.052, .1), (.092, .13), (.088, .2), (.062, .35)], [HUT, c, c, c], 7); k.ball(haut, (0, .4, 0), .053, 0); k.cyl(HUT, (0, .432, 0), .118, .016, 8, .97); lat(k, [(.06, .446), (.05, .51)], HUT, 7, cap=HUT); feder and k.beam(feder, (-.05, .47, .02), (-.1, .56, -.08), .03, .012, 0, mt(feder)); k.beam(GOLD if c == T else T, (-.075, .19, .06), (.05, .33, .056), .028, .014, 0, 'v' if c == T else 't')
        lat(k, [(.092, .325), (.045, .37)], WB, 7, cap=False)
        if art == 'musk': k.rod(EIC2, (.09, .12, .07), (.1, .5, -.1), .015, 4); k.rod(0x8d949a, (.099, .42, -.063), (.105, .66, -.17), .01, 4)
        elif art == 'pike': k.rod(EIC, (.11, 0, .05), (.11, 1.15, .05), .011, 4); k.cone(STEEL, (.11, 1.14, .05), .02, .1, 4); k.rod(haut, (.06, .28, .02), (.11, .27, .05), .02, 4)
def kuh42(k, p, ry=0, s=1., g=False): kuh(k, p, ry, s, 0xf2efe6, 0x2a272a, g)
# ====================================================================== Backstein: Mauern, Fenster, Türen
def mauer42(k, p, w, h, d, ry=0, c=ROS, B=(), sockel=.12, n=10, ecken=True, traufe=True):
    """Backsteinkörper mit Blausteinsockel, weißen Bändern in den Höhen B, weißen Ecksteinen und Traufgesims"""
    with k.at(p, ry):
        bx(k, BLST, (0, 0, 0), (w + .07, sockel, d + .07)); bx(k, c, (0, sockel, 0), (w, h - sockel, d)); [bx(k, WB, (0, y, 0), (w + .024, .04, d + .024)) for y in B]; traufe and bx(k, WB, (0, h - .055, 0), (w + .09, .06, d + .09))
        for i in range(n): L, D, r = ((w, d, 0), (d, w, PI / 2), (w, d, PI), (d, w, -PI / 2))[i % 4]; a = k.at((0, 0, 0), r); a.__enter__(); pl(k, mix(c, k.pick((ROS2, ROS3)), .8), (k.R(-.44, .44) * L, k.R(sockel + .03, h - .12), D / 2), (.12, .045, .01)); a.__exit__(None, None, None)
        ecken and [bx(k, WB2, (x * (w / 2 - .03), sockel + (h - sockel) * (i + .35) / 4, z * (d / 2 - .03)), (.1, .07, .1)) for x in (1, -1) for z in (1, -1) for i in range(4)]
def kf(k, p, w=.18, h=.34, ry=0, laden=True, sturz=True, licht=True):
    """Kreuzstockfenster: oben Bleiglas, unten Läden in Spielerfarbe, weißer Sturz"""
    with k.at(p, ry):
        pl(k, WB, (0, -.028, 0), (w + .06, h + .056, .024)); qd(k, GLOW if licht else 0x51606a, (0, 0, .026), (w, h), 'g' if licht else 'v'); qd(k, WB, (0, 0, .03), (.02, h)); qd(k, WB, (0, h * .54, .031), (w, .024))
        if laden: [(pl(k, T, (e * (w / 2 + .03 + w * .24), -.02, 0), (w * .46, h * .56, .03)), qd(k, WB, (e * (w / 2 + .03 + w * .24), h * .25, .032), (w * .3, .022))) for e in (1, -1)]
        if sturz: pl(k, WB, (0, h + .045, 0), (w + .13, .045, .035))
def luke42(k, p, w=.26, h=.34, ry=0, bogen=True):
    """Ladeluke des Speichers: zwei Bretterflügel in Spielerfarbe, Eisenbänder"""
    with k.at(p, ry): pl(k, WB, (0, -.03, 0), (w + .07, h + .045, .022)); qd(k, T, (0, 0, .024), (w, h)); bogen and (disc_half(k, WB, (0, h + .01, .02), w / 2 + .035, 7), disc_half(k, T, (0, h, .026), w / 2, 7)); qd(k, HUT, (0, 0, .028), (.014, h + (w * .45 if bogen else 0))); [qd(k, HUT, (0, h * t, .029), (w * .9, .02)) for t in (.18, .76)]
def kranb(k, p, L=.34, last=None, ry=0, tief=.8):
    """Kranbalken mit Rolle, Seil und Haken, p = Ansatz an der Wand; last = 'ballen' | 'fass'"""
    with k.at(p, ry):
        k.beam(EIC2, (0, 0, -.12), (0, 0, L), .06, .07, 0); k.cyl(IRON, (-.02, -.06, L - .06), .04, .04, 7, 1, (0, 0, -PI / 2)); t = tief if last else .3; k.rod(ROPE, (0, -.05, L - .03), (0, -t, L - .03), .01, 3)
        if last == 'ballen': ballen(k, (0, -t - .2, L - .03), .75)
        elif last: bar(k, (0, -t - .3, L - .03), .85)
def treppe42(k, p, ry=0, w=.42, n=2): 
    """Beischlag aus Blaustein"""
    with k.at(p, ry): stu(k, (0, 0, .0), w, n, .1, .05, BLST)
# ====================================================================== Giebel
def umriss(k, p, P, ry=0, t=.13, c=ROS, rand=WB, e=.022, l=.045, m=None):
    """Symmetrische Giebelscheibe aus halbem Umriss P = [(x, y) von unten nach oben], weiß gesäumt"""
    with k.at(p, ry):
        for (x0, y0), (x1, y1) in zip(P, P[1:]):
            if y1 - y0 > 1e-4: [k.add([(-x0, y0, t / 2 * s), (x0, y0, t / 2 * s), (x1, y1, t / 2 * s), (-x1, y1, t / 2 * s)], [(0, 1, 2, 3)[::s] if x1 > 1e-3 else (0, 1, 2)[::s]], c, m or mt(c), jit=.02) for s in (1, -1)]
            z = t / 2 + e; dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy); nx, ny = -dy / L * l, dx / L * l
            for s in (1, -1):
                f = (lambda q: q) if s > 0 else (lambda q: q[::-1]); A, B, C_, D = (s * x0, y0), (s * x1, y1), (s * (x1 + nx), y1 + ny), (s * (x0 + nx), y0 + ny); A, B = (s * (x0 - nx * .2), y0 - ny * .2), (s * (x1 - nx * .2), y1 - ny * .2)
                k.add([(*q, z) for q in (A, B, C_, D)] + [(*q, -z) for q in (A, B, C_, D)], [f((0, 1, 2, 3)), f((7, 6, 5, 4)), f((0, 4, 5, 1)), f((2, 6, 7, 3))], rand, mt(rand), jit=.02)
def giebel42(k, p, w, h, ry=0, art='treppe', c=ROS, t=.14, stein=True):
    """Hausgiebel: treppe (Stufen mit weißen Platten), glocke, hals (Halsgiebel mit weißen Klauenstücken und Frontispiz), schnabel (Speicher), leiste; p = Mitte auf Traufhöhe"""
    with k.at(p, ry):
        if art == 'treppe':
            n = max(4, round(h / .2)); q = h / n
            for i in range(n):
                b = w * (1 - i / n) + .03; u = w / n / 2; bx(k, c, (0, i * q, 0), (b, q + (.08 if i == n - 1 else 0), t)); i < n - 1 and [bx(k, WB, (s * (b / 2 - u / 2), (i + 1) * q, 0), (u + .05, .035, t + .05)) for s in (1, -1)]; i % 2 == 0 and i < n - 1 and bx(k, WB, (0, i * q + q * .35, 0), (b + .014, .038, t + .016))
            bx(k, WB, (0, h + .08, 0), (w / n + .1, .04, t + .05)); bx(k, c, (0, h + .12, 0), (.07, .1, .07)); k.ball(WB, (0, h + .25, 0), .04, 0)
        elif art == 'glocke': umriss(k, (0, 0, 0), [(x * w, y * h) for x, y in ((.51, 0), (.51, .12), (.44, .2), (.35, .34), (.28, .52), (.25, .7), (.25, .8))] , 0, t, c); k.add([(math.cos(a) * w * .25, h * .8 + math.sin(a) * h * .2, z) for z in (t / 2 + .012, -t / 2 - .012) for a in [i / 6 * PI for i in range(7)]], [tuple(range(7)), tuple(range(7, 14))[::-1]] + [(i, 7 + i, 8 + i, i + 1) for i in range(6)], WB, jit=.02); bx(k, WB, (0, h * .77, 0), (w * .56, .045, t + .06)); k.ball(WB, (0, h + .05, 0), .045, 0)
        elif art == 'hals':
            b = w * .25; umriss(k, (0, 0, 0), [(w * .51, 0), (w * .51, h * .1), (b, h * .1), (b, h * .82)], 0, t, c)
            for s in (1, -1):                                           # Klauenstücke mit Volute
                V = [(b + .01, .12), (.5 * w, .12), (.49 * w, .22), (.42 * w, .3), (.35 * w, .33), (.31 * w, .46), (.29 * w, .66), (b + .01, .7)]; V = [(s * x, y * h) for x, y in V]; n = 8; F = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [((i + 1) % n, i, n + i, n + (i + 1) % n) for i in range(n)]; k.add([(x, y, z) for z in (t / 2 - .02, -t / 2 + .02) for x, y in V], F if s > 0 else [f[::-1] for f in F], WB, jit=.03); [disc(k, WB2, (s * w * .43, h * .19, z), h * .05, 7) for z in (t / 2 - .012,)]
            bx(k, WB, (0, h * .8, 0), (w * .6, .05, t + .07)); k.add([(-w * .3, h * .8 + .05, z) for z in (t / 2 + .02, -t / 2 - .02)] + [(w * .3, h * .8 + .05, z) for z in (t / 2 + .02, -t / 2 - .02)] + [(0, h, z) for z in (t / 2 + .02, -t / 2 - .02)], [(0, 2, 4), (3, 1, 5), (2, 3, 5, 4), (1, 0, 4, 5)], WB, jit=.02); disc(k, T, (0, h * .8 + .05 + h * .06, t / 2 + .026), h * .045, 7)
        elif art == 'schnabel': b = .13; umriss(k, (0, 0, 0), [(w * .51, 0), (w * .51, h * .08), (b, h * .86), (b, h)], 0, t, c); bx(k, WB, (0, h, 0), (.34, .045, t + .07)); bx(k, WB, (0, h * .3, 0), (w * .74, .036, t + .016))
        else: umriss(k, (0, 0, 0), [(w * .52, 0), (0, h)], 0, t, c, WB, .02, .05)
        if stein and art in ('treppe', 'glocke'): schild42(k, (0, h * .52, t / 2), min(.09, w * .1))
def haus42(k, p, w, h, d, rh, ry=0, art='treppe', nf=2, c=ROS, S=DB, st=2, tx=0., speicher=False, kran=True, last=None, tuer='klon', seiten=(1, -1), hart=None, laden=True, stufen=2):
    """Giebelhaus am Kanal: Backstein mit weißen Bändern, Giebel zur Straße, Kreuzstockfenster oder (speicher) Ladeluken in der Mitte, Kranbalken unter dem First"""
    with k.at(p, ry):
        q = (h - .14) / st; Y = [.14 + q * j for j in range(st)]; z = d / 2; mauer42(k, (0, 0, 0), w, h, d, 0, c, [y + q * .2 for y in Y[1:]] + [y + q * .82 for y in Y], .12, 6, True, False); rf(k, S, (0, h - .02, 0), d - .16, w, rh * (.8 if art in ('treppe', 'schnabel', 'leiste') else .62), .05, PI / 2, 4, .27, None, None, .0); giebel42(k, (0, h, z - .065), w + .02, rh, 0, art, c); giebel42(k, (0, h, -z + .065), w + .02, rh, PI, hart or ('leiste' if art in ('glocke', 'hals') else art), c, stein=False) if (hart or art) else None
        fw, fh = min(.19, w / nf * .4), q * .56
        for j, y in enumerate(Y):
            for i in range(nf):
                x = (i - (nf - 1) / 2) * w / nf * (1 if nf > 1 else 0)
                if speicher: x = x * (1.12 if nf == 2 else 1.)
                if j == 0 and abs(x - tx) < w * .2 + .06: continue
                kf(k, (x, y + q * .24, z), fw, fh, 0, laden and (w / nf > fw * 2.05))
            if speicher and (j or tuer is None): luke42(k, (0, y + q * .14, z), min(.28, w * .26), q * .56)
        for e in seiten: [kf(k, (e * w / 2, y + q * .26, u * d * .25), min(.17, d * .14), fh * .95, e * PI / 2, False) for y in Y for u in (1, -1)]
        [kf(k, (u * w * .24, y + q * .26, -z), min(.17, w * .2), fh * .95, PI, False, False) for u in ((1, -1) if w > .8 else (0,)) for y in Y]
        if tuer == 'klon': btor(k, (tx, .06, z), min(.28, w * .3), min(.52, q * .78), 0, T, WB); treppe42(k, (tx, 0, z), 0, min(.28, w * .3) + .14, stufen) if stufen else None
        elif tuer == 'voll': tuer31(k, (tx, 0, z), min(.34, w * .3), min(.54, q * .7), 0, q > .6, stufen, WB)
        elif tuer == 'tor': pl(k, WB, (tx, 0, z), (w * .5, min(.6, q * .85), .035)); [qd(k, T, (tx + e * w * .11, .03, z + .037), (w * .2, min(.55, q * .78))) for e in (1, -1)]; [qd(k, HUT, (tx, min(.55, q * .78) * t, z + .041), (w * .42, .025)) for t in (.25, .78)]
        if art == 'treppe' or art == 'schnabel': luke42(k, (0, h + rh * .1, z + .005), .17, rh * .2, 0, False) if speicher else kf(k, (0, h + rh * .12, z + .005), .14, rh * .22, 0, False)
        else: kf(k, (0, h + rh * .18, z + .005), min(.15, w * .2), rh * .28, 0, False) if not speicher else luke42(k, (0, h + rh * .16, z + .005), min(.2, w * .24), rh * .26)
        if kran: kranb(k, (0, h + rh * (.74 if art not in ('treppe', 'schnabel') else .74), z), .3, last, 0, h * .55)
def schorn42(k, p, h=.45, w=.18): x, y, z = p; bx(k, ROS2, p, (w, h, w)); bx(k, WB, (x, y + h * .72, z), (w + .03, .035, w + .03)); bx(k, BLST2, (x, y + h, z), (w + .06, .04, w + .06)); [k.cyl(ROS3, (x + e * w * .2, y + h + .04, z), .035, .09, 6, .8) for e in (1, -1)]
# ====================================================================== Holzhaus von der Zaan, Stolphof
def zaan(k, p, w, h, d, rh, ry=0, c=GRZ, S=DO, tx=0., nf=2, art='spitz', st=1, tuer=True, vorbau=False):
    """Grün gestrichenes Holzhaus: waagrechte Bretter, weiße Eckleisten, weißer Zierrand am Giebel (Giebel nach +z)"""
    with k.at(p, ry):
        c2 = GRZ2 if c == GRZ else tint(c, .82); z = d / 2; bx(k, ROS, (0, 0, 0), (w + .03, .12, d + .03)); bx(k, c, (0, .12, 0), (w, h - .12, d)); m = max(3, round((h - .12) / .13))
        for i in range(m): bx(k, c2, (0, .12 + (h - .12) * i / m, 0), (w + .014, .022, d + .014))
        [bx(k, WB, (x * (w / 2 - .02), .12, y * (d / 2 - .02)), (.075, h - .12, .075)) for x in (1, -1) for y in (1, -1)]
        for s in (1, -1):
            k.add([(-w / 2, h, s * (z - .004)), (w / 2, h, s * (z - .004)), (0, h + rh, s * (z - .004))], [(0, 1, 2)[::s]], c, jit=.02); [k.add([(-w / 2 * (1 - t), h + rh * t, s * z), (w / 2 * (1 - t), h + rh * t, s * z), (w / 2 * (1 - t - .035), h + rh * (t + .035), s * z), (-w / 2 * (1 - t - .035), h + rh * (t + .035), s * z)], [(0, 1, 2, 3)[::s]], c2, jit=0) for t in (.2, .4, .6)]
            bx(k, WB, (0, h - .035, s * z), (w + .05, .05, .05)); [k.beam(WB, (e * (w / 2 + .09), h - .04, s * (z + .07)), (0, h + rh + .07, s * (z + .07)), .075, .035, 0) for e in (1, -1)]; bx(k, WB, (0, h + rh - .02, s * (z + .075)), (.055, .3, .055)); k.ball(WB, (0, h + rh + .31, s * (z + .075)), .035, 0)
        rf(k, S, (0, h, 0), d, w, rh, .06, PI / 2, 4, .28, None, None, .05); q = (h - .14) / st
        for j in range(st): [kf(k, (x, .14 + q * j + q * .26, z), min(.18, w / nf * .36), q * .5, 0, w / nf > .4) for x in [(i - (nf - 1) / 2) * w / nf for i in range(nf)] if j or not tuer or abs(x - tx) > .27]
        [kf(k, (e * w / 2, .14 + q * j + q * .26, u * d * .22), .16, q * .48, e * PI / 2, True) for e in (1, -1) for j in range(st) for u in ((1, -1) if d > 1.2 else (0,))]; [kf(k, (u * w * .24, .14 + q * j + q * .26, -z), .16, q * .48, PI, False) for u in (1, -1) for j in range(st)]; kf(k, (0, h + rh * .16, z), .15, min(.24, rh * .3), 0, False); tuer and btor(k, (tx, .06, z), .27, min(.52, q * .74), 0, T, WB)
def stolp(k, p, w, h, rh, ry=0, S=REET, tx=.0, spiegel=True):
    """Stolphof aus Nordholland: niedrige Backsteinwände unter hoher Reetpyramide, vorn ein Spiegel aus Pfannen"""
    with k.at(p, ry):
        mauer42(k, (0, 0, 0), w, h, w, 0, ROS, (h * .55,), .1, 8, False, False); wf(k, S, (0, h - .02, 0), w, w, rh, .2, 0, 6, .3, None, S[1], .1); z = w / 2; [kf(k, (x, .22, z), .16, h * .42, 0, True) for x in (-w * .34, w * .34) if abs(x - tx) > .3]; btor(k, (tx, .04, z), .3, h * .72, 0, T, WB); [kf(k, (e * z, .22, u * w * .24), .16, h * .42, e * PI / 2, False) for e in (1, -1) for u in (1, -1)]; [luke42(k, (0, .04, -z), .5, h * .74, PI, False)]
        g = rh / (z - .05); a = math.atan(g)                          # Dachschräge
        if spiegel: Y = lambda t: h + rh * t; Z = lambda t: (z + .02) * (1 - t) + .23; q = [(w * .2, .1), (w * .2, .3), (w * .11, .4), (w * .11, .52)]; k.add([(s * x, Y(t), Z(t)) for x, t in q for s in (-1, 1)], [(i * 2, i * 2 + 1, i * 2 + 3, i * 2 + 2) for i in range(3)], DO[0], jit=.05); [k.beam(WB, (s * a_[0], Y(a_[1]), Z(a_[1]) + .015), (s * b_[0], Y(b_[1]), Z(b_[1]) + .015), .035, .03, 0) for a_, b_ in zip(q, q[1:]) for s in (1, -1)]; k.beam(WB, (-w * .11, Y(.52), Z(.52) + .015), (w * .11, Y(.52), Z(.52) + .015), .035, .03, 0)
        schorn42(k, (0, h + rh - .16, 0), .3, .2)
def hooiberg(k, p, s=1.):
    """Heuberg: vier Pfosten, verschiebbares Reetdach, Heu darunter"""
    with k.at(p, 0, s): [k.rod(EIC2, (x * .34, 0, z * .34), (x * .34, 1.35, z * .34), .026, 5) for x in (1, -1) for z in (1, -1)]; lat(k, [(.36, 0), (.42, .3), (.38, .62), (.12, .8)], [STRAW, STRAW2, STRAW], 9); cf(k, REET, (0, .92, 0), .62, .5, 4, 3, None, PI / 4, None, 3); bx(k, T, (0, 1.38, 0), (.09, .08, .09))
# ====================================================================== Wasser, Brücke, Beete, Garten
def kanal(k, p, w, d, ry=0, y=.1, mauer=ROS, ufer=True, enden=True):
    """Kanal: Wasser zwischen Backsteinkais mit weißer Kante, p = Mitte"""
    with k.at(p, ry):
        bx(k, WAS, (0, .03, 0), (w, y - .03, d)); [bx(k, WAS2, (k.R(-.4, .4) * w, y, k.R(-.32, .32) * d), (k.R(.2, .42), .004, .025)) for _ in range(max(3, int(w * d * 2.2)))]
        for e in (1, -1): bx(k, mauer, (0, 0, e * (d / 2 + .06)), (w, y + .1, .12)); bx(k, WB2 if mauer != ERD2 else GRA2, (0, y + .1, e * (d / 2 + .06)), (w, .03, .11 if mauer != ERD2 else .17))
        if enden: [bx(k, mauer, (e * (w / 2 - .04), 0, 0), (.08, y + .02, d)) for e in (1, -1)]
def zugbruecke(k, p, ry=0, w=.62, L=1.25, H=1.15, s=1.):
    """Doppelbalken-Zugbrücke: Deck längs z, weißes Portal mit Wippbalken, Ketten, Gegengewicht in Spielerfarbe"""
    with k.at(p, ry, s):
        for e in (1, -1): [bx(k, ROS, (e * (w / 2 - .02), 0, q * L / 2), (.14, .2, .2)) for q in (1, -1)]
        n = 8; [bx(k, mix(EIC, DEL, k.R()), (0, .22, -L / 2 + L * (i + .5) / n), (w, .045, L / n * .93)) for i in range(n)]; [bx(k, EIC2, (e * (w / 2 - .05), .16, 0), (.06, .06, L)) for e in (1, -1)]
        zz = -L * .3
        for e in (1, -1): x = e * (w / 2 + .05); bx(k, WB, (x, 0, zz), (.09, H, .09)); k.beam(WB, (x, H * .72, zz), (x, H * .45, zz - .22), .05, .05, 0); k.beam(WB, (e * (w / 2 - .02), H + .1, zz - .58), (e * (w / 2 - .02), H + .13, zz + .78), .065, .075, 0); k.rod(IRON, (e * (w / 2 - .02), H + .1, zz + .74), (e * (w / 2 - .02), .28, zz + .74), .011, 3); [k.rod(WB, (e * (w / 2 - .02), .27, z), (e * (w / 2 - .02), .47, z), .018, 4) for z in (L * .05, L * .42)]; k.rod(T, (e * (w / 2 - .02), .47, L * .0), (e * (w / 2 - .02), .47, L * .46), .02, 4, m='t')
        bx(k, WB, (0, H, zz), (w + .3, .1, .11)); bx(k, T, (0, H + .035, zz - .56), (w + .1, .15, .16)); bx(k, WB, (0, H + .1, zz + .74), (w, .06, .06)); schild42(k, (0, H + .05, zz + .056), .06)
def tulpe(k, p, c, s=1.):
    x, y, z = p; r = .045 * s; h = .085 * s; k.add([(x, y, z), (x + r, y + h, z), (x, y + h, z + r), (x - r, y + h, z), (x, y + h, z - r)], [(0, 1, 2)[::-1], (0, 2, 3)[::-1], (0, 3, 4)[::-1], (0, 4, 1)[::-1], (1, 4, 3, 2)], c, mt(c), jit=.06)
def tulpen(k, p, w, d, ry=0, cs=(0xe0372f, 0xf4c22c, T, WB, 0xe87aa4), n=None, q=.115):
    """Tulpenfeld in Streifen, je Reihe eine Farbe; cs = Farben"""
    with k.at(p, ry):
        n = n or len(cs); bx(k, ERD, (0, 0, 0), (w, .07, d)); m = max(3, round(w / q))
        for j in range(n):
            z = -d / 2 + d * (j + .5) / n; b = d / n * .33; k.add([(-w / 2 + .03, .07, z + b), (w / 2 - .03, .07, z + b), (w / 2 - .06, .135, z), (-w / 2 + .06, .135, z), (w / 2 - .03, .07, z - b), (-w / 2 + .03, .07, z - b)], [(0, 1, 2, 3), (3, 2, 4, 5), (1, 4, 2), (5, 0, 3)], mix(0x5f8f4a, 0x7aa65a, k.R()), jit=.05); [tulpe(k, (-w / 2 + w * (i + .5) / m, .125 + k.R(-.01, .015), z + k.R(-.012, .012)), cs[j % len(cs)], 1.05) for i in range(m)]
def kasten42(k, p, w=.5, cs=(0xe0372f, T, 0xf4c22c), ry=0):
    with k.at(p, ry): bx(k, EIC2, (0, 0, 0), (w, .12, .15)); bx(k, 0x5f8f4a, (0, .12, 0), (w - .04, .02, .11)); m = max(3, round(w / .09)); [tulpe(k, (-w / 2 + w * (i + .5) / m, .15, 0), cs[i % len(cs)], .95) for i in range(m)]
def linde(k, p, s=1., c=0x6f9f4e):
    """Grachtenbaum: gerader Stamm, runde Krone"""
    with k.at(p, k.R(0, 6), s): k.rod(0x6b563f, (0, 0, 0), (0, .62, 0), .04, 5, .8); [k.blob(mix(c, 0x8ab55e, k.R()), q, r, 1 if i == 0 else 0, .08) for i, (q, r) in enumerate((((0, .9, 0), (.28, .3, .28)), ((.14, .76, .1), (.18, .16, .18)), ((-.13, 1.04, -.08), (.18, .17, .18))))]
def hecke(k, a, b, h=.22): L = math.dist(a, b); r = math.atan2(-(b[1] - a[1]), b[0] - a[0]); k.box(0x4f7f45, ((a[0] + b[0]) / 2, h / 2, (a[1] + b[1]) / 2), (L, h, .14), (0, r, 0), b=0)
def boot42(k, p, ry=0, s=1., segel=True, last='kaese'):
    """Schute: flacher Kahn mit runden Enden, Seitenschwertern und Sprietsegel in Spielerfarbe"""
    with k.at(p, ry, s):
        U = [(-.62, .13, .24), (-.45, .22, .16), (0, .25, .13), (.42, .22, .16), (.62, .12, .27)]; V = []
        for z, w, y in U: V += [(-w, y, z), (w, y, z), (-w * .75, -.12, z * .92), (w * .75, -.12, z * .92)]
        k.add(V, [f for i in range(4) for a in (i * 4,) for f in ((a, a + 2, a + 6, a + 4), (a + 1, a + 5, a + 7, a + 3))] + [(0, 1, 3, 2), (16, 18, 19, 17)], EIC2, jit=.05); k.add([(e * w * .88, y - .06, z * .96) for z, w, y in U for e in (-1, 1)], [(i * 2, i * 2 + 2, i * 2 + 3, i * 2 + 1) for i in range(4)], DEL, jit=.05); [k.tube(T, [(e * w, y, z) for z, w, y in U], .022, 4, m='t') for e in (1, -1)]; [k.add([(e * .262, .16, .08), (e * .275, .1, -.2), (e * .285, -.08, -.24), (e * .28, -.1, -.04)], [(0, 1, 2, 3), (3, 2, 1, 0)], EIC, jit=.03) for e in (1, -1)]
        if last == 'kaese': [kaese(k, (x, .08, z), .08, 2) for x, z in ((-.08, -.12), (.09, -.1), (0, .06))]
        elif last == 'torf': [bx(k, mix(0x4a3527, ERD, k.R()), (x, .08 + y, z), (.12, .07, .2)) for x, y, z in ((-.09, 0, -.1), (.07, 0, -.08), (0, .07, -.1), (0, 0, .12))]
        elif last: sck(k, (-.07, .08, -.1), .7); sck(k, (.08, .08, .0), .7); bar(k, (0, .08, -.28), .6)
        if segel: k.rod(EIC, (0, .08, .24), (0, 1.12, .24), .02, 5); k.rod(EIC2, (0, .32, .24), (.03, 1.2, -.36), .013, 4); k.add([(0, 1.05, .22), (0, .38, .22), (.1, .4, -.38), (.03, 1.17, -.34)], [(0, 1, 2, 3), (3, 2, 1, 0)], T, 't', jit=0); k.add([(0, 1.12, .24), (.0, 1.08, .24), (.13, 1.1, .2)], [(0, 1, 2), (2, 1, 0)], WB, jit=0)
def pumpe42(k, p, ry=0, s=1.):
    """Stadtpumpe aus Blaustein mit Kugel"""
    with k.at(p, ry, s): bx(k, BLST2, (0, 0, .06), (.46, .06, .6)); bx(k, BLST, (0, .06, 0), (.24, .74, .24)); bx(k, WB, (0, .8, 0), (.3, .05, .3)); k.cone(BLST2, (0, .85, 0), .17, .16, 4, ph=PI / 4); k.ball(GOLD, (0, 1.03, 0), .045, 0); qd(k, T, (0, .5, .122), (.14, .2)); k.tube(IRON, [(0, .4, .1), (0, .4, .22), (0, .33, .24)], .022, 5); k.tube(IRON, [(.12, .66, 0), (.24, .7, 0), (.27, .34, .02)], .014, 4); lat(k, [(.09, .06), (.11, .2)], EIC, 7, (0, 0, .26), cap=WAS2)
def kaese(k, p, r=.13, n=1, schnitt=False, rot=False):
    """Käselaibe, gestapelt; rot = Rinde des Edamers"""
    x, y, z = p; c = (0xbf4430, 0xa93a2a, 0xcc5640) if rot else (0xe0ae4c, 0xd59d3c, 0xecc26a)
    for i in range(n): lat(k, [(r * .88, 0), (r, .042), (r * .88, .085)], [c[1], c[0]], 7, (x + k.R(-.01, .01), y + i * .085, z), k.R(), cap=c[2] if i == n - 1 or 1 else False)
    if schnitt: k.add([(x, y + n * .085 + .002, z), (x + r * .85, y + n * .085 + .002, z + r * .25), (x + r * .55, y + n * .085 + .002, z + r * .7)], [(2, 1, 0)], 0xfbe9a8, jit=0)
def kaesetraeger(k, p, ry=0):
    """Zwei Käseträger mit beladener Trage am Tragriemen"""
    with k.at(p, ry): [lt42(k, (0, 0, z), 0, WB, 1.) for z in (.34, -.34)]; [k.beam(T, (e * .11, .17, -.42), (e * .11, .17, .42), .03, .03, 0, 't') for e in (1, -1)]; [kaese(k, (x, .19, z), .075, 2) for x in (-.07, .07) for z in (-.14, .0, .14)]; bx(k, EIC, (0, .16, 0), (.3, .025, .42))
def kaesebank(k, p, ry=0, w=.9, n=5): 
    with k.at(p, ry): bx(k, EIC, (0, .22, 0), (w, .04, .3)); [bx(k, EIC2, (e * w * .4, 0, 0), (.06, .22, .26)) for e in (1, -1)]; [kaese(k, (-w / 2 + w * (i + .5) / n, .26, k.R(-.03, .03)), min(.085, w / n * .46), 1 + (i * 2) % 3, rot=i % 3 == 1) for i in range(n)]
def stand42(k, p, ry=0, art='kaese', w=1.1):
    """Marktstand mit Schrägtuch in Spielerfarbe und Weiß"""
    with k.at(p, ry):
        [k.rod(EIC2, (x * w / 2, 0, z), (x * w / 2, .98 if z < 0 else .78, z), .028, 5) for x in (1, -1) for z in (-.3, .3)]; awn(k, (0, 1.0, -.34), w + .16, .72, .2, 6, T, WB); bx(k, EIC, (0, .32, .05), (w - .04, .05, .46)); bx(k, EIC2, (0, 0, .05), (w - .16, .32, .36))
        for i in range(4):
            x = -w / 2 + w * (i + .5) / 4
            if art == 'kaese': kaese(k, (x, .37, .05), .1, 3 if i % 2 else 2, i == 1)
            elif art == 'fisch': bx(k, EIC2, (x, .37, .05), (.2, .05, .3)); [k.blob(0xb9c6cc, (x + q * .05, .44, .05), (.025, .025, .11), 0, 0) for q in (1, -1)]
            elif art == 'delft': [topf(k, (x + q * .055, .37, .05 + q * .05), .6, (WB, 0x3b66a8)[(i + (q > 0)) % 2]) for q in (1, -1)]
            else: bx(k, EIC2, (x, .37, .05), (.2, .06, .3)); [tulpe(k, (x + a * .05, .44, .05 + b * .08), (0xe0372f, 0xf4c22c, T, 0xe87aa4)[i], 1.2) for a in (1, -1) for b in (1, 0, -1)]
def schanzkorb(k, p, s=1.): lat(k, [(.13, 0), (.15, .12), (.15, .24), (.13, .34)], [0x9a7d50, 0x86693f, 0x9a7d50], 8, p, k.R(), ERD2, s=s)
def kanone42(k, p, ry=0, s=1., c=T):
    """Festungsgeschütz: Bronzerohr auf niedriger Blocklafette mit Vollrädern"""
    with k.at(p, ry, s): [k.beam(c, (e * .09, .15, -.36), (e * .075, .21, .2), .05, .16, 0, mt(c)) for e in (1, -1)]; [k.cyl(EIC2, (e * .13 + (.05 if e > 0 else -.0), .09, z), .09, .05, 9, 1, (0, 0, PI / 2)) for e in (1, -1) for z in (-.26, .12)]; k.rod(BRONZE, (0, .3, -.32), (0, .36, .5), .085, 9, .7); [k.rod(BRONZE, (0, y, z), (0, y + .004, z + .05), r, 9) for y, z, r in ((.355, .45, .074), (.333, .14, .083), (.312, -.16, .094))]; k.ball(BRONZE, (0, .297, -.36), .05, 0); disc(k, 0x17120f, (0, .361, .503), .042, 7)
# ====================================================================== Mühle, Türme
def poldermuehle(k, p, s=1., fl=True, R=1.4, spd=.55, ry=0, holz=False, steg=True):
    """Achtkantmühle: Backsteinfuß mit weißem Band, Galerie, Reetkleid, drehbare Haube mit Sterz, vier Segelflügel als Teil »sails« (dreht um z)"""
    with k.at(p, ry, s):
        A = [PI / 8 + i / 8 * TAU for i in range(8)]; lat(k, [(.86, 0), (.84, .08)], BLST, 8, ph=PI / 8); lat(k, [(.8, .08), (.75, .62)], ROS, 8, ph=PI / 8); lat(k, [(.785, .34), (.782, .38)], WB, 8, ph=PI / 8, cap=False)
        if steg: lat(k, [(.72, .6), (1.02, .62), (1.02, .67)], [EIC2, EIC], 8, ph=PI / 8, cap=DEL); [k.beam(EIC2, (math.sin(a) * .74, .4, math.cos(a) * .74), (math.sin(a) * .95, .61, math.cos(a) * .95), .04, .04, 0) for a in A]; P = [(math.sin(a) * .98, math.cos(a) * .98) for a in A]; [k.rod(WB, (x, .67, z), (x, .87, z), .018, 4) for x, z in P]; [k.rod(WB, (*a[:1], .86, a[1]), (*b[:1], .86, b[1]), .015, 3) for a, b in zip(P, P[1:] + P[:1])]
        r = lambda y: .68 + (.42 - .68) * (y - .64) / 1.36; c = (GRZ, GRZ2) if holz else (REET[1], REET[0]); Y = [.64, .98, 1.32, 1.66, 2.0]; lat(k, [q for a, b in zip(Y, Y[1:]) for q in ((r(a) + (.0 if holz else .02), a), (r(b), b))], ([c[0], c[1]] * 4)[:7], 8, ph=PI / 8); [k.beam(WB if holz else REET[2], (math.sin(a) * r(.64), .64, math.cos(a) * r(.64)), (math.sin(a) * r(2.), 2., math.cos(a) * r(2.)), .055, .055, 0) for a in A]
        lat(k, [(.46, 1.98), (.48, 2.05)], WB, 8, ph=PI / 8)
        U = [(-.62, .2, .22), (-.3, .42, .52), (.1, .44, .58), (.5, .36, .5)]; V = [q for z, w, h in U for q in ((-w, 2.05, z), (w, 2.05, z), (w * .8, 2.05 + h * .62, z), (0, 2.05 + h, z), (-w * .8, 2.05 + h * .62, z))]     # Haube, vorn das weiße Bartbrett
        k.add(V, [f for i in range(3) for a in (i * 5,) for f in ((a + 1, a + 6, a + 7, a + 2)[::-1], (a + 2, a + 7, a + 8, a + 3)[::-1], (a + 3, a + 8, a + 9, a + 4)[::-1], (a + 4, a + 9, a + 5, a)[::-1])] + [(0, 4, 3, 2, 1), (15, 16, 17, 18, 19)], REET[2] if not holz else DB[1], jit=.05); k.add([(-.33, 2.06, .512), (.33, 2.06, .512), (.27, 2.2, .512), (-.27, 2.2, .512)], [(0, 1, 2, 3)], T, 't', jit=0); [k.beam(WB, (-.34, y, .515), (.34, y, .515), .035, .02, 0) for y in (2.055, 2.21)]
        [k.beam(EIC2, (e * .3, 2.12, -.4), (e * .06, .74 if steg else .1, -1.02), .045, .045, 0) for e in (1, -1)]; k.beam(EIC2, (0, 2.2, -.6), (0, .74 if steg else .1, -1.04), .06, .06, 0); k.rod(HUT, (0, 2.38, .3), (0, 2.38, .72), .06, 6)
        btor(k, (0, .04, .745), .28, .46, 0, T, WB); [kf(k, (math.sin(a) * (r(1.2) * .93), 1.12, math.cos(a) * (r(1.2) * .93)), .14, .2, a, False) for a in (0, PI / 2, -PI / 2, PI)]; [kf(k, (math.sin(a) * .74, .2, math.cos(a) * .74), .14, .2, a, False) for a in (PI / 2, -PI / 2, PI)]
        if fl: fluegel(k, (0, 2.38, .74), lambda: gitterfl(k, R, .3, cs=(T, WB, T, T), c=EIC2, rim=EIC), spd)
def laterne42(k, p, r, S=DB, st=2, c=WB, uhr=False, spitze=1.):
    """Turmhelm aus Holz: Umgang, offene achteckige Laterne mit Glocke, geschweifte Haube, kleine Laterne, Nadel mit goldener Kugel; p = Mitte auf Mauerkrone, r = halbe Turmbreite"""
    with k.at(p):
        bx(k, c, (0, 0, 0), (2 * r + .16, .08, 2 * r + .16), ohne=()); [bx(k, c, (x * r, .08, z * r), (.07, .2, .07)) for x in (1, -1) for z in (1, -1)]; [k.ball(GOLD, (x * r, .3, z * r), .035, 0) for x in (1, -1) for z in (1, -1)]; [[bx(k, c, (0, .2, e * r), (2 * r, .035, .03)), bx(k, c, (e * r, .2, 0), (.03, .035, 2 * r))] for e in (1, -1)]; q = r * .82; y = .08
        for j in range(st):
            h = q * 1.0; lat(k, [(q * 1.0, y), (q * 1.0, y + h * .16)], T if j == 0 else c, 8, ph=PI / 8); [k.beam(c, (math.sin(a) * q * .92, y, math.cos(a) * q * .92), (math.sin(a) * q * .88, y + h, math.cos(a) * q * .88), q * .2, q * .2, 0) for a in [PI / 8 + i / 8 * TAU for i in range(8)]]; lat(k, [(q * .5, y + h * .3), (q * .42, y + h * .5), (q * .22, y + h * .8)], GOLD, 7, cap=False) if j == 0 else k.rod(GLOW, (0, y + h * .2, 0), (0, y + h * .95, 0), q * .4, 6, m='g'); yy = y + h; g = q * 1.05
            lat(k, [(q * 1.18, yy), (q * 1.2, yy + .05), (q * 1.12, yy + g * .28), (q * .72, yy + g * .55), (q * .55, yy + g * .85)], [c, S[0], S[1], S[2]], 8, ph=PI / 8); y = yy + g * .85; q *= .55
        lat(k, [(q * 1.0, y - .02), (q * 1.1, y + .06), (q * .3, y + .3 * spitze), (.012, y + .75 * spitze)], [S[0], S[1], S[0]], 8, ph=PI / 8); k.ball(GOLD, (0, y + .62 * spitze, 0), .045, 0); k.rod(IRON, (0, y + .7 * spitze, 0), (0, y + .98 * spitze, 0), .011, 3); w = y + .84 * spitze; k.add([(0, w, 0), (.2, w + .02, 0), (.14, w + .06, 0), (.2, w + .11, 0), (0, w + .12, 0)], [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], T, 't', jit=0)
def wuhr(k, p, r=.2, ry=0):
    """Turmuhr: blaues Feld, goldener Ring und Zeiger"""
    with k.at(p, ry): rng(k, GOLD, (0, 0, 0), r, .026, 14); disc(k, 0x2a4470, (0, 0, .028), r * .9, 14); [disc(k, GOLD, (math.sin(a) * r * .72, math.cos(a) * r * .72, .032), r * .08, 4) for a in [i / 12 * TAU for i in range(12)]]; k.beam(GOLD, (0, -.1 * r, .036), (.36 * r, .34 * r, .036), r * .09, .008, 0); k.beam(GOLD, (0, -.14 * r, .038), (-.16 * r, .66 * r, .038), r * .08, .008, 0)
def turm42(k, p, r, h, B=(), uhr=True, S=DB, st=2, fen=True, spitze=1., portal=False):
    """Backsteinturm mit weißen Bändern, Uhr und Holzlaterne"""
    with k.at(p):
        mauer42(k, (0, 0, 0), 2 * r, h, 2 * r, 0, ROS, B, .14, 10, False, False); [bx(k, WB, (x * (r - .02), .14, z * (r - .02)), (.1, h - .14, .1)) for x in (1, -1) for z in (1, -1)]
        for a in range(4):
            with k.at((0, 0, 0), a * PI / 2): uhr and wuhr(k, (0, h - r * .62, r), r * .46); fen and [luke42(k, (0, y, r), r * .5, .32) for y in ([h * .52] if h < 2.4 else [h * .3, h * .56]) if a or y > .9 or not portal]
        laterne42(k, (0, h, 0), r, S, st, spitze=spitze)
# ====================================================================== Haupthallen
def hall_0_42(k):                                                       # Dorf im Polder: großer Stolphof, Heuberg, Entwässerungsgraben mit Steg, Kühe, Käse, Kopfweiden
    bod(k, 5.85, 5.85, POL); pfl(k, (-.35, 0, .85), 1.5, .8, KLB, KLI, .34); stolp(k, (-.55, 0, -1.15), 2.75, .92, 2.05, 0, REET, 0.)
    zaan(k, (1.95, 0, -1.55), 1.1, .74, 1.5, .62, 0, TEER, REET, 0., 1); hooiberg(k, (2.15, 0, .15), 1.05); kanal(k, (0, 0, 2.05), 5.7, .55, 0, .09, ERD2)
    with k.at((-.35, 0, 2.05)): [bx(k, mix(EIC, DEL, k.R()), (0, .24, -.42 + i * .12), (.6, .04, .11)) for i in range(8)]; [bx(k, EIC2, (e * .24, .17, 0), (.06, .07, 1.0)) for e in (1, -1)]; [k.rod(WB, (e * .28, .2, z), (e * .28, .5, z), .02, 4) for e in (1, -1) for z in (-.42, .42)]; [k.rod(T, (e * .28, .5, -.46), (e * .28, .5, .46), .022, 4, m='t') for e in (1, -1)]
    [kuh42(k, p, r, 1.15, g) for p, r, g in (((-1.95, 0, .95), .7, True), ((-2.35, 0, .45), 2.6, False), ((1.35, 0, 1.15), -1.9, True))]; kaesebank(k, (.65, 0, .55), -.35, .95, 5); boot42(k, (1.75, .06, 2.05), PI / 2, .85, False, 'torf'); [weide(k, (x, 0, z), s) for x, z, s in ((-2.55, -2.3, 1.15), (-2.45, 1.5, .95), (2.55, 1.35, .9))]; [lt42(k, p, r, c, 1.1, a) for p, r, c, a in (((-.7, 0, .75), .4, T, 'mann'), ((.55, 0, 1.0), 2.8, 0x5d7d94, 'frau'), ((-1.5, 0, 1.25), -1.2, 0x8a6a4a, 'mann'))]
    [flagge42(k, (x, 0, .45), 1.95, .6, .44, r) for x, r in ((-1.45, .01), (.35, .01))]; [gans(k, (x, 0, z), r) for x, z, r in ((.15, 1.35, .5), (.4, 1.5, 1.6))]; tulpen(k, (-1.75, 0, 2.62), 1.6, .34, 0, (T, 0xf4c22c)); tulpen(k, (1.75, 0, 2.62), 1.6, .34, 0, (0xe0372f, T)); k.mark('spots', (-.35, 0, 2.7), PI)
def hall_1_42(k):                                                       # Städtchen: Rathaus mit Treppengiebel und Holzlaterne, grüne Zaanhäuser, Käsemarkt mit Trägern, Pumpe
    bod(k, 5.85, 5.85, KLI); pfl(k, (0, 0, 1.25), 5.2, 2.7, KLI, KLI2, .42)
    haus42(k, (0, 0, -1.15), 2.1, 1.72, 2.3, 1.4, 0, 'treppe', 4, ROS, DB, 2, 0., False, False, None, 'voll'); laterne42(k, (0, 2.8, -1.2), .3, DB, 1, spitze=.9); bx(k, WB, (0, 2.5, -1.2), (.62, .32, .62)); [behang42(k, (x, 1.5, .025), .2, .62) for x in (-.27, .27)]
    with k.at((0, 0, .1)): [stu(k, (0, 0, 0), 1.1, 3, .12, .06, BLST)]; [bx(k, BLST, (e * .62, 0, .12), (.12, .42, .34)) for e in (1, -1)]; [k.ball(WB, (e * .62, .48, .2), .06, 0) for e in (1, -1)]
    zaan(k, (-1.95, 0, -.95), 1.3, 1.02, 1.6, .85, 0, GRZ, DO, .25, 2); zaan(k, (1.95, 0, -.95), 1.3, 1.02, 1.6, .85, 0, GRZ, DO, -.25, 2); schorn42(k, (-2.25, 1.5, -1.3), .45); schorn42(k, (2.25, 1.5, -1.3), .45)
    kaesetraeger(k, (-.75, .05, 1.45), 1.1); [[kaese(k, (x + (i % 3) * .2, .05, z + (i // 3) * .2), .09, 3 if i % 2 else 2) for i in range(6)] for x, z in ((.75, 1.35),)]; stand42(k, (-1.95, .05, .95), .45, 'kaese', 1.05); stand42(k, (1.95, .05, .95), -.45, 'tulpen', 1.05); pumpe42(k, (.35, .04, 2.0), 0, 1.0)
    [lt42(k, p, r, c, 1.05, a) for p, r, c, a in (((.55, .05, .95), .6, T, 'mann'), ((-1.35, .05, 1.65), 2.0, 0x6a5a86, 'frau'), ((1.3, .05, 1.95), -.8, 0x3f5f7a, 'mann'))]; [flagge42(k, (x, 0, .5), 2.0, .58, .44, r) for x, r in ((-1.15, .01), (1.15, PI))]; [linde(k, (e * 2.5, 0, 2.2), 1.05) for e in (1, -1)]; [kasten42(k, (e * .95, .04, .32), .5) for e in (1, -1)]; k.mark('spots', (0, 0, 2.7), PI)
def hall_2_42(k):                                                       # Handelsstadt: Rathaus mit drei Giebeln und Glockenspielturm, Kanal mit Zugbrücke, Tulpenbeete, Schuten
    bod(k, 5.9, 5.9, KLI); pfl(k, (0, 0, .35), 5.3, 1.7, KLI, KLI2, .44); w, h, d, z = 4.3, 1.55, 1.7, -1.6
    with k.at((0, 0, z)):
        mauer42(k, (0, 0, 0), w, h, d, 0, ROS, (.28, .72, .98, 1.4), .14, 14); wf(k, DB, (0, h, 0), w, d, 1.0, .1, 0, 5, .3, None, DB[1], .9)
        for x, b, g, art in ((0, 1.35, 1.3, 'treppe'), (-1.5, .95, .95, 'hals'), (1.5, .95, .95, 'hals')): t = .16 if x == 0 else .08; bx(k, ROS, (x, .14, d / 2 + t / 2 - .02), (b, h - .14, t)); [bx(k, WB, (x, y, d / 2 + t / 2 - .02), (b + .02, .045, t + .02)) for y in (.72, .98, 1.42)]; rf(k, DB, (x, h - .02, d / 2 - .42), .9, b, g * (.78 if x == 0 else .6), .03, PI / 2, 3, .27, None, None, 0); giebel42(k, (x, h, d / 2 + t - .09), b + .02, g, 0, art); [kf(k, (x + u, y, d / 2 + t - .02), .19, .34, 0, b < 1.) for u in ((-.27, .27) if b < 1. else (-.44, 0, .44)) for y in (.3, 1.04) if x or y > 1]; kf(k, (x, h + g * .14, d / 2 + t - .012), .17, g * .22, 0, False)
        [kf(k, (e * .84, y, d / 2), .15, .34, 0, False) for e in (1, -1) for y in (.3, 1.04)]; [kf(k, (x, y, -d / 2), .19, .34, PI, True) for x in (-1.65, -.95, -.3, .3, .95, 1.65) for y in (.3, 1.04)]; [kf(k, (e * w / 2, y, u), .18, .34, e * PI / 2, True) for e in (1, -1) for y in (.3, 1.04) for u in (-.42, .42)]
        tuer31(k, (0, .2, d / 2 + .14), .4, .6, 0, True, 0, WB); bx(k, BLST, (0, 0, d / 2 + .3), (.95, .2, .34)); [stu(k, (e * .72, 0, d / 2 + .3), .32, 3, .13, .066, BLST, e * PI / 2) for e in (1, -1)]; bx(k, BLST2, (0, .2, d / 2 + .45), (.95, .2, .04)); qd(k, T, (0, .23, d / 2 + .472), (.7, .13)); [behang42(k, (x, 1.42, d / 2 + .145), .16, .5) for x in (-.22, .22)]
        [schorn42(k, (e * 1.15, h + .62, -.3), .5, .2) for e in (1, -1)]; turm42(k, (0, 0, -.25), .42, 3.05, (1.9, 2.3), True, DB, 2, False)
    kanal(k, (0, 0, 1.72), 5.8, .82, 0, .11); zugbruecke(k, (0, 0, 1.72), 0, .72, 1.12, 1.1); boot42(k, (-1.65, .08, 1.72), PI / 2, 1.0, True, 'kaese'); boot42(k, (1.75, .08, 1.72), -PI / 2, 1.0, True, 'fass')
    [tulpen(k, (e * 1.65, 0, 2.58), 1.75, .5, 0, C) for e, C in ((1, (0xe0372f, T, 0xf4c22c)), (-1, (0xf4c22c, T, 0xe87aa4)))]; [linde(k, (e * x, 0, .95), 1.0) for e in (1, -1) for x in (1.15, 2.5)]; [flagge42(k, (e * .72, 0, .55), 2.05, .58, .44, .01 if e < 0 else PI) for e in (1, -1)]
    [lt42(k, p, r, c, 1.05, a) for p, r, c, a in (((-.35, .05, .15), .3, T, 'musk'), ((.35, .05, .15), -.3, T, 'musk'), ((-1.7, .05, .6), .8, 0x3a3438, 'mann'), ((-1.45, .05, .7), -1.2, 0x8a4a58, 'frau'), ((1.75, .05, .5), -.4, T, 'mann'))]; [laterne31(k, (e * .55, 0, 2.62), .85) for e in (1, -1)]; k.mark('spots', (0, 0, 2.8), PI)
# ====================================================================== Wohnhäuser
def fhome_42_0(k):                                                      # a: kleiner Stolphof mit Kuh, Käse und Graben
    bod(k, 2.85, 2.85, POL); stolp(k, (-.2, 0, -.5), 1.6, .72, 1.25, 0, REET, .0); kanal(k, (0, 0, 1.12), 2.75, .3, 0, .08, ERD2); bx(k, DEL, (-.2, .18, 1.12), (.4, .04, .62)); kuh42(k, (.95, 0, .55), -.7, .95, True); kaesebank(k, (-1.05, 0, .55), PI / 2, .6, 3); weide(k, (1.15, 0, -1.1), .75); lt42(k, (-.45, 0, .62), .3, T); flagge42(k, (1.2, 0, .1), 1.4, .42, .32, PI)
def fhome_42_0_b(k):                                                    # b: Langhaus mit Reet, Giebel nach vorn, Heuberg, Kohlbeet
    bod(k, 2.85, 2.85, POL); mauer42(k, (-.4, 0, -.35), 1.25, .72, 1.75, 0, ROS, (.42,), .1, 8, False, False)
    with k.at((-.4, 0, -.35)): rf(k, REET, (0, .7, 0), 1.75, 1.25, 1.0, .16, PI / 2, 5, .3, None, EIC2, .12); [k.add([(-.625, .7, s * .87), (.625, .7, s * .87), (0, 1.7, s * .87)], [(0, 1, 2)[::s]], TEER, jit=.03) for s in (1, -1)]; [k.beam(WB, (e * .76, .52, .99), (0, 1.78, .99), .07, .035, 0) for e in (1, -1)]; btor(k, (0, .04, .875), .28, .5, 0, T, WB); [kf(k, (x, .24, .875), .14, .28, 0, False) for x in (-.4, .4)]; kf(k, (0, .92, .872), .15, .22, 0, False); [kf(k, (e * .625, .24, z), .15, .28, e * PI / 2, True) for e in (1, -1) for z in (-.45, .35)]; schorn42(k, (.0, 1.5, -.4), .36); luke42(k, (0, .04, -.875), .4, .5, PI, False)
    hooiberg(k, (.92, 0, -.65), .8); tulpen(k, (.82, 0, .75), .85, .7, 0, (0xf4c22c, T, 0xe0372f)); lt42(k, (.2, 0, .85), -.6, 0x5d7d94, 1., 'frau'); [gans(k, (x, 0, 1.15), r) for x, r in ((-.95, .5), (-.7, 1.6))]; flagge42(k, (-1.25, 0, .8), 1.4, .42, .32, .01)
def fhome_42_0_c(k):                                                    # c: Fischerhaus am Deich: geteertes Holz, Netz, Heringsgestell, Schute
    bod(k, 2.85, 2.85, POL); stumpf(k, GRA, (0, 0, -.7), 2.75, 1.35, 2.6, .95, .22); zaan(k, (-.35, .2, -.72), 1.0, .62, .95, .66, 0, TEER, REET, 0., 1); kanal(k, (0, 0, .95), 2.75, .6, 0, .08, ERD2); boot42(k, (.25, .05, .95), PI / 2, .85, True, 'fass'); net(k, (.72, .2, -.62), .8, .6, -.2, 0xc9b07a, T)
    with k.at((-1.05, .0, .3), .2): [k.rod(EIC2, (e * .25, 0, 0), (e * .25, .56, 0), .022, 4) for e in (1, -1)]; [k.rod(EIC, (-.28, y, 0), (.28, y, 0), .014, 4) for y in (.36, .54)]; [k.blob(0xb9c6cc, (-.2 + i * .1, y - .07, 0), (.02, .06, .014), 0, 0) for y in (.36, .54) for i in range(5)]
    stu(k, (-.35, 0, -.02), .4, 2, .1, .1, EIC); lt42(k, (.55, 0, .3), .5, T); flagge42(k, (1.22, .1, -.2), 1.35, .42, .32, PI); weide(k, (1.1, .1, -1.12), .6)
def fhome_42_1(k):                                                      # a: grünes Zaanhaus mit weißem Zierrand, Gartensteg und Tulpen
    bod(k, 2.9, 2.9, POL); zaan(k, (-.3, 0, -.45), 1.4, 1.05, 1.5, .85, 0, GRZ, DO, .3, 2); schorn42(k, (-.55, 1.55, -.8), .42); pfl(k, (0, 0, .75), .45, .85, KLI, KLI2, .22); tulpen(k, (-.85, 0, .88), .85, .7, 0, (0xe0372f, T, 0xf4c22c, WB)); lat31(k, (-1.35, 1.36), (-.3, 1.36), .26); lat31(k, (.3, 1.36), (1.35, 1.36), .26); zaan(k, (1.0, 0, -.75), .7, .55, .8, .45, 0, TEER, DO, 0., 1); linde(k, (1.05, 0, .55), .8); lt42(k, (.15, 0, .8), .2, T); lt42(k, (.55, 0, 1.0), -1.4, 0x8a4a58, .95, 'frau'); flagge42(k, (-1.32, 0, .2), 1.45, .42, .32, .01)
def fhome_42_1_b(k):                                                    # b: zwei Holzhäuser am Graben mit Hochbrücke, blaugrau und grün
    bod(k, 2.9, 2.9, POL); zaan(k, (-.7, 0, -.55), 1.05, 1.0, 1.35, .78, 0, 0x54748a, DO, .2, 2); zaan(k, (.62, 0, -.7), 1.05, .82, 1.15, .72, 0, GRZ, DO, -.2, 2); schorn42(k, (-.95, 1.4, -.9), .4); schorn42(k, (.85, 1.2, -.95), .4); kanal(k, (0, 0, .85), 2.8, .5, 0, .08)
    P = [(-.45, .16), (-.25, .3), (0, .36), (.25, .3), (.45, .16)]
    with k.at((-.2, 0, .85)): [k.beam(DEL, (0, a[1], a[0]), (0, b[1], b[0]), .5, .04, 0) for a, b in zip(P, P[1:])]; [k.tube(WB, [(e * .25, y + .26, z) for z, y in P], .018, 4) for e in (1, -1)]; [k.rod(WB, (e * .25, y - .02, z), (e * .25, y + .26, z), .015, 4) for e in (1, -1) for z, y in P[::2]]
    boot42(k, (.85, .05, .85), PI / 2, .62, False, 'torf'); lt42(k, (-.2, .37, .85), .2, T); lt42(k, (.4, 0, .3), -.6, 0x6a5a86, 1., 'frau'); [bar(k, (x, 0, z), .8) for x, z in ((1.25, 0),)]; flagge42(k, (-1.3, 0, .35), 1.45, .42, .32, .01); kasten42(k, (.95, 0, 1.3), .6); kasten42(k, (-1.0, 0, 1.3), .6)
def fhome_42_1_c(k):                                                    # c: Käserei aus Backstein mit Treppengiebel, Käsebänke, Karren, Birnbaum
    bod(k, 2.9, 2.9, POL); haus42(k, (-.35, 0, -.5), 1.45, 1.05, 1.5, 1.0, 0, 'treppe', 3, ROS, DO, 1, 0., False, False); schorn42(k, (-.35, 1.7, -.8), .4)
    with k.at((.85, 0, -.6)): mauer42(k, (0, 0, 0), .85, .62, 1.1, 0, ROS3, (.4,), .1, 5, False, False); pf(k, DO, (0, .62, 0), .85, 1.1, .32, .1, 0, 3, .28, None, WB); luke42(k, (0, .04, .55), .4, .44, 0, False)
    kaesebank(k, (.75, 0, .35), 0, .85, 5); karre(k, (-.75, 0, .95), .4, None, EIC, .85); [kaese(k, (-.85 + i * .16, .3, .9), .075, 2) for i in range(2)]; kuh42(k, (.95, 0, 1.05), -1.3, .9, True); lt42(k, (.3, 0, .75), .6, WB); flagge42(k, (-1.3, 0, .45), 1.45, .42, .32, .01)
def fhome_42_2(k):                                                      # a: Doppelhaus an der Gracht: Treppen- und Halsgiebel, Schute am Kai
    bod(k, 2.95, 2.95, KLI); haus42(k, (-.62, 0, -.6), 1.15, 1.5, 1.45, 1.0, 0, 'treppe', 2, ROS, DB, 2, -.28, seiten=(-1,)); haus42(k, (.6, 0, -.6), 1.15, 1.7, 1.45, 1.0, 0, 'hals', 2, 0xa85c3e, DB, 2, .28, last='ballen', seiten=(1,)); schorn42(k, (-.02, 1.9, -.9), .5, .2); kanal(k, (0, 0, 1.0), 2.85, .55, 0, .1); boot42(k, (.35, .07, 1.0), PI / 2, .78, True, 'kaese'); linde(k, (-1.2, 0, .5), .68); lt42(k, (.05, 0, .52), .3, T); lt42(k, (1.15, 0, .5), -.7, 0x8a4a58, .95, 'frau'); flagge42(k, (1.33, 0, .3), 1.6, .42, .34, PI)
def fhome_42_2_b(k):                                                    # b: drei schmale Häuser: Glocke, Treppe, Hals
    bod(k, 2.95, 2.95, KLI); pfl(k, (0, 0, .9), 2.6, .9, KLI, KLI2, .4)
    for x, h, art, c, e in ((-.9, 1.42, 'glocke', ROS2, (-1,)), (0, 1.62, 'treppe', ROS, ()), (.9, 1.5, 'hals', ROS3, (1,))): haus42(k, (x, 0, -.5), .88, h, 1.45, .92, 0, art, 2, c, DB if x else DO, 2, .2 if x < .5 else -.2, seiten=e, kran=x != 0)
    [schorn42(k, (x, 1.85, -.9), .42, .16) for x in (-.45, .45)]; [kasten42(k, (x, .05, .42), .34) for x in (-1.02, .98)]; pumpe42(k, (.0, .04, .95), 0, .75); lt42(k, (-.55, .05, .95), .5, T); lt42(k, (.6, .05, .85), -.8, 0x3a3438); laterne31(k, (1.25, 0, 1.15), .8); flagge42(k, (-1.32, 0, .95), 1.5, .42, .34, .01)
def fhome_42_2_c(k):                                                    # c: Kaufmannshaus mit Speicher und Kranbalken, ummauerter Tulpengarten
    bod(k, 2.95, 2.95, KLI); haus42(k, (.45, 0, -.55), 1.25, 1.62, 1.5, 1.05, 0, 'glocke', 3, ROS, DB, 2, 0., tuer='voll', kran=False); haus42(k, (-.8, 0, -.7), .95, 1.35, 1.2, .85, 0, 'schnabel', 2, 0xa85c3e, DO, 2, 0., True, last='fass', tuer='tor'); schorn42(k, (.85, 2.0, -.8), .5); tulpen(k, (.75, 0, .95), 1.1, .62, 0, (T, 0xf4c22c, 0xe0372f, WB)); hecke(k, (.12, 1.34), (1.38, 1.34)); hecke(k, (1.38, 1.3), (1.38, .55)); [bar(k, (x, 0, z), .85) for x, z in ((-1.2, .35), (-1.05, .55))]; ballen(k, (-.35, 0, .4), .8); lt42(k, (-.55, 0, .75), .4, T); lt42(k, (-.15, 0, .95), -1.6, 0x3a3438); flagge42(k, (-1.32, 0, 1.0), 1.5, .42, .34, .01)
# ====================================================================== Volksbau
def schleusentor(k, p, b=1.0, e=1, h=.62):
    """Stemmtorpaar quer über die Kammer (Breite b entlang z), Spitze gegen das Oberwasser (−x·e), lange weiße Drehbalken über den Kammermauern"""
    with k.at(p):
        for s in (1, -1):
            A, B = (0, s * b / 2), (-e * .2, 0); L = math.dist(A, B) + .02; r = math.atan2(-(B[1] - A[1]), B[0] - A[0])
            with k.at((A[0], 0, A[1]), r):
                [bx(k, mix(EIC, EIC2, k.R()), (L * (i + .5) / 5, .02, 0), (L / 5 * .94, h - .04, .055)) for i in range(5)]; [bx(k, TEER, (L / 2, y, 0), (L, .05, .085)) for y in (.08, h * .5, h - .06)]; [bx(k, TEER, (x, .02, 0), (.06, h, .09)) for x in (.02, L - .02)]
                k.beam(WB, (L + .02, h + .06, 0), (-.72, h + .06, 0), .1, .1, 0); bx(k, T, (-.62, h - .005, 0), (.26, .13, .14)); k.rod(IRON, (L * .55, h * .3, .07), (L * .55, h + .26, .07), .012, 4); k.rod(IRON, (L * .55 - .06, h + .26, .07), (L * .55 + .06, h + .26, .07), .014, 4)
def uniq_42(k):                                                         # Schleuse mit Poldermühle: Kammer zwischen Backsteinmauern, zwei Stemmtorpaare, Ober- und Unterwasser, Schute, Wärterhaus
    bod(k, 4.45, 4.45, POL); z, b = 1.12, 1.0
    for x0, x1, y in ((-2.17, -.97, .4), (-.97, .87, .26), (.87, 2.17, .1)): bx(k, WAS, ((x0 + x1) / 2, .03, z), (x1 - x0, y - .03, b)); [bx(k, WAS2, (k.R(x0 + .25, x1 - .25), y, z + k.R(-.36, .36)), (k.R(.2, .34), .004, .024)) for _ in range(4)]
    bx(k, BLST2, (-2.19, 0, z), (.05, .37, b)); H = .5                  # Schwelle am Oberwasser
    for s in (1, -1):
        zz = z + s * (b / 2 + .12); bx(k, ROS, (0, 0, zz), (4.4, H, .24)); bx(k, WB, (0, .3, zz), (4.41, .035, .252)); bx(k, BLST, (0, H, zz), (4.42, .05, .3)); [bx(k, BLST, (x, 0, z + s * (b / 2 - .015)), (.16, H, .05)) for x in (-.93, .91)]; [k.rod(ROPE, (x, .1, z + s * (b / 2 - .01)), (x, .5, z + s * (b / 2 - .01)), .012, 3) for x in (-.3, .3)]; [(k.cyl(IRON, (x, H + .05, zz), .035, .1, 6), k.ball(IRON, (x, H + .17, zz), .045, 0)) for x in (-1.7, .0, 1.7)]
        stumpf(k, GRA, (0, 0, zz + s * .27), 4.4, .34, 4.4, .04, H - .04) if s < 0 else bx(k, GRA2, (0, 0, zz + .2), (4.4, .3, .17))
    schleusentor(k, (-.93, .06, z), b, 1, .6); schleusentor(k, (.91, .0, z), b, 1, .56); [k.beam(0xe6f4f6, (.97, .3, z + u), (1.12, .1, z + u * 1.1), .07, .02, 0) for u in (-.18, .16)]; [k.blob(0xe6f4f6, (1.14 + k.R(0, .1), .11, z + u), (.1, .03, .08), 0, .1) for u in (-.2, 0, .18)]
    boot42(k, (.0, .22, z), PI / 2, .95, True, 'kaese'); poldermuehle(k, (-1.05, 0, -1.0), 1., True, 1.42)
    haus42(k, (1.25, 0, -1.25), 1.2, 1.0, 1.25, .85, 0, 'treppe', 2, ROS, DO, 1, .26, kran=False); schorn42(k, (1.5, 1.45, -1.55), .4)
    with k.at((.12, .0, -.75)):                                         # Schöpfrad mit Rinne zum Oberwasser
        bx(k, WAS, (0, .03, -.35), (.34, .08, 1.5)); [bx(k, ROS, (e * .21, 0, -.35), (.08, .26, 1.5)) for e in (1, -1)]; [bx(k, WB2, (e * .21, .26, -.35), (.1, .03, 1.52)) for e in (1, -1)]; n = 10; [k.beam(EIC, (0, .42, -.35), (0, .42 + math.sin(a) * .42, -.35 + math.cos(a) * .42), .2, .035, 0) for a in [i / n * TAU for i in range(n)]]; [k.tube(TEER, [(e * .07, .42 + math.sin(a) * .3, -.35 + math.cos(a) * .3) for a in [i / n * TAU for i in range(n + 1)]], .018, 4) for e in (1, -1)]; k.rod(IRON, (-.5, .42, -.35), (.25, .42, -.35), .03, 6)
    [k.rod(WB, (x, .55, z - b / 2 - .24), (x, .8, z - b / 2 - .24), .018, 4) for x in (-.4, 0, .4)]; k.rod(T, (-.45, .8, z - b / 2 - .24), (.45, .8, z - b / 2 - .24), .02, 4, m='t'); lt42(k, (-1.55, .55, z - b / 2 - .12), .3, T, 1.05); lt42(k, (.55, .55, z + b / 2 + .12), PI, 0x3f5f7a, 1.05); lt42(k, (.55, 0, .1), .5, 0x8a4a58, 1., 'frau')
    [flagge42(k, (x, 0, zz), 1.75, .52, .4, r) for x, zz, r in ((2.02, -.35, PI),)]; tulpen(k, (1.35, 0, -.22), 1.15, .42, 0, (0xe0372f, 0xf4c22c, T)); weide(k, (-2.0, 0, -1.95), .7); k.mark('spots', (0, 0, 2.1), PI)
# ====================================================================== Höfe
def puppe42(k, p, ry=0):
    """Fechtpuppe: Strohsack mit altem Hut am Pfahl"""
    with k.at(p, ry): k.rod(EIC2, (0, 0, 0), (0, .5, 0), .035, 5); bx(k, EIC2, (0, 0, 0), (.3, .05, .3)); lat(k, [(.06, .16), (.11, .26), (.1, .44), (.04, .48)], [STRAW, T, STRAW2], 7, cap=False); k.ball(STRAW2, (0, .54, 0), .07, 0); k.rod(EIC2, (-.24, .4, 0), (.24, .4, 0), .022, 4); k.cyl(HUT, (0, .585, 0), .13, .018, 8); k.cyl(HUT, (0, .6, 0), .06, .07, 7, .85)
def musketen(k, p, ry=0, n=5, w=.8):
    """Gestell mit Musketen und Gabelstöcken"""
    with k.at(p, ry): [bx(k, EIC2, (e * w / 2, 0, 0), (.05, .5, .07)) for e in (1, -1)]; bx(k, T, (0, .46, 0), (w + .1, .05, .08)); [(k.rod(EIC, (-w / 2 + w * (i + .5) / n, .02, .16), (-w / 2 + w * (i + .5) / n, .42, .04), .02, 4), k.rod(0x8d949a, (-w / 2 + w * (i + .5) / n, .36, .055), (-w / 2 + w * (i + .5) / n, .82, -.08), .012, 4)) for i in range(n)]
def scheibe42(k, p, ry=0, s=1.):
    with k.at(p, ry, s): [k.beam(EIC2, (e * .28, 0, .1), (e * .18, 1.0, -.05), .05, .05, 0) for e in (1, -1)]; k.beam(EIC2, (0, 0, -.35), (0, .9, -.06), .05, .05, 0); lat(k, [(.36, -.04), (.36, .04)], STRAW2, 12, (0, .62, 0), rx=PI / 2, cap=STRAW); [disc(k, c, (0, .62, .045 + i * .005), r, 12) for i, (c, r) in enumerate(((WB, .3), (T, .22), (WB, .14), (T, .07)))]
def n42_barracks_0(k):                                                  # Wachthof der Schützengilde: Reethaus mit Holzgiebel, Piken, Fechtpuppen, Schranke am Graben
    bod(k, 4.45, 4.45, POL); pfl(k, (0, 0, .3), 2.6, 1.3, KLB, KLI, .36); zaan(k, (0, 0, -1.2), 1.5, 1.1, 1.5, .95, 0, GRZ, REET, 0., 3); [zaan(k, (e * 1.35, 0, -1.35), 1.05, .72, 1.1, .6, 0, TEER, REET, 0., 1, tuer=False) for e in (1, -1)]; [behang42(k, (x, 1.0, -.43), .2, .5) for x in (-.24, .24)]; piken(k, (-1.75, 0, .25), PI / 2 - .3, 7, 1.1, 1.8); musketen(k, (1.7, 0, .3), -PI / 2 + .3, 5, .9); [puppe42(k, (x, 0, z)) for x, z in ((-1.0, 1.3), (0, 1.4), (1.0, 1.3))]; [lt42(k, p, r, T, 1.05, a) for p, r, a in (((-.5, 0, .55), .2, 'pike'), ((.45, 0, .6), -.3, 'musk'))]; trommel(k, (.95, 0, .5), 1.1); [flagge42(k, (x, 0, -.35), 1.95, .54, .42, r) for x, r in ((-2.05, .01), (2.05, PI))]; lat31(k, (-2.1, 2.05), (-.5, 2.05), .3); lat31(k, (.5, 2.05), (2.1, 2.05), .3); k.mark('spots', (0, 0, 1.85), PI)
def n42_barracks_1(k):                                                  # Kaserne: langer Backsteinbau mit Torgiebel, Musketiere in Reih und Glied, Pikeniere, Geschütz
    bod(k, 4.45, 4.45, KLI); pfl(k, (0, 0, .85), 3.9, 2.2, KLI, KLI2, .44); w, h, d = 3.75, 1.4, 1.3
    with k.at((0, 0, -1.3)):
        mauer42(k, (0, 0, 0), w, h, d, 0, ROS, (.3, .7, .95), .13, 14); rf(k, DB, (0, h, 0), w - .16, d, .85, .1, 0, 5, .3, None, None, .0); [giebel42(k, (e * (w / 2 - .065), h, 0), d + .02, 1.05, e * PI / 2, 'treppe', stein=False) for e in (1, -1)]
        bx(k, ROS2, (0, .13, d / 2 + .05), (1.15, h - .1, .16)); [bx(k, WB, (0, y, d / 2 + .05), (1.17, .045, .18)) for y in (.95, 1.36)]; rf(k, DB, (0, h, d / 2 - .4), .9, 1.1, .85, .03, PI / 2, 3, .27, None, None, 0); giebel42(k, (0, h, d / 2 + .07), 1.17, 1.05, 0, 'treppe'); tuer31(k, (0, 0, d / 2 + .13), .5, .62, 0, True, 0, WB); [kf(k, (x, 1.0, d / 2 + .13), .15, .27, 0, False) for x in (-.32, 0, .32)]
        [kf(k, (e * x, y, d / 2), .17, .3, 0, True) for e in (1, -1) for x in (.88, 1.32, 1.7) for y in (.34, 1.0)] ; [kf(k, (x, y, -d / 2), .17, .3, PI, True) for x in (-1.4, -.7, 0, .7, 1.4) for y in (.34, 1.0)]; [kf(k, (e * w / 2, .34, 0), .18, .32, e * PI / 2) for e in (1, -1)]; [schorn42(k, (e * 1.1, h + .55, -.3), .5) for e in (1, -1)]
    [lt42(k, (-1.6 + i * .32, .05, .45 + j * .36), 0, T, 1.05, 'musk', feder=WB) for i in range(4) for j in range(2)]; [lt42(k, (-1.6 + i * .32, .05, 1.2), 0, T, 1.05, 'pike') for i in range(4)]; kanone42(k, (1.45, .05, .6), 0, 1.15); kugeln(k, (.95, .05, .5), 3); schanzkorb(k, (1.0, .05, 1.1)); schanzkorb(k, (1.85, .05, 1.1)); lt42(k, (.1, .05, .85), -PI / 2, T, 1.1, feder=WB); trommel(k, (.35, .05, 1.35), 1.05); [flagge42(k, (x, 0, 1.45), 1.95, .54, .42, r) for x, r in ((-2.05, .01), (2.05, PI))]; k.mark('spots', (.1, 0, 1.95), PI)
def papagei(k, p, h=2.4):
    """Vogelstange der Schützen: hoher Mast mit hölzernem Papagei in Spielerfarbe"""
    x, y, z = p; bx(k, EIC2, p, (.36, .08, .36)); [k.beam(EIC2, (x + a * .3, 0, z + b * .3), (x, .55, z), .045, .045, 0) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))]; k.rod(EIC, p, (x, y + h, z), .04, 6, .6); k.rod(EIC2, (x - .3, y + h, z), (x + .3, y + h, z), .018, 4); lat(k, [(.03, 0), (.085, .09), (.075, .2), (.05, .25)], T, 7, (x, y + h, z)); k.ball(0xe0372f, (x, y + h + .3, z), .06, 0); k.cone(GOLD, (x, y + h + .3, z + .03), .03, .1, 4, (PI / 2 + .3, 0, 0)); [k.add([(x + e * .07, y + h + .2, z), (x + e * .3, y + h + .32, z - .02), (x + e * .22, y + h + .1, z), (x + e * .08, y + h + .06, z)], [(0, 1, 2, 3), (3, 2, 1, 0)], T, 't') for e in (1, -1)]; k.add([(x - .04, y + h + .05, z - .03), (x + .04, y + h + .05, z - .03), (x + .06, y + h - .2, z - .1), (x - .06, y + h - .2, z - .1)], [(0, 1, 2, 3), (3, 2, 1, 0)], 0xf4c22c)
def n42_range_0(k):                                                     # Schießplatz im Polder: Vogelstange, Scheiben vor Grasdeich, Unterstand aus geteertem Holz
    bod(k, 4.45, 4.45, POL); stumpf(k, GRA, (.95, 0, -1.7), 2.4, .85, 2.1, .3, .6); [scheibe42(k, (x, 0, -.95), 0, 1.05) for x in (.45, 1.3)]; zaan(k, (-1.25, 0, -1.25), 1.5, .85, 1.25, .75, 0, TEER, REET, .0, 2); papagei(k, (-.15, 0, .3), 2.5); musketen(k, (-1.6, 0, .25), .3, 5, .9); [lt42(k, p, PI + r, T, 1.05, 'musk') for p, r in (((.55, 0, 1.0), .1), ((1.3, 0, 1.05), 0))]; kanal(k, (0, 0, 1.75), 4.35, .4, 0, .08, ERD2); bx(k, DEL, (-.9, .18, 1.75), (.5, .04, .72)); [hayb(k, (x, 0, z), r) for x, z, r in ((1.95, .1, .3), (1.85, .45, -.2))]; [flagge42(k, (x, 0, z), 1.85, .52, .42, r) for x, z, r in ((-2.05, -.3, .01), (2.05, -.6, PI))]; weide(k, (-1.95, 0, .95), .8); k.mark('spots', (.4, 0, 1.35), PI)
def n42_range_1(k):                                                     # Doelen: Schützenhaus mit Halsgiebel und Bogenhalle, Scheiben vor Mauer, Tulpen
    bod(k, 4.45, 4.45, KLI); pfl(k, (-.7, 0, .4), 2.7, 1.4, KLI, KLI2, .42); haus42(k, (-1.55, 0, -1.2), 1.15, 1.62, 1.6, 1.05, 0, 'hals', 2, ROS, DB, 2, 0., tuer='voll', kran=False)
    with k.at((-.2, 0, -1.25)): mauer42(k, (0, 0, 0), 1.6, 1.05, 1.35, 0, ROS3, (.85,), .1, 6, False); rf(k, DB, (0, 1.05, 0), 1.6, 1.35, .7, .1, 0, 4, .3, None, None, .02); giebel42(k, (.74, 1.05, 0), 1.37, .85, PI / 2, 'treppe', ROS3, stein=False); qd(k, HUT, (0, .1, .677), (1.3, .5)); arkade(k, (0, .08, .68), 1.45, .72, 3, 0, WB, HUT, .04); [kf(k, (x, .35, -.675), .18, .34, PI) for x in (-.4, .4)]
    [scheibe42(k, (x, 0, -1.35), 0, 1.) for x in (1.15, 1.85)]; bx(k, ROS, (1.45, 0, -1.95), (1.45, 1.05, .16)); [bx(k, WB, (1.45, y, -1.95), (1.47, .045, .18)) for y in (.4, 1.03)]; musketen(k, (1.45, 0, .45), 0, 6, 1.0); lt42(k, (-.55, .05, .55), .4, T, 1.05, 'musk', feder=WB); lt42(k, (.95, 0, 1.15), PI, T, 1.05, 'musk'); lt42(k, (-1.2, .05, .75), -.8, 0x3a3438, 1.05); [flagge42(k, (x, 0, z), 1.95, .54, .42, r) for x, z, r in ((-2.08, .1, .01), (2.05, .85, PI))]; tulpen(k, (-1.15, 0, 1.75), 1.6, .5, 0, (T, 0xf4c22c, 0xe0372f)); linde(k, (1.85, 0, 1.75), .9); linde(k, (.35, 0, 1.75), .9); k.mark('spots', (.1, 0, 1.45), PI)
def ross42(k, p, ry=0, c=0x2f2826, s=1.):
    """Friese mit Schabracke in Spielerfarbe, weiß gesäumt"""
    nag(k, p, ry, c, s)
    with k.at(p, ry, s): [k.add([(e * .13, .34, -.22), (e * .13, .34, .1), (e * .137, .46, .1), (e * .137, .46, -.22)], [(0, 1, 2, 3) if e < 0 else (3, 2, 1, 0)], T, 't') for e in (1, -1)]; [k.rod(WB, (e * .136, .34, -.22), (e * .136, .34, .1), .013, 3) for e in (1, -1)]
def n42_stable_0(k):                                                    # Pferdehof: langer Reetstall mit Boxen, Koppel hinter dem Graben, Friesen
    bod(k, 4.45, 4.45, POL); mauer42(k, (-.1, 0, -1.25), 3.3, .95, 1.25, 0, ROS, (.8,), .1, 8, False, False); boxen(k, (-.1, .06, -.615), 4, 2.9, .74, (0x2f2826, None, 0x6a4630, 0x2f2826), T, WB, 0x2b1f16); wf(k, REET, (-.1, .93, -1.25), 3.3, 1.25, 1.05, .16, 0, 6, .32, None, REET[1], 1.1); [kf(k, (x, .35, -1.878), .18, .3, PI) for x in (-1.1, 0, .9)]; [kf(k, (e * 1.65 - .1, .35, -1.25), .18, .3, e * PI / 2) for e in (1, -1)]; schorn42(k, (.6, 1.75, -1.25), .3)
    koppel(k, (-2.0, .35), (-1.95, 1.8)); koppel(k, (-1.95, 1.8), (-.55, 1.95)); ross42(k, (-1.25, 0, 1.0), .7, 0x2f2826, 1.05); ross42(k, (1.25, 0, .8), -.9, 0x6a4630, 1.05); lt42(k, (.8, 0, .95), .8, T, 1.05); hooiberg(k, (1.85, 0, 1.55), .7); pumpe42(k, (.3, 0, 1.6), 0, .85); hayb(k, (1.95, 0, -.3), .2); hayb(k, (1.9, .0, -.65), -.1); flagge42(k, (2.05, 0, .15), 1.85, .52, .42, PI); weide(k, (-2.0, 0, -.2), .8); k.mark('spots', (0, 0, 2.05), PI)
def n42_stable_1(k):                                                    # Reitstall der Kürassiere: Backstein mit Glockengiebel, Boxen, Reitbahn, Karakolepfosten
    bod(k, 4.45, 4.45, KLI); pfl(k, (0, 0, .1), 3.7, 1.0, KLI, KLI2, .44); w, h, d = 3.75, 1.12, 1.3
    with k.at((0, 0, -1.25)):
        mauer42(k, (0, 0, 0), w, h, d, 0, ROS, (.92,), .12, 10); [boxen(k, (e * 1.24, .06, d / 2), 2, 1.15, .74, C, T, WB, 0x2b1f16) for e, C in ((1, (0x2f2826, 0xd8cbb4)), (-1, (0x6a4630, 0x2f2826)))]; wf(k, DB, (0, h, 0), w, d, .9, .1, 0, 5, .3, None, DB[1], 1.2); bx(k, ROS, (0, 0, d / 2 + .04), (1.05, h, .16)); bx(k, WB, (0, .92, d / 2 + .04), (1.07, .045, .18)); rf(k, DB, (0, h - .02, d / 2 - .35), .85, 1.0, .5, .03, PI / 2, 3, .27, None, None, 0); giebel42(k, (0, h, d / 2 + .06), 1.07, .95, 0, 'glocke', stein=False); tuer31(k, (0, 0, d / 2 + .12), .5, .62, 0, True, 0, WB); [kf(k, (e * w / 2, .35, 0), .18, .32, e * PI / 2) for e in (1, -1)]; [kf(k, (x, .35, -d / 2), .18, .32, PI) for x in (-1.3, -.45, .45, 1.3)]
        with k.at((-.0, h + .28, d / 2 + .135)): k.add([(x * 1.0, y * 1.0, .012) for x, y in ((-.1, -.04), (.08, -.04), (.1, .1), (.02, .24), (-.03, .22), (-.15, .12), (-.12, .07), (-.03, .1))], [(0, 1, 2, 7), (7, 2, 3, 4), (4, 5, 6, 7)], GOLD, jit=0)
    ross42(k, (.95, 0, .75), -1., 0x2f2826, 1.08); lt42(k, (.5, 0, .65), 1.2, T, 1.05, feder=WB); ross42(k, (-1.0, 0, 1.2), .9, 0xd8cbb4, 1.05); [(k.rod(WB, (x, 0, 1.75), (x, .62, 1.75), .03, 5), k.ball(T, (x, .66, 1.75), .05, 0, m='t')) for x in (-.4, .4, 1.2)]; pumpe42(k, (-1.7, 0, .35), 0, .9); [hayb(k, (1.85, y, z), .1) for y, z in ((0, 1.2), (0, 1.5), (.24, 1.35))]; [flagge42(k, (x, 0, z), 1.95, .54, .42, r) for x, z, r in ((-2.05, -.1, .01), (2.05, .3, PI))]; k.mark('spots', (0, 0, 2.05), PI)
def n42_market_0(k):                                                    # Bauernmarkt am Graben: Käse, Fisch und Blumen, Schute, Hochbrücke
    bod(k, 4.45, 4.45, POL); pfl(k, (0, 0, -.1), 3.0, 2.0, KLB, KLI, .4); zaan(k, (1.2, 0, -1.35), 1.35, .95, 1.3, .8, 0, GRZ, DO, 0., 2); stand42(k, (-1.3, 0, -1.15), .1, 'kaese', 1.2); stand42(k, (-1.55, 0, .3), PI / 2 - .2, 'fisch'); stand42(k, (1.55, 0, .3), -PI / 2 + .2, 'tulpen'); kaesebank(k, (.0, 0, .2), 0, 1.0, 5); kaesetraeger(k, (-.35, 0, -.45), PI / 2); kanal(k, (0, 0, 1.55), 4.35, .6, 0, .08); boot42(k, (-1.0, .05, 1.55), PI / 2, .95, True, 'kaese'); boot42(k, (1.45, .05, 1.55), -PI / 2, .85, False, 'fass'); [bx(k, mix(EIC, DEL, k.R()), (.3, .2, 1.13 + i * .12), (.5, .04, .11)) for i in range(8)]; [k.rod(T, (.3 + e * .24, .5, 1.12), (.3 + e * .24, .5, 1.98), .02, 4, m='t') for e in (1, -1)]; [k.rod(WB, (.3 + e * .24, .2, z_), (.3 + e * .24, .5, z_), .016, 4) for e in (1, -1) for z_ in (1.14, 1.96)]
    [lt42(k, p, r, c, 1.05, a) for p, r, c, a in (((.55, 0, .65), 2.6, T, 'mann'), ((-.85, 0, .35), -1.4, 0x8a4a58, 'frau'), ((.85, 0, .55), 1.5, 0x5d7d94, 'frau'))]; [flagge42(k, (x, 0, z), 1.85, .52, .42, r) for x, z, r in ((-2.05, -.45, .01), (2.05, -.5, PI))]; k.mark('spots', (.3, 0, 2.08), PI)
def waage42(k, p, s=1.):
    """Große Käsewaage: Balken in Spielerfarbe, zwei Schalen an Ketten"""
    with k.at(p, 0, s): bx(k, EIC2, (0, 0, 0), (.34, .06, .34)); k.rod(EIC2, (0, .05, 0), (0, 1.0, 0), .04, 6); k.beam(T, (-.44, .95, 0), (.44, .95, 0), .05, .05, 0, 't'); [([k.rod(IRON, (e * .4, .95, 0), (e * .4 + math.sin(a) * .14, .42, math.cos(a) * .14), .008, 3) for a in (0, 2.1, 4.2)], bx(k, EIC, (e * .4, .38, 0), (.32, .035, .32))) for e in (1, -1)]; kaese(k, (.4, .42, 0), .11, 3); [k.cyl(IRON, (-.4 + q * .07, .415, 0), .05, .1, 6) for q in (1, -1)]; k.ball(GOLD, (0, 1.05, 0), .05, 0)
def n42_market_1(k):                                                    # Waag: Stadtwaage mit offenen Toren, Treppengiebeln nach allen Seiten, Käse in Reihen, Träger
    bod(k, 4.45, 4.45, KLI); pfl(k, (0, 0, .8), 3.9, 2.2, KLI, KLI2, .42); w, h, z = 1.95, 1.35, -1.05
    with k.at((0, 0, z)):
        mauer42(k, (0, 0, 0), w, h, w, 0, ROS, (.86, 1.02), .14, 12); wf(k, DB, (0, h, 0), w, w, .95, .06, 0, 4, .3, None, DB[1], .1)
        for a in range(4):
            with k.at((0, 0, 0), a * PI / 2):
                rf(k, DB, (0, h, w / 2 - .32), .7, .95, .78, .03, PI / 2, 3, .27, None, None, 0); giebel42(k, (0, h, w / 2 - .045), .98, .95, 0, 'treppe'); [(pl(k, WB, (x, .12, w / 2), (.52, .5, .03)), disc_half(k, WB, (x, .61, w / 2 + .028), .26, 9), qd(k, HUT, (x, .12, w / 2 + .032), (.42, .5)), disc_half(k, HUT, (x, .61, w / 2 + .032), .21, 9)) for x in ((-.5, .5) if a % 2 == 0 else (0,))]; [kf(k, (x, 1.07, w / 2), .14, .2, 0, False) for x in (-.68, -.25, .25, .68)]; pf(k, DB, (0, .84, w / 2 + .16), w - .1, .3, .14, .03, 0, 2, .3) if a == 0 else None; kf(k, (0, h + .16, w / 2 + .03), .15, .24, 0, False)
                if a == 0: [k.beam(EIC2, (x, .62, w / 2), (x, .85, w / 2 + .28), .045, .045, 0) for x in (-.9, 0, .9)]
        laterne42(k, (0, h + .92, 0), .24, DB, 1, spitze=.8)
    waage42(k, (0, .05, .5), 1.05); [[kaese(k, (x0 + (i % 5) * .19, .05, z0 + (i // 5) * .24), .088, 2 if (i + j) % 3 == 0 else 1, rot=i // 5 == 1) for i in range(10)] for j, (x0, z0) in enumerate(((-1.75, .85), (.95, .85)))]; kaesetraeger(k, (-.1, .05, 1.45), PI / 2 - .3); stand42(k, (-1.65, 0, -.6), .5, 'fisch', 1.0); stand42(k, (1.65, 0, -.6), -.5, 'tulpen', 1.0); [lt42(k, p, r, c, 1.05, a) for p, r, c, a in (((.55, .05, .35), .5, T, 'mann'), ((-.75, .05, .6), -.9, 0x3a3438, 'mann'), ((.75, .05, 1.65), -2., 0x8a4a58, 'frau'))]; [flagge42(k, (x, 0, .2), 2.0, .54, .42, r) for x, r in ((-2.08, .01), (2.08, PI))]; k.mark('spots', (0, 0, 1.95), PI)
def n42_temple_0(k):                                                    # Dorfkirche: Backstein mit weißen Bändern, Reetdach, Holzturm mit Spitzhelm, Friedhof, Linden
    bod(k, 4.45, 4.45, POL); pfl(k, (0, 0, 1.3), .8, 1.5, KLB, KLI, .3)
    with k.at((0, 0, -.85)):
        mauer42(k, (0, 0, 0), 1.75, 1.15, 2.2, 0, ROS, (.36, .95), .12, 12, False); rf(k, REET, (0, 1.13, 0), 2.1, 1.75, 1.25, .14, PI / 2, 6, .3, None, None, .0); [giebel42(k, (0, 1.15, e * 1.03), 1.78, 1.38, 0 if e > 0 else PI, 'treppe', stein=False) for e in (-1,)]
        for s in (1, -1): [(blende(k, (s * .878, .42, z), .22, .6, s * PI / 2, True), bx(k, ROS2, (s * .95, 0, z + .32), (.16, .85, .14)), bx(k, BLST, (s * .95, .85, z + .32), (.2, .04, .18))) for z in (-.8, -.15, .5)]
        [blende(k, (x, .42, -1.102), .22, .6, PI, True) for x in (-.45, .45)]
        with k.at((0, 0, 1.2)): mauer42(k, (0, 0, 0), .95, 1.95, .95, 0, ROS, (.5, 1.1, 1.65), .14, 8); bx(k, GRZ, (0, 1.95, 0), (.88, .5, .88)); [bx(k, WB, (x * .42, 1.95, z * .42), (.07, .5, .07)) for x in (1, -1) for z in (1, -1)]; [(luke42(k, (math.sin(a) * .44, 2.05, math.cos(a) * .44), .26, .22, a)) for a in (0, PI / 2, PI, -PI / 2)]; spitzhelm(k, (0, 2.45, 0), .88, 1.35, DB, .1, 5, None, True); tuer31(k, (0, 0, .475), .36, .58, 0, True, 2, WB); wuhr(k, (0, 1.38, .475), .17); [blende(k, (s * .478, .7, 0), .18, .5, s * PI / 2) for s in (1, -1)]
    [kreuzgrab(k, (x, 0, z)) for x, z in ((-1.5, .3), (-1.75, .75), (-1.4, 1.1), (1.55, .5))]; lat31(k, (-2.05, 1.95), (-.5, 1.95), .3); lat31(k, (.5, 1.95), (2.05, 1.95), .3); [linde(k, (x, 0, z), s) for x, z, s in ((1.75, -1.4, 1.15), (-1.8, -1.4, 1.1), (1.75, 1.35, .85))]; lt42(k, (.8, 0, 1.2), -.6, 0x2f2c30, 1.05); lt42(k, (-.65, 0, 1.5), .7, 0x5d7d94, 1., 'frau'); flagge42(k, (-2.0, 0, 1.55), 1.75, .5, .4, .01); k.mark('spots', (0, 0, 2.08), PI)
def n42_temple_1(k):                                                    # Stadtkirche nach Hendrick de Keysers Art: Schiff mit Strebepfeilern und Quergiebeln, hoher Turm mit weißer Laterne
    bod(k, 4.45, 4.45, KLI); pfl(k, (0, 0, 1.6), 2.4, 1.0, KLI, KLI2, .4); w, h, d = 1.9, 1.42, 2.7
    with k.at((.35, 0, -.65)):
        mauer42(k, (0, 0, 0), w, h, d, 0, ROS, (.32, 1.18), .14, 12); rf(k, DB, (0, h, 0), d - .16, w, 1.05, .06, PI / 2, 5, .3, None, None, .0); giebel42(k, (0, h, d / 2 - .065), w + .02, 1.3, 0, 'hals'); giebel42(k, (0, h, -d / 2 + .065), w + .02, 1.25, PI, 'treppe', stein=False)
        for s in (1, -1):
            for z in (-.85, 0, .85):
                with k.at((s * w / 2, 0, z), s * PI / 2): pl(k, WB, (0, .4, 0), (.46, .72, .025)); disc_half(k, WB, (0, 1.115, .022), .23, 8); qd(k, GLOW, (0, .45, .028), (.36, .66), 'g'); disc_half(k, GLOW, (0, 1.105, .029), .18, 8); [qd(k, WB, (x, .45, .033), (.022, .74)) for x in (-.09, .09)]; qd(k, WB, (0, .78, .034), (.36, .022)); giebel42(k, (0, h, -.045), .72, .55, 0, 'glocke', stein=False); rf(k, DB, (0, h - .02, -.3), .5, .66, .33, .02, PI / 2, 2, .27, None, None, 0)
            [(bx(k, ROS2, (s * (w / 2 + .06), 0, z), (.18, 1.2, .14)), bx(k, BLST, (s * (w / 2 + .06), 1.2, z), (.22, .05, .18))) for z in (-1.28, -.42, .42, 1.28)]
        [kf(k, (x, .45, -d / 2), .22, .6, PI, False) for x in (-.5, 0, .5)]; tuer31(k, (.15, 0, d / 2), .42, .66, 0, True, 2, WB); [kf(k, (x, .5, d / 2), .2, .55, 0, False) for x in (.7,)]; disc(k, WB, (0, h + .42, d / 2 + .012), .2, 12); disc(k, GLOW, (0, h + .42, d / 2 + .018), .16, 12, 'g'); [k.beam(WB, (math.cos(a) * -.16, h + .42 + math.sin(a) * -.16, d / 2 + .024), (math.cos(a) * .16, h + .42 + math.sin(a) * .16, d / 2 + .024), .018, .008, 0) for a in (0, PI / 3, 2 * PI / 3)]
    turm42(k, (-1.05, 0, .55), .44, 2.35, (.36, .72, 1.18, 1.75), True, DB, 2, True, 1.15); [linde(k, (x, 0, z), s) for x, z, s in ((-1.7, -1.3, 1.1), (1.85, 1.4, .85), (-1.95, 1.65, .75))]; [lt42(k, p, r, c, 1.05, a) for p, r, c, a in (((.05, .05, 1.35), .5, 0x2f2c30, 'mann'), ((1.0, .05, 1.45), -.7, 0x8a4a58, 'frau'), ((.6, .05, 1.65), -2.4, T, 'mann'))]; [flagge42(k, (x, 0, z), 1.85, .52, .42, r) for x, z, r in ((2.05, .75, PI),)]; tulpen(k, (-1.55, 0, -.3), .8, .5, 0, (T, 0xf4c22c, WB)); k.mark('spots', (0, 0, 2.05), PI)
def n42_siege_0(k):                                                     # Geschützgießerei: Backsteinofen, Treppengiebel mit Kran, Bronzerohre, Schanzkörbe, Mörser
    bod(k, 4.45, 4.45, KLI2); haus42(k, (-.95, 0, -1.25), 1.75, 1.25, 1.45, 1.1, 0, 'treppe', 3, ROS, DO, 1, 0., tuer='tor', kran=True, laden=False)
    with k.at((1.05, 0, -1.3)): mauer42(k, (0, 0, 0), 1.15, 1.0, 1.15, 0, ROS2, (.75,), .12, 8, False); stumpf(k, ROS2, (0, 1.0, 0), 1.05, 1.05, .42, .42, .6); bx(k, ROS, (0, 1.6, 0), (.36, .9, .36)); [bx(k, c, (0, y, 0), (.4, .06, .4)) for y, c in ((1.95, T), (2.25, WB), (2.5, BLST2))]; bx(k, 0x17120f, (0, 2.56, 0), (.24, .01, .24)); arch31(k, (0, .42, .585), .24, WB); qd(k, 0x2b1f16, (0, .1, .58), (.46, .34)); disc_half(k, 0x2b1f16, (0, .43, .58), .23, 8); qd(k, 0xff9a3c, (0, .12, .586), (.32, .28), 'g'); k.mark('smoke', (0, 2.65, 0)); k.mark('fire', (0, .2, .6))
    kanone42(k, (1.35, 0, .55), -.3, 1.45); kanone42(k, (.35, 0, .75), -.1, 1.3); moerser(k, (-1.45, 0, 1.35), .2, 1.2); [(k.rod(BRONZE, (-1.75, .26, z), (-.75, .29, z), .1, 9, .72), [bx(k, EIC2, (x, 0, z), (.12, .18, .28)) for x in (-1.5, -.95)]) for z in (.3, .65)]; [schanzkorb(k, (x, 0, 1.75), 1.15) for x in (.35, .75, 1.15, 1.55)]; kugeln(k, (-.55, 0, 1.45), 3); lt42(k, (.2, 0, -.2), .6, T, 1.05); lt42(k, (-.35, 0, .55), -1.6, LED, 1.05); [flagge42(k, (x, 0, -.4), 1.95, .54, .42, r) for x, r in ((-2.08, .01), (2.08, PI))]; k.mark('spots', (-.2, 0, 1.95), PI)
# ====================================================================== kleine Bauten
def n42_tower_0(k):                                                     # Deichwarte: geteerter Holzturm auf Backsteinfuß, Galerie, Reethaube, Feuerkorb
    bod(k, 2.85, 2.85, POL); stumpf(k, GRA, (0, 0, -.1), 2.2, 2.0, 1.6, 1.5, .18); mauer42(k, (0, .15, -.1), 1.2, .55, 1.2, 0, ROS, (.36,), .08, 6)
    with k.at((0, .7, -.1)):
        stumpf(k, TEER, (0, 0, 0), 1.08, 1.08, .86, .86, 1.0); [bx(k, TEER2, (0, y, 0), (1.09 - y * .22, .024, 1.09 - y * .22)) for y in (.16, .32, .48, .64, .8)]; [k.beam(WB, (x * .53, 0, z * .53), (x * .43, 1.0, z * .43), .07, .07, 0) for x in (1, -1) for z in (1, -1)]; bx(k, EIC2, (0, .98, 0), (1.5, .07, 1.5), ohne=()); [k.beam(EIC2, (x * .4, .72, z * .4), (x * .68, .98, z * .68), .05, .05, 0) for x in (1, -1) for z in (1, -1)]; [(k.rod(WB, (x * .7, 1.05, z * .7), (x * .7, 1.32, z * .7), .025, 4)) for x in (1, 0, -1) for z in (1, 0, -1) if x or z]; [(bx(k, T, (0, 1.28, e * .7), (1.42, .05, .04)), bx(k, T, (e * .7, 1.28, 0), (.04, .05, 1.42))) for e in (1, -1)]
        bx(k, GRZ, (0, 1.05, 0), (.78, .55, .78)); [bx(k, WB, (x * .37, 1.05, z * .37), (.06, .55, .06)) for x in (1, -1) for z in (1, -1)]; [kf(k, (math.sin(a) * .39, 1.2, math.cos(a) * .39), .2, .24, a, True, False) for a in (0, PI / 2, PI, -PI / 2)]; spitzhelm(k, (0, 1.6, 0), .78, .8, REET, .16, 4)
        [kf(k, (math.sin(a) * .49, .32, math.cos(a) * .49), .15, .24, a, False) for a in (0, PI / 2, PI, -PI / 2)]
    btor(k, (0, .17, .5), .28, .44, 0, T, WB); stu(k, (0, 0, .62), .4, 2, .1, .08, BLST); trommel(k, (.75, .08, .85), .9); lt42(k, (-.65, .05, .95), .2, T, 1.05, 'pike'); flagge42(k, (1.2, 0, .55), 1.6, .44, .36, PI); weide(k, (-1.1, 0, -1.1), .6); k.mark('spots', (0, 0, 1.25), PI)
def n42_tower_1(k):                                                     # Stadtturm am Kanal: Backstein mit weißen Bändern, Geschützpforten, Uhr, hohe weiße Holzlaterne
    bod(k, 2.85, 2.85, KLI); pfl(k, (0, 0, .95), 2.3, .7, KLI, KLI2, .34); stumpf(k, BLST, (0, 0, -.15), 1.62, 1.62, 1.4, 1.4, .6); [bx(k, BLST2, (0, y, -.15), (1.63 - y * .37, .022, 1.63 - y * .37)) for y in (.2, .4)]; bx(k, WB, (0, .6, -.15), (1.46, .06, 1.46))
    turm42(k, (0, .52, -.15), .6, 1.75, (.42, .8, 1.2), True, DB, 2, False, .9)
    for a in range(4):
        with k.at((0, .52, -.15), a * PI / 2): a and (qd(k, 0x1f1a18, (0, -.32, .77), (.3, .22)), k.rod(BRONZE, (0, -.21, .6), (0, -.19, .95), .06, 8, .85)); [kf(k, (x, .5, .6), .18, .26, 0, True) for x in (-.27, .27)]
    btor(k, (0, .03, .61), .32, .5, 0, T, WB); stu(k, (0, 0, .66), .5, 2, .1, .05, BLST); schild42(k, (0, 1.42, .452), .1); [flagge42(k, (x, 0, .85), 1.6, .44, .36, r) for x, r in ((-1.22, .01), (1.22, PI))]; lt42(k, (.6, .05, .95), 0, T, 1.05, 'musk', feder=WB); k.mark('spots', (0, 0, 1.25), PI)
def n42_arms_0(k):                                                      # Rüstkammer: Backsteinwerkstatt mit Treppengiebel, Esse, Harnisch, Musketen, Hüte
    bod(k, 2.85, 2.85, KLI2); haus42(k, (-.4, 0, -.65), 1.45, 1.05, 1.15, .9, 0, 'treppe', 3, ROS, DB, 1, 0., tuer=None, kran=False, laden=False); qd(k, 0x2b1f16, (-.4, .1, -.06), (.5, .52)); [pl(k, WB, (-.4 + e * .28, .08, -.074), (.07, .6, .04)) for e in (1, -1)]; pl(k, WB, (-.4, .64, -.074), (.66, .07, .05)); qd(k, 0xff9a3c, (-.4, .14, -.052), (.26, .22), 'g'); k.mark('fire', (-.4, .2, -.03))
    mauer42(k, (.78, 0, -.75), .6, 1.4, .65, 0, ROS2, (.9,), .1, 5, False); bx(k, ROS2, (.78, 1.4, -.75), (.34, .75, .34)); bx(k, T, (.78, 1.85, -.75), (.37, .06, .37)); bx(k, WB, (.78, 2.12, -.75), (.42, .06, .42)); bx(k, 0x17120f, (.78, 2.18, -.75), (.22, .01, .22)); k.mark('smoke', (.78, 2.3, -.75)); k.cyl(EIC2, (.25, 0, .3), .13, .24, 7); bx(k, IRON, (.25, .24, .3), (.12, .07, .12)); bx(k, IRON, (.25, .31, .3), (.36, .09, .15)); k.cone(IRON, (.43, .36, .3), .05, .15, 5, (0, 0, -PI / 2)); musketen(k, (-.95, 0, .45), 0, 5, .65)
    with k.at((.95, 0, .3)): k.rod(EIC2, (0, 0, 0), (0, .36, 0), .03, 4); bx(k, EIC2, (0, 0, 0), (.26, .04, .26)); lat(k, [(.13, .26), (.1, .34), (.14, .44), (.13, .58), (.06, .64)], 0x3a3d43, 8, s=(1, 1, .8)); k.beam(T, (-.1, .36, .1), (.08, .6, .09), .05, .02, 0, 't'); lat(k, [(.08, .68), (.075, .75), (.03, .82)], 0x3a3d43, 8, cap=0x3a3d43)
    kanone42(k, (-.2, 0, .95), PI / 2, .85); bar(k, (1.2, 0, -.05), .8); lt42(k, (.3, 0, .7), PI, LED, 1.05); flagge42(k, (1.22, 0, .85), 1.55, .42, .34, PI); k.mark('spots', (.3, 0, 1.2), PI)
def n42_know_0(k):                                                      # Hohe Schule: Backsteinhaus mit Halsgiebel und Sternwarte, Globus, Fernrohr, Mikroskop, botanischer Garten
    bod(k, 2.85, 2.85, KLI); haus42(k, (-.35, 0, -.55), 1.55, 1.4, 1.3, .95, 0, 'hals', 3, ROS, DB, 2, 0., tuer='voll', kran=False)
    with k.at((.85, 0, -.55)): mauer42(k, (0, 0, 0), .75, 1.75, .75, 0, ROS3, (.6, 1.1), .12, 6); lat(k, [(.42, 1.75), (.42, 1.9), (.38, 2.05), (.24, 2.22), (0, 2.28)], [WB, SRG, SRG2, SRG], 10, cap=False); k.add([(-.06, 1.92, .425), (.06, 1.92, .425), (.05, 2.2, .26), (-.05, 2.2, .26)], [(0, 1, 2, 3)], HUT, jit=0); k.rod(GOLD, (0, 1.95, .2), (0, 2.25, .62), .045, 7, 1.25); [kf(k, (0, y, .375), .18, .3, 0) for y in (.25, .75, 1.25)]; [kf(k, (.375, y, 0), .18, .3, PI / 2) for y in (.75, 1.25)]; kf(k, (0, .75, -.375), .18, .3, PI)
    with k.at((.95, 0, .55)): lat(k, [(.14, 0), (.12, .08), (.05, .12), (.05, .36)], EIC2, 7); k.ball(0x2f6f9a, (0, .56, 0), .19, 1); rng_(k, GOLD, (0, .56, 0), .225); [k.blob(0x8fae58, (math.sin(a) * .165, .56 + b, math.cos(a) * .165), (.06, .05, .06), 0, .1) for a, b in ((.2, .05), (-.9, -.04), (2.4, .06))]
    with k.at((-1.0, 0, .35), .5): bx(k, EIC, (0, .28, 0), (.42, .035, .28)); [bx(k, EIC2, (x, 0, z), (.035, .28, .035)) for x in (-.18, .18) for z in (-.11, .11)]; lat(k, [(.07, .315), (.06, .34)], GOLD, 7, (-.08, 0, 0)); k.rod(GOLD, (-.08, .38, .0), (-.03, .56, -.05), .03, 6); k.rod(IRON, (-.11, .33, -.03), (-.09, .5, -.05), .012, 3); book(k, (.1, .315, .02), .55, .1)
    tulpen(k, (-.35, 0, 1.02), 1.0, .5, 0, (T, 0xe0372f, 0xf4c22c)); hecke(k, (-.9, 1.32), (.2, 1.32), .16); lt42(k, (.45, 0, .7), .5, 0x2f2c30, 1.05); lt42(k, (-.45, 0, .45), 1.4, T, 1.); flagge42(k, (1.24, 0, .1), 1.7, .42, .34, PI); k.mark('spots', (.55, 0, 1.2), PI)
# ====================================================================== Sternschanze
def stern42(k, y0, s0, y1, s1, c, P, m=None):
    """Mantelfläche zwischen zwei skalierten Sternumrissen"""
    n = len(P); k.add([(x * s, y, z * s) for s, y in ((s0, y0), (s1, y1)) for x, z in P], [(i, (i + 1) % n, n + (i + 1) % n, n + i)[::-1] for i in range(n)], c, m or mt(c), jit=.05)
def deckel(k, y, s, c, P, jit=.02): 
    """Sternfläche als Dreiecksfächer aus der Mitte"""
    n = len(P); k.add([(0, y, 0)] + [(x * s, y, z * s) for x, z in P], [(0, 1 + (i + 1) % n, 1 + i) for i in range(n)], c, mt(c), jit=jit)
STERN = [q for a in range(4) for q in [(lambda x, z: (x, z) if a == 0 else (z, -x) if a == 1 else (-x, -z) if a == 2 else (-z, x))(x, z) for x, z in ((-1.02, 1.86), (1.02, 1.86), (1.42, 2.32), (2.42, 2.42))]]       # je Seite: Kurtine, Flanke, Spitze der Bastion
def n42_castle_0(k):                                                    # Sternschanze: vier Pfeilbastionen aus Erdwällen mit Backsteinfuß, Wassergraben, Zugbrücke, Torhaus, Zeughaus, Mühle im Hof
    A = STERN; n = len(A); fl = sum(A[i][0] * A[(i + 1) % n][1] - A[(i + 1) % n][0] * A[i][1] for i in range(n)); A = A if fl > 0 else A[::-1]
    bod(k, 6.0, 6.0, GRA); bx(k, WAS, (0, .04, 0), (5.72, .05, 5.72)); [bx(k, WAS2, (e * (2.7 if a else u), .091, u if a else e * 2.7), (.05, .004, .5) if a else (.5, .004, .05)) for e in (1, -1) for a in (0, 1) for u in (-1.6, -.3, 1.1) if a or abs(u) > .5]; [(bx(k, GRA2, (e * 2.88, 0, 0), (.2, .14, 5.96)), bx(k, GRA2, (0, 0, e * 2.88), (5.56, .14, .2))) for e in (1, -1)]
    stern42(k, .04, 1.0, .34, .985, ROS, A); stern42(k, .34, 1.0, .4, 1.0, WB2, A); stern42(k, .4, 1.0, .4001, .97, WB2, A); stern42(k, .4, .97, .92, .85, GRA, A); stern42(k, .92, .85, .93, .8, GRA2, A); stern42(k, .93, .8, .62, .75, ERD2, A); deckel(k, .62, .76, KLB, A)
    Y = .62
    for x in (1, -1):
        for z in (1, -1):
            with k.at((x * 1.38, Y, z * 1.38), math.atan2(x, z)): bx(k, DEL, (0, 0, .02), (.62, .1, .72)); kanone42(k, (0, .1, .04), 0, 1.05); [schanzkorb(k, (e * .37, .0, -.2), 1.) for e in (1, -1)]
    with k.at((0, 0, 1.68)):                                            # Torhaus in der Kurtine
        mauer42(k, (0, .1, 0), 1.25, 1.3, .8, 0, ROS, (.55, 1.0), .1, 8); rf(k, DB, (0, 1.4, 0), 1.1, .8, .5, .06, 0, 3, .28, None, None, 0); [giebel42(k, (e * .57, 1.4, 0), .82, .62, e * PI / 2, 'treppe', stein=False) for e in (1, -1)]
        for e in (0, PI):
            with k.at((0, 0, 0), e): giebel42(k, (0, 1.38, .36), .8, .72, 0, 'treppe', stein=e == 0); rf(k, DB, (0, 1.38, .15), .4, .72, .5, .02, PI / 2, 2, .27, None, None, 0); arch31(k, (0, .82, .47), .27, WB, 9, .06); y0 = .22 if e == 0 else .62; qd(k, HUT, (0, y0, .404), (.54, .82 - y0 + .01)); disc_half(k, HUT, (0, .82, .404), .27, 9); [kf(k, (x, .72 if e else .5, .4), .15, .24, 0, False) for x in (-.45, .45)]
        [k.rod(IRON, (x, .22, .43), (x, 1.06, .43), .015, 4) for x in (-.18, -.06, .06, .18)]; [behang42(k, (x, 1.32, .41), .15, .36) for x in (-.47, .47)]
    with k.at((0, 0, 2.52)): [bx(k, mix(EIC, DEL, k.R()), (0, .2, -.42 + i * .12), (.62, .045, .11)) for i in range(8)]; [k.rod(IRON, (e * .28, .24, .35), (e * .28, 1.02, -.42), .012, 3) for e in (1, -1)]; [k.rod(T, (e * .3, .46, -.3), (e * .3, .46, .42), .02, 4, m='t') for e in (1, -1)]; [k.rod(WB, (e * .3, .22, z), (e * .3, .46, z), .018, 4) for e in (1, -1) for z in (-.3, .42)]; [bx(k, ROS2, (e * .24, .02, 0), (.1, .16, .1)) for e in (1, -1)]
    haus42(k, (-.72, Y, -.85), 1.15, 1.25, 1.2, .95, 0, 'hals', 2, ROS, DB, 2, .26, last='fass', stufen=1); haus42(k, (.62, Y, -.95), 1.35, .95, 1.0, .85, 0, 'treppe', 3, ROS2, DO, 1, 0., tuer='tor', kran=False)
    kugeln(k, (.75, Y, .25), 3); [bar(k, (x, Y, z), .9) for x, z in ((-1.2, .1), (-1.0, .3))]; [lt42(k, (x, Y, z), r, T, 1.05, a, feder=WB) for x, z, r, a in ((-.45, .75, 0, 'musk'), (.45, .75, 0, 'musk'), (0, .2, .4, 'mann'))]; piken(k, (1.1, Y, -.2), -PI / 2, 5, .7, 1.5); [flagge42(k, (x, Y, z), 1.95, .62, .48, r) for x, z, r in ((-.0, -.2, .01),)]; k.mark('spots', (0, 0, 2.95), PI)
# ====================================================================== Lager
def n42_store_0(k):                                                     # Speicherhäuser am Kanal: drei Schnabelgiebel mit Luken und Kranbalken, Fässer, Ballen, Schute
    bod(k, 4.4, 2.9, KLI); [haus42(k, (x, 0, -.65), 1.05, h, 1.35, .85, 0, 'schnabel', 2, c, S, 2, 0., True, last=l, tuer='tor', seiten=e) for x, h, c, S, l, e in ((-1.55, 1.45, ROS, DB, 'ballen', (-1,)), (-.48, 1.6, 0xa85c3e, DO, 'fass', ()), (.59, 1.45, ROS3, DB, None, (1,)))]; kanal(k, (0, 0, .95), 4.3, .6, 0, .1); boot42(k, (-.9, .07, .95), PI / 2, .95, True, 'fass'); boot42(k, (.95, .07, .95), -PI / 2, .85, False, 'kaese'); [bar(k, (x, 0, z), .95) for x, z in ((1.45, -.8), (1.75, -.75), (1.6, -.5))]; bar(k, (1.6, .32, -.68), .9); [ballen(k, (x, 0, z), 1.0) for x, z in ((1.45, .1), (1.85, .1))]; [sck(k, p, 1.1) for p in ((1.35, 0, -.2), (1.95, 0, -.25))]; [lt42(k, p, r, c, 1.05) for p, r, c in (((-1.0, 0, .35), .5, T), ((1.1, 0, .3), -1.2, 0x3a3438))]; flagge42(k, (2.05, 0, .4), 1.65, .46, .38, PI); k.mark('spots', (0, 0, 1.38), PI)
def n42_wood_0(k):                                                      # Sägemühle an der Zaan: Bockmühle auf grünem Sägeschuppen, Holz im Teich, Bretterstapel
    bod(k, 4.4, 2.9, POL)
    with k.at((-.9, 0, -.45)):
        bx(k, ROS, (0, 0, 0), (2.0, .1, 1.35)); [bx(k, EIC2, (x, .1, z), (.09, .72, .09)) for x in (-.95, -.32, .32, .95) for z in (-.62, .62)]; bx(k, TEER, (0, .1, -.6), (1.95, .72, .05)); bx(k, EIC2, (0, .8, 0), (2.05, .06, 1.4)); pf(k, DO, (0, .84, .42), 2.0, .55, .24, .12, 0, 2, .3); pf(k, DO, (0, .84, -.42), 2.0, .55, .24, .12, PI, 2, .3); lg(k, (0, .28, .2), 1.5, .13, 0, 0x8a6a48); [bx(k, STEEL, (x, .3, .2), (.02, .42, .16)) for x in (-.1, .1)]; [bx(k, EIC2, (x, .1, .2), (.12, .16, .34)) for x in (-.55, .55)]
        with k.at((0, 1.0, 0)):                                         # Mühlenhaus
            stumpf(k, GRZ, (0, 0, 0), .95, .95, .78, .78, 1.0); [bx(k, GRZ2, (0, y, 0), (.965 - y * .17, .022, .965 - y * .17)) for y in (.18, .36, .54, .72, .88)]; [k.beam(WB, (x * .465, 0, z * .465), (x * .385, 1.0, z * .385), .06, .06, 0) for x in (1, -1) for z in (1, -1)]; [kf(k, (math.sin(a) * .435, .36, math.cos(a) * .435), .16, .26, a, True) for a in (PI / 2, -PI / 2, PI)]; kf(k, (0, .22, .45), .16, .24, 0, False); wf(k, REET, (0, 1.0, 0), .78, .82, .48, .08, PI / 2, 3, .28, None, REET[2], .35); bx(k, T, (0, .86, .42), (.5, .12, .05)); k.rod(HUT, (0, .98, .2), (0, .98, .62), .05, 6)
        fluegel(k, (0, 1.98, .66), lambda: gitterfl(k, 1.12, .26, cs=(T, WB, T), c=EIC2, rim=EIC), .5)
    wasser(k, (1.2, 0, .75), 1.7, .95, WAS, WAS2, .07, EIC2); [lg(k, (x, .09, z), 1.15, .1, r, 0x7d5f42) for x, z, r in ((1.0, .5, .1), (1.25, .75, -.05), (1.2, 1.0, .08))]; stp(k, (1.3, 0, -.6), 3, 4, 1.2, .12, 0, 0x7d5f42, EIC); brt(k, (.35, 0, -.9), 4, .4, .9, .1); lt42(k, (.15, 0, .55), 1.2, T, 1.05); lt42(k, (-1.35, .1, .5), -.4, LED, 1.05); flagge42(k, (2.05, 0, .0), 1.65, .46, .38, PI); weide(k, (2.0, 0, -1.2), .6); brt(k, (-1.0, 0, 1.05), 3, .4, 1.1, PI / 2); k.mark('spots', (0, 0, 1.2), PI)
def n42_stone_0(k):                                                     # Mergelbruch: gelbe Kalkwand mit Stollen, gesägte Blöcke, Dreibein mit Winde, Ziegelofen, Schute
    bod(k, 4.4, 2.9, 0xb9a878); g, g2 = 0xe3cf98, 0xcdb67c
    with k.at((-1.0, 0, -.85)): [bx(k, mix(g, g2, k.R()), (x, y, z), d) for x, y, z, d in ((-.7, 0, -.15, (.85, 1.3, .85)), (.05, 0, -.25, (.75, 1.55, .7)), (.72, 0, -.1, (.7, 1.05, .9)), (-.35, 0, .3, (.5, .5, .35)))]; [bx(k, GRA, (x, y, z), d) for x, y, z, d in ((-.7, 1.3, -.15, (.88, .07, .88)), (.05, 1.55, -.25, (.78, .07, .73)), (.72, 1.05, -.1, (.73, .07, .93)))]; [bx(k, g2, (x, y, z), d) for x, y, z, d in ((-.7, .62, -.15, (.865, .025, .865)), (.05, .8, -.25, (.765, .025, .715)), (.72, .5, -.1, (.715, .025, .915)))]; qd(k, 0x3a3024, (.72, .02, .356), (.4, .44)); disc_half(k, 0x3a3024, (.72, .45, .356), .2, 7); [bx(k, EIC2, (.72 + e * .22, 0, .37), (.05, .62, .05)) for e in (1, -1)]; bx(k, EIC2, (.72, .6, .37), (.56, .06, .06))
    [bx(k, mix(g, 0xf0e2b8, k.R()), (x, y, z), (.36, .22, .26)) for x, y, z in ((-1.35, 0, .55), (-.95, 0, .6), (-1.15, .22, .57), (-1.7, 0, .35))]
    with k.at((-.1, 0, .35)): [k.rod(EIC2, (math.sin(a) * .42, 0, math.cos(a) * .42), (0, 1.35, 0), .03, 5) for a in (.3, 2.4, 4.5)]; k.rod(ROPE, (0, 1.3, 0), (0, .55, 0), .012, 4); bx(k, g, (0, .3, 0), (.3, .22, .22)); k.rod(T, (0, 1.28, 0), (0, 1.42, 0), .06, 6, m='t'); [bx(k, ROPE, (0, .29, 0), (.31, .24, .03))]
    with k.at((1.1, 0, -.7)): stumpf(k, ROS, (0, 0, 0), 1.15, .95, .95, .75, .95); [bx(k, WB, (0, y, 0), (1.16 - y * .2, .04, .96 - y * .2)) for y in (.35, .7)]; stumpf(k, ROS2, (0, .95, 0), .6, .5, .3, .3, .35); bx(k, ROS2, (0, 1.3, 0), (.26, .4, .26)); bx(k, WB, (0, 1.68, 0), (.32, .05, .32)); arch31(k, (0, .3, .47), .17, WB); qd(k, 0x2b1f16, (0, .04, .478), (.34, .27)); qd(k, 0xff9a3c, (0, .06, .484), (.22, .18), 'g'); k.mark('smoke', (0, 1.8, 0)); k.mark('fire', (0, .15, .5)); bx(k, T, (0, 1.05, 0), (.52, .05, .45))
    [[bx(k, mix(ROS, ROS3, k.R()), (x + (i % 2) * .02, i * .075, z), (.38, .07, .22)) for i in range(n)] for x, z, n in ((1.95, -.75, 6), (1.95, -.45, 4))]; karre(k, (.65, 0, .7), .35, None, EIC, 1.); bx(k, g, (.65, .32, .7), (.3, .2, .24), (0, .35, 0)); lt42(k, (.35, 0, .15), .9, T, 1.05); lt42(k, (-.65, 0, .35), -1.5, LED, 1.05); flagge42(k, (2.05, 0, .35), 1.65, .46, .38, PI); wasser(k, (1.5, 0, 1.12), 1.3, .42, WAS, WAS2, .07, EIC2); [bx(k, g, (x, .05, 1.1), (.24, .16, .2)) for x in ()]; k.mark('spots', (.1, 0, 1.15), PI)
def n42_harbor_0(k):                                                    # Kai der Kompanie: Speicher, Tretkran im Holzhaus, zwei Stege, Schuten
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, KLI)
    see(k); bx(k, ROS2, (0, -.45, -.25), (4.35, .65, 1.05)); bx(k, WB2, (0, .14, -.25), (4.38, .05, 1.08)); pfl(k, (0, 0, -.25), 4.25, 1.0, KLI, KLI2, .4, .205); [steg(k, x, .7, .25, 2.7, (EIC, DEL), EIC2) for x in (-1.45, .45)]; stu(k, (1.5, -.45, .55), .5, 5, .1, .13, BLST)
    haus42(k, (-1.62, 0, -1.85), 1.0, 1.45, 1.35, .9, 0, 'schnabel', 2, ROS, DB, 2, 0., True, last='ballen', tuer='tor', seiten=(-1,)); haus42(k, (-.58, 0, -1.85), 1.0, 1.6, 1.35, .9, 0, 'hals', 2, 0xa85c3e, DO, 2, 0., True, last=None, tuer='tor', seiten=(1,))
    with k.at((1.05, 0, -1.55)):                                        # Tretkran
        mauer42(k, (0, 0, 0), 1.15, .45, 1.15, 0, ROS, (.32,), .1, 4); bx(k, GRZ, (0, .45, 0), (1.0, .75, 1.05)); [bx(k, GRZ2, (0, .45 + i * .15, 0), (1.014, .022, 1.064)) for i in range(5)]; [bx(k, WB, (x * .48, .45, z * .5), (.07, .75, .07)) for x in (1, -1) for z in (1, -1)]; rf(k, DO, (0, 1.2, 0), 1.05, 1.0, .55, .06, PI / 2, 3, .27, None, WB, .06); [k.add([(-.5, 1.2, s * .52), (.5, 1.2, s * .52), (0, 1.75, s * .52)], [(0, 1, 2)[::s]], GRZ, jit=.02) for s in (1, -1)]
        for e in (1, -1):                                               # Treträder
            with k.at((e * .57, .72, 0), PI / 2): [k.beam(EIC2, (math.cos(a) * .4, math.sin(a) * .4, 0), (math.cos(b) * .4, math.sin(b) * .4, 0), .06, .1, 0) for a, b in [(i / 10 * TAU, (i + 1) / 10 * TAU) for i in range(10)]]; [k.beam(EIC, (math.cos(a) * -.38, math.sin(a) * -.38, 0), (math.cos(a) * .38, math.sin(a) * .38, 0), .04, .05, 0) for a in (0, PI / 3, 2 * PI / 3)]
        k.beam(EIC2, (0, .95, .4), (0, 1.85, 1.65), .13, .13, 0); k.beam(EIC2, (0, .55, .52), (0, 1.3, .95), .08, .08, 0); bx(k, T, (0, 1.72, 1.62), (.2, .14, .16)); k.rod(ROPE, (0, 1.82, 1.62), (0, .95, 1.62), .014, 4); ballen(k, (0, .72, 1.62), .95); luke42(k, (.0, .5, .525), .3, .34, 0, False)
    boot42(k, (-.5, -.3, 1.5), .05, 1.25, True, 'fass'); boot42(k, (1.5, -.3, 1.95), -.06, 1.1, True, 'kaese'); [bar(k, (x, .2, z), .85) for x, z in ((-.85, -.45), (-.6, -.3))]; [kaese(k, (x, .2, -.35), .1, 3) for x in (.35, .58)]; laterne31(k, (-1.0, .2, .12), .8); lt42(k, (.3, .2, -.0), 0, T, 1.05); lt42(k, (-1.5, .2, -.2), .4, 0x3a3438, 1.05); [flagge42(k, (x, .2, .1), 1.65, .5, .4, r) for x, r in ((-2.02, .01), (2.02, PI))]; k.mark('spots', (-.4, .2, .1), PI)
# ====================================================================== Mauern und Tor
def n42_walls_c(k):                                                     # Pfosten: Backsteinpfeiler mit weißen Bändern, Haube in Spielerfarbe, Steinkugel
    k.ao = .6; k.aos = .5; bx(k, BLST, (0, 0, 0), (.74, .18, .74)); bx(k, ROS, (0, .18, 0), (.64, .86, .64)); [bx(k, WB, (0, y, 0), (.665, .06, .665)) for y in (.36, .62, .86)]; bx(k, WB, (0, 1.04, 0), (.78, .07, .78)); k.add([(-.33, 1.11, .33), (.33, 1.11, .33), (.33, 1.11, -.33), (-.33, 1.11, -.33), (0, 1.38, 0)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], T, 't', jit=.03); k.ball(WB, (0, 1.44, 0), .1, 1)
def n42_walls_a(k):                                                     # Wallstück: Backsteinfuß mit weißem Band, darüber Erdbrustwehr mit Grassoden
    k.ao = .6; k.aos = .35; bx(k, BLST, (.375, 0, 0), (.75, .16, .5)); bx(k, ROS, (.375, .16, 0), (.75, .5, .42)); [bx(k, WB, (.375, y, 0), (.75, .05, .442)) for y in (.3, .6)]; [pl(k, k.pick((ROS2, ROS3)), (x, y, e * .21), (.13, .05, .012), 0 if e > 0 else PI) for x, y in ((.14, .2), (.52, .42), (.3, .5)) for e in (1, -1)]; k.add([(0, .66, .23), (.75, .66, .23), (.75, .98, .1), (0, .98, .1), (0, .98, -.1), (.75, .98, -.1), (.75, .66, -.23), (0, .66, -.23)], [(0, 1, 2, 3), (3, 2, 5, 4), (4, 5, 6, 7)], GRA, jit=.05)
def n42_gates(k):                                                       # Stadttor: zwei runde Backsteintürme mit Spitzhelmen, Treppengiebel über dem Bogen
    bod(k, 4.4, 1.5, KLI2, 18); k.ao = .9; k.aos = .5
    for s in (1, -1):
        bx(k, BLST, (s * 1.75, 0, 0), (1.0, .16, .5)); bx(k, ROS, (s * 1.75, .16, 0), (1.0, .5, .42)); [bx(k, WB, (s * 1.75, y, 0), (1.0, .05, .442)) for y in (.3, .6)]; k.add([(s * 1.25, .66, .23), (s * 2.24, .66, .23), (s * 2.24, .98, .1), (s * 1.25, .98, .1), (s * 2.24, .98, -.1), (s * 1.25, .98, -.1), (s * 2.24, .66, -.23), (s * 1.25, .66, -.23)], [f if s > 0 else f[::-1] for f in ((0, 1, 2, 3), (3, 2, 4, 5), (5, 4, 6, 7))], GRA, jit=.04)
        with k.at((s * 1.1, 0, 0)): lat(k, [(.46, 0), (.45, .18)], BLST, 12); lat(k, [(.42, .18), (.4, 2.05)], ROS, 12); [lat(k, [(.43 - y * .008, y), (.43 - y * .008, y + .055)], WB, 12, cap=False) for y in (.45, .8, 1.15, 1.5)]; lat(k, [(.41, 1.95), (.47, 2.03), (.47, 2.1)], WB, 12); cf(k, DB, (0, 2.08, 0), .53, .95, 10, 4, None, 0., None); k.ball(GOLD, (0, 3.05, 0), .05, 0); [luke42(k, (0, 1.6, e * .4), .16, .2, 0 if e > 0 else PI, False) for e in (1, -1)]; [qd(k, 0x241c18, (0, .92, e * .424), (.07, .2)) if e > 0 else None for e in (1, -1)]
    for e in (1, -1): k.add([(-.82, 1.95, e * .3), (-.82, 1.0, e * .3)] + [(math.cos(PI - i / 10 * PI) * .76, .95 + math.sin(i / 10 * PI) * .7, e * .3) for i in range(11)] + [(.82, 1.0, e * .3), (.82, 1.95, e * .3)], [f if e > 0 else f[::-1] for f in [(0, 1, 2, 3), (0, 3, 4), (0, 4, 5), (0, 5, 6), (0, 6, 7, 14), (14, 7, 8), (14, 8, 9), (14, 9, 10), (14, 10, 11), (14, 11, 12, 13)]], ROS, jit=.03); k.add([(math.cos(PI - i / 10 * PI) * r * .76, .95 + math.sin(i / 10 * PI) * (.7 * r), e * .318) for r in (1, 1.14) for i in range(11)], [(i, i + 1, 12 + i, 11 + i) if e > 0 else (i, 11 + i, 12 + i, i + 1) for i in range(10)], WB, jit=.02)
    k.add([(math.cos(PI - i / 10 * PI) * .76, .95 + math.sin(i / 10 * PI) * .7, e * .3) for e in (1, -1) for i in range(11)], [(i, i + 1, 12 + i, 11 + i)[::-1] for i in range(10)], ROS2, jit=.03); bx(k, WB, (0, 1.9, 0), (1.5, .07, .68), ohne=()); rf(k, DB, (0, 1.95, 0), .52, 1.4, .72, .02, PI / 2, 3, .27, None, None, 0)
    [giebel42(k, (0, 1.97, e * .27), 1.42, .95, 0 if e > 0 else PI, 'treppe') for e in (1, -1)]; [kf(k, (x, 2.02, e * .34), .13, .22, 0 if e > 0 else PI, False, False) for x in (-.36, .36) for e in (1, -1)]
    with k.part('door', (0, 0, 0)): [bx(k, mix(EIC, EIC2, k.R()), (-.66 + i * .19, .04, 0), (.18, 1.18, .07)) for i in range(8)]; [bx(k, IRON, (0, y, 0), (1.52, .05, .1)) for y in (.2, .6, 1.02)]; [bx(k, T, (e * .38, .7, 0), (.3, .26, .09)) for e in (1, -1)]
# ====================================================================== Verzeichnis
_G = dict(globals())
ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_42|fhome_42_\d(_[bc])?|uniq_42|n42_\w+)$', n)}
