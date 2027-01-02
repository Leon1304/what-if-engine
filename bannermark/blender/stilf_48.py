# Neuer Bildstil: Truppen der Atlanter (Volk 48) aus stilkit.py: Meervolk mit Flossenohren, Helme aus Muschel, Schneckenhaus, Hai und Krebs, Schuppenhemden in Perlmutt und Grünspan, Korallenspeere, Dreizacke, Taucherhelme, Seepferde
#   Blender -b --factory-startup --python bannermark/blender/stilf_48.py [-- bild.png fern u_f48 …]      danach: node bannermark/tools/pack.mjs st48 sh48
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilextra_natur import wicht_, band_
S.GOLD = M_GOLD; S.GRENZE[False] = (1640, 2420); S.GRENZE[True] = (7800, 11800)
SA, SB, SC, SD = 0xbcd6ca, 0x9dc4ba, 0xd9c3aa, 0x86aeaa; PERL, ROSA, KOR, KU, KU2, KU3, BR, TIEF, HAI, LEU, TANG, LILA = 0xf6ece4, 0xefb0a4, 0xe8604a, 0x6fae9e, 0x4f8678, 0x9ad0c0, 0xb8693a, 0x2c5a66, 0x7d93a2, 0x9ff6ea, 0x3f7a5a, 0x4a3a5e; WHAAR, GHAAR, RHAAR, BHAAR = 0xe6ecea, 0x4a8a6c, 0xc8604a, 0x2f5868
FORMEN['muschel'] = [(.22, -1), (.5, -.72), (.95, -.15), (1, .3), (.8, .42), (.78, .74), (.5, .74), (.36, 1), (.1, .9), (-.1, .9), (-.36, 1), (-.5, .74), (-.78, .74), (-.8, .42), (-1, .3), (-.95, -.15), (-.5, -.72), (-.22, -1)]
def rippen_(k, g, c, n=4):
    """Helle Rippen der Jakobsmuschel, laufen unten am Scharnier zusammen"""
    W, H = g
    for i in range(n):
        a = -1.02 + 2.04 * i / (n - 1); O = [(.1 * a, -.86), (math.sin(a - .15) * .9, -.9 + math.cos(a - .15) * 1.6), (math.sin(a) * .97, -.9 + math.cos(a) * 1.72), (math.sin(a + .15) * .9, -.9 + math.cos(a + .15) * 1.6)]; platte(k, c, [(x * W, y * H) for x, y in O][::-1], .012, (0, 0, -.004), m=mt(c))
    platte(k, KU, [(-W * .26, -H * .98), (W * .26, -H * .98), (W * .18, -H * .68), (-W * .18, -H * .68)], .022)
def mschild(k, H, g=(.15, .16), c=T, c2=PERL, ross=False): schild(k, (-.045 if not ross else -.1, H[1], H[2] + (.05 if not ross else 0)), 'muschel', g, -.4 if not ross else -1.05, -.08 if not ross else 0, c, KU, .016, None, lambda k: rippen_(k, g, c2, q(4, 3)))
# ---------- Kopf ----------
def flossen(k, c=KOR):
    with im_kopf(k), wichtig(k): [platte(k, c, [(0, -.03), (e * .05, -.055), (e * .045, -.02), (e * .085, -.005), (e * .06, .018), (e * .088, .052), (e * .045, .045), (e * .03, .07), (0, .035)][::e] if FEIN[0] else [(0, -.03), (e * .05, -.055), (e * .085, -.005), (e * .088, .052), (0, .035)][::e], .009, (e * .074, .09, -.008), (0, e * .55, 0), c2=tint(c, 1.25)) for e in (1, -1)]
def gesicht(k, h, bart=None, haar_=None, hc=WHAAR, fl=KOR, band=None): alt = list(S.HAAR); S.HAAR[:] = [hc] * len(alt); kopf(k, h, None, bart, haare=False); S.HAAR[:] = alt; haar_ and haar(k, haar_, hc, band); flossen(k, fl)
def kappe(k, c, y=.11): haube(k, c, [(.09, y), (.094, y + .02), (.083, y + .05), (.05, y + .085), (0, y + .095)], .05, n=20)
def faecherkamm(k, c=T, c2=PERL, r=.12, y=.12, z=-.03, n=9, w=1.25, rx=-.12):
    """Muschelfächer als Helmzier, Blick nach vorn"""
    with im_kopf(k), wichtig(k), k.at((0, y, z), 0, 1, rx):
        n = q(n, 5)
        for i in range(n):
            a0, a1 = -w + 2 * w * i / n, -w + 2 * w * (i + 1) / n; am = (a0 + a1) / 2; cc = (c, c2)[i % 2]; platte(k, cc, [(math.sin(a0) * r * .15, math.cos(a0) * r * .15), (math.sin(a0) * r * .97, math.cos(a0) * r * .97), (math.sin(am) * r * 1.07, math.cos(am) * r * 1.07), (math.sin(a1) * r * .97, math.cos(a1) * r * .97), (math.sin(a1) * r * .15, math.cos(a1) * r * .15)][::-1], .014, m=mt(cc))
