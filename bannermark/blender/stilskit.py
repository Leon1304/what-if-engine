# Baukasten für Schiffe im neuen Stil: Rümpfe, Steven und Bugfiguren, Segel mit Mustern und Zeichen, Riemen, Aufbauten, Schilde, Ladung. Die Tabelle aller Völker steht in stils_alle.py.
#   Blender -b --factory-startup --python bannermark/blender/stils_alle.py [-- bild.png name …]      danach: node bannermark/tools/pack.mjs ss ss0 …
# Achsen wie im Spiel: y oben, +z Bug, +x links an Bord (oarL), Wasser bei y 0. Drehpunkte, Länge, Breite und Plätze der Mannschaft kommen aus schiffe.json (gemessen an den alten Modellen), sie dürfen sich nicht ändern.
# Teile: mast (klappt unter Brücken nach hinten: weitere Masten nur dahinter, sie tauchen dann in den Rumpf), oarL/oarR, dazu Schlot, Räder, Ballon je nach Schiff. Auf dem Deck der Transporter bleibt die Mitte frei, dort stehen die Passagiere.
import sys, os, math, json, zlib, traceback; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import stil, stilbau as BA, stilkit as SK
from stilgkit import rohr, kugel, platte, faces, dreh, knauf, balken, walze, ring, leine, tier, mt, M_GOLD, M_BRONZE, M_KUPFER, FELL_BRAUN, FELL_GRAU, FELL_HELL, LEIN, DUNKEL
from kit import Kit, export, rgb, tint, mix, Vector, PI, TAU
from common import T
from mathutils.geometry import tessellate_polygon
DATEN = json.load(open(os.path.join(HERE, 'schiffe.json')))
EICHE, KIEFER, TEAK, TEER, ROTH, HELL = 0x8a5630, 0xb98a54, 0x9c6236, 0x3d2c24, 0x84402a, 0xcaa06a; EISEN = 0x6c7684; EISEN2 = 0x4e5866; SEIL = 0xb89a66; DECK = (0xc09058, 0xb38049, 0xca9c66); LEINEN = 0xefe4c8; SCHILF = (0xc9a856, 0xb7943f, 0xd8ba6c)
def sparsam(f, n=7):
    """f() mit höchstens n Seiten je Rohr: Köpfe und Zier sind klein"""
    alt = stil.seiten; stil.seiten = lambda a, r, g=0: min(n, alt(a, r, g))
    try: return f()
    finally: stil.seiten = alt
_tier = tier
def tier(k, art, c, r=.15, *a, **kw): return sparsam(lambda: _tier(k, art, c, r, *a, **kw), 8 if r > .18 else 7 if r > .165 else 6)
sg = lambda x: (x > 0) - (x < 0)
lerp = lambda a, b, t: a + (b - a) * t

# ====================================================================== Zeichen (flach, −1 … 1): Liste von Vielecken
def kreis(r=1., n=12, x=0, y=0, sy=1.): return [(x + math.sin(i / n * TAU) * r, y + math.cos(i / n * TAU) * r * sy) for i in range(n)]
def zack(n=8, i=.45, r=1., ph=0.): return [(math.sin(ph + j * PI / n) * (r if j % 2 == 0 else r * i), math.cos(ph + j * PI / n) * (r if j % 2 == 0 else r * i)) for j in range(2 * n)]
def band(P, w, zu=False):
    """Streifen entlang P, w = Breite oder Liste"""
    n = len(P); W = w if isinstance(w, (list, tuple)) else [w] * n; L, R = [], []
    for i in range(n):
        a, b = P[i - 1 if i or zu else 0], P[(i + 1) % n if zu or i < n - 1 else i]; dx, dy = b[0] - a[0], b[1] - a[1]; l = math.hypot(dx, dy) or 1; u = W[i] / 2; L.append((P[i][0] - dy / l * u, P[i][1] + dx / l * u)); R.append((P[i][0] + dy / l * u, P[i][1] - dx / l * u))
    return [[L[i], L[(i + 1) % n], R[(i + 1) % n], R[i]] for i in range(n if zu else n - 1)]
