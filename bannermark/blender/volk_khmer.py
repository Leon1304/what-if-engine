# Trachten für Volk 54 Khmer (Reich von Angkor) aus dem Baukasten tracht.py, dazu der Ballistenelefant (u_f54) und die Truppen der späten Zeit (guard, rep, cuir). Vorbild sind die Heereszüge auf den Reliefs von
# Angkor Wat und vom Bayon: gewickeltes Hüfttuch (Sampot) mit Schärpe und langem Zipfel, kurze Haare oder Haarknoten, kurze geblümte Jacken und offene Westen, Bronzespiegel auf der Brust, runde Helme mit Lotusknospe,
# lange gewölbte Schilde, Phkak-Äxte, Hochfahnen, Ehrenschirme, kleine Pferde mit Troddeln. Hauttöne je Rolle verschieden. Keine Kegelhüte, keine Götterbilder, keine Schrift.
from volk_imm import *
from neuvolk import spaete, sparsam
from schlank import ringe_s, kiste, perle, schlauch, stange
import south as S
HAK = 0x1b1411
HAUT = [0x8a5636, 0xa36b44, 0x774a2f, 0xb27c53, 0x97613f, 0xbf8a60]                              # von dunklem bis hellem Braun
HT = dict(worker=0, worker_1=3, scout=1, spear=4, spear_1=0, sword=2, sword_1=1, archer=3, archer_1=4, xbow=1, rider=0, rider_1=3, knight=4, healer=5, banner=1, gunner=2, musk=4, skirm=2, gren=0, drag=1, keg=3)
h_ = lambda r: HAUT[HT.get(r, 1)]
SWE, SWE2, INDI, TEE, OCK, KREM, WEI = 0x7a3a2c, 0x5a2a22, 0x35446a, 0x3f6a5a, 0xc08a3a, 0xead9b2, 0xf2ecdc      # Krapprot, Indigo, Blattgrün, Ocker, Naturweiß
GOL, BRO, BRO2, LED, LED2, HOL, HOL2, SCHW, KL, RATT, RATT2 = 0xe3b04a, 0xb8823a, 0x8a6030, 0x7a4e30, 0x553622, 0x5f3822, 0x8a5630, 0x2a2120, 0xdce1e6, 0xc8a662, 0xa07f48
# ---------- Kopf ----------
def kurz(k, h, band=T, zipfel=True):
    """Kurzes Haar mit geknotetem Stirnband"""
    head(k, h, HAK); lat(k, [(.0965, .545), (.0965, .574), (.078, .59)], band, 8, (0, 0, -.006), cap=False, m=mt(band)); zipfel and [two(k, [(x, .575, -.098), (x + .022, .57, -.098), (x + .03 + a, .49, -.125), (x + .002 + a, .485, -.13)], [(0, 1, 2, 3)], band, mt(band)) for x, a in ((-.02, -.02), (.002, .02))]
def knoten(k, h, band=GOL, hoch=.05, spitze=None):
    """Haarknoten auf dem Scheitel, mit Reif gebunden"""
    head(k, h, HAK); lat(k, [(.094, .557), (.09, .59), (.06, .625), (.02, .637)], HAK, 8, (0, 0, -.008), cap=HAK); k.rod(HAK, (0, .6, -.02), (0, .645 + hoch * .4, -.03), .03, 6, .85); k.cyl(band, (0, .627, -.026), .034, .016, 6, m=mt(band)); k.ball(HAK, (0, .66 + hoch * .6, -.032), .038, 0); spitze and k.cone(spitze, (0, .685 + hoch * .6, -.032), .018, .05, 5, m=mt(spitze))
def turban54(k, h, c=T, c2=None):
    """Gewickeltes Kopftuch: flacher Wulst, Knoten über der Stirn, Tuch im Nacken"""
    head(k, h, HAK, hairs=True); m = mt(c); lat(k, [(.099, .548), (.113, .578), (.098, .612), (.062, .645), (0, .658)], [c, c2 or c, HAK, HAK], 8, (0, 0, -.006), cap=False, m=None); k.ball(c, (0, .592, .098), .024, 0, m=m); two(k, [(-.06, .565, -.09), (.06, .565, -.09), (.05, .45, -.125), (-.05, .45, -.125)], [(0, 1, 2, 3)], c, m)
def diadem(k, h, c=GOL, t=T):
    """Heerführer: goldenes Stirnband mit Lotusblättern, umwickelter Haarknoten mit Knospe"""
    head(k, h, HAK); lat(k, [(.098, .542), (.103, .575)], c, 8, (0, 0, -.005), cap=False); [two(k, [(math.sin(a - .3) * .103, .572, math.cos(a - .3) * .103 - .005), (math.sin(a + .3) * .103, .572, math.cos(a + .3) * .103 - .005), (math.sin(a) * .112, .572 + q, math.cos(a) * .112 - .005)], [(0, 1, 2)], c) for a, q in ((-.75, .045), (0, .068), (.75, .045))]
    lat(k, [(.05, .605), (.056, .63), (.034, .685), (.0, .76)], [t, c, c], 7, (0, 0, -.02)); [k.ball(c, (e * .086, .485, .01), .017, 0) for e in (1, -1)]
def helm54(k, h, c=BRO, rand=GOL, tuch_=T, knospe=T, wange=False):
    """Runder Bronzehelm mit Reif, Lotusblatt über der Stirn und Lotusknospe, Nackenschutz aus gestepptem Tuch"""
    head(k, h, HAK, hairs=False); glocke(k, [(.104, .54), (.107, .568), (.096, .618), (.052, .655)], [rand, c, c], 8, cap=c); lat(k, [(.022, .652), (.036, .676), (.022, .712), (0, .75)], [rand, knospe, knospe], 6); two(k, [(-.034, .568, .1), (.034, .568, .1), (.03, .6, .106), (0, .64, .1), (-.03, .6, .106)], [(0, 1, 2, 3, 4)], rand)
    tuch_ and nackentuch(k, tuch_, .56, .14, .1, .13, .03, 5, 1.0); wange and [k.box(c, (e * .09, .455, .03), (.014, .1, .06), b=0) for e in (1, -1)]
