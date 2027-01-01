# Dorfleben, zweiter Teil (nur Bild, js/hof.js): Gerät der Bewohner, Kleines im Hof und Tiere im neuen Stil → assets/life2.glb.
#   Blender -b --factory-startup --python bannermark/blender/dorf2.py      danach: node bannermark/tools/pack.mjs life2
# Gerät (t_) hat den Griff am Ursprung und zeigt nach +y, Schneide, Blatt und Borsten schauen nach +z; Maße wie die Figuren (Mann .72 hoch, im Spiel 1,13-fach).
#   t_axt Kopf bei y .28 · t_besen Borstenspitze bei y .5 · t_hacke Blatt bei y .46 · t_korb, t_korb1 (Gemüse, Brot), t_korbw (Wäsche) Boden am Ursprung · t_krug Wasserkrug
#   t_joch Tragjoch mit zwei Eimern, Ursprung = Schulterhöhe · t_scheit Holz auf dem Klotz, t_halb Hälfte nach dem Hieb · t_waesche0–2 Hemd, Laken, Hose: hängen vom Ursprung nach unten, untere Hälfte = Teil arm (J[0])
# Hof (d_), Maße der Welt: d_klotz Hackklotz (Höhe .18) · d_stapel Feuerholz · d_leine zwei Pfähle mit Seil (x ±.62, Höhe .72) · d_beet, d_beet1 Gemüsebeet 1,1 × .46 · d_bank Sitzhöhe .19
#   d_herd offene Feuerstelle mit Topf (Marken fire, smoke) · d_tuer, d_laden Türblatt und Fensterladen: 1 × 1 in x 0–1, y 0–1, Angel an der y-Achse, Vorderseite +z
# Tiere (a_): a_huhn, a_huhn1 (head) · a_hund, a_hund1 (leg0–3, head, tail) · a_katze, a_katze1 sitzend (head, tail) · a_taube sitzend (head), a_taubef im Flug (wingL, wingR)
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, math, stil
from stil import *
stil.FEIN[0] = True; HOLZA, HOLZB, RINDE, STEIN = 0x9a6a3e, 0xc79a62, 0x5e4029, 0x8f8a80
def stab(k, c, a, b, r, n=6, g=(.85, 1.08), r2=None, m='v'): rohr(k, c, [(*a, r, r), (*b, r2 or r, r2 or r)], n, 1, m, g)
# ---------- Gerät ----------
def t_axt(k):
    stab(k, HOLZ, (0, -.05, 0), (0, .31, 0), .0115, 7)
    platte(k, STAHL, [(-.022, -.02), (.022, -.016), (.07, -.05), (.084, 0), (.07, .05), (.022, .022), (-.022, .02)], .024, (0, .28, .0), (0, -PI / 2, 0), c2=0xe8edf2)
def t_besen(k):
    stab(k, HOLZ, (0, -.13, 0), (0, .36, 0), .0105, 7); dreh(k, [LED2, LED2, 0xc9a24e, 0xb98f3e, 0x9a7430], [(.014, .33), (.024, .335), (.026, .365), (.045, .43), (.058, .495), (0, .5)], 12, s=(1.15, 1, .62), g=(1.1, .85))
    [stab(k, 0xdcbb6a, (x * .4, .37, .014), (x, .49, .03), .004, 4) for x in (-.04, -.014, .014, .04)]
def t_hacke(k):
    stab(k, HOLZ, (0, -.14, 0), (0, .46, 0), .0105, 7); dreh(k, STAHL2, [(.014, .435), (.018, .44), (.018, .47), (0, .475)], 8); platte(k, STAHL, [(-.02, 0), (.02, 0), (.038, .1), (-.038, .1)], .012, (0, .455, .008), (PI / 2, 0, 0), c2=0xdfe5ea)
