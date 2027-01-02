# Neuer Bildstil, Truppen des Deutschen Ordens (Volk 33): weiße Mäntel mit schwarzem Kreuz, Topfhelme mit Flügeln, Hörnern und Kreuz, graue Mäntel der Sergeanten, Kreuzschilde mit Feld in Spielerfarbe, preußische Hilfstruppen in Filz und Pelz, Turkopolen
#   Ansehen: Blender -b --factory-startup --python bannermark/blender/stilf_33.py -- bild.png [fern] [musk …]
#   Bauen:   Blender -b --factory-startup --python bannermark/blender/stilf_33.py      danach: node bannermark/tools/pack.mjs st33 sh33
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
S.GOLD = M_GOLD
W33, TINTE, GRAU, LEINW, HELL, MOOS, RBR, BERNST = 0xf4efe2, 0x2b282c, 0x9c8f7e, 0xe2d6bb, 0xf0d0b0, 0x6c7448, 0x8a4a34, 0xe89a34
# ---------- Gemeinsame Helfer (auch für die anderen Völker der Gruppe) ----------
def zpl(k, O, c=GOLD, s=1., d=.01): platte(k, c, [(x * s, y * s) for x, y in O], d, m=mt(c))
def kreuz_(c=TINTE, s=1., r=.1, grund=None):
    """Tatzenkreuz als Zeichen für Schild, Banner und Brust"""
    a, b = r * .2, r * .42; O = [(-a, a), (-b, r), (b, r), (a, a), (r, b), (r, -b), (a, -a), (b, -r * 1.25), (-b, -r * 1.25), (-a, -a), (-r, -b), (-r, b)]
    def f(k): grund and platte(k, grund, [(-r * 1.3, -r * 1.55), (r * 1.3, -r * 1.55), (r * 1.3, r * 1.3), (-r * 1.3, r * 1.3)], .006, (0, 0, -.004), m=mt(grund)); wichtig_(k, lambda: zpl(k, O, c, s))
    return f
def wichtig_(k, f):
    with wichtig(k): f()
def brust(k, f, y=.41, s=1., z=.016):
    """Zeichen f vorn auf der Brust"""
    with k.at((0, y, vorn_z(y) + z), 0, s, -.1): f(k)
def ruecken(k, f, y=.33, z=-.165, s=1.):
    with k.at((0, y, z), PI, s, -.12): f(k)
def reiter_(k, haltung, rechts_, links_, koerper_, kopf_, hose=LED3, stiefel=LED2, **kw):
    reitbeine(k, hose, stiefel)
    with sitz(k): koerper_(k); kopf_(k)
    arme_reiter(k, haltung, rechts_, links_, **kw)
def ross(k, c=0x8a5a34, m=0x2a1d16, d=T, saum=WEISS, l=.19, zacken=0, gurt=GOLD): pferd(k, c, m); decke(k, d, saum, l, zacken); gurt and brustgurt(k, LED2, gurt); sattel(k)
def schild_(k, H, form, g, farben, zeichen=None, reiten=False, rand=STAHL2, **kw): schild(k, (-.1, H[1], H[2]) if reiten else (-.045, H[1], H[2] + .05), form, g, -1.05 if reiten else -.4, -.1, farben, rand, kw.pop('wolb', .04), kw.pop('buckel', None), zeichen, **kw)
def lanze(k, H, art='fluegel', L=1.2, tief=.27, c=T, wl=.2, wh=.1, **kw):
    """Lanze mit wehendem Wimpel"""
    stange(k, H, art, L, tief, **kw); wimpel(k, (H[0], H[1] - tief + L - .02, H[2] + (L - tief) * .1), c, wl, wh)
# ---------- Orden ----------
def mantel33(k, c=W33, l=.36, kr=TINTE, kragen=T):
    """Ordensmantel: weiß mit großem schwarzem Kreuz auf dem Rücken und der linken Schulter, Kragen und Saum in Spielerfarbe"""
    umhang(k, c, l, kragen=False, off=.012); rohr(k, kragen, [(0, .458, -.005, .138, .112), (0, .484, 0, .122, .098), (0, .506, 0, .088, .077)], q(18, 9), 1, mt(kragen), (.78, 1.1))
    if kr: ruecken(k, kreuz_(kr, r=.085), .3, -.182)
