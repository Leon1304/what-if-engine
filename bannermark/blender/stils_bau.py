# Vom Tabelleneintrag zum Schiff: kurze Aufrufe für Segel, Masten, Aufbauten. Die Einträge stehen in stils_krieg.py und stils_last.py, der Lauf in stils_alle.py, die Bauteile in stilskit.py.
# KRIEG[volk] und LAST[volk] (Lastschiff, das Truppenschiff ist dasselbe Schiff in groß mit zweitem Mast):
#   f = (Rumpfform, Abweichungen), c = Farben der Plankengänge von unten nach oben (T = Spielerfarbe, (a, b) im Wechsel), r = Reling, sp = (Heckspiegel, Bugspiegel), bug/heck = (Steven, {…}), sg = Segel, m = Mast, w = Wimpel (None = keiner), ru = Riemen, st = Stände der Schützen, tu = Türme, sc = Schildreihe, l = Ladung, x = alles Übrige, bau = ganz eigener Rumpf
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from stilskit import *; import stilskit as SS
LE, SW, RO, GE, WE, BL, GR, TU, VI, OC = LEINEN, 0x2a2422, 0xb5382c, 0xf0bf45, 0xf6f1e4, 0x2c4f8f, 0x4d7f3f, 0x2c8f86, 0x6a4a86, 0xc98a3a; GO, BR, KU = M_GOLD, M_BRONZE, M_KUPFER; TEER2 = 0x5a3a28; E1, E2, E3 = 0x8a5630, 0x9c6438, 0x75482a; K1, K2 = 0xb98a54, 0xa87846; WEID = 0x8d6b3c
# ---------- Segel nach Masthöhe: Anteil o oben, u unten
ohne = lambda s: {'zeichen': None} if getattr(s, 'zweiter', 0) else {}      # der zweite Mast der Truppenschiffe trägt kein Zeichen
def Ra(w=1.5, o=.89, u=.28, **kw): return lambda s: rah(s.k, w * (s.g if s.art != 'war' else 1) * (1.2 if s.art != 'war' else 1), s.H * o, s.H * u, **{'bauch': .3 * s.g, 'z': .07 if s.art == 'war' else .11 * s.g, **kw, **ohne(s)})
def La(l=2.5, steil=.66, u=.16, mast_=1., **kw): return lambda s: (lambda L: latein(s.k, L, s.H * mast_ - math.sin(steil) * L * .58, steil=steil, tief=s.H * u, **{**kw, **ohne(s)}))(min(l * s.g, s.H * mast_ / math.sin(steil) * .98))
def Lu(w=1.3, o=.82, u=.2, **kw): return lambda s: lug(s.k, w * s.g * (1.15 if s.art != 'war' else 1), s.H * o, s.H * u, **{'bauch': .16 * s.g, **kw, **ohne(s)})
def Kr(w=1.4, o=.98, u=.14, **kw): return lambda s: krebs(s.k, s.H * o, w * s.g, s.H * u, **{**kw, **ohne(s)})
def Fl(w=1.9, o=.86, u=.26, **kw): return lambda s: fluegel(s.k, w * s.g, s.H * o, s.H * u, **{**kw, **ohne(s)})
def zl(dz, f, sc=.75, r=.045, c=EICHE, tief=0., frei=True, H=None, wi=True):
    """Weiterer Mast dahinter, dz zum ersten Mast"""
    def g(s):
        with s.k.at((0, tief, dz), 0, sc): mast(s.k, (H or 1) * s.H * (.97 if frei else .7), r, c); f(s)
    return g
def bau(name, S):
    """Ein Schiff aus seinem Eintrag"""
    def g(k):
        s = Schiff(k, name); war = s.art == 'war'
        if 'bau' in S: S['bau'](s, k); h = getattr(s, 'h', None)
        else:
            fm, kw = S['f']; h = s.form(fm, **kw); rumpf(k, h, S['c'], S.get('r', EICHE), S.get('d', DECK), S.get('i'), S.get('sp', (None, None)))
            sk = s.g if not war else 1.
            for e, q in ((1, S.get('bug')), (-1, S.get('heck'))):
                if q: a = dict(q[1]); a['s'] = a.get('s', .4) * (1. if war else .5 + .5 * sk); 'gr' in a and a.update(gr=a['gr'] * sk); steven(k, h, e, q[0], a.pop('c', S.get('r', EICHE)), a.pop('c2', GO), **a)
            S.get('ruder', 'seite') and ruder(k, h, S.get('ruder', 'seite'))
        if (war or 'st' in S) and h and S.get('st', 1) is not None:
            for x, y, z in s.mann:
                if y < s.yd + .04: continue
                if abs(z) < 1.1 and y > .5:
                    t = {'w': .5, 'l': .5, **S.get('tu', {})}; turm(k, (x, s.yd, z), t.pop('w'), t.pop('l'), y - s.yd, **t)
                else:
                    a = {'rand': S.get('r', EICHE) if S.get('r') != T else E1, **S.get('st', {}), **S.get('stv' if z > 0 else 'sth', {})}; z0, z1 = (max(z - .33, .85), min(z + .4, h.z(.93))) if z > 0 else (max(z - .5 * s.g, h.z(-.985)), min(z + .33 * s.g, -.9)); plattform(k, h, z0, z1, y, **a)
        if S.get('ru'): q = dict(S['ru']); q['ab'] = q.get('ab', .34) * s.g; riemen(k, s.D, **q)
        if S.get('sc'): q = dict(S['sc']); a, b, n = q.pop('z'); schildreihe(k, h, strecke(h, a, b, n), **q)
        if s.m and S.get('sg') is not None:
            with s.mast():
                m = {'H': .97, 'r': .05, **S.get('m', {})}; H = m.pop('H') * s.H; mast(k, H, m.pop('r') * (1 if war else 1.15 * s.g), m.pop('c', EICHE), **m); [f(s) for f in S['sg']]
                if s.art == 'troop' and S.get('zweit', 1): s.zweiter = 1; zl(S.get('zdz', -1.75), S['sg'][0], S.get('zsc', .74))(s)
                w = S.get('w', {}); w is not None and wimpel(k, H, **{'l': .55 * s.g, 'w': .17 * s.g, **w})
                S.get('t', 1) and [tau(k, (0, H * .9, 0), (q * (s.px - .03), s.yd + (h.bord if h else .1) - s.m[1], -.55 * s.g)) for q in (1, -1)]
        for a, x, z, *q in S.get('l', ()):      # Ladung bleibt innerhalb der Bordwand
            q = (q[0] if q else 1.) * (1.15 if s.g > 1 else 1.); z = h.z(min(z, .7)); r = .12 * q; w = max(0, min(h.x(z - r, h.yd), h.x(z + r, h.yd)) - .05 - r); LADUNG[a](k, (max(-w, min(w, x * s.px / .76)), h.yd, z), q)
        if S.get('x'): S['x'](s, k, h)
    return g

