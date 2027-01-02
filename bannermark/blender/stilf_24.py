# Neuer Bildstil: Truppen der Chinesen zur Ming-Zeit (Volk 24): hohe Spitzhelme mit Busch und Nackentuch, lange Nietenmäntel mit rotem Futter, Rattanschilde, Feuerlanze, Wolfsbürste, Dreirohrbüchse, Tigerkappe
#   Blender -b --factory-startup --python bannermark/blender/stilf_24.py [-- bild.png fern u_musk_v24 …]      danach: node bannermark/tools/pack.mjs st24 sh24
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilextra_antike import mager
from stilextra_ostasien import dreh, schwarzhaar, spitzbart, dutt, hornbogen, rundhut, topfhelm, nietenrock, rueckenfahne, HAAR_OST
schwarzhaar(); S.GOLD = M_GOLD; LACK, ROTM, GELB, KREME, GRAU, GRUEN, HANF, RATTAN = 0x2c2830, 0xb4382b, 0xe2b13c, 0xf4ecda, 0x8d97a5, 0x2f8a68, 0xcdb98e, 0xc79a52; HE, HO = HAUT, HAUT_OLIV
def W(f):
    """Waffe schützen: aus der Ferne darf kein Schaft wegfallen"""
    def g(k, H):
        with wichtig(k): f(k, H)
    return g
def wolke(k, r=.07, c=M_GOLD, d=.008): [platte(k, c, [(x * r + math.sin(-a) * r * q, y * r + math.cos(a) * r * q) for a in [i / 8 * TAU for i in range(8)]], d) for x, y, q in ((-.5, .0, .42), (.5, .0, .42), (0, .4, .5))]
def lang(k, c=ROTM, schuh=LACK): pluderhose(k, c, schuh, True, 1.02)
def helm(k, c=GRAU, busch=ROTM, nacken=T, h=.13, z=GOLD): topfhelm(k, c, z, busch, nacken, True, h, 0)
def steppen(k, c=T, saum=GELB, futter=ROTM, l=.06, guertel_=LED2):
    """Ming-Panzermantel: lang, vorn offen, rotes Futter, Nieten in Reihen"""
    nietenrock(k, c, GOLD, saum, l, .155, guertel_); [platte(k, futter, [(-.018, -.1), (.03, -.1), (.012, .09), (-.01, .09)], .01, (s * .035, l + .1, .135), (-.12, s * .2, 0)) for s in (1, -1)]
def rattan(r=.17):
    """Rattanschild mit Tigerkopf-Ring"""
    return lambda k, H: schild(k, (-.045, H[1] - .01, H[2] + .055), 'rund', (r, r), farben=muster('ringe', RATTAN, T), rand=0x8a5a2e, wolb=.05, buckel=ROTM)
# ---------- Fußvolk ----------
def qiang(k, stufe=0):
    """Qiang-Speerträger: breiter Filzhut mit rotem Busch, rote Ärmel, blaue Weste; aufgewertet Spitzhelm und Nietenmantel"""
    if stufe: steppen(k); kopf(k, HO, None, 'schnurr', haare=False); helm(k)
    else: mantelkleid(k, T, GELB, .09, .148, ROTM, LACK, schraeg=True); kopf(k, HE, None, None, haare=False); rundhut(k, 0x5a4a44, .15, band=ROTM, busch=ROTM, hoch=.045)
    lang(k); arme(k, 'steht', W(lambda k, H: stange(k, H, 'blatt', 1.2, .33, holz=ROTM, quaste=ROTM, s=1.1)), rattan(), c=ROTM if not stufe else T, auf=T if not stufe else GELB, haut=HE, schiene=None if not stufe else GRAU)
