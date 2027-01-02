# Neuer Bildstil: Truppen der Inder/Moguln (Volk 37) aus stilkit.py: flache Turbane mit Querband, Helme mit Nasenstab und drei Federn, schräg geschlossene weiße Röcke, Spiegelpanzer, Buckelschilde, Faustdolche, Raketen, Kriegselefant
#   Blender -b --factory-startup --python bannermark/blender/stilf_37.py [-- bild.png fern u_musk_v37 …]      danach: node bannermark/tools/pack.mjs st37 sh37
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilbau import ZIEGEL
from stilextra_orient import z_sonne, pagri, dhal, katar, rakete, wulst, fest, zeichenschild, leute, mager
S.GOLD = M_GOLD; SAFRAN, PINK, MINZE, PFAU, MAROON, LEINW = 0xe8a02e, 0xc8506e, 0x6fa67c, 0x27697c, 0x7e2f38, 0xf3eadb; HB, HD, HO = HAUT_BRAUN, HAUT_DUNKEL, HAUT_OLIV
import stil; stil.GRENZE[False] = (1740, 2530)      # etwas strenger als erlaubt, damit st37 unter 900 KB bleibt
def wichtig_(k, f):
    with wichtig(k): f()
def federnk(k, L):
    with im_kopf(k): federn(k, L)
def khud(k, c=STAHL, f=T, h=.2, nase=True):
    """Kugelhelm der Moguln: Spitze, drei Federn, Nasenstab, Kettenbehang"""
    spitzkappe(k, c, M_GOLD, None, KETTE, None, h); wichtig_(k, lambda: helmzier(k, nase)); federnk(k, [(f, .05, .175, .07, .8), (f, -.05, .175, .07, .8), (WEISS, 0, .19, .085, 1.)])
def helmzier(k, nase):
    with im_kopf(k): reifband(k, M_GOLD, .126, .092, .014); nase and platte(k, M_GOLD, [(-.008, -.05), (.008, -.05), (.009, .03), (.02, .05), (-.02, .05), (-.009, .03)], .01, (0, .1, .1))
def jama(k, c, c2, l=.05, guertel_=T, w=.155):
    """Schräg geschlossener Hofrock mit weitem Saum"""
    mantelkleid(k, c, c2, l, w, weste=None, guertel_=guertel_, schraeg=True)
def spiegelpanzer(k, c=STAHL, rand=M_GOLD):
    """Vier-Spiegel-Panzer (Char-Aina): goldgerandete Platte auf Brust und Seiten über Ketten"""
    kettenhemd(k, KETTE, .15, T); wichtig_(k, lambda: [(platte(k, rand, [(-w, -.07), (w, -.07), (w, .06), (w * .6, .075), (-w * .6, .075), (-w, .06)], .012, p, r), platte(k, c, [(-w * .8, -.056), (w * .8, -.056), (w * .8, .05), (w * .5, .061), (-w * .5, .061), (-w * .8, .05)], .012, (p[0] + math.sin(r[1]) * .007, p[1], p[2] + math.cos(r[1]) * .007), r)) for w, p, r in ((.062, (0, .4, .124), (-.08, 0, 0)), (.05, (.128, .38, .03), (0, 1.25, 0)), (.05, (-.128, .38, .03), (0, -1.25, 0)))])
