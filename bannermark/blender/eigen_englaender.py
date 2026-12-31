# Eigene Truppen und Spezialeinheiten von Volk 29 Engländer, Gruppe v29, nach dem Muster von eigen_schweiz.py: xbow Schiffsarmbruster · musk Musketier der Bürgerwehr · guard Leibgardist im Faltenrock mit Rose ·
# skirm Wildhüter mit Büchse · gren Grenadier mit hoher Mütze · cuir Eisenreiter im Kürass mit Krebsschwanzhelm · u_sp29a Hippenträger · u_sp29b Rotrock (Rock in Spielerfarbe, Rot nur als Aufschläge, Kragen und Schoßfutter)
from eigen import *
import volk_englaender as M29
from volk_englaender import *
from volk_englaender import V29 as v, G29
from sea import tricorn, buttons
ALL = {}
def n29(einheit, rolle, von=None, bau=figur, **feld): ALL[f'u_{einheit}_v29'] = U(sparsam(bau(Neu(v, von, **feld), rolle), [G29, globals()]))
ROCK = 0xb42e2a
def kreuzriemen(k, z=.0): [strap(k, s, WE, .026, .405, .235, .004 + z) for s in (1, -1)]; k.box(GO, (0, .32, .098 + z), (.026, .026, .008), b=0)
def rock_(k, c=T, auf=ROCK, w=1.04):
    """Soldatenrock: lange zurückgeschlagene Schöße, Aufschläge und Knöpfe"""
    wams(k, c, None, c, w, WE); lat(k, [(.15 * w, .07), (.128 * w, .16), (.1 * w, .24)], c, 8, s=(1, 1, .86), cap=False, m=mt(c)); [k.add([(s * .012, .262, .084 * w), (s * .044, .262, .08 * w), (s * .052, .405, .066 * w), (s * .02, .41, .072 * w)], [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], auf, mt(auf), jit=0) for s in (1, -1)]; [k.add([(s * .035, .068, .128 * w), (s * .1, .068, .1 * w), (s * .062, .175, .1 * w)], [(0, 1, 2) if s > 0 else (2, 1, 0)], auf, mt(auf), jit=0) for s in (1, -1)]; k.add([(-.012, .262, .085), (.012, .262, .085), (.018, .41, .076), (-.018, .41, .076)], [(0, 1, 2, 3)], WE, jit=0); lat(k, [(.082 * w, .405), (.06, .452)], auf, 8, s=(1, 1, .84), cap=False)
def mitra(k, c=T):
    """Hohe Grenadiermütze mit Stirnschild und Rose"""
    kopf29(k); lat(k, [(.097, .545), (.098, .59), (.05, .72), (0, .8)], [ROCK, T, T], 7, (0, 0, -.012), cap=False); two(k, [(-.09, .55, .078), (.09, .55, .078), (.075, .69, .062), (0, .83, .03), (-.075, .69, .062)], [(0, 1, 2, 3, 4)], c, mt(c)); rose_(k, .665, .088, .042); k.ball(WE, (0, .81, .0), .022, 0)
def krebs(k, c=STA, band=T):
    """Reiterhelm mit Nackengeschiebe und Gesichtsbügeln"""
    schaller29(k, c, band); [lat(k, [(.1 + i * .008, .5 - i * .026), (.098 + i * .008, .53 - i * .026)], tint(c, .95 - .08 * i), 6, (0, 0, -.03), cap=False) for i in range(1)]; two(k, [(-.085, .53, -.06), (.085, .53, -.06), (.07, .45, -.14), (-.07, .45, -.14)], [(0, 1, 2, 3)], tint(c, .85)); [k.rod(STA2, (x, .57, .105), (x, .46, .092), .006, 3) for x in (-.04, 0, .04)]; k.box(c, (0, .575, .11), (.15, .012, .05), b=0)