def waffenrock33(k, c=W33, saum=T, l=.1, kr=TINTE, g=LED2):
    hemd(k, c, 1.07, 1.1); schoss(k, c, l, .148, .29, 7, .05, saum); g and guertel(k, g); kr and brust(k, kreuz_(kr, r=.055), .415)
def topf33(k, art=None, band=T):
    """Topfhelm mit Messingkreuz und Binde in Spielerfarbe; art = fluegel | hoerner | kreuz | krone"""
    topfhelm(k); 
    with k.at((0, .53, 0), 0, 1.06, -.14), wichtig(k):
        dreh(k, band, [(.081, .128), (.088, .131), (.084, .151), (.074, .152)], q(22, 10), mt(band), s=(1, 1, 1.1))
        for s in (1, -1):
            if art == 'fluegel': [platte(k, c, [(0, 0), (.022, -.004), (.05 + .03 * i, .07 + .035 * i), (.026 + .03 * i, .1 + .035 * i), (.004, .05)], .011, (s * (.07 - .004 * i), .135 + .004 * i, -.01 - .018 * i), (-.12, 0 if s > 0 else PI, 0), m=mt(c)) for i, c in enumerate((W33, T, W33)[:q(3, 2)])]
            if art == 'hoerner': rohr(k, W33 if s > 0 else TINTE, [(s * .05, .15, 0, .017, .017), (s * .095, .19, 0, .016, .016), (s * .1, .245, .004, .01, .01), (s * .08, .285, .01, .003, .003)], q(9, 6), 2)
        if art == 'kreuz':
            with k.at((0, .245, 0)): kreuz_(M_GOLD, r=.05)(k)
            rohr(k, M_GOLD, [(0, .185, 0, .009, .009), (0, .215, 0, .007, .007)], 6, 1)
        if art == 'krone': [platte(k, M_GOLD, [(-.013, 0), (.013, 0), (.016, .03), (0, .05), (-.016, .03)], .008, (math.sin(a) * .086, .145, math.cos(a) * .094), (0, a, 0)) for a in [i / 6 * TAU for i in range(6)]]
def kreuzschild(k, H, g=(.125, .165), reiten=False, c=W33, feld=T):
    """Wappenschild: weiß mit schwarzem Balkenkreuz, oben breites Feld in Spielerfarbe"""
    schild_(k, H, 'wappen', g, c, kreuz_(TINTE, r=g[0] * .78), reiten, feld, biegung=.03, rb=.07, wolb=.03)
def halbschild(k, H, g=(.12, .155), reiten=False): schild_(k, H, 'wappen', g, muster('pfahl', T, W33), kreuz_(TINTE, r=.055), reiten, STAHL2, biegung=.03)
def pavese(k, H): schild_(k, H, 'eck', (.125, .195), W33, kreuz_(TINTE, r=.1), rand=T, biegung=.05, rb=.07, wolb=.02)
def worker0(k):
    """Bauer im Leinenkittel mit Bundhaube"""
    hemd(k, LEINW); schoss(k, T, .15, .137, .29, 8, .05, LEINW); guertel(k, LED2); schuerze(k, LED3, .05, .07); beine(k, MOOS, LED2, LEINW); kopf(k, HELL, None, None, haare=False); haar(k, 'kurz')
    with im_kopf(k): haube(k, [W33, W33, W33, W33], [(.086, .1), (.093, .12), (.088, .16), (.058, .192), (0, .2)], .05); reifband(k, T, .104, .086, .014, .05)
    arme(k, 'haengt', None, None, c=LEINW, auf=T, haut=HELL, schiene=None)
