# Neuer Bildstil: Truppen der Inka (Volk 16) aus dem Baukasten stilkit.py: gewürfelte Unku-Hemden, Ohrscheiben, Stirnbänder, Quastenhelme, Schleudern, Liwi, Sternkeulen, Ponchos
#   Blender -b --factory-startup --python bannermark/blender/stilf_16.py [-- bild.png fern u_musk_v16 …]      danach: node bannermark/tools/pack.mjs st16 sh16
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilextra_seefahrer import kreis, balkenf, feder_, reif_, zwei, haube_ as haube
from stilextra_antike import mager
S.GOLD = M_GOLD; ROTI, GELBI, WOLL, SCHW, ERD, ERD2, GRUENI, SEILG = 0xb23a2c, 0xe3b13a, 0xf1e8d4, 0x322c30, 0x8a5a3c, 0x6a4430, 0x4f8a4a, 0xcdb37a
def unku(k, art='schach', y=.165, w=.152, c=None):
    """Knielanges gewebtes Hemd; art schach | band | streif | raute | zack | glatt. Oberteil in Spielerfarbe mit Spitze auf der Brust"""
    n = q(20, 12); Y = [.508, .482, .44, .398, .355, .312, .27, .228, .19, y]; R = []
    for t in Y:
        a, b, z = rad(t) if t >= .285 else (None, None, .003)
        if a is None: u = (.285 - t) / (.285 - y); a = .112 + (w - .112) * u; b = a * .86
        else: a *= 1.1; b *= 1.13
        R.append([(math.sin(i / n * TAU) * a, t, math.cos(i / n * TAU) * b + z) for i in range(n)])
    def f(j, i):
        g = (1.1 - .04 * j); v = min(i, n - 1 - i) < q(2, 1); jo = j < 1 or (j < 3 and v)
        if jo and art != 'glatt': return (c or T, g)
        if art == 'schach': return ((WOLL if (i + j) % 2 else SCHW), g)
        if art == 'band': return ((WOLL if j not in (5, 6, 8) else ROTI if j == 8 else (T, GELBI, ROTI, WOLL)[(i + 2 * j) % 4]), g)
        if art == 'streif': return (((c or T), WOLL, ROTI, WOLL)[i % 4], g)
        if art == 'raute': return (ROTI if j < 5 else (GELBI if (i + j) % 2 else ROTI) if j in (5, 6) else SCHW if j == 8 else ROTI, g)
        if art == 'zack': return ((SCHW if j == 8 else WOLL if (i + j // 2) % 4 < 2 and j > 4 else c or T), g)
        return ((c or T) if j < 7 else (WOLL if i % 2 else ROTI) if j == 7 else (c or T), g)
    gitter(k, R, f); zu = R[-1]; faces(k, zu, [tuple(range(n))[::-1]], [tint(SCHW, .6)], 'v')
def ohr(k, c=M_GOLD, r=.03):
    """Große Ohrscheiben der Adligen"""
    with im_kopf(k), wichtig(k): [scheibe(k, c, (s * .084, .075, .012), r, .014, 0, s * 1.2) for s in (1, -1)]
def llautu(k, c=T, feder=(WOLL,), c2=ROTI):
    """Gewickeltes Stirnband mit Federn und Quaste vorn"""
    with im_kopf(k):
        [reifband(k, x, y, .083, .016) for x, y in ((c, .112), (c2, .127))]; wichtig(k).__enter__() if 0 else None
        with wichtig(k): [rohr(k, f, [((i - (len(feder) - 1) / 2) * .03, .12, .078, .008, .005), ((i - (len(feder) - 1) / 2) * .042, .19, .078, .017, .005), ((i - (len(feder) - 1) / 2) * .05, .25, .068, .003, .003)], 6, 1, mt(f)) for i, f in enumerate(feder)]
def helm(k, c=ERD, band=T, busch=T, schild_=M_GOLD, quer=True):
    """Runder Flechthelm mit Stirnblech; quer getragener Federkamm oder Wollquaste"""
    haube(k, [tint(c, .9), c, tint(c, 1.12), c, tint(c, 1.12)], [(.088, .088), (.094, .104), (.093, .13), (.082, .158), (.055, .185), (0, .198)], .05, .13); reif_(k, band, .108, .0935, .018)
    with im_kopf(k), wichtig(k):
        schild_ and platte(k, schild_, [(-.03, -.02), (.03, -.02), (.022, .03), (-.022, .03)], .012, (0, .14, .088), (-.35, 0, 0))
        if quer: n = q(9, 5); [rohr(k, busch if i % 2 == 0 else WOLL, [(math.sin(a) * .09, .1 + math.cos(a) * .085, -.01, .01, .008), (math.sin(a) * .145, .11 + math.cos(a) * .145, -.015, .024, .01), (math.sin(a) * .165, .115 + math.cos(a) * .17, -.02, .004, .004)], 6, 1, mt(busch if i % 2 == 0 else WOLL), up=(0, 0, 1)) for i, a in enumerate([-1.15 + 2.3 * j / (n - 1) for j in range(n)])]
        elif busch is not None: kugel(k, busch, (0, .212, 0), (.032, .028, .032), 9, mt(busch)); [rohr(k, busch, [(s * .02, .2, -.02, .012, .01), (s * .05, .16, -.085, .012, .01), (s * .055, .1, -.1, .004, .004)], 6, 1, mt(busch)) for s in (1, -1)]
def chullo(k, c=ROTI, c2=WOLL, c3=T):
    """Strickmütze mit Ohrenklappen und Bommel"""
    haube(k, [c, c2, c, c3, c, c], [(.084, .1), (.088, .115), (.087, .128), (.08, .15), (.062, .175), (.03, .2), (0, .208)], .03, .14)
    with im_kopf(k): [(platte(k, c, [(-.026, .03), (.026, .03), (.016, -.03), (0, -.05), (-.016, -.03)], .01, (s * .08, .075, .0), (0, s * 1.5, 0), m=mt(c)), rohr(k, c3, [(s * .083, .03, .0, .006, .006), (s * .085, -.03, .01, .006, .006)], 5, 1, mt(c3))) for s in (1, -1)]; kugel(k, c3, (0, .212, 0), (.024, .022, .024), 8, mt(c3))
def montera(k, c=ROTI, rand=T, feder=None):
    """Flacher breiter Filzhut der Anden mit Fransen"""
    haube(k, [tint(c, .8), c, c, tint(c, 1.1), c], [(.15, .122), (.152, .132), (.09, .138), (.078, .168), (.05, .178), (0, .18)], 0, 0); reif_(k, rand, .137, .087, .018)
    with im_kopf(k): n = q(16, 8); [rohr(k, GELBI if i % 2 else rand, [(math.sin(a) * .148, .126, math.cos(a) * .15, .008, .006), (math.sin(a) * .152, .1, math.cos(a) * .155, .005, .004)], 5, 1, mt(GELBI if i % 2 else rand)) for i, a in enumerate([j / n * TAU for j in range(n)])]
    feder is not None and feder_(k, feder, .17, .8)
def sonne_(k, r, z=.006):
    """Sonnenscheibe als Zeichen"""
    O = [(math.sin(i * PI / 10) * r * (1. if i % 2 == 0 else .66), math.cos(i * PI / 10) * r * (1. if i % 2 == 0 else .66)) for i in range(20)]
    with wichtig(k): faces(k, [(x, y, z) for x, y in O[::-1]], [tuple(range(20))], [rgb(M_GOLD)], 'v'); faces(k, [(x, y, z + .004) for x, y in kreis(r * .5, 12)[::-1]], [tuple(range(12))], [tint(M_GOLD, 1.3)], 'v')
def brustsonne(k, r=.05, y=.42): strang(k, ROTI, [(-.07, .5, .05), (0, y + r * .6, vorn_z(y) + .016), (.07, .5, .05)], .006); k.st.append(k.st[-1] @ Matrix_t(0, y, vorn_z(y) + .012)); scheibe(k, M_GOLD, (0, 0, 0), r * .9, .008); sonne_(k, r, .012); k.st.pop()
def Matrix_t(x, y, z):
    from mathutils import Matrix; return Matrix.Translation((x, y, z))
def quipu_(k, s=1):
    """Knotenschnüre am Gürtel"""
    with wichtig(k): [rohr(k, c, [(s * (.05 + .018 * i), .285, .1 - .008 * i, .006, .006), (s * (.055 + .019 * i), .19 - .02 * (i % 2), .128 - .008 * i, .007, .007), (s * (.055 + .019 * i), .165 - .02 * (i % 2), .128 - .008 * i, .003, .003)], 5, 1, mt(c)) for i, c in enumerate((ROTI, WOLL, T, GELBI))]
def beine_i(k, haut=HAUT_BRAUN, qu=ROTI, schuh=SEILG): barfuss(k, haut, None, qu, 0x8f6c42)
def stab_stern(k, H, L=.3, tief=.08, c=M_BRONZE, an=.55, gross=1.):
    """Sternkeule: sechszackiger Bronzestern auf dem Schaft"""
    with k.at(H, 0, 1, an):
        rohr(k, HOLZ2, [(0, -tief, 0, .0125, .0125), (0, L, 0, .0135, .0135)], 8, 1, 'v', (.8, 1.1)); rohr(k, T, [(0, L * .55, 0, .018, .018), (0, L * .55 + .06, 0, .018, .018)], 8, 1, 't')
        with wichtig(k): dreh(k, c, [(.02, L - .035), (.034, L - .025), (.034, L + .03), (.014, L + .05), (0, L + .052)], 8); [dreh(k, tint(c, 1.15), [(.018, 0), (.016, .022), (0, .05)], 4, p=(math.sin(a) * .028 * gross, L, math.cos(a) * .028 * gross), r=(PI / 2, 0, 0) if 0 else (PI / 2 * math.cos(a), 0, -PI / 2 * math.sin(a)), s=(gross, gross, gross)) for a in [i / 6 * TAU for i in range(6)]]
def goldbeil(k, H):
    """Goldenes Halbmondbeil der Ohrscheibenträger mit Federquaste"""
    axt(k, H, .44, 'breit', M_GOLD, HOLZ2, an=.42, doppel=True, s=.95, tief=.14)
    with k.at(H, 0, 1, .42), wichtig(k): kugel(k, M_GOLD, (0, .5, 0), (.02, .03, .02), 7); [rohr(k, c, [(0, .33, 0, .01, .01), (e * .03, .27, -.02, .016, .008), (e * .04, .21, -.03, .003, .003)], 6, 1, mt(c)) for e, c in ((1, ROTI), (-1, WOLL))]
def schleuder(k, H, glut=False):
    """Geflochtene Wollschleuder mit Stein in der Tasche"""
    x, y, z = H
    with wichtig(k): [strang(k, c, [(x + e * .004, y + .01, z + .01), (x + .012 + e * .012, y - .1, z + .02), (x + .02 + e * .022, y - .19, z + .03)], .0075) for c, e in ((WOLL, 1), (ROTI, -1))]; rohr(k, ERD, [(x - .012, y - .185, z + .03, .012, .02), (x + .02, y - .215, z + .03, .02, .036), (x + .052, y - .185, z + .03, .012, .02)], 7, 1); kugel(k, 0xff7a2a if glut else 0x9a958c, (x + .02, y - .19, z + .03), (.03, .027, .034), 8, 'g' if glut else 'v')
def liwi(k, H):
    """Drei Steine an Schnüren"""
    x, y, z = H
    with wichtig(k):
        for i, (dx, dy, dz) in enumerate(((.03, -.2, .05), (.09, -.15, -.01), (-.02, -.235, .0))): strang(k, SEILG, [(x, y + .01, z + .01), (x + dx * .6, y + dy * .5, z + dz * .6 + .01), (x + dx, y + dy, z + dz)], .006); kugel(k, (0xa9a297, 0x8d877d, ROTI)[i], (x + dx, y + dy - .02, z + dz), (.03, .032, .03), 9)
def viereck(k, H, art='zacken', g=(.125, .135), fransen=True):
    """Quadratischer Schild mit gewebter Decke und Fransen"""
    def m(k):
        b = g[0] * .9
        with wichtig(k): [faces(k, [(-b, y0, .004), (b, y0, .004), (b, y1, .004), (-b, y1, .004)], [(0, 1, 2, 3)], [rgb(c)], 'v') for y0, y1, c in ((.06, .085, WOLL), (-.085, -.06, WOLL))]; art == 'sonne' and sonne_(k, .055, .008); art == 'stufe' and [faces(k, [(x * b, y * .05, .006) for x, y in P], [tuple(range(len(P)))], [rgb(c)], 'v') for P, c in (([(-.9, -1), (-.1, -1), (-.1, -.3), (-.36, -.3), (-.36, .3), (-.63, .3), (-.63, 1), (-.9, 1)], ROTI), ([(.1, 1), (.1, .3), (.36, .3), (.36, -.3), (.63, -.3), (.63, -1), (.9, -1), (.9, 1)][::-1][::-1], GELBI))]
        if fransen: n = q(7, 4); [faces(k, [(x - .012, -g[1] * 1.02, .0), (x + .012, -g[1] * 1.02, .0), (x + .008, -g[1] * 1.45, .004), (x - .008, -g[1] * 1.45, .004)], [(3, 2, 1, 0), (0, 1, 2, 3)][::-1], [rgb(c)] * 2, mt(c)) for i in range(n) for x, c in ((-g[0] * .85 + g[0] * 1.7 * i / (n - 1), (ROTI, WOLL, GELBI)[i % 3]),)]
    schild(k, (-.045, H[1], H[2] + .05), 'eck', g, farben=T, rand=M_GOLD if art == 'sonne' else ERD2, wolb=.018, buckel=None, zeichen=m)
def rund_(k, H): schild(k, (-.045, H[1], H[2] + .05), 'rund', (.13, .13), farben=muster('ringe', T, WOLL, ROTI), rand=ERD2, wolb=.03, buckel=M_BRONZE)
NA = dict(c=HAUT_BRAUN, haut=HAUT_BRAUN)
def nackte(h, **kw): return dict(dict(c=h, haut=h, schiene=ROTI), **kw)
# ---------- Fußvolk ----------
def chuki(k, stufe=0):
    """Speerträger: Schachbrett-Unku und Flechthelm; aufgewertet Steppwams, Bronzebrust und Sonnenschild"""
    h = HAUT_BRAUN if not stufe else HAUT_ROTBRAUN; nackt(k, h)
    if stufe: unku(k, 'zack'); steppbrust(k); brustsonne(k, .045)
    else: unku(k, 'schach')
    schaerpe(k, ROTI, False); beine_i(k, h); kopf(k, h, None, None, haare=False); haar(k, 'lang'); helm(k, ERD if not stufe else M_BRONZE, T, T, quer=stufe > 0); stufe and ohr(k, M_BRONZE, .024)
    arme(k, 'steht', lambda k, H: stange(k, H, 'blatt' if not stufe else 'fluegel', 1.16, .34, M_BRONZE, HOLZ2, r=.014, band=T, quaste=ROTI), lambda k, H: viereck(k, H, 'sonne' if stufe else 'stufe', (.13, .15) if stufe else (.12, .13)), **nackte(h))
def steppbrust(k, c=WOLL):
    """Gesteppte Baumwollweste bis zum Gürtel"""
    hemd(k, c, 1.15, 1.19, unten=.29, hals=False, fold=lambda t, h: 1 + .02 * abs(math.cos(h * 8)) ** .5); [reif(k, x, y, y + .014, 1.18, 1.22, m=mt(x)) for x, y in ((ROTI, .31), (T, .36), (ROTI, .41))]
def bronzeaxt(k, stufe=0):
    """Bronzeaxtkämpfer: roter Unku, Kupferhelm; aufgewertet mit Umhang, Brustplatte und Sternkeule"""
    h = HAUT_ROTBRAUN if not stufe else HAUT_BRAUN; nackt(k, h); unku(k, 'raute' if not stufe else 'band'); guertel(k, ERD2, None)
    if stufe: platte(k, M_BRONZE, [(-.07, -.06), (.07, -.06), (.085, .05), (-.085, .05)], .014, (0, .41, vorn_z(.41) + .012), (-.1, 0, 0), wolb=.01); umhang(k, T, .34)
    beine_i(k, h, WOLL); kopf(k, h, None, 'schnurr' if stufe else None, haare=False); haar(k, 'lang' if not stufe else 'kurz'); (helm(k, 0x9a6a44, ROTI, T, M_BRONZE, False) if not stufe else helm(k, M_BRONZE, T, T)); arme(k, 'steht', (lambda k, H: axt(k, H, .29, 'breit', M_BRONZE, HOLZ2, an=.45, s=.85)) if not stufe else (lambda k, H: stab_stern(k, H, .36, c=M_GOLD, gross=1.25)), rund_ if not stufe else (lambda k, H: viereck(k, H, 'stufe', (.13, .16))), **nackte(h, schiene=LED))
def schleuderer(k, stufe=0):
    """Waraka-Schleuderer: gestreifter Unku, Steinbeutel, zweite Schleuder um den Kopf; aufgewertet Poncho und Federband"""
    h = HAUT_OLIV if stufe else HAUT_BRAUN; nackt(k, h); unku(k, 'streif' if not stufe else 'schach')
    if stufe: poncho(k, T, WOLL, ROTI, .17, .15); rolle(k, 0, ROTI)
    riemen(k, 1, SEILG, .026); rohr(k, ERD, [(-.13, .17, .04, .03, .035), (-.14, .215, .04, .05, .05), (-.13, .26, .03, .036, .04)], 10, 1)
    with wichtig(k): [kugel(k, 0xa39c90, (-.135 + x, .262, .035 + z), (.022, .02, .022), 7) for x, z in ((0, .02), (.02, -.01), (-.02, -.005))]
    beine_i(k, h, T if not stufe else ROTI); kopf(k, h, None, None, haare=False); haar(k, 'lang'); llautu(k, WOLL if not stufe else T, (T,) if not stufe else (WOLL, T, WOLL), ROTI); arme(k, 'wurf', schleuder, None, **nackte(h, schiene=WOLL))
def waldschuetze(k):
    """Antisuyu-Bogenschütze aus dem Regenwald: bloße Brust, Bemalung, Papageienfedern, langer Bogen"""
    h = HAUT_ROTBRAUN; nackt(k, h); wickelrock(k, T, GELBI, .17, .13); [reif(k, x, y, y + .012, 1.03, 1.04, m=mt(x)) for x, y in ((ROTI, .345), (ROTI, .375))]; strang(k, WOLL, [(-.075, .49, .06), (-.04, .44, .095), (0, .42, .105), (.04, .44, .095), (.075, .49, .06)], .009); koecher(k); barfuss(k, h, None, GELBI, bemalt=ROTI); kopf(k, h, None, None, haare=False); haar(k, 'lang'); federschmuck(k, (GRUENI, GELBI, T, ROTI), 9, 'krone', .15, ROTI)
    with im_kopf(k), wichtig(k): [platte(k, ROTI, [(-.02, -.005), (.02, -.005), (.02, .005), (-.02, .005)], .004, (s * .045, .058, .07), (0, s * .55, 0)) for s in (1, -1)]
    arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .4, 0x3a2a22, GELBI), **nackte(h, schiene=T))
def illapa(k):
    """Illapa-Schütze: Büchse, dunkler Unku mit Blitzzeichen auf der Brust"""
    h = HAUT_BRAUN; nackt(k, h); unku(k, 'glatt', c=None); schaerpe(k, ROTI)
    with wichtig(k): platte(k, M_GOLD, [(-.01, .06), (.035, .06), (.012, .012), (.035, .012), (-.022, -.07), (-.004, -.01), (-.03, -.01)], .012, (0, .41, vorn_z(.41) + .018), (-.1, 0, 0))
    pulverhorn(k); tasche(k, 1); beine_i(k, h, WOLL); kopf(k, h, None, 'schnurr', haare=False); haar(k, 'kurz'); helm(k, SCHW, GELBI, ROTI, M_GOLD, False); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ2, M_GOLD), None, **nackte(h))
