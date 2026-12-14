# Einheiten: sparsame Figuren mit übertriebener Silhouette. Mensch .62 hoch, Hüfte y .19, Schulter (±.105, .385), Vorderseite +z.
# Teile: leg0/leg1 (gleiche Geometrie), armR/armL (Drehpunkt Schulter), Reiter leg0..3 + armR/armL, Fahrzeuge wheel0.. und arm/ram.
# Waffenhaltung: Drehung um x des Waffenarms: negativ = ausholen (nach hinten oben), positiv = Spitze nach vorn senken.
from common import *
import life
SK, SK2 = 0xe8b489, 0xc98f62; HIP, SHO, SX = .19, .385, .105
IRN, STL, LEA, LEA2, CLO, CLO2 = 0x8a9098, 0xc4cad1, 0x7a5232, 0x55381f, 0xd9c79a, 0x8c6f4a
def loft(k, c, S, n=6, m='v', caps=(True, True), jit=None):
    """Körper aus Querschnitten [(x, y, z, rx, ry)] entlang z"""
    V, F = [], []
    for x, y, z, rx, ry in S: V += [(x + math.cos(i / n * TAU) * rx, y + math.sin(i / n * TAU) * ry, z) for i in range(n)]
    for j in range(len(S) - 1): F += [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for i in range(n)]
    if caps[0]: F.append(tuple(reversed(range(n))))
    if caps[1]: F.append(tuple(range((len(S) - 1) * n, len(S) * n)))
    k.add(V, F, c, m, jit=jit)
def two(k, V, F, c, m='v'): k.add(V, F + [tuple(reversed(f)) for f in F], c, m, jit=.02)
def legs(k, c=0x5f4c3a, boot=LEA2, metal=None, y=0., z=0.):
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .052, HIP + y, z)): k.rod(metal or c, (0, .01, 0), (0, -.13, 0), .042, 5, .85); k.box(metal or boot, (0, -.19, .016), (.07, .075, .115), b=0)
def torso(k, c=T, m='t', skirt=T, sm='t', belt=LEA2, w=1., robe=False, chest=None, pads=None, padm='v', trim=None):
    """Rumpf mit Wappenrock; chest = Brustpanzer, pads = Schulterstücke"""
    k.cyl(skirt, (0, .05 if robe else .115, 0), (.15 if robe else .128) * w, .19 if robe else .125, 8, .62 if robe else .74, m=sm, sq=.82); k.cyl(belt, (0, HIP + .035, 0), .1 * w, .032, 8, sq=.8)
    k.cyl(chest or c, (0, HIP + .06, 0), .098 * w, .165, 8, 1.04 if chest else .95, m='v' if chest else m, sq=.76); k.cyl(chest or c, (0, .414, 0), .1 * w, .028, 8, .5, m='v' if chest else m, sq=.76)
    if chest: k.box(c, (0, HIP + .06, .074 * w), (.085, .165, .02), b=0, m=m)                    # Wappenstreifen über dem Panzer
    if trim: k.cyl(trim, (0, .112, 0), .132 * w, .02, 8, .97, sq=.82)
    if pads: [k.ball(pads, (s * SX * 1.03, .408, 0), (.062, .044, .07), 0, 0, (0, 0, 0), m=padm) for s in (1, -1)]
def head(k, skin=SK, hair=0x4a2f1c, beard=None, y=.415, hairs=True):
    k.rod(skin, (0, y - .01, 0), (0, y + .04, 0), .035, 5); k.ball(skin, (0, y + .105, .004), (.082, .088, .08), 1, 0, (0, 0, 0), jit=.02); [k.add([(s * .031 - .011, y + .105, .083), (s * .031 + .011, y + .105, .083), (s * .031 + .011, y + .13, .083), (s * .031 - .011, y + .13, .083)], [(0, 1, 2, 3)], 0x22160f, jit=0) for s in (1, -1)]
    if hairs: k.ball(hair, (0, y + .135, -.018), (.09, .07, .084), 0, 0, (0, 0, 0))
    if beard: k.ball(beard, (0, y + .052, .05), (.06, .055, .04), 0, 0, (0, 0, 0))
def cape(k, c=T, m='t', l=.3, w=.12, y=.415, flare=1.45, z=-.055):
    P = []; [P.extend([(-w * f, y - l * q, z - b), (0, y - l * q + .006, z - b - .025), (w * f, y - l * q, z - b)]) for q, f, b in ((0, .85, -.012), (.5, 1.12, .035), (1, flare, .085))]; two(k, P, [(0, 1, 4, 3), (1, 2, 5, 4), (3, 4, 7, 6), (4, 5, 8, 7)], c, m)
def plume(k, y, c=T, m='t', s=1., z=0.):
    """Helmbusch von vorn nach hinten: von oben gut sichtbar"""
    P = [(.105, .02), (.06, .075), (-.02, .1), (-.1, .07), (-.15, -.01)]; V = []; [V.extend([(-.022 * s, y + b * s, z + a * s), (.022 * s, y + b * s, z + a * s)]) for a, b in P]; V += [(-.018 * s, y - .02, z + .07 * s), (.018 * s, y - .02, z + .07 * s), (-.018 * s, y - .03, z - .09 * s), (.018 * s, y - .03, z - .09 * s)]; F = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(4)] + [(0, 2, 4, 6, 8, 12, 10), (1, 11, 13, 9, 7, 5, 3)]; k.add(V, F + [(8, 9, 13, 12), (0, 10, 11, 1)], c, m, jit=.02)
def arm(k, s, c=T, m='t', skin=SK, bend=True, fist=None, w=1., E=None, H=None):
    """Arm ab Schulter; bend = Unterarm nach vorn, sonst hängend (Hand dann bei (0,-.165,.026)). Gibt die Handposition zurück"""
    E = E or ((s * .03, -.095, .0) if bend else (s * .022, -.085, .006)); H = H or ((s * .02, -.125, .105) if bend else (0, -.165, .026)); k.rod(c, (0, .012, 0), E, .04 * w, 5, .88, m=m); k.rod(fist or skin, E, H, .03 * w, 5, .92); k.ball(fist or skin, H, .034 * w, 0); return H
def spearw(k, H, L=.78, low=-.2, tip=STL, r=.0125, c=WOOD, big=1., pen=False, lean=.1):
    """Speer senkrecht in der Faust"""
    a, b = (H[0], H[1] + low, H[2] - low * lean * -1), (H[0], H[1] + low + L, H[2] + (low + L) * lean); k.rod(c, a, b, r, 4); u = (0, math.cos(math.atan(lean)), math.sin(math.atan(lean))); k.cone(tip, b, .032 * big, .13 * big, 4, (math.atan(lean), 0, 0)); k.cyl(tip, (b[0], b[1] - .02, b[2] - .002), .02 * big, .03, 4)
    if pen: two(k, [(b[0], b[1] - .03, b[2]), (b[0], b[1] - .16, b[2] - .012), (b[0] - .005, b[1] - .1, b[2] - .24)], [(0, 1, 2)], T, 't')
