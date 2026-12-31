# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 56 Ungarn (Gruppe l56): geschnitzte Holzsäulen (Kopjafa) mit Tulpe und Laterne, Schnüre mit gestickten Tüchern, Rosenkübel · runde Ziegelschlote mit gekalktem Fuß,
# Lokomobile auf Speichenrädern mit Schwungrad, Schwanenhals-Lampen aus Schmiedeeisen. Jedes Teil steht frei an einem festen Platz, nichts sitzt auf Dächern oder in Wänden.
from annex import *
import ungarn as P
from ungarn import KALK, SOCK, HO, HO2, HOD, HOH, PAP, MAI, GRU, BLA, LEI, DU, bx, fl, two_, tulpe, raute
from nations import lat, mt
from schlank import stange, schlauch
ZI, ZI2, EI, EI2 = 0xb0573c, 0x964630, 0x4a5058, 0x363b42
def kopjafa(k, p, h=.62):
    """Geschnitzte vierkantige Säule: Kerben und Rauten im Wechsel, Band in Spielerfarbe"""
    x, y, z = p; stumpf = P.stumpf; Q = [(.13, .13, .16, HO2), (.075, .13, .1, HOH), (.13, .075, .1, HOH), (.11, .11, .09, T), (.075, .13, .1, HOH), (.13, .08, .07, HOH)]; f = h / sum(q[2] for q in Q)
    for a, b, d, c in Q: stumpf(k, c, (x, y, z), a, a, b, b, d * f); y += d * f
def leuchte(k, p, s=1.):
    """Laternensäule: Kopjafa, darauf Glaskasten mit Haube in Spielerfarbe und gelber Spitze"""
    with k.at(p, 0, s):
        bx(k, SOCK, (0, 0, 0), (.24, .05, .24)); kopjafa(k, (0, .05, 0)); bx(k, HO2, (0, .67, 0), (.2, .03, .2), ohne=()); bx(k, 0xffe2a0, (0, .7, 0), (.12, .14, .12), m='g'); [bx(k, HO2, (a * .07, .7, b * .07), (.024, .14, .024), ohne=(0, 1)) for a in (1, -1) for b in (1, -1)]; P.stumpf(k, T, (0, .84, 0), .26, .26, .05, .05, .13); bx(k, HO2, (0, .83, 0), (.22, .012, .22), ohne=()); k.cone(MAI, (0, .97, 0), .028, .09, 4)
def tuchschnur(k, a, b, h=1.1, n=5):
    """Zwei geschnitzte Pfosten, dazwischen eine Schnur mit gestickten Tüchern"""
    (x0, z0), (x1, z1) = a, b
    for x, z in (a, b): kopjafa(k, (x, 0, z), h * .62); k.rod(HO, (x, h * .6, z), (x, h, z), .028, 5); k.ball(MAI, (x, h + .02, z), .045, 0)
    q = lambda t: (x0 + (x1 - x0) * t, h - .05 - .42 * t * (1 - t), z0 + (z1 - z0) * t); m = 2 * n; [k.rod(LEI, q(i / m), q((i + 1) / m), .009, 3) for i in range(m)]; L = math.dist(a, b); ry = -math.atan2(z1 - z0, x1 - x0); d = L / n * .34
    for i in range(n):
        with k.at(q((i + .5) / n), ry):
            c = T if i % 2 == 0 else LEI; two_(k, c, [(-d, 0, 0), (-d, -.2, 0), (-d * .5, -.26, 0), (0, -.2, 0), (d * .5, -.26, 0), (d, -.2, 0), (d, 0, 0)][::1]); [tulpe(k, (0, -.125, e * .006), .052, LEI if c == T else PAP, 0 if e > 0 else PI, None) for e in (1, -1)]
