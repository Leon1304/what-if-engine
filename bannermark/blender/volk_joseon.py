# Trachten für Volk 21 Joseon (Korea, 15.–16. Jahrhundert) aus dem Baukasten tracht.py, dazu die eigene Einheit Hwacha (u_f21) und die Truppen der späten Zeit (guard, rep, cuir).
# Weiße Jacke mit überkreuztem Kragen, weite gebundene Hose, Weste in Spielerfarbe, schwarze Filz- und Rosshaarhüte mit Krempe, Helme mit Dreizack und rotem Schweif, Nietenmantel und Schuppenpanzer.
from volk_imm import *
from volk_imm import _neu
from joseon import fratze, stern21, malerei
from sea import spoked, cannon
H21, HA21 = 0xe2b78c, 0x1b1615
WEI, CRE, SCH, FILZ, ROT, BLAU, GELB, GRUN, EIS, EIS2, LED, HOL = 0xf4efe2, 0xe2d6bc, 0x26211f, 0x312a28, 0xb83a2b, 0x34538a, 0xe6b83a, 0x2f7f66, 0x8b949c, 0x69727a, 0x7a5236, 0x6a4a34
# ---------- Kopf ----------
def kopf21(k, bart_=False): head(k, H21, HA21, hairs=True); bart_ and k.cone(HA21, (0, .475, .062), .022, -.07, 4, (.2, 0, 0))
def dutt(k, band=WEI):
    """Haarknoten (Sangtu) mit Stirnband"""
    kopf21(k); k.cyl(HA21, (0, .605, -.02), .022, .035, 6); k.ball(HA21, (0, .655, -.02), .03, 0); band and lat(k, [(.0935, .545), (.0935, .572)], band, 8, (0, 0, -.006), cap=False)
def gat(k, c=SCH, r=.165, h=.1, perlen=GELB, y=.575):
    """Rosshaarhut (Gat): breite flache Krempe, hoher zylindrischer Kopf, Perlenschnur unter dem Kinn"""
    kopf21(k); krempe(k, y, r, c, c, h, .076, tint(c, 1.25)); perlen and [k.tube(perlen, [(q * .08, y - .005, .03), (q * .066, .49, .062), (0, .455, .075)], .0055, 3) for q in (1, -1)]
def filzhut(k, c=FILZ, r=.155, busch_=ROT, feder=None, band=T, y=.562):
    """Heereshut (Jeonrip): Filz mit runder Kappe, Hutband, roter Schweif, für Offiziere Pfauenfeder"""
    kopf21(k); krempe(k, y, r, c, band, .06, .092, tint(c, 1.2), 10, .008); busch_ and (k.ball(GELB, (0, y + .07, 0), .017, 0), two(k, [(-.014, y + .075, 0), (.014, y + .075, 0), (.035, y + .055, -.1), (.02, y - .005, -.15), (-.02, y - .005, -.15), (-.03, y + .055, -.1)], [(0, 1, 2, 5), (5, 2, 3, 4)], busch_)); feder and two(k, [(.05, y + .05, .02), (.085, y + .14, -.02), (.12, y + .2, -.08), (.1, y + .12, -.05)], [(0, 1, 2, 3)], feder, mt(feder))
def helm21(k, c=EIS, zier=GELB, lappen_=T, spitze_=True, niet=True):
    """Helm mit Stirnschirm, Nackenschutz aus genietetem Tuch, Dreizack und rotem Schweif"""
    kopf21(k); glocke(k, [(.101, .545), (.1, .6), (.07, .655), (.02, .685)], [zier, c, c], 8, cap=c); k.box(zier, (0, .553, .1), (.12, .014, .05), (.3, 0, 0), b=0); nackentuch(k, lappen_, .562, .15, .098, .135, .035, 5, .95)
    niet and [k.box(zier, (math.sin(a) * .122, .47, math.cos(a) * .122 - .02), (.014, .014, .014), (0, a, 0), b=0) for a in (1.25, 2.1, 4.18, 5.03)]
    if spitze_: k.rod(zier, (0, .68, -.004), (0, .78, -.004), .008, 4); [k.cone(zier, (q * .022, .765, -.004), .008, .05 if q else .075, 3) for q in (-1, 0, 1)]; k.cone(ROT, (0, .69, -.004), .042, .055, 6)
