# Neuer Bildstil: Truppen der Babylonier (Volk 63) aus dem Baukasten stilkit.py: Fransengewänder mit Rosettenborten, hohe Mützen mit Nackenband, runde Bronzehelme mit Kugel, Turmschilde mit Lapisglasur und goldenem Drachen, Schilfschilde
#   Blender -b --factory-startup --python bannermark/blender/stilf_63.py [-- bild.png fern u_musk_v63 …]      danach: node bannermark/tools/pack.mjs st63 sh63
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilextra_altorient import _f, dicht
from stilb_63 import z_drache
from stilb_35 import z_stern
from stilf_35 import wichtig_, lockenbart, filzkappe, nackenhaar, fransenschal, rossschmuck
from stilkit import *
import stilkit as K
S.GOLD = M_GOLD; LA, LEIN_, GELB, ZIEG, BR, SCHW, HO = 0x233f8f, 0xf6efe0, 0xe8b544, 0xb8603c, 0x5a3a28, 0x2c201c, 0x8a5a36
K.FORMEN['turm'] = [(-1, -1), (1, -1), (1, .6), (.7, .86), (.3, .97), (0, 1), (-.3, .97), (-.7, .86), (-1, .6)][::-1]
H1, H2, H3 = HAUT_BRAUN, HAUT_OLIV, HAUT_ROTBRAUN
def rundhelm(k, c=M_BRONZE, band=T, kugel_=M_GOLD, feder=None, nacken=True):
    """Runder Helm mit breitem Stirnband, Rippen und Kugel; feder = Federkranz im Band"""
    with im_kopf(k):
        haube(k, c, [(.09, .1), (.094, .125), (.092, .16), (.074, .2), (.04, .225), (0, .232)], .05); reifband(k, band, .108, .0945, .03); kugel(k, kugel_, (0, .245, 0), .022, 8); nacken and nackenschutz(k, c if c != M_GOLD else T, .08, .9, weit=.022)
        wichtig_(k, lambda: [_punkt(k, a, .124, .099, WEISS) for a in (-.9, -.3, .3, .9)])
    if feder: 
        with wichtig(k), im_kopf(k): [rohr(k, feder if i % 2 else LEIN_, [(math.sin(a) * .088, .13, math.cos(a) * .09, .012, .006), (math.sin(a) * .1, .2, math.cos(a) * .1, .022, .008), (math.sin(a) * .115, .25, math.cos(a) * .112, .006, .004)], 5, 1, mt(feder if i % 2 else LEIN_), up=(math.cos(a), 0, -math.sin(a))) for i, a in enumerate((-1.2, -.72, -.24, .24, .72, 1.2))]
def _punkt(k, a, y, r, c): kugel(k, c, (math.sin(a) * r, y, math.cos(a) * r * 1.03), .012, 5)
def hochmuetze(k, c=T, band=GELB, h=.3, neig=-.03):
    """Hohe babylonische Mütze: nach hinten geneigter Kegel, Rosettenband, langes Nackenband"""
    with im_kopf(k): haube(k, c, [(.091, .112), (.093, .135), (.078, .19), (.05, .25), (.024, h), (0, h + .012)], .05, defo=lambda a, r, y: (r, y) ); reifband(k, band, .112, .0935, .028); wichtig_(k, lambda: [_punkt(k, a, .126, .099, WEISS) for a in (-.8, 0, .8)]); rohr(k, band, [(0, .13, -.088, .022, .006), (.01, .03, -.125, .024, .006), (.016, -.1, -.14, .026, .006)], 5, 1, mt(band), up=(1, 0, 0))
def borte(k, c=LA, y=.395, d=.03):
    """Rosettenborte quer über die Brust"""
    with wichtig(k): z = vorn_z(y) + d; platte(k, c, [(-.07, -.02), (.07, -.02), (.07, .02), (-.07, .02)], .01, (0, y, z), (-.06, 0, 0), m=mt(c)); [kugel(k, M_GOLD, (x, y, z + .012), .011, 5) for x in (-.045, 0, .045)]
