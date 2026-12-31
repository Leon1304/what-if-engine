# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 47 Schattenorden (Gruppe l47), Mechanik in neuvolk.anbau: violette Laternen an krummen Klingenarmen, schlanke Nadeltürmchen, Wimpel;
# in der Dampfzeit geböschte schwarze Schlote mit hellen Kanten, Farbband und Zackenkrone, geheime Werkhallen mit violetten Spitzfenstern und Glasdach.
from annex import *
import annex as AN, annex_imm as AI
import schattenorden as P
from neuvolk import anbau
from annex_schweiz import ohne_uhr
def licht47(k, p, s=1.):
    with k.at(p, 0, s):
        P.lat(k, [(.13, 0), (.1, .08), (.04, .12)], [P.ST2, P.KA], 6, cap=P.KA); P.schlauch(k, P.EI, [(0, .1, 0), (0, .72, 0), (.05, .9, 0), (.17, .93, 0)], [.03, .024, .02, .012], 5); k.cone(P.SI, (.03, .86, 0), .03, .2, 4, (0, 0, .35)); P.lat(k, [(.046, .34), (.046, .46)], T, 6, cap=False, m='t')
        P.lat(k, [(.035, .68), (.06, .82)], P.VG, 5, (.17, 0, 0), m='g', cap=False); P.lat(k, [(.012, .64), (.042, .685)], P.SI, 5, (.17, 0, 0), cap=False); P.lat(k, [(.08, .815), (.006, .93)], P.SF, 5, (.17, 0, 0), cap=False)
ORT = []                                                                # fester Platz des Schlots (setze)
def esse47(k, p, h, r=.16, rauch=True, n=9):
    """Schlot: geböschter Vierkant aus dunklem Stein, helle Kanten, Band in Spielerfarbe, Zackenkrone"""
    p = ORT[-1] if ORT else p
    with k.at(p):
        a, b = r * 1.35, r * .8; q = lambda y: a + (b - a) * y / h; P.stumpf(k, P.ST2, (0, 0, 0), r * 3.2, r * 3.2, r * 2.9, r * 2.9, h * .07); P.stumpf(k, P.ST, (0, h * .07, 0), 2 * a, 2 * a, 2 * b, 2 * b, h * .87); [k.beam(P.ST3, (x * a, h * .07, z * a), (x * b, h * .94, z * b), .05, .05, 0) for x in (1, -1) for z in (1, -1)]
        P.stumpf(k, T, (0, h * .6, 0), 2 * q(h * .55) + .045, 2 * q(h * .55) + .045, 2 * q(h * .65) + .045, 2 * q(h * .65) + .045, h * .1, m='t'); P.bx(k, P.KA, (0, h * .93, 0), (b * 2.7, h * .035, b * 2.7), ohne=()); P.bx(k, P.NA, (0, h * .966, 0), (b * 1.5, .012, b * 1.5)); [k.cone(P.ST3, (x * b * 1.05, h * .96, z * b * 1.05), .055, .17, 4, ph=PI / 4) for x in (1, -1) for z in (1, -1)]; rauch and k.mark('smoke', (0, h + .08, 0))
def werk47(k, w, d, h):
    """Geheime Werkhalle: Mauer mit hellen Kanten, violette Spitzfenster, Glasdach"""
    P.mauer(k, (0, 0, 0), w, h, d, P.ST, 6, b=.03); P.bx(k, T, (0, h - .15, 0), (w + .03, .07, d + .03), ohne=(0, 1))
    for ry, L, o in ((0, w, d / 2), (PI, w, d / 2), (PI / 2, d, w / 2), (-PI / 2, d, w / 2)):
        with k.at((0, 0, 0), ry): n = 2 if L > .6 else 1; [P.fen(k, (-L / 2 + L * (i + .5) / n, h * .28, o + .015), .12, h * .42) for i in range(n)]
    glasdach(k, (0, h, 0), w + .1, d + .1, .3, max(3, round(w / .3)), 0, P.BA)
