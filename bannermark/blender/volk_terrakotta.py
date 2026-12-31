# Trachten für Volk 49 Terrakotta-Heer aus dem Baukasten tracht.py, dazu die eigene Einheit Hellebardier (u_f49) und die Truppen der späten Zeit (guard, rep, cuir).
# Jede Figur ist ganz aus EINEM Tonton gebrannt (gebrannt(): Ziegelrot, Ocker, Graubraun, Schwarzgrau): Gesicht, Hände, Haar, Bart, Panzer, Gewand, Fußplatten und Pferd. Augen nur dunkel eingeritzt, helle
# Risse und Bruchstellen, Reste von Grünspan und Purpur. Die Spielerfarbe ist die noch frische Bemalung: Panzerplatten, Schulterstücke, Schärpe, Halstuch, Schild, Decke, Banner. Haarknoten seitlich, Offiziersmütze, Generalshaube.
from volk_imm import *
from contextlib import contextmanager
from kit import rgb, tint, mix
from schlank import rohr, kiste
from late import GUNM, BRASS
from neuvolk import spaete, sparsam
TON, TON2, TON3, TON4, RISS, HAAR = 0xbd7650, 0x9d5c40, 0xd09a72, 0x7f4934, 0x54301f, 0x4b352c
ZIEGEL, OCKER, GRAUB, SCHWG = 0xb0663f, 0xc99b55, 0x9c8a78, 0x625e5e      # die vier Brände
BRUCH, RITZ, GOLDT = 0xe8b48f, 0x2a1f19, 0xd9b04a                                        # frische Bruchstelle, eingeritzte Linie
GRT, GRT2 = 0xa08d7c, 0x837264                                          # grau gebrannter Ton
GSP, PUR, KNO, ROTF, SCHW = 0x6f9c8a, 0x7d5877, 0xeadfc8, 0xa8442f, 0x33292a        # Farbreste
BRZ, BRZ2, HOL, HOL2 = 0xb48a48, 0x7c8f70, 0x6b4630, 0x4c3324
H49 = TON
STRAP = strap
_h = lambda c: .3 * c[0] + .6 * c[1] + .1 * c[2]
def _gleich(a, b): return all(abs(x / max(max(a), 1e-6) - y / max(b)) < .02 for x, y in zip(a, b))
def tonwert(c, ton):
    """Farbe c im Tonton der Figur: nur die Helligkeit bleibt, eng zusammengezogen (Relief statt Farbe)"""
    if c in (GSP, PUR, BRZ, BRZ2, HOL, HOL2, RITZ, GOLDT): return c             # Farbreste, Bronze, Schäfte
    if isinstance(c, tuple):
        for q in (BRZ, BRZ2, HOL, HOL2):
            if _gleich(c, rgb(q)): return c                             # aufgehellte Bronze, Schäfte und Bögen
    if c in (GUNM, BRASS, 0x6a4020): return {GUNM: BRZ2, BRASS: BRZ}.get(c, HOL)      # Repetiergewehr
    q = rgb(c)
    if q[2] >= q[0] * .98 and _h(q) > .12 and c not in (0x6f9c8a,): return BRZ      # Stahl gibt es hier nicht, nur Bronze
    if c in (STL, IRN) or isinstance(c, tuple) and (_gleich(c, rgb(STL)) or _gleich(c, rgb(IRN))): return BRZ
    if c == RISS: return mix(ton, 0xfff2dc, .62)
    if c == BRUCH: return mix(ton, 0xffe6c8, .36)
    if c == 0xf2ece0: return tint(ton, .8)                              # Augapfel des Nahmodells: glatter Ton
    if c == 0x22160f: return tint(ton, .16)                             # Pupille: dunkle Vertiefung
    return tint(ton, .8 if c == HAAR else min(1.22, max(.66, (_h(rgb(c)) / _h(rgb(TON))) ** .4)))
@contextmanager
def gebrannt(k, ton):
    """Alles, was hier entsteht, ist aus dem Ton dieser Farbe; Spielerfarbe und Leuchten bleiben"""
    alt = k.add; k.add = lambda V, F, c, m='v', *a, **kw: alt(V, F, tonwert(c, ton) if m == 'v' else c, m, *a, **kw)
    try: yield
    finally:
        if getattr(alt, '__func__', None): del k.add
        else: k.add = alt
def ton_(f, ton):
    def g(k):
        with gebrannt(k, ton): f(k)
    return g
def strap(k, s, c, w=.03, *a, **kw): STRAP(k, s, c, w, *a, **{'m': mt(c), **kw})       # Riemen auch in Spielerfarbe
# ---------- Ton: Risse und Farbreste ----------
def riss(k, P, rx=.112, rz=.087, b=.0095, c=RISS, y0=None):
    """Feiner Riss auf dem runden Leib: P = [(Winkel, Höhe), …], Winkel 0 vorn"""
    q = lambda a, y: (math.sin(a) * rx, y, math.cos(a) * rz)
    for (a0, y0_), (a1, y1) in zip(P, P[1:]): fq(k, [q(a0 - b / rx, y0_), q(a0 + b / rx, y0_), q(a1 + b * .5 / rx, y1), q(a1 - b * .5 / rx, y1)], (math.sin((a0 + a1) / 2), 0, math.cos((a0 + a1) / 2)), c, jit=0)
