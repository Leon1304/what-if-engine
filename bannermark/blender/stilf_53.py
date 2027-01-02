# Neuer Bildstil: Truppen der Zwerge (Volk 53) aus stilkit.py: gedrungen und breit, geflochtene Bärte mit Goldringen, schwere Platten mit glühenden Runen, Äxte, Hämmer, Hakenbüchsen; Widder und Keiler als Reittiere
#   Blender -b --factory-startup --python bannermark/blender/stilf_53.py [-- bild.png fern u_f53 …]      danach: node bannermark/tools/pack.mjs st53 sh53
import sys, os, contextlib; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilextra_natur import wicht_, band_
S.GOLD = M_GOLD; S.GRENZE[False] = (1770, 2540); S.GRENZE[True] = (8600, 12400)
EIS, EIS2, EIS3, RUN, KU, DU = 0x8f9baa, 0x66717f, 0xc3ccd6, 0xffa63a, 0xb06a44, 0x1d1a1c; ROTH, BLOND, BRAUNH, GRAUH, SCHWH, WEISSH, KUPH = 0xb5562a, 0xd2a04a, 0x6a4228, 0xa9a59c, 0x342a26, 0xe2ded4, 0x8f3f22; TU, TU2, LE, LE2 = 0x5a4a44, 0x4a5260, 0x7a4e30, 0x4f3322; STAH = 0xa9b3c0
dreh_kit = dreh
def dreh(k, c, P, *a, **kw): dreh_kit(k, c + [c[-1]] * (len(P) - 1 - len(c)) if isinstance(c, list) else c, P, *a, **kw)      # Farbliste auf die Ringzahl auffüllen
def zwerg(f, x=1.17, y=.8):
    """Staucht die fertige Figur mit allen Gelenken: breiter und niedriger"""
    def g(k):
        f(k)
        for n, L in k.L.items(): L[0][:] = [(a * x, b * y, c * (1 + (x - 1) * .7)) for a, b, c in L[0]]
        for t in k.parts.values(): a, b, c = t['p']; t['p'] = [round(a * x, 4), round(b * y, 4), round(c * (1 + (x - 1) * .7), 4)]
    return g
@contextlib.contextmanager
def dick_(k, s=(1.14, 1.3, 1.14), y=.53):
    """Kopf größer, damit er nach dem Stauchen mächtig auf den Schultern sitzt"""
    with k.at((0, y, 0), 0, s), k.at((0, -y, 0)): yield
# ---------- Bart und Haar ----------
def zopf_(k, c, P, r=.016, ring_=M_GOLD):
    """Geflochtener Zopf mit Goldring am Ende"""
    n = len(P); rohr(k, c, [(*p, r * (1 - .25 * i / n), r * (1 - .25 * i / n)) for i, p in enumerate(P)] + [(P[-1][0], P[-1][1] - .03, P[-1][2] + .004, .003, .003)], q(8, 5), q(4, 1), fold=q(lambda t, h: 1 + .16 * math.cos(t * 34), None)); x, y, z = P[-1]; q(1, 0) and rohr(k, ring_, [(x, y + .008, z, r * .98, r * .98), (x, y - .008, z, r * .98, r * .98)], 8, 1)
def bart53(k, c, art='zwei', l=1.):
    """Mächtiger Bart bis auf die Brust: lang | eins | zwei | drei Zöpfe | gabel; dazu dicker Schnurrbart"""
    with im_kopf(k), wichtig(k):
        f = lambda t, h: 1 + .07 * math.cos(h * 9 + t * 3); b = .105 * l if art in ('lang',) else .05
        rohr(k, c, [(0, .07, .03, .074, .046), (0, .04, .044, .078, .05), (0, .0, .058, .072, .045), (0, -.045, .07, .058, .036), (0, -.045 - b, .078, .03, .024), (0, -.075 - b, .08, .005, .005)], q(20, 10), 2, 'v', (1.12, .86), fold=f)
        for s in (1, -1): rohr(k, tint(c, 1.14), [(0, .064, .088, .013, .012), (s * .03, .056, .09, .017, .014), (s * .062, .03, .078, .014, .012), (s * .08, -.005, .07, .004, .004)], q(8, 6), 2); q(1, 0) and rohr(k, c, [(s * .068, .12, .02, .012, .016), (s * .07, .07, .03, .016, .024), (s * .06, .03, .045, .014, .02)], 7, 1)
        Z = dict(eins=(0,), zwei=(-.036, .036), drei=(-.05, 0, .05), gabel=(-.045, .045)).get(art, ()); [zopf_(k, tint(c, 1.06), [(x, -.02, .09), (x * 1.1, -.075, .1), (x * 1.15, -.125 * l - (.02 if not x else 0), .102)], .0195) for x in Z]; art == 'lang' and rohr(k, M_GOLD, [(0, -.075, .077, .05, .036), (0, -.1, .078, .045, .033)], 10, 1)
def gesicht(k, h, hc, bart='zwei', zoepfe=False, l=1., kopfhaar=True):
    """Zwergenkopf mit breiter Nase; ohne Bart mit Zöpfen vor den Schultern"""
    A_ = list(S.HAAR); S.HAAR[:] = [hc] * len(A_); kopf(k, h, None, None, haare=False); S.HAAR[:] = A_; bart and bart53(k, hc, bart, l)
    with im_kopf(k): wicht_(k, lambda: kugel(k, tint(h, 1.05), (0, .077, .09), (.02, .017, .017), 7)); zoepfe and [zopf_(k, hc, [(s * .078, .07, .02), (s * .09, .0, .045), (s * .085, -.07, .07), (s * .08, -.12, .08)], .018) for s in (1, -1)]
    kopfhaar and haar(k, 'kurz', hc)
