# Neuer Bildstil: Truppen der Araber/Abbasiden (Volk 36) aus stilkit.py: Kopftücher mit Kordel, weite Mäntel, lose gewickelte Turbane mit langem Ende, schwarze Hoftracht, gerade Klingen, Achtsternschilde, Kamel
#   Blender -b --factory-startup --python bannermark/blender/stilf_36.py [-- bild.png fern u_musk_v36 …]      danach: node bannermark/tools/pack.mjs st36 sh36
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilextra_orient import z_achtstern, z_mond, wulst, mantelsack, fest, zeichenschild, schlegel
S.GOLD = M_GOLD; NACHTS, INDIGO, SAFRAN, GRANAT, SAND_, KAMELH = 0x34303c, 0x33497e, 0xe2a63a, 0x9c3436, 0xe0c798, 0xc39a68
def achtschild(k, H, r=.15, c=T, g=.1, ring=None, reiter=False, rand=None): zeichenschild(k, H, lambda k, g_: z_achtstern(k, g_, M_GOLD if c != M_GOLD else T, WEISS), r, c, rand, reiter, ring)
def helmtuch(k, c=WEISS, ende=True, feder=None, z=None, helm=STAHL):
    """Spitzer Helm mit umgewickeltem Tuch, dessen Ende auf die Schulter fällt"""
    spitzkappe(k, helm, z or GOLD, None, KETTE, None, .24)
    with im_kopf(k): wulst(k, c, .138, .096, .025, -.014, .6); ende and rohr(k, c, [(-.06, .135, -.085, .026, .013), (-.075, .05, -.11, .032, .013), (-.07, -.07, -.115, .034, .013), (-.07, -.13, -.115, .03, .008)], 8, 2, mt(c), (1, .8)); feder and federn(k, [(feder, 0, .185, .095, 1.2)])
def bischt(k, c=T, saum=M_GOLD, l=.1):
    """Weiter offener Mantel über dem Rücken, goldene Borte vorn"""
    umhang(k, c, .43 - l); wichtig_(k, lambda: [rohr(k, saum, [(s * .066, .5, .07, .011, .007), (s * .07, .4, .1, .012, .007), (s * .076, .29, .108, .012, .007)], 6, 1, mt(saum)) for s in (1, -1)]); wichtig_(k, lambda: [rohr(k, c, [(s * .085, .505, .05, .03, .02), (s * .096, .4, .078, .03, .018), (s * .104, .27, .085, .032, .014)], 8, 2, mt(c)) for s in (1, -1)])
def wichtig_(k, f):
    with wichtig(k): f()
def rumh(k, stufe=0):
    """Stammeskrieger: Kopftuch, gestreifter Mantel, langer Rohrspeer; aufgewertet Kettenhemd und Helm mit Tuch"""
    haut = HAUT_BRAUN if not stufe else HAUT_OLIV
    if stufe: kettenhemd(k, KETTE, .12, T); bischt(k, T); schaerpe(k, GRANAT); stiefelbeine(k, LEIN, LED2)
    else: robe(k, LEIN, T, .08, w=.142, guertel_=LED2); bischt(k, T, WEISS); sandalen(k, haut)
    kopf(k, haut, None, 'voll' if stufe else 'schnurr', haare=False); helmtuch(k) if stufe else kopftuch(k, WEISS, T, .17)
    arme(k, 'steht', lambda k, H: stange(k, H, 'blatt' if not stufe else 'breit', 1.12, .32, quaste=T if not stufe else GRANAT), lambda k, H: achtschild(k, H, .135 if not stufe else .155, KAMELH if not stufe else T, .085, T if not stufe else WEISS), c=LEIN if not stufe else KETTE, auf=T, haut=haut, schiene=LED if not stufe else STAHL)
