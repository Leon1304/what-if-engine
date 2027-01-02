# Belagerungsgeräte der Assyrer (Volk 35) im neuen Bildstil: gepanzerte Ramme mit Zinnenturm und Keilkopf, Lederschindeln, Scheibenräder mit Bronzenägeln, Löwenköpfe, Flügelstiere am Gegengewicht
#   Blender -b --factory-startup --python bannermark/blender/stilg_35.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg35
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilb_35 import z_stern
from stilextra_altorient import beidseitig, _f, dicht
WEIN, OCK, LEIN_, AL, ZED = 0x96382b, 0xd9a03c, 0xf4ead6, 0xf3eee2, 0x7a4a2c; HAEUTE = (0x9a5a38, 0xc08a58, 0x8a4e34, 0xb57c4e)
def spitze35(k): [dreh(k, M_GOLD, [(.055, -.02), (.055, .02), (0, .03)], 9, p=(0, .05, 0), r=(rx, 0, 0)) for rx in (PI / 2, -PI / 2)]; [k.beam(T, (s * .045, .0, 0), (s * .06, -.13, 0), .03, .012, 0, 't') for s in (1, -1)]
A = Art(holz=0x7e4c30, holz2=0x94593a, holz3=0x55321f, eisen=0x6c7688, zier=M_BRONZE, balken='kant', rad='scheibe', radfarbe=0x94593a, schild='rund', rand=M_BRONZE, zeichen=lambda k, r: dicht(z_stern)(k, r * .8, M_GOLD), fahne='schwalbe', spitze=spitze35)
def stufe_(k, x, y, z, w=.13, t=.06, c=AL): k.box(c, (x, y, z), (w, .07, t), b=0); k.box(c, (x, y + .07, z), (w * .5, .06, t), b=0)
def panzerhaus(k, y=.5, w=.84, d=1.24):
    """Kastenwagen mit Hautschindeln, vorn ein Turm mit Stufenzinnen, Schießscharten und Rundschilden"""
    X = w / 2; z0, z1 = -d / 2, d / 2 - .1
    for j, (a, b_, u, v) in enumerate(((X + .03, X - .01, .3, .5), (X + .02, X - .03, .46, .66), (X, X - .1, .62, .84))):
        c = T if j == 1 else HAEUTE[j]
        for s in (1, -1): V = [(s * a, u, z0), (s * a, u, z1), (s * b_, v, z1), (s * b_, v, z0)]; V += [(x - s * .03, yy, z) for x, yy, z in V]; F = [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (3, 2, 6, 7), (4, 0, 3, 7)]; SK.faces(k, V, F if s < 0 else [f[::-1] for f in F], [tint(c, 1), tint(c, .6)] + [tint(c, .85)] * 4, mt(c)); [k.ball(M_BRONZE, (s * (a * .75 + b_ * .25 + .012), u + (v - u) * .25, z0 + d * (i + .5) / 6), .018, 0) for i in range(5)] if j != 1 else None
    P = [(-X + .1, .82), (-X * .5, .96), (X * .5, .96), (X - .1, .82)]
    for i in range(3): (xa, ya), (xb, yb) = P[i], P[i + 1]; c = HAEUTE[(1, 2, 1)[i]]; V = [(xa, ya, z1), (xb, yb, z1), (xb, yb, z0), (xa, ya, z0)]; V += [(x, yy - .035, z) for x, yy, z in V]; SK.faces(k, V, [(0, 1, 2, 3), (7, 6, 5, 4), (4, 5, 1, 0), (6, 7, 3, 2)], [tint(c, 1.05), tint(c, .6), tint(c, .8), tint(c, .8)])
    for z in (z0 + .2, z0 + .62): k.beam(ZED, (-X * .55, .97, z), (X * .55, .97, z), .05, .04, 0)
    zt = .32; k.box(OCK if 0 else HAEUTE[3], (0, .7, zt), (.6, .5, .44), b=.02); k.box(A.holz3, (0, 1.16, zt), (.7, .07, .54), b=.01); k.box(T, (0, 1.1, zt), (.63, .06, .47), b=0, m='t'); [k.box(AL, (s * .31, 1.22, zt), (.06, .07, .52), b=0) for s in (1, -1)]; [k.box(AL, (0, 1.22, zt + s * .23), (.62, .07, .06), b=0) for s in (1, -1)]; [stufe_(k, x, 1.29, zt + .23) for x in (-.27, 0, .27)]; [stufe_(k, x, 1.29, zt - .23) for x in (-.27, .27)]; [k.box(AL, (s * .31, 1.29, zt), (.06, .07, .13), b=0) for s in (1, -1)]
    flach_ = lambda x, yy, z, ww, hh, c: platte(k, c, [(-ww / 2, 0), (ww / 2, 0), (ww / 2, hh), (-ww / 2, hh)], .012, (x, yy, z), m=mt(c)); [flach_(x, .9, zt + .225, .05, .15, 0x241812) for x in (-.17, .17)]; schild(k, A, (0, .98, zt + .235), (.1, .1))
