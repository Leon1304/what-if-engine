# Trachten des Volkes 63 Babylonier, siehe tracht.py: hohe schlanke Kegelhelme mit blauem Rosettenreif und zwei Nackenbändern, hohe Zylinderhüte, Stirnbänder über gerolltem Haar, lange Stufenröcke mit Fransenreihen,
# breite Schärpen, geflochtene Bärte mit gelber Spange, hohe Schilde mit rundem Kopf, blau glasiert und gelb gerandet. Pferde mit Quasten und Fransendecke. Zeichen: achtstrahliger Stern und schreitender Löwe.
# Bewusst anders als Assyrer (Rundschild, Wangenklappen, breiter Kastenbart), Hethiter (achtförmiger Schild, Wickelrock) und Perser (Karoschild, Tiara).
from tracht import *
import tracht as TR, copy
from neuvolk import spaete, sparsam
from schlank import ringe_s as ringe, schlauch, stange, kiste, perle, rohr
H63, HB63, HC63 = 0xc48a5c, 0xa06a42, 0xdcaa7c                             # drei Hauttöne
HAAR, HAAR2, HAAR3, HAAR4 = 0x1f1713, 0x3a241a, 0x54331f, 0xa8a096
GL, GL2, GL3 = 0x18448e, 0x12346e, 0x2f66b8                                 # Glasurblau
GB, WS, LEI, SAF, ROT, TK = 0xf2b632, 0xfaf3e0, 0xeadfc4, 0xd68a34, 0xa83a2c, 0x35a0b4
BRZ, BRZ2, EIS, EIS2, STA = 0xd09a44, 0x9c6a2c, 0x9aa3ac, 0x6c757e, 0xd6dce2
LED, LED2, HO, HO2, SCH, TON, TON2, LZ = 0x7c4e30, 0x3e291b, 0x90623a, 0x5a3b26, 0xd8bd74, 0xba6b42, 0x93502f, 0xe2bd7c
def fl(k, P, c, m=None): two(k, P, [tuple(range(len(P)))], c, m or mt(c))
# ---------- Zeichen ----------
def bild(k, P, c, s=1., z=.006):
    """Flaches Bild, nur von vorn sichtbar; Umlaufsinn egal"""
    a = sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(P, P[1:] + P[:1])); k.add([(x * s, y * s, z) for x, y in (P if a > 0 else P[::-1])], [tuple(range(len(P)))], c, mt(c), jit=.02)
def stern(k, r=.06, c=GB, z=.006, m2=None): bild(k, [(math.sin(i * PI / 8) * (1 if i % 2 == 0 else .44), math.cos(i * PI / 8) * (1 if i % 2 == 0 else .44)) for i in range(16)], c, r, z); m2 and bild(k, [(math.sin(i * PI / 3), math.cos(i * PI / 3)) for i in range(6)], m2, r * .27, z + .003)
def loewe(k, s=.1, c=GB, m2=WS, z=.006):
    """Schreitender Löwe mit heller Mähne, nach links"""
    bild(k, [(-.5, .1), (-.66, .06), (-.92, -.46), (-1.0, -.66), (-.76, -.66), (-.62, -.4), (-.28, -.12), (.42, -.06), (.3, -.34), (.12, -.66), (.42, -.66), (.56, -.34), (.72, -.02), (.92, .0), (.94, .34), (.7, .46), (-.4, .46)], c, s, z); bild(k, [(-.4, -.1), (-.34, -.38), (-.44, -.66), (-.14, -.66), (-.1, -.38), (0, -.1)], c, s, z); bild(k, [(.62, 0), (.88, -.3), (.9, -.66), (1.2, -.66), (1.08, -.3), (.95, .22)], c, s, z)
    bild(k, [(.88, .42), (1.16, .36), (1.4, .1), (1.5, -.2), (1.36, -.24), (1.26, .02), (1.06, .22), (.9, .26)], c, s, z); bild(k, [(-.34, .46), (-.28, .76), (-.56, .98), (-.92, .86), (-.98, .5), (-.84, .22), (-.62, -.02), (-.4, .08)], m2, s, z + .003); bild(k, [(-.74, .4), (-.76, .74), (-1.0, .84), (-1.24, .7), (-1.32, .56), (-1.1, .5), (-1.24, .38), (-1.1, .28), (-.9, .3)], c, s, z + .006)
# ---------- Füße ----------
def sandale(k, bein, schuh=LED, w=1., wade=None, band=None):
    """Beine mit Riemensandalen, für Reiche mit gelbem Knöchelband"""
    for i, q in enumerate((1, -1)):
        with k.part(f'leg{i}', (q * .052, HIP, 0)): stange(k, bein, (0, -.1, 0), (0, .015, 0), .046 * w, 5, .95); stange(k, wade or bein, (0, -.17, 0), (0, -.085, 0), .036, 5, 1.12); kiste(k, schuh, (0, -.19, .018), (.07, .046, .125)); band and rohr(k, band, (0, -.147, 0), .043, .026, 5, 1.05, m=mt(band))