def anden(k):
    """Anden-Musketenschütze: Poncho, flacher Fransenhut, Kniehose"""
    h = HAUT_OLIV; rumpf(k, WOLL, kragen=None, offen=False, rock=False, guertel=None); poncho(k, T, WOLL, ROTI, .26, .165); riemen(k, 1, LED2); barfuss(k, h, SCHW, WOLL, 0x8f6c42); kopf(k, h, None, None, haare=False); haar(k, 'zopf', band=ROTI); montera(k, ROTI, T, WOLL); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ2, M_GOLD, bajonett=True), None, c=WOLL, auf=ROTI, haut=h, schiene=None)
def chaku(k):
    """Chaku-Jäger: Vikunjafell über der Schulter, Strickmütze, leichte Büchse, Seil"""
    h = HAUT_BRAUN; nackt(k, h); unku(k, 'zack', c=T); fellumhang(k, 0xc08a52, .2, False); guertel(k, SEILG, None); [strang(k, SEILG, [(.12 + .01 * i, .28, .03), (.15, .22, .05 + .01 * i), (.13, .165, .03), (.115, .22, .02)], .009) for i in range(2)]; barfuss(k, h, ERD, None, 0x8f6c42); kopf(k, h, None, None, haare=False); haar(k, 'kurz'); chullo(k, WOLL, ROTI, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'buechse', HOLZ), None, **nackte(h, schiene=WOLL))
