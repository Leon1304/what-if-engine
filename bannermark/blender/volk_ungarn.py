# Trachten des Volkes 56 Ungarn, siehe tracht.py: hohe Pelzmützen (Kalpak) mit Tuchbeutel und Reiherfeder, kurze Schnürenröcke (Dolman), über die linke Schulter gehängte Pelzjacke (Mente), bestickte Hirtenmäntel (Szűr)
# und Schafpelze (Suba), weite Leinenhosen, Schnurrbärte und Schläfenzöpfe, geschweifte Husarentartschen, Zischäggen mit Nackengeschiebe, breite Säbel, Hirtenbeil (Fokos), Reflexbögen, Pferde mit spitzer Schabracke.
# Zeichen: Pferdekopf, Tulpe, Kranich. Bewusst anders als Polen (Flügel), Kosaken (Pluderhosen, Wagen) und Österreicher (weiße Röcke, Bärenfell).
from tracht import *
import tracht as TR, copy
from neuvolk import spaete, sparsam
from schlank import ringe_s as ringe, schlauch, stange, kiste, perle, rohr
from volk_polen import szabla
import spaet as SP
H56, HB56, HC56 = 0xe0aa7c, 0xc98f62, 0xefc39c                             # drei Hauttöne
HAAR, HAAR2, HAAR3, HAAR4 = 0x2a1b13, 0x6a4024, 0xb08a52, 0xa39c94
LEI, PAP, GRU, BLA, SCHN = 0xf3ead6, 0xb8322a, 0x3f6b3c, 0x33496e, 0xf0c04a  # Leinen, Paprika, Tannengrün, Blaudruck, Schnüre
NUSS, MARD, WOLF, SCHAF, FUCHS = 0x5a3c28, 0x33241b, 0x8d857b, 0xe6dcc6, 0xa8622e      # Felle
LED, LED2, HO, EIS, EIS2, STA = 0x7a4e30, 0x3a261a, 0x8a6038, 0x9aa1a8, 0x6a7078, 0xdde2e6
def fl(k, P, c, m=None): two(k, P, [tuple(range(len(P)))], c, m or mt(c))
# ---------- Zeichen ----------
def rosskopf(k, s=.1, c=LEI, z=.006, zaum_=PAP):
    """Pferdekopf nach links blickend, als flaches Bild"""
    q = lambda P: [(x * s, y * s) for x, y in P]; zeichen(k, q([(.75, -1), (-.15, -1), (-.05, -.35), (-.2, -.1), (-.7, -.3), (-.95, -.12), (-.85, .15), (-.3, .62), (-.12, .95), (.02, .68), (.45, .4), (.7, -.2)]), c, z); zaum_ and zeichen(k, q([(-.62, -.24), (-.5, -.19), (-.44, .44), (-.56, .33)]), zaum_, z + .004)
def tulpe(k, s=.1, c=PAP, z=.006, blatt=GRU):
    """Tulpe der Stickereien: Kelch mit drei Spitzen, zwei Blätter"""
    q = lambda P: [(x * s, y * s) for x, y in P]; zeichen(k, q([(-.12, -.1), (.12, -.1), (.55, .25), (.6, .95), (.25, .55), (0, 1), (-.25, .55), (-.6, .95), (-.55, .25)]), c, z); blatt and [zeichen(k, q([(0, -.1), (0, -1), (e * .75, -.3), (e * .8, 0)])[::e], blatt, z) for e in (1, -1)]
# ---------- Rumpf ----------
def dolman(k, c=T, schn=SCHN, w=1., gurt=PAP, lang=False, rock=None, n=4, saum=None, kr=None):
    """Schnürenrock: eng, kurzer Schoß (lang = bis übers Knie), Querschnüre mit Knöpfen, Schärpe"""
    u = rock or c; torso(k, c, mt(c), u, mt(u), gurt, w, lang)
    for i in range(n): y, b = .272 + i * .036, (.05 + .007 * i) * w; two(k, [(-b, y - .012, .066 * w), (0, y - .02, .089 * w), (b, y - .012, .066 * w), (b, y + .002, .067 * w), (0, y - .003, .0885 * w), (-b, y + .002, .067 * w)], [(0, 1, 4, 5), (1, 2, 3, 4)], schn)
    y0, r = (.05, .15) if lang else (.115, .128); saum and lat(k, [(r * w * 1.05, y0 - .006), (r * w * .975, y0 + .032)], saum, 8, s=(1, 1, .82), cap=False, jit=.06, m=mt(saum)); kr and lat(k, [(.07, .412), (.058, .45)], kr, 8, s=(1, 1, .9), cap=False, m=mt(kr))
def mente(k, c=T, pelz=NUSS, s=1., schn=SCHN):
    """Pelzjacke, nur über die linke Schulter gehängt (−x), steht schräg ab; leerer Ärmel schwingt nach hinten"""
    R = [(.085, .455, .02), (.155, .43, .045), (.205, .315, .085), (.245, .185, .125)]; A = [-.95, -1.5, -2.1, -2.75, -3.35]; V = []
    for r, y, b in R:
        for a in A: V.append((math.sin(a) * r * s - .012, y - (.012 * math.cos(a * 3)), math.cos(a) * (r * .72 + b * .12) * s - .012))
    m = len(A); F = [(j * m + i, j * m + i + 1, (j + 1) * m + i + 1, (j + 1) * m + i) for j in range(3) for i in range(m - 1)]; two(k, V, F, c, mt(c))
    q = lambda a, r, y: (math.sin(a) * r * s - .012, y, math.cos(a) * (r * .74 + .012) * s - .012); two(k, [q(a, r, y) for r, y in ((.24, .21), (.262, .165)) for a in A], [(i, i + 1, m + i + 1, m + i) for i in range(m - 1)], pelz)                        # Pelzsaum
    schlauch(k, pelz, [V[0], V[m], V[2 * m], V[3 * m]], [.026, .03, .028, .022], 4, ende=True); schlauch(k, pelz, [(.03, .44, .035), (-.06, .452, .055), (-.115, .447, -.01), (-.06, .45, -.085), (.03, .44, -.085)], [.016, .03, .034, .032, .02], 4, anfang=True, ende=True)
    schlauch(k, [c, pelz], [(-.2, .37, -.07), (-.27, .24, -.13), (-.28, .19, -.14)], [.04, .036, .04], 5, ende=True); schn and two(k, [(.075, .4, .066), (.085, .385, .064), (-.045, .43, .078), (-.05, .445, .076)], [(0, 1, 2, 3)], schn)
