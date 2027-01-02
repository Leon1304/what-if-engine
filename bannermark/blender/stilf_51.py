# Neuer Bildstil: Truppen der Himmelsflotte (Volk 51) aus stilkit.py: Fliegerkappen mit Brille, Lammfellkragen, wehende Schals, Matrosenhemden, Admiralshüte, Flügelschilde; Luftschiff, Ballon und Fallschirm sind hier von Grund auf gebaut
#   Blender -b --factory-startup --python bannermark/blender/stilf_51.py [-- bild.png fern u_musk_v51 …]      danach: node bannermark/tools/pack.mjs st51 sh51
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
import stilkit as K
from stilf_50 import brille, fliegerhaube, flaeche, L3, horn_
from stilextra_besondere import z_fluegel
from stilextra_orient import fest
from stilextra_antike import mager, grob
from stilextra_altorient import leute, festbeine
S.GOLD = M_GOLD; S.GRENZE[False] = (1740, 2530)
CR, SAN, WE, LAMM, KU, LD, LD2, LD3, HOB, HOB2, HIM, GRA, SEIL = 0xe8dcc0, 0xdcc491, 0xfaf6ea, 0xf1e8d4, M_KUPFER, 0x9a6238, 0x5f3b22, 0xb98552, 0xa87a4a, 0x76502f, 0x9cc7e0, 0x6c757e, 0xcbb68a
S_, C_ = math.sin, math.cos
# ---------- Tracht ----------
def schal(k, c=T, c2=None, l=.26):
    """Fliegerschal: um den Hals gelegt, zwei Enden wehen nach hinten"""
    rohr(k, c, [(0, .5, .004, .07, .066), (0, .525, .006, .082, .078), (0, .55, .004, .07, .066)], q(16, 8), q(2, 1), mt(c), (.8, 1.1), fold=lambda t, h: 1 + .05 * C_(h * 5 + t * 6))
    with wichtig(k): [tuch(k, d, lambda u, v, e=e, L=L: (e * .035 + (u - .5) * .07 + e * .1 * v, .525 - .2 * v + .025 * S_(v * 6 + e), -.07 - L * v), 3, q(7, 3)) for e, L, d in ((1, l, c), (-1, l * .8, c2 or c))]
def lammkragen(k, c=LAMM, r=.105): dreh(k, c, [(r * .9, .475), (r * 1.12, .49), (r * 1.14, .52), (r * .8, .545)], q(16, 9), mt(c), s=(1, 1, .92), g=(.85, 1.1), defo=lambda h, R, y: (R * (1 + .05 * C_(h * 7)), y))
def jacke(k, c=LD, saum=LAMM, unten=T):
    """Kurze Lederjacke mit Fellsaum über dem Schoß in Spielerfarbe"""
    unten and schoss(k, unten, .165, .13, .285, 8, .05); hemd(k, c, 1.1, 1.12); reif(k, saum, .262, .292, 1.13, 1.16); lammkragen(k, saum)
    with wichtig(k): [platte(k, M_GOLD, [(-.009, -.009), (.009, -.009), (.009, .009), (-.009, .009)], .006, (.0, y, vorn_z(y, 1.12) + .004)) for y in q((.32, .37, .42, .46), (.34, .42))]
def ringelhemd(k, c=WE, c2=T):
    """Matrosenhemd mit Querstreifen"""
    hemdrock(k, c, c2 if c2 != T else LD2); [reif(k, c2, y, y + .024, 1.09, 1.11, m=mt(c2)) for y in (.29, .345, .4, .455)]
def geschirr(k, c=LD2):
    """Gurtzeug über Brust und Rücken mit Messingschloss"""
    riemen(k, 1, c, .03); riemen(k, -1, c, .03)
    with wichtig(k): dreh(k, M_GOLD, [(.024, 0), (.024, .008), (0, .014)], q(10, 7), p=(0, .385, vorn_z(.385, 1.12) + .008), r=(PI / 2, 0, 0))
def rucksack(k, c=CR, band=T):
    """Gepackter Fallschirm auf dem Rücken"""
    with wichtig(k): rohr(k, c, [(0, .27, -.15, .04, .03), (0, .29, -.155, .085, .055), (0, .4, -.165, .09, .062), (0, .47, -.15, .05, .035)], q(12, 8), q(2, 1), 'v', (.85, 1.1)); rohr(k, band, [(0, .33, -.16, .092, .062), (0, .36, -.162, .093, .063)], q(12, 8), 1, mt(band))
def propellerpack(k):
    """Messingkasten mit kleiner Luftschraube auf dem Rücken"""
    with wichtig(k): rohr(k, M_KUPFER, [(0, .28, -.14, .07, .05), (0, .44, -.145, .07, .05)], q(10, 7), 1); schraube(k, (0, .4, -.215), .17, 2, -1)
def schraube(k, p, r=.2, n=3, s=1, c=HOB):
    """Luftschraube in der x-y-Ebene, Nabe nach s·z"""
    with k.at(p):
        for i in range(n):
            a = .5 + i * TAU / n; u, v = (S_(a), C_(a)), (C_(a), -S_(a)); w = r * .17; O = [(u[0] * t * r + v[0] * f * w, u[1] * t * r + v[1] * f * w) for t, f in ((.1, -.4), (.5, -.95), (.97, -.5), (1., .3), (.55, 1.), (.1, .4))]; A = sum(x[0] * y[1] - y[0] * x[1] for x, y in zip(O, O[1:] + O[:1])); O = O if A > 0 else O[::-1]; platte(k, tint(c, 1 + .1 * (i % 2)), O, .014)
        dreh(k, M_GOLD, [(r * .16, -.03 * s), (r * .16, .02), (r * .09, .05), (0, r * .28)], q(10, 7), r=(PI / 2 * s, 0, 0))
