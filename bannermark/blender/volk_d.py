# Trachten der Völker 14 Nordleute, 15 Steppenreiter, 18 Ägypter (siehe tracht.py), dazu ihre eigenen Einheiten u_f15 (berittener Bogenschütze) und u_f18 (Streitwagen)
# und die späten Truppen (Gardist, Repetierschütze, Kürassier) in ihrer Tracht. Das Langschiff u_f14 steht in nord.py, der Jurtenwagen in steppe.py.
from tracht import *
from late import repeater, BRASS
import spaet as SP, volk_b as B
LEIN = 0xf2ead6; FELL, FELL2 = 0x8a7058, 0x5a4636
def tgurt(k, c, w=1.):
    if c == T: k.cyl(T, (0, HIP + .035, 0), .102 * w, .034, 8, m='t', sq=.8)      # Gürtel in Spielerfarbe (torso malt den Gürtel immer fest)
# ====================================================================== 14 Nordleute: Wolle und Fell, Kettenhemd, Nasenhelm, bemalte Rundschilde, Rabenbanner, Fjordponys
H14 = 0xf0c8a4; HA14 = (0xd8b060, 0xb5602e, 0x7a4a26); WO, WO2, HO14 = 0xc9b48a, 0x7a6a58, 0x7a5232
def kopf14(k, i=0, bart_=True, haare=True): c = HA14[i % 3]; head(k, H14, c, c if bart_ else None, hairs=haare); bart_ and bart(k, c, .06, .05)
def nasal(k, c=IRN, band=T, i=0, kamm_=None):
    """Spangenhelm mit Nasenschutz, Band in Spielerfarbe"""
    kopf14(k, i, True, False); glocke(k, [(.104, .53), (.102, .6), (.062, .67), (.012, .705), (0, .71)], [c, c, tint(c, 1.1), c], 8); k.box(c, (0, .5, .1), (.022, .095, .016), b=0); lat(k, [(.106, .535), (.106, .56)], band, 8, (0, 0, -.004), cap=False)
    [k.box(GOLD if band == T else band, (math.sin(a) * .07, .63, math.cos(a) * .07 - .004), (.016, .1, .012), (0, a, 0), b=0) for a in (0, PI / 2, PI, -PI / 2)]; kamm_ and busch(k, (0, .69, -.01), .13, .045, kamm_)
def kappe14(k, c=T, i=0): kopf14(k, i, i % 2 == 0, False); glocke(k, [(.1, .54), (.098, .59), (.06, .64), (0, .66)], [mix(c, 0xffffff, .15) if c != T else T, c, c], 8, jit=.06); lat(k, [(.101, .54), (.101, .56)], FELL, 8, (0, 0, -.004), cap=False)
def kapuze14(k, c=WO, i=1): kopf14(k, i); nackentuch(k, c, .6, .2, .11, .15, .04, 6, .75); glocke(k, [(.105, .56), (.09, .62), (.0, .65)], c, 8)
def kittel14(k, c=T, rock=WO, w=1., guertel=LEA2, robe=False, fell=None):
    torso(k, c, mt(c), rock, mt(rock), belt=guertel, w=w, robe=robe, trim=None if robe else GOLD if c != T else WO2); tgurt(k, guertel, w); k.box(GOLD, (0, HIP + .036, .084 * w), (.03, .03, .012), b=0); fell and schulter(k, fell, (.066, .05, .075), w)
