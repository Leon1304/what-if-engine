# Neuer Bildstil: Truppen der Osmanen (Volk 12) aus stilkit.py: Filzmützen der Janitscharen, Turbane, Turbanhelme, Kaftane, Pluderhosen, Krummsäbel, Ringelschilde
#   Blender -b --factory-startup --python bannermark/blender/stilf_12.py [-- bild.png fern u_musk_v12 …]      danach: node bannermark/tools/pack.mjs st12 sh12
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilextra_orient import boerk, kavuk, fes, kalkan, fluegel, paukenpaar, schlegel, z_mond, mantelsack, fest
S.GOLD = M_GOLD; PURPUR, SALBEI, OCKER, TINTE = 0x8a2c3c, 0x6f8f62, 0xe0a83c, 0x35303a
def turbanhelm(k, feder=None, z=None, tuch_=WEISS): spitzkappe(k, STAHL, z or GOLD, None, KETTE, None, .25); wickel(k, tuch_); feder and federnk(k, feder)
def wickel(k, c):
    from stilextra_orient import wulst
    with im_kopf(k): wulst(k, c, .136, .097, .024, .014, 0); wulst(k, c, .16, .088, .02, .012, 2.4)
def federnk(k, c, l=1.2):
    with im_kopf(k): federn(k, [(c, 0, .185, .095, l)])
def azap(k):
    """Provinzaufgebot: kurze Weste, rote Kappe mit Tuch, Speer und kleiner Ringelschild"""
    hemdrock(k, LEIN, T); fellweste(k, T, .27, .0); schaerpe(k, ROT); pluderhose(k, T, LED3); kopf(k, HAUT_BRAUN, None, 'schnurr', haare=False); fes(k, 0xb5322a, T, WEISS, .8)
    arme(k, 'steht', lambda k, H: stange(k, H, 'blatt', .98, .3, quaste=ROT), lambda k, H: kalkan(k, H, .135), c=LEIN, auf=T, haut=HAUT_BRAUN, schiene=LED)
def kilidsch(k, stufe=0):
    """Schildkämpfer: Kettenhemd, Turbanhelm, breiter Säbel; aufgewertet Plattenpanzer mit Gold"""
    haut = HAUT_OLIV if not stufe else HAUT; kettenhemd(k, KETTE, .15, T)
    if stufe: lamellen(k, STAHL, M_GOLD); schaerpe(k, T)
    else: mantelweste(k, T); schaerpe(k, PURPUR)
    pluderhose(k, PURPUR if not stufe else WEISS, LED2 if not stufe else ROT); kopf(k, haut, None, 'voll' if stufe else 'schnurr', haare=False); turbanhelm(k, T if stufe else None)
    arme(k, 'steht', lambda k, H: schwert(k, H, .46, 'saebel'), lambda k, H: kalkan(k, H, .17, c2=WEISS, c3=PURPUR), c=KETTE if not stufe else PURPUR, auf=GOLD, haut=haut, schiene=STAHL, beide=(lambda k, s: schulter(k, s, STAHL, GOLD)) if stufe else None)
def mantelweste(k, c): hemd(k, c, 1.12, 1.15, unten=.27); [rohr(k, GOLD, [(s * .03, .485, .1, .009, .006), (s * .03, .29, .112, .009, .006)], 6, 1, mt(GOLD)) for s in (1, -1)]
def kemankesch(k):
    """Meisterschütze: langer Kaftan, hoher Turban mit Feder, Kurzbogen, verzierter Köcher"""
    mantelkleid(k, T, GOLD, .05, weste=WEISS, guertel_=ROT); pluderhose(k, WEISS, 0xd9a13c); koecher(k); kopf(k, HAUT, None, 'voll', haare=False); kavuk(k, WEISS, ROT, .8, T)
    arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .33, ROT), c=T, auf=GOLD, haut=HAUT, schiene=LED2)
