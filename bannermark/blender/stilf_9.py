# Neuer Bildstil: Truppen der Spartaner (Volk 9) aus dem Baukasten stilkit.py
#   Blender -b --factory-startup --python bannermark/blender/stilf_9.py [-- bild.png fern u_musk_v9 …]      danach: node bannermark/tools/pack.mjs st9 sh9
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilextra_antike import pilos, exomis, himation, zeichenschild, z_lambda
S.GOLD = M_GOLD; KARMIN, TINTE, GRAU = 0xa03028, 0x35303a, 0x9a9388      # Karmesin der Spartaner nur als Zweitfarbe
def aspis(k, H, r=.18, reiter=False, **kw): zeichenschild(k, H, z_lambda, r, reiter=reiter, **kw)
def hoplit(k, stufe=0):
    """Hoplit: Leinenpanzer (aufgewertet Bronze), korinthischer Helm, Lambda-Schild, langer Speer"""
    hemdrock(k, T, WEISS); haut = HAUT_OLIV if stufe else HAUT
    if stufe: muskel(k, BRONZE); streifen(k, WEISS, GOLD); umhang(k, KARMIN, .32)
    else: leinenpanzer(k, WEISS, KARMIN)
    sandalen(k, haut, BRONZE); kopf(k, haut, None, 'voll' if not stufe else None, haare=False); korinther(k, BRONZE, T if stufe else None)
    arme(k, 'steht', lambda k, H: stange(k, H, 'lang' if stufe else 'blatt', 1.02, .3), lambda k, H: aspis(k, H, .185 if stufe else .175, ring=GOLD if stufe else None), c=T, auf=GOLD if stufe else WEISS, haut=haut, schiene=BRONZE if stufe else LED, beide=(lambda k, s: schulter(k, s, BRONZE, GOLD)) if stufe else None)
def homoios(k):
    """Spartiat der ersten Reihe: bloße Brust, roter Mantel, Querbusch, größter Schild"""
    nackt(k, HAUT_BRAUN); wickelrock(k, T, GOLD, .14, .128); guertel(k, LED2); umhang(k, KARMIN, .4); sandalen(k, HAUT_BRAUN, M_GOLD); kopf(k, HAUT_BRAUN, None, 'voll', haare=False); korinther(k, M_GOLD, T, True)
    arme(k, 'steht', lambda k, H: stange(k, H, 'breit', 1.08, .32, quaste=T), lambda k, H: aspis(k, H, .2, ring=GOLD, rand=M_GOLD), c=HAUT_BRAUN, haut=HAUT_BRAUN, schiene=M_GOLD, w=1.05)
def schwert_(k, stufe=0):
    """Kurzschwertkämpfer: Kegelhelm, roter Kittel, rot-blauer Schild; aufgewertet Schuppen und Busch"""
    haut = HAUT2 if stufe else HAUT_OLIV; hemdrock(k, T, GOLD)
    if stufe: schuppen(k, BRONZE, tint(BRONZE, 1.2)); streifen(k, LED, GOLD); schaerpe(k, KARMIN, False)
    else: lederpanzer(k, 0x9a5a34); riemen(k, 1, LED2)
    sandalen(k, haut, BRONZE if stufe else None); kopf(k, haut, None, None if not stufe else 'voll', haare=False); pilos(k, BRONZE, None if not stufe else GOLD, T if stufe else None)
    arme(k, 'steht', lambda k, H: schwert(k, H, .37 if stufe else .33, 'hauer' if stufe else 'blatt', parier=GOLD), lambda k, H: aspis(k, H, .165, ring=KARMIN), c=T, auf=WEISS, haut=haut, schiene=LED, beide=(lambda k, s: schulter(k, s, BRONZE, GOLD)) if stufe else None)
def kreter(k, stufe=0):
    """Bogenschütze von Kreta: Stirnband und Locken; aufgewertet Kegelhelm und Leinenpanzer"""
    haut = HAUT_BRAUN if not stufe else HAUT_OLIV
    if stufe: hemdrock(k, T, GOLD); leinenpanzer(k, WEISS, T)
    else: exomis(k, T, haut, WEISS); guertel(k, LED2)
    riemen(k, 1, LED2); koecher(k); tasche(k, 1); sandalen(k, haut, LED3 if stufe else None); kopf(k, haut, None, None if not stufe else 'voll', haare=False); pilos(k, BRONZE, GOLD) if stufe else haar(k, 'locken', band=T)
    arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .33, HOLZ2), c=T if stufe else haut, auf=WEISS if stufe else None, haut=haut, schiene=LED)
