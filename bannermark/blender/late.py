# Kaiser- und Dampfzeit: sechs neue Truppen und die sechs Großen Werke der letzten beiden Zeitalter (Gruppe late)
from common import *
from units import U, arm, torso, head, plume, cape, two, loft, legs, steed, rider, none, SK, SK2, HIP, SHO, SX, IRN, STL, LEA, LEA2, SY, SZ_, swordw
from sea import lift, fq, lathe, cannon, spoked, mate, ball_pile, plate, strap, buttons, musket, gunR, gunL, arms, bootlegs, saber, shell, stem, dais, Hull, ropeline, CREAM, TAR, OBSI, SHIPS, solo
from halls import pave
from age1 import portico
BRASS, GUNM, REDB, GLAS, GLAS2, IRONW, PUTZ, KALK = 0xc99a3e, 0x4a4f57, 0xa5523c, 0xa9d6e4, 0x7fb6cc, 0xe4e8ea, 0xeadfc8, 0xcfc6b4
# ---------- Truppen ----------
def u_guard(k):                                                         # Gardist: hohe Fellmütze, gekreuzte Riemen, lange Rockschöße
    w = 1.12; torso(k, robe=True, belt=CREAM, w=w); k.box(GOLD, (0, .222, .094), (.04, .035, .014), b=0); buttons(k, .03, .262, 3, .09, w=.013); [strap(k, s, CREAM, .036, f=w, o=.002 + .002 * s) for s in (1, -1)]; k.cyl(GOLD, (0, .408, 0), .068, .03, 8, .84)
    for q in (1, -1): k.ball(GOLD, (q * SX * 1.16, .405, 0), (.062, .03, .064), 0, 0, (0, 0, 0)); [k.rod(GOLD, (q * (SX * 1.16 + .03), .4, z), (q * (SX * 1.16 + .045), .36, z), .011, 3) for z in (-.03, .0, .03)]; k.box(CREAM, (q * .075, .06, .112), (.05, .1, .012), (-.2, q * .4, 0), b=0)
    head(k, SK, hairs=False); k.ball(0x4a2f1c, (0, .5, -.03), (.076, .05, .06), 0, 0, (0, 0, 0)); k.box(0x4a2f1c, (0, .487, .08), (.1, .02, .018), b=0)
    rev(k, [(.1, .53), (.118, .56), (.124, .68), (.112, .78), (.07, .835), (0, .848)], 0x2c2528, 9, jit=.1); k.add([(-.06, .555, .118), (.06, .555, .118), (.055, .63, .132), (0, .665, .134), (-.055, .63, .132)], [(0, 1, 2, 3, 4)], GOLD); k.box(0x1d1a1c, (0, .535, .1), (.12, .014, .06), (.3, 0, 0), b=0); k.tube(GOLD, [(-.1, .545, .05), (-.06, .505, .075), (.06, .505, .075), (.1, .545, .05)], .009, 3)
    k.tube(T, [(.11, .6, .0), (.15, .7, -.01), (.145, .8, -.01)], [.026, .036, .014], 5, 't')
    k.box(LEA2, (0, .24, -.125), (.15, .15, .07), b=0); k.rod(T, (-.1, .42, -.125), (.1, .42, -.125), .04, 6, m='t'); k.box(LEA2, (-.145, .14, -.02), (.05, .08, .1), b=0); bootlegs(k, CREAM, 0x24201f, 0x24201f)
    arms(k, lambda k: gunR(k, lambda k, p: musket(k, p, .6, .018, bay=True, brass=GOLD), fist=CREAM, w=1.1), lambda k: gunL(k, fist=CREAM, w=1.1), w=1.08)
def repeater(k, p, L=.6):
    """Repetiergewehr: Messingkasten, Bügelhebel, Röhrenmagazin unter dem Lauf"""
    with k.at(p):
        plate(k, [(-.2, .004), (-.06, .018), (-.03, .018), (-.03, -.02), (-.06, -.022), (-.195, -.066)], .032, 0x6a4020); plate(k, [(-.035, .034), (.09, .034), (.09, -.026), (-.035, -.024)], .038, BRASS); plate(k, [(.09, .018), (L * .62, .016), (L * .62, -.014), (.09, -.02)], .034, 0x6a4020); k.rod(GUNM, (0, .026, .08), (0, .026, L), .0155, 6, .95); k.rod(GUNM, (0, .0, .1), (0, .0, L * .9), .012, 5); k.box(BRASS, (0, -.014, L * .6), (.04, .05, .018), b=0)
        k.tube(GUNM, [(0, -.024, .06), (0, -.07, .035), (0, -.07, -.03), (0, -.03, -.04)], .008, 3); k.box(BRASS, (0, -.07, -.196), (.036, .074, .012), b=0); k.box(GUNM, (0, .045, .03), (.014, .02, .03), b=0); k.box(GUNM, (0, .038, L * .96), (.008, .018, .02), b=0)
def u_rep(k):                                                           # Repetierschütze: langer Feldmantel, Schirmmütze, Patronengurt
    M_ = 0x5a6470; rev(k, [(.155, .055), (.135, .13), (.102, .225)], M_, 9, p=(0, 0, 0)); k.cyl(M_, (0, .222, 0), .1, .18, 8, .95, sq=.78); k.cyl(M_, (0, .4, 0), .098, .035, 8, .55, sq=.78); k.cyl(0x6a4020, (0, .212, 0), .108, .036, 8, sq=.8); k.box(BRASS, (0, .212, .088), (.04, .036, .012), b=0)
    k.box(T, (0, .06, .118), (.05, .165, .012), (-.17, 0, 0), b=0, m='t'); k.cyl(T, (0, .402, 0), .072, .045, 8, .9, m='t'); [k.box(T, (q * .094, .392, 0), (.07, .022, .075), (0, 0, -q * .25), b=0, m='t') for q in (1, -1)]; buttons(k, .032, .262, 3, .082, BRASS, w=.01)
    strap(k, 1, 0x6a4020, .05); [k.box(BRASS, (x, y, .088), (.018, .034, .016), (0, 0, .75), b=0) for x, y in ((-.062, .378), (-.036, .346), (-.01, .314), (.016, .282), (.042, .25))]
    head(k, SK, 0x6b4226, hairs=False); k.ball(0x6b4226, (0, .505, -.03), (.08, .06, .062), 0, 0, (0, 0, 0)); k.box(0x6b4226, (0, .49, .08), (.07, .016, .016), b=0); rev(k, [(.094, .545), (.09, .62), (.1, .635), (.06, .65), (0, .652)], T, 9, m='t'); k.cyl(0x2a2624, (0, .54, 0), .097, .022, 9); k.box(0x2a2624, (0, .54, .1), (.12, .012, .06), (.35, 0, 0), b=0); k.ball(BRASS, (0, .59, .094), .016, 0)
    k.rod(0x8c7a5a, (-.11, .425, -.115), (.11, .425, -.115), .042, 6); [k.cyl(0x6a4020, (q * .07, .425, -.115), .046, .016, 6, 1, (0, 0, PI / 2)) for q in (1, -1)]; k.box(0x6a4a30, (0, .24, -.115), (.16, .16, .06), b=0); k.box(0x6a4020, (.12, .14, .02), (.05, .075, .09), b=0); bootlegs(k, 0x6f675a, 0x4a3222)
    arms(k, lambda k: gunR(k, repeater, M_, 'v', fist=SK), lambda k: gunL(k, M_, 'v', fist=SK, z=.22))
def u_cuir(k):                                                          # Kürassier: blanker Brustpanzer, Helm mit Rossschweif, Pallasch, goldgesäumte Schabracke
    steed(k, 0x3a2c28, 0x17120f, 'saddle'); [k.add([(s * .152, .33, -.175), (s * .163, .33, .125), (s * .162, .362, .125), (s * .151, .362, -.175)], [(1, 0, 3, 2) if s > 0 else (0, 1, 2, 3)], GOLD) for s in (1, -1)]; [k.ball(GOLD, (s * .163, .43, -.1), .026, 0) for s in (1, -1)]; k.rod(T, (-.1, .575, -.2), (.1, .575, -.2), .048, 6, m='t');
    def body(k):
        torso(k, belt=LEA2, chest=STL, trim=GOLD); k.box(T, (0, .238, .081), (.09, .17, .02), b=0, m='t'); [k.ball(GOLD, (q * .05, .37, .086), .014, 0) for q in (1, -1)]; [(k.ball(STL, (q * SX * 1.1, .41, 0), (.07, .046, .07), 0, 0, (0, 0, 0)), k.box(GOLD, (q * .085, .418, 0), (.05, .016, .13), b=0)) for q in (1, -1)]
        head(k, SK, hairs=False); rev(k, [(.1, .525), (.101, .57), (.078, .63), (0, .66)], STL, 9); k.cyl(GOLD, (0, .52, -.002), .105, .024, 9); k.box(STL, (0, .53, .1), (.11, .014, .055), (.35, 0, 0), b=0); plate(k, [(.085, .62), (.06, .715), (-.05, .735), (-.1, .64), (0, .62)], .026, GOLD); k.tube(0x1d1512, [(0, .72, -.02), (0, .735, -.12), (0, .6, -.2), (0, .4, -.185)], [.032, .05, .046, .014], 5); k.tube(T, [(-.1, .57, .01), (-.135, .68, .0), (-.125, .77, -.01)], [.022, .032, .012], 4, 't'); k.box(GOLD, (0, .575, .1), (.05, .05, .012), b=0)
    rider(k, body, lambda k, H: swordw(k, H, .62, .042, ang=.35), none, T, 't', SK, CREAM, 0x211b19, CREAM)
