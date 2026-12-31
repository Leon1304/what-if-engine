# Trachten des Volkes 47 Schattenorden, siehe tracht.py: jeder trägt eine Kapuze mit nach hinten geknicktem Zipfel und heller Kante, darunter nur zwei violett glimmende Augenschlitze, oder ein Tuch vor dem Gesicht.
# Abgestufte Schwarz- und Violetttöne, helle Säume, silberne Klingen, dazu Halstuch mit flatternden Enden, Umhang mit zwei Spitzen und Waffenrock in Spielerfarbe. Frei erfundener Orden: Zeichen ist die Kapuze mit den Augen.
# Klar anders als die Japaner (keine Rüstplatten, kein Schwung, keine Ninja) und die arabischen Völker (kein Turban, keine Krummklinge). Dazu die eigene Einheit u_f47 (Assassine) und das Geschoss p_schatten (Gruppe v47).
from tracht import *
from neuvolk import spaete, sparsam
from schlank import kiste, perle, schlauch, stange, rohr
SCHW, SCHW2, SCHW3, SAUM = 0x37324a, 0x4d4667, 0x6f668c, 0xb3a9cc      # Schwarzviolett, zwei hellere Stufen, helle Kante
VIO, VIO2, NACHT, HELL = 0x7b52c4, 0xa873ff, 0x1f1b2b, 0xe6def2          # Violett, Glimmen, Gesichtsschatten, heller Stoff
SIL, SIL2, LED, LED2, HO, HO2 = 0xdde2ec, 0x8e95a6, 0x7a5648, 0x4a3632, 0x6a5148, 0x453438
JUTE, SEIL = 0xc9ad7c, 0xdcc48e
H47 = 0xd8b192
# ---------- Zeichen ----------
def kapuze_zeichen(k, w=.3, z=0., c=HELL, auge=VIO, sx=1):
    """Zeichen des Ordens: Kapuze mit geknicktem Zipfel, darin zwei Augenschlitze; um den Ursprung, Blick +z"""
    f = lambda P, o=0.: (lambda Q: Q if sx > 0 else Q[::-1])([(x * w * sx, y * w, z + o) for x, y in P]); q = lambda P, c, o, m='v': k.add(f(P, o), [tuple(range(len(P)))], c, m, jit=0)
    q([(-.42, -.46), (.42, -.46), (.4, -.02), (.24, .3), (-.24, .3), (-.4, -.02)], c, 0); q([(-.24, .3), (.24, .3), (.06, .58)], c, 0); q([(.24, .3), (.5, .34), (.06, .58)], c, 0)
    q([(-.27, -.34), (.27, -.34), (.27, -.02), (0, .24), (-.27, -.02)], NACHT, .004)
    for s in (1, -1): P = [(s * .05, -.1), (s * .21, -.02), (s * .19, -.13), (s * .08, -.17)]; q(P[::-1] if s > 0 else P, auge, .008)
def augen47(k, y=.522, z=.088, c=VIO2, w=1.):
    for s in (1, -1): P = [(s * .012, y - .008, z), (s * .056 * w, y + .016, z - .008), (s * .05 * w, y - .008, z - .004), (s * .022, y - .018, z + .001)]; k.add(P, [(3, 2, 1, 0) if s > 0 else (0, 1, 2, 3)], c, 'g', jit=0)
# ---------- Kopf ----------
def schatten47(k, c=NACHT, tuch_=None):
    """Dunkles Gesicht unter der Kapuze; tuch_ = Mundtuch"""
    lat(k, [(.05, .405), (.08, .45), (.088, .52), (.06, .59)], c, 8, (0, 0, .0), PI / 8, cap=False); augen47(k)
    if tuch_: k.add([(-.078, .505, .052), (0, .503, .094), (.078, .505, .052), (.064, .425, .056), (0, .405, .094), (-.064, .425, .056)], [(0, 5, 4, 1), (1, 4, 3, 2)], tuch_, mt(tuch_), jit=.02)
def kapuze47(k, c=SCHW, saum=SAUM, tuch_=None, zipfel=1., r=1., stirn=1.):
    """Kapuze mit vorgezogener Stirnspitze, heller Kante und nach hinten geknicktem Zipfel"""
    schatten47(k, NACHT, tuch_); n = 6; a0 = .74; A = [a0 + i * (TAU - 2 * a0) / n for i in range(n + 1)]; q = n + 1; R = [(.15 * r, .352, .0), (.116 * r, .43, .004), (.116 * r, .535, .004), (.082 * r, .61, -.008)]
    V = [(math.sin(a) * e, y, math.cos(a) * e + dz) for e, y, dz in R for a in A]; S = len(V); V += [(0, .625 + .012 * stirn, .088 + .022 * stirn), (0, .652, -.035), (0, .6 + .03 * zipfel, -.135 - .03 * zipfel), (0, .52, -.17 - .06 * zipfel)]; F = [(j * q + i, j * q + i + 1, (j + 1) * q + i + 1, (j + 1) * q + i) for j in range(3) for i in range(n)]; t = 3 * q
    F += [(t, t + 1, S + 1), (t + n - 1, t + n, S + 1), (t + n, S, S + 1), (S, t, S + 1), (t + 1, t + 2, S + 2, S + 1), (t + n - 2, t + n - 1, S + 1, S + 2), (t + 2, t + 3, S + 3), (t + 3, t + 4, S + 3), (t + 2, S + 3, S + 2), (t + 4, S + 2, S + 3)]
    two(k, V, F, c, mt(c))
    if saum:                                                            # helle Kante um das Gesicht: von oben gut zu sehen
        L = [V[0 * q], V[1 * q], V[2 * q], V[3 * q], V[S], V[3 * q + n], V[2 * q + n], V[1 * q + n], V[n]]; O = [(x * 1.12, y + (.014 if 3 <= i <= 5 else 0), z + .012) for i, (x, y, z) in enumerate(L)]; m = len(L); two(k, L + O, [(i, i + 1, m + i + 1, m + i) for i in range(m - 1)], saum, mt(saum))