def strohhut(k, c=STRAW, r=.17): kopf21(k); lat(k, [(r, .545), (.06, .635), (0, .665)], [c, tint(c, .92)], 9); k.add([(math.sin(i / 9 * TAU) * r, .543, math.cos(i / 9 * TAU) * r) for i in range(9)], [tuple(range(9))[::-1]], tint(c, .7))
def tuchmuetze(k, c=T): kopf21(k); glocke(k, [(.095, .55), (.097, .59), (.07, .635), (0, .645)], c, 7); two(k, [(-.02, .6, -.09), (.02, .6, -.09), (.03, .48, -.12), (-.03, .48, -.12)], [(0, 1, 2, 3)], c, mt(c))
# ---------- Rumpf ----------
def jacke(k, c=WEI, rock=None, w=1., gurt=T, lang=False, kragen_=WEI, schleife=None):
    """Jacke mit überkreuztem Kragen und Bindeband"""
    rock = rock or c; torso(k, c, mt(c), rock, mt(rock), gurt, w, lang); z = .077 * w
    for x0, x1, o in ((-.052, .022, .004), (.052, -.03, .007)): two(k, [(x0 - .012, .437, z - .018 + o), (x0 + .012, .437, z - .018 + o), (x1 + .013, .3, z + o), (x1 - .013, .3, z + o)], [(0, 1, 2, 3)], kragen_, mt(kragen_))
    schleife and two(k, [(.02, .31, z + .012), (.036, .31, z + .012), (.046, .2, z + .022), (.022, .2, z + .022)], [(0, 1, 2, 3)], schleife, mt(schleife))
def weste(k, c=T, w=1., saum=None, gurt=ROT, unter=WEI, lang=True):
    """Ärmellose Heeresweste (Kwaeja) über weißer Jacke, vorn offen, langer Schoß"""
    torso(k, c, mt(c), c, mt(c), gurt, w, lang); z = .078 * w; two(k, [(-.022, .425, z - .012), (.022, .425, z - .012), (.014, .25, z + .002), (-.014, .25, z + .002)], [(0, 1, 2, 3)], unter); saum and lat(k, [(.151 * w if lang else .13 * w, .052 if lang else .117), (.149 * w if lang else .129 * w, .075 if lang else .135)], saum, 8, s=(1, 1, .82), cap=False)
def nietenmantel(k, c=T, w=1.06, saum=SCH, niet=GELB, voll=True):
    """Nietenmantel (Dujeonggap): langer Stoffmantel mit eingenieteten Platten, Pelzsaum und Schulterdrachen"""
    torso(k, c, mt(c), c, mt(c), saum, w, True); lat(k, [(.155 * w, .05), (.152 * w, .08)], saum, 8, s=(1, 1, .82), cap=False); [k.box(niet, (x * w, y, .079 * w + (.05 if y < .2 else 0) * .55), (.014, .014, .012), b=0) for x, y in (((-.05, .37), (.05, .37), (-.05, .3), (.05, .3)) if voll else ())]; [k.box(niet, (q * .1 * w, .418, 0), (.05, .018, .05), (0, 0, -q * .45), b=0) for q in ((1, -1) if voll else ())]
def schuppen(k, w=1.05, c=EIS, c2=EIS2): ringe(k, c, c2, 3, w); lappen(k, c2, 7, w, .1, .004, .225)
# ---------- Waffen ----------
def quast(k, b, c=ROT): k.cone(c, (b[0], b[1] - .075, b[2] - .007), .034, .07, 5)
def speer21(k, H, L=1.0, s=1.):
    b, a = schaft(k, H, L, -.24, HOL, .0125); klinge_(k, b, a, [(-.012, -.02), (.012, -.02), (.03 * s, .06 * s), (0, .2 * s), (-.03 * s, .06 * s)], 0xd8dde2, .012); quast(k, b)
