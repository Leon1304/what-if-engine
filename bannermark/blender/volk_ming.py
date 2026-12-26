# Trachten für Volk 24 Chinesen der Ming-Zeit aus dem Baukasten tracht.py, dazu die eigene Einheit Chu-ko-nu (u_f24) und die Truppen der späten Zeit (guard, rep, cuir).
# Überkreuzte Baumwolljacken, langer Nietenmantel (Mianjia) in Spielerfarbe mit rotem oder gelbem Saum, Bergmuster-Schuppen, Filzhut mit roter Quaste, Helme mit hoher Spitze und Federbusch, Kegelhüte aus Bambus, Beamtenhut mit Flügeln.
from volk_imm import *
from sea import cannon
from neuvolk import spaete, sparsam
H24, HA24 = 0xe6bd92, 0x1b1615
WEIS, KREM, SCHW, ROT24, GEL, BLA, JAD, EIS, EIS2, LED24, HOL24, GRA, LILA = 0xf3efe4, 0xe0d2b4, 0x26211f, 0xb8352a, 0xe6b440, 0x34609c, 0x3f8f6e, 0x98a1a8, 0x6d767e, 0x7a5236, 0x6a4030, 0x7d8288, 0x6a4a8c
KL = 0xdce1e6
# ---------- Kopf ----------
def kopf24(k, bart_=False): head(k, H24, HA24, hairs=True); bart_ and k.cone(HA24, (0, .475, .062), .02, -.1, 4, (.2, 0, 0))
def netz(k, band=T, tuch_=None):
    """Haarknoten mit Stirnband oder umwickeltem Tuch"""
    kopf24(k); lat(k, [(.0945, .545), (.0945, .578)], band, 8, (0, 0, -.006), cap=False); k.ball(tuch_ or HA24, (0, .645, -.03), .036, 0, m=mt(tuch_ or HA24)); tuch_ and two(k, [(-.012, .64, -.05), (.012, .64, -.05), (.03, .5, -.13), (-.02, .5, -.13)], [(0, 1, 2, 3)], tuch_, mt(tuch_))
def kegelhut(k, c=STRAW, r=.18, band=None): kopf24(k); lat(k, [(r, .55), (r * .5, .615), (0, .69)], [c, tint(c, .9)], 9); k.add([(math.sin(i / 9 * TAU) * r, .548, math.cos(i / 9 * TAU) * r) for i in range(9)], [tuple(range(9))[::-1]], tint(c, .68)); band and lat(k, [(r * .72, .589), (r * .62, .603)], band, 9, cap=False, m=mt(band))
def quastenhut(k, c=T, busch_=ROT24, r=.14, y=.56, feder=None):
    """Heereshut (Hongli): Filz mit kleiner Krempe, rote Quaste fällt über die Krone"""
    kopf24(k); krempe(k, y, r, SCHW, c, .075, .09, c, 9, .012); lat(k, [(.075, y + .055), (.05, y + .085), (0, y + .1)], busch_, 7, cap=False, jit=.1); k.ball(GEL, (0, y + .105, 0), .018, 0); feder and two(k, [(-.012, y + .1, -.01), (.012, y + .1, -.01), (.02, y + .24, -.07), (0, y + .27, -.09), (-.02, y + .24, -.07)], [(0, 1, 2, 3, 4)], feder, mt(feder))
def helm24(k, c=EIS, zier=GEL, lappen_=T, hoch=.1, busch_=ROT24, schirm=True):
    """Ming-Helm: hohe Glocke mit Stirnband, langer Dorn mit Quaste und Fähnchen, Nackenschutz aus Stoff"""
    kopf24(k); glocke(k, [(.101, .545), (.1, .59), (.074, .65), (.024, .695)], [zier, c, c], 8, cap=c); schirm and k.box(zier, (0, .556, .1), (.13, .013, .05), (.32, 0, 0), b=0); nackentuch(k, lappen_, .562, .15, .098, .135, .035, 5, .95)
    k.rod(zier, (0, .69, -.004), (0, .7 + hoch, -.004), .009, 4); busch_ and k.cone(busch_, (0, .7, -.004), .045, .06, 6); two(k, [(0, .7 + hoch, -.004), (0, .7 + hoch * .45, -.004), (0, .7 + hoch * .75, -.1)], [(0, 1, 2)], T, 't')
