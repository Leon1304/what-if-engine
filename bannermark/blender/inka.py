# Volk 16 Inka (Tawantinsuyu, 15./16. Jahrhundert), frei nach der Geschichte: fugenloses Mauerwerk (Kissenquader und Polygonalsteine), trapezförmige Türen, Fenster und Nischen,
# steile Strohdächer aus Ichu-Gras mit Steingiebeln und Bindepflöcken, Terrassenfelder (Andenes), Rundspeicher (Qollqa), Kancha-Höfe, Wasserrinnen, Hängebrücken aus Gras, Lamas.
# Spielerfarbe in Türvorhängen, Tüchern, Bändern und Fahnen. Haupthallen, Wohnhäuser (je Stufe drei Varianten: fhome_16_<stufe>, …_b, …_c), Volksbau Bergfestung, alle Bauten, Mauern, Tor.
from imm import *
AND, AND2, FUGE, FEIN, FEIN2, FUGE2 = 0xc7bca5, 0xaea38d, 0x7f7666, 0xd8ceb6, 0xc6bba1, 0x9c927f      # Andesit (Polygonalsteine), Kissenquader, Fugen
PIR, PIR2, MOERT = 0xae9d80, 0x93836b, 0x8c7152                                                    # Feldstein mit Lehmmörtel
ICHU, ICHU2, ICHU3 = 0xd9ba66, 0xbf9e48, 0xe2c77e
ROTP, GELB, SCHW, WEI, DUNK = 0xb5482f, 0xe6b83a, 0x2a2422, 0xf2ead6, 0x2e241c
GR, GR2, ERDE, HOLZ = 0x86ab4c, 0x6e9640, 0x8f6c46, 0x8a6440
GND = 0xb8a477
DACH = (ICHU, ICHU2, ICHU3, .14, .07, .38)                                                        # Stroh als Dachfläche (slope)
# ====================================================================== Mauerwerk
def stein(k, x0, y0, x1, y1, c, art):
    """Ein Stein als flaches Kissen: Rand an der Wand, Mitte vorgewölbt; poly = mit schräg gekappten Ecken (Polygonalmauer)"""
    w, h = x1 - x0, y1 - y0
    if w < .03 or h < .03: return
    if art == 'poly':
        P = []; q = min(w, h) * .38
        for (cx, cy), (dx, dy) in (((x0, y0), (1, 1)), ((x1, y0), (-1, 1)), ((x1, y1), (-1, -1)), ((x0, y1), (1, -1))):
            if k.r.random() < .55: a, b = k.R(.25, 1) * q, k.R(.25, 1) * q; P += [(cx, cy + dy * b), (cx + dx * a, cy)] if dx * dy > 0 else [(cx + dx * a, cy), (cx, cy + dy * b)]
            else: P.append((cx, cy))
    elif art == 'fein': P = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    else: P = [(x0 + k.R(0, .02), y0), (x1, y0 + k.R(0, .02)), (x1 - k.R(0, .02), y1), ((x0 + x1) / 2, y1 + k.R(-.01, 0)), (x0, y1 - k.R(0, .03))]
    z = {'fein': .016, 'poly': .026, 'pirca': .03}[art]; m = (sum(p[0] for p in P) / len(P), sum(p[1] for p in P) / len(P)); n = len(P)
    k.add([(x, y, .004) for x, y in P] + [(m[0], m[1], z)], [(i, (i + 1) % n, n) for i in range(n)], c, jit=.05)
def flaeche(k, L, H, art='poly', c=AND, c2=AND2, y0=0.):
    """Steine auf einer Wandfläche (Ebene z = 0, Blick +z, von −L/2 bis L/2, Höhe y0 bis y0 + H). fein: Reihen nach oben niedriger"""
    rh = {'fein': .22, 'poly': .3, 'pirca': .2}[art]; n = max(1, round(H / rh)); g = {'fein': .016, 'poly': .02, 'pirca': .026}[art]
    W = [1.35 - .6 * i / (n - 1) for i in range(n)] if art == 'fein' and n > 1 else [k.R(.75, 1.25) for _ in range(n)]; Y = [y0]; [Y.append(Y[-1] + H * w / sum(W)) for w in W]
    a, b = {'fein': (.32, .56), 'poly': (.26, .56), 'pirca': (.18, .34)}[art]
    for r in range(n):
        x = -L / 2; first = True
        while x < L / 2 - .01:
            x1 = x + k.R(a, b) * (.5 if first and r % 2 else 1); first = False
            if x1 > L / 2 - a * .5: x1 = L / 2
            stein(k, x + g / 2, Y[r] + g / 2, x1 - g / 2, Y[r + 1] - g / 2, mix(c, c2, k.R()), art); x = x1
def klotz(k, p, w, h, d, cs, ct, ry=0):
    """Quader ohne Unterseite: Seiten cs, Deckel ct"""
    with k.at(p, ry): x, z = w / 2, d / 2; k.add([(-x, 0, z), (x, 0, z), (x, h, z), (-x, h, z), (-x, 0, -z), (x, 0, -z), (x, h, -z), (-x, h, -z)], [(0, 1, 2, 3), (1, 5, 6, 2), (5, 4, 7, 6), (4, 0, 3, 7)], cs); k.add([(-x, h, z), (x, h, z), (x, h, -z), (-x, h, -z)], [(0, 1, 2, 3)], ct)
FARBE = {'fein': (FEIN, FEIN2, FUGE2), 'poly': (AND, AND2, FUGE), 'pirca': (PIR, PIR2, MOERT)}
def mauer(k, p, w, h, d, art='poly', ry=0, seiten='vlr', c=None, c2=None, deck=None):
    """Mauerblock mit Steinen auf den Seiten v(orn) h(inten) l(inks) r(echts); p = Mitte unten"""
    C = FARBE[art]; c = c or C[0]; c2 = c2 or C[1]
    with k.at(p, ry):
        klotz(k, (0, 0, 0), w, h, d, C[2], deck or tint(c, .96))
        for s, (q, L, r) in (('v', ((0, 0, d / 2), w, 0)), ('h', ((0, 0, -d / 2), w, PI)), ('r', ((w / 2, 0, 0), d, PI / 2)), ('l', ((-w / 2, 0, 0), d, -PI / 2))):
            if s in seiten:
                with k.at(q, r): flaeche(k, L, h, art, c, c2)
def tuer(k, p, w=.36, h=.62, ry=0, c=DUNK, dj=False, sturz=None, vorhang=None, z=.034, rahmen=FEIN):
    """Trapezförmige Öffnung (Tür, Fenster, Nische) auf einer Wandfläche, p = Mitte unten; dj = doppelter Türrahmen, vorhang = Tuch im oberen Teil"""
    wt = w * .74; T_ = lambda a, b, hh, zz: [(-a / 2, 0, zz), (a / 2, 0, zz), (b / 2, hh, zz), (-b / 2, hh, zz)]
    with k.at(p, ry):
        if dj: k.add(T_(w + .17, wt + .15, h + .1, z - .006), [(0, 1, 2, 3)], tint(rahmen, .9), jit=.02)
        k.add(T_(w + .06, wt + .05, h + .04, z - .003), [(0, 1, 2, 3)], rahmen, mt(rahmen), jit=.02); k.add(T_(w, wt, h, z), [(0, 1, 2, 3)], c, mt(c), jit=.02)
        if vorhang is not None: f = .62; a = w - (w - wt) * (1 - f); k.add([(-a / 2, h * (1 - f), z + .004), (a / 2, h * (1 - f), z + .004), (wt / 2, h, z + .004), (-wt / 2, h, z + .004)], [(0, 1, 2, 3)], vorhang, mt(vorhang), jit=.02); k.add([(-a / 2, h * (1 - f) - .03, z + .005), (a / 2, h * (1 - f) - .03, z + .005), (a / 2, h * (1 - f), z + .005), (-a / 2, h * (1 - f), z + .005)], [(0, 1, 2, 3)], GELB, jit=0)
        if sturz: pl(k, sturz, (0, h + .02, z - .01), (wt + .24, .09, .045))
def nischen(k, p, L, n, h=.3, w=.2, ry=0, c=0x5f5244):
    with k.at(p, ry): [tuer(k, (-L / 2 + L * (i + .5) / n, 0, 0), w, h, 0, c) for i in range(n)]
def dach(k, p, w, d, h, ry=0, over=.12, giebel=AND, pflock=True, band=None):
    """Steiles Strohdach, First entlang x, auf Steingiebeln mit Bindepflöcken; p = Mitte auf Traufhöhe"""
    rf(k, DACH, p, w - .04, d, h, over, ry, 4, .3, band, None, .1, ICHU2)
    if giebel is not None:
        with k.at(p, ry):
            for e in (1, -1):
                with k.at((e * (w / 2 - .055), 0, 0), PI / 2): k.gablewall(giebel, (0, 0, 0), d - .02, h * .97, .11)
                pflock and [k.rod(tint(giebel, .9), (e * (w / 2 - .02), h * f, z), (e * (w / 2 + .09), h * f - .01, z), .026, 4) for f, z in ((.35, -d * .18), (.35, d * .18), (.66, 0))]
def kegel(k, p, r, h, n=9, rows=3, fine=1.15):
    """Kegeldach aus Stroh mit Bund an der Spitze"""
    cf(k, DACH, p, r, h, max(7, n - 1), rows, None, 0., None); k.cone(ICHU2, (p[0], p[1] + h - .1, p[2]), .09, .22, 6); k.cyl(ROPE, (p[0], p[1] + h - .1, p[2]), .065, .04, 6)
def walm(k, p, w, d, h, ry=0, over=.16): wf(k, DACH, p, w, d, h, over, ry, 3, .34, None, ICHU2)
def rund(k, p, r, h, art='pirca', n=10, steine_=14):
    """Runder Mauerkörper mit einzelnen vorstehenden Steinen"""
    C = FARBE[art]
    with k.at(p):
        lat(k, [(r * 1.04, 0), (r, h)], mix(C[1], C[2], .3), n, cap=tint(C[0], .95)); [lat(k, [(r * 1.012, y), (r * 1.012, y + .09)], mix(C[0], C[1], k.R()), n, (0, 0, 0), k.R(), False) for y in [h * (i + .2) / 4 for i in range(4)]]
        for _ in range(steine_): a = k.R(0, TAU); pl(k, mix(C[0], C[1], k.R()), (math.sin(a) * r * 1.01, k.R(.04, h - .14), math.cos(a) * r * 1.01), (k.R(.12, .2), k.R(.07, .11), .03), a)
