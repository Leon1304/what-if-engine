# Trachten für Volk 44 Vietnamesen (Đại Việt, Trần- und Lê-Zeit) aus dem Baukasten tracht.py, dazu die eigene Einheit Nỏ-Schütze (u_f44) und die Truppen der späten Zeit (guard, rep, cuir).
# Spitzer Kegelhut (Nón lá) mit Kinnband, kleiner Soldatenhut aus Bambus mit Messingspitze (Nón dấu), gewickelte Kopftücher, braune und indigoblaue Baumwolle mit langer Schärpe,
# rot und schwarz lackierte Lamellenpanzer mit Goldrand, Helme mit Flammenflügeln, Rattanschilde mit Bronzetrommelstern, quadratische Fünffarbenfahne mit gezacktem Rand.
from volk_imm import *
from sea import cannon
from neuvolk import spaete, sparsam
H44, HA44 = 0xd9a87a, 0x17120f
BRA, BRA2, CHAM, KRE, WEI, SCH, LACK, LACK2, GOLD4, GRU, BRON, MESS, EIS, EIS2, LED, BAM, BAM2, STRO, STR2, EHOLZ, ZINN = 0x7d4a2e, 0x5a3422, 0x34476e, 0xe6d6b2, 0xf1ebdc, 0x241d1c, 0x9a2b20, 0x5c1a16, 0xe2ae3c, 0x4c7a4a, 0x8f7a44, 0xd9a94a, 0x9aa3a8, 0x656d74, 0x6e4a30, 0x9aa552, 0xc9b26a, 0xecdca4, 0xc9b274, 0x4a2c20, 0xc4392a
KL = 0xdce1e6
# ---------- Kopf ----------
def kopf44(k, bart_=False): head(k, H44, HA44, hairs=True); bart_ and k.cone(HA44, (0, .475, .062), .02, -.1, 4, (.2, 0, 0))
def nonla(k, c=STRO, r=.185, band=T, y=.548, h=.235):
    """Nón lá: gerader spitzer Kegel aus Palmblatt, Reifen, breites Kinnband in Spielerfarbe"""
    kopf44(k); q = lambda t: (r * (1 - t), y + h * t); lat(k, [q(0), q(.34), q(.4), q(.96)], [c, tint(c, .74), tint(c, 1.04)], 9, cap=tint(c, .8)); k.add([(math.sin(i / 9 * TAU) * r, y - .002, math.cos(i / 9 * TAU) * r) for i in range(9)], [tuple(range(9))[::-1]], tint(c, .62))
    band and [two(k, [(s * .1, y + .01, .03), (s * .1, y + .01, -.012), (s * .04, .462, .035), (s * .03, .462, .062)], [(0, 1, 2, 3)], band, mt(band)) for s in (1, -1)]
def khan(k, c=T, c2=None, enden=True, h=0.):
    """Khăn: gewickeltes Kopftuch mit Wulst, Knoten seitlich mit zwei Zipfeln"""
    kopf44(k); m = mt(c); glocke(k, [(.099, .55), (.106, .58), (.09, .618 + h), (.05, .634 + h)], [c, c2 or c, c], 8, cap=HA44, m=m if not c2 else None)
    enden and (k.ball(c, (.088, .575, -.045), .026, 0, m=m), [two(k, [(.09, .578, -.05), (.1, .562, -.075), (.115 + a, .485, -.12 - a), (.095 + a, .478, -.105 - a)], [(0, 1, 2, 3)], c, m) for a in (0, .035)])
def dutt(k, band=T):
    """Haarknoten mit Stirnband"""
    kopf44(k); lat(k, [(.0955, .548), (.0955, .582)], band, 8, (0, 0, -.006), cap=False, m=mt(band)); k.ball(HA44, (0, .635, -.045), .036, 0); k.rod(MESS, (-.05, .645, -.045), (.05, .632, -.045), .006, 3)
def nondau(k, c=BAM2, r=.135, spitze=MESS, feder=ZINN, rand=T, y=.556):
    """Nón dấu: flacher Soldatenhut aus Bambusgeflecht mit Messingspitze, Federbusch, Kinnband"""
    kopf44(k); lat(k, [(r, y), (r * .97, y + .022), (.052, y + .075), (.02, y + .088)], [rand, c, spitze], 9, cap=spitze, m=None); k.add([(math.sin(i / 9 * TAU) * r, y - .002, math.cos(i / 9 * TAU) * r) for i in range(9)], [tuple(range(9))[::-1]], tint(c, .6)); k.cone(spitze, (0, y + .085, 0), .018, .055, 5)
    feder and two(k, [(0, y + .11, -.005), (0, y + .2, -.05), (0, y + .19, -.13), (0, y + .1, -.15), (0, y + .13, -.075)], [(0, 1, 2, 3, 4)], feder, mt(feder))