def fluegelhut(k, c=SCHW):
    """Wushamao: schwarze Beamtenkappe mit zwei Flügeln"""
    kopf24(k, True); glocke(k, [(.096, .55), (.096, .6), (.075, .625)], c, 8, cap=c); k.box(c, (0, .6, -.05), (.12, .085, .07), b=0); [two(k, [(q * .07, .605, -.075), (q * .1, .635, -.075), (q * .21, .632, -.075), (q * .225, .612, -.075), (q * .2, .595, -.075), (q * .1, .59, -.075)], [(0, 1, 2, 3, 4, 5)], c) for q in (1, -1)]
# ---------- Rumpf ----------
def kreuz(k, w, c=WEIS):
    z = .077 * w
    for x0, x1, o in ((-.052, .022, .004), (.052, -.03, .007)): two(k, [(x0 - .012, .437, z - .018 + o), (x0 + .012, .437, z - .018 + o), (x1 + .013, .3, z + o), (x1 - .013, .3, z + o)], [(0, 1, 2, 3)], c, mt(c))
def hanfu(k, c=T, rock=None, w=1., gurt=ROT24, lang=False, kragen_=WEIS): rock = rock or c; torso(k, c, mt(c), rock, mt(rock), gurt, w, lang); kreuz(k, w, kragen_)
def mantel(k, c=T, w=1.05, saum=ROT24, niet=GEL, gurt=SCHW, voll=True):
    """Mianjia: langer Nietenmantel, vorn geknöpft, breiter Saum"""
    torso(k, c, mt(c), c, mt(c), gurt, w, True); lat(k, [(.155 * w, .05), (.151 * w, .085)], saum, 8, s=(1, 1, .82), cap=False, m=mt(saum)); k.box(saum, (0, .33, .079 * w), (.022, .2, .012), b=0, m=mt(saum)); [k.box(niet, (q * .052 * w, y, .077 * w), (.014, .014, .012), b=0) for q in (1, -1) for y in ((.39, .33, .27) if voll else (.36, .29))]
def bergpanzer(k, w=1.06, c=EIS, c2=EIS2):
    """Panzer mit Bergmuster, runder Brustspiegel und Schulterstücke"""
    ringe(k, c, c2, 3, w); lappen(k, c2, 7, w, .1, .004, .225); k.cyl(GEL, (0, .335, .092 * w), .034, .012, 8, 1, (PI / 2, 0, 0)); schulter(k, c)
# ---------- Waffen ----------
def quast(k, b, c=ROT24): k.cone(c, (b[0], b[1] - .075, b[2] - .007), .036, .075, 5)
def qiang(k, H, L=1.05, s=1.): b, a = schaft(k, H, L, -.24, HOL24, .0125); klinge_(k, b, a, [(-.012, -.02), (.012, -.02), (.034 * s, .05 * s), (0, .19 * s), (-.034 * s, .05 * s)], KL, .012); quast(k, b)
def ji(k, H, L=1.0):
    """Hellebarde mit Seitenmond"""
    b, a = schaft(k, H, L, -.24, HOL24, .0135); klinge_(k, b, a, [(-.012, -.04), (.012, -.04), (.014, .02), (.05, .02), (.085, -.03), (.105, .05), (.085, .13), (.05, .075), (.016, .075), (0, .24), (-.016, .075)], KL, .013); quast(k, b)
def guandao(k, H, L=1.05): b, a = schaft(k, H, L, -.3, ROT24, .0145); klinge_(k, b, a, [(-.014, -.03), (.02, -.03), (.04, .03), (.1, .07), (.115, .19), (.06, .32), (.0, .38), (.02, .24), (-.05, .2), (-.01, .13), (-.03, .06)], KL, .016); quast(k, b)
def dadao(k, H, L=.4):
    """Großes Messer: breite Klinge, zur Spitze breiter, Ring am Griff"""
    with k.at(H, 0, 1, .55): k.rod(ROT24, (0, -.09, 0), (0, .05, 0), .015, 5); k.box(GEL, (0, .05, 0), (.07, .02, .03), b=0); plate(k, [(-.018, .065), (.03, .065), (.055, L * .72), (.05, L * .95), (-.02, L * 1.06)], .014, KL); two(k, [(-.01, -.09, 0), (.01, -.09, 0), (.03, -.2, -.02), (-.02, -.2, -.02)], [(0, 1, 2, 3)], T, 't')
