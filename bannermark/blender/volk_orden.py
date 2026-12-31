# Trachten für Volk 33 Deutscher Orden (13.–15. Jahrhundert) aus dem Baukasten tracht.py, dazu die eigene Einheit Ordensritter zu Fuß (u_f33) und die Truppen der späten Zeit (guard, rep, cuir).
# Waffenröcke in Spielerfarbe über Kettenhemd und Gambeson, Eisenhüte, Beckenhauben, Topfhelme und Gugeln; graue Mäntel der Sariantbrüder, weiße Mäntel mit schlichtem schwarzem Balkenkreuz nur bei den Ritterbrüdern.
# Spielerfarbe liegt immer groß auf Rock, Schildfeld oder Rossdecke; das Kreuz steht nur auf Weiß und nie in einem farbigen Feld.
from volk_imm import *
from sea import cannon
from neuvolk import spaete, sparsam
import tracht as TR
H33, HA33 = 0xecbf9a, 0x9a7440
WEI, KRE, SCHW, GRAU, GRAU2, EIS, EIS2, LED, HOL, BRA, OLI, GEL, ZIE = 0xf5f1e6, 0xddd0b2, 0x231f20, 0x8b8f92, 0x64696d, 0xb2bac2, 0x747d86, 0x6d4a30, 0x7d5a3a, 0x6a4e38, 0x6f7550, 0xd9a83c, 0x8c3f30
KL = 0xe0e5ea
# ---------- Kopf ----------
def kopf33(k, c=HA33, bart_=None): head(k, H33, c or HA33, hairs=False); c and k.ball(c, (0, .5, -.03), (.086, .062, .064), 0, 0, (0, 0, 0)); bart_ and bart(k, c, bart_, .048)
def bruenne(k, c=EIS2, haube=True, y=.565):
    """Kettenhaube: Ringgeflecht um Kopf, Hals und Schultern, Gesicht frei"""
    lat(k, [(.128, .388), (.112, .425), (.1, .46)], [c, tint(c, 1.12)], 9, (0, 0, -.002), PI / 9, cap=False, s=(1, 1, .9), jit=.1); nackentuch(k, c, y, y - .44, .098, .104, .0, 6, .8); haube and lat(k, [(.1, .553), (.09, .61), (0, .65)], c, 8, (0, 0, -.006), jit=.08)
def gugel33(k, c=T, zipfel=True, saum=None):
    """Gugel mit Schulterkragen und langem Zipfel"""
    kopf33(k); lat(k, [(.1, .52), (.104, .575), (.08, .635), (0, .665)], c, 8, (0, 0, -.022), m=mt(c)); nackentuch(k, c, .55, .13, .1, .112, .0, 4, 1.2); kragen(k, c, .145, .355, .44, 8, saum); zipfel and k.rod(c, (0, .6, -.1), (.02, .47, -.17), .032, 5, .35, m=mt(c))
def eisenhut33(k, c=EIS, band=T, kette=True, r=.148, n=10):
    """Eisenhut: breite gesenkte Krempe, Mittelgrat, Band in Spielerfarbe; n = 8: ohne die Teile, die er verdeckt"""
    kopf33(k, HA33 if n > 8 else None); kette and bruenne(k, haube=False, y=.55); krempe(k, .568, r, c, band, .085, .097, None, n, -.026); two(k, [(0, .585, .1), (0, .664, .075), (0, .69, 0), (0, .664, -.085), (0, .585, -.108)], [(0, 1, 2, 3, 4)], tint(c, 1.1)); kette or k.box(LED, (0, .455, .062), (.1, .014, .03), b=0)
def bundhaube(k, c=WEI, bart_=None): kopf33(k, HA33, bart_); lat(k, [(.0955, .53), (.096, .57), (.07, .62), (0, .64)], c, 8, (0, 0, -.01), m=mt(c)); [k.rod(c, (q * .09, .54, .004), (q * .056, .437, .016), .008, 3, m=mt(c)) for q in (1, -1)]
def filz33(k, c=GRAU, band=T, r=.15): kopf33(k); krempe(k, .562, r, c, band, .07, .092, None, 9, -.012)
def beckenhaube(k, c=EIS, band=T, visier=True):
    """Beckenhaube: spitz zulaufende Glocke mit Kettenbrünne; visier = hochgeklapptes Hundsgugel-Visier"""
    kopf33(k); lat(k, [(.13, .386), (.114, .425), (.103, .47)], [EIS2, tint(EIS2, 1.12)], 9, (0, 0, -.002), PI / 9, cap=False, s=(1, 1, .9), jit=.1); nackentuch(k, EIS2, .565, .12, .1, .108, .0, 6, .75); glocke(k, [(.104, .545), (.103, .59), (.075, .66), (.03, .72), (0, .745)], c, 8); lat(k, [(.107, .548), (.106, .568)], band, 8, (0, 0, -.004), PI / 8, cap=False, m=mt(band))
    if visier: k.add([(-.088, .58, .07), (.088, .58, .07), (.066, .64, .06), (-.066, .64, .06), (0, .625, .185)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], tint(c, .92)); [k.box(SCHW, (q * .035, .603, .122), (.03, .008, .02), (0, q * .6, 0), b=0) for q in (1, -1)]
