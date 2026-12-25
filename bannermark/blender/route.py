# Handelsroute (js/route.js, js/routeview.js): Handelsposten mit Fahne, Pferdegespann, Kutsche, Lok mit Tender und Wagen, Gleisstück, Prellbock, Handelssegler und Raddampfer.
# Vorderseite und Fahrtrichtung +z. Die Wagen gehören den freien Händlern (feste Farben), nur der Posten trägt Spielerfarbe.
from common import *
import sea, late
RED, REDD, CREAM_, GRN, GRND, IRON_, BRASS_ = 0xa83a2c, 0x7e2a22, 0xe9dcc0, 0x3f6b4c, 0x2f5039, 0x353a40, 0xd9a94a
def wheels2(k, name, x, y, z, r, c=WOOD2, rim=IRON_, n=12, sp=8, w=.045):
    """Radpaar als ein Teil (dreht um die Achse)"""
    with k.part(name, (0, y, z)):
        for s in (1, -1):
            k.cyl(rim, (s * x - w / 2, 0, 0), r, w, n, 1, (0, 0, -PI / 2)); k.cyl(c, (s * x - w / 2 - .004, 0, 0), r * .86, w + .008, n, 1, (0, 0, -PI / 2)); k.cyl(BRASS_, (s * x - w / 2 - .016, 0, 0), r * .24, w + .032, 7, 1, (0, 0, -PI / 2))
            for i in range(sp): a = i / sp * TAU; k.box(tint(c, .62), (s * (x + w / 2 + .006), math.cos(a) * r * .5 - r * .3, math.sin(a) * r * .5), (.008, r * .6, r * .12), (a, 0, 0), b=0)
        k.rod(rim, (-x, 0, 0), (x, 0, 0), .02, 5)
