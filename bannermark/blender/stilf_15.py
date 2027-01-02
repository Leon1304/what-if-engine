# Neuer Bildstil: Truppen der Mongolen (Volk 15). Schräg geschlossener Deel mit Goldborte und Schärpe, Spitzhüte mit hochgeschlagenem Pelzrand und wehenden Bändern, Lamellenpanzer aus Leder, Helme mit Rossschweif, kleine zottige Pferde
#   Blender -b --factory-startup --python bannermark/blender/stilf_15.py      danach: node bannermark/tools/pack.mjs st15 sh15      Ansehen: … -- bild.png [fern] [musk …]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
import stilkit as _K
def _fest(alt):
    """Beim Kürzen der Fernfassung bleiben Unterarme stehen, sonst schwebt die Hand"""
    def f(k, *a, **kw):
        if getattr(k, '_grob', 0): return alt(k, *a, **kw)
        with wichtig(k): return alt(k, *a, **kw)
    return f
_K.arm = _fest(_K.arm)
stange = _K.stange = _fest(_K.stange); axt = _K.axt = _fest(_K.axt)      # Spitzen und Schneiden ebenso
def klinge(k, H, *a, **kw):
    """Schwert, dessen Griff auch in der Fernfassung stehen bleibt"""
    with wichtig(k): schwert(k, H, *a, **kw)
S.GOLD = M_GOLD; S.GRENZE[False] = (1330, 2000); S.GRENZE[True] = (7900, 11000)
WEIN, TANN, LEDER, LEDER2, ROSS, BLAU, ORANGE, HOSE = 0x93332c, 0x3f6a50, 0x8a5433, 0x6b3f28, 0x2f2723, 0x2b62ac, 0xd9692c, 0x5a4636
HM, HM2 = HAUT_OLIV, HAUT_BRAUN
def baender(k, c=ROT, l=.2, p=(0, .13, -.095)):
    """Zwei Hutbänder, wehen nach hinten"""
    with im_kopf(k): [tuch(k, cc, lambda u, v, e=e: (p[0] + e * (.012 + .05 * v) + (u - .5) * .03, p[1] - (.5 * l + .02) * v + .02 * math.sin(v * 5 + e), p[2] - l * v), 1, 3) for e, cc in ((1, c), (-1, c))]
def mhut(k, c=T, pelz=FELL_BRAUN, h=.15, band=ROT, lappen=True, knauf_=ORANGE):
    """Spitzhut mit steil hochgeschlagenem Pelzrand, vorn eingekerbt, Knauf und Bänder"""
    with im_kopf(k), wichtig(k):
        haube(k, [c, tint(c, 1.08), c, c], [(.094, .115), (.095, .15), (.07, .15 + h * .42), (.034, .15 + h * .82), (.0, .15 + h)], .03)
        n = q(20, 11); R = lambda a: (1 - .42 * max(0, math.cos(a)) ** 6)
        rohr(k, pelz, [(math.sin(a) * .103, .136 + .012 * R(a) - .03 * max(0, -math.cos(a)), math.cos(a) * .106, .02, .034 * R(a)) for a in [i / n * TAU for i in range(n + 1)]], q(9, 6), 1, mt(pelz), up=(0, 1, 0), ends=(False, False), fold=lambda t, h_: 1 + .08 * math.cos(h_ * 5 + t * 70)); kugel(k, knauf_, (0, .157 + h, 0), .016, 8, mt(knauf_)); q(1, 0) and strang(k, GOLD, [(0, .15 + h, .004), (.0, .15 + h * .5, .066), (0, .16, .094)], .005, 5)
        if lappen: [platte(k, pelz, [(-.018, .03), (.018, .03), (.014, -.04), (-.014, -.04)], .016, (e * .084, .1, -.01), (0, e * PI / 2, 0), m=mt(pelz)) for e in (1, -1)]
    band and baender(k, band)
