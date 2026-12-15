# Trachten der Völker 16 Inka, 17 Mexica, 19 Mali (siehe tracht.py): alle Rollen, dazu die eigenen Einheiten u_f16 (Krieger mit Sternkeule), u_f17 (Adlerkrieger mit
# Holzschwert mit Obsidiankanten), u_f19 (gepanzerter Reiter mit Lanze) und die Truppen der späten Zeit (Gardist, Repetierschütze, Kürassier, wie spaet.py).
# Frei nach der Geschichte und respektvoll: Inka mit Unku-Tunika (Schachbrett und rotes Joch), Stirnband, Rundhelm, rechteckigem Schild mit Tuch, Sternkeule, Bronzeaxt;
# Mexica mit gesteppter Baumwollrüstung, Federanzügen, Rundschild mit Federrand, Holzschwert mit Obsidiankanten, Adler- und Jaguarhelm; Mali mit weitem Gewand (Boubou),
# Turban, Kettenhemd, Lederschild, langem Speer und gerader Klinge, Reiter mit gesteppten Pferdedecken. Pferde bekommen alle drei Völker in passender Decke.
from tracht import *
from late import repeater, BRASS
import spaet as SP
# ====================================================================== 16 Inka
H16, HA16, NAT16 = 0x9a6a44, 0x1c1512, 0xc4a070
ROT16, GEL16, WEI16, SCH16, BRZ16, WOL16, BAUM16 = 0xb5482f, 0xe6b83a, 0xf2ead6, 0x2a2422, 0xc98a3a, 0x8a5a3a, 0xe9dfc8
def schach(k, y, r, h=.03, rows=2, taper=0., sq=.82, C=(SCH16, WEI16)):
    """Schachbrettband (Tocapu-Saum) um den achteckigen Rock oder die Brust; taper = Verjüngung je Höhe wie der Rock darunter"""
    n = 8
    for j in range(rows):
        y0 = y + j * h; r0, r1 = r * (1 - taper * (y0 - y)), r * (1 - taper * (y0 + h - y))
        for i in range(n):
            a0, a1 = i / n * TAU, (i + 1) / n * TAU; c = C[(i + j) % 2]
            k.add([(math.cos(a0) * r0, y0, math.sin(a0) * r0 * sq), (math.cos(a1) * r0, y0, math.sin(a1) * r0 * sq), (math.cos(a1) * r1, y0 + h, math.sin(a1) * r1 * sq), (math.cos(a0) * r1, y0 + h, math.sin(a0) * r1 * sq)], [(1, 0, 3, 2)], c, mt(c), jit=0)
def unku(k, c=T, joch=ROT16, karo=True, w=1., lang=False, gurt=GEL16):
    """Tunika (Unku) bis zum Knie, Schachbrettsaum, rotes Joch am Hals"""
    torso(k, c, mt(c), c, mt(c), gurt, w, lang); karo and (schach(k, .053, .15 * w * 1.03, .032, 2, 2.0) if lang else schach(k, .116, .128 * w * 1.03, .028, 2, 2.08))
    joch and k.add([(-.075, .405, .072), (.075, .405, .072), (0, .325, .09)], [(0, 2, 1)], joch, mt(joch), jit=0)
def tocapu16(k, y=.28, w=1.):
    """Brustfeld mit kleinen Zeichen"""
    for i, c in enumerate((GEL16, WEI16, ROT16)): k.box(c, (-.04 + i * .04, y, .074 * w + .002), (.03, .03, .006), b=0, m=mt(c))
def kopf16(k, band=WOL16, ohr=False, haar=True):
    head(k, H16, HA16, hairs=haar); lat(k, [(.093, .55), (.093, .572)], band, 8, (0, 0, -.004), cap=False); ohr and [k.cyl(GOLD, (q * .086, .5, .0), .03, .012, 8, 1, (0, 0, PI / 2)) for q in (1, -1)]
def helm16(k, c=WOL16, busch_=T, zier=GOLD):
    """Runder Helm aus Rohr und Wolle mit Federbusch"""
    kopf16(k, WOL16, False, False); glocke(k, [(.098, .552), (.104, .59), (.078, .64), (0, .655)], [c, tint(c, 1.1), c], 8); lat(k, [(.105, .555), (.105, .575)], zier or tint(c, .8), 8, (0, 0, -.004), cap=False)
    busch_ and busch(k, (0, .64, -.01), .12, .05, busch_); zier and k.box(zier, (0, .6, .1), (.05, .05, .01), b=0)
def muetze16(k, c=T): kopf16(k, WOL16); glocke(k, [(.096, .56), (.094, .6), (.07, .66), (.02, .7), (0, .7)], [c, c, ROT16], 8); [k.cone(c, (q * .07, .52, -.01), .025, -.09, 4) for q in (1, -1)]
def mascapaycha(k): kopf16(k, ROT16, True); lat(k, [(.098, .565), (.1, .59)], [ROT16], 8, (0, 0, -.004), cap=False); [k.box(ROT16, (x, .53, .098), (.015, .045, .008), b=0) for x in (-.03, -.01, .01, .03)]; [two(k, [(q * .02, .6, -.02), (q * .05, .72, -.04), (q * .02, .73, -.05)], [(0, 1, 2)], c) for q, c in ((1, WEI16), (-1, SCH16))]
def schild16(k, p, ry, w=.1, h=.12, tuch_=True):
    """Rechteckiger Schild aus Holz und Stoff, unten ein Tuchbehang in Spielerfarbe mit Schachbrettsaum"""
    form(k, p, ry, [(-w, h), (-w, -h), (w, -h), (w, h)], T, WOL16, 1.08, .02, 0x6a4a2c)
    with k.at(p, ry):
        [k.box(c, (0, y, .02), (w * 1.6, .025, .008), b=0, m=mt(c)) for y, c in ((h * .35, GEL16), (-h * .1, WEI16), (-h * .55, GEL16))]
        tuch_ and two(k, [(-w * .95, -h * .95, .01), (w * .95, -h * .95, .01), (w * .9, -h * 1.75, .025), (-w * .9, -h * 1.75, .025)], [(0, 1, 2, 3)], T, 't'); tuch_ and [k.box(SCH16 if i % 2 else WEI16, (-w * .8 + i * w * .32, -h * 1.72, .028), (w * .3, .022, .006), b=0) for i in range(6)]
def speer16(k, H, L=.95, s=1.):
    b, a = schaft(k, H, L, -.22, 0x8a6440, .0125); klinge_(k, b, a, [(-.012, -.02), (.012, -.02), (.03 * s, .06 * s), (0, .18 * s), (-.03 * s, .06 * s)], BRZ16, .012); k.cyl(T, (b[0], b[1] - .05, b[2] - .005), .02, .05, 5, m='t')
def keule16(k, H, s=1.):
    """Keule mit bronzenem Sternkopf"""
    x, y, z = H; t = (x, y + .3 * s, z + .07); k.rod(0x6a4a2c, (x, y - .1, z - .02), t, .014, 5); k.ball(BRZ16, t, .04 * s, 0)
    for a, b in ((0, 0), (PI / 2, 0), (PI, 0), (-PI / 2, 0), (PI / 2, PI / 2), (PI / 2, -PI / 2)): k.cone(tint(BRZ16, 1.1), t, .022 * s, .075 * s, 4, (a, 0, b))
    k.cyl(T, (x, y + .02, z + .004), .02, .05, 5, m='t')
def axt16(k, H): axt(k, H, .32, BRZ16, 0x6a4a2c, .5, 1., False, T)
def muschel(k, H):
    """Muscheltrompete (Pututu)"""
    k.tube(0xf4ece0, [(H[0], H[1] - .01, H[2] + .01), (H[0] + .01, H[1] + .05, H[2] + .07), (H[0] + .02, H[1] + .1, H[2] + .1)], [.02, .045, .03], 6); k.cone(0xe8c4a8, (H[0] + .02, H[1] + .1, H[2] + .1), .03, .06, 5, (-.6, 0, 0))
