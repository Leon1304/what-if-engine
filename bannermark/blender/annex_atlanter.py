# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 48 Atlanter (Gruppe l48), Mechanik in neuvolk.anbau: Säulenlaternen mit Leuchtperle in der offenen Muschel, kleine Perlmuttpavillons,
# Lichterketten aus Perlen zwischen Korallenpfosten, Schlote wie gewundene Turmschnecken, Pumpenhäuser mit Bullaugen und Glasdach, freistehende Wassertanks in Bronzereifen. Uhren entfallen (runde Wände).
from annex import *
import annex as AN, annex_imm as AI
import atlanter as P
from neuvolk import anbau
from imm import mt
from annex_schweiz import ohne_uhr
def licht48(k, p, s=1.):
    """Laterne: Muschelkalksäule mit Farbband, oben Bronzeschale, Fächermuschel und Leuchtperle"""
    with k.at(p, 0, s):
        P.lat(k, [(.13, 0), (.12, .07), (.055, .11), (.05, .3), (.062, .32), (.062, .42), (.045, .44), (.042, .62), (.12, .7), (.125, .74)], [P.KALK3, P.KALK2, P.KALK, P.KALK2, T, P.KALK2, P.KALK, P.MESS, P.MESS], 7, cap=P.KALK2, m=None)
        P.muschel(k, (0, .72, -.05), .24, 4, 1.4, (T, P.PERL), rx=-.2, tief=.3, ohren=False); k.ball(P.KRI2, (0, .83, .02), .092, 1, 0, (0, 0, 0), m='g')
def esse48(k, p, h, r=.16, rauch=True, n=9):
    """Schlot wie eine Turmschnecke: ein Wulst läuft um den Schaft, Farbband, Bronzekranz"""
    with k.at(p):
        a = lambda y: r * (1.12 - .32 * y); P.lat(k, [(r * 1.75, 0), (r * 1.7, h * .04), (r * 1.25, h * .08), (a(.12), h * .14), (a(.5), h * .5), (a(.5) * 1.12, h * .52), (a(.58) * 1.12, h * .6), (a(.6), h * .62), (a(.9), h * .9), (a(.9) * 1.22, h * .95), (a(.9) * 1.22, h), (a(.9), h)], [P.KALK3, P.KALK2, P.KALK3, P.KALK, T, T, T, P.KALK, P.MESS, P.MESS, P.MESS2], 9, cap=0x17120f, m=None)
        w = 14; P.schlauch(k, P.KOR2, [P.P2(i * 1.05, a(.15 + .33 * i / w) * 1.02, h * (.14 + .35 * i / w)) for i in range(w + 1)], [r * .24] * (w + 1), 3); rauch and k.mark('smoke', (0, h + .06, 0))
def werk48(k, w, d, h):
    """Pumpenhaus: Muschelkalk mit runden Ecken, Farbband, Bullaugen ringsum, Glasdach"""
    e = min(w, d) * .22; Q = [(w / 2, d / 2 - e), (w / 2 - e, d / 2), (-w / 2 + e, d / 2), (-w / 2, d / 2 - e), (-w / 2, -d / 2 + e), (-w / 2 + e, -d / 2), (w / 2 - e, -d / 2), (w / 2, -d / 2 + e)]; R = lambda f, y: [(x * f, y, z * f) for x, z in Q]
    for f0, y0, f1, y1, c in ((1.08, 0, 1.08, .1, P.KALK3), (1.08, .1, 1., .14, P.KALK2), (1., .14, 1., h * .78, P.KALK), (1.04, h * .78, 1.04, h * .92, T), (1.04, h * .92, 1.07, h, P.KALK2)): k.add(R(f0, y0) + R(f1, y1), [(i, 8 + i, 8 + (i + 1) % 8, (i + 1) % 8) for i in range(8)], c, mt(c), jit=.03)
    k.add(R(1.07, h), [tuple(range(8))[::-1]], P.KALK2)
    for ry, L, o in ((0, w, d / 2), (PI, w, d / 2), (PI / 2, d, w / 2), (-PI / 2, d, w / 2)):
        n = 2 if L > .8 else 1
        with k.at((0, 0, 0), ry): [(P.rng(k, P.MESS, (x, h * .46, o - .04), min(.14, h * .22), .08, 8), P.disc(k, P.FEN, (x, h * .46, o + .042), min(.11, h * .17), 8, 'g')) for x in [(-L / 2 + L * (i + .5) / n) for i in range(n)]]
    glasdach(k, (0, h, 0), w + .08, d + .06, .28, max(3, round(w / .3)), 0, P.MESS)
