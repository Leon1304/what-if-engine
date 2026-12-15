# Wohnhaus-Varianten _b und _c der Völker 4 Weitgras, 5 Grünstrom, 6 Jadehöh, 7 Sturmküste (Grundmodelle und Baukasten: tribes.py).
# Gleiche Grundfläche (2 × 2 Zellen, ±1,45) und gleicher Ursprung wie fhome_<volk>_<stufe>.
import re
from tribes import *
# ====================================================================== 4 Weitgras
def schleppe(k, p, ry=0):
    """Schleppgestell aus zwei Stangen mit Bündel"""
    with k.at(p, ry): [k.rod(WOOD, (g * .2, 0, .55), (g * .05, .75, -.5), .025, 4) for g in (1, -1)]; k.rod(WOOD2, (-.17, .2, .3), (.17, .2, .3), .02, 4); k.blob(HIDE, (0, .26, .25), (.2, .1, .22), 1, .1); k.box(T, (0, .3, .25), (.3, .02, .1), b=0, m='t')
def fellhuette(k, p, r, h, ry=0):
    """Niedrige Kuppel aus Fellbahnen über gebogenen Stangen"""
    with k.at(p, ry):
        n = 10; s = TAU / n; S = rsurf([(r, 0), (r * .96, h * .35), (r * .78, h * .7), (r * .42, h * .95), (.05, h)], n); [ringband(k, S, n, j / 4, (j + 1) / 4, mix(HIDE, CRM, k.R(.1, .7)), 'v', 0, jit=.08) for j in range(4)]; ringband(k, S, n, .3, .42); ringband(k, S, n, .42, .45, INK, 'v')
        [k.rod(WOOD, S(i * s + s / 2, 0, .03), S(i * s + s / 2, .98, .03), .022, 4) for i in range(n)]; skin(k, S, [(-.32, 0), (.32, 0), (.26, .4), (-.26, .4)], 0x2a1b12, 'v', .035); skin(k, S, [(-.36, 0), (-.06, 0), (-.1, .44), (-.32, .42)], T, 't', .05); k.mark('smoke', (0, h + .05, 0))
def fhome_4_0_b(k):                                                     # Zwei kleine Zelte hinter einem Windschirm, Feuerstelle, Bogengestell
    yard(k, 2.8, 2.8, STEP, 13); tipi(k, (-.45, 0, -.45), .72, 1.7, .3, 10, 1, 6, 4, False, pen=1, pins=False); tipi(k, (.62, 0, -.15), .62, 1.5, -.4, 10, 2, 5, 3, False, pen=1, pins=False)
    screen(k, (-1.25, .25), (-1.0, 1.15), .72, 2, .12); hearth(k, (.05, 0, .85), .85); bowrack(k, (.95, 0, .85), -.5, 3); k.box(T, (-.45, .04, .75), (.5, .02, .36), (0, -.2, 0), b=0, m='t'); [k.rock(STONE, (x, 0, z), k.R(.06, .09), 7) for x, z in ((1.15, -1.0), (-1.15, -1.1), (1.2, .3))]
def fhome_4_0_c(k):                                                     # Fellkuppel mit Schleppgestell, Fleischgestell und angebundenem Pony
    yard(k, 2.8, 2.8, STEP, 13); fellhuette(k, (-.25, 0, -.3), .95, 1.2, .2); A0.rack(k, (.95, 0, -.75), PI / 2, 'meat', .6); schleppe(k, (.95, 0, .5), -.3); pony(k, (-.85, 0, .9), .9, 0xd8c8a8, .85, True, 0x6a4a34)
    k.rod(WOOD, (-.45, 0, 1.2), (-.45, .55, 1.2), .03, 4); basket(k, (.35, 0, .95), .9, 0xd9a23a); jar(k, (.55, 0, .75), .9, 0xa9683a); hearth(k, (.3, 0, .35), .6)
def fhome_4_1_b(k):                                                     # Großes bemaltes Zelt mit Beizelt, Pfahlreihe, Vorratsgestell
    yard(k, 2.85, 2.85, STEP, 13); tipi(k, (.15, 0, -.35), 1.0, 2.5, -.15, 12, 2, 8, 5, True, pen=2); tipi(k, (-.95, 0, .35), .5, 1.25, .6, 8, 0, 5, 3, False, pen=0, pins=False); cache(k, (-.85, 0, -.95), .3, .7, .6)
    stakes(k, [(.65, 1.3), (1.3, 1.0), (1.35, .3)], .6, .2, .05); blankets(k, (-.2, 1.25), (.55, 1.2), .55, 2); hearth(k, (.3, 0, .9), .7); mast(k, (1.2, 0, -1.15), 1.6, .5, .32, knob=OCK)