def szuer(k, c=T, rand=LEI, l=.3, w=.14, blume=PAP, kragen_=True):
    """Bestickter Hirtenmantel: weit, Randborte, großer eckiger Kragen hinten mit Tulpe"""
    cape(k, c, mt(c), l, w, flare=1.3); two(k, [(-w * 1.29, .415 - l * .88, -.133), (0, .415 - l * .88, -.163), (w * 1.29, .415 - l * .88, -.133), (w * 1.33, .415 - l * 1.01, -.143), (0, .415 - l * 1.01, -.173), (-w * 1.33, .415 - l * 1.01, -.143)], [(0, 1, 4, 5), (1, 2, 3, 4)], rand)
    if kragen_:
        two(k, [(-.115, .436, -.078), (.115, .436, -.078), (.125, .28, -.15), (-.125, .28, -.15)], [(0, 1, 2, 3)], rand, mt(rand))
        with k.at((0, .352, -.117), PI, 1, .435): tulpe(k, .062, blume, .008)
    [two(k, [(q * .118, .43, -.05), (q * .04, .425, .062), (q * .05, .33, .088), (q * .13, .33, .02)], [(0, 1, 2, 3)], c, mt(c)) for q in (1, -1)]; [two(k, [(q * .052, .425, .0645), (q * .036, .425, .0645), (q * .046, .33, .0905), (q * .064, .33, .088)], [(0, 1, 2, 3)], rand, mt(rand)) for q in (1, -1)]
def suba(k, c=SCHAF, w=1., rand=T, l=.2):
    """Runder Schafpelz über den Schultern, zottiger Saum"""
    lat(k, [(.127, .418), (.058, .45)], rand, 9, ph=PI / 9, s=(1, 1, .86), cap=False, m=mt(rand)); lat(k, [(.168 * w, .44 - l), (.158 * w, .5 - l), (.127, .418)], [tint(c, .82), c], 9, ph=PI / 9, s=(1, 1, .86), cap=False, jit=.07)
def weste(k, c=T, hemd=LEI, w=1., rock=LEI, gurt=PAP, tul=True):
    """Weites Leinenhemd, Weste in Spielerfarbe mit Tulpen"""
    torso(k, c, mt(c), rock, mt(rock), gurt, w); kiste(k, hemd, (0, .255, .074 * w), (.045, .15, .012), ohne=(0, 3)); [tul and (k.st.append(k.st[-1] @ Matrix.Translation((q * .055, .325, .074 * w)) @ Matrix.Rotation(q * .42, 4, 'Y')), tulpe(k, .036, SCHN, .008, None), k.st.pop()) for q in (1, -1)]
def fellhaut(k, c=WOLF, l=.27, fleck=None, dz=0.):
    """Tierfell quer über die Schulter: Wolf oder Luchs, Aalstrich und Rute hinten, Pranke vorn; dz = Abstand über einem Panzer"""
    if dz: k.st.append(k.st[-1] @ Matrix.Translation((0, 0, -dz)))
    fl(k, [(-.02, .436, -.056), (.02, .436, -.056), (.012, .3, -.128), (.0, .44 - l * .8, -.146), (-.04, .44 - l * .8, -.146), (-.034, .3, -.126)], tint(c, .62)); fl(k, [(-.04, .45 - l * .8, -.142), (.0, .45 - l * .8, -.142), (.012, .37 - l * .8, -.16), (-.02, .29 - l * .8, -.172), (-.05, .37 - l * .8, -.16)], tint(c, .8))
    fl(k, [(-.13, .43, -.045), (.1, .44, -.045), (.13, .3, -.115), (.06, .43 - l, -.135), (-.02, .43 - l * .8, -.135), (-.11, .43 - l * 1.05, -.135), (-.165, .29, -.105)], c); fl(k, [(-.12, .432, -.03), (-.045, .432, .06), (.03, .31, .1), (-.01, .285, .1), (-.09, .33, .083)], c)
    fleck and [two(k, [(x - .016, y, z - .003), (x, y - .016, z - .004), (x + .016, y, z - .003), (x, y + .016, z - .002)], [(3, 2, 1, 0)], fleck) for x, y, z in ((-.07, .36, -.09), (.06, .36, -.09), (.08, .3, -.115), (-.1, .26, -.128), (.07, .24, -.13))]
    if dz: k.st.pop()
def saebel_s(k): stange(k, LED2, (-.118, .235, .05), (-.145, .07, -.12), .016, 4, .8, ende=True); stange(k, SCHN, (-.118, .235, .05), (-.112, .275, .1), .011, 4, ende=True); kiste(k, SCHN, (-.118, .225, .045), (.026, .03, .05))
def saebeltasche(k, c=T, s=1.):
    """Hängende Husarentasche in Spielerfarbe mit gelber Kante"""
    x = -.15; two(k, [(x, .2, -.1), (x, .2, -.01), (x - .012, .07, .005), (x - .012, .045, -.055), (x - .012, .07, -.115)], [(0, 1, 2, 3, 4)], SCHN); [k.add([(x + e * .003 - .001, .19, -.09), (x + e * .003 - .001, .19, -.02), (x + e * .003 - .012, .08, -.008), (x + e * .003 - .013, .06, -.055), (x + e * .003 - .012, .08, -.103)], [(0, 1, 2, 3, 4)[::-e]], c, mt(c)) for e in (1, -1)]