def glutwerfer(k):
    """Glutsteinschleuderer: Lederschürze, Glutkorb mit glühenden Steinen auf dem Rücken"""
    h = HAUT_DUNKEL; nackt(k, h); wickelrock(k, ROTI, GELBI, .16, .135); schuerze(k, ERD, .085, .13, .26, .12); riemen(k, 1, ERD2, .024); riemen(k, -1, ERD2, .024); rohr(k, 0x8a4a30, [(0, .27, -.165, .055, .05), (0, .36, -.18, .085, .075), (0, .43, -.18, .075, .066), (0, .445, -.18, .085, .075)], 12, 1); rohr(k, T, [(0, .385, -.18, .088, .078), (0, .41, -.18, .084, .074)], 12, 1, 't')
    with wichtig(k): [kugel(k, 0xff7a2a, (x, .45, -.18 + z), (.03, .026, .03), 7, 'g') for x, z in ((-.035, .01), (.03, .025), (.005, -.03))]
    barfuss(k, h, None, T, ERD2); kopf(k, h, None, 'voll', haare=False); haar(k, 'kurz'); llautu(k, T, (), GELBI); arme(k, 'wurf', lambda k, H: schleuder(k, H, True), None, **nackte(h, schiene=ERD2))
def sprengkrug(k):
    """Sprengmeister mit bauchigem Aríbalo voller Pulver"""
    h = HAUT_BRAUN; nackt(k, h); unku(k, 'band'); guertel(k, ERD2, None); barfuss(k, h, None, ROTI, 0x8f6c42); kopf(k, h, None, None, haare=False); chullo(k, T, GELBI, ROTI); arme(k, 'fass', None, None, **nackte(h)); amphore(k, c=0xb5623a)
    with wichtig(k): [rohr(k, c, [(0, y, .2, r, r), (0, y + .012, .2, r - .002, r - .002)], 14, 1, mt(c)) for y, r, c in ((.285, .0925, WOLL),)]