def fahne16(k, H):
    x, y, z = mast_(k, H, 1.15, c=0x6a4a2c, knauf=GOLD); tuch(k, x, y - .06, z, .44, .42, 'gerade', T, lambda k: sundisc(k, (0, 0, 0), .16, 0, 10, GOLD), GEL16)
def stab16(k, H): x, y, z = stab_(k, H, .62, c=0x6a4a2c); licht(k, (x, y + .05, z)); [k.cyl(c, (x, y - .05 - i * .03, z), .02, .028, 5, m=mt(c)) for i, c in enumerate((ROT16, GEL16, T))]
def chuspa(k, H): k.box(T, (H[0], H[1] - .07, H[2] + .03), (.07, .08, .02), b=0, m='t'); k.box(GEL16, (H[0], H[1] - .09, H[2] + .041), (.07, .015, .005), b=0); k.rod(GEL16, (H[0] - .03, H[1] - .03, H[2] + .03), (H[0] + .03, H[1] - .03, H[2] + .03), .006, 3)
def topf16(k, H): lat(k, [(.035, -.06), (.058, -.02), (.04, .03)], [ROT16, 0xc96a3c], 7, (H[0], H[1], H[2] + .05), cap=0x8a6a4a); k.ball(0xffb04a, (H[0], H[1] + .05, H[2] + .05), .022, 0, m='g')
def ross16(k, c=0x8a5a34, mane=0x2a1d16, lang=False, **kw):
    pferd(k, c, mane, maehne='kurz', **kw); decke(k, LANG if lang else SATTEL, .26 if lang else .32, T, GEL16, None)
    zaum(k, ROT16, GEL16); gurt(k, WOL16, T, 5); return SY
def beine16(k, band=ROT16, schuh=0x8a6440): barfuss(k, H16, schuh, band)
V16 = Volk(16, H16,
    bein={'*': lambda k: beine16(k), 'worker': lambda k: beine16(k, None), 'healer': lambda k: beine16(k, GEL16), 'musk': lambda k: hose(k, SCH16, 0x6a4a2c), 'gunner': lambda k: hose(k, WOL16, 0x6a4a2c), 'keg': lambda k: beine16(k, T), 'gren': lambda k: beine16(k, T)},
    arm={'*': a_(H16, zier=oberarm(GEL16, 1.08, .3, .5)), 'worker': a_(H16), 'worker_1': a_(BAUM16), 'scout': a_(H16), 'spear_1': a_(H16, zier=stulpe(T, 1., .55, .8)), 'sword_1': a_(BAUM16, zier=stulpe(GOLD, 1., .6, .78)), 'archer_1': a_(H16, zier=oberarm(T, 1.1, .3, .6)),
         'healer': a_(BAUM16), 'banner': a_(H16, zier=stulpe(GOLD)), 'knight': a_(BAUM16, zier=stulpe(GOLD)), 'gunner': a_(WOL16), 'musk': a_(SCH16, zier=stulpe(T)), 'skirm': a_(H16, zier=oberarm(T)), 'gren': a_(H16, None, 1.08, oberarm(T, 1.1, .3, .7)), 'keg': a_(H16, None, 1.08), 'drag': a_(WOL16)},
    rumpf={'*': lambda k: unku(k), 'worker': lambda k: unku(k, NAT16, None, False, gurt=ROT16), 'worker_1': lambda k: (unku(k, BAUM16, None, False, gurt=ROT16), schuerze(k, T, .12, .14, .1, .12)), 'scout': lambda k: (unku(k, WOL16, ROT16, False), strap(k, 1, GEL16, .02)),
           'spear_1': lambda k: (unku(k, T, ROT16, True, 1.04), tocapu16(k, .3, 1.04)), 'sword_1': lambda k: (unku(k, BAUM16, ROT16, True, 1.06), k.cyl(T, (0, .27, 0), .103, .1, 8, .98, m='t', sq=.78), tocapu16(k, .3, 1.06)), 'archer': lambda k: unku(k, T, None, False), 'archer_1': lambda k: (unku(k, T, ROT16), strap(k, -1, GEL16, .02)),
           'healer': lambda k: (unku(k, WEI16, T, False, 1., True), kragen(k, T, .14, .345)), 'banner': lambda k: (unku(k, T, ROT16, True, 1., True), tocapu16(k)), 'knight': lambda k: (unku(k, BAUM16, ROT16, True, 1.05), k.cyl(GOLD, (0, .3, .0), .1, .03, 8, 1, sq=.78)),
           'gunner': lambda k: (unku(k, NAT16, T, True), strap(k, 1, LEA2, .03)), 'musk': lambda k: (unku(k, T, ROT16, True, 1., True),), 'skirm': lambda k: (unku(k, T, None, False), strap(k, 1, LEA2, .026)), 'gren': lambda k: (unku(k, T, ROT16, True, 1.06), tasche(k, WOL16, -1)), 'drag': lambda k: unku(k, WOL16, T, True), 'keg': lambda k: unku(k, NAT16, T, False, 1.06)},
    kopf={'*': lambda k: kopf16(k), 'worker': lambda k: kopf16(k, T), 'worker_1': lambda k: muetze16(k, T), 'scout': lambda k: (kopf16(k, T), [two(k, [(q * .03, .57, -.05), (q * .05, .72, -.08), (q * .02, .72, -.09)], [(0, 1, 2)], WEI16) for q in (1,)]), 'spear': lambda k: helm16(k, WOL16, None, None), 'spear_1': lambda k: helm16(k, ROT16, T),
          'sword': lambda k: helm16(k, WOL16, T, None), 'sword_1': lambda k: (helm16(k, GOLD, T, GOLD), [k.cyl(GOLD, (q * .095, .5, .0), .03, .012, 8, 1, (0, 0, PI / 2)) for q in (1, -1)]), 'archer': lambda k: kopf16(k, T), 'archer_1': lambda k: (kopf16(k, T), busch(k, (0, .6, -.06), .12, .04, 0x3f8f5a)),
          'healer': lambda k: muetze16(k, WEI16), 'banner': lambda k: mascapaycha(k), 'knight': lambda k: (helm16(k, GOLD, T, GOLD), [k.cyl(GOLD, (q * .095, .5, .0), .03, .012, 8, 1, (0, 0, PI / 2)) for q in (1, -1)]), 'rider': lambda k: helm16(k, WOL16, None), 'rider_1': lambda k: helm16(k, ROT16, T),
          'gunner': lambda k: muetze16(k, ROT16), 'musk': lambda k: helm16(k, T, WEI16, GOLD), 'skirm': lambda k: muetze16(k, WOL16), 'gren': lambda k: helm16(k, T, ROT16), 'drag': lambda k: muetze16(k, T), 'keg': lambda k: muetze16(k, ROT16)},
    ruecken={'*': lambda k: None, 'worker_1': lambda k: ruecklast(k, T, (.16, .14, .07), .25), 'sword_1': lambda k: cape(k, T, 't', .28, .12), 'archer': lambda k: quiver(k, 4), 'archer_1': lambda k: quiver(k, 5), 'xbow': lambda k: quiver(k), 'knight': lambda k: cape(k, T, 't', .27, .14, flare=1.5),
             'rider_1': lambda k: cape(k, WOL16, 'v', .24, .12, flare=1.5), 'banner': lambda k: cape(k, ROT16, 'v', .26, .12), 'healer': lambda k: cape(k, T, 't', .24, .11), 'gunner': lambda k: cape(k, WOL16, 'v', .22, .11)},
    schild={'*': lambda k, p, ry: schild16(k, p, ry, .085, .1), 'spear_1': lambda k, p, ry: schild16(k, p, -.35, .11, .13), 'sword_1': lambda k, p, ry: schild16(k, p, -.35, .1, .125), 'rider_1': lambda k, p, ry: schild16(k, p, ry, .09, .1, False), 'knight': lambda k, p, ry: schild16(k, p, ry, .1, .11, False)},
    speer={'*': speer16, 'spear_1': lambda k, H: speer16(k, H, 1.12, 1.15), 'rider_1': lambda k, H: speer16(k, H, 1.05, 1.1)}, klinge={'*': keule16, 'sword_1': lambda k, H: axt16(k, H)}, lanze=lambda k, H: speer16(k, H, 1.3, 1.2),
    bogen=dict(L=.32, wood=0x6a4a2c, tip=T), armbrust=xbow, signal=muschel, stab=stab16, linke={'healer': chuspa, '*': lambda k, H: None}, fahne=fahne16, bombe=topf16,
    gewehr={'gunner': dict(L=.56, r=.018, lunte=True, stock=0x6a4a2c), 'musk': dict(L=.64, r=.015, bay=True, stock=0x6a4a2c), 'skirm': dict(L=.8, r=.012, stock=0x6a4a2c), 'drag': dict(L=.46, r=.015, stock=0x6a4a2c)},
    fass=lambda k: (lat(k, [(.05, 0), (.12, .08), (.125, .16), (.07, .24), (.075, .26)], [WOL16, T, WOL16, GEL16], 9, cap=0x2a1c18), schach(k, .1, .138, .028, 1, 0., 1.), funke(k, LUNTE)),
    ross={'scout': lambda k: ross16(k, 0xc9a06a), 'rider': lambda k: ross16(k), 'rider_1': lambda k: ross16(k, 0x4a3426, 0x1c1512, sock=0xeee4d0), 'knight': lambda k: (ross16(k, 0xe8e0d0, 0x8a7a6a, True), brust(k, T, .3, .31, False), rossstirn(k, BRZ16))[0], 'drag': lambda k: ross16(k, 0x8a6a4a)},
    sitz={'*': (H16, 0x8a6440), 'knight': (BAUM16, 0x8a6440), 'rider_1': (WOL16, 0x8a6440)})
