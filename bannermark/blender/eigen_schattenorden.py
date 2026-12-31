# Eigene Truppen und Spezialeinheiten von Volk 47 Schattenorden (Gruppe v47): xbow Doppelarmbruster · musk Nachtschütze · guard Klingenwache · skirm Rabenschütze · gren Rauchwerfer · cuir Schwarzer Lanzer ohne Lanze (Langschwert) ·
# u_sp47a Dieb (praller Sack auf dem Rücken, Seil mit Wurfhaken am Gürtel, kurzer Dolch) · u_sp47b Schattenmagier (langer Mantel, Stab mit dunkler Kugel im Klingenring, nach vorn gehalten)
from eigen import *
import volk_schattenorden as P
from volk_schattenorden import V47 as v, G47, SCHW, SCHW2, SCHW3, SAUM, VIO, VIO2, NACHT, HELL, SIL, SIL2, LED, LED2, HO, HO2, JUTE, SEIL, AR, bn, KZ
from neuvolk import sparsam
from schlank import stange, kiste, schlauch, perle, rohr
ALL = {}
def n47(einheit, rolle, von=None, **feld): ALL[f'u_{einheit}_v47'] = U(sparsam(figur(Neu(v, von, **feld), rolle), [G47, globals()]))
def federkragen(k, c=SCHW, c2=SAUM, n=9):
    """Kragen aus Rabenfedern"""
    for i in range(n): a = (i + .5) / n * TAU; x, z = math.sin(a), math.cos(a) * .88; b = .05; q = lambda r, e, y: (x * r + z * e * b, y, z * r - x * e * b); k.add([q(.07, -.7, .452), q(.07, .7, .452), q(.15, .8, .385), q(.172, 0, .335), q(.15, -.8, .385)], [(0, 4, 3, 2, 1), (0, 1, 2, 3, 4)], c if i % 2 else tint(c, 1.3), mt(c), jit=.03)
