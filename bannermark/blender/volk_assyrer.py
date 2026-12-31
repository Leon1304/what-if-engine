# Trachten des Volkes 35 Assyrer (siehe tracht.py): knöchel- und knielange Gewänder mit Fransensaum und schräg gewickeltem Fransenschal, Schuppenpanzer, hoher Spitzhelm mit Wangenklappen,
# breiter gelockter Bart, gewölbte Rundschilde und Rohrschilde, Stirnbänder mit Rosette. Dazu die eigene Einheit u_f35 (Belagerungsturm mit zwei Bogenschützen).
from tracht import *
from neuvolk import spaete, sparsam
import spaet as SP
H35, HA35 = 0xb87d54, 0x1d1512
WEIS, KREM, SAF, BLA, ROT35, PURP, GEL, LED35, HOL35, BRO, BRO2, EIS, EIS2 = 0xf4ecda, 0xdcc59a, 0xd9922e, 0x23539f, 0xa8402c, 0x6a2f4e, 0xf0b52e, 0x5a3826, 0x7c4f30, 0xcf9440, 0x9c6a2c, 0xaab2ba, 0x7e868e
ROHR, ROHR2 = 0xd8b566, 0xa88442
# ---------- Rumpf ----------
def fransen(k, y, r, c, w=1., n=10, l=.032):
    """Fransensaum: Zackenkranz unter der Kante"""
    P = [(math.sin(i / n * TAU), math.cos(i / n * TAU) * .82) for i in range(n + 1)]; two(k, [(x * r * w, y, z * r * w) for x, z in P] + [((P[i][0] + P[i + 1][0]) / 2 * r * w * 1.09, y - l, (P[i][1] + P[i + 1][1]) / 2 * r * w * 1.09) for i in range(n)], [(i, n + 1 + i, i + 1) for i in range(n)], c, mt(c))
def gewand(k, c=T, borte=GEL, w=1., gurt=LED35, lang=True, schal_=WEIS, unter=None):
    """Gewand mit breiter Borte, Fransen und schräg gewickeltem Schal"""
    u = unter or c; torso(k, c, mt(c), u, mt(u), gurt, w, lang); y0, r = (.055, .151) if lang else (.12, .129)
    lat(k, [(r * w * 1.01, y0), (r * w * .985, y0 + .03)], borte, 8, s=(1, 1, .82), cap=False, m=mt(borte)); fransen(k, y0 + .002, r, WEIS if borte != WEIS else GEL, w)
    if schal_:                                                          # Schal: von der Schulter zur Hüfte, dann schräg über den Rock
        two(k, [(-.085 * w, .41, .062 * w), (-.03 * w, .425, .074 * w), (.098 * w, .25, .074 * w), (.06 * w, .235, .094 * w)], [(3, 2, 1, 0)], schal_, mt(schal_)); a, b = y0 + .03, .225; q = r / .151      # drei Punkte je Kante, damit der Schal dem runden Rock folgt
        two(k, [(.09 * w, b, .088 * w), (.035 * w, b, .104 * w), (-.03 * q * w, a + .075, .122 * q ** .5 * w), (.02 * q * w, a + .025, .131 * q ** .5 * w), (-.105 * q * w, a + .035, .1 * q * w), (-.065 * q * w, a, .127 * q * w)], [(0, 1, 2, 3), (3, 2, 4, 5)], schal_, mt(schal_))
def schuppen35(k, w=1.05, c=EIS, c2=BRO, n=3): ringe(k, c, c2, n, w)
def harnisch(k, c=EIS, c2=BRO, w=1.04, borte=GEL, lang=False, unter=T, n=3):
    """Kurzes Gewand in Spielerfarbe, darüber Schuppenpanzer mit breitem Gurt"""
    gewand(k, T, borte, w, LED35, lang, None, unter); schuppen35(k, w * 1.02, c, c2, n); lat(k, [(.112 * w, .215), (.112 * w, .25)], T, 8, s=(1, 1, .8), cap=False)