def fluegelhelm(k, c=M_GOLD, kamm=T):
    """Runder Helm mit zwei Messingflügeln"""
    with im_kopf(k), wichtig(k):
        haube(k, c, [(.092, .09), (.096, .115), (.088, .15), (.06, .182), (.022, .198), (0, .2)], .05); reifband(k, tint(WE, .95), .1, .0945, .016)
        for e in (1, -1):
            for i in range(3): a = .25 + i * .42; platte(k, WE if i != 1 else CR, [(-.016, 0), (.016, 0), (.022, .09), (0, .14 - .02 * i), (-.02, .085)], .01, (e * .09, .125, .0 - i * .02), (-.25 - i * .2, e * .25, -e * a))
        kamm and rohr(k, kamm, [(0, .19, .06, .01, .01), (0, .235, .02, .016, .022), (0, .235, -.05, .016, .024), (0, .18, -.11, .008, .012)], q(8, 5), q(2, 1), mt(kamm), up=(0, 1, 0))
def kappenhut(k, c=WE, band=T):
    """Flache Seemannsmütze mit Band"""
    with im_kopf(k), wichtig(k): haube(k, c, [(.084, .12), (.088, .14), (.115, .165), (.1, .19), (0, .195)], .02); reifband(k, band, .116, .088, .024); q(1, 0) and kugel(k, band, (0, .2, 0), (.016, .012, .016), 7, mt(band))
def offiziersmuetze(k, c=T):
    with im_kopf(k), wichtig(k): haube(k, c, [(.085, .115), (.087, .14), (.118, .175), (.108, .195), (0, .2)], .02); reifband(k, 0x2b2a30, .112, .088, .024); rohr(k, 0x2b2a30, [(-.06, .112, .07, .01, .006), (0, .105, .115, .03, .007), (.06, .112, .07, .01, .006)], 6, 2, up=(0, 1, 0)); kugel(k, M_GOLD, (0, .15, .1), (.018, .016, .01), 7)
def fluegelschild(k, H, r=.16, reiter=False, c=T, rand=M_GOLD): schild(k, (-.1, H[1], H[2]) if reiter else (-.045, H[1], H[2] + .05), 'rund', (r, r), -1.05 if reiter else -.4, -.1, c, rand, .035, None, lambda k: z_fluegel(k, r * .72, WE))
def enterhaken(L=1.05, art='blatt', tief=.3):
    """Speer mit Enterhaken und Flügelkreuz aus Messing"""
    def f(k, H):
        stange(k, H, art, L, tief, STAHL, HOB2); b = schaft(k, H, L - .05, tief, HOB2)
        with k.at(tuple(b), 0, 1, .1), wichtig(k): [rohr(k, M_GOLD, [(0, -.02, 0, .01, .01), (e * .06, .0, 0, .009, .009), (e * .085, -.035, 0, .007, .007), (e * .07, -.075, 0, .003, .003)], 5, q(2, 1)) for e in (1, -1)]
    return fest(f)
def beine51(k, h=CR, st=LD2): stiefelbeine(k, h, st, LAMM)
# ---------- Fußvolk ----------
def bodenwache(k, stufe=0):
    (jacke(k, LD) if not stufe else (jacke(k, T, LAMM, LD2), kuerass(k, KU, M_GOLD, False))); guertel(k, LD2); beine51(k); schal(k, T if not stufe else WE, None); kopf(k, HAUT, None, 'schnurr' if stufe else 'voll', haare=False); (fliegerhaube(k, LD, LAMM), brille(k, not stufe, LD2)) if not stufe else fluegelhelm(k, KU)
    arme(k, 'steht', enterhaken(1.05 if not stufe else 1.18, 'blatt' if not stufe else 'partisane'), lambda k, H: fluegelschild(k, H, .165), c=T if not stufe else LD, auf=LAMM, haut=HAUT, hand=LD2, schiene=LD3)
def entermann(k, stufe=0):
    ringelhemd(k) if not stufe else (jacke(k, T, LAMM, CR), geschirr(k)); schaerpe(k, T if not stufe else LD2); beine51(k, 0x4d6479 if not stufe else CR); kopf(k, HAUT2 if not stufe else HAUT, None, None if not stufe else 'voll', haare=False); (kappenhut(k), halstuch(k, 0xc0503a)) if not stufe else (fliegerhaube(k, LD2, LAMM), brille(k), schal(k, WE, T, .17))
    arme(k, 'steht', fest(lambda k, H: schwert(k, H, .44 if not stufe else .47, 'saebel', STAHL, griff_=LD2)), lambda k, H: fluegelschild(k, H, .15), c=WE if not stufe else T, auf=T if not stufe else LAMM, haut=HAUT2 if not stufe else HAUT, schiene=LD)
def himmelsbogner(k, stufe=0):
    jacke(k, LD3 if not stufe else LD2); koecher(k); guertel(k, LD2); tasche(k, 1); beine51(k); schal(k, WE, T); kopf(k, HAUT_OLIV, None, None if not stufe else 'schnurr', haare=False); fliegerhaube(k, T, LAMM); brille(k, bool(stufe)); stufe and propellerpack(k)
    arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .38), c=LD3 if not stufe else T, auf=LAMM, haut=HAUT_OLIV, schiene=LD2)
