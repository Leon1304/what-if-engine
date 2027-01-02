# Neuer Bildstil: Truppen von Joseon (Volk 21): weite weiße Kleider, knielange Nietenröcke in Spielerfarbe, breitkrempige schwarze Hüte mit Perlenband, runde Helme mit Haarbusch, Hornbogen, Feuerpfeilwagen
#   Blender -b --factory-startup --python bannermark/blender/stilf_21.py [-- bild.png fern u_musk_v21 …]      danach: node bannermark/tools/pack.mjs st21 sh21
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilextra_antike import mager, leute, wagenrad, festbeine
from stilextra_ostasien import rueckenfahne, dreh, schwarzhaar, spitzbart, dutt, hornbogen, rundhut, topfhelm, nietenrock, rueckenfahne, HAAR_OST
schwarzhaar(); S.GOLD = M_GOLD; LACK, WEIN, KREME, GRAU, GRUEN, HANF, TIGER_ = 0x2c2830, 0x9a2f2c, 0xf6efe0, 0x8d97a5, 0x2f8a68, 0xd9c7a2, 0xd99a45; HE, HO = HAUT, HAUT_OLIV
def W(f):
    """Waffe schützen: aus der Ferne darf kein Schaft wegfallen"""
    def g(k, H):
        with wichtig(k): f(k, H)
    return g
def bluete(k, r=.05, c=WEISS, d=.008): [platte(k, c, [(math.sin(a) * r * .55 + math.sin(b) * r * .42, math.cos(a) * r * .55 + math.cos(b) * r * .42) for b in [-j / 8 * TAU for j in range(8)]], d, m=mt(c)) for a in [i / 5 * TAU for i in range(5)]]; platte(k, M_GOLD, [(math.sin(-a) * r * .3, math.cos(a) * r * .3) for a in [i / 8 * TAU for i in range(8)]], d * 2)
def perlen(k, c=0xd9963e):
    """Perlenband des Hutes unter dem Kinn"""
    with im_kopf(k): strang(k, c, [(.083, .12, .02), (.075, .05, .052), (.045, .0, .075), (0, -.02, .082), (-.045, .0, .075), (-.075, .05, .052), (-.083, .12, .02)], .0075, 6)
def beine21(k, c=KREME, schuh=LACK, band=None): pluderhose(k, c, schuh, True, 1.08)
def rundsch(c=T, c2=WEISS, r=.15):
    """Runder Tigerfratzen- oder Ringschild"""
    return lambda k, H: schild(k, (-.045, H[1] - .01, H[2] + .05), 'rund', (r, r), farben=muster('ringe', c, c2), rand=WEIN, wolb=.03, buckel=M_GOLD)
def helm(k, c=GRAU, busch=T, nacken=T, h=.1): topfhelm(k, c, GOLD, busch, nacken, True, h, 1)
# ---------- Fußvolk ----------
def changsu(k, stufe=0):
    """Changsu-Speerträger: schwarzer Filzhut mit rotem Busch, weiße Weite, lange blaue Weste; aufgewertet Nietenrock und Helm"""
    if stufe: nietenrock(k, T, GOLD, WEIN, .07); kopf(k, HO, None, 'schnurr', haare=False); helm(k, GRAU, WEIN)
    else: kimono(k, KREME, T, None, WEIN, .07); hemd(k, T, 1.09, 1.1, unten=.29); schoss(k, T, .11, .15, .29, 7, .05, WEISS); guertel(k, WEIN, None); kopf(k, HE, None, None, haare=False); rundhut(k, LACK, .165, band=T, busch=WEIN)
    beine21(k); arme(k, 'steht', W(lambda k, H: stange(k, H, 'blatt', 1.15, .32, holz=WEIN if stufe else HOLZ, quaste=WEIN)), rundsch(), c=KREME if not stufe else T, auf=T if not stufe else WEIN, haut=HE)
