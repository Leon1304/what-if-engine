# Trachten des Volkes 55 Äthiopier (Hochland), siehe tracht.py: weiße Schamma mit einem breiten Streifen in Spielerfarbe quer über Brust und Rücken, weite weiße Hosen, bloße Füße und Sandalen,
# runde gewölbte Fellschilde mit Messing, Sichelschwerter (Shotel), Lanzen mit breitem Blatt, schwarze Festumhänge und Kragen aus Löwenmähne bei Anführern, schlanke Pferde mit rotem Zaumzeug.
# Dazu die eigene Einheit u_f55 (Shotel-Krieger). Gesichter und Hauttöne sind je Rolle verschieden.
from tracht import *
from neuvolk import spaete, sparsam
from schlank import ringe_s as ringe, stange, schlauch, kiste
import spaet as SP
HT = dict(a=0x70452f, b=0x8a5a3c, c=0x583424, d=0xa56d47)
H55, HA55, GRAU = HT['a'], 0x1c1411, 0xb9b2a8
WE, WE2, ROT, ROT2, GE, GRU, SW, SW2 = 0xfbf6ec, 0xe4d9c2, 0xb0342a, 0x7f2420, 0xe6b03a, 0x3f7a4c, 0x2a2328, 0x443a42
LED, LED2, HO, FELL, MAE, MAE2, GO, STA, STA2, ME = 0x8a5434, 0x54321f, 0x74492c, 0x4c3428, 0xb9833c, 0x8a5a2a, 0xe0b04a, 0xdfe5ea, 0xa9b0b8, 0xd8a43e
TON = 0x3a2a26
# ---------- Rumpf ----------
def schamma(k, c=WE, st=T, w=1., lang=True, gurt=WE2, unter=None, s=1, breit=.075, ende=True):
    """Schamma: weißes Gewand, das breite Tuch mit Farbstreifen läuft von der Schulter s quer über Brust und Rücken, ein Ende hängt hinten; breite Saumborte"""
    u = unter or c; torso(k, c, mt(c), u, mt(u), gurt, w, lang); y0, r = (.05, .15) if lang else (.115, .128)
    lat(k, [(r * w * 1.012, y0 - .002), (r * w * (.95 if lang else .93), y0 + .045)], st if u != st else WE, 8, s=(1, 1, .82), cap=False, m=mt(st if u != st else WE))
    strap(k, s, WE2 if c == WE else WE, breit * 1.5, y0=.366, f=w * 1.02, o=.0); strap(k, s, st, breit, y0=.37, f=w * 1.03, o=.003, m=mt(st))
    if ende: two(k, [(s * .035, .425, -.085), (s * .125, .42, -.06), (s * .15, .16, -.135), (s * .045, .14, -.16)], [(0, 1, 2, 3)], c, mt(c)); two(k, [(s * .047, .19, -.157), (s * .146, .205, -.13), (s * .15, .155, -.139), (s * .044, .135, -.165)], [(0, 1, 2, 3)], st, mt(st))
def tunika(k, c=T, borte=WE, w=1., gurt=LED, lang=False, st=None):
    """Kurzer Rock in Spielerfarbe mit weißer Borte; st = schmales Tuch über der Schulter"""
    torso(k, c, mt(c), c, mt(c), gurt, w, lang); y0, r = (.05, .15) if lang else (.115, .128); lat(k, [(r * w * 1.012, y0 - .002), (r * w * .96, y0 + .03)], borte, 8, s=(1, 1, .82), cap=False, m=mt(borte)); two(k, [(-.03, .412, .083 * w), (.03, .412, .083 * w), (.022, .3, .094 * w), (-.022, .3, .094 * w)], [(0, 3, 2, 1)], borte, mt(borte)); st and strap(k, 1, st, .06, y0=.38, f=w * 1.02, o=.001, m=mt(st))
def kaba(k, c=SW, borte=GO, l=.31, w=.13, st=T):
    """Festumhang: dunkles Tuch mit Zackenschulter und Goldborte, breiter Farbstreifen über dem Rücken"""
    cape(k, c, mt(c), l, w, flare=1.5); y = .415 - l; two(k, [(-w * 1.52, y + .002, -.142), (0, y + .008, -.167), (w * 1.52, y + .002, -.142), (w * 1.46, y + .035, -.136), (0, y + .041, -.161), (-w * 1.46, y + .035, -.136)], [(0, 1, 4, 5), (1, 2, 3, 4)], borte, mt(borte)); two(k, [(-w * .34, .41, -.085), (w * .34, .41, -.085), (w * .5, y + .05, -.166), (-w * .5, y + .05, -.166)], [(0, 1, 2, 3)], st, mt(st))
