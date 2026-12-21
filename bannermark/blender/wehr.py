# Volk 20 Wehrmacht (Test-Volk, nur mit „Cheats erlauben“, siehe js/data.js FACTIONS[20]): Feldgrau, Stahlhelm, Karabiner, Stielhandgranaten, Panzer, MG-Bunker aus Beton,
# Kommandantur, Wohnbaracken und alle Bauten des Volkes (Kaserne, Schießstand, Stall, Nachschub, Lazarett, Panzerwerkstatt, Türme, Festung, Lager, Hafen, Mauer, Tor),
# Sonderbauten (Feldwache, Soldatenheim, Weide, Windmotor, Leuchtfeuer, Munitionsanstalt, Geschützturm), Drahtsperre mit Tor und Spieße;
# nur die übrigen Fallen färbt js/late.js in Beton, Feldgrau und Teerpappe um.
# Bewusst ohne NS-Zeichen (kein Hakenkreuz, keine SS-Runen, kein Hoheitsadler) und ohne Rotes Kreuz: die Spielerfarbe tragen Helmband, Armbinden, Schulterklappen,
# Fahnen, Planen, Türen und Fliegertücher; das Balkenkreuz nur am Panzer.
# Maße wie überall: y hoch, Vorderseite +z, Zelle 1,5, Mensch .62. T = Spielerfarbe (Material t).
import math, re
from tracht import *
import spaet as SP
from nations import bx, crt, disc, nag, trough, lg, stp, brt, sck, steg, see, boxen
from common import mast, stack, hayb, rail
import late as LT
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
ZBR, WBL = 0x9a5a48, 0x7a7e74                                              # Klinker, Wellblech
HOLZ_, RINDE = 0x8a6a44, 0x5a4632                                          # Schnittholz, Rinde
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
# ====================================================================== Bauteile der übrigen Bauten
def halbtonne(k, p, R, L, ry=0, c=WBL, stirn=HW, n=9):
    """Wellblechbaracke (Halbtonne) entlang z, Stirnwände aus Holz bei ±L/2"""
    with k.at(p, ry):
        for i in range(n): a0, a1 = PI * i / n, PI * (i + 1) / n; slab(k, tint(c, .94 + .1 * (i % 2)), [(-R * math.cos(a0), R * math.sin(a0), L / 2), (-R * math.cos(a1), R * math.sin(a1), L / 2), (-R * math.cos(a1), R * math.sin(a1), -L / 2), (-R * math.cos(a0), R * math.sin(a0), -L / 2)], .02)
        for e in (1, -1): k.add([(math.cos(PI * i / 10) * R * .98, math.sin(PI * i / 10) * R * .98, e * L / 2 * .99) for i in range(11)], [tuple(range(11)) if e > 0 else tuple(reversed(range(11)))], stirn, jit=.04)
def betonwand(k, a, b, h=.85, t=.3, c=BET2, draht=True):
    """Betonmauer von a nach b (x, z) mit Schalungsfugen, Abdeckung und Stacheldraht auf Y-Stützen"""
    L = math.dist(a, b)
    with k.at((a[0], 0, a[1]), math.atan2(b[0] - a[0], b[1] - a[1])):
        k.box(c, (0, 0, L / 2), (t, h, L), b=0); k.box(tint(c, 1.08), (0, h, L / 2), (t + .08, .05, L + .04), b=0)
        n = max(1, round(L / .5)); [k.box(tint(c, .88), (e * (t / 2 + .003), 0, L * i / n), (.006, h, .02), b=0) for i in range(1, n) for e in (1, -1)]; [k.box(tint(c, .92), (e * (t / 2 + .003), h * .5, L / 2), (.006, .015, L), b=0) for e in (1, -1)]
        if draht:
            for z in [L * (i + .5) / max(1, round(L / .6)) for i in range(max(1, round(L / .6)))]: [k.rod(0x4a4a46, (0, h + .05, z), (e * .12, h + .3, z), .01, 3) for e in (1, -1)]
            [k.rod(0x5c5c58, (x, h + y, 0), (x, h + y - .01, L), .004, 3) for x, y in ((-.12, .3), (.12, .3), (-.06, .17), (.06, .17))]
def kuppel(k, p, r=.3, c=PGR, n=5, ph=0.):
    """Gepanzerte Kuppel mit n Scharten ringsum"""
    with k.at(p):
        lat(k, [(r * 1.08, 0), (r, r * .12), (r * .96, r * .4), (r * .78, r * .7), (r * .42, r * .9), (0, r * .96)], [tint(c, .9), c, c, tint(c, 1.05), tint(c, 1.1)], 12, cap=False)
        for i in range(n): a = ph + i / n * TAU; k.box(0x141313, (math.sin(a) * r * .92, r * .3, math.cos(a) * r * .92), (r * .32, r * .14, r * .22), (0, a, 0), b=0)
def hoecker(k, p, n, sp=.36, ry=0, reihen=2):
    """Höckerlinie: versetzte Reihen von Betonhöckern entlang x, hintere Reihen höher"""
    with k.at(p, ry): [stumpf(k, mix(BET, BET2, k.R()), (-(n - 1) * sp / 2 + i * sp + (sp / 2 if j % 2 else 0), 0, -j * sp * .9), .26, .26, .07, .07, .28 + .07 * j, k.R(-.12, .12)) for j in range(reihen) for i in range(n - (j % 2))]
def flak(k, p, ry=0, c=PGR):
    """Leichte Flak auf Kreuzlafette mit Schutzschild, Rohr schräg nach oben (+z)"""
    with k.at(p, ry):
        [k.box(c, (0, 0, 0), (.62, .045, .08), (0, a, 0), b=0) for a in (PI / 4, -PI / 4)]; [k.cyl(KOP, (math.sin(a) * .3, 0, math.cos(a) * .3), .035, .03, 6) for a in (PI / 4, 3 * PI / 4, 5 * PI / 4, 7 * PI / 4)]
        k.cyl(PGR2, (0, .045, 0), .1, .1, 8); k.box(c, (0, .14, -.02), (.2, .14, .2), b=.01); k.box(c, (0, .16, .15), (.36, .2, .02), (-.2, 0, 0), b=0)
        k.rod(WM, (0, .26, -.04), (0, .58, .4), .02, 6); k.rod(WM, (0, .53, .33), (0, .62, .45), .03, 6); k.box(KOP, (.11, .24, -.06), (.05, .16, .06), b=0); k.box(KOP, (-.12, .2, -.1), (.08, .03, .08), b=0)
def scheinwerfer(k, p, ry=0):
    """Scheinwerfer auf Dreibein, schräg nach oben (+z)"""
    with k.at(p, ry):
        [k.rod(WM, (math.sin(a) * .16, 0, math.cos(a) * .16), (0, .28, 0), .01, 4) for a in (0, 2.1, 4.2)]; k.box(KOP, (0, .26, 0), (.1, .06, .1), b=0)
        k.cyl(PGR, (0, .3, -.08), .12, .18, 10, 1, (1.07, 0, 0)); k.cyl(0xd8dcc8, (0, .3 + .18 * .48, -.08 + .18 * .88), .1, .012, 10, 1, (1.07, 0, 0))
def sehrohr(k, p, h=.3): x, y, z = p; k.cyl(WM, (x, y, z), .035, h, 6); k.box(WM, (x, y + h, z + .02), (.06, .05, .08), b=0); k.box(GLAS, (x, y + h + .01, z + .061), (.04, .03, .004), b=0)
def scherenfernrohr(k, p, ry=0):
    """Scherenfernrohr auf Dreibein"""
    with k.at(p, ry): [k.rod(WM, (math.sin(a) * .1, 0, math.cos(a) * .1), (0, .3, 0), .008, 3) for a in (0, 2.1, 4.2)]; k.box(KOP, (0, .3, 0), (.04, .05, .04), b=0); [k.rod(FG3, (0, .33, 0), (e * .09, .44, .02), .012, 4) for e in (1, -1)]
def krad(k, p, ry=0, c=FG3):
    """Krad mit Beiwagen rechts: Rahmen mit Motor, Tank, Sattel, Lenker und Scheinwerfer, Beiwagen mit Ersatzrad (Front +z)"""
    with k.at(p, ry):
        [k.cyl(GUMMI, (.025, .085, z), .085, .05, 8, 1, (0, 0, PI / 2)) for z in (.28, -.26)]; [k.cyl(BLE, (.03, .085, z), .03, .06, 6, 1, (0, 0, PI / 2)) for z in (.28, -.26)]
        k.box(KOP, (0, .1, -.02), (.08, .1, .2), b=.01); k.box(c, (0, .2, .08), (.09, .07, .2), b=.015); k.box(KOP, (0, .24, -.12), (.09, .03, .14), b=0); k.box(c, (0, .17, -.28), (.06, .02, .16), b=0)
        k.rod(WM, (0, .1, .28), (0, .3, .22), .01, 4); k.rod(WM, (-.11, .32, .2), (.11, .32, .2), .009, 4); k.cyl(0xf0e6b0, (0, .26, .25), .03, .025, 6, 1, (PI / 2, 0, 0), m='g'); k.rod(KOP, (.04, .1, -.1), (.05, .07, -.34), .012, 4)
        k.box(c, (.27, .07, -.02), (.2, .16, .5), b=.05); k.box(KOP, (.27, .2, -.1), (.13, .03, .18), b=0); k.cyl(GUMMI, (.39, .085, -.05), .08, .04, 8, 1, (0, 0, PI / 2)); k.rod(WM, (.03, .09, .05), (.18, .09, .05), .008, 3); k.cyl(GUMMI, (.27, .15, -.3), .08, .035, 8, 1, (PI / 2, 0, 0))
def sanka(k, p, ry=0, c=FG3):
    """Krankenwagen: Motorhaube, Fahrerhaus und Kofferaufbau; weißes Feld mit Band in Spielerfarbe statt eines Roten Kreuzes (Front +z)"""
    with k.at(p, ry):
        k.box(KOP, (0, .1, 0), (.34, .06, 1.3), b=0); k.box(c, (0, .14, .5), (.46, .2, .3), b=.03); k.box(c, (0, .14, .2), (.54, .44, .3), b=.03); k.box(GLAS, (0, .4, .352), (.46, .14, .02), (-.15, 0, 0), b=0)
        k.box(c, (0, .14, -.32), (.58, .58, .76), b=.03); k.box(tint(c, .85), (0, .72, -.32), (.6, .03, .78), b=0)
        for s in (1, -1): k.box(0xe8e4d8, (s * .292, .4, -.32), (.006, .2, .34), b=0); k.box(T, (s * .296, .47, -.32), (.006, .05, .34), b=0, m='t')
        k.box(0xe8e4d8, (0, .4, -.703), (.3, .2, .006), b=0); k.box(T, (0, .47, -.707), (.3, .05, .006), b=0, m='t'); k.box(0x1e1c1a, (0, .16, -.706), (.004, .5, .004), b=0)
        [k.cyl(GUMMI, (x, .12, z), .12, .08, 8, 1, (0, 0, PI / 2)) for x in (-.24, .32) for z in (.48, -.45)]; [k.cyl(0xf0e6b0, (x, .26, .655), .03, .02, 6, 1, (PI / 2, 0, 0), m='g') for x in (-.15, .15)]
def trage(k, p, ry=0):
    """Krankentrage mit Decke"""
    with k.at(p, ry): [k.rod(HOLZ_, (e * .12, .08, -.42), (e * .12, .08, .42), .012, 4) for e in (1, -1)]; k.box(DRL, (0, .07, 0), (.22, .02, .66), b=0); k.box(FG2, (0, .09, -.08), (.24, .04, .4), b=.01); [k.box(KOP, (e * .12, 0, z), (.02, .08, .02), b=0) for e in (1, -1) for z in (-.3, .3)]
def sankiste(k, p, ry=0): k.box(0xdcd8c8, p, (.28, .16, .18), (0, ry, 0), b=.01); k.box(T, (p[0], p[1] + .06, p[2]), (.285, .04, .185), (0, ry, 0), b=0, m='t')
def gleis(k, a, b, y=0.):
    """Feldbahngleis von a nach b (x, z): Schwellen und zwei Schienen (Spur ±.09)"""
    L = math.dist(a, b); n = max(2, round(L / .15))
    with k.at((a[0], y, a[1]), math.atan2(b[0] - a[0], b[1] - a[1])): [k.box(0x4a3a2c, (0, 0, L * (i + .5) / n), (.3, .03, .06), b=0) for i in range(n)]; [k.box(0x5d5852, (e * .09, .03, L / 2), (.022, .025, L), b=0) for e in (1, -1)]
def lore(k, p, ry=0, voll=None):
    """Kipplore der Feldbahn; voll = Farbe der Ladung"""
    with k.at(p, ry):
        [k.cyl(WM, (x, .055, z), .05, .025, 8, 1, (0, 0, PI / 2)) for x in (.1, -.075) for z in (.1, -.1)]; k.box(KOP, (0, .06, 0), (.2, .04, .32), b=0); k.box(KOP, (0, .1, 0), (.06, .04, .1), b=0)
        stumpf(k, ROST, (0, .13, 0), .22, .3, .32, .4, .17); voll is not None and k.blob(voll, (0, .29, 0), (.13, .07, .17), 1, .25)
