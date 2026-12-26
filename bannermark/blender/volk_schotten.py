# Trachten für Volk 25 Schotten (Hochland, 13.–16. Jahrhundert) aus dem Baukasten tracht.py, dazu die eigene Einheit Highlander (u_f25) und die Truppen der späten Zeit (guard, rep, cuir).
# Tartankilt und Plaid in Spielerfarbe mit grünen und blauen Streifen, nackte Knie, safrangelbes Leinenhemd, blaue Mütze mit Bommel oder Feder, gesteppte Röcke, Steel Bonnet der Grenzreiter,
# Ritter mit Topfhelm und erfundenem Wappen (drei Rauten), Garde mit Bärenfellmütze. Waffen: Speer, Claymore, Lochaber-Axt, Langbogen, Targe mit Dorn.
from volk_imm import *
from neuvolk import spaete, sparsam
H25, HAR, HAR2, HAR3 = 0xf0c4a0, 0xa8502a, 0x5a3a24, 0xc98a4a
SAF, LEI, KREM, WOL, GRU, BLA, SCHW, EIS, EIS2, LED25, LED2, HOL25, KL, HEID, ROT25 = 0xd9b04e, 0xefe7d2, 0xf0e7d0, 0x8a7a64, 0x2f5f48, 0x2c4470, 0x2a2523, 0xa2a9b0, 0x757d85, 0x7a5236, 0x4e3524, 0x6a4a32, 0xdce1e6, 0xa65f93, 0xb5402e
# ---------- Kopf ----------
def kopf25(k, har=HAR, bart_=False, l=.055): head(k, H25, har, hairs=True); bart_ and bart(k, har, l)
def bonnet(k, c=BLA, band=T, feder=None, bommel=ROT25, har=HAR, bart_=False, r=.13, schief=.1):
    """Blaue Mütze: flacher Wollteller auf gestricktem Band, Bommel, Feder"""
    kopf25(k, har, bart_)
    with k.at((0, .548, -.004), 0, 1, 0, schief): lat(k, [(.095, 0), (.094, .024), (r, .045), (r * .86, .075), (0, .088)], [band, tint(c, .75), c, tint(c, 1.15)], 8, (0, 0, -.006), PI / 8, cap=False); bommel and k.ball(bommel, (0, .095, -.006), .024, 0, m=mt(bommel))
    feder and feather(k, (.088, .575, .02), .17, feder, SCHW, .02, (-.35, 0, -.18), mt(feder))
def stahlhaube(k, c=EIS, kamm_=True, band=T, har=HAR, bart_=True):
    """Steel Bonnet: Eisenhaube mit Kamm, geschwungener Krempe und Wangenklappen"""
    kopf25(k, har, bart_, .045); glocke(k, [(.1, .552), (.099, .6), (.07, .648), (0, .668)], c, 8, cap=False); n = 8; q = lambda i, r, y: (math.sin(i / n * TAU) * r, y + .035 * abs(math.cos(i / n * TAU)), math.cos(i / n * TAU) * r * 1.12 - .004); two(k, [q(i, .098, .55) for i in range(n)] + [q(i, .142, .545) for i in range(n)], [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], tint(c, .9)); band and lat(k, [(.103, .565), (.102, .59)], band, 8, (0, 0, -.004), PI / 8, cap=False, m=mt(band))
    kamm_ and plate(k, [(-.1, .6), (-.05, .67), (.03, .69), (.09, .635), (.06, .64), (-.03, .64)], .014, tint(c, 1.12)); [k.box(c, (e * .083, .465, .022), (.012, .09, .05), (0, 0, e * .1), b=0) for e in (1, -1)]
def eisenhut(k, c=EIS, band=T, haube=None, har=HAR, bart_=False):
    """Eisenhut mit Krempe, darunter gesteppte Haube oder Kettengeflecht"""
    kopf25(k, har, bart_); haube and nackentuch(k, haube, .56, .15, .096, .13, .02, 6, .75); krempe(k, .558, .142, c, band or c, .085, .098, tint(c, 1.08), 9, -.018)