def loewe(k, w=1., c=MAE, c2=MAE2):
    """Kragen aus Löwenmähne: zwei Kränze aus Strähnen um Schultern und Nacken"""
    tief = lambda a: math.cos(a) * (.9 if math.cos(a) > 0 else 1.22)      # hinten weiter, liegt über dem Umhang
    for r0, r1, y0, y1, n, q in ((.075, .165, .435, .335, 11, c2), (.055, .125, .462, .385, 9, c)):
        V = []; [V.extend([(math.sin(a) * r0 * w, y0, tief(a) * r0), (math.sin(a + PI / n) * r1 * w, y1 - .02 * (i % 2), tief(a + PI / n) * r1)]) for i in range(n) for a in [i * TAU / n]]; m = 2 * n; k.add(V, [(2 * i, 2 * i + 1, (2 * i + 2) % m) for i in range(n)] + [(2 * i + 1, (2 * i + 3) % m, (2 * i + 2) % m) for i in range(n)], q, jit=.12)
def guertel(k, n=6, w=1.04): lat(k, [(.104 * w, .215), (.106 * w, .262)], LED2, 8, s=(1, 1, .8), cap=False); [k.box(ME, (math.sin(a) * .109 * w, .238, math.cos(a) * .087 * w), (.018, .034, .014), (0, a, 0), b=0) for a in [(i - (n - 1) / 2) * .38 for i in range(n)]]
def panzerhemd(k, c=0xc98f5a, w=1.05): ringe(k, c, LED, 3, w); lappen(k, c, 7, w, .075, .003, .225)
# ---------- Kopf ----------
def kinnbart(k, c): k.ball(c, (0, .457, .052), (.044, .04, .032), 0, 0, (0, 0, 0))
def kopf(k, h='a', bart_=None, haar=HA55, voll=True):
    """Kopf mit dichtem runden Haar, das auch Schläfen und Nacken bedeckt"""
    head(k, HT[h], haar, None, hairs=False); bart_ and kinnbart(k, bart_); voll and k.ball(haar, (0, .548, -.034), (.114, .106, .1), 1, .04, (0, 0, 0))
def zoepfe(k, h='a', perlen=GE, bart_=None):
    """Eng geflochtene Zöpfe bis in den Nacken, Stirnband mit Perlen"""
    head(k, HT[h], HA55, None, hairs=False); bart_ and kinnbart(k, bart_); k.ball(HA55, (0, .562, -.018), (.094, .066, .088), 0, 0, (0, 0, 0)); [k.rod(HA55, (math.sin(a) * .08, .545, math.cos(a) * .078 - .012), (math.sin(a) * .122, .425, math.cos(a) * .108 - .012), .021, 4, .7) for a in (1.65, 2.25, 2.85, 3.43, 4.03, 4.63)]; lat(k, [(.09, .563), (.092, .59)], T, 8, (0, 0, .002), cap=False, m='t'); k.ball(perlen, (0, .577, .094), .017, 0)
def turban(k, h='a', c=WE, band=T, hoch=0., bart_=None, zier=None):
    """Runder Turban aus feinem Baumwolltuch, zwei Lagen, Band in Spielerfarbe"""
    head(k, HT[h], HA55, None, hairs=False); bart_ and kinnbart(k, bart_); lat(k, [(.094, .54), (.13, .565), (.132, .598), (.112, .618)], c, 8, (0, 0, -.006), PI / 8, cap=False, m=mt(c)); lat(k, [(.12, .6), (.122, .632 + hoch * .5)], band, 8, (0, 0, -.006), PI / 8, cap=False, m=mt(band)); lat(k, [(.12, .628 + hoch * .5), (.098, .66 + hoch), (.04, .675 + hoch)], tint(c, .95) if c != T else c, 8, (0, 0, -.006), PI / 8, m=mt(c)); zier and k.ball(zier, (0, .616, .118), .022, 0)
