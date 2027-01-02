"""Neuer Bildstil, besondere Orte auf den Karten: Ruinen, Große Mauer, Brücken, Staumauer, Zitadelle, Königsgräber, Himmelsinseln, Riese, letzte Stadt.
  Blender -b --factory-startup --python bannermark/blender/stilu_<datei>.py [-- nur=kw_*,kr_temple]      danach: node bannermark/tools/einsetzen.mjs bannermark/assets/raw/um/orte_<datei>.glb
Hier: gemeinsame Teile und Rahmen. Lage, Maße, Gelenke und Marken kommen aus den Bauplänen von damals (karten1.py …), denn Mauern, Stege und Bögen müssen auf den Zentimeter zusammenpassen;
gebaut wird mit den Teilen von stilbau/stilbaukit: wenige große Quader statt vieler kleiner, dicke Dachziegel, runde Polster statt Blattgewirr, ruhige kräftige Farben (umfaerben).
Stein bleibt unter .4 Sättigung (das Spiel lässt ihn dann glatt), Holz liegt über .5 (bekommt Maserung)."""
import sys, os, importlib, colorsys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import stilu_bauten as SB; from stilu_bauten import *; from stilu_bauten import oben, zwei, los; import stilbaukit as B, types; from stil import M_GOLD, M_BRONZE
srgb = lambda x: 12.92 * x if x <= .0031308 else 1.055 * x ** (1 / 2.4) - .055
def hsv(c): return colorsys.rgb_to_hsv(*(min(1, max(0, srgb(x))) for x in rgb(c)))
def aus(h, s, v): return tuple(SB.stil.bpy and __import__('kit').lin(x) for x in colorsys.hsv_to_rgb(h, min(1, max(0, s)), min(1, max(0, v))))
def umfaerben(c):
    """Alte Farbe → neue Farbwelt: Stein ruhiger und heller, Holz warm und satt, Laub und Tücher kräftig"""
    h, s, v = hsv(c); g = h * 360; r0 = rgb(c)
    if r0[0] == 0 or r0[2] == 0: return r0      # Farbmarke
    if 28 <= g < 51 and .55 <= s < .86 and v >= .69: return tuple(x * (v / (.85 if g > 36 else .79)) ** 1.4 for x in (M_GOLD if g > 36 else M_BRONZE))      # Gold und Bronze glänzen
    if v < .17: return aus(.07, .3, max(v, .13))
    if 97 <= g < 112 and s > .57: return r0      # Wiese in der Farbe des Spielbodens
    if 62 <= g < 175 and s > .2: return aus((g * .35 + 92 * .65) / 360 if g < 140 else h, max(s * 1.05, .5), .30 + v * .52)      # Laub
    if s < .17: return aus(h, s * .85, v if v > .86 else .66 + (v - .6) * .62) if v > .3 else rgb(c)      # grauer Stein, Schnee, Marmor
    if 18 <= g < 62 and (s < .4 and v > .5 or s < .27): return aus((g * .6 + 36 * .4) / 360, min(.34, s * 1.02), .76 + (v - .72) * .6)      # Kalk, Sandstein
    if s < .27 and v < .55: return aus(h, s * .55, v * 1.05)      # Basalt, dunkler Fels: fast grau, sonst läse ihn das Spiel als Holz
    if 12 <= g < 46 and v < .72 and s < .72: return aus((g * .5 + 27 * .5) / 360, max(.56, s), .34 + v * .42)      # Holz
    if (g < 22 or g > 345) and s > .4: return aus(h, min(.84, s * 1.12), min(.86, v * 1.1))      # Ziegel, rote Tücher
    if 185 <= g < 260 and s < .4: return aus(h, s * 1.1, .2 + v * .62)      # Schiefer
    return aus(h, min(1, s * 1.08), v)
