"""Verbindungen zwischen Häusern je Baustil (Maße siehe stege.py), Wehrgang aus Pfählen mit Tor, Geschützturm, Brücken und Felder. Gebaut wird über stilu_bauten.py.
Verbindungen und Brücken behalten alles unter y = 0 (k.cull aus). Netze je Modell wie früher: Wo es kein 't' gab, kommt keines dazu (sonst ein Zeichenaufruf mehr)."""
from stilu_bauten import *
def ganz(f):
    def g(k): k.cull = False; f(k)
    g.__name__ = f.__name__; return g
HZ, HZ2, HD = 0x9a6e42, 0x85592f, 0x6b4426
def bohlen(k, y, w, n=4, c=(HZ, HZ2, 0xa87a4a), t=.07, x0=0., x1=1.): [k.box(k.pick(c), (x0 + (x1 - x0) * (i + .5) / n, y - t, 0), ((x1 - x0) / n - .012, t, w), b=0) for i in range(n)]
def schraege(k, c, y, w, h, n=3, x0=0., x1=1., t=.045):
    """Dach entlang x aus überlappenden Lagen, Traufe bei ±w auf Höhe y, First h höher"""
    for g in (1, -1):
        for j in range(n): a, b = j / n, min(1.06, (j + 1) / n + .1); z0, z1 = w * (1 - a), w * (1 - b); koerper(k, [(x, y + h * f + o, g * z) for x in (x0, x1) for f, z, o in ((a, z0, 0), (a, z0, t), (b, z1, t), (b, z1, 0))], [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (0, 3, 7, 4)], tint(c[j % len(c)], k.R(.95, 1.05)))
def waesche(k, x, w, h, c, z=0.): zwei(k, [(x, -.01, z), (x + w, -.01, z), (x + w * .95, -h, z + .02), (x + w * .05, -h * .96, z + .02)], c); [k.box(HZ, (x + w * u, -.03, z), (.025, .05, .03), b=0) for u in (.15, .85)]
# ---------- s0 ----------
def s0_bohle(k):
    bohlen(k, .0, .58); [k.box(HD, (.5, -.17, g * .25), (1.0, .11, .1), b=0) for g in (1, -1)]
    for g in (1, -1): z = g * .27; k.box(HD, (.05, 0, z), (.1, .46, .09), b=0); k.box(HZ2, (.5, .42, z), (1.0, .07, .1), b=0); k.beam(HD, (.1, .05, z), (.97, .4, z), .065, .05, 0); k.beam(HD, (.97, .05, z), (.1, .4, z), .065, .05, 0)
    k.box(HZ, (.53, .2, .32), (.36, .1, .09), b=0); [knauf(k, c, (.41 + i * .12, .34, .33), .06) for i, c in enumerate((0xe2483a, WEISS, 0xf0b83a))]; k.box(BLATT, (.53, .29, .33), (.34, .04, .09), b=0)
def s0_steg(k):
    bohlen(k, .0, .58); [k.box(HD, (.5, -.17, g * .25), (1.0, .11, .1), b=0) for g in (1, -1)]
    for g in (1, -1): z = g * .27; k.box(HD, (.05, 0, z), (.1, .78, .09), b=0); k.box(HD, (.5, .72, z), (1.0, .09, .09), b=0); k.box(HZ2, (.5, .38, z), (1.0, .07, .09), b=0); k.beam(HD, (.1, .05, z), (.97, .36, z), .065, .05, 0); k.beam(HD, (.97, .05, z), (.1, .36, z), .065, .05, 0); k.beam(HD, (.1, .55, z), (.28, .74, z), .06, .06, 0)
    schraege(k, (0x8f6238, 0x9c6e42, 0x7d5530), .78, .38, .25); k.box(HD, (.5, 1.0, 0), (1.0, .07, .09), b=0)
