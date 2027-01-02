# Neuer Bildstil: Truppen der Byzantiner (Volk 26): goldene Lamellenpanzer, Spitzhelme mit Schuppenbehang und Federbüschel, lange Tropfenschilde, Masken der Kataphrakte, Siphon mit Griechischem Feuer, Warägergarde
#   Blender -b --factory-startup --python bannermark/blender/stilf_26.py [-- bild.png fern u_musk_v26 …]      danach: node bannermark/tools/pack.mjs st26 sh26
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilextra_antike import mager, z_adler2, himation
S.GOLD = M_GOLD; PORPH, PORPH2, CREME, GOLDT, PETROL, TINTE, GRAUB = 0x7d2b45, 0x521a2e, 0xf3e9d6, 0xe0aa3c, 0x2f6a68, 0x2f2b38, 0xb9b2a6      # Porphyr, Goldstoff und Petrol nur als Zweitfarben
def byzhelm(k, c=STAHL, busch=T, behang=KETTE, rand=GOLD, h=.24, feder=None):
    """Spitzhelm mit Goldrippen, Stirnreif, Behang bis auf die Schultern und aufrechtem Büschel"""
    with im_kopf(k):
        haube(k, c, [(.087, .104), (.0935, .112), (.09, .14), (.074, .178), (.045, .212), (.016, h)], .03); [rohr(k, rand, [(math.sin(a) * r, y, math.cos(a) * r * 1.03 + z, .006, .006) for r, y, z in ((.0945, .116, 0), (.088, .15, -.002), (.066, .19, -.004), (.02, h - .003, -.004))], 5, 1) for a in (0, 1.05, 2.1, PI, -2.1, -1.05)]; reifband(k, rand, .114, .0935, .02); behang is not None and nackenschutz(k, behang, .15, .42); wangen(k, c)
        if busch is not None:
            with wichtig(k): rohr(k, rand, [(0, h - .01, -.004, .012, .012), (0, h + .03, -.004, .01, .01)], 7, 1); rohr(k, busch, [(0, h + .02, -.004, .012, .012), (0, h + .06, -.006, .032, .032), (0, h + .1, -.02, .04, .038), (0, h + .12, -.05, .026, .024), (0, h + .09, -.075, .006, .006)], 10, 2, mt(busch), (.8, 1.1), fold=lambda t, a: 1 + .12 * math.cos(a * 5))
        if feder is not None:
            with wichtig(k): federn(k, [(feder, s * .09, .14, -.01, .17) for s in (1, -1)])
def tropfen(k, H, art='sparren', c=T, c2=CREME, c3=GOLDT, g=(.13, .24), reiter=False, zeichen=None):
    """Langer Tropfenschild mit Muster"""
    schild(k, (-.1, H[1] - .02, H[2]) if reiter else (-.045, H[1] - .03, H[2] + .05), 'drachen', g, -1.05 if reiter else -.4, farben=muster(art, c, c2, c3), rand=M_GOLD, buckel=None if zeichen else M_BRONZE, wolb=.025, zeichen=zeichen)
def adler_s(r, c=M_GOLD):
    def g(k):
        with wichtig(k): z_adler2(k, r, c)
    return g
def rund_(k, H, r=.165, art='sonne', reiter=False, **kw): schild(k, (-.1, H[1], H[2]) if reiter else (-.045, H[1], H[2] + .05), 'rund', (r, r), -1.05 if reiter else -.4, farben=muster(art, T, CREME, PORPH), rand=M_GOLD, buckel=M_GOLD, wolb=.035, **kw)
def zierrock(k, c=T, c2=GOLDT, y=.1):
    """Knielange Tunika mit Goldborte am Saum, Schulterflecken und Mittelstreifen"""
    rumpf(k, c, kragen=None, offen=False, rock=False, guertel=None); hemd(k, c, 1.04, 1.06); schoss(k, c, y, .146, .29, 8, .055, c2, breit=.034); [scheibe(k, c2, (s * .062, .44, vorn_z(.44) + .0), .022, .008) for s in (1, -1)]
