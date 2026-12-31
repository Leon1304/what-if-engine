# Eigene Truppen und Spezialeinheiten von Volk 48 Atlanter (Gruppe v48): xbow Harpunenschütze (Kugelfischhelm) · musk Kristallmusketier (Muschelhut) · guard Tiefengarde (Krakenhelm) · skirm Riffjäger (Fischkopfhaube) ·
# gren Tiefenwerfer (Taucherglocke) · cuir Seepferdreiter (Schwert, Korallengeweih) · u_sp48a Muschelbläser (großes Schneckenhorn am Mund) · u_sp48b Kristallwerfer (Wassertank auf dem Rücken).
from eigen import *
import volk_atlanter as A48
from volk_atlanter import *
from volk_atlanter import V48 as v, G48
from schlank import stange, kiste, schlauch, perle, rohr
ALL = {}
def n48(einheit, rolle, von=None, **feld): ALL[f'u_{einheit}_v48'] = U(sparsam(figur(Neu(v, von, **feld), rolle), [G48, globals()]))
def kugelfischhelm(k):
    """Runder gelber Kugelfisch als Helm: Stacheln, kleine Flossen, Schwanz hinten"""
    kopf48(k, TANG, KOR2, None, 1.2); lat(k, [(.1, .55), (.128, .59), (.118, .65), (.06, .695), (0, .7)], [T, SAND48, 0xe8b04a, 0xe8b04a], 8, (0, 0, -.006), PI / 8, cap=False, m=None); [rohr(k, KALK, P2(a, r, y), .015, .06, 3, 0, (math.cos(a) * e, 0, -math.sin(a) * e)) for a, r, y, e in [(i / 6 * TAU + .52, .118, .62, 1.2) for i in range(6)] + [(i / 4 * TAU, .075, .675, .6) for i in range(4)]]; flosse(k, [(0, .65, -.11), (0, .6, -.12)], [(0, .71, -.2), (0, .57, -.21)], T, .4)
n48('xbow', 'xbow', None, kopf=kugelfischhelm, rumpf=lambda k: (rock48(k, T, 1.03, KOR, SAND48), brust48(k, SAND48, 1.02, KOR)), arm=AR(T, None, SAND48), ruecken=lambda k: koecher48(k, 4))
def faecherhut(k): kopf48(k, KOR, KOR2, 'welle'); lat(k, [(.1, .565), (.105, .605)], TIEF, 8, (0, 0, -.006), cap=False); muschel(k, (0, .59, -.03), .2, 5, 1.5, (T, PERL), rx=.12, tief=.22, ohren=False); lat(k, [(.1, .6), (.05, .645), (0, .65)], T, 8, (0, 0, -.006), cap=False, m='t')
n48('musk', 'musk', None, kopf=faecherhut, rumpf=lambda k: (rock48(k, T, 1.05, MESS, KALK, True), strap(k, 1, KALK, .03, f=1.03), strap(k, -1, KALK, .03, f=1.03, o=.003), schal(k, KALK, .115)), arm=AR(T, None, MESS, 1.03), gewehr=dict(L=.86, r=.0155, metal=PERL2, bay=True, muendung=False), ruecken=lambda k: tank48(k, (0, .22, -.13), .052, .17))
def krakenhelm(k):
    """Kleiner Krake sitzt auf dem Helm, die Arme hängen rundum herab"""
    kopf48(k, TANG, KOR2, None, 1.2); c = 0x8f6bb8; lat(k, [(.104, .555), (.108, .59), (.085, .635)], [MESS, T, T], 8, (0, 0, -.006), PI / 8, cap=False, m=None); lat(k, [(.075, .625), (.1, .7), (.085, .78), (0, .82)], [c, tint(c, 1.12), c], 7, (0, 0, -.02)); [perle(k, KALK, (s * .045, .7, .068), .026) or perle(k, 0x26323a, (s * .045, .7, .09), .013) for s in (1, -1)]
    for i, a in enumerate((.75, 1.55, 2.4, -2.4, -1.55, -.75)): schlauch(k, c, [P2(a, .07, .635), P2(a, .135, .625), P2(a + .1, .15, .56), P2(a + .2, .17, .52)], [.022, .02, .016, 0], 4)