def bauer(k, frau=0):
    """Bauer mit Strickmütze und Kniehose; aufgewertet Bäuerin mit Tragetuch, Kopftuch und Silbernadel"""
    if frau:
        h = HAUT_OLIV; rumpf(k, ROTI, kragen=None, offen=False, rock=False, guertel=None); schoss(k, ROTI, .03, .165, .29, 8, .05, GELBI, breit=.03); schaerpe(k, T, False); schulterkragen(k, T, .155, .37, 0, WOLL); kugel(k, M_STAHL if 'M_STAHL' in globals() else STAHL, (0, .44, vorn_z(.44) + .045), (.02, .02, .01), 8); rohr(k, WOLL, [(-.07, .44, -.14, .03, .04), (-.02, .42, -.17, .07, .065), (.05, .44, -.155, .055, .055), (.085, .47, -.12, .02, .03)], 12, 2, up=(0, 1, 0)); [rohr(k, c, [(x, .36, -.175, .004, .004), (x, .43, -.245, .012, .01), (x, .49, -.19, .004, .004)], 6, 2, mt(c), up=(1, 0, 0)) for x, c in ((-.03, T), (.03, T))]; barfuss(k, h, None, None, 0x8f6c42); kopf(k, h, None, None, haare=False); haar(k, 'zopf', band=GELBI); haube(k, [WOLL, T, WOLL], [(.084, .118), (.086, .14), (.08, .165), (0, .178)], .03, .12); arme(k, 'haengt', None, None, c=ROTI, auf=GELBI, haut=h, schiene=None)
    else: h = HAUT_BRAUN; rumpf(k, WOLL, kragen=None, offen=False, rock=False, guertel=None); hemd(k, T, 1.08, 1.1, unten=.29, hals=False); schaerpe(k, ROTI); barfuss(k, h, ERD); kopf(k, h, None, None, haare=False); haar(k, 'kurz'); chullo(k, ROTI, GELBI, T); arme(k, 'haengt', None, None, c=WOLL, auf=ROTI, haut=h, schiene=None)
