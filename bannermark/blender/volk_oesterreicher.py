# Trachten für Volk 61 Österreicher (Erblande, 14.–19. Jahrhundert) aus dem Baukasten tracht.py, dazu die eigene Einheit Grenadier zu Pferd (u_f61) und die Truppen der späten Zeit (guard, rep, cuir).
# Früh Loden, Lederhose, Tirolerhut und geriffelter Harnisch, später der weiße Rock: breite Rabatten, Aufschläge, Schöße und Kragen in Spielerfarbe, dazu Kaskett, Raupenhelm, Bärenfellmütze oder Jägerhut mit Hahnenfedern.
# Gesichter gemischt: heller, gebräunter und dunkler Teint, blond, braun, schwarz, grau.
from volk_preussen import *
import volk_preussen as M31, volk_schweiz as M27
from volk_preussen import G31
from eigen import Neu, NIX, deckenrolle, horn_
import copy
HH, HB, HD, HG = 0xf0c8a4, 0xdca67c, 0xa8734c, 0xe6b48c                 # Hauttöne
B1, B2, B3, B4, B5 = 0x7a4a28, 0xc79a4e, 0x2c1f18, 0x9a4f28, 0xa9a29a  # Haare
WS, WS2, LOD, LOD2, GRN, DLE, HIR, FELL, MSG, GOL, STL1, STL2, EDG = 0xfaf7f0, 0xe4ded0, 0x7c7a62, 0x5b5f4c, 0x3f7348, 0x4a2e1e, 0xb98a56, 0x35251c, 0xf0c95a, 0xe6b53a, 0xc6cdd4, 0x8d97a1, 0x2e5a3a
fl = lambda k, P, c: k.add(P, [tuple(range(len(P)))], c, mt(c), jit=0)
# ---------- Kopf ----------
def kopf61(k, h=HH, c=B1, bart_=None, zopf=False, schnauz_=None):
    head(k, h, c, hairs=False); k.ball(c, (0, .5, -.03), (.086, .062, .064), 0, 0, (0, 0, 0)); bart_ and bart(k, c, bart_, .048); schnauz_ and schnauz(k, schnauz_ if schnauz_ != True else c)
    if zopf: k.rod(0x2b2624, (0, .5, -.085), (0, .37, -.11), .015, 4, .8); [k.ball(c, (s * .083, .505, .012), (.018, .026, .03), 0, 0, (0, 0, 0)) for s in (1, -1)]
def edel(k, y, z, s=.03, x=0., kn=0):
    """Edelweiß als Blüte wie in oesterreicher.py: zehn schmale Blätter, fünf lange und fünf kurze, aufrecht, große gelbe Mitte; kn = helle Köpfchen darin (nur auf Fahne und Schild)"""
    f = lambda a, r, d=0.: (x + math.sin(a) * r, y + math.cos(a) * r, z + d)
    for i in range(10): a = i / 10 * TAU; r = s * (1.08 if i % 2 == 0 else .8); k.add([f(0, 0), f(a + .23, r * .66), f(a, r), f(a - .23, r * .66)], [(0, 1, 2, 3)], WS if i % 2 == 0 else WS2, jit=0)
    k.add([f(i / 5 * TAU, s * .34, .003) for i in range(5)], [(4, 3, 2, 1, 0)], GOL, jit=0)
    for b in [i / kn * TAU for i in range(kn)]: u, v, q = x + math.sin(b) * s * .18, y + math.cos(b) * s * .18, s * .09; k.add([(u, v + q, z + .005), (u - q, v, z + .005), (u, v - q, z + .005), (u + q, v, z + .005)], [(0, 1, 2, 3)], 0xf8e08a, jit=0)
def strap(k, s, c, w=.03, y0=.4, y1=.235, o=.0, m=None, f=1., back=True):
    """Schulterriemen, der dicht am Leib über die Hüfte läuft und im Gürtel verschwindet (keine abstehenden Enden)"""
    P = [(.98, .408, 1.02), (.33, .355, 1.1), (-.4, .302, 1.1), (-1.2, .252, .98)]
    for q in (1, -1) if back else (1,):
        V = [(math.sin(s * a) * (.098 * f + .008 + o) * g, y, q * math.cos(a) * (.0745 * f + .008 + o) * g) for a, y, g in P]
        for i, (A, B) in enumerate(zip(V, V[1:])): h = lambda j: w * .6 if j < 3 else w * .38; fq(k, [(A[0], A[1] - h(i), A[2]), (B[0], B[1] - h(i + 1), B[2]), (B[0], B[1] + h(i + 1), B[2]), (A[0], A[1] + h(i), A[2])], ((A[0] + B[0]) / 2, 0, q * .07), c, m or mt(c), jit=.02)
def kron(k, y, z, s=.04, c=GOL): k.add([(x * s, y + v * s, z) for x, v in ((-.7, -.5), (.7, -.5), (1, .5), (.42, .05), (0, .8), (-.42, .05), (-1, .5))], [(0, 1, 3), (1, 2, 3), (0, 3, 5), (3, 4, 5), (0, 5, 6)], c, mt(c), jit=0)
def tirol(k, c=GRN, band=T, r=.15, h=HH, haar=B1, bart_=None, zier='bart', hoch=.115, schn=None):
    """Tirolerhut: hoher Kegelstumpf, breites Band, Gamsbart, Hahnenfedern oder Blumen"""
    n = 8 if zier == 'blume' else 9; kopf61(k, h, haar, bart_, False, schn); lat(k, [(r, .562), (.1, .55)], c, n, (0, 0, -.004)); k.add([(math.sin(i / n * TAU) * r, .559, math.cos(i / n * TAU) * r - .004) for i in range(n)], [tuple(range(n))[::-1]], tint(c, .7)); lat(k, [(.1, .552), (.097, .592), (.074, .552 + hoch), (0, .56 + hoch)], [band, c, tint(c, 1.1)], 7, (0, 0, -.004))
    if zier == 'bart': k.cone(GOL, (.085, .585, -.035), .016, .05, 4); lat(k, [(.008, 0), (.045, .1), (.03, .135), (0, .14)], [0x4a3626, 0x6b4c34, WS], 6, (.088, .61, -.04))
    elif zier == 'hahn': [two(k, [(.09, .58, -.02), (.12 + i * .012, .7, -.05 - i * .035), (.09 + i * .02, .74, -.12 - i * .03), (.1, .66, -.1 - i * .02)], [(0, 1, 2, 3)], cc, mt(cc)) for i, cc in enumerate((0x1f3d35, T, 0x2c2320))]
    elif zier == 'blume': [(k.st.append(k.st[-1] @ Matrix.Translation((0, 0, -.004)) @ Matrix.Rotation(.75, 4, 'Y')), edel(k, .59, .104, .044), k.st.pop())]