def jian(k, H, L=.4): swordw(k, H, L, .034, 0xe6ebef, GEL, .55)
def tigerschild(k, p, ry, r=.14):
    """Rattanschild mit Tigergesicht"""
    with k.at(p, ry): lat(k, [(r, 0), (r * .72, .022), (r * .35, .04), (0, .05)], [STRAW2, T, ORA24], 9, rx=PI / 2); k.add([(math.sin(i / 9 * TAU) * r, math.cos(i / 9 * TAU) * r, 0) for i in range(9)], [tuple(range(9))], tint(STRAW2, .7)); [k.box(WEIS, (q * .038, .03, .044), (.026, .02, .012), b=0) for q in (1, -1)]; k.box(ROT24, (0, -.042, .042), (.06, .02, .012), b=0)
ORA24 = 0xe08a30
def rund24(k, p, ry, r=.12, C=(T, ROT24), n=9): rund(k, p, ry, r, C, GEL, GEL, n, .02, 1.08)
def fahne24(k, H):
    """Dreiecksfahne mit Flammensaum und Sonnenscheibe"""
    x, y, z = mast_(k, H, 1.2, c=HOL24, knauf=KL); quast(k, (x, y + .06, z)); y -= .06; two(k, [(x, y, z), (x, y - .4, z), (x + .24, y - .26, z - .03), (x + .5, y - .17, z)], [(0, 1, 2, 3)], T, 't'); [two(k, [(x + a, y - b, z), (x + a + .1, y - b - e * .035, z), (x + a + .07, y - b + e * .05, z)], [(0, 1, 2)], GEL) for a, b, e in ((.06, .02, 1), (.2, .07, 1), (.34, .115, 1), (.06, .385, -1), (.2, .305, -1), (.34, .235, -1))]; [k.cyl(c, (x + .15, y - .2, z + o), r, .008, 8, 1, (PI / 2, 0, 0)) for c, r, o in ((GEL, .07, -.012), (ROT24, .035, -.02), (GEL, .07, .012), (ROT24, .035, .02))]
def stab24(k, H): x, y, z = stab_(k, H, .6, c=HOL24); licht(k, (x, y + .05, z)); k.cyl(GEL, (x, y - .03, z), .024, .03, 6); k.cyl(JAD, (x, y - .09, z), .021, .045, 5)
def kuerbis(k, H): lat(k, [(.02, -.09), (.045, -.06), (.022, -.02), (.03, .005), (.01, .035)], [0xc98a3a, 0xc98a3a, ROT24, 0xc98a3a], 6, (H[0], H[1], H[2] + .04))
def bombe24(k, H): k.ball(0x3a3f45, (H[0], H[1] - .03, H[2] + .045), .06, 1); k.cyl(ROT24, (H[0], H[1] + .02, H[2] + .045), .024, .02, 6); k.ball(0xffb04a, (H[0], H[1] + .06, H[2] + .05), .022, 0, m='g')
def kocher(k, n=3): k.box(HOL24, (.045, .2, -.115), (.1, .2, .05), (0, 0, -.3), b=0); k.box(T, (.052, .29, -.115), (.108, .03, .058), (0, 0, -.3), b=0, m='t'); [k.box(0xf7f2e6, (.085 + i * .026, .425, -.115), (.014, .055, .012), (0, 0, -.3), b=0) for i in range(n)]
def chukonu(k, H):
    """Repetierarmbrust: hoher Magazinkasten über dem Schaft, Hebel dahinter, Bambusbogen"""
    with k.at((H[0] - .02, H[1] + .03, H[2])):
        k.box(HOL24, (0, -.02, .05), (.04, .045, .36), b=0); k.box(0x8a5a38, (0, .025, .08), (.05, .125, .2), b=0); k.box(T, (0, .06, .08), (.054, .035, .204), b=0, m='t'); k.box(HOL24, (0, .15, .08), (.056, .016, .21), b=0); [k.rod(HOL24, (q * .034, .0, .02), (q * .034, .16, -.09), .009, 3) for q in (1, -1)]; k.rod(LED24, (-.05, .165, -.09), (.05, .165, -.09), .012, 4)
        k.tube(0xb98a3a, [(-.21, .01, .13), (-.11, .015, .2), (0, .015, .22), (.11, .015, .2), (.21, .01, .13)], .014, 4); [k.rod(0xf2ede0, (s * .21, .01, .13), (0, .02, .0), .004, 3) for s in (1, -1)]; k.cone(KL, (0, .015, .24), .013, .05, 4, (PI / 2, 0, 0))