# ---------- Helme ----------
def runen_(k, r=.088, y=.118, n=5, a0=1.1):
    """Glühende Runenstriche auf dem Helmreif"""
    FEIN[0] and [platte(k, RUN, [(-.004, -.008), (.004, -.008), (.004, .008), (-.004, .008)], .006, (math.sin(a) * r, y, math.cos(a) * r * 1.03), (0, a, .5 * (-1) ** i), m='g') for i, a in enumerate([-a0 + 2 * a0 * i / (n - 1) for i in range(n)])]
def helm53(k, art='kuppel', c=EIS, z=M_GOLD):
    """kuppel (runder Helm mit Kamm) | stufen (gestuft wie ein Dach) | horn (Widderhörner) | fluegel | visier (Gesichtsmaske) | lampe (Grubenhelm) | krempe"""
    with im_kopf(k), wichtig(k):
        if art == 'stufen': dreh(k, [c, z, tint(c, 1.1), c, tint(c, 1.15), z], [(.092, .1), (.106, .106), (.106, .14), (.09, .144), (.088, .172), (.064, .176), (.06, .202), (.032, .204), (0, .216)], 8, r=(0, PI / 8, 0), s=(1, 1, 1.03))
        else: dreh(k, [c, c, tint(c, 1.08), c, tint(c, 1.1)], [(.084, .1), (.09, .106), (.086, .145), (.062, .182), (.028, .2), (0, .204)], q(16, 9), s=(1, 1, 1.03)); reifband(k, z, .104, .0865, .024)
        runen_(k, .096 if art != 'stufen' else .104, .117, q(5, 3))
        platte(k, z, [(-.009, -.045), (.009, -.045), (.011, .02), (-.011, .02)], .012, (0, .102, .099), (-.1, 0, 0))
        if art in ('kuppel', 'visier'): rohr(k, z, [(0, .125, .09, .006, .008), (0, .185, .055, .008, .012), (0, .21, 0, .009, .013), (0, .18, -.06, .008, .012), (0, .11, -.088, .005, .006)], 6, 2, up=(1, 0, 0))
        if art in ('kuppel', 'krempe', 'horn', 'fluegel'): [platte(k, c, [(-.02, .03), (.02, .03), (.022, -.03), (.004, -.06), (-.016, -.03)][::-1], .01, (s * .079, .075, .028), (0, s * 1.25, 0), c2=tint(c, 1.15)) for s in (1, -1)]
        if art == 'horn': [rohr(k, 0xcdb48a, [(s * .08, .14, -.01, .026, .026), (s * .13, .17, -.03, .026, .026), (s * .155, .12, -.02, .022, .022), (s * .145, .065, .02, .016, .016), (s * .12, .075, .05, .004, .004)], 8, 2, fold=lambda t, h: 1 + .1 * math.cos(t * 40)) for s in (1, -1)]
        if art == 'fluegel': [platte(k, z, [(s * x, y) for x, y in ((0, 0), (.04, -.01), (.085, .06), (.06, .055), (.075, .115), (.04, .095), (.04, .155), (-.005, .08))][::s], .012, (s * .084, .11, .01), (0, s * .45, 0), c2=tint(z, 1.2)) for s in (1, -1)]
        if art == 'visier': platte(k, tint(c, .9), [(-.056, .0), (.056, .0), (.062, .06), (.05, .105), (-.05, .105), (-.062, .06)], .018, (0, 0, .084), wolb=.014, c2=tint(c, 1.15)); [platte(k, RUN, [(-.016, -.006), (.016, -.006), (.014, .007), (-.014, .007)], .008, (s * .027, .083, .108), (0, s * .2, -s * .18), m='g') for s in (1, -1)]; [platte(k, z, [(-.011, .03), (.011, .03), (.008, -.1), (0, -.13), (-.008, -.1)][::-1], .012, (x, .02, .1 - abs(x) * .4), (-.08, 0, 0), c2=tint(z, 1.25)) for x in q((-.046, -.023, 0, .023, .046), (-.036, 0, .036))]
        if art == 'lampe': dreh(k, [c, tint(c, 1.15)], [(.086, .112), (.124, .104), (.122, .112), (.086, .124)], q(16, 9)); kugel(k, EIS2, (0, .15, .088), (.028, .028, .02), 7); kugel(k, RUN, (0, .15, .102), (.021, .021, .016), 7, 'g')
        if art == 'krempe': dreh(k, [tint(c, .8), tint(c, 1.15)], [(.084, .108), (.132, .092), (.13, .1), (.086, .122)], q(18, 9))
def busch53(k, c=T):
    with im_kopf(k), wichtig(k): rohr(k, c, [(0, .2, .05, .008, .012), (0, .245, .03, .013, .03), (0, .25, -.03, .014, .035), (0, .2, -.09, .013, .03), (0, .12, -.125, .006, .012)], 7, 2, mt(c), (1.15, .8), up=(1, 0, 0), fold=lambda t, h: 1 + .07 * math.cos(t * 44))