def muschelhelm(k, c=PERL, c1=T, c2=PERL, r=.125): kappe(k, c); faecherkamm(k, c1, c2, r); reifband(k, KU, .106, .092, .018); wicht_(k, lambda: im_(k, lambda: kugel(k, PERL, (0, .135, .1), .018, 8)))
def im_(k, f):
    with im_kopf(k): f()
def schneckenhelm(k, c=PERL, c2=ROSA, h=.13, neig=-.35, band=KU):
    """Spitzes Schneckenhaus als Helm"""
    with im_kopf(k):
        dreh(k, c, [(.09, .105), (.096, .125), (.09, .145)], 20, mt(c), s=(1, 1, 1.03)); band is not None and reifband(k, band, .104, .091, .016)
        with k.at((0, .135, 0), 0, 1, neig):
            n = 5; [dreh(k, (c, c2)[i % 2], [(r * .78, y), (r, y + .012), (r * .93, y + .032), (r * .7, y + .042)], 16, mt((c, c2)[i % 2]), r=(0, 0, .09 * (-1) ** i)) for i in range(n) for r, y in [(.092 * (1 - i / n) ** .8 + .008, i * h / n)]]; dreh(k, band or c, [(.016, h * .95), (0, h * 1.35)], 7)
def haihelm(k, c=HAI):
    """Haikopf als Helm: Schnauze über der Stirn, Zähne, Rückenflosse"""
    kappe(k, c, .105)
    with im_kopf(k), wichtig(k): rohr(k, c, [(0, .165, -.02, .08, .04), (0, .175, .06, .074, .036), (0, .165, .115, .05, .026), (0, .158, .15, .02, .012)], 12, 2, up=(0, 1, 0)); [kugel(k, 0x10202a, (e * .066, .185, .07), (.01, .012, .012), 6) for e in (1, -1)]; [platte(k, 0xf6f4ee, [(-.009, .008), (.009, .008), (0, -.022)], .006, (math.sin(a) * .062, .142, .05 + math.cos(a) * .075), (0, a, 0)) for a in (-1., -.6, -.2, .2, .6, 1.)]; platte(k, c, [(-.055, 0), (.045, 0), (-.055, .11), (-.07, .11)], .016, (0, .19, -.02), (0, -PI / 2, 0), c2=tint(c, 1.2)); [platte(k, tint(c, .7), [(-.003, -.02), (.003, -.02), (.003, .02), (-.003, .02)], .004, (e * .084, .15, -.02 - i * .016), (0, e * PI / 2, 0)) for e in (1, -1) for i in range(q(3, 0))]
def krebshelm(k, c=KOR):
    """Krebspanzer als Helm mit erhobenen Scheren"""
    with im_kopf(k), wichtig(k):
        kugel(k, c, (0, .155, .0), (.118, .06, .105), 16); [kugel(k, tint(c, 1.25), (x, .205, z), .012, 5) for x, z in ((.05, .03), (-.05, .03), (0, -.03))]; [rohr(k, c, [(e * .1, .15, .02, .016, .016), (e * .15, .18, .05, .016, .016), (e * .14, .235, .07, .018, .016)], 7, 2) for e in (1, -1)]
        [platte(k, c, [(-.03, 0), (.03, 0), (.05, .05), (.02, .095), (.016, .05), (-.01, .05), (-.012, .1), (-.05, .05)], .024, (e * .14, .235, .07), (0, 0, -e * .25), c2=tint(c, 1.2)) for e in (1, -1)]; [(rohr(k, c, [(e * .035, .17, .09, .006, .006), (e * .038, .21, .1, .006, .006)], 5, 1), kugel(k, 0x10202a, (e * .038, .215, .1), .013, 6)) for e in (1, -1)]
def quallenhut(k, c=ROSA, c2=PERL):
    """Quallenhut: weicher Schirm mit Saum und Fäden im Nacken"""
    with im_kopf(k):
        dreh(k, c2, [(.14, .112), (.15, .118), (.145, .134)], 20, defo=lambda a, r, y: (r * (1 + .05 * math.cos(a * 8)), y)); dreh(k, c, [(.143, .13), (.13, .18), (.08, .225), (0, .24)], 20, mt(c)); dreh(k, 0x8a5a5a, [(.14, .116), (0, .13)], 14)
        with wichtig(k): [strang(k, (c, c2)[i % 2], [(math.sin(a) * .11, .12, math.cos(a) * .11), (math.sin(a) * .13, .04, math.cos(a) * .125), (math.sin(a) * .115, -.05, math.cos(a) * .12 - .01), (math.sin(a) * .13, -.11, math.cos(a) * .13)], .011, 5) for i, a in enumerate((PI - 1.1, PI - .55, PI, PI + .55, PI + 1.1))]
