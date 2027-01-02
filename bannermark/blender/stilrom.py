# Neuer Bildstil: Truppen der Römer (Volk 8), gebaut mit den Werkzeugen aus stil.py (Körper, Köpfe, Arme, Pferde).
#   Blender -b --factory-startup --python bannermark/blender/stilrom.py      danach: node bannermark/tools/pack.mjs st8 sh8
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
S.GOLD = M_GOLD      # Schnallen und Borten aus stil.py glänzen auch
def rom_arme(k, waffe, schild, sch=None, sitz=0., z=0., w=1., **kw):
    """Kurzer Ärmel in Spielerfarbe, nackter Unterarm, Lederband"""
    with k.part('armR', (SX * w, SHO + sitz, z)): waffe(k, arm(k, 1, ER, HR, **kw)); sch and sch(k, 1)
    with k.part('armL', (-SX * w, SHO + sitz, z)): schild(k, arm(k, -1, EL, HL if not sitz else (-.05, -.16, .11), **kw)); sch and sch(k, -1)
# ---------- Gesichter: Das Spiel zeigt jedem Mann genau eine der Haargruppen 1–3 (HAAR[1:]), so hat ein Drittel Bart, eines kräftige Brauen und zwei eigene Stirnfransen ----------
def bartform(k, c, form):
    z = lambda t, h: 1 + .07 * math.cos(h * 10 + t * 2); g = (1.0, .72)
    if form != 'kinn': [rohr(k, c, [(0, .0605, .0815, .009, .006), (s * .022, .057, .0785, .0095, .0065), (s * .044, .046, .062, .003, .003)], 6, q(2, 1), 'v', g) for s in (1, -1)]
    if form == 'kurz': rohr(k, c, [(0, .056, .024, .0655, .044), (0, .036, .032, .0625, .0475), (0, .017, .036, .05, .038), (0, .006, .038, .02, .016)], 14, 1, 'v', g, fold=z)
    if form == 'voll': rohr(k, c, [(0, .064, .027, .066, .044), (0, .038, .035, .065, .048), (0, .01, .042, .053, .041), (0, -.02, .05, .032, .027), (0, -.04, .054, .008, .007)], 16, q(2, 1), 'v', g, fold=z)
def gesicht(k, haut=HAUT, baerte={}, nase=None, stirn=True):
    """Rasierter Kopf; baerte = {Gruppe 1–3: kurz | voll | schnurr}, nase = adler | breit, stirn = kurze Stirnfransen, je Gruppe anders gekämmt"""
    kopf(k, haut, None, None, haare=False)
    with im_kopf(k):
        if nase == 'adler': rohr(k, tint(haut, 1.03), [(0, .112, .072, .007, .006), (0, .096, .09, .0095, .009), (0, .077, .094, .0105, .009), (0, .066, .083, .007, .006)], 6, 1)
        if nase == 'breit': rohr(k, tint(haut, 1.03), [(-.021, .071, .08, .006, .006), (0, .074, .0915, .0125, .0115), (.021, .071, .08, .006, .006)], 6, 1)
        for g, form in baerte.items(): bartform(k, tint(HAAR[g], .8 if form == 'kurz' else 1), form)
        if not FEIN[0]: return
        for s in (1, -1):      # kräftige Brauen für ein Drittel
            rohr(k, HAAR[1], [(s * .008, .1145, .0795, .005, .0055), (s * .03, .118, .0765, .007, .0065), (s * .052, .111, .058, .004, .004)], 5, 1)
        if stirn:
            for g, X, kipp in ((1, (-.03, 0, .03), 0), (2, (-.046, -.02, .006), .016)):
                for x in X: z0 = .0925 - 8 * x * x; rohr(k, HAAR[g], [(x, .131, z0 - .008, .0165, .006), (x + kipp, .1045, z0 - .001, .004, .0025)], 4, 1)
