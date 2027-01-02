# Neuer Bildstil: Truppen der Khmer (Volk 54, Angkor): bloße Oberkörper, kurze Wickelröcke mit langer Vorderfalte, goldene Kragen, Haarknoten, Stufenhelme und Kronen, spitzbogige Langschilde, Phkak-Beil, Ehrenschirme, Ballistenelefant
#   Blender -b --factory-startup --python bannermark/blender/stilf_54.py [-- bild.png fern u_f54 …]      danach: node bannermark/tools/pack.mjs st54 sh54
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stilkit as K
from stilkit import *
from stilextra_antike import mager, leute, ohren_fest, festbeine
from stilextra_ostasien import dreh, schwarzhaar, dutt, langbogen, HAAR_OST
schwarzhaar(); S.GOLD = M_GOLD; ROTB, SAFRAN, LACK, KREME, OLIV, INDIGO, BAMB, KORB = 0x8e3326, 0xe0a035, 0x33241f, 0xf2e8d2, 0x77803f, 0x3a4058, 0xbfae5c, 0xb98a4a; HA, HB, HC = HAUT_BRAUN, HAUT_ROTBRAUN, HAUT_OLIV
K.FORMEN['bogen54'] = [(-.95, .45), (-.72, .74), (-.36, .9), (0, 1.1), (.36, .9), (.72, .74), (.95, .45), (1, 0), (1, -.5), (.92, -1), (.4, -1), (-.4, -1), (-.92, -1), (-1, -.5), (-1, 0)]
def W(f):
    """Waffe schützen: aus der Ferne darf kein Schaft wegfallen"""
    def g(k, H):
        with wichtig(k): f(k, H)
    return g
def bluete(k, r=.05, c=KREME): [platte(k, c, [(0, 0), (r * .36, r * .6), (0, r * 1.3), (-r * .36, r * .6)], .01, (0, -r * .45, .002 * i), (0, 0, -a)) for i, a in enumerate((-1.2, 1.2, -.62, .62, 0))]
def sampot(k, c=T, saum=KREME, latz=None, h=HB, y=.15, guert=M_GOLD):
    """Kurzer Wickelrock, vorn fällt eine lange gefaltete Bahn"""
    wickelrock(k, c, saum, y, .135); l = latz or saum; platte(k, l, [(-.03, .12), (.03, .12), (.045, -.05), (.05, -.085), (0, -.065), (-.05, -.085), (-.045, -.05)], .012, (.0, .175, .128), (-.14, 0, 0), m=mt(l)); guertel(k, guert)
def kragen54(k, c=M_GOLD, c2=T): schulterkragen(k, c, .145, .43, 7, c2); reif54(k)
def reif54(k): [rohr(k, M_GOLD, [(0, y, .006, r, r * .84), (0, y + .012, .006, r, r * .84)], 18, 1) for y, r in ((.385, .111),)]
def stufenhelm(k, c=M_BRONZE, n=3, busch=None, rand=M_GOLD, nacken=None, st=.045, sp=.06):
    """Bronzehelm in Lotosstufen wie die Türme von Angkor"""
    with im_kopf(k):
        P, C = [(.1, .108), (.106, .118), (.104, .135)], [rand, rand]
        for i in range(n): r = .094 * (1 - i / (n + .35)); y = .135 + st * i; P += [(r, y + .006), (r * .93, y + st * .76), (r * 1.06, y + st * .84)]; C += [tint(c, .8), c, rand]
        y = .135 + st * n; P += [(.02, y + .008), (.016, y + sp / 2), (0, y + sp)]; C += [c, rand, rand]; dreh(k, C[:len(P) - 1], P, 18, s=(1, 1, 1.03))
        [rohr(k, rand, [(s * .098, .12, .0, .018, .012), (s * .108, .075, .004, .02, .012), (s * .095, .03, .01, .004, .004)], 7, 2) for s in (1, -1)]; busch and rohr(k, busch, [(0, y + .05, 0, .012, .012), (0, y + .1, -.01, .03, .03), (0, y + .17, -.03, .004, .004)], 9, 2, mt(busch))