def tuchkopf(k, c=T, c2=SCHW, mund=SCHW, haut=H47):
    """Kopftuch und Mundtuch, nur die Augenpartie frei, Knoten mit zwei Enden im Nacken"""
    head(k, haut, 0x2a2230, hairs=False); lat(k, [(.092, .535), (.094, .565), (.075, .62), (.03, .64)], [c2, c, c], 8, (0, 0, -.004), PI / 8, cap=c, m=None); A = [1.5 + i * (TAU - 3.) / 5 for i in range(6)]; two(k, [(math.sin(a) * e, y, math.cos(a) * e - .006) for e, y in ((.092, .44), (.096, .55)) for a in A], [(i, i + 1, 7 + i, 6 + i) for i in range(5)], c, mt(c))
    k.add([(-.088, .512, .03), (-.05, .51, .082), (0, .51, .096), (.05, .51, .082), (.088, .512, .03), (.07, .425, .03), (0, .405, .09), (-.07, .425, .03)], [(0, 7, 6, 1), (1, 6, 2), (2, 6, 3), (3, 6, 5, 4)], mund, mt(mund), jit=.02); [two(k, [(0, .55, -.09), (s * .035, .555, -.09), (s * .075, .4, -.16), (s * .03, .42, -.15)], [(0, 1, 2, 3)], c, mt(c)) for s in (1, -1)]
def diebeskopf(k, c=SCHW2, saum=SAUM, mund=T, haut=H47):
    """Dieb: runde, weit offene Kapuze, helles Gesicht mit schwarzer Augenbinde, Tuch vor dem Mund"""
    head(k, haut, 0x5a3a2c, hairs=False); n = 7; a0 = .8; A = [a0 + i * (TAU - 2 * a0) / n for i in range(n + 1)]; q = n + 1; R = [(.145, .36), (.112, .43), (.114, .54), (.086, .615)]; V = [(math.sin(a) * e, y, math.cos(a) * e - .008) for e, y in R for a in A] + [(0, .65, -.02), (0, .605, .086)]; t = 3 * q; S = len(V) - 2
    two(k, V, [(j * q + i, j * q + i + 1, (j + 1) * q + i + 1, (j + 1) * q + i) for j in range(3) for i in range(n)] + [(t + i, t + i + 1, S) for i in range(n)] + [(t + n, S + 1, S), (S + 1, t, S)], c, mt(c)); L = [V[q], V[2 * q], V[t], V[S + 1], V[t + n], V[2 * q + n], V[q + n]]; O = [(x * 1.1, y + (.014 if 2 <= i <= 4 else 0), z + .012) for i, (x, y, z) in enumerate(L)]; m = len(L); two(k, L + O, [(i, i + 1, m + i + 1, m + i) for i in range(m - 1)], saum, mt(saum))
    k.add([(-.084, .505, .03), (-.05, .5, .083), (0, .498, .094), (.05, .5, .083), (.084, .505, .03), (.084, .55, .03), (.05, .55, .083), (0, .54, .094), (-.05, .55, .083), (-.084, .55, .03)], [(0, 1, 8, 9), (1, 2, 7, 8), (2, 3, 6, 7), (3, 4, 5, 6)], NACHT, jit=0); [k.add([(s * .02, .518, .093), (s * .046, .518, .088), (s * .046, .534, .088), (s * .02, .532, .093)], [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], 0xffffff, jit=0) for s in (1, -1)]
    k.add([(-.082, .485, .035), (-.048, .488, .084), (0, .488, .097), (.048, .488, .084), (.082, .485, .035), (.066, .415, .04), (0, .395, .095), (-.066, .415, .04)], [(0, 7, 6, 1), (1, 6, 2), (2, 6, 3), (3, 6, 5, 4)], mund, mt(mund), jit=.02)
def schlapphut(k, c=SCHW2, band=T, mund=T, r=.175, feder=None):
    """Breiter Hut, eine Seite aufgeschlagen, Tuch vor dem Gesicht"""
    schatten47(k, NACHT, mund); lat(k, [(.05, .41), (.09, .46), (.092, .54)], SCHW, 8, (0, 0, -.018), PI / 8, cap=False); k.st.append(k.st[-1] @ Matrix.Translation((0, .57, 0)) @ Matrix.Rotation(-.12, 4, 'X') @ Matrix.Rotation(.1, 4, 'Z') @ Matrix.Translation((0, -.57, 0))); krempe(k, .572, r, c, band, .1, .092, tint(c, 1.12), 9, -.02); k.st.pop()
    feder and two(k, [(.09, .6, .0), (.12, .72, -.06), (.1, .8, -.15), (.07, .72, -.16), (.075, .62, -.07)], [(0, 1, 2, 3, 4)], feder, mt(feder))
def helm47(k, c=SIL2, busch_=None, kragen_=SCHW, mund=SCHW):
    """Klingenhelm: spitze Haube mit scharfem Grat und Nasenblatt über dem dunklen Gesichtstuch"""
    schatten47(k, NACHT, mund); kragen_ and lat(k, [(.145, .355), (.112, .42), (.095, .46)], kragen_, 8, (0, 0, -.01), PI / 8, cap=False, m=mt(kragen_)); n = 8; X = lambda i, r, y: (math.sin((i + .5) / n * TAU) * r, y, math.cos((i + .5) / n * TAU) * r - .004); V = [X(i, .102, .54 - (.055 if i in (2, 3, 4, 5) else 0)) for i in range(n)] + [X(i, .1, .575) for i in range(n)] + [(0, .705, -.03)]
    k.add(V, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [(n + i, n + (i + 1) % n, 2 * n) for i in range(n)], c, jit=.05); g = [(0, .565, .108), (0, .64, .066), (0, .735, -.035), (0, .62, -.1), (0, .54, -.115)]
    for (a, b) in zip(g, g[1:]): two(k, [(-.011, a[1] - .02, a[2]), (.011, a[1] - .02, a[2]), (.011, b[1] - .02, b[2]), (-.011, b[1] - .02, b[2])], [(0, 1, 2, 3)], SIL); two(k, [(0, a[1] - .02, a[2]), (0, a[1] + .012, a[2] + .004), (0, b[1] + .012, b[2]), (0, b[1] - .02, b[2])], [(0, 1, 2, 3)], SIL)
    k.add([(-.016, .57, .102), (.016, .57, .102), (0, .485, .112)], [(0, 2, 1)], SIL, jit=0)
    if busch_: two(k, [(0, .71, -.03), (0, .8, -.09), (0, .78, -.2), (0, .62, -.26), (0, .5, -.22), (0, .62, -.15)], [(0, 1, 2, 5), (5, 2, 3, 4)], busch_, mt(busch_)); two(k, [(-.03, .7, -.05), (-.045, .74, -.16), (-.03, .54, -.23), (.03, .54, -.23), (.045, .74, -.16), (.03, .7, -.05)], [(0, 1, 4, 5), (1, 2, 3, 4)], busch_, mt(busch_))
