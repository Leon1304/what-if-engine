# Volk 19 Mali (Reich der Mansas am Niger, 13.–15. Jahrhundert), frei nach der Geschichte: Lehmbauten mit geböschten Wänden, herausstehende Holzbalken (Toron), gerundete Zinnen
# und Pfeilerspitzen mit Straußeneiern, Wasserspeier, Ocker und Rotbraun, Rundhütten mit Kegeldach, Speicher, Affenbrotbäume und Dumpalmen, Pirogen auf dem Fluss,
# Salzplatten, Gold, Kolanüsse und Stoffe auf dem Markt, Gelehrtenbau mit Handschriften. Spielerfarbe in Tüchern, Schirmen, Fahnen und Pferdedecken.
# Haupthallen, Wohnhäuser (je Stufe drei Varianten: fhome_19_<stufe>, …_b, …_c), Volksbau Lehmmoschee, alle Bauten, Mauern, Tor.
from imm import *
from inka import acker, urpu, korb, ballen, leute, feuerstelle, kegel, dach, walm
LEHM, LEHM2, LEHM3, LEHMD = 0xc08552, 0xa86f45, 0xd29d68, 0x8f5a38
PUTZ = 0xe9dcc2
HOLZ, PALM, DUNK, GOLD_, SALZ = 0x7a5a3a, 0x8a6a48, 0x2e241c, 0xe6b83a, 0xf1ece2
GND = 0xc9a876
INDIGO, ROT, GRUEN = 0x34508a, 0xb5482f, 0x4f8a4a
# ====================================================================== Grundformen
def toron(k, w, d, h, reihen=(.35, .7), seiten='vlr', sp=.32, L=.14):
    """Herausstehende Palmholzbalken in Reihen auf den Wandflächen (Mitte unten bei 0)"""
    for e, (n_, f) in (('v', (w, lambda t, y: ((t, y, d / 2), (t, y, d / 2 + L)))), ('h', (w, lambda t, y: ((t, y, -d / 2), (t, y, -d / 2 - L)))), ('l', (d, lambda t, y: ((-w / 2, y, t), (-w / 2 - L, y, t)))), ('r', (d, lambda t, y: ((w / 2, y, t), (w / 2 + L, y, t))))):
        if e not in seiten: continue
        n = max(2, round(n_ / sp))
        for r in reihen:
            y = h * r
            for i in range(n): t = -n_ / 2 + n_ * (i + .5) / n + (sp * .25 if r > .5 else 0); t = max(-n_ / 2 + .08, min(n_ / 2 - .08, t)); a, b = f(t, y); k.rod(PALM, a, b, .022, 3)
def zinnen19(k, w, d, y, c=LEHM, sp=.34, s=.13, seiten='vlrh', ei=False):
    """Gerundete Zinnen auf der Dachkante"""
    for e, (L, f) in (('v', (w, lambda t: (t, d / 2 - .05))), ('h', (w, lambda t: (t, -d / 2 + .05))), ('l', (d, lambda t: (-w / 2 + .05, t))), ('r', (d, lambda t: (w / 2 - .05, t)))):
        if e not in seiten: continue
        n = max(2, round(L / sp))
        for i in range(n): t = -L / 2 + L * (i + .5) / n; x, z = f(t); lat(k, [(s * .55, 0), (s * .45, s * .75), (0, s * 1.2)], c, 5, (x, y, z), k.R())
def spitze(k, p, r=.12, h=.5, c=LEHM, ei=True):
    """Pfeilerspitze: schlanker, oben gerundeter Lehmkegel, auf der Spitze ein Straußenei"""
    lat(k, [(r, 0), (r * .7, h * .7), (r * .25, h)], [c, tint(c, 1.03)], 6, p, k.R()); ei and k.ball(0xf3eee2, (p[0], p[1] + h + .035, p[2]), (.035, .05, .035), 0)
def lehm(k, p, w, h, d, c=LEHM, ry=0, b=.06, zinnen=True, toron_=True, spitzen=True, seiten='vlr', zs='vlrh', rinne=True):
    """Lehmbau mit leicht geböschten Wänden, Toron-Balken, gerundeten Zinnen, Eckpfeilern mit Spitzen und Wasserspeiern; p = Mitte unten"""
    with k.at(p, ry):
        stumpf(k, c, (0, 0, 0), w, d, w - 2 * b, d - 2 * b, h, 0, None, False, .04); bx(k, tint(c, .9), (0, 0, 0), (w + .04, .1, d + .04)); bx(k, tint(c, .96), (0, h, 0), (w - 2 * b + .04, .06, d - 2 * b + .04))
        toron_ and toron(k, w - b, d - b, h, (.4, .75) if h > .8 else (.6,), seiten)
        zinnen and zinnen19(k, w - 2 * b, d - 2 * b, h + .06, tint(c, 1.02), seiten=zs)
        spitzen and [spitze(k, (x * (w / 2 - b - .04), 0, z * (d / 2 - b - .04)), .12, h + .32, tint(c, 1.03)) for x in (1, -1) for z in (1, -1)]
        rinne and [k.rod(PALM, (x, h - .05, d / 2 - b), (x, h - .02, d / 2 - b + .22), .025, 4) for x in (-w * .3, w * .3)]
def tuer19(k, p, w=.34, h=.6, ry=0, c=0x6a4a2c, vorhang=None):
    """Holztür mit Metallnieten in leicht vertiefter Laibung, oben gerundeter Sturz aus Lehm"""
    with k.at(p, ry):
        qd(k, LEHMD, (0, 0, .002), (w + .1, h + .08)); qd(k, c, (0, 0, .006), (w, h)); [k.ball(0xc9b07a, (x, y, .012), .013, 0) for x in (-w * .3, 0, w * .3) for y in (h * .3, h * .7)]
        vorhang is not None and qd(k, vorhang, (0, h * .5, .01), (w, h * .5)); bogen(k, (0, h + .04, .004), w * .62, LEHM3)
def bogen(k, p, r, c=LEHM3, n=7, f=.55):
    """Halbrunder Lehmbogen über einer Öffnung, Blick +z; p = Mitte unten"""
    x, y, z = p; P = [(x + math.cos(i / n * PI) * r, y + math.sin(i / n * PI) * r * f, z) for i in range(n + 1)]; k.add(P + [(x, y, z + .01)], [(i + 1, i, n + 1) for i in range(n)], c, jit=.02)
def fenster19(k, p, w=.16, h=.2, ry=0):
    with k.at(p, ry): qd(k, DUNK, (0, 0, .004), (w, h)); [bx(k, HOLZ, (x, 0, .008), (.02, h, .02)) for x in (-w / 4, 0, w / 4)]
def rundhaus(k, p, r=.6, h=.75, c=LEHM, dach_=None, tuer_=0., vorhang=T):
    """Rundhütte aus Lehm mit Kegeldach aus Stroh; tuer_ = Richtung der Tür"""
    with k.at(p): lat(k, [(r * 1.03, 0), (r, h)], c, 12, cap=tint(c, .9)); lat(k, [(r * 1.08, 0), (r * 1.06, .1)], tint(c, .88), 12, cap=False); kegel(k, (0, h - .02, 0), r * 1.3, r * 1.35 * (dach_ or 1), 10, 3)
    tuer_ is not None and tuer19(k, (p[0] + math.sin(tuer_) * r, p[1], p[2] + math.cos(tuer_) * r), .3, min(.55, h * .75), tuer_, 0x6a4a2c, vorhang)
def speicher(k, p, s=1., eckig=False):
    """Kornspeicher auf Steinfüßen mit Strohhut"""
    with k.at(p, k.R(0, 6), s):
        [k.rock(0x8a8478, (math.sin(a) * .2, 0, math.cos(a) * .2), .07, 6) for a in (0, 2.1, 4.2)]
        if eckig: k.box(LEHM, (0, .1, 0), (.46, .5, .46), b=.03); walm(k, (0, .6, 0), .46, .46, .38, 0, .1)
        else: lat(k, [(.2, .1), (.27, .3), (.25, .55), (.2, .62)], [LEHM, tint(LEHM, 1.05), LEHM], 9, cap=False); conic(k, 0xd9ba66, 0xbf9e48, (0, .58, 0), .34, .38, 9, 2, .07, fine=1.0)
        bx(k, DUNK, (0, .36, .24 if not eckig else .23), (.1, .1, .02))