# ---------- Rüstung ----------
def platten53(k, c=EIS, z=M_GOLD, rune_=True):
    """Kantiger Brustpanzer aus dicken Platten mit Runenfeld"""
    kuerass(k, c, z, False, False); rune_ and wicht_(k, lambda: (platte(k, tint(c, .6), [(0, -.045), (.045, 0), (.03, .05), (-.03, .05), (-.045, 0)], .01, (0, .405, vorn_z(.405) + .024), (-.12, 0, 0)), [platte(k, RUN, O, .008, (0, .407, vorn_z(.405) + .034), (-.12, 0, 0), m='g') for O in ([(-.005, -.033), (.005, -.033), (.005, .035), (-.005, .035)], [(0, .026), (.022, .008), (.022, .019), (0, .037)], [(0, .006), (.022, -.012), (.022, -.001), (0, .017)])]))
def taschen53(k, c=EIS, z=M_GOLD): FEIN[0] and [platte(k, c, [(-.042, 0), (.042, 0), (.05, -.085), (-.05, -.085)][::-1], .014, (math.sin(a) * .125, .262, math.cos(a) * .11), (-.16, a, 0), c2=tint(c, 1.15)) for a in q((0, .95, -.95, 2.1, -2.1, PI), (.5, -.5, 2.2, -2.2))]; rohr(k, z, [(0, .258, 0, .121, .106), (0, .278, 0, .121, .106)], 18, 1)
def schulter53(c=EIS, z=M_GOLD):
    """Gestufte Schulterplatten"""
    def f(k, s): wicht_(k, lambda: [dreh(k, [z, cc, tint(cc, 1.1)], [(r + .006, 0), (r + .004, .012), (r * .86, .034), (0, .046)], q(9, 7), p=(s * (.006 + .018 * i), .016 - .034 * i, 0), r=(0, 0, -s * (.35 + .3 * i)), s=(1, 1, 1.12)) for i, (r, cc) in enumerate(q(((.068, c), (.066, tint(c, .88))), ((.07, c),)))])
    return f
def stiefel53(k, hose=TU, c=LE2, metall=None): beine(k, hose, c, LE, metall)
def AK(c, auf=None, h=HAUT, schiene=LE2): return dict(c=c, auf=auf or c, haut=h, schiene=schiene, dick=1.14)
def zier53(k, c=M_GOLD, s=1.):
    """Hammer und Amboss als Zeichen"""
    [platte(k, c, [(x * s, y * s) for x, y in O], .012, (0, 0, .004)) for O in ([(-.02, -.16), (.02, -.16), (.02, .05), (-.02, .05)], [(-.1, .04), (.1, .04), (.085, .14), (-.085, .14)], [(-.09, -.2), (.09, -.2), (.055, -.15), (-.055, -.15)])]
def turmschild(k, H, w=.17, h=.25):
    """Eiserner Turmschild, fast so breit wie der Träger"""
    FORMEN['tafel53'] = [(-.72, 1), (.72, 1), (1, .72), (1, -.72), (.72, -1), (-.72, -1), (-1, -.72), (-1, .72)]; schild(k, (-.06, H[1] - .02, H[2] + .07), 'tafel53', (w, h), -.12, -.04, muster('balken', EIS, T), M_GOLD, .03, EIS3, lambda k: zier53(k, M_GOLD, .62))
def rundschild(k, H, r=.15): schild(k, (-.045, H[1], H[2] + .055), 'rund', (r, r), -.3, -.06, muster('viertel', T, EIS2), M_GOLD, .035, M_GOLD)
def hammer(k, H, L=.36, s=1., c=EIS, doppel=True, an=.55):
    """Kriegshammer: eckiger Kopf mit Goldbändern und glühender Rune"""
    with k.at(H, .55, 1, an):
        rohr(k, LE2, [(0, -.11, 0, .014, .014), (0, L, 0, .016, .016)], 7, 1); kugel(k, M_GOLD, (0, -.12, 0), .019, 6)
        with wichtig(k): platte(k, c, [(-.052 * s, -.045 * s), (.052 * s, -.045 * s), (.052 * s, .045 * s), (-.052 * s, .045 * s)], .2 * s, (0, L + .02, 0), c2=tint(c, 1.2)); [platte(k, M_GOLD, [(-.057 * s, -.05 * s), (.057 * s, -.05 * s), (.057 * s, .05 * s), (-.057 * s, .05 * s)], .022, (0, L + .02, e * .06 * s)) for e in (1, -1)]; [platte(k, RUN, [(-.005, -.022), (.005, -.022), (.005, .022), (-.005, .022)], .006, (e * .054 * s, L + .02, z), (0, e * PI / 2, .4), m='g') for e in (1, -1) for z in (-.014, .014)]
def doppelaxt(k, H, L=.38, s=1.25):
    with k.at(H, .45): axt(k, (0, 0, 0), L, 'breit', STAH, LE2, .55, True, s)
def runenspeer(k, H, L=.86): stange(k, H, 'breit', L, .25, STAH, LE2, .0145, T, 1.15)
def laterne(k, H):
    x, y, z = H; strang(k, EIS2, [(x, y + .01, z), (x, y - .03, z + .01)], .006, 4); wicht_(k, lambda: (dreh(k, [EIS2, KU], [(.034, 0), (.034, .012), (.02, .014)], 7, p=(x, y - .12, z + .01)), kugel(k, RUN, (x, y - .08, z + .01), (.026, .034, .026), 7, 'g'), dreh(k, [KU, EIS2], [(.036, 0), (.022, .02), (0, .028)], 7, p=(x, y - .052, z + .01))))