def korb(k, r=.092, h=.085, c=0xb98648):
    dreh(k, [c, tint(c, .8), c, tint(c, .8), tint(c, 1.15), tint(c, 1.15), tint(c, .5)], [(r * .72, 0), (r * .8, h * .2), (r * .88, h * .45), (r * .94, h * .7), (r, h * .9), (r * 1.06, h), (r * .95, h * 1.02), (0, h * .8)], 14, g=(.8, 1.1))
def t_korb(k): korb(k); [kugel(k, c, (math.sin(a) * .045, .1, math.cos(a) * .045), (.038, .032, .038), 8) for a, c in ((0, 0x7fae46), (1.6, 0xd8622c), (3.1, 0x8fbf4c), (4.7, 0xd9a23c))]; kugel(k, 0x6c9c3c, (0, .115, 0), .034, 8)
def t_korb1(k): korb(k, c=0xa87440); [rohr(k, 0xd39a52, [(x - .05, .1, z, .012, .012), (x, .112, z, .026, .024), (x + .05, .1, z, .012, .012)], 8, 2) for x, z in ((0, -.035), (.005, .03))]; kugel(k, 0xf1e9d6, (.0, .09, 0), (.08, .02, .08), 8)
def t_korbw(k): korb(k, .1, .08, 0xc79a5c); kugel(k, 0xf3ecdc, (.02, .09, .01), (.07, .035, .06), 9); kugel(k, 0xdfe6ea, (-.03, .1, -.02), (.05, .03, .045), 8); kugel(k, T, (-.005, .105, .035), (.045, .022, .03), 8, 't')
def t_krug(k): c = 0xb5643a; dreh(k, [tint(c, .8), c, c, tint(c, 1.1), 0xe2c08a, c, tint(c, .9), tint(c, .4)], [(.035, 0), (.062, .03), (.078, .075), (.07, .115), (.045, .145), (.03, .165), (.036, .185), (.026, .183), (0, .15)], 14)
def eimer(k, p):
    with k.at(p): dreh(k, [0x9a6c40, STAHL2, 0xa87848, STAHL2, 0xb08450, 0x5a86a0], [(.036, 0), (.039, .02), (.0405, .027), (.045, .055), (.0465, .062), (.05, .085), (.043, .078)], 10); dreh(k, 0x6f9fb8, [(.044, .074), (0, .0745)], 10); [stab(k, 0x5a4630, (x * .048, .08, 0), (0, .15, 0), .004, 4) for x in (1, -1)]
def t_joch(k):
    rohr(k, HOLZ, [(-.3, -.012, 0, .011, .011), (-.15, .012, 0, .0145, .0145), (0, .02, 0, .016, .016), (.15, .012, 0, .0145, .0145), (.3, -.012, 0, .011, .011)], 7, 2, up=(0, 1, 0))
    for s in (1, -1): stab(k, 0xcbb588, (s * .285, -.01, 0), (s * .285, -.135, 0), .004, 4); eimer(k, (s * .285, -.285, 0))
def t_scheit(k): dreh(k, [RINDE, RINDE, HOLZB, HOLZB], [(.036, 0), (.038, .05), (.036, .1), (.03, .102), (0, .102)], 9, g=(.9, 1.1))
def t_halb(k):
    O = [(math.cos(a) * .037, math.sin(a) * .037) for a in [i / 5 * PI for i in range(6)]]; n = len(O); V = [(x, y, z) for z in (-.05, .05) for x, y in O]; F = [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)] + [(n - 1, 0, n, 2 * n - 1), tuple(reversed(range(n))), tuple(range(n, 2 * n))]; faces(k, V, [tuple(f) for f in F], [rgb(RINDE)] * (n - 1) + [rgb(0xe0b67c)] + [rgb(HOLZB)] * 2)