def baobab(k, p, s=1.):
    """Affenbrotbaum: dicker Stamm, kurze Äste, lichte Krone"""
    with k.at(p, k.R(0, 6), s):
        lat(k, [(.26, 0), (.3, .12), (.27, .55), (.2, .9), (.16, 1.0)], [0x9a8a78, 0x8e7e6c, 0x9a8a78, 0x8e7e6c], 9, cap=0x7a6a58)
        for a in (0, 1.3, 2.6, 3.9, 5.2): q = (math.sin(a) * .42, 1.25, math.cos(a) * .42); k.rod(0x8e7e6c, (0, .95, 0), q, .07, 5, .55); k.blob(mix(0x6f9a4a, 0x8aac56, k.R()), (q[0] * 1.1, q[1] + .1, q[2] * 1.1), (.24, .14, .24), 1, .15)
def palme19(k, p, s=1.): palm(k, p, s * .62)
def kalebasse(k, p, s=1., c=0xd9a24a):
    """Halbe Kalebasse als Schale"""
    lat(k, [(.03, 0), (.1, .04), (.12, .08)], c, 8, p, k.R(), False, s=s); lat(k, [(.11, .075), (.03, .01)], 0x8a5a2a, 8, p, 0, False, s=s)
def salz(k, p, n=4, ry=0):
    """Salzplatten aus der Wüste, gestapelt und verschnürt"""
    with k.at(p, ry): [bx(k, mix(SALZ, 0xd9d2c2, k.R()), (k.R(-.02, .02), i * .05, 0), (.42, .045, .2), (0, k.R(-.08, .08), 0)) for i in range(n)]; [bx(k, ROPE, (x, 0, 0), (.025, n * .05 + .005, .205)) for x in (-.12, .12)]
def gold19(k, p):
    with k.at(p): bx(k, 0x8a6a44, (0, 0, 0), (.3, .12, .24)); [k.ball(GOLD_, (k.R(-.1, .1), .12, k.R(-.07, .07)), .03, 0) for _ in range(5)]; bx(k, GOLD_, (.1, .12, .05), (.08, .03, .05))
def bogolan(k, p, w=.5, h=.6, ry=0, c=T):
    """Erdtuch mit hellem Muster (Bogolan) zum Trocknen, Spielerfarbe als Grund"""
    with k.at(p, ry): k.rod(HOLZ, (-w / 2 - .05, 0, 0), (w / 2 + .05, 0, 0), .015, 4); k.add([(-w / 2, 0, .01), (w / 2, 0, .01), (w / 2, -h, .02), (-w / 2, -h, .02)], [(0, 1, 2, 3), (3, 2, 1, 0)], c, mt(c), jit=.02); [qd(k, PUTZ, (x, -h * (j + .7) / 4, .025), (.05, .05)) for x in (-w * .3, 0, w * .3) for j in range(3)]
def schirm(k, p, h=1.2, r=.42, c=T):
    """Großer Schirm aus Stoff in Spielerfarbe mit goldenem Vogel auf der Spitze"""
    with k.at(p): k.rod(HOLZ, (0, 0, 0), (0, h, 0), .025, 5); cf(k, (0xf2ead6, 0xe9dcc0, 0xe9dcc0, 0, .03, 0), (0, h - .25, 0), r, .25, 10, 1, lambda u, i: u % 2 == 0, 0., None); k.ball(GOLD_, (0, h + .05, 0), .05, 0); k.cone(GOLD_, (0, h + .08, .03), .02, .07, 4, (PI / 2, 0, 0))
def pirogue(k, p, ry=0, L=1.4, dach_=False, s=1.):
    """Lange Piroge mit hochgezogenen Spitzen, auf Wunsch mit Mattendach"""
    with k.at(p, ry, s):
        for e in (1, -1): k.tube(0x6a4a2c, [(e * .1, .18, -L / 2), (e * .13, .1, -L * .3), (e * .14, .08, 0), (e * .13, .1, L * .3), (e * .1, .18, L / 2)], .03, 4)
        k.blob(0x5a3c24, (0, .08, 0), (.12, .06, L * .45), 1, 0); k.blob(0x3a2818, (0, .11, 0), (.09, .03, L * .4), 1, 0); [k.cone(0x6a4a2c, (0, .14, e * L * .47), .04, .14, 4, (e * -1.2, 0, 0)) for e in (1, -1)]
        dach_ and [k.add([(-.15, .12, z - .2), (.15, .12, z - .2), (.15, .12, z + .2), (-.15, .12, z + .2), (0, .38, z - .2), (0, .38, z + .2)], [(0, 4, 5, 3), (2, 5, 4, 1)], 0xc9a45c) for z in (0,)]
def trommel(k, p, s=1.): lat(k, [(.06, 0), (.07, .1), (.11, .22), (.12, .25)], [0x7a5a3a, 0x8a6a48, 0x6a4a2c], 8, p, 0, 0xe9dcc0, s=s)
def secco(k, a, b, h=.55):
    """Zaun aus Strohmatten (Secco) zwischen a und b"""
    L = math.dist(a, b); r = math.atan2(-(b[1] - a[1]), b[0] - a[0]); n = max(1, round(L / .5))
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r):
        for i in range(n): x0 = -L / 2 + L * i / n; k.add([(x0, 0, 0), (x0 + L / n, 0, 0), (x0 + L / n, h + k.R(-.04, .04), 0), (x0, h + k.R(-.04, .04), 0)], [(0, 1, 2, 3), (3, 2, 1, 0)], mix(0xd2b468, 0xb89a4e, k.R()), jit=.03)
        [k.rod(HOLZ, (x, 0, .01), (x, h + .06, .01), .02, 4) for x in [-L / 2 + L * i / n for i in range(n + 1)]]
def wand19(k, a, b, h=.6, c=LEHM, d=.24, zinnen=True, spitzen=False):
    L = math.dist(a, b); r = math.atan2(-(b[1] - a[1]), b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r): stumpf(k, c, (0, 0, 0), L, d, L, d - .08, h); zinnen and zinnen19(k, L - .1, d - .1, h, tint(c, 1.02), .38, .11, 'v'); spitzen and [spitze(k, (x, 0, d * .5), .09, h + .22, tint(c, 1.03), False) for x in (-L / 2, L / 2)]
def brunnen19(k, p, s=1.):
    """Brunnen mit Lehmrand, Gabelholz und Eimer"""
    with k.at(p, 0, s): lat(k, [(.3, 0), (.28, .3)], LEHM, 10, cap=False); lat(k, [(.22, .3), (.22, .02)], LEHMD, 10, cap=0x3f7f9a); [k.rod(HOLZ, (e * .32, 0, 0), (e * .3, .8, 0), .03, 4) for e in (1, -1)]; k.rod(HOLZ, (-.36, .78, 0), (.36, .78, 0), .025, 4); k.rod(ROPE, (0, .78, 0), (0, .42, 0), .006, 3); lat(k, [(.06, .34), (.07, .42)], 0x8a6a44, 6, cap=False)
def esel(k, p, ry=0, s=1., last=True):
    """Esel mit Lastkörben"""
    with k.at(p, ry, s * .8): nag(k, (0, 0, 0), 0, 0x8a8078, 1., False, 0x4a4440, 'pony'); last and [korb(k, (e * .17, .3, 0), .8, k.pick([0xe8c95a, SALZ, 0x8a3a2a])) for e in (1, -1)]
def kuh(k, p, ry=0, c=None):
    c = c or k.pick([0xe8e0d0, 0x8a5a3a, 0x5a4034])
    with k.at(p, ry, .9): nag(k, (0, 0, 0), 0, c, 1., False, c, 'pony', True); [k.tube(0xe8e0d0, [(e * .04, .5, .38), (e * .12, .56, .36), (e * .14, .66, .32)], .015, 3) for e in (1, -1)]