def kontarat(k, stufe=0):
    """Kontarat: Steppwams in Porphyr, Spitzhelm, Tropfenschild, lange Kontarion-Lanze; aufgewertet goldene Schuppen"""
    haut = HAUT_OLIV if not stufe else HAUT; zierrock(k)
    if stufe: schuppen(k, M_GOLD, tint(M_GOLD, 1.25)); streifen(k, PORPH, GOLD); umhang(k, PORPH, .3)
    else: steppwams(k, PORPH, GOLDT, .2)
    guertel(k, LED2); stiefelbeine(k, CREME if not stufe else PORPH2, LED3 if not stufe else 0x6a2f2a); kopf(k, haut, None, 'voll', haare=False); byzhelm(k, STAHL if not stufe else M_GOLD, T, KETTE if not stufe else M_BRONZE)
    arme(k, 'steht', lambda k, H: stange(k, H, 'lang' if stufe else 'blatt', 1.12, .32, quaste=T if stufe else None), lambda k, H: tropfen(k, H, 'sparren' if not stufe else 'pfahl', T, CREME if not stufe else GOLDT), c=T, auf=GOLDT, haut=haut, schiene=LED if not stufe else M_GOLD, beide=(lambda k, s: schulter(k, s, M_GOLD, PORPH)) if stufe else None)
def spatharios(k, stufe=0):
    """Spatharios: Lamellenpanzer, Rundschild mit Strahlen, gerades Schwert"""
    haut = HAUT2; zierrock(k, T if not stufe else PORPH); lamellen(k, STAHL2 if not stufe else M_GOLD, T if not stufe else CREME); guertel(k, LED2); stufe and umhang(k, T, .36); stiefelbeine(k, CREME, LED3, LED); kopf(k, haut, None, 'schnurr' if not stufe else None, haare=False); byzhelm(k, STAHL if not stufe else M_GOLD, CREME if not stufe else T)
    arme(k, 'steht', lambda k, H: schwert(k, H, .46, 'gerade', parier=GOLD), lambda k, H: rund_(k, H, .17, 'sonne' if not stufe else 'viertel'), c=T if not stufe else PORPH, auf=GOLDT, haut=haut, schiene=STAHL2 if not stufe else M_GOLD, beide=lambda k, s: schulter(k, s, STAHL if not stufe else M_GOLD, GOLDT))
def toxot(k, stufe=0):
    """Toxot: Kaftan und Turbanbinde; aufgewertet Spitzhelm und Schuppenkragen"""
    haut = HAUT_BRAUN if not stufe else HAUT_OLIV; mantelkleid(k, T, GOLDT, .12, .145, CREME, PORPH); koecher(k); riemen(k, 1, LED2); pluderhose(k, PETROL, LED3, False); kopf(k, haut, None, None if not stufe else 'voll', haare=False)
    if stufe: byzhelm(k, M_BRONZE, CREME, M_BRONZE); schulterkragen(k, M_BRONZE, .15, .42, 8)
    else: turban(k, CREME, T, h=.75)
    arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .31, PORPH, M_GOLD), c=T, auf=GOLDT, haut=haut, schiene=LED)
def tzangra(k):
    """Tzangra-Schütze: Ledermantel, Kappe mit Nackentuch"""
    zierrock(k, PETROL); lederpanzer(k, 0x8a5230); schaerpe(k, T); koecher(k); stiefelbeine(k, CREME, LED2, LED); kopf(k, HAUT, None, None, haare=False); haar(k, 'kurz'); byzhelm(k, LED3, None, T, GOLDT, .2); arme(k, 'armbrust', armbrust, None, c=PETROL, auf=T, schiene=LED)
def paroikos(k, frau=0):
    """Bauer mit Strohhut; aufgewertet Seidenweberin mit Schleier und Goldborten"""
    if frau: robe(k, T, GOLDT, .03, mitte=GOLDT, w=.146, guertel_=GOLDT); schulterkragen(k, GOLDT, .125, .44); stiefelbeine(k, CREME, LED); kopf(k, HAUT_OLIV, None, None, haare=False); haar(k, 'lang'); kopftuch(k, CREME, GOLDT, .2)
    else: zierrock(k, T, CREME, .13); guertel(k, LED2); tasche(k, 1); stiefelbeine(k, CREME, LED3); kopf(k, HAUT_BRAUN, None, 'voll', haare=False); haar(k, 'kurz'); hut(k, STROH, T, .15, hoch=.05)
    h = HAUT_OLIV if frau else HAUT_BRAUN; arme(k, 'haengt', None, None, c=T, auf=GOLDT if frau else CREME, haut=h, schiene=GOLD if frau else LED)