def saumband(k, c=GELB, y=.12, w=.142): rohr(k, c, [(0, y + .012, 0, w, w * .86), (0, y - .014, 0, w * 1.03, w * .89)], q(22, 10), 1, mt(c))
def turmschild(k, H, h=.25, w=.15, c=LA, feld=T, z=z_drache, reiter=False):
    """Turmschild mit Lapisglasur: gelber Rand, Feld in Spielerfarbe mit goldenem Drachen"""
    def zeichen(k): _f(k, [(-w * .74, -h * .62), (w * .74, -h * .62), (w * .74, h * .46), (w * .4, h * .7), (-w * .4, h * .7), (-w * .74, h * .46)], feld, .016, mt(feld)); dicht(z, .02)(k, w * .72, M_GOLD); [_f(k, [(x * w * .84 + .012 * math.cos(a), y * h + .012 * math.sin(a)) for a in [-i / 5 * TAU for i in range(5)]], WEISS, .02) for x in (-1, 1) for y in (-.45, -.1, .25)] if FEIN[0] else None
    schild(k, (-.05, H[1] - .03, H[2] + .06) if not reiter else (-.1, H[1], H[2]), 'turm', (w, h), -.36 if not reiter else -1.05, 0, c, M_GOLD, .02, None, zeichen, biegung=.03, rb=.03)
def schilfschild(k, H, g=(.13, .2), reiter=False): flechtschild(k, (-.045, H[1], H[2] + .05) if not reiter else (-.1, H[1], H[2]), g, -.4 if not reiter else -1.05, STROH, T)
def rund63(k, H, r=.14, c=T, rand=M_BRONZE, reiter=True, z=z_stern): schild(k, (-.1, H[1], H[2]) if reiter else (-.045, H[1], H[2] + .05), 'rund', (r, r), -1.05 if reiter else -.4, -.05, c, rand, .035, None, lambda k: dicht(z, .03)(k, r * .66, M_GOLD))
# ---------- Fußvolk ----------
def ischtarspeer(k, stufe=0):
    """Speerträger vom Ischtar-Tor: gelbes Gewand, Schilfschild; aufgewertet Schuppen und Lapisschild"""
    if stufe: hemdrock(k, T, M_GOLD); schuppen(k, M_BRONZE, tint(M_BRONZE, .78)); saumband(k, GELB); guertel(k, M_GOLD)
    else: hemdrock(k, GELB, LEIN_); borte(k, T); guertel(k, T); schaerpe(k, T, False)
    sandalen(k, H1, LED2 if not stufe else M_BRONZE); kopf(k, H1, None, 'voll' if not stufe else None, haare=False); stufe and lockenbart(k, SCHW, .1, .054); rundhelm(k, M_BRONZE, T) if stufe else hochmuetze(k, T, LEIN_, .25)
    arme(k, 'steht', lambda k, H: stange(k, H, 'blatt', 1.05, .3, c=STAHL2 if stufe else M_BRONZE, holz=HO), lambda k, H: turmschild(k, H) if stufe else schilfschild(k, H, (.14, .21)), c=T if stufe else GELB, auf=M_GOLD if stufe else LEIN_, haut=H1, schiene=M_BRONZE)
def kisch(k, stufe=0):
    """Dolchkämpfer aus Kisch: bloße Brust, Fransenrock, kurze Klinge; aufgewertet Lamellenpanzer und Langdolch"""
    if stufe: hemdrock(k, LEIN_, T); lamellen(k, M_BRONZE, T, 6, schurz=False); saumband(k, T); guertel(k, LED2)
    else: nackt(k, H3); wickelrock(k, LEIN_, T, .1, .13); saumband(k, GELB, .15, .134); schaerpe(k, T); riemen(k, 1, LED2, .036)
    barfuss(k, H3, schuh=LED2); kopf(k, H3, None, 'schnurr' if not stufe else None, haare=False); stufe and lockenbart(k, BR, .1, .054); nackenhaar(k, SCHW, T) if not stufe else rundhelm(k, STAHL, T, M_GOLD, T, False)
    arme(k, 'steht', lambda k, H: schwert(k, H, .3 if not stufe else .38, 'blatt', M_BRONZE if not stufe else STAHL, M_GOLD), lambda k, H: rund63(k, H, .135, GELB if not stufe else T, T if not stufe else M_GOLD, False), c=H3 if not stufe else LEIN_, haut=H3, schiene=LED if not stufe else M_BRONZE)
