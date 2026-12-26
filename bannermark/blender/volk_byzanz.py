# Trachten für Volk 26 Byzantiner (9.–12. Jahrhundert) aus dem Baukasten tracht.py, dazu die eigene Einheit Kataphrakt (u_f26) und die Truppen der späten Zeit (guard, rep, cuir).
# Lange Tuniken mit bestickten Goldsäumen, Schulterscheiben und Zierstreifen, gesteppter Kavadion, Lamellenpanzer (Klivanion) mit Schulterpteryges, spitze Helme mit Federbusch und Nackenschutz, phrygische Kappen, Tropfenschilde mit Raute.
from volk_imm import *
from neuvolk import spaete, sparsam
H26, HA26 = 0xdba77c, 0x35241a
WEIS, KREM, SCHW, PUR, GEL, BLA, SMA, ROT26, EIS, EIS2, BRO, LED26, HOL26, SAND = 0xf1ebdf, 0xe2d3b2, 0x2a2422, 0x6f2a54, 0xe3b23e, 0x355f96, 0x2f7f62, 0xa8382a, 0xa7b0b6, 0x707b84, 0xc48a3c, 0x7a5236, 0x6a4a32, 0xc4a878
KL = 0xdfe4e8
# ---------- Kopf ----------
def kopf26(k, bart_=True, haar=HA26):
    """Kopf mit kurzem dunklem Bart"""
    head(k, H26, haar, hairs=True); bart_ and k.cone(haar, (0, .488, .03), .056, -.055, 5, (.2, 0, 0))
def phryg(k, c=T, band=GEL, bart_=True):
    """Phrygische Kappe: weiche Filzmütze, Zipfel fällt nach vorn"""
    kopf26(k, bart_); lat(k, [(.0965, .55), (.0965, .575)], band, 8, (0, 0, -.004), cap=False, m=mt(band)); lat(k, [(.095, .572), (.09, .625), (.066, .68), (.03, .7)], c, 8, (0, 0, -.004), m=mt(c)); k.rod(c, (0, .67, .0), (0, .715, .07), .058, 6, .8, m=mt(c)); k.ball(c, (0, .7, .098), (.044, .042, .042), 0, m=mt(c))
def spitz(k, c=EIS, zier=BRO, nacken=T, busch_=T, hoch=.13, bart_=True, h=.13):
    """Spitzer Spangenhelm mit Stirnreif, Nackenschutz und Federbusch"""
    kopf26(k, bart_); glocke(k, [(.102, .548), (.101, .574), (.082, .63), (.045, .67), (0, .7)], [zier, c, c, c], 8); k.box(zier, (0, .572, .097), (.018, .075, .014), (-.42, 0, 0), b=0); nacken and nackentuch(k, nacken, .562, h, .099, .13, .03, 5, .95); busch_ and busch(k, (0, .685, -.004), hoch, .036, busch_, 5)
def kamm(k, c=GEL, zier=BRO, buersten=T, nacken=T):
    """Prunkhelm der Garde: runde Glocke mit Bügelkamm"""
    kopf26(k); glocke(k, [(.103, .545), (.102, .575), (.085, .63), (0, .665)], [zier, c, c], 8); k.box(zier, (0, .56, .094), (.12, .018, .02), b=0); two(k, [(0, .6, .1), (0, .68, .075), (0, .725, .0), (0, .69, -.09), (0, .56, -.125), (0, .6, -.09), (0, .65, .0)], [(0, 1, 2, 6), (6, 2, 3, 5), (5, 3, 4)], buersten, mt(buersten)); nackentuch(k, nacken, .56, .13, .099, .13, .03, 5, 1.)
def bund(k, c=KREM, c2=T, bart_=True):
    """Fakiolion: Filzkappe mit umwickeltem Tuch"""
    kopf26(k, bart_); glocke(k, [(.112, .548), (.12, .578), (.1, .605)], [c, tint(c, .92)], 8, cap=False); lat(k, [(.095, .59), (.075, .635), (0, .655)], c2, 8, (0, 0, -.004), m=mt(c2))
def kapuze(k, c=T, bart_=True):
    """Gugel mit Schulterkragen"""
    kopf26(k, bart_); lat(k, [(.1, .52), (.103, .575), (.08, .635), (0, .665)], c, 8, (0, 0, -.022), m=mt(c)); nackentuch(k, c, .55, .13, .1, .112, .0, 4, 1.2); kragen(k, c, .14, .36, .44, 8, GEL if c != GEL else PUR)