def klibanophor(k):
    """Klibanophor: Schimmel in goldener Schuppendecke, Lamellenpanzer, Federn am Helm, Streitkolben-Lanze"""
    pferd(k, 0xdad2c6, 0xa79a88); panzerdecke(k, M_BRONZE, M_GOLD); rossstirn(k, M_GOLD); brustgurt(k, PORPH, GOLD, T); sattel(k, PORPH); reitbeine(k, M_BRONZE, TINTE, M_GOLD)
    with sitz(k): hemdrock(k, T, GOLDT); lamellen(k, M_GOLD, PORPH); guertel(k, PORPH2); umhang(k, T, .36); kopf(k, HAUT_OLIV, None, 'voll', haare=False); byzhelm(k, M_GOLD, T, M_BRONZE)
    arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'lang', 1.15, .34, quaste=T), lambda k, H: tropfen(k, H, 'kreuz', T, GOLDT, CREME, (.1, .17), True), c=T, auf=GOLDT, haut=HAUT_OLIV, schiene=M_GOLD, beide=lambda k, s: schulter(k, s, M_GOLD, PORPH))
def trapezit(k, stufe=0):
    """Trapezit: leichter Grenzreiter im Kaftan; aufgewertet Kettenhemd und Spitzhelm"""
    haut = HAUT_OLIV; pferd(k, 0xa9683a if not stufe else 0xcdbfae, 0x2c1a12 if not stufe else 0x8b8078); decke(k, T, GOLDT, .19, 0 if not stufe else 4); brustgurt(k, LED2, GOLD); sattel(k, PORPH); reitbeine(k, PETROL if not stufe else CREME, LED2)
    with sitz(k):
        if stufe: hemdrock(k, T, GOLDT); kettenhemd(k, KETTE, .24, GOLD); umhang(k, T, .3)
        else: mantelkleid(k, CREME, T, .17, .135, PORPH, PORPH); umhang(k, T, .28)
        kopf(k, haut, None, 'schnurr' if not stufe else 'voll', haare=False); byzhelm(k, STAHL, CREME) if stufe else pelzmuetze(k, T, FELL_BRAUN, .19)
    arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'blatt', .98, .3), lambda k, H: rund_(k, H, .135, 'ringe' if not stufe else 'sonne', True), c=CREME if not stufe else T, auf=T if not stufe else GOLDT, haut=haut, schiene=LED)
def kurier(k):
    """Kaiserlicher Kurier: Kappe mit Feder, Posttaschen mit Siegel, Horn"""
    pferd(k, 0x7c4a2c, 0xe9dcc0); decke(k, PORPH, GOLDT, .16); satteltaschen(k, LED3, T); sattel(k, LED); reitbeine(k, CREME, 0x6a2f2a)
    with sitz(k): zierrock(k, CREME, PORPH, .2); umhang(k, T, .36); riemen(k, 1, LED); kopf(k, HAUT, None, None, haare=False); haar(k, 'kurz'); barett(k, T, CREME, GOLDT)
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, M_GOLD, s=1.25), None, c=CREME, auf=PORPH, schiene=LED)
def dragoner(k, koursor=0):
    """Büchsenreiter; Koursor-Dragoner trägt Kettenhemd und Spitzhelm"""
    pferd(k, 0x5a3c2e if koursor else 0xb9783f, 0x1f1410); decke(k, T, GOLDT, .2, 4); brustgurt(k, LED2, GOLD, PORPH); holster(k); sattel(k, PORPH); reitbeine(k, CREME, LED2, STAHL2 if koursor else None)
    with sitz(k):
        hemdrock(k, T, GOLDT); kettenhemd(k, KETTE, .25, GOLD) if koursor else lederpanzer(k, 0x8a5230); riemen(k, 1, LED2); schaerpe(k, PORPH, False); kopf(k, HAUT_OLIV, None, 'voll' if not koursor else 'schnurr', haare=False); byzhelm(k, STAHL, T if not koursor else CREME)
    arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner'), None, c=T, auf=GOLDT, haut=HAUT_OLIV, schiene=LED, beide=(lambda k, s: schulter(k, s, STAHL, GOLD)) if koursor else None)