def netela(k, h='b', c=WE, st=T):
    """Feines Kopftuch der Frauen mit farbigem Rand, das bis auf die Schultern fällt"""
    head(k, HT[h], HA55, None, hairs=True); glocke(k, [(.098, .548), (.101, .6), (.07, .648), (0, .66)], c, 8, m=mt(c)); nackentuch(k, c, .592, .22, .1, .148, .05, 6, .72); lat(k, [(.105, .55), (.107, .578)], st, 8, (0, 0, -.004), cap=False, m=mt(st)); k.ball(GO, (0, .56, .104), .014, 0)
def binde(k, h='a', feder=None, bart_=None, c=T):
    """Dichtes Haar mit breiter Stirnbinde, hinten geknotet; feder = eine aufrechte Straußenfeder"""
    kopf(k, h, bart_); lat(k, [(.114, .556), (.113, .594)], c, 10, (0, 0, -.026), PI / 10, cap=False, m=mt(c), s=(1, 1, .94)); two(k, [(-.02, .59, -.142), (.025, .59, -.142), (.05, .44, -.175), (.0, .43, -.18)], [(0, 1, 2, 3)], c, mt(c)); feder and busch(k, (.035, .62, -.03), .15, .032, feder)
def maehnenhaube(k, h='a', bart_=HA55, band=T, hoch=1., n0=11):
    """Kopfschmuck der Anführer: Strähnen aus Löwenmähne stehen wie Strahlen über dem goldenen Stirnreif"""
    kopf(k, h, bart_, voll=False); k.ball(HA55, (0, .57, -.014), (.096, .075, .094), 0, 0, (0, 0, 0))
    for n, r0, y0, r1, y1, c, d, b in ((n0, .088, .578, .185, .66 + .03 * hoch, MAE2, 0, .034), (n0 - 3, .06, .61, .11, .725 + .05 * hoch, MAE, .3, .036)):
        for i in range(n): a = i * TAU / n + d; q = 1 - .12 * (i % 2); k.rod(mix(c, MAE, .35 * (i % 2)), (math.sin(a) * r0, y0, math.cos(a) * r0 - .01), (math.sin(a) * r1 * q, y1 - .03 * math.cos(a) * (d == 0), math.cos(a) * r1 * q - .02), b, 3, .12)
    lat(k, [(.1, .546), (.104, .592)], band, 8, (0, 0, -.002), PI / 8, cap=False, m=mt(band)); lat(k, [(.105, .588), (.106, .604)], GO, 8, (0, 0, -.002), PI / 8, cap=False)
def strohhut(k, h='a', bart_=None):
    """Spitzer Hut aus Stroh mit Band"""
    head(k, HT[h], HA55, None, hairs=True); bart_ and kinnbart(k, bart_); lat(k, [(.185, .552), (.1, .592), (.04, .665), (0, .69)], [0xe2c884, 0xcfae66, 0xb08c48], 10, (0, 0, -.008)); lat(k, [(.122, .584), (.092, .608)], T, 10, (0, 0, -.008), cap=False, m='t'); k.add([(math.sin(i / 10 * TAU) * .185, .55, math.cos(i / 10 * TAU) * .185 - .008) for i in range(10)], [tuple(range(10))[::-1]], 0x8f7038)
# ---------- Schilde und Waffen ----------
def fellschild(k, p, ry, r=.17, c=T, mitte=FELL, n=10, streben=4, w=.62):
    """Runder gewölbter Schild aus Büffelhaut: breiter Ring in Spielerfarbe, Messingnägel, Buckel, Rückseite Leder"""
    with k.at(p, ry):
        lat(k, [(r * 1.07, -.02), (r, .008), (r * .6, .05), (r * .24, .078), (0, .1)], [ME, c, mitte, ME], n, rx=PI / 2, cap=False, m=None); k.add([(math.sin(i / n * TAU) * r * 1.07, math.cos(i / n * TAU) * r * 1.07, -.02) for i in range(n)], [tuple(range(n))], LED2)
        for i in range(max(5, streben)): a = i * TAU / max(5, streben); x, y, d = math.sin(a) * r * .79, math.cos(a) * r * .79, r * .1; k.add([(x - d, y, .037), (x, y - d, .037), (x + d, y, .037), (x, y + d, .037)], [(0, 1, 2, 3)], ME, jit=.02)