def rest(k, a, y, c=GSP, r=.022, rx=.112, rz=.087, n=5, ph=.3):
    """Abgeplatzter Farbrest: unregelmäßiger Fleck auf dem Leib"""
    P = [(a + math.sin(ph + i / n * TAU) * r * (1, .6, 1.1, .75, .95)[i % 5] / rx, y + math.cos(ph + i / n * TAU) * r * (1, .8, .7, 1.1, .8)[i % 5]) for i in range(n)]; fq(k, [(math.sin(u) * rx, v, math.cos(u) * rz) for u, v in P], (math.sin(a), 0, math.cos(a)), c, mt(c), jit=.03)
# ---------- Kopf ----------
def kopf49(k, bart_=True, haar=True, sprung=1):
    """Tongesicht mit Schnurrbart, Riss über Schläfe und Wange"""
    head(k, TON, HAAR, hairs=haar); bart_ and k.box(HAAR, (0, .487, .079), (.056, .013, .014), b=0)
    P = [(.05, .572, .068), (.064, .54, .056), (.055, .508, .064), (.066, .478, .042)]; [fq(k, [(x0 * sprung - .004, y0, z0 + .004), (x0 * sprung + .004, y0, z0 + .004), (x1 * sprung + .002, y1, z1 + .004), (x1 * sprung - .002, y1, z1 + .004)], (sprung, 0, 1), RISS, jit=0) for (x0, y0, z0), (x1, y1, z1) in zip(P, P[1:])]
def knoten(k, band=T, zipfel=True, p=(.046, .628, -.022), r=.044):
    """Haarknoten rechts oben mit Band und zwei Zipfeln"""
    x, y, z = p; k.ball(HAAR, (x, y + .034, z), (r, r * 1.12, r), 0); lat(k, [(r * .9, y - .016), (r * .8, y + .012)], band, 6, (x, 0, z), cap=False, m=mt(band))
    zipfel and [two(k, [(x + .02, y + .004, z - .022), (x + .034, y - .008, z - .02), (x + .05 + a, y - .085 - a, z - .07 - a), (x + .024 + a, y - .092 - a, z - .075 - a)], [(0, 1, 2, 3)], band, mt(band)) for a in (0, .028)]
def dutt49(k, band=T, stirn=True, bart_=True): kopf49(k, bart_); stirn and lat(k, [(.0975, .556), (.0965, .578)], band, 8, (0, 0, -.004), PI / 8, s=(.95, 1, .93), cap=False, m=mt(band)); knoten(k, band)
def kinnband(k, c=T, y=.578):
    """Band vor den Ohren bis unters Kinn"""
    [two(k, [(s * .0885, y, .016), (s * .0885, y, -.004), (s * .083, .5, .014), (s * .08, .5, .034), (s * .047, .442, .016), (s * .042, .44, .036)], [(0, 1, 2, 3), (3, 2, 4, 5)], c, mt(c)) for s in (1, -1)]
def muetze49(k, c=TON2, band=T, doppelt=False, kinn=True):
    """Flache Offiziersmütze (Changguan): langes Brett schräg nach vorn über dem Haar, hinten gebogen, Kinnbänder; doppelt = zwei Bretter mit Kehle"""
    kopf49(k)
    for x, w in (((.027, .046), (-.027, .046)) if doppelt else ((0, .082),)): k.box(c, (x, .612, .004), (w, .02, .15), (.2, 0, 0), b=0, m=mt(c)); k.box(c, (x, .586, -.078), (w, .05, .022), (-.35, 0, 0), b=0, m=mt(c))
    kinn and kinnband(k, band, .57); lat(k, [(.0975, .562), (.0955, .582)], band, 8, (0, 0, -.004), PI / 8, s=(.95, 1, .93), cap=False, m=mt(band))
def kappe49(k, c=SCHW, band=T):
    """Flache Lederkappe der Reiter und Wagenlenker mit Kinnriemen"""
    kopf49(k); lat(k, [(.088, .585), (.074, .618), (.066, .636)], [c, tint(c, 1.25)], 8, (0, 0, -.006), cap=tint(c, 1.15)); kinnband(k, band, .59)
def krone49(k, c=SCHW, band=T, gross=1.):
    """Fasanenhaube der Generale: Platte nach hinten, zwei aufgebogene Schwingen, Schleife unter dem Kinn"""
    kopf49(k); g = gross; k.box(c, (0, .598, -.012), (.12, .026, .12), (-.12, 0, 0), b=0); [k.beam(c, (s * .034, .612, -.05), (s * .05, .665 * g, -.115), .05, .02, 0) for s in (1, -1)]; [two(k, [(s * .012, .635, -.07), (s * .075, .63, -.075), (s * .11 * g, .735 * g, -.15), (s * .055, .725 * g, -.145), (s * .02, .68, -.11)], [(0, 1, 2, 3, 4)], band, mt(band)) for s in (1, -1)]
    kinnband(k, band, .59); [two(k, [(0, .447, .066), (s * .05, .465, .07), (s * .046, .425, .075)], [(0, 1, 2)], band, mt(band)) for s in (1, -1)]