def ansar(k, stufe=0):
    """Schwertkämpfer: weißer Turban, gerade Klinge; aufgewertet Schuppenpanzer und schwarzer Hofmantel"""
    haut = HAUT_OLIV if not stufe else HAUT_BRAUN
    if stufe: kettenhemd(k, KETTE, .13, GOLD); schuppen(k, M_GOLD, tint(M_GOLD, .82)) if q(1, 0) else kuerass(k, M_GOLD, None, False); umhang(k, NACHTS, .38); schaerpe(k, T)
    else: hemdrock(k, WEISS, T); lederpanzer(k, LED3, T); schaerpe(k, T)
    pluderhose(k, WEISS if stufe else T, LED2, False, .85); kopf(k, haut, None, 'voll', haare=False); helmtuch(k, NACHTS, True, T) if stufe else turban(k, WEISS, T, tuch_=WEISS)
    arme(k, 'steht', lambda k, H: schwert(k, H, .5, 'gerade'), lambda k, H: achtschild(k, H, .17, T, .12, NACHTS if stufe else WEISS), c=KETTE if stufe else WEISS, auf=T, haut=haut, schiene=STAHL if stufe else LED, beide=(lambda k, s: schulter(k, s, M_GOLD, T)) if stufe else None)
def kufa(k, stufe=0):
    """Bogner aus Kufa: safrangelber Rock, Turban; aufgewertet Lamellen und Helm mit Tuch"""
    haut = HAUT if not stufe else HAUT_OLIV
    if stufe: hemdrock(k, INDIGO, T); lamellen(k, STAHL, T); schaerpe(k, T)
    else: hemdrock(k, SAFRAN, T); fellweste(k, T, .27, .0); schaerpe(k, WEISS)
    koecher(k); pluderhose(k, WEISS, LED2, False, .85); kopf(k, haut, None, None if not stufe else 'voll', haare=False); helmtuch(k, T) if stufe else turban(k, T, SAFRAN, tuch_=T)
    arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .33, GRANAT), c=SAFRAN if not stufe else INDIGO, auf=T, haut=haut, schiene=LED2)
def qaus(k):
    """Schwerer Bogner mit Fußbogen: Steppmantel, rotes Kopftuch, großer Hornbogen"""
    steppwams(k, SAND_, T, .12); schaerpe(k, T); koecher(k, ); stiefelbeine(k, INDIGO, LED2); kopf(k, HAUT_BRAUN, None, 'voll', haare=False); kopftuch(k, GRANAT, NACHTS, .17); arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .41, LED2, M_GOLD), c=SAND_, auf=T, haut=HAUT_BRAUN, schiene=LED2, w=1.05)
def tufang(k):
    """Schütze der Linie: langer weißer Rock, Mantel in Spielerfarbe, Patronengurt"""
    robe(k, WEISS, T, .08, w=.142, guertel_=GRANAT); patronengurt(k, 1, LED2); umhang(k, T, .33); stiefelbeine(k, WEISS, LED2); kopf(k, HAUT_OLIV, None, 'schnurr', haare=False); turban(k, WEISS, T, tuch_=T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ), None, c=WEISS, auf=T, haut=HAUT_OLIV)
def beduine_(k):
    """Wüstenschütze: verhülltes Gesicht, gestreifter Kamelhaarmantel, lange silberne Flinte"""
    robe(k, KAMELH, WEISS, .1, c2=LEIN, w=.144, guertel_=T); pulverhorn(k); riemen(k, 1, LED2, .034, o=.02); scheide(k, .24, M_GOLD, krumm=.12); sandalen(k, HAUT_BRAUN); kopf(k, HAUT_BRAUN, None, None, haare=False); schleier(k, T); kopftuch(k, T, WEISS, .17); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HOLZ2), None, c=KAMELH, auf=T, haut=HAUT_BRAUN)
def qarura(k):
    """Werfer gläserner Feuerflaschen: nasse Lederschürze, rotes Tuch, Flaschengurt"""
    hemdrock(k, INDIGO, T); schuerze(k, LED3, .08, .12, .225, .125); riemen(k, 1, LED2, .036); wichtig_(k, lambda: [flasche(k, (-.07 + .05 * i, .43 - .045 * i, .115 + .004 * i), .7) for i in range(3)]); schaerpe(k, T, False); pluderhose(k, T, LED2, False, .85); kopf(k, HAUT_OLIV, None, 'voll', haare=False); turban(k, GRANAT, T, h=.8); arme(k, 'wurf', lambda k, H: topf(k, H, 0x3f8f8a, T, .05), None, c=INDIGO, auf=T, haut=HAUT_OLIV, hand=LED, schiene=LED2)
