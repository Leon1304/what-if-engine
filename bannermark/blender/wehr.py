# Volk 20 Wehrmacht (Test-Volk, nur mit „Cheats erlauben“, siehe js/data.js FACTIONS[20]): Feldgrau, Stahlhelm, Karabiner, Stielhandgranaten, Panzer, MG-Bunker aus Beton,
# Kommandantur, Kaserne und Wohnbaracken; alle übrigen Bauten färbt js/late.js in Beton, Feldgrau und Teerpappe um.
# Bewusst ohne NS-Zeichen (kein Hakenkreuz, keine SS-Runen, kein Hoheitsadler) und ohne Rotes Kreuz: die Spielerfarbe tragen Helmband, Armbinden, Schulterklappen,
# Fahnen, Planen, Türen und Fliegertücher; das Balkenkreuz nur am Panzer.
# Maße wie überall: y hoch, Vorderseite +z, Zelle 1,5, Mensch .62. T = Spielerfarbe (Material t).
import math, re
from tracht import *
import spaet as SP
from nations import bx, crt, disc
from common import mast, stack
from empires import bod
from imm import stumpf
V3 = Vector
# ====================================================================== Farben
FG, FG2, FG3, FGK = 0x5f6752, 0x747b63, 0x474e3f, 0x3b4535                 # Feldgrau, heller, dunkler, Kragen
HLM, HLM2 = 0x50574a, 0x3e4439                                             # Stahlhelm
STF, KOP, BLE = 0x27221f, 0x2f2a26, 0x8e918a                               # Stiefel, Koppel, Blech
DRL, DRL2 = 0xb2ad91, 0x9c9779                                             # Drillich
TARN = (0x8b8a5c, 0x55653a, 0x6e5536, 0x3f4a30)                            # Splittertarn
WM, SCH = 0x34363a, 0x6b4a2e                                               # Waffenstahl, Gewehrschaft
LED = 0x3a2c22
BET, BET2, BET3 = 0xa4a398, 0x8e8d83, 0x71706a                             # Beton
PAP, PAP2 = 0x3e413e, 0x4f524c                                             # Teerpappe
PTZ, PTZ2 = 0xcac4b2, 0xb1aa97                                             # Putz
HW, HW2 = 0x6b6d55, 0x565944                                               # feldgrau gestrichenes Holz
GLAS, RAHM = 0x2b343c, 0xd6d2c6
SAND, SAND2 = 0xb19c72, 0x988760                                           # Sandsäcke
GRD, GRD2, ERD, ERD2 = 0x8f8670, 0x7f7762, 0x7a715a, 0x6c6650              # Schotterboden, Erde (schwach gesättigt: im Spiel Schotter, siehe js/assets.js MODERN)
PGR, PGR2, KET = 0x4c5356, 0x5d6467, 0x2d2c2a                              # Panzergrau, Kette
GUMMI, ROST = 0x232322, 0x7a5238
ZIEG = 0x8a4c3c
# ====================================================================== Figuren
def stahlhelm(k, band=T, c=HLM, haut=SK, tarn=None):
    """Stahlhelm mit ausgestelltem Rand und Nackenschirm; band = Helmband in der Spielerfarbe, tarn = Tarnbezug"""
    head(k, haut, 0x3a2a1c, hairs=False); c2 = TARN[0] if tarn else c
    glocke(k, [(.121, .552), (.105, .58), (.103, .612), (.088, .652), (.045, .68), (0, .686)], [tint(c, .86), c2, c2, tint(c2, 1.05), c2], 8, -.012)
    band and lat(k, [(.1048, .586), (.1036, .61)], band, 8, (0, 0, -.012), PI / 8, cap=False, m=mt(band))
    A = [PI * (.66 + .68 * i / 3) for i in range(4)]; P = [(math.sin(a) * .119, .556, math.cos(a) * .119 - .012) for a in A] + [(math.sin(a) * .127, .515, math.cos(a) * .127 - .02) for a in A]
    k.add(P, [(i + 1, i, 4 + i, 5 + i) for i in range(3)], tint(c, .9), jit=.02)
    if tarn: [fq(k, [(math.sin(a) * .1 + math.cos(a) * q * .02, y + e * .014, math.cos(a) * .1 - math.sin(a) * q * .02 - .012) for q, e in ((-1, -1), (1, -1), (1, 1), (-1, 1))], (math.sin(a), 0, math.cos(a)), TARN[i % 4]) for i, (a, y) in enumerate(((.4, .6), (1.8, .628), (3.1, .6), (4.4, .628), (5.6, .6)))]
def muetze(k, c=FG, schirm=False, band=None, haut=SK):
    """Feldmütze (Schiffchen) oder Einheitsfeldmütze mit kurzem Schirm"""
    head(k, haut, 0x3a2a1c, hairs=False)
    if schirm: glocke(k, [(.095, .556), (.097, .59), (.09, .628), (.06, .64), (0, .644)], c, 8, -.008); k.box(tint(c, .8), (0, .57, .09), (.13, .012, .06), (-.25, 0, 0), b=0)
    else: lat(k, [(.097, .552), (.095, .6), (.052, .628), (0, .632)], [tint(c, .9), c, c], 8, (0, 0, -.006), PI / 8, s=(.9, 1, 1.1))
    band and (lat(k, [(.0985, .582), (.0985, .596)], band, 8, (0, 0, -.006), PI / 8, cap=False, m=mt(band), s=(.9, 1, 1.1)) if not schirm else lat(k, [(.0985, .572), (.0985, .588)], band, 8, (0, 0, -.008), PI / 8, cap=False, m=mt(band)))
def bluse(k, c=FG, w=1., klappen=T, taschen=2, mantel=False, koppel=KOP, kragen=FGK):
    """Feldbluse mit Stehkragen, Brusttaschen, Knöpfen, Koppel mit Schloss und Patronentaschen; Schulterklappen in der Spielerfarbe"""
    torso(k, c, 'v', c, 'v', koppel, w, mantel); k.cyl(kragen, (0, .4, .004), .066 * w, .03, 6, .9, sq=.9)
    [vorn(k, tint(c, .86), s * .046 * w, .322, .0765 * w, .04, .038) for s in (1, -1)]; buttons(k, 0, .262, 4, .0775 * w, BLE, .045, .006, .006); vorn(k, BLE, 0, .23, .0815 * w, .034, .024)
    [fq(k, [(s * .068 * w, .422, -.036), (s * .1 * w, .422, -.036), (s * .1 * w, .422, .036), (s * .068 * w, .422, .036)], (0, 1, 0), klappen, mt(klappen)) for s in (1, -1)]
    taschen and [k.box(KOP, (s * .052 * w, .198, .078 * w), (.034, .036, .022), b=0) for s in (1, -1)][:taschen]
def vorn(k, c, x, y, z, w, h):
    """Flaches Rechteck mit Blick nach vorn (Taschen, Schloss, Flicken), Mitte unten bei (x, y, z)"""
    fq(k, [(x - w / 2, y, z), (x + w / 2, y, z), (x + w / 2, y + h, z), (x - w / 2, y + h, z)], (0, 0, 1 if z >= 0 else -1), c, mt(c))
def gepaeck(k, gas=True, spaten=True, rolle=FG3):
    """Sturmgepäck: Tragegestell mit Zeltbahn, Kochgeschirr, geriffelte Gasmaskenbüchse, Klappspaten"""
    k.box(KOP, (0, .25, -.088), (.11, .13, .022), b=0); k.rod(rolle, (-.085, .41, -.1), (.085, .41, -.1), .026, 5); k.cyl(FG3, (0, .29, -.108), .036, .06, 6, 1, (PI / 2, 0, 0))
    gas and (k.cyl(FG2, (.05, .1, -.095), .034, .15, 6, 1, (0, 0, .25)), k.cyl(tint(FG2, .8), (.068, .16, -.095), .036, .01, 6, 1, (0, 0, .25)))
    spaten and (k.box(KOP, (-.08, .08, -.09), (.05, .07, .018), b=0), k.rod(SCH, (-.08, .14, -.09), (-.08, .24, -.09), .009, 3))