def mhelm(k, c=STAHL, schweif=ROSS, pelz=None, behang=LEDER2): spitzkappe(k, c, M_GOLD, pelz, behang, schweif, .25)
def deel(k, c=T, c2=GOLD, sch=ROT, l=.06, pelz=None, hose=HOSE):
    """Mantel, rechts übergeschlagen, breite Schärpe; pelz = Saum aus Pelz"""
    mantelkleid(k, c, c2, l, .15, None, None, True, True); schaerpe(k, sch)
    if pelz: n = q(20, 10); rohr(k, pelz, [(math.sin(a) * .147, l + .006, math.cos(a) * .127, .014, .02) for a in [i / n * TAU for i in range(n + 1)]], q(7, 5), 1, mt(pelz), up=(0, 1, 0), ends=(False, False))
def panzer(k, c=LEDER, schnur=T, n=5, y0=.27): lamellen(k, c, schnur, n, y0, .5, False)
def schurz(k, c=LEDER, schnur=T, y=.1):
    """Lamellenschöße über dem Deel, seitlich und vorn"""
    for a in (-.95, .95, PI): 
        for j in range(3): r = .14 + .012 * j; gitter(k, [[(math.sin(a + u) * (r + .014 * v) * 1.04, .275 - .052 * j - .05 * v, math.cos(a + u) * (r + .014 * v) * .88) for u in (-.55, -.18, .18, .55)] for v in (0, .8, 1)], lambda q_, i, j=j: (schnur if q_ == 1 else c, .88 + .18 * (i % 2)), False, (math.sin(a), 0, math.cos(a)), False)
def platte_s(c=LEDER, schnur=T): return lambda k, s: sode(k, s, c, schnur)
def sonnenschild(k, H, r=.14, pf=False, c2=WEISS): schild(k, ((-.045, H[1], H[2] + .05) if not pf else (-.1, H[1], H[2])), 'rund', (r, r), -.4 if not pf else -1.05, -.1 if not pf else 0, muster('ring', T, c2, GOLD), LEDER2, .035, M_GOLD, lambda k: [kugel(k, M_GOLD, (math.sin(a) * r * .72, math.cos(a) * r * .72, .012), .011, 6) for a in [i / 6 * TAU for i in range(q(6, 0))]])
def rlanze(k, H, art='blatt', L=1.02, c=STAHL, sch=ROSS): stange(k, H, art, L, c=c, holz=0x8a3a2a, band=T, quaste=sch)
def scheide_(k): scheide(k, .3, LED2, True, .05)
def hocker(k, **kw): pluderhose(k, HOSE, LEDER2, True, **kw)
AR = dict(c=T, auf=GOLD, haut=HM)
# ---------- Fußvolk ----------
def speer0(k): deel(k, T, WEISS, ROT); hocker(k); kopf(k, HM, None, 'schnurr', haare=False); mhut(k, LEDER, FELL_BRAUN, .1, None); arme(k, 'steht', lambda k, H: rlanze(k, H, 'blatt', .98), lambda k, H: sonnenschild(k, H, .12), **{**AR, 'auf': WEISS})
def speer1(k): deel(k, T, GOLD, ROT); panzer(k); schurz(k); hocker(k); kopf(k, HM, None, 'voll', haare=False); mhelm(k, schweif=T); arme(k, 'steht', lambda k, H: rlanze(k, H, 'breit', 1.08), lambda k, H: sonnenschild(k, H, .155), **AR, beide=platte_s())
def saebel0(k): deel(k, T, WEISS, ORANGE); scheide_(k); hocker(k); kopf(k, HM, None, None, haare=False); mhut(k, WEIN, FELL_GRAU, .12, None); arme(k, 'steht', lambda k, H: klinge(k, H, .4, 'saebel'), lambda k, H: sonnenschild(k, H, .12), **{**AR, 'auf': WEISS})
def saebel1(k): deel(k, WEIN, GOLD, T); panzer(k, STAHL2, T, 6); schurz(k, STAHL2); scheide_(k); hocker(k); umhang(k, T, .3); kopf(k, HM, None, 'schnurr', haare=False); mhelm(k, STAHL, ROSS, FELL_BRAUN); arme(k, 'steht', lambda k, H: klinge(k, H, .46, 'saebel'), lambda k, H: sonnenschild(k, H, .16), c=WEIN, auf=GOLD, haut=HM, beide=platte_s(STAHL2))
def bogen0(k): deel(k, T, WEISS, LEDER); koecher(k); hocker(k); kopf(k, HM, None, 'schnurr', haare=False); mhut(k, T, FELL_HELL, .13, ROT); arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .31, LEDER, ELFEN), **{**AR, 'auf': WEISS})
def bogen1(k): deel(k, T, GOLD, ORANGE, .06, FELL_BRAUN); panzer(k, LEDER, WEIN, 5); koecher(k); hocker(k); kopf(k, HM, None, 'voll', haare=False); mhelm(k, M_BRONZE, T, FELL_BRAUN); arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .35, WEIN, ELFEN), **AR, schiene=LEDER2)
def fussbogner(k): deel(k, T, GOLD, WEIN, .04, FELL_HELL); fellweste(k, LEDER, .3, .02); koecher(k); hocker(k); kopf(k, HM2, None, 'schnurr', haare=False); mhut(k, T, FELL_HELL, .2, GOLD); arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .38, ROT, ELFEN), **{**AR, 'haut': HM2}, schiene=LEDER2)
def kitai(k):
    """Armbruster aus Kitai: langer Plattenrock, Tuchhut"""
    mantelkleid(k, TANN, T, .05, .15, None, None, True, False); lamellen(k, STAHL2, T, 5, .27, .48, True); guertel(k, LED2); hocker(k); kopf(k, HM, None, 'schnurr', haare=False); eisen = [(.15, .116), (.1, .136), (.088, .16), (.05, .2), (0, .215)]
    with im_kopf(k), wichtig(k): haube(k, [STAHL2, STAHL, STAHL2, STAHL], eisen, .01); dreh(k, T, [(.095, .142), (.09, .158), (.084, .166)], q(18, 10), 't'); rohr(k, ROT, [(0, .21, 0, .012, .012), (0, .27, -.01, .022, .022), (-.01, .25, -.05, .012, .012)], 7, 2)
    arme(k, 'armbrust', lambda k, H: armbrust(k, H), None, c=TANN, auf=T, haut=HM)