def flasche(k, p, s=1.): x, y, z = p; dreh(k, [0x58b0a8, 0x58b0a8, LED2, SAFRAN], [(.012 * s, -.03 * s), (.026 * s, -.01 * s), (.011 * s, .024 * s), (.014 * s, .04 * s), (0, .044 * s)], 9, 'v', p)
def handrohr(k):
    """Handrohrschütze: Ölhaut-Umhang, Lunte, kurzes Bronzerohr"""
    hemdrock(k, GRANAT, T); steppwams(k, 0x8a6e4e, T, .2); tasche(k, 1); pulverhorn(k); riemen(k, 1, LED2, .034); stiefelbeine(k, T, LED2); kopf(k, HAUT2, None, 'voll', haare=False); helmtuch(k, GRANAT, True, None, None, 0x8a7a5a); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ, M_BRONZE, M_BRONZE), None, c=GRANAT, auf=T, haut=HAUT2, schiene=LED2)
def haras(k):
    """Leibwache des Kalifen: schwarze Hoftracht mit Goldborten, hoher schwarzer Turban mit Feder"""
    mantelkleid(k, NACHTS, M_GOLD, .03, weste=T, guertel_=M_GOLD, w=.156); bischt(k, T, M_GOLD, .05); stiefelbeine(k, NACHTS, GRANAT); kopf(k, HAUT_BRAUN, None, 'voll', haare=False); turban(k, NACHTS, T, WEISS, GRANAT, tuch_=NACHTS, h=1.1); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HOLZ2, M_GOLD), None, c=NACHTS, auf=M_GOLD, haut=HAUT_BRAUN, schiene=M_GOLD, w=1.04)
