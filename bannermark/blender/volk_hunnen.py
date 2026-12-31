# Trachten des Volkes 39 Hunnen, siehe tracht.py: knielange Kaftane mit Pelzkante und schräger Borte, hohe weiche Filzmützen mit Ohrenklappen, Fuchsfellmützen mit Schweif, Spangenhelme mit
# Goldreifen und Rosshaar, Lamellenpanzer, Wolfsfelle, lange Schwerter mit Goldgriff und Granaten, ungleich lange Bögen, zottige Pferde mit hohem Holzsattel. Bewusst anders als Volk 15 (Seide, Türkis, Säbel).
# Dazu die eigene Einheit u_f39 (Reiterbogenschütze, Haltung wie u_f15) und das Geschoss p_lasso (Schlinge um das gefangene Opfer, Gruppe v39).
from tracht import *
import tracht as TR, copy
from neuvolk import spaete, sparsam
from schlank import ringe_s as ringe, schlauch, stange, kiste, perle
import spaet as SP
H39, HA39 = 0xc98f63, 0x1f1612
ROST, OCK, BRA, CR, FEL, FEL2, FEL3 = 0xa85a34, 0xc98d4e, 0x6e4632, 0xf0dfb8, 0x7c5a40, 0x5a4234, 0xb5a084       # Filz, Creme, Felle
LED, LED2, HO, EIS, EIS2, STA, GO, GR, ROSS = 0x5e3a26, 0x3a271d, 0x8a5a34, 0x8d949b, 0x6d747c, 0xd3d8dd, 0xf0b43a, 0xb5202e, 0x231815
# ---------- Rumpf ----------
def kaftan(k, c=T, pelz=FEL, w=1., gurt=LED, lang=True, unter=None, borte=GO):
    """Wickelkaftan: schräge Borte, Pelzsaum, Gürtel mit Goldschnalle und Granat"""
    u = unter or c; torso(k, c, mt(c), u, mt(u), gurt, w, lang); y0, r = (.05, .15) if lang else (.115, .128); lat(k, [(r * w * 1.05, y0 - .006), (r * w * 1.0, y0 + .034)], pelz, 8, ph=PI / 8, s=(1, 1, .82), cap=False, m=mt(pelz), jit=.08)
    two(k, [(.057, .418, .068 * w), (.02, .424, .078 * w), (-.02, .33, .1 * w), (.02, .325, .099 * w), (-.055, .24, .096 * w), (-.017, .236, .103 * w)], [(0, 1, 2, 3), (3, 2, 4, 5)], borte, mt(borte)); k.box(GO, (-.005, .222, .083 * w), (.05, .04, .016), b=0); fq(k, [(-.017, .242, .083 * w + .01), (-.005, .23, .083 * w + .01), (.007, .242, .083 * w + .01), (-.005, .254, .083 * w + .01)], (0, 0, 1), GR, jit=0)
def pelzkragen(k, c=FEL, r=.142):
    lat(k, [(r, .355), (r * .93, .41), (.06, .45)], c, 8, ph=PI / 8, s=(1, 1, .86), cap=False, jit=.12)
def lamellen(k, w=1.05, c=EIS, c2=LED, rock=True): ringe(k, c, c2, 3, w); rock and lappen(k, c, 7, w, .085, .004, .225)
def wolfsfell(k, c=0x8d8478, l=.27):
    """Fell über Schultern und Rücken, Pfoten vorn, Rute hinten"""
    two(k, [(-.12, .43, -.05), (.12, .43, -.05), (.15, .43 - l * .55, -.1), (.07, .43 - l, -.125), (0, .43 - l * .82, -.125), (-.07, .43 - l, -.125), (-.15, .43 - l * .55, -.1)], [(0, 1, 2, 6), (6, 2, 3, 4), (6, 4, 5)], c); [two(k, [(q * .06, .43, .05), (q * .115, .425, .0), (q * .1, .31, .088), (q * .055, .32, .098)], [(0, 1, 2, 3)], c) for q in (1, -1)]
def umhang(k, c=T, l=.28, w=.125, pelz=FEL): cape(k, c, mt(c), l, w, flare=1.4); pelz and pelzkragen(k, pelz, .134)
def scheide(k, c=GR):
    """Schwertscheide links: rot, Goldbeschläge"""
    stange(k, c, (-.122, .25, .04), (-.138, .045, -.13), .016, 4); stange(k, GO, (-.136, .085, -.098), (-.14, .03, -.142), .019, 4, ende=True); kiste(k, GO, (-.122, .245, .035), (.034, .03, .045))
