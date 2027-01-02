# Neuer Bildstil: Truppen der Sturmküste (Volk 7, erfunden) aus dem Baukasten stilkit.py: Ölzeug und Südwester, Strickpullover, Ringelhemden, Fischbeinpanzer, Walknochen, Messing
#   Blender -b --factory-startup --python bannermark/blender/stilf_7.py [-- bild.png fern u_musk_v7 …]      danach: node bannermark/tools/pack.mjs st7 sh7
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilextra_seefahrer import wappenschild_, seemuetze, streifenhemd, feder_, reif_, kreis, zwei, balkenf, haube_ as haube
from stilextra_antike import mager
S.GOLD = M_GOLD; OEL, OEL2, WOLLE, WOLLE2, LEINEN, TEER, SCHIEF, ROTK, BEIN, SEIL, GRUEN = 0xe9b93c, 0xc98f2c, 0xe9dfc6, 0x8b7a5e, 0xf4ecd8, 0x3a3230, 0x46535a, 0xb5402f, 0xefe7d2, 0xcbb07c, 0x4f6a5c; BLANK, GRAUBART = 0xa9b4c3, 0xd8d2c6
def zank(k, r, c=LEINEN, z=.006):
    """Anker als Zeichen"""
    O = [(math.sin(a) * .78, -.1 - math.cos(a) * .72) for a in [-1.2 + 2.4 * i / 4 for i in range(5)]]; L = [balkenf((0, -.8), (0, .5), .25), balkenf((-.52, .36), (.52, .36), .21), kreis(.25, 8, 0, .72)] + [balkenf(a, b, .26) for a, b in zip(O, O[1:])] + [[(e * 1.0, -.3), (e * .48, -.22), (e * .8, .18)][::e] for e in (1, -1)]
    with wichtig(k): [faces(k, [(x * r, y * r, z + i * .0012) for x, y in P], [tuple(range(len(P)))[::1 if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(P, P[1:] + P[:1])) > 0 else -1]], [rgb(c)], mt(c)) for i, P in enumerate(L)]
def suedwester(k, c=OEL, band=None):
    """Südwester: Krempe hinten lang und tief"""
    haube(k, [tint(c, .86), c, c, tint(c, 1.08), c], [(.142, .104), (.1, .122), (.099, .142), (.085, .172), (.045, .197), (0, .205)], .0, .0, defo=lambda h, R, y: (R * (1 + .32 * max(0, -math.cos(h))) if y < .11 else R, y - (.055 * max(0, -math.cos(h)) if y < .11 else 0))); band is not None and reif_(k, band, .12, .1, .016)
def teerhut(k, c=TEER, band=T, feder=None):
    """Flacher geteerter Matrosenhut mit langem Band"""
    hut(k, c, band, .14, hoch=.1)
    with im_kopf(k): [rohr(k, band, [(e * .012, .13, -.1, .014, .004), (e * .03, .06, -.15, .016, .004), (e * .04, -.02, -.155, .017, .003)], 6, 1, mt(band)) for e in (1, -1)]
    feder is not None and feder_(k, feder, .17, .6)
def tuch_(k, c=T, ohr=True):
    """Kopftuch mit Knoten im Nacken, Ohrring"""
    haube(k, c, [(.093, .102), (.097, .13), (.08, .17), (0, .187)], .05, .14)
    with im_kopf(k): [rohr(k, c, [(0, .11, -.09, .02, .016), (e * .03, .05, -.13, .026, .01), (e * .045, -.01, -.14, .006, .004)], 7, 1, mt(c)) for e in (1, -1)]; ohr and kugel(k, M_GOLD, (.084, .062, .012), (.012, .014, .007), 7)
def pulli(k, c=WOLLE, c2=None, rock=True):
    """Dicker Strickpullover mit Rippen und Rollkragen"""
    rumpf(k, c, kragen=None, offen=False, rock=False, guertel=None); hemd(k, c, 1.09, 1.1, unten=.2, hals=False, fold=lambda t, h: 1 + .028 * math.cos(h * 15)); reif(k, tint(c, .84), .195, .225, 1.1, 1.12); halstuch(k, tint(c, .93)); c2 is not None and [reif(k, c2, y, y + .018, 1.12, 1.13, m=mt(c2)) for y in (.4, .44)]