def rohr53(k, H, art='buechse', L=None, baj=False, dick=0):
    """Zwergenbüchse: schwerer achtkantiger Lauf mit Kupferringen"""
    gewehr(k, H, art, 0x6a4028, M_KUPFER, EIS2, baj, L); x, y, z = H; L = L or .3; wicht_(k, lambda: [rohr(k, c, [(x, y + .022, z + a, r, r), (x, y + .022, z + a + .03, r, r)], 8, 1, up=(0, 1, 0)) for a, r, c in ((L * .35, .022 + dick, M_KUPFER), (L * .75, .022 + dick, M_KUPFER))]); dick and rohr(k, EIS, [(x, y + .022, z + .05, .016 + dick, .016 + dick), (x, y + .022, z + L, .014 + dick, .014 + dick)], 8, 1, up=(0, 1, 0))
def trichter(k, H, L=.24, r=.075):
    x, y, z = H; wicht_(k, lambda: (rohr(k, M_KUPFER, [(x, y + .022, z + L * .5, .03, .03), (x, y + .022, z + L * .85, .034, .034), (x, y + .022, z + L + .05, r, r), (x, y + .022, z + L + .065, r * 1.04, r * 1.04)], 10, 1, up=(0, 1, 0)), dreh(k, DU, [(r * .88, 0), (0, .004)], 10, p=(x, y + .022, z + L + .066), r=(PI / 2, 0, 0))))
# ---------- Fußvolk ----------
def eisenwaechter(k):
    """Rundum gepanzert, Stahlbart am Visier, Schild so breit wie er selbst"""
    kettenhemd(k, EIS2, .17); platten53(k, EIS3); taschen53(k, EIS3); stiefel53(k, EIS2, EIS2, EIS3); umhang(k, T, .3)
    with dick_(k): kopf(k, HAUT, None, None, haare=False); helm53(k, 'visier', EIS3); busch53(k)
    arme(k, 'steht', lambda k, H: hammer(k, H, .3, 1.), lambda k, H: turmschild(k, H, .18, .26), beide=schulter53(EIS3), w=1.06, **AK(EIS2, EIS3, EIS2, EIS3))
def speer(k, st=0):
    h, hc = (HAUT, BRAUNH) if not st else (HAUT_BRAUN, SCHWH); hemdrock(k, T, M_GOLD); (schuppen(k, KU, tint(KU, 1.2)) if not st else platten53(k, EIS)); st and taschen53(k); stiefel53(k, TU2, LE2, None if not st else EIS)
    with dick_(k): gesicht(k, h, hc, 'eins' if not st else 'drei'); helm53(k, 'stufen' if st else 'kuppel', EIS)
    arme(k, 'steht', lambda k, H: runenspeer(k, H, .84 + .04 * st), lambda k, H: rundschild(k, H, .135) if not st else turmschild(k, H, .14, .21), beide=schulter53(EIS if st else KU), **AK(T, M_GOLD, h))
def axtmann(k, st=0):
    h, hc = (HAUT2, ROTH) if not st else (HAUT, WEISSH); (hemdrock(k, TU, T), kettenhemd(k, KETTE, .2, T)) if not st else (hemdrock(k, T, M_GOLD), platten53(k, EIS2), taschen53(k, EIS2), q(1, 0) and fellumhang(k, FELL_GRAU, .26, False)); not st and band_(k, 1, T); stiefel53(k, TU, LE2, None if not st else EIS2)
    with dick_(k): gesicht(k, h, hc, 'zwei' if not st else 'lang'); helm53(k, 'krempe' if not st else 'horn', EIS if not st else EIS2)
    arme(k, 'steht', lambda k, H: doppelaxt(k, H, .32 + .04 * st, .98 + .2 * st), (lambda k, H: rundschild(k, H, .118)) if not st else None, beide=schulter53(EIS if not st else EIS2), w=1.04, **AK(KETTE if not st else T, LE2, h))
def bogner(k, st=0):
    h, hc = (HAUT, KUPH) if not st else (HAUT_ROTBRAUN, BLOND); hemdrock(k, 0x6b7a5a if not st else T, LE); lederpanzer(k, LE, LE2); koecher(k); band_(k, 1, T); st and schulterkragen(k, EIS2, .15, .42); stiefel53(k)
    with dick_(k): gesicht(k, h, hc, None, True); helm53(k, 'krempe' if not st else 'fluegel', KU if not st else EIS) if st else (reifm(k, T))
    arme(k, 'bogen', lambda k, H: pfeil(k, H, T), lambda k, H: rueckbogen(k, H, .27, EIS2 if st else LE2, M_GOLD), beide=schulter53(EIS) if st else None, **AK(0xe2d6bc if not st else T, LE, h))
def reifm(k, c, z=M_GOLD):
    with im_kopf(k): reifband(k, c, .116, .087, .02, .02); wicht_(k, lambda: kugel(k, z, (0, .126, .093), (.013, .013, .008), 6))
def armbruster(k):
    hemdrock(k, T, LE); steppwams(k, TU2, T, .2); riemen(k, -1, LE2); tasche(k, -1); stiefel53(k, TU, LE2)
    with dick_(k): gesicht(k, HAUT2, GRAUH, 'gabel'); helm53(k, 'krempe', EIS)
    arme(k, 'armbrust', armbrust, None, beide=schulter53(EIS), **AK(TU2, T, HAUT2))