def bockkran(k, p, w, h, ry=0, c=0x5f645a, last=None):
    """Bockkran: zwei A-Böcke mit Querträger entlang x, Laufkatze, Seil und Haken (auf Höhe last)"""
    with k.at(p, ry):
        for e in (1, -1): [k.beam(c, (e * w / 2, 0, f * .3), (e * w / 2, h, 0), .07, .07, 0) for f in (1, -1)]; k.beam(c, (e * w / 2, .14, -.3), (e * w / 2, .14, .3), .05, .05, 0); [k.box(KOP, (e * w / 2, 0, f * .3), (.12, .04, .12), b=0) for f in (1, -1)]
        k.box(c, (0, h, 0), (w + .16, .12, .12), b=.01); k.box(T, (0, h + .02, .062), (w * .4, .07, .008), b=0, m='t'); y = last or h * .5
        k.box(KOP, (.25, h - .12, 0), (.18, .12, .18), b=.01); k.rod(0x2a2a28, (.25, h - .12, 0), (.25, y + .06, 0), .006, 3); k.box(KOP, (.25, y, 0), (.06, .07, .06), b=0); k.rod(BLE, (.25, y, 0), (.25, y - .06, .03), .008, 3)
def mg_lafette(k, p, ry=0):
    """Maschinengewehr auf Dreibein-Lafette mit Patronenkasten"""
    with k.at(p, ry):
        [k.rod(WM, (0, .16, 0), (math.sin(a) * .2, 0, math.cos(a) * .2), .01, 4) for a in (PI * .75, -PI * .75, 0)]
        k.box(WM, (0, .16, -.02), (.05, .05, .1), b=0); k.rod(WM, (0, .2, -.1), (0, .2, .3), .016, 6); k.cyl(KOP, (0, .2, .16), .022, .12, 6, 1, (PI / 2, 0, 0)); k.box(SCH, (0, .16, -.2), (.04, .07, .12), b=0); k.box(FG3, (.07, .13, -.02), (.06, .08, .12), b=0)
def feldschmiede(k, p, ry=0):
    """Fahrbare Feldschmiede: Kasten auf zwei Rädern mit Esse, Rauchrohr, Blasebalg und Glut"""
    with k.at(p, ry):
        k.box(FG3, (0, .14, 0), (.42, .22, .5), b=.02); k.box(0x3a3632, (0, .36, .05), (.36, .04, .3), b=0); k.ball(0xffa040, (0, .38, .05), .07, 0, m='g'); k.mark('fire', (0, .42, .05))
        k.cone(KOP, (0, .42, -.12), .12, .14, 6); k.cyl(KOP, (0, .5, -.16), .035, .35, 6); k.mark('smoke', (0, .9, -.16)); k.box(LED, (0, .14, -.32), (.3, .12, .16), b=.03)
        [k.cyl(GUMMI, (x, .15, 0), .15, .05, 10, 1, (0, 0, PI / 2)) for x in (-.21, .26)]; k.rod(FG3, (0, .14, .25), (0, .04, .6), .015, 4)
def leitungsmast(k, p, h=1.3):
    """Fernsprechmast mit Querträger und Isolatoren"""
    x, y, z = p; k.rod(RINDE, (x, y, z), (x, y + h, z), .03, 5, .8); k.box(RINDE, (x, y + h - .12, z), (.36, .04, .04), b=0); [k.ball(0xe8e4d8, (x + dx, y + h - .06, z), .022, 0) for dx in (-.15, -.05, .05, .15)]
def trommel(k, p, ry=0):
    """Kabeltrommel"""
    with k.at(p, ry): [k.cyl(HOLZ_, (x, .16, 0), .16, .02, 10, 1, (0, 0, PI / 2)) for x in (.11, -.09)]; k.cyl(0x2a2a28, (.09, .16, 0), .1, .18, 10, 1, (0, 0, PI / 2))
def sturmboot(k, p, ry=0, c=FG3):
    """Sturmboot mit Außenbordmotor (Bug +z), p = Wasserlinie"""
    with k.at(p, ry):
        stumpf(k, c, (0, -.06, -.07), .3, .74, .48, .78, .18); two(k, [(-.24, .12, .32), (.24, .12, .32), (0, .14, .62), (-.15, -.06, .31), (.15, -.06, .31), (0, 0, .6)], [(0, 2, 1), (0, 3, 5, 2), (1, 2, 5, 4), (3, 4, 5)], c)
        k.box(KOP, (0, .1, -.1), (.42, .02, .5), b=0); [k.box(HOLZ_, (0, .1, z), (.44, .03, .08), b=0) for z in (-.3, .05)]; k.box(KOP, (0, .06, -.5), (.09, .16, .1), b=.02); k.rod(KOP, (0, .06, -.52), (0, -.14, -.54), .015, 4); k.box(T, (0, .12, .3), (.4, .03, .02), b=0, m='t')
def seemine(k, p, r=.14):
    """Ankertaumine mit Hörnern auf dem Ankerwagen"""
    x, y, z = p; k.box(KOP, (x, y, z), (r * 1.6, r * .7, r * 1.6), b=.01); c = (x, y + r * 1.7, z); k.ball(0x2e3230, c, r, 1)
    [k.rod(KOP, (c[0] + dx * r * .9, c[1] + dy * r * .9, c[2] + dz * r * .9), (c[0] + dx * r * 1.25, c[1] + dy * r * 1.25, c[2] + dz * r * 1.25), .016, 4) for dx, dy, dz in ((0, 1, 0), (.7, .7, 0), (-.7, .7, 0), (0, .7, .7), (0, .7, -.7))]
def hindernis(k, p, ry=0):
    """Sprunghindernis: zwei Ständer, Stange in Spielerfarbe und Weiß"""
    with k.at(p, ry): [k.box(0xeae6dc, (e * .42, 0, 0), (.05, .46, .05), b=0) for e in (1, -1)]; [k.box(T if i % 2 == 0 else 0xeae6dc, (-.36 + i * .18, .32, 0), (.18, .04, .04), b=0, m='t' if i % 2 == 0 else 'v') for i in range(5)]
def bank(k, p, ry=0):
    """Gartenbank mit Lehne"""
    with k.at(p, ry): k.box(HW2, (0, .14, 0), (.5, .03, .14), b=0); k.box(HW2, (0, .2, -.07), (.5, .12, .02), b=0); [k.box(KOP, (e * .2, 0, 0), (.03, .14, .12), b=0) for e in (1, -1)]
def baum(k, p, s=1.):
    """Laubbaum: Stamm und drei Laubballen"""
    with k.at(p, k.R(0, 6), s): k.rod(RINDE, (0, 0, 0), (0, .55, 0), .05, 5, .7); [k.blob(mix(0x4f6a3a, 0x6b8a48, k.R()), (math.sin(a) * .14, .6 + i * .12, math.cos(a) * .14), (.26, .22, .26), 1, .12) for i, a in enumerate((0, 2.1, 4.2))]
def mischer(k, p, ry=0):
    """Betonmischer: Trommel auf Fahrgestell mit zwei Rädern, Motor und Aufgabekasten"""
    with k.at(p, ry):
        k.box(FG3, (0, .12, 0), (.36, .05, .6), b=0); [k.cyl(GUMMI, (x, .12, -.05), .12, .05, 8, 1, (0, 0, PI / 2)) for x in (-.18, .23)]; k.rod(FG3, (0, .14, .3), (0, .04, .55), .015, 4)
        k.box(KOP, (0, .17, -.22), (.26, .16, .16), b=.02); lat(k, [(.08, 0), (.17, .1), (.18, .2), (.12, .32), (.08, .34)], [0xb8b2a0, 0xa8a290, 0xb8b2a0, 0x3a3632], 10, (0, .32, .1), rx=.6); k.box(KOP, (0, .17, .26), (.2, .2, .08), b=0)
def stamm_lore(k, p, ry=0): lore(k, p, ry); [lg(k, (p[0] + .04 * (i - 1), p[1] + .24 + (.05 if i == 1 else 0), p[2]), .5, .045, ry + PI / 2, RINDE) for i in range(3)]
# ====================================================================== Schießplatz, Reiterhof, Markt, Lazarett (3 × 3)
def n20_range_0(k):                                                     # Schießstand: Kugelfang aus Erde, Scheiben, Anzeigerdeckung, Schützenstand mit Wellblechdach und Sandsäcken, Gewehrständer, Munition, Warnflagge
    grund(k, 4.45, 4.45); stumpf(k, ERD, (0, 0, -1.85), 4.3, .75, 4.0, .3, .75, jit=.08); stumpf(k, ERD2, (0, .75, -1.85), 4.0, .3, 3.7, .2, .1)
    [scheibe(k, (x, 0, -1.25)) for x in (-1.35, -.45, .45, 1.35)]; k.box(BET2, (0, 0, -.9), (3.7, .26, .14), b=.01); k.box(BET3, (0, .26, -.9), (3.75, .04, .2), b=0)
    k.box(0x9a947c, (0, 0, .25), (3.9, .045, 1.9), b=0); [k.box(0xe8e4d8, (x, .045, .25), (.025, .004, 1.8), b=0) for x in (-.9, 0, .9)]
    with k.at((0, 0, 1.45)):
        [k.rod(HW2, (x, 0, z), (x, .93 - (z + .42) * .117, z), .03, 5) for x in (-1.75, -.6, .6, 1.75) for z in (-.3, .4)]
        slab(k, WBL, [(-1.95, .93, -.42), (1.95, .93, -.42), (1.95, .82, .52), (-1.95, .82, .52)], .025); [k.box(tint(WBL, .86), (-1.85 + i * .185, .9, .05), (.02, .02, .95), (.117, 0, 0), b=0) for i in range(21)]
        sandsack(k, (0, 0, -.55), 3.6, 2); [mann(k, (x, 0, -.15), PI) for x in (-1.2, -.4, .4, 1.2)]; tisch(k, (.0, 0, .3)); kisten(k, (1.45, 0, .25), 4, .3)
        with k.at((-1.45, 0, .25)): k.box(HW2, (0, .25, 0), (.6, .04, .12), b=0); [k.rod(HW2, (x, 0, 0), (x, .25, 0), .015, 4) for x in (-.25, .25)]; [k.rod(SCH, (x, .05, .02), (x - .02, .55, -.03), .012, 4) for x in [-.22 + i * .11 for i in range(5)]]
    flagge(k, (2.0, 0, -.55), 1.6); k.mark('spots', (0, 0, 2.1), PI)
def n20_range_1(k):                                                     # Schießanlage: Kugelfang mit Betonmauer, Scheiben, Anzeigerdeckung, Hochblende auf Betonpfeilern, Schützenstände aus Beton mit Pultdach, Aufsichtsturm aus Klinker
    grund(k, 4.45, 4.45, GRD2); stumpf(k, ERD, (0, 0, -1.7), 4.3, .8, 4.1, .4, .6, jit=.08); k.box(BET2, (0, 0, -2.05), (4.2, 1.15, .2), b=.01); k.box(BET, (0, 1.15, -2.05), (4.28, .06, .28), b=0)
    [k.box(tint(BET2, .88), (-2.1 + i * .6, 0, -1.946), (.02, 1.15, .006), b=0) for i in range(1, 7)]; [scheibe(k, (x, 0, -1.2)) for x in (-1.4, -.47, .47, 1.4)]; k.box(BET2, (0, 0, -.9), (3.6, .28, .16), b=.01); k.box(BET3, (0, .28, -.9), (3.65, .04, .22), b=0)
    k.box(0x9a947c, (0, 0, .05), (3.7, .04, 1.7), b=0); [k.box(0xe8e4d8, (x, .04, .05), (.025, .004, 1.6), b=0) for x in (-.93, 0, .93)]
    [k.box(BET3, (e * 1.95, 0, .3), (.18, 1.3, .18), b=.01) for e in (1, -1)]; k.box(BET, (0, 1.0, .3), (4.1, .3, .12), b=.01); k.box(tint(BET, .86), (0, 1.0, .361), (4.0, .02, .004), b=0)
    with k.at((-.35, 0, 1.45)):
        [k.box(BET2, (x, 0, 0), (.1, .6, .8), b=.01) for x in (-1.5, -.75, 0, .75, 1.5)]; k.box(BET2, (0, 0, -.42), (3.1, .3, .1), b=.01)
        slab(k, PAP2, [(-1.6, .82, .02), (1.6, .82, .02), (1.6, .72, .5), (-1.6, .72, .5)], .04); [mann(k, (x, 0, -.15), PI) for x in (-1.125, -.375, .375, 1.125)]
        with k.at((-1.1, 0, .3)): k.box(HW2, (0, .25, 0), (.5, .04, .12), b=0); [k.rod(HW2, (x, 0, 0), (x, .25, 0), .015, 4) for x in (-.2, .2)]; [k.rod(SCH, (x, .05, .02), (x - .02, .55, -.03), .012, 4) for x in [-.18 + i * .09 for i in range(5)]]
        kisten(k, (.4, 0, .32), 3, .2)
    with k.at((1.65, 0, 1.55)):
        k.box(BET2, (0, 0, 0), (.86, .14, .86), b=0); k.box(ZBR, (0, .14, 0), (.8, 1.26, .8), b=.01); [k.box(tint(ZBR, .86), (0, .14 + y, 0), (.82, .04, .82), b=0) for y in (.4, .8)]; tuer(k, (0, .14, .41), .3, .56, 0, T, HW2, BET2)
        k.box(PTZ, (0, 1.4, 0), (.92, .44, .92), b=.01)
        for a in (0, PI / 2, PI, -PI / 2):
            with k.at((0, 0, 0), a): fenster(k, (0, 1.52, .47), .5, .2)
        k.box(BET, (0, 1.84, 0), (1.04, .06, 1.04), b=0); flagge(k, (-.3, 1.9, .25), .9); k.rod(0x5a5c58, (.3, 1.9, -.3), (.3, 2.55, -.3), .012, 4); k.rod(0x5a5c58, (.18, 2.45, -.3), (.42, 2.45, -.3), .008, 3)
    k.mark('spots', (0, 0, 2.15), PI)