def worker1(k):
    """Magd mit weißem Schleier und Schürze"""
    robe(k, RBR, T, .03, LEINW, guertel_=None); hemd(k, T, 1.05, 1.07, unten=.28, hals=False); schuerze(k, W33, .06, .1); guertel(k, T); stiefelbeine(k, LEINW, LED2); kopf(k, HELL, None, None, haare=False); haar(k, 'zopf'); kopftuch(k, W33, T, .15, T); arme(k, 'haengt', None, None, c=LEINW, auf=T, haut=HELL, schiene=None)
def spear0(k): steppwams(k, T, W33, .16); guertel(k, LED2); beine(k, GRAU, LED2, LED); kopf(k, HELL, None, 'schnurr', haare=False); eisenhut(k); arme(k, 'steht', lambda k, H: stange(k, H, 'blatt', 1.04), lambda k, H: halbschild(k, H), c=T, auf=W33, haut=HELL)
def spear1(k): kettenhemd(k, KETTE, .14, None); waffenrock33(k, GRAU, T, .12); beine(k, KETTE, LED2, STAHL2); kopf(k, HAUT, None, 'voll', haare=False); eisenhut(k); arme(k, 'steht', lambda k, H: stange(k, H, 'fluegel', 1.18, quaste=T), pavese, c=KETTE, auf=T, schiene=STAHL2)
def sword0(k): kettenhemd(k, KETTE, .15, T); guertel(k, LED2); riemen(k, 1, LED); beine(k, GRAU, LED2, LED); kopf(k, HELL, None, None, haare=False); nasenhelm(k, STAHL, M_GOLD, True, True, .17); arme(k, 'steht', lambda k, H: schwert(k, H, .4, 'gerade', parier=GOLD), lambda k, H: halbschild(k, H, (.125, .165)), c=T, auf=KETTE, haut=HELL)
def sword1(k): kettenhemd(k, KETTE, .08, None); waffenrock33(k, W33, T, .13); beine(k, KETTE, LED2, STAHL, STAHL); mantel33(k, GRAU, .3); kopf(k, HAUT, None, 'voll', haare=False); topf33(k); arme(k, 'steht', lambda k, H: schwert(k, H, .45, 'breit', parier=GOLD), lambda k, H: kreuzschild(k, H, (.135, .175)), c=KETTE, auf=T, schiene=STAHL, beide=lambda k, s: schulter(k, s, STAHL, GOLD))
def prusse(k, c=MOOS): hemd(k, c); schoss(k, c, .14, .14, .29, 8, .05, T); guertel(k, LED2); riemen(k, 1, LED); beine(k, LEINW, LED2, FELL_BRAUN)
def archer0(k): prusse(k); fellweste(k, FELL_BRAUN); koecher(k); kopf(k, HELL, None, 'voll', haare=False); haar(k, 'lang'); pelzmuetze(k, T, FELL_BRAUN, .17); arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .38), c=MOOS, auf=T, haut=HELL, schiene=LED)
def archer1(k): steppwams(k, W33, T, .16); brust(k, kreuz_(TINTE, r=.05)); guertel(k, LED2); koecher(k); beine(k, GRAU, LED2, LED); kopf(k, HAUT, None, 'schnurr', haare=False); kapuze(k, T, True, .1); eisenhut(k); arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .42), c=T, auf=W33, schiene=LED2)
def xbow(k): kettenhemd(k, KETTE, .13, None); waffenrock33(k, GRAU, T, .17); beine(k, GRAU, LED2, LED); tasche(k, 1); ruecken_pavese(k); kopf(k, HELL, None, None, haare=False); eisenhut(k, c=STAHL); reif33(k); arme(k, 'armbrust', armbrust, None, c=KETTE, auf=T, haut=HELL)
def reif33(k, c=T):
    with k.at((0, .668, -.056), 0, 1.06, -.5): dreh(k, c, [(.083, .006), (.088, .008), (.087, .03), (.08, .032)], q(20, 10), mt(c))      # Binde um den Eisenhut