def arbeiter(k): deel(k, LEDER, T, T); hocker(k); kopf(k, HM2, None, 'schnurr', haare=False); mhut(k, T, FELL_BRAUN, .1, None); arme(k, 'haengt', None, None, c=LEDER, auf=T, haut=HM2)
def arbeiterin(k):
    """Hirtin mit hohem Filzhut, Zöpfen und Weste"""
    robe(k, T, GOLD, .03, None, ORANGE, .15); schaerpe(k, WEISS, False); hemd(k, WEIN, 1.1, 1.12, unten=.3); stiefelbeine(k, HOSE, LEDER2); kopf(k, HM, HAAR, None); haar(k, 'zopf')
    with im_kopf(k), wichtig(k): haube(k, [WEIN, T, WEISS, T], [(.094, .118), (.09, .15), (.06, .2), (.052, .25), (0, .262)], .02); [strang(k, M_KUPFER, [(e * .09, .13, .03), (e * .1, .08, .03), (e * .096, .03, .03)], .006, 5) for e in (1, -1)]
    arme(k, 'haengt', None, None, c=T, auf=GOLD, haut=HM)
def sz(k): platte(k, GOLD, [(-.09, .02), (-.06, -.05), (0, -.08), (.06, -.05), (.09, .02), (.05, -.015), (0, -.035), (-.05, -.015)][:8] if 0 else [(-.05, -.02), (0, -.07), (.05, -.02), (0, .03)], .008, (0, -.02, 0)); kugel(k, GOLD, (0, .06, .004), (.032, .032, .006), 10)
def banner_(k):
    """Tug-Träger: großes Feldzeichen mit Rossschweifen"""
    deel(k, WEIN, GOLD, T, .05, FELL_HELL); q(1, 0) and panzer(k, LEDER, GOLD); q(1, 0) and umhang(k, T, .32); hocker(k); kopf(k, HM, None, 'voll', haare=False); mhelm(k, M_BRONZE, ROT, FELL_HELL)
    def spitze(k): dreh(k, M_GOLD, [(.02, 0), (.075, .01), (.075, .03), (.02, .045), (.03, .09), (0, .2)], q(12, 7)); [rohr(k, cc, [(math.sin(a) * .05, .01, math.cos(a) * .05, .014, .014), (math.sin(a) * .072, -.07, math.cos(a) * .072, .02, .02), (math.sin(a) * .078, -.2, math.cos(a) * .078, .004, .004)], q(6, 4), 1) for a, cc in [(i / 7 * TAU, ROSS if i % 2 else WEISS) for i in range(7)]]
    arme(k, 'steht', lambda k, H: banner(k, H, 'zungen', .44, .42, sz, spitze, c2=GOLD), lambda k, H: horn(k, H, ELFEN), c=WEIN, auf=GOLD, haut=HM, beide=platte_s())