def kuebel(k, p, s=1.):
    """Bemalter Holzkübel mit Rosenbusch"""
    with k.at(p, 0, s): lat(k, [(.11, 0), (.14, .2)], HO, 8, cap=0x5a4030); lat(k, [(.128, .07), (.137, .14)], T, 8, cap=False); k.blob(GRU, (0, .3, 0), (.14, .13, .14), 0, .1); [k.ball((PAP, LEI)[i % 2], (math.sin(i * 1.26) * .12, .3 + .05 * (i % 3), math.cos(i * 1.26) * .12), .034, 0) for i in range(5)]
def schlot(k, p, h, r=.15):
    """Runder Ziegelschlot: gekalkter Fuß mit Feuertür, Band in Spielerfarbe, Kranz aus Formziegeln"""
    with k.at(p):
        f = h * .24; lat(k, [(r * 1.75, 0), (r * 1.7, f), (r * 1.25, f + .1)], [KALK, SOCK], 8, ph=PI / 8, cap=False); w = lambda y: r * (1.2 - .42 * (y - f) / (h - f)); lat(k, [(w(f), f + .08), (w(h * .55), h * .55), (w(h * .55) + .012, h * .55), (w(h * .68) + .012, h * .68), (w(h * .68), h * .68), (w(h), h)], [ZI, T, T, T, ZI2], 8, ph=PI / 8, cap=False); lat(k, [(w(h), h - .12), (r * 1.12, h - .05), (r * 1.12, h + .04), (r * .7, h + .04), (r * .7, h - .02)], [ZI2, KALK, ZI, DU], 8, ph=PI / 8, cap=DU)
        bx(k, EI2, (0, f * .2, r * 1.6), (r * 1.05, f * .55, .05), ohne=(0,)); bx(k, EMBER, (0, f * .3, r * 1.6 + .02), (r * .6, f * .24, .05), m='g', ohne=(0,)); k.mark('smoke', (0, h + .12, 0))
def rad(k, p, r, w=.05, c=PAP):
    """Speichenrad, Achse entlang x"""
    x, y, z = p; lat(k, [(r * .8, -w / 2), (r, -w / 2), (r, w / 2), (r * .8, w / 2), (r * .8, -w / 2)], [EI2, EI, EI2, EI2], 9, p, rz=-PI / 2, cap=False); [k.beam(c, (x, y - math.cos(a) * r * .9, z - math.sin(a) * r * .9), (x, y + math.cos(a) * r * .9, z + math.sin(a) * r * .9), w * .7, w * .7, 0, m=mt(c)) for a in (0, PI / 3, -PI / 3)]
def lokomobil(k, p, ry=0, s=1.):
    """Lokomobile: liegender Kessel auf vier Rädern, Feuerbüchse, Klappschornstein, Schwungrad"""
    with k.at(p, ry, s):
        lat(k, [(.15, -.3), (.17, -.28), (.17, -.06), (.176, -.06), (.176, .06), (.17, .06), (.17, .28), (.13, .32)], [EI, EI, T, T, T, EI, EI], 8, (0, .4, 0), PI / 8, rx=PI / 2, cap=EI2); bx(k, EI2, (0, .16, -.36), (.32, .42, .2)); bx(k, EMBER, (0, .24, -.465), (.14, .1, .012), m='g'); lat(k, [(.05, 0), (.045, .42), (.075, .46), (.075, .52)], [EI2, MAI, EI2], 7, (0, .55, .22), cap=DU); lat(k, [(.06, 0), (.06, .07), (0, .11)], MAI, 7, (0, .56, -.05), cap=False)
        [rad(k, (e * .22, .17, -.3), .17, .045) for e in (1, -1)]; [rad(k, (e * .2, .13, .24), .13, .04) for e in (1, -1)]; rad(k, (.21, .56, -.16), .17, .04, T); k.rod(EI2, (-.04, .56, -.16), (.23, .56, -.16), .02, 5)