def bergmusketier(k):
    uniformrock(k, T, M_GOLD, M_GOLD, None, None, l=.1); kuerass(k, EIS, M_GOLD, False); patronengurt(k, 1, LE2, M_KUPFER); stiefel53(k, TU2, LE2)
    with dick_(k): gesicht(k, HAUT, BLOND, 'zwei'); helm53(k, 'stufen', EIS2); busch53(k)
    arme(k, 'gewehr', lambda k, H: rohr53(k, H, 'muskete', None, True), None, beide=schulter53(EIS2), **AK(T, M_GOLD))
def grubenspaeher(k):
    hemdrock(k, TU2, LE); lederpanzer(k, LE2, LE); umhang(k, T, .3); tasche(k, 1); stiefel53(k, TU, LE2)
    with dick_(k, (1.1, 1.24, 1.1)): gesicht(k, HAUT_BRAUN, SCHWH, 'eins', kopfhaar=False); kapuze(k, T, True, .05, 1.1)
    wicht_(k, lambda: laterne(k, (-.14, .33, .09))); arme(k, 'gewehr', lambda k, H: rohr53(k, H, 'karabiner'), None, **AK(TU2, LE, HAUT_BRAUN))
def sprengmeister(k, fass_=False):
    hemdrock(k, LEIN if not fass_ else TU, T); schuerze(k, LE, .09, .1, .225, .125); band_(k, 1, T); stiefel53(k, TU, LE2); hc = KUPH if not fass_ else BRAUNH; h = HAUT if not fass_ else HAUT_ROTBRAUN
    with dick_(k): gesicht(k, h, hc, 'gabel' if not fass_ else 'lang', l=.8); reifm(k, LE2) if not fass_ else helm53(k, 'lampe', KU); not fass_ and brille(k)
    if not fass_: [wicht_(k, lambda: kugel(k, EIS2, (x, .3, vorn_z(.3) + .045), .026, 7)) for x in (-.075, .075)]; arme(k, 'wurf', lambda k, H: granate(k, H, .046), lambda k, H: granate(k, H, .038), **AK(LEIN, LE, h))
    else: arme(k, 'fass', None, None, beide=schulter53(KU), **AK(TU, LE, h)); pulverfass(k, c=0xa06a40, reif_=EIS2)
def brille(k):
    with im_kopf(k): wicht_(k, lambda: [(dreh(k, [KU, M_KUPFER], [(.024, 0), (.024, .014), (.017, .016)], 8, p=(s * .03, .137, .082), r=(PI / 2 - .5, 0, 0)), dreh(k, 0x8fd0d8, [(.017, .012), (0, .014)], 8, p=(s * .03, .137, .082), r=(PI / 2 - .5, 0, 0))) for s in (1, -1)])
def hakenbuechser(k):
    hemdrock(k, T, LE); platten53(k, KU, M_GOLD, False); schoss(k, LE2, .2, .15, .28); patronengurt(k, -1, LE2, EIS3); stiefel53(k, TU2, LE2, KU)
    with dick_(k): gesicht(k, HAUT_BRAUN, GRAUH, 'drei'); helm53(k, 'kuppel', KU)
    arme(k, 'gewehr', lambda k, H: rohr53(k, H, 'muskete', .44, False, .012), None, beide=schulter53(KU), w=1.04, **AK(T, LE2, HAUT_BRAUN))
def koenigswache(k):
    uniformrock(k, T, M_GOLD, M_GOLD, None, None, l=.13); platten53(k, 0x4f5866, M_GOLD); taschen53(k, 0x4f5866); q(1, 0) and umhang(k, 0x3f3540, .32); stiefel53(k, TU2, 0x3a3540, 0x4f5866)
    with dick_(k): gesicht(k, HAUT, WEISSH, 'drei'); helm53(k, 'fluegel', 0x4f5866); krone(k, M_GOLD, 7, RUN, .03) if FEIN[0] else None; busch53(k)
    arme(k, 'gewehr', lambda k, H: rohr53(k, H, 'muskete', None, True), None, beide=schulter53(0x4f5866), **AK(T, M_GOLD))
def kettenschuetze(k):
    hemdrock(k, TU, T); lederpanzer(k, KU, LE2); [patronengurt(k, s, LE2, M_GOLD, q(7, 4)) for s in (1, -1)]; stiefel53(k, TU2, LE2)
    with dick_(k): gesicht(k, HAUT2, ROTH, 'gabel'); reifm(k, T); brille(k)
    def waffe(k, H): rohr53(k, H, 'repetier'); x, y, z = H; wicht_(k, lambda: (dreh(k, [EIS2, M_KUPFER], [(.045, 0), (.045, .05), (0, .052)], 9, p=(x, y - .045, z + .1), r=(0, 0, PI / 2)), strang(k, M_GOLD, [(x + .02, y - .03, z + .1), (x + .07, y - .1, z + .07), (x + .05, y - .18, z + .03)], .014, 5)))
    arme(k, 'gewehr', waffe, None, beide=schulter53(KU), **AK(TU, T, HAUT2))
def arbeiter(k, frau=0):
    h, hc = (HAUT, ROTH) if not frau else (HAUT_ROTBRAUN, BLOND); hemdrock(k, T, LEIN if not frau else M_GOLD); not frau and band_(k, 1, T); wicht_(k, lambda: platte(k, T, [(-.03, -.03), (.03, -.03), (.03, .02), (-.03, .02)], .008, (0, .25, .142), (-.14, 0, 0), m=mt(T))); schuerze(k, LE, .085, .1, .225, .123); tasche(k, 1); stiefel53(k, TU, LE2)
    with dick_(k): gesicht(k, h, hc, 'zwei' if not frau else None, bool(frau)); helm53(k, 'lampe', KU) if not frau else kopfbund(k, T)
    arme(k, 'haengt', None, None, **AK(LEIN if not frau else T, LE, h))
