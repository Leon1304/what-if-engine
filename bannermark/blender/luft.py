# Platzhalter-Flieger für js/flug.js und js/flugview.js (assets/luft.glb): u_drache, u_ballon. Die richtigen Modelle kommen mit den Völkern, die Teilnamen bleiben.
# Ursprung = Boden unter der Mitte (Füße, Korbboden), Vorderseite +z, 1 Einheit = 1 m, eine Figur ist etwa 0,8 hoch. Die Flughöhe legt das Spiel darauf.
# Bewegliche Teile (js/figs.js CH, geführt von js/flugview.js). Drehpunkt = Punkt, an dem das Teil hängt:
#   flapL, flapR   Schwinge links (+x) und rechts (−x): Drehpunkt an der Schulter, liegt gestreckt entlang x. Schlägt um z und biegt sich nach außen durch; längs in mindestens vier Streifen teilen
#   neck           Hals mit Kopf: nickt (x) und schaut in die Kurve (y) · tail Schwanz: schwingt um y · claw Beine: beim Fliegen angelegt (x)
#   prop, prop1, prop2   Luftschraube oder Schaufelrad: dreht um z · rudder Ruder: schlägt um y aus
#   basket         Korb oder Gondel: Drehpunkt oben an der Aufhängung, pendelt um x und z · bag Hülle: Drehpunkt unten am Ring, neigt sich leicht mit
from units import *
RED, DARK, BONE = 0x8c3a2c, 0x5a2620, 0xe6d6b0
def wing(k, s, c, skin):
    # Finger der Schwinge: Vorderkante und Hinterkante je Streifen (x, z vorn, z hinten, Höhe)
    P = [(0, .34, -.42, 0), (.55, .5, -.62, .06), (1.1, .62, -.72, .1), (1.65, .6, -.95, .1), (2.2, .38, -.86, .05), (2.7, -.05, -.62, -.02)]
    for i in range(5):
        a, b = P[i], P[i + 1]; m = (a[2] + b[2]) / 2 + .13
        for u, w in ((1, 1), (-1, .8)):
            V = [(s * a[0], a[3], a[1]), (s * b[0], b[3], b[1]), (s * b[0], b[3] - .03, b[2]), (s * (a[0] + b[0]) / 2, (a[3] + b[3]) / 2 + .02, m), (s * a[0], a[3] - .03, a[2])]
            k.add(V, [(0, 1, 2, 3, 4) if u * s < 0 else (4, 3, 2, 1, 0)], tint(T if i in (1, 3) else skin, w), m='t' if i in (1, 3) else 'v', jit=.02)
        k.rod(c, (s * a[0], a[3] + .01, a[1]), (s * b[0], b[3] + .01, b[1]), .075 - i * .012, 6, .84)
        if i: k.rod(c, (s * a[0], a[3] + .012, a[1]), (s * a[0], a[3] - .02, a[2]), .035 - i * .003, 4, .4)
    k.cone(BONE, (s * 1.66, .12, .62), .04, .2, 5, (PI / 2.4, 0, 0))
def u_drache(k):
    k.cull = False; k.ao = .5; k.jit = .05
    k.ball(RED, (0, .82, .1), (.36, .36, .72), 2, .02, (0, 0, 0)); k.ball(tint(BONE, .8), (0, .72, .16), (.27, .32, .62), 1, 0, (0, 0, 0)); k.ball(RED, (0, .84, -.5), (.24, .25, .42), 1, 0, (0, 0, 0))
    for i in range(7): k.cone(DARK, (0, 1.12 - abs(i - 2) * .03, .55 - i * .2), .06, .2, 4, (-.35, 0, 0))
    k.box(LEA, (0, 1.13, .2), (.3, .07, .36)); k.box(T, (0, 1.1, .2), (.62, .05, .3), m='t')                 # Sattel mit Decke in Spielerfarbe
    with k.at((0, 1.2, .2), 0, 1.02):                                                                         # Reiter
        k.rod(LEA2, (.05, .02, .02), (.24, -.16, .1), .05, 5); k.rod(LEA2, (-.05, .02, .02), (-.24, -.16, .1), .05, 5); k.cyl(T, (0, 0, 0), .1, .26, 8, .85, m='t'); k.ball(SK, (0, .36, .01), .085, 1, 0, (0, 0, 0)); k.ball(IRN, (0, .39, -.005), (.095, .075, .095), 1, 0, (0, 0, 0)); [k.rod(T, (s * .1, .22, 0), (s * .05, .08, .24), .035, 5, m='t') for s in (1, -1)]
    with k.part('neck', (0, .92, .72)):
        Q = [(0, 0, -.1), (0, .16, .2), (0, .3, .42), (0, .36, .62)]; k.tube(RED, Q, [.24, .19, .15, .13], 7); k.ball(RED, (0, .4, .74), (.16, .14, .22), 1, 0, (0, 0, 0)); k.box(RED, (0, .3, .98), (.17, .1, .34), (.12, 0, 0)); k.box(DARK, (0, .255, .95), (.14, .045, .3), (.2, 0, 0))
        for s in (1, -1): k.cone(BONE, (s * .09, .48, .66), .045, .32, 5, (-1.15, s * .3, 0)); k.ball(0xffc23a, (s * .125, .43, .84), .032, 0, m='g'); k.cone(BONE, (s * .05, .29, 1.12), .014, .06, 4, (PI, 0, 0))
        for i in range(3): k.cone(DARK, (0, .2 + i * .1, .08 + i * .2), .045, .15, 4, (-.5, 0, 0))
    with k.part('tail', (0, .86, -.8)):
        k.tube(RED, [(0, 0, .1), (0, -.03, -.4), (0, -.03, -.85), (0, .03, -1.3), (0, .1, -1.65)], [.2, .15, .1, .065, .02], 6); [k.cone(DARK, (0, .1 - i * .02, -.2 - i * .3), .04, .13, 4, (-.4, 0, 0)) for i in range(4)]
        k.add([(0, .06, -1.45), (.2, .1, -1.75), (0, .13, -2.), (-.2, .1, -1.75)], [(0, 1, 2, 3), (3, 2, 1, 0)], DARK)
    with k.part('claw', (0, .66, -.1)):
        for s in (1, -1):
            for z in (.38, -.36): k.rod(RED, (s * .22, .02, z), (s * .27, -.32, z + .04), .085, 6, .7); k.rod(RED, (s * .27, -.32, z + .04), (s * .27, -.6, z + .02), .055, 5, .8); [k.cone(BONE, (s * .27 + d, -.63, z + .06), .025, .13, 4, (PI / 2, 0, 0)) for d in (-.05, 0, .05)]
    for s, n in ((1, 'flapL'), (-1, 'flapR')):
        with k.part(n, (s * .27, 1.02, .22)): wing(k, s, RED, tint(0xb5583c, .9))