def rt_post(k):
    """Handelsposten, 2×2 Zellen: Kontor aus Balken mit Vordach und Laderampe, Waage im Schild, Waren, hoher Mast mit Fahne"""
    yard(k, 2.8, 2.8, 0xa89468); k.ao = 1.0
    k.box(STONE2, (-.12, 0, -.42), (2.1, .16, 1.5), b=.03); W, D, H, z = 1.7, 1.0, .86, -.6
    for i in range(5): k.box(mix(0xa87444, 0x8a5a34, (i * .47) % 1), (-.12, .16 + i * H / 5, z), (W - (i % 2) * .02, H / 5 - .012, D - (i % 2) * .02), b=.015)
    [k.box(WOOD2, (-.12 + sx * (W / 2 - .02), .16, z + sz * (D / 2 - .02)), (.11, H + .02, .11), b=0) for sx in (1, -1) for sz in (1, -1)]
    broof(k, 'plank', (-.12, .16 + H, z), W, D, .56, 1.5, .16); gab(k, (-.12, .16 + H, z), W, D, .54, 0x9a6a3e)
    k.box(0x2b1f16, (-.12, .17, z + D / 2 + .005), (.38, .62, .03), b=0); k.box(WOOD2, (-.12, .8, z + D / 2 + .02), (.5, .06, .05), b=0); [k.box(WOOD2, (-.12 + s * .22, .17, z + D / 2 + .02), (.05, .64, .05), b=0) for s in (1, -1)]
    for s in (1, -1): x = -.12 + s * .56; k.box(WOOD2, (x, .4, z + D / 2 + .01), (.32, .36, .03), b=0); k.box(0xffd98a, (x, .43, z + D / 2 + .025), (.25, .29, .02), b=0, m='g'); k.box(WOOD2, (x, .43, z + D / 2 + .035), (.025, .29, .02), b=0); k.box(WOOD2, (x, .565, z + D / 2 + .035), (.25, .025, .02), b=0)
    # Vordach mit Streifen in Spielerfarbe über der Laderampe
    [k.rod(WOOD2, (x, .16, .28), (x, .82, .28), .035, 6) for x in (-1.0, -.12, .76)]; awn(k, (-.12, .98, -.09), 1.94, .44, .16, 8); k.box(CUT, (-.12, .15, .12), (2.06, .05, .5), b=.01); [k.box(tint(CUT, .8), (-.12, .2, -.08 + i * .13), (2.04, .006, .012), b=0) for i in range(1, 4)]
    # Aushängeschild: Waage
    k.rod(WOOD2, (1.3, 0, .66), (1.3, 1.36, .66), .045, 6); k.rod(WOOD2, (1.3, 1.3, .66), (.74, 1.3, .66), .026, 5); [k.rod(IRON_, (x, 1.3, .66), (x, 1.22, .66), .01, 4) for x in (1.16, .84)]
    k.box(0x5a3a22, (1.0, .82, .66), (.5, .4, .05), b=.01); k.box(CREAM_, (1.0, .85, .66), (.44, .34, .06), b=0)
    for s in (1, -1):
        g = .66 + s * .034; k.box(BRASS_, (1.0, .9, g), (.02, .22, .012), b=0); k.box(BRASS_, (1.0, 1.09, g), (.32, .024, .012), b=0); [(k.box(BRASS_, (1.0 + q * .14, .98, g), (.012, .11, .01), b=0), k.box(BRASS_, (1.0 + q * .14, .955, g), (.12, .03, .014), b=0)) for q in (1, -1)]
    # Waren
    crate(k, (-1.0, .2, .1), .3, .2, 0xe6a52e); crate(k, (-1.02, 0, .72), .34, -.15); crate(k, (-.98, .34, .72), .24, .5); barrel(k, (-.62, 0, .74), 1.0); barrel(k, (-.36, 0, .92), .9); [sack(k, p, c, .95) for p, c in (((.5, .2, .1), 0xd2b98a), ((.7, .2, .02), 0xc2a878), ((.16, 0, .72), 0xd2b98a), ((.34, 0, .86), 0xc8b088))]
    k.cyl(RED, (.52, .06, 1.02), .07, .4, 8, 1, (0, 0, -PI / 2)); k.cyl(0x3f7f9a, (.5, .06, 1.18), .065, .4, 8, 1, (0, 0, -PI / 2)); k.cyl(0xe0b050, (.52, .175, 1.1), .062, .36, 8, 1, (0, 0, -PI / 2)); [k.box(mix(CUT, WOOD, i * .3), (-.9 + i * .03, .02 + i * .055, 1.15), (.8, .05, .16), b=0) for i in range(3)]
    k.cyl(GLOW, (.38, .7, .3), .04, .09, 6, 1.2, m='g'); k.cone(IRON_, (.38, .8, .3), .07, .05, 6); k.rod(IRON_, (.38, .84, .3), (.38, .92, .28), .01, 4)
    # Mast mit Fahne und Banner in Spielerfarbe
    k.cyl(STONE2, (1.06, 0, -.95), .2, .16, 8, .85); k.rod(WOOD, (1.06, .1, -.95), (1.06, 2.75, -.95), .05, 7, .65); k.ball(GOLD, (1.06, 2.8, -.95), .075, 0); flag(k, (1.06, 2.42, -.95), .95, .56, 'swallow', PI)
    [k.blob(0x7f9a52, (x, .05, zz), (.12, .07, .1), 0, .1) for x, zz in ((-1.25, -1.2), (1.2, -.5), (.3, -1.3), (-1.3, .3))]; k.mark('spots', (0, 0, 1.2), PI)