def ur(k, stufe=0):
    """Bogner aus Ur: kurzes Leinenhemd, Kopfband; aufgewertet Schuppenkragen, hohe Mütze und Köcher"""
    hemdrock(k, LEIN_ if not stufe else ZIEG, T if not stufe else M_GOLD); stufe and schulterkragen(k, M_BRONZE, .155, .41, 9, T); schaerpe(k, T); riemen(k, 1, LED2, .034); koecher(k); barfuss(k, H1, schuh=LED2 if stufe else None); kopf(k, H1, None, None if not stufe else 'voll', haare=False); nackenhaar(k, SCHW, T) if not stufe else hochmuetze(k, T, GELB, .27); saumband(k, T, .135, .136)
    arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .34 if not stufe else .37, HO if not stufe else LA, M_GOLD), c=LEIN_ if not stufe else ZIEG, auf=T, haut=H1, schiene=LED if not stufe else M_BRONZE)
def mauerbogner(k):
    """Mauerbogner: langes Gewand mit Lapisborte, Rundhelm, kräftiger Bogen"""
    robe(k, T, GELB, .08, w=.142, guertel_=LA); schuppen(k, M_BRONZE, tint(M_BRONZE, .78), .29, .49, 4); saumband(k, LA, .135, .146); koecher(k); sandalen(k, H2, LED2); kopf(k, H2, None, None, haare=False); lockenbart(k, BR, .11, .054); rundhelm(k, M_BRONZE, LA, M_GOLD)
    with im_kopf(k): reifband(k, T, .1, .0955, .012)
    arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .4, ZIEG, M_GOLD), c=T, auf=GELB, haut=H2, schiene=M_BRONZE)
def gaertner(k, stufe=0):
    """Gärtner der Terrassen mit Schilfhut; aufgewertet eine Frau im gestuften Zottenrock mit Goldreif"""
    if stufe: robe(k, LEIN_, T, .0, w=.145, guertel_=LA); [rohr(k, c, [(0, y, 0, .126 + .008 * i, .108 + .008 * i), (0, y - .07, 0, .142 + .008 * i, .122 + .008 * i)], q(20, 9), 1, mt(c), (.8, 1.1), fold=lambda a, h: 1 + .05 * a * math.cos(h * 11)) for i, (y, c) in enumerate(((.27, T), (.205, LEIN_), (.14, GELB)))]; perlenkragen(k, (M_GOLD, LA, M_GOLD, ZIEG)); barfuss(k, H2, reif=M_GOLD); kopf(k, H2, None, None, haare=False); haar(k, 'lang', SCHW, band=M_GOLD)
    else: hemdrock(k, 0xdcbf8c, T); guertel(k, ZIEG); tasche(k, 1); schaerpe(k, T, False); barfuss(k, H3); kopf(k, H3, None, 'voll', haare=False); kegelhut(k, STROH, .16, .11, None, T)
    arme(k, 'haengt', None, None, c=LEIN_ if stufe else 0xdcbf8c, auf=T, haut=H2 if stufe else H3)