def topfhelm(k, zier=GOLD, c=EIS, federn=(T, KREM, T)):
    """Topfhelm mit Sehschlitz, goldenem Kreuzband und Helmzier aus Federn über einem Tuchwulst"""
    k.rod(H25, (0, .4, 0), (0, .45, 0), .035, 5); lat(k, [(.09, .425), (.104, .5), (.102, .575), (.082, .628), (0, .642)], [c, tint(c, 1.08), c, tint(c, 1.1)], 8, (0, 0, .002), PI / 8, cap=False); k.box(SCHW, (0, .525, .092), (.13, .016, .014), b=0); k.box(zier, (0, .435, .094), (.018, .17, .016), b=0); k.box(zier, (0, .5, .094), (.12, .016, .014), b=0); lat(k, [(.096, .612), (.108, .628), (.082, .65)], T, 8, (0, 0, .002), PI / 8, cap=False); fan(k, (0, .63, -.01), .02, .19, 5, 1.0, [(c_, mt(c_)) for c_ in federn], -.15, .034)
def baerenfell(k, feder=T, c=0x2b2522):
    """Bärenfellmütze mit Federstutz"""
    lat(k, [(.098, .548), (.122, .6), (.124, .68), (.096, .745), (0, .765)], [c, tint(c, 1.25), c, tint(c, 1.3)], 8, (0, 0, -.004), PI / 8, cap=False, jit=.12); k.cone(feder, (.118, .6, .01), .028, .15, 5, (0, 0, -.12), m=mt(feder)); k.box(GOLD, (0, .59, .117), (.045, .045, .012), b=0)
def kapuze(k, c=GRU, har=HAR2, bart_=True): kopf25(k, har, bart_); glocke(k, [(.1, .545), (.106, .59), (.078, .65), (0, .69)], c, 8, -.012, cap=False, m=mt(c)); nackentuch(k, c, .56, .16, .1, .135, .03, 6, .8)
# ---------- Rumpf ----------
def falten(k, w=1., y0=.118, y1=.232, r0=.1275, r1=.1, n=8, c=(GRU, BLA), faden=KREM):
    """Tartankaros auf dem Rock: senkrechte Bahnen in Grün und Blau, ein heller Querfaden"""
    f = lambda a, y, o=0: (lambda r: (math.sin(a) * r, y, math.cos(a) * r * .82))((r0 + (r1 - r0) * (y - y0) / (y1 - y0)) * w * 1.0 + .0035 + o)
    for i in range(n): a = (i + .5) / n * TAU; q = .1; g = lambda e, y: (lambda p: (p[0] * .94, p[1], p[2] * .94))(f(a + e * q, y)); k.add([g(-1, y0), g(1, y0), g(1, y1), g(-1, y1)], [(0, 1, 2, 3)], c[i % len(c)], jit=.02)
    for y, h, q, o in ((y0 + .03, .018, BLA, .001), (y0 + .06, .006, faden, .002)): [k.add([f(i / 8 * TAU, y, o), f((i + 1) / 8 * TAU, y, o), f((i + 1) / 8 * TAU, y + h, o), f(i / 8 * TAU, y + h, o)], [(0, 1, 2, 3)], q, jit=.02) for i in range(8)]
def kilt(k, hemd=SAF, w=1., gurt=LED2, karo=True, tasche_=True, n=8):
    """Hemd, Kilt im Tartan, Gürtel und Felltasche"""
    torso(k, hemd, mt(hemd), T, 't', gurt, w); karo and falten(k, w, n=n); tasche_ and k.box(0xd9cdb8, (0, .13, .122 * w), (.055, .06, .02), (-.12, 0, 0), b=0)