def koecher(k, n=4, c=LED): kiste(k, c, (.13, .1, -.04), (.05, .18, .075), (.25, 0, -.12)); kiste(k, SCHN, (.14, .235, -.08), (.054, .025, .08), (.25, 0, -.12)); [kiste(k, LEI, (.143, .27, -.11 + i * .018), (.012, .06, .012), (.25, 0, -.12)) for i in range(n)]
# ---------- Kopf ----------
def kopf56(k, haut=H56, haar=HAAR, bart_=1, zoepfe=False, haare=True):
    """bart_: 0 glatt, 1 gezwirbelter Schnurrbart, 2 langer hängender, 3 Vollbart"""
    head(k, haut, haar, haar if bart_ == 3 else None, hairs=False); haare and k.ball(haar, (0, .5, -.03), (.083, .062, .062), 0, 0, (0, 0, 0))
    if bart_ in (1, 3): two(k, [(-.075, .508, .068), (-.03, .482, .086), (0, .492, .092), (.03, .482, .086), (.075, .508, .068), (0, .474, .09)], [(0, 1, 2), (1, 5, 2), (2, 5, 3), (2, 3, 4)], haar)
    if bart_ == 2: two(k, [(-.056, .44, .072), (-.022, .49, .088), (0, .496, .092), (.022, .49, .088), (.056, .44, .072), (0, .478, .09)], [(0, 1, 5), (1, 2, 5), (2, 3, 5), (3, 4, 5)], haar)
    zoepfe and [stange(k, haar, (q * .084, .53, .03), (q * .088, .4, .05), .016, 4, .55, ende=True) for q in (1, -1)]
def reiher(k, p=(.045, .74, .06), h=.24, c=LEI, spitze=LED2, n=2, halter=SCHN):
    """Reiherfeder: schlanke geschwungene Federn an goldener Agraffe"""
    x, y, z = p; perle(k, halter, (x, y - .02, z + .012), .024)
    for i in range(n): e = i * .035; w = .022 - .003 * i; H = h * (1 - .2 * i); fl(k, [(x + e * .4, y - .02, z), (x + e + w, y + H * .5, z - .02 - e), (x + e * 1.7 + w * .8, y + H * .8, z - .055 - e), (x + e * 1.7 - w, y + H * .8, z - .055 - e), (x + e - w, y + H * .45, z - .02 - e)], c); fl(k, [(x + e * 1.7 + w * .8, y + H * .8, z - .055 - e), (x + e * 2.2 + .012, y + H, z - .11 - e), (x + e * 1.7 - w, y + H * .8, z - .055 - e)], spitze)
def kalpak(k, c=MARD, sack=T, h=.75, feder=True, haut=H56, haar=HAAR, bart_=1, zoepfe=False, w=1., n=2):
    """Hohe Pelzmütze, oben etwas weiter, farbiger Tuchbeutel fällt zur Seite"""
    kopf56(k, haut, haar, bart_, zoepfe); lat(k, [(.1 * w, .535), (.111 * w, .565), (.116 * w, h - .03), (.098 * w, h), (0, h + .008)], [c, c, tint(c, 1.15), sack], 9, (0, 0, -.006), PI / 9, jit=.07, m='v') if sack is None else (lat(k, [(.1 * w, .535), (.111 * w, .565), (.116 * w, h - .03), (.098 * w, h)], [c, c, tint(c, 1.15)], 9, (0, 0, -.006), PI / 9, jit=.07, cap=False), lat(k, [(.098 * w, h), (.05, h + .035), (0, h + .04)], sack, 9, (0, 0, -.006), PI / 9, m=mt(sack)))
    if sack: schlauch(k, sack, [(.02, h + .015, -.01), (.105, h + .005, -.03), (.145, h - .1, -.045)], [.05, .05, .022], 5, mt(sack), ende=True); perle(k, SCHN, (.148, h - .125, -.047), .02)
    feder and reiher(k, (-.045, h - .035, .095), .27, n=n)
def fellkappe(k, c=NUSS, sack=T, haut=HB56, haar=HAAR, bart_=2, h=.655, feder=None):
    """Flache runde Pelzmütze mit Tuchdeckel"""
    kopf56(k, haut, haar, bart_); lat(k, [(.1, .53), (.122, .57), (.116, .62), (.09, .635)], c, 9, (0, 0, -.006), PI / 9, cap=False, jit=.1); lat(k, [(.09, .632), (.07, h), (0, h + .02)], sack, 8, (0, 0, -.006), PI / 9, m=mt(sack)); feder and feather(k, (.085, .6, .02), .17, feder, LED2, .02, (-.4, .2, -.35))
def hirtenhut(k, c=0x2f2a2a, band=T, haut=HB56, haar=HAAR, bart_=2, r=.175, blume=PAP, feder=None):
    """Hirtenhut: runder Kopf, breite hochgebogene Krempe, Feldblume am Band"""
    kopf56(k, haut, haar, bart_); krempe(k, .555, r, c, band, .085, n=10, tip=.035); blume and [perle(k, q, p, .024) for q, p in ((blume, (.088, .592, .035)), (SCHN, (.096, .588, -.005)))]; feder and feather(k, (.08, .59, -.01), .2, feder, LED2, .022, (-.5, .2, -.3))