def n20_stable_0(k):                                                    # Feldstall: Bretterstall mit Boxen und Pferdeköpfen, Lüftungsreiter, Koppel mit Stangenzaun, Dienstpferde mit Decken, Tränke, Heu, Krad mit Beiwagen
    grund(k, 4.45, 4.45)
    with k.at((0, 0, -1.55)):
        k.box(BET2, (0, 0, 0), (3.86, .1, 1.06), b=0); k.box(HW, (0, .1, 0), (3.8, .72, 1.0), b=0); dach(k, (0, .82, 0), 3.8, 1.0, .32, PAP, .14, .045, 0, HW)
        boxen(k, (0, .1, .5), 5, 3.5, .56, (0x6b4a32, None, 0x3a2a22, 0x8a5a34, None), HW2, HW, 0x1e1c1a); k.box(HW2, (0, 1.06, 0), (.46, .18, .24), b=0); k.box(PAP, (0, 1.24, 0), (.58, .04, .36), b=0)
    for a, b in (((-2.0, -.9), (-2.0, 2.0)), ((2.0, -.9), (2.0, 2.0)), ((-2.0, 2.0), (-.55, 2.0)), ((.55, 2.0), (2.0, 2.0))): rail(k, a, b, HW2)
    [nag(k, (x, 0, z), r, c) for x, z, r, c in ((-1.1, .2, .5, 0x6b4a32), (.25, .7, -.4, 0x3a2a22), (1.15, -.1, 2.4, 0x8a5a34))]; trough(k, (-1.55, 0, 1.2), PI / 2, .8, HW2)
    hayb(k, (1.5, 0, -.6)); hayb(k, (1.12, 0, -.62), .3); hayb(k, (1.32, .24, -.6), .1); krad(k, (1.4, 0, 1.35), -.5); mann(k, (-.35, 0, 1.0), .6); flagge(k, (2.0, 0, -.75), 1.5); k.mark('spots', (0, 0, 2.15), PI)
def n20_stable_1(k):                                                    # Reitschule: Klinkerstall mit Boxen, Band in Spielerfarbe und Lüftungsreiter, Reitplatz mit Sprunghindernissen, Pferde, Kübelwagen und Krad, Fahnen
    grund(k, 4.45, 4.45, GRD2)
    with k.at((0, 0, -1.5)):
        k.box(BET2, (0, 0, 0), (4.06, .14, 1.16), b=0); k.box(ZBR, (0, .14, 0), (4.0, .86, 1.1), b=.01); dach(k, (0, 1.0, 0), 4.0, 1.1, .42, PAP2, .14, .05, 0, ZBR)
        boxen(k, (0, .14, .55), 6, 3.7, .6, (0x6b4a32, 0x3a2a22, None, 0xd8c3a0, 0x8a5a34, None), HW2, HW, 0x1e1c1a); k.box(T, (0, .84, .556), (1.0, .1, .01), b=0, m='t')
        with k.at((0, 1.4, 0)): k.box(HW2, (0, 0, 0), (.9, .2, .3), b=0); [k.box(0x2a2a28, (x, .05, .151), (.1, .1, .004), b=0) for x in (-.3, 0, .3)]; dach(k, (0, .2, 0), .9, .3, .1, PAP2, .06, .03)
    k.box(0xa89a78, (-.5, 0, .75), (2.7, .035, 2.3), b=0)
    for a, b in (((-1.85, -.4), (-1.85, 1.9)), ((.85, -.4), (.85, 1.9)), ((-1.85, 1.9), (-.9, 1.9)), ((-.1, 1.9), (.85, 1.9))): rail(k, a, b, 0xd8d2c0)
    hindernis(k, (-1.05, 0, .55), .25); hindernis(k, (.2, 0, 1.3), -.3); [nag(k, (x, 0, z), r, c) for x, z, r, c in ((-.3, .2, -.6, 0xd8c3a0), (-1.3, 1.35, .9, 0x3a2a22))]
    wagen(k, (1.6, 0, .45), .05, FG3, T); krad(k, (1.55, 0, 1.7), .3); mann(k, (-.55, 0, .75), 2.2); [flagge(k, (e * 1.98, 0, -.75), 1.7) for e in (1, -1)]; k.mark('spots', (0, 0, 2.15), PI)
def n20_market_0(k):                                                    # Nachschubplatz: Marketenderzelt mit Ausgabetheke, Lkw mit Plane, Kisten auf Paletten, Fässer, Mehl- und Feldpostsäcke, Wegweiser, Soldaten in der Schlange
    grund(k, 4.45, 4.45); zelt(k, (-.9, 0, -1.1), 1.5, 2.1, .95, -PI / 2, FG2, T)
    k.box(HW, (-.9, 0, -.15), (1.4, .32, .22), b=.01); k.box(HW2, (-.9, .32, -.15), (1.5, .03, .3), b=0); [k.box(c, (x, .35, -.15), (.1, .08, .08), b=.01) for x, c in ((-1.4, 0xd8d0bc), (-1.15, DRL), (-.6, HOLZ_))]; kanister(k, (-.35, .35, -.12), .3)
    lkw(k, (1.25, 0, -1.0), 0, FG3, T); [k.box(HW2, (x, 0, z), (.5, .06, .4), b=0) for x, z in ((.3, .55), (1.45, .65))]; kisten(k, (.3, .06, .55), 5, .2); kisten(k, (1.45, .06, .65), 3, -.3)
    [fass(k, (x, 0, z)) for x, z in ((-1.75, .55), (-1.55, .7), (-1.7, .85))]; [sck(k, (x, 0, z), 1.0, c) for x, z, c in ((-1.95, -.2, DRL), (-1.85, .05, DRL), (-2.0, .15, 0x8e8a7c), (-1.75, -.1, 0x8e8a7c))]
    with k.at((.8, 0, 1.5)): k.rod(HW2, (0, 0, 0), (0, 1.0, 0), .025, 5); [(k.box(T if i % 2 == 0 else 0xe8e4d8, (0, .85 - i * .15, .0), (.4, .1, .02), (0, r, 0), b=0, m='t' if i % 2 == 0 else 'v')) for i, r in enumerate((.4, -.5, 1.2))]
    [mann(k, (x, 0, z), PI) for x, z in ((-1.1, .3), (-.75, .55), (-.45, .82))]; mann(k, (-.9, 0, -.45), 0); flagge(k, (2.0, 0, 1.2), 1.6); k.mark('spots', (0, 0, 2.05), PI)
def n20_market_1(k):                                                    # Heeresverpflegungsamt: Klinkerlager mit Laderampe und Rolltoren in Spielerfarbe, zwei Lkw an der Rampe, Kontor, Dezimalwaage, Paletten, Fässer, Säcke
    grund(k, 4.45, 4.45, GRD2)
    with k.at((0, 0, -1.5)):
        k.box(BET2, (0, 0, 0), (4.06, .14, 1.16), b=0); k.box(ZBR, (0, .14, 0), (4.0, 1.06, 1.1), b=.01); dach(k, (0, 1.2, 0), 4.0, 1.1, .28, PAP2, .14, .05, 0, ZBR); [k.box(tint(ZBR, .86), (x, .14, .555), (.12, 1.06, .02), b=0) for x in (-1.94, -.65, .65, 1.94)]
        for x in (-1.3, 0, 1.3): k.box(0x1e1c1a, (x, .44, .556), (.7, .66, .01), b=0); k.box(T, (x, .76, .562), (.66, .34, .01), b=0, m='t'); [k.box(KOP, (x, .78 + j * .08, .568), (.66, .008, .004), b=0) for j in range(4)]
        k.box(BET2, (0, 0, .75), (3.9, .44, .4), b=.01); k.box(KOP, (0, .3, .952), (3.9, .1, .02), b=0); [k.box(BET, (2.0, 0, .62 + i * .1), (.2, .44 - i * .11, .12), b=0) for i in range(4)]
    lkw(k, (-.85, 0, .4), 0, FG3, T); lkw(k, (.65, 0, .5), 0, FG2, T); baracke(k, (1.8, 0, 1.2), .7, .6, .55, 0, HW, PAP, 2, 0., BET2, .2)
    with k.at((1.35, 0, 1.85)): k.box(KOP, (0, 0, 0), (.3, .05, .25), b=0); k.rod(KOP, (.1, .05, -.08), (.1, .45, -.08), .015, 4); k.box(BLE, (.1, .45, -.08), (.2, .03, .03), b=0); k.box(SAND, (-.03, .05, 0), (.14, .12, .1), b=.01)
    [k.box(HW2, (x, 0, z), (.5, .06, .4), b=0) for x, z in ((-1.7, 1.45),)]; [sck(k, (x, .06, z), 1.0, DRL) for x, z in ((-1.85, 1.35), (-1.6, 1.4), (-1.75, 1.6))]; [fass(k, (x, 0, z)) for x, z in ((-1.95, .55), (-1.75, .65), (-1.9, .8))]
    mann(k, (.0, 0, 1.25), 2.8); mann(k, (-.35, 0, 1.6), PI); flagge(k, (-2.05, 0, -.1), 1.7); k.mark('spots', (0, 0, 2.15), PI)
def n20_temple_0(k):                                                    # Hauptverbandplatz: zwei Sanitätszelte mit Eingang in Spielerfarbe, Krankenwagen, Tragen, Sanitätskisten, Feldküche mit heißem Wasser, Verbandszeug auf der Leine
    grund(k, 4.45, 4.45); zelt(k, (-1.0, 0, -1.2), 1.4, 2.0, 1.0, -PI / 2, FG2, T); zelt(k, (1.15, 0, -1.35), 1.2, 1.6, .85, -PI / 2, mix(FG2, TARN[0], .4), T)
    sanka(k, (1.5, 0, .7), -.25); trage(k, (-1.45, 0, .1), .1); trage(k, (-.65, 0, .2), -.1); [sankiste(k, (x, y, z), r) for x, y, z, r in ((.2, 0, -.35, .2), (.45, 0, -.3, -.1), (.32, .16, -.33, .05))]
    feldkueche(k, (-.15, 0, 1.25), .5)
    with k.at((-1.25, 0, 1.3)): [k.rod(HW2, (e * .55, 0, 0), (e * .55, .55, 0), .015, 4) for e in (1, -1)]; k.rod(0xd8d0bc, (-.55, .53, 0), (.55, .53, 0), .004, 3); [k.box(0xf0ece0, (x, .38, 0), (.08, .15, .01), b=0) for x in (-.35, -.2, -.05, .1, .25)]
    [mann(k, (x, 0, z), r) for x, z, r in ((-1.05, .4, .4), (-.25, .55, -.3), (.6, .9, 2.5))]; flagge(k, (-2.0, 0, .6), 1.7); k.mark('spots', (0, 0, 2.05), PI)
def n20_temple_1(k):                                                    # Lazarett: zweigeschossiger Putzbau mit Eingangsvorbau, Vordach und Band in Spielerfarbe, Krankenwagen, Bänke, Hecken, Bäume, zwei Fahnenmasten
    grund(k, 4.45, 4.45, GRD2); block(k, (0, 0, -1.35), 4.1, 1.35, 1.75, 0, PTZ, 2, 8, BET2, True, False, PAP2, HW2)
    with k.at((0, 0, -.62)): k.box(PTZ2, (0, 0, 0), (1.1, 1.0, .3), b=.01); tuer(k, (0, .14, .16), .5, .62, 0, T, HW2, None); k.box(T, (0, .84, .155), (.9, .1, .01), b=0, m='t'); [bx(k, BET, (0, i * .07, .22 + (2 - i) * .1), (1.0, .07, (3 - i) * .1 + .02)) for i in range(3)]
    slab(k, BET, [(-.8, 1.0, -.45), (.8, 1.0, -.45), (.8, .96, .35), (-.8, .96, .35)], .05); [k.rod(BLE, (e * .74, 0, .3), (e * .74, .97, .3), .02, 5) for e in (1, -1)]
    sanka(k, (1.45, 0, .75), -.3); [bank(k, (x, 0, z), r) for x, z, r in ((-1.5, .3, 0), (-1.75, 1.1, PI / 2))]; [k.blob(0x4f6a3a, (x, 0, 1.95), (.24, .22, .16), 0, .1) for x in (-1.9, -1.5, -1.1, 1.1, 1.5, 1.9)]
    baum(k, (-1.0, 0, 1.0)); baum(k, (1.95, 0, -.3), .9); [flagge(k, (e * .75, 0, 1.75), 1.8) for e in (1, -1)]; [mann(k, (x, 0, z), r) for x, z, r in ((-.4, .8, .2), (.45, .55, -.6))]
    k.mark('spots', (0, 0, 2.15), PI)