def plaid(k, s=-1, lang=.24, w=1., fibel=True, c=T, streif=GRU):
    """Plaid: Bahn schräg über die Brust, auf der Schulter gefibelt, fällt hinten herab"""
    strap(k, s, c, .062, m=mt(c), f=w); strap(k, s, streif, .014, o=.004, f=w, back=False); x = s * .075 * w; P = [(x - .055, .425, -.05), (x + .05, .42, -.05), (x + .07, .42 - lang * .55, -.13), (x - .075, .42 - lang * .5, -.14), (x + .06, .42 - lang, -.15), (x - .06, .42 - lang * 1.08, -.16)]; two(k, P, [(0, 3, 2, 1), (3, 5, 4, 2)], c, mt(c)); k.add([(p[0] * .5 + q[0] * .5 + e * .011, p[1], p[2] - .004) for p, q in ((P[0], P[1]), (P[3], P[2]), (P[5], P[4])) for e in (-1, 1)], [(0, 1, 3, 2), (2, 3, 5, 4)], streif, jit=.02); fibel and k.cyl(GOLD, (s * .062 * w, .385, .078 * w), .02, .012, 6, 1, (PI / 2, 0, 0))
def stepprock(k, c=LEI, rock=None, w=1.04, gurt=LED25, lang=False, naht=None):
    """Gesteppter Rock (Aketon) mit senkrechten Nähten"""
    rock = rock or c; torso(k, c, mt(c), rock, mt(rock), gurt, w, lang); q = naht or tint(c, .72); [k.box(q, (x * w, .255, .0745 * w - abs(x) * .16), (.007, .145, .006), b=0, m='v') for x in (-.05, -.017, .017, .05)]
def ketten(k, w=1.05, c=EIS2, c2=EIS): ringe(k, c, c2, 3, w); lappen(k, c, 7, w, .075, .004, .225)
def rauten(k, z=.09, c=KREM, s=1., y=.34):
    """Erfundenes Wappen: Sparren mit drei Rauten"""
    for x, yy in ((-.036, .03), (.036, .03), (0, -.045)): zeichen(k, [(x * s, y + (yy + .024) * s), (x * s - .018 * s, y + yy * s), (x * s, y + (yy - .024) * s), (x * s + .018 * s, y + yy * s)], c, z)
    zeichen(k, [(-.055 * s, y - .025 * s), (0, y + .02 * s), (.055 * s, y - .025 * s), (.055 * s, y - .005 * s), (0, y + .042 * s), (-.055 * s, y - .005 * s)][::-1], GOLD, z + .002)
def waffenrock(k, w=1.06):
    """Ritter: Kettenhemd, darüber Waffenrock in Spielerfarbe mit Rauten"""
    torso(k, T, 't', T, 't', LED2, w, True); lat(k, [(.158 * w, .05), (.153 * w, .08)], KREM, 8, s=(1, 1, .82), cap=False); rauten(k, .083 * w); schulter(k, EIS)
# ---------- Beine ----------
def knie(k, strumpf=KREM, band=T, schuh=LED2, w=1.):
    """Nackte Knie, Wollstrümpfe mit Strumpfband, Schnürschuhe"""
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .052, HIP, 0)): k.rod(H25, (0, .01, 0), (0, -.135, 0), .041 * w, 5, .86); k.rod(strumpf, (0, -.18, 0), (0, -.122, 0), .033 * w, 5, 1.24, m=mt(strumpf)); band and k.box(band, (s * .032, -.142, .014), (.016, .035, .022), b=0, m=mt(band)); k.box(schuh, (0, -.19, .018), (.06, .038, .11), b=0)
# ---------- Waffen ----------
def speer25(k, H, L=1.05, s=1., wimpel_=False): b, a = schaft(k, H, L, -.24, HOL25, .0125); klinge_(k, b, a, [(-.012, -.03), (.012, -.03), (.032 * s, .04 * s), (0, .19 * s), (-.032 * s, .04 * s)], KL, .013); k.cyl(T, (b[0], b[1] - .1, b[2] - .01), .019, .05, 5, m='t'); wimpel_ and two(k, [(b[0], b[1] - .04, b[2]), (b[0], b[1] - .17, b[2] - .013), (b[0] - .01, b[1] - .1, b[2] - .22)], [(0, 1, 2)], T, 't')
def lochaber(k, H, L=.92):
    """Lochaber-Axt: lange gebauchte Schneide an zwei Tüllen, Haken an der Spitze"""
    b, a = schaft(k, H, L, -.26, HOL25, .0145); klinge_(k, b, a, [(.014, -.24), (.075, -.27), (.105, -.12), (.098, .03), (.06, .15), (.014, .06)], KL, .015); klinge_(k, b, a, [(-.012, -.02), (.012, -.02), (.008, .1), (-.05, .12), (-.075, .06), (-.05, .085), (-.014, .075)], EIS2, .014); k.cyl(T, (b[0], b[1] - .33, b[2] - .033), .022, .06, 5, m='t')