def karawane(k):
    """Karawanenwacht: kurzer Khakirock, Doppelgurte, Kopftuch, Repetierbüchse"""
    uniformrock(k, KAMELH, T, riemen_=None, schoesse=True); patronengurt(k, 1, LED2); patronengurt(k, -1, LED2); schaerpe(k, T); tornister(k, LED3, WEISS); stiefelbeine(k, LEIN, LED2); kopf(k, HAUT_OLIV, None, 'schnurr', haare=False); kopftuch(k, WEISS, T, .17, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier'), None, c=KAMELH, auf=T, haut=HAUT_OLIV)
def sprenger(k):
    hemdrock(k, SAND_, T); schuerze(k, LED2, .08, .13, .225, .125); schaerpe(k, GRANAT, False); pluderhose(k, INDIGO, LED2, False, .8); kopf(k, HAUT_BRAUN, None, None, haare=False); schleier(k, GRANAT); turban(k, T, GRANAT, h=.8, tuch_=T); arme(k, 'fass', None, None, c=SAND_, auf=T, haut=HAUT_BRAUN, hand=LED2); pulverfass(k)
def arbeiter(k, frau=0):
    """Arbeiter mit Tuch und hochgebundenem Rock; aufgewertet eine Frau im bestickten Kleid"""
    if frau: robe(k, INDIGO, M_GOLD, .03, c2=T, mitte=SAFRAN, guertel_=M_GOLD); stiefelbeine(k, WEISS, LED2); kopf(k, HAUT_OLIV, None, None); kopftuch(k, T, M_GOLD, .22, WEISS); arme(k, 'haengt', None, None, c=INDIGO, auf=SAFRAN, haut=HAUT_OLIV, schiene=None)
    else: hemdrock(k, LEIN, T); schaerpe(k, T); tasche(k, 1); sandalen(k, HAUT_BRAUN); kopf(k, HAUT_BRAUN, None, 'voll', haare=False); turban(k, LEIN, T, h=.8); arme(k, 'haengt', None, None, c=LEIN, auf=T, haut=HAUT_BRAUN, schiene=None)
def beduinenreiter(k, stufe=0):
    """Leichter Reiter auf Araberpferd mit wehendem Tuch und langer Lanze; aufgewertet Kettenhemd"""
    haut = HAUT_BRAUN if not stufe else HAUT_OLIV; pferd(k, 0xe8e0d2 if not stufe else 0x8a4e2c, 0xcfc6b8 if not stufe else 0x1e1410); decke(k, T, WEISS if not stufe else GOLD, .17, 5, quasten=GRANAT); brustgurt(k, GRANAT, None, T); sattel(k, LED); reitbeine(k, WEISS, LED2)
    with sitz(k):
        if stufe: kettenhemd(k, KETTE, .2, T); umhang(k, T, .33); schaerpe(k, GRANAT, False); kopf(k, haut, None, 'voll', haare=False); helmtuch(k, WEISS, True)
        else: mantelkleid(k, LEIN, T, .2, weste=T, guertel_=GRANAT); umhang(k, T, .33); kopf(k, haut, None, None, haare=False); kopftuch(k, WEISS, GRANAT, .2)
    arme_reiter(k, 'reiter', lambda k, H: (stange(k, H, 'blatt', 1.15, .35), stufe and wimpel(k, schaft(k, H, 1.02, .2, HOLZ, .0125))), lambda k, H: achtschild(k, H, .13, T, .085, WEISS, True), c=LEIN if not stufe else KETTE, auf=T, haut=haut, schiene=LED)
def faris(k):
    """Ritter des Kalifen: Rappe mit goldener Rossstirn, schwarzer Mantel, Goldhelm, Lanze mit schwarzem Wimpel"""
    pferd(k, 0x332a2c, 0x181214); decke(k, T, M_GOLD, .27, 6, .12, -.25, M_GOLD); rossstirn(k, M_GOLD); sattel(k, GRANAT); reitbeine(k, WEISS, LED2, STAHL)
    with sitz(k): kettenhemd(k, KETTE, .18, M_GOLD); q(1, 0) and schuppen(k, STAHL, STAHL2); schaerpe(k, T, False); umhang(k, NACHTS, .36); kopf(k, HAUT_OLIV, None, 'voll', haare=False); helmtuch(k, T, True, WEISS, None, M_GOLD)
    arme_reiter(k, 'reiter', fest(lambda k, H: (stange(k, H, 'lang', 1.15, .33), wimpel(k, schaft(k, H, .98, .2, HOLZ, .0125)))), lambda k, H: achtschild(k, H, .15, T, .1, NACHTS, True), c=KETTE, auf=M_GOLD, haut=HAUT_OLIV, schiene=STAHL, beide=lambda k, s: schulter(k, s, STAHL, GOLD))
def kundschafter(k):
    """Falkner der Wüste: Fuchs, blauer Mantel, Wasserschläuche"""
    pferd(k, 0xb5703a, 0xe0c898); decke(k, KAMELH, T, .17, 3, quasten=T); satteltaschen(k, LED3, T); sattel(k, LED); reitbeine(k, WEISS, LED2)
    with sitz(k): mantelkleid(k, INDIGO, M_GOLD, .2, guertel_=SAFRAN); umhang(k, T, .33); kopf(k, HAUT_BRAUN, None, 'schnurr', haare=False); kopftuch(k, T, M_GOLD, .2)
    arme_reiter(k, 'zuegel', lambda k, H: falke(k, H), None, c=INDIGO, auf=T, haut=HAUT_BRAUN, schiene=LED)
def falke(k, H):
    with wichtig(k): x, y, z = H; rohr(k, 0x8a6a4a, [(x, y + .03, z + .01, .012, .01), (x, y + .07, z + .01, .03, .028), (x, y + .12, z + .005, .032, .03), (x, y + .155, z + .01, .02, .022), (x, y + .185, z + .015, .02, .022), (x, y + .2, z + .015, .006, .007)], 9, 2); k.cone(SAFRAN, (x, y + .18, z + .03), .009, .022, 5); rohr(k, 0x5d4632, [(x, y + .1, z - .02, .026, .01), (x, y + .02, z - .035, .018, .008), (x, y - .03, z - .04, .012, .005)], 7, 1)
def karabinier(k):
    """Berittener Schütze: Falbe, gestreifter Mantel, Turban, Karabiner"""
    pferd(k, 0xd0aa72, 0x3a2a20); decke(k, T, SAFRAN, .18, 4); brustgurt(k, LED2, None, GRANAT); holster(k); sattel(k, LED); reitbeine(k, INDIGO, LED2)
    with sitz(k): mantelkleid(k, WEISS, T, .2, weste=T, guertel_=T); patronengurt(k, 1, LED2); umhang(k, T, .28); kopf(k, HAUT, None, 'voll', haare=False); turban(k, SAFRAN, T, tuch_=SAFRAN)
    arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner', HOLZ), None, c=WEISS, auf=T, haut=HAUT)
def samarra(k):
    """Panzerreiter von Samarra: Ross im gesteppten Panzer, Maskenhelm, gerades Langschwert"""
    pferd(k, 0xe4ddd0, 0xb8b0a4); panzerdecke(k, M_GOLD, GRANAT); decke(k, T, M_GOLD, .2, 4); rossstirn(k, STAHL); sattel(k, GRANAT); reitbeine(k, KETTE, LED2, STAHL)
    with sitz(k): kettenhemd(k, KETTE, .18, GOLD); q(1, 0) and lamellen(k, STAHL, GRANAT); schaerpe(k, T, False); kopf(k, HAUT2, None, None, haare=False); schleier(k, KETTE); helmtuch(k, GRANAT, False, T, None, STAHL)
    arme_reiter(k, 'zuegel', fest(lambda k, H: schwert(k, H, .56, 'gerade', an=.55)), None, c=KETTE, auf=GOLD, haut=HAUT2, schiene=STAHL, beide=lambda k, s: schulter(k, s, STAHL, GOLD))
def fahne(k):
    """Träger des schwarzen Banners: Achtstern auf Spielerfarbe, schwarze Zungen"""
    mantelkleid(k, WEISS, M_GOLD, .04, weste=NACHTS, guertel_=M_GOLD); stiefelbeine(k, NACHTS, LED2); kopf(k, HAUT_OLIV, None, 'voll', haare=False); turban(k, NACHTS, T, None, GRANAT); arme(k, 'steht', lambda k, H: banner(k, H, 'zungen', .44, .5, lambda k: z_achtstern(k, .13, M_GOLD, WEISS)), None, c=WEISS, auf=M_GOLD, haut=HAUT_OLIV)
def hakim(k):
    """Arzt aus dem Haus der Weisheit: langer Mantel, grauer Bart, Buch und Stab"""
    robe(k, WEISS, M_GOLD, .0, mitte=INDIGO, guertel_=T); bischt(k, T, M_GOLD, .04); stiefelbeine(k, WEISS, LED); kopf(k, HAUT2, None, 'voll', haare=False); turban(k, WEISS, INDIGO, tuch_=WEISS, h=1.1); heilertasche(k); arme(k, 'locker', lambda k, H: heilstab(k, H, art='licht'), korb, c=WEISS, auf=T, haut=HAUT2, schiene=None)
def mamluk(k):
    """Kamelreiter: geschmücktes Kamel, gelber Rock, Helm mit Tuch, Wurfsäbel und Köcher voller Klingen"""
    with k.at((0, 0, 0), 0, .86): kamel(k, 0xd2a86c, 0x9a7040, T, M_GOLD); wichtig_(k, lambda: [(rohr(k, c, [(s * .135, .66, z, .03, .035), (s * .15, .58, z, .042, .05), (s * .15, .47, z, .038, .046), (s * .145, .44, z, .01, .012)], 9, 1, mt(c)), rohr(k, GRANAT, [(s * .15, .44, z, .01, .01), (s * .15, .37, z, .02, .02), (s * .15, .35, z, .003, .003)], 6, 1)) for s in (1, -1) for z, c in ((-.24, GRANAT),)])
    with reiter(k, .1):
        reitbeine(k, GRANAT, SAFRAN)
        with sitz(k): kettenhemd(k, KETTE, .2, GOLD); mantelweste(k, SAFRAN); schaerpe(k, T); umhang(k, T, .32); wichtig_(k, lambda: [schwertruecken(k, s) for s in (1, -1)]); kopf(k, HAUT_OLIV, None, 'schnurr', haare=False); helmtuch(k, WEISS, True, T)
        arme_reiter(k, 'reiter', lambda k, H: schwert(k, H, .5, 'saebel'), lambda k, H: achtschild(k, H, .14, T, .09, WEISS, True), c=SAFRAN, auf=T, haut=HAUT_OLIV, schiene=STAHL)
def mantelweste(k, c): hemd(k, c, 1.12, 1.15, unten=.27); wichtig_(k, lambda: [rohr(k, GOLD, [(s * .03, .485, .1, .009, .006), (s * .03, .29, .112, .009, .006)], 6, 1, mt(GOLD)) for s in (1, -1)])
def schwertruecken(k, s): rohr(k, LED2, [(s * .12, .3, -.14, .016, .01), (-s * .05, .5, -.15, .018, .01), (-s * .09, .55, -.15, .018, .01)], 6, 1); rohr(k, M_GOLD, [(-s * .07, .56, -.15, .03, .012), (-s * .1, .575, -.15, .03, .012)], 6, 1); kugel(k, GRANAT, (-s * .12, .6, -.15), (.016, .02, .016), 7)
def ghulam(k):
    """Ghulam der Garde: Lamellenpanzer, langer Spitzhelm mit Rossschweif, Bogen, gerades Schwert an der Seite"""
    hemdrock(k, GRANAT, M_GOLD); lamellen(k, M_GOLD, T); schaerpe(k, T); umhang(k, T, .34); scheide(k, .32, NACHTS); koecher(k); stiefelbeine(k, NACHTS, LED2, ); kopf(k, HAUT, None, 'schnurr', haare=False); spitzkappe(k, STAHL, M_GOLD, None, KETTE, T, .3); arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .36, NACHTS, M_GOLD), c=GRANAT, auf=M_GOLD, haut=HAUT, schiene=M_GOLD, beide=lambda k, s: schulter(k, s, STAHL, T))
