# Neuer Bildstil: Truppen von Jadehöh (Volk 6). Gestufte Brustplatten aus Jade, Kopfputz wie eine kleine Stufenpyramide, große Jadescheiben im Rücken, schwarze Obsidianklingen, kantige Stufenmuster, Gesichtsmasken aus Jade
#   Blender -b --factory-startup --python bannermark/blender/stilf_6.py      danach: node bannermark/tools/pack.mjs st6      Ansehen: … -- bild.png [fern] [musk …]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *; from mathutils import Matrix
S.GOLD = M_GOLD
JA, JA2, JA3, OBS, OBS2, CREM, BAUMW, ROTB, FLECK = 0x3fae92, 0x2a8a74, 0x86d8be, 0x34343e, 0x50505e, 0xf2ecdc, 0xe6dcc4, 0xb5522c, 0xe0a548
H1, H2, H3 = 0xb0744a, 0x8c583a, 0xc98f62
def bunt(k, cs, P, *a, **kw):
    """rohr mit eigener Farbe je Abschnitt (gleiche Nachbarn in einem Stück)"""
    i = 0; L = len(P) - 1; C = [cs[min(j, len(cs) - 1)] for j in range(L)]
    while i < L:
        j = i + 1
        while j < L and C[j] == C[i]: j += 1
        rohr(k, C[i], P[i:j + 1], *a, **kw); i = j
def quader(k, c, p, g, r=(0, 0, 0)): w, h, d = g; platte(k, c, [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)], d, p, r, m=mt(c))
def jadering(k, p, r=.05, ry=0, rx=0., c=JA):
    """Aufrechte Jadescheibe mit Loch"""
    with k.at(p, ry, 1, rx): n = q(18, 8); rohr(k, c, [(math.sin(i / n * TAU) * r * .7, math.cos(i / n * TAU) * r * .7, 0, r * .12, r * .3) for i in range(n + 1)], q(8, 4), 1, up=(0, 0, 1), ends=(False, False))
def stufenkrone(k, farben=(T, JA, T), b=.1, h=.05, juwel=True, t=.07):
    """Kopfputz: flache Blöcke, die wie eine Stufenpyramide kleiner werden, Reif mit Jadescheibe"""
    with im_kopf(k), wichtig(k):
        haube(k, OBS, [(.083, .108), (.086, .135), (.07, .168), (0, .176)], .03); rohr(k, M_GOLD, [(math.sin(a) * .089, .12, math.cos(a) * .092, .007, .014) for a in [i / q(18, 9) * TAU for i in range(q(18, 9) + 1)]], q(6, 4), 1, up=(0, 1, 0), ends=(False, False))
        y = .15
        for i, c in enumerate(farben): w = b * 2 * (1 - i / (len(farben) + .35)); quader(k, c, (0, y + h / 2, .0), (w, h * .96, t * 2 * (1 - .22 * i))); y += h
        juwel and jadering(k, (0, .135, .1), .027, 0, -.1)
def rueckenscheibe(k, r=.12, y=.44, c=JA):
    """Große Jadescheibe auf dem Rücken, ragt über die Schultern"""
    with wichtig(k): jadering(k, (0, y + .05, -.15), r, 0, .05, c); quader(k, M_GOLD, (0, y - .06, -.13), (.03, .12, .02))
def stufenplatte(k, farben=(JA, T, JA2), y=.49, kl=1.):
    """Brustplatte aus gestuften Streifen, nach unten schmaler"""
    for i, c in enumerate(farben): yy = y - i * .047 * kl; quader(k, c, (0, yy, vorn_z(yy, 1.14) + .008 - .002 * i), ((.19 - .045 * i) * kl, .044 * kl, .016), (-.14, 0, 0))
def stufenrock(k, c=T, c2=CREM, l=.15, w=.14, y0=.3):
    """Rock mit kantigem Stufensaum"""
    schoss(k, c, l, w, y0, q(12, 8), .03, None); n = q(10, 6)
    for i in range(n): a = (i + .5) / n * TAU; quader(k, c2 if i % 2 == 0 else JA2, (math.sin(a) * (w + .004), l + .028 + .018 * (i % 2), math.cos(a) * (w * .88 + .004)), (.06, .036, .01), (0, a, 0))
    guertel(k, OBS); quader(k, JA, (0, .285, vorn_z(.285) + .024), (.05, .05, .016))