def s0_stuetze(k): k.box(FELS2, (0, 0, 0), (.2, .1, .16), b=.02); k.box(HD, (0, .05, 0), (.12, .9, .11), b=0); k.box(HD, (0, .93, 0), (.36, .07, .12), b=0); [k.beam(HD, (0, .62, 0), (g * .16, .94, 0), .06, .06, 0) for g in (1, -1)]
def s0_leiter(k): [k.box(HD, (0, 0, g * .145), (.06, 1.0, .05), b=0) for g in (1, -1)]; [k.box(HZ, (0, y, 0), (.05, .045, .3), b=0) for y in (.1, .29, .48, .67, .86)]
def s0_leine(k): k.rod(ROPE, (0, 0, 0), (1, 0, 0), .014, 3); waesche(k, .05, .24, .27, WEISS); waesche(k, .35, .32, .34, T); waesche(k, .73, .2, .24, 0xd98a5a)
def s0_mast(k): k.box(FELS2, (0, 0, 0), (.14, .07, .14), b=0); k.box(HD, (0, .04, 0), (.08, .98, .08), b=0); k.box(HZ2, (0, .9, 0), (.07, .07, .26), b=0)
# ---------- s1 ----------
P1, P1B, P1C, KA1 = 0xf2dfb6, 0xdcbd85, 0xfaf0d8, 0x2a7f9a
def s1_steg(k):
    W = .3; k.box(P1, (.5, -.2, 0), (1.0, .2, W * 2), b=0); [k.box(P1, (.5, 0, g * (W - .05)), (1.0, .42, .1), b=0) for g in (1, -1)]; k.box(P1B, (.5, .4, 0), (1.0, .05, W * 2 - .06), b=0); [k.box(P1C, (.5, .42, g * (W - .02)), (1.0, .09, .09), b=0) for g in (1, -1)]; oben(k, T, (.5, .462, 0), .6, .36, 't'); [oben(k, GOLD, (.5, .466, z), .6, .04) for z in (-.13, .13)]
    n = 10; X = [i / n for i in range(n + 1)]; Y = [-.2 - .3 * abs(2 * x - 1) ** 2.2 for x in X]
    for g in (1, -1): V = [(x, -.2, g * W) for x in X] + [(x, y, g * W) for x, y in zip(X, Y)]; faces(k, V, [(i, i + 1, n + 2 + i, n + 1 + i)[::(-1 if g > 0 else 1)] for i in range(n)], [tint(P1C, .96 if i % 2 else 1.02) for i in range(n)])
    faces(k, [(x, y, g * W) for x, y in zip(X, Y) for g in (1, -1)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)], [tint(P1, .75)] * n)
    for g, r in ((1, 0), (-1, PI)):
        flach(k, KA1, (.5, -.14, g * (W + .004)), 1.0, .08, r)
        for x in (.28, .72): flach(k, 0x3a2a20, (x, .09, g * (W + .006)), .14, .2, r); [flach(k, KA1, (x + u * .11, .08, g * (W + .012)), .07, .22, r) for u in (1, -1)]; flach(k, P1C, (x, .29, g * (W + .008)), .2, .05, r)
def s1_bohle(k):
    W = .3; k.box(P1, (.5, -.2, 0), (1.0, .2, W * 2), b=0); [(k.box(P1, (.5, 0, g * (W - .05)), (1.0, .28, .1), b=0), k.box(P1C, (.5, .27, g * (W - .05)), (1.0, .07, .13), b=0)) for g in (1, -1)]; [(flach(k, KA1, (.5, -.14, g * (W + .004)), 1.0, .08, r), flach(k, KA1, (.5, .13, g * (W + .004)), 1.0, .05, r)) for g, r in ((1, 0), (-1, PI))]; oben(k, T, (.5, .006, 0), .7, .3, 't'); [oben(k, GOLD, (.5, .01, z), .7, .035) for z in (-.11, .11)]
