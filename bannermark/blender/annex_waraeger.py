# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 62 Waräger der Rus (Gruppe l62): Bernsteinlaternen als kleine Häuschen mit Zeltdach auf Rundpfosten, Schnüre mit Rautentüchern und Bernsteinperlen, ausgehöhlte Klötze mit Farn und Preiselbeeren ·
# eiserne Schlote auf einem Fuß aus Blockbau, Dampfwinden (liegender Kessel mit Seiltrommel, für die Schleppstellen), Bogenlampen am Balken mit Drachenkopf. Jedes Teil steht frei an einem festen Platz, nichts sitzt auf Dächern oder in Wänden.
from annex import *
import waraeger as P
from waraeger import ST, ST2, ST3, STD, HI, HI2, BO, BO2, SC, SC2, SCD, WS, BE, BE2, RT, STE, STE2, DU, EIS, SEIL, FI, FI2, bx, fl, two_, stamm, block, drachenk
from nations import lat, mt
from schlank import stange, schlauch
SMI, SMI2, SMI3 = 0x565d64, 0x3b4147, 0x747c84
def laterne(k, p, s=1.):
    """Bernsteinlaterne: Rundpfosten mit hellen Ringen, oben ein kleines Häuschen unter steilem Zeltdach"""
    with k.at(p, 0, s):
        lat(k, [(.13, 0), (.11, .07)], STE2, 6, cap=STE); lat(k, [(.062, .05), (.055, .6)], ST2, 6, cap=False); [lat(k, [(.068, y), (.066, y + d)], c, 6, cap=False) for y, d, c in ((.24, .05, WS), (.29, .13, T), (.42, .05, WS))]
        bx(k, BO2, (0, .59, 0), (.23, .04, .23), ohne=()); bx(k, 0xffc45a, (0, .63, 0), (.13, .17, .13), m='g'); [bx(k, ST, (a * .08, .63, b * .08), (.032, .17, .032), ohne=(0, 1)) for a in (1, -1) for b in (1, -1)]
        lat(k, [(.2, .78), (.105, .88)], SC, 4, ph=PI / 4, cap=False); lat(k, [(.112, .865), (0, 1.08)], T, 4, ph=PI / 4, cap=False); lat(k, [(.2, .781), (.02, .8)], SCD, 4, ph=PI / 4, cap=False); k.ball(BE, (0, 1.08, 0), .026, 0)
def schmuckschnur(k, a, b, h=1.1, n=5):
    """Zwei Rundpfosten, dazwischen ein Seil mit Rautentüchern und Bernsteinperlen"""
    (x0, z0), (x1, z1) = a, b; ry = -math.atan2(z1 - z0, x1 - x0); d = math.dist(a, b) / n * .34
    for x, z in (a, b): lat(k, [(.1, 0), (.085, .06)], STE2, 6, (x, 0, z), cap=STE); stange(k, ST2, (x, .05, z), (x, h, z), .036, 6); [lat(k, [(.045, h * y), (.044, h * y + e)], c, 6, (x, 0, z), cap=False) for y, e, c in ((.45, .05, WS), (.5, .12, T))]; k.cone(BE, (x, h, z), .045, .09, 5)
    q = lambda t: (x0 + (x1 - x0) * t, h - .05 - .4 * t * (1 - t), z0 + (z1 - z0) * t); m = n + 1; k.tube(SEIL, [q(i / m) for i in range(m + 1)], .011, 3)
    for i in range(n):
        x, y, z = q((i + 1) / m)
        with k.at((x, y - .01, z), ry):
            two_(k, (T, WS)[i % 2], [(0, -.24, 0), (d, -.12, 0), (0, 0, 0), (-d, -.12, 0)]); [fl(k, (BE, T)[i % 2], [(0, -.17, e * .005), (d * .42, -.12, e * .005), (0, -.07, e * .005), (-d * .42, -.12, e * .005)][::e]) for e in (1, -1)]
    for i in range(n + 1): x, y, z = q((i + .5) / m); k.ball(BE2, (x, y - .035, z), .026, 0)
