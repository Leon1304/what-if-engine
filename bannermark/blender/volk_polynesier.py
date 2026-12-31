# Trachten des Volkes 67 Polynesier, siehe tracht.py: Wickel und Umhänge aus Rindenbaststoff (Tapa) in Spielerfarbe und Creme mit braunen Dreiecken, Bastumhänge mit Fransen, grüne Blattkränze mit Blüten, offenes dunkles Haar;
# bei den Vornehmen (Aliʻi) Helme mit halbmondförmigem Federkamm und glatte Federmäntel mit gelben Halbmonden. Waffen: Paddelkeule, Haizahnkeule, Speer mit Rochenstachel, Wurfspeer, Schleuder, Lavastein; keine Schilde.
# Später Schiffsbüchsen, Jacken in Spielerfarbe, weiße Riemen. Keine Pferde: der Späher läuft und trägt ein Muschelhorn.
# Mit Respekt: Oberkörper bedeckt oder im Umhang, keine Tatauierungen, keine Götterfiguren; Muster nur Dreiecke und Streifen.
from tracht import *
import tracht as TR, copy
from neuvolk import spaete, sparsam
from schlank import schlauch, stange, kiste, perle, rohr
from eigen import Neu, NIX
H67, HB67, HC67, HD67 = 0xa9724a, 0x8e5d3b, 0xc18c60, 0x764b30            # Hauttöne
HA67, HA2, GRAU = 0x2a1a14, 0x3e261a, 0xc4beb4                            # Haare
TA, TA2, TA3, BAST, BAST2 = 0xf3e7cb, 0x59331f, 0xb06a3c, 0xd9bd7c, 0xb8975a     # Tapa hell, Braun, Rotbraun, Bast
GRUE, GRUE2, GRUE3, BLU, BLU2, GELB = 0x4a9148, 0x73b056, 0x36743c, 0xe5466c, 0xfff3d6, 0xf4bb3a     # Blätter, Blüten, gelbe Federn
HO, HO2, HO3, MU, STACH, LAV, LAV2 = 0x7c4c2c, 0x4e2d1c, 0xb0875a, 0xfaf4e6, 0xefe2c6, 0x4b4a52, 0x68666e       # Holz, Muschel, Stachel, Lavastein
EIS, LED, LED2, MES = 0x7d868e, 0x7a5030, 0x4a3020, 0xd8a63c
def fl(k, P, c, m=None): two(k, P, [tuple(range(len(P)))], c, m or mt(c))
def ein(k, P, c, m=None): k.add(P, [tuple(range(len(P)))], c, m or mt(c), jit=.02)      # eine Seite, gegen den Uhrzeigersinn
def rund_zack(k, y, r, h=.034, C=(TA2,), grund=TA, sq=.82, n=8, r2=None):
    """Tapaband rundum: heller Grund, eine Reihe Dreiecke"""
    r2 = r2 or r; g = lambda a, t, o=0.: (math.sin(a) * (r + (r2 - r) * t + o), y + h * t, math.cos(a) * (r + (r2 - r) * t + o) * sq)
    for i in range(n): a, b = (i - .5) / n * TAU, (i + .5) / n * TAU; grund is not None and ein(k, [g(a, 0), g(b, 0), g(b, 1), g(a, 1)], grund); ein(k, [g(a, .08, .002), g(b, .08, .002), g((a + b) / 2, .92, .002 - r * (1 - math.cos(PI / n)))], C[i % len(C)])
# ---------- Kopf ----------
def haare(k, haut=H67, haar=HA67, lang=0.):
    """Volles, dunkles Haar; lang = fällt so weit über den Nacken"""
    head(k, haut, haar, hairs=False); k.ball(haar, (0, .553, -.016), (.095, .073, .087), 0, 0, (0, 0, 0))
    if lang: A = [-1.15, -.4, .4, 1.15]; P = [(math.sin(a) * r, y, -.012 - math.cos(a) * z) for y, r, z in ((.57, .091, .075), (.45, .104, .096), (.55 - lang, .09, .122)) for a in A]; two(k, P, [(j * 4 + i, j * 4 + i + 1, j * 4 + i + 5, j * 4 + i + 4) for j in range(2) for i in range(3)], haar)
def kranz(k, C=(GRUE, GRUE2, GRUE3), y=.572, r=.094, n=9, l=.052, bl=(BLU,), band=None):
    """Blattkranz: Reif, abstehende Blätter, Blüten über der Schläfe"""
    lat(k, [(r + .004, y - .012), (r + .012, y + .006), (r - .004, y + .02)], band or C[0], 8, (0, 0, -.004), PI / 8, cap=False)
    for i in range(n): a = (i + .5) / n * TAU; x, z = math.sin(a), math.cos(a); w = .03; b = .4 if i % 2 else -.4; fl(k, [(x * r - z * w * .5, y, z * r + x * w * .5 - .004), (x * (r + l * .6) - z * (w + b * .02), y + .022, z * (r + l * .6) + x * (w + b * .02) - .004), (x * (r + l) + z * b * .04, y + .042, z * (r + l) - x * b * .04 - .004), (x * r + z * w * .5, y, z * r - x * w * .5 - .004)], C[i % len(C)])
    [perle(k, c, (.07 - .035 * i, y + .02, .062 + .022 * i), .021) for i, c in enumerate(bl)]