def brotbeutel(k, s=-1): k.box(FG2, (s * .09, .14, -.03), (.03, .08, .1), b=0); k.cyl(FG3, (s * .1, .15, .04), .025, .07, 6)
def k98(k, p, L=.64, bay=False, zf=False, art='k98'):
    """Schusswaffe waagerecht nach +z wie sea.musket, p = Griff: Karabiner mit Kammerstängel und Riemen (bay = Seitengewehr, zf = Zielfernrohr), mp = Maschinenpistole, mg = Maschinengewehr"""
    with k.at(p):
        if art == 'mp':
            plate(k, [(-.03, .02), (.2, .02), (.2, -.014), (-.03, -.02)], .03, WM); k.rod(WM, (0, .004, .19), (0, .004, .34), .009, 5); k.rod(tint(WM, 1.2), (0, .004, .18), (0, .004, .28), .015, 6)
            k.box(WM, (0, -.14, .1), (.016, .12, .024), b=0); k.box(SCH, (0, -.07, .0), (.022, .05, .028), b=0); [k.rod(WM, (0, y, -.02), (0, y - .02, -.18), .006, 3) for y in (.005, -.04)]; k.box(WM, (0, -.07, -.185), (.03, .07, .012), b=0)
        elif art == 'mg':
            plate(k, [(-.2, .0), (-.06, .022), (-.02, .022), (-.02, -.026), (-.06, -.03), (-.2, -.056)], .03, KOP); k.box(WM, (0, -.012, .07), (.034, .05, .2), b=0); k.rod(WM, (0, .014, .17), (0, .014, .44), .017, 6)
            [k.cyl(0x1b1c1f, (0, .014, .22 + i * .07), .0185, .014, 6, 1, (PI / 2, 0, 0)) for i in range(3)]; k.rod(WM, (0, .014, .44), (0, .014, .52), .008, 4); k.cyl(WM, (0, .014, .5), .015, .04, 6, 1, (PI / 2, 0, 0))
            [k.rod(WM, (s * .008, .0, .4), (s * .05, -.15, .45), .005, 3) for s in (1, -1)]; k.cyl(WM, (-.03, .0, .09), .036, .028, 8, 1, (0, 0, PI / 2)); k.box(SCH, (0, -.07, .0), (.022, .05, .028), b=0)
        else:
            f = L * .66; plate(k, [(-.18, .008), (-.05, .02), (f, .016), (f, -.01), (.05, -.016), (-.045, -.024), (-.175, -.064)], .032, SCH); k.rod(WM, (0, .026, -.03), (0, .026, L), .011, 6, .9)
            k.box(WM, (0, .018, .02), (.022, .024, .12), b=0); k.rod(WM, (.012, .032, -.015), (.042, .02, -.02), .006, 3); k.ball(WM, (.044, .018, -.02), .01, 0); k.box(BLE, (0, -.006, f * .55), (.036, .03, .01), b=0); k.rod(KOP, (-.019, -.016, f * .5), (-.019, -.052, -.12), .004, 3)
            if bay: k.box(WM, (0, .012, L - .015), (.016, .022, .03), b=0); k.add([(.0, .044, L), (.011, .034, L), (0, .024, L), (-.011, .034, L), (0, .036, L + .21)], [(0, 3, 4), (3, 2, 4), (2, 1, 4), (1, 0, 4)], 0xc8ccd0)
            if zf: k.rod(WM, (0, .062, -.07), (0, .062, .12), .014, 6); [k.box(WM, (0, .034, z), (.012, .022, .014), b=0) for z in (-.02, .08)]
def stiel(k, H, s=1.):
    """Stielhandgranate in der Faust"""
    x, y, z = H; k.rod(0x8a6a44, (x, y - .06 * s, z + .01), (x, y + .12 * s, z + .04), .011, 5); k.cyl(0x50564a, (x, y + .11 * s, z + .038), .027 * s, .055 * s, 7)
def spaten(k, H, L=.3):
    """Klappspaten als Nahkampfwaffe"""
    with k.at(H, 0, 1, .55): k.rod(SCH, (0, -.07, 0), (0, L, 0), .011, 5); plate(k, [(-.055, L - .02), (.055, L - .02), (.055, L + .1), (0, L + .14), (-.055, L + .1)], .01, WM); k.box(BLE, (0, L - .035, 0), (.02, .03, .03), b=0)
def fernglas(k, H): x, y, z = H; k.box(KOP, (x, y, z + .03), (.07, .034, .06), b=0); k.box(BLE, (x, y + .008, z + .06), (.06, .018, .004), b=0)
def saebel(k, H, L=.42): swordw(k, H, L, .03, 0xd0d4d8, BLE, .55, True)
def fahne20(k, H):
    """Truppenfahne in der Spielerfarbe mit dunklem Saum, ohne Zeichen"""
    x, y, z = mast_(k, H, 1.16, c=0x5a4a3a, knauf=BLE); tuch(k, x, y - .06, z, .44, .42, 'gerade', T, None, FG3)
def stab20(k, H): x, y, z = stab_(k, H, .62, c=0x4a4a40); licht(k, (x, y + .05, z)); k.cyl(BLE, (x, y - .04, z), .02, .05, 6)
def tasche20(k, H): k.box(LED, (H[0], H[1] - .1, H[2] + .02), (.07, .08, .05), b=0); k.box(T, (H[0], H[1] - .04, H[2] + .046), (.074, .014, .008), b=0, m='t')
def ladung(k):
    """Geballte Ladung: Kiste mit Band in der Spielerfarbe und glimmender Zündschnur"""
    bx(k, 0x5a5f48, (0, 0, 0), (.22, .24, .16)); bx(k, T, (0, .1, 0), (.226, .04, .166)); [bx(k, KOP, (x, .24, 0), (.03, .012, .17)) for x in (-.06, .06)]; funke(k, [(0, .24, -.03), (.03, .29, -.02), (-.01, .325, .0), (.02, .36, .02)])
def ross20(k, c=0x6b4a32, mane=0x2a1d16, decke_=FG3, **kw):
    """Dienstpferd mit Satteldecke, Packtaschen und Zaumzeug"""
    pferd(k, c, mane, maehne='kurz', **kw); decke(k, SATTEL, .32, decke_, T); zaum(k, KOP, BLE); return SY
def beine(k, c=FG, boot=STF):
    """Hose in Marschstiefeln"""
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .052, HIP, 0)): k.rod(c, (0, .012, 0), (0, -.085, 0), .044, 5, .92); k.rod(boot, (0, -.17, 0), (0, -.075, 0), .037, 5, 1.08); k.box(boot, (0, -.19, .018), (.068, .048, .12), b=0)
def gamasche(k, c=DRL, boot=STF):
    """Hose mit Schnürschuhen und Gamaschen (Arbeitsdienst, Sanitäter)"""
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .052, HIP, 0)): k.rod(c, (0, .015, 0), (0, -.11, 0), .044, 5, .9); k.rod(tint(c, .82), (0, -.17, 0), (0, -.1, 0), .034, 5, 1.08); k.box(boot, (0, -.19, .016), (.064, .042, .11), b=0)
AR = lambda c=FG, w=1.: a_(c, None, w, oberarm(T, 1.02, .32, .62))
V20 = Volk(20, SK, flinte=k98, gewehrschuetzen=True,
    bein={'*': beine, 'worker': lambda k: gamasche(k, DRL), 'worker_1': lambda k: gamasche(k, FG2), 'healer': lambda k: gamasche(k, FG2)},
    arm={'*': AR(), 'worker': AR(DRL), 'worker_1': AR(FG2), 'spear_1': AR(FG, 1.04), 'sword_1': AR(FG, 1.04), 'archer_1': AR(FG2), 'knight': AR(FG3, 1.04), 'gren': AR(FG, 1.08), 'keg': AR(FG3, 1.08), 'skirm': AR(TARN[0])},
    rumpf={'*': lambda k: bluse(k), 'worker': lambda k: bluse(k, DRL, 1., T, 0, kragen=DRL2), 'worker_1': lambda k: (bluse(k, FG2, 1., T, 0), schuerze(k, LED, .12, .14, .1, .12)), 'scout': lambda k: (bluse(k, FG, 1., T, 1), strap(k, 1, KOP, .02)),
           'spear': lambda k: bluse(k, FG, 1.02), 'spear_1': lambda k: (bluse(k, FG, 1.04, T, 2, True), strap(k, -1, KOP, .02)), 'sword': lambda k: (bluse(k, FG, 1.03), brotbeutel(k)), 'sword_1': lambda k: (bluse(k, FG3, 1.05, T, 2, True), brotbeutel(k)),
           'archer': lambda k: bluse(k, FG), 'archer_1': lambda k: (bluse(k, FG2, 1., T, 2), brotbeutel(k)), 'xbow': lambda k: bluse(k, FG2, 1., T, 1), 'healer': lambda k: (bluse(k, FG2, 1.02, T, 0), k.box(LED, (.06, .19, .08), (.05, .05, .03), b=0)),
           'banner': lambda k: bluse(k, FG, 1.04, T, 0, True), 'knight': lambda k: (bluse(k, FG3, 1.05, T, 2, True), strap(k, 1, KOP, .024)), 'rider': lambda k: bluse(k, FG, 1., T, 1), 'rider_1': lambda k: (bluse(k, FG, 1.03, T, 2), strap(k, -1, KOP, .02)),
           'gunner': lambda k: (bluse(k, FG, 1.04, T, 0), strap(k, 1, 0xb08a4a, .03)), 'musk': lambda k: bluse(k, FG, 1.03), 'skirm': lambda k: (bluse(k, TARN[0], 1., T, 1), [vorn(k, TARN[1 + i % 3], x, y, .079, .05, .04) for i, (x, y) in enumerate(((-.04, .3), (.04, .36), (.02, .16), (-.05, .14)))]),
           'gren': lambda k: (bluse(k, FG, 1.07, T, 0), [stiel(k, (s * .05, .2, .09), .8) for s in (1, -1)]), 'drag': lambda k: bluse(k, FG, 1.02, T, 2, True), 'keg': lambda k: bluse(k, FG3, 1.06, T, 0)},
    kopf={'*': lambda k: stahlhelm(k), 'worker': lambda k: muetze(k, DRL2, False, T), 'worker_1': lambda k: muetze(k, FG, True, T), 'scout': lambda k: muetze(k, FG, True, T), 'archer': lambda k: muetze(k, FG, False, T), 'healer': lambda k: muetze(k, FG2, True, T),
          'rider': lambda k: muetze(k, FG, True, T), 'skirm': lambda k: stahlhelm(k, T, HLM, SK, True), 'xbow': lambda k: stahlhelm(k, T, HLM2)},
    ruecken={'*': lambda k: None, 'spear': lambda k: gepaeck(k), 'spear_1': lambda k: gepaeck(k), 'sword': lambda k: gepaeck(k, True, False), 'sword_1': lambda k: gepaeck(k, True, False), 'musk': lambda k: gepaeck(k), 'archer_1': lambda k: gepaeck(k, True, False, TARN[1]),
             'gunner': lambda k: gepaeck(k, False, True), 'keg': lambda k: gepaeck(k, True, False), 'worker_1': lambda k: ruecklast(k, LED, (.15, .15, .06), .25), 'banner': lambda k: gepaeck(k, True, False), 'gren': lambda k: gepaeck(k, True, False)},
    schild={'*': lambda k, p, ry: None},
    speer={'*': lambda k, H: _aufrecht(k, H), 'rider': lambda k, H: saebel(k, H), 'rider_1': lambda k, H: saebel(k, H, .46)}, klinge={'*': spaten, 'sword_1': lambda k, H: spaten(k, H, .34)}, lanze=lambda k, H: saebel(k, H, .5),
    armbrust=lambda k, H: None, signal=fernglas, stab=stab20, linke={'healer': tasche20, 'gren': lambda k, H: stiel(k, H, .9), '*': lambda k, H: None}, fahne=fahne20, bombe=stiel,
    gewehr={'*': dict(L=.64), 'spear': dict(L=.64, bay=True), 'musk': dict(L=.66, bay=True), 'skirm': dict(L=.7, zf=True), 'gunner': dict(art='mg'), 'drag': dict(L=.5), 'xbow': dict(L=.6), 'archer_1': dict(L=.66, zf=True)},
    fass=ladung,
    ross={'*': lambda k: ross20(k), 'scout': lambda k: ross20(k, 0xb0885a, 0x5a4030), 'rider_1': lambda k: ross20(k, 0x3a2a22, 0x1c1512, FG, sock=0xeee4d0), 'knight': lambda k: ross20(k, 0x2a211c, 0x14100e, KOP), 'drag': lambda k: ross20(k, 0x8a6a4a)},
    sitz={'*': (FG, STF), 'worker': (DRL, STF)})