def swordw(k, H, L=.34, w=.04, c=0xdde2e8, g=GOLD, ang=.55, curve=False):
    L *= 1.15; w *= 1.3
    with k.at(H, 0, 1, ang), k.at((0, 0, 0), .75): 
        if curve: k.add([(-.006, .03, -.016), (.006, .03, -.016), (.006, .03, .02), (-.006, .03, .02), (-.006, L * .6, .0), (.006, L * .6, .0), (.006, L * .6, .052), (-.006, L * .6, .052), (0, L, -.05)], [(0, 1, 5, 4), (2, 3, 7, 6), (1, 2, 6, 5), (3, 0, 4, 7), (4, 5, 8), (6, 7, 8), (5, 6, 8), (7, 4, 8)], c, jit=.02)
        else: k.add([(-.008, .03, -w / 2), (.008, .03, -w / 2), (.008, .03, w / 2), (-.008, .03, w / 2), (-.008, L * .84, -w * .45), (.008, L * .84, -w * .45), (.008, L * .84, w * .45), (-.008, L * .84, w * .45), (0, L, 0)], [(0, 1, 5, 4), (2, 3, 7, 6), (1, 2, 6, 5), (3, 0, 4, 7), (4, 5, 8), (6, 7, 8), (5, 6, 8), (7, 4, 8)], c, jit=.02)
        k.box(g, (0, .022, 0), (.03, .022, .13), b=0); k.rod(LEA2, (0, -.05, 0), (0, .03, 0), .013, 4); k.ball(g, (0, -.06, 0), .02, 0)
def shieldr(k, p, r, ry, c=T, rim=GOLD, n=10, emb=GOLD, m='t'):
    with k.at(p, ry): k.cyl(rim, (0, 0, -.012), r * 1.1, .018, n, 1, (PI / 2, 0, 0)); k.cyl(c, (0, 0, -.004), r, .022, n, .96, (PI / 2, 0, 0), m=m); k.cyl(c, (0, 0, -.013), r, .004, n, 1, (-PI / 2, 0, 0), m=m); k.cone(emb, (0, 0, .016), r * .34, .035, 6, (PI / 2, 0, 0))
def shieldk(k, p, w, h, ry, c=T, rim=GOLD, m='t', emb=GOLD, sq=False):
    """Großer Schild (sq = rechteckiger Turmschild), leicht gewölbt"""
    with k.at(p, ry):
        O = [(-w, h), (w, h), (w, -h * .3), (w * .55, -h * .8), (0, -h), (-w * .55, -h * .8), (-w, -h * .3)] if not sq else [(-w, h), (w, h), (w, -h), (-w, -h)]
        n = len(O); V = [(x, y, -.02) for x, y in O] + [(0, h, .03), (0, -h, .03)]; R_ = [(x * 1.12, y * 1.08, -.032) for x, y in O]
        F = [(n, 0, *range(n - 1, 4, -1), 4, n + 1), (n, n + 1, 4, 3, 2, 1)] if not sq else [(n, 0, 3, n + 1), (n, n + 1, 2, 1)]
        k.add(V, F, c, m, jit=.01); k.add(R_, [tuple(reversed(range(n))), tuple(range(n))], rim, jit=.02); k.add([(x, y, -.036) for x, y in O], [tuple(range(n))], c, m, jit=.01)
        if emb: k.box(emb, (0, -h * .62, .026), (w * .22, h * 1.25, .012), b=0); k.box(emb, (0, h * .1, .02), (w * 1.5, h * .13, .012), b=0)
def helmp(k, kind, c=IRN, y=.415, pl=False):
    """Helme: cap Kappe, kettle Eisenhut, cone Spitzhelm mit Nasenschutz, full Topfhelm, leaf, sun, hood"""
    h = y + .1
    if kind == 'cap': (k.cyl(c, (0, h + .02, -.004), .098, .05, 8, .93), k.cone(c, (0, h + .07, -.004), .091, .055, 8))
    elif kind == 'kettle': k.cyl(c, (0, h + .025, 0), .16, .022, 10, .72); k.cyl(c, (0, h + .045, 0), .1, .05, 8, .8); k.cone(c, (0, h + .095, 0), .08, .03, 8)
    elif kind == 'cone': k.cyl(c, (0, h + .005, -.004), .099, .06, 8, .97); k.cone(c, (0, h + .065, -.004), .096, .13, 8); k.box(c, (0, h - .03, .088), (.022, .075, .014), b=0); k.cyl(tint(c, .8), (0, h, -.004), .103, .02, 8)
    elif kind == 'full': k.cyl(c, (0, y + .015, 0), .1, .145, 8, 1.02); k.cone(tint(c, 1.08), (0, y + .16, 0), .102, .07, 8); k.box(0x15100d, (0, y + .1, .092), (.125, .02, .014), b=0); k.box(GOLD, (0, y + .03, .096), (.02, .13, .012), b=0)
    elif kind == 'hood': k.ball(T, (0, y + .125, -.034), (.112, .1, .1), 1, 0, (0, 0, 0), m='t'); k.cone(T, (0, y + .15, -.07), .07, .13, 5, (-1.0, 0, 0), m='t'); k.cyl(T, (0, y - .02, -.01), .115, .06, 7, .62, m='t', sq=.85)
    if pl: plume(k, h + {'cap': .1, 'kettle': .09, 'cone': .09, 'full': .12}.get(kind, .1))
U = lambda f: (lambda k: (setattr(k, 'ao', .14), setattr(k, 'jit', .035), setattr(k, 'aos', .6), f(k))[-1])
def quiver(k, n=4): k.cyl(LEA, (.045, .24, -.1), .038, .2, 6, 1.15, (-.1, 0, -.35)); [k.box(0xf7f2e6, (.115 + i * .02, .425 + (i % 2) * .015, -.12 + (i % 2) * .02), (.014, .05, .014), (0, 0, -.35), b=0) for i in range(n)]
# ---------- Leute ----------
def u_worker_0(k):
    torso(k, belt=LEA2); k.box(LEA, (0, .1, .098), (.12, .2, .014), (-.1, 0, 0), b=0); head(k, SK2, 0x6b4226, 0x6b4226, hairs=False); k.cyl(STRAW, (0, .555, 0), .165, .018, 10, .9); k.cyl(STRAW2, (0, .57, 0), .085, .065, 8, .8); k.cyl(T, (0, .572, 0), .09, .02, 8, m='t'); legs(k, 0x6f5a42)
    for s, n in ((1, 'armR'), (-1, 'armL')):
        with k.part(n, (s * SX, SHO, 0)): arm(k, s, bend=False, skin=SK2)
def u_worker_1(k):
    torso(k, robe=True, belt=CLO); k.box(0xf2ead6, (0, .075, .125), (.11, .16, .012), (-.28, 0, 0), b=0); head(k, SK, 0x9a5a2a); k.ball(T, (0, .555, -.018), (.1, .072, .096), 1, 0, (0, 0, 0), m='t'); k.rod(0x9a5a2a, (.0, .5, -.08), (0, .36, -.1), .03, 5, .5); legs(k, 0x7a5a42)
    for s, n in ((1, 'armR'), (-1, 'armL')):
        with k.part(n, (s * SX, SHO, 0)): arm(k, s, 0xf2ead6, 'v', bend=False)