def helm44(k, c=LACK, zier=GOLD4, tuch_=T, fluegel=True, busch_=None, hoch=.08):
    """Lackhelm der Trần: runde Glocke mit Goldreif, Flammenflügel an den Schläfen, Dorn, Nackenschutz"""
    kopf44(k); glocke(k, [(.104, .545), (.106, .572), (.098, .612), (.066, .656), (.022, .684)], [zier, c, c, c], 8, cap=c); k.cone(zier, (0, .68, -.004), .024, hoch, 5); nackentuch(k, tuch_, .562, .15, .1, .137, .035, 5, .95); k.box(zier, (0, .588, .1), (.04, .05, .014), (-.2, 0, 0), b=0)
    fluegel and [two(k, [(s * .098, .56, .03), (s * .102, .565, -.05), (s * .15, .66, -.09), (s * .124, .635, -.03), (s * .14, .7, -.02), (s * .108, .62, .02)], [(0, 1, 3, 5), (1, 2, 3), (3, 4, 5)], zier) for s in (1, -1)]
    busch_ and k.cone(busch_, (0, .7, -.004), .046, .085, 6, m=mt(busch_))
def beamte(k, c=SCH):
    """Khăn vấn der Gelehrten: hoher gefältelter Reif, dahinter Haarknoten"""
    kopf44(k, True); glocke(k, [(.1, .552), (.112, .572), (.112, .596), (.1, .612)], [c, tint(c, 1.5), c], 9, cap=HA44); k.ball(HA44, (0, .625, -.03), .038, 0); k.box(MESS, (0, .582, .108), (.034, .034, .01), b=0)
# ---------- Rumpf ----------
def ausschnitt(k, w, c=WEI): two(k, [(-.03, .438, .066 * w), (.03, .438, .066 * w), (0, .36, .0815 * w)], [(0, 1, 2)], c, mt(c))
def aoba(k, c=T, rock=None, w=1., gurt=T, kante=None, lang=False, innen=WEI):
    """Kragenlose Jacke mit V-Ausschnitt, geknoteter Schärpe mit langen Enden"""
    rock = rock or c; torso(k, c, mt(c), rock, mt(rock), gurt, w, lang); ausschnitt(k, w, innen); schaerpe(k, gurt, w); kante and lat(k, [(.1465 * w, .118), (.1425 * w, .142)], kante, 8, s=(1, 1, .82), cap=False, m=mt(kante))
def schaerpe(k, c=T, w=1.): [two(k, [(x - .017, .225, .108 * w), (x + .017, .225, .108 * w), (x + .022 + a, .225 - l, .135 * w), (x - .012 + a, .225 - l, .135 * w)], [(0, 1, 2, 3)], c, mt(c)) for x, a, l in ((-.052, -.014, .15), (-.026, .008, .12))]
def khoa(k, c=H44, rock=T, w=.98, gurt=LACK):
    """Nackter Oberkörper mit blauer Tätowierung („Sát Thát“) und Lendentuch"""
    torso(k, c, mt(c), rock, mt(rock), gurt, w, False); schaerpe(k, gurt, w); [two(k, [(x, .4, z), (x + .016, .4, z), (x + .016, .29, z + .006), (x, .29, z + .006)], [(0, 1, 2, 3)], 0x35506e) for x, z in ((-.052, .078), (.036, .078))]; [k.box(0x35506e, (0, y, .0815 * w + .002), (.05, .011, .006), b=0) for y in (.375, .33)]
def tupanzer(k, c=LACK, c2=SCH, w=1.05, rock=T, zier=GOLD4, voll=True, gurt=SCH, lap=None):
    """Lackierter Lamellenpanzer: Reihen in Rot und Schwarz, Goldspiegel, Schulterlappen, darunter der Rock in Spielerfarbe"""
    torso(k, T, 't', rock, mt(rock), gurt, w * .98, False); ringe(k, c, c2, 3, w); lappen(k, lap or c, 6, w, .085, .004, .225); voll and k.cyl(zier, (0, .335, .091 * w), .033, .012, 8, 1, (PI / 2, 0, 0)); lat(k, [(.147 * w, .118), (.143 * w, .14)], zier, 8, s=(1, 1, .82), cap=False)
