# Trachten des Volkes 40 Venezianer (Republik Venedig), siehe tracht.py: kurzes Wams mit weißem Hemd in den Schlitzen und eng anliegende Beinlinge, runde Kappen über schulterlangem Haar, venezianische Schaller (mit Stoff bezogen, Goldrand),
# Barbuta mit T-Schlitz, Korsenke mit Flügeln, Korbschwert (Schiavona), Rundtartsche mit goldenem Markuslöwen, Arzt mit Schnabelmaske.
# Dazu die eigene Einheit u_f40 (Armbrustschütze mit Setzschild auf dem Rücken), u_f40_1 (derselbe ohne Schild) und der aufgestellte Schild p_pavese (Gruppe v40).
from tracht import *
from neuvolk import spaete, sparsam
from schlank import ringe_s as ringe, kiste, perle, schlauch, stange
from venezianer import LEIB, FLUEG
import spaet as SP
H40, HA40, BLO, GRAU = 0xe6b18c, 0x4a2d1c, 0xb07a3a, 0xd8d2c8
WE, KA, KAR, SAF, BLAU, OLI, SCH, GO, LED, LED2, HO = 0xf6f1e6, 0xe6dcc6, 0xa8283a, 0xeaa83a, 0x2c4f94, 0x6f7a48, 0x2a2730, 0xe6b23e, 0x7a4e30, 0x4e3222, 0x82593a
STA, STA2, KET = 0xd0d6dc, 0xa3abb4, 0x7a828c
bogen_ = lambda n, r, y, d=0: [(math.sin(d + i / n * TAU) * r, y, math.cos(d + i / n * TAU) * r) for i in range(n)]
def leu40(k, w=.16, z=0., c=GO, sx=1, buch=True):
    """Markuslöwe als flaches Zeichen um den Ursprung, Blick +z"""
    f = lambda P, o: (lambda Q: k.add([(x * w * sx, (y - .42) * w, z + o) for x, y in Q], [tuple(range(len(Q)))], c if o < .004 else tint(c, 1.25), jit=.01))(P if sx > 0 else P[::-1]); f(LEIB, .002); f(FLUEG, .0045)
    if buch: Q = [(.34, -.02), (.54, -.02), (.54, .17), (.34, .17)]; k.add([(x * w * sx, (y - .42) * w, z + .005) for x, y in (Q if sx > 0 else Q[::-1])], [(0, 1, 2, 3)], WE, jit=0)
# ---------- Rumpf ----------
def wams40(k, c=T, saum=GO, w=1., guertel=LED2, lang=False, hemd=WE, unter=None, schlitz=True):
    """Wams: kurzer Schoß mit Borte, weißes Hemd im verschnürten Brustschlitz, Stehkragen"""
    u = unter or c; nah = torso.__name__ not in ('torso', 'torso_s'); torso(k, c, mt(c), u, mt(u), guertel, w, lang, **(dict(trim=saum) if nah and saum else {})); y0, r = (.05, .15) if lang else (.115, .128)
    saum and not nah and lat(k, [(r * w * 1.008, y0 - .003), (r * w * .985, y0 + .026)], saum, 8, s=(1, 1, .82), cap=False, m=mt(saum))
    if schlitz: two(k, [(-.03, .42, .074 * w), (.03, .42, .074 * w), (.012, .25, .0905 * w), (-.012, .25, .0905 * w)], [(3, 2, 1, 0)], hemd); [two(k, [(-.026 + i * .004, .385 - i * .045, (.081 + i * .0035) * w), (.026 - i * .004, .385 - i * .045, (.081 + i * .0035) * w), (.026 - i * .004, .374 - i * .045, (.082 + i * .0035) * w), (-.026 + i * .004, .374 - i * .045, (.082 + i * .0035) * w)], [(0, 1, 2, 3)], GO) for i in range(3)]
def robe40(k, c=T, saum=GO, w=1., guertel=GO):
    """Langes Gewand mit Pelzkragen"""
    wams40(k, c, saum, w, guertel, True, schlitz=False); two(k, [(-.022, .4, .083 * w), (.022, .4, .083 * w), (.04, .06, .129 * w), (-.04, .06, .129 * w)], [(3, 2, 1, 0)], saum)
def brust40(k, w=1.05, c=STA, rand=GO, laschen=True, hinten=True):
    """Brustplatte mit Grat, Goldrand, Schossplatten"""
    lat(k, [(.1 * w, .235), (.114 * w, .3), (.112 * w, .37), (.064, .42)], [c, c, tint(c, 1.07)], 8, ph=PI / 8, s=(1, 1, .86), cap=False); lat(k, [(.1025 * w, .23), (.1045 * w, .25)], rand, 8, ph=PI / 8, s=(1, 1, .86), cap=False); laschen and lappen(k, c, 6, w, .055, .0, .235)
def gans40(k, c=KET, w=1.02): ringe(k, c, tint(c, 1.12), 3, w); lappen(k, c, 7, w, .06, .0, .225)
def puff40(c=T, w=1.): return lambda k, s, E, H: k.ball(c, (0, -.012, 0), (.056 * w, .05, .055 * w), 0, 0, m=mt(c))      # Schulterpuffe
def umhang40(k, c=T, l=.27, w=.12): cape(k, c, mt(c), l, w, flare=1.4)
def scheide40(k, c=LED2): k.rod(c, (-.122, .235, .04), (-.14, .07, -.15), .014, 4); perle(k, GO, (-.12, .25, .065), .022)
# ---------- Kopf ----------
def haar40(k, c=HA40, bart_=False, lang=True):
    """Kopf mit schulterlangem Haar (Zazzera)"""
    head(k, H40, c, None, hairs=not lang)
    if lang: nackentuch(k, c, .57, .17, .088, .108, .012, 6, .95)
    bart_ and k.ball(c, (0, .468, .05), (.058, .05, .038), 0, 0)