def ruecken_pavese(k):
    with k.at((0, .33, -.16), PI): schild(k, (0, 0, 0), 'eck', (.1, .15), 0, 0, W33, T, .02, None, kreuz_(TINTE, r=.065), biegung=.03, rb=.07)
def scout(k): ross(k, 0xb98a5c, 0x5a3c26, MOOS, T, .15, 0, None); satteltaschen(k, LED3, T); reiter_(k, 'zuegel', lambda k, H: horn(k, H, s=1.4), None, lambda k: (prusse_ob(k), umhang(k, T, .26)), lambda k: (kopf(k, HELL, None, None, haare=False), pelzmuetze(k, T, FELL_GRAU, .16)), LEINW, c=MOOS, auf=T, haut=HELL)
def prusse_ob(k): hemd(k, MOOS); guertel(k, LED2); riemen(k, 1, LED)
def rider0(k): ross(k, 0x6e4a30, 0x1f1612, GRAU, T, .2); reiter_(k, 'reiter', lambda k, H: stange(k, H, 'blatt', 1.06, band=T), lambda k, H: halbschild(k, H, (.12, .15), True), lambda k: (kettenhemd(k, KETTE, .2, None), hemd(k, T, 1.07, 1.1, unten=.27), guertel(k, LED2)), lambda k: (kopf(k, HELL, None, 'schnurr', haare=False), eisenhut(k)), GRAU, c=KETTE, auf=T, haut=HELL)
def rider1(k): ross(k, 0x3f2f28, 0x15100d, W33, T, .25); reiter_(k, 'reiter', lambda k, H: lanze(k, H, 'fluegel', 1.2), lambda k, H: kreuzschild(k, H, (.125, .16), True), lambda k: (kettenhemd(k, KETTE, .2, None, haube=True), hemd(k, W33, 1.07, 1.1, unten=.27), brust(k, kreuz_(TINTE, r=.055)), guertel(k, T), mantel33(k, GRAU, .28)), lambda k: (kopf(k, HAUT, None, 'voll', haare=False), nasenhelm(k, STAHL, M_GOLD, True, False, .16)), KETTE, c=KETTE, auf=T, schiene=STAHL)
def knight(k):
    """Ordensritter: weiße Pferdedecke mit schwarzen Kreuzen, geflügelter Topfhelm"""
    pferd(k, 0xe2dccf, 0xbdb5a6); decke(k, W33, T, .33, 0, .13, -.26); brustgurt(k, LED2, GOLD, T); q(1, 0) and rossstirn(k, STAHL); sattel(k)
    for s in (1, -1):
        with k.at((s * .195, .36, -.12), s * PI / 2): kreuz_(TINTE, r=.07)(k)
    reiter_(k, 'reiter', lambda k, H: lanze(k, H, 'breit', 1.3, .3, T, .26, .13), lambda k, H: kreuzschild(k, H, (.135, .175), True), lambda k: (kettenhemd(k, KETTE, .2, GOLD), hemd(k, W33, 1.08, 1.1, unten=.27), guertel(k, T), mantel33(k, W33, .34)), lambda k: (kopf(k, HAUT, None, None, haare=False), topf33(k, 'fluegel')), KETTE, c=KETTE, auf=T, schiene=STAHL, beide=lambda k, s: schulter(k, s, STAHL, GOLD))
def healer(k):
    """Priesterbruder: weiße Kutte, Stola in Spielerfarbe, Kreuz"""
    robe(k, W33, T, .0, W33, T, guertel_=TINTE); schulterkragen(k, GRAU, .155, .4, 0, T); brust(k, kreuz_(TINTE, r=.045), .43, z=.03); heilertasche(k); stiefelbeine(k, W33, LED2); kopf(k, HELL, None, 'voll', haare=False)
    with im_kopf(k): haube(k, HAAR[0], [(.073, .108), (.082, .122), (.076, .148), (.052, .164)], .085, ab=.15)
    arme(k, 'locker', lambda k, H: heilstab(k, H, .68, 'kreuz'), lambda k, H: buch(k, H, T), c=W33, auf=T, haut=HELL, schiene=None)
