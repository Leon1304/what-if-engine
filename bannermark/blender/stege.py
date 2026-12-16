# Verbindungen zwischen nahen Wohnhäusern, je Baustil s0–s5 (nur Optik, js/links.js setzt sie zusammen):
#   s<i>_steg  Stück eines Stegs oder Gangs, Länge 1 entlang +x (x 0…1), Lauffläche bei y = 0, Breite entlang z. Das Spiel reiht mehrere Stücke
#              aneinander und streckt sie auf die Lücke (s1: ein Bogen, als Ganzes gestreckt; s2 hat keinen Steg)
#   s<i>_leine Stück einer Leine mit Wäsche, Wimpeln, Teppichen, Blüten oder Laternen, Länge 1 entlang +x, Leine bei y = 0
#   s<i>_mast  Pfosten oder Säule, 1 hoch (das Spiel streckt ihn auf die Höhe der Leine oder der Laube)
#   s<i>_bohle offener Steg ohne Dach (s0, s1, s5), wie s<i>_steg, für Wände, die für den überdachten Gang zu niedrig sind
#   s<i>_leiter Leiter oder steile Treppe, 1 hoch entlang y, Breite entlang z (s0, s1, s3, s5): endet ein Steg vor einem Haus ohne passende Wand auf Stützen, führt sie hinunter
#   s<i>_stuetze Stütze unter einem erhöhten Steg, 1 hoch, vom Boden bis unter den Steg gestreckt (s0, s1, s3, s5). Unterkanten (js/linkview.js LOOK.bed):
#              s0 Balken bei -0,17, s1 Platte bei -0,2 (die Bögen setzen mit -0,5 an den Pfeilerflanken an), s4 Balken bei -0,1, s5 Bohlen bei -0,08; s3-Pfosten stehen neben den Bohlen
#   Alle diese Modelle werden ohne Bodenschnitt gebaut (k.cull = False), sonst fehlte alles unter y = 0
import re
from common import *
def two_(k, V, c, m=None):
    """Fläche, von beiden Seiten sichtbar"""
    n = len(V); k.add(V, [tuple(range(n)), tuple(range(n))[::-1]], c, m or ('t' if c == T else 'v'), jit=.02)
def gab(k, x0, x1, y, w, h, c, c2, n=3):
    """Satteldach entlang x: Bahnen in zwei Farben, Traufe bei ±w, First h höher"""
    for g in (1, -1):
        for i in range(n):
            a, b = x0 + (x1 - x0) * i / n, x0 + (x1 - x0) * (i + 1) / n; q = [(a, y, g * w), (b, y, g * w), (b, y + h, 0), (a, y + h, 0)]
            k.add(q if g > 0 else q[::-1], [(0, 1, 2, 3)], mix(c, c2, (i % 2) * .6 + k.R(0, .3)), jit=.03); k.add(q if g < 0 else q[::-1], [(0, 1, 2, 3)], tint(c, .55), jit=0)
def kleid(k, x, w, h, c, z=0., m=None):
    """Wäschestück an der Leine mit zwei Klammern"""
    two_(k, [(x, -.01, z), (x + w, -.01, z), (x + w * .96, -h, z + .02), (x + w * .04, -h * .97, z + .02)], c, m); [k.box(WOOD2, (x + w * u, -.035, z), (.018, .05, .02), b=0) for u in (.15, .85)]