def oelmantel(k, c=OEL, kr=T, l=.1): feldmantel(k, c, l, M_GOLD, kr, None); guertel(k, LED2, M_GOLD)
def fischbein(k, c=BEIN, schnur=T, n=5): lamellen(k, c, schnur, n, .262, .5, False)
def seilrolle(k, s=1, c=SEIL):
    """Taurolle quer über der Schulter"""
    [riemen(k, s, c if i == 0 else tint(c, .85), .02, o=.014 + .01 * i) for i in range(2)]
def hose(k, c=SCHIEF, st=LED2): pluderhose(k, c, st, False, .82)
def scheib(k, H, r=.14, c=T, rand=M_GOLD): wappenschild_(k, H, lambda k, r_, z: zank(k, r_ * .95, LEINEN, z), 'rund', (r, r), c, rand)
def haken(k, H, L=1.2):
    """Bootshaken: Spitze und zurückgebogener Haken"""
    stange(k, H, 'nadel', L, .36, r=.014, band=T)
    with wichtig(k): x, y, z = H; b = Vector((x, y + L * .64 - .02, z + .05 * 0)); 
def enterhaken(k, H, L=1.24): stange(k, H, 'widerhaken', L, .36, r=.014, band=T, s=1.15)
def saebel(k, H, L=.4, z=M_GOLD): schwert(k, H, L, 'saebel', BLANK, z, dick=.016)
# ---------- Fußvolk ----------
def hakentraeger(k, stufe=0):
    """Bootshakenträger: Ringelhemd, Südwester; aufgewertet Fischbeinpanzer und Ölmantel mit Partisane"""
    if stufe: oelmantel(k); fischbein(k); hose(k, TEER); kopf(k, HAUT_BRAUN, None, 'voll', haare=False); suedwester(k, OEL2, T)
    else: streifenhemd(k); schaerpe(k, ROTK); hose(k); kopf(k, HAUT, None, 'schnurr', haare=False); suedwester(k)
    arme(k, 'steht', (lambda k, H: stange(k, H, 'partisane', 1.34, .36, r=.014, band=T, quaste=ROTK)) if stufe else enterhaken, (lambda k, H: scheib(k, H, .15)) if not stufe else (lambda k, H: wappenschild_(k, H, lambda k, r, z: zank(k, r * .9, LEINEN, z), 'eck', (.13, .18), T, BEIN)), c=OEL if stufe else LEINEN, auf=T, haut=HAUT_BRAUN if stufe else HAUT, schiene=LED)
def entermesser(k, stufe=0):
    """Entermesserkämpfer: offene Weste, Kopftuch; aufgewertet Kürass, langer Rock, zwei Klingen"""
    if stufe: uniformrock(k, SCHIEF, T, M_GOLD, None, schoesse=True, weste=LEINEN); kuerass(k, 0x8f9aab, M_BRONZE, False); schaerpe(k, ROTK); stiefelbeine(k, LEINEN, LED2, LED3); kopf(k, HAUT_DUNKEL, None, 'voll', haare=False); tuch_(k, ROTK); arme(k, 'steht', lambda k, H: saebel(k, H, .46), lambda k, H: schwert(k, H, .3, 'dolch', BLANK, M_GOLD), c=SCHIEF, auf=T, haut=HAUT_DUNKEL, schiene=None, beide=lambda k, s: epaulette(k, s, M_GOLD))
    else: nackt(k, HAUT_OLIV); hemd(k, LED, 1.09, 1.1, unten=.27, hals=False) if 0 else None; schaerpe(k, T); riemen(k, 1, LED2); fischbeinweste(k); hose(k, ROTK, LED2); kopf(k, HAUT_OLIV, None, 'schnurr', haare=False); tuch_(k, T); arme(k, 'steht', saebel, lambda k, H: scheib(k, H, .135), c=HAUT_OLIV, haut=HAUT_OLIV, schiene=LED)