def zenberek(k):
    """Armbruster: Steppweste, grüne Pluderhose, umwickelte Kappe"""
    hemdrock(k, LEIN, None); steppwams(k, SALBEI, T, .2); schaerpe(k, T); koecher(k); pluderhose(k, T, LED); kopf(k, HAUT_BRAUN, None, None, haare=False); turban(k, WEISS, ROT, h=.8); arme(k, 'armbrust', armbrust, None, c=LEIN, auf=T, haut=HAUT_BRAUN, schiene=LED)
def janitschar(k):
    """Janitschar: Rock mit hochgesteckten Schößen, hohe weiße Filzmütze, lange Muskete, Säbel"""
    mantelkleid(k, T, GOLD, .12, weste=ROT, guertel_=ROT); pluderhose(k, 0x3f5f9a, 0xe0b03a); scheide(k, .3, LED2, krumm=.06); patronengurt(k, 1, LED2); kopf(k, HAUT_OLIV, None, 'schnurr', haare=False); boerk(k, WEISS, ROT, T)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HOLZ), None, c=T, auf=GOLD, haut=HAUT_OLIV)
def linie(k):
    """Linienschütze mit Muskete: roter Rock, Mütze mit Band in Spielerfarbe, Tasche"""
    mantelkleid(k, ROT, T, .08, weste=WEISS, guertel_=T); pluderhose(k, T, LED2); tasche(k, 1); riemen(k, 1, LED, .03, o=.02); kopf(k, HAUT, None, 'schnurr', haare=False); boerk(k, WEISS, T, None, .75)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete'), None, c=ROT, auf=T, haut=HAUT, schiene=None)
def sekban(k):
    """Freischütze: Fellweste, großer bunter Turban, Pulverhorn, gezogene Büchse"""
    hemdrock(k, OCKER, None); fellweste(k, FELL_BRAUN); schaerpe(k, T); pulverhorn(k); tasche(k, 1); pluderhose(k, 0x6a5138, LED2); kopf(k, HAUT_BRAUN, None, 'voll', haare=False); turban(k, T, ROT, WEISS, tuch_=T)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'buechse', HOLZ), None, c=OCKER, auf=T, haut=HAUT_BRAUN, schiene=LED)
def humbaradschi(k):
    """Bombenwerfer: Lederschürze, kegelige Filzmütze, große Granate"""
    mantelkleid(k, T, WEISS, .1, guertel_=LED2); schuerze(k, LED3, .08, .12, .225, .125); tasche(k, 1); riemen(k, 1, LED2, .034); pluderhose(k, 0x7a3a34, LED2); kopf(k, HAUT_OLIV, None, 'voll', haare=False); grenadiermuetze(k, T, M_GOLD, ROT, .24)
    arme(k, 'wurf', lambda k, H: granate(k, H, .05), None, c=T, auf=WEISS, haut=HAUT_OLIV, schiene=LED2)
def tuefektschi(k):
    """Scharfschütze mit schwerem Luntengewehr: langer Ockerkaftan, runder Turban"""
    mantelkleid(k, OCKER, T, .04, weste=T, guertel_=T); pulverhorn(k); patronengurt(k, 1, LED); stiefelbeine(k, WEISS, 0xb5322a); kopf(k, HAUT2, None, 'voll', haare=False); kavuk(k, WEISS, T, .55, None); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ), None, c=OCKER, auf=T, haut=HAUT2, schiene=None)