def mukuta(k, h=.2, c=M_GOLD, n=5):
    """Goldene Königskrone: Stirnreif und hoher Kegel aus Ringen"""
    with im_kopf(k):
        P = [(.088, .104), (.097, .108), (.1, .142), (.088, .146)]
        for i in range(n): r = .066 * (1 - i / (n + .6)); y = .15 + h * i / n; P += [(r, y), (r * 1.08, y + h / n * .45), (r * .84, y + h / n * .9)]
        dreh(k, [c, tint(c, 1.1)] * (len(P) // 2), P + [(0, .15 + h * 1.18)], 16, s=(1, 1, 1.03)); [platte(k, c, [(-.018, 0), (.018, 0), (0, .05)], .008, (math.sin(a) * .1, .135, math.cos(a) * .103), (0, a, 0)) for a in (-1.5, -.75, 0, .75, 1.5)]; kugel(k, T, (0, .125, .105), (.014, .014, .008), 8, 't')
        [rohr(k, c, [(s * .096, .115, .0, .016, .01), (s * .108, .07, .004, .02, .011), (s * .1, .02, .01, .003, .003)], 7, 2) for s in (1, -1)]
def schirm54(k, p, r=.2, h=.12, c=T, saum=M_GOLD, n=12, quasten=6):
    """Ehrenschirm: flacher Kegel mit goldenem Saum und Quasten"""
    dreh(k, [saum, saum, c, tint(c, 1.15) if c != T else T, saum], [(r * .9, -.035), (r, -.03), (r * .98, .0), (r * .5, h * .6), (.03, h), (0, h * 1.3)], n, p=p); [kugel(k, saum, (p[0] + math.sin(a) * r * .95, p[1] - .055, p[2] + math.cos(a) * r * .95), (.011, .022, .011), 5) for a in [i / quasten * TAU for i in range(quasten)]]
def lang54(k, H): schild(k, (-.045, H[1] + .01, H[2] + .055), 'bogen54', (.11, .22), farben=muster('pfahl', T, KREME, ROTB), rand=M_GOLD, wolb=.035, buckel=M_GOLD)
def rund54(r=.15, a=T, b=SAFRAN): return lambda k, H: schild(k, (-.045, H[1] - .01, H[2] + .055), 'rund', (r, r), farben=muster('sonne', a, b, ROTB), rand=LACK, wolb=.05, buckel=M_GOLD)
def phkak(k, H):
    """Phkak: schweres Blatt am langen, geschwungenen Bambusgriff"""
    x, y, z = H; P = [(x, y - .24, z - .03), (x, y, z), (x, y + .24, z - .0), (x, y + .44, z + .02), (x, y + .54, z + .09), (x, y + .55, z + .2)]
    rohr(k, 0xa8793c, [(*p, r, r) for p, r in zip(P, (.014, .016, .016, .018, .022, .026))], 9, 3, up=(1, 0, 0)); [rohr(k, c, [(x, y + t, z + .001, .021, .021), (x, y + t + .035, z + .001, .021, .021)], 9, 1, mt(c)) for t, c in ((.1, T), (.2, M_GOLD), (-.16, M_GOLD))]
    with k.at((x, y + .56, z + .17)): platte(k, STAHL, [(-.05, .02), (.05, .03), (.06, -.06), (.085, -.2), (.03, -.27), (-.035, -.14)], .018, (0, 0, 0), (0, -PI / 2, 0), wolb=.005, c2=0xf2f5f8); rohr(k, M_GOLD, [(0, -.035, -.05, .03, .02), (0, .03, -.05, .03, .02)], 8, 1)
# ---------- Fußvolk ----------
def speer(k, stufe=0):
    """Lanzenträger von Angkor: Haarband, Rock, Langschild; aufgewertet Stufenhelm, Lederharnisch und Goldkragen"""
    nackt(k, HA, None)
    if stufe: lamellen(k, 0x9a5f34, T, schurz=False); kragen54(k)
    sampot(k, T, KREME, ROTB); not stufe and (riemen(k, 1, T, .05), reif54(k)); barfuss(k, HA, None, M_GOLD); kopf(k, HA, None, None, haare=False); stufenhelm(k, busch=T) if stufe else dutt(k, T); arme(k, 'steht', W(lambda k, H: stange(k, H, 'blatt', 1.18, .33, holz=ROTB if stufe else HOLZ, quaste=SAFRAN)), lang54, c=HA, haut=HA, schiene=M_GOLD if stufe else LED2)
def langschild(k):
    """Schildkämpfer: gewaltiger Langschild, breites Schwert, geflochtene Rattanweste, Hirschhelm"""
    import contextlib; roh = k.part
    @contextlib.contextmanager
    def tief(n, p, *a, **kw):      # Gelenke etwas tiefer als bei einzelnen Männern: so sitzen sie wie beim alten Modell
        d = .05 if n.startswith('leg') else .075
        with roh(n, (p[0], p[1] - d, p[2]), *a, **kw), k.at((0, d, 0)): yield
    k.part = tief; nackt(k, HB, None); hemd(k, KORB, 1.12, 1.14, unten=.3); [rohr(k, c, [(0, y, .003, .122, .105), (0, y + .016, .003, .122, .105)], 18, 1, mt(c)) for y, c in ((.33, ROTB), (.38, T), (.43, ROTB))]; sampot(k, T, SAFRAN); barfuss(k, HB, None, M_GOLD); kopf(k, HB, None, 'schnurr', haare=False); stufenhelm(k, 0x9a5f34, 1, None, M_GOLD)
    with im_kopf(k), wichtig(k): [(rohr(k, ELFEN, [(s * .05, .18, 0, .014, .014), (s * .1, .25, -.01, .011, .011), (s * .115, .34, .0, .004, .004)], 7, 3), rohr(k, ELFEN, [(s * .095, .245, -.01, .009, .009), (s * .155, .29, .01, .003, .003)], 6, 1)) for s in (1, -1)]
    arme(k, 'steht', W(lambda k, H: schwert(k, H, .46, 'hauer', parier=M_GOLD, griff_=ROTB, an=.6)), lambda k, H: schild(k, (-.045, H[1] - .03, H[2] + .06), 'bogen54', (.14, .25), farben=muster('halb', T, ROTB, SAFRAN), rand=M_GOLD, wolb=.05, buckel=M_GOLD), c=HB, haut=HB, schiene=M_GOLD, w=1.06)
def seebogner(k, stufe=0):
    """Bogner vom Tonle Sap: Blütenband im kurzen Haar, langer Bogen; aufgewertet Brustplatte und Stufenhelm"""
    nackt(k, HA, None); sampot(k, T, KREME, SAFRAN); koecher(k, n=8)
    if stufe: schuppen(k, 0xb07a42, M_GOLD, .29, .46, 4); kragen54(k, T, M_GOLD)
    else: riemen(k, 1, SAFRAN, .06); reif54(k)
    barfuss(k, HA, None, M_GOLD); kopf(k, HA, None, None, haare=False)
    if stufe: stufenhelm(k, M_BRONZE, 2, st=.033, sp=.035)
    else:
        haar(k, 'kurz', HAAR_OST, T)
        with im_kopf(k): [kugel(k, c, (-.085 + .012 * i, .135 + .02 * (i % 2), .035 - .03 * i), (.02, .018, .02), 7) for i, c in enumerate((0xf8d0d8, 0xf0a8b8, KREME))]
    arme(k, 'bogen', pfeil, lambda k, H: langbogen(k, H, L=.38 - .05 * stufe, c=ROTB, band=T), c=HA, haut=HA, schiene=M_GOLD if stufe else LED2)
def kohker(k):
    """Armbrustschütze von Koh Ker: gesteppte Jacke, geflochtener Kappenhelm mit Spitze"""
    steppwams(k, T); guertel(k, ROTB); schoss(k, ROTB, .15, .135, .285, 6, .04, SAFRAN); koecher(k, n=7); barfuss(k, HB, None, M_GOLD); kopf(k, HB, None, 'schnurr', haare=False)
    with im_kopf(k): dreh(k, [KORB, tint(KORB, .8), KORB, tint(KORB, .8), KORB, M_GOLD], [(.125, .1), (.118, .125), (.1, .15), (.08, .175), (.045, .2), (.015, .215), (0, .26)], 18)
    arme(k, 'armbrust', armbrust, None, c=T, auf=ROTB, haut=HB, schiene=LED2)
def siedler(k, frau=0):
    """Reisbauer mit kariertem Krama-Tuch und Tragekorb; aufgewertet Händlerin mit Blüte im Haar"""
    if frau: nackt(k, HC, None, False); hemd(k, T, 1.07, 1.09, unten=.29, ); robe_ = schoss(k, SAFRAN, .0, .15, .29, 9, .04, ROTB); schaerpe(k, ROTB); riemen(k, 1, KREME, .07); barfuss(k, HC, None, M_GOLD); kopf(k, HC, None, None, haare=False); dutt(k, M_GOLD); arme(k, 'haengt', None, None, c=HC, haut=HC, schiene=M_GOLD)
    else:
        nackt(k, HB, None); sampot(k, T, KREME, KREME, guert=LED2); rohr(k, KORB, [(0, .24, -.17, .07, .055), (0, .33, -.18, .095, .075), (0, .44, -.18, .1, .08), (0, .45, -.18, .085, .065)], 12, 1); [kugel(k, 0xe8d27a, (x, .455, -.18 + z), .03, 6) for x, z in ((.04, .02), (-.04, 0), (0, -.03), (0, .035))]; riemen(k, 1, LED, .025); riemen(k, -1, LED, .025); barfuss(k, HB); kopf(k, HB, None, None, haare=False); haar(k, 'kurz', HAAR_OST)
        with im_kopf(k): [rohr(k, c, [(0, y, 0, r, r * 1.03), (0, y + .018, 0, r + .002, r * 1.03 + .002)], 20, 1, mt(c)) for y, r, c in ((.108, .09, KREME), (.126, .092, ROTB), (.144, .086, KREME))]; rohr(k, KREME, [(-.09, .12, -.02, .02, .014), (-.115, .05, -.03, .026, .012), (-.12, .0, -.03, .03, .008)], 7, 2)
        arme(k, 'haengt', None, None, c=HB, haut=HB)
def lovek(k):
    """Luntenschütze von Lovek: Seidenjacke, hoher goldener Stufenhut, Pulverhörnchen"""
    kimono(k, ROTB, M_GOLD, None, T, .15); hemd(k, T, 1.1, 1.12, unten=.3); schaerpe(k, SAFRAN); patronengurt(k, 1, LED2, 0xe6cf9a); pulverhorn(k); barfuss(k, HA, KREME, M_GOLD); kopf(k, HA, None, 'schnurr', haare=False); stufenhelm(k, ROTB, 2, None, M_GOLD); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', 0x7a3a26, M_GOLD), None, c=ROTB, auf=T, haut=HA)
def kardamom(k):
    """Jäger der Kardamomberge: Tigerfell, Zahnkette, Blattkranz, lange Büchse"""
    nackt(k, HB, None); sampot(k, OLIV, T, T, guert=LED2); fellumhang(k, 0xd98a3a, .3, True); [rohr(k, LACK, [(s * .09, y, -.155 - z, .03, .006), (s * .03, y - .02, -.165 - z, .006, .004)], 6, 1) for s in (1, -1) for y, z in ((.44, 0), (.37, .012), (.3, .02))]; pulverhorn(k); tasche(k, 1); barfuss(k, HB, None, LED); kopf(k, HB, None, 'voll', haare=False); haar(k, 'kurz', HAAR_OST, T)
    with im_kopf(k): [platte(k, (0x6f8f3c, 0x86a44a)[i % 2], [(0, 0), (.02, .04), (0, .09), (-.02, .04)], .007, (math.sin(a) * .09, .13, math.cos(a) * .09), (-.5, a, .2 * (-1) ** i)) for i in range(9) for a in [i / 9 * TAU]]
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HOLZ), None, c=HB, haut=HB, schiene=LED2)
def feuertopf(k):
    """Feuertopfwerfer: Lederschurz, zwei Töpfe am Gürtel, bronzene Schulterplatte"""
    nackt(k, HA, None); sampot(k, T, SAFRAN, None, guert=LED2); schuerze(k, 0x6a4030, .075, .11, .24, .137); riemen(k, 1, LED2, .04); [dreh(k, 0xa9502f, [(0, -.045), (.034, -.03), (.036, 0), (.018, .022), (.022, .03), (0, .032)], 9, p=(s * .135, .25, .05)) for s in (1, -1)]; barfuss(k, HA); kopf(k, HA, None, 'voll', haare=False); dutt(k, ROTB); arme(k, 'wurf', lambda k, H: topf(k, H, 0xa9502f, T, .058), None, c=HA, haut=HA, schiene=LED2, w=1.07, beide=lambda k, s: s > 0 and kugel(k, M_BRONZE, (.01, .012, 0), (.062, .05, .066), 10))
