# Schiffe von Volk 64 Seldschuken (Gruppe m64) aus dem Baukasten schiffe.py: die Emirsgaleere aus der roten Werft von Alanya, krapprot gestrichener schlanker Rumpf mit türkisem Kachelband, Bogen-und-Pfeil-Wappen, Riemen, ein Dreieckssegel mit
# Sternstreifen, auf dem Heck ein offener achteckiger Pavillon mit spitzem Kegeldach (u_war_v64); dazu Küstenboot und großer Küstensegler: völlige rote Rümpfe mit einem Segel, offenem Laderaum voller Ballen und Fayencekrüge (u_cog_v64, u_troop_v64).
from schiffe import *
import seldschuken as P
from seldschuken import HS, HS4, TK, TK2, TK3, KO, WE, GO, HO, HO2, HOH, DU, KR, HAUT, HAUT2, HAUT3, bx, fl, mt
RO, RO2, RO3 = 0xb0392c, 0x8c2a22, 0x641e1a
planken = lambda j, i: (T, 't') if j == 0 else (mix(RO, RO2, (j * .45 + i * .17) % 1), 'v') if j < 3 else (mix(RO3, 0x4a2a20, (i * .37) % 1), 'v')
def flach(k, O, r, c, c2=None):
    """Achtstrahliger Stern; O(a, b) = Punkt auf der Fläche, Maß r"""
    q = .7071 * r; m = mt(c); k.add([O(-r, 0, 0), O(0, -r, 0), O(r, 0, 0), O(0, r, 0)], [(0, 1, 2, 3)], c, m, jit=0); k.add([O(-q, -q, .004), O(q, -q, .004), O(q, q, .004), O(-q, q, .004)], [(0, 1, 2, 3)], c, m, jit=0); c2 and k.add([O(-r * .45, 0, .008), O(0, -r * .45, .008), O(r * .45, 0, .008), O(0, r * .45, .008)], [(0, 1, 2, 3)], c2, mt(c2), jit=0)
def sternreihe(k, h, U, y, r=.065, o=.02):
    """Sterne und Rauten auf dem Farbgang, beide Seiten"""
    for s in (1, -1):
        for i, u in enumerate(U):
            yy = h.top(u) - y; O = lambda a, b, d: h.q(u - s * a / h.L, yy + b, o + d, s)
            if i % 2 == 0: flach(k, O, r, WE)
            else: k.add([O(-r * .7, 0, 0), O(0, -r * .8, 0), O(r * .7, 0, 0), O(0, r * .8, 0)], [(0, 1, 2, 3)], TK3, 'v', jit=0)
def segelsterne(k, f, I, J, r=.12, c=T, c2=None):
    """Sterne auf beiden Seiten des Dreieckssegels, je Feld (i, j) einer in der Mitte"""
    for i in I:
        for j in J:
            q = [Vector(f(i + a, j + b)) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))]; M = sum(q, Vector()) / 4; n = (q[2] - q[0]).cross(q[3] - q[1]).normalized(); v = (Vector((0, 1, 0)) - n * n.y).normalized(); u = v.cross(n)
            d = max(abs((p - M).dot(n)) for p in q) + .012
            for e in (1, -1): flach(k, lambda a, b, z: tuple(M + u * a * e + v * b + n * e * (d + z)), r, c, c2)
def ruderer(k, p, c=T, haut=HAUT, s=1., art=0):
    """Sitzender Ruderer, nur Oberkörper: Pelzmütze, Filzhut oder Tuch"""
    with k.at(p, 0, s): lat(k, [(.088, 0), (.092, .05), (.096, .11), (.072, .23), (.03, .26)], [KR if c != KR else WE, c, c, c], 6, cap=False, m='t' if c is T else 'v'); k.ball(haut, (0, .315, .005), .058, 0); k.ball(0x2e2018, (0, .322, -.022), .056, 0); lat(k, *(([(.066, .335), (.08, .37), (.064, .41), (0, .425)], [0x5c3f2a, 0x6d4c34, T if c is not T else KR]) if art == 0 else ([(.068, .335), (.03, .45), (0, .47)], WE) if art == 1 else ([(.062, .335), (.078, .365), (.05, .405), (0, .415)], WE if c != WE else T)), 7, cap=False, **({'m': 'v'} if art < 2 or c != WE else {'m': 't'}))
