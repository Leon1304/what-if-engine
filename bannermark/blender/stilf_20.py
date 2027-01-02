# Neuer Bildstil, Truppen der Wehrmacht (Volk 20): feldgraue Blusen und Mäntel, Stahlhelm mit Nackenschirm, Feldmützen, Tarnjacken, Dienstpferde; sachlich und ohne jedes Abzeichen. Die Spielerfarbe tragen Helmband, Halstuch, Schulterklappen, Ärmelbinden, Deckenrolle und Zeltbahn
#   Ansehen: Blender -b --factory-startup --python bannermark/blender/stilf_20.py -- bild.png [fern] [musk …]
#   Bauen:   Blender -b --factory-startup --python bannermark/blender/stilf_20.py      danach: node bannermark/tools/pack.mjs st20 sh20
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilf_33 import zpl, wichtig_, brust, ruecken, reiter_
S.GOLD = M_GOLD; GRENZE_[0] = (1740, 2520)
FG, FG2, FG3, FGD, KOP, STF, HLM, DRL, DRL2, LACK, STA, SCHAFT, TEERB = 0x7c8270, 0x6b7162, 0x8e9482, 0x565c4f, 0x38302a, 0x332c28, 0x646d66, 0xc9bb96, 0xb0a27e, 0xe9e4d6, 0x4c525a, 0x7a4e2e, 0x5a5f48
TARN = (0x7f8257, 0x5d5a3a, 0x9a8f62, 0x6a5138); HELL, BLOND, BRAUN = 0xf0d0b0, 0xc89a52, 0x4a3020
def stahlhelm(k, band=T, c=HLM, tarn=None):
    """Runder Stahlhelm: vorn kurzer Schirm, seitlich und hinten tief in den Nacken gezogen; breites Band in der Spielerfarbe"""
    with im_kopf(k), wichtig(k):
        c2 = tarn or c; f = lambda h, R, y: (R * (1 + .05 * max(0, math.cos(h)) * (R > .11)), y + (.03 * max(0, math.cos(h)) - .05 * max(0, .15 - math.cos(h)) ** .8) * max(0, min(1, (.165 - y) / .045)))
        dreh(k, [tint(c, .55), tint(c, .85), c2, c2, tint(c2, 1.06), c2], [(.096, .1), (.122, .098), (.123, .104), (.105, .132), (.1, .165), (.072, .207), (0, .223)], q(26, 14), s=(1, 1, 1.05), defo=f); band and reifband(k, band, .141, .1035, .026)
        if tarn: [kugel(k, TARN[i % 3 + 1], (math.sin(a) * r, y, math.cos(a) * r), (.032, .018, .03), 6) for i, (a, y, r) in enumerate(((.5, .19, .075), (2.0, .185, .08), (-.9, .18, .085), (-2.4, .195, .07), (0, .212, .03)))]
def feldmuetze(k, c=FG, band=T, schirm_=False):
    """Schiffchen oder Feldmütze mit kurzem Schirm"""
    with im_kopf(k), wichtig(k):
        if schirm_: haube(k, [c, c, tint(c, 1.06), c], [(.093, .108), (.1, .135), (.1, .18), (.07, .2), (0, .203)], .03); schirm(k, tint(c, .8), .118, .045)
        else: dreh(k, [c, c, tint(c, 1.08), tint(c, .9)], [(.095, .1), (.1, .14), (.066, .2), (.0, .21)], q(20, 11), s=(.92, 1, 1.16), defo=lambda h, R, y: (R, y + .022 * max(0, math.cos(h)) * (y < .15)))
        reifband(k, band, .122, .1015 if schirm_ else .1, .022)