def reif(r=1., w=.2, n=14): return band(kreis(r - w / 2, n), w, True)
def spir(r=1., d=2.2, w=.24, x=0, y=0, s=1, n=14, ph=0.): return band([(x + s * math.sin(ph + i / n * d * PI) * r * (1 - .82 * i / n), y + math.cos(ph + i / n * d * PI) * r * (1 - .82 * i / n)) for i in range(n + 1)], [w * (1 - .45 * i / n) for i in range(n + 1)])
def spiegel(P): return [P, [(-x, y) for x, y in reversed(P)]]
def drehe(L, a): return [[(x * math.cos(a) + y * math.sin(a), y * math.cos(a) - x * math.sin(a)) for x, y in P] for P in L]
def schieb(L, x=0, y=0, s=1., sx=None): return [[(a * (sx if sx is not None else s) + x, b * s + y) for a, b in P] for P in L]
def mond(r=1., d=.42, n=9): return [[(math.cos(a) * r, math.sin(a) * r) for a in [.75 + i * (TAU - 1.5) / n for i in range(n + 1)]] + [(math.cos(a) * r * .74 + d * .62, math.sin(a) * r * .74) for a in [TAU - 1.1 - i * (TAU - 2.2) / (n - 2) for i in range(n - 1)]]]
ADL = [(0, .32), (.3, .42), (.55, .85), (1., .98), (.86, .6), (1.02, .42), (.78, .22), (.86, .0), (.55, -.06), (.3, -.22), (.2, -.5), (.38, -.95), (0, -.8)]
Z = {
 'kreuz': lambda: [[(-.2, 1), (.2, 1), (.2, -1), (-.2, -1)], [(-.95, .2), (-.2, .2), (-.2, -.2), (-.95, -.2)], [(.2, .2), (.95, .2), (.95, -.2), (.2, -.2)]],
 'tatze': lambda: [q for i in range(4) for q in drehe([[(-.16, .12), (-.42, 1), (.42, 1), (.16, .12)]], i * PI / 2)] + [[(-.16, .16), (.16, .16), (.16, -.16), (-.16, -.16)]],
 'schraeg': lambda: drehe(Z['kreuz'](), PI / 4),
 'mond': lambda: mond(), 'mondstern': lambda: mond() + schieb([zack(5, .42)], .5, 0, .36),
 'sonne': lambda: [zack(12, .62), ], 'sonnenrad': lambda: [kreis(.5, 12)] + [q for i in range(10) for q in drehe([[(-.12, .62), (0, 1), (.12, .62)]], i * TAU / 10)],
 'stern': lambda: [zack(5, .42)], 'stern8': lambda: [zack(8, .5)], 'stern4': lambda: [zack(4, .32)], 'argead': lambda: [kreis(.26, 10)] + [q for i in range(16) for q in drehe([[(-.07, .34), (0, 1 if i % 2 == 0 else .74), (.07, .34)]], i * TAU / 16)],
 'kreis': lambda: [kreis(.9, 16)], 'ringe': lambda: reif(1, .2) + [kreis(.5, 12)], 'raute': lambda: [[(0, 1), (.7, 0), (0, -1), (-.7, 0)]], 'rauten': lambda: [q for x, y in ((0, .5), (-.5, 0), (.5, 0), (0, -.5)) for q in schieb([[(0, 1), (.9, 0), (0, -1), (-.9, 0)]], x, y, .42)],
 'adler': lambda: spiegel(ADL) + [kreis(.2, 8, 0, .5), [(.14, .58), (.4, .46), (.12, .42)]], 'doppeladler': lambda: spiegel(ADL) + spiegel([(.02, .3), (.1, .75), (.3, .86), (.52, .68), (.3, .62), (.24, .36)]),
 'rabe': lambda: [[(-1, .1), (-.6, .32), (-.1, .9), (.05, .5), (.35, .55), (.55, .78), (.78, .7), (1, .5), (.72, .46), (.6, .1), (.2, -.25), (.3, -.7), (.1, -.5), (-.05, -.7), (-.05, -.35), (-.5, -.3), (-.95, -.5), (-.8, -.15)]],
 'schwan': lambda: band([(.35, .9), (.1, .95), (-.02, .7), (.2, .35), (.3, .0), (.05, -.25)], [.1, .17, .16, .16, .2, .3]) + [[(.35, -.05), (.1, -.55), (-.5, -.6), (-1, .1), (-.4, .1), (-.7, .35), (-.1, .1)], [(.3, .95), (.62, .78), (.32, .8)]],
 'loewe': lambda: [[(x + .42, y + .42) for x, y in zack(9, .78, .46)], [(.72, .55), (1.02, .36), (.98, .16), (.66, .18)], [(-.72, .3), (-.1, .22), (.35, .3), (.62, .0), (.6, -.4), (.72, -.82), (.42, -.82), (.3, -.34), (-.25, -.24), (-.4, -.46), (-.3, -.82), (-.6, -.82), (-.8, -.35)]] + band([(-.72, .12), (-1, .28), (-.98, .68), (-.72, .88)], [.1, .09, .09, .26]),
 'pferd': lambda: [[(-.5, -.95), (.55, -.95), (.35, -.4), (.42, -.05), (.72, .0), (.92, .22), (.5, .68), (.35, 1), (.18, .78), (-.15, .7), (-.5, .35), (-.66, -.2)]],
 'stier': lambda: [[(-.34, .28), (.34, .28), (.4, -.1), (.2, -.85), (-.2, -.85), (-.4, -.1)]] + spiegel([(.3, .1), (.62, .18), (.86, .5), (.84, .98), (.62, .62), (.3, .4)]),
 'widder': lambda: [[(-.26, .5), (.26, .5), (.2, -.9), (-.2, -.9)]] + spir(.5, 1.7, .24, .5, .1, 1, 9, -1.2) + spir(.5, 1.7, .24, -.5, .1, -1, 9, -1.2), 'hirsch': lambda: [[(-.24, .0), (.24, .0), (.14, -.9), (-.14, -.9)]] + [q for s in (1, -1) for P, w in (([(s * .14, -.02), (s * .5, .3), (s * .5, .95)], .13), ([(s * .48, .35), (s * .85, .55), (s * .86, .9)], .1), ([(s * .24, .08), (s * .14, .75)], .1)) for q in band(P, w)],
 'eber': lambda: [[(-.9, .1), (-.6, .5), (.0, .62), (.5, .42), (.98, .0), (.98, -.18), (.62, -.25), (.45, -.35), (.45, -.75), (.25, -.75), (.2, -.35), (-.45, -.35), (-.5, -.75), (-.7, -.75), (-.72, -.2)], [(.72, -.05), (.84, .3), (.62, .1)]], 'wolf': lambda: [[(-.85, .98), (-.35, .6), (.35, .6), (.85, .98), (.72, .1), (.2, -.9), (-.2, -.9), (-.72, .1)]], 'baer': lambda: [kreis(.68, 12, 0, -.1), kreis(.27, 8, .6, .6), kreis(.27, 8, -.6, .6)],
 'elefant': lambda: [kreis(.44, 10, 0, .25)] + spiegel([(.34, .7), (.8, .85), (1, .4), (.8, -.2), (.38, -.1)]) + band([(0, .0), (0, -.45), (.08, -.8), (.35, -.92)], [.34, .24, .18, .1]), 'tiger': lambda: band([(-.95, -.5), (-.5, .05), (.1, .1), (.6, .5)], [.12, .4, .46, .5]) + [[(.45, .75), (.55, 1), (.95, .85), (1, .4), (.6, .25)]] + [q for x in (-.45, -.1, .3) for q in band([(x, .05), (x + .15, -.75)], .18)],
 'drache': lambda: band([(-.9, -.55), (-.6, -.85), (-.2, -.5), (-.35, .1), (0, .45), (.45, .1), (.35, -.35), (.75, -.5), (.95, .1), (.6, .75), (.2, .9)], [.05, .14, .22, .26, .28, .3, .28, .28, .26, .22, .1]) + [[(.45, .6), (.12, 1), (-.35, .92), (-.1, .78), (-.3, .66), (.1, .6)]], 'schlange': lambda: band([(-.85, -.7), (-.4, -.85), (-.1, -.5), (-.4, -.1), (0, .25), (.4, .0), (.7, .3), (.45, .75)], [.06, .16, .22, .24, .24, .22, .2, .18]) + schieb([[(0, 1), (.8, 0), (0, -1), (-.8, 0)]], .3, .82, .22),
 'fisch': lambda: [[(-.45, 0), (-.1, .42), (.4, .45), (.95, .05), (.4, -.38), (-.1, -.36)], [(-.35, .05), (-.95, .5), (-.8, 0), (-.95, -.45)]], 'delfin': lambda: band([(-.85, -.55), (-.5, .05), (.05, .38), (.55, .2), (.92, -.3)], [.1, .26, .42, .34, .06]) + [[(-.85, -.35), (-1, -.95), (-.45, -.72)], [(-.15, .5), (-.1, .95), (.2, .5)]], 'wal': lambda: [[(-.35, .1), (.1, .42), (.6, .35), (.95, .0), (.7, -.35), (.1, -.4), (-.3, -.15)], [(-.3, .05), (-.75, .3), (-.98, .75), (-.55, .62), (-.4, .85), (-.25, .3)]],
 'lilie': lambda: [[(0, 1), (.27, .45), (.13, -.1), (-.13, -.1), (-.27, .45)], [(-.42, -.1), (.42, -.1), (.42, -.28), (-.42, -.28)], [(-.13, -.28), (.13, -.28), (0, -.9)]] + spiegel([(.18, -.1), (.3, .4), (.62, .58), (.92, .3), (.78, .05), (.6, .22), (.46, -.1)]), 'rose': lambda: [q for i in range(5) for q in drehe([kreis(.42, 9, 0, .56)], i * TAU / 5)] + [kreis(.24, 8)], 'lotus': lambda: [[(0, .9), (.24, .2), (0, -.5), (-.24, .2)]] + spiegel([(.1, -.5), (.3, .2), (.62, .62), (.62, .0), (.35, -.45)]) + spiegel([(.25, -.5), (.68, -.05), (1, .1), (.85, -.4)]), 'klee': lambda: [kreis(.38, 9, 0, .48), kreis(.38, 9, .42, -.08), kreis(.38, 9, -.42, -.08), [(-.08, -.1), (.08, -.1), (.2, -.9), (-.02, -.9)]],
 'baum': lambda: [[(-.12, -.95), (.12, -.95), (.1, .1), (-.1, .1)], kreis(.42, 9, 0, .5), kreis(.34, 8, .5, .12), kreis(.34, 8, -.5, .12)], 'blatt': lambda: [[(0, 1), (.45, .45), (.55, -.05), (.3, -.5), (.05, -.66), (.05, -1), (-.05, -1), (-.05, -.66), (-.3, -.5), (-.55, -.05), (-.45, .45)]], 'aehre': lambda: band([(0, -1), (0, .2)], .1) + [q for y in (-.3, 0, .3, .6) for q in spiegel([(0, y - .1), (.34, y + .12), (.3, y + .36), (0, y + .18)])] , 'palme': lambda: band([(-.1, -1), (0, -.3), (.1, .3)], .16) + [q for a in (-1.9, -1.1, -.3, .5, 1.3, 2.0) for q in schieb(drehe([[(0, 0), (.16, .4), (0, .78), (-.1, .4)]], a), .1, .3)],
 'krone': lambda: [[(-.8, -.6), (.8, -.6), (.95, .6), (.45, .1), (0, .9), (-.45, .1), (-.95, .6)]], 'burg': lambda: [[(-.75, -.8), (.75, -.8), (.75, .9), (.42, .9), (.42, .5), (.2, .5), (.2, .9), (-.2, .9), (-.2, .5), (-.42, .5), (-.42, .9), (-.75, .9)]], 'tempel': lambda: [[(-.95, -.8), (.95, -.8), (.95, -.5), (-.95, -.5)]] + [[(x - w, -.5), (x + w, -.5), (x + w, y - .4), (x, y), (x - w, y - .4)] for x, w, y in ((0, .24, .98), (-.6, .2, .45), (.6, .2, .45))], 'pyramide': lambda: [[(-1, -.8), (1, -.8), (1, -.4), (.66, -.4), (.66, 0), (.34, 0), (.34, .5), (-.34, .5), (-.34, 0), (-.66, 0), (-.66, -.4), (-1, -.4)]], 'dreieck': lambda: [[(0, .9), (.95, -.75), (-.95, -.75)]],
 'chakana': lambda: [[(-.3, 1), (.3, 1), (.3, .65), (.65, .65), (.65, .3), (1, .3), (1, -.3), (.65, -.3), (.65, -.65), (.3, -.65), (.3, -1), (-.3, -1), (-.3, -.65), (-.65, -.65), (-.65, -.3), (-1, -.3), (-1, .3), (-.65, .3), (-.65, .65), (-.3, .65)]], 'rad': lambda: reif(1, .2, 14) + [q for i in range(4) for q in drehe(band([(0, -.8), (0, .8)], .13), i * PI / 4)], 'zahnrad': lambda: band(kreis(.62, 12), .34, True) + [q for i in range(8) for q in drehe([[(-.15, .74), (.15, .74), (.11, 1), (-.11, 1)]], i * PI / 4)], 'triskele': lambda: [q for i in range(3) for q in drehe(spir(.48, 1.7, .2, 0, .46, 1, 5, PI), i * TAU / 3)],
 'koru': lambda: spir(.95, 2.6, .36, 0, 0, 1, 16), 'welle': lambda: [q for y in (-.55, 0, .55) for q in band([(-1 + i * .25, y + .16 * math.sin(i * PI / 2)) for i in range(9)], .18)], 'lambda': lambda: band([(-.8, -.9), (0, .95)], .3) + band([(.8, -.9), (.02, .8)], .3), 'dreizack': lambda: band([(0, -1), (0, 1)], .15) + band([(-.62, .9), (-.55, .2), (0, -.02), (.55, .2), (.62, .9)], .15), 'anker': lambda: band([(0, .6), (0, -.8)], .17) + band([(-.4, .35), (.4, .35)], .14) + band([(-.8, -.2), (-.55, -.65), (0, -.86), (.55, -.65), (.8, -.2)], .18) + schieb(reif(.3, .11, 8), 0, .76),
 'hammer': lambda: [[(-.7, .85), (.7, .85), (.7, .25), (-.7, .25)], [(-.13, .25), (.13, .25), (.16, -.95), (-.16, -.95)]], 'axt': lambda: band([(0, -1), (0, 1)], .14) + spiegel([(.06, .55), (.4, .62), (.72, .95), (.85, .35), (.72, -.25), (.4, .08), (.06, .15)]), 'pfeile': lambda: [q for a in (-.5, 0, .5) for q in drehe(band([(0, -.9), (0, .55)], .1) + [[(-.2, .5), (0, 1), (.2, .5)]], a)], 'bogen': lambda: band([(-.15, .98), (.4, .6), (.58, 0), (.4, -.6), (-.15, -.98)], [.08, .17, .2, .17, .08]) + band([(-.9, 0), (.65, 0)], .09) + [[(.6, .2), (1, 0), (.6, -.2)]],
 'flamme': lambda: [[(0, -.95), (.5, -.7), (.66, -.2), (.45, .3), (.3, .02), (.14, 1), (-.2, .4), (-.36, .12), (-.5, .4), (-.66, -.2), (-.5, -.7)]], 'schaedel': lambda: [kreis(.68, 12, 0, .2), [(-.36, -.35), (.36, -.35), (.3, -.85), (-.3, -.85)]], 'maske': lambda: [[(-.6, .8), (.6, .8), (.75, .1), (.3, -.9), (-.3, -.9), (-.75, .1)]], 'hand': lambda: [[(-.42, -.9), (.36, -.9), (.44, -.1), (-.44, -.1)]] + [[(x - .1, -.1), (x + .1, -.1), (x + .09, y), (x - .09, y)] for x, y in ((-.34, .6), (-.11, .9), (.12, .85), (.34, .55))] + [[(.4, -.6), (.85, -.05), (.7, .1), (.42, -.2)]], 'auge': lambda: [[(-1, 0), (-.5, .4), (0, .52), (.5, .4), (1, 0), (.5, -.34), (0, -.42), (-.5, -.34)]], 'skarabaeus': lambda: [kreis(.5, 12, 0, -.15, 1.25), kreis(.28, 9, 0, .68)] + spiegel([(.4, .2), (1, .75), (.95, .1), (.5, -.1)]),
 'mond3': lambda: schieb(drehe(mond(), -PI / 2), 0, .3, .62) + schieb([kreis(1, 9)], 0, .62, .2) + band([(0, -1), (0, -.3)], .14), 'tamga': lambda: band([(-.6, .9), (-.6, .1), (0, -.15), (.6, .1), (.6, .9)], .2) + band([(0, .9), (0, -.95)], .2) + band([(-.4, -.95), (.4, -.95)], .18), 'seil': lambda: [q for i in range(3) for q in schieb(reif(.5, .17, 10), (i - 1) * .55, 0)], 'feder': lambda: [[(0, 1), (.3, .6), (.3, -.3), (.08, -.6), (.08, -1), (-.08, -1), (-.08, -.6), (-.3, -.3), (-.3, .6)]], 'trank': lambda: [kreis(.62, 12, 0, -.3), [(-.18, .2), (.18, .2), (.18, .75), (-.18, .75)], [(-.3, .75), (.3, .75), (.3, .95), (-.3, .95)]], 'kristall': lambda: [[(0, 1), (.42, .45), (.42, -.6), (0, -1), (-.42, -.6), (-.42, .45)], [(.5, .1), (.72, .3), (.9, .05), (.9, -.6), (.5, -.8)], [(-.5, .0), (-.72, .2), (-.9, -.05), (-.9, -.6), (-.5, -.8)]], 'giebel': lambda: band([(-1, -.9), (0, .9), (1, -.9)], .26) + band([(-.5, -.5), (.5, -.5)], .2),
}

# ====================================================================== Tuch: Fläche P(u, v), u quer 0…1, v von oben 0 nach unten 1, beidseitig und dick
MUSTER = {      # (Spalte, Reihe, Spalten, Reihen) → Nummer der Farbe
 'uni': lambda i, j, n, m: 0, 'laengs': lambda i, j, n, m: i % 2, 'quer': lambda i, j, n, m: j % 2, 'karo': lambda i, j, n, m: (i + j) % 2, 'rand': lambda i, j, n, m: int(i in (0, n - 1) or j in (0, m - 1)), 'saum': lambda i, j, n, m: int(j == m - 1), 'bund': lambda i, j, n, m: int(j in (0, m - 1)), 'seiten': lambda i, j, n, m: int(i in (0, n - 1)), 'mitte': lambda i, j, n, m: int(abs(i - (n - 1) / 2) < .8), 'guertel': lambda i, j, n, m: int(abs(j - (m - 1) / 2) < .8),
 'schraeg': lambda i, j, n, m: int((i + j) % 4 < 1), 'winkel': lambda i, j, n, m: int((j + abs(int(i - (n - 1) / 2))) % 3 == 0), 'halb': lambda i, j, n, m: int(i >= n / 2), 'viertel': lambda i, j, n, m: int((i >= n / 2) != (j >= m / 2)), 'kreuz': lambda i, j, n, m: int(abs(i - (n - 1) / 2) < .8 or abs(j - (m - 1) / 2) < .8), 'flicken': lambda i, j, n, m: 1 if (i * 7 + j * 5) % 11 == 3 else 2 if (i * 5 + j * 3) % 13 == 4 else 0, 'dreifach': lambda i, j, n, m: (0, 1, 0, 2)[j % 4], 'treppe': lambda i, j, n, m: int(j >= m - 1 - min(i, n - 1 - i) % 2), 'punkte': lambda i, j, n, m: int(i % 2 == 1 and j % 2 == 1), 'unten': lambda i, j, n, m: int(j >= m * .6), 'ecken': lambda i, j, n, m: int((i in (0, n - 1)) and (j in (0, m - 1))),
}
def clip(P, a, b, c):
    """Teil des Vielecks mit a·u + b·v ≤ c"""
    o = []
    for i in range(len(P)):
        p, q = P[i], P[(i + 1) % len(P)]; d, e = a * p[0] + b * p[1] - c, a * q[0] + b * q[1] - c
        if d <= 1e-9: o.append(p)
        if (d < -1e-9 and e > 1e-9) or (d > 1e-9 and e < -1e-9): t = d / (d - e); o.append((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t))
    return o