def dadao(k):
    """Dadao-Kämpfer: nackter Arm, rotes Kopftuch, breites Zweihandmesser mit Ring und Tuch, Rattanschild"""
    def klinge(k, H):
        schwert(k, H, .54, 'hauer', parier=GOLD, griff_=ROTM, an=.55)
        with k.at(H, 0, 1, .55): tuch(k, ROTM, lambda u, v: (.01 + .05 * u, -.06 - .13 * v, -.02 * v), 2, 3)
    wams_ = hemd(k, T, 1.07, 1.08); schoss(k, T, .12, .145, .285, 7, .05, GELB); schaerpe(k, ROTM); riemen(k, 1, LED2, .034); lang(k, KREME); kopf(k, HO, None, 'voll', haare=False); dutt(k, ROTM); arme(k, 'steht', W(klinge), rattan(.18), c=HO, haut=HO, schiene=LED2, w=1.05)
def turmbogner(k, stufe=0):
    """Bogner der Wachtürme: blauer langer Rock, rotes Kopftuch, großer Köcher; aufgewertet Schuppen und Spitzhelm"""
    if stufe: steppen(k, T, GELB, ROTM, .08); schuppen(k, GRAU, tint(GRAU, 1.15), .3, .48, 4); kopf(k, HE, None, 'schnurr', haare=False); helm(k, GRAU, ROTM, ROTM)
    else:
        mantelkleid(k, KREME, T, .07, .148, T, T, schraeg=True); schulterkragen(k, T, .148, .42); kopf(k, HE, None, None, haare=False); dutt(k, None)
        with im_kopf(k): haube(k, T, [(.092, .1), (.094, .13), (.07, .168), (.03, .182), (0, .184)], .04); reifband(k, ROTM, .1, .094, .02)
    koecher(k, n=8); lang(k, ROTM); arme(k, 'bogen', pfeil, hornbogen, c=KREME if not stufe else T, auf=T if not stufe else GELB, haut=HE, schiene=LED)
def shenbi(k):
    """Shenbi-Armbrustschütze: lederner Schuppenpanzer, Eisenhut, schwere Armbrust"""
    mantelkleid(k, T, GELB, .1, .148, ROTM, LED2); lamellen(k, 0x8a5a3a, GELB, schurz=True); koecher(k, n=6); lang(k); kopf(k, HO, None, 'schnurr', haare=False); rundhut(k, GRAU, .145, band=T, zier=GOLD, hoch=.06); arme(k, 'armbrust', armbrust, None, c=ROTM, auf=T, haut=HO, schiene=LED)
def siedler(k, frau=0):
    """Bauer: großer Kegelhut, gewickelte Jacke; aufgewertet Händlerin mit hochgebundenem Haar und langem Seidenrock"""
    if frau: mantelkleid(k, T, GELB, .02, .15, 0xf0b9a8, ROTM, schraeg=True); stiefelbeine(k, KREME, ROTM); kopf(k, HE, None, None, haare=False); haar(k, 'dutt', HAAR_OST, ROTM); im = None
    else: mantelkleid(k, HANF, T, .15, .14, KREME, T, schraeg=True); stiefelbeine(k, 0x6b6250, STROH); kopf(k, HO, None, None, haare=False); kegelhut(k, STROH, .195, .09, None, T)
    arme(k, 'haengt', None, None, c=HANF if not frau else T, auf=T if not frau else GELB, haut=HO if not frau else HE)
def vogel(k):
    """Vogelbüchsner: roter Rock, blaue Weste, Eisenhut mit Busch, schlanke Büchse"""
    mantelkleid(k, ROTM, GELB, .08, .148, KREME, LED2); hemd(k, T, 1.1, 1.11, unten=.28); patronengurt(k, 1, LED2, 0xe6cf9a); pulverhorn(k); lang(k, KREME); kopf(k, HO, None, 'schnurr', haare=False); rundhut(k, LACK, .165, band=T, busch=ROTM); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ2, GOLD), None, c=ROTM, auf=T, haut=HO, schiene=LED2)
