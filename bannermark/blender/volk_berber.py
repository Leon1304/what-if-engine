# Trachten des Volkes 43 Berber (Imazighen, Imuhagh), siehe tracht.py: weite Gewänder mit gestickter Rautenborte und gekreuzten Riemen, Gesichtsschleier (Tagelmust), Burnus mit Spitzkapuze,
# Strohhüte aus dem Rif, rote Filzkappen, hohe weiße Lederschilde und doppelt gerundete Adargas, Eisenspeere, Breitschwerter, lange Flinten mit Silberringen.
# Dazu die eigene Einheit u_f43 (Kamelspeerreiter der Imuhagh auf dem weißen Mehari mit Kreuzsattel).
from tracht import *
from neuvolk import spaete, sparsam
from schlank import ringe_s as ringe, stange, schlauch, kiste, rohr
import spaet as SP
H43, HA43 = 0xa8703f, 0x1b1210
KA, KR, IND, IND2, ROT, GE, GO, LED, LED2, HO, SI = 0xf7f2e7, 0xdccdb0, 0x2a3a78, 0x1e2a58, 0xa5302a, 0xe5a52e, 0xd9b04a, 0x8a4a2c, 0x5a3020, 0x7a4c2c, 0xccd2d8
STA, STA2, KET, SCH, BRA, SW = 0xd3d8dd, 0xa9b0b8, 0x7d858e, 0xd9bd74, 0x9c6b45, 0x2b2624
# ---------- Rumpf ----------
def raute(k, x, y, z, a, b, c): two(k, [(x - a, y, z), (x, y - b, z), (x + a, y, z), (x, y + b, z)], [(0, 1, 2, 3)], c, mt(c))
def gewand(k, c=T, borte=KA, w=1., gurt=ROT, lang=True, unter=None, stick=True):
    """Weites Gewand: gestickter Halsausschnitt mit Rauten, Saumborte, gewebter Gürtel mit Fransen"""
    u = unter or c; torso(k, c, mt(c), u, mt(u), gurt, w, lang); y0, r = (.05, .15) if lang else (.115, .128)
    lat(k, [(r * w * 1.006, y0 - .002), (r * w * .98, y0 + .024)], borte, 8, s=(1, 1, .82), cap=False)
    if stick: two(k, [(-.048, .412, .083 * w), (.048, .412, .083 * w), (.0, .3, .096 * w)], [(0, 2, 1)], borte, mt(borte)); raute(k, 0, .378, .096 * w, .016, .026, ROT if borte != ROT else GE)
    two(k, [(.02, .235, .09 * w), (.055, .235, .083 * w), (.06, .12, r * .8 * w), (.02, .12, r * .84 * w)], [(0, 1, 2, 3)], gurt, mt(gurt))
def kreuz(k, c=KA, w=1.): [strap(k, e, c, .026, f=w, o=.004 + .002 * e) for e in (1, -1)]
def dschellaba(k, c=T, streif=KA, w=1., gurt=LED):
    """Längs gestreifter Kittel"""
    torso(k, c, mt(c), c, mt(c), gurt, w, True); [two(k, [(x * .62, .415, .07 * w), (x * .62 + .018, .415, .07 * w), (x * 1.25 + .024, .055, .131 * w - abs(x) * .16), (x * 1.25, .055, .131 * w - abs(x) * .16)], [(0, 1, 2, 3)], streif, mt(streif)) for x in (-.085, -.012, .06)]; [two(k, [(x * .62, .415, -.074 * w), (x * .62 + .018, .415, -.074 * w), (x * 1.25 + .024, .055, -.131 * w + abs(x) * .16), (x * 1.25, .055, -.131 * w + abs(x) * .16)], [(0, 1, 2, 3)], streif, mt(streif)) for x in (-.07, .05)]
def burnus(k, c=KA, l=.31, w=.125, saum=None):
    """Wollener Umhang, vorn geschlossen, Kapuze liegt im Nacken"""
    cape(k, c, mt(c), l, w, flare=1.5); lat(k, [(.15, .35), (.118, .405), (.062, .447)], c, 8, ph=PI / 8, s=(1, 1, .86), cap=False, m=mt(c)); saum and two(k, [(-w * 1.5, .418 - l, -.143), (0, .424 - l, -.168), (w * 1.5, .418 - l, -.143), (w * 1.46, .45 - l, -.137), (0, .456 - l, -.162), (-w * 1.46, .45 - l, -.137)], [(0, 1, 4, 5), (1, 2, 3, 4)], saum, mt(saum))
