# Eigene Truppen und Spezialeinheiten von Volk 46 Waldgeister, Gruppe v46, nach dem Muster von eigen_vietnamesen.py: xbow Kastanienschütze · musk Hohlstammschütze · guard Wächter des Hains (Hirschkäferhelm) ·
# skirm Moosläufer · gren Zapfenwerfer · cuir Geweihreiter · u_sp46a Wurzelwicht (klein, Krallen aus Wurzeln) · u_sp46b Irrlicht (schwebt, ohne Beine).
# Zubehör: p_irrlicht (Lichtfunke), p_wurzel (Wurzelschlinge um einen Festgehaltenen), p_schoessling (Keimling auf wachsenden Baustellen).
from volk_waldgeister import *
import volk_waldgeister as W
ALL = {}
def n46(einheit, rolle, von=None, **feld): ALL[f'u_{einheit}_v46'] = U(sparsam(figur(Neu(V46, von, **feld), rolle), [W.G46, globals()]))
def kastanienhelm(k):
    """Blanke Kastanie auf dem Kopf, die aufgeplatzte Schale liegt als Stachelkragen darum"""
    kopf46(k, RI); lat(k, [(.108, .55), (.118, .6), (.095, .66), (.045, .69), (0, .695)], [KAST, tint(KAST, 1.25), KAST, KAST], 8, (0, 0, -.006), jit=.04); k.ball(0xe0c49a, (0, .682, -.03), (.055, .02, .05), 0, 0, (0, 0, 0)); zacken(k, 0x8fae3c, .1, .59, .165, .55, .04, 8, 1.)
n46('xbow', 'xbow', None, kopf=kastanienhelm, rumpf=lambda k: wesen(k, T, KAST, RI2, 1.03, T), arm=arm46(RI2, RI2, .98, laub=LB3, band=T), bein=lambda k: wurzelbein(k, RI2), armbrust=lambda k, H: schleuder46(k, H), ruecken=NIX)
def baumstumpf(k): kopf46(k, RI, bart=MO); W.hohlstamm(k, .555, .108, .2, RI2, T, MO2); [k.ball(T, (x, y, z), (.045, .024, .045), 0, 0, (0, 0, 0), m='t') for x, y, z in ((-.105, .64, .03), (.02, .67, .115))]; ast(k, [(.09, .66, 0), (.16, .7, -.01), (.17, .79, -.02)], [.02, .015, .006], RI2); blatt(k, LB2, (.17, .77, -.02), (.5, .8, .2), .1, .035)
n46('musk', 'musk', None, kopf=baumstumpf, rumpf=lambda k: wesen(k, T, RI3, RI, 1.05, T, None, LB2, True, T), arm=arm46(RI, RI, 1., laub=None, band=T), gewehr=dict(L=.84, r=.034, art='hohl', c=RI2), ruecken=lambda k: blattumhang(k, MO, .27, .11))
def kaeferhelm(k):
    """Hirschkäfer: glänzender Panzerhelm mit zwei großen Zangen"""
    kopf46(k, RI2, HARZ); lat(k, [(.112, .545), (.12, .585), (.1, .64), (.05, .675), (0, .68)], [T, 0x5a2a1c, 0x7a3a24, 0x5a2a1c], 8, (0, 0, -.006), jit=.03); [ast(k, [(s * .045, .62, .08), (s * .13, .7, .14), (s * .12, .82, .16), (s * .03, .89, .15)], [.03, .026, .018, 0], 0x7a3a24, 5) for s in (1, -1)]; [stange(k, 0x7a3a24, (s * .12, .77, .155), (s * .05, .78, .155), .016, 4, 0) for s in (1, -1)]