def bluse(k, c=FG, l=.075, klappen=True, taschen=True):
    """Feldbluse: Kragen, Knopfreihe, aufgesetzte Taschen, Koppel mit Patronentaschen"""
    hemdrock(k, c, None, tint(c, .72)); schoss(k, c, l, .134, .27, 0, .0)
    if q(1, 0): [platte(k, tint(c, 1.14), [(-.021, -.02), (.021, -.02), (.021, .02), (0, .026), (-.021, .02)], .008, (e * .052, .4, vorn_z(.4) + .002), (-.05, e * .35, 0), fase=0) for e in (1, -1)]; [kugel(k, M_EISEN if 'M_EISEN' in globals() else 0xb8bcc0, (0, y, vorn_z(y) + .008), .0085, 5) for y in (.44, .4, .36, .32)]
    rohr(k, KOP, [(0, .262, 0, .124, .1), (0, .298, 0, .122, .099)], q(20, 10), 1, up=(0, 0, 1)); wichtig_(k, lambda: platte(k, 0xa8acb0, [(-.02, -.017), (.02, -.017), (.02, .017), (-.02, .017)], .01, (0, .28, .108), fase=0)); taschen and [platte(k, KOP, [(-.026, -.025), (.026, -.025), (.026, .022), (-.026, .022)], .026, (e * .068, .272, .092), (0, e * .6, 0), fase=0) for e in (1, -1)]
def klappe(k, s): platte(k, T, [(-.03, -.022), (.03, -.022), (.03, .022), (-.03, .022)], .012, (s * .004, .042, 0), (-PI / 2, 0, s * .34), fase=0, m='t')
def stiefel(k, c=FG2): stiefelbeine(k, c, STF)
def tuch_(k): halstuch(k, T)
def gepaeck(k, rolle_=T, c=0x7a6a4e): tornister(k, c, rolle_)
def dose(k): rohr(k, FGD, [(-.11, .25, -.085, .032, .032), (-.07, .36, -.125, .034, .034)], q(9, 6), 1); rohr(k, T, [(-.098, .28, -.097, .036, .036), (-.088, .305, -.106, .036, .036)], q(9, 6), 1, 't')
def karab(k, H, L=.6, bajo=False, art='muskete', **kw): gewehr(k, H, art, SCHAFT, STA, 0x3a3f46, bajo, L)
def waffe_(h, c=FG, r=None, l=None, haut=HAUT, **kw): return lambda k: arme(k, h, r, l, c=c, auf=T, haut=haut, schiene=None, beide=klappe, **kw)
def spaten(k, H, L=.34):
    with k.at(H, 0, 1, .55), wichtig(k): rohr(k, SCHAFT, [(0, -.09, 0, .013, .013), (0, L, 0, .012, .012)], 7, 1); rohr(k, SCHAFT, [(-.03, -.09, 0, .01, .01), (.03, -.09, 0, .01, .01)], 6, 1, up=(0, 0, 1)); platte(k, STAHL2, [(-.06, L - .02), (.06, L - .02), (.062, L + .1), (.03, L + .15), (0, L + .165), (-.03, L + .15), (-.062, L + .1)], .014, c2=STAHL); kugel(k, STA, (0, L - .01, .004), .02, 6)
def stiel(k, H, s=1.):
    x, y, z = H; wichtig_(k, lambda: (rohr(k, 0xb08a5a, [(x, y - .07 * s, z, .012, .012), (x, y + .11 * s, z + .03, .012, .012)], 6, 1), rohr(k, FGD, [(x, y + .1 * s, z + .028, .03 * s, .03 * s), (x, y + .17 * s, z + .047, .03 * s, .03 * s)], 8, 1), rohr(k, 0xb8bcc0, [(x, y + .112 * s, z + .031, .032 * s, .032 * s), (x, y + .122 * s, z + .034, .032 * s, .032 * s)], 8, 1)))