def helm49(k, c=TON2, c2=GRT, band=T, busch_=None, tuch_=None):
    """Plattenhelm aus Stein- und Tonschuppen: vier Ringe, Nackenschutz aus Platten, Knauf"""
    kopf49(k, True, False); glocke(k, [(.106, .545), (.108, .575), (.098, .61), (.066, .645), (.02, .66)], [band, c, c2, c], 8, cap=c, m=None); nackentuch(k, tuch_ or c, .556, .13, .104, .138, .02, 6, .85)
    if busch_: k.cone(BRZ, (0, .655, -.004), .022, .04, 5); busch(k, (0, .69, -.004), .1, .034, busch_)
    else: k.ball(c2, (0, .668, -.004), .02, 0)
def zopf49(k, c=T, bart_=False):
    """Flach hochgesteckter Zopf am Hinterkopf mit Band, wie bei den einfachen Fußsoldaten"""
    kopf49(k, bart_); lat(k, [(.0975, .553), (.0965, .58)], c, 8, (0, 0, -.004), PI / 8, s=(.95, 1, .93), cap=False, m=mt(c)); k.box(HAAR, (0, .51, -.1), (.058, .125, .024), (.3, 0, 0), b=0); k.box(c, (0, .575, -.1), (.066, .022, .03), (.3, 0, 0), b=0, m=mt(c))
# ---------- Rumpf ----------
def schaerpe(k, c=T, w=1., lang=False):
    """Breite Schärpe um die Mitte, zwei Enden vorn"""
    rohr(k, c, (0, .196, 0), .119 * w, .064, 8, .95, sq=.82, m=mt(c), oben=True); y = .085 if lang else .125
    two(k, [(.008, .225, .101 * w), (.05, .22, .097 * w), (.075, y, .118 * w + .012 * lang), (.022, y - .012, .124 * w + .014 * lang)], [(0, 1, 2, 3)], c, mt(c))
def scharte(k, w=1., lang=False):
    """Abgeplatzte Ecken am Rocksaum: helle Bruchstellen vorn links und hinten"""
    y, r = (.062, .151) if lang else (.127, .127)
    for a, b, h in ((-.62, .2, .045), (2.7, .17, .04)): q = lambda u, v: (math.sin(a + u) * (r + .003 - v * .22) * w, y + v, math.cos(a + u) * (r + .003 - v * .22) * w * .82); fq(k, [q(-b, -.012), q(b, -.012), q(b * .7, h * .7), q(-b * .1, h), q(-b * .8, h * .5)], (math.sin(a), .2, math.cos(a)), BRUCH, jit=0)
def abplatz(k, w=1.):
    """Stellen, an denen die Bemalung der Platten bis auf den Ton ab ist"""
    rest(k, -.62, .33, BRUCH, .021, .1165 * w, .0915 * w); rest(k, 2.35, .295, BRUCH, .024, .1165 * w, .0915 * w, ph=1.); rest(k, .55, .275, BRUCH, .016, .1165 * w, .0915 * w, ph=2.)
def mantel(k, c=TON, rock=None, gurt=T, w=1., lang=False, saum=TON3, sprung=True, tuch_=T):
    """Übereinandergeschlagener Kriegsmantel mit breitem Kragenband, Gürtelhaken aus Bronze"""
    rock = rock or c; torso(k, c, mt(c), rock, mt(rock), SCHW, w, lang); gurt and schaerpe(k, gurt, w, lang); tuch_ and schal(k, tuch_, .113 * w, .39)
    saum and (two(k, [(-.052, .438, .058 * w), (-.024, .44, .066 * w), (.058, .262, .084 * w), (.028, .25, .09 * w)], [(0, 1, 2, 3)], saum, mt(saum)), two(k, [(.052, .438, .058 * w), (.024, .44, .066 * w), (-.004, .372, .083 * w), (.02, .345, .086 * w)], [(0, 1, 2, 3)], saum, mt(saum)))
    k.box(BRZ, (0, .222, .099 * w), (.034, .026, .01), b=0); y = .06 if lang else .125; r = .152 if lang else .136
    lat(k, [(r * w, y - .008), (r * w * .975, y + .014)], saum if rock is T else T, 8, s=(1, 1, .82), cap=False) if saum else None; sprung and riss(k, [(2.4, .4), (2.62, .35), (2.5, .31), (2.75, .27)], .108 * w, .084 * w)
def nieten(k, w=1., c=KNO, reihen=3, hinten=True):
    """Helle Nieten und Schnüre auf den Panzerplatten"""
    for j in range(reihen):
        for i in range(3): x = (-.048 + .048 * i) * w; z = math.sqrt(max(0, 1 - (x / .108 / w) ** 2)) * .0855 * w; y = .264 + j * .05; [k.add([(x - .0065, y, e * z), (x + .0065, y, e * z), (x + .0065, y + .022, e * z), (x - .0065, y + .022, e * z)], [(0, 1, 2, 3)[::e]], c, mt(c), jit=0) for e in ((1, -1) if hinten else (1,))]
