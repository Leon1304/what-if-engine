# Eigene Truppen und Spezialeinheiten von Volk 64 Seldschuken (Gruppe v64), nach dem Muster von eigen_araber.py: xbow Tscharch-Schütze mit schwerer Windenarmbrust · musk Büchsenschütze des Sultans · guard Wache mit Säulenhelm und Langbüchse ·
# skirm Bergjäger vom Erciyes im Schafpelz · gren Feuerkugelwerfer aus Sivas · cuir Reiter mit Spiegelpanzer und Kilidsch · u_sp64a Turkmene (Schuss über die Schulter) · u_sp64b Naphthawerfer
from eigen import *
import volk_seldschuken as P
from volk_seldschuken import V64 as v, G64, T, H64, HB64, HC64, HD64, SW_, BR, RB, GR, WE, CR, TK, TK2, TK3, KO, KR, OK, GO, PZ, PZ2, PZ3, PZ4, LED, LED2, HO, EIS, EIS2, STA, bn, st, AS, fl, oberarm_s, panzerarm, stern
from neuvolk import sparsam
from schlank import schlauch, stange, kiste, perle, rohr
ALL = {}; RUSS = 0x3e4048
def n64(einheit, rolle, von=None, **feld): ALL[f'u_{einheit}_v64'] = U(sparsam(figur(Neu(v, von, **feld), rolle), [G64, globals()]))
n64('xbow', 'xbow', None, armbrust=lambda k, H: P.tscharch(k, H, 1.12, True), kopf=lambda k: P.helm(k, 0xc49a5a, EIS2, HD64, SW_, 1, STA, h=.75), rumpf=lambda k: P.kaftan(k, T, KR, 1.05, False), arm=a_(LED, None, 1.08, oberarm_s(T), HD64), bein=bn(KO, LED2, 1.04), ruecken=lambda k: kiste(k, KR, (.12, .1, -.05), (.05, .17, .08), (.2, 0, -.1)))
n64('musk', 'musk', None, gewehr=dict(L=.9, r=.0145, lunte=True, stock=0x7a4426, metal=0x7d858d), kopf=lambda k: P.tuchhut(k, T, WE, H64, SW_, 1, False, .74, False), rumpf=lambda k: (P.kaftan(k, T, GO, 1.03, True, KR), horn_(k), beutel(k, LED)), arm=AS(T, GO), bein=st(KR, LED), ruecken=lambda k: P.mantel(k, TK2, GO, .27, .12))
n64('guard', 'musk', {'bein': 'archer_1'}, kopf=P.g64, rumpf=lambda k: (P.kaftan(k, T, GO, 1.05, True, KR), P.spiegel(k, 1.05), P.saebel_s(k)), arm=AS(T, GO), gewehr=dict(L=.7, r=.016, bay=True, stock=0x5a3420), ruecken=lambda k: P.mantel(k, T, GO, .29, .125))
n64('skirm', 'skirm', None, kopf=lambda k: P.zottel(k, PZ3, HB64, RB, 2, False, .69, .95, KR), rumpf=lambda k: (P.kittel(k, T, KR, 1.02, LED), P.filzmantel(k, 0xe6dcc6, .19, T), horn_(k)), arm=a_(CR, None, 1.1, oberarm_s(KR), HB64), bein=bn(LED, LED2, 1.06, 0xe6dcc6), gewehr=dict(L=.94, r=.012, stock=0x5a3420), ruecken=lambda k: (schlauch(k, ROPE, [(-.1, .3, -.125), (0, .2, -.15), (.1, .3, -.125), (0, .37, -.135), (-.1, .3, -.125)], [.016] * 5, 4), stange(k, HO, (.12, .1, -.12), (.03, .33, -.16), .011, 4, ende=True)))
n64('gren', 'gren', None, bombe=lambda k, H: P.feuerkugel(k, H, 0x2f8f96, 1.2), kopf=lambda k: P.helm(k, RUSS, EIS2, HB64, SW_, 3, GO, h=.76), rumpf=lambda k: (P.kaftan(k, T, GO, 1.05, False), P.lamellen(k, RUSS, 0x565a64, 1.07, 3, False), schuerze(k, LED, .13, .16, .1, .126)), arm=a_(LED, None, 1.08, stulpe(RUSS, 1.12, .3, .8), HB64), ruecken=lambda k: (kiste(k, HO, (0, .17, -.15), (.19, .14, .09), ohne=()), kiste(k, T, (0, .22, -.15), (.196, .03, .096), m='t'), [perle(k, 0x2f8f96, (q * .05, .33, -.15), .036) for q in (1, -1)]))
n64('cuir', 'knight', None, rumpf=lambda k: (P.kaftan(k, T, GO, 1.05, False, saum=False), P.lamellen(k, EIS2, 0x565e66, 1.06, 3, False), P.spiegel(k, 1.1, STA, .066)), kopf=lambda k: P.helm(k, STA, EIS2, H64, SW_, 1, GO, h=.82, busch_=T), schild=lambda k, p, ry: P.kalkan(k, p, ry, .12, (T,), GO, GO), lanze=lambda k, H: P.kilidsch(k, H, 1.3), ruecken=lambda k: P.mantel(k, T, GO, .29), ross=lambda k: (P.ross64(k, 0x5a3422, SW_, GO, KR), rossstirn(k, EIS))[0], sitz=(KR, EIS2))
# ---------- Spezialeinheiten ----------
def schoesse(k, c2=KR):
    """Wehende Kaftanschöße: vorn über die Beine, hinten flattern zwei Bahnen"""
    for q in (1, -1): two(k, [(q * .05, .245, .085), (q * .1, .245, -.05), (q * .19, .15, -.06), (q * .21, .0, -.06), (q * .2, .02, .14), (q * .165, .185, .13)], [(0, 1, 2, 5), (5, 2, 3, 4)], T, 't'); two(k, [(q * .212, .002, -.06), (q * .202, .022, .14), (q * .209, -.03, .145), (q * .219, -.045, -.065)], [(0, 1, 2, 3)], c2); two(k, [(q * .02, .25, -.08), (q * .1, .25, -.06), (q * .17, .2, -.2), (q * .14, .22, -.36), (q * .06, .2, -.33), (q * .03, .215, -.2)], [(0, 1, 2, 5), (5, 2, 3, 4)], T, 't'); two(k, [(q * .14, .221, -.355), (q * .06, .201, -.325), (q * .062, .19, -.365), (q * .148, .212, -.395)], [(0, 1, 2, 3)], c2)
