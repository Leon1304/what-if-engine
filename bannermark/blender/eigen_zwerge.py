# Eigene Truppen und Spezialeinheiten von Volk 53 Zwerge (Gruppe v53): xbow Zwergenarmbruster mit Setzschild auf dem Rücken · musk Bergmusketier mit Axtbüchse · guard Königswache unter dem Berg, ganz in Gold ·
# skirm Grubenspäher mit Kapuzenumhang und Laterne · gren Sprengmeister mit Pulverfass auf dem Rücken · cuir Panzerkeiler · u_sp53a Tunnelgräber (Spitzhacke, Helmlaterne, Schaufel) · u_sp53b Donnerbüchser (Trichtermündung) ·
# p_erdhaufen: Tunneleingang, steht an beiden Enden jedes Tunnels
from volk_zwerge import *
RUS, ERD, ERD2, ERD3, BALK = 0x3a3330, 0x7a5a3e, 0x5e4430, 0x8f6d4c, 0x8a6240
ALL = {}
def n53(name, *a, **kw): ALL[f'u_{name}_v53'] = F(*a, **kw)
def setzschild(k): eisenschild(k, (0, .27, -.175), PI, .13, .17, T, EIS, GLD)
n53('xbow', 'xbow', lambda k: leib(k, T, EIS2), lambda k: (gesicht(k, HT, KAS, False), helm(k, EIS2, GLD, nase=False), bart53(k, KAS, 'kurz')), bn(STOF, LED2_), setzschild, armbrust53, arm=STOF, zier=None, faust=LED2_)
n53('musk', 'gun', lambda k: (kette(k, EIS, rock=T, ring=GLD), schultern(k, T, GLD), riemen_(k, LED)), lambda k: (gesicht(k, HT2, SCH, False), kapuze(k, T, GLD, False), bart53(k, SCH, 'zwei')), bn(EIS2, LED2_, LED), lambda k: (pulverhorn(k), umhang(k, T, .22, .13, LED2_)), lambda k, p: buechse(k, p, .64, .022, 1.3, lunte=True, metal=EIS, bay=True), zier=stulpe53(EIS))
n53('guard', 'gun', lambda k: (leib(k, T, T, gurt=EIS2, ring=GLD), harnisch(k, GLD, 1., STA), schultern(k, GLD, STA)), lambda k: (visierhelm(k, GLD, STA, T), bart53(k, WEI, 'drei', STA)), bn(EIS2, EIS2, GLD, GLD), lambda k: umhang(k, T, .33, .15, GLD), lambda k, p: buechse(k, p, .66, .022, 1.5, bay=True, zier=STA, stock=0x3a241a), arm=T, faust=EIS2, zier=stulpe53(GLD))
n53('skirm', 'gun', lambda k: leib(k, STOF, T), lambda k: (gesicht(k, HT, GRA_, False), grubenhelm(k, EIS2, T), bart53(k, GRA_, 'kurz')), bn(LED2_, LED), lambda k: (lat(k, [(.192, .33), (.16, .4), (.09, .452)], T, 8, ph=PI / 8, s=(1, 1, .84), cap=False), umhang(k, T, .28, .14, STOF)), lambda k, p: buechse(k, p, .86, .0145, 1.25, metal=EIS), arm=STOF, zier=None, faust=LED2_)
def pulverlast(k): faesschen_ruecken(k)
def faesschen_ruecken(k): lat(k, [(.075, 0), (.1, .06), (.1, .15), (.075, .21)], [0x7a5232, T, 0x7a5232], 8, (0, .19, -.215), cap=LED2_); [lat(k, [(q, .19 + y), (q, .21 + y)], EIS2, 8, (0, 0, -.215), cap=False) for q, y in ((.092, .026), (.096, .155))]; k.rod(ROPE, (.02, .39, -.215), (.06, .45, -.2), .01, 3); perle(k, 0xffb04a, (.064, .456, -.198), .018, 'g')
n53('gren', 'gren', lambda k: (leib(k, T, LED2_), riemen_(k, LED), riemen_(k, LED, -1), KNIE(k, LED)), lambda k: (gesicht(k, HT2, ROS, False), schopf(k, ROS, T, False), bart53(k, ROS, 'zopf')), bn(STOF, LED2_, FEL), pulverlast, lambda k, H: ladung(k, H, 1.25), arm=T, faust=LED2_, zier=stulpe53(LED2_, GLD))
n53('cuir', 'rider', lambda k: (leib(k, EIS2, T), harnisch(k, GLD), schultern(k, STA)), lambda k: (visierhelm(k, STA, GLD, T), bart53(k, KUP, 'zwei')), None, lambda k: umhang(k, T, .28, .15), lambda k, H: hammer53(k, H, .46, 1.25, c=EIS2), tier=lambda k: (keiler(k, 0x8a8078, 0x4a4440, panzer_=GLD, lang=True, saum=STA), panzerdecke(k, EIS2))[0], sitz=(EIS2, EIS, GLD), arm=T, faust=EIS2, zier=stulpe53(STA))
# ---------- Tunnelgräber ----------
def spitzhacke(k, H):
    """Schwere Spitzhacke: vorn die Spitze, hinten das breite Blatt"""
    with k.at(H, 0, 1.12, .45):
        stange(k, BALK, (0, -.13, 0), (0, .37, 0), .018, 5, ende=True); schlauch(k, [EIS, EIS, STA], [(0, .32, .0), (0, .325, .09), (0, .285, .18), (0, .2, .265)], [.03, .027, .021, 0], 5, anfang=True); schlauch(k, [EIS, STA], [(0, .32, .0), (0, .32, -.09), (0, .27, -.165)], [.03, .026, .022], 5); plate(k, [(-.13, .305), (-.155, .27), (-.215, .19), (-.19, .165), (-.14, .235), (-.115, .29)], .07, STA); kiste(k, GLD, (0, .28, 0), (.066, .075, .066), ohne=()); rohr(k, T, (0, .06, 0), .024, .07, 5, m='t', oben=True, unten=True)