n48('guard', 'musk', {'*': 'sword_1', 'rumpf': 'sword_1'}, kopf=krakenhelm, rumpf=lambda k: (rock48(k, T, 1.07, MESS, PERL2, True), brust48(k, 0x8f6bb8, 1.09, PERL)), arm=PL(PERL2, 1.06), bein=bein48(T, 1.05, PERL2, None, PERL2), gewehr=dict(L=.78, r=.017, metal=MESS, bay=True), ruecken=lambda k: flossenumhang(k, T, .33, .13))
def fischkopf(k):
    """Haube mit Fischgesicht: große Augen seitlich, Kiemen, Rückenflosse in Spielerfarbe"""
    c = 0x5fae9c; kopf48(k, TANG, KOR2, None, 1.22); lat(k, [(.112, .565), (.104, .615), (.058, .665), (0, .675)], c, 8, (0, 0, .004), PI / 8, cap=False); two(k, [(-.105, .57, .03), (-.12, .45, -.02), (-.075, .42, -.1), (0, .41, -.115), (.075, .42, -.1), (.12, .45, -.02), (.105, .57, .03), (.05, .575, -.1), (-.05, .575, -.1)], [(0, 1, 2, 8), (8, 2, 3, 4, 7), (7, 4, 5, 6)], c)
    two(k, [(-.095, .575, .06), (-.04, .59, .14), (.04, .59, .14), (.095, .575, .06), (0, .65, .06)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (0, 3, 2, 1)], tint(c, 1.15)); [perle(k, KALK, (s * .09, .625, .045), .032) or perle(k, 0x26323a, (s * .108, .628, .056), .017) for s in (1, -1)]; flosse(k, [(0, .665, .02), (0, .66, -.04), (0, .59, -.1)], [(0, .75, .0), (0, .77, -.1), (0, .66, -.2)], T, .35)
n48('skirm', 'skirm', None, kopf=fischkopf, rumpf=lambda k: (rock48(k, T, .98, TANG, 0x5fae9c), tangschal(k), strap(k, 1, TIEF, .024)), arm=AR(0x5fae9c, None, T), bein=bein48(0x5fae9c, 1., None), gewehr=dict(L=.8, r=.013, metal=KALK, muendung=False), ruecken=lambda k: flossenumhang(k, T, .23, .11))
def taucherglocke(k):
    """Bronzener Taucherhelm mit offenem Rundfenster, Kamm in Spielerfarbe"""
    kopf48(k, TANG, None or KOR2, None, 1.3); lat(k, [(.13, .41), (.135, .455)], MESS2, 9, cap=False); n = 9; R = [(.122, .455), (.132, .53), (.118, .6), (.07, .655)]; A = [.62 + i * (TAU - 1.24) / (n - 1) for i in range(n)]; V = [P2(a, r, y) for r, y in R for a in A]; two(k, V, [(j * n + i, j * n + i + 1, j * n + n + i + 1, j * n + n + i) for j in range(2) for i in range(n - 1)], MESS); lat(k, [(.118, .6), (.07, .655), (0, .67)], MESS, 9, cap=False); flosse(k, [(0, .62, .1), (0, .665, .0), (0, .61, -.11)], [(0, .7, .11), (0, .77, -.03), (0, .68, -.19)], T, .35)
n48('gren', 'gren', None, kopf=taucherglocke, rumpf=lambda k: (rock48(k, T, 1.08, MESS2, MESS), strap(k, 1, TIEF, .034), [perle(k, KRI, (x, .2, .125), .024, 'g') for x in (-.055, 0, .055)]), arm=AR(T, None, MESS, 1.07), bombe=lambda k, H: wasserbombe(k, H, .066, 0x46d8cf), ruecken=lambda k: tank48(k, (0, .21, -.14), .058, .18))
n48('cuir', 'knight', {'*': 'knight'}, kopf=lambda k: (flossenhelm(k, TIEF, T, MESS, TANG, .9), [koralle(k, (s * .075, .62, 0), .17, KOR, .018, 4, 0 if s > 0 else PI, 1., 2) for s in (1, -1)]), rumpf=lambda k: (rock48(k, T, 1.04), brust48(k, TIEF, 1.09, KOR)), arm=a_(TIEF, H48, 1.05, stulpe(KOR, 1.14, .2, .85)), schild=NIX, lanze=lambda k, H: kristallklinge(k, H, .56, .35), ruecken=lambda k: flossenumhang(k, T, .26, .13), ross=lambda k: ross48(k, 0xe39a86, T, True, KALK), sitz=(TIEF, MESS))
# ---------- Spezialeinheiten ----------
def haltung(rolle, R=None, L=None, **feld):
    """Figur wie Rolle rolle, aber mit eigenen Ellbogen- und Handpunkten (rechts R, links L)"""
    f = figur(Neu(v, None, **feld), rolle)
    def g(k):
        import tracht as TR
        alt = TR.arm; P = {1: R, -1: L}
        TR.arm = lambda k, s, *a, **kw: alt(k, s, *a, **({**kw, 'E': P[s][0], 'H': P[s][1]} if P[s] else kw))
        try: f(k)
        finally: TR.arm = alt
    return g