def handrohr(k):
    """Handrohr mit dickem Messingtopf"""
    deel(k, 0x4a5a72, T, T, .07); riemen(k, 1); tasche(k); hocker(k); kopf(k, HM, None, 'voll', haare=False); mhut(k, ROT, FELL_GRAU, .1, None); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'donner', HOLZ2, M_BRONZE), None, c=0x4a5a72, auf=T, haut=HM)
def buu(k):
    """Buu-Schütze mit Gabelstütze unter dem Lauf"""
    deel(k, T, GOLD, WEIN, .06, FELL_BRAUN); patronengurt(k, 1); pulverhorn(k); hocker(k); kopf(k, HM, None, 'schnurr', haare=False); mhut(k, ROT, FELL_BRAUN, .16, T)
    def g(k, H): gewehr(k, H, 'jezail', HOLZ, M_GOLD); [strang(k, HOLZ2, [(H[0] - .02, H[1] + .02, H[2] + .3), (H[0] - .02 + e * .03, H[1] - .1, H[2] + .36), (H[0] - .02 + e * .05, H[1] - .2, H[2] + .44)], .007, 5) for e in (1, -1)]
    arme(k, 'gewehr', g, None, **AR)
def anchin(k): deel(k, LEDER, T, T, .08); q(1, 0) and fellweste(k, FELL_GRAU); riemen(k, 1); pulverhorn(k); hocker(k); umhang(k, T, .26); kopf(k, HM2, None, 'voll', haare=False); tierkopf(k, 'wolf', 0x8f8a84); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HOLZ, M_KUPFER), None, c=LEDER, auf=T, haut=HM2)
def donner(k): deel(k, T, GOLD, LEDER); riemen(k, 1); riemen(k, -1); hocker(k); [kugel(k, 0x3c3a42, (e * .1, .24, .09), .034, 9) for e in (1, -1)]; kopf(k, HM, None, 'schnurr', haare=False); mhut(k, LEDER2, FELL_BRAUN, .055, None); arme(k, 'wurf', lambda k, H: granate(k, H, .042), None, **AR, schiene=LEDER2)
def schamane(k):
    """Schamane: Federhaube, Bandgewand, Rahmentrommel"""
    robe(k, WEISS, T, .0, None, BLAU, .156); schulterkragen(k, T, .15, .42, 9, GOLD); stiefelbeine(k, HOSE, LEDER2); [tuch(k, c, lambda u, v, a=a: (math.sin(a) * (.135 + .025 * v) + (u - .5) * .026, .27 - .2 * v, math.cos(a) * (.12 + .025 * v)), 1, 2) for a, c in [(i / 8 * TAU + .3, (BLAU, T, ROT, GOLD)[i % 4]) for i in range(8)]]; kopf(k, HM, 0xd6d3cc, 'voll'); haar(k, 'lang', 0xd6d3cc)
    with im_kopf(k): reifband(k, LEDER, .122, .089, .03)
    with wichtig(k): federn(k, [(c, x, .165, -.02 - abs(x) * .3, 1.15 - abs(x) * 4) for x, c in ((-.07, BLAU), (-.035, WEISS), (0, T), (.035, WEISS), (.07, BLAU))])
    arme(k, 'locker', lambda k, H: heilstab(k, H, art='ast'), lambda k, H: trommel(k, (H[0], H[1] + .02, H[2] + .07), .1, .04, T, GOLD, 1.3), c=WEISS, auf=T, haut=HM)