def langzelt(k, p, L, w, h, ry=0, n=6):
    """Langzelt: Fellbahnen über einem Firstbalken auf gekreuzten Stangen, bemalter Streifen, Eingang mit Klappe nach +z"""
    with k.at(p, ry):
        for g in (1, -1):
            for i in range(n):
                z0, z1 = -L / 2 + L * i / n, -L / 2 + L * (i + 1) / n; c = mix(CRM, TAN, k.R(0, .7)); k.add([(g * w / 2, 0, z0), (g * w / 2, 0, z1), (0, h, z1), (0, h, z0)], [(0, 1, 2, 3) if g < 0 else (3, 2, 1, 0)], c, jit=.04)
                k.add([(g * w * .33, h * .34, z0 + .01), (g * w * .33, h * .34, z1 - .01), (g * w * .24, h * .52, z1 - .01), (g * w * .24, h * .52, z0 + .01)], [(0, 1, 2, 3) if g < 0 else (3, 2, 1, 0)], T if i % 2 else RUST, 't' if i % 2 else 'v', jit=0)
            [k.rod(mix(WOOD, BARK, k.R()), (g * w * .55, 0, z), (-g * .1, h + .28, z), .03, 5) for z in (-L / 2 - .04, L / 2 + .04)]
        k.rod(WOOD2, (0, h + .03, -L / 2 - .2), (0, h + .03, L / 2 + .2), .035, 5); k.gablewall(mix(CRM, TAN, .5), (0, 0, -L / 2), w * .98, h, .04)
        k.add([(-w / 2, 0, L / 2), (w / 2, 0, L / 2), (0, h, L / 2)], [(0, 1, 2)], mix(CRM, TAN, .4)); k.add([(-w * .18, 0, L / 2 + .01), (w * .18, 0, L / 2 + .01), (0, h * .55, L / 2 + .01)], [(0, 1, 2)], 0x2a1b12)
        sheet2(k, [(-w * .2, 0, L / 2 + .03), (0, h * .58, L / 2 + .03), (-w * .1, h * .3, L / 2 + .18), (-w * .45, .02, L / 2 + .16)], T); [k.rod(BONE, (g * .1, h * .7, L / 2 + .02), (g * .16, h * .82, L / 2 + .02), .012, 3) for g in (1, -1)]; k.mark('smoke', (0, h + .1, -L * .2))
def fhome_4_1_c(k):                                                     # Langzelt aus Fellbahnen quer im Hof, Bogengestell, Pferd, Vorratsgestell
    yard(k, 2.85, 2.85, STEP, 13); langzelt(k, (-.3, 0, -.35), 1.9, 1.45, 1.35, 0, 6); bowrack(k, (.95, 0, .75), -.4, 3); pony(k, (.85, 0, -.2), -1.4, 0x9a6238, .8); jar(k, (-1.05, 0, 1.0), 1.0, 0xa9683a); basket(k, (-.75, 0, 1.1), .95, 0xc06a3a)
    cache(k, (1.0, 0, -1.0), .2, .6, .55); hearth(k, (.15, 0, 1.0), .7); mast(k, (-1.2, 0, -1.25), 1.5, .5, .32, knob=OCK)
def fhome_4_2_b(k):                                                     # Erdhaus mit zwei angebauten Zelten und Koppel mit zwei Pferden
    yard(k, 2.9, 2.9, STEP, 13); lodge(k, (-.35, 0, -.45), .95, 1.05, .15, 12, .38, True, 8, ((.6, 1.4), (-1.4, -.6)), .46, .64, None, True, 1); tipi(k, (.85, 0, -.75), .55, 1.6, -.4, 10, 1, 6, 3, False, pen=1, pins=False)
    tipi(k, (-1.0, 0, .55), .42, 1.2, .7, 8, 2, 5, 3, False, pen=0, pins=False); pen(k, [(.25, 1.35), (1.35, 1.35), (1.35, .2), (.55, .2)], BARK, .38); pony(k, (.75, 0, .85), .4, 0xa86a3c, .8); pony(k, (1.05, 0, .55), -.9, 0x5a4030, .75, True, 0xe8e0d0); fanp = mast(k, (-1.2, 0, -1.2), 1.7, .5, .32, knob=OCK)