def kappe40(k, c=KAR, band=GO, haar=HA40, feder=None, bart_=False, h=1., lang=True):
    """Runde Filzkappe der Patrizier"""
    haar40(k, haar, bart_, lang); lat(k, [(.099, .55), (.103, .578), (.108, .585), (.1, .585 + .06 * h), (.06, .585 + .075 * h)], [band, c, c, c], 8, (0, 0, -.006), PI / 8, cap=c, m=mt(c)) if band == c else (lat(k, [(.1, .55), (.103, .578)], band, 8, (0, 0, -.006), PI / 8, cap=False, m=mt(band)), lat(k, [(.103, .576), (.112, .6), (.1, .585 + .065 * h), (.055, .585 + .08 * h)], c, 8, (0, 0, -.006), PI / 8, cap=c, m=mt(c))); feder and feder40(k, (-.085, .6, .02), feder)
def feder40(k, p, c=WE, l=.2): x, y, z = p; two(k, [(x, y, z), (x - .035, y + l * .45, z - .03), (x - .02, y + l * .85, z - .1), (x + .015, y + l * .95, z - .16), (x + .03, y + l * .5, z - .07)], [(0, 1, 2, 3, 4)], c, mt(c))
def strohhut40(k, band=T, bart_=True, haar=HA40): haar40(k, haar, bart_, False); lat(k, [(.185, .548), (.1, .568), (.092, .63), (.05, .645)], [0xe2c27a, band, 0xe2c27a], 9, (0, 0, -.004), cap=0xe2c27a); k.add(bogen_(9, .185, .546), [tuple(range(9))[::-1]], 0xb59454)
def tuch40(k, c=T, bart_=True):
    """Kopftuch der Arsenalarbeiter, hinten geknotet"""
    haar40(k, HA40, bart_, False); lat(k, [(.099, .548), (.103, .585), (.08, .635), (.03, .655)], c, 7, (0, 0, -.006), cap=c, m=mt(c)); two(k, [(-.01, .57, -.1), (.03, .57, -.1), (.05, .46, -.14), (.0, .5, -.13)], [(0, 1, 2, 3)], c, mt(c)); two(k, [(.01, .57, -.1), (-.03, .57, -.1), (-.06, .48, -.15), (-.02, .5, -.13)], [(0, 1, 2, 3)], c, mt(c))
def schaller40(k, stoff=T, rand=GO, feder=None, gesicht=True, bart_=False):
    """Venezianische Schaller: tief in den Nacken gezogen, mit Stoff bezogen, goldener Grat und Rand"""
    head(k, H40, HA40, None, hairs=False); bart_ and k.ball(HA40, (0, .468, .05), (.056, .05, .036), 0, 0)
    n = 8; A = [i / n * TAU for i in range(n)]; un = [.555, .55, .52, .46, .44, .46, .52, .55]; R0 = [.104, .106, .108, .118, .135, .118, .108, .106]; V = [(math.sin(a) * r, y, math.cos(a) * r - .004) for a, r, y in zip(A, R0, un)] + [(math.sin(a) * .106, .592, math.cos(a) * .106 - .004) for a in A] + [(math.sin(a) * .07, .65, math.cos(a) * .074 - .008) for a in A] + [(0, .672, -.012)]
    k.add(V, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in (0, 1) for i in range(n)] + [(2 * n + i, 2 * n + (i + 1) % n, 3 * n) for i in range(n)], stoff, mt(stoff), jit=.02); W = [(math.sin(a) * (r + .008), y + o, math.cos(a) * (r + .008) - .004) for o in (-.006, .024) for a, r, y in zip(A, R0, un)]; k.add(W, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], rand, mt(rand), jit=.02)
    k.add([(s * .01, y, z) for y, z in ((.6, .106), (.662, .062), (.682, -.012), (.655, -.082), (.585, -.118)) for s in (-1, 1)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(4)], rand, mt(rand), jit=.01); feder and feder40(k, (0, .66, -.03), feder, .19)
def barbuta40(k, c=STA, rand=GO, busch_=None):
    """Barbuta: hoher Helm bis auf die Schultern, vorn der T-förmige Schlitz"""
    n = 9; A = [.17 + i * (TAU - .34) / (n - 1) for i in range(n)]; head(k, H40, HA40, None, hairs=False); P = [(.1, .425), (.098, .5), (.104, .56), (.092, .63), (.05, .685)]; V = [(math.sin(a) * r, y, math.cos(a) * r * 1.04 - .002) for r, y in P for a in A] + [(0, .705, -.004)]; F = [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(4) for i in range(n - 1) if not (j == 1 and i in (0, n - 2))] + [(4 * n + i, 4 * n + i + 1, 5 * n) for i in range(n - 1)] + [((j + 1) * n - 1, j * n, (j + 1) * n, (j + 2) * n - 1) for j in (2, 3)] + [(5 * n - 1, 4 * n, 5 * n)]; two(k, V, F, c)
    two(k, [(-.012, .56, .105), (.012, .56, .105), (.008, .5, .114), (-.008, .5, .114)], [(0, 1, 2, 3)], rand); lat(k, [(.107, .556), (.108, .578)], rand, 8, (0, 0, -.002), PI / 8, cap=False, m=mt(rand)); busch_ and helmbusch40(k, .69, busch_)
