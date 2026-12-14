# Kaiser- und Dampfzeit in der Tracht jedes Volkes: Gardist, Repetierschütze, Kürassier. Grundlage sind die Trachten aus volk_*.py (Rumpf, Arme, Beine, Reittier),
# dazu kommt, woran man die Truppe bei jedem Volk erkennt: Gardist = hohe Kopfbedeckung, gekreuzte Riemen, Bajonett · Repetierschütze = Messingkasten am Gewehr, Patronengurt, Rolle auf dem Rücken · Kürassier = blanker Panzer, Säbel, Haarschweif
from tracht import *
from late import repeater, BRASS
import volk_a as A, volk_b as B, volk_c as O
VOLK = [A.V0, A.V1, A.V2, A.V3_, B.V4, B.V5, B.V6, A.V7, B.V8, B.V9, O.V10, O.V11, O.V12, O.V13]; SW = 0x2a1d16
def hoch(k, P, C, n=9, **kw): glocke(k, P, C, n, -.006, **kw)
def kopfhaar(k, haut, c=SW): head(k, haut, c, hairs=False); k.ball(c, (0, .5, -.032), (.082, .058, .06), 0, 0, (0, 0, 0))
def pelz(k, c, h=.83, w=1.): hoch(k, [(.1 * w, .535), (.12 * w, .565), (.125 * w, h - .16), (.112 * w, h - .055), (.07 * w, h), (0, h + .012)], c, jit=.1)
def schildchen(k, c, y=.6, w=.055, h=.085, z=.122): two(k, [(-w, y - h * .45, z), (w, y - h * .45, z), (w * .9, y + h * .3, z + .008), (0, y + h * .7, z + .008), (-w * .9, y + h * .3, z + .008)], [(0, 1, 2, 3, 4)], c, mt(c))
def feder3(k, C, h=.2, y=.6, z=.0, n=3, b=.05, w=.03): [two(k, [(x * .5, y, z), (x - w, y + H * .6, z - .02), (x * 1.5, y + H, z - .05), (x + w, y + H * .6, z - .02)], [(0, 1, 2, 3)], C[i % len(C)], mt(C[i % len(C)])) for i in range(n) for x, H in [((i - (n - 1) / 2) * b, h * (1 - .1 * abs(i - (n - 1) / 2)))]]
def kamm(k, c, y0=.6, h=.2, quer=False, w=.04, r=.14):
    """Hoher stehender Haarkamm, längs oder quer"""
    n = 7; P = [(math.cos(a), math.sin(a)) for a in [PI * i / n for i in range(n + 1)]]; O_ = [(p[0] * r, y0 + p[1] * h) for p in P]; I = [(p[0] * r * .55, y0 + p[1] * h * .3 - .02) for p in P]
    for i in range(n): q = [O_[i], O_[i + 1], I[i + 1], I[i]]; V = [(x, y, -w / 2) if quer else (-w / 2, y, x - .02) for x, y in q] + [(x, y, w / 2) if quer else (w / 2, y, x - .02) for x, y in q]; k.add(V, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 0, 4, 5)], c if i % 2 or c == T else mix(c, 0xf7f2e6, .25), mt(c), jit=.06)