def sonnensch(k, H, r=.15, c=T, ring=None, reiter=False): zeichenschild(k, H, lambda k, g: z_sonne(k, g, M_GOLD if c != M_GOLD else MAROON), r, c, M_GOLD, reiter, ring)
def barchha(k, stufe=0):
    """Eisenspeerträger: gewickeltes Beintuch, nackter Oberkörper mit Schärpe; aufgewertet Steppwams und Helm"""
    haut = HD if not stufe else HB
    if stufe: steppwams(k, MAROON, M_GOLD, .17); schaerpe(k, T); pluderhose(k, LEINW, LED2, True, .8)
    else: nackt(k, haut); wickelrock(k, LEINW, T, .15); riemen(k, 1, T, .05); schaerpe(k, T); sandalen(k, haut)
    kopf(k, haut, None, 'schnurr' if not stufe else 'voll', haare=False); khud(k) if stufe else pagri(k, T, WEISS)
    arme(k, 'steht', lambda k, H: stange(k, H, 'breit' if stufe else 'nadel', 1.1, .34, holz=STAHL2 if stufe else HOLZ, quaste=SAFRAN), lambda k, H: dhal(k, H, .14, LED2 if not stufe else T, ring=T if not stufe else M_GOLD), c=haut if not stufe else MAROON, auf=T if stufe else None, haut=haut, schiene=M_GOLD if stufe else None)
def talwar(k, stufe=0):
    """Schwertkämpfer mit Talwar und Buckelschild; aufgewertet Spiegelpanzer"""
    haut = HB if not stufe else HO
    if stufe: spiegelpanzer(k); schaerpe(k, SAFRAN); pluderhose(k, T, 0xb5392c, True, .85)
    else: jama(k, SAFRAN, T, .14, T, .145); lederpanzer(k, LED2, M_GOLD); pluderhose(k, LEINW, LED2, True, .8)
    kopf(k, haut, None, 'schnurr', haare=False); khud(k, STAHL, SAFRAN, .22) if stufe else pagri(k, SAFRAN, T, juwel=T)
    arme(k, 'steht', lambda k, H: schwert(k, H, .48, 'saebel'), lambda k, H: dhal(k, H, .165, T, ring=MAROON if stufe else None), c=KETTE if stufe else SAFRAN, auf=T, haut=haut, schiene=M_GOLD if stufe else LED, beide=(lambda k, s: schulter(k, s, STAHL, M_GOLD)) if stufe else None)
def bihar(k, stufe=0):
    """Bogner aus Bihar: kurzer Rock, langer Bambusbogen; aufgewertet Schuppenjacke"""
    haut = HD if not stufe else HB
    if stufe: hemdrock(k, LEINW, T); schuppen(k, MAROON, M_GOLD) if q(1, 0) else steppwams(k, MAROON, T, .2)
    else: hemdrock(k, MINZE, LEINW); fellweste(k, T, .28, .0)
    schaerpe(k, T); koecher(k); pluderhose(k, LEINW, LED2, True, .7); kopf(k, haut, None, None if not stufe else 'schnurr', haare=False); pagri(k, LEINW if not stufe else T, T if not stufe else SAFRAN, feder=SAFRAN if stufe else None)
    arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .42) if not stufe else rueckbogen(k, H, .36, MAROON), c=MINZE if not stufe else LEINW, auf=T, haut=haut, schiene=LED2)
def kamanbogner(k):
    """Schwerer Bogner: Stahlbogen, Brustplatte, pfauenblauer Rock"""
    jama(k, PFAU, M_GOLD, .1, T); kuerass(k, STAHL, M_GOLD, False); koecher(k); pluderhose(k, T, LED2, True, .8); kopf(k, HO, None, 'voll', haare=False); khud(k, STAHL, PFAU, .2, False); arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .4, STAHL, M_GOLD), c=PFAU, auf=T, haut=HO, schiene=STAHL, w=1.04)
def bandukchi(k):
    """Musketier: weißer weiter Rock, Schärpe und Turban in Spielerfarbe"""
    jama(k, LEINW, T, .05, T, .16); patronengurt(k, 1, LED2); q(1, 0) and pulverhorn(k); pluderhose(k, LEINW, 0xb5392c, True, .7); kopf(k, HB, None, 'schnurr', haare=False); pagri(k, T, M_GOLD, juwel=0xc23a3a); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ), None, c=LEINW, auf=T, haut=HB)
