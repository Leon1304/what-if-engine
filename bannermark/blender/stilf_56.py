# Neuer Bildstil: Truppen der Ungarn (Volk 56). Verschnürte Dolmane, Pelzüberwurf und Kalpak der Husaren, bestickte Westen, weite weiße Hosen und Filzmäntel der Hirten, geschwungene Husarenschilde, schwarze Rüstungen der Schwarzen Schar
#   Blender -b --factory-startup --python bannermark/blender/stilf_56.py      danach: node bannermark/tools/pack.mjs st56 sh56      Ansehen: … -- bild.png [fern] [musk …]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilf_39 import rohr_kragen, spitzhut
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
S.GOLD = M_GOLD; S.GRENZE[False] = (1480, 2180); S.GRENZE[True] = (7900, 11200)
PAPR, LEINEN, FILZ, RAPPE, GRUENW, ATTILA, DST, DST2, STF = 0xb8342a, 0xf0e6cf, 0xe3d8c2, 0x332a2a, 0x3f7048, 0x7c4f38, 0x565e6a, 0x6d7683, 0x2f2628
def bz(x, y, d=1.07, o=.006): a, b, z = rad(y); return b * d * math.sqrt(max(.05, 1 - (x / (a * 1.06)) ** 2)) + z + o
def schnuere(k, c=GOLD, n=5, d=1.07, w=.062, o=.008):
    """Querschnüre des Dolmans mit Knöpfen in der Mitte und an den Enden"""
    with wichtig(k):
        for i in range(q(n, max(3, n - 2))):
            y = .468 - i * (.168 / (q(n, max(3, n - 2)) - 1)); B = w * (1 - i * .09); strang(k, c, [(x * B, y + .006 * abs(x), bz(x * B, y, d, o)) for x in q((-1, -.5, 0, .5, 1), (-1, 0, 1))], q(.0072, .009), q(6, 4)); [kugel(k, c, (x * B, y, bz(x * B, y, d, o + .003)), .0095, q(7, 5)) for x in q((-1, 0, 1), (0,))]
def dolman(k, c=T, schnur=GOLD, l=.2, pelz=None, guert=PAPR, kragen=None):
    """Enge Jacke mit kurzem Schoß, Stehkragen, Schnüren und gewickelter Schärpe"""
    hemd(k, c, 1.04, 1.06); schoss(k, c, l, .128, .285, 7, .04, pelz or schnur, breit=.016 if pelz else .012); rohr(k, kragen or c, [(0, .498, 0, .076, .066), (0, .53, -.002, .062, .056)], q(18, 10), 1, mt(kragen or c), (.9, 1.1)); schnuere(k, schnur); guert is not None and schaerpe(k, guert, False)
def pelzueber(k, c=T, pelz=FELL_BRAUN, schnur=GOLD):
    """Pelzbesetzte Jacke, lose über die linke Schulter gehängt, mit leerem Ärmel"""
    with wichtig(k):
        R = [[(-.06 - .115 * math.sin(a), y, -.015 - b * math.cos(a)) for a in [-.35 + 2.3 * i / q(9, 5) for i in range(q(9, 5) + 1)]] for y, b in ((.515, .075), (.45, .12), (.36, .135), (.27, .14))]; gitter(k, R, lambda j, i: (c, 1.05 - .08 * j), False, (-1, .3, -.4), True)
        rohr(k, pelz, [(*p, .021, .021) for p in R[-1]], q(7, 5), 1, mt(pelz), up=(0, 1, 0)); rohr(k, pelz, [(*R[j][-1], .02, .02) for j in range(4)], q(7, 5), 1, mt(pelz)); rohr(k, pelz, [(*p, .024, .024) for p in R[0]], q(7, 5), 1, mt(pelz), up=(0, 1, 0))
        rohr(k, c, [(-.16, .47, -.06, .03, .034), (-.185, .36, -.09, .034, .036), (-.19, .26, -.11, .032, .034)], q(8, 5), 1, mt(c)); dreh(k, pelz, [(.036, -.02), (.044, 0), (.036, .02)], q(8, 6), mt(pelz), (-.19, .26, -.11)); strang(k, schnur, [(-.07, .49, .07), (0, .47, .1), (.07, .5, .07)], .007, 5)
