# Trachten des Volkes 23 Perser (siehe tracht.py): lange gegürtete Röcke mit Musterborte, weite Hosen, Filzkappe mit Ohrlappen (Baschlyk), hohe geriefelte Tiara,
# Schuppenpanzer unter dem Rock, Weidenschild (Spara) und halbmondförmige Taka, Akinakes, Speer mit goldener Kugel am Fuß. Dazu die eigene Einheit u_f23 (Unsterblicher).
from tracht import *
from neuvolk import spaete, sparsam
import spaet as SP
H23, HA23 = 0xc68f62, 0x201612
SAF, WEIS, KREM, BLA, TUE, ROT23, PURP, GEL, LED23, HOL23, BRO, BRO2 = 0xe0a030, 0xf2ead8, 0xdccaa2, 0x2f6f9f, 0x3f9f9c, 0xa8432f, 0x6a3a5a, 0xe6b440, 0x5a3a26, 0x7a5232, 0xc9923e, 0x9a6a2c
# ---------- Rumpf ----------
def rock23(k, c=T, borte=GEL, w=1., gurt=LED23, lang=True, unter=None):
    """Langer Rock mit senkrechter Musterborte und breitem Saum"""
    u = unter or c; torso(k, c, mt(c), u, mt(u), gurt, w, lang); y0, r = (.055, .152) if lang else (.12, .13)
    two(k, [(-.022, .42, .068 * w), (.022, .42, .068 * w), (.02, .235, .092 * w), (-.02, .235, .092 * w)], [(0, 1, 2, 3)], borte, mt(borte)); two(k, [(-.02, .225, .1 * w), (.02, .225, .1 * w), (.026, y0 + .01, r * .85 * w), (-.026, y0 + .01, r * .85 * w)], [(0, 1, 2, 3)], borte, mt(borte))
    lat(k, [(r * w * 1.005, y0 - .002), (r * w * .985, y0 + .028)], borte, 8, s=(1, 1, .82), cap=False)
def schuppen23(k, w=1.05, c=BRO, c2=BRO2): ringe(k, c, c2, 3, w); lappen(k, c2, 7, w, .09, .004, .225)
def umhang23(k, c=ROT23, l=.26): cape(k, c, mt(c), l, .12, flare=1.5)
# ---------- Kopf ----------
def kopf23(k, bart_=True): head(k, H23, HA23, HA23 if bart_ else None, hairs=True)
def baschlyk(k, c=SAF, band=T, bart_=True, h=.67):
    """Weiche Filzkappe, Spitze nach vorn gekippt, Lappen bis auf die Schultern"""
    kopf23(k, bart_); glocke(k, [(.099, .535), (.104, .59), (.08, .635)], c, 8, cap=False); k.rod(c, (0, .625, -.01), (0, h + .015, .035), .082, 7, .35, m=mt(c)); nackentuch(k, c, .56, .17, .1, .12, .035, 5, .95); lat(k, [(.103, .55), (.106, .575)], band, 8, (0, 0, -.004), PI / 8, cap=False, m=mt(band))
    [two(k, [(q * .1, .55, .03), (q * .1, .55, -.03), (q * .085, .41, .03), (q * .07, .41, .065)], [(0, 1, 2, 3)], c, mt(c)) for q in (1, -1)]
def tiara(k, c=GEL, band=T, h=.69, bart_=True):
    """Hohe geriefelte Kappe der Garde, oben etwas weiter"""
    kopf23(k, bart_); lat(k, [(.096, .55), (.1, .6), (.112, h)], c, 10, (0, 0, -.004), cap=tint(c, .8)); [k.box(tint(c, .72), (math.sin(a) * .107, .59, math.cos(a) * .107 - .004), (.007, h - .6, .007), (0, a, 0), b=0) for a in [i / 8 * TAU for i in range(8)]]; lat(k, [(.099, .548), (.103, .575)], band, 10, (0, 0, -.004), cap=False, m=mt(band))
