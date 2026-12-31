# Eigene Truppen und Spezialeinheiten von Volk 63 Babylonier (Gruppe v63), nach dem Muster von eigen_araber.py: xbow Bolzenschütze der Mauer · musk Feuerrohrschütze im Stufenrock · guard Löwenwache ·
# skirm Kundschafter der Marschen mit Schilfhut · gren Naphthawerfer · cuir Panzerreiter · u_sp63a Ziegelmeister · u_sp63b Sterndeuter
from eigen import *
import volk_babylonier as P
from volk_babylonier import V63 as v, G63, T, H63, HB63, HC63, HAAR, HAAR2, HAAR3, HAAR4, GL, GL2, GL3, GB, WS, LEI, SAF, ROT, TK, BRZ, BRZ2, EIS, EIS2, STA, LED, LED2, HO, HO2, SCH, TON, TON2, LZ, sb, AS, nackt, kurz, fl, bild, stern
from neuvolk import sparsam
from schlank import schlauch, stange, kiste, perle, rohr
from mathutils import Matrix
ALL = {}
def n63(einheit, rolle, von=None, **feld): ALL[f'u_{einheit}_v63'] = U(sparsam(figur(Neu(v, von, **feld), rolle), [G63, globals()]))
n63('xbow', 'xbow', None, rumpf=lambda k: (torso(k, T, 't', GL, 'v', GB, 1.03), P.fransen(k, .1, .135, WS)), kopf=lambda k: P.stirnband(k, GB, H63, HAAR, 1, False), arm=AS(T, GL, 1.04), bein=sb(H63, LED2), ruecken=lambda k: P.koecher(k, 3, LED))
n63('musk', 'musk', None, rumpf=lambda k: (P.stufenrock(k, T, (WS, GB), 1.03, 3, True, GL), beutel(k, LED)), kopf=lambda k: P.stirnband(k, GL, HB63, HAAR, 2), arm=AS(T, GB, 1., None, HB63), bein=sb(HB63, LED2), gewehr=dict(L=.88, r=.0145, lunte=True, stock=HO2, metal=BRZ), ruecken=lambda k: deckenrolle(k, T))
def loewenfell(k, l=.26):
    """Löwenfell über den Schultern: heller Mähnenkragen, Rücken mit Schweif"""
    V = [(-.13, .425, -.06), (0, .425, -.1), (.13, .425, -.06), (-.15, .3, -.115), (0, .3, -.15), (.15, .3, -.115), (-.115, .43 - l, -.15), (0, .45 - l * .8, -.168), (.115, .43 - l, -.15)]; two(k, V, [(0, 1, 4, 3), (1, 2, 5, 4), (3, 4, 7, 6), (4, 5, 8, 7)], 0xd8a24a); schlauch(k, [0xd8a24a, 0x8a4a22], [(0, .45 - l * .8, -.15), (.03, .33 - l * .8, -.175), (.05, .25 - l * .8, -.18)], [.016, .014, .024], 4, ende=True); lat(k, [(.158, .37), (.12, .425), (.066, .452)], [0xc07a30, 0xe0b060], 8, s=(1, 1, .88), cap=False, jit=.12)
n63('guard', 'musk', None, rumpf=lambda k: (P.stufenrock(k, T, (GL, GB), 1.05, 2), P.lamellen(k, BRZ, GL, 1.04, 3)), kopf=lambda k: P.kegelhelm(k, BRZ, GL, T, HC63, HAAR2, 1, .86, False, 0), arm=AS(T, BRZ, 1.03), bein=sb(HC63, LED2, 1., None, GB), gewehr=dict(L=.68, r=.017, bay=True, stock=HO2, metal=BRZ2), ruecken=loewenfell)
def schilfhut(k, haut=HB63, haar=HAAR):
    """Breiter Hut aus Schilf mit Tuch in Spielerfarbe"""
    P.kopf63(k, haut, haar, 1, False); d = (0, 0, -.004); lat(k, [(.185, .545), (.1, .6), (0, .7)], [SCH, tint(SCH, 1.1)], 9, d); lat(k, [(.0, .54), (.185, .545)], tint(SCH, .8), 9, d, cap=False); lat(k, [(.108, .597), (.082, .64)], T, 9, d, cap=False, m='t')
