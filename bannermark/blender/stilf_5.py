# Neuer Bildstil: Truppen von Grünstrom (Volk 5). Blattröcke und Blattkragen, Kopfputz aus aufrechten Riesenblättern in Spielerfarbe, Blütenhüte, Panzer aus Rinde und Kaimanhaut, grüne Gesichtsbemalung, Schilde wie Seerosenblätter
#   Blender -b --factory-startup --python bannermark/blender/stilf_5.py      danach: node bannermark/tools/pack.mjs st5      Ansehen: … -- bild.png [fern] [musk …]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
S.GOLD = M_BRONZE
GR1, GR2, GR3, RINDE, RINDE2, BAST, KAIM, KAIM2, PINK, GELB = 0x5f9a3a, 0x7fb848, 0x3f7434, 0x8a6a46, 0x6a4e34, 0xe0c48e, 0x6f8f4a, 0x4d6b38, 0xe8608a, 0xf4c84a
def bunt(k, cs, P, *a, **kw):
    """rohr mit eigener Farbe je Abschnitt (gleiche Nachbarn in einem Stück)"""
    i = 0; L = len(P) - 1; C = [cs[min(j, len(cs) - 1)] for j in range(L)]
    while i < L:
        j = i + 1
        while j < L and C[j] == C[i]: j += 1
        rohr(k, C[i], P[i:j + 1], *a, **kw); i = j
def blattstueck(k, c, p, a, l, b, neig=.5, auf=False, bieg=.25, teile=3):
    """Ein Blatt ab Punkt p in Richtung a (0 = vorn): nach unten hängend oder (auf) nach oben stehend"""
    n = q(4, 3); s = 1 if auf else -1
    def P(u, v): w = b * math.sin(PI * min(1, .12 + v * .88)) ** .7 * (1 - .15 * v) if v < 1 else 0; x = (u * 2 - 1) * w * .5; r = math.sin(neig + bieg * v) * l * v; y = s * math.cos(neig + bieg * v) * l * v; f = .2 * abs(u * 2 - 1) * w; return p[0] + math.sin(a) * (r - f) + math.cos(a) * x, p[1] + y, p[2] + math.cos(a) * (r - f) - math.sin(a) * x
    gitter(k, [[P(u / 2, v / n) for u in range(3)] for v in range(n + 1)], lambda r, i, c=c: (c, (.92 if i else 1.1) * (.9 + .16 * r / n)), False, (math.sin(a), .2, math.cos(a)), True)
def blattrock(k, farben=(T, GR1, GR2), y=.29, l=.17, n=9, r=.13):
    for j in range(2):
        for i in range(n): a = (i + .5 * j) / n * TAU; blattstueck(k, farben[(i + j) % len(farben)], (math.sin(a) * r * (1 + .05 * j), y + .025 * j, math.cos(a) * r * .88 * (1 + .05 * j)), a, l * (1 - .25 * j), .085, .2)
    k_ = q(18, 9); rohr(k, BAST, [(math.sin(a) * (r + .012), y + .03, math.cos(a) * (r + .012) * .88, .012, .016) for a in [i / k_ * TAU for i in range(k_ + 1)]], 5, 1, up=(0, 1, 0), ends=(False, False))
def blattkragen(k, farben=(T, GR2), n=11, l=.13, lagen=1):
    for j in range(lagen):
        for i in range(n): a = (i + .5 * j) / n * TAU; blattstueck(k, farben[(i + j) % len(farben)], (math.sin(a) * .07, .535 - .03 * j, math.cos(a) * .062), a, l * (1 + .25 * j), .075, 1.05 - .15 * j, False, -.5)
def blattkrone(k, farben=(T, GR2, T), n=7, l=.2, weit=2.2, neig=.25, b=.07, band=BAST, y=.13):
    """Aufrechte Blätter hinter dem Stirnband"""
    with im_kopf(k), wichtig(k):
        for i in range(n): a = PI + (i - (n - 1) / 2) / max(1, n - 1) * weit * 1.35; blattstueck(k, farben[i % len(farben)], (math.sin(a) * .082, y, math.cos(a) * .082), a, l * (1 - .28 * abs(i - (n - 1) / 2) / ((n - 1) / 2)), b, neig, True, .3)
        reifband(k, band, y, .088, .015)
def bluetenhut(k, c=T, n=7, r=.17):
    """Hut aus Blütenblättern"""
    with im_kopf(k), wichtig(k): haube(k, [GR3, GR1, GR1, GR2], [(.1, .125), (.088, .16), (.05, .2), (.0, .215)]); [blattstueck(k, c, (math.sin(a) * .03, .205, math.cos(a) * .03), a, r, .1, 1.25, False, -.25) for a in [i / n * TAU for i in range(n)]]; kugel(k, GELB, (0, .212, 0), (.022, .018, .022), 8)