def dorn(k, P, c=EISEN, h=.1): [dreh(k, c, [(.028, 0), (0, h)], 4, p=p) for p in P]
def spiegelzier(name, c, r=.2, y=.2, d=.02): return lambda s, k, h: zeichen(k, name, c, r * (s.g if s.art != 'war' else 1), (0, h.sy(-1) - y * s.g, h.p(-1, .8)[2] - d), PI, .02)
def alle(*F): return lambda s, k, h: [f(s, k, h) for f in F]
def heckflagge(w=.5, l=.34, H=.55, **kw): return lambda s, k, h: flagge(k, (0, h.sy(-1), h.z(-1) + .05), w * s.g, l * s.g, H * s.g, **kw)
def kanonen(Z_, y=.2, **kw): return lambda s, k, h: breitseite(k, h, Z_, y, **{'l': .26, 'r': .05, **kw})
def dach_heck(**kw):      # Haus oder Sonnendach am Heck der Lastschiffe
    def g(s, k, h):
        a = {'w': 1.05, 'l': .8, 'h': .5, 't': -.78, **kw}; z = h.z(a.pop('t')); q = s.g; haus(k, (0, s.yd, z), min(a.pop('w') * s.px / .76, 2 * h.x(z) - .12), a.pop('l') * q, a.pop('h') * q, dh=a.pop('dh', .26) * q, **a)
    return g
# ---------- ganze Rümpfe und große Aufbauten, die mehrere Einträge nutzen
def flach(s, z0, z1, w, bord=.1): s.h = Flaeche(s.yd, w, z0, z1, bord=bord, sv=0., sh=0., kiel=.3, rv=0, rh=0); return s.h
def doppel(s, k, x0, B, c, r, z=(-1.35, 1.35), deck=DECK, form='einbaum', y=None, za=.3, zb=.35, w=None, sv=.2, sh=.24, bug='hoch', heck='hoch', st_=.3, **kw):
    """Zwei Rümpfe unter einer Plattform; die Plattform liegt auf Deckhöhe"""
    yd = (s.mann[0][1] if s.art == 'war' else s.yd) if y is None else y; w = w or x0 + B * .9; [boot(k, q * x0, B, s.lo[2] + za, s.hi[2] - zb, yd - .2, c, r, form, bug, heck, s=st_, deck_an=False, bord=.1, sv=sv, sh=sh, **kw) for q in (1, -1)]; [balken(k, E3, (-w, yd - .1, lerp(*z, t)), (w, yd - .1, lerp(*z, t)), .08) for t in (.08, .5, .92)]; deckplatte(k, w, *z, yd, 9 if s.art == 'war' else 11, deck, r if r != T else E1); flach(s, *z, w); s.h.yd = yd
def ausleger(s, k, c, r, fig):
    """Schmaler Einbaum, Ausleger auf der rechten Seite"""
    h = s.form('einbaum', .25, .3, bord=.13, sv=.14, sh=.2); rumpf(k, h, c, r); steven(k, h, 1, 'stumpf', r, s=.05); steven(k, h, -1, 'hoch', r, s=.24, c2=GE); X = -.86; rohr(k, K1, [(X, .1, -1.3, .02, .03), (X, -.02, -1.1, .07, .07), (X, -.04, 0, .085, .085), (X, -.02, 1.1, .07, .07), (X, .12, 1.35, .02, .03)], 8, 2); [rohr(k, 0x6a4a2c, [(.3, .42, z, .025, .025), (-.3, .47, z, .028, .028), (-.7, .3, z, .025, .025), (X, .02, z, .022, .022)], 6, 2) for z in (-.75, .75)]
    if fig == 'kaiman': tier(k, 'krokodil', 0x4f7a3a, .2, (0, .58, 2.2), WE, 0xffd050); rohr(k, 0x4f7a3a, [(0, .2, 1.8, .1, .1), (0, .52, 2.12, .12, .12)], 8, 1, up=(1, 0, 0))
def atakebune(s, k, h):
    """Kastenfestung: Brustwehr mit Schießscharten rundum, obenauf ein kleiner Turm mit geschwungenem Dach"""
    for q in (1, -1):
        for i in range(8): z = -1.45 + i * .385; a = h.x(z) + .05; b = h.x(z + .385) + .05; balken(k, (WE, T)[i % 2], (q * a, h.yd + .28, z + .01), (q * b, h.yd + .28, z + .375), .05, .34, mt((WE, T)[i % 2]), fase=0, up=(0, 1, 0)); balken(k, SW, (q * (a + b) / 2, h.yd + .3, z + .15), (q * (a + b) / 2, h.yd + .3, z + .24), .065, .09, fase=0, up=(0, 1, 0))
        balken(k, SW, (q * (h.x(-1.45) + .05), .71, -1.45), (q * (h.x(0) + .05), .71, 0), .09, .05); balken(k, SW, (q * (h.x(0) + .05), .71, 0), (q * (h.x(1.63) + .05), .71, 1.63), .09, .05)
    w = h.x(1.63) + .04; [balken(k, T if i % 2 else WE, (x, .53, 1.63), (x + w / 2 - .01, .53, 1.63), .05, .34, 't' if i % 2 else 'v', fase=0, up=(0, 1, 0)) for i, x in enumerate((-w, -w / 2, 0, w / 2))]; balken(k, SW, (-w, .71, 1.63), (w, .71, 1.63), .09, .05)
    plattform(k, h, 1.3, 1.58, .41, holz_=SW); plattform(k, h, -2., -1.45, .42, holz_=SW, rand=SW); haus(k, (0, .25, -.72), .78, .8, .55, WE, 'pagode', .42, (T,), SW, .17, fenster=2, pf=SW); [flagge(k, (q * .42, .42, -1.75), .24, .2 + .28, .95, (T, WE), 'saum', ry=PI, c=SW, nx=2) for q in (1, -1)]
