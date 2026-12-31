# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 41 Saporoger Kosaken (Gruppe l41), Mechanik in neuvolk.anbau: geschnitzte Laternenpfähle mit Strohhütchen,
# gekalkte Lehmschlote mit farbigen Bändern und Schindelhaube, Werkstätten mit Fachwerkgiebel, Achtecktürmchen mit Birnenkuppel.
from annex import *
import annex as AN, annex_imm as AI
import kosaken as P
from neuvolk import anbau
def licht41(k, p, s=1.):
    """Geschnitzter Pfahl, daran die Laterne unter einem Strohhütchen"""
    with k.at(p, 0, s):
        P.bx(k, P.HO2, (0, 0, 0), (.17, .06, .17)); P.lat(k, [(.045, .06), (.06, .16), (.035, .22), (.04, .5), (.06, .58)], [P.HO, P.HOH, P.HO, P.HOH], 6, cap=P.HOH); k.cyl(T, (0, .4, 0), .052, .05, 6, m='t')
        P.lat(k, [(.075, .6), (.095, .78)], GLOW, 6, cap=False, m='g'); [k.rod(P.HOD, (math.sin(a) * .078, .59, math.cos(a) * .078), (math.sin(a) * .1, .79, math.cos(a) * .1), .009, 3) for a in (0, TAU / 3, 2 * TAU / 3)]; P.lat(k, [(.05, .775), (.155, .765), (.09, .87), (0, .95)], [P.ST2, P.ST1, P.ST3], 8, cap=False)
def esse41(k, p, h, r=.16, rauch=True, n=9):
    """Schornstein als gekalkter, sich verjüngender Lehmturm mit farbigen Bändern und offener Schindelhaube"""
    p = PLATZ.get('esse') or p
    with k.at(p):
        P.bx(k, P.SOCK, (0, 0, 0), (r * 2.9, h * .06, r * 2.9)); P.bx(k, P.KALK2, (0, h * .06, 0), (r * 2.5, h * .2, r * 2.5)); P.bx(k, T, (0, h * .22, 0), (r * 2.56, h * .035, r * 2.56)); q = lambda t: r * (1.12 - .42 * t)
        P.lat(k, [(q(0), h * .26), (q(1), h * .93)], P.KALK, 8, ph=PI / 8, cap=False); [P.lat(k, [(q(t) + .012, h * (.26 + .67 * t)), (q(t + .06) + .012, h * (.26 + .67 * (t + .06)))], c, 8, ph=PI / 8, cap=False, m=P.mt(c)) for t, c in ((.2, P.SOCKB), (.5, T), (.8, P.SOCK))]
        P.lat(k, [(q(1), h * .93), (r * 1.05, h * .95), (r * 1.05, h * .985), (r * .62, h * .985)], [P.KALK2, P.SOCK, P.SOCK], 8, ph=PI / 8, cap=0x17120f); [k.rod(P.HOD, (math.sin(a) * r * .8, h * .98, math.cos(a) * r * .8), (math.sin(a) * r * .8, h * .98 + r * .8, math.cos(a) * r * .8), .018, 4) for a in (.785, 2.356, 3.927, 5.498)]; P.lat(k, [(r * .9, h * .98 + r * .78), (r * 1.25, h * .98 + r * .72), (0, h * .98 + r * 1.6)], [P.HOD, P.SDL], 8, ph=PI / 8, cap=False)
        rauch and k.mark('smoke', (0, h + r * 1.7, 0))