def loewenkopf(k):
    """Löwenschädel über dem Helm: lange kantige Schnauze, Mähne als Kranz ums Gesicht, runde Ohren seitlich, Fangzähne über der Stirn des Mannes"""
    c, hell, M, M2 = 0xd09a4a, 0xecd6a4, 0x7a4320, 0x93552a
    with im_kopf(k), wichtig(k):
        rohr(k, M, [(0, .0, -.085, .085, .035), (0, .08, -.07, .108, .06), (0, .16, -.05, .1, .066), (0, .222, -.03, .05, .04)], q(14, 7), q(2, 1), 'v', (.8, 1.05))
        n = q(13, 6)      # Mähnenkranz, zwei versetzte Lagen
        for lage in range(q(2, 1)):
            for i in range(n):
                a = PI * 1.72 * ((i + .5 * lage) / (n - 1 + .5) - .5); sx, cy = math.sin(a), math.cos(a); l = (.062, .05)[lage] * (1 + .14 * math.cos(i * 2.4)); R0 = (.08, .068)[lage]; z = (.0, .032)[lage]
                rohr(k, (M, M2)[(i + lage) % 2], [(sx * R0, .125 + cy * (R0 + .012), z, .023, .018), (sx * (R0 + l * .55), .125 + cy * (R0 + .012 + l * .55), z - .012, .018, .013), (sx * (R0 + l), .125 + cy * (R0 + .012 + l) - .012, z - .04, .002, .002)], q(5, 4), 1, 'v', (.85, 1.15))
        rohr(k, c, [(0, .16, -.02, .06, .04), (0, .176, .03, .07, .046), (0, .178, .075, .058, .04), (0, .164, .115, .04, .031), (0, .158, .165, .039, .03), (0, .154, .192, .03, .022), (0, .153, .2, .008, .006)], q(14, 8), q(2, 1), 'v', (.92, 1.08), up=(0, 1, 0))
        [kugel(k, hell, (s * .02, .144, .178), (.024, .019, .027), q(9, 6)) for s in (1, -1)]; platte(k, 0x1c1512, [(-.019, .009), (0, -.011), (.019, .009), (.01, .014), (-.01, .014)], .012, (0, .165, .2), (-.5, 0, 0))
        for s in (1, -1):
            kugel(k, c, (s * .082, .222, .012), (.023, .024, .012), q(9, 6)); q(1, 0) and kugel(k, 0x8a5a3a, (s * .082, .222, .0215), (.0135, .0145, .005), 7)
            kugel(k, 0xf0c040, (s * .036, .2, .092), (.011, .009, .009), q(8, 5)); kugel(k, 0x150e0a, (s * .0365, .201, .0995), (.0055, .0065, .004), 6); q(1, 0) and rohr(k, tint(c, .7), [(s * .012, .205, .1, .006, .006), (s * .034, .2165, .09, .008, .008), (s * .056, .207, .07, .003, .003)], 6, 1)
            for x, z, l in q(((.027, .182, .042), (.037, .155, .02), (.039, .135, .018), (.041, .115, .016)), ((.027, .182, .045),)): rohr(k, 0xfaf4e4, [(s * x, .139, z, .0078, .0078), (s * x, .139 - l, z + .003, .001, .001)], 5, 1)
    [rohr(k, c, [(s * .085, .53, -.03, .034, .024), (s * .092, .5, .045, .03, .02), (s * .06, .44, .1, .026, .013), (s * .056, .4, .108, .03, .012)], 9, 2) for s in (1, -1)]
# ---------- Truppen ----------
def legionaer(k):
    waffenrock(k); schienen(k); streifen(k); guertel(k); halstuch(k); gesicht(k, HAUT, {2: 'kurz'}); galea(k, STAHL, GOLD, T); sandalen(k)
    rom_arme(k, lambda k, H: gladius(k, H), lambda k, H: scutum(k, (-.045, H[1] - .01, H[2] + .06)), lambda k, s: schulterband(k, s), w=1.03)
def princeps(k, stufe=0):
    """Bronzepanzer, Querbusch, Mantel"""
    h = HAUT2 if stufe else 0xd6956a; waffenrock(k, saum=GOLD); muskel(k, GOLD if stufe else BRONZE); streifen(k, WEISS, GOLD); guertel(k, ROT); halstuch(k, WEISS); gesicht(k, h, {3: 'kurz'} if not stufe else {1: 'kurz'}, 'adler'); galea(k, GOLD if stufe else STAHL, BRONZE2 if stufe else GOLD, T, True); umhang(k, T, .36, kragen=False, w=.11, off=.02); sandalen(k, h, GOLD if stufe else BRONZE)
    rom_arme(k, lambda k, H: gladius(k, H, .31), lambda k, H: scutum(k, (-.045, H[1] - .005, H[2] + .055), .86, .205, -.34), lambda k, s: schulter(k, s, GOLD if stufe else BRONZE, WEISS), w=1.03, haut=h)