def fischbeinweste(k):
    """Ärmellose Weste mit Rippen aus Fischbein auf der Brust"""
    hemd(k, LED2, 1.07, 1.06, unten=.27, hals=False); [rohr(k, BEIN, [(s * .02, y, vorn_z(y) + .016, .009, .008), (s * .07, y - .008, vorn_z(y) - .006, .009, .008), (s * .115, y - .004, .035, .006, .006)], 6, 2) for s in (1, -1) for y in (.33, .37, .41, .45)]; rohr(k, BEIN, [(0, .315, vorn_z(.315) + .018, .009, .009), (0, .465, vorn_z(.465) + .018, .009, .009)], 6, 1)
def bogner(k, stufe=0):
    """Küstenbogner: Strickpullover und Mütze; aufgewertet Ölumhang und Südwester"""
    haut = HAUT2 if not stufe else HAUT
    if stufe: hemdrock(k, T, LEINEN); guertel(k, LED2); umhang(k, OEL, .36); schulterkragen(k, OEL2, .15, .42)
    else: pulli(k, WOLLE, T); guertel(k, LED2)
    koecher(k); hose(k, GRUEN if not stufe else TEER); kopf(k, haut, None, None if not stufe else 'voll', haare=False); (suedwester(k, OEL, None) if stufe else (haar(k, 'kurz'), seemuetze(k, ROTK, LEINEN, LEINEN))); arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .32, TEER, BEIN), c=WOLLE if not stufe else T, auf=T if not stufe else LEINEN, haut=haut, schiene=LED)
def walarmbrust(k):
    """Harpunen-Armbruster: geteerte Schürze, grauer Bart, Seilrolle"""
    pulli(k, SCHIEF); schuerze(k, 0x6a4526, .085, .15, .25, .125); guertel(k, LED); seilrolle(k); koecher(k, 0, 5); hose(k, TEER); kopf(k, HAUT, None, 'voll', haare=False); suedwester(k, 0x6a5a40, T); arme(k, 'armbrust', armbrust, None, c=SCHIEF, auf=T, haut=HAUT, schiene=LED, beide=lambda k, s: kugel(k, T, (s * .006, .018, 0), (.056, .034, .06), 11, 't'))
def buechsner(k):
    """Schiffsbüchsner: kurze Jacke, geteerter Hut mit Band, Donnerbüchse"""
    streifenhemd(k, LEINEN, ROTK); hemd(k, T, 1.07, 1.08, unten=.29, hals=False); riemen(k, 1, LED2); pulverhorn(k); tasche(k); guertel(k, LED2); hose(k, LEINEN, LED2); kopf(k, HAUT_OLIV, None, None, haare=False); haar(k, 'zopf'); teerhut(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'donner', HOLZ), None, c=LEINEN, auf=T, haut=HAUT_OLIV, schiene=None)
def seesoldat(k):
    """Seesoldat: Waffenrock mit hellen Aufschlägen und gekreuzten Riemen, Dreispitz"""
    uniformrock(k, T, LEINEN, M_GOLD, 'kreuz', LEINEN, weste=LEINEN); stiefelbeine(k, LEINEN, TEER, gamasche=TEER); kopf(k, HAUT, None, None, haare=False); haar(k, 'zopf'); dreispitz(k, TEER, M_GOLD, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ2, bajonett=True), None, c=T, auf=LEINEN, schiene=None, beide=lambda k, s: epaulette(k, s, M_GOLD, False))
def plaenkler(k):
    """Strandläufer: kurze Öljacke, Strickmütze, leichte Büchse, Seil"""
    hemdrock(k, OEL, T); halstuch(k, T); seilrolle(k, -1); tasche(k); hose(k, TEER, 0x6a4526); kopf(k, HAUT2, None, None, haare=False); haar(k, 'kurz'); seemuetze(k, GRUEN, LEINEN); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'buechse', HOLZ), None, c=OEL, auf=T, haut=HAUT2, schiene=None)
def bombenwerfer(k):
    """Enterbombenwerfer: Lederschürze, Bombengurt, roter Bart"""
    streifenhemd(k); schuerze(k, LED3, .08, .14, .24, .122); guertel(k, LED2); riemen(k, 1, LED2, .034)
    with wichtig(k): [kugel(k, 0x2e3038, (x, y, vorn_z(y) + .034), (.026, .026, .026), 8) for x, y in ((.055, .44), (.0, .385), (-.055, .33))]
    hose(k, ROTK); kopf(k, HAUT, 0xb0562a, 'voll', haare=False); haube(k, [TEER, TEER, T, T], [(.095, .1), (.098, .125), (.098, .15), (.07, .185), (0, .2)], .03, .14); arme(k, 'wurf', granate, None, c=LEINEN, auf=T, haut=HAUT, schiene=LED)