def kopf_(haut, haar=HA67, lang=0., **kr): return lambda k: (haare(k, haut, haar, lang), kranz(k, **kr))
def stirnband(k, haut=H67, haar=HA67, c=T, lang=0., enden=True, zier=MU):
    """Gedrehtes Tuch um die Stirn, Enden im Nacken"""
    haare(k, haut, haar, lang); lat(k, [(.096, .548), (.101, .565), (.095, .585)], c, 8, (0, 0, -.004), PI / 8, cap=False); enden and [fl(k, [(0, .565, -.1), (q * .04, .57, -.095), (q * .065, .47, -.14), (q * .03, .455, -.145)], c) for q in (1, -1)]; zier and perle(k, zier, (0, .567, .099), .017)
def huetchen(k, haut=HB67, haar=HA67, c=BAST, band=T):
    """Sonnenhut aus Pandanus mit ausgefranstem Rand"""
    haare(k, haut, haar); n = 10; lat(k, [(.165, .555), (.094, .572)], c, n); k.add([(math.sin(i / n * TAU) * .165, .552, math.cos(i / n * TAU) * .165) for i in range(n)], [tuple(range(n))[::-1]], tint(c, .7)); lat(k, [(.096, .57), (.093, .598), (.07, .642)], [band, c], 8, cap=tint(c, 1.1))
def federhelm(k, haut=H67, haar=HA67, c=T, kamm=GELB, s=1., rand=GELB):
    """Federhelm (mahiole): anliegende Kappe, darüber ein breiter halbmondförmiger Kamm von der Stirn bis in den Nacken"""
    head(k, haut, haar, hairs=False); k.ball(haar, (0, .515, -.03), (.087, .06, .066), 0, 0, (0, 0, 0)); glocke(k, [(.1, .545), (.1, .575), (.075, .618), (0, .642)], [rand, c, c], 8, m=None)
    A = [(.1, .572), (.076, .627), (.0, .652), (-.07, .625), (-.107, .56)]; B = [(.145, .612), (.122, .682), (.02, .728), (-.092, .69), (-.142, .588)]; w = .021 * s
    V = [(e * w, y, z - .004) for e in (1, -1) for z, y in A + B]; n = 5; F = []
    for i in range(n - 1): F += [(i, i + 1, n + i + 1, n + i), (2 * n + i + 1, 2 * n + i, 3 * n + i, 3 * n + i + 1)]
    k.add(V, F, kamm, mt(kamm), jit=.03); k.add(V, [(n + i, n + i + 1, 3 * n + i + 1, 3 * n + i) for i in range(n - 1)] + [(0, n, 3 * n, 2 * n), (n - 1, 3 * n - 1, 4 * n - 1, 2 * n - 1)], c, mt(c), jit=.03)
def tuch67(k, haut, c=T, haar=HA67, bl=GELB):
    """Kopftuch der Büchsenzeit, darüber ein schmaler Blattkranz"""
    head(k, haut, haar, hairs=False); k.ball(haar, (0, .52, -.03), (.09, .06, .07), 0, 0, (0, 0, 0)); glocke(k, [(.099, .545), (.102, .578), (.07, .628), (0, .642)], [TA, c, c], 8, m=None); kranz(k, y=.565, r=.098, n=7, l=.034, bl=(bl,))
# ---------- Rumpf ----------
def tapa(k, c=T, rock=TA, w=1., gurt=TA2, lang=False, zack=(TA2,), n=8):
    """Gewickeltes Tuch: Brust in c, Wickelrock mit Dreiecksreihe am Saum"""
    torso(k, c, mt(c), rock, mt(rock), gurt, w, lang); R = (lambda y: ((.15 - .057 * (y - .05) / .19) if lang else (.128 - .0333 * (y - .115) / .125)) * w + .003); y = .062 if lang else .122; zack and rund_zack(k, y, R(y), .046, zack, None, n=n, r2=R(y + .046))
def schulterwurf(k, c=T, s=1, w=1., rand=TA):
    """Tuch schräg über einer Schulter, Saum hell"""
    strap(k, s, c, .062, f=w * 1.02, m=mt(c)); rand and strap(k, s, rand, .014, f=w * 1.05)
def bastrock(k, c=T, c2=GRUE2, w=1., n=11, y0=.236, y1=.1, breit=.8):
    """Bastrock: spitz zulaufende Streifen in zwei Farben"""
    for i in range(n):
        a = (i + .5) / n * TAU; b = PI / n * breit; g = lambda e, t, o=.005: (math.sin(a + e * b) * ((.1 + .04 * t) * w + o), y0 - (y0 - y1) * t, math.cos(a + e * b) * ((.1 + .04 * t) * w + o) * .82); q = c if i % 2 == 0 else c2; ein(k, [g(-1, .72), g(1, .72), g(1, 0), g(-1, 0)], q); fl(k, [g(-1, .72), g(0, 1.12), g(1, .72)], q)