def dreizack(k, H, L=.95):
    """Dangpa: Dreizack mit geschwungenen Seitenzinken"""
    b, a = schaft(k, H, L, -.24, HOL, .0135); klinge_(k, b, a, [(-.012, -.03), (.012, -.03), (.014, .02), (.075, .03), (.1, .13), (.062, .075), (.016, .07), (0, .23), (-.016, .07), (-.062, .075), (-.1, .13), (-.075, .03), (-.014, .02)], 0xd8dde2, .012); quast(k, b)
def mondsichel(k, H, L=1.05):
    """Woldo: Glefe mit breiter Mondklinge"""
    b, a = schaft(k, H, L, -.3, ROT, .0145); klinge_(k, b, a, [(-.014, -.03), (.02, -.03), (.03, .03), (.085, .06), (.11, .17), (.075, .29), (.02, .36), (.04, .24), (.022, .14), (-.03, .1), (-.02, .04)], 0xdfe4e8, .016); quast(k, b)
def saebel21(k, H, L=.4): swordw(k, H, L, .036, 0xe2e7eb, GELB, .55, True)
def paengbae(k, p, ry, r=.15): fratze(k, p, r, ry, 0); rund_hinten(k, p, ry, r)
def rund_hinten(k, p, ry, r):
    with k.at(p, ry): k.add([(math.sin(i / 10 * TAU) * r * 1.03, math.cos(i / 10 * TAU) * r * 1.03, -.024) for i in range(10)], [tuple(range(10))], HOL)
def schild21(k, p, ry, r=.12, C=(T, WEI), n=10): rund(k, p, ry, r, C, HOL, GELB, n, .02, 1.1)
def rattan(k, p, ry, r=.135):
    """Geflochtener Rundschild (Deungpae)"""
    with k.at(p, ry): lat(k, [(r, 0), (r * .7, .022), (r * .35, .038), (0, .05)], [STRAW2, T, STRAW2], 9, rx=PI / 2); k.add([(math.sin(i / 9 * TAU) * r, math.cos(i / 9 * TAU) * r, 0) for i in range(9)], [tuple(range(9))], tint(STRAW2, .7))