# ====================================================================== Haupthallen
def hall_0_19(k):                                                       # Lager: Gehöft mit Rundhütten, Lehmhaus mit Toron, Speichern, Mattenzaun, Affenbrotbaum, Feuerstelle
    bod(k, 5.85, 5.85, GND); lehm(k, (0, 0, -1.6), 2.5, 1.05, 1.3, LEHM, 0, .06, True, True, True); tuer19(k, (0, 0, -.95), .38, .66, 0, 0x6a4a2c, T); [fenster19(k, (x, .55, -.955)) for x in (-.8, .8)]
    [rundhaus(k, (x, 0, z), .55, .75, LEHM2, None, a) for x, z, a in ((-1.95, -.2, .9), (1.95, -.4, -.9))]; [speicher(k, (x, 0, z), 1.0) for x, z in ((-2.2, -1.7), (2.2, -1.6), (1.65, -2.3))]
    secco(k, (-2.6, 1.0), (-.6, 1.0)); secco(k, (.6, 1.0), (2.6, 1.0)); baobab(k, (-1.8, 0, 2.0), 1.0); feuerstelle(k, (.2, 0, .1)); [urpu(k, (x, 0, z), 1.0, 0x8a4a2a, 0xd9b48a) for x, z in ((.75, -.2), (.9, -.05))]; trommel(k, (-.5, 0, .2))
    [kalebasse(k, (x, 0, z)) for x, z in ((-.35, -.2), (-.2, -.25))]; bogolan(k, (1.0, .7, -.92), .5, .5); kuh(k, (1.5, 0, 1.75), 2.5); esel(k, (.8, 0, 2.1), .4); [mast(k, (e * 2.5, 0, 1.6), 1.7, .62, .42) for e in (1, -1)]; leute(k, (-.6, 0, .5), .4, T); k.mark('spots', (0, 0, 2.2), PI)
def hall_1_19(k):                                                       # Dorf: Gehöft des Dorfherrn: Lehmhaus mit Vorhalle, Hofmauer mit Zinnen, Rundhütten, Brunnen, Speicher, Dumpalmen
    bod(k, 5.85, 5.85, GND); lehm(k, (0, 0, -1.65), 3.4, 1.4, 1.3, LEHM, 0); lehm(k, (0, 1.4, -1.85), 1.4, .55, .8, LEHM3, 0, .04, True, False, True); tuer19(k, (0, 0, -1.0), .42, .8, 0, 0x6a4a2c, T); [fenster19(k, (x, .7, -1.005)) for x in (-1.1, -.6, .6, 1.1)]
    [bogolan(k, (x, 1.1, -.98), .4, .55) for x in (-1.25, 1.25)]
    [wand19(k, a, b, .6) for a, b in (((-2.6, -.6), (-2.6, 2.3)), ((2.6, -.6), (2.6, 2.3)), ((-2.6, 2.3), (-.7, 2.3)), ((.7, 2.3), (2.6, 2.3)))]; [spitze(k, (x, 0, 2.35), .16, 1.15, LEHM3) for x in (-.75, .75)]
    [rundhaus(k, (e * 1.9, 0, .35), .55, .78, LEHM2, None, -e * PI / 2) for e in (1, -1)]; brunnen19(k, (0, 0, .5)); [speicher(k, (x, 0, z), .95, i % 2 == 0) for i, (x, z) in enumerate(((-2.0, 1.6), (2.0, 1.55)))]
    [palme19(k, (x, 0, z), 1.0) for x, z in ((-2.3, -1.0), (2.3, -.9))]; kuh(k, (-1.0, 0, 1.65), 1.0); [urpu(k, (x, 0, 1.0), 1.0, 0x8a4a2a, 0xd9b48a) for x in (.55, .75)]; [mast(k, (e * 2.5, .6, 2.3), 1.4, .55, .38) for e in (1, -1)]; leute(k, (.4, 0, 1.3), .4, T); k.mark('spots', (0, 0, 2.6), PI)
def hall_2_19(k):                                                       # Stadt: Palast des Mansa: hohe Lehmmauern mit Pfeilerspitzen, Audienzhalle mit weißer Kuppel, erhöhter Sitz unter Schirm, Bäume
    bod(k, 5.9, 5.9, GND)
    lehm(k, (0, 0, -1.8), 4.6, 1.5, 2.0, LEHM, 0, .08); lehm(k, (-1.5, 1.5, -2.2), 1.4, .9, 1.0, LEHM3, 0, .05); lehm(k, (1.5, 1.5, -2.2), 1.4, .9, 1.0, LEHM3, 0, .05)
    with k.at((0, 1.5, -1.9)): k.box(PUTZ, (0, 0, 0), (1.4, .7, 1.4), b=.03); dome(k, (0, .7, 0), .66, .7, PUTZ, tint(PUTZ, .94), 12, 4, GOLD_); [k.box(GOLD_, (math.sin(a) * .72, .58, math.cos(a) * .72), (.05, .05, .05), (0, a, 0), b=0) for a in [i / 12 * TAU for i in range(12)]]; tuer19(k, (0, 0, .7), .3, .5, 0, 0x4a3a2a)
    [lehm(k, (e * 1.95, 0, -.3), .9, 2.1, .9, LEHM2, 0, .06) for e in (1, -1)]; [tuer19(k, (e * 1.95, 0, .12), .3, .55) for e in (1, -1)]; [fenster19(k, (e * 1.95, 1.4, .13)) for e in (1, -1)]
    tuer19(k, (0, 0, -.8), .5, 1.0, 0, 0x6a4a2c, T); [fenster19(k, (x, 1.0, -.805), .18, .24) for x in (-1.6, -.9, .9, 1.6)]; [bogolan(k, (x, 1.35, -.78), .42, .6) for x in (-1.25, 1.25)]
    with k.at((0, 0, .6)): stumpf(k, LEHM3, (0, 0, 0), 1.6, 1.2, 1.4, 1.0, .3); bx(k, LEHM3, (0, 0, .75), (.8, .15, .3)); bx(k, PUTZ, (0, .3, -.15), (.5, .22, .4)); schirm(k, (0, .3, -.1), 1.5, .55); [mast(k, (e * .7, .3, -.4), 1.1, .5, .36) for e in (1, -1)]
    [baobab(k, (e * 2.2, 0, 1.8), 1.0) for e in (1, -1)]; [esel(k, (x, 0, 2.3), r) for x, r in ((-.9, .3),)]; [leute(k, (x, 0, 1.6), PI * 0, T) for x in (-.4, .4)]; [mast(k, (e * 2.6, 2.1, -.3), 1.0, .55, .38) for e in (1, -1)]; k.mark('spots', (0, 0, 2.6), PI)
# ====================================================================== Wohnhäuser
def fhome_19_0(k):                                                      # a: Rundhütte mit Speicher und Mattenzaun, Hirsefeld
    bod(k, 2.85, 2.85, GND); rundhaus(k, (-.35, 0, -.45), .62, .78, LEHM2, None, .2); speicher(k, (.75, 0, -.75), .9); secco(k, (-1.3, .45), (.1, .45), .5); acker(k, (.55, 0, .75), .9, .6, 2); urpu(k, (.25, 0, .1), 1.0, 0x8a4a2a, 0xd9b48a); mast(k, (1.15, 0, .1), 1.2, .46, .32)
def fhome_19_0_b(k):                                                    # b: zwei Rundhütten, verbunden durch eine Lehmmauer, Kalebassen, Ziege
    bod(k, 2.85, 2.85, GND); rundhaus(k, (-.65, 0, -.6), .5, .7, LEHM, None, .3); rundhaus(k, (.6, 0, -.55), .44, .64, LEHM2, None, -.3); wand19(k, (-.2, -.95), (.2, -.95), .5, LEHM, .2, False)
    feuerstelle(k, (0, 0, .25), .8); [kalebasse(k, (x, 0, z)) for x, z in ((-.4, .45), (-.25, .55))]; acker(k, (-.6, 0, 1.0), .95, .45, 2); kuh(k, (.85, 0, .7), -.4, 0xe8e0d0); mast(k, (1.15, 0, -1.1), 1.2, .46, .32)
def fhome_19_0_c(k):                                                    # c: kleines Lehmhaus mit Flachdach, Leiter, Mattenzaun, Brunnen
    bod(k, 2.85, 2.85, GND); lehm(k, (.25, 0, -.6), 1.5, .85, 1.0, LEHM, 0, .05, True, True, False); tuer19(k, (.25, 0, -.1), .32, .56, 0, 0x6a4a2c, T); ladder(k, (1.05, 0, -.3), (1.0, .85, -.5))
    secco(k, (-1.25, -.3), (-1.25, 1.15), .5); secco(k, (-1.25, 1.15), (.1, 1.15), .5); brunnen19(k, (-.55, 0, .45), .85); [urpu(k, (x, 0, .6), .9, 0x8a4a2a, 0xd9b48a) for x in (.4, .6)]; mast(k, (1.15, .85, -.95), .9, .44, .3)