def schildkroete(s, k, h):
    """Gewölbtes Panzerdach mit Dornen, in der Mitte ein Laufgang für die Mannschaft"""
    y0, y1 = .52, .72; n = 9; Zs = [-1.75 + i * 3.4 / n for i in range(n + 1)]; farbe = (T, tint(T, .86)); Q = [(1.04, 0), (.9, .6), (.56, .92), (.3, 1)]
    for q in (1, -1):
        for i in range(n):
            for j in range(3):
                P = lambda z, a: (q * (h.x(z) + .03) * a[0], h.o(z) + (y1 - h.o(z)) * a[1] if h.o(z) < y1 else h.o(z) + .02 * a[1], z); c = (T, 0x6a7686, T)[j] if (i + j) % 2 else 0x5a6674; V = [P(Zs[i], Q[j]), P(Zs[i + 1], Q[j]), P(Zs[i + 1], Q[j + 1]), P(Zs[i], Q[j + 1])]; faces(k, V, [(0, 1, 2, 3) if q < 0 else (3, 2, 1, 0)], [rgb(c)], mt(c))
                if (i + j) % 2: m = [sum(v[a] for v in V) / 4 for a in range(3)]; dreh(k, 0xc3ccd6, [(.03, -.01), (0, .13)], 4, p=m, r=(0, 0, -q * (1.1 - j * .4)))
    for i in range(n): a, b = Zs[i], Zs[i + 1]; w0, w1 = h.x(a) * .31, h.x(b) * .31; faces(k, [(-w0, y1, a), (-w1, y1, b), (w1, y1, b), (w0, y1, a)], [(0, 1, 2, 3)], [tint(DECK[i % 3], .95)])
    [balken(k, SW, (q * h.x(Zs[i]) * .31, y1 + .01, Zs[i]), (q * h.x(Zs[i + 1]) * .31, y1 + .01, Zs[i + 1]), .04, fase=0) for q in (1, -1) for i in range(0, n)]
    for z, e in ((Zs[0], -1), (Zs[-1], 1)): O = [(q * (h.x(z) + .03) * a, h.o(z) + max(.02, y1 - h.o(z)) * b) for q, L in ((-1, Q), (1, Q[::-1])) for a, b in L]; faces(k, [(x, y, z) for x, y in O], [tuple(range(len(O)))[::-1] if e > 0 else tuple(range(len(O)))], [rgb(RO)])
    breitseite(k, h, (-.95, -.35, .25, .85), .3, l=.16, r=.045, c=EISEN2, rahmen=GE); [flagge(k, (0, h.sy(-1), -1.9), .42, .32, .8, (T, RO), 'saum')]
def jurte_(k, p, r, c=WE, b=RO): [dreh(k, q, P, 12, m, p=p) for q, P, m in ((c, [(r, 0), (r, r * .42)], 'v'), (T, [(r * 1.01, r * .42), (r * 1.01, r * .74)], 't'), ([c, c, 0x6a4630], [(r, r * .74), (r * 1.06, r * .84), (r * .3, r * 1.35), (0, r * 1.4)], 'v'))]; k.box(b, (p[0], p[1], p[2] + r * .98), (r * .5, r * .7, .03), b=0)
def laterne_rot(k, p, c=RO): x, y, z = p; walze(k, SW, p, (x, y + .2, z), .014, n=4); kugel(k, c, (x, y + .26, z), (.08, .1, .08), 8, 'g' if c != T else 't'); ring(k, GO, (x, y + .35, z), (0, 1, 0), .05, .025, .01, 7)
def tonkrieger(k, p, c=0xb06a42): x, y, z = p; dreh(k, [tint(c, .85), c, c, tint(c, 1.1)], [(.1, 0), (.08, .2), (.1, .38), (.05, .46), (0, .47)], 8, p=p); kugel(k, tint(c, 1.15), (x, y + .53, z), (.062, .075, .065), 8); knauf(k, c, (x + .02, y + .62, z), .04); walze(k, E1, (x + .11, y, z + .06), (x + .11, y + .8, z + .06), .013, n=4); dreh(k, BR, [(.025, 0), (0, .12)], 4, p=(x + .11, y + .8, z + .06))
def buendelrolle(k, h, q, c=SCHILF[1]):
    """Schilfbündel an der Bordwand (Tschaiken)"""
    P = [(q * (h.x(z, .34) + .1), .34 + .06 * abs(z / 1.6) ** 2, z, .1 if abs(z) < 1.5 else .04, .1 if abs(z) < 1.5 else .04) for z in (-1.6, -1.35, -.8, -.25, .25, .8, 1.3, 1.55)]; rohr(k, c, P, 9, 1, up=(0, 1, 0)); [ring(k, T, (p[0], p[1], p[2]), (0, 0, 1), .112, .07, .09, 9, 't') for p in P[1:-1]]
def drachenstandarte(k, p):
    """Dakischer Draco: Wolfskopf aus Bronze mit Windsack in Spielerfarbe"""
    x, y, z = p; walze(k, E1, p, (x, y + 1.05, z), .018, n=5); tier(k, 'wolf', BR, .1, (x, y + 1.1, z + .1), LE, RO); rohr(k, T, [(x, y + 1.1, z, .07, .07), (x + .05, y + 1.14, z - .2, .07, .07), (x - .04, y + 1.08, z - .42, .05, .05), (x + .04, y + 1.13, z - .62, .01, .01)], 8, 2, 't')
def galeasse(s, k, h):
    """Runde Geschützbastion am Bug, Kanonen an den Seiten, Heckkastell mit Zelt"""
    yd = h.yd; plattform(k, h, 1.0, 1.45, .7, 0., 'bretter', E1, rand=GO)
    for c, P, m in ((RO, [(.6, .34), (.66, .6)], 'v'), (T, [(.66, .6), (.66, .84)], 't'), (GO, [(.67, .84), (.67, .9), (.6, .9), (.6, .72)], 'v'), (DECK[0], [(.6, .71), (0, .71)], 'v')): dreh(k, c, P, 14, m, p=(0, 0, 1.55), s=(1, 1, .95))
    [geschuetz(k, (math.sin(a) * .62, .58, 1.55 + math.cos(a) * .6), a, l=.34, r=.06, c=BR, rahmen=GE) for a in (-1.2, -.6, 0, .6, 1.2)]; breitseite(k, h, (-1.0, -.4, .2), .34, l=.3, r=.055, c=BR, luke=GE)
    plattform(k, h, -2.2, -1.25, .8, .2, 'bretter', RO, rand=GO); haus(k, (0, .8, -1.86), .8, .62, .5, form='tonne', dh=.3, farben=(T, GE), offen=True, pf=GO, rand=GO); zeichen(k, 'loewe', GE, .24, (0, .72, h.p(-1, .9)[2] - .05), PI, .02); plattform(k, h, -.18, .18, .51, rand=E1)