def solak(k):
    """Leibwache des Sultans: goldener Rock, Mütze mit riesigem Federkamm"""
    mantelkleid(k, T, M_GOLD, .03, weste=PURPUR, guertel_=M_GOLD, w=.158); pluderhose(k, WEISS, 0xe0b03a); umhang(k, PURPUR, .36); scheide(k, .3, ROT, krumm=.06); kopf(k, HAUT, None, 'schnurr', haare=False); boerk(k, M_GOLD, T, None, .8, (WEISS, T, WEISS))
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HOLZ2), None, c=T, auf=M_GOLD, haut=HAUT, schiene=M_GOLD, w=1.03, beide=lambda k, s: schulterband(k, s, PURPUR, GOLD))
def nizam(k):
    """Neue Ordnung: kurzer Uniformrock, Fes mit langer Quaste, Repetierbüchse"""
    uniformrock(k, T, ROT, riemen_='kreuz', schoesse=False); schaerpe(k, ROT, False); pluderhose(k, TINTE, 0x4a3628, False, .8); tornister(k, LED2, ROT); kopf(k, HAUT_OLIV, None, 'schnurr', haare=False); fes(k, 0xb5322a, TINTE, None, 1.1)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier'), None, c=T, auf=ROT, haut=HAUT_OLIV, beide=lambda k, s: epaulette(k, s, GOLD, False))
def sprenger(k):
    """Grubenmann mit Pulverfass: ärmellose Jacke, Kopftuch"""
    hemdrock(k, LEIN, None); fellweste(k, LED, .27, .0); schaerpe(k, T); pluderhose(k, T, LED2); kopf(k, HAUT_BRAUN, None, 'voll', haare=False); turban(k, ROT, ROT, h=.7); arme(k, 'fass', None, None, c=LEIN, auf=T, haut=HAUT_BRAUN, hand=LED2); pulverfass(k)
def handwerker(k, frau=0):
    """Arbeiter mit Fes und Schürze; aufgewertet eine Frau mit Kopftuch und gestreifter Schürze"""
    if frau: robe(k, T, GOLD, .03, c2=WEISS, mitte=ROT, guertel_=GOLD); stiefelbeine(k, WEISS, 0xb5322a); kopf(k, HAUT, None, None); kopftuch(k, WEISS, T, .17, T); arme(k, 'haengt', None, None, c=WEISS, auf=T, haut=HAUT, schiene=None)
    else: hemdrock(k, LEIN, None); mantelweste(k, T); schuerze(k, LED3, .075, .1, .215, .118); schaerpe(k, ROT, False); pluderhose(k, 0x7a6248, LED2); kopf(k, HAUT_OLIV, None, 'schnurr', haare=False); fes(k, 0xb5322a, T, None, .8); arme(k, 'haengt', None, None, c=LEIN, auf=T, haut=HAUT_OLIV, schiene=None)
def akindschi(k, stufe=0):
    """Streifreiter: Fellmütze, kurze Lanze mit Wimpel; aufgewertet Turbanhelm und Kettenhemd"""
    haut = HAUT2 if not stufe else HAUT_OLIV; pferd(k, 0xa8683a if not stufe else 0x6a4a3a, 0x3a2418); decke(k, T, ROT if not stufe else GOLD, .18, 3, quasten=ROT); sattel(k, LED); reitbeine(k, ROT, 0xd9a13c); mantelsack(k, ROT, WEISS)
    with sitz(k):
        if stufe: kettenhemd(k, KETTE, .2, T); mantelweste(k, T); schaerpe(k, ROT, False); kopf(k, haut, None, 'voll', haare=False); turbanhelm(k, ROT)
        else: mantelkleid(k, T, WEISS, .2, weste=ROT, guertel_=ROT); kopf(k, haut, None, 'schnurr', haare=False); pelzmuetze(k, ROT, FELL_BRAUN, .2)
    arme_reiter(k, 'reiter', lambda k, H: (stange(k, H, 'blatt', 1.05, .3), wimpel(k, schaft(k, H, .94, .2, HOLZ, .0125))), lambda k, H: kalkan(k, H, .13, reiter=True), c=T if not stufe else KETTE, auf=GOLD, haut=haut, schiene=LED)