def raupe(k, c=T, h=HH, haar=B1, kappe=0x26221f, front=MSG, hoch=.13, schn=None, zopf=False):
    """Raupenhelm: Lederglocke mit Messingschild und Krone, darüber die dicke wollene Raupe von vorn nach hinten"""
    kopf61(k, h, haar, None, zopf, schn); glocke(k, [(.102, .54), (.104, .6), (.075, .66), (0, .675)], kappe, 8, cap=False); two(k, [(-.075, .552, .078), (.075, .552, .078), (.052, .54, .14), (-.052, .54, .14)], [(0, 1, 2, 3)], kappe); fl(k, [(-.066, .56, .098), (.066, .56, .098), (.05, .64, .09), (0, .675, .085), (-.05, .64, .09)], front); kron(k, .605, .108, .028, 0xb23a30 if front == MSG else GOL)
    k.tube(c, [(0, .62, .125), (0, .645 + hoch * .32, .11), (0, .645 + hoch * .5, .02), (0, .635 + hoch * .3, -.08), (0, .56 + hoch * .2, -.135)], [.024, .042, .052, .046, .024], 6, m=mt(c)); [k.rod(front, (s * .1, .555, .01), (s * .07, .465, .05), .011, 4) for s in (1, -1)]
def kaskett(k, c=0x26221f, front=T, h=HH, haar=B1, puschel=T, schn=None, zopf=True, zei='edel'):
    """Kaskett der Musketiere: niedrige schwarze Kappe, hochgeschlagener Frontschild in Spielerfarbe mit gelber Borte und Edelweiß"""
    kopf61(k, h, haar, None, zopf, schn); glocke(k, [(.1, .545), (.104, .61), (.08, .645), (0, .65)], c, 8, cap=False); V = [(-.095, .55, .075), (.095, .55, .075), (.098, .67, .07), (.05, .7, .078), (-.05, .7, .078), (-.098, .67, .07)]; two(k, [(x, y, z + .008) for x, y, z in V], [(0, 1, 2, 3, 4, 5)], MSG); fl(k, [(x * .86, .56 + (y - .55) * .86, z + .014) for x, y, z in V], front); edel(k, .622, .098, .04) if zei == 'edel' else kron(k, .622, .098, .036); puschel and k.ball(puschel, (.09, .71, .06), (.024, .04, .024), 0, 0, m=mt(puschel))
def baer(k, H=.86, c=FELL, blech_=MSG, beutel=T, h=HH, haar=0xeae4d6, schn=B1, busch_=None, w=1.):
    """Bärenfellmütze: sehr hoch und oben breiter, großes Messingblech mit Krone, hinten Beutel in Spielerfarbe mit weißer Quaste und Schnur"""
    kopf61(k, h, haar, None, True, schn); d = H - .55; lat(k, [(.1 * w, .535), (.122 * w, .575), (.128 * w, .55 + d * .45), (.137 * w, .55 + d * .78), (.095 * w, .55 + d * .97), (0, H + .006)], [c, tint(c, 1.15), c, tint(c, 1.25), c], 9, (0, 0, -.014), jit=.12)
    y = lambda t: .56 + d * t; fl(k, [(-.074 * w, y(.02), .121 * w), (.074 * w, y(.02), .121 * w), (.082 * w, y(.34), .128 * w), (.046 * w, y(.58), .134 * w), (0, y(.7), .136 * w), (-.046 * w, y(.58), .134 * w), (-.082 * w, y(.34), .128 * w)], blech_); kron(k, y(.32), .139 * w, .042 * w, 0xb23a30); fl(k, [(-.074 * w, y(.02), .124 * w), (.074 * w, y(.02), .124 * w), (.077 * w, y(.11), .129 * w), (-.077 * w, y(.11), .129 * w)], T)
    fl(k, [(.06 * w, y(.8), -.163 * w), (-.06 * w, y(.8), -.163 * w), (-.065 * w, y(.3), -.163 * w), (0, y(.14), -.163 * w), (.065 * w, y(.3), -.163 * w)][::-1], beutel); k.ball(WS, (0, y(.13), -.17 * w), .02, 0); k.tube(WS, [(-.12 * w, y(.66), .06), (-.05, y(.75), .13 * w), (.07 * w, y(.7), .115 * w)], .009, 3); busch_ and k.ball(busch_, (-.125 * w, y(.8), .02), (.026, .09, .026), 0, 0, m=mt(busch_))
def eisenhut61(k, c=STL2, band=T, h=HH, haar=B1, bart_=None): kopf61(k, h, haar, bart_); lat(k, [(.155, .545), (.1, .575), (.096, .62), (.06, .66), (0, .675)], [c, band, c, tint(c, 1.1)], 9, (0, 0, -.006), cap=False); k.add([(math.sin(i / 9 * TAU) * .155, .543, math.cos(i / 9 * TAU) * .155 - .006) for i in range(9)], [tuple(range(9))[::-1]], tint(c, .7)); two(k, [(-.007, .6, .096), (.007, .6, .096), (.004, .67, .02), (-.004, .67, .02)], [(0, 1, 2, 3)], tint(c, 1.1))
def federbarett(k, c=T, h=HH, haar=B1, bart_=.05, F=(WS, T, WS)):
    """Landsknechtsbarett: breite geschlitzte Scheibe mit Straußenfedern"""
    kopf61(k, h, haar, bart_); lat(k, [(.092, .552), (.17, .582), (.165, .602), (.07, .622), (0, .625)], [tint(WS, .95), c, c, c], 10, (.01, 0, -.01)); [k.beam(WS, (.01 + math.sin(a) * .1, .617, math.cos(a) * .1 - .01), (.01 + math.sin(a) * .16, .604, math.cos(a) * .16 - .01), .02, .008, 0) for a in (0, 1.05, 2.1, 3.15, 4.2, 5.25)]; federn(k, F, .605, .1, .2)
def riffelhelm(k, c=STL1, F=(T, WS, T), visier=True, h=HH, haar=B1, gold=True):
    """Geriffelter Helm mit Kamm und spitzem Visier, Federbusch"""
    kopf61(k, h, haar); glocke(k, [(.1, .47), (.106, .54), (.1, .61), (.06, .66), (0, .672)], [c, tint(c, 1.06), c, tint(c, 1.1)], 8, cap=False); [two(k, [(x - .005, .6, .1 - abs(x) * .5), (x + .005, .6, .1 - abs(x) * .5), (x * .6 + .005, .668, -.0), (x * .6 - .005, .668, -.0)], [(0, 1, 2, 3)], tint(c, .72)) for x in (-.04, 0, .04)]
    if visier: k.add([(-.095, .56, .045), (.095, .56, .045), (0, .55, .15), (-.09, .47, .045), (.09, .47, .045), (0, .475, .12)], [(3, 5, 2, 0), (5, 4, 1, 2), (0, 2, 1)], tint(c, .92)); [k.add([(s * .012, .53, .143), (s * .075, .533, .072), (s * .075, .52, .072), (s * .012, .515, .14)], [(0, 1, 2, 3)[::1 if s < 0 else -1]], 0x1c1917, jit=0) for s in (1, -1)]
    gold and lat(k, [(.111, .468), (.109, .488)], GOL, 8, (0, 0, -.004), PI / 8, cap=False); F and federn(k, F, .65, .045, .2)