PLATZ = {}                                                             # fester Platz für den Schornstein, wenn die Ecke belegt ist
def werk41(k, w, d, h):
    """Werkstatt: gekalkte Wand mit Holzständern, leuchtende Fenster, Satteldach aus Schindeln mit Glasstreifen und Streifen in Spielerfarbe"""
    P.bx(k, P.SOCKB, (0, 0, 0), (w + .06, .1, d + .06)); P.bx(k, P.KALK, (0, .1, 0), (w, h - .1, d)); P.bx(k, P.HO2, (0, h - .06, 0), (w + .05, .07, d + .05), ohne=()); [P.bx(k, P.HO, (q * w / 2, .1, e * d / 2), (.075, h - .16, .075)) for q in (1, -1) for e in (1, -1)]; m = 2 if w > .7 else 1
    for x in ([-w * .24, w * .24] if m > 1 else [0]):
        with k.at((x, .24, d / 2)): b, hh = min(.24, w * .3), h - .24 - .14; P.qd(k, P.HOH, (0, -.03, .012), (b + .07, hh + .06)); P.qd(k, GLOW, (0, 0, .018), (b, hh), 'g'); P.qd(k, P.HOD, (0, 0, .023), (.018, hh)); P.qd(k, P.HOD, (0, hh * .5, .024), (b, .018))
    a, b, y, u = w / 2 + .07, d / 2 + .08, h, min(.42, w * .42); V = [(-a, y, b), (0, y + u, b), (a, y, b), (-a, y, -b), (0, y + u, -b), (a, y, -b)]; k.add(V, [(2, 5, 4, 1), (3, 0, 1, 4)], P.SDL, jit=.06); k.add(V, [(0, 2, 1), (5, 3, 4), (0, 3, 5, 2)], P.HO)
    for q in (1, -1):
        f = lambda t, z, o=.012: (q * (a * (1 - t) + o), y + u * t + o, z)
        for t0, t1, c, m_ in ((.32, .78, 0xa8d4e0, 'v'), (.04, .2, T, 't')): v = [f(t0, b * .86), f(t0, -b * .86), f(t1, -b * .86), f(t1, b * .86)]; k.add(v, [(0, 1, 2, 3) if q > 0 else (3, 2, 1, 0)], c, m_, jit=.02)
        [k.beam(P.HOH, f(.32, z, .014), f(.78, z, .014), .022, .022, 0) for z in (-b * .4, 0, b * .4)]
    k.rod(P.HOD, (0, y + u + .01, -b - .02), (0, y + u + .01, b + .02), .03, 5)
def turm41(k, p):
    """Achteckiges Holztürmchen auf gekalktem Sockel mit Birnenkuppel"""
    with k.at((p[0], 0, p[2])):
        P.lat(k, [(.4, 0), (.4, .12), (.36, .12), (.33, .95)], [P.SOCK, P.SOCK, P.KALK], 8, ph=PI / 8, cap=False); P.tuer(k, (0, 0, .345), .2, .42, 0, T, False); P.lat(k, [(.33, .95), (.42, .99), (.42, 1.05), (.35, 1.05), (.35, 1.42)], [P.HO2, P.HOH, P.HOH, P.HO], 8, ph=PI / 8, cap=False); [P.fen(k, (math.sin(a) * .326, 1.12, math.cos(a) * .326), .11, .2, a, None, False) for a in (0, PI / 2, PI, -PI / 2)]; P.lat(k, [(.35, 1.4), (.5, 1.38), (.33, 1.55)], [P.HOD, P.SDL], 8, ph=PI / 8, cap=False); P.birne(k, (0, 1.55, 0), .34, .92, T)
ALL = anbau(41, P, dict(w=P.KALK, z=P.HOH, d=(P.SDL, P.SDL2), s=P.STONE, m=P.HO2), turm41, dict(turm=(2.6, -2.72), licht=[(1.42, 2.72), (.5, 2.75)], wimpel=(1.58, 2.8), schlot=(1.34, -2.75), werk=(2.3, 2.15, .6, .55), tank=(0, -2.74)), licht41, esse41, werk41,
            ohne_dach=tuple(f'n41_{n}' for n in ('barracks_1', 'range_1', 'stable_1', 'market_1', 'temple_1', 'know_0', 'castle_0', 'siege_0', 'arms_0', 'tower_0', 'tower_1')))
def ohne(f, *was):
    """Bauten, an denen Uhr, Rohr oder Tank keinen sinnvollen Platz haben"""
    def g(k):
        alt = [(M, w, getattr(M, w)) for M in (AN, AI) for w in was]; [setattr(M, w, lambda *a, **v: None) for M, w, _ in alt]
        try: f(k)
        finally: [setattr(*a) for a in alt]
    return g
def tank_auf(f, p, q=1.):
    """Wassertank an festem Platz p, q = Größe"""
    def g(k):
        alt = AN.tank, AI.tank; AN.tank = AI.tank = lambda k, _, h, r, *a, **w: alt[0](k, p, h * q, r * q, *a, **w)
        try: f(k)
        finally: AN.tank, AI.tank = alt
    return g
def esse_auf(f, p):
    def g(k):
        PLATZ['esse'] = p
        try: f(k)
        finally: PLATZ.clear()
    return g
def mast41(k, p, h=1.5, s=1.):
    """Bogenlampe an geschnitztem Mast mit Strohhütchen"""
    x, y, z = p; k.rod(P.HO2, p, (x, y + h, z), .035, 5); P.lat(k, [(.08, h - .22), (.1, h - .02)], GLOW, 6, p, cap=False, m='g'); P.lat(k, [(.06, h - .03), (.17, h - .04), (0, h + .15)], [P.ST2, P.ST1], 8, p, cap=False)