def turkmene(k):
    """Leichter Turkmene: Oberkörper und Kopf nach hinten links gedreht, schießt über die Kruppe zurück; große Fellmütze, wehender Kaftan, kein Panzer"""
    P.ross64(k, 0xc99a5c, 0x3a281c, CR, LED, .36, 0, False, maehne='voll', dick=.96); d = -.8
    with k.at((0, SY, SZ_)):
        schoesse(k); rlegs(k, CR, LED)
        with k.at((0, 0, 0), d): P.kaftan(k, T, KR, 1., False, LED2, None, False); P.koecher(k, 5); strap(k, 1, LED, .026, f=1.06)
        with k.at((0, 0, 0), d * 1.45): P.zottel(k, PZ, HB64, SW_, 2, True, .73, 1.02)
    dr = lambda f: lambda k: (k.st.append(k.st[-1] @ Matrix.Rotation(d, 4, 'Y')), f(k), k.st.pop()); S = oberarm_s(KR); sx = SX * math.cos(d); sz = SX * math.sin(d)
    for n, q, f in (('armR', 1, lambda k: (bowR(k, T, 't', HB64), S(k, 1, (.055, -.075, -.015), None))), ('armL', -1, lambda k: (P.reflex(k, arm(k, -1, T, 't', HB64, E=(-.03, -.05, .08), H=(-.005, -.04, .19)), .31, 0x7a4a28), S(k, -1, (-.03, -.05, .08), None)))):
        with k.part(n, (q * sx, SHO + SY, SZ_ - q * sz)): dr(f)(k)