def lederkappe(k, h, c=LED, t=T):
    """Enge Kappe aus Leder mit Kamm in Spielerfarbe und Kinnriemen"""
    head(k, h, HAK, hairs=False); glocke(k, [(.1, .54), (.1, .59), (.07, .63), (.02, .645)], [LED2, c, c], 7, cap=c); two(k, [(0, .6, .1), (0, .665, .06), (0, .68, -.03), (0, .62, -.11), (0, .58, -.1)], [(0, 1, 2, 3, 4)], t, mt(t)); [k.box(LED2, (e * .086, .45, .02), (.01, .1, .02), b=0) for e in (1, -1)]
# ---------- Rumpf ----------
def zipfel(k, c=T, c2=GOL, w=1., l=.17):
    """Langer Vorderzipfel des Sampot mit goldenem Saum, Knoten an der Hüfte"""
    y = .235; two(k, [(-.034, y, .098 * w), (.034, y, .098 * w), (.05, y - l, .14 * w), (0, y - l - .03, .144 * w), (-.05, y - l, .14 * w)], [(0, 1, 2, 3, 4)], c, mt(c)); two(k, [(-.047, y - l * .8, .1385 * w), (.047, y - l * .8, .1385 * w), (.049, y - l * .95, .1425 * w), (-.049, y - l * .95, .1425 * w)], [(0, 1, 2, 3)], c2, mt(c2)); k.ball(c, (0, y + .008, .098 * w), .026, 0, m=mt(c))
def sampot(k, h, rock=T, gurt=GOL, w=.98, z=T, z2=GOL):
    """Bloßer Oberkörper über gewickeltem Hüfttuch"""
    torso(k, h, 'v', rock, mt(rock), gurt, w, False); zipfel(k, z, z2, w); two(k, [(-.05, .372, .0785 * w), (-.006, .366, .0815 * w), (-.006, .36, .0815 * w), (-.05, .366, .0785 * w)], [(0, 1, 2, 3)], tint(h, .78)); two(k, [(.05, .372, .0785 * w), (.006, .366, .0815 * w), (.006, .36, .0815 * w), (.05, .366, .0785 * w)], [(0, 1, 2, 3)], tint(h, .78))
def schaerpe54(k, c=T, s=1, w=.05, saum=None): strap(k, s, c, w, m=mt(c)); saum and strap(k, s, saum, w * .3, o=.004, m=mt(saum))
def weste(k, h, c=TEE, rock=T, gurt=GOL, w=1., kante=GOL, z=T):
    """Offene ärmellose Weste über der bloßen Brust"""
    torso(k, c, mt(c), rock, mt(rock), gurt, w, False); two(k, [(-.028, .436, .0665 * w), (.028, .436, .0665 * w), (.02, .24, .0835 * w), (-.02, .24, .0835 * w)], [(0, 1, 2, 3)], h); [two(k, [(e * .028, .437, .068 * w), (e * .044, .437, .066 * w), (e * .034, .24, .085 * w), (e * .02, .24, .0855 * w)], [(0, 1, 2, 3)], kante, mt(kante)) for e in (1, -1)] if kante else None; zipfel(k, z, GOL, w)
def blumen(k, c=GOL, w=1., n=5):
    """Kleine Blüten auf der Jacke (Streumuster der Bayon-Reliefs)"""
    for x, y in ((-.045, .39), (.045, .39), (0, .335), (-.05, .285), (.05, .285))[:n]: z = .0835 * w - abs(x) * .16; k.add([(x, y + .016, z), (x + .015, y, z - .001), (x, y - .016, z), (x - .015, y, z - .001)], [(0, 3, 2, 1)], c, mt(c), jit=0)
def jacke(k, c=T, rock=SWE, gurt=GOL, w=1.02, bl=GOL, z=T, kragen_=GOL):
    """Kurze geschlossene Jacke mit Blütenmuster, enger Kragen, Hüfttuch"""
    torso(k, c, mt(c), rock, mt(rock), gurt, w, False); bl and blumen(k, bl, w); kragen_ and k.cyl(kragen_, (0, .428, 0), .062 * w, .02, 7, .8, m=mt(kragen_), sq=.8); zipfel(k, z, GOL, w)
def spiegel(k, c=GOL, y=.335, r=.042, w=1.): k.cyl(c, (0, y, .084 * w), r, .014, 8, .8, (PI / 2, 0, 0)); perle(k, T, (0, y, .1 * w), .016, 't')
def panzer54(k, c=BRO, c2=LED2, w=1.04, rock=T, z=T):
    """Panzer aus Bronzeringen über Leder, runder Brustspiegel, Schoßlappen"""
    torso(k, T, 't', rock, mt(rock), LED2, w * .98, False); ringe(k, c, c2, 3, w); lappen(k, c2, 6, w, .07, .002, .225); spiegel(k, GOL, .315, .04, w * 1.1)
def achsel(k, c=GOL): schulter(k, c, (.06, .036, .066))
# ---------- Waffen ----------
def lanze54(k, H, L=1.02, s=1., c=HOL2, q=T, low=-.24):
    """Speer mit Lotusblattspitze und Tuchband"""
    b, a = schaft(k, H, L, low, c, .0135); klinge_(k, b, a, [(-.01, -.03), (.01, -.03), (.034 * s, .055), (.026 * s, .12), (0, .22 * s), (-.026 * s, .12), (-.034 * s, .055)], KL, .012); q and k.cyl(q, (b[0], b[1] - .1, b[2] - .01), .022, .06, 5, 1.2, m=mt(q))