def shotel(k, H, s=1., ang=.35, ry=.45, griff=LED2):
    """Shotel: Klinge fast als Halbkreis, vorn offen wie eine Sichel, zur Spitze verjüngt; Holzgriff mit Messingknauf"""
    with k.at(H, ry, s, ang):
        n = 9; R, cy, cz = .15, .27, .085; A = [math.radians(218 - 205 * i / n) for i in range(n + 1)]; W = [.034 + .018 * math.sin(PI * i / n) if i < n - 1 else .036 * (.8, .05)[i - n + 1] for i in range(n + 1)]
        O = [(0, .035, 0)] + [(0, cy + math.sin(a) * (R + w * .5) * 1.12, cz + math.cos(a) * (R + w * .5)) for a, w in zip(A, W)]; I = [(0, .035, .032)] + [(0, cy + math.sin(a) * (R - w * .5) * 1.12, cz + math.cos(a) * (R - w * .5)) for a, w in zip(A, W)]; m = n + 2; d = .009
        V = [(-d, y, z) for _, y, z in O] + [(d, y, z) for _, y, z in O] + [(0, y, z) for _, y, z in I]
        k.add(V, [f for i in range(m - 1) for f in ((i, i + 1, 2 * m + i + 1, 2 * m + i)[::-1], (m + i, m + i + 1, 2 * m + i + 1, 2 * m + i), (i, i + 1, m + i + 1, m + i))], STA, jit=.03)
        k.rod(griff, (0, -.07, .012), (0, .035, .016), .015, 5); k.box(ME, (0, .03, .016), (.034, .018, .07), b=0); k.ball(ME, (0, -.08, .012), .023, 0)
def lanze55(k, H, L=1., s=1., wimpel=None, gurt=T):
    """Lanze mit breitem Blatt und Messingtülle, Wicklung in Spielerfarbe"""
    b, a = schaft(k, H, L, -.26, HO, .0125); klinge_(k, b, a, [(-.012, -.03), (.012, -.03), (.044 * s, .06 * s), (.036 * s, .13 * s), (0, .27 * s), (-.036 * s, .13 * s), (-.044 * s, .06 * s)], STA, .014);  k.cyl(gurt, (b[0], b[1] - .14, b[2] - .014), .022, .09, 5, 1.1, m=mt(gurt))
    wimpel and two(k, [(b[0], b[1] - .09, b[2] - .012), (b[0], b[1] - .25, b[2] - .026), (b[0] - .015, b[1] - .2, b[2] - .2), (b[0] - .02, b[1] - .12, b[2] - .34)], [(0, 1, 2, 3)], wimpel, mt(wimpel))
def rechtecke(k, w, h, C, z=.0):
    """Ineinandergesetzte Rechtecke, das Dachbild der Felsenhalle"""
    for i, c in enumerate(C): q = 1 - i * .3; k.add([(-w * q, -h * q, z + i * .004), (w * q, -h * q, z + i * .004), (w * q, h * q, z + i * .004), (-w * q, h * q, z + i * .004)], [(0, 1, 2, 3)], c, mt(c), jit=.01)
def fahne55(k, H):
    """Hohes Tuch in Spielerfarbe mit ineinandergesetzten Rechtecken, weiß gesäumt, darüber ein Busch aus Löwenmähne"""
    x, y, z = mast_(k, H, 1.22, c=HO, knauf=GO); busch(k, (x, y - .05, z), .12, .06, MAE, 6); y -= .08; n = 3; W, h = .5, .42; F = lambda u: z - .03 * math.sin(u * 7); q = lambda u, v: (x - u, y - v, F(u))
    for i in range(n): a, b = W * i / n, W * (i + 1) / n; two(k, [q(a, 0), q(b, 0), q(b, h - .05), q(a, h - .05)], [(0, 1, 2, 3)], T, 't'); two(k, [q(a, h - .05), q(b, h - .05), q(b, h + .02), q(a, h + .02)], [(0, 1, 2, 3)], WE)
    two(k, [q(W, 0), q(W, h + .02), (x - W - .13, y - h * .5, z - .05)], [(0, 1, 2)], T, 't')
    for e in (1, -1):
        with k.at((x - W * .5, y - h * .46, z + e * .036), 0 if e > 0 else PI): rechtecke(k, .15, .13, (WE, T, GO))