def _aufrecht(k, H):
    """Karabiner mit aufgepflanztem Seitengewehr senkrecht in der Faust (Rolle Speer: sticht wie ein Speer)"""
    with k.at((H[0], H[1] + .2, H[2] + .02), 0, 1, -PI / 2 + .1): k98(k, (0, 0, 0), .64, True)
VU20 = Volk(20, SK, flinte=k98, gewehrschuetzen=True, **{a: b for a, b in V20.__dict__.items() if a not in ('nr', 'haut', 'flinte', 'gewehrschuetzen')})
VU20.__dict__.update(
    rumpf={'*': lambda k: (bluse(k, TARN[0], 1.06, T, 0), [vorn(k, TARN[1 + i % 3], x, y, .084, .05, .045) for i, (x, y) in enumerate(((-.045, .32), (.045, .36), (.0, .27), (-.04, .14), (.05, .13)))], [vorn(k, TARN[1 + i % 3], x, y, -.083, .06, .05) for i, (x, y) in enumerate(((-.03, .3), (.04, .2)))], [k.box(KOP, (s * .055, .2, .085), (.03, .07, .02), b=0) for s in (1, -1)], stiel(k, (.03, .2, .1), .8))},
    kopf={'*': lambda k: stahlhelm(k, T, HLM, SK, True)}, arm={'*': a_(TARN[0], None, 1.04, oberarm(T, 1.04, .3, .64))}, ruecken={'*': lambda k: gepaeck(k, True, True, TARN[1])}, gewehr={'*': dict(art='mp')})
ALL = alle(V20) | {'u_f20': U(figur(VU20, 'musk'))}
# ---------- späte Zeit: Gardist (Stahlhelm, weiße Riemen, Seitengewehr), Repetierschütze (Feldmantel, Maschinenpistole), Kürassier (Reiter im Ledermantel mit Säbel)
class Spaet20(SP.Spaet):
    def __init__(s, v, u): s.v, s.u, s.nr, s.haut = v, u, v.nr, v.haut; s.flinte = k98; s.gewehrschuetzen = True
    def __call__(s, feld, r, k, *a):
        u, v = s.u, s.v
        if u == 'guard':
            if feld == 'kopf': return stahlhelm(k, T, HLM2)
            if feld == 'gewehr': return dict(L=.66, bay=True)
            if feld == 'ruecken': return gepaeck(k)
            if feld == 'rumpf': bluse(k, FG3, 1.05, T, 2); [strap(k, e, 0xe8e4d8, .028, f=1.08, o=.004 + .002 * e) for e in (1, -1)]; return k.box(BLE, (0, .36, .085), (.06, .04, .008), b=0)
        if u == 'rep':
            if feld == 'gewehr': return dict(art='mp')
            if feld == 'ruecken': return gepaeck(k, True, True)
            if feld == 'rumpf': bluse(k, FG, 1.06, T, 2, True); return [k.box(KOP, (x, .2, .087), (.028, .07, .02), b=0) for x in (-.05, .05)]
            if feld == 'kopf': return muetze(k, FG, True, T)
        if u == 'cuir':
            if feld == 'lanze': return saebel(k, *a, .5)
            if feld in ('schild', 'ruecken'): return None
            if feld == 'rumpf': return bluse(k, 0x3a3430, 1.06, T, 0, True, KOP, 0x2a2622)
            if feld == 'kopf': return stahlhelm(k, T, HLM2)
            if feld == 'ross': return ross20(k, 0x1e1a17, 0x0e0c0b, T)
        return v(feld, SP.BASIS[u][1].get(feld, SP.BASIS[u][0]), k, *a)
ALL |= {f'u_{u}_f20': U(figur(Spaet20(V20, u), SP.BASIS[u][0])) for u in SP.BASIS}
# ====================================================================== Bauteile
def slab(k, c, P, t, m=None):
    """Ebene Platte aus vier Ecken P (gegen den Uhrzeigersinn oder mit ihm), Dicke t nach oben bzw. außen"""
    A, B, C_, D = [V3(p) for p in P]; n = (B - A).cross(D - A).normalized(); n = -n if n.y < -1e-6 or (abs(n.y) <= 1e-6 and n.dot(A) < 0) else n
    Q = [A, B, C_, D] + [q + n * t for q in (A, B, C_, D)]; c0 = sum(Q, V3()) / 8; G = []
    for f in [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]: a, b, cc = Q[f[0]], Q[f[1]], Q[f[2]]; G.append(f if (b - a).cross(cc - a).dot(a - c0) > 0 else tuple(reversed(f)))
    k.add([tuple(q) for q in Q], G, c, m or mt(c))
def dach(k, p, w, d, h, c=PAP, over=.12, t=.05, ry=0, giebel=None, gt=.06):
    """Satteldach, First entlang x; p = Mitte auf Traufhöhe; giebel = Farbe der Giebeldreiecke"""
    with k.at(p, ry):
        W, D = w / 2 + over, d / 2 + over * .8; H = h * D / (d / 2)
        for s in (1, -1): slab(k, c, [(-W, h - H, s * D), (W, h - H, s * D), (W, h, 0), (-W, h, 0)], t)
        k.box(tint(c, .8), (0, h - .01, 0), (w + 2 * over + .02, .05, .07), b=0)
        if giebel is not None:
            for e in (1, -1):
                with k.at((e * (w / 2 - gt / 2), 0, 0), PI / 2): k.gablewall(giebel, (0, 0, 0), d, h, gt)
def fenster(k, p, w=.22, h=.27, ry=0, c=RAHM, laden=None):
    """Fenster mit hellem Rahmen und Fensterkreuz; p = Mitte unten auf der Wand, Blick +z; laden = Farbe der Läden"""
    with k.at(p, ry):
        bx(k, c, (0, -.02, .0), (w + .06, .03, .05)); bx(k, c, (0, 0, .0), (w + .03, h + .03, .025)); bx(k, GLAS, (0, .015, .006), (w, h, .025)); bx(k, c, (0, .015, .014), (.018, h, .02)); bx(k, c, (0, h * .62, .014), (w, .018, .02))
        laden and [bx(k, laden, (e * (w / 2 + .07), 0, .01), (.12, h + .02, .02)) for e in (1, -1)]
def tuer(k, p, w=.34, h=.62, ry=0, c=T, rahmen=HW2, stufe=BET2):
    """Tür in der Spielerfarbe mit Rahmen, Klinke und Betonstufe; p = Mitte unten auf der Wand"""
    with k.at(p, ry):
        bx(k, rahmen, (0, 0, 0), (w + .07, h + .05, .03)); bx(k, c, (0, 0, .012), (w, h, .03)); bx(k, tint(c, .85) if c != T else T, (0, h * .55, .03), (w * .7, h * .3, .01)); k.ball(BLE, (w * .36, h * .48, .035), .018, 0)
        stufe and bx(k, stufe, (0, 0, .09), (w + .16, .06, .2))
def sandsack(k, p, L, n=2, ry=0, d=.16, h=.075, bogen=0.):
    """Sandsackwall aus n versetzten Lagen über die Länge L (entlang x), p = Mitte unten; bogen = Krümmung"""
    with k.at(p, ry):
        for j in range(n):
            m = max(1, round(L / .2)); o = .5 * (j % 2)
            for i in range(m + (j % 2 == 0)):
                x = -L / 2 + (i + (0 if j % 2 == 0 else .5)) * L / m
                if x > L / 2 + .01: continue
                z = bogen * (x / max(L / 2, .01)) ** 2; k.box(mix(SAND, SAND2, k.R(0, 1)), (x, j * h, z), (.19 * k.R(.92, 1.04), h * .98, d), (0, k.R(-.08, .08), 0), b=.02 if j == n - 1 else 0, jit=.06)
def stacheldraht(k, a, b, h=.34, n=None):
    """Stacheldrahtzaun aus X-Böcken und drei Drahtreihen von a nach b (x, z)"""
    L = math.dist(a, b); n = n or max(1, round(L / .7)); P = [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n + 1)]; ang = math.atan2(b[0] - a[0], b[1] - a[1])
    for x, z in P:
        with k.at((x, 0, z), ang): [k.rod(0x5a4a3a, (e * .1, 0, 0), (-e * .06, h + .04, 0), .012, 4) for e in (1, -1)]
    for y in (h * .35, h * .7, h): [k.rod(0x5c5c58, (P[i][0], y, P[i][1]), (P[i + 1][0], y - .02, P[i + 1][1]), .004, 3) for i in range(n)]
