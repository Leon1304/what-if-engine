# Eigene Truppen und Spezialeinheiten von Volk 54 Khmer, Gruppe v54, nach dem Muster von eigen_vietnamesen.py: xbow Palastarmbruster · musk Büchsenschütze mit Blütenjacke · guard Palastwache mit Ehrenschirm ·
# skirm Waldläufer vom Kulen · gren Feuertopfwerfer · cuir Panzerreiter · u_sp54a Phkak-Krieger · u_sp54b Armbrustpaar (Schütze und Lader in einem Modell: leg0/leg1 vorn, leg2/leg3 der Lader).
from eigen import *
import volk_khmer as M54
from volk_khmer import V54 as v, HAUT, HAK, SWE, SWE2, INDI, TEE, OCK, KREM, WEI, GOL, BRO, BRO2, LED, LED2, HOL, HOL2, SCHW, KL, RATT, RATT2, G54, h_, sampot, weste, jacke, panzer54, achsel, spiegel, schaerpe54, zipfel, kurz, knoten, turban54, diadem, helm54, lederkappe, blumen, armbrust54, phkak, schwert54, koecher54
from neuvolk import sparsam
from schlank import kiste, schlauch, stange, rohr
ALL = {}
def n54(einheit, rolle, von=None, **feld): ALL[f'u_{einheit}_v54'] = U(sparsam(figur(Neu(v, von, **feld), rolle), [G54, globals()]))
def rundkopf(k, h):
    """Helm der Palastarmbruster: Bronzeschale, Reif in Spielerfarbe, Lotusknospe"""
    head(k, h, HAK, hairs=False); glocke(k, [(.104, .54), (.105, .575), (.08, .63), (.03, .655)], [T, BRO, BRO], 7, cap=GOL); k.cone(T, (0, .65, -.004), .026, .08, 5, m='t')
n54('xbow', 'xbow', {'*': 'xbow'}, rumpf=lambda k: (jacke(k, T, SWE, GOL, 1.02, GOL, T)), arm=a_(T, haut=h_('archer')), bein=lambda k: barfuss(k, h_('archer'), LED2, None), kopf=lambda k: rundkopf(k, h_('archer')), ruecken=lambda k: koecher54(k, 2, SWE))
n54('musk', 'musk', None, rumpf=lambda k: (jacke(k, T, KREM, SWE, 1.03, KREM, T, SWE), [lat(k, [(.016, 0), (.016, .06)], RATT, 5, (x, .25 - abs(x) * .5, .09), cap=SWE) for x in (-.06, .06)], horn_(k)), arm=a_(SWE, zier=stulpe(GOL), haut=h_('keg')), bein=lambda k: barfuss(k, h_('keg'), LED2, T), kopf=lambda k: turban54(k, h_('keg'), SWE, T), gewehr=dict(L=.92, r=.0125, lunte=True, stock=HOL2, metal=0x8a9198), ruecken=lambda k: deckenrolle(k, KREM))
def wachschirm(k):
    """Goldener Ehrenschirm auf dem Rücken: Stiel im Gürtel, zweistufig, Fransen in Spielerfarbe"""
    stange(k, GOL, (-.03, .2, -.125), (-.045, .82, -.17), .011, 4); [lat(k, [(r, y - .03), (r, y), (r * .28, y + .075)], [T, GOL], 8, (-.046, 0, -.172), cap=False) for r, y in ((.19, .8), (.125, .875))]; k.add([(-.046 + math.sin(i / 8 * TAU) * .186, .797, -.172 + math.cos(i / 8 * TAU) * .186) for i in range(8)], [tuple(range(8))[::-1]], SWE); k.cone(GOL, (-.046, .945, -.172), .018, .07, 4)