sb = lambda bein, schuh=LED, w=1., wade=None, band=None: lambda k: sandale(k, bein, schuh, w, wade, band)
AS = lambda c=T, z=GB, w=1., f=None, haut=None: a_(c, f, w, z and stulpe(z, 1.1, .45, .68), haut)
def nackt(haut=H63, z=BRZ, w=1.): return a_(haut, None, w, z and stulpe(z, 1.1, .5, .72), haut)      # bloßer Arm mit Reif
def kurz(c=T, haut=H63, z=None): return a_(c, None, 1.04, z and stulpe(z, 1.1, .5, .72), haut)
# ---------- Rumpf ----------
def fransen(k, y, r, c, w=1., n=8, l=.03): P = [(math.sin((i + .5) / n * TAU) * r * w, math.cos((i + .5) / n * TAU) * r * w * .84) for i in range(n + 1)]; two(k, [(x, y, z) for x, z in P] + [((P[i][0] + P[i + 1][0]) / 2 * 1.13, y - l, (P[i][1] + P[i + 1][1]) / 2 * 1.13) for i in range(n)], [(i, n + 1 + i, i + 1) for i in range(n)], c, mt(c))
def stufenrock(k, c=T, C=(GL, GB), w=1., n=3, lang=True, gurt=GB, oben=None):
    """Hemd und langer Rock aus Fransenstufen, nach unten weiter; oben = Farbe des Hemds"""
    o = oben or c; lat(k, [(.098, .23), (.112, .33), (.105, .39), (.052, .435)], o, 8, s=(w, 1, w * .8), cap=False, m=mt(o)); y0, y1 = (.045 if lang else .105), .235; h = (y1 - y0) / n
    for i in range(n): a, b = y1 - i * h, y1 - (i + 1) * h; r = .098 + .05 * (i + 1) / n; q = c if i % 2 == 0 else C[0]; lat(k, [(r * 1.04, b + .012), (r * .92, a + .006)], q, 8, s=(w, 1, w * .84), cap=False, m=mt(q)); lat(k, [(r * 1.1, b - .012), (r * 1.03, b + .016)], C[1] if q == c else WS, 8, s=(w, 1, w * .84), cap=False, jit=.07)
    rohr(k, gurt, (0, .222, 0), .104 * w, .036, 8, .97, sq=.82, m=mt(gurt))
def schaerpe(k, c=GL, saum=GB, w=1.):
    """Breite Fransenschärpe schräg über Brust und Rücken"""
    def q(x, y, o): R = .121 if y < .37 else .121 - (y - .37) * .85; return (x * w, y, math.sqrt(max(.0004, R * R - x * x)) * .84 * w * e + (.004 + o) * e)
    for e in (1, -1):
        A = [(.045, .432), (.012, .365), (-.03, .3), (-.075, .232)]; B = [(.092, .418), (.068, .35), (.03, .285), (-.02, .232)]
        for a, b, o, c in ((A, B, 0, c), ([(u[0] * .75 + v[0] * .25, u[1] * .75 + v[1] * .25) for u, v in zip(B, A)], B, .003, saum)):
            for i in range(3): V = [q(*a[i], o), q(*a[i + 1], o), q(*b[i + 1], o), q(*b[i], o)]; k.add(V, [(0, 1, 2, 3)[::e]], c, mt(c), jit=.02)
def lamellen(k, c=BRZ, c2=GL, w=1., n=4):
    """Lamellenpanzer: Reihen in Metall und Glasurblau im Wechsel"""
    for i in range(n): y = .25 + i * .165 / n; rohr(k, (c, c2)[i % 2], (0, y, 0), (.118 - .003 * i) * w, .165 / n + .004, 8, .92, sq=.8)
def kragen63(k, c=GB, c2=GL): lat(k, [(.128, .372), (.1, .418), (.056, .446)], [c2, c], 8, s=(1, 1, .86), ph=PI / 8, cap=False)
def umhang(k, c=T, l=.3, w=.125, z=-.072):
    """Umhang mit gelbem Saum und Rosette"""
    cape(k, c, mt(c), l, w, z=z); fransen_b(k, w * 1.42, .415 - l, z - .085)
def fransen_b(k, w, y, z): [fl(k, [(-w + 2 * w * i / 4, y + .004, z - (.027 if i in (2,) else .013 if i in (1, 3) else 0)), (-w + 2 * w * (i + 1) / 4, y + .004, z - (.027 if i in (1,) else .013 if i in (0, 2) else 0)), (-w + 2 * w * (i + .5) / 4, y - .038, z - .02)], GB) for i in range(4)]
def koecher(k, n=4, c=GL): stange(k, c, (.03, .19, -.13), (.085, .42, -.135), .04, 6, 1.15, m=mt(c), anfang=True); stange(k, GB, (.077, .385, -.135), (.087, .425, -.135), .049, 6, ende=True); [kiste(k, WS, (.072 + i * .018, .42 + (i % 2) * .015, -.145 + (i % 2) * .02), (.012, .055, .012), (0, 0, -.23)) for i in range(n)]
def dolch(k): stange(k, LED2, (-.03, .25, .09), (-.095, .175, .085), .017, 4, .5); stange(k, GB, (-.03, .25, .09), (-.005, .28, .092), .012, 4, ende=True)
# ---------- Kopf ----------
def flechtbart(k, c=HAAR, l=.115, kurz_=False):
    """Geflochtener Bart: Wangenbart, darunter schmaler Zopf in Stufen mit gelber Spange"""
    k.ball(c, (0, .466, .045), (.064, .05, .044), 0, 0, (0, 0, 0))
    if not kurz_: schlauch(k, [c, tint(c, 1.7), c], [(0, .468, .06), (0, .462 - l * .4, .08), (0, .462 - l * .75, .09), (0, .462 - l, .093)], [.054, .046, .036, .02], 5, 'v', ende=True); rohr(k, GB, (0, .462 - l * .72, .089), .041, .018, 5, 1.)