# ---------------------------------------------------------------------- s0 Fachwerk (Aldermark, Frostgard, Glutmoor, Sturmküste)
def s0_steg(k):                                                         # Laubengang aus Eichenfachwerk mit Schindeldach und Blumenkasten
    k.box(WOOD2, (.5, -.07, 0), (1.0, .07, .58), b=0); [k.box(mix(WOOD, WOOD2, k.R()), (.125 + i * .25, -.005, 0), (.23, .012, .56), b=0) for i in range(4)]; [k.box(OAKW, (.5, -.17, g * .26), (1.0, .1, .08), b=0) for g in (1, -1)]
    for g in (1, -1):
        z = g * .27; k.box(OAKW, (.04, 0, z), (.07, .8, .07), b=0); k.box(OAKW, (.5, .74, z), (1.0, .07, .07), b=0); k.box(OAKW, (.5, .4, z), (1.0, .05, .06), b=0)
        [k.beam(OAKW, (a, .02, z), (b, .38, z), .045, .04, 0) for a, b in ((.08, .96), (.96, .08))]; two_(k, [(.08, .02, z * .99), (.96, .02, z * .99), (.96, .38, z * .99), (.08, .38, z * .99)], 0xe9dfc6)
    gab(k, 0, 1, .8, .38, .24, 0x8d6641, 0x7c8848, 2); k.rod(0x6f4e33, (0, 1.045, 0), (1, 1.045, 0), .03, 4)
    k.box(0x7a5532, (.5, .42, .31), (.34, .09, .08), b=0); [k.ball(c, (.38 + i * .12, .53, .31), .045, 0) for i, c in enumerate((0xd8402c, 0xf4ecd8, 0xd8402c))]; [k.ball(0x5f8f3a, (.36 + i * .1, .5, .33), .04, 0) for i in range(3)]
def s0_stuetze(k):                                                      # Eichenpfosten mit Steinsockel, Kopfholz und zwei Kopfbändern entlang des Gangs (1 hoch)
    k.box(STONE2, (0, 0, 0), (.17, .07, .17), b=0); k.box(OAKW, (0, .05, 0), (.09, .9, .09), b=0); k.box(OAKW, (0, .94, 0), (.36, .06, .11), b=0)
    [k.beam(OAKW, (0, .66, 0), (g * .16, .94, 0), .045, .045, 0) for g in (1, -1)]
def s0_bohle(k):                                                        # offener Steg aus Eichenbohlen, Geländer mit Andreaskreuz und Blumenkasten
    k.box(WOOD2, (.5, -.07, 0), (1.0, .07, .58), b=0); [k.box(mix(WOOD, WOOD2, k.R()), (.125 + i * .25, -.005, 0), (.23, .012, .56), b=0) for i in range(4)]; [k.box(OAKW, (.5, -.17, g * .26), (1.0, .1, .08), b=0) for g in (1, -1)]
    for g in (1, -1):
        z = g * .27; k.box(OAKW, (.04, 0, z), (.07, .46, .07), b=0); k.box(OAKW, (.5, .43, z), (1.0, .06, .08), b=0); k.box(OAKW, (.5, .2, z), (1.0, .04, .05), b=0)
        [k.beam(OAKW, (a, .02, z), (b, .41, z), .04, .035, 0) for a, b in ((.1, .94), (.94, .1))]
    k.box(0x7a5532, (.5, .26, .31), (.3, .08, .07), b=0); [k.ball(c, (.4 + i * .1, .37, .31), .04, 0) for i, c in enumerate((0xd8402c, 0xf4ecd8, 0xd8402c))]; [k.ball(0x5f8f3a, (.38 + i * .1, .35, .33), .035, 0) for i in range(3)]
def s0_leiter(k):                                                       # Eichenleiter mit fünf Sprossen (1 hoch; das Spiel neigt und streckt sie)
    [k.box(OAKW, (0, 0, g * .15), (.055, 1.0, .05), b=0) for g in (1, -1)]; [k.box(WOOD2, (0, y, 0), (.04, .035, .32), b=0) for y in (.1, .29, .48, .67, .86)]
def s0_leine(k):                                                        # Wäscheleine: Hemd, Laken in Spielerfarbe, Tuch
    k.rod(ROPE, (0, 0, 0), (1, 0, 0), .01, 3); kleid(k, .06, .22, .26, 0xf4ecd8); kleid(k, .36, .3, .34, T); kleid(k, .74, .18, .2, 0x9cb0c8)
def s0_mast(k):                                                         # Wäschepfahl mit Querholz
    k.rod(WOOD, (0, 0, 0), (0, 1.02, 0), .035, 5); k.box(WOOD2, (0, .96, 0), (.07, .06, .26), b=0); k.box(STONE2, (0, 0, 0), (.14, .06, .14), b=0)