n63('skirm', 'skirm', None, rumpf=lambda k: (torso(k, T, 't', TK, 'v', LED, 1.), P.fransen(k, .1, .131, GB), strap(k, -1, LED, .026, f=1.05), horn_(k)), kopf=schilfhut, arm=kurz(T, HB63), bein=sb(HB63, LED, 1., LEI), gewehr=dict(L=.92, r=.012, stock=HO, metal=BRZ2), ruecken=lambda k: P.umhang(k, T, .24, .115))
n63('gren', 'gren', None, bombe=lambda k, H: P.feuertopf(k, H, 1.2), rumpf=lambda k: (torso(k, T, 't', LED, 'v', LED2, 1.07), P.lamellen(k, EIS, EIS2, 1.06, 3), schuerze(k, T, .13, .16, .09, .135)), kopf=lambda k: P.kegelhelm(k, EIS, GB, T, HB63, HAAR, 1, .78, False, 0), arm=a_(LED, None, 1.08, stulpe(EIS2, 1.12, .3, .8), HB63), ruecken=lambda k: (kiste(k, HO, (0, .17, -.15), (.19, .14, .09)), kiste(k, T, (0, .22, -.15), (.196, .03, .096), m='t', ohne=(0, 1)), [perle(k, GL, (q * .05, .32, -.15), .036) for q in (1, -1)]))
n63('cuir', 'knight', None, rumpf=lambda k: (torso(k, T, 't', T, 't', LED2, 1.06), P.lamellen(k, EIS2, EIS, 1.05)), kopf=lambda k: P.kegelhelm(k, EIS, GL, T, HB63, HAAR, 1, .88, False, .3), schild=NIX, lanze=lambda k, H: P.sichel(k, H, 1.25), arm=AS(EIS2, GB, 1.06, None, HB63), ruecken=lambda k: P.umhang(k, T, .19, .125, -.085), ross=lambda k: (P.ross63(k, 0xb9ada0, 0x4a423c, GB, False, low=.27), rossstirn(k, EIS), brust(k, EIS, .33, .352, False))[0], sitz=(EIS2, BRZ2))
# ---------- Spezialeinheiten ----------
def kelle_hammer(k, H):
    """Ziegelhammer aufrecht in der Faust, davor die breite Kelle"""
    with k.at(H, 0, 1.15, .42): stange(k, HO2, (0, -.12, 0), (0, .25, 0), .015, 5); kiste(k, EIS, (.0, .215, 0), (.055, .06, .15), ohne=()); kiste(k, T, (0, .1, 0), (.036, .05, .036), m='t')
    with k.at((H[0] + .012, H[1] - .012, H[2] + .03), .15, 1.2): stange(k, HO, (0, -.005, -.05), (0, .0, .055), .015, 5); stange(k, BRZ2, (0, 0, .05), (0, .03, .09), .01, 4); k.add([(0, .034, .08), (.066, .03, .11), (.05, .03, .2), (0, .03, .25), (-.05, .03, .2), (-.066, .03, .11)], [(0, 1, 2, 3, 4, 5), (5, 4, 3, 2, 1, 0)], STA, jit=.02)
def trage(k):
    """Traggestell mit gestapelten blauen Glasurziegeln"""
    [stange(k, HO, (q * .1, .13, -.125), (q * .1, .56, -.15), .014, 4, ende=True) for q in (1, -1)]; kiste(k, HO2, (0, .15, -.185), (.25, .022, .14), ohne=()); [kiste(k, HO2, (0, y, -.135), (.22, .022, .02), ohne=()) for y in (.32, .5)]
    for j in range(5):
        for i in range(2 if j < 4 else 1): x = (i - .5) * .115 + (.02 if j % 2 else -.005) if j < 4 else .0; kiste(k, (GL, GL3, GB, GL, GL3)[(j + i) % 5], (x, .163 + j * .066, -.2), (.105, .06, .1), (0, .06 * ((i + j) % 2), 0), ohne=())
    kiste(k, T, (0, .16, -.2), (.045, .275, .108), m='t', ohne=(0,)); [stange(k, LED, (q * .085, .42, -.12), (q * .08, .44, .03), .012, 3) for q in (1, -1)]; [stange(k, LED, (q * .08, .44, .03), (q * .088, .27, .085), .012, 3) for q in (1, -1)]