def soldier(k, weapon, off, sleeve=T, sm='t', skin=SK, fist=None, leg_=None, w=1.):
    legs(k, *(leg_ or ()));
    with k.part('armR', (SX, SHO, 0)): weapon(k, arm(k, 1, sleeve, sm, skin, fist=fist, w=w))
    with k.part('armL', (-SX, SHO, 0)): off(k, arm(k, -1, sleeve, sm, skin, fist=fist, w=w))
none = lambda k, H: None
def u_spear_0(k): torso(k, pads=HIDE); head(k, SK2, 0x3a2418, 0x3a2418); helmp(k, 'cap', LEA); k.box(T, (0, .55, -.1), (.03, .07, .13), (.3, 0, 0), b=0, m='t'); cape(k, HIDE2, 'v', .2, .11); soldier(k, lambda k, H: spearw(k, H, .8), lambda k, H: shieldr(k, (-.035, H[1] + .015, H[2] + .03), .135, -.45, rim=WOOD2, emb=BONE), 0x9a7a50, 'v', SK2)
def u_spear_1(k): torso(k, chest=STL, pads=STL, trim=GOLD); head(k, hairs=False); helmp(k, 'kettle', STL); k.ball(T, (0, .64, 0), .035, 0, m='t'); cape(k, l=.31, w=.13); soldier(k, lambda k, H: spearw(k, H, 1.02, -.23, big=1.35, pen=True), lambda k, H: shieldk(k, (-.04, H[1] + .0, H[2] + .04), .115, .19, -.42), IRN, 'v', fist=IRN, leg_=(IRN, IRN, IRN))
def u_sword_0(k): torso(k, pads=LEA, belt=LEA2); head(k, SK, 0xb5773a, 0xb5773a); helmp(k, 'cone', BRONZE); cape(k, l=.24); soldier(k, lambda k, H: swordw(k, H, .32, .045, 0xe3b65c, WOOD2), lambda k, H: shieldr(k, (-.04, H[1] + .02, H[2] + .035), .15, -.45, rim=BRONZE, emb=BRONZE), 0x8a6a42, 'v')
def u_sword_1(k): torso(k, chest=STL, pads=STL, w=1.06, trim=GOLD); helmp(k, 'full', STL, pl=True); cape(k, l=.33, w=.14); soldier(k, lambda k, H: swordw(k, H, .44, .055), lambda k, H: shieldk(k, (-.04, H[1] + .0, H[2] + .04), .125, .175, -.42), IRN, 'v', fist=STL, leg_=(IRN, STL, IRN), w=1.1)
def bow(k, H, L=.27, c=WOOD2, rec=False, tip=None):
    """Bogen senkrecht in der vorgestreckten Linken, schon in Schusshaltung (weiter hoch zielen: beide Arme um x leicht negativ)"""
    with k.at(H, 0, 1.12, 0, .22): P = [(0, -L, -.1 + (.04 if rec else 0)), (0, -L * .62, -.015), (0, 0, .03), (0, L * .62, -.015), (0, L, -.1 + (.04 if rec else 0))]; k.tube(c, P, [.013, .021, .024, .021, .013], 4); k.rod(0xf2ede0, P[0], P[4], .005, 3); tip and [k.ball(tip, q, .022, 0) for q in (P[0], P[4])]
def archer(k, L, c, sleeve, skin, fist=None, **kw):
    legs(k)
    with k.part('armR', (SX, SHO, 0)): H = arm(k, 1, sleeve, 'v', skin, fist=fist, E=(.055, -.075, -.015), H=(-.035, -.05, .085)); k.rod(WOOD, (H[0] + .01, H[1], H[2] - .03), (H[0] - .175, H[1] + .012, H[2] + .26), .008, 3); k.cone(STL, (H[0] - .172, H[1] + .012, H[2] + .255), .018, .05, 4, (PI / 2, -.59, 0))
    with k.part('armL', (-SX, SHO, 0)): bow(k, arm(k, -1, sleeve, 'v', skin, fist=fist, E=(-.03, -.05, .08), H=(-.005, -.04, .19)), L, c, **kw)
def u_archer_0(k): torso(k, belt=LEA2); head(k, SK2, 0x2f2018, hairs=False); helmp(k, 'hood'); quiver(k); archer(k, .27, WOOD2, 0x8c7048, SK2)
def u_archer_1(k): torso(k, trim=GOLD, pads=LEA); head(k, SK, 0x8f5a2a, hairs=False); k.ball(0x8f5a2a, (0, .5, -.03), (.092, .06, .07), 0, 0, (0, 0, 0)); k.cyl(T, (0, .55, -.006), .1, .075, 8, .8, m='t'); two(k, [(-.1, .56, -.07), (.1, .56, -.07), (.12, .56, .03), (0, .575, .2), (-.12, .56, .03)], [(0, 1, 2, 3, 4)], T, 't'); k.rod(0xc8402e, (.085, .57, .0), (.13, .7, -.14), .018, 4, .3); cape(k, 0x5f7f3f, 'v', .31, .13); quiver(k, 5); archer(k, .33, 0x9a6a3c, 0x5f7f3f, SK, LEA, rec=True, tip=GOLD)
def xbow(k, H):
    with k.at((H[0] - .02, H[1] + .03, H[2])): k.box(WOOD2, (0, -.02, .05), (.035, .045, .34), b=0); k.tube(STL, [(-.2, .02, .12), (-.11, .02, .185), (0, .02, .205), (.11, .02, .185), (.2, .02, .12)], .015, 4); [k.rod(0xf2ede0, (s * .2, .02, .12), (0, .03, .03), .004, 3) for s in (1, -1)]; k.rod(WOOD, (0, .033, .03), (0, .033, .25), .008, 3); k.cone(STL, (0, .033, .25), .016, .045, 4, (PI / 2, 0, 0))