def dschungel(k):
    """Dschungeljäger: Tigerfell über der Schulter, Blättertarnung am Turban, gezogene Büchse"""
    hemdrock(k, 0x6f7f46, T); fellumhang(k, 0xd98b35, .26); wichtig_(k, lambda: [rohr(k, 0x3a2418, [(-.1 + .05 * i, .46 - .03 * i, -.115, .016, .006), (-.05 + .05 * i, .36 - .03 * i, -.125, .016, .006)], 6, 1) for i in range(4)]); riemen(k, 1, LED2, .034, o=.02); schaerpe(k, T); tasche(k, 1); beine(k, 0x5f5138, LED2); kopf(k, HD, None, 'voll', haare=False); pagri(k, 0x7f8f4e, T); federnk(k, [(0x5f8f3a, .06, .17, .07, 1.), (0x77a648, -.03, .18, .08, .9)]); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'buechse', HOLZ2), None, c=0x6f7f46, auf=T, haut=HD, schiene=LED2)
def hukka(k):
    """Werfer glasierter Feuerkugeln: Lederschurz, nackte Arme, rosa Tuch"""
    hemdrock(k, PINK, T); schuerze(k, LED3, .08, .13, .225, .125); riemen(k, 1, LED2, .036); tasche(k, 1); schaerpe(k, T, False); pluderhose(k, LEINW, LED2, True, .8); kopf(k, HB, None, 'schnurr', haare=False); pagri(k, LEINW, PINK); arme(k, 'wurf', lambda k, H: topf(k, H, 0x3f8f9a, T, .052), None, c=HB, haut=HB, hand=LED2, schiene=T)
def toradar(k):
    """Luntenschütze: safrangelbe Weste über grünem Rock, verziertes Luntengewehr"""
    jama(k, MINZE, M_GOLD, .07, SAFRAN); hemd(k, T, 1.13, 1.16, unten=.28); q(1, 0) and pulverhorn(k); patronengurt(k, 1, LED); pluderhose(k, LEINW, LED2, True, .7); kopf(k, HD, None, 'voll', haare=False); pagri(k, SAFRAN, T, hoch=1.2); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', 0x7a3a24, M_GOLD), None, c=MINZE, auf=M_GOLD, haut=HD)
def palastgarde(k):
    """Palastgardist: weinroter Hofrock mit Gold, Brustspiegel, Turban mit Juwel und Reiherfeder"""
    jama(k, T, M_GOLD, .03, M_GOLD, .162); umhang(k, MAROON, .36); wichtig_(k, lambda: (dreh(k, M_GOLD, [(.06, 0), (.055, .012), (0, .018)], 16, mt(M_GOLD), (0, .41, .12), (PI / 2, 0, 0)), dreh(k, STAHL, [(.044, .012), (0, .022)], 16, mt(STAHL), (0, .41, .12), (PI / 2, 0, 0)))); scheide(k, .3, MAROON, krumm=.06); pluderhose(k, LEINW, M_GOLD, True, .7); kopf(k, HO, None, 'voll', haare=False); pagri(k, MAROON, M_GOLD, WEISS, 0x3fae7a, hoch=1.2); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HOLZ2, M_GOLD), None, c=T, auf=M_GOLD, haut=HO, schiene=M_GOLD, w=1.04, beide=lambda k, s: schulter(k, s, M_GOLD, T))