def igelhelm(k, c=LILA):
    kappe(k, c, .105)
    with im_kopf(k), wichtig(k): [dreh(k, tint(c, 1.5), [(.011, 0), (0, .075)], 4, p=(math.sin(a) * r, y, math.cos(a) * r), r=(t * math.cos(a), 0, -t * math.sin(a))) for a, r, y, t in [(i / q(8, 5) * TAU, .088, .14, 1.15) for i in range(q(8, 5))] + [(i / 5 * TAU + .3, .055, .185, .6) for i in range(5)] + [(0, 0, .2, 0)]]
def taucherhelm(k, c=BR, glas=LEU, t=T):
    """Runder Taucherhelm aus Kupfer mit drei Fenstern"""
    with im_kopf(k):
        rohr(k, c, [(0, -.02, 0, .1, .1), (0, .0, 0, .118, .115), (0, .1, 0, .125, .122), (0, .17, 0, .098, .096), (0, .215, 0, .045, .044), (0, .222, 0, .01, .01)], 20, 2); dreh(k, KU, [(.1, -.035), (.13, -.03), (.13, -.012), (.1, -.005)], 18)
        with wichtig(k): [(dreh(k, [KU, KU, KU3, glas], [(.056, 0), (.056, .012), (.044, .014), (0, .016)], 14, p=(math.sin(a) * .114, .095, math.cos(a) * .112), r=(PI / 2, a, 0), m='v')) for a in (0, 1.35, -1.35)]; rohr(k, t, [(0, .2, .05, .012, .014), (0, .245, .0, .012, .02), (0, .2, -.06, .012, .014)], 6, 2, mt(t), up=(1, 0, 0))
def flossenhelm(k, c=KU, f=T, wang=True):
    """Kupferhelm mit gezackter Rückenflosse"""
    kappe(k, c, .105); reifband(k, KU3, .104, .092, .016); wang and wangen(k, c)
    with im_kopf(k), wichtig(k): platte(k, f, [(-.09, .0), (.08, .035), (.075, .1), (.045, .085), (.03, .145), (-.0, .11), (-.03, .165), (-.055, .11), (-.1, .13), (-.1, .07), (-.135, .05)], .016, (0, .14, 0), (0, -PI / 2, 0), m=mt(f))
# ---------- Tracht ----------
def wellenrock(k, c=T, saum=PERL, y=.16, w=.142): schoss(k, c, y, w, .285, 9, .07, saum); guertel(k, KU2, 'auto', .028)
def schuppenhemd(k, c=KU, c2=KU3, y=.27): hemd(k, c2, 1.05, 1.07); schuppen(k, c, c2, y, .505, 4)
def brustmuschel(k, c=PERL, c2=ROSA, r=.085, y=.36):
    """Jakobsmuschel als Brustplatte"""
    with k.at((0, y, vorn_z(.42) + .002), 0, 1, -.1):
        n = q(7, 5); [platte(k, cc, [(math.sin(a0) * r * .1, 0), (math.sin(a0) * r * 1.0, math.cos(a0) * r * 1.35), (math.sin(am) * r * 1.07, math.cos(am) * r * 1.45), (math.sin(a1) * r * 1.0, math.cos(a1) * r * 1.35), (math.sin(a1) * r * .1, 0)][::-1], .022, (0, 0, -.02 * abs(am) ** 2), (0, am * .55, 0), m=mt(cc)) for i in range(n) for a0, a1 in [(-1.05 + 2.1 * i / n, -1.05 + 2.1 * (i + 1) / n)] for am in [(a0 + a1) / 2] for cc in [(c, c2)[i % 2]]]; platte(k, KU, [(-.035, -.012), (.035, -.012), (.03, .016), (-.03, .016)], .024, (0, 0, .004))
def muschelschulter(k, s, c=PERL, c2=ROSA): kugel(k, c, (s * .006, .016, 0), (.07, .046, .07), 12); [rohr(k, c2, [(s * .02, .062, z, .008, .006), (s * .06, .038, z * 1.25, .01, .007), (s * .08, -.012, z * 1.35, .008, .005)], 5, 2) for z in q((-.035, 0, .035), ())]
def schulter_(c=PERL, c2=ROSA): return lambda k, s: muschelschulter(k, s, c, c2)
def flossenbein(k, hose=TIEF, c=KU): stiefelbeine(k, hose, c, KU3)
def perlenkette(k, c=PERL, n=12, r=.112): q(1, 0) and [kugel(k, c, (math.sin(a) * r, .492 - .06 * max(0, math.cos(a)), math.cos(a) * r * .92 + .012), .015, 6) for a in [i / n * TAU for i in range(n)]]
def seegras_(k, c=TANG): wicht_(k, lambda: q(1, 0) and [strang(k, (c, tint(c, 1.3))[i % 2], [(x, .31, .115), (x * 1.15, .24, .135), (x * 1.05, .17, .145)], .009, 4) for i, x in enumerate((-.07, -.03, .03, .07))])
AK = lambda h, c=T, auf=PERL: dict(c=c, auf=auf, haut=h, schiene=KU)
def nackt_(h): return dict(c=h, haut=h)
# ---------- Waffen ----------
def korallenspitze(k, b, c=KOR, s=1., lehn=.1):
    with wichtig(k), k.at(tuple(b), 0, s, lehn): rohr(k, c, [(0, -.04, 0, .018, .018), (0, .05, 0, .016, .016), (.006, .14, 0, .012, .012), (0, .22, 0, .002, .002)], 7, 1, 'v', (.9, 1.2)); [rohr(k, c, [(0, y, 0, .011, .011), (e * .035, y + .03, .0, .01, .01), (e * .045, y + .075, 0, .002, .002)], 6, 1, 'v', (.9, 1.25)) for e, y in q(((1, .03), (-1, .06), (1, .1)), ((1, .03), (-1, .06)))]; rohr(k, T, [(0, -.09, 0, .02, .02), (0, -.05, 0, .022, .022)], 7, 1, mt(T))