def muschelkette(k, w=1., c=MU, n=5): [perle(k, c, (math.sin(a) * .066, .405 - math.cos(a) * .035, .058 + math.cos(a) * .026 * w), .0165) for a in [(-1 + 2 * i / (n - 1)) * 1.05 for i in range(n)]]
def bluetenkette(k, w=1., C=(BLU, BLU2, GELB)): schlauch(k, GRUE, [(-.062, .43, .03), (-.05, .36, .084 * w), (0, .315, .091 * w), (.05, .36, .084 * w), (.062, .43, .03)], [.013] * 5, 3); [perle(k, C[i % len(C)], (x, y, z * w + .012), .02) for i, (x, y, z) in enumerate(((-.052, .37, .084), (-.028, .33, .088), (0, .314, .09), (.028, .33, .088), (.052, .37, .084)))]
# ---------- Umhänge ----------
def umhang(k, c=T, l=.3, w=1., saum=TA, zack=TA2, A=1.25, innen=BAST2, kragen_=True, fransen=False, mond=None, y0=.435, streif=None):
    """Umhang um Rücken und Seiten. saum = helle Borte mit Dreiecken; fransen = Bastspitzen; mond = Halbmonde aus gelben Federn"""
    n = 6; Q = ((0, .1, .076), (.42, .147, .114), (.84, .182, .15), (1, .192, .16)); p = lambda a, j, o=0.: (math.sin(a) * (Q[j][1] * w + o), y0 - l * Q[j][0], -.006 - math.cos(a) * (Q[j][2] * w + o)); W = [-A + 2 * A * i / n for i in range(n + 1)]
    for j in range(3):
        f = (saum or c) if j == 2 else (streif if streif and j == 1 else c)
        for i in range(n): V = [p(W[i], j), p(W[i], j + 1), p(W[i + 1], j + 1), p(W[i + 1], j)]; ein(k, V[::-1], f); ein(k, V, innen)
    if saum and zack:
        for i in range(n): a, b = p(W[i], 3, .003), p(W[i + 1], 3, .003); t = p((W[i] + W[i + 1]) / 2, 2, -.002); ein(k, [b, a, t], zack)
    if fransen:
        for i in range(n * 2): u, v = W[0] + 2 * A * i / (2 * n), W[0] + 2 * A * (i + 1) / (2 * n); a, b = V3(p(u, 3)), V3(p(v, 3)); fl(k, [a, b, (a + b) / 2 + V3((0, -.05, 0))], (c, saum or innen)[i % 2])
    if mond:
        def B(a, y, r, h):                                               # Halbmond auf dem Mantel, offen nach oben
            P = [(a + r * math.cos(t), y - h * math.sin(t)) for t in (0, PI / 4, PI / 2, 3 * PI / 4, PI)] + [(a + r * .72 * math.cos(t), y - h * .42 * math.sin(t)) for t in (3 * PI / 4, PI / 2, PI / 4)]
            def g(a, y): t = (y0 - y) / l; j = 0 if t < .42 else 1 if t < .84 else 2; f = (t - Q[j][0]) / (Q[j + 1][0] - Q[j][0]); q = lambda i: Q[j][i] + (Q[j + 1][i] - Q[j][i]) * f; o = .009; return (math.sin(a) * (q(1) * w + o), y, -.006 - math.cos(a) * (q(2) * w + o))
            V = [g(*q) for q in P]; k.add(V, [(0, 7, 1), (1, 7, 6, 2), (2, 6, 5, 3), (3, 5, 4)], mond, jit=.02); k.add(V, [(1, 7, 0), (2, 6, 7, 1), (3, 5, 6, 2), (4, 5, 3)], mond, jit=.02)
        B(0, y0 - l * .5, .62, l * .3); [B(q * .95, y0 - l * .3, .3, l * .22) for q in (1, -1)]
    if kragen_: kr = c if kragen_ is True else kragen_; lat(k, [(.146 * w, .352), (.132 * w, .4), (.06, .447)], kr, 8, ph=PI / 8, s=(1, 1, .84), cap=False, m=mt(kr))
def fkragen(k, w=1., c=T, c2=GELB): lat(k, [(.152 * w, .34), (.148 * w, .362), (.13 * w, .402), (.06, .449)], [c2, c, c], 8, ph=PI / 8, s=(1, 1, .86), cap=False, m=None)      # Federkragen mit gelbem Rand
# ---------- Waffen ----------
def quer(k, o, d):
    """Achsen für eine Stangenwaffe: y entlang d, z nach vorn"""
    y = V3(d).normalized(); x = y.cross(V3((0, 0, 1))).normalized(); z = x.cross(y).normalized(); k.st.append(k.st[-1] @ Matrix.Translation(V3(o)) @ Matrix((x, y, z)).transposed().to_4x4())
def brett_(k, P, w, c):
    """Flache Platte, Umriss (x, y), Breitseite nach vorn"""
    n = len(P); k.add([(x, y, w / 2) for x, y in P] + [(x, y, -w / 2) for x, y in P], [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], c, jit=.03)