# ---------------------------------------------------------------------- s1 Wüste und Mittelmeer (Sonnharen, Karthager, Osmanen)
def s1_steg(k):                                                         # Sabat: gemauerter Bogen mit Stube darüber, Fenstern, Kachelband und Teppich auf dem Flachdach (als Ganzes gestreckt)
    W, P = .3, 0xead9b2; k.box(P, (.5, -.2, 0), (1.0, .2, W * 2), b=0); [k.box(tint(P, .96), (.5, 0, g * (W - .05)), (1.0, .42, .1), b=0) for g in (1, -1)]
    k.box(tint(P, .9), (.5, .42, 0), (1.0, .04, W * 2 - .04), b=0); [k.box(tint(P, 1.05), (.5, .42, g * (W - .02)), (1.02, .09, .08), b=0) for g in (1, -1)]
    two_(k, [(.22, .465, -.17), (.78, .465, -.17), (.78, .465, .17), (.22, .465, .17)][::-1], T); [two_(k, [(.24, .467, z - .02), (.76, .467, z - .02), (.76, .467, z + .02), (.24, .467, z + .02)][::-1], 0xf0d9a0) for z in (-.12, .12)]
    # Bogenzwickel: an den Enden (Kämpfer auf dem Pfeiler) bis 0,5 unter den Boden, zur Mitte hin bis auf die Platte
    n = 10; X = [i / n for i in range(n + 1)]; Y = [-.2 - .3 * (abs(2 * x - 1)) ** 2.2 for x in X]
    for g in (1, -1): k.add([(x, -.2, g * W) for x in X] + [(x, y, g * W) for x, y in zip(X, Y)], [(i, i + 1, n + 2 + i, n + 1 + i)[::(-1 if g > 0 else 1)] for i in range(n)], tint(P, .93), jit=.02)
    k.add([(x, y, g * W) for x, y in zip(X, Y) for g in (1, -1)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)], tint(P, .7), jit=.02)
    [k.box(c, (.5, y, g * (W + .004)), (1.0, .05, .008), b=0) for g in (1, -1) for y, c in ((-.13, 0x2c62a8), (-.08, 0xf5f3ea), (.36, T))]
    for g in (1, -1):                                                   # zwei Fenster je Seite mit blauen Läden
        for x in (.3, .7): k.box(0x3a2a20, (x, .1, g * (W + .006)), (.12, .17, .01), b=0); [k.box(0x2c62a8, (x + u * .085, .1, g * (W + .01)), (.045, .17, .01), b=0) for u in (1, -1)]
def s1_stuetze(k):                                                      # Gemauerter Pfeiler zwischen den Bögen bis unter die Platte: Sockel, Schaft mit Kachelband, Deckplatte (1 hoch)
    P = 0xead9b2; k.box(tint(P, .88), (0, 0, 0), (.32, .1, .64), b=0); k.box(tint(P, .97), (0, .1, 0), (.3, .84, .58), b=0); k.box(tint(P, 1.05), (0, .94, 0), (.34, .06, .62), b=0)
    k.box(0x2c62a8, (0, .52, 0), (.305, .05, .585), b=0); k.box(0xf5f3ea, (0, .57, 0), (.305, .02, .585), b=0)
def s1_bohle(k):                                                        # gemauerter Steg: Platte wie unter dem Bogen, niedrige verputzte Brüstung mit Kachelband, Teppich
    W, P = .3, 0xead9b2; k.box(P, (.5, -.2, 0), (1.0, .2, W * 2), b=0); [k.box(tint(P, .96), (.5, 0, g * (W - .04)), (1.0, .3, .08), b=0) for g in (1, -1)]; [k.box(tint(P, 1.05), (.5, .3, g * (W - .04)), (1.02, .04, .1), b=0) for g in (1, -1)]
    [k.box(c, (.5, y, g * (W + .004)), (1.0, .04, .008), b=0) for g in (1, -1) for y, c in ((-.13, 0x2c62a8), (-.09, 0xf5f3ea), (.17, 0x2c62a8))]
    two_(k, [(.15, .005, -.13), (.85, .005, -.13), (.85, .005, .13), (.15, .005, .13)][::-1], T); [two_(k, [(.17, .007, z - .015), (.83, .007, z - .015), (.83, .007, z + .015), (.17, .007, z + .015)][::-1], 0xf0d9a0) for z in (-.09, .09)]