def kalpak(k, pelz=FELL_BRAUN, beutel=T, h=.25, feder=WEISS, stutz=True):
    """Hohe Pelzmütze mit Tuchbeutel an der Seite und Federstutz"""
    with im_kopf(k), wichtig(k):
        rohr(k, pelz, [(0, .112, -.004, .09, .092), (0, .135, -.003, .102, .103), (0, h - .02, -.006, .112, .112), (0, h, -.006, .1, .1), (0, h + .004, -.006, .03, .03)], q(22, 10), q(2, 1), mt(pelz), (.85, 1.3), fold=lambda t, a: 1 + .03 * math.cos(a * 11 + t * 9))
        beutel is not None and (rohr(k, beutel, [(0, h - .005, -.006, .07, .07), (-.06, h + .03, -.01, .05, .045), (-.125, h - .01, -.01, .036, .034), (-.135, h - .09, -.008, .014, .014)], q(9, 6), q(2, 1), mt(beutel)), kugel(k, GOLD, (-.135, h - .11, -.008), .017, 7))
        if stutz: kugel(k, GOLD, (.045, h - .035, .1), .018, 7); [rohr(k, c, [(.045, h - .02, .098, .007, .007), (.05 + x, h + .08, .085, .018, .01), (.065 + x * 1.6, h + .17, .06, .004, .004)], q(7, 4), q(2, 1), mt(c)) for x, c in ((0, feder), (.03, T))[:q(2, 1)]]
def hirtenhut(k, c=STF, feder=WEISS, band=T, r=.14):
    """Runder Hut mit hochgerollter Krempe, Band und Reiherfeder"""
    with im_kopf(k), wichtig(k): dreh(k, [tint(c, .7), tint(c, 1.2), tint(c, 1.5), c], [(.07, .116), (r, .124), (r + .012, .155), (r - .012, .152), (.08, .128)], q(24, 12), mt(c), (0, 0, -.006)); dreh(k, c, [(.083, .122), (.082, .17), (.07, .197), (0, .2)], q(18, 10), mt(c), (0, 0, -.006)); reifband(k, band, .128, .082, .024); feder and rohr(k, feder, [(.085, .14, -.01, .006, .006), (.105, .23, -.03, .014, .005), (.1, .31, -.06, .003, .003)], 6, q(2, 1), mt(feder))
def gatya(k, c=LEINEN): pluderhose(k, c, LED2, False, weite=1.25)
def weste(k, c=T, stick=PAPR):
    """Bestickte Weste über weißem Hemd"""
    hemd(k, c, 1.1, 1.12, (.75, 1.1), .3); tuch(k, LEINEN, lambda u, v: ((u - .5) * .07, .5 - .19 * v, vorn_z(max(.3, .5 - .19 * v), 1.12) + .021 - abs(u - .5) * .02), 2, 3)
    with wichtig(k):
        for e in (1, -1): [kugel(k, a, (e * .07, y, bz(e * .07, y, 1.13, .006)), (.013, .013, .006), q(7, 5)) for a, y in ((stick, .44), (GOLD, .405), (stick, .37), (GOLD, .335))[:q(4, 2)]]; strang(k, GOLD, [(e * .04, .49, bz(e * .04, .49, 1.13)), (e * .038, .31, bz(e * .038, .31, 1.13))], .007, 5)
def szur(k, c=FILZ, stick=PAPR, l=.24):
    """Weiter Hirtenmantel aus Filz mit besticktem Saum, über die Schultern gehängt"""
    umhang(k, c, l); rohr_kragen(k, c)
    with wichtig(k): [kugel(k, a, (x, l + .065, z), (.022, .026, .012), q(7, 4)) for x, z, a in ((-.1, -.17, stick), (0, -.2, T), (.1, -.17, stick))]
def uschild(k, H, pf=False, g=(.115, .175), zeichen=None, c2=LEINEN, art='schraeg'):
    """Husarenschild: hinten hochgezogene Ecke"""
    schild(k, ((-.045, H[1], H[2] + .05) if not pf else (-.1, H[1] + .03, H[2])), 'tartsche', g, -.4 if not pf else -1.05, -.08, muster(art, T, c2), GOLD, .025, None if zeichen else GOLD, zeichen=zeichen)
def rabe_(k, s=1.):
    """Rabe mit Ring, Wappentier von König Matthias"""
    platte(k, STF, [(x * s, y * s) for x, y in ((-.1, -.06), (-.03, -.055), (.03, -.07), (.05, 0), (.075, .05), (.06, .09), (.02, .085), (0, .04), (-.05, .0))], .012, m='v'); platte(k, GOLD, [(x * s, y * s) for x, y in ((.07, .075), (.075, .05), (.115, .055))], .012); dreh(k, GOLD, [(.014 * s, -.006), (.024 * s, 0), (.014 * s, .006)], 8, p=(.115 * s, .035 * s, 0), r=(PI / 2, 0, 0))