def fhome_19_1(k):                                                      # a: Lehmhaus mit Toron, Zinnen und Hofmauer, Hoftor mit Spitzen
    bod(k, 2.9, 2.9, GND); lehm(k, (0, 0, -.7), 2.0, 1.05, 1.15, LEHM); tuer19(k, (0, 0, -.13), .36, .66, 0, 0x6a4a2c, T); [fenster19(k, (x, .55, -.135)) for x in (-.6, .6)]
    wand19(k, (-1.25, -.2), (-1.25, 1.2), .5, LEHM, .2); wand19(k, (1.25, -.2), (1.25, 1.2), .5, LEHM, .2); wand19(k, (-1.25, 1.2), (-.35, 1.2), .5, LEHM, .2); wand19(k, (.35, 1.2), (1.25, 1.2), .5, LEHM, .2); [spitze(k, (x, 0, 1.25), .1, .82, LEHM3) for x in (-.38, .38)]
    speicher(k, (-.8, 0, .5), .8); urpu(k, (.7, 0, .4), 1.0, 0x8a4a2a, 0xd9b48a); mast(k, (1.15, 1.15, -1.0), .9, .46, .32)
def fhome_19_1_b(k):                                                    # b: Gehöft: Lehmhaus, Rundhütte und Speicher um den Hof, Dumpalme
    bod(k, 2.9, 2.9, GND); lehm(k, (-.35, 0, -.8), 1.6, .95, .8, LEHM2); tuer19(k, (-.35, 0, -.4), .32, .6, 0, 0x6a4a2c, T); rundhaus(k, (.8, 0, -.3), .48, .72, LEHM, None, -1.2); speicher(k, (.85, 0, .9), .85, True)
    palme19(k, (-1.05, 0, .55), .95); feuerstelle(k, (-.2, 0, .5), .8); bogolan(k, (-.3, .6, .75), .5, .45); [k.rod(HOLZ, (x, 0, .75), (x, .62, .75), .02, 4) for x in (-.6, .0)]; mast(k, (-1.15, 0, -1.1), 1.3, .46, .32)
def fhome_19_1_c(k):                                                    # c: zweigeschossiges Lehmhaus mit Dachterrasse, Leiter, Gemüsegarten
    bod(k, 2.9, 2.9, GND); lehm(k, (0, 0, -.6), 1.8, .95, 1.2, LEHM3, 0, .05, False); lehm(k, (-.4, .95, -.75), .95, .7, .8, LEHM, 0, .05); tuer19(k, (0, 0, .0), .34, .6, 0, 0x6a4a2c, T); tuer19(k, (-.4, .95, -.35), .26, .45)
    zinnen19(k, 1.7, 1.1, 1.0, LEHM3, seiten='vr'); ladder(k, (.75, 0, .2), (.7, .95, -.1)); acker(k, (-.5, 0, .95), 1.1, .5, 0); [urpu(k, (x, 0, .75), .9, 0x8a4a2a, 0xd9b48a) for x in (.75, .95)]; mast(k, (.6, .95, -.9), 1.0, .44, .3)
def fhome_19_2(k):                                                      # a: Stadthaus mit hoher Fassade, Pilastern und Pfeilerspitzen, verzierte Tür, Fenster mit Holzgittern
    bod(k, 2.95, 2.95, GND); lehm(k, (0, 0, -.6), 2.2, 1.75, 1.3, LEHM, 0, .06, True, True, True, 'lr'); tuer19(k, (0, 0, .03), .4, .75, 0, 0x6a4a2c, T)
    with k.at((0, 0, .06)): [(k.box(LEHM3, (x, 0, 0), (.16, 1.95, .08), b=.02), spitze(k, (x, 1.95, .0), .07, .3, LEHM3)) for x in (-.9, -.45, .45, .9)]; [fenster19(k, (x, 1.1, .04), .2, .26) for x in (-.68, 0, .68)]; bx(k, LEHM3, (0, 1.55, .0), (2.0, .1, .1)); [lat(k, [(.08, 0), (.06, .08), (0, .14)], LEHM3, 6, (x, 1.65, .02)) for x in (-.68, -.23, .23, .68)]
    [urpu(k, (x, 0, .7), 1.0, 0x8a4a2a, 0xd9b48a) for x in (-.9, -.7)]; brunnen19(k, (.8, 0, .9), .7); mast(k, (-1.15, 0, .3), 1.8, .55, .38)
def fhome_19_2_b(k):                                                    # b: Hofhaus mit Galerie auf Pfeilern, Dumpalme im Hof, Wasserkrüge
    bod(k, 2.95, 2.95, GND); lehm(k, (-.3, 0, -.85), 2.2, 1.35, .9, LEHM2); lehm(k, (1.0, 0, .25), .8, 1.0, 1.3, LEHM2, 0, .05, True, True, False)
    with k.at((-.3, 0, -.25)): [(k.box(LEHM3, (x, 0, 0), (.14, .95, .14), b=.02)) for x in (-.9, -.3, .3, .9)]; bx(k, PALM, (0, .95, -.15), (2.1, .06, .45)); [k.rod(PALM, (x, .98, .1), (x, .98, -.4), .02, 3) for x in [-.95 + i * .19 for i in range(11)]]
    tuer19(k, (-.3, 0, -.4), .36, .7, 0, 0x6a4a2c, T); palme19(k, (-.6, 0, .75), 1.0); [urpu(k, (x, 0, z), .95, 0x8a4a2a, 0xd9b48a) for x, z in ((.3, .6), (.45, .75))]; bogolan(k, (-.3, .9, -.19), .5, .5); mast(k, (1.0, 1.0, .5), 1.0, .44, .3)
def fhome_19_2_c(k):                                                    # c: Gelehrtenhaus mit zwei Geschossen, Fenstererker aus Holz, Dachterrasse mit Turm
    bod(k, 2.95, 2.95, GND); lehm(k, (0, 0, -.55), 2.3, 1.5, 1.4, LEHM3); lehm(k, (.6, 1.5, -.85), .8, .7, .7, LEHM, 0, .05); tuer19(k, (-.5, 0, .15), .36, .7, 0, 0x6a4a2c, T)
    with k.at((.4, 1.0, .17)): bx(k, HOLZ, (0, -.05, .05), (.6, .06, .2)); k.box(0x8a6444, (0, 0, .07), (.55, .42, .16), b=.01); [bx(k, 0x5a3c24, (x, .05, .16), (.025, .32, .01)) for x in (-.2, -.1, 0, .1, .2)]
    [fenster19(k, (x, .55, .155), .16, .2) for x in (.1, .6)]; [book(k, (x, 0, .8), 1.0, .3) for x in (.6,)]; [urpu(k, (x, 0, .7), .9, 0x8a4a2a, 0xd9b48a) for x in (-.95, -.75)]; baobab(k, (.95, 0, 1.0), .6); mast(k, (-1.1, 1.5, -.9), .9, .46, .32)