def rabenhelm(k, c=SCHW2, f=SCHW, m=SIL, kamm_=T):
    """Klingenwache: Silbermaske, Helm mit Fächer aus Rabenfedern und Kamm in Spielerfarbe"""
    schatten47(k, NACHT, None); lat(k, [(.145, .355), (.11, .42), (.1, .5), (.103, .56), (.075, .63), (.02, .655)], [SCHW, SCHW, c, c, tint(c, 1.15)], 8, (0, 0, -.014), PI / 8, cap=False)
    k.add([(-.07, .505, .062), (0, .505, .104), (.07, .505, .062), (.05, .43, .066), (0, .405, .098), (-.05, .43, .066)], [(0, 5, 4, 1), (1, 4, 3, 2)], m, jit=0); k.add([(-.085, .56, .062), (0, .545, .108), (.085, .56, .062), (.07, .6, .06), (0, .63, .082), (-.07, .6, .06)], [(0, 1, 4, 5), (1, 2, 3, 4)], m, jit=0)
    n = 7                                                               # Fächer aus Rabenfedern, quer hinter dem Helm
    for i in range(n): a = (i - (n - 1) / 2) * .36; L = .27 - .022 * abs(i - 3); x, y = math.sin(a), math.cos(a); q = lambda r, e: (x * r + y * e, .56 + y * r - x * e, -.085 - r * .22 - .006 * (i % 2)); two(k, [q(.05, -.02), q(.05, .02), q(L * .8, .044), q(L * .8, -.044)], [(0, 1, 2, 3)], (f, tint(f, 1.35))[i % 2]); two(k, [q(L * .8, .044), q(L * 1.05, 0), q(L * .8, -.044)], [(0, 1, 2)], SAUM)
    k.tube(kamm_, [(0, .62, .07), (0, .71, .02), (0, .73, -.07), (0, .64, -.16), (0, .48, -.2)], [.014, .034, .04, .034, .01], 4, mt(kamm_))
# ---------- Rumpf ----------
def spitzen47(k, c=T, n=6, w=1., y0=.235, l=.15, o=0., saum=None):
    """Waffenrock aus spitz zulaufenden Bahnen"""
    for i in range(n):
        a = (i + .5) / n * TAU; x, z = math.sin(a), math.cos(a) * .84; b = .058 * w * 6 / n; q = lambda r, e, y: ((x * r + z * e * b) * w, y, (z * r - x * e * b) * w); V = [q(.112 + o, -1, y0), q(.112 + o, 1, y0), q(.146 + o, 1.05, y0 - l * .62), q(.155 + o, 0, y0 - l), q(.146 + o, -1.05, y0 - l * .62)]; k.add(V, [(0, 4, 3, 2, 1)], c, mt(c), jit=.05)
        if saum: E = [(x_ * 1.02, y - .016, z_ * 1.02) for x_, y, z_ in V[2:]]; two(k, V[2:] + E, [(0, 1, 4, 3), (1, 2, 5, 4)], saum, mt(saum))
def wams47(k, c=T, rock=T, w=1., gurt_=LED2, lang=False, aufschlag=None, schnalle=SIL):
    """Wickelwams: Rock und Brust, schräger Aufschlag mit heller Kante, Gürtelschnalle"""
    torso(k, c, mt(c), rock, mt(rock), gurt_, w, lang)
    if aufschlag: k.add([(.074 * w, .378, .088 * w), (.026 * w, .378, .1 * w), (-.058 * w, .237, .103 * w), (.0, .237, .109 * w), (.05 * w, .33, .104 * w), (-.008 * w, .33, .115 * w)], [(0, 1, 5, 4), (4, 5, 2, 3)], aufschlag, mt(aufschlag), jit=0)
    schnalle and k.add([(-.022, .2, .088 * w), (.022, .2, .088 * w), (.022, .236, .088 * w), (-.022, .236, .088 * w)], [(0, 1, 2, 3)], schnalle, jit=0)
def halstuch47(k, c=T, l=.24, seite=1, voll=1.):
    """Halstuch, vorn gelegt, hinten zwei lange flatternde Enden"""
    m = mt(c); lat(k, [(.142 * voll, .372), (.125 * voll, .41), (.078, .452)], c, 8, ph=PI / 8, s=(1, 1, .88), cap=False, m=m); two(k, [(-.06, .4, .1), (.06, .4, .1), (.0, .3, .108)], [(0, 1, 2)], c, m)
    for i, (x, q) in enumerate(((.03, 1.), (-.045, .72))): x *= seite; two(k, [(x - .028, .425, -.085), (x + .028, .43, -.085), (x + .055 * seite, .4 - l * .25 * q, -.15 - l * .25), (x + .0, .385 - l * .3 * q, -.15 - l * .22), (x + .085 * seite, .4 - l * q, -.15 - l * .62 * q), (x + .02 * seite, .37 - l * q, -.14 - l * .55 * q)], [(0, 1, 2, 3), (3, 2, 4, 5)], c, m)