def schleier(k, c=WEIS, c2=GEL): kopf26(k); lat(k, [(.098, .555), (.09, .615), (0, .655)], c, 8, (0, 0, -.006), m=mt(c)); lat(k, [(.1, .552), (.1, .568)], c2, 8, (0, 0, -.006), cap=False, m=mt(c2)); nackentuch(k, c, .56, .19, .099, .135, .03, 6, .9)
def stemma(k): kopf26(k); lat(k, [(.099, .55), (.104, .6)], GEL, 8, (0, 0, -.004), cap=False); lat(k, [(.092, .59), (.07, .64), (0, .655)], T, 8, (0, 0, -.004), m='t'); [k.ball(c, (math.sin(a) * .1, .582, math.cos(a) * .1), .014, 0) for a, c in ((0, ROT26), (.75, SMA), (-.75, SMA))]; [k.rod(GEL, (q * .09, .56, .05), (q * .1, .47, .055), .007, 3) for q in (1, -1)]
# ---------- Rumpf ----------
def tunika(k, c=T, saum=GEL, w=1., gurt=LED26, lang=False, clavi=None, rock=None):
    """Tunika mit besticktem Saum, Halsborte, Schulterscheiben; clavi = zwei senkrechte Zierstreifen"""
    rock = rock or c; torso(k, c, mt(c), rock, mt(rock), gurt, w, lang); y0, r = (.05, .153) if lang else (.115, .131); lat(k, [(r * w, y0 - .002), (r * w * .975, y0 + .03)], saum, 8, s=(1, 1, .82), cap=False, ph=PI / 8 * 0, m=mt(saum)); lat(k, [(.082 * w, .418), (.055, .44)], saum, 8, s=(1, 1, .8), cap=False, m=mt(saum))
    clavi and [k.box(clavi, (q * .045 * w, .245, .074 * w), (.022, .165, .012), b=0, m=mt(clavi)) for q in (1, -1)]
def kavadion(k, c=KREM, naht=SAND, w=1.04, gurt=LED26, rock=T):
    """Gesteppter Waffenrock mit Längsnähten"""
    torso(k, c, mt(c), rock, mt(rock), gurt, w); [k.box(naht, (x * w, .243, (.079 - abs(x) * .12) * w), (.012, .165, .01), b=0) for x in (-.056, -.019, .019, .056)]
def klivanion(k, c=EIS, c2=EIS2, w=1.06, rock=T, saum=GEL, gurt=PUR, pt=None, binde=T, n=4, lang=False):
    """Lamellenpanzer: Reihen aufrechter Plättchen, Brustbinde der Offiziere in Spielerfarbe, Pteryges über dem Rock"""
    torso(k, c, mt(c), rock, mt(rock), gurt, w, lang); h = .165 / n
    for i in range(n): y = .245 + i * h; lat(k, [(.107 * w, y), (.101 * w, y + h * 1.12)], c if i % 2 == 0 else c2, 10, s=(1, 1, .8), cap=False, m=mt(c if i % 2 == 0 else c2))
    y0, r = (.05, .153) if lang else (.115, .131); lat(k, [(r * w, y0 - .002), (r * w * .975, y0 + .028)], saum, 8, s=(1, 1, .82), cap=False, m=mt(saum)); pt and lappen(k, pt, 7, w, .085, .0, .232); binde and (lat(k, [(.1085 * w, .33), (.107 * w, .356)], binde, 10, s=(1, 1, .8), cap=False, m=mt(binde)), k.box(GEL, (0, .333, .087 * w), (.03, .03, .012), (0, 0, PI / 4), b=0))
def pter(k, c=T, d=1.): [k.rod(c, (s * .1, .425, 0), (s * .155 * d, .36, 0), .034, 6, 1.5, m=mt(c)) for s in (1, -1)]       # Schulterstücke
def tabl(k, c=PUR, zier=GEL):
    """Chlamys: Mantel auf der rechten Schulter gefibelt, mit Goldfeld"""
    cape(k, c, mt(c), .3, .125, flare=1.45); two(k, [(-.12, .42, .06), (.075, .432, .062), (.03, .3, .104), (-.12, .24, .1)], [(0, 1, 2, 3)], c, mt(c)); two(k, [(-.1, .36, .097), (-.02, .375, .1), (-.025, .305, .112), (-.1, .285, .108)], [(0, 1, 2, 3)], zier); k.ball(GEL, (.085, .425, .06), .02, 0)