n54('guard', 'musk', {'arm': 'sword_1'}, rumpf=lambda k: (panzer54(k, GOL, SWE, 1.05, T, T), achsel(k, GOL)), arm=a_(T, None, 1.04, stulpe(GOL, 1.08), h_('sword_1')), kopf=lambda k: helm54(k, h_('sword_1'), GOL, SWE, T, T), bein=lambda k: barfuss(k, h_('sword_1'), LED2, GOL), gewehr=dict(L=.72, r=.016, bay=True, stock=HOL), ruecken=wachschirm)
n54('skirm', 'skirm', None, rumpf=lambda k: (weste(k, h_('skirm'), TEE, T, LED, .98, None, T), strap(k, 1, LED, .024), horn_(k), beutel(k, LED)), arm=a_(h_('skirm'), zier=stulpe(T), haut=h_('skirm')), kopf=lambda k: (kurz(k, h_('skirm'), T), [k.cone(c, (x, .6, z), .024, .1, 3, (rx, 0, rz)) for x, z, rx, rz, c in ((-.07, -.02, -.2, .7, 0x6f9a48), (-.085, .02, .3, 1., 0x8fb45a))]), bein=lambda k: barfuss(k, h_('skirm'), None, T), gewehr=dict(L=.9, r=.012, stock=RATT2), ruecken=M54.korb54)
n54('gren', 'gren', None, bombe=lambda k, H: brandkrug(k, (H[0], H[1] + .02, H[2] + .03), BRO2, T, 1.08), rumpf=lambda k: (jacke(k, T, SWE2, LED2, 1.06, None, T, GOL), schuerze(k, LED, .12, .2, .15, .1), [(k.ball(BRO2, (x, .2, .14), .034, 0), k.cyl(SWE, (x, .23, .14), .013, .018, 5)) for x in (-.055, .055)]), arm=a_(T, None, 1.06, stulpe(LED, 1.1), h_('gren')), kopf=lambda k: helm54(k, h_('gren'), SWE, GOL, T, T, True))
n54('cuir', 'knight', {'*': 'knight'}, rumpf=lambda k: (jacke(k, T, SWE, GOL, 1.03, None, T), ringe(k, BRO, SWE2, 3, 1.06), spiegel(k, GOL, .33, .04, 1.09), achsel(k, BRO)), arm=a_(T, zier=stulpe(BRO, 1.08), haut=h_('rider_1')), kopf=lambda k: helm54(k, h_('rider_1'), BRO, GOL, T, T), schild=NIX, lanze=lambda k, H: schwert54(k, H, .6, SCHW, 1.2), ruecken=lambda k: M54.cape(k, T, 't', .27, .13, flare=1.5), ross=lambda k: (M54.ross54(k, 0x4a3226, 0x17110e, True), rossstirn(k, GOL, None))[0], sitz=(SWE, h_('rider_1')))
# ---------- Spezialeinheiten ----------
def kamm(k, h):
    """Kurzgeschorenes Haar mit Rotangreif und roter Blüte hinter dem Ohr"""
    head(k, h, HAK); lat(k, [(.0965, .552), (.099, .572), (.0965, .59)], [T, GOL], 8, (0, 0, -.006), cap=False, m=None); lat(k, [(.05, .612), (.036, .645)], HAK, 7, (0, 0, -.015)); two(k, [(-.1, .57, -.02), (-.13, .64, -.03), (-.115, .66, -.06), (-.095, .59, -.06)], [(0, 1, 2, 3)], T, 't')
def narben(k):
    """Schutzschnüre und Bronzespiegel auf der bloßen Brust, breite Schärpe in Spielerfarbe"""
    schaerpe54(k, T, 1, .075, GOL); k.tube(BRO, [(-.06, .425, .045), (-.02, .385, .083), (.03, .385, .083), (.062, .425, .045)], .011, 4)