RH = ((.055, -.075, -.005), (-.035, -.05, .085))                         # wie units.bowR: Faust auf (.07 | .335 | .085)
LH = ((-.012, -.075, .07), (.11, -.045, .175))
def schneckenhorn(k, H):
    """Großes Tritonshorn: Mundstück an den Lippen, die Faust um den schlanken Hals, der gewundene Bauch weitet sich nach vorn oben zur offenen Mündung mit Leuchten"""
    M = (-.108, .098, .084); C = [MESS, KALK, KOR2, KALK, KOR2, KALK, PERL]
    schlauch(k, C, [M, (-.088, .045, .13), (-.055, -.012, .165), (-.02, -.02, .225), (.015, .015, .29), (.035, .085, .34), (.04, .175, .36), (.04, .25, .38)], [.014, .022, .046, .066, .086, .1, .112, .15], 8, m=None)
    a, b = V3((.04, .175, .36)), V3((.04, .25, .38)); d = (b - a).normalized(); u = d.orthogonal().normalized(); w = u.cross(d)
    q = lambda r, h: [tuple(b + d * h + (u * math.cos(i / 8 * TAU) + w * math.sin(i / 8 * TAU)) * r) for i in range(8)]; two(k, q(.148, .0) + q(.08, -.085), [(i, (i + 1) % 8, 8 + (i + 1) % 8, 8 + i) for i in range(8)], 0xf0968a); two(k, q(.082, -.083), [tuple(range(8))], KRI2, 'g')      # hohle Mündung
    [stange(k, KALK2, tuple(V3(p) + V3(o) * .8), tuple(V3(p) + V3(o) * 1.75), .017, 4, 0) for p, o in (((-.02, -.02, .225), (.02, -.06, .0)), ((.015, .015, .29), (.05, -.05, .03)), ((.035, .085, .34), (.09, -.01, .04)), ((.015, .015, .29), (-.05, -.045, .045)), ((.035, .085, .34), (-.075, -.02, .06)))]
    two(k, [(-.05, -.05, .165), (-.01, -.075, .22), (.0, -.2, .2), (-.03, -.27, .17), (-.055, -.19, .15)], [(0, 1, 2, 3, 4)], T, 't')
def blaeserkopf(k):
    """Schneckenhaus quer auf dem Kopf, Muschelfächer im Nacken, Haar in Tanggrün"""
    kopf48(k, TANG, KOR2, 'welle'); lat(k, [(.1, .565), (.104, .605)], MESS, 8, (0, 0, -.006), cap=False); muschel(k, (0, .575, -.055), .2, 5, 1.3, (T, PERL), rx=-.12, tief=.2, ohren=False); lat(k, [(.1, .6), (.06, .645), (0, .655)], PERL, 8, (0, 0, -.006), cap=False)