# ====================================================================== 17 Mexica
H17, HA17 = 0x9a6440, 0x1c1512
WEI17, ROT17, BLA17, GEL17, GRU17, TUR17, OBS17, HOL17 = 0xf2ead6, 0xb8442f, 0x3d8fb5, 0xe6b83a, 0x3f8f5a, 0x3faa9a, 0x1c1a20, 0x7a5232
AYA17 = 0xd8c8a0
def ichca(k, c=WEI17, w=1.05, rock=None, gurt=ROT17):
    """Gesteppte Baumwollrüstung (Ichcahuipilli) mit Steppnähten"""
    torso(k, c, mt(c), rock or c, mt(rock or c), gurt, w, False); [lat(k, [(.1 * w * .99, y), (.1 * w * .99, y + .006)], tint(WEI17, .86) if c == WEI17 else tint(c, .8), 8, s=(1, 1, .78), cap=False, m=mt(c)) for y in (.25, .29, .33, .37)]
def anzug(k, c=T, w=1.04, flecken=None, federn=None):
    """Kriegeranzug (Tlahuiztli) über den ganzen Körper, auf Wunsch gefleckt oder gefiedert"""
    torso(k, c, mt(c), c, mt(c), WEI17, w, False)
    if flecken: [k.ball(flecken, (math.sin(a) * .1 * w, y, math.cos(a) * .078 * w), (.016, .014, .006), 0, 0, (0, a, 0)) for a, y in [(i * 1.7, .24 + (i % 4) * .045) for i in range(12)]]
    if federn: [two(k, [(math.sin(a) * .103 * w - .02 * math.cos(a), y, math.cos(a) * .08 * w + .02 * math.sin(a)), (math.sin(a) * .103 * w + .02 * math.cos(a), y, math.cos(a) * .08 * w - .02 * math.sin(a)), (math.sin(a) * .108 * w, y - .045, math.cos(a) * .084 * w)], [(0, 1, 2)], federn) for a, y in [(i / 8 * TAU, .3 + (i % 2) * .05) for i in range(8)]]
def lende(k, c=WEI17, saum=ROT17): schuerze(k, c, .08, .15, .08, .1); k.box(saum, (0, .075, .112), (.08, .02, .012), (-.1, 0, 0), b=0, m=mt(saum))
def kopf17(k, knoten=True, band=ROT17, feder=None):
    """Haar mit Knoten auf dem Kopf (Temillotl), Band, auf Wunsch Federn"""
    head(k, H17, HA17); knoten and (k.rod(HA17, (0, .58, -.02), (0, .64, -.01), .03, 5, .8), lat(k, [(.034, .585), (.034, .605)], band, 6, cap=False, m=mt(band)))
    feder and [two(k, [(x, .6, -.02), (x * 1.6 - .015, .72, -.06), (x * 2.2, .8, -.1), (x * 1.6 + .015, .72, -.06)], [(0, 1, 2, 3)], c, mt(c)) for x, c in ((-.03, feder), (0, GRU17), (.03, feder))]
def adlerhelm(k, c=0x6a4a2a, c2=WEI17):
    """Adlerhelm: Adlerkopf über dem Gesicht, der Schnabel ragt als Schirm über die Stirn, Federn an Wangen und Nacken"""
    head(k, H17, HA17, hairs=False); glocke(k, [(.097, .562), (.108, .6), (.1, .648), (.06, .685), (0, .69)], [c, c2, c2, c2], 8)
    k.cone(GEL17, (0, .636, .07), .042, .095, 5, (PI / 2 + .22, 0, 0)); k.cone(GEL17, (0, .622, .15), .016, -.034, 4); [k.ball(SCH16, (q * .056, .655, .076), .013, 0) for q in (1, -1)]; k.box(GEL17, (0, .438, .08), (.07, .012, .03), b=0)
    [two(k, [(q * .1, .6, .035), (q * .1, .6, -.05), (q * .106, .47, -.01)], [(0, 1, 2)], c) for q in (1, -1)]; [two(k, [(q * .09, .62, -.04), (q * .16, .52, -.12), (q * .1, .58, -.08)], [(0, 1, 2)], c) for q in (1, -1)]
def jaguarhelm(k, c=0xd9a24a):
    """Jaguarhelm: Fell mit Flecken und Ohren, Oberkiefer über der Stirn, Unterkiefer unter dem Kinn, das Gesicht frei"""
    head(k, H17, HA17, hairs=False); glocke(k, [(.097, .562), (.108, .6), (.098, .645), (.055, .678), (0, .68)], c, 8); [k.ball(0x3a2a20, (math.sin(a) * .1, y, math.cos(a) * .09), (.016, .014, .008), 0) for a, y in ((1.1, .63), (-1.1, .63), (2.0, .6), (-2.0, .6), (3.1, .64))]
    [k.cone(c, (q * .062, .66, .0), .025, .05, 4) for q in (1, -1)]; k.box(c, (0, .598, .062), (.1, .03, .066), b=0); k.box(0x3a2a20, (0, .624, .096), (.03, .012, .008), b=0); [k.cone(WEI17, (x, .6, .09), .009, -.024, 3) for x in (-.035, .035)]
    k.box(c, (0, .43, .065), (.09, .02, .05), b=0); [k.cone(WEI17, (x, .448, .085), .008, .02, 3) for x in (-.03, .03)]; [two(k, [(q * .1, .6, .03), (q * .1, .6, -.05), (q * .104, .47, -.01)], [(0, 1, 2)], c) for q in (1, -1)]