def sipahi(k):
    """Schwerer Reiter: Schimmel mit Rossstirn und langer Decke, Plattenpanzer, hoher Turbanhelm, Keule"""
    pferd(k, 0xe4ddd0, 0xb8b0a4); decke(k, T, GOLD, .26, 4, .12, -.25); q(1, 0) and brustgurt(k, ROT, GOLD, ROT); rossstirn(k, M_GOLD); sattel(k, ROT); reitbeine(k, ROT, 0xe0b03a, STAHL)
    with sitz(k): kettenhemd(k, KETTE, .18, T); (lamellen(k, STAHL, M_GOLD) if q(1, 0) else kuerass(k, STAHL, None, False)); umhang(k, T, .34); q(1, 0) and schaerpe(k, ROT, False); kopf(k, HAUT_OLIV, None, 'voll', haare=False); turbanhelm(k, T)
    arme_reiter(k, 'reiter', fest(lambda k, H: stange(k, H, 'lang', 1.15, .33, quaste=T)), lambda k, H: kalkan(k, H, .15, c2=M_GOLD, reiter=True), c=KETTE, auf=GOLD, haut=HAUT_OLIV, schiene=STAHL, beide=lambda k, s: schulter(k, s, STAHL, GOLD))
def spaeher(k):
    """Tatarenbote: Rappfuchs, hohe Fellmütze, Satteltaschen, Horn"""
    pferd(k, 0x7a4a2c, 0x1e1410); decke(k, T, WEISS, .16); satteltaschen(k, LED3, ROT); sattel(k, LED); reitbeine(k, 0x4f6a8a, LED2)
    with sitz(k): mantelkleid(k, SALBEI, T, .2, guertel_=T); umhang(k, T, .28); kopf(k, HAUT, None, None, haare=False); pelzmuetze(k, T, FELL_GRAU, .2)
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, M_KUPFER, s=1.2), None, c=SALBEI, auf=T, haut=HAUT, schiene=LED)
def berittener(k):
    """Berittener Büchsenschütze: weißer Turban mit rotem Kern, Patronengurt, Karabiner"""
    pferd(k, 0x4a3a34, 0x181210); decke(k, ROT, GOLD, .19, 3); brustgurt(k, LED2, None, T); holster(k); sattel(k, LED); reitbeine(k, T, LED2)
    with sitz(k): mantelkleid(k, T, GOLD, .2, weste=WEISS, guertel_=ROT); patronengurt(k, 1, LED2); kopf(k, HAUT_BRAUN, None, 'schnurr', haare=False); turban(k, WEISS, ROT, None, ROT)
    arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner', HOLZ), None, c=T, auf=GOLD, haut=HAUT_BRAUN)
def kapukulu(k):
    """Panzerreiter der Pforte: Pferd im Schuppenkleid, goldener Helm, Säbel"""
    pferd(k, 0x3a2c28, 0x181210); panzerdecke(k, STAHL2, M_GOLD); q(1, 0) and brustgurt(k, ROT, GOLD, T); rossstirn(k, M_GOLD); sattel(k, ROT); reitbeine(k, KETTE, LED2, STAHL)
    with sitz(k): kettenhemd(k, KETTE, .2, GOLD); schuppen(k, M_GOLD, tint(M_GOLD, .8)); q(1, 0) and schaerpe(k, T); umhang(k, T, .36); kopf(k, HAUT2, None, 'schnurr', haare=False); spitzkappe(k, M_GOLD, GOLD, None, KETTE, T, .25); wickel(k, T)
    arme_reiter(k, 'zuegel', lambda k, H: schwert(k, H, .52, 'saebel', an=.55), None, c=KETTE, auf=GOLD, haut=HAUT2, schiene=M_GOLD, beide=lambda k, s: schulter(k, s, M_GOLD, GOLD))