# ====================================================================== Volksbau: Lehmmoschee
def uniq_19(k):                                                         # Lehmmoschee im Stil des Sahel: erhöhte Plattform, Gebetshalle mit Pfeilerreihen, drei hohe Fronttürme mit Straußeneiern, Toron
    bod(k, 4.45, 4.45, GND, 22); stumpf(k, LEHM2, (0, 0, -.2), 4.2, 3.8, 4.05, 3.65, .35); bx(k, LEHM3, (0, .35, -.2), (4.0, .02, 3.6)); [stu(k, (x, 0, 1.75), .5, 3, .12, .12, LEHM3) for x in (-1.4, 1.4)]
    lehm(k, (0, .35, -.6), 3.6, 1.3, 2.5, LEHM, 0, .08, True, True, True, 'lrh', 'vlrh')
    with k.at((0, .35, .65)):
        [(k.box(LEHM, (x, 0, 0), (.2, 1.4, .16), b=.02), spitze(k, (x, 1.4, 0), .09, .42, LEHM3)) for x in (-1.75, -1.25, -.75, .75, 1.25, 1.75)]
        for x, w, h in ((0, .9, 2.9), (-1.35, .62, 2.1), (1.35, .62, 2.1)):
            stumpf(k, LEHM3, (x, 0, 0), w, .6, w * .72, .44, h)
            with k.at((x, 0, 0)): toron(k, w * .8, .5, h, (.3, .55, .8), 'v', .24, .12)
            [spitze(k, (x + q * w * .26, h, 0), .08 + .02 * (q == 0), .4 + .15 * (q == 0), LEHM3) for q in (-1, 0, 1)]
        tuer19(k, (0, 0, .3), .4, .75, 0, 0x6a4a2c); [tuer19(k, (x, 0, .3), .3, .6, 0, 0x6a4a2c) for x in (-1.35, 1.35)]; [fenster19(k, (0, y, .3), .14, .18) for y in (1.3, 1.9)]
    [mast(k, (e * 1.95, .35, 1.4), 1.6, .62, .42) for e in (1, -1)]; [palme19(k, (e * 1.85, 0, -1.9), .9) for e in (1, -1)]; leute(k, (-.6, .35, 1.4), .3, 0xf2ead6); [book(k, (x, .37, 1.35), .9, .3) for x in (-.4,)]; k.mark('spots', (0, 0, 2.05), PI)
# ====================================================================== Höfe (3 × 3)
def n19_barracks_0(k):                                                  # Lager der Krieger: Lehmhalle, Mattenzaun, Übungsplatz, Speerständer, Lederschilde
    bod(k, 4.45, 4.45, GND); lehm(k, (0, 0, -1.4), 3.6, 1.0, 1.1, LEHM2); [tuer19(k, (x, 0, -.85), .34, .62, 0, 0x6a4a2c, T) for x in (-1.1, 0, 1.1)]; [bogolan(k, (x, .9, -.83), .34, .4) for x in (-.55, .55)]
    sand(k, (0, 0, .5), 2.8, 1.5); stand_(k, (-1.7, 0, -.2), .3, .8, 'spear', 4, HOLZ); [schild19(k, (1.4 + i * .3, .25, -.3), -.2) for i in range(2)]; secco(k, (-2.1, 1.7), (-.6, 1.7)); secco(k, (.6, 1.7), (2.1, 1.7))
    [target(k, (x, 0, 1.2), r, .9) for x, r in ((-.9, .2), (.9, -.2))]; [leute(k, (x, 0, .4), r, T) for x, r in ((-.5, .3), (.5, -.4))]; trommel(k, (1.6, 0, .7)); [mast(k, (e * 2.0, 0, 1.75), 1.6, .6, .4) for e in (1, -1)]; k.mark('spots', (0, 0, 1.3), PI)
def schild19(k, p, ry=0):
    """Runder Lederschild mit Buckel, Rand in Spielerfarbe"""
    with k.at(p, ry, 1, -.25): disc(k, T, (0, 0, 0), .17, 10); disc(k, 0xc9a06a, (0, 0, .006), .14, 10); k.ball(0x8a6a44, (0, 0, .01), .04, 0)
