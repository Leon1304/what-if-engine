# Neuer Bildstil, Gebäude der Zulu (Volk 13): Bienenkorbhütten aus geflochtenem Gras mit Seilnetz, im Ring um den Viehkraal, Reisigzäune, Palisaden, ovale Rindslederschilde, Nguni-Rinder, Kegeldachhütten mit Perlmustern
#   Blender -b --factory-startup --python bannermark/blender/stilb_13.py [-- nur=hall_2_13,fhome*]      danach: node bannermark/tools/pack.mjs sb13
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilextra_natur import *
G1, G2, G3, SEIL_, STOCK, STOCK2, ERDE, LEHMZ, DUNK = 0xdcb970, 0xcda75c, 0xe8ca88, 0x94683a, 0x7a5230, 0x5f4028, 0xc49a80, 0xb58a72, 0x241812
KARM, KN, ELF, STZ = 0xb5392c, 0x2c2622, 0xefe2c4, (0x9c8a78, 0x86766a, 0xb0a08c)
def gehoern(k, p, s=1., ry=0, c=ELF, neig=.0):
    """Weit geschwungenes Rinderhörnerpaar in der Ebene x-y"""
    with k.at(p, ry, s, neig):
        for e in (1, -1): Q = [(e * .05, 0, 0), (e * .24, .05, 0), (e * .37, .2, 0), (e * .36, .4, .02), (e * .27, .54, .04)]; k.tube(c, Q, [.045, .042, .034, .024, .006], 5)
def zuschild(k, p, h=.9, ry=0, c=T, c2=WEISS, v=0, w=None, stock=True, rx=0.):
    """Großer Oval­schild aus Rindsleder: Mittelstab, zwei Reihen Schlitze, Fellflecken"""
    w = w or h * .5; n = 12; O = [(math.sin(i / n * TAU) * w / 2, h / 2 - math.cos(i / n * TAU) * h / 2) for i in range(n)]; m = 't' if c == T else 'v'; cc = tint(ZIEGEL, .92) if c == T else c
    with k.at(p, ry, 1, rx):
        V = [(x, y, .035 - .09 * (x / w) ** 2) for x, y in O] + [(0, h / 2, .06)]; faces(k, V, [(n, (i + 1) % n, i) for i in range(n)], [rgb(cc)] * n, m); faces(k, [(x, y, z - .03) for x, y, z in V], [(n, i, (i + 1) % n) for i in range(n)], [rgb(0xb08a5c)] * n)
        [[faces(k, [(x * w - .022, y * h, .063), (x * w + .022, y * h, .063), (x * w + .022, y * h + .05, .063), (x * w - .022, y * h + .05, .063)], [(0, 1, 2, 3)], [rgb(c2)]) for x in (-.14, .14)] for y in (.22, .34, .46, .58, .7)]
        if v: flach_r(k, [(w * a, h * b) for a, b in ((-.42, .5), (-.2, .4), (-.22, .24), (-.36, .32))], KN, (0, 0, .045)); flach_r(k, [(w * a, h * b) for a, b in ((.24, .78), (.4, .62), (.42, .46), (.22, .56))], KN, (0, 0, .045))
        stock and k.rod(STOCK2, (0, -.1, .075), (0, h + .16, .075), .018, 4); stock and knauf(k, WEISS, (0, h + .18, .075), .045)
def profil(r, h, n=6, steil=.62): return [(r * math.cos(t) ** steil, h * math.sin(t) ** .96) for t in [i / n * PI / 2 * .965 for i in range(n + 1)]]
def grasdom(k, p, r, h, n=16, ringe=6, netz_=9, c=(G1, G2, G3), krone=True, kranz=None, sockel_=None, offen=None):
    """Kuppel aus Graslagen, darüber das geknüpfte Seilnetz. kranz = Farbe eines Perlbands unten. Gibt die Spitze zurück"""
    with k.at(p):
        Q = profil(r, h, ringe); R = []; C = []
        for i, (a, b) in enumerate(Q[:-1]): R += [(a * 1.012 + .012, b), (Q[i + 1][0] * 1.012 + .034, Q[i + 1][1] - .015)]; C += [c[i % 3], tint(c[i % 3], 1.1)]
        dreh(k, C, R + [(0, h)], n); M = profil(r + .045, h + .025, 7)
        for s in (1, -1):
            for j in range(netz_): a0 = j / netz_ * TAU; streif(k, SEIL_, [(math.sin(a0 + s * i * .16) * q * 1.01, y, math.cos(a0 + s * i * .16) * q * 1.01) for i, (q, y) in enumerate(M[:-1])], .035, (0, h * .2, 0))
        sockel_ and dreh(k, [sockel_, tint(sockel_, 1.1)], [(r * 1.07, 0), (r * 1.05, .14), (r * .9, .16)], n)
        kranz is not None and perlband(k, r * 1.035, h * .1, h * .15, n, kranz)
        if krone: dreh(k, [SEIL_, G3, SEIL_, G3], [(r * .17 + .03, h - .05), (r * .15 + .03, h + .05), (r * .1 + .02, h + .07), (r * .07 + .02, h + .2), (0, h + .24)], 8); [k.rod(STOCK, (0, h + .1, 0), (math.sin(a) * .1, h + .36, math.cos(a) * .1), .016, 4) for a in (0, 2.1, 4.2)]
    return p[1] + h + .24
def perlband(k, r, y, h, n=16, c=T, C=(WEISS, KARM)):
    """Ring aus Perlendreiecken um eine runde Wand"""
    dreh(k, tint(ZIEGEL, .9) if c == T else c, [(r, y), (r, y + h)], n, 't' if c == T else 'v'); q = r + .008 + r * (1 - math.cos(PI / n)) * .3
    for i in range(n): a, b = (i / n * TAU, (i + 1) / n * TAU); m = (a + b) / 2; P = lambda w, yy: (math.sin(w) * (q + .004), yy, math.cos(w) * (q + .004)); u = (b - a) * .36; e = math.cos(PI / n); faces(k, [P(m - u, y + h * .12), P(m + u, y + h * .12), P(m, y + h * .88)], [(0, 1, 2)], [rgb(C[i % len(C)])])
def eingang(k, p, w=.5, h=.52, t=.28, ry=0, matte=True, c=(G2, G3)):
    """Niedriger Eingangstunnel aus gebogenen Ruten mit Flechtrand, davor eine aufgerollte Matte in Spielerfarbe"""
    with k.at(p, ry):
        B = [(-w / 2, 0)] + [(-math.cos(i / 6 * PI) * w / 2, h * .45 + math.sin(i / 6 * PI) * h * .55) for i in range(7)] + [(w / 2, 0)]; g = 1.28; m = len(B)
        V = [(x * g, y * 1.16, z) for z in (-t, .0) for x, y in B]; faces(k, V, [(m + i + 1, m + i, i, i + 1) for i in range(m - 1)], [tint(c[i % 2], 1.02) for i in range(m - 1)]); faces(k, [(x, y, .012) for x, y in B], [tuple(reversed(range(m)))], [rgb(DUNK)])
        faces(k, [(x * g, y * 1.16, .0) for x, y in B] + [(x, y, .03) for x, y in B], [(m + i, m + i + 1, i + 1, i)[::-1] for i in range(m - 1)], [tint(G3, 1.05)] * (m - 1)); k.tube(SEIL_, [(x * 1.15, y * 1.09, .03) for x, y in B], .028, 4)
        if matte: k.rod(T, (-w * .46, h * .86, .07), (w * .46, h * .86, .07), .055, 6, m='t'); flach(k, tint(ZIEGEL, .9), (0, h * .62, .06), w * .84, h * .22, m='t')
def huette(k, p, r=.8, h=None, ry=0, **kw):
    """Iqukwane, die Bienenkorbhütte, samt Eingang"""
    h = h or r * 1.18; t = kw.pop('tw', min(.56, r * .6)); top = grasdom(k, p, r, h, **kw); eingang(k, (p[0] + math.sin(ry) * (r + .14), p[1], p[2] + math.cos(ry) * (r + .14)), t, min(.62, h * .56), .32, ry); return top