def panzer49(k, c=T, c2=None, w=1.05, rock=TON, niet=KNO, latz=T, schult=T, hals=TON3, reihen=3):
    """Plattenpanzer aus Ton: Ringe aus Platten mit Nieten, runder Schurz vorn, breite Schulterstücke in zwei Lagen"""
    c2 = c if c2 is None else c2; torso(k, rock, mt(rock), rock, mt(rock), SCHW, w * .98, False); ringe(k, c, c2, 3, w); niet and nieten(k, w, niet, reihen); scharte(k, w); (c is T or c2 is T) and abplatz(k, w)
    if latz: two(k, [(-.07 * w, .245, .096 * w), (-.075 * w, .16, .125 * w), (0, .098, .137 * w), (.075 * w, .16, .125 * w), (.07 * w, .245, .096 * w)], [(0, 1, 2, 3, 4)], latz, mt(latz)); niet and [k.add([(x - .006, y, z), (x + .006, y, z), (x + .006, y + .02, z - .004), (x - .006, y + .02, z - .004)], [(0, 1, 2, 3)], niet, mt(niet), jit=0) for x, y, z in ((-.036, .175, .129 * w), (.036, .175, .129 * w), (0, .135, .137 * w))]
    schult and platten(k, schult); hals and schal(k, hals, .098, .392); riss(k, [(-.2, .385), (-.02, .35), (-.2, .31), (.02, .262)], .1165 * w, .092 * w); riss(k, [(2.7, .39), (2.9, .345), (2.75, .3), (3.05, .255)], .115 * w, .0905 * w)
def platten(k, c=T, c2=None, w=1., niet=KNO):
    """Schulterstücke: gebogene Plattenlappen über den Oberarmen"""
    c2 = c2 or c
    for s in (1, -1):
        A = [(s * .06, .44), (s * .15 * w, .43), (s * .182 * w, .375), (s * .19 * w, .31)]; Z = (.052, .066, .072, .07)
        for j, q in enumerate((c, c, c2)): (x0, y0), (x1, y1) = A[j], A[j + 1]; z0, z1 = Z[j], Z[j + 1]; ab = j == 2 and s < 0; two(k, [(x0, y0, -z0), (x0, y0, z0)] + ([(x1 - (x1 - x0) * .55, y1 + (y0 - y1) * .55, z1), (x1, y1, z1 * .25)] if ab else [(x1, y1, z1)]) + [(x1, y1, -z1)], [tuple(range(5 if ab else 4))], tint(q, (1, .94, 1.)[j]) if q is not T else T, mt(q))
        if s < 0: two(k, [(-.1745 * w, .3465, .0715), (-.19 * w, .31, .0175), (-.186 * w, .323, .002), (-.171 * w, .358, .056)], [(0, 1, 2, 3)], BRUCH)        # Ecke abgeplatzt
        niet and [fq(k, [(s * (.1865 * w), .348, z - .007), (s * (.1865 * w), .348, z + .007), (s * (.1895 * w), .326, z + .007), (s * (.1895 * w), .326, z - .007)], (s, 0, 0), niet, mt(niet), jit=0) for z in (-.035, .035)]
# ---------- Bronzewaffen ----------
def ge(k, H, L=1.0, s=1., spitze=True, c=HOL2):
    """Dolchaxt (Ge) oder Hellebarde (Ji): Klinge quer nach vorn, am Schaft herabgezogen, oben die Speerspitze"""
    b, a = schaft(k, H, L, -.24, c, .0145); P = [(-.012, -.17), (.016, -.17), (.022, -.075), (.07, -.05), (.205 * s, -.075), (.225 * s, -.045), (.19 * s, -.012), (.06, .012), (-.012, .008), (-.07, .004), (-.085, -.045), (-.012, -.05)]
    klinge_(k, b, a, P, BRZ, .016); spitze and klinge_(k, (b[0], b[1] + .005, b[2]), a, [(-.014, -.01), (.014, -.01), (.026, .06), (0, .17 * s), (-.026, .06)], BRZ, .014); k.cyl(BRZ2, (b[0], b[1] - .2, b[2] - .02), .022, .03, 5); quaste(k, (b[0], b[1] - .24, b[2] - .024))
def quaste(k, p, c=T, s=1.): k.cone(c, (p[0], p[1] - .075 * s, p[2] - .007), .036 * s, .08 * s, 5, m=mt(c))
def mao(k, H, L=1.02, s=1., c=HOL2): b, a = schaft(k, H, L, -.24, c, .0135); klinge_(k, b, a, [(-.012, -.03), (.012, -.03), (.03 * s, .04), (.02 * s, .12), (0, .2 * s), (-.02 * s, .12), (-.03 * s, .04)], BRZ, .013); quaste(k, b)
def pi_(k, H, L=1.0):
    """Pi: Schwertklinge auf langem Schaft"""
    b, a = schaft(k, H, L, -.26, HOL2, .0145); klinge_(k, b, a, [(-.045, -.012), (.045, -.012), (.045, .006), (.02, .012), (.018, .24), (0, .32), (-.018, .24), (-.02, .012), (-.045, .006)], BRZ, .014); quaste(k, b)
def jian(k, H, L=.44, griff=T):
    """Langes gerades Bronzeschwert"""
    with k.at(H, 0, 1, .55): k.rod(griff, (0, -.085, 0), (0, .05, 0), .014, 5, m=mt(griff)); k.cyl(BRZ2, (0, -.105, 0), .024, .022, 6); k.box(BRZ2, (0, .045, 0), (.03, .02, .075), b=0); plate(k, [(-.019, .06), (.019, .06), (.018, L * .62), (.012, L * .72), (0, L), (-.012, L * .72), (-.018, L * .62)], .013, BRZ)