def guangxi(k):
    """Guangxi-Jäger aus dem Süden: großer dunkler Turban, kurze blaue Jacke, nackte Waden, lange Büchse"""
    kimono(k, T, GELB, None, LED2, .17); schulterkragen(k, LACK, .15, .42); schaerpe(k, ROTM); pulverhorn(k); tasche(k, 1); barfuss(k, HO, LACK, schuh=STROH); kopf(k, HO, None, None, haare=False); turban(k, 0x39405e, ROTM, h=1.05); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HOLZ), None, c=T, auf=LACK, haut=HO)
def donner(k):
    """Donnerbombenwerfer: Lederpanzer, Flammenhaube, eiserne Kürbisbombe am Henkel"""
    def bombe(k, H): dreh(k, [0x34323a, ROTM, 0x34323a], [(.0, -.125), (.055, -.1), (.06, -.065), (.035, -.035), (.04, -.015), (.02, .01), (0, .012)], 12, p=(H[0] + .01, H[1] - .01, H[2] + .045)); rohr(k, 0xcdb684, [(H[0] + .01, H[1], H[2] + .045, .008, .008), (H[0] + .03, H[1] + .04, H[2] + .055, .006, .006)], 6, 1); flamme(k, (H[0] + .03, H[1] + .035, H[2] + .055), .95)
    mantelkleid(k, T, GELB, .1, .148, ROTM, LED2); lederpanzer(k, 0x6a4030, LACK); [kugel(k, 0x34323a, (s * .12, .25, .07), (.036, .036, .036), 9) for s in (1, -1)]; lang(k); kopf(k, HO, None, 'voll', haare=False); kapuze(k, ROTM, True, 0, 1.05)
    with im_kopf(k): reifband(k, T, .118, .1, .024)
    arme(k, 'wurf', bombe, None, c=T, auf=GELB, haut=HO, schiene=LED2, w=1.03)
def huochong(k):
    """Huochong-Schütze: kurzes Bronzerohr am Stab, runder Eisenhut, Steppjacke"""
    def rohr_(k, H):
        gewehr(k, H, 'buechse', ROTM, GOLD)
        with k.at((H[0] + .01, H[1] + .03, H[2]), .02, 1, -.02): rohr(k, M_BRONZE, [(0, 0, .02, .026, .026), (0, 0, .1, .042, .042), (0, 0, .16, .03, .03), (0, 0, .36, .028, .028), (0, 0, .41, .04, .04), (0, 0, .412, .024, .024)], 12, 1, up=(0, 1, 0)); scheibe(k, 0x1d1815, (0, 0, .412), .024, .002)
    steppwams(k, KREME, T, .12); hemd(k, T, 1.11, 1.12, unten=.33); guertel(k, LED2); tasche(k, 1); lang(k, ROTM); kopf(k, HE, None, None, haare=False); rundhut(k, 0x39405e, .14, band=ROTM, zier=GOLD, hoch=.05); arme(k, 'gewehr', rohr_, None, c=KREME, auf=T, haut=HE, schiene=LED)
def sprenger(k):
    """Pulvermeister: rotes Stirntuch, Lederschürze, großes Porzellanfass mit Pulver"""
    mantelkleid(k, KREME, T, .1, .148, HANF, LED2); schuerze(k, 0x6a4030, .085, .13, .24, .13); lang(k, 0x6b6250); kopf(k, HO, None, 'schnurr', haare=False); dutt(k, ROTM); arme(k, 'fass', None, None, c=KREME, auf=T, haut=HO, hand=LED2, schiene=LED); pulverfass(k, c=ROTM, reif_=M_GOLD)