def s1_leiter(k):                                                       # Leiter aus Palmholz mit Seilbunden (1 hoch)
    [k.box(0x8a6240, (0, 0, g * .15), (.05, 1.0, .05), b=0) for g in (1, -1)]; [k.box(0xa98058, (0, y, 0), (.04, .03, .32), b=0) for y in (.1, .29, .48, .67, .86)]
    [k.box(ROPE, (0, y - .02, g * .15), (.06, .05, .06), b=0) for y in (.1, .48, .86) for g in (1, -1)]
def s1_leine(k):                                                        # Leine mit zwei gestreiften Teppichen
    k.rod(ROPE, (0, 0, 0), (1, 0, 0), .01, 3)
    for x, w, c, c2 in ((.08, .36, 0xb5432f, 0xe6a52e), (.54, .38, T, 0xf0d9a0)):
        two_(k, [(x, -.01, 0), (x + w, -.01, 0), (x + w, -.4, .01), (x, -.4, .01)], c, 't' if c == T else 'v'); [two_(k, [(x + .02, y, .012), (x + w - .02, y, .012), (x + w - .02, y - .035, .012), (x + .02, y - .035, .012)], c2) for y in (-.08, -.3)]
def s1_mast(k):                                                         # Holzpfahl mit Messingknauf
    k.rod(0x8a6240, (0, 0, 0), (0, 1.0, 0), .035, 5); k.ball(GOLD, (0, 1.02, 0), .045, 0); k.box(0xc9b48a, (0, 0, 0), (.14, .08, .14), b=0)
# ---------------------------------------------------------------------- s2 Zelte und Hütten (Weitgras, Zulu)
def s2_leine(k):                                                        # Leine mit Wimpeln aus Fell und bemaltem Leder, in der Mitte eine Feder
    k.rod(0x8a6a44, (0, 0, 0), (1, 0, 0), .011, 3)
    for i in range(5): x = .05 + i * .19; c = (T, 0xd9a55a, 0xf0e6d2, 0xb5502e, T)[i]; two_(k, [(x, -.005, 0), (x + .15, -.005, 0), (x + .075, -.2 - .04 * (i % 2), .01)], c)
    k.rod(0x2a211c, (.5, -.01, .01), (.52, -.24, .03), .008, 3); two_(k, [(.5, -.12, .02), (.54, -.12, .03), (.53, -.26, .04)], 0xf4ecd8)
def s2_mast(k):                                                         # Stange mit Horn und Federbusch
    k.rod(0x7a5532, (0, 0, 0), (0, 1.0, 0), .035, 5); k.cone(0xe8dcc0, (0, .98, 0), .04, .14, 5, (0, 0, .4)); [k.rod(c, (0, .9, 0), (x, .78, .03), .012, 3) for x, c in ((.06, 0xb5502e), (-.05, 0xf4ecd8))]
# ---------------------------------------------------------------------- s3 Regenwald und Bergland (Grünstrom, Jadehöh)
BL = (0xe84a5f, 0xf6b22c, 0xf7f0e0, 0xd65aa8)
def s3_steg(k):                                                         # Hängebrücke: Bohlen auf Seilen, Handlauf mit Blüten (Stücke folgen dem Durchhang)
    [k.box(mix(0x7a5232, 0xa98a48, k.R()), (x, -.04, 0), (.34, .045, .56), (0, 0, k.R(-.05, .05)), b=0) for x in (.22, .7)]; [k.rod(0xb79d66, (0, -.06, g * .25), (1, -.06, g * .25), .018, 3) for g in (1, -1)]
    for g in (1, -1): z = g * .3; k.rod(0xb79d66, (0, .42, z), (1, .42, z), .016, 3); k.rod(0x8a6a44, (0, -.06, g * .26), (0, .42, z), .012, 3); k.rod(0x5f8f3a, (.1, .42, z), (.9, .42, z), .022, 3)
    [k.ball(BL[i % 4], (x, .45, z), .035, 0) for i, (x, z) in enumerate(((.3, .3), (.75, .3), (.5, -.3), (.15, -.3)))]