def armbrust49(k, H, L=.4):
    """Armbrust der Qin: breiter, zweifach geschwungener Bogen, Bronzeschloss mit Zielzahn, Bolzen in der Rinne"""
    with k.at((H[0] - .02, H[1] + .03, H[2])):
        k.box(HOL, (0, -.004, .04), (.042, .04, L + .02), b=0); k.box(T, (0, -.001, .13), (.05, .05, .07), b=0, m='t'); k.box(BRZ, (0, .034, -.06), (.026, .05, .024), b=0); k.box(BRZ2, (0, -.045, -.05), (.014, .045, .026), (.3, 0, 0), b=0)
        k.tube(HOL2, [(-.24, .012, .1), (-.15, .016, .205), (0, .016, .225), (.15, .016, .205), (.24, .012, .1)], [.008, .016, .019, .016, .008], 4); [k.rod(KNO, (s * .238, .014, .104), (0, .03, -.045), .0042, 3) for s in (1, -1)]
        k.rod(TON3, (0, .03, -.04), (0, .03, .27), .0065, 3); k.cone(BRZ, (0, .03, .262), .015, .055, 4, (PI / 2, 0, 0))
def maske49(k, s=1., z=0., rund=True):
    """Goldene Tigermaske (Taotie) der Feldzeichen: Ohren, Augen, Maul; dunkler Umriss nur in Maskenform"""
    P = [(-.085, .075), (-.09, -.02), (-.045, -.085), (.045, -.085), (.09, -.02), (.085, .075), (.03, .045), (-.03, .045)]; f = lambda Q, d, c: k.add([(x * s, y * s, z + d) for x, y in Q], [tuple(range(len(Q)))], c, jit=0)
    f([(-.1, .1), (-.106, -.025), (-.052, -.101), (.052, -.101), (.106, -.025), (.1, .1), (.032, .061), (-.032, .061)], 0, RITZ); f(P, .004, GOLDT); [f([(e * .058, .025), (e * .02, .005), (e * .022, -.02), (e * .055, -.005)][::e], .008, RITZ) for e in (1, -1)]; f([(-.032, -.062), (.032, -.062), (.032, -.047), (-.032, -.047)], .008, RITZ)
def schild49(k, p, ry, s=1., c=T, rand=HOL2, hinten=TON2):
    """Taillierter Schild der Streitwagen: breiter Fuß, schmale Mitte, Schultern und Spitze; goldene Tigermaske"""
    P = [(-.1, -.16), (.1, -.16), (.085, -.07), (.1, .02), (.078, .075), (.05, .09), (.03, .15), (0, .165), (-.03, .15), (-.05, .09), (-.078, .075), (-.1, .02), (-.085, -.07)]; form(k, p, ry, [(x * s, y * s) for x, y in P], c, rand, 1.08, .028, hinten)
    with k.at(p, ry), k.at((0, -.012 * s, 0)): maske49(k, .68 * s, .0305)
def fahne49(k, H):
    """Schmales Heerbanner am Querholz mit Bronzemaske, Zungen unten"""
    x, y, z = mast_(k, H, 1.22, c=HOL2, knauf=BRZ); k.rod(HOL2, (x - .17, y - .05, z + .005), (x + .17, y - .05, z + .005), .011, 4)
    tuch(k, x, y - .055, z, .32, .46, 'zungen', T, lambda k: maske49(k, 1.05), HOL2)
def horn49(k, H): k.tube(BRZ, [(H[0], H[1] - .01, H[2] - .02), (H[0] + .005, H[1] + .03, H[2] + .08), (H[0] + .02, H[1] + .09, H[2] + .15)], [.012, .022, .045], 6); k.cyl(T, (H[0] + .002, H[1] + .0, H[2] + .015), .026, .03, 5, m='t')
def stab49(k, H): x, y, z = stab_(k, H, .62, c=HOL2, r=.015); licht(k, (x, y + .055, z)); [two(k, [(x, y - .02, z), (x + s * .055, y + .015, z), (x + s * .07, y + .07, z), (x + s * .03, y + .02, z)], [(0, 1, 2, 3)], BRZ) for s in (1, -1)]; k.cyl(T, (x, y - .09, z), .024, .045, 5, m='t')
def tonkrug(k, H):
    """Schale mit nassem Ton zum Ausbessern"""
    lat(k, [(.03, -.05), (.056, -.015), (.05, .01)], [TON2, T], 7, (H[0], H[1], H[2] + .05), cap=TON3); k.ball(TON3, (H[0], H[1] + .015, H[2] + .05), (.036, .022, .036), 0)