def sueveg(k, c=T, rand=NUSS, haut=H56, haar=HAAR, bart_=1, h=.8, zoepfe=True, feder=False, knick=0.):
    """Spitzer Filzhut der alten Zeit: hoher schlanker Kegel, aufgeschlagener Rand"""
    kopf56(k, haut, haar, bart_, zoepfe); lat(k, [(.104, .535), (.128, .555), (.116, .6)], rand, 8, (0, 0, -.006), PI / 8, cap=False, m=mt(rand), jit=.05); lat(k, [(.1, .575), (.07, .67), (.026, h - .03)], c, 8, (0, 0, -.006), PI / 8, cap=False, m=mt(c)); k.cone(c, (0, h - .032, -.006), .027, .045, 6, (-knick, 0, 0), m=mt(c)); feder and reiher(k, (.05, .6, .1), .22, n=1)
def zischaegge(k, c=EIS, busch_=T, haut=H56, haar=HAAR, bart_=2, zier=SCHN, h=.7, ringe_=3):
    """Zischägge: geriefte Glocke, Augenschirm mit Naseneisen, Wangenklappen, geschobener Nackenschutz"""
    kopf56(k, haut, haar, bart_, haare=False); lat(k, [(.102, .55), (.101, .6), (.066, .665), (.016, h)], [c, tint(c, 1.12), c], 8, (0, 0, -.004), PI / 8, cap=False); lat(k, [(.106, .542), (.107, .566)], zier, 8, (0, 0, -.004), PI / 8, cap=False)
    two(k, [(-.085, .562, .062), (0, .562, .1), (.085, .562, .062), (.075, .553, .115), (0, .55, .145), (-.075, .553, .115)], [(0, 1, 4, 5), (1, 2, 3, 4)], c); kiste(k, zier, (0, .487, .104), (.014, .1, .012)); [fl(k, [(q * .1, .545, .045), (q * .1, .545, -.03), (q * .088, .44, .03), (q * .084, .455, .058)], tint(c, .92)) for q in (1, -1)]
    for i in range(ringe_): r, y, z = .1 + .012 * i, .55 - .034 * i, -.025 - .018 * i; A = [-.95, -.35, .35, .95]; two(k, [(math.sin(a) * r, y, z - math.cos(a) * r * .8) for a in A] + [(math.sin(a) * (r + .014), y - .04, z - .018 - math.cos(a) * r * .8) for a in A], [(j, j + 1, j + 5, j + 4) for j in range(3)], (c, tint(c, .84), c)[i])
    if busch_: rohr(k, zier, (0, h - .015, -.004), .018, .04, 5); schlauch(k, busch_, [(0, h + .015, -.004), (0, h + .075, -.05), (0, h + .015, -.14), (0, h - .11, -.165)], [.018, .042, .036, .003], 5, mt(busch_))
def kopftuch(k, c=T, haut=HC56, haar=HAAR3, blume=PAP):
    """Kopftuch der Frauen, unter dem Kinn gebunden, Zipfel im Nacken, Blütenkranz"""
    head(k, haut, haar, hairs=False); lat(k, [(.098, .5), (.1, .56), (.08, .615), (0, .632)], c, 8, (0, 0, -.022), PI / 8, m=mt(c)); two(k, [(-.08, .53, -.09), (.08, .53, -.09), (.09, .42, -.1), (0, .33, -.13), (-.09, .42, -.1)], [(0, 1, 2, 3, 4)], c, mt(c)); [fl(k, [(q * .09, .53, .03), (q * .093, .47, -.02), (q * .02, .428, .06), (q * .055, .45, .07)], c, mt(c)) for q in (1, -1)]
    fl(k, [(-.07, .565, .068), (0, .585, .08), (.07, .565, .068), (.066, .6, .05), (0, .615, .06), (-.066, .6, .05)], haar); [perle(k, blume if abs(x) > .05 else SCHN, (x, y, z), .017) for x, y, z in ((-.066, .592, .064), (-.024, .61, .078), (.024, .61, .078), (.066, .592, .064))]
# ---------- Schilde und Waffen ----------
TART = [(-.95, .72), (-1, -.55), (-.55, -1), (.45, -1), (.95, -.62), (1, .5), (.72, 1.75), (.3, 1.02), (-.35, .8)]      # Husarentartsche: hintere obere Ecke lang hochgezogen (vom Reiter aus hinten)
def tartsche(k, p, ry, w=.115, c=T, rand=SCHN, bild='ross', s=1.):
    form(k, p, ry, [(-x * w, y * w) for x, y in TART[::-1]], c, rand, 1.09, .024)
    with k.at((p[0], p[1], p[2]), ry), k.at((0, -.01, .026)): rosskopf(k, w * .62, LEI) if bild == 'ross' else tulpe(k, w * .62, LEI if c == T else PAP, blatt=SCHN)
def pavese(k, p, ry, w=.115, h=.2):
    """Setzschild der Schwarzen Schar: hoch, Mittelgrat, zwei Farbfelder"""
    with k.at(p, ry):
        for e in (1, -1): V = [(e * .03, -h, .02), (e * w, -h * .92, -.012), (e * w, h * .9, -.012), (e * .03, h, .02)]; two(k, V, [(0, 1, 2, 3)], T, 't'); k.add([(e * (w - .018), -h * .92, -.004), (e * (w + .008), -h * .93, -.012), (e * (w + .008), h * .91, -.012), (e * (w - .018), h * .91, -.004)], [(0, 1, 2, 3)[::e]], SCHN)
        kiste(k, LEI, (0, -h, .014), (.06, h * 2.04, .03), ohne=(0,)); [(k.st.append(k.st[-1] @ Matrix.Translation((0, y, .044))), tulpe(k, .036, PAP, .004, GRU), k.st.pop()) for y in (-.09, .09)]