def n19_barracks_1(k):                                                  # Kriegerhof: hohe Lehmhalle mit zwei Türmen, Hofmauer mit Zinnen, Kettenhemden und Speere, Exerzierplatz
    bod(k, 4.45, 4.45, GND); lehm(k, (0, 0, -1.4), 3.0, 1.35, 1.2, LEHM); [lehm(k, (e * 1.75, 0, -1.4), .7, 1.9, .8, LEHM3, 0, .05) for e in (1, -1)]; [tuer19(k, (x, 0, -.8), .38, .7, 0, 0x6a4a2c, T) for x in (-.7, .7)]; [fenster19(k, (e * 1.75, 1.3, -1.0)) for e in (1, -1)]
    [wand19(k, a, b, .55) for a, b in (((-2.1, -.7), (-2.1, 1.8)), ((2.1, -.7), (2.1, 1.8)))]; sand(k, (0, 0, .5), 3.0, 1.6); stand_(k, (1.4, 0, -.25), 0, .8, 'spear', 4, HOLZ)
    with k.at((-1.2, 0, -.3)): [k.rod(HOLZ, (e * .3, 0, 0), (e * .3, .6, 0), .02, 4) for e in (1, -1)]; k.rod(HOLZ, (-.35, .58, 0), (.35, .58, 0), .02, 4); [k.add([(x - .1, .56, .01), (x + .1, .56, .01), (x + .09, .3, .02), (x - .09, .3, .02)], [(0, 1, 2, 3), (3, 2, 1, 0)], 0x8a8c90) for x in (-.13, .13)]
    [schild19(k, (x, .55, -.79), 0) for x in (-1.25, 0, 1.25)]; [leute(k, (x, 0, .6), PI, T) for x in (-.6, 0, .6)]; [mast(k, (e * 1.75, 1.9, -1.4), .9, .55, .38) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n19_range_0(k):                                                     # Schießplatz: Lehmwall mit Scheiben, Schattendach aus Matten, Bogenständer, Köcher
    bod(k, 4.45, 4.45, GND); stumpf(k, LEHM2, (0, 0, -1.75), 4.0, .9, 3.6, .35, .55); [target(k, (x, .1, -1.2), 0, 1.0) for x in (-1.2, 0, 1.2)]; [hayb(k, (x, 0, -1.0), .1) for x in (-.6, .6)]
    with k.at((0, 0, 1.2)): [k.rod(HOLZ, (x, 0, z), (x, .9, z), .035, 4) for x in (-.9, .9) for z in (-.4, .4)]; bx(k, 0xc9a45c, (0, .9, 0), (2.0, .04, 1.0)); [bx(k, T, (x, .94, 0), (.2, .02, 1.0), m='t') for x in (-.6, 0, .6)]
    stand_(k, (-1.6, 0, .4), .3, .8, 'bow', 4, HOLZ); [korb(k, (x, 0, z), 1.0, 0x8a6a44) for x, z in ((1.5, .4), (1.7, .6))]; [leute(k, (x, 0, .3), PI, T) for x in (-.4, .4)]; [mast(k, (e * 1.95, 0, -.4), 1.5, .55, .38) for e in (1, -1)]; baobab(k, (1.8, 0, 1.75), .7); k.mark('spots', (0, 0, 1.8), PI)
def n19_range_1(k):                                                     # Schützenhof: Lehmhalle mit offener Pfeilerfront, Scheiben vor der Hofmauer, Turm mit Spitzen
    bod(k, 4.45, 4.45, GND); wand19(k, (-2.0, -1.95), (2.0, -1.95), .95, LEHM2, .3); [target(k, (x, 0, -1.5), 0, 1.05) for x in (-1.3, -.4, .5)]
    with k.at((0, 0, .7)): stumpf(k, LEHM, (0, 0, -.35), 3.0, .3, 3.0, .26, 1.05); [(k.box(LEHM3, (x, 0, .2), (.22, 1.05, .22), b=.02)) for x in (-1.35, -.45, .45, 1.35)]; bx(k, PALM, (0, 1.05, -.05), (3.1, .08, .9)); zinnen19(k, 3.0, .9, 1.13, LEHM3, seiten='v'); [bogolan(k, (x, .9, -.19), .4, .5) for x in (-.9, 0, .9)]
    lehm(k, (1.65, 0, -1.35), .8, 2.1, .8, LEHM3, 0, .05); mast(k, (1.65, 2.1, -1.35), .8, .5, .36); stand_(k, (-1.5, 0, 1.75), .2, .8, 'bow', 4, HOLZ); k.mark('spots', (0, 0, 1.8), PI)
def ross19(k, p, ry=0, c=0x8a5a34, s=1.):
    """Pferd mit gesteppter Decke in Spielerfarbe und Stirnschmuck"""
    nag(k, p, ry, c, s)
    with k.at(p, ry, s): [k.add([(e * .16, .38, z), (e * .17, .5, z), (e * .17, .5, z + .14), (e * .16, .38, z + .14)], [(0, 1, 2, 3)[::e]], 0xf2ead6) for e in (1, -1) for z in (-.12,)]; k.ball(GOLD_, (0, .62, .41), .02, 0)
def n19_stable_0(k):                                                    # Pferch: Lehmmauer, Schattendach aus Matten, Pferde mit Decken, Tränke, Heu
    bod(k, 4.45, 4.45, GND); [wand19(k, a, b, .5, LEHM2, .22, False) for a, b in (((-2.0, -1.0), (2.0, -1.0)), ((-2.0, -1.0), (-2.0, 1.75)), ((2.0, -1.0), (2.0, 1.75)), ((-2.0, 1.75), (-.5, 1.75)), ((.5, 1.75), (2.0, 1.75)))]
    with k.at((0, 0, -1.55)): [k.rod(HOLZ, (x, 0, .3), (x, .9, .3), .04, 5) for x in (-1.6, 0, 1.6)]; stumpf(k, LEHM2, (0, 0, -.25), 3.5, .3, 3.5, .24, .9); bx(k, 0xc9a45c, (0, .9, .0), (3.5, .05, .8)); zinnen19(k, 3.4, .3, .9, LEHM2, seiten='v')
    [ross19(k, (x, 0, z), r, c) for x, z, r, c in ((-1.0, .2, .4, 0x8a5a34), (.2, .55, -.3, 0xe8e0d0), (1.2, .0, 2.6, 0x3a2a22))]; trough(k, (0, 0, -.65), 0, .9, HOLZ); hayb(k, (-1.5, 0, 1.2)); [mast(k, (e * 2.0, .5, 1.75), 1.2, .5, .36) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
def n19_stable_1(k):                                                    # Reiterhof: hoher Lehmstall mit Boxen und Spitzen, Hofmauer, Brunnen, Pferd mit Prunkdecke
    bod(k, 4.45, 4.45, GND); lehm(k, (0, 0, -1.45), 3.8, 1.2, 1.1, LEHM); boxen(k, (0, 0, -.9), 4, 3.2, .8, (0x8a5a34, 0xe8e0d0, None, 0x3a2a22), HOLZ, 0xa07848, DUNK)
    [wand19(k, a, b, .6) for a, b in (((-2.0, -.75), (-2.0, 1.8)), ((2.0, -.75), (2.0, 1.8)))]; brunnen19(k, (1.3, 0, .5), .8); ross19(k, (-.5, 0, .7), .5, 0xd8c3a0); trough(k, (-1.4, 0, .4), PI / 2, .8, HOLZ); palme19(k, (1.6, 0, 1.5), .9); [mast(k, (e * 2.0, .6, 1.8), 1.2, .5, .36) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n19_market_0(k):                                                    # Markt: Salzplatten, Goldstaub, Kolanüsse, Stoffe und Kalebassen unter Mattendächern, Esel mit Lasten
    bod(k, 4.45, 4.45, GND)
    for x in (-1.1, 1.1):
        with k.at((x, 0, -1.3)): [k.rod(HOLZ, (q * .7, 0, z), (q * .7, .85, z), .03, 4) for q in (1, -1) for z in (-.4, .4)]; bx(k, 0xc9a45c, (0, .85, 0), (1.6, .04, 1.0)); bx(k, T, (0, .89, 0), (1.6, .02, .2), m='t')
    salz(k, (-1.4, 0, -1.3), 4, .1); salz(k, (-.85, 0, -1.4), 3, -.1); gold19(k, (1.0, 0, -1.4)); [korb(k, (x, 0, -1.15), .9, f) for x, f in ((1.4, 0xb04a3a), (.65, 0xe8c95a))]
    [kalebasse(k, (x, 0, z)) for x, z in ((-1.2, .3), (-1.0, .45), (-.8, .3))]; bx(k, 0x8a3a2a, (1.0, 0, .35), (.9, .02, .6)); [bogolan(k, (1.0 + x, .5, .1), .3, .4, 0, c) for x, c in ((-.3, T), (.05, 0x6a4a2c), (.38, INDIGO))]; [k.rod(HOLZ, (1.0 + x, 0, .1), (1.0 + x, .52, .1), .015, 3) for x in (-.5, .55)]
    [urpu(k, (x, 0, z), 1.0, 0x8a4a2a, 0xd9b48a) for x, z in ((-1.8, .9), (-1.6, 1.05))]; [esel(k, (x, 0, z), r) for x, z, r in ((-.5, 1.7, 1.5), (.3, 1.85, 1.6))]; [leute(k, (x, 0, z), PI, c) for x, z, c in ((-1.0, -.6, T), (1.1, -.6, INDIGO), (.0, .3, T))]; [mast(k, (e * 2.0, 0, -.3), 1.6, .62, .42) for e in (1, -1)]; k.mark('spots', (0, 0, 1.2), PI)
def n19_market_1(k):                                                    # Markthalle: Lehmbau mit Arkade, Lagerräume, Salzstapel, Waage, Kamel-Lastplatz
    bod(k, 4.45, 4.45, GND); lehm(k, (0, 0, -1.5), 3.6, 1.15, 1.1, LEHM); [tuer19(k, (x, 0, -.95), .36, .6, 0, 0x6a4a2c, T) for x in (-1.2, 0, 1.2)]
    with k.at((0, 0, -.7)): [k.box(LEHM3, (x, 0, 0), (.16, .9, .16), b=.02) for x in (-1.6, -.8, 0, .8, 1.6)]; bx(k, PALM, (0, .9, -.1), (3.4, .06, .5)); zinnen19(k, 3.3, .3, .96, LEHM3, seiten='v')
    [salz(k, (x, 0, .3), 5, r) for x, r in ((-1.4, .1), (-.9, -.1))]; gold19(k, (.3, 0, .2)); nag(k, (1.3, 0, .9), .4, 0xc9a06a, 1.05, True, 0x6a4a3a, 'camel'); [ballen(k, (x, 0, 1.2), .9) for x in (.6, .85)]
    [esel(k, (-1.2, 0, 1.4), 1.3)]; [mast(k, (e * 2.0, 0, -.5), 1.6, .62, .42) for e in (1, -1)]; leute(k, (0, 0, .5), PI, T); k.mark('spots', (0, 0, 1.6), PI)
def n19_temple_0(k):                                                    # Heilstätte: Rundhütte der Heiler, Kräutergarten, Kessel, Schattenbaum
    bod(k, 4.45, 4.45, GND); lehm(k, (1.0, 0, -1.35), 1.8, .95, 1.1, LEHM3); tuer19(k, (1.0, 0, -.8), .34, .6, 0, 0x6a4a2c, T); heil(k, (1.0, 1.2, -.78), .14); rundhaus(k, (-1.2, 0, -1.2), .62, .8, LEHM2, None, .3)
    beet(k, (-1.2, 0, .5), 1.1, .6, 5, 0, (0x8e6bd8, 0x7fae4a, 0xf2b705, 0x5f9440), LEHM2); beet(k, (1.1, 0, .55), 1.1, .6, 5, 0, (0xd34a7a, 0x7fae4a, 0xf2b705), LEHM2); kessel(k, (0, 0, .3), .9); baobab(k, (-1.75, 0, 1.6), .8); [kalebasse(k, (x, 0, 1.4)) for x in (.2, .4)]; mast(k, (1.95, 0, .9), 1.3, .5, .36); leute(k, (.3, 0, 1.0), PI, T); k.mark('spots', (0, 0, 1.9), PI)
def n19_temple_1(k):                                                    # Haus der Heilung: Lehmhof mit Galerie, Brunnen, Kräutergarten, Palmen
    bod(k, 4.45, 4.45, GND); lehm(k, (0, 0, -1.5), 3.6, 1.3, 1.1, LEHM3); heil(k, (0, 1.4, -.93), .16); [tuer19(k, (x, 0, -.95), .34, .6, 0, 0x6a4a2c, T) for x in (-1.0, 1.0)]
    with k.at((0, 0, -.65)): [k.box(LEHM, (x, 0, 0), (.16, .9, .16), b=.02) for x in (-1.6, -.8, 0, .8, 1.6)]; bx(k, PALM, (0, .9, -.1), (3.4, .06, .5))
    brunnen19(k, (0, 0, .5), .9); [beet(k, (e * 1.3, 0, .6), 1.0, .55, 4, 0, (0x8e6bd8, 0x7fae4a, 0xf2b705), LEHM2) for e in (1, -1)]; [palme19(k, (e * 1.85, 0, 1.6), .9) for e in (1, -1)]; kessel(k, (0, 0, 1.6), .9); [mast(k, (e * 1.95, 0, -.4), 1.3, .5, .36) for e in (1, -1)]; k.mark('spots', (0, 0, 1.9), PI)
def n19_siege_0(k):                                                     # Werkplatz für Belagerungsgerät: Mattendach, Holz, Seile, Katapult in Arbeit
    bod(k, 4.45, 4.45, GND)
    with k.at((0, 0, -1.42)): [k.rod(HOLZ, (x, 0, .45), (x, 1.0, .45), .05, 5) for x in (-1.7, -.55, .55, 1.7)]; stumpf(k, LEHM2, (0, 0, -.3), 3.7, .32, 3.7, .28, 1.0); bx(k, 0xc9a45c, (0, 1.0, .05), (3.8, .05, 1.0)); brt(k, (-1.0, 0, 0), 5, .5, 1.0); [k.cyl(0xc9b07a, (x, 0, .1), .2, .12, 9) for x in (.5, .95)]
    onager(k, (-.8, 0, .55), .35, 1.1); [k.rock(0x8a7a6a, (x, 0, z), .16, 9) for x, z in ((.9, .4), (1.25, .6), (1.05, .78))]; stp(k, (1.3, 0, 1.6), 2, 3, .9, .08, .2, HOLZ, 0xb89a5c); lg(k, (-.2, 0, 1.5), 1.1, .1, .3, HOLZ); leute(k, (.3, 0, .9), .4, T); mast(k, (-1.95, 0, 1.4), 1.5, .55, .38); k.mark('spots', (.2, 0, 1.0), PI)
# ====================================================================== kleine Bauten
def n19_tower_0(k):                                                     # Ausguck: geböschter Lehmturm mit Toron, Leiter, Mattenschutz oben
    bod(k, 2.85, 2.85, GND); stumpf(k, LEHM, (0, 0, -.15), 1.2, 1.2, .8, .8, 2.4, 0, None, False, .04); toron(k, 1.0, 1.0, 2.4, (.3, .55, .8), 'vlr', .3, .13); zinnen19(k, .8, .8, 2.4, LEHM3)
    [spitze(k, (x, 0, z - .15), .11, 2.75, LEHM3) for x in (-.55, .55) for z in (-.55, .55)]; tuer19(k, (0, 0, .43), .3, .55, -.0); ladder(k, (.65, 0, .55), (.45, 2.3, .2)); mast(k, (0, 2.4, -.15), .9, .5, .34); k.mark('spots', (0, 0, 1.15), PI)
def n19_tower_1(k):                                                     # Wachturm: hoher Lehmturm mit Pfeilern, Spitzen und Straußeneiern, Fenster, Fahnen
    bod(k, 2.85, 2.85, GND); lehm(k, (0, 0, -.1), 1.4, 2.9, 1.4, LEHM, 0, .12); [fenster19(k, (0, y, .465), .18, .24) for y in (1.5, 2.2)]; tuer19(k, (0, 0, .5), .36, .66, 0, 0x6a4a2c, T)
    [(k.box(LEHM3, (x, 0, .52), (.14, 3.0, .1), b=.02), spitze(k, (x, 3.0, .55), .07, .35, LEHM3)) for x in (-.45, .45)]; [mast(k, (e * .85, 0, .8), 1.5, .45, .32) for e in (1, -1)]; k.mark('spots', (0, 0, 1.2), PI)
def n19_arms_0(k):                                                      # Schmiede: Lehmofen mit Blasebälgen aus Leder, Amboss, Speerspitzen, Mattendach
    bod(k, 2.85, 2.85, GND); lehm(k, (-.5, 0, -.8), 1.5, .85, .7, LEHM2, 0, .05, True, True, False)
    with k.at((.6, 0, -.3)): lat(k, [(.3, 0), (.26, .5), (.14, .9), (.1, 1.0)], [LEHMD, LEHM2, LEHMD], 9, cap=DUNK); k.ball(0xffb04a, (0, 1.02, 0), .08, 0, m='g'); k.mark('fire', (0, 1.05, 0)); k.mark('smoke', (0, 1.25, 0)); [k.blob(0x8a6a44, (e * .32, .12, .2), (.1, .08, .12), 1, .05) for e in (1, -1)]; [k.rod(HOLZ, (e * .32, .2, .2), (e * .32, .35, .3), .015, 3) for e in (1, -1)]
    bx(k, 0x5a5650, (-.3, 0, .5), (.3, .25, .2)); bx(k, 0x6a6660, (-.3, .25, .5), (.38, .05, .14)); stand_(k, (-.6, 0, -.2), 0, .8, 'spear', 4, HOLZ); [k.cone(0x8a8c90, (x, .02, .85), .02, .12, 4, (PI / 2, 0, 0)) for x in (.2, .3, .4)]; leute(k, (.0, 0, .3), .3, T); mast(k, (1.15, 0, .95), 1.3, .45, .32); k.mark('spots', (0, 0, 1.15), PI)
def n19_know_0(k):                                                      # Haus der Gelehrten: Lehmbau mit Turmspitze, Regale mit Handschriften, Lehrer unter dem Baum, Schreibtafeln
    bod(k, 2.85, 2.85, GND); lehm(k, (-.15, 0, -.65), 2.0, 1.15, 1.05, LEHM3); tuer19(k, (-.15, 0, -.12), .36, .66, 0, 0x6a4a2c, T)
    with k.at((.55, 1.15, -.75)): stumpf(k, LEHM, (0, 0, 0), .55, .55, .4, .4, .75); toron(k, .48, .48, .75, (.5,), 'vlr', .2, .1); spitze(k, (0, .75, 0), .12, .35, LEHM3)
    with k.at((-.85, 0, .65)): bx(k, HOLZ, (0, 0, 0), (.5, .5, .2)); [bx(k, c, (-.15 + i * .1, .1 + j * .2, .09), (.08, .14, .03)) for i, c in enumerate((0xb5482f, 0x8a6a44, 0xd9c7a0, 0x6a4a2c)) for j in range(2)]
    [k.box(0xd9c7a0, (x, 0, .75), (.12, .02, .2), b=0) for x in (.2, .45, .7)]; leute(k, (.45, 0, .4), PI * 0, 0xf2ead6); [leute(k, (x, 0, 1.0), PI, T, 0x6a4430, .8) for x in (.25, .65)]; book(k, (.0, 0, .9), .9, .2); mast(k, (1.15, 0, -.1), 1.4, .45, .32); k.mark('spots', (0, 0, 1.2), PI)
def n19_castle_0(k):                                                    # Festung (Tata): geböschte Lehmmauern mit runden Bastionen und Spitzen, Torbau, Bergfried mit Pfeilern
    bod(k, 6.0, 6.0, GND, 24); W = 2.6
    for a, b in (((-W, -W), (W, -W)), ((-W, -W), (-W, W)), ((W, -W), (W, W)), ((-W, W), (-.7, W)), ((.7, W), (W, W))): wand19(k, a, b, 1.1, LEHM, .5)
    for x, z in ((-W, -W), (W, -W), (-W, W), (W, W)): lat(k, [(.55, 0), (.45, 1.5)], LEHM2, 10, (x, 0, z), cap=LEHM3); [spitze(k, (x + math.sin(a) * .4, 1.5, z + math.cos(a) * .4), .07, .3, LEHM3, False) for a in (0, 1.6, 3.2, 4.8)]
    for e in (1, -1): lehm(k, (e * .9, 0, W), .7, 1.9, .9, LEHM3, 0, .06); mast(k, (e * .9, 1.9, W), 1.0, .6, .4)
    lehm(k, (0, 0, -.9), 2.6, 2.2, 2.0, LEHM, 0, .1); lehm(k, (0, 2.2, -1.1), 1.2, .9, 1.0, LEHM3, 0, .05); tuer19(k, (0, 0, .03), .5, .9, 0, 0x6a4a2c, T); [fenster19(k, (x, 1.5, .02), .18, .24) for x in (-.7, .7)]; mast(k, (0, 3.1, -1.1), 1.0, .62, .42)
    [lehm(k, (e * 1.6, 0, .6), .8, 1.0, 1.0, LEHM2, 0, .05) for e in (1, -1)]; [palme19(k, (x, 0, 1.6), .9) for x in (-1.6, 1.6)]; brunnen19(k, (.0, 0, 1.4), .85); k.mark('spots', (0, 0, 2.75), PI)
def n19_store_0(k):                                                     # Speicher: Reihe runder und eckiger Kornspeicher, Lehmlager, Säcke und Kalebassen
    bod(k, 4.4, 2.9, GND); [speicher(k, (x, 0, -.65), 1.2, i % 2 == 1) for i, x in enumerate((-1.8, -1.15, -.5))]; lehm(k, (1.1, 0, -.6), 1.6, .95, 1.05, LEHM, 0, .05); tuer19(k, (1.1, 0, -.08), .34, .6, 0, 0x6a4a2c, T)
    [sck(k, (x, 0, z), 1.0) for x, z in ((-1.6, .55), (-1.35, .7), (-1.5, .85))]; [kalebasse(k, (x, 0, z)) for x, z in ((-.6, .6), (-.4, .75))]; korb(k, (.2, 0, .7), 1.0, 0xe8c95a); leute(k, (.8, 0, .7), .3, T); mast(k, (2.0, 0, .9), 1.5, .55, .38); k.mark('spots', (0, 0, .95), PI)
def n19_wood_0(k):                                                      # Holzplatz: Mattendach, Stämme, Palmholz für Toron, Dumpalmen und Akazie
    bod(k, 4.4, 2.9, GND)
    with k.at((-1.1, 0, -.65)): [k.rod(HOLZ, (x, 0, z), (x, .9, z), .04, 5) for x in (-.8, .8) for z in (-.3, .45)]; bx(k, 0xc9a45c, (0, .9, .07), (1.8, .04, 1.0)); brt(k, (0, 0, .0), 5, .5, 1.0)
    stp(k, (1.0, 0, -.75), 3, 4, 1.5, .1, 0, BARK, HOLZ); [k.rod(PALM, (x, .05, .6), (x + .8, .05, .7), .035, 4) for x in (-.4, -.35, -.3)]; axe(k, (-.6, .05, .75), .4, .3, .55); [palme19(k, (x, 0, z), .9) for x, z in ((1.9, .75), (-1.95, .85))]; baobab(k, (1.4, 0, 1.0), .6); leute(k, (.5, 0, .9), .6, T); mast(k, (.95, 0, 1.0), 1.3, .5, .34); k.mark('spots', (.2, 0, .95), PI)
def n19_stone_0(k):                                                     # Lehmgrube und Ziegelplatz: Formen, trocknende Lehmziegel, Lateritblöcke, Wasserkrüge
    bod(k, 4.4, 2.9, GND); [k.rock(mix(0x9a5a3a, 0x7a4a30, k.R()), (x, 0, z), (w, h, d), 12) for x, z, w, h, d in ((-1.5, -1.0, .7, .8, .5), (-.6, -1.1, .65, 1.0, .45), (.3, -1.05, .6, .75, .5), (1.2, -1.1, .55, .6, .45))]
    bx(k, LEHMD, (-1.2, 0, .5), (1.0, .07, .8)); bx(k, 0x6a4030, (-1.2, .07, .5), (.85, .01, .65)); [bx(k, mix(LEHM, LEHM2, k.R()), (x, 0, z), (.18, .08, .1)) for x in (.0, .25, .5, .75, 1.0) for z in (.3, .5, .7)]
    [bx(k, LEHM2, (1.6, i * .08, .6), (.4, .08, .3)) for i in range(4)]; bx(k, HOLZ, (-.4, 0, .9), (.3, .05, .14)); [urpu(k, (x, 0, .95), .9, 0x8a4a2a, 0xd9b48a) for x in (-1.9, -1.7)]; leute(k, (-.6, 0, .6), .3, T); mast(k, (2.0, 0, -.6), 1.5, .5, .34); k.mark('spots', (.4, 0, .95), PI)
def n19_harbor_0(k):                                                    # Flusshafen am Niger: Lehmkai mit Treppe, Lagerhaus mit Toron, Pirogen mit Mattendach, Netze
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, GND)
    see(k); stumpf(k, LEHM2, (0, -.45, -.25), 4.4, 1.1, 4.3, 1.0, .67); bx(k, LEHM3, (0, .2, -.25), (4.3, .02, 1.0)); [steg(k, x, .7, .25, 2.7, (0xb89a5c, 0xa07848), HOLZ) for x in (-1.45, .45)]; stu(k, (1.5, -.45, .55), .5, 5, .1, .13, LEHM3)
    lehm(k, (-.6, 0, -1.85), 2.4, 1.0, 1.0, LEHM); [tuer19(k, (x, 0, -1.35), .34, .6, 0, 0x6a4a2c, T) for x in (-1.2, 0)]; speicher(k, (1.5, 0, -1.9), 1.1); [pirogue(k, (x, .22, -.3), PI / 2 + r, 1.3, d) for x, r, d in ((-.1, 0, True), (.95, .12, False))]
    with k.at((1.6, -.45, 2.25)): lat(k, [(.42, 0), (.32, 1.5)], LEHM, 9, cap=LEHM3); spitze(k, (0, 1.5, 0), .14, .4, LEHM3); k.ball(0xffb04a, (0, 1.2, .35), .06, 0, m='g'); k.mark('fire', (0, 1.2, .35))
    net(k, (-1.5, .2, -.75), .9, .55, 0, 0xc9b07a, T); [salz(k, (x, .22, -.5), 3, .1) for x in (-.8,)]; [urpu(k, (x, .2, -.35), .9, 0x8a4a2a, 0xd9b48a) for x in (-2.0, -.5)]; [mast(k, (x, .2, .1), 1.5, .62, .42) for x in (-2.0, 2.0)]; palme19(k, (-1.9, 0, -2.4), .8); leute(k, (.45, .2, .0), 0, T); k.mark('spots', (-.4, .2, .1), PI)
# ====================================================================== Mauern und Tor
def n19_walls_c(k):
    k.ao = .6; k.aos = .55; stumpf(k, LEHM2, (0, 0, 0), .74, .74, .56, .56, 1.15); toron(k, .65, .65, 1.15, (.55,), 'vlrh', .3, .1); spitze(k, (0, 1.15, 0), .14, .3, LEHM3, True); k.rod(HOLZ, (.2, 1.0, .2), (.2, 1.38, .2), .02, 4); k.add([(.2, 1.38, .2), (.42, 1.33, .2), (.2, 1.25, .2)], [(0, 1, 2), (2, 1, 0)], T, 't', jit=0)
def n19_walls_a(k):
    k.ao = .6; k.aos = .35; stumpf(k, LEHM2, (.375, 0, 0), .75, .5, .75, .36, .92)
    with k.at((.375, 0, 0)): zinnen19(k, .66, .3, .92, LEHM3, .36, .11, 'v')
def n19_gates(k):                                                       # Tor: zwei geböschte Lehmtürme mit Pfeilerspitzen und Toron, Durchgang mit Holzsturz und Bogenschmuck
    bod(k, 4.4, 1.5, GND, 18); k.ao = .9; k.aos = .5
    for s in (1, -1):
        stumpf(k, LEHM2, (s * 1.95, 0, 0), .6, .5, .6, .38, .92); x = s * 1.25
        lehm(k, (x, 0, 0), .9, 2.3, 1.3, LEHM, 0, .1); [bogolan(k, (x, 1.7, e * .58), .4, .55, 0 if e > 0 else PI) for e in (1, -1)]; mast(k, (x, 2.62, 0), .7, .55, .38)
    lehm(k, (0, 1.38, 0), 1.75, .75, 1.0, LEHM3, 0, .04, True, True, False, 'vh', 'vh', False); bx(k, PALM, (0, 1.3, 0), (1.7, .1, 1.05)); [bogen(k, (0, 1.2, .53), .7, LEHM3) for e in (1,)]
    with k.part('door', (0, 0, 0)): [bx(k, mix(HOLZ, 0x8a6440, k.R()), (-.66 + i * .19, .04, 0), (.15, 1.2, .08)) for i in range(8)]; [bx(k, 0x5a3c24, (0, y, 0), (1.52, .05, .11)) for y in (.25, .65, 1.05)]; [k.ball(0xc9b07a, (x, y, .06), .02, 0) for x in (-.5, -.15, .15, .5) for y in (.25, .65, 1.05)]
# ====================================================================== Verzeichnis
_G = dict(globals())
ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_19|fhome_19_\d(_[bc])?|uniq_19|n19_\w+)$', n)}