# ====================================================================== Belagerungswerk: Panzerwerkstatt
def n20_siege_0(k):                                                     # Panzerwerkstatt: Klinkerhalle mit Sheddach, Rolltoren in Spielerfarbe und Schlot, Bockkran über einer Panzerwanne, Turm am Haken, Kettenglieder, Laufrollen, Motor, Fässer
    grund(k, 4.45, 4.45, GRD2)
    with k.at((0, 0, -1.3)):
        k.box(BET2, (0, 0, 0), (4.06, .14, 1.76), b=0); k.box(ZBR, (0, .14, 0), (4.0, .96, 1.7), b=.01); [k.box(tint(ZBR, .86), (x, .14, .855), (.12, .96, .02), b=0) for x in (-1.94, -.65, .65, 1.94)]; k.box(BET, (0, 1.1, 0), (4.06, .06, 1.76), b=0)
        LT.saegedach(k, (0, 1.16, 0), 4.0, 1.7, .5, 4, 0x5f6a76); LT.schlot(k, (1.55, 0, -.55), 3.0, .15, ZBR)
        for x in (-1.3, 0, 1.3): k.box(0x1e1c1a, (x, .14, .856), (.9, .78, .01), b=0); k.box(T, (x, .56, .862), (.86, .36, .01), b=0, m='t'); [k.box(KOP, (x, .58 + j * .08, .868), (.86, .008, .004), b=0) for j in range(4)]
    bockkran(k, (-.5, 0, .9), 2.2, 1.35, 0, last=.95)
    with k.at((-.5, 0, .9), PI / 2):
        k.box(PGR, (0, .14, 0), (.78, .3, 1.7), b=.02); [k.box(KET, (s * .5, 0, 0), (.24, .3, 1.8), b=.03) for s in (1, -1)]; [k.cyl(PGR2, (s * .64, .14, z), .12, .03, 8, 1, (0, 0, PI / 2)) for s in (1, -1) for z in (-.6, -.3, 0, .3, .6)]
        k.box(PGR, (0, .44, -.1), (1.0, .18, 1.3), b=.02); k.cyl(0x1a1a1a, (0, .62, .05), .3, .01, 12)
    stumpf(k, PGR, (-.25, .68, .9), .7, .72, .62, .64, .22); k.rod(PGR2, (-.25, .8, 1.25), (-.25, .8, 1.75), .03, 6)
    [k.box(KET, (1.45, i * .035, .35), (.26, .035, .7), (0, .12 * i, 0), b=0) for i in range(4)]; [k.cyl(PGR2, (1.0, i * .05, 1.75), .12, .045, 10) for i in range(3)]
    k.box(HW2, (1.55, 0, 1.3), (.6, .06, .5), b=0); k.box(0x4a4f57, (1.55, .06, 1.3), (.42, .26, .36), b=.03); [k.cyl(KOP, (1.45 + .1 * i, .32, 1.3), .04, .06, 6) for i in range(3)]; [fass(k, (x, 0, z)) for x, z in ((1.95, .5), (1.95, .75), (1.8, .62))]
    [mann(k, (x, 0, z), r) for x, z, r in ((-.95, 1.55, 2.8), (.5, 1.3, -1.2))]; flagge(k, (-2.0, 0, .45), 1.6); k.mark('spots', (0, 0, 2.15), PI)
# ====================================================================== Türme, Waffenmeisterei, Nachrichtenzentrale (2 × 2)
def n20_tower_0(k):                                                     # Beobachtungsstand: Hochstand aus Rundholz mit Kreuzstreben, Bretterbrüstung, Tarnnetzdach, Leiter, Scherenfernrohr, Posten, Sandsäcke
    grund(k, 2.85, 2.85); H = 1.9
    for sx in (1, -1):
        for sz in (1, -1): k.beam(0x6a5440, (sx * .55, 0, sz * .55), (sx * .42, H, sz * .42), .07, .07, 0)
    for q in range(4):
        with k.at((0, 0, 0), q * PI / 2): [k.beam(0x7a6450, (e * .53, .15, .54), (-e * .45, H * .48, .48), .035, .035, 0) for e in (1, -1)]; [k.beam(0x7a6450, (e * .46, H * .52, .48), (-e * .43, H - .1, .43), .035, .035, 0) for e in (1, -1)]
    k.box(HW2, (0, H, 0), (1.06, .06, 1.06), b=0); [k.box(HW, (0, H + .06, e * .51), (1.06, .3, .04), b=0) for e in (1, -1)]; [k.box(HW, (e * .51, H + .06, 0), (.04, .3, .98), b=0) for e in (1, -1)]
    tarnnetz(k, (0, H + .06, 0), 1.0, 1.0, .7); [k.rod(0x7a6450, (x, 0, .85), (x, H + .05, .55), .015, 4) for x in (.12, .34)]; [k.rod(0x7a6450, (.12, y, .85 - .3 * y / (H + .05)), (.34, y, .85 - .3 * y / (H + .05)), .01, 3) for y in [.2 + i * .22 for i in range(8)]]
    scherenfernrohr(k, (-.2, H + .06, .25)); mann(k, (.15, H + .06, -.05), 0); sandsack(k, (-.45, 0, 1.05), .8, 2, .15); kisten(k, (.95, 0, -.85), 2, .3); flagge(k, (-.45, H + .06, -.45), 1.0); k.mark('spots', (0, 0, 1.15), PI)
def n20_tower_1(k):                                                     # Bunkerturm: geböschter Betonturm mit Schartenreihen, Stahltür in Spielerfarbe, Brüstung mit Scharten, Scheinwerfer, Sehrohr, Flagge, Sandsäcke und Stacheldraht
    grund(k, 2.85, 2.85, GRD2); H = 2.7; k.ao = 1.0; k.aos = .55
    stumpf(k, BET, (0, 0, -.05), 1.55, 1.55, 1.3, 1.3, H, jit=.04); k.box(BET2, (0, H, -.05), (1.5, .1, 1.5), b=.01)
    for i in range(4):
        with k.at((0, 0, -.05), i * PI / 2):
            k.box(BET, (0, H + .1, .68), (1.5, .34, .14), b=.01); [k.box(0x141313, (x, H + .24, .752), (.16, .08, .01), b=0) for x in (-.4, .4)]
            for y in ((1.25, 2.05) if i == 0 else (.8, 1.65)): s = .775 - .125 * y / H; k.box(0x141313, (0, y, s), (.24, .1, .02), b=0); k.box(BET3, (0, y + .1, s + .005), (.36, .05, .05), b=0)
            [k.box(BET3, (k.R(-.5, .5), k.R(.3, 2.4), .775 - .125 * 1.2 / H - .03), (k.R(.06, .14), k.R(.05, .1), .03), b=0) for _ in range(2)]
    tuer(k, (0, 0, .726), .38, .72, 0, T, BET3, BET2); scheinwerfer(k, (.35, H + .1, .3), .3); sehrohr(k, (-.35, H + .1, -.4), .3); flagge(k, (.45, H + .1, -.5), 1.0)
    sandsack(k, (-.75, 0, 1.0), .6, 2, .4); sandsack(k, (.75, 0, 1.0), .6, 2, -.4); stacheldraht(k, (-1.3, -.4), (-1.3, .9)); stacheldraht(k, (1.3, -1.2), (1.3, .2)); igel(k, (1.05, 0, -1.05), .8, .4); k.mark('spots', (0, 0, 1.2), PI)
def n20_arms_0(k):                                                      # Waffenmeisterei: Werkstattbaracke, Vordach über der Werkbank mit Schraubstock, Gewehrständer, MG auf Dreibein, fahrbare Feldschmiede mit Glut, Schleifbock, Munitionskisten
    grund(k, 2.85, 2.85); baracke(k, (-.15, 0, -.75), 2.2, .95, .62, 0, HW, PAP, 3, .55, BET2, .3)
    with k.at((-.15, 0, -.1)):
        [k.rod(HW2, (x, 0, .45), (x, .73, .45), .025, 4) for x in (-1.0, .2)]; slab(k, PAP2, [(-1.1, .8, -.2), (.3, .8, -.2), (.3, .72, .5), (-1.1, .72, .5)], .03)
        k.box(HW2, (-.4, 0, .05), (1.1, .3, .3), b=.01); k.box(HOLZ_, (-.4, .3, .05), (1.15, .04, .34), b=0); k.box(WM, (-.8, .34, .12), (.07, .06, .1), b=0); [k.rod(SCH, (x, .36, -.02), (x + .02, .36, .22), .012, 4) for x in (-.45, -.25)]; k.box(KOP, (-.05, .34, .0), (.12, .05, .08), b=0)
    with k.at((-1.05, 0, .65)): k.box(HW2, (0, .25, 0), (.5, .04, .12), b=0); [k.rod(HW2, (x, 0, 0), (x, .25, 0), .015, 4) for x in (-.2, .2)]; [k.rod(SCH, (x, .05, .02), (x - .02, .55, -.03), .012, 4) for x in [-.18 + i * .09 for i in range(5)]]
    feldschmiede(k, (.9, 0, .45), -.3); mg_lafette(k, (-.25, 0, .85), .3); kisten(k, (.35, 0, 1.05), 3, .2)
    with k.at((.55, 0, -.05)): k.box(HW2, (0, 0, 0), (.08, .3, .2), b=0); k.cyl(0x8e8a80, (.06, .36, 0), .13, .05, 10, 1, (0, 0, PI / 2)); k.rod(BLE, (-.04, .36, 0), (.14, .36, 0), .012, 4)
    flagge(k, (1.25, 0, -.6), 1.3); k.mark('spots', (0, 0, 1.2), PI)
def n20_know_0(k):                                                      # Nachrichtenzentrale: Putzbau mit Flachdach und Band in Spielerfarbe, Funkmast mit Antennendraht, Leitungsmast mit Isolatoren, Funkwagen, Kabeltrommeln, Kartentisch
    grund(k, 2.85, 2.85, GRD2); block(k, (-.2, 0, -.6), 1.9, 1.2, 1.05, 0, PTZ, 1, 3, BET2, True, True, PAP2, HW2); k.box(T, (-.2, .86, .005), (.8, .1, .01), b=0, m='t')
    funkmast(k, (.4, 1.11, -.9), 2.0); leitungsmast(k, (1.15, 0, 1.05), 1.4); k.rod(0x3a3a38, (.4, 2.95, -.9), (1.15, 1.36, 1.05), .004, 3); [k.rod(0x3a3a38, (x, 1.11 + .35, -.95), (x + .5, 1.11 + .35, -.95), .004, 3) for x in (-1.05,)]; [k.rod(0x5a5c58, (x, 1.11, -.95), (x, 1.46, -.95), .012, 4) for x in (-1.05, -.55)]
    wagen(k, (1.0, 0, .2), .2, FG3, T); k.rod(WM, (1.1, .45, -.1), (1.16, 1.4, -.16), .006, 3); trommel(k, (-1.0, 0, .55), .4); trommel(k, (-.75, 0, .85), -.2)
    tisch(k, (-.2, 0, .55), .1); mann(k, (-.45, 0, .75), 2.6); mann(k, (.25, 0, .8), -.4); k.mark('spots', (0, 0, 1.2), PI)
# ====================================================================== Festung (4 × 4)
def n20_castle_0(k):                                                    # Festung: Panzerwerk aus Beton mit Drehturm, MG-Kuppeln und Erdanschüttung, Ringmauer mit Eckbunkern und Stacheldraht, Torbunker mit Schlagbaum, Höckerlinie, Flak im Sandsackring, Lkw
    bod(k, 6.0, 6.0, GRD2, 24, 2, 3); W = 2.55
    for a, b in (((-W, -W), (W, -W)), ((-W, -W), (-W, W)), ((W, -W), (W, W)), ((-W, W), (-.95, W)), ((.95, W), (W, W))): betonwand(k, a, b, .85, .3)
    k.ao = 1.0; k.aos = .55
    for x, z in ((-W, -W), (W, -W), (-W, W), (W, W)):
        sx, sz = (1 if x > 0 else -1), (1 if z > 0 else -1); stumpf(k, BET, (x, 0, z), 1.0, 1.0, .86, .86, 1.2, jit=.04); k.box(BET2, (x, 1.2, z), (.96, .1, .96), b=.01); kuppel(k, (x, 1.3, z), .24, PGR, 4, PI / 4)
        k.box(0x141313, (x + sx * .47, .6, z), (.02, .1, .24), b=0); k.box(0x141313, (x, .6, z + sz * .47), (.24, .1, .02), b=0)
        sz > 0 and flagge(k, (x - sx * .3, 1.3, z - .3), 1.1)
    with k.at((0, 0, -.85)):
        stumpf(k, ERD, (0, 0, -.3), 3.7, 2.1, 3.1, 1.7, .55, jit=.08); stumpf(k, BET, (0, 0, 0), 2.9, 2.0, 2.7, 1.85, 1.5, jit=.04); k.box(BET2, (0, 1.5, 0), (3.0, .16, 2.1), b=.02)
        [k.box(0x141313, (x, 1.0, .952), (.3, .12, .02), b=0) for x in (-1.0, -.45, .45, 1.0)]; [k.box(BET3, (x, 1.12, .955), (.42, .05, .05), b=0) for x in (-1.0, -.45, .45, 1.0)]
        k.box(0x1e1c1a, (0, 0, .99), (.7, .92, .02), b=0); tuer(k, (0, 0, 1.0), .55, .85, 0, T, BET3, None); [k.box(BET3, (k.R(-1.2, 1.2), k.R(.2, 1.3), .96), (k.R(.06, .14), k.R(.05, .1), .03), b=0) for _ in range(5)]
        with k.at((0, 1.66, 0)):
            kuppel(k, (-.55, 0, -.15), .5, PGR, 0); k.box(PGR2, (-.55, .14, .3), (.24, .18, .14), b=.02); k.rod(WM, (-.55, .23, .35), (-.55, .26, 1.15), .045, 8); k.rod(WM, (-.55, .26, 1.05), (-.55, .265, 1.2), .06, 8)
            kuppel(k, (.85, 0, .45), .26, PGR, 4); kuppel(k, (.95, 0, -.55), .22, PGR, 3, .5); sehrohr(k, (.2, 0, -.7), .35); funkmast(k, (-1.25, 0, -.75), 1.6)
            for i in range(6): a = i * 2.39; r = .4 + .12 * i; two(k, [(math.sin(a) * r - .2, .02, math.cos(a) * r - .15), (math.sin(a) * r + .18, .03, math.cos(a) * r - .2), (math.sin(a) * r + .2, .02, math.cos(a) * r + .15), (math.sin(a) * r - .16, .04, math.cos(a) * r + .2)], [(0, 1, 2, 3)], k.pick([TARN[1], TARN[3], 0x6a7a44]))
    for e in (1, -1): stumpf(k, BET, (e * 1.35, 0, W), .75, .9, .65, .8, 1.15, jit=.04); k.box(BET2, (e * 1.35, 1.15, W), (.72, .08, .86), b=0); k.box(0x141313, (e * 1.35, .62, W + .44), (.24, .1, .02), b=0); kuppel(k, (e * 1.35, 1.23, W - .05), .2, PGR, 3)
    schlagbaum(k, (.05, 0, W + .3), 1.6); hoecker(k, (-1.85, 0, 2.85), 4, .34, 0, 1); hoecker(k, (1.85, 0, 2.85), 4, .34, 0, 1)
    flak(k, (-1.5, 0, 1.15), .4); [sandsack(k, (-1.5 + math.sin(a) * .55, 0, 1.15 + math.cos(a) * .55), .7, 2, a) for a in (0, 2.1, 4.2)]; lkw(k, (1.55, 0, 1.15), .1, FG3, T)
    kisten(k, (.6, 0, 1.65), 5, .2); [fass(k, (x, 0, z)) for x, z in ((.95, 2.05), (1.12, 2.15))]; [mann(k, (x, 0, z), r) for x, z, r in ((-.45, 1.6, PI), (.3, 2.2, .2), (-1.2, 2.88, 0))]; k.mark('spots', (0, 0, 2.75), PI)