def fhome_4_2_c(k):                                                     # Häuptlingszelt mit Sonnenmuster, Ring aus Windschirmen, Bannerstangen
    yard(k, 2.9, 2.9, STEP, 13); tipi(k, (0, 0, -.35), 1.12, 2.75, 0, 14, 1, 9, 5, True, pen=3); R = 1.2; Q = [(math.sin(a) * R, -.35 + math.cos(a) * R) for a in (PI * .35, PI * .65, PI * .95, PI * 1.05, PI * 1.35, PI * 1.65)]
    screen(k, Q[1], Q[0], .7, 2, .1); screen(k, Q[5], Q[4], .7, 2, .1); [hangp(k, (g * 1.15, 1.35, 1.0), .26, .6, 0, 4, OCK, 2) for g in (1, -1)]; [k.rod(WOOD, (g * 1.15, 0, 1.0), (g * 1.15, 1.42, 1.0), .03, 5) for g in (1, -1)]; hearth(k, (0, 0, 1.0), .75); bowrack(k, (.7, 0, .8), -.3, 3); pony(k, (-.8, 0, .9), .5, 0x9a6238, .8)
# ====================================================================== 5 Grünstrom
def rundpfahl(k, p, r=.75, st=.5, wh=.5, rh=1.1, ry=0, rows=4):
    """Runde Pfahlhütte: Bohlenplattform, Bambuswand, rundes Palmdach"""
    with k.at(p, ry):
        deck(k, (0, 0, .1), r * 2 + .3, r * 2 + .5, st, TEAKW, True, 3, 3); rev(k, [(r * .92, st), (r * .92, st + wh)], BAM, 14, BAM2); k.box(0x241a10, (0, st, r * .9), (.34, wh * .85, .05), b=0); sheet2(k, [(-.17, st + wh * .85, r * .93), (.03, st + wh * .85, r * .93), (-.05, st + .05, r * .98), (-.17, st + .04, r * .95)], T)
        S = palmroof(k, [(r + .25, st + wh - .1), (r * .55, st + wh + rh * .5), (.05, st + wh + rh)], 0, rows, .3, 0, 8); [flowercloth(k, S, u, .5, .12, .95, .12, 2) for u in (1.5, 6.5, 11.5)]; ladder(k, (0, 0, r + .55), (0, st + .04, r + .32), .26)
def fhome_5_0_b(k):                                                     # Runde Pfahlhütte mit Einbaum, Bananenstaude und Kräutern
    yard(k, 2.8, 2.8, JUNG, 13); rundpfahl(k, (-.2, 0, -.4), .68, .45, .48, 1.0); canoe(k, (.7, .02, .75), .62, -.5); banana(k, (-.95, 0, .85), .6); pots(k, (.95, 0, -.85), 2, 1.0); herb(k, (-.25, .02, 1.15), .22, 0x4f8f3a, BLOOM[1]); herb(k, (.35, .02, 1.2), .2, 0x5f9a3e, BLOOM[3])
def fhome_5_0_c(k):                                                     # Offenes Schattendach auf Pfosten, zwei Hängematten, Papageienstange
    yard(k, 2.8, 2.8, JUNG, 13); w, d = 1.9, 1.35; [k.rod(mix(BARK, TEAKW, k.R()), (x, 0, z - .35), (x, 1.05, z - .35), .05, 5) for x in (-w / 2 + .1, 0, w / 2 - .1) for z in (-d / 2 + .1, d / 2 - .1)]; k.box(TEAKW, (0, 0, -.35), (w, .08, d), b=0)
    S = palmroof(k, [(d / 2 + .3, 1.0), (d * .3, 1.45), (.05, 1.85)], (w - d) / 2 + .1, 5, .32, 3, 6, p=(0, 0, -.35)); [flowercloth(k, S, u, .6, .14, .95, .12, 2) for u in (1.5, 4.5)]
    hammock(k, (-.85, .62, -.8), (-.1, .62, .05), .36, .16, 5); hammock(k, (.85, .62, -.8), (.1, .62, .05), .36, .16, 5); perch(k, (1.1, 0, .85), 1.0); parrot(k, (1.1, 1.02, .85), .4); pots(k, (-1.0, 0, .9), 3, 1.0); hearth(k, (.1, 0, .85), .7)