def paddelkeule(k, H, L=.5, s=1., breit=.058, c=HO, ang=.5, ry=.5, zier=MU):
    """Keule in Paddelform: langes flaches Blatt, eingelegte Muscheldreiecke, Griffwickel in Spielerfarbe"""
    with k.at(H, ry, s, ang):
        stange(k, c, (0, -.12, 0), (0, L * .42, 0), .0145, 5, anfang=True); brett_(k, [(-.014, L * .3), (.014, L * .3), (breit, L * .55), (breit * 1.06, L * .88), (0, L * 1.04), (-breit * 1.06, L * .88), (-breit, L * .55)], .022, c); kiste(k, c, (0, -.135, 0), (.04, .022, .04), ohne=()); stange(k, T, (0, .035, 0), (0, .1, 0), .02, 5, m='t')
        zier and [ein(k, [(x * e, y, e * .0125) for x, y in ((-breit * .7, L * .62 + d), (breit * .7, L * .62 + d), (0, L * .72 + d))], zier) for e in (1, -1) for d in (0, .13 * L / .5)]
def haikeule(k, H, L=.52, s=1., ang=.5, ry=.5, c=HO2, breit=.052):
    """Haizahnkeule: flaches Paddel, an beiden Kanten eine Reihe weißer Zähne"""
    with k.at(H, ry, s, ang):
        stange(k, HO, (0, -.12, 0), (0, L * .36, 0), .0145, 5, anfang=True); brett_(k, [(-.014, L * .26), (.014, L * .26), (breit, L * .44), (breit * 1.1, L * .84), (breit * .5, L), (-breit * .5, L), (-breit * 1.1, L * .84), (-breit, L * .44)], .024, c); kiste(k, HO, (0, -.135, 0), (.04, .022, .04), ohne=()); stange(k, T, (0, .035, 0), (0, .1, 0), .02, 5, m='t')
        for q in (1, -1):
            for i in range(5): y = L * (.45 + .095 * i); x = breit * (1 + .1 * (i / 4)) - .004; fl(k, [(q * x, y, 0), (q * x, y + L * .085, 0), (q * (x + .042), y + L * .03, 0)], MU)
        [ein(k, [(x * e, y, e * .0135) for x, y in ((-.03, L * .52), (.03, L * .52), (0, L * .68))], T, 't') for e in (1, -1)]
def speer(k, H, L=1.22, c=HO3, s=1., wider=2):
    """Langer Speer aus Kokosholz, Spitze aus Rochenstachel mit Widerhaken, darunter ein Bastbüschel in Spielerfarbe"""
    b, a = schaft(k, H, L, -.26, c, .0125); d = V3((0, math.cos(a), math.sin(a))); b = V3(b); quer(k, b - d * .03, d); stange(k, HO2, (0, -.05, 0), (0, .05, 0), .018 * s, 5); stange(k, STACH, (0, .04, 0), (0, .24 * s, 0), .016 * s, 5, .02); [fl(k, [(q * .008, .07 + .05 * i, 0), (q * .046 * s, .055 + .05 * i, 0), (q * .008, .115 + .05 * i, 0)], STACH) for i in range(wider) for q in (1, -1)]; lat(k, [(.05 * s, -.15), (.032 * s, -.08), (.017, -.045)], [T, TA], 6, cap=False, m=None); k.st.pop()
def wurfspeer(k, H, L=.86, spitze=STACH, quaste=T, c=HO3):
    """Wurfspeer in der hängenden Hand: Spitze vorn unten, Bastschweif hinten"""
    d = V3((-.26, -.5, .86)).normalized(); m = V3(H); a, b = m - d * L * .5, m + d * L * .42; stange(k, c, a, b, .0115, 5, anfang=True); stange(k, spitze, b, b + d * .14, .018, 5, .02); quaste and [fl(k, [tuple(a + V3((q * .004, 0, 0))), tuple(a + d * .13), tuple(a + d * .05 + V3((q * .04, 0, 0))), tuple(a - d * .05 + V3((q * .035, 0, 0)))], quaste) for q in (1, -1)]
def ersatz(k, H, n=3, L=.8):
    """Weitere Wurfspeere, schräg in der linken Hand"""
    x, y, z = H
    for i in range(n): q = (i - (n - 1) / 2) * .032; a, b = V3((x + .07 + q * .7, y - .22, z + .012 * i)), V3((x - .3 - q * 1.5, y - .22 + L * .76, z - .02)); e = b + (b - a) * .18; stange(k, HO3, a, b, .0105, 4); stange(k, STACH, b, e, .016, 4, .02)
    stange(k, T, (x - .025, y + .075, z - .004), (x - .04, y + .115, z - .006), .042, 6, m='t')
