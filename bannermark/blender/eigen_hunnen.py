# Eigene Truppen und Spezialeinheiten von Volk 39 Hunnen (Gruppe v39), nach dem Muster von eigen_araber.py: xbow Fernschütze mit langem Hornbogen · musk Schütze mit Beinschaft und Wolfsfell · guard Goldene Leibwache ·
# skirm Fallensteller · gren Brandwerfer im Lamellenpanzer · cuir Gefolgsmann mit Langschwert auf gepanzertem Ross · u_sp39a Plünderer (Axt, Beutesack, Fackel am Gürtel) · u_sp39b Lassoreiter
from eigen import *
import volk_hunnen as P
from volk_hunnen import V39 as v, G39, H39, HA39, ROST, OCK, BRA, CR, FEL, FEL2, FEL3, LED, LED2, HO, EIS, EIS2, STA, GO, GR, ROSS, PZ, bn, ungleich
from neuvolk import sparsam
from schlank import schlauch, stange, kiste, perle
ALL = {}
def n39(einheit, rolle, von=None, **feld): ALL[f'u_{einheit}_v39'] = U(ungleich(sparsam(figur(Neu(v, von, **feld), rolle), [G39, globals()])))
n39('xbow', 'archer', {'*': 'archer_1'}, bogen=dict(L=.35, wood=0x5a2f22, tip=CR), rumpf=lambda k: (P.kaftan(k, T, FEL2, 1.04, GO), P.lamellen(k, 1.05, LED, 0x7d5238, False), P.scheide(k)), kopf=lambda k: P.spangenhelm(k, EIS2, ROSS, 1, True, LED, .69), arm=PZ(T, LED, 1.03), ruecken=lambda k: P.gorytos(k, 5, False))
def beinschaft(k, p, L=.6, r=.0145, **kw): musket(k, p, L, r, 0x8a5a34, EIS2, GO, lunte=True); x, y, z = p; [k.box(CR, (x, y - .006, z + q), (.042, .03, .045), b=0) for q in (.12, .3)]
n39('musk', 'musk', None, flinte=beinschaft, gewehr=dict(L=.86), rumpf=lambda k: (P.kaftan(k, T, FEL3, 1.04, LED2, False, None, CR), strap(k, 1, LED2, .026), beutel(k, LED), horn_(k)), arm=PZ(T, LED, 1.02), kopf=lambda k: P.spitzkappe(k, OCK, FEL2, 1, .8, True, T), bein=bn(T, LED2, 1.05, FEL2), ruecken=lambda k: P.wolfsfell(k, 0x8d8478, .25))
n39('guard', 'musk', {'arm': 'sword_1', 'bein': 'spear_1'}, rumpf=lambda k: (P.kaftan(k, T, FEL2, 1.05, GO), P.lamellen(k, 1.06, GO, 0xc98d2c, False), strap(k, 1, GR, .024, f=1.06, o=.012)), kopf=P.g39, gewehr=dict(L=.7, r=.017, bay=True, stock=0x4a2a1c), ruecken=lambda k: cape(k, T, 't', .3, .125))
n39('skirm', 'skirm', None, rumpf=lambda k: (P.kaftan(k, T, FEL2, 1., LED2, False, None, CR), strap(k, 1, LED, .024), horn_(k)), arm=a_(ROST, zier=stulpe(LED)), kopf=lambda k: P.fuchsmuetze(k, 0xa8602e, T, 0), gewehr=dict(L=.92, r=.012, stock=0x5a3420), bein=bn(BRA, LED2, 1.03, CR), ruecken=lambda k: deckenrolle(k, T))
n39('gren', 'gren', None, bombe=lambda k, H: brandkrug(k, H, 0x7a4a34, GO, 1.15), rumpf=lambda k: (P.kaftan(k, T, FEL2, 1.07, LED2, False), P.lamellen(k, 1.08, EIS2, LED, False), schuerze(k, LED, .1, .16, .1, .126)), kopf=lambda k: P.schopf(k, 2), arm=a_(LED, None, 1.08, stulpe(EIS2, 1.12, .3, .8)), ruecken=lambda k: P.umhang(k, T, .24, .12, FEL2))
n39('cuir', 'knight', {'*': 'knight'}, rumpf=lambda k: (P.kaftan(k, T, FEL2, 1.05, GO, False), P.lamellen(k, 1.09, GO, 0xc98d2c), schulter(k, GO)), kopf=lambda k: P.spangenhelm(k, STA, ROSS, 2, True, FEL2, .75), schild=NIX, lanze=lambda k, H: P.spatha(k, H, .56, .04, .35), ruecken=lambda k: P.umhang(k, T, .29, .135, FEL3), ross=lambda k: (P.ross39(k, 0xd6cab6, 0x5a4a3e, GR, None, True, quast=None), brust(k, EIS, .27, .33, False), rossstirn(k, EIS))[0])
# ---------- Spezialeinheiten ----------
# Plünderer: zu Fuß, kurze Axt, prall gefüllter Beutesack mit Goldkelch, Fackel am Gürtel (die brennende Fackel zeichnet das Spiel in die Hand)
def beutesack(k):
    k.blob(0xc9a468, (0, .31, -.175), (.125, .13, .1), 0, .04); lat(k, [(.05, .41), (.03, .445), (.055, .485)], [ROPE, 0xc9a468], 6, (0, 0, -.165), cap=0x3a2a1c); stange(k, GO, (.03, .43, -.16), (.06, .53, -.17), .012, 4); lat(k, [(.012, .53), (.045, .56), (.05, .6)], GO, 6, (.06, 0, -.17), cap=GR); two(k, [(-.075, .36, -.258), (.075, .36, -.258), (.08, .25, -.27), (-.08, .25, -.27)], [(0, 1, 2, 3)], T, 't'); strap(k, 1, ROPE, .026, .4, .235, .008, f=1.03)