def handrohr(k):
    """Handrohrschütze: kurzes Bronzerohr mit Nagakopf am Schaft"""
    def rohr_(k, H):
        gewehr(k, H, 'buechse', HOLZ, M_GOLD)
        with k.at((H[0] + .005, H[1] + .03, H[2])):
            rohr(k, M_BRONZE, [(0, 0, .05, .036, .036), (0, 0, .3, .042, .042), (0, 0, .36, .062, .062), (0, 0, .4, .07, .07), (0, 0, .402, .046, .046)], 12, 1, up=(0, 1, 0)); scheibe(k, 0x1d1815, (0, 0, .402), .045, .002); [platte(k, M_GOLD, [(-.022, 0), (.022, 0), (0, .075)], .012, (math.sin(a) * .055, math.cos(a) * .055, .35), (0, 0, -a)) for a in (-1.1, -.55, 0, .55, 1.1)]; [kugel(k, ROTB, (s * .05, .035, .37), (.013, .013, .012), 7) for s in (1, -1)]
    nackt(k, HB, None); sampot(k, ROTB, SAFRAN, T); fellweste(k, T, .29, .0); patronengurt(k, -1, LED2, M_BRONZE); barfuss(k, HB); kopf(k, HB, None, 'schnurr', haare=False); turban(k, T, KREME, h=.7); arme(k, 'gewehr', W(rohr_), None, c=HB, haut=HB, schiene=M_BRONZE, w=1.04)