def nag(k, x, c, mane):
    """Zugpferd ohne Beine, mit Kummet und Geschirr"""
    with k.at((x, 0, 0)):
        k.blob(c, (0, .44, 0), (.12, .13, .27), 1, .02); k.blob(c, (0, .47, .2), (.1, .12, .11), 1, .02); k.tube(c, [(0, .5, .22), (0, .65, .35), (0, .71, .4)], [.08, .06, .05], 7); k.blob(c, (0, .7, .48), (.046, .055, .105), 1, .02); [k.cone(c, (s * .03, .765, .4), .019, .055, 4) for s in (1, -1)]; [k.ball(0x1c1512, (s * .042, .725, .47), .012, 0) for s in (1, -1)]
        [k.box(mane, (0, .53 + i * .045, .19 + i * .037), (.024, .075, .055), (.5, 0, 0), b=0) for i in range(6)]; k.tube(mane, [(0, .5, -.26), (0, .44, -.34), (0, .27, -.37)], [.025, .036, .012], 5)
        k.cyl(0x5a3420, (0, .47, .245), .125, .05, 10, 1, (PI / 2 - .35, 0, 0)); k.cyl(RED, (0, .475, .262), .132, .018, 10, 1, (PI / 2 - .35, 0, 0)); k.box(0x4a2c1c, (0, .32, 0), (.25, .3, .03), b=.01); [k.box(0x4a2c1c, (s * .118, .45, .02), (.012, .025, .5), b=0) for s in (1, -1)]; k.box(0x4a2c1c, (0, .68, .5), (.1, .02, .02), b=0)
def rt_team(k):
    """Zwei Pferde nebeneinander; je Beinpaar-Stellung ein Teil (leg0–leg3), Deichsel dazwischen"""
    k.ao = .3; C = ((.17, 0x8a5230, 0x2a1d16), (-.17, 0x6b4226, 0x1f1510))
    for i, (dx, z) in enumerate(((.07, .19), (-.07, .19), (.07, -.19), (-.07, -.19))):
        with k.part(f'leg{i}', (0, .36, z)):
            for x, c, _ in C: k.rod(tint(c, .86), (x + dx, .03, 0), (x + dx, -.16, .012), .042, 5, .75); k.rod(tint(c, .7), (x + dx, -.16, .012), (x + dx, -.31, 0), .028, 5, .9); k.cyl(0x1f1713, (x + dx, -.36, .004), .036, .055, 6, .85)
    for x, c, m in C: nag(k, x, c, m)
    k.rod(WOOD2, (0, .36, .3), (0, .3, -.62), .018, 5); k.rod(WOOD2, (-.27, .33, -.42), (.27, .33, -.42), .016, 5); [k.rod(0x4a2c1c, (x + s * .11, .45, .22), (x + s * .1, .34, -.42), .008, 3) for x in (.17, -.17) for s in (1, -1)]