def fackel(k): stange(k, HO, (-.13, .09, .03), (-.15, .27, .06), .014, 5, anfang=True); lat(k, [(.018, 0), (.032, .02), (.03, .07), (.012, .09)], [0x3a2a20, 0xc9a468, 0x3a2a20], 6, (-.151, .265, .062), rx=.15)
n39('sp39a', 'sword', {'*': 'sword'}, klinge=lambda k, H: axt(k, H, .24, STA, HO, .45, 1.05, False, T), schild=NIX, rumpf=lambda k: (P.kaftan(k, T, FEL, 1.05, LED2, True, None, GO), fackel(k), [perle(k, c, (q * .035, .355 - abs(q) * .02 + .02, .092), .017) for q, c in ((-1.4, GO), (0, GR), (1.4, GO))]), arm=a_(H39, None, 1.06, stulpe(GO, 1.12, .4, .65)), kopf=lambda k: P.wolfshaube(k, FEL2, 2), bein=bn(ROST, LED2, 1.06, FEL3), ruecken=beutesack)
# Lassoreiter: aufgerolltes Seil in der Rechten, Linke am Zügel, Ersatzseil und Fangstange am Sattel
def seilrolle(k, H):
    """Vier Windungen in der Faust, Schlinge hängt nach vorn"""
    x, y, z = H
    for i, (r, dx) in enumerate(((.115, -.02), (.125, .004), (.11, .026))): n = 8; Q = [(x + dx + .012 * math.sin(a * 2), y - r + math.cos(a) * r, z + .02 + math.sin(a) * r * .72) for a in [j / n * TAU for j in range(n + 1)]]; schlauch(k, 0xdcc08a if i != 1 else 0xc8a468, Q, [.0115] * (n + 1), 3)
    k.cyl(LED, (x, y - .035, z + .02), .03, .05, 5); n = 9; r = .13; Q = [(x + .03 + .02 * math.cos(a), y + .1 - math.cos(a) * r, z + .16 + math.sin(a) * r) for a in [j / n * TAU for j in range(n + 1)]]; schlauch(k, 0xdcc08a, Q, [.0125] * (n + 1), 3); perle(k, 0xc09a5e, (x + .05, y - .03, z + .16), .024)
def fangross(k):
    P.ross39(k, 0xc08a52, 0xe9dcc0, CR, FEL2, sattel=True); n = 8; [schlauch(k, 0xdcc08a, [(.168 + dx, .4 + math.cos(a) * r, -.2 + math.sin(a) * r) for a in [j / n * TAU for j in range(n + 1)]], [.0115] * (n + 1), 3) for r, dx in ((.085, 0), (.068, .012))]; stange(k, HO, (-.17, .3, -.38), (-.165, .62, .34), .012, 4, anfang=True, ende=True); return SY
def zuegel(k, p, ry): stange(k, LED2, (.0, -.12, .11), (.06, .1, .36), .007, 3)
n39('sp39b', 'rider', {'*': 'rider'}, ross=fangross, speer=seilrolle, schild=zuegel, rumpf=lambda k: (P.kaftan(k, T, FEL3, 1.03, GO, False, None, CR), strap(k, -1, LED, .026)), kopf=lambda k: P.spitzkappe(k, T, 0xa8602e, 1, .84, True, CR), arm=PZ(T, LED, 1.03), ruecken=lambda k: P.wolfsfell(k, 0x8d8478, .25), sitz=(OCK, LED2))