# ---------- Waffen ----------
def kontos(k, H, L=1.1, s=1., wimpel=False, quer=False):
    """Kontarion: langer Speer, wahlweise mit Wimpel oder Knebel"""
    b, a = schaft(k, H, L, -.26, HOL26, .013); klinge_(k, b, a, [(-.012, -.02), (.012, -.02), (.03 * s, .05 * s), (0, .18 * s), (-.03 * s, .05 * s)], KL, .013); quer and k.rod(KL, (b[0] - .045, b[1] - .025, b[2]), (b[0] + .045, b[1] - .025, b[2]), .008, 4)
    if wimpel: x, y, z = b; [two(k, [(x, y - .05 - .05 * i, z), (x, y - .1 - .05 * i, z), (x - .02, y - .085 - .06 * i, z - .19)], [(0, 1, 2)], c, mt(c)) for i, c in enumerate((T, GEL, T))]
def menavlion(k, H): b, a = schaft(k, H, 1.0, -.26, HOL26, .017); klinge_(k, b, a, [(-.016, -.03), (.016, -.03), (.045, .06), (.03, .2), (0, .3), (-.03, .2), (-.045, .06)], KL, .015); k.cyl(T, (b[0], b[1] - .1, b[2] - .01), .022, .06, 5, m='t')
def spathion(k, H, L=.42): swordw(k, H, L, .036, KL, GEL, .55)
def paramerion(k, H, L=.42):
    """Leicht gekrümmter Säbel"""
    with k.at(H, 0, 1, .55): k.rod(LED26, (0, -.06, 0), (0, .04, 0), .014, 5); k.box(GEL, (0, .045, 0), (.085, .018, .028), b=0); plate(k, [(-.016, .055), (.018, .055), (.026, L * .5), (.006, L * .85), (-.03, L * 1.05), (-.012, L * .5)], .013, KL)
def keule(k, H, L=.34, c=GEL):
    """Streitkolben (Vardoukion) mit kantigem Eisenkopf"""
    with k.at(H, 0, 1, .5): k.rod(HOL26, (0, -.1, 0), (0, L, 0), .014, 5); k.cyl(T, (0, -.07, 0), .018, .05, 5, m='t'); lat(k, [(.02, L - .03), (.052, L + .01), (.052, L + .06), (.0, L + .1)], c, 6)
TROPF = lambda w, h: [(-w, h * .5), (-w * .72, -h * .12), (0, -h), (w * .72, -h * .12), (w, h * .5), (w * .62, h * .92), (0, h * 1.08), (-w * .62, h * .92)]
def tropfen(k, p, ry, w=.1, h=.2, c=T, rand=GEL, z=GEL, art=0):
    """Tropfenschild: Raute, Streifen oder Doppeladler"""
    form(k, p, ry, TROPF(w, h), c, rand, 1.1, .035, KREM, h * .3)
    with k.at((p[0], p[1] + h * .3, p[2]), ry):
        if art == 0: zeichen(k, [(-.45 * w, 0), (0, -.55 * h), (.45 * w, 0), (0, .5 * h)], z, .034); zeichen(k, [(-.2 * w, 0), (0, -.24 * h), (.2 * w, 0), (0, .22 * h)], T if z != T else GEL, .041)
        elif art == 1: [zeichen(k, [(q * w * .85, .16 * h), (q * w * .7, .4 * h), (0, .02 * h), (0, -.24 * h)][::q], z, .036) for q in (1, -1)]
        else: [zeichen(k, [(0, -.1 * h), (q * w * .3, -.2 * h), (q * w * .72, .12 * h), (q * w * .6, .36 * h), (q * w * .28, .2 * h), (q * w * .22, .46 * h), (0, .2 * h)][::q], z, .036) for q in (1, -1)]; zeichen(k, [(-.25 * w, -.5 * h), (.25 * w, -.5 * h), (0, 0)], z, .032)