def igel(k, p, s=1., ry=0):
    """Panzersperre aus drei gekreuzten Stahlträgern (Tschechenigel)"""
    with k.at(p, ry, s): [k.beam(ROST if i == 1 else 0x5a514a, a, b, .05, .05, 0) for i, (a, b) in enumerate((((-.22, .0, -.22), (.22, .44, .22)), ((.22, .0, -.22), (-.22, .44, .22)), ((-.25, .22, .0), (.25, .22, .0))))]
def kanister(k, p, ry=0, c=FG3): bx_ = k.at(p, ry); bx_.__enter__(); k.box(c, (0, 0, 0), (.1, .16, .06), b=.01); k.box(tint(c, .8), (0, .16, 0), (.06, .02, .02), b=0); bx_.__exit__(None, None, None)
def fass(k, p, c=0x4a5047, liegend=False):
    if liegend: lat(k, [(.08, -.12), (.085, -.1), (.085, .1), (.08, .12)], [c, tint(c, 1.1), c], 8, (p[0], p[1] + .085, p[2]), rx=PI / 2, cap=tint(c, .8))
    else: lat(k, [(.08, 0), (.085, .02), (.085, .22), (.08, .24)], [c, tint(c, 1.1), c], 8, p, k.R(), tint(c, .8))
def kisten(k, p, n=3, ry=0, c=HW):
    """Munitionskisten gestapelt"""
    with k.at(p, ry): [(k.box(mix(c, HW2, k.R(0, 1)), (x, y, z), (.26, .12, .16), (0, k.R(-.1, .1), 0), b=.01), k.box(KOP, (x, y + .1, z), (.27, .015, .02), b=0)) for i, (x, y, z) in enumerate(((-.14, 0, 0), (.14, 0, .02), (0, .12, .01), (-.13, 0, .2), (.13, .12, 0))[:n])]
def flagge(k, p, h=1.5, w=.6, l=.42): mast(k, p, h, w, l, 'flat', knob=BLE)
def funkmast(k, p, h=2.2):
    """Funkmast mit Querstreben, Abspannseilen und Wimpel"""
    x, y, z = p; k.rod(0x5a5c58, (x, y, z), (x, y + h, z), .025, 5, .5); [k.rod(0x5a5c58, (x - .12, y + h * q, z), (x + .12, y + h * q, z), .008, 3) for q in (.55, .75, .92)]
    [k.rod(0x6a6a66, (x, y + h * .85, z), (x + dx, y, z + dz), .004, 3) for dx, dz in ((.5, .3), (-.5, .3), (0, -.55))]; two(k, [(x, y + h, z), (x + .16, y + h - .05, z), (x, y + h - .1, z)], [(0, 1, 2)], T, 't')
def wagen(k, p, ry=0, c=FG3, plane=None):
    """Kübelwagen: kantiger offener Geländewagen mit Ersatzrad und Verdeck; plane = Farbe des Verdecks"""
    with k.at(p, ry):
        k.box(c, (0, .12, .05), (.5, .18, 1.0), b=.03); slab(k, c, [(-.25, .3, .55), (.25, .3, .55), (.25, .2, .62), (-.25, .2, .62)], .02); k.box(tint(c, .85), (0, .3, .25), (.48, .03, .5), b=0)
        k.box(GLAS, (0, .3, .5), (.46, .16, .02), (-.2, 0, 0), b=0); k.box(c, (0, .44, .51), (.5, .02, .03), b=0); [k.box(KOP, (x, .3, z), (.16, .1, .14), b=0) for x in (-.12, .12) for z in (.2, -.1)]
        k.box(plane or tint(c, .8), (0, .3, -.38), (.5, .1, .2), b=.02, m=mt(plane or c)); [k.cyl(GUMMI, (x, .11, z), .11, .08, 8, 1, (0, 0, PI / 2)) for x in (-.29, .21) for z in (.34, -.3)]
        k.cyl(GUMMI, (0, .3, -.52), .1, .06, 8, 1, (PI / 2, 0, 0)); [k.cyl(0xf0e6b0, (x, .26, .56), .03, .02, 6, 1, (PI / 2, 0, 0), m='g') for x in (-.16, .16)]
def lkw(k, p, ry=0, c=FG3, plane=FG2):
    """Lastwagen mit Pritsche und Plane in der Spielerfarbe"""
    with k.at(p, ry):
        k.box(KOP, (0, .14, 0), (.36, .08, 1.7), b=0); k.box(c, (0, .2, .62), (.58, .36, .4), b=.03); k.box(c, (0, .2, .92), (.5, .22, .22), b=.03); k.box(GLAS, (0, .4, .83), (.5, .12, .02), b=0); k.box(tint(c, .8), (0, .56, .64), (.6, .03, .44), b=0)
        k.box(HW, (0, .22, -.3), (.62, .16, 1.0), b=0); k.box(T, (0, .38, -.3), (.6, .3, 1.0), b=.04, m='t'); [k.rod(HW2, (e * .3, .38, z), (e * .3, .7, z), .01, 3) for e in (1, -1) for z in (-.75, -.3, .15)]
        [k.cyl(GUMMI, (x, .14, z), .14, .1, 8, 1, (0, 0, PI / 2)) for x in (-.3, .2) for z in (.68, -.45, -.7)]; [k.cyl(0xf0e6b0, (x, .32, 1.03), .03, .02, 6, 1, (PI / 2, 0, 0), m='g') for x in (-.18, .18)]
def feldkueche(k, p, ry=0):
    """Feldküche auf zwei Rädern mit Kessel und rauchendem Schornstein"""
    with k.at(p, ry):
        k.box(FG3, (0, .14, 0), (.4, .06, .8), b=0); lat(k, [(.16, .2), (.17, .42), (.15, .46), (.06, .5)], [FG3, tint(FG3, 1.1), BLE], 9, (0, 0, .1)); k.cyl(BLE, (0, .2, -.22), .12, .2, 8); stack(k, (.08, .4, -.25), .03, .5, KOP, 1, BLE, True, 6, False)
        [k.cyl(GUMMI, (x, .17, 0), .17, .06, 10, 1, (0, 0, PI / 2)) for x in (-.24, .24)]; k.rod(FG3, (0, .14, .4), (0, .05, .75), .015, 4)
def zelt(k, p, w=1.0, d=.9, h=.6, ry=0, c=FG2, c2=None, offen=True):
    """Zelt aus Zeltbahnen: Firststange, zwei Dachflächen, Giebel, Eingang offen; c2 = Farbe der Eingangsklappe"""
    with k.at(p, ry):
        for s in (1, -1): two(k, [(-w / 2, 0, s * d / 2), (w / 2, 0, s * d / 2), (w / 2, h, 0), (-w / 2, h, 0)], [(0, 1, 2, 3)], mix(c, TARN[1], .2) if s < 0 else c)
        two(k, [(-w / 2, 0, -d / 2), (-w / 2, 0, d / 2), (-w / 2, h, 0)], [(0, 1, 2)], tint(c, .9)); x = w / 2
        if offen: two(k, [(x, 0, -d / 2), (x, 0, -.06), (x, h * .9, 0)], [(0, 1, 2)], tint(c, .9)); two(k, [(x, 0, d / 2), (x + .08, 0, .14), (x, h * .9, 0)], [(0, 1, 2)], c2 or tint(c, .9), mt(c2 or c)); k.add([(x - .01, 0, -.05), (x - .01, 0, .05), (x - .01, h * .8, 0)], [(0, 1, 2)], 0x1e1c1a, jit=0)
        else: two(k, [(x, 0, -d / 2), (x, 0, d / 2), (x, h, 0)], [(0, 1, 2)], tint(c, .9))
        [k.rod(0x5a4a3a, (e * (w / 2 + .02), 0, 0), (e * (w / 2 + .02), h + .05, 0), .012, 4) for e in (1, -1)]; [k.rod(0x9a9078, (e * (w / 2 + .02), h, 0), (e * (w / 2 + .3), 0, 0), .004, 3) for e in (1, -1)]
def baracke(k, p, w, d, h, ry=0, wand=HW, dach_=PAP, fenster_n=3, tuer_x=0., sockel=BET2, rh=None, laden=None, giebel_fenster=False):
    """Holzbaracke: Betonsockel, Bretterwand mit Deckleisten, Fensterreihe, Satteldach aus Teerpappe, Tür in der Spielerfarbe (Front +z)"""
    with k.at(p, ry):
        k.box(sockel, (0, 0, 0), (w + .06, .1, d + .06), b=0); k.box(wand, (0, .1, 0), (w, h, d), b=0)
        nl = max(3, round(w / .16)); [k.box(tint(wand, .86), (-w / 2 + w * (i + .5) / nl, .1, e * (d / 2 + .004)), (.022, h, .01), b=0) for i in range(nl) for e in (1, -1)]
        nd = max(2, round(d / .16)); [k.box(tint(wand, .86), (e * (w / 2 + .004), .1, -d / 2 + d * (i + .5) / nd), (.01, h, .022), b=0) for i in range(nd) for e in (1, -1)]
        dach(k, (0, h + .1, 0), w, d, rh or d * .3, dach_, .12, .045, 0, wand)
        slots = [(-w / 2 + w * (i + .5) / fenster_n) for i in range(fenster_n)]; slots = [x for x in slots if abs(x - tuer_x) > .3]
        [fenster(k, (x, .38, d / 2 + .01), .22, .26, 0, RAHM, laden) for x in slots]; [fenster(k, (x, .38, -d / 2 - .01), .22, .26, PI) for x in slots[::2]]
        tuer(k, (tuer_x, .1, d / 2 + .01), .3, .56)
        giebel_fenster and [fenster(k, (e * (w / 2 + .01), .5, 0), .18, .2, e * PI / 2) for e in (1, -1)]