def triarier(k):
    """Veteran mit Kettenhemd, Ovalschild und langer Stoßlanze"""
    waffenrock(k, saum=WEISS); fold = lambda t, h: 1 + (1 - t) * .05 * math.cos(h * 12); rohr(k, KETTE, [(0, .205, .003, .124, .108), (0, .235, .002, .112, .097), (0, .27, 0, .101, .087)], 30, 2, 'v', (.6, .95), fold=fold); rohr(k, KETTE, [(0, y, z, a * 1.06, b * 1.08) for y, a, b, z in S.RUMPF[:-1]] + [(0, .518, -.004, .07, .06)], 24, 3, 'v', (.72, 1.12)); guertel(k); riemen(k, -1); halstuch(k, T); [dreh(k, GOLD, [(.021, 0), (.021, .007), (.01, .012), (0, .013)], 12, p=(x, y, rad(y)[1] * 1.08 + .002), r=(PI / 2 - .1, x * 4, 0)) for x, y in ((-.045, .43), (.045, .43), (.045, .375))]
    gesicht(k, HAUT2, {1: 'voll', 3: 'kurz'}, 'breit'); galea(k, BRONZE, GOLD, None, federn=True); sandalen(k, HAUT2, BRONZE); rom_arme(k, lambda k, H: hasta(k, H), lambda k, H: scutum(k, (-.045, H[1] - .005, H[2] + .055), .92, .235, -.32, oval=True), lambda k, s: schulter(k, s, KETTE, LED), haut=HAUT2)
def sagittarius(k, stufe=0):
    """Bogenschütze aus dem Osten: langer Rock, Schuppenhemd, Spitzhelm, Reflexbogen"""
    c, c2 = (EISEN, STAHL) if stufe else (BRONZE, tint(BRONZE, 1.18)); waffenrock(k, saum=GOLD); rohr(k, T, [(0, .135, .004, .143, .124), (0, .18, .004, .128, .112), (0, .22, .003, .112, .098)], 30, 2, 't', (.6, .85), fold=lambda t, h: 1 + (1 - t) * .07 * math.cos(h * 8)); rohr(k, GOLD, [(0, .132, .004, .1455, .1265), (0, .146, .004, .1405, .122)], 30, 1, fold=lambda t, h: 1 + .07 * math.cos(h * 8)); schuppen(k, c, c2, .262, .47, 5); guertel(k, ROT); riemen(k, 1); halstuch(k, WEISS); kopf(k, HAUT_OLIV, None, 'voll', haare=False); spitzhelm(k, STAHL, GOLD, bool(stufe)); beine(k, 0xd9c79c, LED2, LED3); koecher(k)
    with k.part('armR', (SX, SHO, 0)): H = arm(k, 1, (.07, -.095, -.02), (-.04, -.06, .11), c=WEISS, auf=T, haut=HAUT_OLIV); rohr(k, HOLZ, [(H[0] + .01, H[1], H[2] - .03, .005, .005), (H[0] - .2, H[1] + .014, H[2] + .28, .005, .005)], 6, 1); stufe and schulter(k, 1, EISEN)
    with k.part('armL', (-SX, SHO, 0)):
        H = arm(k, -1, (-.04, -.065, .1), (-.006, -.05, .225), c=WEISS, auf=T, haut=HAUT_OLIV); stufe and schulter(k, -1, EISEN)
        with k.at(H, 0, 1, 0, .2): rohr(k, ROT, [(0, -.31, .0, .006, .006), (0, -.285, -.055, .009, .008), (0, -.2, -.055, .0155, .012), (0, -.1, .012, .0165, .0135), (0, 0, -.006, .0145, .0145), (0, .1, .012, .0165, .0135), (0, .2, -.055, .0155, .012), (0, .285, -.055, .009, .008), (0, .31, .0, .006, .006)], 9, 3, up=(1, 0, 0)); rohr(k, WEISS, [(0, -.285, -.06, .0028, .0028), (0, .285, -.06, .0028, .0028)], 5, 1, up=(1, 0, 0)); [kugel(k, GOLD, (0, e * .31, .004), .011, 8) for e in (1, -1)]; rohr(k, GOLD, [(0, -.032, -.004, .018, .018), (0, .032, -.004, .018, .018)], 9, 1, up=(1, 0, 0))
def arcuballist(k):
    """Armbruster der späten Legion: Lederpanzer, Kapuzenmantel, schlichter Bronzehelm"""
    waffenrock(k); rohr(k, LED, [(0, y, z, a * 1.05, b * 1.07) for y, a, b, z in S.RUMPF[:-1]] + [(0, .516, -.004, .074, .062)], 22, 3, 'v', (.72, 1.1)); q(1, 0) and [reif(k, tint(LED, .7), y, y + .014, 1.065, 1.09, .001) for y in (.33, .385, .44)]; streifen(k, LED3, LED2, l=.042); guertel(k); riemen(k, 1); halstuch(k, WEISS); gesicht(k, HAUT, {1: 'kurz', 3: 'schnurr'}, 'breit'); galea(k, BRONZE, BRONZE2); umhang(k, 0x7d5a3a, .34, w=.114); sandalen(k, hose=0x8a4a34); tasche(k, 1)
    kw = dict(c=T, auf=WEISS); rechts(k, armbrust, H=(.0, -.15, .12), **kw); links(k, None, E=(-.045, -.12, .03), H=(.045, -.14, .185), **kw)