def s1_stuetze(k): k.box(P1B, (0, 0, 0), (.33, .13, .64), b=0); k.box(P1, (0, .12, 0), (.3, .82, .58), b=0); k.box(P1C, (0, .93, 0), (.34, .07, .62), b=0); k.box(KA1, (0, .5, 0), (.306, .08, .586), b=0)
def s1_leiter(k): [k.box(0x8a6240, (0, 0, g * .15), (.06, 1.0, .05), b=0) for g in (1, -1)]; [k.box(0xb58a5c, (0, y, 0), (.05, .045, .32), b=0) for y in (.1, .29, .48, .67, .86)]; [k.box(ROPE, (0, y, g * .15), (.075, .05, .065), b=0) for y in (.12, .84) for g in (1, -1)]
def s1_leine(k): k.rod(ROPE, (0, 0, 0), (1, 0, 0), .014, 3); [(waesche(k, x, w, .4, c), zwei(k, [(x + .02, -.28, .025), (x + w - .02, -.28, .025), (x + w - .02, -.34, .03), (x + .02, -.34, .03)], c2)) for x, w, c, c2 in ((.07, .38, 0xb5432f, GOLD), (.55, .38, T, WEISS))]
def s1_mast(k): k.box(P1B, (0, 0, 0), (.15, .09, .15), b=0); k.cyl(0x8a6240, (0, .06, 0), .042, .94, 6); knauf(k, GOLD, (0, 1.02, 0), .055)
# ---------- s2 ----------
def s2_leine(k): k.rod(0x8a6a44, (0, 0, 0), (1, 0, 0), .014, 3); [zwei(k, [(.02 + i * .2, -.005, 0), (.18 + i * .2, -.005, 0), (.1 + i * .2, -.25, .015)], (T, 0xe0a04a, WEISS, 0xb5502e, T)[i]) for i in range(5)]
def s2_mast(k): k.cyl(0x8a5f38, (0, 0, 0), .042, .96, 6, .85); k.cone(0xefe2c4, (0, .95, 0), .05, .16, 5, (0, 0, .25)); k.cyl(0xb5502e, (0, .8, 0), .05, .05, 6)
# ---------- s3 ----------
B3, B3B, H3, SEIL, BL3 = 0xc09a52, 0xa8803e, 0x7a4e2c, 0xcbb27a, (0xe84a5f, 0xf6b22c, 0xf7f0e0)
def s3_steg(k):
    [k.box(k.pick((B3, B3B, 0xcfa862)), (x, -.045, 0), (.3, .055, .56), b=0) for x in (.17, .5, .83)]; [k.rod(SEIL, (0, -.06, g * .25), (1, -.06, g * .25), .022, 3) for g in (1, -1)]
    for g in (1, -1): z = g * .3; k.rod(SEIL, (0, .43, z), (1, .43, z), .024, 4); k.rod(H3, (0, -.06, g * .27), (0, .44, z), .022, 4); [k.rod(SEIL, (a, -.05, g * .27), (b, .43, z), .012, 3) for a, b in ((.02, .5), (.98, .5))]
    [knauf(k, BL3[i % 3], (x, .46, z), .045) for i, (x, z) in enumerate(((.3, .3), (.75, .3), (.5, -.3)))]