def umhang47(k, c=SCHW, l=.31, w=.125, saum=None):
    """Umhang, unten in zwei lange Spitzen geteilt"""
    z = -.06; P = [(-w * .8, .42, z + .01), (0, .43, z - .02), (w * .8, .42, z + .01), (-w * 1.15, .42 - l * .5, z - .04), (0, .42 - l * .5, z - .075), (w * 1.15, .42 - l * .5, z - .04), (-w * 1.2, .42 - l * 1.02, z - .09), (0, .42 - l * .74, z - .1), (w * 1.2, .42 - l * 1.02, z - .09)]; two(k, P, [(0, 1, 4, 3), (1, 2, 5, 4), (3, 4, 7, 6), (4, 5, 8, 7)], c, mt(c))
    if saum: E = [(x, y - .022, z_ - .006) for x, y, z_ in P[6:]]; two(k, P[6:] + E, [(0, 1, 4, 3), (1, 2, 5, 4)], saum, mt(saum))
def schulterstueck(k, c=SIL2, s=1, w=1.):
    """Einzelner Schulterpanzer aus zwei spitzen Lagen"""
    for i, (y, q) in enumerate(((.425, 1.), (.385, 1.12))): x = s * SX * w; k.add([(x - s * .035, y + .022, .0), (x + s * .02, y + .008, -.062 * q), (x + s * .085 * q, y - .03, 0), (x + s * .02, y + .008, .062 * q)], [(0, 1, 2, 3), (3, 2, 1, 0)], (tint(c, 1.15), c)[i], mt(c), jit=.02)
def brust47(k, c=SIL2, w=1.05, rand=SIL):
    """Brustpanzer mit Grat und heller Kante"""
    lat(k, [(.1 * w, .235), (.114 * w, .315), (.108 * w, .375), (.06, .42)], [c, c, tint(c, 1.12)], 8, ph=PI / 8, s=(1, 1, .86), cap=False); k.add([(-.012, .24, .097 * w), (.012, .24, .097 * w), (.05, .385, .086 * w), (0, .36, .102 * w), (-.05, .385, .086 * w)], [(0, 1, 3), (1, 2, 3), (0, 3, 4)], rand, jit=0)
def messergurt(k, s=1, c=LED2, w=1.):
    """Schrägriemen mit drei Wurfmessern"""
    strap(k, s, c, .034, f=w); [k.add([(s * x - .008, y, .1 * w), (s * x + .008, y, .1 * w), (s * x + .01, y + .034, .1 * w), (s * x, y + .06, .099 * w), (s * x - .01, y + .034, .1 * w)], [(0, 1, 2, 3, 4)], SIL, jit=0) for x, y in ((.045, .325), (.0, .28), (-.045, .235))]
def seilrolle(k, p=(-.118, .2, .02), r=.05):
    """Aufgerolltes Seil am Gürtel"""
    x, y, z = p; n = 7; s = -1 if x < 0 else 1; k.add([(x + s * a, y - .025 + math.cos(i / n * TAU) * q, z + math.sin(i / n * TAU) * q) for q, a in ((r, .0), (r * .82, .022), (r * .45, .02)) for i in range(n)], [f if s > 0 else f[::-1] for j in (0, 1) for i in range(n) for f in [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i)[::-1]]], SEIL, jit=.12)
# ---------- Schilde und Waffen ----------
def schild47(k, p, ry, s=1., rand=SIL2, zeichen_=True, c=T):
    """Schild wie eine Klingenspitze, oben eingezogen"""
    form(k, p, ry, [(-.105 * s, .15 * s), (-.1 * s, -.02 * s), (0, -.2 * s), (.1 * s, -.02 * s), (.105 * s, .15 * s), (0, .105 * s)], c, rand, 1.13, .028, LED2)
    if zeichen_:
        with k.at(p, ry): kapuze_zeichen(k, .125 * s, .032)
def dolch(k, H, L=.33, ang=.75, w=.05, c=SIL, g=VIO, ry=0.):
    """Dolch mit breiter Blattklinge und violettem Parierstück"""
    with k.at(H, ry, 1, ang): k.add([(-.007, .03, -w * .42), (.007, .03, -w * .42), (.007, .03, w * .42), (-.007, .03, w * .42), (-.006, L * .5, -w * .6), (.006, L * .5, -w * .6), (.006, L * .5, w * .6), (-.006, L * .5, w * .6), (0, L, 0)], [(0, 1, 5, 4), (2, 3, 7, 6), (1, 2, 6, 5), (3, 0, 4, 7), (4, 5, 8), (6, 7, 8), (5, 6, 8), (7, 4, 8)], c, jit=.03); kiste(k, g, (0, .018, 0), (.03, .02, .1), ohne=()); stange(k, LED2, (0, -.05, 0), (0, .025, 0), .013, 4); perle(k, g, (0, -.06, 0), .019)
def klinge47(k, H, L=.5, ang=.5):
    """Langes Schwert: gerade Klinge mit schräger Spitze, heller Schneide"""
    with k.at(H, 0, 1, ang): plate(k, [(-.024, .04), (.02, .04), (.024, L * .78), (-.03, L)], .014, SIL2); plate(k, [(.02, .05), (.036, .07), (.038, L * .74), (-.03, L * 1.01), (.022, L * .77)], .009, 0xf0f3fa); kiste(k, SCHW3, (0, .018, 0), (.032, .024, .13), ohne=()); stange(k, LED2, (0, -.075, 0), (0, .025, 0), .014, 4); perle(k, VIO, (0, -.085, 0), .023)
def speer47(k, H, L=.95, s=1., wimpel=None, haken=True):
    """Stoßlanze: schmales Blatt mit zwei zurückgezogenen Widerhaken, Quaste in Spielerfarbe"""
    b, a = schaft(k, H, L, -.26, HO2, .013); klinge_(k, b, a, ([(-.012, -.04), (.012, -.04), (.05 * s, -.06 * s), (.028 * s, .05 * s), (0, .24 * s), (-.028 * s, .05 * s), (-.05 * s, -.06 * s)] if haken else [(-.012, -.04), (.012, -.04), (.035 * s, .06 * s), (0, .24 * s), (-.035 * s, .06 * s)]), 0xe2e6ef, .014); k.cone(T, (b[0], b[1] - .03, b[2] - .003), .034, -.1, 6, m='t')
    if wimpel: two(k, [(b[0], b[1] - .1, b[2] - .01), (b[0], b[1] - .27, b[2] - .025), (b[0] - .01, b[1] - .22, b[2] - .24), (b[0] - .01, b[1] - .17, b[2] - .15), (b[0] - .01, b[1] - .11, b[2] - .24)], [(0, 1, 2, 3), (0, 3, 4)], wimpel, mt(wimpel))
