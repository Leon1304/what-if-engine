# Eigene Truppen und Spezialeinheiten von Volk 61 Österreicher, Gruppe v61, nach dem Muster von eigen_preussen.py: xbow Tiroler Standschütze · musk Hoch- und Deutschmeister mit Raupenhelm · guard Leibgardist mit Partisanenbajonett ·
# skirm Feldjäger im hechtgrauen Rock · gren Grenadier mit Bärenfellmütze und Säbel · cuir Kürassier mit schwarzem Bruststück · u_sp61a Grenzer im Rock der Spielerfarbe mit Kapuze · u_sp61b Windbüchsenschütze mit Druckflasche als Kolben
from eigen import *
import volk_oesterreicher as M61
from volk_oesterreicher import *
from volk_oesterreicher import V61 as v, G61, G31
ALL = {}
def n61(einheit, rolle, von=None, bau=figur, **feld): ALL[f'u_{einheit}_v61'] = U(sparsam(bau(Neu(v, von, **feld), rolle), [G61, G31, globals()]))
HECHT, SCHW = 0x9aa9b4, 0x26221f
def saebel61(k, p=(-.14, .17, -.05), s=1.): saber(k, p, s)
n61('xbow', 'xbow', None, rumpf=lambda k: (janker(k, GRN, T, 1.03, DLE, .12), koecher27(k, 1)), kopf=lambda k: tirol(k, SCHW, T, .165, HH, B4, None, 'hahn', .13), arm=a_(GRN, None, 1.03), bein=lederhose(HH, WS), ruecken=lambda k: umhang61(k, T, .24, .11))
n61('musk', 'musk', None, rumpf=lambda k: (rock61(k, 1.05), kreuz61(k, 1.05), patro(k), k.box(MSG, (0, .245, .096), (.045, .034, .01), b=0)), kopf=lambda k: raupe(k, T, HB, B3, SCHW, MSG, .15, True), gewehr=dict(L=.86, r=.0145, stock=0x7a4a28, bay=True), arm=AS(WS, T, 1.04, None, HB, 1.22))
n61('guard', 'musk', None, rumpf=lambda k: (rock61(k, 1.06, .05, GOL, 0xb23a30, GOL, 1., T), [k.add([(s * .014, .255, .101), (s * .034, .255, .098), (s * .05, .405, .083), (s * .022, .412, .093)], [(0, 1, 2, 3)[::s]], GOL, jit=0) for s in (1, -1)], strap(k, 1, WS, .034, y1=.205, o=.01, f=1.0), patro(k)), kopf=g61, arm=a_(T, WS, 1.06, stulpe(GOL, 1.2)), bein=bn(WS, SCHW, 1.08, SCHW), gewehr=dict(L=.8, r=.0145, stock=0x4a2a1c, bay=True), ruecken=lambda k: umhang61(k, WS, .3, .12))
n61('skirm', 'skirm', None, rumpf=lambda k: (rock61(k, 1.01, .11, GOL, HECHT, SCHW, .9, HECHT), horn_(k)), kopf=lambda k: kaskett(k, 0x2f5a40, T, HG, B2, GRN, True, True, 'krone'), arm=a_(HECHT, None, 1.02, stulpe(T, 1.2), HG), bein=bn(HECHT, SCHW, 1., SCHW), ruecken=lambda k: deckenrolle(k, T), gewehr=dict(L=.64, r=.018, stock=0xa86a34))
n61('gren', 'gren', None, rumpf=lambda k: (rock61(k, 1.08), kreuz61(k, 1.08), patro(k), saebel61(k, (-.16, .17, -.04), .85)), kopf=lambda k: baer(k, .93, 0x2a1d17, MSG, T, HG, 0xeae4d6, B4, WS, 1.05), arm=AS(WS, T, 1.08, T, HG, 1.25), bein=GAM(1.1), ruecken=lambda k: ranzen(k, FELL, WS2))
n61('cuir', 'knight', {'*': 'knight'}, rumpf=lambda k: (rock61(k, 1.03, .12), lat(k, [(.112, .225), (.125, .285), (.12, .36), (.064, .425)], [0x33383e, 0x3d434a, 0x33383e], 8, ph=PI / 8, s=(1, 1, .92), cap=False), lat(k, [(.114, .222), (.118, .245)], GOL, 8, ph=PI / 8, s=(1, 1, .92), cap=False), strap(k, 1, WS2, .03, y1=.205, o=.036), kron(k, .335, .124, .04)), kopf=lambda k: raupe(k, T, HH, B1, SCHW, MSG, .17, True, True), arm=AS(WS, T, 1.05, T, HH, 1.25), schild=NIX, lanze=lambda k, H: pallasch61(k, H, .52), ruecken=NIX, ross=lambda k: ross61(k, 0x5a3220, 0x17110e, True, WS, 'krone', blesse=WS), sitz=(WS, SCHW))
# ---------- Spezialeinheiten ----------
def grenzkappe(k):
    """Hohe schwarze Filzmütze mit umgeschlagenem Rand, Zunge in Spielerfarbe, langer Schnurrbart und Schläfenzöpfe"""
    kopf61(k, HD, B3); k.tube(B3, [(-.075, .455, .085), (-.03, .485, .1), (0, .478, .103), (.03, .485, .1), (.075, .455, .085)], .012, 3); [k.rod(B3, (s * .088, .54, .03), (s * .1, .4, .045), .016, 4, .6) for s in (1, -1)]
    lat(k, [(.102, .545), (.108, .585), (.1, .6), (.096, .74), (0, .748)], [tint(SCHW, 1.5), SCHW, SCHW, tint(SCHW, 1.2)], 8, (0, 0, -.012), rx=-.06); two(k, [(.02, .735, .062), (.09, .735, .0), (.15, .62, .01), (.14, .54, .03), (.1, .6, .045)], [(0, 1, 2, 4), (2, 3, 4)], T, 't'); k.ball(GOL, (.142, .53, .03), .018, 0)