def dreizack54(k, H):
    b, a = schaft(k, H, 1.0, -.24, HOL, .0135); klinge_(k, b, a, [(-.012, -.02), (.012, -.02), (.014, .03), (.05, .05), (.056, .17), (.036, .09), (.012, .08), (0, .23), (-.012, .08), (-.036, .09), (-.056, .17), (-.05, .05), (-.014, .03)], KL, .013); k.cyl(T, (b[0], b[1] - .1, b[2] - .01), .024, .06, 5, m='t')
def schwert54(k, H, L=.44, griff=SWE, breit=1.):
    """Khmer-Schwert: langer Griff, zur Spitze breiter werdende, sanft geschwungene Klinge"""
    with k.at(H, 0, 1, .55): k.rod(griff, (0, -.12, 0), (0, .05, 0), .015, 5); k.ball(GOL, (0, -.125, 0), .02, 0); k.cyl(GOL, (0, .045, 0), .028, .014, 6); plate(k, [(-.012, .06), (.014, .06), (.02 * breit, L * .55), (.044 * breit, L * .86), (.016, L * 1.06), (-.016, L * .86), (-.012, L * .5)], .013, KL)
def phkak(k, H, gross=1., rotang=True):
    """Phkak: Axtblatt quer im Kopf eines langen, nach vorn gebogenen Stiels, mit Rotang umwickelt"""
    with k.at(H, 0, gross, .12):
        k.tube(HOL2, [(0, -.27, -.02), (0, .08, 0), (0, .36, .015), (0, .52, .07), (0, .6, .17), (0, .59, .25)], [.0145, .0155, .016, .019, .021, .016], 5); rotang and [k.rod(RATT, (0, y, z), (0, y + .05, z + .003), .0205, 5) for y, z in ((.3, .012), (.02, -.002))]; k.rod(RATT, (0, .575, .125), (0, .602, .19), .026, 5)
        plate(k, [(.14, .635), (.2, .64), (.225, .57), (.285, .44), (.25, .335), (.16, .36), (.17, .48)], .022, KL); k.cone(T, (0, .5, .058), .03, -.1, 5, m='t')
def dolch54(k, H): schwert54(k, H, .26)
LANG_ = lambda w, h: [(-w, h * .72), (-w * 1.08, 0), (-w * .92, -h * .8), (-w * .4, -h), (w * .4, -h), (w * .92, -h * .8), (w * 1.08, 0), (w, h * .72), (w * .5, h * .96), (0, h * 1.05), (-w * .5, h * .96)]
def langschild(k, p, ry, w=.098, h=.225, c=T, rand=GOL, zier=GOL, hinten=RATT2):
    """Langer gewölbter Schild der Fußtruppen, Lotusrosette in der Mitte, Querborten"""
    form(k, p, ry, LANG_(w, h), c, rand, 1.09, .045, hinten)
    with k.at(p, ry): zier and (k.cone(zier, (0, 0, .034), .042, .028, 7, (PI / 2, 0, 0), m=mt(zier)), [two(k, [(-w * .55, y + .008, 0.04 - abs(y) * .1), (0, y + .008, 0.0595 - abs(y) * .2), (w * .55, y + .008, 0.04 - abs(y) * .1), (w * .55, y - .012, 0.041 - abs(y) * .1), (0, y - .012, 0.06 - abs(y) * .2), (-w * .55, y - .012, 0.041 - abs(y) * .1)], [(0, 1, 4, 5), (1, 2, 3, 4)], zier, mt(zier)) for y in (.12, -.13)])
def rundschild(k, p, ry, r=.13, c=T, rand=GOL, n=9): rund(k, p, ry, r, (c,), rand, GOL, n, .03, 1.12)
def fahne54(k, H):
    """Hochfahne am Querarm: schmales langes Tuch mit Zungen, darüber eine Lotusknospe"""
    x, y, z = mast_(k, H, 1.32, c=HOL2, knauf=None); lat(k, [(.02, 0), (.036, .03), (.02, .075), (0, .12)], GOL, 6, (x, y - .01, z)); y -= .06; k.rod(GOL, (x + .03, y, z), (x - .3, y, z), .011, 4); f = lambda u, v, o=0.: (x - .02 - .26 * u, y - .01 - .74 * v, z - .03 * math.sin(v * 4.6) + o); V = (0, .34, .68)
    [two(k, [f(0, a), f(1, a), f(1, b), f(0, b)], [(0, 1, 2, 3)], T, 't') for a, b in zip(V, V[1:])]; [two(k, [f(a, .68), f(b, .68), f((a + b) / 2, .68 + l)], [(0, 1, 2)], T, 't') for a, b, l in ((0, .34, .26), (.33, .67, .34), (.66, 1, .26))]
    for e in (1, -1): [k.add([f(0, v, e * .008), f(1, v, e * .008), f(1, v + .045, e * .008), f(0, v + .045, e * .008)], [(0, 3, 2, 1)[::e]][::1], GOL, jit=0) for v in (.05, .6)]; m = f(.5, .34, e * .012); k.add([(m[0], m[1] + .085, m[2] - .003), (m[0] - .055, m[1], m[2]), (m[0], m[1] - .085, m[2]), (m[0] + .055, m[1], m[2])], [(0, 1, 2, 3)[::e]], GOL, jit=0)