def scheibe(k, p, ry, r=.12, C=(T, KREM), n=8): rund(k, p, ry, r, C, GEL, GEL, n, .022, 1.08)
def labaron(k, H):
    """Flammula: quadratisches Goldtuch-Banner am Querholz mit Raute und drei Zungen"""
    x, y, z = mast_(k, H, 1.2, c=HOL26); k.rod(GEL, (x - .19, y - .05, z + .02), (x + .19, y - .05, z + .02), .011, 4); tuch(k, x, y - .055, z, .34, .34, 'zungen', T, lambda k: (zeichen(k, [(-.1, 0), (0, -.1), (.1, 0), (0, .1)], GEL), zeichen(k, [(-.05, 0), (0, -.05), (.05, 0), (0, .05)], PUR, .012)), GEL)
def stab26(k, H): x, y, z = stab_(k, H, .6, c=HOL26); licht(k, (x, y + .05, z)); lat(k, [(.02, -.05), (.036, -.02), (.02, .01)], GEL, 6, (x, y, z), cap=False); k.cyl(T, (x, y - .1, z), .02, .05, 5, m='t')
def phiole(k, H): lat(k, [(.02, -.1), (.045, -.06), (.02, -.01), (.026, .015)], [SMA, SMA, GEL], 6, (H[0], H[1] + .02, H[2] + .04))
def feuertopf(k, H):
    """Tontopf mit flüssigem Feuer"""
    x, y, z = H[0], H[1] - .03, H[2] + .045; lat(k, [(.025, -.05), (.062, .0), (.05, .04), (.025, .055), (.032, .07)], [0xb8683a, T, 0xb8683a, 0xb8683a], 7, (x, y, z), cap=0xff8a2a); k.cone(0xffb04a, (x, y + .065, z), .024, .07, 4, m='g')
def kocher26(k, n=3): k.rod(LED26, (.03, .18, -.115), (.1, .38, -.115), .036, 5, 1.1); k.rod(T, (.082, .328, -.115), (.092, .355, -.115), .042, 5, m='t'); [k.box(c, (.105 + i * .02, .415 - i * .006, -.115 + .012 * (i % 2)), (.012, .06, .012), (0, 0, -.33), b=0) for i, c in enumerate((WEIS, ROT26, WEIS, GEL)[:n])]
# ---------- Reittier ----------
def ross26(k, c=0x8a5a34, mane=0x2a1d16, lang=False, dk=T, **kw):
    """Pferd mit bestickter Decke, Riemenzeug und Stirnscheibe"""
    pferd(k, c, mane, maehne='kurz', dick=1.03, **kw); decke(k, LANG if lang else SATTEL, .25 if lang else .33, dk, GEL, None); zaum(k, ROT26, GEL); lang or gurt(k, ROT26); return SY