def sapagarde(k):
    """Garde des Sapa Inka: goldener Helm mit Federkamm, goldene Brust, Federumhang, Muskete"""
    h = HAUT_ROTBRAUN; nackt(k, h); unku(k, 'band'); hemd(k, M_GOLD, 1.16, 1.2, unten=.34, hals=False); brustsonne(k, .05); umhang(k, T, .36, kragen=False); schulterkragen(k, ROTI, .155, .42, 9, GELBI); beine_i(k, h, M_GOLD); kopf(k, h, None, None, haare=False); helm(k, M_GOLD, ROTI, T, M_GOLD); ohr(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ2, M_GOLD, bajonett=True), None, **nackte(h, schiene=M_GOLD))
def hochland(k):
    """Hochlandschütze der letzten Zeit: kurzer Poncho über der Jacke, Filzhut, Repetierbüchse"""
    h = HAUT_BRAUN; hemdrock(k, ERD, ERD2); poncho(k, T, ROTI, GELBI, .15, .155); patronengurt(k, 1, LED2); guertel(k, LED2); stiefelbeine(k, SCHW, LED2, gamasche=WOLL); kopf(k, h, None, 'schnurr', haare=False); haar(k, 'kurz'); hut(k, ERD2, T, .13, hoch=.11); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, c=ERD, auf=T, haut=h, schiene=None)