def mp(k, H):
    """Maschinenpistole: kurzer Lauf, langes Stangenmagazin, Schulterstütze"""
    with k.at(H): rohr(k, STA, [(0, .012, -.16, .008, .008), (0, .012, -.04, .008, .008)], 6, 1, up=(0, 1, 0)); platte(k, STA, [(-.008, -.045), (.008, -.045), (.008, .03), (-.008, .03)], .02, (0, .0, -.16), fase=0); rohr(k, 0x3a3f46, [(0, .012, -.05, .018, .02), (0, .014, .12, .017, .019), (0, .014, .15, .011, .011), (0, .014, .33, .01, .01)], 8, 1, up=(0, 1, 0)); wichtig_(k, lambda: rohr(k, 0x3a3f46, [(0, .0, .1, .011, .018), (0, -.17, .105, .011, .018)], 6, 1, up=(0, 0, 1))); rohr(k, KOP, [(0, .0, -.01, .013, .016), (0, -.07, -.025, .012, .015)], 6, 1, up=(0, 0, 1)); kugel(k, 0x15110f, (0, .014, .33), (.008, .008, .004), 6)
def mgew(k, H):
    """Leichtes Maschinengewehr: Lochmantel, Zweibein, Trommel, Gurt"""
    karab(k, H, .52, art='buechse')
    with k.at(H), wichtig(k): rohr(k, 0x3a3f46, [(0, .022, .2, .026, .026), (0, .022, .5, .024, .024)], 8, 1, up=(0, 1, 0)); rohr(k, 0x3a3f46, [(0, .022, .5, .013, .013), (0, .022, .64, .013, .013), (0, .022, .66, .02, .02)], 7, 1, up=(0, 1, 0)); [rohr(k, 0x3a3f46, [(0, .01, .48, .007, .007), (e * .06, -.12, .5, .007, .007)], 5, 1) for e in (1, -1)]; dreh(k, FGD, [(0, -.03), (.045, -.03), (.045, .03), (0, .03)], 10, p=(-.045, -.005, .04), r=(0, 0, PI / 2))
def worker0(k): bluse(k, DRL, .07, taschen=False); tuch_(k); stiefelbeine(k, DRL2, STF, gamasche=KOP); kopf(k, HELL, None, None, haare=False); haar(k, 'kurz', BLOND); feldmuetze(k, DRL2); waffe_('haengt', DRL, haut=HELL)(k)
def worker1(k): bluse(k, FG, .07, taschen=False); schuerze(k, LED, .07, .12); tuch_(k); stiefel(k, FGD); kopf(k, HAUT, None, 'schnurr', haare=False); haar(k, 'kurz', BRAUN); feldmuetze(k, FG, schirm_=True); waffe_('haengt', FG)(k)
def aufrecht(k, H):
    with k.at((H[0], H[1] + .2, H[2] + .02), 0, 1, -PI / 2 + .1): karab(k, (0, 0, 0), .64, True)