def claymore25(k, H, L=.62, ang=.42):
    """Claymore: Anderthalbhänder mit schräg nach oben gezogenen Parierarmen und Vierpassenden"""
    with k.at(H, 0, 1, ang), k.at((0, 0, 0), .75):
        k.rod(LED2, (0, -.13, 0), (0, .05, 0), .015, 5); k.ball(EIS2, (0, -.145, 0), .025, 0); [(k.beam(EIS2, (0, .05, 0), (0, .1, e * .115), .022, .02, 0), k.ball(EIS2, (0, .108, e * .125), .02, 0)) for e in (1, -1)]; plate(k, [(-.026, .06), (.026, .06), (.022, L * .9), (0, L * 1.06), (-.022, L * .9)], .013, KL)
def korbschwert(k, H, L=.46, ang=.55):
    """Breitschwert mit Korbgriff, rot gefüttert"""
    with k.at(H, 0, 1, ang), k.at((0, 0, 0), .75): k.ball(EIS2, (0, .0, .008), (.044, .052, .055), 0, 0); k.box(ROT25, (0, .04, 0), (.05, .018, .06), b=0); k.ball(GOLD, (0, -.066, 0), .021, 0); plate(k, [(-.025, .055), (.025, .055), (.021, L * .92), (0, L * 1.08), (-.021, L * .92)], .014, KL)
def dolch(k, H): swordw(k, H, .26, .032, KL, LED2, .55)
def targe25(k, p, ry, r=.125, C=(LED25, T, LED25), dorn=True, n=9):
    """Targe: lederbezogener Rundschild mit Nagelkranz und Dorn"""
    with k.at(p, ry):
        lat(k, [(r, 0), (r * .98, .014), (r * .64, .024), (r * .3, .03), (0, .034)], [LED2, *C], n, rx=PI / 2, cap=False); k.add([(math.sin(i / n * TAU) * r, math.cos(i / n * TAU) * r, 0) for i in range(n)], [tuple(range(n))], LED2); dorn and k.cone(KL, (0, 0, .028), .02, .1, 4, (PI / 2, 0, 0))
        for i in range(6): a = i / 6 * TAU; x, y = math.sin(a) * r * .8, math.cos(a) * r * .8; k.add([(x - .011, y, .024), (x, y - .011, .024), (x + .011, y, .024), (x, y + .011, .024)], [(0, 1, 2, 3)], GOLD, jit=0)
def wappenschild(k, p, ry, w=.095, h=.13, c=T, z=True):
    """Dreieckschild mit Rauten"""
    form(k, p, ry, WAPPEN(w, h), c, KREM if c is T else T, 1.12, .022, LED2); f = lambda: [k.add([(x - .02, y, .026), (x, y - .028, .026), (x + .02, y, .026), (x, y + .028, .026)], [(0, 1, 2, 3)], KREM if c is T else T, 'v' if c is T else 't', jit=0) for x, y in ((-.042, .062), (.042, .062), (0, -.045))]
    if z:
        with k.at(p, ry): f()