def turm48(k, p):
    """Perlmuttpavillon als kleiner Eckturm"""
    with k.at((p[0], 0, p[2])): P.trommel(k, .24, 1.15, n=10); [P.fenster(k, a, .72, .25, .06) for a in (0, 1.6, -1.6, PI)]; P.lat(k, [(.25, 1.12), (.33, 1.2), (.33, 1.26)], [P.KALK2, P.MESS], 10, cap=P.KALK); [P.stange(k, P.KALK, P.P2(a, .22, 1.24), P.P2(a, .22, 1.56), .03, 5) for a in (.8, 2.35, 3.95, 5.5)]; k.ball(P.KRI2, (0, 1.4, 0), .1, 1, m='g'); P.perlkuppel(k, .3, 1.58, .32, 10)
def tank48f(k, p, s=1.):
    """Freistehender Wassertank: Glaszylinder in Bronzereifen auf Kalksockel, Muscheldeckel, Hahn"""
    with k.at((p[0], 0, p[1]), 0, s):
        P.lat(k, [(.27, 0), (.27, .12), (.22, .15)], [P.KALK3, P.KALK2], 10, cap=P.KALK2); P.lat(k, [(.2, .14), (.215, .2), (.215, .24), (.2, .26), (.205, .5), (.225, .51), (.225, .6), (.205, .61), (.2, .82), (.23, .84), (.23, .9)], [P.MESS, P.MESS, P.MESS2, P.WASS, P.MESS, T, P.MESS, P.WASS2, P.MESS, P.MESS], 10, cap=False, m=None); P.napf(k, .25, .9, .2, n=6, spitze=False); P.perle_auf(k, 1.09, .035)
        P.schlauch(k, P.MESS, [(0, .32, .18), (0, .32, .29), (0, .24, .31)], [.022, .022, .026], 5, ende=True); P.disc(k, P.PERL, (0, .7, .213), .05, 8)
def kette(k, B):
    """Lichterkette aus Perlen zwischen zwei Korallenpfosten"""
    w = B.w; Q = [(s * w * .5, w * .9) for s in (1, -1)]
    if not all(AN.frei(B, *q, .08) for q in Q): return
    [(P.lat(k, [(.075, 0), (.05, .06)], P.KALK2, 6, (q[0], 0, q[1])), P.stange(k, P.KOR, (q[0], .04, q[1]), (q[0], 1.12, q[1]), .032, 5, .75), P.stange(k, P.KOR, (q[0], .7, q[1]), (q[0] * 1.2, .95, q[1]), .02, 4, .7, ende=True), P.muschel(k, (q[0], 1.1, q[1]), .13, 3, 1.35, (T, P.PERL, T), tief=.25, ohren=False)) for q in Q]
    f = lambda t: (Q[0][0] * (1 - 2 * t), 1.12 - .62 * t * (1 - t), Q[0][1]); P.schlauch(k, P.TIEF, [f(i / 6) for i in range(7)], [.011] * 7, 3); [k.ball(c, tuple(P.V3(f(t)) - P.V3((0, .05, 0))), .045, 0, 0, (0, 0, 0), m=mt(c) if c == T else 'g') for t, c in ((.14, T), (.32, P.KRI2), (.5, T), (.68, P.KRI2), (.86, T))]