def standarte(k):
    """Träger der Königsstandarte: viereckiges Banner mit Sonne, goldener Stirnschmuck"""
    h = HAUT_OLIV; nackt(k, h); unku(k, 'schach'); umhang(k, ROTI, .34, kragen=False); schulterkragen(k, T, .155, .42, 0, GELBI); beine_i(k, h, M_GOLD); kopf(k, h, None, None, haare=False); haar(k, 'lang'); llautu(k, ROTI, (WOLL, SCHW), T); ohr(k, M_GOLD, .026); arme(k, 'steht', lambda k, H: banner(k, H, 'gerade', .48, .42, lambda k: sonne_(k, .15, .006), c=T, saum=GELBI), None, **nackte(h, schiene=M_GOLD))
def heiler(k):
    """Hampi Kamayuq: weißes Gewand, Kokabeutel, Mondscheibe, grauer Zopf"""
    h = HAUT_BRAUN; robe(k, WOLL, T, .05, mitte=None, guertel_=ROTI); poncho(k, ROTI, GELBI, T, .13, .145); heilertasche(k, GRUENI); barfuss(k, h, None, None, 0x8f6c42); kopf(k, h, None, None, haare=False); haar(k, 'lang'); llautu(k, GRUENI, (WOLL, GRUENI, WOLL), WOLL); arme(k, 'locker', lambda k, H: heilstab(k, H, art='licht', holz=HOLZ2, z=M_GOLD), korb, c=WOLL, auf=ROTI, haut=h, schiene=None)