def segeltuch(k, P, nx=6, ny=5, farben=(T,), muster='uni', zeichen=None, dick=.026):
    """zeichen = [(Name, Farbe, u, v, Größe in Metern), …]; liegt genau auf dem Tuch, auf beiden Seiten"""
    G = [[Vector(P(i / nx, j / ny)) for j in range(ny + 1)] for i in range(nx + 1)]; N = [[None] * (ny + 1) for _ in range(nx + 1)]
    for i in range(nx + 1):
        for j in range(ny + 1): a = G[min(nx, i + 1)][j] - G[max(0, i - 1)][j]; b = G[i][max(0, j - 1)] - G[i][min(ny, j + 1)]; n = a.cross(b); N[i][j] = n.normalized() if n.length > 1e-9 else Vector((0, 0, 1))
    mu = MUSTER[muster] if isinstance(muster, str) else muster; S = {}
    def put(c, V, F, f): L = S.setdefault((c, mt(c)), ([], [], [])); o = len(L[0]); L[0].extend(tuple(v) for v in V); L[1].extend(tuple(o + i for i in q) for q in F); L[2].extend([tint(c, f)] * len(F))
    for s in (1, -1):
        H = [[G[i][j] + N[i][j] * (s * dick / 2) for j in range(ny + 1)] for i in range(nx + 1)]
        for i in range(nx):
            for j in range(ny):
                c = farben[mu(i, j, nx, ny) % len(farben)]; q = [H[i][j], H[i][j + 1], H[i + 1][j + 1], H[i + 1][j]]; F = [(0, 1, 2), (0, 2, 3)]; F = [f for f in F if (q[f[1]] - q[f[0]]).cross(q[f[2]] - q[f[0]]).length > 1e-7]; put(c, q, F if s > 0 else [f[::-1] for f in F], (.98 if s > 0 else .9) * (1.03 - .1 * j / ny))
        for name, c, cu, cv, r, *w in zeichen or ():
            pu, pv = Vector(P(min(1, cu + .02), cv)) - Vector(P(cu - .02, cv)), Vector(P(cu, min(1, cv + .02))) - Vector(P(cu, cv - .02)); su, sv = r / max(.05, pu.length / .04), r / max(.05, pv.length / .04); flip = w[0] if w else 1
            for poly in Z[name]():
                Q = [(cu + x * su * flip, cv - y * sv) for x, y in poly]
                for t in tessellate_polygon([[Vector((x, y, 0)) for x, y in Q]]):
                    D = [Q[a] for a in t]; lo = [min(p[a] for p in D) for a in (0, 1)]; hi = [max(p[a] for p in D) for a in (0, 1)]
                    for i in range(max(0, int(lo[0] * nx)), min(nx, int(hi[0] * nx) + 1)):
                        for j in range(max(0, int(lo[1] * ny)), min(ny, int(hi[1] * ny) + 1)):
                            E = [(x * nx - i, y * ny - j) for x, y in D]
                            for ab in ((-1, 0, 0), (1, 0, 1), (0, -1, 0), (0, 1, 1)): E = clip(E, *ab)
                            if len(E) < 3: continue
                            for obere in (0, 1):      # Hälfte unter und über der Diagonale (0,0)–(1,1)
                                K = clip(E, 1, -1, 0) if not obere else clip(E, -1, 1, 0)
                                if len(K) < 3 or abs(sum(K[a][0] * K[(a + 1) % len(K)][1] - K[(a + 1) % len(K)][0] * K[a][1] for a in range(len(K)))) < 2e-4: continue
                                A, B, C_, D_ = H[i][j], H[i][j + 1], H[i + 1][j + 1], H[i + 1][j]; n = lambda a, b: (N[i][j] * (1 - a) * (1 - b) + N[i][j + 1] * (1 - a) * b + N[i + 1][j + 1] * a * b + N[i + 1][j] * a * (1 - b)) * (s * .008); V = [(A + (C_ - B) * a + (B - A) * b if not obere else A + (D_ - A) * a + (C_ - D_) * b) + n(a, b) for a, b in K]; nn = (V[1] - V[0]).cross(V[2] - V[0]); put(c, V, [tuple(range(len(V)))] if nn.dot(n(.5, .5)) > 0 else [tuple(reversed(range(len(V))))], 1. if s > 0 else .93)
    R = [(i, 0) for i in range(nx)] + [(nx, j) for j in range(ny)] + [(i, ny) for i in range(nx, 0, -1)] + [(0, j) for j in range(ny, 0, -1)]; c = farben[0]
    for a in range(len(R)):
        (i, j), (x, y) = R[a], R[(a + 1) % len(R)]; cc = farben[mu(min(min(i, x), nx - 1), min(min(j, y), ny - 1), nx, ny) % len(farben)]; q = [G[i][j] + N[i][j] * dick / 2, G[x][y] + N[x][y] * dick / 2, G[x][y] - N[x][y] * dick / 2, G[i][j] - N[i][j] * dick / 2]
        if (q[1] - q[0]).length > 1e-4: put(cc, q, [(0, 1, 2, 3)], .8)
    for (c, m), (V, F, C) in S.items(): faces(k, V, F, C, m)

# ====================================================================== Rumpf
FORM = dict(      # vs/hs Breite am Bug/Heck (Anteil), pv/ph Völligkeit, sv/sh Sprung, q Krümmung des Sprungs, e Spantform (klein = Kasten), rv/rh Überhang, bord Höhe der Bordwand über Deck, kv/kh Kiel steigt, th oben eingezogen
 rund=dict(hs=.45, pv=3., ph=3.4, sv=.2, sh=.26, e=.5, rv=.3, rh=.1, bord=.17, bauch=.06), galeere=dict(pv=3.4, ph=3., sv=.1, sh=.3, e=.6, rv=.1, rh=.35, bord=.15), dschunke=dict(vs=.5, hs=.72, pv=2.6, ph=3., sv=.16, sh=.46, q=2., e=.36, rv=.5, rh=.3, bord=.16, kv=.24, kh=.2), dau=dict(hs=.5, pv=2.3, ph=3., sv=.3, sh=.3, q=2., e=.55, rv=.95, rh=.15, bord=.15),
 lang=dict(pv=2.5, ph=2.5, sv=.3, sh=.3, q=3.2, e=.8, rv=.3, rh=.3, bord=.13, kv=.16, kh=.16, klinker=True), kahn=dict(vs=.55, hs=.55, pv=3.4, ph=3.4, sv=.12, sh=.12, q=2.4, e=.28, rv=.6, rh=.5, bord=.14, kv=.3, kh=.28), einbaum=dict(vs=.1, hs=.12, pv=3., ph=3., sv=.1, sh=.1, q=3., e=.55, rv=.4, rh=.35, bord=.12, kv=.2, kh=.2), galeone=dict(hs=.62, pv=3., ph=4., sv=.12, sh=.34, q=2., e=.42, rv=.35, rh=.05, bord=.2, bauch=.1, th=.16),
 nil=dict(vs=.06, hs=.06, pv=2.6, ph=2.6, sv=.34, sh=.4, q=3.6, e=.6, rv=.95, rh=.95, bord=.12, kv=.34, kh=.34), karavelle=dict(hs=.5, pv=2.6, ph=3.6, sv=.16, sh=.32, q=2.2, e=.5, rv=.4, rh=.08, bord=.18, bauch=.08, th=.08), tonne=dict(vs=.3, hs=.34, pv=4.5, ph=4.5, sv=.14, sh=.16, q=2.4, e=.4, rv=.22, rh=.2, bord=.18, bauch=.12), fregatte=dict(hs=.58, pv=3.4, ph=4., sv=.06, sh=.2, q=2., e=.44, rv=.25, rh=.04, bord=.2, bauch=.1, th=.14),
)
class Rumpf:
    def __init__(s, yd, B, za, zb, **kw):
        s.vs = s.hs = .03; s.pv = s.ph = 3.; s.sv = s.sh = .15; s.q = 2.6; s.e = .5; s.rv = s.rh = .2; s.bord = .15; s.kiel = .36; s.kv = s.kh = .1; s.bauch = s.th = s.x0 = 0.; s.klinker = False; s.n = 13; s.__dict__.update(kw); s.yd, s.B, s.za, s.zb = yd, B, za, zb; s.zm = (za + zb) / 2; s.L = (zb - za) / 2
    def b(s, t): w, p = (s.vs, s.pv) if t > 0 else (s.hs, s.ph); return s.B * (1 - (1 - w) * min(1, abs(t)) ** p)
    def sy(s, t): return s.yd + s.bord + (s.sv if t > 0 else s.sh) * abs(t) ** s.q
    def ky(s, t): return -s.kiel + (s.kv if t > 0 else s.kh) * abs(t) ** 4
    def sec(s, r): f = .1 + .9 * math.sin(min(1, r) * PI / 2) ** s.e; return f * (1 + s.bauch * math.sin(PI * r) - s.th * max(0, r - .55) / .45)
    def p(s, t, r, o=0., w=1):
        """Punkt auf der Außenhaut: t −1 Heck … 1 Bug, r 0 Kiel … 1 Bordkante, o nach außen, w Seite"""
        k, y = s.ky(t), s.sy(t); rk = (s.rv if t > 0 else s.rh); return (s.x0 + w * (s.b(t) * s.sec(r) + o), k + (y - k) * r, s.zm + s.L * t - sg(t) * rk * abs(t) ** 3 * (1 - r) ** 1.4)
    def t(s, z): return max(-1, min(1, (z - s.zm) / s.L))
    def z(s, t): return s.zm + s.L * t
    def x(s, z, y=None):
        t = s.t(z); y = s.sy(t) if y is None else y; r = max(0, min(1, (y - s.ky(t)) / (s.sy(t) - s.ky(t)))); return s.b(t) * s.sec(r)
    def o(s, z): return s.sy(s.t(z))