def spear0(k): bluse(k); tuch_(k); gepaeck(k); stiefel(k); kopf(k, HAUT, None, None, haare=False); haar(k, 'kurz', BRAUN); stahlhelm(k); waffe_('steht', FG, aufrecht)(k)
def spear1(k): mantel(k, FG); gepaeck(k); dose(k); stiefel(k); kopf(k, HAUT, None, 'schnurr', haare=False); stahlhelm(k); waffe_('steht', FG, aufrecht)(k)
def mantel(k, c=FG, kragen=T): feldmantel(k, c, .05, 0xb8bcc0, kragen, KOP); [platte(k, KOP, [(-.026, -.025), (.026, -.025), (.026, .022), (-.026, .022)], .026, (e * .07, .272, .1), (0, e * .6, 0), fase=0) for e in (1, -1)]; riemen(k, 1, KOP, .022)
def sword0(k): bluse(k); tuch_(k); dose(k); tasche(k, 1); stiefel(k); kopf(k, HELL, None, None, haare=False); stahlhelm(k); waffe_('steht', FG, spaten, haut=HELL)(k)
def sword1(k): mantel(k, FG3); umhang(k, T, .26); stiefel(k); kopf(k, HAUT, None, 'kinn', haare=False); stahlhelm(k); waffe_('steht', FG3, lambda k, H: spaten(k, H, .42), lambda k, H: stiel(k, H, .9))(k)
def archer0(k): bluse(k); tuch_(k); tasche(k, 1); stiefel(k); kopf(k, HELL, None, None, haare=False); haar(k, 'kurz', BLOND); feldmuetze(k); waffe_('gewehr', FG, lambda k, H: karab(k, H, .56), haut=HELL)(k)
def archer1(k): bluse(k, FG2); tuch_(k); gepaeck(k, T, TARN[0]); stiefel(k); kopf(k, HAUT, None, 'schnurr', haare=False); haar(k, 'kurz', BRAUN); feldmuetze(k, FG2, schirm_=True); waffe_('gewehr', FG2, lambda k, H: gewehr(k, H, 'fernrohr', SCHAFT, STA, 0x3a3f46, L=.6))(k)
def xbow(k): bluse(k, FG2); riemen(k, 1, KOP, .03); tuch_(k); stiefel(k, FG); kopf(k, HAUT, None, None, haare=False); stahlhelm(k, T, 0x7a826e); waffe_('gewehr', FG2, lambda k, H: karab(k, H, .5))(k)
def ross(k, c=0x6b4a32, m=0x2a1d16, d=FG2, l=.18): pferd(k, c, m); decke(k, d, T, l, 0, .11, -.24, T); brustgurt(k, KOP, 0xb8bcc0); satteltaschen(k, LED2, T); sattel(k)
def fernglas(k, H): x, y, z = H; wichtig_(k, lambda: [rohr(k, 0x2c2e30, [(x + e * .024, y + .02, z + .0, .016, .016), (x + e * .026, y + .02, z + .08, .022, .022)], 7, 1, up=(0, 1, 0)) for e in (1, -1)])
def scout(k): ross(k, 0xb0885a, 0x5a4030, T); reiter_(k, 'zuegel', fernglas, None, lambda k: (bluse(k, FG, .05), riemen(k, 1, KOP, .024), tuch_(k)), lambda k: (kopf(k, HELL, None, None, haare=False), haar(k, 'kurz', BLOND), feldmuetze(k, FG, schirm_=True)), FG2, STF, c=FG, auf=T, haut=HELL, schiene=None, beide=klappe)
def saebel_(L=.46, **kw): return lambda k, H: schwert(k, H, L, 'saebel', griff_=KOP, parier=0xd8b048, **kw)
def rider0(k): ross(k, 0x6b4a32, 0x2a1d16, T); reiter_(k, 'reiter', saebel_(.5), None, lambda k: (bluse(k, FG, .05), tuch_(k)), lambda k: (kopf(k, HAUT, None, 'schnurr', haare=False), haar(k, 'kurz', BRAUN), feldmuetze(k, FG, schirm_=True)), FG2, STF, c=FG, auf=T, schiene=None, beide=klappe)
def rider1(k): ross(k, 0x3a2a22, 0x1c1512, T, .2); karabiner_r(k); reiter_(k, 'reiter', saebel_(.56), None, lambda k: (bluse(k, FG3, .05), riemen(k, -1, KOP, .026), tuch_(k)), lambda k: (kopf(k, HELL, None, None, haare=False), stahlhelm(k)), FG2, STF, c=FG3, auf=T, haut=HELL, schiene=None, beide=klappe)
def karabiner_r(k): holster(k)
def knight(k): ross(k, 0x2a211c, 0x14100e, T, .22); holster(k); reiter_(k, 'reiter', saebel_(.6, an=.5), None, lambda k: (feldmantel(k, FG3, .0, 0xb8bcc0, T, KOP), riemen(k, 1, KOP, .028), umhang(k, T, .28)), lambda k: (kopf(k, HAUT, None, 'schnurr', haare=False), stahlhelm(k, T, 0x565e58)), FGD, STF, c=FG3, auf=T, schiene=KOP, beide=klappe)
def healer(k):
    """Sanitäter ohne Kreuzzeichen: weiße Schürze, Schirmmütze, Armbinde und Verbandstasche in Spielerfarbe"""
    bluse(k, FG2, .09, taschen=False); schuerze(k, LACK, .08, .13); tuch_(k); heilertasche(k); riemen(k, 1, LACK, .026); stiefelbeine(k, FG2, STF); kopf(k, HELL, None, None, haare=False); haar(k, 'kurz', BLOND); feldmuetze(k, FG2, schirm_=True); waffe_('locker', FG2, verband, lambda k, H: koffer(k, H), haut=HELL)(k)