n29('xbow', 'xbow', None, rumpf=lambda k: (jack(k, T, 1.03, WE, SW), kettensaum(k), koecher27(k, 3)), kopf=lambda k: schaller29(k, STA2, WE), arm=a_(WE, zier=stulpe(T)), bein=bn(T, SW, 1., WE))
n29('musk', 'musk', None, rumpf=lambda k: (wams(k, T, None, T, 1.05, LE), kragen(k, WE, .13, .385, .45, 8), strap(k, 1, LE, .036), [lat(k, [(.014, 0), (.014, .05)], EIB, 5, (x, .3 + x * .7, .1), cap=WE) for x in (-.05, -.015, .02, .055)], schwert29(k)), arm=a_(SEN, None, 1.04, stulpe(WE, 1.08)), kopf=lambda k: (kopf29(k, HA29, .05), krempe(k, .56, .165, SW, T, .1, .088, None, 9, .02), federn(k, (T, WE), .59, .08, .15)), bein=bn(RO, LE, 1.05, SW), gewehr=dict(L=.86, r=.0165, lunte=True, stock=EIB))
n29('guard', 'musk', None, rumpf=lambda k: (rock29(k, T, GO, 1.07, SW), rose_(k, .335, .092, .042), k.box(GO, (0, .245, .096), (.05, .035, .012), b=0)), arm=a_(T, None, 1.06, stulpe(GO, 1.1)), kopf=lambda k: g29(k), bein=bn(WE, SW, 1.08, T), gewehr=dict(L=.78, r=.014, stock=BRN, bay=True))
n29('skirm', 'skirm', None, rumpf=lambda k: (kittel(k, T, .99, LE, GRN), kragen(k, GRN, .145, .345, .445, 8, WE), horn_(k)), arm=a_(T, zier=stulpe(LE)), kopf=lambda k: gugel29(k, GRN, T), bein=bn(GRN, LE, 1., CR), ruecken=lambda k: (deckenrolle29(k), k.ball(0xb98a5a, (-.115, .16, -.08), (.03, .07, .03), 0)))
n29('gren', 'gren', None, rumpf=lambda k: (rock_(k), strap(k, 1, WE, .036), tasche(k, SW, -1)), kopf=mitra, arm=a_(T, None, 1.05, stulpe(ROCK, 1.15)), bein=bn(WE, SW, 1.04, SW))
n29('cuir', 'knight', {'*': 'knight'}, rumpf=lambda k: (rock29(k, T, SEN, 1.05, SW), harnisch(k, STA, 1.09, False, False, None), strap(k, 1, T, .05, .4, .235, .03)), kopf=krebs, arm=a_(SEN, None, 1.05, stulpe(STA, 1.1)), schild=NIX, lanze=lambda k, H: swordw(k, H, .5, .036, KL, GO, .5), ruecken=lambda k: None, ross=lambda k: ross29(k, 0x2a2220, 0x15100e, True), sitz=(SEN, SW))
# ---------- Spezialeinheiten ----------
n29('sp29a', 'spear', {'*': 'spear_1'}, zwei, speer=lambda k, H: hippe(k, H, 1.16, 1.6, -.26, .13), rumpf=lambda k: (jack(k, T, 1.07, T, LE), kettensaum(k, STA2, 1.07), schulter(k, STA, (.066, .042, .07)), rose_(k, .34, .096, .045), schwert29(k)), kopf=lambda k: (kesselhut(k, STA, T, .165), kragen(k, STA2, .118, .385, .455, 8)), arm=a_(CR, None, 1.07, stulpe(STA, 1.12)), bein=bn(WE, LE, 1.08, T))
n29('sp29b', 'musk', None, rumpf=lambda k: (rock_(k, T, ROCK, 1.05), kreuzriemen(k), tasche(k, SW, -1)), kopf=lambda k: (kopf29(k), tricorn(k, .553, SW, WE), k.ball(T, (.09, .6, .06), .026, 0, m='t'), k.rod(HA29, (0, .5, -.08), (0, .4, -.1), .016, 4)), arm=a_(T, None, 1.05, stulpe(ROCK, 1.2)), bein=bn(WE, SW, 1.05, SW), ruecken=lambda k: (k.box(LE, (0, .3, -.12), (.15, .13, .07), b=0), k.rod(CR, (-.09, .39, -.12), (.09, .39, -.12), .03, 6)), gewehr=dict(L=.86, r=.0145, stock=BRN, bay=True))