V26 = Volk(26, H26,
    bein={'*': lambda k: hose(k, KREM, LED26), 'worker': lambda k: hose(k, SAND, LED26), 'worker_1': lambda k: hose(k, KREM, LED26, 1., SAND), 'spear': lambda k: hose(k, ROT26, LED26, 1., KREM), 'spear_1': lambda k: hose(k, BLA, LED26, 1., EIS2), 'sword': lambda k: hose(k, SMA, LED26), 'sword_1': lambda k: hose(k, ROT26, LED26, 1., EIS2), 'archer': lambda k: hose(k, KREM, LED26, 1., LED26), 'archer_1': lambda k: hose(k, BLA, LED26), 'xbow': lambda k: hose(k, SCHW, LED26, 1., KREM), 'musk': lambda k: hose(k, ROT26, SCHW), 'gunner': lambda k: hose(k, SCHW, LED26), 'skirm': lambda k: hose(k, SAND, LED26, 1., LED26), 'gren': lambda k: hose(k, LED26, SCHW, 1.04), 'keg': lambda k: hose(k, BLA, LED26)},
    arm={'*': a_(T, zier=stulpe(GEL)), 'worker': a_(KREM), 'worker_1': a_(BLA, zier=stulpe(GEL)), 'scout': a_(SMA, zier=stulpe(GEL)), 'spear': a_(KREM, zier=stulpe(LED26)), 'spear_1': a_(T, zier=stulpe(EIS2)), 'sword': a_(T, zier=stulpe(LED26)), 'sword_1': a_(ROT26, zier=stulpe(GEL, 1.05)), 'archer': a_(KREM, zier=stulpe(LED26)), 'archer_1': a_(BLA, zier=stulpe(LED26)), 'xbow': a_(SCHW, zier=stulpe(LED26)), 'healer': a_(WEIS, zier=stulpe(GEL)), 'banner': a_(WEIS, zier=stulpe(GEL)), 'rider': a_(KREM, zier=stulpe(T)), 'rider_1': a_(ROT26, zier=stulpe(EIS2)), 'knight': a_(T, None, 1.05, stulpe(EIS, 1.05)),
         'gunner': a_(SCHW, zier=stulpe(LED26)), 'musk': a_(T, zier=stulpe(ROT26)), 'skirm': a_(SAND, zier=stulpe(T)), 'gren': a_(LED26, None, 1.06, stulpe(SCHW, 1.08)), 'keg': a_(KREM, None, 1.04), 'drag': a_(PUR, zier=stulpe(GEL))},
    rumpf={'*': lambda k: tunika(k), 'worker': lambda k: (tunika(k, KREM, T, 1.), schuerze(k, T, .11, .12, .115, .108)), 'worker_1': lambda k: (tunika(k, BLA, GEL, 1.02, LED26, False, None, T), schuerze(k, LED26, .13, .15, .1, .116)), 'scout': lambda k: tunika(k, SMA, GEL, .98, LED26, False, T, T), 'spear': lambda k: kavadion(k), 'spear_1': lambda k: klivanion(k, LED26, tint(LED26, .78), 1.04, T, KREM, LED26, None, T, 3),
           'sword': lambda k: (tunika(k, T, KREM, 1.02, LED26), strap(k, 1, LED26, .026), tasche(k, LED26, -1)), 'sword_1': lambda k: (klivanion(k, EIS, EIS2, 1.06, ROT26, GEL, T, T, None, 4), pter(k, T)), 'archer': lambda k: (kavadion(k, SMA, tint(SMA, .75), 1., LED26, T)), 'archer_1': lambda k: (klivanion(k, EIS2, EIS, 1.02, BLA, GEL, LED26, None, T, 3), strap(k, -1, LED26, .02)), 'xbow': lambda k: (tunika(k, SCHW, T, 1.02, LED26, False, None, T), strap(k, 1, LED26, .03)),
           'healer': lambda k: (tunika(k, WEIS, T, 1.02, T, True), k.box(T, (0, .07, .125), (.055, .34, .012), (-.14, 0, 0), b=0, m='t'), raute26(k, .33, GEL)), 'banner': lambda k: (tunika(k, WEIS, GEL, 1.04, GEL, True, None), k.box(GEL, (0, .07, .128), (.06, .3, .012), (-.14, 0, 0), b=0), kragen(k, GEL, .135, .365, .44, 8, T)), 'rider': lambda k: (kavadion(k, KREM, ROT26, 1.02, ROT26, T)), 'rider_1': lambda k: (klivanion(k, EIS2, LED26, 1.04, T, KREM, LED26, None, ROT26, 3), pter(k, EIS2)),
           'knight': lambda k: (klivanion(k, EIS, GEL, 1.07, T, GEL, PUR, PUR, None, 4), pter(k, GEL)), 'gunner': lambda k: (tunika(k, SCHW, GEL, 1.02, T, False, None, T), schuerze(k, LED26, .13, .13, .11, .112), strap(k, 1, LED26, .03)), 'musk': lambda k: (tunika(k, T, GEL, 1.02, ROT26, False, WEIS), strap(k, 1, LED26, .024), tasche(k, LED26, -1)), 'skirm': lambda k: (tunika(k, SAND, T, 1., LED26, False, None, SMA), strap(k, 1, LED26, .022)), 'gren': lambda k: (tunika(k, LED26, T, 1.06, SCHW), schuerze(k, SCHW, .13, .17, .1, .12), strap(k, 1, T, .026)),
           'drag': lambda k: (klivanion(k, LED26, SCHW, 1.03, T, GEL, GEL, None, T, 3)), 'keg': lambda k: (tunika(k, KREM, BLA, 1.04, LED26, False, None, T), schuerze(k, LED26, .13, .14, .1, .118))},
    kopf={'*': lambda k: spitz(k), 'worker': lambda k: phryg(k, T, KREM), 'worker_1': lambda k: bund(k, KREM, T), 'scout': lambda k: phryg(k, ROT26, GEL), 'spear': lambda k: bund(k, T, KREM), 'spear_1': lambda k: spitz(k, EIS, BRO, LED26, None), 'sword': lambda k: phryg(k, KREM, T), 'sword_1': lambda k: spitz(k, EIS, GEL, EIS2, T, .15), 'archer': lambda k: phryg(k, T, KREM, False), 'archer_1': lambda k: spitz(k, EIS2, BRO, BLA, None, .1), 'xbow': lambda k: kapuze(k, T), 'healer': lambda k: schleier(k, WEIS, T), 'banner': lambda k: stemma(k), 'rider': lambda k: bund(k, ROT26, T),
          'rider_1': lambda k: spitz(k, EIS2, EIS, ROT26, T, .1), 'knight': lambda k: spitz(k, GEL, BRO, EIS2, T, .19), 'gunner': lambda k: bund(k, SCHW, T), 'musk': lambda k: phryg(k, ROT26, WEIS), 'skirm': lambda k: kapuze(k, SMA), 'gren': lambda k: (spitz(k, BRO, LED26, LED26, None), k.box(LED26, (0, .468, .076), (.1, .05, .03), b=0)), 'drag': lambda k: spitz(k, BRO, GEL, PUR, T, .12), 'keg': lambda k: phryg(k, BLA, T)},
    ruecken={'*': lambda k: None, 'worker': lambda k: ruecklast(k, STRAW2, (.15, .15, .06), .24), 'archer': lambda k: kocher26(k, 3), 'archer_1': lambda k: kocher26(k, 4), 'xbow': lambda k: kocher26(k, 2), 'sword_1': lambda k: cape(k, PUR, 'v', .24, .11), 'knight': lambda k: cape(k, PUR, 'v', .27, .13, flare=1.5), 'banner': lambda k: tabl(k), 'skirm': lambda k: ruecklast(k, LED26, (.13, .11, .055), .26), 'drag': lambda k: cape(k, T, 't', .22, .11)},
    schild={'*': lambda k, p, ry: scheibe(k, p, ry, .1), 'spear': lambda k, p, ry: scheibe(k, p, -.35, .135, (T, T, KREM)), 'spear_1': lambda k, p, ry: tropfen(k, (p[0], p[1] - .02, p[2]), -.35, .1, .19), 'sword': lambda k, p, ry: scheibe(k, p, -.35, .12, (KREM, T, T, T)), 'sword_1': lambda k, p, ry: tropfen(k, (p[0], p[1] - .02, p[2]), -.35, .105, .2, KREM, T, T, 1), 'rider': lambda k, p, ry: scheibe(k, p, ry, .105, (T, ROT26)), 'rider_1': lambda k, p, ry: tropfen(k, p, ry, .08, .15, T, GEL, KREM, 1), 'knight': lambda k, p, ry: tropfen(k, p, ry, .085, .16, PUR, GEL, GEL, 2)},
    speer={'*': kontos, 'spear_1': lambda k, H: kontos(k, H, 1.18, 1.2, True), 'rider_1': lambda k, H: kontos(k, H, 1.22, 1.1, True)}, klinge={'*': paramerion, 'sword_1': spathion}, lanze=lambda k, H: kontos(k, H, 1.3, 1.25, True, True),
    bogen=dict(L=.3, wood=0x7a3a26, tip=GEL, rec=True), armbrust=xbow, signal=lambda k, H: horn(k, H), stab=stab26, linke={'healer': phiole, '*': lambda k, H: None}, fahne=labaron, bombe=feuertopf,
    gewehr={'gunner': dict(L=.46, r=.027, lunte=True, stock=HOL26, metal=BRO), 'musk': dict(L=.72, r=.0145, lunte=True, stock=HOL26), 'skirm': dict(L=.82, r=.012, stock=LED26), 'drag': dict(L=.42, r=.022, stock=HOL26, metal=BRO)},
    fass=lambda k: (lat(k, [(.05, 0), (.11, .08), (.115, .14), (.06, .21), (.05, .25), (.065, .27)], [0xb8683a, T, 0xc27a4a, 0xb8683a, GEL], 8, cap=0x2a1c18), funke(k, LUNTE)),
    ross={'*': ross26, 'scout': lambda k: ross26(k, 0xc09a6a), 'rider': lambda k: ross26(k, 0x7a4a2e), 'rider_1': lambda k: ross26(k, 0x3a2a22, 0x1c1512, sock=0xeee4d0), 'knight': lambda k: ross26(k, 0xe8e0d0, 0x8a7a6a, True), 'drag': lambda k: ross26(k, 0x9a6a40, 0x2a1d16, blesse=0xeee4d0)},
    sitz={'*': (KREM, LED26), 'knight': (EIS2, LED26), 'rider_1': (T, LED26), 'rider': (ROT26, LED26), 'drag': (PUR, SCHW)})