def khyber(k):
    """Khyberwacht: khakifarbener Rock, Kreuzgurte, Turban mit langem Ende"""
    uniformrock(k, 0xbfa06a, T, riemen_=None, schoesse=True); patronengurt(k, 1, LED2); patronengurt(k, -1, LED2); schaerpe(k, T, False); tornister(k, LED3, LEINW); stiefelbeine(k, 0xbfa06a, LED2); kopf(k, HO, None, 'voll', haare=False); turban(k, T, 0xbfa06a, tuch_=T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier'), None, c=0xbfa06a, auf=T, haut=HO)
def sprenger(k): nackt(k, HD); wickelrock(k, MAROON, T, .16); schuerze(k, LED2, .07, .08, .215, .126); riemen(k, -1, T, .05); schaerpe(k, T, False); sandalen(k, HD); kopf(k, HD, None, 'schnurr', haare=False); pagri(k, SAFRAN, T); arme(k, 'fass', None, None, c=HD, haut=HD, hand=LED2); pulverfass(k)
def arbeiter(k, frau=0):
    """Bauer mit Turban und Beintuch; aufgewertet eine Frau im Sari mit Goldsaum"""
    if frau: robe(k, PINK, M_GOLD, .03, guertel_=M_GOLD); wichtig_(k, lambda: [rohr(k, c, [(.11, .5, .02, .05, .03), (.03, .44, .105, .055, .016), (-.06, .34, .11, .05, .016), (-.12, .26, .05, .03, .02)], 9, 2, mt(c)) for c in (T,)]); sandalen(k, HB); kopf(k, HB, None, None); kopftuch(k, T, None, .26, M_GOLD); arme(k, 'haengt', None, None, c=PINK, auf=M_GOLD, haut=HB, schiene=None)
    else: hemdrock(k, LEINW, None); schaerpe(k, T); tasche(k, 1); pluderhose(k, LEINW, LED, False, .6); kopf(k, HD, None, 'schnurr', haare=False); pagri(k, T, SAFRAN); arme(k, 'haengt', None, None, c=LEINW, auf=T, haut=HD, schiene=None)
def sawar(k, stufe=0):
    """Leichter Reiter: gelber Rock, Turban, Lanze; aufgewertet Spiegelpanzer und Helm"""
    haut = HB if not stufe else HO; pferd(k, 0x9a5c34 if not stufe else 0xe6ded0, 0x2a1810 if not stufe else 0xb8b0a4); decke(k, PINK if not stufe else T, T if not stufe else M_GOLD, .2, 5, quasten=SAFRAN); brustgurt(k, SAFRAN, M_GOLD, T); sattel(k, LED2); reitbeine(k, LEINW, LED2)
    with sitz(k):
        if stufe: spiegelpanzer(k); schaerpe(k, T, False); umhang(k, T, .3)
        else: jama(k, T, LEINW, .2, SAFRAN)
        kopf(k, haut, None, 'schnurr', haare=False); khud(k, STAHL, T) if stufe else pagri(k, LEINW, T, SAFRAN)
    arme_reiter(k, 'reiter', lambda k, H: (stange(k, H, 'blatt', 1.12, .34), wimpel(k, schaft(k, H, 1.0, .2, HOLZ, .0125))), lambda k, H: dhal(k, H, .13, LED2 if not stufe else T, reiter=True, ring=T if not stufe else M_GOLD), c=T if not stufe else KETTE, auf=LEINW if not stufe else M_GOLD, haut=haut, schiene=LED2)
def mansabdar(k):
    """Hoher Reiterführer: Schimmel mit bemalten Beinen, goldener Helm, Streitkolben"""
    pferd(k, 0xe9e1d4, 0xc8506e); decke(k, T, M_GOLD, .26, 6, .12, -.25, SAFRAN); q(1, 0) and brustgurt(k, M_GOLD, M_GOLD, PINK); rossstirn(k, M_GOLD); sattel(k, MAROON); reitbeine(k, MAROON, 0xe0b03a, STAHL)
    with sitz(k): (spiegelpanzer(k, M_GOLD, STAHL) if q(1, 0) else kuerass(k, M_GOLD, None, False)); schaerpe(k, T, False); umhang(k, MAROON, .34); kopf(k, HO, None, 'voll', haare=False); khud(k, M_GOLD, T, .24)
    arme_reiter(k, 'reiter', fest(lambda k, H: stange(k, H, 'lang', 1.12, .33, quaste=SAFRAN)), lambda k, H: sonnensch(k, H, .15, T, MAROON, True), c=KETTE, auf=M_GOLD, haut=HO, schiene=M_GOLD, beide=lambda k, s: schulter(k, s, M_GOLD, T))
def bote(k):
    """Eilbote des Hofes: Scheckbrauner, Muschelhorn, flatternder Schal"""
    pferd(k, 0xc98a50, 0xf0e4cc); decke(k, LEINW, T, .17); satteltaschen(k, MAROON, SAFRAN); sattel(k, LED); reitbeine(k, LEINW, LED2)
    with sitz(k): jama(k, SAFRAN, MAROON, .2, T); umhang(k, T, .3); kopf(k, HD, None, None, haare=False); pagri(k, T, LEINW, WEISS)
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, s=1.2), None, c=SAFRAN, auf=T, haut=HD, schiene=None)
def karabinier(k):
    pferd(k, 0x5a3626, 0x1a1210); decke(k, T, SAFRAN, .19, 4); brustgurt(k, LED2, None, SAFRAN); holster(k); sattel(k, LED2); reitbeine(k, MINZE, LED2)
    with sitz(k): jama(k, MINZE, T, .2, T); patronengurt(k, 1, LED2); kopf(k, HB, None, 'voll', haare=False); pagri(k, MAROON, T)
    arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner', HOLZ), None, c=MINZE, auf=T, haut=HB)
