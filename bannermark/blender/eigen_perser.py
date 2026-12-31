# Eigene Truppen und Spezialeinheiten von Volk 23 Perser (Gruppe v23), nach dem Muster von eigen.py und spezial.py: xbow Belagerungsbogner · musk Zamburakschütze zu Fuß · guard Apfelträger (Gardist mit goldener Kugel) ·
# skirm Schütze der Berge · gren Naphthawerfer · cuir schwerer Schuppenreiter · u_sp23a Sichelwagen · u_sp23b Kamelreiter
from eigen import *
import volk_perser as P
from volk_perser import V23 as v, SAF, WEIS, KREM, BLA, TUE, ROT23, PURP, GEL, LED23, HOL23, BRO, BRO2, H23, HA23, G23
from neuvolk import sparsam
from volk_d import speiche, stehend
ALL = {}
def n23(einheit, rolle, von=None, **feld): ALL[f'u_{einheit}_v23'] = U(sparsam(figur(Neu(v, von, **feld), rolle), [G23, globals()]))
n23('musk', 'musk', {'bein': 'archer'}, rumpf=lambda k: (P.rock23(k, BLA, T, 1.03, GEL), strap(k, 1, LED23, .028), beutel(k, LED23), horn_(k)), kopf=lambda k: P.baschlyk(k, T, WEIS), arm=a_(BLA, zier=stulpe(T)), gewehr=dict(L=.84, r=.015, lunte=True, stock=0x5a3420), ruecken=lambda k: deckenrolle(k, ROT23))
n23('guard', 'musk', {'arm': 'sword_1', 'bein': 'sword_1'}, rumpf=lambda k: (P.rock_garde(k), strap(k, 1, WEIS, .026, f=1.08)), kopf=P.g23, ruecken=P.speer_ruecken, gewehr=dict(L=.72, r=.017, bay=True, stock=0x3a2a1e))
n23('skirm', 'skirm', None, rumpf=lambda k: (P.rock23(k, KREM, T, 1., LED23, False), strap(k, 1, LED23, .024), horn_(k)), arm=a_(KREM, zier=stulpe(LED23)), kopf=lambda k: P.baschlyk(k, TUE, T, True, .65), gewehr=dict(L=.86, r=.012, stock=HOL23), ruecken=lambda k: P.gorytos(k, 2))
n23('gren', 'gren', None, bombe=lambda k, H: brandkrug(k, H, 0x8a4a2e, GEL, 1.12), rumpf=lambda k: (P.rock23(k, T, LED23, 1.06, LED23, False), schuerze(k, LED23, .14, .2, .1, .12), [lat(k, [(.02, 0), (.034, .03), (.018, .06)], 0x8a4a2e, 6, (x, .19, .118), cap=0xffb04a) for x in (-.06, .06)]), kopf=lambda k: P.binde(k, ROT23))
n23('cuir', 'knight', {'*': 'knight'}, rumpf=lambda k: (P.rock23(k, WEIS, T, 1.05, GEL, False), P.schuppen23(k, 1.08, 0xd2d7dc, BRO)), kopf=lambda k: P.helm23(k, 0xd2d7dc, T), schild=NIX, lanze=lambda k, H: swordw(k, H, .54, .046, 0xdfe4e9, GEL, .35), ruecken=lambda k: P.umhang23(k, T, .28), ross=lambda k: (P.ross23(k, 0x3a2a22, 0x1c1512, True), brust(k, BRO, .28, .315, True), rossstirn(k, BRO, None))[0])
n23('xbow', 'archer', {'*': 'archer_1'}, bogen=dict(L=.35, wood=0x4a2418, rec=True, tip=BRO), rumpf=lambda k: (P.rock23(k, BLA, T, 1.04, GEL), P.schuppen23(k, 1.05, BRO2, BRO)), arm=a_(BLA, zier=stulpe(BRO)), kopf=lambda k: P.helm23(k, BRO2, None), ruecken=lambda k: quiver(k, 5))
# ---------- Spezialeinheiten ----------
def gaul(k, c, m, x):
    """Zugpferd ohne Beine, sparsam"""
    with k.at((x, 0, 0)):
        loft(k, c, [(0, .47, -.3, .05, .07), (0, .45, -.2, .115, .12), (0, .46, .18, .112, .128), (0, .5, .29, .05, .07)], 6); k.rod(c, (0, .5, .2), (0, .7, .36), .085, 5, .7); k.rod(c, (0, .735, .33), (0, .655, .52), .062, 5, .66); two(k, [(0, .56, .13), (0, .67, .19), (0, .835, .31), (0, .825, .37), (0, .72, .32)], [(0, 1, 2, 3, 4)], m); two(k, [(-.02, .53, -.29), (.02, .53, -.29), (0, .2, -.37)], [(0, 1, 2)], m)
        decke(k, [(-.2, .137, .606), (.17, .136, .604)], .33, T, GEL, None); zaum(k, ROT23, None); k.cone(T, (0, .77, .35), .035, .13, 5, m='t')