def turm_l4(h, r, z):
    """Wachturm der Kaiserzeit: Laternen am Weg, Wimpelkette zwischen zwei Masten, Banner an der Vorderseite"""
    def g(k):
        k.ao = .9; k.aos = .6; [licht41(k, (q * 1.22, 0, 1.2), .95) for q in (1, -1)]; [(k.rod(P.HO2, (q * .85, 0, 1.26), (q * .85, 1.25, 1.26), .028, 5), k.ball(P.GELB, (q * .85, 1.28, 1.26), .045, 0)) for q in (1, -1)]; AN.wimpel(k, (-.85, 1.2, 1.26), (.85, 1.2, 1.26), 8, .16)
        [AN.hang(k, (q * r, h, z), .26, .46, emblem=GOLD) for q in (1, -1)]
    return g
def turm_l5(p, h):
    """Wachturm der Dampfzeit: Scheinwerfer auf eigenem Eisenmast"""
    def g(k):
        k.ao = .9; k.aos = .6; x, z = p
        with k.at((x, 0, z)):
            for a in range(4): b = (a + .5) * PI / 2; k.rod(AN.IRO, (math.sin(b) * .27, 0, math.cos(b) * .27), (math.sin(b) * .1, h, math.cos(b) * .1), .03, 4)
            for t in (.3, .6, .85): q = .27 - .17 * t; V = [(math.sin((a + .5) * PI / 2) * q, h * t, math.cos((a + .5) * PI / 2) * q) for a in range(4)]; [k.beam(AN.IRO, V[a], V[(a + 1) % 4], .025, .025, 0) for a in range(4)]
            k.cyl(AN.IRO, (0, h, 0), .2, .05, 8); P.lat(k, [(.13, h + .05), (.13, h + .3)], GLOW, 8, cap=False, m='g'); [k.rod(AN.IRO, (math.sin(a) * .15, h + .04, math.cos(a) * .15), (math.sin(a) * .15, h + .32, math.cos(a) * .15), .014, 3) for a in [i * TAU / 6 for i in range(6)]]; P.lat(k, [(.12, h + .3), (.23, h + .29), (0, h + .48)], [P.HOD, T], 8, cap=False); k.ball(P.GELB, (0, h + .5, 0), .035, 0)
    return g
def schwung_(k):
    with k.at((.72, 0, 1.12), 0, .74): AN.schwung(k, (0, 0, 0), .34, 0)
def arms_l5(k):
    """Säbelschmiede der Dampfzeit: Schornstein hinten rechts, Dampfmaschine frei an der linken Seite, Bogenlampe"""
    k.ao = .9; k.aos = .6; esse41(k, (.35, 0, -1.22), 2.9, .15, True); schwung_(k); mast41(k, (-1.25, 0, 1.2), 1.4)
ALL['l4_n41_tower_0'] = turm_l4(1.5, .3, .42); ALL['l4_n41_tower_1'] = turm_l4(1.42, .33, .43); ALL['l5_n41_tower_0'] = turm_l5((-.75, .35), 1.6); ALL['l5_n41_tower_1'] = turm_l5((-1.1, -1.05), 2.0); ALL['l5_n41_arms_0'] = arms_l5
for n in ('hall_2_41', 'fhome_41_0', 'fhome_41_0_c', 'fhome_41_1', 'fhome_41_1_b', 'fhome_41_1_c', 'fhome_41_2', 'fhome_41_2_c'): ALL['l4_' + n] = ohne(ALL['l4_' + n], 'spitze')
for n, was in dict(hall_2_41='uhr', fhome_41_0_c='rohr tank', fhome_41_1_b='rohr tank', fhome_41_1_c='rohr', n41_know_0='uhr rohr', n41_siege_0='uhr rohr tank', n41_barracks_1='tank rohr', n41_temple_1='rohr', fhome_41_2_b='tank', fhome_41_2_c='tank', n41_range_1='rohr', n41_market_1='uhr uhr_mast rohr', n41_stable_1='uhr uhr_mast rohr', n41_castle_0='uhr rohr tank').items(): ALL['l5_' + n] = ohne(ALL['l5_' + n], *was.split())
for n, q in dict(castle_0=(.28, 0, -1.86), barracks_1=(1.25, 0, -2.14), range_1=(.05, 0, -2.12), market_1=(.875, 0, -2.14), stable_1=(0, 0, -2.16), temple_1=(.62, 0, -2.0)).items(): ALL['l5_n41_' + n] = esse_auf(ALL['l5_n41_' + n], q)