def tagma(k):
    """Tagma-Kürassier: schwarzer Kürass mit Goldrand, Maske, Säbel"""
    pferd(k, 0x40312c, 0x1a1210); decke(k, PORPH, GOLDT, .24, 0, .1, -.25); brustgurt(k, GOLD, GOLD); rossstirn(k, STAHL); sattel(k, T); reitbeine(k, CREME, TINTE, STAHL)
    with sitz(k): hemd(k, T); schoss(k, T, .2, .135, .285, 8, .05, GOLDT); kuerass(k, 0x4a4f5e, GOLD); schaerpe(k, GOLDT); umhang(k, T, .32); kopf(k, HAUT, None, None, haare=False); byzhelm(k, STAHL, T, KETTE, GOLD, .25, CREME)
    arme_reiter(k, 'zuegel', lambda k, H: schwert(k, H, .5, 'saebel', parier=GOLD, an=.55), None, c=T, auf=GOLDT, schiene=STAHL, beide=lambda k, s: schulter(k, s, STAHL, GOLD))
def stratiot(k):
    """Stratioten-Musketier: hoher Hut, langer Rock mit Borten, Bajonett"""
    mantelkleid(k, T, GOLDT, .1, .146, PORPH, PORPH); [rohr(k, GOLDT, [(-.05, y, vorn_z(y) + .008, .005, .005), (.05, y, vorn_z(y) + .008, .005, .005)], 5, 1) for y in (.36, .41, .46)]; tasche(k, 1); scheide(k, .22, krumm=.04); stiefelbeine(k, CREME, LED2); kopf(k, HAUT_OLIV, None, 'schnurr', haare=False)
    with im_kopf(k): haube(k, PORPH, [(.084, .105), (.088, .11), (.084, .17), (.09, .235), (.08, .242), (0, .245)], .03); reifband(k, GOLDT, .114, .0885, .022); federn(k, [(CREME, .07, .16, .04, .13)])
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=T, auf=PORPH, haut=HAUT_OLIV, schiene=None)
def akrit(k):
    """Akrit: Grenzjäger mit Wolfsfell, Fellmütze, langer Büchse"""
    zierrock(k, PETROL, CREME, .13); fellweste(k, FELL_GRAU); guertel(k, LED2); patronengurt(k, 1, LED); pulverhorn(k); stiefelbeine(k, T, LED3, FELL_GRAU); kopf(k, HAUT_BRAUN, None, 'voll', haare=False); pelzmuetze(k, T, FELL_GRAU, .2, True); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HOLZ), None, c=T, auf=CREME, haut=HAUT_BRAUN, schiene=LED)
def molybdobolist(k):
    """Bleischütze: Kürass über Porphyrrock, Eisenkappe, schwere Lunte"""
    zierrock(k, PORPH, GOLDT, .12); kuerass(k, STAHL2, GOLD, False); schaerpe(k, T); pulverhorn(k); pluderhose(k, T, LED2, False); kopf(k, HAUT2, None, 'voll', haare=False); byzhelm(k, STAHL2, None, T, GOLD, .19); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ), None, c=PORPH, auf=T, haut=HAUT2, schiene=LED)
def keramion(k):
    """Keramion-Werfer: Lederschürze, Tonhandgranaten mit Rautenmuster am Gurt"""
    zierrock(k, T, CREME, .13); schuerze(k, LED, .08, .125, .235, .122); guertel(k, LED2); riemen(k, -1, LED2); [dreh(k, [0x6a8a7a, 0x8fb3a0, 0x6a8a7a], [(0, 0), (.03, .025), (.03, .045), (.01, .066)], 8, p=(s * .1, .2, .08)) for s in (1, -1)]; stiefelbeine(k, PETROL, LED2); kopf(k, HAUT_ROTBRAUN, None, None, haare=False); turban(k, PORPH, GOLDT, h=.6); arme(k, 'wurf', lambda k, H: topf(k, H, 0x6a8a7a, T), None, c=T, auf=CREME, haut=HAUT_ROTBRAUN, schiene=LED)
def sprenger(k):
    """Sprengmeister der Werften: bronzener Feuerkessel statt Fass"""
    zierrock(k, CREME, T, .14); schuerze(k, LED, .08, .125, .235, .122); guertel(k, LED2); riemen(k, 1, T, .036); stiefelbeine(k, T, LED2); kopf(k, HAUT_BRAUN, None, 'schnurr', haare=False); haar(k, 'glatze', band=T); arme(k, 'fass', None, None, c=CREME, auf=T, haut=HAUT_BRAUN, schiene=LED, hand=LED2); amphore(k, c=M_BRONZE, band=T)