def kapuze_ab(k, c=KA): lat(k, [(.07, 0), (.045, .07), (0, .15)], c, 5, (0, .42, -.075), rx=-2.4, cap=False, m=mt(c))
def dolch(k):
    """Krummdolch in Silberscheide an der Seite"""
    k.tube(SI, [(-.07, .27, .094), (-.105, .2, .098), (-.09, .14, .105)], [.013, .017, .006], 4)
def kette(k, w=1.05, c=KET, c2=STA2): ringe(k, c, c2, 3, w); lappen(k, c, 7, w, .07, .003, .225)
def wams(k, c=KA, c2=LED, w=1.05): ringe(k, c, c2, 3, w); lappen(k, c, 7, w, .075, .003, .225)
def bandelier(k, n=4, c=LED): strap(k, -1, c, .036, f=1.04); [k.box(SI, (.052 - i * .034, .366 - i * .034, .094), (.013, .032, .014), (0, 0, -.75), b=0) for i in range(n)]
# ---------- Kopf ----------
def kopf(k, bart_=True): head(k, H43, HA43, HA43 if bart_ else None, hairs=True)
def tagelmust(k, c=IND, c2=None, hoch=0., ende=True, latz=True, schmuck=None):
    """Tagelmust: das Tuch bedeckt Kopf, Nase, Mund und Hals, nur die Augen bleiben frei; hoher Wulst, loses Ende über den Rücken"""
    head(k, H43, HA43, None, hairs=False); c2 = c2 or c; h = hoch; m, m2 = mt(c), mt(c2)
    lat(k, [(.09, .42), (.1, .465), (.094, .517)], c2, 8, (0, 0, .002), PI / 8, cap=False, m=m2); lat(k, [(.096, .55), (.133, .57), (.14, .605 + h * .4), (.108, .65 + h), (.05, .672 + h)], [c, tint(c, 1.18) if c != T else c, c, tint(c, 1.1) if c != T else c], 8, (0, 0, -.008), PI / 8, cap=c, m=m)
    R = [(-.075, .566, .143), (-.045, .588 + h * .2, .149), (-.01, .608 + h * .4, .147), (.03, .634 + h * .7, .131), (.056, .642 + h, .122)]; two(k, [(x + q, y, math.sqrt(max(0, r * r - (x + q) ** 2)) + .0) for x, y, r in R for q in (-.02, .02)], [(i, i + 1, i + 3, i + 2) for i in (0, 2, 4, 6)], c2 if c2 != c else (KA if c == T else tint(c, 1.5)), m2 if c2 != c else 'v')
    if latz: lat(k, [(.16, .35), (.13, .405), (.08, .447)], c2, 8, ph=PI / 8, s=(1, 1, .88), cap=False, m=m2)
    q = .25 if ende is True else ende or 0
    if ende: two(k, [(-.03, .57, -.125), (.035, .57, -.125), (.05, .4, -.152), (.055, q, -.165), (-.02, q, -.165), (-.03, .4, -.152)], [(0, 1, 2, 5), (5, 2, 3, 4)], c2, m2)
    schmuck and (raute(k, 0, .612 + h * .4, .15, .02, .024, schmuck),)
def spitzkapuze(k, c=KA, rand=None, bart_=True):
    """Aufgesetzte Wollkapuze der Bergbewohner: rund am Kopf, weicher Zipfel fällt nach hinten"""
    kopf(k, bart_); nackentuch(k, c, .6, .2, .1, .14, .03, 6, .7); lat(k, [(.114, .55), (.116, .6), (.082, .65), (.04, .668)], c, 8, (0, 0, -.008), PI / 8, m=mt(c)); k.rod(c, (0, .632, -.05), (0, .6, -.185), .05, 5, .25, m=mt(c)); rand and lat(k, [(.117, .55), (.117, .574)], rand, 8, (0, 0, -.002), PI / 8, cap=False, m=mt(rand))
def strohhut(k, band=T, r=.19, c=SCH, bart_=True, bommel=ROT):
    """Breiter Strohhut aus dem Rif mit Wollbommeln"""
    kopf(k, bart_); krempe(k, .572, r, c, band, .09, .092, None, 10, -.012); bommel and [k.cone(bommel, (math.sin(a) * r * .72, .574, math.cos(a) * r * .72), .024, .034, 4, m=mt(bommel)) for a in (.5, 1.7, 2.9, 4.1, 5.4)]