def kuebel(k, p, s=1.):
    """Ausgehöhlter Klotz mit Farn und Preiselbeeren"""
    with k.at(p, 0, s): lat(k, [(.13, 0), (.145, .1), (.135, .2)], [ST2, ST], 8, cap=0x5a4030); lat(k, [(.15, .08), (.15, .125)], T, 8, cap=False); [two_(k, (FI2, 0x6f9a4c)[i % 2], [(math.sin(a) * .02 + math.cos(a) * .03, .2, math.cos(a) * .02 - math.sin(a) * .03), (math.sin(a) * .13 + math.cos(a) * .04, .38, math.cos(a) * .13 - math.sin(a) * .04), (math.sin(a) * .21, .34, math.cos(a) * .21), (math.sin(a) * .13 - math.cos(a) * .04, .38, math.cos(a) * .13 + math.sin(a) * .04), (math.sin(a) * .02 - math.cos(a) * .03, .2, math.cos(a) * .02 + math.sin(a) * .03)]) for i in range(6) for a in (i / 6 * TAU,)]; [k.ball(0xc8372e, (math.sin(i * 2.1) * .075, .27 + .03 * (i % 2), math.cos(i * 2.1) * .075), .03, 0) for i in range(5)]
def schlot(k, p, h, r=.15):
    """Schlot: Fuß aus Blockbau mit Feuertür, darüber genieteter Eisenschaft mit Schüssen, Tuchfarbe zwischen weißen Reifen, ausladender Kragen"""
    with k.at(p):
        W = r * 2.5; u = max(.1, h * .055); n = 4; bx(k, STE2, (0, 0, 0), (W * 1.25, .05, W * 1.25)); block(k, W, W, n, .05, u, u * 1.05, .045, seiten=(1, 1, 1, 1)); f = .05 + (n + .5) * u; bx(k, STE, (0, f - .02, 0), (W * 1.14, .06, W * 1.14), ohne=()); y0 = f + .04; R = lambda y: r * (1. - .26 * (y - y0) / (h - y0))
        ya, yb = y0 + (h - y0) * .52, y0 + (h - y0) * .72; lat(k, [(R(y0) * 1.25, y0), (R(y0), y0 + .07), (R(ya), ya), (R(ya) + .013, ya), (R(yb) + .013, yb), (R(yb), yb), (R(h), h)], [SMI2, SMI, T, T, T, SMI], 9, cap=False); [lat(k, [(R(y) + .024, y - .02), (R(y) + .022, y + .02)], c, 9, cap=False) for y, c in ((ya, WS), (yb, WS), (y0 + (h - y0) * .27, SMI3))]
        w = R(h); lat(k, [(w, h - .06), (w * 1.45, h), (w * 1.45, h + .05), (w * .95, h + .05), (w * .95, h - .02)], [SMI2, BE, SMI3, DU], 9, cap=DU); g = W / 2 + u * .55; bx(k, SMI2, (0, .09, g), (W * .5, u * 2.2, .04), ohne=(0,)); bx(k, EMBER, (0, .12, g + .015), (W * .3, u * .9, .04), m='g', ohne=(0,)); k.mark('smoke', (0, h + .14, 0))
def dampfwinde(k, p, ry=0, s=1.):
    """Dampfwinde der Schleppstellen: liegender genieteter Kessel auf Balken, davor Seiltrommel zwischen Böcken mit Schwungrad"""
    with k.at(p, ry, s):
        [stamm(k, (-.34, .055, z), (.34, .055, z), ST2, .11, .11) for z in (-.32, -.02)]; rohrz(k, (0, .3, -.4), .19, .5); [bx(k, SMI2, (e * .2, .1, -.17), (.05, .16, .42), ohne=()) for e in (1, -1)]; bx(k, SMI2, (0, .17, .1), (.16, .13, .03)); bx(k, EMBER, (0, .2, .112), (.1, .06, .03), m='g')
        lat(k, [(.06, .44), (.055, .62), (.075, .64), (.05, .7)], [T, BE, BE], 7, (0, 0, -.27), cap=BE); k.tube(0xb8803c, [(.04, .46, -.05), (.13, .56, .0), (.26, .5, .16), (.27, .34, .28)], .02, 5)
        [k.beam(BO2, (e * .23, 0, .3 + q * .1), (e * .23, .33, .3), .05, .05, 0) for e in (1, -1) for q in (1, -1)]; k.rod(SEIL, (-.17, .32, .3), (.17, .32, .3), .1, 8); [k.rod(T, (e * .165, .32, .3), (e * .195, .32, .3), .135, 8) for e in (1, -1)]; k.rod(SMI2, (-.33, .32, .3), (.33, .32, .3), .022, 5)
        O = [(-.33, .32 + math.cos(i / 8 * TAU) * .19, .3 + math.sin(i / 8 * TAU) * .19) for i in range(8)]; [k.beam(SMI, O[i], O[(i + 1) % 8], .036, .036, 0) for i in range(8)]; [k.beam(BE, O[i], O[i + 4], .02, .02, 0) for i in (0, 2)]