def kette14(k, w=1.04, rock=T, gold=False): torso(k, chest=IRN, belt=LEA2, w=w, skirt=rock, sm=mt(rock), trim=GOLD if gold else None); k.cyl(IRN, (0, .1, 0), .132 * w, .05, 8, 1., sq=.82); schal(k, FELL if not gold else T, .118)
def wickel14(k): hose(k, WO2, LEA2, 1., 0xd8ccb0)
def rund14(k, p, ry, r=.13, a=(T, LEIN), buckel=IRN): rund(k, p, ry, r, a, LEA2, buckel, 8, .022)
RABE = [(-.13, -.02), (-.04, .0), (.02, .06), (.07, .09), (.12, .07), (.08, .04), (.06, -.02), (.1, -.12), (.02, -.05), (-.05, -.12), (-.04, -.05)]
def rabe(k): zeichen(k, RABE, 0x2a2420)
def rabenfahne(k, H): x, y, z = mast_(k, H, 1.15, c=HO14, knauf=GOLD); k.rod(HO14, (x, y - .08, z), (x + .3, y - .1, z), .014, 4); tuch(k, x + .15, y - .09, z, .3, .42, 'zungen', T, rabe, LEIN)
def seherstab(k, H): x, y, z = stab_(k, H, .7, c=HO14); [k.rod(IRN, (x, y - .1, z), (x + math.sin(a) * .045, y + .01, z + math.cos(a) * .045), .007, 3) for a in (0, 1.6, 3.2, 4.8)]; licht(k, (x, y + .03, z))
def axt14(k, H, L=.42, d=False): axt(k, (H[0], H[1] - .02, H[2] + .02), L, 0xd3d8de, HO14, .45, 1., d, T)
def speer14(k, H, L=.95, s=1.15): spearw(k, H, L, -.22, big=s, c=HO14); x, y, z = H[0], H[1] - .22 + L - .14, H[2] + (L - .36) * .1; [k.cone(STL, (x + q * .03, y, z), .012, .04, 3, (0, 0, q * PI / 2)) for q in (1, -1)]
def pony14(k, c=0xcaa46c, mane=0x3a2a20, saum=GOLD, dk=SATTEL, low=.34, **kw): pferd(k, c, mane, maehne='kurz', dick=1.06, **kw); two(k, [(0, .56, .14), (0, .66, .2), (0, .82, .32), (0, .8, .36), (0, .7, .3)], [(0, 1, 2, 3, 4)], LEIN); decke(k, dk, low, T, saum); zaum(k, LEA2, GOLD); return SY
def topf14(k, H): x, y, z = H[0] + .01, H[1] - .04, H[2] + .035; lat(k, [(.02, -.05), (.06, -.02), (.058, .03), (.025, .05), (.03, .065)], [0x8a5a3a, 0x8a5a3a, T, 0x8a5a3a], 7, (x, y, z)); k.ball(0xffb04a, (x, y + .085, z), .024, 0, m='g')
V14 = Volk(14, H14,
    bein={'*': lambda k: wickel14(k), 'sword_1': lambda k: legs(k, WO2, LEA2, None), 'knight': lambda k: legs(k, IRN, LEA2), 'healer': lambda k: legs(k, LEIN, LEA2), 'gren': lambda k: hose(k, 0x5a4a3a, LEA2, 1.05, 0xd8ccb0), 'keg': lambda k: hose(k, 0x5a4a3a, LEA2, 1.05, 0xd8ccb0)},
    arm={'*': a_(T), 'worker': a_(WO), 'worker_1': a_(WO, zier=stulpe(LEA)), 'spear_1': a_(IRN, LEA2), 'sword': a_(T, zier=stulpe(LEA)), 'sword_1': a_(IRN, LEA2, 1.05, stulpe(GOLD)), 'archer': a_(WO), 'archer_1': a_(T, zier=stulpe(LEA2)), 'rider_1': a_(IRN, LEA2), 'knight': a_(IRN, LEA2, zier=stulpe(GOLD)), 'healer': a_(LEIN), 'skirm': a_(FELL2, None, 1.08, haut=H14), 'gren': a_(H14, None, 1.1, stulpe(LEA, 1.1)), 'keg': a_(H14, None, 1.12, oberarm(T, 1.1, .4, .75)), 'banner': a_(IRN, zier=stulpe(GOLD))},
    rumpf={'*': lambda k: kittel14(k), 'worker': lambda k: (kittel14(k, WO, WO2, guertel=T), schuerze(k, LEA, .13, .17)), 'worker_1': lambda k: (kittel14(k, T, WO), tasche(k, LEA, 1), schuerze(k, LEA, .13, .17)), 'scout': lambda k: kittel14(k, T, WO2, fell=FELL), 'spear': lambda k: kittel14(k, T, WO, fell=FELL), 'spear_1': lambda k: kette14(k), 'sword': lambda k: (kittel14(k, T, WO2), strap(k, 1, LEA2, .03)), 'sword_1': lambda k: (kette14(k, 1.06, T, True), schulter(k, FELL2, (.07, .05, .078), 1.06)),
        'archer': lambda k: kittel14(k, WO, T), 'archer_1': lambda k: (kittel14(k, T, WO2, fell=FELL), strap(k, 1, LEA2, .03)), 'xbow': lambda k: kittel14(k, T, WO2), 'rider': lambda k: kittel14(k, T, WO2), 'rider_1': lambda k: kette14(k), 'knight': lambda k: (kette14(k, 1.06, T, True), schulter(k, GOLD, (.06, .035, .066), 1.06)), 'healer': lambda k: (kittel14(k, LEIN, LEIN, guertel=T, robe=True), k.box(T, (0, .06, .118), (.07, .32, .014), (-.14, 0, 0), b=0, m='t'), [k.ball(c, (q * .05, .395, .085), .02, 0) for q, c in ((1, 0x2fa3a0), (-1, GOLD))]),
        'banner': lambda k: kette14(k, 1.04, T, True), 'gunner': lambda k: (kittel14(k, T, WO2), strap(k, 1, LEA2, .034), tasche(k, LEA, -1)), 'musk': lambda k: (kette14(k), strap(k, -1, LEA2, .03)), 'skirm': lambda k: (kittel14(k, FELL2, FELL, guertel=T, fell=FELL2), strap(k, 1, LEA, .03)), 'gren': lambda k: (kittel14(k, T, WO2, 1.08, fell=FELL), tasche(k, LEA2, -1)), 'drag': lambda k: (kette14(k), strap(k, 1, LEA2, .03)), 'keg': lambda k: (kittel14(k, WO, WO2, 1.08), schuerze(k, LEA, .14, .2))},
    kopf={'*': lambda k: nasal(k), 'worker': lambda k: kopf14(k, 0), 'worker_1': lambda k: kappe14(k, T, 2), 'scout': lambda k: kapuze14(k, T, 0), 'spear': lambda k: kappe14(k, LEA, 1), 'spear_1': lambda k: nasal(k, IRN, T, 2), 'sword': lambda k: kappe14(k, T, 0), 'sword_1': lambda k: nasal(k, STL, GOLD, 1, T), 'archer': lambda k: kopf14(k, 1), 'archer_1': lambda k: kapuze14(k, T, 2), 'xbow': lambda k: kappe14(k, WO2, 0), 'rider': lambda k: nasal(k, IRN, T, 1), 'rider_1': lambda k: nasal(k, STL, T, 0, LEIN),
        'knight': lambda k: (nasal(k, STL, GOLD, 2), [k.box(GOLD, (q * .075, .6, .02), (.02, .05, .1), b=0) for q in (1, -1)], [k.cone(LEIN, (q * .1, .64, 0), .025, .16, 4, (0, 0, -q * .6)) for q in (1, -1)]), 'healer': lambda k: (kopf14(k, 2, False), k.cyl(0x2fa3a0, (0, .56, -.004), .097, .022, 8, 1.04), [zopf(k, HA14[2], (q * .07, .5, -.02), .14, .02) for q in (1, -1)]), 'banner': lambda k: nasal(k, STL, GOLD, 0, T), 'gunner': lambda k: kappe14(k, T, 1), 'musk': lambda k: nasal(k, IRN, T, 2), 'skirm': lambda k: B.fellhaube(k, FELL2, gesicht=H14), 'gren': lambda k: (kopf14(k, 1), k.cyl(T, (0, .56, -.004), .097, .024, 8, 1.04)), 'drag': lambda k: nasal(k, IRN, T, 1, T), 'keg': lambda k: kappe14(k, LEA, 0)},
    ruecken={'*': lambda k: None, 'scout': lambda k: cape(k, WO2, 'v', .26, .12, flare=1.5), 'spear_1': lambda k: cape(k, T, 't', .28, .12), 'sword_1': lambda k: cape(k, FELL, 'v', .3, .14), 'archer': lambda k: quiver(k, 3), 'archer_1': lambda k: quiver(k, 5), 'xbow': lambda k: quiver(k), 'rider': lambda k: cape(k, WO2, 'v', .25, .12, flare=1.5), 'rider_1': lambda k: cape(k, T, 't', .26, .12, flare=1.5), 'knight': lambda k: cape(k, T, 't', .28, .14, flare=1.6), 'banner': lambda k: cape(k, FELL, 'v', .28, .13), 'gunner': lambda k: cape(k, WO2, 'v', .22, .11), 'drag': lambda k: cape(k, T, 't', .24, .11, flare=1.5), 'worker_1': lambda k: ruecklast(k, 0x8a6a48)},
    schild={'*': lambda k, p, ry: rund14(k, p, ry, .12), 'spear_1': lambda k, p, ry: rund14(k, (p[0] - .01, p[1], p[2]), -.36, .17), 'sword': lambda k, p, ry: rund14(k, p, -.4, .13, (T, 0x2a2420)), 'sword_1': lambda k, p, ry: rund14(k, p, -.38, .16, (T, GOLD), GOLD), 'rider_1': lambda k, p, ry: rund14(k, p, ry, .13), 'knight': lambda k, p, ry: rund14(k, p, ry, .14, (T, LEIN), GOLD)},
    speer={'*': lambda k, H: speer14(k, H), 'spear_1': lambda k, H: speer14(k, H, 1.1, 1.35), 'rider': lambda k, H: speer14(k, H, .88, 1.05), 'rider_1': lambda k, H: speer14(k, H, 1., 1.2)}, klinge={'*': lambda k, H: swordw(k, H, .34, .046, g=GOLD), 'sword_1': lambda k, H: axt14(k, H, .5, False)}, lanze=lambda k, H: speer14(k, H, 1.15, 1.5),
    bogen=dict(L=.32, wood=HO14, tip=None), armbrust=xbow, signal=horn, stab=seherstab, linke={'healer': lambda k, H: [k.rod(0x6a9a4a, (H[0] + a, H[1] - .02, H[2] + .03), (H[0] + a * 2.5, H[1] + .1, H[2] + .06), .008, 3) for a in (-.02, 0, .02)], '*': lambda k, H: None}, fahne=rabenfahne, bombe=topf14,
    gewehr={'gunner': dict(L=.52, r=.022, lunte=True, stock=HO14), 'musk': dict(L=.62, r=.016, bay=True, stock=HO14), 'skirm': dict(L=.78, r=.012, stock=HO14), 'drag': dict(L=.44, r=.016, stock=HO14)},
    fass=lambda k: (lat(k, [(.1, 0), (.125, .06), (.13, .14), (.12, .22), (.1, .25)], [0x7a5232, 0x6a4a2e, 0x7a5232, 0x6a4a2e], 9, cap=0x3a2a1c), [k.cyl(IRN, (0, y, 0), .132, .02, 9) for y in (.05, .19)], k.cyl(T, (0, .12, 0), .135, .03, 9, m='t'), funke(k, LUNTE)),
    ross={'scout': lambda k: pony14(k, 0xd8b884, saum=WO2), 'rider': lambda k: pony14(k), 'rider_1': lambda k: pony14(k, 0x8a5a38, 0x2a1d16, LEIN, [(-.24, .11), (.15, .12)], .3), 'knight': lambda k: (pferd(k, 0x4a3a30, 0x1c1512, maehne='kurz', sock=0xeee4d0), decke(k, [(-.3, .09), (-.2, .13), (.16, .13)], .24, T, GOLD, 0x2a2420), brust(k, IRN, .32, beide=False), zaum(k, LEA2, GOLD))[0], 'drag': lambda k: pony14(k, 0xb58a5a, saum=IRN)},
    sitz={'*': (WO2, LEA2), 'knight': (IRN, LEA2)})
# ====================================================================== 15 Steppenreiter: Filz und Seide, Lamellenpanzer, Helme mit Spitze und Busch, Pelzmützen, Kompositbögen, Steppenponys
H15 = 0xd9a27a; HA15 = 0x1c1512; DEEL2, FILZ, SEIDE = 0x3a4a6a, 0xe8dfcc, 0xc0392b
def kopf15(k, bart_=False): head(k, H15, HA15, HA15 if bart_ else None, hairs=False); bart_ and k.box(HA15, (0, .49, .086), (.08, .012, .012), b=0); [zopf(k, HA15, (q * .075, .5, -.05), .14, .018) for q in (1, -1)]
def pelzhut(k, c=T, fell=FELL, bart_=False, spitz=.66):
    """Hut mit Pelzkrempe und hohem Kopf in Spielerfarbe"""
    kopf15(k, bart_); lat(k, [(.12, .53), (.122, .575), (.105, .59)], fell, 8, (0, 0, -.004), cap=False, jit=.08); glocke(k, [(.098, .58), (.085, .63), (.04, spitz), (0, spitz + .01)], [c, c, c], 8); k.ball(GOLD, (0, spitz + .02, -.004), .02, 0); [two(k, [(q * .11, .54, .0), (q * .12, .44, .0), (q * .1, .42, -.05), (q * .1, .53, -.06)], [(0, 1, 2, 3)], fell) for q in (1, -1)]
