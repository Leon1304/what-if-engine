# Trachten des Volkes 57 Hethiter, siehe tracht.py: hohe spitze Helme mit Wangenklappen und langem Schweif, Kammhelm mit Stirnlocke, spitze Filzhüte, runde Kappen, langer Schleier über dem Rundhut der Frauen,
# kurze Wickelröcke mit Fransen, lange Wollmäntel, Schuppenhemden aus Bronze, Schnabelschuhe mit hochgebogener Spitze, achtförmige Schilde mit schmaler Taille, eiserne Speere, Kriegsbeile mit Fingerklinge.
# Pferde stämmig, mit gebundenem Stirnbüschel und Fransendecke. Zeichen: Hirschkopf und schreitender Löwe. Bewusst anders als Assyrer (Lockenbart, Stufenzinnen), Terrakotta (Tonrisse) und Babylonier (blaue Ziegel).
from tracht import *
import tracht as TR, copy
from neuvolk import spaete, sparsam
from schlank import ringe_s as ringe, schlauch, stange, kiste, perle, rohr
import spaet as SP
H57, HB57, HC57 = 0xcf9668, 0xb27a50, 0xe2b48c                             # drei Hauttöne
HAAR, HAAR2, HAAR3, HAAR4 = 0x231813, 0x4c2f1e, 0x7a4e2e, 0xa39a90
LEI, OCK, ROT, WAL, BLG = 0xeee3cc, 0xcb9544, 0x9c4632, 0x6f5638, 0x5c6a70   # Wolle, Ocker, Krapprot, Walnuss, Schiefer
BRZ, BRZ2, EIS, EIS2, STA = 0xcf9440, 0x9c6a2c, 0x8d959b, 0x646c73, 0xd3d8dc  # Bronze, Eisen
LED, LED2, HO, HO2 = 0x7c4e30, 0x3e291b, 0x8f6742, 0x5f4029
LOEW, MAEHN, TON, TON2 = 0xcfa060, 0x7c4c28, 0xb0613c, 0x8a4529               # Löwenfell, gebrannter Ton
def fl(k, P, c, m=None): two(k, P, [tuple(range(len(P)))], c, m or mt(c))
# ---------- Zeichen ----------
def bild(k, P, c, z=.006, m=None):
    """Flaches Bild, nur von vorn sichtbar (spart die verdeckte Rückseite); Umlaufsinn egal"""
    a = sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(P, P[1:] + P[:1])); k.add([(x, y, z) for x, y in (P if a > 0 else P[::-1])], [tuple(range(len(P)))], c, m or mt(c), jit=.02)
def hirsch(k, s=.1, c=LEI, z=.006):
    """Hirschkopf von vorn mit breitem Geweih, als flaches Bild"""
    q = lambda P, e=1: [(x * s * e, y * s) for x, y in P]; bild(k, q([(-.09, -.95), (.09, -.95), (.2, -.2), (.13, .12), (-.13, .12), (-.2, -.2)]), c, z)
    for e in (1, -1): bild(k, q([(.19, -.12), (.52, .0), (.16, .08)], e), c, z); bild(k, q([(.03, .1), (.14, .1), (.45, .28), (.78, .3), (.6, .42), (.95, .72), (.68, .66), (.68, 1.05), (.48, .62), (.3, .95), (.3, .5)], e), c, z)
def loewe(k, s=.1, c=LEI, z=.006, m2=OCK):
    """Schreitender Löwe nach links: gestreckter Leib, runde Mähne, erhobener Schweif mit Quaste, als flaches Bild; m2 = Farbe der Mähne"""
    q = lambda P: [(x * s, y * s) for x, y in P]
    bild(k, q([(-.5, .1), (-.88, -.5), (-.98, -.66), (-.62, -.66), (-.28, -.12), (.42, -.02), (.42, -.3), (.24, -.55), (.24, -.66), (.6, -.66), (.72, -.2), (.92, .0), (.9, .36), (.7, .46), (-.4, .42)]), c, z); bild(k, q([(-.3, -.1), (-.18, -.66), (.12, -.66), (.0, -.55), (.02, -.07)]), c, z); bild(k, q([(.52, -.04), (.8, -.35), (.78, -.66), (1.12, -.66), (1.0, -.5), (.98, -.25), (.9, .1)]), c, z)
    bild(k, q([(.8, .4), (1.12, .4), (1.28, .72), (1.1, .98), (1.14, .7), (1.04, .52), (.8, .46)]), c, z); bild(k, q([(1.14, .86), (1.2, 1.02), (1.02, 1.14), (.92, 1.0)]), m2, z + .001)
    bild(k, q([(-.34, .08), (-.2, .4), (-.3, .74), (-.58, .92), (-.9, .84), (-1.02, .56), (-.94, .14), (-.62, -.12)]), m2, z + .003); bild(k, q([(-.62, .3), (-.64, .62), (-.86, .7), (-1.08, .58), (-1.3, .46), (-1.3, .28), (-1.14, .2), (-.84, .16)]), c, z + .006)