def rt_coach(k):
    """Handelskutsche: hoher Kasten mit Fenstern, Bock mit Kutscher, Kisten und Säcke auf dem Dach"""
    k.ao = .35; wheels2(k, 'wheel0', .27, .17, .4, .165, 0xc9973f); wheels2(k, 'wheel1', .28, .21, -.4, .205, 0xc9973f); k.box(WOOD2, (0, .24, 0), (.1, .06, 1.15), b=0); [k.tube(IRON_, [(s * .2, .27, z - .16), (s * .22, .23, z), (s * .2, .27, z + .16)], .014, 4) for s in (1, -1) for z in (.4, -.4)]
    S = [(-.34, .34), (-.42, .46), (-.42, .82), (.22, .82), (.26, .46), (.16, .33)]                       # Kasten von der Seite: (z, y)
    V = [(s * (.235 if y > .4 else .2), y, z) for s in (1, -1) for z, y in S]; n = len(S); k.add(V, [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], RED)
    for s in (1, -1):
        k.box(GOLD, (s * .238, .54, -.09), (.012, .018, .66), b=0); k.box(GOLD, (s * .238, .8, -.1), (.014, .022, .64), b=0)
        for z in (-.27, .09): k.box(0x2a3038, (s * .238, .6, z), (.012, .16, .14), b=0); k.box(0xffdf9a, (s * .241, .615, z), (.01, .13, .11), b=0, m='g')
        k.box(REDD, (s * .24, .4, -.09), (.012, .38, .19), b=0); k.box(CREAM_, (s * .243, .6, -.09), (.012, .16, .13), b=0); k.ball(GOLD, (s * .25, .56, -.02), .013, 0); k.box(IRON_, (s * .25, .3, -.09), (.1, .016, .14), b=0); k.cyl(GLOW, (s * .27, .62, .27), .024, .07, 6, 1.2, m='g'); k.cone(IRON_, (s * .27, .69, .27), .036, .04, 6)
    k.box(REDD, (0, .82, -.1), (.53, .04, .74), b=.01); [k.rod(BRASS_, (s * .25, .92, -.44), (s * .25, .92, .22), .01, 4) for s in (1, -1)]; [k.rod(BRASS_, (s * .25, .86, z), (s * .25, .92, z), .008, 4) for s in (1, -1) for z in (-.44, -.1, .22)]
    crate(k, (-.1, .86, -.26), .22, .1); crate(k, (.13, .86, -.3), .18, -.2, 0xe6a52e); sack(k, (.08, .86, -.02), 0xd2b98a, .8); sack(k, (-.12, .86, .04), 0xc2a878, .75); k.cyl(0x3f7f9a, (-.17, .9, .17), .05, .3, 7, 1, (0, 0, -PI / 2)); k.box(0x4a2c1c, (0, .4, -.5), (.4, .22, .14), b=.02); [k.box(BRASS_, (x, .4, -.5), (.03, .225, .145), b=0) for x in (-.12, .12)]
    k.box(WOOD2, (0, .5, .37), (.42, .05, .2), b=0); k.box(WOOD2, (0, .34, .5), (.38, .04, .16), (-.5, 0, 0), b=0); sea.mate(k, (.06, .46, .36), 0, (.1, .26, .2), (-.1, .26, .2), sit=True, skin=sea.SK2, hat='cap', hc=0x3a2a22, hm='v', coat=GRN, cm='v', s=1.0)
def rt_rail(k):
    """Gleisstück, 0,75 lang: drei Schwellen, zwei Schienen, Schotter"""
    k.ao = .2; V = [(-.52, 0, -.38), (.52, 0, -.38), (.52, 0, .38), (-.52, 0, .38), (-.4, .05, -.38), (.4, .05, -.38), (.4, .05, .38), (-.4, .05, .38)]; k.add(V, [(4, 7, 6, 5), (0, 3, 7, 4), (1, 5, 6, 2)], 0x9a9285, jit=.06); [k.box(mix(0x6a4a30, 0x54382a, k.R()), (k.R(-.01, .01), .035, -.25 + i * .25), (.74, .05, .11), b=0) for i in range(3)]; [k.box(0x9aa0a8, (s * .21, .085, 0), (.04, .045, .77), b=0) for s in (1, -1)]