def korallenspeer(k, H, L=.95, c=KOR): b = schaft(k, H, L, .28, KU2, .0125); korallenspitze(k, b, c)
def dreizack_(k, H, L=.98, s=1.25, c=KU3, lehn=.12):
    b = schaft(k, H, L, .28, TIEF, .0135, lehn)
    with wichtig(k), k.at(tuple(b), 0, s, lehn): rohr(k, c, [(-.075, .08, 0, .009, .009), (-.06, .02, 0, .012, .01), (0, -.005, 0, .015, .012), (.06, .02, 0, .012, .01), (.075, .08, 0, .009, .009)], 7, 2); [platte(k, c, [(0, .1), (-.022, .03), (-.01, .035), (-.008, -.06), (.008, -.06), (.01, .035), (.022, .03)], .014, (x, h, 0), wolb=.004, c2=tint(c, 1.25)) for x, h in ((-.075, .1), (0, .14), (.075, .1))]; kugel(k, PERL, (0, .0, .012), .02, 8); rohr(k, T, [(0, -.1, 0, .022, .022), (0, -.05, 0, .024, .024)], 7, 1, mt(T))
def perlenklinge(k, H, L=.44, art='saebel'):
    schwert(k, H, L, art, 0xe9f0f0, KU, TIEF, dick=.018)
    with k.at(H, 0, 1, .72): wicht_(k, lambda: (kugel(k, PERL, (0, -.075, 0), .022, 8), [platte(k, ROSA, [(-.006, -.02), (.006, -.02), (0, .03)], .022, (0, L * y, 0), (0, PI / 2, 0)) for y in (.4, .6)]))
def harpune(k, H):
    armbrust(k, H); x, y, z = H
    with wichtig(k): rohr(k, 0xe3e9ea, [(x, y + .03, z + .1, .007, .007), (x, y + .03, z + .37, .007, .007)], 6, 1, up=(0, 1, 0)); platte(k, 0xe3e9ea, [(0, .1), (-.03, -.01), (-.008, .01), (.008, .01), (.03, -.01)], .012, (x, y + .03, z + .36), (PI / 2, 0, 0)); strang(k, PERL, [(x, y + .02, z + .1), (x + .03, y - .06, z + .05), (x + .05, y - .1, z - .02)], .006, 4)
def kristallgewehr(k, H, art='muskete', s=1., holz=TIEF, z=KU, lauf=0x7f9aa4, bajonett=False):
    gewehr(k, H, art, holz, z, lauf, bajonett)
    with k.at(H), wichtig(k): [kristall_(k, (0, .035, z0), .05 * s, .018 * s, a) for z0, a in ((.1, .5), (.135, .9))]
def kristall_(k, p, h, r, rx=0., c=0x6fe6e4):
    with k.at(p, 0, 1, rx): dreh(k, [tint(c, .85), c, tint(c, 1.15)], [(0, -h * .2), (r, h * .25), (r * .9, h * .7), (0, h * 1.25)], 6, 'g')
def seeigel(k, p, r=.045, c=LILA): wicht_(k, lambda: (kugel(k, c, p, r, 9), [dreh(k, tint(c, 1.6), [(.009, r * .8), (0, r * 2.1)], 4, p=p, r=(a, b, 0)) for a, b in ((0, 0), (1.1, 0), (1.1, 1.57), (1.1, 3.14), (1.1, 4.71), (1.9, .8), (1.9, 2.4), (1.9, 3.9), (1.9, 5.5))]))
def grosshorn(k, H, s=1., c=ROSA, c2=KOR):
    """Großes Muschelhorn mit gewundener Spitze und weitem Trichter"""
    x, y, z = H
    with wichtig(k), k.at((x, y + .02, z + .03), -.25, s, -.15): [dreh(k, (c, c2)[i % 2], [(r * .8, 0), (r, l * .4), (r * .9, l)], 12, p=(0, 0, t), r=(PI / 2, 0, 0)) for i, (t, r, l) in enumerate(((-.12, .018, .03), (-.09, .032, .035), (-.055, .048, .04), (-.015, .064, .045), (.03, .078, .05)))]; rohr(k, c, [(0, 0, .07, .075, .07), (.01, .0, .13, .1, .095), (.02, .0, .17, .135, .125)], 14, 1, up=(0, 1, 0), fold=lambda t, h: 1 + .07 * t * math.cos(h * 7)); kugel(k, PERL, (.02, 0, .168), (.112, .103, .012), 12); kugel(k, 0x5a2a2a, (.02, 0, .176), (.07, .064, .01), 10); rohr(k, KU, [(0, 0, -.16, .012, .012), (0, 0, -.12, .016, .016)], 7, 1, up=(0, 1, 0))