def sprenger(k):
    """Steinbrecher mit Pulverfass: Lederhaube, Lendenrock, Seilrolle"""
    nackt(k, HB, None); sampot(k, T, KREME, None, guert=LED2); riemen(k, 1, LED2, .034); barfuss(k, HB); kopf(k, HB, None, 'voll', haare=False); haar(k, 'kurz', HAAR_OST, SAFRAN); arme(k, 'fass', None, None, c=HB, haut=HB, hand=LED2, schiene=LED2, w=1.05); pulverfass(k, c=0x8e4f30, reif_=M_BRONZE)
def traeger(k):
    """Standartenträger: dreifacher Ehrenschirm über dem Banner mit Lotosblüte"""
    def f54(k, H):
        b = schaft(k, H, 1.36, .24, ROTB, .015); x, y, z = b; schirm54(k, (x, y - .05, z), .135, .07); schirm54(k, (x, y + .05, z), .095, .06, ROTB); schirm54(k, (x, y + .13, z), .07, .05, T, quasten=4); rohr(k, M_GOLD, [(x, y + .17, z, .014, .014), (x, y + .21, z, .02, .02), (x, y + .29, z, .003, .003)], 8, 2)
        w, h = .34, .62; x0, y0 = x - .02, y - .14; zz = lambda u, v: z + .02 + .025 * math.sin(u * 4 + v * 3); rohr(k, M_GOLD, [(x, y0, z + .02, .01, .01), (x0 - w - .03, y0 + .02, z + .02, .01, .01)], 6, 1, up=(0, 1, 0))
        tuch(k, T, lambda u, v: (x0 - w * u, y0 - h * v * (1 - .25 * abs(u - .5) * 0) - .09 * v * (1 - abs(2 * u - 1)), zz(u, v)), 6, 7); [(tuch(k, c, lambda u, v: (x0 - w * (a0 + (a1 - a0) * u), y0 - h * v - .09 * v * (1 - abs(2 * (a0 + (a1 - a0) * u) - 1)), zz(a0 + (a1 - a0) * u, v) + q_ * .007), 1, 7)) for a0, a1, c in ((0, .1, SAFRAN), (.9, 1, SAFRAN)) for q_ in (1, -1)]
        for q_ in (1, -1):
            with k.at((x0 - w / 2, y0 - h * .42, zz(.5, .42) + q_ * .014), 0 if q_ > 0 else PI): bluete(k, .11, KREME)
    nackt(k, HA, None); lamellen(k, M_GOLD, ROTB, schurz=False); kragen54(k, T); sampot(k, KREME, M_GOLD, T); barfuss(k, HA, None, M_GOLD); kopf(k, HA, None, None, haare=False); stufenhelm(k, M_GOLD, 3, None, ROTB); arme(k, 'steht', W(f54), None, c=HA, haut=HA, schiene=M_GOLD)