def lackschulter(k, c=LACK, zier=GOLD4): [k.add([(s * .06, .442, -.055), (s * .06, .442, .055), (s * .17, .412, .07), (s * .17, .412, -.07), (s * .192, .34, .066), (s * .192, .34, -.066)], [(0, 1, 2, 3)[::s], (3, 2, 4, 5)[::s], (3, 2, 1, 0)[::s], (5, 4, 2, 3)[::s]], c, mt(c)) or k.beam(zier, (s * .194, .34, -.068), (s * .194, .34, .068), .012, .016, 0) for s in (1, -1)]
# ---------- Waffen ----------
def quast(k, b, c=ZINN): k.cone(c, (b[0], b[1] - .075, b[2] - .007), .034, .075, 5, m=mt(c))
def giao(k, H, L=1.04, c=BAM2, s=1., q=ZINN): b, a = schaft(k, H, L, -.24, c, .0135); klinge_(k, b, a, [(-.01, -.03), (.01, -.03), (.03 * s, .05), (.022 * s, .12), (0, .22 * s), (-.022 * s, .12), (-.03 * s, .05)], KL, .012); q and quast(k, b, q)
def dinhba(k, H, L=.98):
    """Đinh ba: Dreizack"""
    b, a = schaft(k, H, L, -.24, EHOLZ, .0135); klinge_(k, b, a, [(-.012, -.02), (.012, -.02), (.014, .03), (.06, .035), (.074, .16), (.052, .075), (.014, .07), (0, .23), (-.014, .07), (-.052, .075), (-.074, .16), (-.06, .035), (-.014, .03)], KL, .013); quast(k, b, T)
def truongdao(k, H, L=.92): b, a = schaft(k, H, L, -.3, EHOLZ, .0145); klinge_(k, b, a, [(-.014, -.04), (.02, -.04), (.034, .06), (.062, .2), (.078, .33), (.03, .27), (-.012, .1)], KL, .015); k.cyl(MESS, (b[0], b[1] - .05, b[2] - .005), .03, .02, 6); quast(k, (b[0], b[1] - .05, b[2]), T)
def dao44(k, H, L=.42, griff=LACK):
    """Đao: leicht gebogenes einschneidiges Schwert mit langem Griff und Stichblatt"""
    with k.at(H, 0, 1, .55): k.rod(griff, (0, -.1, 0), (0, .05, 0), .0145, 5); k.cyl(MESS, (0, .05, 0), .034, .012, 6); plate(k, [(-.013, .06), (.016, .06), (.022, L * .5), (.05, L * .98), (.02, L * .92), (-.008, L * .5)], .012, KL)
def dolch(k, H): dao44(k, H, .24)
def sternschild(k, p, ry, r=.13, c=T, stern=MESS, rand=STR2, n=8):
    """Rattanschild (mộc) mit dem Stern der Đông-Sơn-Trommel"""
    rund(k, p, ry, r, (c,), rand, None, n, .024, 1.12)
    with k.at(p, ry): two(k, [(math.sin(i / 12 * TAU) * r * (.62 if i % 2 == 0 else .24), math.cos(i / 12 * TAU) * r * (.62 if i % 2 == 0 else .24), .0275) for i in range(12)], [tuple(range(12))], stern)
def langschild(k, p, ry, w=.1, h=.19):
    """Hoher Setzschild aus Bambus, oben geschwungen, mit Tigerfratze"""
    form(k, p, ry, [(-w, h * .8), (-w, -h), (w, -h), (w, h * .8), (w * .5, h * .92), (0, h * 1.1), (-w * .5, h * .92)], T, STR2, 1.09, .024, STR2)
    with k.at(p, ry): [k.box(WEI, (s * .035, .045, .026), (.03, .022, .014), b=0) for s in (1, -1)]; k.box(ZINN, (0, -.035, .024), (.075, .028, .014), b=0); [k.cone(WEI, (s * .024, -.03, .036), .009, -.03, 3) for s in (1, -1)]