def fhome_5_1_b(k):                                                     # Langes Pfahlhaus quer zur Gasse, Steg zum Seerosenteich
    yard(k, 2.85, 2.85, JUNG, 13); stilthut(k, (-.55, 0, -.1), 1.85, .95, .48, .6, 1.2, PI / 2, .25, 5, True, True, False, .38); deck(k, (.35, 0, -.1), .75, .5, .46, TEAKW, True, 2, 2); ladder(k, (.95, 0, -.1), (.72, .48, -.1), .26)
    pond(k, (.75, 0, .9), .5, .38, 3); banana(k, (1.0, 0, -.95), .62); garland(k, (-.95, 1.05, .85), (-.15, 1.05, .85), .12, 4); pots(k, (.2, 0, 1.2), 2, 1.0); herb(k, (-1.15, .02, 1.15), .2, 0x4f8f3a, BLOOM[0])
def fhome_5_1_c(k):                                                     # Zwei Pfahlhütten, verbunden über einen Bambussteg
    yard(k, 2.85, 2.85, JUNG, 13); stilthut(k, (-.62, 0, -.5), 1.1, .9, .55, .55, 1.05, 0, .22, 4, False, True, True, .32); stilthut(k, (.72, 0, -.15), .95, .85, .55, .5, .95, -.25, .22, 4, False, False, True, .32)
    k.box(BAM2, (.05, .52, -.32), (.7, .04, .34), (0, .25, 0), b=0); [k.rod(BAM, (.05 + x, .55, -.32 + g * .16), (.05 + x, .82, -.32 + g * .16), .018, 4) for x in (-.3, .3) for g in (1, -1)]; [k.rod(ROPE, (-.25, .8, -.32 + g * .16), (.35, .8, -.32 + g * .16), .01, 3) for g in (1, -1)]
    garland(k, (-.25, .95, -.3), (.35, .95, -.3), .1, 4); canoe(k, (-.6, .02, 1.0), .68, .3); banana(k, (.95, 0, .95), .6); pots(k, (.3, 0, 1.1), 2, 1.0)
def fhome_5_2_b(k):                                                     # Hohes Pfahlhaus mit doppeltem Palmdach, Blütengirlanden, Einbaum
    yard(k, 2.9, 2.9, JUNG, 13); deck(k, (0, 0, -.25), 2.2, 1.7, .62, TEAKW, True, 4, 3); cane(k, (0, .62, -.35), 1.55, .62, 1.1); k.box(T, (0, .62 + .5, -.35), (1.6, .1, 1.15), b=0, m='t'); k.box(0x241a10, (0, .62, .21), (.4, .55, .05), b=0)
    S = palmroof(k, [(.85, 1.15), (.65, 1.45), (.4, 1.72)], .3, 4, .3, 3, 6, False, p=(0, 0, -.35)); cane(k, (0, 1.6, -.35), .8, .35, .55); U = palmroof(k, [(.5, 1.85), (.28, 2.2), (.04, 2.65)], .15, 4, .28, 3, 6, p=(0, 0, -.35)); [flowercloth(k, U, u, .5, .1, .9, .1, 2) for u in (1.5, 6.5)]
    [k.box(GLOW, (x, 1.72, -.06), (.16, .14, .03), b=0, m='g') for x in (-.2, .2)]; ladder(k, (.55, 0, .95), (.55, .64, .6), .28); garland(k, (-.95, 1.08, .6), (.95, 1.08, .6), .16, 6); canoe(k, (-.55, .02, 1.05), .68, .2); pond(k, (.95, 0, 1.0), .32, .3, 2); herb(k, (-1.2, .02, -1.1), .24, 0x4f8f3a, BLOOM[2])
def fhome_5_2_c(k):                                                     # Baumhaus: runde Hütte hoch auf vier Stämmen um einen Baum, Leiter, Blumengarten
    yard(k, 2.9, 2.9, JUNG, 13); X, Z = -.25, -.35; k.tube(0x6a5034, [(X, 0, Z), (X + .05, 1.2, Z), (X, 1.75, Z)], [.16, .12, .1], 7); palm(k, (X - .2, 1.7, Z - .04), .95)
    [k.rod(mix(BARK, TEAKW, k.R()), (X + g * .62, 0, Z + q * .55), (X + g * .55, 1.12, Z + q * .5), .055, 5) for g in (1, -1) for q in (1, -1)]; deck(k, (X, .0, Z), 1.65, 1.5, 1.12, TEAKW, False, 2, 2, False); rev(k, [(.62, 1.12), (.62, 1.6)], BAM, 14, BAM2); k.box(0x241a10, (X, 1.12, Z + .6), (.32, .4, .05), b=0)
    S = palmroof(k, [(.88, 1.52), (.48, 1.9), (.16, 2.15)], 0, 3, .3, 0, 8, False, p=(X, 0, Z)); [flowercloth(k, S, u, .5, .15, .9, .1, 2) for u in (1, 6, 11)]; ladder(k, (X + .3, 0, .85), (X + .3, 1.14, .38), .28); hammock(k, (.65, .55, .25), (1.2, .55, -.5), .3, .14, 4)
    [bloom(k, (x, .2, z), .12, c) for x, z, c in ((.6, 1.0, 0xe84a5f), (.9, .75, 0xf6b22c), (1.15, 1.05, 0xd65aa8), (-1.1, .95, 0xf7f0e0))]; [herb(k, (x, .02, z), .18, 0x4f8f3a) for x, z in ((.75, 1.15), (1.05, .9), (-1.0, 1.1))]; pots(k, (-1.1, 0, .2), 2, 1.0)