def siedler(k, frau=0):
    if frau:
        rumpf(k, WEISS, kragen=None, offen=False, rock=False, guertel=None); rohr(k, T, [(0, .07, .004, .135, .12), (0, .13, .004, .124, .11), (0, .2, .003, .108, .096), (0, .27, 0, .095, .082)], 30, 3, 't', (.66, 1.), fold=lambda t, h: 1 + (1 - t) * .075 * math.cos(h * 9)); rohr(k, GOLD, [(0, .066, .004, .1385, .1235), (0, .082, .004, .1345, .1195)], 30, 1, fold=lambda t, h: 1 + .072 * math.cos(h * 9)); guertel_ = rohr(k, GOLD, [(0, .264, 0, .102, .088), (0, .27, 0, .106, .092), (0, .284, 0, .106, .092), (0, .29, 0, .102, .088)], 20, 1)
        for i in range(q(4, 2)): o = i * .024 * q(1, 2); rohr(k, T, [(-.088, .5 - o * .2, .0, .016, .02), (-.066, .478 - o * .5, .072, .014, .018), (0, .41 - o * .6, .098, .014, .018), (.066, .34 - o * .6, .078, .014, .018), (.104, .3 - o * .5, .02, .014, .018)], 8, 3, 't', (1.1, .8))
        kopf(k, HAUT, ROTB, None); rohr(k, HAAR[0], [(0, .6, -.075, .035, .03), (0, .625, -.115, .042, .038), (0, .63, -.15, .03, .028), (0, .63, -.168, .006, .006)], 14, 3, fold=lambda t, h: 1 + .08 * math.cos(h * 6 + t * 7))
        with im_kopf(k): rohr(k, HAAR[0], [(-.066, .1, .04, .014, .014), (-.04, .145, .052, .02, .018), (0, .157, .056, .018, .018), (.04, .145, .052, .02, .018), (.066, .1, .04, .014, .014)], 10, 3, up=(0, 0, 1), fold=lambda t, h: 1 + .1 * math.cos(t * 40)); rohr(k, GOLD, [(-.079, .112, .0, .005, .007), (-.05, .162, .016, .005, .007), (0, .18, .022, .005, .007), (.05, .162, .016, .005, .007), (.079, .112, .0, .005, .007)], 7, 2)
    else:
        waffenrock(k, saum=WEISS, kragen=WEISS); guertel(k); platte(k, LED3, [(-.066, -.11), (.066, -.11), (.055, .12), (-.055, .12)], .012, (0, .24, .113), (-.16, 0, 0)); gesicht(k, HAUT2, {1: 'kurz', 2: 'voll'}, 'breit')
        with im_kopf(k): rohr(k, HAAR[0], [(0, .112, -.004, .076, .076), (0, .14, -.006, .072, .073), (0, .166, -.006, .05, .052), (0, .176, -.006, .01, .01)], 20, 2, 'v', (.9, 1.12), fold=lambda t, h: 1 + .05 * math.cos(h * 9 + t * 5)); dreh(k, WEISS, [(.075, .115), (.081, .118), (.081, .133), (.075, .137)], 20)
    sandalen(k, HAUT if frau else HAUT2)
    for s, n in ((1, 'armR'), (-1, 'armL')):
        with k.part(n, (s * SX, SHO, 0)): arm(k, s, (s * .035, -.105, .0), (s * .01, -.21, .045), c=WEISS if frau else T, auf=GOLD if frau else WEISS, haut=HAUT if frau else HAUT2, schiene=None)