def steuer(k, h, s=1., x=.3):
    a, b = Vector((-x * s, h.top(-1) + .02, h.z(-1, .2) + .55 * s)), Vector((-(x + .06) * s, -.18, h.z(-1, .2) + .28 * s)); k.rod(PINE, a, b, .023 * s, 5); r = (b - a).normalized(); e = Vector((0, .02, .07)) * s; two(k, [b - e, b + e, b + r * .24 * s + e * 1.3, b + r * .24 * s - e * 1.3], [(0, 1, 2, 3)], T, 't'); k.rod(PINE, a, a + Vector((.24, .05, .02)) * s, .016 * s, 4)
def pavillon(k, p, r=.36, h=.82, hd=.55):
    """Offener achteckiger Heckpavillon mit Kegeldach"""
    with k.at(p):
        for i in range(8):
            a = i * TAU / 8 + PI / 8; k.rod(GO if i % 2 else WE, (math.sin(a) * r * .92, 0, math.cos(a) * r * .92), (math.sin(a) * r * .92, h, math.cos(a) * r * .92), .016, 4)
            if i not in (3, 4, 7):
                with P.dreh(k, i * TAU / 8): d = r * .92 * math.cos(PI / 8); w = r * .92 * math.sin(PI / 8) - .012; two(k, [(-w, .04, d), (w, .04, d), (w, .19, d), (-w, .19, d)], [(0, 1, 2, 3)], T, 't')
        P.kegeldach(k, (0, h, 0), r * 1.16, hd, 8)
        for i in range(8):
            with P.dreh(k, i * TAU / 8): d = r * 1.16 * math.cos(PI / 8); w = r * 1.16 * math.sin(PI / 8); two(k, [(-w, h + .0, d), (w, h, d), (0, h - .1, d)], [(0, 1, 2)], (T, WE)[i % 2], mt((T, WE)[i % 2]))
def u_war_v64(k):
    h = rumpf(k, 4.15, .5, .44, .2, .36, -.3, (.26, .28), planken, deck=.25, n=13, e=2.9, rail=GO, ends=(RO2, RO2), full=.55, pb=4, strips=3)
    dais(k, h, (.5, .7, .93), .41, .25, (0xd2a86c, 0xb0854e), RO2); dais(k, h, (-.96, -.8, -.56), .62, .25, (0xd2a86c, 0xb0854e), RO2); [stem(k, h, q, GO, .042, .12, curl=.05) for q in (1, -1)]; sternreihe(k, h, [-.8 + .1 * i for i in range(17)], .072, .052)
    x, y, z = bug(h, 1); k.rod(RO2, (0, y - .16, z - .06), (0, y + .02, z + .58), .05, 6, .4); k.ball(GO, (0, y + .025, z + .6), .042, 0); k.rod(T, (0, y - .06, z + .28), (0, y - .02, z + .42), .046, 6, .85, m='t')
    for s in (1, -1): k.box(RO2, (s * .53, .38, -.05), (.1, .05, 2.3), b=0); k.box(TK, (s * .585, .38, -.05), (.012, .055, 2.3), b=0)
    pavillon(k, (0, .62, -1.55)); steuer(k, h, 1., .4)
    [k.box(HOH, (0, .35, z), (.8, .035, .1), b=0) for z in (-.36, -.04, .28)]
    for i, z in enumerate((-.36, -.04, .28)):
        for s in (1, -1): ruderer(k, (s * .23, .367, z), (T, WE, KO)[(i + (s < 0)) % 3], (HAUT, HAUT2, HAUT3)[(i + (s > 0)) % 3], .84, (i + 2 * (s > 0)) % 3)
    P.krug(k, (.24, .25, -.62), .9); P.ballen(k, (.2, .25, -.88), .6)
    riemen(k, .53, .27, 9, -1.12, .28, 0xd8b884, T, .7, -.18)
    def m(k): f = lateiner(k, 0, 2.05, 2.65, .32, .66, (T, T), 't', .5, WE, .044, HO2, 5); segelsterne(k, f, (1, 3), (0, 1, 2), .115, TK, WE); segelsterne(k, f, (2,), (1,), .15, WE); pennon(k, (0, 2.02, 0), .6, .17, 'swallow'); k.ball(GO, (0, 2.08, 0), .045, 0)
    mast_(k, m, .25, .12)