def block(k, p, w, d, h, ry=0, c=PTZ, geschosse=2, fen=4, sockel=BET2, attika=True, tuer_=True, dachc=PAP2, laden=None):
    """Massiver Bau mit Putz, Betonsockel, Gesims, Fensterreihen je Geschoss und Flachdach mit Attika (Front +z)"""
    with k.at(p, ry):
        k.box(sockel, (0, 0, 0), (w + .06, .14, d + .06), b=0); k.box(c, (0, .14, 0), (w, h - .14, d), b=.02); gh = (h - .14) / geschosse
        [k.box(tint(c, .9), (0, .14 + gh * g - .02, 0), (w + .04, .04, d + .04), b=0) for g in range(1, geschosse)]
        k.box(tint(c, .86), (0, h, 0), (w + .08, .06, d + .08), b=0); k.box(dachc, (0, h + .06, 0), (w, .02, d), b=0)
        attika and [k.box(tint(c, .92), (0, h + .06, e * (d / 2 - .02)), (w + .08, .1, .06), b=0) for e in (1, -1)] + [k.box(tint(c, .92), (e * (w / 2 - .02), h + .06, 0), (.06, .1, d), b=0) for e in (1, -1)]
        for g in range(geschosse):
            for i in range(fen):
                x = -w / 2 + w * (i + .5) / fen
                if tuer_ and g == 0 and abs(x) < w / fen * .6: continue
                fenster(k, (x, .14 + gh * g + gh * .3, d / 2 + .01), .2, gh * .45, 0, RAHM, laden); fenster(k, (x, .14 + gh * g + gh * .3, -d / 2 - .01), .2, gh * .45, PI)
        tuer_ and tuer(k, (0, .14, d / 2 + .01), .34, gh * .78)
def schlagbaum(k, p, L=1.2, ry=0):
    """Schlagbaum in Spielerfarbe und Weiß mit Gegengewicht"""
    with k.at(p, ry): k.box(HW2, (-L / 2, 0, 0), (.12, .4, .12), b=0); [k.box(T if i % 2 == 0 else 0xeae6dc, (-L / 2 + .1 + i * L / 6, .36, 0), (L / 6, .05, .05), b=0, m='t' if i % 2 == 0 else 'v') for i in range(6)]; k.box(BET3, (-L / 2 - .12, .3, 0), (.1, .14, .1), b=0)
def wachhaus(k, p, ry=0):
    """Schilderhäuschen mit Streifen in Spielerfarbe"""
    with k.at(p, ry):
        k.box(0xeae6dc, (0, 0, 0), (.36, .74, .36), b=.01); [slab(k, T, [(-.181, .1 + i * .22, .181), (-.181, .2 + i * .22, .181), (-.181, .3 + i * .22, -.181), (-.181, .2 + i * .22, -.181)], .005, 't') for i in range(2)]
        k.box(0x1e1c1a, (0, .04, .17), (.24, .58, .02), b=0); slab(k, PAP, [(-.24, .74, .26), (.24, .74, .26), (.24, .84, -.24), (-.24, .84, -.24)], .03)
def mann(k, p, ry=0, c=FG):
    """Stehender Soldat als Bauschmuck (wie inka.leute, nur Feldgrau mit Stahlhelm)"""
    with k.at(p, ry): k.rod(STF, (.04, 0, 0), (.04, .2, 0), .03, 4); k.rod(STF, (-.04, 0, 0), (-.04, .2, 0), .03, 4); k.cyl(c, (0, .18, 0), .075, .22, 6, .9, sq=.8); k.cyl(T, (0, .34, 0), .07, .025, 6, m='t'); k.ball(SK, (0, .45, 0), .06, 0); lat(k, [(.085, .46), (.07, .5), (0, .53)], [HLM, HLM], 6)
def mast_t(k, p, h=1.4): flagge(k, p, h, .55, .38)
def tisch(k, p, ry=0):
    """Kartentisch mit Karte, Fernsprecher und Kiste"""
    with k.at(p, ry): k.box(HW2, (0, .26, 0), (.5, .03, .3), b=0); [k.rod(HW2, (x, 0, z), (x, .26, z), .012, 4) for x in (-.22, .22) for z in (-.12, .12)]; k.box(0xe9e2c8, (-.05, .29, 0), (.3, .004, .22), b=0); k.box(T, (-.05, .294, .02), (.08, .004, .05), b=0, m='t'); k.box(KOP, (.18, .29, 0), (.08, .05, .06), b=0)
def grund(k, w, d, c=GRD): bod(k, w, d, c, 16, 2, 3)
def scheibe(k, p, ry=0):
    """Schießscheibe: Papierbogen mit Ringen auf zwei Pfosten, Erdwall dahinter"""
    with k.at(p, ry):
        [k.rod(0x6a5a44, (e * .16, 0, 0), (e * .16, .62, 0), .014, 4) for e in (1, -1)]; k.box(0xe9e4d4, (0, .2, .01), (.34, .4, .012), b=0); [disc(k, c, (0, .4, .018 + i * .002), r, 10) for i, (c, r) in enumerate(((0x2a2a2a, .14), (0xe9e4d4, .1), (0x2a2a2a, .06), (T, .025)))]
        k.box(ERD, (0, 0, -.18), (.6, .32, .2), b=.04)
def tarnnetz(k, p, w, d, h, ry=0):
    """Tarnnetz auf vier Stangen: grobes Gitter mit Laubflecken"""
    with k.at(p, ry):
        [k.rod(0x5a4a3a, (e * w / 2, 0, f * d / 2), (e * w / 2, h, f * d / 2), .012, 4) for e in (1, -1) for f in (1, -1)]
        n = 4; [k.rod(0x4a4a32, (-w / 2, h - .03 * (i % 2), -d / 2 + d * i / n), (w / 2, h - .03 * (i % 2), -d / 2 + d * i / n), .005, 3) for i in range(n + 1)]; [k.rod(0x4a4a32, (-w / 2 + w * i / n, h, -d / 2), (-w / 2 + w * i / n, h, d / 2), .005, 3) for i in range(n + 1)]
        for i in range(10): x, z = k.R(-w / 2 + .1, w / 2 - .1), k.R(-d / 2 + .1, d / 2 - .1); two(k, [(x - .12, h - .02, z - .08), (x + .1, h - .03, z - .1), (x + .13, h - .02, z + .08), (x - .08, h - .04, z + .11)], [(0, 1, 2, 3)], k.pick([TARN[1], TARN[2], TARN[3], 0x6a7a44]))