n47('xbow', 'xbow', None, rumpf=lambda k: (P.wams47(k, SCHW2, T, 1.03, LED2, True), P.halstuch47(k, T, .1)), arm=AR(SCHW2, SCHW, T), kopf=KZ(T, HELL, None, .5), armbrust=lambda k, H: P.armbrust47(k, H, 1.05, True), ruecken=lambda k: P.umhang47(k, SCHW, .22, .11))
n47('musk', 'musk', None, rumpf=lambda k: (P.wams47(k, SCHW2, T, 1.05, LED2, True, SAUM), P.halstuch47(k, T, .24), strap(k, 1, LED, .03, f=1.05)), arm=AR(T, SCHW, SCHW3, 1.03), kopf=KZ(SCHW, HELL, SCHW3, 1.), gewehr=dict(L=.9, r=.0145, stock=HO2, metal=0x7a8090, brass=SAUM), ruecken=lambda k: (deckenrolle(k, SCHW3), P.umhang47(k, SCHW, .2, .1, SAUM)))
n47('guard', 'musk', None, rumpf=lambda k: (P.wams47(k, SCHW, SCHW2, 1.06, LED2, True), P.spitzen47(k, T, 6, 1.07, l=.165, saum=SAUM), P.brust47(k, SCHW3, 1.07), P.schulterstueck(k, SIL, 1, 1.06), P.schulterstueck(k, SIL, -1, 1.06)), arm=AR(T, SCHW, SIL2, 1.06), kopf=lambda k: P.rabenhelm(k, SIL2, SCHW, SIL, T), gewehr=dict(L=.76, r=.017, stock=HO2, metal=SIL2, brass=SAUM, bay=True), ruecken=lambda k: P.umhang47(k, T, .33, .135, SAUM))
n47('skirm', 'skirm', None, rumpf=lambda k: (P.wams47(k, SCHW2, T, 1.), federkragen(k, SCHW, SAUM, 7), P.seilrolle(k)), kopf=KZ(SCHW2, HELL, T, .8), arm=AR(T, LED2, SCHW), gewehr=dict(L=.8, r=.013, stock=HO, metal=0x7a8090, brass=SIL2), ruecken=lambda k: P.umhang47(k, T, .25, .12))
n47('gren', 'gren', None, bombe=lambda k, H: P.rauchkugel(k, H, 1.25), rumpf=lambda k: (P.wams47(k, SCHW2, T, 1.06, LED2, False, SAUM), P.halstuch47(k, T, .2), strap(k, 1, LED, .036, f=1.03), [perle(k, VIO2, (x, y, .112), .02, 'g') for x, y in ((.05, .345), (0, .3), (-.05, .255))]), arm=AR(SCHW2, LED, T, 1.05), kopf=lambda k: (P.tuchkopf(k, T, SCHW, SCHW)), ruecken=lambda k: ruecklast(k, LED, (.15, .13, .065), .23))
n47('cuir', 'knight', {'*': 'knight'}, rumpf=lambda k: (P.wams47(k, SCHW, T, 1.04), P.brust47(k, SCHW3, 1.09, SIL), P.halstuch47(k, T, .3), P.schulterstueck(k, SIL, 1, 1.05), P.schulterstueck(k, SIL, -1, 1.05)), kopf=KZ(SCHW, HELL, SIL2, 1.4, 1.05), schild=NIX, arm=a_(SCHW2, SCHW, 1.05, stulpe(SIL, 1.16, .1, .85)), lanze=lambda k, H: P.klinge47(k, H, .66, .38), ruecken=lambda k: P.umhang47(k, SCHW, .3, .135, SAUM), ross=lambda k: P.ross47(k, 0x2e2a3a, 0x18151f, True, SCHW), sitz=(SCHW2, SCHW))
# ---------- Spezialeinheiten ----------
def diebesgut(k):
    """Praller Sack auf dem Rücken: Jute, Flicken in Spielerfarbe, zugebundener Hals, aus dem ein goldener Kelch und Münzen schauen"""
    k.st.append(k.st[-1] @ Matrix.Translation((.02, .13, -.215)) @ Matrix.Rotation(-.16, 4, 'X') @ Matrix.Rotation(-.14, 4, 'Z')); lat(k, [(.05, 0), (.13, .05), (.155, .15), (.125, .26), (.055, .33), (.045, .355), (.09, .4)], [JUTE, JUTE, tint(JUTE, 1.08), JUTE, SEIL, tint(JUTE, 1.1)], 9, cap=False, jit=.06); k.add([(math.sin(i / 9 * TAU) * .082, .385, math.cos(i / 9 * TAU) * .082) for i in range(9)], [tuple(range(9))], 0x6a5030, jit=0)
    [perle(k, GOLD, p, r) for p, r in (((.035, .395, .03), .026), ((-.03, .392, .035), .024), ((-.035, .398, -.025), .026))]; lat(k, [(.03, .38), (.014, .41), (.014, .435), (.036, .455), (.04, .49)], GOLD, 7, (.022, 0, -.02), cap=0x8a6a24)
    q = lambda e, y, r: (math.sin(PI + e * .28) * r * .981, y, math.cos(PI + e * .28) * r * .981); two(k, [q(1, .055, .136), q(-1, .055, .136), q(-1, .147, .159), q(1, .147, .159)], [(0, 1, 2, 3)], T, 't'); k.st.pop()
    [k.rod(LED2, (s * .07, .425, .03), (s * .06, .4, -.12), .014, 4) for s in (1, -1)]; [k.rod(LED2, (s * .07, .425, .03), (s * .1, .28, .06), .014, 4) for s in (1, -1)]
def wurfhaken(k, p=(-.13, .13, .055)):
    x, y, z = p; k.rod(SIL2, (x, y, z), (x, y - .07, z), .009, 4); [k.tube(SIL2, [(x, y - .07, z), (x + math.sin(a) * .035, y - .075, z + math.cos(a) * .035), (x + math.sin(a) * .045, y - .04, z + math.cos(a) * .045)], [.009, .008, .002], 3) for a in (.3, 2.4, 4.5)]