def tuch(k, c, W, H, m='v', schnitt=None):
    """Hängender Stoff: obere Hälfte fest, untere Hälfte Teil arm mit Drehachse in der Mitte"""
    def stueck(y0, y1, w0, w1, e0, e1):
        V, F, C = [], [], []; n = 6
        for z in (.006, -.006):
            for j, (y, w) in enumerate(((y0, w0), (y1, w1))):
                for i in range(n + 1): u = i / n * 2 - 1; V.append((u * w, y, z + .009 * math.sin(u * 8 + y * 9)))
        N = 2 * (n + 1); cc = rgb(c)
        for side in (0, 1):
            for i in range(n): a = side * N + i; f = (a, a + n + 1, a + n + 2, a + 1); F.append(f if not side else tuple(reversed(f))); C.append(tuple(x * (1.02 if i % 2 else .9) for x in cc))
        faces(k, V, F, C, m)
    stueck(.012, -H / 2, W[0], W[1], 0, 0)
    with k.part('arm', (0, -H / 2, 0)): stueck(.008, -H / 2, W[1], W[2], 0, 0)
def t_waesche0(k):
    tuch(k, 0xf2ebda, (.075, .07, .08), .2); [platte(k, 0xe9e0cc, [(s * .07, .0), (s * .135, -.055), (s * .115, -.085), (s * .066, -.05)], .012, (0, .01, 0)) for s in (1, -1)]
def t_waesche1(k): tuch(k, 0xe8eef0, (.15, .15, .15), .26)
def t_waesche2(k): tuch(k, T, (.095, .09, .1), .22, 't')
# ---------- Hof ----------
def d_klotz(k):
    dreh(k, [RINDE, RINDE, tint(RINDE, 1.15), HOLZB, 0xb58852, HOLZB], [(.125, 0), (.11, .04), (.105, .165), (.1, .18), (.075, .1805), (.045, .1805), (0, .181)], 12, g=(.75, 1.1)); [kugel(k, RINDE, (math.sin(a) * .11, .015, math.cos(a) * .11), (.035, .022, .035), 7) for a in (.6, 2.7, 4.6)]
    for x, z, a in ((.19, .05, .3), (-.17, .12, 1.2), (.14, -.16, 2.2)):
        with k.at((x, .028, z), a): t_halb(k)
def d_stapel(k):
    [stab(k, HOLZ2, (x, 0, z), (x, .3, z), .016, 5) for x in (-.27, .27) for z in (-.055, .055)]
    for j in range(5):
        for i in range(8 - j % 2): r = .029 + .005 * k.R(); x = -.225 + i * .064 + (j % 2) * .032; stab(k, mix(RINDE, HOLZA, k.R(.1, .8)), (x, .032 + j * .053, -.085), (x + k.R(-.008, .008), .032 + j * .053, .085), r, 6); dreh(k, mix(HOLZB, 0xe2bd88, k.R()), [(r * .85, 0), (0, .003)], 6, p=(x, .032 + j * .053, .0855), r=(PI / 2, 0, 0))
def d_leine(k):
    for s in (1, -1): stab(k, HOLZ2, (s * .64, 0, 0), (s * .62, .76, 0), .02, 6, r2=.015); stab(k, HOLZ, (s * .62, .72, -.05), (s * .62, .72, .05), .011, 5); dreh(k, RINDE, [(.045, 0), (.03, .03), (0, .034)], 7, p=(s * .64, 0, 0))
    rohr(k, 0xe0d2ac, [(-.62, .725, 0, .005, .005), (-.3, .71, 0, .005, .005), (0, .705, 0, .005, .005), (.3, .71, 0, .005, .005), (.62, .725, 0, .005, .005)], 4, 1, up=(0, 1, 0))