# ====================================================================== Panzer
def n20_panzer(k):
    """Kampfpanzer (frei nach den Mittleren Panzern um 1940): Laufwerk mit fünf Laufrollen je Seite (Teile wheel0–9), Wanne mit Kettenabdeckung, Turm mit Kommandantenkuppel,
    Kanone als Teil ram (Rückstoß und Höhenrichtung wie die Feldkanone), Balkenkreuz an den Seiten; Spielerfarbe in Turmband, Turmnummer, Wimpel und Fliegertuch auf dem Heck"""
    k.ao = .3; k.jit = .035
    for s in (1, -1):
        plate(k, [(-1.0, .13), (-.9, .03), (.88, .03), (1.0, .15), (.96, .32), (-.98, .3)], .24, KET, x=s * .5)
        [k.box(tint(KET, 1.2), (s * .5, .3, -.85 + i * .19), (.25, .02, .05), b=0) for i in range(10)]; [k.box(tint(KET, 1.2), (s * .5, .015, -.8 + i * .19), (.25, .02, .05), b=0) for i in range(9)]
        k.cyl(PGR2, (s * .63, .24, .92), .1, .05, 8, 1, (0, 0, PI / 2)); [k.box(KOP, (s * .66, .24, .92), (.02, .17, .03), (a, 0, 0), b=0) for a in (0, PI / 3, -PI / 3)]          # Antriebsrad mit Zähnen
        k.cyl(PGR2, (s * .63, .2, -.94), .09, .05, 8, 1, (0, 0, PI / 2))                                                                                                           # Leitrad
        [k.cyl(PGR, (s * .63, .33, z), .035, .04, 6, 1, (0, 0, PI / 2)) for z in (-.55, 0, .55)]                                                                                    # Stützrollen
    for i, (s, z) in enumerate([(s, z) for s in (1, -1) for z in (-.62, -.31, 0., .31, .62)]):
        with k.part(f'wheel{i}', (s * .64, .14, z)): k.cyl(PGR2, (-.03, 0, 0), .125, .06, 10, 1, (0, 0, -PI / 2)); k.cyl(GUMMI, (-.034, 0, 0), .128, .016, 10, 1, (0, 0, -PI / 2)); k.cyl(BLE, (.03, 0, 0), .04, .012, 6, 1, (0, 0, -PI / 2))
    k.box(PGR, (0, .12, -.02), (.78, .3, 1.86), b=.02)                                                                                                                              # Wanne
    for s in (1, -1): k.box(PGR, (s * .52, .42, -.04), (.3, .025, 2.0), b=0); k.box(PGR, (s * .52, .32, .97), (.3, .12, .03), (-.6, 0, 0), b=0)                                     # Kettenabdeckung
    k.box(PGR, (0, .42, -.22), (1.04, .2, 1.46), b=.02); slab(k, PGR2, [(-.52, .42, .5), (.52, .42, .5), (.52, .62, .5), (-.52, .62, .5)], .02)                                     # Aufbau
    slab(k, PGR, [(-.52, .62, .5), (.52, .62, .5), (.39, .42, .96), (-.39, .42, .96)], .04); k.box(PGR, (0, .12, .93), (.78, .3, .08), (-.5, 0, 0), b=0)                             # Bug
    [k.box(KET, (x, .5, .74), (.2, .035, .1), (-.55, 0, 0), b=0) for x in (-.22, 0, .22)]                                                                                          # Ersatzkettenglieder
    k.box(KOP, (-.24, .5, .52), (.14, .07, .02), b=0); k.cyl(WM, (.24, .54, .5), .05, .04, 8, 1, (PI / 2, 0, 0)); k.rod(WM, (.24, .54, .52), (.24, .54, .66), .012, 5)              # Sehschlitz, Bugmaschinengewehr
    k.box(tint(PGR, .9), (0, .62, -.66), (.9, .02, .52), b=0); [k.box(KOP, (x, .64, -.66), (.18, .015, .4), b=0) for x in (-.24, 0, .24)]                                          # Motordeck mit Lüftern
    k.box(T, (.0, .645, -.72), (.5, .008, .34), b=0, m='t'); [k.rod(KOP, (e * .27, .64, -.92), (e * .27, .58, -.98), .03, 6) for e in (1, -1)]                                       # Fliegertuch, Auspuff
    k.box(FG3, (0, .52, -.98), (.5, .14, .12), b=.02); [kanister(k, (e * .36, .62, -.4), 0, FG3) for e in (1, -1)]; k.rod(SCH, (-.4, .63, .1), (-.4, .63, -.5), .012, 4); k.box(WM, (-.4, .62, .14), (.06, .01, .09), b=0)
    for s in (1, -1):                                                                                                                                                              # Balkenkreuz
        with k.at((s * .522, .52, -.32), s * PI / 2):
            for a, b, c, z in ((.13, .045, 0xe8e6e0, .002), (.1, .028, 0x1a1a1a, .004)): k.box(c, (0, -a, z), (b * 2, a * 2, .002), b=0); k.box(c, (0, -b, z), (a * 2, b * 2, .002), b=0)
    with k.at((0, .62, -.08)):                                                                                                                                                     # Turm
        stumpf(k, PGR, (0, 0, 0), .84, .9, .74, .78, .28); bx(k, tint(PGR, 1.06), (0, .28, -.02), (.72, .02, .74)); [bx(k, T, (s * .405, .1, -.04), (.02, .09, .7)) for s in (1, -1)]
        [bx(k, T, (s * .418, .14, .12), (.012, .05, .12)) for s in (1, -1)]; [bx(k, 0xe8e6e0, (s * .425, .155, .12), (.006, .02, .07)) for s in (1, -1)]; [bx(k, KOP, (s * .36, .16, .3), (.06, .03, .06)) for s in (1, -1)]
        k.cyl(PGR2, (0, .28, -.24), .14, .1, 10); k.cyl(tint(PGR, .9), (0, .38, -.24), .13, .02, 10); [k.box(KOP, (math.sin(a) * .14, .31, -.24 + math.cos(a) * .14), (.04, .03, .01), (0, a, 0), b=0) for a in [i / 6 * TAU for i in range(6)]]
        k.box(PGR, (.18, .29, .1), (.16, .02, .2), b=0); k.box(FG3, (0, .02, -.47), (.6, .16, .14), b=.02); k.rod(WM, (-.3, .28, -.3), (-.3, 1.05, -.36), .006, 3); two(k, [(-.3, 1.05, -.36), (-.15, 1.0, -.38), (-.3, .95, -.36)], [(0, 1, 2)], T, 't')
    with k.part('ram', (0, .76, .3)):                                                                                                                                              # Blende und Kanone
        k.box(PGR2, (0, -.12, .02), (.36, .24, .12), b=.02); k.cyl(PGR, (0, 0, .08), .07, .1, 8, 1, (PI / 2, 0, 0)); k.rod(PGR2, (0, 0, .12), (0, 0, 1.08), .036, 8, .82); k.box(PGR2, (0, -.045, 1.1), (.11, .09, .09), b=.01)
        k.add([(-.035, -.025, 1.146), (.035, -.025, 1.146), (.035, .025, 1.146), (-.035, .025, 1.146)], [(0, 1, 2, 3)], 0x141414, jit=0); k.rod(WM, (.1, -.02, .08), (.1, -.02, .3), .012, 4)
# ====================================================================== MG-Bunker (Volksbau)
def uniq_20(k):
    """Ringstand aus Beton: achteckiger, geböschter Bau mit Scharten ringsum (das MG schießt nach jeder Seite), schwere Deckenplatte mit Tarnnetz und Sehrohr,
    Erdwall, Eingang mit Treppe hinter Sandsäcken, Stacheldraht und Panzersperren; Spielerfarbe an Stahltür, Wimpel und Scharten-Blenden"""
    grund(k, 4.45, 4.45, GRD2); k.ao = 1.0; k.aos = .55
    lat(k, [(2.0, .0), (1.85, .2), (1.66, .36)], [ERD, ERD2], 16, (0, 0, 0), k.R(), cap=False, jit=.12)                                                                         # Erdwall
    lat(k, [(1.66, .0), (1.6, .5), (1.52, .9), (1.6, .92), (1.62, 1.12), (1.45, 1.2), (.0, 1.22)], [BET2, BET, BET3, BET, tint(BET, 1.06), tint(BET, 1.06)], 8, (0, 0, 0), PI / 8, jit=.04)
    for i in range(8):
        a = i / 8 * TAU; s, c = math.sin(a), math.cos(a)
        with k.at((s * 1.57, .52, c * 1.57), a, 1, -.1):
            bx(k, 0x141313, (0, 0, .0), (.42, .13, .06)); bx(k, BET3, (0, .13, .0), (.56, .05, .09)); bx(k, BET3, (0, -.05, .0), (.56, .05, .09))
            if i in (0, 1, 7): bx(k, T, (0, .19, .02), (.3, .04, .03)); k.rod(WM, (0, .07, -.1), (0, .07, .22), .016, 6); k.cyl(WM, (0, .07, .2), .022, .05, 6, 1, (PI / 2, 0, 0))
    for i in range(14): a = k.R(0, TAU); r = k.R(.9, 1.4); k.box(BET3, (math.sin(a) * r, 1.21, math.cos(a) * r), (k.R(.06, .14), .015, k.R(.06, .14)), (0, k.R(0, 3), 0), b=0)               # Abplatzungen
    with k.at((0, 1.22, .1)):                                                                                                                                                       # Netz, Sehrohr, Lüfter
        for i in range(9): a = i * 2.39; r = .3 + .12 * i; two(k, [(math.sin(a) * r - .2, .02, math.cos(a) * r - .15), (math.sin(a) * r + .18, .03, math.cos(a) * r - .2), (math.sin(a) * r + .2, .02, math.cos(a) * r + .15), (math.sin(a) * r - .16, .04, math.cos(a) * r + .2)], [(0, 1, 2, 3)], k.pick([TARN[1], TARN[3], 0x6a7a44]))
    k.cyl(WM, (.3, 1.22, .3), .04, .28, 6); k.box(WM, (.3, 1.48, .33), (.06, .05, .08), b=0); k.cyl(BET3, (-.45, 1.22, -.4), .1, .14, 8); k.cyl(KOP, (-.45, 1.36, -.4), .12, .03, 8)
    with k.at((0, 0, -1.6)):                                                                                                                                                        # Eingang hinten
        bx(k, BET3, (0, 0, -.1), (.9, .22, .9)); [bx(k, BET2, (e * .42, 0, -.25), (.12, .62, .7)) for e in (1, -1)]; bx(k, KOP, (0, .0, .08), (.46, .6, .06)); bx(k, T, (0, .1, .1), (.36, .44, .03)); k.ball(BLE, (.13, .32, .12), .02, 0)
        [bx(k, BET, (0, .02 + i * .07, -.32 - i * .11), (.6, .07, .12)) for i in range(3)]
    for a0 in (PI * .78, PI * 1.22): sandsack(k, (math.sin(a0) * 1.86, 0, math.cos(a0) * 1.86), .9, 3, a0 + PI / 2, bogen=-.06)
    stacheldraht(k, (-1.95, 1.4), (-.6, 2.0)); stacheldraht(k, (.6, 2.0), (1.95, 1.4)); [igel(k, (x, 0, z), .85, k.R()) for x, z in ((-1.9, .4), (1.9, .2), (1.55, -1.55))]
    flagge(k, (1.35, 1.22, -.9), 1.0); [kisten(k, (x, 0, z), 3, r) for x, z, r in ((-1.75, -1.5, .6),)]; mann(k, (-.55, 0, -2.0), PI); k.mark('spots', (0, 0, 2.05), PI)
# ====================================================================== Kommandantur (Haupthalle, 4 × 4)
def hall_0_20(k):                                                       # Feldlager: Stabszelt mit Kartentisch, Feldküche, Kübelwagen, Funkmast, Sandsackstellung, Fahnenmast, Kisten und Kanister
    grund(k, 5.85, 5.85); zelt(k, (-.2, 0, -1.2), 2.2, 1.6, 1.05, 0, FG2, T); tisch(k, (-.2, 0, -.05), .2); [zelt(k, (x, 0, z), .9, .8, .55, r, mix(FG2, TARN[0], .5), None) for x, z, r in ((-2.1, .6, PI / 2), (1.9, -1.9, 0))]
    feldkueche(k, (1.9, 0, .7), -.4); wagen(k, (-1.8, 0, 1.9), .4, FG3, T); funkmast(k, (2.3, 0, -.6), 2.4); sandsack(k, (.9, 0, 2.2), 1.2, 3, 0, bogen=-.15); sandsack(k, (-.3, 0, 2.35), .8, 2, .2)
    flagge(k, (0, 0, 1.4), 1.8); kisten(k, (1.3, 0, -1.4), 5, .3); [kanister(k, (x, 0, -.1), .2) for x in (1.5, 1.62, 1.74)]; fass(k, (2.1, 0, -.2)); fass(k, (2.3, 0, -.05)); [mann(k, (x, 0, z), r) for x, z, r in ((.5, .3, 2.6), (-.8, .4, .4))]
    stacheldraht(k, (-2.6, -2.5), (-.4, -2.6)); k.mark('spots', (0, 0, 2.2), PI)
