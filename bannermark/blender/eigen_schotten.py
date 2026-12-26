# Eigene Truppen und Spezialeinheiten von Volk 25 Schotten, Gruppe v25, nach dem Muster von eigen_ming.py: xbow Burgschütze · musk Hakenbüchsner der Clans · guard Leibgarde mit Bärenfellmütze · skirm Heidejäger (Ghillie) ·
# gren Pulverkrugwerfer · cuir schwerer Lanzenreiter des Königs · u_sp25a Schiltron-Speerträger (langer Speer in beiden Händen) · u_sp25b Dudelsackspieler
from eigen import *
import volk_schotten as S25
import tracht as TR
from volk_schotten import V25 as v, SAF, LEI, KREM, WOL, GRU, BLA, SCHW, EIS, EIS2, LED25, LED2, HOL25, KL, HEID, ROT25, HAR, HAR2, HAR3, G25, kilt, plaid, falten, stepprock, bonnet, stahlhaube, eisenhut, kapuze, kopf25, knie, ketten, targe25
from neuvolk import sparsam
Vector = __import__('mathutils').Vector
ALL = {}
def n25(einheit, rolle, von=None, **feld): ALL[f'u_{einheit}_v25'] = U(sparsam(figur(Neu(v, von, **feld), rolle), [G25, globals()]))
n25('xbow', 'xbow', None, armbrust=lambda k, H: (S25.xbow(k, H), k.box(T, (H[0] - .02, H[1] + .015, H[2] + .06), (.05, .05, .1), b=0, m='t')), rumpf=lambda k: (torso(k, T, 't', T, 't', LED2, 1.05), ketten(k, 1.05), strap(k, 1, LED2, .03, f=1.1)), arm=a_(EIS2, zier=stulpe(LED25)), kopf=lambda k: eisenhut(k, EIS, T, EIS2, HAR2, True), bein=lambda k: hose(k, T, LED2, 1., LED25))
n25('musk', 'musk', None, rumpf=lambda k: (kilt(k, BLA, 1.03, KREM), strap(k, -1, KREM, .03), horn_(k)), arm=a_(BLA, zier=stulpe(T)), kopf=lambda k: bonnet(k, BLA, T, KREM, ROT25, HAR, True), bein=lambda k: knie(k, KREM, ROT25), gewehr=dict(L=.84, r=.014, lunte=True, stock=0x7a4a2a), ruecken=lambda k: deckenrolle(k, T))
def garderock(k): torso(k, ROT25, 'v', T, 't', KREM, 1.05); falten(k, 1.05); [k.box(GOLD, (x, .3 + y, .077), (.05, .012, .008), b=0) for x in (0,) for y in (-.03, .01, .05, .09)]; schulter(k, GOLD, (.058, .03, .062), 1.05); plaid(k, -1, .32, 1.06)
n25('guard', 'musk', None, rumpf=garderock, kopf=S25.g25, arm=a_(ROT25, None, 1.05, stulpe(KREM, 1.05)), bein=lambda k: knie(k, KREM, T, SCHW, 1.05), gewehr=dict(L=.74, r=.017, bay=True, stock=0x3a2a1e), ruecken=lambda k: None)
def zottel(k):
    """Tarnumhang aus Heidekraut und Farn"""
    for i in range(9): a = PI / 2 + .25 + i * (PI - .5) / 8; x, z = math.sin(a), math.cos(a); y = .4 - .03 * (i % 2); c = (GRU, 0x6f8a4a, HEID)[i % 3]; two(k, [(x * .1 - z * .035, y, z * .085 + x * .035), (x * .1 + z * .035, y, z * .085 - x * .035), (x * .17, y - .2 - .04 * (i % 3), z * .16)], [(0, 1, 2)], c)
n25('skirm', 'skirm', None, rumpf=lambda k: (kilt(k, 0x6b7348, 1., LED2, True, False), kragen(k, 0x7f8a50, .15, .33, .44, 8, HEID), horn_(k)), arm=a_(0x6b7348, zier=stulpe(LED2)), kopf=lambda k: (bonnet(k, 0x5f6b3e, T, None, None, HAR3, True), [k.cone(c, (x, .65, z), .022, .09, 4, (0, 0, -x * 5)) for x, z, c in ((-.05, 0, HEID), (.0, .04, 0x7f9a5a), (.05, -.02, HEID))]), bein=lambda k: knie(k, WOL, T, LED25), gewehr=dict(L=.92, r=.012, stock=HOL25), ruecken=zottel)
n25('gren', 'gren', None, bombe=lambda k, H: brandkrug(k, H, 0x8a7a64, T, 1.05), rumpf=lambda k: (kilt(k, LED25, 1.06, LED2, True, False), schuerze(k, LED2, .12, .1, .15, .125), [k.ball(0x8a7a64, (x, .22, .125), .034, 0) for x in (-.06, .06)], strap(k, 1, LED2, .034)), kopf=lambda k: stahlhaube(k, EIS2, False, T, HAR), bein=lambda k: knie(k, LED25, T, LED2, 1.05))
n25('cuir', 'knight', None, rumpf=lambda k: (torso(k, T, 't', T, 't', LED2, 1.06, False, 0xd2d7dc), lappen(k, 0xd2d7dc, 7, 1.05, .07, .004, .228), schulter(k, 0xd2d7dc), S25.rauten(k, .098, KREM, .8)), kopf=lambda k: S25.topfhelm(k, GOLD, 0xd2d7dc, (KREM, T, KREM)), arm=a_(EIS2, EIS, 1.06, stulpe(0xd2d7dc, 1.06)), schild=NIX, lanze=lambda k, H: S25.claymore25(k, H, .6, .5), ruecken=lambda k: S25.cape(k, T, 't', .28, .13, flare=1.5),
    ross=lambda k: (S25.pferd(k, 0x3a2c26, 0x1c1512, maehne='kurz', dick=1.05), decke(k, LANG, .22, T, GOLD), brust(k, EIS, .28, .315, True), zaum(k, LED2, GOLD), rossstirn(k, EIS, GOLD), S25.SY)[-1])