def beet(k, art):
    platte(k, 0x4a3322, [(-.54, -.22), (.54, -.22), (.54, .22), (-.54, .22)], .05, (0, .03, 0), (-PI / 2, 0, 0)); [stab(k, HOLZA, (-.57, .035, s * .235), (.57, .035, s * .235), .026, 6) for s in (1, -1)]; [stab(k, HOLZ, (s * .56, .035, -.23), (s * .56, .035, .23), .024, 6) for s in (1, -1)]
    for j, z in enumerate((-.11, .1)):
        for i in range(6):
            x = -.44 + i * .175 + k.R(-.02, .02); e = (i + j * 2 + art * 3) % 4; y = .055
            if art == 0 and j == 0: [kugel(k, mix(0x7fb04a, 0xa8cf6a, k.R()), (x + math.sin(a) * .028, y + .025, z + math.cos(a) * .028), (.036, .03, .036), 6) for a in (0, 2.1, 4.2)]; kugel(k, 0xbfdc84, (x, y + .04, z), .03, 7)
            elif art == 0: [rohr(k, mix(0x4f8a34, 0x77ab46, k.R()), [(x, y, z, .006, .006), (x + math.sin(a) * .025, y + .06, z + math.cos(a) * .025, .016, .007), (x + math.sin(a) * .055, y + .085, z + math.cos(a) * .055, .002, .002)], 4, 1) for a in (.4, 1.7, 2.9, 4.2, 5.4)]
            elif j == 0: stab(k, 0x5a8a3c, (x, y, z), (x, y + .13, z), .008, 4); [kugel(k, mix(0x5f9440, 0x86b552, k.R()), (x + math.sin(a) * .03, y + h, z + math.cos(a) * .03), (.032, .028, .032), 6) for a, h in ((0, .05), (2.2, .08), (4.1, .11))]; kugel(k, 0xd2402c, (x + .03, y + .075, z + .035), .016, 6)
            else: [stab(k, 0x5f9440, (x, y, z), (x + q * .03, y + .075, z + .01), .005, 4) for q in (-1, .1, 1)]; [kugel(k, (0xe0b32f, 0xd05a7a, 0xf1ead8, 0x8a6ac0)[e], (x + q * .03, y + .085, z + .012), (.021, .015, .021), 6) for q in (-1, .1, 1)]
def d_beet(k): beet(k, 0)
def d_beet1(k): beet(k, 1)
def d_bank(k):
    platte(k, HOLZB, [(-.34, -.075), (.34, -.075), (.34, .075), (-.34, .075)], .028, (0, .176, 0), (-PI / 2, 0, 0)); [platte(k, HOLZ, [(-.055, 0), (.055, 0), (.045, .165), (-.045, .165)], .03, (s * .26, 0, 0), (0, PI / 2, 0)) for s in (1, -1)]; stab(k, HOLZ, (-.26, .08, 0), (.26, .08, 0), .012, 5)
def d_herd(k):
    dreh(k, [0x2e2622, 0x3a302a], [(.16, 0), (.15, .012), (0, .014)], 12); [kugel(k, mix(STEIN, 0x6f6a62, k.R()), (math.sin(a) * .185, .025, math.cos(a) * .185), (.046, .038, .042), 7) for a in [i / 9 * TAU for i in range(9)]]
    [stab(k, 0x3a281c, (math.sin(a) * .12, .015, math.cos(a) * .12), (math.sin(a + .5) * .02, .06, math.cos(a + .5) * .02), .018, 5) for a in (.2, 1.7, 3.2, 4.8)]; [kugel(k, 0xff8a2c, (math.sin(a) * .06, .035, math.cos(a) * .06), .018, 5, 'g') for a in (.9, 3, 5)]
    [stab(k, HOLZ2, (math.sin(a) * .24, 0, math.cos(a) * .24), (math.sin(a + PI) * .03, .5, math.cos(a + PI) * .03), .0125, 5) for a in (.5, 2.6, 4.7)]; stab(k, 0x2c2a2a, (0, .46, 0), (0, .29, 0), .005, 4)
    dreh(k, [0x2f2d2e, 0x3a3839, 0x474446, 0x5a5658, 0x8a5a30, 0x8a5a30], [(0, .145), (.055, .155), (.082, .2), (.076, .25), (.084, .262), (.07, .256), (0, .252)], 12); k.mark('fire', (0, .05, 0)); k.mark('smoke', (0, .3, 0))