def qollqa(k, p, r=.42, h=.62, art='pirca', tuer_=True):
    """Rundspeicher mit Kegeldach aus Stroh"""
    rund(k, p, r, h, art, 10, 10); kegel(k, (p[0], p[1] + h - .02, p[2]), r * 1.32, r * 1.35, 9, 3, 1.0)
    tuer_ and tuer(k, (p[0], p[1] + .08, p[2] + r + .0), .2, .3, 0, DUNK, z=.01)
def eckspeicher(k, p, w=.8, d=.6, h=.62, ry=0):
    """Rechteckiger Speicher mit Walmdach"""
    with k.at(p, ry): mauer(k, (0, 0, 0), w, h, d, 'pirca', 0, 'vlr'); walm(k, (0, h, 0), w, d, .42, 0, .12); tuer(k, (0, h * .4, d / 2), .16, .2, 0, DUNK, z=.03)
def treppe(k, p, w, n, h, d, ry=0, c=FEIN2):
    """Steintreppe, steigt nach −z an; p = Mitte vorn unten"""
    with k.at(p, ry): [bx(k, mix(c, FUGE2, k.R(0, .3)), (0, 0, -d * (n - i) / 2 - d * i), (w, (i + 1) * h, d * (n - i))) for i in range(n)]
def terrasse(k, p, w, d, n, h, ry=0, art='poly', feld=1, oben=None):
    """Andenes: n Stufen, die nach hinten (−z) ansteigen; vorn Mauern, oben Felder. feld 0 Kartoffeln, 1 Mais, 2 Quinoa, None Gras"""
    q = d / n
    with k.at(p, ry):
        for i in range(n):
            z0 = d / 2 - i * q; L = d - i * q; mauer(k, (0, 0, z0 - L / 2), w, (i + 1) * h, L, art, 0, 'v' + ('lr' if i == 0 else ''), deck=GR)
            if feld is not None: acker(k, (0, (i + 1) * h, z0 - q / 2 - .03), w - .2, q - .16, (feld + i) % 3)
def acker(k, p, w, d, art=0, ry=0):
    """Feld mit Reihen: 0 Kartoffeln, 1 Mais, 2 Quinoa"""
    with k.at(p, ry):
        bx(k, ERDE, (0, 0, 0), (w, .065, d)); n = max(1, round(d / .2)); m = max(2, round(w / .17))
        for j in range(n):
            z = -d / 2 + d * (j + .5) / n
            for i in range(m):
                x = -w / 2 + w * (i + .5) / m + k.R(-.02, .02)
                if art == 0: lat(k, [(.055, .03), (.0, .1)], mix(0x5f9a3e, 0x8cbc52, k.R()), 5, (x, 0, z), k.R(), False)
                elif art == 1: k.rod(0x9ab04a, (x, .03, z), (x, .3, z), .012, 3); k.add([(x, .14, z), (x + .09, .2, z + .03), (x + .02, .17, z)], [(0, 1, 2), (2, 1, 0)], 0x86ab4c); k.cone(0xe8c95a, (x, .3, z), .02, .06, 3)
                else: lat(k, [(.03, .03), (.05, .14), (0, .22)], [0x8aa848, k.pick([0xc0502c, 0xd98a2c, 0xe6c24a, 0xa8402c])], 5, (x, 0, z), k.R(), False)
# ====================================================================== Kleinteile
def lama(k, p, ry=0, s=1., c=None, quaste=T):
    """Lama mit bunten Ohrquasten"""
    c = c or k.pick([0xefe6d4, 0xc9a77c, 0x8a6446, 0xf2ece0, 0x4a3a30])
    with k.at(p, ry, s):
        [k.rod(tint(c, .9), (x, 0, z), (x, .21, z), .02, 4, 1.2) for x in (.045, -.045) for z in (.1, -.1)]; k.blob(c, (0, .26, 0), (.075, .075, .15), 1, .08); k.rod(c, (0, .27, .1), (0, .47, .15), .038, 5, .85)
        k.blob(c, (0, .49, .18), (.034, .036, .065), 0, 0); k.ball(0x2a2018, (0, .48, .24), .014, 0); [k.cone(c, (e * .018, .515, .15), .012, .055, 3) for e in (1, -1)]; [k.ball(quaste, (e * .022, .545, .152), .016, 0, m=mt(quaste)) for e in (1, -1)]; k.ball(c, (0, .27, -.16), .032, 0)
def urpu(k, p, s=1., c=0xc96a3c, c2=0xe9d6b0, ry=None):
    """Spitzbodiger Krug mit Bandmuster"""
    lat(k, [(0, 0), (.07, .05), (.11, .14), (.1, .2), (.05, .25), (.035, .28), (.055, .32)], [c, c, c2, c, c, c], 7, p, k.R() if ry is None else ry, 0x2a1d16, s=s); k.rod(c, (p[0] + .09 * s, p[1] + .12 * s, p[2]), (p[0] + .1 * s, p[1] + .2 * s, p[2]), .012 * s, 3)
def quipu(k, p, w=.36, ry=0, n=7):
    """Knotenschnur: Hauptschnur mit bunten Fäden und Knoten"""
    C = [T, 0xb5482f, 0xe6b83a, 0xf2ead6, 0x2a2422, 0x3f7f5a, 0xc97a3c]
    with k.at(p, ry):
        k.rod(0xd9c7a0, (-w / 2, 0, 0), (w / 2, 0, 0), .012, 3)
        for i in range(n): x = -w / 2 + w * (i + .5) / n; c = C[i % len(C)]; L = k.R(.16, .3); k.rod(c, (x, 0, 0), (x + k.R(-.01, .01), -L, .01), .007, 3, m=mt(c)); [k.ball(c, (x, -L * f, .005), .013, 0, m=mt(c)) for f in (.3, .55, .8) if k.r.random() < .7]
def tocapu(k, p, w, h=.12, n=6, ry=0, z=.0, C=(T, SCHW, WEI, ROTP, GELB)):
    """Band aus Feldern mit kleinen geometrischen Zeichen (Tocapu), Blick +z; p = Mitte unten"""
    with k.at(p, ry):
        for i in range(n):
            x0 = -w / 2 + w * i / n; c = C[i % len(C)]; d = C[(i + 2) % len(C)]; k.add([(x0, 0, z), (x0 + w / n, 0, z), (x0 + w / n, h, z), (x0, h, z)], [(0, 1, 2, 3)], c, mt(c), jit=0)
            u = w / n; k.add([(x0 + u * .3, h * .3, z + .003), (x0 + u * .7, h * .3, z + .003), (x0 + u * .7, h * .7, z + .003), (x0 + u * .3, h * .7, z + .003)], [(0, 1, 2, 3)], d, mt(d), jit=0)
def sonne(k, p, r=.3, ry=0, rx=0): sundisc(k, p, r, ry, 12, GOLD, rx)
def chakana(k, p, s=.2, ry=0, c=GOLD):
    """Stufenkreuz als Plakette, Blick +z"""
    a, b = s * .34, s
    with k.at(p, ry): O = [(-a, b), (a, b), (a, a), (b, a), (b, -a), (a, -a), (a, -b), (-a, -b), (-a, -a), (-b, -a), (-b, a), (-a, a)]; k.add([(x, y, .02) for x, y in O] + [(0, 0, .035)], [(i, (i + 1) % 12, 12) for i in range(12)], c, mt(c), jit=.02)
def schleuder(k, p, ry=0):
    with k.at(p, ry): k.tube(0xd9c7a0, [(-.18, .02, 0), (-.06, .0, .02), (0, -.02, 0), (.06, .0, .02), (.18, .02, 0)], .008, 3); k.ball(T, (0, -.02, .0), (.04, .015, .03), 0, m='t')
def sternkeule(k, p, ry=0, rz=0, L=.62):
    """Keule mit bronzenem Sternkopf (Champi)"""
    with k.at(p, ry, 1, 0, rz): k.rod(HOLZ, (0, 0, 0), (0, L, 0), .02, 5); k.ball(0xc98a3a, (0, L, 0), .045, 0); [k.cone(0xd9a04a, (0, L, 0), .025, .075, 4, (a, 0, b)) for a, b in ((PI / 2, 0), (-PI / 2, 0), (0, 0, ), (PI, 0), (0, PI / 2), (0, -PI / 2))]
def staender(k, p, ry=0, w=.9, art='keule'):
    """Waffenständer mit Sternkeulen oder Speeren"""
    with k.at(p, ry):
        [k.beam(HOLZ, (e * w / 2, 0, 0), (e * w / 2, .5, 0), .05, .05, 0) for e in (1, -1)]; bx(k, tint(HOLZ, 1.15), (0, .46, 0), (w + .1, .05, .06))
        for i in range(4): x = -w / 2 + w * (i + .5) / 4; (sternkeule(k, (x, .02, .06), 0, k.R(-.08, .08), .55) if art == 'keule' else spr(k, (x, .02, .12), (x, .9, -.04), tip=0xc98a3a))
def webstuhl(k, p, ry=0, w=.5, l=.6):
    """Hüftwebstuhl am Pfosten: Stäbe und Tuch in Spielerfarbe mit Musterband"""
    with k.at(p, ry): k.rod(HOLZ, (0, 0, -l / 2), (0, .55, -l / 2), .03, 5); k.rod(HOLZ, (-w / 2, .5, -l / 2), (w / 2, .5, -l / 2), .016, 4); k.rod(HOLZ, (-w / 2, .1, l / 2), (w / 2, .1, l / 2), .016, 4); k.add([(-w / 2 + .03, .5, -l / 2), (w / 2 - .03, .5, -l / 2), (w / 2 - .03, .1, l / 2), (-w / 2 + .03, .1, l / 2)], [(0, 1, 2, 3), (3, 2, 1, 0)], T, 't', jit=.02); k.add([(-w / 2 + .03, .3, 0), (w / 2 - .03, .3, 0), (w / 2 - .03, .32, .07), (-w / 2 + .03, .32, .07)], [(0, 1, 2, 3)], GELB)
def rinne(k, a, b, y=.02, w=.12):
    """Steinerne Wasserrinne von a nach b (x, z)"""
    L = math.dist(a, b); r = math.atan2(b[0] - a[0], b[1] - a[1]); m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); bx(k, FEIN2, (m[0], 0, m[1]), (w + .1, y + .04, L), (0, r, 0)); bx(k, 0x4f9fb4, (m[0], y + .035, m[1]), (w, .012, L), (0, r, 0))
