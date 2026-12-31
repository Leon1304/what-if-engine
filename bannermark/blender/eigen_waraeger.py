# Eigene Truppen und Spezialeinheiten von Volk 62 Waräger der Rus (Gruppe v62), nach dem Muster von eigen_araber.py: xbow Armbruster mit Mandelschild auf dem Rücken · musk Büchsenmann vom Dnepr · guard Leibwache von Kiew mit Bernsteinhelm ·
# skirm Pelztierjäger mit Fallen und Fellen · gren Birkenpechwerfer · cuir Reiter im Schuppenhemd mit Schwert · u_sp62a Flusskrieger mit Seilrolle, Handaxt und nassen Stiefeln · u_sp62b Bogatyr auf schwerem Pferd mit Streitkolben ·
# p_rollen Schlitten aus vier Baumrollen, auf dem Schiffe über Land rollen
from eigen import *
import volk_waraeger as P
from volk_waraeger import V62 as v, G62, T, H62, HB62, HC62, HD62, BLO, ROT, BRA, GRAU, SCHW, WS, BE, BE2, RT, RT2, PE, PE2, PE3, PE4, LN, WD, MO, GB, BL, LED, LED2, HO, EIS, EIS2, STA, BRO, SEIL, SEIL2, bn, st, AS, KA, fl
from neuvolk import sparsam
from schlank import schlauch, stange, kiste, perle
ALL = {}
def n62(einheit, rolle, von=None, **feld): ALL[f'u_{einheit}_v62'] = U(sparsam(figur(Neu(v, von, **feld), rolle), [G62, globals()]))
def rueckenschild(k):
    with k.at((0, .3, -.135), PI): P.form(k, (0, 0, 0), 0, [(x * .115, y * .115) for x, y in P.MAND], T, WS, 1.09, .024, HO); P.baer62(k, .07, WS, .031)
n62('xbow', 'xbow', None, kopf=lambda k: P.helm62(k, P.HEL, BE, HB62, ROT, 2, .75, 0), rumpf=lambda k: P.mantel(k, T, PE4, 1.03, LED2, False, WS, 3), arm=AS(T, PE4, 1.03, None, HB62), bein=bn(GB), ruecken=rueckenschild)
n62('musk', 'musk', None, gewehr=dict(L=.86, r=.0145, lunte=True, stock=0x6e4a2c, metal=0x6a747d), kopf=lambda k: P.pelzm(k, T, PE3, HD62, SCHW, 2, .73), rumpf=lambda k: (P.mantel(k, T, PE3, 1.03, RT2, True, BE2, 3), beutel(k, LED)), arm=AS(T, PE3, 1.03, None, HD62), bein=bn(BL), ruecken=lambda k: P.umhang(k, T, .28, .125, PE3))
n62('guard', 'musk', None, kopf=P.g62, rumpf=lambda k: P.kettenh(k, 1.05, BRO, T, WS), arm=KA(1.04, HC62, WS), bein=bn(RT), gewehr=dict(L=.66, r=.016, bay=True, stock=0x5e4028), ruecken=lambda k: P.umhang(k, T, .29, .13, PE2))
def felle(k):
    """Zwei Felle am Rücken, Fangschlinge am Gürtel"""
    for q, c in ((-1, PE3), (1, PE2)): fl(k, [(q * .06 + x, y, z) for x, y, z in ((-.045, .4, -.1), (.045, .4, -.1), (.05, .2, -.15), (.014, .16, -.155), (.012, .06, -.16), (-.012, .06, -.16), (-.014, .16, -.155), (-.05, .2, -.15))], c)
    kiste(k, LED2, (0, .385, -.105), (.24, .03, .02), ohne=(3,)); [stange(k, SEIL, (.13 + math.cos(a) * .035, .16 + math.sin(a) * .045, -.02), (.13 + math.cos(a + 1.26) * .035, .16 + math.sin(a + 1.26) * .045, -.02), .008, 3) for a in (0, 1.26, 2.52, 3.78, 5.04)]