def fahne44(k, H):
    """Cờ ngũ sắc: quadratische Fahne mit ineinander liegenden Feldern und gezacktem Rand"""
    x, y, z = mast_(k, H, 1.2, c=BAM, knauf=MESS); y -= .05; w, h = .42, .4; two(k, [(x, y, z), (x, y - h, z), (x + w, y - h - .02, z - .02), (x + w, y - .02, z - .02)], [(0, 1, 2, 3)], T, 't')
    for a, b, c, o in ((.1, .1, GOLD4, .008), (.155, .15, ZINN, .013)):
        for e in (1, -1): k.add([(x + a, y - b, z - .006 + e * o), (x + a, y - h + b - .004, z - .006 + e * o), (x + w - a, y - h + b - .016, z - .014 + e * o), (x + w - a, y - b - .016, z - .014 + e * o)], [(0, 1, 2, 3)[::e]], c)
    n = 4; [two(k, [(x + .02 + (w - .02) * i / n, y - .01 * i / n, z - .02 * i / n), (x + .02 + (w - .02) * (i + 1) / n, y - .01 * (i + 1) / n, z - .02 * i / n), (x + .02 + (w - .02) * (i + .5) / n, y + .055, z)], [(0, 1, 2)], GOLD4 if i % 2 else ZINN) or two(k, [(x + .02 + (w - .02) * i / n, y - h, z - .02 * i / n), (x + .02 + (w - .02) * (i + 1) / n, y - h - .01, z - .02 * i / n), (x + .02 + (w - .02) * (i + .5) / n, y - h - .065, z)], [(0, 1, 2)], ZINN if i % 2 else GOLD4) for i in range(n)]
    [two(k, [(x + w, y - .02 - h * i / n, z - .02), (x + w, y - .02 - h * (i + 1) / n, z - .02), (x + w + .06, y - .02 - h * (i + .5) / n, z - .02)], [(0, 1, 2)], ZINN if i % 2 else GOLD4) for i in range(n)]
def stab44(k, H): x, y, z = stab_(k, H, .6, c=BAM, r=.016); licht(k, (x, y + .05, z)); [two(k, [(x, y - .03, z), (x + s * .07, y + .01, z), (x + s * .085, y + .05, z), (x + s * .03, y + .0, z)], [(0, 1, 2, 3)], 0xf0b9c4) for s in (1, -1)]; k.cyl(T, (x, y - .09, z), .024, .045, 5, m='t')
def kraut(k, H): korb_(k, (H[0], H[1] - .05, H[2] + .045), .055, .06); [k.cone(c, (H[0] + a, H[1] + .0, H[2] + .045 + b), .024, .07, 4) for a, b, c in ((-.02, 0, 0x6f9a48), (.022, .01, 0x8fb45a), (0, -.02, 0xe07aa0))]
def korb_(k, p, r, h, c=STR2): lat(k, [(r * .75, 0), (r, h)], c, 7, p, cap=tint(c, .7))
def topf44(k, H): lat(k, [(.03, -.075), (.06, -.04), (.056, -.005), (.03, .015), (.036, .026)], [BRA, LACK, BRA, BRA2], 7, (H[0], H[1], H[2] + .05), cap=0x2a1c18); k.ball(0xffb04a, (H[0], H[1] + .045, H[2] + .05), .022, 0, m='g')
def koecher(k, n=3, c=BAM2): k.rod(c, (-.01, .17, -.115), (.085, .4, -.115), .036, 6); k.rod(T, (.038, .285, -.115), (.056, .33, -.115), .0385, 6, m='t'); [k.box(0xf7f2e6, (.092 + i * .02 - .02, .45, -.115 - .012 * (i % 2)), (.013, .075, .01), (0, 0, -.35), b=0) for i in range(n)]
def no44(k, H):
    """Nỏ: breiter Bogen aus Maulbeerholz quer auf langem Schaft, zwei Bolzen nebeneinander in der Rinne, Abzug aus Bronze"""
    with k.at((H[0] - .02, H[1] + .03, H[2])):
        k.box(EHOLZ, (0, -.004, .03), (.05, .042, .44), b=0); k.box(LACK, (0, -.002, -.17), (.054, .06, .07), b=0); k.box(T, (0, .0, .16), (.056, .05, .06), b=0, m='t'); k.box(BRON, (0, -.045, -.03), (.014, .045, .03), (.3, 0, 0), b=0); k.box(BRON, (0, .03, -.05), (.03, .024, .036), b=0)
        k.tube(0x9a5a30, [(-.27, .012, .1), (-.15, .016, .185), (0, .016, .215), (.15, .016, .185), (.27, .012, .1)], [.01, .017, .02, .017, .01], 4); [k.cone(T, (s * .272, .012, .096), .018, .03, 4, (0, 0, -s * PI / 2), m='t') for s in (1, -1)]; [k.rod(0xf2ede0, (s * .268, .014, .102), (0, .028, -.045), .0042, 3) for s in (1, -1)]
        for s in (1, -1): k.rod(BAM2, (s * .014, .028, -.03), (s * .018, .028, .26), .0062, 3); k.cone(KL, (s * .018, .028, .255), .015, .055, 4, (PI / 2, 0, 0)); two(k, [(s * .014, .03, -.03), (s * .014, .056, -.03), (s * .015, .03, .03)], [(0, 1, 2)], ZINN)