def kapuze61(k, c=T, saum=LOD2, h=HB, haar=B3, bart_=.05): kopf61(k, h, haar, bart_); nackentuch(k, c, .6, .2, .092, .135, .03, 6, .66); lat(k, [(.1, .57), (.092, .62), (.055, .66), (0, .7)], c, 8, (0, 0, -.018), PI / 8, cap=False); kragen(k, c, .152, .34, .44, 8, saum)
def postkappe(k): kopf61(k, HB, B4, None, False, True); lat(k, [(.1, .545), (.104, .58), (.108, .7), (0, .705)], [T, 0x26221f, 0x26221f], 8, (0, 0, -.006)); two(k, [(-.07, .555, .085), (.07, .555, .085), (.05, .545, .14), (-.05, .545, .14)], [(0, 1, 2, 3)], 0x26221f); kron(k, .645, .106, .034); k.ball(WS, (0, .74, .06), (.022, .06, .022), 0, 0)
def zweispitz(k, c=0x26221f, trim=GOL, h=HH, haar=B5, F=(T, WS)):
    """Zweispitz quer, mit Borte und Federn"""
    kopf61(k, h, haar, None, True, True); lat(k, [(.098, .55), (.09, .62), (0, .635)], c, 8, (0, 0, -.006), cap=False); P = [(-.2, .575), (-.1, .56), (0, .555), (.1, .56), (.2, .575), (.13, .665), (0, .7), (-.13, .665)]
    for z in (.082, -.09): two(k, [(x, y, z * (1 - abs(x) * 3.6)) for x, y in P], [(0, 1, 7), (1, 2, 6, 7), (2, 3, 5, 6), (3, 4, 5)], c); e = 1 if z > 0 else -1; [fq(k, [(x0, y0, z * (1 - abs(x0) * 3.6) + e * .003), (x1, y1, z * (1 - abs(x1) * 3.6) + e * .003), (x1 * .94, y1 - .016, z * (1 - abs(x1) * 3.6) + e * .003), (x0 * .94, y0 - .016, z * (1 - abs(x0) * 3.6) + e * .003)], (0, 0, e), trim, 'v', jit=.02) for (x0, y0), (x1, y1) in zip(P[4:8], P[5:8] + P[:1])]
    [k.ball(q, (.055 - i * .03, .715 + .03 * (1 - i), .03 - i * .05), (.03, .05, .045), 0, 0, m=mt(q)) for i, q in enumerate(F)]
def stirntuch(k): kopf61(k, HG, B1); lat(k, [(.1, .55), (.104, .59), (.07, .635), (0, .645)], [T, WS, WS], 8, (0, 0, -.01), cap=False); two(k, [(-.05, .59, -.1), (.05, .59, -.1), (.07, .43, -.13), (-.07, .43, -.13)], [(0, 1, 2, 3)], WS); k.ball(B1, (0, .5, -.09), .04, 0)
# ---------- Rumpf ----------
def rock61(k, w=1.04, lang=.075, kn=MSG, wes=WS, gurt=WS, breit=1., c=WS):
    """Weißer Rock: breite Rabatten über der Brust, Kragen, Schulterklappen und Schöße in Spielerfarbe, vorn weiße Schoßteile, zwei Knopfreihen"""
    wams(k, c, None, c, w, gurt); lat(k, [(.152 * w, lang), (.13 * w, .16), (.1 * w, .24)], T, 8, s=(1, 1, .86), cap=False, m='t')
    for z in (1, -1): V = [(-.05 * w, lang - .003, z * .1375 * w), (.05 * w, lang - .003, z * .1375 * w), (.036 * w, .2, z * .1085 * w), (-.036 * w, .2, z * .1085 * w)]; k.add(V, [(0, 1, 2, 3) if z > 0 else (3, 2, 1, 0)], c, jit=0)
    for s in (1, -1):
        o = (lambda f: f if s > 0 else f[::-1]); k.add([(s * .012 * w, .252, .0895 * w), (s * .05 * w, .252, .083 * w), (s * .078 * w * breit, .345, .0745 * w), (s * .07 * w * breit, .408, .064 * w), (s * .02 * w, .414, .081 * w)], [o((0, 1, 2, 3, 4))], T, 't', jit=0)
        [k.add([(s * q * w - .008, y, zz * w), (s * q * w + .008, y, zz * w), (s * q * w + .008, y + .014, zz * w), (s * q * w - .008, y + .014, zz * w)], [(0, 1, 2, 3)], kn, jit=0) for y, q, zz in ((.27, .034, .0895), (.312, .042, .087), (.355, .05, .0845))]; k.beam(T, (s * .055, .428, 0), (s * .125 * w, .412, 0), .055, .014, 0, 't')
    k.add([(-.01 * w, .245, .0915 * w), (.01 * w, .245, .0915 * w), (.016 * w, .414, .084 * w), (-.016 * w, .414, .084 * w)], [(0, 1, 2, 3)], wes, mt(wes), jit=0); lat(k, [(.082 * w, .4), (.062, .454)], T, 8, s=(1, 1, .84), cap=False, m='t')
    k.add([(.055 * w, .285, -.083 * w), (-.055 * w, .285, -.083 * w), (-.075 * w, .405, -.071 * w), (.075 * w, .405, -.071 * w)], [(0, 1, 2, 3)], T, 't', jit=0)      # Rückenteil in Spielerfarbe: von oben hinten erkennbar
def kreuz61(k, w=1., s_=(1, -1)): [strap(k, s, WS2, .026, .405, .205, .006 + .09 * (w - 1) + .003 * s, f=w) for s in s_]; len(s_) > 1 and k.box(MSG, (0, .318, .104 * w), (.03, .03, .008), b=0)
def patro(k, c=0x26221f, s=-1): k.box(c, (s * .115, .16, -.05), (.06, .08, .1), b=0); k.box(MSG, (s * .147, .165, -.05), (.006, .034, .044), b=0)
def janker(k, c=LOD, auf=T, w=1., gurt=DLE, lang=.11, hemd=WS):
    """Lodenjoppe, vorn offen über dem Leinenhemd, Aufschläge und Saum in Spielerfarbe"""
    wams(k, c, None, c, w, gurt); lat(k, [(.142 * w, lang), (.126 * w, .17), (.1 * w, .235)], c, 8, s=(1, 1, .84), cap=False, m=mt(c)); lat(k, [(.1455 * w, lang - .004), (.139 * w, lang + .026)], auf, 8, s=(1, 1, .84), cap=False, m=mt(auf)); k.add([(-.02, .25, .0895 * w), (.02, .25, .0895 * w), (.032, .43, .075 * w), (-.032, .43, .075 * w)], [(0, 1, 2, 3)], hemd, jit=0); [k.add([(s * .02, .25, .091 * w), (s * .042, .25, .087 * w), (s * .062, .42, .066 * w), (s * .032, .43, .077 * w)], [(0, 1, 2, 3)[::s]], auf, mt(auf), jit=0) for s in (1, -1)]