def stab54(k, H): x, y, z = stab_(k, H, .62, c=HOL2, r=.015); lat(k, [(.02, -.05), (.045, -.01), (.03, .0)], GOL, 6, (x, y, z)); licht(k, (x, y + .045, z)); k.cyl(T, (x, y - .13, z), .024, .05, 5, m='t')
def schale(k, H): lat(k, [(.03, -.02), (.058, .025)], BRO, 7, (H[0], H[1], H[2] + .04), cap=0x6f9a48); [k.cone(c, (H[0] + a, H[1] + .02, H[2] + .04 + b), .018, .06, 4) for a, b, c in ((-.02, .01, 0x8fb45a), (.02, -.01, 0xe88aa8))]
def topf54(k, H): lat(k, [(.03, -.08), (.062, -.045), (.055, -.005), (.026, .015), (.036, .028)], [LED2, T, BRO2, BRO2], 7, (H[0], H[1], H[2] + .05), cap=0x2a1c18); k.ball(0xffb04a, (H[0], H[1] + .048, H[2] + .05), .024, 0, m='g')
def koecher54(k, n=3, c=LED): k.rod(c, (-.01, .17, -.115), (.085, .4, -.115), .036, 6); k.rod(T, (.038, .285, -.115), (.056, .33, -.115), .0385, 6, m='t'); [k.box(0xf7f2e6, (.092 + i * .02 - .02, .45, -.115 - .012 * (i % 2)), (.013, .075, .01), (0, 0, -.35), b=0) for i in range(n)]
def armbrust54(k, H, s=1.):
    """Armbrust mit weitem, aufgebogenem Bogen, Schaft mit geschnitztem Kolben"""
    with k.at((H[0] - .02, H[1] + .03, H[2]), 0, s):
        k.box(HOL2, (0, -.004, .03), (.044, .044, .46), b=0); plate(k, [(-.18, .04), (-.18, -.04), (-.28, -.075), (-.27, .035)], .034, HOL); k.box(T, (0, 0, .15), (.052, .052, .06), b=0, m='t'); k.box(BRO, (0, -.045, -.03), (.014, .045, .03), (.3, 0, 0), b=0)
        k.tube(0xb07a3a, [(-.29, .05, .08), (-.17, .02, .19), (0, .016, .22), (.17, .02, .19), (.29, .05, .08)], [.009, .018, .021, .018, .009], 4); [k.rod(0xf2ede0, (e * .286, .05, .085), (0, .03, -.06), .0045, 3) for e in (1, -1)]; k.rod(RATT, (0, .034, -.05), (0, .034, .27), .0075, 3); k.cone(KL, (0, .034, .265), .018, .06, 4, (PI / 2, 0, 0))
# ---------- Reittier ----------
def ross54(k, c=0x8a5a34, mane=0x2a1d16, lang=False, saum=GOL, zier=T, low=.33, **kw):
    """Kleines, kräftiges Pferd mit Stehmähne, Brustriemen und vielen Troddeln, Federbusch auf der Stirn"""
    pferd(k, c, mane, maehne='kurz', dick=1.04, **kw); decke(k, LANG if lang else SATTEL, .26 if lang else low, T, saum, None); zaum(k, SWE, GOL); gurt(k, SWE, zier, 5); k.cone(zier, (0, .8, .37), .026, .09, 5, m=mt(zier)); lang or [k.cone(GOL, (e * .125, .5, -.2), .02, -.08, 4) for e in (1, -1)]; return SY