def koenigswache(k):
    """Königswache mit Turmschild: goldener Helm mit Federkranz, Fransenmantel, riesiger Lapisschild"""
    robe(k, T, M_GOLD, .07, w=.145, guertel_=LA); schuppen(k, M_GOLD, tint(M_GOLD, .78), .28, .5, 5); saumband(k, LEIN_, .13, .147); umhang(k, LA, .34); sandalen(k, H1, M_GOLD); kopf(k, H1, None, None, haare=False); lockenbart(k, SCHW, .13, .055); rundhelm(k, M_GOLD, T, M_GOLD, T)
    arme(k, 'steht', lambda k, H: stange(k, H, 'breit', 1.1, .32, c=M_GOLD, holz=HO, quaste=T), lambda k, H: turmschild(k, H, .3, .165), c=T, auf=M_GOLD, haut=H1, schiene=M_GOLD, beide=lambda k, s: schulterband(k, s, M_GOLD))
def ziegelmeister(k):
    """Ziegelmeister: Lederschürze voller Lehm, Kopftuch, schwerer Hammer, Ziegeltrage auf dem Rücken"""
    hemdrock(k, ZIEG, T); schuerze(k, LED3, .085, .16, .29, .132); riemen(k, 1, T, .044, o=.02); guertel(k, LED2); beine(k, H3, LED2); kopf(k, H3, None, 'voll', haare=False); kopftuch(k, T, LEIN_, .1)
    wichtig_(k, lambda: [rohr(k, c, [(-.07, y, -.185, .03, .036), (.07, y, -.185, .03, .036)], 4, 1) for y, c in ((.3, ZIEG), (.365, LA), (.43, ZIEG), (.495, GELB))]); [strang(k, HO, [(s * .085, .25, -.15), (s * .085, .56, -.16)], .014, 5) for s in (1, -1)]
    arme(k, 'steht', lambda k, H: keule(k, H, .5, 'hammer', c=0x6f7888, stiel=HO, tief=.18), None, c=H3, haut=H3, hand=LED, schiene=LED2, w=1.06, beide=lambda k, s: schulter(k, s, LED, T))
def sterndeuter(k):
    """Sterndeuter: Lapismantel mit goldenen Sternen, hohe Mütze mit Stern, Tontafel und Visierstab"""
    robe(k, LA, M_GOLD, .0, w=.155, guertel_=T, mitte=T); schulterkragen(k, T, .155, .4, 9, M_GOLD); wichtig_(k, lambda: [kugel(k, M_GOLD, (math.sin(a) * .15, y, math.cos(a) * .132), .014, 5) for a, y in ((-.75, .2), (.8, .22), (-.55, .1), (.62, .1), (1.5, .16), (-1.5, .16))]); barfuss(k, H2, schuh=LED2); kopf(k, H2, None, None, haare=False); lockenbart(k, 0xcfc8be, .15, .05); hochmuetze(k, LA, M_GOLD, .34)
    def tafel(k, H): platte(k, 0xcf9a6a, [(-.06, -.045), (.06, -.045), (.06, .045), (-.06, .045)], .02, (H[0], H[1] + .04, H[2] + .04), (-.9, 0, 0)); wichtig_(k, lambda: [platte(k, 0x8a5a3c, [(-.045, -.004), (.045, -.004), (.045, .004), (-.045, .004)], .004, (H[0], H[1] + .052 + y * .6, H[2] + .052 + y * -.75), (-.9, 0, 0)) for y in (-.03, -.01, .01, .03)])
    def stab(k, H): x, y, z = H; rohr(k, HO, [(x, y - .24, z - .02, .012, .012), (x, y + .36, z + .04, .012, .012)], 7, 1); wichtig_(k, lambda: (dreh(k, M_GOLD, [(.05, -.006), (.064, 0), (.05, .006)], 12, mt(M_GOLD), (x, y + .42, z + .045), (PI / 2, 0, 0)), [k.beam(M_GOLD, (x, y + .42, z + .045), (x + math.sin(a) * .09, y + .42 + math.cos(a) * .09, z + .045), .016, .012, 0, mt(M_GOLD)) for a in [i / 8 * TAU for i in range(8)]]))
    arme(k, 'locker', stab, tafel, c=LA, auf=M_GOLD, haut=H2)