def blatthut(k, c=GR2, band=T, r=.16):
    """Breiter Hut aus einem Seerosenblatt"""
    with im_kopf(k), wichtig(k): haube(k, [c, tint(c, 1.08), c, tint(c, .92)], [(r, .125), (r * .6, .15), (.07, .17), (.02, .2), (0, .205)], .0, defo=lambda a, R, y: (R * (1 + .05 * math.cos(a * 7)), y + .01 * math.cos(a * 7) * R / r)); dreh(k, band, [(.096, .146), (.082, .17), (.074, .174)], q(18, 10), mt(band))
def bemalt(k, c=GR3, strich=T):
    with im_kopf(k), wichtig(k): [platte(k, cc, [(-.018, -.006), (.018, -.008), (.018, .008), (-.018, .006)], .004, (s * (.054 - .004 * j), .078 - .024 * j, .0715), (-.1, s * .62, 0), m=mt(cc)) for s in (1, -1) for j, cc in enumerate((strich, c))]
def rindenpanzer(k, c=RINDE, n=4):
    """Brustpanzer aus überlappenden Rindenplatten"""
    hemd(k, RINDE2, 1.14, 1.16, (.8, 1.1), .285, False); [platte(k, tint(c, 1.06 - .05 * j), [(-.085, -.03), (.085, -.03), (.095, .03), (-.095, .03)], .012, (0, .47 - j * .05, vorn_z(.47 - j * .05, 1.16) + .004), (-.14, 0, 0)) for j in range(n)]; platte(k, T, [(-.018, -.09), (.018, -.09), (.018, .09), (-.018, .09)], .008, (0, .4, vorn_z(.4, 1.16) + .016), (-.06, 0, 0), m=mt(T))
def rosenschild(k, H, g=.155, p=None, ry=-.4):
    """Schild wie ein Seerosenblatt mit Blüte"""
    def z(k): [platte(k, PINK, [(0, .012), (.014, .035), (0, .062), (-.014, .035)], .006, (0, 0, .004), (0, 0, i / 5 * TAU)) for i in range(5)]; kugel(k, GELB, (0, 0, .01), (.016, .016, .01), 8)
    schild(k, p or (-.045, H[1], H[2] + .05), 'rund', (g, g), ry, -.1, muster('sonne', T, GR2), GR3, .035, None, z)
GH = dict(c=0xc98f5f, haut=0xc98f5f); H1, H2, H3 = 0xb87c4e, 0x8f5c3a, 0xcf9a6a
def leib(k, haut, rock=(T, GR1, GR2), kragen=(T, GR2), **kw): nackt(k, haut); blattrock(k, rock); kragen and blattkragen(k, kragen); barfuss(k, haut)
def hm(k, haut, art='kurz', c=0x1f1916, haare=True): kopf(k, haut, c, None, haare=False); haar(k, art, c)
def drillspeer(k, H, L=.98, c=ELFEN): stange(k, H, 'dreizack', L, c=c, band=T, quaste=GR2)
# ---------- Fußvolk ----------
def speer0(k): leib(k, H1); hm(k, H1); blattkrone(k, (T, GR2, T), 5, .15, 1.5); bemalt(k); arme(k, 'steht', drillspeer, lambda k, H: rosenschild(k, H, .135), c=H1, haut=H1)
def speer1(k): leib(k, H1, (T, GR1, T), None); rindenpanzer(k); blattkragen(k, (T, GR2), 12, .13); hm(k, H1); blattkrone(k, (T, GR2, T), 9, .22, 2.5); bemalt(k); arme(k, 'steht', lambda k, H: drillspeer(k, H, 1.06, STAHL), lambda k, H: rosenschild(k, H, .17), c=H1, haut=H1, schiene=RINDE)
def keule0(k): leib(k, H2, (GR1, T, GR3), None); riemen(k, 1, BAST); perlenkragen(k); hm(k, H2, 'kurz'); blattkrone(k, (GR2, T, GR2), 5, .13, 1.3, .5); bemalt(k); arme(k, 'steht', lambda k, H: keule(k, H, .42, 'kolben'), lambda k, H: rosenschild(k, H, .135), c=H2, haut=H2)
def keule1(k): leib(k, H2, (T, GR3, T), None); rindenpanzer(k, RINDE, 4); blattkragen(k, (GR2, T), 12, .14); hm(k, H2, 'kurz'); tier_kaiman(k); bemalt(k); arme(k, 'steht', lambda k, H: keule(k, H, .46, 'stachel'), lambda k, H: rosenschild(k, H, .17), c=H2, haut=H2, schiene=RINDE)
def tier_kaiman(k, c=KAIM):
    """Kaimankopf als Haube: lange Schnauze über der Stirn, Rückenzacken"""
    with im_kopf(k), wichtig(k):
        rohr(k, c, [(0, .05, -.085, .07, .04), (0, .145, -.07, .096, .07), (0, .185, .0, .09, .05), (0, .185, .09, .062, .032), (0, .18, .2, .034, .018)], q(12, 8), q(2, 1), up=(0, 1, 0)); [kugel(k, c, (s * .05, .225, .03), (.024, .022, .026), 8) for s in (1, -1)]; [kugel(k, GELB, (s * .057, .23, .046), (.013, .013, .012), 7) for s in (1, -1)]; [platte(k, ELFEN, [(-.007, 0), (.007, 0), (0, -.026)], .006, (s * (.056 - .02 * j), .168, .1 + .036 * j), (0, s * .3, 0)) for s in (1, -1) for j in range(3)]; [dreh(k, T, [(.018, 0), (0, .038)], 5, 't', p=(0, .222 - .035 * j, -.03 - .035 * j), r=(-.3 - .3 * j, 0, 0)) for j in range(4)]