def hwando(k):
    """Hwando-Schwertkämpfer: brauner Lederpanzer mit Nieten, roter Filzhut, gekrümmtes Schwert, runder Schild"""
    kimono(k, WEIN, T, None, LED2, .06); lederpanzer(k, 0x6a4636, 0x3c2a22); schoss(k, T, .1, .148, .285, 7, .05, GOLD); guertel(k, LACK); beine21(k); kopf(k, HO, None, 'voll', haare=False); rundhut(k, 0x8a2c2a, .158, band=GOLD, busch=T); arme(k, 'steht', W(lambda k, H: schwert(k, H, .46, 'saebel', parier=GOLD, griff_=LACK, an=.6)), rundsch(WEISS, T), c=WEIN, auf=T, haut=HO)
def gakgung(k, stufe=0):
    """Gakgung-Schütze: kurzer Hornbogen, blaues Kopftuch, Köcher an der Hüfte; aufgewertet Hut mit Pfauenfeder und Schuppenweste"""
    if stufe: nietenrock(k, T, GOLD, KREME, .09); schuppen(k, 0x6f7888, tint(0x6f7888, 1.2), .29, .48, 4); kopf(k, HE, None, 'schnurr', haare=False); rundhut(k, LACK, .168, band=GOLD, busch=WEIN); perlen(k)
    else: kimono(k, KREME, T, None, T, .05); riemen(k, 1, T, .034); kopf(k, HE, None, None, haare=False); dutt(k, T)
    koecher(k, n=8); beine21(k); arme(k, 'bogen', pfeil, hornbogen, c=KREME if not stufe else T, auf=T if not stufe else KREME, haut=HE, schiene=LED)
def soenoe(k):
    """Soenoe-Armbrustschütze: Strohhut, hanffarbene Jacke, Steppweste in Spielerfarbe"""
    kimono(k, HANF, T, None, LED2, .08); steppwams(k, T, KREME, .15); guertel(k, LED2); koecher(k, n=6); beine21(k, KREME, STROH); kopf(k, HO, None, None, haare=False); kegelhut(k, STROH, .175, .085, LACK, T); arme(k, 'armbrust', armbrust, None, c=HANF, auf=T, haut=HO)
def handrohr(k, H, c=M_BRONZE, holz=HOLZ2):
    """Handrohr aus Bronze mit Wülsten auf kurzem Schaft"""
    gewehr(k, H, 'buechse', holz, GOLD)
    with k.at((H[0] + .01, H[1] + .03, H[2]), .02, 1, -.02): rohr(k, c, [(0, 0, 0, .028, .028), (0, 0, .36, .026, .026), (0, 0, .362, .034, .034), (0, 0, .4, .034, .034), (0, 0, .402, .02, .02)], 12, 1, up=(0, 1, 0)); [rohr(k, tint(c, 1.15), [(0, 0, z, .034, .034), (0, 0, z + .022, .034, .034)], 12, 1, up=(0, 1, 0)) for z in (.03, .12, .21, .3)]; scheibe(k, 0x1d1815, (0, 0, .402), .02, .002)
def seungja(k):
    """Seungja-Schütze: kurzes Bronzerohr mit Wülsten, Strohhut, weiße Jacke mit blauer Weste"""
    kimono(k, KREME, T, None, LED2, .13); hemd(k, T, 1.09, 1.1, unten=.29); riemen(k, 1, WEIN, .034); guertel(k, LED2); tasche(k, 1); pulverhorn(k, LACK); beine21(k, KREME, LACK); kopf(k, HO, None, 'schnurr', haare=False); kegelhut(k, STROH, .17, .1, WEIN, T); arme(k, 'gewehr', handrohr, None, c=KREME, auf=T, haut=HO, schiene=LED)
def siedler(k, frau=0):
    """Bauer in weißem Hanf mit Stirnband; aufgewertet Frau mit hohem weitem Rock in Spielerfarbe und kurzer Jacke"""
    if frau: hemd(k, 0xf0d9a8, 1.05, 1.07, unten=.38); schoss(k, T, .0, .16, .41, 11, .07, KREME); tuch(k, WEIN, lambda u, v: (.012 + .03 * u + .012 * v, .41 - .16 * v, .115 + .02 * v), 2, 4); kopf(k, HE, None, None, haare=False); haar(k, 'zopf', HAAR_OST); stiefelbeine(k, KREME, KREME)
    else: kimono(k, KREME, T, None, T, .15); hemd(k, HANF, 1.08, 1.1, unten=.3); beine21(k, KREME, STROH); kopf(k, HO, None, None, haare=False); dutt(k, T)
    arme(k, 'haengt', None, None, c=KREME if not frau else 0xf0d9a8, auf=T if not frau else WEIN, haut=HE if frau else HO)