def s3_stuetze(k):                                                      # Brückenpfosten aus Hartholz, Seilbunde wo Boden und Handlauf ansetzen (1 hoch: bis über den Handlauf)
    k.box(0x6f6a60, (0, 0, 0), (.15, .06, .15), b=0); k.rod(0x6b4a2c, (0, .04, 0), (0, 1.0, 0), .042, 6); [k.cyl(0xb79d66, (0, y, 0), .05, .035, 6) for y in (.5, .9)]
def s3_leiter(k):                                                       # Bambusleiter mit Seilbunden (1 hoch)
    [k.rod(0xc9b26a, (0, 0, g * .15), (0, 1.0, g * .15), .026, 5) for g in (1, -1)]; [k.rod(0xa98a48, (0, y, -.17), (0, y, .17), .019, 4) for y in (.1, .29, .48, .67, .86)]
    [k.cyl(0xb79d66, (0, y - .025, g * .15), .033, .05, 5) for y in (.1, .48, .86) for g in (1, -1)]
def s3_leine(k):                                                        # Blütengirlande mit Blättern
    k.rod(0x5f8f3a, (0, 0, 0), (1, 0, 0), .018, 3); [k.ball(BL[i % 4], (.08 + i * .14, -.03, 0), .045, 0) for i in range(7)]; [k.ball(0x4f8f38, (.15 + i * .14, -.01, .02), .035, 0, r=(0, 0, 0)) for i in range(6)]
def s3_mast(k):                                                         # Bambusstange mit Knoten
    k.rod(0xc9b26a, (0, 0, 0), (0, 1.0, 0), .03, 5); [k.cyl(0x9aa04e, (0, y, 0), .034, .025, 5) for y in (.25, .5, .75)]; k.ball(0x5f8f3a, (0, 1.0, 0), .05, 0)
# ---------------------------------------------------------------------- s4 Antike (Römer, Spartaner)
def s4_steg(k):                                                         # Pergola: zwei Balken, Querhölzer, Weinlaub und Trauben (Säulen setzt das Spiel an die Enden)
    [k.box(0x8a6240, (.5, -.1, g * .32), (1.0, .1, .08), b=0) for g in (1, -1)]; [k.box(0x9a7048, (x, 0, 0), (.06, .06, .86), b=0) for x in (.25, .75)]
    [k.blob(mix(0x4f7f34, 0x7fae4a, k.R()), (x, .05, z), (.2, .07, .18), 1, .2) for x, z in ((.2, .18), (.55, -.15), (.85, .2), (.4, .25))]; [[k.ball(0x5a2a5a, (x + a, -.14 - b, z), .028, 0) for a, b in ((0, 0), (.03, .03), (-.03, .03), (0, .06))] for x, z in ((.35, .3), (.8, -.32))]
def s4_leine(k):                                                        # Lorbeergirlande mit Bändern in Spielerfarbe
    k.rod(0x5f7f3a, (0, 0, 0), (1, 0, 0), .02, 3); [k.blob(0x4f7a3a, (.06 + i * .11, -.02, 0), (.05, .025, .03), 0, .1) for i in range(9)]; [two_(k, [(x, -.02, .01), (x + .04, -.02, .01), (x + .03, -.2, .02), (x - .01, -.18, .02)], T) for x in (.02, .48, .93)]
def s4_mast(k):                                                         # Säule mit Basis und Kapitell
    k.box(0xe6d9c0, (0, 0, 0), (.16, .06, .16), b=0); k.cyl(0xfff5e2, (0, .06, 0), .055, .86, 8, .85); k.box(0xe6d9c0, (0, .92, 0), (.16, .08, .16), b=0); k.cyl(0xd9b04a, (0, .5, 0), .052, .03, 8)
