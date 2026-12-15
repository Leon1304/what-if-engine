# Wohnhaus-Varianten _b und _c der Völker 11 Karthager und 13 Zulu (Grundmodelle und Baukasten: south.py).
# Gleiche Grundfläche (2 × 2 Zellen, ±1,45) und gleicher Ursprung wie fhome_<volk>_<stufe>.
import re
from south import *
# ====================================================================== 11 Karthager
def fhome_11_0_b(k):                                                    # Säulenhäuschen: kleiner Kalksteinbau mit Vorhalle auf zwei Säulen, Amphorengestell, Palme
    yard(k, 2.8, 2.8, GND[11], 13); hausk(k, (-.25, 0, -.65), 1.5, 1.1, .95, 0, 0, 1, 0, None, 2); halle(k, (-.25, 0, -.1), 1.2, .55, .85, 2, 0, True, .065, True)
    ampr(k, (.85, 0, -.6), 3, PI / 2, .9); dpalm(k, (.95, 0, .75), .65); stash(k, 11, (-.95, 0, .9), 2); top(k, T, -.6, .7, .1, 1.15, .06); top(k, KG, -.6, .78, .1, .84, .064); rund(k, (.35, 0, .95), .2, .14, 8)
def fhome_11_0_c(k):                                                    # Zwei Würfel um einen gepflasterten Hof mit Zisterne, Segel dazwischen, Treppe aufs Dach
    yard(k, 2.8, 2.8, GND[11], 13); hausk(k, (-.55, 0, -.75), 1.6, .9, .95, 0, 0, 1, 0, None, 2); hausk(k, (.85, 0, .05), .85, 1.1, .8, 0, -PI / 2, 1, 0, None, 0); hofk(k, -.2, .35, 1.5, 1.1, .45)
    stiege(k, -.25, 0, .5, .95, .36, 5, -1.15, .5, False); rund(k, (-.25, 0, .45), .22, .16, 8); segelk(k, (-.1, 0, .25), .8, .7, 1.05, 3, 0, .1); dpalm(k, (.95, 0, .95), .55); ampr(k, (-.75, 0, 1.15), 2, 0, .85)
def fhome_11_1_b(k):                                                    # Zweigeschossiges Haus mit Außentreppe, Dachgemach und Sonnensegel, Ölbaum
    yard(k, 2.85, 2.85, GND[11], 13); h = hausk(k, (.15, 0, -.55), 1.9, 1.3, 1.6, 0, 0, 1, 0, (.45, .9, .8, .7), 4); [fenk(k, (.15 + x, 1.08, .13), 0, .17, .24, x > 0) for x in (-.55, 0, .55)]; mos(k, -.8, 1.1, .82, .94, .135, 8)
    with k.at((-1.05, 0, -.3)): blk(k, KL3, (0, 0, 0), (.42, 1.6, .7)); [blk(k, KL2, (0, .16 * i, .35 - i * .07), (.42, .16, .14)) for i in range(10)]
    segelk(k, (-.3, 1.65, -.55), .85, 1.0, .5, 3); olive(k, (.95, 0, .85), .85); stash(k, 11, (-.6, 0, .85), 3); bug(k, (.15, 1.25, .2), .35); mast(k, (1.05, 1.6, -1.1), .8, .5, .32)
def fhome_11_1_c(k):                                                    # Haus mit Wehrturm: Kalksteinhaus und schlanker Zinnenturm, Palmen, Mosaikplatz
    yard(k, 2.85, 2.85, GND[11], 13); hausk(k, (-.4, 0, -.45), 1.65, 1.4, 1.05, 0, 0, 1, 1, None, 2)
    with k.at((.85, 0, -.85)): mauer(k, .7, .7, 2.2, band=(.3, .06), n=1, st=.45); dachk(k, .7, .7, 2.2, 1, .3, .5); [fenk(k, (0, y, .355), 0, .14, .24, y > 1) for y in (.7, 1.5)]
    mast(k, (.85, 2.35, -.85), .7, .5, .32); [dpalm(k, (x, 0, z), s) for x, z, s in ((.95, .5, .7), (-1.0, .85, .62))]; top(k, KL2, -.8, .5, .2, 1.1, .055); mos(k, -.8, .2, .06, .062, 1.1, 5); ampr(k, (.55, 0, .95), 3, 0, .85)