def rabe(k, p, s=1., ry=0, offen=False):
    """Rabe: sitzt, Blick +z; offen = Schwingen halb gehoben"""
    with k.at(p, ry, s):
        k.add([(0, .075, .05), (.026, .045, .02), (0, .015, .02), (-.026, .045, .02), (0, .035, -.09), (0, .08, .0)], [(0, 1, 5), (0, 5, 3), (0, 2, 1), (0, 3, 2), (5, 1, 4), (3, 5, 4), (1, 2, 4), (2, 3, 4)], SCHW, jit=.12); k.ball(SCHW, (0, .1, .045), (.024, .023, .026), 0); k.cone(SIL2, (0, .097, .066), .011, .035, 4, (PI / 2 + .15, 0, 0)); [k.add([(s_ * .016, .1, .064), (s_ * .021, .11, .052), (s_ * .024, .1, .05)], [(0, 1, 2), (2, 1, 0)], VIO2, 'g', jit=0) for s_ in (1, -1)]
        two(k, [(-.02, .045, -.07), (.02, .045, -.07), (.028, .03, -.14), (-.028, .03, -.14)], [(0, 1, 2, 3)], SCHW2); [two(k, [(s_ * .02, .07, .02), (s_ * .032, .035, .0), (s_ * .02, .035, -.09)] if not offen else [(s_ * .02, .07, .025), (s_ * .1, .13, .0), (s_ * .13, .1, -.05), (s_ * .02, .05, -.04)], [(0, 1, 2)] if not offen else [(0, 1, 2, 3)], SCHW3) for s_ in (1, -1)]
def rabenhand(k, H): rabe(k, (H[0], H[1] + .018, H[2] + .01), 1.15, .5, True)
def rauchkugel(k, H, s=1.):
    """Rauchkugel: dunkle Kugel mit violettem Glutspalt und kurzer Lunte"""
    x, y, z = H[0], H[1] - .055, H[2] + .035; lat(k, [(.02 * s, -.062 * s), (.058 * s, -.024 * s), (.06 * s, .008 * s), (.045 * s, .04 * s), (.02 * s, .056 * s)], [SCHW2, VIO2, SCHW2, SCHW3], 7, (x, y, z), cap=SIL2, m=None); k.rod(SEIL, (x, y + .05 * s, z), (x + .02, y + .09 * s, z + .015), .007, 3); perle(k, VIO2, (x + .022, y + .095 * s, z + .017), .016, 'g')
def armbrust47(k, H, s=1., doppelt=False):
    """Kurze Armbrust mit nach vorn gezogenen Klingenarmen"""
    with k.at((H[0] - .02, H[1] + .03, H[2]), 0, s):
        kiste(k, HO2, (0, -.02, .04), (.036, .042, .32), ohne=()); kiste(k, T, (0, -.024, .06), (.043, .05, .07), m='t', ohne=())
        for y in ((0, .05) if doppelt else (0,)): k.tube(SIL2, [(-.2, .02 + y, .22), (-.1, .02 + y, .16), (0, .02 + y, .19), (.1, .02 + y, .16), (.2, .02 + y, .22)], [.008, .016, .018, .016, .008], 3 if doppelt else 4); [k.rod(SAUM, (q * .19, .02 + y, .215), (0, .032 + y, .0), .0045, 3) for q in (1, -1)]; k.rod(HELL, (0, .036 + y, .0), (0, .036 + y, .25), .007, 3); k.cone(SIL, (0, .036 + y, .24), .016, .06, 4, (PI / 2, 0, 0))
        doppelt and kiste(k, HO, (0, .02, .02), (.05, .075, .07), ohne=())
def bolzentasche(k, n=4): kiste(k, LED2, (.115, .13, -.02), (.05, .12, .085), (.12, 0, 0), ohne=()); [kiste(k, HELL, (.115, .24, -.05 + i * .024), (.012, .045, .012)) for i in range(n)]
def heilstab47(k, H):
    """Hakenstab, am Haken hängt das Heilerlicht als Laterne"""
    x, y, z = stab_(k, H, .72, c=HO); k.tube(HO, [(x, y - .01, z), (x, y + .055, z + .045), (x, y + .01, z + .115)], [.015, .013, .01], 4); licht(k, (x, y - .055, z + .115), .05); k.cone(SIL2, (x, y - .012, z + .115), .04, .035, 4); two(k, [(x, y - .02, z - .01), (x, y - .07, z - .012), (x - .02, y - .16, z - .12), (x, y - .09, z - .13)], [(0, 1, 2, 3)], T, 't')
def salbentasche(k, H): x, y, z = H; kiste(k, LED, (x, y - .1, z + .01), (.07, .085, .1)); kiste(k, LED2, (x, y - .035, z + .01), (.076, .025, .106)); k.rod(LED2, (x, y - .02, z + .055), (x, y + .005, z), .008, 3); perle(k, HEIL, (x - .037, y - .06, z + .01), .017, 'g')
def fahne47(k, H):
    """Banner: hohes schmales Tuch in Spielerfarbe, unten zwei lange Spitzen, helle Kante, Kapuzenzeichen"""
    x, y, z = mast_(k, H, 1.26, c=HO2, knauf=SIL); y -= .07; stange(k, SIL2, (x - .43, y + .012, z + .03), (x + .05, y + .012, z + .03), .012, 4, anfang=True, ende=True); a, b, m = -.4, -.02, -.21; o = z + .034; V = [(x + a, y, o), (x + m, y, o + .02), (x + b, y, o), (x + a, y - .5, o + .02), (x + m, y - .5, o - .01), (x + b, y - .5, o + .01), (x + a, y - .72, o + .01), (x + b, y - .72, o + .02)]
    two(k, V, [(0, 1, 4, 3), (1, 2, 5, 4), (3, 4, 6), (4, 5, 7)], T, 't'); two(k, [V[6], V[4], V[7], (V[6][0], V[6][1] - .05, V[6][2]), (V[4][0], V[4][1] - .035, V[4][2]), (V[7][0], V[7][1] - .05, V[7][2])], [(0, 1, 4, 3), (1, 2, 5, 4)], SAUM)
    for e in (1, -1):
        with k.at((x + m, y - .25, o + .008 + e * .028), 0 if e > 0 else PI): kapuze_zeichen(k, .3)
