# Eigene Truppen und Spezialeinheiten von Volk 41 Saporoger Kosaken (Gruppe v41), nach dem Muster von eigen.py: xbow Jäger der Steppe · musk Registerkosak · guard Leibwache des Hetmans · skirm Flussläufer ·
# gren Bootsstürmer · cuir Panzerreiter der Starschyna · u_sp41a Saporoger (Säbel rechts, Pistole links) · u_sp41b Plastun (Schilf und Gras an Mütze und Umhang) · u_sp41b_v41_1 derselbe Plastun liegend im Anschlag
from eigen import *
import volk_kosaken as P
from volk_kosaken import V41 as v, H41, HA41, LEI, ROT, GELB, BLAU, GRU, LED, LED2_, HOL, HOL2, SCHW, GRAU, FELLW, STAHL, EISEN, KUPF, G41
from neuvolk import sparsam
from schlank import stange, kiste, schlauch
ALL = {}
def n41(einheit, rolle, von=None, **feld): ALL[f'u_{einheit}_v41'] = U(sparsam(figur(Neu(v, von, **feld), rolle), [G41, globals()]))
SCHILF, SCHILF2, BRAUN = 0x6f8f3e, 0xb9a552, 0x7a5638
def halme(k, p, n=5, h=.12, s=.05, C=(SCHILF, SCHILF2, 0x86a84a), neig=(0, 0)):
    """Büschel aus Schilfblättern ab p"""
    for i in range(n): a = i * 2.4; x, z = math.sin(a) * s, math.cos(a) * s; two(k, [(p[0] + x * .3 - .008, p[1], p[2] + z * .3), (p[0] + x * .3 + .008, p[1], p[2] + z * .3 + .004), (p[0] + x + neig[0], p[1] + h * (.75 + .25 * (i % 3) / 2), p[2] + z + neig[1])], [(0, 1, 2)], C[i % len(C)])
def lockenhut(k, c=FELLW): P.hochmuetze(k, c, ROT, .76, feder=T)
def pelzkragen41(k, c): lat(k, [(.135, .352), (.128, .4), (.07, .442)], c, 8, ph=PI / 8, s=(1, 1, .86), cap=False, jit=.1)
n41('xbow', 'xbow', None, rumpf=lambda k: (P.schupan(k, T, FELLW, LED, 1.03), pelzkragen41(k, BRAUN), beutel(k, LED)), kopf=lambda k: P.fellmuetze(k, BRAUN, T, .67, l=1.3), ruecken=lambda k: P.koecher41(k, 4), arm=a_(T, zier=stulpe(LED)))
n41('musk', 'musk', None, rumpf=lambda k: (P.schupan(k, T, GELB, ROT, 1.05, enden=2, schnur=0), strap(k, 1, LEI, .028, f=1.06), P.patronen(k, 4, 1.06)), kopf=lambda k: P.fellmuetze(k, SCHW, T, .69, l=1.2), arm=a_(T, zier=stulpe(GELB)), gewehr=dict(L=.86, r=.015, lunte=True, stock=0x4a2c1a), ruecken=lambda k: P.ueberrock(k, T, ROT, 1.05))
n41('guard', 'musk', {'bein': 'sword_1'}, rumpf=lambda k: (P.schupan(k, T, GELB, GELB, 1.06, enden=2), strap(k, 1, LEI, .026, f=1.08)), kopf=lambda k: P.g41(k), ruecken=lambda k: P.ueberrock(k, ROT, GELB, 1.07, .28), arm=a_(T, zier=stulpe(GELB)), gewehr=dict(L=.72, r=.017, bay=True, stock=0x3a2a1e))
n41('skirm', 'skirm', None, rumpf=lambda k: (P.weste(k, 1., LED), strap(k, 1, LED, .026), horn_(k), beutel(k, LED)), arm=a_(LEI, None, 1.06, stulpe(LED, 1.08)), kopf=lambda k: P.schopf(k, 0x4a2c1a), gewehr=dict(L=.92, r=.012, stock=HOL2), ruecken=lambda k: (deckenrolle(k, SCHILF), halme(k, (0, .38, -.13), 4, .14, .05)))
n41('gren', 'gren', None, bombe=lambda k, H: brandkrug(k, H, 0x8a5a3a, ROT, 1.12), rumpf=lambda k: (P.weste(k, 1.08, ROT), strap(k, -1, LED, .03, f=1.1), P.guertelpistole(k, 1.1), tasche(k, LED, -1)), kopf=lambda k: P.schopf(k, 0xb5652e), arm=a_(LEI, None, 1.1, stulpe(ROT, 1.12)))
n41('cuir', 'knight', {'*': 'knight'}, rumpf=lambda k: (P.schupan(k, T, GELB, ROT, 1.05), SP.panzer(k, STAHL, 1.07)), kopf=lambda k: P.pickelhaube(k, STAHL, GELB, ROT), schild=NIX, lanze=lambda k, H: P.szabla(k, H, 1.35), ruecken=lambda k: cape(k, 0x8a8d92, 'v', .27, .125, flare=1.4), ross=lambda k: P.ross41(k, 0x2e211b, 0x120e0c, GELB, True, blesse=0xf2eadc), arm=a_(T, zier=stulpe(STAHL)))
# ---------- Spezialeinheiten ----------
def pist(k, p, ry): P.pistole(k, (p[0] + .035, p[1] + .005, p[2] - .035), .24, (-.12, .1, 0))
n41('sp41a', 'sword', {'*': 'sword_1'}, schild=pist, klinge=lambda k, H: P.szabla(k, H, 1.28), rumpf=lambda k: (P.weste(k, 1.06, ROT), P.guertelpistole(k, 1.06), strap(k, 1, GELB, .022, f=1.08)), kopf=lambda k: P.schopf(k, 0x1c1512), arm=a_(LEI, None, 1.12, stulpe(ROT, 1.12, .45, .7)), bein=P.bn(T, ROT, 1.12), ruecken=lambda k: P.ueberrock(k, T, GELB, 1.09, .3))
def laubmuetze(k): P.fellmuetze(k, SCHILF, 0x5c7a3a, .63, .98, l=1.1, quaste=None); halme(k, (.03, .6, -.02), 6, .15, .07)
def schilfmantel(k):
    """Umhang aus Schilf und Gras über dem Rücken"""
    cape(k, 0x5c7a3a, 'v', .3, .125, flare=1.3)
    for j, y in enumerate((.39, .29, .2)): [two(k, [(x - .02, y, -.085 - .035 * j), (x + .02, y, -.085 - .035 * j), (x * 1.25, y - .13, -.14 - .036 * j)], [(0, 1, 2)], (SCHILF2, SCHILF, 0x86a84a)[(i + j) % 3]) for i, x in enumerate((-.1, -.035, .035, .1))]