def binde(k, c=T): kopf23(k); lat(k, [(.0965, .545), (.0975, .578)], c, 8, (0, 0, -.006), cap=False, m=mt(c)); two(k, [(.02, .57, -.095), (.05, .57, -.09), (.075, .45, -.13), (.035, .45, -.135)], [(0, 1, 2, 3)], c, mt(c))
def schleier23(k, c=WEIS): head(k, H23, HA23, hairs=True); glocke(k, [(.096, .545), (.1, .6), (.07, .64), (0, .652)], c, 8); nackentuch(k, c, .59, .24, .1, .15, .045, 6, .8); lat(k, [(.1, .58), (.1, .598)], T, 8, (0, 0, -.004), cap=False, m='t')
def helm23(k, c=BRO, busch_=T):
    """Bronzener Kegelhelm mit Wangenlappen und Haarbusch"""
    kopf23(k); glocke(k, [(.104, .54), (.1, .6), (.062, .67), (0, .725)], [GEL, c, c], 8); [two(k, [(q * .1, .55, .04), (q * .1, .55, -.02), (q * .085, .45, .02), (q * .076, .45, .05)], [(0, 1, 2, 3)], c) for q in (1, -1)]; nackentuch(k, LED23, .55, .12, .099, .12, .03, 4, 1.1); busch_ and busch(k, (0, .71, -.004), .12, .042, busch_)
# ---------- Schilde und Waffen ----------
def spara(k, p, ry, s=1.):
    """Hoher Weidenschild: Ruten in Lederrand, farbiges Flechtmuster"""
    w, h = .1 * s, .19 * s
    with k.at(p, ry): k.box(LED23, (0, -h, -.008), (w * 2.15, h * 2.08, .014), b=0); k.box(STRAW2, (0, -h * .96, 0), (w * 1.95, h * 1.94, .016), b=0); [k.box(T if (i + j) % 2 else WEIS, ((i - .5) * w * .92, -h * .9 + j * h * .46, .004), (w * .84, h * .38, .018), b=0, m='t' if (i + j) % 2 else 'v') for i in range(2) for j in range(4)]
def taka(k, p, ry, r=.13, c=T): form(k, p, ry, [(-r * .35, r * .35), (-r, r * .75), (-r * 1.05, -r * .1), (-r * .55, -r * .85), (0, -r * 1.05), (r * .55, -r * .85), (r * 1.05, -r * .1), (r, r * .75), (r * .35, r * .35)], c, GEL, 1.08, .025); k.st.append(k.st[-1] @ Matrix.Translation(p) @ Matrix.Rotation(ry, 4, 'Y')); zeichen(k, [(math.sin(i / 7 * TAU) * r * .3, -r * .25 + math.cos(i / 7 * TAU) * r * .3) for i in range(7)][::-1], GEL, .03); k.st.pop()
def ovalschild(k, p, ry, s=1.): form(k, p, ry, [(x * s, y * s) for x, y in ((-.05, .17), (-.1, .1), (-.065, .0), (-.1, -.1), (-.05, -.17), (.05, -.17), (.1, -.1), (.065, .0), (.1, .1), (.05, .17))], T, GEL, 1.09, .03); k.st.append(k.st[-1] @ Matrix.Translation(p) @ Matrix.Rotation(ry, 4, 'Y')); k.cone(GEL, (0, 0, .022), .035 * s, .03, 6, (PI / 2, 0, 0)); k.st.pop()
def speer23(k, H, L=.92, apfel=GEL, s=1.):
    """Speer mit Blattspitze und Kugel am Fuß"""
    b, a = schaft(k, H, L, -.26, HOL23, .0125); klinge_(k, b, a, [(-.012, -.02), (.012, -.02), (.034 * s, .07 * s), (0, .2 * s), (-.034 * s, .07 * s)], 0xdbe0e5, .013); k.ball(apfel, (H[0], H[1] - .27, H[2] - .027), .03, 0); k.cyl(T, (b[0], b[1] - .08, b[2] - .008), .019, .05, 5, m='t')