n46('guard', 'musk', {'*': 'sword_1', 'rumpf': 'sword_1'}, kopf=kaeferhelm, rumpf=lambda k: (wesen(k, T, 0x5a2a1c, RI2, 1.06), borke(k, 0x7a3a24, 1.08, HARZ), rindenschulter(k, 0x7a3a24, 1.05, DORN)), arm=arm46(RI2, RI2, 1.04, laub=None, band=T), bein=lambda k: wurzelbein(k, RI2, T, 1.05), gewehr=dict(L=.74, r=.026, art='hohl', c=RI3, bay=True), ruecken=lambda k: [two(k, [(s * .012, .42, -.095), (s * .13, .4, -.075), (s * .145, .2, -.13), (s * .05, .06, -.19), (s * .012, .1, -.19)], [(0, 1, 2, 3, 4)], T, 't') for s in (1, -1)])
def farnmatte(k): [blatt(k, (FARN, MO2, T, MO)[i % 4], (x, y, -.075), (x * 2.5, -1, -.45), l, .05, (0, .4, -1)) for i, (x, y, l) in enumerate(((-.07, .43, .3), (.0, .44, .34), (.07, .43, .3), (-.1, .36, .26), (.1, .36, .26), (.035, .36, .3), (-.035, .36, .3)))]
def pfadkopf(k): kopf46(k, MO, GRUEN, nase=RI2); W.blattschopf(k, (FARN, MO2, T), 9, .2, .59, .35, .03, .042); zacken(k, T, .07, .45, .13, .37, .035, 8)
n46('skirm', 'skirm', None, kopf=pfadkopf, rumpf=lambda k: wesen(k, MO2, FARN, MO, .93, None, None, T), arm=arm46(MO, RI2, .86, laub=FARN, band=T), bein=lambda k: wurzelbein(k, MO, None, .95), gewehr=dict(L=.92, r=.0135, art='rohr'), ruecken=farnmatte)
def tannenhut(k):
    """Kleine Tanne als Hut, Spitze und Behang in Spielerfarbe"""
    kopf46(k, RI2, bart=FARN); [zacken(k, c, r * .35, y + .1, r, y, .035, 8, 1., j * PI / 8) for j, (y, r, c) in enumerate(((.55, .165, FARN), (.63, .13, LB), (.71, .095, FARN)))]; k.cone(T, (0, .79, 0), .035, .13, 5, m='t'); [perle(k, T, (math.sin(a) * r, y, math.cos(a) * r), .022, 't') for a, r, y in ((.4, .15, .565), (2.4, .15, .565), (4.3, .15, .565), (1.3, .115, .65), (3.5, .115, .65), (5.6, .115, .65))]
n46('gren', 'gren', None, kopf=tannenhut, rumpf=lambda k: (wesen(k, T, FARN, RI2, 1.06, FARN), [zapfchen(k, (x, .19, .13), 1.1) for x in (-.055, .055)]), arm=arm46(RI2, RI2, 1.04, laub=FARN, band=T), bein=lambda k: wurzelbein(k, RI2, None, 1.06), bombe=lambda k, H: zapfenbombe(k, H, .064), ruecken=lambda k: zapfchen(k, (0, .27, -.14), 2.))
n46('cuir', 'knight', {'*': 'knight'}, kopf=lambda k: (kopf46(k, RI2, HARZ, w=1.03), geweih(k, .585, -.01, .05, 1.15, KERN, T, 3), zacken(k, T, .085, .6, .13, .53, .035, 8, 1.)), rumpf=lambda k: (wesen(k, T, None, RI2, 1.06), borke(k, RI3, 1.1, HARZ), rindenschulter(k, RI3, 1.08, DORN)), arm=arm46(RI2, RI2, 1.06, laub=None, band=T), schild=NIX, lanze=lambda k, H: astlanze(k, H, 1.2), ruecken=NIX, ross=lambda k: hirsch(k, 'gross', 0x7a3e1c, 0xe8d0a4, sattel='lang', blumen=False))
# ---------- Spezialeinheiten ----------
def klein(f, s):
    """Figur f maßstäblich verkleinert, Drehpunkte wandern mit"""
    def g(k):
        f(k)
        for V, *_ in k.L.values(): V[:] = [tuple(x * s for x in p) for p in V]
        for q in k.parts.values(): q['p'] = [round(x * s, 4) for x in q['p']]
    return g
def krallen(k, s, E, H):
    h = V3(H); [ast(k, [tuple(h + V3((x * .3, 0, 0))), tuple(h + V3((x, .025, .07))), tuple(h + V3((x * 1.1, -.03, .16)))], [.02, .017, 0], RI2) for x in (-.05, 0, .05)]; blatt(k, T, (s * .02, .03, 0), (s, .1, -.2), .15, .06); e = V3(E); stange(k, RI2, E, tuple(e + V3((s * .09, .03, -.04))), .022, 4, 0)