def saebel(k, H, L=1.05): szabla(k, H, L)
def fokos(k, H, L=.4):
    """Hirtenbeil: langer dünner Stiel, kleines Messingbeil mit Hammerkopf"""
    with k.at(H, 0, 1, .4): stange(k, HO, (0, -.14, 0), (0, L, 0), .012, 5, ende=True); plate(k, [(-.045, L - .045), (.02, L - .05), (.085, L - .09), (.1, L + .015), (.02, L - .005), (-.045, L - .012)], .022, 0xe2b23e); stange(k, T, (0, L - .13, 0), (0, L - .09, 0), .019, 5, m='t')
def kopja(k, H, L=1.15, low=-.3, wimpel=T, kugel=False, s=1.):
    """Lange Reiterlanze mit zweifarbigem Doppelwimpel"""
    b, a = schaft(k, H, L, low, HO, .013); klinge_(k, b, a, [(-.01, -.03), (.01, -.03), (.026 * s, .05 * s), (0, .17 * s), (-.026 * s, .05 * s)], STA, .013); kugel and k.ball(SCHN, (H[0], H[1] + .055, H[2] + .005), .036, 0)
    if wimpel:
        x, y, z = b
        for i, c in enumerate((wimpel, LEI)): y0, y1 = y - .05 - i * .075, y - .125 - i * .075; two(k, [(x, y0, z - .006), (x, y1, z - .014), (x - .02, y1 + .012 * (1 - i), z - .15), (x + .01, (y0 + y1) / 2 - .005, z - .28), (x - .02, y0 - .012 * i, z - .15)], [(0, 1, 2, 4), (2, 3, 4)], c, mt(c))
def spiess(k, H, L=1.02, s=1., band=T):
    """Spieß mit breitem Blatt und Ohren (Bärenspieß)"""
    b, a = schaft(k, H, L, -.26, HO, .0135); klinge_(k, b, a, [(-.012, -.05), (-.06, -.02), (-.055, .005), (-.016, .01), (-.036 * s, .07 * s), (0, .22 * s), (.036 * s, .07 * s), (.016, .01), (.055, .005), (.06, -.02), (.012, -.05)], STA, .014); band and stange(k, band, (b[0], b[1] - .15, b[2] - .015), (b[0], b[1] - .06, b[2] - .006), .022, 5, m=mt(band))
def pallos(k, H, L=.5): swordw(k, H, L, .04, STA, SCHN, .4)
def hirtenhorn(k, H): schlauch(k, [LEI, 0xc9ab7a, 0x5a4030], [(H[0], H[1], H[2] - .02), (H[0] - .01, H[1] + .035, H[2] + .08), (H[0] - .015, H[1] + .12, H[2] + .15), (H[0] - .01, H[1] + .2, H[2] + .16)], [.012, .02, .032, .045], 6, ende=True); stange(k, T, (H[0] - .005, H[1] + .02, H[2] + .04), (H[0] - .01, H[1] + .045, H[2] + .09), .026, 5, m='t')
def kraeuterstab(k, H):
    """Heilerstab: Hirtenstab mit Krücke, Blütenbündel, Licht"""
    x, y, z = stab_(k, H, .68, c=HO); schlauch(k, HO, [(x, y - .01, z), (x, y + .07, z + .02), (x, y + .1, z + .08), (x, y + .05, z + .12)], [.015, .016, .015, .012], 4, ende=True); licht(k, (x, y + .02, z + .085), .05); [perle(k, c, (x + q * .025, y - .05 - i * .012, z + .02), .021) for i, (q, c) in enumerate(((1, PAP), (-1, SCHN), (0, LEI)))]; [fl(k, [(x + q * .01, y - .07, z), (x + q * .035, y - .07, z), (x + q * .055, y - .27, z - .02), (x + q * .03, y - .25, z - .02)], c, mt(c)) for q, c in ((1, T), (-1, PAP))]
def kraeuterkorb(k, H): lat(k, [(.045, -.09), (.066, -.02)], 0xc79a58, 7, (H[0], H[1] - .02, H[2] + .03), cap=GRU); [perle(k, c, (H[0] + a, H[1] - .02, H[2] + .03 + b), .022) for a, b, c in ((.02, .02, PAP), (-.025, .0, SCHN), (.01, -.03, LEI))]; k.tube(0x9a6a38, [(H[0] - .06, H[1] - .04, H[2] + .03), (H[0], H[1] + .01, H[2] + .03), (H[0] + .06, H[1] - .04, H[2] + .03)], .008, 3)
def fahne56(k, H):
    """Banner der Reiter: Pferdekopf auf Spielerfarbe, gelber Saum, Zungen, darüber Rossschweif und vergoldete Kugel"""
    x, y, z = mast_(k, H, 1.18, c=HO, knauf=None); k.ball(SCHN, (x, y + .01, z), .036, 0); schlauch(k, LEI, [(x, y - .02, z), (x, y - .05, z - .06), (x, y - .2, z - .075)], [.014, .036, .003], 5); stange(k, HO, (x - .18, y - .07, z + .02), (x + .18, y - .07, z + .02), .012, 4, anfang=True, ende=True); tuch(k, x, y - .07, z, .33, .4, 'zungen', T, lambda k: rosskopf(k, .115, LEI), SCHN)