def verband(s, k, h):
    """Zwei kleine Boote längsseits"""
    for q in (1, -1): b = boot(k, q * .98, .2, -1.15 + .2 * q, 1.0 + .2 * q, .08, [TEER, E1, E2, E1, T, E3], E3, 'einbaum', 'gerade', 'gerade', s=.14, bord=.1, r=.035); [buendelteil(k, q * .98 + e * .24, -.85 + .2 * q, .75 + .2 * q) for e in (q,)]; [k.box(K1, (q * .98, .1, z + .2 * q), (.3, .04, .12), b=0) for z in (-.5, .1, .6)]; tau(k, (q * .45, .36, 1.1), (q * .9, .24, 1.15 + .2 * q))
def buendelteil(k, x, a, b, y=.13, r=.07): rohr(k, SCHILF[1], [(x, y + .04, a, r * .4, r * .4), (x, y, a + .2, r, r), (x, y, b - .2, r, r), (x, y + .04, b, r * .4, r * .4)], 7, 1, up=(0, 1, 0)); [ring(k, T, (x, y, lerp(a, b, t)), (0, 0, 1), r * 1.13, .05, r * .9, 7, 't') for t in (.3, .7)]
def zweige(k, P, c=(0x6f9a4a, 0x86b25a), r=.13): [(kugel(k, c[i % 2], p, (r, r * .8, r), 7), knauf(k, tint(c[(i + 1) % 2], 1.15), (p[0] + r * .6, p[1] + r * .3, p[2] + r * .4), r * .5)) for i, p in enumerate(P)]
def wurzel(s, k, h):
    """Gewachsener Rumpf: Wurzelstränge, die vorn in einem Geweih aus Ästen auslaufen"""
    for q in (1, -1): rohr(k, 0x6e4a2c, [(*h.p(-1, .8, .03, q), .03, .03), *[(*h.p(t, .6 + .2 * math.sin(t * 4 + q), .04, q), .045, .05) for t in (-.7, -.35, 0, .35, .7)], (q * .05, h.sy(1) + .1, h.z(1) + .1, .05, .05), (q * .16, h.sy(1) + .42, h.z(1) + .2, .03, .03), (q * .32, h.sy(1) + .62, h.z(1) + .12, .01, .01)], 6, 2, up=(0, 1, 0)); rohr(k, 0x6e4a2c, [(q * .1, h.sy(1) + .25, h.z(1) + .16, .03, .03), (q * .14, h.sy(1) + .45, h.z(1) + .42, .008, .008)], 5, 1)
    zweige(k, [(.34, 1.02 + .05, h.z(1) + .1), (-.34, 1.05, h.z(1) + .1), (.14, .9, h.z(1) + .4)], r=.09); zweige(k, [(q * (h.x(z) + .06), h.o(z) + .03, z) for q, z in ((1, -1.1), (1, .3), (-1, -.4), (-1, .9), (1, .95))], r=.1); [knauf(k, T, (q * (h.x(z) + .1), h.o(z) + .1, z), .05, 't') for q, z in ((1, -1.0), (1, .4), (-1, -.3), (-1, 1.), (1, 1.05))]
def wal(s, k):
    """Zahmer Wal mit Panzerplatten und Turm; die Schwanzflosse ist das Teil oarL/oarR"""
    c, b = 0x5f8fa8, 0xd9e6e8; P = [(-2.0, .06, .09, .1), (-1.7, .05, .2, .2), (-1.1, .02, .42, .36), (-.4, 0., .55, .44), (.4, 0., .58, .46), (1.1, .02, .54, .43), (1.7, .04, .42, .34), (2.1, .04, .26, .22), (2.3, .03, .08, .08)]; rohr(k, c, [(0, y, z, r, h) for z, y, r, h in P], 16, 1, up=(0, 1, 0)); rohr(k, b, [(0, y - h * .3, z, r * .9, h * .78) for z, y, r, h in P[2:-1]], 12, 1, up=(0, 1, 0))
    for z, r, h in ((-.95, .47, .39), (-.45, .56, .45), (.05, .58, .47), (.55, .59, .48), (1.02, .56, .45)):      # Plattengurte
        n = 8; A = [-.5 * PI + PI * i / n for i in range(n + 1)]; m = T if z in (-.95, .05, 1.02) else LE; V = [(math.sin(a) * r * 1.06, .01 + math.cos(a) * h * 1.06, z + d) for d in (-.2, .2) for a in A]; faces(k, V, [(i, n + 1 + i, n + 2 + i, i + 1) for i in range(n)], [rgb(m)] * n, mt(m)); [rohr(k, GO, [(math.sin(a) * r * 1.06, .01 + math.cos(a) * h * 1.06, z + d, .022, .022) for a in A[::2]], 5, 1, up=(0, 0, 1)) for d in (-.2, .2)]
    dreh(k, [LE, WE], [(.1, 0), (.06, .3), (0, .62)], 8, p=(0, .1, 2.16), r=(PI / 2 - .12, 0, 0)); [(kugel(k, WE, (q * .4, .2, 1.72), (.05, .07, .07), 8), knauf(k, 0x12202a, (q * .445, .2, 1.74), .035)) for q in (1, -1)]; [rohr(k, c, [(q * .5, -.1, .95, .05, .16), (q * .85, -.18, .8, .04, .15), (q * 1.1, -.12, .55, .01, .05)], 7, 2, up=(0, 0, 1)) for q in (1, -1)]
    k.box(E1, (0, .4, 0), (.72, .28, 1.5), b=0); turm(k, (0, .5, .08), .66, .66, .8, c=T, rand=GO, art='zinnen', holz_=K2); [plattformchen(k, z, .62, .62, .6) for z in (1.0, -.98)]; [zeichen(k, 'dreizack', GE, .17, (q * .335, .86, .08), q * PI / 2, .02) for q in (1, -1)]
    for nm, q in (('oarL', 1), ('oarR', -1)):
        with k.part(nm, tuple(s.D['teile'][nm])): rohr(k, c, [(-q * .03, -.02, .18, .05, .05), (q * .12, .05, .0, .05, .14), (q * .42, .16, -.18, .035, .14), (q * .66, .24, -.36, .008, .03)], 7, 2, up=(0, 0, 1))