# ---------- Reittiere ----------
def ross47(k, c=0x453f52, mane=0x231f2e, lang=False, haube=SCHW, saum=SAUM, **kw):
    """Dunkles Pferd mit Decke in Spielerfarbe, Kopfhaube mit heller Kante und violetten Augen"""
    pferd(k, c, mane, **kw)
    if lang: k.st.append(k.st[-1] @ Matrix.Diagonal((1, 1.05, 1, 1))); decke(k, [(-.33, .118), (-.24, .144), (-.04, .137), (.18, .138), (.305, .102)], .2, T, saum, T); k.st.pop(); brust(k, T, .26, .33)
    else: decke(k, [(-.24, .13), (-.04, .132), (.12, .125)], .28, T, saum, T)
    if haube:
        k.rod(haube, (0, .742, .325), (0, .678, .485), .0705, 6, .74)
        for s in (1, -1): two(k, [(s * .03, .77, .345), (s * .062, .775, .315), (s * .05, .865, .3)], [(0, 1, 2)], haube); k.add([(s * .069, .73, .37), (s * .0665, .75, .4), (s * .064, .728, .425)], [(0, 1, 2) if s < 0 else (2, 1, 0)], VIO2, 'g', jit=0)
        two(k, [(-.012, .812, .335), (.012, .812, .335), (.01, .738, .49), (-.01, .738, .49)], [(0, 1, 2, 3)], saum)
    zaum(k, SIL2 if lang else LED2); 
    if lang: two(k, [(-.133, .235, .334), (.133, .235, .334), (.131, .275, .334), (-.131, .275, .334)], [(0, 1, 2, 3)], saum, mt(saum)); [k.cone(SIL, (x, .245, .334), .018, -.07, 4, m=mt(SIL)) for x in (-.09, 0, .09)]
    else: gurt(k, saum, None, 3)
    return SY