class UKit(Kit):
    frei_ = 0
    def blob(s, c, p, d, sub=1, rough=.08, m='v', jit=None): return super().blob(c, p, d, 2 if sub == 1 and max(d) > .4 and min(d) > .2 else sub, min(rough, .11), m, .03 if jit is None else jit)
    def rock(s, c, p, d, n=13, ry=None): return super().rock(c, p, d, min(n, 9 if n < 12 else 11), ry)      # weniger Ecken: größere ruhige Flächen
    def add(s, V, F, c, m='v', M=None, light=(), jit=None):
        if s.frei_ or m != 'v': return super().add(V, F, c, m, M, light, jit)
        return super().add(V, F, umfaerben(c), m, M, light, None if jit is None else min(jit, .055))
SB.Kit = UKit
def frei(f):
    """Teil aus dem neuen Baukasten: Farben bleiben, wie sie sind"""
    def g(k, *a, **kw):
        k.frei_ += 1
        try: return f(k, *a, **kw)
        finally: k.frei_ -= 1
    g.__name__ = f.__name__; return g
U = umfaerben
cl = lambda x: max(0., min(1., x))
def pal_(k, L): a, b = k.pick(L), k.pick(L); return mix(a, b, k.R(.2, .8))
# ---------- Mauerwerk ----------
@frei
def stein_(k, c, x, y, z, w, h, t=.12, s=1, b=.035, lean=0.):
    """Großer Quader in einer Wand, breite helle Fase. Maße wie im alten karten1.stein"""
    c = U(c); a = w / 2; e = min(max(b * 2, .08), w * .2, h * .24); z += s * max(0, t - .085); t = min(t, .085)      # flache Schrägen: steile Fugen wären auf der Schattenseite schwarz
    f = lambda X, Y, Z: (x + X, y + Y, z + s * (Z - lean * Y)); V = [f(-a, 0, 0), f(a, 0, 0), f(a, h, 0), f(-a, h, 0), f(-a + e, e, t), f(a - e, e, t), f(a - e, h - e, t), f(-a + e, h - e, t)]; F = [(4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]; r = k.R(.95, 1.05)
    faces(k, V, F if s > 0 else [tuple(reversed(q)) for q in F], [tint(c, r), tint(c, r * .88), tint(c, r * 1.12), tint(c, r * 1.16), tint(c, r * 1.12)])
def lagen_(k, x0, x1, h, d, z=0, L=None, top=None, row=.26, wmin=.32, wmax=.58, b=.03, dick=.1):
    """Mauer aus großen Quadern in Lagen, vorn und hinten; top(x) = abgebrochene Krone. Gleiche Außenmaße wie karten1.courses"""
    L = L or (0xb0a88e, 0xc9c1a4, 0x948d78); n = max(1, round(h / (row * 1.5))); row = h / n; W = (wmin + wmax) * .8; m = max(1, round((x1 - x0) / W))
    for j in range(n):
        X = [x0] + [x0 + (x1 - x0) * (i + (0 if j % 2 else .5)) / m + k.R(-.06, .06) * W for i in range(1 if j % 2 else 0, m)] + [x1]
        for a, e in zip(X, X[1:]):
            q = (a + e) / 2; c = pal_(k, L)
            if e - a < .08 or (top and (j + .6) * row > top(q)): continue
            for s in (1, -1): stein_(k, c, q, j * row, z + s * (d / 2 - .1), e - a - .01, row - .008, dick + k.R(-.015, .025), s, b)
            if top and (j + 1.6) * row > top(q): k.box(c, (q, j * row, z), (e - a - .03, row + k.R(-.03, .05), d * .92), (0, k.R(-.03, .03), 0), b=.05)
def rund_(k, r, h, L, y=0., top=None, row=.34, w=.6, t=.12, taper=0.):
    """Rundmauer aus großen Quadern"""
    m = max(1, round(h / (row * 1.45))); row = h / m; n = max(8, round(TAU * r / (w * 1.35)))
    for j in range(m):
        q = r - taper * j / m; b = 2 * math.tan(PI / n) * (q + .02)
        for i in range(n):
            a = (i + (.5 if j % 2 else 0)) / n * TAU
            if top and (j + .7) * row > top(a): continue
            with k.at((0, y + j * row, 0), a): stein_(k, pal_(k, L), 0, 0, q - .1, b, row - .01, t + k.R(-.02, .02), 1, .035)
def zinnen_(k, r, y, n, L, s=.3, h=.34, skip=0.):
    for a in [(i + .5) / n * TAU for i in range(n)]:
        if k.R() >= skip: k.box(pal_(k, L), (math.sin(a) * r, y, math.cos(a) * r), (s * 1.45, h, s * 1.05), (0, a, 0), b=.045)
@frei
def mauerblock_(k, p, w, h, d, c=FELS, n=26, quoin=True, b=.03): c = U(c); mauer(k, p, w, h, d, max(3, round(n * .55)), c, quoin, 0., (tint(c, 1.14), tint(c, 1.07), tint(c, .86)), tint(c, 1.16))
@frei
def zinnenkranz_(k, w, d, y, c, p=(0, 0), n=None, s=.2, h=.2): zinnen(k, w, d, y, p, c=U(c), s=s * 1.35, h=h * 1.25, abst=.5, t=.16)
# ---------- Dächer ----------
STROH_ = D_STROH.neu(c=[0xe2c07a, 0xd6b26a, 0xeccb8a]); MOOS_ = D_GRAS
DECK = {'slate': D_SCHIEFER, 'tile': D_TON, 'thatch': STROH_, 'shingle': D_HOLZ, 'moss': MOOS_, 'plank': D_BOHLE, 'hide': D_LEDER, 'brick': D_TON}
def grob(D, l): q = min(.4, max(.17, l / 3.6)); return D.neu(br=q, la=q * 1.02, dick=min(D.dick, q * .3))
@frei
def dach_(k, kind, p, w, d, h, over=.22, ends=True, sag=0.):
    """Satteldach wie parts.roof (First entlang x), aus dicken Ziegeln"""
    Z = d / 2 + over; f0 = (d / 2) / Z; H = h / max(.3, 1 - (1 - f0) ** 1.15); D = DECK[kind]; l = math.hypot(d / 2, h)
    if kind in ('tile', 'slate', 'shingle'): D = grob(D, l)
    elif kind in ('thatch', 'moss'): D = D.neu(br=min(.42, max(.2, w / 6)), la=min(.42, max(.2, l / 3)))
    dach(k, p, w, d, H, 0, over, min(over, .2), sag=.04, giebel=None, fach=False, deck=D, kurve=1.15, rand=EICHE2 if w > 1 else None, first='stroh' if kind in ('thatch', 'moss') else EICHE2 if kind in ('shingle', 'plank') else 'ziegel')
def dachgrob_(k, kind, p, w, d, h, s=1.6, over=.24, ry=0, **kw):
    with k.at(p, ry): dach_(k, kind, (0, 0, 0), w, d, h, over)
def decke_zu(c, c2):
    h, s, v = hsv(c); g = h * 360
    if 36 < g < 60 and s > .35: return STROH_
    if 185 < g < 260: return D_SCHIEFER
    if 120 < g < 185: return D_KUPFER.neu(art='schindel', c=[0x5fa08c, 0x4f8f7c, 0x74b29c], unter=0x2a4a42)
    if (g < 22 or g > 345) and s > .4: return D_TON
    return D_HOLZ
@frei
def kegel_(k, c, c2, p, r, h, n=14, rows=5, t=.1, top=.0, hole=False, fine=1.8):
    """Kegeldach wie parts.conic"""
    m = 8 if r > .45 else 6; spitzdach(k, p, r * 1.02, h, n=m, ph=PI / m, spitze=False, deck=grob(decke_zu(c, c2), math.hypot(r, h))); hole or k.cone(tint(U(c), .8), (p[0], p[1] + h - .14, p[2]), .1, .3, 6)
@frei
def helm_(k, p, w, h, c=0x4c5a68, c2=0x67788a, rows=8, d=None):
    """Spitzhelm über einem Viereck wie karten3.spitz"""
    with k.at(p, 0, (1, 1, (d or w) / w)): spitzdach(k, (0, 0, 0), w / 2 * 1.06, h, n=4, spitze=False, deck=grob(decke_zu(c, c2), h * .8)); k.rod(GOLD, (0, h - .1, 0), (0, h + .36, 0), .03, 5, .5); k.ball(GOLD, (0, h + .06, 0), .075, 1)
@frei
def walm_(k, p, w, d, h, brk=0, c=0x5f7f78, c2=0x7fa096):
    """Geschwungenes Walmdach der Großen Mauer (w, d = halbe Traufmaße): glasierte Ziegel, goldene Spitze"""
    D = D_MOENCH.neu(c=[0x4f9488, 0x448478, 0x62a596], br=.36, la=.5, unter=0x274a44); over = .3; walmdach(k, p, 2 * w - 2 * over, 2 * d - 2 * over, h * 1.12, 0, over, D, 1.45, .26, 0x35655c, first=0x35655c); k.ball(GOLD, (p[0], p[1] + h + .12, p[2]), .13, 1)
# ---------- Öffnungen ----------
@frei
def fenster_(k, p, w=.2, h=.44, ry=0, c=0x1d1815, rahmen=None):
    """Rundbogenfenster: dunkle Öffnung, dicker heller Rahmen"""
    hell = hsv(c)[2] > .7; r = w / 2; y = h - r; A = [(r, 0)] + [(math.cos(a) * r, y + math.sin(a) * r) for a in [i / 6 * PI for i in range(7)]] + [(-r, 0)]
    with k.at(p, ry):
        faces(k, [(x, u, .03) for x, u in A], [tuple(range(len(A)))], [rgb(c if hell else 0x2c2622 if hsv(c)[1] < .35 else U(c))])
        if rahmen is not None or w > .2:
            q = U(rahmen if rahmen is not None else 0xcbbd9c); t = min(.1, w * .36 + .02); [rel(k, q, (s * (r + t * .45), -.02, 0), t, y + .02, .075, b=.012) for s in (1, -1)]; rel(k, tint(q, 1.06), (0, -.09, 0), w + t * 2.6, .085, .11, b=.015)
            for a in (.52, PI / 2, PI - .52): rel(k, tint(q, 1.05), (math.cos(a) * (r - .005), y + math.sin(a) * (r - .005), 0), (r + t) * 1.06, t * 1.05, .08, 0, a - PI / 2, b=.012)
@frei
def fensterchen_(k, p, ry=0, w=.28, h=.32, lit=True, sh=None, box=None, c=None, arch=False):
    """Fenster wie parts.window: leuchtet nur, wenn es das alte tat"""
    with k.at(p, ry):
        flach(k, GLUT if lit else 0x37454e, (0, 0, .03), w, h, m='g' if lit else 'v'); [rel(k, EICHE2, (s * (w / 2 + .025), -.03, 0), .075, h + .06, .06, b=.012) for s in (1, -1)]; rel(k, EICHE2, (0, h - .01, 0), w + .18, .085, .08, b=.015); rel(k, EICHE2, (0, -.09, 0), w + .18, .085, .1, b=.015); flach(k, EICHE2, (0, 0, .036), .035, h)
        if sh is not None: [rel(k, U(sh), (s * (w / 2 + .15), -.03, .0), .16, h + .05, .05, b=.012) for s in (1, -1)]
        if box: rel(k, EICHE2, (0, -.2, 0), w + .08, .12, .18, b=.015); bluehen(k, (0, -.07, .12), w, 3)
@frei
def tuer_(k, p, ry=0, w=.4, h=.66, kind='plank', c=None): tuer(k, p, w * 1.06, h * 1.08, ry, U(c) if c is not None else EICHE2, w > .3, False, (FELS2, FELS) if w > .34 else None)
# ---------- Fachwerk, Holz, Kram ----------
@frei
def fach_(k, p, w, h, d, inf=PUTZ, wood=None, n=3, diag=True, skirt=.16, back=True):
    c = U(inf); g, s, v = hsv(c); c = aus(g, min(s, .34), max(v, .88)) if v > .55 else c; fachwand(k, p, w, h, d, n, c, bool(diag), 2, EICHE); skirt and sockel(k, w + .08, d + .08, skirt + .06, p[1], (p[0], p[2]))
@frei
def block_(k, p, w, h, d, r=.085, c=None): wand_block(k, p, w, h, d, r=max(r, .105))
@frei
def kiste_(k, p, s=.26, ry=0, fill=None): kiste(k, p, s * 1.05, ry); fill is None or [k.ball(U(fill), (p[0] + a * s, p[1] + s * .88, p[2] + b * s), s * .22, 0) for a, b in ((-.2, .15), (.2, .1), (0, -.2))]
@frei
def fass_(k, p, s=1.): fass(k, p, s * .94)
@frei
def sack_(k, p, c=0xd2b98a, s=1.): sack(k, p, s, U(c))
@frei
def kamin_(k, p, h=.5, c=FELS, w=.24, pot=True): kamin(k, p, h, w * 1.15, U(c), (tint(U(c), 1.12), tint(U(c), .88))); k.smoke[-1][1] -= .1
@frei
def busch_(k, p, r=.3, n=3):
    """Strauch aus runden Polstern"""
    for i in range(max(2, n)): a = i * 2.4 + k.R(0, 1); q = r * (.0 if i == 0 else .62); e = r * (.95 if i == 0 else k.R(.55, .75)); k.blob(mix(BLATT, BLATT2, k.R(0, .55)), (p[0] + math.sin(a) * q, p[1] + e * .55, p[2] + math.cos(a) * q), (e, e * .82, e), 2 if e > .22 else 1, .05)
@frei
def moos_(k, L, c=None):
    for p, r in L: k.blob(mix(BLATT, BLATT2, k.R(0, .6)), p, (r * 1.1, r * .42, r * .95), 2 if r > .26 else 1, .05)
@frei
def ranke_(k, p, l, ry=0, n=5):
    """Ranke: große runde Blattpolster, nach unten kleiner"""
    with k.at(p, ry):
        m = max(2, round(l / .33)); x = 0
        for i in range(m): x += k.R(.05, .11) * (1 if i % 2 else -1); q = (.21 - .1 * i / m) * k.R(.8, 1.15); k.blob(mix(BLATT, BLATT2, k.R(0, .6)), (x, -l * (i + .5) / m, .02), (q, l / m * .8, q * .5), 1, .1)
@frei
def efeu_(k, p, w, h, ry=0, n=70):
    """Kletterefeu als Polster an der Wand"""
    with k.at(p, ry):
        m = max(3, round(w * h / .2)); m = min(m, max(4, n // 9))
        for i in range(m): v = ((i + .5) / m) ** .85; q = k.R(.17, .27) * (1.15 - v * .35); k.blob(mix(BLATT, BLATT2, .05 + .4 * v + k.R(0, .2)), ((k.R(-.5, .5) if i % 2 else k.R(-.2, .2)) * w * (1.05 - v * .6), v * h * .95, .02), (q, q * 1.05, q * .42), 1, .1)
def fackel_(k, p, h=.6): k.rod(EICHE2, p, (p[0], p[1] + h, p[2]), .035, 5); k.cyl(EISEN, (p[0], p[1] + h - .01, p[2]), .045, .09, 6, 1.6); k.ball(0xffa03a, (p[0], p[1] + h + .1, p[2]), .06, 0, m='g'); k.mark('fire', (p[0], p[1] + h + .06, p[2]))
@frei
def baum_(k, p, s=1., bluete=False):
    """Kleiner Baum: dicker Stamm, runde Kronenpolster; bluete = Kirsche"""
    with k.at(p, k.R(0, 6), s):
        k.tube(EICHE2, [(0, -.1, 0), (.06, .5, .03), (-.02, 1.0, .08), (.05, 1.5, .05)], [.19, .14, .11, .08], 7); A, C = (0xf09cc0, 0xfad0e2) if bluete else (BLATT, BLATT2)
        for a, r, y, d in ((0, 0, 1.95, .62), (.7, .46, 1.55, .48), (2.7, .48, 1.62, .46), (4.6, .46, 1.5, .5)): k.blob(mix(A, C, cl((y - 1.45) * 1.3 + k.R(0, .3))), (math.sin(a) * r, y, math.cos(a) * r), (d, d * .78, d), 2 if d > .47 else 1, .05)
HILF = {                                                                # Name → (Heimat im alten Bauplan, neues Teil)
    'stein': ('karten1', stein_), 'courses': ('karten1', lagen_), 'moss': ('karten1', moos_), 'vine': ('karten1', ranke_), 'pal': ('karten1', pal_), 'hiproof': ('karten1', walm_),
    'rund': ('karten3', rund_), 'zinnen': ('karten3', zinnen_), 'fenster': ('karten3', fenster_), 'spitz': ('karten3', helm_),
    'roof': ('parts', dach_), 'broof': ('common', dachgrob_), 'conic': ('parts', kegel_), 'window': ('parts', fensterchen_), 'door': ('parts', tuer_), 'frame': ('parts', fach_), 'logs': ('parts', block_), 'crate': ('parts', kiste_), 'barrel': ('parts', fass_), 'sack': ('parts', sack_), 'chimney': ('parts', kamin_), 'torch': ('parts', fackel_), 'masonry': ('common', mauerblock_), 'crenel': ('common', zinnenkranz_)}
ALT_MODULE = ('common', 'sea', 'karten1', 'karten3', 'karten4', 'karte_himmel', 'karte_riese', 'karte_stadt', 'lands_b')
def quelle(name, text):
    """Alten Bauplan laden, dabei einzelne Stellen im Text austauschen (alt → neu); jede Stelle muss vorkommen"""
    q = open(os.path.join(HERE, name + '.py')).read()
    for a, b in text: assert a in q, 'fehlt: ' + a; q = q.replace(a, b)
    m = types.ModuleType(name); m.__file__ = os.path.join(HERE, name + '.py'); sys.modules[name] = m; exec(compile(q, name, 'exec'), m.__dict__); return m
def plan(name, text=(), **neu):
    """Alter Bauplan mit den neuen Teilen: tauscht in allen alten Dateien die Hilfsteile aus, dazu in dieser Datei alles aus neu (Teil oder ganzes Modell)"""
    M = {}
    for n in ALT_MODULE:
        try: M[n] = quelle(n, text) if n == name and text else importlib.import_module(n)
        except Exception: n == name and traceback.print_exc()
    alt = {n: getattr(importlib.import_module(h), n) for n, (h, _) in HILF.items()}
    for m in M.values():
        for n, (h, t) in HILF.items():
            if m.__dict__.get(n) is alt[n]: m.__dict__[n] = t
    M[name].__dict__.update(neu); return M[name]
def auslassen(n): return n[:2] == 'a_' or n in ('u_mammut', 'u_bking', 'sk_vogel')
def satz(name, modell={}, teile={}, text=(), ohne=()):
    """Baut alle Modelle der Datei name.glb: modell = ganz neue, teile = ersetzte Hilfsteile, text = geänderte Stellen im Bauplan, ohne = bleiben, wie sie sind"""
    m = plan(name, text, **teile); arg = dict(a.split('=', 1) for a in sys.argv if '=' in a and not a.startswith('-')); nur = arg['nur'].split(',') if 'nur' in arg else None; A = {}
    for n, f in {**m.ALL, **modell}.items():
        if auslassen(n) or any(fnmatch.fnmatch(n, q) for q in ohne): continue
        def b(k, f=f, n=n):
            k.frei_ = 1 if n in modell else 0; k.aos = .52; f(k)
        b.stoff = 'rund'; A[n] = b
    los(A, 'orte_' + name, nur)
