"""Zusatzteile für die Völker der Antike (Spartaner 9, Karthager 11, Byzantiner 26, Gallier 34, Makedonen 38, Hethiter 57). Setzt auf stilbaukit.py und stilkit.py auf, ändert dort nichts.
Zeichen (k, r) für wappen und banner: z_lambda z_stern z_tanit z_rad z_eber z_adler2 z_hirsch z_loewe
Bauteile: block front giebelbau laube mosaik dachsegel leiter luke schildwand krieger mauer_niedrig kruege speere raute rautenfries hohlkehle schale palmette tholos grabhuegel elefant_ schiff · strohdach hoerner schnitzpfahl menhir schwein eberstatue · torloewe rundzinnen standarte streitwagen
Truppen: pilos exomis himation zeichenschild karohose torques leute (feste Figur) festbeine wagenrad gespann (Zweispänner)
Geräte: flachzeichen helmkopf
Decken: D_PLATTE_T D_PLATTE D_MARMOR"""
import sys, os, contextlib; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilbaukit import *
WEISS = 0xf6efdd
D_PLATTE_T = Deck('platte', ZIEGEL, 't', .36, .4)                                         # flache Großziegel in Spielerfarbe
D_PLATTE = Deck('platte', [0x8e8983, 0x7b7771, 0x9d9892], br=.4, la=.36, hell=(.85, 1.1), unter=0x4a4038)      # Steinplatten; fast grau, sonst malt das Spiel Holz darauf
D_MARMOR = Deck('platte', [0xe9e2d4, 0xd9cfbd, 0xf3ece0], br=.34, la=.42, hell=(.92, 1.06), unter=0xa89c88)     # Marmorziegel
# ---------- Zeichen ----------
BOG = [None]      # (W, H, Wölbung) eines Figurenschilds: Zeichen liegen darauf auf, statt davor zu schweben
def _f(k, P, c, z=.045, m='v'):
    """Flaches Vieleck auf Wappen und Banner; die Richtung wird selbst bestimmt"""
    a = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1])); I = tuple(range(len(P))); Zz = (lambda x, y: z) if not BOG[0] else (lambda x, y: BOG[0][2] * ((1 - min(1, math.hypot(x / BOG[0][0], y / BOG[0][1]))) ** 2 - 1) + .02 + (z - .045)); faces(k, [(x, y, Zz(x, y)) for x, y in P], [I if a > 0 else tuple(reversed(I))], [rgb(c)], m)
def z_lambda(k, r, c=WEISS):
    for e in (1, -1): _f(k, [(0, r * 1.02), (0, r * .3), (e * r * .42, -r * .78), (e * r * .86, -r * .78)], c)
def z_stern(k, r, c=GOLD, n=16):
    for i in range(n): a = i / n * TAU; q = r * (.95 if i % 2 == 0 else .62); w = .13; _f(k, [(math.sin(a - w) * r * .3, math.cos(a - w) * r * .3), (math.sin(a) * q, math.cos(a) * q), (math.sin(a + w) * r * .3, math.cos(a + w) * r * .3)], c)
    _f(k, [(math.sin(i / 8 * TAU) * r * .3, math.cos(i / 8 * TAU) * r * .3) for i in range(8)], c, .05)
def z_tanit(k, r, c=WEISS):
    _f(k, [(-r * .5, -r * .75), (r * .5, -r * .75), (r * .08, r * .12), (-r * .08, r * .12)], c); _f(k, [(-r * .62, r * .06), (r * .62, r * .06), (r * .62, r * .2), (-r * .62, r * .2)], c, .05); _f(k, [(math.sin(i / 8 * TAU) * r * .24, r * .47 + math.cos(i / 8 * TAU) * r * .24) for i in range(8)], c, .05)
def z_rad(k, r, c=GOLD, n=6):
    for i in range(12): a, b = i / 12 * TAU, (i + 1) / 12 * TAU; _f(k, [(math.sin(a) * r * .62, math.cos(a) * r * .62), (math.sin(a) * r * .82, math.cos(a) * r * .82), (math.sin(b) * r * .82, math.cos(b) * r * .82), (math.sin(b) * r * .62, math.cos(b) * r * .62)], c)
    for i in range(n): a = i / n * TAU; s, o = math.sin(a), math.cos(a); w = r * .07; _f(k, [(o * w, -s * w), (s * r * .66 + o * w, o * r * .66 - s * w), (s * r * .66 - o * w, o * r * .66 + s * w), (-o * w, s * w)], c, .05)