def topfhelm(k, c=EIS, reif=T, zier=GEL, loch=True):
    """Topfhelm: geschlossener Zylinder mit Sehschlitz, Messingspange als Kreuz und Atemlöchern; Helmwulst in Spielerfarbe"""
    lat(k, [(.13, .388), (.112, .42), (.09, .45)], [EIS2, tint(EIS2, 1.1)], 9, (0, 0, -.002), PI / 9, cap=False, s=(1, 1, .9), jit=.1); n = 10; lat(k, [(.093, .43), (.113, .475), (.117, .575), (.098, .632), (.094, .637)], [tint(c, .94), c, c, tint(c, 1.1)], n, (0, 0, .002), PI / n, cap=tint(c, 1.06)); z = .117
    [k.box(SCHW, (q * .042, .543, z - .008), (.058, .013, .014), (0, q * .33, 0), b=0) for q in (1, -1)]; k.box(zier, (0, .452, z - .008), (.02, .17, .018), b=0); [k.box(zier, (q * .043, .56, z - .009), (.072, .014, .016), (0, q * .33, 0), b=0) for q in (1, -1)]; loch and [k.box(SCHW, (q * x, y, z - .012), (.01, .01, .012), b=0) for q in (1, -1) for x, y in ((.032, .478), (.032, .505), (.053, .49))]
    reif and [lat(k, [(.121, .585), (.128, .602), (.108, .632)], reif, n, (0, 0, .002), PI / n, cap=False, m=mt(reif))]
def fluegel(k, c=T, c2=WEI, leicht=False):
    """Helmzier: zwei kleine Flügel"""
    for q in (1, -1): two(k, [(q * .06, .625, .0), (q * .1, .7, .01), (q * .135, .81, -.01), (q * .1, .8, -.05), (q * .09, .74, -.06), (q * .065, .72, -.07), (q * .05, .63, -.04)], [(0, 1, 2, 3), (0, 3, 4, 5, 6)], c, mt(c)); leicht or two(k, [(q * .112, .712, .008), (q * .137, .812, -.01), (q * .117, .807, -.03), (q * .097, .72, -.012)], [(0, 1, 2, 3)], c2, mt(c2))
# ---------- Rumpf ----------
def wappenrock(k, c=T, w=1.03, gurt=LED, kette=True, rock=None, saum=None):
    """Waffenrock über dem Kettenhemd: langer Rock in Spielerfarbe, vorn geschlitzt, darunter ein Streifen Ringgeflecht"""
    rock = rock or c; torso(k, c, mt(c), rock, mt(rock), gurt, w); lat(k, [(.142 * w, .072), (.131 * w, .118)], rock, 8, s=(1, 1, .82), cap=False, m=mt(rock)); kette and lat(k, [(.138 * w, .052), (.136 * w, .08)], EIS2, 8, s=(1, 1, .82), cap=False, jit=.12); saum and lat(k, [(.1435 * w, .071), (.1405 * w, .086)], saum, 8, s=(1, 1, .82), cap=False, m=mt(saum)); k.box(tint(LED, .5), (0, .06, .116 * w), (.012, .14, .006), (-.2, 0, 0), b=0)
def gambeson(k, c=T, naht=KRE, w=1.02, gurt=LED, rock=None):
    """Gestepptes Wams mit Längsnähten"""
    rock = rock or c; torso(k, c, mt(c), rock, mt(rock), gurt, w); [k.box(naht, (x * w, .243, (.079 - abs(x) * .12) * w), (.009, .165, .008), b=0, m=mt(naht)) for x in (-.056, -.019, .019, .056)]