def schleuder(k, H, s=1., stein=LAV2):
    """Schleuder: zwei Schnüre aus Kokosfaser, unten die Tasche mit geschliffenem Stein"""
    x, y, z = H; P = (x + .03, y - .15 * s, z + .1)
    for q in (1, -1): schlauch(k, BAST, [(x + q * .008, y - .01, z + .004), (x + .015 + q * .016, y - .09 * s, z + .06), (P[0] + q * .02, P[1] + .012, P[2])], [.0065] * 3, 3)
    k.ball(LED, P, (.034, .022, .03), 0, 0, (0, 0, 0)); perle(k, stein, (P[0], P[1] + .018, P[2]), .027)
def steinbeutel(k, s=-1, c=BAST2): lat(k, [(.03, 0), (.052, .035), (.04, .085)], [c, T], 6, (s * .122, .12, .02), cap=LAV, m=None); perle(k, LAV2, (s * .122, .21, .03), .022)
def lavastein(k, H, s=1.):
    """Kopfgroßer Lavastein im Bastnetz"""
    x, y, z = H; k.ball(LAV, (x, y - .055 * s, z + .03), (.066 * s, .06 * s, .064 * s), 0, 0, (0, 0, 0)); [k.add([(x + math.sin(a) * r, y - .055 * s + h, z + .03 + math.cos(a) * r) for r, h in ((.068 * s, -.03), (.074 * s, .012), (.02, .06 * s))] + [(x + math.sin(a + .3) * r, y - .055 * s + h, z + .03 + math.cos(a + .3) * r) for r, h in ((.068 * s, -.03), (.074 * s, .012), (.02, .06 * s))], [(0, 3, 4, 1), (1, 4, 5, 2)], BAST) for a in (0, TAU / 3, 2 * TAU / 3)]
def muschelhorn(k, H):
    """Tritonshorn, an den Mund gehoben"""
    x, y, z = H; a, b, c, d = V3((x - .06, y + .15, z)), V3((x - .035, y + .11, z + .05)), V3((x, y + .06, z + .1)), V3((x + .025, y + .055, z + .17)); schlauch(k, [HO, 0xf6e6cc, 0xf0b894], [a, b, c, d], [.011, .018, .052, .038], 6, ende=True); [perle(k, MU, tuple(c + V3((q * .036, .034, -.012 + i * .03))), .017) for i in range(2) for q in (1, -1)]; fl(k, [tuple(b), tuple(b + V3((.012, -.11, .02))), tuple(b + V3((.035, -.09, 0)))], T)
def stab67(k, H):
    """Stab der Heilerin: Blätterbüschel, darüber das Licht"""
    x, y, z = stab_(k, H, .6, c=HO); [fl(k, [(x, y - .05, z), (x + math.sin(a) * .05 - math.cos(a) * .022, y + .02, z + math.cos(a) * .05 + math.sin(a) * .022), (x + math.sin(a) * .105, y + .035, z + math.cos(a) * .105), (x + math.sin(a) * .05 + math.cos(a) * .022, y + .02, z + math.cos(a) * .05 - math.sin(a) * .022)], (GRUE, GRUE2, GRUE3)[i % 3]) for i, a in enumerate([j * TAU / 5 for j in range(5)])]; licht(k, (x, y + .06, z), .054)
def schale(k, H): x, y, z = H; lat(k, [(.03, -.01), (.062, .025), (.066, .042)], HO, 7, (x, y + .015, z + .035), cap=GRUE2); perle(k, BLU, (x + .01, y + .065, z + .04), .02)
def fahne67(k, H):
    """Fahne in Form eines Krebsscherensegels: zwei gebogene Spieren, tief ausgeschnittene Oberkante, Spielerfarbe mit einem Tapastreifen aus Dreiecken"""
    x, y, z = mast_(k, H, 1.2, c=HO, knauf=None); y -= .02; h = .56; w = .56
    A = lambda t: (-.02 - .1 * math.sin(PI * t * .5) * t, t * h); B = lambda t: (-w * (t ** .8), .82 * h * t ** 1.15 + .02)
    def S(t, u): q = t * (1 - .36 * math.sin(PI * u)); (x0, y0), (x1, y1) = A(q), B(q); return (x + x0 + (x1 - x0) * u, y - h * .86 + y0 + (y1 - y0) * u, z + .03 * math.sin(u * 5) * t)
    nt, nu = 4, 3
    for i in range(nt):
        for j in range(nu): P = [S(i / nt, j / nu), S(i / nt, (j + 1) / nu), S((i + 1) / nt, (j + 1) / nu), S((i + 1) / nt, j / nu)]; fl(k, P[1:] if i == 0 else P, TA if i == 2 else T)
    for j in range(nu * 2): [k.add([(a, b, c + e * .006) for a, b, c in (S(.52, (j + .08) / nu / 2), S(.52, (j + .92) / nu / 2), S(.72, (j + .5) / nu / 2))][::e], [(0, 1, 2)], TA2, jit=0) for e in (1, -1)]
    schlauch(k, HO3, [S(t, 1) for t in (0, .35, .7, 1.04)], [.011, .011, .01, .007], 4, ende=True); schlauch(k, HO3, [S(t, 0) for t in (0, .5, 1.04)], [.011, .01, .008], 4, ende=True); [fl(k, [(x, y - .02, z), (x + q * .035, y + .07, z), (x + q * .012, y + .16, z)], GELB if q > 0 else GRUE2) for q in (1, -1)]