def helmbusch40(k, y=.68, c=T, h=.17):
    """Fallender Federbusch"""
    perle(k, GO, (0, y, -.01), .02); [two(k, [(x * .3, y, -.01), (x - .035, y + h * .7, -.04 - q), (x * 1.4, y + h, -.11 - q), (x * 1.8 + .02, y + h * .55, -.2 - q), (x + .03, y + h * .45, -.09)], [(0, 1, 2, 3, 4)], cc, mt(cc)) for x, q, cc in ((-.03, .0, c), (.03, .02, WE if c == T else T), (0, .05, c))]
def armet40(k, c=STA):
    """Geschlossener Reiterhelm mit Visierspitze und Federbusch"""
    lat(k, [(.075, .42), (.098, .47), (.102, .55), (.088, .63), (.04, .68)], [c, tint(c, .94), c, tint(c, 1.06)], 9, (0, 0, -.004), cap=c); k.add([(-.085, .47, .058), (0, .455, .12), (.085, .47, .058), (.09, .56, .055), (0, .545, .135), (-.09, .56, .055)], [(0, 1, 4, 5), (1, 2, 3, 4)], tint(c, .92)); k.add([(-.09, .56, .055), (0, .545, .135), (.09, .56, .055), (.075, .6, .06), (0, .6, .1), (-.075, .6, .06)], [(0, 1, 4, 5), (1, 2, 3, 4)], c); [k.add([(-.082, .562, .064), (0, .551, .131), (0, .561, .129), (-.08, .574, .066)][::1], [(0, 1, 2, 3)], 0x15110f, jit=0), k.add([(.082, .562, .064), (0, .551, .131), (0, .561, .129), (.08, .574, .066)], [(3, 2, 1, 0)], 0x15110f, jit=0)]; lat(k, [(.1, .418), (.09, .445)], GO, 9, (0, 0, -.004), cap=False); helmbusch40(k, .675, T, .2)
def hut40(k, c=SCH, band=T, feder=WE, r=.17, bart_=True, h=.09):
    """Breiter Filzhut mit Feder"""
    haar40(k, HA40, bart_); lat(k, [(r, .556), (.095, .572)], c, 9, (0, 0, -.004), cap=False, m=mt(c)); k.add([(x, y, z - .004) for x, y, z in bogen_(9, r, .554)], [tuple(range(9))[::-1]], c if c == T else tint(c, .7), mt(c)); lat(k, [(.097, .572), (.094, .6)], band, 8, (0, 0, -.004), cap=False, m=mt(band)); lat(k, [(.094, .6), (.08, .572 + h), (.03, .58 + h)], c, 8, (0, 0, -.004), cap=c, m=mt(c)); feder and feder40(k, (-.09, .59, .02), feder, .2)
def schnabel40(k):
    """Pestarzt: weiße Schnabelmaske mit Glasaugen, schwarzer Hut, Schulterkragen"""
    k.ball(SCH, (0, .52, -.004), (.088, .092, .086), 1, 0); k.add([(-.062, .555, .062), (-.066, .475, .056), (0, .45, .066), (.066, .475, .056), (.062, .555, .062), (0, .575, .07), (0, .47, .215), (0, .5, .13)], [(0, 1, 7), (1, 2, 6), (2, 3, 6), (3, 4, 7), (4, 5, 7), (5, 0, 7), (1, 6, 7), (6, 3, 7)], WE, jit=.03); [k.ball(0x8ff0c8, (s * .036, .528, .084), (.019, .019, .012), 0, 0) for s in (1, -1)]; lat(k, [(.17, .575), (.092, .582)], SCH, 9, (0, 0, -.004), cap=False); k.add([(x, y, z - .004) for x, y, z in bogen_(9, .17, .573)], [tuple(range(9))[::-1]], 0x1a181e); lat(k, [(.092, .582), (.09, .608)], T, 8, (0, 0, -.004), cap=False, m='t'); lat(k, [(.09, .608), (.084, .655)], SCH, 8, (0, 0, -.004), cap=SCH); kragen(k, T, .145, .345, .435, 8, SCH)
# ---------- Schilde und Waffen ----------
def rotella40(k, p, ry, r=.13, rand=GO, zeichen_=True):
    """Rundtartsche mit Markuslöwen"""
    rund(k, p, ry, r, (T,), rand, None, 10, .022); zeichen_ and (lambda: (k.st.append(k.st[-1] @ Matrix.Translation(p) @ Matrix.Rotation(ry, 4, 'Y')), leu40(k, r * 1.35, .021), k.st.pop()))()
def mandel40(k, p, ry, s=1., rand=WE, leu=True):
    """Mandelschild"""
    form(k, p, ry, [(-.1 * s, .13 * s), (-.115 * s, .02 * s), (-.075 * s, -.13 * s), (0, -.21 * s), (.075 * s, -.13 * s), (.115 * s, .02 * s), (.1 * s, .13 * s), (0, .16 * s)], T, rand, 1.12, .03, LED)
    if leu:
        with k.at(p, ry): leu40(k, .18 * s, .032)