def verband(k, H):
    x, y, z = H; wichtig_(k, lambda: (walze_(k, LACK, (x - .045, y + .02, z + .03), (x + .045, y + .02, z + .03), .04), platte(k, LACK, [(-.035, -.13), (.035, -.13), (.035, .0), (-.035, .0)], .008, (x, y + .015, z + .066), fase=0)))
def walze_(k, c, a, b, r): rohr(k, c, [(*a, r, r), (*b, r, r)], 9, 1, up=(0, 1, 0)); rohr(k, tint(c, .7), [(a[0] - .002, a[1], a[2], r * .4, r * .4), (b[0] + .002, b[1], b[2], r * .4, r * .4)], 6, 1, up=(0, 1, 0))
def koffer(k, H): x, y, z = H; wichtig_(k, lambda: (platte(k, LED, [(-.06, -.045), (.06, -.045), (.06, .045), (-.06, .045)], .06, (x, y - .08, z + .01), (0, PI / 2, 0), fase=0), platte(k, T, [(-.064, -.012), (.064, -.012), (.064, .012), (-.064, .012)], .066, (x, y - .08, z + .01), (0, PI / 2, 0), fase=0, m='t')))
def bannerm(k): mantel(k, FG); stiefel(k); kopf(k, HAUT, None, None, haare=False); stahlhelm(k); waffe_('steht', FG, lambda k, H: banner(k, H, 'gerade', .46, .42, None, None, saum=LACK, L=1.24))(k)
def gunner(k): bluse(k, taschen=False); patronengurt(k, 1, KOP, 0xd0a040, 9); patronengurt(k, -1, KOP, 0xd0a040, 9); tuch_(k); dose(k); stiefel(k); kopf(k, HAUT, None, 'voll', haare=False); stahlhelm(k); waffe_('gewehr', FG, mgew)(k)
def musk(k): bluse(k); tuch_(k); gepaeck(k); stiefel(k); kopf(k, HELL, None, None, haare=False); stahlhelm(k); waffe_('gewehr', FG, lambda k, H: karab(k, H, .58, True), haut=HELL)(k)
def flecken(k, z=1.):
    P = ((-.05, .42, 0), (.055, .38, 1), (-.02, .34, 2), (.045, .22, 0), (-.06, .2, 1))
    [platte(k, TARN[1 + i], [(-.028, -.016), (.014, -.024), (.032, .004), (.01, .022), (-.022, .016)], .006, (x, y, vorn_z(y) + .002 if y > .3 else .118), (-.05, x * 6, i), fase=0) for x, y, i in P]; q(1, 0) and [platte(k, TARN[1 + i], [(-.03, -.018), (.016, -.024), (.034, .006), (0, .024)], .006, (x, y, -.108), (0, PI, i), fase=0) for x, y, i in ((-.04, .42, 1), (.045, .37, 2), (0, .22, 0))]