def fahne21(k, H): x, y, z = mast_(k, H, 1.2, c=HOL, knauf=0xd8dde2); quast(k, (x, y + .06, z)); tuch(k, x, y - .06, z, .42, .5, 'zungen', T, lambda k: stern21(k, (0, .02, 0), .12), ROT)
def stab21(k, H): x, y, z = stab_(k, H, .6, c=HOL); licht(k, (x, y + .05, z)); k.cyl(GELB, (x, y - .03, z), .024, .03, 6); k.cyl(T, (x, y - .09, z), .021, .045, 5, m='t')
def kuerbis(k, H): lat(k, [(.02, -.09), (.045, -.06), (.022, -.02), (.03, .005), (.01, .035)], [0xc98a3a, 0xc98a3a, ROT, 0xc98a3a], 6, (H[0], H[1], H[2] + .04))
def bombe21(k, H): k.ball(0x3a3f45, (H[0], H[1] - .03, H[2] + .045), .058, 1); k.cyl(GELB, (H[0], H[1] + .02, H[2] + .045), .024, .02, 6); k.ball(0xffb04a, (H[0], H[1] + .06, H[2] + .05), .022, 0, m='g')
def langhorn(k, H): k.tube(0xc9a04a, [(H[0], H[1] - .02, H[2]), (H[0], H[1] + .1, H[2] + .1), (H[0], H[1] + .24, H[2] + .24)], [.011, .013, .017], 5); lat(k, [(.017, 0), (.05, .06)], 0xc9a04a, 7, (H[0], H[1] + .23, H[2] + .23), rx=.79, cap=SCH); two(k, [(H[0], H[1] + .09, H[2] + .09), (H[0], H[1] + .2, H[2] + .2), (H[0], H[1] + .08, H[2] + .22), (H[0], H[1] - .02, H[2] + .11)], [(0, 1, 2, 3)], T, 't')
def kocher(k, n=3): k.box(HOL, (.045, .2, -.115), (.1, .2, .05), (0, 0, -.3), b=0); k.box(T, (.052, .29, -.115), (.108, .03, .058), (0, 0, -.3), b=0, m='t'); [k.box(0xf7f2e6, (.085 + i * .026, .425, -.115), (.014, .055, .012), (0, 0, -.3), b=0) for i in range(n)]
# ---------- Reittier ----------
def ross21(k, c=0x8a5a34, mane=0x2a1d16, lang=False, **kw): pferd(k, c, mane, maehne='kurz', dick=1.03, **kw); decke(k, LANG if lang else SATTEL, .24 if lang else .32, T, ROT, None); zaum(k, ROT, GELB); gurt(k, LED, ROT, 5); return SY
V21 = Volk(21, H21,
    bein={'*': lambda k: hose(k, WEI, SCH, 1.06), 'worker': lambda k: hose(k, CRE, STRAW2, 1.06), 'spear_1': lambda k: hose(k, BLAU, SCH), 'sword_1': lambda k: hose(k, BLAU, SCH), 'musk': lambda k: hose(k, WEI, SCH, 1.06, SCH), 'archer_1': lambda k: hose(k, WEI, SCH, 1.06, BLAU), 'gren': lambda k: hose(k, FILZ, SCH, 1.04), 'keg': lambda k: hose(k, CRE, STRAW2, 1.06)},
    arm={'*': a_(WEI), 'worker': a_(CRE), 'worker_1': a_(WEI, zier=stulpe(T)), 'scout': a_(BLAU), 'spear_1': a_(BLAU, zier=stulpe(EIS)), 'sword': a_(ROT, zier=stulpe(SCH)), 'sword_1': a_(T, zier=stulpe(EIS, 1.05)), 'archer': a_(WEI, zier=stulpe(LED)), 'archer_1': a_(BLAU, zier=stulpe(SCH)), 'banner': a_(ROT, zier=stulpe(GELB)), 'knight': a_(T, zier=stulpe(EIS, 1.05)), 'rider': a_(ROT), 'rider_1': a_(BLAU, zier=stulpe(EIS)),
         'gunner': a_(CRE, zier=stulpe(SCH)), 'musk': a_(WEI, zier=stulpe(SCH)), 'skirm': a_(GRUN), 'gren': a_(FILZ, None, 1.06, stulpe(LED, 1.08)), 'keg': a_(CRE, None, 1.06), 'drag': a_(BLAU, zier=stulpe(SCH))},
    rumpf={'*': lambda k: weste(k), 'worker': lambda k: (jacke(k, CRE, CRE, 1., T, False, WEI), schuerze(k, LED, .11, .13, .1, .115)), 'worker_1': lambda k: (jacke(k, WEI, T, 1.02, ROT, False, T), schuerze(k, LED, .12, .14, .1, .118)), 'scout': lambda k: weste(k, T, .98, None, SCH, BLAU, False),
           'spear': lambda k: weste(k, T, 1., SCH, ROT, WEI), 'spear_1': lambda k: (weste(k, T, 1.02, None, SCH, BLAU), schuppen(k, 1.04)), 'sword': lambda k: weste(k, T, 1.02, ROT, SCH, ROT), 'sword_1': lambda k: nietenmantel(k),
           'archer': lambda k: weste(k, T, .98, None, LED, WEI, False), 'archer_1': lambda k: (weste(k, T, 1., SCH, GELB, BLAU), strap(k, -1, SCH, .022)), 'xbow': lambda k: weste(k, T, 1., SCH, LED), 'healer': lambda k: jacke(k, WEI, WEI, 1.04, T, True, T, T), 'banner': lambda k: weste(k, T, 1.04, GELB, GELB, ROT),
           'knight': lambda k: nietenmantel(k, T, 1.07, ROT, GELB, False), 'rider': lambda k: weste(k, T, 1., None, SCH, ROT, False), 'rider_1': lambda k: (weste(k, T, 1.02, None, SCH, BLAU, False), schuppen(k, 1.04)),
           'gunner': lambda k: (jacke(k, CRE, T, 1.03, SCH, False, SCH), strap(k, 1, LED, .03), tasche(k, SCH, -1)), 'musk': lambda k: (weste(k, T, 1.02, SCH, SCH, WEI), tasche(k, LED, -1)), 'skirm': lambda k: weste(k, T, 1., None, LED, GRUN, False), 'gren': lambda k: (weste(k, T, 1.05, None, LED, FILZ, False), tasche(k, LED, -1)), 'drag': lambda k: weste(k, T, 1.02, None, SCH, BLAU, False), 'keg': lambda k: (jacke(k, CRE, T, 1.05, LED, False, WEI), schuerze(k, LED, .13, .15, .1, .12))},
    kopf={'*': lambda k: filzhut(k), 'worker': lambda k: dutt(k, T), 'worker_1': lambda k: strohhut(k), 'scout': lambda k: filzhut(k, FILZ, .15, None, T, ROT), 'spear': lambda k: filzhut(k, FILZ, .15, ROT), 'spear_1': lambda k: helm21(k, EIS, GELB, BLAU, True, False), 'sword': lambda k: filzhut(k, 0x5a2a24, .15, ROT, None, GELB), 'sword_1': lambda k: helm21(k, SCH, GELB, T),
          'archer': lambda k: dutt(k, T), 'archer_1': lambda k: filzhut(k, FILZ, .16, ROT, T, GELB), 'xbow': lambda k: tuchmuetze(k), 'healer': lambda k: gat(k, SCH, .17), 'banner': lambda k: filzhut(k, 0xa8322a, .17, GELB, 0x3f9a8a, GELB), 'knight': lambda k: helm21(k, GELB, ROT, T, True, False), 'rider': lambda k: filzhut(k, FILZ, .15, ROT, None, ROT), 'rider_1': lambda k: helm21(k, EIS, GELB, T, True, False),
          'gunner': lambda k: tuchmuetze(k, SCH), 'musk': lambda k: filzhut(k, FILZ, .16, ROT), 'skirm': lambda k: gat(k, 0x4a3a2c, .15, .075, None), 'gren': lambda k: helm21(k, EIS2, EIS, SCH, False, False), 'drag': lambda k: filzhut(k, FILZ, .15, ROT, T, BLAU), 'keg': lambda k: dutt(k, ROT)},
    ruecken={'*': lambda k: None, 'worker_1': lambda k: ruecklast(k, HOL, (.15, .18, .06), .24), 'archer': lambda k: kocher(k, 3), 'archer_1': lambda k: kocher(k, 4), 'xbow': lambda k: kocher(k, 3), 'knight': lambda k: cape(k, ROT, 'v', .26, .13, flare=1.5), 'banner': lambda k: cape(k, BLAU, 'v', .26, .12), 'sword_1': lambda k: cape(k, ROT, 'v', .28, .12)},
    schild={'*': lambda k, p, ry: schild21(k, p, ry, .1), 'spear': lambda k, p, ry: rattan(k, p, -.35, .13), 'spear_1': lambda k, p, ry: schild21(k, p, -.35, .14, (T, WEI, T, ROT)), 'sword': lambda k, p, ry: rattan(k, p, -.35, .13), 'sword_1': lambda k, p, ry: paengbae(k, p, -.35, .14), 'knight': lambda k, p, ry: schild21(k, p, ry, .115, (T, GELB), 8)},
    speer={'*': speer21, 'spear_1': dreizack, 'rider_1': lambda k, H: dreizack(k, H, 1.05)}, klinge={'*': saebel21, 'sword_1': lambda k, H: saebel21(k, H, .46)}, lanze=mondsichel,
    bogen=dict(L=.31, wood=0x8a5a2a, tip=T, rec=True), armbrust=xbow, signal=langhorn, stab=stab21, linke={'healer': kuerbis, '*': lambda k, H: None}, fahne=fahne21, bombe=bombe21,
    gewehr={'gunner': dict(L=.5, r=.024, lunte=True, stock=HOL, metal=0x8a6a3a), 'musk': dict(L=.7, r=.015, lunte=True, stock=HOL), 'skirm': dict(L=.82, r=.012, stock=HOL), 'drag': dict(L=.44, r=.016, stock=HOL)},
    fass=lambda k: (lat(k, [(.07, 0), (.125, .08), (.12, .16), (.075, .24), (.09, .26)], [0x6b4030, T, 0x8a5640, 0x6b4030], 9, cap=0x2a1c18), funke(k, LUNTE)),
    ross={'scout': lambda k: ross21(k, 0xb98a5a), 'rider': lambda k: ross21(k), 'rider_1': lambda k: ross21(k, 0x3a2a22, 0x1c1512, sock=0xeee4d0), 'knight': lambda k: (ross21(k, 0xe8e0d0, 0x8a7a6a, True), rossstirn(k, EIS))[0], 'drag': lambda k: ross21(k, 0x6a4430)},
    sitz={'*': (WEI, SCH), 'knight': (BLAU, SCH), 'rider_1': (BLAU, SCH)})