def fass_(k): deel(k, 0x4a5a72, T, ORANGE, .08); schuerze(k, LEDER2); hocker(k); kopf(k, HM2, None, 'schnurr', haare=False); mhut(k, T, FELL_BRAUN, .08, None); arme(k, 'fass', None, None, c=0x4a5a72, auf=T, haut=HM2, hand=LEDER2); pulverfass(k)
def kheshig(k): deel(k, BLAU if 0 else WEISS, GOLD, T, .04, FELL_HELL); lamellen(k, M_GOLD, T, 6, .262, .5, False); schurz(k, M_GOLD); hocker(k); umhang(k, T, .34); kopf(k, HM, None, 'voll', haare=False); mhelm(k, M_GOLD, WEISS, FELL_HELL, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ2, M_GOLD), None, c=WEISS, auf=T, haut=HM, beide=platte_s(M_GOLD))
def repetier(k): deel(k, TANN, T, T, .05); patronengurt(k, 1); patronengurt(k, -1); hocker(k); kopf(k, HM, None, 'schnurr', haare=False); mhut(k, ROT, FELL_HELL, .13, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, c=TANN, auf=T, haut=HM)
# ---------- Reiter ----------
def ross(k, c, maehne, saum=GOLD, l=.2, za=0, quaste=ROT): pferd(k, c, maehne); decke(k, T, saum, l, za, quasten=quaste); brustgurt(k, LEDER2, M_GOLD, quaste)
def reiter_(k, koerper_, kopf_, haltung='reiter', re=None, li=None, hose=HOSE, bart='schnurr', haut=HM, **kw):
    reitbeine(k, hose, LEDER2)
    with sitz(k): koerper_(k); kopf(k, haut, None, bart, haare=False); kopf_(k)
    arme_reiter(k, haltung, re, li, **{**AR, 'haut': haut, **kw})
def ober(k, c=T, c2=GOLD, sch=ROT): hemd(k, c); [strang(k, c2, [(-.055, .508, .066), (-.02, .47, .1), (.04, .4, .11), (.084, .31, .085)], .01, 6)]; schaerpe(k, sch, False)
def koecher_(k, c=LEDER2): rohr(k, c, [(-.16, .36, -.1, .035, .035), (-.168, .57, -.16, .045, .045)], q(9, 6), 1); [rohr(k, WEISS if i % 2 else T, [(-.168 + x, .57, -.16 + z, .008, .008), (-.17 + x, .66, -.18 + z, .015, .004)], 5, 1, 'v' if i % 2 else 't') for i, (x, z) in enumerate(((-.018, 0), (.018, .01), (0, -.02), (0, .022)))]
def pfeilreiter(k): ross(k, 0xc08a52, 0x3a2418); koecher_(k); reiter_(k, lambda k: ober(k), lambda k: mhut(k, T, FELL_BRAUN, .17, ROT), 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .32, WEIN, ELFEN))
def alginchi(k): ross(k, 0x9a6238, 0x2c1c14); reiter_(k, lambda k: ober(k, T, WEISS), lambda k: mhut(k, WEIN, FELL_GRAU, .1, None), 'reiter', lambda k, H: rlanze(k, H, 'blatt', .98), lambda k, H: sonnenschild(k, H, .115, True))
def alginchi1(k): ross(k, 0x4a3026, 0x1f1512, GOLD, .23, 4); reiter_(k, lambda k: (ober(k, T), panzer(k)), lambda k: mhelm(k, STAHL, T, FELL_BRAUN), 'reiter', lambda k, H: rlanze(k, H, 'widerhaken', 1.06), lambda k, H: sonnenschild(k, H, .14, True), bart='voll', beide=platte_s())
def rosspanzer(k, c, c2):
    """Lamellendecke vorn und seitlich, mit Kopfplatte"""
    panzerdecke(k, c, c2)