AR = dict(c=LEINEN, auf=T, haut=HAUT)
# ---------- Fußvolk ----------
def speer(k): hemd(k, LEINEN); schoss(k, LEINEN, .19, .135, .285, 9); weste(k, T); gatya(k); guertel(k, PAPR); kopf(k, HAUT, HAAR, 'schnurr'); haar(k, 'lang'); hirtenhut(k, STROH, None); arme(k, 'steht', lambda k, H: stange(k, H, 'blatt', 1.0, band=T), uschild, **AR)
def speer1(k): kettenhemd(k, KETTE, .15, PAPR); hemd(k, T, 1.1, 1.13, unten=.28); guertel(k); beine(k, PAPR, LED2); kopf(k, HAUT, None, 'voll', haare=False); eisenhut(k); arme(k, 'steht', lambda k, H: stange(k, H, 'fluegel', 1.08, band=T), lambda k, H: uschild(k, H, g=(.135, .205), zeichen=lambda k: rabe_(k, .9)), c=KETTE, auf=T, haut=HAUT)
def burgmann(k): dolman(k, T, GOLD, .17); scheide(k); stiefelbeine(k, PAPR, LED); kopf(k, HAUT, None, 'schnurr', haare=False); haar(k, 'lang'); kalpak(k, FELL_BRAUN, PAPR, .2, None, False); arme(k, 'steht', lambda k, H: klinge(k, H, .44, 'saebel', parier=GOLD), uschild, c=T, auf=GOLD)
def burgmann1(k): dolman(k, T, GOLD, .17) if S.FEIN[0] else hemdrock(k, T, GOLD); kuerass(k, STAHL, GOLD); stiefelbeine(k, PAPR, LED2, LED); kopf(k, HAUT, None, 'voll', haare=False); zischaegge(k, STAHL, GOLD, T); arme(k, 'steht', lambda k, H: klinge(k, H, .5, 'saebel', parier=GOLD), lambda k, H: uschild(k, H, g=(.135, .21), zeichen=(lambda k: rabe_(k, .95)) if S.FEIN[0] else None), c=T, auf=PAPR, schiene=STAHL, beide=lambda k, s: schulter(k, s, STAHL))
def szekler(k): hemd(k, LEINEN); schoss(k, LEINEN, .18, .135, .285, 9); weste(k, STF, T); koecher(k); stiefelbeine(k, FILZ, STF); schaerpe(k, T, False); kopf(k, HAUT, HAAR, 'schnurr'); haar(k, 'kurz'); hirtenhut(k, STF, WEISS, r=.11); arme(k, 'bogen', pfeil, rueckbogen, **AR)
def szekler1(k): mantelkleid(k, T, PAPR, .13, .145, LEINEN, PAPR); koecher(k); stiefelbeine(k, FILZ, STF); rohr_kragen(k, FELL_BRAUN); kopf(k, HAUT, None, 'voll', haare=False); spitzhut(k, FILZ, FELL_BRAUN, .2); arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .38), c=T, auf=PAPR, schiene=LED2)
def armbruster(k): steppwams(k, T, LEINEN, .14); riemen(k, 1); guertel(k); tasche(k); beine(k, PAPR, LED2); kopf(k, HAUT2, None, None, haare=False); kettenhaube(k); eisenhut(k); arme(k, 'armbrust', armbrust, None, c=T, auf=LEINEN, haut=HAUT2)
def bauer(k): hemd(k, LEINEN); schoss(k, LEINEN, .19, .135, .285, 9); weste(k, T); gatya(k); schuerze(k, 0x3d4f7a); kopf(k, HAUT, HAAR, 'schnurr'); haar(k, 'kurz'); hirtenhut(k, STF, None, PAPR, .115); arme(k, 'haengt', None, None, **AR)
def baeuerin(k):
    robe(k, PAPR, T, .03, LEINEN, LEINEN, .17, T); weste(k, T, GOLD); barfuss(k, HAUT, schuh=PAPR); kopf(k, HAUT, HAAR, None); haar(k, 'zopf')
    with im_kopf(k), wichtig(k): haube(k, LEINEN, [(.088, .104), (.094, .13), (.08, .172), (.04, .194), (0, .197)], .07); reifband(k, T, .108, .091, .018, .03); [kugel(k, PAPR if i % 2 else GOLD, (math.sin(a) * .095, .14, math.cos(a) * .096), (.014, .014, .01), 6) for i, a in enumerate((-.9, -.45, 0, .45, .9))]
    arme(k, 'haengt', None, None, **AR)