def umhang35(k, c=T, l=.27): cape(k, c, mt(c), l, .12, flare=1.45)
# ---------- Kopf ----------
def bart35(k, l=.115, w=.105, c=HA35):
    """Eckiger, in Lagen gelockter Bart"""
    k.box(c, (0, .49 - l, .062), (w, l, .058), b=0); [k.box(0x4a3226, (0, .49 - l * q, .0635), (w * 1.02, .012, .06), b=0) for q in (.38, .72)]
def kopf35(k, bart_=True, locken=True):
    head(k, H35, HA35, None, hairs=not locken); bart_ and bart35(k, .115 if bart_ is True else bart_); locken and k.box(HA35, (0, .42, -.068), (.15, .117, .06), b=0)
def kamm35(k, c, n=5):
    """Stehender Haarkamm von der Stirn bis in den Nacken"""
    P = [(math.cos(PI * i / n), math.sin(PI * i / n)) for i in range(n + 1)]; A, I = [(y * .13 - .02, .66 + x * .15) for y, x in P], [(y * .07 - .02, .64 + x * .045) for y, x in P]
    k.add([(e * .018, y, z) for q in (A, I) for z, y in q for e in (-1, 1)], [f for i in range(n) for f in ((2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2), (2 * i + 1, 2 * (n + 1 + i) + 1, 2 * (n + 1 + i) + 3, 2 * i + 3), (2 * i + 2, 2 * (n + 1 + i) + 2, 2 * (n + 1 + i), 2 * i))], c, mt(c), jit=.05)
def spitzhelm(k, c=BRO, band=T, h=.8, busch_=None, bart_=True, klappen=True):
    """Hoher Kegelhelm mit Stirnband und Wangenklappen"""
    kopf35(k, bart_); glocke(k, [(.103, .535), (.1, .585), (.075, .665), (.03, h - .045), (0, h)], [band, c, tint(c, 1.08), c], 8); klappen and [two(k, [(q * .1, .55, .045), (q * .1, .55, -.03), (q * .092, .44, .0), (q * .08, .44, .05)], [(0, 1, 2, 3)], tint(c, .9)) for q in (1, -1)]
    if busch_: kamm35(k, busch_)
def stirnband(k, c=T, bart_=True): kopf35(k, bart_); lat(k, [(.0945, .575), (.082, .622), (0, .645)], HA35, 10, (0, 0, -.006), PI / 10); lat(k, [(.0995, .548), (.0985, .58)], c, 10, (0, 0, -.006), PI / 10, cap=False, m=mt(c)); k.cyl(GEL, (0, .57, .094), .022, .01, 6, 1, (PI / 2, 0, 0)); two(k, [(.0, .575, -.1), (.045, .575, -.095), (.06, .44, -.14), (.02, .44, -.145)], [(0, 1, 2, 3)], c, mt(c))
def kappe35(k, c=T, band=GEL, h=.66, dorn=None, bart_=True):
    """Kegelstumpf-Tiara mit Bändern; dorn = kleine Spitze (König, Heiler)"""
    kopf35(k, bart_); lat(k, [(.1, .545), (.098, .58), (.08, h)], [band, c], 9, (0, 0, -.004), cap=tint(c, 1.) if c != T else None, m='v') if c != T else (lat(k, [(.1, .545), (.098, .58)], band, 9, (0, 0, -.004), cap=False), lat(k, [(.098, .58), (.08, h)], T, 9, (0, 0, -.004), m='t')); dorn and k.cone(dorn, (0, h - .005, -.004), .042, .075, 7)
def schleier35(k, c=WEIS): head(k, H35, HA35, hairs=True); glocke(k, [(.097, .545), (.1, .6), (.07, .645), (0, .655)], c, 8, m=mt(c)); nackentuch(k, c, .59, .24, .1, .15, .045, 6, .8); glocke(k, [(.106, .57), (.107, .597)], T if c != T else GEL, 8, cap=False, m='t' if c != T else 'v')
# ---------- Schilde und Waffen ----------
def wolb(k, p, ry, r=.14, C=(T,), rand=BRO): rund(k, p, ry, r, C, rand, rand, 10, .055, 1.1)     # gewölbter Rundschild
def rohrschild(k, p, ry, s=1.):
    """Rechteckiger Schild aus Rohrbündeln"""
    w, h = .1 * s, .185 * s
    with k.at(p, ry): k.box(LED35, (0, -h, -.008), (w * 2.15, h * 2.06, .014), b=0); [k.box(ROHR if i % 2 else ROHR2, ((i - 1.5) * w * .5, -h * .97, .002), (w * .47, h * 1.94, .02), b=0) for i in range(4)]; [k.box(T, (0, h * y, .008), (w * 2.05, h * .34, .02), b=0, m='t') for y in (-.75, .4)]; k.cone(BRO, (0, -.005, .016), .04 * s, .035, 6, (PI / 2, 0, 0))