def skirm(k): bluse(k, TARN[0], .09); flecken(k); tuch_(k); stiefel(k); kopf(k, HAUT, None, 'kinn', haare=False); stahlhelm(k, T, HLM, TARN[0]); waffe_('gewehr', TARN[0], lambda k, H: gewehr(k, H, 'fernrohr', SCHAFT, STA, 0x3a3f46, L=.64))(k)
def gren(k): bluse(k, FG, taschen=False); riemen(k, 1, KOP, .026); tuch_(k); tasche(k, 1); dose(k); stiefel(k); [stiel(k, (e * .07, .25, .115), .8) for e in q((1, -1), (1,))]; kopf(k, HAUT, None, 'voll', haare=False); stahlhelm(k); waffe_('wurf', FG, lambda k, H: stiel(k, H, 1.15), lambda k, H: stiel(k, H, 1.))(k)
def drag(k): ross(k, 0x8a6a4a, 0x3a2a1e, T, .2); reiter_(k, 'gewehr', lambda k, H: karab(k, H, .44), None, lambda k: (feldmantel(k, FG, .0, 0xb8bcc0, T, KOP), riemen(k, 1, KOP, .024)), lambda k: (kopf(k, HAUT, None, None, haare=False), stahlhelm(k)), FG2, STF, c=FG, auf=T, schiene=None, beide=klappe)
def keg(k):
    """Pionier mit geballter Ladung"""
    bluse(k, FG3, taschen=False); schuerze(k, KOP, .07, .1); tuch_(k); stiefel(k, FGD); kopf(k, HAUT, None, 'voll', haare=False); stahlhelm(k); waffe_('fass', FG3)(k); pulverfass(k, c=TEERB, reif_=STA)
def guard(k): mantel(k, FG3); schulterkragen(k, T, .135, .436); stiefel(k, FG3); kopf(k, HELL, None, None, haare=False); stahlhelm(k, T, 0x565e58); waffe_('gewehr', FG3, lambda k, H: karab(k, H, .6, True), haut=HELL)(k)
def rep(k): bluse(k, FG2); gepaeck(k, T, 0x6a6a50); tuch_(k); stiefel(k, FG); kopf(k, HAUT, None, 'schnurr', haare=False); haar(k, 'kurz', BRAUN); feldmuetze(k, FG2, schirm_=True); waffe_('gewehr', FG2, lambda k, H: (karab(k, H, .48), k.at(H).__enter__(), platte(k, 0x3a3f46, [(-.02, -.07), (.02, -.07), (.022, .0), (-.022, .0)], .02, (0, -.01, .06), (0, PI / 2, 0), fase=0), k.st.pop()))(k)
def cuir(k): ross(k, 0x4a342a, 0x1c1512, T, .22); holster(k); reiter_(k, 'zuegel', saebel_(.6, an=.5), None, lambda k: (feldmantel(k, FG, .0, 0xb8bcc0, T, KOP), kuerass(k, 0x7b8288, None), umhang(k, T, .26)), lambda k: (kopf(k, HAUT, None, 'schnurr', haare=False), stahlhelm(k)), FG2, STF, c=FG, auf=T, schiene=KOP, beide=klappe)
def sturm(k):
    """Sondertruppe: Sturmsoldat in Tarnjacke mit Maschinenpistole, Magazintaschen, Stielhandgranate im Koppel, Zeltbahn in Spielerfarbe"""
    bluse(k, TARN[0], .1, taschen=False); flecken(k); tuch_(k); [platte(k, KOP, [(-.014, -.045), (.014, -.045), (.014, .04), (-.014, .04)], .024, (x, .262, .105), (0, x * 4, 0), fase=0) for x in (-.085, -.052, .052, .085)]; gepaeck(k, T, TARN[1]); dose(k); stiel(k, (.02, .25, .118), .8); stiefel(k, FG2); kopf(k, HAUT, None, 'kinn', haare=False); stahlhelm(k, T, HLM, TARN[0]); waffe_('gewehr', TARN[0], mp)(k)
FIG = volk(u_worker_f20=worker0, u_worker_f20_1=worker1, u_spear_f20=spear0, u_spear_f20_1=spear1, u_sword_f20=sword0, u_sword_f20_1=sword1, u_archer_f20=archer0, u_archer_f20_1=archer1, u_xbow_f20=xbow, u_scout_f20=scout, u_rider_f20=rider0, u_rider_f20_1=rider1, u_knight_f20=knight, u_healer_f20=healer, u_banner_f20=bannerm, u_gunner_f20=gunner, u_musk_f20=musk, u_skirm_f20=skirm, u_gren_f20=gren, u_drag_f20=drag, u_keg_f20=keg, u_guard_f20=guard, u_rep_f20=rep, u_cuir_f20=cuir, u_f20=sturm)
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(20, FIG)