def bauchspanner(k):
    """Schütze mit Gastraphetes: Filzkappe, kurzer Mantel, Lederwams"""
    hemdrock(k, LEIN, T); lederpanzer(k, 0x8a5230); guertel(k, LED2); schulterkragen(k, T, .155, .41); koecher(k); kopf(k, HAUT, None, 'schnurr', haare=False); pilos(k, 0xb98a58, T, h=.8); sandalen(k, HAUT, hose=KARMIN)
    arme(k, 'armbrust', armbrust, None, c=LEIN, auf=T, schiene=LED)
def helot(k, frau=0):
    """Helot im Kittel mit Hundefellkappe; aufgewertet eine Spartanerin im kurzen geschlitzten Kleid"""
    if frau: rumpf(k, WEISS, kragen=None, offen=False, rock=False, guertel=None); hemd(k, T, 1.03, 1.05, unten=.27); schoss(k, T, .12, .135, .29, 8, .07, GOLD); guertel(k, GOLD); sandalen(k, HAUT); kopf(k, HAUT, None, None, haare=False); haar(k, 'zopf', band=T)
    else: exomis(k, T, HAUT2, LEIN); guertel(k, LED2); tasche(k, 1); sandalen(k, HAUT2); kopf(k, HAUT2, None, 'voll', haare=False); pilos(k, 0xa97a4a, None, h=.55)
    h = HAUT if frau else HAUT2; arme(k, 'haengt', None, None, c=h, haut=h, schiene=GOLD if frau else LED)
def hetaire(k):
    """Schwerer Reiter: Rappe mit Stirnplatte, Muskelpanzer, goldener Helm mit Querbusch, Lanze"""
    pferd(k, 0x4a3430, 0x1a1210); decke(k, T, GOLD, .24, 4, .11, -.24); brustgurt(k, LED2, GOLD); rossstirn(k, BRONZE); sattel(k, KARMIN); reitbeine(k, HAUT, LED2, BRONZE)
    with sitz(k): hemdrock(k, T, GOLD); muskel(k, M_GOLD); streifen(k, WEISS, GOLD); umhang(k, KARMIN, .34); kopf(k, HAUT, None, None, haare=False); korinther(k, M_GOLD, T, True)
    arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'lang', 1.15, .34, quaste=T), lambda k, H: aspis(k, H, .15, True, ring=GOLD), c=T, auf=GOLD, schiene=BRONZE, beide=lambda k, s: schulter(k, s, M_GOLD, WEISS))
def reiter_(k, stufe=0):
    """Reiter: Falbe, Kegelhelm, Wurfspeer; aufgewertet Schimmel, Leinenpanzer, Korinther"""
    haut = HAUT2 if not stufe else HAUT; pferd(k, 0xcfc4b4 if stufe else 0xc08a4e, 0x8a8078 if stufe else 0x4a2f1c); decke(k, T, GOLD if stufe else WEISS, .19, 0 if not stufe else 3); brustgurt(k, LED2, BRONZE); sattel(k, LED); reitbeine(k, haut, LED2, BRONZE if stufe else None)
    with sitz(k):
        hemdrock(k, T, WEISS); leinenpanzer(k, WEISS, T) if stufe else lederpanzer(k, 0x9a5a34); umhang(k, KARMIN if stufe else T, .28); kopf(k, haut, None, None, haare=False); korinther(k, BRONZE, T) if stufe else pilos(k, BRONZE)
    arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'blatt', .95, .28), lambda k, H: aspis(k, H, .14, True), c=T, auf=WEISS, haut=haut, schiene=LED)
def laeufer(k):
    """Meldereiter: breiter Reisehut (Petasos), Mantel, Horn"""
    pferd(k, 0x9a5d31, 0x2c1a12); decke(k, T, WEISS, .16); satteltaschen(k, LED3, KARMIN); sattel(k, LED); reitbeine(k, HAUT_OLIV, LED2)
    with sitz(k): hemdrock(k, LEIN, T); umhang(k, T, .34); riemen(k, 1, LED); kopf(k, HAUT_OLIV, None, None); hut(k, 0xc99a5c, T, .158, hoch=.055)
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, BRONZE, s=1.25), None, c=LEIN, auf=T, haut=HAUT_OLIV, schiene=LED)
def dragoner(k):
    """Karabinerreiter: Kegelhelm mit Rossschweif, Lederpanzer, Fuchs"""
    pferd(k, 0xa8562c, 0x6a2f18); decke(k, T, GOLD, .2, 4); brustgurt(k, LED2, BRONZE, T); holster(k); sattel(k, KARMIN); reitbeine(k, KARMIN, LED2, BRONZE)
    with sitz(k): hemdrock(k, T, GOLD); lederpanzer(k, 0x7a4526); streifen(k, LED, GOLD); schaerpe(k, KARMIN, False); kopf(k, HAUT2, None, 'voll', haare=False); pilos(k, BRONZE, GOLD, T)
    arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner'), None, c=T, auf=GOLD, haut=HAUT2, schiene=LED, beide=lambda k, s: schulter(k, s, BRONZE, GOLD))