def plattformchen(k, z, y, w, l, c=T): k.box(DECK[0], (0, y - .05, z), (w, .05, l), b=0); [balken(k, E1, (q * w / 2, y, z + e * l / 2), (q * w / 2, y + .2, z + e * l / 2), .035, fase=0) for q in (1, -1) for e in (1, -1)]; [balken(k, c, (q * w / 2, y + .13, z - l / 2), (q * w / 2, y + .13, z + l / 2), .03, .12, mt(c), fase=0, up=(0, 1, 0)) for q in (1, -1)]; [walze(k, E3, (q * w * .4, y - .3, z), (q * w * .4, y - .04, z), .03, n=5) for q in (1, -1)]
def ballon(s, k):
    """Fesselballon über dem Heck, hängt am Teil fessel"""
    with k.part('fessel', tuple(s.D['teile']['fessel'])):
        H = s.hi[1] - s.D['teile']['fessel'][1]; r = .74; y = H - r * 1.08; P = [(math.sin(a) * r * (1 if a > .9 else 1), y - math.cos(a) * r * 1.08) for a in [PI * i / 8 for i in range(9)]]; P[0] = (.14, y - r * 1.16); n = 12
        for i in range(n):
            a, b = i / n * TAU, (i + 1) / n * TAU; c = T if i % 2 else LE; V = [(math.sin(a) * R, Y, math.cos(a) * R) for R, Y in P[:-1]] + [(math.sin(b) * R, Y, math.cos(b) * R) for R, Y in P[:-1]] + [(0, P[-1][1], 0)]; m = 8; faces(k, V, [(j, m + j, m + j + 1, j + 1) for j in range(m - 1)] + [(m - 1, 2 * m - 1, 2 * m)], [tint(c, .9 + .03 * j) for j in range(m)], mt(c))
        dreh(k, [0xc39a5c, tint(0xc39a5c, 1.2), E1], [(.17, .55), (.23, .8), (.2, .8), (.18, .6)], 10); [tau(k, (math.sin(a) * .21, .8, math.cos(a) * .21), (math.sin(a) * .52, y - r * .68, math.cos(a) * .52)) for a in [i / 6 * TAU for i in range(6)]]; kugel(k, 0xffa040, (0, .98, 0), (.06, .1, .06), 6, 'g'); tau(k, (0, 0, 0), (0, .56, 0), .018); dreh(k, [GE], [(r * 1.015, y - .06), (r * 1.015, y + .06)], 14)
def dampfer(s, k, h, zier='zahnrad', c=ROTH):
    """Schaufelräder in Radkästen und ein Schlot"""
    for nm, q in (('wheel0', 1), ('wheel1', -1)):
        px, py, pz = s.D['teile'][nm]; rad_(k, nm, (px, py, pz), .5, 8, .26, c); radkasten(k, q, (q * (h.x(pz) + .02), py, pz), .56, abs(px) - h.x(pz) + .17, T, BR, 8)
def kessel(k, p, r=.26, l=.8, c=KU): x, y, z = p; walze(k, c, (x, y + r, z - l / 2), (x, y + r, z + l / 2), r, n=12, mitte=EISEN2); [ring(k, EISEN2, (x, y + r, z + d * l), (0, 0, 1), r * 1.06, .05, r * .9, 12) for d in (-.4, 0, .4)]; kugel(k, BR, (x, y + 2 * r, z + l * .2), (.1, .12, .1), 8); k.box(0xff8a30, (x, y + r * .5, z + l / 2 + .01), (r * .8, r * .6, .03), b=0, m='g'); [k.box(EISEN2, (x + d * r, y, z), (.06, r * .9, l * .9), b=0) for d in (-.8, .8)]
def kasematte(s, k, h):
    """Schräge Panzerwände in Spielerfarbe und Eisen, oben ein Laufdeck"""
    Zs = [-1.15, -.6, -.05, .5, 1.02]; n = 4
    for q in (1, -1):
        for i in range(n):
            a, b = Zs[i], Zs[i + 1]; A = lambda z, f: (q * lerp(h.x(z) + .0, .3, f), lerp(h.o(z) - .04, .92, f), z); c = T if i % 2 == 0 else 0x76828f; faces(k, [A(a, 0), A(b, 0), A(b, 1), A(a, 1)], [(0, 1, 2, 3) if q < 0 else (3, 2, 1, 0)], [rgb(c)], mt(c)); balken(k, BR, A(a, 0), A(a, 1), .05, mt(BR) and None, fase=0)
        balken(k, BR, (q * .3, .93, Zs[0]), (q * .3, .93, Zs[-1]), .07, fase=0); [geschuetz(k, (q * .5, .6, z), q * PI / 2, l=.26, r=.055, c=EISEN2, rahmen=BR) for z in (-.32, .78)]
    for z, e in ((Zs[0], -1), (Zs[-1], 1)): w = h.x(z); O = [(-w, h.o(z) - .04), (w, h.o(z) - .04), (.3, .92), (-.3, .92)]; faces(k, [(x, y, z) for x, y in O], [(0, 1, 2, 3) if e > 0 else (3, 2, 1, 0)], [rgb(0x6c7886)]); k.box(0x1d1713, (0, .3, z + e * .005), (.2, .36, .03), b=0)
    faces(k, [(-.3, .92, Zs[0]), (.3, .92, Zs[0]), (.3, .92, Zs[-1]), (-.3, .92, Zs[-1])], [(3, 2, 1, 0)], [rgb(0x5d6874)])
def korbboot(s, k, r, y, flecht=(0x9c7440, 0xb58a50, 0x86602f), bauch=1.08, pech=True):
    """Kreisrundes Korbboot aus Schilf und Pech"""
    f = flecht; dreh(k, [0x2c2622, 0x342c26, f[0], f[1], f[0]], [(r * .5, -.36), (r * .9, -.16), (r * bauch, y * .35), (r * bauch, y * .75), (r * 1.02, y + .08), (r, y + .18)], 20); dreh(k, T, [(r * bauch * 1.01, y * .42), (r * bauch * 1.01, y * .72)], 20, 't'); dreh(k, [f[1], f[2]], [(r, y + .17), (r * .92, y + .17), (r * .9, y)], 20); dreh(k, [DECK[1], DECK[0]], [(r * .92, y), (r * .5, y), (0, y)], 20); ring(k, E3, (0, y + .18, 0), (0, 1, 0), r * 1.07, .09, r * .9, 20); [balken(k, tint(E1, .8), (-math.sqrt(r * r * .8 - x * x), y + .006, x), (math.sqrt(r * r * .8 - x * x), y + .006, x), .02, .012, fase=0) for x in (-r * .6, -r * .3, 0, r * .3, r * .6)]
    for i in range(10): a = i / 10 * TAU; rohr(k, E3, [(math.sin(a) * r * 1.03, y + .16, math.cos(a) * r * 1.03, .022, .022), (math.sin(a) * r * bauch * 1.03, y * .5, math.cos(a) * r * bauch * 1.03, .022, .022), (math.sin(a) * r * .95, -.12, math.cos(a) * r * .95, .022, .022)], 4, 1)
    flach(s, -r, r, r, .18)