def kataphrakt(k):
    pferd(k, 0x4a3226, 0x241710, True); panzerdecke(k, BRONZE, tint(BRONZE, 1.28)); rossstirn(k, BRONZE); sattel(k, ROT)
    with k.at((0, 0, SZ)):
        with k.at((0, DY, 0)): schuppen(k, STAHL, tint(STAHL, 1.15), .262, .5, q(6, 3), 1.07); rohr(k, T, [(0, .2 + .03, 0, .138, .122), (0, .285, 0, .106, .092)], 30, 2, 't', (.7, 1), fold=lambda t, h: 1 + (1 - t) * .06 * math.cos(h * 9)); guertel(k, ROT); halstuch(k, T); kopf(k, HAUT, None, None, haare=False); maske(k); galea(k, STAHL, GOLD, T); umhang(k, T, .33, kragen=False, w=.11, off=.02)
    reitbeine(k, EISEN, STAHL, STAHL); sch = lambda k, s: schulterband(k, s, STAHL)
    with k.part('armR', (SX * 1.03, SHO + DY, SZ)):
        H = arm(k, 1, (.045, -.115, .0), (.045, -.15, .125), c=EISEN, auf=GOLD, haut=EISEN, hand=LED, schiene=STAHL); a, b = Vector((H[0], H[1] - .3, H[2] - .034)), Vector((H[0], H[1] + .8, H[2] + .088)); rohr(k, HOLZ, [(*a, .015, .015), (*b, .0135, .0135)], 9, 1)
        with k.at(tuple(b), 0, 1, .11), wichtig(k): dreh(k, GOLD, [(.014, -.05), (.02, -.045), (.017, .01), (.01, .03)], 10); platte(k, STAHL, [(0, .2), (-.027, .06), (-.014, .012), (.014, .012), (.027, .06)], .015, wolb=.005, c2=0xf2f5f8); rohr(k, T, [(.0, -.06, -.014, .004, .008), (.0, -.075, -.07, .004, .032), (0, -.08, -.14, .004, .026), (0, -.1, -.21, .003, .006)], 8, 3, 't', (1.05, .75), up=(0, 1, 0))
        sch(k, 1)
    with k.part('armL', (-SX * 1.03, SHO + DY, SZ)): H = arm(k, -1, (-.05, -.115, .0), (-.055, -.16, .11), c=EISEN, auf=GOLD, haut=EISEN, hand=LED, schiene=STAHL); scutum(k, (-.11, -.13, .09), .9, .15, -1.1, -.08, .125, True); sch(k, -1)
def eques(k, stufe=0):
    c = GOLD if stufe else STAHL; pferd(k, 0xb9814a, 0x3c2416); rohr(k, T, [(0, .47, -.19, .124, .1), (0, .472, -.12, .131, .107), (0, .47, .03, .129, .107), (0, .47, .1, .123, .1)], 18, 1, 't', (.75, 1.), up=(0, 1, 0)); [rohr(k, GOLD, [(0, .47, z, .1275, .1045), (0, .47, z + .014, .1285, .1055)], 18, 1, up=(0, 1, 0)) for z in (-.195, .09)]; sattel(k); rohr(k, LED2, [(0, .44, .2, .113, .125), (0, .443, .222, .108, .12)], 18, 1, up=(0, 1, 0)); [dreh(k, GOLD, [(.019, 0), (.019, .007), (0, .012)], 10, p=(x, .43 - abs(x) * .0, .318 - abs(x) * 1.0), r=(PI / 2, x * 9, 0)) for x in (-.06, 0, .06)]
    with k.at((0, 0, SZ)), k.at((0, DY, 0)):
        rumpf(k, T, rock=False, kragen=None, offen=False, guertel=None); (muskel(k, BRONZE) if stufe else rohr(k, KETTE, [(0, y, z, a * 1.06, b * 1.08) for y, a, b, z in S.RUMPF[:-1]] + [(0, .518, -.004, .07, .06)], 24, 3, 'v', (.72, 1.12))); rohr(k, T if stufe else KETTE, [(0, .222, 0, .134, .118), (0, .285, 0, .104, .09)], 30, 2, 't' if stufe else 'v', (.68, 1), fold=lambda t, h: 1 + (1 - t) * .06 * math.cos(h * 9)); guertel(k); halstuch(k); gesicht(k, HAUT, {3: 'kurz'} if not stufe else {2: 'kurz'}, 'adler' if stufe else None); galea(k, c, BRONZE2 if stufe else GOLD, T); umhang(k, T, .3, kragen=False, w=.108, off=.02)
    reitbeine(k, HAUT, LED2); rom_arme(k, lambda k, H: speer(k, H), lambda k, H: scutum(k, (-.1, -.135, .095), .95, .165, -1.0, -.08, .13, True), (lambda k, s: schulter(k, s, BRONZE)) if stufe else None, DY, SZ)
# ---------- Phase 2: Banner, Feuerwaffen, Heiler, Spezialtruppen ----------
DUNKEL = 0x3b3944
def adler(k):
    """Goldener Adler auf der Stange"""
    dreh(k, GOLD, [(.016, -.02), (.034, -.012), (.03, .01), (.014, .016)], 12); kugel(k, GOLD, (0, .055, 0), (.024, .038, .022), 10); kugel(k, GOLD, (0, .1, .012), .018, 9); rohr(k, GOLD, [(0, .1, .024, .008, .008), (0, .092, .042, .002, .003)], 5, 1)
    if not FEIN[0]: platte(k, GOLD, [(0, .0), (.1, .085), (0, .05), (-.1, .085)], .013); return
    for s in (1, -1): platte(k, GOLD, [(0, -.03), (.03, -.02), (.06, -.005), (.085, .03), (.1, .085), (.065, .08), (.035, .06), (0, .03)] if s > 0 else [(0, -.03), (0, .03), (-.035, .06), (-.065, .08), (-.1, .085), (-.085, .03), (-.06, -.005), (-.03, -.02)], .013, (s * .012, .06, -.006), (0, -s * .25, 0), wolb=.005)