def tank(k, c=BR): rohr(k, c, [(0, .32, -.15, .03, .03), (0, .34, -.15, .062, .055), (0, .46, -.15, .062, .055), (0, .485, -.15, .03, .03)], 12, 1); rohr(k, KU, [(0, .36, -.15, .066, .059), (0, .375, -.15, .066, .059)], 12, 1); rohr(k, KU, [(0, .43, -.15, .066, .059), (0, .445, -.15, .066, .059)], 12, 1); strang(k, TIEF, [(.03, .48, -.15), (.13, .47, -.1), (.13, .4, .04), (.05, .38, .12)], .01, 5)
# ---------- Fußvolk ----------
def speer(k, st=0):
    h = SA if not st else SD; wellenrock(k, T, PERL)
    if st: schuppenhemd(k, PERL, ROSA); q(1, 0) and umhang(k, T, .28)
    else: hemd(k, PERL, 1.06, 1.08); band_(k, 1, T); seegras_(k)
    flossenbein(k, h if not st else TIEF, KU); gesicht(k, h, None if not st else 'voll', 'lang' if not st else None, GHAAR if not st else WHAAR, KOR if not st else BR)
    if st: muschelhelm(k, PERL, T)
    else: reifband_(k)
    arme(k, 'steht', korallenspeer if not st else lambda k, H: korallenspeer(k, H, 1.0, ROSA), lambda k, H: mschild(k, H, (.12, .13) if not st else (.15, .16)), beide=schulter_() if st else None, **(AK(h) if st else dict(c=PERL, auf=T, haut=h, schiene=KU)))
def reifband_(k, c=T): im_(k, lambda: (reifband(k, c, .112, .084, .022), wicht_(k, lambda: kugel(k, PERL, (0, .124, .09), .02, 8))))
def klinge(k, st=0):
    h = SC if not st else SB; wellenrock(k, KU if not st else T, PERL); hemd(k, T if not st else TIEF, 1.06, 1.08); st and schuppen(k, KOR, tint(KOR, 1.2), .28, .505, 4); brustmuschel(k, PERL, ROSA if not st else T); flossenbein(k, TIEF, KU if not st else KOR); gesicht(k, h, 'schnurr' if not st else None, 'kurz' if not st else None, BHAAR, KOR if not st else KU)
    schneckenhelm(k) if not st else krebshelm(k); arme(k, 'steht', lambda k, H: perlenklinge(k, H, .42 if not st else .48), lambda k, H: mschild(k, H, (.13, .14), T, PERL if not st else KOR), beide=schulter_(KOR, tint(KOR, 1.3)) if st else schulter_(), **AK(h, T if not st else TIEF))
def bogner(k, st=0):
    h = SB if not st else SA; wellenrock(k, TANG if not st else T, KU3, .18); hemd(k, KU3 if not st else PERL, 1.06, 1.08); st and schuppen(k, KU, KU3, .28, .505, 4); koecher(k); band_(k, 1, T); seegras_(k); flossenbein(k, h, TANG if not st else KU); gesicht(k, h, None, 'zopf' if not st else 'lang', RHAAR if not st else WHAAR, KU if not st else KOR, T); st and flossenhelm(k, KU, T, False); st or reifband_(k); arme(k, 'bogen', lambda k, H: pfeil(k, H, KOR), lambda k, H: rueckbogen(k, H, .31 if not st else .34, 0xf3eddc, KOR if not st else KU), **AK(h, KU3 if not st else PERL, T))