def brunnen16(k, p, ry=0, s=1.):
    """Brunnen am Hang: Quaderwand mit Ausguss, Wasserstrahl und Becken"""
    with k.at(p, ry, s): mauer(k, (0, 0, -.18), .7, .62, .2, 'fein', 0, 'v'); bx(k, FEIN2, (0, .5, -.04), (.12, .05, .16)); k.box(0x7cc4d8, (0, .08, .05), (.06, .44, .04), b=0); bx(k, FEIN2, (0, 0, .2), (.62, .12, .42)); bx(k, 0x4f9fb4, (0, .1, .2), (.5, .03, .32))
def baum16(k, p, s=1.):
    """Queñua-Baum: krumme rötliche Äste, kleines Laub"""
    with k.at(p, k.R(0, 6), s): k.tube(0x9a5a3a, [(0, 0, 0), (.06, .3, .02), (-.02, .6, .04)], [.07, .055, .04], 5); k.rod(0x9a5a3a, (.04, .35, .02), (.22, .55, .06), .03, 4); [k.blob(mix(0x5f8a46, 0x7fa456, k.R()), (math.cos(a) * r, y, math.sin(a) * r), (.2, .14, .2), 1, .15) for a, r, y in ((0, 0, .74), (1.4, .2, .6), (3.3, .18, .66), (5, .16, .56))]
def kaktus(k, p, s=1.):
    with k.at(p, k.R(0, 6), s): k.rod(0x5f8a4a, (0, 0, 0), (0, .5, 0), .05, 6, .85); [k.tube(0x5f8a4a, [(0, y, 0), (e * .12, y, 0), (e * .12, y + .22, 0)], .04, 5) for e, y in ((1, .2), (-1, .28))]; k.ball(0xe8d64a, (0, .52, 0), .03, 0)
def strohdach_mast(k, p, h=1.6, w=.62, l=.42, ry=0): mast(k, p, h, w, l, 'swallow', ry, knob=GOLD)
def schilde16(k, p, n=3, ry=0):
    """Schilde: Holzbrett mit Tuchbehang in Spielerfarbe, an der Wand gelehnt"""
    with k.at(p, ry):
        for i in range(n): x = (i - (n - 1) / 2) * .3; bx(k, mix(HOLZ, 0xa07848, k.R()), (x, .2, 0), (.22, .26, .03), (-.2, 0, 0)); k.add([(x - .1, .22, .045), (x + .1, .22, .045), (x + .09, .04, .09), (x - .09, .04, .09)], [(0, 1, 2, 3), (3, 2, 1, 0)], T, 't', jit=.02); tocapu(k, (x, .28, .04), .18, .06, 3, 0, .006)
def matte16(k, p, w, d, ry=0, c=T, c2=WEI):
    """Tuch auf dem Boden mit Waren"""
    with k.at(p, ry): bx(k, c, (0, .0, 0), (w, .025, d), m=mt(c)); [bx(k, c2, (0, .002, e * d * .32), (w * 1.002, .025, d * .1)) for e in (1, -1)]
def bruecke(k, a, b, h, ry=0):
    """Hängebrücke aus Grasseilen zwischen zwei Steinsockeln: a, b = (x, z) der Pfosten, h = Höhe der Lauffläche an den Enden"""
    A, B = V3((a[0], h, a[1])), V3((b[0], h, b[1])); L = (B - A).length; d = (B - A) / L; q = V3((d.z, 0, -d.x)) * .16; n = max(4, round(L / .2))
    P = lambda t, o=0.: A.lerp(B, t) + V3((0, -.22 * math.sin(t * PI) + o, 0))
    for e in (1, -1): k.tube(0xc9b07a, [tuple(P(i / n) + q * e) for i in range(n + 1)], .016, 3); k.tube(0xc9b07a, [tuple(P(i / n, .34) + q * e * 1.15) for i in range(n + 1)], .014, 3)
    for i in range(n): m = P((i + .5) / n); [k.rod(0xc9b07a, tuple(P(i / n) + q * e), tuple(P(i / n, .34) + q * e * 1.15), .006, 3) for e in (1, -1)]; k.beam(mix(HOLZ, 0xb89a5c, k.R()), tuple(m - q * 1.1), tuple(m + q * 1.1), L / n * .8, .025, 0)
# ====================================================================== Bauweisen
def haus(k, p, w, d, h, art='pirca', rh=None, ry=0, tueren=1, vorhang=T, nisch=0, dj=False, giebel=None):
    """Wohnhaus mit Satteldach (First entlang x) auf Steingiebeln, Türen vorn"""
    rh = rh or min(1.15, d * .82); g = giebel if giebel is not None else FARBE[art][0]
    with k.at(p, ry):
        mauer(k, (0, 0, 0), w, h, d, art, 0, 'vlr'); dach(k, (0, h, 0), w, d, rh, 0, .18, g)
        for i in range(tueren): x = (i - (tueren - 1) / 2) * w / max(tueren, 1.6); tuer(k, (x, 0, d / 2), .4, min(.72, h * .78), 0, DUNK, dj, None, vorhang)
        nisch and nischen(k, (0, h * .45, d / 2), w * .86, nisch, .24, .17)
def giebelhaus(k, p, w, d, h, art='poly', rh=None, ry=0, vorhang=T, fenster=1, dj=False):
    """Haus mit dem Steingiebel nach vorn (First entlang z): Tür unten, Fenster im Giebel"""
    rh = rh or min(1.2, w * .8); g = FARBE[art][0]
    with k.at(p, ry):
        mauer(k, (0, 0, 0), w, h, d, art, 0, 'vlr'); dach(k, (0, h, 0), d, w, rh, PI / 2, .12, g)
        tuer(k, (0, 0, d / 2), .4, min(.74, h * .7), 0, DUNK, dj, None, vorhang); [tuer(k, (0, h + .06, d / 2 - .055 + .01 * i), .2, .26, 0, DUNK) for i in range(fenster)]
        h > 1.1 and [tuer(k, (x, h * .62, d / 2), .18, .26, 0, DUNK) for x in (-w * .3, w * .3)]