def kranz(k):
    """Goldener Lorbeerkranz um einen Stern, fern nur der Stern"""
    q(1, 0) and [platte(k, GOLD, [(0, -.046), (.023, 0), (0, .052), (-.023, 0)], .008, (math.sin(a) * .1, math.cos(a) * .1, 0), (0, 0, -a + 1.25)) for a in [i / 8 * TAU for i in range(8)]]; platte(k, GOLD, stern(.055, 5)[::-1], .01, wolb=.004) if FEIN[0] else S.faces(k, [(x, y, .008) for x, y in stern(.1, 5)[::-1]], [tuple(range(10))], [S.rgb(GOLD) if isinstance(GOLD, int) else GOLD])
def vexillarius(k):
    """Feldzeichenträger im Löwenfell, Vexillum mit Kranz und Adler, kleiner Rundschild"""
    waffenrock(k, saum=q(GOLD, None)); muskel(k, BRONZE); streifen(k, WEISS, GOLD); gesicht(k, HAUT2, {1: 'kurz', 2: 'voll'}, 'breit', False); loewenkopf(k); umhang(k, 0xc08a3e, .26, kragen=False); sandalen(k, HAUT2, BRONZE)
    rom_arme(k, lambda k, H: banner(k, H, 'gerade', .4, .42, kranz, adler, L=1.42), lambda k, H: schild(k, (-.045, H[1], H[2] + .05), 'rund', (.115, .115), farben=muster('ring', T, GOLD), rand=BRONZE), lambda k, s: schulter(k, s, BRONZE, WEISS), w=1.03, haut=HAUT2)
def dragoner(k):
    """Goldener Helm mit weißem Busch, Lederpanzer, Karabiner, Fell als Satteldecke"""
    pferd(k, 0x9a5d31, 0x2c1a12); decke(k, T, GOLD, .18, 3); brustgurt(k, LED2, GOLD); holster(k); sattel(k, ROT); reitbeine(k, HAUT2, LED2)
    with sitz(k): waffenrock(k, saum=GOLD); lederpanzer(k, 0x7a4526); streifen(k, LED, GOLD); schaerpe(k, ROT, False); halstuch(k, T); gesicht(k, HAUT2, {1: 'schnurr', 2: 'kurz'}, 'adler'); galea(k, GOLD, BRONZE2, WEISS)
    arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner'), None, c=T, auf=GOLD, haut=HAUT2, beide=lambda k, s: schulter(k, s, GOLD, WEISS))
def feuerwerfer(k):
    """Nackte Arme, Lederschurz, Stirnband, Brandtopf"""
    nackt(k, HAUT2, T); schuerze(k, 0x7a4526, .082, .12, .23, .118); schuerze(k, 0x7a4526, .056, .06, .4, .108); guertel(k, LED2); riemen(k, 1, T, .03); tasche(k, 1); gesicht(k, HAUT2, {1: 'voll', 3: 'kurz'}, 'breit'); haar(k, 'locken', band=T); sandalen(k, HAUT2, LED)
    arme(k, 'wurf', topf, None, c=HAUT2, haut=HAUT2, schiene=LED, w=1.05, beide=lambda k, s: s > 0 and schulter(k, s, LED, GOLD))
def sclopetarius(k):
    """Schütze mit Luntenbüchse: Bronzehelm mit Federn, Lederpanzer, Pulverhorn"""
    waffenrock(k); lederpanzer(k, 0x8a5230); streifen(k, LED, GOLD); guertel(k); riemen(k, 1, T, .032, o=.022); pulverhorn(k); halstuch(k, WEISS); gesicht(k, HAUT, {3: 'kurz'}, 'breit'); galea(k, BRONZE, GOLD, None, federn=True); sandalen(k, HAUT, hose=ROT)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ), None, c=T, auf=WEISS, schiene=LED)