def naffat(k):
    """Feuerwerfer: nasser grauer Filzmantel mit Kapuze, Gesichtstuch, brennender Naphthatopf, Kupferkanister"""
    steppwams(k, 0x8b8478, T, .07); schuerze(k, LED2, .08, .14, .225, .13); schaerpe(k, T, False); riemen(k, 1, LED2, .034); stiefelbeine(k, 0x6a6258, LED2); kopf(k, HAUT_OLIV, None, None, haare=False); schleier(k, T); kapuze(k, 0x8b8478, True, 0, 1.05)
    wichtig_(k, lambda: (dreh(k, [M_KUPFER, M_KUPFER, T, M_KUPFER, M_KUPFER, M_GOLD], [(.05, .3), (.062, .32), (.064, .38), (.064, .42), (.058, .5), (.02, .54), (.02, .57)], 12, mt(T), (0, 0, -.16)),))
    arme(k, 'wurf', lambda k, H: topf(k, H, 0xa5552c, T, .058), None, c=0x8b8478, auf=T, haut=HAUT_OLIV, hand=LED2, schiene=LED2)
FIG = volk(('u_f36',), u_f36=mamluk, u_spear_f36=rumh, u_spear_f36_1=lambda k: rumh(k, 1), u_sword_f36=ansar, u_sword_f36_1=lambda k: ansar(k, 1), u_archer_f36=kufa, u_archer_f36_1=lambda k: kufa(k, 1), u_xbow_v36=qaus, u_musk_v36=tufang, u_skirm_v36=beduine_, u_gren_v36=qarura, u_gunner_f36=handrohr, u_guard_v36=haras, u_rep_f36=karawane, u_keg_f36=sprenger, u_worker_f36=arbeiter, u_worker_f36_1=lambda k: arbeiter(k, 1),
    u_rider_f36=beduinenreiter, u_rider_f36_1=lambda k: beduinenreiter(k, 1), u_knight_f36=faris, u_scout_f36=kundschafter, u_drag_f36=karabinier, u_cuir_v36=samarra, u_banner_f36=fahne, u_healer_f36=hakim, u_sp36a_v36=ghulam, u_sp36b_v36=naffat)
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(36, FIG)