def spitzmuetze(k, c=T, band=WEI17): head(k, H17, HA17, hairs=False); glocke(k, [(.096, .556), (.09, .6), (.05, .72), (0, .77)], [band, c, c], 8); [k.ball(WEI17, (0, .63 + i * .04, .078 - i * .017), .011, 0) for i in range(3)]
def chimalli(k, p, ry, r=.12, C=(T, WEI17), fransen=True):
    """Rundschild mit Federrand unten"""
    rund(k, p, ry, r, C, GEL17, None, 10, .015, 1.08)
    with k.at(p, ry): fransen and [two(k, [(x - .018, -r * .95, .01), (x + .018, -r * .95, .01), (x, -r * 1.55, .02)], [(0, 1, 2)], (GRU17, TUR17, GEL17)[i % 3]) for i, x in enumerate([(j - 2) * .04 for j in range(5)])]
def speer17(k, H, L=.95, s=1.):
    """Stoßlanze mit breitem Holzblatt und Obsidiankanten"""
    b, a = schaft(k, H, L, -.22, HOL17, .0125); klinge_(k, b, a, [(-.02, -.02), (.02, -.02), (.035 * s, .08 * s), (0, .22 * s), (-.035 * s, .08 * s)], HOL17, .014)
    [k.ball(OBS17, (b[0] + q * .03 * s, b[1] + y * s, b[2] + y * s * .1), .011, 0) for q in (1, -1) for y in (.04, .09, .14)]; k.cyl(T, (b[0], b[1] - .06, b[2] - .006), .02, .05, 5, m='t')
def macua(k, H, L=.42, w=.07):
    """Holzschwert mit Obsidiankanten (Macuahuitl)"""
    with k.at(H, 0, 1, .55), k.at((0, 0, 0), .75):
        k.rod(HOL17, (0, -.06, 0), (0, .06, 0), .014, 4); k.box(HOL17, (0, .05, 0), (.016, L, w), b=0); [k.box(OBS17, (0, .08 + i * L / 6, q * (w / 2 + .008)), (.01, .04, .018), b=0) for q in (1, -1) for i in range(6)]
        k.box(T, (0, .0, 0), (.02, .04, .03), b=0, m='t')
def keule17(k, H, s=1.): x, y, z = H; k.rod(HOL17, (x, y - .1, z - .02), (x, y + .28 * s, z + .07), .015, 5, 1.3); k.ball(0x5a3a22, (x, y + .3 * s, z + .075), .052, 0); [k.ball(OBS17, (x + q * .045, y + .3 * s, z + .075), .015, 0) for q in (1, -1)]; k.cyl(T, (x, y + .04, z + .006), .02, .05, 5, m='t')
def schnecke(k, H): k.tube(0xf4ece0, [(H[0], H[1] - .02, H[2]), (H[0] + .01, H[1] + .05, H[2] + .06), (H[0] + .015, H[1] + .1, H[2] + .08)], [.022, .05, .026], 6); k.ball(0xe8c4a8, (H[0] + .015, H[1] + .1, H[2] + .08), .028, 0)
def fahne17(k, H):
    """Federfahne: Stange mit runder Federscheibe in Spielerfarbe"""
    x, y, z = mast_(k, H, 1.15, c=HOL17, knauf=None); y -= .1
    with k.at((x, y, z + .02)): rund(k, (0, 0, 0), 0, .16, (GRU17, TUR17, GEL17, ROT17), GEL17, None, 12, .01, 1.12); disc(k, T, (0, 0, .015), .09, 10, 't'); disc(k, GEL17, (0, 0, .02), .035, 8)
    [two(k, [(x + q * .02, y + .17, z), (x + q * .04, y + .32, z - .02), (x + q * .0, y + .3, z - .01)], [(0, 1, 2)], c) for q, c in ((1, GRU17), (-1, TUR17))]
def stab17(k, H): x, y, z = stab_(k, H, .62, c=HOL17); licht(k, (x, y + .05, z)); [k.cyl(c, (x, y - .05 - i * .03, z), .02, .028, 5, m=mt(c)) for i, c in enumerate((TUR17, GEL17, T))]
def kraeuter(k, H): [k.rod(c, (H[0], H[1] - .04, H[2] + .03), (H[0] + q * .03, H[1] + .08, H[2] + .06), .012, 3) for q, c in ((1, GRU17), (0, 0x6f9a4a), (-1, GRU17))]; k.cyl(ROT17, (H[0], H[1] - .02, H[2] + .03), .018, .03, 5)
def topf17(k, H): lat(k, [(.035, -.06), (.058, -.02), (.04, .03)], [0x8f4f3e, 0xdcae63], 7, (H[0], H[1], H[2] + .05), cap=0x8a6a4a); k.ball(0xffb04a, (H[0], H[1] + .05, H[2] + .05), .022, 0, m='g')
def ross17(k, c=0x8a5a34, mane=0x2a1d16, lang=False, **kw):
    """Pferd mit gesteppter Baumwolldecke, Saum in Spielerfarbe"""
    pferd(k, c, mane, maehne='kurz', **kw); decke(k, LANG if lang else SATTEL, .26 if lang else .32, WEI17 if lang else T, T if lang else WEI17, GRU17 if lang else None); zaum(k, ROT17, GEL17); return SY