def reisig(k, a, b, h=.42, c=(0x9a7044, 0x84603a)):
    """Flechtzaun aus Reisig zwischen Pfählen"""
    L = math.dist(a, b); ry = math.atan2(-(b[1] - a[1]), b[0] - a[0]); n = max(1, round(L / .42))
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), ry): k.box(c[0], (0, .03, 0), (L, h * .86, .07), b=0); [k.beam(c[1], (-L / 2 + L * i / n, 0, 0), (-L / 2 + L * i / n + k.R(-.03, .03), h + k.R(.03, .12), 0), .065, .1, 0) for i in range(n + 1)]; [k.box(tint(c[1], 1.25), (0, h * f, 0), (L + .04, .045, .11), b=0) for f in (.3, .72)]
def ring_(k, p, r, n=12, weit=.6, h=.42, offen=0., zaun_=None): rundpferch(k, p, r, zaun_ or (lambda k, a, b: reisig(k, a, b, h)), offen, weit, n)
def pfahlring(k, r, n, weit=.6, h=1., offen=0., p=(0, 0), C=(0x8a5f38, 0x7a5230, 0x9a6e42), rr=.085):
    """Ring aus angespitzten Pfählen mit zwei Seilen"""
    W = [offen + weit / 2 + (TAU - weit) * i / (n - 1) for i in range(n)]; [pfahl(k, (p[0] + math.sin(a) * r, 0, p[1] + math.cos(a) * r), h * k.R(.92, 1.06), rr, k.pick(C), .18, 5) for a in W]
    for y in (.38, .76): [streif(k, SEIL_, [(p[0] + math.sin(a) * (r + s * (rr + .01)), h * y, p[1] + math.cos(a) * (r + s * (rr + .01))) for a in W], .05, (p[0], h * y, p[1]) if s > 0 else (p[0] + math.sin(offen + PI) * 0, h * y + 50., p[1])) for s in (1,)]
def rind(k, p, ry=0, c=0xefe4d0, c2=0x6a3f26, s=1., liegt=False):
    """Nguni-Rind mit geflecktem Fell und weiten Hörnern"""
    y = .0 if not liegt else -.17
    with k.at((p[0], p[1] + y * s, p[2]), ry, s):
        rohr(k, c, [(0, .36, -.34, .07, .08), (0, .37, -.28, .12, .14), (0, .35, -.02, .135, .155), (0, .38, .22, .12, .15), (0, .43, .32, .07, .1)], 9, 1, up=(0, 1, 0)); k.ball(c, (0, .48, .2), (.07, .07, .1), 1)
        rohr(k, c2, [(0, .42, .27, .07, .085), (0, .5, .42, .062, .07), (0, .47, .52, .052, .05), (0, .42, .6, .04, .035)], 7, 1, up=(0, 1, 0)); [k.ball(c2, (e * .085, .36 + .04 * i, z), (.065, .1, .11), 1, .12) for e, z, i in ((1, -.12, 1), (-1, .08, 0), (-1, -.24, 1))]; gehoern(k, (0, .55, .42), .5)
        liegt or [k.beam(c if i % 2 else c2, (x, .3, z), (x, 0, z), .065, .065, 0) for i, (x, z) in enumerate(((.08, .2), (-.08, .2), (.08, -.24), (-.08, -.24)))]; k.beam(c2, (0, .44, -.35), (.02, .12, -.4), .03, .03, 0)
NGU = ((0xefe4d0, 0x6a3f26), (0x4a322a, 0xe8dcc8), (0xb8743a, 0xf0e6d2), (0xded0b8, 0x2f2a2a), (0x8a5232, 0xefe4d0))
def herde(k, L, s=.85): [rind(k, (x, 0, z), r, *NGU[i % 5], s, i % 3 == 2) for i, (x, z, r) in enumerate(L)]
def kegelhaus(k, p, r=.8, h=.75, dh=1.1, band=T, ry=0, c=0xe9d8b8, lagen=5, tb=(), n=14, tw=.44, tuer_=True, fen=(-.95, .95), rauch=False):
    """Rundhaus mit glatter Lehmwand, Perlmuster und dickem Kegeldach"""
    with k.at(p, ry):
        dreh(k, [LEHMZ, c, tint(c, 1.04)], [(r * 1.06, 0), (r * 1.04, h * .2), (r, h * .24), (r * .98, h)], n); band is not None and perlband(k, r * 1.0, h * .48, h * .36, n, band); strohdach(k, (0, h - .1, 0), r * 1.36, dh, n=n + 2, rows=lagen, band=tb, c=(G1, G2, G3)); dreh(k, [SEIL_, G3], [(.13, h + dh - .2), (.1, h + dh + .02), (0, h + dh + .12)], 7)
        if tuer_: tuer13(k, (0, 0, r * 1.02), tw, h * .86)
        [fen13(k, (math.sin(a) * r * 1.02, h * .5, math.cos(a) * r * 1.02), .17, .2, a) for a in fen]; rauch and k.mark('smoke', (0, h + dh + .1, 0))
    return p[1] + h + dh
def tuer13(k, p, w=.44, h=.7, ry=0):
    with k.at(p, ry): flach(k, DUNK, (0, 0, .02), w, h); [k.box(STOCK, (e * (w / 2 + .03), 0, .02), (.07, h + .06, .09), b=0) for e in (1, -1)]; k.box(STOCK, (0, h, .02), (w + .2, .08, .1), b=0); flach(k, tint(ZIEGEL, .88), (-w * .24, h * .1, .04), w * .5, h * .86, m='t'); [flach(k, WEISS, (-w * .24, h * f, .046), w * .5, .035) for f in (.3, .6)]
def fen13(k, p, w=.18, h=.22, ry=0):
    with k.at(p, ry): k.box(STOCK, (0, -.03, 0), (w + .09, h + .08, .05), b=0); flach(k, GLUT, (0, .0, .03), w, h); k.box(STOCK, (0, 0, .03), (.03, h, .02), b=0)
def strohwand(k, p, w, h, d): wand_flecht(k, p, w, h, d, c=(0xc49a5a, 0xb08a4c, 0xd2ab6c), rc=STOCK)
def grasdach(k, p, w, d, h=.5, hp=1., ry=0, n=3):
    """Offenes Schutzdach aus Gras auf Astgabeln"""
    with k.at(p, ry): [k.rod(STOCK, (x, 0, z), (x, hp + .03, z), .05, 5) for x in [(-w / 2 + w * i / (n - 1)) for i in range(n)] for z in (-d / 2, d / 2)]; [k.rod(STOCK, (-w / 2 - .1, hp, z), (w / 2 + .1, hp, z), .045, 5) for z in (-d / 2, d / 2)]; dach(k, (0, hp, 0), w, d, h, 0, .22, .16, deck=D_STROH.neu(la=.4, br=.4), giebel=None, rand=SEIL_, first='stroh', sag=.05)
def vorratskorb(k, p, r=.3, h=.5, hoch=.35, c=(G2, G1)):
    """Isilulu: riesiger geflochtener Kornkorb auf Pfählen mit Deckel"""
    with k.at(p): hoch and [k.rod(STOCK, (a * r * .6, 0, b * r * .6), (a * r * .6, hoch + .05, b * r * .6), .04, 5) for a in (1, -1) for b in (1, -1)]; hoch and k.cyl(STOCK2, (0, hoch - .03, 0), r * .95, .06, 9); m = 5; dreh(k, [c[i % 2] for i in range(m)] + [SEIL_], [(r * (.72 + .32 * math.sin((i + .6) / m * PI * .8)), hoch + .03 + h * i / m) for i in range(m + 1)], 11); dreh(k, [G3, SEIL_, G1], [(r * 1.02, hoch + h), (r * .62, hoch + h + .14), (r * .2, hoch + h + .24), (0, hoch + h + .32)], 11)
def moerser(k, p, s=1.): dreh(k, [STOCK2, STOCK, STOCK2, NACHT], [(.1 * s, 0), (.07 * s, .1 * s), (.14 * s, .3 * s), (.1 * s, .24 * s)], 9, p=p); k.rod(STOCK, (p[0], p[1] + .2 * s, p[2]), (p[0] + .1 * s, p[1] + .68 * s, p[2] + .04 * s), .03 * s, 6)
def biertopf(k, p, s=1.): dreh(k, [0x2f2624, 0x3a2f2b, KARM, 0x3a2f2b, 0x1a1412], [(.09 * s, 0), (.17 * s, .1 * s), (.17 * s, .17 * s), (.14 * s, .22 * s), (.1 * s, .25 * s), (0, .22 * s)], 9, p=p)
def trommel_(k, p, s=1.): dreh(k, [STOCK2, 0xa9623c, WEISS, 0xe9d8b8], [(.13 * s, 0), (.16 * s, .2 * s), (.17 * s, .34 * s), (.16 * s, .38 * s), (0, .385 * s)], 9, p=p)
def fell_gestell(k, p, ry=0, s=1., i=0):
    """Rinderhaut, zum Trocknen in einen Rahmen gespannt"""
    c, c2 = NGU[i % 5]
    with k.at(p, ry, s): [k.rod(STOCK, (e * .42, 0, 0), (e * .42, 1.0, 0), .03, 4) for e in (1, -1)]; [k.rod(STOCK, (-.46, y, 0), (.46, y, 0), .025, 4) for y in (.1, .96)]; O = [(-.3, .2), (-.16, .26), (0, .16), (.16, .26), (.3, .2), (.24, .5), (.32, .82), (.12, .8), (0, .92), (-.12, .8), (-.32, .82), (-.24, .5)]; [faces(k, [(x, y, z) for x, y in O] + [(0, .52, z)], [((i, (i + 1) % 12, 12) if z > 0 else ((i + 1) % 12, i, 12)) for i in range(12)], [rgb(c)] * 12) for z in (.015, -.015)]; flach_r(k, [(-.1, .3), (.08, .34), (.1, .56), (-.04, .5)], c2, (0, 0, .022)); flach_r(k, [(.0, .62), (.16, .66), (.1, .78), (-.02, .74)], c2, (0, 0, .022))