def hautboot(s, k, h, c=(0xc9a06a, 0xa87c4c, 0xdcb884)):
    """Yakhäute über einem Weidengestell: Rippen innen und außen, geflickte Häute"""
    for z in [-1.4 + i * .4 for i in range(8)]:
        for q in (1, -1): t = h.t(z); rohr(k, WEID, [(*h.p(t, r, .012, q), .02, .02) for r in (1, .7, .45, .3)], 5, 1, up=(0, 0, 1))
    [(balken(k, WEID, (q * h.x(z), h.o(z), z), (0, h.o(z) + .03, z), .035, fase=0)) for q in (1, -1) for z in (-.9, .9)]
def doppelrumpf(s, k):
    """Polynesisches Reiseboot: zwei schlanke Rümpfe mit hohen Steven, Deck und Hütte"""
    [(boot(k, q * .5, .17, s.lo[2] + .18, s.hi[2] - .18, .2, [SW, 0x6a3a24, 0x6a3a24, T, LE], 0x6a3a24, 'einbaum', 'sichel', 'hoch', s=.34, hs=.56, deck_an=False, bord=.16, sv=.22, sh=.3), ) for q in (1, -1)]; [balken(k, E3, (-.72, .36, z), (.72, .36, z), .07) for z in (-1.3, -.5, .4, 1.3)]; deckplatte(k, .58, -1.65, 1.45, .44, 10, (0xc9a25c, 0xb88d48, 0xd6b36e), E3); flach(s, -1.65, 1.45, .58); s.h.yd = .44
def schlot_teil(s, k, r=.13, **kw):
    with k.part('schlot', tuple(s.D['teile']['schlot'])): H = (1.15 if s.art == 'war' else 1.0 * s.g); schlot(k, H, r * (1 if s.art == 'war' else s.g), **kw)
    p = s.D['teile']['schlot']; s.D.get('rauch') and k.mark('smoke', (p[0], p[1] + H + .05, p[2]))
def drachenschiff(s, k, h):
    """Der ganze Bug ist ein Drachenkopf mit Feuerrohr im Maul, am Heck ein gezackter Schweif, Zackenkamm und Schuppen an der Bordwand"""
    c = 0xa83a2c; z = h.z(1); y = h.sy(1); rohr(k, c, [(0, y - .3, z - .25, .16, .2), (0, y - .05, z + .0, .18, .22), (0, y + .2, z + .18, .17, .18), (0, y + .3, z + .32, .15, .15)], 10, 2, up=(1, 0, 0)); tier(k, 'drache', c, .27, (0, y + .36, z + .42), GO, 0xffc040); rohr(k, BR, [(0, y + .2, z + .6, .05, .05), (0, y + .18, z + .86, .05, .05), (0, y + .18, z + .9, .07, .07)], 8, 1, up=(1, 0, 0)); kugel(k, 0xffa040, (0, y + .18, z + .92), .045, 6, 'g')
    z = h.z(-1); y = h.sy(-1); P = [(0, y - .2, z + .1, .13, .13), (0, y + .15, z - .05, .11, .11), (0, y + .5, z + .0, .08, .08), (0, y + .78, z + .16, .05, .05), (0, y + .84, z + .34, .02, .02)]; rohr(k, c, P, 9, 2, up=(1, 0, 0)); [platte(k, T, [(-.1, 0), (.1, 0), (0, .2)], .04, (p[0], p[1] + .04, p[2] - .06), (0, PI / 2, .0), m='t') for p in P[1:4]]
    for q in (1, -1): [platte(k, T if i % 2 else GE, [(-.13, 0), (.13, 0), (0, -.24)], .03, (q * (h.x(z) + .035), h.o(z) + .01, z), (0, q * PI / 2, 0), m='t' if i % 2 else 'v') for i, z in enumerate([-1.3 + j * .29 for j in range(10)])]
def waka(s, k, h, kampf=0):
    """Waka: geschnitzte Bugplatte mit Gesicht und Spiralen, hoher durchbrochener Heckpfosten mit Federn"""
    g = s.g; z = h.z(1); y = h.sy(1); rohr(k, RO, [(0, y - .25, z - .05, .08, .1), (0, y + .0, z + .12, .07, .1), (0, y + .1, z + .22, .06, .08)], 8, 1, up=(1, 0, 0)); figur(k, 'maske', RO, (0, y + .2, z + .18), 1, .15 * g, c2=SW)
    Z_ = [(0, 0), (.16, .02), (.2, .4), (.14, .9), (.02, 1.0), (-.06, .6), (-.05, .2)]; zz = h.z(-1); yy = h.sy(-1) - .08; f = (1.0 if kampf else .7) * g; platte(k, RO, [(a * f, b * f) for a, b in Z_], .07, (0, yy, zz + .02), (0, PI / 2, 0)); [zeichen(k, 'koru', WE if i % 2 else T, .09 * f, (q * .04, yy + (.3 + i * .24) * f, zz - .07 * f), q * PI / 2, .008) for q in (1, -1) for i in range(3)]
    [rohr(k, c, [(0, yy + .9 * f, zz - .02, .01, .01), (0, yy + (.9 + .12 * i) * f, zz - .14 - .05 * i, .035, .012), (0, yy + (.86 + .1 * i) * f, zz - .34, .006, .006)], 5, 2, mt(c)) for i, c in enumerate((WE, T, WE))]; [knauf(k, WE, (q * (h.x(zz2) + .03), h.o(zz2) + .05, zz2), .035) for q in (1, -1) for zz2 in strecke(h, -.8, .8, 9)]; wandzier(k, h, 'koru', WE, strecke(h, -.6, .6, 4), h.yd + .02, .1 * g)
def gebetsfahnen(k, a, b, n=6):
    a, b = Vector(a), Vector(b); tau(k, a, b, .009)
    for i in range(n): p = a.lerp(b, (i + .6) / (n + .2)); d = (b - a).normalized(); c = (T, WE, RO, GR, GE)[i % 5]; q = [p, p + d * .17, p + d * .17 + Vector((.03, -.17, 0)), p + Vector((.03, -.17, 0))]; segeltuch(k, lambda u, v, q=q: tuple(q[0].lerp(q[1], u).lerp(q[3].lerp(q[2], u), v)), 1, 1, farben=(c,), dick=.012)