def bannertraeger(k): dolman(k, T, GOLD, .16, FELL_BRAUN); stiefelbeine(k, PAPR, LED); umhang(k, PAPR, .3); kopf(k, HAUT, None, 'schnurr', haare=False); haar(k, 'lang'); kalpak(k, FELL_BRAUN, T, .23); arme(k, 'steht', lambda k, H: banner(k, H, 'zungen', .42, .46, rabe_, c2=LEINEN), None, c=T, auf=GOLD)
def schwarzeschar(k): steppwams(k, T, STF, .15); kuerass(k, DST, GOLD); patronengurt(k, 1); pulverhorn(k); beine(k, STF, LED2); kopf(k, HAUT, None, 'voll', haare=False); morion(k, DST, GOLD, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'donner', HOLZ2), None, c=T, auf=DST, beide=lambda k, s: schulter(k, s, DST2))
def honved(k): dolman(k, T, PAPR, .15, None, None); riemen(k, 1, WEISS); riemen(k, -1, WEISS); guertel(k, WEISS); tornister(k); stiefelbeine(k, 0x9fb0c4, STF, streifen_=PAPR); kopf(k, HAUT, None, 'schnurr', haare=False); tschako(k, STF, GOLD, PAPR, T, .22); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=T, auf=PAPR)
def bakony(k): hemd(k, LEINEN); schoss(k, LEINEN, .19, .135, .285, 9); weste(k, T, GOLD); szur(k); pulverhorn(k); gatya(k); kopf(k, HAUT2, None, 'schnurr', haare=False); haar(k, 'lang'); hirtenhut(k, STF, 0xb8a06a, GRUENW, .15); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'buechse', HOLZ), None, c=LEINEN, auf=PAPR, haut=HAUT2)
def komarom(k): dolman(k, T, GOLD, .14, None, None); riemen(k, 1, LED2); tasche(k); guertel(k, LED2); stiefelbeine(k, LEINEN, STF, gamasche=STF); kopf(k, HAUT, None, 'voll', haare=False); fellmuetze(k, STF, GOLD, PAPR, .27, WEISS); arme(k, 'wurf', granate, None, c=T, auf=PAPR, beide=lambda k, s: epaulette(k, s, GOLD))
def heilerin(k):
    robe(k, LEINEN, T, .0, None, None, .165); weste(k, T, PAPR); schuerze(k, PAPR, .06, .1); heilertasche(k); barfuss(k, HAUT, schuh=PAPR); kopf(k, HAUT, HAAR, None); haar(k, 'zopf')
    with im_kopf(k), wichtig(k): reifband(k, T, .112, .093, .056); reifband(k, GOLD, .108, .095, .014); [kugel(k, M_GOLD if i % 2 else 0xf4ecdc, (math.sin(a) * .097, .172, math.cos(a) * .1), .017, 6) for i, a in enumerate([j / q(12, 7) * TAU for j in range(q(12, 7))])]
    arme(k, 'locker', lambda k, H: heilstab(k, H, art='ast'), korb, **AR)
def sprenger(k): nackt(k, HAUT2); weste(k, T, GOLD) if 0 else schoss(k, LEINEN, .17, .135, .29, 9); guertel(k, PAPR); riemen(k, 1, T); riemen(k, -1, T); gatya(k); kopf(k, HAUT2, None, 'schnurr', haare=False); pelzmuetze(k, PAPR, FELL_BRAUN, .2); arme(k, 'fass', None, None, c=HAUT2, auf=HAUT2, haut=HAUT2, schiene=LED2); pulverfass(k)
def leibgarde(k):
    dolman(k, PAPR, GOLD, .15, FELL_HELL, T); stiefelbeine(k, T, 0xd9b04a, streifen_=GOLD)
    with wichtig(k): gitter(k, [[(-.02 + .17 * math.sin(a), y, -.01 - b * math.cos(a)) for a in [-1.5 + 2.6 * i / q(10, 6) for i in range(q(10, 6) + 1)]] for y, b in ((.51, .08), (.44, .125), (.35, .14), (.25, .145))], lambda j, i: (STF if (i * 2 + j * 3) % 5 == 0 else 0xd9a450, 1.05 - .05 * j), False, (0, 0, -1), True)
    kopf(k, HAUT, None, 'schnurr', haare=False); kalpak(k, FELL_BRAUN, T, .27); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ2, GOLD, bajonett=True), None, c=PAPR, auf=GOLD)