def hall_1_20(k):                                                       # Ortskommandantur: lange Holzbaracke mit Vordach, Funkmast, Schlagbaum, Schilderhaus, Wegweiser, Kübelwagen, Sandsäcke
    grund(k, 5.85, 5.85); baracke(k, (0, 0, -1.3), 3.8, 1.7, .85, 0, HW, PAP, 6, 0., BET2, .55, None, True)
    k.box(T, (0, .92, -.3), (1.2, .04, .45), (.12, 0, 0), b=0, m='t'); [k.rod(HW2, (x, 0, -.1), (x, .92, -.1), .02, 4) for x in (-.55, .55)]
    funkmast(k, (1.6, .95, -1.6), 1.6); stack(k, (-1.2, 1.2, -1.5), .07, .45, BET3, 1, BLE, True, 6, False); flagge(k, (-1.6, 0, .8), 1.8); flagge(k, (1.6, 0, .8), 1.8)
    wagen(k, (1.8, 0, 1.6), -.3, FG3, T); schlagbaum(k, (-.3, 0, 2.5), 1.3); wachhaus(k, (-1.4, 0, 2.4), PI / 2 - .2); sandsack(k, (2.1, 0, -.2), 1.0, 3, PI / 2, bogen=.1)
    with k.at((-.6, 0, 1.0)): k.rod(HW2, (0, 0, 0), (0, 1.1, 0), .025, 5); [(k.box(T if i % 2 == 0 else 0xe8e4d8, (0, .95 - i * .15, .0), (.4, .1, .02), (0, r, 0), b=0, m='t' if i % 2 == 0 else 'v')) for i, r in enumerate((.4, -.5, 1.2))]
    kisten(k, (-2.2, 0, -.1), 4, .5); [mann(k, (x, 0, z), r) for x, z, r in ((-.9, 2.3, PI), (.3, .5, .3))]; k.mark('spots', (0, 0, 2.2), PI)
def hall_2_20(k):                                                       # Kommandantur: zweigeschossiger Putzbau mit Mittelrisalit, Freitreppe, Balkon mit Fahnen, Funkmast auf dem Dach, Lkw, Kübelwagen, Wache, Schlagbaum
    grund(k, 5.9, 5.9, GRD2); block(k, (0, 0, -1.4), 4.6, 2.0, 1.9, 0, PTZ, 2, 8, BET2, True, False, PAP2, HW2)
    with k.at((0, 0, -.42)):
        k.box(PTZ2, (0, 0, 0), (1.3, 2.25, .3), b=.02); k.box(tint(PTZ2, .9), (0, 2.25, 0), (1.38, .08, .38), b=0); tuer(k, (0, .14, .16), .5, .78, 0, T, HW2, None); [k.box(PTZ2, (e * .3, .14, .16), (.06, .78, .04), b=0) for e in (1, -1)]
        [bx(k, BET, (0, i * .07, .2 + (3 - i) * .12), (1.2, .07, (4 - i) * .12 + .02)) for i in range(4)]
        bx(k, BET2, (0, 1.12, .3), (1.1, .06, .34)); [k.rod(0x3a3a38, (x, 1.18, .46), (x, 1.42, .46), .01, 3) for x in (-.5, -.25, 0, .25, .5)]; k.rod(0x3a3a38, (-.52, 1.42, .46), (.52, 1.42, .46), .012, 3); fenster(k, (0, 1.18, .16), .34, .52, 0, RAHM)
        [_banner(k, (x, 2.12, .17)) for x in (-.42, .42)]
    funkmast(k, (1.5, 1.98, -1.8), 1.8); [stack(k, (x, 1.98, -2.2), .07, .35, BET3, 1, BLE, True, 6, False) for x in (-1.6, .4)]
    lkw(k, (2.2, 0, .9), PI + .1); wagen(k, (-1.9, 0, .9), .35, FG3, T); schlagbaum(k, (-.2, 0, 2.6), 1.4); [wachhaus(k, (x, 0, 2.5), PI / 2 * e) for x, e in ((-1.5, 1), (1.3, -1))]
    sandsack(k, (2.3, 0, -.4), .9, 3, PI / 2); flagge(k, (-2.5, 0, 2.3), 2.0); flagge(k, (2.5, 0, 2.3), 2.0); [mann(k, (x, 0, z), r) for x, z, r in ((-.75, .55, 0), (.75, .55, 0), (-1.1, 2.4, PI))]; k.mark('spots', (0, 0, 2.6), PI)
def _banner(k, p, w=.28, l=.8):
    """Hängende Fahnenbahn an der Fassade: Spielerfarbe mit dunklem Rand"""
    x, y, z = p; k.rod(BLE, (x - w / 2 - .04, y, z + .02), (x + w / 2 + .04, y, z + .02), .012, 4); k.box(FG3, (x, y - l, z), (w + .03, l, .012), b=0); k.box(T, (x, y - l + .03, z + .008), (w - .03, l - .06, .012), b=0, m='t')
# ====================================================================== Wohnbaracken (2 × 2, je Stufe drei Fassungen)
def fhome_20_0(k):                                                      # a: zwei Mannschaftszelte, Feuerstelle, Kochgeschirr, Gewehrpyramide
    grund(k, 2.85, 2.85); zelt(k, (-.35, 0, -.55), 1.1, .95, .6, .1, FG2, T); zelt(k, (.6, 0, .55), 1.0, .9, .55, PI / 2 + .2, mix(FG2, TARN[0], .5), T)
    [k.box(0x5a5650, (math.sin(a) * .16 - .6, 0, math.cos(a) * .16 + .6), (.08, .06, .08), (0, a, 0), b=.01) for a in [i / 6 * TAU for i in range(6)]]; k.ball(0xffa040, (-.6, .06, .6), .06, 0, m='g'); k.mark('smoke', (-.6, .2, .6))
    with k.at((.8, 0, -.7)): [k.rod(SCH, (math.sin(a) * .12, 0, math.cos(a) * .12), (0, .5, 0), .012, 4) for a in (0, 2.1, 4.2)]
    kanister(k, (-1.1, 0, -.1), .3); kisten(k, (1.0, 0, 1.05), 2, .8)
def fhome_20_0_b(k):                                                    # b: Unterstand: Erdbunker mit Balkendecke, Sandsäcken und Ofenrohr, Tür in Spielerfarbe
    grund(k, 2.85, 2.85, GRD2); stumpf(k, ERD, (0, 0, -.2), 2.2, 1.8, 1.7, 1.4, .45); [k.rod(0x5a4632, (-.9, .47, -.2 + z), (.9, .47, -.2 + z), .05, 5) for z in (-.5, -.25, 0, .25, .5)]
    with k.at((0, 0, .7)): [bx(k, 0x5a4632, (e * .3, 0, 0), (.08, .48, .08)) for e in (1, -1)]; bx(k, 0x5a4632, (0, .46, 0), (.72, .07, .1)); tuer(k, (0, 0, .0), .42, .44, 0, T, HW2, None); [bx(k, BET, (0, -.1 + i * .05, .2 + i * .1), (.5, .05, .12)) for i in range(2)]
    sandsack(k, (-.75, 0, .95), .6, 2, .4); sandsack(k, (.75, 0, .95), .6, 2, -.4); stack(k, (.55, .5, -.4), .035, .32, KOP, 1, BLE, True, 6, False); kisten(k, (-1.0, 0, -1.1), 2, .2)
def fhome_20_0_c(k):                                                    # c: kleine Holzhütte mit Teerpappe, Brennholz, Wäscheleine mit Feldhemden
    grund(k, 2.85, 2.85); baracke(k, (-.1, 0, -.4), 1.5, 1.1, .62, 0, HW, PAP, 2, 0., BET2, .36)
    with k.at((.2, 0, .7)): [k.rod(HW2, (e * .6, 0, 0), (e * .6, .55, 0), .015, 4) for e in (1, -1)]; k.rod(0xd8d0bc, (-.6, .53, 0), (.6, .53, 0), .004, 3); [k.box(c, (x, .34, 0), (.14, .18, .01), b=0, m=mt(c)) for x, c in ((-.35, FG2), (-.1, T), (.2, DRL))]
    with k.at((-.95, 0, .6)): [k.box(0x8a6a44, (0, .06 + j * .1, -.2 + i * .1), (.4, .09, .09), b=0) for j in range(3) for i in range(4 - j)]
    fass(k, (1.0, 0, -.7))
def fhome_20_1(k):                                                      # a: Mannschaftsbaracke mit Fensterläden, Betonsockel, Vordach in Spielerfarbe, Brennholz
    grund(k, 2.9, 2.9); baracke(k, (0, 0, -.35), 2.3, 1.2, .72, 0, HW, PAP, 4, .2, BET2, .38, HW2, True); k.box(T, (.2, .78, .32), (.56, .03, .3), (.15, 0, 0), b=0, m='t'); [k.rod(HW2, (x, 0, .42), (x, .78, .42), .015, 4) for x in (-.05, .45)]
    stack(k, (-.8, .95, -.45), .05, .35, BET3, 1, BLE, True, 6, False); kanister(k, (1.05, 0, .55), .2); fass(k, (1.2, 0, .9))
    with k.at((-.95, 0, .75)): [k.box(0x8a6a44, (0, .06 + j * .1, -.2 + i * .1), (.4, .09, .09), b=0) for j in range(2) for i in range(3 - j)]