def medicus(k):
    """Arzt in weißer Toga mit breitem Purpur-Umwurf in Spielerfarbe, Lorbeer, Äskulapstab"""
    robe(k, WEISS, T, .0, w=.152); n = q(12, 7)
    rohr(k, T, [(-.07, .505, -.05, .032, .024), (-.095, .515, .01, .036, .024), (-.06, .46, .085, .036, .018), (.01, .39, .115, .038, .016), (.08, .32, .085, .038, .018), (.115, .29, .01, .034, .02), (.08, .32, -.085, .034, .018), (-.01, .42, -.1, .034, .018), (-.07, .505, -.05, .03, .022)], 9, 2, 't', (.75, 1.12), fold=lambda t, h: 1 + .1 * math.cos(h * 3 + t * 20)); tuch(k, T, lambda u, v: (.085 + .035 * math.sin(u * PI), .31 - .2 * v, .09 - .16 * u + .012 * math.sin(u * 14)), 6, 3)
    stiefelbeine(k, WEISS, LED); heilertasche(k); kopf(k, HAUT, None, 'voll', haare=False); haar(k, 'locken'); lorbeer(k); arme(k, 'locker', lambda k, H: heilstab(k, H, art='schlange'), korb, c=WEISS, auf=T, schiene=None)
def brandmeister(k):
    """Trägt die große Amphore mit Brandsatz vor dem Bauch"""
    waffenrock(k, saum=WEISS); guertel(k); riemen(k, 1, LED); riemen(k, -1, LED); schulterkragen(k, LED, .15, .42); gesicht(k, HAUT_BRAUN, {1: 'voll', 2: 'kurz'}, 'breit'); haar(k, 'kurz', band=WEISS); sandalen(k, HAUT_BRAUN, LED)
    arme(k, 'fass', None, None, c=T, auf=WEISS, haut=HAUT_BRAUN, schiene=LED); amphore(k)
def musketier(k):
    """Legionär mit Muskete: Schienenpanzer, Eisenhelm mit Querbusch, Bajonett"""
    waffenrock(k); schienen(k, EISEN); streifen(k, LED, GOLD); guertel(k); halstuch(k); riemen(k, 1, WEISS, .03, o=.026); scheide(k, .24); gesicht(k, HAUT, {1: 'kurz'}, 'adler'); galea(k, EISEN, GOLD, WEISS, True); sandalen(k, HAUT, hose=T)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=T, auf=WEISS, schiene=LED, w=1.03, beide=lambda k, s: schulterband(k, s, EISEN))
def veles(k):
    """Plänkler mit grauem Wolfskopf, Kettenhemd und langer Büchse"""
    waffenrock(k); hemd(k, KETTE, 1.06, 1.09); guertel(k, LED2); patronengurt(k, 1, LED); pulverhorn(k); kopf(k, HAUT2, None, 'voll', haare=False); tierkopf(k, 'wolf'); umhang(k, FELL_GRAU, .24, kragen=False); sandalen(k, HAUT2, hose=LED3)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail'), None, c=T, auf=WEISS, haut=HAUT2, schiene=LED)
def praetorianer(k):
    """Garde: schwarzer Muskelpanzer mit Gold, großer Querbusch, weiße Lederstreifen, langer Mantel"""
    waffenrock(k, saum=GOLD); muskel(k, DUNKEL); streifen(k, WEISS, GOLD); guertel(k, GOLD); platte(k, GOLD, stern(.036)[::-1], .01, (0, .405, .122), (-.06, 0, 0), wolb=.004); umhang(k, T, .38); gesicht(k, HAUT, {}, 'adler'); galea(k, GOLD, BRONZE2, T, True); sandalen(k, HAUT, GOLD)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=T, auf=GOLD, schiene=GOLD, w=1.03, beide=lambda k, s: schulter(k, s, DUNKEL, GOLD))
def repetierer(k):
    """Späte Legion: schlichter Bronzehelm, zwei Patronengurte, Mantelrolle, Repetierbüchse"""
    waffenrock(k, saum=GOLD); hemd(k, LED, 1.04, 1.06); patronengurt(k, 1, LED2); patronengurt(k, -1, LED2); streifen(k, LED, GOLD); guertel(k); rolle(k, 0, WEISS); halstuch(k, T); gesicht(k, HAUT2, {1: 'schnurr', 3: 'kurz'}); galea(k, BRONZE, GOLD); sandalen(k, HAUT2, hose=ROT)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, c=T, auf=GOLD, haut=HAUT2, schiene=LED2, beide=lambda k, s: schulter(k, s, LED, GOLD))
def maskenreiter(k):
    """Schwerer Reiter mit goldener Gesichtsmaske, Silberhelm, Schuppenpanzer, gepanzertes Pferd"""
    pferd(k, 0x3f2f2b, 0x1a1210); decke(k, T, GOLD, .22, 0, .1, -.22); brustgurt(k, GOLD, GOLD); rossstirn(k, STAHL); sattel(k, ROT); reitbeine(k, WEISS, STAHL2, STAHL)
    with sitz(k): hemd(k, T); muskel(k, GOLD); streifen(k, T, GOLD); schaerpe(k, ROT, False); umhang(k, T, .3); kopf(k, HAUT, None, None, haare=False); maske(k); galea(k, STAHL, GOLD, T)
    arme_reiter(k, 'zuegel', lambda k, H: schwert(k, H, .46, 'gerade', an=.55), None, c=T, auf=GOLD, hand=LED, schiene=STAHL, beide=lambda k, s: schulterband(k, s, STAHL))