def topf49(k, H): lat(k, [(.03, -.08), (.062, -.045), (.058, -.01), (.03, .012), (.038, .028)], [TON2, T, TON2, TON4], 7, (H[0], H[1], H[2] + .05), cap=0x2a1c18); k.ball(0xffb04a, (H[0], H[1] + .046, H[2] + .05), .022, 0, m='g')
def koecher49(k, n=4, c=HOL2): k.box(c, (.03, .2, -.12), (.085, .19, .05), (0, 0, -.3), b=0); k.box(T, (.05, .275, -.12), (.09, .045, .055), (0, 0, -.3), b=0, m='t'); [k.box(KNO, (.06 + i * .021, .4 - i * .006, -.12), (.012, .055, .012), (0, 0, -.3), b=0) for i in range(n)]
def tonkiepe(k): lat(k, [(.06, .15), (.088, .3)], TON3, 7, (0, 0, -.155), cap=False); lat(k, [(.0885, .27), (.092, .305)], HOL, 7, (0, 0, -.155), cap=TON2); [k.ball(c, (x, .32, -.155 + z), .042, 0) for x, z, c in ((-.03, .01, TON), (.035, -.015, TON3))]
# ---------- Reittier ----------
def ross49(k, c=TON2, mane=TON4, lang=False, saum=KNO, fleck=GSP, zeug=SCHW, **kw):
    """Tonpferd: gestutzte Mähne, Sattel mit Nieten, Riss über die Hinterhand, Farbreste"""
    pferd(k, c, mane, maehne='kurz', **kw); decke(k, LANG if lang else SATTEL, .27 if lang else .33, T, saum, None); zaum(k, zeug, BRZ)
    if not lang:
        for s in (1, -1): P = [(.52, -.2), (.475, -.235), (.44, -.21), (.4, -.24)]; [fq(k, [(s * .1175, y0, z0 - .005), (s * .1175, y0, z0 + .005), (s * .1165, y1, z1 + .003), (s * .1165, y1, z1 - .003)], (s, 0, 0), RISS, jit=0) for (y0, z0), (y1, z1) in zip(P, P[1:])]
        fleck and [fq(k, [(s * .119, .47, .15), (s * .119, .445, .185), (s * .118, .41, .17), (s * .118, .42, .14)], (s, 0, 0), fleck) for s in (1, -1)]
    fq(k, [(.078, .6, .24), (.08, .6, .252), (.074, .54, .262), (.074, .54, .254)], (1, 0, .3), RISS, jit=0); gurt(k, zeug, None); k.box(T, (0, .4, .318), (.07, .05, .012), b=0, m='t'); return SY