b_ = lambda r, band=None, schuh=None: lambda k: barfuss(k, h_(r), schuh, band)
nk = lambda r: a_(h_(r), haut=h_(r)); na = lambda r, z: a_(h_(r), zier=z, haut=h_(r)); aa = lambda r, c, z=None, w=1.: a_(c, None, w, z, h_(r))
def korb54(k): lat(k, [(.055, .14), (.09, .33)], RATT, 7, (0, 0, -.16), cap=RATT2); k.ball(0xe0c878, (0, .335, -.16), (.078, .035, .078), 0, .15); [k.rod(LED2, (e * .06, .4, -.05), (e * .06, .3, -.13), .009, 3) for e in (1, -1)]
V54 = Volk(54, HAUT[1],
    bein={'*': lambda k: barfuss(k, HAUT[1]), **{r: b_(r) for r in ('worker', 'archer', 'xbow', 'skirm', 'keg')}, 'worker_1': b_('worker_1', None, LED), 'spear': b_('spear', T), 'spear_1': b_('spear_1', BRO), 'sword': b_('sword', GOL), 'sword_1': b_('sword_1', BRO, LED2), 'archer_1': b_('archer_1', T, LED), 'healer': b_('healer'), 'banner': b_('banner', GOL, LED2), 'gunner': b_('gunner', None, LED), 'musk': b_('musk', SWE, LED2), 'gren': b_('gren', LED, LED2)},
    arm={'*': a_(T), 'worker': nk('worker'), 'worker_1': nk('worker_1'), 'scout': na('scout', oberarm(T)), 'spear': na('spear', oberarm(GOL)), 'spear_1': aa('spear_1', T, stulpe(BRO, 1.06)), 'sword': na('sword', stulpe(GOL)), 'sword_1': aa('sword_1', T, stulpe(BRO, 1.08), 1.04), 'archer': na('archer', stulpe(LED)), 'archer_1': aa('archer_1', T, stulpe(LED)), 'xbow': na('xbow', oberarm(T)), 'healer': aa('healer', WEI), 'banner': aa('banner', T, stulpe(GOL)), 'knight': aa('knight', T, stulpe(GOL, 1.06)), 'rider': na('rider', oberarm(T)), 'rider_1': aa('rider_1', SWE, stulpe(BRO)),
         'gunner': na('gunner', stulpe(LED, 1.05)), 'musk': aa('musk', T, stulpe(GOL)), 'skirm': na('skirm', oberarm(T)), 'gren': aa('gren', SWE2, stulpe(LED, 1.08), 1.05), 'drag': aa('drag', T, stulpe(SWE)), 'keg': na('keg', stulpe(LED))},
    rumpf={'*': lambda k: jacke(k), 'worker': lambda k: sampot(k, h_('worker'), T, SWE, .98, KREM, T), 'worker_1': lambda k: (torso(k, T, 't', SWE, 'v', GOL, .98, True), two(k, [(-.1, .13, .115), (.1, .13, .115), (.11, .08, .125), (-.11, .08, .125)], [(0, 1, 2, 3)], GOL), k.cyl(h_('worker_1'), (0, .405, 0), .1, .04, 8, .5, sq=.76)),
           'scout': lambda k: (weste(k, h_('scout'), T, KREM, SWE, .98, GOL, T), strap(k, 1, LED, .02)), 'spear': lambda k: (sampot(k, h_('spear'), T, SWE, 1., SWE, GOL), schaerpe54(k, T, 1, .055, GOL)), 'spear_1': lambda k: (jacke(k, T, SWE, LED2, 1.03, None, T), ringe(k, BRO, LED2, 2, 1.05), spiegel(k, GOL, .335, .04, 1.05)),
           'sword': lambda k: (weste(k, h_('sword'), SWE, T, GOL, 1.02, GOL, T), k.tube(GOL, [(-.05, .425, .052), (0, .395, .082), (.05, .425, .052)], .011, 4)), 'sword_1': lambda k: (panzer54(k, BRO, LED2, 1.05, T), achsel(k, GOL)),
           'archer': lambda k: (sampot(k, h_('archer'), TEE, GOL, .97, T, GOL), schaerpe54(k, T, -1, .06)), 'archer_1': lambda k: (jacke(k, T, TEE, GOL, 1.0, GOL, KREM), strap(k, -1, LED, .02)), 'xbow': lambda k: (weste(k, h_('xbow'), T, INDI, SWE, 1., GOL, T)),
           'healer': lambda k: (torso(k, WEI, 'v', WEI, 'v', T, 1.02, True), schaerpe54(k, T, 1, .05)), 'banner': lambda k: (jacke(k, T, KREM, GOL, 1.03, GOL, T), kragen(k, GOL, .125, .375, .44, 7)),
           'knight': lambda k: (jacke(k, T, SWE, GOL, 1.03, None, T), ringe(k, GOL, SWE, 3, 1.04)), 'rider': lambda k: (sampot(k, h_('rider'), T, SWE, .98), schaerpe54(k, T, 1, .055, GOL)), 'rider_1': lambda k: (jacke(k, SWE, T, GOL, 1.02, GOL, T), spiegel(k, GOL, .33, .036)),
           'gunner': lambda k: (weste(k, h_('gunner'), INDI, T, LED, 1.03, T, T), tasche(k, LED, -1)), 'musk': lambda k: (jacke(k, T, SWE, WEI, 1.02, GOL, WEI), strap(k, 1, WEI, .024), tasche(k, LED, -1)), 'skirm': lambda k: (sampot(k, h_('skirm'), T, LED, .97, OCK, T), strap(k, 1, LED, .024)),
           'gren': lambda k: (jacke(k, T, SWE, LED2, 1.05, None, T), schuerze(k, LED, .12, .19, .15, .098), tasche(k, LED, -1)), 'drag': lambda k: (jacke(k, T, SCHW, GOL, 1.02, GOL, T), strap(k, 1, LED, .024)), 'keg': lambda k: (sampot(k, h_('keg'), T, SWE, 1.04, SWE, T), schuerze(k, LED, .1, .13, .1, .148))},
    kopf={'*': lambda k: kurz(k, HAUT[1]), 'worker': lambda k: turban54(k, h_('worker'), T, KREM), 'worker_1': lambda k: knoten(k, h_('worker_1'), T, .04), 'scout': lambda k: kurz(k, h_('scout'), T), 'spear': lambda k: kurz(k, h_('spear'), T), 'spear_1': lambda k: helm54(k, h_('spear_1'), BRO, GOL, SWE, T), 'sword': lambda k: knoten(k, h_('sword'), T, .05, GOL), 'sword_1': lambda k: helm54(k, h_('sword_1'), BRO2, GOL, T, GOL, True),
          'archer': lambda k: kurz(k, h_('archer'), GOL, False), 'archer_1': lambda k: turban54(k, h_('archer_1'), T, GOL), 'xbow': lambda k: lederkappe(k, h_('xbow'), LED), 'healer': lambda k: (knoten(k, h_('healer'), GOL, .06), k.ball(0xf4a4bc, (.07, .6, .03), .024, 0)), 'banner': lambda k: diadem(k, h_('banner'), GOL, T),
          'knight': lambda k: diadem(k, h_('knight'), GOL, T), 'rider': lambda k: knoten(k, h_('rider'), T, .05), 'rider_1': lambda k: helm54(k, h_('rider_1'), BRO, GOL, T, T), 'gunner': lambda k: turban54(k, h_('gunner'), T, SWE), 'musk': lambda k: lederkappe(k, h_('musk'), SWE, GOL), 'skirm': lambda k: kurz(k, h_('skirm'), OCK), 'gren': lambda k: helm54(k, h_('gren'), LED, BRO, T, BRO), 'drag': lambda k: turban54(k, h_('drag'), SWE, T), 'keg': lambda k: kurz(k, h_('keg'), T)},
    ruecken={'*': lambda k: None, 'worker': korb54, 'archer': lambda k: koecher54(k), 'archer_1': lambda k: koecher54(k, 3, SWE), 'xbow': lambda k: koecher54(k), 'sword_1': lambda k: cape(k, T, 't', .25, .11), 'knight': lambda k: cape(k, T, 't', .26, .13, flare=1.5), 'banner': lambda k: cape(k, SWE, 'v', .27, .12), 'skirm': lambda k: ruecklast(k, RATT, (.13, .09, .05), .27)},
    schild={'*': lambda k, p, ry: rundschild(k, p, ry, .105), 'spear': lambda k, p, ry: langschild(k, p, -.35), 'spear_1': lambda k, p, ry: langschild(k, p, -.35, .105, .235, SWE, GOL, T, T), 'sword': lambda k, p, ry: rundschild(k, p, -.35, .13), 'sword_1': lambda k, p, ry: langschild(k, p, -.35, .1, .2, T, BRO), 'knight': lambda k, p, ry: rundschild(k, p, ry, .118, T, GOL, 7), 'rider_1': lambda k, p, ry: langschild(k, p, ry, .075, .165, T, GOL, None)},
    speer={'*': lanze54, 'spear_1': dreizack54, 'rider_1': lambda k, H: lanze54(k, H, 1.14, 1.1, HOL)}, klinge={'*': schwert54, 'sword_1': lambda k, H: schwert54(k, H, .52, SCHW, 1.15)}, lanze=lambda k, H: phkak(k, H, 1.12, False),
    bogen=dict(L=.34, wood=0x9a6a34, tip=T, rec=False), armbrust=armbrust54, signal=lambda k, H: horn(k, H), stab=stab54, linke={'healer': schale, '*': lambda k, H: None}, fahne=fahne54, bombe=topf54,
    gewehr={'gunner': dict(L=.46, r=.027, lunte=True, stock=HOL, metal=BRO), 'musk': dict(L=.76, r=.013, lunte=True, stock=HOL2, metal=0x7c838a), 'skirm': dict(L=.84, r=.012, stock=HOL2), 'drag': dict(L=.42, r=.023, stock=HOL, metal=BRO)},
    fass=lambda k: (lat(k, [(.07, 0), (.118, .07), (.126, .15), (.09, .22), (.06, .235), (.075, .26)], [LED2, T, LED2, BRO2, LED2], 9, cap=0x2a1c18), funke(k, LUNTE)),
    ross={'*': ross54, 'scout': lambda k: ross54(k, 0xb98a5a), 'rider': lambda k: ross54(k, 0x6a4430), 'rider_1': lambda k: ross54(k, 0x33261f, 0x17110e, sock=0xeee4d0), 'knight': lambda k: ross54(k, 0xe4dccb, 0x6a5a4c, True), 'drag': lambda k: ross54(k, 0x9a6a40, zier=SWE)},
    sitz={'*': (KREM, HAUT[1]), 'scout': (KREM, h_('scout')), 'rider': (T, h_('rider')), 'knight': (SWE, h_('knight')), 'rider_1': (T, h_('rider_1')), 'drag': (SCHW, LED)})