def kopf63(k, haut=H63, haar=HAAR, bart_=2, locken=True):
    """bart_ 0 rasiert · 1 kurzer Vollbart · 2 geflochtener Bart; locken = gerolltes Haar im Nacken"""
    head(k, haut, haar, None, hairs=False); k.ball(haar, (0, .515, -.028), (.087, .066, .068), 0, 0, (0, 0, 0)); bart_ and flechtbart(k, haar, kurz_=bart_ == 1); locken and k.ball(haar, (0, .447, -.052), (.08, .045, .042), 0, 0, (0, 0, 0))
def baender(k, c=T, y=.56, l=.26):
    """Zwei Bänder im Nacken"""
    [fl(k, [(q * .012, y, -.1), (q * .046, y, -.092), (q * .075, y - l, -.165), (q * .03, y - l * 1.06, -.172)], c) for q in (1, -1)]
def kegelhelm(k, c=BRZ, reif=GL, band=T, haut=H63, haar=HAAR, bart_=2, h=.82, ros=True, l=.26):
    """Hoher schlanker Kegelhelm: Glasurreif mit weißen Rosetten, Streifen in Spielerfarbe, Knauf, Nackenbänder"""
    kopf63(k, haut, haar, bart_); d = (0, 0, -.004); lat(k, [(.106, .54), (.108, .585)], reif, 8, d, PI / 8, cap=False, m=mt(reif)); lat(k, [(.104, .585), (.088, .632), (.079, .658), (.04, h - .06), (.012, h)], [c, band, tint(c, 1.08), c], 8, d, PI / 8, cap=False) if band != T else (lat(k, [(.104, .585), (.09, .628)], c, 8, d, PI / 8, cap=False), lat(k, [(.093, .628), (.081, .662)], T, 8, d, PI / 8, cap=False, m='t'), lat(k, [(.079, .66), (.04, h - .06), (.012, h)], [tint(c, 1.08), c], 8, d, PI / 8, cap=False)); perle(k, GB, (0, h + .004, -.004), .024)
    if ros:
        for a in (-.785, 0, .785): k.st.append(k.st[-1] @ Matrix.Rotation(a, 4, 'Y') @ Matrix.Translation((0, .5625, .1065))); bild(k, [(math.sin(i * PI / 3), math.cos(i * PI / 3)) for i in range(6)], WS, .017, .001); k.st.pop()
    l and baender(k, band, .56, l)
def zylinder(k, c=T, band=GB, haut=HC63, haar=HAAR, bart_=2, h=.76, sterne=False, oben=None):
    """Hoher Zylinderhut, nach oben leicht weiter"""
    kopf63(k, haut, haar, bart_); d = (0, 0, -.004); lat(k, [(.098, .55), (.106, h), (0, h + .012)], [c, oben or c], 9, d, PI / 9, m=mt(c)) if oben is None else (lat(k, [(.098, .55), (.106, h)], c, 9, d, PI / 9, cap=False, m=mt(c)), lat(k, [(.106, h), (0, h + .012)], oben, 9, d, PI / 9, cap=False, m=mt(oben))); [lat(k, [(r, y), (r + .001, y + .028)], band, 9, d, PI / 9, cap=False, m=mt(band)) for r, y in ((.102, .55), (.109, h - .03))]
    if sterne: [(k.st.append(k.st[-1] @ Matrix.Rotation(a, 4, 'Y') @ Matrix.Translation((0, y, .101))), stern(k, r, GB, .002), k.st.pop()) for a, y, r in ((0, (h + .57) / 2, .04), (1.396, (h + .56) / 2, .03), (-1.396, (h + .56) / 2, .03))]
def stirnband(k, c=T, haut=H63, haar=HAAR, bart_=2, ros=True):
    """Gerolltes Haar mit breitem Band und Rosette"""
    kopf63(k, haut, haar, bart_); d = (0, 0, -.006); lat(k, [(.096, .575), (.084, .618), (0, .642)], haar, 8, d, PI / 8); lat(k, [(.099, .54), (.1, .58)], c, 8, d, PI / 8, cap=False, m=mt(c)); ros and (k.st.append(k.st[-1] @ Matrix.Translation((0, .56, .0965))), bild(k, [(math.sin(i * PI / 3), math.cos(i * PI / 3)) for i in range(6)], GB, .022, .002), k.st.pop())