# ====================================================================== 6 Jadehöh
def kegelgras(k, p, r, h, n=10):
    """Kegeldach aus Grasbüscheln (Ichu) mit Kappe"""
    S = palmroof(k, [(r, 0), (r * .55, h * .55), (.05, h)], 0, 4, .24, 0, n, False, ICHU, ICHU2, ICHU3, p)
    k.cyl(JOC, (p[0], p[1] + h * .9, p[2]), r * .12, h * .14, 6); return S
def fhome_6_0_b(k):                                                     # Rundhaus aus Feldstein mit Kegelgrasdach, Lama, Vorratskrüge
    yard(k, 2.8, 2.8, 0xa59b6e, 13); ptier(k, (-.2, 0, -.3), .9, .82, .04, 10, JS, JS2, 3, .38, False); kegelgras(k, (-.2, .78, -.3), 1.15, 1.25); k.box(0x1f1a18, (-.2, 0, .55), (.38, .6, .06), b=0); k.box(T, (-.2, .55, .57), (.48, .08, .04), b=0, m='t')
    llama(k, (.95, 0, .55), -.6, 0xf0e6d2, .8); pots(k, (-1.0, 0, .9), 2, 1.1); terrbed(k, (.35, 0, 1.1), .7, .3, 'maize'); k.box(JS2, (-.2, 0, .82), (.5, .1, .2), b=0)
def fhome_6_0_c(k):                                                     # Grashaus quer zur Gasse auf Stufe, Quellrinne, Maisbeet
    yard(k, 2.8, 2.8, 0xa59b6e, 13); tier(k, (.1, 0, -.15), 1.75, 2.3, .2, .03, JS, JS2, 1, .4); grasshouse(k, (.1, .2, -.25), 1.15, 1.6, .7, 1.2, PI / 2, .18, 5, True, 1, .22); spring(k, (-.95, 0, -.4), [(.6, .3), (1.2, .1)], .22, .28)
    terrbed(k, (-.95, 0, .75), .55, .9, 'maize', 0, 4); pots(k, (.85, 0, 1.15), 2, 1.0); k.box(JS2, (.75, 0, .2), (.24, .12, .5), b=0); fanpole(k, (1.15, 0, -1.1), 1.4, .3, 0, 5)
def fhome_6_1_b(k):                                                     # Zwei Grashäuser im Winkel auf gemeinsamer Terrasse, Treppe und Fries
    yard(k, 2.85, 2.85, 0xa59b6e, 13); tier(k, (0, 0, -.2), 2.6, 2.3, .34, .05, JS, JS2, 2, .4); grasshouse(k, (-.35, .34, -.55), 1.6, 1.05, .7, 1.1, 0, .16, 5, True, 1, .22); grasshouse(k, (.78, .34, .2), .85, 1.0, .62, .9, PI / 2, .15, 4, True, 1, .2)
    stair(k, 1.2, .02, .36, .32, .55, 3, .55, JS2, .1, x=-.35); frieze(k, ((-.95, .04, .96), (-.65, .04, .96), (-.65, .3, .93), (-.95, .3, .93)), 2, JADE, JOC, JRED); terrbed(k, (-.6, .34, .55), .65, .3, 'mix', 0, 3); llama(k, (1.05, 0, 1.15), -1.2, 0xc9a27a, .72); pots(k, (-1.15, 0, 1.2), 2, .9)