def chaski(k):
    """Chaski: kurzer Unku, große weiße Kopffedern, Muschelhorn am Riemen, Knotenschnüre, Keule und Armschild"""
    h = HAUT_ROTBRAUN; nackt(k, h); unku(k, 'streif', .195, .138); riemen(k, 1, SEILG, .018); rohr(k, 0xf3dcc0, [(-.11, .24, .07, .006, .006), (-.125, .255, .05, .026, .026), (-.14, .275, .02, .036, .034), (-.145, .3, -.015, .016, .014)], 9, 2); quipu_(k); barfuss(k, h, None, WOLL, 0x8f6c42); kopf(k, h, None, None, haare=False); haar(k, 'kurz'); llautu(k, ROTI, (WOLL, WOLL, WOLL, WOLL, WOLL), T); arme(k, 'steht', lambda k, H: stab_stern(k, H, .26), lambda k, H: schild(k, (-.045, H[1], H[2] + .05), 'rund', (.1, .1), farben=muster('mitte', T, WOLL), rand=ERD2, wolb=.02, buckel=M_BRONZE), **nackte(h, schiene=WOLL))
def pakuyuq(k):
    """Pakuyuq, adliger Ohrscheibenträger: Steppwams, Goldbrust, Umhang, Federkamm, langes Sternbeil"""
    h = HAUT_BRAUN; nackt(k, h); unku(k, 'schach'); steppbrust(k); brustsonne(k, .058); umhang(k, T, .4); beine_i(k, h, M_GOLD); kopf(k, h, None, None, haare=False); helm(k, M_BRONZE, ROTI, T, M_GOLD); ohr(k, M_GOLD, .036); arme(k, 'steht', goldbeil, lambda k, H: viereck(k, H, 'sonne', (.14, .16)), **nackte(h, schiene=M_GOLD))
def sternkeule(k):
    """Sternkeulenträger: bloßer Oberkörper, Lederkreuz, schwere zweite Keule auf dem Rücken"""
    h = HAUT_ROTBRAUN; nackt(k, h); wickelrock(k, T, ROTI, .15, .14); riemen(k, 1, ERD2, .034); riemen(k, -1, ERD2, .034); scheibe(k, M_BRONZE, (0, .39, vorn_z(.39) + .012), .035, .012)
    with k.at((.02, .36, -.15), 0, .9, 0), wichtig(k): k.st.append(k.st[-1] @ rz_(.6)); rohr(k, HOLZ2, [(0, -.2, 0, .012, .012), (0, .2, 0, .013, .013)], 7, 1); dreh(k, 0x8d877d, [(.02, .17), (.045, .19), (.045, .22), (.0, .24)], 7); k.st.pop()
    barfuss(k, h, None, T, 0x8f6c42); kopf(k, h, None, 'schnurr', haare=False); haar(k, 'lang'); helm(k, ERD, ROTI, T, M_BRONZE, False); arme(k, 'steht', lambda k, H: stab_stern(k, H, .44, .14, M_BRONZE, .5, 1.45), lambda k, H: viereck(k, H, 'stufe', (.11, .12)), **nackte(h, schiene=M_BRONZE), beide=lambda k, s: schulterfell(k, s, 0xc08a52))
def rz_(a):
    from mathutils import Matrix; return Matrix.Rotation(a, 4, 'Z')