def kopftuch(k, c=WS, band=T, haut=HB63, haar=HAAR, bart_=1):
    """Gewickeltes Tuch mit herabhängendem Ende"""
    kopf63(k, haut, haar, bart_, False); d = (0, 0, -.006); lat(k, [(.1, .54), (.116, .575), (.1, .625), (0, .655)], [c, tint(c, .94), c], 8, d, PI / 8, m=mt(c)); lat(k, [(.113, .556), (.119, .582)], band, 8, d, PI / 8, cap=False, m=mt(band)); fl(k, [(-.07, .57, -.09), (.05, .57, -.095), (.07, .38, -.135), (-.03, .36, -.14)], c)
def schleier(k, c=T, haut=HC63, haar=HAAR2, band=GB):
    """Frauentracht: gelber Reif über langem Tuch bis zur Hüfte"""
    head(k, haut, haar, hairs=False); k.ball(haar, (0, .515, -.012), (.089, .064, .08), 0, 0, (0, 0, 0)); lat(k, [(.098, .555), (.09, .615), (0, .645)], c, 8, (0, 0, -.01), PI / 8, m=mt(c)); lat(k, [(.1, .553), (.1, .585)], band, 8, (0, 0, -.01), PI / 8, cap=False)
    P = [(-.1, .585, .015), (-.106, .588, -.055), (0, .592, -.12), (.106, .588, -.055), (.1, .585, .015), (.125, .38, .0), (.135, .4, -.08), (0, .4, -.145), (-.135, .4, -.08), (-.125, .38, .0), (.14, .19, -.11), (0, .17, -.17), (-.14, .19, -.11)]; two(k, P, [(0, 1, 8, 9), (1, 2, 7, 8), (2, 3, 6, 7), (3, 4, 5, 6), (6, 10, 11, 7), (7, 11, 12, 8)], c, mt(c))
# ---------- Schilde und Waffen ----------
RUND = lambda w, h: [(-w, -h), (w, -h), (w, h * .62), (w * .72, h * .88), (0, h), (-w * .72, h * .88), (-w, h * .62)]      # Rechteck mit rundem Kopf
def hochschild(k, p, ry, w=.115, h=.19, c=T, rand=GB, art='stern', feld=None, dy=0.):
    """Hoher Schild mit rundem Kopf; feld = Glasurfläche mit Feld in Spielerfarbe"""
    p = (p[0], p[1] + dy, p[2]); form(k, p, ry, RUND(w, h), feld or c, rand, 1.1, .02, hinten=HO2)
    with k.at(p, ry):
        if feld: bild(k, [(-w * .72, -h * .5), (w * .72, -h * .5), (w * .72, h * .42), (-w * .72, h * .42)], c, 1, .0225); [bild(k, [(-w * .8, y), (w * .8, y), (w * .8, y + h * .07), (-w * .8, y + h * .07)], GB, 1, .02) for y in (-h * .66, h * .52)]
        k.st.append(k.st[-1] @ Matrix.Translation((0, -h * .04 if feld else 0, .02))); stern(k, w * .62, WS if feld else GB, .006, GB if feld else GL) if art == 'stern' else loewe(k, w * .5, GB, WS, .006) if art == 'loewe' else None; k.st.pop()
def rohrschild(k, p, ry):
    """Leichter Schild aus Schilfbündeln mit Querbändern"""
    form(k, p, ry, RUND(.112, .18), SCH, LED, 1.08, .02, hinten=HO2)
    with k.at(p, ry): [bild(k, [(-.1, y), (.1, y), (.1, y + .05), (-.1, y + .05)], T, 1, .0215) for y in (-.12, .035)]
def turmschild(k, p, ry, s=1.):
    """Turmschild der Königswache: .75 hoch, blaue Glasurziegel, gelber Rand, Löwe auf dem Feld in Spielerfarbe, Rosetten"""
    w, h = .168 * s, .372 * s; p = (p[0] - .02, .02, p[2] + .02); form(k, p, ry, RUND(w, h), GL, GB, 1.09, .03, hinten=HO2)
    with k.at(p, ry):
        z = .031; bild(k, [(-w * .8, -h * .44), (w * .8, -h * .44), (w * .8, h * .36), (-w * .8, h * .36)], GB, 1, z - .002); bild(k, [(-w * .72, -h * .41), (w * .72, -h * .41), (w * .72, h * .33), (-w * .72, h * .33)], T, 1, z); k.st.append(k.st[-1] @ Matrix.Translation((.004, -h * .02, z))); loewe(k, w * .47, GB, WS, .004); k.st.pop()
        for x, y in ((-.5, -.68), (0, -.68), (.5, -.68), (0, .66), (-.5, .55), (.5, .55)): k.st.append(k.st[-1] @ Matrix.Translation((x * w, y * h, z - .004))); bild(k, [(math.sin(i * PI / 3), math.cos(i * PI / 3)) for i in range(6)], WS, .024 * s, .002); k.st.pop()