def helm15(k, c=IRN, busch_=T, nacken_=LEA2, bart_=True):
    """Spitzhelm mit Rossschweif-Busch und Nackenschutz aus Lamellen"""
    kopf15(k, bart_); glocke(k, [(.104, .54), (.1, .6), (.065, .66), (.02, .72), (0, .74)], [GOLD, c, c, c], 8); k.rod(GOLD, (0, .72, -.004), (0, .8, -.004), .012, 4); busch_ and k.tube(busch_, [(0, .8, -.004), (0, .84, -.04), (0, .74, -.12), (0, .58, -.14)], [.012, .03, .028, .01], 5, mt(busch_)); nackentuch(k, nacken_, .56, .13, .1, .13, .03, 6, .95); k.box(GOLD, (0, .555, .1), (.08, .02, .015), b=0)
def deel(k, c=T, w=1., guertel=GOLD, robe=True, saum=FILZ):
    """Wickelmantel: schräge Kante vorn, breiter Gürtel, Saum"""
    torso(k, c, mt(c), c, mt(c), belt=guertel, w=w, robe=robe); tgurt(k, guertel, w); fq(k, [(-.02 * w, .41, .09 * w), (.04 * w, .41, .088 * w), (.075 * w, .22, .085 * w), (.05 * w, .22, .088 * w)], (0, 0, 1), saum, mt(saum), jit=0); robe and lat(k, [(.151 * w, .055), (.148 * w, .082)], saum, 8, ph=PI / 8, s=(1, 1, .82), cap=False)
def lamellen15(k, c=0x6a4a3a, w=1.05, rock=T): torso(k, chest=c, belt=GOLD, w=w, skirt=rock, sm=mt(rock), robe=True, pads=c); ringe(k, c, tint(c, 1.2), 3, w); lappen(k, c, 6, w, .12, .01, .2); schal(k, FELL, .12)
def stiefel15(k, hose_=DEEL2, c=0x2a2420): bootlegs(k, hose_, c, T)
def korb15(k, p, ry, r=.12): rund(k, p, ry, r, (0xc8a060, 0xb08848), SEIDE, GOLD, 10, .03)
def speer15(k, H, L=1.0, s=1.1, haken=False): spearw(k, H, L, -.22, big=s, c=0x6a4628); x, y, z = H[0], H[1] - .22 + L - .16, H[2] + (L - .38) * .1; k.cyl(FELL2, (x, y, z), .03, .05, 5); haken and k.tube(STL, [(x, y + .04, z), (x + .07, y + .02, z), (x + .08, y + .07, z)], .008, 3)
def saebel15(k, H): swordw(k, H, .36, .04, g=GOLD, curve=True)
def tug15(k, H):
    """Rossschweif-Standarte mit Dreizack und kleinem Banner"""
    x, y, z = mast_(k, H, 1.2, c=0x6a4628, knauf=None); k.rod(GOLD, (x, y, z), (x, y + .14, z), .012, 4); [k.tube(GOLD, [(x, y + .05, z), (x + q * .06, y + .07, z), (x + q * .06, y + .14, z)], .008, 3) for q in (1, -1)]; k.cyl(GOLD, (x, y - .02, z), .05, .04, 7)
    [k.tube(c, [(x + math.sin(a) * .03, y - .02, z + math.cos(a) * .03), (x + math.sin(a) * .07, y - .16, z + math.cos(a) * .07), (x + math.sin(a) * .06, y - .3, z + math.cos(a) * .06)], [.016, .022, .008], 3) for i, a in enumerate([i / 7 * TAU for i in range(7)]) for c in [(T if i % 2 else 0x2a2420)]]
    wehend(k, (x, y - .34, z), .34, .2, T, .3, streif=SEIDE)