def segler(big):
    """Rundlicher Küstensegler; groß = Truppenschiff (Deck .5), sonst Lastboot (Deck .32)"""
    L, W, D = (5.3, 1.0, .5) if big else (3.9, .76, .32); H = 2.85 if big else 2.3; s = 1.32 if big else 1.
    def g(k):
        h = Hull(L, lambda u: W * (1 - .92 * max(0, u) ** 3) * (1 - .5 * max(0, -u) ** 4), lambda u: D + .24 + .34 * max(0, u) ** 3 + .3 * max(0, -u) ** 3, lambda u: -.36 + .28 * max(0, u) ** 3 + .12 * max(0, -u) ** 4, .6, (.42, .16)); shell(k, h, planken, 13 if big else 11, 4, D, .055, .02, strips=5, rail=HOH, ends=(RO2, RO2)); stem(k, h, 1, GO, .055, .16, curl=.1); sternreihe(k, h, [-.86 + 1.72 * i / 14 for i in range(15)] if big else [-.84 + 1.68 * i / 10 for i in range(11)], .1 if big else .08, .078 if big else .062)
        # Laderaum: gerahmte Luke mittschiffs, dahinter Ballen, Krüge, Teppichrollen; hinten Sonnensegel
        z0 = -.32 * s; w = W * 1.05; k.box(DU, (0, D + .005, z0), (w, .02, .8 * s), b=0); [k.box(HO2, (q * w / 2, D, z0), (.06, .1, .8 * s + .06), b=0) for q in (1, -1)]; [k.box(HO2, (0, D, z0 + e * .4 * s), (w, .1, .06), b=0) for e in (1, -1)]
        B = [(-.26, -.2, 0xe6d6b2), (.02, -.22, KR), (.27, -.18, KO), (-.25, .14, KR), (.26, .16, 0xe6d6b2)]; [P.ballen(k, (x * s, D + .02, z0 + z * s), (1.05 + .03 * (i % 3)) * s ** .5, c) for i, (x, z, c) in enumerate(B)]; P.ballen(k, (-.12 * s, D + .2 * s ** .5, z0 - .2 * s), .95 * s ** .5, 0xe6d6b2); [P.krug(k, (x * s, D + .02, z0 + z * s), 1.1, c) for x, z, c in ((-.04, .12, TK), (.08, .24, WE), (-.06, .3, KO))]
        zb = -L / 2 * .66
        with k.at((0, D, zb)):
            l, b, y = .82 * s, W * 1.12, .82; [k.rod(HO2, (q * b * .46, 0, e * l * .46), (q * b * .46, y, e * l * .46), .024, 5) for q in (1, -1) for e in (1, -1)]; P.tonne(k, b, l, y, .28 * s, WE, n=5)
        steuer(k, h, 1.15 if big else 1., W * .62 / (1.15 if big else 1.)); [k.rod(c, (x * s, D + .06, zb - .2 * s), (x * s, D + .06, zb + .22 * s), .055, 6, m=mt(c)) for x, c in ((.08, KR), (.2, T))]; k.cyl(ROPE, (0, D, L / 2 * .74), .1, .06, 8)
        def m(k): f = lateiner(k, 0, H * .86, 2.35 * s, .3 * s, .7, (T, T), 't', .82 if big else .72, WE, .048, HO2, 5); segelsterne(k, f, (1, 3), (0, 1, 2), .105 * s, TK, WE); segelsterne(k, f, (2,), (1,), .14 * s, WE); pennon(k, (0, H * .86 - .02, 0), .5 * s, .16 * s, 'swallow'); k.ball(GO, (0, H * .86 + .03, 0), .05, 0)
        with k.part('mast', (0, D, .34 * s)): m(k)
        Z = (-.7, -.1, .5, 1.1) if big else (-.5, .05, .6); [oars(k, q, (W, D + .28, 0), Z, (-.24, .1), (.66, -D - .22), .022, bl=.22, bw=.08) for q in (1, -1)]
    return g
ALL = {'u_war_v64': lift(u_war_v64), 'u_cog_v64': lift(segler(False)), 'u_troop_v64': lift(segler(True))}