def wattepanzer(k, c=CREM, c2=T): steppwams(k, c, c2)
def unterleib(k, haut, c=T, c2=CREM, band=JA): stufenrock(k, c, c2); sandalen(k, haut, band)
def maske_jade(k):
    """Kantige Jademaske über dem Gesicht"""
    with im_kopf(k), wichtig(k): platte(k, JA, [(-.05, .03), (-.03, .005), (.03, .005), (.05, .03), (.062, .1), (.05, .14), (-.05, .14), (-.062, .1)], .03, (0, 0, .07), (-.06, 0, 0), wolb=.016); [quader(k, OBS, (s * .027, .1, .1), (.026, .012, .01)) for s in (1, -1)]; quader(k, JA3, (0, .075, .104), (.016, .05, .02)); quader(k, OBS, (0, .038, .094), (.036, .012, .01)); [quader(k, M_GOLD, (s * .07, .07, .035), (.018, .05, .03)) for s in (1, -1)]
def jaguarhaube(k, c=FLECK, c2=OBS):
    """Jaguarkopf als Haube, Gesicht schaut aus dem Rachen"""
    with im_kopf(k), wichtig(k):
        rohr(k, c, [(0, .03, -.07, .085, .05), (0, .12, -.045, .105, .085), (0, .175, .0, .1, .065), (0, .18, .075, .068, .045), (0, .172, .122, .045, .03)], q(14, 9), q(2, 1), up=(0, 1, 0)); kugel(k, OBS, (0, .188, .148), (.02, .014, .012), 8); [kugel(k, JA3, (s * .045, .21, .085), (.016, .014, .012), 8) for s in (1, -1)]; [kugel(k, c, (s * .075, .235, -.02), (.032, .034, .016), q(10, 6)) for s in (1, -1)]; [platte(k, ELFEN, [(-.007, 0), (.007, 0), (0, -.034)], .006, (s * .032, .15, .13)) for s in (1, -1)]; [kugel(k, c2, p, (.014, .01, .014), 6) for p in ((.05, .235, .0), (-.03, .243, .02), (.0, .24, -.04), (-.07, .2, -.03), (.085, .17, -.01), (-.09, .16, .02))]
def jademuster(k): [quader(k, c, p, g) for c, p, g in ((JA, (0, 0, .004), (.13, .035, .01)), (JA, (0, .035, .004), (.085, .035, .01)), (JA3, (0, .07, .004), (.04, .035, .01)), (JA, (0, -.035, .004), (.085, .035, .01)), (JA3, (0, -.07, .004), (.04, .035, .01)))]
def stufenschild(k, H, s=1., c=T, c2=CREM):
    """Kantiger Schild mit gestuftem Umriss"""
    w, h = .12 * s, .17 * s; O = [(-.45 * w, -h), (.45 * w, -h), (.45 * w, -.72 * h), (.78 * w, -.72 * h), (.78 * w, -.38 * h), (w, -.38 * h), (w, .7 * h), (.6 * w, .7 * h), (.6 * w, h), (-.6 * w, h), (-.6 * w, .7 * h), (-w, .7 * h), (-w, -.38 * h), (-.78 * w, -.38 * h), (-.78 * w, -.72 * h), (-.45 * w, -.72 * h)]
    with k.at((-.045, H[1], H[2] + .05), -.4, 1, -.08), wichtig(k): platte(k, OBS, [(x * 1.12, y * 1.1) for x, y in O], .018, wolb=.0); platte(k, c, O, .02, (0, 0, .008), m=mt(c), wolb=.01); k.st.append(k.st[-1] @ Matrix.Translation((0, 0, .03)) @ Matrix.Scale(s * .95, 4)); jademuster(k); k.st.pop()