def hosentraeger(k, c=GRN, hemd=WS, hose_=DLE, w=1., brust_=True):
    """Leinenhemd mit breiten Hosenträgern, Bruststeg mit Edelweiß, bestickter Leibgurt"""
    wams(k, hemd, None, hose_, w, GRN); lat(k, [(.118 * w, .13), (.112 * w, .17), (.1 * w, .235)], hose_, 8, s=(1, 1, .84), cap=False, m=mt(hose_)); lat(k, [(.111 * w, .205), (.112 * w, .25)], c, 8, s=(1, 1, .8), cap=False, m=mt(c)); [(k.add([(s * .036, .25, .093 * w), (s * .068, .25, .084 * w), (s * .074, .415, .066 * w), (s * .042, .415, .08 * w)], [(0, 1, 2, 3)[::s]], c, mt(c), jit=0), k.add([(s * .014, .25, -.092 * w), (s * .046, .25, -.09 * w), (s * .074, .415, -.067 * w), (s * .042, .415, -.08 * w)], [(3, 2, 1, 0)[::s]], c, mt(c), jit=0), k.add([(s * .042, .415, .08 * w), (s * .074, .415, .067 * w), (s * .04, .452, .02), (s * .078, .438, .02), (s * .04, .452, -.02), (s * .078, .438, -.02), (s * .042, .415, -.081 * w), (s * .074, .415, -.068 * w)], [(0, 1, 3, 2)[::s], (2, 3, 5, 4)[::s], (4, 5, 7, 6)[::s]], c, mt(c), jit=0)) for s in (1, -1)]
    if brust_: k.box(c, (0, .335, .089 * w), (.12, .042, .012), b=0, m=mt(c)); edel(k, .335, .097 * w, .026)
def riffel(k, c=STL1, w=1.06, arm_=True, schoss=True):
    """Geriffelter Harnisch: kugelige Brust mit fächerförmigen Rillen, breite Schultern, Beintaschen, Goldrand"""
    lat(k, [(.1 * w, .225), (.12 * w, .285), (.116 * w, .36), (.062, .425)], [c, tint(c, 1.07), c], 8, ph=PI / 8, s=(1, 1, .9), cap=False); [k.add([(x * .4 - .005, .24, .104 * w), (x * .4 + .005, .24, .104 * w), (x + .005, .385, (.1 - abs(x) * .3) * w), (x - .005, .385, (.1 - abs(x) * .3) * w)], [(0, 1, 2, 3)], tint(c, .68), jit=0) for x in (-.05, -.025, 0, .025, .05)]; lat(k, [(.103 * w, .222), (.105 * w, .245)], GOL, 8, ph=PI / 8, s=(1, 1, .9), cap=False)
    schoss and lappen(k, tint(c, .92), 6, w, .085, -.004, .23); arm_ and [k.ball(c, (s * .112 * w, .41, 0), (.066, .046, .074), 0, 0, (0, 0, 0)) for s in (1, -1)]
def rockschoss(k, w=1.04, y=.1, c2=WS, zack=True):
    """Waffenrock unter dem Harnisch: Spielerfarbe, gezackter Saum"""
    wams(k, T, None, T, w, DLE); lat(k, [(.15 * w, y), (.13 * w, .17), (.1 * w, .24)], T, 9, s=(1, 1, .86), cap=False, m='t'); zack and [two(k, [(math.sin(a - .26) * .152 * w, y + .004, math.cos(a - .26) * .131 * w), (math.sin(a + .26) * .152 * w, y + .004, math.cos(a + .26) * .131 * w), (math.sin(a) * .155 * w, y - .04, math.cos(a) * .134 * w)], [(0, 1, 2)], c2 if i % 2 else T, mt(c2 if i % 2 else T)) for i, a in enumerate([q / 10 * TAU for q in range(10)])]
# ---------- Beine ----------
bn = lambda c, s=DLE, w=1., wd=None: lambda k: hose(k, c, s, w, wd)
GAM = lambda w=1.03: bn(WS, 0x26221f, w, 0x26221f)
def lederhose(h=HH, strumpf=WS, c=DLE):
    """Kurze Lederhose, bloßes Knie, Strumpf mit Rand in Spielerfarbe, Haferlschuh"""
    def f(k):
        for i, s in enumerate((1, -1)):
            with k.part(f'leg{i}', (s * .052, HIP, 0)): k.rod(c, (0, -.06, 0), (0, .015, 0), .056, 5, .92); k.rod(h, (0, -.1, 0), (0, -.05, 0), .036, 5, 1.); k.rod(strumpf, (0, -.17, 0), (0, -.09, 0), .036, 5, 1.12); lat(k, [(.043, -.096), (.043, -.074)], T, 5, cap=False, m='t'); k.box(0x3a2a20, (0, -.19, .016), (.066, .045, .115), b=0)
    return f
# ---------- Schilde, Waffen, Beiwerk ----------
SCH = [(-.1, .13), (-.108, .02), (-.075, -.09), (0, -.155), (.075, -.09), (.108, .02), (.1, .13)]
def kronschild(k, p, ry, s=1., c=T, rand=WS, zei='krone'):
    """Geschweifter Schild in Spielerfarbe mit Krone oder Edelweiß"""
    form(k, p, ry, [(x * s, y * s) for x, y in SCH], c, rand, 1.12, .026)
    with k.at(p, ry): kron(k, .01, .034, .062 * s) if zei == 'krone' else edel(k, .01, .034, .08 * s, 0., 5)
def setztartsche(k, p, ry): form(k, (p[0], p[1] - .03, p[2] + .02), ry, [(-.1, .17), (-.105, -.17), (0, -.2), (.105, -.17), (.1, .17), (0, .2)], T, GOL, 1.1, .032); [(k.st.append(k.st[-1] @ Matrix.Translation(p) @ Matrix.Rotation(ry, 4, 'Y')), edel(k, .0, .056, .08, 0., 5), k.st.pop())]
def partisane(k, H, L=1.05, low=-.26, lean=.1, s=1.):
    """Partisane: breites Blatt mit zwei Ohren, Quaste in Spielerfarbe"""
    b, a = schaft(k, H, L, low, HIR, .0135, lean); klinge_(k, b, a, [(-.014, -.06), (.014, -.06), (.02, -.02 * s), (.085 * s, .01 * s), (.04 * s, .05 * s), (.036 * s, .1 * s), (0, .24 * s), (-.036 * s, .1 * s), (-.04 * s, .05 * s), (-.085 * s, .01 * s), (-.02, -.02 * s)], 0xdde2e8, .014); k.cyl(T, (b[0], b[1] - .1, b[2] - .1 * lean), .03, .06, 5, .5, m='t')
def sense(k, H):
    """Gerade geschmiedete Kriegssense des Landsturms"""
    b, a = schaft(k, H, .9, -.24, HIR, .0135, .12); klinge_(k, b, a, [(-.012, -.1), (.014, -.1), (.03, .0), (.045, .14), (.02, .3), (.0, .2), (-.01, .05)], 0xdde2e8, .012); k.cyl(DLE, (b[0], b[1] - .06, b[2] - .008), .02, .07, 5)