def gorytos(k, n=4, bogen=True):
    """Köcher rechts, Bogenfutteral links"""
    kiste(k, LED, (.128, .1, -.05), (.05, .19, .07), (.25, 0, -.12)); kiste(k, T, (.139, .25, -.1), (.056, .035, .076), (.25, 0, -.12), 't'); [kiste(k, CR, (.14, .29, -.125 + i * .018), (.012, .06, .012), (.25, 0, -.12)) for i in range(n)]
    if bogen: two(k, [(-.128, .3, .04), (-.13, .27, -.05), (-.142, .06, -.14), (-.14, .04, -.08)], [(0, 1, 2, 3)], T, 't'); two(k, [(-.13, .3, .04), (-.132, .275, -.05), (-.134, .235, -.06), (-.132, .262, .032)], [(0, 1, 2, 3)], GO)
# ---------- Kopf ----------
def kopf39(k, bart_=0, zopf_=True):
    """bart_: 0 glatt, 1 langer Schnurrbart, 2 Kinnbart dazu"""
    head(k, H39, HA39, None, hairs=True); zopf_ and zopf(k, HA39, (0, .5, -.09), .15, .024)
    if bart_: two(k, [(-.05, .455, .076), (-.012, .492, .088), (.012, .492, .088), (.05, .455, .076), (0, .482, .09)], [(0, 1, 4), (1, 2, 4), (2, 3, 4)], HA39); bart_ > 1 and k.cone(HA39, (0, .463, .062), .03, -.075, 4, (.3, 0, 0))
def klappen(k, c, l=.11): [two(k, [(q * .098, .56, .035), (q * .102, .56, -.05), (q * .108, .56 - l, -.035), (q * .102, .55 - l, .02)], [(0, 1, 2, 3)], c, mt(c)) for q in (1, -1)]
def spitzkappe(k, c=T, pelz=FEL, bart_=1, hoch=.8, ohren=True, band=None):
    """Hohe weiche Filzmütze, Spitze nach vorn gekippt, Pelzrand, Ohrenklappen"""
    kopf39(k, bart_); lat(k, [(.106, .535), (.112, .565), (.099, .592)], pelz, 8, (0, 0, -.004), PI / 8, cap=False, m=mt(pelz), jit=.1); n = 7; R = [(.098, .575, -.004), (.08, .645, -.008), (.046, .72, .002), (.014, hoch, .045)]; V = [(math.sin(i / n * TAU) * r, y, math.cos(i / n * TAU) * r + z) for r, y, z in R for i in range(n)]
    for j in range(3): q = band if band and j == 0 else c; k.add(V[j * n:j * n + 2 * n], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], q, mt(q), jit=.04)
    k.ball(GO, (0, hoch, .045), .018, 0); ohren and klappen(k, pelz)
def fuchsmuetze(k, c=0xa8602e, band=T, bart_=1):
    """Runde Fuchsfellmütze, Schweif im Nacken"""
    kopf39(k, bart_); lat(k, [(.104, .53), (.13, .575), (.122, .63), (.065, .672), (0, .68)], [c, c, tint(c, .85), band], 8, (0, 0, -.006), PI / 8, jit=.12); schlauch(k, [c, CR], [(.03, .6, -.1), (.05, .47, -.165), (.055, .33, -.15)], [.03, .04, .003], 4)
def spangenhelm(k, c=EIS, haar=T, bart_=1, wange=True, nacken=LED, h=.7):
    """Spangenhelm: Eisen zwischen Goldspangen, Stirnreif mit Granaten, Rosshaar auf der Spitze"""
    kopf39(k, bart_, False); P = [(.102, .545), (.099, .6), (.066, .66), (0, h)]; lat(k, P, c, 8, (0, 0, -.004), PI / 8); [two(k, [(math.sin(a + e) * (r + .006), y, math.cos(a + e) * (r + .006) - .004) for r, y in P[:3] for e in (-.14, .14)] + [(0, h + .005, -.004)], [(0, 1, 3, 2), (2, 3, 5, 4), (4, 5, 6)], GO) for a in (0, PI / 2, PI, -PI / 2)]
    lat(k, [(.107, .535), (.108, .568)], GO, 8, (0, 0, -.004), PI / 8, cap=False); [fq(k, [(q - .012, .552, .103), (q, .54, .103), (q + .012, .552, .103), (q, .564, .103)], (0, 0, 1), GR, jit=0) for q in (-.028, .028)]
    if wange: [two(k, [(q * .098, .545, .05), (q * .102, .545, -.02), (q * .092, .455, .018), (q * .08, .45, .055)], [(0, 1, 2, 3)], c) for q in (1, -1)]
    nacken and nackentuch(k, nacken, .55, .12, .1, .125, .02, 4, 1.4)
    if haar: k.cyl(GO, (0, h - .02, -.004), .02, .05, 5); schlauch(k, haar, [(0, h + .025, -.004), (0, h + .055, -.05), (0, h - .06, -.13), (.01, h - .2, -.15)], [.014, .034, .034, .003], 5, mt(haar))