# ---------- Reiter ----------
def meldereiter(k, stufe=0):
    """Meldereiter Nebukadnezars: Spieß und Schilfschild; aufgewertet Schuppen, Rundhelm, Ross mit Federkrone"""
    pferd(k, 0xc08a58 if not stufe else 0x6a4030, 0x3a2418); decke(k, T if not stufe else GELB, GELB if not stufe else T, .2, 6); brustgurt(k, LED2, M_GOLD, T if stufe else None); stufe and rossschmuck(k); reitbeine(k, LEIN_ if not stufe else H1, LED)
    with sitz(k): hemdrock(k, LEIN_ if not stufe else T, T if not stufe else M_GOLD); (schuppen(k, M_BRONZE, tint(M_BRONZE, .78)) if stufe else (borte(k, T), schaerpe(k, T))); guertel(k, LED2); kopf(k, H1, None, 'voll' if not stufe else None, haare=False); stufe and lockenbart(k, SCHW, .1, .054); hochmuetze(k, T, GELB, .24) if not stufe else rundhelm(k, M_BRONZE, T)
    arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'blatt', 1.02, .3, c=STAHL2, holz=HO), lambda k, H: schilfschild(k, H, (.11, .16), True) if not stufe else rund63(k, H, .135, LA, M_GOLD), c=LEIN_ if not stufe else T, auf=T if not stufe else M_GOLD, haut=H1, schiene=M_BRONZE)
def borsippa(k):
    """Reiter von Borsippa: schwere Lanze, goldener Federhelm, Schabracke mit Lapisborte"""
    pferd(k, 0x2f2624, 0x141010); schabracke(k, T, M_GOLD); FEIN[0] and (brustgurt(k, LA, M_GOLD, GELB), rossstirn(k, M_GOLD)); rossschmuck(k, GELB); reitbeine(k, LEIN_, LED2)
    with sitz(k): hemdrock(k, LA, M_GOLD); schuppen(k, M_GOLD, tint(M_GOLD, .78), .28, .5, q(5, 4)); guertel(k, T); umhang(k, T, .32); kopf(k, H2, None, None, haare=False); lockenbart(k, SCHW, .11, .054); rundhelm(k, M_GOLD, LA, M_GOLD, T if FEIN[0] else None)
    arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'breit', 1.16, .34, c=STAHL, holz=HO, quaste=T if FEIN[0] else None), lambda k, H: rund63(k, H, .14, T, M_GOLD, True, z_drache), c=LA, auf=M_GOLD, haut=H2, schiene=M_GOLD)
def spaeher63(k):
    """Späher: helles Hemd, flatternder Umhang, Strohhut im Nacken, Horn"""
    pferd(k, 0xe4d6c0, 0x8a7260); decke(k, GELB, T, .17); satteltaschen(k, LED3, LEIN_); reitbeine(k, H3, LED)
    with sitz(k): hemdrock(k, LEIN_, T); umhang(k, T, .3); schaerpe(k, GELB, False); riemen(k, 1, LED2, .034); kopf(k, H3, None, None, haare=False); nackenhaar(k, SCHW, T)
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, 0xcdb48c, M_GOLD, 1.25), None, c=LEIN_, auf=T, haut=H3)
def euphratfeuer(k):
    """Feuerreiter vom Euphrat: Kaftan in Spielerfarbe, Turban, kurze Büchse"""
    pferd(k, 0x8a5434, 0x2a1a12); decke(k, LA, GELB, .19, 5); holster(k); reitbeine(k, 0xe0cba0, LED2)
    with sitz(k): mantelkleid(k, T, GELB, .1, .142, weste=LEIN_, guertel_=ZIEG); patronengurt(k, 1, LED); kopf(k, H1, None, 'schnurr', haare=False); turban(k, LEIN_, T, T)
    arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner', HO), None, c=T, auf=GELB, haut=H1)