def kuerassier(k):
    """Bronzener Reiter der späten Zeit: Muskelpanzer, hoher Korinther, Säbel"""
    pferd(k, 0x3f2f2b, 0x1a1210); decke(k, T, GOLD, .22, 0, .1, -.24); brustgurt(k, GOLD, GOLD); rossstirn(k, M_GOLD); sattel(k, KARMIN); reitbeine(k, WEISS, TINTE, BRONZE)
    with sitz(k): hemd(k, T); schoss(k, T, .2, .135, .285, 8, .05, GOLD); muskel(k, BRONZE); streifen(k, KARMIN, GOLD); umhang(k, T, .3); kopf(k, HAUT, None, None, haare=False); korinther(k, BRONZE, WEISS)
    arme_reiter(k, 'zuegel', lambda k, H: schwert(k, H, .48, 'hauer', an=.55), None, c=T, auf=GOLD, schiene=BRONZE, beide=lambda k, s: schulter(k, s, BRONZE, GOLD))
def musketier(k):
    """Hoplit mit Muskete: Bronzepanzer, korinthischer Helm, gerollter Mantel, Bajonett"""
    hemdrock(k, T, WEISS); muskel(k, BRONZE); streifen(k, WEISS, GOLD); rolle(k, 0, KARMIN); tasche(k, 1); scheide(k, .22); sandalen(k, HAUT, BRONZE, T); kopf(k, HAUT, None, None, haare=False); korinther(k, BRONZE, T)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=T, auf=WEISS, schiene=LED, beide=lambda k, s: schulter(k, s, BRONZE, WEISS))
def skirit(k):
    """Plänkler aus den Bergen der Skiritis: Hundefellkappe, Ziegenfellumhang, lange Büchse"""
    exomis(k, T, HAUT_BRAUN, KARMIN); fellumhang(k, FELL_HELL, .3, False); guertel(k, LED2); patronengurt(k, 1, LED); pulverhorn(k); sandalen(k, HAUT_BRAUN, LED3); kopf(k, HAUT_BRAUN, None, None, haare=False); pilos(k, FELL_BRAUN, T, h=.6)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HOLZ), None, c=HAUT_BRAUN, haut=HAUT_BRAUN, schiene=LED)
def schuetze(k):
    """Luntenschütze: Leinenpanzer, Filzkappe mit Band, Pulverhorn"""
    hemdrock(k, KARMIN, WEISS); leinenpanzer(k, T, WEISS); riemen(k, 1, LED2, .03, o=.025); pulverhorn(k); tasche(k, 1); sandalen(k, HAUT_OLIV, hose=WEISS); kopf(k, HAUT_OLIV, None, 'voll', haare=False); pilos(k, WEISS, T, h=.9)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ), None, c=KARMIN, auf=WEISS, haut=HAUT_OLIV, schiene=LED)
def brandwerfer(k):
    """Ringer der Agoge mit Brandtopf: bloßer Oberkörper, Glatze mit Band, Bronzeschulter"""
    nackt(k, HAUT2, None); wickelrock(k, T, GOLD, .15, .13); guertel(k, M_GOLD); riemen(k, 1, KARMIN, .034); tasche(k, 1); sandalen(k, HAUT2, LED); kopf(k, HAUT2, None, 'voll', haare=False); haar(k, 'glatze', band=T)
    arme(k, 'wurf', topf, None, c=HAUT2, haut=HAUT2, schiene=BRONZE, w=1.06, beide=lambda k, s: s < 0 and schulter(k, s, BRONZE, GOLD))
def sprenger(k):
    """Helot mit Pulverfass, Lederschurz und Filzkappe"""
    exomis(k, LEIN, HAUT_OLIV, T); schuerze(k, LED, .08, .125, .235, .122); guertel(k, LED2); riemen(k, 1, T, .036); sandalen(k, HAUT_OLIV, LED3); kopf(k, HAUT_OLIV, None, 'schnurr', haare=False); pilos(k, T, LED2, h=.6)
    arme(k, 'fass', None, None, c=HAUT_OLIV, haut=HAUT_OLIV, schiene=LED, hand=LED2); pulverfass(k)
def traeger(k):
    """Feldzeichen mit großem Lambda, Löwenfell, Aspis auf dem Rücken"""
    hemdrock(k, T, GOLD); muskel(k, BRONZE); streifen(k, WEISS, GOLD); sandalen(k, HAUT, M_GOLD); kopf(k, HAUT, None, 'voll', haare=False); tierkopf(k, 'loewe'); umhang(k, 0xc08a3e, .28, kragen=False)
    arme(k, 'steht', lambda k, H: banner(k, H, 'gerade', .42, .44, lambda k: z_lambda(k, .15)), lambda k, H: aspis(k, H, .13), c=T, auf=GOLD, schiene=BRONZE, beide=lambda k, s: schulter(k, s, BRONZE, WEISS))