n62('skirm', 'skirm', None, kopf=lambda k: P.kapuze(k, WD, HD62, SCHW, 2, PE3), rumpf=lambda k: (P.mantel(k, T, PE3, 1., LED, False, WS, 3), horn_(k)), arm=AS(T, PE3, 1.02, None, HD62), bein=bn(WD, LED), gewehr=dict(L=.92, r=.012, stock=0x5e4028), ruecken=felle)
def pechkorb(k): lat(k, [(.08, 0), (.1, .14)], HO, 8, (0, .16, -.165), cap=LED2); lat(k, [(.1, .05), (.103, .085)], T, 8, (0, .16, -.165), cap=False); [perle(k, 0xe8e2d4, (x, .325, -.165 + z), .036) for x, z in ((.04, .02), (-.04, .02), (.0, -.04))]
n62('gren', 'gren', None, bombe=lambda k, H: P.pech(k, H, 1.2), kopf=lambda k: P.helm62(k, EIS, LED, HB62, ROT, 2, .73, 1), rumpf=lambda k: (P.kettenh(k, 1.06, None, T, WS, False), schuerze(k, LED, .12, .13, .1, .125)), arm=a_(T, None, 1.08, stulpe(EIS2, 1.12, .3, .8), HB62), ruecken=pechkorb)
n62('cuir', 'knight', None, rumpf=lambda k: P.kettenh(k, 1.06, BRO, T, WS, False), kopf=lambda k: P.helm62(k, P.HEL, BE, H62, BRA, 0, .8, 2, T), schild=lambda k, p, ry: P.rs62(k, P.vor(p, ry), ry, .135, T, BE2, EIS), lanze=lambda k, H: P.schwert62(k, H, .5), ruecken=lambda k: P.umhang(k, T, .22, .12, PE4), ross=lambda k: P.waldpferd(k, 0xc9bda8, 0x8a7c68, BE, RT2, True), sitz=(EIS2, LED2))
# ---------- Spezialeinheiten ----------
def nassstiefel(k):
    """Nasse Stiefel bis zum Oberschenkel, dunkel glänzend, umgeschlagener Schaft"""
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .052, HIP, 0)): k.rod(GB, (0, -.05, 0), (0, .015, 0), .054, 6, .95); k.rod(0x2a3036, (0, -.17, 0), (0, -.03, 0), .038, 6, 1.3); k.rod(0x46525c, (0, -.055, 0), (0, -.025, 0), .055, 6, 1.04); k.box(0x20262c, (0, -.187, .018), (.072, .05, .125), b=0); fl(k, [(-.012, -.13, .0405), (.012, -.13, .0405), (.01, -.07, .046), (-.01, -.07, .046)], 0x8fb0c4)
def seilrolle(k):
    """Dicke Seilrolle quer über Brust und Rücken: linke Schulter, rechte Hüfte"""
    n = 12
    for j, (g, c) in enumerate(((0, SEIL), (.034, SEIL2))):
        R = []
        for i in range(n + 1): a = i / n * TAU; t = math.cos(a); u = math.sin(a); R.append((-.036 + t * -.105 + g * .72, .315 + t * .135 + g * .62, u * .128 + .004))
        schlauch(k, c, R, [.022] * (n + 1), 5)
    kiste(k, LED2, (.028, .285, .132), (.05, .06, .03), (0, 0, .85))
def kurzrock(k): k.cyl(T, (0, .165, 0), .124, .08, 8, .82, m='t', sq=.82); lat(k, [(.127, .162), (.123, .182)], WS, 8, s=(1, 1, .82), cap=False); k.cyl(LED2, (0, .225, 0), .105, .032, 8, sq=.8); k.cyl(T, (0, .25, 0), .103, .165, 8, .95, m='t', sq=.76); k.cyl(T, (0, .414, 0), .105, .028, 8, .5, m='t', sq=.76); kiste(k, BE, (0, .222, .083), (.034, .034, .014), ohne=(0, 3))
def rueckenrund(k): P.rs62(k, (.01, .27, -.165), PI, .15, T, WS)
n62('sp62a', 'sword', None, kopf=lambda k: P.stirnband(k, HB62, BLO, 2, T), rumpf=lambda k: (kurzrock(k), seilrolle(k)), arm=a_(T, None, 1.1, stulpe(LED, 1.14, .45, .85), HB62), bein=nassstiefel, ruecken=rueckenrund, klinge=lambda k, H: P.handaxt(k, H, .31, 1.08), schild=lambda k, p, ry: P.rs62(k, p, -.35, .142, T, BE))
def bogatyr(k):
    """Sehr breite Gestalt: Lamellen, Pelzkragen, Schulterplatten"""
    P.kettenh(k, 1.2, 0xc9d2d9, T, WS, False); P.pelzkragen(k, PE, .15); [lat(k, [(.074, -.035), (.066, .018), (.03, .05)], [EIS, STA], 7, (s * SX * 1.24, .4, 0), cap=STA) for s in (1, -1)]