def bannerm(k): kettenhemd(k, KETTE, .1, None); waffenrock33(k, W33, T, .13); mantel33(k, W33, .36); beine(k, KETTE, LED2, STAHL, STAHL); kopf(k, HAUT2, None, 'voll', haare=False); topf33(k, 'kreuz'); arme(k, 'steht', lambda k, H: banner(k, H, 'zungen', .44, .5, kreuz_(TINTE, r=.14, grund=W33), kreuz_(M_GOLD, r=.06), saum=GOLD), None, c=KETTE, auf=T, schiene=STAHL)
def gunner(k): steppwams(k, GRAU, T, .18); hemd(k, T, 1.07, 1.1, unten=.3, hals=False); brust(k, kreuz_(W33, r=.05)); riemen(k, 1, LED); pulverhorn(k); beine(k, RBR, LED2, LED); kopf(k, HAUT2, None, 'voll', haare=False); eisenhut(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ), None, c=GRAU, auf=T)
def musk(k): uniformrock(k, W33, T, GOLD, 'kreuz', TINTE, weste=T, l=.1); stiefelbeine(k, GRAU, gamasche=TINTE); tasche(k, 1); kopf(k, HELL, None, 'schnurr', haare=False); haar(k, 'lang'); dreispitz(k, TINTE, W33, T, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=W33, auf=T, haut=HELL, schiene=None)
def skirm(k): prusse(k, MOOS); fellweste(k, FELL_GRAU); patronengurt(k, 1, LED); pulverhorn(k); kopf(k, HAUT, None, 'voll', haare=False); pelzmuetze(k, T, FELL_BRAUN, .2, feder=W33); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'buechse', HOLZ), None, c=MOOS, auf=T, schiene=LED)
def gren(k): waffenrock33(k, W33, T, .12, TINTE); riemen(k, 1, LED); beine(k, GRAU, LED2, LED); tasche(k, 1); mantel33(k, T, .26, W33, W33); kopf(k, HAUT2, None, None, haare=False); topf33(k); arme(k, 'wurf', granate, None, c=GRAU, auf=T, schiene=LED)
def drag(k): ross(k, 0x7a5236, 0x241812, T, W33, .2, 0, None); holster(k); reiter_(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner'), None, lambda k: (uniformrock(k, W33, T, GOLD, None, schoesse=False), lederpanzer(k, 0xcaa468), schaerpe(k, T)), lambda k: (kopf(k, HELL, None, 'schnurr', haare=False), haar(k, 'lang'), dreispitz(k, TINTE, W33, T)), GRAU, SCHWARZ, c=W33, auf=T, haut=HELL)
def keg(k): hemd(k, LEINW); schoss(k, T, .15, .138, .29, 8, .05, LEINW); guertel(k, LED2); riemen(k, 1, LED2); schuerze(k, LED3, .06, .09); beine(k, GRAU, LED2, LED); kopf(k, HAUT2, None, 'voll', haare=False); haar(k, 'glatze'); arme(k, 'fass', None, None, c=LEINW, auf=T, haut=HAUT2, schiene=LED); pulverfass(k)
def guard(k): uniformrock(k, W33, TINTE, GOLD, 'kreuz', T, kragen=T, l=.13); mantel33(k, W33, .33); stiefelbeine(k, W33, SCHWARZ, T); tasche(k, 1); kopf(k, HELL, None, None, haare=False); topf33(k, 'hoerner'); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=W33, auf=T, haut=HELL, hand=LED, schiene=STAHL)
def rep(k): feldmantel(k, GRAU, .08, GOLD, T, LED2, cape=W33); brust(k, kreuz_(TINTE, r=.035), .44, z=.05); patronengurt(k, 1); stiefelbeine(k, 0x6a6a66, LED2, LED); tornister(k, LED2, T); kopf(k, HELL, None, 'schnurr', haare=False); eisenhut(k); reif33(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, c=GRAU, auf=T, haut=HELL, schiene=None)
def cuir(k): pferd(k, 0x3a2c26, 0x15100d); decke(k, W33, T, .25, 0, .11, -.24); brustgurt(k, LED2, GOLD); holster(k); sattel(k); reiter_(k, 'zuegel', lambda k, H: schwert(k, H, .52, 'degen', an=.55), None, lambda k: (uniformrock(k, W33, T, GOLD, None, schoesse=False, revers=False), kuerass(k, STAHL, GOLD, False), brust(k, kreuz_(TINTE, r=.05), .42, z=.022), schaerpe(k, T), mantel33(k, W33, .28)), lambda k: (kopf(k, HELL, None, 'schnurr', haare=False), raupenhelm(k, STAHL, M_GOLD, 0x1d1512, T)), W33, SCHWARZ, c=W33, auf=T, haut=HELL, hand=LED, schiene=None, beide=lambda k, s: schulterband(k, s, STAHL))
def ritter(k):
    """Sondertruppe: Ordensritter zu Fuß, großer weißer Mantel, goldgekrönter Helm mit Flügeln, Langschwert"""
    kettenhemd(k, KETTE, .06, GOLD); waffenrock33(k, W33, GOLD, .1, TINTE, T); schaerpe(k, T, True); mantel33(k, W33, .41); beine(k, KETTE, LED2, STAHL, STAHL); kopf(k, HAUT, None, None, haare=False); topf33(k, 'fluegel'); arme(k, 'steht', lambda k, H: schwert(k, H, .54, 'breit', parier=GOLD), lambda k, H: kreuzschild(k, H, (.155, .205)), c=KETTE, auf=T, schiene=STAHL, beide=lambda k, s: schulter(k, s, STAHL, GOLD))