# ---------- hohe Mützen der Garden, je Volk ----------
def g0(k): kopfhaar(k, SK, 0x6b4226); pelz(k, 0x4a382c); hoch(k, [(.085, .805), (.062, .846), (0, .856)], [T, T], 9); schildchen(k, GOLD); oakleaf(k, (0, .605, .136), .034, 0, 0x86b84a); k.tube(T, [(.11, .6, 0), (.15, .7, -.01), (.14, .8, -.01)], [.026, .036, .012], 5, 't')                           # Aldermark: Bärenfell mit Eichenblatt
def g1(k): kopfhaar(k, A.H1); hoch(k, [(.1, .545), (.106, .6), (.12, .78), (.07, .83), (0, .845)], [GOLD, 0xf6eedc, T, GOLD], 8); nackentuch(k, 0xf6eedc, .57, .16, .1, .14, .05); k.ball(0x2fa7a0, (0, .66, .112), .028, 0); feder3(k, (T, 0xf6eedc), .16, .8, -.01, 3, .045)      # Sonnharen: hohe Filzmütze mit Türkis
def g2(k): kopfhaar(k, SK, 0xc98a3a); pelz(k, 0xdfe5ea, .83, 1.02); hoch(k, [(.088, .805), (.066, .85), (0, .862)], [T, T], 9); lat(k, [(.127, .575), (.129, .612)], 0x7f8fa0, 9, (0, 0, -.006), cap=False); schildchen(k, 0xaab4be, .6); bart(k, 0xc98a3a, .06); two(k, [(.09, .6, -.06), (.16, .66, -.08), (.17, .78, -.1), (.1, .72, -.08)], [(0, 1, 2, 3)], T, 't')                              # Frostgard: weißes Eisbärenfell
def g3(k): kopfhaar(k, SK2); hoch(k, [(.1, .54), (.112, .57), (.108, .72), (.13, .8), (.06, .83), (0, .835)], [0xd07a3c, 0x3a343e, 0x3a343e, 0xe89a5a, 0x3a343e], 8); k.box(0xff8a3a, (0, .655, .106), (.05, .06, .014), b=0, m='g'); kamm(k, T, .8, .11, r=.1)                        # Glutmoor: hoher Lederhelm mit Glutfenster
def g4(k): kopfhaar(k, B.SKN4, 0x1c1512); hoch(k, [(.1, .535), (.118, .56), (.12, .655), (.1, .69), (0, .695)], 0x6b4a34, jit=.1); lat(k, [(.121, .585), (.122, .615)], T, 9, (0, 0, -.006), cap=False); feder3(k, (0xf5f0e2,), .24, .68, -.03, 1, 0, .026); two(k, [(-.02, .62, -.115), (.02, .62, -.115), (.03, .42, -.17), (-.03, .42, -.17)], [(0, 1, 2, 3)], 0x6b4a34); [zopf(k, 0x1c1512, (q * .085, .5, .0), .13, .02) for q in (1, -1)]      # Prärie: Otterfellmütze mit einer aufrechten Feder
def g5(k): kopfhaar(k, B.S5, 0x1c1512); lat(k, [(.094, .55), (.1, .6)], STRAW2, 9, (0, 0, -.004)); crown(k, .58, ((T, 't'), GOLD, 0x5f9a3e), 11, .24, .092, GOLD, 'v', .2)                              # Regenwald: hohe Federkrone
def g6(k): kopfhaar(k, B.S6, 0x1c1512); hoch(k, [(.1, .545), (.112, .6), (.11, .67), (.07, .7), (0, .705)], [GOLD, T, GOLD, GOLD], 8); k.ball(JADE, (0, .62, .112), .03, 0); fan(k, (0, .68, -.03), .04, .26, 9, 1.9, [(JADE, 'v'), (0x2f8f5a, 'v'), (T, 't')], -.12, .03)                                   # Stufenstädte: Federbusch in Jadegrün
def g7(k): kopfhaar(k, SK, 0x6b4226); hoch(k, [(.1, .545), (.104, .6), (.115, .78), (.118, .8), (0, .805)], [0xf4ecdc, 0x3f5878, 0x3f5878, GOLD, 0x3f5878], 9); k.box(0x1d1a1c, (0, .55, .1), (.13, .014, .06), (.35, 0, 0), b=0); schildchen(k, GOLD, .68, .045, .07, .116); busch(k, (0, .8, .06), .15, .038)                    # Sturmküste: hoher Tschako mit Pompon
def g8(k): B.kopf8(k, B.BRZ2, GOLD, busch=None); kamm(k, T, .63, .21, quer=True, w=.05, r=.17)                       # Römer: Helm mit hohem Querkamm
def g9(k): B.kopf9(k, B.BRZ, None); kamm(k, T, .64, .25, w=.05, r=.2); kamm(k, 0xf4ecdc, .64, .13, w=.056, r=.13)                       # Sparta: hoher Rosshaarkamm
def g10(k): O.kopf10(k, False); k.ball(0x1c1715, (0, .5, -.032), (.082, .058, .06), 0, 0, (0, 0, 0)); lat(k, [(.16, .54), (.1, .58)], 0x34323c, 8, (0, 0, -.004)); hoch(k, [(.092, .575), (.082, .74), (.05, .83), (0, .84)], [T, 0x34323c, 0x34323c], 8); two(k, [(0, .6, .1), (.1, .71, .1), (.15, .82, .09), (.075, .7, .11), (0, .65, .115), (-.075, .7, .11), (-.15, .82, .09), (-.1, .71, .1)], [(0, 1, 2, 3, 4), (0, 4, 5, 6, 7)], GOLD)      # Japan: hoher Lackhelm mit Geweihzier
def g11(k): O.kopf11(k, None); hoch(k, [(.104, .54), (.1, .6), (.066, .72), (.02, .81), (0, .83)], [T, O.BRONZE, O.BRONZE, GOLD], 8); lat(k, [(.11, .555), (.112, .58)], 0x8f3f7a, 8, (0, 0, -.006), cap=False); busch(k, (0, .8, -.01), .12, .05, 0xf2ead6); nackentuch(k, 0x8f3f7a, .56, .13, .1, .13, .04)        # Karthago: Spitzhelm mit Purpurtuch
def g12(k): O.kopf12(k, True); hoch(k, [(.1, .545), (.102, .6)], [GOLD, GOLD], 8, cap=False); hoch(k, [(.096, .59), (.104, .76), (.06, .82), (0, .825)], O.WT, 8); two(k, [(-.09, .79, -.03), (.09, .79, -.03), (.11, .62, -.15), (.1, .42, -.17), (-.1, .42, -.17), (-.11, .62, -.15)], [(0, 1, 2, 5), (5, 2, 3, 4)], O.WT); k.rod(GOLD, (0, .6, .1), (0, .74, .112), .015, 5); feder3(k, (T,), .15, .72, .1, 1, 0, .03)                  # Osmanen: hohe weiße Filzhaube der Garde
def g13(k): O.kopf13_(k, None, ring=False); O.fellband(k, 0xb98a52); crown(k, .575, (0x2c2a30, 0x4a4550, 0x2c2a30), 10, .2, .09, 0xb98a52, 'v', .3); busch(k, (0, .58, -.005), .2, .085, 0x3a3640, 6); feder3(k, (0x2c3a56, 0xf7f2e6, 0x2c3a56), .25, .66, -.03, 3, .04, .026)                    # Zulu: Straußenfedern mit Kranichfeder
GARDE = [g0, g1, g2, g3, g4, g5, g6, g7, g8, g9, g10, g11, g12, g13]
BLANK = [STL, GOLD, STL, 0xe89a5a, 0x9a6a42, 0x9a6a42, 0xe9dfc4, STL, 0xd9a84a, 0xd9a84a, 0x8a2f28, 0xd9a84a, STL, 0x9a6a42]        # Panzer der Kürassiere: Stahl, Bronze, Lack oder dickes Leder
RIEMEN = [CREAM, GOLD, CREAM, LEA2, CREAM, GOLD, GOLD, CREAM, LEA2, LEA2, GOLD, 0xf2ead6, GOLD, 0xf7f2e6]
def panzer(k, c, w=1.04): lat(k, [(.1 * w, .235), (.112 * w, .3), (.11 * w, .37), (.06, .418)], [c, c, tint(c, 1.08)], 8, ph=PI / 8, s=(1, 1, .86), cap=False); k.box(T, (0, .245, .098), (.05, .05, .012), b=0, m='t'); [k.ball(GOLD, (q * .052, .372, .084), .015, 0) for q in (1, -1)]; schulter(k, c, (.066, .046, .072), w)
def schweif(k, c=T, y=.62): k.tube(c, [(0, y + .04, -.05), (0, y + .07, -.13), (0, y - .06, -.2), (0, y - .24, -.18)], [.026, .046, .042, .012], 5, mt(c))
def pallasch(k, H): swordw(k, H, .56, .038, ang=.35)
BASIS = {'guard': ('musk', dict(rumpf='sword_1', bein='sword_1', arm='sword_1')), 'rep': ('skirm', dict(kopf='gunner')), 'cuir': ('knight', dict(kopf='rider_1', sitz='knight'))}
class Spaet(Volk):
    def __init__(s, v, u): s.v, s.u, s.nr, s.haut = v, u, v.nr, v.haut; s.flinte = repeater if u == 'rep' else None
    def __call__(s, feld, r, k, *a):
        u, v, c = s.u, s.v, RIEMEN[s.nr]
        if u == 'guard':
            if feld == 'kopf': return GARDE[s.nr](k)
            if feld == 'ruecken': k.box(LEA2, (0, .24, -.125), (.15, .14, .07), b=0); return k.rod(T, (-.1, .41, -.125), (.1, .41, -.125), .038, 6, m='t')
            if feld == 'gewehr': return dict(v('gewehr', 'musk', k) or {}, bay=True)
        if u == 'rep':
            if feld == 'gewehr': return {}
            if feld == 'ruecken': return k.rod(mix(RIEMEN[s.nr], LEA, .5), (-.105, .42, -.12), (.105, .42, -.12), .042, 6), [k.cyl(LEA2, (q * .07, .42, -.12), .046, .016, 6, 1, (0, 0, PI / 2)) for q in (1, -1)]
        if u == 'cuir':
            if feld == 'lanze': return pallasch(k, *a)
            if feld in ('schild', 'ruecken'): return None
        q = v(feld, BASIS[u][1].get(feld, BASIS[u][0]), k, *a)
        if feld == 'rumpf':
            if u == 'guard': [strap(k, e, c, .034, f=1.08, o=.004 + .002 * e) for e in (1, -1)]; k.ball(GOLD, (0, .318, .1), .02, 0); schulter(k, GOLD, (.058, .028, .062), 1.06)
            if u == 'rep': strap(k, -1, LEA, .048, f=1.05, o=.004); [k.box(BRASS, (x, y, .094), (.018, .034, .016), (0, 0, -.75), b=0) for x, y in ((.062, .378), (.036, .346), (.01, .314), (-.016, .282), (-.042, .25))]; tasche(k, LEA2, 1, .15)
            if u == 'cuir': panzer(k, BLANK[s.nr])
        if feld == 'kopf' and u == 'cuir': schweif(k)
        return q
ALL = {f'u_{u}_f{v.nr}': U(figur(Spaet(v, u), BASIS[u][0])) for v in VOLK for u in BASIS}
