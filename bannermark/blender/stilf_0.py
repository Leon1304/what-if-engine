# Neuer Bildstil: die übrigen Truppen von Aldermark (Volk 0) aus dem Baukasten stilkit.py. Gebaut werden sie zusammen mit stil.py:
#   Blender -b --factory-startup --python bannermark/blender/stil.py      danach: node bannermark/tools/pack.mjs st0 sh0
# Nur ansehen: Blender -b --factory-startup --python bannermark/blender/stilf_0.py -- bild.png [fern] [musk gren …]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
BUFF, GRAU, TINTE = 0xd0a25e, 0x8b8d92, 0x2c2830      # Büffelleder, Feldgrau, Schwarz
def musketier(k):
    """Schlapphut mit Eichenlaub, langer Rock mit Leinenaufschlägen, Bajonett, Säbel"""
    uniformrock(k, T, LEIN, GOLD, 'kreuz', LED, weste=BUFF, l=.1); beine(k, LEIN, LED2, LED); tasche(k, 1); scheide(k, krumm=.02); kopf(k, HAUT, None, 'voll', haare=False); schlapphut(k, 0x7a4f2c, T, WEISS); eichenlaub(k)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=T, auf=LEIN, schiene=None)
def plaenkler(k):
    """Jäger: Hut mit roter Feder, olivgrüner Rock, Schulterkragen, lange Büchse"""
    hemd(k, GRUEN); schoss(k, GRUEN, .15, .138, .29, 8, .05, LED3); schulterkragen(k, T, .15, .41, 9, BUFF); guertel(k, LED2); patronengurt(k, 1, LED); pulverhorn(k); beine(k, BUFF, LED2, LED3); kopf(k, HAUT2, None, 'voll', haare=False); schlapphut(k, T, LED2, ROT, .15)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HOLZ), None, c=GRUEN, auf=BUFF, schiene=LED)
def grenadier(k):
    """Hohe Mütze mit goldenem Schild, Riemen mit Lunte, Granatentasche"""
    uniformrock(k, T, BUFF, GOLD, 'kreuz', WEISS, l=.11); stiefelbeine(k, WEISS, gamasche=TINTE); guertel(k, LED2); tasche(k, 1); tasche(k, -1); q(1, 0) and [kugel(k, 0x34323a, (x, .262, .105 - abs(x) * .3), .023, 9, g=(.9, 1.5)) for x in (-.07, .07)]; kopf(k, HAUT, None, 'schnurr', haare=False); grenadiermuetze(k, T, GOLD, ROT)
    arme(k, 'wurf', granate, None, c=T, auf=BUFF, schiene=None, beide=lambda k, s: epaulette(k, s, GOLD))
def buechsenschuetze(k):
    """Hakenbüchse mit glimmender Lunte, großes Barett, Leinenärmel, Lederkoller"""
    hemd(k, LEIN); lederpanzer(k, 0x8a5a34); schoss(k, T, .16, .142, .29, 8, .06, GOLD); guertel(k, LED2); riemen(k, 1, T, .032, o=.02); pulverhorn(k); q(1, 0) and [rohr(k, LEIN, [(x, .345 - abs(x) * .4, .124 - abs(x) * .3, .011, .011), (x, .385 - abs(x) * .4, .126 - abs(x) * .3, .012, .012)], 7, 1) for x in (-.06, -.03, 0, .03, .06)]
    pluderhose(k, T, LED2, False, 1.05); kopf(k, HAUT, None, 'voll', haare=False); barett(k, T, WEISS, GOLD); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ), None, c=LEIN, auf=T, schiene=LED)
def bannertraeger(k):
    """Umhang, Kettenhemd, goldener Eisenhut, großes Banner mit dem Eichenblatt, Horn in der Linken"""
    schoss(k, KETTE, .12, .13, .27, 12, .05); rumpf(k, T, w=1.05, kragen=GOLD, offen=False, saum=GOLD); platte(k, GOLD, stern(.04)[::-1], .011, (0, .4, .108), (-.06, 0, 0), wolb=.005); umhang(k, T, .36); beine(k, 0x6b533c, LED2, LED); kopf(k, HAUT, None, 'voll'); eisenhut(k, 0, GOLD); dreh(k, T, [(.098, .5), (.104, .512), (.092, .536), (.07, .548)], 20, 't')
    arme(k, 'steht', lambda k, H: banner(k, H, 'quer', .5, .46, lambda k: eichenblatt(k, GOLD, 1.15)), horn, c=KETTE, auf=GOLD, schiene=LED, beide=lambda k, s: schulter(k, s))
