"""Neuer Bildstil, gemeinsame Bauten aller Völker: je Baustil s0–s5 Gasthaus, Vorposten, Weide, Windmühle, Leuchtturm, Pulvermühle und die Verbindungen; dazu Wehrgang, Brücken, Felder, Große Werke, Wunder, Handelsroute.
  Blender -b --factory-startup --python bannermark/blender/stilu_bauten.py -- satz=s0,s1 [nur=s0_tavern,work_*]      danach: node bannermark/tools/einsetzen.mjs bannermark/assets/raw/um/bauten_<satz>.glb
Hier: Rahmen und gemeinsame Teile. Die Modelle stehen in stilu_bauten_stile.py (Häuser s0–s5), _wege.py (Verbindungen, Mauer, Tor, Brücken, Felder), _werke.py (Große Werke, Wunder, Handelsposten), _route.py.
Namen, Ursprung, Gelenke (sails, wheel, door, gun …) und Standplätze sind die der alten Modelle."""
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from stilbaukit import *
WEISS = 0xf4ecd8; ROT2 = 0xb5392c; HEUG = 0xe8c565
# ---------- Gemeinsame Teile ----------
def oben(k, c, p, w, d, m='v'): flach_oben_r(k, c, p[1], w, d, (p[0], p[2]), m)
def zwei(k, P, c, m=None):
    """Tuch: Fläche von beiden Seiten"""
    m = m or ('t' if c == T else 'v'); n = len(P); faces(k, [*P, *P], [tuple(range(n)), tuple(reversed(range(n, 2 * n)))], [rgb(c), tint(c, .86)], m)
def tisch(k, p, ry=0, c=EICHE2, w=.62, tuch=True):
    """Tisch mit zwei Bänken und Krügen"""
    with k.at(p, ry):
        k.box(c, (0, .29, 0), (w, .06, .34), b=0); k.box(tint(c, .75), (0, 0, 0), (w * .6, .29, .1), b=0); tuch and oben(k, T, (0, .354, 0), w * .99, .15, 't')
        for e in (1, -1): k.box(tint(c, 1.1), (0, .15, e * .31), (w, .05, .13), b=0); k.box(tint(c, .75), (0, 0, e * .31), (w * .7, .15, .06), b=0)
        k.cyl(GOLD, (-.14, .35, .05), .04, .09, 5); k.cyl(0xb0723c, (.15, .35, -.06), .045, .09, 5)
def liegfass(k, p, s=1., ry=0, band=EISEN):
    with k.at(p, ry, s, PI / 2): dreh(k, [0xb07a44, band, 0xb07a44, band, 0xb07a44, 0x8a5a32], [(.15, 0), (.18, .1), (.185, .15), (.185, .32), (.18, .37), (.15, .48), (0, .47)], 9)
def krug(k, r):
    """Zeichen des Gasthauses: schäumender Krug"""
    flach(k, GOLD, (-r * .1, -r * .5, .03), r * .75, r * .8); flach(k, WEISS, (-r * .1, r * .22, .035), r * .86, r * .26); k.beam(GOLD, (r * .3, -r * .3, .03), (r * .58, -r * .25, .03), r * .13, .02, 0); k.beam(GOLD, (r * .58, -r * .3, .03), (r * .58, r * .15, .03), r * .13, .02, 0); k.beam(GOLD, (r * .58, r * .12, .03), (r * .3, r * .15, .03), r * .13, .02, 0)
def schildpfahl(k, p, ry=0, h=1.35, zeichen=krug, c=EICHE):
    """Ausleger an der Straße mit dem Zeichen des Hauses"""
    with k.at(p, ry): k.box(FELS, (0, 0, 0), (.24, .1, .24), b=.02); balken(k, (0, 0, 0), (0, h, 0), .11, c); balken(k, (-.08, h - .12, 0), (.56, h - .12, 0), .08, c); [flach(k, T, (.32, h - .62, 0), .44, .42, e, m='t') for e in (0, PI)]; [rel(k, GOLD, (.32 + a * .22, h - .62, .0), .05, .44, .03, b=0) for a in (1, -1)]; [zeichen_(k, (.32, h - .41, 0), .2, e, zeichen) for e in (0, PI)]
def zeichen_(k, p, r, ry, z):
    with k.at(p, ry): z(k, r)
def flamme(k, r):
    """Zeichen der Pulvermühle: Flamme auf Gelb"""
    faces(k, [(-r, 0, .02), (0, -r, .02), (r, 0, .02), (0, r, .02)], [(0, 1, 2, 3)], [rgb(0xf2c03a)]); faces(k, [(-r * .38, -.25 * r, .03), (0, -r * .5, .03), (r * .38, -.25 * r, .03), (r * .2, r * .15, .03), (0, r * .6, .03), (-r * .25, r * .1, .03)], [(0, 1, 2, 3, 4, 5)], [rgb(0xd0342c)])