def rucksaeule(k, n=3): quiver(k, n)
def fahne25f(k, H):
    """Clanbanner: Tartan mit Schwalbenschwanz an der Querstange, darüber ein Heidekrautbusch"""
    x, y, z = mast_(k, H, 1.22, c=HOL25, knauf=KL); y -= .05; k.rod(HOL25, (x - .24, y, z + .015), (x + .24, y, z + .015), .012, 4); k.ball(HEID, (x, y + .055, z), .04, 0, .12); w, h = .22, .44; Z = z + .03
    two(k, [(x - w, y, Z), (x + w, y, Z), (x + w, y - h, Z + .02), (x, y - h * .74, Z + .03), (x - w, y - h, Z + .02)], [(0, 4, 3), (0, 3, 1), (1, 3, 2)], T, 't')
    for e in (1, -1):
        o = lambda t: Z + .03 * t / .74 + e * .008
        for a, b, c in ((-.15, -.085, GRU), (.085, .15, GRU), (-.062, -.048, KREM), (.048, .062, KREM)): P = [(x + a, y, o(0)), (x + b, y, o(0)), (x + b, y - h * (.74 + .26 * abs(b) / w), o(.72)), (x + a, y - h * (.74 + .26 * abs(a) / w), o(.72))]; k.add(P, [(3, 2, 1, 0) if e > 0 else (0, 1, 2, 3)], c, jit=.02)
        for a, b, c in ((.12, .26, BLA), (.31, .34, KREM), (.5, .62, BLA)): k.add([(x - w, y - h * a, o(a) + e * .004), (x + w, y - h * a, o(a) + e * .004), (x + w, y - h * b, o(b) + e * .004), (x - w, y - h * b, o(b) + e * .004)], [(3, 2, 1, 0) if e > 0 else (0, 1, 2, 3)], c, jit=.02)
def stab25(k, H):
    """Krummstab aus Haselholz mit Heilerlicht in der Krümme"""
    x, y, z = stab_(k, H, .62, c=HOL25); k.tube(HOL25, [(x, y - .02, z), (x, y + .07, z - .01), (x, y + .12, z + .045), (x, y + .08, z + .1), (x, y + .03, z + .085)], .014, 4); licht(k, (x, y + .045, z + .045), .042); k.cyl(T, (x, y - .1, z), .021, .05, 5, m='t')
def strauss(k, H): [k.cone(c, (H[0] + a, H[1] + .015, H[2] + .03 + b), .026, .12, 4, (.3 + b * 4, 0, -a * 9)) for a, b, c in ((-.022, 0, HEID), (.022, 0, 0xc386ae), (0, .025, 0x6f9a4a))]
def bombe25(k, H): k.ball(0x3a3f45, (H[0], H[1] - .03, H[2] + .045), .062, 1); k.cyl(LED25, (H[0], H[1] + .02, H[2] + .045), .026, .022, 6); k.ball(0xffb04a, (H[0], H[1] + .065, H[2] + .05), .022, 0, m='g')
def fass25f(k): lat(k, [(.075, 0), (.108, .06), (.11, .14), (.078, .21)], [0x9a6c40, T, 0x9a6c40], 9, cap=0xc49a66); [lat(k, [(r, y), (r, y + .014)], EIS2, 8, cap=False) for r, y in ((.095, .028), (.101, .165))]; funke(k, [(0, .2, -.03), (.03, .25, -.02), (-.01, .285, .0), (.02, .32, .02)])
# ---------- Reittier ----------
def pony(k, c=0x8a6446, mane=0x3a281c, lang=False, saum=GRU, zottel=True, **kw):
    """Kleines, zottiges Grenzpferd: dicker Rumpf, volle Mähne, Fesselbehang"""
    pferd(k, c, mane, maehne='voll', dick=1.08, zottel=tint(c, 1.2) if zottel else None, **kw); decke(k, LANG if lang else SATTEL, .24 if lang else .31, T, saum); zaum(k, LED2, GOLD); return SY