def schaufel(k):
    """Schaufel quer über dem Rücken"""
    stange(k, BALK, (.15, .12, -.16), (-.1, .5, -.18), .015, 5); k.rod(BALK, (.115, .1, -.16), (.185, .145, -.16), .014, 4); V = [(-.075, .455), (-.15, .505), (-.205, .6), (-.165, .635), (-.085, .575), (-.045, .49)]; zw(k, [(x, y, -.195) for x, y in V], EIS); fl(k, [(-.075, .455, -.19), (-.045, .49, -.19), (-.13, .56, -.172)], STA)
def graeberwams(k):
    """Gestepptes Wams voller Erde, Lederschurz, Seilrolle und Wasserflasche"""
    leib(k, T, T, saum=.09, ring=LED2_); KNIE(k, LED); lat(k, [(.158, .35), (.157, .41), (.09, .452)], LED, 8, ph=PI / 8, s=(1, 1, .84), cap=False); riemen_(k, LED2_)
    with k.at((-.168, .185, -.01), PI / 2, 1, 0, 0): [lat(k, [(.062, z), (.078, z + .012), (.062, z + .024)], ROPE if i else tint(ROPE, .85), 7, (0, 0, -.026 + .024 * i), rx=PI / 2, cap=ROPE) for i, z in enumerate((0, .0))]
    lat(k, [(.03, 0), (.04, .02), (.036, .07), (.014, .09), (.014, .105)], [GLD, GLD, GLD, LED2_], 6, (.17, .13, .03))