OHNE = ('hall_2_48',) + tuple(f'fhome_48_{l}{v}' for l in (0, 1, 2) for v in ('', '_b', '_c')) + tuple(f'n48_{n}' for n, _ in AN.SMALL)
ORT = []
ALL = anbau(48, P, dict(w=P.KALK, z=P.MESS, d=(P.PERL, P.PERL2), s=P.KALK2, m=P.TIEF), turm48, dict(turm=(2.72, -1.42), licht=[(1.06, 2.8), (.5, 2.8)], wimpel=(1.95, 2.72), schlot=(1.86, -2.68), werk=(2.56, -.72, .62, .62), tank=(.74, -2.6)), licht48, lambda k, p, *a: esse48(k, ORT[-1] if ORT else p, *a), werk48, k4h=kette, ohne_dach=OHNE)
def setze(n, schlot=None, tank=None):
    """Schlot und Wassertank auf freie Plätze am Boden, Rohre und Aufsätze ins Leere entfallen"""
    f = ALL['l5_' + n]
    def g(k):
        alt = [(m, q, getattr(m, q)) for m in (AN, AI) for q in ('tank', 'rohr', 'schwung', 'spitze', 'lampe', 'uhr_mast', 'mastdraht') if hasattr(m, q)]; [setattr(m, q, lambda *a, **w: None) for m, q, _ in alt]; schlot and ORT.append((schlot[0], 0, schlot[1]))
        try: f(k)
        finally: [setattr(m, q, v) for m, q, v in alt]; schlot and ORT.pop()
        tank and tank48f(k, tank, .8 if n[0] == 'f' else 1.05)
    ALL['l5_' + n] = ohne_uhr(g)
def schlicht(n):
    """Kaiserzeit: Kuppeln und Schneckendächer tragen schon Perle oder Kristall, keine weitere Spitze"""
    f = ALL['l4_' + n]
    def g(k):
        alt = AN.spitze; AN.spitze = lambda *a, **w: None
        try: f(k)
        finally: AN.spitze = alt
        n[4:] in ('range_1', 'stable_1', 'temple_1', 'know_0', 'siege_0', 'arms_0') and kette(k, AN.bau(n))
    ALL['l4_' + n] = g
def turm4(k): [licht48(k, (x, 0, z), .9) for x, z in ((.55, 1.2), (-.55, 1.2))]; q = [(s * 1.2, 0, 1.05) for s in (1, -1)]; [(P.stange(k, P.KOR, p, (p[0], 1.2, p[2]), .035, 5, .8), P.muschel(k, (p[0], 1.18, p[2]), .15, 3, 1.35, (T, P.PERL, T), tief=.25)) for p in q]; wimpel(k, (-1.2, 1.15, 1.05), (1.2, 1.15, 1.05), 9, .16)
def turm5(k): esse48(k, (-.7, 0, -1.1), 2.9, .15); tank48f(k, (1.04, -.9), .9)
for l in (0, 1, 2):
    for v in ('', '_b', '_c'):
        n = f'fhome_48_{l}{v}'; s = 1 if n[9:] in ('0', '2', '2_b', '2_c') else -1; schlicht(n); setze(n, (s * .72, -1.17), (1.08, -.52) if n[9:] == '1' else (-s * .74, -1.15))
for q, a, b in (('barracks_1', (-1.7, -1.75), (1.7, -1.72)), ('market_1', (-1.45, -1.95), (1.4, -1.85)), ('range_1', (-.1, -1.95), (-1.85, -1.75)), ('stable_1', (-1.42, -1.95), (-.72, -1.88)), ('temple_1', (-1.55, -1.95), (1.5, -1.98)), ('know_0', (-1.4, -1.9), (1.4, -1.82)), ('castle_0', (1.68, -.7), (-1.68, -.7)), ('siege_0', (1.25, -1.92), (.25, -1.92)), ('arms_0', (-1.85, -1.75), (.42, -1.86))): schlicht('n48_' + q); setze('n48_' + q, a, b)
for q in ('tower_0', 'tower_1'): ALL['l4_n48_' + q] = turm4; ALL['l5_n48_' + q] = turm5
schlicht('hall_2_48'); setze('hall_2_48', None, (.74, -2.6))