def heiler(k):
    """Heilerin eines Krankenhauses von Angkor: weißes Wickelkleid, Schulterschal, Lotosstab"""
    def stab(k, H): b = schaft(k, H, .72, .24, HOLZ, .013); [platte(k, c, [(0, 0), (.03, .05), (0, .12), (-.03, .05)], .012, tuple(b), (-.5, a, 0)) for a, c in [(i * TAU / 6, 0xf0a8b8 if i % 2 else 0xf8d0d8) for i in range(6)]]; kugel(k, LICHT, (b.x, b.y + .05, b.z), .03, 9)
    nackt(k, HC, None, False); hemd(k, WEISS, 1.07, 1.09, unten=.28); schoss(k, WEISS, .0, .15, .29, 9, .04, T); riemen(k, 1, T, .085); schaerpe(k, T); barfuss(k, HC, None, M_GOLD); kopf(k, HC, None, None, haare=False); dutt(k, WEISS)
    with im_kopf(k): [kugel(k, 0xf0a8b8 if i % 2 else 0xf8d0d8, (.08, .15 + .02 * math.cos(a), -.01 + .025 * math.sin(a)), (.014, .018, .018), 7) for i, a in enumerate((0, 1.26, 2.5, 3.8, 5.0))]
    arme(k, 'locker', stab, korb, c=HC, haut=HC, schiene=M_GOLD)
def palastwache(k):
    """Palastwache: goldener Lamellenpanzer, goldener Schirm am Rücken, Nagabüchse"""
    nackt(k, HA, None); lamellen(k, M_GOLD, ROTB, schurz=True); schoss(k, T, .12, .14, .285, 7, .05, M_GOLD); kragen54(k, T); guertel(k, ROTB); barfuss(k, HA, T, M_GOLD); kopf(k, HA, None, 'schnurr', haare=False); stufenhelm(k, M_GOLD, 2, T, ROTB)
    with wichtig(k): rohr(k, ROTB, [(-.06, .26, -.14, .012, .012), (-.09, 1.02, -.16, .011, .011)], 7, 1); schirm54(k, (-.09, .98, -.16), .2, .09, M_GOLD, T)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', ROTB, M_GOLD), None, c=HA, haut=HA, schiene=M_GOLD, beide=lambda k, s: schulterband(k, s, M_GOLD, T))
def flusswacht(k):
    """Flusswacht des Mekong: weiße Bluse, Bastgurt, Krama um den Hals, Repetierbüchse"""
    mantelkleid(k, KREME, T, .16, .14, HB, ROTB); hemd(k, T, 1.1, 1.11, unten=.34); patronengurt(k, 1, LED2); patronengurt(k, -1, LED2); rohr(k, ROTB, [(0, .485, 0, .1, .085), (0, .515, .0, .105, .09), (0, .54, 0, .08, .07)], 16, 2); [rohr(k, KREME, [(0, y, 0, .107, .092), (0, y + .008, 0, .107, .092)], 16, 1) for y in (.495, .518)]; barfuss(k, HB, INDIGO, None, LED2); kopf(k, HB, None, None, haare=False); haar(k, 'kurz', HAAR_OST, ROTB); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, c=KREME, auf=T, haut=HB)