def heiler(k):
    """Kräuterkundiger: Strohhut, braune Kutte mit Kragen und Mittelstreifen in Spielerfarbe, Korb, Stab mit Licht"""
    robe(k, 0xa9703f, T, .0, mitte=T, w=.158, guertel_=None); schulterkragen(k, T, .155, .41, 0, LEIN); strang(k, LEIN, [(-.1, .285, .05), (-.05, .28, .1), (.05, .28, .1), (.1, .285, .05)], .011, 7); strang(k, LEIN, [(.03, .28, .108), (.035, .2, .125), (.03, .13, .138)], .009, 6); stiefelbeine(k, 0xa9703f, LED2); heilertasche(k); kopf(k, HAUT, None, 'voll'); hut(k, STROH, T, .155)
    arme(k, 'locker', heilstab, korb, c=0xa9703f, auf=T, schiene=None)
def sprengmeister(k):
    """Kappe mit Lampe, Leinenhemd, Lederschürze, großes Pulverfass mit glimmender Lunte"""
    rumpf(k, LEIN, kragen=T, saum=LEIN); schuerze(k, LED, .078, .125, .235, .118); schuerze(k, LED, .05, .05, .4, .108); riemen(k, 1, T, .026); beine(k, 0x4f5a66, LED2, LED3); kopf(k, HAUT, None, 'voll', haare=False); kappi(k, T, LED2, .19, LED)
    with im_kopf(k): dreh(k, GOLD, [(.026, 0), (.028, .014), (.02, .024)], 12, p=(0, .152, .096), r=(1.45, 0, 0)); kugel(k, GLUT, (0, .155, .12), (.02, .02, .009), 9, 'g')
    arme(k, 'fass', None, None, c=LEIN, schiene=LED, hand=LED2); pulverfass(k)
def kundschafter(k):
    """Falbe, Jagdhut mit Feder, Umhang, Signalhorn"""
    pferd(k, 0xd3a765, 0x5a3a20); decke(k, T, GOLD, .17); satteltaschen(k, LED3, T); sattel(k); reitbeine(k, BUFF, LED2)
    with sitz(k): rumpf(k, GRUEN, rock=False, kragen=LEIN, offen=False); schulterkragen(k, T, .15, .41, 9, GOLD); riemen(k, 1, LED); umhang(k, T, .3, kragen=False); kopf(k, HAUT, None, 'voll'); schlapphut(k, GRUEN2, T, ROT, .145)
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, s=1.25), None, c=GRUEN, auf=BUFF, schiene=LED)
def dragoner(k):
    """Brauner, Zischägge mit Feder, Büffelrock unter Eisenbrust, Karabiner"""
    pferd(k, 0x8a4d28, 0x2c1a12); decke(k, T, GOLD, .19, 3); brustgurt(k, LED2, GOLD); holster(k); q(1, 0) and satteltaschen(k, LED, BUFF); sattel(k); reitbeine(k, BUFF, LED2)
    with sitz(k): hemd(k, BUFF, 1.08, 1.1); schoss(k, BUFF, .2, .13, .285, 7, .04, T); kuerass(k, STAHL, GOLD, False); schaerpe(k, T); kopf(k, HAUT, None, 'voll', haare=False); zischaegge(k, STAHL, GOLD, T)
    arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner'), None, c=BUFF, auf=T, schiene=LED)
def gardist(k):
    """Hohe Bärenfellmütze, weiße Kreuzriemen, goldene Schulterstücke, Tornister, Bajonett"""
    uniformrock(k, T, WEISS, GOLD, 'kreuz', WEISS, kragen=ROT, l=.13); schaerpe(k, ROT, False); stiefelbeine(k, WEISS, gamasche=TINTE); tornister(k, LED2, T); tasche(k, 1); kopf(k, HAUT, None, 'schnurr', haare=False); fellmuetze(k, TINTE, GOLD, T, .31)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=T, auf=ROT, schiene=None, beide=lambda k, s: epaulette(k, s, GOLD))
def repetierer(k):
    """Feldgrauer Mantel, Käppi, Patronengurte, Deckenrolle, Repetierbüchse"""
    feldmantel(k, GRAU, .05, GOLD, T, LED2); patronengurt(k, 1); patronengurt(k, -1); rolle(k, 0, T); stiefelbeine(k, 0x4a5560, TINTE); scheide(k, .24); kopf(k, HAUT2, None, 'schnurr', haare=False); kappi(k, T, TINTE, .2, GOLD)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, c=GRAU, auf=T, schiene=None, hand=LED)