def rohrz(k, p, r, l):
    """Kessel entlang z mit Band in Spielerfarbe"""
    x, y, z = p; n = 9; R = lambda q, zz: [(x + math.sin((i + .5) / n * TAU) * q, y + math.cos((i + .5) / n * TAU) * q, zz) for i in range(n)]
    for a, b, q, c in ((0, l * .36, 1., SMI3), (l * .36, l * .64, 1.05, T), (l * .64, l, 1., SMI3)): k.add(R(r * q, z + a) + R(r * q, z + b), [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], c, mt(c), jit=.04)
    k.add(R(r, z), [tuple(range(n))], SMI2); k.add(R(r, z + l), [tuple(range(n))[::-1]], SMI2); [k.add(R(r * 1.05, z + l * t), [tuple(range(n))[::e]], T, 't') for t, e in ((.36, 1), (.64, -1))]; [k.add(R(r * 1.1, z + l * a) + R(r * 1.1, z + l * a + .025), [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)] + [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))], WS, jit=.03) for a in (.33, .62)]
def lampe(k, p, ry=0, h=1.3):
    """Bogenlampe: Rundpfosten, Querbalken mit kleinem Drachenkopf, daran eine Glaskugel unter Schindelhut"""
    with k.at(p, ry):
        lat(k, [(.13, 0), (.105, .1)], STE2, 6, cap=STE); lat(k, [(.05, .08), (.042, h)], ST2, 6, cap=HI2); [lat(k, [(.056, h * .36 + y), (.054, h * .36 + y + d)], c, 6, cap=False) for y, d, c in ((-.05, .05, WS), (0, .16, T), (.16, .05, WS))]
        k.beam(BO, (-.1, h - .1, 0), (.3, h - .1, 0), .06, .06, 0); k.beam(BO2, (.02, h * .72, 0), (.17, h - .12, 0), .04, .04, 0); k.st.append(k.st[-1] @ P.Matrix.Translation((.29, h - .1, 0)) @ P.Matrix.Rotation(PI / 2, 4, 'Y')); drachenk(k, (0, 0, 0), .55); k.st.pop()
        k.rod(SMI2, (.22, h - .12, 0), (.22, h - .2, 0), .01, 4); lat(k, [(.1, h - .28), (.02, h - .19)], T, 6, (.22, 0, 0), cap=SCD); lat(k, [(.1, h - .281), (.02, h - .275)], SCD, 6, (.22, 0, 0), cap=False); k.ball(0xfff0c0, (.22, h - .32, 0), .055, 1, m='g')
# Plätze: licht = Bernsteinlaternen (x, z[, Größe]) · kuebel = Farnklötze (x, z[, Größe]) · schnur = (a, b, Höhe, Anzahl) · schlot = (x, z, Höhe, r) · kessel = Dampfwinden (x, z, Drehung, Größe) · bogen = (x, z, Drehung)
def paar(x, z, s=1.): return [(x, z, s), (-x, z, s)]
L4 = {
    'hall_2_62': dict(licht=paar(.62, 1.55) + paar(.55, 2.35), schnur=[((-.66, 2.8), (.66, 2.8), 1.25, 5)], kuebel=paar(.35, 2.6)),
    'fhome_62_0': dict(licht=[(.5, 1.15, .8)], kuebel=[(-.6, 1.1)]), 'fhome_62_0_b': dict(licht=[(.25, 1.3, .8)], kuebel=[(-1.0, 1.0)]), 'fhome_62_0_c': dict(licht=[(.5, 1.15, .8)], kuebel=[(-.65, 1.1)]),
    'fhome_62_1': dict(licht=[(.5, 1.35, .8)], kuebel=[(-.7, 1.15)]), 'fhome_62_1_b': dict(licht=[(.5, 1.25, .8)], kuebel=[(-.6, 1.2)]), 'fhome_62_1_c': dict(licht=[(.45, 1.2, .8)], kuebel=[(-.65, 1.3)]),
    'fhome_62_2': dict(licht=[(.9, 1.05, .8)], kuebel=[(-.5, 1.2)]), 'fhome_62_2_b': dict(licht=[(.5, 1.25, .8)], kuebel=[(-.9, 1.35)]), 'fhome_62_2_c': dict(licht=[(.5, 1.35, .8)], kuebel=[(-.35, 1.3)]),
    'n62_barracks_1': dict(licht=[(.6, 1.9), (-.65, 1.85)]), 'n62_market_1': dict(licht=paar(.65, 1.7), schnur=[((-.6, 2.1), (.6, 2.1), 1.2, 3)]), 'n62_range_1': dict(licht=[(.7, 1.9), (-.4, 1.95)]), 'n62_stable_1': dict(licht=paar(.7, 1.75)), 'n62_temple_1': dict(licht=paar(.7, 1.85), kuebel=[(.4, 2.0), (-.4, 1.95)]),
    'n62_know_0': dict(licht=[(.5, 1.25, .85), (-.8, 1.25, .85)]), 'n62_castle_0': dict(licht=paar(1.0, 2.85)), 'n62_siege_0': dict(licht=paar(.7, 1.9)), 'n62_arms_0': dict(licht=[(.4, 1.25, .85)]), 'n62_tower_0': dict(licht=paar(.5, 1.2, .85)), 'n62_tower_1': dict(licht=paar(.55, 1.25, .85))}