def fhome_11_2_b(k):                                                    # Säulenhaus: zwei Geschosse, Säulenhalle mit Dachterrasse, Wasserbecken, Palmen
    yard(k, 2.9, 2.9, GND[11], 13); hausk(k, (0, 0, -.75), 2.5, 1.2, 1.9, 0, 0, 1, 0, (-.6, 1.0, .9, .65), 4); [fenk(k, (x, 1.3, -.12), 0, .17, .26, x < 0) for x in (-.8, -.25, .25, .8)]
    halle(k, (0, 0, -.15), 2.2, .7, 1.05, 4, 0, True, .07, True); [k.box(KL2, (x, 1.4, .5), (.08, .32, .08), b=0) for x in (-1.05, -.35, .35, 1.05)]; k.box(KL2, (0, 1.7, .5), (2.2, .06, .08), b=0); segelk(k, (.55, 1.95, -.6), .9, .8, .5, 3)
    rund(k, (0, 0, 1.0), .3, .16, 10); [dpalm(k, (x, 0, .95), .6) for x in (-.95, .95)]; ampr(k, (-.55, 0, 1.15), 2, 0, .8); bug(k, (0, 1.4, .58), .4)
def fhome_11_2_c(k):                                                    # Terrassenhaus der Byrsa: drei Stufen zum Hang, jede mit Dachgarten oder Segel
    yard(k, 2.9, 2.9, GND[11], 13)
    with k.at((0, 0, -.85)): mauer(k, 2.4, .9, 2.3, band=(.3, .07), n=1, st=.45); dachk(k, 2.4, .9, 2.3, 1, .5, .6); [fenk(k, (x, 1.7, .455), 0, .17, .26, x > 0) for x in (-.7, 0, .7)]; segelk(k, (0, 2.35, 0), 1.3, .7, .5, 5)
    with k.at((-.3, 0, .0)): mauer(k, 1.8, .8, 1.5, band=(.3, .07), n=1); dachk(k, 1.8, .8, 1.5, 0, .5, .6); tork(k, (-.3, 0, .405), .4, .68); [fenk(k, (x, .55, .405), 0, .17, .26, x > 0) for x in (.25, .65)]; olive(k, (.55, 1.52, -.05), .6)
    with k.at((.85, 0, .7)): mauer(k, .9, .6, .75, band=(.25, .06), n=1); dachk(k, .9, .6, .75, 0, .4, .5); tork(k, (0, 0, .305), .34, .56, 0, False, False)
    stiege(k, .95, 0, .26, .3, .5, 2, -.3, .5, True); dpalm(k, (-.95, 0, .95), .6); ampr(k, (.05, 0, 1.15), 3, 0, .85); [dpalm(k, (x, 1.52, -.05), .4) for x in (-.85,)]
# ====================================================================== 13 Zulu
def fhome_13_0_b(k):                                                    # Zwei kleine Bienenkorbhütten, Speicher auf Stelzen, Flechtzaun
    yard(k, 2.8, 2.8, GND[13], 13); huet(k, (-.45, 0, -.5), .72, 1.15, .3, 10, 4, 1, True, True); huet(k, (.6, 0, -.2), .55, .9, -.4, 10, 3, 1, True, False); stelz(k, (.85, 0, -1.05), .28, .42, .42, 8)
    zaun(k, kreis(0, -.2, 1.32, 1.7, TAU - 1.7, 7), .4, .2, .042); flam(k, 13, (.1, 0, .65), .85); pot13(k, (-.7, 0, .8), 1.1); kob(k, (.75, 0, .75), 1.0, 0xe8c060); aloe(k, (-1.1, 0, .1), .6, n=6)
def fhome_13_0_c(k):                                                    # Hütte mit Windschirm aus Pfählen, kleiner Viehkraal mit einem Rind
    yard(k, 2.8, 2.8, GND[13], 13); huet(k, (-.45, 0, -.45), .85, 1.35, .2, 12, 4, 1, True, True); zaun(k, kreis(-.45, -.45, 1.0, PI * .6, PI * 1.45, 5), .7, .14, .045)
    zaun(k, kreis(.75, .65, .55, 0, TAU, 9), .42, .2, .04, True, True); rind(k, (.75, 0, .62), .8, 0xf1e8d8, 0x8a4a2c, .62); flam(k, 13, (-.35, 0, .75), .8); pot13(k, (-1.05, 0, .75), 1.0); shz(k, (.0, .3, .35), .16, .3, -.2)