# ---------- Füße ----------
def schnabel(k, bein, schuh, w=1., wade=None, band=None, s=1.):
    """Beine mit Schnabelschuhen: die Spitze biegt sich vor dem Fuß nach oben"""
    for i, q in enumerate((1, -1)):
        with k.part(f'leg{i}', (q * .052, HIP, 0)):
            stange(k, bein, (0, -.1, 0), (0, .015, 0), .046 * w, 5, .95); stange(k, wade or bein, (0, -.17, 0), (0, -.085, 0), .034, 5, 1.15); kiste(k, schuh, (0, -.19, .01), (.068, .048, .106)); band and rohr(k, band, (0, -.15, 0), .042, .03, 5, 1.05, m=mt(band))
            V = [(-.034, -.19, .063), (.034, -.19, .063), (.034, -.142, .063), (-.034, -.142, .063), (-.02, -.186, .063 + .042 * s), (.02, -.186, .063 + .042 * s), (.017, -.146, .063 + .03 * s), (-.017, -.146, .063 + .03 * s), (0, -.186 + .098 * s, .063 + .05 * s)]
            k.add(V, [(1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (5, 6, 8), (6, 7, 8), (7, 4, 8), (4, 5, 8)], schuh, mt(schuh), jit=.03)
# ---------- Rumpf ----------
def fransen(k, w=1., lang=False, c=LEI, r=None):
    y0, r = (.05, .15) if lang else (.115, r or .128); lat(k, [(r * w * 1.06, y0 - .012), (r * w * .985, y0 + .026)], c, 8, s=(1, 1, .82), cap=False, jit=.09, m=mt(c))
def wickel(k, c=T, rock=LEI, saum=ROT, gurt=LED, w=1., schraeg=True):
    """Kurzer Wickelrock: Bahn schräg übergeschlagen, Fransensaum; Hemd in Spielerfarbe"""
    torso(k, c, mt(c), rock, mt(rock), gurt, w); fransen(k, w, False, saum)
    schraeg and (fl(k, [(-.075 * w, .236, .073 * w), (.07 * w, .236, .075 * w), (.03 * w, .1, .116 * w), (-.035 * w, .07, .12 * w)], rock), fl(k, [(.072 * w, .236, .078 * w), (.03 * w, .1, .119 * w), (.006 * w, .092, .1205 * w), (.044 * w, .236, .0815 * w)], saum))
def mantel57(k, c=T, saum=LEI, gurt=LED, w=1., bahn=True):
    """Langes Wollgewand mit Fransensaum und schräg über die Brust gelegter Bahn"""
    torso(k, c, mt(c), c, mt(c), gurt, w, True); fransen(k, w, True, saum); bahn and (fl(k, [(.1 * w, .415, .012), (.05 * w, .425, .062 * w), (-.075 * w, .25, .083 * w), (-.1 * w, .25, .05 * w)], saum), fl(k, [(.1 * w, .415, -.012), (.05 * w, .425, -.062 * w), (-.075 * w, .25, -.083 * w), (-.1 * w, .25, -.05 * w)], saum))
def schuppen(k, c=BRZ, c2=BRZ2, w=1., n=4, latz=True):
    """Schuppenhemd: versetzte Reihen, spitze Enden, darunter Rock in Spielerfarbe"""
    for i in range(n): y = .245 + i * .172 / n; rohr(k, (c, c2)[i % 2], (0, y, 0), (.117 - .002 * i) * w, .172 / n + .006, 8, .9, sq=.8)
    latz and lappen(k, c, 7, w * 1.02, .062, .0, .246)
def umhang(k, c=T, l=.3, w=.13, saum=LEI, z=-.085):
    """Wollumhang mit Fransen, unten rund"""
    cape(k, c, mt(c), l, w, z=z)
def loewenfell(k, l=.27, dz=0.):
    """Löwenfell über den Schultern: Mähnenkragen, Rücken mit Schweif"""
    with k.at((0, 0, -dz)):
        fl(k, [(-.13, .425, -.05), (.13, .425, -.05), (.15, .3, -.115), (.115, .43 - l, -.14), (.03, .44 - l * .8, -.145), (-.03, .44 - l * .8, -.145), (-.115, .43 - l, -.14), (-.15, .3, -.115)], LOEW); schlauch(k, [LOEW, MAEHN], [(0, .45 - l * .8, -.15), (.03, .33 - l * .8, -.175), (.05, .25 - l * .8, -.18)], [.016, .014, .024], 4, ende=True)
    lat(k, [(.158, .37), (.12, .425), (.066, .452)], [MAEHN, tint(MAEHN, 1.2)], 9, s=(1, 1, .88), cap=False, jit=.12)
def koecher(k, n=4, c=ROT): stange(k, c, (.03, .19, -.13), (.085, .42, -.135), .04, 6, 1.15, m=mt(c), anfang=True); stange(k, BRZ, (.077, .385, -.135), (.087, .425, -.135), .049, 6, ende=True); [kiste(k, LEI, (.072 + i * .018, .42 + (i % 2) * .015, -.145 + (i % 2) * .02), (.012, .055, .012), (0, 0, -.23)) for i in range(n)]
def dolch(k): stange(k, LED2, (-.03, .25, .09), (-.095, .175, .085), .017, 4, .5); stange(k, BRZ, (-.03, .25, .09), (-.005, .28, .092), .012, 4, ende=True)
# ---------- Kopf ----------
GROB = [False]                                                              # Mannschaft im Wagen: einfacher Kopf mit weniger Dreiecken
def kopf57(k, haut=H57, haar=HAAR, bart_=0, lang=True, haare=True):
    """Glatt rasiert mit langem, zurückgenommenem Haar; bart_ 1 kurzer Vollbart, 2 grauer langer Bart"""
    if GROB[0]:
        lat(k, [(.034, .4), (.05, .432), (.08, .475), (.083, .55)], haut, 7, cap=False, jit=.02); [k.add([(e * .031 - .011, .518, .083), (e * .031 + .011, .518, .083), (e * .031 + .011, .543, .083), (e * .031 - .011, .543, .083)], [(0, 1, 2, 3)], 0x22160f, jit=0) for e in (1, -1)]; bart_ == 1 and k.ball(haar, (0, .467, .05), (.06, .055, .04), 0, 0, (0, 0, 0))
    else: head(k, haut, haar, haar if bart_ == 1 else None, hairs=False)
    haare and k.ball(haar, (0, .515, -.03), (.086, .066, .066), 0, 0, (0, 0, 0)); lang and kiste(k, haar, (0, .375, -.082), (.128, .15, .05), (.12, 0, 0)); bart_ == 2 and k.cone(haar, (0, .468, .045), .056, -.11, 5, (.2, 0, 0))
def schweif(k, h, c=T, l=.36, d=1., z0=-.004):
    """Langer Schweif vom Helmspitz über den Rücken"""
    perle(k, BRZ, (0, h, z0), .021); schlauch(k, c, [(0, h, z0), (0, h + .045, z0 - .055 * d), (0, h - .02, -.155), (0, h - .02 - l * .55, -.205), (0, h - .02 - l, -.19)], [.012, .03 * d, .034 * d, .036 * d, .004], 5, mt(c))
def spitzhelm(k, c=BRZ, tail=T, haut=H57, haar=HAAR, bart_=0, h=.765, rand=None, l=.36, d=1., reif=2):
    """Hoher spitzer Helm mit Stirnreif, breiten Wangenklappen und Nackenschirm"""
    r = rand or tint(c, .72); kopf57(k, haut, haar, bart_, False, False); lat(k, [(.103, .545), (.1, .605), (.064, .69), (.014, h)], [c, tint(c, 1.1), c], 8, (0, 0, -.004), PI / 8, cap=False); lat(k, [(.108, .54), (.107, .568)], r, 8, (0, 0, -.004), PI / 8, cap=False, m=mt(r)); reif > 1 and lat(k, [(.0855, .643), (.077, .663)], r, 8, (0, 0, -.004), PI / 8, cap=False, m=mt(r))
    for q in (1, -1): fl(k, [(q * .103, .55, .05), (q * .106, .55, -.022), (q * .09, .43, .028), (q * .074, .425, .066)], c)
    fl(k, [(-.1, .55, -.04), (0, .55, -.112), (.1, .55, -.04), (.112, .445, -.06), (0, .44, -.14), (-.112, .445, -.06)], tint(c, .9)); schweif(k, h, tail, l, d) if tail else reif > 1 and perle(k, r, (0, h, -.004), .026)
def kammhelm(k, c=BRZ, kamm=T, haut=H57, haar=HAAR, h=.72, l=.4, tail=None):
    """Helm des Königstors: gebogener Kamm von der Stirn bis in den Nacken, Stirnhorn, langer Schweif"""
    spitzhelm(k, c, None, haut, haar, 0, h, None, reif=1); A = [(.108, .585), (.13, .66), (.085, .78), (-.01, .835), (-.11, .775), (-.155, .64), (-.165, .5)]; B = [(.097, .585), (.085, .64), (.05, .7), (0, .73), (-.05, .7), (-.095, .64), (-.125, .5)]
    for (z0, y0), (z1, y1), (u0, v0), (u1, v1) in zip(A, A[1:], B, B[1:]): [k.add([(q * .017, y0, z0), (q * .017, y1, z1), (q * .017, v1, u1), (q * .017, v0, u0)], [(0, 3, 2, 1)[::q]], kamm, mt(kamm), jit=.03) for q in (1, -1)]; k.add([(-.017, y0, z0), (.017, y0, z0), (.017, y1, z1), (-.017, y1, z1)], [(0, 1, 2, 3)], tint(kamm, .86), mt(kamm), jit=.03)
    schlauch(k, tail or kamm, [(0, .52, -.13), (0, .4, -.19), (0, .52 - l, -.2)], [.026, .038, .004], 5, mt(tail or kamm)); schlauch(k, LEI, [(0, .6, .1), (0, .66, .155), (0, .715, .15), (0, .71, .115)], [.017, .015, .011, .004], 4)
def filzhut(k, c=T, rand=LEI, haut=HB57, haar=HAAR, bart_=0, h=.83, knick=.05, rippen=True):
    """Hoher spitzer Filzhut mit gerolltem Rand, die Spitze neigt sich leicht nach hinten"""
    kopf57(k, haut, haar, bart_); lat(k, [(.105, .535), (.122, .558), (.106, .59)], rand, 8, (0, 0, -.006), PI / 8, cap=False, m=mt(rand), jit=.05); z = lambda y: -.006 - knick * ((y - .57) / (h - .57)) ** 2; schlauch(k, [c, c, c], [(0, .575 + (h - .575) * t, z(.575 + (h - .575) * t)) for t in (0, .33, .68, 1)], [.1, .074, .042, .001], 8, mt(c)); rippen and lat(k, [(.086, .575 + (h - .575) * .28), (.078, .575 + (h - .575) * .36)], rand, 8, (0, 0, z(.575 + (h - .575) * .32)), PI / 8, cap=False, m=mt(rand))
def kappe(k, c=T, band=OCK, haut=H57, haar=HAAR, bart_=0, h=.63):
    """Runde Kappe, eng am Kopf, mit gewebtem Band"""
    kopf57(k, haut, haar, bart_); lat(k, [(.099, .53), (.1, .558)], band, 8, (0, 0, -.006), PI / 8, cap=False, m=mt(band)); lat(k, [(.098, .555), (.08, .605), (0, h)], c, 8, (0, 0, -.006), PI / 8, m=mt(c))
def schleier(k, c=T, haut=HC57, haar=HAAR2, hut=LEI, band=OCK):
    """Frauentracht: niedriger Rundhut, darüber ein langer Schleier bis zur Hüfte"""
    head(k, haut, haar, hairs=False); k.ball(haar, (0, .515, -.012), (.089, .062, .08), 0, 0, (0, 0, 0)); lat(k, [(.092, .55), (.096, .645), (0, .652)], [hut, c], 8, (0, 0, -.006), PI / 8, m=mt(c)); lat(k, [(.0955, .575), (.0975, .605)], band, 8, (0, 0, -.006), PI / 8, cap=False)
    P = [(-.07, .655, .05), (.07, .655, .05), (.115, .615, -.04), (.128, .43, -.062), (.15, .2, -.12), (0, .17, -.17), (0, .43, -.148), (0, .635, -.142), (-.115, .615, -.04), (-.125, .43, -.06), (-.15, .2, -.12)]; two(k, P, [(2, 3, 6, 7), (3, 4, 5, 6), (7, 6, 9, 8), (6, 5, 10, 9)], c, mt(c)); k.add([(-.098, .65, -.006), (.098, .65, -.006), (.115, .615, -.04), (0, .635, -.142), (-.115, .615, -.04)], [(0, 1, 2, 3, 4)], c, mt(c))
def wollhaube(k, c=WAL, haut=HB57, haar=HAAR, bart_=1):
    """Hirtenmütze aus Schaffell"""
    kopf57(k, haut, haar, bart_, False); lat(k, [(.104, .53), (.12, .575), (.09, .64), (0, .66)], [c, tint(c, 1.15), c], 9, (0, 0, -.006), PI / 9, jit=.13, m=mt(c))
# ---------- Schilde und Waffen ----------
def ACHT(w, h, t=.5): R = [(.5, -1), (.88, -.86), (1, -.55), (t, -.04), (t, .04), (1, .55), (.88, .86), (.5, 1)]; return [(x * w, y * h) for x, y in R] + [(-x * w, y * h) for x, y in R[::-1]]
def achtschild(k, p, ry, w=.125, h=.19, c=T, rand=BRZ, bild=None, kreuz=LEI):
    """Achtförmiger Schild: zwei runde Hälften, schmale Taille, Mittelrippe, zwei Buckel"""
    form(k, p, ry, ACHT(w, h), c, rand, 1.09, .03)
    with k.at(p, ry):
        kreuz and kiste(k, kreuz, (0, -.02, .012), (w * 1.0, .04, .026), ohne=(0, 3)); fl(k, [(-.011, -h * .93, .006), (.011, -h * .93, .006), (.009, 0, .041), (-.009, 0, .041)], rand); fl(k, [(-.011, h * .93, .006), (.011, h * .93, .006), (.009, 0, .041), (-.009, 0, .041)], rand)
        if bild == 'hirsch': k.st.append(k.st[-1] @ Matrix.Translation((0, h * .5, .026)) @ Matrix.Rotation(-.12, 4, 'X')); hirsch(k, w * .62, LEI); k.st.pop()
        else: [k.cone(rand, (0, e * h * .52, .016), .034, .03, 6, (PI / 2, 0, 0)) for e in (1, -1)]
def kuhschild(k, p, ry): achtschild(k, p, ry, .118, .185, T, LED, None, LED); [k.st.append(k.st[-1] @ Matrix.Translation(p) @ Matrix.Rotation(ry, 4, 'Y')), [bild(k, [(x * .118, y * .185) for x, y in P], LEI, .022) for P in (((.2, .3), (.7, .4), (.75, .75), (.35, .8)), ((-.75, -.7), (-.25, -.8), (-.2, -.45), (-.7, -.35)))], k.st.pop()]
def speer57(k, H, L=1.0, s=1., band=T, c=EIS):
    """Speer mit langem Blatt aus Eisen, Tülle umwickelt"""
    b, a = schaft(k, H, L, -.26, HO, .0135); klinge_(k, b, a, [(-.012, -.05), (.012, -.05), (.016, .0), (.036 * s, .05 * s), (0, .23 * s), (-.036 * s, .05 * s), (-.016, .0)], c, .014); band and stange(k, band, (b[0], b[1] - .14, b[2] - .014), (b[0], b[1] - .05, b[2] - .005), .021, 5, m=mt(band))
def lanze57(k, H, L=1.4, low=-.42, s=1.2):
    """Lange Lanze mit Fransenbündel in Spielerfarbe"""
    b, a = schaft(k, H, L, low, HO, .014); klinge_(k, b, a, [(-.012, -.05), (.012, -.05), (.03 * s, .04 * s), (0, .2 * s), (-.03 * s, .04 * s)], EIS, .014); rohr(k, T, (b[0], b[1] - .2, b[2] - .02), .046, .13, 6, .35, (.1, 0, 0), m='t'); stange(k, BRZ, (b[0], b[1] - .08, b[2] - .008), (b[0], b[1] - .045, b[2] - .005), .022, 5)
def kurzschwert(k, H, L=1.):
    """Breites Kurzschwert mit Mondknauf, die Klinge leicht nach vorn geschwungen"""
    with k.at(H, 0, L, .5):
        stange(k, LED2, (0, -.045, 0), (0, .04, 0), .016, 5); kiste(k, BRZ, (0, .035, 0), (.03, .022, .085), ohne=()); plate(k, [(-.024, .055), (.024, .055), (.034, .2), (.05, .33), (.045, .42), (.012, .37), (-.012, .22)], .016, EIS); plate(k, [(-.045, -.035), (-.052, -.075), (0, -.055), (.052, -.075), (.045, -.035), (0, -.03)], .024, BRZ)
def kriegsbeil(k, H, L=.36, s=1.):
    """Beil des Königstors: geschweifte Schneide, vier Finger am Rücken"""
    with k.at(H, 0, s, .42):
        stange(k, HO2, (0, -.15, 0), (0, L + .06, 0), .015, 5, ende=True); plate(k, [(.0, L - .05), (.075, L - .085), (.125, L - .075), (.15, L + .01), (.125, L + .085), (.075, L + .045), (.0, L + .03)], .02, STA); plate(k, [(.0, L + .03), (-.095, L + .07), (-.05, L + .015), (-.115, L + .015), (-.05, L - .015), (-.1, L - .05), (.0, L - .05)], .02, BRZ); stange(k, T, (0, L - .2, 0), (0, L - .1, 0), .021, 5, m='t')
def stierhorn(k, H): schlauch(k, [BRZ, LEI, LEI, BRZ2], [(H[0], H[1], H[2] - .02), (H[0] - .005, H[1] + .03, H[2] + .06), (H[0] - .01, H[1] + .1, H[2] + .14), (H[0] - .01, H[1] + .2, H[2] + .14), (H[0] - .01, H[1] + .23, H[2] + .125)], [.011, .02, .034, .05, .054], 6, ende=True); stange(k, T, (H[0] - .006, H[1] + .03, H[2] + .062), (H[0] - .009, H[1] + .062, H[2] + .1), .031, 5, m='t')
def krummstab(k, H):
    """Heilerstab: langer Stab, oben eingerollt, mit Licht und Bändern"""
    x, y, z = stab_(k, H, .7, c=HO); schlauch(k, HO, [(x, y - .01, z), (x, y + .08, z + .01), (x, y + .13, z + .07), (x, y + .09, z + .13), (x, y + .03, z + .11)], [.016, .017, .016, .015, .012], 4, ende=True); licht(k, (x, y + .045, z + .055), .046); [fl(k, [(x + q * .012, y - .04, z), (x + q * .034, y - .04, z), (x + q * .055, y - .25, z - .02), (x + q * .026, y - .23, z - .02)], c) for q, c in ((1, T), (-1, OCK))]
def schnabelkanne(k, H, s=1.):
    """Rote Schnabelkanne: runder Bauch, schräg hochgezogener Ausguss, Henkel"""
    with k.at((H[0], H[1] + .02, H[2] + .045), 0, s): lat(k, [(.02, -.085), (.056, -.04), (.05, .0), (.02, .025), (.018, .05)], [TON, tint(TON, 1.12), TON, TON], 7, cap=False); schlauch(k, TON, [(0, .045, -.004), (0, .085, .02), (0, .125, .07)], [.02, .026, .004], 5); schlauch(k, TON2, [(0, .06, -.012), (0, .05, -.06), (0, -.015, -.052)], [.009, .009, .009], 3)
def hirschlein(k, p, s=1., c=BRZ):
    """Kleiner Bronzehirsch als Standartenspitze"""
    with k.at(p, 0, s):
        kiste(k, c, (0, .06, 0), (.036, .04, .1), ohne=()); [fl(k, [(-.016, .065, b * .04), (.016, .065, b * .04), (.016, 0, b * .046), (-.016, 0, b * .046)], c) for b in (1, -1)]; stange(k, c, (0, .085, .04), (0, .15, .06), .016, 4, .8); stange(k, c, (0, .15, .045), (0, .138, .095), .015, 4, .6, anfang=True, ende=True)
        for q in (1, -1): fl(k, [(q * .008, .16, .05), (q * .07, .2, .035), (q * .1, .27, .03), (q * .055, .225, .03), (q * .045, .28, .03), (q * .025, .2, .04)], c)
def fahne57(k, H):
    """Banner mit schreitendem Löwen, Fransensaum, darüber ein bronzener Hirsch"""
    x, y, z = mast_(k, H, 1.14, c=HO2, knauf=None); hirschlein(k, (x, y - .004, z), .95); stange(k, HO, (x - .19, y - .07, z + .02), (x + .19, y - .07, z + .02), .013, 4, anfang=True, ende=True); tuch(k, x, y - .07, z, .35, .4, 'gerade', T, lambda k: loewe(k, .125, LEI, .02), None)
    [fl(k, [(x + (i - 2) * .07 - .032, y - .465, z + .055), (x + (i - 2) * .07 + .032, y - .465, z + .055), (x + (i - 2) * .07, y - .535, z + .07)], OCK if i % 2 else LEI) for i in range(5)]
def feuerkrug(k, H, s=1.): lat(k, [(.018 * s, -.085), (.062 * s, -.03), (.056 * s, .015), (.026 * s, .035), (.034 * s, .055)], [TON, T, TON, TON2], 7, (H[0], H[1], H[2] + .05), cap=LED2); k.ball(0xffb04a, (H[0], H[1] + .072 * s, H[2] + .05), (.022, .036, .022), 0, m='g')
def pithos_fass(k): lat(k, [(.05, 0), (.105, .05), (.128, .125), (.1, .2), (.07, .225), (.085, .245)], [TON, T, TON, TON2, TON2], 9, cap=LED2); [lat(k, [(.126, y), (.126, y + .015)], OCK, 9, cap=False) for y in (.112,)]; funke(k, LUNTE)
# ---------- Pferde ----------
def bueschel(k, c=T, s=1.):
    """Stirnbüschel: hoch gebundener Schopf zwischen den Ohren, fällt nach vorn"""
    stange(k, BRZ, (0, .765, .36), (0, .82, .365), .024 * s, 5); schlauch(k, c, [(0, .81, .365), (0, .875, .37), (0, .89, .425), (0, .825, .49)], [.02 * s, .04 * s, .036 * s, .003], 4, mt(c))
def ross57(k, c=0x7d5334, mane=0x2a1c14, saum=LEI, lang=False, zeug=ROT, busch_=T, dick=None, low=.3, **kw):
    """Stämmiges Bergpferd: Stehmähne, Stirnbüschel, Wolldecke mit Fransen, breites Brustband"""
    pferd(k, c, mane, **{**dict(maehne='kurz', dick=dick or (1. if lang else 1.12)), **kw})
    if lang: decke(k, [(z, w, y) for z, w, y in LANG], .25, T, saum, saum); brust(k, T, .25)
    else: decke(k, [(-.27, .122, .592), (-.02, .132, .583), (.14, .132, .583)], low, T, saum, saum); gurt(k, zeug, None)
    zaum(k, zeug); busch_ and bueschel(k, busch_); return SY
sb = lambda bein, schuh=LED2, w=1., wade=None, band=None, s=1.: lambda k: schnabel(k, bein, schuh, w, wade, band, s)
AS = lambda c=T, z=LEI, w=1., f=None, haut=None: a_(c, f, w, z and stulpe(z, 1.1, .45, .68), haut)
def nackt(haut=H57, z=BRZ, w=1.):
    """Bloßer Arm mit Reif"""
    return a_(haut, None, w, z and stulpe(z, 1.1, .5, .72), haut)
def kurz(c=T, haut=H57, z=None): return a_(c, None, 1.04, z and stulpe(z, 1.1, .5, .72), haut)
V57 = Volk(57, H57,
    bein={'*': sb(H57, LED2), 'worker': sb(HB57, LED), 'worker_1': sb(LEI, ROT, s=.65), 'spear': sb(HB57, LED), 'spear_1': sb(LEI, ROT, 1., LEI, BRZ), 'sword': sb(H57, ROT, 1., None, ROT), 'sword_1': sb(LED, ROT, 1.04, BRZ), 'archer': sb(HB57, OCK), 'archer_1': sb(BLG, ROT, s=.65), 'xbow': sb(WAL, LED2), 'healer': sb(LEI, ROT, s=.65), 'banner': sb(HC57, ROT, s=.65),
          'gunner': sb(WAL, LED2, 1.03), 'musk': sb(LEI, LED, 1., ROT, s=.65), 'skirm': sb(HC57, LED), 'gren': sb(LED, LED2, 1.05), 'keg': sb(HB57, LED, 1.08)},
    arm={'*': kurz(), 'worker': nackt(HB57, None, 1.02), 'worker_1': AS(LEI, ROT, 1.02, None, HC57), 'scout': kurz(T, HB57), 'spear': kurz(T, HB57), 'spear_1': AS(T, BRZ), 'sword': kurz(T, H57, BRZ), 'sword_1': AS(BRZ2, ROT, 1.04, None, HB57), 'archer': nackt(HB57), 'archer_1': AS(T, ROT, 1., None, HC57), 'xbow': AS(WAL, LEI, 1.04), 'healer': AS(LEI, OCK, 1.02, None, HC57), 'banner': kurz(T, HC57, BRZ),
         'rider': kurz(T, HC57), 'rider_1': AS(T, BRZ), 'knight': AS(EIS2, BRZ, 1.05), 'gunner': AS(T, LED, 1., None, HB57), 'musk': AS(T, LEI), 'skirm': kurz(T, HC57), 'gren': a_(LED, None, 1.08, stulpe(BRZ, 1.1), HB57), 'keg': nackt(HB57, LED, 1.12), 'drag': AS(T, ROT)},
    rumpf={'*': lambda k: wickel(k), 'worker': lambda k: (wickel(k, LEI, T, OCK, LED, 1.02), strap(k, 1, T, .05, f=1.04, m='t')), 'worker_1': lambda k: (mantel57(k, T, ROT, OCK, .98, False), schuerze(k, LEI, .12, .15, .09, .125)), 'scout': lambda k: wickel(k, T, LEI, T, LED, .98), 'spear': lambda k: wickel(k, T, LEI, ROT, LED, 1.02),
           'spear_1': lambda k: (torso(k, T, 't', T, 't', LED, 1.03), schuppen(k, BRZ, BRZ2, 1.0), fransen(k, 1.03)), 'sword': lambda k: (wickel(k, T, ROT, LEI, BRZ, 1.02), dolch(k)), 'sword_1': lambda k: (torso(k, T, 't', T, 't', ROT, 1.05), schuppen(k, BRZ, BRZ2, 1.04), fransen(k, 1.05, c=ROT)), 'archer': lambda k: (wickel(k, T, WAL, OCK, LED, .98), strap(k, -1, LED, .028, f=1.03)),
           'archer_1': lambda k: (mantel57(k, T, ROT, LED, 1.), strap(k, -1, LED, .03, f=1.05)), 'xbow': lambda k: (wickel(k, T, WAL, LEI, LED, 1.03), kragen(k, LEI, .155)), 'healer': lambda k: (mantel57(k, LEI, T, OCK, 1., False), fl(k, [(.02, .2, .104), (.07, .2, .1), (.085, .06, .13), (.02, .06, .14)], T), [perle(k, OCK, (x, y, z), .014) for x, y, z in ((-.045, .4, .07), (0, .385, .084), (.045, .4, .07))]),
           'banner': lambda k: (mantel57(k, T, OCK, ROT, 1.03, False)), 'knight': lambda k: (torso(k, T, 't', T, 't', LED2, 1.04), schuppen(k, EIS, EIS2, 1.03)), 'rider': lambda k: wickel(k, T, LEI, ROT, LED, 1., False), 'rider_1': lambda k: (torso(k, T, 't', T, 't', ROT, 1.03), schuppen(k, BRZ, BRZ2, 1.01)),
           'gunner': lambda k: (wickel(k, T, ROT, LEI, LED, 1.02), strap(k, 1, LED, .028, f=1.05), tasche(k, LED, -1)), 'musk': lambda k: (mantel57(k, T, LEI, ROT, 1.02, False), strap(k, 1, LEI, .026, f=1.05), kiste(k, LED2, (.1, .15, -.05), (.06, .07, .08))), 'skirm': lambda k: (wickel(k, T, OCK, LED, LED, .98), strap(k, -1, LED, .026, f=1.04)),
           'gren': lambda k: (wickel(k, T, LED, LEI, BRZ, 1.06), schuerze(k, LED, .14, .24, .1, .12), strap(k, 1, LED2, .026, f=1.09)), 'drag': lambda k: (wickel(k, T, BLG, LEI, LED, 1.02, False), strap(k, 1, LEI, .026, f=1.05)), 'keg': lambda k: (wickel(k, T, T, LEI, LED, 1.07, False), schuerze(k, LED, .14, .15, .1, .13))},
    kopf={'*': lambda k: spitzhelm(k), 'worker': lambda k: kappe(k, WAL, T, HB57, HAAR, 1), 'worker_1': lambda k: schleier(k), 'scout': lambda k: filzhut(k, LEI, T, HB57, HAAR2, 0, .77, .07, False), 'spear': lambda k: filzhut(k, T, OCK, HB57, HAAR, 1, .74, .03, False), 'spear_1': lambda k: spitzhelm(k, BRZ, T, H57, HAAR, 0, .76, ROT), 'sword': lambda k: spitzhelm(k, BRZ2, T, H57, HAAR, 0, .72, BRZ, .3, .9, 1), 'sword_1': lambda k: kammhelm(k, BRZ, T, HB57, HAAR),
          'archer': lambda k: kappe(k, ROT, LEI, HB57, HAAR), 'archer_1': lambda k: filzhut(k, T, LEI, HC57, HAAR2, 0, .85), 'xbow': lambda k: wollhaube(k, WAL, H57, HAAR4, 1), 'healer': lambda k: schleier(k, T, HC57, HAAR3, LEI, OCK), 'banner': lambda k: spitzhelm(k, BRZ, LEI, HC57, HAAR2, 0, .78, T, .4, 1., 1), 'knight': lambda k: spitzhelm(k, EIS, T, H57, HAAR, 1, .8, BRZ, .42, 1.12, 1), 'rider': lambda k: spitzhelm(k, BRZ2, T, HC57, HAAR3, 0, .72, LED2, .28, .85, 1), 'rider_1': lambda k: spitzhelm(k, BRZ, T, H57, HAAR, 1, .77, ROT, .36),
          'gunner': lambda k: kappe(k, T, LED, HB57, HAAR, 1), 'musk': lambda k: filzhut(k, T, ROT, H57, HAAR4, 2, .8), 'skirm': lambda k: kappe(k, WAL, T, HC57, HAAR3), 'gren': lambda k: spitzhelm(k, EIS2, None, HB57, HAAR, 1, .7, BRZ), 'drag': lambda k: spitzhelm(k, BRZ2, T, HB57, HAAR, 0, .72, BRZ, .26, .85, 1), 'keg': lambda k: kappe(k, LEI, ROT, HB57, HAAR4, 1)},
    ruecken={'*': lambda k: None, 'worker': lambda k: (lat(k, [(.05, .17), (.09, .23), (.075, .33), (.05, .36), (.06, .385)], [TON, OCK, TON, TON2], 8, (0, 0, -.17), cap=0xe2c270)), 'worker_1': lambda k: None, 'spear': lambda k: umhang(k, T, .25, .125), 'spear_1': lambda k: umhang(k, T, .3, .135, z=-.09), 'sword': lambda k: umhang(k, T, .22, .125), 'sword_1': lambda k: loewenfell(k), 'archer': lambda k: koecher(k, 3), 'archer_1': lambda k: koecher(k, 4, OCK), 'xbow': lambda k: ruecklast(k, LED, (.13, .15, .06), .2),
             'banner': lambda k: loewenfell(k, .3), 'knight': lambda k: umhang(k, T, .3, .14, z=-.092), 'rider': lambda k: umhang(k, T, .24, .125), 'rider_1': lambda k: umhang(k, T, .28, .13, z=-.09), 'scout': lambda k: umhang(k, T, .26, .125), 'musk': lambda k: ruecklast(k, LED, (.15, .13, .06), .25), 'skirm': lambda k: kiste(k, LED, (-.03, .16, -.13), (.14, .12, .06)), 'drag': lambda k: None},
    schild={'*': lambda k, p, ry: achtschild(k, p, ry, .11, .17), 'spear': kuhschild, 'spear_1': lambda k, p, ry: achtschild(k, p, ry, .13, .2, T, BRZ, 'hirsch'), 'sword': lambda k, p, ry: achtschild(k, p, ry, .115, .165, T, LED2, None, OCK), 'sword_1': lambda k, p, ry: achtschild(k, p, ry, .125, .18, T, BRZ, None, ROT), 'rider': lambda k, p, ry: achtschild(k, p, ry, .1, .15, T, LED, None, LEI), 'rider_1': lambda k, p, ry: achtschild(k, p, ry, .112, .165, T, BRZ, None, ROT), 'knight': lambda k, p, ry: achtschild(k, p, ry, .118, .175, T, EIS, 'hirsch', None)},
    speer={'*': speer57, 'spear': lambda k, H: speer57(k, H, .98, .9, None, BRZ), 'spear_1': lambda k, H: speer57(k, H, 1.12, 1.15), 'rider': lambda k, H: speer57(k, H, 1.05, .95, T, BRZ), 'rider_1': lambda k, H: speer57(k, H, 1.24, 1.15)}, klinge={'*': kurzschwert, 'sword_1': lambda k, H: kriegsbeil(k, H)}, lanze=lambda k, H: lanze57(k, H),
    bogen={'*': dict(L=.27, wood=0x7c5632, rec=False, tip=LEI), 'archer_1': dict(L=.31, wood=0x5a3a22, rec=True, tip=BRZ)}, armbrust=xbow, signal=stierhorn, stab=krummstab, linke={'healer': schnabelkanne, '*': lambda k, H: None}, fahne=fahne57, bombe=feuerkrug,
    gewehr={'gunner': dict(L=.52, r=.022, lunte=True, stock=HO, metal=BRZ), 'musk': dict(L=.72, r=.016, lunte=True, stock=HO2, metal=BRZ2), 'skirm': dict(L=.84, r=.0125, stock=HO, metal=BRZ2), 'drag': dict(L=.44, r=.017, stock=HO2, metal=BRZ)},
    fass=pithos_fass,
    ross={'*': ross57, 'scout': lambda k: ross57(k, 0xb98f60, 0x4a3422, ROT, low=.34), 'rider': lambda k: ross57(k, 0x8a5a36, 0x2a1c14, LEI, zeug=LED), 'rider_1': lambda k: ross57(k, 0xc9c0b2, 0x6f675c, ROT, zeug=ROT), 'knight': lambda k: (ross57(k, 0x4a3628, 0x1c1410, OCK, True, BRZ), rossstirn(k, BRZ))[0], 'drag': lambda k: ross57(k, 0x6a4630, 0x20160f, LEI, sock=LEI)},
    sitz={'*': (LEI, LED2), 'scout': (HB57, LED), 'rider': (HC57, LED), 'rider_1': (LEI, ROT), 'knight': (EIS2, BRZ2), 'drag': (BLG, LED2)})
G57 = globals()
# ====================================================================== eigene Einheit: schwerer Streitwagen
def zugpferd57(k, x, c, m):
    """Stämmiges Wagenpferd ohne Beine: Stehmähne, Stirnbüschel, Fransendecke, breites Brustband"""
    with k.at((x, 0, 0)):
        loft(k, c, [(0, .485, -.32, .055, .08), (0, .47, -.24, .124, .126), (0, .455, -.04, .118, .122), (0, .475, .19, .12, .138), (0, .52, .3, .05, .075)], 6); stange(k, c, (0, .5, .2), (0, .715, .365), .094, 6, .7); stange(k, c, (0, .75, .32), (0, .65, .53), .068, 5, .68, anfang=True, ende=True); [k.add([(q * .037 - .022, .765, .32), (q * .037 + .022, .765, .32), (q * .037, .775, .35), (q * .042, .84, .33)], [(1, 0, 3), (2, 1, 3), (0, 2, 3)], c) for q in (1, -1)]
        two(k, [(0, .56, .11), (0, .68, .18), (0, .84, .3), (0, .83, .36), (0, .73, .31)], [(0, 1, 2, 3, 4)], m); schlauch(k, m, [(0, .54, -.29), (0, .47, -.37), (0, .22, -.36)], [.034, .042, .012], 4); decke(k, [(-.22, .12, .588), (.13, .128, .585)], .32, T, LEI, LEI); bueschel(k, T, 1.05); stange(k, ROT, (0, .7, .43), (0, .688, .455), .061, 5); [fq(k, [(q * .068, .74, .39), (q * .062, .705, .445), (q * .105, .56, .24), (q * .105, .585, .23)], (q, 0, 0), ROT) for q in (1, -1)]
        P = [(-.135, .5, .06), (-.128, .47, .2), (-.055, .42, .325), (.055, .42, .325), (.128, .47, .2), (.135, .5, .06)]; [fq(k, [a, b, (b[0], b[1] + .055, b[2] + .004), (a[0], a[1] + .055, a[2] + .004)], ((a[0] + b[0]) / 2, 0, .2), BRZ) for a, b in zip(P, P[1:])]
def rad57(k, i, p, r=.27, n=12):
    """Schweres Holzrad: breiter Reif mit Bronzeband, sechs kräftige Speichen, Nabe mit Kappe"""
    s = 1 if p[0] > 0 else -1; g = lambda a, q, x: (x, math.sin(a / n * TAU) * q, math.cos(a / n * TAU) * q); b = .026; ri = r - .055
    with k.part(f'wheel{i}', p):
        for a in range(n): V = [g(a, r, -b), g(a + 1, r, -b), g(a + 1, r, b), g(a, r, b), g(a, ri, -b), g(a + 1, ri, -b), g(a + 1, ri, b), g(a, ri, b)]; k.add(V, [(0, 1, 2, 3)], BRZ2, jit=.05); k.add(V, [(3, 2, 6, 7), (1, 0, 4, 5), (5, 4, 7, 6)], HO if a % 2 else tint(HO, .9), jit=.03)
        for j in range(6):
            a = j * 2 + .5; w = .3
            [k.add([g(a - w * 2, .035, e * .012), g(a + w * 2, .035, e * .012), g(a + w * .36, ri + .004, e * .012), g(a - w * .36, ri + .004, e * .012)], [(0, 1, 2, 3)[::-e]], HO2, jit=.04) for e in (1, -1)]
        k.cone(BRZ, (-s * .03, 0, 0), .052, .095, 6, (0, 0, -s * PI / 2))
def u_f57(k):
    """Schwerer Streitwagen: zwei stämmige Pferde, breiter Kasten mit der Achse in der Mitte, Speerkämpfer, Lenker (rechts) und Schildträger (links)"""
    PX, Zp, Zw = .2, .44, -.6; F = ((PX, 0x7d5334, 0x2a1c14), (-PX, 0xa98a66, 0x4a3626))
    for i, (x, z) in enumerate(((.075, .19), (-.075, .19), (.075, -.19), (-.075, -.19))):      # jedes Teil: ein Bein von beiden Pferden
        with k.part(f'leg{i}', (0, .36, z + Zp)):
            for dx, c, m in F: X = dx + x; stange(k, c, (X, .03, 0), (X, -.17, 0), .06, 4, .68); stange(k, tint(c, .85), (X, -.16, 0), (X, -.32, 0), .039, 4, .92); rohr(k, m, (X, -.36, .004), .052, .055, 4, .78, ph=PI / 4)
    with k.at((0, 0, Zp)): [zugpferd57(k, *f) for f in F]
    stange(k, HO2, (0, .33, Zw + .2), (0, .6, Zp + .26), .026, 5); kiste(k, HO2, (0, .6, Zp + .235), (.52, .04, .05), ohne=()); [stange(k, BRZ, (q * .262, .62, Zp + .235), (q * .3, .62, Zp + .235), .034, 5, .1) for q in (1, -1)]
    with k.at((0, 0, Zw)):
        O = [(-.38, -.29), (-.38, .13), (-.25, .29), (.25, .29), (.38, .13), (.38, -.29)]; H_ = [.24, .3, .35, .35, .3, .24]; n = len(O); k.add([(x, .3, z) for x, z in O], [tuple(range(n))], HO, jit=.03); k.add([(x, .265, z) for x, z in O], [tuple(range(n))[::-1]], HO2, jit=.03); fq(k, [(-.38, .265, -.29), (.38, .265, -.29), (.38, .3, -.29), (-.38, .3, -.29)], (0, 0, -1), HO2)
        for j in range(n - 1):
            (x0, z0), (x1, z1) = O[j], O[j + 1]; h0, h1 = H_[j], H_[j + 1]; L = math.hypot(x1 - x0, z1 - z0); nx, nz = -(z1 - z0) / L, (x1 - x0) / L; a, b = (x0, z0), (x1, z1); W = [(x0, .265, z0), (x1, .265, z1), (x1, .3 + h1, z1), (x0, .3 + h0, z0)]; ins = [(x - nx * .03, y, z - nz * .03) for x, y, z in W]
            fq(k, W, (nx, 0, nz), T, 't'); fq(k, ins, (-nx, 0, -nz), LED)
            o_, i_ = [[(x + nx * d, y + e_, z + nz * d) for x, y, z, e_ in ((x0, .3 + h0, z0, -.018), (x1, .3 + h1, z1, -.018), (x1, .3 + h1, z1, .02), (x0, .3 + h0, z0, .02))] for d in (.012, -.04)]; fq(k, o_, (nx, 0, nz), HO2); fq(k, i_, (-nx, 0, -nz), HO2); fq(k, [o_[3], o_[2], i_[2], i_[3]], (0, 1, 0), HO2)
        [stange(k, HO2, (x, .26, z), (x, .32 + h, z), .02, 4, ende=True) for (x, z), h in zip(O, H_)]
        with k.at((0, .485, .296)): loewe(k, .16, LEI, .006)
        stange(k, ROT, (.41, .33, -.24), (.41, .66, .06), .045, 6, 1.1, anfang=True); stange(k, BRZ, (.41, .62, .024), (.41, .665, .064), .053, 6, ende=True); [stange(k, LEI, (.41 + a, .65, .05 + b), (.41 + a, .74, .13 + b), .008, 3) for a, b in ((.015, .01), (-.018, .0))]      # Köcher außen am Kasten
        stange(k, HO2, (-.46, .27, 0), (.46, .27, 0), .026, 5)
        def mann(p, w=1., brust_=True):
            with k.at(p): rohr(k, T, (0, .1, 0), .122 * w, .14, 7, .8, m='t', sq=.82); rohr(k, ROT, (0, .225, 0), .1 * w, .03, 7, sq=.8); brust_ and rohr(k, T, (0, .25, 0), .098 * w, .165, 7, .94, m='t', sq=.78); rohr(k, T, (0, .413, 0), .096 * w, .03, 7, .5, m='t', sq=.78, oben=True)
        GROB[0] = True
        with k.at((.215, .3, .1)):                                      # Lenker mit Zügeln
            mann((0, 0, 0)); kappe(k, LEI, ROT, HB57, HAAR, 1); [(stange(k, T, (q * .1, .385, 0), (q * .115, .3, .06), .04, 5, .9, m='t', anfang=True), stange(k, HB57, (q * .115, .3, .06), (q * .05, .32, .15), .031, 5, .95, ende=True)) for q in (1, -1)]
        [two(k, [(.215 + q * .05, .632, .25), (.215 + q * .05, .618, .25), (q * PX + e, .67, Zp - Zw + .37)], [(0, 1, 2)], LED2) for q, e in ((1, .1), (-1, -.1))]
        with k.at((-.215, .3, .08)):                                    # Schildträger
            mann((0, 0, 0), 1., False); schuppen(k, BRZ, BRZ2, .97, 3, False); spitzhelm(k, BRZ2, None, HC57, HAAR2, 0, .7, BRZ, reif=1); perle(k, BRZ, (0, .7, 0), .024); stange(k, T, (-.1, .385, 0), (-.13, .33, .05), .04, 5, .9, m='t', anfang=True); stange(k, HC57, (-.13, .33, .05), (-.2, .37, .06), .031, 5, .95)
        achtschild(k, (-.44, .68, .13), -PI / 2 + .12, .135, .205, T, BRZ, 'hirsch', LEI)
        with k.at((0, .33, -.13)): mann((0, 0, 0), 1.05, False); schuppen(k, BRZ, BRZ2, 1.04, 4, False); spitzhelm(k, BRZ, T, H57, HAAR, 0, .78, ROT, .4, 1.1)
        GROB[0] = False; rad57(k, 0, (.47, .27, 0)); rad57(k, 1, (-.47, .27, 0))
    def R(k): H = arm(k, 1, T, 't', H57, w=1.04); stulpe(BRZ, 1.1, .45, .72)(k, 1, E0(1), H); speer57(k, H, 1.2, 1.25)
    def L(k): arm(k, -1, T, 't', H57, w=1.04)
    arms(k, R, L, .33, Zw - .13)
def g57(k):
    """Palastgardist: Kammhelm mit hellem Kamm und Schweif in Spielerfarbe"""
    kammhelm(k, BRZ, LEI, HC57, HAAR2, .74, .46, T); lat(k, [(.11, .575), (.11, .61)], T, 8, (0, 0, -.004), PI / 8, cap=False, m='t')
SPAET = copy.copy(V57); SPAET.rumpf = {**V57.rumpf, 'knight': lambda k: wickel(k, T, T, LEI, LED2, 1.03, False)}; SPAET.kopf = {**V57.kopf, 'knight': lambda k: spitzhelm(k, EIS, None, H57, HAAR, 1, .8, BRZ), 'rider_1': lambda k: spitzhelm(k, BRZ, None, H57, HAAR, 1, .77, ROT)}; SPAET.sitz = {**V57.sitz, 'knight': (LEI, LED2)}      # der Kürassier bekommt Panzer und Schweif aus spaet.py
ALL = {n: U(sparsam(figur(V57, r), G57)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f57{'_1' if r.endswith('_1') else ''}"]} | {'u_f57': U(sparsam(u_f57, G57))} | spaete(SPAET, g57, EIS, LEI, G57)