def d_tuer(k):
    for i in range(4): platte(k, mix(HOLZ, HOLZA, (i * .37) % 1), [(i * .25 + .008, 0), (i * .25 + .242, 0), (i * .25 + .242, 1), (i * .25 + .008, 1)], .03, (0, 0, .0))
    [platte(k, HOLZ2, [(.03, y - .045), (.97, y - .045), (.97, y + .045), (.03, y + .045)], .024, (0, 0, .024)) for y in (.2, .8)]; platte(k, 0x2e2c2c, [(.8, .46), (.88, .46), (.88, .56), (.8, .56)], .03, (0, 0, .03))
def d_laden(k):
    platte(k, tint(T, .92), [(0, 0), (1, 0), (1, 1), (0, 1)], .02, (0, 0, 0), m='t'); [platte(k, HOLZ2, [(.0, y - .05), (1, y - .05), (1, y + .05), (0, y + .05)], .016, (0, 0, .014)) for y in (.14, .5, .86)]
# ---------- Tiere ----------
def huhn(c, c2):
    def f(k):
        [stab(k, 0xe0a02c, (s * .024, 0, .005), (s * .024, .06, 0), .0055, 4) for s in (1, -1)]; [platte(k, 0xe0a02c, [(-.014, -.012), (.014, -.012), (.02, .022), (0, .014), (-.02, .022)], .006, (s * .024, .004, .012), (PI / 2, 0, 0)) for s in (1, -1)]
        rohr(k, c, [(0, .135, -.1, .012, .02), (0, .105, -.06, .042, .048), (0, .09, -.01, .056, .052), (0, .105, .04, .042, .046), (0, .14, .058, .024, .024)], 12, 2, up=(0, 1, 0)); [rohr(k, c2, [(s * .05, .115, .03, .008, .018), (s * .058, .1, -.01, .012, .034), (s * .046, .112, -.06, .006, .016)], 8, 2, up=(0, 1, 0)) for s in (1, -1)]
        [rohr(k, c2, [(x, .12, -.08, .012, .014), (x * 1.5, .17, -.115, .012, .016), (x * 1.9, .19, -.14, .004, .006)], 6, 2, up=(1, 0, 0)) for x in (-.012, .0, .012)]
        with k.part('head', (0, .135, .055)):
            rohr(k, c, [(0, -.012, -.008, .026, .026), (0, .03, .004, .018, .018), (0, .055, .012, .021, .023), (0, .072, .012, .012, .013)], 9, 2); stab(k, 0xe8a830, (0, .05, .028), (0, .045, .056), .009, 5, r2=.001); [kugel(k, 0xd0302a, (0, .078 - abs(i) * .004, .012 + i * .012), (.005, .012, .009), 6) for i in (-1, 0, 1)]; kugel(k, 0xd0302a, (0, .03, .034), (.006, .012, .006), 6); [kugel(k, 0x17100c, (s * .019, .058, .022), .0042, 5, g=(1, 1)) for s in (1, -1)]
    return f