def fhome_13_1_b(k):                                                    # Hütte im Steinring, zwei Speicher auf Stelzen, Vorratskörbe
    yard(k, 2.85, 2.85, GND[13], 13); huet(k, (-.3, 0, -.35), .95, 1.55, 0, 12, 5, 2, True, True, True); tmauer(k, kreis(-.3, -.3, 1.05, .55, TAU - .55, 8), .32, .2, 2)
    [stelz(k, (x, 0, z), .26, .45, .4, 8) for x, z in ((.95, -.95), (1.1, -.25))]; kob(k, (.9, 0, .55), 1.1, 0xe8c060, True); kob(k, (1.15, 0, .8), .9); pot13(k, (-.25, 0, 1.15), 1.15); aloe(k, (-1.15, 0, 1.0), .6, n=6, fl=1); shz(k, (.45, .3, .75), .17, .4, -.2)
def fhome_13_1_c(k):                                                    # Gehöft mit Viehkraal: Hütte vorn links, runder Kraal mit zwei Rindern, Schild am Pfahl
    yard(k, 2.85, 2.85, GND[13], 13); huet(k, (-.55, 0, -.55), .82, 1.45, .3, 12, 4, 2, True, True, True); zaun(k, kreis(.55, .45, .78, 0, TAU, 12), .5, .2, .045, True, True); [rind(k, (x, 0, z), r, c, c2, .6, seed=i) for i, (x, z, r, c, c2) in enumerate(((.4, .35, .9, 0xf1e8d8, 0x8a4a2c), (.75, .65, -2.3, 0x3a2a22, 0xf1e8d8)))]
    k.rod(0x6a4a30, (-1.2, 0, .55), (-1.2, 1.0, .55), .035, 5); shz(k, (-1.2, .72, .6), .2, .3, -.1); spears(k, 13, (-1.05, 0, .9), .3, 3); pot13(k, (-.4, 0, .85), 1.1); flam(k, 13, (-.85, 0, 1.15), .7)
def fhome_13_2_b(k):                                                    # Hüttenbogen: drei Hütten im Halbkreis auf einer Terrasse, Horngiebel, Perlenstange
    yard(k, 2.9, 2.9, GND[13], 13); sockz(k, (0, 0, -.25), 1.32, .22, 14, 1, ZE, False); huet(k, (0, .23, -.6), .78, 1.6, 0, 12, 5, 2, True, True, True); horns(k, (0, 1.85, -.6), 1.0)
    [huet(k, (g * .85, .23, -.05), .48, .95, -g * .6, 10, 3, 1, True, False) for g in (1, -1)]; steps(k, (0, 0, 1.12), .6, 1, ZS2, 0, .16, .14); pole(k, 13, (1.15, 0, 1.05), 1.5, .36, .7); flam(k, 13, (0, .23, .45), .7); pot13(k, (-1.05, 0, 1.05), 1.1); aloe(k, (-1.2, 0, -1.15), .55, n=5)
def fhome_13_2_c(k):                                                    # Hohe Hütte auf dreistufiger Steinterrasse, Speicher, Kraal mit Rind, Schildreihe
    yard(k, 2.9, 2.9, GND[13], 13); sockz(k, (-.35, 0, -.5), .95, .62, 12, 3); huet(k, (-.35, .63, -.5), .85, 1.7, 0, 12, 5, 2, True, True, True); horns(k, (-.35, 2.3, -.5), 1.05); steps(k, (-.35, 0, .55), .5, 3, ZS2, 0, .16, .2)
    stelz(k, (.95, 0, -1.0), .3, .46, .45, 8); zaun(k, kreis(.8, .65, .58, 0, TAU, 10), .45, .2, .042, True, True); rind(k, (.8, 0, .62), -.6, 0x8a4a2c, 0xf1e8d8, .6, seed=3); [shz(k, (-1.2 + i * .22, .3, 1.2), .15, 0, -.15) for i in range(3)]; pot13(k, (.25, 0, .25), 1.0); aloe(k, (-1.2, 0, .35), .55, n=6, fl=1)
ALL = {n: f for n, f in list(globals().items()) if callable(f) and re.match(r'fhome_1[13]_\d_[bc]$', n)}