# ---------- Tracht ----------
bn = lambda c=SCHW, s=LED2, w=.92, wd=None: lambda k: hose(k, c, s, w, wd)
AR = lambda c=T, f=LED2, st=None, w=1.: a_(c, f, w, stulpe(st, 1.12, .25, .8) if st else None)
PL = lambda c=SIL2: a_(T, SCHW2, 1.04, lambda k, s, E, H: [g(k, s, E, H) for g in (stulpe(c, 1.14, .15, .85), oberarm(c, 1.02, .55, .85))])
KZ = lambda *a, **kw: lambda k: kapuze47(k, *a, **kw)
V47 = Volk(47, H47,
    bein={'*': bn(), 'worker': bn(SCHW2, LED2, .92, HELL), 'spear_1': bn(SCHW, SCHW2, .98, SIL2), 'sword_1': bn(SCHW2, SCHW, 1., SIL2), 'archer': bn(SCHW2, LED2), 'healer': bn(SCHW3, LED2), 'keg': bn(SCHW2, LED2, 1.05, HELL), 'gunner': bn(SCHW, LED2, 1.04)},
    arm={'*': AR(), 'worker': AR(SCHW3, H47), 'worker_1': AR(T, LED2, HELL), 'scout': AR(SCHW2, LED2, T), 'spear': AR(SCHW2, SCHW, T), 'spear_1': PL(), 'sword': AR(T, SCHW, SCHW2), 'sword_1': PL(), 'archer': AR(SCHW2, LED2, T), 'archer_1': AR(T, SCHW, SCHW3), 'xbow': AR(SCHW2, SCHW, T), 'rider': AR(T, SCHW, SCHW2), 'rider_1': PL(), 'knight': a_(SIL2, SCHW2, 1.06, oberarm(T)), 'healer': AR(SCHW3, LED2, T, 1.04), 'banner': AR(SCHW2, SCHW, T, 1.04), 'gunner': AR(T, SCHW, LED), 'musk': AR(SCHW2, SCHW, T, 1.03), 'skirm': AR(SCHW3, LED2, T), 'gren': AR(T, SCHW, LED, 1.05), 'drag': AR(SCHW2, SCHW, T), 'keg': AR(T, LED2, HELL, 1.05)},
    rumpf={'*': lambda k: (wams47(k), halstuch47(k)),
           'worker': lambda k: (wams47(k, T, T, .99, ROPE), schuerze(k, LED, .12, .13, .1, .108), halstuch47(k, SCHW2, .12)), 'worker_1': lambda k: (wams47(k, SCHW2, T, 1.03, LED2), schuerze(k, LED, .13, .15, .09, .112), halstuch47(k, T, .15), tasche(k, LED)),
           'scout': lambda k: (wams47(k, SCHW2, T, 1., LED2, False, SAUM), halstuch47(k, T, .3)), 'spear': lambda k: (wams47(k, T, SCHW2, 1.02, LED2, True), spitzen47(k, T, 6, 1.03), halstuch47(k, T, .16)), 'spear_1': lambda k: (wams47(k, SCHW, SCHW2, 1.03, LED2, True), brust47(k, SIL2, 1.05), spitzen47(k, T, 6, 1.06, l=.165, saum=SAUM), schulter(k, SIL2, (.066, .048, .074))),
           'sword': lambda k: (wams47(k, SCHW2, SCHW, 1.02, LED2, False, SAUM), spitzen47(k, T, 6, 1.0, l=.13), halstuch47(k, T, .2), messergurt(k, -1)), 'sword_1': lambda k: (wams47(k, SCHW, SCHW, 1.04, LED2), brust47(k, SCHW3, 1.08), spitzen47(k, T, 6, 1.05, l=.15, saum=SAUM), halstuch47(k, T, .22, -1), schulterstueck(k, SIL2, 1), schulterstueck(k, SIL2, -1)),
           'archer': lambda k: (wams47(k, T, T, 1., LED2, False, SAUM), halstuch47(k, SCHW2, .14)), 'archer_1': lambda k: (wams47(k, SCHW2, SCHW, 1.02, LED2), spitzen47(k, T, 6, 1.02, l=.14, saum=SAUM), halstuch47(k, T, .22), schulterstueck(k, SIL2, -1)), 'xbow': lambda k: (wams47(k, T, T, 1.02, LED2, True), halstuch47(k, SCHW2, .1)),
           'rider': lambda k: (wams47(k, SCHW2, T, 1.), halstuch47(k, T, .26)), 'rider_1': lambda k: (wams47(k, T, T, 1.03), brust47(k, SIL2, 1.05), schulterstueck(k, SIL, 1), schulterstueck(k, SIL, -1)), 'knight': lambda k: (wams47(k, T, T, 1.04), brust47(k, SCHW3, 1.09), spitzen47(k, T, 6, 1.02, l=.11), schulter(k, SIL2, (.072, .052, .08))),
           'healer': lambda k: (wams47(k, SCHW3, SCHW3, 1.03, LED2, True, None, None), k.add([(-.05, .055, .131), (.05, .055, .131), (.03, .235, .088), (-.03, .235, .088)], [(0, 1, 2, 3)], T, 't', jit=0), halstuch47(k, T, .12)), 'banner': lambda k: (wams47(k, SCHW2, T, 1.05, LED2, True, SAUM), halstuch47(k, T, .1)),
           'gunner': lambda k: (wams47(k, T, T, 1.04, LED2), schuerze(k, LED, .12, .14, .09, .116), halstuch47(k, SCHW2, .1), schulterstueck(k, SIL2, 1)), 'musk': lambda k: (wams47(k, T, T, 1.04, LED2, True, SAUM), halstuch47(k, SCHW, .12), strap(k, 1, LED2, .03, f=1.03)), 'skirm': lambda k: (wams47(k, T, T, 1., LED2), halstuch47(k, SCHW2, .12), strap(k, 1, LED2, .024)), 'gren': lambda k: (wams47(k, T, T, 1.05, LED2), schuerze(k, LED2, .13, .15, .08, .118), halstuch47(k, SCHW2, .12), strap(k, 1, LED2, .036, f=1.03), [perle(k, SCHW3, (x, y, .112), .024) for x, y in ((.05, .345), (0, .3), (-.05, .255))]),
           'drag': lambda k: (wams47(k, T, T, 1.02, LED2, False, SAUM), halstuch47(k, SCHW2, .2), messergurt(k, 1)), 'keg': lambda k: (wams47(k, T, T, 1.05, LED2), halstuch47(k, SCHW2, .12))},
    kopf={'*': KZ(), 'worker': lambda k: tuchkopf(k, T, SCHW, SCHW2), 'worker_1': KZ(SCHW2, SAUM, T, .6), 'scout': KZ(SCHW, SAUM, T, 1.3), 'spear': KZ(T, HELL, None, .7), 'spear_1': lambda k: helm47(k, SIL2, None, T, SCHW2), 'sword': KZ(SCHW, SAUM, None, 1.), 'sword_1': lambda k: helm47(k, SCHW3, T, None, T),
          'archer': KZ(SCHW2, SAUM, T, 1.4), 'archer_1': KZ(SCHW, HELL, T, 1.2), 'xbow': lambda k: tuchkopf(k, SCHW2, T, SCHW), 'rider': KZ(SCHW, SAUM, T, 1.2), 'rider_1': lambda k: helm47(k, SIL2, None, SCHW2, T), 'knight': lambda k: helm47(k, SIL2, T, T, SCHW2), 'healer': KZ(SCHW3, HELL, T, .4), 'banner': KZ(T, HELL, None, 1.2),
          'gunner': KZ(SCHW, SIL2, SCHW3, .3), 'musk': lambda k: schlapphut(k, SCHW2, T, SCHW3, .175), 'skirm': KZ(SCHW3, HELL, SCHW, 1.5), 'gren': KZ(SCHW2, SAUM, LED, .4), 'drag': lambda k: schlapphut(k, SCHW, T, T, .165, SCHW3), 'keg': lambda k: tuchkopf(k, SCHW2, SCHW, T)},
    ruecken={'*': lambda k: None, 'worker': lambda k: (kiste(k, LED, (0, .22, -.15), (.15, .15, .075), ohne=()), stange(k, SEIL, (-.09, .385, -.15), (.09, .385, -.15), .028, 5, anfang=True, ende=True)), 'worker_1': lambda k: umhang47(k, SCHW, .2, .11), 'spear': lambda k: umhang47(k, SCHW, .26, .115, SAUM), 'spear_1': lambda k: umhang47(k, T, .3), 'sword': lambda k: umhang47(k, SCHW, .29, .12, SAUM), 'sword_1': lambda k: umhang47(k, T, .3, .13), 'archer': lambda k: quiver(k, 3), 'archer_1': lambda k: (quiver(k, 3), umhang47(k, SCHW, .27, .115, SAUM)), 'xbow': bolzentasche,
             'rider': lambda k: umhang47(k, SCHW, .25, .12, SAUM), 'rider_1': lambda k: umhang47(k, T, .24), 'knight': lambda k: umhang47(k, SCHW, .26, .13, SAUM), 'banner': lambda k: umhang47(k, SCHW, .32, .13, SAUM), 'musk': lambda k: umhang47(k, SCHW, .25, .115, SAUM), 'gunner': lambda k: tasche(k, LED), 'skirm': lambda k: umhang47(k, T, .24, .115), 'drag': lambda k: umhang47(k, SCHW2, .2, .11), 'scout': lambda k: None},
    schild={'*': lambda k, p, ry: schild47(k, p, ry, .95), 'spear_1': lambda k, p, ry: schild47(k, p, -.35, 1.2, SIL), 'sword': lambda k, p, ry: schild47(k, p, -.35, .85), 'sword_1': lambda k, p, ry: schild47(k, p, -.35, 1.1, SIL), 'rider': lambda k, p, ry: schild47(k, p, ry, .85, SIL2, False), 'knight': lambda k, p, ry: schild47(k, p, ry, 1., SIL)},
    speer={'*': lambda k, H: speer47(k, H, .92, .9, None, False), 'spear_1': lambda k, H: speer47(k, H, 1.05, 1.15, SCHW3), 'rider': lambda k, H: speer47(k, H, 1.1, .95, T, False), 'rider_1': lambda k, H: speer47(k, H, 1.2, 1.1, SCHW3)}, klinge={'*': lambda k, H: dolch(k, H, .42, .55, .055), 'sword_1': klinge47}, lanze=lambda k, H: speer47(k, H, 1.3, 1.25, T),
    bogen=dict(L=.29, wood=HO2, rec=True, tip=SIL), armbrust=armbrust47, signal=rabenhand, stab=heilstab47, linke={'healer': salbentasche, '*': lambda k, H: None}, fahne=fahne47, bombe=rauchkugel,
    gewehr={'gunner': dict(L=.44, r=.028, stock=HO2, metal=SIL2, brass=SAUM), 'musk': dict(L=.8, r=.015, stock=HO2, metal=0x7a8090, brass=SAUM), 'skirm': dict(L=.7, r=.013, stock=HO, metal=0x7a8090, brass=SIL2), 'drag': dict(L=.44, r=.018, stock=HO2, metal=SIL2, brass=SAUM)},
    fass=lambda k: (k.st.append(k.st[-1] @ Matrix.Diagonal((.74, .74, .74, 1))), cask(k, (0, 0, 0), 1, HO, SCHW2, SIL2), lat(k, [(.149, .1), (.149, .2)], T, 8, cap=False, m='t'), k.st.pop(), funke(k, LUNTE)),
    ross={'*': ross47, 'scout': lambda k: ross47(k, 0x675f78, 0x2c2738, sock=0xb3a9cc, haube=None), 'rider': lambda k: ross47(k, 0x4d465c, 0x26222f), 'rider_1': lambda k: ross47(k, 0x3f394e, 0x1f1b29, haube=SIL2), 'knight': lambda k: ross47(k, 0x36314a, 0x1c1826, True, SCHW3), 'drag': lambda k: ross47(k, 0x5a4d55, 0x2a2228, haube=SCHW2)},
    sitz={'*': (SCHW, LED2), 'rider_1': (SIL2, SCHW2), 'knight': (SIL2, SCHW2), 'drag': (SCHW2, LED2)})