def diebrumpf(k): P.wams47(k, T, T, 1.02, LED2, False, SAUM); P.seilrolle(k, (-.112, .2, .0), .06); wurfhaken(k); kiste(k, LED, (.112, .15, .045), (.045, .06, .06), ohne=()); perle(k, GOLD, (.115, .215, .045), .02)
n47('sp47a', 'sword', None, rumpf=diebrumpf, kopf=lambda k: P.diebeskopf(k), klinge=lambda k, H: P.dolch(k, H, .28, .7, .05), schild=NIX, arm=lambda k: dict(c=SCHW2, faust=LED2, w=.98, zier=stulpe(SCHW3, 1.14, .3, .8), haut=None), bein=bn(SCHW2, LED2, .95, SCHW3), ruecken=diebesgut)
def schattenstab(k, H):
    """Schwarzer Stab, nach vorn geneigt; dunkle Kugel, gehalten von drei Silberklingen, ringsum ein glimmender Ring"""
    k.st.append(k.st[-1] @ Matrix.Translation(H) @ Matrix.Rotation(.3, 4, 'X')); k.rod(HO2, (0, -.27, 0), (0, .46, 0), .0165, 5); [k.rod(SIL2, (0, y, 0), (0, y + .025, 0), .023, 5) for y in (.03, .4)]; Y = .565
    for i in range(3): a = i / 3 * TAU + .5; q = lambda r, y, w=0: (math.sin(a + w) * r, y, math.cos(a + w) * r); two(k, [q(.018, .44, -.6), q(.018, .44, .6), q(.1, .545, .16), q(.075, .69), q(.1, .545, -.16)], [(0, 1, 2, 4), (4, 2, 3)], SIL)
    k.ball(0x35206a, (0, Y, 0), .073, 1, jit=.12); n = 10; W = lambda i, r, h: (math.cos(i / n * TAU) * r, Y + h + .035 * math.sin(i / n * TAU), math.sin(i / n * TAU) * r); two(k, [W(i, .108, 0) for i in range(n)] + [W(i, .138, .006) for i in range(n)], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], VIO2, 'g')
    two(k, [(0, .4, -.02), (0, .35, -.02), (.02, .19, -.15), (0, .27, -.17)], [(0, 1, 2, 3)], T, 't'); two(k, [(0, .39, -.02), (0, .35, -.02), (-.03, .14, -.1), (-.03, .2, -.13)], [(0, 1, 2, 3)], T, 't'); k.st.pop()
def schattenhand(k, H):
    """Rauchwirbel über der linken Hand"""
    x, y, z = H; [k.ball(c, (x + a, y + b, z + d), r, 0, .15) for a, b, d, r, c in ((0, .05, .025, .046, 0x4a3a78), (.02, .1, .035, .034, 0x6a4fa6), (-.01, .148, .03, .022, 0x9a78dc))]
def magierrumpf(k):
    P.wams47(k, SCHW, SCHW, 1.08, LED2, True, None); k.add([(-.085, .05, .134), (.085, .05, .134), (.045, .235, .094), (-.045, .235, .094)], [(0, 1, 2, 3)], T, 't', jit=.02); k.add([(-.045, .24, .088), (.045, .24, .088), (.03, .42, .083), (-.03, .42, .083)], [(0, 1, 2, 3)], T, 't', jit=.02)
    for s in (1, -1): two(k, [(s * .085, .048, .136), (s * .105, .048, .13), (s * .058, .235, .092), (s * .045, .235, .097)], [(0, 1, 2, 3)], SAUM)
    lat(k, [(.166, .048), (.163, .072)], SAUM, 10, s=(1, 1, .84), cap=False); P.halstuch47(k, T, .4, 1, 1.05); federkragen(k, SCHW2, SAUM, 9); [perle(k, VIO2, (x, .222, .098), .014, 'g') for x in (-.05, 0, .05)]
n47('sp47b', 'healer', None, rumpf=magierrumpf, kopf=KZ(SCHW, HELL, None, 1.7, 1.08, 1.5), stab=schattenstab, linke=schattenhand, arm=lambda k: dict(c=SCHW2, faust=SCHW3, w=1.12, zier=stulpe(T, 1.3, .0, .55), haut=None), bein=bn(SCHW, SCHW2), ruecken=lambda k: P.umhang47(k, SCHW, .35, .145, SAUM))