def s3_stuetze(k): k.box(0xb0a692, (0, 0, 0), (.15, .09, .15), b=0); k.cyl(H3, (0, .05, 0), .05, .95, 7); [k.cyl(SEIL, (0, y, 0), .06, .05, 6) for y in (.5, .88)]
def s3_leiter(k): [k.cyl(B3, (0, 0, g * .15), .03, 1.0, 5) for g in (1, -1)]; [k.rod(B3B, (0, y, -.17), (0, y, .17), .026, 4) for y in (.1, .29, .48, .67, .86)]; [k.cyl(SEIL, (0, y - .03, g * .15), .042, .06, 5) for y in (.1, .86) for g in (1, -1)]
def s3_leine(k): k.rod(0x5f8f3a, (0, 0, 0), (1, 0, 0), .02, 3); [knauf(k, BL3[i % 3], (.08 + i * .168, -.02, 0), .055) for i in range(6)]; [knauf(k, k.pick((BLATT, BLATT2)), (.16 + i * .168, -.01, .0), .045) for i in range(5)]
def s3_mast(k): k.cyl(B3, (0, 0, 0), .038, 1.0, 6); [k.cyl(B3B, (0, y, 0), .045, .04, 6) for y in (.3, .65)]; knauf(k, BL3[0], (0, 1.0, 0), .055)
# ---------- s4 ----------
def s4_steg(k): [k.box(0x8a6240, (.5, -.1, g * .32), (1.0, .11, .1), b=0) for g in (1, -1)]; [k.box(0x9f7448, (x, 0, 0), (.08, .07, .86), b=0) for x in (.25, .75)]; [k.blob(mix(BLATT, BLATT2, k.R()), (x, .06, z), (.24, .09, .2), 1, .12) for x, z in ((.18, .2), (.55, -.16), (.86, .18))]; [knauf(k, 0x6c3f8e, (x, -.14, z), .065) for x, z in ((.2, .2), (.3, .18), (.8, -.2), (.7, -.18))]
def s4_leine(k): k.rod(0x5f7f3a, (0, 0, 0), (1, 0, 0), .024, 3); [knauf(k, k.pick((BLATT, 0x6a9a3e)), (.07 + i * .123, -.015, 0), .05) for i in range(8)]; [zwei(k, [(x, -.02, .02), (x + .06, -.02, .02), (x + .05, -.2, .03), (x - .01, -.18, .03)], T) for x in (.02, .47, .92)]
def s4_mast(k): k.box(MARMOR2, (0, 0, 0), (.16, .08, .16), b=0); k.cyl(MARMOR, (0, .07, 0), .062, .85, 8, .86); k.box(MARMOR2, (0, .91, 0), (.16, .09, .16), b=0)
# ---------- s5 ----------
R5, H5, ZG5 = 0xa8352a, 0x6b432a, (0x6c7480, 0x7d8490, 0x5f6672)
def gel5(k, h):
    bohlen(k, .0, .56, 4, (0x95683e, 0x85592f, 0xa4754a), .075)
    k.box(H5, (.5, -.08, 0), (1.0, .025, .56), b=0)      # geschlossene Unterseite, auf ihr sitzen die Stützen
    for g in (1, -1): z = g * .26; k.box(R5, (.05, 0, z), (.09, h, .08), b=0); k.box(R5, (.5, .3, z), (1.0, .07, .08), b=0); k.box(H5, (.5, .1, z), (1.0, .04, .05), b=0); [k.box(H5, (.22 + i * .19, .02, z), (.035, .29, .035), b=0) for i in range(5)]
def s5_bohle(k): gel5(k, .42)
def s5_steg(k): gel5(k, .76); [k.box(R5, (.5, .7, g * .26), (1.0, .09, .09), b=0) for g in (1, -1)]; schraege(k, ZG5, .76, .4, .2, 3); k.box(0xf2ede0, (.5, .95, 0), (1.0, .06, .1), b=0)
def s5_leiter(k): [k.box(H5, (0, 0, g * .155), (.09, 1.0, .05), b=0) for g in (1, -1)]; [k.box(0x95683e, (0, y, 0), (.1, .045, .28), b=0) for y in (.1, .28, .46, .64, .82)]
def s5_leine(k):
    k.rod(H5, (0, 0, 0), (1, 0, 0), .014, 3)
    for x, c, m in ((.18, 0xffe2a0, 'g'), (.5, T, 't'), (.82, 0xffe2a0, 'g')): dreh(k, c, [(.045, -.215), (.072, -.17), (.072, -.1), (.045, -.05)], 7, m, p=(x, 0, 0)); [k.cyl(H5, (x, y, 0), .048, .025, 6) for y in (-.23, -.055)]