def rt_loco(k):
    """Kleine Dampflok: Kessel, Dom, Trichterschornstein, Führerhaus, Kuhfänger, Laterne"""
    k.ao = .35; wheels2(k, 'wheel0', .2, .19, -.42, .185, RED, IRON_, 12, 6); wheels2(k, 'wheel1', .2, .19, -.02, .185, RED, IRON_, 12, 6); wheels2(k, 'wheel2', .2, .12, .5, .115, RED, IRON_, 12, 6)
    k.box(IRON_, (0, .22, 0), (.34, .08, 1.5), b=0); k.box(RED, (0, .27, .04), (.56, .04, 1.42), b=0); k.cyl(GRN, (0, .5, -.3), .2, 1.0, 14, 1, (PI / 2, 0, 0)); [k.cyl(BRASS_, (0, .5, z), .206, .025, 14, 1, (PI / 2, 0, 0)) for z in (-.1, .2, .5)]; k.cyl(IRON_, (0, .5, .7), .205, .05, 14, 1, (PI / 2, 0, 0)); k.cyl(0x4a5058, (0, .5, .745), .15, .02, 12, .9, (PI / 2, 0, 0)); k.ball(BRASS_, (0, .5, .775), .03, 0)
    k.cyl(IRON_, (0, .66, .56), .06, .26, 10); rev(k, [(.06, .0), (.13, .13), (.13, .17), (.085, .21), (.0, .21)], IRON_, 12, p=(0, .9, .56)); k.cyl(BRASS_, (0, 1.02, .56), .135, .025, 12)
    k.cyl(BRASS_, (0, .66, .22), .085, .12, 10); k.ball(BRASS_, (0, .78, .22), .083, 1); k.cyl(IRON_, (0, .66, -.04), .06, .1, 9); k.cyl(BRASS_, (.1, .7, -.12), .022, .1, 6, 1.3)
    k.box(GRN, (0, .3, -.53), (.54, .34, .42), b=.01); [k.box(GRND, (s * .25, .62, z), (.045, .36, .05), b=0) for s in (1, -1) for z in (-.34, -.72)]; k.box(GRN, (0, .64, -.33), (.5, .32, .03), b=0); [k.box(0xffdf9a, (s * .13, .72, -.312), (.13, .15, .02), b=0, m='g') for s in (1, -1)]; k.box(REDD, (0, .97, -.54), (.66, .05, .56), b=.015); [k.box(GOLD, (s * .272, .46, -.53), (.01, .02, .36), b=0) for s in (1, -1)]
    [k.box(IRON_, (s * .25, .16, .42), (.1, .12, .24), b=0) for s in (1, -1)]; [k.rod(0xb8bec6, (s * .262, .17, .32), (s * .262, .17, -.42), .018, 5) for s in (1, -1)]
    for i in range(-3, 4): k.rod(RED, (i * .035, .25, .77), (i * .085, .05, .93 - abs(i) * .035), .016, 4)
    k.box(RED, (0, .22, .76), (.52, .07, .05), b=0); k.box(IRON_, (0, .76, .68), (.11, .13, .1), b=0); k.cyl(0xffe6a0, (0, .825, .73), .045, .025, 9, 1, (PI / 2, 0, 0), m='g'); sea.mate(k, (.05, .28, -.56), 0, (.1, .28, .14), (-.1, .28, .14), skin=sea.SK2, hat='cap', hc=0x2a2f38, hm='v', coat=0x3a5570, cm='v', s=.9)
def bogie(k, L, c=RED): wheels2(k, 'wheel0', .2, .12, L, .115, c, IRON_, 10, 6); wheels2(k, 'wheel1', .2, .12, -L, .115, c, IRON_, 10, 6); k.box(IRON_, (0, .21, 0), (.3, .06, 1.2), b=0); k.rod(IRON_, (0, .23, .58), (0, .23, .72), .02, 4)
def rt_tender(k):
    """Kohlentender"""
    k.ao = .35; bogie(k, .33); k.box(GRN, (0, .26, 0), (.52, .3, 1.02), b=.01); k.box(GOLD, (0, .5, 0), (.53, .02, 1.03), b=0); k.box(GRND, (0, .54, 0), (.55, .03, 1.05), b=0); [k.rock(mix(0x24262b, 0x3a3d44, k.R()), (k.R(-.16, .16), .52, k.R(-.38, .36)), (k.R(.08, .13), k.R(.1, .18), k.R(.08, .13)), 8) for _ in range(12)]
def rt_box(k):
    """Gedeckter Güterwagen"""
    k.ao = .35; bogie(k, .36); k.box(WOOD2, (0, .25, 0), (.56, .05, 1.2), b=0); [k.box(mix(0xa8542f, 0x8a4226, (i * .43) % 1), (0, .3, -.52 + i * .149), (.52, .52, .144), b=0) for i in range(8)]; V = [(-.31, .8, -.62), (.31, .8, -.62), (.22, .92, -.62), (-.22, .92, -.62)]; k.add(V + [(x, y, -z) for x, y, z in V], [(0, 3, 2, 1), (4, 5, 6, 7), (2, 3, 7, 6), (1, 2, 6, 5), (3, 0, 4, 7), (0, 1, 5, 4)], 0x5b6068)
    for s in (1, -1): k.box(CREAM_, (s * .265, .33, 0), (.014, .44, .34), b=0); [k.box(IRON_, (s * .272, y, 0), (.014, .025, .36), b=0) for y in (.4, .68)]