def federarmbrust(k): ringelhemd(k); lederpanzer(k, LD, M_GOLD); koecher(k); guertel(k, LD2); beine51(k, 0x4d6479); kopf(k, HAUT, None, 'voll', haare=False); fliegerhaube(k, LD, LAMM); brille(k, False); schal(k, T); arme(k, 'armbrust', armbrust, None, c=WE, auf=T, haut=HAUT, hand=LD2, schiene=LD)
def decksmusketier(k): uniformrock(k, T, WE, M_GOLD, 'kreuz', WE, weste=CR); beine51(k, WE); kopf(k, HAUT2, None, 'schnurr', haare=False); offiziersmuetze(k, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOB2, bajonett=True), None, c=T, auf=WE, haut=HAUT2, hand=WE, schiene=None, beide=lambda k, s: epaulette(k, s, M_GOLD, False))
def ausguckschuetze(k): jacke(k, LD2, LAMM, CR); riemen(k, 1, LD3, .036); pulverhorn(k); tasche(k, 1); beine51(k, SAN); schal(k, T, WE, .3); kopf(k, HAUT, None, None, haare=False); haar(k, 'zopf', band=T); brille(k, False); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'fernrohr', HOB2), None, c=LD2, auf=LAMM, haut=HAUT, hand=LD3, schiene=None)
def fluegelbombe(k, H, r=.046):
    """Kleine Fliegerbombe mit Leitwerk"""
    with wichtig(k):
        x, y, z = H[0], H[1] + .06, H[2] + .03; dreh(k, [GRA, GRA, M_GOLD, GRA, GRA], [(0, -.085), (r * .8, -.05), (r, .0), (r * 1.02, .018), (r * .6, .065), (r * .3, .085)], q(12, 8), p=(x, y, z)); [platte(k, T, [(0, .05), (.055, .085), (.055, .13), (0, .11)], .008, (x, y, z), (0, a, 0), m='t') for a in (.4, .4 + PI / 2, .4 + PI, .4 - PI / 2)]; kugel(k, GLUT, (x, y + .145, z), (.013, .02, .013), 6, 'g')
def bombenwerfer(k): jacke(k, LD); geschirr(k); [fluegelbombe(k, (e * .13, .2, .04), .03) for e in q((1, -1), ())]; beine51(k); kopf(k, HAUT_BRAUN, None, 'voll', haare=False); fliegerhaube(k, T, LAMM); brille(k); schal(k, WE); arme(k, 'wurf', fluegelbombe, None, c=T, auf=LAMM, haut=HAUT_BRAUN, hand=LD2, schiene=None)
def buechsenmeister(k): ringelhemd(k); schuerze(k, LD2, .09, .1, .215, .13); pulverhorn(k); beine51(k, 0x4d6479); kopf(k, HAUT2, None, 'voll', haare=False); kappenhut(k, T, WE); schal(k, 0xc0503a); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'donner', HOB2, M_KUPFER), None, c=WE, auf=T, haut=HAUT2, schiene=LD)
def admiralsgarde(k): uniformrock(k, T, WE, M_GOLD, 'kreuz', WE, weste=WE); schaerpe(k, WE, False); stiefelbeine(k, WE, 0x2b2a30, WE); kopf(k, HAUT, None, 'schnurr', haare=False); zweispitz(k, 0x2b3a4c, M_GOLD, WE); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOB2, bajonett=True), None, c=T, auf=WE, haut=HAUT, hand=WE, schiene=None, beide=lambda k, s: epaulette(k, s, M_GOLD))
def bordschuetze(k): feldmantel(k, CR, .04, M_GOLD, T, LD2); patronengurt(k, 1, LD2); patronengurt(k, -1, LD2); beine51(k); kopf(k, HAUT_DUNKEL, None, None, haare=False); fliegerhaube(k, LD, LAMM); brille(k); schal(k, T, WE, .3); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOB2, M_GOLD), None, c=CR, auf=T, haut=HAUT_DUNKEL, hand=LD2, schiene=None)
def sprengbote(k): ringelhemd(k, CR); schuerze(k, LD, .1, .12, .22, .13); beine51(k, 0x4d6479); kopf(k, HAUT, None, 'voll', haare=False); kappenhut(k); arme(k, 'fass', None, None, c=CR, auf=T, haut=HAUT, hand=LD2); pulverfass(k, c=HOB2, band=T)
def takler(k, stufe=0):
    if not stufe: ringelhemd(k); schaerpe(k, LD2); beine51(k, SAN, LD); kopf(k, HAUT2, None, None, haare=False); haar(k, 'locken'); halstuch(k, T); tasche(k, 1)
    else: jacke(k, T, LAMM, LD2); guertel(k, LD2); tasche(k, 1); propellerpack(k); beine51(k); kopf(k, HAUT, None, 'schnurr', haare=False); fliegerhaube(k, LD, LAMM); brille(k, False)
    arme(k, 'haengt', None, None, c=WE if not stufe else T, auf=T if not stufe else LAMM, haut=HAUT2 if not stufe else HAUT, schiene=None if not stufe else LD)
def schiffsarzt(k):
    robe(k, WE, T, .0, c2=T, mitte=HIM, guertel_=LD); schal(k, T, None, .2); barfuss(k, HAUT2, None, None, LD2); kopf(k, HAUT2, None, None, haare=False); haar(k, 'lang'); kappenhut(k, WE, T); heilertasche(k, LD)
    def stab(k, H):
        b = schaft(k, H, .74, .24, HOB2, .0145, .3)
        with k.at(tuple(b), 0, 1, .2), wichtig(k): kugel(k, HIM, (0, .045, 0), .045, q(12, 8)); [platte(k, WE if i else CR, [(-.014, 0), (.014, 0), (.02, .08), (0, .115)], .009, (e * .03, .03, 0), (0, 0, -e * (.7 + i * .5))) for e in (1, -1) for i in (0, 1)]
    arme(k, 'locker', stab, None, c=WE, auf=T, haut=HAUT2, schiene=None)