def kapuzenrock(k):
    """Kurzer Rock in Spielerfarbe mit gelben Litzen, darüber der Mantel mit der auf dem Rücken liegenden, spitzen Kapuze"""
    wams(k, T, None, T, 1.03, GOL); lat(k, [(.146, .1), (.13, .17), (.103, .235)], T, 8, s=(1, 1, .84), cap=False, m='t'); lat(k, [(.149, .096), (.144, .118)], GOL, 8, s=(1, 1, .84), cap=False); [k.box(GOL, (0, y, z), (.1 - i * .012, .014, .01), b=0) for i, (y, z) in enumerate(((.39, .076), (.35, .0845), (.31, .087), (.275, .086)))]
def handschar(k):
    """Krummes Messer quer im Gürtel, weißer Griff mit Ohren, rote Scheide mit Messing"""
    k.beam(0x9a3a2c, (-.07, .205, .108), (.045, .25, .112), .04, .022, 0); k.cone(MSG, (-.088, .196, .106), .022, .05, 4, (0, 0, PI / 2 + .35)); k.beam(WS, (.045, .25, .112), (.1, .3, .108), .024, .02, 0); [k.ball(WS, (.105 + e * .014, .305 - e * .01, .108), .015, 0) for e in (1, -1)]
def kapuzenmantel(k):
    umhang61(k, T, .33, .15, None, -.085); kragen(k, T, .15, .35, .445, 8, GOL); lat(k, [(.1, 0), (.082, .06), (.045, .13), (0, .19)], [GOL, T, T], 6, (0, .425, -.115), rx=PI - .25, m='t', cap=False); k.ball(GOL, (0, .235, -.165), .02, 0)