def fhome_6_1_c(k):                                                     # Grashaus auf hoher Terrasse mit Fries, Lamapferch und kleinem Schrein
    yard(k, 2.85, 2.85, 0xa59b6e, 13); tier(k, (-.25, 0, -.4), 2.05, 1.8, .55, .06, JS, JS2, 2, .42); grasshouse(k, (-.25, .55, -.5), 1.45, 1.0, .65, 1.05, 0, .16, 5, True, 1, .2); stair(k, .5, .02, .36, .27, .5, 2, .5, JS2, .1, x=-.25)
    frieze(k, ((-1.2, .1, .5), (.7, .1, .5), (.69, .45, .475), (-1.19, .45, .475)), 6, JRED, JOC, JADE); shrine(k, (.95, 0, -.95), .5, .45, .55, 1, .4, False, True, -.3, .12); pen(k, [(.4, 1.35), (1.35, 1.35), (1.35, .45)], BARK, .36); llama(k, (.9, 0, .95), .3, 0xf0e6d2, .7); llama(k, (1.1, 0, .6), -.4, 0x8a6a4a, .65)
def fhome_6_2_b(k):                                                     # Stufenhaus mit Schrein auf dem Dach, Goldscheibe, Fächerstandarte
    yard(k, 2.9, 2.9, 0xb3a87e, 13); tier(k, (0, 0, -.3), 2.4, 2.1, .7, .07, JS, JS2, 3, .44); tier(k, (0, .7, -.45), 1.7, 1.5, .55, .06, JS, JS2, 2, .42); shrine(k, (0, 1.25, -.55), .95, .8, .7, 1, .6, True, True, 0, .2)
    stair(k, .75, .02, .32, .23, .55, 3, .55, JS2, .1); [frieze(k, ((s * .7 - .3, .1, .79), (s * .7 + .3, .1, .79), (s * .7 + .3, .5, .76), (s * .7 - .3, .5, .76)), 3, JADE, JOC, JRED) for s in (1, -1)]; jdisc(k, (0, .95, .3), .2)
    fanpole(k, (-1.15, 0, .9), 1.7, .38); terrbed(k, (.95, 0, 1.15), .65, .32, 'mix', 0, 3); pool(k, (-.35, 0, 1.15), .4, .25); brazier(k, (1.15, 0, .55), .7); llama(k, (-1.1, 0, -1.15), .6, 0xf0e6d2, .62)
def fhome_6_2_c(k):                                                     # Hofanlage: drei Grashäuser um einen Terrassenhof mit Becken
    yard(k, 2.9, 2.9, 0xb3a87e, 13); tier(k, (0, 0, -.1), 2.7, 2.6, .3, .05, JS, JS2, 2, .4); grasshouse(k, (0, .3, -.85), 2.0, .85, .7, .95, 0, .15, 5, True, 2, .2); [grasshouse(k, (g * .92, .3, .15), .85, .8, .6, .85, PI / 2, .15, 4, True, 1, .2) for g in (1, -1)]
    pool(k, (0, .3, .15), .55, .45); frieze(k, ((-.4, .03, 1.21), (.4, .03, 1.21), (.4, .27, 1.185), (-.4, .27, 1.185)), 4, JRED, JOC, JADE); jdisc(k, (0, 1.55, -.4), .16); brazier(k, (-.55, .3, .85), .6); brazier(k, (.55, .3, .85), .6); fanpole(k, (1.1, 0, 1.15), 1.5, .3, 0, 5)
# ====================================================================== 7 Sturmküste
def ausguck7(k, p, w=.62, h=2.1):
    """Schlanker Backsteinturm mit Laterne und Spitzdach"""
    with k.at(p): bricks(k, (0, 0, 0), w, h, w, BRK, 16, True); k.box(QST2, (0, h, 0), (w + .12, .08, w + .12), b=0); [k.rod(TAR, (g * w * .4, h + .08, q * w * .4), (g * w * .4, h + .45, q * w * .4), .025, 4) for g in (1, -1) for q in (1, -1)]; k.box(GLOW, (0, h + .1, 0), (w * .5, .3, w * .5), b=0, m='g'); k.cone(SLT, (0, h + .45, 0), w * .62, .45, 4, ph=PI / 4); k.mark('fire', (0, h + .25, 0))