def warnschild(k, p, ry=0, h=.95):
    with k.at(p, ry): balken(k, (0, 0, -.03), (0, h, -.03), .07); k.box(EICHE3, (0, h - .22, 0), (.42, .42, .03), (0, 0, PI / 4), b=0); zeichen_(k, (0, h + .08, .0), .27, 0, flamme)
def pulverfass(k, p, s=1.):
    fass(k, p, s, 0xa9432e, 0x2f3238); oben(k, 0xf2c03a, (p[0], p[1] + .398 * s, p[2]), .12 * s, .12 * s)
def trog(k, p, l=1., ry=0, c=EICHE2, rand=None):
    with k.at(p, ry): [k.box(c, (0, 0, e * .15), (l, .26, .07), b=0) for e in (1, -1)]; [k.box(rand or EICHE, (e * l / 2, 0, 0), (.09, .32, .4), b=.015) for e in (1, -1)]; oben(k, WASSER, (0, .2, 0), l - .06, .26); oben(k, 0x8fd0dc, (-l * .15, .205, .03), l * .35, .03)
def raufe(k, p, ry=0, w=.95, c=EICHE2):
    with k.at(p, ry): [k.beam(c, (e * w / 2, 0, g * .2), (e * w / 2, .5, -g * .12), .07, .07, 0) for e in (1, -1) for g in (1, -1)]; koerper(k, [(-w / 2, .2, 0), (w / 2, .2, 0), (w / 2, .5, .24), (-w / 2, .5, .24), (w / 2, .5, -.24), (-w / 2, .5, -.24), (-w * .36, .68, 0), (w * .36, .68, 0)], [(0, 1, 2, 3), (0, 1, 4, 5), (3, 2, 7, 6), (5, 4, 7, 6), (1, 2, 7, 4), (0, 3, 6, 5)], HEUG); [k.beam(c, (x, .18, g * .03), (x, .54, g * .26), .035, .035, 0) for g in (1, -1) for x in (-w * .25, 0, w * .25)]
def muehlstein(k, p, r=.27, c=0xb8b2a8): k.cyl(c, p, r, .1, 10); k.cyl(EICHE3, (p[0], p[1] + .1, p[2]), r * .25, .012, 6); [k.box(tint(c, .7), (p[0] + math.sin(a) * r * .6, p[1] + .1, p[2] + math.cos(a) * r * .6), (.03, .008, r * .6), (0, a, 0), b=0) for a in (0, 1.57, 3.14, 4.71)]
def mahlgut(k, p, n=3): [sack(k, (p[0] + x, p[1], p[2] + z), 1.05, 0xf0e4c8) for x, z in ((0, 0), (.24, .1), (.05, .25), (-.2, .15))[:n]]
def bach(k, x, z, w=.44, d=2.7, c=(FELS, FELS2, FELS3)):
    """Mühlgraben mit Steinrand"""
    oben(k, WASSER, (x, .05, z), w, d); [oben(k, 0x9fdbe4, (x + a * w, .056, z + b * d), .05, d * .2) for a, b in ((-.2, -.25), (.15, .1), (-.05, .35))]
    for e in (1, -1): [k.box(k.pick(c), (x + e * (w / 2 + .05), 0, z - d / 2 + d * (i + .5) / 5), (.17, .11 + .03 * (i % 2), d / 5 * .95), b=.02) for i in range(5)]
def muehlrad(k, p, r=.66, w=.3, c=EICHE2, c2=0xa87442, n=10):
    """Wasserrad: Teil »wheel«, dreht um x"""
    with k.part('wheel', p, [.9, 0, 0]):
        q = lambda i, f, x: (x, math.cos(i / n * TAU) * r * f, math.sin(i / n * TAU) * r * f)
        for x in (-w / 2, w / 2):
            for i in range(n): V = [(a + s, b, d) for s in (-.03, .03) for a, b, d in (q(i, 1, x), q(i + 1, 1, x), q(i + 1, .78, x), q(i, .78, x))]; koerper(k, V, [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (3, 2, 6, 7)], tint(c if i % 2 else c2, k.R(.94, 1.06)))
            [k.beam(tint(c, .85), q(i, .8, x), q(i + n / 2, .8, x), .07, .05, 0) for i in (0, n / 4)]
        for i in range(n): a, b = q(i, 1.04, 0), q(i, .74, 0); k.beam(c2, (0, b[1], b[2]), (0, a[1], a[2]), w - .04, .035, 0)
        k.rod(EICHE3, (-w / 2 - .1, 0, 0), (w / 2 + .16, 0, 0), .07, 6)