def obsidianspeer(k, H, L=1.0, art='breit'): stange(k, H, art, L, c=OBS2, band=T, quaste=JA)
def sklinge(k, H, L=.44): keule(k, H, L, 'macuahuitl')
GW = dict(c=CREM, auf=T)
def hm(k, haut, art='kurz', c=0x1c1917): kopf(k, haut, c, None, haare=False); haar(k, art, c)
# ---------- Fußvolk ----------
def speer0(k): hemd(k, CREM); unterleib(k, H1); stufenplatte(k, (T, JA)); hm(k, H1); stufenkrone(k, (T, JA), .085, .04); arme(k, 'steht', obsidianspeer, lambda k, H: stufenschild(k, H, .9), haut=H1, **GW)
def speer1(k): wattepanzer(k, CREM, T); unterleib(k, H1); stufenplatte(k); umhang(k, T, .32, kragen=False, off=.02); rueckenscheibe(k, .1); hm(k, H1); stufenkrone(k, (T, JA, T, JA), .1, .042); arme(k, 'steht', lambda k, H: obsidianspeer(k, H, 1.08, 'lang'), lambda k, H: stufenschild(k, H, 1.08), haut=H1, schiene=JA2, **GW)
def klinge0(k): nackt(k, H2); stufenplatte(k, (JA, T)); unterleib(k, H2, T, CREM); hm(k, H2); stufenkrone(k, (JA, T), .08, .045); arme(k, 'steht', sklinge, lambda k, H: stufenschild(k, H, .9, CREM), c=H2, haut=H2, schiene=JA2)
def klinge1(k): wattepanzer(k, T, CREM); unterleib(k, H2, CREM, T); stufenplatte(k, (JA, M_GOLD, JA2), .49, 1.08); umhang(k, CREM, .3, kragen=False, off=.02); hm(k, H2); maske_jade(k); stufenkrone(k, (JA, T, M_GOLD), .095, .05, False); arme(k, 'steht', lambda k, H: sklinge(k, H, .5), lambda k, H: stufenschild(k, H, 1.1), c=T, auf=JA, haut=H2, schiene=JA2)
def bogen0(k): hemd(k, T); stufenrock(k, CREM, T); sandalen(k, H3, JA); koecher(k); hm(k, H3); stufenkrone(k, (CREM, T), .08, .035); arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .31, ROTB, ELFEN), c=T, auf=CREM, haut=H3)
def bogen1(k): hemd(k, T); stufenplatte(k); stufenrock(k, CREM, T); sandalen(k, H3, JA); koecher(k); rueckenscheibe(k, .085); hm(k, H3); stufenkrone(k, (JA, T, CREM), .1, .042); arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .35, JA2, ELFEN), c=T, auf=CREM, haut=H3, schiene=JA2)
def speerschleuderer(k):
    hemd(k, CREM); stufenrock(k, T, JA3); sandalen(k, H1, JA); riemen(k, 1, T, .04); stufenplatte(k, (JA, T), .48, .9); hm(k, H1); stufenkrone(k, (T, CREM, JA), .09, .04)
    def brett(k, H): quader(k, ROTB, (H[0], H[1] + .02, H[2] + .04), (.035, .024, .2)); quader(k, JA, (H[0], H[1] + .045, H[2] - .05), (.022, .035, .03)); stange_quer(k, (H[0], H[1] + .055, H[2] + .05))
    def stange_quer(k, p): rohr(k, HOLZ, [(p[0], p[1], p[2] - .13, .009, .009), (p[0], p[1], p[2] + .14, .009, .009)], 6, 1); rohr(k, OBS2, [(p[0], p[1], p[2] + .13, .02, .008), (p[0], p[1], p[2] + .17, .018, .006), (p[0], p[1], p[2] + .22, .002, .002)], 5, 1); rohr(k, T, [(p[0], p[1], p[2] - .13, .004, .03), (p[0], p[1], p[2] - .06, .004, .03)], 4, 1, 't')
    arme(k, 'armbrust', brett, None, haut=H1, schiene=JA2, **GW)
def arbeiter(k): nackt(k, H1); stufenrock(k, T, CREM); barfuss(k, H1); riemen(k, 1, CREM, .04); hm(k, H1); wickel(k, T); arme(k, 'haengt', None, None, c=H1, haut=H1)
def wickel(k, c=T, c2=CREM):
    """Kopfbinde mit flachem Knoten"""
    with im_kopf(k): n = q(18, 9); [rohr(k, cc, [(math.sin(a) * .088, y, math.cos(a) * .091, .012, .016) for a in [i / n * TAU for i in range(n + 1)]], q(6, 4), 1, mt(cc), up=(0, 1, 0), ends=(False, False)) for cc, y in ((c, .122), (c2, .148))]; quader(k, c, (0, .15, .1), (.05, .05, .02)); jadering(k, (0, .15, .114), .018)
def arbeiterin(k): robe(k, CREM, T, .04, None, JA2, .148); stufenplatte(k, (T, JA), .47, .9); barfuss(k, H3); hm(k, H3, 'lang'); wickel(k, JA2, T); arme(k, 'haengt', None, None, c=CREM, auf=T, haut=H3)
def banner_(k):
    wattepanzer(k, T, CREM); unterleib(k, H1, T, CREM); stufenplatte(k, (JA, M_GOLD, JA2)); umhang(k, CREM, .36, kragen=False, off=.02); hm(k, H1); stufenkrone(k, (T, JA, T, M_GOLD), .115, .05)
    arme(k, 'steht', lambda k, H: banner(k, H, 'zungen', .42, .5, lambda k: (k.st.append(k.st[-1] @ Matrix.Scale(1.15, 4)), jademuster(k), k.st.pop()), lambda k: (jadering(k, (0, .08, 0), .1), quader(k, M_GOLD, (0, 0, 0), (.1, .03, .05))), c2=CREM), lambda k, H: horn(k, H, CREM), c=T, auf=CREM, haut=H1, schiene=JA2)