def tragekorb(k, voll=(GELB, 0x8aa648, 0xc86a4a), c=BAST): lat(k, [(.07, 0), (.088, .13)], c, 7, (0, .23, -.15), cap=BAST2); lat(k, [(.0795, .05), (.083, .085)], T, 7, (0, .23, -.15), cap=False, m='t'); [perle(k, q, (x, .37, -.15 + z), .036) for (x, z), q in zip(((.035, .02), (-.04, 0), (0, -.035)), voll)]
def patronen(k, s=1): strap(k, s, LED2, .034, f=1.04); [kiste(k, MES, (s * x, y, .088), (.014, .03, .014), (0, 0, s * -.75), ohne=(0, 3)) for x, y in ((.05, .36), (.02, .322), (-.01, .286))]
def pulverhorn(k, s=-1): schlauch(k, [MU, STACH], [(s * .1, .27, .05), (s * .14, .2, .035), (s * .135, .14, -.03)], [.012, .022, .028], 5, ende=True)
def jacke(k, c=T, w=1.02, rock=TA, knopf=MES, kr=TA, gurt=LED2):
    """Seemannsjacke über dem Wickelrock"""
    torso(k, c, mt(c), rock, mt(rock), gurt, w); rohr(k, c, (0, .168, 0), .122 * w, .058, 8, .84, m=mt(c), sq=.82); rock == TA and rund_zack(k, .12, .1315 * w, .04, (TA2,), None, r2=.121 * w); [ein(k, [(x - .007, y, .086 * w), (x + .007, y, .086 * w), (x + .007, y + .013, .086 * w), (x - .007, y + .013, .086 * w)], knopf) for x in (-.024, .024) for y in (.275, .32, .365)]; lat(k, [(.072, .418), (.064, .455)], kr, 7, s=(1, 1, .9), cap=False, m=mt(kr))
def armbast(k, s, E, H): p = V3((0, .012, 0)).lerp(V3(E), .55); [fl(k, [tuple(p + V3((math.sin(a) * .036 - math.cos(a) * .016, 0, math.cos(a) * .036 + math.sin(a) * .016))), tuple(p + V3((math.sin(a) * .036 + math.cos(a) * .016, 0, math.cos(a) * .036 - math.sin(a) * .016))), tuple(p + V3((math.sin(a) * .06, -.055, math.cos(a) * .06)))], GRUE2 if i % 2 else GRUE) for i, a in enumerate([j * TAU / 5 for j in range(5)])]      # Blattband am Oberarm
bf = lambda haut=H67, band=None: lambda k: barfuss(k, haut, None, band)
def bfb(haut=H67, c=GRUE2):
    """Nackte Füße, Blätterkranz unter dem Knie"""
    def f(k):
        for i, s in enumerate((1, -1)):
            with k.part(f'leg{i}', (s * .052, HIP, 0)): stange(k, haut, (0, .01, 0), (0, -.17, 0), .041, 5, .8); kiste(k, haut, (0, -.19, .018), (.058, .035, .108)); [fl(k, [(math.sin(a - .5) * .036, -.09, math.cos(a - .5) * .036), (math.sin(a + .5) * .036, -.09, math.cos(a + .5) * .036), (math.sin(a) * .058, -.14, math.cos(a) * .058)], (c, GRUE)[j % 2]) for j, a in enumerate([q * TAU / 4 for q in range(4)])]
    return f