ALL['u_sp64a_v64'] = U(sparsam(turkmene, [G64, globals()]))
def kapuze(k, c=PZ4, haut=HB64):
    """Filzkapuze: umschließt den Kopf bis auf das Gesicht, spitz nach hinten, Kragen auf den Schultern"""
    P.kopf64(k, haut, SW_, 3, False, False); n = 7; A = [.72 + i * (TAU - 1.44) / n for i in range(n + 1)]
    R = [(.168, .372, .0, .86), (.106, .44, .0, .95), (.112, .53, .004, 1.), (.09, .605, .012, 1.)]; V = [(math.sin(a) * r, y, math.cos(a) * r * f - z) for r, y, z, f in R for a in A]; m = n + 1
    for j in range(3): two(k, V[j * m:(j + 2) * m], [(i, m + i, m + i + 1, i + 1) for i in range(n)], (T, c, c)[j], mt((T, c, c)[j]))
    O = V[3 * m:]; k.add(O + [(0, .68, -.09)], [(i, i + 1, m) for i in range(n)] + [(n, 0, m)], tint(c, 1.05)); B = [(-.076, .432, .08), (-.08, .53, .088), (-.055, .6, .066), (.055, .6, .066), (.08, .53, .088), (.076, .432, .08)]; I = [(-.06, .432, .092), (-.062, .53, .1), (-.044, .588, .084), (.044, .588, .084), (.062, .53, .1), (.06, .432, .092)]; two(k, B + I, [(i, i + 1, 7 + i, 6 + i) for i in range(5)], KR)
def kugelkorb(k):
    """Weidenkorb mit Tonkugeln vor der Brust, an zwei Gurten"""
    lat(k, [(.058, -.0), (.084, .1), (.092, .112)], [0xb98a4a, 0x8a6030], 8, (0, .2, .155), PI / 8, cap=LED2); lat(k, [(.0745, .05), (.0785, .068)], T, 8, (0, .2, .155), PI / 8, cap=False, m='t'); [k.ball(c, p, .036, 0, .03) for c, p in ((0xb5673a, (-.04, .322, .18)), (0x2f8f96, (.04, .322, .175)), (0xb5673a, (0, .325, .115)))]; [stange(k, ROPE, (q * .012, .356, .18) if 0 else (q * .04, .35, .178), (q * .045, .385, .182), .007, 3) for q in (1, -1)]; [schlauch(k, LED2, [(q * .078, .3, .15), (q * .085, .425, .05), (q * .06, .42, -.07), (q * .07, .28, -.1)], [.012] * 4, 3) for q in (1, -1)]
def naphtha(k):
    P.kaftan(k, PZ4, T, 1.08, True, LED2, None, True); [kiste(k, T, (0, y, .148 - (y - .06) * .25), (.05, .03, .01), m='t') for y in ()]; kugelkorb(k)
n64('sp64b', 'gren', None, kopf=kapuze, rumpf=naphtha, bombe=lambda k, H: P.feuerkugel(k, H, 0xb5673a, 1.3), arm=a_(PZ4, None, 1.14, stulpe(LED, 1.2, .3, .95), HB64), bein=bn(LED, LED2, 1.12), linke=lambda k, H: None, ruecken=lambda k: (stange(k, HO, (-.1, .14, -.13), (.09, .45, -.15), .013, 5, ende=True), k.ball(EMBER, (.095, .46, -.151), .024, 0, m='g'), kiste(k, T, (0, .17, -.135), (.15, .13, .06), m='t', ohne=()), kiste(k, LED2, (0, .225, -.137), (.156, .022, .066))))