def taucher(k):
    """Sprengtaucher: Messinghelm mit Bullaugen, Gummianzug, Bleigürtel"""
    rumpf(k, 0xb59a68, kragen=None, offen=False, rock=False, guertel=None); hemd(k, 0xb59a68, 1.1, 1.12, unten=.2, hals=False, fold=lambda t, h: 1 + .025 * math.cos(h * 6 + t * 5)); rohr(k, M_GOLD, [(0, .455, 0, .15, .13), (0, .5, 0, .125, .11), (0, .53, 0, .09, .088)], 18, 1); guertel(k, LED2); [k.box(0x565d6a, (x, .25, .115), (.045, .05, .03), b=0) for x in (-.06, 0, .06)]; reif(k, T, .33, .37, 1.12, 1.14, m='t'); hose(k, 0xa98e5e, LED2); kopf(k, HAUT, None, None, haare=False)
    with im_kopf(k), wichtig(k):
        rohr(k, M_GOLD, [(0, -.03, .0, .098, .1), (0, .03, 0, .12, .122), (0, .1, .0, .127, .13), (0, .16, 0, .1, .103), (0, .195, 0, .045, .046), (0, .2, 0, .004, .004)], 16, 2); [(scheibe(k, M_BRONZE, (math.sin(a) * .115, .085, math.cos(a) * .118), .055, .02, ry=a), scheibe(k, 0x24323a, (math.sin(a) * .134, .085, math.cos(a) * .137), .038, .006, ry=a)) for a in (0, PI / 2, -PI / 2)]; kugel(k, M_BRONZE, (0, .205, 0), (.022, .02, .022), 8); rohr(k, TEER, [(0, .13, -.11, .018, .018), (.03, .1, -.19, .018, .018), (.05, -.05, -.2, .018, .018), (.04, -.16, -.15, .018, .018)], 7, 2)
    arme(k, 'fass', None, None, c=0xb59a68, auf=T, haut=HAUT, schiene=None); pulverfass(k, band=T)
def fischer(k, frau=0):
    """Fischer, barfuß, Hosenträger; aufgewertet Fischerin im Ölzeug mit Korb auf dem Rücken"""
    if frau:
        rumpf(k, LEINEN, kragen=None, offen=False, rock=False, guertel=None); hemd(k, OEL, 1.07, 1.08, unten=.28, hals=False); schoss(k, T, .06, .155, .29, 9, .06, LEINEN, breit=.024); schuerze(k, 0xe9dcc0, .06, .09, .21, .126); stiefelbeine(k, TEER, LED2); halstuch(k, ROTK); rohr(k, 0xc79a58, [(0, .25, -.16, .07, .05), (0, .42, -.17, .095, .07), (0, .44, -.17, .095, .07), (0, .43, -.17, .08, .055)], 12, 1); [kugel(k, 0xa9bcc8, (x, .45, -.17 + z), (.018, .035, .02), 6) for x, z in ((-.045, 0), (0, .02), (.045, -.01))]; kopf(k, HAUT, None, None, haare=False); haar(k, 'lang', 0xc98a4a); suedwester(k, OEL, None)
    else:
        streifenhemd(k); [rohr(k, LED2, [(s * .06, .27, .108, .012, .006), (s * .065, .4, vorn_z(.4) + .01, .012, .006), (s * .055, .5, .02, .012, .008)], 6, 1) for s in (1, -1)]; hemd(k, T, 1.06, 1.08, unten=.1, hals=False) if 0 else guertel(k, LED2); barfuss(k, HAUT_BRAUN, 0x6f7f84); reif(k, 0x6f7f84, .2, .27, 1.06, 1.08); kopf(k, HAUT_BRAUN, None, 'voll', haare=False); tuch_(k, T)
    arme(k, 'haengt', None, None, c=OEL if frau else LEINEN, auf=LEINEN if frau else T, haut=HAUT if frau else HAUT_BRAUN, schiene=None)