def u_xbow_1(k): torso(k, pads=STL, chest=LEA, belt=LEA2); head(k, SK, 0x3a2418, 0x3a2418, hairs=False); helmp(k, 'kettle', IRN); k.box(WOOD2, (0, .17, -.115), (.24, .27, .025), b=0); k.box(T, (0, .18, -.132), (.2, .25, .015), b=0, m='t'); k.box(T, (0, .46, -.1), (.2, .015, .03), b=0, m='t'); soldier(k, xbow, none, T, 't', leg_=(0x5f4c3a,))
def u_healer(k):
    torso(k, 0xf7f2e6, 'v', 0xf7f2e6, 'v', robe=True, belt=GOLD); k.box(T, (0, .055, .118), (.075, .33, .014), (-.14, 0, 0), b=0, m='t'); k.cyl(T, (0, .385, 0), .122, .045, 8, .6, m='t', sq=.82); head(k, SK, 0xe8e4da, 0xe8e4da, hairs=False); helmp(k, 'hood'); cape(k, l=.34, w=.12, flare=1.3); legs(k, 0xf2ead6)
    with k.part('armR', (SX, SHO, 0)): H = arm(k, 1, 0xf7f2e6, 'v', w=1.15); k.rod(WOOD, (H[0], H[1] - .24, H[2]), (H[0], H[1] + .42, H[2]), .016, 5); k.cyl(GOLD, (H[0], H[1] + .4, H[2]), .03, .04, 6, 1.6); k.ball(0x8ff0c8, (H[0], H[1] + .5, H[2]), .062, 0, m='g'); [k.rod(GOLD, (H[0] + s * .04, H[1] + .42, H[2]), (H[0] + s * .075, H[1] + .55, H[2]), .011, 3) for s in (1, -1)]
    with k.part('armL', (-SX, SHO, 0)): H = arm(k, -1, 0xf7f2e6, 'v', w=1.15); k.box(0x8f3f2c, (H[0], H[1] - .0, H[2] + .03), (.1, .03, .12), b=0); k.box(0x8ff0c8, (H[0], H[1] + .03, H[2] + .03), (.03, .008, .07), b=0, m='g')
def u_banner(k):
    torso(k, chest=STL, pads=GOLD, trim=GOLD); head(k, hairs=False); helmp(k, 'cone', GOLD); cape(k, l=.32, w=.13); legs(k, IRN, STL)
    with k.part('armR', (SX, SHO, 0)):
        H = arm(k, 1, IRN, 'v', fist=STL); x, z = H[0], H[2]; k.rod(WOOD2, (x, H[1] - .25, z), (x, H[1] + .98, z), .018, 5); k.cone(GOLD, (x, H[1] + .98, z), .04, .12, 4); k.rod(GOLD, (x - .3, H[1] + .9, z), (x + .3, H[1] + .9, z), .016, 4); [k.ball(GOLD, (x + s * .3, H[1] + .9, z), .03, 0) for s in (1, -1)]
        y = H[1] + .9; V = [(x - .27, y, z + .02), (x, y, z + .03), (x + .27, y, z + .02), (x - .27, y - .3, z + .05), (x, y - .3, z + .02), (x + .27, y - .3, z + .05), (x - .27, y - .6, z + .02), (x, y - .5, z + .05), (x + .27, y - .6, z + .02)]; two(k, V, [(0, 3, 4, 1), (1, 4, 5, 2), (3, 6, 7, 4), (4, 7, 8, 5)], T, 't')
        with k.at((x, y - .25, z + .055)): two(k, [(0, .11, 0), (.09, 0, 0), (0, -.11, 0), (-.09, 0, 0)], [(0, 3, 2, 1)], GOLD)
        with k.at((x, y - .25, z + .0)): two(k, [(0, .11, 0), (.09, 0, 0), (0, -.11, 0), (-.09, 0, 0)], [(0, 3, 2, 1)], GOLD)
    with k.part('armL', (-SX, SHO, 0)): H = arm(k, -1, IRN, 'v', fist=STL); k.tube(GOLD, [(H[0], H[1], H[2]), (H[0], H[1] + .03, H[2] + .09), (H[0], H[1] + .09, H[2] + .16)], [.012, .025, .05], 5)
# ---------- Volkseinheiten ----------
def u_f0(k):                                                            # Wallwächter
    torso(k, chest=IRN, pads=STL, w=1.12, trim=GOLD); helmp(k, 'full', IRN); oak(k, (0, .63, 0)); cape(k, l=.32, w=.14); legs(k, IRN, IRN, IRN)
    with k.part('armR', (SX * 1.12, SHO, 0)):
        H = arm(k, 1, IRN, 'v', fist=IRN, w=1.15); x, y, z = H; k.rod(WOOD2, (x, y - .24, z), (x, y + .76, z), .016, 5); k.cone(STL, (x, y + .74, z), .028, .2, 4); ax = k.at((x, y, z), .7); ax.__enter__(); two(k, [(0, .74, .01), (0, .48, .01), (0, .46, .14), (0, .61, .23), (0, .77, .15)], [(0, 1, 2, 3, 4)], STL); k.cone(STL, (0, .62, 0), .035, .17, 4, (-PI / 2, 0, 0)); ax.__exit__(None, None, None)
    with k.part('armL', (-SX * 1.12, SHO, 0)): H = arm(k, -1, IRN, 'v', fist=IRN, w=1.15); shieldk(k, (-.03, H[1] + .02, H[2] + .05), .165, .25, -.3, rim=WOOD2, sq=True, emb=None); sh = k.at((-.03, H[1] + .02, H[2] + .05), -.3); sh.__enter__(); [k.box(STL, (0, q * .235 - .015, .0), (.34, .035, .06), b=0) for q in (1, -1)]; oakleaf(k, (0, 0, .045), .12, 0, GOLD); sh.__exit__(None, None, None)
def oak(k, p): [k.add([(p[0], p[1] - .02, p[2]), (p[0] + math.sin(a) * .06 - math.cos(a) * .03, p[1] + .05, p[2] + math.cos(a) * .06 + math.sin(a) * .03), (p[0] + math.sin(a) * .13, p[1] + .045, p[2] + math.cos(a) * .13), (p[0] + math.sin(a) * .06 + math.cos(a) * .03, p[1] + .05, p[2] + math.cos(a) * .06 - math.sin(a) * .03)], [(0, 1, 2, 3), (3, 2, 1, 0)], 0x86b84a) for a in (.5, 2.2, 3.9, 5.4)]
def u_f2(k):                                                            # Axtschwinger
    torso(k, pads=None, belt=LEA2, w=1.1); head(k, SK, 0xd88a3a, 0xd88a3a, hairs=False); k.ball(FUR, (0, .415, -.015), (.165, .06, .12), 1, .1, (0, 0, 0)); cape(k, FUR, 'v', .25, .14, flare=1.3); k.ball(0x8d939b, (0, .57, -.02), (.1, .07, .1), 1, 0, (0, 0, 0)); k.box(0x8d939b, (0, .56, .07), (.075, .045, .11), (-.1, 0, 0), b=0); k.ball(0x1c1512, (0, .59, .13), .02, 0); [k.cone(0x7d838c, (s * .065, .61, -.03), .032, .08, 4, (0, 0, -s * .25)) for s in (1, -1)]; k.box(T, (0, .2, -.105), (.12, .2, .015), (.25, 0, 0), b=0, m='t'); legs(k, 0x6b5238, FUR)
    with k.part('armR', (SX * 1.15, SHO, 0)):
        H = arm(k, 1, SK, 'v', w=1.2)
        with k.at(H, 0, 1, .3, .22), k.at((0, 0, 0), .6): k.rod(WOOD2, (0, -.26, 0), (0, .56, 0), .017, 5); [k.add([(0, .4, q * .012), (0, .55, q * .012), (.0, .62, q * .2), (0, .48, q * .235), (0, .32, q * .2), (.016, .475, q * .03), (-.016, .475, q * .03)], ([(5, 0, 4, 3, 2, 1), (6, 1, 2, 3, 4, 0)] if q > 0 else [(5, 1, 2, 3, 4, 0), (6, 0, 4, 3, 2, 1)]) + [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], 0xd3d8de) for q in (1, -1)]; k.box(GOLD, (0, .42, 0), (.045, .12, .05), b=0); k.box(T, (0, .3, 0), (.04, .07, .04), b=0, m='t')
    with k.part('armL', (-SX * 1.15, SHO, 0)): H = arm(k, -1, SK, 'v', w=1.2); k.cyl(T, (-.02, -.06, .0), .052, .05, 6, m='t')