def schamane(k, H): x, y, z = stab_(k, H, .7, c=0x6a4628); [k.tube(c, [(x, y - .05 - i * .03, z), (x + .04 + i * .02, y - .12 - i * .03, z + .02), (x + .03 + i * .02, y - .22 - i * .02, z + .03)], .008, 3) for i, c in enumerate((T, FILZ, 0x2f9fae, SEIDE))]; licht(k, (x, y + .04, z))
def trommel(k, H): k.cyl(0xe8d8b0, (H[0], H[1] - .02, H[2] + .04), .09, .035, 9, 1, (PI / 2, 0, 0)); k.cyl(0x6a4628, (H[0], H[1] - .02, H[2] + .03), .095, .012, 9, 1, (PI / 2, 0, 0))
def pony15(k, c=0xa8784a, mane=0x2a1d16, saum=GOLD, dk=SATTEL, low=.34, **kw): pferd(k, c, mane, maehne='kurz', dick=1.08, **kw); decke(k, dk, low, T, saum); gurt(k, SEIDE, GOLD, 3); zaum(k, SEIDE, GOLD); return SY
def topf15(k, H): x, y, z = H[0] + .01, H[1] - .045, H[2] + .035; k.ball(0x4a4a4a, (x, y, z), .06, 0); k.cyl(T, (x, y - .005, z), .062, .02, 7, m='t'); k.ball(0xffb04a, (x, y + .07, z), .024, 0, m='g')
V15 = Volk(15, H15,
    bein={'*': lambda k: stiefel15(k), 'worker': lambda k: stiefel15(k, 0x6a5a48, 0x4a3a2a), 'healer': lambda k: stiefel15(k, FILZ, 0x4a3a2a), 'sword_1': lambda k: stiefel15(k, 0x2a2420, 0x1c1512), 'banner': lambda k: stiefel15(k, 0x2a2420, 0x1c1512)},
    arm={'*': a_(T), 'worker': a_(DEEL2), 'worker_1': a_(T, zier=stulpe(FILZ)), 'spear_1': a_(0x6a4a3a, LEA2, 1.04, stulpe(GOLD)), 'sword_1': a_(0x6a4a3a, LEA2, 1.05, stulpe(GOLD)), 'archer': a_(DEEL2, zier=stulpe(T)), 'archer_1': a_(T, zier=stulpe(LEA2)), 'rider_1': a_(0x6a4a3a, LEA2), 'knight': a_(IRN, LEA2, zier=stulpe(GOLD)), 'healer': a_(FILZ, zier=stulpe(T)), 'skirm': a_(FELL), 'gren': a_(T, None, 1.1, stulpe(FELL, 1.1)), 'keg': a_(DEEL2, None, 1.1, stulpe(FELL, 1.1)), 'banner': a_(0x6a4a3a, zier=stulpe(GOLD))},
    rumpf={'*': lambda k: deel(k), 'worker': lambda k: (deel(k, DEEL2, 1., T), tasche(k, LEA, 1)), 'worker_1': lambda k: (deel(k, T, 1., GOLD), schuerze(k, LEA, .12, .16)), 'scout': lambda k: (deel(k, T, 1., LEA2, False), strap(k, 1, LEA2, .03)), 'spear_1': lambda k: lamellen15(k), 'sword_1': lambda k: lamellen15(k, IRN, 1.06), 'archer': lambda k: deel(k, DEEL2, 1., T), 'archer_1': lambda k: (deel(k, T, 1.02), strap(k, 1, LEA2, .03)), 'rider_1': lambda k: lamellen15(k, 0x6a4a3a, 1.04, T), 'knight': lambda k: lamellen15(k, IRN, 1.06, T),
        'healer': lambda k: (deel(k, FILZ, 1., T, True, T), [k.tube(c, [(q * .07, .38, .07), (q * .09, .2, .1), (q * .1, .05, .13)], .008, 3) for q, c in ((1, 0x2f9fae), (-1, SEIDE))], k.ball(GOLD, (0, .33, .1), .025, 0)), 'banner': lambda k: lamellen15(k, 0x6a4a3a, 1.04), 'gunner': lambda k: (deel(k), strap(k, 1, LEA2, .034), tasche(k, LEA, -1)), 'musk': lambda k: (deel(k, T, 1.02, GOLD), strap(k, -1, LEA2, .03)), 'skirm': lambda k: (deel(k, FELL, 1., T, True, FELL2), strap(k, 1, LEA, .03)), 'gren': lambda k: (deel(k, T, 1.08, LEA2), tasche(k, LEA2, -1)), 'drag': lambda k: (deel(k, T, 1., GOLD, False), strap(k, 1, LEA2, .03)), 'keg': lambda k: (deel(k, DEEL2, 1.08, T), schuerze(k, LEA, .14, .2))},
    kopf={'*': lambda k: pelzhut(k), 'worker': lambda k: pelzhut(k, DEEL2, FELL, False, .63), 'worker_1': lambda k: pelzhut(k, T, FELL2, True), 'scout': lambda k: (pelzhut(k, T, FELL), feather(k, (0, .66, -.02), .12, FILZ, 0x2a2420, .016, (-.4, 0, 0))), 'spear_1': lambda k: helm15(k, IRN, T), 'sword_1': lambda k: helm15(k, STL, T, IRN), 'archer': lambda k: pelzhut(k, DEEL2, FELL2), 'archer_1': lambda k: pelzhut(k, T, FELL2, True, .7), 'rider_1': lambda k: helm15(k, IRN, LEIN), 'knight': lambda k: helm15(k, STL, T, IRN), 'healer': lambda k: (kopf15(k), crown(k, .56, (FILZ, 0x2f9fae, SEIDE), 9, .1, .09, FELL2, 'v', .1)),
        'banner': lambda k: helm15(k, STL, T), 'gunner': lambda k: pelzhut(k, SEIDE, FELL2), 'musk': lambda k: helm15(k, IRN, None), 'skirm': lambda k: pelzhut(k, FELL2, FELL, False, .62), 'gren': lambda k: (kopf15(k, True), k.cyl(T, (0, .56, -.004), .097, .024, 8, 1.04)), 'drag': lambda k: helm15(k, IRN, T), 'keg': lambda k: pelzhut(k, DEEL2, FELL2)},
    ruecken={'*': lambda k: None, 'scout': lambda k: quiver(k, 3), 'spear_1': lambda k: cape(k, SEIDE, 'v', .26, .12), 'sword_1': lambda k: cape(k, T, 't', .3, .13), 'archer': lambda k: quiver(k, 4), 'archer_1': lambda k: quiver(k, 6), 'xbow': lambda k: quiver(k), 'rider': lambda k: quiver(k, 4), 'rider_1': lambda k: (quiver(k, 5), cape(k, SEIDE, 'v', .24, .12, flare=1.5)), 'knight': lambda k: cape(k, T, 't', .28, .14, flare=1.6), 'banner': lambda k: cape(k, SEIDE, 'v', .28, .13), 'drag': lambda k: cape(k, T, 't', .24, .11, flare=1.5), 'worker_1': lambda k: ruecklast(k, FILZ)},
    schild={'*': lambda k, p, ry: korb15(k, p, ry, .1), 'spear_1': lambda k, p, ry: korb15(k, p, -.36, .14), 'sword_1': lambda k, p, ry: rund(k, p, -.38, .14, (T, SEIDE), GOLD, GOLD, 10, .03), 'rider_1': lambda k, p, ry: korb15(k, p, ry, .11), 'knight': lambda k, p, ry: rund(k, p, ry, .12, (T,), GOLD, GOLD, 10, .03)},
    speer={'*': lambda k, H: speer15(k, H), 'spear_1': lambda k, H: speer15(k, H, 1.1, 1.3, True), 'rider': lambda k, H: speer15(k, H, .9, 1.05, True), 'rider_1': lambda k, H: speer15(k, H, 1.0, 1.2, True)}, klinge=saebel15, lanze=lambda k, H: speer15(k, H, 1.15, 1.4, True),
    bogen=dict(L=.3, wood=0x6a4024, rec=True, tip=GOLD), armbrust=xbow, signal=horn, stab=schamane, linke={'healer': trommel, '*': lambda k, H: None}, fahne=tug15, bombe=topf15,
    gewehr={'gunner': dict(L=.5, r=.022, lunte=True, stock=0x6a4628), 'musk': dict(L=.62, r=.016, bay=True, stock=0x6a4628), 'skirm': dict(L=.76, r=.012, stock=0x6a4628), 'drag': dict(L=.42, r=.016, stock=0x6a4628)},
    fass=lambda k: (lat(k, [(.06, 0), (.13, .07), (.13, .17), (.07, .24), (.05, .27)], [0x8a6a48, T, 0x8a6a48, 0x8a6a48], 9, cap=0x3a2a1c), [k.cyl(SEIDE, (0, y, 0), .134, .02, 9) for y in (.06, .17)], funke(k, LUNTE)),
    ross={'scout': lambda k: pony15(k, 0xc9a06a, saum=FILZ), 'rider': lambda k: pony15(k), 'rider_1': lambda k: pony15(k, 0x6b4630, 0x1c1512, FILZ, [(-.24, .11), (.15, .12)], .3, sock=0xeee4d0), 'knight': lambda k: (pferd(k, 0x8a8a8a, 0x2a2420, maehne='kurz', dick=1.08), decke(k, [(-.3, .09), (-.2, .13), (.16, .13)], .24, T, GOLD, SEIDE), brust(k, 0x6a4a3a, .32), rossstirn(k, IRN), zaum(k, SEIDE, GOLD))[0], 'drag': lambda k: pony15(k, 0xe8e0d0, 0xb5a98f, SEIDE)},
    sitz={'*': (DEEL2, 0x2a2420), 'knight': (IRN, 0x2a2420)})
# ====================================================================== 18 Ägypter: weißes Leinen, breite Halskragen, Kopftuch und Perücke, Schuppenpanzer, Sichelschwert, Schilde mit rundem Oberteil, Federfächer
H18 = 0xb57a4c; HA18, LAP, KAR18 = 0x1a1410, 0x2a64b0, 0xb8412e
def peruecke(k, c=HA18, band=None):
    head(k, H18, c, hairs=False); k.ball(c, (0, .545, -.015), (.096, .07, .09), 0, 0, (0, 0, 0)); k.ball(c, (0, .49, -.04), (.112, .085, .075), 0, 0, (0, 0, 0)); [k.box(c, (q * .085, .44, .005), (.04, .1, .07), b=0) for q in (1, -1)]; band and lat(k, [(.1, .56), (.1, .582)], band, 8, (0, 0, -.006), cap=False)
def nemes(k, c=T, c2=GOLD, kobra=True):
    """Gestreiftes Kopftuch mit Seitenlaschen und Zopf"""
    head(k, H18, hairs=False); glocke(k, [(.104, .505), (.106, .56), (.098, .6), (.06, .645), (0, .655)], [c, c2, c, c], 8)
    for q in (1, -1): two(k, [(q * .09, .55, .03), (q * .13, .48, .04), (q * .12, .35, .06), (q * .07, .35, .07), (q * .075, .48, .06)], [(0, 1, 2, 3, 4)], c, mt(c)); [k.box(c2, (q * .1, y, .062), (.05, .012, .01), b=0) for y in (.37, .41, .45)]
    k.rod(c, (0, .52, -.09), (0, .38, -.12), .03, 5, .6); kobra and (k.cyl(GOLD, (0, .57, .1), .012, .05, 4), k.ball(GOLD, (0, .62, .1), .016, 0))
def krone18(k, c=0x2a4aa0):
    """Blauer Kriegshelm mit Goldscheiben und Kobra"""
    head(k, H18, hairs=False); glocke(k, [(.104, .52), (.11, .6), (.11, .66), (.08, .73), (0, .75)], [GOLD, c, c, c], 8); [k.ball(GOLD, (math.sin(a) * .108, .63, math.cos(a) * .108 - .004), .01, 0) for a in [i / 8 * TAU for i in range(8)]]; k.cyl(GOLD, (0, .56, .105), .012, .06, 4); k.ball(GOLD, (0, .63, .11), .018, 0)
def kragen18(k, w=1., C=(LAP, GOLD, KAR18)): [lat(k, [(.13 * w - i * .018, .37 + i * .018), (.13 * w - (i + 1) * .018, .37 + (i + 1) * .018)], c, 8, ph=PI / 8, s=(1, 1, .86), cap=False) for i, c in enumerate(C)]
def schurz18(k, c=LEIN, w=1., brust=None, guertel=T, lang=False):
    """Leinenschurz, nackter Oberkörper oder Schuppenpanzer"""
    torso(k, brust or H18, 'v' if brust != T else 't', c, mt(c), belt=guertel, w=w, robe=lang, chest=None); tgurt(k, guertel, w); k.box(c, (0, .06, .12), (.06, .14, .012), (-.12, 0, 0), b=0) if not lang else None; kragen18(k, w)