def kuerassier(k):
    """Schwerer Reiter: Rappe, blanker Kürass, Helm mit Rossschweif, goldgesäumte Decke, Pallasch"""
    pferd(k, 0x4a3430, 0x1a1210); decke(k, T, GOLD, .22, 0, .11, -.24); brustgurt(k, LED2, GOLD); holster(k); rolle_hinten(k); sattel(k); reitbeine(k, WEISS, TINTE)
    with sitz(k): uniformrock(k, T, ROT, GOLD, None, schoesse=False, revers=False); kuerass(k, STAHL, GOLD, False); schaerpe(k, ROT); kopf(k, HAUT, None, 'schnurr', haare=False); raupenhelm(k, STAHL, GOLD, 0x201614, T)
    arme_reiter(k, 'zuegel', lambda k, H: schwert(k, H, .48, 'gerade', an=.55), None, c=T, auf=ROT, hand=WEISS, schiene=None, beide=lambda k, s: epaulette(k, s, ROT))
def rolle_hinten(k): rohr(k, T, [(-.13, .55, -.25, .03, .03), (-.12, .55, -.25, .042, .042), (.12, .55, -.25, .042, .042), (.13, .55, -.25, .03, .03)], 12, 1, 't', up=(0, 1, 0)); [kugel(k, GOLD, (s * .132, .55, -.25), (.006, .028, .028), 9) for s in (1, -1)]
def turmschild(k, H):
    """Mannshoher Schild mit Eisenrand und Eichenblatt"""
    schild(k, (-.045, H[1] - .02, H[2] + .055), 'wappen', (.148, .225), -.38, -.06, farben=muster('pfahl', T, LEIN), rand=STAHL, wolb=.03, buckel=None, zeichen=lambda k: eichenblatt(k, GOLD, .95), biegung=.02)
def wallwaechter(k):
    """Wache auf der Mauer: Topfhelm mit Eichenlaub, Kettenhemd, Umhang, hoher Schild, Helmbarte"""
    schoss(k, KETTE, .1, .13, .27, 12, .05); rumpf(k, T, w=1.05, kragen=GOLD, offen=False, saum=GOLD); umhang(k, T, .38); beine(k, KETTE, STAHL2, STAHL, STAHL); kopf(k, HAUT, None, None, haare=False); topfhelm(k); eichenlaub(k, GOLD)
    arme(k, 'steht', lambda k, H: stange(k, H, 'hellebarde'), turmschild, c=KETTE, haut=KETTE, hand=STAHL2, schiene=STAHL, beide=lambda k, s: schulter(k, s), w=1.02)
def flegler(k):
    """Bauer im Aufgebot: Eisenhut, Steppwams mit Kapuzenkragen, langer beschlagener Dreschflegel in beiden Händen"""
    steppwams(k, BUFF, T, .15); guertel(k, LED2); schulterkragen(k, T, .155, .405, 9); tasche(k, 1); beine(k, 0x6b533c, LED2, LED); kopf(k, HAUT2, None, 'voll'); eisenhut(k)
    arme(k, 'steht', lambda k, H: keule(k, H, .5, 'kriegsflegel', an=.3, tief=.24), None, c=LEIN, auf=T, schiene=LED)
def schanzbauer(k):
    """Pionier: dunkler Hut mit Kokarde, Lederschurz, Spaten auf dem Rücken, Muskete mit Bajonett"""
    uniformrock(k, T, BUFF, GOLD, 'einzel', LED, l=.14); schuerze(k, LED3, .078, .13, .225, .125); schuerze(k, LED3, .05, .045, .4, .112); guertel(k, LED2); spaten(k); beine(k, LEIN, LED2, LED); kopf(k, HAUT2, None, 'voll', haare=False); dreispitz(k, TINTE, GOLD, T)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ, bajonett=True), None, c=LEIN, auf=T, schiene=LED)
FIG = volk(u_banner_f0=bannertraeger, u_drag_f0=dragoner, u_gren_f0=grenadier, u_gunner_f0=buechsenschuetze, u_healer_f0=heiler, u_keg_f0=sprengmeister, u_musk_v0=musketier, u_skirm_v0=plaenkler, u_scout_f0=kundschafter, u_guard_f0=gardist, u_rep_f0=repetierer, u_cuir_f0=kuerassier, u_f0=wallwaechter, u_sp0a_v0=flegler, u_sp0b_v0=schanzbauer)
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:]; schau(FIG, A[0], 'fern' not in A, 4, nur=[a for a in A[1:] if a != 'fern'] or None)