def fhome_7_0_b(k):                                                     # Backsteinkate mit Giebel zur Gasse, Netzgestell, Ruderboot
    yard(k, 2.8, 2.8, 0xa59878, 13); w, d = 1.3, 1.7
    with k.at((.2, 0, -.3)): bricks(k, (0, 0, 0), w, .8, d, BRK, 18, True); shingles(k, (0, .8, 0), d, w, .95, .16, 5, .26, 0x8a7a62, 0xa8987a, .05, .4, PI / 2, None, TMB, TMB); sgable(k, (0, .8, d / 2 - .1), w, .9, 3, .18, BRK, 0, True); tdoor(k, (0, .06, d / 2 + .01), .4, .6, 0, False, 0x3f6f78); [win7(k, (w / 2 + .02, .38, q), .22, .26, PI / 2, False, False) for q in (-.4, .35)]; flue(k, (-.3, 1.3, -.5), .6, .2)
    boat(k, (-.85, .02, .75), .62, .24, .2, .4, 0x6f90a0, 8, .5); hangp(k, (.62, .78, .57), .2, .4, 0, 7, GOLD, 2); netrack(k, (-.95, 0, -.55), PI / 2, .7, .6); seabarrel(k, (1.15, 0, .9), 1.0); coil(k, (.6, 0, 1.15), .14); anchor(k, (-1.2, .02, .2), .5, .3)
def fhome_7_0_c(k):                                                     # Kielhaus: kieloben gelegter Bootsrumpf als Dach, Bretterwand vorn, Fässer
    yard(k, 2.8, 2.8, 0xa59878, 13); k.box(QST, (0, 0, -.2), (1.5, .14, 1.95), b=0); hullhouse(k, (0, .12, .65), .72, 1.75, 1.05, 0, 0x6f5236, 6, 8, .3); tdoor(k, (0, .14, .7), .42, .62, 0, False, 0x3f6f78); win7(k, (0, .95, .68), .2, .22, 0, False, False)
    flue(k, (.35, .9, -.75), .55, .18); netrack(k, (-1.05, 0, .55), PI / 2, .65, .6); seabarrel(k, (1.0, 0, .9), 1.0); seabarrel(k, (1.18, 0, .6), .9); anchor(k, (1.15, .02, -.4), .5, .5); coil(k, (-.6, 0, 1.15), .14); chest7(k, (.55, 0, 1.15), .24, .2)
def fhome_7_1_b(k):                                                     # Schmales Speicherhaus: Backstein unten, Fachwerk oben, Kranbalken im Giebel zur Gasse
    yard(k, 2.85, 2.85, 0xa39a82, 13); w, d = 1.25, 1.85
    with k.at((.25, 0, -.35)): bricks(k, (0, 0, 0), w - .1, .8, d - .1, BRK2, 18, True); fach(k, (0, .8, 0), w, .7, d, 3, br=True, sides=(0, 1, 3)); slateroof(k, (0, 1.5, 0), d, w, 1.2, .12, PI / 2, 5, .3); gabf(k, (0, 1.5, d / 2 - .04), w, 1.15); craneg(k, (0, 2.35, d / 2), 0, .55, 'sack', .7)
    with k.at((.25, 0, -.35)): tdoor(k, (0, .04, d / 2 - .05), .44, .64, 0, True, 0x3f6f78); [win7(k, (g * .35, 1.02, d / 2 + .03), .2, .28, 0, False, False) for g in (1, -1)]; [win7(k, (w / 2 + .02, y, q), .2, .26, PI / 2, False, False) for y in (.35, 1.02) for q in (-.45, .4)]; awn(k, (-.65, .85, d / 2 - .4), .7, .38, .15, 4, T, 0xf0e6cc, PI / 2)
    seabarrel(k, (-.9, 0, .85), 1.0); chest7(k, (-.85, 0, .4), .26, .3); coil(k, (.95, 0, 1.15), .15); [k.box(mix(WOOD2, WOOD, k.R()), (-1.0, i * .18, -.6), (.36, .17, .36), (0, k.R(-.2, .2), 0), b=.02) for i in range(2)]
def fhome_7_1_c(k):                                                     # Backsteinhaus mit Ausguckturm und Laterne, Schuppen mit Pultdach
    yard(k, 2.85, 2.85, 0xa39a82, 13); w, d = 1.65, 1.2
    with k.at((-.25, 0, -.5)): bricks(k, (0, 0, 0), w, 1.05, d, BRK, 22, True); slateroof(k, (0, 1.05, 0), w, d, .85, .14, 0, 5, .3, TILE7, TILE8); [gabf(k, (g * (w / 2 - .04), 1.05, 0), d, .82, PLS, g * PI / 2, .08, False, False) for g in (1, -1)]; tdoor(k, (-.3, .04, d / 2 + .01), .42, .62, 0, False, 0x3f6f78); [win7(k, (x, .45, d / 2 + .02), .24, .3, 0, True, False) for x in (.3, -.7)]; flue(k, (-.5, 1.5, -.25), .6, .22)
    ausguck7(k, (.95, 0, -.85), .58, 2.2); k.box(TMB, (.9, 0, .45), (.6, .65, .6), b=0); shingles(k, (.9, .65, .45), .6, .6, .25, .1, 2, .24, 0x8a7a62, 0xa8987a, .04, .3); awn(k, (-.25, .9, .1), 1.0, .4, .16, 5, T, 0xf0e6cc); seabarrel(k, (-1.05, 0, .85), 1.0); anchor(k, (.4, .02, 1.1), .5, .2); coil(k, (-.55, 0, 1.15), .15)