def kopftuch(k, c=T, c2=KA):
    """Frauenkopftuch mit Silberschmuck an der Stirn"""
    head(k, H43, HA43, None, hairs=True); glocke(k, [(.097, .55), (.1, .6), (.07, .645), (0, .658)], c, 8, m=mt(c)); nackentuch(k, c, .59, .24, .1, .145, .045, 6, .72); lat(k, [(.103, .562), (.105, .586)], c2, 8, (0, 0, -.004), cap=False, m=mt(c2)); [raute(k, x, .565, .106 - abs(x) * .22, .014, .02, SI) for x in (-.045, 0, .045)]
def kappe(k, c=ROT, wickel=KA, bart_=True, h=.7):
    """Rote Filzkappe, unten mit einem Tuch umwunden, schwarze Quaste"""
    kopf(k, bart_); lat(k, [(.095, .535), (.124, .558), (.12, .596), (.09, .612)], wickel, 8, (0, 0, -.004), PI / 8, cap=False, m=mt(wickel)); lat(k, [(.092, .59), (.078, h - .015), (.05, h)], c, 8, (0, 0, -.004), PI / 8, m=mt(c)); k.rod(SW, (0, h - .005, -.01), (-.055, h - .06, -.075), .012, 4, 1.8)
def schopf(k, band=KA):
    """Geschorener Kopf mit Stirnband und Seitenzopf"""
    head(k, H43, HA43, HA43, hairs=False); lat(k, [(.088, .562), (.09, .59)], band, 8, (0, 0, .002), cap=False, m=mt(band)); lat(k, [(.05, .6), (.03, .63)], HA43, 6, (0, 0, -.02)); k.rod(HA43, (-.06, .6, -.03), (-.1, .45, -.05), .02, 5, .5)
def helm(k, c=STA, wickel=T, spitze=.74, feder_=None):
    """Rundhelm mit Wangenklappen, umwunden mit einem Tuch, Kettenschutz im Nacken"""
    kopf(k); lat(k, [(.1, .535), (.102, .585), (.08, .65), (.03, spitze - .04), (0, spitze)], [c, c, tint(c, .9), GO], 8, (0, 0, -.004), PI / 8); nackentuch(k, KET, .555, .17, .1, .138, .03, 6, .7); lat(k, [(.104, .54), (.128, .562), (.11, .594)], wickel, 8, (0, 0, -.004), PI / 8, cap=False, m=mt(wickel)); feder_ and busch(k, (0, spitze - .03, -.004), .11, .032, feder_)
# ---------- Schilde und Waffen ----------
LANGS = [(-.31, -.5), (.31, -.5), (.36, -.4), (.27, .02), (.3, .4), (.22, .5), (-.22, .5), (-.3, .4), (-.27, .02), (-.36, -.4)]
def lederschild(k, p, ry, h=.42, c=KA, zier=T, quasten=False):
    """Hoher Schild aus weißem Oryxleder, tailliert, unten breiter, mit Rauten- und Streifenzier; Rückseite in Spielerfarbe"""
    form(k, p, ry, [(x * h, y * h) for x, y in LANGS], c, LED, 1.07, .022, T)
    k.st.append(k.st[-1] @ Matrix.Translation(p) @ Matrix.Rotation(ry, 4, 'Y')); f = lambda P, q, z, m=None: k.add([(x * h, y * h, z) for x, y in P], [tuple(range(len(P)))], q, m or mt(q), jit=.01)
    f([(-.15, .06), (0, -.2), (.15, .06), (0, .32)], zier, .026); f([(-.055, .06), (0, -.04), (.055, .06), (0, .16)], KA if zier != KA else ROT, .029); [f([(-.24, y), (.24, y), (.24, y + .045), (-.24, y + .045)], ROT, .014) for y in (-.4, .37)]; f([(-.2, -.32), (.2, -.32), (0, -.22)], IND, .02)
    if quasten: [k.cone(q, (x * h, -.5 * h, .0), .017, -.075, 4, m=mt(q)) for x, q in ((-.28, ROT), (0, T), (.28, ROT))]
    k.st.pop()