def sockel(k, c=TON4):
    """Bruchstück der Fußplatte unter jedem Fuß: die Figur geht mit ihrem Sockel"""
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .052, HIP, 0)): kiste(k, c, (0, -.19, .016), (.1, .024, .152 - .016 * i))
def wickel(k, c=TON3, band=TON2, schuh=TON2, w=1.): hose(k, c, schuh, w, band); sockel(k)      # Hose mit Wickelgamaschen, Tonfüße auf Plattenstücken
def nackt(k, band=TON2): barfuss(k, TON, None, band); sockel(k)
AT = lambda z=TON2, w=1., f=None: a_(TON, f, w, stulpe(z, 1.04))        # Ärmel aus Ton mit Stulpe
def ringe(k, c, c2, n=3, w=1.): [rohr(k, c if i % 2 == 0 else c2, (0, .25 + i * .05, 0), (.104 + .002 * i) * w, .054, 8, .94, m=mt(c if i % 2 == 0 else c2), sq=.78) for i in range(n)]      # Plattenreihen ohne verdeckte Deckel
def weste(k, w=1.02, c=T): ringe(k, c, c, 3, w); abplatz(k, w)      # bemalter Brustpanzer ohne Schulterstücke
V49 = Volk(49, H49,
    bein={'*': lambda k: wickel(k), 'worker': lambda k: nackt(k), 'worker_1': lambda k: nackt(k, T), 'spear_1': lambda k: wickel(k, w=1.03), 'sword': lambda k: wickel(k, TON2, TON3), 'sword_1': lambda k: wickel(k, TON2, T, w=1.04), 'xbow': lambda k: wickel(k, TON2, T), 'gunner': lambda k: wickel(k, w=1.02), 'skirm': lambda k: nackt(k, T), 'gren': lambda k: wickel(k, TON2, TON3, w=1.05), 'keg': lambda k: wickel(k, w=1.05)},
    arm={'*': AT(), 'worker': a_(TON), 'worker_1': AT(T), 'scout': AT(T), 'spear': AT(T), 'sword': AT(T), 'sword_1': AT(T, 1.04), 'archer': AT(T), 'xbow': AT(), 'healer': AT(T), 'rider': AT(T), 'gunner': AT(T), 'skirm': a_(TON, zier=oberarm(T)), 'gren': AT(TON2, 1.06), 'keg': a_(TON, None, 1.05, oberarm(T, 1.02)), 'drag': AT(T)},
    rumpf={'*': lambda k: mantel(k), 'worker': lambda k: (torso(k, TON, 'v', TON2, 'v', TON4, .97), schaerpe(k, T, .97), schuerze(k, T, .13, .13, .09, .118), riss(k, [(.5, .4), (.25, .355), (.42, .31), (.2, .265)], .1, .078), riss(k, [(2.9, .4), (3.2, .35), (2.95, .3)], .1, .078), scharte(k, .97)), 'worker_1': lambda k: (mantel(k, TON, TON2, T, 1.02), schuerze(k, T, .14, .15, .08, .124)), 'scout': lambda k: (mantel(k, w=.97), strap(k, 1, T, .036)),
           'spear': lambda k: (mantel(k), platten(k, T, None, .96, None), rest(k, -1.1, .33, GSP, .022, .107, .083)), 'spear_1': lambda k: panzer49(k, T, None, 1.04), 'sword': lambda k: (mantel(k, w=1.02), strap(k, 1, T, .05), rest(k, -.9, .35, GSP, .024, .107, .083)), 'sword_1': lambda k: panzer49(k, T, TON2, 1.07),
           'archer': lambda k: (mantel(k, w=.98), strap(k, 1, T, .046), rest(k, .85, .3, PUR, .024, .107, .083)), 'archer_1': lambda k: panzer49(k, T, None, 1.02), 'xbow': lambda k: panzer49(k, T, None, 1.03, niet=None, hals=None), 'healer': lambda k: (mantel(k, TON, None, T, 1.03, True), strap(k, 1, T, .05), rest(k, -.6, .15, PUR, .026, .146, .12)), 'banner': lambda k: (mantel(k, TON, None, T, 1.04, True), platten(k, T, None, 1., None)),
           'knight': lambda k: panzer49(k, T, None, 1.06, niet=None, hals=TON3), 'rider': lambda k: (mantel(k), weste(k, 1.)), 'rider_1': lambda k: panzer49(k, T, None, 1.03, latz=None),
           'gunner': lambda k: (mantel(k, w=1.03), strap(k, 1, T, .05), tasche(k, TON2, -1)), 'musk': lambda k: (mantel(k, TON, None, T, 1.03, True), weste(k, 1.03), tasche(k, TON2, -1)), 'skirm': lambda k: (torso(k, TON, 'v', TON2, 'v', TON4, .97), schaerpe(k, T, .97), schal(k, T, .098, .388), strap(k, 1, T, .05), riss(k, [(-.5, .4), (-.25, .35), (-.42, .3)], .1, .078), scharte(k, .97)), 'gren': lambda k: (panzer49(k, T, TON2, 1.07, niet=None, latz=None), schuerze(k, T, .13, .15, .1, .128), tasche(k, TON2, -1)),
           'drag': lambda k: (mantel(k, w=1.02), weste(k, 1.03)), 'keg': lambda k: (torso(k, TON, 'v', TON2, 'v', TON4, 1.06), schaerpe(k, T, 1.06), schuerze(k, T, .13, .15, .09, .13), riss(k, [(.4, .4), (.15, .355), (.35, .3)], .108, .084), scharte(k, 1.06))},
    kopf={'*': lambda k: dutt49(k), 'worker': lambda k: zopf49(k), 'worker_1': lambda k: dutt49(k), 'scout': lambda k: kappe49(k, TON2, T), 'spear_1': lambda k: helm49(k, TON2, TON3, TON3), 'sword': lambda k: zopf49(k, T, True), 'sword_1': lambda k: muetze49(k, TON2, T), 'archer_1': lambda k: muetze49(k, TON2, T), 'xbow': lambda k: (kopf49(k, False), knoten(k, T, False)), 'healer': lambda k: muetze49(k, TON3, T, False, False), 'banner': lambda k: krone49(k, TON2, T, .97),
          'knight': lambda k: krone49(k, TON2, T), 'rider': lambda k: kappe49(k, TON2, T), 'rider_1': lambda k: helm49(k, TON2, TON3, TON3, None, T), 'gunner': lambda k: muetze49(k, TON2, T), 'musk': lambda k: muetze49(k, T, TON2, True), 'gren': lambda k: helm49(k, TON2, TON3, TON3, None, T), 'drag': lambda k: kappe49(k, T, TON2), 'keg': lambda k: zopf49(k)},
    ruecken={'*': lambda k: None, 'worker': tonkiepe, 'archer': lambda k: koecher49(k), 'archer_1': lambda k: koecher49(k, 4), 'xbow': lambda k: koecher49(k, 2), 'sword_1': lambda k: cape(k, T, 't', .24, .11, y=.4), 'knight': lambda k: cape(k, T, 't', .26, .13, flare=1.5), 'banner': lambda k: cape(k, T, 't', .26, .12), 'skirm': lambda k: ruecklast(k, TON2, (.13, .09, .05), .27)},
    schild={'*': lambda k, p, ry: schild49(k, p, ry, .78), 'spear': lambda k, p, ry: schild49(k, p, -.35, 1.), 'spear_1': lambda k, p, ry: schild49(k, p, -.35, 1.14, T, BRZ), 'sword': lambda k, p, ry: schild49(k, p, -.35, .92), 'sword_1': lambda k, p, ry: schild49(k, p, -.35, 1.05, T, BRZ), 'knight': lambda k, p, ry: schild49(k, p, ry, .85, T, BRZ)},
    speer={'*': mao, 'spear_1': pi_, 'rider_1': lambda k, H: ge(k, H, 1.08)}, klinge={'*': jian, 'sword_1': lambda k, H: jian(k, H, .54, HOL2)}, lanze=lambda k, H: ge(k, H, 1.16, 1.15),
    bogen={'*': dict(L=.34, wood=HOL, tip=BRZ, rec=True)}, armbrust=armbrust49, signal=horn49, stab=stab49, linke={'healer': tonkrug, '*': lambda k, H: None}, fahne=fahne49, bombe=topf49,
    gewehr={'gunner': dict(L=.46, r=.027, lunte=True, stock=HOL2, metal=BRZ), 'musk': dict(L=.74, r=.013, bay=True, stock=HOL2, metal=BRZ2), 'skirm': dict(L=.84, r=.012, stock=HOL, metal=BRZ2), 'drag': dict(L=.44, r=.02, stock=HOL, metal=BRZ)},
    fass=lambda k: (lat(k, [(.05, 0), (.115, .06), (.13, .14), (.1, .21), (.055, .235), (.075, .26)], [TON2, TON, T, TON, TON4], 9, cap=RITZ), funke(k, LUNTE)),
    ross={'*': ross49, 'scout': lambda k: ross49(k, TON3, TON2, fleck=None), 'rider_1': lambda k: ross49(k, fleck=PUR), 'knight': lambda k: (ross49(k, TON2, TON4, True), brust(k, T, .29, .315, True))[0], 'drag': lambda k: ross49(k, fleck=None)},
    sitz={'*': (TON3, TON2)})