def akinakes(k, H, L=.33): swordw(k, H, L, .046, 0xdfe4e9, GEL, .55)
def sagaris(k, H):
    """Reiteraxt mit Schneide und Dorn"""
    with k.at(H, 0, 1, .5): k.rod(HOL23, (0, -.12, 0), (0, .34, 0), .013, 5); plate(k, [(.0, .27), (.1, .23), (.12, .3), (.105, .37), (.0, .33)], .018, 0xd6dbe0); k.cone(0xd6dbe0, (-.005, .3, 0), .022, .13, 4, (0, 0, PI / 2)); k.cyl(T, (0, .02, 0), .018, .06, 5, m='t')
def fahne23(k, H):
    """Feldzeichen: goldener Adler auf Stange, viereckiges Tuch mit Sonnenscheibe"""
    x, y, z = mast_(k, H, 1.14, c=HOL23, knauf=None); k.ball(GEL, (x, y + .05, z), (.035, .055, .035), 0); [two(k, [(x, y + .06, z), (x + q * .16, y + .13, z), (x + q * .13, y + .05, z), (x, y + .02, z)], [(0, 1, 2, 3)], GEL) for q in (1, -1)]
    tuch(k, x, y - .06, z, .42, .4, 'zungen', T, lambda k: (zeichen(k, [(math.sin(i / 9 * TAU) * .085, math.cos(i / 9 * TAU) * .085) for i in range(9)][::-1], GEL), [zeichen(k, [(q * .09, .02), (q * .19, .045), (q * .18, -.02), (q * .09, -.02)][::q], WEIS) for q in (1, -1)]), GEL)
def stab23(k, H): x, y, z = stab_(k, H, .62, c=HOL23); lat(k, [(.02, 0), (.055, .03), (.06, .05)], BRO, 7, (x, y - .035, z), cap=BRO2); licht(k, (x, y + .055, z), .05); k.cyl(T, (x, y - .1, z), .02, .05, 5, m='t')
def flasche23(k, H): lat(k, [(.02, -.07), (.045, -.03), (.015, .015), (.022, .045)], [BLA, GEL, BLA], 6, (H[0], H[1], H[2] + .04), cap=LED23)
def naphtha(k, H): lat(k, [(.025, -.07), (.056, -.02), (.03, .025), (.034, .045)], [0x8a4a2e, T, 0x8a4a2e], 7, (H[0], H[1], H[2] + .05), cap=0x2a1c18); k.ball(0xffb04a, (H[0], H[1] + .06, H[2] + .05), (.022, .034, .022), 0, m='g')
def gorytos(k, n=4):
    """Köcher und Bogenfutteral an der Hüfte"""
    k.box(LED23, (.115, .1, -.03), (.035, .2, .1), (.35, 0, 0), b=0); k.box(T, (.12, .23, -.075), (.04, .04, .1), (.35, 0, 0), b=0, m='t'); [k.box(0xf7f2e6, (.115, .29, -.11 + i * .022), (.012, .05, .012), (.35, 0, 0), b=0) for i in range(n)]
# ---------- Reittier ----------
def ross23(k, c=0xe8e0d0, mane=0x4a3a30, lang=False, **kw):
    """Nisäisches Pferd: Mähne kurz geschnitten mit Schopf, Zackendecke, Quasten"""
    pferd(k, c, mane, maehne='kurz', dick=1.04, **kw); decke(k, LANG if lang else SATTEL, .24 if lang else .33, T, GEL, None if lang else ROT23); zaum(k, ROT23, GEL); gurt(k, LED23, ROT23, 3); return SY