def traeger(k):
    """Fahnenträger: goldgelber Mantel, Beamtenhut mit zwei Flügeln, dreieckige Flammenfahne"""
    def f24(k, H):
        b = schaft(k, H, 1.35, .24, ROTM, .014); dreh(k, M_GOLD, [(.012, 0), (.028, .03), (.004, .13)], 9, p=tuple(b)); x, y, z = b; w, h = .6, .44; w_ = lambda u: z + .035 * math.sin(u * 5)
        tuch(k, T, lambda u, v: (x - w * u, y - .03 - h * (.5 + (v - .5) * (1 - u * .97)), w_(u)), 8, 5)
        for i in range(5): u = (i + .4) / 5; [platte(k, M_GOLD, [(-.055, 0), (.055, 0), (-.03, e * .075)] if e > 0 else [(.055, 0), (-.055, 0), (-.03, -.075)], .01, (x - w * u, y - .03 - h * (.5 - e * .5 * (1 - u * .97)), w_(u)), (0, 0, e * .36)) for e in (1, -1)]
        for q_ in (0, PI):
            with k.at((x - w * .28, y - .03 - h * .5, w_(.28) + (.014 if q_ == 0 else -.014)), q_): wolke(k, .1)
    mantelkleid(k, GELB, ROTM, .03, .155, T, ROTM); schulterkragen(k, T, .155, .415, saum=ROTM); stiefelbeine(k, KREME, LACK); kopf(k, HE, None, None, haare=False); spitzbart(k, .08)
    with im_kopf(k): haube(k, LACK, [(.09, .1), (.094, .14), (.09, .165), (0, .17)], .02); rohr(k, LACK, [(0, .16, -.02, .06, .045), (0, .225, -.03, .055, .04), (0, .235, -.03, .02, .02)], 14, 1); [platte(k, LACK, [(-.02, -.016), (.11, -.022), (.13, 0), (.11, .022), (-.02, .016)] if s > 0 else [(.02, .016), (-.11, .022), (-.13, 0), (-.11, -.022), (.02, -.016)], .01, (s * .1, .13, -.06)) for s in (1, -1)]
    arme(k, 'steht', W(f24), None, c=GELB, auf=ROTM, haut=HE)
def heiler(k):
    """Arzt: langes weißes Gewand mit grüner Schärpe, Flaschenkürbis, graues Haar"""
    mantelkleid(k, WEISS, T, .02, .15, KREME, GRUEN, schraeg=True); tuch(k, T, lambda u, v: ((u - .5) * .07, .28 - .2 * v, .125 + .02 * v), 2, 3); dreh(k, [RATTAN, RATTAN, 0xb5824a], [(0, -.07), (.036, -.05), (.036, -.02), (.018, .0), (.024, .02), (.01, .045), (0, .05)], 10, p=(-.14, .24, .05)); stiefelbeine(k, KREME, LACK); kopf(k, HE, None, None, haare=False); spitzbart(k, .13, 0xc9c4bc); haar(k, 'dutt', 0xc9c4bc, T); arme(k, 'locker', lambda k, H: heilstab(k, H, art='krumm'), korb, c=WEISS, auf=T, haut=HE)
def jinyiwei(k):
    """Jinyiwei, Leibwache im Brokatkleid: goldgelbes Gewand mit Wolkenkragen, schwarzer hoher Hut, Federschwert, feine Büchse"""
    mantelkleid(k, GELB, T, .04, .158, ROTM, ROTM, schraeg=True); schulterkragen(k, T, .16, .405, 7, GOLD); schoss(k, T, .17, .137, .285, 10, .05, GOLD); guertel(k, LACK); scheide(k, .36, ROTM, True, .025); stiefelbeine(k, KREME, LACK); kopf(k, HE, None, 'schnurr', haare=False)
    with im_kopf(k): reifband(k, GOLD, .11, .088, .016); rohr(k, LACK, [(0, .12, 0, .09, .092), (0, .18, -.005, .084, .086), (0, .245, -.01, .086, .088), (0, .255, -.01, .05, .05)], 18, 2); knauf_ = kugel(k, M_GOLD, (0, .19, .088), (.022, .026, .01), 9); federn(k, [(T, .03, .25, .02, .16), (ROTM, -.03, .25, .02, .14)], 7)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', ROTM, GOLD), None, c=GELB, auf=T, haut=HE, schiene=GOLD)