def schiavona40(k, H, L=.38, ang=.5, s=1.):
    """Korbschwert: gerade breite Klinge, goldener Gitterkorb um die Faust"""
    with k.at(H, 0, s, ang), k.at((0, 0, 0), .75):
        L *= 1.15; w = .05; k.add([(-.008, .03, -w / 2), (.008, .03, -w / 2), (.008, .03, w / 2), (-.008, .03, w / 2), (-.006, L * .86, -w * .42), (.006, L * .86, -w * .42), (.006, L * .86, w * .42), (-.006, L * .86, w * .42), (0, L, 0)], [(0, 1, 5, 4), (2, 3, 7, 6), (1, 2, 6, 5), (3, 0, 4, 7), (4, 5, 8), (6, 7, 8), (5, 6, 8), (7, 4, 8)], 0xe2e7ec, jit=.02); k.box(GO, (0, .03, 0), (.03, .02, .125), b=0); k.rod(LED2, (0, -.05, 0), (0, .03, 0), .013, 4); perle(k, GO, (0, -.062, 0), .024); [k.tube(GO, [(x, .03, z), (x * 1.5, -.01, z * 1.15), (0, -.055, .012)], .0075, 3) for x, z in ((.012, .058), (.038, .035), (-.03, .04))]
def spiess40(k, H, L=.95, s=1., fluegel=False, wimpel=None):
    """Spieß; mit Flügeln die venezianische Korsenke: lange Mittelklinge, zwei gebogene Seitenklingen"""
    b, a = schaft(k, H, L, -.26, HO, .0125); klinge_(k, b, a, [(-.014, -.02), (.014, -.02), (.024 * s, .06 * s), (0, .25 * s), (-.024 * s, .06 * s)] if fluegel else [(-.01, -.03), (.01, -.03), (.032 * s, .06 * s), (0, .18 * s), (-.032 * s, .06 * s)], STA, .014)
    if fluegel: [klinge_(k, b, a, ([(.012, -.01), (.07 * s, .02 * s), (.125 * s, .11 * s), (.075 * s, .075 * s), (.014, .04)] if q > 0 else [(-.012, -.01), (-.014, .04), (-.075 * s, .075 * s), (-.125 * s, .11 * s), (-.07 * s, .02 * s)]), STA2, .012) for q in (1, -1)]
    k.cone(T, (b[0], b[1] - .03, b[2] - .004), .034, -.1, 6, m='t'); perle(k, GO, (b[0], b[1] - .025, b[2] - .002), .022)
    if wimpel: two(k, [(b[0], b[1] - .1, b[2] - .01), (b[0], b[1] - .25, b[2] - .025), (b[0] - .01, b[1] - .25, b[2] - .2), (b[0] - .004, b[1] - .175, b[2] - .14), (b[0] - .01, b[1] - .1, b[2] - .24)], [(0, 1, 2, 3), (0, 3, 4)], wimpel, mt(wimpel))
def fahne40(k, H):
    """Banner von San Marco: Tuch in Spielerfarbe mit goldenem Löwen und fünf flammenden Zungen"""
    x, y, z = mast_(k, H, 1.24, c=HO, knauf=GO); y -= .05; F = lambda u: z - .035 * math.sin(u * 6.5); q = lambda u, v: (x - u, y - v, F(u)); C = [0, .17, .34, .46]; h = .42
    for a, b in zip(C, C[1:]): two(k, [q(a, 0), q(b, 0), q(b, h), q(a, h)], [(0, 1, 2, 3)], T, 't')
    for i in range(5): c = T if i % 2 == 0 else GO; two(k, [q(.46, h * i / 5), q(.63, h * (i + .25) / 5), q(.74 - .04 * abs(i - 2), h * (i + .7) / 5), q(.46, h * (i + 1) / 5)], [(0, 1, 2, 3)], c, mt(c))
    for e, s in ((0, -1), (PI, 1)):
        with k.at((x - .23, y - .21, F(.23) + (.03 if e == 0 else -.03)), e): leu40(k, .34, 0, GO, 1)
def tromba40(k, H):
    """Lange Fanfare mit Fahnentuch"""
    schlauch(k, GO, [(H[0], H[1] - .02, H[2] - .05), (H[0], H[1] + .24, H[2] + .3), (H[0], H[1] + .3, H[2] + .38)], [.011, .013, .045], 6); two(k, [(H[0], H[1] + .02, H[2] + .01), (H[0], H[1] + .2, H[2] + .25), (H[0], H[1] + .0, H[2] + .29), (H[0], H[1] - .16, H[2] + .06)], [(0, 1, 2, 3)], T, 't')
def stab40(k, H): x, y, z = stab_(k, H, .62, c=SCH); lat(k, [(.012, 0), (.045, .03)], GO, 6, (x, y - .02, z), cap=False); licht(k, (x, y + .05, z), .05); [k.tube(GO, [(x + s * .02, y, z), (x + s * .055, y + .06, z), (x + s * .02, y + .13, z)], .007, 3) for s in (1, -1)]
def flakon40(k, H): lat(k, [(.035, -.03), (.042, .0), (.014, .03), (.02, .05)], 0x8ff0c8, 6, (H[0], H[1] + .02, H[2] + .045), cap=GO, m='g')
def pignatta40(k, H, s=1.):
    """Feuertopf der Galeeren: Tongefäß mit vier Lunten"""
    lat(k, [(.025 * s, -.075), (.066 * s, -.02), (.056 * s, .03), (.024 * s, .05)], [0xb5654a, T, 0xb5654a], 7, (H[0], H[1], H[2] + .05), cap=0x2a1c18); [k.ball(0xffb04a, (H[0] + x, H[1] + y * s, H[2] + .05 + z), .02, 0, m='g') for x, y, z in ((0, .075, 0), (.06, .0, .02), (-.06, .0, .02))]