def s5_mast(k): k.box(0x9a9ca0, (0, 0, 0), (.14, .09, .14), b=0); k.box(R5, (0, .06, 0), (.09, .94, .09), b=0); k.box(H5, (0, .9, 0), (.22, .07, .09), b=0)
def s5_stuetze(k): k.box(0x9a9ca0, (0, 0, 0), (.2, .11, .16), b=0); k.box(H5, (0, .07, 0), (.12, .88, .11), b=0); k.box(H5, (0, .92, 0), (.3, .08, .12), b=0)
import re
for _n in [n for n in list(globals()) if re.match(r"s\d_", n)]: globals()[_n] = ganz(globals()[_n])
# ====================================================================== Wehrgang aus Pfählen: gemeinsame Holzmauer, Ecke, Tor
PF, PF2, SPITZ = 0x9a6a3c, 0x7f5530, 0xd9b27c
def pfahl(k, x, z=0., h=.68, r=.085, n=6): dreh(k, [k.pick((PF, PF2, 0xa87848)), SPITZ], [(r, 0), (r, h), (0, h + .18)], n, p=(x, 0, z), r=(0, k.R(0, 1), 0))
def wallw_a(k): k.ao = .5; [pfahl(k, (i + 1) * .75 / 4.5, 0, (.66, .68, .63, .67)[i]) for i in range(4)]; [k.box(HD, (.375, y, s * .1), (.75, .09, .05), b=0) for y in (.2, .47) for s in (1, -1)]
def wallw_c(k): k.ao = .5; dreh(k, [PF2, PF, SPITZ], [(.16, 0), (.15, .05), (.15, .8), (0, 1.03)], 8); k.cyl(T, (0, .55, 0), .17, .15, 8, m='t'); [k.cyl(ROPE, (0, y, 0), .17, .05, 8) for y in (.2,)]
def gatew(k):
    """Holztor: dicke Pfosten, Wehrgang mit Ziegeldach, Torflügel (Teil door) hebt sich"""
    platz(k, (0, 0, 0), 4.3, 1.4, 0xc9ab72, n=12); k.ao = .7
    for s in (1, -1):
        for i in range(6): pfahl(k, s * (2.167 - i * .1667), 0, (.66, .68, .63, .67, .69, .65)[i])
        [k.box(HD, (s * 1.72, y, z * .1), (1.06, .09, .05), b=0) for y in (.2, .47) for z in (1, -1)]
        for z in (.34, -.34): dreh(k, [PF2, PF], [(.15, 0), (.14, 1.72)], 7, p=(s * .99, 0, z)); k.box(FELS2, (s * .99, 0, z), (.42, .2, .38), b=.04); balken(k, (s * .99, 1.72, z), (s * .99, 2.28, z), .12)
        balken(k, (s * .99, .05, .68), (s * .99, 1.2, .38), .11); banner(k, (s * .99, 1.5, .5), .34, .84); banner(k, (s * .99, 1.5, -.5), .34, .84, PI)
    for z in (.34, -.34): k.box(EICHE, (0, 1.42, z), (2.5, .2, .18), b=.03); [k.beam(EICHE, (e * .88, 1.02, z), (e * .55, 1.44, z), .09, .09, 0) for e in (1, -1)]
    k.box(EICHE2, (0, 1.6, 0), (2.4, .08, 1.0), b=.01)
    for z, r in ((.46, 0), (-.46, PI)): [rel(k, k.pick((PF, PF2, 0xa87848)), (-.98 + i * .28, 1.56, z), .265, .4 * k.R(.94, 1.06), .05, r, b=.01) for i in range(8)]
    dach(k, (0, 2.24, 0), 2.2, .74, .5, 0, .1, .14, deck=DT.neu(la=.3), fach=False, giebel=0x9a6a3c); [fahne(k, (e * 1.04, 2.62, 0), .6, .46, .3) for e in (1, -1)]; wappen(k, (0, 1.78, .52), .17); wappen(k, (0, 1.78, -.52), .17, PI)
    with k.part('door', (0, 0, 0)):
        k.box(HD, (0, .03, 0), (1.62, 1.1, .06), b=0); [[rel(k, k.pick((PF, 0xa87848, PF2)), (-.71 + i * .203, .0, q * .03), .195, 1.16, .04, 0 if q > 0 else PI, b=.012) for i in range(8)] for q in (1, -1)]; [[rel(k, EISEN, (0, y, q * .065), 1.6, .1, .025, 0 if q > 0 else PI, b=.008) for y in (.2, .82)] for q in (1, -1)]; flach(k, T, (0, .38, .078), .44, .38, m='t'); flach(k, T, (0, .38, -.078), .44, .38, PI, m='t'); sternchen(k, (0, .57, .082), .15)