def gardist(k):
    """Admiralsgardist: heller Rock mit Goldlitzen, Zweispitz mit Federbusch, Muskete"""
    uniformrock(k, LEINEN, T, M_GOLD, 'kreuz', T, weste=T); schaerpe(k, M_GOLD, False); stiefelbeine(k, LEINEN, TEER, M_GOLD); kopf(k, HAUT2, None, 'schnurr', haare=False); haar(k, 'kurz'); zweispitz(k, TEER, M_GOLD, T); umhang(k, T, .28, kragen=False); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=LEINEN, auf=T, haut=HAUT2, schiene=None, beide=lambda k, s: epaulette(k, s, M_GOLD))
def hafenschuetze(k):
    """Hafenschütze: lange Öljacke, Schirmmütze, Patronengurt, Repetierbüchse"""
    feldmantel(k, SCHIEF, .1, M_GOLD, T, LED2); patronengurt(k, 1, LED); tasche(k); stiefelbeine(k, TEER, LED2, gamasche=LEIN); kopf(k, HAUT_BRAUN, None, 'schnurr', haare=False); haar(k, 'kurz'); kappi(k, T, TEER, .2, M_GOLD); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, c=SCHIEF, auf=T, haut=HAUT_BRAUN, schiene=None)
def bannertraeger(k):
    """Bootsmann mit Ankerfahne: langer Rock, Messingpfeife, Teerhut mit Feder"""
    mantelkleid(k, T, M_GOLD, .06, .15, LEINEN, ROTK); stiefelbeine(k, LEINEN, TEER); kopf(k, HAUT_OLIV, GRAUBART, 'voll', haare=False); teerhut(k, TEER, ROTK, LEINEN); kugel(k, M_GOLD, (0, .4, vorn_z(.4) + .03), (.016, .026, .014), 7); scheide(k, .32, LED2, krumm=.12); arme(k, 'steht', lambda k, H: banner(k, H, 'zungen', .52, .42, lambda k: zank(k, .15, LEINEN, .006), c=T, saum=M_GOLD), None, c=T, auf=M_GOLD, haut=HAUT_OLIV, schiene=None)
def heilerin(k):
    """Kräuterfrau der Klippen: gestrickter Schal, Sturmlaterne, Algenkorb"""
    robe(k, GRUEN, LEINEN, .03, mitte=LEINEN, guertel_=T); schulterkragen(k, T, .16, .39, 7, LEINEN); stiefelbeine(k, TEER, LED2); heilertasche(k); kopf(k, HAUT, None, None, haare=False); haar(k, 'lang', GRAUBART); haube(k, LEINEN, [(.096, .09), (.1, .12), (.085, .165), (0, .185)], .05, .16); arme(k, 'locker', lambda k, H: heilstab(k, H, art='licht', holz=BEIN), korb, c=GRUEN, auf=LEINEN, schiene=None)