def affe(k, p, s=1.): return marula(k, p, s)
def marula(k, p, s=1.):
    """Schirmakazie: schräger Stamm, flache breite Krone"""
    with k.at(p, .3, s): k.tube(0x7a5c42, [(0, 0, 0), (.06, .5, 0), (-.02, .95, .02)], [.11, .08, .06], 6); [k.rod(0x7a5c42, (-.02, .9, .02), (math.sin(a) * .42, 1.3, math.cos(a) * .42), .045, 5) for a in (0, 1.6, 3.1, 4.7)]; [dreh(k, [0x6f8f3e, 0x86a84a, 0x9aba58], [(.0, -.04), (q, .03), (q * .8, .15), (0, .22)], 9, p=(x, y, z)) for x, y, z, q in ((0, 1.34, 0, .55), (.42, 1.26, .18, .36), (-.4, 1.22, -.1, .38), (.05, 1.25, -.42, .32))]
def stange13(k, p, h=1.6, ry=0): 
    """Mast mit Ochsenhorn und hängendem Banner in Spielerfarbe"""
    k.rod(STOCK, p, (p[0], p[1] + h, p[2]), .035, 5); gehoern(k, (p[0], p[1] + h - .02, p[2]), .42, ry); banner(k, (p[0], p[1] + h - .1, p[2] + .03), .36, .7, ry, True, WEISS, z_perle, False)
def z_perle(k, r, c=WEISS):
    """Perlenraute aus vier Feldern"""
    for x, y, q, cc in ((0, 0, .5, c), (0, .62, .3, KARM), (0, -.62, .3, KARM), (.0, 0, .24, 0xe6b83a)): _raute(k, x * r, y * r, q * r, cc, .046 + (.004 if q < .25 else 0))