G54 = globals()
# ====================================================================== eigene Einheit: Ballistenelefant
EL, EL2, IVO = 0x857b74, 0x958a82, 0xefe6d2
def armbrust_gross(k, y, z, w=.7, c=0xb07a3a):
    """Große Armbrust auf dem Traggestell: Bogen 2·w weit, Sehne gespannt, Bolzen so lang wie ein Arm; Blick +z"""
    kiste(k, HOL2, (0, y - .035, z), (.075, .07, .86)); kiste(k, T, (0, y - .045, z + .16), (.09, .09, .1), m='t'); schlauch(k, c, [(-w, y + .05, z - .02), (-w * .62, y + .02, z + .26), (0, y + .005, z + .38), (w * .62, y + .02, z + .26), (w, y + .05, z - .02)], [.014, .034, .042, .034, .014], 5, ende=True, anfang=True)
    [k.cone(GOL, (e * w, y + .05, z - .02), .026, .06, 4, (0, 0, -e * PI / 2)) for e in (1, -1)]; [stange(k, 0xf2ede0, (e * w * .985, y + .05, z - .015), (0, y + .05, z - .26), .008, 3) for e in (1, -1)]; stange(k, RATT, (0, y + .055, z - .26), (0, y + .055, z + .56), .017, 4); k.cone(KL, (0, y + .055, z + .55), .042, .17, 4, (PI / 2, 0, 0)); kiste(k, BRO, (0, y + .0, z - .29), (.05, .08, .05))