def bogen0(k): leib(k, H3, (GR1, GR2, T)); koecher(k); hm(k, H3); blattkrone(k, (GR2, T, GR2), 3, .17, .7, .3); bemalt(k); arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .36, RINDE2, BAST), c=H3, haut=H3)
def bogen1(k): leib(k, H3, (T, GR2, T), None); riemen(k, 1, BAST); koecher(k); blattkragen(k, (T, GR1), 12, .17, 2); hm(k, H3); blattkrone(k, (T, GR2, T), 7, .2, 1.8, .3); bemalt(k); arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .4, T, BAST), c=H3, haut=H3, schiene=RINDE)
def grossbogen(k): leib(k, H1, (GR3, GR1, T), None); blattumhang(k, .32); koecher(k); hm(k, H1, 'lang'); bluetenhut(k); bemalt(k); arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .5, RINDE2, T), c=H1, haut=H1, schiene=RINDE, w=1.05)
def blattumhang(k, l=.34, farben=(GR1, GR3, GR2), lagen=3, vorn=False):
    """Mantel aus überlappenden Blättern, hinten und seitlich"""
    for j in range(lagen):
        t = j / max(1, lagen - 1); n = q(11, 9); y = .53 - t * (l - .14)
        for i in range(n): a = (.9 if not vorn else .35) + (TAU - 2 * (.9 if not vorn else .35)) * (i + .5 * (j % 2)) / (n - .5); r = .085 + .07 * t; blattstueck(k, farben[(i + 2 * j) % len(farben)], (math.sin(a) * r, y, math.cos(a) * r * .92), a, .2, .1, .32, False, -.1)
def arbeiter(k): leib(k, H1, (T, GR2, GR1), None); riemen(k, 1, BAST); hm(k, H1); blatthut(k); arme(k, 'haengt', None, None, c=H1, haut=H1)
def arbeiterin(k): hemd(k, T); schoss(k, T, .1, .15, .3, 8, .05, GR2); blattrock(k, (GR1, GR2, T), .24, .15); perlenkragen(k); barfuss(k, H2); hm(k, H2, 'lang'); bluetenhut(k, PINK, 6, .11); arme(k, 'haengt', None, None, c=H2, haut=H2)
def banner_(k):
    leib(k, H1, (T, GR2, T), None); rindenpanzer(k, RINDE, 4); blattkragen(k, (T, GR2), 13, .17, 2); hm(k, H1); blattkrone(k, (T, GR2, T), 11, .24, 2.8, .02); bemalt(k)
    def z(k): blattz(k, .11, BAST)
    arme(k, 'steht', lambda k, H: banner(k, H, 'zungen', .42, .5, z, lambda k: [blattstueck(k, (T, GR2)[i % 2], (0, 0, 0), a, .12, .06, .6, True) for i, a in enumerate((0, 1.26, 2.5, 3.8, 5.))], c2=GR1), lambda k, H: horn(k, H, BAST), c=H1, haut=H1, schiene=RINDE)