# ====================================================================== Lager (3 × 2)
def n20_store_0(k):                                                     # Verpflegungslager: zwei Wellblechbaracken mit Holzstirnwand und Tür in Spielerfarbe, Mehlsäcke, Fässer, Kisten auf Paletten, Lkw
    grund(k, 4.4, 2.9)
    for x in (-1.45, .05):
        halbtonne(k, (x, 0, -.35), .62, 1.9)
        with k.at((x, 0, .6)): tuer(k, (0, 0, .0), .34, .5, 0, T, HW2, BET2); [fenster(k, (e * .36, .2, 0), .14, .16) for e in (1, -1)]
    [sck(k, (x, 0, z), 1.0, DRL) for x, z in ((-1.85, .95), (-1.6, 1.0), (-1.72, 1.18), (-1.0, 1.05))]; [fass(k, (x, 0, z)) for x, z in ((.55, .85), (.72, .95), (.6, 1.1))]
    k.box(HW2, (1.0, 0, 1.0), (.5, .06, .4), b=0); kisten(k, (1.0, .06, 1.0), 4, .1); lkw(k, (1.7, 0, -.15), 0, FG3, T); mann(k, (-.55, 0, 1.05), .4); flagge(k, (-2.05, 0, -1.2), 1.4); k.mark('spots', (0, 0, 1.0), PI)
def n20_wood_0(k):                                                      # Holzplatz: offener Sägeschuppen mit Pultdach und Gattersäge, Kreissäge mit Motor, Stammstapel, Bretterstapel, Hackklotz, Lore mit Stämmen auf dem Feldbahngleis
    grund(k, 4.4, 2.9)
    with k.at((-1.05, 0, -.6)):
        [k.rod(HW2, (x, 0, z), (x, .97 - (z + .62) * .137, z), .035, 5) for x in (-1.0, 0, 1.0) for z in (-.5, .5)]; slab(k, PAP, [(-1.15, .97, -.62), (1.15, .97, -.62), (1.15, .8, .62), (-1.15, .8, .62)], .04)
        [k.box(0x4a4f57, (x, 0, -.1), (.08, .85, .08), b=0) for x in (-.35, .35)]; [k.box(0x4a4f57, (0, y, -.1), (.8, .07, .1), b=0) for y in (.2, .78)]; [k.box(BLE, (x, .27, -.1), (.012, .51, .02), b=0) for x in (-.15, -.05, .05, .15)]
        k.box(KOP, (0, 0, -.1), (.3, .1, 1.1), b=0); lg(k, (0, .1, -.3), .9, .11, PI / 2, RINDE); brt(k, (.0, .1, .38), 3, .26, .4, PI / 2, 0xc9a86c, HOLZ_)
    k.box(HW2, (.3, 0, .55), (.6, .32, .35), b=.01); k.cyl(BLE, (.32, .3, .55), .14, .012, 12, 1, (0, 0, PI / 2)); k.box(FG3, (.8, 0, .55), (.25, .22, .2), b=.02); k.rod(KOP, (.68, .18, .55), (.4, .3, .55), .012, 3)
    stp(k, (1.2, 0, -.75), 3, 4, 1.6, .1, 0, RINDE, HOLZ_); brt(k, (1.55, 0, .55), 5, .5, 1.0, 0, 0xc9a86c, HOLZ_); k.cyl(RINDE, (-1.75, 0, .75), .12, .18, 8); k.rod(HOLZ_, (-1.72, .18, .75), (-1.55, .3, .8), .012, 3)
    gleis(k, (-2.0, 1.15), (1.95, 1.15)); stamm_lore(k, (-.9, .055, 1.15), PI / 2); mann(k, (-.05, 0, .9), PI * .3); flagge(k, (2.05, 0, .1), 1.3); k.mark('spots', (0, 0, .95), PI)
def n20_stone_0(k):                                                     # Schotterwerk: Steinbruchwand, Brecherhaus mit Trichter und Förderband, Schotterhalde, Feldbahn mit zwei vollen Loren, Betonmischer, Zementsäcke
    grund(k, 4.4, 2.9); [k.rock(mix(0x8e8a80, 0x6e6a62, k.R()), (x, 0, z), (w, h, d), 13) for x, z, w, h, d in ((-1.75, -1.05, .7, .9, .5), (-.9, -1.15, .7, 1.1, .45), (.05, -1.1, .6, .8, .5))]
    k.box(BET2, (1.3, 0, -.65), (.8, .5, .7), b=.01); k.box(WBL, (1.3, .5, -.65), (.7, .55, .6), b=.01); slab(k, PAP, [(.9, 1.1, -1.0), (1.7, 1.1, -1.0), (1.7, 1.02, -.3), (.9, 1.02, -.3)], .03); stumpf(k, ROST, (1.3, 1.1, -.75), .26, .26, .55, .55, .3); k.box(0x1e1c1a, (1.3, .2, -.29), (.36, .3, .01), b=0)
    lat(k, [(.66, 0), (.52, .3), (.24, .62), (0, .7)], [0x9a958a, 0x8e8a80, 0xa5a095], 11, (-.3, 0, .15), jit=.12); k.beam(0x4a4f57, (1.0, .3, -.35), (-.15, .95, .05), .16, .05, 0); [k.rod(0x4a4f57, (x, 0, z), (x, y, z), .015, 4) for x, y, z in ((.6, .5, -.2), (.2, .73, -.07))]
    gleis(k, (-2.0, 1.1), (1.95, 1.1)); [lore(k, (x, .055, 1.1), PI / 2, 0x8e8a80) for x in (-1.3, -.85)]; mischer(k, (1.5, 0, .75), -.5); [sck(k, (x, 0, z), .9, 0xcfcabb) for x, z in ((.65, .7), (.85, .8), (.72, .92))]
    mann(k, (.2, 0, .75), 2.6); flagge(k, (-2.05, 0, .45), 1.3); k.mark('spots', (0, 0, .95), PI)
# ====================================================================== Hafen (3 × 4)
def n20_harbor_0(k):                                                    # Marinehafen: Betonkai mit Pollern und Fenderleiste, zwei Stege, Hafenkommandantur aus Putz, Bockkran an der Kaikante, Seeminen, Sturmboot, Molenfeuer, Fässer
    with k.at((0, 0, -1.55)): grund(k, 4.35, 2.85, GRD2)
    see(k); stumpf(k, BET2, (0, -.5, -.3), 4.4, 1.0, 4.35, .95, .72); k.box(BET, (0, .2, -.3), (4.4, .04, .98), b=0); k.box(KOP, (0, .02, .2), (4.36, .1, .03), b=0); [k.cyl(KOP, (x, .22, .05), .05, .1, 8) for x in (-2.0, -.2, 1.6)]; [k.cyl(KOP, (x, .32, .05), .065, .03, 8) for x in (-2.0, -.2, 1.6)]
    [steg(k, x, .7, .2, 2.75, (0x8e8d83, 0x9d9c94), 0x5a5c58) for x in (-1.45, .75)]; block(k, (-.85, 0, -1.95), 2.3, 1.05, 1.3, 0, PTZ, 2, 4, BET2, True, True, PAP2, HW2); funkmast(k, (-.15, 1.36, -2.2), 1.2)
    bockkran(k, (1.55, .22, -.45), 1.3, 1.5, PI / 2, last=.9); [seemine(k, (x, .22, -.95), .12) for x in (.1, .5)]; kisten(k, (-2.0, .22, -.55), 3, .3); [fass(k, (x, .22, z)) for x, z in ((.9, -.25), (1.05, -.15))]
    sturmboot(k, (-.35, -.4, 1.55), 0); sturmboot(k, (1.5, -.4, 1.75), .1, FG2)
    with k.at((.75, .22, 2.6)): lat(k, [(.13, 0), (.12, .18), (.11, .36), (.1, .54)], [0xeae6dc, T, 0xeae6dc], 8); k.cyl(0xfff0b0, (0, .54, 0), .06, .1, 8, m='g'); k.cone(KOP, (0, .64, 0), .09, .08, 8)
    [mann(k, (x, .22, z), r) for x, z, r in ((-.6, -.6, .4), (.3, -.4, 2.8))]; flagge(k, (-2.05, .22, -.25), 1.6); k.mark('spots', (0, .22, -.1), PI)
# ====================================================================== Mauern und Tor
def n20_walls_c(k): k.ao = .6; k.aos = .55; k.box(BET2, (0, 0, 0), (.46, 1.0, .46), b=.01); k.box(T, (0, .84, 0), (.47, .07, .47), b=0, m='t'); k.box(BET, (0, 1.0, 0), (.54, .06, .54), b=0); [k.rod(0x4a4a46, (0, 1.06, 0), (e * .12, 1.3, f * .12), .012, 3) for e in (1, -1) for f in (1, -1)]; k.box(0x141313, (0, .62, .232), (.16, .06, .01), b=0)
def n20_walls_a(k): k.ao = .6; k.aos = .35; betonwand(k, (0, 0), (.75, 0), .85, .3)
def n20_gates(k):                                                       # Tor: zwei Torbunker aus Beton mit Scharten, Kuppel und Flagge, Sturz mit Stacheldraht, Stahlgittertor in Spielerfarbe
    bod(k, 4.4, 1.5, GRD2, 18); k.ao = .9; k.aos = .5
    for s in (1, -1):
        x = s * 1.3; stumpf(k, BET, (x, 0, 0), .95, 1.3, .85, 1.2, 1.6, jit=.04); k.box(BET2, (x, 1.6, 0), (.92, .08, 1.26), b=0); [k.box(0x141313, (x, .9, e * .63), (.24, .1, .02), b=0) for e in (1, -1)]; kuppel(k, (x, 1.68, -.15), .2, PGR, 3); flagge(k, (x + s * .25, 1.68, .3), .9)
        betonwand(k, (s * 1.78, 0), (s * 2.2, 0), .85, .3)
    k.box(BET, (0, 1.25, 0), (1.8, .35, 1.0), b=.01); k.box(BET2, (0, 1.6, 0), (1.8, .05, 1.06), b=0); [k.rod(0x4a4a46, (x, 1.65, 0), (x + e * .1, 1.88, 0), .01, 3) for x in (-.6, 0, .6) for e in (1, -1)]; [k.rod(0x5c5c58, (-.82, 1.65 + y, 0), (.82, 1.64 + y, 0), .004, 3) for y in (.12, .22)]
    with k.part('door', (0, 0, 0)):
        [k.box(WM, (-.78 + i * .13, .04, 0), (.035, 1.18, .05), b=0) for i in range(13)]; [k.box(T, (0, y, 0), (1.62, .08, .07), b=0, m='t') for y in (.18, .62, 1.06)]; k.box(WM, (0, .04, 0), (1.62, .06, .06), b=0); [k.box(BLE, (x, .64, .04), (.04, .3, .01), b=0) for x in (-.7, .7)]