def adarga(k, p, ry, r=.14, c=T, c2=KA, quasten=True):
    """Doppelt gerundeter Lederschild mit Einschnitt oben und unten"""
    form(k, p, ry, [(x * r, y * r) for x, y in ((0, -.86), (.42, -1.), (.86, -.72), (.92, .0), (.86, .72), (.42, 1.), (0, .86), (-.42, 1.), (-.86, .72), (-.92, 0), (-.86, -.72), (-.42, -1.))], c, LED, 1.08, .024, T)
    k.st.append(k.st[-1] @ Matrix.Translation(p) @ Matrix.Rotation(ry, 4, 'Y')); [k.add([(r * a, 0, z), (0, r * b, z), (-r * a, 0, z), (0, -r * b, z)], [(0, 1, 2, 3)], q, mt(q), jit=.01) for a, b, z, q in ((.5, .62, .024, c2), (.24, .3, .027, ROT if c2 != ROT else KA))]; quasten and [k.cone(ROT, (x, -r * .96, .0), .016, -.06, 4) for x in (-r * .42, r * .42)]; k.st.pop()
def breitschwert(k, H, L=.38, ang=.5): swordw(k, H, L, .044, STA, LED, ang)
def flissa(k, H, L=.42, ang=.5): swordw(k, H, L, .03, STA, GO, ang, True)
def speer43(k, H, L=1.0, s=1., wimpel=None, eisen=False):
    """Speer mit breitem Weidenblatt; eisen = ganz aus Eisen mit Messingringen (Allagh)"""
    b, a = schaft(k, H, L, -.26, STA2 if eisen else HO, .0115 if eisen else .0125); klinge_(k, b, a, [(-.011, -.03), (.011, -.03), (.036 * s, .07 * s), (.026 * s, .15 * s), (0, .25 * s), (-.026 * s, .15 * s), (-.036 * s, .07 * s)], STA, .013); k.cyl(T, (b[0], b[1] - .1, b[2] - .01), .021, .075, 5, 1.1, m='t'); eisen and [k.cyl(GO, (b[0], b[1] - y, b[2] - y * .1), .019, .022, 5) for y in (.16, .52)]
    wimpel and two(k, [(b[0], b[1] - .1, b[2] - .012), (b[0], b[1] - .24, b[2] - .024), (b[0] - .012, b[1] - .17, b[2] - .3)], [(0, 1, 2)], wimpel, mt(wimpel))
def fahne43(k, H):
    """Breites Tuch mit Rautenreihe, Zackensaum und Fransenspitzen"""
    x, y, z = mast_(k, H, 1.2, c=HO, knauf=GO); y -= .05; F = lambda u: z - .03 * math.sin(u * 7); q = lambda u, v: (x - u, y - v, F(u)); W, h = .54, .4; n = 3
    for i in range(n): a, b = W * i / n, W * (i + 1) / n; two(k, [q(a, 0), q(b, 0), q(b, h), q(a, h)], [(0, 1, 2, 3)], T, 't'); two(k, [q(a, h), q(b, h), q((a + b) / 2, h + .1)], [(0, 1, 2)], (KA, ROT, KA)[i])
    for e in (1, -1):
        g = lambda u, v, o: (x - u, y - v, F(u) + e * o)
        for i in range(n): c = W * (i + .5) / n; [k.add([g(c - a, h * .5, o), g(c, h * .5 - b, o), g(c + a, h * .5, o), g(c, h * .5 + b, o)], [(0, 1, 2, 3) if e > 0 else (3, 2, 1, 0)], cc, mt(cc), jit=.01) for a, b, o, cc in ((.078, .13, .012, KA), (.045, .075, .016, ROT if i != 1 else IND))]
def horn43(k, H): k.tube(SI, [(H[0], H[1], H[2] - .05), (H[0], H[1] + .07, H[2] + .14), (H[0], H[1] + .15, H[2] + .3)], [.009, .012, .038], 6); two(k, [(H[0], H[1] + .03, H[2] + .06), (H[0], H[1] + .1, H[2] + .2), (H[0], H[1] - .03, H[2] + .19), (H[0], H[1] - .09, H[2] + .06)], [(0, 1, 2, 3)], T, 't')
def stab43(k, H): x, y, z = stab_(k, H, .64, c=HO); k.tube(HO, [(x, y - .01, z), (x + .05, y + .03, z), (x + .04, y + .1, z), (x - .03, y + .115, z)], .013, 4); licht(k, (x, y + .055, z), .048); k.cyl(T, (x, y - .1, z), .021, .06, 5, m='t')
def tontopf(k, H, s=1.): lat(k, [(.02 * s, -.08), (.058 * s, -.025), (.05 * s, .02), (.026 * s, .035), (.03 * s, .055)], [0xb86a3e, T, 0xb86a3e, KA], 7, (H[0], H[1], H[2] + .05), cap=0x2a1c18); k.ball(0xffb04a, (H[0], H[1] + .07 * s, H[2] + .05), (.022, .036, .022), 0, m='g')
def moukahla(k, p, L=.9, r=.0125, ringe=4, **kw):
    """Lange Steinschlossflinte: Silberringe am Lauf, breiter Kolben mit Beineinlage"""
    musket(k, p, L=L, r=r, stock=kw.get('stock', 0x5e3420), metal=kw.get('metal', 0x6d757d), brass=SI, bay=kw.get('bay', False), lunte=kw.get('lunte', False)); x, y, z = p; [k.box(SI, (x, y + .009, z + L * (.2 + .16 * i)), (.04, .05, .02), b=0) for i in range(ringe)]; plate(k, [(-.165 + z, y + .018), (-.12 + z, y + .02), (-.13 + z, y - .06), (-.2 + z, y - .085), (-.215 + z, y - .03)], .042, KR, x=x)