def ahadi(k):
    """Ahadi: Garde in Schuppen und Ketten auf gepanzertem Ross, Streitkolben"""
    pferd(k, 0x332a2c, 0x181214); panzerdecke(k, MAROON, M_GOLD); decke(k, T, M_GOLD, .19, 5); rossstirn(k, M_GOLD); sattel(k, MAROON); reitbeine(k, KETTE, LED2, STAHL)
    with sitz(k): spiegelpanzer(k) if q(1, 0) else kettenhemd(k, KETTE, .18, T); schaerpe(k, T); umhang(k, T, .34); kopf(k, HO, None, 'schnurr', haare=False); khud(k, STAHL, T, .24)
    arme_reiter(k, 'zuegel', fest(lambda k, H: keule(k, H)), None, c=KETTE, auf=M_GOLD, haut=HO, schiene=STAHL, beide=lambda k, s: schulter(k, s, STAHL, M_GOLD))
def fahne(k):
    """Bannerträger: goldene Sonne auf Spielerfarbe"""
    jama(k, SAFRAN, M_GOLD, .04, T); umhang(k, T, .3); pluderhose(k, LEINW, 0xb5392c, True, .7); kopf(k, HB, None, 'voll', haare=False); pagri(k, PINK, M_GOLD, WEISS, T); arme(k, 'steht', lambda k, H: banner(k, H, 'fahne', .5, .42, lambda k: z_sonne(k, .15, M_GOLD)), None, c=SAFRAN, auf=T, haut=HB)
def vaidya(k):
    """Heilkundiger: weißes Wickelgewand über der Schulter, grauer Bart"""
    robe(k, LEINW, M_GOLD, .0, guertel_=SAFRAN); wichtig_(k, lambda: rohr(k, T, [(.11, .5, .02, .05, .03), (.03, .44, .105, .055, .016), (-.06, .34, .112, .05, .016), (-.13, .24, .06, .03, .02)], 9, 2, mt(T))); sandalen(k, HB); kopf(k, HB, None, 'voll', haare=False); pagri(k, LEINW, T); heilertasche(k); arme(k, 'locker', lambda k, H: heilstab(k, H, art='ast'), korb, c=LEINW, auf=T, haut=HB, schiene=None)