def harpunier(k): h = SD; wellenrock(k, TIEF, KU3, .17); hemd(k, PERL, 1.07, 1.09); brustmuschel(k, T, PERL, .07, .37); riemen(k, 1, KU2); flossenbein(k, TIEF, KU); gesicht(k, h, 'voll', None, WHAAR); quallenhut(k, T, PERL); arme(k, 'armbrust', harpune, None, **AK(h, PERL, T))
def tiefenschuetze(k): h = SA; uniformrock(k, TIEF, KU3, PERL, 'kreuz', PERL, l=.14); flossenbein(k, PERL, KU); gesicht(k, h, 'schnurr', None, BHAAR); schneckenhelm(k, T, PERL, .12, -.2, KU); arme(k, 'gewehr', lambda k, H: kristallgewehr(k, H, bajonett=True), None, beide=lambda k, s: epaulette(k, s, PERL), **AK(h, TIEF, T))
def riff(k): h = SB; wellenrock(k, TANG, KU3, .18); hemd(k, TANG, 1.06, 1.08); umhang(k, T, .3); riemen(k, 1, KU2); tasche(k, -1); seegras_(k, KU3); flossenbein(k, h, KU2); gesicht(k, h, None, None, GHAAR, KU3); haihelm(k); arme(k, 'gewehr', lambda k, H: kristallgewehr(k, H, 'jezail', .8, KU2), None, **AK(h, TANG, T))
def igelwerfer(k): h = SC; wellenrock(k, T, PERL, .17); hemd(k, LILA, 1.07, 1.09); riemen(k, -1, KU2); band_(k, 1, T); tasche(k, 1); flossenbein(k, TIEF, KU); gesicht(k, h, 'voll', None, RHAAR); igelhelm(k); arme(k, 'wurf', lambda k, H: seeigel(k, (H[0], H[1] + .05, H[2])), lambda k, H: seeigel(k, (H[0], H[1] + .03, H[2] + .03), .034), **AK(h, LILA, T))
def dampfschuetze(k): h = SA; feldmantel(k, TIEF, .1, KU3, T, KU2); tank(k); flossenbein(k, TIEF, BR); gesicht(k, h, None, None, BHAAR); taucherhelm(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'donner', KU2, BR, BR), None, hand=BR, **AK(h, TIEF, T))
def garde(k): h = SD; uniformrock(k, T, PERL, M_GOLD, 'kreuz', PERL, l=.1); schuppen(k, PERL, ROSA, .4, .505, 2); umhang(k, TIEF, .2); flossenbein(k, PERL, KU); perlenkette(k); gesicht(k, h, 'voll', None, WHAAR, KOR); muschelhelm(k, KU, KOR, PERL, .15); arme(k, 'gewehr', lambda k, H: kristallgewehr(k, H, 'muskete', 1.2, TIEF, M_GOLD, bajonett=True), None, beide=schulter_(M_GOLD, PERL), **AK(h, T, PERL))
def kristallschuetze(k): h = SB; wellenrock(k, TIEF, KU3, .16); hemd(k, KU3, 1.06, 1.08); patronengurt(k, 1, TIEF, LEU); patronengurt(k, -1, TIEF, LEU); flossenbein(k, TIEF, KU); gesicht(k, h, None, 'kurz', GHAAR); flossenhelm(k, BR, T); arme(k, 'gewehr', lambda k, H: kristallgewehr(k, H, 'repetier', 1.1), None, **AK(h, KU3, T))
def dreizackwaechter(k): h = SC; wellenrock(k, T, PERL, .12, .155); schuppenhemd(k, KU, KU3); brustmuschel(k, PERL, T, .09); q(1, 0) and umhang(k, TIEF, .18); flossenbein(k, TIEF, KU); gesicht(k, h, 'voll', None, WHAAR); muschelhelm(k, KU, T, PERL, .14); arme(k, 'steht', dreizack_, lambda k, H: mschild(k, H, (.185, .2)), beide=schulter_() if FEIN[0] else None, w=1.06, **AK(h, KU))
def blaeser(k): h = SA; robe(k, TIEF, KU3, .05, T, guertel_=None); umhang(k, T, .2); perlenkette(k, PERL); flossenbein(k, TIEF, KU); gesicht(k, h, 'schnurr', None, WHAAR); faecherkamm(k, T, PERL, .15, .11, -.04); kappe(k, KU); arme(k, 'steht', lambda k, H: grosshorn(k, (H[0] - .02, H[1] + .03, H[2] + .02), 1.25), None, **AK(h, TIEF, T))
def kristallwerfer(k):
    h = SD; robe(k, TIEF, KU3, .06, T, guertel_=None); schuppen(k, KU, KU3, .35, .505, 3); tank(k, KU); [kristall_(k, (x, .47, -.15), .12, .03) for x in (-.05, .05)]; flossenbein(k, TIEF, BR); gesicht(k, h, 'voll', None, BHAAR); schneckenhelm(k, KU3, T, .16, -.15, BR)
    def rohr_(k, H): gewehr(k, H, 'donner', TIEF, BR, BR); x, y, z = H; wicht_(k, lambda: (kristall_(k, (x, y + .02, z + .36), .2, .05, PI / 2), [kristall_(k, (x + a, y + .02 + b, z + .36), .12, .028, PI / 2) for a, b in ((.04, .02), (-.04, .02), (0, -.045))]))
    arme(k, 'gewehr', rohr_, None, hand=BR, **AK(h, TIEF, T))
def sprengmeister(k): h = SB; hemd(k, PERL, 1.06, 1.08); wellenrock(k, KU2, PERL, .17); schuerze(k, TIEF, .08, .09, .215, .125); band_(k, 1, T); flossenbein(k, TIEF, BR); gesicht(k, h, None, None, GHAAR); taucherhelm(k, KU, LEU, KOR); arme(k, 'fass', None, None, hand=BR, **AK(h, PERL, T)); pulverfass(k, c=0x5a8f88, reif_=BR)
def arbeiter(k, frau=0):
    h = SA if frau else SC
    if frau: robe(k, T, PERL, .06, PERL, guertel_=None); perlenkette(k); barfuss(k, h); gesicht(k, h, None, 'lang', RHAAR, ROSA); reifband_(k, PERL)
    else: hemd(k, PERL, 1.06, 1.08); wellenrock(k, T, PERL, .18); tasche(k, 1); flossenbein(k, h, KU2); gesicht(k, h, 'schnurr', 'kurz', BHAAR); hut(k, 0xcfd6a0, T)
    arme(k, 'haengt', None, None, **AK(h, PERL, T))