# ---------- Lastschiffe
def nass(s, a): return a * s.g
def muschel(s, k):
    """Große Muschelschale als Boot, hinten die aufgestellte zweite Schale, davor Delfine im Geschirr (Teile oarL/oarR)"""
    g = s.g; B = .84 * g; za, zb = s.lo[2] + .25 * g, 1.55 * g; h = s.form('tonne', B=B); h.za, h.zb = za, zb; h.zm, h.L = (za + zb) / 2, (zb - za) / 2; h.__dict__.update(vs=.3, hs=.5, pv=2.2, ph=2.6, e=.42, sv=.14, sh=.1, rv=.5, rh=.3, kiel=.24, kv=.1, kh=.1, bord=.16 * g); P1, P2 = 0xf0b9a8, 0xf8e2d4
    rumpf(k, h, [P1, (P2, P1), (P2, P1), (T, P2), (T, P2), P1], WE, (0xf3d3c2, 0xf8e2d4, 0xeec4b2), 0xf6d8ca, (P1, P1))
    n = 9; z0, y0, r = za + .12 * g, h.yd + .1 * g, .98 * g      # Fächer am Heck
    for i in range(n):
        a, b = [(-.5 + (i + j) / n) * PI * .92 for j in (0, 1)]; m = (a + b) / 2; c = T if i % 2 else P2; Q = lambda t, f, o=0: (math.sin(t) * r * f, y0 + math.cos(t) * r * f * .92, z0 - .28 * g * f ** 2 + o)
        for e, d in ((1, 0), (-1, -.05)): V = [Q(a, .12, d), Q(b, .12, d), Q(b, .62, d), (*Q(m, .62, d)[:2], Q(m, .62, d)[2] + .05 * g), Q(a, .62, d), Q(b, .94, d), (*Q(m, 1.02, d)[:2], Q(m, 1.02, d)[2] + .06 * g), Q(a, .94, d)]; F = [(0, 4, 3, 2, 1), (4, 7, 6, 3), (3, 6, 5, 2)]; faces(k, V, [f[::-1] if e > 0 else f for f in F], [tint(c, .95), rgb(c), tint(c, 1.05)], mt(c))
        rohr(k, WE, [(*Q(a, .1), .02 * g, .02 * g), (*Q(a, .6), .03 * g, .03 * g), (*Q(a, .95), .03 * g, .03 * g)], 5, 1)
    kugel(k, WE, (0, y0 + .1 * g, z0 + .05), .12 * g, 9)
    for nm, q in (('oarL', 1), ('oarR', -1)):
        px, py, pz = s.D['teile'][nm]; c = 0x7fa3b8
        with k.part(nm, (px, py, pz)): X, Y, Z_ = q * .24 * g, -py - .02, .95 * g; rohr(k, c, [(X, Y, Z_ - .5 * g, .02 * g, .03 * g), (X, Y + .02, Z_ - .25 * g, .07 * g, .08 * g), (X, Y + .06 * g, Z_ + .05 * g, .12 * g, .13 * g), (X, Y + .02, Z_ + .3 * g, .08 * g, .09 * g), (X, Y - .01, Z_ + .46 * g, .03 * g, .03 * g)], 9, 2, up=(0, 1, 0)); platte(k, c, [(-.1 * g, 0), (.08 * g, 0), (-.08 * g, .16 * g)], .03, (X, Y + .16 * g, Z_ + .0), (0, PI / 2, 0)); platte(k, c, [(-.16 * g, -.06 * g), (0, .05 * g), (.16 * g, -.06 * g), (0, 0)], .03, (X, Y, Z_ - .52 * g), (PI / 2, 0, 0)); ring(k, T, (X, Y + .05 * g, Z_ + .0), (0, 0, 1), .14 * g, .06 * g, .1 * g, 9, 't'); tau(k, (-q * .2 * g, .08, -.1 * g), (X, Y + .17 * g, Z_), .013)
def rundkorb(s, k): korbboot(s, k, s.px + .03, s.yd)
def blatt(s, k):
    """Eingerolltes Blatt auf zwei Stämmen"""
    g = s.g; B = s.px - .02; h = s.form('nil', B=B, sv=.3 * g, sh=.34 * g, rv=.5, rh=.5, bord=.14 * g, kiel=.1, kv=0, kh=0); rumpf(k, h, [0x5a8a3a, 0x6f9f48, 0x86b25a, T, 0x86b25a, 0x9cc46c], 0xb7d884, (0x86b25a, 0x7aa650, 0x94be66), 0x9cc46c); [walze(k, 0x7a5632, (q * B * .72, -.1, s.lo[2] + .25 * g), (q * B * .72, -.1, s.hi[2] - .3 * g), .17 * g, .15 * g, 10, mitte=0xe2c08c) for q in (1, -1)]; rohr(k, 0x6f9f48, [(0, h.sy(1) - .2, h.z(1) - .1, .05, .05), (0, h.sy(1) + .15 * g, h.z(1) + .04, .04, .04), (0, h.sy(1) + .34 * g, h.z(1) - .08, .03, .03), (0, h.sy(1) + .24 * g, h.z(1) - .26 * g, .012, .012)], 7, 2, up=(1, 0, 0)); steven(k, h, -1, 'hoch', 0x6f9f48, GR, .3 * g)
    [rohr(k, 0xb7d884, [(*h.p(t, .3, .01, q), .014, .014), (*h.p(t + .08, .6, .015, q), .018, .018), (*h.p(t + .12, .97, .015, q), .012, .012)], 4, 1) for q in (1, -1) for t in (-.7, -.4, -.1, .2, .5)]; zweige(k, [(.3 * g, s.yd + .05, h.z(-.7)), (-.3 * g, s.yd + .05, h.z(-.68))], r=.1 * g)
def lastfloss(s, k, n=6, c=(0x94633a, 0x855631, 0xa87648), **kw): w = s.px - .02; z0, z1 = s.lo[2] + .35, s.hi[2] - .4; floss(k, w, z0, z1, s.yd, n, c, **kw); flach(s, z0, z1, w)
def gelaender(k, h, a, b, H=.3, c=E1, n=4, w=None, art='stab'):
    """Geländer an beiden Seiten; art: stab, flecht, tuch (Spielerfarbe)"""
    for q in (1, -1):
        Zs = strecke(h, a, b, n + 1); X = lambda z: q * ((w if w is not None else h.x(z)) - .02); y = h.yd if isinstance(h, Flaeche) else None; O = lambda z: h.yd if y is not None else h.o(z); [walze(k, c, (X(z), O(z) - .02, z), (X(z), O(z) + H, z), .022, n=5) for z in Zs]
        for z0, z1 in zip(Zs, Zs[1:]): balken(k, c, (X(z0), O(z0) + H, z0), (X(z1), O(z1) + H, z1), .045, fase=0); art != 'stab' and balken(k, T if art == 'tuch' else 0xc39a5c, (X(z0), O(z0) + H * .55, z0 + .02), (X(z1), O(z1) + H * .55, z1 - .02), .03, H * .6, 't' if art == 'tuch' else 'v', fase=0, up=(0, 1, 0))