def langspiess(k, H, L=1.5): b, a = schaft(k, H, L, -.26, HIR, .0125, .14); klinge_(k, b, a, [(-.011, -.05), (.011, -.05), (.026, .02), (0, .15), (-.026, .02)], 0xdde2e8, .013); two(k, [(b[0], b[1] - .06, b[2] - .01), (b[0], b[1] - .06, b[2] - .24), (b[0], b[1] - .12, b[2] - .17), (b[0], b[1] - .2, b[2] - .24), (b[0], b[1] - .21, b[2] - .03)], [(0, 1, 2, 4), (2, 3, 4)], T, 't')
def pallasch61(k, H, L=.5): swordw(k, H, L, .037, 0xdde2e8, GOL, .5)
def schwert61(k, H, L=.4): swordw(k, H, L, .036, 0xdde2e8, GOL, .5)
def bihaender(k, H, L=.62): swordw(k, H, L, .042, 0xdde2e8, GOL, .3); [k.cyl(DLE, (H[0], H[1] + .0, H[2]), .02, .05, 5)]
def lanze61(k, H, L=1.45, low=-.42, r=.018):
    """Turnierlanze, spiralig in Spielerfarbe und Weiß gewickelt"""
    lean = .16; q = lambda t: (H[0], H[1] + low + L * t, H[2] + (low + L * t) * lean); n = 5; [lat(k, [(r * (1.15 - .6 * i / n), i / n * L), (r * (1.15 - .6 * (i + 1) / n), (i + 1) / n * L)], T if i % 2 == 0 else WS, 5, q(0), rx=math.atan(lean), cap=False, m='t' if i % 2 == 0 else 'v') for i in range(n)]; k.cone(0xdde2e8, q(1), .02, .12, 4, (math.atan(lean), 0, 0)); k.cone(GOL, q((-low - .07) / L), .05, .08, 7, (math.atan(lean), 0, 0))
def posthorn(k, H):
    """Gewundenes Posthorn mit Quaste"""
    x, y, z = H; k.tube(MSG, [(x - .015, y + .06, z - .03), (x + .02, y + .03, z + .01), (x + .07, y - .02, z + .03), (x + .1, y + .04, z + .03), (x + .05, y + .08, z + .035), (x + .02, y + .02, z + .05), (x + .08, y - .03, z + .075), (x + .15, y - .0, z + .1)], [.009, .011, .013, .014, .015, .017, .021, .045], 5); k.cone(T, (x + .06, y - .03, z + .03), .022, -.08, 4, m='t')
def stab61(k, H): x, y, z = stab_(k, H, .62, c=HIR); licht(k, (x, y + .05, z)); [k.tube(GRN, [(x, y - .24 + i * .1, z), (x + .03 * (1 if i % 2 else -1), y - .19 + i * .1, z + .02), (x, y - .14 + i * .1, z)], .009, 3) for i in range(2)]; k.cyl(T, (x, y - .02, z), .022, .035, 5, m='t')
def arztkoffer(k, H): k.box(DLE, (H[0], H[1] - .06, H[2] + .03), (.12, .085, .06), b=0); k.box(WS, (H[0], H[1] - .06, H[2] + .062), (.05, .05, .004), b=0); edel(k, H[1] - .06, H[2] + .066, .02, H[0])
def fahne61t(k, H):
    """Truppenfahne: hängt vom Querarm, Spielerfarbe mit gelber Borte, zwei Zungen, Edelweiß"""
    x, y, z = mast_(k, H, 1.24, c=WS, knauf=GOL); y -= .07; k.rod(DLE, (x - .04, y, z), (x + .42, y, z), .012, 3); k.cone(GOL, (x + .425, y, z), .02, .05, 4, (0, 0, -PI / 2)); a, w, h = x + .035, .36, .56; Z = (.0, .03, -.01); Y = (0, .28, .46); V = [(a + u * w, y - Y[i], z + Z[i]) for i in range(3) for u in (0, 1)]; two(k, V, [(0, 2, 3, 1), (2, 4, 5, 3)], T, 't'); [two(k, [(a + u * w, y - Y[2], z + Z[2]), (a + (u + .5) * w, y - Y[2], z + Z[2]), (a + (u + .25) * w, y - h - .04, z + .02)], [(0, 1, 2)], T, 't') for u in (0, .5)]
    for e in (.006, -.006): [k.add([(a + u * w, y - Y[i], z + Z[i] + e), (a + (u + .1) * w, y - Y[i], z + Z[i] + e), (a + (u + .1) * w, y - Y[i + 1], z + Z[i + 1] + e), (a + u * w, y - Y[i + 1], z + Z[i + 1] + e)], [(3, 2, 1, 0) if e > 0 else (0, 1, 2, 3)], GOL, jit=0) for u in (0, .9) for i in range(2)]; k.st.append(k.st[-1] @ Matrix.Translation((a + w / 2, y - .148, z + .0159)) @ Matrix.Rotation(-math.atan(.107), 4, 'X') @ Matrix.Translation((0, 0, e * 1.5)) @ Matrix.Rotation(0 if e > 0 else PI, 4, 'Y')); edel(k, 0, 0, .115, 0., 3); k.st.pop()
def korb61(k):
    """Kraxe: Tragegestell mit Käselaib, Brot und Enzianflasche"""
    [k.rod(HIR, (s * .08, .12, -.12), (s * .09, .47, -.12), .012, 4) for s in (1, -1)]; k.box(HIR, (0, .13, -.17), (.19, .02, .12), b=0); k.box(HIR, (0, .3, -.17), (.19, .02, .12), b=0); k.cyl(0xe8c05a, (0, .19, -.17), .075, .07, 8); k.box(T, (-.03, .36, -.17), (.11, .09, .09), b=0, m='t'); k.cyl(0x4f7f5a, (.055, .36, -.17), .028, .1, 6, .6)
def ranzen(k, c=0x7a5636, rolle=T): k.box(c, (0, .295, -.13), (.16, .14, .075), b=0); k.box(tint(c, 1.25), (0, .335, -.135), (.165, .06, .08), b=0); rolle and k.rod(rolle, (-.1, .4, -.13), (.1, .4, -.13), .036, 6, m=mt(rolle))
def umhang61(k, c=T, l=.33, w=.13, kr=None, z=-.075): cape(k, c, mt(c), l, w, flare=1.4, z=z); kr and kragen(k, kr, .15, .35, .445, 8)
# ---------- Pferd ----------
def schabrack61(k, saum=WS, zei='krone'):
    """Eckige Satteldecke: Rechteck hinter dem Sattel in Spielerfarbe, Borte ringsum innen, Zeichen in der hinteren Ecke, Pistolenhalfter"""
    k.st.append(k.st[-1] @ Matrix.Diagonal((1, 1.055, 1, 1))); decke(k, [(-.335, .118), (-.24, .145), (-.1, .138), (.0, .13), (.12, .13)], .215, T, saum, None); k.st.pop()
    for s in (1, -1):
        k.st.append(k.st[-1] @ Matrix.Translation((s * .184, .33, -.19)) @ Matrix.Rotation(s * PI / 2, 4, 'Y')); (kron if zei == 'krone' else edel)(k, 0, .004, .052); k.st.pop(); k.rod(DLE, (s * .13, .55, .16), (s * .165, .4, .19), .03, 5, .75); k.cyl(saum, (s * .134, .54, .162), .034, .03, 5)
def ross61(k, c=0x6d4226, mane=0x1f1712, lang=False, saum=WS, zei='krone', **kw):
    """Kräftiges Pferd; lang = Rossdecke bis über die Hinterhand"""
    pferd(k, c, mane, **{**dict(maehne='lang', dick=1.08), **kw}); schabrack61(k, saum, zei) if lang else decke(k, [(-.24, .135), (-.08, .115), (.12, .122)], .3, T, saum, None); zaum(k, DLE, MSG); return SY