n61('sp61a', 'gunner', None, rumpf=lambda k: (kapuzenrock(k), handschar(k), strap(k, -1, DLE, .024, y1=.205, o=.008)), kopf=grenzkappe, arm=a_(T, None, 1.04, stulpe(GOL, 1.1), HD), bein=bn(WS2, HIR, 1.06, T), ruecken=kapuzenmantel, gewehr=dict(L=.68, r=.0165, stock=0x8a5230, bay=False), klinge=None)
def windbuechse(k, p, L=.7, r=.017, stock=0x9a5f30, **kw):
    """Windbüchse: der Kolben ist eine dicke, genietete Druckflasche aus Eisen; achteckiger Lauf, Messingkasten, Kugelröhre an der Seite"""
    with k.at(p):
        plate(k, [(-.05, .02), (L * .55, .018), (L * .55, -.008), (.05, -.014), (-.045, -.026)], .034, stock); k.rod(0x5a636c, (0, .03, -.04), (0, .03, L), r, 6, .9); k.box(MSG, (0, .012, .02), (.05, .058, .1), b=0); k.rod(MSG, (.024, .034, .06), (.024, .034, L * .5), .009, 4); k.box(MSG, (0, .02, L * .55), (.04, .05, .022), b=0); k.rod(MSG, (0, -.012, -.05), (0, -.022, -.095), .026, 6)
        S = [(.024, 0), (.058, .03), (.072, .08), (.066, .135), (.034, .175), (0, .18)]; lat(k, S, [0x7d8890, 0x99a4ac, 0x99a4ac, 0x7d8890], 8, (0, -.024, -.085), rx=-PI / 2 - .12, cap=False); lat(k, [(.0745, .07), (.0745, .092)], MSG, 8, (0, -.024, -.085), rx=-PI / 2 - .12, cap=False); k.cone(MSG, (.03, .055, .02), .014, .035, 4)
def korsehut(k):
    """Schwarzer Korsehut: links hoch aufgeschlagene Krempe mit Rosette in Spielerfarbe und grünem Federbusch"""
    kopf61(k, HB, B2, None, False, True); lat(k, [(.1, .548), (.097, .575), (.092, .68), (0, .69)], [T, SCHW, SCHW], 8, (0, 0, -.006)); two(k, [(-.05, .556, .09), (.03, .556, .105), (.13, .556, .08), (.165, .566, .0), (.13, .556, -.085), (.03, .556, -.115), (-.05, .556, -.1)], [(0, 1, 2, 3, 4, 5, 6)], SCHW); two(k, [(-.06, .552, .1), (-.09, .552, .0), (-.06, .552, -.105), (-.115, .7, -.07), (-.125, .735, .0), (-.115, .7, .065)], [(0, 1, 4, 5), (1, 2, 3, 4)], SCHW); k.cyl(T, (-.128, .655, .01), .036, .012, 8, 1, (0, 0, PI / 2), m='t'); k.ball(GOL, (-.137, .655, .01), .014, 0); k.ball(GRN, (-.115, .79, .01), (.032, .085, .032), 0, 0); k.ball(T, (-.115, .72, .01), (.034, .03, .034), 0, 0, m='t')
def flaschenlast(k):
    """Rückengestell mit zwei Ersatzflaschen in Lederhüllen und zusammengerollter Decke"""
    k.box(DLE, (0, .28, -.112), (.22, .17, .03), b=0)
    for s in (1, -1): lat(k, [(.03, .12), (.056, .16), (.062, .26), (.05, .33), (.02, .365), (.02, .4), (0, .405)], [DLE, 0x99a4ac, T, 0x99a4ac, MSG, MSG], 7, (s * .068, .0, -.17), cap=False)
    k.rod(T, (-.12, .425, -.125), (.12, .425, -.125), .034, 6, m='t')
n61('sp61b', 'musk', None, rumpf=lambda k: (rock61(k, 1.02, .07, GOL, 0x2f6a40, SCHW, .95, 0x2f6a40), strap(k, 1, SCHW, .028, y1=.205, o=.008), strap(k, -1, SCHW, .028, y1=.205, o=.011), k.box(DLE, (.115, .16, -.03), (.06, .09, .1), b=0)), kopf=korsehut, arm=a_(0x2f6a40, None, 1.02, stulpe(T, 1.2), HB), bein=bn(WS2, SCHW, 1.03, SCHW), ruecken=flaschenlast, flinte=windbuechse, gewehr=dict(L=.76, r=.017, stock=0x9a5f30))