# ---------- Reittiere ----------
def decke43(k, saum=KA):
    """Lange Schabracke, hinten breiter und höher als LANG, damit das Hinterteil nicht durchsticht"""
    k.st.append(k.st[-1] @ Matrix.Diagonal((1, 1.05, 1, 1))); decke(k, [(-.33, .115), (-.24, .142), (-.04, .135), (.18, .136), (.305, .1)], .2, T, saum, ROT); k.st.pop()
def ross43(k, c=0xb9afa2, mane=0x3a3230, lang=False, **kw):
    """Berberpferd: kräftiger Hals, roter hoher Sattel, bestickte Decke mit Zacken, Brustriemen mit Quasten"""
    pferd(k, c, mane, **kw); decke43(k) if lang else decke(k, [(-.24, .115), (-.1, .118), (.14, .122)], .3, T, KA, ROT); k.box(ROT, (0, .585, -.155), (.15, .1, .03), (-.2, 0, 0), b=0); lang or k.box(ROT, (0, .585, .115), (.07, .09, .03), (.2, 0, 0), b=0); zaum(k, ROT, GO); gurt(k, ROT, T, 3); return SY
bn = lambda c, s=LED2, w=1.04, wd=None: lambda k: hose(k, c, s, w, wd)
zi = lambda *f: lambda k, s, E, H: [g(k, s, E, H) for g in f]
AR = lambda c, b=KA, w=1., st=None: a_(c, None, w, zi(oberarm(b, 1.03, .62, .86), stulpe(st)) if st else oberarm(b, 1.03, .62, .86))
V43 = Volk(43, H43, flinte=moukahla,
    bein={'*': bn(KA), 'worker': bn(KR), 'worker_1': bn(IND), 'scout': bn(KR), 'spear': bn(KR), 'spear_1': bn(IND, LED2, 1.05), 'sword': bn(IND), 'sword_1': bn(ROT, LED2, 1.06, KET), 'archer': bn(KR), 'archer_1': bn(KA, LED, 1.04), 'xbow': bn(BRA), 'gunner': bn(KR), 'musk': bn(KA, LED, 1.05), 'skirm': bn(BRA), 'gren': bn(IND2, LED, 1.05), 'keg': bn(KR)},
    arm={'*': AR(T), 'worker': a_(KR), 'worker_1': AR(T, KA), 'scout': a_(KA), 'spear': AR(KA, T), 'spear_1': AR(T, KA, 1.02, LED), 'sword': AR(T, KA), 'sword_1': a_(KET, None, 1.04, stulpe(LED, 1.08)), 'archer': AR(KA, T, 1., LED), 'archer_1': AR(T, KA, 1., LED), 'xbow': a_(BRA), 'healer': a_(KA), 'banner': AR(T, KA), 'knight': a_(KET, None, 1.06), 'rider': AR(KA, T), 'rider_1': AR(IND, KA, 1.02, LED), 'gunner': AR(KA, T), 'musk': AR(KA, T, 1.02), 'skirm': a_(T), 'gren': a_(IND, None, 1.05, stulpe(LED, 1.1)), 'keg': a_(KR, None, 1.05), 'drag': AR(T, KA)},
    rumpf={'*': lambda k: gewand(k), 'worker': lambda k: gewand(k, T, KR, 1., KR, False), 'worker_1': lambda k: (gewand(k, T, KA, 1.03, ROT), schuerze(k, KA, .13, .15, .06, .13), [schuerze(k, ROT, .132, .022, y, z) for y, z in ((.08, .13), (.15, .122))]), 'scout': lambda k: gewand(k, T, KA, .99, LED, False), 'spear': lambda k: (gewand(k, T, KA, 1., ROT), kreuz(k, LED)), 'spear_1': lambda k: (gewand(k, T, KA, 1.03, ROT), wams(k, KA, LED, 1.05)), 'sword': lambda k: (gewand(k, T, KA, 1.02, KA), dolch(k)), 'sword_1': lambda k: (gewand(k, T, GE, 1.04, ROT), kette(k, 1.06), schulter(k, LED)),
           'archer': lambda k: gewand(k, T, KA, .99, LED, False), 'archer_1': lambda k: (gewand(k, T, KA, 1.02, ROT), strap(k, 1, LED, .034)), 'xbow': lambda k: gewand(k, T, KR, 1., LED, False, stick=False), 'healer': lambda k: gewand(k, KA, T, 1.04, T), 'banner': lambda k: (gewand(k, T, KA, 1.04, ROT),), 'knight': lambda k: (gewand(k, T, GE, 1.04, ROT, False), kette(k, 1.07, STA2, KET)), 'rider': lambda k: gewand(k, T, KA, 1., ROT, False), 'rider_1': lambda k: (gewand(k, T, KA, 1.03, ROT, False), wams(k, KA, ROT, 1.05)),
           'gunner': lambda k: (gewand(k, T, KA, 1.03, ROT, False), bandelier(k)), 'musk': lambda k: (gewand(k, T, KA, 1.03, ROT), bandelier(k, 5), dolch(k)), 'skirm': lambda k: dschellaba(k, T, KA, 1.), 'gren': lambda k: (gewand(k, T, IND, 1.05, LED, False), schuerze(k, LED, .13, .18, .1, .12)), 'drag': lambda k: (gewand(k, T, KA, 1.02, ROT, False), kreuz(k, KA, 1.03)), 'keg': lambda k: (gewand(k, T, KR, 1.05, LED, False), schuerze(k, LED, .13, .16, .1, .12))},
    kopf={'*': lambda k: tagelmust(k), 'worker': lambda k: strohhut(k, T), 'worker_1': lambda k: kopftuch(k, IND, KA), 'scout': lambda k: spitzkapuze(k, BRA, T), 'spear': lambda k: tagelmust(k, KA, T), 'spear_1': lambda k: helm(k, STA2, T, .73), 'sword': lambda k: tagelmust(k, T, KA), 'sword_1': lambda k: tagelmust(k, KA, IND, .03, True, True, ROT), 'archer': lambda k: schopf(k, T), 'archer_1': lambda k: tagelmust(k, KA, KA, .0, True, False, T), 'xbow': lambda k: kappe(k, BRA, KR, True, .68), 'healer': lambda k: kopftuch(k, T, KA), 'banner': lambda k: tagelmust(k, IND, KA, .03, schmuck=GO), 'knight': lambda k: helm(k, STA2, T, .735), 'rider': lambda k: tagelmust(k, KA, IND, 0, .315), 'rider_1': lambda k: tagelmust(k, IND, T, .02, .315),
          'gunner': lambda k: kappe(k, ROT, T), 'musk': lambda k: tagelmust(k, T, KA, .02, True, False), 'skirm': lambda k: spitzkapuze(k, T, KA), 'gren': lambda k: kappe(k, ROT, IND), 'drag': lambda k: tagelmust(k, KA, T, .02, .315), 'keg': lambda k: strohhut(k, T, .16, SCH, True, None)},
    ruecken={'*': lambda k: None, 'worker': lambda k: ruecklast(k, SCH, (.16, .13, .07), .25), 'archer': lambda k: quiver(k, 3), 'archer_1': lambda k: quiver(k, 5), 'xbow': lambda k: k.box(LED, (.115, .12, -.05), (.035, .14, .07), b=0), 'sword_1': lambda k: cape(k, T, 't', .28, .12), 'banner': lambda k: cape(k, T, 't', .31, .125, flare=1.5), 'knight': lambda k: cape(k, KA, 'v', .27, .13, flare=1.5), 'rider': lambda k: burnus(k, KA, .28, .125, T), 'spear_1': lambda k: cape(k, T, 't', .25, .12), 'scout': lambda k: cape(k, BRA, 'v', .25, .125, flare=1.5), 'healer': lambda k: strap(k, 1, LED, .026), 'skirm': lambda k: ruecklast(k, ROT, (.16, .07, .06), .3), 'drag': lambda k: cape(k, KA, 'v', .24, .12, flare=1.5)},
    schild={'*': lambda k, p, ry: adarga(k, p, ry, .13), 'spear': lambda k, p, ry: lederschild(k, (p[0], p[1] + .02, p[2]), -.35, .37), 'spear_1': lambda k, p, ry: lederschild(k, (p[0], p[1] + .02, p[2]), -.35, .42, T, KA), 'sword': lambda k, p, ry: adarga(k, p, -.35, .145), 'sword_1': lambda k, p, ry: adarga(k, p, -.35, .16, T, GE), 'knight': lambda k, p, ry: adarga(k, p, ry, .14, T, GE), 'rider': lambda k, p, ry: adarga(k, p, ry, .13, KA, T)},
    speer={'*': speer43, 'spear_1': lambda k, H: speer43(k, H, 1.1, 1.15), 'rider': lambda k, H: speer43(k, H, 1.1, 1.05), 'rider_1': lambda k, H: speer43(k, H, 1.2, 1.1, T)}, klinge={'*': breitschwert, 'sword_1': lambda k, H: breitschwert(k, H, .44)}, lanze=lambda k, H: speer43(k, H, 1.3, 1.25, T),
    bogen=dict(L=.29, wood=0x6b4327, rec=False, tip=None), armbrust=xbow, signal=horn43, stab=stab43, linke={'healer': lambda k, H: lat(k, [(.05, 0), (.075, .05), (.06, .07)], [SCH, 0x6f8a3e], 6, (H[0], H[1] - .01, H[2] + .03), cap=0x7fae4a), '*': lambda k, H: None}, fahne=fahne43, bombe=tontopf,
    gewehr={'gunner': dict(L=.54, r=.02, lunte=True, stock=HO, metal=0xa8803c, ringe=1), 'musk': dict(L=.86, r=.0135), 'skirm': dict(L=.94, ringe=3), 'drag': dict(L=.56, r=.015, ringe=2)},
    fass=lambda k: (lat(k, [(.05, 0), (.125, .07), (.12, .15), (.05, .22), (.07, .245)], [0xb86a3e, T, 0xb86a3e, KA], 9, cap=0x2a1c18), funke(k, LUNTE)),
    ross={'*': ross43, 'scout': lambda k: ross43(k, 0x8a5a38, 0x2a1d16), 'rider': lambda k: ross43(k, 0xb9afa2, 0x4a4240), 'rider_1': lambda k: ross43(k, 0x4a332a, 0x1c1512, sock=0xeee4d0), 'knight': lambda k: (ross43(k, 0xd9d2c8, 0x5a504c, True), rossstirn(k, STA2))[0], 'drag': lambda k: ross43(k, 0x7a4a30, 0x1f1512, blesse=0xeee4d0)},
    sitz={'*': (KA, LED), 'scout': (KR, LED), 'rider': (KA, ROT), 'rider_1': (IND, LED), 'knight': (KET, STA2), 'drag': (KA, ROT)})