def s_how(k):                                                           # Haubitze: kurzes weites Rohr, steil gestellt, Kastenlafette, Protze mit Granaten
    k.ao = .3
    for s in (1, -1): V = [(.2, .5), (.34, .4), (.28, .26), (-.16, .18), (-.66, .02), (-.7, .1), (-.2, .42), (-.02, .52)]; n = len(V); k.add([(s * .13 + d * .028, y, z) for d in (1, -1) for z, y in V], [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, n + i, n + (i + 1) % n, (i + 1) % n)[::-1] for i in range(n)], 0x6d7a5a); [k.box(GUNM, (s * .162, y, z), (.014, .05, .13), (r, 0, 0), b=0) for z, y, r in ((.2, .36, 0), (-.12, .25, .3), (-.45, .12, .35))]
    k.box(0x6d7a5a, (0, .04, -.62), (.28, .08, .1), b=0); k.cyl(IRON, (0, .05, -.74), .05, .03, 6); k.rod(IRON, (-.32, .24, .08), (.32, .24, .08), .028, 6); [k.box(GUNM, (s * .13, .5, .1), (.075, .035, .13), b=0) for s in (1, -1)]; k.rod(BRASS, (.17, .34, -.06), (.27, .34, -.06), .012, 4); k.cyl(BRASS, (.27, .34, -.06), .06, .016, 8, 1, (0, 0, -PI / 2))
    with k.part('ram', (0, .54, .1)):                                   # weites Rohr steigt um rund 35 Grad
        rx = -.62; lathe(k, [(0, -.3), (.09, -.29), (.105, -.2), (.15, -.16), (.16, -.05), (.15, .34), (.182, .37), (.185, .42), (.165, .44), (.112, .44)], 0x5a5f66, 10, (0, 0, 0), rx); lathe(k, [(.112, .44), (.112, .24), (0, .23)], 0x14110f, 10, (0, 0, 0), rx, jit=0)
        with k.at((0, 0, 0), 0, 1, rx): [k.cyl(BRASS, (0, 0, z), r, w, 10, 1, (PI / 2, 0, 0)) for z, r, w in ((-.18, .16, .035), (.2, .164, .035))]; k.cyl(T, (0, 0, .03), .168, .11, 10, 1, (PI / 2, 0, 0), m='t'); k.ball(GUNM, (0, 0, -.33), .045, 0); [k.tube(BRASS, [(q * .05, .145, -.05), (q * .05, .2, .03), (q * .05, .145, .11)], .012, 3) for q in (1, -1)]
    [two(k, [(s * .165, .5, .18), (s * .165, .47, -.1), (s * .175, .3, -.16), (s * .18, .22, .0), (s * .175, .3, .2)], [(0, 1, 2, 3, 4)], T, 't') for s in (1, -1)]; [spoked(k, i, (s * .28, .24, .08), .24, .06, 10, 0x6d7a5a, 6) for i, s in enumerate((1, -1))]; mast(k, (-.02, .1, -.64), .68, .36, .25)
    k.box(0x6d7a5a, (.6, .0, -.18), (.3, .2, .42), b=.02); k.box(GUNM, (.6, .1, -.18), (.31, .025, .43), b=0); [(k.ball(GUNM, (.53 + .14 * (i % 2), .235, -.31 + .13 * (i // 2)), .06, 1, 0), k.cyl(BRASS, (.53 + .14 * (i % 2), .285, -.31 + .13 * (i // 2)), .018, .02, 5)) for i in range(6)]
    mate(k, (.36, 0, -.42), -.5, (.03, .3, .15), (-.05, .3, .16), hat='kettle', skin=SK, s=1.08, hold=lambda q: (q.ball(GUNM, (-.01, .31, .2), .062, 1, 0), q.cyl(BRASS, (-.01, .365, .2), .018, .02, 5))); mate(k, (-.5, 0, -.3), .25, (.09, .33, .14), (-.08, .46, .08), hat='cap', skin=SK2, beard=0x3a2418, s=1.08, hold=lambda q: q.rod(BRASS, (-.08, .46, .06), (-.08, .47, .2), .018, 5))
def s_gat(k):                                                           # Drehkanone: Bündel aus sechs Läufen hinter dem Schutzschild, Kurbel, Trichter, Munitionskästen
    k.ao = .3; [k.beam(0x556070, (s * .09, .34, .12), (s * .05, .05, -.7), .05, .08, 0) for s in (1, -1)]; k.box(0x556070, (0, .02, -.68), (.18, .07, .12), b=0); k.cyl(IRON, (0, .05, -.77), .045, .03, 6); k.rod(IRON, (-.31, .23, .08), (.31, .23, .08), .026, 6); k.box(0x556070, (0, .24, .04), (.22, .16, .26), b=0)
    k.box(BRASS, (0, .42, -.06), (.2, .2, .3), b=.025); k.cyl(GUNM, (0, .52, .08), .115, .05, 10, 1, (PI / 2, 0, 0)); k.cyl(BRASS, (0, .52, -.24), .085, .05, 10, 1, (PI / 2, 0, 0)); k.box(GUNM, (0, .62, -.04), (.09, .18, .11), (0, 0, .0), b=0); k.box(BRASS, (0, .79, -.04), (.11, .03, .13), b=0); k.tube(GUNM, [(.1, .5, -.12), (.2, .5, -.12), (.2, .4, -.12), (.27, .4, -.12)], .014, 4); k.rod(WOOD2, (.25, .4, -.12), (.34, .4, -.12), .022, 5)
    with k.part('sails', (0, .52, .12)):                                # dreht sich um die Laufrichtung
        [k.rod(0x5f656e, (math.sin(a) * .062, math.cos(a) * .062, 0), (math.sin(a) * .062, math.cos(a) * .062, .74), .025, 6) for a in [i / 6 * TAU for i in range(6)]]; k.rod(GUNM, (0, 0, -.02), (0, 0, .7), .03, 6); [k.cyl(BRASS if z < .6 else GUNM, (0, 0, z), .098, .035, 6, 1, (PI / 2, 0, 0), ph=PI / 6) for z in (.0, .3, .66)]; [k.cyl(0x14110f, (math.sin(a) * .062, math.cos(a) * .062, .737), .015, .006, 5, 1, (PI / 2, 0, 0)) for a in [i / 6 * TAU for i in range(6)]]
    for s in (1, -1): fq(k, [(s * .09, .3, .2), (s * .38, .34, .14), (s * .36, .8, .06), (s * .09, .84, .14)], (0, 0, 1), T, 't'); fq(k, [(s * .09, .3, .19), (s * .38, .34, .13), (s * .36, .8, .05), (s * .09, .84, .13)], (0, 0, -1), 0x5f656e); k.tube(BRASS, [(s * .09, .3, .2), (s * .38, .34, .14), (s * .36, .8, .06), (s * .09, .84, .14)], .012, 3)
    fq(k, [(-.09, .64, .18), (.09, .64, .18), (.09, .84, .14), (-.09, .84, .14)], (0, 0, 1), T, 't'); fq(k, [(-.09, .64, .17), (.09, .64, .17), (.09, .84, .13), (-.09, .84, .13)], (0, 0, -1), 0x5f656e)
    [spoked(k, i, (s * .27, .23, .08), .23, .05, 10, 0x556070, 7) for i, s in enumerate((1, -1))]; [(k.box(0x6d7a5a, (x, y, z), (.2, .15, .28), (0, r, 0), b=.015), k.box(BRASS, (x, y + .15, z), (.14, .012, .2), (0, r, 0), b=0)) for x, y, z, r in ((-.62, 0, -.3, .1), (-.62, .155, -.28, -.1), (-.6, 0, .05, .3))]; mast(k, (.04, .08, -.68), .62, .32, .22)
    mate(k, (.36, 0, -.3), -.35, (-.02, .33, .17), (-.12, .28, .12), hat='cap', skin=SK, s=1.08); mate(k, (-.33, 0, -.36), .25, (.12, .42, .18), (-.06, .34, .14), hat='kettle', skin=SK2, beard=0x3a2418, s=1.08, hold=lambda q: q.box(BRASS, (.05, .4, .19), (.07, .14, .05), b=0))
def ship_iron(k):                                                       # Panzerdampfer: genieteter Eisenrumpf, Schaufelräder, Schornstein, vier Rohre je Seite, Drehturm am Bug
    h = Hull(4.7, lambda u: .74 * (1 - .96 * max(0, u) ** 3.2) * (1 - .3 * max(0, -u) ** 2.4), lambda u: .58 + .1 * u * u, lambda u: -.36 + .2 * max(0, u) ** 3 + .12 * max(0, -u) ** 3, .4, (-.22, .1)); DK = .44; PL = (0x5a626c, 0x4c545e, 0x3e454e)
    U_ = [-1, -.86, -.72, -.58, -.44, -.3, -.15, 0, .15, .3, .44, .58, .72, .86, 1]; shell(k, h, lambda j, i: (T, 't') if j == 0 else (PL[(i + j) % 3] if j < 3 else 0x8a3f30, 'v'), us=U_, m=4, deck=DK, th=.06, lap=.018, strips=6, rail=0x2f343b, rh=.035, ends=(0x4c545e, None)); stem(k, h, 1, 0x2f343b, r=.06, up=.02); stem(k, h, -1, 0x2f343b, r=.05, up=.02)
    for s in (1, -1):                                                   # Nietreihen und Gürtelpanzer
        for i in range(len(U_) - 1):
            u = (U_[i] + U_[i + 1]) / 2
            for y in (.34, .1): x, _, z = h.q(u, y, .02); k.box(0x8a929c, (s * x, y, z), (.02, .03, .03), b=0)
    for s in (1, -1):                                                   # Radkasten mit Schaufelrad
        X = .74;
        with k.part(f'wheel{0 if s > 0 else 1}', (s * (X + .2), .2, -.08)):
            for a in [i / 10 * TAU for i in range(10)]: k.box(0xa8482f, (0, math.cos(a) * .5 - .05, math.sin(a) * .5), (.3, .13, .04), (a, 0, 0), b=0); k.rod(0x2f343b, (.1, 0, 0), (.1, math.cos(a) * .52, math.sin(a) * .52), .014, 4); k.rod(0x2f343b, (-.1, 0, 0), (-.1, math.cos(a) * .52, math.sin(a) * .52), .014, 4)
            k.rod(0x2f343b, (-.16, 0, 0), (.16, 0, 0), .05, 7)
        N = 9
        for i in range(N):                                              # Kasten: halbrunder Mantel in Volksfarbe, außen Fächer aus Leisten
            a, b = PI * i / N, PI * (i + 1) / N; P = lambda q, r, x: (s * x, .24 + math.sin(q) * r, -.08 + math.cos(q) * r); fq(k, [P(a, .58, X - .0), P(b, .58, X), P(b, .58, X + .38), P(a, .58, X + .38)], (0, math.sin((a + b) / 2), math.cos((a + b) / 2)), T if i % 2 else 0x59616b, 't' if i % 2 else 'v'); fq(k, [P(a, .58, X + .381), P(b, .58, X + .381), P(b, .3, X + .381), P(a, .3, X + .381)], (s, 0, 0), IRONW if i % 2 == 0 else T, 'v' if i % 2 == 0 else 't'); k.tube(BRASS, [P(a, .585, X + .385), P(b, .585, X + .385)], .022, 4)
        k.cyl(BRASS, (s * (X + .375), .24, -.08), .13, .03, 10, 1, (0, 0, -s * PI / 2)); k.box(0x2f343b, (s * (X + .19), .2, -.08), (.4, .05, 1.24), b=0)
    for s in (1, -1):
        for z in (-1.62, -1.14, .92, 1.36):                             # vier schwere Rohre je Seite
            x = h.x(z / h.L, .36); k.box(0x14110f, (s * (x - .012), .25, z), (.07, .21, .24), b=0); k.box(T, (s * (x + .06), .49, z), (.15, .02, .24), (0, 0, -s * .5), b=0, m='t')
            lathe(k, [(.09, -.05), (.075, .2), (.1, .24), (.098, .3), (.058, .3)], GUNM, 8, (s * x, .36, z), 0, s * PI / 2); k.cyl(0x0f0d0c, (s * (x + .3), .36, z), .058, .004, 8, 1, (0, 0, -s * PI / 2))
    k.box(0x59616b, (0, DK, -.42), (.86, .34, 1.5), b=.04); k.box(T, (0, DK + .34, -.42), (.92, .03, 1.56), b=0, m='t'); [k.cyl(BRASS, (s * .435, DK + .2, z), .05, .02, 8, 1, (0, 0, -s * PI / 2)) for s in (1, -1) for z in (-1.0, -.7, -.4, -.1, .18)]; [k.cyl(GLOW, (s * .445, DK + .2, z), .034, .02, 8, 1, (0, 0, -s * PI / 2), m='g') for s in (1, -1) for z in (-1.0, -.7, -.4, -.1, .18)]
    k.box(IRONW, (0, DK + .37, -.95), (.62, .34, .46), b=.02); [k.box(GLAS, (x, DK + .5, -.715), (.15, .14, .02), b=0) for x in (-.2, 0, .2)]; k.box(0x2f343b, (0, DK + .71, -.95), (.74, .04, .58), b=0); [rail(k, (s * .42, DK + .36, -.6), (s * .42, DK + .36, .34), BRASS, .2, 5) for s in (1, -1)]; k.cyl(0x59616b, (.22, DK + .36, .12), .06, .2, 7); k.cyl(BRASS, (.22, DK + .54, .12), .09, .08, 7, .6, (.9, 0, 0))
    with k.part('mast', (0, DK + .3, -.2)):                             # Schornstein und Mast: klappen unter Brücken um
        rev(k, [(.2, .0), (.17, .1), (.16, 1.16), (.2, 1.2), (.2, 1.3), (.13, 1.3)], 0x2b2f35, 12); k.cyl(T, (0, .66, 0), .172, .26, 12, m='t'); [k.cyl(BRASS, (0, y, 0), .18, .03, 12) for y in (.63, .92)]; k.cyl(0x0f0d0c, (0, 1.28, 0), .14, .01, 12); k.rod(WOOD, (0, -.2, 1.5), (0, 1.85, 1.5), .04, 6, .6); k.rod(WOOD2, (-.4, 1.3, 1.5), (.4, 1.3, 1.5), .02, 5); flag(k, (0, 1.75, 1.5), .62, .26, 'swallow', -PI / 2 + .35); k.cyl(WOOD2, (0, 1.05, 1.5), .06, .1, 7, 1.8); [ropeline(k, [(0, 1.25, 1.5), (q * .5, .0, 1.2)], .01) for q in (1, -1)]; ropeline(k, [(0, 1.5, 1.5), (0, 1.22, .18)], .01)
    k.cyl(0x59616b, (0, DK, 1.02), .34, .24, 12, .94); k.cyl(T, (0, DK + .23, 1.02), .33, .03, 12, .9, m='t'); k.box(0x14110f, (0, DK + .06, 1.32), (.16, .14, .06), b=0); lathe(k, [(.085, 0), (.07, .34), (.094, .38), (.09, .44), (.055, .44)], GUNM, 9, (0, DK + .13, 1.26), -.06); k.cyl(0x0f0d0c, (0, DK + .157, 1.7), .055, .004, 8, 1, (PI / 2 - .06, 0, 0))
    zs = h.z(-1, .5); k.box(0x3e454e, (0, -.3, zs - .04), (.05, .8, .24), b=0); k.box(BRASS, (0, .42, zs - .005), (.5, .1, .03), b=0); ball_pile(k, (-.3, DK, 1.6), .05); k.cyl(0x2f343b, (.24, DK, 1.62), .06, .1, 7)
    mate(k, (0, DK + .36, -.45), 0, (.1, .28, .14), (-.1, .28, .14), hat='cap', skin=SK, beard=0x3a2418, coat=T, hold=lambda q: (q.cyl(WOOD2, (0, .24, .22), .13, .02, 8, 1, (PI / 2, 0, 0)), q.rod(WOOD, (0, 0, .24), (0, .24, .24), .025, 5))); mate(k, (.36, DK, 1.5), .4, (.04, .3, .16), (-.1, .3, .08), hat='scarf', skin=SK); mate(k, (-.36, DK, .72), -PI / 2, (.07, .26, .2), (-.07, .3, .18), hat='kettle', sl=(CREAM, 'v'))
# ---------- Bauteile der späten Zeit (auch für die Anbauten in annex.py) ----------
def lampe(k, p, h=1.15, c=0x2f343b, s=1.):
    """Straßenlaterne aus Gusseisen mit leuchtendem Glas"""
    with k.at(p, 0, s): k.cyl(c, (0, 0, 0), .075, .1, 7, .7); k.rod(c, (0, .08, 0), (0, h, 0), .028, 6, .8); k.cyl(c, (0, h * .55, 0), .045, .04, 6); k.cyl(c, (0, h, 0), .055, .04, 6, 1.5); k.cyl(GLOW, (0, h + .035, 0), .062, .13, 6, 1.35, m='g'); k.cone(c, (0, h + .165, 0), .12, .09, 6); k.ball(c, (0, h + .27, 0), .022, 0)
def wandlampe(k, p, ry=0, s=1.):
    with k.at(p, ry, s): k.tube(0x2f343b, [(0, -.06, 0), (0, .06, .1), (0, .02, .17)], .014, 4); k.cyl(GLOW, (0, -.13, .17), .035, .11, 6, 1.3, m='g'); k.cone(0x2f343b, (0, -.02, .17), .07, .06, 6)
def uhr(k, p, r=.3, ry=0, rim=GOLD):
    """Zifferblatt mit Zeigern, Fläche nach +z"""
    with k.at(p, ry):
        k.cyl(rim, (0, 0, -.02), r * 1.16, .06, 16, 1, (PI / 2, 0, 0)); k.cyl(0xfff3d2, (0, 0, .025), r, .025, 16, 1, (PI / 2, 0, 0), m='g'); [k.box(DARK, (math.sin(a) * r * .84, math.cos(a) * r * .84 - r * .06, .055), (r * .07, r * .12, .012), b=0) for a in [i / 4 * TAU for i in range(4)]]
        k.beam(DARK, (0, -r * .1, .062), (0, r * .72, .062), r * .09, .014, 0); k.beam(DARK, (-r * .05, 0, .07), (r * .48, -r * .22, .07), r * .11, .014, 0); k.ball(rim, (0, 0, .07), r * .1, 0)
def zahnrad(k, p, r=.3, ry=0, c=BRASS, c2=None, n=8, t=.08):
    with k.at(p, ry): k.cyl(c, (0, 0, 0), r * .82, t, 14, 1, (PI / 2, 0, 0)); [k.beam(c, (math.sin(a) * r * .72, math.cos(a) * r * .72, t / 2), (math.sin(a) * r * 1.06, math.cos(a) * r * 1.06, t / 2), r * .28, t * .98, 0) for a in [i / n * TAU for i in range(n)]]; k.cyl(c2 or T, (0, 0, t * .5), r * .5, t * .62, 12, 1, (PI / 2, 0, 0), m='v' if c2 else 't'); k.cyl(c, (0, 0, t * .9), r * .18, t * .4, 8, 1, (PI / 2, 0, 0))
def fenster(k, p, ry=0, w=.26, h=.5, c=0xf6f1e6, lit=True, arch=False, n=3):
    """Hohes Sprossenfenster mit heller Einfassung und Verdachung"""
    with k.at(p, ry):
        k.box(c, (0, -.04, 0), (w + .1, h + .09, .05), b=0); k.box(GLOW if lit else GLAS, (0, .01, .02), (w, h, .02), b=0, m='g' if lit else 'v'); k.box(c, (0, .01, .032), (.022, h, .02), b=0); [k.box(c, (0, h * (i + 1) / n, .032), (w, .02, .02), b=0) for i in range(n - 1)]; k.box(tint(c, .92), (0, -.075, .035), (w + .18, .045, .12), b=0)
        if arch: k.cyl(c, (0, h + .04, -.015), w / 2 + .06, .06, 8, 1, (PI / 2, 0, 0))
        else: k.box(c, (0, h + .05, .03), (w + .2, .05, .12), b=0)
def gesims(k, p, w, d, c=0xe2d8c2, h=.1, band=False):
    """Umlaufendes Gesims, zweistufig; band = Streifen in Volksfarbe darunter"""
    with k.at(p):
        k.box(tint(c, .93), (0, 0, 0), (w + .08, h * .5, d + .08), b=0); k.box(c, (0, h * .5, 0), (w + .18, h * .5, d + .18), b=0)
        if band: k.box(T, (0, -.1, 0), (w + .03, .1, d + .03), b=0, m='t')
def balkon(k, p, ry=0, w=.8, d=.26, c=0xefe6d4, tuch=True, eisen=0x2f343b):
    """Balkon auf Konsolen, Eisengeländer, Tuch in Volksfarbe"""
    with k.at(p, ry):
        k.box(c, (0, 0, d / 2), (w, .06, d), b=0); [k.box(tint(c, .88), (s * w * .36, -.13, d * .3), (.07, .14, d * .55), (.35, 0, 0), b=0) for s in (1, -1)]; [k.rod(eisen, a, b, .016, 4) for a, b in (((-w / 2, .3, d), (w / 2, .3, d)), ((-w / 2, .3, 0), (-w / 2, .3, d)), ((w / 2, .3, 0), (w / 2, .3, d)))]; n = max(3, round(w / .13)); [k.box(eisen, (-w / 2 + w * i / n, .05, d), (.014, .25, .014), b=0) for i in range(n + 1)]
        if tuch: V = [(-w * .3, .31, d + .02), (w * .3, .31, d + .02), (w * .3, -.04, d + .03), (0, -.16, d + .03), (-w * .3, -.04, d + .03)]; k.add(V, [(0, 4, 3, 2, 1), (1, 2, 3, 4, 0)], T, 't', jit=0); k.box(GOLD, (0, .06, d + .035), (.1, .1, .012), (0, 0, PI / 4), b=0)
def schlot(k, p, h=2.2, r=.17, c=REDB, n=10, rauch=True, band=0xe6d8bc):
    """Schlanker Ziegelschornstein auf Sockel, heller Ring, offener Kopf"""
    with k.at(p):
        k.box(tint(c, .9), (0, 0, 0), (r * 2.7, h * .2, r * 2.7), b=0); k.box(band, (0, h * .2, 0), (r * 2.9, .06, r * 2.9), b=0); rev(k, [(r * 1.12, h * .2 + .05), (r * .78, h * .9), (r * .98, h * .93), (r * 1.02, h), (r * .62, h), (r * .6, h * .95)], c, n, jit=.06); k.cyl(band, (0, h * .78, 0), r * .9, .07, n); k.cyl(0x17120f, (0, h * .95, 0), r * .62, .01, n)
        for i in range(max(3, int(h / .28))): y = h * .24 + i * .28; a = i * 2.4; y < h * .72 and k.box(mix(c, 0xd08a6a, k.R()), (math.sin(a) * r * .97 * (1 - .3 * y / h), y, math.cos(a) * r * .97 * (1 - .3 * y / h)), (.12, .06, .05), (0, a, 0), b=0)
        rauch and k.mark('smoke', (0, h + .06, 0))
def tank(k, p, h=1.3, r=.42, c=WOOD2, dach=0x4c545e, ry=.4):
    """Wasserturm: Fass mit Eisenreifen auf Stützen"""
    with k.at(p, ry):
        for sx in (1, -1):
            for sz in (1, -1): k.beam(0x4c545e, (sx * r * .9, 0, sz * r * .9), (sx * r * .66, h, sz * r * .66), .06, .06, 0)
        for q in range(4):
            with k.at((0, 0, 0), q * PI / 2): k.beam(0x4c545e, (-r * .88, .12, r * .88), (r * .74, h * .8, r * .74), .03, .03, 0)
        k.cyl(0x4c545e, (0, h - .04, 0), r * 1.08, .07, 12); k.cyl(c, (0, h + .03, 0), r, r * 1.5, 12, .95, jit=.1); [k.cyl(0x3b424a, (0, h + .03 + r * 1.5 * f, 0), r * 1.03 * (1 - .05 * f), .04, 12) for f in (.12, .48, .84)]; k.cone(dach, (0, h + .03 + r * 1.5, 0), r * 1.14, r * .55, 12); k.rod(0x4c545e, (0, 0, 0), (0, h, 0), .045, 6); k.cyl(T, (0, h + .03 + r * .86, 0), r * .995, r * .3, 12, .985, m='t')
def glasdach(k, p, w, d, h, n=6, ry=0, c=IRONW, g=GLAS):
    """Satteldach aus Glas und Eisen, First entlang x"""
    with k.at(p, ry):
        for s in (1, -1):
            for i in range(n): x0, x1 = -w / 2 + w * i / n, -w / 2 + w * (i + 1) / n; fq(k, [(x0, 0, s * d / 2), (x1, 0, s * d / 2), (x1, h, 0), (x0, h, 0)], (0, d, s * h), mix(g, GLAS2, k.R()), jit=.03)
            [k.beam(c, (-w / 2 + w * i / n, .0, s * d / 2), (-w / 2 + w * i / n, h + .01, 0), .035, .045, 0) for i in range(n + 1)]; k.beam(c, (-w / 2, h * .5, s * d / 4), (w / 2, h * .5, s * d / 4), .03, .04, 0)
        for x in (-w / 2, w / 2): k.add([(x, 0, -d / 2), (x, 0, d / 2), (x, h, 0)], [(0, 1, 2), (2, 1, 0)], g, jit=0)
        k.box(c, (0, h - .01, 0), (w + .06, .06, .08), b=0)
def saegedach(k, p, w, d, h, n=3, c=0x5f6a76, ry=0):
    """Sheddach: n Zähne entlang x, Glas nach −x"""
    with k.at(p, ry):
        t = w / n
        for i in range(n):
            x = -w / 2 + t * i; fq(k, [(x, h, -d / 2), (x, h, d / 2), (x + t, 0, d / 2), (x + t, 0, -d / 2)], (h, t, 0), c, jit=0); m = max(3, round(d / .4)); L = math.hypot(t, h); a = math.atan2(h, t)
            for j in range(m):
                for q in range(3): f = (q + .5) / 3; tile_(k, mix(c, tint(c, 1.25), k.R()), (x + t * f, h * (1 - f) + .012, -d / 2 + d * (j + .5) / m), L / 3 * 1.12, d / m * .95, -a)
            fq(k, [(x, 0, d / 2), (x, 0, -d / 2), (x, h, -d / 2), (x, h, d / 2)], (-1, 0, 0), GLAS); [k.box(IRONW, (x - .01, 0, -d / 2 + d * j / m), (.04, h, .035), b=0) for j in range(m + 1)]; k.box(IRONW, (x, h - .03, 0), (.07, .06, d + .06), b=0)
            for s in (1, -1): k.add([(x, 0, s * d / 2), (x + t, 0, s * d / 2), (x, h, s * d / 2)], [(0, 1, 2) if s > 0 else (2, 1, 0)], REDB)
def tile_(k, c, p, l, w, a):
    with k.at(p, 0, 1, 0, a): k.box(c, (0, 0, 0), (l, .035, w), b=0)
def ziegelbau(k, p, w, h, d, c=REDB, n=30, pf=True):
    """Ziegelbau mit hellem Sockel, Eckpfeilern und Gesims"""
    masonry(k, p, w, h, d, c, n, quoin=False)
    with k.at(p):
        k.box(KALK, (0, 0, 0), (w + .06, .14, d + .06), b=0); k.box(0xe6d8bc, (0, h - .1, 0), (w + .1, .1, d + .1), b=0)
        if pf: [k.box(tint(c, .88), (sx * w / 2, 0, sz * d / 2), (.17, h, .17), b=0) for sx in (1, -1) for sz in (1, -1)]
def putzbau(k, p, w, h, d, c=PUTZ, eck=KALK):
    """Verputzter Bau mit Sockel und Eckquadern"""
    with k.at(p):
        k.box(c, (0, 0, 0), (w, h, d), b=0); k.box(eck, (0, 0, 0), (w + .07, .18, d + .07), b=0); m = max(2, round(h / .24))
        for i in range(m):
            for sx in (1, -1):
                for sz in (1, -1): e = (i + (sx > 0)) % 2; k.box(mix(eck, 0xffffff, k.R(0, .3)), (sx * (w / 2 - .06), i * h / m, sz * (d / 2 - .06)), ((.2 if e else .13) + .02, h / m * .88, (.13 if e else .2) + .02), b=0)
# ---------- Große Werke: Aufstieg in die Kaiserzeit (4) und in die Dampfzeit (5) ----------
def work_4_0(k):                                                        # Reichsbank: Säulenfront, Goldkuppel, Waage auf dem Platz
    yard(k, 5.85, 5.85, 0xa8a08c); pave(k, (0, 0, 1.95), 5.4, 1.7, 0xd6cdb8, 0xbcb29c); M2 = 0xe9e2d2
    for s in (1, -1): putzbau(k, (s * 1.95, 0, -.95), 1.55, 1.75, 2.9, 0xf3ead6); gesims(k, (s * 1.95, 1.75, -.95), 1.55, 2.9, band=True); hip(k, (s * 1.95, 1.85, -.95), 1.7, 3.05, .62, 0x4f6f86, 0x5f86a0, 3); [fenster(k, (s * 1.95 + x, y, .51), 0, .26, .44) for x in (-.4, .4) for y in (.35, 1.1)]; [fenster(k, (s * 2.74, y, z), s * PI / 2, .26, .44) for z in (-1.8, -.95, -.1) for y in (.35, 1.1)]
    putzbau(k, (0, 0, -1.0), 2.5, 2.2, 3.0, M2); gesims(k, (0, 2.2, -1.0), 2.5, 3.0, band=True); portico(k, (0, 0, .35), 2.5, 1.75, 6, .75, 0xfaf6ea, .62, 0, 4, 'slate'); k.box(0x4a3020, (0, .28, .52), (.62, 1.15, .06), b=0); k.box(GOLD, (0, .3, .55), (.5, 1.05, .04), b=0); k.box(0x4a3020, (0, .3, .575), (.03, 1.05, .02), b=0)
    k.box(0x4f6f86, (0, 2.3, -1.0), (2.45, .03, 2.95), b=0); [k.box(mix(0x4f6f86, 0x6f94ac, k.R()), (x, 2.32, z), (.47, .035, .7), b=0) for x in (-.98, -.49, 0, .49, .98) for z in (-2.1, -1.37, -.63, .1)]; k.box(0xcfc5b0, (0, 2.3, -1.1), (2.0, .3, 2.0), b=0); k.cyl(0xfaf6ea, (0, 2.6, -1.1), .98, .62, 16); [k.box(GLOW, (math.sin(a) * .97, 2.72, -1.1 + math.cos(a) * .97), (.16, .36, .05), (0, a, 0), b=0, m='g') for a in [i / 8 * TAU for i in range(8)]]; [k.cyl(0xffffff, (math.sin(a) * 1.02, 2.6, -1.1 + math.cos(a) * 1.02), .05, .6, 6) for a in [(i + .5) / 8 * TAU for i in range(8)]]; k.cyl(0xfaf6ea, (0, 3.2, -1.1), 1.12, .12, 16); dome(k, (0, 3.3, -1.1), 1.02, .92, 0xe0b23e, 0xd09a30, 16, 4, None); k.cyl(0xfaf6ea, (0, 4.15, -1.1), .2, .26, 8); dome(k, (0, 4.4, -1.1), .23, .22, GOLD, None, 8, 2); mast(k, (0, 4.6, -1.1), .85, .8, .5)
    with k.at((0, 0, 2.35)): k.cyl(0xe9e2d2, (0, 0, 0), .42, .22, 12, .92); k.cyl(0xe9e2d2, (0, .22, 0), .26, .3, 10, .85); k.rod(GOLD, (0, .5, 0), (0, 1.45, 0), .05, 7); k.beam(GOLD, (-.55, 1.42, 0), (.55, 1.42, 0), .06, .05, 0); k.ball(GOLD, (0, 1.52, 0), .09, 1); [(k.rod(GOLD, (s * .52 + e * .13, 1.0, 0), (s * .52, 1.4, 0), .01, 3), k.cyl(GOLD, (s * .52, .95, 0), .1, .07, 9, 1.7)) for s in (1, -1) for e in (1, -1)]; [k.cyl(0xf2cf5a, (.52 + x, 1.0 + i * .03, z), .05, .025, 7) for i, (x, z) in enumerate(((0, .03), (.04, -.04), (-.05, 0)))]
    [lampe(k, (x, 0, z)) for x, z in ((-1.35, 2.6), (1.35, 2.6), (-2.65, 1.15), (2.65, 1.15))]
    for s in (1, -1):                                                   # Geldkutschen und Truhen
        with k.at((s * 1.95, 0, 1.9), s * .25): crate(k, (-.2, 0, 0), .34, .2, 0xd9b04a); k.box(0x5a3a24, (.28, 0, .05), (.42, .24, .28), b=.02); k.box(GOLD, (.28, .1, .05), (.43, .03, .29), b=0); k.box(0xf2cf5a, (.28, .24, .05), (.34, .05, .2), b=0)
    k.mark('spots', (0, 0, 1.6), PI)
def work_4_1(k):                                                        # Große Akademie: Dreiflügelbau mit Schieferdächern, Uhrtürmchen und Himmelsglobus
    yard(k, 5.85, 5.85, 0x9aa070); pave(k, (0, 0, 1.5), 2.2, 2.6, 0xd9cdb0, 0xc2b496); W_ = 0xf2dcb0
    putzbau(k, (0, 0, -1.85), 5.3, 1.9, 1.6, W_); gesims(k, (0, 1.9, -1.85), 5.3, 1.6, band=True); broof(k, 'slate', (0, 1.98, -1.85), 5.4, 1.7, .95, 1.6, .1)
    for s in (1, -1): putzbau(k, (s * 2.05, 0, .35), 1.2, 1.6, 2.9, W_); gesims(k, (s * 2.05, 1.6, .35), 1.2, 2.9, band=True); hip(k, (s * 2.05, 1.7, .35), 1.35, 3.05, .75, SLATE, 0x78869a, 4); [fenster(k, (s * 1.43, y, z), -s * PI / 2, .26, .42) for z in (-.5, .25, 1.0) for y in (.32, 1.0)]; [fenster(k, (s * 2.05 + x, y, 1.81), 0, .26, .42) for x in (-.26, .26) for y in (.32, 1.0)]; [fenster(k, (s * 2.66, y, z), s * PI / 2, .26, .42, lit=False) for z in (-.5, .35, 1.2) for y in (.32, 1.0)]
    [fenster(k, (x, y, -1.04), 0, .28, .5, arch=y > 1) for x in (-1.05, -.62, .62, 1.05) for y in (.35, 1.12)]
    for x in (-1.75, 1.75):                                             # Gauben
        for q in (-.55, .55):
            with k.at((x + q, 2.22, -1.2)): k.box(W_, (0, 0, 0), (.36, .42, .5), b=0); fenster(k, (0, .08, .25), 0, .17, .2, n=2); k.gablewall(0xfaf4e6, (0, .42, .2), .46, .2, .1); hip(k, (0, .42, -.05), .48, .6, .26, SLATE, 0x78869a, 2)
    putzbau(k, (0, 0, -1.5), 1.35, 2.9, 1.5, 0xf7e8c6); gesims(k, (0, 2.9, -1.5), 1.35, 1.5); uhr(k, (0, 2.42, -.74), .3); k.box(0x4a3020, (0, .12, -.74), (.5, .95, .05), b=0); balkon(k, (0, 1.35, -.75), 0, 1.0, .3); fenster(k, (0, 1.45, -.74), 0, .36, .48, arch=True); k.box(0xf7e8c6, (0, 3.0, -1.5), (.95, .65, .95), b=0); [k.box(0x2c2622, (math.sin(a) * .48, 3.1, -1.5 + math.cos(a) * .48), (.36, .42, .02), (0, a, 0), b=0) for a in (0, PI / 2, PI, -PI / 2)]; gesims(k, (0, 3.62, -1.5), .95, .95, c=0xcfc5b0, h=.08); hip(k, (0, 3.0, -1.5), 1.6, 1.75, .3, SLATE, 0x78869a, 2); dome(k, (0, 3.7, -1.5), .5, .62, VERDI, 0x4f8a76, 12, 4); mast(k, (0, 4.5, -1.5), .8, .75, .48)
    with k.at((0, 0, 1.35)):                                            # Himmelsglobus aus Messingringen
        k.cyl(0xe9e2d2, (0, 0, 0), .55, .16, 14, .94); k.cyl(0xe9e2d2, (0, .16, 0), .3, .3, 10, .8); k.ball(0x3f78a8, (0, 1.05, 0), .33, 2, 0); [k.ball(0x7fa85a, (math.sin(a) * .25, 1.05 + y, math.cos(a) * .25), (.14, .11, .14), 1, .1) for a, y in ((.3, .08), (1.8, -.06), (3.4, .12), (4.9, -.02))]
        for rx, rz, q in ((0, .4, .52), (PI / 2, .4, .5), (PI / 2, -.5, .54)):
            with k.at((0, 1.05, 0), 0, 1, rx, rz): k.tube(GOLD, [(math.sin(i / 16 * TAU) * q, math.cos(i / 16 * TAU) * q, 0) for i in range(17)], .025, 5)
        k.rod(GOLD, (0, .45, 0), (0, .6, 0), .05, 6); k.rod(GOLD, (-.28, .5, 0), (.28, 1.6, 0), .015, 4)
    [lampe(k, (s * 1.0, 0, 2.55)) for s in (1, -1)]; [(k.box(LEAF, (s * 1.18, 0, z), (.24, .2, .62), b=.04), k.ball(k.pick(FLOWERS), (s * 1.18, .24, z + .15), .05, 0), k.ball(k.pick(FLOWERS), (s * 1.18, .24, z - .15), .05, 0)) for s in (1, -1) for z in (.5, 1.3, 2.05)]
    [statue(k, (s * 2.05, 0, 2.45), .95) for s in (1, -1)]; k.mark('spots', (0, 0, 2.5), PI)
def work_4_2(k):                                                        # Sternfeste: fünfstrahlige Bastion mit Graben, Geschützen und Kasernenhof
    yard(k, 5.85, 5.85, 0x93a060); n = 5; P = []; c = 0xb2745a
    for i in range(n * 2): a = (i + 1) / (n * 2) * TAU; r = 2.72 if i % 2 == 0 else 1.75; P.append((math.sin(a) * r, math.cos(a) * r - .12))
    def wall(Q, y0, y1, f0, f1, c): k.add([(x * f0, y0, z * f0) for x, z in Q] + [(x * f1, y1, z * f1) for x, z in Q], [(i, (i + 1) % len(Q), len(Q) + (i + 1) % len(Q), len(Q) + i) for i in range(len(Q))], c, jit=.04)
    wall(P, .0, 1.0, 1.03, .96, c); wall(P, 1.0, 1.1, .985, .985, 0xe6d8bc); wall(P, 1.1, 1.36, .96, .95, c); k.add([(x * .95, 1.36, z * .95) for x, z in P] + [(x * .82, 1.36, z * .82) for x, z in P] + [(x * .8, 1.06, z * .8) for x, z in P] + [(0, 1.06, 0)], [(i, (i + 1) % 10, 10 + (i + 1) % 10, 10 + i) for i in range(10)], 0x7f9a4c); k.add([(x * .82, 1.36, z * .82) for x, z in P] + [(x * .8, 1.06, z * .8) for x, z in P], [(i, (i + 1) % 10, 10 + (i + 1) % 10, 10 + i) for i in range(10)], 0x9a6a52); k.add([(x * .81, 1.06, z * .81) for x, z in P] + [(0, 1.06, 0)], [(i, (i + 1) % 10, 10) for i in range(10)], 0xc9b88e)
    for i in range(10):                                                 # einzelne Ziegel und helle Kanten
        (x0, z0), (x1, z1) = P[i], P[(i + 1) % 10]; a = math.atan2(x1 - x0, z1 - z0) + PI / 2; k.beam(0xe6d8bc, (x0 * 1.03, 0, z0 * 1.03), (x0 * .965, 1.0, z0 * .965), .13, .13, 0)
        for _ in range(7): f, y = k.R(.1, .9), k.R(.05, .85); q = 1.034 - .07 * y; k.box(mix(c, 0xd8a284, k.R()), ((x0 + (x1 - x0) * f) * q, y, (z0 + (z1 - z0) * f) * q), (.2, .09, .05), (0, a, 0), b=0)
    for i in range(0, 10, 2):                                           # Geschütz auf jeder Spitze
        x, z = P[i]; a = math.atan2(x, z)
        with k.at((x * .68, 1.06, z * .68), a): k.box(WOOD2, (0, .0, -.06), (.2, .14, .42), b=0); [k.cyl(WOOD, (s * .13, .07, z_), .07, .05, 8, 1, (0, 0, PI / 2)) for s in (1, -1) for z_ in (.08, -.2)]; cannon(k, .085, .85, GUNM, BRASS, 8, .5, p=(0, .24, .0), rx=-.05, back=.35)
        mast(k, (x * .46, 1.06, z * .46), .85, .42, .28) if i % 4 == 0 else None; ball_pile(k, (x * .56 + .22, 1.06, z * .56), .045)
    putzbau(k, (0, 1.06, -.25), 1.7, .95, 1.15, 0xf0e2c2); gesims(k, (0, 2.01, -.25), 1.7, 1.15, band=True); hip(k, (0, 2.1, -.25), 1.85, 1.3, .62, 0xa8583c, 0xc0704c, 3); [fenster(k, (x, 1.32, .33), 0, .22, .38) for x in (-.55, .55)]; k.box(0x4a3020, (0, 1.06, .33), (.36, .62, .04), b=0); hang(k, (0, 1.96, .36), .4, .3); mast(k, (0, 2.6, -.25), 1.4, .95, .6); k.box(REDB, (.55, 2.2, -.45), (.17, .55, .17), b=0); [lampe(k, (s * .75, 1.06, .85), .75, s=.85) for s in (1, -1)]
    with k.at((0, 0, 1.55)): k.box(0xe6d8bc, (0, 0, 0), (.95, 1.5, .5), b=0); k.box(0x2b1c12, (0, 0, .25), (.5, .85, .03), b=0); [k.beam(0x4c545e, (x, .0, .28), (x, .85, .28), .03, .03, 0) for x in (-.16, 0, .16)]; gesims(k, (0, 1.5, 0), .95, .5); hip(k, (0, 1.6, 0), 1.08, .64, .34, 0xa8583c, 0xc0704c, 2); hang(k, (0, 1.42, .3), .6, .42, emblem=GOLD); k.box(WOOD2, (0, .05, .75), (.62, .05, 1.1), b=0); [k.box(WOOD, (s * .33, .05, .75), (.05, .12, 1.1), b=0) for s in (1, -1)]; [k.rod(0x4c545e, (s * .3, 1.0, .26), (s * .3, .12, 1.2), .014, 4) for s in (1, -1)]
    [lampe(k, (s * .75, 0, 2.6)) for s in (1, -1)]; k.mark('spots', (0, 0, 2.5), PI)
def work_5_0(k):                                                        # Große Fabrik: Sheddachhallen, zwei Schlote, Wasserturm, Uhrgiebel, Ladegleis
    yard(k, 5.85, 5.85, 0x8f8676); pave(k, (0, 0, 2.05), 5.4, 1.5, 0xa9a294, 0x8f887a)
    ziegelbau(k, (-.55, 0, -.7), 3.9, 1.45, 3.0, REDB, 46); saegedach(k, (-.55, 1.45, -.7), 3.95, 3.05, .72, 4); [fenster(k, (-.55 + x, .42, .81), 0, .4, .68, 0xe6d8bc, arch=True) for x in (-1.5, -.85, .85, 1.5)]; [fenster(k, (-2.51, .42, z), -PI / 2, .4, .68, 0xe6d8bc, arch=True) for z in (-1.7, -.9, -.1)]
    ziegelbau(k, (-.55, 0, .62), 1.35, 2.25, .65, 0xb0604a, 12); k.gablewall(0xb0604a, (-.55, 2.25, .62), 1.5, .62, .6); [k.beam(0xe6d8bc, (-.55 + s * .84, 2.2, .95), (-.55, 2.92, .95), .1, .12, 0) for s in (1, -1)]; uhr(k, (-.55, 2.1, .96), .28); k.box(0x3a4a42, (-.55, .05, .95), (.7, .95, .05), b=0); [k.box(BRASS, (-.55 + s * .03, .5, .985), (.03, .12, .03), b=0) for s in (1, -1)]; zahnrad(k, (-.55, 1.4, .96), .28); mast(k, (-.55, 2.85, .62), .85, .75, .48)
    schlot(k, (1.95, 0, -2.2), 4.6, .3, REDB, 12); schlot(k, (1.95, 0, -1.15), 3.9, .26, 0xb0604a, 12, False); k.box(0x4c545e, (1.95, 1.2, -1.68), (.16, .16, .8), b=0)
    ziegelbau(k, (2.05, 0, .2), 1.2, .95, 1.5, 0xb0604a, 16); glasdach(k, (2.05, .95, .2), 1.5, 1.2, .48, 4, PI / 2); k.tube(BRASS, [(1.45, .75, -.4), (1.45, 1.25, -.4), (1.3, 1.35, -.4)], .06, 7); k.cyl(BRASS, (1.45, .95, -.4), .1, .05, 8)
    tank(k, (2.25, 0, 1.85), 1.15, .38); [k.box(0x5a4632, (x, .05, 2.5), (.1, .04, .42), b=0) for x in [-2.6 + i * .3 for i in range(14)]]; [k.box(0x8a929c, (-.65, .09, z), (4.1, .035, .035), b=0) for z in (2.37, 2.63)]
    with k.at((-1.7, .1, 2.5)): k.box(0x4c545e, (0, .1, 0), (.85, .3, .42), b=.02); k.box(T, (0, .22, .215), (.6, .12, .02), b=0, m='t'); [k.cyl(0x2f343b, (x, .08, z), .085, .04, 8, 1, (PI / 2, 0, 0)) for x in (-.27, .27) for z in (-.2, .16)]; [k.ball(0x2c2826, (k.R(-.32, .32), .42, k.R(-.13, .13)), .09, 0, .1) for _ in range(9)]
    [crate(k, (x, 0, z), s, r, c_) for x, z, s, r, c_ in ((.55, 1.75, .36, .1, 0xc9a24f), (.98, 1.7, .32, -.2, 0x7a8a9a), (.75, 2.1, .3, .4, 0xb05a3a))]; [lampe(k, (x, 0, 1.45)) for x in (-2.5, .35)]; k.mark('spots', (-.5, 0, 1.6), PI)
def work_5_1(k):                                                        # Glaspalast: Tonnengewölbe aus Glas und Eisen, Querhaus, Brunnen, Beete
    yard(k, 5.85, 5.85, 0x8fae5a); pave(k, (0, 0, 1.9), 5.2, 1.7, 0xe2d8c0, 0xcabfa4)
    def tonne_(L, R, y, n, m, ry=0, c=IRONW):
        """Glasgewölbe entlang x"""
        with k.at((0, 0, 0), ry):
            for i in range(n):
                x0, x1 = -L / 2 + L * i / n, -L / 2 + L * (i + 1) / n
                for j in range(m): a, b = PI * j / m, PI * (j + 1) / m; fq(k, [(x0, y + math.sin(a) * R, math.cos(a) * R), (x1, y + math.sin(a) * R, math.cos(a) * R), (x1, y + math.sin(b) * R, math.cos(b) * R), (x0, y + math.sin(b) * R, math.cos(b) * R)], (0, math.sin((a + b) / 2), math.cos((a + b) / 2)), mix(0xbfe6f0, 0x86c0d6, k.R()), jit=.03)
            for i in range(n + 1): x = -L / 2 + L * i / n; k.tube(c, [(x, y + math.sin(PI * j / m) * (R + .02), math.cos(PI * j / m) * (R + .02)) for j in range(m + 1)], .04 if i % n else .07, 5)
            [k.box(c, (0, y + math.sin(PI * j / m) * (R + .01) - .015, math.cos(PI * j / m) * (R + .01)), (L, .03, .03), b=0) for j in range(1, m)]
            for s in (1, -1):
                x = s * L / 2; k.add([(x, y, 0)] + [(x, y + math.sin(PI * j / m) * R, math.cos(PI * j / m) * R) for j in range(m + 1)], [f for j in range(m) for f in ((0, j + 1, j + 2), (0, j + 2, j + 1))], 0xb4dfea, jit=.02); [k.beam(c, (x, y, 0), (x, y + math.sin(a) * R, math.cos(a) * R), .04, .05, 0) for a in [PI * j / 6 for j in range(1, 6)]]
    k.box(0xe9e2d2, (0, 0, -.75), (5.3, .22, 2.6), b=0); k.box(0xe9e2d2, (0, 0, -.5), (1.95, .22, 3.5), b=0)
    for x0, x1, z, r in ((-2.6, 2.6, .5, 0), (-2.6, 2.6, -2.0, 0)):     # Glaswände mit Eisenrippen
        n = 13
        for i in range(n): x = x0 + (x1 - x0) * (i + .5) / n; fq(k, [(x - .2, .22, z), (x + .2, .22, z), (x + .2, 1.15, z), (x - .2, 1.15, z)], (0, 0, 1 if z > 0 else -1), mix(GLAS, 0xd4eef4, k.R()))
        [k.box(IRONW, (x0 + (x1 - x0) * i / n, .22, z), (.05, .95, .06), b=0) for i in range(n + 1)]; k.box(IRONW, (0, 1.12, z), (5.3, .1, .12), b=0); k.box(IRONW, (0, .68, z), (5.2, .04, .05), b=0); k.box(T, (0, 1.22, z), (5.3, .09, .08), b=0, m='t')
    for s in (1, -1): [fq(k, [(s * 2.6, .22, z - .22), (s * 2.6, .22, z + .22), (s * 2.6, 1.15, z + .22), (s * 2.6, 1.15, z - .22)], (s, 0, 0), mix(GLAS, 0xd4eef4, k.R())) for z in (-1.75, -1.25, -.75, -.25, .25)]; [k.box(IRONW, (s * 2.6, .22, z), (.06, .95, .05), b=0) for z in (-2, -1.5, -1, -.5, 0, .5)]
    with k.at((0, 0, -.75)): tonne_(5.2, 1.22, 1.15, 12, 8)
    for s in (1, -1): [fq(k, [(s * .92, .22, z - .22), (s * .92, .22, z + .22), (s * .92, 1.75, z + .22), (s * .92, 1.75, z - .22)], (s, 0, 0), GLAS) for z in (.72, 1.0)]; k.box(IRONW, (s * .92, .22, 1.22), (.09, 1.6, .09), b=0)
    with k.at((0, 0, -.5)): tonne_(3.45, .92, 1.75, 8, 8, PI / 2)
    k.box(0x9fd0de, (0, .22, 1.19), (1.8, 1.55, .03), b=0); [k.box(IRONW, (x, .22, 1.22), (.05, 1.55, .06), b=0) for x in (-.6, -.3, .3, .6)]; k.box(IRONW, (0, 1.1, 1.22), (1.84, .07, .08), b=0); k.box(0x3a5a52, (0, .22, 1.23), (.52, .85, .04), b=0); k.box(BRASS, (0, .22, 1.255), (.03, .85, .02), b=0); sundisc(k, (0, 2.1, 1.27), .34, 0, 12, BRASS); [mast(k, (x, y, z), .8, .65, .42) for x, y, z in ((0, 2.65, 1.1), (0, 2.65, -2.1), (-2.55, 2.35, -.75), (2.55, 2.35, -.75))]
    for x, z in ((-1.9, -.6), (-1.2, -1.1), (1.3, -.5), (2.0, -1.1)): palm(k, (x, .2, z), .42)
    basin(k, (0, 0, 2.15), .5); k.tube(0xd6f2fa, [(0, .4, 2.15), (0, .72, 2.15)], [.03, .07], 6)
    for s in (1, -1):
        with k.at((s * 1.75, 0, 1.75)): k.cyl(0xe9e2d2, (0, 0, 0), .55, .1, 12); k.cyl(0x6f8f3c, (0, .08, 0), .48, .06, 12); [k.ball(FLOWERS[(i + (s > 0)) % 4], (math.sin(i * 1.05) * (.36 if i % 2 else .2), .17, math.cos(i * 1.05) * (.36 if i % 2 else .2)), .075, 0) for i in range(12)]; k.cone(0x3f7a44, (0, .12, 0), .15, .5, 7)
    [lampe(k, (x, 0, 2.6)) for x in (-2.5, -.95, .95, 2.5)]; k.mark('spots', (0, 0, 1.7), PI)
def work_5_2(k):                                                        # Geschützwerk: Gießhalle mit Laternendach, Hochofen, Portalkran mit Riesenrohr
    yard(k, 5.85, 5.85, 0x80786c); pave(k, (.2, 0, 1.6), 5.0, 2.3, 0x9a9488, 0x837d72); c = 0x9a5340
    ziegelbau(k, (-.75, 0, -1.5), 4.0, 1.6, 2.4, c, 44); broof(k, 'slate', (-.75, 1.6, -1.5), 4.05, 2.45, .85, 1.7, .1); k.box(0x4c545e, (-.75, 2.1, -1.5), (3.0, .45, .8), b=0); [k.box(GLOW, (-.75 + x, 2.22, -1.5 + s * .405), (.38, .2, .02), b=0, m='g') for x in (-1.15, -.57, 0, .57, 1.15) for s in (1, -1)]; glasdach(k, (-.75, 2.55, -1.5), 3.1, .95, .32, 8)
    for x in (-2.1, -.75, .6): k.box(0xe6d8bc, (x, 0, -.28), (.95, 1.25, .05), b=0); k.cyl(0xe6d8bc, (x, 1.22, -.3), .47, .06, 10, 1, (PI / 2, 0, 0)); k.box(0x241a16, (x, 0, -.25), (.78, 1.2, .03), b=0); k.cyl(0x241a16, (x, 1.18, -.27), .39, .06, 10, 1, (PI / 2, 0, 0)); k.box(EMBER if x == -.75 else 0x5a3020, (x, .05, -.23), (.6, .5, .02), b=0, m='g' if x == -.75 else 'v')
    with k.at((2.0, 0, -1.6)): masonry(k, (0, 0, 0), 1.5, .5, 1.5, 0x8a8478, 12); rev(k, [(.7, .5), (.78, 1.1), (.5, 2.3), (.52, 2.45)], c, 14, tint(c, .9)); [k.cyl(0x3b424a, (0, y, 0), r, .08, 14) for y, r in ((.62, .75), (1.15, .82), (1.75, .68), (2.3, .55))]; k.cyl(EMBER, (0, 2.44, 0), .42, .03, 12, m='g'); k.box(0x241a16, (0, .12, .76), (.5, .45, .03), b=0); k.box(EMBER, (0, .12, .775), (.38, .34, .02), b=0, m='g'); k.box(EMBER, (0, .1, 1.1), (.14, .03, .7), b=0, m='g'); [k.box(0x3b424a, (s * .1, .08, 1.1), (.05, .07, .7), b=0) for s in (1, -1)]
    schlot(k, (2.35, 0, -.35), 4.1, .27, c, 12); k.tube(0x4c545e, [(2.0, 2.3, -1.2), (2.1, 2.5, -.8), (2.3, 2.2, -.45)], .1, 7)
    with k.at((-.35, 0, 1.45)):                                         # Portalkran mit Riesenrohr
        for x in (-1.75, 1.75):
            for s in (1, -1): k.beam(0x556070, (x, 0, s * .75), (x, 2.15, s * .12), .11, .11, 0)
            k.beam(0x556070, (x, .9, -.5), (x, .9, .5), .07, .07, 0)
        k.box(0x556070, (0, 2.12, 0), (3.9, .16, .3), b=0); k.box(T, (0, 2.28, 0), (3.95, .05, .36), b=0, m='t'); [k.beam(0x7a8694, (-1.75 + i * .5, 2.13, .16), (-1.5 + i * .5, 2.27, .16), .03, .02, 0) for i in range(7)]; k.box(0x3b424a, (0, 1.9, 0), (.5, .24, .34), b=0); [k.cyl(BRASS, (s * .3, 2.0, 0), .09, .05, 8, 1, (0, 0, PI / 2)) for s in (1, -1)]; [k.rod(0x3b424a, (s * .12, 1.9, 0), (s * .62, 1.2, 0), .018, 4) for s in (1, -1)]
        cannon(k, .3, 2.9, GUNM, BRASS, 12, .5, p=(-.25, 1.0, 0), ry=PI / 2, back=.36, bands=(.02, .2, .38, .6))
    [(k.box(WOOD, (x, 0, 2.5), (.16, .12, .5), b=0)) for x in (-2.3, -1.2)]; [cannon(k, .12, 1.7, GUNM if i else BRONZE, BRASS, 9, .5, p=(-2.0, .22, 2.35 + i * .28), ry=PI / 2, back=.2) for i in (0, 1)]; [ball_pile(k, (x, 0, z), .085) for x, z in ((.2, 2.5), (.75, 2.6))]; zahnrad(k, (-.75, 1.62, -.24), .24); mast(k, (-2.6, 1.6, -.5), 1.5, .85, .52); mast(k, (1.15, 1.6, -.5), 1.5, .85, .52); [lampe(k, (x, 0, 2.6)) for x in (-2.65, 2.5)]; rackw(k, (2.35, 0, 1.2), -PI / 2, 'spear', 4, .8); k.mark('spots', (.8, 0, 2.2), PI)
WORKS = {f.__name__: f for f in (work_4_0, work_4_1, work_4_2, work_5_0, work_5_1, work_5_2)}
MEN = {f.__name__: U(f) for f in (u_guard, u_rep, u_cuir, s_how, s_gat)} | {'ship_iron': lift(ship_iron)}
ALL = {n: solo(f) for n, f in (MEN | WORKS).items()}