def feuertopf(k, H, s=1.): lat(k, [(.02 * s, -.08), (.058 * s, -.03), (.052 * s, .015), (.028 * s, .03), (.034 * s, .05)], [0xb0603a, T, 0xb0603a, 0x7a4028], 7, (H[0], H[1], H[2] + .05), cap=LED2); k.ball(0xffb04a, (H[0], H[1] + .066 * s, H[2] + .05), (.022, .036, .022), 0, m='g')
# ---------- Pferde ----------
def schabracke(k, c=T, saum=SCHN, fell=SCHAF, s=1., stern=True):
    """Spitze Husarenschabracke: hintere Zipfel laufen lang aus, gelbe Borte, gezacktes Schaffell unter dem Reiter"""
    P = [(.06, .584, .13), (.128, .5, .135), (.158, .34, .13), (.168, .3, -.02), (.18, .2, -.41 * s), (.142, .47, -.27), (.066, .607, -.27)]; I = [(.1595, .372, .1), (.17, .336, -.02), (.178, .262, -.33 * s), (.153, .44, -.24)]
    two(k, [(x, y, z) for x, y, z in P] + [(-x, y, z) for x, y, z in P], [(0, 1, 5, 6), (1, 2, 3, 4, 5), (7, 13, 12, 8), (8, 12, 11, 10, 9), (0, 6, 13, 7)], c, mt(c))
    for q in (1, -1):
        for a, b in ((1, 2), (2, 3), (3, 4), (4, 5)): A, B = P[a], P[b]; C, D = [tuple(u + (v - u) * .16 for u, v in zip(p, (.158, .42, -.1))) for p in (A, B)]; k.add([(q * (x + .006), y, z) for x, y, z in (A, B, D, C)], [(0, 1, 2, 3)[::-q]], saum, mt(saum), jit=.02); 
        perle(k, saum, (q * .182, .185, -.425 * s), .022)
    if fell: V = [(-.15, .44, .1), (-.125, .515, .12), (-.06, .6, .12), (.06, .6, .12), (.125, .515, .12), (.15, .44, .1), (-.158, .41, -.05), (.158, .41, -.05), (-.15, .45, -.2), (-.13, .52, -.21), (-.062, .618, -.21), (.062, .618, -.21), (.13, .52, -.21), (.15, .45, -.2)]; two(k, [(x * 1.07, y + .008, z) for x, y, z in V], [(1, 2, 10, 9), (2, 3, 11, 10), (3, 4, 12, 11), (0, 1, 9, 8, 6), (4, 5, 7, 13, 12)], fell)
def ross56(k, c=0x7a4a2c, mane=0x241812, saum=SCHN, fell=SCHAF, lang=False, quast=3, zeug=PAP, spitz=True, sattel=True, stirn=True, **kw):
    """Schlankes Husarenpferd mit kurzer Mähne, rotem Zaumzeug und spitzer Schabracke"""
    pferd(k, c, mane, **{**dict(maehne='lang'), **kw})
    if lang: decke(k, LANG, .24, T, saum, T); brust(k, T, .24)
    elif spitz: schabracke(k, T, saum, fell)
    else: decke(k, [(-.2, .115), (.14, .125)], .31, T, saum)
    zaum(k, zeug, SCHN); lang or gurt(k, zeug, quast and SCHN, quast); stirn and not lang and fl(k, [(-.03, .79, .39), (.03, .79, .39), (.022, .7, .49), (-.022, .7, .49)], zeug); return SY
bn = lambda c, s=LED2, w=1., wd=None: lambda k: hose(k, c, s, w, wd)
st = lambda c, s=LED2, cuff=None: lambda k: bootlegs(k, c, s, cuff)
AS = lambda c=T, z=SCHN, w=1., f=None, haut=None: a_(c, f, w, z and stulpe(z, 1.1, .45, .72), haut)
def hemdarm(c=LEI, w=1.1, haut=None):
    """Weiter Leinenärmel, bestickte Borte"""
    return a_(c, None, w, stulpe(PAP, 1.12, .42, .56), haut)