EBER = [(-.85, .1), (-.62, .42), (-.2, .62), (.25, .5), (.6, .22), (.98, .02), (.9, -.16), (.5, -.2), (.42, -.62), (.26, -.62), (.22, -.25), (-.38, -.25), (-.46, -.62), (-.62, -.62), (-.66, -.1)]
HIRSCH = [(-.3, -.75), (.3, -.75), (.34, -.1), (.16, .05), (.5, .25), (.78, .8), (.6, .82), (.42, .45), (.3, .78), (.16, .78), (.2, .35), (0, .18), (-.2, .35), (-.16, .78), (-.3, .78), (-.42, .45), (-.6, .82), (-.78, .8), (-.5, .25), (-.16, .05), (-.34, -.1)]
LOEWE = [(-.9, .35), (-.78, -.05), (-.55, -.05), (-.6, -.6), (-.38, -.6), (-.3, -.12), (.2, -.12), (.28, -.6), (.5, -.6), (.48, -.02), (.72, -.05), (.95, .18), (.8, .55), (.45, .62), (.25, .32), (-.5, .28), (-.76, .6)]
def _teile(k, P, r, c, z=.045):
    """Vieleck mit Einbuchtungen: in Dreiecke zerlegt (Ohren)"""
    P = [(x * r, y * r) for x, y in P]; a = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1])); P = P if a > 0 else P[::-1]; I = list(range(len(P))); F = []; kr = lambda a, b, c: (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    while len(I) > 3:
        for j in range(len(I)):
            u, v, w = I[j - 1], I[j], I[(j + 1) % len(I)]
            if kr(P[u], P[v], P[w]) > 0 and not any(kr(P[u], P[v], P[q]) > 0 and kr(P[v], P[w], P[q]) > 0 and kr(P[w], P[u], P[q]) > 0 for q in I if q not in (u, v, w)): F.append((u, v, w)); I.pop(j); break
        else: break
    F.append(tuple(I)); faces(k, [(x, y, z) for x, y in P], F, [rgb(c)] * len(F))
def z_eber(k, r, c=GOLD): _teile(k, EBER, r * .8, c)
def z_hirsch(k, r, c=WEISS): _teile(k, HIRSCH, r * .8, c)
def z_loewe(k, r, c=GOLD): _teile(k, LOEWE, r * .8, c)
def z_adler2(k, r, c=GOLD):
    """Doppeladler"""
    for e in (1, -1): _teile(k, [(0, .35), (e * .12, .5), (e * .16, .82), (e * .36, .8), (e * .28, .5), (e * .5, .62), (e * .92, .6), (e * .8, .05), (e * .55, -.2), (e * .2, -.2), (e * .3, -.75), (0, -.6)], r * .9, tint(c, 1.05 if e > 0 else .92))
# ---------- Bauteile ----------
def leiter(k, a, b, w=.24, n=None, c=EICHE2):
    """Leiter von a nach b (Mitte unten, Mitte oben), Sprossen entlang x"""
    L = math.dist(a, b); n = n or round(L / .24); [k.beam(c, (a[0] + e * w / 2, a[1], a[2]), (b[0] + e * w / 2, b[1], b[2]), .05, .05, 0) for e in (1, -1)]; [k.beam(c, *[(a[0] + e * w / 2 + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t) for e in (1, -1)], .035, .035, 0) for t in [(i + .5) / n for i in range(n)]]
def luke(k, p, s=.34, c=EICHE2, rauch=False):
    """Dachluke mit Leiterende; rauch = Rauchloch mit Marke"""
    k.box(c, p, (s, .1, s), b=0); flach_oben(k, 0x1c1512, (p[0], p[1] + .105, p[2]), s * .5, 4); rauch and k.mark('smoke', (p[0], p[1] + .15, p[2]))
def dachsegel(k, p, w=1.1, d=.9, h=.62, ry=0, deck=D_TUCH, stange=EICHE2, neig=.16):
    """Sonnensegel auf vier Stangen, fällt nach vorn"""
    with k.at(p, ry): [k.rod(stange, (x * w * .46, 0, z * d * .44), (x * w * .46, h - z * neig / 2, z * d * .44), .03, 5) for x in (1, -1) for z in (1, -1)]; pultdach(k, (0, h + neig / 2, -d / 2), w, d, neig, 0, deck, .04, rand=None)
def block(k, p, w, d, h, wand, art='rund', c=LEHM, zh=.2, decke=None, so=None, band=None, **kw):
    """Baukörper mit Flachdach und Zinnenkranz. band = (Farbe, Netz) als Streifen unter der Krone. Gibt die Höhe der Dachfläche zurück"""
    with k.at(p):
        y = 0
        if so: so(k, w + .12, d + .12, .26); y = .2
        wand(k, (0, y, 0), w, h, d); y += h
        if band: k.box(tint(ZIEGEL, .8) if band[1] == 't' else band[0], (0, y - .17, 0), (w + .05, .14, d + .05), b=0, m=band[1])
        flachdach(k, (0, y, 0), w, d, art, c, zh, decke, **kw)
    return p[1] + y + .1
def front(k, p, w, d=.8, h=1.3, n=4, c=MARMOR, deck=D_PLATTE_T, dh=None, art='dorisch', feld=MARMOR2, r=.09, tiefe=None, stufen=2, zeichen=None, schild=.17, first=None, akro=None, ry=0):
    """Säulenvorhalle wie giebelfront, aber mit eigenem Zeichen, Firstfarbe und Firstzier akro(k, p). Gibt die Firsthöhe zurück"""
    dh = dh or w * .28
    with k.at(p, ry):
        for i in range(stufen): k.box(tint(c, .95 - .04 * i), (0, i * .09, d / 2 + .06), (w + .3 - i * .14, .09, d + .36 - i * .16), b=0)
        y = stufen * .09; [saeule(k, (-w / 2 + .12 + (w - .24) * i / (n - 1), y, d - .08), h, r, art, c) for i in range(n)]; k.box(c, (0, y + h, d / 2 - .02), (w + .1, .16, d + .12), b=0); flach(k, T, (0, y + h + .035, d + .045), w + .02, .085, m='t'); t = tiefe or d
        f = dach(k, (0, y + h + .16, d + .04 - t / 2), t, w, dh, PI / 2, .14, .06, deck=deck, kurve=1, sag=0, giebel=feld, fach=False, rand=c, first=first or tint(c, .95)); rel(k, c, (0, y + h + .14, d + .04), w + .2, .07, .1, b=.01)
        if feld == T:      # Giebelfeld und Firstband in Spielerfarbe (Dach selbst in eigener Farbe)
            g = dh * (w / 2) / (w / 2 + .14); faces(k, [(-w * .46, y + h + .2, d + .055), (w * .46, y + h + .2, d + .055), (0, y + h + .16 + g * .93, d + .055)], [(0, 1, 2)], [rgb(T)], 't'); k.box(T, (0, y + h + .2 + f, d + .04 - t / 2), (.24, .1, t + .34), b=0, m='t')
        schild and wappen(k, (0, y + h + .2 + dh * .3, d + .08), schild, zeichen=zeichen)
        if akro: akro(k, (0, y + h + .16 + f, d + .06)); [akro(k, (e * (w / 2 + .1), y + h + .16, d + .06)) for e in (1, -1)]
        return y + h + .16 + f
def giebelbau(k, A, p, w, d, h, rang=0, dh=None, n=4, wand=None, zeichen=None, schild=.2, tief=.75, art='dorisch', r=.09, po=.24, stufen=2, tuerw=.55, c=MARMOR, feld=MARMOR2, akro=None):
    """Tempelhaus: Stufenbau, Langhaus mit First nach vorn, Säulenvorhalle. d = Tiefe der Zelle, p = Mitte. Gibt (Sockel, First) als Höhen über Grund zurück"""
    with k.at(p):
        y = podest(k, (0, 0, tief / 2), w + .5, d + tief + .4, po, stufen, tint(c, .9), c); (wand or A.wand)(k, (0, y, 0), w, h, d); f = front(k, (0, y - .1, d / 2), w + .1, tief, h + .1, n, c, A.deck[rang], dh or w * .3, art, feld, r, d + tief, 1, zeichen or A.zeichen, schild, None, akro)
        A.tuer(k, (0, y, d / 2), tuerw, min(1.05, h * .82), 0); treppe(k, (0, 0, d / 2 + tief + .2), w * .6, max(2, round(po / .1)), c=c, h=po / max(2, round(po / .1)), tief=.17)
    return p[1] + y, p[1] + y - .1 + f
def laube(k, x, z, w=1.1, d=.7, h=.95, trauben=0x6c3f8e):
    """Weinlaube"""
    [k.beam(EICHE2, (x + a * w / 2, 0, z + b * d / 2), (x + a * w / 2, h, z + b * d / 2), .07, .07, 0) for a in (1, -1) for b in (1, -1)]; [k.beam(0x9a6a3c, (x - w / 2 - .1 + (w + .2) * i / 4, h + .02, z - d / 2 - .1), (x - w / 2 - .1 + (w + .2) * i / 4, h + .02, z + d / 2 + .1), .05, .05, 0) for i in range(5)]
    [k.blob(mix(BLATT, BLATT2, k.R()), (x + k.R(-.5, .5) * w, h + .07, z + k.R(-.5, .5) * d), (.2, .09, .17), 0, .1) for _ in range(6)]; [knauf(k, trauben, (x + k.R(-.42, .42) * w, h - .07, z + k.R(-.45, .45) * d), .05) for _ in range(5)]
def mosaik(k, p, w=1., d=.7, ry=0, c=0x3a3a44, zeichen=z_stern):
    """Kieselmosaik am Boden: dunkler Grund, heller Rahmen, Zeichen in der Mitte"""
    with k.at(p, ry): flach_oben_r(k, WEISS, .012, w, d); flach_oben_r(k, c, .02, w * .88, d * .84); flach_oben_r(k, WEISS, .027, w * .78, d * .7); flach_oben_r(k, c, .034, w * .73, d * .63)
    if zeichen:
        with k.at((p[0], p[1] + .0, p[2]), ry, 1, -PI / 2): zeichen(k, min(w, d) * .32)
def krieger(k, p, h=1., c=0xc98a3a, zeichen=z_lambda, schild=T, ry=0, speer=True):
    """Ehernes Standbild mit Rundschild und Helmbusch auf einem Sockel"""
    with k.at(p, ry):
        statue(k, (0, 0, 0), h, c, MARMOR2, speer); wappen(k, (-h * .17, h * .6, h * .13), h * .17, 0, zeichen=zeichen)
def mauer_niedrig(k, a, b, h=.5, c=(0xbab4aa, 0x9f9a91, 0xd0cabf), deckel=None, t=.15):
    """Hofmauer aus Bruchstein mit Deckplatte"""
    L = math.dist(a, b)
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), math.atan2(-(b[1] - a[1]), b[0] - a[0])):
        kern(k, c[0], L, h, t, .7, oben=False); [[rel(k, k.pick(c), (k.R(-.42, .42) * L, k.R(.05, h - .2), s * t / 2), k.R(.16, .26), .12, .025, 0 if s > 0 else PI) for _ in range(max(1, round(L * 2)))] for s in (1, -1)]; k.box(deckel or tint(c[2], 1.08), (0, h, 0), (L + .05, .07, t + .07), b=0)