def mauerschirm(k):
    """Schirm vor dem Katapult: Flechtwand mit Stufenzinnen und drei Rundschilden"""
    k.box(A.holz2, (0, .06, 0), (.66, .28, .05), b=.01); [k.box(AL, (x, .34, 0), (.14, .06, .06), b=0) for x in (-.25, 0, .25)]; [k.box(AL, (x, .4, 0), (.07, .05, .06), b=0) for x in (-.25, 0, .25)]; [schild(k, A if x == 0 else A.neu(muster=[M_BRONZE]), (x, .2, .04), (.095, .095)) if x == 0 else dreh(k, [M_BRONZE, WEIN, M_BRONZE], [(.09, 0), (.08, .02), (.05, .034), (0, .045)], 12, p=(x, .2, .026), r=(PI / 2, 0, 0)) for x in (-.22, 0, .22)]
def fluegel_(k, y=1.5):
    """Zinnenbalken mit Flügelpaar und Sternscheibe über der Achse der Blide"""
    balken(k, A.holz2, (-.36, y, .1), (.36, y, .1), .12, .09); [stufe_(k, x, y + .05, .1, .14, .08) for x in (-.29, .29)]; [dreh(k, [M_GOLD, M_GOLD], [(.11, 0), (.1, .025), (0, .03)], 12, p=(0, y + .17, .1), r=(rx, 0, 0)) for rx in (PI / 2, -PI / 2)]
    for s in (1, -1): [beidseitig(k, [(s * .08, y + .2 - .05 * j, .1 + .002 * j), (s * (.36 - .06 * j), y + .25 - .07 * j, .1 + .002 * j), (s * (.34 - .06 * j), y + .19 - .07 * j, .1 + .002 * j), (s * .08, y + .15 - .05 * j, .1 + .002 * j)], [(0, 1, 2, 3), (3, 2, 1, 0)], [rgb(c)] * 2, mt(c)) for j, c in enumerate((T, AL, T))]
def rosettenband(r, z, h=.1):
    """Band aus weißen Rosetten zwischen zwei Goldreifen"""
    def mal(k):
        ring(k, WEIN, (0, 0, z), (0, 0, 1), r * 1.06, h, r * .85, 14); [ring(k, M_GOLD, (0, 0, z + s * h / 2), (0, 0, 1), r * 1.1, .03, r * .85, 14, mt(M_GOLD)) for s in (1, -1)]
        for i in range(8): a = i / 8 * TAU; R = r * 1.085; P = [(math.sin(a + math.cos(b) * .2) * R, math.cos(a + math.cos(b) * .2) * R, z + math.sin(b) * h * .3) for b in [j / 6 * TAU for j in range(6)]]; SK.faces(k, P, [tuple(range(6)), tuple(range(6))[::-1]], [rgb(AL)] * 2)
    return mal
GER = dict(
    ram=lambda k: ramme(k, A, kopf_keil, None, seite=None, y=.5, mast=(0, -.5), extra=panzerhaus),
    cat=lambda k: katapult(k, A, 'bock', 'fell', mauerschirm, 'korb', polster=WEIN),
    bal=lambda k: speerschleuder(k, A, 'rueck', 'karren', bogenfarbe=WEIN, platte_=lambda k: schild(k, A, (0, .0, .09), (.15, .15))),
    treb=lambda k: blide(k, A, 'turm', 'steine', 'fell', extra=fluegel_, mast=(.3, .3)),
    can=lambda k: kanone(k, A, 'feld', M_BRONZE, lc=WEIN, am_rohr=rosettenband(.11, .2, .12), maul_='loewe'),
    bomb=lambda k: bombarde(k, A, 'kammer', 0x788294, seite='schilde', rr=.205, am_rohr=rosettenband(.205, .2, .14), bett='balken'),
    how=lambda k: haubitze(k, A, 'kammer', M_BRONZE, lc=WEIN),
    gat=lambda k: drehkanone(k, A, 6, M_BRONZE, schild_='zinnen', lc=WEIN, trichter='kasten'))
if __name__ == '__main__': los(35, GER)