def phkak_(k):
    """Phkak-Krieger: geölte Schultern, Goldreife, langes Hackbeil am geschwungenen Griff"""
    nackt(k, HA, None); sampot(k, ROTB, M_GOLD, T); riemen(k, 1, T, .07); riemen(k, -1, T, .07); scheibe(k, M_GOLD, (0, .41, .118), .034, .014); reif54(k); barfuss(k, HA, None, M_GOLD); kopf(k, HA, None, 'voll', haare=False); dutt(k, M_GOLD); arme(k, 'steht', W(phkak), None, c=HA, haut=HA, schiene=M_GOLD, w=1.1, beide=lambda k, s: rohr(k, M_GOLD, [(s * .012, -.045, 0, .05, .05), (s * .012, -.07, 0, .05, .05)], 10, 1))
def armbrustpaar(k):
    """Zwei Armbrustschützen: einer schießt, der andere deckt ihn mit dem Langschild und reicht Bolzen"""
    import contextlib; roh = k.part
    @contextlib.contextmanager
    def tief(n, p, *a, **kw):      # Gelenke etwas tiefer als bei einzelnen Männern: so sitzen sie wie beim alten Modell
        d = .05 if n.startswith('leg') else .075
        with roh(n, (p[0], p[1] - d, p[2]), *a, **kw), k.at((0, d, 0)): yield
    k.part = tief; nackt(k, HB, None); hemd(k, KORB, 1.1, 1.12, unten=.3); sampot(k, T, SAFRAN); koecher(k, n=8); barfuss(k, HB, None, M_GOLD); kopf(k, HB, None, 'schnurr', haare=False); stufenhelm(k, 0x9a5f34, 2); arme(k, 'armbrust', W(armbrust), None, c=HB, haut=HB, schiene=LED2)
    P = (-.3, 0, -.432); teil = k.part; k.part = lambda n, *a, **kw: teil({'leg0': 'leg2', 'leg1': 'leg3'}.get(n, n), *a, **kw)
    with k.at(P): barfuss(k, HA, None, M_GOLD)
    k.part = teil; leute(k, P, 0, lambda k: (nackt(k, HA, None), sampot(k, T, KREME, ROTB), riemen(k, 1, ROTB, .05), kopf(k, HA, None, None, haare=False), dutt(k, T)), 'steht', lambda k, H: [rohr(k, ROTB, [(H[0] + x, H[1] - .08, H[2], .007, .007), (H[0] + x * 1.6, H[1] + .2, H[2] + .02, .007, .007)], 5, 1) for x in (-.025, 0, .025)], lambda k, H: schild(k, (-.045, H[1] + .03, H[2] + .06), 'bogen54', (.125, .25), farben=muster('pfahl', T, KREME, ROTB), rand=M_GOLD, wolb=.04, buckel=M_GOLD), 1.0, 0, c=HA, haut=HA, schiene=M_GOLD)
# ---------- Reiter ----------
def ross(k, c, m, dec=T, saum=M_GOLD, stirn=False): pferd(k, c, m); decke(k, dec, saum, .17, 0, .1, -.22, quasten=ROTB); brustgurt(k, ROTB, M_GOLD, ROTB); stirn and rossstirn(k, M_GOLD); sattel(k, LED2)
def speerreiter(k, stufe=0):
    """Speerreiter: Haarknoten und Rundschild; aufgewertet Bronzeschuppen und Stufenhelm"""
    ross(k, 0x7a4a30 if not stufe else 0xb98250, 0x1f1612, T, KREME if not stufe else M_GOLD); reitbeine(k, ROTB if stufe else KREME, HA)
    with sitz(k): nackt(k, HA, None); schoss(k, T, .2, .135, .285, 6, .03, SAFRAN); stufe and (schuppen(k, 0xb07a42, M_GOLD, .29, .46, 4), kragen54(k, T)); stufe or (riemen(k, 1, T, .07), reif54(k)); guertel(k, M_GOLD); kopf(k, HA, None, None, haare=False); stufenhelm(k, M_BRONZE, 2, ROTB) if stufe else dutt(k, T)
    arme_reiter(k, 'reiter', W(lambda k, H: stange(k, H, 'blatt', 1.15, .34, holz=ROTB, quaste=SAFRAN)), rund54(.135), c=HA, haut=HA, schiene=M_GOLD)
def gottkoenig(k):
    """Leibreiter des Gottkönigs: Schimmel, hohe goldene Krone, heiliges Schwert, Ehrenschirm"""
    ross(k, 0xeae2d4, 0xc8bba8, T, M_GOLD, True); reitbeine(k, ROTB, HC, M_GOLD)
    with sitz(k):
        nackt(k, HC, None); lamellen(k, M_GOLD, T, schurz=False); kragen54(k, ROTB); schoss(k, ROTB, .19, .14, .285, 7, .04, M_GOLD); umhang(k, T, .3); kopf(k, HC, None, 'schnurr', haare=False); mukuta(k, .19)
        with wichtig(k): rohr(k, M_GOLD, [(.06, .28, -.15, .011, .011), (.09, 1.0, -.19, .011, .011)], 7, 1); schirm54(k, (.09, .98, -.19), .21, .1)
    arme_reiter(k, 'reiter', W(lambda k, H: schwert(k, H, .56, 'gerade', parier=M_GOLD, griff_=ROTB, an=.45)), lambda k, H: schild(k, (-.045, H[1] + .0, H[2] + .055), 'bogen54', (.1, .17), farben=muster('pfahl', T, M_GOLD, ROTB), rand=M_GOLD, wolb=.03, buckel=M_GOLD), c=HC, haut=HC, schiene=M_GOLD, beide=lambda k, s: schulterband(k, s, M_GOLD, ROTB))