def beine17(k, band=ROT17): barfuss(k, H17, 0x8a6440, band)
V17 = Volk(17, H17,
    bein={'*': lambda k: beine17(k), 'worker': lambda k: beine17(k, None), 'spear_1': lambda k: hose(k, T, 0x8a6440), 'sword_1': lambda k: hose(k, 0xd9a24a, 0x8a6440), 'knight': lambda k: hose(k, WEI17, 0x8a6440), 'musk': lambda k: hose(k, WEI17, 0x6a4a2c), 'gunner': lambda k: beine17(k, T), 'gren': lambda k: hose(k, T, 0x8a6440), 'keg': lambda k: beine17(k, T)},
    arm={'*': a_(H17, zier=oberarm(GEL17, 1.08, .3, .45)), 'worker': a_(H17), 'worker_1': a_(WEI17), 'scout': a_(H17), 'spear': a_(WEI17), 'spear_1': a_(T), 'sword': a_(WEI17, zier=stulpe(T)), 'sword_1': a_(0xd9a24a, zier=stulpe(GEL17, 1., .6, .78)),
         'archer_1': a_(H17, zier=oberarm(T, 1.1, .3, .6)), 'healer': a_(WEI17), 'banner': a_(T), 'knight': a_(WEI17, zier=stulpe(T)), 'rider_1': a_(WEI17, zier=stulpe(T)), 'gunner': a_(WEI17), 'musk': a_(WEI17, zier=stulpe(T)), 'skirm': a_(H17, zier=oberarm(T)), 'gren': a_(T, None, 1.08), 'keg': a_(H17, None, 1.08), 'drag': a_(WEI17)},
    rumpf={'*': lambda k: (torso(k, AYA17, 'v', WEI17, 'v', ROT17), lende(k, WEI17, T), k.ball(AYA17, (.06, .4, .07), .024, 0)), 'worker_1': lambda k: (torso(k, WEI17, 'v', T, 't', ROT17), schuerze(k, T, .12, .14, .1, .12)), 'scout': lambda k: (torso(k, T, 't', WEI17, 'v', ROT17), strap(k, 1, ROT17, .02)),
           'spear': lambda k: ichca(k), 'spear_1': lambda k: anzug(k, T, 1.05), 'sword': lambda k: ichca(k, WEI17, 1.05, T), 'sword_1': lambda k: anzug(k, 0xd9a24a, 1.06, 0x3a2a20), 'archer': lambda k: (torso(k, T, 't', WEI17, 'v', ROT17), lende(k, T, WEI17)), 'archer_1': lambda k: ichca(k, WEI17, 1.0, T, GEL17),
           'healer': lambda k: (torso(k, WEI17, 'v', WEI17, 'v', GEL17, 1., True), kragen(k, T, .14, .345, saum=GEL17)), 'banner': lambda k: anzug(k, T, 1.04, None, GRU17), 'knight': lambda k: (ichca(k, WEI17, 1.07, T), k.cyl(GEL17, (0, .3, 0), .1, .03, 8, 1, sq=.78)), 'rider': lambda k: ichca(k), 'rider_1': lambda k: ichca(k, WEI17, 1.05, T),
           'gunner': lambda k: (ichca(k, WEI17, 1.04, T), strap(k, 1, LEA2, .03)), 'musk': lambda k: ichca(k, T, 1.04, WEI17, GEL17), 'skirm': lambda k: (torso(k, WEI17, 'v', T, 't', ROT17), strap(k, 1, LEA2, .026)), 'gren': lambda k: (anzug(k, T, 1.07), tasche(k, WEI17, -1)), 'drag': lambda k: ichca(k, WEI17, 1.04, T), 'keg': lambda k: (torso(k, WEI17, 'v', T, 't', ROT17, 1.06), lende(k))},
    kopf={'*': lambda k: kopf17(k), 'worker': lambda k: kopf17(k, False), 'worker_1': lambda k: kopf17(k, True, T), 'scout': lambda k: kopf17(k, True, T, WEI17), 'spear': lambda k: kopf17(k, True, ROT17), 'spear_1': lambda k: spitzmuetze(k, T, WEI17), 'sword': lambda k: kopf17(k, True, T, GRU17),
          'sword_1': lambda k: jaguarhelm(k), 'archer_1': lambda k: kopf17(k, True, T, GEL17), 'healer': lambda k: (kopf17(k, False), lat(k, [(.094, .56), (.094, .585)], WEI17, 8, (0, 0, -.004), cap=False)), 'banner': lambda k: kopf17(k, True, T, GRU17), 'knight': lambda k: adlerhelm(k), 'rider_1': lambda k: spitzmuetze(k, T),
          'gunner': lambda k: spitzmuetze(k, ROT17), 'musk': lambda k: spitzmuetze(k, T, GEL17), 'skirm': lambda k: kopf17(k, True, T), 'gren': lambda k: spitzmuetze(k, T, ROT17), 'drag': lambda k: kopf17(k, True, T, WEI17), 'keg': lambda k: kopf17(k, True, T)},
    ruecken={'*': lambda k: None, 'worker_1': lambda k: ruecklast(k, 0xc9a45c, (.16, .16, .07), .25), 'sword_1': lambda k: None, 'archer': lambda k: quiver(k, 4), 'archer_1': lambda k: quiver(k, 5), 'xbow': lambda k: quiver(k), 'knight': lambda k: cape(k, T, 't', .27, .14, flare=1.5), 'rider_1': lambda k: cape(k, T, 't', .24, .12, flare=1.5),
             'healer': lambda k: cape(k, WEI17, 'v', .26, .12), 'banner': lambda k: None, 'gunner': lambda k: cape(k, T, 't', .22, .11), 'spear_1': lambda k: fan(k, (0, .52, -.12), .03, .2, 5, .9, [(GRU17, 'v'), (T, 't')], -.05, .032)},
    schild={'*': lambda k, p, ry: chimalli(k, p, ry, .1), 'spear_1': lambda k, p, ry: chimalli(k, p, -.35, .145, (T, WEI17, T, GEL17)), 'sword_1': lambda k, p, ry: chimalli(k, p, -.35, .14, (0xd9a24a, 0x3a2a20)), 'rider_1': lambda k, p, ry: chimalli(k, p, ry, .1, (T, WEI17), False), 'knight': lambda k, p, ry: chimalli(k, p, ry, .115, (T, GEL17), False)},
    speer={'*': speer17, 'spear_1': lambda k, H: speer17(k, H, 1.12, 1.15), 'rider_1': lambda k, H: speer17(k, H, 1.05, 1.1)}, klinge={'*': keule17, 'sword_1': macua}, lanze=lambda k, H: speer17(k, H, 1.3, 1.2),
    bogen=dict(L=.32, wood=HOL17, tip=T), armbrust=xbow, signal=schnecke, stab=stab17, linke={'healer': kraeuter, '*': lambda k, H: None}, fahne=fahne17, bombe=topf17,
    gewehr={'gunner': dict(L=.56, r=.018, lunte=True, stock=HOL17), 'musk': dict(L=.64, r=.015, bay=True, stock=HOL17), 'skirm': dict(L=.8, r=.012, stock=HOL17), 'drag': dict(L=.46, r=.015, stock=HOL17)},
    fass=lambda k: (lat(k, [(.05, 0), (.12, .08), (.125, .16), (.07, .24), (.075, .26)], [0x8f4f3e, T, 0x8f4f3e, GEL17], 9, cap=0x2a1c18), funke(k, LUNTE)),
    ross={'scout': lambda k: ross17(k, 0xc9a06a), 'rider': lambda k: ross17(k), 'rider_1': lambda k: ross17(k, 0x4a3426, 0x1c1512, sock=0xeee4d0), 'knight': lambda k: (ross17(k, 0xe8e0d0, 0x8a7a6a, True), brust(k, WEI17, .3, .31, False), rossstirn(k, WEI17))[0], 'drag': lambda k: ross17(k, 0x8a6a4a)},
    sitz={'*': (H17, 0x8a6440), 'knight': (WEI17, 0x8a6440), 'rider_1': (WEI17, 0x8a6440), 'rider': (WEI17, 0x8a6440)})
# ====================================================================== 19 Mali
H19, HA19 = 0x4a2e20, 0x1a1210
WEI19, IND19, OCK19, ROT19, GEL19, LED19, KET19, KET19B = 0xf2ead6, 0x2b3350, 0xc98a4a, 0xa8452e, 0xe6b83a, 0x8a5a34, 0x8a8c90, 0x6a6c72
def boubou(k, c=T, rock=None, w=1., gurt=None, stick=GEL19, lang=True):
    """Weites Gewand (Boubou) mit besticktem Brustfeld"""
    torso(k, c, mt(c), rock or c, mt(rock or c), gurt or (GEL19 if c == T else tint(c, .8)), w, lang); stick and k.box(stick, (0, .3, .075 * w + .003), (.06, .09, .006), b=0, m=mt(stick)); stick and k.box(stick, (0, .33, .076 * w + .004), (.03, .03, .006), (0, 0, PI / 4), b=0)
def kette(k, w=1.05, c=KET19): ringe(k, c, KET19B, 3, w); lat(k, [(.112 * w, .2), (.13 * w, .13)], c, 8, s=(1, 1, .8), cap=False)
def kopf19(k, bart_=False): head(k, H19, HA19, 0x1a1210 if bart_ else None)
def turban(k, c=WEI19, schwanz=True, h=.635, kegel=None):
    """Turban aus Wickeln, Ende hängt in den Nacken; kegel = Helmspitze darin. Unterkante über den Augen, damit das Gesicht frei bleibt"""
    kopf19(k); lat(k, [(.096, .553), (.105, .568), (.108, .592), (.098, h - .02), (.062, h), (0, h + .005)], [c, tint(c, .92), c, tint(c, .92), c], 8, (0, 0, -.006), PI / 8)
    lat(k, [(.109, .574), (.109, .588)], tint(c, .85), 8, (0, 0, -.006), cap=False); schwanz and nackentuch(k, c, .565, .12, .095, .11, .03, 4, 2.2)
    kegel and k.cone(kegel, (0, h - .01, -.006), .05, .09, 6)