def chakho(k):
    """Chakho-Tigerjäger: Tigerfell über den Schultern, blaues Stirntuch, lange Luntenbüchse"""
    kimono(k, 0x4a3e3a, T, None, LED2, .13); fellweste(k, TIGER_, zottig=.03)
    with wichtig(k): [platte(k, LACK, [(-.035, -.008), (.03, 0), (-.035, .012)], .008, (s * .06, y, vorn_z(y, 1.2) + .008), (0, s * .3, s * 2.8)) for y in (.3, .36, .42) for s in (1, -1)]; [platte(k, LACK, [(-.045, -.008), (.045, 0), (-.045, .012)], .008, (s * .05, y, -vorn_z(y, 1.2) + .0), (0, PI + s * .3, 0)) for y in (.32, .39, .46) for s in (1, -1)]
    patronengurt(k, 1, LED2, 0xe6cf9a); guertel(k, T, None); pulverhorn(k); beine21(k, KREME, LED2); kopf(k, HO, None, 'voll', haare=False); dutt(k, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ2, GOLD), None, c=T, auf=TIGER_, haut=HO, schiene=LED)
def sanpo(k):
    """Sanpo-Jäger aus den Nordbergen: Pelzmütze mit Ohrklappen, kurzer Wattemantel, lange Büchse"""
    steppwams(k, 0xb9a684, T, .13); rohr_ = fellweste(k, 0x5e4536, .3, .08); guertel(k, T, None); pulverhorn(k); tasche(k, 1); beine21(k, 0xb9a684, FELL_BRAUN); kopf(k, HE, None, 'voll', haare=False); pelzmuetze(k, T, FELL_BRAUN, .17); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HOLZ), None, c=0xb9a684, auf=FELL_BRAUN, haut=HE, schiene=LED)
def jincheon(k):
    """Jincheolloe-Werfer: schwere Eisenbombe mit Lunte, Lederschürze, schwarzer Hut mit weißem Band"""
    def bombe(k, H): kugel(k, 0x3a3a44, (H[0] + .01, H[1] - .06, H[2] + .04), (.062, .062, .062), 12); scheibe(k, 0x6f7888, (H[0] + .01, H[1] - .06, H[2] + .098), .024, .01); rohr(k, 0xcdb684, [(H[0] + .01, H[1] - .005, H[2] + .04, .008, .008), (H[0] + .03, H[1] + .03, H[2] + .05, .006, .006)], 6, 1); flamme(k, (H[0] + .03, H[1] + .03, H[2] + .05), .9)
    kimono(k, T, KREME, None, WEIN, .1); schuerze(k, 0x6a4636, .085, .13, .245, .125); riemen(k, 1, LED2, .034); beine21(k); kopf(k, HO, None, 'schnurr', haare=False); rundhut(k, LACK, .152, band=KREME); arme(k, 'wurf', bombe, None, c=T, auf=KREME, haut=HO, schiene=LED2, w=1.03)
def sprenger(k):
    """Pulvermeister: weißes Hanfkleid, rotes Stirnband, großes Fass"""
    kimono(k, HANF, WEIN, None, LED2, .12); steppwams(k, KREME, T, .18); guertel(k, LED2); beine21(k, HANF, LACK); kopf(k, HO, None, 'schnurr', haare=False); dutt(k, WEIN); arme(k, 'fass', None, None, c=KREME, auf=T, haut=HO, hand=LED2, schiene=LED); pulverfass(k, c=0x8a5a38)