def u_f3(k):                                                            # Glutwerfer
    torso(k, w=1.06, belt=COPPER); k.box(LEA2, (0, .07, .1), (.17, .3, .018), (-.08, 0, 0), b=0); head(k, 0xb5764a, 0x1c1512, hairs=False); k.ball(BLACK, (0, .56, -.01), (.1, .075, .1), 1, 0, (0, 0, 0)); k.cyl(COPPER, (0, .525, -.002), .104, .028, 8); [k.cyl(0xffb04a, (s * .036, .525, .09), .03, .022, 6, 1, (PI / 2, 0, 0), m='g') for s in (1, -1)]; k.cyl(BLACK2, (0, .2, -.135), .08, .2, 7, 1.1); k.cyl(COPPER, (0, .28, -.135), .09, .03, 7); k.cyl(EMBER, (0, .395, -.135), .07, .02, 7, m='g'); [k.box(T, (s * .09, .41, 0), (.1, .035, .14), (0, 0, -s * .3), b=0, m='t') for s in (1, -1)]; legs(k, 0x3f3836, 0x2a2422)
    with k.part('armR', (SX * 1.08, SHO, 0)): H = arm(k, 1, T, 't', 0xb5764a, fist=LEA2, w=1.15); x, y, z = H; k.rod(IRON, (x, y, z), (x, y - .07, z + .12), .009, 3); k.rod(IRON, (x, y - .07, z + .12), (x, y - .1, z + .18), .009, 3); k.ball(BLACK, (x, y - .17, z + .2), (.085, .075, .085), 1, 0, (0, 0, 0)); k.cyl(COPPER, (x, y - .125, z + .2), .075, .025, 8); k.cone(EMBER, (x, y - .105, z + .2), .06, .12, 6, m='g'); k.cyl(0xffc05a, (x, y - .17, z + .2), .0875, .022, 8, m='g')
    with k.part('armL', (-SX * 1.08, SHO, 0)): H = arm(k, -1, T, 't', 0xb5764a, fist=LEA2, w=1.15); k.rod(IRON, (H[0], H[1], H[2] - .05), (H[0], H[1] + .05, H[2] + .22), .01, 4); k.box(IRON, (H[0], H[1] + .04, H[2] + .22), (.07, .02, .03), b=0)
# ---------- Reiter: Pferd vorn bei +z, Sattel y .55 ----------
SY, SZ_ = .345, -.02
def steed(k, c=0x8a5a34, mane=0x2a1d16, cloth=None, armor=None, lite=False):
    """Pferd mit Teilen leg0..3; cloth = Decke in Spielerfarbe ('saddle' klein, 'full' lange Rossdecke)"""
    for i, (x, z) in enumerate(((.075, .19), (-.075, .19), (.075, -.19), (-.075, -.19))):
        with k.part(f'leg{i}', (x, .36, z)): k.rod(c, (0, .03, 0), (0, -.17, 0), .05, 5, .66); k.rod(tint(c, .88), (0, -.16, 0), (0, -.32, 0), .032, 5, .9); k.cyl(mane, (0, -.36, .004), .042, .05, 5, .8)
    loft(k, c, [(0, .47, -.3, .05, .07), (0, .46, -.24, .115, .12), (0, .44, -.06, .115, .118), (0, .46, .18, .112, .128), (0, .5, .29, .05, .07)], 7); k.rod(c, (0, .5, .2), (0, .7, .36), .085, 6, .7); k.rod(armor or c, (0, .735, .33), (0, .655, .52), .062, 6, .66); [k.cone(c, (q * .035, .765, .33), .022, .06, 4) for q in (1, -1)]
    two(k, [(0, .5, .12), (0, .62, .17), (0, .8, .31), (0, .79, .38), (0, .7, .32), (0, .56, .2)], [(0, 1, 2, 3, 4, 5)], mane) if not armor else None; k.tube(mane, [(0, .53, -.28), (0, .46, -.37), (0, .2, -.36)], [.035, .042, .014], 4)
    if armor: k.rod(armor, (0, .5, .21), (0, .71, .37), .094, 6, .7); lite or plume(k, .8, s=.9, z=.35)
    if cloth == 'saddle': wrap_(k, [(-.17, .1), (.12, .12)], .33)
    if cloth == 'full': wrap_(k, [(-.315, .09), (-.2, .13), (.0, .128), (.18, .135), (.305, .1)], .2, True)
def wrap_(k, Z, low, front=False):
    """Decke über den Rücken, seitlich herabhängend"""
    V = []
    for z, w in Z: V += [(-w - .035, low, z), (-w - .022, .46, z), (-w * .55, .575, z), (w * .55, .575, z), (w + .022, .46, z), (w + .035, low, z)]
    F = [(j * 6 + i, (j + 1) * 6 + i, (j + 1) * 6 + i + 1, j * 6 + i + 1) for j in range(len(Z) - 1) for i in range(5)]; k.add(V, F + [tuple(reversed(f)) for f in F if f[0] % 6 != 2], T, 't', jit=.02); n = len(Z) - 1
    if front: two(k, V[n * 6:], [(0, 1, 2, 3, 4, 5)], T, 't'); two(k, V[:6], [(0, 1, 2, 3, 4, 5)], T, 't'); [k.add([(s * (Z[j][1] + .04), low, Z[j][0]), (s * (Z[j + 1][1] + .04), low, Z[j + 1][0]), (s * (Z[j + 1][1] + .038), low + .03, Z[j + 1][0]), (s * (Z[j][1] + .038), low + .03, Z[j][0])], [(1, 0, 3, 2) if s > 0 else (0, 1, 2, 3)], GOLD) for s in (1, -1) for j in range(n)]
def rider(k, body, weapon, off, sleeve=T, sm='t', skin=SK, fist=None, boot=LEA2, leg_=0x5f4c3a, w=1.):
    with k.at((0, SY, SZ_)): body(k); [(k.rod(leg_, (s * .06, .21, .02), (s * .155, .14, .09), .045, 5, .9), k.rod(boot, (s * .155, .15, .09), (s * .16, -.01, .05), .036, 5, .9), k.box(boot, (s * .16, -.045, .07), (.05, .045, .11), b=0)) for s in (1, -1)]
    with k.part('armR', (SX, SHO + SY, SZ_)): weapon(k, arm(k, 1, sleeve, sm, skin, fist=fist, w=w))
    with k.part('armL', (-SX, SHO + SY, SZ_)): off(k, arm(k, -1, sleeve, sm, skin, fist=fist, w=w))