def kundschafter(k):
    """Meldereiter auf dem Schimmel: Lederkappe, Umhang, Signalhorn"""
    pferd(k, 0xcfc4b4, 0x8a8078); decke(k, T, GOLD, .16); satteltaschen(k, LED3, T); sattel(k, LED); reitbeine(k, HAUT, LED2)
    with sitz(k): waffenrock(k, saum=WEISS); lederpanzer(k, 0x8a5230); riemen(k, 1, LED2, o=.022); umhang(k, T, .32); gesicht(k, HAUT, {2: 'schnurr'}); galea(k, LED, GOLD)
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, BRONZE, s=1.3), None, c=T, auf=WEISS, schiene=LED)
def retiarius(k):
    """Netzkämpfer: nackter Oberkörper, Lendentuch, Schulterblech links, Dreizack und Netz"""
    nackt(k, HAUT_BRAUN); wickelrock(k, T, GOLD, .13, .125); guertel(k, GOLD); gesicht(k, HAUT_BRAUN, {2: 'kurz', 3: 'voll'}, 'breit'); haar(k, 'locken', band=T); sandalen(k, HAUT_BRAUN); riemen(k, -1, LED, .026)
    def galerus(k, s):
        if s > 0: return
        schulter(k, s, BRONZE, GOLD); platte(k, BRONZE, [(-.055, -.05), (.055, -.05), (.06, .05), (.03, .085), (-.03, .085), (-.06, .05)], .014, (s * .05, .06, .0), (.0, s * 1.35, 0), wolb=.012); platte(k, T, stern(.026)[::-1], .008, (s * .068, .065, .004), (0, s * 1.35, 0), m='t')
    arme(k, 'steht', lambda k, H: stange(k, H, 'dreizack', .9, .3, BRONZE), netz, c=HAUT_BRAUN, haut=HAUT_BRAUN, schiene=LED, w=1.05, beide=galerus)
def dimachaerus(k):
    """Gladiator mit zwei Krummschwertern: geschlossener Helm mit Federkamm, geschiente Arme"""
    nackt(k, HAUT); wickelrock(k, T, WEISS, .13, .125); guertel(k, GOLD); kopf(k, HAUT, None, None, haare=False); gladiatorhelm(k); sandalen(k, HAUT, BRONZE); [reif(k, LED, y, y + .02, 1.03, 1.06, .002) for y in (.33,)]; riemen(k, 1, LED, .03)
    for s, n, E, H in ((1, 'armR', ER, HR), (-1, 'armL', EL, (-.02, -.15, .12))):
        with k.part(n, (s * SX, SHO, 0)): h = arm(k, s, E, H, c=LEIN, haut=HAUT, schiene=None); manica(k, s, E, H); schwert(k, h, .36, 'saebel', an=.72)
NEU = volk(u_banner_f8=vexillarius, u_drag_f8=dragoner, u_gren_f8=feuerwerfer, u_gunner_f8=sclopetarius, u_healer_f8=medicus, u_keg_f8=brandmeister, u_scout_f8=kundschafter, u_rep_f8=repetierer, u_cuir_f8=maskenreiter, u_guard_v8=praetorianer, u_musk_v8=musketier, u_skirm_v8=veles, u_sp8a_v8=retiarius, u_sp8b_v8=dimachaerus)
ROM = {'u_f8': fuss(legionaer), 'u_sword_f8': fuss(princeps), 'u_sword_f8_1': fuss(lambda k: princeps(k, 1)), 'u_spear_v8': fuss(triarier), 'u_archer_f8': fuss(sagittarius), 'u_archer_f8_1': fuss(lambda k: sagittarius(k, 1)), 'u_xbow_v8': fuss(arcuballist), 'u_worker_f8': fuss(siedler), 'u_worker_f8_1': fuss(lambda k: siedler(k, 1)), 'u_knight_f8': kataphrakt, 'u_rider_f8': eques, 'u_rider_f8_1': lambda k: eques(k, 1)}
ROM.update(NEU)
from stilextra_antike import mager      # hält die Nahfassung unter der Dateigrenze
ROM.update({n: mager(ROM[n], .87) for n in ('u_knight_f8', 'u_cuir_f8', 'u_drag_f8')})
if __name__ == '__main__':      # mit -- bild.png [fern] [Namen …] nur ansehen
    A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    if A: schau(ROM, A[0], 'fern' not in A, 4, nur=[a for a in A[1:] if a != 'fern'] or None)
    else: bauen(8, ROM)