def spaeher(k):
    """Kundschafter: Krama-Tuch, nackter Oberkörper, Büffelhorn"""
    pferd(k, 0xcaa070, 0x3a2418); decke(k, T, SAFRAN, .15); satteltaschen(k); sattel(k, LED2); reitbeine(k, OLIV, HB)
    with sitz(k): nackt(k, HB, None); schoss(k, OLIV, .2, .135, .285, 6, .03); riemen(k, 1, T, .07); guertel(k, LED2); kopf(k, HB, None, None, haare=False); turban(k, KREME, T, h=.65)
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, LACK, M_GOLD, 1.3), None, c=HB, haut=HB, schiene=M_GOLD)
def battambang(k):
    """Karabinier aus Battambang: ärmellose Seidenjacke, rotes Tuch, kurze Büchse"""
    ross(k, 0x5a3a2c, 0x1a1210, T, SAFRAN); holster(k); reitbeine(k, INDIGO, LED2)
    with sitz(k): mantelkleid(k, T, M_GOLD, .19, .146, KREME, ROTB); patronengurt(k); kopf(k, HA, None, 'schnurr', haare=False); stufenhelm(k, INDIGO, 1, ROTB, M_GOLD)
    arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner', HOLZ2, M_GOLD), None, c=KREME, auf=ROTB, haut=HA)
def tempelreiter(k):
    """Tempelreiter: Bronzelamellen an Mann und Pferd, hoher Stufenhelm, schweres Hackschwert"""
    pferd(k, 0x3a2c28, 0x120d0c); panzerdecke(k, M_BRONZE, 0xa9683a); decke(k, T, M_GOLD, .16, 0, .1, -.2, quasten=ROTB); rossstirn(k, M_GOLD); sattel(k, LED2); reitbeine(k, ROTB, LACK, M_BRONZE)
    with sitz(k): hemd(k, ROTB); schoss(k, ROTB, .2, .14, .285, 6, .03, M_GOLD); lamellen(k, M_BRONZE, T, schurz=False); kragen54(k, T); kopf(k, HA, None, 'voll', haare=False); stufenhelm(k, M_BRONZE, 3, T)
    arme_reiter(k, 'reiter', W(lambda k, H: schwert(k, H, .56, 'hauer', parier=M_GOLD, griff_=ROTB, an=.4)), None, c=ROTB, auf=M_BRONZE, haut=HA, schiene=M_BRONZE, beide=lambda k, s: schulterband(k, s, M_BRONZE, T))