def hund(c, c2, ohr):
    def f(k):
        rohr(k, c, [(0, .16, -.125, .03, .032), (0, .162, -.09, .047, .05), (0, .16, -.02, .046, .048), (0, .158, .05, .053, .06), (0, .175, .095, .04, .045)], 12, 2, up=(0, 1, 0), g=(.95, 1.05)); kugel(k, c2, (0, .135, .075), (.036, .04, .03), 9)
        for i, (x, z) in enumerate(((.034, .07), (-.034, .07), (.034, -.095), (-.034, -.095))):
            with k.part(f'leg{i}', (x, .15, z)): h = z < 0; rohr(k, c, [(0, .015, 0, .022, .03 if h else .024), (0, -.045, -.004 if not h else .006, .017, .021), (0, -.085, .0 if not h else -.012, .0115, .0125), (0, -.13, .002, .011, .0115)], 7, 2, g=(1, .9)); kugel(k, c2, (0, -.138, .01), (.0145, .012, .021), 7)
        with k.part('head', (0, .2, .1)):
            rohr(k, c, [(0, -.03, -.015, .034, .036), (0, .02, .015, .03, .032)], 9, 1); kugel(k, c, (0, .045, .03), (.042, .038, .044), 11); rohr(k, c2, [(0, .035, .055, .023, .021), (0, .03, .085, .019, .016), (0, .03, .104, .011, .01)], 8, 2, up=(0, 1, 0)); kugel(k, 0x1a1412, (0, .037, .108), (.009, .007, .006), 6); [kugel(k, 0x150e0a, (s * .019, .054, .064), .005, 6, g=(1, 1)) for s in (1, -1)]
            [rohr(k, ohr, [(s * .03, .075, .018, .014, .007), (s * .046, .058, .02, .015, .007), (s * .05, .03, .024, .006, .004)], 6, 2) for s in (1, -1)]; dreh(k, T, [(.034, -.006), (.0365, -.003), (.0365, .009), (.034, .012)], 12, 't', p=(0, 0, .0), r=(.35, 0, 0))
        with k.part('tail', (0, .18, -.12)): rohr(k, c, [(0, -.005, .01, .013, .013), (0, .03, -.035, .012, .012), (0, .075, -.055, .0095, .0095), (0, .11, -.045, .003, .003)], 7, 2)
    return f
def katze(c, c2, ring=None):
    def f(k):
        rohr(k, c, [(0, .012, -.028, .044, .04), (0, .05, -.03, .046, .044), (0, .09, -.005, .034, .034), (0, .118, .012, .024, .025)], 11, 3, g=(.85, 1.05)); kugel(k, c2, (0, .075, .022), (.022, .036, .014), 8); [(rohr(k, c, [(s * .017, .085, .018, .013, .014), (s * .016, .04, .03, .0095, .0105), (s * .015, .008, .034, .0095, .0105)], 7, 2), kugel(k, c2, (s * .015, .007, .042), (.011, .008, .015), 6), kugel(k, c, (s * .038, .024, -.014), (.017, .024, .03), 8)) for s in (1, -1)]
        if ring: [rohr(k, ring, [(0, y, z - .002, r, r), (0, y + .009, z, r, r)], 11, 1) for y, z, r in ((.045, -.03, .0472), (.068, -.021, .0425))]
        with k.part('head', (0, .125, .014)):
            kugel(k, c, (0, .024, .008), (.033, .029, .031), 11); kugel(k, c2, (0, .015, .033), (.014, .01, .01), 7); kugel(k, 0xd07a72, (0, .02, .042), .0035, 5); [kugel(k, 0x9fc04a, (s * .014, .029, .034), (.006, .006, .004), 6, g=(1, 1)) for s in (1, -1)]; [kugel(k, 0x120d0a, (s * .014, .029, .0375), (.0022, .005, .002), 5, g=(1, 1)) for s in (1, -1)]
            [rohr(k, ring or c, [(s * .02, .042, .004, .013, .007), (s * .024, .068, .002, .001, .001)], 4, 1) for s in (1, -1)]
        with k.part('tail', (0, .016, -.06)): rohr(k, ring or c, [(0, 0, .01, .012, .012), (.03, -.004, -.03, .0115, .0115), (.075, -.004, -.035, .0105, .0105), (.1, -.002, .0, .006, .006)], 7, 2, up=(0, 1, 0))
    return f