def u_ballon(k):
    k.cull = False; k.ao = .6; k.jit = .03; y0 = 1.75
    k.cyl(IRN, (0, 1.2, 0), .13, .14, 8, 1.2); k.ball(0xffa83a, (0, 1.42, 0), (.1, .16, .1), 1, 0, (0, 0, 0), m='g'); [k.rod(IRN, (s * .5, 1.24, 0), (s * .12, 1.24, 0), .018, 4) for s in (1, -1)]      # Brenner: der feste Teil
    with k.part('basket', (0, y0, 0)):
        with k.at((0, -y0, 0)):
            k.cyl(0xa87c48, (0, .03, 0), .5, .5, 10, 1.14, ph=.31); k.cyl(0x6b4a2c, (0, .5, 0), .6, .08, 10, 1, ph=.31); [k.cyl(0x7d5a34, (0, y, 0), .515 + y * .13, .035, 10, ph=.31) for y in (.13, .3)]; k.cyl(0x3a2a1c, (0, .565, 0), .5, .02, 10, ph=.31)
            for i in range(8): a = i / 8 * TAU; k.rod(ROPE, (math.sin(a) * .57, .54, math.cos(a) * .57), (math.sin(a) * .5, 1.76, math.cos(a) * .5), .014, 4)
            for a in (.5, 2.1, 3.7, 5.3): k.ball(0xb59a6a, (math.sin(a) * .63, .3, math.cos(a) * .63), (.1, .14, .1), 1, 0, (0, 0, 0))
            for x, z in ((.2, .18), (-.22, -.1)): k.cyl(T, (x, .55, z), .1, .27, 8, .85, m='t'); k.ball(SK, (x, .91, z), .085, 1, 0, (0, 0, 0)); k.ball(LEA, (x, .95, z - .01), (.095, .06, .095), 1, 0, (0, 0, 0)); k.rod(T, (x + .09, .77, z), (x + .2, .66, z + .16), .035, 5, m='t')
    with k.part('bag', (0, y0, 0)):
        R = [(.5, 0), (.92, .42), (1.3, .95), (1.48, 1.5), (1.42, 2.05), (1.1, 2.52), (.6, 2.8), (.12, 2.9)]; n = 16; k.cyl(0x6b4a2c, (0, -.04, 0), .52, .07, 12)
        for j in range(len(R) - 1):
            for i in range(n):
                a, b = i / n * TAU, (i + 1) / n * TAU; (r, y), (q, z) = R[j], R[j + 1]; V = [(math.sin(a) * r, y, math.cos(a) * r), (math.sin(b) * r, y, math.cos(b) * r), (math.sin(b) * q, z, math.cos(b) * q), (math.sin(a) * q, z, math.cos(a) * q)]
                k.add(V, [(0, 1, 2, 3)], T if i % 4 < 2 else 0xe9dcc0, m='t' if i % 4 < 2 else 'v', jit=.015)
        k.cyl(0x8a6a3e, (0, 2.88, 0), .14, .05, 10); [k.add([(math.sin(a) * 1.49, 1.42, math.cos(a) * 1.49), (math.sin(b) * 1.49, 1.42, math.cos(b) * 1.49), (math.sin(b) * 1.5, 1.55, math.cos(b) * 1.5), (math.sin(a) * 1.5, 1.55, math.cos(a) * 1.5)], [(0, 1, 2, 3)], 0xc9a24a, jit=.01) for i in range(n) for a, b in ((i / n * TAU, (i + 1) / n * TAU),)]
ALL = {'u_drache': u_drache, 'u_ballon': u_ballon}