def liwiwerfer(k):
    """Liwi-Werfer: Vikunja-Weste, Stirnband, Ersatz-Bolas am Gürtel"""
    h = HAUT_OLIV; nackt(k, h); unku(k, 'zack', .18, .145); fellweste(k, 0xc99a62, .3, .04); guertel(k, ERD2, None)
    with wichtig(k): [(strang(k, SEILG, [(s * .09, .28, .07), (s * .13, .2, .07)], .006), kugel(k, 0x8d877d, (s * .132, .185, .07), (.024, .026, .024), 8)) for s in (1, -1)]
    barfuss(k, h, ERD, None, 0x8f6c42); kopf(k, h, None, None, haare=False); haar(k, 'lang'); llautu(k, T, (ROTI,), WOLL); arme(k, 'wurf', liwi, lambda k, H: [strang(k, SEILG, [(H[0] + .0, H[1] - .05 + math.cos(w) * .05, H[2] + .01 + math.sin(w) * .05 + .004 * i) for w in [j / 8 * TAU for j in range(9)]], .008) for i in range(2)], **nackte(h, schiene=WOLL))
def felswerfer(k):
    """Felsenwerfer der Bergpässe: Hüne mit Steinblock, Rückengurt, Federkranz"""
    h = HAUT_ROTBRAUN; nackt(k, h); wickelrock(k, T, WOLL, .14, .145); hemd(k, ERD, 1.1, 1.13, unten=.27, hals=False) if 0 else None; riemen(k, 1, ROTI, .03); riemen(k, -1, ROTI, .03); guertel(k, ERD2, M_BRONZE, .05); schulterkragen(k, ERD, .15, .43, 8, SEILG); barfuss(k, h, None, ERD2, SEILG); kopf(k, h, None, 'voll', haare=False); haar(k, 'kurz'); federschmuck(k, (SCHW, WOLL, T), 9, 'kranz', .1, ROTI)
    def block(k, H):
        with wichtig(k), k.at((H[0] + .0, H[1] - .015, H[2] + .075), .4, 1, .3): dreh(k, [0x8f887d, 0xa59c90, 0xb5ac9f, 0xbfb6a9], [(.05, -.07), (.1, -.03), (.095, .035), (.05, .075), (0, .08)], 6)
    arme(k, 'wurf', block, None, 1.05, **nackte(h, schiene=ERD2), dick=1.14)
def bote(k):
    """Berittener Späher: kleines Andenpferd mit gewebter Decke, Poncho, Federn, Muschelhorn"""
    h = HAUT_BRAUN; pferd(k, 0xb8895a, 0x4a3426); decke(k, T, ROTI, .17, 4, .11, -.22, GELBI); brustgurt(k, ROTI, None, GELBI); satteltaschen(k, ROTI, WOLL); reitbeine(k, ERD, 0x8f6c42)
    with sitz(k): nackt(k, h); unku(k, 'schach', .22, .135); poncho(k, T, WOLL, ROTI, .15, .15); kopf(k, h, None, None, haare=False); haar(k, 'lang'); llautu(k, ROTI, (WOLL, WOLL, WOLL), T)
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, 0xf3dcc0, ROTI, 1.15), None, **nackte(h, schiene=WOLL))
def dunkles_haar(FIG):
    """Haar und Brauen schwarz bis dunkelbraun (statt der Kennfarbe, mit der das Spiel auch blond und rot auslost)"""
    def w(f, c):
        def g(k):
            alt = HAAR[0]; HAAR[0] = c
            try: f(k)
            finally: HAAR[0] = alt
        return g
    return {n: w(f, (0x2c1b13, 0x38241a, 0x22150f)[i % 3]) for i, (n, f) in enumerate(FIG.items())}
FIG = dunkles_haar({n: mager(f) for n, f in volk(u_spear_f16=chuki, u_spear_f16_1=lambda k: chuki(k, 1), u_sword_f16=bronzeaxt, u_sword_f16_1=lambda k: bronzeaxt(k, 1), u_archer_v16=schleuderer, u_archer_f16_1=lambda k: schleuderer(k, 1), u_xbow_v16=waldschuetze, u_gunner_f16=illapa, u_musk_v16=anden, u_skirm_f16=chaku, u_gren_v16=glutwerfer, u_keg_f16=sprengkrug, u_worker_f16=bauer, u_worker_f16_1=lambda k: bauer(k, 1),
    u_guard_v16=sapagarde, u_rep_f16=hochland, u_banner_f16=standarte, u_healer_f16=heiler, u_scout_f16=bote, u_run_v16=chaski, u_elit_v16=pakuyuq, u_f16=sternkeule, u_sp16a_v16=liwiwerfer, u_sp16b_v16=felswerfer).items()})
if __name__ == '__main__': A_ = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A_[0], 'fern' not in A_, 8, nur=[a for a in A_[1:] if a != 'fern'] or None) if A_ else bauen(16, FIG)