def rajput(k):
    """Radschput: gerades Breitschwert, mächtiger Schnurrbart, gelber Turban, Faustdolch, Sonnenschild"""
    jama(k, SAFRAN, MAROON, .08, T); schuppen(k, STAHL, M_GOLD) if q(1, 0) else kuerass(k, STAHL, None, False); q(1, 0) and umhang(k, T, .34); pluderhose(k, MAROON, LED2, True, .8); q(1, 0) and wichtig_(k, lambda: katar(k, (.05, .31, .125), .11)); kopf(k, HO, None, 'schnurr', haare=False); pagri(k, SAFRAN, T, T, 0xc23a3a, hoch=1.5)
    arme(k, 'steht', lambda k, H: schwert(k, H, .56, 'breit'), lambda k, H: sonnensch(k, H, .18, T, MAROON), c=SAFRAN, auf=M_GOLD, haut=HO, schiene=STAHL, w=1.06, beide=lambda k, s: schulter(k, s, STAHL, M_GOLD))
def raketen(k):
    """Raketenwerfer aus Mysore: Tigerstreifenrock, Raketenbündel auf dem Rücken"""
    hemdrock(k, 0xd98b35, T); wichtig_(k, lambda: [rohr(k, 0x5a2c1c, [(s * (.05 + .01 * i), .46 - .07 * i, vorn_z(max(.3, .46 - .07 * i)) + .012, .012, .005), (s * (.1 + .005 * i), .44 - .07 * i, .07, .01, .005)], 6, 1) for s in (1, -1) for i in range(3)]); schaerpe(k, T); riemen(k, 1, LED2, .034); pluderhose(k, LEINW, LED2, True, .7); wichtig_(k, lambda: [(rohr(k, c, [(x, .36, -.15, .02, .02), (x * 1.4, .62, -.2, .022, .022), (x * 1.45, .67, -.21, .003, .003)], 8, 1, mt(c)), rohr(k, STROH, [(x * .6, .14, -.14, .006, .006), (x, .4, -.15, .006, .006)], 5, 1)) for x, c in ((-.07, 0x6d7680), (0, T), (.07, 0x6d7680))])
    kopf(k, HD, None, 'schnurr', haare=False); pagri(k, T, 0xd98b35); arme(k, 'wurf', lambda k, H: rakete(k, H, L=.76), None, c=0xd98b35, auf=T, haut=HD, schiene=LED2)
# ---------- Kriegselefant ----------
def schuetze(k): jama(k, LEINW, T, .2, T); koecher(k); kopf(k, HB, None, 'schnurr', haare=False); pagri(k, T, M_GOLD)
def schuetze2(k): hemdrock(k, SAFRAN, T); koecher(k); kopf(k, HD, None, 'voll', haare=False); pagri(k, SAFRAN, T)
def mahut_(k): nackt(k, HD); schaerpe(k, T); kopf(k, HD, None, 'schnurr', haare=False); pagri(k, LEINW, T)
def haken(k, H): b = schaft(k, H, .36, .1, HOLZ, .012); rohr(k, M_GOLD, [(*b, .014, .014), (b[0], b[1] + .05, b[2] + .02, .012, .012), (b[0], b[1] + .05, b[2] + .07, .004, .004)], 7, 1)
def haudah(k):
    """Haudah: geschnitzter Korb mit Baldachin in Spielerfarbe und vergoldeten Stangen"""
    with k.at((0, 1.46, -.12)):
        w, d, h = .29, .36, .2; platte(k, MAROON, [(-w, -d), (w, -d), (w, d), (-w, d)], .04, (0, .0, 0), (PI / 2, 0, 0)); [platte(k, c, [(-a, 0), (a, 0), (a, h), (a * .5, h + .045), (-a * .5, h + .045), (-a, h)], .03, (math.sin(r) * b, 0, math.cos(r) * b), (0, r, 0), m=mt(c)) for r, a, b, c in ((0, w, d, M_GOLD), (PI, w, d, M_GOLD), (PI / 2, d, w, T), (-PI / 2, d, w, T))]
        with wichtig(k):
            [rohr(k, M_GOLD, [(x * w, 0, z * d, .018, .018), (x * w, .74, z * d, .014, .014)], 7, 1) for x in (1, -1) for z in (1, -1)]
            Q = [(-1, 1), (1, 1), (1, -1), (-1, -1)]; W, D = w + .06, d + .06; V = [(a * W, .72, b * D) for a, b in Q] + [(a * W * .5, .84, b * D * .5) for a, b in Q] + [(0, .9, 0)]; F = [(i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)] + [(4 + i, 4 + (i + 1) % 4, 8) for i in range(4)]; faces(k, V, F, [rgb(tint(ZIEGEL, .8 + .05 * (i % 2))) for i in range(8)], 't'); faces(k, V, [f[::-1] for f in F], [rgb(tint(ZIEGEL, .5))] * 8, 't')
            V = [(a * W, y, b * D) for y in (.655, .725) for a, b in Q]; F = [(i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)]; faces(k, V, F, [rgb(SAFRAN)] * 4); faces(k, V, [f[::-1] for f in F], [rgb(SAFRAN)] * 4); dreh(k, M_GOLD, [(.03, .89), (.045, .92), (.02, .96), (0, 1.02)], 9)