def traeger(k):
    """Fahnenträger: roter Mantel, Helm mit Haarbusch, Fahne mit Flammensaum"""
    def f21(k, H):
        b = schaft(k, H, 1.3, .24, WEIN, .014); dreh(k, M_GOLD, [(.012, 0), (.026, .03), (.004, .12)], 9, p=tuple(b)); x, y, z = b; tuch(k, T, lambda u, v: (x - .52 * u, y - .03 - .4 * v, z + .03 * math.sin(u * 5)), 7, 5); [platte(k, M_GOLD, [(-.05, 0), (.05, 0), (.02, -.075)], .01, (x - .06 - .1 * i, y - .43, z + .03 * math.sin((.12 + .2 * i) * 5))) for i in range(5)]; [platte(k, M_GOLD, [(0, -.045), (0, .045), (-.07, -.01)], .01, (x - .52, y - .08 - .1 * i, z + .03 * math.sin(5))) for i in range(4)]
        for q_ in (0, PI):
            with k.at((x - .26, y - .23, z + .03 * math.sin(2.5) + (.014 if q_ == 0 else -.014)), q_): bluete(k, .11)
    nietenrock(k, WEIN, GOLD, T, .05, .155); umhang(k, T, .34); beine21(k); kopf(k, HO, None, None, haare=False); spitzbart(k, .07); helm(k, M_GOLD, T, WEIN, .13); arme(k, 'steht', W(f21), None, c=WEIN, auf=T, haut=HO)
def heiler(k):
    """Arzt: weißer Gelehrtenmantel, breiter Hut aus Pferdehaar, Arzneikiste"""
    kimono(k, WEISS, T, None, LED2, .02); schaerpe(k, T); heilertasche(k, 0x6a4636); stiefelbeine(k, KREME, WEISS); kopf(k, HE, None, None, haare=False); spitzbart(k, .1, 0xb9b4ac); gat(k, LACK, .185, None); perlen(k); arme(k, 'locker', lambda k, H: heilstab(k, H, art='krumm'), korb, c=WEISS, auf=T, haut=HE)
def geumgun(k):
    """Palastwache: goldener Helm mit hohem Federspieß, langer Nietenmantel mit Golddrachenborte, feine Büchse"""
    nietenrock(k, T, GOLD, GOLD, .04, .158); schulterkragen(k, WEIN, .155, .415, saum=GOLD); schaerpe(k, WEIN); scheide(k, .34, WEIN, True, .03); beine21(k); kopf(k, HE, None, None, haare=False); spitzbart(k, .06); helm(k, M_GOLD, WEIN, T, .17); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', WEIN, GOLD), None, c=T, auf=GOLD, haut=HE, schiene=GOLD, beide=lambda k, s: schulterband(k, s, M_GOLD, GOLD))
def byeolgi(k):
    """Byeolgi der letzten Jahre: grüne Jacke, blaue Schärpe, schwarzer runder Hut, Hinterlader"""
    uniformrock(k, GRUEN, T, riemen_='kreuz', rc=KREME, schoesse=False, l=.18, revers=False); schoss(k, KREME, .12, .135, .285, 0, 0, T); schaerpe(k, T); stiefelbeine(k, KREME, LACK, None, T); kopf(k, HE, None, None, haare=False); rundhut(k, LACK, .125, .078, .07, T, GOLD); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, c=GRUEN, auf=T, haut=HE)
def paengbae(k):
    """Paengbae: Mann hinter mannsbreitem Rundschild mit Tigerfratze, Tigerkappe"""
    def fratze(k):
        [platte(k, WEISS, [(math.sin(-a) * .032, math.cos(a) * .026) for a in [i / 10 * TAU for i in range(10)]], .012, (s * .065, .045, 0)) for s in (1, -1)]; [platte(k, LACK, [(-.012, -.012), (.012, -.012), (.012, .012), (-.012, .012)], .02, (s * .062, .042, 0)) for s in (1, -1)]; [platte(k, LACK, [(-.05, -.012), (.05, .01), (.05, .03), (-.05, .008)], .014, (s * .068, .085, 0), (0, 0, 0 if s > 0 else 0)) if s > 0 else platte(k, LACK, [(-.05, .01), (.05, -.012), (.05, .008), (-.05, .03)], .014, (s * .068, .085, 0)) for s in (1, -1)]; platte(k, WEIN, [(-.09, 0), (-.07, -.05), (.07, -.05), (.09, 0), (.05, -.012), (-.05, -.012)], .012, (0, -.06, 0)); [platte(k, WEISS, [(-.011, 0), (.011, 0), (0, -.03)], .018, (x, -.068, 0)) for x in (-.045, -.015, .015, .045)]; platte(k, WEIN, [(-.02, 0), (.02, 0), (0, .035)], .018, (0, -.035, 0))
    nietenrock(k, WEIN, LACK, T, .08); schulterkragen(k, TIGER_, .15, .42); beine21(k); kopf(k, HO, None, 'voll', haare=False); tierkopf(k, 'jaguar', TIGER_); arme(k, 'steht', W(lambda k, H: schwert(k, H, .44, 'hauer', parier=None, griff_=WEIN, an=.6)), lambda k, H: schild(k, (-.075, H[1] - .02, H[2] + .075), 'rund', (.215, .215), farben=muster('mitte', T, TIGER_), rand=WEIN, wolb=.045, buckel=None, zeichen=fratze), 1.04, c=WEIN, auf=TIGER_, haut=HO, dick=1.05)