L5 = {
    'hall_2_62': dict(schlot=[(.85, .3, 4.0, .14)], kessel=[(-.85, .3, 0, .8)], bogen=[(-1.7, 2.6, 0), (1.7, 2.6, PI)]),
    'fhome_62_0': dict(schlot=[(1.3, -.45, 2.1, .09)], bogen=[(-1.0, 1.0, 0)]), 'fhome_62_0_b': dict(schlot=[(1.32, -.4, 2.1, .09)], bogen=[(1.15, .95, PI)]), 'fhome_62_0_c': dict(schlot=[(1.27, -.45, 2.1, .09)], bogen=[(-.15, 1.0, 0)]),
    'fhome_62_1': dict(schlot=[(-1.15, .95, 2.4, .09)], bogen=[(.85, 1.35, PI)]), 'fhome_62_1_b': dict(schlot=[(.45, -1.3, 2.4, .09)], kessel=[(-1.0, 1.05, .3, .6)]), 'fhome_62_1_c': dict(schlot=[(.07, 1.26, 2.4, .09)], bogen=[(-1.05, 1.2, 0)]),
    'fhome_62_2': dict(schlot=[(1.3, .8, 2.7, .09)], bogen=[(-.1, 1.2, PI)]), 'fhome_62_2_b': dict(kessel=[(-1.0, .85, .3, .5)], bogen=[(1.35, .55, PI)]), 'fhome_62_2_c': dict(schlot=[(1.15, .27, 2.7, .08)], bogen=[(-.95, 1.3, 0)]),
    'n62_barracks_1': dict(schlot=[(-.66, .14, 3.1, .12)], bogen=[(-1.65, 1.2, 0)]), 'n62_market_1': dict(schlot=[(-.9, 1.2, 3.0, .1)], bogen=[(1.1, 1.3, PI)]), 'n62_range_1': dict(schlot=[(1.9, -.8, 3.0, .13)], kessel=[(1.7, -.2, 0, .75)], bogen=[(-1.45, .6, 0)]),
    'n62_stable_1': dict(schlot=[(-.66, .15, 3.0, .12)], kessel=[(.8, .35, 0, .75)], bogen=[(1.45, 1.95, PI)]), 'n62_temple_1': dict(schlot=[(-1.7, -1.7, 3.2, .12)], bogen=[(-1.95, 1.55, 0), (1.45, 1.9, PI)]), 'n62_know_0': dict(schlot=[(-1.3, .55, 2.5, .09)], bogen=[(1.3, .9, PI)]),
    'n62_castle_0': dict(schlot=[(1.44, .7, 3.4, .12)], bogen=[(-1.7, 2.85, 0), (1.65, 2.85, PI)]), 'n62_siege_0': dict(schlot=[(1.95, -.2, 3.0, .13)], kessel=[(-.85, -.15, 0, .75)], bogen=[(1.9, 1.3, PI)]), 'n62_arms_0': dict(schlot=[(1.3, .7, 2.4, .09)], bogen=[(-1.2, .9, 0)]),
    'n62_tower_0': dict(bogen=[(-1.3, .75, 0), (1.25, -.5, PI)]), 'n62_tower_1': dict(bogen=[(-1.25, .7, 0), (1.25, -.5, PI)])}
def bau(q):
    def g(k):
        k.ao = .9; k.aos = .6
        for a in q.get('licht', ()): laterne(k, (a[0], 0, a[1]), *a[2:])
        for a in q.get('kuebel', ()): kuebel(k, (a[0], 0, a[1]), *a[2:])
        for a, b, h, n in q.get('schnur', ()): schmuckschnur(k, a, b, h, n)
        for x, z, h, r in q.get('schlot', ()): schlot(k, (x, 0, z), h, r)
        for x, z, ry, s in q.get('kessel', ()): dampfwinde(k, (x, 0, z), ry, s)
        for x, z, ry in q.get('bogen', ()): lampe(k, (x, 0, z), ry)
    return g
ALL = {**{'l4_' + n: bau(q) for n, q in L4.items()}, **{'l5_' + n: bau(q) for n, q in L5.items()}}