def rtorso(k, c=T, m='t', **kw): torso(k, c, m, **kw)
def horn(k, H): k.tube(BONE, [(H[0], H[1], H[2] - .02), (H[0] + .01, H[1] + .03, H[2] + .07), (H[0] + .03, H[1] + .11, H[2] + .14)], [.013, .03, .058], 6); k.cyl(GOLD, (H[0] + .032, H[1] + .1, H[2] + .135), .06, .016, 6)
def u_scout(k):
    steed(k, 0xb98a5a, 0x5a3a22, 'saddle'); rider(k, lambda k: (rtorso(k, belt=LEA2), head(k, SK, 0x8f5a2a, hairs=False), helmp(k, 'hood'), cape(k, l=.3, w=.12, flare=1.6)), horn, none, 0x8c7048, 'v')
def u_rider_0(k):
    steed(k, 0x8a5a34, 0x2a1d16, 'saddle'); rider(k, lambda k: (rtorso(k, pads=HIDE), head(k, SK2, 0x3a2418, 0x3a2418), helmp(k, 'cap', LEA), [k.rod(WOOD, (x, .12, -.12), (x * 2.4, .62, -.15), .01, 3) for x in (.04, -.04)], [k.cone(STONE3, (x * 2.4, .62, -.15), .022, .07, 4) for x in (.04, -.04)]), lambda k, H: spearw(k, H, .72, -.2, STONE3), lambda k, H: shieldr(k, (-.05, H[1] + .03, H[2] + .0), .12, -1.1, rim=WOOD2, emb=BONE), 0x9a7a50, 'v', SK2)
def u_rider_1(k):
    steed(k, 0x5a3c28, 0x1c1512, 'saddle'); rider(k, lambda k: (rtorso(k, chest=LEA, pads=STL, trim=GOLD), head(k, SK, 0x3a2418, hairs=False), helmp(k, 'cone', STL), k.rod(T, (0, .7, -.01), (0, .76, -.14), .035, 4, .3, m='t'), cape(k, l=.32, w=.13, flare=1.7)), lambda k, H: swordw(k, H, .42, .05, curve=True, ang=.5), lambda k, H: shieldr(k, (-.05, H[1] + .03, H[2] + .0), .115, -1.1, rim=STL), T, 't', fist=LEA2, boot=LEA2)
def u_knight_1(k):
    steed(k, 0xd8cfc0, 0x8a8378, 'full', STL); rider(k, lambda k: (rtorso(k, chest=STL, pads=STL, w=1.08, trim=None), helmp(k, 'full', STL, pl=True), cape(k, l=.27, w=.14, flare=1.5)), lambda k, H: lance(k, H), lambda k, H: shieldk(k, (-.06, H[1] + .03, H[2] - .02), .11, .17, -1.05), IRN, 'v', fist=STL, leg_=IRN, boot=STL, w=1.1)
def lance(k, H, c=T, m='t', L=1.0):
    """Lanze schräg nach vorn oben, senkt sich mit armR.x etwa +1.15 in die Waagerechte"""
    with k.at(H, 0, 1, .42): k.rod(c, (0, -.22, 0), (0, L, 0), .026, 5, .6, m=m); k.cyl(GOLD, (0, .05, 0), .07, .05, 6, .35); k.cone(STL, (0, L - .01, 0), .03, .14, 4); two(k, [(0, L - .05, 0), (0, L - .24, 0), (0, L - .17, -.26)], [(0, 1, 2)], T, 't')
def u_f1(k):                                                            # Sonnenreiter
    steed(k, 0xe8d3a4, 0xf7f2e6, 'full', GOLD, lite=True); rider(k, lambda k: (rtorso(k, chest=GOLD, pads=GOLD, trim=None), head(k, 0xb5764a, 0x2a1d16, hairs=False), k.cyl(GOLD, (0, .52, -.004), .1, .05, 7, .97), k.cone(GOLD, (0, .57, -.004), .096, .13, 7), sun(k)), lambda k, H: lance(k, H, 0xf2e3bd, 'v', .95), lambda k, H: shieldr(k, (-.055, H[1] + .03, H[2] + .0), .135, -1.0), T, 't', 0xb5764a, boot=GOLD, leg_=0xf2e3bd)
def sun(k):
    with k.at((0, .57, -.13)): n = 8; V = [(math.sin(i / n / 2 * TAU) * (.27 if i % 2 == 0 else .165), math.cos(i / n / 2 * TAU) * (.26 if i % 2 == 0 else .165), 0) for i in range(2 * n)] + [(0, 0, .03), (0, 0, -.03)]; k.add(V, [(2 * n, (i + 1) % (2 * n), i) for i in range(2 * n)] + [(2 * n + 1, i, (i + 1) % (2 * n)) for i in range(2 * n)], GOLD, jit=.04); [k.cyl(T, (0, 0, q * .022), .1, .01, 6, 1, (q * PI / 2, 0, 0), m='t') for q in (1, -1)]
    k.rod(GOLD, (0, .3, -.1), (0, .5, -.13), .016, 4)
# ---------- Belagerung und Händler ----------
def wheel(k, i, p, r=.14, w=.05, n=10, c=WOOD2):
    with k.part(f'wheel{i}', p): k.cyl(c, (-w / 2, 0, 0), r, w, n, 1, (0, 0, -PI / 2)); k.cyl(IRON, (-w * .62, 0, 0), r * .32, w * 1.24, 6, 1, (0, 0, -PI / 2)); [k.box(CUT, (0, -r * .86, 0), (w * 1.12, r * 1.72, r * .16), (a, 0, 0), b=0) if a == 0 else k.beam(CUT, (0, 0, -r * .86), (0, 0, r * .86), w * 1.12, r * .16, 0) for a in (0, 1)]
def s_ram(k):
    k.ao = .35; [k.box(WOOD, (s * .24, .16, 0), (.08, .1, 1.1), b=0) for s in (1, -1)]; [k.box(WOOD2, (0, .17, z), (.5, .07, .09), b=0) for z in (.46, -.46)]; [k.beam(WOOD, (s * .24, .22, z), (s * .02, .86, z), .065, .065, 0) for s in (1, -1) for z in (.44, -.44)]
    for s in (1, -1):
        for j in range(4):                                              # Dach: Felle und Tücher in Spielerfarbe
            z0, z1 = -.58 + j * .29, -.58 + (j + 1) * .29; t = j in (1, 2); q = [(s * .4, .46, z0), (s * .4, .46, z1), (0, .92, z1), (0, .92, z0)]; k.add(q + [(a * .96, b - .035, c) for a, b, c in q], [(0, 1, 2, 3) if s < 0 else (3, 2, 1, 0), (7, 6, 5, 4) if s < 0 else (4, 5, 6, 7), (0, 4, 5, 1) if s < 0 else (1, 5, 4, 0)], T if t else k.pick([WOOD, HIDE2]), 't' if t else 'v', jit=.06)
    k.rod(DARK, (0, .935, -.62), (0, .935, .62), .035, 5); [k.rod(ROPE, (0, .84, z), (0, .43, z), .012, 3) for z in (.3, -.3)]; mast(k, (0, .93, -.5), .42, .36, .24)
    with k.part('ram', (0, .4, 0)): k.rod(BARK, (0, 0, -.6), (0, 0, .62), .085, 7); k.cyl(IRON, (0, 0, .6), .115, .1, 7, 1, (PI / 2, 0, 0)); k.cone(STL, (0, 0, .7), .115, .16, 7, (PI / 2, 0, 0)); [k.cyl(IRON, (0, 0, z), .093, .05, 7, 1, (PI / 2, 0, 0)) for z in (.25, -.3)]
    [wheel(k, i, (s * .34, .15, z), .15) for i, (s, z) in enumerate(((1, .36), (-1, .36), (1, -.36), (-1, -.36)))]