# ====================================================================== Sonderbauten: Vorposten, Wirtshaus, Weide, Windmühle, Leuchtturm, Pulvermühle, Geschützturm, Drahtsperre, Spieße
WEI = 0xeae6dc
def schilderbaum(k, p, h=1.25):
    """Wegweiser: Pfahl mit fünf Richtungsschildern (weiß mit Schriftzeilen, eines gelb, eines in Spielerfarbe)"""
    x, y, z = p; k.rod(HW2, (x, y, z), (x, y + h, z), .03, 5)
    for i, (a, c) in enumerate(((.3, WEI), (2.2, WEI), (-1.1, T), (3.6, 0xe8cf58), (1.2, WEI))):
        with k.at((x, y + h - .12 - i * .13, z), a):
            k.box(c, (.24, -.045, 0), (.4, .09, .015), b=0, m=mt(c)); two(k, [(.44, -.045, 0), (.52, 0, 0), (.44, .045, 0)], [(0, 1, 2)], c, mt(c))
            [k.box(0x2a2a28, (.1 + j * .075, -.012, e * .009), (.055, .018, .004), b=0) for j in range(4) for e in (1, -1)]
def mgnest(k, p, r=.55, ry=0):
    """MG-Stellung: Sandsackring (hinten offen) mit MG auf Dreibein und Posten"""
    x, y, z = p; [sandsack(k, (x + math.sin(a + ry) * r, y, z + math.cos(a + ry) * r), .52, 3, a + ry) for a in (-1.35, -.45, .45, 1.35)]
    mg_lafette(k, (x, y, z + .12), ry); mann(k, (x + .18, y, z - .2), ry)
def fernsprecher(k, p, ry=0):
    """Feldfernsprecher im Lederkasten auf einer Munitionskiste, Kabel zur Trommel"""
    with k.at(p, ry): k.box(HW2, (0, 0, 0), (.3, .2, .18), b=.01); k.box(KOP, (0, .2, 0), (.16, .08, .11), b=.01); k.rod(0x1e1c1a, (-.05, .3, .02), (.05, .3, .02), .014, 4); k.rod(0x2a2a28, (.08, .22, -.05), (.3, 0, -.25), .005, 3)
def biertisch(k, p, ry=0, n=4):
    """Biertischgarnitur: Tisch mit Kreuzbeinen, zwei Bänke, Krüge mit Schaum"""
    with k.at(p, ry):
        k.box(HOLZ_, (0, .28, 0), (.9, .03, .3), b=0); [k.rod(HW2, (e * .36, 0, f * .1), (e * .36, .28, -f * .1), .014, 4) for e in (1, -1) for f in (1, -1)]
        for s in (1, -1): k.box(HOLZ_, (0, .16, s * .3), (.9, .025, .11), b=0); [k.box(HW2, (e * .36, 0, s * .3), (.03, .16, .08), b=0) for e in (1, -1)]
        for i in range(n): x, z = -.3 + i * .2, (.06 if i % 2 else -.06); k.cyl(0xc8a85a, (x, .31, z), .03, .08, 6); k.cyl(0xf4efe0, (x, .39, z), .031, .015, 6)
def lichterkette(k, a, b, n=6, sag=.12):
    """Lichterkette mit Glühbirnen von a nach b (x, y, z), durchhängend"""
    P = [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n - sag * math.sin(PI * i / n), a[2] + (b[2] - a[2]) * i / n) for i in range(n + 1)]
    [k.rod(0x2a2a28, P[i], P[i + 1], .004, 3) for i in range(n)]; [k.ball(k.pick([0xffe08a, 0xffc860, 0xfff0b0]), (q[0], q[1] - .035, q[2]), .028, 0, m='g') for q in P[1:-1]]
def markise(k, x0, x1, y0, y1, z0, z1, n=6):
    """Gestreifte Markise in Spielerfarbe und Weiß von der Wand (y0, z0) nach vorn (y1, z1)"""
    for i in range(n): a, b = x0 + (x1 - x0) * i / n, x0 + (x1 - x0) * (i + 1) / n; c = T if i % 2 == 0 else WEI; slab(k, c, [(a, y0, z0), (b, y0, z0), (b, y1, z1), (a, y1, z1)], .02, mt(c))
    [k.box(T if i % 2 == 0 else WEI, (x0 + (x1 - x0) * (i + .5) / n, y1 - .08, z1), ((x1 - x0) / n, .08, .015), b=0, m='t' if i % 2 == 0 else 'v') for i in range(n)]
def weidezaun(k, a, b, h=.5, n=None):
    """Weidezaun aus Rundholzpfählen mit drei Drahtreihen von a nach b (x, z)"""
    L = math.dist(a, b); n = n or max(1, round(L / .55)); P = [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n + 1)]
    [k.cyl(mix(RINDE, HOLZ_, k.R(0, .5)), (x, 0, z), .035, h * k.R(.95, 1.05), 5) for x, z in P]
    [k.rod(0x5c5c58, (P[i][0], y, P[i][1]), (P[i + 1][0], y - .015, P[i + 1][1]), .005, 3) for i in range(n) for y in (h * .35, h * .65, h * .92)]
def gatter(k, p, w, ry=0):
    """Weidegatter: zwei Flügel mit Querlatten in Spielerfarbe und Weiß, kräftige Torpfosten"""
    with k.at(p, ry):
        [k.box(HW2, (e * (w / 2 + .05), 0, 0), (.1, .62, .1), b=.01) for e in (1, -1)]
        for e in (1, -1):
            x0 = e * w / 2; [k.box(T if j % 2 == 0 else WEI, (x0 - e * w / 4, y, 0), (w / 2 - .04, .05, .04), b=0, m='t' if j % 2 == 0 else 'v') for j, y in enumerate((.12, .27, .42))]
            k.beam(HW2, (x0 - e * .03, .12, .0), (e * .03, .47, .0), .035, .03, 0); k.box(HW2, (x0 - e * .02, .1, 0), (.04, .4, .05), b=0)
def wasserwagen(k, p, ry=0):
    """Wasserwagen: Fass auf zwei Rädern mit Deichsel und Zapfhahn (Deichsel +z)"""
    with k.at(p, ry):
        k.box(KOP, (0, .2, 0), (.32, .04, .75), b=0); k.cyl(0x6a7262, (0, .43, -.36), .19, .72, 10, 1, (PI / 2, 0, 0)); [k.cyl(KOP, (0, .43, z), .195, .03, 10, 1, (PI / 2, 0, 0)) for z in (-.3, -.02, .26)]
        k.cyl(BLE, (0, .6, -.05), .05, .06, 6); [k.cyl(GUMMI, (x, .2, 0), .2, .06, 10, 1, (0, 0, PI / 2)) for x in (-.22, .28)]; k.rod(KOP, (0, .2, .38), (0, .06, .75), .015, 4); k.rod(BLE, (0, .35, -.4), (0, .28, -.46), .012, 4)
def milchkanne(k, p): lat(k, [(.06, 0), (.065, .02), (.065, .16), (.035, .21), (.035, .25), (.045, .26)], [BLE, tint(BLE, 1.08), BLE, BLE, KOP], 8, p, k.R(), KOP)
def windrad(k, p, R=.8, n=18, spd=.6, c=0xc4c6be):
    """Windmotor: Rosette aus n verwundenen Blechflügeln, zwei Ringe, Speichen und Nabe; Teil »sails«, dreht um z (Nabe nach +z)"""
    with k.part('sails', p, [0, 0, spd]):
        k.cyl(KOP, (0, 0, -.12), .1, .24, 8, 1, (PI / 2, 0, 0)); k.cone(KOP, (0, 0, .12), .1, .12, 8, (PI / 2, 0, 0))
        for i in range(n):
            a = i / n * TAU; u, t = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a)); r0, w0, w1 = .26, .09, .2
            two(k, [(u[0] * r0 + t[0] * w0 / 2, u[1] * r0 + t[1] * w0 / 2, .03), (u[0] * R + t[0] * w1 / 2, u[1] * R + t[1] * w1 / 2, .05), (u[0] * R - t[0] * w1 / 2, u[1] * R - t[1] * w1 / 2, -.05), (u[0] * r0 - t[0] * w0 / 2, u[1] * r0 - t[1] * w0 / 2, -.03)], [(0, 1, 2, 3)], tint(c, .9) if i % 2 else c)
        ring = lambda r, i: (math.cos(i / n * TAU) * r, math.sin(i / n * TAU) * r, 0)
        [k.rod(KOP, ring(r, i), ring(r, i + 1), .012, 3) for r in (R * .6, R) for i in range(n)]; [k.rod(KOP, (0, 0, .04), ring(R * .6, i), .014, 3) for i in range(0, n, 3)]
def n20_outpost(k):                                                     # Feldwache: MG-Stellung im Sandsackring unter Tarnnetz, Mannschaftszelt, Schilderbaum, Krad, Feldfernsprecher, Stacheldraht, Flagge
    grund(k, 2.85, 2.85); mgnest(k, (-.45, 0, -.25), .55); tarnnetz(k, (-.45, 0, -.3), 1.2, 1.15, .8)
    zelt(k, (.75, 0, -.68), .85, .75, .55, -PI / 2, FG2, T); schilderbaum(k, (.95, 0, .75)); krad(k, (-.9, 0, .9), .5); fernsprecher(k, (.25, 0, .15), .3); trommel(k, (.55, 0, .45), -.4)
    kisten(k, (.2, 0, .75), 2, -.2); kanister(k, (.45, 0, .88), .3); stacheldraht(k, (-1.32, -1.25), (-1.32, .45)); stacheldraht(k, (-.35, 1.3), (.45, 1.3)); mann(k, (.6, 0, .2), PI * .8)
    flagge(k, (-1.05, 0, -1.15), 1.4); k.mark('spots', (0, 0, 1.0), PI)
def n20_tavern(k):                                                      # Soldatenheim: Holzbaracke mit Fensterläden und gestreifter Markise, Biergarten mit Bänken unter zwei Bäumen und Lichterkette, Schild am Eingang, Bierfässer, Gulaschkanone, Kübelwagen
    grund(k, 4.45, 4.45); baracke(k, (-.35, 0, -1.3), 3.0, 1.15, .82, 0, HW, PAP, 5, 0., BET2, .36, HW2); markise(k, -.95, .25, .78, .64, -.71, -.25)
    k.box(WEI, (.55, .7, -.715), (.7, .14, .02), b=0); k.box(T, (.55, .68, -.72), (.74, .02, .02), b=0, m='t'); [k.box(0x2a2a28, (.3 + j * .1, .74, -.704), (.07, .05, .004), b=0) for j in range(6)]
    [biertisch(k, (x, 0, z), r) for x, z, r in ((-1.1, .45, .05), (.15, .7, -.08), (1.3, .4, .1))]; baum(k, (-1.55, 0, 1.55), 1.3); baum(k, (1.6, 0, 1.45), 1.25)
    lichterkette(k, (-1.5, 1.05, 1.5), (1.55, 1.0, 1.4), 7, .1); lichterkette(k, (-1.6, .95, -.6), (-1.5, 1.05, 1.45), 5, .08)
    with k.at((0, 0, 1.95)): [k.rod(HW2, (e * .62, 0, 0), (e * .62, 1.0, 0), .03, 5) for e in (1, -1)]; k.box(WEI, (0, .76, 0), (1.1, .2, .03), b=0); k.box(T, (0, .74, 0), (1.16, .03, .04), b=0, m='t'); k.box(T, (0, .95, 0), (1.16, .03, .04), b=0, m='t'); [k.box(0x2a2a28, (-.4 + j * .1, .82, e * .018), (.07, .07, .004), b=0) for j in range(9) for e in (1, -1)]
    [fass(k, (x, y, z), HOLZ_, True) for x, y, z in ((1.55, 0, 1.0), (1.85, 0, 1.0), (1.7, .16, 1.0))]; [fass(k, (x, 0, z), HOLZ_) for x, z in ((2.0, .45), (2.0, .7))]
    feldkueche(k, (1.75, 0, -.5), PI); wagen(k, (-1.85, 0, -.1), 0, FG3, T); [mann(k, (x, 0, z), r) for x, z, r in ((.55, 0.15, PI * .8), (-.5, 1.05, 2.0), (-.95, -.4, .2))]
    flagge(k, (2.0, 0, -1.6), 1.6); k.mark('spots', (0, 0, 1.3), PI)