def heilerin(k):
    """Priesterin: weißes Gewand, Mantel in Spielerfarbe, Lorbeer, Schlangenstab"""
    robe(k, WEISS, T, .0, w=.15, guertel_=GOLD); himation(k, T); stiefelbeine(k, WEISS, LED); heilertasche(k); kopf(k, HAUT, None, None, haare=False); haar(k, 'dutt', band=T); lorbeer(k); arme(k, 'locker', lambda k, H: heilstab(k, H, art='schlange'), korb, c=WEISS, auf=GOLD, schiene=None)
def hippeis(k):
    """Königsgarde zu Fuß: schwarzer Panzer mit Gold, höchster Querbusch, langer Mantel, Bajonett"""
    hemdrock(k, T, GOLD); muskel(k, TINTE); streifen(k, KARMIN, GOLD); guertel(k, M_GOLD); umhang(k, T, .42); sandalen(k, HAUT2, M_GOLD); kopf(k, HAUT2, None, None, haare=False); korinther(k, M_GOLD, T, True)
    with wichtig(k), k.at((0, .405, .088), 0, 1, -.06): z_lambda(k, .05, M_GOLD)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=T, auf=GOLD, haut=HAUT2, schiene=M_GOLD, w=1.03, beide=lambda k, s: schulter(k, s, TINTE, GOLD))
def repetierer(k):
    """Später Hoplit: Feldmantel in Karmesin, Kegelhelm, Patronengurte, Repetierbüchse"""
    feldmantel(k, T, .07, GOLD, KARMIN, LED2); patronengurt(k, 1); patronengurt(k, -1); rolle(k, 0, KARMIN); stiefelbeine(k, 0x5a5048, TINTE); kopf(k, HAUT_BRAUN, None, 'schnurr', haare=False); pilos(k, BRONZE, KARMIN, h=.85)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, c=T, auf=KARMIN, haut=HAUT_BRAUN, schiene=None)
def peltast(k):
    """Peltast: Mondschild, Bündel Wurfspeere, Fuchsfellmütze, geblümter Mantel"""
    exomis(k, T, HAUT_OLIV, GOLD); guertel(k, LED2); umhang(k, KARMIN, .26); beine(k, HAUT_OLIV, LED3, FELL_HELL); kopf(k, HAUT_OLIV, None, None, haare=False); pilos(k, FELL_BRAUN, None, FELL_HELL, .7)
    arme(k, 'steht', lambda k, H: [stange(k, (H[0] + (i - 1) * .018, H[1] + .012 * i, H[2] + (i % 2) * .018), 'nadel', .5 - i * .04, .34, band=T if i == 1 else None, lehn=.95 + .05 * i) for i in range(3)], lambda k, H: pelta(k, (-.045, H[1], H[2] + .05), .16), c=HAUT_OLIV, haut=HAUT_OLIV, schiene=LED)
def sarissentraeger(k):
    """Sarissenträger der späten Könige: überlange Lanze, kleiner Bronzeschild, Helm mit zwei Federn"""
    hemdrock(k, T, WEISS); leinenpanzer(k, GRAU, T, GOLD); sandalen(k, HAUT2, BRONZE); kopf(k, HAUT2, None, 'voll', haare=False); korinther(k, STAHL, WEISS)
    arme(k, 'steht', lambda k, H: stange(k, H, 'blatt', 1.62, .36, r=.014, holz=HOLZ2), lambda k, H: aspis(k, H, .14, c=BRONZE, ring=T), c=T, auf=WEISS, haut=HAUT2, schiene=LED, beide=lambda k, s: schulter(k, s, STAHL, GOLD))
FIG = volk(u_spear_f9=hoplit, u_spear_f9_1=lambda k: hoplit(k, 1), u_f9=homoios, u_sword_f9=schwert_, u_sword_f9_1=lambda k: schwert_(k, 1), u_archer_f9=kreter, u_archer_f9_1=lambda k: kreter(k, 1), u_xbow_v9=bauchspanner, u_worker_f9=helot, u_worker_f9_1=lambda k: helot(k, 1),
    u_knight_f9=hetaire, u_rider_f9=reiter_, u_rider_f9_1=lambda k: reiter_(k, 1), u_scout_f9=laeufer, u_drag_f9=dragoner, u_cuir_f9=kuerassier, u_musk_v9=musketier, u_skirm_v9=skirit, u_gunner_f9=schuetze, u_gren_f9=brandwerfer, u_keg_f9=sprenger, u_banner_f9=traeger, u_healer_f9=heilerin, u_guard_v9=hippeis, u_rep_f9=repetierer, u_sp9a_v9=peltast, u_sp9b_v9=sarissentraeger)
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(9, FIG)