def moench(k):
    """Kriegermönch: graues Gewand, rotbraunes Schultertuch, geschorener Kopf, langer Eisenringstab"""
    def stab(k, H): b = schaft(k, H, 1.15, .32, HOLZ2, .015); [rohr(k, 0x6f7888, [(*(b + Vector((0, -y, 0))), .022, .022), (*(b + Vector((0, -y - .05, 0))), .022, .022)], 9, 1) for y in (.0, .2, .4)]; kugel(k, M_BRONZE, tuple(b), (.03, .03, .03), 9)
    kimono(k, 0xa9a59c, KREME, None, LED2, .02); tuch(k, 0xa4553a, lambda u, v: (.13 * math.cos(.4 + u * 1.9) + .01, .5 - .24 * v - .1 * u, .125 * math.sin(.4 + u * 1.9) + .015), 7, 4); guertel(k, T, None); strang(k, 0x6a3a24, [(math.sin(a) * .1, .47 - .1 * max(0, math.cos(a)), math.cos(a) * .125) for a in [i / 14 * TAU for i in range(15)]], .013, 6); stiefelbeine(k, 0xa9a59c, STROH); kopf(k, HO, None, None, haare=False); reif_ = None
    with im_kopf(k): reifband(k, T, .1, .086, .018)
    arme(k, 'steht', W(stab), None, c=0xa9a59c, auf=T, haut=HO, w=1.04)