def dreizackzeichen(k, c=PERL, s=1.): [platte(k, c, [(x * s, y * s) for x, y in O], .012, (0, -.0, .004)) for O in ([(-.014, -.17), (.014, -.17), (.014, .16), (0, .2), (-.014, .16)], [(-.1, -.02), (.1, -.02), (.1, .01), (-.1, .01)], [(.075, -.02), (.1, -.02), (.105, .11), (.085, .15), (.072, .11)], [(-.1, -.02), (-.075, -.02), (-.072, .11), (-.085, .15), (-.105, .11)], [(-.05, -.12), (.05, -.12), (.05, -.095), (-.05, -.095)])]
def banner_(k): h = SB; wellenrock(k, T, PERL, .14); schuppenhemd(k, PERL, ROSA); q(1, 0) and umhang(k, T, .25); flossenbein(k, TIEF, KU); perlenkette(k); gesicht(k, h, None, 'lang', WHAAR); faecherkamm(k, PERL, KOR, .13); reifband_(k, KU); arme(k, 'steht', lambda k, H: banner(k, H, 'zungen', .46, .48, zeichen=dreizackzeichen, saum=PERL, holz=KU2, spitze=lambda k: wicht_(k, lambda: [platte(k, (PERL, ROSA)[i % 2], [(math.sin(a) * .01, .0), (math.sin(a - w) * .13, math.cos(a - w) * .13), (math.sin(a) * .145, math.cos(a) * .145), (math.sin(a + w) * .13, math.cos(a + w) * .13)][::-1], .016) for w in [q(.17, .3)] for i, a in enumerate(q((-.9, -.55, -.2, .2, .55, .9), (-.7, 0, .7)))])), lambda k, H: grosshorn(k, H, .55), **AK(h, PERL, T))
def heilerin(k): h = SA; robe(k, PERL, KU3, .03, T, guertel_=None); schulterkragen(k, T, .165, .4, 7, PERL); heilertasche(k); perlenkette(k, ROSA); barfuss(k, h); gesicht(k, h, None, 'lang', GHAAR, ROSA); quallenhut(k, ROSA, PERL); arme(k, 'locker', perlenstab, lambda k, H: korb(k, H, PERL, ((TANG, 0), (KOR, 1), (LEU, 2), (ROSA, 3))), **AK(h, PERL, T))
def perlenstab(k, H): b = schaft(k, H, .7, .3, KU2, .0125); wicht_(k, lambda: (kugel(k, 0xe6fffa, (b[0], b[1] + .05, b[2]), .036, 10, 'g'), [rohr(k, KU3, [(b[0], b[1] - .02, b[2], .012, .012), (b[0] + e * .055, b[1] + .03, b[2], .01, .01), (b[0] + e * .04, b[1] + .1, b[2], .003, .003)], 6, 2) for e in (1, -1)], rohr(k, T, [(b[0], b[1] - .08, b[2], .018, .018), (b[0], b[1] - .03, b[2], .02, .02)], 7, 1, mt(T))))
# ---------- Seepferdreiter ----------
def seepferd(k, c=0x8cc4b8, c2=KOR):
    """Seepferd mit Hufen: Flossenkamm am Hals, Röhrenmaul, Ohrflossen, Bauchringe"""
    pferd(k, c, c2)
    with wichtig(k):
        platte(k, c2, [(-.1, .0), (-.04, .03), (.03, .12), (.08, .22), (.09, .3), (.03, .29), (.02, .23), (-.035, .24), (-.03, .17), (-.1, .17), (-.08, .1), (-.15, .09)] if FEIN[0] else [(-.1, 0), (.03, .12), (.09, .3), (-.035, .24), (-.03, .17), (-.1, .17)], .014, (0, .56, .24), (0, -PI / 2, 0), c2=tint(c2, 1.25)); rohr(k, tint(c, 1.1), [(0, .7, .43, .036, .038), (0, .665, .5, .026, .027), (0, .645, .56, .03, .03)], 9, 1, up=(0, 1, 0)); [platte(k, c2, [(0, -.03), (e * .06, -.03), (e * .045, 0), (e * .075, .03), (e * .035, .035), (0, .055)][::e], .009, (e * .04, .745, .34), (0, e * .6, 0), c2=tint(c2, 1.25)) for e in q((1, -1), ())]
    q(1, 0) and [rohr(k, tint(c, 1.2), [(0, .47, z, .127, .11), (0, .47, z + .018, .127, .11)], 14, 1, up=(0, 1, 0)) for z in (-.2, .1, .16)]