def balestra40(k, H, s=1.):
    """Armbrust mit Stahlbogen, Bügel und umwickelter Säule"""
    with k.at((H[0] - .02, H[1] + .03, H[2]), 0, s):
        kiste(k, HO, (0, -.02, .05), (.036, .045, .38), ohne=()); kiste(k, T, (0, -.023, .06), (.042, .051, .05), m='t', ohne=()); k.tube(STA2, [(-.24, .02, .1), (-.13, .02, .195), (0, .02, .22), (.13, .02, .195), (.24, .02, .1)], .017, 4); [k.rod(0xf2ede0, (q * .24, .02, .1), (0, .032, .0), .0045, 3) for q in (1, -1)]; k.tube(STA2, [(-.03, .0, .24), (-.032, .0, .3), (.032, .0, .3), (.03, .0, .24)], .008, 3); k.rod(0xd9c08a, (0, .036, .0), (0, .036, .27), .008, 3); k.cone(STA, (0, .036, .27), .017, .05, 4, (PI / 2, 0, 0)); [two(k, [(0, .036, .0), (0, .07, -.03), (0, .06, .05)], [(0, 1, 2)], T, 't')]
def bolzen40(k): k.box(LED, (.115, .13, -.02), (.05, .13, .085), (.12, 0, 0), b=0); k.box(GO, (.115, .19, -.012), (.055, .02, .09), (.12, 0, 0), b=0); [k.box(T, (.115 + (i % 2) * .012 - .006, .265, -.035 + i * .017), (.014, .05, .012), (.12, 0, 0), b=0, m='t') for i in range(4)]
def pavese40(k, w=.62, h=.95, fein=False, c=T):
    """Setzschild, gewölbt mit breitem Mittelgrat; Unterkante y 0, Blick +z. Goldrand, zwei weiße Streifen, Markuslöwe"""
    X = [-.5, -.16, -.1, .1, .16, .5]; Z = [-.05 * w, .005, .07 * w, .07 * w, .005, -.05 * w]; O = [.93, .985, 1., 1., .985, .93]; B = [.035, .006, 0, 0, .006, .035]; V = lambda g, o, e: [(X[i] * w * g, h * b, Z[i] + o) for b_ in (0, 1) for i, b in enumerate([B[j] + e for j in range(6)] if b_ == 0 else [O[j] - e for j in range(6)])]
    k.add(V(1, 0, 0), [(i, i + 1, 7 + i, 6 + i) for i in range(5)], GO, jit=.02); k.add(V(.93, .005, .035), [(i, i + 1, 7 + i, 6 + i) for i in range(5)], c, mt(c), jit=.015); k.add(V(1, -.022, 0), [(6 + i, 7 + i, i + 1, i) for i in range(5)], HO, jit=.03); R = [0, 1, 2, 3, 4, 5, 11, 10, 9, 8, 7, 6]; A = V(1, 0, 0) + V(1, -.022, 0); k.add(A, [(R[j], 12 + R[j], 12 + R[(j + 1) % 12], R[(j + 1) % 12]) for j in range(12)], GO, jit=.02)
    for s in (1, -1): x0, x1 = s * .215 * w, s * .245 * w; zz = lambda x: .005 + (abs(x) / w - .16) / .34 * (-.05 * w - .005) + .0085; k.add([(min(x0, x1), h * .045, zz(min(x0, x1))), (max(x0, x1), h * .045, zz(max(x0, x1))), (max(x0, x1), h * .925, zz(max(x0, x1))), (min(x0, x1), h * .925, zz(min(x0, x1)))], [(0, 1, 2, 3)], WE, jit=.01)
    with k.at((0, h * .6, Z[2] + .008)): leu40(k, w * .62, 0)
    if fein:
        n = 16; r = w * .2; k.add([(math.sin(i / n * TAU) * r * (1 if i % 2 == 0 else .55), h * .25 + math.cos(i / n * TAU) * r * .9 * (1 if i % 2 == 0 else .55), Z[2] + .009) for i in range(n)], [tuple(range(n))[::-1]], WE, jit=.01); k.add([(math.sin(i / 8 * TAU) * r * .3, h * .25 + math.cos(i / 8 * TAU) * r * .27, Z[2] + .012) for i in range(8)], [tuple(range(8))[::-1]], GO, jit=.01); [k.ball(GO, (x * w, y * h, Z[0] * .6 + .004 if abs(x) > .3 else 0), .016, 0, 0) for x in (-.46, .46) for y in (.09, .5, .87)]
        k.box(HO, (0, h * .08, -.03), (.05, h * .82, .02), b=0); k.box(HO, (0, h * .72, -.03), (w * .7, .045, .02), b=0); k.box(HO, (0, h * .24, -.03), (w * .7, .045, .02), b=0); k.tube(LED2, [(-.07, h * .5, -.04), (-.05, h * .5, -.09), (.05, h * .5, -.09), (.07, h * .5, -.04)], .013, 4)