def xinjun(k):
    """Xinjun, Neue Armee der letzten Jahre: dunkle Uniformjacke, Schirmmütze, Wickelgamaschen, Hinterlader"""
    uniformrock(k, 0x3a4560, T, riemen_='kreuz', rc=LED, schoesse=False, l=.18, revers=False, kragen=T); schoss(k, 0x3a4560, .15, .135, .285, 0, 0, T); guertel(k, LED2); tornister(k, LED, T); stiefelbeine(k, 0x3a4560, LED2, None, T); kopf(k, HE, None, 'schnurr', haare=False); kappi(k, T, h=.175, band=ROTM); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, c=0x3a4560, auf=T, haut=HE)
def chukonu(k):
    """Chu-ko-nu-Schütze: Schnellfeuerarmbrust mit Bolzenkasten obenauf, Spitzhut, langer Nietenmantel"""
    def repetier(k, H):
        armbrust(k, H)
        with k.at((H[0], H[1], H[2])): platte(k, ROTM, [(-.045, -.0), (.16, -.0), (.16, .095), (-.045, .095)], .055, (-.02, .035, .1), (0, -PI / 2 + .1, 0)); platte(k, M_GOLD, [(-.05, .09), (.165, .09), (.165, .108), (-.05, .108)], .064, (-.02, .035, .1), (0, -PI / 2 + .1, 0)); rohr(k, HOLZ, [(-.03, .12, -.02, .012, .012), (-.05, .2, -.1, .012, .012), (-.05, .21, -.14, .016, .016)], 7, 1)
    steppen(k, T, GELB, ROTM, .05); schulterkragen(k, ROTM, .152, .415, saum=GOLD); koecher(k, n=9); lang(k); kopf(k, HO, None, 'schnurr', haare=False); kegelhut(k, 0x5a4a44, .18, .11, M_GOLD, T)
    with im_kopf(k): rohr(k, ROTM, [(0, .24, 0, .012, .012), (0, .27, 0, .03, .03), (0, .31, 0, .004, .004)], 8, 2)
    arme(k, 'armbrust', W(repetier), None, c=T, auf=ROTM, haut=HO, schiene=LED2)
def feuerlanze(k):
    """Feuerlanzenträger: Speer mit zwei Pulverrohren, aus denen Flammen schlagen; Lederhaube"""
    def lanze(k, H):
        b = stange(k, H, 'blatt', 1.15, .32, holz=ROTM, quaste=None, band=None); x, y, z = H[0], H[1] + .72, H[2] + .075
        for s in (1, -1): rohr(k, 0xb99b52, [(x + s * .032, y - .12, z - .01, .028, .028), (x + s * .032, y + .12, z + .015, .028, .028)], 9, 1); [rohr(k, T, [(x + s * .032, y + q, z + .003 + q * .1, .031, .031), (x + s * .032, y + q + .03, z + .006 + q * .1, .031, .031)], 9, 1, 't') for q in (-.08, .04)]; flamme(k, (x + s * .036, y + .12, z + .02), .95)
    mantelkleid(k, ROTM, GELB, .1, .146, KREME, LED2); hemd(k, T, 1.1, 1.11, unten=.28); schuerze(k, 0x6a4030, .08, .12, .24, .125); lang(k, LACK); kopf(k, HO, None, 'voll', haare=False); kapuze(k, 0x6a4030, True, 0, 1.05)
    with im_kopf(k): reifband(k, T, .118, .1, .024)
    arme(k, 'steht', W(lanze), None, c=ROTM, auf=T, haut=HO, schiene=LED2, hand=LED2)