def blattz(k, r, c): platte(k, c, [(0, -r), (r * .5, -r * .35), (r * .52, r * .2), (0, r), (-r * .52, r * .2), (-r * .5, -r * .35)], .008); platte(k, GR3, [(-.006, -r * .8), (.006, -r * .8), (.004, r * .7), (-.004, r * .7)], .012)
def waldschuetze(k): hemd(k, GR1); schoss(k, GR1, .13, .145, .3, 8, .04, T); schaerpe(k, T); patronengurt(k, 1, BAST) if False else patronengurt(k, 1); barfuss(k, H2); blattkragen(k, (T, GR2), 10, .14); hm(k, H2); blatthut(k, GR2, T, .15); bemalt(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ), None, c=GR1, auf=T, haut=H2)
def uferschuetze(k): leib(k, H3, (T, GR1, T), None); riemen(k, 1); riemen(k, -1, BAST); pulverhorn(k); blattkragen(k, (GR2, GR1), 10, .12); hm(k, H3); blattkrone(k, (T, T, T), 5, .14, 1.4, .3); bemalt(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ2, M_BRONZE), None, c=H3, haut=H3, schiene=RINDE)
def pirsch(k): leib(k, H2, (GR3, GR1, GR3), None); blattumhang(k, .28, (GR1, GR3, T), 2); pulverhorn(k); hm(k, H2); blattkrone(k, (GR3, GR2, GR1), 6, .15, TAU * .62, .9, .08, T); bemalt(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'buechse', HOLZ), None, c=H2, haut=H2)
def topfwerfer(k): leib(k, H1, (T, GR2, GR1), None); riemen(k, 1, BAST, .045); [topf(k, (s * .11, .24, .08)) for s in (1,)] if False else None; blattkragen(k, (T, GR1), 11, .14); hm(k, H1); tuchhaube(k); bemalt(k, ROT); arme(k, 'wurf', lambda k, H: topf(k, H), lambda k, H: korb(k, H), c=H1, haut=H1)
def tuchhaube(k, c=T):
    with im_kopf(k), wichtig(k): haube(k, [c, tint(c, 1.06), c, c], [(.094, .105), (.1, .14), (.075, .185), (.03, .206), (0, .21)]); kugel(k, c, (.0, .12, -.1), (.034, .03, .026), 8, mt(c)); [blattstueck(k, GR2, (s * .02, .12, -.11), PI + s * .5, .11, .05, .4, False) for s in (1, -1)]
def heilerin(k): robe(k, GR2, T, .02, None, BAST, .15); blattkragen(k, (GR1, T), 12, .17, 2); barfuss(k, H3); heilertasche(k); hm(k, H3, 'lang', 0x3a2418); bluetenhut(k, WEISS, 7, .15); arme(k, 'locker', lambda k, H: heilstab(k, H, art='ast'), korb, c=GR2, auf=T, haut=H3)
def fass_(k): leib(k, H2, (GR1, T, GR3), None); riemen(k, 1); riemen(k, -1); hm(k, H2, 'kurz'); tuchhaube(k); arme(k, 'fass', None, None, c=H2, haut=H2, schiene=BAST); pulverfass(k)
def federkrone(k): leib(k, H1, (T, GR2, T), None); rindenpanzer(k, RINDE, 4); blattkragen(k, (T, GR2), 13, .18, 2); perlenkragen(k); hm(k, H1); blattkrone(k, (T, PINK, T, GELB), 13, .29, 3.1, .3, .075); bemalt(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ2, M_BRONZE), None, c=H1, haut=H1, schiene=M_BRONZE)
def repetier(k): feldmantel(k, GR1, .05, MESSING, T, RINDE2); patronengurt(k, 1); patronengurt(k, -1); stiefelbeine(k, RINDE2, LED2); hm(k, H3); blatthut(k, GR3, T, .15); bemalt(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, c=GR1, auf=T, haut=H3)
def laeufer(k): nackt(k, H3); schoss(k, T, .17, .135, .29, 8, .06, BAST); blattrock(k, (GR2, GR1), .285, .09, 8); barfuss(k, H3); riemen(k, 1, T, .035); hm(k, H3, 'zopf'); blattkrone(k, (T, GR2), 4, .13, 1., .7); bemalt(k); [blattstueck(k, (T, GR2)[i % 2], (s * .085, .2, .0), s * PI / 2 + i * .9 - .45, .08, .045, .5) for s in (1, -1) for i in range(2)] if False else None; arme(k, 'steht', lambda k, H: keule(k, H, .22, 'kolben'), None, c=H3, haut=H3, schiene=T)
def kaimankrieger(k):
    hemd(k, KAIM, 1.16, 1.18, (.8, 1.1)); schoss(k, KAIM, .15, .155, .3, 9, .05, T); [platte(k, BAST, [(-.07, -.014), (.07, -.014), (.07, .014), (-.07, .014)], .008, (0, .47 - j * .042, vorn_z(.47 - j * .042, 1.18) + .004), (-.06, 0, 0)) for j in range(5)]; [dreh(k, KAIM2, [(.026, 0), (0, .05)], 5, p=(0, .5 - j * .055, hinten_z(.5 - j * .055) - .012), r=(-1.5, 0, 0)) for j in range(4)]; guertel(k, T); barfuss(k, H2); hm(k, H2); tier_kaiman(k); bemalt(k, GR3, T)
    arme(k, 'steht', lambda k, H: keule(k, H, .5, 'macuahuitl'), lambda k, H: schild(k, (-.045, H[1], H[2] + .05), 'rund', (.17, .17), -.4, -.1, muster('ring', T, KAIM), KAIM2, .05, BAST), c=H2, haut=H2, schiene=KAIM, beide=lambda k, s: [blattstueck(k, KAIM, (.0, .03, 0), s * PI / 2 + d, .1, .08, 1., False, -.4) for d in (-.6, 0, .6)])