def fhome_7_2_b(k):                                                     # Doppelgiebelhaus: zwei Treppengiebel nebeneinander zur Gasse, Laterne, Kanonenkugeln
    yard(k, 2.9, 2.9, 0x9c958a, 13)
    for g in (1, -1):
        with k.at((g * .55, 0, -.35)): bricks(k, (0, 0, 0), 1.08, 1.55, 1.75, BRK if g > 0 else BRK3, 22, True, (0, 1, 3) if g > 0 else (0, 3, 1)); slateroof(k, (0, 1.55, -.05), 1.6, 1.08, 1.05, .04, PI / 2, 5, .3); sgable(k, (0, 1.55, .78), 1.12, 1.25, 3, .2, BRK if g > 0 else BRK3, 0, g > 0); [win7(k, (x, 1.05, .89), .22, .3, 0, True, False) for x in (-.25, .25)]
    tdoor(k, (.55, .04, .5), .42, .62, 0, True, 0x3f6f78); tdoor(k, (-.55, .04, .5), .42, .62, 0, False, 0x6f3f2f); [win7(k, (x, .4, .5), .22, .32, 0, True, False) for x in (-.15, .15)]; awn(k, (-.55, .92, .52), .85, .4, .14, 4, T, 0xf0e6cc); [hangp(k, (g * 1.08, 1.55, .5), .2, .5, 0, 7, GOLD, 2) for g in (1, -1)]
    k.rod(TAR, (1.15, 0, 1.0), (1.15, 1.05, 1.0), .028, 5); lantern(k, (1.15, 1.05, 1.0), 1.5); shot(k, (-.95, 0, 1.12), 2, .08); chest7(k, (.45, 0, 1.15), .26, .2); seabarrel(k, (-.4, 0, 1.1), .9)
def fhome_7_2_c(k):                                                     # Lotsenhaus: runder Leuchtturm an der Ecke, Fachwerkflügel, Wimpelleine
    yard(k, 2.9, 2.9, 0x9c958a, 13); w, d = 1.75, 1.3
    with k.at((.3, 0, -.45)): bricks(k, (0, 0, 0), w - .1, .85, d - .1, BRK, 20, True); fach(k, (0, .85, 0), w, .72, d, 4, br=True); slateroof(k, (0, 1.57, 0), w, d, .95, .14, 0, 5, .3); [gabf(k, (g * (w / 2 - .04), 1.57, 0), d, .92, PLS, g * PI / 2, .08, True, True) for g in (1, -1)]; tdoor(k, (.2, .04, d / 2 - .04), .42, .62, 0, True, 0x3f6f78); [win7(k, (x, 1.05, d / 2 + .03), .22, .28, 0, False, False) for x in (-.5, .2, .65)]; win7(k, (-.45, .35, d / 2 - .03), .24, .3, 0, True, False)
    lightcol(k, (-.95, 0, -.7), .42, 2.4, 4, 10, .3, 0xf2ece0, .6); [k.rod(TAR, (x, 0, 1.15), (x, 1.2, 1.15), .025, 4) for x in (-1.1, 1.15)]; [k.add([(x, 1.15, 1.15), (x + .12, 1.15, 1.15), (x + .06, .98, 1.16)], [(0, 1, 2), (2, 1, 0)], T if i % 2 else 0xf0e6cc, 't' if i % 2 else 'v') for i, x in enumerate([-1.0 + i * .24 for i in range(9)])]; k.rod(ROPE, (-1.1, 1.16, 1.15), (1.15, 1.16, 1.15), .008, 3)
    seabarrel(k, (1.15, 0, .55), 1.0); anchor(k, (-.4, .02, 1.0), .5, .3); coil(k, (.5, 0, .95), .14)
ALL = {n: f for n, f in list(globals().items()) if callable(f) and re.match(r'fhome_[4-7]_\d_[bc]$', n)}