def speer63(k, H, L=1.0, s=1., band=T, c=EIS):
    """Speer mit schlankem Blatt und Quaste"""
    b, a = schaft(k, H, L, -.26, HO, .0135); klinge_(k, b, a, [(-.012, -.04), (.012, -.04), (.034 * s, .06 * s), (0, .22 * s), (-.034 * s, .06 * s)], c, .014); band and rohr(k, band, (b[0], b[1] - .1, b[2] - .01), .03, .07, 5, .5, (.1, 0, 0), m=mt(band)); stange(k, GB, (b[0], b[1] - .06, b[2] - .006), (b[0], b[1] - .03, b[2] - .003), .02, 5)
def lanze63(k, H, L=1.4, low=-.42, s=1.2):
    """Lange Lanze mit Wimpel"""
    b, a = schaft(k, H, L, low, HO, .014); klinge_(k, b, a, [(-.012, -.05), (.012, -.05), (.03 * s, .04 * s), (0, .2 * s), (-.03 * s, .04 * s)], EIS, .014); fl(k, [(b[0], b[1] - .05, b[2] - .006), (b[0], b[1] - .19, b[2] - .02), (b[0], b[1] - .15, b[2] - .26)], T)
def schwert63(k, H, L=1.):
    """Gerades Schwert mit gelber Parierstange und blauem Knauf"""
    with k.at(H, 0, L, .5): stange(k, GL2, (0, -.05, 0), (0, .04, 0), .017, 5); kiste(k, GB, (0, .035, 0), (.034, .024, .1), ohne=()); plate(k, [(-.022, .055), (.022, .055), (.026, .3), (0, .4), (-.026, .3)], .016, STA); perle(k, GB, (0, -.062, 0), .026)
def sichel(k, H, s=1.):
    """Sichelschwert: erst gerade, dann weit gebogen"""
    with k.at(H, 0, s, .5): stange(k, LED2, (0, -.05, 0), (0, .05, 0), .016, 5); rohr(k, GB, (0, .045, 0), .026, .024, 5); plate(k, [(-.014, .06), (.014, .06), (.016, .17), (.075, .22), (.1, .31), (.05, .42), (.062, .31), (.03, .25), (-.016, .2)], .016, STA)
def horn63(k, H): schlauch(k, [GB, WS, WS, GB], [(H[0], H[1], H[2] - .02), (H[0] - .005, H[1] + .03, H[2] + .06), (H[0] - .01, H[1] + .1, H[2] + .14), (H[0] - .01, H[1] + .2, H[2] + .14), (H[0] - .01, H[1] + .23, H[2] + .125)], [.011, .02, .034, .05, .054], 6, ende=True); stange(k, T, (H[0] - .006, H[1] + .03, H[2] + .062), (H[0] - .009, H[1] + .062, H[2] + .1), .031, 5, m='t')
def sternstab(k, H):
    """Heilerstab: Palmblattkrone, darin das Licht"""
    x, y, z = stab_(k, H, .7, c=HO); rohr(k, GL, (x, y - .05, z), .026, .05, 5, 1.2); licht(k, (x, y + .055, z), .05); [fl(k, [(x + math.cos(a) * .018, y - .01, z + math.sin(a) * .018), (x + math.cos(a + .5) * .062, y + .05, z + math.sin(a + .5) * .062), (x + math.cos(a) * .085, y + .115, z + math.sin(a) * .085), (x + math.cos(a - .5) * .062, y + .05, z + math.sin(a - .5) * .062)], GB if i % 2 else T) for i, a in enumerate((0, PI / 2, PI, -PI / 2))]
def krug63(k, H, s=1.):
    """Blau glasierter Heilkrug mit Henkel"""
    with k.at((H[0], H[1] + .02, H[2] + .045), 0, s): lat(k, [(.02, -.09), (.052, -.045), (.05, .0), (.024, .03), (.034, .055)], [GL, GL3, GB, GL], 7, cap=DARK); schlauch(k, GL, [(0, .035, -.02), (0, .03, -.07), (0, -.03, -.05)], [.009, .009, .009], 3)
def fahne63(k, H):
    """Banner mit achtstrahligem Stern, Zackensaum, Scheibe mit Strahlen als Spitze"""
    x, y, z = mast_(k, H, 1.14, c=HO2, knauf=None); k.st.append(k.st[-1] @ Matrix.Translation((x, y + .055, z))); [(k.st.append(k.st[-1] @ Matrix.Rotation(r, 4, 'Y')), stern(k, .085, GB, .004, GL), k.st.pop()) for r in (0, PI)]; k.st.pop(); stange(k, HO, (x - .19, y - .07, z + .02), (x + .19, y - .07, z + .02), .013, 4, anfang=True, ende=True); tuch(k, x, y - .07, z, .35, .4, 'gerade', T, lambda k: stern(k, .115, WS, .02, GB), GL)
    [fl(k, [(x + (i - 2) * .07 - .032, y - .465, z + .055), (x + (i - 2) * .07 + .032, y - .465, z + .055), (x + (i - 2) * .07, y - .535, z + .07)], (GB, WS)[i % 2]) for i in range(5)]