def hwacha(k):
    """Hwacha: zweirädriger Wagen mit schrägem Kasten voller Feuerpfeile, zwei Mann Bedienung"""
    R, N = (6, 9) if FEIN[0] else (4, 6)
    for s in (1, -1): rohr(k, HOLZ2, [(s * .2, .31, .36, .026, .026), (s * .2, .3, -.3, .028, .028), (s * .17, .26, -.88, .018, .018)], 7, 1, up=(0, 1, 0)); platte(k, HOLZ, [(-.05, 0), (.05, 0), (.03, .2), (-.03, .2)], .035, (s * .22, .29, .1), (0, PI / 2, 0))
    [rohr(k, HOLZ, [(-.21, .3, z, .02, .02), (.21, .3, z, .02, .02)], 6, 1, up=(0, 1, 0)) for z in (.32, -.12, -.3)]; rohr(k, 0x6f7888, [(-.36, .29, .1, .024, .024), (.36, .29, .1, .024, .024)], 8, 1, up=(0, 1, 0)); rohr(k, HOLZ2, [(0, .3, -.28, .018, .018), (0, .0, -.34, .014, .014)], 6, 1)
    for i, s in enumerate((1, -1)): wagenrad(k, i, (s * .345, .29, .1), .29, 8, WEIN, 0x6f7888)
    with k.part('ram', (0, .33, .1)), wichtig(k), k.at((0, .0, 0), 0, 1, -.36):
        w, h, l, y = .225, .2, .5, .27; [platte(k, c_, [(-l / 2, -h), (l / 2, -h), (l / 2, h), (-l / 2, h)], .02, (s * w, y, .02), (0, s * PI / 2, 0), m=mt(c_)) for s, c_ in ((1, T), (-1, T))]; [platte(k, WEIN, [(-w, -l / 2), (w, -l / 2), (w, l / 2), (-w, l / 2)], .024, (0, y + e * h, .02), (-PI / 2 if e > 0 else PI / 2, 0, 0)) for e in (1, -1)]; platte(k, 0x3a2a24, [(-w, -h), (w, -h), (w, h), (-w, h)], .02, (0, y, .24)); platte(k, 0x3a2a24, [(-w, -h), (w, -h), (w, h), (-w, h)], .02, (0, y, -.2), (0, PI, 0))
        for j in range(R):
            for i in range(N): a, b = -w + 2 * w * (i + .5) / N, y - h + 2 * h * (j + .5) / R; rohr(k, WEISS if (i + j) % 2 else WEIN, [(a, b, .22, .012, .012), (a, b, .29, .012, .012)], 6 if FEIN[0] else 4, 1, up=(0, 1, 0)); rohr(k, STAHL, [(a, b, .29, .011, .011), (a, b, .345, .001, .001)], 4, 1, up=(0, 1, 0))
        [strang(k, M_GOLD, [(s * (w + .012), y - h, .262), (s * (w + .012), y + h, .262)], .012, 6) for s in (1, -1)]; [strang(k, M_GOLD, [(-w, y + e * h, .262), (w, y + e * h, .262)], .012, 6, up=(0, 1, 0)) for e in (1, -1)]; [rohr(k, HOLZ2, [(s * .12, y - h, 0, .022, .022), (s * .12, 0, 0, .026, .026)], 7, 1) for s in (1, -1)]
    fackel_ = lambda k, H: fackel(k, H, .3)
    def mann(hut):
        def m(k): kimono(k, KREME, T, None, T, .1); riemen(k, 1, T, .03); festbeine(k, KREME, LACK); kopf(k, HO, None, 'schnurr', haare=False); hut(k)
        return m
    leute(k, (-.36, .225, -.5), .25, mann(lambda k: rundhut(k, LACK, .155, band=T, busch=WEIN)), 'locker', None, None, .94, c=KREME, auf=T, haut=HO); leute(k, (.33, .225, -.48), -.35, mann(lambda k: dutt(k, WEIN)), 'steht', fackel_, None, .94, c=KREME, auf=T, haut=HO)
    with wichtig(k):
        rohr(k, WEIN, [(-.19, .31, -.24, .014, .014), (-.19, 1.25, -.26, .01, .01)], 7, 1); tuch(k, T, lambda u, v: (-.19 - .36 * u, 1.23 - .28 * v, -.26 + .03 * math.sin(u * 5)), 5, 4); [platte(k, M_GOLD, [(0, -.04), (0, .04), (-.055, 0)], .01, (-.55, 1.19 - .09 * i, -.26 + .03 * math.sin(5))) for i in range(3)]
# ---------- Reiter ----------
def ross(k, c, m, dec=T, saum=WEISS, br=WEIN, stirn=False): pferd(k, c, m); decke(k, dec, saum, .18, 0, .1, -.22); brustgurt(k, br, GOLD, T if br != T else WEIN); stirn and rossstirn(k, M_GOLD); sattel(k, LED2)
def mabyeong(k, stufe=0):
    """Mabyeong-Reiterbogner: leicht, schwarzer Hut mit Feder; aufgewertet Nietenrock und Helm"""
    ross(k, 0xb9814a if not stufe else 0x6a3a24, 0x3a2418); reitbeine(k, KREME, LACK)
    with sitz(k):
        if stufe: nietenrock(k, T, GOLD, WEIN, .19); kopf(k, HO, None, 'schnurr', haare=False); helm(k)
        else: kimono(k, KREME, T, None, T, .19); hemd(k, WEIN, 1.09, 1.1, unten=.3); kopf(k, HE, None, None, haare=False); rundhut(k, LACK, .16, band=T, busch=WEIN)
        koecher(k, n=7); rueckenfahne(k, T, None, .26, .2, .8, c2=GOLD)
    arme_reiter(k, 'bogen', pfeil, hornbogen, c=KREME if not stufe else T, auf=T if not stufe else WEIN, haut=HO, schiene=LED)