def s_cat(k):
    k.ao = .35; [k.box(WOOD, (s * .24, .16, 0), (.09, .11, 1.1), b=0) for s in (1, -1)]; [k.box(WOOD2, (0, .17, z), (.5, .08, .1), b=0) for z in (.5, .05, -.5)]; [(k.beam(WOOD, (s * .24, .25, .28), (s * .22, .78, .16), .08, .08, 0), k.beam(WOOD, (s * .24, .25, -.2), (s * .22, .74, .12), .06, .06, 0)) for s in (1, -1)]; k.box(WOOD, (0, .74, .16), (.56, .1, .12), b=0); k.box(T, (0, .715, .235), (.3, .14, .03), b=0, m='t'); k.cyl(ROPE, (-.2, .26, .05), .075, .4, 7, 1, (0, 0, -PI / 2)); [two(k, [(s * .3, .5, -.28), (s * .3, .5, .26), (s * .3, .24, .3), (s * .3, .24, -.36)], [(0, 1, 2, 3)], T, 't') for s in (1, -1)]; mast(k, (.24, .24, -.5), .62, .38, .26)
    with k.part('arm', (0, .28, .05)): d = (0, .22, -.975); at = lambda t: (0, d[1] * t, d[2] * t); k.rod(CUT, (0, 0, 0), at(.66), .042, 5, .8); k.cyl(WOOD2, (0, at(.72)[1] - .035, at(.72)[2]), .085, .07, 8, 1.4, (-.2, 0, 0)); k.ball(STONE2, (0, at(.72)[1] + .05, at(.72)[2]), .09, 1, .08); k.cyl(IRON, (0, at(.5)[1] - .02, at(.5)[2] - .02), .05, .04, 5, 1, (-PI / 2 + .2, 0, 0))
    [wheel(k, i, (s * .34, .15, z), .15) for i, (s, z) in enumerate(((1, .38), (-1, .38), (1, -.38), (-1, -.38)))]
def s_bal(k):
    k.ao = .3; k.box(WOOD, (0, .17, -.12), (.12, .09, .95), b=0); k.box(WOOD2, (0, .17, .2), (.5, .08, .1), b=0); [k.beam(WOOD, (s * .05, .22, .2 - .25 * (s > 0) * 0), (s * .05, .5, .12), .07, .07, 0) for s in (1, -1)]; k.beam(WOOD, (0, .2, -.4), (0, .48, .05), .06, .06, 0)
    with k.at((0, .52, .08), 0, 1, -.1):
        k.box(WOOD2, (0, 0, -.06), (.11, .075, 1.0), b=0); k.box(CUT, (0, .075, -.06), (.045, .02, .98), b=0); [k.box(WOOD, (s * .13, -.1, .34), (.07, .28, .1), b=0) for s in (1, -1)]; [k.box(WOOD, (0, y, .34), (.36, .05, .12), b=0) for y in (.16, -.12)]; [k.cyl(ROPE, (s * .13, -.1, .34), .05, .28, 6) for s in (1, -1)]; [(k.rod(WOOD, (s * .14, .05, .34), (s * .52, .06, .14), .03, 5, .7), k.rod(0xf2ede0, (s * .52, .06, .14), (0, .09, -.3), .007, 3)) for s in (1, -1)]; k.rod(WOOD, (0, .11, -.3), (0, .11, .48), .018, 5); k.cone(STL, (0, .11, .48), .045, .15, 4, (PI / 2, 0, 0)); [k.box(T, (0, .11, -.24), (.015 if q else .13, .13 if q else .015, .14), b=0, m='t') for q in (0, 1)]; k.cyl(IRON, (-.12, .03, -.5), .045, .24, 6, 1, (0, 0, -PI / 2))
        two(k, [(-.18, .2, .41), (.18, .2, .41), (.18, -.02, .42), (0, -.1, .42), (-.18, -.02, .42)], [(4, 3, 2, 1, 0)], T, 't')
    mast(k, (-.05, .25, -.5), .6, .36, .25); [wheel(k, i, (s * .31, .2, .2), .2, .055, 12) for i, s in enumerate((1, -1))]
def s_treb(k):
    k.ao = .45; [k.box(WOOD, (s * .3, .14, -.02), (.1, .11, 1.5), b=0) for s in (1, -1)]; [k.box(WOOD2, (0, .15, z), (.64, .08, .1), b=0) for z in (.66, .15, -.7)]; [(k.beam(WOOD, (s * .3, .24, .5), (s * .24, 1.32, .12), .09, .09, 0), k.beam(WOOD, (s * .3, .24, -.3), (s * .24, 1.32, .08), .09, .09, 0), k.beam(WOOD2, (s * .29, .66, -.15), (s * .29, .66, .37), .06, .06, 0)) for s in (1, -1)]; k.cyl(IRON, (-.33, 1.3, .1), .04, .66, 6, 1, (0, 0, -PI / 2)); [two(k, [(s * .345, .62, -.12), (s * .345, .62, .34), (s * .345, .26, .4), (s * .345, .16, .13), (s * .345, .26, -.2)], [(0, 1, 2, 3, 4)], T, 't') for s in (1, -1)]; mast(k, (.24, 1.34, .1), .55, .5, .32); k.cyl(ROPE, (-.25, .28, -.55), .07, .5, 7, 1, (0, 0, -PI / 2))
    with k.part('arm', (0, 1.3, .1)):                                   # Ruhelage: langer Arm nach hinten unten, Gegengewicht vorn oben
        d = Vector((0, -.66, -.75)); k.rod(CUT, tuple(d * -.36), tuple(d * 1.32), .06, 5, .6); w = d * -.42; k.box(WOOD2, (0, w.y - .36, w.z), (.36, .34, .34), b=0); k.box(T, (0, w.y - .22, w.z), (.38, .12, .36), b=0, m='t'); k.box(IRON, (0, w.y - .03, w.z), (.28, .05, .28), b=0); [k.rod(IRON, (s * .12, w.y - .05, w.z), (0, w.y + .05, w.z), .018, 3) for s in (1, -1)]; e = d * 1.32; k.rod(ROPE, tuple(e), (0, e.y - .02, e.z + .34), .011, 3); k.ball(STONE2, (0, e.y - .02, e.z + .4), .1, 1, .08)
    [wheel(k, i, (s * .4, .15, z), .15) for i, (s, z) in enumerate(((1, .55), (-1, .55), (1, -.55), (-1, -.55)))]