def wolfsbuerste(k):
    """Wolfsbürste: lange Bambusstange, an der noch alle Äste mit Eisendornen sitzen"""
    def buerste_(k, H):
        b = schaft(k, H, 1.35, .34, 0xa9a04a, .017); stange_ = spitze_ = dreh(k, GRAU, [(.016, 0), (.03, .03), (0, .15)], 6, p=tuple(b)); n = 9 if FEIN[0] else 6
        for i in range(n):
            t = i / (n - 1); a = i * 2.4; p = b + Vector((0, -.06 - .62 * (1 - t), -.06 * (1 - t))); l = .1 + .13 * (1 - t); e = p + Vector((math.sin(a) * l, .1, math.cos(a) * l)); rohr(k, 0x8f9a44, [(*p, .009, .009), (*e, .006, .006)], 5, 1); rohr(k, GRAU, [(*e, .01, .01), (*(e + (e - p) * .35), .001, .001)], 5, 1); i % 3 == 0 and platte(k, 0x6f9a3c, [(0, -.0), (.03, .05), (0, .12), (-.03, .05)], .006, tuple(p + (e - p) * .6), (0, a, .5))
    steppen(k, T, GELB, ROTM, .09); schuppen(k, GRAU, tint(GRAU, 1.15), .3, .48, 4); lang(k); kopf(k, HO, None, 'voll', haare=False); helm(k, GRAU, T, ROTM); arme(k, 'steht', W(buerste_), None, c=T, auf=GELB, haut=HO, schiene=GRAU, w=1.05, beide=lambda k, s: schulterband(k, s, GRAU, GOLD))
# ---------- Reiter ----------
def ross(k, c, m, dec=T, saum=GELB, stirn=False): pferd(k, c, m); decke(k, dec, saum, .18, 0, .1, -.22); brustgurt(k, ROTM, GOLD, T if dec != T else ROTM); stirn and rossstirn(k, M_GOLD); sattel(k, LED2)
def liaodong(k, stufe=0):
    """Liaodong-Reiter: Pelzkappe mit rotem Busch, Bogen; aufgewertet Nietenmantel und Spitzhelm"""
    ross(k, 0x9a6238 if not stufe else 0xd9c09a, 0x2c1a14 if not stufe else 0xb08a5a); reitbeine(k, ROTM, LACK)
    with sitz(k):
        if stufe: nietenrock(k, T, GOLD, GELB, .19); kopf(k, HO, None, 'schnurr', haare=False); helm(k)
        else: mantelkleid(k, T, FELL_BRAUN, .19, .145, KREME, LED2, schraeg=True); kopf(k, HO, None, 'schnurr', haare=False); pelzmuetze(k, ROTM, FELL_BRAUN, .17)
        koecher(k, n=7); rueckenfahne(k, T, None, .28, .22, .95, c2=GELB)
    arme_reiter(k, 'bogen', pfeil, hornbogen, c=T, auf=FELL_BRAUN if not stufe else GELB, haut=HO, schiene=LED)
def guanning(k):
    """Guanning-Panzerreiter: Schimmel mit roter Decke, goldener Helm, langes Guandao"""
    ross(k, 0xe3dacd, 0xb9aea0, T, GELB, True); reitbeine(k, ROTM, LACK, GOLD)
    with sitz(k): nietenrock(k, ROTM, GOLD, GELB, .18); lamellen(k, GRAU, T, schurz=False); umhang(k, T, .3); kopf(k, HO, None, 'voll', haare=False); helm(k, M_GOLD, ROTM, ROTM, .16)
    arme_reiter(k, 'reiter', W(lambda k, H: stange(k, H, 'guandao', 1.25, .36, holz=ROTM, quaste=None, band=None, s=1.15)), None, c=ROTM, auf=GOLD, haut=HO, schiene=GRAU, beide=lambda k, s: schulterband(k, s, GRAU, GOLD))