G47 = globals()
# ====================================================================== eigene Einheit: Assassine
def zweitdolch(k, p, ry): dolch(k, (p[0] + .04, p[1], p[2] - .045), .44, .8, .066, ry=-1.15)      # linke Faust, Klinge nach vorn außen
class Assassine:
    """u_f47: tief gezogene Kapuze, Halstuch in Spielerfarbe mit langen Enden, Waffenrock aus Spitzen, in jeder Hand ein Dolch"""
    flinte = None; gewehrschuetzen = False; nr = 47; haut = H47
    def __call__(s, feld, r, k, *a): f = s.F.get(feld); return f(k, *a) if f else V47(feld, r, k, *a)
    F = dict(bein=bn(SCHW, SCHW2, 1., SCHW3), arm=a_(SCHW2, SCHW, 1.04, lambda k, s, E, H: [g(k, s, E, H) for g in (stulpe(SIL2, 1.16, .2, .8), oberarm(T, 1.04, .3, .75))]), kopf=lambda k: kapuze47(k, SCHW, HELL, T, 1.5, 1.05, 1.4),
             rumpf=lambda k: (wams47(k, SCHW2, SCHW, 1.05, LED2, False, None), spitzen47(k, T, 6, 1.06, l=.165, saum=SAUM), halstuch47(k, T, .34, 1, 1.14), messergurt(k, -1, LED2, 1.04), schulterstueck(k, SIL2, -1)), ruecken=lambda k: umhang47(k, SCHW, .34, .13, SAUM),
             klinge=lambda k, H: dolch(k, H, .46, .6, .066, ry=.35), schild=zweitdolch)
def p_schatten(k):
    """Schattenkugel: dunkelvioletter Kern, heller Glutring, Schweif nach −z"""
    k.cull = False; lat(k, [(.02, .098), (.062, .06), (.072, .02), (.056, -.02), (.034, -.09), (0, -.235)], [0x6a3fb0, 0x4a2a86, 0x4a2a86, 0x6a3fb0, 0x8d62d8], 8, cap=0x8d62d8, rx=PI / 2, m='v')
    for i in range(3): a = i / 3 * TAU; q = lambda r, z, w: (math.sin(a + w) * r, math.cos(a + w) * r, z); two(k, [q(.074, .045, -.35), q(.08, .035, .35), q(.05, -.1, .8), q(.012, -.2, 1.1)], [(0, 1, 2), (0, 2, 3)], VIO2, 'g')
# Garde der Spätzeit ohne Brustpanzer, sonst stechen die Kreuzriemen durch
V47G = Volk(47, H47, **{**{n: q for n, q in V47.__dict__.items() if n not in ('nr', 'haut')}, 'rumpf': {**V47.__dict__['rumpf'], 'sword_1': lambda k: (wams47(k, SCHW2, SCHW, 1.04, LED2), spitzen47(k, T, 6, 1.05, l=.15, saum=SAUM))}})
ALL = {n: U(sparsam(figur(V47, r), G47)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f47{'_1' if r.endswith('_1') else ''}"]} | {'u_f47': U(sparsam(figur(Assassine(), 'sword'), G47)), 'p_schatten': U(p_schatten)} | spaete(V47G, rabenhelm, SIL2, SIL, G47)