def turkopole(k):
    """Sondertruppe: Turkopole, leichter Bogenreiter mit Turbanhelm und Kaftan"""
    ross(k, 0xc9a06a, 0x4a3222, T, W33, .2, 4); reiter_(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .3), lambda k: (mantelkleid(k, T, W33, .2, .14, weste=LEINW), lamellen(k, STAHL2, W33, q(4, 3), .3, .48, False), koecher(k)), lambda k: (kopf(k, HAUT_OLIV, None, 'voll', haare=False), turban(k, W33, T, helm=STAHL)), LEINW, LED2, c=T, auf=W33, haut=HAUT_OLIV, schiene=LED)
def buechsenmeister(k):
    """Sondertruppe: Büchsenmeister mit dicker Hakenbüchse, Lederschürze und Federhut"""
    hemd(k, T); schoss(k, T, .15, .14, .29, 8, .05, W33); lederpanzer(k, LED3, LED2); schuerze(k, LED, .075, .11); guertel(k, LED2); pulverhorn(k); patronengurt(k, 1, LED2); beine(k, W33, LED2, LED); kopf(k, HAUT2, None, 'voll', haare=False); barett(k, TINTE, T, W33); arme(k, 'gewehr', hakenbuechse, None, c=W33, auf=T, haut=HAUT2, schiene=LED)
def hakenbuechse(k, H):
    gewehr(k, H, 'donner', HOLZ, M_BRONZE, M_BRONZE)
FIG = volk(u_worker_f33=worker0, u_worker_f33_1=worker1, u_spear_f33=spear0, u_spear_f33_1=spear1, u_sword_f33=sword0, u_sword_f33_1=sword1, u_archer_f33=archer0, u_archer_f33_1=archer1, u_xbow_v33=xbow, u_scout_f33=scout, u_rider_f33=rider0, u_rider_f33_1=rider1, u_knight_f33=knight, u_healer_f33=healer, u_banner_f33=bannerm, u_gunner_f33=gunner, u_musk_v33=musk, u_skirm_v33=skirm, u_gren_v33=gren, u_drag_f33=drag, u_keg_f33=keg, u_guard_v33=guard, u_rep_f33=rep, u_cuir_v33=cuir, u_f33=ritter, u_sp33a_v33=turkopole, u_sp33b_v33=buechsenmeister, reiter=('u_sp33a_v33',))
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(33, FIG)