# ---------- Spezialeinheiten: eigene Armhaltung ----------
def haltung(rolle, R, L, c, w=1., zier=None, extra=None, **feld):
    """Figur zu Fuß mit frei gesetzten Armen: R, L = (Ellbogen, Hand) von der Schulter aus; extra = (rechts(k, H), links(k, H))"""
    q = Neu(v, {'*': rolle}, **feld)
    def f(k):
        [q(x, rolle, k) for x in ('bein', 'rumpf', 'kopf', 'ruecken')]
        def seite(s, A, e):
            def g(k): H = TR.arm(k, s, c, mt(c), v.haut, E=A[0], H=A[1], w=w); zier and zier(k, s, A[0], A[1]); e and e(k, H)
            return g
        TR.arms(k, seite(1, R, extra and extra[0]), seite(-1, L, extra and extra[1]), 0, 0, w)
    return U(sparsam(f, [G25, globals()]))
def langspeer(k, H):
    """Schiltron-Speer: gut doppelt mannshoch, schräg vor dem Körper durch beide Fäuste"""
    P = Vector(H); d = Vector(HL_W) - (P + Vector((.105, .385, 0))); d.normalize(); a, b = P - d * .34, P + d * 1.28; k.rod(HOL25, tuple(a), tuple(b), .0145, 5); q = Vector((0, 1, 0)).rotation_difference(d).to_matrix().to_4x4(); k.st.append(k.st[-1] @ __import__('mathutils').Matrix.Translation(b) @ q)
    plate(k, [(-.013, -.05), (.013, -.05), (.036, .05), (0, .23), (-.036, .05)], .015, KL); [k.beam(EIS2, (e * .011, -.16, 0), (e * .011, -.02, 0), .012, .02, 0) for e in (1, -1)]; k.cyl(T, (0, -.24, 0), .021, .07, 5, m='t'); k.st.pop()
HL_W = (.035, .345, .175)                                              # linke Faust in Figurmaßen
def sprock(k): stepprock(k, SAF, T, 1.07, LED2, False, 0xa88434); falten(k, 1.07); [k.box(0xa88434, (0, y, .083), (.12, .006, .006), b=0) for y in (.29, .34)]; strap(k, 1, T, .04, m='t', f=1.07)
ALL['u_sp25a_v25'] = haltung('spear', ((.045, -.09, -.015), (-.04, -.15, .07)), ((-.03, -.09, .075), (HL_W[0] + .105, HL_W[1] - .385, HL_W[2])), SAF, 1.06, stulpe(LED25, 1.1), (langspeer, None), rumpf=sprock, kopf=lambda k: stahlhaube(k, 0xb4bbc2, True, T, HAR, True), bein=lambda k: knie(k, WOL, T, LED2, 1.05), ruecken=lambda k: None)
def dudelsack(k):
    """Sack unter dem linken Arm, Blasrohr am Mund, Spielpfeife vor der Brust, drei Bordunpfeifen über die Schulter"""
    k.ball(T, (-.1, .3, .095), (.085, .075, .1), 1, .03, m='t'); [k.add([(-.1 + math.sin(t) * .087 * f, .3 + math.cos(t) * .077 * f, .095 + b + o) for t in (-2.2, -1.5, -.8, -.1, .6) for o in (-.012, .012)], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1)[::d] for i in range(4) for d in (1, -1)], c, jit=.02) for b, f, c in ((.05, .87, GRU), (0, 1., BLA), (-.05, .87, GRU))]
    k.rod(SCHW, (-.05, .34, .15), (0, .478, .1), .011, 4); k.rod(SCHW, (-.03, .29, .165), (.02, .155, .2), .013, 5, 1.2); k.cyl(KREM, (.02, .145, .2), .024, .018, 6)
    for i, (x, l) in enumerate(((-.075, .5), (-.115, .36), (-.155, .33))):
        a = Vector((x, .36, .06)); d = Vector((-.1 - .16 * i, 1, -.42)).normalized(); b = a + d * l; k.rod(SCHW, tuple(a), tuple(b), .0125, 5); [k.rod(KREM, tuple(a + d * l * t), tuple(a + d * (l * t + .025)), .02, 5) for t in ((.35, .7) if i == 0 else (.55,))]; k.rod(KREM, tuple(b - d * .005), tuple(b + d * .035), .021, 5, 1.25)
        if i: k.tube(T, [tuple(Vector(alt) + e * .8), tuple((Vector(alt) + b) / 2 - Vector((0, .05, 0)) + e * .3), tuple(b - d * .02)], .008, 3, m='t')
        alt = tuple(b - d * .02); e = Vector((0, 0, 0))
ALL['u_sp25b_v25'] = haltung('banner', ((.045, -.1, .05), (-.085, -.17, .185)), ((-.055, -.09, .03), (.115, -.13, .175)), BLA, 1.03, stulpe(KREM), None, rumpf=lambda k: (kilt(k, BLA, 1.03, KREM), plaid(k, -1, .32, 1.04), [k.box(GOLD, (.03, y, .078), (.014, .014, .01), b=0) for y in (.28, .33, .38)], dudelsack(k)), kopf=lambda k: S25.baerenfell(kopf_(k), T), bein=lambda k: knie(k, KREM, ROT25, SCHW), ruecken=lambda k: None)
def kopf_(k): kopf25(k, HAR, True, .04); return k