from mathutils import Vector
def u_trader(k):
    k.ao = .25; c = 0x8d8378
    for i, (x, z) in enumerate(((.06, .62), (-.06, .62), (.06, .34), (-.06, .34))):
        with k.part(f'leg{i}', (x, .25, z)): k.rod(c, (0, .02, 0), (0, -.21, 0), .032, 5, .75); k.cyl(0x2a1d16, (0, -.25, 0), .03, .045, 5, .85)
    loft(k, c, [(0, .33, .25, .04, .05), (0, .33, .3, .09, .095), (0, .32, .48, .09, .095), (0, .34, .64, .08, .095), (0, .35, .69, .035, .05)], 7); k.rod(c, (0, .37, .62), (0, .52, .74), .06, 5, .75); k.rod(tint(c, 1.12), (0, .55, .71), (0, .48, .88), .046, 5, .7); [k.box(c, (s * .035, .555, .715), (.025, .13, .035), (0, 0, -s * .3), b=0) for s in (1, -1)]; k.add([(-.1, .28, .36), (-.1, .4, .36), (.1, .4, .36), (.1, .28, .36), (-.1, .28, .56), (-.1, .4, .56), (.1, .4, .56), (.1, .28, .56)], [(0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3)], T, 't', jit=.02)
    [k.rod(WOOD, (s * .12, .27, .62), (s * .14, .27, -.1), .015, 4) for s in (1, -1)]; k.box(WOOD2, (0, .24, -.36), (.4, .06, .62), b=0); [k.box(WOOD, (s * .2, .29, -.36), (.03, .13, .62), b=0) for s in (1, -1)]; k.box(WOOD, (0, .29, -.66), (.4, .13, .03), b=0)
    for r, c_, m_, o in ((1, T, 't', 1), (.93, 0xe8dcc0, 'v', -1)):     # Planwagen-Tuch: außen Spielerfarbe, innen hell
        V = [(math.cos(i / 5 * PI) * .225 * r, .4 + math.sin(i / 5 * PI) * .25 * r, z) for z in (-.67, -.47, -.27) for i in range(6)]; F = [(j * 6 + i, j * 6 + i + 1, (j + 1) * 6 + i + 1, (j + 1) * 6 + i) for j in range(2) for i in range(5)]; k.add(V, [f if o > 0 else tuple(reversed(f)) for f in F], c_, m_, jit=.03)
    k.add([(math.cos(i / 5 * PI) * .225, .4 + math.sin(i / 5 * PI) * .25, -.67) for i in range(6)], [tuple(reversed(range(6)))], 0xe8dcc0); k.cyl(0xb5432f, (-.12, .4, -.26), .05, .24, 6, 1, (0, 0, -PI / 2)); k.ball(0xe6a52e, (.08, .35, -.22), .06, 0); k.ball(0xd0342c, (-.04, .35, -.2), .06, 0); k.box(GOLD, (.1, .3, -.12), (.1, .08, .08), b=0)
    with k.at((0, .14, -.1), 0, .95): k.cyl(0xb5432f, (0, HIP + .0, 0), .12, .1, 7, .8); k.cyl(T, (0, HIP + .08, 0), .1, .15, 7, .85, m='t', sq=.8); [k.rod(T, (s * .1, .385, 0), (s * .07, .29, .14), .034, 4, .8, m='t') for s in (1, -1)]; k.ball(SK2, (0, .52, .005), (.08, .085, .078), 1, 0, (0, 0, 0)); k.ball(0x3a2418, (0, .47, .05), (.055, .05, .035), 0, 0, (0, 0, 0)); k.cyl(0xf4ead2, (0, .55, 0), .1, .05, 8, 1.12); k.cyl(T, (0, .595, 0), .1, .035, 8, .5, m='t')
    [wheel(k, i, (s * .255, .17, -.42), .17, .045, 10) for i, s in enumerate((1, -1))]
# ---------- Geschosse: Mitte am Ursprung, Flugrichtung +z ----------
def p_arrow(k): k.ao = 0; k.rod(WOOD, (0, 0, -.17), (0, 0, .14), .008, 4); k.cone(STL, (0, 0, .13), .02, .06, 4, (PI / 2, 0, 0)); [two(k, [(0, 0, -.17), (math.cos(a) * .035, math.sin(a) * .035, -.19), (math.cos(a) * .03, math.sin(a) * .03, -.11), (0, 0, -.08)], [(0, 1, 2, 3)], 0xf7f2e6) for a in (.5, 2.6, 4.7)]
def p_bolt(k): k.ao = 0; k.rod(WOOD2, (0, 0, -.32), (0, 0, .28), .02, 5); k.cone(STL, (0, 0, .26), .05, .17, 4, (PI / 2, 0, 0)); [two(k, [(0, 0, -.32), (math.cos(a) * .08, math.sin(a) * .08, -.35), (math.cos(a) * .07, math.sin(a) * .07, -.2), (0, 0, -.14)], [(0, 1, 2, 3)], 0xc8402e) for a in (.5, 2.6, 4.7)]
def p_stone(k): k.ao = 0; k.ball(STONE2, (0, 0, 0), .11, 1, .12)
def p_fire(k): k.ao = 0; k.ball(0xffb04a, (0, 0, 0), .085, 1, .12, m='g'); k.ball(0x5a2a1c, (0, 0, 0), .07, 0, .1); [k.cone(c, (0, 0, -.03), r, h, 6, (-PI / 2 + a, 0, 0), m='g') for c, r, h, a in ((0xff7a2a, .075, .3, 0), (0xffd36a, .045, .2, .12))]
from neutral import c_gold
def nocull(f):
    def g(k): k.cull = False; f(k)
    return g
G_ = dict(globals()); ORDER = ['u_worker_0', 'u_worker_1', 'u_scout', 'u_spear_0', 'u_spear_1', 'u_sword_0', 'u_sword_1', 'u_archer_0', 'u_archer_1', 'u_xbow_1', 'u_rider_0', 'u_rider_1', 'u_knight_1', 'u_healer', 'u_banner', 'u_f0', 'u_f1', 'u_f2', 'u_f3', 's_ram', 's_cat', 's_bal', 's_treb', 'u_trader', 'p_arrow', 'p_bolt', 'p_stone', 'p_fire']
def eon(n):
    def f(k): k.ao = .12; k.cull = False; getattr(life, n)(k)
    return f
ALL = {n: (nocull(G_[n]) if n[0] == 'p' else U(G_[n])) for n in ORDER} | {n: eon(n) for n in ('t_axe2', 't_pick', 't_hoe', 't_hammer', 't_basket', 'c_wood', 'c_stone', 'c_food')} | {'c_gold': nocull(c_gold)}