def kappe19(k, c=WEI19, rand=GEL19): kopf19(k); glocke(k, [(.095, .56), (.094, .6), (.07, .625), (0, .63)], c, 8); lat(k, [(.097, .56), (.097, .575)], rand, 8, (0, 0, -.004), cap=False, m=mt(rand))
def helm19(k, c=KET19, tuch_=T): kopf19(k); glocke(k, [(.1, .545), (.1, .58), (.07, .64), (.02, .7), (0, .71)], c, 8); lat(k, [(.11, .55), (.112, .585)], tuch_, 8, (0, 0, -.006), cap=False, m=mt(tuch_)); nackentuch(k, KET19B, .55, .12, .1, .13, .04, 5, 1.2)
def schild19(k, p, ry, r=.12, C=(T, 0xc9a06a)): rund(k, p, ry, r, C, LED19, 0x8a6a44, 10, .02, 1.1)
def speer19(k, H, L=1.0, s=1.):
    b, a = schaft(k, H, L, -.24, 0x6a4a2c, .0125); klinge_(k, b, a, [(-.012, -.02), (.012, -.02), (.028 * s, .08 * s), (0, .22 * s), (-.028 * s, .08 * s)], 0xd8dde2, .012); k.cyl(T, (b[0], b[1] - .05, b[2] - .005), .02, .06, 5, m='t')
def takouba(k, H): swordw(k, H, .44, .034, 0xdde2e8, GEL19, .55)
def lanze19(k, H): spearw(k, H, 1.35, -.3, 0xd8dde2, .013, 0x6a4a2c, 1.1, True)
def fahne19(k, H): x, y, z = mast_(k, H, 1.16, c=0x6a4a2c, knauf=GEL19); tuch(k, x, y - .06, z, .44, .44, 'zungen', T, lambda k: [zeichen(k, [(-.12, y_), (.12, y_), (.12, y_ + .03), (-.12, y_ + .03)], WEI19) for y_ in (-.1, 0, .1)], GEL19)
def stab19(k, H): x, y, z = stab_(k, H, .62, c=0x6a4a2c); licht(k, (x, y + .05, z)); [k.cyl(c, (x, y - .05 - i * .03, z), .02, .028, 5, m=mt(c)) for i, c in enumerate((LED19, GEL19, T))]
def kalebasse19(k, H): lat(k, [(.02, -.08), (.052, -.035), (.026, .015), (.018, .05)], [0xd9a24a, 0xd9a24a, ROT19], 6, (H[0], H[1], H[2] + .045))
def topf19(k, H): lat(k, [(.035, -.06), (.058, -.02), (.04, .03)], [0x8a4a2a, 0xd9b48a], 7, (H[0], H[1], H[2] + .05), cap=0x8a6a4a); k.ball(0xffb04a, (H[0], H[1] + .05, H[2] + .05), .022, 0, m='g')
def ross19(k, c=0x8a5a34, mane=0x2a1d16, lang=False, **kw):
    """Pferd mit gesteppter Decke (lang: bis über die Flanken, mit Zacken), Zaumzeug mit Quasten"""
    pferd(k, c, mane, maehne='kurz', **kw); decke(k, LANG if lang else SATTEL, .22 if lang else .32, T, WEI19, GEL19 if lang else None); zaum(k, ROT19, GEL19); gurt(k, LED19, T, 5); return SY
V19 = Volk(19, H19,
    bein={'*': lambda k: hose(k, WEI19, LED19), 'worker': lambda k: hose(k, OCK19, LED19), 'spear_1': lambda k: hose(k, IND19, LED19), 'sword_1': lambda k: hose(k, IND19, LED19), 'healer': lambda k: hose(k, WEI19, LED19), 'musk': lambda k: hose(k, IND19, 0x3a2a20), 'gunner': lambda k: hose(k, OCK19, LED19), 'gren': lambda k: hose(k, IND19, LED19, 1.04), 'keg': lambda k: hose(k, OCK19, LED19)},
    arm={'*': a_(T), 'worker': a_(OCK19), 'worker_1': a_(WEI19), 'scout': a_(IND19), 'spear': a_(T), 'spear_1': a_(KET19, zier=stulpe(T)), 'sword': a_(T, zier=stulpe(GEL19)), 'sword_1': a_(KET19, zier=stulpe(GEL19)), 'archer': a_(WEI19), 'archer_1': a_(T, zier=stulpe(LED19)),
         'healer': a_(WEI19), 'banner': a_(T, zier=stulpe(GEL19)), 'knight': a_(KET19, KET19B, zier=stulpe(GEL19)), 'rider': a_(IND19), 'rider_1': a_(T, zier=stulpe(GEL19)), 'gunner': a_(OCK19), 'musk': a_(T, zier=stulpe(WEI19)), 'skirm': a_(IND19), 'gren': a_(T, None, 1.08), 'keg': a_(OCK19, None, 1.08), 'drag': a_(IND19)},
    rumpf={'*': lambda k: boubou(k, T, WEI19, 1., LED19, GEL19, False), 'worker': lambda k: boubou(k, OCK19, OCK19, 1., LED19, None, False), 'worker_1': lambda k: (boubou(k, WEI19, T, 1., ROT19, None, False), schuerze(k, LED19, .12, .14, .1, .12)), 'scout': lambda k: (boubou(k, IND19, IND19, 1., LED19, WEI19, False), strap(k, 1, LED19, .02)),
           'spear': lambda k: boubou(k, T, WEI19, 1.02, LED19, GEL19, False), 'spear_1': lambda k: (boubou(k, T, IND19, 1.04, LED19, None, False), kette(k, 1.05)), 'sword': lambda k: (boubou(k, T, WEI19, 1.04, LED19, None, False), torso(k, LED19, 'v', T, 't', LED19, 1.05)), 'sword_1': lambda k: (boubou(k, T, IND19, 1.05, GEL19, None, False), kette(k, 1.07)),
           'archer': lambda k: boubou(k, WEI19, T, 1., LED19, None, False), 'archer_1': lambda k: (boubou(k, T, WEI19, 1., LED19, GEL19, False), strap(k, -1, LED19, .02)), 'healer': lambda k: boubou(k, WEI19, WEI19, 1.04, GEL19, T, True), 'banner': lambda k: boubou(k, T, T, 1.04, GEL19, GEL19, True),
           'knight': lambda k: (boubou(k, T, T, 1.05, GEL19, None, False), kette(k, 1.07)), 'rider': lambda k: boubou(k, IND19, IND19, 1., LED19, WEI19, False), 'rider_1': lambda k: (boubou(k, T, WEI19, 1.03, LED19, GEL19, False), kette(k, 1.04, LED19)),
           'gunner': lambda k: (boubou(k, OCK19, T, 1.04, LED19, None, False), strap(k, 1, LED19, .03)), 'musk': lambda k: boubou(k, T, IND19, 1.03, GEL19, WEI19, False), 'skirm': lambda k: (boubou(k, IND19, T, 1., LED19, None, False), strap(k, 1, LED19, .026)), 'gren': lambda k: (boubou(k, T, IND19, 1.07, LED19, None, False), tasche(k, LED19, -1)), 'drag': lambda k: boubou(k, IND19, T, 1.02, LED19, None, False), 'keg': lambda k: boubou(k, OCK19, T, 1.06, LED19, None, False)},
    kopf={'*': lambda k: turban(k, WEI19), 'worker': lambda k: kappe19(k, OCK19, T), 'worker_1': lambda k: kappe19(k, T, WEI19), 'scout': lambda k: turban(k, IND19), 'spear': lambda k: turban(k, WEI19, False), 'spear_1': lambda k: helm19(k, KET19, T), 'sword': lambda k: turban(k, T), 'sword_1': lambda k: turban(k, IND19, True, .64, KET19),
          'archer': lambda k: kappe19(k, WEI19, T), 'archer_1': lambda k: turban(k, T, False), 'healer': lambda k: turban(k, WEI19, True, .64), 'banner': lambda k: turban(k, T, True, .66, GEL19), 'knight': lambda k: turban(k, WEI19, True, .64, KET19), 'rider': lambda k: turban(k, IND19), 'rider_1': lambda k: helm19(k, KET19, WEI19),
          'gunner': lambda k: kappe19(k, ROT19, GEL19), 'musk': lambda k: turban(k, T, True, .66), 'skirm': lambda k: turban(k, IND19, False), 'gren': lambda k: turban(k, T, True, .64, KET19), 'drag': lambda k: turban(k, WEI19), 'keg': lambda k: kappe19(k, OCK19, T)},
    ruecken={'*': lambda k: None, 'worker_1': lambda k: ruecklast(k, LED19, (.16, .16, .07), .25), 'scout': lambda k: cape(k, WEI19, 'v', .26, .12, flare=1.5), 'sword_1': lambda k: cape(k, T, 't', .3, .13), 'archer': lambda k: quiver(k, 4), 'archer_1': lambda k: quiver(k, 5), 'xbow': lambda k: quiver(k),
             'knight': lambda k: cape(k, WEI19, 'v', .27, .14, flare=1.5), 'rider_1': lambda k: cape(k, T, 't', .24, .12, flare=1.5), 'banner': lambda k: cape(k, IND19, 'v', .26, .12), 'healer': lambda k: cape(k, T, 't', .26, .12), 'gunner': lambda k: cape(k, IND19, 'v', .22, .11)},
    schild={'*': lambda k, p, ry: schild19(k, p, ry, .1), 'spear_1': lambda k, p, ry: schild19(k, p, -.35, .145, (T, 0xc9a06a, T, WEI19)), 'sword_1': lambda k, p, ry: schild19(k, p, -.35, .14, (T, WEI19)), 'rider_1': lambda k, p, ry: schild19(k, p, ry, .1), 'knight': lambda k, p, ry: schild19(k, p, ry, .115, (T, WEI19))},
    speer={'*': speer19, 'spear_1': lambda k, H: speer19(k, H, 1.15, 1.15), 'rider': lambda k, H: speer19(k, H, 1.05, 1.05), 'rider_1': lambda k, H: speer19(k, H, 1.15, 1.1)}, klinge=takouba, lanze=lanze19,
    bogen=dict(L=.33, wood=0x6a4a2c, tip=T), armbrust=xbow, signal=horn, stab=stab19, linke={'healer': kalebasse19, '*': lambda k, H: None}, fahne=fahne19, bombe=topf19,
    gewehr={'gunner': dict(L=.58, r=.018, lunte=True, stock=0x6a4a2c), 'musk': dict(L=.66, r=.015, bay=True, stock=0x6a4a2c), 'skirm': dict(L=.82, r=.012, stock=0x6a4a2c), 'drag': dict(L=.46, r=.015, stock=0x6a4a2c)},
    fass=lambda k: (lat(k, [(.05, 0), (.12, .08), (.125, .16), (.07, .24), (.075, .26)], [LED19, T, LED19, GEL19], 9, cap=0x2a1c18), funke(k, LUNTE)),
    ross={'scout': lambda k: ross19(k, 0xc9a06a), 'rider': lambda k: ross19(k, 0xe8e0d0, 0x8a7a6a), 'rider_1': lambda k: ross19(k, 0x3a2a22, 0x1c1512, sock=0xeee4d0), 'knight': lambda k: (ross19(k, 0x8a5a34, 0x1c1512, True), brust(k, T, .3, .31, False), rossstirn(k, KET19, None))[0], 'drag': lambda k: ross19(k, 0x8a6a4a)},
    sitz={'*': (WEI19, LED19), 'knight': (IND19, LED19), 'rider_1': (IND19, LED19), 'rider': (IND19, LED19)})