def traeger(k):
    """Labarum in Spielerfarbe mit goldenem Doppeladler"""
    def spitze(k): kugel(k, M_GOLD, (0, .09, 0), (.032, .032, .032), 9); [rohr(k, M_GOLD, [(s * .03, .1, 0, .012, .006), (s * .09, .15, 0, .018, .005), (s * .13, .14, 0, .003, .003)], 6, 2) for s in (1, -1)]
    zierrock(k, PORPH, GOLDT); lamellen(k, M_GOLD, T); umhang(k, T, .36); stiefelbeine(k, CREME, 0x6a2f2a); kopf(k, HAUT_OLIV, None, None, haare=False); byzhelm(k, M_GOLD, CREME); arme(k, 'steht', lambda k, H: banner(k, H, 'quer', .46, .46, lambda k: z_adler2(k, .17), spitze, saum=GOLDT), lambda k, H: rund_(k, H, .12), c=PORPH, auf=GOLDT, haut=HAUT_OLIV, schiene=M_GOLD)
def arzt(k):
    """Arzt des Spitals: dunkle Tunika, heller Mantel, Kappe, Buch"""
    robe(k, CREME, T, .0, w=.15, guertel_=GOLDT, mitte=T); himation(k, PETROL); stiefelbeine(k, CREME, LED); heilertasche(k); kopf(k, HAUT_OLIV, 0x8d867c, 'voll', haare=False); haar(k, 'kurz', 0x8d867c)
    with im_kopf(k): haube(k, T, [(.083, .12), (.087, .126), (.08, .165), (.05, .182), (0, .186)], .02)
    arme(k, 'locker', lambda k, H: heilstab(k, H, art='krumm', z=GOLD), lambda k, H: buch(k, H, PORPH), c=CREME, auf=T, haut=HAUT_OLIV, schiene=None)
def exkubitor(k):
    """Exkubitor: weißer Langrock mit Goldpanzer, hoher Helm mit Pfauenfedern, Bajonett"""
    zierrock(k, T, GOLDT, .08); lamellen(k, M_GOLD, WEISS); guertel(k, PORPH); schaerpe(k, PORPH); umhang(k, T, .42); stiefelbeine(k, WEISS, 0x6a2f2a, M_GOLD); kopf(k, HAUT, 0xc98f4a, 'voll', haare=False); byzhelm(k, M_GOLD, T, M_GOLD, CREME, .26, WEISS)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=T, auf=GOLDT, schiene=M_GOLD, w=1.04, beide=lambda k, s: schulter(k, s, M_GOLD, WEISS))
def palastjaeger(k):
    """Palastjäger: dunkler Feldmantel mit Goldborte, flache Kappe, Repetierbüchse"""
    feldmantel(k, PETROL, .07, GOLD, T, PORPH); patronengurt(k, -1); stiefelbeine(k, CREME, LED2); kopf(k, HAUT2, None, 'schnurr', haare=False); haar(k, 'kurz'); kappi(k, T, 0x2a2427, .185, GOLDT); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ2), None, c=PETROL, auf=T, haut=HAUT2, schiene=None)
def kataphrakt(k):
    """Kataphrakt: Ross und Reiter ganz in Eisen und Gold, Gesichtsmaske, sehr lange Lanze"""
    pferd(k, 0x4b3a33, 0x1c1310); panzerdecke(k, STAHL2, STAHL); rossstirn(k, STAHL); decke(k, T, GOLDT, .12, 5, .06, -.16); sattel(k, PORPH); reitbeine(k, STAHL2, STAHL2, M_GOLD)
    with sitz(k): hemdrock(k, PORPH, GOLDT); lamellen(k, STAHL, T, 7); guertel(k, M_GOLD); umhang(k, T, .34); kopf(k, HAUT, None, None, haare=False); maske(k); byzhelm(k, STAHL, T, KETTE, GOLD, .26)
    arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'lang', 1.42, .42, r=.015, quaste=T), lambda k, H: tropfen(k, H, 'ring', T, GOLDT, CREME, (.11, .19), True), c=STAHL2, auf=M_GOLD, haut=HAUT, schiene=M_GOLD, beide=lambda k, s: schulter(k, s, STAHL, GOLD))