ALT = dict(H=HB56, haar=HAAR4)
V56 = Volk(56, H56,
    bein={'*': st(PAP), 'worker': bn(LEI, LED2, 1.12, LED2), 'worker_1': bn(BLA, LED2, 1.05), 'spear': bn(LEI, LED, 1.12, LED), 'spear_1': st(EIS2, EIS2, EIS), 'sword': st(BLA, LED2, SCHN), 'sword_1': st(PAP, EIS2, EIS), 'archer': bn(GRU, LED), 'archer_1': st(PAP, LED, SCHN), 'xbow': bn(LEI, LED2, 1.1, LED2), 'healer': lambda k: hose(k, PAP, PAP), 'banner': st(PAP, SCHN, SCHN),
          'gunner': bn(LED, LED2, 1.02), 'musk': st(BLA, LED2), 'skirm': bn(GRU, LED2, 1.02), 'gren': bn(LED, LED2, 1.06), 'keg': bn(LEI, LED2, 1.14, LED2)},
    arm={'*': AS(), 'worker': hemdarm(), 'worker_1': hemdarm(haut=HC56), 'scout': hemdarm(), 'spear': hemdarm(haut=HB56), 'spear_1': AS(EIS, SCHN, 1.02), 'sword': AS(), 'sword_1': AS(EIS2, SCHN, 1.04), 'archer': hemdarm(w=1.04), 'archer_1': AS(T, LED), 'xbow': hemdarm(haut=HB56), 'healer': hemdarm(haut=HC56), 'banner': AS(), 'knight': AS(EIS2, EIS, 1.05), 'rider': AS(), 'rider_1': AS(EIS, SCHN, 1.03),
         'gunner': AS(T, LED, haut=HB56), 'musk': AS(), 'skirm': AS(T, PAP), 'gren': a_(LED, None, 1.08, stulpe(EIS2, 1.1), HB56), 'keg': a_(HB56, None, 1.08, stulpe(LED, 1.1), HB56), 'drag': AS(T, SCHN)},
    rumpf={'*': lambda k: dolman(k), 'worker': lambda k: weste(k), 'worker_1': lambda k: (weste(k, T, LEI, 1., T, PAP), schuerze(k, BLA, .11, .15, .1, .112), [perle(k, LEI, (x, y, .125), .012) for x, y in ((-.03, .14), (.03, .14), (0, .18))]), 'scout': lambda k: weste(k, T, LEI, .98, T), 'spear': lambda k: weste(k, T, LEI, 1.02, LEI, LED),
           'spear_1': lambda k: (dolman(k, T, SCHN, 1.03, LED, False, None, 0), SP.panzer(k, EIS, 1.03)), 'sword': lambda k: (dolman(k), saebeltasche(k)), 'sword_1': lambda k: (dolman(k, T, SCHN, 1.05, PAP, False, None, 0, EIS), ringe(k, EIS2, EIS, 3, 1.05)), 'archer': lambda k: dolman(k, T, LEI, .98, LED, True, None, 2, LEI), 'archer_1': lambda k: dolman(k, T, SCHN, 1.02, PAP, True, None, 4, NUSS, NUSS),
           'xbow': lambda k: (weste(k, T, LEI, 1., T, LED, False), suba(k)), 'healer': lambda k: (torso(k, T, 't', T, 't', PAP, 1., True), schuerze(k, LEI, .13, .17, .07, .137), (k.st.append(k.st[-1] @ Matrix.Translation((0, .15, .146)) @ Matrix.Rotation(-.1, 4, 'X')), tulpe(k, .05), k.st.pop()), kiste(k, LEI, (0, .26, .072), (.05, .15, .014), ohne=(0, 3))), 'banner': lambda k: dolman(k, T, SCHN, 1.04, PAP, True, None, 4, NUSS),
           'knight': lambda k: (dolman(k, T, SCHN, 1.05, LED2, False, None, 0), SP.panzer(k, 0x4a4e56, 1.06)), 'rider': lambda k: dolman(k, T, SCHN, 1.), 'rider_1': lambda k: (dolman(k, T, SCHN, 1.03, PAP, False, None, 0), SP.panzer(k, EIS, 1.03)),
           'gunner': lambda k: (dolman(k, T, LEI, 1.03, LED, False, None, 3), strap(k, 1, LED, .028, f=1.06), tasche(k, LED, -1)), 'musk': lambda k: (dolman(k, T, SCHN, 1.02, LEI), strap(k, 1, LEI, .026, f=1.06), kiste(k, LED2, (.1, .15, -.05), (.06, .07, .08))), 'skirm': lambda k: (dolman(k, T, PAP, 1., LED, True, None, 3, GRU), strap(k, -1, LED, .026, f=1.05)),
           'gren': lambda k: (dolman(k, T, SCHN, 1.07, LED, False, None, 0), schuerze(k, LED, .14, .27, .09, .12), strap(k, 1, LED2, .026, f=1.1)), 'drag': lambda k: (dolman(k, T, LEI, 1.02), strap(k, 1, LEI, .026, f=1.06)), 'keg': lambda k: (weste(k, T, LEI, 1.07, T, LED), schuerze(k, LED, .14, .16, .1, .13))},
    kopf={'*': lambda k: kalpak(k), 'worker': lambda k: hirtenhut(k), 'worker_1': lambda k: fellkappe(k, NUSS, T, HC56, HAAR3, 1), 'scout': lambda k: hirtenhut(k, 0x4a4038, T, H56, HAAR2, 1, .15, None, LEI), 'spear': lambda k: hirtenhut(k, 0xa98a62, T, HB56, HAAR4, 2, .16, None), 'spear_1': lambda k: zischaegge(k, EIS, None, H56, HAAR2, 1, SCHN), 'sword': lambda k: kalpak(k, NUSS, T, .7, False, H56, HAAR2, 1, True), 'sword_1': lambda k: zischaegge(k, EIS, T, HB56, HAAR, 2),
          'archer': lambda k: sueveg(k, T, LEI, H56, HAAR2, 0, .76), 'archer_1': lambda k: sueveg(k, T, NUSS, HB56, HAAR, 1, .82, True, True), 'xbow': lambda k: sueveg(k, LED, T, HB56, HAAR, 2, .72, False), 'healer': lambda k: kopftuch(k), 'banner': lambda k: kalpak(k, MARD, T, .76, True, HC56, HAAR3, 1, False, 1., 1), 'knight': lambda k: zischaegge(k, 0x4a4e56, T, H56, HAAR, 1, SCHN, .72, 1), 'rider': lambda k: kalpak(k, NUSS, T, .72, True, H56, HAAR2, 1, False, 1., 1), 'rider_1': lambda k: zischaegge(k, STA, T, HB56, HAAR, 2),
          'gunner': lambda k: fellkappe(k, WOLF, T, HB56, HAAR, 3), 'musk': lambda k: kalpak(k, WOLF, T, .72, False, H56, HAAR3, 2), 'skirm': lambda k: hirtenhut(k, GRU, PAP, HC56, HAAR2, 1, .15, None, LEI), 'gren': lambda k: zischaegge(k, EIS2, None, HB56, HAAR, 3, LED), 'drag': lambda k: fellkappe(k, MARD, T, H56, HAAR, 1, .67, LEI), 'keg': lambda k: fellkappe(k, NUSS, PAP, HB56, HAAR4, 2)},
    ruecken={'*': lambda k: None, 'worker': lambda k: ruecklast(k, 0xd8b45a, (.17, .13, .08), .26), 'spear': lambda k: szuer(k), 'spear_1': lambda k: cape(k, T, 't', .3, .13, z=-.088), 'sword': lambda k: mente(k, T, NUSS, .9), 'sword_1': lambda k: fellhaut(k, WOLF, .27, None, .02), 'archer': lambda k: koecher(k, 3), 'archer_1': lambda k: (koecher(k, 4), szuer(k, T, LEI, .24, .12, PAP, False)), 'banner': lambda k: fellhaut(k, WOLF, .3), 'knight': lambda k: cape(k, T, 't', .29, .135, z=-.088),
             'rider': lambda k: mente(k, T, NUSS, .92), 'rider_1': lambda k: fellhaut(k, WOLF, .25, None, .03), 'scout': lambda k: szuer(k, T, LEI, .25, .125), 'musk': lambda k: ruecklast(k, LED, (.15, .13, .06), .25), 'skirm': lambda k: kiste(k, LED, (-.03, .16, -.13), (.14, .12, .06)), 'drag': lambda k: None},
    schild={'*': lambda k, p, ry: tartsche(k, p, ry, .105), 'spear': lambda k, p, ry: tartsche(k, p, -.35, .115, T, LEI, 'tulpe'), 'spear_1': lambda k, p, ry: pavese(k, (p[0], p[1] - .02, p[2] + .02), -.35), 'sword': lambda k, p, ry: tartsche(k, p, -.35, .11, T, SCHN), 'sword_1': lambda k, p, ry: tartsche(k, p, -.35, .125, T, EIS), 'rider': lambda k, p, ry: tartsche(k, p, ry, .1, T, SCHN, 'tulpe'), 'rider_1': lambda k, p, ry: tartsche(k, p, ry, .115, T, SCHN), 'knight': lambda k, p, ry: tartsche(k, p, ry, .115, T, EIS)},
    speer={'*': spiess, 'spear_1': lambda k, H: spiess(k, H, 1.15, 1.2), 'rider': lambda k, H: kopja(k, H, 1.15, -.3), 'rider_1': lambda k, H: kopja(k, H, 1.32, -.38, T, True, 1.1)}, klinge={'*': saebel, 'sword_1': lambda k, H: saebel(k, H, 1.18)}, lanze=lambda k, H: kopja(k, H, 1.5, -.48, T, False, 1.3),
    bogen={'*': dict(L=.27, wood=0x7a4a28, rec=True, tip=LEI), 'archer_1': dict(L=.3, wood=0x4a2c1c, rec=True, tip=SCHN)}, armbrust=xbow, signal=hirtenhorn, stab=kraeuterstab, linke={'healer': kraeuterkorb, '*': lambda k, H: None}, fahne=fahne56, bombe=feuertopf,
    gewehr={'gunner': dict(L=.52, r=.021, lunte=True, stock=HO, metal=0x8a7a58), 'musk': dict(L=.72, r=.015, lunte=True, stock=0x6a4024), 'skirm': dict(L=.84, r=.0125, stock=0x5a3420), 'drag': dict(L=.44, r=.016, stock=0x6a4024)},
    fass=lambda k: (lat(k, [(.088, 0), (.122, .07), (.122, .15), (.088, .225)], [HO, T, HO], 9, cap=LED2), [lat(k, [(.125, y), (.125, y + .016)], EIS2, 9, cap=False) for y in (.055, .15)], funke(k, LUNTE)),
    ross={'*': ross56, 'scout': lambda k: ross56(k, 0xb98a5a, 0x3a281c, LEI, None, zeug=LED, spitz=False), 'rider': lambda k: ross56(k, 0x8a5430, 0x2a1a12), 'rider_1': lambda k: ross56(k, 0xb9b2a8, 0x6d665e, SCHN, WOLF, blesse=LEI), 'knight': lambda k: (ross56(k, 0x2f2622, 0x17110e, SCHN, None, True, 0), rossstirn(k, EIS))[0], 'drag': lambda k: ross56(k, 0x4a3022, 0x1a120e, LEI, NUSS, sock=LEI)},
    sitz={'*': (PAP, LED2), 'scout': (LEI, LED2), 'rider': (BLA, LED2), 'rider_1': (PAP, SCHN), 'knight': (EIS2, EIS2), 'drag': (BLA, LED2)})