def feuertopf(k, H, s=1.): lat(k, [(.02 * s, -.085), (.06 * s, -.03), (.054 * s, .015), (.028 * s, .035), (.036 * s, .055)], [GL, T, GB, GL], 7, (H[0], H[1], H[2] + .05), cap=LED2); k.ball(0xffb04a, (H[0], H[1] + .072 * s, H[2] + .05), (.022, .036, .022), 0, m='g')
def pechfass(k): lat(k, [(.09, 0), (.115, .06), (.122, .13), (.1, .2), (.08, .23)], [GL, T, GB, GL], 9, cap=LED2); funke(k, LUNTE)
# ---------- Pferde ----------
def ross63(k, c=0x7d5334, mane=0x2a1c14, saum=GB, lang=False, zeug=GL, quaste=T, low=.3, **kw):
    """Pferd mit Quasten an Stirn und Brust, Fransendecke, gelber Saum"""
    pferd(k, c, mane, **{**dict(maehne='kurz'), **kw})
    if lang: decke(k, [(z, w, y) for z, w, y in LANG], .25, T, saum, saum); brust(k, GL, .25)
    else: decke(k, [(-.27, .122, .592), (-.02, .13, .583), (.14, .13, .583)], low, T, saum, saum); gurt(k, zeug, None)
    zaum(k, zeug); [perle(k, GB, (q * .1, .5, .25), .024) for q in (1, -1)]; stange(k, GB, (0, .765, .36), (0, .8, .362), .02, 4); quaste and schlauch(k, quaste, [(0, .795, .362), (0, .85, .365), (0, .9, .34), (0, .93, .3)], [.018, .036, .03, .003], 5, mt(quaste)); return SY