def hinten_z(y): return -.105
def blasrohrjaeger(k): leib(k, H1, (GR1, GR2, T), (GR2, T)); rohr(k, RINDE, [(.13, .2, .03, .03, .03), (.135, .34, .03, .034, .034)], q(9, 6), 1); riemen(k, 1, BAST, .03); hm(k, H1); blattkrone(k, (T, GR2, T, GELB), 8, .18, 2.4, .5); bemalt(k); arme(k, 'blasrohr', blasrohr, None, c=H1, haut=H1, schiene=T)
def paddelkrieger(k):
    leib(k, H2, (T, GR1, GR2), None); riemen(k, 1, BAST, .04); blattkragen(k, (T, GR2), 11, .13); hm(k, H2, 'zopf'); tuchhaube(k); bemalt(k)
    def paddel(k, H):
        stange(k, H, 'blatt', .86, .2, c=RINDE, band=T); hy = H[1] + .5
        with k.at((H[0], hy, H[2])), wichtig(k): bunt(k, [RINDE, 0xa9814e, 0xb98f58, 0xa9814e, T], [(0, -.06, 0, .016, .016), (0, .02, 0, .05, .016), (0, .14, 0, .072, .014), (0, .26, 0, .055, .012), (0, .33, 0, .02, .008), (0, .36, 0, .004, .004)], q(10, 6), 1, up=(0, 0, 1))
    arme(k, 'steht', paddel, None, c=H2, haut=H2, schiene=BAST)
def laubmantel(k): leib(k, H3, (GR3, GR1, GR2), None); blattumhang(k, .4, (GR1, GR3, GR2, T), 4, True); hm(k, H3); blattkrone(k, (GR1, GR3, T, GR2), q(10, 7), .17, TAU * .7, 1.1, .085, GR3); blattkrone(k, (GR2, GR1), q(5, 3), .12, 2., .5, .07, GR3, .15); bemalt(k, GR3, GR3); arme(k, 'wurf', wurfspeer1, wurfspeere_, c=H3, haut=H3, schiene=T)
def wurfspeer1(k, H):
    """Wurfspeer waagrecht in der erhobenen Hand, Spitze nach vorn"""
    x, y, z = H
    with wichtig(k): rohr(k, RINDE, [(x, y, z - .34, .008, .008), (x, y + .01, z + .3, .009, .009)], 6, 1); rohr(k, OBS5, [(x, y + .01, z + .29, .02, .007), (x, y + .01, z + .34, .018, .006), (x, y + .01, z + .41, .002, .002)], 5, 1); rohr(k, T, [(x, y, z - .34, .004, .028), (x, y, z - .24, .004, .028)], 4, 1, 't')
OBS5 = 0x3a3c44
def wurfspeere_(k, H): wurfspeere(k, H)
FIG = volk(u_sword_f5=keule0, u_sword_f5_1=keule1, u_spear_f5=speer0, u_spear_f5_1=speer1, u_archer_f5=bogen0, u_archer_f5_1=bogen1, u_xbow_v5=grossbogen, u_worker_f5=arbeiter, u_worker_f5_1=arbeiterin, u_banner_f5=banner_, u_musk_v5=waldschuetze, u_skirm_f5=pirsch, u_gunner_f5=uferschuetze, u_gren_v5=topfwerfer, u_healer_f5=heilerin, u_keg_f5=fass_, u_guard_v5=federkrone, u_rep_f5=repetier, u_run_v5=laeufer, u_elit_v5=kaimankrieger, u_f5=blasrohrjaeger, u_sp5a_v5=paddelkrieger, u_sp5b_v5=laubmantel)
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 5, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(5, FIG)