def lampe(k, p, ry=0, h=1.35):
    """Schwanenhals aus Schmiedeeisen auf Kalksockel, zwei Ranken und eine Glocke in Spielerfarbe"""
    with k.at(p, ry): lat(k, [(.12, 0), (.1, .16), (.05, .2)], [KALK, SOCK], 7, cap=False); k.tube(EI2, [(0, .18, 0), (0, h - .15, 0), (.05, h, 0), (.17, h + .04, 0), (.27, h - .05, 0)], [.032, .024, .022, .02, .018], 5); k.tube(EI, [(.02, h * .62, 0), (.13, h * .68, 0), (.13, h * .8, 0), (.06, h * .8, 0)], .012, 4); lat(k, [(.036, 0), (.036, .16)], T, 6, (0, h * .4, 0), cap=False); lat(k, [(0, .02), (.09, 0), (.1, 0), (.03, .1)], [EI2, EI2, T], 7, (.27, h - .16, 0), cap=False); k.ball(0xfff0c0, (.27, h - .17, 0), .055, 0, m='g')
# Plätze: licht = Laternensäulen (x, z[, Größe]) · kuebel = Rosenkübel (x, z[, Größe]) · schnur = (a, b, Höhe, Anzahl) · schlot = (x, z, Höhe, r) · lok = (x, z, Drehung, Größe) · bogen = (x, z, Drehung)
L4 = {
    'hall_2_56': dict(licht=[(.62, .2, 1.1), (-.62, .2, 1.1), (.52, 2.15, 1.1), (-.52, 2.25, 1.1)], schnur=[((-.62, 2.8), (.62, 2.8), 1.25, 5)], kuebel=[(.3, 2.45), (-.3, 2.45)]),
    'fhome_56_0': dict(licht=[(.7, .86, .8)], kuebel=[(.2, 1.1)]), 'fhome_56_0_b': dict(licht=[(.5, 1.06, .8)], kuebel=[(-1.0, .9)]), 'fhome_56_0_c': dict(licht=[(.81, 1.05, .8), (-1.25, .5, .8)]),
    'fhome_56_1': dict(licht=[(.1, 1.1, .8)], kuebel=[(-1.15, 1.1)]), 'fhome_56_1_b': dict(licht=[(.3, .65, .8)], kuebel=[(-.6, 1.2)]), 'fhome_56_1_c': dict(licht=[(-.05, 1.05, .8)], kuebel=[(-1.2, .95)]),
    'fhome_56_2': dict(licht=[(.55, 1.2, .8), (-.5, 1.2, .8)]), 'fhome_56_2_b': dict(licht=[(.05, 1.3, .8)], kuebel=[(1.15, 1.1)]), 'fhome_56_2_c': dict(licht=[(.05, 1.3, .8)]),
    'n56_barracks_1': dict(licht=[(.7, 1.9), (-.7, 1.85)]), 'n56_market_1': dict(licht=[(.7, 1.5), (-.7, 1.5)], schnur=[((-.75, 2.12), (.75, 2.12), 1.1, 5)]), 'n56_range_1': dict(licht=[(-.6, 1.8), (1.6, 1.8)]),
    'n56_stable_1': dict(licht=[(.55, 1.4), (-.55, 1.25)]), 'n56_temple_1': dict(licht=[(.62, 1.75), (-.62, 1.75)], kuebel=[(.72, 1.05), (-.72, 1.15)]), 'n56_know_0': dict(licht=[(.5, 1.2, .9)], kuebel=[(-1.2, .85)]),
    'n56_castle_0': dict(licht=[(1.05, 2.8), (-1.05, 2.8)]), 'n56_siege_0': dict(licht=[(.75, 1.7), (-.95, 1.6)]), 'n56_arms_0': dict(licht=[(.5, 1.25, .85)]), 'n56_tower_0': dict(licht=[(.5, 1.1, .85), (-.5, 1.1, .85)]), 'n56_tower_1': dict(licht=[(.35, 1.28, .85), (-.25, 1.3, .85)])}