# ====================================================================== eigene Einheiten
def _neu(v, **kw): return Volk(v.nr, v.haut, **{**{a: b for a, b in v.__dict__.items() if a not in ('nr', 'haut')}, **kw})
VU16 = _neu(V16, rumpf={'*': lambda k: (unku(k, BAUM16, ROT16, True, 1.07), k.cyl(T, (0, .27, 0), .104, .1, 8, .98, m='t', sq=.78), tocapu16(k, .3, 1.07), schach(k, .3, .098 * 1.07 * 1.03, .026, 1, .3, .76))},
            kopf={'*': lambda k: (helm16(k, ROT16, T, GOLD), [k.cyl(GOLD, (q * .095, .5, .0), .03, .012, 8, 1, (0, 0, PI / 2)) for q in (1, -1)], busch(k, (0, .66, -.02), .16, .06, T))},
            arm={'*': a_(BAUM16, zier=stulpe(T, 1.05, .55, .8))}, ruecken={'*': lambda k: cape(k, T, 't', .28, .13)}, schild={'*': lambda k, p, ry: schild16(k, p, -.35, .11, .13)}, klinge={'*': lambda k, H: keule16(k, H, 1.25)})
VU17 = _neu(V17, rumpf={'*': lambda k: anzug(k, 0x6a4a2a, 1.06, None, WEI17)}, kopf={'*': lambda k: adlerhelm(k)}, bein={'*': lambda k: hose(k, 0x6a4a2a, GEL17)}, arm={'*': a_(0x6a4a2a, zier=stulpe(WEI17, 1.05, .55, .8))},
            ruecken={'*': lambda k: fan(k, (0, .5, -.12), .03, .22, 7, .95, [(WEI17, 'v'), (0x6a4a2a, 'v'), (T, 't')], -.05, .034)}, schild={'*': lambda k, p, ry: chimalli(k, p, -.35, .145, (T, WEI17, 0x6a4a2a, WEI17))}, klinge={'*': lambda k, H: macua(k, H, .46, .075)})
VU19 = _neu(V19, rumpf={'*': lambda k: (boubou(k, T, IND19, 1.06, GEL19, None, False), kette(k, 1.08), k.cyl(GEL19, (0, .3, 0), .108, .025, 8, 1, sq=.78))}, kopf={'*': lambda k: (turban(k, WEI19, True, .66, KET19), lat(k, [(.111, .6), (.109, .614)], GEL19, 8, (0, 0, -.006), cap=False))},
            arm={'*': a_(KET19, KET19B, zier=stulpe(GEL19))}, ruecken={'*': lambda k: cape(k, IND19, 'v', .28, .14, flare=1.55)}, schild={'*': lambda k, p, ry: schild19(k, p, ry, .12, (T, WEI19, T, GEL19))}, lanze=lambda k, H: spearw(k, H, 1.45, -.32, 0xd8dde2, .014, 0x6a4a2c, 1.2, True),
            ross={'*': lambda k: (pferd(k, 0x3a2a22, 0x1c1512, maehne='kurz', sock=0xeee4d0), decke(k, LANG, .2, WEI19, T, T), [k.box(0xd2c4a6, (q * .171, .24, z), (.008, .2, .014), b=0) for q in (1, -1) for z in (-.2, -.1, 0., .1)], brust(k, WEI19, .26, .31, True), rossstirn(k, KET19, None), zaum(k, ROT19, GEL19), gurt(k, T, GEL19, 5))[0] or SY}, sitz={'*': (IND19, LED19)})