def enterschuetze(k):
    """Enterschütze: nackte Arme, Brustplatte aus Fischbein, Karabiner, Enterbeil im Gürtel"""
    streifenhemd(k); fischbein(k, BEIN, T, 4); schaerpe(k, ROTK); scheide(k, .3, LED2, krumm=.2); k.rod(HOLZ, (-.14, .2, -.08), (-.1, .42, -.13), .01, 5); platte(k, BLANK, [(-.05, -.04), (.02, -.025), (.02, .025), (-.05, .045)], .012, (-.1, .42, -.135), (0, PI, 0)); hose(k, LEINEN, LED2); kopf(k, HAUT_DUNKEL, None, None, haare=False); seemuetze(k, ROTK, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner', HOLZ, M_GOLD), None, c=HAUT_DUNKEL, haut=HAUT_DUNKEL, schiene=LED)
def harpune(k, H):
    """Walharpune mit Widerhaken und aufgewickeltem Seil"""
    x, y, z = H; a, b = Vector((x, y + .15, z - .48)), Vector((x, y - .08, z + .42)); d = (b - a).normalized(); rohr(k, HOLZ, [(*a, .016, .016), (*b, .015, .015)], 8, 1, up=(0, 1, 0)); rohr(k, EISEN, [(*(b - d * .05), .011, .011), (*(b + d * .2), .01, .01)], 7, 1, up=(0, 1, 0)); rohr(k, SEIL, [(*(b - d * .12), .024, .024), (*(b - d * .04), .024, .024)], 9, 1, up=(0, 1, 0)); rohr(k, T, [(*(a + d * .28), .021, .021), (*(a + d * .36), .021, .021)], 9, 1, 't', up=(0, 1, 0))
    with wichtig(k): e = b + d * .24; zwei(k, [tuple(e + Vector(p)) for p in ((-.055, .03, -.09), (0, -.025, .11), (.055, .03, -.09), (0, .005, -.03))], [(0, 1, 2, 3)], BLANK, ab=.01)
    strang(k, SEIL, [tuple(b - d * .08), (x + .02, y - .1, z + .2), (x + .01, y - .11, z + .08), (x - .01, y - .02, z + .02)], .009)
def taurolle(k, H): [strang(k, SEIL if i % 2 == 0 else tint(SEIL, .85), [(H[0] + .014 * i, H[1] - .06 + math.cos(w) * (.072 - .006 * (i % 2)), H[2] + .01 + math.sin(w) * (.072 - .006 * (i % 2))) for w in [j / 10 * TAU for j in range(11)]], .012) for i in range(3)]
def harpunier(k):
    """Harpunier: alter Walfänger mit weißem Bart, Ölschürze, zwei Ersatzharpunen auf dem Rücken, Pfeife"""
    pulli(k, SCHIEF); schuerze(k, OEL, .09, .16, .245, .126); guertel(k, LED, BEIN); hose(k, TEER, 0x6a4526); kopf(k, HAUT2, 0xe4dfd4, 'voll', haare=False); seemuetze(k, T, LEINEN, T)
    with im_kopf(k), wichtig(k): rohr(k, 0x4a3024, [(.025, .045, .09, .006, .006), (.045, .03, .15, .006, .006)], 6, 1, up=(0, 1, 0)); rohr(k, 0x4a3024, [(.046, .02, .155, .014, .014), (.046, .055, .16, .016, .016)], 8, 1)
    with wichtig(k): [(rohr(k, HOLZ, [(-.1 + i * .05, .14, -.15, .011, .011), (.06 + i * .05, .62, -.16, .011, .011)], 7, 1), zwei(k, [(.035 + i * .05, .6, -.16), (.1 + i * .05, .59, -.16), (.085 + i * .05, .72, -.165)], [(0, 1, 2)], BLANK)) for i in range(2)]
    arme(k, 'wurf', harpune, taurolle, c=SCHIEF, auf=T, haut=HAUT2, schiene=LED)
def drehbasse(k, H):
    """Bronzene Drehbasse mit Zapfengabel, aus der Hüfte geführt"""
    with k.at((H[0] + .005, H[1] + .005, H[2]), .02): rohr(k, M_BRONZE, [(0, 0, -.16, .012, .012), (0, 0, -.12, .05, .05), (0, 0, 0, .056, .056), (0, 0, .03, .048, .048), (0, 0, .26, .04, .04), (0, 0, .28, .055, .055), (0, 0, .33, .06, .06), (0, 0, .334, .036, .036)], 14, 1, up=(0, 1, 0)); scheibe(k, 0x17130f, (0, 0, .332), .037, .004); [rohr(k, M_GOLD, [(0, 0, z, r, r), (0, 0, z + .022, r, r)], 14, 1, up=(0, 1, 0)) for z, r in ((-.09, .057), (.03, .055), (.17, .047))]; rohr(k, EISEN, [(0, 0, -.15, .012, .012), (0, -.03, -.3, .012, .012)], 7, 1, up=(0, 1, 0)); kugel(k, EISEN, (0, -.032, -.31), (.02, .02, .02), 7); [rohr(k, EISEN, [(s * .065, .01, .1, .01, .01), (s * .06, -.06, .1, .01, .01), (0, -.1, .1, .01, .01)], 6, 1) for s in (1, -1)]; rohr(k, EISEN, [(0, -.1, .1, .012, .012), (0, -.18, .1, .007, .007)], 6, 1); rohr(k, T, [(0, 0, .085, .052, .052), (0, 0, .125, .05, .05)], 14, 1, 't', up=(0, 1, 0)); flamme(k, (.0, .06, -.07), .35)
def drehbassentraeger(k):
    """Drehbassenträger: breiter Kerl mit Eisenbrust, Kartuschengurt, Ladestock auf dem Rücken"""
    nackt(k, HAUT_BRAUN); kuerass(k, 0x7d8796, M_BRONZE, False); schaerpe(k, T); riemen(k, 1, LED2, .04); hose(k, LEINEN, LED2); rohr(k, LED3, [(0, .22, -.15, .055, .05), (0, .36, -.16, .06, .055)], 12, 1)
    with wichtig(k): rohr(k, HOLZ, [(-.11, .14, -.14, .01, .01), (-.13, .68, -.15, .01, .01)], 6, 1); rohr(k, SEIL, [(-.13, .64, -.15, .026, .026), (-.133, .74, -.15, .026, .026)], 9, 1)
    kopf(k, HAUT_BRAUN, 0x2f2018, 'voll', haare=False); tuch_(k, T); arme(k, 'gewehr', drehbasse, None, 1.04, c=HAUT_BRAUN, haut=HAUT_BRAUN, schiene=LED2, dick=1.08, beide=lambda k, s: schulterband(k, s, 0x7d8796, M_BRONZE))
# ---------- Reiter ----------
def ross(k, c, m, dec=T, saum=LEINEN, st=LED2): pferd(k, c, m); decke(k, dec, saum, .2, 0, .11, -.23); brustgurt(k, SEIL, M_GOLD); sattel(k, st)
def narwal(k, H):
    """Lanze mit gedrehtem Narwalzahn"""
    stange(k, H, 'nadel', 1.3, .36, BEIN, TEER, r=.014, band=T, s=2.3)
def admiral(k):
    """Sturmritter: Schimmel mit Walknochenstirn, Panzer aus Fischbein und Messing, Helm mit Haifinne, Ankerschild"""
    ross(k, 0xd8d3c8, 0xf0ebe0, T, M_GOLD); rossstirn(k, BEIN); reitbeine(k, TEER, 0x8f9aab, 0x8f9aab)
    with sitz(k):
        hemdrock(k, T, M_GOLD); fischbein(k, BEIN, T, 5); schulterkragen(k, M_BRONZE, .145, .42, 0, M_GOLD); umhang(k, T, .4); kopf(k, HAUT, None, 'voll', haare=False); haube(k, [0x7d8796, 0x8f9aab, BLANK, 0x8f9aab], [(.1, .085), (.101, .12), (.09, .16), (.05, .2), (0, .208)], .05, .12); reif_(k, M_GOLD, .112, .103, .016)
        with im_kopf(k), wichtig(k): platte(k, T, [(-.07, .18), (.1, .165), (.13, .29), (.06, .285), (-.02, .24)], .022, (0, 0, 0), (0, PI / 2, 0), m='t')
    arme_reiter(k, 'reiter', narwal, lambda k, H: wappenschild_(k, H, lambda k, r, z: zank(k, r * .9, LEINEN, z), 'wappen', (.13, .17), T, M_GOLD, True), c=0x8f9aab, auf=M_GOLD, haut=LED2, hand=LED2, schiene=0x8f9aab, beide=lambda k, s: schulterband(k, s, BEIN, M_GOLD))
def kuestenreiter(k, stufe=0):
    """Küstenreiter: struppiges Pferd, Enterlanze, Ölumhang; aufgewertet Fischbeinpanzer und Dreispitz"""
    haut = HAUT_OLIV if stufe else HAUT; ross(k, 0x6a4a34 if not stufe else 0xb9a98e, 0xcdb58a if not stufe else 0x3a2a20, T, OEL if not stufe else M_GOLD); reitbeine(k, SCHIEF, LED2)
    with sitz(k):
        if stufe: hemdrock(k, LEINEN, T); fischbein(k); schaerpe(k, T)
        else: streifenhemd(k); umhang(k, OEL, .34); schulterkragen(k, OEL2, .145, .43)
        kopf(k, haut, None, 'schnurr' if stufe else None, haare=False); (haar(k, 'zopf'), dreispitz(k, TEER, M_GOLD, T)) if stufe else suedwester(k)
    arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'widerhaken' if not stufe else 'partisane', 1.1 + .1 * stufe, .33, r=.0135, band=T), lambda k, H: wappenschild_(k, H, lambda k, r, z: zank(k, r * .9, LEINEN, z), 'rund', (.135, .135), T, BEIN, True), c=LEINEN, auf=T, haut=haut, schiene=LED if not stufe else BEIN)