L5 = {
    'hall_2_56': dict(schlot=[(-2.7, -1.55, 4.0, .15)], lok=[(2.65, -1.4, .1, 1.)], bogen=[(-1.9, 2.72, 0), (1.65, 2.72, PI)]),
    'fhome_56_0': dict(schlot=[(1.22, -.35, 2.2, .1)], lok=[(-.95, 1.0, 1.2, .55)]), 'fhome_56_0_b': dict(schlot=[(-1.2, .45, 2.0, .1)], lok=[(-.55, 1.1, 1.3, .55)]), 'fhome_56_0_c': dict(schlot=[(.98, -1.1, 2.2, .1)], bogen=[(.25, 1.3, 0)]),
    'fhome_56_1': dict(schlot=[(1.12, -.65, 2.5, .1)], lok=[(.75, -.3, .1, .55)]), 'fhome_56_1_b': dict(schlot=[(1.28, -.6, 2.4, .09)], bogen=[(-1.32, .62, 0)]), 'fhome_56_1_c': dict(schlot=[(1.28, -.15, 2.3, .09)], bogen=[(-.95, 1.1, 0)]),
    'fhome_56_2': dict(schlot=[(-1.28, .3, 2.7, .1)], lok=[(.95, .95, -.8, .55)]), 'fhome_56_2_b': dict(schlot=[(1.1, .6, 2.8, .09)], lok=[(-.55, 1.2, 1.3, .5)]), 'fhome_56_2_c': dict(schlot=[(-.38, .95, 2.6, .09)], bogen=[(-1.27, 1.0, 0)]),
    'n56_barracks_1': dict(schlot=[(1.98, -.25, 3.2, .13)], bogen=[(2.05, 1.2, PI)]), 'n56_market_1': dict(schlot=[(1.98, -1.1, 3.0, .12)], bogen=[(-1.95, 1.6, 0)]), 'n56_range_1': dict(schlot=[(1.98, -.85, 3.0, .13)], lok=[(1.35, -.55, .2, .75)]),
    'n56_stable_1': dict(schlot=[(-.45, -.3, 3.1, .13)], bogen=[(.65, 1.0, PI)]), 'n56_temple_1': dict(schlot=[(-1.4, -1.95, 3.0, .12)], bogen=[(1.5, -1.95, PI)]), 'n56_know_0': dict(schlot=[(.86, -1.12, 2.6, .1)], bogen=[(-1.28, .55, 0)]),
    'n56_castle_0': dict(schlot=[(-.7, -2.78, 3.6, .11), (.7, -2.78, 3.6, .11)], bogen=[(2.85, 1.0, PI / 2), (-2.85, 1.0, PI / 2)]), 'n56_siege_0': dict(schlot=[(2.0, -.25, 3.0, .13)], lok=[(-1.0, -.1, 1.4, .75)]), 'n56_arms_0': dict(schlot=[(1.2, .7, 2.3, .1)], lok=[(.35, .45, 1.4, .5)]),
    'n56_tower_0': dict(bogen=[(-1.28, .7, 0), (1.28, -.4, PI)]), 'n56_tower_1': dict(bogen=[(-1.2, .3, 0), (1.3, .3, PI)])}
def bau(q):
    def g(k):
        k.ao = .9; k.aos = .6
        for a in q.get('licht', ()): leuchte(k, (a[0], 0, a[1]), *a[2:])
        for a in q.get('kuebel', ()): kuebel(k, (a[0], 0, a[1]), *a[2:])
        for a, b, h, n in q.get('schnur', ()): tuchschnur(k, a, b, h, n)
        for x, z, h, r in q.get('schlot', ()): schlot(k, (x, 0, z), h, r)
        for x, z, ry, s in q.get('lok', ()): lokomobil(k, (x, 0, z), ry, s)
        for x, z, ry in q.get('bogen', ()): lampe(k, (x, 0, z), ry)
    return g
ALL = {**{'l4_' + n: bau(q) for n, q in L4.items()}, **{'l5_' + n: bau(q) for n, q in L5.items()}}