def p_pavese(k):
    """Aufgestellter Setzschild mit Stütze; Unterkante y 0, bemalte Seite +z"""
    k.cull = False
    with k.at((0, 0, .23), 0, 1, -.13): pavese40(k, .62, .95, True)      # w1view.js stellt ihn .36 vor den Schützen, dessen Bogen reicht bis z .45
    k.beam(HO, (-.24, .62, .07), (-.24, .012, -.13), .04, .035, 0); k.rod(ROPE, (-.24, .2, .12), (-.24, .2, -.06), .008, 3); [k.beam(HO, (q * .24, .0, .095), (q * .24, .13, .11), .035, .03, 0) for q in (1, -1)]
# ---------- Reittiere ----------
def ross40(k, c=0x8a5a38, mane=0x2a1a14, lang=False, federn=True, **kw):
    """Leichtes Pferd mit Quastengeschirr; lang = Prunkdecke mit Löwen"""
    pferd(k, c, mane, dick=1., **kw)
    if lang:
        k.st.append(k.st[-1] @ Matrix.Diagonal((1, 1.05, 1, 1))); decke(k, [(-.33, .118), (-.24, .144), (-.04, .137), (.18, .138), (.305, .102)], .2, T, GO, T); k.st.pop(); brust(k, T, .26, .33)
        for s in (1, -1):
            with k.at((s * .182, .36, -.2), s * PI / 2, 1, 0): leu40(k, .19, 0, GO, 1, False)
    else: decke(k, SATTEL, .3, T, GO, KAR)
    zaum(k, KAR, GO); gurt(k, KAR, None if lang else GO, 3); federn and busch(k, (0, .78, .37), .13, .032, T, 5); return SY