def fahnentraeger(k):
    """Träger der Reichsfahne: Mond und Stern, goldgesäumter Kaftan, Rossschweif an der Spitze"""
    mantelkleid(k, T, M_GOLD, .04, weste=WEISS, guertel_=ROT); pluderhose(k, ROT, 0xe0b03a); kopf(k, HAUT_OLIV, None, 'voll', haare=False); kavuk(k, WEISS, ROT, 1.)
    def tugh(k): dreh(k, M_GOLD, [(.016, -.02), (.03, .0), (.016, .02), (.03, .06), (0, .1)], 10); rohr(k, ROT, [(0, -.01, -.02, .02, .02), (0, -.03, -.05, .036, .036), (0, -.14, -.06, .034, .034), (0, -.24, -.06, .008, .008)], 8, 2, 'v', (1.1, .7))
    arme(k, 'steht', lambda k, H: banner(k, H, 'gerade', .46, .46, lambda k: z_mond(k, .15), spitze=tugh), None, c=T, auf=GOLD, haut=HAUT_OLIV)
def heiler(k):
    """Arzt: weißes Langgewand, grüner Überwurf, runder Turban, Schlangenstab und Korb"""
    robe(k, WEISS, T, .0, mitte=T, guertel_=GOLD); umhang(k, SALBEI, .36); heilertasche(k); stiefelbeine(k, WEISS, LED); kopf(k, HAUT2, None, 'voll', haare=False); kavuk(k, WEISS, SALBEI, .7, juwel=False); arme(k, 'locker', lambda k, H: heilstab(k, H, art='schlange'), korb, c=WEISS, auf=T, haut=HAUT2, schiene=None)
def mehter(k):
    """Trommler der Feldmusik: zwei Kesselpauken am Gurt, roter Kaftan, hoher Turban"""
    mantelkleid(k, ROT, GOLD, .04, weste=T, guertel_=T, w=.155); schulterkragen(k, T, .15, .42, 0, GOLD); pluderhose(k, T, 0xe0b03a); paukenpaar(k); kopf(k, HAUT_BRAUN, None, 'schnurr', haare=False); kavuk(k, WEISS, T, 1.1, ROT); arme(k, 'steht', schlegel, schlegel, c=ROT, auf=GOLD, haut=HAUT_BRAUN)
def serdengetschti(k):
    """Freiwilliger der ersten Bresche: Leopardenfell, Adlerschwingen auf dem Rücken, zwei Waffen"""
    nackt(k, HAUT_BRAUN); pluderhose(k, T, LED2); schaerpe(k, ROT); fellumhang(k, 0xd9a04a, .3); riemen(k, 1, LED2, .036); fluegel(k); kopf(k, HAUT_BRAUN, None, 'schnurr', haare=False); pelzmuetze(k, 0xd9a04a, FELL_BRAUN, .2, feder=T)
    arme(k, 'steht', lambda k, H: schwert(k, H, .5, 'krumm'), lambda k, H: kalkan(k, H, .14, c2=OCKER), c=HAUT_BRAUN, haut=HAUT_BRAUN, schiene=STAHL, w=1.05)
FIG = volk(u_f12=janitschar, u_spear_v12=azap, u_sword_f12=kilidsch, u_sword_f12_1=lambda k: kilidsch(k, 1), u_archer_v12=kemankesch, u_xbow_f12=zenberek, u_musk_v12=linie, u_skirm_v12=sekban, u_gren_v12=humbaradschi, u_gunner_f12=tuefektschi, u_guard_v12=solak, u_rep_f12=nizam, u_keg_f12=sprenger, u_worker_f12=handwerker, u_worker_f12_1=lambda k: handwerker(k, 1),
    u_rider_f12=akindschi, u_rider_f12_1=lambda k: akindschi(k, 1), u_knight_f12=sipahi, u_scout_f12=spaeher, u_drag_f12=berittener, u_cuir_f12=kapukulu, u_banner_f12=fahnentraeger, u_healer_f12=heiler, u_sp12a_v12=mehter, u_sp12b_v12=serdengetschti)
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(12, FIG)