# ---------- Ballistenelefant: Lenker und Turm fest, Ohren am Kopf, armR und armL gehören dem Schützen hinten ----------
def haken(k, H): rohr(k, HOLZ2, [(H[0], H[1] - .1, H[2] - .01, .011, .011), (H[0], H[1] + .32, H[2] + .08, .01, .01)], 6, 1); rohr(k, M_GOLD, [(H[0], H[1] + .3, H[2] + .075, .014, .014), (H[0], H[1] + .38, H[2] + .1, .012, .012), (H[0], H[1] + .39, H[2] + .16, .009, .009), (H[0], H[1] + .34, H[2] + .18, .003, .003)], 6, 2)
def ballistenelefant(k):
    """Ballistenelefant wie auf den Reliefs des Bayon: Doppelarmbrust auf der Plattform, Lenker mit Haken, dreistufiger Ehrenschirm"""
    elefant(k, 0x857c78, T, M_GOLD, stirn=M_GOLD); ohren_fest(k)
    for s in (1, -1): strang(k, M_GOLD, [(s * .36, 1.25, .36), (s * .3, .98, .56), (0, .84, .66)], .014, 6); scheibe(k, ROTB, (s * .31, .99, .57), .05, .012, 0, s * .6)
    # Plattform mit Nagageländer
    [rohr(k, ROTB, [(x, 1.47, -.72, .03, .03), (x, 1.47, .24, .03, .03)], 7, 1, up=(0, 1, 0)) for x in (.2, -.2)]; platte(k, 0x9a6238, [(-.33, -.48), (.33, -.48), (.33, .48), (-.33, .48)], .05, (0, 1.505, -.24), (PI / 2, 0, 0))
    for s in (1, -1):
        rohr(k, M_GOLD, [(s * .31, 1.68, -.7, .02, .02), (s * .32, 1.66, -.2, .022, .022), (s * .33, 1.66, .18, .025, .025), (s * .35, 1.72, .27, .028, .028), (s * .36, 1.82, .29, .02, .02)], 8, 3, up=(1, 0, 0)); [rohr(k, ROTB, [(s * .31, 1.5, z, .016, .016), (s * .315, 1.67, z, .016, .016)], 6, 1) for z in (-.66, -.24, .16)]
        [platte(k, M_GOLD, [(-.02, 0), (.02, 0), (0, .1)], .014, (s * .36, 1.79, .29), (0, 0, -a)) for a in (-.9, -.45, 0, .45, .9)]; platte(k, T, [(-.38, 0), (.38, 0), (.38, -.26), (.19, -.34), (0, -.26), (-.19, -.34), (-.38, -.26)], .014, (s * .36, 1.5, -.25), (-s * .12 * 0, s * PI / 2, 0), m='t')
    # Doppelarmbrust auf dem Bock
    with wichtig(k):
        rohr(k, ROTB, [(0, 1.5, -.05, .05, .05), (0, 1.72, -.05, .035, .035)], 8, 1); platte(k, 0x7a4a2e, [(-.035, -.45), (.035, -.45), (.035, .42), (-.035, .42)], .05, (0, 1.76, -.05), (PI / 2, 0, 0))
        for z, w in ((.22, .46), (-.1, .36)): rohr(k, BAMB, [(-w, 1.79, z - .2, .009, .009), (-w * .62, 1.79, z - .05, .019, .017), (0, 1.79, z + .03, .028, .024), (w * .62, 1.79, z - .05, .019, .017), (w, 1.79, z - .2, .009, .009)], 8, 4, 'v', up=(0, 1, 0)); [rohr(k, 0xf2ead6, [(s * w, 1.79, z - .2, .005, .005), (0, 1.8, z - .26, .005, .005)], 4, 1, up=(0, 1, 0)) for s in (1, -1)]
        rohr(k, ROTB, [(0, 1.815, -.4, .012, .012), (0, 1.815, .4, .012, .012)], 6, 1, up=(0, 1, 0)); platte(k, STAHL, [(-.035, 0), (.035, 0), (0, .12)], .016, (0, 1.815, .39), (PI / 2, 0, 0))
        # Ehrenschirm
        rohr(k, M_GOLD, [(-.24, 1.5, -.6, .017, .017), (-.22, 2.62, -.62, .014, .014)], 7, 1); schirm54(k, (-.22, 2.35, -.62), .33, .12, T, n=14, quasten=10); schirm54(k, (-.22, 2.49, -.62), .23, .1, ROTB, quasten=8); schirm54(k, (-.22, 2.61, -.62), .14, .09, T, quasten=6)
    # Lenker im Nacken
    with k.at((0, 1.3, .44)): [(rohr(k, KREME, [(s * .05, .25, 0, .055, .055), (s * .17, .22, .09, .052, .052), (s * .235, .1, .14, .04, .042)], 9, 2, 'v'), rohr(k, HB, [(s * .232, .12, .14, .036, .036), (s * .245, -.05, .12, .028, .03), (s * .25, -.1, .16, .03, .022), (s * .25, -.11, .2, .012, .012)], 8, 1, 'v')) for s in (1, -1)]
    leute(k, (0, 1.53, .44), 0, lambda k: (nackt(k, HB, None), schoss(k, KREME, .2, .13, .29, 7, .05, T), riemen(k, 1, T, .06), guertel(k, M_GOLD), kopf(k, HB, None, None, haare=False), dutt(k, T)), 'locker', haken, None, .92, c=HB, haut=HB, schiene=M_GOLD)
    with k.at((0, 1.53, -.56), 0, .85): festbeine(k, HA, HA)
    leute(k, (0, 1.53, -.56), 0, lambda k: (nackt(k, HA, None), schuppen(k, 0xb07a42, M_GOLD, .29, .46, 4), sampot(k, T, SAFRAN), kopf(k, HA, None, 'schnurr', haare=False), stufenhelm(k, M_BRONZE, 2, T)), 'fass', None, None, .85, 0, lebend='RL', c=HA, haut=HA, schiene=M_GOLD)
FIG = volk((), u_spear_f54=speer, u_spear_f54_1=lambda k: speer(k, 1), u_sword_f54=langschild, u_archer_f54=seebogner, u_archer_f54_1=lambda k: seebogner(k, 1), u_xbow_v54=kohker, u_worker_f54=siedler, u_worker_f54_1=lambda k: siedler(k, 1), u_knight_f54=gottkoenig, u_rider_f54=speerreiter, u_rider_f54_1=lambda k: speerreiter(k, 1), u_scout_f54=spaeher, u_drag_f54=battambang, u_cuir_v54=tempelreiter,
    u_musk_v54=lovek, u_skirm_v54=kardamom, u_gunner_f54=handrohr, u_gren_v54=feuertopf, u_keg_f54=sprenger, u_banner_f54=traeger, u_healer_f54=heiler, u_guard_v54=palastwache, u_rep_f54=flusswacht, u_f54=ballistenelefant, u_sp54a_v54=phkak_, u_sp54b_v54=armbrustpaar)
FIG = {n: mager(f) for n, f in FIG.items()}
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(54, FIG)