ALL['u_sp48a_v48'] = U(sparsam(haltung('sword', RH, LH, kopf=blaeserkopf, klinge=schneckenhorn, schild=NIX, rumpf=lambda k: (rock48(k, T, 1.04, MESS, PERL, True), lat(k, [(.15, .33), (.13, .385), (.058, .445)], [PERL, T], 9, s=(1, 1, .86), cap=False), stern(k, (0, .3, .1), .045, KOR, 0, -.05)), arm=AR(T, None, PERL, 1.04), bein=bein48(PERL, 1.02, T), ruecken=lambda k: flossenumhang(k, T, .33, .135, MESS)), [G48, globals()]))
def kristallwerfer(k, H):
    """Schwerer Werfer: Glaszylinder mit Wasser, Bronzeringe, vorn ein großer leuchtender Kristall in einer Muschelfassung"""
    with k.at((H[0] - .03, H[1] + .055, H[2] - .02)):
        k.st.append(k.st[-1] @ Matrix.Rotation(PI / 2, 4, 'X')); lat(k, [(.03, -.16), (.05, -.14), (.05, -.06)], [MESS2, TIEF], 7, cap=False); lat(k, [(.044, -.06), (.044, .09)], WASS, 7, cap=False, m='g'); lat(k, [(.054, -.07), (.054, -.045)], MESS, 7, cap=MESS); lat(k, [(.052, .0), (.052, .045)], T, 7, cap=False, m='t'); lat(k, [(.054, .08), (.054, .12), (.036, .15), (.04, .2), (.075, .27)], [MESS, MESS2, MESS2, MESS], 7, cap=TIEF); k.st.pop()
        kristall(k, (0, 0, .24), .048, .21, KRI, 6, rx=PI / 2); [kristall(k, (math.sin(a) * .035, math.cos(a) * .035, .255), .02, .11, KRI2, 4, rx=PI / 2 - math.cos(a) * .4, ry=math.sin(a) * .4) for a in (.5, 2.6, 4.7)]
        for i in range(6): a = i / 6 * TAU; q = lambda b, r: (math.sin(a + b) * r, math.cos(a + b) * r); two(k, [(*q(-.3, .05), .24), (*q(.3, .05), .24), (*q(.42, .1), .31), (*q(0, .125), .35), (*q(-.42, .1), .31)], [(0, 1, 2, 3, 4)], (T, PERL)[i % 2], mt((T, PERL)[i % 2]))
        kiste(k, TIEF, (0, -.1, -.03), (.026, .07, .035), (.25, 0, 0)); schlauch(k, KOR, [(0, .0, -.15), (.03, .0, -.215), (.06, .03, -.225)], [.016, .016, .016], 5, ende=True)
def werferkopf(k):
    """Kristallhelm: Bronzehaube mit Glasvisier auf der Stirn und Kristallkamm"""
    kopf48(k, TANG, KOR2, None, 1.16); lat(k, [(.1, .552), (.103, .59), (.085, .635), (0, .665)], [T, MESS, MESS], 8, (0, 0, -.006), PI / 8, cap=False, m=None); [kristall(k, (0, y, z), .026, h, KRI, 4, rx=r) for y, z, h, r in ((.63, .06, .09, .35), (.65, .0, .14, -.1), (.625, -.06, .1, -.6))]; [k.add([(s * .042 + math.sin(i / 6 * TAU) * .03, .605 + math.cos(i / 6 * TAU) * .026, .1) for i in range(6)], [tuple(range(6))[::-1]], WASS2, 'g', jit=0) for s in (1, -1)]; two(k, [(-.099, .57, .0), (-.11, .45, -.03), (0, .43, -.12), (.11, .45, -.03), (.099, .57, .0), (0, .57, -.103)], [(0, 1, 2, 5), (5, 2, 3, 4)], MESS2)
def grosstank(k):
    """Großer Wassertank mit Tragegestell, Schläuche nach vorn"""
    tank48(k, (0, .15, -.205), .105, .3); [kiste(k, TIEF, (s * .07, .2, -.115), (.03, .2, .05), ohne=()) for s in (1, -1)]; schlauch(k, KOR, [(.0, .5, -.205), (.1, .5, -.18), (.15, .4, -.1), (.13, .3, -.03)], [.016, .017, .017, .017], 5)
ALL['u_sp48b_v48'] = U(sparsam(haltung('xbow', ((.05, -.095, -.01), (.0, -.135, .1)), ((.0, -.085, .1), (.15, -.09, .215)), kopf=werferkopf, armbrust=kristallwerfer, rumpf=lambda k: (rock48(k, T, 1.07, MESS2, TIEF, True), strap(k, 1, TIEF, .03, f=1.05), strap(k, -1, TIEF, .03, f=1.05, o=.003), kiste(k, MESS, (0, .3, .092), (.05, .05, .02), ohne=())), arm=AR(T, None, MESS, 1.05), bein=bein48(TIEF, 1.05, MESS), ruecken=grosstank), [G48, globals()]))