def wolfshaube(k, c=0x8d8478, bart_=2):
    """Wolfskopf als Haube: Schnauze über der Stirn, Ohren, Fell im Nacken"""
    kopf39(k, bart_, False); glocke(k, [(.106, .545), (.108, .6), (.075, .652), (0, .668)], c, 8, jit=.08); k.rod(c, (0, .615, .05), (0, .59, .17), .055, 5, .55); k.box(ROSS, (0, .598, .168), (.03, .024, .02), b=0); [k.cone(c, (q * .06, .64, .0), .026, .07, 4) for q in (1, -1)]; [k.box(GO, (q * .03, .637, .09), (.016, .014, .014), b=0) for q in (1, -1)]; nackentuch(k, c, .57, .17, .102, .15, .03, 5, 1.0)
def schopf(k, bart_=2):
    """Kahl geschorener Kopf mit langem Scheitelzopf"""
    head(k, H39, HA39, None, hairs=False); k.cyl(GO, (0, .605, -.02), .026, .03, 5); schlauch(k, HA39, [(0, .62, -.02), (0, .665, -.07), (0, .55, -.14), (.02, .39, -.15)], [.018, .03, .026, .003], 5); bart_ and two(k, [(-.05, .455, .076), (-.012, .492, .088), (.012, .492, .088), (.05, .455, .076), (0, .482, .09)], [(0, 1, 4), (1, 2, 4), (2, 3, 4)], HA39); bart_ > 1 and (k.cone(HA39, (0, .463, .062), .03, -.075, 4, (.3, 0, 0)))
def hohekrone(k):
    """Schamane: hoher Filzhut mit Goldblechen, Geweihsprossen, Bänder"""
    kopf39(k, 0); glocke(k, [(.104, .54), (.106, .575), (.088, .67), (.06, .76), (0, .775)], [GO, T, T, CR], 8); [fq(k, [(q - .014, .62, .105 - abs(q) * .4), (q, .597, .108 - abs(q) * .4), (q + .014, .62, .105 - abs(q) * .4), (q, .643, .1 - abs(q) * .4)], (0, 0, 1), GO, jit=0) for q in (-.036, 0, .036)]; [k.tube(CR, [(q * .07, .66, 0), (q * .15, .71, 0), (q * .155, .8, .0)], [.014, .011, .004], 3) for q in (1, -1)]; [two(k, [(q * .1, .56, -.02), (q * .1, .56, -.05), (q * .125, .36, -.06), (q * .125, .37, -.03)], [(0, 1, 2, 3)], GR) for q in (1, -1)]
def kopftuch39(k, c=OCK, band=T, bart_=0): kopf39(k, bart_); glocke(k, [(.1, .545), (.1, .6), (.066, .645), (0, .657)], c, 8, m=mt(c)); nackentuch(k, c, .57, .13, .1, .125, .03, 5, 1.1); lat(k, [(.105, .55), (.106, .575)], band, 8, (0, 0, -.004), PI / 8, cap=False, m=mt(band))
# ---------- Schilde und Waffen ----------
def schild39(k, p, ry, r=.135, C=(T,), rand=LED, buckel=GO, stern=True):
    """Runder Weidenschild mit Leder: Goldbuckel, vier Granate, darum Widderbögen in Creme"""
    rund(k, p, ry, r, C, rand, buckel, 9, .02)
    if stern:
        with k.at(p, ry): [zeichen(k, [(math.sin(a + e) * q, math.cos(a + e) * q) for e, q in ((0, r * .86), (.32, r * .62), (0, r * .5), (-.32, r * .62))], CR, .0135) for a in [i / 4 * TAU + .4 for i in range(4)]]