V63 = Volk(63, H63,
    bein={'*': sb(H63), 'worker': sb(HB63, LED), 'worker_1': sb(HC63, GL), 'spear': sb(HB63), 'spear_1': sb(H63, LED2, 1., None, GB), 'sword': sb(HC63, LED), 'sword_1': sb(HB63, LED2, 1.04, BRZ), 'archer': sb(HB63, LED2), 'archer_1': sb(H63, GL), 'xbow': sb(HC63, LED), 'healer': sb(HC63, GB), 'banner': sb(H63, GL, 1., None, GB), 'gunner': sb(HB63, LED2, 1.03), 'musk': sb(H63, LED), 'skirm': sb(HB63, LED), 'gren': sb(HB63, LED2, 1.05, LED), 'keg': sb(HB63, LED, 1.08)},
    arm={'*': kurz(), 'worker': nackt(HB63, None, 1.03), 'worker_1': kurz(WS, HC63, GB), 'scout': kurz(T, HB63), 'spear': kurz(T, HB63), 'spear_1': AS(T, BRZ), 'sword': kurz(T, HC63, BRZ), 'sword_1': AS(GL, BRZ, 1.04, None, HB63), 'archer': nackt(HB63), 'archer_1': AS(T, GB), 'xbow': kurz(GL, HC63, GB), 'healer': AS(WS, GB, 1.02, None, HC63), 'banner': kurz(T, H63, GB),
         'rider': kurz(T, HB63), 'rider_1': AS(T, BRZ), 'knight': AS(GL, BRZ, 1.05), 'gunner': AS(T, LED, 1., None, HB63), 'musk': AS(T, GB), 'skirm': kurz(T, HB63), 'gren': a_(LED, None, 1.08, stulpe(BRZ, 1.1), HB63), 'keg': nackt(HB63, LED, 1.12), 'drag': AS(T, GL, 1., None, HC63)},
    rumpf={'*': lambda k: stufenrock(k), 'worker': lambda k: (torso(k, HB63, 'v', T, 't', LED, 1.02), fransen(k, .1, .133, WS), strap(k, 1, WS, .04, f=1.04)), 'worker_1': lambda k: (stufenrock(k, WS, (T, GB), .97, 3, True, GL), kragen63(k)), 'scout': lambda k: (torso(k, T, 't', GL, 'v', GB, .98), fransen(k, .1, .13, GB)), 'spear': lambda k: (torso(k, T, 't', LEI, 'v', GL, 1.02), fransen(k, .1, .133, GL3)),
           'spear_1': lambda k: (stufenrock(k, T, (GL, GB), 1.02, 2), lamellen(k, BRZ, GL, 1.0)), 'sword': lambda k: (stufenrock(k, T, (WS, GB), 1.02, 2, False, GL), dolch(k)), 'sword_1': lambda k: (stufenrock(k, T, (GL, GB), 1.05, 2, False), lamellen(k, BRZ, BRZ2, 1.05, 3)), 'archer': lambda k: (torso(k, T, 't', SAF, 'v', LED, .98), fransen(k, .1, .13, WS), strap(k, -1, LED, .028, f=1.03)),
           'archer_1': lambda k: (stufenrock(k, T, (GL, GB), 1., 3), strap(k, -1, LED, .03, f=1.05)), 'xbow': lambda k: (torso(k, GL, 'v', T, 't', GB, 1.03), fransen(k, .1, .135, GB)), 'healer': lambda k: (stufenrock(k, WS, (WS, T), 1., 2, True, T), kragen63(k, T, GL)),
           'banner': lambda k: (stufenrock(k, T, (GL, GB), 1.03, 2), schaerpe(k)), 'knight': lambda k: (torso(k, T, 't', T, 't', LED2, 1.04), lamellen(k, EIS, GL, 1.03)), 'rider': lambda k: (torso(k, T, 't', LEI, 'v', GL, 1.), strap(k, 1, GB, .03, f=1.04)), 'rider_1': lambda k: (torso(k, T, 't', T, 't', GL, 1.03), lamellen(k, BRZ, GL, 1.01)),
           'gunner': lambda k: (torso(k, T, 't', GL, 'v', LED, 1.02), fransen(k, .1, .133, GB), strap(k, 1, LED, .028, f=1.05), tasche(k, LED, -1)), 'musk': lambda k: (stufenrock(k, T, (GL, GB), 1.02, 2), strap(k, 1, WS, .026, f=1.05), kiste(k, LED2, (.1, .15, -.05), (.06, .07, .08))), 'skirm': lambda k: (torso(k, T, 't', LEI, 'v', LED, .98), fransen(k, .1, .13, T), strap(k, -1, LED, .026, f=1.04)),
           'gren': lambda k: (torso(k, T, 't', LED, 'v', GB, 1.06), fransen(k, .1, .138, GB), schuerze(k, LED, .14, .24, .1, .12), strap(k, 1, LED2, .026, f=1.09)), 'drag': lambda k: (torso(k, T, 't', GL, 'v', GB, 1.02), strap(k, 1, WS, .026, f=1.05)), 'keg': lambda k: (torso(k, HB63, 'v', T, 't', LED, 1.07), schuerze(k, LED, .14, .15, .1, .13), strap(k, -1, T, .05, f=1.06, m='t'))},
    kopf={'*': lambda k: kegelhelm(k), 'worker': lambda k: stirnband(k, WS, HB63, HAAR, 1, False), 'worker_1': lambda k: schleier(k), 'scout': lambda k: kopftuch(k, WS, T, HB63, HAAR, 1), 'spear': lambda k: stirnband(k, T, HB63, HAAR, 2), 'spear_1': lambda k: kegelhelm(k, BRZ, GL, T, H63, HAAR, 2, .82), 'sword': lambda k: kegelhelm(k, BRZ2, WS, T, HC63, HAAR2, 1, .76, False, .2), 'sword_1': lambda k: kegelhelm(k, EIS, GL, T, HB63, HAAR, 2, .84),
          'archer': lambda k: stirnband(k, WS, HB63, HAAR, 1), 'archer_1': lambda k: zylinder(k, T, GB, H63, HAAR, 2, .7), 'xbow': lambda k: kopftuch(k, T, GB, HC63, HAAR4, 1), 'healer': lambda k: schleier(k, WS, HC63, HAAR3, T), 'banner': lambda k: zylinder(k, WS, GB, H63, HAAR, 2, .74, False, T), 'knight': lambda k: kegelhelm(k, EIS, GB, T, H63, HAAR, 2, .85, False, .2), 'rider': lambda k: stirnband(k, T, HB63, HAAR, 2), 'rider_1': lambda k: kegelhelm(k, BRZ, GL, T, HC63, HAAR2, 2, .82),
          'gunner': lambda k: kopftuch(k, GL, GB, HB63, HAAR, 1), 'musk': lambda k: zylinder(k, GL, GB, H63, HAAR4, 2, .7, False, T), 'skirm': lambda k: kopftuch(k, SAF, T, HB63, HAAR, 1), 'gren': lambda k: kegelhelm(k, EIS2, T, GB, HB63, HAAR, 1, .74, False, 0), 'drag': lambda k: kegelhelm(k, BRZ2, GL, T, HC63, HAAR, 1, .76, False, .18), 'keg': lambda k: kopftuch(k, WS, GL, HB63, HAAR4, 1)},
    ruecken={'*': lambda k: None, 'worker_1': lambda k: None, 'worker': lambda k: (lat(k, [(.06, .16), (.095, .24), (.1, .33), (.085, .335)], [SCH, tint(SCH, .85), GB], 7, (0, 0, -.17), cap=0x8a4a22)), 'spear_1': lambda k: umhang(k, T, .3), 'sword_1': lambda k: umhang(k, T, .28, .13), 'archer': lambda k: koecher(k, 3), 'archer_1': lambda k: koecher(k, 4, GL), 'xbow': lambda k: ruecklast(k, LED, (.13, .15, .06), .2),
             'banner': lambda k: umhang(k, GL, .32, .13), 'knight': lambda k: umhang(k, T, .19, .125, -.082), 'rider': lambda k: umhang(k, T, .17, .115), 'rider_1': lambda k: umhang(k, T, .19, .12), 'scout': lambda k: umhang(k, T, .17, .115), 'musk': lambda k: ruecklast(k, LED, (.15, .13, .06), .25), 'skirm': lambda k: kiste(k, LED, (-.03, .16, -.13), (.14, .12, .06))},
    schild={'*': hochschild, 'spear': rohrschild, 'spear_1': lambda k, p, ry: hochschild(k, p, ry, .125, .225, T, GB, 'stern', GL), 'sword': lambda k, p, ry: hochschild(k, p, ry, .108, .17, T, LED2, 'stern'), 'sword_1': lambda k, p, ry: hochschild(k, p, ry, .12, .2, T, GB, 'loewe'), 'rider': lambda k, p, ry: hochschild(k, p, ry, .095, .14, T, GL, 'stern'), 'rider_1': lambda k, p, ry: hochschild(k, p, ry, .1, .155, T, GB, 'loewe'), 'knight': lambda k, p, ry: hochschild(k, p, ry, .108, .17, T, GB, 'stern', GL)},
    speer={'*': speer63, 'spear': lambda k, H: speer63(k, H, .98, .9, None, BRZ), 'spear_1': lambda k, H: speer63(k, H, 1.12, 1.1), 'rider': lambda k, H: speer63(k, H, 1.05, .95, T, BRZ), 'rider_1': lambda k, H: speer63(k, H, 1.24, 1.1)}, klinge={'*': schwert63, 'sword_1': lambda k, H: sichel(k, H, 1.08)}, lanze=lambda k, H: lanze63(k, H),
    bogen={'*': dict(L=.27, wood=0x7c5632, rec=False, tip=WS), 'archer_1': dict(L=.32, wood=0x5a3a22, rec=True, tip=GB)}, armbrust=xbow, signal=horn63, stab=sternstab, linke={'healer': krug63, '*': lambda k, H: None}, fahne=fahne63, bombe=feuertopf,
    gewehr={'gunner': dict(L=.52, r=.022, lunte=True, stock=HO, metal=BRZ), 'musk': dict(L=.72, r=.016, lunte=True, stock=HO2, metal=BRZ2), 'skirm': dict(L=.84, r=.0125, stock=HO, metal=BRZ2), 'drag': dict(L=.44, r=.017, stock=HO2, metal=BRZ)},
    fass=pechfass,
    ross={'*': ross63, 'scout': lambda k: ross63(k, 0xc9a06a, 0x5a4028, WS, low=.34), 'rider': lambda k: ross63(k, 0x8a5a36, 0x2a1c14, WS), 'rider_1': lambda k: ross63(k, 0xd8cfc0, 0x7a7064, GB), 'knight': lambda k: (ross63(k, 0x3e2e26, 0x17100c, GB, True), rossstirn(k, BRZ))[0], 'drag': lambda k: ross63(k, 0x6a4630, 0x20160f, WS, sock=WS)},
    sitz={'*': (LEI, LED), 'scout': (HB63, LED), 'rider': (HB63, LED), 'rider_1': (GL, LED2), 'knight': (GL, BRZ2), 'drag': (GL, LED2)})