def turnierross(k):
    """Schimmel in langer Rossdecke, geriffelte Stirn mit Dorn"""
    pferd(k, 0x4a3022, 0x17110e, maehne='kurz', dick=1.08); decke(k, LANG, .2, T, WS); brust(k, T, .2); rossstirn(k, STL1, GOL); zaum(k, DLE, MSG)
    for s in (1, -1): k.st.append(k.st[-1] @ Matrix.Translation((s * .183, .34, -.2)) @ Matrix.Rotation(s * PI / 2, 4, 'Y')); kron(k, 0, .003, .062); k.st.pop()
    return SY
AS = lambda c=WS, z=T, w=1., f=None, haut=None, b=1.14: a_(c, f, w, z and stulpe(z, b, .38, .72), haut)
V61 = Volk(61, HH,
    bein={'*': GAM(), 'worker': lederhose(HB), 'worker_1': bn(0x5a4a3a, DLE, 1.02, WS), 'spear': bn(HIR, DLE, 1.02, WS), 'spear_1': lambda k: hose(k, T, DLE, 1.16, WS), 'sword': bn(LOD2, DLE, 1.), 'sword_1': bn(STL1, STL2, 1.06, STL1), 'archer': lederhose(HH, LOD), 'archer_1': bn(GRN, DLE, 1., DLE), 'xbow': lederhose(HD), 'healer': bn(0x4a4640, 0x26221f, 1., WS), 'banner': bn(WS, 0x26221f, 1.05, 0x26221f), 'gunner': bn(0x7a5a40, DLE, 1.03, 0x26221f), 'musk': GAM(), 'skirm': lederhose(HB), 'gren': GAM(1.07), 'keg': bn(0x7a5a40, DLE, 1.05)},
    arm={'*': AS(), 'worker': a_(WS, None, 1.04, stulpe(WS2, 1.12), HB), 'worker_1': AS(WS, T, 1., None, HG), 'scout': a_(MSG, None, 1., stulpe(T, 1.1), HB), 'spear': a_(LOD, None, 1., stulpe(T, 1.1), HD), 'spear_1': lambda k: a_(T, None, 1.22, stulpe(WS, .98), HB)(k), 'sword': a_(T, None, 1., stulpe(STL2, 1.08)), 'sword_1': a_(STL1, None, 1.06, stulpe(GOL, .98)), 'archer': a_(LOD, None, 1., stulpe(T, 1.1)), 'archer_1': a_(T, DLE, 1., stulpe(DLE, 1.08), HB), 'xbow': a_(WS, None, 1.06, None, HD), 'healer': a_(0x4a4640, None, 1., stulpe(T, 1.12), HG), 'banner': AS(WS, T, 1.04, None, HH, 1.2), 'knight': a_(STL1, None, 1.06, stulpe(GOL, .98)), 'rider': AS(WS, T, 1., None, HB), 'rider_1': AS(T, WS, 1.02),
         'gunner': a_(0x8a6242, None, 1.02, stulpe(T, 1.14), HB), 'skirm': a_(WS, None, 1.06, stulpe(WS2, 1.1), HB), 'gren': AS(WS, T, 1.05, None, HH, 1.2), 'keg': a_(WS, None, 1.06, stulpe(T, 1.1), HD), 'drag': AS(T, WS, 1.02, WS, HH)},
    rumpf={'*': lambda k: rock61(k), 'worker': lambda k: (hosentraeger(k, T), ausschnitt(k)), 'worker_1': lambda k: (janker(k, T, WS, 1.02), schuerze(k, GRN, .13, .18, .085, .118)), 'scout': lambda k: (wams(k, MSG, None, MSG, .99, DLE), lat(k, [(.142, .11), (.126, .17), (.1, .235)], T, 8, s=(1, 1, .84), cap=False, m='t'), strap(k, -1, WS, .022)), 'spear': lambda k: (janker(k, LOD, T, 1.02), dolch(k)),
           'spear_1': lambda k: (rockschoss(k, 1.05, .12), riffel(k, STL2, 1.0, False, False), katzbalger(k), [k.ball(WS, (s * .118, .405, 0), (.058, .05, .062), 0, 0) for s in (1, -1)]), 'sword': lambda k: (rockschoss(k, 1.02, .1), kragen(k, STL2, .15, .345, .445, 8), kron(k, .3, .097, .042)), 'sword_1': lambda k: (rockschoss(k, 1.06, .1), riffel(k, STL1, 1.05)), 'archer': lambda k: (janker(k, LOD2, T, .98), strap(k, -1, DLE, .022)), 'archer_1': lambda k: (rockschoss(k, 1., .09, GRN), strap(k, -1, DLE, .024, y1=.205, o=.004)),
           'xbow': lambda k: (hosentraeger(k, T, brust_=False), koecher27(k, 2)), 'healer': lambda k: (wams(k, 0x4a4640, None, T, 1.02, DLE), lat(k, [(.146, .06), (.128, .16), (.1, .235)], T, 8, s=(1, 1, .84), cap=False, m='t'), schuerze(k, WS, .14, .2, .07, .132), k.box(WS, (0, .345, .088), (.1, .1, .01), b=0), edel(k, .35, .096, .036)), 'banner': lambda k: (rock61(k, 1.04, .07, gurt=GOL), strap(k, 1, GOL, .038, y1=.205, o=.008, f=1.04)),
           'knight': lambda k: (rockschoss(k, 1.05, .12, WS, False), riffel(k, STL1, 1.07, True, False)), 'rider': lambda k: (rock61(k, 1., .12), strap(k, 1, WS2, .026, y1=.205, o=.006)), 'rider_1': lambda k: (rock61(k, 1.03, .12, STL1, WS, DLE, 1., T), [k.add([(s * .02, .26, .097), (s * .05, .26, .09), (s * .068, .4, .074), (s * .024, .41, .09)], [(0, 1, 2, 3)[::s]], WS, jit=0) for s in (1, -1)], strap(k, -1, WS2, .024, y1=.205, o=.008)),
           'gunner': lambda k: (rock61(k, 1.03, .08, MSG, 0x8a6242, DLE, 1., 0x8a6242), strap(k, 1, WS2, .03, y1=.205, o=.006, f=1.03), tasche(k, DLE, -1)), 'musk': lambda k: (rock61(k, 1.03), kreuz61(k, 1.03), patro(k)), 'skirm': lambda k: (hosentraeger(k, GRN), horn_(k)), 'gren': lambda k: (rock61(k, 1.06), strap(k, 1, WS2, .036, y1=.205, o=.008, f=1.06), patro(k), k.cyl(MSG, (-.03, .36, .1), .014, .045, 5)),
           'drag': lambda k: (rock61(k, 1.02, .12, STL1, HIR, WS, 1., T), strap(k, 1, WS2, .03, y1=.205, o=.008), [k.add([(s * .02, .26, .096), (s * .045, .26, .091), (s * .05, .4, .078), (s * .022, .41, .089)], [(0, 1, 2, 3)[::s]], WS, jit=0) for s in (1, -1)]), 'keg': lambda k: (hosentraeger(k, T, WS, 0x7a5a40, 1.05, False), schuerze(k, HIR, .15, .26, .07, .122), k.box(HIR, (0, .35, .093), (.11, .1, .012), b=0))},
    kopf={'*': lambda k: kaskett(k), 'worker': lambda k: tirol(k, 0x8a7a52, T, .155, HB, B4, .045), 'worker_1': lambda k: tirol(k, 0x4a4a3a, T, .15, HG, B2, None, 'blume', .09), 'scout': postkappe, 'spear': lambda k: eisenhut61(k, STL2, T, HD, B3, .045), 'spear_1': lambda k: federbarett(k, T, HB, B4, .06), 'sword': lambda k: (kopf61(k, HH, B2), glocke(k, [(.104, .5), (.105, .57), (.078, .635), (0, .69)], STL2, 8, cap=False), lat(k, [(.109, .555), (.108, .582)], T, 8, (0, 0, -.004), PI / 8, cap=False), nackentuch(k, STL2, .54, .12, .1, .135, .02, 6, .75)), 'sword_1': lambda k: riffelhelm(k, STL1, (T, WS, T)),
          'archer': lambda k: tirol(k, GRN, T, .15, HH, B1, None, 'hahn', .11), 'archer_1': kapuze61, 'xbow': lambda k: tirol(k, EDG, T, .175, HD, B3, None, 'blume', .08), 'healer': stirntuch, 'banner': lambda k: zweispitz(k, F=(T,)), 'knight': lambda k: riffelhelm(k, STL1, (T, WS, T)), 'rider': lambda k: raupe(k, T, HB, B1, schn=True), 'rider_1': lambda k: tschapka61(k), 'gunner': lambda k: (kopf61(k, HB, B3, None, True, True), krempe(k, .56, .15, 0x2b2623, MSG, .08, .098, None, 9, .02), k.ball(T, (.08, .635, .03), (.028, .06, .028), 0, 0, m='t')),
          'musk': lambda k: kaskett(k), 'skirm': lambda k: tirol(k, GRN, T, .185, HB, B1, .05, 'hahn', .085), 'gren': lambda k: baer(k), 'drag': lambda k: (dreispitz(k, WS, None, 0xefe9dc), k.ball(T, (.08, .67, .04), (.026, .07, .026), 0, 0, m='t')), 'keg': lambda k: (kopf61(k, HD, B3, .055), lat(k, [(.102, .55), (.104, .59), (.07, .63), (0, .64)], [T, HIR, HIR], 8, (0, 0, -.006), cap=False))},
    ruecken={'*': lambda k: None, 'worker': korb61, 'worker_1': lambda k: (lat(k, [(.075, .16), (.105, .36), (.11, .38)], HIR, 8, (0, 0, -.155), cap=0x4a3626), [k.ball(c, (x, .4, -.155 + z), .042, 0, m=mt(c)) for x, z, c in ((-.045, .02, 0xd8433f), (.045, .02, 0x7fae5a), (0, -.045, T), (0, .04, 0xe8c05a))]), 'scout': lambda k: umhang61(k, T, .27, .115), 'spear': lambda k: deckenrolle(k, T), 'spear_1': lambda k: None, 'sword': lambda k: umhang61(k, T, .28, .12), 'sword_1': lambda k: umhang61(k, T, .32, .13, None, -.112), 'archer': lambda k: pfeile28(k, 3), 'archer_1': lambda k: pfeile28(k, 5), 'knight': lambda k: cape(k, T, 't', .26, .13, flare=1.5, z=-.115),
             'banner': lambda k: None, 'musk': lambda k: ranzen(k), 'skirm': lambda k: ranzen(k, LOD2, None), 'gren': lambda k: ranzen(k, FELL), 'gunner': lambda k: (k.rod(HIR, (-.09, .13, -.11), (.09, .52, -.14), .012, 4), k.cyl(0xb9a98a, (.095, .535, -.142), .032, .08, 6, 1, (0, 0, -.43)))},
    schild={'*': lambda k, p, ry: kronschild(k, p, ry, .9), 'spear': lambda k, p, ry: kronschild(k, p, -.35, 1.05, T, HIR, 'edel'), 'spear_1': lambda k, p, ry: setztartsche(k, p, -.3), 'sword': lambda k, p, ry: kronschild(k, p, -.35, 1.12), 'sword_1': lambda k, p, ry: rund(k, p, -.3, .115, (T, STL1), GOL, GOL, 10, .035, 1.12), 'knight': lambda k, p, ry: kronschild(k, p, ry, 1.05, T, GOL), 'rider': lambda k, p, ry: None, 'rider_1': lambda k, p, ry: None},
    speer={'*': sense, 'spear_1': langspiess, 'rider': pallasch61, 'rider_1': lambda k, H: ulanlanze61(k, H)}, klinge={'*': schwert61, 'sword_1': lambda k, H: schwert61(k, H, .5)}, lanze=lanze61,
    bogen={'*': dict(L=.31, wood=HIR, tip=T, rec=False), 'archer_1': dict(L=.36, wood=0x5a3420, tip=GOL, rec=False)}, armbrust=armbrust27, signal=posthorn, stab=stab61, linke={'healer': arztkoffer, '*': lambda k, H: None}, fahne=fahne61t, bombe=bombe27,
    gewehr={'gunner': dict(L=.5, r=.03, lunte=True, stock=0x7a4a28, metal=0xc08a3c), 'musk': dict(L=.8, r=.0145, stock=0x6b4028, bay=True), 'skirm': dict(L=.74, r=.017, stock=0x9a5f30), 'drag': dict(L=.46, r=.016, stock=0x6b4028)},
    fass=lambda k: (lat(k, [(.075, 0), (.118, .05), (.126, .11), (.118, .17), (.075, .22)], [HIR, T, T, HIR], 9, cap=0x2a1c18), funke(k, LUNTE)),
    ross={'*': ross61, 'scout': lambda k: ross61(k, 0xc08a50, 0xf0e2c4), 'rider': lambda k: ross61(k, 0x7a4626, 0x231712, blesse=WS), 'rider_1': lambda k: ross61(k, 0x9a9690, 0x5a5650, sock=WS2), 'knight': turnierross, 'drag': lambda k: ross61(k, 0x4a3226, 0x17110e, True, WS, 'edel', sock=WS)},
    sitz={'*': (WS, 0x26221f), 'scout': (HIR, 0x26221f), 'knight': (STL1, STL2), 'rider_1': (GRAU, 0x26221f), 'drag': (HIR, 0x26221f)})