def schuppe18(k, c=BRONZE, w=1.04, rock=LEIN): torso(k, T, 't', rock, mt(rock), belt=T, w=w, chest=c, pads=None); ringe(k, c, tint(c, 1.15), 3, w); kragen18(k, w, (GOLD, LAP))
def schild18(k, p, ry, r=.14, c=T, spots=True):
    """Schild mit rundem Oberteil, Fell mit Flecken"""
    O = [(-.6, -1.), (.6, -1.)] + [(math.cos(a) * .6, .25 + math.sin(a) * .7) for a in (0, .5, 1.05, 1.57, 2.09, 2.64, PI)]; O = [(x * r, y * r) for x, y in O]; form(k, p, ry, O[::1], c, 0x6a4628, 1.08, .025)
    if spots:
        with k.at(p, ry): [fq(k, [(x * r + a * .022, y * r + b * .02, .03) for a, b in ((-1, 0), (0, -1), (1, 0), (0, 1))], (0, 0, 1), c2, jit=0) for x, y, c2 in ((-.3, .4, 0x2a2220), (.28, -.15, 0x2a2220), (-.15, -.6, 0xf2ead6), (.25, .55, 0xf2ead6), (0, .05, 0x2a2220))]
def khopesch18(k, H, s=1.):
    with k.at((H[0], H[1] - .01, H[2] + .02), 0, s, .55): k.rod(0x3a2a1c, (0, -.04, 0), (0, .12, 0), .015, 4); k.tube(BRONZE, [(0, .12, 0), (0, .28, 0), (0, .36, .06), (0, .34, .15), (0, .27, .17)], [.016, .014, .016, .014, .006], 4)
def speer18(k, H, L=.95, s=1.15): spearw(k, H, L, -.22, tip=BRONZE, big=s, c=0x8a6038)
def faecher18(k, H): x, y, z = mast_(k, H, 1.1, c=0x8a6038, knauf=None); fan(k, (x, y - .02, z), .02, .3, 7, 1.1, [(T, 't'), (LEIN, 'v')], -.1, .035); k.cyl(GOLD, (x, y + .12, z + .02), .07, .02, 10, 1, (PI / 2, 0, 0)); [k.box(GOLD, (x, y - .1 - i * .05, z), (.06, .02, .02), b=0) for i in range(2)]; tuch(k, x, y - .2, z, .3, .3, 'gerade', T, lambda k: zeichen(k, [(-.06, -.06), (.06, -.06), (.06, .06), (0, .1), (-.06, .06)], GOLD), LAP)
def anch18(k, H): x, y, z = stab_(k, H, .64, c=0x8a6038); k.tube(GOLD, [(x, y, z), (x - .05, y + .06, z), (x, y + .13, z), (x + .05, y + .06, z), (x, y, z)], .012, 3); k.rod(GOLD, (x - .07, y, z), (x + .07, y, z), .012, 3); licht(k, (x, y + .2, z))
def trompete18(k, H): k.tube(BRONZE, [(H[0], H[1] - .01, H[2] - .02), (H[0], H[1] + .02, H[2] + .1), (H[0], H[1] + .06, H[2] + .22)], [.01, .012, .016], 5); k.cone(BRONZE, (H[0], H[1] + .06, H[2] + .22), .045, .07, 7, (1.3, 0, 0))
def ross18(k, c=0x8a5a34, mane=0x2a1d16, saum=GOLD, dk=SATTEL, low=.34, busch_=True, **kw): pferd(k, c, mane, maehne='kurz', **kw); decke(k, dk, low, T, saum); zaum(k, LAP, GOLD); busch_ and busch(k, (0, .76, .33), .16, .04, T); return SY
def topf18(k, H): x, y, z = H[0] + .01, H[1] - .05, H[2] + .035; lat(k, [(.02, -.04), (.06, .0), (.055, .05), (.025, .08), (.03, .095)], [0xb5603a, LAP, 0xb5603a, 0xb5603a], 7, (x, y, z)); k.ball(0xffb04a, (x, y + .11, z), .024, 0, m='g')
V18 = Volk(18, H18,
    bein={'*': lambda k: barfuss(k, H18, 0xc8a060), 'sword_1': lambda k: barfuss(k, H18, 0xc8a060, GOLD), 'knight': lambda k: barfuss(k, H18, 0xc8a060, GOLD), 'banner': lambda k: barfuss(k, H18, 0xc8a060, GOLD), 'healer': lambda k: barfuss(k, H18, LEIN), 'drag': lambda k: legs(k, H18, 0x8a6038), 'rider_1': lambda k: barfuss(k, H18, 0xc8a060, GOLD)},
    arm={'*': a_(H18, zier=stulpe(GOLD, 1., .62, .74)), 'worker': a_(H18), 'worker_1': a_(H18, zier=stulpe(LAP, 1., .62, .74)), 'spear_1': a_(H18, zier=stulpe(BRONZE, 1., .5, .74)), 'sword_1': a_(H18, zier=stulpe(GOLD, 1.04, .45, .75)), 'archer_1': a_(H18, zier=stulpe(LEA, 1., .45, .7)), 'knight': a_(H18, zier=stulpe(GOLD, 1., .45, .75)), 'healer': a_(LEIN, zier=stulpe(GOLD, 1., .62, .74)), 'gren': a_(H18, None, 1.1, stulpe(LEA, 1.1)), 'keg': a_(H18, None, 1.12, oberarm(T, 1.1, .4, .75)), 'musk': a_(LEIN, zier=stulpe(GOLD)), 'drag': a_(LEIN, zier=stulpe(GOLD))},
    rumpf={'*': lambda k: schurz18(k), 'worker': lambda k: (torso(k, H18, 'v', LEIN, 'v', belt=0xc8a060), schuerze(k, LEIN, .12, .16)), 'worker_1': lambda k: (schurz18(k, LEIN, 1., None, T), tasche(k, LEA, 1)), 'scout': lambda k: (schurz18(k, LEIN, 1., None, T), strap(k, 1, LEA2, .03)), 'spear': lambda k: schurz18(k, T), 'spear_1': lambda k: schuppe18(k), 'sword': lambda k: (schurz18(k, LEIN), strap(k, 1, T, .035, m='t')), 'sword_1': lambda k: schuppe18(k, GOLD, 1.06), 'archer': lambda k: schurz18(k, LEIN), 'archer_1': lambda k: (schurz18(k, LEIN, 1., T), strap(k, -1, LEA2, .03)),
        'xbow': lambda k: schurz18(k, T, 1., LEIN), 'rider': lambda k: schurz18(k, LEIN, 1., None), 'rider_1': lambda k: schuppe18(k, BRONZE, 1.04, T), 'knight': lambda k: schuppe18(k, GOLD, 1.06, T), 'healer': lambda k: (schurz18(k, LEIN, 1., LEIN, GOLD, True), k.box(T, (0, .06, .118), (.07, .32, .014), (-.14, 0, 0), b=0, m='t'), strap(k, 1, T, .04, m='t')), 'banner': lambda k: schuppe18(k, GOLD, 1.04), 'gunner': lambda k: (schurz18(k, LEIN, 1., T), strap(k, 1, LEA2, .034), tasche(k, LEA, -1)),
        'musk': lambda k: (schurz18(k, LEIN, 1., LEIN, T, True), strap(k, -1, LEA2, .03)), 'skirm': lambda k: (schurz18(k, T), strap(k, 1, LEA, .03)), 'gren': lambda k: (schurz18(k, LEIN, 1.08), tasche(k, LEA2, -1)), 'drag': lambda k: (schurz18(k, LEIN, 1., LEIN, T), strap(k, 1, LEA2, .03)), 'keg': lambda k: (schurz18(k, LEIN, 1.08), schuerze(k, LEA, .14, .2))},
    kopf={'*': lambda k: peruecke(k, HA18, T), 'worker': lambda k: (head(k, H18, HA18), lat(k, [(.098, .55), (.098, .57)], T, 8, (0, 0, -.004), cap=False)), 'worker_1': lambda k: nemes(k, LEIN, LAP, False), 'scout': lambda k: (peruecke(k, HA18, T), feather(k, (0, .6, -.06), .14, LEIN, 0x2a2420, .018, (-.2, 0, 0))), 'spear_1': lambda k: nemes(k, T, LEIN, False), 'sword_1': lambda k: nemes(k, T, GOLD), 'archer': lambda k: peruecke(k, HA18, LAP), 'archer_1': lambda k: (peruecke(k, HA18, T), [feather(k, (q * .03, .58, -.07), .12, LEIN, T, .016, (-.3, 0, -q * .2), 'v') for q in (1, -1)]),
        'rider_1': lambda k: nemes(k, T, LAP), 'knight': lambda k: krone18(k), 'healer': lambda k: (head(k, H18, hairs=False), glocke(k, [(.1, .54), (.1, .58), (.07, .62), (0, .63)], [LEIN, LEIN], 8), k.box(GOLD, (0, .56, .1), (.08, .02, .012), b=0)), 'banner': lambda k: nemes(k, T, GOLD), 'gunner': lambda k: nemes(k, LEIN, T, False), 'musk': lambda k: nemes(k, T, LEIN, False), 'skirm': lambda k: (peruecke(k, HA18, T), feather(k, (0, .6, -.06), .14, T, LEIN, .018, (-.2, 0, 0), 't')), 'gren': lambda k: peruecke(k, HA18, KAR18), 'drag': lambda k: nemes(k, T, LAP), 'keg': lambda k: (head(k, H18, HA18), lat(k, [(.098, .55), (.098, .57)], T, 8, (0, 0, -.004), cap=False))},
    ruecken={'*': lambda k: None, 'worker_1': lambda k: ruecklast(k, 0xc8a060), 'scout': lambda k: cape(k, LEIN, 'v', .24, .11, flare=1.5), 'sword_1': lambda k: cape(k, T, 't', .3, .13), 'archer': lambda k: quiver(k, 3), 'archer_1': lambda k: quiver(k, 5), 'xbow': lambda k: quiver(k), 'rider_1': lambda k: cape(k, LEIN, 'v', .26, .12, flare=1.5), 'knight': lambda k: cape(k, T, 't', .28, .14, flare=1.6), 'banner': lambda k: cape(k, LEIN, 'v', .28, .13), 'drag': lambda k: cape(k, T, 't', .24, .11, flare=1.5), 'healer': lambda k: cape(k, LEIN, 'v', .3, .12)},
    schild={'*': lambda k, p, ry: schild18(k, p, ry, .12), 'spear_1': lambda k, p, ry: schild18(k, (p[0] - .01, p[1] + .02, p[2]), -.34, .17), 'sword_1': lambda k, p, ry: schild18(k, p, -.38, .15), 'rider_1': lambda k, p, ry: schild18(k, p, ry, .11), 'knight': lambda k, p, ry: schild18(k, p, ry, .12)},
    speer={'*': lambda k, H: speer18(k, H), 'spear_1': lambda k, H: speer18(k, H, 1.1, 1.35), 'rider': lambda k, H: speer18(k, H, .88, 1.05), 'rider_1': lambda k, H: speer18(k, H, 1., 1.2)}, klinge={'*': lambda k, H: khopesch18(k, H), 'sword_1': lambda k, H: khopesch18(k, H, 1.2)}, lanze=lambda k, H: speer18(k, H, 1.15, 1.5),
    bogen=dict(L=.32, wood=0x6a4024, rec=True, tip=GOLD), armbrust=xbow, signal=trompete18, stab=anch18, linke={'healer': lambda k, H: lat(k, [(.02, -.02), (.05, .02), (.04, .07), (.02, .09)], [0xb5603a, 0xb5603a, LAP], 6, (H[0], H[1] - .02, H[2] + .03)), '*': lambda k, H: None}, fahne=faecher18, bombe=topf18,
    gewehr={'gunner': dict(L=.5, r=.022, lunte=True, stock=0x8a6038, metal=BRONZE), 'musk': dict(L=.62, r=.016, bay=True, stock=0x8a6038), 'skirm': dict(L=.76, r=.012, stock=0x8a6038), 'drag': dict(L=.42, r=.016, stock=0x8a6038)},
    fass=lambda k: (lat(k, [(.05, 0), (.13, .08), (.13, .16), (.07, .25), (.05, .28)], [0xb5603a, T, 0xb5603a, 0xb5603a], 9, cap=0x3a2a1c), lat(k, [(.131, .1), (.131, .125)], LAP, 9, cap=False), funke(k, LUNTE)),
    ross={'scout': lambda k: ross18(k, 0xc9a06a, saum=LEIN, busch_=False), 'rider': lambda k: ross18(k), 'rider_1': lambda k: ross18(k, 0xe8e0d0, 0xb5a98f, LAP, [(-.24, .11), (.15, .12)], .3), 'knight': lambda k: (pferd(k, 0x6b4630, 0x1c1512, maehne='kurz', sock=0xeee4d0), decke(k, [(-.3, .09), (-.2, .13), (.16, .13)], .24, T, GOLD, LAP), brust(k, GOLD, .32, beide=False), zaum(k, LAP, GOLD), busch(k, (0, .76, .33), .2, .05, T))[0], 'drag': lambda k: ross18(k, 0x8a5a38, saum=LAP)},
    sitz={'*': (H18, 0xc8a060), 'knight': (H18, GOLD)})