def kittel33(k, c=T, w=1., gurt=LED, saum=None, rock=None, lang=False):
    rock = rock or c; torso(k, c, mt(c), rock, mt(rock), gurt, w, lang); y0, r = (.05, .153) if lang else (.115, .131); saum and lat(k, [(r * w, y0 - .002), (r * w * .975, y0 + .028)], saum, 8, s=(1, 1, .82), cap=False, m=mt(saum))
def streif33(k, w=1.03, y=.335, c=WEI):
    """Weißer Querbalken auf der Brust: Feldzeichen der Knechte"""
    k.box(c, (0, y, .079 * w), (.105, .03, .01), b=0, m=mt(c))
def brustplatte(k, c=EIS, w=1.06): lat(k, [(.1 * w, .235), (.114 * w, .285), (.11 * w, .36), (.062, .42)], [c, c, tint(c, 1.08)], 8, ph=PI / 8, s=(1, 1, .86), cap=False); schulter(k, c, (.058, .04, .064), w)
def schwert33(k, s=-1): k.rod(LED, (s * .135, .05, -.09), (s * .118, .23, .03), .015, 4); k.box(GEL, (s * .118, .232, .032), (.02, .014, .075), b=0); k.rod(SCHW, (s * .118, .235, .033), (s * .116, .285, .05), .011, 4); perle(k, EIS, (s * .1155, .295, .053), .016)
def mantel(k, l=.32, w=.128, c=WEI, kreuz_=True, saum=T, flare=1.5, kragen_=True):
    """Ordensmantel: weiß, auf dem Rücken das schlichte schwarze Kreuz mit langem Fuß, breiter Saum in Spielerfarbe; c = GRAU für Sariantbrüder"""
    cape(k, c, mt(c), l, w, flare=flare); R = ((0, .85, -.012), (.5, 1.12, .035), (1, flare, .085))
    def P(q, u, o): i = 0 if q < .5 else 1; a, b = R[i], R[i + 1]; t = (q - a[0]) / (b[0] - a[0]); f, d = a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t; e = 1 - abs(u); return (w * f * u, .415 - l * q + .006 * e, -.055 - d - .025 * e - o)
    if cape.__name__ == 'cape_f':                                       # Nahmodell: der Umhang hat dort Falten (fein.cape_f), Saum und Kreuz folgen genau seinem Netz
        def N(j, i): q, u = j / 6, i / 7 - 1; f = .85 + (flare - .85) * q ** .8; b = -.012 + .1 * q ** .9; return (u * w * f, .415 - l * q - .012 * q * math.cos(u * 9), -.055 - b - .03 * (1 - u * u) + .02 * abs(u) ** 3 + (.004 + .013 * q) * math.cos(u * 11 + q * .8))
        def L(q, u, o): j, i = min(5, int(q * 6 + 1e-6)), min(13, int((u + 1) * 7 + 1e-6)); a, b = q * 6 - j, (u + 1) * 7 - i; A, B, C, D = N(j, i), N(j, i + 1), N(j + 1, i), N(j + 1, i + 1); return tuple((A[n] * (1 - b) + B[n] * b) * (1 - a) + (C[n] * (1 - b) + D[n] * b) * a - (o if n == 2 else 0) for n in range(3))
        def feld(q0, q1, u0, u1, c, o): Q = sorted({q0, q1, *[j / 6 for j in range(7) if q0 < j / 6 < q1]}); U_ = sorted({u0, u1, *[i / 7 - 1 for i in range(15) if u0 + .01 < i / 7 - 1 < u1 - .01]}); m = len(U_); two(k, [L(q, u, o) for q in Q for u in U_], [(m * j + i, m * j + i + 1, m * j + m + i + 1, m * j + m + i) for j in range(len(Q) - 1) for i in range(m - 1)], c, mt(c))
        saum and feld(.74, 1., -1., 1., saum, .004); kreuz_ and (feld(.28, .72, -.1, .1, SCHW, .006), feld(.4, .5, -.5, .5, SCHW, .008)); saum = kreuz_ = None
    if saum: two(k, [P(q, u, .003) for q in (.74, 1.0) for u in (-1, 0, 1)], [(0, 1, 4, 3), (1, 2, 5, 4)], saum, mt(saum))
    if kreuz_:
        h = .1; Q = [(q, u) for q in (.28, .5, .72) for u in (-h, 0, h)]; k.add([P(q, u, .004) for q, u in Q], [(3 * j + i, 3 * j + i + 1, 3 * j + i + 4, 3 * j + i + 3) for j in range(2) for i in range(2)], SCHW, jit=0); Q = [(q, u) for q in (.4, .5) for u in (-.48, 0, .52)]; k.add([P(q, u, .005) for q, u in Q], [(i, i + 1, i + 4, i + 3) for i in range(2)], SCHW, jit=0)
    kragen_ and lat(k, [(.142, .385), (.122, .425), (.08, .447)], c, 9, (0, 0, -.006), PI / 9, cap=False, s=(1, 1, .88), m=mt(c))
