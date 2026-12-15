# Dorfleben (nur Bild, js/life.js): Kinder, Ball, Reifen mit Stock, Feuerstelle mit Sitzstämmen. Alles in assets/life.glb.
#   u_kid_<0–5>  Kind, etwa zwei Drittel so groß wie ein Siedler, Kopf größer im Verhältnis. Gerade = Junge (Kittel, Hose, Mütze in Spielerfarbe),
#                ungerade = Mädchen (Kleid, Zöpfe, Halstuch in Spielerfarbe). Hautton: 0/1 hell, 2/3 mittel, 4/5 dunkel (Zuordnung je Volk in life.js SKIN).
#                Teile wie bei den Siedlern: leg0/leg1 (Hüfte), armR/armL (Schulter), damit die Gelenkwerte J dieselben sind. Vorderseite +z.
#   t_kball      Lederball · t_hoop Holzreifen, steht auf der Kante, Achse entlang x · t_hstick Treibstock, Griff am Ursprung, zeigt nach +y
#   d_campfire   Feuerstelle: Steinkranz, Asche, angekohlte Scheite, drei Sitzstämme im Kreis (Radius .62, Winkel 0,4 / 2,5 / 4,6). Marke fire = Mitte der Glut
from units import *
KH, KS, KX = .12, .245, .066                                            # Hüfte, Schulter, Schulter seitlich
SKIN = [0xeab68c, 0xb57a4c, 0x5a3a28]
HAIR = [(0x6b4226, 0xc9a05a), (0x2a1d16, 0x3a2418), (0x1c1411, 0x231a14)]
CLOTH = [(0xc9b48a, 0x7a5a3c), (0xd9c79a, 0x8c5a3a), (0xb59a6a, 0x5f4a36)]
def klegs(k, c, shoe):
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .035, KH, 0)): k.rod(c, (0, .006, 0), (0, -.09, 0), .029, 5, .85); k.box(shoe, (0, -.112, .013), (.048, .038, .078), b=0)
def karm(k, s, c, skin, m='v'):
    k.rod(c, (0, .008, 0), (s * .013, -.058, .004), .027, 5, .88, m=m); k.rod(skin, (s * .013, -.055, .004), (0, -.098, .016), .02, 5, .92); k.ball(skin, (0, -.106, .019), .022, 0)
def khead(k, skin, hair, girl, cap):
    y = KS
    k.rod(skin, (0, y - .008, 0), (0, y + .026, 0), .026, 5); k.ball(skin, (0, y + .085, .004), (.07, .074, .068), 1, 0, (0, 0, 0), jit=.02)
    [k.add([(s * .027 - .01, y + .085, .07), (s * .027 + .01, y + .085, .07), (s * .027 + .01, y + .107, .07), (s * .027 - .01, y + .107, .07)], [(0, 1, 2, 3)], 0x22160f, jit=0) for s in (1, -1)]
    k.ball(tint(skin, .92), (0, y + .07, .068), .012, 0)
    if girl:
        k.ball(hair, (0, y + .112, -.014), (.077, .062, .072), 0, 0, (0, 0, 0)); k.ball(hair, (0, y + .1, .03), (.07, .03, .05), 0, 0, (0, 0, 0))
        for s in (1, -1): k.rod(hair, (s * .055, y + .07, -.035), (s * .07, y - .02, -.05), .017, 5, .6); k.ball(cap, (s * .07, y - .02, -.05), .016, 0, m='t')
        k.cyl(cap, (0, y - .012, 0), .05, .024, 8, 1.15, m='t', sq=.9)
    else:
        k.ball(hair, (0, y + .118, -.012), (.075, .055, .07), 0, 0, (0, 0, 0)); k.ball(hair, (0, y + .118, .035), (.06, .022, .04), 0, 0, (0, 0, 0))
        k.cyl(cap, (0, y + .135, -.004), .066, .03, 8, .8, m='t'); k.cone(cap, (0, y + .165, -.004), .053, .03, 8, m='t')