# ====================================================================== eigene Einheiten
def u_f15(k):                                                           # berittener Bogenschütze: Steppenpony, Lamellen über dem Mantel, Spitzhelm, Kompositbogen; Teile leg0–leg3, armR, armL
    pony15(k, 0xb98a5a, 0x2a1d16, GOLD, [(-.24, .11), (.15, .12)], .3)
    with k.at((0, SY, SZ_)): lamellen15(k, 0x6a4a3a, 1.02, T); helm15(k, IRN, T, LEA2); quiver(k, 6); k.cyl(LEA, (-.13, .2, .02), .045, .22, 6, 1.1, (.2, 0, .3)); rlegs(k, DEEL2, 0x2a2420)
    arms(k, lambda k: bowR(k, 0x6a4a3a, 'v', H15, LEA2), lambda k: bowL(k, 0x6a4a3a, 'v', H15, .3, 0x6a4024, True, GOLD, LEA2), SY, SZ_)
def speiche(k, i, p, r=.24, w=.05):
    """Speichenrad des Streitwagens mit Bronzenabe"""
    with k.part(f'wheel{i}', p):
        n = 12; R = [(0, math.sin(a) * r, math.cos(a) * r) for a in [j / n * TAU for j in range(n)]]
        [k.beam(0x8a6038, (0, R[j][1], R[j][2]), (0, R[(j + 1) % n][1], R[(j + 1) % n][2]), w, .04, 0) for j in range(n)]
        [k.beam(0xa8784a, (0, 0, 0), (0, R[j][1] * .92, R[j][2] * .92), w * .6, .025, 0) for j in range(0, n, 2)]; k.cyl(BRONZE, (-w * .7, 0, 0), .05, w * 1.4, 7, 1, (0, 0, -PI / 2))
def leib(k, c, mane, x=0.):
    """Pferdeleib ohne Beine (für Gespanne), Kopf nach +z"""
    with k.at((x, 0, 0)):
        loft(k, c, [(0, .47, -.3, .05, .07), (0, .46, -.24, .115, .12), (0, .44, -.06, .115, .118), (0, .46, .18, .112, .128), (0, .5, .29, .05, .07)], 7); k.rod(c, (0, .5, .2), (0, .7, .36), .085, 6, .7); k.rod(c, (0, .735, .33), (0, .655, .52), .062, 6, .66); [k.cone(c, (q * .035, .765, .33), .022, .06, 4) for q in (1, -1)]
        two(k, [(0, .56, .13), (0, .67, .19), (0, .835, .31), (0, .825, .37), (0, .72, .32)], [(0, 1, 2, 3, 4)], mane); k.tube(mane, [(0, .53, -.28), (0, .46, -.37), (0, .2, -.36)], [.035, .042, .014], 4)
        decke(k, [(-.22, .11), (.16, .12)], .32, T, GOLD, LAP); zaum(k, LAP, GOLD); busch(k, (0, .76, .33), .18, .045, T)
def stehend(k, p, rumpf, kopf, beine=H18, schurz=LEIN):
    """Stehende Figur ohne Teile (Beine fest)"""
    with k.at(p): [(k.rod(beine, (q * .052, .2, 0), (q * .052, .02, 0), .04, 5, .85), k.box(0xc8a060, (q * .052, -.005, .016), (.06, .035, .1), b=0)) for q in (1, -1)]; rumpf(k); kopf(k)