def lanzer(k): pferd(k, 0x8f8a86, 0x2c2826); rosspanzer(k, LEDER, tint(LEDER, .7)); decke(k, T, GOLD, .16, 5); reiter_(k, lambda k: (ober(k, WEIN), lamellen(k, STAHL2, T, 6, .262, .5, False)), lambda k: mhelm(k, STAHL, T, None, STAHL2), 'reiter', lambda k, H: rlanze(k, H, 'breit', 1.14), lambda k, H: sonnenschild(k, H, .15, True), bart='voll', c=WEIN, beide=platte_s(STAHL2))
def spaeher(k): ross(k, 0xe0cba2, 0x5a3c28, WEISS, .15); satteltaschen(k, LEDER); reiter_(k, lambda k: ober(k, TANN, T, T), lambda k: mhut(k, T, FELL_HELL, .13, WEISS), 'zuegel', lambda k, H: horn(k, H, ELFEN, s=1.2), None, c=TANN, auf=T, haut=HM2)
def buureiter(k): ross(k, 0xe9e2d4, 0xb8b0a4, ROT); holster(k); reiter_(k, lambda k: (ober(k, T, GOLD, WEIN), patronengurt(k, 1)), lambda k: mhut(k, ROT, FELL_BRAUN, .15, T), 'gewehr', lambda k, H: gewehr(k, H, 'karabiner', HOLZ, M_GOLD), None)
def baatar(k): pferd(k, 0x3a2c28, 0x1a1412); rosspanzer(k, STAHL2, tint(STAHL2, .72)); decke(k, T, GOLD, .18, 6); reiter_(k, lambda k: (ober(k, T), lamellen(k, STAHL, T, 7, .255, .505, False), q(1, 0) and umhang(k, T, .28)), lambda k: mhelm(k, STAHL, ROT, FELL_GRAU, STAHL2), 'reiter', lambda k, H: rlanze(k, H, 'glefe', 1.16, STAHL, ROT), None, bart='voll', auf=STAHL2, schiene=STAHL, beide=platte_s(STAHL))
def uurga(k):
    """Pferdefänger: lange Birkenstange mit Seilschlinge, Lasso am Sattel"""
    ross(k, 0xd9c29a, 0x3a2a20, WEISS, .17); rohr(k, 0xd9c08a, [(math.sin(a) * .055 - .17, .46 + math.cos(a) * .055, -.1, .012, .012) for a in [i / q(12, 8) * TAU for i in range(q(12, 8) + 1)]], 5, 1)
    def fang(k, H):
        rohr(k, 0xd8bb84, [(H[0], H[1] - .3, H[2] - .12, .013, .013), (H[0], H[1], H[2], .013, .013), (H[0] + .02, H[1] + .5, H[2] + .1, .011, .011), (H[0] + .02, H[1] + .98, H[2] + .26, .008, .008)], 6, 2); dreh(k, T, [(.016, -.02), (.02, 0), (.016, .02)], 8, 't', (H[0] + .01, H[1] + .25, H[2] + .05)); n = q(18, 11); m = (H[0] + .02, H[1] + .86, H[2] + .32)
        with wichtig(k): strang(k, 0xefe0b8, [(m[0] + math.sin(a) * .1, m[1] + math.cos(a) * .13, m[2] + .03 * math.cos(a)) for a in [i / n * TAU for i in range(n + 1)]], .009, 5)
    reiter_(k, lambda k: ober(k, TANN, GOLD, T), lambda k: mhut(k, T, FELL_BRAUN, .16, ORANGE), 'reiter', fang, None, c=TANN, auf=T, haut=HM2)
def naqqara(k):
    """Zwei große Kesselpauken auf dem Kamel, Schläger in beiden Händen"""
    kamel(k, 0xcf9f62, 0x8a5c34, T, GOLD)
    with reiter(k, KAMEL):
        for e in (1, -1):
            with k.at((e * .29, .42, .12), 0, 1, .25, -e * .3), wichtig(k): dreh(k, [M_KUPFER, M_KUPFER, T, T, GOLD, ELFEN], [(.03, -.15), (.1, -.1), (.135, -.02), (.14, .035), (.14, .05), (.13, .062), (0, .064)], q(16, 9), None or 'v') if 0 else (dreh(k, M_KUPFER, [(0, -.17), (.08, -.13), (.125, -.05), (.135, .0)], 22), dreh(k, T, [(.137, -.01), (.14, .04)], 22, 't'), dreh(k, [GOLD, ELFEN], [(.144, .036), (.14, .056), (0, .06)], 22), dreh(k, ROT, [(.05, .0605), (0, .062)], q(10, 6)))
        reitbeine(k, HOSE, LEDER2)
        with sitz(k): ober(k, WEIN, GOLD, T); panzer(k, LEDER, GOLD); kopf(k, HM, None, 'voll', haare=False); mhut(k, T, FELL_HELL, .18, ROT)
        schl = lambda k, H: (rohr(k, HOLZ, [(H[0], H[1] + .03, H[2] - .02, .009, .009), (H[0], H[1] - .03, H[2] + .16, .009, .009)], 5, 1), kugel(k, WEISS, (H[0], H[1] - .035, H[2] + .17), .026, 8))
        arme_reiter(k, 'reiter', schl, schl, c=WEIN, auf=T, haut=HM, beide=platte_s())