def rumpf(k, h, farben, reling=EICHE, deck=DECK, innen=None, spiegel=(None, None), reling_m=None, dicke=.05, latten=4, deck_an=True):
    """farben von unten nach oben (6 Gänge), T = Spielerfarbe, (a, b) = im Wechsel; spiegel = Farbe der platten Enden (Heck, Bug)"""
    R = [0, .3, .47, .6, .73, .86, 1.]; n = h.n; TT = [math.sin((i / (n - 1) * 2 - 1) * PI / 2 * .86) / math.sin(PI / 2 * .86) for i in range(n)]; S = {}; farben = list(farben); farben = [farben[min(len(farben) - 1, i * len(farben) // 6)] for i in range(6)] if len(farben) < 6 else farben; innen = innen if innen is not None else 0xa4744a
    def put(c, V, out, f=1.):
        L = S.setdefault(mt(c), ([], [], [])); o = len(L[0]); V = [Vector(v) for v in V]; N = Vector(); [N.__iadd__(V[a].cross(V[(a + 1) % len(V)])) for a in range(len(V))]; F = tuple(range(o, o + len(V))); L[0].extend(v[:] for v in V); L[1].append(F if N.dot(Vector(out)) > 0 else F[::-1]); L[2].append(tint(c, f))
    wb = lambda c, i: c[i % len(c)] if isinstance(c, (tuple, list)) and not isinstance(c[0], float) else c
    for w in (1, -1):
        for j in range(6):
            kl = .02 if h.klinker and j else 0
            for i in range(n - 1):
                a, b = TT[i], TT[i + 1]; c = wb(farben[j], i); f = (.94, 1.04)[j % 2] * (1 + .03 * math.sin(i * 2.3 + j * 4)); put(c, [h.p(a, R[j], kl, w), h.p(b, R[j], kl, w), h.p(b, R[j + 1], 0, w), h.p(a, R[j + 1], 0, w)], (w, 0, 0), f)
                if kl: put(c, [h.p(a, R[j], kl, w), h.p(b, R[j], kl, w), h.p(b, R[j], 0, w), h.p(a, R[j], 0, w)], (0, -1, 0), .7)
        for i in range(n - 1):      # Reling und Innenwand
            a, b = TT[i], TT[i + 1]; I = lambda t, y: (lambda X: (h.x0 + w * max(0, (X[0] - h.x0) * w - dicke), y, X[2] - sg(t) * (dicke if abs(t) > .99 else 0)))(h.p(t, max(0, min(1, (y - h.ky(t)) / (h.sy(t) - h.ky(t)))), 0, w)); u = .045; rc = wb(reling, i); A, B = h.p(a, 1, .026, w), h.p(b, 1, .026, w); Ai, Bi = I(a, h.sy(a)), I(b, h.sy(b)); up = lambda p, d: (p[0], p[1] + d, p[2])
            put(rc, [up(A, -.03), up(B, -.03), up(B, u * .7), up(A, u * .7)], (w, 0, 0)); put(rc, [up(A, u * .7), up(B, u * .7), up(Bi, u), up(Ai, u)], (0, 1, 0), 1.12); put(rc, [up(Ai, u), up(Bi, u), up(Bi, -.03), up(Ai, -.03)], (-w, 0, 0), .9)
            put(innen, [up(Ai, -.02), up(Bi, -.02), I(b, h.yd), I(a, h.yd)], (-w, 0, 0), .92)
            if deck_an:
                X = [I(a, h.yd), I(b, h.yd)]; m = latten // 2
                for q in range(m): f0, f1 = q / m, (q + 1) / m; L = lambda P, f: (h.x0 + (P[0] - h.x0) * f, h.yd, P[2]); put(deck[(q * 2 + (w > 0)) % len(deck)], [L(X[0], f0), L(X[1], f0), L(X[1], f1), L(X[0], f1)], (0, 1, 0))
    for e, t, c in ((-1, -1., spiegel[0]), (1, 1., spiegel[1])):
        if h.b(t) > .05 * h.B:
            P = [h.p(t, r, 0, 1) for r in R] + [h.p(t, r, 0, -1) for r in reversed(R)]
            for j in range(6): put(wb(c if c is not None else farben[j], j), [h.p(t, R[j], 0, 1), h.p(t, R[j + 1], 0, 1), h.p(t, R[j + 1], 0, -1), h.p(t, R[j], 0, -1)], (0, 0, e))
            y = h.sy(t); z = h.z(t); b = h.p(t, 1, .026)[0] - h.x0; rc = wb(reling, 0); balken(k, rc, (h.x0 - b, y + .005, z), (h.x0 + b, y + .005, z), .07, .075); Xo = lambda yy: (lambda X: (max(0, X[0] - h.x0 - dicke), yy, X[2] - e * dicke))(h.p(t, max(0, min(1, (yy - h.ky(t)) / (h.sy(t) - h.ky(t)))))); A, B = Xo(y), Xo(h.yd); put(innen, [(h.x0 - A[0], A[1], A[2]), (h.x0 + A[0], A[1], A[2]), (h.x0 + B[0], B[1], B[2]), (h.x0 - B[0], B[1], B[2])], (0, 0, -e))
    for m, (V, F, C) in S.items(): faces(k, V, F, C, m)
def leiste(k, h, r, c, w=.03, a=-1., b=1., n=9):
    """Scheuerleiste auf der Außenhaut in Höhe r, beidseits"""
    for s in (1, -1): P = [h.p(lerp(a, b, i / n), r, .0, s) for i in range(n + 1)]; rohr(k, c, [(*p, w, w) for p in P], 5, 1, mt(c), up=(0, 1, 0))

# ====================================================================== Steven, Bugfiguren
def steven(k, h, e, art, c=EICHE, c2=M_GOLD, s=.5, fig=None, r=.055, fc=None, **kw):
    """Steven am Bug (e = 1) oder Heck (−1): Kiel hinauf und darüber die Zier. s = Höhe über der Bordkante"""
    K = [h.p(e, r_) for r_ in (.02, .35, .7, 1.)]; top = Vector((0, h.sy(e), h.z(e))); b = h.b(e) < .2 * h.B; z = lambda d: top.z + e * d; y = lambda d: top.y + d; m = mt(c)
    low = [(0, p[1], p[2] + e * .015, r * .8, r) for p in K] if b else [(0, y(-.08), z(.02), r, r)]
    R = lambda P, n=7, sub=2, col=None: rohr(k, c if col is None else col, P, n, sub, mt(c if col is None else col), up=(1, 0, 0))
    if art == 'spiegel': return
    if art in ('gerade', 'stumpf'): R(low + [(0, y(s * .5), z(.03), r, r * 1.1), (0, y(s), z(.05), r * .9, r)]); art == 'gerade' and knauf(k, c2, (0, y(s + .05), z(.05)), r * 1.25)
    elif art == 'spirale': R(low + [(0, y(s * .45), z(.07), r, r * 1.1), (0, y(s * .85), z(.03), r, r), (0, y(s), z(-.1), r * .9, r * .9), (0, y(s * .86), z(-.22), r * .85, r * .8), (0, y(s * .68), z(-.16), r * .75, r * .7), (0, y(s * .74), z(-.07), r * .7, r * .6)]); kugel(k, c2, (0, y(s * .78), z(-.1)), r * 1.05, 7)
    elif art == 'hoch': R(low + [(0, y(s * .4), z(.08), r, r * 1.1), (0, y(s * .8), z(.07), r * .9, r), (0, y(s * 1.1), z(-.02), r * .55, r * .6)]); [ring(k, c2, (0, y(s * q), z(.08)), (0, 1, 0), r * 1.35, .035, r * .6, 7) for q in (.35, .6)]
    elif art == 'aphlaston':
        for i, a in enumerate((-.5, -.17, .17, .5)): R([(0, y(-.06), z(-.02), r * .7, r), (a * .06, y(s * .5), z(.1), r * .7, r * .8), (a * .3, y(s * .98), z(-.02 - abs(a) * .1), r * .7, r * .6), (a * .46, y(s * (1.1 - abs(a) * .2)), z(-.28), r * .3, r * .25)], 5, 1, c2 if i % 2 else (T if fc is None else fc))
        kugel(k, c2, (0, y(s * .45), z(.06)), (.1, .1, .05), 8)
    elif art == 'akro': R(low + [(0, y(s * .5), z(.1), r, r * 1.1), (0, y(s * .9), z(.02), r * .8, r * .9), (0, y(s), z(-.14), r * .5, r * .5)])
    elif art == 'lotus':
        R(low + [(0, y(s * .5), z(.1), r, r), (0, y(s * .85), z(.04), r * .9, r * .9), (0, y(s), z(-.1), r, r)]); 
        with k.at((0, y(s), z(-.1)), 0, 1, -e * 1.25): dreh(k, [0x4f8a44, c2], [(r, -.02), (r * 1.5, .07), (r * 2.6, .2)], 9); dreh(k, T if fc is None else fc, [(r * 2.6, .2), (0, .24)], 9, 't' if fc is None else mt(fc)); [balken(k, tint(0x4f8a44, 1.2), (math.sin(a) * r, .0, math.cos(a) * r), (math.sin(a) * r * 2.4, .17, math.cos(a) * r * 2.4), .02, fase=0) for a in [i * TAU / 6 for i in range(6)]]
    elif art == 'feder':
        R(low + [(0, y(s * .5), z(.06), r, r), (0, y(s), z(.02), r * .6, r * .6)])
        for i in range(5): a = (i - 2) * .34; cc = (T, LEINEN, 0x2c8a78, LEINEN, T)[i]; rohr(k, cc, [(0, y(s * .85), z(.02), .014, .014), (0, y(s * .85 + .2 * math.cos(a)), z(.02 + .2 * math.sin(a)), .02, .055), (0, y(s * .85 + .36 * math.cos(a)), z(.02 + .36 * math.sin(a)), .006, .01)], 6, 2, mt(cc), up=(1, 0, 0))
    elif art == 'sichel': R(low + [(0, y(s * .6), z(.12), r, r * 1.2), (0, y(s), z(.0), r * .8, r), (0, y(s * 1.12), z(-.2), r * .3, r * .3)]); [ring(k, c2, (0, y(s * q), z(.11)), (0, 1, .1 * e), r * 1.4, .04, r * .6, 7) for q in (.3, .55)]
    elif art == 'bugspriet': R(low + [(0, y(.06), z(.03), r, r)]); walze(k, c, (0, y(-.1), z(-.3)), (0, y(s * .55), z(s)), r * .8, r * .45, 7); fig and figur(k, fig, fc, (0, y(-.1), z(.1)), e, **kw)
    elif art == 'figur':
        hz = kw.pop('vor', .1); dz = .07; R(low + [(0, y(s * .5), z(dz), r * 1.15, r * 1.3), (0, y(s), z(hz), r * 1.25, r * 1.3)]); figur(k, fig, fc, (0, y(s + .06), z(hz + .03)), e, **kw); ring(k, c2, (0, y(s * .62), z(dz + .012)), (0, 1, .2 * e), r * 1.7, .05, r * .8, 8)
def figur(k, art, c, p, e=1, gr=.17, neig=.1, c2=None, auge=0xf2c84a, maehne=0x8a5426):
    """Tierkopf aus stilgkit oder eigene Köpfe: schwan, rabe, vogel, maske, frau, kaiman, seepferd"""
    c = T if c is None else c
    if art in ('schwan', 'vogel', 'rabe'):
        c2 = c2 if c2 is not None else 0xe79a2e; kugel(k, c, (p[0], p[1] + .03, p[2]), (gr * .55, gr * .6, gr * .8), 9, mt(c)); dreh(k, c2, [(gr * .3, 0), (gr * .2, gr * .55), (0, gr * 1.1)], 7, p=(p[0], p[1] + .02, p[2] + e * gr * .6), r=(e * (PI / 2 + .25), 0, 0)); [knauf(k, 0x181412, (s * gr * .45, p[1] + gr * .28, p[2] + e * gr * .4), gr * .14) for s in (1, -1)]; return
    if art == 'maske':      # geschnitztes Gesicht, schaut nach vorn
        with k.at(p, 0 if e > 0 else PI, gr / .17): kugel(k, c, (0, .04, 0), (.13, .2, .09), 10, mt(c)); [(kugel(k, 0xe9dfc8, (s * .055, .09, .07), (.042, .035, .03), 7), knauf(k, 0x1b1512, (s * .055, .09, .1), .02)) for s in (1, -1)]; balken(k, tint(c, .8), (0, .09, .08), (0, .0, .13), .04); balken(k, 0xe9dfc8, (-.06, -.06, .085), (.06, -.06, .085), .04, .03); balken(k, c2 or M_GOLD, (-.12, .16, .05), (.12, .16, .05), .05)
        return
    if art == 'frau':
        with k.at(p, 0 if e > 0 else PI, gr / .17): rohr(k, c, [(0, -.34, -.16, .03, .03), (0, -.16, -.04, .08, .07), (0, .0, .0, .095, .08), (0, .07, .0, .04, .04)], 9, 2, mt(c)); kugel(k, 0xe2a077, (0, .15, .02), (.065, .08, .07), 9); kugel(k, c2 or M_GOLD, (0, .18, -.02), (.08, .085, .075), 8)
        return
    tier(k, art, c, gr, p, c2, auge, 0 if e > 0 else PI, neig, maehne)
def sporn(k, h, c=M_BRONZE, l=.42, art='drei', y=.04):
    """Rammsporn an der Wasserlinie"""
    z = h.p(1, max(0, (y - h.ky(1)) / (h.sy(1) - h.ky(1))))[2] - .12
    if art == 'drei': rohr(k, c, [(0, y, z - .12, .075, .13), (0, y, z + .1, .07, .11), (0, y, z + l * .6, .05, .075)], 8, 1, g=(.9, 1.1), up=(1, 0, 0)); [balken(k, tint(c, 1.15), (0, y + d, z + l * .3), (0, y + d, z + l), .17, .03) for d in (-.05, 0, .05)]
    elif art == 'spitz': rohr(k, c, [(0, y, z - .12, .08, .12), (0, y, z + .12, .07, .09), (0, y + .03, z + l, .006, .008)], 8, 2, up=(1, 0, 0))
    elif art == 'hoch': walze(k, EICHE, (0, y + .22, z - .1), (0, y + .34, z + l), .045, .03, 7); dreh(k, c, [(.045, 0), (.05, .08), (0, .2)], 7, p=(0, y + .33, z + l - .08), r=(PI / 2 - .2, 0, 0))

# ====================================================================== Segel; alles in Masthöhe, k steht schon im Teil mast
def mast(k, H, r=.05, c=EICHE, z=0., spitze=M_GOLD, korb=None): rohr(k, c, [(0, -.06, z, r * 1.25, r * 1.25), (0, .1, z, r * 1.1, r * 1.1), (0, H * .6, z, r * .9, r * .9), (0, H, z, r * .6, r * .6)], 8, 1, g=(.9, 1.1)); spitze is not None and knauf(k, spitze, (0, H + .02, z), r * 1.1); korb is not None and dreh(k, [korb, tint(korb, 1.15), 0x6a4a30], [(r, 0), (.14, .04), (.17, .17), (.13, .17)], 9, mt(korb), p=(0, H * korb_h(korb), z))
def korb_h(c): return .84
def rahe(k, a, b, r=.032, c=EICHE): a, b = Vector(a), Vector(b); m = (a + b) / 2; rohr(k, c, [(*a, r * .55, r * .55), (*m, r, r), (*b, r * .55, r * .55)], 7, 1, up=(0, 0, 1))
def rah(k, w=1.3, oben=1.9, unten=.6, z=.06, bauch=.3, w2=None, ry=0., nx=6, ny=5, bogen=.1, baum=False, c=EICHE, schwung=0., **kw):
    """Rahsegel, w oben, w2 unten, ry = Rah etwas gedreht, schwung = Rah biegt sich"""
    w2 = w2 if w2 is not None else w * .94
    def P(u, v): x = (lerp(w, w2, v)) * (u - .5); return (x, lerp(oben, unten, v) + bogen * v * (1 - (2 * u - 1) ** 2) + schwung * (2 * u - 1) ** 2 * (1 - v), z + bauch * math.sin(PI * min(1, v * .8 + .04)) * (1 - .72 * (2 * u - 1) ** 2))
    with k.at((0, 0, 0), ry):
        segeltuch(k, P, nx, ny, **kw); rohr(k, c, [(x * (w / 2 + .06), oben + .025 + schwung * x * x, z - .01, .034 * (1 - .4 * abs(x)), .034 * (1 - .4 * abs(x))) for x in (-1, -.5, 0, .5, 1)], 7, 1, up=(0, 1, 0)); baum and rohr(k, c, [(x * (w2 / 2 + .05), unten - .02 + bogen * (1 - x * x), z + bauch * .66 * (1 - .72 * x * x), .026, .026) for x in (-1, -.5, 0, .5, 1)], 6, 1, up=(0, 1, 0))
def latein(k, l=2.6, H=2., vorn=-.15, steil=.62, tief=.35, ry=.5, bauch=.22, nx=6, ny=5, c=EICHE, schnitt=.0, **kw):
    """Lateinersegel: lange schräge Rute, Spitze hinten oben. l = Länge der Rute, H = Höhe am Mast, tief = Schothorn über Deck, schnitt = vorn abgeschnitten (Setteesegel)"""
    a = Vector((0, H - math.sin(steil) * l * .42, math.cos(steil) * l * .42)); b = Vector((0, H + math.sin(steil) * l * .58, -math.cos(steil) * l * .58)); s = Vector((0, tief, -math.cos(steil) * l * .46))
    def P(u, v):      # u 0 vorn … 1 hinten; v Rute → Unterliek
        o = a.lerp(b, u); vor = a + Vector((0, -schnitt, 0)); e = vor.lerp(s, min(1, u * 1.0)) if u < 1 else s; e = vor.lerp(s, u); p = o.lerp(e, v); return (p.x + bauch * math.sin(PI * v * .85) * math.sin(PI * min(1, .12 + u * .88)) + .05, p.y, p.z)
    with k.at((0, 0, 0), ry): segeltuch(k, P, nx, ny, **kw); rohr(k, c, [(*(a + (a - b) * .03), .018, .018), (*a.lerp(b, .35), .036, .036), (*a.lerp(b, .6), .034, .034), (*(b + (b - a) * .03), .014, .014)], 7, 1, up=(1, 0, 0))
def lug(k, w=1.3, oben=2., unten=.5, steil=.3, vor=.3, ry=.7, bauch=.16, nx=5, ny=5, latten=0, rund=0., c=EICHE, lc=None, w_o=None, **kw):
    """Viereckiges Schratsegel: Lugger (latten = 0), Lattensegel der Dschunken (latten = Zahl, rund = Achterliek gewölbt), Gaffel. vor = Anteil vor dem Mast, w_o = Breite oben"""
    w_o = w_o or w
    def P(u, v): b = lerp(w_o, w, v); z = (vor - u) * b - rund * math.sin(PI * (1 - v) * .9 + .1) * u * w; y = lerp(oben, unten, v) + steil * w_o * (u - vor) * (1 - v) + steil * .25 * w * (u - vor) * v; return (bauch * math.sin(PI * min(1, v + .05)) * math.sin(PI * u) + .05, y, z)
    with k.at((0, 0, 0), ry):
        segeltuch(k, P, nx, ny, **kw)
        for j in range(latten + 1 if latten else 1): v = j / latten if latten else 0; q = [P(u, v) for u in (0, .33, .66, 1)]; q = [Vector(x) for x in q]; e = (q[-1] - q[0]) * .03; rohr(k, lc or c, [(*(x + f * e), g, g) for x, f, g in zip(q, (-1, 0, 0, 1), (.026, .03, .03, .026) if j and j < latten else (.024, .034, .034, .022))], 5, 1, up=(1, 0, 0))
        not latten and unten and rohr(k, c, [(*P(u, 1), .022, .022) for u in (0, .5, 1)], 6, 1, up=(1, 0, 0))
def krebs(k, H=2.3, w=1.3, unten=.25, ry=-.3, bauch=.16, tief=.34, nx=6, ny=5, c=KIEFER, **kw):
    """Krebsscherensegel: Spitze unten, zwei gebogene Spieren, oben tief ausgeschnitten"""
    A = lambda s, v: (s * w / 2 * math.sin(min(1, (1 - v) * 1.05) * PI / 2) ** .9 * (1 - .12 * (1 - v) ** 4), lerp(H, unten, v))
    def P(u, v): s = 2 * u - 1; x, y = A(1, v); cut = tief * (H - unten) * (1 - s * s) * (1 - v) ** 1.5; return (x * s, y - cut, .06 + bauch * (1 - s * s) * math.sin(PI * min(1, v + .15)))
    with k.at((0, 0, 0), ry): segeltuch(k, P, nx, ny, **kw); [rohr(k, c, [(A(s, v)[0], A(s, v)[1] + (.06 if v == 0 else 0), .055, .016 + .018 * v, .016 + .018 * v) for v in (0, .2, .45, .7, 1)], 6, 2, up=(0, 0, 1)) for s in (1, -1)]
def fluegel(k, w=1.5, oben=2., unten=.5, ry=0., n=3, c=EICHE, spitz=.25, **kw):
    """Gezackte Flügelsegel (Drachen, Fledermaus, Motte): beidseits des Masts mit Rippen"""
    for s in (1, -1):
        def P(u, v): x = u * w / 2; z = .05 + .22 * math.sin(PI * u * .8); y = lerp(oben + .22 * math.sin(u * PI * .6) - .3 * u * u, unten + .55 * u + spitz * abs(math.sin(u * n * PI)) * .9, v); return (s * (x + .03), y, z + .16 * math.sin(PI * v) * (1 - u * .4))
        nx = n * 2; Q = (lambda u, v: P(u, v)) if s > 0 else (lambda u, v: P(1 - u, v))
        with k.at((0, 0, 0), ry): segeltuch(k, Q, nx, 3, **kw); [rohr(k, c, [(.0, oben - .25, .04, .03, .03), (*Vector(P(i / n, .2)), .022, .022), (*Vector(P(i / n, 1.)), .008, .008)], 5, 1) for i in range(1, n + 1)]
def stag(k, a, b, c_, **kw):
    """Dreieckiges Vorsegel zwischen drei Punkten (oben, vorn unten, hinten unten)"""
    a, b, d = Vector(a), Vector(b), Vector(c_); segeltuch(k, lambda u, v: tuple(a.lerp(b.lerp(d, u), v) + Vector((.14 * math.sin(PI * u) * math.sin(PI * v), 0, 0))), 3, 3, **kw)
def wimpel(k, H, l=.6, w=.16, z=0., c=T, c2=None, art='schwalbe', ry=.4):
    """Wimpel an der Mastspitze, weht nach hinten"""
    n = 5; cs = (c, c if c2 is None else c2)
    f = {'schwalbe': lambda u, v: w * (1 - .25 * u) * (.5 - v) + (.0 if u < .99 else 0), 'spitz': lambda u, v: w * (1 - .95 * u) * (.5 - v), 'gerade': lambda u, v: w * (.5 - v)}[art]
    with k.at((0, H - w * .55, z), ry): segeltuch(k, lambda u, v: (.06 * math.sin(u * 6) * u, f(u, v) + .03 * math.sin(u * 4), -.02 - u * l * ((1 - .3 * (1 - abs(2 * v - 1))) if art == 'schwalbe' and u > .99 else 1)), n, 2, farben=cs, muster='laengs' if c2 is not None else 'uni', dick=.012)
def flagge(k, p, w=.4, l=.28, H=.6, farben=(T,), muster='uni', zeichen=None, ry=PI, c=EICHE, nx=4, ny=3):
    """Flagge am eigenen Stock bei p, weht nach hinten (ry = π)"""
    x, y, z = p; walze(k, c, p, (x, y + H, z), .02, .013, 5); knauf(k, M_GOLD, (x, y + H + .02, z), .032)
    with k.at((x, y + H - .03, z), ry): segeltuch(k, lambda u, v: (.05 * math.sin(u * 5) * u, -v * l - .04 * u, .015 + u * w), nx, ny, farben=farben, muster=muster, zeichen=zeichen, dick=.014)
def tau(k, a, b, r=.011, c=SEIL): walze(k, c, a, b, r, r, 4)

# ====================================================================== Riemen
def riemen(k, D, n=6, ab=.34, zm=0., reihen=1, blatt='oval', c=KIEFER, cb=None, r=.017, hub=.15, rein=.12):
    """Riemen an beiden Seiten in oarL/oarR; Spitzen so weit außen wie beim alten Modell. reihen übereinander (Biremen, Triremen)"""
    cb = cb if cb is not None else c
    for nm, s in (('oarL', 1), ('oarR', -1)):
        if nm not in D['teile']: continue
        px, py, pz = D['teile'][nm]; X = D['hi'][0] - abs(px) if s > 0 else -D['lo'][0] - abs(px); X = min(X, 1.05)
        with k.part(nm, (px, py, pz)):
            for q in range(reihen):
                for i in range(n):
                    z = zm + (i - (n - 1) / 2) * ab - pz + q * ab / reihen; L = X * (1 - .1 * q); y0 = q * hub; a = Vector((-s * rein, .035 + y0, z + .03)); b = Vector((s * L * .78, y0 * .35 - py * .86 - .02, z - .05)); e = Vector((s * L, -py - .1, z - .09)); walze(k, c, a, b, r, r * .85, 4)
                    d = (e - b).normalized(); w = {'oval': .05, 'spitz': .045, 'rund': .065, 'breit': .07}[blatt]; t = Vector((0, 0, 1)); nn = d.cross(t).normalized() * .01
                    if reihen > 1 or n > 6: BA.koerper(k, [tuple(b - t * .012), tuple(b + t * .012), tuple(e + t * .035), tuple(e - t * .035), tuple(b.lerp(e, .6) + nn * 1.6)], [(0, 1, 2, 3), (0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], cb, mt(cb)); continue
                    P = [b, b.lerp(e, .45) + t * w, e + (t * w * .6 if blatt != 'spitz' else Vector()), e - (t * w * .6 if blatt != 'spitz' else Vector()), b.lerp(e, .45) - t * w]
                    V = [tuple(p + nn) for p in P] + [tuple(p - nn) for p in P]; BA.koerper(k, V, [(0, 1, 2, 3, 4), (5, 6, 7, 8, 9)] + [(j, (j + 1) % 5, 5 + (j + 1) % 5, 5 + j) for j in range(5)], cb, mt(cb))

# ====================================================================== Schilde, Aufbauten, Ladung
SF = {'rund': kreis(1, 9), 'oval': kreis(.78, 9, 0, 0, 1.3), 'scutum': [(-.72, 1), (.72, 1), (.72, -1), (-.72, -1)], 'tropfen': [(0, 1), (.62, .82), (.8, .4), (.6, -.3), (0, -1.25), (-.6, -.3), (-.8, .4), (-.62, .82)], 'wappen': [(-.8, 1), (.8, 1), (.8, .0), (.5, -.7), (0, -1.1), (-.5, -.7), (-.8, .0)], 'acht': [(0, .9), (.5, 1.15), (.78, .75), (.45, .1), (.45, -.1), (.78, -.75), (.5, -1.15), (0, -.9), (-.5, -1.15), (-.78, -.75), (-.45, -.1), (-.45, .1), (-.78, .75), (-.5, 1.15)], 'spitz': [(0, 1.3), (.5, .6), (.6, 0), (.5, -.6), (0, -1.3), (-.5, -.6), (-.6, 0), (-.5, .6)], 'pelte': [(-.95, .7), (-.5, .5), (0, .3), (.5, .5), (.95, .7), (.85, -.2), (.45, -.8), (0, -1), (-.45, -.8), (-.85, -.2)], 'eck': [(-.8, .8), (.8, .8), (.8, -.8), (-.8, -.8)], 'zinne': [(-.8, .6), (-.4, 1), (.4, 1), (.8, .6), (.8, -1), (-.8, -1)]}
def schild_(k, p, ry, r, form='rund', c=T, rand=M_GOLD, nabe=M_GOLD, c2=None, rx=0., wolb=.045, zier=None):
    """Kleiner Schild (30–60 Dreiecke), c2 = zweite Farbe im Wechsel der Felder; zier = Zeichen (Name, Farbe)"""
    O = SF[form]; n = len(O); O = O if sum(O[i][0] * O[(i + 1) % n][1] - O[(i + 1) % n][0] * O[i][1] for i in range(n)) > 0 else O[::-1]
    with k.at(p, ry, 1, rx):
        V = [(x * r, y * r, -.012) for x, y in O] + [(x * r, y * r, .014) for x, y in O]; faces(k, V, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(reversed(range(n)))], [rgb(rand)] * n + [tint(EICHE, .8)], mt(rand)); V = [(x * r, y * r, .014) for x, y in O] + [(x * r * .84, y * r * .84, .018) for x, y in O]; faces(k, V, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], [tint(rand, 1.1)] * n, mt(rand))
        for cc in dict.fromkeys([c, c if c2 is None else c2]): F = [(i, (i + 1) % n, n) for i in range(n) if (c if c2 is None or i // 2 % 2 == 0 else c2) == cc]; F and faces(k, [(x * r * .84, y * r * .84, .018) for x, y in O] + [(0, 0, .018 + wolb)], F, [tint(cc, .95 + .08 * (i % 2)) for i in range(len(F))], mt(cc))
        if zier: zeichen(k, zier[0], zier[1], r * .5, (0, 0, .018 + wolb * .8))
        elif nabe is not None: knauf(k, nabe, (0, 0, .018 + wolb), r * .2)
def zeichen(k, name, c, r, p=(0, 0, 0), ry=0, d=.012, rx=0):
    """Flaches Zeichen mit etwas Dicke (Heckspiegel, Aufbauten), schaut nach +z"""
    V, F = [], []
    for Q in Z[name]():
        if sum(Q[i][0] * Q[(i + 1) % len(Q)][1] - Q[(i + 1) % len(Q)][0] * Q[i][1] for i in range(len(Q))) < 0: Q = Q[::-1]
        o = len(V); n = len(Q); V += [(x * r, y * r, d) for x, y in Q] + [(x * r, y * r, 0) for x, y in Q]
        for t in tessellate_polygon([[Vector((x, y, 0)) for x, y in Q]]): a, b, e = (Q[i] for i in t); w = (b[0] - a[0]) * (e[1] - a[1]) - (e[0] - a[0]) * (b[1] - a[1]); F.append(tuple(o + i for i in (t if w > 0 else t[::-1])))
        if r > .135: F += [(o + i, o + n + i, o + n + (i + 1) % n, o + (i + 1) % n) for i in range(n)]
    with k.at(p, ry, 1, rx): faces(k, V, F, [rgb(c)] * len(F), mt(c))
def schildreihe(k, h, Z_, r=.13, form='rund', dy=.03, aus=.045, farben=None, **kw):
    """Schilde außen an der Reling; farben = Liste von (c, c2) im Wechsel"""
    for s in (1, -1):
        for i, z in enumerate(Z_):
            t = h.t(z); a = Vector(h.p(min(1, t + .04), 1, aus, s)); b = Vector(h.p(max(-1, t - .04), 1, aus, s)); d = a - b; q = dict(kw); 
            if farben: q['c'], q['c2'] = farben[i % len(farben)]
            p = h.p(t, 1, aus, s); schild_(k, (p[0], p[1] + dy, p[2]), math.atan2(d.z * s, -d.x * s), r, form, **q)
def strecke(h, a, b, n): return [lerp(h.z(a), h.z(b), i / max(1, n - 1)) for i in range(n)]
def plattform(k, h, z0, z1, y, wand=.0, art='bretter', c=T, holz_=EICHE, deck=DECK, schott=True, rand=M_GOLD, aus=.03, n=3, zin=.11):
    """Erhöhtes Deck quer über den Rumpf von z0 bis z1 in Höhe y. wand = Höhe der Brüstung darüber; art: bretter (geschlossen, Farbe c), zinnen, gelaender, offen, flecht"""
    Zs = [lerp(z0, z1, i / n) for i in range(n + 1)]; X = lambda z, yy: max(.05, h.x(z, min(yy, h.o(z)))) ; up = y > h.sy(h.t((z0 + z1) / 2)) - .12; O = lambda z: X(z, 9) + aus if up else X(z, y) - .05
    F = []; V = []
    for i in range(n):
        a, b = Zs[i], Zs[i + 1]; w0, w1 = O(a) - .02, O(b) - .02; faces(k, [(-w0, y, a), (-w1, y, b), (w1, y, b), (w0, y, a)], [(0, 1, 2, 3)], [tint(deck[i % len(deck)], 1.05)])
        if up:
            for s in (1, -1):
                lo0, lo1 = h.o(a) - .02, h.o(b) - .02; top = y + (wand if art in ('bretter', 'zinnen', 'flecht') else .03); q = [(s * O(a), lo0, a), (s * O(b), lo1, b), (s * O(b), top, b), (s * O(a), top, a)]; cc = c if art != 'flecht' else (0xc39a5c, 0xa97f45)[i % 2]; faces(k, q, [(0, 1, 2, 3) if s < 0 else (3, 2, 1, 0)], [tint(cc, 1 if i % 2 else .93)], mt(cc))
                if top > y + .05: q2 = [(s * (O(a) - .05), y, a), (s * (O(b) - .05), y, b), (s * (O(b) - .05), top, b), (s * (O(a) - .05), top, a)]; faces(k, q2, [(3, 2, 1, 0) if s < 0 else (0, 1, 2, 3)], [tint(holz_, 1.)])
                balken(k, rand, (s * (O(a) - .02), top + .01, a), (s * (O(b) - .02), top + .01, b), .08, .045, mt(rand), fase=0)
                if art == 'zinnen' and i % 1 == 0: m = (a + b) / 2; balken(k, c, (s * (O(m) - .025), top, m), (s * (O(m) - .025), top + zin, m), .05, (b - a) * .55, mt(c), up=(0, 0, 1))
                if art == 'gelaender': balken(k, holz_, (s * (O(a) - .03), y + wand, a), (s * (O(b) - .03), y + wand, b), .035, fase=0); walze(k, holz_, (s * (O(a) - .03), y, a), (s * (O(a) - .03), y + wand, a), .016, n=4)
    for z, e in ((z0, -1), (z1, 1)):
        w = O(z); end = (e > 0) == ((z0 + z1) / 2 > 0)      # end: Seite zum Bug bzw. Heck hin
        if schott: lo = h.yd if not (end and up) else h.o(z) - .05; faces(k, [(-w, lo, z), (w, lo, z), (w, y, z), (-w, y, z)], [(0, 1, 2, 3) if e > 0 else (3, 2, 1, 0)], [tint(holz_, .9)])
        balken(k, rand if up else holz_, (-w, y + .005, z), (w, y + .005, z), .05, .05, mt(rand) if up else 'v', fase=0)
        if end and up and wand and art in ('bretter', 'zinnen', 'flecht'):
            cc = c if art != 'flecht' else 0xc39a5c; balken(k, cc, (-w, y + wand / 2, z), (w, y + wand / 2, z), .05, wand, mt(cc), up=(0, 1, 0)) ; balken(k, rand, (-w, y + wand + .01, z), (w, y + wand + .01, z), .08, .045, mt(rand), fase=0, up=(0, 1, 0)); art == 'zinnen' and [balken(k, c, (x * w, y + wand, z), (x * w, y + wand + zin, z), w * .42, .05, mt(c)) for x in (-.72, 0, .72)]
        if end and art == 'gelaender': balken(k, holz_, (-w + .03, y + wand, z), (w - .03, y + wand, z), .035, fase=0); [walze(k, holz_, (x * (w - .03), y, z), (x * (w - .03), y + wand, z), .018, n=4) for x in (-1, 0, 1)]
def dach(k, p, w, l, h, form='giebel', farben=(T,), m='laengs', n=6, kurve=.0, rand=None, dick=.04, hoch=.0):
    """Dach über einem Deckhaus, First entlang z. p = Mitte auf Traufhöhe; form giebel, tonne, pagode (geschwungen, Ecken hoch), zelt, flach, walm"""
    G = {'giebel': [(0, 1), (.5, .5), (1, 0)], 'tonne': [(0, 1), (.38, .92), (.71, .7), (.92, .38), (1, 0)], 'pagode': [(0, 1), (.22, .55), (.55, .22), (.85, .07), (1, .05)], 'zelt': [(0, 1), (.3, .6), (.65, .25), (1, 0)], 'flach': [(0, .5), (.6, .42), (1, .2)], 'walm': [(0, 1), (.5, .5), (1, 0)]}[form]; Q = [(-x, y) for x, y in reversed(G)][:-1] + G; nq = len(Q) - 1
    def P(u, v):
        i = min(nq - 1, int(u * nq)); f = u * nq - i; x = lerp(Q[i][0], Q[i + 1][0], f); y = lerp(Q[i][1], Q[i + 1][1], f); e = abs(2 * v - 1); zf = 1.
        if form == 'pagode': y += .22 * e ** 3 * (.35 + abs(x)); zf = 1 + .08 * abs(x)
        if form == 'walm': zf = .62 + .38 * (1 - y)
        if form == 'zelt': y -= .1 * (1 - e * e) * (1 - y * .5)
        return (x * w / 2, y * h, (v - .5) * l * zf)
    with k.at(p): segeltuch(k, lambda u, v: P(1 - u, 1 - v), nq, n, farben, (lambda i, j, a, b: j % len(farben)) if m == 'laengs' else m, dick=dick); rand is not None and [balken(k, rand, (0, h + .03, -l / 2 * (.7 if form == 'walm' else 1.02)), (0, h + .03, l / 2 * (.7 if form == 'walm' else 1.02)), .06, .05, mt(rand))]
def haus(k, p, w, l, h, wand=0xa4744a, form='giebel', dh=.25, farben=(T,), rand=EICHE, ueber=.1, tuer=0x3a2619, n=6, offen=False, fenster=0, pf=EICHE, m='laengs'):
    """Deckhaus oder (offen) Sonnendach auf Pfosten; p = Mitte unten"""
    x, y, z = p
    if offen: [walze(k, pf, (x + a * (w / 2 - .03), y, z + b * (l / 2 - .04)), (x + a * (w / 2 - .03), y + h, z + b * (l / 2 - .04)), .024, n=5) for a in (1, -1) for b in ((1, -1) if l < .9 else (1, 0, -1))]
    else:
        k.box(wand, (x, y, z), (w, h, l), b=0, m=mt(wand)); [balken(k, pf, (x + a * w / 2, y, z + b * l / 2), (x + a * w / 2, y + h, z + b * l / 2), .05, fase=0) for a in (1, -1) for b in (1, -1)]; tuer and k.box(tuer, (x, y, z + l / 2 + .005), (w * .3, h * .78, .02), b=0); [k.box(0xffd98a, (x + a * (w / 2 + .004), y + h * .4, z + (i - (fenster - 1) / 2) * l / max(1, fenster)), (.012, h * .36, l / fenster * .4), b=0, m='g') for a in (1, -1) for i in range(fenster)]
    dach(k, (x, y + h, z), w + 2 * ueber, l + 2 * ueber, dh, form, farben, m, n, rand=rand)
def turm(k, p, w, l, h, c=T, rand=M_GOLD, art='zinnen', y_=None, holz_=EICHE, luken=True, zh=.1, bh=.1):
    """Kampfturm an Deck, oben stehen Schützen (Höhe p.y + h)"""
    x, y, z = p; k.box(c, (x, y, z), (w, h, l), b=0, m=mt(c)); [balken(k, holz_, (x + a * w / 2, y, z + b * l / 2), (x + a * w / 2, y + h + bh, z + b * l / 2), .055, fase=0) for a in (1, -1) for b in (1, -1)]; k.box(DECK[0], (x, y + h - .02, z), (w * .98, .03, l * .98), b=0)
    for a, b, q, d in ((1, 0, w, l), (-1, 0, w, l), (0, 1, l, w), (0, -1, l, w)):
        P = lambda u, yy: (x + a * q / 2 + (b != 0) * u * d / 2, yy, z + b * q / 2 + (a != 0) * u * d / 2); balken(k, rand, P(-1, y + h), P(1, y + h), .05, .05, mt(rand), fase=0, up=(0, 1, 0))
        if art == 'zinnen': [balken(k, c, P(u - .2, y + h + bh / 2 + .02), P(u + .2, y + h + bh / 2 + .02), .05, bh + .04, mt(c), fase=0, up=(0, 1, 0)) for u in (-.66, 0, .66)]
        elif art == 'bretter': balken(k, c, P(-1, y + h + bh / 2), P(1, y + h + bh / 2), .045, bh, mt(c), fase=0, up=(0, 1, 0))
        elif art == 'gelaender': balken(k, holz_, P(-1, y + h + bh), P(1, y + h + bh), .035, fase=0)
        luken and h > .22 and balken(k, 0x241a14, P(-.1, y + h * .55), P(.1, y + h * .55), .065, .1, fase=0, up=(0, 1, 0))
def geschuetz(k, p, ry, l=.34, r=.05, c=EISEN2, luke=None, rahmen=None):
    """Kanonenrohr durch die Bordwand, p auf der Außenhaut, schaut nach +z (ry); luke = Farbe des Deckels"""
    with k.at(p, ry):
        k.box(rahmen or 0x1d1510, (0, -.11, -.02), (.2, .2, .05), b=0, m=mt(rahmen) if rahmen else 'v'); rahmen and k.box(0x1d1510, (0, -.085, .0), (.15, .15, .03), b=0)
        if c is not None: dreh(k, [c, c, tint(c, 1.25), tint(c, .25)], [(r * 1.1, -.04), (r * .85, l * .8), (r * 1.25, l * .84), (r * 1.15, l), (r * .55, l)], 7, r=(PI / 2, 0, 0))
        if luke is not None: balken(k, tint(luke, .72), (-.1, .135, .09), (.1, .135, .09), .14, .025, mt(luke), up=(0, .45, 1))
def breitseite(k, h, Z_, y, **kw): [geschuetz(k, (s * (h.x(z, y) - .0), y, z), s * PI / 2, **kw) for s in (1, -1) for z in Z_]
def laterne(k, p, r=.06, c=M_GOLD): x, y, z = p; walze(k, EISEN2, (x, y, z), (x, y + .12, z), .014, n=4); kugel(k, 0xffc860, (x, y + .12 + r, z), (r * .8, r, r * .8), 7, 'g'); dreh(k, c, [(r * 1.1, 0), (r * .5, r * .7), (0, r)], 7, p=(x, y + .12 + r * 1.75, z)); dreh(k, c, [(r * .8, 0), (r * .8, r * .3)], 7, p=(x, y + .11, z))
def fass(k, p, s=1., c=0x9a6a3c): dreh(k, [EISEN, c, c, EISEN, tint(c, 1.2)], [(.1 * s, 0), (.108 * s, .05 * s), (.125 * s, .13 * s), (.108 * s, .21 * s), (.1 * s, .26 * s), (0, .255 * s)], 9, p=p)
def kiste(k, p, s=.24, ry=0., c=0xb58a55): x, y, z = p; k.box(c, p, (s, s * .8, s), (0, ry, 0)); k.box(tint(c, .7), (x, y + s * .32, z), (s * 1.04, s * .14, s * 1.04), (0, ry, 0), b=0)
def sack(k, p, s=1., c=0xd8bf8c): kugel(k, c, (p[0], p[1] + .09 * s, p[2]), (.1 * s, .11 * s, .09 * s), 8); knauf(k, tint(c, .8), (p[0], p[1] + .21 * s, p[2]), .04 * s)
def krug(k, p, s=1., c=0xc07045): dreh(k, [c, c, tint(c, 1.1), c], [(.03 * s, 0), (.09 * s, .12 * s), (.07 * s, .2 * s), (.035 * s, .25 * s), (.05 * s, .3 * s)], 8, p=p)
def korb(k, p, s=1., c=0xc39a5c, inhalt=0xd87a3a): dreh(k, [c, tint(c, 1.15)], [(.08 * s, 0), (.12 * s, .13 * s), (.1 * s, .13 * s)], 8, p=p); [knauf(k, inhalt, (p[0] + math.sin(a) * .05 * s, p[1] + .13 * s, p[2] + math.cos(a) * .05 * s), .05 * s) for a in (0, 2.1, 4.2)]
def ballen(k, p, s=1., c=LEINEN): k.box(c, p, (.28 * s, .18 * s, .2 * s), m=mt(c)); [k.box(SEIL, (p[0] + d * s, p[1] - .002, p[2]), (.022, .186 * s, .206 * s), b=0) for d in (-.07, .07)]
def staemme(k, p, l=.8, n=3, r=.06, c=0x8a5a34): [walze(k, c, (p[0] + (i - (m - 1) / 2) * r * 2.05, p[1] + r + q * r * 1.75, p[2] - l / 2), (p[0] + (i - (m - 1) / 2) * r * 2.05, p[1] + r + q * r * 1.75, p[2] + l / 2), r, n=7, mitte=0xe0bd8c) for q, m in enumerate((n, n - 1)) for i in range(m)]
def stein(k, p, s=.3, c=0xb9a08c): k.box(c, p, (s * 1.3, s * .7, s))
def heu(k, p, s=1.): kugel(k, 0xd9b85a, (p[0], p[1] + .08 * s, p[2]), (.2 * s, .17 * s, .2 * s), 8); kugel(k, 0xe6ca76, (p[0] + .03, p[1] + .18 * s, p[2]), (.12 * s, .12 * s, .12 * s), 7)
LADUNG = dict(fass=fass, kiste=lambda k, p, s=1.: kiste(k, p, .24 * s), sack=sack, krug=krug, korb=korb, ballen=ballen, heu=heu, holz=lambda k, p, s=1.: staemme(k, p, .5 * s), stein=lambda k, p, s=1.: stein(k, p, .28 * s), seide=lambda k, p, s=1.: ballen(k, p, s, T), truhe=lambda k, p, s=1.: (k.box(0x7a4a28, p, (.28 * s, .15 * s, .2 * s)), rohr(k, 0x8a5630, [(p[0] - .14 * s, p[1] + .15 * s, p[2], .1 * s, .1 * s), (p[0] + .14 * s, p[1] + .15 * s, p[2], .1 * s, .1 * s)], 8, 1, up=(0, 1, 0)), [k.box(M_GOLD, (p[0] + d * s, p[1], p[2]), (.03, .26 * s, .215 * s), b=0) for d in (-.1, .1)]), melone=lambda k, p, s=1.: [kugel(k, 0x5f9440, (p[0] + d, p[1] + .08 * s, p[2] + e), .08 * s, 7) for d, e in ((-.08, 0), (.08, .02), (0, .12))], fell=lambda k, p, s=1.: [kugel(k, f, (p[0], p[1] + .05 + i * .07, p[2]), (.16 * s, .05 * s, .12 * s), 8) for i, f in enumerate((FELL_BRAUN, FELL_GRAU, FELL_BRAUN))], erz=lambda k, p, s=1.: [k.rock(q, (p[0] + d, p[1], p[2] + e), (.18 * s, .16 * s, .18 * s)) for q, d, e in ((0x5a6270, -.08, 0), (0x8a5a3a, .1, .03), (0x6c7684, 0, .13))], setzling=lambda k, p, s=1.: (krug(k, p, .6 * s), [platte(k, 0x5f9a44, [(-.03, 0), (.03, 0), (.06, .14), (0, .3), (-.06, .14)], .01, (p[0], p[1] + .17 * s, p[2]), (.5, a, 0)) for a in (0, 2.1, 4.2)]), fisch=lambda k, p, s=1.: (korb(k, p, s, 0xa98a55, 0x9db2c0), kugel(k, 0x8fa8bc, (p[0], p[1] + .17 * s, p[2]), (.05 * s, .05 * s, .13 * s), 7)), muschel=lambda k, p, s=1.: dreh(k, [0xe8b8a8, 0xf3d8c8], [(.12 * s, 0), (.08 * s, .07 * s), (0, .1 * s)], 9, p=p), glut=lambda k, p, s=1.: (dreh(k, [EISEN2, EISEN2, 0xff8a30], [(.04 * s, 0), (.06 * s, .1 * s), (.13 * s, .2 * s), (0, .22 * s)], 8, p=p), kugel(k, 0xffa040, (p[0], p[1] + .24 * s, p[2]), (.07 * s, .09 * s, .07 * s), 6, 'g')))
def laden(k, h, L, s=1.):
    """L = [(Art, x, z, Größe)] auf Deck"""
    for a, x, z, *g in L: LADUNG[a](k, (x, h.yd, z), (g[0] if g else 1.) * s)
def ruder(k, h, art='heck', c=EICHE, s=1):
    """Steuer: heck = Ruderblatt mit Pinne, seite = Steuerriemen an einer oder beiden Seiten"""
    if art == 'heck': t = h.p(-1, .95); u = h.p(-1, .12); balken(k, c, (h.x0, u[1] - .02, u[2] - .07), (h.x0, t[1], t[2] - .06), .05, .18); rohr(k, c, [(h.x0, t[1] + .02, t[2] - .06, .024, .024), (h.x0 + .02, t[1] + .09, t[2] + .12, .022, .022), (h.x0 + .05, t[1] + .09, t[2] + .35, .018, .018)], 5, 1)
    else:
        for q in ((1, -1) if art == 'beide' else (s,)): z = h.z(-.78); x = h.x(z) + .04; y = h.o(z); walze(k, c, (q * (x - .06), y + .3, z + .16), (q * (x + .06), -.12, z - .22), .022, .024, 5); balken(k, c, (q * (x + .05), .02, z - .18), (q * (x + .09), -.33, z - .32), .035, .13, up=(0, 0, 1))
def augen(k, h, t=.86, y=.9, r=.075, c=LEINEN, p=0x1b1512, iris=None):
    """Aufgemalte Augen am Bug"""
    for s in (1, -1): a = Vector(h.p(t, y, .012, s)); b = Vector(h.p(t - .06, y, .012, s)); d = a - b; ry = math.atan2(d.z * s, -d.x * s); zeichen(k, 'auge', c, r * 1.5, a[:], ry, .01); schild_(k, (a + Vector((s * .012, 0, 0)))[:], ry, r * .5, 'rund', p, iris if iris is not None else p, None, wolb=.01)
def wandzier(k, h, name, c, Z_, y=.3, r=.1, rand=None):
    """Zeichen auf der Bordwand"""
    for s in (1, -1):
        for z in Z_: t = h.t(z); yy = (y - h.ky(t)) / (h.sy(t) - h.ky(t)); a = Vector(h.p(min(1, t + .03), yy, .012, s)); b = Vector(h.p(max(-1, t - .03), yy, .012, s)); d = a - b; zeichen(k, name, c, r, h.p(t, yy, .014, s), math.atan2(d.z * s, -d.x * s), .01)

# ====================================================================== andere Rümpfe
class Flaeche(Rumpf):
    """Deck auf Flößen und Doppelrümpfen: rechteckig mit Breite B"""
    def b(s, t): return s.B
    def sec(s, r): return 1.
    def sy(s, t): return s.yd + s.bord
def buendel(k, h, farben=SCHILF, band_=0x8a5a30, seiten=1, hoch=.5, r=.2, ende=None, n=6, spitz=.3, bord=True):
    """Schilfboot: dicke gebundene Wülste mit hochgezogenen Enden, in der Mitte ein flaches Deck. ende = Farbe der Spitzen"""
    L = h.L; zt = h.zm
    def W(x0, rr, y0, hh, c, e=.0):
        P = []
        for i in range(9): t = -1 + i / 4; f = 1 - abs(t) ** 3.2; x = x0 * (1 - .92 * abs(t) ** 2.6); P.append((x, y0 + hh * abs(t) ** 3, zt + L * t * (1 - .1 * abs(t) ** 6), rr * (spitz + (1 - spitz) * f), rr * (spitz + (1 - spitz) * f)))
        rohr(k, c, P, 9, 1, mt(c), (1, 1), up=(0, 1, 0)); return P
    w = h.B - r * .9; A = [W(s * w, r, -.02, hoch, farben[0]) for s in (1, -1)]; W(0, r * 1.25, -.2, hoch + .17, farben[1]); bord and [W(s * (h.B - .03), r * .5, h.yd + .03, hoch * .92, T if bord == 'T' else farben[2]) for s in (1, -1)]
    for t in [-.78 + i * 1.56 / (n - 1) for i in range(n)]:
        i = (t + 1) * 4; j = min(7, int(i)); f = i - j; q = [lerp(a, b, f) for a, b in zip(A[0][j], A[0][j + 1])]
        for s in (1, -1): ring(k, band_, (s * q[0], q[1], q[2]), (-s * .25 * sg(t) * abs(t) ** 2, .8 * sg(t) * abs(t) ** 2, 1), q[3] * 1.1, .05, q[3] * .9, 9, mt(band_))
    dz = .74; Zs = [zt + L * dz * (-1 + i / 4) for i in range(9)]
    for i in range(8): a, b = Zs[i], Zs[i + 1]; w0, w1 = (h.B * (1 - .92 * abs((z - zt) / L) ** 2.6) - .04 for z in (a, b)); faces(k, [(-w0, h.yd, a), (-w1, h.yd, b), (w1, h.yd, b), (w0, h.yd, a)], [(0, 1, 2, 3)], [tint(farben[i % 2 + 1], 1.02)]); [faces(k, [(s * w0, h.yd, a), (s * w1, h.yd, b), (s * w1, 0, b), (s * w0, 0, a)], [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], [tint(farben[0], .9)]) for s in (1, -1)]
    for z in (Zs[0], Zs[-1]): w0 = h.B * (1 - .92 * dz ** 2.6) - .04; balken(k, band_, (-w0, h.yd - .02, z), (w0, h.yd - .02, z), .06, None, mt(band_))
def deckplatte(k, w, z0, z1, y, n=9, c=DECK, rand=EICHE, dick=.07, quer=True, rm=None):
    """Plattform aus Querbohlen"""
    for i in range(n): a = lerp(z0, z1, i / n) + .008; b = lerp(z0, z1, (i + 1) / n) - .008; k.box(tint(c[i % len(c)], .96 + .08 * (i % 2)), (0, y - dick, (a + b) / 2), (2 * w, dick, b - a), b=0)
    for s in (1, -1): balken(k, rand, (s * w, y - dick * .3, z0 - .03), (s * w, y - dick * .3, z1 + .03), .07, .1, mt(rand))
def floss(k, w, z0, z1, y, n=5, c=(0x94633a, 0x855631, 0xa87648), r=None, spitz=.22, band_=SEIL):
    """Floß aus dicken Stämmen, in der Mitte länger"""
    r = r or w / n
    for i in range(n): x = (i - (n - 1) / 2) * 2 * r; e = spitz * (1 - abs(2 * i / (n - 1) - 1)); walze(k, c[i % len(c)], (x, y - r, z0 - e * .6), (x, y - r, z1 + e), r * 1.02, r * .94, 9, mitte=0xe2c08c)
    for z in (lerp(z0, z1, .12), lerp(z0, z1, .5), lerp(z0, z1, .88)): balken(k, tint(c[1], .8), (-w - .05, y + .01, z), (w + .05, y + .01, z), .08, .05); [ring(k, band_, ((i - (n - 1) / 2) * 2 * r, y - r, z), (0, 0, 1), r * 1.1, .05, r * .95, 8) for i in (0, n - 1)]
def boot(k, x, B, za, zb, yd, farben, reling=EICHE, form='einbaum', bug='stumpf', heck='stumpf', zier=None, deck_an=True, n=9, s=.2, fig=None, fc=None, r=.045, hs=None, sb=None, **kw):
    """Ganzes kleines Boot neben der Mitte (Doppelrümpfe, Ausleger, Beiboote)"""
    h = Rumpf(yd, B, za, zb, **{**FORM[form], 'n': n, **kw}); k.st.append(k.st[-1] @ __import__('mathutils').Matrix.Translation((x, 0, 0))); rumpf(k, h, farben, reling, latten=2, dicke=.035, deck_an=deck_an); steven(k, h, 1, bug, farben[-1] if farben[-1] != T else EICHE, s=s, r=r, fig=fig, fc=fc, **({'gr': .13} if fig else {})); steven(k, h, -1, heck, farben[-1] if farben[-1] != T else EICHE, s=hs or s, r=r); k.st.pop(); return h
def rad_(k, name, p, r, n=9, w=.3, c=ROTH, ce=EISEN2):
    """Schaufelrad, dreht um x"""
    with k.part(name, p):
        for i in range(n): a = i / n * TAU; balken(k, c, (-w / 2, math.cos(a) * r * .86, math.sin(a) * r * .86), (w / 2, math.cos(a) * r * .86, math.sin(a) * r * .86), .035, r * .28, mt(c), fase=0, up=(0, math.cos(a), math.sin(a))); [balken(k, ce, (x, 0, 0), (x, math.cos(a) * r * .95, math.sin(a) * r * .95), .03, fase=0) for x in (-w * .36, w * .36)]
        walze(k, ce, (-w * .6, 0, 0), (w * .6, 0, 0), .06, n=8)
def radkasten(k, s, p, r, w=.34, c=T, rand=M_BRONZE, n=8, zier=None):
    """Halbrunder Kasten über dem Schaufelrad, außen Fächer; p = Radmitte innen an der Bordwand"""
    x, y, z = p; P = lambda a, q, d: (x + s * d, y + math.sin(a) * q, z + math.cos(a) * q)
    for i in range(n):
        a, b = PI * i / n, PI * (i + 1) / n; f = [P(a, r, 0), P(b, r, 0), P(b, r, w), P(a, r, w)]; g = (0, 1, 2, 3); N = (Vector(f[1]) - Vector(f[0])).cross(Vector(f[2]) - Vector(f[0])); faces(k, f, [g if N.dot(Vector((0, math.sin(a + .1), math.cos(a + .1)))) > 0 else g[::-1]], [tint(c, .92 + .1 * (i % 2))], mt(c)); cc = c if i % 2 else LEINEN; q = [P(a, r, w), P(b, r, w), P(b, r * .3, w), P(a, r * .3, w)]; N = (Vector(q[1]) - Vector(q[0])).cross(Vector(q[2]) - Vector(q[0])); faces(k, q, [g if N.x * s > 0 else g[::-1]], [rgb(cc)], mt(cc))
        balken(k, rand, P(a, r, w), P(b, r, w), .05, None, mt(rand), fase=0)
    ring(k, rand, (x + s * w, y + .0, z), (1, 0, 0), r * .32, .05, .01, 10, mt(rand)); balken(k, rand, (x + s * w, y, z - r * 1.05), (x + s * w, y, z + r * 1.05), .06, None, mt(rand))
def schlot(k, H, r=.12, c=EISEN2, band_=T, ring_=M_BRONZE, n=10, krone=True):
    """Schornstein ab y 0"""
    dreh(k, [c, c, band_, c, c, 0x17120f], [(r * 1.35, 0), (r * 1.05, .08), (r, H * .5), (r, H * .72), (r * .96, H * .9), (r * 1.3, H) if krone else (r, H), (0, H - .02)], n, 'v') if band_ != T else [dreh(k, cc, P, n, m) for cc, P, m in ((c, [(r * 1.35, 0), (r * 1.05, .08), (r, H * .5)], 'v'), (T, [(r, H * .5), (r, H * .74)], 't'), ([c, c, 0x17120f], [(r, H * .74), (r * .96, H * .9), (r * (1.35 if krone else 1), H), (0, H - .03)], 'v'))]; [ring(k, ring_, (0, y * H, 0), (0, 1, 0), r * 1.14, .035, r * .9, n) for y in (.5, .74)]

# ====================================================================== Schiff: Maße aus schiffe.json, Spielregeln für Bauteile
class Schiff:
    """k, D (Daten), h (Rumpf), art (war cog troop), g = Größe gegen das Lastschiff (troop 1,3)"""
    def __init__(s, k, name): s.k, s.n, s.D = k, name, DATEN[name]; s.art = 'troop' if 'troop' in name else 'cog' if 'cog' in name else 'war'; s.g = 1.3 if s.art == 'troop' else 1.; t = s.D['teile']; s.m = t.get('mast'); s.px = abs(t['oarL'][0]) if 'oarL' in t else s.D['hi'][0] * .6; s.yd = {'ship_boat': .085, 'ship_canoe': .06, 'ship_cog': .32, 'ship_fire': .13, 'ship_gun': .5, 'ship_iron': .44, 'ship_troop': .5}.get(name, {'war': .25, 'cog': .32, 'troop': .5}[s.art]); s.lo, s.hi = s.D['lo'], s.D['hi']; s.H = s.hi[1] - (s.m[1] if s.m else 0) - .08; s.mann = s.D['mann']
    def form(s, f, za=.2, zb=.25, B=None, **kw): s.h = Rumpf(s.yd, B or s.px + .01, s.lo[2] + za, s.hi[2] - zb, **{**FORM[f], **({'bord': FORM[f]['bord'] * 1.25, 'kiel': .4} if s.art == 'troop' else {}), **kw}); return s.h
    def mast(s): return s.k.part('mast', tuple(s.m))
def heben(f, ao=.45, aos=.5, jit=.04, up=6.):
    """Wie lift in sea.py: der Umgebungsschatten rechnet ohne Boden, sonst würde der Rumpf unter Wasser schwarz"""
    def g(k):
        k.cull = False; k.ao, k.aos, k.jit = ao, aos, jit; f(k); real = k.build
        def move(d):
            for nm, L in k.L.items():
                if nm in k.parts: k.parts[nm]['p'] = (k.parts[nm]['p'][0], k.parts[nm]['p'][1] + d, k.parts[nm]['p'][2])
                else: L[0][:] = [(x, y + d, z) for x, y, z in L[0]]
        def build(name, coll):
            old = set(coll.objects); move(up); root = real(name, coll); move(-up)
            for o in set(coll.objects) - old:
                if o.get('part'): o.location.z -= up; o['p'] = [round(x, 4) for x in k.parts[o['part']]['p']]
                else:
                    for v in o.data.vertices: v.co.z -= up
            return root
        k.build = build
    return g
def pruefen(n, k):
    """Maße gegen das alte Modell (Grenzen wie tools/stil.mjs)"""
    D = DATEN[n]; w = []; P = []; t = k.tris(); top = 1500 if n in ('ship_boat', 'ship_canoe') else 4000
    for q, (v, *_) in k.L.items(): o = k.parts.get(q, {'p': (0, 0, 0)})['p']; P += [tuple(a + b for a, b in zip(p, o)) for p in v]
    lo, hi = [min(p[i] for p in P) for i in range(3)], [max(p[i] for p in P) for i in range(3)]; f = [(hi[i] - lo[i]) / (D['hi'][i] - D['lo'][i]) for i in (0, 2)] + [hi[1] / D['hi'][1]]
    for a, x, l, h in zip(('Breite', 'Länge', 'Höhe'), f, (.77, .77, .72), (1.28, 1.28, 1.38)): l < x < h or w.append(f'{a} ×{x:.2f}')
    t > top and w.append(f'{t} Dreiecke'); w += [f'Teil {q} fehlt' for q in D['teile'] if q not in k.L] + [f'Teil {q} unbekannt' for q in k.L if q and q not in D['teile']]; any('t' in m for *_, m in k.L.values()) or w.append('keine Spielerfarbe')
    len(k.smoke) < D['rauch'] and w.append(f"Rauchstellen {len(k.smoke)} statt {D['rauch']}"); return w, [round(x, 2) for x in f]
def neu(n): k = Kit(zlib.crc32(n.encode()) % 9973); k.jit = .04; k.cull = False; return k
def bauen(datei, L, liste):
    """L = {Name: Funktion(k)} → assets/raw/<datei>.glb und blender/neustil/<liste>.json"""
    import bpy; RAW = os.path.join(HERE, '..', 'assets', 'raw'); os.makedirs(RAW, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); stil.SPAR[0] = stil.FEIN[0] = True; coll = bpy.data.collections.new('ss'); bpy.context.scene.collection.children.link(coll); mangel = 0; gut = []
    for n, f in L.items():
        k = neu(n)
        try: heben(f)(k)
        except Exception: traceback.print_exc(); print('FEHLER in', n, flush=True); mangel += 1; continue
        w, q = pruefen(n, k); mangel += bool(w); print(f'{n} {k.tris()} Dreiecke ×', q, '  ACHTUNG ' + '; '.join(w) if w else '', flush=True); alt = set(coll.objects); k.build('st_' + n, coll); O = [p for p in coll.objects if p not in alt]; stil.malen(O); BA.haengen(O); gut.append(n)
    export(os.path.join(RAW, datei + '.glb'), coll); stil.liste(liste, gut); return mangel
def schau(L, datei, spalten=4, dreh_=.75):
    """Vorschau ohne Spiel"""
    def f(b):
        def g(k):
            b(k)
            for v, *_ in k.L.values(): v[:] = [tuple(x * .21 for x in p) for p in v]
            for nm, q in k.parts.items(): q['p'] = [x * .21 for x in q['p']]
        return g
    def z(n, b):
        def g(k): b(k); w, q = pruefen(n, k); print('MASS', n, k.tris(), q, 'ACHTUNG ' + '; '.join(w) if w else '', flush=True)
        return g
    SK.schau({n: f(z(n, b)) for n, b in L.items()}, datei, True, spalten, dreh_)