def windsackbanner(k, H):
    """Standarte: großer Windsack in Bahnen an der Stange, Messingschraube auf der Spitze"""
    rohr(k, HOB2, [(H[0], H[1] - .24, H[2], .0165, .0165), (H[0], H[1] + 1.02, H[2], .0145, .0145)], 9, 1); y = H[1] + .86; n = q(16, 9)
    with wichtig(k):
        for i in range(5):
            a, b = .15 - .019 * i, .15 - .019 * (i + 1); c = T if i % 2 == 0 else WE; X = lambda t: -(.02 + .125 * (i + t)); Y = lambda t: y - .012 * (i + t) ** 1.7; V = [(H[0] + X(t), Y(t) + S_(j / n * TAU) * r * f, H[2] + C_(j / n * TAU) * r * f) for f in (1, .94) for t, r in ((0, a), (1, b)) for j in range(n)]; F = [(j, (j + 1) % n, n + (j + 1) % n, n + j) for j in range(n)]; G = [tuple(2 * n + v for v in f[::-1]) for f in F]
            o = Vector(V[1]) - Vector(V[0]); o = o.cross(Vector(V[n]) - Vector(V[1])); aus = o.dot(Vector(V[0]) - Vector((V[0][0], Y(0), H[2]))) > 0; F, G = (F, G) if aus else ([f[::-1] for f in F], [g[::-1] for g in G]); faces(k, V, F + G, [tint(c, 1.02)] * n + [tint(c, .6)] * n, mt(c))
        rohr(k, M_GOLD, [(H[0] - .02 + 0, y + S_(w) * .152, H[2] + C_(w) * .152, .009, .009) for w in [j / n * TAU for j in range(n + 1)]], 5, 1, up=(1, 0, 0), ends=(False, False)); schraube(k, (H[0], H[1] + 1.05, H[2] + .03), .13, 3); dreh(k, M_GOLD, [(.02, -.02), (.024, 0), (0, .05)], 8, p=(H[0], H[1] + 1.02, H[2]))
def standartentraeger(k): uniformrock(k, T, WE, M_GOLD, 'einzel', WE, weste=CR); beine51(k, WE); kopf(k, HAUT2, None, 'schnurr', haare=False); offiziersmuetze(k, WE); schal(k, WE, T); arme(k, 'steht', windsackbanner, None, c=T, auf=WE, haut=HAUT2, hand=WE, beide=lambda k, s: epaulette(k, s, M_GOLD))
def springer(k):
    """Himmelsgrenadier: Gurtzeug, gepackter Schirm auf dem Rücken, Bombe in der Faust"""
    jacke(k, LD, LAMM, T); geschirr(k); rucksack(k); beine51(k, SAN); [fluegelbombe(k, (e * .135, .19, .03), .032) for e in q((1, -1), (-1,))]; kopf(k, HAUT, None, 'schnurr', haare=False); fliegerhaube(k, LD2, LAMM); brille(k); schal(k, T, WE, .2); arme(k, 'wurf', lambda k, H: fluegelbombe(k, H, .052), None, c=T, auf=LAMM, haut=HAUT, hand=LD2, schiene=LD3)