def setzschild(k, p, ry=-.12, h=.78, w=.17):
    """Mannshoher Setzschild aus Rohr, oben nach hinten umgebogen, innen Griff und Stütze"""
    x, y, z = p
    with k.at((x, -y_unten(p), z), ry):
        n = 4; P = [(-.0, .0), (.012, .3), (.0, h * .74), (-.055, h * .92), (-.15, h)]          # Profil (Tiefe, Höhe)
        for i in range(n):
            x0, x1 = -w + 2 * w * i / n, -w + 2 * w * (i + 1) / n; c = ROHR if i % 2 else ROHR2
            for (a, u), (b, v) in zip(P, P[1:]): k.add([(x0, u, a + .012), (x1, u, a + .012), (x1, v, b + .012), (x0, v, b + .012)], [(0, 1, 2, 3)], c); 
        for (a, u), (b, v) in zip(P, P[1:]): k.add([(-w, u, a - .012), (w, u, a - .012), (w, v, b - .012), (-w, v, b - .012)], [(3, 2, 1, 0)], ROHR2); [k.add([(e * w, u, a + .012), (e * w, u, a - .012), (e * w, v, b - .012), (e * w, v, b + .012)], [(0, 1, 2, 3)[::e]], LED35) for e in (1, -1)]
        k.box(T, (0, .1, .008), (w * 2.04, .13, .034), b=0, m='t'); k.box(T, (0, .4, .012), (w * 2.04, .13, .034), b=0, m='t'); k.box(BRO, (0, .285, .014), (w * 2.05, .03, .038), b=0)
def y_unten(p): return SHO                                                # der Schild steht auf dem Boden: Arm-Ursprung liegt in Schulterhöhe
def speer35(k, H, L=.94, s=1.15, c=EIS):
    """Stoßspeer mit langem Blatt und Quaste"""
    b, a = schaft(k, H, L, -.26, HOL35, .0125); klinge_(k, b, a, [(-.012, -.02), (.012, -.02), (.032 * s, .05 * s), (.026 * s, .13 * s), (0, .21 * s), (-.026 * s, .13 * s), (-.032 * s, .05 * s)], c, .013); k.cone(T, (b[0], b[1] - .03, b[2] - .003), .03, -.09, 5, m='t')
def schwert35(k, H, L=.36): swordw(k, H, L, .042, 0xdfe4e9, GEL, .5)
def keule35(k, H, L=.32):
    """Streitkolben mit Steinkopf"""
    with k.at(H, 0, 1, .5): k.rod(HOL35, (0, -.12, 0), (0, L, 0), .015, 5); lat(k, [(.02, L - .05), (.052, L - .01), (.052, L + .045), (.02, L + .08)], WEIS, 7, cap=WEIS); k.cyl(BRO, (0, L - .06, 0), .022, .03, 5); k.cyl(T, (0, .02, 0), .02, .07, 5, m='t')
def standarte(k, H):
    """Feldzeichen: Scheibe des Gottes auf dem Stier, Quasten, Tuch"""
    x, y, z = mast_(k, H, 1.12, c=HOL35, knauf=None); k.cyl(GEL, (x, y + .06, z + .012), .1, .02, 10, 1, (PI / 2, 0, 0)); k.cyl(GEL, (x, y + .06, z - .012), .1, .004, 10, 1, (-PI / 2, 0, 0)); k.cyl(T, (x, y + .06, z + .032), .062, .006, 8, 1, (PI / 2, 0, 0), m='t'); [k.cone(ROT35, (x + q * .1, y + .0, z), .024, -.1, 4) for q in (1, -1)]
    tuch(k, x, y - .1, z, .36, .38, 'zungen', T, lambda k: zeichen(k, [(-.02, -.1), (.02, -.1), (.02, .0), (.09, .03), (.05, .06), (.02, .04), (0, .11), (-.02, .04), (-.05, .06), (-.09, .03), (-.02, .0)], GEL), GEL)