def szeged(k): dolman(k, 0x8d9096, T, .14, None, None); patronengurt(k, 1); guertel(k, LED2); tasche(k); umhang(k, T, .3); stiefelbeine(k, PAPR, LED2); kopf(k, HAUT, None, 'voll', haare=False); kappi(k, T, band=GOLD); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier'), None, c=0x8d9096, auf=T)
def hajduk(k): dolman(k, ATTILA, T, .17, FELL_BRAUN, T); scheide(k, .36, krumm=.3); pulverhorn(k); beine(k, PAPR, LED2); szur(k, 0x8a6a4c, T, .27); kopf(k, HAUT2, None, 'schnurr', haare=False); haar(k, 'lang'); pelzmuetze(k, T, FELL_BRAUN, .2, True, WEISS); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ), None, c=ATTILA, auf=T, haut=HAUT2)
# ---------- Reiter ----------
def ross(k, c, maehne, saum=GOLD, l=.2, za=0, feder=False): pferd(k, c, maehne); decke(k, T, saum, l, za); brustgurt(k, PAPR, GOLD)
def reiter_(k, koerper_, kopf_, haltung='reiter', re=None, li=None, bart='schnurr', haut=HAUT, hose=PAPR, stiefel=STF, hr=None, **kw):
    reitbeine(k, hose, stiefel)
    with sitz(k): koerper_(k); kopf(k, haut, None, bart, haare=False); hr and haar(k, hr); kopf_(k)
    arme_reiter(k, haltung, re, li, **{**AR, 'haut': haut, **kw})
def husar_(k):
    ross(k, 0xe3dcd2, 0xb5aea4, GOLD, .25, 3); reiter_(k, lambda k: (dolman(k, T, GOLD, .2), pelzueber(k, PAPR, FELL_BRAUN)), lambda k: kalpak(k, FELL_BRAUN, T, .26), 'reiter', lambda k, H: klinge(k, H, .54, 'saebel', parier=GOLD), None, hr='lang', c=T, auf=GOLD)
    with wichtig(k): platte(k, T, [(-.045, .05), (.045, .05), (.055, -.06), (0, -.085), (-.055, -.06)], .014, (-.165, .36, -.09), (0, -PI / 2, 0), m='t'); platte(k, GOLD, stern(.03, 6), .01, (-.178, .36, -.09), (0, -PI / 2, 0))
def portalreiter(k): ross(k, 0x8a5334, 0x2a1b14, PAPR, .19, 3); reiter_(k, lambda k: dolman(k, T, LEINEN, .2), lambda k: kalpak(k, FELL_GRAU, PAPR, .2, None, False), 'reiter', lambda k, H: stange(k, H, 'blatt', 1.04, band=PAPR), lambda k, H: uschild(k, H, True, (.1, .15)), hose=0x6a5440, hr='lang', c=T, auf=LEINEN)
def portalreiter1(k): ross(k, 0x4a3026, 0x1d1512, GOLD, .23, 3); reiter_(k, lambda k: (dolman(k, T, GOLD, .2), kuerass(k, STAHL, GOLD, False)), lambda k: zischaegge(k, STAHL, GOLD, PAPR), 'reiter', lambda k, H: (stange(k, H, 'blatt', 1.12, band=PAPR), wimpel_(k, H, 1.12)), lambda k, H: uschild(k, H, True, (.12, .18), lambda k: rabe_(k, .8)), c=T, auf=GOLD)
def wimpel_(k, H, L):
    with wichtig(k): tuch(k, T, lambda u, v: (H[0] + .012 + .17 * u + .012 * math.sin(u * 5), H[1] + L - .42 - v * .09 * (1 - u * .8), H[2] + .05 - .14 * u), 4, 2, lambda u, v: T if v < .5 else LEINEN)