SO = lambda c=T, z=None, w=1., haut=None: a_(c, None, w, z and stulpe(z, 1.1, .6, .8), haut)
NA = lambda haut=H67, z=T, w=1.: a_(haut, None, w, oberarm(z) if z else None, haut)       # nackter Arm mit Armband
NB = lambda haut=H67, w=1.: a_(haut, None, w, armbast, haut)
V67 = Volk(67, H67,
    bein={'*': bf(), 'worker': bf(HB67), 'worker_1': bf(HC67), 'scout': bf(HB67, GRUE2), 'spear': bfb(HB67), 'spear_1': bf(H67, GRUE2), 'sword': bf(HC67, GRUE), 'sword_1': bf(HB67, GELB), 'archer': bf(HD67), 'archer_1': bf(HC67, GRUE2), 'xbow': bf(H67), 'healer': bf(HC67), 'banner': bf(H67, GELB), 'gunner': bf(HB67, T), 'musk': lambda k: hose(k, TA, HB67, 1.), 'skirm': bf(HD67, GRUE2), 'gren': bf(HB67, BAST), 'keg': lambda k: hose(k, TA, HC67, 1.02)},
    arm={'*': NA(), 'worker': NA(HB67), 'worker_1': NA(HC67, TA), 'scout': NA(HB67, GRUE2), 'spear': NB(HB67), 'spear_1': NA(H67, T, 1.04), 'sword': NA(HC67, T, 1.06), 'sword_1': NA(HB67, GELB, 1.08), 'archer': NA(HD67), 'archer_1': NB(HC67), 'xbow': NA(H67, T, 1.04), 'healer': NB(HC67), 'banner': NA(H67, GELB, 1.04), 'gunner': NA(HB67, T, 1.04), 'musk': SO(T, TA, 1.02, H67), 'skirm': NB(HD67), 'gren': NA(HB67, BAST, 1.1), 'keg': SO(TA, T, 1.04, HC67)},
    rumpf={'*': lambda k: tapa(k), 'worker': lambda k: (tapa(k, TA, T, 1.02, TA2, False, (TA,)), schulterwurf(k, T, 1, 1.02, None)), 'worker_1': lambda k: (tapa(k, T, TA, .98, TA3), bluetenkette(k)), 'scout': lambda k: (tapa(k, T, TA, .97), muschelkette(k)), 'spear': lambda k: (tapa(k, TA, T, 1.02, TA2, False, None), bastrock(k, T, GRUE2, 1.02), schulterwurf(k, T, 1, 1.02, TA2)), 'spear_1': lambda k: (tapa(k, T, TA, 1.04, TA2), schulterwurf(k, TA, -1, 1.04, TA2), muschelkette(k, 1.05)),
           'sword': lambda k: (tapa(k, T, TA, 1.05, TA2, False, (T,)), schulterwurf(k, TA3, 1, 1.05, TA)), 'sword_1': lambda k: (tapa(k, TA, T, 1.06, GELB, False, (GELB,)), muschelkette(k, 1.08)), 'archer': lambda k: (tapa(k, TA, T, .98, TA2, False, (TA,)), schulterwurf(k, T, 1, .98, TA2)), 'archer_1': lambda k: (tapa(k, T, TA3, 1., TA, False, (TA,)), muschelkette(k)), 'xbow': lambda k: (tapa(k, T, TA, 1.04, BAST), schulterwurf(k, BAST2, -1, 1.04, None), steinbeutel(k)),
           'healer': lambda k: tapa(k, TA, TA, 1.02, T, True, (T, TA2), n=6), 'banner': lambda k: (tapa(k, TA, T, 1.04, GELB, False, (TA,)), muschelkette(k, 1.05)), 'gunner': lambda k: (tapa(k, T, TA, 1.03, LED), schulterwurf(k, LED2, -1, 1.03, None), pulverhorn(k)), 'musk': lambda k: (jacke(k, T, 1.02, TA), strap(k, 1, 0xf6f4ee, .026, f=1.06), kiste(k, LED2, (-.112, .16, 0), (.045, .06, .08), ohne=())),
           'skirm': lambda k: (tapa(k, BAST, T, 1., TA2, False, (TA,)), patronen(k)), 'gren': lambda k: (tapa(k, T, BAST2, 1.08, LED, False, (T,)), schuerze(k, LED, .12, .14, .1, .125)), 'keg': lambda k: (tapa(k, TA, T, 1.05, LED2, False, None), schuerze(k, LED, .13, .13, .1, .125))},
    kopf={'*': kopf_(H67), 'worker': lambda k: huetchen(k), 'worker_1': kopf_(HC67, HA2, .17, bl=(BLU, BLU2)), 'scout': kopf_(HB67, bl=(GELB,)), 'spear': kopf_(HB67, HA2, .1), 'spear_1': lambda k: (haare(k, H67, HA67), kranz(k, y=.575, l=.075, n=10, bl=(BLU, GELB))), 'sword': lambda k: stirnband(k, HC67, HA67, T, .12), 'sword_1': lambda k: federhelm(k, HB67), 'archer': lambda k: stirnband(k, HD67, HA67, T), 'archer_1': kopf_(HC67, HA2, .15, bl=(GELB, BLU)), 'xbow': lambda k: stirnband(k, H67, HA2, T, .1),
          'healer': kopf_(HC67, GRAU, .16, bl=(BLU,), n=7), 'banner': lambda k: federhelm(k, H67, HA67, T), 'gunner': lambda k: tuch67(k, HB67), 'musk': lambda k: tuch67(k, H67, T, HA67, BLU), 'skirm': kopf_(HD67, C=(GRUE3, GRUE, GRUE2), l=.07, bl=(T,)), 'gren': lambda k: stirnband(k, HB67, HA67, TA3), 'keg': lambda k: huetchen(k, HC67, HA2, BAST, T)},
    ruecken={'*': NIX, 'worker': tragekorb, 'worker_1': NIX, 'spear': NIX, 'spear_1': lambda k: umhang(k, T, .28, .98), 'sword': lambda k: umhang(k, T, .2, .92, BAST, None, fransen=True, kragen_=False), 'sword_1': lambda k: (umhang(k, T, .29, .98, GELB, None, kragen_=False, mond=GELB, innen=TA), fkragen(k)), 'archer': NIX, 'archer_1': lambda k: umhang(k, BAST, .21, .92, T, None, fransen=True, kragen_=False), 'xbow': NIX, 'healer': lambda k: umhang(k, T, .28, 1.02, TA, TA2, A=1.2), 'banner': lambda k: (umhang(k, T, .31, 1.02, GELB, None, kragen_=False, mond=GELB, innen=TA), fkragen(k, 1.03)),
             'gunner': lambda k: umhang(k, T, .2, .9, TA, TA2, kragen_=False), 'musk': lambda k: umhang(k, T, .25, .95, TA, TA2, kragen_=False), 'skirm': lambda k: umhang(k, GRUE, .2, .9, GRUE2, None, fransen=True, kragen_=False, streif=T), 'gren': lambda k: (lat(k, [(.06, 0), (.078, .13)], BAST2, 7, (0, .23, -.14), cap=HO2), perle(k, LAV2, (.02, .37, -.14), .045))},
    schild=NIX, speer={'*': speer, 'spear_1': lambda k, H: speer(k, H, 1.34, HO, 1.18, 3)}, klinge={'*': paddelkeule, 'sword_1': lambda k, H: paddelkeule(k, H, .54, 1.04, .078, HO2)}, signal=muschelhorn, stab={'*': stab67, 'scout': muschelhorn}, linke={'healer': schale, 'archer': ersatz, 'archer_1': ersatz, 'xbow': lambda k, H: perle(k, LAV2, (H[0], H[1] + .02, H[2] + .035), .032), '*': NIX}, fahne=fahne67, bombe={'*': lavastein, 'archer': wurfspeer, 'archer_1': lambda k, H: wurfspeer(k, H, .9, MU, T, HO), 'xbow': schleuder},
    gewehr={'gunner': dict(L=.62, r=.0145, stock=0x6a4426, metal=0x8a9096), 'musk': dict(L=.74, r=.0135, stock=0x7a4a28, metal=0x7d868e), 'skirm': dict(L=.84, r=.0125, stock=0x5a3822)},
    fass=lambda k: (lat(k, [(.088, 0), (.12, .07), (.12, .15), (.088, .225)], [HO, T, HO], 9, cap=LED2), [lat(k, [(.123, y), (.123, y + .016)], EIS, 9, cap=False) for y in (.055, .15)], funke(k, LUNTE)))