def kid(i):
    t, girl = i // 2, i % 2; skin = SKIN[t]; hair = HAIR[t][(i // 2 + girl) % 2]; c, c2 = CLOTH[t]
    def f(k):
        k.ao = .14; k.jit = .035; k.aos = .6
        if girl:
            k.cyl(tint(c, 1.08), (0, .025, 0), .1, .13, 9, .62, sq=.84); k.cyl(tint(c, 1.08), (0, KH + .01, 0), .068, .12, 8, .95, sq=.78); k.cyl(c2, (0, .028, 0), .101, .018, 9, 1, sq=.84)
            k.box(0xf2ead6, (0, .06, .075), (.08, .1, .012), (-.3, 0, 0), b=0); klegs(k, skin, c2)
        else:
            k.cyl(c, (0, .07, 0), .078, .07, 8, .86, sq=.8); k.cyl(c, (0, KH + .01, 0), .068, .12, 8, .95, sq=.78); k.cyl(c2, (0, KH + .02, 0), .07, .02, 8, sq=.8); klegs(k, tint(c2, .85), 0x3a2a1c)
        k.cyl(c, (0, KS - .02, 0), .07, .022, 8, .55, sq=.78); khead(k, skin, hair, girl, T)
        for s, n in ((1, 'armR'), (-1, 'armL')):
            with k.part(n, (s * KX, KS - .01, 0)): karm(k, s, c, skin)
    return f
def t_kball(k):
    k.ao = .2; k.cull = False; k.ball(0x9a5a30, (0, .045, 0), .045, 1, 0, (0, 0, 0)); k.cyl(0xe8d8b0, (0, .041, 0), .0462, .008, 10); k.cyl(0xe8d8b0, (0, .045, -.004), .0462, .008, 10, 1, (PI / 2, 0, 0))
def t_hoop(k):
    k.ao = .2; n, r = 14, .14
    for i in range(n):
        a, b = i / n * TAU, (i + 1) / n * TAU; k.rod(mix(0x9a6a3c, 0x7a5232, (i % 2) * .5), (0, r + math.cos(a) * r, math.sin(a) * r), (0, r + math.cos(b) * r, math.sin(b) * r), .011, 4)
def t_hstick(k): k.ao = .2; k.rod(0x6b4a2c, (0, 0, 0), (0, .24, 0), .008, 4); k.rod(0x6b4a2c, (0, .24, 0), (0, .26, .03), .008, 4)
def d_campfire(k):
    k.ao = .4; k.cull = False
    k.cyl(0x3a3330, (0, 0, 0), .2, .012, 10); k.cyl(0x5a524c, (0, .004, 0), .12, .012, 8)
    for i in range(9): a = i / 9 * TAU + k.R(-.15, .15); k.rock(mix(STONE2, 0x8a8378, k.R()), (math.sin(a) * .25, .02, math.cos(a) * .25), (.065, .05, .06))
    for i in range(4):
        a = i / 4 * TAU + .4; p = (math.sin(a) * .15, .01, math.cos(a) * .15); k.rod(0x3a2a20, p, (math.sin(a) * .02, .2, math.cos(a) * .02), .026, 5, .7)
        k.ball(EMBER, (math.sin(a) * .09, .04, math.cos(a) * .09), .02, 0, m='g')
    k.ball(0x2a211c, (0, .035, 0), (.08, .03, .08), 0, 0, (0, 0, 0)); k.mark('fire', (0, .08, 0))
    for a in (.4, 2.5, 4.6):
        with k.at((math.sin(a) * .62, 0, math.cos(a) * .62), a):                # Stamm quer zum Feuer
            k.rod(mix(BARK, WOOD, .3), (-.3, .055, 0), (.3, .055, 0), .056, 7); [k.cyl(0xc9a878, (e * .3, .055, 0), .052, .006, 7, 1, (0, 0, e * PI / 2)) for e in (1, -1)]
            [k.box(BARK, (e * .22, 0, 0), (.05, .03, .16), b=0) for e in (1, -1)]
ALL = {**{f'u_kid_{i}': U(kid(i)) for i in range(6)}, 't_kball': t_kball, 't_hoop': t_hoop, 't_hstick': t_hstick, 'd_campfire': d_campfire}