def fallschirmspringer(k):
    """Derselbe am offenen Schirm: Arme an den Fangleinen, zwölf Bahnen mit Bogensaum"""
    jacke(k, LD, LAMM, T); geschirr(k); beine51(k, SAN); kopf(k, HAUT, None, 'schnurr', haare=False); fliegerhaube(k, LD2, LAMM); brille(k); n = q(20, 12); R = [(.76, 1.68), (.72, 1.9), (.55, 2.1), (.3, 2.22), (.06, 2.26)]; g = lambda j, i, f=1.: (S_(i / n * TAU) * R[j][0] * f, R[j][1] - (1 - f) * .6, C_(i / n * TAU) * R[j][0] * f)
    for c in (T, WE):
        V, F, C = [], [], []
        for i in range(n):
            if (c == T) != (i // q(2, 1) % 2 == 0): continue
            for f, s in ((1., 1), (.975, -1)):
                for j in range(4): o = len(V); V += [g(j, i, f), g(j, i + 1, f), g(j + 1, i + 1, f), g(j + 1, i, f)]; F.append((o, o + 1, o + 2, o + 3)[::s]); C.append(rgb(c) if s > 0 else tint(c, .7))
                m = tuple((u + v) / 2 for u, v in zip(g(0, i, f), g(0, i + 1, f))); o = len(V); V += [g(0, i, f), (m[0], m[1] + .0 - .05, m[2]), g(0, i + 1, f)]; F.append((o, o + 1, o + 2)[::s]); C.append(rgb(c) if s > 0 else tint(c, .7))
        with wichtig(k): faces(k, V, F, C, mt(c))
    with wichtig(k): dreh(k, M_GOLD, [(.07, 2.245), (.06, 2.27), (0, 2.275)], q(12, 8)); [rohr(k, SEIL, [(e * .15, .79, .02, .005, .005), (*g(0, i, .985), .005, .005)], 4, 1) for i in range(0, n, q(2, 2)) for e in [1 if S_(i / n * TAU) > .01 or i == 0 else -1]]
    for e, N in ((1, 'R'), (-1, 'L')):
        with k.part('arm' + N, (e * K.SX, K.SHO, 0)): h = arm(k, e, (e * .045, .12, .01), (e * .025, .27, .02), c=T, auf=LAMM, haut=HAUT, hand=LD2, schiene=LD3); rohr(k, LD2, [(h[0], h[1] - .05, h[2], .008, .008), (h[0], h[1] + .06, h[2], .008, .008)], 5, 1)
# ---------- Reiter ----------
def ross(k, c, m, d=T, saum=M_GOLD): pferd(k, c, m); decke(k, d, saum, .2); brustgurt(k, LD2, M_GOLD); sattel(k, LD)
def bodenreiter(k, stufe=0):
    ross(k, 0xa9764a if not stufe else 0xe9e4da, 0xe8dcc0 if not stufe else 0xcfc4b2); reitbeine(k, CR, LD2); stufe and rossstirn(k, M_KUPFER)
    with sitz(k): (jacke(k, LD) if not stufe else (jacke(k, T, LAMM, LD2), kuerass(k, KU, M_GOLD, False))); schal(k, T if not stufe else WE, WE if not stufe else T, .32); kopf(k, HAUT2, None, None if not stufe else 'voll', haare=False); (fliegerhaube(k, LD, LAMM), brille(k)) if not stufe else fluegelhelm(k, KU)
    arme_reiter(k, 'reiter', enterhaken(1.2 if not stufe else 1.35, 'blatt' if not stufe else 'partisane', .34), lambda k, H: fluegelschild(k, H, .14, True), c=T if not stufe else LD, auf=LAMM, haut=HAUT2, hand=LD2, schiene=LD3)
def fluegelritter(k):
    """Ritter der Lüfte: Messingharnisch, zwei aufragende Tuchflügel am Rücken"""
    pferd(k, 0xe9e4da, 0xcfc4b2, True); schabracke(k, T, WE); rossstirn(k, M_GOLD); sattel(k, LD); reitbeine(k, WE, M_GOLD, M_GOLD)
    with sitz(k):
        hemdrock(k, WE, T if False else LD); kuerass(k, M_GOLD, WE); kopf(k, HAUT, None, 'voll', haare=False); fluegelhelm(k, M_GOLD, T)
        with wichtig(k):
            for e in (1, -1): A = [(e * .05, .36, -.12), (e * .15, .64, -.17), (e * .19, .94, -.24)]; rohr(k, HOB, [(*p, .011, .011) for p in A], 6, q(2, 1)); [flaeche(k, 1, P, c, mt(c)) for P, c in (([A[0], A[1], (e * .22, .5, -.3), (e * .14, .33, -.27)], WE), ([A[1], A[2], (e * .26, .7, -.36), (e * .22, .5, -.3)], T))]
    arme_reiter(k, 'reiter', fest(lambda k, H: (stange(k, H, 'lang', 1.42, .36, STAHL, HOB2), wimpel(k, schaft(k, H, 1.28, .2, HOB2)))), lambda k, H: fluegelschild(k, H, .155, True), c=WE, auf=M_GOLD, haut=HAUT, hand=M_GOLD, schiene=M_GOLD, beide=lambda k, s: schulter(k, s, M_GOLD, WE))
def kundschafter(k):
    ross(k, 0xd9c8a8, 0xf3ead6, LD3, WE); satteltaschen(k, LD2, T); reitbeine(k, CR, LD2)
    with sitz(k): jacke(k, LD2); schal(k, T, WE, .36); kopf(k, HAUT_OLIV, None, None, haare=False); haar(k, 'lang'); fliegerhaube(k, T, LAMM); brille(k, False)
    def glas(k, H):
        with wichtig(k): rohr(k, M_KUPFER, [(H[0], H[1] - .03, H[2] - .04, .018, .018), (H[0], H[1] + .03, H[2] + .07, .018, .018)], 8, 1); rohr(k, M_GOLD, [(H[0], H[1] + .03, H[2] + .07, .025, .025), (H[0], H[1] + .09, H[2] + .18, .03, .03)], 9, 1)
    arme_reiter(k, 'zuegel', glas, None, c=LD2, auf=LAMM, haut=HAUT_OLIV, hand=LD3, schiene=None)
def luftdragoner(k):
    ross(k, 0x7d5230, 0x3a281a); holster(k); reitbeine(k, WE, LD2)
    with sitz(k): uniformrock(k, T, WE, M_GOLD, 'einzel', LD2, weste=CR); schal(k, WE, T, .32); kopf(k, HAUT, None, 'schnurr', haare=False); fliegerhaube(k, LD, LAMM); brille(k)
    arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner', HOB2, M_GOLD), None, c=T, auf=WE, haut=HAUT, hand=LD2, schiene=None)
def kuerassier(k):
    ross(k, 0x8a8f98, 0x4b5058); rossstirn(k, M_GOLD); reitbeine(k, WE, 0x2b2a30)
    with sitz(k): uniformrock(k, T, WE, M_GOLD, None); kuerass(k, STAHL, M_GOLD); schaerpe(k, WE); kopf(k, HAUT2, None, 'voll', haare=False); zweispitz(k, 0x2b3a4c, M_GOLD, WE)
    arme_reiter(k, 'zuegel', fest(lambda k, H: schwert(k, H, .6, 'saebel', STAHL, griff_=LD2)), None, c=T, auf=WE, haut=HAUT2, hand=WE, schiene=None, beide=lambda k, s: epaulette(k, s, M_GOLD))
# ---------- Luftfahrzeuge ----------
def bahnen(k, P, n, c, farbe, innen=False):
    """Drehkörper aus n Stoffbahnen: P(j, a) → Punkt, j = 0 … c; farbe(i, j) → Farbe"""
    D = {}
    for i in range(n):
        for j in range(c):
            V = [P(j, i / n * TAU), P(j, (i + 1) / n * TAU), P(j + 1, (i + 1) / n * TAU), P(j + 1, i / n * TAU)]; f = farbe(i, j); d = D.setdefault(f, ([], [])); o = len(d[0])
            if math.dist(V[0], V[1]) < 1e-3: V = [V[0], V[2], V[3]]
            elif math.dist(V[2], V[3]) < 1e-3: V = V[:3]
            d[0].extend(V); d[1].append(tuple(range(o, o + len(V))))
            if innen: d[0].extend([tuple(x * .985 if q_ != 1 else x for q_, x in enumerate(v)) for v in V]); d[1].append(tuple(reversed(range(o + len(V), o + 2 * len(V)))))
    with wichtig(k): [faces(k, V, F, [rgb(f)] * len(F), mt(f)) for f, (V, F) in D.items()]
def flieger(k, rock=T, kap=LD, haut=HAUT, bart=None, beine=False):
    def f(k): jacke(k, rock, LAMM, LD2); schal(k, WE if rock == T else T); kopf(k, haut, None, bart, haare=False); fliegerhaube(k, kap, LAMM); brille(k); beine and festbeine(k, CR)
    return f
def luftschiff(k):
    """Luftschiff: gestreifte Hülle mit Spanten, Kupfernase und Leitwerk, Holzgondel mit Besatzung und Bomben, drei Luftschrauben, Ruder"""
    CY, PB = 3.42, 1.92; R = [(-2.44, 0), (-2.3, .2), (-1.95, .5), (-1.4, .86), (-.7, 1.12), (0, 1.19), (.7, 1.15), (1.4, .96), (1.95, .67), (2.3, .34), (2.46, 0)] if q(1, 0) else [(-2.44, 0), (-2.0, .46), (-1.2, .93), (0, 1.19), (1.1, 1.06), (1.95, .67), (2.46, 0)]; N = q(24, 12)
    with wichtig(k):      # fest: Kielträger, Ausleger, Motorgondeln
        [rohr(k, HOB2, [(s * .13, 2.06, -1.55, .03, .035), (s * .13, 2.06, 1.3, .03, .035), (0, 2.12, 1.6, .02, .02)], 6, 1, up=(0, 1, 0)) for s in (1, -1)]; rohr(k, HOB2, [(0, 2.08, -1.3, .035, .035), (0, 2.12, -2.05, .03, .03)], 6, 1); rohr(k, M_GOLD, [(0, 1.76, 0, .05, .05), (0, 2.1, 0, .07, .07)], 7, 1)
        for p, L in ((( .78, 1.74, -.78), .4), ((-.78, 1.74, -.78), .4), ((0, 1.62, -1.56), .42)): dreh(k, [M_KUPFER, M_GOLD, M_KUPFER, M_GOLD], [(.05, 0), (.11, .1), (.125, .15), (.11, .32), (0, L)], q(12, 8), p=p, r=(PI / 2, 0, 0)); [rohr(k, HOB2, [(math.copysign(.13, p[0] or e), 2.05, p[2] + dz, .02, .02), (p[0], p[1] + .08, p[2] + .25, .02, .02)], 5, 1) for e, dz in (((1, .35), (1, .0)) if p[0] else ((1, .25), (-1, .25)))]
    for n, p in (('prop', (0, 1.62, -1.6)), ('prop1', (.78, 1.74, -.82)), ('prop2', (-.78, 1.74, -.82))):
        with k.part(n, p), wichtig(k): schraube(k, (0, 0, 0), .42, 3, -1, HOB)
    with k.part('rudder', (0, 2.1, -1.92)), wichtig(k): platte(k, T, [(.02, .56), (.02, -.54), (.3, -.46), (.56, -.1), (.6, .3), (.42, .56)], .03, (0, 0, 0), (0, PI / 2, 0), m='t'); rohr(k, HOB, [(0, -.56, -.01, .025, .025), (0, .58, -.01, .025, .025)], 6, 1); [platte(k, WE, [(.14, y), (.14, y + .13), (.5, y + .13), (.5, y)], .036, (0, 0, 0), (0, PI / 2, 0)) for y in (.1,)]
    with k.part('basket', (0, PB, 0)), k.at((0, -PB, .12)):
        Z = [(-1.02, .25, .42, .92), (-.86, .37, .25, .88), (-.3, .43, .17, .82), (.4, .42, .17, .82), (.86, .28, .24, .88), (1.2, .035, .46, 1.02)]
        with wichtig(k):
            for s in (1, -1):
                for t, (f0, y0, f1, y1, c) in enumerate(((.4, 0, .9, .45, HOB2), (.9, .45, 1., .84, HOB), (1., .84, 1.03, 1., T))): V = [(s * w * f, a + (b - a) * y, z) for z, w, a, b in Z for f, y in ((f0, y0), (f1, y1))]; F = [(2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1) for j in range(5)]; F = F if s < 0 else [f[::-1] for f in F]; faces(k, V + [(x * .95, y, z * .97) for x, y, z in V], F + [tuple(12 + i for i in f[::-1]) for f in F], [tint(c, .94 + .08 * (i % 2)) for i in range(5)] + [tint(HOB2, .8)] * 5, mt(c))
                [rohr(k, M_GOLD, [(s * .415, .6, z, .075, .075), (s * .45, .6, z, .075, .075)], q(10, 7), 1, up=(0, 1, 0)) for z in q((-.5, -.05, .4), (-.3, .3))]; [kugel(k, HIM, (s * .445, .6, z), (.014, .05, .05), 7) for z in q((-.5, -.05, .4), (-.3, .3))]
            for c, a, f in ((HOB2, 2, .4), (LD3, 2, .88)): V = [(s * w * f, y0 + (.0 if f < .5 else .18), z) for s in (1, -1) for z, w, y0, b in (Z if s > 0 else Z[::-1])]; faces(k, V, [tuple(range(12))[::-1] if f > .5 else tuple(range(12))], [rgb(c)])
            V = [(-.25, .42, -1.02), (.25, .42, -1.02), (.25, .92, -1.02), (-.25, .92, -1.02)]; faces(k, V + V, [(3, 2, 1, 0), (4, 5, 6, 7)], [rgb(HOB2)] * 2); rohr(k, M_GOLD, [(0, .8, 1.14, .05, .05), (0, 1.0, 1.24, .06, .06), (0, 1.08, 1.3, .01, .01)], 7, 1)
            [rohr(k, SEIL, [(s * .4, .86, z, .012, .012), (s * .14, 2.02, z * 1.1, .012, .012)], 4, 1) for s in (1, -1) for z in (-.8, 0, .6)]; [rohr(k, M_GOLD, [(0, .8 + S_(w) * .15, .62 + C_(w) * .0, .012, .012) if False else (S_(w) * .13, .92 + C_(w) * .13, .66, .012, .012) for w in [i * TAU / q(10, 6) for i in range(q(10, 6) + 1)]], 5, 1, ends=(False, False))]; q(1, 0) and [rohr(k, M_GOLD, [(-S_(a) * .16, .92 - C_(a) * .16, .66, .008, .008), (S_(a) * .16, .92 + C_(a) * .16, .66, .008, .008)], 4, 1) for a in (0, 1.05, 2.1)]
            for z in q((-.45, -.15, .15), (-.3, .1)): dreh(k, [GRA, GRA, M_GOLD, GRA], [(0, -.14), (.07, -.08), (.075, 0), (.05, .07), (.03, .12)], q(10, 7), p=(0, .12, z), r=(PI / 2, 0, 0)) if False else dreh(k, [GRA, M_GOLD, GRA], [(0, -.13), (.07, -.05), (.072, .03), (.03, .12)], q(10, 7), p=(0, .14, z))
        leute(k, (0, .62, .28), 0, flieger(k, T, LD, HAUT, None), 'armbrust', None, None, .92, c=T, auf=LAMM, haut=HAUT, hand=LD2, schiene=None); leute(k, (.02, .58, -.5), 2.4, flieger(k, LD3, T, HAUT2, 'voll'), 'wurf', lambda k, H: fluegelbombe(k, H, .05), None, .92, c=LD3, auf=LAMM, haut=HAUT2, hand=LD2, schiene=None)
    with k.part('bag', (0, 2.2, 0)), k.at((0, -2.2, 0)):
        P = lambda j, a: (-S_(a) * R[j][1], CY + C_(a) * R[j][1], R[j][0]); m = len(R) - 1; bahnen(k, P, N, m, lambda i, j: M_KUPFER if j == m - 1 or j == 0 else T if (i // q(2, 1)) % 4 in (0, 3) or False else WE)
        with wichtig(k):
            for z, r in q(((-1.4, .86), (-.7, 1.12), (0, 1.19), (.7, 1.15), (1.4, .96)), ((-1.2, .93), (0, 1.19), (1.1, 1.06))): bahnen(k, lambda j, a, z=z, r=r: (-S_(a) * (r + .022), CY + C_(a) * (r + .022), z + (-.04, .04)[j]), N, 1, lambda i, j: HOB)
            rohr(k, M_GOLD, [(0, CY, 2.38, .07, .07), (0, CY, 2.58, .02, .02)], 7, 1)
            for a in (PI / 2, -PI / 2, 0): d = lambda e, z: (S_(a) * e, CY + C_(a) * e, z); O = [d(.55, -1.45), d(1.0, -1.85), d(1.06, -2.3), d(.5, -2.4), d(.12, -2.2)]; o = (0, .03, 0) if a else (.03, 0, 0); V = O + [tuple(x + y for x, y in zip(p, o)) for p in O]; n_ = (Vector(O[1]) - Vector(O[0])).cross(Vector(O[2]) - Vector(O[0])).dot(Vector(o)); I = tuple(range(5)); faces(k, V, [I[::-1] if n_ > 0 else I, tuple(5 + i for i in (I if n_ > 0 else I[::-1]))], [tint(T, .9), rgb(T)], 't'); rohr(k, HOB, [(*d(.5, -1.42), .025, .025), (*d(1.02, -1.86), .018, .018)], 5, 1)
            for s in (1, -1):
                with k.at((s * 1.2, CY + .03, .35), s * PI / 2): dreh(k, M_GOLD, [(.46, 0), (.46, .035), (0, .045)], q(20, 12), r=(PI / 2, 0, 0)); dreh(k, T, [(.4, .035), (.4, .055), (0, .06)], q(20, 12), 't', r=(PI / 2, 0, 0)); 
                with k.at((s * 1.245, CY + .03, .35), s * PI / 2): z_fluegel(k, .34, WE)
def ballonkorb(k):
    """Ballon: Brenner fest, Weidenkorb mit Ballonfahrer, Tropfenhülle in Bahnen"""
    y0 = 1.75; W, D = .66, .54; N = q(24, 12); R = [(.45, 0), (.6, .2), (.98, .62), (1.34, 1.12), (1.485, 1.62), (1.4, 2.12), (1.08, 2.54), (.58, 2.82), (0, 2.92)] if q(1, 0) else [(.45, 0), (.94, .6), (1.4, 1.22), (1.485, 1.68), (1.3, 2.28), (.72, 2.76), (0, 2.92)]
    with wichtig(k): rohr(k, GRA, [(0, 1.36, 0, .1, .1), (0, 1.5, 0, .135, .135)], q(10, 7), 1); rohr(k, M_GOLD, [(0, 1.49, 0, .15, .15), (0, 1.54, 0, .14, .14)], q(10, 7), 1); dreh(k, 0xe08a20, [(.09, 1.53), (.11, 1.62), (.05, 1.75), (0, 1.86)], q(8, 6), 'g'); [rohr(k, GRA, [(S_(a) * .12, 1.42, C_(a) * .12, .016, .016), (S_(a) * .43, 1.77, C_(a) * .43, .016, .016)], 5, 1) for a in (PI / 4, PI * .75, -PI / 4, -PI * .75)]
    with k.part('basket', (0, y0, 0)), k.at((0, -y0, 0)):
        n = q(20, 12); E = lambda f, y, a: ((lambda s, c: (math.copysign(abs(s) ** .62, s) * W * f, y, math.copysign(abs(c) ** .62, c) * D * f))(S_(a), C_(a))); Y = [(0, .84), (.16, .9), (.24, .93), (.36, .96), (.44, .98), (.58, 1.)]
        bahnen(k, lambda j, a: E(Y[j][1], Y[j][0], a), n, 5, lambda i, j: T if j in (1, 3) else (0xb98a52, 0xc79a62)[i % 2] if True else 0)
        with wichtig(k):
            bahnen(k, lambda j, a: E((1., .86)[j], (.58, .1)[j], a), n, 1, lambda i, j: 0x9a7244); faces(k, [E(.86, .1, i / n * TAU) for i in range(n)], [tuple(range(n))], [rgb(LD3)]); faces(k, [E(.84, .0, i / n * TAU) for i in range(n)], [tuple(reversed(range(n)))], [rgb(HOB2)]); rohr(k, LD2, [(*E(1.0, .6, i / n * TAU), .035, .035) for i in range(n + 1)], 6, 1, up=(0, 1, 0), ends=(False, False))
            [rohr(k, SEIL, [(*E(.98, .6, a), .011, .011), (S_(a) * .46, y0 + .02, C_(a) * .46, .011, .011)], 4, 1) for a in [(i + .5) * TAU / 8 for i in range(8)]]; [rohr(k, CR, [(x, .5, z, .03, .03), (x * 1.03, .42, z, .065, .06), (x * 1.03, .28, z, .06, .055)], 7, 1) for x in (.7, -.7) for z in (.2, -.2)]
            with k.at((0, .33, D * .99)): dreh(k, M_GOLD, [(.19, 0), (.19, .02), (0, .025)], q(16, 10), r=(PI / 2, 0, 0))
            with k.at((0, .33, D * .99 + .0)): z_fluegel(k, .15, 0x2f4a63)
        leute(k, (-.02, .38, -.16), 0, flieger(k, T, LD, HAUT, 'voll', True), 'wurf', None, None, .95, c=T, auf=LAMM, haut=HAUT, hand=LD2, schiene=None); [rohr(k, LD, [(.34, .1, -.24, .12, .1), (.34, .3, -.24, .12, .1)], 6, 1), rohr(k, M_KUPFER, [(.33, .58, .4, .03, .03), (.35, .74, .58, .045, .045)], 7, 1)]
    with k.part('bag', (0, y0, 0)):
        bahnen(k, lambda j, a: (S_(a) * R[j][0], R[j][1], C_(a) * R[j][0]), N, len(R) - 1, lambda i, j: M_KUPFER if j == len(R) - 2 else T if ((i // q(2, 1)) % 2 == 0) != (j == q(4, 3)) else WE)
        with wichtig(k):
            bahnen(k, lambda j, a: (S_(a) * (.58, .44)[j], (.18, .0)[j], C_(a) * (.58, .44)[j]), N, 1, lambda i, j: tint(SAN, .8) if False else SAN); [bahnen(k, lambda j, a, y=y, r=r: (S_(a) * (r + .015), y + (-.03, .03)[j], C_(a) * (r + .015)), N, 1, lambda i, j: M_GOLD) for y, r in q(((1.12, 1.34), (2.12, 1.4)), ((1.22, 1.4), (2.28, 1.3)))]; rohr(k, HOB2, [(0, -.05, 0, .47, .47), (0, .02, 0, .47, .47)], N, 1, ends=(False, False)); rohr(k, M_GOLD, [(0, 2.84, 0, .16, .16), (0, 2.92, 0, .1, .1)], q(10, 7), 1)
FIG = {n: mager(f) for n, f in volk(('u_f51', 'u_sp51a_v51'), u_f51=luftschiff, u_sp51a_v51=ballonkorb, u_sp51b_v51=springer, u_sp51b_v51_1=fallschirmspringer, u_spear_f51=bodenwache, u_spear_f51_1=lambda k: bodenwache(k, 1), u_sword_f51=entermann, u_sword_f51_1=lambda k: entermann(k, 1), u_archer_f51=himmelsbogner, u_archer_f51_1=lambda k: himmelsbogner(k, 1), u_xbow_v51=federarmbrust, u_musk_v51=decksmusketier, u_skirm_v51=ausguckschuetze, u_gren_v51=bombenwerfer, u_gunner_f51=buechsenmeister, u_guard_v51=admiralsgarde, u_rep_f51=bordschuetze, u_keg_f51=sprengbote, u_worker_f51=takler, u_worker_f51_1=lambda k: takler(k, 1),
    u_rider_f51=bodenreiter, u_rider_f51_1=lambda k: bodenreiter(k, 1), u_knight_f51=fluegelritter, u_scout_f51=kundschafter, u_drag_f51=luftdragoner, u_cuir_v51=kuerassier, u_banner_f51=standartentraeger, u_healer_f51=schiffsarzt).items()}
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(51, FIG)