n41('sp41b', 'musk', {'*': 'skirm'}, rumpf=lambda k: (P.schupan(k, T, None, LED, 1.02), horn_(k), beutel(k, LED)), kopf=laubmuetze, ruecken=schilfmantel, gewehr=dict(L=.94, r=.012, stock=HOL2), arm=a_(T, zier=stulpe(LED)))
def liegend(k):
    """Plastun auf dem Bauch: Büchse auf der Astgabel, Schilfmantel über dem Rücken. Die Arme drehen um die Fäuste an der Waffe: Hebt das Spiel die Arme zum Laden, stützt er sich auf die Ellbogen, die Büchse bleibt liegen"""
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .055, .07, -.12)): stange(k, GRU, (0, .0, .02), (s * .035, -.005, -.12), .06, 6, .9, anfang=True, ende=True); stange(k, LED2_, (s * .035, -.01, -.11), (s * .055, -.022, -.235), .036, 5, .9, ende=True); kiste(k, LED2_, (s * .058, -.055, -.245), (.05, .05, .07), (0, s * .5, 0), ohne=())
    loft(k, T, [(0, .07, -.17, .115, .062), (0, .075, -.08, .102, .06), (0, .085, .03, .105, .066), (0, .1, .13, .108, .07), (0, .115, .18, .06, .05)], 8, 't'); lat(k, [(.107, -.02), (.107, .025)], LED, 8, (0, .078, -.075), PI / 8, rx=PI / 2, s=(1, 1, .64), cap=False)
    # Mantel aus Schilf liegt flach über Rücken und Hüfte, Seiten in Spielerfarbe bleiben frei
    two(k, [(-.075, .152, .15), (.075, .152, .15), (.1, .147, .0), (.095, .14, -.12), (0, .15, -.17), (-.095, .14, -.12), (-.1, .147, .0)], [(0, 1, 2, 6), (6, 2, 3, 4, 5)], 0x5c7a3a)
    for j, z in enumerate((.13, .04, -.05)): [two(k, [(x - .018, .158 - .004 * j, z), (x + .018, .158 - .004 * j, z), (x * 1.3, .172 - .008 * j, z - .13)], [(0, 1, 2)], (SCHILF2, SCHILF, 0x86a84a)[(i + j) % 3]) for i, x in enumerate((-.065, 0, .065))]
    with k.at((0, -.358, .2)): P.kopf41(k, HA41, True, 1.1); lat(k, [(.098, .54), (.108, .555), (.095, .588), (.05, .612), (0, .615)], [SCHILF, SCHILF, 0x5c7a3a, 0x5c7a3a], 8, (0, 0, -.004), PI / 8, jit=.12)
    halme(k, (0, .235, .16), 5, .045, .1, neig=(0, -.05)); halme(k, (-.2, 0, .3), 5, .2, .07); halme(k, (.22, 0, .12), 4, .15, .06)
    musket(k, (.075, .15, .3), L=.66, r=.012, stock=HOL2, metal=EISEN); [k.rod(HOL2, (.075 + q * .045, 0, .71), (.075 - q * .018, .175, .7), .008, 4) for q in (1, -1)]
    [stange(k, T, (s * .1, .115, .13), e, .042, 5, .9, m='t', anfang=True, ende=True) for s, e in ((1, (.15, .06, .19)), (-1, (-.13, .055, .24)))]
    with k.part('armR', (.078, .15, .285)): stange(k, T, (.07, -.075, -.1), (.02, -.02, -.02), .036, 5, .85, m='t', anfang=True, ende=True); k.ball(H41, (0, 0, 0), .032, 0)
    with k.part('armL', (.072, .15, .46)): stange(k, T, (-.17, -.085, -.2), (-.06, -.03, -.07), .036, 5, .85, m='t', anfang=True, ende=True); stange(k, H41, (-.06, -.03, -.07), (0, -.01, 0), .028, 5); k.ball(H41, (0, -.002, 0), .034, 0)
ALL['u_sp41b_v41_1'] = U(sparsam(liegend, [G41, globals()]))