# ---------- Reittier ----------
def ross24(k, c=0x8a5a34, mane=0x2a1d16, lang=False, **kw): pferd(k, c, mane, maehne='kurz', dick=1.03, **kw); decke(k, LANG if lang else SATTEL, .24 if lang else .32, T, GEL, None); zaum(k, ROT24, GEL); k.cone(ROT24, (0, .54, .335), .035, -.12, 5); return SY
V24 = Volk(24, H24,
    bein={'*': lambda k: hose(k, WEIS, SCHW, 1.04), 'worker': lambda k: hose(k, BLA, STRAW2, 1.04), 'worker_1': lambda k: hose(k, KREM, SCHW, 1.04), 'spear_1': lambda k: hose(k, ROT24, SCHW), 'sword': lambda k: hose(k, KREM, SCHW, 1.04, ROT24), 'sword_1': lambda k: hose(k, ROT24, SCHW), 'archer_1': lambda k: hose(k, JAD, SCHW), 'musk': lambda k: hose(k, KREM, SCHW, 1.04, SCHW), 'skirm': lambda k: hose(k, BLA, STRAW2), 'gren': lambda k: hose(k, SCHW, LED24, 1.04), 'keg': lambda k: hose(k, KREM, STRAW2, 1.04)},
    arm={'*': a_(T), 'worker': a_(KREM), 'worker_1': a_(BLA, zier=stulpe(T)), 'scout': a_(ROT24), 'spear': a_(ROT24, zier=stulpe(SCHW)), 'spear_1': a_(T, zier=stulpe(EIS)), 'sword': a_(KREM, zier=stulpe(ROT24)), 'sword_1': a_(T, zier=stulpe(EIS, 1.05)), 'archer': a_(JAD, zier=stulpe(LED24)), 'archer_1': a_(T, zier=stulpe(LED24)), 'xbow': a_(BLA, zier=stulpe(SCHW)), 'healer': a_(WEIS), 'banner': a_(ROT24, zier=stulpe(GEL)), 'knight': a_(T, zier=stulpe(EIS, 1.05)), 'rider': a_(BLA), 'rider_1': a_(T, zier=stulpe(EIS)),
         'gunner': a_(KREM, zier=stulpe(SCHW)), 'musk': a_(ROT24, zier=stulpe(SCHW)), 'skirm': a_(BLA), 'gren': a_(SCHW, None, 1.06, stulpe(LED24, 1.08)), 'keg': a_(KREM, None, 1.06), 'drag': a_(T, zier=stulpe(GEL))},
    rumpf={'*': lambda k: hanfu(k), 'worker': lambda k: (hanfu(k, KREM, KREM, 1., T), schuerze(k, T, .11, .13, .1, .115)), 'worker_1': lambda k: (hanfu(k, BLA, T, 1.02, WEIS, False, T), schuerze(k, KREM, .12, .14, .1, .118)), 'scout': lambda k: hanfu(k, T, T, .98, SCHW), 'spear': lambda k: (hanfu(k, T, T, 1., SCHW, False, ROT24), k.box(WEIS, (0, .33, .083), (.075, .075, .01), b=0), k.box(ROT24, (0, .335, .09), (.04, .04, .008), b=0)), 'spear_1': lambda k: mantel(k, T, 1.03, ROT24),
           'sword': lambda k: (hanfu(k, KREM, T, 1.02, ROT24, False, T), strap(k, 1, T, .036)), 'sword_1': lambda k: (mantel(k, T, 1.03, GEL, GEL, ROT24, False), bergpanzer(k, 1.05)), 'archer': lambda k: hanfu(k, T, JAD, .98, LED24), 'archer_1': lambda k: (mantel(k, T, 1., JAD, GEL, LED24), strap(k, -1, SCHW, .022)), 'xbow': lambda k: (hanfu(k, BLA, T, 1., SCHW), strap(k, 1, T, .036)), 'healer': lambda k: (hanfu(k, WEIS, WEIS, 1.04, JAD, True, T), k.box(T, (0, .15, .118), (.05, .22, .012), (-.12, 0, 0), b=0, m='t')), 'banner': lambda k: (mantel(k, T, 1.04, GEL, GEL, GEL), kragen(k, ROT24, .14, .35, .44, 8, GEL)),
           'knight': lambda k: (mantel(k, T, 1.06, GEL, GEL, ROT24, False), bergpanzer(k, 1.07)), 'rider': lambda k: hanfu(k, T, BLA, 1., SCHW, False, WEIS), 'rider_1': lambda k: (mantel(k, T, 1.03, BLA, EIS), schulter(k, EIS)),
           'gunner': lambda k: (hanfu(k, KREM, T, 1.02, SCHW, False, SCHW), strap(k, 1, LED24, .03), tasche(k, SCHW, -1)), 'musk': lambda k: (hanfu(k, T, T, 1.02, SCHW, True, ROT24), [lat(k, [(.016, 0), (.016, .06)], LED24, 5, (x, .27 - abs(x) * .6, .085), cap=KREM) for x in (-.05, 0, .05)]), 'skirm': lambda k: (hanfu(k, BLA, SCHW, 1., T, False, T), strap(k, 1, LED24, .024)), 'gren': lambda k: (hanfu(k, SCHW, T, 1.05, LED24, False, ROT24), schuerze(k, LED24, .13, .16, .1, .12), tasche(k, LED24, -1)), 'drag': lambda k: (mantel(k, T, 1.02, SCHW, GEL, LED24)), 'keg': lambda k: (hanfu(k, KREM, LED24, 1.05, T, False, SCHW), schuerze(k, LED24, .12, .14, .1, .12))},
    kopf={'*': lambda k: quastenhut(k), 'worker': lambda k: kegelhut(k), 'worker_1': lambda k: netz(k, T, T), 'scout': lambda k: quastenhut(k, ROT24, GEL), 'spear': lambda k: quastenhut(k, SCHW, ROT24, .155), 'spear_1': lambda k: helm24(k, EIS, GEL, T, .07), 'sword': lambda k: netz(k, ROT24, ROT24), 'sword_1': lambda k: helm24(k, EIS, GEL, ROT24, .12), 'archer': lambda k: netz(k, JAD, T), 'archer_1': lambda k: quastenhut(k, JAD, ROT24, .15, .56, T), 'xbow': lambda k: quastenhut(k, BLA, ROT24, .16), 'healer': lambda k: netz(k, SCHW, SCHW), 'banner': lambda k: fluegelhut(k),
          'knight': lambda k: helm24(k, GEL, ROT24, T, .16), 'rider': lambda k: quastenhut(k, T, ROT24, .15), 'rider_1': lambda k: helm24(k, EIS2, EIS, BLA, .09), 'gunner': lambda k: netz(k, T, SCHW), 'musk': lambda k: quastenhut(k, ROT24, ROT24, .165), 'skirm': lambda k: kegelhut(k, 0xb9a05a, .165, T), 'gren': lambda k: helm24(k, EIS2, EIS, SCHW, .05, None), 'drag': lambda k: quastenhut(k, SCHW, ROT24, .14, .56, GEL), 'keg': lambda k: netz(k, ROT24, KREM)},
    ruecken={'*': lambda k: None, 'worker': lambda k: ruecklast(k, STRAW2, (.15, .16, .06), .24), 'archer': lambda k: kocher(k, 3), 'archer_1': lambda k: kocher(k, 4), 'xbow': lambda k: kocher(k, 3), 'sword_1': lambda k: cape(k, ROT24, 'v', .28, .12), 'knight': lambda k: cape(k, ROT24, 'v', .26, .13, flare=1.5), 'banner': lambda k: cape(k, BLA, 'v', .26, .12), 'skirm': lambda k: ruecklast(k, STRAW2, (.13, .1, .05), .27)},
    schild={'*': lambda k, p, ry: rund24(k, p, ry, .1), 'spear': lambda k, p, ry: rund24(k, p, -.35, .12, (T, WEIS)), 'spear_1': lambda k, p, ry: tigerschild(k, p, -.35, .135), 'sword': lambda k, p, ry: tigerschild(k, p, -.35, .145), 'sword_1': lambda k, p, ry: rund24(k, p, -.35, .14, (T, GEL)), 'knight': lambda k, p, ry: rund24(k, p, ry, .115, (T, GEL), 8)},
    speer={'*': qiang, 'spear_1': ji, 'rider_1': lambda k, H: ji(k, H, 1.08)}, klinge={'*': dadao, 'sword_1': lambda k, H: dadao(k, H, .47)}, lanze=guandao,
    bogen=dict(L=.31, wood=0x8a4a2a, tip=T, rec=True), armbrust=xbow, signal=lambda k, H: horn(k, H), stab=stab24, linke={'healer': kuerbis, '*': lambda k, H: None}, fahne=fahne24, bombe=bombe24,
    gewehr={'gunner': dict(L=.52, r=.026, lunte=True, stock=HOL24, metal=0xa8803c), 'musk': dict(L=.72, r=.014, lunte=True, stock=0x8a4a2a), 'skirm': dict(L=.82, r=.012, stock=HOL24), 'drag': dict(L=.42, r=.024, stock=HOL24, metal=0x6d767e)},
    fass=lambda k: (lat(k, [(.06, 0), (.125, .09), (.12, .17), (.06, .22), (.07, .25)], [0xf2efe4, T, 0xf2efe4, BLA], 9, cap=0x2a1c18), funke(k, LUNTE)),
    ross={'*': ross24, 'scout': lambda k: ross24(k, 0xc09a6a), 'rider': lambda k: ross24(k, 0x6a4430), 'rider_1': lambda k: ross24(k, 0x3a2a22, 0x1c1512, sock=0xeee4d0), 'knight': lambda k: ross24(k, 0xe8e0d0, 0x8a7a6a, True), 'drag': lambda k: ross24(k, 0x9a6a40)},
    sitz={'*': (WEIS, SCHW), 'knight': (ROT24, SCHW), 'rider_1': (BLA, SCHW), 'rider': (BLA, SCHW)})