G43 = globals()
# ====================================================================== eigene Einheit: Kamelspeerreiter der Imuhagh (Haltung wie u_camel, sticht)
FELL = 0xeadcc0
def quaste(k, p, l, c, c2=None):
    """Lange geflochtene Quaste"""
    x, y, z = p; stange(k, c2 or c, p, (x * 1.03, y - l * .62, z), .009, 3, m=mt(c2 or c)); k.cone(c, (x * 1.03, y - l * .58, z), .021, -l * .42, 4, m=mt(c))
def mehari(k, c=FELL):
    """Hochbeiniges weißes Reitkamel: Höcker hinter dem Sattel, geschwungener Hals; Kreuzsattel, Satteltaschen in Spielerfarbe, Quasten"""
    d = tint(c, .86)
    for i, (x, z) in enumerate(((.07, .22), (-.07, .22), (.075, -.24), (-.075, -.24))):
        with k.part(f'leg{i}', (x, .5, z)): stange(k, c, (0, .05, 0), (0, -.22, 0), .05, 5, .56, anfang=True); stange(k, d, (0, -.21, 0), (0, -.47, 0), .03, 4, .85); kiste(k, tint(c, .62), (0, -.5, .012), (.072, .035, .09))
    loft(k, c, [(0, .62, -.35, .035, .045), (0, .62, -.26, .092, .105), (0, .62, -.06, .108, .115), (0, .6, .17, .098, .125), (0, .58, .3, .05, .08)], 7); k.cone(c, (0, .69, -.21), .1, .14, 7)
    schlauch(k, c, [(0, .59, .24), (0, .555, .4), (0, .68, .51), (0, .98, .5)], [.075, .064, .05, .042], 5, ende=True); k.rod(c, (0, .985, .445), (0, .935, .67), .05, 5, .66); [k.cone(c, (q * .036, 1.01, .455), .015, .045, 4) for q in (1, -1)]; [k.box(0x22160f, (q * .037, .975, .545), (.012, .018, .024), b=0) for q in (1, -1)]; stange(k, d, (0, .64, -.34), (0, .36, -.39), .015, 4, 1.5)
    # Kreuzsattel (Tamzak): roter Ledersitz, hohe Rückenlehne, Knauf als dreizackiges Kreuz
    k.box(LED, (0, .705, -.02), (.17, .05, .22), b=0); two(k, [(-.075, .72, -.125), (.075, .72, -.125), (.06, .93, -.187), (0, .985, -.2), (-.06, .93, -.187)], [(0, 1, 2, 3, 4)], ROT); raute(k, 0, .85, -.181, .028, .045, GE)
    stange(k, ROT, (0, .7, .11), (0, .93, .165), .02, 5); [stange(k, ROT, (0, .87, .15), (q * .062, .955, .17), .013, 4) for q in (1, -1)]; [k.ball(GO, p, .014, 0) for p in ((0, .945, .168), (.064, .965, .172), (-.064, .965, .172))]
    for q in (1, -1):                                                   # Satteltaschen mit Fransen, Quasten an Bauchgurt und Tasche
        x = q * .135; V = [(x, .7, -.27), (x, .7, .06), (x + q * .035, .4, .08), (x + q * .035, .4, -.29)]; two(k, V, [(0, 1, 2, 3)], T, 't'); g = lambda a, b: (x + q * (.004 + .035 * b), .7 - .3 * b, -.27 + .33 * a - .01 * b + .02 * b * a * 1.5)
        n = lambda P, cc: k.add(P, [(0, 1, 2, 3) if q > 0 else (3, 2, 1, 0)], cc, mt(cc), jit=.01); n([g(.5, .16), g(.8, .5), g(.5, .84), g(.2, .5)], KA); n([(p[0] + q * .004, p[1], p[2]) for p in (g(.5, .32), g(.66, .5), g(.5, .68), g(.34, .5))], ROT); two(k, [(x + q * .035, .43, -.288), (x + q * .035, .43, .078), (x + q * .037, .395, .078), (x + q * .037, .395, -.288)], [(0, 1, 2, 3)], KA)
        [quaste(k, (x + q * .035, .4, z), l, cc) for z, l, cc in ((-.25, .17, ROT), (-.1, .2, T), (.05, .17, ROT))]
    two(k, [(-.052, .965, .55), (.052, .965, .55), (.047, .94, .6), (-.047, .94, .6)], [(0, 1, 2, 3)], T, 't'); two(k, [(-.056, .985, .49), (.056, .985, .49), (.056, 1.012, .48), (-.056, 1.012, .48)], [(0, 1, 2, 3)], ROT); quaste(k, (0, .9, .53), .12, T, ROT); schlauch(k, ROT, [(0, .935, .6), (.06, .8, .4), (.05, .8, .16)], [.006] * 3, 3)
    k.cone(ROT, (0, .56, .44), .03, -.1, 4); lat(k, [(.071, 0), (.069, .03)], T, 6, (0, .585, .452), rx=.7, cap=False, m='t'); return .475
from eigen import Neu
def imuhar(k): gewand(k, T, KA, 1.05, KA, True, stick=False); kreuz(k, KA, 1.05); [k.box(ROT, (x, y, .096), (.034, .04, .016), b=0) for x, y in ((0, .318),)]
def u_f43(k): sparsam(figur(Neu(V43, {'*': 'rider'}, ross=mehari, rumpf=imuhar, kopf=lambda k: tagelmust(k, IND, None, .035, False, True, SI), arm=AR(T, KA, 1.08), speer=lambda k, H: speer43(k, H, 1.45, 1.25, None, True), schild=lambda k, p, ry: lederschild(k, (p[0] - .015, p[1] + .0, p[2]), ry, .56, KA, T, True), ruecken=lambda k: None, sitz=(T, LED)), 'rider'), G43)(k)
def g43(k): kappe(k, ROT, T, True, .78); SP.schildchen(k, GO, .6, .03, .05, .13)
ALL = {n: U(sparsam(figur(V43, r), G43)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f43{'_1' if r.endswith('_1') else ''}"]} | {'u_f43': U(u_f43)} | spaete(V43, g43, STA, KA, G43)