def palmstab(k, H):
    """Heilerstab mit Palmette"""
    x, y, z = stab_(k, H, .62, c=HOL35); fan(k, (x, y - .01, z), .02, .12, 5, 1.0, [(GEL, 'v'), (0x7fae4a, 'v')], -.05, .02); licht(k, (x, y + .03, z + .035), .05); k.cyl(T, (x, y - .1, z), .02, .05, 5, m='t')
def eimer(k, H): lat(k, [(.03, -.1), (.04, -.04)], BRO, 7, (H[0], H[1], H[2] + .01), cap=0x4a9ab8); k.tube(BRO, [(H[0] - .035, H[1] - .04, H[2] + .01), (H[0], H[1], H[2] + .01), (H[0] + .035, H[1] - .04, H[2] + .01)], .007, 3)      # Weiheimer
def feuertopf(k, H): lat(k, [(.025, -.07), (.056, -.02), (.03, .025), (.034, .045)], [0x9a4a2e, T, BLA], 7, (H[0], H[1], H[2] + .05), cap=0x2a1c18); k.ball(0xffb04a, (H[0], H[1] + .06, H[2] + .05), (.022, .034, .022), 0, m='g')
def koecher35(k, n=4):
    """Verzierter Köcher schräg auf dem Rücken, offener Deckel"""
    k.box(LED35, (.02, .2, -.115), (.075, .24, .055), (-.05, 0, -.3), b=0); [k.box(c, (.02 - math.sin(-.3) * d, .2 + d * .955, -.115), (.08, .03, .06), (-.05, 0, -.3), b=0, m=mt(c)) for d, c in ((.03, GEL), (.13, T), (.2, GEL))]; [k.box(0xf7f2e6, (.075 + i * .02, .43 + (i % 2) * .015, -.125), (.013, .06, .013), (0, 0, -.3), b=0) for i in range(n)]
# ---------- Reittier ----------
def ross35(k, c=0x7a4a2c, mane=0x1f1612, lang=False, c2=GEL, **kw):
    """Pferd mit Quastenzaum, hohem Stirnbusch und Fransendecke; lang = lange Decke, die auch die Kruppe deckt"""
    pferd(k, c, mane, maehne='kurz', **kw)
    if lang:
        decke(k, LANG, .22, T, c2, WEIS)
        two(k, [(-.147, .22, -.33), (0, .3, -.35), (.147, .22, -.33), (.134, .489, -.33), (.062, .604, -.33), (-.062, .604, -.33), (-.134, .489, -.33)], [(0, 1, 2, 3, 4, 5, 6)], T, 't')
    else: decke(k, [(-.2, .108), (.13, .12)], .32, T, c2, WEIS)
    zaum(k, ROT35, GEL); gurt(k, LED35, ROT35, 5); busch(k, (0, .755, .335), .17, .042, T); return SY