def n20_pasture(k):                                                     # Heeresgut-Weide: Weidezaun aus Pfählen und Draht, Gatter in Spielerfarbe, offener Unterstand mit Wellblechdach, Heuraufe und Futtertrog, Wasserwagen, Milchkannen, Heuballen
    bod(k, 4.45, 4.45, 0x8d9a5c, 16, 4, 2); z = -1.55
    [k.rod(HW2, (x, 0, z + e * .45), (x, 1.02 if e < 0 else .86, z + e * .45), .035, 5) for x in (-1.65, -.55, .55, 1.65) for e in (1, -1)]
    n = 24; [slab(k, ROST if i in (5, 17) else tint(WBL, .88 if i % 2 else 1.06), [(-1.8 + 3.6 * i / n, 1.04, z - .58), (-1.8 + 3.6 * (i + 1) / n, 1.04, z - .58), (-1.8 + 3.6 * (i + 1) / n, .86, z + .58), (-1.8 + 3.6 * i / n, .86, z + .58)], .025) for i in range(n)]
    k.box(T, (0, .8, z + .6), (3.62, .07, .03), b=0, m='t'); [k.box(ROST, (x, 1.0, z - .1), (.3, .012, .35), (-.15, 0, 0), b=0) for x in (-1.1, .9)]
    k.box(HW, (0, 0, z - .47), (3.3, .72, .05), b=0); [k.box(tint(HW, .86), (-1.6 + i * .2, 0, z - .44), (.02, .72, .01), b=0) for i in range(17)]; [k.box(HW, (e * 1.65, 0, z - .1), (.05, .62, .7), b=0) for e in (1, -1)]
    k.box(HW2, (0, .3, z - .35), (2.6, .04, .06), b=0); k.box(HW2, (0, .78, z - .3), (2.6, .04, .06), b=0); [k.rod(HW2, (x, .32, z - .34), (x, .78, z - .28), .01, 3) for x in [-1.25 + i * .1 for i in range(26)]]; [k.blob(0xc8b060, (x, .5, z - .36), (.4, .18, .08), 1, .15) for x in (-.7, .5)]
    trough(k, (0, 0, z + .05), 0, 1.6); [hayb(k, (x, 0, z - .05), .1 * x) for x in (-1.3, 1.25)]
    for a, b in (((-2.05, -1.3), (-2.05, 2.05)), ((2.05, -1.3), (2.05, 2.05)), ((-2.05, 2.05), (-.6, 2.05)), ((.6, 2.05), (2.05, 2.05)), ((-2.05, -1.3), (-1.65, -1.3)), ((1.65, -1.3), (2.05, -1.3))): weidezaun(k, a, b)
    gatter(k, (0, 0, 2.05), 1.1); k.box(WEI, (.8, .5, 2.1), (.36, .14, .02), b=0); k.box(T, (.8, .48, 2.095), (.4, .02, .025), b=0, m='t')
    wasserwagen(k, (1.7, 0, .3), PI); [milchkanne(k, (x, 0, z_)) for x, z_ in ((-1.85, .55), (-1.7, .62), (-1.82, .72))]; hayb(k, (-1.8, 0, 1.4), .4)
    [flagge(k, (e * 2.12, 0, -1.05), 1.5) for e in (1, -1)]; k.mark('spots', (0, 0, 1.0), PI)
def n20_windmill(k):                                                    # Mühle mit Windmotor: Stahlgittermast mit vielflügeligem Windrad (Teil sails) und Windfahne in Spielerfarbe, Mühlenhaus aus Klinker mit Ziegeldach und Transmission, Mehlsäcke
    grund(k, 2.85, 2.85); x0, z0, H, B, Tp = .45, .1, 2.55, .4, .1; ST = 0x5a5e5a
    for sx in (1, -1):
        for sz in (1, -1): k.rod(ST, (x0 + sx * B, 0, z0 + sz * B), (x0 + sx * Tp, H, z0 + sz * Tp), .024, 4); k.box(BET2, (x0 + sx * B, 0, z0 + sz * B), (.14, .06, .14), b=0)
    L = lambda t, sx, sz: (x0 + sx * (B + (Tp - B) * t), H * t, z0 + sz * (B + (Tp - B) * t))
    for t0, t1 in ((0, .3), (.3, .55), (.55, .78), (.78, 1.0)):
        for a, b in (((1, 1), (-1, 1)), ((-1, 1), (-1, -1)), ((-1, -1), (1, -1)), ((1, -1), (1, 1))): k.rod(ST, L(t0, *a), L(t1, *b), .009, 3); k.rod(ST, L(t0, *b), L(t1, *a), .009, 3); k.rod(ST, L(t1, *a), L(t1, *b), .012, 3)
    [k.rod(KOP, (x0 + e * .07, 0, z0 + B + .03), (x0 + e * .07, H, z0 + Tp + .03), .008, 3) for e in (1, -1)]; [k.rod(KOP, (x0 - .07, y, z0 + B + .03 - (B - Tp) * y / H), (x0 + .07, y, z0 + B + .03 - (B - Tp) * y / H), .006, 3) for y in [.2 + i * .22 for i in range(11)]]
    k.box(HW2, (x0, H - .04, z0), (.36, .04, .36), b=0); k.box(KOP, (x0, H, z0 - .08), (.2, .18, .36), b=.02); k.rod(BLE, (x0, H, z0 - .05), (x0, .35, z0 - .05), .012, 4)
    k.rod(KOP, (x0, H + .1, z0 - .2), (x0, H + .1, z0 - .78), .016, 4); k.box(T, (x0, H - .12, z0 - .82), (.02, .44, .34), b=0, m='t'); k.rod(KOP, (x0, H + .1, z0 + .05), (x0, H + .1, z0 + .2), .03, 6); windrad(k, (x0, H + .1, z0 + .3), .8)
    x1, z1 = -.6, -.6; k.box(BET2, (x1, 0, z1), (1.26, .1, 1.06), b=0); k.box(ZBR, (x1, .1, z1), (1.2, .78, 1.0), b=.01); [k.box(tint(ZBR, .86), (x1, .1 + i * .1, z1), (1.21, .008, 1.01), b=0) for i in range(1, 8)]
    dach(k, (x1, .88, z1), 1.2, 1.0, .36, ZIEG, .1, .045, 0, ZBR); tuer(k, (x1 + .1, .1, z1 + .51), .3, .55); [fenster(k, (x1 + q, .42, z1 + .51), .18, .22, 0, RAHM, HW2) for q in (-.38,)]; fenster(k, (x1 - .61, .42, z1), .18, .22, -PI / 2)
    k.rod(0x2a2a28, (x0, .55, z0 - .05), (x1 + .6, .55, z1 + .1), .01, 3); k.rod(0x2a2a28, (x0, .5, z0 - .05), (x1 + .6, .5, z1 + .1), .01, 3); k.cyl(KOP, (x0 - .04, .45, z0 - .05), .08, .1, 8)
    [sck(k, (x, 0, z), 1.0, 0xe8e2d0) for x, z in ((-1.05, .45), (-.82, .6), (-1.1, .72), (-.95, .58))]; mann(k, (-.4, 0, .55), .5); kisten(k, (-1.0, 0, -1.25), 2, .2); k.mark('spots', (-.3, 0, .9), PI)
def n20_lighthouse(k):                                                  # Leuchtfeuer: weißer Betonturm mit Bändern in Spielerfarbe, Galerie mit Geländer, Laterne mit Linse und Blitzableiter, Signalmast mit Flaggen, Wachbaracke, Scheinwerfer, Rettungsring
    grund(k, 2.85, 2.85, GRD2); z0, H = -.25, 2.35; k.ao = .9; k.aos = .5
    lat(k, [(.64, 0), (.62, .22), (.58, .62), (.55, 1.0), (.52, 1.38), (.49, 1.76), (.46, 2.1), (.44, H)], [BET2, WEI, T, WEI, T, WEI, WEI], 12, (0, 0, z0))
    with k.at((0, H, z0)):
        lat(k, [(.42, -.12), (.72, 0), (.72, .07)], [BET, BET], 12, cap=BET2); [k.rod(KOP, (math.sin(a) * .68, .07, math.cos(a) * .68), (math.sin(a) * .68, .36, math.cos(a) * .68), .012, 3) for a in [i / 12 * TAU for i in range(12)]]
        [k.rod(KOP, (math.sin(a) * .68, y, math.cos(a) * .68), (math.sin(a + TAU / 12) * .68, y, math.cos(a + TAU / 12) * .68), .012 if y > .3 else .008, 3) for a in [i / 12 * TAU for i in range(12)] for y in (.22, .36)]
        k.cyl(BET3, (0, .07, 0), .3, .12, 10); k.cyl(0xfff0b0, (0, .19, 0), .2, .3, 10, m='g'); [k.rod(KOP, (math.sin(a) * .27, .19, math.cos(a) * .27), (math.sin(a) * .27, .5, math.cos(a) * .27), .012, 3) for a in [(i + .5) / 8 * TAU for i in range(8)]]
        k.cyl(KOP, (0, .48, 0), .3, .04, 10); lat(k, [(.3, .52), (.24, .64), (.12, .72), (0, .75)], [KOP, KOP, KOP], 10, cap=False); k.ball(KOP, (0, .79, 0), .05, 0); k.rod(KOP, (0, .82, 0), (0, 1.05, 0), .008, 3)
        k.mark('fire', (0, .32, 0))
    tuer(k, (0, 0, z0 + .645), .32, .58, 0, T, BET3, BET2); fenster(k, (0, 1.15, z0 + .545), .14, .2); fenster(k, (0, 1.85, z0 + .49), .14, .2); fenster(k, (.51, 1.5, z0), .14, .2, PI / 2)
    baracke(k, (.95, 0, -.9), .72, .55, .48, 0, HW, PAP, 2, .15, BET2, .18)
    with k.at((-.95, 0, .4)):
        k.rod(HW2, (0, 0, 0), (0, 2.0, 0), .03, 5); k.rod(HW2, (-.35, 1.6, 0), (.35, 1.6, 0), .018, 4); k.ball(BLE, (0, 2.02, 0), .035, 0); [k.rod(0x9a9078, (0, 1.95, 0), (dx, 0, dz), .004, 3) for dx, dz in ((.4, .3), (-.3, .35), (0, -.45))]
        for x, ys, cs in ((-.33, (1.58, 1.36), (0xe8c440, 0x3a5a9a)), (.33, (1.58,), (T,))):
            k.rod(0x9a9078, (x, 1.6, 0), (x, ys[-1] - .2, 0), .003, 3)
            for y, c in zip(ys, cs): k.box(c, (x + .1, y - .18, 0), (.2, .16, .01), b=0, m=mt(c))
    scheinwerfer(k, (.85, 0, .6), .4); k.box(BET2, (.85, 0, .6), (.4, .04, .4), b=0)
    with k.at((.3, 0, .95)):
        [k.rod(HW2, (e * .1, 0, 0), (e * .1, .62, 0), .02, 4) for e in (1, -1)]; k.box(HW2, (0, .55, 0), (.26, .05, .03), b=0)
        R = [(math.sin(a) * .13, .36 + math.cos(a) * .13, .03) for a in [i / 8 * TAU for i in range(8)]]; [k.rod(T if i % 2 == 0 else WEI, R[i], R[(i + 1) % 8], .028, 5, m='t' if i % 2 == 0 else 'v') for i in range(8)]
    [fass(k, (x, 0, z), 0x4a5047) for x, z in ((-.55, 1.0), (-.38, 1.1))]; mann(k, (.6, 0, .25), .4); k.mark('spots', (.3, 0, 1.0), PI)
def granaten(k, p, nx=4, nz=3, ry=0):
    """Granaten auf einer Palette: Messinghülsen mit grauem Geschoss"""
    with k.at(p, ry):
        k.box(HW2, (0, 0, 0), (nx * .09 + .06, .05, nz * .09 + .06), b=0)
        [(k.cyl(0xb89a4a, (-(nx - 1) * .045 + i * .09, .05, -(nz - 1) * .045 + j * .09), .036, .15, 8), k.cone(0x6a6e62, (-(nx - 1) * .045 + i * .09, .2, -(nz - 1) * .045 + j * .09), .036, .09, 8)) for i in range(nx) for j in range(nz)]
def warnschild(k, p, ry=0):
    """Warnschild auf Pfahl: weiße Tafel mit Rand in Spielerfarbe und Schriftzeilen"""
    with k.at(p, ry): k.rod(HW2, (0, 0, 0), (0, .75, 0), .02, 4); k.box(T, (0, .52, .02), (.42, .26, .015), b=0, m='t'); k.box(WEI, (0, .54, .03), (.36, .2, .01), b=0); [k.box(0x2a2a28, (0, .58 + .05 * j, .036), (.28 - .08 * j, .025, .004), b=0) for j in range(2)]
def n20_powdermill(k):                                                  # Munitionsanstalt: erdgedeckter Munitionsbunker mit Betonportal, Flügelmauern und Stahltür in Spielerfarbe, Laborbaracke mit Blitzableitern, Feldbahn mit Kistenloren, Granaten auf Paletten, Löschteich, Warnschild
    grund(k, 4.4, 2.9); k.ao = .9
    with k.at((-1.17, 0, -.5)):
        stumpf(k, ERD, (0, 0, -.1), 1.85, 1.55, 1.15, .85, .8, jit=.08); [k.blob(mix(0x5f6e3e, 0x75844a, k.R()), (x, .8, z), (.3, .06, .22), 1, .2) for x, z in ((-.3, -.2), (.25, .0), (-.05, .25), (.35, -.35))]
        [(k.cyl(BLE, (x, .76, z), .045, .3, 6), k.cone(KOP, (x, 1.06, z), .08, .07, 6)) for x, z in ((-.3, -.1), (.3, -.1))]; k.rod(KOP, (0, .78, -.4), (0, 1.5, -.4), .01, 3)
        k.box(BET, (0, 0, .62), (1.05, .78, .26), b=.01); k.box(BET2, (0, .78, .62), (1.12, .06, .3), b=0); [k.beam(BET2, (e * .5, .225, .72), (e * .88, .225, .93), .12, .45, 0) for e in (1, -1)]
        tuer(k, (0, 0, .755), .5, .6, 0, T, BET3, BET2); k.box(0x2a2a28, (0, .66, .76), (.3, .05, .01), b=0)
    baracke(k, (.95, 0, -.85), 2.0, .85, .6, 0, HW, PAP, 4, .5, BET2, .28)
    [k.rod(KOP, (x, .92, -.85), (x, 1.45, -.85), .008, 3) for x in (.05, 1.85)]; [k.rod(KOP, (x, 1.0, -.85), (x + .02, 0, -.4), .004, 3) for x in (.0, 1.9)]
    warnschild(k, (1.85, 0, -.3), 0); warnschild(k, (-.35, 0, .55), .3); granaten(k, (.25, 0, .25), 4, 3, .2); granaten(k, (.85, 0, .35), 3, 3, -.1); kisten(k, (1.35, 0, .35), 4, .1)
    with k.at((1.75, 0, .75)): k.box(BET2, (0, 0, 0), (.72, .14, .58), b=.01); k.box(0x4d6a74, (0, .141, 0), (.6, .006, .46), b=0); k.box(KOP, (.42, 0, -.15), (.06, .4, .06), b=0); k.box(T, (.42, .3, -.15), (.065, .06, .065), b=0, m='t')
    gleis(k, (-2.15, 1.1), (2.15, 1.1)); [(lore(k, (x, .055, 1.1), PI / 2), kisten(k, (x, .24, 1.1), 2, PI / 2)) for x in (-1.4, -.9)]; lore(k, (.6, .055, 1.1), PI / 2)
    sandsack(k, (-2.05, 0, .55), .55, 3, PI / 2); mann(k, (-.75, 0, .6), .3); flagge(k, (-2.05, 0, -1.25), 1.5); k.mark('spots', (.4, 0, .75), PI)