G67 = globals()
# ====================================================================== zu Fuß statt zu Pferd, Werfer statt Bogner
def neig(f, a=.1):
    """Oberkörper leicht nach vorn geneigt"""
    def g(k):
        with k.at((0, .19, 0), 0, 1, a), k.at((0, -.19, 0)): f(k)
    return g
WERFER = {r: figur(Neu(V67, {'*': r}), 'gren') for r in ('archer', 'archer_1', 'xbow')}
SPAEHER = figur(Neu(V67, {'*': 'scout'}, rumpf=neig(lambda k: V67('rumpf', 'scout', k)), kopf=neig(lambda k: V67('kopf', 'scout', k)), ruecken=neig(lambda k: umhang(k, T, .19, .9, TA, None, kragen_=False))), 'healer')
# ====================================================================== eigene Einheit: Haizahn-Keulenkrieger
def u_f67(k, haut=HB67):
    """Kräftiger Krieger im Blattkranz, Bastrock in Spielerfarbe, Bastkragen, die gezähnte Keule in der Rechten, die Linke zur Faust geballt"""
    bfb(haut)(k); tapa(k, TA, T, 1.08, TA2, False, None); bastrock(k, T, GRUE2, 1.1, 12, y1=.092); schulterwurf(k, T, 1, 1.08, TA2); haare(k, haut, HA67, .12); kranz(k, y=.575, l=.075, n=10, bl=(BLU, GELB)); muschelkette(k, 1.1); umhang(k, BAST, .19, .98, T, None, fransen=True, kragen_=False)
    def R(k): H = arm(k, 1, haut, 'v', haut, w=1.12); armbast(k, 1, E0(1), H); haikeule(k, H, .56, 1.08)
    def L(k): H = arm(k, -1, haut, 'v', haut, E=(-.06, -.085, .02), H=(-.03, -.1, .125), w=1.12); armbast(k, -1, (-.06, -.085, .02), H); stulpe(T, 1.14, .5, .8)(k, -1, (-.06, -.085, .02), H)
    arms(k, R, L, w=1.07)
def g67(k):
    """Wache der Aliʻi: Federhelm mit hohem Kamm"""
    federhelm(k, HC67, HA67, T, GELB, 1.1)
SPAET = copy.copy(V67); SPAET.rumpf = {**V67.rumpf, 'sword_1': lambda k: jacke(k, T, 1.04, TA, MES, GELB)}; SPAET.arm = {**V67.arm, 'sword_1': SO(T, GELB, 1.04, HC67)}; SPAET.bein = {**V67.bein, 'sword_1': bf(HC67, GELB)}
ALL = {n: U(sparsam(WERFER.get(r) or (SPAEHER if r == 'scout' else figur(V67, r)), [G67])) for r in ROLLEN if r.replace('_1', '') not in ('rider', 'knight', 'drag') for n in [f"u_{r.replace('_1', '')}_f67{'_1' if r.endswith('_1') else ''}"]} | {'u_f67': U(sparsam(u_f67, [G67]))} | {n: f for n, f in spaete(SPAET, g67, EIS, 0xf6f4ee, G67).items() if 'cuir' not in n}