V35 = Volk(35, H35,
    bein={'*': lambda k: barfuss(k, H35, LED35, LED35), 'spear_1': lambda k: barfuss(k, H35, LED35, BRO), 'sword': lambda k: barfuss(k, H35, LED35, WEIS), 'sword_1': lambda k: hose(k, BLA, LED35, 1.02, EIS), 'archer_1': lambda k: hose(k, KREM, LED35), 'xbow': lambda k: hose(k, KREM, LED35), 'gunner': lambda k: hose(k, KREM, LED35), 'musk': lambda k: hose(k, WEIS, LED35, 1.03, LED35), 'skirm': lambda k: hose(k, SAF, LED35), 'gren': lambda k: hose(k, ROT35, LED35, 1.05), 'healer': lambda k: barfuss(k, H35, WEIS, WEIS)},
    arm={'*': a_(H35, zier=oberarm(T)), 'scout': a_(H35), 'worker': a_(H35), 'worker_1': a_(T, zier=stulpe(GEL)), 'spear': a_(T), 'spear_1': a_(T, zier=stulpe(BRO)), 'sword': a_(H35, zier=stulpe(GEL)), 'sword_1': a_(EIS, zier=stulpe(BRO, 1.08)), 'archer': a_(H35, zier=stulpe(LED35)), 'archer_1': a_(T, zier=stulpe(LED35)), 'xbow': a_(KREM, zier=stulpe(LED35)), 'healer': a_(WEIS, zier=stulpe(GEL)), 'banner': a_(T, zier=stulpe(GEL)), 'knight': a_(EIS), 'rider': a_(H35, zier=stulpe(GEL)), 'rider_1': a_(EIS2, zier=stulpe(BRO)), 'gunner': a_(H35, None, 1.05, stulpe(LED35, 1.08)), 'musk': a_(T, zier=stulpe(WEIS)), 'skirm': a_(SAF, zier=stulpe(T)), 'gren': a_(ROT35, None, 1.06, stulpe(LED35, 1.08)), 'keg': a_(H35, None, 1.08), 'drag': a_(T, zier=stulpe(GEL))},
    rumpf={'*': lambda k: gewand(k), 'worker': lambda k: gewand(k, T, WEIS, 1., LED35, False, None), 'worker_1': lambda k: gewand(k, T, WEIS, 1.02, GEL, True, SAF), 'scout': lambda k: gewand(k, T, SAF, .99, LED35, False, SAF), 'spear': lambda k: gewand(k, T, WEIS, 1., LED35, False, WEIS), 'spear_1': lambda k: harnisch(k, BRO, BRO2, 1.03, WEIS), 'sword': lambda k: gewand(k, T, GEL, 1.02, ROT35, False, ROT35), 'sword_1': lambda k: harnisch(k, EIS, BRO, 1.06, GEL),
           'archer': lambda k: gewand(k, T, WEIS, .99, LED35, False, KREM), 'archer_1': lambda k: harnisch(k, EIS2, EIS, 1.02, GEL, True), 'xbow': lambda k: (gewand(k, T, KREM, 1.01, LED35, False, None), strap(k, 1, LED35, .03)), 'healer': lambda k: (gewand(k, WEIS, T, 1.04, T, True, T), kragen(k, T, .13, .37, .445, 8)), 'banner': lambda k: (gewand(k, T, GEL, 1.05, GEL, True, PURP), kragen(k, GEL, .128, .375, .44, 8)), 'knight': lambda k: harnisch(k, EIS, GEL, 1.06, GEL, n=2), 'rider': lambda k: gewand(k, T, WEIS, 1., LED35, False, WEIS), 'rider_1': lambda k: harnisch(k, BRO, BRO2, 1.03, WEIS),
           'gunner': lambda k: (gewand(k, T, LED35, 1.03, LED35, False, None), schuerze(k, LED35, .12, .16, .1, .108), strap(k, 1, LED35, .03)), 'musk': lambda k: (gewand(k, T, WEIS, 1.03, WEIS, True, None), strap(k, 1, WEIS, .03), tasche(k, LED35, -1)), 'skirm': lambda k: (gewand(k, T, SAF, 1., LED35, False, None), strap(k, 1, SAF, .032)), 'gren': lambda k: (gewand(k, T, ROT35, 1.06, LED35, False, None), tasche(k, LED35, -1), strap(k, -1, LED35, .03)), 'drag': lambda k: (gewand(k, T, GEL, 1.02, LED35, False, None), strap(k, 1, WEIS, .028)), 'keg': lambda k: (gewand(k, T, LED35, 1.06, LED35, False, None), schuerze(k, LED35, .13, .16, .1, .112))},
    kopf={'*': lambda k: spitzhelm(k), 'worker': lambda k: stirnband(k, T), 'worker_1': lambda k: schleier35(k, WEIS), 'scout': lambda k: stirnband(k, SAF), 'spear': lambda k: spitzhelm(k, BRO, T, .76), 'spear_1': lambda k: spitzhelm(k, BRO, WEIS, .8, T), 'sword': lambda k: spitzhelm(k, BRO, ROT35, .78), 'sword_1': lambda k: spitzhelm(k, EIS, GEL, .84), 'archer': lambda k: stirnband(k, WEIS), 'archer_1': lambda k: spitzhelm(k, EIS, T, .8), 'xbow': lambda k: spitzhelm(k, LED35, T, .74, None, True, False), 'healer': lambda k: kappe35(k, WEIS, T, .67, GEL, .07), 'banner': lambda k: kappe35(k, T, GEL, .69, GEL, .07), 'knight': lambda k: spitzhelm(k, EIS, GEL, .82, T), 'rider': lambda k: spitzhelm(k, BRO, T, .76), 'rider_1': lambda k: spitzhelm(k, BRO, WEIS, .82),
          'gunner': lambda k: stirnband(k, ROT35), 'musk': lambda k: kappe35(k, T, WEIS, .7), 'skirm': lambda k: stirnband(k, SAF), 'gren': lambda k: spitzhelm(k, LED35, ROT35, .73, None, True, True), 'drag': lambda k: spitzhelm(k, BRO, T, .76, None, True, False), 'keg': lambda k: stirnband(k, WEIS)},
    ruecken={'*': lambda k: None, 'worker_1': lambda k: zopf(k, HA35), 'archer': lambda k: koecher35(k, 3), 'archer_1': lambda k: koecher35(k, 4), 'xbow': lambda k: koecher35(k, 3), 'sword_1': lambda k: umhang35(k, T), 'banner': lambda k: umhang35(k, PURP, .28), 'skirm': lambda k: ruecklast(k, ROHR, (.14, .13, .05), .25), 'gunner': lambda k: ruecklast(k, LED35, (.13, .1, .05), .26)},
    schild={'*': lambda k, p, ry: wolb(k, p, ry, .12), 'spear': lambda k, p, ry: rohrschild(k, (p[0], p[1] - .02, p[2] + .01), -.35), 'spear_1': lambda k, p, ry: wolb(k, p, -.36, .165, (T,), BRO), 'sword': lambda k, p, ry: wolb(k, p, -.36, .135, (T, T, WEIS)), 'sword_1': lambda k, p, ry: wolb(k, p, -.36, .15, (T,), EIS), 'rider_1': lambda k, p, ry: wolb(k, p, ry, .12, (T, WEIS)), 'knight': lambda k, p, ry: wolb(k, p, ry, .125, (T,), GEL)},
    speer={'*': speer35, 'spear_1': lambda k, H: speer35(k, H, 1.06, 1.3), 'rider_1': lambda k, H: speer35(k, H, 1.04, 1.2)}, klinge={'*': schwert35, 'sword': keule35, 'sword_1': lambda k, H: schwert35(k, H, .43)}, lanze=lambda k, H: speer35(k, H, 1.2, 1.4),
    bogen=dict(L=.32, wood=0x6a3a20, rec=True, tip=GEL), armbrust=xbow, signal=horn, stab=palmstab, linke={'healer': eimer, '*': lambda k, H: None}, fahne=standarte, bombe=feuertopf,
    gewehr={'gunner': dict(L=.54, r=.019, lunte=True, stock=HOL35, metal=0x9a6a2c), 'musk': dict(L=.72, r=.015, lunte=True, stock=0x6a4024), 'skirm': dict(L=.8, r=.012, stock=HOL35), 'drag': dict(L=.46, r=.015, stock=0x6a4024)},
    fass=lambda k: (lat(k, [(.06, 0), (.125, .07), (.125, .16), (.07, .23), (.08, .25)], [0x9a4a2e, T, 0x9a4a2e, BLA], 9, cap=0x2a1c18), funke(k, LUNTE)),
    ross={'*': ross35, 'scout': lambda k: ross35(k, 0xb98a58, 0x3a2a20), 'rider_1': lambda k: ross35(k, 0x3f2c22, 0x15100d, sock=0xeee4d0), 'knight': lambda k: (ross35(k, 0xe8e0d0, 0x4a3a30, True), rossstirn(k, BRO), brust(k, BRO, .32, .318, False))[0], 'drag': lambda k: ross35(k, 0x8f5a34, 0x2a1d16)},
    sitz={'*': (H35, LED35), 'rider_1': (BLA, LED35), 'knight': (EIS2, LED35), 'drag': (WEIS, LED35)})