bn = lambda c, s=LED2, w=.92, wd=None: lambda k: hose(k, c, s, w, wd)
zi = lambda *f: lambda k, s, E, H: [g(k, s, E, H) for g in f]
AR = lambda c, p=WE, b=None, w=1.: a_(c, None, w, zi(*([puff40(p)] if p else []), *([stulpe(b, 1.06, .5, .86)] if b else [])))
PZ_ = lambda w=1.03: a_(T, None, w, stulpe(STA, 1.12, .3, .82))
def g40(k): haar40(k, HA40, False, True); (lat(k, [(.105, .545), (.108, .578)], GO, 9, (0, 0, -.006), cap=False), lat(k, [(.107, .577), (.122, .7), (.1, .76), (.03, .775)], T, 9, (0, 0, -.006), cap=T, m='t'), lat(k, [(.1245, .69), (.118, .722)], WE, 9, (0, 0, -.006), cap=False)); SP.schildchen(k, GO, .635, .034, .062, .128); feder40(k, (-.02, .75, -.02), WE, .17)
V40 = Volk(40, H40,
    bein={'*': bn(KAR), 'worker': lambda k: barfuss(k, H40, None, T), 'worker_1': bn(KA, LED), 'scout': bn(WE), 'spear': bn(OLI), 'spear_1': bn(KAR, STA2, .98, STA2), 'sword': bn(WE, LED2, .94, KAR), 'sword_1': bn(KAR, STA2, 1.0, STA), 'archer': bn(OLI, LED), 'archer_1': bn(SAF), 'xbow': bn(SCH), 'healer': bn(SCH, SCH), 'banner': bn(WE, SCH), 'gunner': bn(T, LED2, 1.06, WE), 'musk': bn(KAR, LED2, 1.1, WE), 'skirm': bn(KA, LED), 'gren': bn(SCH, LED), 'keg': lambda k: barfuss(k, H40, LED, KA)},
    arm={'*': AR(T), 'worker': a_(WE), 'worker_1': AR(WE, T), 'scout': AR(T, SAF), 'spear': AR(WE, T), 'spear_1': PZ_(), 'sword': AR(T, KAR, WE), 'sword_1': a_(T, STA2, 1.04, stulpe(STA, 1.14, .2, .85)), 'archer': AR(OLI, T), 'archer_1': AR(T, SAF, LED), 'xbow': AR(T, SCH), 'healer': a_(SCH, WE, 1.05, stulpe(T, 1.1, .6, .85)), 'banner': AR(KAR, T, GO), 'knight': a_(STA, STA2, 1.05, oberarm(GO)), 'rider': AR(T, WE), 'rider_1': PZ_(), 'gunner': AR(T, WE, WE), 'musk': AR(T, KAR, WE, 1.03), 'skirm': AR(KA, T), 'gren': a_(LED, None, 1.05, stulpe(LED2, 1.1)), 'keg': a_(H40, None, 1.05, oberarm(T)), 'drag': AR(T, SAF, LED)},
    rumpf={'*': lambda k: wams40(k), 'worker': lambda k: (wams40(k, T, None, .99, ROPE, schlitz=False), two(k, [(-.034, .422, .074), (.034, .422, .074), (0, .33, .09)], [(2, 1, 0)], H40)), 'worker_1': lambda k: (wams40(k, T, WE, 1.02, LED2), schuerze(k, LED, .13, .2, .09, .115)), 'scout': lambda k: (wams40(k, T, SAF, .99), umhang40(k, SAF, .2, .11)), 'spear': lambda k: (wams40(k, T, WE, 1.), schulter(k, LED, (.056, .04, .064))), 'spear_1': lambda k: (wams40(k, T, GO, 1.03, LED2, True, schlitz=False), brust40(k, 1.05)), 'sword': lambda k: (wams40(k, T, KAR, 1.02), scheide40(k)), 'sword_1': lambda k: (wams40(k, T, GO, 1.05, LED2, True, schlitz=False), brust40(k, 1.08), schulter(k, STA, (.068, .05, .076)), strap(k, -1, T, .026, .385, .25, 0, 't', 1.3, False)),
           'archer': lambda k: wams40(k, T, OLI, .99, LED2), 'archer_1': lambda k: (wams40(k, T, GO, 1.02, LED2), kragen(k, SAF, .13, .355, .44, 8)), 'xbow': lambda k: (wams40(k, T, GO, 1.02, schlitz=False), gans40(k, KET, 1.1)), 'healer': lambda k: robe40(k, T, SCH, 1.04, SCH), 'banner': lambda k: (robe40(k, T, GO, 1.05, KAR), kragen(k, WE, .135, .355, .445, 8)), 'knight': lambda k: (wams40(k, T, GO, 1.03, LED2, False, schlitz=False), brust40(k, 1.09, STA, GO, False), schulter(k, STA, (.07, .05, .078))), 'rider': lambda k: (wams40(k, T, WE, 1.), scheide40(k)), 'rider_1': lambda k: (wams40(k, T, GO, 1.03, schlitz=False), brust40(k, 1.05, STA2, GO, True)),
           'gunner': lambda k: (wams40(k, T, SAF, 1.03), strap(k, 1, LED2, .03), [k.box(HO, (x, y, .096), (.018, .05, .018), b=0) for x, y in ((.05, .33), (0, .29), (-.05, .25))]), 'musk': lambda k: (wams40(k, T, GO, 1.03, KAR), strap(k, 1, LED2, .028), two(k, [(-.07, .43, .066), (.07, .43, .066), (.05, .395, .096), (-.05, .395, .096)], [(3, 2, 1, 0)], WE)), 'skirm': lambda k: (wams40(k, T, KA, 1.), strap(k, 1, LED, .026)), 'gren': lambda k: (wams40(k, T, SCH, 1.05, LED2, schlitz=False), schuerze(k, LED2, .13, .2, .1, .118), two(k, [(-.05, .4, .083), (.05, .4, .083), (.055, .27, .1), (-.055, .27, .1)], [(3, 2, 1, 0)], LED2)), 'drag': lambda k: (wams40(k, T, SAF, 1.02), strap(k, 1, WE, .028)), 'keg': lambda k: (wams40(k, T, KA, 1.05, KAR, schlitz=False), two(k, [(-.04, .422, .079), (.04, .422, .079), (0, .3, .1)], [(2, 1, 0)], H40))},
    kopf={'*': lambda k: kappe40(k), 'worker': lambda k: strohhut40(k), 'worker_1': lambda k: kappe40(k, KAR, KAR, BLO, None, False, .9), 'scout': lambda k: kappe40(k, KAR, GO, BLO, WE), 'spear': lambda k: schaller40(k, LED, LED2, None, True, True), 'spear_1': lambda k: barbuta40(k, STA, GO, None), 'sword': lambda k: kappe40(k, SCH, KAR, HA40, WE, True), 'sword_1': lambda k: barbuta40(k, STA, GO, T), 'archer': lambda k: (haar40(k, BLO, False, False), glocke(k, [(.1, .54), (.106, .585), (.08, .645), (0, .665)], OLI, 7), nackentuch(k, OLI, .55, .13, .108, .14, .03, 5, .85), two(k, [(-.02, .64, -.05), (.02, .64, -.05), (.0, .5, -.19)], [(0, 1, 2)], T, 't')), 'archer_1': lambda k: kappe40(k, SAF, T, BLO, T), 'xbow': lambda k: schaller40(k, STA2, GO), 'healer': schnabel40, 'banner': lambda k: kappe40(k, KAR, GO, GRAU, WE, True, 1.25), 'knight': armet40, 'rider': lambda k: schaller40(k, KAR, GO, WE), 'rider_1': lambda k: barbuta40(k, STA2, GO, None),
          'gunner': lambda k: kappe40(k, SCH, GO, HA40, KAR, True, .8, False), 'musk': lambda k: hut40(k, SCH, T, WE), 'skirm': lambda k: hut40(k, OLI, T, None, .15, False, .1), 'gren': lambda k: tuch40(k, KAR), 'drag': lambda k: hut40(k, LED2, SAF, KAR, .15, True, .08), 'keg': lambda k: tuch40(k, WE)},
    ruecken={'*': lambda k: None, 'worker': lambda k: (k.tube(0xd9cba4, [(-.09, .4, -.07), (0, .3, -.13), (.09, .22, -.1)], .03, 5), [perle(k, SAF, p, .02) for p in ((-.05, .355, -.135), (.04, .27, -.15))]), 'archer': lambda k: quiver(k, 3), 'archer_1': lambda k: (quiver(k, 4), umhang40(k, T, .22, .11)), 'xbow': bolzen40, 'sword_1': lambda k: umhang40(k, T, .29, .13), 'spear_1': lambda k: umhang40(k, T, .22), 'banner': lambda k: umhang40(k, KAR, .3), 'knight': lambda k: umhang40(k, T, .24, .13), 'rider': lambda k: umhang40(k, T, .22), 'healer': lambda k: umhang40(k, SCH, .3, .11), 'sword': lambda k: umhang40(k, T, .19, .1), 'skirm': lambda k: ruecklast(k, LED, (.16, .09, .06), .28), 'musk': lambda k: umhang40(k, KAR, .22, .11), 'gunner': lambda k: tasche(k, LED)},
    schild={'*': lambda k, p, ry: rotella40(k, p, ry, .13), 'spear': lambda k, p, ry: mandel40(k, p, -.35, .92, WE, False), 'spear_1': lambda k, p, ry: mandel40(k, p, -.35, 1.05, GO), 'sword': lambda k, p, ry: rotella40(k, p, -.35, .125, LED2), 'sword_1': lambda k, p, ry: rotella40(k, p, -.35, .15, GO), 'rider': lambda k, p, ry: rotella40(k, p, ry, .12, LED2, False), 'knight': lambda k, p, ry: form(k, p, ry, WAPPEN(.095, .14), T, GO, 1.1, .03, LED)},
    speer={'*': lambda k, H: spiess40(k, H, .95), 'spear_1': lambda k, H: spiess40(k, H, 1.05, 1.1, True), 'rider': lambda k, H: spiess40(k, H, 1.1, 1.05, False, T), 'rider_1': lambda k, H: spiess40(k, H, 1.2, 1.1, False, KAR)}, klinge={'*': lambda k, H: schiavona40(k, H, .36), 'sword_1': lambda k, H: schiavona40(k, H, .42, .5, 1.08)}, lanze=lambda k, H: spiess40(k, H, 1.32, 1.25, False, T),
    bogen=dict(L=.3, wood=0x8a4a2f, rec=True, tip=GO), armbrust=xbow, signal=tromba40, stab=stab40, linke={'healer': flakon40, '*': lambda k, H: None}, fahne=fahne40, bombe=pignatta40,
    gewehr={'gunner': dict(L=.5, r=.022, lunte=True, stock=HO, metal=0xb07f3a), 'musk': dict(L=.8, r=.015, lunte=True, stock=0x6a3a24), 'skirm': dict(L=.7, r=.013, lunte=True, stock=HO), 'drag': dict(L=.46, r=.016, lunte=True, stock=0x6a3a24)},
    fass=lambda k: (k.st.append(k.st[-1] @ Matrix.Diagonal((.74, .74, .74, 1))), cask(k, (0, 0, 0), 1, HO, LED2, 0x3a3f46), lat(k, [(.149, .1), (.149, .16)], T, 8, cap=False, m='t'), k.st.pop(), funke(k, LUNTE)),
    ross={'*': ross40, 'scout': lambda k: ross40(k, 0xc9a06a, 0xf0e4cc, federn=False), 'rider': lambda k: ross40(k, 0x7a4a30, 0x20140f, sock=0xeee4d0), 'rider_1': lambda k: ross40(k, 0x4a352c, 0x1c1512), 'knight': lambda k: (ross40(k, 0xe9e4da, 0xb9b2a6, True), rossstirn(k, STA2))[0], 'drag': lambda k: ross40(k, 0xa8704a, 0x3a241a, federn=False)},
    sitz={'*': (WE, LED2), 'scout': (WE, LED), 'rider': (KAR, LED2), 'rider_1': (STA2, STA2), 'knight': (STA, STA2), 'drag': (KA, LED2)})