def banderial(k):
    pferd(k, 0xd9d3c8, 0xaaa296); schabracke(k, T, GOLD); rossstirn(k); reiter_(k, lambda k: (kettenhemd(k, KETTE, .2), kuerass(k, STAHL, GOLD)), lambda k: (topfhelm(k), None), 'reiter', lambda k, H: (stange(k, H, 'blatt', 1.16, band=T), wimpel_(k, H, 1.16)), lambda k, H: uschild(k, H, True, (.13, .19), lambda k: rabe_(k, .9), PAPR), bart=None, hose=STAHL2, stiefel=STAHL2, c=STAHL, auf=STAHL2, hand=STAHL, beide=lambda k, s: schulter(k, s, STAHL))
def hirtenjunge(k):
    """Rosshirt: weite weiße Hosen, langes Hemd, Hirtenpeitsche"""
    ross(k, 0xc09060, 0x4a3020, LEINEN, .15, 4)
    def peitsche(k, H): rohr(k, HOLZ2, [(H[0], H[1] - .05, H[2], .012, .012), (H[0], H[1] + .16, H[2] + .06, .009, .009)], 6, 1); strang(k, LED2, [(H[0], H[1] + .16, H[2] + .06), (H[0] + .07, H[1] + .28, H[2] + .04), (H[0] + .15, H[1] + .22, H[2] - .06), (H[0] + .17, H[1] + .06, H[2] - .1), (H[0] + .12, H[1] - .06, H[2] - .06)], .008, 5)
    reiter_(k, lambda k: (hemd(k, LEINEN), weste(k, T, PAPR)), lambda k: hirtenhut(k, STF, WEISS, r=.13), 'reiter', peitsche, None, bart=None, hose=LEINEN)
def tschikosch(k): ross(k, 0x6b4228, 0x1f1512, PAPR, .2, 4); reiter_(k, lambda k: (hemd(k, T), weste(k, ATTILA, GOLD), patronengurt(k, 1)), lambda k: hirtenhut(k, GRUENW, WEISS, PAPR, .15), 'gewehr', lambda k, H: gewehr(k, H, 'karabiner', HOLZ, GOLD), None, hose=LEINEN, c=T, auf=PAPR)
def budareiter(k): pferd(k, 0x3a302c, 0x1f1815); panzerdecke(k, DST2, DST); decke(k, T, GOLD, .18, 3); reiter_(k, lambda k: (S.FEIN[0] and hemd(k, T), kuerass(k, DST, GOLD), schaerpe(k, PAPR)), lambda k: zischaegge(k, DST, GOLD, T), 'reiter', lambda k, H: klinge(k, H, .58, 'saebel', parier=GOLD), None, bart='voll', hose=DST, c=T, auf=DST, schiene=DST2, beide=lambda k, s: schulter(k, s, DST2))
def kumane(k):
    """Kumane: langer Kaftan, spitzer Filzhut, Reflexbogen"""
    ross(k, 0xa8794c, 0x2c1c14, PAPR, .2, 5); rohr(k, LED2, [(-.16, .36, -.1, .035, .035), (-.168, .57, -.16, .045, .045)], q(9, 6), 1); [rohr(k, LEINEN, [(-.168 + x, .57, -.16, .008, .008), (-.17 + x, .66, -.18, .015, .004)], 5, 1) for x in (-.018, .016)]
    reiter_(k, lambda k: (mantelkleid(k, T, PAPR, .2, .13, LEINEN, None), schaerpe(k, GOLD, False)), lambda k: spitzhut(k, PAPR, FELL_GRAU, .3), 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .36), haut=HAUT_OLIV, hose=0x6a5440, hr=None, c=T, auf=PAPR)
FIG = volk(u_sword_f56=burgmann, u_sword_f56_1=burgmann1, u_spear_f56=speer, u_spear_f56_1=speer1, u_archer_f56=szekler, u_archer_f56_1=szekler1, u_xbow_v56=armbruster, u_worker_f56=bauer, u_worker_f56_1=baeuerin, u_banner_f56=bannertraeger, u_musk_v56=honved, u_skirm_v56=bakony, u_gren_v56=komarom, u_gunner_f56=schwarzeschar, u_healer_f56=heilerin, u_keg_f56=sprenger, u_guard_v56=leibgarde, u_rep_f56=szeged, u_sp56b_v56=hajduk,
    u_f56=husar_, u_knight_f56=banderial, u_rider_f56=portalreiter, u_rider_f56_1=portalreiter1, u_scout_f56=hirtenjunge, u_drag_f56=tschikosch, u_cuir_v56=budareiter, u_sp56a_v56=kumane, reiter=('u_f56', 'u_sp56a_v56'))
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(56, FIG)