def kriegselefant(k):
    """Kriegselefant: bemalte Stirn, bunte Decke, Haudah unter Baldachin, zwei Bogner, Lenker im Nacken"""
    elefant(k, 0x8f8782, T, M_GOLD, stirn=M_GOLD)
    for s in (1, -1): strang(k, M_GOLD, [(s * .36, 1.25, .36), (s * .3, .98, .56), (0, .84, .66)], .014, 6); q(1, 0) and [kugel(k, SAFRAN if i % 2 else PINK, (s * (.37 - .035 * i), 1.18 - .1 * i, .41 + .07 * i), (.032, .032, .032), 7) for i in range(4)]
    haudah(k)
    leute(k, (0, 1.5, .03), 0, schuetze, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .3, MAROON), .84, c=LEINW, auf=T, haut=HB); leute(k, (.02, 1.5, -.3), PI, schuetze2, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .3, PFAU), .84, c=SAFRAN, auf=T, haut=HD)
    with k.at((0, 1.3, .44)):
        for s in (1, -1): rohr(k, LEINW, [(s * .05, .25, 0, .055, .055), (s * .17, .22, .09, .052, .052), (s * .235, .1, .14, .04, .042)], 9, 2, 'v'); rohr(k, HD, [(s * .232, .12, .14, .036, .036), (s * .245, -.05, .12, .028, .03), (s * .25, -.1, .16, .03, .022), (s * .25, -.11, .2, .012, .012)], 8, 1, 'v')
    leute(k, (0, 1.53, .44), 0, mahut_, 'locker', haken, None, .88, c=HD, haut=HD)
FIG = volk(('u_f37',), u_f37=kriegselefant, u_spear_f37=barchha, u_spear_f37_1=lambda k: barchha(k, 1), u_sword_f37=talwar, u_sword_f37_1=lambda k: talwar(k, 1), u_archer_f37=bihar, u_archer_f37_1=lambda k: bihar(k, 1), u_xbow_v37=kamanbogner, u_musk_v37=bandukchi, u_skirm_v37=dschungel, u_gren_v37=hukka, u_gunner_f37=toradar, u_guard_v37=palastgarde, u_rep_f37=khyber, u_keg_f37=sprenger, u_worker_f37=arbeiter, u_worker_f37_1=lambda k: arbeiter(k, 1),
    u_rider_f37=sawar, u_rider_f37_1=lambda k: sawar(k, 1), u_knight_f37=mansabdar, u_scout_f37=bote, u_drag_f37=karabinier, u_cuir_v37=ahadi, u_banner_f37=fahne, u_healer_f37=vaidya, u_sp37a_v37=rajput, u_sp37b_v37=raketen)
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(37, FIG)