def spaeher(k):
    """Kurier: gelber Mantel, Schriftrolle auf dem Rücken, Horn"""
    pferd(k, 0xcfa06a, 0x5a3a22); decke(k, GELB, T, .15); satteltaschen(k); sattel(k, LED2); reitbeine(k, KREME, LACK)
    with sitz(k): mantelkleid(k, T, GELB, .19, .145, KREME, ROTM); rohr(k, GELB, [(-.1, .5, -.14, .032, .032), (.1, .36, -.15, .032, .032)], 9, 1); kopf(k, HE, None, None, haare=False); rundhut(k, LACK, .155, band=GELB, busch=ROTM)
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, M_BRONZE, ROTM, 1.25), None, c=T, auf=GELB, haut=HE)
def dreirohr(k):
    """Dreirohrreiter: Büchse mit drei gebündelten Läufen, die auch als Keule dient"""
    def drei(k, H):
        gewehr(k, H, 'karabiner', HOLZ2, GOLD)
        with k.at((H[0] + .01, H[1] + .03, H[2]), .02, 1, -.02): [rohr(k, 0x6f7888, [(math.sin(a) * .024, math.cos(a) * .024, .02, .019, .019), (math.sin(a) * .024, math.cos(a) * .024, .34, .019, .019), (math.sin(a) * .024, math.cos(a) * .024, .342, .01, .01)], 8, 1, up=(0, 1, 0)) for a in (0, 2.1, 4.2)]; [rohr(k, M_GOLD, [(0, 0, z, .046, .046), (0, 0, z + .025, .046, .046)], 12, 1, up=(0, 1, 0)) for z in (.05, .18, .3)]
    ross(k, 0x6a3a24, 0x1f1410, T, KREME); holster(k); reitbeine(k, KREME, LACK)
    with sitz(k): mantelkleid(k, KREME, T, .19, .146, ROTM, LED2); lederpanzer(k, 0x7a4a34, LACK); kopf(k, HO, None, 'schnurr', haare=False); helm(k, 0x6f7888, T, T, .1)
    arme_reiter(k, 'gewehr', W(drei), None, c=T, auf=ROTM, haut=HO, schiene=LED2)
def fuenflager(k):
    """Reiter der Fünf Lager: Ross in Schuppen, weißgoldener Panzer, zwei Rückenfahnen, breites Schwert"""
    pferd(k, 0x4a3c38, 0x17100f); panzerdecke(k, GRAU, 0xa9b2bf); decke(k, T, GOLD, .16, 4, .1, -.2, quasten=ROTM); rossstirn(k, M_GOLD); sattel(k, LED2); reitbeine(k, ROTM, LACK, GRAU)
    with sitz(k): nietenrock(k, T, GOLD, GOLD, .18); lamellen(k, GRAU, GOLD, schurz=False); schulterkragen(k, ROTM, .15, .43, saum=GOLD); kopf(k, HO, None, 'voll', haare=False); helm(k, GRAU, ROTM, T, .17); [rueckenfahne(k, T, None, .3, .14, .62, x, ROTM, z) for x, z in ((.05, -.16), (-.05, .16))]
    arme_reiter(k, 'reiter', W(lambda k, H: schwert(k, H, .62, 'hauer', parier=GOLD, griff_=ROTM, an=.35)), None, c=T, auf=GOLD, haut=HO, schiene=GRAU, beide=lambda k, s: schulterband(k, s, GRAU, GOLD))
FIG = volk((), u_spear_f24=qiang, u_spear_f24_1=lambda k: qiang(k, 1), u_sword_f24=dadao, u_archer_f24=turmbogner, u_archer_f24_1=lambda k: turmbogner(k, 1), u_xbow_v24=shenbi, u_worker_f24=siedler, u_worker_f24_1=lambda k: siedler(k, 1), u_knight_f24=guanning, u_rider_f24=liaodong, u_rider_f24_1=lambda k: liaodong(k, 1), u_scout_f24=spaeher, u_drag_v24=dreirohr, u_cuir_v24=fuenflager,
    u_musk_v24=vogel, u_skirm_v24=guangxi, u_gunner_f24=huochong, u_gren_v24=donner, u_keg_f24=sprenger, u_banner_f24=traeger, u_healer_f24=heiler, u_guard_v24=jinyiwei, u_rep_f24=xinjun, u_f24=chukonu, u_sp24a_v24=feuerlanze, u_sp24b_v24=wolfsbuerste)
FIG = {n: mager(f) for n, f in FIG.items()}
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(24, FIG)
