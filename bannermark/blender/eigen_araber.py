# Eigene Truppen und Spezialeinheiten von Volk 36 Araber (Gruppe v36), nach dem Muster von eigen_perser.py: xbow Bogner der Leibwache mit Stahlbogen · musk Schütze mit langem Rohr und Weste · guard Palastwache ·
# skirm Beduinenschütze · gren Töpfe an der Schleuderkette · cuir gepanzerter Säbelreiter · u_sp36a Ghulam (gepanzerter Bogenschütze) · u_sp36b Naffatun (Brandtöpfe, feuerfeste Kleidung)
from eigen import *
import volk_araber as P
from volk_araber import V36 as v, WE, KR, SW, TK, TK2, KOB, ROT, GE, GO, LED, HO, STA, STA2, KET, SCH, H36, HA36, G36, AR
from neuvolk import sparsam
ALL = {}
def n36(einheit, rolle, von=None, **feld): ALL[f'u_{einheit}_v36'] = U(sparsam(figur(Neu(v, von, **feld), rolle), [G36, globals()]))
def weste(k, c=KOB, w=1.05): [two(k, [(q * .105 * w, .415, .02), (q * .03, .42, .07 * w), (q * .04, .25, .088 * w), (q * .108 * w, .25, .03)], [(0, 1, 2, 3)], c, mt(c)) for q in (1, -1)]
n36('xbow', 'archer', {'*': 'archer_1'}, bogen=dict(L=.35, wood=STA2, rec=True, tip=GO), rumpf=lambda k: (P.rock36(k, T, GE, 1.04, SW), P.kette36(k, 1.05, saum=False)), kopf=lambda k: P.spitzhelm(k, STA2, WE, GO, .76), arm=a_(KET, zier=stulpe(GO)), ruecken=lambda k: quiver(k, 5))
n36('musk', 'musk', None, rumpf=lambda k: (P.rock36(k, T, WE, 1.03, ROT, False), weste(k), strap(k, 1, LED, .026), beutel(k, LED), horn_(k)), kopf=lambda k: P.turban36(k, ROT, WE, True, .02, GO), gewehr=dict(L=.88, r=.0145, lunte=True, stock=0x4a2a1c), ruecken=lambda k: deckenrolle(k, KOB))
n36('guard', 'musk', {'arm': 'spear_1', 'bein': 'spear_1'}, rumpf=lambda k: (P.rock36(k, T, GE, 1.05, GE), weste(k, WE), strap(k, 1, SW, .026, f=1.06)), kopf=P.g36, gewehr=dict(L=.74, r=.017, bay=True, stock=0x3a2a1e), ruecken=lambda k: P.umhang36(k, T, .24))
n36('skirm', 'skirm', None, rumpf=lambda k: (P.rock36(k, T, SW, 1., SW), strap(k, 1, LED, .024), horn_(k)), arm=a_(WE, zier=stulpe(LED)), kopf=lambda k: P.kufija(k, ROT, SW), gewehr=dict(L=.94, r=.012, stock=HO), ruecken=lambda k: P.umhang36(k, T, .22))
def topfgurt(k, n=3, y=.17): [lat(k, [(.018, 0), (.034, .03), (.016, .062)], [0x9a4f30, 0x9a4f30], 6, ((i - (n - 1) / 2) * .066, y, .122), cap=0xffb04a) for i in range(n)]
n36('gren', 'gren', None, bombe=lambda k, H: brandkrug(k, H, 0x9a4f30, GE, 1.12), rumpf=lambda k: (P.rock36(k, T, GE, 1.06, LED, False), schuerze(k, LED, .14, .2, .1, .12), topfgurt(k, 2)), kopf=lambda k: P.turban36(k, KR, SW, True, .0, ROT))
n36('cuir', 'knight', {'*': 'knight'}, rumpf=lambda k: (P.rock36(k, T, GE, 1.05, ROT, False), P.schuppen36(k, 1.08, GO, STA), schulter(k, GO)), kopf=lambda k: P.spitzhelm(k, STA, ROT, GO, .86, T), schild=NIX, lanze=lambda k, H: P.saebel(k, H, .54, .35), ruecken=lambda k: P.umhang36(k, WE, .28, .13), ross=lambda k: (P.ross36(k, 0x33292a, 0x181214, True), brust(k, STA2, .28, .325, False), rossstirn(k, GO))[0])
# ---------- Spezialeinheiten ----------
# Ghulam: Schuppenpanzer bis zum Knie, Spitzhelm mit Kettenschutz, Kompositbogen; das Schwert steckt in der Scheide und wird im Nahkampf vom Spiel in die Hand gegeben
def schwertscheide(k): k.rod(ROT, (-.128, .25, .05), (-.142, .04, -.12), .017, 5); k.rod(GO, (-.139, .085, -.083), (-.143, .03, -.128), .02, 5); k.box(GO, (-.127, .25, .052), (.06, .014, .022), b=0); k.rod(SW, (-.127, .255, .055), (-.122, .315, .09), .011, 4); k.ball(GO, (-.121, .325, .096), .018, 0)
n36('sp36a', 'archer', {'*': 'archer_1'}, bogen=dict(L=.33, wood=0x5a2018, rec=True, tip=GO), rumpf=lambda k: (P.rock36(k, T, GE, 1.06, ROT), P.schuppen36(k, 1.08, STA, STA2), lappen(k, STA2, 7, 1.1, .06, .012, .165), schulter(k, GO), schwertscheide(k)), kopf=lambda k: P.spitzhelm(k, STA, T, GO, .85, T), arm=a_(KET, None, 1.04, stulpe(GO, 1.1, .3, .8)), bein=lambda k: hose(k, T, STA2, 1.06, STA2), ruecken=lambda k: P.bogen36(k, 5))
# Naffatun: Filzkleidung mit Talk und Alaun getränkt, Gesicht bis auf den Schlitz bedeckt, Töpfe am Gürtel und in der Trage
def trage(k):
    ruecklast(k, HO, (.2, .05, .1), .22); ruecklast(k, HO, (.2, .17, .02), .25); [lat(k, [(.02, 0), (.048, .04), (.02, .085), (.026, .1)], [0x9a4f30, T, GE], 6, (q * .052, .27, -.125), cap=0xffb04a, m=None) for q in (1, -1)]
FILZ, FILZ2 = 0xd9d0bc, 0xb9ab90
n36('sp36b', 'gren', None, bombe=lambda k, H: P.brandtopf(k, H, 1.25), rumpf=lambda k: (torso(k, FILZ, 'v', FILZ, 'v', LED, 1.06, True), k.box(T, (0, .06, .118), (.15, .17, .014), (-.16, 0, 0), b=0, m='t'), two(k, [(-.08, .41, .066), (.08, .41, .066), (.085, .245, .092), (-.085, .245, .092)], [(0, 1, 2, 3)], T, 't'), two(k, [(-.08, .41, -.07), (.08, .41, -.07), (.1, .1, -.112), (-.1, .1, -.112)], [(0, 1, 2, 3)], T, 't'), topfgurt(k, 2, .19), lat(k, [(.162, .052), (.15, .09)], T, 8, s=(1, 1, .82), cap=False, m='t'), kragen(k, T, .15, .35, .44, 8)), kopf=lambda k: P.brandhaube(k, FILZ, T), arm=a_(FILZ, LED, 1.12, stulpe(LED, 1.16, .2, .8)), bein=lambda k: hose(k, FILZ2, SW, 1.1, LED), ruecken=trage)