def turm47(k, p): P.turm(k, (p[0], 0, p[2]), .42, 1.45, 1.15, 4, 0, .06, (.42,))
OHNE = tuple(f'n47_{n}' for n in ('temple_1', 'market_1', 'know_0', 'tower_1', 'tower_0', 'castle_0', 'barracks_1', 'arms_0', 'range_1', 'stable_1', 'siege_0'))
ALL = anbau(47, P, dict(w=P.ST, z=P.KA, d=(P.SF, P.SF2), s=P.ST2, m=P.EI), turm47, dict(turm=(2.55, 2.45), licht=[(1.75, 2.82), (.5, 2.82)], wimpel=(2.12, 2.84), schlot=(.88, -2.66), werk=(2.55, -1.25, .6, .8), tank=(-1.25, -1.0)), licht47, esse47, werk47, ohne_dach=OHNE)
def setze(n, schlot=None, tank=None, uhr=False):
    """Dampfzeit: Schlot und Wassertank auf freie Plätze. Der Tank steht mit allen vier Beinen auf dem Dach (steile Dächer: Beine länger), Rohre ins Leere entfallen; uhr = Zeitglocke behalten"""
    f = ALL[n]
    def g(k):
        B = AN.bau(n[3:]); alt = AN.tank, AN.rohr, AN.schwung, AN.lampe, AN.uhr_mast
        def tank_(k, p, h, r):
            x, y, z = tank or p; u = min(B.y(x + a * r * .85, z + b * r * .85) for a in (1, -1) for b in (1, -1)) - .04; o = max(B.y(x + a * r * .6, z + b * r * .6) for a in (1, 0, -1) for b in (1, 0, -1)); alt[0](k, (x, max(.04, u), z), max(h * .8, o - u + .16), r)
        AN.tank = tank_; AN.rohr = AN.uhr_mast = lambda *a, **w: None; AN.lampe = AN.rohr; AN.schwung = (lambda k, p, *a: tank_(k, p, .4, .28)); schlot and ORT.append(schlot)
        try: f(k)
        finally: AN.tank, AN.rohr, AN.schwung, AN.lampe, AN.uhr_mast = alt; schlot and ORT.pop()
    ALL[n] = g if uhr else ohne_uhr(g)
def ohne_(n, *weg, dazu=None):
    """Kaiserzeit: Nadeltürme tragen ihre eigene Silberspitze"""
    f = ALL[n]
    def g(k):
        alt = {q: getattr(AN, q) for q in weg}; [setattr(AN, q, lambda *a, **w: None) for q in weg]
        try: f(k)
        finally: [setattr(AN, q, v) for q, v in alt.items()]
        dazu and dazu(k)
    ALL[n] = g
def frei47(B, x, z, r=.14): return all(B.y0(x + a * r / 4, z + b * r / 4) < .14 for a in range(-4, 5) for b in range(-4, 5))      # engmaschig: auch dünne Fahnenmasten zählen
def dicht(n):
    f = ALL[n]
    def g(k):
        alt = AN.frei; AN.frei = frei47
        try: f(k)
        finally: AN.frei = alt
    ALL[n] = g
PLATZ = {'fhome_47_0_c': ((1.2, 0, .12),), 'fhome_47_1_b': ((1.2, 0, -1.02),), 'fhome_47_1_c': ((1.23, 0, .36),), 'fhome_47_2': ((.95, 0, -1.12),), 'fhome_47_2_b': ((1.2, 0, -.75),), 'fhome_47_2_c': ((1.23, 0, .5),), 'n47_barracks_1': ((2.0, 0, -1.3),), 'n47_stable_1': ((2.05, 0, -.75),), 'n47_range_1': ((2.02, 0, -1.25),),
         'n47_temple_1': ((1.42, 0, -2.02),), 'n47_siege_0': ((2.0, 0, .08),), 'n47_know_0': ((1.1, 0, -1.17),), 'n47_castle_0': ((1.5, 0, -.92), (1.55, .05, -.08)), 'n47_arms_0': ((.98, 0, -1.17), (-.5, 1, -.7))}
for n in [n for n in ALL if n.startswith('l5_')]: setze(n, *PLATZ.get(n[3:], ()))
for n in list(ALL): dicht(n)
for n in ['hall_2_47', 'n47_temple_1', 'n47_know_0'] + [f'fhome_47_{l}{v}' for l in (0, 1, 2) for v in ('', '_b', '_c')]: ohne_('l4_' + n, 'spitze')       # Giebel und Nadeln haben ihre Silberspitzen
for n in ('n47_tower_0', 'n47_tower_1'): ohne_('l4_' + n, 'spitze', 'hang', dazu=lambda k: (licht47(k, (-1.18, 0, 1.12), .95), wimpel(k, (-1.18, .8, 1.12), (1.2, .8, 1.2), 9, .14)))