def kruege(k, p, n=3, s=1., c=(TON, 0xb9583a, 0xd07f4c)): [amphore(k, (p[0] + (i % 2) * .17 - .05 * (i // 2), p[1], p[2] + (i // 2) * .16 + .05 * (i % 2)), s * k.R(.82, 1.02), c[i % len(c)]) for i in range(n)]
def schildwand(k, x0, x1, y, z, n=4, r=.15, zeichen=z_lambda, ry=0):
    """Schilde in einer Reihe an der Wand, jeder zweite aus Bronze"""
    for i in range(n): x = x0 + (x1 - x0) * i / max(1, n - 1); wappen(k, (x, y, z), r, ry, zeichen=zeichen) if i % 2 == 0 else dreh(k, [0xc98a3a, 0xa86c28, 0xd9a04c], [(r, 0), (r * 1.06, .03), (r * .8, .05), (0, .09)], 12, p=(x, y, z), r=(PI / 2, 0, 0))
def speere(k, a, b, n=5, h=1.5, c=0xa3adb8): [(k.rod(EICHE2, (a[0] + (b[0] - a[0]) * t, 0, a[1] + (b[1] - a[1]) * t), (a[0] + (b[0] - a[0]) * t, h, a[1] + (b[1] - a[1]) * t), .025, 4), k.cone(c, (a[0] + (b[0] - a[0]) * t, h, a[1] + (b[1] - a[1]) * t), .05, .2, 4)) for t in [i / (n - 1) for i in range(n)]]

def raute(k, x, y, r, c, z=.02): _f(k, [(x, y - r), (x + r * .8, y), (x, y + r), (x - r * .8, y)], c, z)
def rautenfries(k, w, d, y, h=.2, p=(0, 0), c=(WEISS, GOLD), n=None, seiten=(0, 1, 2, 3), grund=T):
    """Umlaufendes Band in Spielerfarbe mit Rauten im Wechsel"""
    for i, (L, q) in enumerate(((w, d), (d, w), (w, d), (d, w))):
        if i not in seiten: continue
        with k.at((p[0], y, p[1]), i * PI / 2), k.at((0, 0, q / 2 + .012)):
            flach(k, grund, (0, 0, 0), L + .02, h, m='t' if grund == T else 'v'); m = n or max(2, round(L / .36)); [raute(k, -L / 2 + L * (j + .5) / m, h / 2, h * .36, c[j % 2]) for j in range(m)]
def hohlkehle(k, w, d, y, c=MARMOR, p=(0, 0), s=1.):
    """Ausladendes Gesims (ägyptisch-punisch) in drei Stufen. Gibt die Oberkante zurück"""
    for i, (a, h) in enumerate(((.05, .07), (.15, .07), (.24, .06))): k.box(tint(c, (.9, 1, 1.05)[i]), (p[0], y, p[1]), (w + a * s, h * s, d + a * s), b=0); y += h * s
    return y
def schale(k, p, r=.3, c=0xc98a3a, rauch=False, feuer=True):
    """Feuerschale ohne Beine, für Türme, Pfeiler und Altäre"""
    with k.at(p):
        dreh(k, [c, c, 0xffa03a], [(r * .35, 0), (r, r * .95), (r * .85, r * .95), (0, r * .88)], 9); [knauf(k, 0xffa03a, (math.sin(a) * r * .32, r * 1.2, math.cos(a) * r * .32), r * .36, 'g') for a in (0, 2.1, 4.2)]
        feuer and k.mark('fire', (0, r * 1.15, 0)); rauch and k.mark('smoke', (0, r * 1.6, 0))
def elefant_(k, p, ry=0, s=1., decke=True, turm_=False, c=0x8a8480, ruestung=False):
    """Stehender Kriegselefant für Höfe und Torbauten (feste Figur, ohne bewegliche Teile)"""
    with k.at(p, ry, s):
        for x, z in ((.2, .34), (-.2, .34), (.2, -.36), (-.2, -.36)): dreh(k, [tint(c, .8), c], [(.13, 0), (.11, .1), (.13, .6)], 7, p=(x, 0, z))
        rohr(k, c, [(0, .84, -.62, .1, .12), (0, .86, -.5, .29, .3), (0, .9, -.1, .33, .34), (0, .92, .3, .29, .31), (0, 1.0, .5, .18, .22)], 10, 1, up=(0, 1, 0)); kugel(k, tint(c, 1.06), (0, 1.12, .68), (.2, .24, .22), 9)
        rohr(k, tint(c, 1.04), [(0, 1.08, .84, .1, .1), (0, .82, .98, .075, .075), (0, .5, 1.0, .055, .055), (0, .3, 1.1, .045, .045), (0, .32, 1.2, .035, .035)], 7, 1)
        for e in (1, -1): faces(k, [(e * .16, 1.28, .62), (e * .44, 1.32, .5), (e * .5, 1.05, .46), (e * .36, .8, .52), (e * .16, .95, .64)], [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], [rgb(tint(c, .92))] * 2); rohr(k, 0xefe2c2, [(e * .1, .95, .82, .035, .035), (e * .15, .82, 1.0, .03, .03), (e * .14, .86, 1.16, .008, .008)], 5, 1)
        if decke: pts = [(.36, .62), (.36, .95), (.24, 1.2), (0, 1.27), (-.24, 1.2), (-.36, .95), (-.36, .62)]; faces(k, [(x, y, z) for z in (.22, -.38) for x, y in pts], [(i, i + 1, 8 + i, 7 + i) for i in range(6)] + [(7 + i, 8 + i, i + 1, i) for i in range(6)], [rgb(tint(ZIEGEL, .75))] * 12, 't'); [leiste(k, GOLD, (e * .37, .62, .22), (e * .37, .62, -.38), .07, .02, (e, 0, 0)) for e in (1, -1)]; flach(k, GOLD, (0, 1.16, .885), .16, .14, 0)
        if turm_: k.box(EICHE2, (0, 1.24, -.08), (.56, .1, .62), b=0); [k.box(0x9a6a3c, (x, 1.34, z), d, b=0) for x, z, d in ((.26, -.08, (.05, .34, .62)), (-.26, -.08, (.05, .34, .62)), (0, .21, (.56, .34, .05)), (0, -.37, (.56, .34, .05)))]; zinnen(k, .56, .62, 1.66, (0, -.08), c=EICHE2, s=.12, h=.1, abst=.24, t=.05); wappen(k, (0, 1.5, .24), .12); [wappen(k, (e * .29, 1.5, -.08), .12, e * PI / 2) for e in (1, -1)]
def schiff(k, p, ry=0, s=1., c=(0x8a5a34, 0x6b4426), segel=True, auge=True, mast=True, pferd_=True):
    """Punisches Rundschiff mit Pferdekopf am Bug (hippos), Streifensegel in Spielerfarbe"""
    with k.at(p, ry, s):
        R = [(-1.0, .07, .62, .34), (-.75, .24, .42, .1), (-.3, .34, .34, .0), (.2, .34, .34, .0), (.65, .24, .42, .08), (.95, .06, .62, .3)]; V = []
        for z, b, h, u in R: V += [(-b, h, z), (-b * .7, (h + u) / 2 - .04, z), (0, u, z), (b * .7, (h + u) / 2 - .04, z), (b, h, z)]
        F, C = [], []
        for i in range(5):
            for j in range(4): F.append((5 * i + j, 5 * i + 5 + j, 5 * i + 6 + j, 5 * i + 1 + j)); C.append(rgb(tint(c[j in (1, 2)], k.R(.93, 1.07))))
        koerper(k, V, F + [(0, 1, 2, 3, 4), (25, 26, 27, 28, 29)], C + [rgb(c[0])] * 2); faces(k, V, [(5 * i, 5 * i + 5, 5 * i + 9, 5 * i + 4) for i in range(5)], [rgb(tint(0xb98a5a, 1 + .05 * (i % 2))) for i in range(5)])
        for e in (1, -1): [leiste(k, GOLD if t else 0xefe2c2, (e * a[1] * 1.02, a[2] - .03 - t * .07, a[0]), (e * b[1] * 1.02, b[2] - .03 - t * .07, b[0]), .05, .03, (e, 0, 0)) for t in (0, 1) for a, b in zip(R[1:4], R[2:5])]
        if pferd_: rohr(k, c[0], [(0, .5, .9, .06, .08), (0, .8, 1.08, .055, .075), (0, 1.0, 1.08, .05, .07), (0, 1.02, 1.2, .04, .05), (0, .96, 1.32, .03, .035)], 6, 1); [k.cone(c[1], (e * .03, 1.06, 1.06), .025, .09, 4) for e in (1, -1)]
        rohr(k, c[0], [(0, .5, -.92, .05, .07), (0, .85, -1.12, .04, .06), (0, 1.0, -1.0, .03, .05), (0, .95, -.88, .02, .03)], 5, 1); [k.rod(0xb98a5a, (e * .3, .36, z), (e * .72, .06, z - .16), .016, 4) for e in (1, -1) for z in (-.45, -.15, .15, .45)]
        if mast: k.rod(EICHE2, (0, .1, 0), (0, 1.75, 0), .035, 5); k.rod(EICHE2, (-.62, 1.5, .04), (.62, 1.5, .04), .025, 5)
        if segel: tt = [(x, y) for y in (1.48, 1.1, .72) for x in (-.56, -.28, 0, .28, .56)]; Z = lambda x, y: .06 + .16 * (1 - abs(x) / .56 * .6) * (1 if y == 1.1 else .45 if y < 1 else 0); [faces(k, [(x, y, Z(x, y)) for x, y in tt], [(5 * r + i, 5 * r + 5 + i, 5 * r + 6 + i, 5 * r + 1 + i) for r in (0, 1)] + [(5 * r + 1 + i, 5 * r + 6 + i, 5 * r + 5 + i, 5 * r + i) for r in (0, 1)], [rgb(tint(ZIEGEL, .72)) if i % 2 == 0 else rgb(WEISS)] * 4, 't' if i % 2 == 0 else 'v') for i in range(4)]
def palmette(k, p, s=.2, c=GOLD):
    """Palmette als Firstzier griechischer Giebel (akro=palmette)"""
    with k.at(p):
        for a, l in ((0, 1.), (.55, .85), (-.55, .85), (1.1, .62), (-1.1, .62)): faces(k, [(0, 0, .02), (math.sin(a - .2) * s * l * .7, math.cos(a - .2) * s * l * .7, .02), (math.sin(a) * s * l, math.cos(a) * s * l, .0), (math.sin(a + .2) * s * l * .7, math.cos(a + .2) * s * l * .7, .02), (0, 0, -.02)], [(3, 2, 1, 0), (4, 1, 2, 3)], [rgb(c)] * 2)
        knauf(k, c, (0, .02, 0), s * .28)
def tholos(k, p, r=1., h=1.1, n=12, dh=.6, deck=D_PLATTE_T, c=MARMOR, art='ionisch', zelle=True, wand=None, rs=.08, po=.25, fries=True, knopf_=GOLD, tuer=None):
    """Rundtempel: Stufenring, Säulenkranz, runde Zelle, Kegeldach mit Knauf. Gibt die Spitze zurück"""
    with k.at(p):
        dreh(k, [tint(c, .86), tint(c, .95), c], [(r * 1.26, 0), (r * 1.25, po * .5), (r * 1.17, po * .5), (r * 1.16, po), (0, po)], max(14, n * 2)); zelle and dreh(k, [wand or c, wand or c], [(r * .68, po), (r * .67, po + h)], 16); [saeule(k, (math.sin(a) * r, po, math.cos(a) * r), h, rs, art, c, GOLD) for a in [(i + .5) / n * TAU for i in range(n)]]
        y = po + h; dreh(k, [c, c, c], [(r * .88, y - .04), (r * 1.1, y - .04), (r * 1.11, y + .2), (r * .9, y + .2)], n * 2); fries and dreh(k, tint(ZIEGEL, .7), [(r * 1.115, y + .03), (r * 1.115, y + .15)], n * 2, 't'); spitzdach(k, (0, y + .2, 0), r * 1.26, dh, n=n, deck=deck, spitze=False, m=deck.m); knopf_ and (dreh(k, knopf_, [(.05, y + .14 + dh), (.1, y + .2 + dh), (.04, y + .28 + dh), (.08, y + .36 + dh), (0, y + .46 + dh)], 8)); tuer and tuer(k, (0, po, r * .675), .42 * min(1.4, r), h * .8)
    return p[1] + y + .2 + dh
def grabhuegel(k, p, r=1.5, h=1.3, gras=(0x7f9a4a, 0x6c8a3e, 0x93aa58), stein=MARMOR2, n=18):
    """Grabhügel: Steinkranz und Graskuppe"""
    with k.at(p): dreh(k, [tint(stein, .9), stein], [(r * 1.03, 0), (r * 1.02, .2), (r * .96, .24)], n); dreh(k, [gras[1], gras[0], gras[2], gras[0]], [(r * .98, .2), (r * .86, h * .55), (r * .6, h * .84), (r * .3, h * .97), (0, h)], n)
def gestreckt(fn, x=1., y=1., z=1., **zusatz):
    """Ein fertiges Gebäude samt Marken leicht strecken oder stauchen, damit es ins alte Maß passt; feuer=(x, 0, z) setzt dazu eine Herdstelle"""
    def g(k):
        with k.at((0, 0, 0), 0, (x, y, z)): fn(k)
        f = zusatz.get('feuer'); f and herdstelle(k, f, .18); f and k.smoke.__setitem__(slice(1, None), [])
    return g
def rundpferch(k, p, r=1.3, zaun=None, offen=0., weit=.5, n=14, h=.4, c=(0x8f6238, 0x6b4428)):
    """Runder Pferch: Bogen von Zaunstücken zaun(k, a, b), Öffnung der Breite weit (Winkel) in Richtung offen (0 = nach vorn). Ohne zaun Holzpfosten mit zwei Querstangen"""
    W = [offen + weit / 2 + (TAU - weit) * i / n for i in range(n + 1)]; P = [(p[0] + math.sin(a) * r, p[2] + math.cos(a) * r) for a in W]
    for a, b in zip(P, P[1:]):
        if zaun: zaun(k, a, b); continue
        k.beam(c[0], (a[0], 0, a[1]), (a[0], h + .12, a[1]), .09, .09, 0); [k.beam(c[i], (a[0], y, a[1]), (b[0], y, b[1]), .05, .07, 0) for i, y in enumerate((h * .45, h * .95))]
    zaun or k.beam(c[0], (P[-1][0], 0, P[-1][1]), (P[-1][0], h + .12, P[-1][1]), .09, .09, 0)
def strohdach(k, p, R, h, l=0., ry=0, n=18, rows=5, band=(2,), kurve=1.08, dick=.075, c=(0xe2c27c, 0xd2ae66, 0xecd092), innen=.72, zacken=True, krone=True):
    """Dickes Reetdach aus Lagen: Kegel (l=0) oder Langdach mit runden Enden (l = halbe Firstlänge entlang x). band = Lagen in Spielerfarbe mit Zackenrand, R = Radius der Traufe; band = {Lage: Farbe} färbt Lagen fest (Moos, dunkles Stroh) statt in Spielerfarbe"""
    H = n // 2; m = max(1, round(l * 2 / .5)) if l else 0
    def ring(f, o=0., za=0.):
        P = []
        for q, (a0, s) in enumerate(((0, 1), (PI, -1))):
            A = [a0 + PI * i / H for i in range(H + 1)] if l else [a0 + PI * i / H for i in range(H)]
            P += [(s * l + math.sin(a) * R * f, math.cos(a) * R * f) for a in A]; z = -R * f if s > 0 else R * f; P += [(s * l * (1 - 2 * i / m), z) for i in range(1, m)] if l else []
        N = len(P); return [(x * (1 + za * (i % 2) * .05), h * (1 - min(1, f)) ** kurve - max(0, f - 1) * h * 1. + o - za * (i % 2) * .05 * h, z * (1 + za * (i % 2) * .05)) for i, (x, z) in enumerate(P)]
    with k.at(p, ry):
        for j in range(rows):
            f0, f1 = j / rows, (j + 1) / rows; fest = band.get(j) if isinstance(band, dict) else None; t = j in band and fest is None; A = ring(f0, dick * .25); B = ring(f1, dick, 1. if zacken and (t or j == rows - 1) else 0.); C = ring(f1, 0 if j == rows - 1 else dick * .2, 1. if zacken and (t or j == rows - 1) else 0.); N = len(A); q = lambda g: [(i, (i + 1) % N, N + (i + 1) % N, N + i) for i in range(N)]
            faces(k, A + B, [f[::-1] for f in q(0)], [rgb(tint(ZIEGEL if t else fest if fest is not None else c[(i * 7 + j * 3) % len(c)], k.R(.66, .8) if t else k.R(.94, 1.06))) for i in range(N)], 't' if t else 'v'); faces(k, B + C, [f[::-1] for f in q(0)], [rgb(tint(ZIEGEL, .5) if t else tint(fest if fest is not None else c[1], .72))] * N, 't' if t else 'v')
        E, I = ring(1.0, 0), ring(innen, -.0); N = len(E); faces(k, E + [(x, -.02, z) for x, _, z in I], [(i, (i + 1) % N, N + (i + 1) % N, N + i) for i in range(N)], [rgb(0x6a5030)] * N)
        if l: rohr_ = [(-l - .06 + (2 * l + .12) * i / 6, h + dick * .5, 0) for i in range(7)]; [k.beam(c[i % 2], rohr_[i], rohr_[i + 1], .2, .16, 0) for i in range(6)]; [k.beam(0x7a5230, (x, h + dick * .2, -.13), (x, h + dick * .2 + .12, .13), .05, .05, 0) for x in [-l + 2 * l * i / 4 for i in range(5)]]
        elif krone: dreh(k, [c[1], c[0], c[2], c[1]], [(R * .13, h * .9), (R * .15, h + .03), (R * .07, h + .12), (R * .1, h + .26)], 9)
def hoerner(k, p, s=.5, ry=0, c=0x6b4426, kopf=True):
    """Gekreuzte Giebelbretter mit eingerollten Enden"""
    with k.at(p, ry):
        for e in (1, -1): k.beam(c, (-e * s * .55, -s * .55, e * .02), (e * s * .62, s * .62, e * .02), .1, .06, 0); kopf and [k.beam(c, (e * s * a, s * b, e * .02), (e * s * a1, s * b1, e * .02), .08, .06, 0) for a, b, a1, b1 in ((.6, .6, .95, .68), (.93, .68, .98, .42))]
def schnitzpfahl(k, p, h=1.7, zeichen=None, c=0x8a5a34, tier=True):
    """Bemalter Schnitzpfahl mit Kerben, Ringen in Spielerfarbe und Scheibe obenauf"""
    with k.at(p):
        dreh(k, [c, tint(c, 1.12), c], [(.13, 0), (.11, h * .5), (.12, h)], 7); [dreh(k, tint(ZIEGEL, .7), [(.135, y), (.135, y + .12)], 7, 't') for y in (h * .28, h * .7)]; dreh(k, 0xf0e2c0, [(.13, h * .49), (.13, h * .55)], 7)
        if zeichen: dreh(k, [GOLD, GOLD], [(.27, -.035), (.27, .035), (0, .035)], 14, p=(0, h + .2, 0), r=(PI / 2, 0, 0)); dreh(k, [GOLD], [(.27, -.035), (0, -.035)], 14, p=(0, h + .2, 0), r=(PI / 2, 0, 0)); [wappen(k, (0, h + .2, e * .045), .21, 0 if e > 0 else PI, zeichen=zeichen) for e in (1, -1)]
def menhir(k, p, h=1.1, w=.36, c=0x9a968f, ry=0., moos=True):
    """Aufrechter Stein, leicht schief; k.R streut"""
    with k.at(p, ry): V = [(x * w * a, y * h, z * w * .62 * a) for y, a in ((0, .55), (.45, .52), (.85, .4), (1.0, .2)) for x, z in ((1, 1), (-1, 1), (-1, -1), (1, -1))]; V = [(x + (y / h) * .05, y + (x * .25 if y > h * .9 else 0), z) for x, y, z in V]; koerper(k, V, [(4 * j + i, 4 * j + (i + 1) % 4, 4 * j + 4 + (i + 1) % 4, 4 * j + 4 + i) for j in range(3) for i in range(4)] + [(12, 13, 14, 15)], [rgb(tint(c, 1 + .07 * ((i * 5 + j) % 4 - 1.5) * .7)) for j in range(3) for i in range(4)] + [rgb(tint(c, 1.15))]); moos and flach(k, 0x7f9a4a, (0, h * .05, w * .345), w * .5, h * .16)
def schwein(k, p, ry=0, c=0xd9a08c, s=1.):
    with k.at(p, ry, s): kugel(k, c, (0, .17, 0), (.11, .11, .2), 8); kugel(k, tint(c, 1.05), (0, .17, .2), (.07, .07, .08), 7); dreh(k, tint(c, .8), [(.035, 0), (.035, .05), (0, .05)], 6, p=(0, .15, .25), r=(PI / 2, 0, 0)); [k.cone(tint(c, .85), (e * .05, .22, .18), .03, .07, 4) for e in (1, -1)]; [k.box(tint(c, .8), (e * .06, 0, z), (.04, .1, .04), b=0) for e in (1, -1) for z in (-.1, .1)]
def eberstatue(k, p, s=1., ry=0, c=0xc98a3a):
    """Bronzener Eber mit Borstenkamm auf einer Stange oder einem Sockel"""
    with k.at(p, ry, s):
        rohr(k, c, [(0, .2, -.34, .03, .04), (0, .22, -.27, .1, .11), (0, .24, 0, .12, .14), (0, .26, .18, .11, .13), (0, .22, .32, .07, .08), (0, .18, .44, .045, .05), (0, .17, .46, .03, .03)], 8, 1, up=(0, 1, 0)); [k.cone(tint(c, 1.15), (0, .33 + .03 * math.sin(i), -.22 + i * .07), .03, .15, 4) for i in range(7)]; [k.box(tint(c, .85), (e * .07, 0, z), (.05, .17, .06), b=0) for e in (1, -1) for z in (-.2, .17)]; [k.cone(0xf2e6c8, (e * .05, .17, .4), .016, .1, 4, (0, 0, -e * .5)) for e in (1, -1)]
def torloewe(k, p, s=1., ry=0, c=0xb9b2a6, maehne=None, block_=True):
    """Steinlöwe, der nach vorn aus einem Block tritt (hethitische Tore): Kopf mit offenem Maul, Mähne aus Zotteln, Vorderbeine"""
    m = maehne or tint(c, .86)
    with k.at(p, ry, s):
        block_ and k.box(tint(c, .9), (0, 0, -.16), (.62, 1.05, .34), b=.04); koerper(k, [(x * a, y, z) for y, a, z0, z1 in ((.3, .2, -.05, .12), (.62, .23, -.05, .17), (.95, .19, -.05, .12)) for x, z in ((1, z1), (-1, z1), (-1, z0), (1, z0))], [(4 * j + i, 4 * j + (i + 1) % 4, 4 * j + 4 + (i + 1) % 4, 4 * j + 4 + i) for j in range(2) for i in range(4)] + [(8, 9, 10, 11), (3, 2, 1, 0)], [rgb(tint(c, 1 + .04 * (i % 3))) for i in range(10)])
        for e in (1, -1): k.beam(c, (e * .13, 0, .1), (e * .13, .5, .1), .13, .14, .02); k.box(tint(c, 1.06), (e * .13, 0, .17), (.16, .09, .2), b=.02); [k.box(tint(c, .7), (e * .13 + x, .02, .272), (.012, .05, .01), b=0) for x in (-.03, .03)]
        for r, y, z, q in ((.27, .84, .1, 10), (.23, .86, .17, 9)): [k.box(m if (i + q) % 2 else tint(m, 1.12), (math.sin(a) * r * .82, y + math.cos(a) * r * .82 - .05, z), (.13, .12, .1), (0, 0, -a), b=0) for i, a in enumerate([(i + .5) / q * TAU for i in range(q)])]
        k.box(tint(c, 1.05), (0, .72, .24), (.26, .25, .2), b=.05); k.box(tint(c, 1.12), (0, .8, .36), (.17, .1, .12), b=.03); k.box(0x3a2622, (0, .735, .345), (.13, .07, .08), b=0); k.box(tint(c, 1.05), (0, .69, .35), (.15, .05, .1), b=.02); [k.cone(0xf2ead8, (e * .045, .79, .405), .014, -.05, 4) for e in (1, -1)]; k.box(0x4a4340, (0, .865, .415), (.07, .035, .02), b=0)
        for e in (1, -1): knauf(k, 0xf4efe2, (e * .075, .905, .345), .035); knauf(k, 0x26201e, (e * .078, .905, .372), .018); k.box(tint(c, .95), (e * .14, .93, .2), (.07, .1, .05), b=.02)
def rundzinnen(k, w, d, y, p=(0, 0), c=T, s=.34, h=.3, abst=.42, t=.16, seiten=(0, 1, 2, 3), rand=None):
    """Hethitische Mauerkrone: hohe runde Zinnen wie Zungen, auf Wunsch in Spielerfarbe"""
    O = [(-.5, 0), (.5, 0), (.5, .42), (.38, .78), (0, 1.), (-.38, .78), (-.5, .42)]; n = len(O)
    for q in seiten:
        L, tt, ry = ((w, d, 0), (d, w, PI / 2), (w, d, PI), (d, w, -PI / 2))[q]; m = max(1, round(L / abst))
        with k.at((p[0], y, p[1]), ry):
            for i in range(m + 1):
                x = -L / 2 + L * i / m
                if i == m and len(seiten) > 1: continue
                f = 1.06 if (i + q) % 2 else .94; V = [(x + a * s, b * h, tt / 2 - t / 2 + e) for e in (t / 2, -t / 2) for a, b in O]; F = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(j, j + n, (j + 1) % n + n, (j + 1) % n) for j in range(1, n)]; cc = tint(ZIEGEL, .72 * f) if c == T else tint(c, f); koerper(k, V, [F[0], F[1]] + [(j, (j + 1) % n, (j + 1) % n + n, j + n) for j in range(n)], cc, 't' if c == T else 'v')
def standarte(k, p, h=1.7, art='hirsch', ry=0):
    """Bronzestandarte aus Alaca Höyük: Strahlenscheibe oder Hirsch im Reif auf hoher Stange"""
    G = 0xc98a3a
    with k.at(p, ry):
        k.rod(EICHE2, (0, 0, 0), (0, h, 0), .035, 6); k.box(0x8f8a84, (0, 0, 0), (.24, .12, .24), b=.02); A = [(math.sin(a) * .26, h + .24 + math.cos(a) * .26, 0) for a in [i / 14 * TAU for i in range(14)]]; [k.beam(G, A[i], A[(i + 1) % 14], .045, .045, 0) for i in range(14)]
        if art == 'sonne': dreh(k, [GOLD, GOLD], [(.14, -.02), (.14, .02), (0, .04)], 12, p=(0, h + .24, 0), r=(PI / 2, 0, 0)); [k.beam(GOLD, (math.sin(a) * .1, h + .24 + math.cos(a) * .1, 0), (math.sin(a) * .25, h + .24 + math.cos(a) * .25, 0), .03, .03, 0) for a in [i / 8 * TAU for i in range(8)]]
        else: k.beam(GOLD, (-.11, h + .2, 0), (.1, h + .22, 0), .09, .07, 0); k.beam(GOLD, (.08, h + .22, 0), (.13, h + .33, 0), .05, .05, 0); k.beam(GOLD, (.12, h + .33, 0), (.19, h + .31, 0), .04, .04, 0); [k.beam(GOLD, (x, h + .2, 0), (x, h + .03, 0), .025, .025, 0) for x in (-.09, -.05, .05, .09)]; [k.beam(GOLD, (.12, h + .35, 0), (.12 + dx, h + .47, e * .05), .02, .02, 0) for e in (1, -1) for dx in (-.07, .04)]
        flach(k, tint(ZIEGEL, .72), (0, h - .42, .03), .2, .36, m='t'); flach(k, tint(ZIEGEL, .72), (0, h - .42, -.03), .2, .36, PI, m='t')
def streitwagen(k, p, ry=0, s=1., c=T, holz=0x8a5a34, n=6):
    """Abgestellter Streitwagen für Höfe und Ställe"""
    with k.at(p, ry, s):
        k.box(holz, (0, .3, 0), (.75, .06, .6), b=0); [rad_(k, (e * .46, .3, 0), .3, c=holz, n=n * 2) for e in (1, -1)]; k.beam(tint(holz, .8), (0, .33, .25), (0, .12, 1.3), .07, .07, 0)
        for a, b in (((-.37, -.28), (-.37, .2)), ((-.37, .2), (-.2, .32)), ((-.2, .32), (.2, .32)), ((.2, .32), (.37, .2)), ((.37, .2), (.37, -.28))): L = math.hypot(b[0] - a[0], b[1] - a[1]); mx, mz = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; r = math.atan2(mx if abs(mx) > .01 else 0, mz if abs(mz) > .05 else 0) if abs(a[0] - b[0]) > .01 else (PI / 2 if mx > 0 else -PI / 2); k.box(tint(ZIEGEL, .72) if c == T else c, (mx, .36, mz), (L, .36, .05), (0, r, 0), b=0, m='t' if c == T else 'v'); k.box(tint(holz, 1.1), (mx, .7, mz), (L + .03, .05, .08), (0, r, 0), b=0)
# ---------- Truppen (Figurenmaße aus stilkit.py) ----------
def pilos(k, c=None, band=None, busch=None, h=1.):
    """Kegelhelm oder Filzkappe der Griechen; busch = Rossbusch, der von der Spitze nach hinten fällt"""
    import stilkit as K; c = K.M_BRONZE if c is None else c
    with K.im_kopf(k):
        K.haube(k, c, [(.084, .098), (.0905, .103), (.0905, .112), (.082, .135), (.066, .135 + .038 * h), (.042, .135 + .08 * h), (.018, .135 + .112 * h), (0, .135 + .12 * h)], .045)
        band is not None and K.reifband(k, band, .118, .0885, .016); y = .135 + .112 * h
        busch is not None and rohr(k, busch, [(0, y - .01, .0, .012, .012), (0, y + .045, -.015, .026, .024), (0, y + .035, -.07, .034, .03), (0, y - .05, -.115, .032, .028), (0, y - .15, -.125, .008, .008)], 10, 3, K.mt(busch), (1.1, .75), fold=lambda t, h_: 1 + .1 * math.cos(h_ * 5 + t * 6))
def exomis(k, c, haut, saum=None, y=.16, s=-1):
    """Arbeitskittel, der eine Schulter frei lässt"""
    import stilkit as K; K.nackt(k, haut); K.hemd(k, c, 1.05, 1.07, unten=.26); K.schoss(k, c, y, .136, .29, 8, .05, saum)
def himation(k, c, rand=None):
    """Mantel, schräg über die linke Schulter geworfen, mit hängendem Ende vorn"""
    import stilkit as K; rohr(k, c, [(-.07, .505, -.05, .032, .024), (-.095, .515, .01, .036, .024), (-.06, .46, .085, .036, .018), (.01, .39, .115, .038, .016), (.08, .32, .085, .038, .018), (.115, .29, .01, .034, .02), (.08, .32, -.085, .034, .018), (-.01, .42, -.1, .034, .018), (-.07, .505, -.05, .03, .022)], 9, 2, K.mt(c), (.75, 1.12), fold=lambda t, h: 1 + .1 * math.cos(h * 3 + t * 20))
    K.tuch(k, c, lambda u, v: (.085 + .035 * math.sin(u * PI), .31 - .2 * v, .09 - .16 * u + .012 * math.sin(u * 14)), 6, 3)
def zeichenschild(k, H, zeichen, r=.17, c=T, rand=None, reiter=False, ring=None, form="rund", g=None, wolb=.03, zr=.72, **kw):
    """Schild mit großem Zeichen; zu Pferd reiter=True. ring = zweite Farbe am Rand"""
    import stilkit as K; rand = K.M_BRONZE if rand is None else rand; g = g or (r, r); p = (-.1, H[1], H[2]) if reiter else (-.045, H[1], H[2] + .05)
    def z_(k):
        if zeichen: BOG[0] = (*g, wolb); zeichen(k, min(g) * zr); BOG[0] = None
    K.schild(k, p, form, g, -1.05 if reiter else -.4, farben=K.muster('ring', c, ring) if ring is not None else c, rand=rand, wolb=wolb, buckel=None, zeichen=z_, **kw)
# ---------- Belagerungsgeräte (Maße aus stilgkit.py) ----------
def flachzeichen(f, c=None, s=1.):
    """Zeichen für die Schilde der Geräte: liegt dicht auf statt auf Abstand wie am Haus"""
    def g(k, r):
        with k.at((0, 0, -.036)): f(k, r * s, *([c] if c is not None else []))
    return g
def helmkopf(c=None, busch=T, s=2.3, art='korinther'):
    """Rammkopf als eiserner Krieger: Helm (korinther | phrygerhelm | pilos) über einem dunklen Gesicht mit Keil"""
    def g(k, A):
        import stilkit as K; h = K.M_BRONZE if c is None else c
        with k.at((0, -.615 * s, .02), 0, s): kugel(k, K.tint(h, .6), (0, .615, .012), (.068, .085, .07), 9); getattr(K, art)(k, h, busch)
        K.platte(k, K.tint(h, 1.1), [(-.035 * s / 2, -.05 * s), (.035 * s / 2, -.05 * s), (.05 * s / 2, .01 * s), (-.05 * s / 2, .01 * s)], .1 * s, (0, 0, .07 * s))
    return g
def karohose(k, c=T, c2=0xf0e6cc, schuh=0x4a2f1e, faden=None, weite=1.):
    """Weite karierte Hose (Gallier) über flachen Schuhen, am Knöchel gebunden"""
    import stil, stilkit as K; fein = stil.FEIN[0]; n = 16 if fein else 8; Y = ((.025, .054), (-.03, .06), (-.075, .064), (-.12, .066), (-.16, .062), (-.195, .05), (-.215, .037)) if fein else ((.02, .055), (-.07, .063), (-.15, .063), (-.215, .038))
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * K.HX, K.HIP, 0)), k.at((0, 0, 0), 0, (.94, (K.HIP + K.UP) / K.HIP, 1)): K.rohr(k, schuh, [(s * .004, -.25, -.048, .022, .018), (s * .004, -.24, -.03, .038, .034), (s * .006, -.242, .01, .039, .032), (s * .01, -.252, .055, .043, .02), (s * .012, -.258, .1, .016, .007)], 12, 2, K.mt(schuh), up=(0, 1, 0)), K.gitter(k, [[(s * .005 + math.sin(a / n * TAU) * r * weite, y, .005 + math.cos(a / n * TAU) * r * 1.06 * weite) for a in range(n)] for y, r in Y], lambda j, a: (c if (a // (2 if fein else 1) + j) % 2 else c2, 1.04 - .05 * j))
def torques(k, c=None):
    """Offener Halsring mit Kugeln"""
    import stilkit as K; c = c or K.M_GOLD; K.rohr(k, c, [(math.sin(a) * .074, .508 - .018 * math.cos(a), math.cos(a) * .078 + .006, .0095, .0095) for a in [.35 + i * (TAU - .7) / 12 for i in range(13)]], 7, 1, up=(0, 1, 0)); [K.kugel(k, c, (s * .027, .49, .081), (.016, .016, .014), 8) for s in (1, -1)]
@contextlib.contextmanager
def grob(k, nah=0, fern=.045, fein=None):
    """with grob(k, .03, .05): … – Mannschaft, zweites Pferd und anderes, was nur mitfährt: Punkte im Abstand der Zelle verschmelzen (0 = gar nicht). Dünne Stücke (Lanzen, Riemen) und Beine bleiben, wie sie sind. fein=False baut auch nah in der einfachen Fassung"""
    from stil import FEIN
    alt = FEIN[0]; z = nah if alt else fern; n0 = {c: (len(x[0]), len(x[1])) for c, x in k.L.items()}; m = len(vars(k).setdefault('stuecke', []))
    if fein is False: FEIN[0] = False
    vor = getattr(k, '_grob', 0); k._grob = vor or (2 if alt else 1)
    try: yield k
    finally: FEIN[0] = alt; k._grob = vor
    z and verschmelzen(k, z, m, n0, 0 if alt else .075)
def mager(fn, nah=1., fern=1.):
    """FIG = {n: mager(f) …}: liegt eine Figur über der Obergrenze, verschmelzen erst nahe Punkte in kleinen Schritten, statt dass kuerzen() ganze Teile wegwirft. nah, fern = Anteil der Grenze, auf den gespart wird (wenn sonst die Datei zu groß würde)"""
    def g(k):
        from stil import FEIN, GRENZE
        fn(k); summe = lambda: sum(len(f) - 2 for x in k.L.values() for f in x[1])
        for z in (.006, .009, .012, .015, .019, .023) if FEIN[0] else (.012, .016, .02, .025, .031, .038, .046, .056):
            if summe() <= GRENZE[FEIN[0]]['leg2' in k.L] * (nah if FEIN[0] else fern): break
            verschmelzen(k, z, weg=0 if FEIN[0] or z < .03 else z * 1.6)
    return g
def schlank(P):
    """Gerades, dünnes Stück (Schaft, Stiel, Pfeil), auch wenn es schräg liegt"""
    c = [sum(x) / len(P) for x in zip(*P)]; A = max(P, key=lambda p: math.dist(p, c)); B = max(P, key=lambda p: math.dist(p, A)); l = math.dist(A, B); return l > .12 and all(math.dist(p, A) ** 2 - (sum((x - a) * (b - a) for x, a, b in zip(p, A, B)) / l) ** 2 < .032 ** 2 for p in P)
def verschmelzen(k, z, m=0, n0={}, weg=0):
    """Punkte jedes Stücks ab Nummer m auf ein Raster der Weite z zusammenziehen; dünne Stücke, geschützte Zeichen und Beine bleiben. weg = kleinere Stücke ganz weglassen"""
    from stil import FEIN
    neu, k.stuecke[m:] = k.stuecke[m:], []
    for cur in {s[0] for s in neu}:
        v, f, col, mat = k.L[cur]; v0, f0 = n0.get(cur, (0, 0)); D = 2 if cur.startswith(('leg', 'wheel')) else 0; NV, NF, NC, NM, G, W = [], [], [], [], {}, {}
        for c, a, n, gr, d, fest in neu:
            if c != cur or not n: continue
            U = sorted({i for g in f[a:a + n] for i in g}); e = sorted(max(v[i][j] for i in U) - min(v[i][j] for i in U) for j in range(3)); duenn = D or not m and not FEIN[0] and cur.startswith('arm') and schlank([v[i] for i in U]) or e[1] < z * 1.3 or fest and z < .04 or fest == 2; b = len(NF); seen = set()
            if e[2] < weg and not D and not (fest and z < .04 or fest == 2): continue
            eigen = (a,) if not m and not FEIN[0] and cur.startswith('arm') else ()      # fern: Vorder- und Rückseite eines Fahnentuchs bleiben getrennt, sonst fehlt eine
            for i in U:
                key = ('einzeln', i) if duenn else eigen + tuple(round(x / z) for x in v[i])
                if key not in G: G[key] = [len(G), [0, 0, 0], 0]
                g = G[key]; W[i] = g[0]; g[1] = [x + y for x, y in zip(g[1], v[i])]; g[2] += 1
            for g, cc, mm in zip(f[a:a + n], col[a:a + n], mat[a:a + n]):
                q_ = [W[i] for i in g]; q_ = [x for i, x in enumerate(q_) if x != q_[i - 1]]
                if len(set(q_)) < 3 or len(set(q_)) < len(q_): continue
                j = q_.index(min(q_)); t = tuple(q_[j:] + q_[:j])
                if t in seen: continue
                seen.add(t); NF.append([v0 + x for x in q_]); NC.append(cc); NM.append(mm)
            k.stuecke.append((cur, f0 + b, len(NF) - b, gr, sum(len(x) - 2 for x in NF[b:]), fest))
        v[v0:] = [tuple(x / g[2] for x in g[1]) for g in G.values()]; f[f0:], col[f0:], mat[f0:] = NF, NC, NM
def leute(k, p, ry, koerper, haltung, r=None, l=None, s=.9, hoch=.22, lebend='', **kw):
    """Feste Figur ohne bewegliche Teile (Turm, Wagenkasten): koerper(k) zeichnet Rumpf und Kopf, r und l die Hände. lebend='RL', 'R' oder 'L': dieser Arm wird der bewegliche Teil armR/armL des Modells, er holt beim Angriff aus"""
    import stilkit as K
    P0 = (p[0], p[1] - hoch * s, p[2]); A = list(zip('RL', (1, -1), K.HALTUNG[haltung], (r, l)))
    with grob(k, 0, .05, False), k.at(P0, ry, s):
        koerper(k)
        for n, q_, (E, H), f in A:
            if n in lebend: continue
            with k.at((q_ * K.SX, K.SHO, 0)): h = K.arm(k, q_, E, H, **kw); f and f(k, h)
    for n, q_, (E, H), f in A:
        if n not in lebend: continue
        with grob(k, 0, .05, False), k.part('arm' + n, (P0[0] + q_ * K.SX * s * math.cos(ry), P0[1] + K.SHO * s, P0[2] - q_ * K.SX * s * math.sin(ry))), k.at((0, 0, 0), ry, s):
            if k._grob == 1: k._grob = 0      # fern: der bewegliche Arm behält Unterarm und Waffe (fern_fest)
            h = K.arm(k, q_, E, H, **kw); f and f(k, h)
def ohren_fest(k):
    """Nach elefant(k, …): die Ohren (dort armR/armL) an den Kopf hängen, damit armR/armL für die Mannschaft frei sind (Drehpunkte wie beim alten Modell)"""
    v, f, c, m = k.L['head']; h = k.parts['head']['p']
    for n in ('armR', 'armL'):
        V, F, C, MM = k.L.pop(n); p = k.parts.pop(n)['p']; b, fb = len(v), len(f); v += [tuple(a + x - y for a, x, y in zip(q_, p, h)) for q_ in V]; f += [[i + b for i in g] for g in F]; c += C; m += MM
        if hasattr(k, 'stuecke'): k.stuecke = [('head', s_[1] + fb, *s_[2:]) if s_[0] == n else s_ for s_ in k.stuecke]
def festbeine(k, c, schuh=0x4a2f1e):
    """Unbewegte Beine für Leute auf dem Wagen"""
    import stilkit as K
    for s in (1, -1): K.rohr(k, c, [(s * .056, .3, 0, .054, .058), (s * .058, .15, .006, .05, .052), (s * .058, .05, 0, .036, .04)], 9, 1, K.mt(c)); K.rohr(k, schuh, [(s * .058, .03, -.04, .03, .03), (s * .06, .025, .03, .038, .028), (s * .06, .018, .09, .02, .014)], 7, 1, up=(0, 1, 0))
def wagenrad(k, i, p, r=.25, n=6, c=0x8a5a34, reif=None, w=.05, nabe=None):
    """Speichenrad mit Eisenreif als Teil wheel<i>, Achse x"""
    import stilkit as K; reif = reif or 0x6f7888; nabe = nabe or K.M_BRONZE; m = 16 if K.FEIN[0] else 9; s = 1 if p[0] > 0 else -1
    with k.part(f'wheel{i}', p):
        ring = lambda q, x: [(x, math.sin(a / m * TAU) * q, math.cos(a / m * TAU) * q) for a in range(m)]; V = ring(r * .8, w / 2) + ring(r * .94, w / 2) + ring(r * .94, -w / 2) + ring(r * .8, -w / 2); F = [(j * m + a, j * m + (a + 1) % m, (j + 1) % 4 * m + (a + 1) % m, (j + 1) % 4 * m + a) for j in range(4) for a in range(m)]; K.faces(k, V, F, [rgb(tint(c, 1.05 if (a // 2) % 2 else .92)) for j in range(4) for a in range(m)])
        V = ring(r * .94, w * .6) + ring(r, w * .6) + ring(r, -w * .6) + ring(r * .94, -w * .6); K.FEIN[0] and K.faces(k, V, F, [rgb(tint(reif, 1.1 if j == 1 else .95)) for j in range(4) for a in range(m)]); [k.beam(tint(c, 1.1), (0, 0, 0) if K.FEIN[0] or n % 2 else (0, -math.sin(a) * r * .86, -math.cos(a) * r * .86), (0, math.sin(a) * r * .86, math.cos(a) * r * .86), .034, .03, 0) for a in [j / n * TAU for j in range(n if K.FEIN[0] or n % 2 else n // 2)]]; K.dreh(k, [nabe, nabe, tint(nabe, 1.2)], [(r * .19, -.03), (r * .19, .035), (r * .1, .06), (0, .065)], 9, r=(0, 0, -s * PI / 2))
def gespann(k, L, z, zier=None, deichsel=None, c=0x8a5a34, mitte=False):
    """Zwei Pferde nebeneinander, L = ((x, Fell, Mähne), …), Schulter bei z. Jedes Teil leg0…3 enthält dasselbe Bein beider Pferde, Drehpunkt am ersten (mitte=True: in der Mitte, x 0); zier(k, x) zieht jedes Pferd an"""
    import stilkit as K; echt = k.part
    for x, fell, maehne in L:
        @contextlib.contextmanager
        def teil(name, p, *a, **kw):
            fein = K.FEIN[0]; K.FEIN[0] = fein and not (x < 0 and name.startswith('leg'))      # Beine des zweiten Pferdes in der einfachen Fassung
            q = 0 if mitte else L[0][0] + p[0]
            with echt(name, (q - x, p[1], p[2])), k.at((x + p[0] - q, 0, 0)): yield k
            K.FEIN[0] = fein
        with k.at((x, 0, z)):
            k.part = teil if k else None
            try: K.pferd(k, fell, maehne)
            finally: k.part = echt
            zier and zier(k, x)
    if deichsel: z0, y0 = deichsel; X = max(abs(l[0]) for l in L); k.beam(c, (0, y0, z0), (0, .58, z + .16), .05, .05, 0); k.beam(c, (-X - .1, .6, z + .14), (X + .1, .6, z + .14), .05, .05, 0); [K.kugel(k, K.M_BRONZE, (s * (X + .11), .6, z + .14), .03, 7) for s in (1, -1)]