n62('sp62b', 'knight', None, rumpf=bogatyr, kopf=lambda k: P.helm62(k, P.HEL, BE, H62, ROT, 3, .86, 1), arm=KA(1.2), schild=lambda k, p, ry: P.mandel(k, (p[0] - .03, p[1] + .06, p[2]), ry, .132), lanze=lambda k, H: P.kolben(k, H, .44, .068), ruecken=lambda k: P.umhang(k, T, .24, .15, None), ross=lambda k: P.waldpferd(k, 0x5a3c2a, 0xd8c49a, WS, RT2, False, 0xe0d0ac, PE, 1.27), sitz=(EIS2, LED2))
# ---------- Rollenschlitten ----------
def p_rollen(k):
    """Schlitten aus vier Baumrollen mit zwei Kufen und Seilen: 2,2 lang (z), 0,9 breit, 0,27 hoch, Mitte im Ursprung"""
    import waraeger as W
    for i, z in enumerate((-.78, -.26, .26, .78)): r = .075; c = (0x9a8570, 0x7d6853, 0xb08c62, 0x8d7660)[i]; O = [(math.cos(q / 8 * TAU + .39) * r, math.sin(q / 8 * TAU + .39) * r) for q in range(8)]; V = [(x, r * .924 + a, z + b) for x in (-.45, .45) for a, b in O]; k.add(V, [(q, (q + 1) % 8, 8 + (q + 1) % 8, 8 + q) for q in range(8)], c, jit=.1); k.add(V, [tuple(range(8))[::-1], tuple(range(8, 16))], 0xe2c69a, jit=.06); [k.add([(e * .452, r * .924 + a * .5, z + b * .5) for a, b in O], [tuple(range(8))[::e]], 0xb98a56, jit=.04) for e in (1, -1)]
    for e in (1, -1):                                                    # Kufen mit hochgezogenen Enden
        x = e * .27; S = [(-1.1, .215, .262), (-.92, .14, .235), (.92, .14, .235), (1.1, .215, .262)]; V = [(x + q * .05, y, z) for z, a, b in S for q, y in ((-1, a), (1, a), (1, b), (-1, b))]; k.add(V, [f for i in range(3) for j in range(4) for f in [(i * 4 + j, i * 4 + (j + 1) % 4, i * 4 + 4 + (j + 1) % 4, i * 4 + 4 + j)]] + [(3, 2, 1, 0), (12, 13, 14, 15)], 0xb08c62, jit=.08); [kiste(k, T, (x, .134, z), (.112, .108, .12), m='t', ohne=()) for z in (-.52, .52)]
        [schlauch(k, 0xd6bd8a, [(x + e * .06, .19, z - .06), (x + e * .13, .13, z), (x + e * .06, .19, z + .06)], [.014] * 3, 4) for z in (-.26, .26)]
    for z in (-.92, 0, .92): kiste(k, 0xc8a878, (0, .17, z), (.5, .055, .085), ohne=())
    schlauch(k, 0xd6bd8a, [(-.27, .245, .97), (-.12, .255, 1.05), (.12, .255, 1.05), (.27, .245, .97)], [.016] * 4, 4); schlauch(k, 0xd6bd8a, [(-.24, .225, -.86), (0, .238, -.45), (.24, .225, -.06)], [.015] * 3, 4); schlauch(k, 0xc4a870, [(.24, .225, .06), (0, .238, .45), (-.24, .225, .86)], [.015] * 3, 4)
ALL['p_rollen'] = p_rollen