def kopfbund(k, c):
    with im_kopf(k): haube(k, c, [(.084, .1), (.089, .116), (.082, .15), (.055, .184), (0, .194)], .03); wicht_(k, lambda: [kugel(k, c, (s * .028, .2, .03), (.026, .016, .016), 6, mt(c)) for s in (1, -1)])
def banner_(k):
    hemdrock(k, T, M_GOLD); platten53(k, EIS, M_GOLD); taschen53(k); q(1, 0) and umhang(k, T, .3); stiefel53(k, TU2, LE2, EIS)
    with dick_(k): gesicht(k, HAUT2, GRAUH, 'lang'); helm53(k, 'fluegel', EIS)
    def spitze(k): wicht_(k, lambda: (platte(k, EIS, [(-.055, .0), (.055, .0), (.055, .07), (-.055, .07)], .05, (0, .02, 0), c2=EIS3), platte(k, M_GOLD, [(-.062, .02), (.062, .02), (.062, .05), (-.062, .05)], .06, (0, .02, 0))))
    arme(k, 'steht', lambda k, H: banner(k, H, 'quer', .42, .46, zeichen=zier53, saum=M_GOLD, holz=LE2, spitze=spitze, L=1.12), lambda k, H: horn(k, H, 0xcdb48a), beide=schulter53(), **AK(T, M_GOLD, HAUT2))
def heilerin(k):
    robe(k, 0xd9d4c8, M_GOLD, .03, T, guertel_=LE); schulterkragen(k, T, .15, .42); heilertasche(k); stiefel53(k, TU, LE2)
    with dick_(k): gesicht(k, HAUT, GRAUH, None, True); kopfbund(k, T)
    def stab(k, H): b = schaft(k, H, .62, .26, LE2, .014); wicht_(k, lambda: (rohr(k, KU, [(b[0], b[1] - .04, b[2], .02, .02), (b[0], b[1], b[2], .028, .028)], 7, 1), dreh(k, [0x8fe6e0, 0xd0fbf6], [(.022, 0), (.034, .04), (0, .12)], 5, 'g', p=tuple(b))))
    arme(k, 'locker', stab, lambda k, H: korb(k, H, LE, ((0x8fbf5a, 0), (0xe7dcc0, 1), (0xd95f4a, 2), (0x9fe8e6, 3))), **AK(0xd9d4c8, T))
def tunnelgraeber(k):
    """Spitzhacke, Helmlampe, Schaufel auf dem Rücken"""
    nackt(k, HAUT2, TU, True); schoss(k, LE, .19, .145, .28); [riemen(k, s, LE2) for s in (1, -1)]; band_(k, 1, T); spaten(k); stiefel53(k, TU, LE2)
    with dick_(k): gesicht(k, HAUT2, SCHWH, 'zwei'); helm53(k, 'lampe', M_KUPFER)
    def hacke(k, H):
        with k.at(H, .7, 1, .55): rohr(k, LE2, [(0, -.11, 0, .015, .015), (0, .38, 0, .016, .016)], 7, 1); wicht_(k, lambda: (rohr(k, EIS, [(0, .28, -.2, .003, .003), (0, .345, -.11, .016, .018), (0, .37, 0, .024, .028), (0, .345, .11, .016, .018), (0, .28, .2, .003, .003)], 6, 2, up=(0, 1, 0)), rohr(k, T, [(0, .25, 0, .021, .021), (0, .29, 0, .021, .021)], 7, 1, mt(T))))
    arme(k, 'steht', hacke, None, beide=schulter53(KU), **AK(HAUT2, LE2, HAUT2))
def donnerbuechser(k):
    """Kurzes Rohr mit weitem Trichter"""
    hemdrock(k, T, KU); schuppen(k, EIS2, EIS); schaerpe(k, LE2); pulverhorn(k); stiefel53(k, TU, LE2)
    with dick_(k): gesicht(k, HAUT, ROTH, 'lang'); helm53(k, 'horn', KU)
    arme(k, 'gewehr', lambda k, H: (rohr53(k, H, 'donner', .22), trichter(k, H, .24, .08)), None, beide=schulter53(KU), w=1.04, **AK(T, KU))
# ---------- Reittiere ----------
def laeufe(k, c, huf, dick=1.):
    """Vier kurze stämmige Beine; alle mit gleich vielen Punkten"""
    for i, (s, v) in enumerate(((1, 1), (-1, 1), (1, -1), (-1, -1))):
        with k.part(f'leg{i}', (s * .085, .34, v * .19)):
            k.gleich = 1; P = [(0, .05, 0, .06 * dick, .075 * dick), (0, -.04, 0, .054 * dick, .064 * dick), (0, -.12, .004, .036 * dick, .04 * dick), (0, -.17, .002, .029 * dick, .031 * dick), (0, -.24, 0, .027 * dick, .029 * dick), (0, -.29, 0, .03 * dick, .032 * dick)]; rohr(k, c, halb(P), 12, 2, 'v', (1.02, .78)); rohr(k, huf, halb([(0, -.27, 0, .032 * dick, .034 * dick), (0, -.3, .003, .035 * dick, .038 * dick), (0, -.339, .01, .039 * dick, .046 * dick)]), 12, 1); k.gleich = 0