# ---------- Reittier ----------
def ross44(k, c=0x8a5a34, mane=0x2a1d16, lang=False, saum=GOLD4, **kw): pferd(k, c, mane, maehne='kurz', dick=1.02, **kw); decke(k, LANG if lang else SATTEL, .25 if lang else .33, T, saum, None); zaum(k, LACK, MESS); k.cone(ZINN, (0, .52, .33), .034, -.11, 5); return SY
V44 = Volk(44, H44,
    bein={'*': lambda k: hose(k, KRE, H44, 1.02), 'worker': lambda k: barfuss(k, H44, None, BRA), 'worker_1': lambda k: hose(k, SCH, H44, 1.04), 'scout': lambda k: hose(k, CHAM, SCH), 'spear': lambda k: hose(k, KRE, H44, 1., BRA), 'spear_1': lambda k: hose(k, LACK2, SCH), 'sword': lambda k: barfuss(k, H44, STR2, LACK), 'sword_1': lambda k: hose(k, SCH, SCH, 1.02, LACK), 'archer': lambda k: barfuss(k, H44, STR2, T), 'archer_1': lambda k: hose(k, GRU, SCH), 'xbow': lambda k: hose(k, BRA2, H44, 1.), 'healer': lambda k: hose(k, WEI, SCH), 'banner': lambda k: hose(k, WEI, SCH, 1.04),
          'gunner': lambda k: hose(k, CHAM, STR2, 1.02), 'musk': lambda k: hose(k, WEI, SCH, 1.02, LACK), 'skirm': lambda k: barfuss(k, H44, STR2, BAM), 'gren': lambda k: hose(k, SCH, LED, 1.05), 'keg': lambda k: hose(k, BRA2, STR2, 1.04)},
    arm={'*': a_(T), 'worker': a_(BRA), 'worker_1': a_(KRE, zier=stulpe(T)), 'scout': a_(CHAM), 'spear': a_(BRA, zier=stulpe(T)), 'spear_1': a_(T, zier=stulpe(LACK, 1.06)), 'sword': a_(H44, zier=oberarm(LACK)), 'sword_1': a_(T, None, 1.04, stulpe(LACK, 1.08)), 'archer': a_(CHAM, zier=stulpe(LED)), 'archer_1': a_(T, zier=stulpe(SCH)), 'xbow': a_(BRA2, zier=stulpe(T)), 'healer': a_(WEI), 'banner': a_(T, zier=stulpe(GOLD4)), 'knight': a_(LACK, zier=stulpe(GOLD4, 1.05)), 'rider': a_(KRE, zier=stulpe(LED)), 'rider_1': a_(T, zier=stulpe(LACK)),
         'gunner': a_(CHAM, zier=stulpe(T)), 'musk': a_(T, zier=stulpe(LACK)), 'skirm': a_(H44, zier=oberarm(T)), 'gren': a_(LACK2, None, 1.06, stulpe(LED, 1.08)), 'keg': a_(H44, None, 1.05), 'drag': a_(T, zier=stulpe(GOLD4))},
    rumpf={'*': lambda k: aoba(k, T, None, 1., LACK), 'worker': lambda k: (aoba(k, BRA, T, .98, T, None, False, H44)), 'worker_1': lambda k: (aoba(k, KRE, T, 1.02, BRA, KRE, False, T), schuerze(k, BRA, .1, .13, .1, .118)), 'scout': lambda k: (aoba(k, CHAM, T, .97, T, GOLD4), strap(k, 1, LED, .022)), 'spear': lambda k: (aoba(k, T, BRA, 1., LACK, T), strap(k, -1, LACK, .03)), 'spear_1': lambda k: tupanzer(k, LACK, SCH, 1.03, T, GOLD4, False, SCH, T),
           'sword': lambda k: khoa(k), 'sword_1': lambda k: (tupanzer(k, LACK, LACK2, 1.05), lackschulter(k, LACK)), 'archer': lambda k: (aoba(k, CHAM, T, .97, T, None, False, H44), strap(k, 1, T, .034)), 'archer_1': lambda k: (aoba(k, T, GRU, 1., GOLD4, T), ringe(k, GRU, SCH, 2, 1.03), strap(k, -1, SCH, .02)), 'xbow': lambda k: (aoba(k, BRA2, T, 1., T, None, False, H44), strap(k, 1, T, .03)), 'healer': lambda k: (aoba(k, WEI, WEI, 1.04, T, T, True, T)), 'banner': lambda k: (aoba(k, T, T, 1.04, GOLD4, GOLD4, True, WEI), kragen(k, GOLD4, .13, .37, .44, 7)),
           'knight': lambda k: (tupanzer(k, LACK, GOLD4, 1.05), lackschulter(k, LACK)), 'rider': lambda k: (aoba(k, T, KRE, 1., LACK, T), strap(k, -1, LED, .024)), 'rider_1': lambda k: tupanzer(k, SCH, LACK, 1.03, lap=T),
           'gunner': lambda k: (aoba(k, CHAM, T, 1.02, T, GOLD4), strap(k, 1, LED, .028), tasche(k, LED, -1)), 'musk': lambda k: (aoba(k, T, T, 1.02, WEI, LACK, True), strap(k, 1, WEI, .024), tasche(k, LED, -1)), 'skirm': lambda k: (khoa(k, H44, T, .97, T), strap(k, 1, LED, .022)), 'gren': lambda k: (aoba(k, T, T, 1.05, LED, GOLD4), schuerze(k, LED, .1, .13, .1, .122), tasche(k, LED, -1)), 'drag': lambda k: (aoba(k, T, SCH, 1.02, LACK, GOLD4), ringe(k, SCH, LACK, 2, 1.05)), 'keg': lambda k: (khoa(k, H44, T, 1.05, BRA2), schuerze(k, LED, .11, .14, .1, .128))},
    kopf={'*': lambda k: nondau(k), 'worker': lambda k: nonla(k), 'worker_1': lambda k: khan(k, T), 'scout': lambda k: khan(k, T, None, True, .012), 'spear': lambda k: nondau(k), 'spear_1': lambda k: helm44(k, SCH, LACK, T, False), 'sword': lambda k: dutt(k, LACK), 'sword_1': lambda k: helm44(k, LACK, GOLD4, T), 'archer': lambda k: khan(k, CHAM), 'archer_1': lambda k: nondau(k, GRU, .14, MESS, T, GOLD4), 'xbow': lambda k: nonla(k, STR2, .17), 'healer': lambda k: nonla(k, WEI, .19), 'banner': lambda k: beamte(k),
          'knight': lambda k: helm44(k, GOLD4, LACK, T, True, T), 'rider': lambda k: nondau(k, STR2, .14, MESS, T, LACK), 'rider_1': lambda k: helm44(k, SCH, GOLD4, LACK, False, ZINN), 'gunner': lambda k: khan(k, T, WEI), 'musk': lambda k: nondau(k, LACK, .145, MESS, WEI, GOLD4), 'skirm': lambda k: dutt(k, T), 'gren': lambda k: helm44(k, SCH, MESS, LACK2, False), 'drag': lambda k: nondau(k, SCH, .14, MESS, ZINN, GOLD4), 'keg': lambda k: khan(k, T)},
    ruecken={'*': lambda k: None, 'worker': lambda k: (korb_(k, (0, .15, -.15), .075, .17), k.ball(0x8fb45a, (0, .325, -.15), (.065, .03, .065), 0, .2)), 'archer': lambda k: koecher(k), 'archer_1': lambda k: koecher(k, 3, LACK), 'xbow': lambda k: koecher(k), 'sword_1': lambda k: cape(k, T, 't', .27, .12), 'knight': lambda k: cape(k, T, 't', .26, .13, flare=1.5), 'banner': lambda k: cape(k, LACK, 'v', .27, .12), 'skirm': lambda k: ruecklast(k, BAM2, (.13, .09, .05), .27)},
    schild={'*': lambda k, p, ry: sternschild(k, p, ry, .105), 'spear': lambda k, p, ry: sternschild(k, p, -.35, .125), 'spear_1': lambda k, p, ry: langschild(k, p, -.35), 'sword': lambda k, p, ry: sternschild(k, p, -.35, .13, LACK, T, STR2), 'sword_1': lambda k, p, ry: sternschild(k, p, -.35, .142, T, GOLD4, LACK), 'knight': lambda k, p, ry: sternschild(k, p, ry, .115, LACK, GOLD4, GOLD4)},
    speer={'*': giao, 'spear_1': dinhba, 'rider_1': lambda k, H: giao(k, H, 1.16, EHOLZ, 1.15, T)}, klinge={'*': dao44, 'sword_1': lambda k, H: dao44(k, H, .5, SCH)}, lanze=truongdao,
    bogen=dict(L=.33, wood=0xa8843e, tip=T, rec=False), armbrust=no44, signal=lambda k, H: horn(k, H), stab=stab44, linke={'healer': kraut, '*': lambda k, H: None}, fahne=fahne44, bombe=topf44,
    gewehr={'gunner': dict(L=.46, r=.027, lunte=True, stock=EHOLZ, metal=BRON), 'musk': dict(L=.76, r=.013, lunte=True, stock=LACK2, metal=0x7c838a), 'skirm': dict(L=.84, r=.012, stock=EHOLZ), 'drag': dict(L=.42, r=.023, stock=LACK2, metal=BRON)},
    fass=lambda k: (lat(k, [(.07, 0), (.118, .07), (.126, .15), (.09, .22), (.06, .235), (.075, .26)], [BRA, T, BRA, BRA2, BRA], 9, cap=0x2a1c18), funke(k, LUNTE)),
    ross={'*': ross44, 'scout': lambda k: ross44(k, 0xb98a5a), 'rider': lambda k: ross44(k, 0x6a4430, saum=LACK), 'rider_1': lambda k: ross44(k, 0x33261f, 0x17110e, sock=0xeee4d0), 'knight': lambda k: ross44(k, 0xe8e0d0, 0x8a7a6a, True), 'drag': lambda k: ross44(k, 0x9a6a40)},
    sitz={'*': (KRE, SCH), 'scout': (CHAM, SCH), 'knight': (SCH, LACK), 'rider_1': (LACK2, SCH), 'drag': (SCH, LED)})