V23 = Volk(23, H23,
    bein={'*': lambda k: hose(k, SAF, LED23, 1.04), 'worker': lambda k: hose(k, KREM, LED23), 'spear': lambda k: hose(k, BLA, LED23), 'spear_1': lambda k: hose(k, ROT23, LED23), 'sword': lambda k: hose(k, TUE, LED23, 1.04), 'sword_1': lambda k: hose(k, PURP, 0xc9a23a), 'xbow': lambda k: hose(k, KREM, LED23), 'healer': lambda k: hose(k, WEIS, LED23), 'gunner': lambda k: hose(k, KREM, LED23), 'musk': lambda k: hose(k, BLA, LED23, 1.05, LED23), 'skirm': lambda k: hose(k, TUE, LED23), 'gren': lambda k: hose(k, ROT23, LED23, 1.05), 'keg': lambda k: hose(k, KREM, LED23)},
    arm={'*': a_(T, zier=stulpe(GEL)), 'worker': a_(KREM), 'worker_1': a_(WEIS, zier=stulpe(T)), 'scout': a_(SAF), 'spear': a_(KREM, zier=stulpe(T)), 'spear_1': a_(SAF, zier=stulpe(ROT23)), 'sword': a_(TUE, zier=stulpe(GEL)), 'sword_1': a_(T, zier=stulpe(BRO, 1.08)), 'archer': a_(SAF, zier=stulpe(LED23)), 'archer_1': a_(T, zier=stulpe(LED23)), 'xbow': a_(BLA), 'healer': a_(WEIS), 'banner': a_(SAF, zier=stulpe(GEL)), 'knight': a_(ROT23, zier=stulpe(BRO, 1.08)), 'rider': a_(SAF), 'rider_1': a_(TUE, zier=stulpe(BRO)), 'gunner': a_(KREM), 'musk': a_(T, zier=stulpe(WEIS)), 'skirm': a_(TUE), 'gren': a_(ROT23, None, 1.06, stulpe(LED23, 1.08)), 'keg': a_(KREM, None, 1.06), 'drag': a_(BLA, zier=stulpe(GEL))},
    rumpf={'*': lambda k: rock23(k), 'worker': lambda k: rock23(k, KREM, T, 1., LED23, False), 'worker_1': lambda k: (rock23(k, WEIS, T, 1.02, T, True, T), schuerze(k, KREM, .12, .14, .1, .125)), 'scout': lambda k: rock23(k, SAF, T, .99, LED23, False), 'spear': lambda k: rock23(k, T, SAF, 1.), 'spear_1': lambda k: (rock23(k, T, GEL, 1.03, ROT23), schuppen23(k, 1.04)), 'sword': lambda k: rock23(k, T, GEL, 1.02, TUE, False, TUE), 'sword_1': lambda k: (rock23(k, PURP, T, 1.03, GEL, False), schuppen23(k, 1.06)),
           'archer': lambda k: rock23(k, T, SAF, .99, LED23), 'archer_1': lambda k: (rock23(k, T, WEIS, 1., GEL), strap(k, 1, LED23, .024)), 'xbow': lambda k: rock23(k, BLA, T, 1.), 'healer': lambda k: rock23(k, WEIS, T, 1.04, T), 'banner': lambda k: (rock23(k, SAF, T, 1.03, GEL), kragen(k, T, .14, .35, .44, 8, GEL)), 'knight': lambda k: (rock23(k, T, GEL, 1.03, ROT23, False), schuppen23(k, 1.06, BRO, STL)), 'rider': lambda k: rock23(k, T, SAF, 1., LED23, False), 'rider_1': lambda k: (rock23(k, T, GEL, 1.02, TUE, False), schuppen23(k, 1.04)),
           'gunner': lambda k: (rock23(k, KREM, T, 1.02, LED23, False, T), strap(k, 1, LED23, .03)), 'musk': lambda k: (rock23(k, T, WEIS, 1.03, WEIS), tasche(k, LED23, -1)), 'skirm': lambda k: (rock23(k, TUE, T, 1., LED23, False), strap(k, 1, T, .032)), 'gren': lambda k: (rock23(k, T, ROT23, 1.06, LED23, False), tasche(k, LED23, -1)), 'drag': lambda k: (rock23(k, T, BLA, 1.02, LED23, False), strap(k, 1, WEIS, .028)), 'keg': lambda k: (rock23(k, KREM, LED23, 1.05, LED23, False), schuerze(k, LED23, .13, .16, .1, .12))},
    kopf={'*': lambda k: baschlyk(k), 'worker': lambda k: binde(k, T), 'worker_1': lambda k: schleier23(k), 'scout': lambda k: baschlyk(k, TUE, GEL), 'spear': lambda k: baschlyk(k, KREM, T, True, .65), 'spear_1': lambda k: tiara(k, WEIS, T, .67), 'sword': lambda k: baschlyk(k, T, GEL), 'sword_1': lambda k: helm23(k, BRO, T), 'archer': lambda k: baschlyk(k, SAF, T), 'archer_1': lambda k: tiara(k, T, GEL, .68), 'xbow': lambda k: baschlyk(k, KREM, BLA), 'healer': lambda k: tiara(k, WEIS, WEIS, .72), 'banner': lambda k: tiara(k, GEL, T, .72), 'knight': lambda k: helm23(k, BRO, WEIS), 'rider': lambda k: baschlyk(k, SAF, ROT23), 'rider_1': lambda k: helm23(k, BRO, None),
          'gunner': lambda k: binde(k, ROT23), 'musk': lambda k: tiara(k, ROT23, WEIS, .7), 'skirm': lambda k: baschlyk(k, KREM, TUE, True, .64), 'gren': lambda k: baschlyk(k, ROT23, GEL), 'drag': lambda k: baschlyk(k, BLA, WEIS), 'keg': lambda k: binde(k, SAF)},
    ruecken={'*': lambda k: None, 'worker_1': lambda k: zopf(k, HA23), 'archer': lambda k: gorytos(k, 3), 'archer_1': lambda k: gorytos(k, 4), 'xbow': lambda k: quiver(k, 3), 'sword_1': lambda k: umhang23(k, ROT23), 'spear_1': lambda k: gorytos(k, 2), 'banner': lambda k: umhang23(k, PURP, .28), 'knight': lambda k: umhang23(k, T, .24), 'skirm': lambda k: ruecklast(k, STRAW2, (.14, .13, .05), .25), 'gunner': lambda k: ruecklast(k, LED23, (.13, .1, .05), .26)},
    schild={'*': lambda k, p, ry: taka(k, p, ry, .11), 'spear': lambda k, p, ry: spara(k, (p[0], p[1] - .02, p[2] + .01), -.35), 'spear_1': lambda k, p, ry: spara(k, (p[0], p[1] - .02, p[2] + .01), -.35, 1.12), 'sword': lambda k, p, ry: taka(k, p, -.35, .13, TUE), 'sword_1': lambda k, p, ry: taka(k, p, -.35, .145), 'knight': lambda k, p, ry: ovalschild(k, p, ry, .82)},
    speer={'*': speer23, 'spear_1': lambda k, H: speer23(k, H, 1.04, GEL, 1.15), 'rider_1': lambda k, H: speer23(k, H, 1.02)}, klinge={'*': akinakes, 'sword': sagaris, 'sword_1': lambda k, H: akinakes(k, H, .4)}, lanze=lambda k, H: speer23(k, H, 1.2, GEL, 1.25),
    bogen=dict(L=.29, wood=0x7a3a24, rec=True, tip=GEL), armbrust=xbow, signal=horn, stab=stab23, linke={'healer': flasche23, '*': lambda k, H: None}, fahne=fahne23, bombe=naphtha,
    gewehr={'gunner': dict(L=.54, r=.019, lunte=True, stock=HOL23, metal=0x8a6a3a), 'musk': dict(L=.72, r=.015, lunte=True, stock=0x6a4024), 'skirm': dict(L=.8, r=.012, stock=HOL23), 'drag': dict(L=.46, r=.015, stock=0x6a4024)},
    fass=lambda k: (lat(k, [(.05, 0), (.12, .08), (.12, .15), (.06, .22), (.075, .245)], [0x8a4a2e, T, 0x8a4a2e, GEL], 9, cap=0x2a1c18), funke(k, LUNTE)),
    ross={'*': ross23, 'scout': lambda k: ross23(k, 0xb98a58, 0x3a2a20), 'rider': lambda k: ross23(k, 0x9a6a40, 0x2a1d16), 'rider_1': lambda k: ross23(k, 0x4a3226, 0x1c1512, sock=0xeee4d0), 'knight': lambda k: (ross23(k, 0xe8e0d0, 0x5a4a3e, True), rossstirn(k, BRO), brust(k, BRO, .32, .315, False))[0], 'drag': lambda k: ross23(k, 0x7a4a2c, 0x2a1d16)},
    sitz={'*': (SAF, LED23), 'rider_1': (TUE, LED23), 'knight': (PURP, LED23), 'drag': (BLA, LED23)})