def raute26(k, y, c, r=.022, z=.094): k.box(c, (0, y - r, z), (r * 1.4, r * 1.4, .012), (0, 0, PI / 4), b=0)
G26 = globals()
# ====================================================================== eigene Einheit: Kataphrakt
from eigen import Neu
def panzerross(k):
    """Schlachtross ganz im Schuppenkleid: vier Lagen bis über die Knie, Halspanzer, Rossstirn mit Augenlöchern und Federbusch"""
    pferd(k, 0x4a3428, 0x1c1512, None, None, None, None, None, 1.0); n = 12; X = [(math.sin((i + .5) / n * TAU), math.cos((i + .5) / n * TAU)) for i in range(n)]
    R = [(.105, .31, .604), (.158, .36, .5), (.166, .352, .39), (.176, .365, .28), (.182, .372, .185)]; g = lambda j, i, q=1.: (X[i % n][0] * R[j][0] * q, R[j][2], X[i % n][1] * R[j][1] * q + .005)
    for j in range(4):
        c = (EIS, EIS2, EIS, EIS2)[j]; V = [g(j, i, 1.03 if j else 1.) for i in range(n)] + [g(j + 1, i) for i in range(n)]; k.add(V, [(n + i, n + (i + 1) % n, (i + 1) % n, i) for i in range(n)], c, jit=.1)
    lat(k, [(.182, .182), (.18, .222)], T, n, (0, 0, .005), PI / n, cap=False, m='t', s=(1.012, 1, 2.07)); k.add([g(0, i) for i in range(n)], [tuple(range(n))], EIS, jit=.02); k.add([g(4, i, .995) for i in range(n)], [tuple(range(n))[::-1]], SCHW, jit=0)
    k.box(PUR, (0, .59, -.03), (.17, .025, .26), b=0); [k.rod(c, (0, .5 + .052 * i, .2 + .04 * i), (0, .56 + .052 * i, .246 + .04 * i), .118 - .009 * i, 7, .9) for i, c in enumerate((EIS2, EIS, EIS2, EIS))]
    k.rod(GEL, (0, .752, .325), (0, .668, .505), .073, 6, .7); k.box(EIS, (0, .72, .43), (.05, .014, .17), (.5, 0, 0), b=0); [k.ball(SCHW, (q * .062, .738, .385), .017, 0) for q in (1, -1)]; busch(k, (0, .79, .35), .13, .035, T, 5); return SY + .02