# ---------------------------------------------------------------------- s5 Samurai
def s5_steg(k):                                                         # Überdachter Gang: dunkle Bohlen, Gitterbrüstung, Ziegeldach mit hellem First
    k.box(0x5a3c27, (.5, -.08, 0), (1.0, .08, .56), b=0); [k.box(mix(0xb58a58, 0x7d5636, k.R(0, .5)), (.125 + i * .25, -.005, 0), (.23, .012, .54), b=0) for i in range(4)]
    for g in (1, -1):
        z = g * .26; k.box(0x5a3c27, (.04, 0, z), (.07, .78, .07), b=0); k.box(0x5a3c27, (.5, .72, z), (1.0, .07, .08), b=0); k.box(0x7d5636, (.5, .3, z), (1.0, .04, .05), b=0)
        [k.box(0x7d5636, (.1 + i * .1, .02, z), (.02, .28, .02), b=0) for i in range(9)]
    gab(k, -.02, 1.02, .78, .4, .2, 0x56616d, 0x6b7783, 2); k.box(0xf2ede0, (.5, .97, 0), (1.04, .04, .07), b=0); [k.box(0xb4b9bb, (.5, .77, g * .4), (1.04, .03, .03), b=0) for g in (1, -1)]
def s5_bohle(k):                                                        # offener Steg: dunkle Bohlen, niedrige Gitterbrüstung mit Handlauf
    k.box(0x5a3c27, (.5, -.08, 0), (1.0, .08, .56), b=0); [k.box(mix(0xb58a58, 0x7d5636, k.R(0, .5)), (.125 + i * .25, -.005, 0), (.23, .012, .54), b=0) for i in range(4)]
    for g in (1, -1):
        z = g * .26; k.box(0x5a3c27, (.04, 0, z), (.07, .42, .07), b=0); k.box(0x5a3c27, (.5, .38, z), (1.0, .05, .08), b=0); k.box(0x7d5636, (.5, .2, z), (1.0, .035, .05), b=0)
        [k.box(0x7d5636, (.1 + i * .1, .02, z), (.02, .18, .02), b=0) for i in range(9)]
def s5_leiter(k):                                                       # steile Holztreppe mit Wangen und flachen Stufen (1 hoch)
    [k.box(0x5a3c27, (0, 0, g * .16), (.08, 1.0, .045), b=0) for g in (1, -1)]; [k.box(0x7d5636, (0, y, 0), (.11, .028, .3), b=0) for y in (.1, .28, .46, .64, .82)]
def s5_leine(k):                                                        # Leine mit Papierlaternen, eine in Spielerfarbe
    k.rod(0x5a3c27, (0, 0, 0), (1, 0, 0), .01, 3)
    for x, c, m in ((.2, 0xfff0c8, 'g'), (.5, T, 't'), (.8, 0xfff0c8, 'g')): k.rod(0x2a2019, (x, 0, 0), (x, -.05, 0), .006, 3); k.cyl(c, (x, -.21, 0), .075, .15, 8, .8, m=m); [k.cyl(0x2a2019, (x, y, 0), r, .015, 8) for y, r in ((-.225, .05), (-.065, .028))]
def s5_mast(k):                                                         # Pfosten auf Steinsockel mit Querholz für die Leine
    k.box(0x9a948a, (0, 0, 0), (.15, .07, .15), b=0); k.box(0x5a3c27, (0, .05, 0), (.08, .95, .08), b=0); k.box(0x5a3c27, (0, .93, 0), (.22, .05, .07), b=0)
def s5_stuetze(k):                                                      # Dunkler Pfosten auf Steinsockel mit Sattelholz unter dem Gang (1 hoch)
    k.box(0x9a948a, (0, 0, 0), (.17, .08, .17), b=0); k.box(0x5a3c27, (0, .06, 0), (.09, .89, .09), b=0); k.box(0x5a3c27, (0, .94, 0), (.3, .06, .11), b=0)
def _ganz(f):
    """Alles behalten, auch was unter y = 0 liegt: Stege, Bögen und Leinen hängen in der Luft, ihre Unterseite muss man sehen"""
    def g(k): k.cull = False; f(k)
    return g
ALL = {n: _ganz(f) for n, f in list(globals().items()) if callable(f) and re.match(r's\d_(steg|bohle|leiter|leine|mast|stuetze)$', n)}