def u_f18(k):                                                           # Streitwagen: zwei Pferde im Joch, leichter Wagenkasten, Lenker und Bogenschütze; Teile leg0–leg3, wheel0/1, armR, armL
    X, Zw = .17, -.5
    for i, (x, z) in enumerate(((.075, .19), (-.075, .19), (.075, -.19), (-.075, -.19))):
        with k.part(f'leg{i}', (X + x, .36, z + .2)):
            for dx in (0, -2 * X): k.rod(0x8a5a34, (dx, .03, 0), (dx, -.17, 0), .046, 5, .66); k.rod(0x7a4a2a, (dx, -.16, 0), (dx, -.32, 0), .03, 4, .9); k.cyl(0x2a1d16, (dx, -.36, .004), .04, .05, 4, .8, ph=PI / 4)
    with k.at((0, 0, .2)): leib(k, 0x8a5a34, 0x2a1d16, X); leib(k, 0xe8e0d0, 0x8a7a6a, -X)
    k.rod(0x8a6038, (0, .34, Zw + .2), (0, .6, .55), .022, 5); k.box(0x8a6038, (0, .58, .52), (.6, .04, .05), b=0); [k.cyl(GOLD, (q * X, .6, .52), .03, .04, 5) for q in (1, -1)]
    with k.at((0, 0, Zw)):
        k.box(0x8a6038, (0, .26, 0), (.6, .04, .44), b=0); k.box(0x6a4628, (0, .22, 0), (.68, .04, .06), b=0)
        for q in (1, -1): fq(k, [(q * .3, .3, .22), (q * .3, .3, -.2), (q * .3, .56, .0), (q * .3, .62, .2)], (q, 0, 0), T, 't'); k.tube(0x6a4628, [(q * .3, .3, -.2), (q * .3, .56, .0), (q * .3, .62, .2), (q * .3, .3, .22)], .012, 3); [k.ball(GOLD, (q * .305, .42, z), .018, 0) for z in (-.02, .1)]
        fq(k, [(-.3, .3, .22), (.3, .3, .22), (.3, .62, .2), (-.3, .62, .2)], (0, 0, 1), T, 't'); k.rod(GOLD, (-.3, .62, .2), (.3, .62, .2), .014, 4); flg_ = [(-.14, .5, .225), (.14, .5, .225), (.1, .44, .225), (-.1, .44, .225)]; fq(k, flg_, (0, 0, 1), GOLD, jit=0)
        k.cyl(0xc8a060, (.27, .4, -.05), .045, .3, 6, 1.1, (.2, 0, .1)); [k.rod(0xa8784a, (.27, .68, -.05 + a), (.3, .78, -.1 + a), .008, 3) for a in (-.02, .02)]; k.rod(0x8a6038, (-.25, .3, .12), (-.32, 1.05, .1), .012, 4); k.cone(BRONZE, (-.32, 1.05, .1), .02, .08, 4)
        stehend(k, (.12, .29, .1), lambda k: (schurz18(k, LEIN, 1., None, T), k.cyl(LEA, (0, .3, 0), .1, .12, 8, sq=.78)), lambda k: nemes(k, T, LEIN, False))
        [k.tube(0x6a4628, [(.2, .6, .2), (q * .1, .62, .7), (q * X, .66, 1.2)], .006, 3) for q in (1, -1)]; [k.rod(H18, (.12 + q * .1, .58, .1), (.18 + q * .02, .56, .2), .025, 4) for q in (1, -1)]
        stehend(k, (0, .29, -.1), lambda k: schuppe18(k, BRONZE, 1.02, LEIN), lambda k: krone18(k))
    speiche(k, 0, (.36, .24, Zw), .24); speiche(k, 1, (-.36, .24, Zw), .24); k.rod(0x6a4628, (-.38, .24, Zw), (.38, .24, Zw), .018, 5)
    arms(k, lambda k: bowR(k, BRONZE, 'v', H18), lambda k: bowL(k, BRONZE, 'v', H18, .32, 0x6a4024, True, GOLD), .29, Zw - .1)
# ====================================================================== späte Truppen in der Tracht der drei Völker (Bauart wie spaet.py)
def g14(k): nasal(k, STL, GOLD, 0); hoch = [(.06, .67), (.05, .76), (.02, .82), (0, .83)]; glocke(k, hoch, [STL, STL, GOLD], 8); busch(k, (0, .8, -.02), .15, .05, T); SP.schildchen(k, GOLD, .6, .04, .06, .112)
def g15(k): kopf15(k, True); SP.pelz(k, FELL2, .8, 1.02); glocke(k, [(.085, .775), (.06, .82), (0, .83)], [T, T], 8); k.ball(GOLD, (0, .84, 0), .025, 0); SP.feder3(k, (T, LEIN), .18, .8, -.02, 3, .04)
def g18(k): krone18(k, 0x2a4aa0); glocke(k, [(.07, .72), (.06, .8), (.02, .86), (0, .87)], [0x2a4aa0, 0x2a4aa0, GOLD], 8); k.ball(GOLD, (0, .88, 0), .03, 0); SP.feder3(k, (T,), .14, .82, -.04, 2, .05)
GARDE3, BLANK3, RIEMEN3 = {14: g14, 15: g15, 18: g18}, {14: STL, 15: 0x6a4a3a, 18: GOLD}, {14: LEA2, 15: GOLD, 18: LEIN}
class Spaet3(SP.Spaet):
    """Wie spaet.Spaet, nur mit den Garden, Panzern und Riemen dieser drei Völker"""
    def __call__(s, feld, r, k, *a):
        g = SP.__dict__; alt = g['GARDE'], g['BLANK'], g['RIEMEN']; g['GARDE'], g['BLANK'], g['RIEMEN'] = GARDE3, BLANK3, RIEMEN3
        try: return SP.Spaet.__call__(s, feld, r, k, *a)
        finally: g['GARDE'], g['BLANK'], g['RIEMEN'] = alt
# ====================================================================== schlanke Figuren (Bauteile in schlank.py)
from schlank import rohr, stange, schlauch, kiste, perle, torso_s, schal_s, ringe_s, head_s, zopf_s, schlank
def lamellen15_s(k, c=0x6a4a3a, w=1.05, rock=T): torso_s(k, chest=c, belt=GOLD, w=w, skirt=rock, sm=mt(rock), robe=True, pads=c, kern=False); ringe_s(k, c, tint(c, 1.2), 3, w, .416); lappen(k, c, 6, w, .12, .01, .2); schal_s(k, FELL, .12)
def kopf15_s(k, bart_=False):
    """Wie kopf15, der Vollbart als nach unten weisende Spitze"""
    head_s(k, H15, HA15, hairs=False); [zopf_s(k, HA15, (q * .075, .5, -.05), .14, .018) for q in (1, -1)]
    if bart_: rohr(k, HA15, (0, .5, .035), .06, .09, 5, 1e-5, (PI - .35, 0, 0), sq=.7); kiste(k, HA15, (0, .49, .086), (.08, .012, .012), ohne=(3,))
def helm15_s(k, c=IRN, busch_=T, nacken_=LEA2, bart_=True):
    """Wie helm15: Glocke in einem Zug zur Spitze, Stift und Busch als ein Rohr ohne Deckel"""
    kopf15(k, bart_); glocke(k, [(.104, .54), (.1, .6), (.065, .66), (0, .74)], [GOLD, c, c], 8); P, R = [(0, .72, -.004), (0, .8, -.004), (0, .84, -.04), (0, .74, -.12), (0, .58, -.14)], [.012, .012, .03, .028, .01]
    schlauch(k, [GOLD] + [busch_] * 3, P, R) if busch_ else stange(k, GOLD, P[0], P[1], .012, 4, ende=True)
    nackentuch(k, nacken_, .56, .13, .1, .13, .03, 6, .95); kiste(k, GOLD, (0, .555, .1), (.08, .02, .015), ohne=(0, 3))
def horn_s(k, H):
    schlauch(k, BONE, [(H[0], H[1], H[2] - .02), (H[0] + .01, H[1] + .03, H[2] + .07), (H[0] + .03, H[1] + .11, H[2] + .14)], [.013, .03, .058], 6, ende=True); k.cyl(GOLD, (H[0] + .032, H[1] + .1, H[2] + .135), .06, .016, 6)
def tgurt_s(k, c, w=1.):
    if c == T: rohr(k, T, (0, HIP + .035, 0), .102 * w, .034, 8, m='t', sq=.8, oben=True)