def _raute(k, x, y, r, c, z): faces(k, [(x, y - r, z), (x + r * .8, y, z), (x, y + r, z), (x - r * .8, y, z)], [(0, 1, 2, 3)], [rgb(c)])
def grund(k, w=2.85, d=2.8): platz(k, (0, 0, .05), w, d, ERDE)
def hof(k, w=5.8, d=5.7): platz(k, (0, 0, 0), w, d, ERDE, n=20)
def lat(k, x, z, h=.9): anker(k, 'laterne', (x, 0, z), h)
def herd(k, x, z, r=.17, rauch=True): herdstelle(k, (x, 0, z), r, c=STZ); rauch or k.smoke.pop()
def zierschilde(k, L, h=.8): [zuschild(k, (x, .08, z), h, r, T if i % 2 == 0 else (WEISS, 0x8a5232)[i // 2 % 2], WEISS if i % 2 == 0 else KN, i % 2, rx=-.12) for i, (x, z, r) in enumerate(L)]
S = Art(wand=strohwand, wand2=strohwand, wand0=strohwand, deck=[D_STROH, D_STROH, D_STROH], dachart=dict(giebel=G2, fach=False, rand=SEIL_, first='stroh'), turm=lambda k, A, p, r, h, rang, n: strohdach(k, p, r * 1.15, h, rows=4, band=()), sockel=None, tuer=tuer13, fenster=lambda k, p, w=.3, h=.3, ry=0: fen13(k, p, .2, .22, ry), pfosten=lambda k, p, h: k.rod(STOCK, p, (p[0], p[1] + h, p[2]), .05, 5), zaun=reisig, rauch=None, boden=STZ, holz=STOCK, stein=STZ, platz=ERDE, zeichen=z_perle, hof=HOF_WILD, baum='palme')
# ---------- Wohnhäuser ----------
def h00(k): grund(k); huette(k, (-.35, 0, -.4), .84, .98); ring_(k, (.92, 0, .55), .42, 7, .9, .3, PI * 1.25); rind(k, (.92, 0, .55), -.6, *NGU[0], .55); herd(k, -.45, 1.1, .15); moerser(k, (.3, 0, 1.1)); biertopf(k, (.95, 0, -.75)); biertopf(k, (.7, 0, -.95), .8); lat(k, -1.1, .95); anker(k, 'schlot', (.75, 0, -1.25), 1.4, .1)
def h00b(k): grund(k); huette(k, (-.62, 0, -.55), .66, .8, .25); huette(k, (.78, 0, -.35), .5, .6, -.3, netz_=7, n=14); fell_gestell(k, (.85, 0, .75), -.4, .72, 2); herd(k, -.05, .85, .18); korb(k, (-.95, 0, .75), .15, G2); korb(k, (-.7, 0, 1.0), .12, G1, (0xe9d8b8, 0xc79a44)); huhn(k, (.25, 0, 1.15), 2.); lat(k, -1.2, 1.0); anker(k, 'schlot', (.15, 0, -1.2), 1.3, .1)
def h00c(k):      # Hütte im Bau: das Gerüst aus gebogenen Ruten ist erst halb gedeckt
    grund(k); r, h = .8, 1.16
    with k.at((-.3, 0, -.45)):
        M = profil(r, h, 6); [streif(k, STOCK, [(math.sin(a) * q, y, math.cos(a) * q) for q, y in M], .05, (0, 0, 0)) for a in [i / 14 * TAU for i in range(14)]]; [streif(k, STOCK, [(math.sin(a) * q, y, math.cos(a) * q) for q, y in M], .05, (math.sin(a) * 9, 5, math.cos(a) * 9)) for a in [i / 14 * TAU for i in range(14)]]; [k.tube(SEIL_, [(math.sin(a) * M[j][0], M[j][1], math.cos(a) * M[j][0]) for a in [i / 12 * TAU for i in range(13)]], .02, 4) for j in (1, 2, 3, 4)]
        R = [(q * 1.02 + (.03 if i % 2 else 0), y) for i, (q, y) in enumerate(profil(r, h, 5))]; n = 9; V = [(math.sin(PI * .62 + a / n * PI * 1.05) * q, y, math.cos(PI * .62 + a / n * PI * 1.05) * q) for q, y in R for a in range(n + 1)]; F = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(3) for i in range(n)]; faces(k, V, F + [tuple(reversed(f)) for f in F], [tint((G1, G2, G3)[f[0] // (n + 1) % 3], 1.) for f in F] + [rgb(0x9a7a48)] * len(F))
    [k.rod(STOCK, (-.3, 1.12, -.45), (-.3 + math.sin(a) * .12, 1.42, -.45 + math.cos(a) * .12), .02, 4) for a in (0, 2.1, 4.2)]; eingang(k, (-.3, 0, .48), .48, .5, .2); [dreh(k, [G2, SEIL_, G1], [(.12, 0), (.07, .24), (.08, .3), (.16, .52), (0, .54)], 7, p=(x, 0, z)) for x, z in ((.85, -.2), (1.1, -.45), (1.12, -.05))]; leiter(k, (.72, 0, -.05), (.3, .75, -.2), .24, 4, STOCK); [k.tube(STOCK, [(.7 + i * .1, .02, .55), (.85 + i * .1, .06, .85), (.75 + i * .1, .02, 1.15)], .02, 4) for i in range(4)]; herd(k, -.85, 1.0, .15); banner(k, (-.3, .95, .55), .3, .36, 0, False, WEISS, z_perle, False); lat(k, .15, 1.2); anker(k, 'schlot', (.9, 0, -1.15), 1.3, .1)
def h10(k): grund(k); dreh(k, [STZ[1], STZ[0], STZ[2]], [(1.08, 0), (1.04, .17), (0, .17)], 14, p=(-.15, 0, -.35)); huette(k, (-.15, .16, -.35), .92, 1.16); vorratskorb(k, (1.08, 0, -.75), .25, .42, .32); vorratskorb(k, (1.12, 0, -.1), .2, .32, .26); ring_(k, (0, 0, .0), 1.36, 15, 3.6, .34, 0.); zuschild(k, (.72, .1, .42), .66, .5, rx=-.1); herd(k, .5, 1.05, .16); biertopf(k, (-.55, 0, .95)); biertopf(k, (-.8, 0, .8), .8); lat(k, -.3, 1.25); anker(k, 'schlot', (.75, 0, -1.25), 1.7, .1)
def h10b(k):      # Große Hütte mit gedecktem Vorhof und Küchendach
    grund(k); huette(k, (-.5, 0, -.5), .8, 1.1, netz_=9); grasdach(k, (.82, 0, -.35), .78, .9, .42, .85, PI / 2, 2); herd(k, .82, -.3, .17); biertopf(k, (1.1, 0, .0), .8); k.tube(STOCK, [(-1.1, 0, .85), (-1.1, .72, .85)], .035, 5); k.tube(STOCK, [(.1, 0, .85), (.1, .72, .85)], .035, 5); segel(k, (-1.1, .9, .42), (.1, .9, .42), (.1, .68, .9), (-1.1, .68, .9), .06, 4, T, WEISS); trommel_(k, (.85, 0, .8)); teppich(k, (-.45, 0, 1.1), .5, .45); korb(k, (.5, 0, 1.1), .13, G2); lat(k, .25, 1.25); anker(k, 'schlot', (.2, 0, -1.25), 1.7, .1)
def h10c(k): grund(k); kegelhaus(k, (-.2, 0, -.4), .82, .78, 1.05, tb=(2,)); grasdom(k, (.98, 0, .25), .34, .42, 12, 4, 6); ring_(k, (.15, 0, .15), 1.28, 8, 4.6, .3, 0.35); moerser(k, (.45, 0, .85)); herd(k, -.45, 1.0, .16); huhn(k, (.1, 0, 1.15), 1.); huhn(k, (.85, 0, .95), 2.6, 0x9a5a34); lat(k, -1.05, 1.0); anker(k, 'schlot', (.75, 0, -1.2), 1.8, .1)
def h20(k):      # Hütte des Häuptlings: zweistufiges Grasdach, Hörner, Steinring, Schildwache
    grund(k); dreh(k, [STZ[2], STZ[1], STZ[0], STZ[1]], [(1.24, 0), (1.2, .12), (1.14, .13), (1.1, .28), (0, .28)], 16, p=(0, 0, -.25)); y = .27; grasdom(k, (0, y, -.28), 1.0, 1.1, 18, 6, 11, krone=False); grasdom(k, (0, y + .86, -.28), .6, .72, 14, 4, 8, (G3, G1, G2)); eingang(k, (0, y, .86), .54, .6, .36); gehoern(k, (0, y + .72, .84), .62); treppe(k, (0, 0, .96), .6, 2, c=STZ[1], tief=.16, h=.13); zierschilde(k, ((-.62, .74, -.35), (.62, .74, .35)), .74); herd(k, .85, 1.15, .14); vorratskorb(k, (-1.15, 0, .45), .2, .3, .22); biertopf(k, (-.75, 0, 1.15)); fahne(k, (1.28, 0, .3), 1.5, .45, .3); lat(k, -.4, 1.3); anker(k, 'schlot', (.95, 0, -1.2), 2., .1)
def h20b(k):      # Gehöft: drei Hütten um den kleinen Viehkraal
    grund(k); huette(k, (-.05, 0, -.85), .6, 1.32, netz_=8, n=14); huette(k, (-.95, 0, .05), .44, .58, 1.1, netz_=6, n=12, ringe=5); huette(k, (.95, 0, .05), .44, .58, -1.1, netz_=6, n=12, ringe=5); ring_(k, (0, 0, .62), .62, 11, .8, .36); herde(k, ((-.18, .55, .5), (.22, .75, 2.4)), .58); stange13(k, (.95, 0, 1.1), 1.35); herd(k, -.95, .95, .15); lat(k, .55, 1.35); anker(k, 'schlot', (.75, 0, -1.25), 1.7, .1)
def h20c(k):      # Hohes Rundhaus mit Veranda aus Pfählen und bemalter Wand
    grund(k); dreh(k, [LEHMZ, tint(LEHMZ, 1.2)], [(1.26, 0), (1.22, .1), (0, .1)], 16, p=(0, 0, -.25)); kegelhaus(k, (0, .1, -.25), .78, 1.02, 1.3, c=0xf0e4cc, lagen=6, n=16, tw=.46); [k.rod(STOCK, (math.sin(a) * 1.04, .08, -.25 + math.cos(a) * 1.04), (math.sin(a) * .98, 1.06, -.25 + math.cos(a) * .98), .04, 5) for a in [(i + .5) / 9 * TAU for i in range(9)]]; k.tube(STOCK, [(math.sin(a) * .98, 1.04, -.25 + math.cos(a) * .98) for a in [i / 12 * TAU for i in range(13)]], .035, 4); beet(k, (-.95, 0, 1.15), .7, .36, 0, STOCK, art='gemuese'); herd(k, .55, 1.12, .15); trommel_(k, (1.1, 0, .9), .9); moerser(k, (1.2, 0, .5), .9); lat(k, -.2, 1.28); anker(k, 'schlot', (.9, 0, -1.2), 2., .1)
# ---------- Haupthallen ----------
def hall0(k): hof(k); ring_(k, (0, 0, 0), 2.72, 26, .75, .5); huette(k, (0, 0, -1.05), 1.35, 2.15, n=18, ringe=7, netz_=13, tw=.62); gehoern(k, (0, 2.3, -1.05), .95); gehoern(k, (0, .78, .52), .7); huette(k, (-1.85, 0, .05), .58, .72, .9, netz_=7, n=12, ringe=5); huette(k, (1.85, 0, .05), .58, .72, -.9, netz_=7, n=12, ringe=5); herdstelle(k, (0, 0, 1.3), .26, c=STZ); [bank(k, (e * .75, 0, 1.45), .6, e * .9, STOCK) for e in (1, -1)]; zierschilde(k, ((-.85, .35, -.4), (.85, .35, .4)), .95); [stange13(k, (e * .78, 0, 2.55), 2.1) for e in (1, -1)]; herde(k, ((1.75, 1.35, -.7), (-1.7, 1.5, .5)), .75); marula(k, (2.05, 0, -1.55), 1.1); vorratskorb(k, (-1.85, 0, -1.3), .36, .55, .4); lat(k, -.5, 2.3); lat(k, .5, 2.3); anker(k, 'zier', (0, 1.95, -1.05), .6); anker(k, 'schlot', (1.35, 0, -2.3), 2., .15); anker(k, 'kessel', (-2.5, 0, -.5), .8); anker(k, 'leiste', (-.5, 1.1, .2), (.5, 1.1, .2))
def hall1(k):
    hof(k, 5.9, 5.8); pfahlring(k, 2.72, 46, .72, .85); dreh(k, [STZ[2], STZ[1], STZ[0]], [(1.95, 0), (1.88, .32), (0, .32)], 20, p=(0, 0, -.75)); y = .31; grasdom(k, (0, y, -.8), 1.55, 2.1, 20, 7, 14, krone=False); grasdom(k, (0, y + 1.65, -.8), .95, 1.25, 16, 5, 10, (G3, G1, G2)); gehoern(k, (0, y + 3.0, -.8), 1.05); eingang(k, (0, y, .92), .66, .74, .42); gehoern(k, (0, y + .9, .9), .95); treppe(k, (0, 0, 1.08), .9, 3, c=STZ[1], tief=.17, h=.1)
    zierschilde(k, ((-1.15, .95, -.5), (-.68, 1.14, -.2), (.68, 1.14, .2), (1.15, .95, .5)), .95); [huette(k, (e * 2.0, 0, .55), .52, .68, -e * .9, netz_=7, n=12, ringe=5) for e in (1, -1)]; [stange13(k, (e * .85, 0, 2.6), 2.35) for e in (1, -1)]; herdstelle(k, (-.75, 0, 1.9), .22, c=STZ); feuerschale(k, (.75, 0, 1.9), .2, .42, STOCK, False); herde(k, ((1.7, 1.75, -2.4),), .75); trommel_(k, (-1.55, 0, 1.6), 1.3); trommel_(k, (-1.25, 0, 1.85), 1.1); lat(k, -.45, 2.45); lat(k, .45, 2.45); anker(k, 'zier', (0, 2.45, -.8), .7); anker(k, 'schlot', (1.55, 0, -2.25), 2.4, .16); anker(k, 'kessel', (-2.35, 0, -.6), .85); anker(k, 'leiste', (-.55, 1.5, .6), (.55, 1.5, .6))
def hall2(k):      # Indlunkulu, das Große Haus: dreistufige Riesenkuppel auf Steinringen, Stoßzahntor, Schildwache
    hof(k, 5.9, 5.9); pfahlring(k, 2.78, 48, .8, .9); dreh(k, [STZ[2], STZ[1], STZ[0], STZ[1], STZ[2]], [(2.3, 0), (2.24, .26), (2.02, .27), (1.95, .6), (0, .6)], 22, p=(0, 0, -.55)); y = .59
    grasdom(k, (0, y, -.6), 1.72, 2.05, 22, 7, 15, krone=False, kranz=T); grasdom(k, (0, y + 1.5, -.6), 1.12, 1.2, 18, 5, 11, (G3, G1, G2), krone=False); grasdom(k, (0, y + 2.4, -.6), .6, .75, 14, 4, 8); gehoern(k, (0, y + 3.3, -.6), 1.35); eingang(k, (0, y, 1.28), .8, .92, .5); gehoern(k, (0, y + 1.1, 1.22), 1.15); treppe(k, (0, 0, 1.55), 1.1, 5, c=STZ[1], tief=.15, h=.11)
    for e in (1, -1): k.tube(ELF, [(e * .72, .0, 2.35), (e * .86, .6, 2.35), (e * .74, 1.15, 2.33), (e * .4, 1.52, 2.3)], [.13, .11, .08, .03], 7); huette(k, (e * 2.05, 0, 1.1), .5, .66, -e * .6, netz_=7, n=12, ringe=5); stange13(k, (e * 1.2, 0, 2.62), 2.7); feuerschale(k, (e * .98, .0, 1.95), .2, .5, STOCK, False); lat(k, e * .55, 2.72, .95); anker(k, 'schlot', (e * 1.7, 0, -2.1), 2.8, .17)
    zierschilde(k, ((-1.55, 1.05, -.75), (-1.18, 1.3, -.45), (1.18, 1.3, .45), (1.55, 1.05, .75)), 1.0); k.mark('smoke', (0, y + 3.3, -.6)); k.smoke.insert(0, k.smoke.pop()); anker(k, 'zier', (0, y + 3.15, -.6), .8); anker(k, 'kessel', (-2.55, 0, -.9), .9); anker(k, 'leiste', (-.6, 2.1, 1.0), (.6, 2.1, 1.0))
# ---------- Königskral ----------
def koenigskral(k):
    """Ring aus Hütten um den runden Viehkraal, das Große Haus hinten, doppelter Zaun"""
    platz(k, (0, 0, 0), 4.6, 4.6, ERDE, n=20); pfahlring(k, 2.14, 38, .7, .62, rr=.075); huette(k, (0, 0, -1.2), .78, 1.15, netz_=10, kranz=T); gehoern(k, (0, 1.36, -1.2), .8)
    for i in range(6): a = PI * (.32 + .18 * i) if i < 3 else -PI * (.32 + .18 * (i - 3)); r = 1.6; (i % 3 != 2) and huette(k, (math.sin(a) * r, 0, math.cos(a) * r), .43, .56, a + PI, netz_=6, n=12, ringe=5)
    platz(k, (0, 0, .35), 1.7, 1.7, 0xb58a72, n=14); ring_(k, (0, 0, .35), .88, 15, .75, .4, PI); herde(k, ((-.3, .2, .6), (.3, .05, 2.6), (.1, .6, 1.5), (-.35, .68, -2.2)), .62)
    [stange13(k, (e * .62, 0, 1.95), 2.5) for e in (1, -1)]; [k.tube(ELF, [(e * .42, 0, 2.05), (e * .52, .45, 2.05), (e * .4, .86, 2.04), (e * .16, 1.1, 2.03)], [.09, .08, .06, .02], 6) for e in (1, -1)]; zierschilde(k, ((-1.05, 1.95, -.3), (1.05, 1.95, .3)), .8); [fackel(k, (e * .85, 0, 1.72), .7) for e in (1, -1)]; marula(k, (1.62, 0, -1.55), .8); lat(k, -.2, 2.1)
# ---------- Militär ----------
def kas0(k): platz(k, (0, 0, 0), 4.4, 4.3, ERDE, n=16); [huette(k, (x, 0, z), r, h, ry, netz_=8, n=14) for x, z, r, h, ry in ((-1.35, -.9, .66, .86, .5), (0, -1.35, .72, .95, 0), (1.35, -.9, .66, .86, -.5))]; ring_(k, (0, 0, 0), 2.05, 9, 4.2, .42, 0); [strohmann(k, (x, 0, .8), r) for x, r in ((-.75, .2), (.1, 0), (.95, -.2))]; zierschilde(k, ((-1.75, .55, .9), (1.8, .55, -.9)), .95); waffenstaender(k, (-1.2, 0, 1.55), .2); herdstelle(k, (.35, 0, 1.6), .2, c=STZ); [stange13(k, (e * 1.95, 0, 1.75), 1.9) for e in (1, -1)]; lat(k, -.3, 1.8, 1.); anker(k, 'schlot', (.7, 0, -2.0), 1.8, .13); anker(k, 'kessel', (-2.0, 0, -.1), .6)
def kas1(k):      # Ikhanda: Regimentslager mit Schildhaus auf Pfählen
    platz(k, (0, 0, 0), 4.4, 4.4, ERDE, n=16); pfahlring(k, 2.08, 26, 2.3, .66); dreh(k, [STZ[2], STZ[1]], [(1.02, 0), (.98, .22), (0, .22)], 16, p=(0, 0, -1.1)); grasdom(k, (0, .2, -1.1), .9, 1.3, 16, 6, 10); eingang(k, (0, .2, -.06), .5, .6, .3); gehoern(k, (0, .96, -.1), .7)
    for e in (1, -1): huette(k, (e * 1.45, 0, -.55), .56, .74, -e * .7, netz_=7, n=12, ringe=5); stange13(k, (e * 1.95, 0, 1.85), 2.05); lat(k, e * .6, 1.75, 1.05)
    with k.at((-1.45, 0, .8), .35): [k.rod(STOCK, (x, 0, z), (x, .62, z), .045, 5) for x in (-.45, .45) for z in (-.25, .25)]; k.box(STOCK2, (0, .58, 0), (1.1, .07, .68), b=0); strohdach(k, (0, 1.12, 0), .5, .45, .3, rows=3, band=(), n=12); [k.rod(STOCK, (x, .6, z), (x, 1.2, z), .035, 4) for x in (-.45, .45) for z in (-.25, .25)]; [zuschild(k, (-.3 + i * .3, .66, .32), .5, 0, (T, WEISS, T)[i], (WEISS, KN, WEISS)[i], i % 2, stock=False) for i in range(3)]
    [strohmann(k, (x, 0, .75), r) for x, r in ((-.2, .1), (.6, 0), (1.4, -.2))]; waffenstaender(k, (1.1, 0, 1.6), -.2); herdstelle(k, (-.2, 0, 1.6), .2, c=STZ); trommel_(k, (-.75, 0, 1.8), 1.2); anker(k, 'uhr', (0, 1.0, .0), .01); anker(k, 'schlot', (.95, 0, -2.0), 2.1, .14); anker(k, 'kessel', (2.0, 0, .5), .6); anker(k, 'zier', (0, 1.6, -1.1), .4)
def antilope(k, p, ry=0, s=1.):
    """Übungsziel aus Gras in Form einer Antilope"""
    with k.at(p, ry, s): rohr(k, G2, [(-.34, .52, 0, .08, .08), (-.1, .55, 0, .14, .14), (.2, .56, 0, .13, .13), (.36, .7, 0, .07, .07), (.45, .86, 0, .05, .05), (.56, .84, 0, .03, .03)], 7, 1, up=(0, 0, 1)); [k.rod(STOCK, (x, .5, z), (x * 1.1, 0, z * 1.3), .035, 4) for x in (-.24, .24) for z in (-.07, .07)]; [k.tube(0x3a2a22, [(.44, .9, e * .03), (.38, 1.08, e * .07), (.42, 1.24, e * .05)], .016, 4) for e in (1, -1)]; [dreh(k, c, [(r, 0), (0, .01 + .004 * i)], 10, 't' if c == T else 'v', p=(.02, .56, .135), r=(PI / 2, 0, 0)) for i, (c, r) in enumerate(((T, .12), (WEISS, .075), (KARM, .035)))]
def bahn(k): platz(k, (0, 0, 0), 4.4, 4.3, ERDE, n=16); [antilope(k, (x, 0, -1.05 + .1 * (i % 2)), 0, .95) for i, x in enumerate((.0, 1.0))]; scheibe(k, (1.8, 0, -1.0), -.1, 1.1); [reisig(k, (-.5 + i * .65, -1.75), (.15 + i * .65, -1.75), .9) for i in range(4)]; [reisig(k, a, b, .3) for a, b in (((-.4, 1.6), (.4, 1.6)), ((1.0, 1.6), (1.95, 1.6)))]
def wurfspeere_(k, p, ry=0):
    with k.at(p, ry): [k.rod(STOCK, (e * .4, 0, 0), (e * .4, .62, 0), .035, 4) for e in (1, -1)]; k.rod(STOCK, (-.46, .55, 0), (.46, .55, 0), .03, 4); [speer_(k, (-.34 + i * .17, 0, .22), (-.34 + i * .17, 1.05, -.1)) for i in range(5)]
def stand0(k): bahn(k); huette(k, (-1.38, 0, -1.0), .68, .9, .2, netz_=8); wurfspeere_(k, (-1.5, 0, .55)); wurfspeere_(k, (.1, 0, .75), .1); herd(k, -1.45, 1.45, .17); [stange13(k, p, 1.8) for p in ((2.05, 0, 1.1), (-2.02, 0, 1.9))]; zuschild(k, (-.75, .1, 1.5), .85, .2, rx=-.1); fell_gestell(k, (1.2, 0, 1.0), .2, .8, 1);
def stand1(k): bahn(k); dreh(k, [STZ[2], STZ[1]], [(.95, 0), (.9, .24), (0, .24)], 14, p=(-1.3, 0, -1.1)); kegelhaus(k, (-1.3, .22, -1.1), .68, .72, 1.05, fen=()); grasdach(k, (.85, 0, .75), 1.9, .7, .4, 1.0, 0, 3); wurfspeere_(k, (-1.5, 0, .5)); wurfspeere_(k, (.5, 0, .75)); zierschilde(k, ((-2.0, .9, .7), (-.6, 1.5, .1)), .85); herd(k, -1.45, 1.45, .17); [stange13(k, p, 2.0) for p in ((2.05, 0, 1.75), (-2.02, 0, 1.9))]; [lat(k, x, 1.9, 1.05) for x in (-.9, .9)]; anker(k, 'zier', (.85, 1.35, .75), .35); anker(k, 'schlot', (-.45, 0, -2.0), 2., .12); anker(k, 'kessel', (-2.0, 0, .1), .6)
def kraal(k, stufe):      # statt des Stalls: großer Rinderkraal mit Hirtenhütte und Melkplatz
    platz(k, (0, 0, 0), 4.4, 4.3, ERDE, n=16); platz(k, (.35, 0, .35), 3.1, 2.9, 0xb58a72, n=16); (pfahlring(k, 1.68, 34, .62, .62, p=(.35, .35), rr=.075) if stufe else ring_(k, (.35, 0, .35), 1.68, 20, .55, .48)); herde(k, ((-.35, .1, .6), (.55, -.35, 2.2), (1.15, .5, -1.2), (.15, .95, 1.9), (.85, 1.15, -2.6)) if stufe else ((-.3, .1, .6), (.75, -.1, 2.2), (.9, .95, -1.2), (.05, .95, 1.9)), .88)
    huette(k, (-1.45, 0, -1.3), .62, .84, .5, netz_=8, n=14); k.box(STOCK, (1.2, 0, -.55), (.9, .2, .26), (0, .35, 0), b=.02); herd(k, -1.75, .2, .16); biertopf(k, (-1.9, 0, -.35)); biertopf(k, (-1.65, 0, -.3), .8); marula(k, (1.55, 0, -1.6), .95)
    for e in (1, -1): stange13(k, (.35 + e * .5, 0, 2.05), 1.75 + .2 * stufe)
    if stufe: gehoern(k, (.35, 1.28, 2.05), 1.1); k.rod(STOCK, (-.2, 1.25, 2.05), (.9, 1.25, 2.05), .05, 5); grasdach(k, (.3, 0, -1.72), 1.5, .62, .36, .95, 0, 3); lat(k, -.55, 2.05, 1.0); lat(k, 1.3, 2.05, 1.0); anker(k, 'zier', (.3, 1.25, -1.72), .35); anker(k, 'schlot', (-.7, 0, -2.0), 1.9, .13); anker(k, 'kessel', (-2.0, 0, .9), .6)
def schmiede13(k):
    platz(k, (0, 0, 0), 2.85, 2.85, tint(ERDE, .88)); huette(k, (-.78, 0, -.75), .55, .74, .3, netz_=7, n=12, ringe=5); dreh(k, [LEHMZ, 0xc49a80, LEHMZ, 0x7a4630], [(.42, 0), (.44, .3), (.28, .78), (.17, 1.2)], 10, p=(.75, 0, -.8)); flach_oben(k, 0x1c1512, (.75, 1.19, -.8), .15); k.mark('smoke', (.75, 1.26, -.8)); k.box(0x1c1512, (.75, .08, -.4), (.3, .3, .08), b=0); flammen(k, (.75, .16, -.34), .1); grasdach(k, (.6, 0, .15), 1.1, .8, .34, 1.05, 0, 2); amboss(k, (.55, 0, .2), .2); wurfspeere_(k, (-.75, 0, .55)); [dreh(k, [KN, KN], [(.11, 0), (.13, .1), (0, .22)], 7, p=(1.1, 0, z)) for z in (.0, .28)]; zuschild(k, (1.2, .08, .95), .75, -.3, rx=-.1); biertopf(k, (.1, 0, 1.0)); [k.rock(0x8a4a34, (-.25 + i * .2, 0, 1.15), .13, 7) for i in range(3)]; stange13(k, (-1.25, 0, 1.15), 1.55); lat(k, .35, 1.3, .95); anker(k, 'zier', (.6, 1.35, .15), .3); anker(k, 'schlot', (.1, 0, -1.25), 1.6, .12); anker(k, 'kessel', (1.25, 0, -.2), .5)
# ---------- Markt, Heilhaus, Wissen ----------
def stand_(k, p, ry=0, blau=True, ware=0):
    """Marktstand: runder Grasschirm oder Tuch in Spielerfarbe"""
    with k.at(p, ry):
        k.box(STOCK, (0, 0, .12), (.95, .34, .4), b=.01); W = ((0xe6a52e, 0xd0342c), (0xe9d8b8, 0xc79a44), (T, WEISS), (0x7fae4a, 0xe07b2c))[ware % 4]; [knauf(k, 0x2d5fa8 if W[i % 2] == T else W[i % 2], (-.34 + i * .135, .42, .06 + .14 * (i % 2)), .075) for i in range(6)]; [k.rod(STOCK, (x, 0, z), (x, .98, z), .035, 4) for x in (-.46, .46) for z in (-.34, .36)]
        if blau: segel(k, (-.52, 1.02, -.4), (.52, 1.02, -.4), (.52, .86, .48), (-.52, .86, .48), .08, 4, T, WEISS)
        else: strohdach(k, (0, .92, 0), .42, .42, .2, rows=3, band=(), n=12)
def markt0(k): platz(k, (0, 0, 0), 4.4, 4.3, ERDE, n=16); marula(k, (0, 0, -.35), 1.45); [stand_(k, *a) for a in (((-1.45, 0, -1.25), .3, True, 0), ((1.45, 0, -1.25), -.3, False, 1), ((-1.6, 0, .55), 1.3, False, 3), ((1.6, 0, .55), -1.3, True, 2))]; [teppich(k, (x, 0, 1.35), .6, .5, r) for x, r in ((-.6, .2), (.45, -.2))]; [biertopf(k, (x, 0, z), s) for x, z, s in ((-.7, 1.3, .9), (-.45, 1.4, .8), (.4, 1.3, 1))]; [korb(k, (x, 0, z), .16, G2, w) for x, z, w in ((.6, 1.35, (0xe6a52e, 0xc79a44)), (-.1, .6, (0xd0342c, 0xe07b2c)))]; herd(k, .0, 1.9, .14); stange13(k, (-2.0, 0, 1.85), 1.8); rind(k, (1.55, 0, 1.55), -.9, *NGU[2], .75)
def markt1(k):      # Halle mit drei Grasspitzen über einer Gasse, Perlenhändler davor
    platz(k, (0, 0, 0), 4.4, 4.4, ERDE, n=16); [k.rod(STOCK, (x, 0, z), (x, 1.1, z), .06, 5) for x in (-1.85, -.65, .65, 1.85) for z in (-1.75, -.55)]; k.rod(STOCK, (-1.95, 1.08, -.55), (1.95, 1.08, -.55), .05, 5); [strohdach(k, (x, 1.02, -1.15), r, h, rows=5, band=b, n=14, c=(G1, G2, G3)) for x, r, h, b in ((-1.25, .92, 1.0, ()), (1.25, .92, 1.0, ()), (0, 1.02, 1.35, (2,)))]; [stand_(k, *a) for a in (((-1.55, 0, .75), 1.2, True, 0), ((1.55, 0, .75), -1.2, True, 3))]; [k.box(STOCK, (x, 0, -1.0), (.8, .36, .45), b=.01) for x in (-1.25, 0, 1.25)]; [[knauf(k, c[i % 2], (x - .28 + i * .14, .43, -.95 + .1 * (i % 2)), .075) for i in range(5)] for x, c in ((-1.25, (0xe6a52e, 0xd0342c)), (0, (WEISS, KARM)), (1.25, (0x7fae4a, 0xe07b2c)))]; vorratskorb(k, (-.35, 0, .55), .24, .36, 0); vorratskorb(k, (.25, 0, .7), .2, .3, 0); herd(k, 0, 1.55, .17); rind(k, (.95, 0, 1.75), -2.2, *NGU[0], .72); [stange13(k, (e * 2.0, 0, 1.9), 1.9) for e in (1, -1)]; [lat(k, x, 1.2, 1.05) for x in (-.7, .7)]; anker(k, 'zier', (0, 2.35, -1.15), .4); anker(k, 'schlot', (.65, 0, -2.1), 2.2, .13)
def tempel0(k): platz(k, (0, 0, 0), 4.4, 4.4, ERDE, n=16); kegelhaus(k, (-.85, 0, -.9), .85, .8, 1.3, c=0xf3ecdc, lagen=6); [beet(k, (x, 0, z), 1.0, .42, r, STOCK, art='kraeuter') for x, z, r in ((1.35, -1.4, 0), (1.35, -.75, 0), (1.35, -.1, 0))]; herdstelle(k, (.35, 0, .85), .22, c=STZ); [biertopf(k, (math.sin(a) * .6 + .35, 0, .85 + math.cos(a) * .55), .8) for a in (-.9, 0, .9)]; trockengestell(k, (-1.55, 0, .6), .9, .3); [k.beam(0x6f9a3c, (-1.85 + i * .16, .5, .62), (-1.85 + i * .16, .28, .68), .06, .04, 0) for i in range(5)]; gehoern(k, (-.85, 1.0, .05), .6); [stange13(k, (e * 1.95, 0, 1.85), 1.75) for e in (1, -1)]; teppich(k, (-.6, 0, 1.6), .7, .6)
def tempel1(k):      # Haus der Heiler: großes weißes Rundhaus mit gestuftem Dach, zwei Kräuterhütten
    platz(k, (0, 0, 0), 4.4, 4.4, ERDE, n=16); dreh(k, [STZ[2], STZ[1], STZ[0]], [(1.5, 0), (1.44, .26), (0, .26)], 18, p=(0, 0, -.7)); kegelhaus(k, (0, .25, -.7), 1.08, .95, .95, c=0xf3ecdc, lagen=5, n=18, tw=.54, fen=(-.8, .8)); dreh(k, [0xf3ecdc, T], [(.5, 1.75), (.48, 2.05)], 12, p=(0, 0, -.7)); strohdach(k, (0, 1.95, -.7), .8, .85, rows=4, band=(1,), n=14, c=(G1, G2, G3)); treppe(k, (0, 0, .72), .8, 2, c=STZ[1], tief=.16, h=.13); gehoern(k, (0, 1.22, .55), .75)
    for e in (1, -1): huette(k, (e * 1.62, 0, .15), .42, .55, -e * .5, netz_=6, n=12, ringe=5); beet(k, (e * 1.45, 0, 1.65), .95, .42, 0, STOCK, art='kraeuter'); stange13(k, (e * .75, 0, 1.8), 1.9); lat(k, e * .4, 2.0, 1.0)
    herdstelle(k, (0, 0, 1.45), .2, c=STZ); [biertopf(k, (x, 0, 1.25), .8) for x in (-.45, .45)]; anker(k, 'zier', (0, 2.75, -.7), .4); anker(k, 'schlot', (1.35, 0, -1.9), 2.3, .13); anker(k, 'kessel', (-2.0, 0, -.9), .6)
def wissen13(k):      # Ratsbaum der Alten: Schirmakazie, Sitzkreis, Erzählhütte
    platz(k, (0, 0, 0), 2.85, 2.85, ERDE); marula(k, (.35, 0, -.35), 1.35); huette(k, (-.85, 0, -.8), .5, .66, .4, netz_=6, n=12, ringe=5); [k.cyl(STOCK, (.35 + math.sin(a) * .75, 0, .25 + math.cos(a) * .6), .12, .17, 7, .9) for a in (-1.6, -.8, 0, .8, 1.6)]; herdstelle(k, (.35, 0, .3), .15, False, True, STZ); trommel_(k, (-.5, 0, .55), 1.1); fell_gestell(k, (-.95, 0, .55), .5, .85, 0); zuschild(k, (1.15, .08, -.9), .8, -.5, rx=-.1); stange13(k, (-1.2, 0, 1.2), 1.5); lat(k, .95, 1.25, .9); anker(k, 'zier', (-.85, .92, -.8), .3); anker(k, 'schlot', (.0, 0, -1.25), 1.6, .1)
# ---------- Wirtschaft ----------
def lager13(k): lagerhof(k, lambda k: (vorratskorb(k, (-1.45, 0, -.6), .42, .72, .5), vorratskorb(k, (-.45, 0, -.65), .5, .85, .5), vorratskorb(k, (.5, 0, -.6), .4, .66, .5), leiter(k, (-.45, 0, .2), (-.45, .6, -.15), .26, 3, STOCK), stange13(k, (-1.95, 0, -.05), 1.5)), ERDE, 1, 'korb', lambda k: huhn(k, (-.2, 0, .8), 1.))
def holz13(k): holzhof(k, lambda k: (grasdach(k, (-1.0, 0, -.65), 1.7, .95, .5, 1.05, 0, 3), [pfahl(k, (-1.7 + i * .17, 0, -.95), .9, .06, STOCK, .15, 5) for i in range(6)], k.box(STOCK, (-.75, 0, -.55), (.7, .3, .5), b=.01)), ERDE, 0); marula(k, (1.8, 0, .95), .75); zuschild(k, (-.15, .08, -.2), .7, .2, rx=-.1)
def stein13(k): steinhof(k, (0xa4684a, 0x8a5440, 0xb97c5a), 0, lambda k, x, z: strohdach(k, (x, 1.35, z), .55, .5, rows=3, band=(), n=12, c=(G1, G2, G3)), STOCK, z_perle, tint(ERDE, 1.04)); zuschild(k, (-1.75, .08, .55), .7, .3, rx=-.1)
def werk13(k): werkhof(k, lambda k: grasdach(k, (-.7, 0, -1.15), 2.5, 1.5, .8, 1.3, 0, 4), lambda k: katapult(k, (-.65, 0, .35), .15, .95), ERDE, 1, STOCK); zierschilde(k, ((-2.0, -.1, .9), (.75, -1.75, 0)), .9); herd(k, .35, 1.35, .16); fell_gestell(k, (1.9, 0, -.55), -.9, .8, 3)
def hafen13(k):
    def sp(k): huette(k, (-1.15, 0, -2.05), .78, 1.05, 0, netz_=9); eingang(k, (-1.15, 0, -2.97), .5, .56, .22, PI); grasdach(k, (.85, 0, -2.1), 1.7, 1.1, .55, 1.05, 0, 3); [einbaum(k, (.85, .0 + i * .26, -2.25 + i * .22), PI / 2 * 0, 1.5) for i in range(2)]; fell_gestell(k, (1.9, 0, -1.55), -PI / 2, .7, 4); [zuschild(k, (.2 + i * .6, .1, -2.78), .75, PI, (T, WEISS, T)[i], (WEISS, KN, WEISS)[i], i % 2, rx=-.08) for i in range(3)]
    hafenhof(k, sp, ERDE, (STZ[0], (STZ[1], STZ[2], STZ[1])), 1, STOCK); einbaum(k, (0, .02, 1.5), PI / 2, 1.7); herdstelle(k, (-.15, 0, -1.25), .15, c=STZ)
def einbaum(k, p, ry=0, l=1.4):
    with k.at(p, ry): rohr(k, 0x7a4f2c, [(-l / 2, .22, 0, .02, .03), (-l * .36, .11, 0, .09, .11), (0, .09, 0, .1, .15), (l * .36, .11, 0, .09, .11), (l / 2, .22, 0, .02, .03)], 8, 1, up=(0, 1, 0)); flach_oben_r(k, 0x3a2618, .188, l * .66, .17); [k.box(0xa9784a, (x, .17, 0), (.08, .03, .24), b=0) for x in (-l * .18, l * .18)]
def ausguck(k, p, h=1.6, r=.55, dh=.75, steh=.5):
    """Wachturm aus schrägen Stämmen mit Flechtkorb und Kegeldach. Gibt die Spitze zurück"""
    with k.at(p): [k.rod(STOCK, (a * (r + .22), 0, b * (r + .22)), (a * r * .62, h, b * r * .62), .07, 6) for a in (1, -1) for b in (1, -1)]; [k.rod(STOCK2, (a * (r + .1), h * .32, r + .12 - .0), (-a * r * .75, h * .8, r * .78), .035, 4) for a in (1, -1)]; dreh(k, [STOCK2, 0xb08a52, 0x9a7542, 0xc29c62, STOCK], [(r, h - .06), (r * 1.06, h), (r * 1.1, h + .14), (r * 1.1, h + .28), (r * 1.12, h + .4), (r * .98, h + .4)], 12); flach_oben(k, 0xa9784a, (0, h + .04, 0), r * 1.02, 12); [k.rod(STOCK, (math.sin(a) * r * .9, h, math.cos(a) * r * .9), (math.sin(a) * r * .85, h + steh + .42, math.cos(a) * r * .85), .035, 4) for a in [(i + .5) / 5 * TAU for i in range(5)]]; strohdach(k, (0, h + steh + .36, 0), r * 1.5, dh, rows=4, band=(), n=14, c=(G1, G2, G3))
    return p[1] + h + steh + .36 + dh
def turm0(k): platz(k, (0, 0, 0), 2.85, 2.85, ERDE); ausguck(k, (0, 0, -.2), 1.6, .58, .8); leiter(k, (0, 0, .95), (0, 1.7, .4), .3, None, STOCK); [zuschild(k, (math.sin(a) * .66, 1.56, -.2 + math.cos(a) * .66), .5, a, T, WEISS, 0, stock=False) for a in (-.75, .75, 2.2, 4.1)]; herd(k, -.95, .85, .16); stange13(k, (1.15, 0, .9), 1.5); wurfspeere_(k, (.95, 0, -.95), -.6); lat(k, .4, 1.3, .9); anker(k, 'zier', (0, 3.2, -.2), .3); anker(k, 'schlot', (-.85, 0, -1.2), 2.2, .1)
def turm1(k):
    platz(k, (0, 0, 0), 2.85, 2.85, ERDE); wand_rund(k, (0, 0, -.2), .86, 1.45, .74); ausguck(k, (0, 1.42, -.2), .55, .62, .95); tuer13(k, (0, .0, .66), .44, .72); [zuschild(k, (math.sin(a) * .74, 1.93, -.2 + math.cos(a) * .74), .5, a, T, WEISS, 0, stock=False) for a in (-.75, .0, .75, 2.2, 4.1)]; gehoern(k, (0, 1.0, .62), .6); herd(k, -1.0, 1.0, .16); stange13(k, (1.15, 0, .95), 1.7); leiter(k, (.95, 0, .3), (.62, 1.5, .1), .26, None, STOCK); lat(k, .35, 1.32, .9); anker(k, 'zier', (0, 3.6, -.2), .3); anker(k, 'schlot', (-.95, 0, -1.2), 2.5, .1); anker(k, 'kessel', (1.2, 0, -.8), .5)
def wand_rund(k, p, r, h, r2=None, C=STZ, n=14, steine=26):
    """Runder Turmfuß aus Bruchstein"""
    r2 = r2 or r
    with k.at(p):
        dreh(k, [tint(C[0], .9), C[0], tint(C[0], 1.05), C[1]], [(r, 0), (r + (r2 - r) * .5, h * .5), (r2, h - .08), (r2 + .05, h - .06), (r2 + .05, h), (0, h)], n)
        for i in range(steine): f = k.R(.06, .84); a = (i * 2.4) % TAU; q = (r + (r2 - r) * f) * math.cos(PI / n) + .004; rel(k, k.pick(C), (math.sin(a) * q, h * f, math.cos(a) * q), k.R(.2, .34), k.R(.13, .2), .05, a)
def burg13(k):      # Bergfeste: Erdwall mit Palisade, vier Ausgucke, Großes Haus
    platz(k, (0, 0, 0), 6, 6, ERDE, n=20); Q = 2.3
    for x0, z0, ry in ((0, -Q, PI), (-Q, 0, -PI / 2), (Q, 0, PI / 2)):
        with k.at((x0, 0, z0), ry): faces(k, [(x, y, z) for x in (-1.9, 1.9) for y, z in ((0, .5), (.42, .18), (.42, -.18), (0, -.5))], [(0, 4, 5, 1)[::1], (1, 5, 6, 2), (2, 6, 7, 3)], [rgb(LEHMZ), rgb(0xc49a80), rgb(LEHMZ)]); [pfahl(k, (-1.72 + i * .182, .3, 0), .75 * k.R(.94, 1.08), .088, k.pick((0x8a5f38, 0x7a5230, 0x9a6e42)), .2, 5) for i in range(20)]; [zuschild(k, (x, .42, .17), .72, 0, (T, WEISS, T)[i], (WEISS, KN, WEISS)[i], i % 2, stock=False, rx=-.1) for i, x in enumerate((-.95, 0, .95))]; k.box(SEIL_, (0, .86, .1), (3.6, .05, .02), b=0)
    for x, z in ((Q, Q), (-Q, Q), (Q, -Q), (-Q, -Q)): wand_rund(k, (x, 0, z), .55, 1.25, .5, n=10, steine=12); ausguck(k, (x, 1.22, z), .62, .44, .85, .46)
    for e in (1, -1): [pfahl(k, (e * (.75 + i * .18), 0, Q), 1.05, .09, k.pick((0x8a5f38, 0x7a5230, 0x9a6e42)), .2, 5) for i in range(5)]; k.tube(ELF, [(e * .55, 0, Q + .2), (e * .74, .6, Q + .2), (e * .6, 1.2, Q + .18), (e * .18, 1.6, Q + .15)], [.13, .11, .085, .03], 7); fackel(k, (e * .9, 0, 2.75), .8); lat(k, e * .55, 2.9, .9); zuschild(k, (e * 1.25, .1, Q + .2), .95, 0, T, WEISS, 0, rx=-.06)
    dreh(k, [STZ[2], STZ[1]], [(1.42, 0), (1.36, .42), (0, .42)], 18, p=(0, 0, -.45)); grasdom(k, (0, .4, -.45), 1.18, 1.9, 18, 6, 12, krone=False, kranz=T); grasdom(k, (0, 1.85, -.45), .76, 1.25, 14, 5, 8, (G3, G1, G2)); gehoern(k, (0, 3.33, -.45), 1.35); eingang(k, (0, .4, .86), .6, .72, .36); treppe(k, (0, 0, .95), .8, 4, c=STZ[1], tief=.14, h=.1); [stange13(k, (e * .85, 0, 1.45), 2.6) for e in (1, -1)]; herdstelle(k, (-1.35, 0, 1.2), .18, c=STZ); strohmann(k, (1.35, 0, 1.1), -.2); anker(k, 'zier', (0, 2.6, -.45), .5); anker(k, 'schlot', (1.35, 0, -1.55), 2.8, .16); anker(k, 'kessel', (1.5, 0, .2), .8)
def mauer13(k):
    k.ao, k.aos = .6, .35
    for z in (1, -1): faces(k, [(x, y, z * q) for x in (0, .75) for y, q in ((0, .25), (.26, .14))], [(0, 2, 3, 1) if z > 0 else (1, 3, 2, 0)], [rgb(LEHMZ)])
    for i in range(4): hh = (.86, .76)[i % 2]; dreh(k, [(0x8a5f38, 0x7a5230, 0x9a6e42, 0x84583a)[i], 0xd9b27c], [(.095, .1), (.09, hh), (0, hh + .18)], 5, p=(.094 + i * .1875, 0, 0))
    for e in (1, -1): k.box(SEIL_, (.375, .6, e * .095), (.75, .05, .03), b=0); zuschild(k, (.375, .24, e * .125), .52, 0 if e > 0 else PI, T, WEISS, 0, stock=False)
def pfosten13(k): k.ao, k.aos = .6, .35; wand_rund(k, (0, 0, 0), .27, .62, .24, n=9, steine=7); [k.rod(STOCK, (a * .14, .6, b * .14), (a * .14, .95, b * .14), .035, 4) for a in (1, -1) for b in (1, -1)]; strohdach(k, (0, .88, 0), .33, .42, rows=3, band=(1,), n=10, c=(G1, G2, G3))
def torturm13(k, x):
    with k.at((x, 0, 0)): wand_rund(k, (0, 0, 0), .5, 1.0, .46, n=12, steine=14); ausguck(k, (0, .98, 0), .5, .42, .75, .46); [(zuschild(k, (0, .16, q * .52), .8, 0 if q > 0 else PI, T, WEISS, 0, rx=-.05), zuschild(k, (0, 1.42, q * .5), .5, 0 if q > 0 else PI, T, WEISS, 0, stock=False)) for q in (1, -1)]
def tor13(k):
    for e in (0, PI):
        with k.at((0, 0, 0), e):
            with k.at((1.5, 0, 0)): mauer13(k)
    k.ao, k.aos = .9, .74; [torturm13(k, e * 1.25) for e in (1, -1)]
    for q in (1, -1): [k.tube(ELF, [(e * .78, .0, q * .5), (e * .84, .7, q * .5), (e * .7, 1.35, q * .48), (e * .3, 1.78, q * .46)], [.13, .11, .085, .03], 7) for e in (1, -1)]
    k.rod(STOCK, (-1.0, 1.62, 0), (1.0, 1.62, 0), .09, 6); [k.rod(STOCK, (e * .74, 0, 0), (e * .74, 1.66, 0), .09, 6) for e in (1, -1)]; [banner(k, (0, 1.58, q * .1), .7, .42, 0 if q > 0 else PI, False, WEISS, z_perle, False) for q in (1, -1)]; gehoern(k, (0, 1.68, 0), 1.2)
    with k.part('door', (0, 0, 0)): [pfahl(k, (-.6 + i * .2, 0, 0), .98 - .06 * (i % 2), .085, (0x8a5f38, 0x9a6e42)[i % 2], .16, 5) for i in range(7)]; [k.box(SEIL_, (0, y, q * .09), (1.4, .07, .03), b=0) for y in (.3, .75) for q in (1, -1)]
ALL = volk(13, S, koenigskral, fhome_0=h00, fhome_0_b=h00b, fhome_0_c=h00c, fhome_1=h10, fhome_1_b=h10b, fhome_1_c=h10c, fhome_2=h20, fhome_2_b=h20b, fhome_2_c=h20c, hall_0=hall0, hall_1=hall1, hall_2=hall2, arms_0=schmiede13, barracks_0=kas0, barracks_1=kas1, range_0=stand0, range_1=stand1, stable_0=lambda k: kraal(k, 0), stable_1=lambda k: kraal(k, 1), market_0=markt0, market_1=markt1, temple_0=tempel0, temple_1=tempel1, know_0=wissen13, harbor_0=hafen13, store_0=lager13, wood_0=holz13, stone_0=stein13, siege_0=werk13, castle_0=burg13, tower_0=turm0, tower_1=turm1, walls_a=mauer13, walls_c=pfosten13, gates=tor13)
if __name__ == '__main__': bauen(13, ALL)