def horn55(k, H): schlauch(k, 0xe9dcc0, [(H[0], H[1], H[2] - .06), (H[0], H[1] + .05, H[2] + .12), (H[0], H[1] + .16, H[2] + .24), (H[0], H[1] + .3, H[2] + .26)], [.01, .017, .028, .04], 6, ende=True); k.cyl(T, (H[0], H[1] + .055, H[2] + .125), .028, .04, 6, 1.1, (.8, 0, 0), m='t'); k.cyl(ME, (H[0], H[1] + .295, H[2] + .262), .044, .025, 6)
def stab55(k, H):
    """Heilerstab: Gabelholz mit Grasring, darin das Licht"""
    x, y, z = stab_(k, H, .6, c=HO); [k.tube(HO, [(x, y - .02, z), (x + q * .07, y + .05, z), (x + q * .05, y + .14, z)], .013, 4) for q in (1, -1)]; licht(k, (x, y + .09, z), .048); k.cyl(T, (x, y - .09, z), .022, .07, 5, m='t')
def kraeuterkorb(k, H): lat(k, [(.05, 0), (.078, .05), (.07, .065)], [ROT, GE], 7, (H[0], H[1] - .01, H[2] + .035), cap=0x6f9a4a); [k.ball(c, (H[0] + x, H[1] + .065, H[2] + .035 + z), .024, 0) for x, z, c in ((0, 0, 0x3f8246),)]
def flinte55(k, p, L=.7, r=.0145, ringe=3, **kw):
    """Lange Flinte mit Messingringen, rotem Lederriemen und Kolbenband"""
    musket(k, p, L=L, r=r, stock=kw.get('stock', 0x6a3e26), metal=kw.get('metal', 0x59626b), brass=ME, bay=kw.get('bay', False), lunte=kw.get('lunte', False)); x, y, z = p; [k.box(ME, (x, y + .009, z + L * (.22 + .19 * i)), (.04, .05, .02), b=0) for i in range(ringe)]; k.box(T, (x, y - .022, z - .115), (.04, .05, .035), b=0, m='t')
def tontopf(k, H, s=1.): lat(k, [(.02 * s, -.08), (.062 * s, -.025), (.052 * s, .025), (.024 * s, .04), (.03 * s, .062)], [TON, T, TON, GE], 7, (H[0], H[1], H[2] + .05), cap=0x1a1210); k.ball(0xffb04a, (H[0], H[1] + .078 * s, H[2] + .05), (.022, .036, .022), 0, m='g')
def bandelier(k, n=4): strap(k, -1, LED, .034, f=1.07, o=.009); [k.box(ME, (.052 - i * .034, .366 - i * .034, .1), (.013, .032, .014), (0, 0, -.75), b=0) for i in range(n)]
# ---------- Reittiere ----------
def decke55(k):
    """Lange Festdecke, breiter und höher als LANG, damit das Hinterteil nicht durchsticht"""
    k.st.append(k.st[-1] @ Matrix.Diagonal((1, 1.05, 1, 1))); decke(k, [(-.33, .115), (-.24, .142), (-.04, .135), (.18, .136), (.305, .1)], .21, T, GE, ROT); k.st.pop()
def ross55(k, c=0x7a4a30, mane=0x211714, lang=False, saum=WE, **kw):
    """Schlankes Hochlandpferd: rotes Zaumzeug mit Messingscheiben, Halsquasten, Decke mit breitem Saum, hoher Sattel"""
    pferd(k, c, mane, dick=.9, maehne='kurz', **kw); decke55(k) if lang else decke(k, [(-.24, .108), (-.1, .112), (.14, .115)], .3, T, saum, None); k.box(ROT, (0, .567, -.15), (.13, .06, .03), (-.2, 0, 0), b=0); lang or k.box(ROT, (0, .585, .11), (.05, .1, .03), (.2, 0, 0), b=0)
    zaum(k, ROT, ME); gurt(k, ROT, None if lang else ME, 3); lang or two(k, [(-.035, .785, .39), (.035, .785, .39), (.022, .7, .5), (-.022, .7, .5)], [(0, 1, 2, 3)], ROT); k.cone(T, (0, .6, .37), .035, -.12, 5, m='t'); return SY