def rt_flat(k):
    """Offener Wagen mit Waren: Stämme, Kisten, Säcke, Erz"""
    k.ao = .35; bogie(k, .36); k.box(WOOD2, (0, .25, 0), (.56, .05, 1.2), b=0); [k.box(mix(WOOD, 0xb07a48, .4), (s * .265, .3, 0), (.025, .13, 1.2), b=0) for s in (1, -1)]; [k.box(WOOD, (0, .3, s * .59), (.54, .13, .025), b=0) for s in (1, -1)]
    [k.cyl(BARK, (x, y, -.52), .075, .56, 8, 1, (PI / 2, 0, 0)) for x, y in ((-.16, .38), (0, .38), (.16, .38), (-.08, .51), (.08, .51))]; [k.cyl(CUT, (x, y, .042), .062, .006, 8, 1, (PI / 2, 0, 0)) for x, y in ((-.16, .38), (0, .38), (.16, .38), (-.08, .51), (.08, .51))]; crate(k, (-.12, .3, .3), .24, .1, 0xf6c83e); crate(k, (.13, .3, .22), .2, -.2); sack(k, (.12, .3, .46), 0xd2b98a, .8); [k.rock(mix(STONE2, STONE3, k.R()), (-.12 + k.R(-.06, .06), .5, .3 + k.R(-.05, .05)), (.07, .08, .07), 8) for _ in range(3)]
def rt_ship(k):
    """Handelssegler: runder Rumpf mit Ladung, ein helles Rahsegel"""
    h = sea.Hull(3.3, lambda u: .62 * (1 - .93 * max(0, u) ** 3) * (1 - .35 * max(0, -u) ** 3), lambda u: .5 + .2 * abs(u) ** 2.5, lambda u: -.32 + .22 * abs(u) ** 3, .42, (.05, .15))
    sea.shell(k, h, lambda j, i: (GRN if j == 0 else mix(0x94633a, 0x75492a, (j * .45 + i * .07) % 1), 'v'), 12, 4, .28, .055, .02, strips=5, ends=(0x7c5230, None)); sea.stem(k, h, 1, up=.22, r=.045); sea.stem(k, h, -1, up=.12, r=.04)
    sea.dais(k, h, (-1, -.86, -.66), .5, .28, n=4); k.box(DARK, (0, -.3, -1.76), (.05, .75, .18), b=0); k.tube(sea.PINE, [(0, .56, -1.8), (0, .8, -1.66), (.03, .78, -1.42)], .022, 5); sea.mate(k, (-.02, .5, -1.32), 0, (.08, .28, .02), (-.1, .22, .1), skin=sea.SK2, hat='scarf', hc=RED, hm='v', coat=CREAM_, cm='v', s=1.0)
    with k.part('mast', (0, .28, .1)):
        k.rod(WOOD, (0, 0, 0), (0, 2.3, 0), .055, 7, .6); f = sea.sheet_(k, 1.4, 1.6, 1.95, .66, .06, .36, 6, 5, CREAM_, 'v', edge=RED, arch=.1); sea.crest(k, f, 3, 2.3, .8, 1.0, GOLD); sea.yard_(k, 1.44, 1.97, .06, r=.03); k.add([(0, 2.32, 0), (0, 2.12, 0), (-.03, 2.22, -.5)], [(0, 1, 2), (2, 1, 0)], RED); [sea.ropeline(k, [(0, 2.0, 0), (q * .56, .26, z)], .011) for q in (1, -1) for z in (-.3, -.55)]; sea.ropeline(k, [(0, 2.1, 0), (0, .42, 1.4)], .011)
    crate(k, (-.24, .28, .62), .28, .1); crate(k, (.16, .28, .7), .24, -.2, 0xe6a52e); sea.cask(k, (.24, .28, -.42), .95); sea.cask(k, (0, .28, -.55), .85); sack(k, (-.26, .28, -.46), 0xd2b98a, .95); sack(k, (-.05, .28, .92), 0xc2a878, .9)