G56 = globals()
# ====================================================================== eigene Einheit: Husar
def u_f56(k):
    """Husar: hoher Kalpak mit Reiherfeder, Dolman, Pelzjacke über der linken Schulter, krummer Säbel, Schabracke mit langen Zipfeln"""
    ross56(k, 0xd9d2c8, 0x8a8278, SCHN, WOLF, blesse=None)
    with k.at((0, SY, SZ_)): dolman(k, T, SCHN, 1.03); mente(k, T, MARD, 1.08); kalpak(k, MARD, T, .79, True, H56, HAAR, 1, True); rlegs(k, PAP, LED2); saebeltasche(k)
    def R(k): H = arm(k, 1, T, 't', H56); stulpe(SCHN, 1.1, .45, .72)(k, 1, E0(1), H); saebel(k, H, 1.3)
    def L(k): H = arm(k, -1, T, 't', H56); stulpe(SCHN, 1.1, .45, .72)(k, -1, E0(-1), H); stange(k, PAP, H, (H[0] + .06, H[1] + .1, H[2] + .2), .007, 3)
    arms(k, R, L, SY, SZ_)
def g56(k):
    """Leibgardist: sehr hoher Kalpak, Agraffe, drei Reiherfedern"""
    kalpak(k, MARD, T, .82, False, HC56, HAAR2, 1, False, 1.04); perle(k, SCHN, (0, .74, .125), .032); [fl(k, [(q * .02, .74, .118), (q * .05 + .02, .9, .1), (q * .085, 1.02 - abs(q) * .05, .06), (q * .05 - .02, .9, .1)], (T if q == 0 else LEI), mt(T) if q == 0 else 'v') for q in (-1, 0, 1)]
SPAET = copy.copy(V56); SPAET.rumpf = {**V56.rumpf, 'knight': lambda k: dolman(k, T, SCHN, 1.03, LED2, False, None, 0)}; SPAET.sitz = {**V56.sitz, 'knight': (PAP, LED2)}      # der Kürassier bekommt den Panzer aus spaet.py
ALL = {n: U(sparsam(figur(V56, r), G56)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f56{'_1' if r.endswith('_1') else ''}"]} | {'u_f56': U(sparsam(u_f56, G56))} | spaete(SPAET, g56, EIS, LEI, G56)