# ---------- Tracht ----------
def bn(c=WE, h='a', schuh=None, w=1.): return lambda k: hose(k, c, schuh or HT[h], w, HT[h])
def bf(h='a', schuh=None, band=None): return lambda k: barfuss(k, HT[h], schuh, band)
zi = lambda *f: lambda k, s, E, H: [g(k, s, E, H) for g in f]
def AR(c=WE, h='a', w=1., reif=ME, ob=None):
    """Arm: Hautton der Rolle, Messingreif am Unterarm, Farbband am Oberarm"""
    f = ([stulpe(reif, 1.02, .55, .74)] if reif else []) + ([oberarm(ob, 1.03, .55, .9)] if ob else []); return a_(c, None, w, zi(*f) if f else None, HT[h])
TON_ = {'worker': 'b', 'worker_1': 'd', 'scout': 'd', 'spear': 'a', 'spear_1': 'c', 'sword': 'b', 'sword_1': 'a', 'archer': 'c', 'archer_1': 'd', 'xbow': 'a', 'rider': 'd', 'rider_1': 'b', 'knight': 'a', 'healer': 'd', 'banner': 'b', 'gunner': 'c', 'musk': 'a', 'skirm': 'd', 'gren': 'b', 'drag': 'c', 'keg': 'a'}
t_ = TON_.get
V55 = Volk(55, H55, flinte=flinte55,
    bein={'*': bn(WE, 'a'), **{r: bn(WE, h) for r, h in TON_.items()}, 'worker': bf('b'), 'spear': bf('a', LED2), 'sword': bn(WE, 'b', LED2), 'sword_1': bn(ROT2, 'a', LED2, 1.05), 'spear_1': bn(WE, 'c', LED2, 1.04), 'archer': bf('c'), 'archer_1': bn(WE, 'd', LED2), 'musk': bn(WE, 'a', None, 1.05), 'skirm': bf('d', None, WE), 'gren': bn(ROT2, 'b', LED2), 'keg': bf('a', LED2)},
    arm={'*': AR(WE), **{r: AR(WE, h) for r, h in TON_.items()}, 'worker': AR(T, 'b', 1., None), 'worker_1': AR(WE, 'd', 1., ME), 'spear': AR(HT['a'], 'a', 1.04), 'spear_1': AR(WE, 'c', 1.05, ME, T), 'sword': AR(WE, 'b', 1.02, ME, T), 'sword_1': AR(0xc98f5a, 'a', 1.06, ME), 'archer': AR(HT['c'], 'c', 1., ME), 'archer_1': AR(WE, 'd', 1., LED), 'xbow': AR(T, 'a', 1., LED), 'banner': AR(WE, 'b', 1.05, ME, T), 'knight': AR(ROT2, 'a', 1.07, GO), 'rider_1': AR(WE, 'b', 1.03, ME, T), 'gunner': AR(T, 'c', 1.02), 'skirm': AR(HT['d'], 'd', 1.02, ME), 'gren': AR(T, 'b', 1.05, LED), 'drag': AR(T, 'c'), 'keg': AR(HT['a'], 'a', 1.05, LED)},
    rumpf={'*': lambda k: schamma(k), 'worker': lambda k: (tunika(k, T, WE, 1., WE2), schuerze(k, 0xc9ad7c, .12, .13, .1, .118)), 'worker_1': lambda k: schamma(k, WE, T, 1.02, True, ROT), 'scout': lambda k: tunika(k, T, WE, .98, LED, st=WE), 'spear': lambda k: schamma(k, WE, T, 1., False, LED, unter=T), 'spear_1': lambda k: (schamma(k, WE, T, 1.04, True, LED, ende=False), guertel(k)), 'sword': lambda k: (schamma(k, WE, T, 1.02, False, ROT),), 'sword_1': lambda k: (tunika(k, T, GE, 1.05, LED), panzerhemd(k), loewe(k, 1.05)),
           'archer': lambda k: schamma(k, WE, T, .98, False, LED, unter=T), 'archer_1': lambda k: (tunika(k, T, WE, 1.02, LED), guertel(k, 4)), 'xbow': lambda k: tunika(k, T, WE, 1.02, LED, st=WE), 'healer': lambda k: schamma(k, WE, T, 1.05, True, T), 'banner': lambda k: (schamma(k, WE, T, 1.05, True, ROT, ende=False), loewe(k, .98)), 'knight': lambda k: (tunika(k, T, GE, 1.05, LED), ringe(k, ME, LED, 2, 1.07), loewe(k, 1.12)), 'rider': lambda k: schamma(k, WE, T, 1., False, ROT), 'rider_1': lambda k: (tunika(k, T, GE, 1.03, LED), guertel(k, 6)),
           'gunner': lambda k: (tunika(k, T, WE, 1.03, LED, st=WE), bandelier(k)), 'musk': lambda k: (schamma(k, WE, T, 1.03, True, LED), guertel(k)), 'skirm': lambda k: (schamma(k, WE, T, 1., False, LED, unter=T, ende=False), bandelier(k, 3)), 'gren': lambda k: (tunika(k, T, WE, 1.05, LED), schuerze(k, LED, .13, .18, .1, .125)), 'drag': lambda k: (tunika(k, T, WE, 1.02, LED), bandelier(k, 4)), 'keg': lambda k: (tunika(k, T, WE, 1.05, LED), schuerze(k, LED, .13, .16, .1, .125))},
    kopf={'*': lambda k: kopf(k), 'worker': lambda k: strohhut(k, 'b', HA55), 'worker_1': lambda k: netela(k, 'd'), 'scout': lambda k: binde(k, 'd', WE), 'spear': lambda k: binde(k, 'a'), 'spear_1': lambda k: turban(k, 'c', WE, T, .02, HA55), 'sword': lambda k: zoepfe(k, 'b', GO, HA55), 'sword_1': lambda k: maehnenhaube(k, 'a'), 'archer': lambda k: binde(k, 'c', ROT), 'archer_1': lambda k: zoepfe(k, 'd', GO), 'xbow': lambda k: turban(k, 'a', WE, T), 'healer': lambda k: netela(k, 'd', WE, T), 'banner': lambda k: turban(k, 'b', WE, T, .06, GRAU, GO), 'knight': lambda k: maehnenhaube(k, 'a', HA55, T, 1.5, 6),
          'rider': lambda k: binde(k, 'd', WE, HA55), 'rider_1': lambda k: turban(k, 'b', T, WE, .02, HA55, GO), 'gunner': lambda k: turban(k, 'c', T, WE), 'musk': lambda k: turban(k, 'a', WE, T, .03, HA55), 'skirm': lambda k: kopf(k, 'd', HA55), 'gren': lambda k: turban(k, 'b', ROT, T), 'drag': lambda k: binde(k, 'c', None, HA55, WE), 'keg': lambda k: binde(k, 'a', None, GRAU, WE)},
    ruecken={'*': lambda k: None, 'worker': lambda k: korb_(k), 'worker_1': lambda k: None, 'scout': lambda k: cape(k, WE, 'v', .25, .12, flare=1.5), 'spear_1': lambda k: cape(k, T, 't', .27, .122, flare=1.5), 'sword_1': lambda k: kaba(k, SW, GO, .3, .125), 'archer': lambda k: quiver(k, 3), 'archer_1': lambda k: quiver(k, 5), 'xbow': lambda k: k.box(LED, (.115, .12, -.05), (.035, .14, .07), b=0), 'banner': lambda k: kaba(k, SW, GO, .32, .13), 'knight': lambda k: kaba(k, SW, GO, .3, .14), 'rider_1': lambda k: cape(k, WE, 'v', .28, .13, flare=1.6),
             'musk': lambda k: None, 'skirm': lambda k: ruecklast(k, LED, (.12, .1, .06), .24), 'drag': lambda k: cape(k, WE, 'v', .24, .12, flare=1.5), 'gren': lambda k: k.box(LED, (-.12, .15, -.03), (.05, .1, .1), b=0)},
    schild={'*': lambda k, p, ry: fellschild(k, p, ry, .145), 'spear': lambda k, p, ry: fellschild(k, p, -.35, .165), 'spear_1': lambda k, p, ry: fellschild(k, p, -.35, .185, T, WE2), 'sword': lambda k, p, ry: fellschild(k, p, -.35, .16), 'sword_1': lambda k, p, ry: fellschild(k, p, -.35, .175, T, ROT2, 10, 5), 'knight': lambda k, p, ry: fellschild(k, p, ry, .155, T, ROT2, 7), 'rider': lambda k, p, ry: fellschild(k, p, ry, .14)},
    speer={'*': lanze55, 'spear_1': lambda k, H: lanze55(k, H, 1.1, 1.15), 'rider': lambda k, H: lanze55(k, H, 1.1, 1.), 'rider_1': lambda k, H: lanze55(k, H, 1.2, 1.1, T)}, klinge={'*': lambda k, H: shotel(k, H, .92), 'sword_1': lambda k, H: shotel(k, H, 1.05)}, lanze=lambda k, H: lanze55(k, H, 1.3, 1.25, T),
    bogen=dict(L=.3, wood=0x6b4327, rec=False, tip=None), armbrust=xbow, signal=horn55, stab=stab55, linke={'healer': kraeuterkorb, '*': lambda k, H: None}, fahne=fahne55, bombe=tontopf,
    gewehr={'gunner': dict(L=.54, r=.02, lunte=True, metal=0xa8803c, ringe=1), 'musk': dict(L=.76), 'skirm': dict(L=.86, ringe=3), 'drag': dict(L=.54, r=.015, ringe=2)},
    fass=lambda k: (lat(k, [(.05, 0), (.13, .07), (.125, .15), (.05, .22), (.07, .245)], [TON, T, TON, GE], 9, cap=0x1a1210), funke(k, LUNTE)),
    ross={'*': ross55, 'scout': lambda k: ross55(k, 0x9a6a44, 0x2a1d16), 'rider': lambda k: ross55(k, 0x7a4a30, 0x211714, sock=0xeee4d0), 'rider_1': lambda k: ross55(k, 0xc9b8a4, 0x5a4a42), 'knight': lambda k: (ross55(k, 0x3f2a22, 0x18100e, True), rossstirn(k, ME))[0], 'drag': lambda k: ross55(k, 0x5a382a, 0x1f1512, blesse=0xeee4d0)},
    sitz={'*': (WE, HT['a']), 'scout': (WE, HT['d']), 'rider': (WE, HT['d']), 'rider_1': (WE, LED2), 'knight': (ROT2, LED2), 'drag': (WE, HT['c'])})