def fluegel(k, p, art='gitter', R=1.3, n=4, c=EICHE2, c2=WEISS, spd=.55, hub=GOLD):
    """Windrad: Teil »sails«, dreht um z. art: gitter (Holländer) · segel (Dreieckstücher) · haut (bespannte Rahmen) · blatt (geflochtene Blätter) · latten (Ostasien)"""
    with k.part('sails', p, [0, 0, spd]):
        for i in range(n):
            with k.at((0, 0, 0), 0, 1, 0, i / n * TAU + PI / n):
                k.beam(c, (0, .05, 0), (0, R, 0), .08, .07, 0)
                if art == 'gitter':
                    y = [R * v for v in (.24, .42, .6, .78, .97)]; w = R * .3
                    for j in range(4): zwei(k, [(.03, y[j], .045), (w, y[j], .0), (w, y[j + 1], .0), (.03, y[j + 1], .045)], T if j != 2 else c2)
                    k.beam(c, (w, y[0] - .03, 0), (w, y[4] + .03, 0), .045, .045, 0); [k.beam(c, (-.07, v, .03), (w, v, -.01), .04, .035, 0) for v in y]
                elif art == 'segel':
                    a = TAU / n * .8; zwei(k, [(.02, .14, .03), (.02, R * .97, .03), (math.sin(a) * R * .74, math.cos(a) * R * .74, -.04)], T if i % 2 else c2); k.beam(tint(c, .9), (0, R * .97, 0), (math.sin(TAU / n) * R * .97, math.cos(TAU / n) * R * .97, 0), .022, .022, 0)
                elif art == 'haut':
                    w = R * .3; P = [(-w * .45, R * .25, .0), (w * .6, R * .25, .04), (w, R * .95, .05), (-w * .7, R * .95, -.02)]; zwei(k, P, 0xdcc096 if i % 2 else 0xcfae80); L = lambda a, b, t: tuple(x + (y - x) * t for x, y in zip(a, b)); zwei(k, [(x, y, z + .012) for x, y, z in (L(P[0], P[3], .55), L(P[1], P[2], .55), L(P[1], P[2], .82), L(P[0], P[3], .82))], T); [k.beam(c, P[a], P[b], .045, .045, 0) for a, b in ((0, 1), (1, 2), (2, 3), (3, 0))]
                elif art == 'blatt':
                    w = R * .2; A = [(0, R * .2, .03), (w * .8, R * .4, .05), (w, R * .62, .03), (w * .5, R * .86, 0), (0, R * 1.02, 0), (-w * .5, R * .86, 0), (-w, R * .62, -.03), (-w * .8, R * .4, -.05)]; cc = T if i % 2 else 0xb9c25a; zwei(k, A, cc); [k.beam(tint(c, 1.1), A[a], A[b], .03, .03, 0) for a, b in ((1, 7), (2, 6), (3, 5))]
                else:
                    w = R * .26; y0, y1 = R * .24, R * .97; zwei(k, [(-.04, y0, .03), (w, y0, -.01), (w, y1, -.01), (-.04, y1, .03)], c2); zwei(k, [(-.03, y1 - R * .2, .05), (w, y1 - R * .2, .01), (w, y1, .01), (-.03, y1, .05)], T); [k.beam(c, (-.06, y0 + (y1 - y0) * j / 4, .045), (w + .02, y0 + (y1 - y0) * j / 4, .0), .035, .035, 0) for j in range(5)]; k.beam(c, (w, y0, 0), (w, y1, 0), .045, .045, 0)
        with k.at((0, 0, 0), 0, 1, PI / 2): dreh(k, [EICHE3, hub, hub], [(.12, -.12), (.13, .05), (.08, .14), (0, .19)], 7)
def stampfwerk(k, p, ry=0, n=3, w=.95, h=1., c=EICHE, c2=0xa87442):
    """Stampfen heben sich über Mörsern"""
    with k.at(p, ry):
        [k.box(c, (e * w / 2, 0, 0), (.12, h, .14), b=.015) for e in (1, -1)]; [k.box(c, (0, y, 0), (w + .12, .1, .16), b=0) for y in (h * .56, h - .06)]; k.box(tint(c, .85), (0, 0, .02), (w - .1, .2, .36), b=.02); k.rod(c2, (-w / 2 - .12, h * .42, -.2), (w / 2 + .12, h * .42, -.2), .08, 6)
        for i in range(n): x = -w / 2 + w * (i + .5) / n; y = (0, .17, .08)[i % 3]; k.box(c2, (x, .34 + y, 0), (.11, h * .8, .11), b=0); k.box(EISEN, (x, .22 + y, 0), (.14, .13, .14), b=0); oben(k, 0x3a3634, (x, .205, .1), .17, .13)