def n20_gtower(k):                                                      # Geschützturm: achteckiger Betonturm mit Scharten und Stahltür in Spielerfarbe, Plattform mit Brüstung, Geschütz mit Schutzschild auf Drehkranz (Teil gun), Entfernungsmesser, Munitionskisten, Flagge
    grund(k, 2.85, 2.85, GRD2); Y = 2.45; k.ao = 1.0; k.aos = .55; ap = math.cos(PI / 8)
    lat(k, [(1.32, 0), (1.27, .3), (1.12, Y - .12)], [BET, BET], 8, (0, 0, 0), PI / 8, False); lat(k, [(1.15, Y - .12), (1.15, Y)], BET2, 8, (0, 0, 0), PI / 8, True)
    r = lambda y: 1.27 + (1.12 - 1.27) * (y - .3) / (Y - .42)
    for i in range(8):
        with k.at((0, 0, 0), i * TAU / 8):
            k.box(BET, (0, Y, 1.15 * ap - .08), (2 * 1.15 * math.sin(PI / 8) + .005, .4, .16), b=.01); k.box(BET2, (0, Y + .4, 1.15 * ap - .08), (2 * 1.15 * math.sin(PI / 8) + .02, .04, .2), b=0)
            i % 2 == 0 and i != 0 and [k.box(0x141313, (0, y, r(y) * ap + .002), (.26, .1, .02), b=0) for y in (1.0, 1.75)]
            i % 2 == 1 and [k.box(BET3, (k.R(-.3, .3), k.R(.4, 2.0), r(1.0) * ap - .01), (k.R(.06, .14), k.R(.05, .1), .03), b=0) for _ in range(2)]
    k.box(BET2, (0, 0, r(.4) * ap - .04), (.62, .86, .16), b=.01); tuer(k, (0, 0, r(.4) * ap + .045), .4, .72, 0, T, BET3, None); k.box(0x141313, (0, 1.75, r(1.75) * ap + .002), (.26, .1, .02), b=0)
    [k.rod(KOP, (e * .12, 0, -r(0) * ap - .06), (e * .12, Y + .4, -1.15 * ap - .12), .01, 3) for e in (1, -1)]; [k.rod(KOP, (-.12, y, -r(y) * ap - .06 + .0), (.12, y, -r(y) * ap - .06), .007, 3) for y in [.25 + i * .25 for i in range(10)]]
    with k.part('gun', (0, Y, 0)):
        k.cyl(PGR, (0, 0, 0), .5, .08, 12); k.cyl(T, (0, .08, 0), .44, .02, 12, m='t'); k.box(PGR, (0, .1, -.08), (.42, .2, .52), b=.02); [k.box(PGR2, (e * .17, .1, .04), (.06, .36, .36), b=.01) for e in (1, -1)]
        k.rod(WM, (0, .43, -.38), (0, .43, .95), .045, 8); k.box(WM, (0, .385, .84), (.11, .09, .12), b=.01); k.rod(PGR2, (0, .52, -.25), (0, .52, .3), .04, 6); k.rod(PGR2, (0, .35, -.3), (0, .35, .2), .035, 6)
        with k.at((0, .1, .32), 0, 1, -.12): k.box(PGR, (0, 0, 0), (.8, .58, .03), b=0); k.box(T, (0, .46, .02), (.8, .06, .02), b=0, m='t'); [k.box(PGR, (e * .41, 0, -.1), (.03, .52, .22), (0, e * .5, 0), b=0) for e in (1, -1)]
        [k.box(KOP, (e * .3, .2, -.32), (.12, .03, .12), b=0) for e in (1, -1)]; [k.rod(KOP, (e * .3, .08, -.32), (e * .3, .2, -.32), .015, 4) for e in (1, -1)]
    with k.at((-.62, Y, -.55)): [k.rod(WM, (math.sin(a) * .14, 0, math.cos(a) * .14), (0, .26, 0), .01, 3) for a in (0, 2.1, 4.2)]; k.rod(FG3, (-.35, .3, 0), (.35, .3, 0), .035, 6); [k.box(KOP, (e * .35, .26, 0), (.06, .08, .08), b=0) for e in (1, -1)]
    kisten(k, (.62, Y, -.5), 3, .7); flagge(k, (.72, Y + .44, -.62), 1.0); kisten(k, (-.95, 0, 1.0), 3, .3); mann(k, (.9, 0, .95), -.4); k.mark('spots', (0, Y, -.6), 0)
def n20_wallw_c(k):                                                     # Drahtsperre, Pfosten: Betonfuß mit Band in Spielerfarbe, Eisenpfahl mit Drahtwicklungen
    k.ao = .5; k.aos = .4; k.box(BET2, (0, 0, 0), (.38, .4, .38), b=.02); k.box(BET, (0, .4, 0), (.42, .04, .42), b=0); k.box(T, (0, .27, 0), (.385, .06, .385), b=0, m='t')
    k.cyl(WM, (0, .44, 0), .035, .62, 6); [k.cyl(0x5c5c58, (0, y, 0), .045, .012, 6) for y in (.6, .78, .96)]; [k.rod(0x4a4a46, (0, 1.0, 0), (e * .1, 1.18, 0), .01, 3) for e in (1, -1)]
def n20_wallw_a(k):                                                     # Drahtsperre, Arm: Stacheldrahtrolle am Boden, drei Drahtreihen darüber
    k.ao = .5; n, L = 5, .75
    for i in range(n):
        x = .22 + (L - .22) * (i + .5) / n; s = 1 if i % 2 else -1; P = [(x + s * .05 * math.cos(a), .23 + .21 * math.cos(a), .21 * math.sin(a)) for a in [j / 8 * TAU for j in range(8)]]
        [k.rod(0x5c5c58, P[j], P[(j + 1) % 8], .006, 3) for j in range(8)]
    [k.rod(0x5c5c58, (0, y, 0), (L, y - .01, 0), .005, 3) for y in (.6, .78, .96)]; [k.rod(0x4a4a46, (.2, y, e * .06), (L, y, e * .06), .004, 3) for y in (.44,) for e in (1, -1)]
def spanreiter(k, p, L=1.5):
    """Spanischer Reiter: Längsbalken mit gekreuzten, angespitzten Pfählen, mit Stacheldraht umwickelt (Spitzen nach ±z)"""
    with k.at(p):
        k.rod(HOLZ_, (-L / 2, .38, 0), (L / 2, .38, 0), .04, 6); X = [-L / 2 + .15 + i * (L - .3) / 4 for i in range(5)]
        for x in X:
            for e in (1, -1): q = (x, .78, e * .4); k.rod(mix(HOLZ_, RINDE, k.R()), (x, 0, -e * .36), q, .03, 5); k.cone(0xc9a86c, q, .03, .1, 5, (e * .79, 0, 0))
        for y, z in ((.74, .37), (.74, -.37), (.06, .33), (.06, -.33), (.38, 0)): k.rod(0x5c5c58, (X[0], y, z), (X[-1], y, z), .005, 3)
        [k.rod(0x5c5c58, (X[i], .74, .37 * (1 if i % 2 else -1)), (X[i + 1], .06, .33 * (1 if i % 2 else -1)), .004, 3) for i in range(4)]
def n20_spikes(k):                                                      # Spieße: Spanischer Reiter mit Stacheldraht, Warnblech in Spielerfarbe; nahtlos aneinander
    k.ao = .5; k.aos = .4; spanreiter(k, (0, 0, 0)); k.box(T, (.15, .5, .37), (.14, .1, .01), b=0, m='t'); k.rod(0x5c5c58, (.15, .6, .37), (.15, .74, .37), .003, 3)
def tschechenigel(k, p, h=.44, ry=0, c=0x5d5f5a):
    """Tschechenigel: drei senkrecht zueinander stehende Stahlträger, je ein Ende am Boden, von oben ein sechszackiger Stern; Rostflecken, Band in Spielerfarbe"""
    with k.at(p, ry):
        for i in range(3):
            a = i * TAU / 3; d = (.816 * math.sin(a), .577, .816 * math.cos(a)); m = (0, .577 * h, 0)
            k.beam(c if i else mix(c, ROST, .45), tuple(m[j] - d[j] * h for j in range(3)), tuple(m[j] + d[j] * h for j in range(3)), .06, .06, 0)
            k.beam(ROST, tuple(m[j] - d[j] * h * .9 for j in range(3)), tuple(m[j] - d[j] * h * .55 for j in range(3)), .064, .064, 0)
        k.box(T, (0, .577 * h - .05, 0), (.1, .1, .1), b=0, m='t')
def n20_spikes_1(k):                                                    # Eisenspieße: zwei Tschechenigel mit Band in Spielerfarbe, Stacheldraht dazwischen und zu den Nachbarn
    k.ao = .5; k.aos = .4; [tschechenigel(k, (x, 0, 0), .46, r) for x, r in ((-.38, .2), (.38, -.35))]
    [k.rod(0x5c5c58, (-.75, y, z), (.75, y - .02, z), .005, 3) for y, z in ((.2, .1), (.38, -.08), (.52, .04))]
def n20_gatew(k):                                                       # Tor der Drahtsperre: Betonpfeiler mit Bändern in Spielerfarbe, Querholm mit Seilrolle, Drahtrahmen als Hubtor (Teil door) mit Warnschild, Schilderhäuschen, Stacheldrahtrollen
    bod(k, 4.4, 1.4, GRD2, 18); k.ao = .6; k.aos = .4
    for s in (1, -1):
        k.box(BET2, (s * .98, 0, 0), (.34, 2.1, .34), b=.02); k.box(T, (s * .98, 1.3, 0), (.345, .08, .345), b=0, m='t'); k.box(BET, (s * .98, 2.1, 0), (.4, .05, .4), b=0)
        k.box(BET2, (s * 1.9, 0, 0), (.36, .5, .36), b=.02); k.box(T, (s * 1.9, .34, 0), (.365, .06, .365), b=0, m='t'); k.box(BET, (s * 1.9, .5, 0), (.4, .04, .4), b=0)
        for i in range(4):
            x = s * (1.24 + i * .15); P = [(x + .04 * math.cos(a) * (1 if i % 2 else -1), .23 + .21 * math.cos(a), .21 * math.sin(a)) for a in [j / 8 * TAU for j in range(8)]]; [k.rod(0x5c5c58, P[j], P[(j + 1) % 8], .006, 3) for j in range(8)]
        [k.rod(0x5c5c58, (s * 1.15, y, 0), (s * 2.2, y - .01, 0), .005, 3) for y in (.6, .78, .96)]
    k.box(HOLZ_, (0, 1.95, 0), (1.62, .1, .16), b=0); k.cyl(KOP, (-.09, 1.88, 0), .07, .18, 8, 1, (0, 0, -PI / 2)); [k.rod(0x9a9078, (x, 1.88, 0), (x, 1.05, 0), .006, 3) for x in (-.6, .6)]
    with k.part('door', (0, 0, 0)):
        [k.box(HOLZ_, (x, .04, 0), (.08, 1.0, .08), b=0) for x in (-.77, 0, .77)]; [k.box(HOLZ_, (0, y, 0), (1.62, .08, .08), b=0) for y in (.04, .5, .96)]; [k.beam(HOLZ_, (e * .73, .12, .0), (e * .04, .92, .0), .05, .05, 0) for e in (1, -1)]
        [k.rod(0x5c5c58, (-.77, y, e * .045), (.77, y, e * .045), .005, 3) for y in (.24, .36, .7, .82) for e in (1, -1)]; [k.rod(0x5c5c58, (x, .08, .045), (x + .38, 1.0, .045), .004, 3) for x in (-.77, -.38, .0, .38)]
        k.box(T, (-.38, .58, .05), (.4, .26, .015), b=0, m='t'); k.box(WEI, (-.38, .61, .06), (.34, .2, .01), b=0); [k.box(0x2a2a28, (-.38, .66 + .05 * j, .066), (.26 - .08 * j, .025, .004), b=0) for j in range(2)]
    wachhaus(k, (1.55, 0, .45), -PI / 2); warnschild(k, (-1.5, 0, .45), 0); mann(k, (1.25, 0, .5), 1.2)
_G = dict(globals())
ALL |= {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_20|fhome_20_\d(_[bc])?|uniq_20|n20_\w+)$', n)}