def gtower(k):
    """Geschützturm: gedrungener Feldsteinturm mit Farbband, offene Plattform, drehbare Kanone (Teil gun)"""
    platz(k, (0, 0, 0), 2.8, 2.8, 0xb9ac8c); n = 12; Y = 2.5; R = lambda y: 1.22 - .1 * (y - .4) / 1.7
    dreh(k, [FELS3, FELS2, FELS, T, FELS, FELS2, FELS2], [(1.4, 0), (1.36, .34), (1.24, .42), (R(1.5), 1.5)], n); dreh(k, T, [(R(1.5) + .004, 1.5), (R(1.78) + .004, 1.78)], n, 't'); dreh(k, [FELS, FELS2, FELS2, FELS2], [(R(1.78), 1.78), (R(2.05), 2.05), (1.32, 2.3), (1.34, Y), (0, Y)], n); [dreh(k, GOLD, [(R(y) + .005, y), (R(y) + .03, y + .03), (R(y) + .005, y + .06)], n) for y in (1.47, 1.77)]
    for i in range(18): a = i * 2.39996; y = .5 + (i * .37 % .95); rel(k, k.pick((FELS2, FELS3, 0xb0a698)), (math.sin(a) * R(y) * .97, y, math.cos(a) * R(y) * .97), .34, .2, .06, a) if abs(math.sin(a)) > .3 or math.cos(a) < 0 else None
    [k.box(k.pick((FELS2, 0xc4baa8)), (math.sin(a) * 1.22, Y - .02, math.cos(a) * 1.22), (.4, .34, .24), (0, a, 0), b=.04) for a in [(i + .5) / 9 * TAU for i in range(9)]]; oben(k, FELS, (0, Y + .004, 0), .1, .1); faces(k, [(math.sin(i / n * TAU) * 1.04, Y + .006, math.cos(i / n * TAU) * 1.04) for i in range(n)], [tuple(range(n))], [rgb(T)], 't'); faces(k, [(math.sin(i / n * TAU) * .84, Y + .012, math.cos(i / n * TAU) * .84) for i in range(n)], [tuple(range(n))], [rgb(0xb5ac9c)]); k.cyl(EICHE2, (0, Y, 0), .58, .05, 12)
    tuer(k, (0, .04, 1.3), .56, .84); [fenster_schlitz(k, (math.sin(a) * (R(.9) - .0), .85, math.cos(a) * (R(.9) - .0)), .13, .4, a) for a in (.95, -.95, 2.2, -2.2)]; [banner(k, (math.sin(a) * (R(1.4) + .02), 1.42, math.cos(a) * (R(1.4) + .02)), .42, .8, a) for a in (1.57, -1.57, PI)]; wappen(k, (0, 1.64, R(1.64) + .03), .24)
    [k.ball(0x3a3d42, (-1.02 + x, .1 + y, 1.15 + z), .1, 1) for x, y, z in ((0, 0, 0), (.2, 0, .03), (.1, 0, -.17), (.1, .15, -.04))]; pulverfass(k, (1.15, 0, .95), .95); kiste(k, (1.2, 0, .5), .32, .2); fahne(k, (0, 2.2, -1.28), 1.55, .62, .4)
    with k.part('gun', (0, 2.55, 0)):
        for g in (1, -1): x0, x1 = g * .11, g * .2; P = [(-.42, .06), (-.42, .2), (-.24, .2), (-.24, .29), (-.06, .29), (-.06, .36), (.28, .36), (.34, .06)]; V = [(x, y, z) for x in (x0, x1) for z, y in P]; koerper(k, V, [tuple(range(8)), tuple(range(8, 16))] + [(i, (i + 1) % 8, 8 + (i + 1) % 8, 8 + i) for i in range(8)], T, 't'); [k.cyl(0x3a2a20, (g * .24 - .05, .09, z), .09, .1, 8, 1, (0, 0, -PI / 2)) for z in (-.28, .2)]
        k.box(EICHE2, (0, .1, -.05), (.24, .07, .7), b=0)
        with k.at((0, .38, 0), 0, 1, PI / 2): dreh(k, [GOLD, GOLD, 0x565c66, GOLD, GOLD, 0x565c66, GOLD, GOLD, 0x1c1a1a, 0x1c1a1a], [(.0, -.5), (.07, -.46), (.15, -.38), (.155, -.1), (.17, -.06), (.15, -.02), (.12, .68), (.16, .74), (.155, .86), (.08, .86), (0, .7)], 11)
    k.mark('spots', (0, Y, -.6), 0)