G44 = globals()
# ====================================================================== eigene Einheit: Nỏ-Schütze
from eigen import Neu
def u_f44(k):
    sparsam(figur(Neu(V44, {'*': 'xbow'}, rumpf=lambda k: (aoba(k, T, T, 1.02, LACK, GOLD4), [k.box(LACK if i % 2 else SCH, (0, .275 + i * .045, .085), (.15 - .012 * i, .04, .02), b=0) for i in range(3)], strap(k, 1, LED, .026), dolchseite(k)), kopf=lambda k: nonla(k, STRO, .195, T, .55, .25), arm=a_(T, zier=stulpe(LACK, 1.06)), bein=lambda k: hose(k, BRA2, H44, 1.03, T), armbrust=no44, ruecken=lambda k: (koecher(k, 4, LACK), k.rod(BAM2, (-.08, .2, -.12), (-.1, .42, -.12), .03, 5))), 'xbow'), G44)(k)
def dolchseite(k): k.rod(LACK, (-.135, .24, .03), (-.15, .08, -.05), .014, 4); k.rod(MESS, (-.135, .24, .03), (-.128, .3, .06), .012, 4)      # Kurzmesser am Gurt für den Nahkampf
def g44(k):
    """Gardehut: hoher Lackhut der Palastwache (Nón chóp) mit Goldreifen, Spitze und Federn"""
    kopf44(k); lat(k, [(.165, .55), (.158, .57), (.066, .632), (.04, .72), (.012, .75)], [GOLD4, LACK, T, GOLD4], 9, cap=GOLD4, m=None); k.add([(math.sin(i / 9 * TAU) * .165, .548, math.cos(i / 9 * TAU) * .165) for i in range(9)], [tuple(range(9))[::-1]], LACK2); SP.feder3(k, (T, GOLD4, T), .14, .72, -.02, 3, .04)
ALL = {n: U(sparsam(figur(V44, r), G44)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f44{'_1' if r.endswith('_1') else ''}"]} | {'u_f44': U(u_f44)} | spaete(V44, g44, LACK, GOLD4, G44)