n54('sp54a', 'spear', {'*': 'sword'}, speer=lambda k, H: phkak(k, H, 1.1), schild=NIX, rumpf=lambda k: (sampot(k, HAUT[2], T, SWE, 1.03, KREM, T), narben(k), k.rod(T, (-.115, .215, -.02), (.0, .225, -.105), .032, 5, m='t'), k.rod(T, (.115, .215, -.02), (.0, .225, -.105), .032, 5, m='t')), arm=a_(HAUT[2], None, 1.08, oberarm(T, 1.05), HAUT[2]), bein=lambda k: barfuss(k, HAUT[2], None, T), kopf=lambda k: kamm(k, HAUT[2]), ruecken=lambda k: two(k, [(-.05, .24, -.09), (.05, .24, -.09), (.075, .06, -.14), (0, .03, -.145), (-.075, .06, -.14)], [(0, 1, 2, 3, 4)], T, 't'))
def lader(k):
    """Zweiter Mann des Armbrustpaars: steht schräg hinter dem Schützen, spannt die zweite Armbrust und trägt das Bolzenbündel. Beine sind leg2 und leg3"""
    h = HAUT[5]; X, Z = -.3, -.45
    part = k.part; k.part = lambda n, p: part({'leg0': 'leg2', 'leg1': 'leg3'}[n], (p[0] + X, p[1], p[2] + Z))      # dieselben Beine wie der Schütze, damit alle vier leg-Teile gleich viele Ecken haben
    try: barfuss(k, h, LED2, None)
    finally: del k.part
    with k.at((X, 0, Z), .12):
        sampot(k, h, T, SWE, .99, T, GOL); turban54(k, h, SWE, T); schaerpe54(k, T, -1, .045)
        E, H = (.035, -.09, .02), (-.0, -.1, .13)                         # rechter Arm hält den Bolzen hin, linker trägt die gespannte Armbrust
        with k.at((SX, SHO, 0)): schlauch(k, [h, h], [(0, .012, 0), E, (.0, -.045, .15)], [.04, .034, .027], 5, ende=True); k.ball(h, (.0, -.042, .165), .033, 0); k.rod(RATT, (.0, -.04, .0), (.0, -.02, .36), .009, 4); k.cone(KL, (.0, -.02, .355), .02, .06, 4, (PI / 2, 0, 0))
        with k.at((-SX, SHO, 0)): schlauch(k, [h, h], [(0, .012, 0), (-.035, -.09, .02), (-.0, -.135, .12)], [.04, .034, .027], 5, ende=True); k.ball(h, (.0, -.135, .13), .033, 0)
        with k.at((-SX - .005, .245, .135), 0, 1, -1.2): k.box(HOL2, (0, -.02, .02), (.042, .042, .36), b=0); k.box(T, (0, -.022, .1), (.05, .05, .05), b=0, m='t'); k.tube(0xb07a3a, [(-.22, .05, .07), (-.12, .02, .16), (0, .012, .185), (.12, .02, .16), (.22, .05, .07)], [.009, .016, .019, .016, .009], 4); [k.rod(0xf2ede0, (e * .217, .05, .075), (0, .03, -.05), .0045, 3) for e in (1, -1)]
        k.rod(LED, (.05, .15, -.13), (-.05, .4, -.135), .05, 6); k.cyl(T, (0, .27, -.133), .054, .05, 6, 1, (0, 0, .38), m='t'); [k.rod(RATT, (-.05 + a, .38, -.135 + b), (-.078 + a * 1.4, .5, -.135 + b), .009, 3) for a, b in ((-.02, .02), (.02, .02), (0, -.02))]; [k.cone(SWE, (-.076 + a * 1.4, .48, -.135 + b), .018, .05, 3) for a, b in ((-.02, .02), (.02, .02), (0, -.02))]
def paar(k):
    figur(Neu(v, {'*': 'xbow'}, rumpf=lambda k: (weste(k, HAUT[0], T, SWE, GOL, 1.04, GOL, T), schaerpe54(k, SWE, 1, .03)), arm=a_(HAUT[0], None, 1.05, oberarm(T, 1.05), HAUT[0]), bein=lambda k: barfuss(k, HAUT[0], LED2, None), kopf=lambda k: lederkappe(k, HAUT[0]), armbrust=lambda k, H: armbrust54(k, H, 1.22), ruecken=lambda k: koecher54(k, 2, LED)), 'xbow')(k); lader(k)
ALL['u_sp54b_v54'] = U(sparsam(paar, [G54, globals()]))