ALL = alle(V16, V17, V19) | {'u_f16': U(figur(VU16, 'sword')), 'u_f17': U(figur(VU17, 'sword')), 'u_f19': U(figur(VU19, 'knight'))}
# ====================================================================== späte Zeit: Gardist, Repetierschütze, Kürassier (wie spaet.py)
def g16(k): helm16(k, GOLD, None, GOLD); SP.hoch(k, [(.098, .6), (.1, .7), (.08, .8), (0, .82)], [T, ROT16, T], 8); busch(k, (0, .8, -.01), .16, .06, T); [k.cyl(GOLD, (q * .095, .5, .0), .03, .012, 8, 1, (0, 0, PI / 2)) for q in (1, -1)]
def g17(k): adlerhelm(k); SP.feder3(k, (GRU17, T, TUR17), .22, .64, -.04, 5)
def g19(k): turban(k, T, True, .72, None); lat(k, [(.11, .6), (.106, .62)], WEI19, 8, (0, 0, -.006), cap=False); k.box(GEL19, (0, .585, .104), (.036, .036, .008), b=0)
GARDE = {16: g16, 17: g17, 19: g19}; BLANK = {16: BRZ16, 17: 0xe9dfc4, 19: KET19}; RIEMEN = {16: GEL16, 17: WEI17, 19: GEL19}
class Spaet2(SP.Spaet):
    """Wie spaet.Spaet, aber mit eigenen Tabellen für die Völker 16, 17, 19"""
    def __call__(s, feld, r, k, *a):
        u, v, c = s.u, s.v, RIEMEN[s.nr]
        if u == 'guard':
            if feld == 'kopf': return GARDE[s.nr](k)
            if feld == 'ruecken': k.box(LEA2, (0, .24, -.125), (.15, .14, .07), b=0); return k.rod(T, (-.1, .41, -.125), (.1, .41, -.125), .038, 6, m='t')
            if feld == 'gewehr': return dict(v('gewehr', 'musk', k) or {}, bay=True)
        if u == 'rep':
            if feld == 'gewehr': return {}
            if feld == 'ruecken': return k.rod(mix(c, LEA, .5), (-.105, .42, -.12), (.105, .42, -.12), .042, 6), [k.cyl(LEA2, (q * .07, .42, -.12), .046, .016, 6, 1, (0, 0, PI / 2)) for q in (1, -1)]
        if u == 'cuir':
            if feld == 'lanze': return SP.pallasch(k, *a)
            if feld in ('schild', 'ruecken'): return None
        q = v(feld, SP.BASIS[u][1].get(feld, SP.BASIS[u][0]), k, *a)
        if feld == 'rumpf':
            if u == 'guard': [strap(k, e, c, .034, f=1.08, o=.004 + .002 * e) for e in (1, -1)]; k.ball(GOLD, (0, .318, .1), .02, 0); schulter(k, GOLD, (.058, .028, .062), 1.06)
            if u == 'rep': strap(k, -1, LEA, .048, f=1.05, o=.004); [k.box(BRASS, (x, y, .094), (.018, .034, .016), (0, 0, -.75), b=0) for x, y in ((.062, .378), (.036, .346), (.01, .314), (-.016, .282), (-.042, .25))]; tasche(k, LEA2, 1, .15)
            if u == 'cuir': SP.panzer(k, BLANK[s.nr])
        if feld == 'kopf' and u == 'cuir': SP.schweif(k)
        return q
ALL |= {f'u_{u}_f{v.nr}': U(figur(Spaet2(v, u), SP.BASIS[u][0])) for v in (V16, V17, V19) for u in SP.BASIS}
# ====================================================================== schlanke Figuren (Bauteile in schlank.py)
# Figuren über der Grenze: Bannerträger und Ritter der Inka, Ritter der Mexica (Obsidiankanten als Achtflache), Kundschafter, Heiler und Ritter von Mali
from schlank import rohr, stange, schlauch, kiste, perle, head_s, schlank
def kopf16_s(k, band=WOL16, ohr=False, haar=True):
    """Wie kopf16, die Ohrpflöcke ohne Deckel am Kopf"""
    head_s(k, H16, HA16, hairs=haar); lat(k, [(.093, .55), (.093, .572)], band, 8, (0, 0, -.004), cap=False); ohr and [rohr(k, GOLD, (q * .086, .5, .0), .03, .012, 8, 1, (0, 0, PI / 2), unten=q > 0, oben=q < 0) for q in (1, -1)]
def mascapaycha_s(k):
    """Wie mascapaycha, die Fransen ohne Rück- und Unterseite"""
    kopf16(k, ROT16, True); lat(k, [(.098, .565), (.1, .59)], [ROT16], 8, (0, 0, -.004), cap=False); [kiste(k, ROT16, (x, .53, .098), (.015, .045, .008), ohne=(0, 3)) for x in (-.03, -.01, .01, .03)]
    [two(k, [(q * .02, .6, -.02), (q * .05, .72, -.04), (q * .02, .73, -.05)], [(0, 1, 2)], c) for q, c in ((1, WEI16), (-1, SCH16))]
def tocapu16_s(k, y=.28, w=1.):
    for i, c in enumerate((GEL16, WEI16, ROT16)): kiste(k, c, (-.04 + i * .04, y, .074 * w + .002), (.03, .03, .006), m=mt(c), ohne=(0, 3))
def sonne_s(k, p, r):
    """Sonnenscheibe wie common.sundisc, aber für beide Seiten eines Banners zugleich: eine durchgehende Scheibe, die Strahlen einmal und so tief wie beide Lagen"""
    x, y, z = p; rohr(k, GOLD, (x, y, z - .06), r * .62, .12, 12, 1, (PI / 2, 0, 0), unten=True, oben=True)
    for e in (1, -1): rohr(k, 0xf6dd8a, (x, y, z + e * .05), r * .4, .03, 8, .9, (e * PI / 2, 0, 0), oben=True); perle(k, 0xfff0b8, (x, y, z + e * .075), r * .16, 'g')
    for i in range(10): a = i / 10 * TAU; rohr(k, GOLD, (x + math.sin(a) * r * .6, y + math.cos(a) * r * .6, z), r * .12, r * (.46 if i % 2 == 0 else .3), 4, 1e-5, (0, 0, -a), sq=2.55)
def fahne16_s(k, H):
    """Wie fahne16: Mast ohne Deckel, Sonne vorn und hinten als eine Scheibe"""
    x, y, z = H[0], H[1] - .25 + 1.31, H[2]; stange(k, 0x6a4a2c, (x, H[1] - .25, z), (x, y, z), .018, 5); rohr(k, GOLD, (x, y, z), .035, .1, 4, 1e-5)
    tuch(k, x, y - .06, z, .44, .42, 'gerade', T, None, GEL16); sonne_s(k, (x, y - .27, z + .055), .16)
def speer17_s(k, H, L=.95, s=1.):
    """Wie speer17, die Obsidiankanten als kleine Achtflache"""
    b, a = schaft(k, H, L, -.22, HOL17, .0125); klinge_(k, b, a, [(-.02, -.02), (.02, -.02), (.035 * s, .08 * s), (0, .22 * s), (-.035 * s, .08 * s)], HOL17, .014)
    [perle(k, OBS17, (b[0] + q * .03 * s, b[1] + y * s, b[2] + y * s * .1), .013) for q in (1, -1) for y in (.04, .09, .14)]; k.cyl(T, (b[0], b[1] - .06, b[2] - .006), .02, .05, 5, m='t')
EIGEN = {'kopf16': kopf16_s, 'mascapaycha': mascapaycha_s, 'tocapu16': tocapu16_s, 'speer17': speer17_s}
def duenn(v, r, **feld): return schlank(v, r, globals(), EIGEN, **feld)
DUENN = {'u_banner_f16': duenn(V16, 'banner', fahne=fahne16_s), 'u_knight_f16': duenn(V16, 'knight'), 'u_knight_f17': duenn(V17, 'knight'), 'u_scout_f19': duenn(V19, 'scout'), 'u_healer_f19': duenn(V19, 'healer'), 'u_knight_f19': duenn(V19, 'knight')}
ALL |= {n: U(f) for n, f in DUENN.items()}