ALL = alle(V21)
# ====================================================================== eigene Einheit: Hwacha
def u_f21(k):
    """Raketenwagen: zwei hohe Speichenräder, Deichselholme nach hinten, gekippter Kasten (Teil ram, Drehpunkt Achse) mit 6 × 9 Rohren voller Feuerpfeile, Tuch in Spielerfarbe an den Seiten"""
    k.ao = .32
    for s in (1, -1): k.beam(HOL, (s * .22, .3, .34), (s * .2, .22, -.78), .055, .06, 0); k.rod(LEA2, (s * .2, .222, -.78), (s * .2, .215, -.88), .02, 5); k.beam(HOL, (s * .2, .22, -.42), (s * .22, .0, -.5), .045, .045, 0); k.box(IRON, (s * .22, .285, .1), (.065, .04, .12), b=0)
    k.rod(IRON, (-.37, .29, .1), (.37, .29, .1), .024, 6); [k.box(HOL, (0, .245, z), (.42, .045, .06), b=0) for z in (.3, -.25, -.6)]; k.box(0x4f3626, (0, .27, -.45), (.34, .1, .2), b=.01); [k.rod(ROPE, (x, .38, -.52), (x, .38, -.38), .014, 4) for x in (-.09, 0, .09)]
    with k.part('ram', (0, .33, .1)), k.at((0, .0, 0), 0, 1, -.36):
        [k.box(HOL, (s * .2, .0, -.02), (.05, .13, .3), b=0) for s in (1, -1)]; k.box(0x7a5238, (0, .1, -.05), (.52, .4, .34), b=.014); [k.box(IRON, (0, y, -.05), (.532, .022, .352), b=0) for y in (.115, .465)]; [k.box(0x5a3a28, (s * .255, .1, -.05), (.022, .41, .35), b=0) for s in (1, -1)]
        for s in (1, -1): two(k, [(s * .272, .44, -.2), (s * .272, .44, .1), (s * .275, .2, .08), (s * .275, .13, -.05), (s * .275, .2, -.18)], [(0, 1, 2, 3, 4)], T, 't')
        k.box(T, (0, .5, -.05), (.4, .012, .3), b=0, m='t'); k.box(0x2a211b, (0, .135, .121), (.47, .32, .004), b=0)
        for j in range(6):
            for i in range(9): x, y = -.208 + i * .052, .16 + j * .054; z = .125; k.add([(x - .012, y - .008, z), (x + .012, y - .008, z), (x, y + .013, z), (x, y, z + .062)], [(0, 1, 3), (1, 2, 3), (2, 0, 3)], 0xd4d9de if (i + j) % 2 else 0xc2c9d0, jit=.02)
        for i in range(9): k.rod(ROT, (-.208 + i * .052, .43, .124), (-.208 + i * .052, .43, .15), .013, 4)
    mast(k, (-.17, .29, -.62), .78, .34, .24); [spoked(k, i, (s * .345, .29, .1), .29, .05, 12, HOL, 6) for i, s in enumerate((1, -1))]
ALL |= {'u_f21': U(u_f21)}
# ====================================================================== späte Zeit
def g21(k): helm21(k, SCH, GELB, T, False, True); SP.hoch(k, [(.07, .655), (.05, .73), (.02, .78), (0, .785)], [GELB, SCH, GELB], 8); busch(k, (0, .78, -.004), .13, .05, ROT); k.box(GELB, (0, .6, .096), (.045, .05, .01), b=0)
GARDE[21] = g21; BLANK[21] = EIS; RIEMEN[21] = WEI
ALL |= {f'u_{u}_f21': U(figur(Spaet2(V21, u), SP.BASIS[u][0])) for u in SP.BASIS}