def stadtschuetze(k): wattepanzer(k, CREM, T); stufenrock(k, T, CREM, .16); beine(k, CREM, OBS, JA); riemen(k, 1, T, .034); patronengurt(k, -1, OBS); hm(k, H2); stufenkrone(k, (T, JA, T), .09, .036); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ2, M_GOLD), None, haut=H2, **GW)
def hochwald(k): poncho(k, 0x6f8a5a, T, JA2, .24, .165); beine(k, OBS2, OBS, JA); pulverhorn(k); hm(k, H1, 'zopf'); wickel(k, T, 0x6f8a5a); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'buechse', HOLZ), None, c=CREM, auf=T, haut=H1)
def rohr_(k): hemd(k, T); stufenrock(k, CREM, T); beine(k, CREM, OBS, JA); pulverhorn(k); riemen(k, 1); hm(k, H3); stufenkrone(k, (CREM, T), .085, .035); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', ROTB, M_BRONZE), None, c=T, auf=JA, haut=H3)
def raeucherwerfer(k):
    nackt(k, H2); stufenrock(k, CREM, T); sandalen(k, H2, JA); stufenplatte(k, (T, JA, T)); umhang(k, OBS2, .28, kragen=False, off=.02); tasche(k, 1); hm(k, H2); stufenkrone(k, (OBS2, T, JA), .09, .042)
    def t(k, H): topf(k, H, JA2, T, .055); flamme(k, (H[0], H[1] + .065, H[2]), .8); [kugel(k, 0xd8d8d2, (H[0] + x, H[1] + y, H[2]), (r, r, r), 7) for x, y, r in ((.01, .15, .026), (-.02, .2, .032))]
    arme(k, 'wurf', t, None, c=H2, haut=H2, schiene=OBS)
def heiler(k): robe(k, CREM, T, .0, None, JA2, .158); stufenplatte(k, (JA, T, JA), .48); rueckenscheibe(k, .105); stiefelbeine(k, CREM, OBS); heilertasche(k); hm(k, H1, 'lang', 0xdedad0); stufenkrone(k, (CREM, JA), .09, .05); arme(k, 'locker', lambda k, H: (heilstab(k, H), jadering(k, (H[0], H[1] + .5, H[2] - .03), .05)), korb, c=CREM, auf=T, haut=H1)
def fass_(k): hemd(k, BAUMW); stufenrock(k, T, BAUMW); sandalen(k, H2, JA); riemen(k, 1, OBS); riemen(k, -1, OBS); hm(k, H2); wickel(k, T, JA2); arme(k, 'fass', None, None, c=BAUMW, auf=T, haut=H2, hand=OBS); pulverfass(k)
def jadeschuetze(k): wattepanzer(k, T, M_GOLD); stufenrock(k, T, M_GOLD); beine(k, CREM, OBS, JA); stufenplatte(k, (JA, M_GOLD, JA2), .49, 1.1); rueckenscheibe(k, .135); hm(k, H1); maske_jade(k); stufenkrone(k, (T, JA, T, M_GOLD), .1, .046, False); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', OBS, M_GOLD), None, c=T, auf=CREM, haut=H1, schiene=JA)
def repetier(k): feldmantel(k, CREM, .05, M_GOLD, T, OBS); patronengurt(k, 1, OBS); patronengurt(k, -1, OBS); stiefelbeine(k, OBS2, OBS); hm(k, H3); stufenkrone(k, (T, CREM), .085, .038); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, c=CREM, auf=T, haut=H3)
def bote(k): nackt(k, H3); stufenrock(k, T, CREM, .18); barfuss(k, H3); riemen(k, 1, CREM, .034); quader(k, T, (.0, .36, -.13), (.13, .12, .06)); quader(k, JA, (.0, .36, -.165), (.05, .05, .012)); hm(k, H3, 'zopf'); wickel(k, T, CREM); arme(k, 'steht', lambda k, H: keule(k, H, .34, 'knauf'), None, c=H3, haut=H3, schiene=T)
def jaguar(k):
    hemd(k, FLECK, 1.1, 1.12); [kugel(k, OBS, (x, y, vorn_z(y, 1.12) - abs(x) * .28), (.016, .014, .01), 6) for x, y in ((-.07, .47), (.06, .44), (-.03, .38), (.08, .36), (-.085, .34))]; schoss(k, FLECK, .15, .15, .3, 8, .05, T); stufenplatte(k, (T, JA), .47); guertel(k, OBS); sandalen(k, H2, JA); hm(k, H2); jaguarhaube(k); arme(k, 'steht', lambda k, H: sklinge(k, H, .52), lambda k, H: stufenschild(k, H, 1.1, T), c=FLECK, auf=OBS, haut=H2, schiene=JA2)