def wichtkopf(k):
    """Großer Knollenkopf mit langer Nase und wildem Blätterschopf"""
    lat(k, [(.06, .395), (.115, .44), (.125, .52), (.095, .59), (.05, .62)], [RI2, RI, RI3, RI], 8, ph=PI / 8, s=(1, 1, .9), jit=.1); z = .108
    for s in (1, -1): k.ball(MUND, (s * .05, .525, z - .018), (.036, .034, .02), 0, 0, (0, 0, 0)); k.ball(GRUEN, (s * .05, .525, z - .004), (.022, .024, .014), 0, 0, (0, 0, 0), m='g'); blatt(k, LB2, (s * .11, .52, -.01), (s, .3, -.25), .15, .045, (0, 0, 1))
    schlauch(k, RI2, [(0, .49, z - .02), (.01, .47, z + .06), (.03, .49, z + .12)], [.03, .022, .006], 5, ende=True); k.add([(-.05, .447, z - .012), (.05, .44, z - .012), (.06, .463, z - .012), (-.055, .468, z - .012)], [(0, 1, 2, 3)], MUND, jit=0); [k.add([(x - .008, .463, z - .008), (x + .008, .463, z - .008), (x, .446, z - .004)], [(0, 2, 1)], DORN, jit=0) for x in (-.03, .025)]
    blattschopf(k, (T, LB2, T, LB3), 10, .2, .6, .75, .045, .055); blatt(k, T, (0, .6, 0), (.1, 1, .1), .22, .06, (0, 0, 1))
def wichtleib(k): lat(k, [(.07, .19), (.125, .25), (.115, .34), (.06, .43)], [RI2, RI, RI3], 7, ph=PI / 7, s=(1, 1, .9), jit=.12, cap=False); zacken(k, T, .1, .26, .165, .1, .06, 7); zacken(k, LB, .09, .25, .14, .06, .05, 7, .84, PI / 7); liane(k, LB2, .25, 1.12); k.ball(MO, (0, .39, -.07), (.1, .06, .07), 0, .1, (0, 0, 0)); [k.ball(PILZ, (x, .45, -.09), (.03, .02, .03), 0, 0, (0, 0, 0)) for x in (-.04, .04)]
ALL['u_sp46a_v46'] = U(klein(sparsam(figur(Neu(V46, {'*': 'sword'}, kopf=wichtkopf, rumpf=wichtleib, arm=a_(RI, None, 1.05, krallen, RI), klinge=NIX, schild=NIX, ruecken=NIX, bein=lambda k: wurzelbein(k, RI2, MO, 1.35)), 'sword'), [W.G46, globals()]), .75))
def irrlicht(k):
    """Schwebende Lichtkugel in einem Kelch aus Blättern; zwei Lichtschweife als Arme, unten ausklingende Funken"""
    y = .65; k.ball(0xfff2b8, (0, y, 0), .125, 1, 0, (0, 0, 0), m='g', jit=.02); [k.ball(MUND, (s * .042, y + .02, .114), (.014, .024, .01), 0, 0, (0, 0, 0)) for s in (1, -1)]
    def kranz(n, r0, y0, r1, y1, r2, y2, w, c, ph=0.):
        V = []; [V.extend([(math.sin(a) * r0, y + y0, math.cos(a) * r0), (math.sin(a - w) * r1, y + y1, math.cos(a - w) * r1), (math.sin(a) * r2, y + y2, math.cos(a) * r2), (math.sin(a + w) * r1, y + y1, math.cos(a + w) * r1), (math.sin(a) * r1 * .96, y + y1 - .025, math.cos(a) * r1 * .96)]) for a in [ph + i / n * TAU for i in range(n)]]; two(k, V, [q for i in range(n) for j in [i * 5] for q in ((j, j + 1, j + 4), (j + 1, j + 2, j + 4), (j + 2, j + 3, j + 4), (j + 3, j, j + 4))], c, mt(c))
    kranz(7, .05, -.17, .17, -.09, .3, .03, .4, T); kranz(7, .04, -.15, .14, -.13, .24, -.13, .38, LB2, PI / 7); kranz(5, .03, .12, .09, .17, .17, .27, .5, T, .3)
    lat(k, [(.0, -.21), (.055, -.17), (.05, -.13)], LB, 6, (0, y, 0)); [k.ball(GLIM, (x, yy, z), q, 0, 0, (0, 0, 0), m='g') for x, yy, z, q in ((.0, .415, .0, .024), (.035, .375, .02, .016), (-.03, .37, -.02, .017))]; [ast(k, [(math.sin(a) * .03, .47, math.cos(a) * .03), (math.sin(a + .5) * .07, .42, math.cos(a + .5) * .07), (math.sin(a + 1) * .04, .355, math.cos(a + 1) * .04)], [.014, .01, 0], LB2) for a in (0, 2.1, 4.2)]
    for n_, s in (('armR', 1), ('armL', -1)):
        with k.part(n_, (s * .14, y, .03)): schlauch(k, [GLIM, GLIM, 0xfff2b8], [(0, 0, 0), (s * .07, -.05, .03), (s * .1, -.12, .08), (s * .07, -.16, .17)], [.03, .026, .018, 0], 5, 'g'); blatt(k, T, (s * .05, -.03, .02), (s, .25, -.1), .13, .045); k.ball(0xfff2b8, (s * .07, -.16, .18), .022, 0, m='g')