def widder(k, c=0xe9e2d2, kopf_=0x57493f, hc=0xa8804e, s=1.):
    """Bergwidder: zottige Wolle, dunkle Ramsnase, große Schneckenhörner"""
    w = lambda t, h: 1 + .07 * math.cos(h * 7 + math.sin(t * 9) * 3); rohr(k, c, [(0, .44, -.33, .04, .05), (0, .44, -.28, .105, .105), (0, .43, -.16, .125, .125), (0, .425, 0, .12, .125), (0, .44, .14, .122, .13), (0, .46, .24, .09, .1), (0, .47, .28, .03, .04)], 20, 2, up=(0, 1, 0), fold=w); rohr(k, c, [(0, .44, .17, .1, .12), (0, .53, .25, .09, .1), (0, .62, .3, .075, .08), (0, .7, .31, .04, .05)], 16, 2, fold=w); rohr(k, c, [(0, .48, -.3, .04, .035), (0, .46, -.37, .03, .03), (0, .41, -.39, .006, .006)], 7, 1, fold=w)
    with wichtig(k):
        rohr(k, kopf_, [(0, .7, .28, .04, .04), (0, .695, .34, .056, .06), (0, .65, .42, .046, .05), (0, .595, .48, .036, .036), (0, .575, .5, .016, .016)], q(12, 9), 2, up=(0, 1, 0)); kugel(k, c, (0, .745, .31), (.05, .03, .045), 7)
        for e in (1, -1): kugel(k, 0xe8b84a, (e * .05, .69, .375), (.009, .012, .012), 6); kugel(k, DU, (e * .055, .69, .38), (.006, .007, .008), 5); rohr(k, hc, [(e * (.04 + .12 * (i / 7) ** .7) * s, .67 + math.sin(1.1 + i * .78) * .105 * s * (1 - .05 * i), .29 + math.cos(1.1 + i * .78) * .1 * s * (1 - .05 * i), *[.031 * s * (1 - (i / 7.3) ** 1.7) + .002] * 2) for i in range(8)], q(8, 6), 2, fold=lambda t, h: 1 + .1 * math.cos(t * 60)); rohr(k, kopf_, [(e * .05, .7, .33, .012, .012), (e * .08, .69, .33, .013, .01), (e * .1, .675, .335, .003, .003)], 5, 1)
    laeufe(k, kopf_ if c != 0xe9e4da else c, 0x2a221d, .95)
def keiler(k, c=0x6a5040, borste=0x2c221c, hauer=1., panzer=None):
    """Reitkeiler: hoher Buckel, Borstenkamm, Keilkopf mit Hauern"""
    rohr(k, c, [(0, .43, -.34, .04, .05), (0, .43, -.28, .105, .115), (0, .41, -.14, .12, .145), (0, .41, .02, .12, .15), (0, .43, .17, .132, .155), (0, .44, .27, .11, .13), (0, .44, .32, .05, .06)], 20, 3, up=(0, 1, 0)); rohr(k, tint(c, .92), [(0, .47, .2, .1, .11), (0, .455, .32, .095, .105), (0, .41, .42, .07, .078), (0, .365, .51, .046, .05), (0, .35, .55, .044, .046)], 16, 2, up=(0, 1, 0)); rohr(k, c, [(0, .46, -.32, .014, .014), (0, .48, -.39, .01, .01), (0, .43, -.41, .003, .003)], 5, 1)
    with wichtig(k):
        dreh(k, [0xb0806e, 0xa07262], [(.046, 0), (.046, .014), (0, .016)], q(10, 8), p=(0, .35, .545), r=(PI / 2, 0, 0)); [kugel(k, DU, (e * .016, .352, .562), (.007, .009, .004), 5) for e in (1, -1)]
        for e in (1, -1): rohr(k, ELFEN, [(e * .035, .33, .49, .017, .017), (e * .078 * hauer, .335, .53, .016, .016), (e * .09 * hauer, .39, .55, .011, .011), (e * .078 * hauer, .44 + .02 * hauer, .54, .002, .002)], 6, 2); kugel(k, 0xf0c050, (e * .066, .47, .39), (.009, .01, .011), 6); kugel(k, DU, (e * .071, .47, .397), (.006, .006, .007), 5); platte(k, tint(c, .85), [(-.03, 0), (.03, 0), (.012, .085)], .014, (e * .07, .53, .3), (0, e * .5, -e * .35), c2=c)
        rohr(k, borste, [(0, .53, .36, .01, .02), (0, .6, .28, .016, .04), (0, .605, .18, .016, .035), (0, .56, .11, .008, .012)], 6, 2, up=(0, 1, 0), fold=lambda t, h: 1 + .28 * math.cos(t * 50))
        if panzer: platte(k, panzer, [(-.045, -.1), (.045, -.1), (.06, .05), (0, .09), (-.06, .05)], .02, (0, .535, .405), (-.95, 0, 0), wolb=0., c2=tint(panzer, 1.2)); rohr(k, panzer, [(0, .54, .42, .014, .014), (0, .6, .46, .002, .002)], 6, 1)
    laeufe(k, tint(c, .8), 0x211a17, 1.02)
def reiter53(k, tier_, decke_, koerper_, kopf_, haltung, re, li=None, hose=TU, **kw):
    """Tier, Decke und Beine etwas breiter, der Zwerg darauf"""
    with k.at((0, 0, 0), 0, (1.12, 1, 1)): tier_(); decke_(); sattel(k, LE2); reitbeine(k, hose, LE2)
    with sitz(k):
        koerper_(k)
        with dick_(k): kopf_(k)
    arme_reiter(k, haltung, re, li, **kw)