def tschapka61(k):
    """Ulanenmütze: gelbe Kappe, viereckiger Deckel in Spielerfarbe, weißer Stutz"""
    kopf61(k, HD, B3, None, False, True); lat(k, [(.1, .545), (.098, .605), (.062, .635)], [0x26221f, MSG], 8, (0, 0, -.006), cap=False); k.add([(x * r, y, z * r - .006) for r, y in ((.056, .63), (.1, .705)) for x, z in ((1, 1), (1, -1), (-1, -1), (-1, 1))], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], T, 't'); two(k, [(-.07, .555, .08), (.07, .555, .08), (.05, .545, .135), (-.05, .545, .135)], [(0, 1, 2, 3)], 0x26221f); k.ball(WS, (.07, .76, .06), (.024, .07, .024), 0, 0); k.tube(WS, [(.1, .7, .08), (.02, .6, .105), (-.09, .58, .06)], .008, 3)
def ulanlanze61(k, H, L=1.25):
    """Lanze mit langem, zweizipfligem Fähnchen in Spielerfarbe, gelb gesäumt"""
    b, a = schaft(k, H, L, -.3, 0x26221f, .0125, .12); klinge_(k, b, a, [(-.01, -.03), (.01, -.03), (.02, .03), (0, .13), (-.02, .03)], 0xdde2e8, .012); q = lambda y, z: (b[0], b[1] - y, b[2] - z - y * .12); two(k, [q(.05, 0), q(.05, .3), q(.12, .2), q(.19, .3), q(.19, 0)], [(0, 1, 2, 4), (2, 3, 4)], T, 't'); two(k, [(x + .004, y, z) for x, y, z in (q(.108, 0), q(.115, .2), q(.13, .2), q(.135, 0))], [(0, 1, 2, 3)], MSG)