def kettenhaube(k):
    """Spitzhelm mit Kettenschleier: nur ein Augenschlitz bleibt frei"""
    k.ball(0x2a2422, (0, .53, .004), (.086, .09, .084), 0, 0, (0, 0, 0)); [k.box(H26, (q * .034, .533, .083), (.03, .016, .012), b=0) for q in (1, -1)]; lat(k, [(.142, .37), (.122, .42), (.102, .47), (.098, .524)], [EIS2, 0x59636b, EIS2], 9, (0, 0, .004), PI / 9, cap=False, jit=.12); glocke(k, [(.105, .552), (.104, .58), (.084, .636), (.045, .68), (0, .715)], [GEL, EIS, EIS, EIS], 8); k.box(GEL, (0, .515, .096), (.016, .085, .02), b=0); busch(k, (0, .7, -.004), .2, .042, T, 6)
def u_f26(k): sparsam(figur(Neu(V26, {'*': 'knight'}, rumpf=lambda k: (klivanion(k, EIS, EIS2, 1.1, EIS2, T, GEL, None, T, 4), pter(k, EIS, 1.1)), kopf=kettenhaube, arm=a_(EIS2, EIS2, 1.1, stulpe(EIS, 1.15)), ruecken=lambda k: cape(k, T, 't', .24, .12, flare=1.4), schild=lambda k, p, ry: rund(k, p, ry, .085, (T, EIS), GEL, GEL, 8, .022, 1.08), lanze=lambda k, H: kontos(k, H, 1.5, 1.5, True), ross=panzerross, sitz=(EIS, EIS2)), 'knight'), G26)(k)
def g26(k): kamm(k, GEL, BRO, PUR, EIS2)
ALL = {n: U(sparsam(figur(V26, r), G26)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f26{'_1' if r.endswith('_1') else ''}"]} | {'u_f26': U(u_f26)} | spaete(V26, g26, EIS, GEL, G26)