BRAND = {'worker': OCKER, 'worker_1': GRAUB, 'scout': OCKER, 'spear': ZIEGEL, 'spear_1': GRAUB, 'sword': OCKER, 'sword_1': SCHWG, 'archer': GRAUB, 'archer_1': ZIEGEL, 'xbow': SCHWG, 'rider': ZIEGEL, 'rider_1': SCHWG, 'knight': GRAUB, 'healer': OCKER, 'banner': ZIEGEL,
         'gunner': SCHWG, 'musk': ZIEGEL, 'skirm': GRAUB, 'gren': SCHWG, 'keg': ZIEGEL, 'drag': OCKER, 'guard': GRAUB, 'rep': OCKER, 'cuir': SCHWG}
G49 = globals()
# ====================================================================== eigene Einheit: der tönerne Hellebardier
from eigen import Neu, NIX
def schuppenrock(k):
    """Schuppenpanzer: gegeneinander versetzte Platten in vier Reihen, bemalt, dazwischen blanker Ton; Schurz und Schulterlagen in Spielerfarbe"""
    w = 1.06; torso(k, TON, 'v', TON, 'v', SCHW, w * .98); ringe(k, TON2, TON2, 3, w); scharte(k, w)
    for j in range(3):
        n = 9
        for i in range(n):
            a = (i + .5 * (j % 2)) / n * TAU; r = (.109 + .002 * j) * w; y = .247 + j * .05; c = TON2 if (i, j) in ((1, 0), (4, 1), (7, 2)) else T; q = lambda u, v, o=0.: (math.sin(a + u) * (r + o), v, math.cos(a + u) * (r + o) * .79); fq(k, [q(-.27, y + .044), q(-.25, y + .006, .004), q(0, y - .008, .006), q(.25, y + .006, .004), q(.27, y + .044)], (math.sin(a), 0, math.cos(a)), c, mt(c))
            abs(math.sin(a)) < .8 and c is T and fq(k, [q(-.06, y + .014, .009), q(.06, y + .014, .009), q(.06, y + .03, .007), q(-.06, y + .03, .007)], (math.sin(a), 0, math.cos(a)), KNO, jit=0)
    two(k, [(-.075, .245, .1), (-.08, .16, .131), (0, .092, .145), (.08, .16, .131), (.075, .245, .1)], [(0, 1, 2, 3, 4)], T, 't'); [k.add([(x - .007, y, z), (x + .007, y, z), (x + .007, y + .02, z - .004), (x - .007, y + .02, z - .004)], [(0, 1, 2, 3)], KNO, jit=0) for x, y, z in ((-.04, .185, .132), (.04, .185, .132), (0, .185, .132), (-.03, .14, .14), (.03, .14, .14))]
    platten(k, T, None, 1.04); schal(k, TON3, .1, .392); riss(k, [(2.6, .4), (2.85, .35), (2.68, .3), (3., .255)], .125, .1)
def u_f49(k): sparsam(figur(Neu(V49, {'*': 'spear'}, rumpf=schuppenrock, kopf=lambda k: (dutt49(k, T), k.box(HAAR, (0, .45, .066), (.022, .032, .014), b=0)), arm=AT(T, 1.04), bein=lambda k: wickel(k, TON3, T, w=1.05), schild=NIX, speer=lambda k, H: ge(k, H, 1.06, 1.25)), 'spear'), G49)(k)
def g49(k):
    """Gardehaube: hohe Fasanenkrone mit Plattenkranz"""
    krone49(k, TON2, T, 1.07); lat(k, [(.1, .565), (.106, .588)], BRZ, 8, (0, 0, -.004), cap=False); SP.feder3(k, (T, TON3, T), .13, .66, -.05, 3, .035)
ALL = {n: U(sparsam(figur(V49, r), G49)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f49{'_1' if r.endswith('_1') else ''}"]} | {'u_f49': U(u_f49)} | spaete(V49, g49, TON2, KNO, G49)
ALL = {n: ton_(f, BRAND.get(n[2:].replace('_f49', ''), ZIEGEL)) for n, f in ALL.items()}