# ====================================================================== Brücken: Segmente entlang z·Breite, Joch und Pfeiler (Maße wie sea.py: BW 1,5, BZ 1,42)
def bridge_s0(k):
    [k.box(k.pick((HZ, HZ2, 0xa87a4a)), (-.625 + i * .25, -.07, k.R(-.01, .01)), (.238, .07, 2.96 + k.R(-.05, .03)), b=.014) for i in range(6)]; [k.box(HD, (0, -.2, z), (1.5, .14, .16), b=0) for z in (-1.25, 0, 1.25)]
    for s in (1, -1):
        for x in (-.375, .375): k.box(HD, (x, -.2, s * 1.42), (.13, .6, .13), b=.02); k.box(0xa87a4a, (x, .39, s * 1.42), (.17, .05, .16), b=0); k.cyl(ROPE, (x, .2, s * 1.42), .092, .06, 6)
        k.box(HZ2, (0, .29, s * 1.42), (1.5, .08, .09), b=0); k.box(HD, (0, 0, s * 1.42), (1.5, .07, .08), b=0)
def bridge_p0(k):
    k.box(HD, (0, -.3, 0), (.3, .19, 2.82), b=.02)
    for i, z in enumerate((-1.2, 0, 1.2)): k.cyl(k.pick((PF2, HD)), (0, -2.4, z * 1.06), .14, 2.12, 7, .9, (0, 0, 0)); k.cyl(ROPE, (0, -.55, z * 1.06), .145, .1, 7); k.cyl(0x5f7040, (0, -2.3, z * 1.06), .15, .3, 7)
    k.beam(HZ2, (.13, -1.75, -1.25), (.13, -.42, 1.15), .12, .07, 0); k.beam(HZ2, (-.13, -1.75, 1.25), (-.13, -.42, -1.15), .12, .07, 0); [k.box(HD, (s * .12, -1.35, 0), (.07, .14, 2.72), b=0) for s in (1, -1)]
ST = (FELS2, FELS, 0xb0a698, 0x9a9184)
def bridge_s1(k):
    k.box(FELS3, (0, -.34, 0), (1.5, .29, 2.94), b=0)
    for i in range(6):
        z0 = -1.29 + i * .43; J = (-.75, -.2, .3, .75) if i % 2 else (-.75, -.32, .2, .75); [k.box(k.pick(ST), ((a + b) / 2, -.05, z0 + .215), (b - a - .02, .05 - k.R(0, .008), .41), b=0) for a, b in zip(J, J[1:])]
    for s in (1, -1):
        k.box(FELS3, (0, -.36, s * 1.47), (1.5, .14, .14), b=0); k.box(FELS, (0, -.05, s * 1.42), (1.5, .32, .18), b=0); [k.box(tint(FELS2, k.R(.95, 1.06)), (-.5 + i * .5, .26, s * 1.42), (.488, .16, .25), b=.035) for i in range(3)]; [[rel(k, k.pick(ST), (x, y, s * 1.42 + q * .09), w, .12, .03, 0 if q > 0 else PI) for q in (1, -1)] for x, y, w in ((-.45, .02, .34), (.1, .1, .36), (.5, .0, .3))]