def gapsa(k):
    """Gapsa-Panzerreiter: Schimmel, schwarzer Lamellenpanzer, goldener Helm, Halbmondlanze"""
    ross(k, 0xe3dacd, 0xb9aea0, T, GOLD, WEIN, True); reitbeine(k, WEIN, LACK, GOLD)
    with sitz(k): nietenrock(k, T, GOLD, GOLD, .18); lamellen(k, 0x6f7888, WEIN, schurz=False); umhang(k, T, .28); kopf(k, HO, None, 'voll', haare=False); helm(k, M_GOLD, WEIN, WEIN, .14)
    arme_reiter(k, 'reiter', W(lambda k, H: stange(k, H, 'guandao', 1.2, .36, holz=WEIN, quaste=WEIN, band=None)), None, c=T, auf=GOLD, haut=HO, schiene=0x6f7888, beide=lambda k, s: schulterband(k, s, 0x6f7888, GOLD))
def spaeher(k):
    """Später: graues Hanfkleid, Strohhut, Muschelhorn"""
    pferd(k, 0xd2ab7a, 0x6a4a2c); decke(k, T, KREME, .15); satteltaschen(k); sattel(k, LED2); reitbeine(k, KREME, LACK)
    with sitz(k): kimono(k, HANF, T, None, T, .19); kopf(k, HE, None, None, haare=False); kegelhut(k, STROH, .165, .09, LACK, T)
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, 0xf0dcc0, WEIN, 1.25), None, c=HANF, auf=T, haut=HE)
def machong(k):
    """Machong-Reiterschütze: Rappe, dunkler Mantel, breiter Perlenhut, kurze Büchse"""
    ross(k, 0x463835, 0x1c1412, T, KREME); holster(k); reitbeine(k, KREME, LACK)
    with sitz(k): kimono(k, 0x39405e, T, None, WEIN, .18); patronengurt(k, 1, LED2, 0xe6cf9a); kopf(k, HE, None, 'schnurr', haare=False); gat(k, LACK, .175, T); perlen(k)
    arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner', HOLZ2, GOLD), None, c=0x39405e, auf=T, haut=HE)
def cheolgi(k):
    """Cheolgi, eiserner Reiter: Ross und Mann in Schuppen, Gesicht hinter Platten, schwere Lanze"""
    pferd(k, 0x6e6258, 0x2a2220); panzerdecke(k, 0x6f7888, 0x8d97a5); decke(k, T, GOLD, .16, 4, .1, -.2); rossstirn(k, 0x8d97a5); sattel(k, LED2); reitbeine(k, 0x6f7888, LACK)
    with sitz(k): kettenhemd(k, 0x6f7888, .2, T); lamellen(k, 0x8d97a5, WEIN, schurz=False); umhang(k, T, .3); kopf(k, HO, None, 'voll', haare=False); topfhelm(k, 0x8d97a5, GOLD, WEIN, 0x6f7888, True, .13, 1)
    with sitz(k), im_kopf(k), wichtig(k): [rohr(k, M_GOLD, [(s * .05, .15, .075, .012, .007), (s * .11, .2, .06, .014, .007), (s * .125, .27, .04, .003, .003)], 7, 2) for s in (1, -1)]
    arme_reiter(k, 'reiter', W(lambda k, H: (stange(k, H, 'lang', 1.3, .38, holz=LACK, quaste=WEIN))), None, c=0x6f7888, auf=GOLD, haut=HO, schiene=0x8d97a5, beide=lambda k, s: schulterband(k, s, 0x8d97a5, GOLD))
FIG = volk((), u_spear_f21=changsu, u_spear_f21_1=lambda k: changsu(k, 1), u_sword_f21=hwando, u_archer_f21=gakgung, u_archer_f21_1=lambda k: gakgung(k, 1), u_xbow_f21=soenoe, u_worker_f21=siedler, u_worker_f21_1=lambda k: siedler(k, 1), u_knight_f21=gapsa, u_rider_f21=mabyeong, u_rider_f21_1=lambda k: mabyeong(k, 1), u_scout_f21=spaeher, u_drag_f21=machong, u_cuir_v21=cheolgi,
    u_musk_v21=chakho, u_skirm_v21=sanpo, u_gunner_f21=seungja, u_gren_v21=jincheon, u_keg_f21=sprenger, u_banner_f21=traeger, u_healer_f21=heiler, u_guard_v21=geumgun, u_rep_f21=byeolgi, u_f21=hwacha, u_sp21a_v21=paengbae, u_sp21b_v21=moench)
FIG = {n: mager(f) for n, f in FIG.items()}
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(21, FIG)