def skutatos(k):
    """Skutatos: größter Tropfenschild mit Doppeladler, Kettenhaube, lange Lanze"""
    zierrock(k, T, GOLDT, .1); kettenhemd(k, KETTE, .17, GOLD); guertel(k, LED2); stiefelbeine(k, PORPH2, LED2, STAHL); kopf(k, HAUT_BRAUN, None, 'voll', haare=False); byzhelm(k, M_BRONZE, T, KETTE, GOLD); arme(k, 'steht', lambda k, H: stange(k, H, 'breit', 1.3, .34, quaste=PORPH), lambda k, H: tropfen(k, H, 'glatt', g=(.17, .3), zeichen=adler_s(.14)), c=KETTE, auf=T, haut=HAUT_BRAUN, schiene=STAHL2, w=1.03, beide=lambda k, s: schulter(k, s, M_BRONZE, GOLDT))
def siphon(k):
    """Siphonträger: bronzener Kessel auf dem Rücken, Drachenkopf-Rohr mit Flamme, feuerfeste Lederhaube"""
    zierrock(k, PETROL, GOLDT, .12); lederpanzer(k, LED2, GOLDT); schulterkragen(k, T, .15, .41, 7, GOLDT); guertel(k, LED2); riemen(k, 1, LED3); riemen(k, -1, LED3); stiefelbeine(k, T, LED2, LED)
    dreh(k, [M_BRONZE, M_GOLD, M_BRONZE, M_BRONZE, M_GOLD, M_BRONZE], [(.06, -.02), (.085, .02), (.088, .05), (.088, .2), (.08, .23), (.03, .27), (.0, .275)], 12, p=(0, .28, -.19)); rohr(k, M_BRONZE, [(.0, .55, -.19, .014, .014), (.1, .58, -.15, .014, .014), (.17, .48, -.02, .014, .014), (.14, .38, .1, .014, .014)], 7, 3); kopf(k, HAUT2, None, None, haare=False); byzhelm(k, LED2, None, LED2, GOLDT, .2)
    def rohr_(k, H):
        r = lambda t, x=0, y=0: (H[0] + .01 + x, H[1] + .02 + y + .0 * t, H[2] + t)
        rohr(k, M_BRONZE, [(*r(-.1), .018, .018), (*r(.28), .02, .02), (*r(.3), .03, .03), (*r(.38), .034, .036), (*r(.46), .026, .024)], 10, 1, up=(0, 1, 0))
        with wichtig(k): [rohr(k, M_GOLD, [(*r(.34, s * .02, .03), .01, .01), (*r(.28, s * .045, .07), .003, .003)], 5, 1) for s in (1, -1)]; rohr(k, M_GOLD, [(*r(.42, 0, -.03), .018, .006), (*r(.49, 0, -.035), .01, .004)], 6, 1, up=(0, 1, 0)); kugel(k, GLUT, r(.51), (.024, .024, .05), 8, 'g'); kugel(k, 0xff7a2a, r(.58), (.016, .016, .045), 7, 'g')
    arme(k, 'gewehr', rohr_, None, c=PETROL, auf=T, haut=HAUT2, hand=LED2, schiene=M_BRONZE)
FIG = volk(u_spear_f26=kontarat, u_spear_f26_1=lambda k: kontarat(k, 1), u_f26=kataphrakt, u_sword_f26=spatharios, u_sword_f26_1=lambda k: spatharios(k, 1), u_archer_f26=toxot, u_archer_f26_1=lambda k: toxot(k, 1), u_xbow_v26=tzangra, u_worker_f26=paroikos, u_worker_f26_1=lambda k: paroikos(k, 1), u_knight_f26=klibanophor, u_rider_f26=trapezit, u_rider_f26_1=lambda k: trapezit(k, 1),
    u_scout_f26=kurier, u_drag_v26=lambda k: dragoner(k, 1), u_cuir_v26=tagma, u_musk_v26=stratiot, u_skirm_v26=akrit, u_gunner_f26=molybdobolist, u_gren_v26=keramion, u_keg_f26=sprenger, u_banner_f26=traeger, u_healer_f26=arzt, u_guard_v26=exkubitor, u_rep_f26=palastjaeger, u_sp26a_v26=skutatos, u_sp26b_v26=siphon)
FIG = {n: mager(f) for n, f in FIG.items()}
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(26, FIG)