G61 = globals()
# ====================================================================== eigene Einheit: Grenadier zu Pferd
def granattasche(k, s=1, y=.15):
    """Große Tasche in Spielerfarbe mit weißem Rand und brennender Granate aus Messing, Riemen quer"""
    k.box(DLE, (s * .135, y, -.02), (.07, .11, .13), b=0); k.box(WS, (s * .172, y + .005, -.02), (.008, .1, .122), b=0); k.box(T, (s * .176, y + .005, -.02), (.008, .082, .104), b=0, m='t'); k.ball(MSG, (s * .182, y - .01, -.02), (.008, .022, .022), 0, 0); k.cone(0xd8433f, (s * .183, y + .008, -.02), .012, .03, 4)
def u_f61(k):
    """Grenadier zu Pferd: sehr hohe Bärenfellmütze mit Blech, weißer Rock mit breiten Rabatten, Pallasch, Granattasche an der Seite, großer Brauner mit eckiger Satteldecke"""
    figur(Neu(V61, None, ross=lambda k: ross61(k, 0x6b3a1e, 0x1f1410, True, WS, 'krone', blesse=WS, sock=WS), sitz=(WS, 0x26221f), rumpf=lambda k: (rock61(k, 1.05, .11), strap(k, 1, WS2, .036, y1=.205, o=.008, f=1.05), granattasche(k, -1, .17)), kopf=lambda k: baer(k, .96, FELL, MSG, T, HH, 0xeae4d6, B1, T, 1.04), ruecken=lambda k: k.rod(T, (-.1, .28, -.135), (.1, .28, -.135), .04, 6, m='t'), schild=lambda k, *a: None, lanze=lambda k, H: pallasch61(k, H, .52), arm=AS(WS, T, 1.05, WS, HH, 1.25)), 'knight')(k)
def g61(k):
    """Trabant der Hofburg: schwarzer Helm mit hohem weißem Rossschweif und goldener Spange"""
    kopf61(k, HH, 0xeae4d6, None, False, B1); glocke(k, [(.102, .54), (.106, .6), (.08, .66), (0, .68)], [GOL, 0x26221f, 0x26221f], 8, cap=False); two(k, [(-.075, .555, .078), (.075, .555, .078), (.05, .543, .14), (-.05, .543, .14)], [(0, 1, 2, 3)], GOL); fl(k, [(-.06, .565, .1), (.06, .565, .1), (.05, .63, .096), (0, .67, .088), (-.05, .63, .096)], T); kron(k, .605, .108, .036); k.cone(GOL, (0, .67, -.006), .035, .1, 6); (k.ball(WS, (0, .8, -.01), (.06, .06, .06), 0, 0), [k.tube(WS, [(0, .82, -.01), (math.sin(a) * .1, .79, math.cos(a) * .09 - .01), (math.sin(a) * .135, .69, math.cos(a) * .125 - .01)], [.03, .028, .012], 4) for a in (1.2, 2.1, 3.14, 4.18, 5.08)])
def federhut(k):
    """Hut der Kaiserjäger: rund, schmale Krempe, Horn aus Messing, voller herabhängender Busch aus dunkelgrünen Hahnenfedern"""
    kopf61(k, HD, B3, None, False, True); krempe(k, .556, .132, 0x26221f, T, .085, .098, None, 9, .02); k.tube(MSG, [(-.03, .6, .1), (0, .575, .105), (.03, .6, .1)], .012, 4); [k.tube(c, [(.05, .64, .03), (.105 + i * .008, .7 - i * .012, .03 - i * .045), (.15, .6 - i * .01, .01 - i * .05), (.145, .51, -.0 - i * .05)], [.02, .032, .028, .01], 5) for i, c in enumerate((0x1f3d35, 0x2f5a4a, 0x1f3d35))]
# Garde im langen Rock in Spielerfarbe, Repetierschütze im hechtgrauen Jägerrock mit Hahnenfedern, Kürassier mit Raupenhelm
SPAET = copy.copy(V61)
SPAET.rumpf = {**V61.rumpf, 'sword_1': lambda k: (rock61(k, 1.05, .05, GOL, WS, GOL, 1., T), [k.add([(s * .014, .255, .1), (s * .034, .255, .097), (s * .05, .405, .082), (s * .022, .412, .092)], [(0, 1, 2, 3)[::s]], GOL, jit=0) for s in (1, -1)]), 'skirm': lambda k: (janker(k, 0x8f9aa0, T, 1.03, DLE, .1), kragen(k, T, .085, .405, .455, 8)), 'knight': lambda k: rock61(k, 1.03, .12)}
SPAET.bein = {**V61.bein, 'sword_1': bn(WS, 0x26221f, 1.06, 0x26221f), 'skirm': bn(0x8f9aa0, 0x26221f, 1.04, GRN)}
SPAET.arm = {**V61.arm, 'sword_1': a_(T, WS, 1.05, stulpe(GOL, 1.15)), 'skirm': a_(0x8f9aa0, None, 1.03, stulpe(T, 1.12), HD), 'knight': AS(WS, T, 1.05, WS, HB, 1.2)}
SPAET.kopf = {**V61.kopf, 'gunner': lambda k: federhut(k), 'rider_1': lambda k: raupe(k, T, HB, B3, STL1, MSG, .14, True)}
SPAET.ross = {**V61.ross, 'knight': lambda k: ross61(k, 0x2f2622, 0x17110e, True, MSG, 'krone')}; SPAET.sitz = {**V61.sitz, 'knight': (WS, 0x26221f)}
def mit_riemen(f):
    """Die gemeinsamen späten Figuren (spaet.py) mit den anliegenden Riemen dieses Volkes bauen"""
    import spaet as SP
    def g(k):
        alt = SP.strap; SP.strap = strap
        try: return f(k)
        finally: SP.strap = alt
    return g
def eine61(r): return sparsam(M27.zwei(V61, r, 'speer', .0), [G61, G31]) if r == 'spear_1' else sparsam(figur(V61, r), [G61, G31])
ALL = {n: U(eine61(r)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f61{'_1' if r.endswith('_1') else ''}"]} | {'u_f61': U(sparsam(u_f61, [G61, G31]))} | {n: mit_riemen(f) for n, f in spaete(SPAET, g61, STL1, WS2, [G61, G31]).items()}