def ballistenelefant(k):
    """Schulterhöhe 1,5; Teile leg0–leg3, head (mit Ohren), trunk, armR, armL (Schütze). Zwei große Armbrüste übereinander im offenen Holzgestell, Mahut im Nacken, Ehrenschirm hinten"""
    for i, (x, z) in enumerate(((.24, .4), (-.24, .4), (.24, -.42), (-.24, -.42))):
        with k.part(f'leg{i}', (x, .78, z)): stange(k, EL, (0, .06, 0), (0, -.42, 0), .17, 7, .76, jit=0); stange(k, tint(EL, .92), (0, -.4, 0), (0, -.78, 0), .125, 7, 1.12, jit=0); lat(k, [(.145, -.6), (.14, -.53)], GOL, 7, cap=False); [k.add([(math.sin(a - .24) * .144, -.78, math.cos(a - .24) * .144), (math.sin(a + .24) * .144, -.78, math.cos(a + .24) * .144), (math.sin(a) * .141, -.7, math.cos(a) * .141)], [(0, 1, 2)], 0xe0d4be, jit=0) for a in (-.6, 0, .6)]
    SS = [(1.04, -.74, .14, .2), (1.05, -.62, .3, .36), (1.05, -.3, .4, .43), (1.06, .05, .41, .44), (1.1, .38, .36, .42), (1.17, .6, .24, .31)]; f = S.body_(k, SS, lambda j, i: EL2 if i in (6, 7, 8) else EL, 10); k.rod(EL2, (0, 1.18, -.72), (0, .68, -.86), .035, 4, .6); k.cone(HAK, (0, .72, -.85), .04, -.17, 4)
    A = [(i - .5) * TAU / 10 for i in range(7)]; U_ = (.45, 1., 2., 3., 4., 4.35)                    # Decke: Spielerfarbe, Goldborten, dunkle Mitte unter dem Gestell
    for i in range(6):
        for j in range(5): k.add([f(A[i], U_[j], .024), f(A[i + 1], U_[j], .024), f(A[i + 1], U_[j + 1], .024), f(A[i], U_[j + 1], .024)], [(0, 1, 2, 3)], T, 't', jit=.015)
        [k.add([f(A[i], u, .034), f(A[i + 1], u, .034), f(A[i + 1], u + .13, .034), f(A[i], u + .13, .034)], [(0, 1, 2, 3)], GOL, jit=0) for u in (.45, 4.22)]
    breit = lambda z: max(.36, next((a[2] + (b[2] - a[2]) * (z - a[1]) / (b[1] - a[1]) for a, b in zip(SS, SS[1:]) if a[1] <= z <= b[1]), .3)); X = lambda g, z, y, o=0: (g * (next(breit(a) + (breit(b) - breit(a)) * (z - a) / (b - a) for a, b in ((-.6, -.12), (-.12, .4)) if a <= z <= b) + .008 + (1.3 - y) * .13 + o), y, z)
    for g in (1, -1):                                                     # lange Seitenbahnen: Rautenmuster, Goldsaum, Troddeln
        Q = [X(g, -.6, 1.12), X(g, -.12, 1.12), X(g, .34, 1.12), X(g, .32, .64, .02), X(g, -.12, .6, .02), X(g, -.58, .64, .02)]; two(k, Q, [(0, 1, 4, 5), (1, 2, 3, 4)], T, 't'); two(k, [X(g, .322, .7, .026), X(g, -.12, .66, .026), X(g, -.582, .7, .026), X(g, -.58, .64, .026), X(g, -.12, .6, .026), X(g, .32, .64, .026)], [(0, 1, 4, 5), (1, 2, 3, 4)], GOL)
        [two(k, [X(g, z, .99, .016), X(g, z + .075, .88, .02), X(g, z, .77, .026), X(g, z - .075, .88, .02)], [(0, 1, 2, 3)], GOL if i % 2 else KREM) for i, z in enumerate((-.44, -.23, -.02, .19))]; [k.cone(SWE, X(g, z, .625, .02), .03, -.1, 4) for z in (-.5, -.25, 0, .24)]
        two(k, [X(g, .4, 1.2, -.02), X(g, .4, 1.12, -.02), (g * .2, .88, .655), (g * .2, .96, .655)], [(0, 1, 2, 3)], SWE)
    two(k, [(-.2, .96, .655), (.2, .96, .655), (.2, .88, .655), (-.2, .88, .655)], [(0, 1, 2, 3)], SWE); [k.cone(GOL, (x, .89, .665), .04, -.1, 5) for x in (-.13, 0, .13)]      # Brustriemen mit Glocken
    with k.part('head', (0, 1.24, .6)):
        S.body_(k, [(.0, -.06, .2, .27), (.05, .12, .24, .3), (.03, .28, .205, .25), (-.06, .41, .13, .17)], lambda j, i: EL2 if i == 6 else EL, 8); [k.ball(EL2, (g * .1, .3, .1), (.115, .08, .14), 0) for g in (1, -1)]
        for g in (1, -1):
            schlauch(k, IVO, [(g * .12, -.17, .34), (g * .19, -.32, .54), (g * .2, -.3, .78), (g * .16, -.18, .98)], [.05, .042, .03, .006], 6, ende=True); k.rod(GOL, (g * .172, -.28, .485), (g * .19, -.32, .54), .053, 6)
            S.fq(k, [(g * (.215 + o), .05 + y, .235 + z) for y, z, o in ((-.034, 0, 0), (0, .038, -.006), (.038, 0, 0), (0, -.038, .006))], (g, .1, .4), 0x17100c, jit=0); S.fq(k, [(g * (.219 + o), .055 + y, .238 + z) for y, z, o in ((-.012, 0, 0), (0, .014, -.002), (.014, 0, 0), (0, -.014, .002))], (g, .1, .4), 0xf0c878, jit=0)
            E = [(g * .19, .24, .08), (g * .36, .33, -.03), (g * .56, .2, -.12), (g * .57, -.06, -.15), (g * .44, -.3, -.1), (g * .27, -.34, 0), (g * .2, -.14, .08)]; M = (g * .38, .0, -.0); Fk = [(i, (i + 1) % 7, 7) for i in range(7)]; Fk = Fk if g < 0 else [q[::-1] for q in Fk]; [k.add([(E + [M])[a] for a in q], [(0, 1, 2)], mix(EL, 0xc89a88, .6 if i in (2, 3, 4) else .2), jit=.04) for i, q in enumerate(Fk)]; k.add([(x, y, z - .014) for x, y, z in E + [M]], [q[::-1] for q in Fk], EL2, jit=.04)
        KO = [(.12, .05, .24, .3), (.28, .03, .205, .25), (.41, -.06, .13, .17)]                      # Stirnschmuck folgt der Schädelform: Tuch in Spielerfarbe, Goldrand, Lotusblatt
        def st(x, z, o): (z0, *A0), (z1, *A1) = KO[:2] if z <= .28 else KO[1:]; t = (z - z0) / (z1 - z0); cy, rx, ry = [p + (q - p) * t for p, q in zip(A0, A1)]; return (x, cy + ry * math.sqrt(max(0, 1 - (x / rx) ** 2)) + o * .7, z + o * .7)
        RZ = [(.15, .15), (.28, .13), (.35, .1), (.4, .05)]
        for (z0, w0), (z1, w1) in zip(RZ, RZ[1:]):
            for i, (u0, u1) in enumerate(((-1, -.68), (-.68, 0), (0, .68), (.68, 1))): c = GOL if i in (0, 3) else T; S.fq(k, [st(u0 * w0, z0, .014), st(u1 * w0, z0, .014), st(u1 * w1, z1, .014), st(u0 * w1, z1, .014)], (0, 1, 1), c, mt(c), jit=0)
        S.fq(k, [st(0, .2, .022), st(.05, .275, .024), st(0, .35, .024), st(-.05, .275, .024)], (0, 1, 1), GOL, jit=0)
        [two(k, [(x - .05, .33 - abs(x) * .3, .15), (x + .05, .33 - abs(x) * .3, .15), (x * 1.1, .37 + h, .13)], [(0, 1, 2)], GOL) for x, h in ((-.1, .1), (0, .16), (.1, .1))]
    with k.part('trunk', (0, 1.17, 1.0)): schlauch(k, [EL] * 5, [(0, .02, -.08), (0, -.16, .03), (0, -.42, .06), (0, -.66, .05), (0, -.8, .13), (0, -.76, .25)], [.15, .13, .1, .078, .062, .05], 7, ende=True); k.add([(x * w, y, z + (.03 if abs(x) < .5 else -.03)) for y, z, w in ((.0, .088, .128), (-.14, .152, .122)) for x in (-1, 0, 1)], [(3, 4, 1, 0), (4, 5, 2, 1)], GOL, jit=0)
    y = 1.5; kiste(k, HOL, (0, y, -.12), (.6, .06, .98)); [stange(k, SWE, (e * .23, y - .035, -.6), (e * .23, y - .035, .34), .06, 6, anfang=True, ende=True) for e in (1, -1)]; [kiste(k, GOL, (e * .3, y + .005, -.12), (.03, .05, 1.0)) for e in (1, -1)]                             # Plattform, offenes Gestell
    for z in (.2, -.24): [stange(k, HOL2, (e * .25, y + .05, z), (e * .2, y + .74, z - .02), .03, 5) for e in (1, -1)]; [kiste(k, HOL, (0, y + h, z - .01), (.5, .05, .06)) for h in (.3, .56)]
    [stange(k, SWE, (e * .23, y + .06, .2), (e * .21, y + .5, -.24), .02, 4) for e in (1, -1)]; [k.cone(GOL, (e * .2, y + .74, z - .02), .038, .09, 5) for e in (1, -1) for z in (.2, -.24)]
    armbrust_gross(k, y + .39, .0, .66); armbrust_gross(k, y + .65, -.03, .74)
    h = HAUT[4]; B = (0, y + .03, -.56)                                   # Schütze steht hinter dem Gestell; seine Arme sind armR und armL
    with k.at(B): [stange(k, h, (e * .05, .19, 0), (e * .06, .02, .01), .04, 5, .8) for e in (1, -1)]; lat(k, [(.135, .1), (.096, .235)], T, 7, s=(1, 1, .8), cap=False); lat(k, [(.1, .235), (.1, .262)], GOL, 7, s=(1, 1, .8), cap=False); lat(k, [(.094, .262), (.106, .395), (.05, .44)], T, 7, s=(1, 1, .76), cap=False, m='t'); diadem(k, h, GOL, T)
    for e, n in ((1, 'armR'), (-1, 'armL')):
        with k.part(n, (e * SX, B[1] + SHO, B[2])): schlauch(k, [T, h], [(0, .012, 0), (e * .035, -.075, .06), (-e * .055, -.045, .2)], [.04, .034, .027], 5, ende=True); kiste(k, h, (-e * .06, -.07, .21), (.05, .05, .055), ohne=())
    with k.at((0, 1.44, .52), 0, .95):                                      # Mahut mit Haken
        h = HAUT[2]; lat(k, [(.115, -.02), (.1, .06)], T, 7, s=(1, 1, .8), cap=False, m='t'); lat(k, [(.092, .06), (.105, .2), (.045, .235)], h, 7, s=(1, 1, .78), cap=False)
        with k.at((0, -.2, 0)): kurz(k, h, T, False)
        [schlauch(k, h, [(g * .1, .18, 0), (g * .13, .08, .07), (g * .07, .08, .17)], [.032, .028, .026], 5, ende=True) for g in (1, -1)]; [schlauch(k, [T, h], [(g * .06, .02, .02), (g * .2, .0, .06), (g * .24, -.2, .0)], [.05, .045, .034], 5, ende=True) for g in (1, -1)]; [k.ball(h, (g * .245, -.22, .02), (.03, .03, .05), 0) for g in (1, -1)]; k.rod(HOL2, (.07, .02, .16), (.08, .34, .24), .012, 4); k.cone(KL, (.08, .34, .24), .018, .08, 4); schlauch(k, KL, [(.08, .31, .235), (.08, .33, .3), (.08, .28, .32)], [.012, .011, .004], 4)
    p = (-.2, y, -.58); q = lambda t: (p[0] - .06 * t, p[1] + t, p[2] - .1 * t); stange(k, GOL, q(0), q(1.42), .019, 5)                                         # Ehrenschirm, drei Stufen
    with k.at(q(1.0), 0, 1, -.09, .05):
        for i in range(3): r = .34 - .09 * i; v = .14 * i; lat(k, [(r, v - .05), (r, v), (r * .3, v + .15)], [GOL, T], 9, cap=False); i or k.add([(math.sin(a) * r * .98, v - .01, math.cos(a) * r * .98) for a in [j / 9 * TAU for j in range(9)]], [tuple(range(9))[::-1]], SWE)
        k.cone(GOL, (0, .4, 0), .03, .12, 5)
def u_f54(k): k.ao = .28; ballistenelefant(k)
def garde54(k): helm54(k, h_('musk'), GOL, SWE, T, T); [two(k, [(e * .1, .57, .02), (e * .104, .57, -.05), (e * .15, .68, -.05)], [(0, 1, 2)], T, 't') for e in (1, -1)]
ALL = {n: U(sparsam(figur(V54, r), G54)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f54{'_1' if r.endswith('_1') else ''}"]} | {'u_f54': U(u_f54)} | spaete(V54, garde54, SWE, GOL, G54)