def fhome_20_1_b(k):                                                    # b: Wellblechbaracke (Halbtonne) mit Stirnwand aus Holz, Ofenrohr, Fahrrad
    grund(k, 2.9, 2.9)
    with k.at((0, 0, -.2)):
        n = 9; R = .7; L = 2.0
        for i in range(n): a0, a1 = PI * i / n, PI * (i + 1) / n; c = tint(0x7a7e74, .94 + .1 * (i % 2)); slab(k, c, [(-R * math.cos(a0), R * math.sin(a0), L / 2), (-R * math.cos(a1), R * math.sin(a1), L / 2), (-R * math.cos(a1), R * math.sin(a1), -L / 2), (-R * math.cos(a0), R * math.sin(a0), -L / 2)], .02)
        for e in (1, -1): k.add([(math.cos(PI * i / 10) * R * .98, math.sin(PI * i / 10) * R * .98, e * L / 2 * .99) for i in range(11)], [tuple(range(11)) if e > 0 else tuple(reversed(range(11)))], HW, jit=.04)
        tuer(k, (0, 0, L / 2), .32, .52, 0, T, HW2, BET2); [fenster(k, (e * .4, .2, L / 2), .16, .18) for e in (1, -1)]; stack(k, (.35, .55, -.5), .035, .4, KOP, 1, BLE, True, 6, False)
    with k.at((-1.0, 0, 1.0), .5): [k.cyl(KOP, (0, .12, z), .12, .015, 10, 1, (0, 0, PI / 2)) for z in (-.2, .2)]; k.rod(FG3, (0, .14, -.2), (0, .24, .05), .01, 3); k.rod(FG3, (0, .24, .05), (0, .14, .2), .01, 3); k.rod(FG3, (0, .24, -.12), (0, .26, .08), .01, 3)
    kisten(k, (1.0, 0, 1.0), 3, -.3)
def fhome_20_1_c(k):                                                    # c: Doppelbaracke mit Waschplatz, Wäscheleine, Sandsäcken
    grund(k, 2.9, 2.9); baracke(k, (0, 0, -.55), 2.3, 1.0, .7, 0, HW2, PAP2, 4, -.6, BET2, .3)
    with k.at((.5, 0, .55)): k.box(BET2, (0, 0, 0), (.7, .28, .3), b=.01); k.box(0x6a8a9a, (0, .28, 0), (.6, .005, .2), b=0); k.rod(BLE, (0, .28, -.12), (0, .5, -.12), .012, 4); k.rod(BLE, (0, .5, -.12), (0, .5, .0), .01, 3)
    with k.at((-.5, 0, .9)): [k.rod(HW2, (e * .55, 0, 0), (e * .55, .55, 0), .015, 4) for e in (1, -1)]; k.rod(0xd8d0bc, (-.55, .53, 0), (.55, .53, 0), .004, 3); [k.box(c, (x, .36, 0), (.13, .16, .01), b=0, m=mt(c)) for x, c in ((-.3, T), (0, FG2), (.28, DRL))]
    sandsack(k, (1.15, 0, .3), .7, 2, PI / 2)
def fhome_20_2(k):                                                      # a: Mannschaftshaus aus Putz mit Flachdach, Gesims, Tür in Spielerfarbe, Fahrradständer, Hecke
    grund(k, 2.9, 2.9, GRD2); block(k, (0, 0, -.35), 2.3, 1.4, 1.45, 0, PTZ, 2, 4, BET2, True, True, PAP2, HW2); stack(k, (.8, 1.51, -.7), .06, .3, BET3, 1, BLE, True, 6, False)
    [k.blob(0x4f6a3a, (x, 0, .75), (.22, .22, .16), 0, .1) for x in (-.9, -.5, .6, 1.0)]; k.box(T, (0, .76, .36 + .02), (.6, .03, .26), (.12, 0, 0), b=0, m='t')
def fhome_20_2_b(k):                                                    # b: Doppelhaus mit Walmdach aus Ziegeln, Kamine, Gartenzaun, Wäschepfahl
    grund(k, 2.9, 2.9); k.box(BET2, (0, 0, -.35), (2.36, .12, 1.36), b=0); k.box(PTZ2, (0, .12, -.35), (2.3, 1.05, 1.3), b=.02)
    for e in (1, -1): fenster(k, (e * .85, .3, .31), .2, .28, 0, RAHM, HW2); fenster(k, (e * .85, .78, .31), .2, .26, 0, RAHM, HW2); fenster(k, (e * .4, .78, .31), .2, .26, 0, RAHM, HW2); tuer(k, (e * .4, .12, .31), .3, .58, 0, T, HW2, BET2)
    with k.at((0, 1.17, -.35)): stumpf(k, ZIEG, (0, 0, 0), 2.5, 1.5, 1.2, .2, .55); k.box(tint(ZIEG, .8), (0, .55, 0), (1.2, .04, .22), b=0)
    [stack(k, (x, 1.4, -.35), .07, .5, PTZ2, 1, BET3, True, 6, False) for x in (-.6, .6)]; [k.box(HW2, (-1.3 + i * .2, 0, .75), (.03, .3, .03), b=0) for i in range(14)]; k.box(HW2, (0, .22, .75), (2.7, .03, .02), b=0)
def fhome_20_2_c(k):                                                    # c: Barackenblock mit Kamin, Fahrradständer, Spind- und Kistenreihe, Fahne am Giebel
    grund(k, 2.9, 2.9); baracke(k, (0, 0, -.4), 2.4, 1.3, .95, 0, PTZ2, PAP, 4, -.5, BET2, .42, HW2, True); stack(k, (.7, 1.25, -.4), .07, .5, BET3, 1, BLE, True, 6, False)
    with k.at((.6, 0, .65)): k.box(BLE, (0, 0, 0), (.8, .04, .2), b=0); [k.cyl(KOP, (x, .14, 0), .12, .012, 10, 1, (0, 0, PI / 2)) for x in (-.25, .05, .3)]
    kisten(k, (-1.05, 0, .9), 3, .2); flagge(k, (1.2, 0, .9), 1.3)
# ====================================================================== Kaserne (3 × 3)
def n20_barracks_0(k):                                                  # Ausbildungslager: lange Baracke, Exerzierplatz, Gewehrständer, Hindernisbahn, Schießscheiben, Sandsäcke, Fahne
    grund(k, 4.45, 4.45); baracke(k, (0, 0, -1.35), 3.6, 1.2, .78, 0, HW, PAP, 6, -.9, BET2, .38, None, True)
    k.box(0x9a947c, (0, .0, .55), (3.2, .045, 1.5), b=0); [k.box(0xe8e4d8, (x, .046, .55), (.03, .004, 1.4), b=0) for x in (-1.2, 1.2)]
    with k.at((-1.5, 0, -.25)): k.box(HW2, (0, .25, 0), (.8, .04, .12), b=0); [k.rod(HW2, (x, 0, 0), (x, .25, 0), .015, 4) for x in (-.35, .35)]; [k.rod(SCH, (x, .05, .02), (x - .02, .55, -.03), .012, 4) for x in [-.3 + i * .12 for i in range(6)]]
    with k.at((1.4, 0, .4)): k.box(HW, (0, 0, 0), (.9, .5, .08), b=0); [k.rod(BLE, (x, 0, .5), (x, .6, .5), .012, 4) for x in (-.4, .4)]; k.rod(BLE, (-.4, .6, .5), (.4, .6, .5), .012, 4)
    [scheibe(k, (x, 0, 1.8)) for x in (-1.0, -.2, .6)]; sandsack(k, (-.2, 0, 1.45), 2.4, 2); flagge(k, (1.85, 0, -.5), 1.6); [mann(k, (x, 0, .7), PI) for x in (-.6, -.3, 0, .3)]; mann(k, (.2, 0, 1.15), 0)
    k.mark('spots', (0, 0, 1.3), PI)
def n20_barracks_1(k):                                                  # Kaserne: zweigeschossiger Ziegelbau mit Flachdach, Torbau, Exerzierplatz, Fahnenmasten, Schilderhäuschen, Lkw
    grund(k, 4.45, 4.45, GRD2); block(k, (0, 0, -1.3), 4.0, 1.3, 1.75, 0, 0x9a5a48, 2, 7, BET2, True, True, PAP2)
    [k.box(tint(0x9a5a48, .85), (-2.0 + i * .5, .14, -.64), (.02, 1.6, .02), b=0) for i in range(9)]; k.box(PTZ, (0, 1.4, -.64), (1.0, .25, .03), b=0); k.box(T, (0, 1.45, -.62), (.8, .15, .02), b=0, m='t')
    k.box(0x9a947c, (0, .0, .65), (3.4, .045, 1.6), b=0); [k.box(0xe8e4d8, (x, .046, .65), (.025, .004, 1.5), b=0) for x in (-1.5, -.5, .5, 1.5)]
    [flagge(k, (x, 0, 1.75), 1.8) for x in (-1.0, 1.0)]; [wachhaus(k, (x, 0, 1.9), PI / 2 * (1 if x < 0 else -1)) for x in (-1.9, 1.9)]; lkw(k, (1.45, 0, .3), -.15); [mann(k, (x, 0, z), PI) for x in (-.8, -.4, 0, .4) for z in (.5, .85)]
    k.mark('spots', (0, 0, 1.75), PI)
_G = dict(globals())
ALL |= {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_20|fhome_20_\d(_[bc])?|uniq_20|n20_\w+)$', n)}