def ausguck(k, x, z, w=1.05, y=1.44, oh=2.14, c=EICHE, bo=(0x9a6e42, 0x85592f), fuss=FELS, spreiz=.13, bruest='brett', leiter=True, t=.13):
    """Holzgerüst mit Plattform (Oberkante y), Brüstung und Dachpfosten bis oh; ein Posten steht oben"""
    P = [(a, b) for a in (1, -1) for b in (1, -1)]; h = w / 2
    for a, b in P: balken(k, (x + a * (h + spreiz), 0, z + b * (h + spreiz)), (x + a * h, y - .05, z + b * h), t, c); fuss and k.box(fuss, (x + a * (h + spreiz), 0, z + b * (h + spreiz)), (.3, .17, .3), b=.03); oh and k.box(c, (x + a * h, y, z + b * h), (.11, oh - y, .11), b=0)
    for s in range(4):
        with k.at((x, 0, z), s * PI / 2): s % 2 == 0 and [k.beam(c, (-e * (h + .08), .28, h + .09), (e * (h + .02), y - .22, h + .02), .08, .06, 0) for e in (1, -1)]; k.box(c, (0, y - .17, h), (w + .14, .12, .12), b=0)
        with k.at((x, 0, z), s * PI / 2):
            if bruest == 'brett': [rel(k, k.pick(bo), (-h + .1 + (w - .2) * (i + .5) / 4, y - .03, h + .03), (w - .2) / 4 - .01, .36 * k.R(.92, 1.08), .05, b=.01) for i in range(4)]; [faces(k, [(-h, y, h + .02), (h, y, h + .02), (h, y + .34, h + .02), (-h, y + .34, h + .02)], [(3, 2, 1, 0)], [tint(bo[1], .7)])]
            elif bruest == 'stab': [k.beam(c, (-h, y + v, h), (h, y + v, h), .06, .06, 0) for v in (.18, .36)]
    k.box(bo[1], (x, y - .07, z), (w + .2, .07, w + .2), b=0); [oben(k, k.pick(bo), (x - h + w * (i + .5) / 4, y + .004, z), w / 4 - .02, w + .16) for i in range(4)]
    leiter and leiter_(k, (x + w * .18, 0, z + h + .62), (x + w * .18, y + .1, z + h + .1), .3, c)
def leiter_(k, a, b, w=.3, c=EICHE, n=5):
    a, b = Vector(a), Vector(b); d = b - a; s = Vector((d.z, 0, -d.x)); s = s.normalized() * w / 2 if s.length > 1e-4 else Vector((w / 2, 0, 0)); [k.beam(c, tuple(a + s * e), tuple(b + s * e), .06, .06, 0) for e in (1, -1)]; [k.beam(tint(c, 1.3), tuple(a + d * ((i + .6) / n) - s), tuple(a + d * ((i + .6) / n) + s), .045, .045, 0) for i in range(n)]