G35 = globals()
# ====================================================================== eigene Einheit: Belagerungsturm mit Bogenschützen (Räder wheel0–wheel3, sonst alles fest)
FELL, FELL2, FELL3 = 0x9c6a42, 0x7a4e32, 0xc29a68
def rad35(k, i, p, r=.18, w=.085):
    """Speichenrad mit Eisenreif; alle vier gleich gebaut"""
    with k.part(f'wheel{i}', p):
        n = 12; C_ = [(math.cos(j / n * TAU), math.sin(j / n * TAU)) for j in range(n)]; q = r * .74
        k.add([(x, u * r, v * r) for x in (-w / 2, w / 2) for u, v in C_], [(j, (j + 1) % n, n + (j + 1) % n, n + j) for j in range(n)], 0x5a4a42)
        for e in (1, -1): k.add([(e * w / 2, u * s, v * s) for s in (r, q) for u, v in C_], [(j, (j + 1) % n, n + (j + 1) % n, n + j)[::e] for j in range(n)], 0x6a4228)
        k.add([(x, u * q, v * q) for x in (-w / 2, w / 2) for u, v in C_], [(n + j, n + (j + 1) % n, (j + 1) % n, j) for j in range(n)], 0x4c3322); [k.beam(HOL35, (0, -math.cos(a) * q, -math.sin(a) * q), (0, math.cos(a) * q, math.sin(a) * q), w * .55, .034, 0) for a in (0, PI / 3, -PI / 3)]; k.cyl(BRO, (-w * .75, 0, 0), .045, w * 1.5, 7, 1, (0, 0, -PI / 2))