def crown_s(k, y, cols, n, h, r, band, bm='v', lean=.22):
    """Wie sea.crown, das Band ohne Boden"""
    rohr(k, band, (0, y, -.004), r * 1.05, .028, 8, m=bm, oben=True)
    for i in range(n): a = (i + .5) / n * TAU; H = h * (.95 - .3 * math.cos(a)); c = cols[i % len(cols)]; d = (math.sin(a), math.cos(a)); t = (d[1], -d[0]); g = lambda R, yy, o: (d[0] * R + t[0] * o, y + yy, d[1] * R + t[1] * o); two(k, [g(r, .015, 0), g(r + H * lean * .6, H * .65, .026), g(r + H * lean, H, 0), g(r + H * lean * .6, H * .65, -.026)], [(0, 1, 2, 3)], *(c if isinstance(c, tuple) else (c,)))
def schamane_s(k, H):
    """Wie schamane: Stab ohne Deckel, die Bänder als Rohre ohne Fugen"""
    x, y, z = H[0], H[1] - .24 + .7, H[2]; stange(k, 0x6a4628, (x, H[1] - .24, z), (x, y, z), .015, 5); licht(k, (x, y + .04, z))
    [schlauch(k, c, [(x, y - .05 - i * .03, z), (x + .04 + i * .02, y - .12 - i * .03, z + .02), (x + .03 + i * .02, y - .22 - i * .02, z + .03)], [.008] * 3, 3, 'v', ende=True) for i, c in enumerate((T, FILZ, 0x2f9fae, SEIDE))]
def trommel_s(k, H):
    """Wie trommel, das Fell ohne Rückseite (steckt im Rahmen)"""
    rohr(k, 0xe8d8b0, (H[0], H[1] - .02, H[2] + .04), .09, .035, 8, 1, (PI / 2, 0, 0), oben=True); k.cyl(0x6a4628, (H[0], H[1] - .02, H[2] + .03), .095, .012, 8, 1, (PI / 2, 0, 0))
def heiler15_s(k):
    """Rumpf des Heilers wie in V15, Bänder ohne Fugen, Spange als Achtflach"""
    deel(k, FILZ, 1., T, True, T); perle(k, GOLD, (0, .33, .1), .028)
    [schlauch(k, c, [(q * .07, .38, .07), (q * .09, .2, .1), (q * .1, .05, .13)], [.008] * 3, 3, 'v', anfang=True, ende=True) for q, c in ((1, 0x2f9fae), (-1, SEIDE))]
def krone18_s(k, c=0x2a4aa0):
    """Wie krone18, die Goldscheiben als kleine Achtflache"""
    head_s(k, H18, hairs=False); glocke(k, [(.104, .52), (.11, .6), (.11, .66), (.08, .73), (0, .75)], [GOLD, c, c, c], 8); [perle(k, GOLD, (math.sin(a) * .108, .63, math.cos(a) * .108 - .004), .012) for a in [i / 8 * TAU for i in range(8)]]
    k.cyl(GOLD, (0, .56, .105), .012, .06, 4); k.ball(GOLD, (0, .63, .11), .018, 0)
def nemes_s(k, c=T, c2=GOLD, kobra=True):
    """Wie nemes, die Streifen auf den Laschen ohne Rück- und Unterseite"""
    head_s(k, H18, hairs=False); glocke(k, [(.104, .505), (.106, .56), (.098, .6), (.06, .645), (0, .655)], [c, c2, c, c], 8)
    for q in (1, -1): two(k, [(q * .09, .55, .03), (q * .13, .48, .04), (q * .12, .35, .06), (q * .07, .35, .07), (q * .075, .48, .06)], [(0, 1, 2, 3, 4)], c, mt(c)); [kiste(k, c2, (q * .1, y, .062), (.05, .012, .01), ohne=(0, 3)) for y in (.37, .41, .45)]
    k.rod(c, (0, .52, -.09), (0, .38, -.12), .03, 5, .6); kobra and (k.cyl(GOLD, (0, .57, .1), .012, .05, 4), k.ball(GOLD, (0, .62, .1), .016, 0))
def schuppe18_s(k, c=BRONZE, w=1.04, rock=LEIN):
    """Wie schuppe18: die Schuppenringe reichen bis zur Schulter und ersetzen die Brust"""
    torso_s(k, T, 't', rock, mt(rock), belt=T, w=w, chest=c, pads=None, kern=False); ringe_s(k, c, tint(c, 1.15), 3, w, .416); kragen18(k, w, (GOLD, LAP))
# ---------- Feldzeichen ----------
def rabenfahne_s(k, H):
    """Wie rabenfahne, der Rabe je Seite nur nach außen"""
    x, y, z = H[0], H[1] - .25 + 1.31, H[2]; stange(k, HO14, (x, H[1] - .25, z), (x, y, z), .018, 5); rohr(k, GOLD, (x, y, z), .035, .1, 4, 1e-5); k.rod(HO14, (x, y - .08, z), (x + .3, y - .1, z), .014, 4)
    tuch(k, x + .15, y - .09, z, .3, .42, 'zungen', T, lambda k: fq(k, [(a, b, .006) for a, b in RABE], (0, 0, 1), 0x2a2420, jit=.02), LEIN)
def tug15_s(k, H):
    """Wie tug15, die Rossschweife als schlanke Strähnen"""
    x, y, z = H[0], H[1] - .25 + 1.36, H[2]; stange(k, 0x6a4628, (x, H[1] - .25, z), (x, y, z), .018, 5); stange(k, GOLD, (x, y, z), (x, y + .14, z), .012, 4, ende=True)
    [schlauch(k, GOLD, [(x, y + .05, z), (x + q * .06, y + .07, z), (x + q * .06, y + .14, z)], [.008] * 3, 3, ende=True) for q in (1, -1)]
    rohr(k, GOLD, (x, y - .02, z), .05, .04, 7, oben=True)
    for i in range(7): a = i / 7 * TAU; stange(k, T if i % 2 else 0x2a2420, (x + math.sin(a) * .025, y - .02, z + math.cos(a) * .025), (x + math.sin(a) * .075, y - .3, z + math.cos(a) * .075), .024, 3, 1e-5)
    wehend(k, (x, y - .34, z), .34, .2, T, .3, streif=SEIDE)
# ---------- Einbau ----------
EIGEN = {'lamellen15': lamellen15_s, 'helm15': helm15_s, 'tgurt': tgurt_s, 'crown': crown_s, 'krone18': krone18_s, 'nemes': nemes_s, 'schuppe18': schuppe18_s}
def duenn(v, r, tausch={}, **feld): return schlank(v, r, globals(), {**EIGEN, **tausch}, **feld)
# Figuren über der Grenze: Speerreiter, Bannerträger, Ritter der Nordleute; Kundschafter, Bannerträger (Rossschweife als Strähnen, Bart als Spitze), Armbrustschütze,
# Lanzenreiter, Ritter, Heiler (Bänder ohne Fugen) und Kürassier der Steppenreiter; Kundschafter, Bannerträger und Ritter (Goldscheiben als Achtflache) der Ägypter
DUENN = {'u_scout_f14': duenn(V14, 'scout', signal=horn_s), 'u_banner_f14': duenn(V14, 'banner', fahne=rabenfahne_s), 'u_knight_f14': duenn(V14, 'knight'),
    'u_scout_f15': duenn(V15, 'scout', signal=horn_s), 'u_banner_f15': duenn(V15, 'banner', dict(kopf15=kopf15_s), fahne=tug15_s), 'u_xbow_f15': duenn(V15, 'xbow'), 'u_rider_f15_1': duenn(V15, 'rider_1'), 'u_knight_f15': duenn(V15, 'knight'),
    'u_healer_f15': duenn(V15, 'healer', rumpf=heiler15_s, stab=schamane_s, linke=trommel_s), 'u_cuir_f15': schlank(Spaet3(V15, 'cuir'), 'knight', [globals(), SP.__dict__], EIGEN),
    'u_scout_f18': duenn(V18, 'scout'), 'u_banner_f18': duenn(V18, 'banner'), 'u_knight_f18': duenn(V18, 'knight')}
ALL = alle(V14, V15, V18) | {'u_f15': U(u_f15), 'u_f18': U(u_f18)} | {f'u_{u}_f{v.nr}': U(figur(Spaet3(v, u), SP.BASIS[u][0])) for v in (V14, V15, V18) for u in SP.BASIS} | {n: U(f) for n, f in DUENN.items()}