def lagerfeuer(k, p, r=.2, c=(FELS, FELS2, FELS3)): herdstelle(k, p, r, False, True, c); k.smoke.pop(); [k.beam(EICHE, (p[0] + math.sin(a) * r * .6, p[1] + .04, p[2] + math.cos(a) * r * .6), (p[0], p[1] + .2, p[2]), .06, .06, 0) for a in (0, 2.1, 4.2)]; knauf(k, 0xff9a3a, (p[0], p[1] + .1, p[2]), .09, 'g')
def laterne_licht(k, p, r=.3, h=.6, n=8, c=EISEN, pf=GOLD):
    """Leuchtfeuer: helle Scheiben zwischen Pfosten"""
    dreh(k, 0xffe08a, [(r * .82, .02), (r * .82, h)], n, 'g', p=p); [k.box(c, (p[0] + math.sin(a) * r * .9, p[1], p[2] + math.cos(a) * r * .9), (.05, h, .05), (0, a, 0), b=0) for a in [(i + .5) / (n // 2) * TAU for i in range(n // 2)]]; dreh(k, pf, [(r * 1.05, -.02), (r * 1.08, .05), (r * .8, .05)], n, p=p)
def galerie(k, p, r, c=EICHE, n=8, h=.28, bo=EICHE2):
    """Umlaufender Austritt mit Geländer"""
    dreh(k, [c, tint(bo, 1.1), bo], [(r * .7, -.18), (r, -.03), (r, .05), (0, .05)], n, p=p); Q = [(p[0] + math.sin((i + .5) / n * TAU) * r * .94, p[2] + math.cos((i + .5) / n * TAU) * r * .94) for i in range(n)]
    for i in range(n): a, b = Q[i], Q[(i + 1) % n]; k.beam(c, (a[0], p[1] + .04, a[1]), (a[0], p[1] + h, a[1]), .05, .05, 0); k.beam(tint(c, 1.15), (a[0], p[1] + h, a[1]), (b[0], p[1] + h, b[1]), .055, .055, 0)
# ---------- Rahmen: bauen, messen, ausgeben ----------
def los(ALLE, datei, nur=None):
    """Baut die Modelle und legt sie als assets/raw/um/<datei>.glb ab. Warnt, wenn Maß, Dreiecke, Teile oder Marken vom alten Modell abweichen (Tabelle u_alt.json, falls da)"""
    RAW = os.path.join(HERE, '..', 'assets', 'raw', 'um'); os.makedirs(RAW, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); coll = bpy.data.collections.new('um'); bpy.context.scene.collection.children.link(coll); stil.FEIN[0] = True; f = os.environ.get('U_ALT', ''); ALT = json.load(open(f)) if f else {}; n_ = 0
    for n, b in ALLE.items():
        if nur and not any(fnmatch.fnmatch(n, q) for q in nur): continue
        k = Kit(zlib.crc32(n.encode()) % 9973); k.jit = .05; k.ao = .9; k.aos = .74; k.anker = []; stoff = getattr(b, 'stoff', 'ziegel')
        try: b(k)
        except Exception: traceback.print_exc(); print('FEHLER in', n, flush=True); continue
        a = ALT.get(n); t = k.tris(); w = []; P = [[x + o for x, o in zip(p, k.parts.get(q, {'p': (0, 0, 0)})['p'])] for q, (v, *_) in k.L.items() for p in v]; lo, hi = [min(p[i] for p in P) for i in range(3)], [max(p[i] for p in P) for i in range(3)]
        if a:
            if not k.spots and a['spots']: k.spots = a['spots']
            t > a['t'] * 1.55 and w.append(f'{t} Dreiecke statt {a["t"]:.0f}'); w += [f'{"xyz"[i]} {e} {v:.2f} statt {u:.2f}' for i in (0, 2) for e, v, u in (('ab', lo[i], a['lo'][i]), ('bis', hi[i], a['hi'][i])) if abs(v - u) > max(.1, .22 * abs(u))]
            .75 < hi[1] / max(.01, a['hi'][1]) < 1.4 or w.append(f'Höhe {hi[1]:.2f} statt {a["hi"][1]:.2f}'); w += [f'Teil {q} fehlt' for q in a['parts'] if q not in k.L]; w += [f'Teil {q} neu' for q in k.parts if q not in a['parts']]; w += [f'Teil {q} sitzt bei {k.parts[q]["p"]} statt {[round(x, 2) for x in r[0]]}' for q, r in a['parts'].items() if q in k.parts and r[0] and math.dist(k.parts[q]['p'], r[0]) > .12]
            w += [f'{m}: {len(getattr(k, m))} statt {len(a[m] or [])}' for m in ('smoke', 'fire', 'spots') if len(getattr(k, m)) != len(a[m] or [])]
        print(f'{n} {t}', [round(v, 2) for v in lo + hi], ('  ACHTUNG ' + '; '.join(w)) if w else '', flush=True); alt = set(coll.objects); k.build(n, coll); O = [o for o in coll.objects if o not in alt]; haengen(O); n_ += 1
        if stoff:
            for o in O:
                if not o.get('part'): o['stoff'] = stoff
    export(os.path.join(RAW, datei + '.glb'), coll); print(f'{datei}: {n_} Modelle', flush=True)
def stoff(s):
    def f(b): b.stoff = s; return b
    return f
if __name__ == '__main__':
    import importlib; arg = dict(a.split('=', 1) for a in sys.argv if '=' in a and not a.startswith('-')); nur = arg['nur'].split(',') if 'nur' in arg else None
    for s in arg.get('satz', 's0,s1,s2,s3,s4,s5,wege,werke,route').split(','):
        m = importlib.import_module('stilu_bauten_' + ('stile' if s[0] == 's' and s[1:].isdigit() else s)); los(m.ALLE[s] if isinstance(m.ALLE.get(s), dict) else m.ALLE, 'bauten_' + s, nur)