V25 = Volk(25, H25,
    bein={'*': lambda k: knie(k), 'worker': lambda k: knie(k, WOL, None), 'worker_1': lambda k: knie(k, GRU, KREM), 'spear': lambda k: knie(k, WOL, T), 'spear_1': lambda k: hose(k, T, LED2, 1., LED25), 'sword': lambda k: knie(k, KREM, ROT25), 'sword_1': lambda k: hose(k, GRU, LED2, 1.04, EIS2), 'archer': lambda k: knie(k, GRU, T), 'archer_1': lambda k: hose(k, GRU, LED25, 1., T), 'xbow': lambda k: hose(k, WOL, LED2, 1., LED25), 'healer': lambda k: hose(k, WOL, LED2),
          'banner': lambda k: knie(k, KREM, GRU), 'gunner': lambda k: hose(k, BLA, LED2, 1.02, KREM), 'musk': lambda k: hose(k, T, LED2, 1.02, KREM), 'skirm': lambda k: knie(k, LED25, None), 'gren': lambda k: hose(k, SCHW, LED2, 1.05, T), 'keg': lambda k: knie(k, LED25, T, w=1.06)},
    arm={'*': a_(SAF), 'worker': a_(LEI), 'worker_1': a_(SAF, zier=stulpe(LED25)), 'scout': a_(GRU), 'spear': a_(SAF, zier=stulpe(LED25)), 'spear_1': a_(LEI, None, 1.05, stulpe(EIS)), 'sword': a_(LEI, zier=stulpe(LED2)), 'sword_1': a_(EIS2, None, 1.06, stulpe(T, 1.05)), 'archer': a_(LEI, zier=stulpe(LED25)), 'archer_1': a_(GRU, zier=stulpe(LED25)), 'xbow': a_(T, zier=stulpe(LED25)), 'healer': a_(LEI), 'banner': a_(BLA, zier=stulpe(KREM)), 'knight': a_(T, EIS, 1.05, stulpe(EIS, 1.05)), 'rider': a_(LEI, zier=stulpe(LED2)), 'rider_1': a_(T, zier=stulpe(EIS)),
         'gunner': a_(BLA, zier=stulpe(LED2)), 'musk': a_(GRU, zier=stulpe(KREM)), 'skirm': a_(WOL), 'gren': a_(LED25, None, 1.06, stulpe(LED2, 1.08)), 'keg': a_(LEI, None, 1.06), 'drag': a_(LED25, zier=stulpe(T))},
    rumpf={'*': lambda k: (kilt(k), plaid(k)), 'worker': lambda k: (kilt(k, LEI, .98, LED25, True, False), schuerze(k, LED25, .1, .12, .1, .112)), 'worker_1': lambda k: (kilt(k, SAF, 1.02, LED2, True, False), strap(k, 1, LED2, .024), tasche(k, LED25, 1)), 'scout': lambda k: (kilt(k, GRU, .98, LED2, False, False), plaid(k, 1, .2, .98, True, T, KREM)),
           'spear': lambda k: (kilt(k, SAF, 1., LED2), plaid(k, 1, .2)), 'spear_1': lambda k: (stepprock(k, LEI, T, 1.05, LED2), falten(k, 1.05), schulter(k, EIS)), 'sword': lambda k: (kilt(k, LEI, 1.02), plaid(k, -1, .26, 1.02)), 'sword_1': lambda k: (torso(k, T, 't', T, 't', LED2, 1.05), ketten(k), plaid(k, -1, .26, 1.1)),
           'archer': lambda k: (kilt(k, GRU, .98, LED25, True, False), strap(k, 1, LED2, .022)), 'archer_1': lambda k: (stepprock(k, T, GRU, 1., LED2, False, KREM), strap(k, 1, LED2, .024)), 'xbow': lambda k: (stepprock(k, T, LED25, 1., LED2, False, KREM), strap(k, 1, LED2, .03)), 'healer': lambda k: (torso(k, LEI, 'v', LEI, 'v', T, 1.04, True), kragen(k, T, .15, .33, .44, 8, GRU), k.box(T, (0, .06, .128), (.05, .19, .012), (-.12, 0, 0), b=0, m='t')),
           'banner': lambda k: (kilt(k, BLA, 1.03, KREM), plaid(k, -1, .3, 1.03)), 'knight': waffenrock, 'rider': lambda k: (torso(k, LED25, 'v', T, 't', LED2, 1.02), [k.box(GOLD, (e * .035, y, .076), (.012, .012, .01), b=0) for e in (1, -1) for y in (.27, .32, .37)]), 'rider_1': lambda k: (torso(k, T, 't', GRU, 'v', LED2, 1.04, False, EIS), schulter(k, EIS), strap(k, 1, T, .03, m='t', f=1.08)),
           'gunner': lambda k: (torso(k, BLA, 'v', T, 't', LED2, 1.02), falten(k, 1.02), strap(k, 1, LED25, .03), tasche(k, LED2, -1)), 'musk': lambda k: (torso(k, GRU, 'v', GRU, 'v', LED2, 1.02), strap(k, -1, T, .05, m='t'), [lat(k, [(.015, 0), (.015, .055)], LED25, 5, (x, .27 - x * .5, .084), cap=KREM) for x in (-.05, 0, .05)]), 'skirm': lambda k: (kilt(k, WOL, .98, LED2, True, False), plaid(k, -1, .3, .98, False, T, BLA)),
           'gren': lambda k: (torso(k, LED25, 'v', T, 't', LED2, 1.05), schuerze(k, LED2, .13, .15, .1, .12), tasche(k, LED2, -1)), 'drag': lambda k: (torso(k, T, 't', LED25, 'v', LED2, 1.02, False, EIS2), strap(k, 1, LED2, .026, f=1.06)), 'keg': lambda k: (kilt(k, LEI, 1.05, T, True, False), schuerze(k, LED25, .12, .13, .1, .12))},
    kopf={'*': lambda k: bonnet(k), 'worker': lambda k: bonnet(k, WOL, LED25, None, None, HAR), 'worker_1': lambda k: bonnet(k, GRU, KREM, None, T, HAR3, True), 'scout': lambda k: bonnet(k, BLA, ROT25, T, None, HAR3), 'spear': lambda k: bonnet(k, BLA, T, None, ROT25, HAR, True), 'spear_1': lambda k: eisenhut(k, EIS, T, EIS2), 'sword': lambda k: (kopf25(k, HAR, True, .07), zopf(k, HAR, (0, .52, -.08), .13, .034), lat(k, [(.0945, .555), (.0945, .58)], T, 8, (0, 0, -.006), cap=False)), 'sword_1': lambda k: (stahlhaube(k, EIS, True, None, HAR), nackentuch(k, EIS2, .56, .14, .098, .13, .02, 5, 1.1)),
          'archer': lambda k: bonnet(k, GRU, T, KREM, None, HAR3), 'archer_1': lambda k: kapuze(k, T, HAR2), 'xbow': lambda k: eisenhut(k, EIS2, None, None, HAR3, True), 'healer': lambda k: (kopf25(k, 0xd8d2c4, True, .08), nackentuch(k, LEI, .59, .18, .09, .13, .05, 6, .9), lat(k, [(.0955, .562), (.0955, .588)], T, 8, (0, 0, -.006), cap=False)), 'banner': lambda k: bonnet(k, BLA, KREM, T, GOLD, HAR, True, .138), 'knight': topfhelm, 'rider': lambda k: stahlhaube(k), 'rider_1': lambda k: (stahlhaube(k, EIS2, True, T, HAR3), fan(k, (0, .655, -.05), .01, .12, 3, .7, [(T, 't'), (KREM, 'v'), (T, 't')], -.7)),
          'gunner': lambda k: bonnet(k, SCHW, T, None, T, HAR2, True), 'musk': lambda k: bonnet(k, BLA, KREM, ROT25, None, HAR3, False, .14), 'skirm': lambda k: kapuze(k, WOL, HAR), 'gren': lambda k: eisenhut(k, EIS2, SCHW, LED25, HAR2, True), 'drag': lambda k: stahlhaube(k, EIS2, False, T, HAR2), 'keg': lambda k: (kopf25(k, HAR, True, .08), lat(k, [(.0945, .55), (.099, .585), (.07, .63), (0, .64)], [T, ROT25, ROT25], 8, (0, 0, -.006), cap=False))},
    ruecken={'*': lambda k: None, 'worker': lambda k: (ruecklast(k, 0xb08a52, (.17, .17, .09), .22), k.box(0x4a3728, (0, .37, -.13), (.13, .05, .06), b=0)), 'archer': lambda k: quiver(k, 4), 'archer_1': lambda k: quiver(k, 5), 'xbow': lambda k: quiver(k, 3), 'knight': lambda k: cape(k, KREM, 'v', .26, .12, flare=1.5), 'skirm': lambda k: ruecklast(k, LED25, (.13, .1, .05), .27), 'worker_1': lambda k: [k.rod(0x9a6c40, (-.1, .28 + i * .05, -.12), (.1, .28 + i * .05, -.12), .028, 5) for i in range(2)]},
    schild={'*': lambda k, p, ry: targe25(k, p, ry, .105), 'spear': lambda k, p, ry: targe25(k, p, -.35, .115, (LED25, LED2, T), False), 'spear_1': lambda k, p, ry: wappenschild(k, p, -.35, .1, .14), 'sword': lambda k, p, ry: targe25(k, p, -.35, .13, (T, LED25, T)), 'sword_1': lambda k, p, ry: None, 'knight': lambda k, p, ry: wappenschild(k, p, ry, .09, .125), 'rider_1': lambda k, p, ry: targe25(k, p, ry, .11, (T, KREM, T))},
    speer={'*': speer25, 'spear_1': lambda k, H: speer25(k, H, 1.12, 1.15), 'rider': lambda k, H: speer25(k, H, 1.18, .9), 'rider_1': lambda k, H: speer25(k, H, 1.2, 1.05, True)}, klinge={'*': dolch, 'sword': lambda k, H: korbschwert(k, H, .38), 'sword_1': lochaber}, lanze=lambda k, H: speer25(k, H, 1.22, 1.1, True),
    bogen=dict(L=.36, wood=0xb8793e, tip=T, rec=False), armbrust=xbow, signal=lambda k, H: horn(k, H), stab=stab25, linke={'healer': strauss, '*': lambda k, H: None}, fahne=fahne25f, bombe=bombe25,
    gewehr={'gunner': dict(L=.5, r=.026, lunte=True, stock=HOL25, metal=EIS2), 'musk': dict(L=.7, r=.014, lunte=True, stock=0x7a4a2a), 'skirm': dict(L=.84, r=.012, stock=HOL25), 'drag': dict(L=.34, r=.02, stock=0x7a4a2a, metal=EIS)},
    fass=fass25f,
    ross={'*': pony, 'scout': lambda k: pony(k, 0xb08a5a, 0x5a4030, False, KREM), 'rider': lambda k: pony(k, 0x6a4a36), 'rider_1': lambda k: pony(k, 0x9a948a, 0x4a4640, False, KREM, sock=0xe6dfd2), 'knight': lambda k: (pferd(k, 0xe4ddd0, 0xb8ac98, maehne='kurz', dick=1.04), decke(k, LANG, .2, T, KREM, KREM), brust(k, T, .28), zaum(k, LED2, GOLD), SY)[-1], 'drag': lambda k: pony(k, 0x4a3428, 0x1f1713, False, ROT25)},
    sitz={'*': (WOL, LED2), 'scout': (KREM, LED2), 'knight': (T, EIS), 'rider_1': (LED25, SCHW), 'rider': (LED25, LED2), 'drag': (BLA, SCHW)})
G25 = globals()
# ====================================================================== eigene Einheit: Highlander
from eigen import Neu
def u_f25(k): sparsam(figur(Neu(V25, {'*': 'sword'}, rumpf=lambda k: (kilt(k, SAF, 1.05), plaid(k, -1, .32, 1.05)), kopf=lambda k: bonnet(k, BLA, KREM, T, ROT25, HAR, True, .138), arm=a_(SAF, None, 1.04, stulpe(LED2)), bein=lambda k: knie(k, KREM, ROT25, LED2, 1.05), klinge=lambda k, H: korbschwert(k, H, .52), schild=lambda k, p, ry: targe25(k, p, -.35, .15, (LED25, T, LED25), True, 10)), 'sword'), G25)(k)
def g25(k): kopf25(k, HAR, True, .05); baerenfell(k)
ALL = {n: U(sparsam(figur(V25, r), G25)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f25{'_1' if r.endswith('_1') else ''}"]} | {'u_f25': U(u_f25)} | spaete(V25, g25, EIS, KREM, G25)