def korb_(k):
    """Tragkorb mit roten Kaffeekirschen auf dem Rücken"""
    lat(k, [(.05, .16), (.085, .3), (.088, .315)], [0xb08c48, 0xe2c884], 7, (0, 0, -.145), cap=0xc8342c); [k.ball(0xd8483a, (x, .325, -.145 + z), .028, 0) for x, z in ((.03, .02), (-.035, .01), (.0, -.035))]; strap(k, 1, LED, .022, f=1.02, back=False)
G55 = globals()
# ====================================================================== eigene Einheit: Shotel-Krieger (Hieb wie u_sword, mit Schild)
from eigen import Neu
def krieger(k): schamma(k, WE, T, 1.04, False, ROT, breit=.1, ende=False); k.tube(LED2, [(-.07, .245, .1), (-.115, .19, .1), (-.105, .12, .11)], [.014, .018, .007], 4); loewe(k, .86)
def u_f55(k): sparsam(figur(Neu(V55, {'*': 'sword'}, bein=bn(WE, 'c', LED2, 1.05), arm=AR(WE, 'c', 1.07, GO, T), rumpf=krieger, kopf=lambda k: binde(k, 'c', WE, HA55), klinge=lambda k, H: shotel(k, H, 1.25, .3, .5), schild=lambda k, p, ry: fellschild(k, (p[0] - .01, p[1] + .01, p[2]), -.35, .195, T, FELL, 12, 6), ruecken=lambda k: cape(k, WE, 'v', .24, .12, flare=1.5)), 'sword'), G55)(k)
def g55(k): maehnenhaube(k, 'b', HA55, T, 1.9); SP.schildchen(k, GO, .565, .024, .04, .106)
ALL = {n: U(sparsam(figur(V55, r), G55)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f55{'_1' if r.endswith('_1') else ''}"]} | {'u_f55': U(u_f55)} | spaete(V55, g55, ME, ROT, G55)