G40 = globals()
# ====================================================================== eigene Einheit: Armbrustschütze mit Setzschild
class V40p:
    """u_f40: Schütze im Kettenhemd unter dem Wappenrock, bezogene Schaller; auf dem Rücken der Setzschild (schild=True)"""
    flinte = None; gewehrschuetzen = False; nr = 40; haut = H40
    def __init__(s, schild): s.s = schild
    def __call__(s, feld, r, k, *a): f = s.F.get(feld); return f(s, k, *a) if f else V40(feld, r, k, *a)
    F = dict(bein=lambda s, k: hose(k, KAR, LED2, .96, WE), arm=lambda s, k: dict(c=KET, faust=LED, w=1.03, zier=zi(puff40(T, 1.08), stulpe(T, 1.1, .45, .8)), haut=None), rumpf=lambda s, k: (wams40(k, T, GO, 1.05, LED2, True, schlitz=False), strap(k, 1, LED2, .024), k.st.append(k.st[-1] @ Matrix.Translation((.012, .33, .093)) @ Matrix.Rotation(-.12, 4, 'X')), leu40(k, .12, 0, GO, 1, False), k.st.pop(), bolzen40(k)), kopf=lambda s, k: (schaller40(k, T, GO, WE, True, True), lat(k, [(.125, .375), (.098, .415), (.076, .45)], KET, 8, s=(1, 1, .9), cap=False)),
             armbrust=lambda s, k, H: balestra40(k, H, 1.08), ruecken=lambda s, k: s.s and (k.st.append(k.st[-1] @ Matrix.Translation((0, .075, -.135)) @ Matrix.Rotation(PI, 4, 'Y') @ Matrix.Rotation(-.06, 4, 'X')), pavese40(k, .43, .6), k.st.pop(), [k.tube(LED2, [(q * .08, .4, .07), (q * .085, .43, 0), (q * .08, .36, -.12)], .011, 3) for q in (1, -1)]))
ALL = {n: U(sparsam(figur(V40, r), G40)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f40{'_1' if r.endswith('_1') else ''}"]} | {'u_f40': U(sparsam(figur(V40p(True), 'xbow'), G40)), 'u_f40_1': U(sparsam(figur(V40p(False), 'xbow'), G40)), 'p_pavese': U(p_pavese)} | spaete(V40, g40, STA, WE, G40)