TA, TA2, TA3 = 0x9aa6b4, 0x6f7d92, 0x3f6b66
def a_taube(k):
    [stab(k, 0xc9604a, (s * .014, 0, .004), (s * .014, .032, 0), .004, 4) for s in (1, -1)]; rohr(k, TA, [(0, .05, -.06, .012, .009), (0, .055, -.03, .03, .027), (0, .062, .01, .034, .034), (0, .078, .035, .022, .024)], 10, 2, up=(0, 1, 0)); platte(k, TA2, [(-.014, 0), (.014, 0), (.02, .06), (-.02, .06)], .008, (0, .048, -.05), (-PI / 2 - .12, 0, 0))
    [rohr(k, TA2, [(s * .026, .07, .02, .006, .014), (s * .035, .062, -.012, .0085, .021), (s * .02, .054, -.066, .003, .006)], 7, 2, up=(0, 1, 0)) for s in (1, -1)]
    with k.part('head', (0, .08, .034)): rohr(k, TA3, [(0, -.008, -.002, .021, .021), (0, .018, .006, .014, .0145)], 8, 1); kugel(k, TA2, (0, .03, .012), (.0165, .0155, .018), 9); stab(k, 0x3a3230, (0, .028, .026), (0, .024, .043), .0045, 5, r2=.001); [kugel(k, 0xe0702c, (s * .0145, .033, .017), .0034, 5, g=(1, 1)) for s in (1, -1)]
def a_taubef(k):
    rohr(k, TA, [(0, 0, -.06, .014, .01), (0, 0, -.025, .028, .025), (0, .002, .02, .03, .03), (0, .008, .052, .018, .019), (0, .012, .072, .0165, .017), (0, .012, .088, .003, .004)], 10, 2, up=(0, 1, 0)); platte(k, TA2, [(-.014, 0), (.014, 0), (.044, .07), (-.044, .07)], .007, (0, 0, -.05), (-PI / 2, 0, 0)); stab(k, 0x3a3230, (0, .01, .086), (0, .007, .102), .004, 4, r2=.001)
    for s, n in ((1, 'wingL'), (-1, 'wingR')):
        with k.part(n, (s * .02, .012, 0)):
            V = [(0, 0, .035), (0, 0, -.03), (s * .075, .008, .045), (s * .07, .004, -.04), (s * .175, 0, -.012), (s * .15, 0, -.045)]; F = [(0, 2, 3, 1), (2, 4, 5, 3)]; C = [rgb(0xc4ccd6), rgb(TA2)]; o = [tuple(reversed(x)) for x in F]; faces(k, V, F + o, C + C)
ALL = {n: globals()[n] for n in 't_axt t_besen t_hacke t_korb t_korb1 t_korbw t_krug t_joch t_scheit t_halb t_waesche0 t_waesche1 t_waesche2 d_klotz d_stapel d_leine d_beet d_beet1 d_bank d_herd d_tuer d_laden a_taube a_taubef'.split()} | {
    'a_huhn': huhn(0xf1e8d6, 0xd9c9ac), 'a_huhn1': huhn(0xa65a2c, 0x6e3a22), 'a_hund': hund(0xa9743f, 0xe6d3b0, 0x6b4426), 'a_hund1': hund(0x6d675f, 0xd9d2c4, 0x3c3733), 'a_katze': katze(0xd08a42, 0xf3e6cf, 0xa8602a), 'a_katze1': katze(0x3a3634, 0xe9e4da)}
if __name__ == '__main__':
    RAW = os.path.join(HERE, '..', 'assets', 'raw'); os.makedirs(RAW, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); coll = bpy.data.collections.new('life2'); bpy.context.scene.collection.children.link(coll); ges = 0
    FEINE = set('t_axt d_tuer d_laden'.split())
    for n, b in ALL.items():
        # Kleines bleibt sparsam: halbe Teilung wie bei den fernen Figuren, nur Tiere und Flächen behalten ihre Rundung
        stil.FEIN[0] = True; k = Kit(1); k.ao = .14 if n[0] != 'd' else .3; k.aos = .7; k.jit = .02; k.cull = False; b(k); t = k.tris(); ges += t; alt = set(coll.objects); o = k.build(n, coll); [setattr(p, 'parent', o) for p in coll.objects if p not in alt and p.get('part') and p.parent is None]; print('life2', n, t, 'Dreiecke', flush=True)
    export(os.path.join(RAW, 'life2.glb'), coll); print('life2 gesamt', ges)