def schuetze(k, p, ry, rumpf, kopf, haut=H35, aermel=EIS):
    """Bogenschütze ohne bewegliche Teile auf der Plattform, Bogen im Anschlag"""
    with k.at(p, ry):
        [(k.rod(haut, (q * .052, .2, 0), (q * .052, .02, 0), .04, 5, .85), k.box(LED35, (q * .052, .0, .016), (.06, .035, .1), b=0)) for q in (1, -1)]; rumpf(k); kopf(k); koecher35(k, 3)
        with k.at((SX, SHO, 0)): bowR(k, aermel, mt(aermel), haut)
        with k.at((-SX, SHO, 0)): bowL(k, aermel, mt(aermel), haut, .3, 0x6a3a20, True, GEL)
def u_f35(k):
    k.ao = .3; X, Z = .4, .52
    [rad35(k, i, (s * .46, .18, z)) for i, (s, z) in enumerate(((1, .36), (-1, .36), (1, -.36), (-1, -.36)))]; [k.rod(LED35, (-.42, .18, z), (.42, .18, z), .028, 5) for z in (.36, -.36)]
    k.box(HOL35, (0, .2, 0), (X * 2 - .06, .08, Z * 2), b=0)
    # Unterbau: lederbespannte Wände in Lagen, unten Fransen, vorn Schlitz für den Rammbalken
    H = 1.16; Y = [.24, .5, .74, .96, H]; T_ = lambda y: 1 - .1 * (y - .24) / (H - .24)
    for j, (a, b) in enumerate(zip(Y, Y[1:])):
        ta, tb = T_(a), T_(b); o = .022
        for r, L, D in ((0, X, Z), (PI, X, Z), (PI / 2, Z, X), (-PI / 2, Z, X)):
            with k.at((0, 0, 0), r):
                if r == 0 and j == 1: S = ((-L, -.13), (.13, L))
                else: S = ((-L, 0), (0, L))
                for i, (u, v) in enumerate(S):
                    c = T if (j == 2) or (j == 0 and r in (PI / 2, -PI / 2)) else (FELL, FELL2, FELL3)[(i + j + int(r * 2)) % 3]; k.add([(u * ta, a, D * ta + o), (v * ta, a, D * ta + o), (v * tb, b, D * tb), (u * tb, b, D * tb)], [(0, 1, 2, 3)], c, mt(c), jit=.04)
    with k.at((0, 0, 0)):                                               # Zackenränder der untersten Felle
        for r, L, D in ((0, X, Z), (PI, X, Z), (PI / 2, Z, X), (-PI / 2, Z, X)):
            with k.at((0, 0, 0), r): n = 5; [two(k, [(-L + 2 * L * i / n, .26, D + .024), (-L + 2 * L * (i + 1) / n, .26, D + .024), (-L + 2 * L * (i + .5) / n, .17, D + .028)], [(0, 1, 2)], FELL2) for i in range(n)]
    [k.beam(HOL35, (x * (X + .012), .22, z * (Z + .012)), (x * (X * .9 + .012), H + .02, z * (Z * .9 + .012)), .062, .062, 0) for x in (1, -1) for z in (1, -1)]
    [[k.cyl(BRO, (x, .84, e * Z * .945), .05, .03, 7, 1, (e * PI / 2, 0, 0)) for x in (-.2, .2)] for e in (1, -1)]; [[k.cyl(BRO, (e * X * .945, .84, z), .05, .03, 7, 1, (0, 0, -e * PI / 2)) for z in (-.26, .0, .26)] for e in (1, -1)]
    # Rammbalken im Schlitz, Widderkopf aus Bronze
    k.box(0x1d1512, (0, .51, Z * .955), (.25, .22, .03), b=0); k.rod(HOL35, (0, .62, .2), (0, .59, .9), .062, 7); [k.cyl(EIS2, (0, .6 - .02 * i, .62 + i * .17), .07, .04, 7, 1, (PI / 2, 0, 0)) for i in range(2)]; k.cone(BRO, (0, .588, .87), .1, .24, 6, (PI / 2, 0, 0)); [k.tube(GEL, [(q * .06, .64, .9), (q * .14, .68, .85), (q * .16, .6, .86), (q * .12, .555, .93)], [.03, .027, .02, .006], 5) for q in (1, -1)]
    # Plattform mit Brüstung aus Rohrschilden und Zinnen
    k.box(HOL35, (0, H, 0), (X * 2 + .06, .06, Z * 2 + .02), b=0); [k.box(LED35, (0, H - .06, z), (X * 2 + .1, .06, .07), b=0) for z in (.36, -.36)]; y = H + .06
    for x in (-.3, 0, .3): k.box(ROHR if x else T, (x, y, Z - .01), (.28, .24, .035), b=0, m='v' if x else 't'); k.box(T if x else GEL, (x, y + .24, Z - .01), (.14, .075, .036), b=0, m='t' if x else 'v')
    for e in (1, -1): [k.box(T if i == 1 else ROHR, (e * (X + .01), y, .3 - i * .32), (.035, .24, .29), b=0, m='t' if i == 1 else 'v') for i in range(3)]; [k.box(GEL if i == 1 else T, (e * (X + .01), y + .24, .3 - i * .32), (.036, .075, .15), b=0, m='v' if i == 1 else 't') for i in range(3)]
    # Leiter hinten
    [k.rod(HOL35, (e * .13, .2, -Z - .1), (e * .12, H + .22, -Z + .015), .02, 4) for e in (1, -1)]; [k.rod(HOL35, (-.13, .3 + i * .17, -Z - .09 + i * .016), (.13, .3 + i * .17, -Z - .09 + i * .016), .014, 4) for i in range(6)]
    schuetze(k, (.19, y, .12), .1, lambda k: harnisch(k, EIS, BRO, 1.02, GEL), lambda k: spitzhelm(k, EIS, T, .8)); schuetze(k, (-.2, y, -.06), .1, lambda k: harnisch(k, BRO, BRO2, 1.02, WEIS), lambda k: spitzhelm(k, BRO, T, .8), aermel=T)
    x, y1, z = -.33, y, -Z + .06; k.rod(HOL35, (x, y1, z), (x, y1 + 1.05, z), .018, 5); k.cyl(GEL, (x, y1 + 1.1, z + .01), .075, .02, 9, 1, (PI / 2, 0, 0)); k.cyl(GEL, (x, y1 + 1.1, z - .0), .075, .004, 9, 1, (-PI / 2, 0, 0)); wehend(k, (x, y1 + .98, z), .4, .26, T, .4)
def g35(k): spitzhelm(k, BRO, GEL, .9, T, True, True); SP.schildchen(k, GEL, .62, .035, .05, .108)
ALL = {n: U(sparsam(figur(V35, r), G35)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f35{'_1' if r.endswith('_1') else ''}"]} | {'u_f35': U(sparsam(u_f35, G35))} | spaete(V35, g35, BRO, WEIS, G35)