def strandbote(k):
    """Strandbote: Signalhorn aus einer Muschel, Pullover, Satteltaschen"""
    pferd(k, 0xc9a878, 0x5a3a24); decke(k, T, LEINEN, .15); satteltaschen(k, LED3, OEL); sattel(k, LED); reitbeine(k, TEER, LED2)
    with sitz(k): pulli(k, WOLLE, ROTK); seilrolle(k); kopf(k, HAUT, None, None, haare=False); haar(k, 'lang', 0xc98a4a); seemuetze(k, T, LEINEN, ROTK)
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, BEIN, M_GOLD, 1.2), None, c=WOLLE, auf=T, schiene=None)
def strandwache(k):
    """Küstendragoner: Rock in Spielerfarbe, Dreispitz, Karabiner, Mantelrolle"""
    ross(k, 0x3c302c, 0x1a1413, LEINEN, T); holster(k); reitbeine(k, LEINEN, TEER)
    with sitz(k): uniformrock(k, T, OEL, M_GOLD, 'einzel', LEINEN, schoesse=False); kopf(k, HAUT_BRAUN, None, 'schnurr', haare=False); haar(k, 'zopf'); dreispitz(k, TEER, LEINEN, T, LEINEN)
    arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner'), None, c=T, auf=OEL, haut=HAUT_BRAUN, schiene=None, beide=lambda k, s: epaulette(k, s, M_GOLD, False))