def reiter_(k, h, koerper_, kopf_, haltung, re, li=None, hose=TIEF, schuh=KU, **kw):
    reitbeine(k, hose, schuh)
    with sitz(k): koerper_(k); kopf_(k)
    arme_reiter(k, haltung, re, li, **{**AK(h), **kw})
def decke_(k, c=T, l=.2, z=5): decke(k, c, PERL, l, z, .11, -.23); brustgurt(k, KU2, PERL, T if c != T else KOR); sattel(k, TIEF)
def seereiter(k, st=0):
    h = SA if not st else SD; seepferd(k, 0x8cc4b8 if not st else 0xe6c48e, KOR if not st else 0xd9794a); decke_(k, T, .18 if not st else .23)
    reiter_(k, h, (lambda k: (hemd(k, PERL), band_(k, 1, T))) if not st else (lambda k: (schuppenhemd(k, KU, KU3), q(1, 0) and umhang(k, T, .28))), lambda k: (gesicht(k, h, None if not st else 'voll', 'lang' if not st else None, RHAAR if not st else WHAAR, KU if not st else KOR), flossenhelm(k, KU, T, False) if not st else muschelhelm(k, PERL, T)), 'reiter', lambda k, H: korallenspeer(k, H, 1.0 if not st else 1.06, KOR if not st else ROSA), lambda k, H: mschild(k, H, (.12, .13) if not st else (.14, .15), ross=True), c=PERL if not st else KU, auf=T, beide=schulter_() if st else None)
def ritter(k): h = SB; seepferd(k, TIEF, KU3); q(1, 0) and panzerdecke(k, KU, KU3); decke(k, T, PERL, .25, 5, .12, -.24); sattel(k, TIEF); reiter_(k, h, lambda k: (schuppenhemd(k, PERL, ROSA), q(1, 0) and umhang(k, T, .24)), lambda k: (gesicht(k, h, 'voll', None, WHAAR), schneckenhelm(k, PERL, T, .18, -.45, KU)), 'reiter', lambda k, H: dreizack_(k, H, 1.12, 1.2), lambda k, H: mschild(k, H, (.15, .17), ross=True), beide=schulter_(), schiene=KU)
def gischt(k): h = SC; seepferd(k, 0xe9dccb, 0x6fa8a0); decke_(k, TIEF, .2); holster(k); reiter_(k, h, lambda k: (hemd(k, T), patronengurt(k, 1, TIEF, LEU)), lambda k: (gesicht(k, h, 'schnurr', None, BHAAR), haihelm(k, 0x6f8896)), 'gewehr', lambda k, H: kristallgewehr(k, H, 'karabiner'), None, c=T, auf=PERL)
def panzerreiter(k): h = SD; seepferd(k, 0xe8a08a, PERL); (panzerdecke(k, PERL, ROSA) if FEIN[0] else decke(k, PERL, ROSA, .26, 0, .12, -.25)); decke(k, T, KU, .2, 4, .1, -.22); q(1, 0) and rossstirn(k, KU); sattel(k, TIEF); reiter_(k, h, lambda k: (hemd(k, TIEF), schuppen(k, KU, KU3, .27, .505, 4), brustmuschel(k, PERL, ROSA, .1), q(1, 0) and umhang(k, T, .28)), lambda k: (gesicht(k, h, None, None, BHAAR), krebshelm(k, KU)), 'zuegel', lambda k, H: perlenklinge(k, H, .5, 'breit'), None, beide=schulter_(), c=TIEF, schiene=PERL)
def spaeher(k): h = SA; seepferd(k, 0xa9b8d8, 0x6a86b8); decke_(k, PERL, .15, 0); satteltaschen(k, KU2, T); reiter_(k, h, lambda k: (hemd(k, KU3), umhang(k, T, .38), perlenkette(k)), lambda k: (gesicht(k, h, None, 'zopf', GHAAR, KOR, T), reifband_(k)), 'zuegel', lambda k, H: grosshorn(k, H, .7), None, c=KU3, auf=T)
FIG = volk(u_f48=dreizackwaechter, u_spear_f48=speer, u_spear_f48_1=lambda k: speer(k, 1), u_sword_f48=klinge, u_sword_f48_1=lambda k: klinge(k, 1), u_archer_f48=bogner, u_archer_f48_1=lambda k: bogner(k, 1), u_xbow_v48=harpunier, u_musk_v48=tiefenschuetze, u_skirm_v48=riff, u_gren_v48=igelwerfer, u_gunner_f48=dampfschuetze, u_guard_v48=garde, u_rep_f48=kristallschuetze, u_keg_f48=sprengmeister, u_worker_f48=arbeiter, u_worker_f48_1=lambda k: arbeiter(k, 1),
    u_banner_f48=banner_, u_healer_f48=heilerin, u_sp48a_v48=blaeser, u_sp48b_v48=kristallwerfer, u_rider_f48=seereiter, u_rider_f48_1=lambda k: seereiter(k, 1), u_knight_f48=ritter, u_drag_f48=gischt, u_cuir_v48=panzerreiter, u_scout_f48=spaeher)
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(48, FIG)