def bronzereiter(k):
    """Reiter mit Bronzeschuppen: Ross und Mann in goldbraunen Schuppen, Lapisschild, Streitkolben"""
    pferd(k, 0x5a3a2a, 0x1e1410); panzerdecke(k, M_BRONZE, T); rossstirn(k, M_BRONZE); rossschmuck(k, LA); reitbeine(k, M_BRONZE, LED2)
    with sitz(k): hemdrock(k, T, GELB); schuppen(k, M_BRONZE, tint(M_BRONZE, .78), .25, .5, q(6, 5)); guertel(k, LA); kopf(k, H1, None, None, haare=False); lockenbart(k, SCHW, .11, .054); rundhelm(k, M_BRONZE, T, M_GOLD)
    arme_reiter(k, 'reiter', lambda k, H: keule(k, H, .42, 'kolben', c=M_GOLD, stiel=HO), lambda k, H: rund63(k, H, .135, LA, M_BRONZE, True, z_drache), c=T, auf=GELB, haut=H1, schiene=M_BRONZE, beide=lambda k, s: schulter(k, s, M_BRONZE, M_GOLD))
# ---------- Schützen und Sonderleute ----------
def prozession(k):
    """Büchsenmann der Prozessionsstraße: weißer Rock, Lapisborten, Federhelm, Bajonett"""
    hemdrock(k, LEIN_, LA); borte(k, LA, .4); schaerpe(k, T); saumband(k, T, .135, .136); tasche(k, 1); guertel(k, LED2); beine(k, T, LED2); kopf(k, H1, None, 'voll', haare=False); rundhelm(k, M_BRONZE, T, M_GOLD, T, False)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HO, bajonett=True), None, c=T, auf=LA, haut=H1)
def schilflaeufer(k):
    """Schilfläufer aus den Marschen: Schilfumhang, Kopftuch, nackte Beine, lange Büchse"""
    nackt(k, H3); wickelrock(k, 0x8fa04e, T, .13, .13); wichtig_(k, lambda: rohr(k, STROH, [(0, .52, -.005, .085, .07), (0, .46, -.005, .15, .125), (0, .36, -.01, .175, .15)], q(22, 12), 2, 'v', (.72, 1.1), fold=lambda a, h: 1 + .08 * a * math.cos(h * 13))); schaerpe(k, T); pulverhorn(k); barfuss(k, H3, reif=STROH); kopf(k, H3, None, None, haare=False); kopftuch(k, T, LEIN_, .14)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HO), None, c=H3, haut=H3, schiene=STROH)
def asphalt(k):
    """Asphaltwerfer: teerfleckige Schürze, gewickeltes Kopftuch, brennender Krug"""
    hemdrock(k, 0xcaa878, T); schuerze(k, BR, .084, .15, .3, .128); riemen(k, 1, T, .046); guertel(k, LED2); beine(k, ZIEG, LED2); kopf(k, H2, None, 'schnurr', haare=False); turban(k, T, GELB, h=.8)
    arme(k, 'wurf', lambda k, H: topf(k, H, 0x4a4048, GELB, .054), None, c=0xcaa878, auf=T, haut=H2, hand=LED)
def kupferrohr(k):
    """Schütze mit Kupferrohr: Steppwams in Spielerfarbe, Rundhelm, Handrohr"""
    steppwams(k, T, LA, .15); schulterkragen(k, GELB, .15, .42, 0, LA); tasche(k, 1); pulverhorn(k); guertel(k, LED2); beine(k, LEIN_, LED2); kopf(k, H1, None, None, haare=False); lockenbart(k, BR, .09, .054); rundhelm(k, M_KUPFER, LA, M_GOLD, None, False)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HO, M_KUPFER, M_KUPFER), None, c=T, auf=GELB, haut=H1, schiene=LED2)
def teerfass(k):
    """Sprengmeister: Lastenträger mit Stirnband und Schulterpolster"""
    nackt(k, H1); wickelrock(k, GELB, T, .12, .13); riemen(k, 1, T, .042); guertel(k, LED2); barfuss(k, H1, schuh=LED2); kopf(k, H1, None, None, haare=False); haar(k, 'kurz', SCHW, band=T)
    arme(k, 'fass', None, None, c=H1, haut=H1, schiene=LED, beide=lambda k, s: schulterband(k, s, LED3, LED2)); pulverfass(k, c=0x9a5a34)