def jadelaeufer(k): nackt(k, H1); stufenplatte(k, (JA, T, JA)); stufenrock(k, T, JA3, .17); barfuss(k, H1); rueckenscheibe(k, .1, .46); hm(k, H1, 'zopf'); stufenkrone(k, (JA, T, JA), .085, .046); arme(k, 'steht', lambda k, H: sklinge(k, H, .42), lambda k, H: schild(k, (-.045, H[1], H[2] + .05), 'rund', (.12, .12), -.4, -.1, muster('ring', T, JA), M_GOLD, .03, JA3), c=H1, haut=H1, schiene=JA)
def hornissen(k):
    hemd(k, 0xe8b84a); [rohr(k, OBS, [(math.sin(a) * .148, y, math.cos(a) * .118, .006, .014) for a in [i / q(16, 8) * TAU for i in range(q(16, 8) + 1)]], 4, 1, up=(0, 1, 0), ends=(False, False)) for y in (.34, .42)]; stufenrock(k, T, OBS); sandalen(k, H1, JA); hm(k, H1); stufenkrone(k, (T, 0xe8b84a, T), .088, .038)
    def kuerbis(k, H): x, y, z = H; bunt(k, [0xe0a84a, 0xd0923a, 0xe0a84a, 0xb07a30], [(x, y - .05, z, .02, .02), (x, y - .02, z, .058, .058), (x, y + .03, z, .05, .05), (x, y + .065, z, .026, .026), (x, y + .1, z, .022, .022)], q(12, 7), 1); kugel(k, T, (x, y + .106, z), (.026, .014, .026), 8, 't'); [(kugel(k, 0xf0c030, (x + a, y + b, z + c), (.016, .01, .01), 6), kugel(k, OBS, (x + a + .014, y + b, z + c), (.008, .008, .008), 5)) for a, b, c in ((.08, .11, .02), (-.07, .15, .03), (.02, .19, -.02))]
    arme(k, 'wurf', kuerbis, lambda k, H: korb(k, H, inhalt=((0xe0a84a, 0), (0xd0923a, 1), (0xe0a84a, 2), (0xd0923a, 3))), c=0xe8b84a, auf=T, haut=H1)
def muschel(k):
    wattepanzer(k, CREM, T); stufenrock(k, T, CREM); sandalen(k, H2, JA); stufenplatte(k, (JA, T, JA2)); umhang(k, T, .34, kragen=False, off=.02); hm(k, H2); stufenkrone(k, (CREM, T, CREM), .105, .046)
    def schnecke(k, H): x, y, z = H; bunt(k, [0xe89a7a, 0xf6e6cc, 0xf0d4b0, 0xf6e6cc, 0xe8c49a], [(x, y + .01, z + .13, .05, .062), (x, y + .01, z + .07, .046, .054), (x, y + .0, z, .036, .04), (x, y, z - .05, .022, .024), (x, y + .0, z - .1, .006, .006)], q(12, 7), 1, fold=lambda t, h: 1 + .1 * math.cos(h * 3 + t * 14)); [platte(k, 0xf6e6cc, [(-.01, 0), (.01, 0), (0, .03)], .01, (x, y + .055 - .012 * i, z + .08 - .045 * i)) for i in range(3)]; quader(k, T, (x, y - .03, z + .02), (.012, .09, .03))
    arme(k, 'locker', schnecke, None, haut=H2, schiene=JA2, **GW)
FIG = volk(u_sword_f6=klinge0, u_sword_f6_1=klinge1, u_spear_f6=speer0, u_spear_f6_1=speer1, u_archer_f6=bogen0, u_archer_f6_1=bogen1, u_xbow_v6=speerschleuderer, u_worker_f6=arbeiter, u_worker_f6_1=arbeiterin, u_banner_f6=banner_, u_musk_v6=stadtschuetze, u_skirm_f6=hochwald, u_gunner_f6=rohr_, u_gren_v6=raeucherwerfer, u_healer_f6=heiler, u_keg_f6=fass_, u_guard_v6=jadeschuetze, u_rep_f6=repetier, u_run_v6=bote, u_elit_v6=jaguar, u_f6=jadelaeufer, u_sp6a_v6=hornissen, u_sp6b_v6=muschel)
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 5, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(6, FIG)