# ---------- Jurtenkarren ----------
def rad_f(k, i, p, r, c=ORANGE, n=8, w=.045, reifen=LEDER2):
    """Speichenrad als bewegliches Teil wheel<i>"""
    with k.part(f'wheel{i}', p), wichtig(k):
        m = q(20, 12); P = [(r - .045, -w / 2), (r, -w / 2), (r, w / 2), (r - .045, w / 2), (r - .045, -w / 2)]; dreh(k, [c, reifen, c, tint(c, .8)], P, m, r=(0, 0, PI / 2)); dreh(k, GOLD, [(0, -.045), (.04, -.04), (.04, .04), (0, .045)], 8, r=(0, 0, PI / 2)); [rohr(k, c, [(0, 0, 0, .014, .014), (0, math.cos(a) * (r - .03), math.sin(a) * (r - .03), .012, .012)], q(5, 4), 1, up=(1, 0, 0)) for a in [j / n * TAU for j in range(n)]]
def ochse_f(k, x, z, c, i0, horn=.1, h=.27, sattel_=T, hell=1.5):
    """Zugochse, Rumpfmitte (x, z), Beine leg<i0>… mit Hüfte auf Höhe h"""
    with k.at((x, 0, z)):
        rohr(k, c, [(0, .36, -.3, .05, .06), (0, .37, -.26, .088, .1), (0, .36, -.08, .1, .115), (0, .38, .1, .1, .12), (0, .41, .2, .08, .1), (0, .43, .29, .055, .07)], q(14, 8), q(2, 1)); rohr(k, c, [(0, .45, .25, .05, .055), (0, .45, .33, .056, .06), (0, .41, .42, .044, .046)], q(12, 7), q(2, 1)); rohr(k, tint(c, hell), [(0, .405, .41, .046, .042), (0, .39, .46, .04, .034)], q(10, 6), 1)
        for e in (1, -1): rohr(k, [ELFEN, ELFEN, 0x6a5a48], [(e * .04, .495, .31, .017, .017), (e * (.04 + horn), .52, .33, .014, .014), (e * (.045 + horn), .6, .35, .003, .003)], q(8, 5), 1, up=(0, 0, 1)); platte(k, tint(c, .85), [(0, -.018), (.06, -.01), (.06, .012), (0, .018)], .012, (e * .045 if e > 0 else -.045, .455, .3), (0, 0 if e > 0 else PI, -.2)); kugel(k, 0x1d1512, (e * .043, .465, .375), .009, 6)
        rohr(k, tint(c, .8), [(0, .42, -.3, .01, .01), (0, .3, -.335, .008, .008), (0, .2, -.335, .016, .016)], 5, 1); sattel_ is not None and gitter(k, [[(s_, y, z_) for s_, y in ((-.112, .33), (-.1, .43), (0, .505), (.1, .43), (.112, .33))] for z_ in (-.16, -.02, .1)], lambda a, b: sattel_, False, (0, 1, 0), False)
    for j, (e, dz) in enumerate(((1, .19), (-1, .19), (1, -.19), (-1, -.19))):
        p = (x + e * .075, h, z + dz)
        with k.part(f'leg{i0 + j}', p), wichtig(k): k.gleich = 1; rohr(k, c, [(0, .05, 0, .045, .05), (0, .14 - h, .005, .026, .028), (0, .05 - h, 0, .022, .024)], 9, 1); rohr(k, 0x33261f, [(0, .05 - h, 0, .027, .03), (0, -h, .008, .034, .038)], 9, 1); k.gleich = 0