def drachenbanner(k):
    """Bannerträger: goldener Drache auf dem Tuch, Lapismantel, hohe Mütze"""
    hemdrock(k, T, M_GOLD); schuppen(k, M_GOLD, tint(M_GOLD, .78)); guertel(k, LA); saumband(k, LA, .135, .137); umhang(k, LA, .34); sandalen(k, H2, M_GOLD); kopf(k, H2, None, None, haare=False); lockenbart(k, SCHW, .12, .054); hochmuetze(k, T, M_GOLD, .3)
    arme(k, 'steht', lambda k, H: banner(k, H, 'gerade', .38, .48, lambda k: dicht(z_drache)(k, .125, M_GOLD)), None, c=T, auf=M_GOLD, haut=H2, schiene=M_GOLD)
def heilerin(k):
    """Heilerin des Hauses Gula: weißes Stufenkleid, Schleierband, Kräuter"""
    robe(k, LEIN_, T, .0, w=.148, guertel_=LA, mitte=T); fransenschal(k, T); heilertasche(k); barfuss(k, H1, reif=M_GOLD); kopf(k, H1, None, None, haare=False); haar(k, 'lang', BR, band=T)
    arme(k, 'locker', lambda k, H: heilstab(k, H, art='licht', holz=HO), korb, c=LEIN_, auf=LA, haut=H1, schiene=M_GOLD)
def torwache(k):
    """Torwache von Babylon: Lapisrock, goldene Schuppen, Federhelm, Büchse mit Bajonett"""
    robe(k, LA, M_GOLD, .08, w=.142, guertel_=T, mitte=T); schuppen(k, M_GOLD, tint(M_GOLD, .78), .28, .5, 5); umhang(k, T, .36); schaerpe(k, T); sandalen(k, H1, M_GOLD); kopf(k, H1, None, None, haare=False); lockenbart(k, SCHW, .12, .054); rundhelm(k, M_GOLD, T, M_GOLD, T)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HO, M_GOLD, bajonett=True), None, c=LA, auf=M_GOLD, haut=H1, schiene=M_GOLD, beide=lambda k, s: schulter(k, s, M_GOLD, T))
def etemenanki(k):
    """Schütze des Etemenanki: Waffenrock, hohe Mütze, Repetierbüchse"""
    uniformrock(k, T, GELB, M_GOLD, None, weste=LEIN_, kragen=LA, l=.1); patronengurt(k, 1); patronengurt(k, -1); guertel(k, LED2); beine(k, 0xe0cba0, LED2); kopf(k, H2, None, 'schnurr', haare=False); hochmuetze(k, LEIN_, T, .25)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HO), None, c=T, auf=GELB, haut=H2)
_1 = lambda f: lambda k: f(k, 1)
FIG = volk(u_spear_f63=ischtarspeer, u_spear_f63_1=_1(ischtarspeer), u_sword_f63=kisch, u_sword_f63_1=_1(kisch), u_archer_f63=ur, u_archer_f63_1=_1(ur), u_xbow_v63=mauerbogner, u_f63=koenigswache, u_worker_f63=gaertner, u_worker_f63_1=_1(gaertner), u_rider_f63=meldereiter, u_rider_f63_1=_1(meldereiter), u_knight_f63=borsippa, u_scout_f63=spaeher63, u_drag_f63=euphratfeuer, u_cuir_v63=bronzereiter, u_musk_v63=prozession, u_skirm_v63=schilflaeufer, u_gren_v63=asphalt, u_gunner_f63=kupferrohr, u_keg_f63=teerfass, u_banner_f63=drachenbanner, u_healer_f63=heilerin, u_guard_v63=torwache, u_rep_f63=etemenanki, u_sp63a_v63=ziegelmeister, u_sp63b_v63=sterndeuter)
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(63, FIG)