def spatha(k, H, L=.42, w=.034, ang=.5): swordw(k, H, L, w, STA, GO, ang); k.box(GR, (H[0], H[1] + .02 * .7, H[2] + .01), (.03, .026, .03), (ang, 0, 0), b=0)
def speer39(k, H, L=1.0, s=1., haar=None, wimpel=None):
    """Lange Lanze mit Blattspitze, Rosshaar darunter"""
    b, a = schaft(k, H, L, -.26, HO, .0125); klinge_(k, b, a, [(-.01, -.03), (.01, -.03), (.032 * s, .07 * s), (0, .23 * s), (-.032 * s, .07 * s)], STA, .013); k.cyl(GO, (b[0], b[1] - .045, b[2] - .004), .02, .03, 5)
    haar and schlauch(k, haar, [(b[0], b[1] - .04, b[2] - .005), (b[0], b[1] - .1, b[2] - .05), (b[0], b[1] - .24, b[2] - .055)], [.014, .03, .003], 4, mt(haar))
    wimpel and two(k, [(b[0], b[1] - .08, b[2] - .01), (b[0], b[1] - .22, b[2] - .022), (b[0], b[1] - .19, b[2] - .24), (b[0], b[1] - .14, b[2] - .13), (b[0], b[1] - .08, b[2] - .25)], [(0, 1, 2, 3), (0, 3, 4)], wimpel, mt(wimpel))
def streitaxt39(k, H, L=.34, s=1.): axt(k, H, L, STA, HO, .45, s, False, T)
def bogen39(k, H, L=.27, wood=HO, tip=CR):
    """Hunnenbogen in der Linken: oberer Arm deutlich länger, steife Knochenenden"""
    with k.at(H, 0, 1.12, 0, .22): P = [(0, -L * .84, -.078), (0, -L * .64, -.108), (0, -L * .3, -.004), (0, 0, .018), (0, L * .42, .026), (0, L * .92, -.105), (0, L * 1.22, -.07)]; schlauch(k, [tip, wood, wood, wood, wood, tip], P, [.009, .016, .022, .022, .021, .016, .009], 4, anfang=True, ende=True); stange(k, 0xf2ede0, P[0], P[6], .0045, 3)
def bowL39(k, c, m, skin, L=.27, wood=HO, rec=False, tip=CR, fist=None): bogen39(k, arm(k, -1, c, m, skin, fist=fist, E=(-.03, -.05, .08), H=(-.005, -.04, .19)), L, wood, tip or CR)
def ungleich(f):
    """Baut f mit dem ungleich langen Bogen statt des gewöhnlichen"""
    def g(k):
        alt = TR.bowL; TR.bowL = bowL39
        try: return f(k)
        finally: TR.bowL = alt
    return g
def fahne39(k, H):
    """Feldzeichen: Goldscheibe mit Mondhorn, drei Rossschweife, darunter Banner mit Widderhörnern"""
    x, y, z = mast_(k, H, 1.15, c=HO, knauf=None); 
    for e in (0, PI):
        with k.at((x, y + .03, z), e): disc(k, GO, (0, 0, .012), .085, 8); disc(k, GR, (0, 0, .017), .055, 6); disc(k, GO, (0, 0, .021), .026, 5)
    k.tube(GO, [(x - .1, y + .2, z), (x - .08, y + .12, z), (x, y + .09, z), (x + .08, y + .12, z), (x + .1, y + .2, z)], [.004, .013, .016, .013, .004], 4); stange(k, GO, (x - .2, y - .07, z), (x + .2, y - .07, z), .012, 4, anfang=True, ende=True); [schlauch(k, c, [(x + q, y - .07, z), (x + q * 1.05, y - .17, z + .01), (x + q * 1.1, y - .32, z)], [.012, .032, .003], 4, mt(c)) for q, c in ((-.2, ROSS), (.2, ROSS))]; tuch(k, x, y - .08, z, .3, .4, 'schwalbe', T, hoerner)