def jurtenkarren(k):
    """Zusammengepackte Jurte: Filzrollen unter Sternhaube, Scherengitter an den Seiten, Rauchkranz obenauf"""
    ochse_f(k, 0, .51, 0x8a5f42, 0); [rad_f(k, i, (e * .3, .25, -.56), .25) for i, e in enumerate((1, -1))]; rohr(k, LEDER2, [(-.29, .25, -.56, .02, .02), (.29, .25, -.56, .02, .02)], 6, 1)
    [rohr(k, HOLZ, [(e * .13, .36, -.9, .018, .018), (e * .13, .35, -.1, .018, .018), (e * .13, .4, .6, .014, .014)], 6, 1) for e in (1, -1)]; rohr(k, ROT, [(-.16, .5, .66, .022, .022), (.16, .5, .66, .022, .022)], 7, 1)
    platte(k, HOLZ, [(-.24, -.42), (.24, -.42), (.24, .42), (-.24, .42)], .04, (0, .39, -.55), (-PI / 2, 0, 0))
    with wichtig(k):
        for y, x, c in ((.5, -.13, WEISS), (.5, .13, WEISS), (.66, 0, WEISS)): rohr(k, c, [(x, y, -.93, .1, .1), (x, y, -.17, .1, .1)], q(14, 8), 1, 'v'); [rohr(k, LEDER, [(x, y, z - .015, .104, .104), (x, y, z + .015, .104, .104)], q(14, 8), 1) for z in (-.75, -.35)]; [dreh(k, [0xd9ccb0, WEISS], [(.06, 0), (.03, .006), (0, .006)], q(10, 6), 'v', (x, y, -.17), (PI / 2, 0, 0))]
        gitter(k, [[(x, y, z_) for x, y in ((-.25, .45), (-.2, .62), (-.1, .76), (0, .8), (.1, .76), (.2, .62), (.25, .45))] for z_ in (-.84, -.72, -.38, -.26)], lambda a, b: GOLD if a != 1 else T, False, (0, 1, 0), True); dreh(k, [ORANGE, tint(ORANGE, 1.2), ORANGE], [(.14, 0), (.15, .03), (.11, .04), (.11, 0)], q(18, 10), 'v', (0, .8, -.55)); [rohr(k, ORANGE, [(math.cos(a) * .12, .83, -.55 + math.sin(a) * .12, .011, .011), (-math.cos(a) * .12, .83, -.55 - math.sin(a) * .12, .011, .011)], 5, 1) for a in (.4, .4 + PI / 2)]
    for e in (1, -1): [rohr(k, ROT, [(e * .262, .42, z, .008, .008), (e * .262, .62, z + d, .008, .008)], 5, 1) for z in [-.88 + i * .11 for i in range(q(7, 4))] for d in (.1, -.1)]
    with k.at((.17, .4, -.12)): rohr(k, 0x8a3a2a, [(0, 0, 0, .012, .012), (0, .5, 0, .01, .01)], 6, 1); dreh(k, M_GOLD, [(.012, .5), (.035, .51), (.012, .53), (0, .58)], 7); tuch(k, T, lambda u, v: (.01 - .004 * v, .48 - .14 * u - .03 * v, -.02 - .22 * v), 2, 3)
FIG = volk(u_yurtcart=jurtenkarren, u_sword_f15=saebel0, u_sword_f15_1=saebel1, u_spear_f15=speer0, u_spear_f15_1=speer1, u_archer_v15=fussbogner, u_archer_f15=bogen0, u_archer_f15_1=bogen1, u_xbow_f15=kitai, u_worker_f15=arbeiter, u_worker_f15_1=arbeiterin, u_banner_f15=banner_, u_musk_v15=buu, u_skirm_f15=anchin, u_gren_f15=donner, u_gunner_f15=handrohr, u_healer_f15=schamane, u_keg_f15=fass_, u_guard_v15=kheshig, u_rep_f15=repetier,
    u_f15=pfeilreiter, u_knight_f15=lanzer, u_rider_f15=alginchi, u_rider_f15_1=alginchi1, u_scout_f15=spaeher, u_drag_v15=buureiter, u_cuir_v15=baatar, u_sp15a_v15=uurga, u_sp15b_v15=naqqara, reiter=('u_yurtcart', 'u_f15', 'u_sp15a_v15', 'u_sp15b_v15'))
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(15, FIG)