G23 = globals()
# ====================================================================== eigene Einheit: Unsterblicher (Bogen in der Hand, Speer auf dem Rücken; im Nahkampf _1 mit Speer und Schild, js/pose.js)
def rock_garde(k): rock23(k, T, GEL, 1.05, ROT23); [k.box(WEIS, (x, y, .079 if y > .23 else .118), (.018, .018, .008), (0, 0, PI / 4), b=0) for x in (-.052, .052) for y in (.38, .32, .26, .13)]; schuppen_kragen(k)
def schuppen_kragen(k): lat(k, [(.125, .362), (.11, .4), (.058, .44)], [BRO, GEL], 8, ph=PI / 8, s=(1, 1, .86), cap=False)
def speer_ruecken(k): a, b = V3((-.12, .06, -.13)), V3((.13, .76, -.125)); k.rod(HOL23, tuple(a), tuple(b), .013, 5); k.ball(GEL, tuple(a), .032, 0); d = (b - a).normalized(); q = V3((d.y, -d.x, 0)); two(k, [tuple(b + d * u + q * v) for u, v in ((-.02, .014), (.06, .034), (.18, 0), (.06, -.034), (-.02, -.014))], [(0, 1, 2, 3, 4)], 0xdbe0e5)
def bogen_ruecken(k): k.tube(0x7a3a24, [(-.13, .16, -.12), (-.075, .26, -.14), (0, .33, -.135), (.08, .46, -.135), (.13, .6, -.115)], [.009, .014, .015, .014, .009], 4); k.rod(0xf2ead6, (-.13, .16, -.125), (.13, .6, -.12), .004, 3)
from eigen import Neu
def u_f23(k): sparsam(figur(Neu(V23, {'*': 'archer_1'}, rumpf=rock_garde, kopf=lambda k: tiara(k, GEL, T, .71), arm=a_(SAF, None, 1.02, stulpe(GEL, 1.08, .3, .75)), bein=lambda k: hose(k, SAF, 0xc9a23a, 1.04), ruecken=lambda k: (speer_ruecken(k), gorytos(k, 3))), 'archer'), G23)(k)
def u_f23_1(k): sparsam(figur(Neu(V23, {'*': 'spear_1'}, rumpf=rock_garde, kopf=lambda k: tiara(k, GEL, T, .71), arm=a_(SAF, None, 1.02, stulpe(GEL, 1.08, .3, .75)), bein=lambda k: hose(k, SAF, 0xc9a23a, 1.04), ruecken=lambda k: (bogen_ruecken(k), gorytos(k, 3)), speer=lambda k, H: speer23(k, H, 1.06, GEL, 1.2), schild=lambda k, p, ry: ovalschild(k, p, -.35)), 'spear'), G23)(k)
def g23(k): tiara(k, T, GEL, .78); SP.schildchen(k, GEL, .66, .04, .06, .112); SP.feder3(k, (WEIS, T, WEIS), .2, .76, -.02, 3, .05)
ALL = {n: U(sparsam(figur(V23, r), G23)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f23{'_1' if r.endswith('_1') else ''}"]} | {'u_f23': U(u_f23), 'u_f23_1': U(u_f23_1)} | spaete(V23, g23, BRO, WEIS, G23)