# ---------- Schilde ----------
def kreuzschild(k, p, ry, s=1., rand=EIS2):
    """Dreieckschild der Ritterbrüder: weiß mit schwarzem Kreuz, eiserner Rand, Rückseite in Spielerfarbe"""
    O = [(-.105 * s, .13 * s), (-.105 * s, -.01 * s), (-.066 * s, -.11 * s), (0, -.175 * s), (.066 * s, -.11 * s), (.105 * s, -.01 * s), (.105 * s, .13 * s)]; form(k, p, ry, O, WEI, rand, 1.1, .01, T)
    with k.at(p, ry): k.box(SCHW, (0, -.15 * s, .009), (.034 * s, .272 * s, .012), b=0, jit=0); k.box(SCHW, (0, .025 * s, .007), (.196 * s, .034 * s, .012), b=0, jit=0)
def tschild(k, p, ry, s=1., rand=EIS2):
    """Schild der Knechte: Spielerfarbe mit weißem Querbalken"""
    O = [(-.1 * s, .13 * s), (-.1 * s, -.01 * s), (-.063 * s, -.11 * s), (0, -.17 * s), (.063 * s, -.11 * s), (.1 * s, -.01 * s), (.1 * s, .13 * s)]; form(k, p, ry, O, T, rand, 1.1, .018, LED)
    with k.at(p, ry): k.box(WEI, (0, .02 * s, .008), (.19 * s, .045 * s, .012), b=0)
def setztartsche(k, p, ry, s=1.):
    """Setztartsche (Pavese) mit Mittelrippe"""
    form(k, p, ry, [(-.1 * s, .16 * s), (-.1 * s, -.16 * s), (.1 * s, -.16 * s), (.1 * s, .16 * s), (.05 * s, .185 * s), (-.05 * s, .185 * s)], T, LED, 1.07, .012, LED)
    with k.at(p, ry): k.box(WEI, (0, .0, .006), (.19 * s, .045 * s, .01), b=0); k.box(tint(LED, .9), (0, -.16 * s, .008), (.034 * s, .33 * s, .022), b=0)
def vor(p, ry, d=.026): return (p[0] + math.sin(ry) * d, p[1], p[2] + math.cos(ry) * d)      # Reiterschild ein Stück vor die Faust, sonst sticht sie im Nahmodell durch
# ---------- Waffen ----------
def schwertk(k, H, L=.36): swordw(k, H, L, .036, KL, GEL, .55)
def lanze33(k, H, L=1.42, fahne=True):
    """Reiterlanze mit kleinem zweizipfligem Wimpel in Spielerfarbe"""
    b, a = schaft(k, H, L, -.34, HOL, .0145, .12); klinge_(k, b, a, [(-.012, -.03), (.012, -.03), (.024, .03), (0, .14), (-.024, .03)], KL, .013)
    if fahne: x, y, z = b[0], b[1] - .05, b[2] - .008; two(k, [(x, y, z), (x, y - .13, z - .015), (x - .02, y - .11, z - .2), (x - .015, y - .065, z - .14), (x - .02, y - .02, z - .2)], [(0, 1, 3), (1, 2, 3), (0, 3, 4)], T, 't'); two(k, [(x - .004, y - .045, z - .02), (x - .004, y - .085, z - .02), (x - .014, y - .08, z - .13), (x - .014, y - .05, z - .13)], [(0, 1, 2, 3)], WEI)
def streitaxt(k, H, L=.62): b, a = schaft(k, H, L, -.2, HOL, .014, .16); klinge_(k, b, a, [(-.014, -.12), (.014, -.12), (.085, -.15), (.11, -.06), (.08, .03), (.014, -.02), (.012, .03), (-.012, .03), (-.05, -.045)], KL, .016)
def fahne33(k, H):
    """Banner: zweizipflig, Spielerfarbe mit weißem Balken"""
    x, y, z = mast_(k, H, 1.24, c=HOL, knauf=KL); y -= .05; h = .34; f = lambda u: -.035 * math.sin(u * 6); V = [(x + u, y - q * h, z + f(u)) for u in (0, .2, .38) for q in (0, 1)]; two(k, V, [(0, 1, 3, 2), (2, 3, 5, 4)], T, 't'); two(k, [V[4], (x + .38, y - h * .5, z + f(.38)), (x + .56, y - .02, z + f(.56))], [(0, 1, 2)], T, 't'); two(k, [V[5], (x + .38, y - h * .5, z + f(.38)), (x + .56, y - h + .02, z + f(.56))], [(0, 1, 2)], T, 't')
    for e in (.005, -.005): two(k, [(x + u, y - q * h, z + f(u) + e) for u in (0, .2, .38) for q in (.38, .62)], [(0, 1, 3, 2), (2, 3, 5, 4)], WEI)
