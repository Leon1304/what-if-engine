# Belagerungsgeräte des Deutschen Ordens (Volk 33) im neuen Bildstil: Topfhelm als Rammkopf, weißes Tuch mit schwarzem Kreuz, Backsteinzinnen als Schirm, Spitzhelme, geschmiedete Eisenstabrohre
#   Blender -b --factory-startup --python bannermark/blender/stilg_33.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg33
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
W33, TINTE, BACK, BACK2, KALK_ = 0xf0eada, 0x2b282c, 0xb86a54, 0x9c5441, 0xe8dcc4
def tatze(k, r, c=TINTE, d=.008):
    """Flaches Tatzenkreuz (10 Dreiecke), leicht vor der Fläche"""
    V, F = [], []
    for a in range(4): q = a * PI / 2; n = len(V); V += [(math.cos(q) * x - math.sin(q) * y, math.sin(q) * x + math.cos(q) * y) for x, y in ((.2, -.2), (1, -.42), (1, .42), (.2, .2))]; F.append((n, n + 1, n + 2, n + 3))
    F.append((0, 4, 8, 12)); faces(k, [(x * r, y * r, d) for x, y in V], F, [rgb(c)] * 5, mt(c))
def ordens(k, r):
    """Weißes Feld mit schwarzem Tatzenkreuz auf den Schilden in Spielerfarbe"""
    k.at((0, 0, .004)).__enter__(); tatze(k, r * 1.22, W33, .008); k.st.pop(); k.at((0, 0, .014)).__enter__(); tatze(k, r * .9); k.st.pop()
A = Art(holz=0x6d452b, holz2=0x875a35, holz3=0x49301f, zier=M_GOLD, rad='speichen', speichen=6, schild='wappen', rand=W33, zeichen=ordens, fahne='vexillum', spitze=lambda k: platte(k, M_GOLD, [(x * .05, y * .05) for x, y in ((-.2, .2), (-.42, 1), (.42, 1), (.2, .2), (1, .42), (1, -.42), (.2, -.2), (.42, -1), (-.42, -1), (-.2, -.2), (-1, -.42), (-1, .42))], .012, fase=0))
def kopf_topfhelm(k, A):
    """Eiserner Topfhelm mit Sehschlitz und Messingkreuz"""
    ring(k, A.eisen, (0, 0, 0), (0, 0, 1), .13, .1, .08, 10)
    with k.at((0, -.02, .15)):
        dreh(k, [EISEN, STAHLB, STAHLB, STAHLB, STAHLB, tint(STAHLB, 1.15)], [(.13, -.17), (.155, -.15), (.165, -.02), (.16, .1), (.125, .17), (.07, .2), (0, .205)], 12, p=(0, 0, 0), s=(1, 1, 1.12)); dreh(k, M_GOLD, [(.166, .03), (.176, .035), (.176, .06), (.166, .065)], 12, s=(1, 1, 1.12))
        balken(k, DUNKEL, (-.1, .048, .168), (.1, .048, .168), .03, .03); balken(k, M_GOLD, (0, -.15, .182), (0, .15, .172), .028, .02); [knauf(k, DUNKEL, (x, y, .178 - abs(x) * .5), .009) for x in (-.07, .07) for y in (-.03, -.07)]
        for s in (1, -1): [platte(k, c, [(0, 0), (.03, -.01), (.09 + .05 * i, .14 + .05 * i), (.05 + .05 * i, .19 + .05 * i), (-.01, .08)], .018, (s * .13, .12, -.02 - .035 * i), (0, 0 if s > 0 else PI, 0), m=mt(c)) for i, c in enumerate((W33, T))]
def auf_kreuz(r=.15, n=2):
    def auf(k, S, s):
        for i in range(n): auflegen(k, S, (i - (n - 1) / 2) * .6, .5, .035); tatze(k, r); k.st.pop()
    return auf
def backstein(w=.64, h=.42, n=4):
    """Schirm aus Backstein mit Zinnen auf einem Eichenbalken"""
    def f(k):
        balken(k, EICH3, (-w / 2 - .02, -.01, 0), (w / 2 + .02, -.01, 0), .07, .1); balken(k, BACK2, (0, .02, 0), (0, h * .68, 0), w, .085, fase=.1, ende=1.1); balken(k, KALK_, (-w / 2, h * .7, 0), (w / 2, h * .7, 0), .03, .1, up=(0, 1, 0))
        for i in range(n): x = (i / (n - 1) - .5) * (w - .1); balken(k, BACK, (x, h * .72, 0), (x, h * .98, 0), .1, .085, fase=.12); balken(k, TINTE, (x, h * .97, 0), (x, h * 1.02, 0), .115, .1, fase=.1)
        for j in range(3): [balken(k, tint(BACK, (.95, 1.12, 1.05)[(i + j) % 3]), (((i + .5 * (j % 2)) / 4 - .42) * w - .055, .07 + j * .085, .045), (((i + .5 * (j % 2)) / 4 - .42) * w + .055, .07 + j * .085, .045), .055, .016, fase=0) for i in range(4)]
        schild(k, A, (0, h * .38, .065), (.13, .155))
    return f
def spitzen(k): [spitzhut(k, A, (s * .25, 1.34, .1), .13, .34, 8) for s in (1, -1)]
def tuchdach(k): daechlein(k, A, (0, .92, -.38), .74, .5, .26, D_KREUZ, posten=.5, first=T, ort=False, auf=auf_kreuz(.085, 1))
D_KREUZ = Deck('tuch', [W33, 0xe4dcc8], 'v', .5)
def rohrkreuz(k): pass
GER = dict(
    ram=lambda k: ramme(k, A, kopf_topfhelm, 'giebel', D_KREUZ, H=.5, auf=auf_kreuz(.15), ort=T, first=T, giebel=W33, zeichen=lambda k: tatze(k, .11)),
    cat=lambda k: katapult(k, A, 'bock', 'schilde', backstein(), 'schale', polster=T),
    bal=lambda k: speerschleuder(k, A, 'stahl', 'karren', backstein(.6, .38), bogenfarbe=STAHLB, platte_=False),
    treb=lambda k: blide(k, A, 'turm', 'kasten', 'tuch', extra=spitzen, mast=(.25, 1.6)),
    can=lambda k: kanone(k, A, 'stab', EISEN, lc=None),
    bomb=lambda k: bombarde(k, A, 'stab', EISEN, mast=(-.34, -.6), extra=tuchdach),
    how=lambda k: haubitze(k, A, 'stab', EISEN),
    gat=lambda k: drehkanone(k, A, 6, schild_='wappen', muster=[W33, T]))
if __name__ == '__main__': los(33, GER)