n53('sp53a', 'sword', graeberwams, lambda k: (gesicht(k, HT2, KUP, False), grubenlaterne(k), bart53(k, KUP, 'drei')), bn(STOF, LED2_, LED, EIS), schaufel, spitzhacke, arm=T, zier=stulpe53(LED2_, GLD), w=1.32)
def grubenlaterne(k):
    """Eisenhelm mit breitem Rand und großer Laterne auf der Stirn"""
    grubenhelm(k, EIS, T, False, LED)
    with kopf_(k):
        kiste(k, GLD, (0, .06, .1), (.066, .014, .05), ohne=()); [kiste(k, EIS2, (x, .074, .1 + z), (.01, .062, .01), ohne=()) for x in (-.027, .027) for z in (-.02, .02)]; kiste(k, 0xffd884, (0, .074, .1), (.046, .06, .034), ohne=(), m='g'); lat(k, [(.05, .136), (.0, .168)], GLD, 4, (0, 0, .1), PI / 4, cap=False); fl(k, [(-.05 * .7, .136, .065), (-.035, .136, .135), (.035, .136, .135), (.035, .136, .065)][::-1], EIS2)
# ---------- Donnerbüchser ----------
def donnerbuechse(k, p):
    """Kurze Büchse, die Mündung weit wie ein Trichter, Runen auf dem Lauf"""
    with k.at(p):
        plate(k, [(-.2, .004), (-.06, .028), (.2, .02), (.2, -.03), (.05, -.034), (-.05, -.036), (-.195, -.085)], .056, 0x4e2f1f); lat(k, [(.045, -.05), (.04, .1), (.036, .24), (.046, .33), (.09, .42), (.098, .43), (.086, .428), (.03, .34)], [EIS2, EIS2, EIS, GLD, GLD, tint(GLD, .7), 0x1c1614], 8, (0, .042, 0), PI / 8, cap=0x15110e, rx=PI / 2); [lat(k, [(.05, z), (.05, z + .028)], GLD, 8, (0, .042, 0), PI / 8, rx=PI / 2, cap=False) for z in (-.02, .12, .24)]
        kiste(k, GLD, (.036, .02, .0), (.018, .055, .07), ohne=()); k.rod(ROPE, (.042, .06, .03), (.044, .1, .005), .009, 3); perle(k, EMBER, (.044, .107, .002), .017, 'g'); kiste(k, T, (0, -.042, .15), (.064, .06, .08), m='t', ohne=())
def kugelgurt(k):
    riemen_(k, LED2_, -1); [perle(k, EIS2, (x, y + .012, z + .012), .024) for x, y, z in ((-.07, .39, .1), (-.03, .35, .128), (.02, .315, .134), (.07, .28, .124))]; pulverhorn(k, 1); pulverhorn(k, -1)
def donnermantel(k): leib(k, T, T, saum=.07, ring=GLD, w=1.02); harnisch(k, EIS2, .99, GLD, False); lat(k, [(.176, .372), (.158, .418), (.086, .456)], LED, 8, ph=PI / 8, s=(1, 1, .84), cap=False); kugelgurt(k)
def donnerhut(k):
    """Hoher Eisenhut mit Brille, der Bart ist an den Spitzen versengt"""
    with kopf_(k):
        lat(k, [(.158, .036), (.104, .052), (.1, .1), (.088, .165), (.0, .178)], [EIS2, T, EIS, tint(EIS, 1.15)], 9, cap=False); k.add([(math.sin(i / 9 * TAU) * .158, .033, math.cos(i / 9 * TAU) * .158) for i in range(9)], [tuple(range(9))[::-1]], tint(EIS2, .7)); kiste(k, GLD, (0, .056, .095), (.05, .04, .014), ohne=(3,)); runen(k, [(0, .13, .099, 0)], .05)
        for s in (1, -1): rohr(k, GLD, (s * .036, -.004, .072), .031, .024, 6, 1, (PI / 2, 0, 0)); fl(k, [(s * .036 + math.sin(i / 6 * TAU) * .023, -.004 + math.cos(i / 6 * TAU) * .023 + .0, .0965) for i in range(6)][::-1], RUN, 'g', 0)