def kuerassier(k):
    """Schwerer Reiter: dunkler Kürass, Messinghelm mit Raupe, Säbel"""
    ross(k, 0x8a5a38, 0x2a1b14, T, M_GOLD, ROTK); holster(k); reitbeine(k, LEINEN, TEER)
    with sitz(k): hemdrock(k, T, LEINEN); kuerass(k, 0x6c7686, M_GOLD); schaerpe(k, ROTK); kopf(k, HAUT, None, 'schnurr', haare=False); raupenhelm(k, M_BRONZE, M_GOLD, LEINEN, T)
    arme_reiter(k, 'zuegel', lambda k, H: schwert(k, H, .5, 'gerade', BLANK, M_GOLD, an=.55), None, c=T, auf=LEINEN, schiene=None, hand=LEINEN, beide=lambda k, s: epaulette(k, s, M_GOLD))
FIG = {n: mager(f) for n, f in volk(u_spear_f7=hakentraeger, u_spear_f7_1=lambda k: hakentraeger(k, 1), u_sword_v7=entermesser, u_sword_f7_1=lambda k: entermesser(k, 1), u_archer_f7=bogner, u_archer_f7_1=lambda k: bogner(k, 1), u_xbow_f7=walarmbrust, u_gunner_f7=buechsner, u_musk_v7=seesoldat, u_skirm_f7=plaenkler, u_gren_v7=bombenwerfer, u_keg_f7=taucher, u_worker_f7=fischer, u_worker_f7_1=lambda k: fischer(k, 1),
    u_knight_f7=admiral, u_rider_f7=kuestenreiter, u_rider_f7_1=lambda k: kuestenreiter(k, 1), u_scout_f7=strandbote, u_drag_f7=strandwache, u_cuir_f7=kuerassier, u_guard_v7=gardist, u_rep_f7=hafenschuetze, u_banner_f7=bannertraeger, u_healer_f7=heilerin, u_f7=enterschuetze, u_sp7a_v7=harpunier, u_sp7b_v7=drehbassentraeger).items()}
if __name__ == '__main__': A_ = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A_[0], 'fern' not in A_, 9, nur=[a for a in A_[1:] if a != 'fern'] or None) if A_ else bauen(7, FIG)