def kallanka(k, p, w, d, h, n=4, art='poly', ry=0, rh=None, tocap=True):
    """Langhalle mit vielen trapezförmigen Türen und großem Strohdach"""
    rh = rh or d * .7
    with k.at(p, ry):
        mauer(k, (0, 0, 0), w, h, d, art, 0, 'vlr'); dach(k, (0, h, 0), w, d, rh, 0, .2, FARBE[art][0])
        for i in range(n): tuer(k, (-w / 2 + w * (i + .5) / n, 0, d / 2), .42, min(.8, h * .7), 0, DUNK, i == n // 2 and art == 'fein', None, T if i % 2 == 0 else None)
        tocap and tocapu(k, (0, h - .2, d / 2 + .036), w * .9, .11, max(4, round(w / .3)))
def ushnu(k, p, w=1.0, ry=0, art='fein', fahne=True):
    """Zweistufige Plattform mit Sitzstein und Fahne"""
    with k.at(p, ry): mauer(k, (0, 0, 0), w, .26, w, art, 0, 'vlr'); mauer(k, (0, .26, -.05), w * .66, .22, w * .66, art, 0, 'vlr'); treppe(k, (0, 0, w / 2 + .2), .34, 3, .08, .07); bx(k, FEIN, (0, .48, -.15), (.3, .12, .2)); fahne and mast(k, (0, .48, -.28), 1.1, .5, .36)
def wall16(k, a, b, h=.5, art='pirca', d=.26):
    L = math.dist(a, b); r = math.atan2(-(b[1] - a[1]), b[0] - a[0]); mauer(k, ((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), L, h, d, art, r, 'vh')
def zz(W, z, a, n=4, g=.45):
    """Vorderkante eines Zickzack-Walls von −W bis W: n Zacken je Seite, in der Mitte ein gerader Torabschnitt der Breite 2g"""
    L = [(-W + (W - g) * j / n, z + (a if j % 2 else 0)) for j in range(n + 1)]; return L + [(-x, z) for x, z in L[::-1]]
def zickzack(k, P, H, zb, art='poly', deck=GR):
    """Wall mit Zickzack-Front: P = Vorderkante (x, z) von links nach rechts, der Körper reicht nach hinten bis zb, Höhe H, oben Gras"""
    for (x0, z0), (x1, z1) in zip(P, P[1:]):
        L = math.hypot(x1 - x0, z1 - z0)
        if L < .02: continue
        with k.at(((x0 + x1) / 2, 0, (z0 + z1) / 2), math.atan2(-(z1 - z0), x1 - x0)): flaeche(k, L, H, art, *(FARBE[art][:2]))
    O = list(P) + [(P[-1][0], zb), (P[0][0], zb)]; k.poly(FARBE[art][1], O, H - .004); A = sum(O[i][0] * O[(i + 1) % len(O)][1] - O[(i + 1) % len(O)][0] * O[i][1] for i in range(len(O)))
    flach(k, deck, O if A > 0 else O[::-1], H, mt(deck), .04); [bx(k, tint(deck, .9), (x, H, z), (k.R(.12, .2), k.R(.03, .06), k.R(.1, .16)), (0, k.R(0, 3), 0)) for x, z in ((k.R(-1, 1) * P[-1][0] * .8, (P[0][1] + zb) / 2 + k.R(-.3, .3)) for _ in range(3))]
# ====================================================================== Haupthallen
def hall_0_16(k):                                                       # Lager: Feldsteinhaus mit Strohdach, zwei Rundspeicher, Ushnu mit Fahne, Webplatz, Lamas
    bod(k, 5.85, 5.85, GND); wall16(k, (-2.5, -2.55), (2.5, -2.55), .42); [wall16(k, (e * 2.55, -2.5), (e * 2.55, .1), .42) for e in (1, -1)]
    haus(k, (0, 0, -1.35), 2.7, 1.45, 1.05, 'pirca', 1.15, tueren=1, nisch=0); nischen(k, (0, .48, -.62), 2.2, 4, .26, .18)
    [qollqa(k, (e * 1.95, 0, -1.75), .46, .68) for e in (1, -1)]; ushnu(k, (0, 0, .55), 1.05); feuerstelle(k, (-1.35, 0, .85)); [urpu(k, (x, 0, z), 1.1) for x, z in ((-1.85, .55), (-1.65, .4))]; sck(k, (-1.95, 0, .25), 1.0)
    awn(k, (1.55, .95, -.25), 1.1, .9, .25, 5, T, 0xf2e2bd); [k.rod(HOLZ, (1.55 + e * .55, 0, z), (1.55 + e * .55, .95 - (.0 if z < 0 else .25), z), .03, 4) for e in (1, -1) for z in (-.25, .65)]; webstuhl(k, (1.55, 0, .2), .3)
    [lama(k, (x, 0, z), r) for x, z, r in ((1.6, 1.55, 2.4), (2.0, 1.25, 2.9), (1.25, 1.95, 1.7))]; [mast(k, (e * 2.45, 0, 1.75), 1.75, .62, .42) for e in (1, -1)]; [kaktus(k, (x, 0, z), .8) for x, z in ((-2.4, .9), (2.35, -1.0))]; k.mark('spots', (0, 0, 2.05), PI)
def hall_1_16(k):                                                       # Dorf: Kancha – drei Häuser um den Hof hinter Polygonmauer, Tor mit doppeltem Rahmen, Ushnu und Wasserrinne
    bod(k, 5.85, 5.85, GND); W = 2.6
    wall16(k, (-W, -2.6), (W, -2.6), .7, 'poly', .3); [wall16(k, (e * W, -2.6), (e * W, 2.4), .7, 'poly', .3) for e in (1, -1)]; [wall16(k, (e * W, 2.4), (e * .62, 2.4), .7, 'poly', .3) for e in (1, -1)]
    with k.at((0, 0, 2.4)): [mauer(k, (e * .5, 0, 0), .26, 1.25, .42, 'fein', 0, 'vhlr') for e in (1, -1)]; bx(k, FEIN, (0, 1.25, 0), (1.3, .2, .48)); tuer(k, (0, 0, .21), .74, 1.2, 0, DUNK, True); tocapu(k, (0, 1.27, .245), 1.24, .14, 6); [mast(k, (e * .5, 1.45, 0), .9, .5, .36) for e in (1, -1)]
    kallanka(k, (0, 0, -1.75), 3.6, 1.35, 1.25, 3, 'poly', 0, 1.25); sonne(k, (0, 1.55, -1.03), .26)
    [haus(k, (e * 1.85, 0, .35), 1.6, 1.05, 1.0, 'poly', .9, -e * PI / 2, 1, T if e > 0 else None, 2) for e in (1, -1)]
    ushnu(k, (0, 0, .5), .9, fahne=False); rinne(k, (-.85, 1.3), (.85, 1.3)); brunnen16(k, (0, 0, 1.45), PI, .7); [lama(k, (x, 0, z), r) for x, z, r in ((-1.2, 1.65, .4), (1.3, 1.6, -.3))]; [urpu(k, (x, 0, -.75), 1.15) for x in (-1.35, 1.35)]
    mast(k, (-1.0, 0, -.6), 2.3, .7, .48); k.mark('spots', (0, 0, 2.75), PI)
def hall_2_16(k):                                                       # Stadt: zwei Terrassen aus Kissenquadern, große Halle mit Goldsonne, Rundtempel, Brunnen, Treppen, Tuchbahnen
    bod(k, 5.9, 5.9, GND)
    mauer(k, (0, 0, -1.2), 5.6, .6, 3.2, 'fein', 0, 'vlr', deck=FEIN2); mauer(k, (0, .6, -1.75), 4.9, .6, 1.95, 'fein', 0, 'vlr', deck=FEIN2); treppe(k, (0, 0, 1.0), 1.0, 5, .12, .12); treppe(k, (0, .6, -.3), .9, 4, .15, .1)
    with k.at((0, 1.2, -1.95)): kallanka(k, (0, 0, 0), 3.4, 1.2, 1.55, 3, 'fein', 0, 1.15); sonne(k, (0, 1.12, .66), .36); [tuch(k, (x, 1.45, .64), .32, .6, 0, T, WEI, 2) for x in (-1.15, 1.15)]
    with k.at((-1.95, .6, -.45)): rund(k, (0, 0, 0), .62, 1.4, 'fein', 12, 12); [tuer(k, (math.sin(a) * .62, .4, math.cos(a) * .62), .2, .34, a, DUNK, z=.04) for a in (0, .9, -.9)]; kegel(k, (0, 1.38, 0), .82, 1.0, 11, 3); mast(k, (0, 2.38, 0), .7, .5, .34)
    with k.at((1.95, .6, -.45)): mauer(k, (0, 0, 0), 1.0, .85, .8, 'fein', 0, 'vlr'); dach(k, (0, .85, 0), 1.0, .8, .62, 0, .1, FEIN); tuer(k, (0, 0, .4), .3, .55, 0, DUNK, True, None, T)
    for e in (1, -1): rinne(k, (e * 1.1, .4), (e * 1.1, 2.4)); brunnen16(k, (e * 1.1, 0, 2.35), 0, .75); [acker(k, (e * 2.2, 0, z), 1.0, .65, i) for i, z in ((0, 1.05), (2, 1.95))]; mast(k, (e * 2.6, .6, -2.85), 1.2, .55, .38)
    tocapu(k, (0, .42, .4), 5.4, .12, 18, 0, .0); [tuch(k, (x, .55, .42), .36, .5, 0, T, WEI, 3) for x in (-1.6, 1.6)]; [lama(k, (x, 0, z), r) for x, z, r in ((-.7, 2.3, .3), (.75, 2.45, -.4))]; k.mark('spots', (0, 0, 2.55), PI)
def fhome_16_0(k):                                                      # a: Feldsteinhaus mit Satteldach, Kartoffelbeet, Lama, Krüge
    bod(k, 2.85, 2.85, GND); haus(k, (-.15, 0, -.5), 1.7, 1.05, .82, 'pirca', .78); acker(k, (.6, 0, .78), .95, .6, 0); lama(k, (-.85, 0, .75), .6); urpu(k, (-.3, 0, .35), 1.0); sck(k, (-.05, 0, .42), .9); mast(k, (1.12, 0, -.75), 1.25, .48, .32); tuft(k, (-1.15, 0, .1))
def fhome_16_0_b(k):                                                    # b: Rundhaus mit Kegeldach, Webstuhl vor der Tür, Quinoabeet
    bod(k, 2.85, 2.85, GND); rund(k, (-.25, 0, -.35), .64, .82, 'pirca', 10, 12); kegel(k, (-.25, .8, -.35), .86, .95, 10, 3); tuer(k, (-.25, 0, .31), .34, .56, 0, DUNK, False, None, T, z=.0)
    webstuhl(k, (.75, 0, .3), -.4); acker(k, (-.55, 0, .98), .95, .45, 2); [urpu(k, (x, 0, z), .9) for x, z in ((.85, -.65), (1.05, -.5))]; kaktus(k, (1.05, 0, .95), .7); mast(k, (-1.1, 0, -1.05), 1.2, .46, .32)
def fhome_16_0_c(k):                                                    # c: kleiner Hof: Hütte mit Walmdach, Rundspeicher, Hofmauer, Feuerstelle
    bod(k, 2.85, 2.85, GND); mauer(k, (.35, 0, -.6), 1.3, .78, .9, 'pirca', 0, 'vlr'); walm(k, (.35, .78, -.6), 1.3, .9, .62); tuer(k, (.35, 0, -.15), .36, .54, 0, DUNK, False, None, T)
    qollqa(k, (-.85, 0, -.7), .34, .5); wall16(k, (-1.25, .1), (-1.25, 1.15), .36, d=.2); wall16(k, (-1.25, 1.15), (-.25, 1.15), .36, d=.2); feuerstelle(k, (-.55, 0, .6), .8); lama(k, (.85, 0, .75), -.6, .9); urpu(k, (.25, 0, .55), .9)
def fhome_16_1(k):                                                      # a: kleine Kancha: Haupthaus hinten, Giebelhaus rechts, ummauerter Hof mit Tor
    bod(k, 2.9, 2.9, GND); haus(k, (-.3, 0, -.72), 1.75, .9, .95, 'poly', .8); giebelhaus(k, (.82, 0, .2), .9, 1.0, .9, 'poly', .72, 0, None, 0)
    wall16(k, (-1.25, -.35), (-1.25, 1.2), .5, 'poly', .22); wall16(k, (-1.25, 1.2), (-.4, 1.2), .5, 'poly', .22); [mauer(k, (x, 0, 1.2), .18, .78, .3, 'fein', 0, 'vlr') for x in (-.32, .2)]; bx(k, FEIN, (-.06, .78, 1.2), (.7, .1, .34)); tuer(k, (-.06, 0, 1.36), .42, .7, 0, DUNK, False, None, None, -.2)
    acker(k, (-.65, 0, .4), .9, .55, 0); urpu(k, (.15, 0, .55), 1.0); mast(k, (-1.1, 0, -.25), 1.55, .5, .34); lama(k, (.85, 0, 1.0), -.3, .8)
def fhome_16_1_b(k):                                                    # b: zweigeschossiges Giebelhaus mit Fenstern im Giebel, Kragsteintreppe, Gartenterrasse
    bod(k, 2.9, 2.9, GND); giebelhaus(k, (-.2, 0, -.45), 1.25, 1.55, 1.3, 'poly', .95, 0, T, 1); [bx(k, FEIN2, (.47, .12 + i * .22, -.95 + i * .2), (.18, .05, .2)) for i in range(5)]
    terrasse(k, (0, 0, 1.0), 2.5, .75, 1, .26, 0, 'poly', 1); tocapu(k, (-.2, 1.1, .33), 1.1, .1, 5); urpu(k, (.85, 0, .15), .95); webstuhl(k, (.9, 0, -.55), -.3, .4, .5); mast(k, (-1.15, 0, .25), 1.4, .46, .32)
def fhome_16_1_c(k):                                                    # c: Haus auf zwei Feldterrassen mit Walmdach, Lama im Garten
    bod(k, 2.9, 2.9, GND); terrasse(k, (0, 0, .15), 2.6, 2.3, 2, .26, 0, 'poly', 1); mauer(k, (0, .52, -.62), 1.55, .82, .82, 'poly', 0, 'vlr'); walm(k, (0, 1.34, -.62), 1.55, .82, .72); tuer(k, (0, .52, -.21), .36, .58, 0, DUNK, False, None, T)
    treppe(k, (-1.05, 0, 1.45), .3, 2, .13, .14); lama(k, (.85, 0, 1.3), -.4, .8); mast(k, (1.1, .52, -.6), 1.1, .44, .3)
def fhome_16_2(k):                                                      # a: Stadthaus aus Kissenquadern, zwei Geschosse, Tür mit doppeltem Rahmen, Goldsonne, Brunnen
    bod(k, 2.95, 2.95, GND); haus(k, (0, 0, -.55), 2.1, 1.15, 1.6, 'fein', .92, 0, 1, T, 0, True); [tuer(k, (x, 1.0, .07), .24, .34, 0, DUNK) for x in (-.65, .65)]; [tuer(k, (x, .3, .07), .2, .3, 0, 0x5f5244) for x in (-.7, .7)]
    tocapu(k, (0, .86, .04), 1.95, .1, 8, 0, .036); sonne(k, (0, 1.42, .07), .14); brunnen16(k, (.85, 0, .85), 0, .65); acker(k, (-.6, 0, .85), 1.0, .5, 2); mast(k, (-1.2, 0, .2), 1.8, .55, .38)
def fhome_16_2_b(k):                                                    # b: Haus mit gerundeter Stirnwand und Nischen (wie die Tempelmauern), Wasserrinne und Garten
    bod(k, 2.95, 2.95, GND); mauer(k, (-.25, 0, -.65), 1.6, 1.3, 1.1, 'fein', 0, 'vl'); rund(k, (.55, 0, -.65), .55, 1.3, 'fein', 12, 10); dach(k, (-.25, 1.3, -.65), 1.6, 1.1, .85, 0, .12, FEIN); kegel(k, (.55, 1.28, -.65), .7, .8, 11, 3)
    tuer(k, (-.45, 0, -.1), .4, .78, 0, DUNK, True, None, T); nischen(k, (-.45, .9, -.1), .9, 3, .22, .16); [tuer(k, (.55 + math.sin(a) * .56, .55, -.65 + math.cos(a) * .56), .18, .3, a, DUNK, z=.035) for a in (.2, 1.1)]
    rinne(k, (-1.2, .35), (1.2, .35)); brunnen16(k, (-.95, 0, .95), 0, .6); acker(k, (.55, 0, .95), 1.0, .55, 1); tocapu(k, (-.25, 1.12, -.1), 1.4, .1, 6, 0, .036)
def fhome_16_2_c(k):                                                    # c: Hof auf Quaderterrasse: hohes Giebelhaus, Eckspeicher, Treppe, Tuchbahnen
    bod(k, 2.95, 2.95, GND); mauer(k, (0, 0, -.55), 2.7, .45, 1.8, 'fein', 0, 'vlr', deck=FEIN2); giebelhaus(k, (-.45, .45, -.75), 1.15, 1.25, 1.35, 'fein', .9, 0, T, 1, True); eckspeicher(k, (.8, .45, -.85), .75, .7, .75)
    treppe(k, (.55, 0, .8), .5, 3, .15, .14); [tuch(k, (x, .43, .36), .26, .36, 0, T, WEI, 2) for x in (-.95, -.2)]; acker(k, (-.6, 0, 1.05), 1.1, .5, 0); lama(k, (1.05, 0, 1.05), -.4, .85); urpu(k, (1.15, .45, .1), .9); urpu(k, (.95, .45, .2), .85)
# ====================================================================== Volksbau: Bergfestung
def uniq_16(k):                                                         # Bergfestung: drei Zickzack-Wälle aus Riesensteinen übereinander, Tore mit Steinsturz, oben Rundturm und zwei Speicherhäuser
    bod(k, 4.45, 4.45, GND, 22); L = [(2.1, 1.45, .36, .6), (1.75, .55, .3, 1.15), (1.4, -.3, .26, 1.7)]
    for i, (W, z, a, H) in enumerate(L):
        zickzack(k, zz(W, z, a, 4, .42), H, -2.05); y = L[i - 1][3] if i else 0; tuer(k, (0, y, z), .46, min(.62, H - y - .1), 0, DUNK, True, FEIN, T if i == 0 else None, z=.03); bx(k, FEIN, (0, y + min(.62, H - y - .1) + .03, z + .02), (.62, .1, .08))
        i < 2 and [mast(k, (e * (W - .25), H, z - .25), .85, .5, .36) for e in (1, -1)]
    with k.at((0, 1.7, -1.35)): rund(k, (0, 0, 0), .52, 1.2, 'fein', 12, 12); [tuer(k, (math.sin(a) * .52, .5, math.cos(a) * .52), .17, .3, a, DUNK, z=.04) for a in (0, 1.3, -1.3)]; lat(k, [(.57, 1.2), (.57, 1.32)], FEIN, 12, cap=FEIN2); [bx(k, FEIN, (math.sin(a) * .48, 1.32, math.cos(a) * .48), (.15, .13, .11), (0, a, 0)) for a in [i / 8 * TAU for i in range(8)]]; mast(k, (0, 1.32, 0), 1.0, .66, .44)
    for e in (1, -1): mauer(k, (e * 1.0, 1.7, -1.5), .62, .7, .62, 'poly', 0, 'vlr'); walm(k, (e * 1.0, 2.4, -1.5), .62, .62, .46); tuer(k, (e * 1.0, 1.7, -1.19), .22, .36, 0, DUNK, False, None, T)
    sonne(k, (0, 1.2, -.3 + .05), .2); [lama(k, (x, .6, z), r, .9) for x, z, r in ((-1.2, 1.15, .6), (1.3, 1.05, -.4))]; [baum16(k, (x, 0, 1.95), .7) for x in (-1.85, 1.9)]; k.mark('spots', (0, 0, 2.05), PI)
# ====================================================================== Höfe und Werkstätten (3 × 3 Zellen)
def n16_barracks_0(k):                                                  # Lager der Krieger: Feldstein-Langhalle, Übungsplatz mit Sand, Keulen- und Speerständer, Schleuderziele, Feuer
    bod(k, 4.45, 4.45, GND); kallanka(k, (0, 0, -1.35), 3.5, 1.15, .95, 3, 'pirca', 0, .85, False); tocapu(k, (0, .75, -.77), 3.2, .1, 10, 0, .036); [tuch(k, (x, .9, -.74), .3, .5, 0, T, WEI, 2) for x in (-1.2, 1.2)]
    sand(k, (0, 0, .6), 2.6, 1.6); staender(k, (-1.75, 0, -.35), PI / 2 * 0 + .3); staender(k, (1.75, 0, -.35), -.3, .9, 'speer'); schilde16(k, (-.2, 0, -.7), 3)
    [k.rock(mix(PIR, PIR2, k.R()), (x, 0, z), .06, 6) for x, z in ((-.2, .1), (-.1, .18), (0, .08), (-.15, .0), (.08, .16))]; schleuder(k, (.25, .05, .2)); [target(k, (x, 0, 1.75), r, .9) for x, r in ((-.7, .2), (.7, -.2))]; hayb(k, (0, 0, 1.9))
    feuerstelle(k, (1.6, 0, .9), .9); [urpu(k, (x, 0, z), .9) for x, z in ((1.95, .55), (1.8, .4))]; leute(k, (-1.0, 0, .7), .4); leute(k, (.9, 0, .5), -.6, T, 0x9a6a44, .95); mast(k, (-1.95, 0, 1.6), 1.7, .62, .42); mast(k, (1.95, 0, 1.7), 1.7, .62, .42); k.mark('spots', (0, 0, 1.2), PI)
def n16_barracks_1(k):                                                  # Kriegerhalle: Polygonmauern, fünf Türen, Zickzack-Mauer um den Exerzierplatz, Rundturm, Schilde und Keulen
    bod(k, 4.45, 4.45, GND); kallanka(k, (.2, 0, -1.3), 3.5, 1.2, 1.3, 5, 'poly', 0, .95); [tuch(k, (x, 1.2, -.67), .3, .55, 0, T, WEI, 2) for x in (-.9, .15, 1.2)]
    P = [(-2.1, .95), (-1.65, 1.25), (-1.2, .95), (-.75, 1.25), (-.45, 1.25)]; zickzack(k, P, .55, .7, deck=AND2); zickzack(k, [(-x, z) for x, z in P[::-1]], .55, .7, deck=AND2); [mauer(k, (e * .38, 0, 1.0), .2, .85, .5, 'fein', 0, 'vlr') for e in (1, -1)]
    with k.at((-1.62, 0, -1.35)): rund(k, (0, 0, 0), .42, 1.7, 'poly', 10, 10); kegel(k, (0, 1.68, 0), .58, .68, 9, 2); mast(k, (0, 2.3, 0), .7, .5, .34)
    sand(k, (0, 0, -.1), 3.0, .95); staender(k, (1.3, 0, -.15), 0); staender(k, (-.55, 0, -.25), 0, .8, 'speer'); schilde16(k, (.3, 0, -.5)); [leute(k, (x, 0, .15), PI * .0 + r, T) for x, r in ((-1.2, .3), (-.9, -.2), (.6, .1))]
    [mast(k, (e * 1.95, 0, 1.75), 1.6, .6, .4) for e in (1, -1)]; sonne(k, (.2, 1.1, -.68), .18); k.mark('spots', (0, 0, 1.75), PI)
def n16_range_0(k):                                                     # Schießplatz: Erdwall mit Strohscheiben, Schattendach der Schützen, Bogen- und Speerständer, Körbe mit Schleudersteinen
    bod(k, 4.45, 4.45, GND); stumpf(k, 0x9a8458, (0, 0, -1.75), 4.0, .9, 3.6, .35, .55); [target(k, (x, .1, -1.2), 0, 1.0) for x in (-1.2, 0, 1.2)]; [hayb(k, (x, 0, -1.0), .1) for x in (-.6, .6)]; [k.rod(0xd9c7a0, (x, 0, z), (x, .06, z), .03, 4) for x, z in ((-.9, -.4), (.3, -.3), (1.1, -.5))]
    awn(k, (0, .95, .9), 1.8, .8, .2, 6, T, 0xf2e2bd); [k.rod(HOLZ, (e * .88, 0, z), (e * .88, .95 - (.0 if z < 1 else .2), z), .035, 4) for e in (1, -1) for z in (.9, 1.65)]; stand_(k, (-1.5, 0, 1.15), .3, .8, 'bow', 4, HOLZ); staender(k, (1.5, 0, 1.2), -.3, .7, 'speer')
    [korb(k, (x, 0, z), 1.0, 0x8a8478) for x, z in ((-.4, 1.25), (.4, 1.3))]; [leute(k, (x, 0, .55), PI, T) for x in (-.5, .5)]; schleuder(k, (0, .05, .5)); mast(k, (1.95, 0, -.4), 1.5, .55, .38); mast(k, (-1.95, 0, -.4), 1.5, .55, .38); k.mark('spots', (0, 0, 1.8), PI)
def n16_range_1(k):                                                     # Schützenhof: Halle mit offener Pfeilerfront, Scheiben vor der Polygonmauer, Wachtürmchen
    bod(k, 4.45, 4.45, GND); wall16(k, (-2.0, -1.95), (2.0, -1.95), .95, 'poly', .35); [target(k, (x, 0, -1.5), 0, 1.05) for x in (-1.3, -.4, .5)]
    with k.at((0, 0, .75)): mauer(k, (0, 0, -.45), 3.0, 1.05, .35, 'poly', 0, 'vh'); [mauer(k, (x, 0, .1), .3, 1.05, .5, 'fein', 0, 'vlr') for x in (-1.35, -.45, .45, 1.35)]; dach(k, (0, 1.05, -.1), 3.0, 1.1, .85, 0, .2, AND); [tuer(k, (x, .2, -.27), .24, .4, 0, 0x5f5244) for x in (-.9, 0, .9)]; tocapu(k, (0, .9, .36), 2.9, .1, 10)
    with k.at((1.62, 0, -1.4)): rund(k, (0, 0, 0), .36, 1.8, 'poly', 9, 8); kegel(k, (0, 1.78, 0), .5, .6, 9, 2); mast(k, (0, 2.2, 0), .7, .44, .3)
    stand_(k, (-1.5, 0, 1.75), .2, .8, 'bow', 4, HOLZ); k.mark('spots', (0, 0, 1.8), PI)
def nag16(k, p, ry=0, c=0x8a5a34, s=1.):
    """Pferd mit gewebter Decke in Spielerfarbe und Musterband"""
    nag(k, p, ry, c, s);
    with k.at(p, ry, s): tocapu(k, (.0, .5, .17), .2, .05, 3, PI / 2, .0)
def n16_stable_0(k):                                                    # Pferch: Feldsteinmauer um Pferde und Lamas, Strohschuppen, Tränke
    bod(k, 4.45, 4.45, GND); [wall16(k, a, b, .45) for a, b in (((-2.0, -1.0), (2.0, -1.0)), ((-2.0, -1.0), (-2.0, 1.75)), ((2.0, -1.0), (2.0, 1.75)), ((-2.0, 1.75), (-.5, 1.75)), ((.5, 1.75), (2.0, 1.75)))]
    with k.at((0, 0, -1.6)): [k.rod(HOLZ, (x, 0, .3), (x, .95, .3), .04, 5) for x in (-1.6, 0, 1.6)]; mauer(k, (0, 0, -.25), 3.5, .95, .3, 'pirca', 0, 'v'); dach(k, (0, .95, 0), 3.4, .8, .55, 0, .16, None)
    [nag16(k, (x, 0, z), r, c) for x, z, r, c in ((-1.0, .2, .4, 0x8a5a34), (.2, .55, -.3, 0x5a3c28), (1.2, .0, 2.6, 0xc9a06a))]; [lama(k, (x, 0, z), r) for x, z, r in ((-1.3, 1.2, .8), (1.2, 1.25, -.6))]; trough(k, (0, 0, -.65), 0, .9, HOLZ); mast(k, (-2.0, .45, 1.75), 1.2, .5, .36); k.mark('spots', (0, 0, 2.0), PI)
def n16_stable_1(k):                                                    # Reiterhof: Stall aus Polygonstein mit Boxen, Hofmauer, Brunnen, Koppel
    bod(k, 4.45, 4.45, GND)
    with k.at((0, 0, -1.3)): mauer(k, (0, 0, 0), 3.8, 1.1, 1.2, 'poly', 0, 'vlr'); dach(k, (0, 1.1, 0), 3.8, 1.2, .85, 0, .12, AND); boxen(k, (0, 0, .62), 4, 3.2, .78, (0x8a5a34, 0x5a3c28, None, 0xc9a06a), HOLZ, 0xa07848, DUNK); tocapu(k, (0, .9, .64), 3.5, .11, 12)
    [wall16(k, a, b, .5, 'poly') for a, b in (((-2.0, -.6), (-2.0, 1.8)), ((2.0, -.6), (2.0, 1.8)))]; brunnen16(k, (1.4, 0, .1), -PI / 2, .7); nag16(k, (-.5, 0, .7), .5, 0xd8c3a0); lama(k, (.6, 0, 1.3), -.3); trough(k, (-1.4, 0, .4), PI / 2, .8, HOLZ); [mast(k, (e * 2.0, .5, 1.8), 1.3, .5, .36) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n16_market_0(k):                                                    # Markt: Tücher am Boden mit Kartoffeln, Mais, Töpfen und Stoffen, zwei Sonnensegel, Lamakarawane mit Lasten
    bod(k, 4.45, 4.45, GND); pfl(k, (0, 0, 0), 3.6, 3.4, PIR, PIR2, .5, .056)
    for x, c, c2 in ((-1.0, T, 0xf2e2bd), (1.0, 0xc98a3a, 0xf2e2bd)):
        awn(k, (x, .95, -1.55), 1.5, .85, .22, 5, c, c2, 0, mt(c), 'v'); [k.rod(HOLZ, (x + e * .72, 0, z), (x + e * .72, .95 - (.22 if z > -1 else 0), z), .03, 4) for e in (1, -1) for z in (-1.55, -.7)]
    matte16(k, (-1.0, 0, -1.1), 1.2, .6, 0); [k.ball(mix(0xc9a26a, 0x8a6a44, k.R()), (-1.4 + i * .12, .05, -1.1 + k.R(-.18, .18)), .05, 0, .2) for i in range(7)]; [korb(k, (x, .02, -1.0), .9, f) for x, f in ((-.6, 0xe8c95a), (-.35, 0x8a3a6a))]
    matte16(k, (1.0, 0, -1.1), 1.2, .6, 0, 0xe6b83a, ROTP); [urpu(k, (x, .02, -1.15), .85) for x in (.55, .8, 1.05)]; [ballen(k, (x, .02, -1.0), .8) for x in (1.35, 1.55)]
    matte16(k, (-1.1, 0, .35), 1.0, .7, .2, T, GELB); [korb(k, (-1.1 + x, .02, .35 + z), .85, f) for x, z, f in ((-.3, -.1, 0xd0342c), (0, .1, 0xe8c95a), (.3, -.05, 0x5f9a3e))]; leute(k, (-1.1, 0, .9), PI, 0xc98a3a)
    matte16(k, (1.05, 0, .3), 1.0, .7, -.2, 0xb5482f, WEI); [tuch(k, (1.05 + x, .32, .3), .18, .3, PI / 2, c, None) for x, c in ((-.3, T), (0, GELB), (.3, ROTP))]; [k.rod(HOLZ, (1.05 + x, 0, .3), (1.05 + x, .35, .3), .015, 3) for x in (-.4, .4)]; k.rod(HOLZ, (.65, .34, .3), (1.45, .34, .3), .015, 3); leute(k, (1.05, 0, .85), PI, T)
    for i, (x, z, r) in enumerate(((-1.5, 1.75, 1.5), (-.85, 1.85, 1.6), (-.2, 1.95, 1.5))): lama(k, (x, 0, z), r); ballen(k, (x, .3, z), .55)
    [urpu(k, (x, 0, z), 1.1) for x, z in ((1.8, 1.5), (1.6, 1.7), (1.95, 1.8))]; mast(k, (1.95, 0, -.3), 1.6, .62, .42); mast(k, (-1.95, 0, -.3), 1.6, .62, .42); k.mark('spots', (.6, 0, 1.6), PI)
def n16_market_1(k):                                                    # Markthalle: Kancha mit offener Halle, zwei Speichern, Ständen unter Tuch
    bod(k, 4.45, 4.45, GND); kallanka(k, (0, 0, -1.35), 3.2, 1.15, 1.05, 4, 'poly', 0, .9); [qollqa(k, (e * 1.75, 0, -1.4), .36, .62, 'poly') for e in (1, -1)]
    for e in (1, -1): awn(k, (e * 1.2, .9, .0), 1.2, .75, .2, 4, T, 0xf2e2bd); [k.rod(HOLZ, (e * 1.2 + q * .58, 0, z), (e * 1.2 + q * .58, .9 - (.2 if z > .3 else 0), z), .03, 4) for q in (1, -1) for z in (0, .75)]; matte16(k, (e * 1.2, 0, .4), .8, .45, 0, T if e > 0 else GELB, WEI)
    [urpu(k, (x, 0, .45), .9) for x in (-1.5, -1.25)]; [korb(k, (x, .02, .4), .85, f) for x, f in ((1.0, 0xe8c95a), (1.3, 0x5f9a3e))]; [lama(k, (x, 0, z), r) for x, z, r in ((-.3, 1.5, .4), (.4, 1.7, -.4))]; rinne(k, (-.5, 1.1), (.5, 1.1)); k.mark('spots', (0, 0, 1.9), PI)
def n16_temple_0(k):                                                    # Heilstätte: kleiner Schrein mit Steinbrunnen, Kräuterterrassen, Hütte der Heiler
    bod(k, 4.45, 4.45, GND); terrasse(k, (-1.0, 0, -1.25), 2.2, 1.6, 2, .28, 0, 'poly', 2); haus(k, (1.2, 0, -1.2), 1.5, 1.1, .85, 'pirca', .85, 0, 1, T); heil(k, (1.2, 1.25, -.6), .14)
    brunnen16(k, (0, 0, .35), 0, .85); rinne(k, (0, .75), (0, 1.7)); beet(k, (-1.2, 0, .9), 1.0, .5, 5, 0, (0x8e6bd8, 0x7fae4a, 0xf2b705, 0x5f9440), PIR); beet(k, (1.2, 0, .9), 1.0, .5, 5, 0, (0x8e6bd8, 0x7fae4a, 0xf2b705, 0x5f9440), PIR); kessel(k, (1.5, 0, 1.6), .9); urpu(k, (1.85, 0, 1.3), .9); mast(k, (-1.9, .56, -1.6), 1.2, .5, .36); k.mark('spots', (0, 0, 1.9), PI)
def n16_temple_1(k):                                                    # Bäder der Heilung: Quaderwand mit vier Nischen, Wasserfälle in Becken, Kräuterterrassen, Haus der Heiler
    bod(k, 4.45, 4.45, GND); mauer(k, (0, 0, -1.6), 3.9, 1.6, .9, 'fein', 0, 'vlr', deck=GR); nischen(k, (0, .85, -1.14), 3.4, 4, .5, .36); mauer(k, (0, 1.6, -1.75), 3.0, .6, .5, 'fein', 0, 'vlr'); dach(k, (0, 2.2, -1.75), 3.0, .5, .45, 0, .08, FEIN)
    for x in (-.9, .9): bx(k, FEIN2, (x, .55, -1.1), (.14, .06, .16)); k.box(0x7cc4d8, (x, .1, -1.03), (.08, .46, .04), b=0); bx(k, FEIN2, (x, 0, -.75), (.7, .14, .55)); bx(k, 0x4f9fb4, (x, .12, -.75), (.56, .03, .42))
    rinne(k, (-.9, -.45), (-.9, .4)); rinne(k, (.9, -.45), (.9, .4)); bx(k, FEIN2, (0, 0, .55), (2.4, .12, .5)); bx(k, 0x4f9fb4, (0, .1, .55), (2.25, .03, .38)); heil(k, (0, 1.95, -1.53), .16)
    for e in (1, -1): acker(k, (e * 1.75, 0, -.1), .65, 1.0, 2); beet(k, (e * 1.5, 0, 1.4), .9, .45, 4, 0, (0x8e6bd8, 0x7fae4a, 0xf2b705), PIR); mast(k, (e * 1.95, 1.6, -1.6), 1.1, .5, .36)
    tocapu(k, (0, 1.45, -1.13), 3.7, .1, 12); kessel(k, (0, 0, 1.45), .9); k.mark('spots', (0, 0, 1.9), PI)
def n16_siege_0(k):                                                     # Werkplatz für Belagerungsgerät: Strohschuppen, Grasseile, Rollsteine, Katapult in Arbeit
    bod(k, 4.45, 4.45, GND)
    with k.at((0, 0, -1.42)): [k.rod(HOLZ, (x, 0, .45), (x, 1.05, .45), .05, 5) for x in (-1.7, -.55, .55, 1.7)]; mauer(k, (0, 0, -.3), 3.7, 1.05, .32, 'pirca', 0, 'v'); dach(k, (0, 1.05, .05), 3.7, 1.0, .7, 0, .16, None); brt(k, (-1.0, 0, 0), 5, .5, 1.0); [k.cyl(0xc9b07a, (x, 0, .1), .2, .12, 9) for x in (.5, .95)]
    onager(k, (-.8, 0, .55), .35, 1.1); [k.rock(mix(AND, AND2, k.R()), (x, 0, z), .16, 9) for x, z in ((.9, .4), (1.25, .6), (1.05, .78), (1.5, .35))]; stp(k, (1.3, 0, 1.6), 2, 3, .9, .08, .2, HOLZ, 0xb89a5c); lg(k, (-.2, 0, 1.5), 1.1, .1, .3, HOLZ); [k.cyl(0xc9b07a, (x, 0, 1.75), .16, .1, 8) for x in (-1.4,)]; mast(k, (-1.95, 0, 1.4), 1.5, .55, .38); k.mark('spots', (.2, 0, 1.0), PI)
# ====================================================================== kleine Bauten (2 × 2 Zellen)
def n16_tower_0(k):                                                     # Ausguck: runder Feldsteinturm mit Strohkegel, Leiter, Schleudersteine
    bod(k, 2.85, 2.85, GND); rund(k, (0, 0, -.15), .62, 2.25, 'pirca', 11, 18); lat(k, [(.66, 2.25), (.66, 2.4)], PIR2, 11, (0, 0, -.15), cap=PIR); kegel(k, (0, 2.38, -.15), .82, .95, 11, 3); tuer(k, (0, .0, .47), .3, .5, 0, DUNK, z=0); [tuer(k, (math.sin(a) * .62, 1.6, -.15 + math.cos(a) * .62), .16, .24, a, DUNK, z=0) for a in (0, 1.4, -1.4)]
    ladder(k, (.45, 0, .55), (.55, 1.4, .3)); [k.rock(PIR2, (x, 0, z), .06, 6) for x, z in ((-.7, .7), (-.6, .85), (-.82, .82))]; mast(k, (0, 3.2, -.15), .7, .5, .34); k.mark('spots', (0, 0, 1.15), PI)
def n16_tower_1(k):                                                     # Wachturm: Quaderturm mit Trapezfenstern, Walmdach, Goldsonne und Fahnen
    bod(k, 2.85, 2.85, GND); mauer(k, (0, 0, -.1), 1.35, 2.7, 1.35, 'fein', 0, 'vlr'); [tuer(k, (0, y, .575), .24, .36, 0, DUNK) for y in (1.2, 2.0)]; tuer(k, (0, 0, .575), .4, .66, 0, DUNK, True, None, T); [tuer(k, (.675, y, -.1), .22, .32, PI / 2, DUNK) for y in (1.4, 2.1)]
    walm(k, (0, 2.7, -.1), 1.35, 1.35, .95, 0, .2); sonne(k, (0, 2.42, .6), .16); tocapu(k, (0, 2.5, .6), 1.2, .1, 5); [mast(k, (e * .8, 0, .7), 1.5, .45, .32) for e in (1, -1)]; k.mark('spots', (0, 0, 1.2), PI)
def n16_arms_0(k):                                                      # Bronzeschmiede: Windofen mit Glutlöchern, offene Werkhalle, Sternkeulen und Äxte
    bod(k, 2.85, 2.85, GND); [k.rod(HOLZ, (x, 0, .1), (x, .95, .1), .04, 5) for x in (-1.1, .1)]; mauer(k, (-.5, 0, -.75), 1.4, .95, .3, 'pirca', 0, 'v'); dach(k, (-.5, .95, -.35), 1.4, .95, .6, 0, .15, None)
    with k.at((.75, 0, -.55)): lat(k, [(.38, 0), (.36, .4), (.26, .95), (.18, 1.05)], [MOERT, 0x9a7a5a, 0xa8865c], 10, cap=DUNK); [k.ball(EMBER, (math.sin(a) * .33, y, math.cos(a) * .33), .035, 0, m='g') for a in (0, .7, -.7, 1.4) for y in (.35, .65) if not (a == 1.4 and y == .65)]; k.ball(0xffb04a, (0, 1.06, 0), .1, 0, m='g'); k.mark('fire', (0, 1.1, 0)); k.mark('smoke', (0, 1.3, 0))
    bx(k, AND2, (-.3, 0, .55), (.35, .3, .3)); k.box(0xc98a3a, (-.3, .3, .55), (.14, .04, .1)); staender(k, (-.6, 0, -.25), 0, .8); [axe(k, (x, .05, .9), .3, 0, .5, 0xc98a3a) for x in (.6, .85)]; mast(k, (1.15, 0, .95), 1.4, .45, .32); k.mark('spots', (0, 0, 1.15), PI)
def n16_know_0(k):                                                      # Haus der Knotenschnüre: Halle der Rechner, Gestell mit Quipus im Hof, Sonnenstein, Rechenbrett aus Stein
    bod(k, 2.85, 2.85, GND); haus(k, (0, 0, -.57), 2.2, 1.05, 1.1, 'fein', .85, 0, 1, T, 0, True); tocapu(k, (0, .9, -.0), 2.0, .1, 8, 0, .036)
    with k.at((.45, 0, .55)): [k.rod(HOLZ, (e * .45, 0, 0), (e * .45, .72, 0), .025, 4) for e in (1, -1)]; quipu(k, (0, .7, 0), .86, 0, 12)
    with k.at((-.85, 0, .75)): k.rock(AND, (0, 0, 0), (.3, .26, .26), 12, .4); bx(k, FEIN, (0, .22, 0), (.24, .1, .2)); k.rod(FEIN, (0, .3, 0), (0, .55, .0), .055, 4, .8)
    with k.at((.55, 0, 1.05)): bx(k, FEIN2, (0, 0, 0), (.5, .12, .32)); [bx(k, 0x5f5244, (x, .09, z), (.1, .04, .08)) for x in (-.15, 0, .15) for z in (-.08, .08)]; [k.ball(c, (x, .13, z), .022, 0) for x, z, c in ((-.15, -.08, ROTP), (0, .08, GELB), (.15, -.08, WEI), (.15, .08, SCHW))]
    leute(k, (-.25, 0, .55), .3, T); sonne(k, (0, 1.75, -.15), .14); mast(k, (1.15, 0, -.1), 1.5, .45, .32); k.mark('spots', (0, 0, 1.2), PI)
def n16_castle_0(k):                                                    # Festung: drei Zickzack-Wälle aus Riesensteinen, Tore mit Steinsturz, zwei Rundtürme, Langhalle der Wache oben
    bod(k, 6.0, 6.0, GND, 24); L = [(2.85, 2.0, .42, .8), (2.4, .85, .36, 1.6), (1.9, -.3, .3, 2.35)]
    for i, (W, z, a, H) in enumerate(L):
        zickzack(k, zz(W, z, a, 4, .5), H, -2.85); y = L[i - 1][3] if i else 0; tuer(k, (0, y, z), .56, .72, 0, DUNK, True, FEIN, T if i == 0 else None, z=.03); bx(k, FEIN, (0, y + .75, z + .02), (.76, .12, .09))
        [mast(k, (e * (W - .3), H, z - .3), .95, .55, .38) for e in (1, -1)]
    with k.at((0, 2.35, -2.05)): kallanka(k, (0, 0, 0), 2.6, 1.05, 1.0, 3, 'fein', 0, .9); sonne(k, (0, 1.05, .56), .22)
    for e in (1, -1):
        with k.at((e * 2.15, 1.6, -.9)): rund(k, (0, 0, 0), .55, 1.7, 'fein', 12, 12); lat(k, [(.6, 1.7), (.6, 1.84)], FEIN, 12, cap=FEIN2); [bx(k, FEIN, (math.sin(a) * .5, 1.84, math.cos(a) * .5), (.15, .13, .11), (0, a, 0)) for a in [i / 8 * TAU for i in range(8)]]; [tuer(k, (math.sin(a) * .55, .75, math.cos(a) * .55), .17, .3, a, DUNK, z=.04) for a in (0, -e * 1.2)]; mast(k, (0, 1.84, 0), 1.0, .62, .42)
    tocapu(k, (0, 1.9, -.3 + .0), 1.2, .12, 5, 0, .035); [lama(k, (x, .8, z), r, .9) for x, z, r in ((-1.6, 1.5, .5), (1.7, 1.4, -.5))]; k.mark('spots', (0, 0, 2.75), PI)
def n16_store_0(k):                                                     # Speicherreihe: vier Rundspeicher auf einer Terrasse, ein Eckspeicher, Säcke mit Chuño
    bod(k, 4.4, 2.9, GND); mauer(k, (-.35, 0, -.55), 3.3, .3, 1.4, 'poly', 0, 'vlr', deck=GR); [qollqa(k, (x, .3, -.65), .36, .62) for x in (-1.6, -.8, 0, .8)]; eckspeicher(k, (1.65, 0, -.6), .75, .85, .7)
    treppe(k, (-.35, 0, .4), .5, 3, .1, .1); [sck(k, (x, 0, z), 1.0) for x, z in ((-1.6, .75), (-1.3, .9), (-1.45, .55), (1.0, .8))]; [urpu(k, (x, 0, .8), 1.0) for x in (.55, .3)]; lama(k, (1.55, 0, .85), -.5, .9); mast(k, (-2.0, 0, .95), 1.6, .55, .38); k.mark('spots', (0, 0, .95), PI)
def n16_wood_0(k):                                                      # Holzplatz: Strohschuppen, Stämme, Sägebock, Queñua- und Erlenbäume, Bündel mit Ästen
    bod(k, 4.4, 2.9, GND)
    with k.at((-1.1, 0, -.65)): [k.rod(HOLZ, (x, 0, .45), (x, .9, .45), .04, 5) for x in (-.8, .8)]; mauer(k, (0, 0, -.35), 1.8, .9, .3, 'pirca', 0, 'v'); dach(k, (0, .9, .05), 1.8, .95, .6, 0, .12, None); brt(k, (0, 0, .0), 5, .5, 1.0)
    stp(k, (1.0, 0, -.75), 3, 4, 1.5, .1, 0, BARK, HOLZ); [k.beam(HOLZ, (x, 0, .4 + e * .18), (x, .5, .4 - e * .08), .06, .06, 0) for x in (-.3, .3) for e in (1, -1)]; lg(k, (0, .44, .4), 1.1, .11, 0); axe(k, (-.75, .05, .65), .4, .3, .55, 0xc98a3a)
    [k.tube(0x8a6a44, [(x - .2, .05, z), (x + .2, .05, z + .05)], .05, 4) for x, z in ((.3, .95), (.35, 1.05))]; [k.cyl(ROPE, (.32, .05, z), .07, .03, 6, 1, (0, 0, PI / 2)) for z in (1.0,)]
    baum16(k, (1.9, 0, .75), .9); baum16(k, (-1.95, 0, .85), .8); baum16(k, (1.55, 0, 1.1), .6); [k.cyl(CUT, (x, 0, z), .1, .14, 7) for x, z in ((-.9, .95), (-1.3, 1.1))]; leute(k, (-.4, 0, .9), .6, T); mast(k, (.9, 0, .95), 1.4, .5, .34); k.mark('spots', (.2, 0, .95), PI)
def n16_stone_0(k):                                                     # Steinbruch: Felsstufen, ein Riesenstein auf Rollhölzern mit Grasseilen, Hammersteine, Rampe
    bod(k, 4.4, 2.9, GND); [k.rock(mix(AND, AND2, k.R()), (x, 0, z), (w, h, d), 12) for x, z, w, h, d in ((-1.5, -1.0, .7, .9, .5), (-.6, -1.1, .65, 1.2, .45), (.3, -1.05, .6, .85, .5), (1.2, -1.1, .55, .7, .45))]
    with k.at((-.3, 0, .25), .15): k.poly(AND, [(-.42, -.28), (.2, -.32), (.46, -.05), (.38, .3), (-.1, .34), (-.44, .1)], .45); [lg(k, (x, -.0, 0), .9, .06, PI / 2, HOLZ) for x in (-.35, .05, .4)]; [k.tube(0xc9b07a, [(x, .2, .32), (x * 1.3, .1, .9), (x * 1.5, .02, 1.3)], .015, 3) for x in (-.2, .2)]
    [k.ball(mix(0x6a6460, 0x8a8478, k.R()), (x, .06, z), .07, 0, .2) for x, z in ((.9, .5), (1.05, .65), (.75, .7))]; stumpf(k, 0x9a8458, (1.6, 0, .3), .8, 1.0, .5, .7, .35, .2); [bx(k, FEIN, (x, 0, z), (.32, .22, .26), (0, k.R(-.3, .3), 0)) for x, z in ((-1.6, .6), (-1.3, .8), (-1.5, .85))]; mast(k, (2.0, 0, -.6), 1.5, .5, .34); k.mark('spots', (.4, 0, .95), PI)
def balsa(k, p, ry=0, l=1.3, s=1.):
    """Schilfboot aus gebundenen Totora-Bündeln mit hochgezogenem Bug"""
    with k.at(p, ry, s):
        for e in (1, -1): k.tube(0xc9a85a, [(e * .1, .3, -l / 2), (e * .12, .12, -l * .35), (e * .12, .08, 0), (e * .12, .12, l * .35), (e * .1, .34, l / 2 + .05)], [.04, .09, .1, .09, .04], 6)
        k.tube(0xb8973e, [(0, .26, -l / 2 + .05), (0, .1, -l * .3), (0, .07, 0), (0, .1, l * .3), (0, .3, l / 2)], [.04, .08, .09, .08, .04], 6); [k.cyl(ROPE, (0, .08, z), .2, .05, 6, 1, (PI / 2, 0, 0)) for z in (-l * .3, 0, l * .3)]; k.rod(HOLZ, (0, .15, .1), (0, .95, .1), .02, 4); k.add([(0, .9, .12), (0, .3, .12), (0, .32, -.32), (0, .85, -.3)], [(0, 1, 2, 3), (3, 2, 1, 0)], T, 't', jit=.02)
def n16_harbor_0(k):                                                    # Hafen am See: Steinkai mit Treppe, Schilfboote zum Trocknen, Speicher, Molenturm mit Feuer, Netze
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, GND)
    see(k); mauer(k, (0, -.45, -.25), 4.4, .65, 1.1, 'poly', 0, 'vlr', deck=FEIN2); [steg(k, x, .7, .3, 2.7, (0xb89a5c, 0xa07848), HOLZ) for x in (-1.45, .45)]; treppe(k, (1.5, -.45, .9), .5, 4, .16, .15)
    haus(k, (-.6, 0, -1.85), 2.4, 1.0, .95, 'poly', .8, 0, 2, T); qollqa(k, (1.5, 0, -1.9), .4, .65); [balsa(k, (x, .2, -.3), PI / 2, 1.2) for x in (-.05,)]; balsa(k, (1.0, .2, -.4), PI / 2 + .15, 1.0)
    with k.at((1.6, -.45, 2.25)): rund(k, (0, 0, 0), .38, 1.5, 'poly', 9, 8); kegel(k, (0, 1.48, 0), .5, .55, 9, 2); k.ball(0xffb04a, (0, 1.2, .4), .06, 0, m='g'); k.mark('fire', (0, 1.2, .4))
    net(k, (-1.5, .2, -.75), .9, .55, 0, 0xc9b07a, T); [sck(k, (x, .2, -.5), 1.0) for x in (-.9, -.7)]; [urpu(k, (x, .2, -.35), .9) for x in (-2.0, -.55)]; [mast(k, (x, .2, .1), 1.5, .62, .42) for x in (-2.0, 2.0)]; leute(k, (.45, .2, .0), 0, T); k.mark('spots', (-.4, .2, .1), PI)
def n16_walls_c(k):
    k.ao = .6; k.aos = .55; mauer(k, (0, 0, 0), .62, 1.05, .62, 'poly', 0, 'vhlr', deck=FEIN2); bx(k, FEIN, (0, 1.05, 0), (.7, .1, .7)); [bx(k, FEIN, (math.sin(a) * .25, 1.15, math.cos(a) * .25), (.14, .14, .14), (0, a, 0)) for a in (PI / 4, 3 * PI / 4, -PI / 4, -3 * PI / 4)]; lat(k, [(.05, 1.15), (.05, 1.32)], HOLZ, 5, cap=False); k.add([(0, 1.32, 0), (.24, 1.27, 0), (0, 1.2, 0)], [(0, 1, 2), (2, 1, 0)], T, 't', jit=0)
def n16_walls_a(k):
    k.ao = .6; k.aos = .35; mauer(k, (.375, 0, 0), .75, .92, .46, 'poly', 0, 'vh', deck=FEIN2); bx(k, FEIN, (.375, .92, 0), (.75, .07, .5))
def n16_gates(k):                                                       # Tor: Polygonmauer, zwei Tortürme mit Walmdach, Durchgang mit doppeltem Trapezrahmen und Steinsturz
    bod(k, 4.4, 1.5, GND, 18); k.ao = .9; k.aos = .5
    for s in (1, -1):
        mauer(k, (s * 1.95, 0, 0), .6, .92, .46, 'poly', 0, 'vh', deck=FEIN2); x = s * 1.22; mauer(k, (x, 0, 0), .86, 2.1, 1.3, 'poly', 0, 'vhlr' if True else '', deck=FEIN2); walm(k, (x, 2.1, 0), .86, 1.3, .7, 0, .14); [tuer(k, (x, 1.25, e * .65), .2, .3, 0 if e > 0 else PI, DUNK) for e in (1, -1)]
        [tuch(k, (x, 1.0, e * .67), .5, .8, 0 if e > 0 else PI, T, WEI, 3) for e in (1, -1)]; mast(k, (x, 2.7, 0), .6, .55, .38)
    for e in (1, -1):
        with k.at((0, 0, 0), 0 if e > 0 else PI): mauer(k, (0, 1.38, .32), 1.6, .62, .5, 'fein', 0, 'v'); [k.add([(q * .8, 0, .575), (q * .7, 0, .575), (q * .56, 1.38, .575), (q * .8, 1.38, .575)], [(0, 1, 2, 3)[::q]], FEIN) for q in (1, -1)]; [k.add([(q * .7, 0, .575), (q * .7, 0, .3), (q * .56, 1.38, .3), (q * .56, 1.38, .575)], [(0, 1, 2, 3)[::-q]], FEIN2) for q in (1, -1)]; [k.add([(q * .88, 0, .6), (q * .8, 0, .6), (q * .8, 1.45, .6), (q * .88, 1.45, .6)], [(0, 1, 2, 3)[::q]], tint(FEIN, .93)) for q in (1, -1)]; tocapu(k, (0, 1.62, .6), 1.5, .14, 7); sonne(k, (0, 1.85, .62), .14)
    bx(k, FEIN, (0, 2.0, 0), (1.62, .1, 1.1))
    with k.part('door', (0, 0, 0)): [bx(k, mix(HOLZ, 0xa07848, k.R()), (-.66 + i * .19, .04, 0), (.15, 1.2, .08)) for i in range(8)]; [bx(k, 0xc9b07a, (0, y, 0), (1.52, .05, .11)) for y in (.25, .65, 1.05)]; chakana(k, (0, .62, .04), .17, 0, T)
# ====================================================================== Verzeichnis
_G = dict(globals())
ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_16|fhome_16_\d(_[bc])?|uniq_16|n16_\w+)$', n)}