def horn33(k, H): k.tube(BONE, [(H[0], H[1], H[2] - .03), (H[0] + .005, H[1] + .02, H[2] + .08), (H[0] + .01, H[1] + .1, H[2] + .17)], [.012, .028, .052], 6); k.cyl(GEL, (H[0] + .01, H[1] + .09, H[2] + .165), .056, .02, 6); two(k, [(H[0], H[1] - .01, H[2] + .02), (H[0] + .005, H[1] + .02, H[2] + .11), (H[0], H[1] - .13, H[2] + .06)], [(0, 1, 2)], T, 't')
def stab33(k, H): x, y, z = stab_(k, H, .62, c=HOL); licht(k, (x, y + .06, z)); [k.tube(GEL, [(x + q * .0, y - .02, z), (x + q * .06, y + .02, z), (x + q * .06, y + .09, z)], .01, 4) for q in (1, -1)]; k.cyl(T, (x, y - .07, z), .021, .045, 5, m='t')
def salbe(k, H): lat(k, [(.03, 0), (.045, .03), (.03, .07), (.036, .085)], [ZIE, ZIE, WEI], 7, (H[0], H[1] - .02, H[2] + .03), cap=0x8fbf6a)
def bombe33(k, H): k.ball(0x3a3f45, (H[0], H[1] - .03, H[2] + .045), .056, 1); k.cyl(T, (H[0], H[1] - .042, H[2] + .045), .06, .02, 7, m='t'); k.rod(ROPE, (H[0], H[1] + .02, H[2] + .045), (H[0] + .015, H[1] + .065, H[2] + .05), .009, 3); k.ball(0xffb04a, (H[0] + .015, H[1] + .07, H[2] + .05), .02, 0, m='g')
def koecher33(k, n=3, c=LED): k.box(c, (-.108, .12, -.05), (.06, .14, .055), (.15, 0, 0), b=0); k.box(T, (-.108, .245, -.032), (.066, .024, .06), (.15, 0, 0), b=0, m='t'); [k.box(WEI, (-.123 + i * .016, .265, -.03), (.01, .035, .01), (.15, 0, 0), b=0) for i in range(n)]
def pfeile33(k, n=3): k.box(LED, (.045, .2, -.115), (.09, .2, .05), (0, 0, -.3), b=0); k.box(T, (.052, .29, -.115), (.098, .03, .058), (0, 0, -.3), b=0, m='t'); [k.box(WEI, (.085 + i * .024, .425, -.115), (.013, .055, .012), (0, 0, -.3), b=0) for i in range(n)]
# ---------- Rosse ----------
def decke33(k, saum=WEI, low=.2):
    """Lange Rossdecke in Spielerfarbe, höher und hinten breiter als LANG in tracht.py; Kruppe und Schweifansatz bleiben bedeckt"""
    k.st.append(k.st[-1] @ Matrix.Diagonal((1, 1.06, 1, 1))); Z = [(-.335, .112), (-.25, .142), (-.1, .138), (.02, .13), (.18, .137), (.305, .1)]; decke(k, Z, low, T, saum, None)
    w = Z[0][1]; z = -.335; two(k, [(-w - .035, low, z), (-w - .022, .46, z), (-w * .55, .575, z), (w * .55, .575, z), (w + .022, .46, z), (w + .035, low, z), (w * .3, low + .08, z - .03), (-w * .3, low + .08, z - .03), (0, .47, z - .035)], [(0, 1, 8, 7), (1, 2, 8), (2, 3, 8), (3, 4, 8), (4, 5, 6, 8), (6, 7, 8)], T, 't'); k.st.pop()