def schilfkahn(s, k, hoch=.45, band_=E1, r=.24, farben=SCHILF, **kw): g = s.g; h = s.form('einbaum', bord=.12 * g, sv=0, sh=0, vs=.05, hs=.05, pv=2.2, ph=2.2); buendel(k, h, farben, band_, hoch=hoch * g, r=r * g, **kw); return h
def seitenschwert(k, h, c=E3, z=0., zier=GE): [platte(k, c, [(-.2, .3), (.2, .3), (.26, -.1), (.1, -.42), (-.14, -.42), (-.26, -.1)], .05, (q * (h.x(z) + .06), h.o(z) - .22, z), (0, q * PI / 2, 0)) for q in (1, -1)]; [knauf(k, zier, (q * (h.x(z) + .1), h.o(z) + .02, z), .05) for q in (1, -1)]
def naehte(k, h, c=SEIL, n=11): [balken(k, c, (q * (h.x(z, h.o(z) - .13) + .012), h.o(z) - .17, z - .05), (q * (h.x(z, h.o(z) - .13) + .012), h.o(z) - .09, z + .05), .028, fase=0) for q in (1, -1) for z in strecke(h, -.75, .75, n)]
def schuppen(k, h, c2=GE, n=12, r=.15):
    for q in (1, -1):
        for j in range(2):
            for i, z in enumerate(strecke(h, -.84, .84, n + j)): y = h.o(z) - j * r * .9; platte(k, T if (i + j) % 2 else c2, [(-r, .02), (r, .02), (r * .8, -r * .8), (0, -r * 1.4), (-r * .8, -r * .8)], .03, (q * (h.x(z, y) + .05 - j * .015), y, z), (0, q * PI / 2, 0), m='t' if (i + j) % 2 else mt(c2))
def auslegerkanu(s, k):
    """Breites Kanu mit Ausleger auf der linken Seite, Hütte, Setzlingen und Hühnerkorb"""
    g = s.g; B = s.px + .01; h = s.form('einbaum', .2, .25, B=B, bord=.18 * g, sv=.3 * g, sh=.34 * g, q=3.2); rumpf(k, h, [SW, 0x6a3a24, E3, T, LE, 0x6a3a24], 0x6a3a24); steven(k, h, 1, 'sichel', 0x6a3a24, WE, .24 * g); steven(k, h, -1, 'hoch', 0x6a3a24, WE, .34 * g); X = s.hi[0] - .1 * g; rohr(k, K1, [(X, .1, -1.2 * g, .02, .03), (X, 0, -1. * g, .07 * g, .07 * g), (X, -.02, 0, .09 * g, .09 * g), (X, 0, 1. * g, .07 * g, .07 * g), (X, .14, 1.25 * g, .02, .03)], 8, 2); [rohr(k, E3, [(-B, h.o(z), z, .03, .03), (B, h.o(z) + .06, z, .03, .03), (X - .1, h.o(z) * .8, z, .028, .028), (X, .05, z, .025, .025)], 6, 2) for z in (-.8 * g, .8 * g)]; w = X - .16 * g; [balken(k, 0xc9a25c if i % 2 else 0xb88d48, (B + .04 + i * .1 * g, h.o(0) + .06, -.8 * g), (B + .04 + i * .1 * g, h.o(0) + .06, .8 * g), .08 * g, .03) for i in range(3)]
    z = h.z(-.62); haus(k, (0, s.yd, z), 1.5 * h.x(z), .7 * g, .34 * g, 0xc9a25c, 'tonne', .28 * g, (0xb59a5e, 0xa38a50), E3, .08); LADUNG['setzling'](k, (.12 * g, s.yd, h.z(.62)), 1.3 * g); LADUNG['setzling'](k, (-.1 * g, s.yd, h.z(.7)), 1.2 * g); korb(k, (B + .16 * g, h.o(0) + .08, -.45 * g), 1.2 * g, inhalt=0xf0ead8)
def dampfkahn(s, k, h):
    """Kleiner Kessel hinten, großes Heckrad"""
    g = s.g; z = h.z(-.72); schlot_teil(s, k, .1); kessel(k, (0, s.yd, min(z + .1, s.D['teile']['schlot'][2])), .2 * g, .62 * g); zr = s.lo[2] + .44 * g; w = h.x(h.z(-.9)) * .8
    for i in range(8): a = i / 8 * TAU; balken(k, ROTH, (-w, .16 + math.cos(a) * .36 * g, zr + math.sin(a) * .36 * g), (w, .16 + math.cos(a) * .36 * g, zr + math.sin(a) * .36 * g), .035, .14 * g, fase=0, up=(0, math.cos(a), math.sin(a)))
    for q in (1, -1): dreh(k, EISEN2, [(.34 * g, -.02), (.4 * g, -.02), (.4 * g, .02), (.34 * g, .02), (.34 * g, -.02)], 12, p=(q * w * .92, .16, zr), r=(0, 0, PI / 2)); balken(k, BR, (q * (w + .06), h.o(h.z(-.95)) - .05, h.z(-.95)), (q * (w + .06), .18, zr), .06); [balken(k, EISEN2, (q * w * .92, .16, zr), (q * w * .92, .16 + math.cos(a) * .36 * g, zr + math.sin(a) * .36 * g), .03, fase=0) for a in [i / 6 * TAU for i in range(6)]]
    walze(k, EISEN2, (-w - .08, .16, zr), (w + .08, .16, zr), .05, n=7)
    for i in range(5): a, b = PI * (.08 + i * .17), PI * (.08 + (i + 1) * .17); P = lambda t, x: (x, .16 + math.sin(t) * .47 * g, zr + math.cos(t) * .47 * g); [faces(k, [P(a, -w), P(b, -w), P(b, w), P(a, w)], [f], [tint(T, .9 + .1 * (i % 2)) if i % 2 == 0 else rgb(LE)], 't' if i % 2 == 0 else 'v') for f in ((0, 1, 2, 3), (3, 2, 1, 0))]
def heizrohr(s, k):
    """Warmluftofen vorn (Ballonfahrer): kurzes Rohr über dem Feuerkorb, Teil schlot"""
    with k.part('schlot', tuple(s.D['teile']['schlot'])): schlot(k, .62, .11, 0x5d6874); knauf(k, 0xffa040, (0, .66, 0), .07, 'g')