G24 = globals()
# ====================================================================== eigene Einheit: Chu-ko-nu
from eigen import Neu
def u_f24(k): sparsam(figur(Neu(V24, {'*': 'xbow'}, rumpf=lambda k: (mantel(k, T, 1.02, WEIS, GEL, ROT24), strap(k, 1, LED24, .03), [k.box(HOL24, (-.115, .13, .03 - i * .055), (.045, .1, .045), b=0) for i in (0, 1)]), kopf=lambda k: (kegelhut(k, 0x4a4038, .165, T), k.cone(ROT24, (0, .67, 0), .05, .07, 6)), arm=a_(WEIS, zier=stulpe(ROT24)), bein=lambda k: hose(k, ROT24, SCHW), armbrust=chukonu, ruecken=lambda k: kocher(k, 4)), 'xbow'), G24)(k)
def g24(k): fluegelhut(k); glocke(k, [(.1, .553), (.1, .585)], GEL, 8, cap=None); k.box(ROT24, (0, .61, .092), (.04, .045, .012), b=0); SP.hoch(k, [(.074, .62), (.07, .72), (.05, .75), (0, .76)], [SCHW, GEL, T], 8); SP.feder3(k, (T, GEL, T), .16, .74, -.02, 3, .04)
ALL = {n: U(sparsam(figur(V24, r), G24)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f24{'_1' if r.endswith('_1') else ''}"]} | {'u_f24': U(u_f24)} | spaete(V24, g24, EIS, GEL, G24)