def widderreiter(k, st=0):
    h, hc = (HAUT, BLOND) if not st else (HAUT_BRAUN, SCHWH); reiter53(k, lambda: widder(k, 0xe9e2d2 if not st else 0x8f8880, 0x57493f if not st else 0x3a3330, s=1. + .12 * st), lambda: (decke(k, T, M_GOLD, .2, 0 if not st else 5), brustgurt(k, LE2, M_GOLD, None)), lambda k: (hemdrock(k, T, M_GOLD), schuppen(k, KU, tint(KU, 1.2)) if not st else platten53(k, EIS), q(1, 0) and umhang(k, T, .26)), lambda k: (gesicht(k, h, hc, 'zwei' if not st else 'drei'), helm53(k, 'kuppel' if not st else 'horn', EIS)), 'reiter', (lambda k, H: runenspeer(k, H, .9)) if not st else (lambda k, H: (runenspeer(k, H, 1.3), None)), lambda k, H: rundschild(k, H, .12 + .012 * st), beide=schulter53(KU if not st else EIS), **AK(T, LE2, h))
def keilerreiter(k): reiter53(k, lambda: keiler(k, 0x6a5040, hauer=1.2, panzer=EIS), lambda: (decke(k, T, M_GOLD, .24, 0, .12, -.24), brustgurt(k, LE2, M_GOLD, None)), lambda k: (kettenhemd(k, EIS2, .2), platten53(k, EIS3), q(1, 0) and umhang(k, T, .28)), lambda k: (gesicht(k, HAUT2, ROTH, 'drei'), helm53(k, 'fluegel', EIS3), busch53(k)), 'reiter', lambda k, H: doppelaxt(k, H, .42, 1.1), lambda k, H: turmschild(k, H, .115, .15), hose=EIS2, beide=schulter53(EIS3), **AK(EIS2, EIS3, HAUT2, EIS3))
def keilerbuechser(k): reiter53(k, lambda: keiler(k, 0x8a6a4c, 0x4a3426), lambda: (decke(k, T, KU, .18), brustgurt(k, LE2), q(1, 0) and holster(k)), lambda k: (hemdrock(k, TU, T), lederpanzer(k, LE, LE2), patronengurt(k, 1, LE2, M_GOLD), band_(k, -1, T)), lambda k: (gesicht(k, HAUT, BRAUNH, 'gabel'), helm53(k, 'krempe', KU)), 'gewehr', lambda k, H: rohr53(k, H, 'karabiner'), None, beide=schulter53(KU), **AK(TU, T))
def panzerkeiler(k): reiter53(k, lambda: keiler(k, 0x5a5048, 0x2a2624, 1.3, M_GOLD), lambda: ((panzerdecke(k, EIS2, EIS) if FEIN[0] else decke(k, EIS2, EIS, .25, 0, .12, -.25)), decke(k, T, M_GOLD, .16, 0, .09, -.2)), lambda k: (kettenhemd(k, EIS2, .2), platten53(k, EIS2), q(1, 0) and umhang(k, T, .28)), lambda k: (kopf(k, HAUT, None, None, haare=False), helm53(k, 'visier', EIS2), busch53(k)), 'reiter', lambda k, H: hammer(k, H, .4, 1.15), None, hose=EIS2, beide=schulter53(EIS2), **AK(EIS2, M_GOLD, EIS2, EIS2))
def spaeher(k): reiter53(k, lambda: widder(k, 0xb89a72, 0x6a5038, s=.72), lambda: (decke(k, 0x7a8a5a, LE, .15), satteltaschen(k, LE, T)), lambda k: (hemdrock(k, LE, LE2), umhang(k, T, .32)), lambda k: (gesicht(k, HAUT_ROTBRAUN, KUPH, None, True), reifm(k, T), brille(k)), 'zuegel', lambda k, H: laterne(k, H), None, **AK(LE, T, HAUT_ROTBRAUN))
Z = {n: zwerg(f) for n, f in dict(u_f53=eisenwaechter, u_spear_f53=speer, u_spear_f53_1=lambda k: speer(k, 1), u_sword_f53=axtmann, u_sword_f53_1=lambda k: axtmann(k, 1), u_archer_f53=bogner, u_archer_f53_1=lambda k: bogner(k, 1), u_xbow_v53=armbruster, u_musk_v53=bergmusketier, u_skirm_v53=grubenspaeher, u_gren_v53=sprengmeister, u_gunner_f53=hakenbuechser, u_guard_v53=koenigswache, u_rep_f53=kettenschuetze, u_keg_f53=lambda k: sprengmeister(k, True), u_worker_f53=arbeiter, u_worker_f53_1=lambda k: arbeiter(k, 1), u_banner_f53=banner_, u_healer_f53=heilerin, u_sp53a_v53=tunnelgraeber, u_sp53b_v53=donnerbuechser).items()}
R_ = {n: zwerg(f, 1.1, .88) for n, f in dict(u_rider_f53=widderreiter, u_rider_f53_1=lambda k: widderreiter(k, 1), u_knight_f53=keilerreiter, u_drag_f53=keilerbuechser, u_cuir_v53=panzerkeiler, u_scout_f53=spaeher).items()}
FIG = volk((), **Z, **R_)
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(53, FIG)