def bridge_p1(k):
    O = [(.38, 1.36), (0, 1.84), (-.38, 1.36), (-.38, -1.36), (0, -1.84), (.38, -1.36)]; n = 6
    def ring(y0, y1, f0, f1, c): faces(k, [(x * f, y, z * f) for y, f in ((y0, f0), (y1, f1)) for x, z in O], [(i, (i + 1) % n, n + (i + 1) % n, n + i)[::-1] for i in range(n)], [tint(c, 1 if i % 3 else .93) for i in range(n)])
    ring(-2.4, -1.95, 1.12, 1.1, 0x6f7560); ring(-1.95, -.9, 1.1, 1.05, FELS); ring(-.9, -.78, 1.1, 1.1, FELS2); faces(k, [(x * 1.1, -.78, z * 1.1) for x, z in O], [tuple(range(n))[::-1]], [rgb(FELS2)]); faces(k, [(x * 1.05, -.9, z * 1.05) for x, z in O], [tuple(range(n))[::-1]], [rgb(FELS2)]); [koerper(k, [(-.38, -.78, s * 1.35), (.38, -.78, s * 1.35), (0, -.78, s * 1.9), (0, -.34, s * 1.35)], [(0, 1, 2), (0, 2, 3), (1, 2, 3), (0, 1, 3)], FELS2) for s in (1, -1)]
    k.box(FELS, (0, -.8, 0), (.74, .55, 2.74), b=0); k.box(FELS2, (0, -.34, 0), (.86, .22, 2.92), b=.03); [[rel(k, k.pick(ST), (s * .385, y, z + (.22 if i % 2 else 0)), .5, .26, .05, s * PI / 2) for z in (-.9, -.1, .65)] for i, y in enumerate((-1.85, -1.5, -1.18, -.72)) for s in (1, -1)]
for _n in ('bridge_s0', 'bridge_p0', 'bridge_s1', 'bridge_p1'): globals()[_n] = ganz(globals()[_n])
# ====================================================================== Felder: Furchen unter 9 cm in der Mitte (js/field.js setzt die Halme darauf), Einfassung außen
def feld(k, erde, rand, pf, gruen, aehre, stein=False, graben=False):
    faces(k, [(x * 1.5, .012, z * 1.5) for x, z in ((-1, 1), (1, 1), (1, -1), (-1, -1))], [(0, 1, 2, 3)], [tint(erde, .72)]); n = 7
    for i in range(n): z = -1.2 + 2.4 * i / (n - 1); koerper(k, [(x * 1.25, y, z + w) for x in (-1, 1) for y, w in ((0, .17), (.065, .08), (.065, -.08), (0, -.17))], [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6)], tint(erde, k.R(.94, 1.08)))
    for s in range(4):
        with k.at((0, 0, 0), s * PI / 2):
            if stein: [k.box(k.pick(rand), (-1.28 + i * .427, 0, 1.4), (.41, .13 + .03 * (i % 2), .16), b=.02) for i in range(7)]
            else: k.box(k.pick(rand), (0, 0, 1.4), (2.72, .13, .13), b=0)
            k.box(pf, (1.4, 0, 1.4), (.19, .3, .19), b=.03); koerper(k, [(1.4 + a * .11, .3, 1.4 + b * .11) for a, b in ((1, 1), (1, -1), (-1, -1), (-1, 1))] + [(1.4, .36, 1.4)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], T, 't')
    if graben: faces(k, [(x * 1.25, .075, z) for x, z in ((-1, .1), (1, .1), (1, -.1), (-1, -.1))], [(0, 1, 2, 3)], [rgb(WASSER)])
    for i in range(n):
        for j in range(9): x = -1.1 + j * .275 + k.R(-.04, .04); z = -1.2 + 2.4 * i / (n - 1); h = k.R(.2, .3); k.cone(mix(*gruen, k.R()), (x, .1, z), .1, h, 4, jit=.1); aehre and knauf(k, aehre, (x, .1 + h * .8, z), .045)
def farm_0(k): feld(k, 0x8a5f3c, (HD, HZ2), HD, (0x6fa03c, 0x8fbc50), None)
def farm_1(k): feld(k, 0x94683f, (HZ, 0xa87a4a), HZ2, (0xb8a63c, 0xa0a844), None)
def farm_2(k): feld(k, 0x7f5636, (FELS2, 0xb0a698, FELS), FELS2, (0xdcae40, 0xc99a34), None, True, True)
wallw_a.stoff = wallw_c.stoff = 'ziegel'
ALLE = {n: globals()[n] for n in ('wallw_a', 'wallw_c', 'gatew', 'gtower', 'bridge_s0', 'bridge_p0', 'bridge_s1', 'bridge_p1', 'farm_0', 'farm_1', 'farm_2')}