def rt_steam(k):
    """Handelsdampfer mit Schaufelrädern und Schornstein"""
    h = sea.Hull(3.8, lambda u: .6 * (1 - .95 * max(0, u) ** 3) * (1 - .35 * max(0, -u) ** 3), lambda u: .46 + .14 * u * u, lambda u: -.32 + .2 * max(0, u) ** 3 + .12 * max(0, -u) ** 3, .42, (-.1, .1)); sea.shell(k, h, lambda j, i: (CREAM_ if j == 0 else 0x3a4650 if j < 3 else REDD, 'v'), 12, 4, .32, .055, .015, strips=5, ends=(0x3a4650, None)); sea.stem(k, h, 1, IRON_, r=.045, up=.03); sea.stem(k, h, -1, IRON_, r=.04, up=.03)
    for s in (1, -1):
        X = .6
        with k.part(f'wheel{0 if s > 0 else 1}', (s * (X + .15), .18, -.1)):
            for a in [i / 9 * TAU for i in range(9)]: k.box(RED, (0, math.cos(a) * .4 - .045, math.sin(a) * .4), (.22, .11, .03), (a, 0, 0), b=0); k.rod(IRON_, (0, 0, 0), (0, math.cos(a) * .42, math.sin(a) * .42), .014, 4)
            k.rod(IRON_, (-.13, 0, 0), (.13, 0, 0), .045, 7)
        for i in range(8):
            a, b = PI * i / 8, PI * (i + 1) / 8; P = lambda q, r, x: (s * x, .22 + math.sin(q) * r, -.1 + math.cos(q) * r); sea.fq(k, [P(a, .47, X), P(b, .47, X), P(b, .47, X + .3), P(a, .47, X + .3)], (0, math.sin((a + b) / 2), math.cos((a + b) / 2)), GRN); sea.fq(k, [P(a, .47, X + .301), P(b, .47, X + .301), P(b, .22, X + .301), P(a, .22, X + .301)], (s, 0, 0), CREAM_ if i % 2 else RED)
        k.cyl(BRASS_, (s * (X + .3), .22, -.1), .1, .025, 9, 1, (0, 0, -s * PI / 2))
    k.box(CREAM_, (0, .32, -.5), (.72, .36, 1.1), b=.02); k.box(REDD, (0, .68, -.5), (.8, .04, 1.18), b=0); [k.box(0xffdf9a, (s * .363, .46, z), (.012, .12, .13), b=0, m='g') for s in (1, -1) for z in (-.9, -.62, -.34, -.08)]; k.box(CREAM_, (0, .72, -.12), (.44, .28, .32), b=.01); [k.box(0x2a3038, (x, .8, .045), (.11, .12, .012), b=0) for x in (-.13, 0, .13)]; k.box(REDD, (0, 1.0, -.12), (.54, .035, .42), b=0)
    with k.part('mast', (0, .7, -.62)): rev(k, [(.13, 0), (.115, .08), (.11, .82), (.15, .86), (.15, .92), (.09, .92)], IRON_, 12); k.cyl(RED, (0, .5, 0), .118, .16, 12); [k.cyl(BRASS_, (0, y, 0), .124, .022, 12) for y in (.48, .67)]; k.cyl(0x0f0d0c, (0, .905, 0), .1, .008, 10)
    crate(k, (-.2, .32, .62), .28, .1); crate(k, (.16, .32, .56), .26, -.2, 0xe6a52e); crate(k, (-.18, .32, .98), .22, .4); sea.cask(k, (.2, .32, .94), .9); sack(k, (.02, .32, 1.2), 0xd2b98a, .9)
ALL = {n: f for n, f in globals().items() if n.startswith('rt_')}