def halsdecke(k):
    """Hals- und Kopfdecke in Spielerfarbe mit weißen Säumen, Augen frei"""
    k.rod(T, (0, .47, .2), (0, .705, .365), .122, 6, .74, m='t'); k.rod(T, (0, .742, .325), (0, .69, .455), .074, 6, .84, m='t'); [k.cone(T, (q * .038, .775, .335), .026, .065, 4, m='t') for q in (1, -1)]; [perle(k, SCHW, (q * .062, .735, .42), .014) for q in (1, -1)]; two(k, [(-.165, .24, .3), (-.13, .5, .28), (0, .56, .3), (.13, .5, .28), (.165, .24, .3), (0, .19, .37), (0, .44, .36)], [(0, 1, 6, 5), (1, 2, 6), (2, 3, 6), (3, 4, 5, 6)], T, 't')
def ross33(k, c=0x7a5236, mane=0x2a1d16, lang=False, hals=False, **kw): pferd(k, c, mane, maehne=None if hals else 'kurz', dick=1.05, **kw); (decke33(k) if lang else decke(k, SATTEL, .32, T, WEI, None)); hals and halsdecke(k); hals or zaum(k, LED, GEL); return SY
def korb(k, c=0xb08a52): lat(k, [(.075, .14), (.1, .3), (.105, .33)], [c, tint(c, .8)], 7, (0, 0, -.16), cap=0xd9bc72)
def beinl(c=T, schuh=LED, w=1., wade=None): return lambda k: hose(k, c, schuh, w, wade)
# ======================================================================
V33 = Volk(33, H33,
    bein={'*': beinl(GRAU2, LED), 'worker': beinl(BRA, LED, 1., KRE), 'worker_1': beinl(GRAU, SCHW, 1., KRE), 'scout': beinl(BRA, LED), 'spear': beinl(BRA, LED, 1., KRE), 'spear_1': beinl(EIS2, EIS2, 1.03), 'sword': beinl(EIS2, LED, 1.02), 'sword_1': beinl(EIS2, EIS, 1.05, EIS), 'archer': beinl(OLI, LED, 1., KRE), 'archer_1': beinl(T, LED, 1., KRE), 'xbow': beinl(GRAU2, LED, 1., T), 'healer': beinl(GRAU), 'banner': beinl(EIS2, EIS2, 1.04), 'gunner': beinl(SCHW, LED, 1.03, KRE), 'musk': beinl(T, LED, 1.03, KRE), 'skirm': beinl(BRA, LED, 1., OLI), 'gren': beinl(SCHW, LED, 1.03, T), 'keg': beinl(BRA, SCHW, 1.04)},
    arm={'*': a_(T, zier=stulpe(LED)), 'worker': a_(KRE), 'worker_1': a_(WEI, zier=stulpe(LED)), 'scout': a_(KRE, zier=stulpe(T)), 'spear': a_(KRE, zier=stulpe(T)), 'spear_1': a_(EIS2, LED, 1.02), 'sword': a_(EIS2, LED, 1.02), 'sword_1': a_(EIS2, EIS, 1.05, stulpe(EIS, 1.08)), 'archer': a_(OLI, zier=stulpe(LED)), 'archer_1': a_(T, zier=stulpe(LED)), 'xbow': a_(KRE, zier=stulpe(T)), 'healer': a_(GRAU, zier=stulpe(T)), 'banner': a_(EIS2, EIS, 1.04, stulpe(T, 1.1)), 'knight': a_(EIS2, EIS, 1.05, stulpe(EIS, 1.1)), 'rider': a_(KRE, zier=stulpe(LED)), 'rider_1': a_(EIS2, LED, 1.03, stulpe(T)),
         'gunner': a_(T, zier=stulpe(SCHW)), 'musk': a_(KRE, zier=stulpe(T, 1.06)), 'skirm': a_(OLI, zier=stulpe(LED)), 'gren': a_(T, LED, 1.05, stulpe(T, 1.08)), 'keg': a_(KRE, None, 1.05), 'drag': a_(T, zier=stulpe(WEI))},
    rumpf={'*': lambda k: gambeson(k), 'worker': lambda k: (kittel33(k, T, 1., LED), schuerze(k, LED, .13, .15, .1, .115)), 'worker_1': lambda k: (kittel33(k, T, 1.03, SCHW, WEI), schuerze(k, WEI, .13, .17, .095, .12), beutel(k, LED)), 'scout': lambda k: (kittel33(k, T, .98, LED, KRE), beutel(k, LED)),
           'spear': lambda k: gambeson(k, T, KRE, 1.02), 'spear_1': lambda k: (wappenrock(k, T, 1.05), streif33(k, 1.05), schulter(k, EIS2, (.055, .036, .06))), 'sword': lambda k: (wappenrock(k, T, 1.04, SCHW), streif33(k, 1.04)), 'sword_1': lambda k: (wappenrock(k, T, 1.07, LED, True, None, WEI), schulter(k, EIS, (.06, .042, .066), 1.05), k.box(WEI, (0, .3, .084), (.07, .07, .01), b=0), k.box(SCHW, (0, .306, .09), (.012, .058, .006), b=0), k.box(SCHW, (0, .338, .09), (.046, .012, .006), b=0)),
           'archer': lambda k: (kittel33(k, T, .99, LED, OLI), strap(k, -1, LED, .022)), 'archer_1': lambda k: (gambeson(k, T, WEI, 1.02), strap(k, -1, SCHW, .024)), 'xbow': lambda k: (gambeson(k, T, KRE, 1.02, SCHW), koecher33(k, 3)), 'healer': lambda k: (kittel33(k, T, 1.04, WEI, WEI, None, True), k.box(WEI, (0, .06, .116), (.05, .3, .012), (-.12, 0, 0), b=0), k.box(WEI, (0, .06, -.116), (.05, .3, .012), (.12, 0, 0), b=0)), 'banner': lambda k: (wappenrock(k, T, 1.06, GEL, True, None, WEI), streif33(k, 1.06)),
           'knight': lambda k: wappenrock(k, T, 1.08, LED, False), 'rider': lambda k: (gambeson(k, T, KRE, 1.02), schwert33(k)), 'rider_1': lambda k: (wappenrock(k, T, 1.05), streif33(k, 1.05), schwert33(k)),
           'gunner': lambda k: (gambeson(k, T, SCHW, 1.04, LED), strap(k, 1, LED, .032), tasche(k, SCHW, -1)), 'musk': lambda k: (gambeson(k, T, WEI, 1.03, LED), strap(k, 1, LED, .024, .4, .235, .008), [lat(k, [(.014, 0), (.014, .05)], HOL, 5, (x, .3 + x * .7, .102), cap=KRE) for x in (-.04, .0, .04)]), 'skirm': lambda k: (kittel33(k, T, 1., LED, KRE), kragen(k, OLI, .14, .35, .44, 8), strap(k, 1, LED, .024)), 'gren': lambda k: (gambeson(k, T, SCHW, 1.05, LED), schuerze(k, LED, .13, .16, .1, .12), tasche(k, LED, -1)), 'drag': lambda k: (gambeson(k, T, WEI, 1.03), brustplatte(k, EIS2, 1.03)), 'keg': lambda k: (kittel33(k, T, 1.05, LED), schuerze(k, LED, .14, .18, .1, .13))},
    kopf={'*': lambda k: eisenhut33(k), 'worker': lambda k: filz33(k, 0xc9a85c, T, .165), 'worker_1': lambda k: bundhaube(k, WEI, .05), 'scout': lambda k: gugel33(k, OLI, True, T), 'spear': lambda k: eisenhut33(k, EIS2, T, False), 'spear_1': lambda k: eisenhut33(k, EIS, T, True), 'sword': lambda k: beckenhaube(k, EIS2, T, False), 'sword_1': lambda k: topfhelm(k, EIS, T), 'archer': lambda k: gugel33(k, T, True, KRE), 'archer_1': lambda k: eisenhut33(k, EIS2, T, False, .138), 'xbow': lambda k: eisenhut33(k, EIS, T, False, .152), 'healer': lambda k: gugel33(k, WEI, False, T), 'banner': lambda k: beckenhaube(k, EIS, T, True),
          'knight': lambda k: (topfhelm(k, EIS, T, GEL, False), fluegel(k, T, WEI, True)), 'rider': lambda k: eisenhut33(k, EIS2, T, False, .14), 'rider_1': lambda k: beckenhaube(k, EIS, T, True), 'gunner': lambda k: gugel33(k, T, False, SCHW), 'musk': lambda k: filz33(k, SCHW, T, .14), 'skirm': lambda k: gugel33(k, T, True, OLI), 'gren': lambda k: beckenhaube(k, EIS2, SCHW, False), 'drag': lambda k: eisenhut33(k, EIS, T, False, .135), 'keg': lambda k: bundhaube(k, KRE, .06)},
    ruecken={'*': lambda k: None, 'worker': korb, 'worker_1': lambda k: ruecklast(k, ZIE, (.17, .14, .07), .24), 'archer': lambda k: pfeile33(k, 3), 'archer_1': lambda k: pfeile33(k, 4), 'sword': lambda k: mantel(k, .26, .12, GRAU, False, T, 1.4, False), 'sword_1': lambda k: mantel(k, .27, .122, WEI, True, T, 1.4), 'banner': lambda k: mantel(k, .29, .125, WEI, True, T, 1.45), 'knight': lambda k: mantel(k, .27, .135, WEI, True, T, 1.55), 'rider': lambda k: mantel(k, .22, .12, GRAU, False, T, 1.4, False), 'rider_1': lambda k: mantel(k, .24, .125, GRAU, False, T, 1.45, False), 'skirm': lambda k: ruecklast(k, LED, (.13, .1, .05), .27)},
    schild={'*': lambda k, p, ry: tschild(k, vor(p, ry), ry, .9), 'spear': lambda k, p, ry: tschild(k, p, -.35, 1.05), 'spear_1': lambda k, p, ry: setztartsche(k, p, -.35, 1.05), 'sword': lambda k, p, ry: tschild(k, p, -.35, 1.), 'sword_1': lambda k, p, ry: kreuzschild(k, p, -.35, 1.08), 'knight': lambda k, p, ry: kreuzschild(k, vor(p, ry), ry, 1.05)},
    speer={'*': lambda k, H: spearw(k, H, 1.0, -.24, KL, .012, HOL, 1.05), 'spear_1': lambda k, H: spearw(k, H, 1.22, -.26, KL, .0125, HOL, 1.25), 'rider_1': lambda k, H: lanze33(k, H, 1.2)}, klinge={'*': lambda k, H: schwertk(k, H, .32), 'sword_1': lambda k, H: schwertk(k, H, .4)}, lanze=lambda k, H: lanze33(k, H, 1.42),
    bogen=dict(L=.31, wood=0x8a5a30, tip=T, rec=False), armbrust=lambda k, H: xbow(k, H), signal=horn33, stab=stab33, linke={'healer': salbe, '*': lambda k, H: None}, fahne=fahne33, bombe=bombe33,
    gewehr={'gunner': dict(L=.5, r=.026, lunte=True, stock=HOL, metal=0xa8803c), 'musk': dict(L=.72, r=.0145, lunte=True, stock=LED), 'skirm': dict(L=.84, r=.012, stock=HOL), 'drag': dict(L=.42, r=.02, stock=HOL, metal=EIS2)},
    fass=lambda k: (lat(k, [(.06, 0), (.12, .03), (.128, .12), (.12, .2), (.07, .24)], [HOL, T, HOL, HOL], 9, cap=0x2a1c18), funke(k, LUNTE)),
    ross={'*': ross33, 'scout': lambda k: ross33(k, 0xa98a62, 0x4a3828), 'rider': lambda k: ross33(k, 0x6a4630), 'rider_1': lambda k: (ross33(k, 0x4a3226, 0x1c1512, sock=0xeee4d0), brust(k, T, .3, .31, False))[0], 'knight': lambda k: ross33(k, 0x2f2826, 0x1a1614, True, True), 'drag': lambda k: ross33(k, 0x8a5a38)},
    sitz={'*': (GRAU2, LED), 'scout': (BRA, LED), 'knight': (EIS2, EIS), 'rider_1': (EIS2, LED), 'rider': (BRA, LED), 'drag': (KRE, LED)})
from schlank import perle
from eigen import Neu, NIX, beutel, horn_, deckenrolle
G33 = globals()
# ====================================================================== eigene Einheit: Ordensritter zu Fuß
def u_f33(k): sparsam(figur(Neu(V33, {'*': 'sword_1'}, rumpf=lambda k: (wappenrock(k, T, 1.1, LED, True, None, WEI), schulter(k, EIS, (.062, .044, .068), 1.08), schwert33(k)), kopf=lambda k: (topfhelm(k, KL, T), fluegel(k)), ruecken=lambda k: mantel(k, .33, .138, WEI, True, T, 1.5), schild=lambda k, p, ry: kreuzschild(k, (p[0] - .005, p[1] + .005, p[2] + .012), -.32, 1.25), klinge=lambda k, H: swordw(k, H, .44, .043, KL, GEL, .5), arm=a_(EIS2, EIS, 1.08, stulpe(EIS, 1.12))), 'sword'), G33)(k)
def g33(k): beckenhaube(k, EIS, T, True)
ALL = {n: U(sparsam(figur(V33, r), G33)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f33{'_1' if r.endswith('_1') else ''}"]} | {'u_f33': U(u_f33)} | spaete(V33, g33, EIS, GEL, G33)