n53('sp53b', 'gun', donnermantel, lambda k: (gesicht(k, HT2, SCH, False, False), donnerhut(k), bart53(k, SCH, 'zwei', STA)), bn(EIS2, LED2_, GLD, EIS), lambda k: rucksack(k, LED, T), donnerbuechse, arm=T, faust=LED2_, zier=stulpe53(LED2_, GLD), w=1.32)
# ---------- Tunneleingang ----------
def p_erdhaufen(k):
    """Ring aus Erde und Steinen um ein dunkles Loch, vorn (+z) offen: Rampe, zwei Stützbalken mit Sturz, Laterne. Durchmesser 1,3, höchstens .55 hoch"""
    k.ao = .5; k.jit = .08; n = 16; A = [i / n * TAU for i in range(n + 1)]; vorn = lambda a: max(0, math.cos(a)) ** 2.2; H_ = lambda i: (.27 + .06 * math.sin(i * 2.4) + .03 * math.cos(i * 4.1)) * (1 - .93 * vorn(A[i % n]))
    P = lambda i, r, y: (math.sin(A[i % n]) * r, y, math.cos(A[i % n]) * r * .98); wob = lambda i: 1 + .05 * math.sin((i % n) * 3.3)
    for i in range(n):
        j = i + 1; o = [P(i, .65 * wob(i) * .95, 0), P(j, .65 * wob(j) * .95, 0)]; m = [P(i, .52 * wob(i), H_(i) * .78), P(j, .52 * wob(j), H_(j) * .78)]; t = [P(i, .42, H_(i)), P(j, .42, H_(j))]; u = [P(i, .32, max(.02, H_(i) * .55)), P(j, .32, max(.02, H_(j) * .55))]; d = [P(i, .27, .012), P(j, .27, .012)]
        for a, b, c in ((o, m, ERD), (m, t, ERD3), (t, u, ERD2), (u, d, 0x33251c)): k.add([a[0], a[1], b[1], b[0]], [(0, 1, 2, 3)], c if i % 3 else tint(c, .9), jit=.08)
    k.add([P(i, .272, .014) for i in range(n)], [tuple(range(n))], 0x120d0b, jit=0); k.add([P(i, .16, .017) for i in range(n)], [tuple(range(n))], 0x050404, jit=0)
    for i, (a, r, s) in enumerate(((.95, .53, .1), (1.6, .56, .075), (2.2, .5, .11), (2.9, .55, .08), (3.6, .52, .105), (4.3, .55, .085), (5.1, .52, .1), (5.55, .58, .06), (.62, .59, .06), (3.2, .42, .07))): k.rock((0x8b8e93, 0x767a80, 0x9c9d9e)[i % 3], (math.sin(a) * r, .1 * (r < .55) + (.12 if a > 2 and a < 4.5 else .0) - .02, math.cos(a) * r), (s * 2, s * 1.5, s * 1.8), 9, a)
    for s in (1, -1): kiste(k, BALK, (s * .25, 0, .2), (.075, .44, .075), (0, 0, s * .06), ohne=(0,)); kiste(k, tint(BALK, .8), (s * .245, .0, .2), (.1, .05, .1))
    kiste(k, tint(BALK, 1.1), (0, .42, .2), (.7, .075, .09), (0, 0, .03), ohne=()); [kiste(k, EIS2, (s * .235, .415, .2), (.05, .086, .102), ohne=()) for s in (1, -1)]; kiste(k, T, (.0, .428, .2475), (.2, .055, .006), (0, 0, .03), m='t', ohne=(3,)); [kiste(k, tint(BALK, .75), (0, .395, z), (.52, .025, .1), (0, 0, .02 * i), ohne=()) for i, z in enumerate((.08, -.04))]
    k.rod(ROPE, (.3, .43, .25), (.3, .37, .262), .006, 3); kiste(k, GLD, (.3, .355, .262), (.07, .018, .07), ohne=()); kiste(k, 0xffd884, (.3, .29, .262), (.045, .065, .045), m='g', ohne=()); kiste(k, GLD, (.3, .275, .262), (.066, .016, .066), ohne=())
    stange(k, BALK, (-.44, .02, .36), (-.33, .42, .2), .016, 5, ende=True); k.add([(-.5, .0, .36), (-.4, .0, .39), (-.395, .13, .355), (-.485, .13, .325)], [(0, 1, 2, 3), (3, 2, 1, 0)], EIS)
ALL['p_erdhaufen'] = p_erdhaufen