G63 = globals()
# ====================================================================== eigene Einheit: Königswache mit Turmschild
WACHE = copy.copy(V63); WACHE.schild = {'*': turmschild}; WACHE.speer = {'*': lambda k, H: speer63(k, H, 1.2, 1.35)}; WACHE.bein = {'*': sb(HB63, LED2, 1.02, None, GB)}; WACHE.arm = {'*': AS(T, GB, 1.05, None, HB63)}
WACHE.kopf = {'*': lambda k: kegelhelm(k, BRZ, GL, T, HB63, HAAR, 2, .9, True, .22)}; WACHE.rumpf = {'*': lambda k: (stufenrock(k, T, (GL, GB), 1.08, 3), lamellen(k, BRZ, GL, 1.05), schulter(k, GB))}; WACHE.ruecken = {'*': lambda k: umhang(k, T, .33, .135, -.082)}
def g63(k):
    """Palastgarde: hoher Kegelhelm mit weißem Reif"""
    kegelhelm(k, BRZ, WS, T, H63, HAAR, 2, .86, False, .28)
SPAET = copy.copy(V63); SPAET.rumpf = {**V63.rumpf, 'knight': lambda k: torso(k, T, 't', T, 't', LED2, 1.03)}; SPAET.kopf = {**V63.kopf, 'knight': lambda k: kegelhelm(k, EIS, GB, GL, H63, HAAR, 1, .82, False, 0), 'rider_1': lambda k: kegelhelm(k, BRZ, GL, T, HC63, HAAR2, 1, .8, False, 0)}; SPAET.sitz = {**V63.sitz, 'knight': (WS, LED2)}      # der Kürassier bekommt Panzer und Schweif aus spaet.py
ALL = {n: U(sparsam(figur(V63, r), G63)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f63{'_1' if r.endswith('_1') else ''}"]} | {'u_f63': U(sparsam(figur(WACHE, 'spear'), G63))} | spaete(SPAET, g63, EIS, WS, G63)