def u_sp23a_v23(k):                                                     # Sichelwagen: Zweispänner im Joch, Kasten mit hoher Brüstung, Lenker im Schuppenpanzer, lange Klingen an den Naben und unter der Deichsel
    X, Zw = .17, -.5
    for i, (x, z) in enumerate(((.075, .19), (-.075, .19), (.075, -.19), (-.075, -.19))):
        with k.part(f'leg{i}', (X + x, .36, z + .2)): [(k.rod(c, (dx, .03, 0), (dx, -.17, 0), .046, 4, .66), k.rod(tint(c, .85), (dx, -.16, 0), (dx, -.36, 0), .032, 4, .9)) for dx, c in ((0, 0xe8e0d0), (-2 * X, 0x8a5a34))]
    with k.at((0, 0, .2)): gaul(k, 0xe8e0d0, 0x5a4a3e, X); gaul(k, 0x8a5a34, 0x2a1d16, -X)
    k.rod(HOL23, (0, .32, Zw + .2), (0, .58, .55), .022, 4); k.box(HOL23, (0, .57, .52), (.6, .04, .05), b=0)
    with k.at((0, 0, Zw)):
        k.box(HOL23, (0, .25, 0), (.56, .045, .42), b=0); k.box(T, (0, .29, .2), (.56, .36, .035), b=0, m='t'); k.box(GEL, (0, .64, .2), (.6, .03, .06), b=0); [(k.box(T, (q * .27, .29, .04), (.03, .28, .3), b=0, m='t'), k.box(GEL, (q * .27, .56, .04), (.045, .025, .32), b=0)) for q in (1, -1)]; [k.box(WEIS, (x, .43, .22), (.07, .07, .008), (0, 0, PI / 4), b=0) for x in (-.16, 0, .16)]
        stehend(k, (0, .285, -.06), lambda k: (P.rock23(k, SAF, T, 1.02, GEL, False), P.schuppen23(k, 1.05)), lambda k: P.helm23(k, BRO, T), SAF); [k.rod(LED23, (q * .1, .58, .08), (q * X, .62, 1.0), .006, 3) for q in (1, -1)]
    for i, q in enumerate((1, -1)):                                     # Räder mit Klingen, die sich mitdrehen
        with k.part(f'wheel{i}', (q * .34, .25, Zw)):
            n = 10; R = [(0, math.sin(a) * .25, math.cos(a) * .25) for a in [j / n * TAU for j in range(n)]]; [k.beam(0x5a3a24, R[j], R[(j + 1) % n], .045, .035, 0) for j in range(n)]; [k.beam(GEL, (0, 0, 0), (0, R[j][1] * .92, R[j][2] * .92), .025, .022, 0) for j in range(0, n, 2)]; k.cyl(BRO, (-.05, 0, 0), .05, .11, 6, 1, (0, 0, -PI / 2))
        [two(k, [(q * .39, .25 + .02 * e, Zw - .03 * e), (q * .39, .25 - .02 * e, Zw + .03 * e), (q * .54, .25 + .02 * e, Zw + .05 * e), (q * .76, .25 + .075 * e, Zw + .02 * e), (q * .56, .25 + .055 * e, Zw)], [(0, 1, 2, 3, 4)], 0xdfe4e9) for e in (1, -1)]      # Klingen fest an der Achse
    k.rod(HOL23, (-.34, .25, Zw), (.34, .25, Zw), .02, 4)
    arms(k, lambda k: P.speer23(k, arm(k, 1, SAF, 'v', skin=H23), .95), lambda k: arm(k, -1, SAF, 'v', skin=H23, E=(-.03, -.08, .04), H=(.01, -.09, .14)), .285, Zw - .06)
ALL['u_sp23a_v23'] = U(sparsam(u_sp23a_v23, [G23, globals()]))
def kamelross(k): h = kamel(k, 0xcaa066); decke(k, [(-.2, .11), (.16, .12)], .38, T, GEL, ROT23); [k.box(ROT23 if q > 0 else BLA, (q * .165, .46, -.17), (.05, .13, .13), b=0) for q in (1, -1)]; k.box(T, (0, .72, -.02), (.19, .035, .2), b=0, m='t'); two(k, [(-.055, .84, .5), (.055, .84, .5), (.05, .78, .55), (-.05, .78, .55)], [(0, 1, 2, 3)], ROT23); return h
n23('sp23b', 'rider', {'*': 'rider'}, ross=kamelross, rumpf=lambda k: (P.rock23(k, KREM, T, 1.02, ROT23, False), strap(k, 1, LED23, .026)), arm=a_(KREM, zier=stulpe(ROT23)), kopf=lambda k: P.baschlyk(k, WEIS, T), speer=lambda k, H: P.speer23(k, H, 1.3, GEL, 1.25), schild=lambda k, p, ry: P.taka(k, p, ry, .12, ROT23), ruecken=lambda k: P.umhang23(k, SAF, .22), sitz=(KREM, LED23))