WH = [(0, -.5), (0, -.05), (.05, .22), (.2, .42), (.4, .36), (.46, .16), (.34, .02)]
def hoerner(k, s=.2, c=CR):
    n = len(WH); L = []
    for i, (x, y) in enumerate(WH): a, b = WH[max(0, i - 1)], WH[min(n - 1, i + 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; q = math.hypot(dx, dy); w = .075; L += [(x - dy / q * w, y + dx / q * w), (x + dy / q * w, y - dx / q * w)]
    L[0], L[1], L[2] = (0, -.55), (.09, -.5), (0, -.05); k.add([(e * x * s, y * s, 0) for e in (1, -1) for x, y in L], [f[::e] for e, o in ((1, 0), (-1, 2 * n)) for i in range(n - 1) for f in ((o + 2 * i, o + 2 * i + 1, o + 2 * i + 3, o + 2 * i + 2),)], c, jit=0)
def horn39(k, H): k.tube(CR, [(H[0], H[1], H[2] - .03), (H[0] - .01, H[1] + .03, H[2] + .08), (H[0] - .02, H[1] + .11, H[2] + .16)], [.011, .021, .038], 6); k.cyl(GO, (H[0] - .02, H[1] + .1, H[2] + .15), .042, .018, 6, 1, (.7, 0, 0))
def stab39(k, H):
    """Schamanenstab: Pferdekopf aus Holz, Bänder, Heilerlicht"""
    x, y, z = stab_(k, H, .68, c=HO); licht(k, (x, y + .06, z), .052); plate(k, [(z - .035, y - .16), (z + .03, y - .16), (z + .02, y - .09), (z + .12, y - .115), (z + .125, y - .085), (z + .04, y - .02), (z + .0, y + .0), (z - .05, y - .07)], .03, FEL3, 'v', x); [two(k, [(x + q * .015, y - .14, z - .02), (x + q * .035, y - .14, z - .02), (x + q * .06, y - .33, z - .03), (x + q * .04, y - .33, z - .03)], [(0, 1, 2, 3)], c, mt(c)) for q, c in ((1, T), (-1, GR))]
def trommel39(k, H): k.cyl(HO, (H[0], H[1] - .02, H[2] + .025), .1, .035, 9, 1, (PI / 2, 0, 0)); k.cyl(CR, (H[0], H[1] - .02, H[2] + .03), .09, .035, 7, 1, (PI / 2, 0, 0)); fq(k, [(H[0] + x, H[1] - .02 + y, H[2] + .067) for x, y in ((-.035, 0), (0, -.045), (.035, 0), (0, .045))], (0, 0, 1), T, 't', jit=0)
def topf39(k, H, s=1.): lat(k, [(.02 * s, -.08), (.056 * s, -.03), (.05 * s, .015), (.028 * s, .03), (.034 * s, .05)], [0x7a4a34, T, 0x7a4a34, 0x7a4a34], 7, (H[0], H[1], H[2] + .05), cap=ROSS); k.ball(0xffb04a, (H[0], H[1] + .066 * s, H[2] + .05), (.022, .036, .022), 0, m='g')
# ---------- Pferde ----------
def sattel39(k, c=HO):
    """Hoher Holzsattel: vorn und hinten Bögen mit Goldblech"""
    for z, h, q in ((.105, .7, 1), (-.165, .69, -1)): two(k, [(-.085, .565, z), (.085, .565, z), (.07, .645, z + .01 * q), (0, h, z + .015 * q), (-.07, .645, z + .01 * q)], [(0, 1, 2, 3, 4)], GO); z_ = z + .017 * q; two(k, [(-.03, .62, z_), (.03, .62, z_), (0, .665, z_ + .002 * q)], [(0, 1, 2)], GR)
def ross39(k, c=0x8a5a34, mane=ROSS, saum=GO, zacken=FEL, lang=False, low=.31, quast=T, sattel=True, **kw):
    """Steppenpferd: gedrungen, dichte Mähne, Filzdecke mit Pelzzotten"""
    pferd(k, c, mane, dick=1.08, **kw)
    if lang: k.st.append(k.st[-1] @ Matrix.Diagonal((1.03, 1.05, 1, 1))); decke(k, [(-.33, .118), (-.24, .15), (-.04, .142), (.18, .142), (.305, .108)], .2, T, saum, zacken); k.st.pop()
    else: decke(k, [(-.2, .118), (.14, .13)], low, T, saum, zacken)
    zaum(k, LED2, GO); gurt(k, LED2, quast, 3); sattel and sattel39(k); return SY
bn = lambda c, s=LED2, w=1.03, wd=None: lambda k: hose(k, c, s, w, wd)
zi = lambda *f: lambda k, s, E, H: [g(k, s, E, H) for g in f]
PZ = lambda c=T, p=FEL, w=1., f=None: a_(c, f, w, stulpe(p, 1.12, .3, .75))           # Ärmel mit Pelzstulpe
V39 = Volk(39, H39,
    bein={'*': bn(BRA), 'worker': bn(OCK), 'worker_1': bn(BRA, LED2, 1.05, CR), 'spear': bn(CR), 'spear_1': bn(ROST, LED2, 1.05, FEL2), 'sword': bn(BRA, LED2, 1.05, CR), 'sword_1': bn(LED2, LED, 1.06, EIS2), 'archer': bn(ROST), 'archer_1': bn(CR, LED2, 1.05, FEL2), 'xbow': bn(OCK), 'healer': bn(CR), 'banner': bn(ROST, LED2, 1.05), 'gunner': bn(BRA), 'musk': bn(CR, LED2, 1.05), 'skirm': bn(ROST), 'gren': bn(LED, LED2, 1.06, CR), 'keg': bn(OCK, LED2, 1.06)},
    arm={'*': PZ(), 'worker': a_(CR, zier=stulpe(T)), 'worker_1': PZ(T, FEL3), 'scout': PZ(T, 0xa8602e), 'spear': a_(OCK, zier=stulpe(T)), 'spear_1': PZ(T, FEL2, 1.03), 'sword': a_(H39, None, 1.05, stulpe(GO, 1.1, .35, .6)), 'sword_1': a_(EIS, None, 1.05, stulpe(GO, 1.1)), 'archer': a_(ROST, zier=stulpe(LED)), 'archer_1': PZ(T, FEL, 1.02), 'xbow': a_(BRA, zier=stulpe(T)), 'healer': a_(CR, zier=stulpe(T, 1.1)), 'banner': PZ(T, FEL3, 1.03), 'knight': a_(EIS, None, 1.05, stulpe(GO, 1.1)), 'rider': a_(OCK, zier=stulpe(LED)), 'rider_1': PZ(T, FEL2, 1.03),
         'gunner': a_(ROST, zier=stulpe(LED)), 'musk': PZ(T, FEL3, 1.02), 'skirm': a_(CR, zier=stulpe(LED)), 'gren': a_(T, None, 1.08, stulpe(LED, 1.12)), 'keg': a_(H39, None, 1.08, stulpe(LED, 1.1)), 'drag': PZ(T, FEL)},
    rumpf={'*': lambda k: kaftan(k), 'worker': lambda k: (kaftan(k, T, FEL3, 1., LED, False, None, CR), tasche(k, LED, -1)), 'worker_1': lambda k: (kaftan(k, T, FEL, 1.03, GO, True, None, CR), schuerze(k, LED, .11, .15, .085, .13)), 'scout': lambda k: (kaftan(k, T, FEL, .99, LED2, False, None, CR), strap(k, 1, LED, .026)),
           'spear': lambda k: kaftan(k, T, FEL3, 1., LED, True, None, CR), 'spear_1': lambda k: (kaftan(k, T, FEL2, 1.04, LED2), lamellen(k, 1.05, LED, 0x7d5238, False)), 'sword': lambda k: (kaftan(k, T, FEL, 1.04, LED2, True, None, GO), scheide(k)), 'sword_1': lambda k: (kaftan(k, T, FEL2, 1.05, GO), lamellen(k, 1.07), scheide(k)),
           'archer': lambda k: kaftan(k, T, FEL, .98, LED, False, None, CR), 'archer_1': lambda k: (kaftan(k, T, FEL2, 1.03, GO), pelzkragen(k, FEL)), 'xbow': lambda k: (kaftan(k, T, FEL3, 1.02, LED2, False, None, ROST), strap(k, 1, LED, .03)), 'healer': lambda k: (kaftan(k, CR, T, 1.04, T, True, None, GR), perle(k, GO, (.0, .36, .088), .02)), 'banner': lambda k: (kaftan(k, T, FEL3, 1.05, GO), fq(k, [(-.04, .37, .092), (0, .33, .1), (.04, .37, .092), (0, .4, .086)], (0, 0, 1), GO, jit=0)),
           'knight': lambda k: (kaftan(k, T, FEL2, 1.05, GO, False), lamellen(k, 1.08, EIS, GO)), 'rider': lambda k: kaftan(k, T, FEL3, 1., LED, False, None, CR), 'rider_1': lambda k: (kaftan(k, T, FEL2, 1.04, LED2, False), lamellen(k, 1.05, LED, 0x7d5238), scheide(k)),
           'gunner': lambda k: (kaftan(k, T, FEL, 1.04, LED2, False, None, CR), strap(k, 1, LED, .03), tasche(k, LED, -1)), 'musk': lambda k: (kaftan(k, T, FEL2, 1.03, GO), strap(k, 1, LED2, .026, f=1.03), tasche(k, LED, -1)), 'skirm': lambda k: (kaftan(k, T, FEL3, 1., LED, False, None, ROST), strap(k, 1, LED, .024)), 'gren': lambda k: (kaftan(k, T, FEL, 1.07, LED2, False, None, CR), schuerze(k, LED, .13, .17, .1, .128)), 'drag': lambda k: (kaftan(k, T, FEL, 1.02, LED2, False), strap(k, 1, CR, .026)), 'keg': lambda k: (kaftan(k, T, FEL3, 1.06, LED2, False, None, OCK), schuerze(k, LED, .13, .16, .1, .13))},
    kopf={'*': lambda k: spitzkappe(k), 'worker': lambda k: spitzkappe(k, ROST, FEL3, 0, .72, False), 'worker_1': lambda k: fuchsmuetze(k, FEL, T, 1), 'scout': lambda k: fuchsmuetze(k), 'spear': lambda k: spitzkappe(k, T, FEL, 1, .78, True, OCK), 'spear_1': lambda k: spangenhelm(k, EIS2, None, 1, True, LED), 'sword': lambda k: schopf(k), 'sword_1': lambda k: spangenhelm(k, EIS, T, 1), 'archer': lambda k: spitzkappe(k, T, FEL3, 0, .76), 'archer_1': lambda k: spitzkappe(k, OCK, FEL2, 1, .84, True, T), 'xbow': lambda k: fuchsmuetze(k, FEL3, ROST, 1), 'healer': hohekrone, 'banner': lambda k: spangenhelm(k, EIS2, None, 1, True, FEL, .74), 'knight': lambda k: spangenhelm(k, EIS, T, 1, True, EIS2, .73), 'rider': lambda k: spitzkappe(k, T, FEL, 1, .8, True, CR), 'rider_1': lambda k: wolfshaube(k),
          'gunner': lambda k: kopftuch39(k, OCK, T, 2), 'musk': lambda k: fuchsmuetze(k, FEL2, T, 1), 'skirm': lambda k: wolfshaube(k, FEL3, 0), 'gren': lambda k: spangenhelm(k, EIS2, None, 2, False, LED, .68), 'drag': lambda k: spitzkappe(k, T, FEL2, 1, .82, True, GO), 'keg': lambda k: kopftuch39(k, ROST, CR, 2)},
    ruecken={'*': lambda k: None, 'worker': lambda k: ruecklast(k, OCK, (.17, .13, .08), .25), 'spear': lambda k: wolfsfell(k, FEL3, .24), 'spear_1': lambda k: umhang(k, T, .28), 'sword': lambda k: wolfsfell(k), 'sword_1': lambda k: umhang(k, T, .33, .13, FEL2), 'archer': lambda k: gorytos(k, 3, False), 'archer_1': lambda k: (gorytos(k, 4), cape(k, T, 't', .24, .11)), 'xbow': lambda k: gorytos(k, 3, False), 'healer': lambda k: cape(k, T, 't', .32, .12), 'banner': lambda k: umhang(k, T, .34, .13, FEL3), 'knight': lambda k: umhang(k, T, .27, .135, FEL2), 'rider': lambda k: wolfsfell(k, FEL, .22), 'rider_1': lambda k: gorytos(k, 3), 'scout': lambda k: gorytos(k, 3), 'musk': lambda k: cape(k, T, 't', .25, .115), 'skirm': lambda k: wolfsfell(k, FEL3, .26), 'drag': lambda k: gorytos(k, 3, False)},
    schild={'*': lambda k, p, ry: schild39(k, p, ry, .12), 'spear': lambda k, p, ry: schild39(k, p, -.35, .135, (T, T, T, T, T, T, T, T, T), HO), 'spear_1': lambda k, p, ry: schild39(k, p, -.35, .15, (T,), GO, GO), 'sword': lambda k, p, ry: schild39(k, p, -.35, .14, (T, T, ROST), LED, GO, False), 'sword_1': lambda k, p, ry: schild39(k, p, -.35, .152, (T,), GO, GR), 'rider': lambda k, p, ry: schild39(k, p, ry, .115, (T,), HO, GO, False), 'knight': lambda k, p, ry: schild39(k, p, ry, .13, (T,), GO, GR, False)},
    speer={'*': speer39, 'spear_1': lambda k, H: speer39(k, H, 1.12, 1.2, ROSS), 'rider': lambda k, H: speer39(k, H, 1.05, 1.0, T), 'rider_1': lambda k, H: speer39(k, H, 1.18, 1.1, None, T)}, klinge={'*': spatha, 'sword': lambda k, H: spatha(k, H, .4), 'sword_1': lambda k, H: spatha(k, H, .48, .038)}, lanze=lambda k, H: speer39(k, H, 1.3, 1.25),
    bogen=dict(L=.28, wood=0x7a4630, tip=CR), armbrust=xbow, signal=horn39, stab=stab39, linke={'healer': trommel39, '*': lambda k, H: None}, fahne=fahne39, bombe=topf39,
    gewehr={'gunner': dict(L=.52, r=.021, lunte=True, stock=HO, metal=0xa87428), 'musk': dict(L=.72, r=.0148, lunte=True, stock=HO), 'skirm': dict(L=.8, r=.012, stock=0x6a4024), 'drag': dict(L=.44, r=.016, stock=HO)},
    fass=lambda k: (lat(k, [(.09, 0), (.125, .07), (.125, .15), (.09, .225)], [HO, T, HO], 9, cap=0x2a1c18), [lat(k, [(.128, y), (.128, y + .016)], GO, 9, cap=False) for y in (.055, .15)], funke(k, LUNTE)),
    ross={'*': ross39, 'scout': lambda k: ross39(k, 0xb98a5a, 0x4a3426, CR, None, sattel=False), 'rider': lambda k: ross39(k, 0x8a5a34, ROSS, CR, FEL3), 'rider_1': lambda k: ross39(k, 0x5a3a2a, 0x1a1210, GO, FEL2, sock=0xe6dcc8), 'knight': lambda k: (ross39(k, 0x3f302a, 0x1a1210, GO, None, True, quast=None, sattel=False), rossstirn(k, GO))[0], 'drag': lambda k: ross39(k, 0xcfc2ac, 0x6a5a4c, ROST, None, sattel=False)},
    sitz={'*': (BRA, LED2), 'scout': (OCK, LED2), 'rider': (CR, LED2), 'rider_1': (T, LED2), 'knight': (EIS2, LED2), 'drag': (ROST, LED2)})
G39 = globals()
# ====================================================================== eigene Einheit: Reiterbogenschütze (Haltung wie u_f15: Bogen links, Pfeil rechts)
def u_f39(k):
    ross39(k, 0xa5693c, 0x2a1a14, GO, CR, blesse=CR)
    with k.at((0, SY, SZ_)): kaftan(k, T, FEL2, 1.03, GO, False, None, GO); pelzkragen(k, FEL); spitzkappe(k, T, FEL2, 1, .86, True, OCK); gorytos(k, 5); schlauch(k, [FEL, CR], [(.0, .4, -.085), (.03, .3, -.15), (.04, .14, -.17)], [.02, .036, .003], 4); rlegs(k, CR, LED2)
    G = lambda k, s, E, H: stulpe(LED, 1.1, .3, .75)(k, s, E, H); arms(k, lambda k: (bowR(k, T, 't', H39), G(k, 1, (.055, -.075, -.015), (-.035, -.05, .085))), lambda k: (bowL39(k, T, 't', H39, .32, 0x7a3a28, True, CR), G(k, -1, (-.03, -.05, .08), (-.005, -.04, .19))), SY, SZ_)
def p_lasso(k):
    """Schlinge um das gefangene Opfer: liegt waagerecht auf Bauchhöhe, Knoten vorn, loses Ende nach +z"""
    k.cull = False; k.ao = .1; r, y, n = .34, .42, 16; P = [(math.sin(a) * r, y + .012 * math.sin(a * 3), math.cos(a) * r) for a in [.12 + i / n * (TAU - .2) for i in range(n + 1)]]; schlauch(k, 0xdcc08a, P, [.021] * (n + 1), 5, anfang=True, ende=True)
    [k.tube(0xc09a5e, [(math.sin(a) * (r + dr), y + dy, math.cos(a) * (r + dr)) for dr, dy in ((-.026, 0), (0, .026), (.026, 0), (0, -.026), (-.026, 0))], .006, 3) for a in (.6, 1.6, 2.6, 3.7, 4.7, 5.7)]
    k.ball(0xc09a5e, (.01, y, r + .005), (.05, .046, .045), 0); schlauch(k, 0xdcc08a, [(.012, y, r + .01), (.03, y + .02, r + .1), (.0, y - .05, r + .2), (.03, y - .1, r + .3)], [.021, .02, .019, .017], 5, ende=True); [stange(k, 0xf0dfb8, (.03, y - .1, r + .3), (.03 + q, y - .15, r + .345), .009, 3, .3) for q in (-.03, .0, .03)]
def g39(k):
    """Leibwache des Khans: Goldspangenhelm mit dichtem Rossbusch"""
    spangenhelm(k, STA, None, 1, True, None, .72); busch(k, (0, .7, -.004), .16, .05, T, 6)
SPAET = copy.copy(V39); SPAET.kopf = {**V39.kopf, 'rider_1': lambda k: spangenhelm(k, STA, None, 2, True, EIS2, .7)}      # der Kürassier trägt Helm statt Wolfshaube, sein Rosshaarbusch sitzt darauf
def eine(r): return ungleich(sparsam(figur(V39, r), G39))
ALL = {n: U(eine(r)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f39{'_1' if r.endswith('_1') else ''}"]} | {'u_f39': U(sparsam(u_f39, G39)), 'p_lasso': U(p_lasso)} | spaete(SPAET, g39, EIS, LED2, G39)