ALL['u_sp46b_v46'] = U(irrlicht)
# ====================================================================== Zubehör
def p_irrlicht(k):
    """Lichtfunke, Schweif nach −z, Länge .3"""
    k.ao = .1; k.aos = .1; k.ball(0xfff2b8, (0, 0, .09), .05, 1, 0, (0, 0, 0), m='g'); [stange(k, c, (0, 0, .075), (x, y, z), q, 5, 0, m='g') for x, y, z, q, c in ((0, 0, -.16, .042, GLIM), (.03, .02, -.09, .025, GRUEN), (-.03, -.015, -.07, .025, GRUEN))]
def p_wurzel(k):
    """Wurzelschlinge: verdrehter Ring um die Beine, sechs Wurzeln greifen nach innen"""
    k.ao = .3; k.aos = .35; n = 12
    for h, o, r, c in ((.05, 0, .045, RI), (.13, PI / 6, .034, RI2)): P = [(math.sin(i / n * TAU + o) * (.34 - .03 * (h > .1)), h + .025 * math.sin(i * 1.57), math.cos(i / n * TAU + o) * (.34 - .03 * (h > .1))) for i in range(n + 1)]; schlauch(k, [c, tint(c, 1.2)] * (n // 2), P, [r] * (n + 1), 5)
    for i in range(6): a = i / 6 * TAU + .3; h = (.4, .3, .36)[i % 3]; f = lambda t, q, y: (math.sin(a + t) * q, y, math.cos(a + t) * q); schlauch(k, [RI, RI3, RI], [f(-.25, .44, -.02), f(-.05, .4, h * .45), f(.2, .29, h * .85), f(.5, .2, h)], [.05, .042, .03, 0], 5); blatt(k, (LB2, LB3)[i % 2], f(.1, .34, h * .7), (math.sin(a), .5, math.cos(a)), .12, .042)
def p_schoessling(k):
    """Keimling mit zwei Blättern auf einem Erdhügel"""
    k.ao = .3; k.aos = .3; lat(k, [(.2, -.01), (.15, .035), (.07, .07), (0, .078)], [0x7a5634, 0x8a6440, 0x6e4c2c], 9, jit=.12); ast(k, [(0, .06, 0), (.012, .15, .005), (-.004, .24, 0)], [.017, .014, .011], LB2, 5)
    for s in (1, -1): p = lambda x, y, z: (s * x - .004, y, z); two(k, [p(0, .235, 0), p(.07, .3, .055), p(.17, .33, 0), p(.07, .3, -.055), p(.08, .272, 0)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], (LB2, LB3)[s > 0])
    k.cone(LB3, (-.004, .235, 0), .016, .06, 4); [k.ball(0x6e4c2c, (x, .02, z), .03, 0, .2) for x, z in ((.17, .08), (-.15, .1), (.02, -.19))]
ALL |= {'p_irrlicht': p_irrlicht, 'p_wurzel': p_wurzel, 'p_schoessling': p_schoessling}