def meisterrock(k): torso(k, WS, 'v', T, 't', GL, 1.05); P.fransen(k, .1, .138, GB, 1.02); schuerze(k, LED, .15, .2, .085, .125); kiste(k, T, (0, .11, .133), (.09, .06, .012), (-.1, 0, 0), m='t', ohne=(3,)); lat(k, [(.14, .355), (.113, .418), (.06, .452)], T, 8, s=(1, 1, .92), ph=PI / 8, cap=False, m='t')
n63('sp63a', 'sword', None, schild=NIX, klinge=kelle_hammer, rumpf=meisterrock, kopf=lambda k: P.kopftuch(k, T, GB, HB63, HAAR, 2), arm=nackt(HB63, GB, 1.08), bein=sb(HB63, LED2, 1.05), ruecken=trage)
def sternmantel(k):
    """Bodenlanger tiefblauer Mantel mit gelben Sternen und Punkten, Schulterkragen in Spielerfarbe"""
    lat(k, [(.158, .03), (.15, .06), (.118, .22), (.112, .33), (.105, .39), (.05, .435)], [GB, GL2, GL2, GL, GL], 9, s=(1, 1, .84), cap=False, ph=PI / 9); rohr(k, GB, (0, .222, 0), .121, .03, 9, .97, sq=.84); lat(k, [(.15, .345), (.118, .405), (.056, .447)], T, 9, s=(1, 1, .86), ph=PI / 9, cap=False, m='t'); lat(k, [(.153, .338), (.15, .355)], GB, 9, s=(1, 1, .86), ph=PI / 9, cap=False); fl(k, [(-.03, .222, .108), (.03, .222, .108), (.042, .06, .14), (-.042, .06, .14)], T)
    for a, y, r in ((.55, .11, .022), (-.55, .16, .02), (1.2, .17, .02), (-1.25, .1, .022), (1.9, .11, .022), (-1.95, .18, .02), (2.6, .17, .024), (-2.6, .1, .022), (3.14, .13, .026), (.75, .285, .016), (-.75, .285, .016)):
        R = .15 - (y - .06) * .2 if y < .22 else .114; k.st.append(k.st[-1] @ Matrix.Translation((math.sin(a) * R, y, math.cos(a) * R * .84)) @ Matrix.Rotation(a, 4, 'Y') @ Matrix.Rotation(-.17, 4, 'X')); bild(k, [(0, 1), (-.32, .32), (-1, 0), (-.32, -.32), (0, -1), (.32, -.32), (1, 0), (.32, .32)], GB, r * 1.35, .009); k.st.pop()
def visierrohr(k, H):
    """Messstab mit Kerben, oben das schwenkbare Visierrohr mit Gradbogen"""
    x, y, z = stab_(k, H, .84, -.26, HO, .016); x += .012; [rohr(k, GB if i % 2 else T, (x, y - .16 - i * .1, z), .021, .03, 5, m='v' if i % 2 else 't') for i in range(3)]; stange(k, BRZ, (x, y - .06, z - .16), (x, y + .12, z + .22), .03, 7, 1.25, anfang=True); stange(k, GL, (x, y + .09, z + .157), (x, y + .13, z + .24), .042, 7, 1.05, ende=True); stange(k, T, (x, y - .03, z - .1), (x, y + .02, z + .01), .037, 7, 1.05, m='t')
    P_ = [(0, -.02)] + [(math.cos(a) * .12, math.sin(a) * .12 - .02) for a in (-.2, -.6, -1.05, -1.5, -1.95, -2.4)]; two(k, [(x + .024, y + b, z + a) for a, b in P_], [tuple(range(len(P_)))], GB); perle(k, GB, (x, y + .045, z), .03)
def tontafel(k, H):
    """Tontafel mit eingedrückten Sternpunkten"""
    k.st.append(k.st[-1] @ Matrix.Translation((H[0] + .02, H[1] + .045, H[2] + .03)) @ Matrix.Rotation(-.55, 4, 'X')); kiste(k, TON, (0, -.075, 0), (.15, .18, .03), ohne=()); [kiste(k, LZ, (a, b, .016), (.018, .018, .006)) for a, b in ((-.04, .05), (.02, .06), (.045, .01), (-.02, 0), (-.045, -.04), (.03, -.045))]; k.st.pop()
n63('sp63b', 'banner', None, fahne=visierrohr, linke=tontafel, rumpf=sternmantel, kopf=lambda k: (P.zylinder(k, GL2, GB, HC63, HAAR4, 2, .84, True, T), P.baender(k, T, .57, .3)), arm=a_(GL2, None, 1.08, stulpe(GB, 1.14, .45, .7), HC63), bein=sb(HC63, GB), ruecken=NIX)
