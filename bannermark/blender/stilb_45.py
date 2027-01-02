# Neuer Bildstil, Gebäude der Pestärzte (Volk 45): schiefe, enge Gassenhäuser aus schwarzem Fachwerk und fahlem Putz, geknickte Hutdächer, Schnabelmasken mit grünen Augengläsern, Destillen mit grünem Sud, Glashäuser, Kräuterbeete, Laternen
#   Blender -b --factory-startup --python bannermark/blender/stilb_45.py [-- nur=hall_2_45,fhome*]      danach: node bannermark/tools/pack.mjs sb45
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilextra_besondere import *
PU, PU2, PU3 = 0xc6cab0, 0xaeb496, 0xd8d8be; BA, BA2 = 0x2c2530, 0x463a44; ST, ST2, ST3 = 0x7c8078, 0x969a8e, 0x666a64; S3 = (ST, ST2, ST3); LEDM, LEDM2 = 0x8a5a3c, 0x5f3c28; MES, KUP, KUP2 = 0xd0a040, 0xc07a44, 0x8f5632; SUD, SUD2 = 0x35a026, 0x3f9a2e; GELB = 0xe6c23c; HOF = 0x9a9480; ERDE = 0x4a3a2c; DUNKEL = 0x1c181e; BACKS = 0x74605a
D_DU = Deck('schindel', [0x586460, 0x4b5654, 0x68746e], br=.36, la=.35, hell=(.85, 1.15), unter=0x1f2222); D_VIO = D_DU.neu(c=[0x5d4a72, 0x4f3e62, 0x6b5782], unter=0x2a2036); D_KUP = Deck('schindel', [0x5d9a86, 0x4f8a78, 0x6eab96], br=.38, la=.38, hell=(.88, 1.12), unter=0x2a4a42); D_HO = Deck('schindel', [0x6a5648, 0x5a483c, 0x7a6454], br=.34, la=.34, unter=0x2c221c); D_PT = DT.neu(br=.36, la=.35); D_RI = D_STROH.neu(c=[0x8f8660, 0x7f7652, 0xa0966c])
# ---------- Bauteile ----------
def hutdach(k, p, r, h, D=D_DU, n=4, knick=(.3, 0), krempe=.34, rand=BA, band=None, spitze=MES):
    """Geknicktes Hutdach: breite Krempe, schlanke Spitze, die zur Seite fällt. r = halbe Breite des Unterbaus, knick = Versatz der Spitze (x, z)"""
    with k.at(p):
        tw = math.tan(PI / n); R = lambda f: r * (.62 * f ** .9 + .42 * f ** 3) + krempe * max(0, (f - .62) / .38) ** 1.3; Y = lambda f: h * ((1 - f) ** 1.35) - .05 * f; B = lambda f: max(0., 1 - f * 1.35) ** 1.6
        for s in range(n):
            a = s * TAU / n; ox, oz = knick[0] * C_(a) - knick[1] * S_(a), knick[0] * S_(a) + knick[1] * C_(a)
            with k.at((0, 0, 0), a):
                decken(k, lambda x, f: (x + ox * B(f), Y(f), R(f) + oz * B(f)), lambda f: max(.006, tw * R(f)), D, .015)
                if rand is not None: G = [(-tw * R(f) + ox * B(f), Y(f) + .03, R(f) + oz * B(f)) for f in (.02, .2, .45, .75, 1.)]; [k.beam(rand, u, v, .06, .07, 0) for u, v in zip(G, G[1:])]
        t = (knick[0] * 1.0, h, knick[1]); spitze and (k.ball(spitze, (t[0], h + .02, t[2]), .07, 1), k.cone(spitze, (t[0], h + .05, t[2]), .03, .22, 5))
        if band is not None: q = .8; f = .5; [flach(k, band, (S_(a) * (R(f) + .05) + knick[0] * B(f), Y(f) - .04, C_(a) * (R(f) + .05) + knick[1] * B(f)), 2 * tw * R(f), .16, a, m=mt(band)) for a in [s * TAU / n for s in range(n)]]
    return p[1] + h
def maske(k, p, s=.5, ry=0, hut=True, c=LEDM, neig=-.34):
    """Große Schnabelmaske: Lederkopf, Messingringe, grün leuchtende Gläser, gebogener Schnabel, schwarze Krempe"""
    with k.at(p, ry, s, neig):
        k.ball(c, (0, 0, -.02), (.47, .52, .26), 2); k.beam(LEDM2, (0, .46, .14), (0, -.44, .12), .07, .12, 0)
        P = [(0, .0, .1), (0, -.08, .48), (0, -.3, .86), (0, -.66, 1.06)]; q = (.25, .19, .115, .015); [k.rod(tint(c, 1.08 - .06 * i), a, b, q[i], 8, q[i + 1] / q[i]) for i, (a, b) in enumerate(zip(P, P[1:]))]; k.cyl(MES, (0, -.07, .36), .225, .07, 8, 1, (PI / 2 + .25, 0, 0))
        for e in (1, -1): dreh(k, [MES, tint(MES, 1.15), BA], [(.21, -.03), (.215, .07), (.155, .09), (.145, .05)], 10, p=(e * .25, .15, .17), r=(PI / 2, e * .3, 0)); dreh(k, SUD, [(.155, .065), (0, .12)], 10, 'g', p=(e * .25, .15, .17), r=(PI / 2, e * .3, 0)); k.rod(LEDM2, (e * .4, .1, .05), (e * .42, -.1, -.14), .05, 4)
        if hut: dreh(k, [0x26222a, BA, T, 0x26222a, 0x322c36], [(.66, .42), (.63, .48), (.36, .49), (.35, .62), (.3, .92), (0, .95)], 12, p=(0, 0, -.1)); dreh(k, T, [(.375, .49), (.365, .64)], 12, 't', p=(0, 0, -.1))
def schild45(k, p, ry=0, z=z_maske, s=.2):
    """Hängendes Ladenschild an eisernem Arm, beidseitig; p = an der Wand"""
    with k.at(p, ry):
        k.beam(BA, (0, 0, 0), (0, .02, .5), .035, .04, 0); k.beam(BA, (0, -.2, 0), (0, 0, .3), .025, .025, 0); k.cyl(tint(T, 1), (0, -.06 - s, .32), s, .05, 10, 1, (0, 0, PI / 2), m='t')
        for q in (PI / 2, -PI / 2):
            with k.at((S_(q) * .03 - (0), -.06 - s, .32), q): z(k, s * .8)
def kolben(k, p, s=.3, c=SUD, hals=True, staender=False):
    """Glaskolben mit leuchtendem Sud"""
    with k.at(p, 0, s):
        if staender: [k.rod(BA, (S_(a) * .6, 0, C_(a) * .6), (S_(a) * .3, .5, C_(a) * .3), .05, 4) for a in (0, TAU / 3, -TAU / 3)]
        y = .45 if staender else 0; dreh(k, c, [(.0, y), (.34, y + .05), (.5, y + .35), (.48, y + .5)], 9, 'g'); dreh(k, [0xbcd4a4, 0xa8c48e, 0xcfe4b8], [(.48, y + .5), (.36, y + .8), (.13, y + .98), (.12, y + 1.3), (.18, y + 1.34), (0, y + 1.34)], 9)
def destille(k, p, s=1., ry=0, rauch=False, feuer=True, vorlage=True):
    """Kupferne Destille auf gemauertem Ofen, Schwanenhals zu einem Kolben mit grünem Sud"""
    with k.at(p, ry, s):
        k.cyl(ST, (0, 0, 0), .4, .42, 10, .95); k.cyl(ST2, (0, .4, 0), .42, .06, 10); flach(k, DUNKEL, (0, .06, .405), .3, .26); flach(k, 0xff9a3a, (0, .07, .412), .22, .16, m='g')
        dreh(k, [KUP2, KUP, KUP, tint(KUP, 1.15), KUP, MES, KUP], [(.3, .44), (.38, .6), (.36, .8), (.22, .96), (.13, 1.04), (.16, 1.08), (.15, 1.14), (.0, 1.32)], 12); zug(k, KUP, [(0, 1.2, 0), (.24, 1.36, .02), (.5, 1.22, .05), (.68, .78, .08)], .075, 6, zu=.5); [knauf(k, MES, (S_(a) * .37, .72, C_(a) * .37), .03) for a in (-.9, 0, .9)]
        if vorlage: k.cyl(EICHE3, (.7, 0, .08), .2, .3, 8); kolben(k, (.7, .3, .08), .42)
    if feuer: k.mark('fire', (p[0] + S_(ry) * .42 * s, p[1] + .1, p[2] + C_(ry) * .42 * s))
    if rauch: k.mark('smoke', (p[0], p[1] + 1.34 * s, p[2]))
def lat45(k, p, h=1.15, ry=0, c=0xffc25a):
    """Krumme Straßenlaterne"""
    with k.at(p, ry): zug(k, BA, [(0, 0, 0), (.03, h * .5, 0), (-.02, h * .9, .02), (.1, h * 1.02, .06), (.24, h * .96, .1)], .035, 5); k.cyl(BA, (0, 0, 0), .09, .1, 6, .6); k.cone(BA, (.24, h * .84, .1), .12, .12, 4, ph=PI / 4); k.cyl(c, (.24, h * .66, .1), .055, .18, 4, 1.35, m='g', ph=PI / 4); k.box(BA, (.24, h * .64, .1), (.12, .03, .12), b=0)
def kraeuter(k, p, w=.9, d=.5, ry=0, n=5, m=2, hoch=.12, c=None):
    """Kräuterbeet: Lavendel, Salbei, Johanniskraut, Fingerhut in Reihen"""
    with k.at(p, ry):
        k.box(BA2, (0, 0, 0), (w, hoch, d), b=0); flach_oben_r(k, ERDE, hoch + .005, w - .08, d - .08)
        for j in range(m):
            art = k.pick((0, 1, 2, 3))
            for i in range(n):
                x, z = (-.5 + (i + .5) / n) * (w - .1), (-.5 + (j + .5) / m) * (d - .1); k.cone(k.pick((0x6f9a58, 0x5a8a50, 0x86a86a)), (x, hoch, z), .09, k.R(.14, .2), 5)
                if art == 0: k.cone(0x8a68c0, (x, hoch + .1, z), .04, .18, 4)
                elif art == 1: knauf(k, 0xa8bc92, (x, hoch + .16, z), .06)
                elif art == 2: knauf(k, GELB, (x, hoch + .2, z), .035)
                else: k.cone(0xc06a92, (x, hoch + .08, z), .045, .24, 4)
def trocken(k, p, w=.9, ry=0, h=.9, n=4):
    """Gestell mit hängenden Kräuterbündeln"""
    with k.at(p, ry):
        [k.beam(BA2, (e * w / 2 + q * .1, 0, q * .16), (e * w / 2, h, 0), .045, .045, 0) for e in (1, -1) for q in (1, -1)]; k.beam(BA2, (-w / 2 - .08, h, 0), (w / 2 + .08, h, 0), .05, .05, 0)
        for i in range(n): x = (-.5 + (i + .5) / n) * w; k.cone(k.pick((0x6f9a58, 0x8a68b0, 0xa89a50, 0x5a7a48)), (x, h - .04, 0), .1, .36, 5, (PI, 0, 0)); k.cyl(ROPE, (x, h - .1, 0), .045, .05, 5)
def glashaus(k, p, w=1.2, d=.9, h=.6, dh=.45, ry=0, rc=0x4f7d70, oben=None):
    """Gläsernes Kräuterhaus: gemauerter Fuß, Kupferrippen, grün schimmernde Scheiben"""
    G = (0xa4c874, 0xb4d684, 0x9abc70, 0xc8e898)
    with k.at(p, ry):
        k.box(ST, (0, 0, 0), (w + .08, .24, d + .08), b=.01); y0 = .24
        for L, t, a in ((w, d, 0), (d, w, PI / 2), (w, d, PI), (d, w, -PI / 2)):
            with k.at((0, y0, 0), a):
                n = max(2, round(L / .3))
                for i in range(n): x = -L / 2 + L * (i + .5) / n; lit = k.R() < .3; flach(k, SUD2 if lit else k.pick(G), (x, .0, t / 2), L / n, h, m='g' if lit else 'v'); [flach(k, k.pick((0x4f7f3e, 0x69984c)), (x, 0, t / 2 + .004), L / n * .7, k.R(.15, .4) * h, 0) for _ in (0,)]
                [leiste(k, rc, (-L / 2 + L * i / n, 0, t / 2), (-L / 2 + L * i / n, h, t / 2), .05, .035) for i in range(n + 1)]; leiste(k, rc, (-L / 2, h, t / 2), (L / 2, h, t / 2), .08, .05)
        y = y0 + h; n = max(2, round(w / .3))
        for e in (1, -1):
            for i in range(n): x0, x1 = -w / 2 + w * i / n, -w / 2 + w * (i + 1) / n; faces(k, [(x0, y, e * d / 2), (x1, y, e * d / 2), (x1, y + dh, 0), (x0, y + dh, 0)], [(0, 1, 2, 3) if e > 0 else (3, 2, 1, 0)], [rgb(k.pick(G))])
            [k.beam(rc, (-w / 2 + w * i / n, y, e * d / 2), (-w / 2 + w * i / n, y + dh, 0), .045, .045, 0) for i in range(n + 1)]
        for e in (1, -1): V = [(e * w / 2, y, d / 2), (e * w / 2, y, -d / 2), (e * w / 2, y + dh, 0)]; faces(k, V, [(0, 1, 2) if e > 0 else (2, 1, 0)], [rgb(G[2])])
        k.beam(rc, (-w / 2 - .05, y + dh, 0), (w / 2 + .05, y + dh, 0), .07, .07, 0)
    return p[1] + y + dh
def fen45(k, p, w=.3, h=.42, ry=0, laden=True, c=0xffd27a):
    """Schmales Bleiglasfenster mit Rautenstäben, ein schiefer Laden"""
    with k.at(p, ry):
        flach(k, c, (0, 0, .02), w, h, m='g'); [flach(k, BA, (x, 0, .03), .022, h) for x in (-w / 6, w / 6)]; [flach(k, BA, (0, h * q, .03), w, .022) for q in (.33, .66)]; [rel(k, BA, (e * (w / 2 + .03), -.04, 0), .07, h + .08, .06, b=.01, ton=0) for e in (1, -1)]; rel(k, BA, (0, h, 0), w + .18, .08, .09, b=.01, ton=0); rel(k, BA2, (0, -.1, 0), w + .2, .08, .11, b=.01, ton=0)
        if laden:
            with k.at((w / 2 + .07, 0, .03), -.35, 1, 0, .05): rel(k, 0x4c6a58, (.1, -.03, 0), .18, h + .03, .035, b=.01)
def rundaug(k, p, r=.17, ry=0, c=0xffd27a):
    """Rundes Giebelfenster wie ein Augenglas"""
    with k.at(p, ry): dreh(k, [BA, BA2], [(r * 1.3, 0), (r * 1.25, .06), (r, .05)], 10, r=(PI / 2, 0, 0)); scheibe_(k, c, (0, 0, .025), r, 0, 10, 'g'); [flach(k, BA, (0, -r, .034), .025, 2 * r, 0, rz=0), flach(k, BA, (-r, 0, .034), .025, 2 * r, rz=-PI / 2)]
def tuer45(k, p, w=.5, h=.86, ry=0, c=0x3f5a4c): tuer(k, p, w, h, ry, c, True, True, (ST2, ST), BA)
def wand45(k, p, w, h, d): wand_fach(k, p, w, h, d, PU, BA, True, .5)
def stein45(k, p, w, h, d): wand_stein(k, p, w, h, d, ST, (ST2, ST2, ST3), ST2)
def gasse(k, p, w, d, H=(.8, .7), dh=1.3, sx=0., sz=0., ry=0, D=D_DU, tx=0., fen=(1, 2, 2), stein=True, vor=.11, c=PU, over=.13, auge=True, extra=None, tuer_=True, sag=.05, seiten=True, laden=True):
    """Gassenhaus: Giebel zur Straße, jede Lage kragt vor, das Ganze lehnt sich um sx, sz. extra(k, y, w, d) setzt Zier im schiefen Maß; y = Traufe. Gibt die Firsthöhe zurück"""
    with schraeg(k, p, sx, sz, ry):
        stein and sockel(k, w + .08, d + .08, .2, c=(ST, ST2, ST3, ST)); y = 0
        for i, h in enumerate(H):
            (stein45 if i == 0 and stein and len(H) > 1 else lambda k, p, w, h, d: wand_fach(k, p, w, h, d, c, BA, i > 0, .46))(k, (0, y, 0), w, h + .02, d)
            n = fen[i]
            if i == 0 and tuer_: tuer45(k, (tx, .0, d / 2), .46, min(.8, h - .06)); [fen45(k, (x, y + h * .36, d / 2), .26, h * .4, laden=False) for x in ([-w * .3 if tx > 0 else w * .3] if n else [])]
            else: [fen45(k, (w * ((q + .5) / n - .5) * .86, y + h * .26, d / 2), min(.3, w / n * .5), h * .52, laden=laden and q == n - 1) for q in range(n)]
            if seiten and i: [fen45(k, (e * w / 2, y + h * .26, 0), .28, h * .5, e * PI / 2, False) for e in (1, -1)]
            elif seiten: fen45(k, (w / 2, y + h * .36, 0), .28, h * .38, PI / 2, False)
            y += h
            if i < len(H) - 1: [k.beam(BA, (x, y - .22, d / 2), (x, y - .02, d / 2 + vor + .02), .07, .07, 0) for x in (-w / 2 + .05, w / 2 - .05)]; w += vor; d += vor * 1.6; k.box(BA, (0, y - .03, 0), (w + .03, .07, d + .03), b=0)
        f = y + dach(k, (0, y, 0), d, w, dh, PI / 2, over, .15, sag=sag, kurve=1.15, deck=D, giebel=c, fach=True, rand=BA, first=BA, rc=BA); auge and rundaug(k, (0, y + dh * .3, d / 2 + .02), .13); extra and extra(k, y, w, d)
    return p[1] + f
def schlot45(k, p, h=.9, w=.24): schornstein(k, p, h, w, BACKS, ST2, True, 1)
def hutturm(k, p, w=.9, H=(1.3, .7), dh=1.5, D=D_PT, knick=(.34, .05), sx=0., sz=0., band=None, rund=False, fen=True):
    """Turm mit Fachwerkstube und geknicktem Hutdach"""
    with schraeg(k, p, sx, sz):
        sockel(k, w + .1, w + .1, .24, c=(ST, ST2, ST3, ST)); stein45(k, (0, 0, 0), w, H[0], w); v = w + .2; k.box(BA, (0, H[0] - .05, 0), (v + .04, .1, v + .04), b=0); [k.beam(BA, (x * w / 2, H[0] - .3, z * w / 2), (x * (v / 2), H[0] - .02, z * (v / 2)), .08, .08, 0) for x in (1, -1) for z in (1, -1)]; wand_fach(k, (0, H[0] + .03, 0), v, H[1], v, PU, BA, False, .55)
        if fen: [fen45(k, (S_(a) * v / 2, H[0] + .03 + H[1] * .25, C_(a) * v / 2), .28, H[1] * .5, a, False) for a in (0, PI / 2, -PI / 2, PI)]
        hutdach(k, (0, H[0] + H[1] + .03, 0), v / 2, dh, D, 4, knick, .26)
    return p[1] + sum(H) + dh
def fass45(k, P): [fass(k, p, s, BA2, KUP) for p, s in P]
def gelbfahne(k, p, h=1.3, ry=0):
    """Gelbe Warnflagge am Stab"""
    with k.at(p, ry): k.rod(BA2, (0, 0, 0), (.03, h, 0), .025, 5); V = [(.04, h - .02, 0), (.24, h - .06, .04), (.44, h - .0, -.02), (.42, h - .28, .0), (.24, h - .32, .05), (.04, h - .28, .01)]; faces(k, V, [(5, 4, 1, 0), (4, 3, 2, 1)], [tint(GELB, 1), tint(GELB, .9)]); faces(k, V, [(0, 1, 4, 5), (1, 2, 3, 4)], [tint(GELB, .8)] * 2)
def grund(k, c=HOF): platz(k, (0, 0, .02), 2.8, 2.78, c)
def pf45(k, p, w, d): pflaster(k, p, w, d, (ST2, 0x8a8e84, 0xa6a898), .36)
def flagge45(k, p, h=1.25): fahne(k, p, h, .44, .28, BA2)
# ---------- Bauart ----------
def dach45(k, A, p, w, d, h, rang, ry, over, seite): return dach(k, p, w, d, h * 1.18, ry, over * .8, seite * .8, sag=.07, kurve=1.18, deck=A.deck[rang], giebel=PU, fach=True, rand=BA, first=BA, rc=BA)
A = Art(wand=stein45, wand2=wand45, deck=[D_PT, D_DU, D_HO], form=dach45, turm=lambda k, A, p, r, h, rang, n: hutdach(k, p, r - .14, h * 1.25, A.deck[rang], 4, (.26, .04), .24), sockel=lambda k, w, d, h, p=(0, 0): sockel(k, w, d, h, p=p, c=(ST, ST2, ST3, ST)), tuer=tuer45, fenster=fen45, pfosten=lambda k, p, h: saeule(k, p, h, .075, 'holz', BA), steil=1.05, zaun=lambda k, a, b: zaun(k, a, b, .4, BA, BA2), rauch=lambda k, p, h: schlot45(k, p, h), boden=S3, holz=BA, stein=S3, platz=HOF, zeichen=z_maske, hof=HOF_NORD, baum='laub', tordach='walm')
# ---------- Wohnhäuser ----------
def h00(k):      # Kräuterfrau: kleines schiefes Giebelhaus, Trockengestell, Beete
    grund(k); gasse(k, (-.45, 0, -.45), 1.25, 1.35, (.72,), 1.15, .07, 0, D=D_HO, tx=-.18, extra=lambda k, y, w, d: (schlot45(k, (.3, y + .5, -.35), .7), schild45(k, (.5, y - .05, d / 2), 0, z_kolben, .15)))
    trocken(k, (.9, 0, -.55), .95, PI / 2 - .2, .95, 4); kraeuter(k, (.85, 0, .55), .85, .62, 0, 4, 3); kraeuter(k, (-.1, 0, 1.15), .8, .36, 0, 4, 1); korb(k, (-1.1, 0, .7), .14, ware=(0x8a68b0, 0x6f9a58)); fass45(k, (((-1.22, 0, .1), .8),)); lat45(k, (.38, 0, 1.25), .9); flagge45(k, (-1.15, 0, 1.15), 1.05); anker(k, 'laterne', (.25, 0, .6), .9); anker(k, 'schlot', (-.85, 1.1, -1.0), .9, .1)
def h00b(k):      # Hutkate: Achteck unter riesigem Hexenhut in Spielerfarbe
    grund(k); dreh(k, [ST, ST2, PU, PU2], [(.9, 0), (.88, .24), (.82, .26), (.8, .82)], 8, p=(-.2, 0, -.4)); [balken(k, (-.2 + S_(a) * .84, .1, -.4 + C_(a) * .84), (-.2 + S_(a) * .82, .84, -.4 + C_(a) * .82), .1, BA) for a in [i * TAU / 8 for i in range(8)]]; a8 = PI / 8; hutdach(k, (-.2, .8, -.4), .84, 1.42, D_PT, 8, (.42, .1), .2); tuer45(k, (-.2 + S_(a8) * .76, 0, -.4 + C_(a8) * .76), .44, .7, a8); fen45(k, (-.2 - S_(a8) * .76, .32, -.4 + C_(a8) * .76), .24, .3, -a8, False); fen45(k, (-.2 + S_(3 * a8) * .76, .32, -.4 + C_(3 * a8) * .76), .24, .3, 3 * a8, False); schlot45(k, (-.62, 1.0, -.75), .8, .2)
    destille(k, (.85, 0, .55), .62, -.3, feuer=False); kraeuter(k, (-.75, 0, 1.05), .9, .42, .1, 4, 2); lat45(k, (.3, 0, 1.25), .9); kisten(k, ((1.2, 0, -.5), (1.15, 0, -.9, .26))); flagge45(k, (-1.25, 0, .55), 1.05); anker(k, 'laterne', (.55, 0, 1.15), .9); anker(k, 'schlot', (.4, .8, -1.1), .8, .1)
def h00c(k):      # Zwei schmale Buden lehnen aneinander, Leine dazwischen
    grund(k); gasse(k, (-.72, 0, -.5), .95, 1.3, (.66,), .84, .1, 0, D=D_DU, tx=-.15, fen=(0,), extra=lambda k, y, w, d: schlot45(k, (-.22, y + .3, -.4), .52, .2)); gasse(k, (.62, 0, -.62), .88, 1.1, (.6,), .82, -.06, 0, D=D_HO, tx=.1, c=PU2, fen=(0,), auge=True)
    k.beam(ROPE, (-.15, .95, .28), (.9, .85, .0), .02, .02, 0); [flach(k, c, (x, .52, z), .2, .36, .2, m='t' if c == T else 'v') for x, z, c in ((.1, .2, WEISS), (.38, .13, T), (.66, .07, GELB))]; [flach(k, c, (x, .52, z), .2, .36, .2 + PI, m='t' if c == T else 'v') for x, z, c in ((.1, .195, WEISS), (.38, .125, T), (.66, .065, GELB))]; kraeuter(k, (.75, 0, .95), .95, .5, 0, 4, 2); karren(k, (-.75, 0, .95), 1.2, .6, 'kisten', BA2); lat45(k, (.05, 0, 1.2), .85); flagge45(k, (-1.28, 0, .5), 1.0); anker(k, 'laterne', (-.1, 0, .75), .9); anker(k, 'schlot', (.9, .9, -1.0), .8, .1)
def h10(k):      # Apotheke: vorkragendes Haus, Schaufenster mit Kolben, Glashaus an der Seite
    grund(k); gasse(k, (-.55, 0, -.5), 1.2, 1.36, (.78, .62), 1.1, .05, .0, tx=-.28, fen=(0, 2), extra=lambda k, y, w, d: (schlot45(k, (-.35, y + .5, -.45), .66), schild45(k, (-.62, y - .5, d / 2 - .08), 0, z_kolben, .17), maske(k, (0, y + .42, d / 2 + .08), .34, 0, False)), auge=False)
    with k.at((-.27, .1, .2)): k.box(BA, (0, .12, .08), (.46, .08, .22), b=0); flach(k, 0xd6f2a8, (0, .2, .02), .42, .4, m='g'); [kolben(k, (x, .2, .1), .15, c) for x, c in ((-.12, SUD), (.05, 0xe08a20), (.17, 0x8a5ad0))]; k.box(BA, (0, .6, .1), (.5, .05, .24), b=0)
    glashaus(k, (.82, 0, -.55), 1.0, 1.2, .5, .38, 0); kraeuter(k, (.8, 0, .7), .95, .5, 0, 4, 2); pf45(k, (-.55, 0, .85), 1.2, .8); lat45(k, (.15, 0, 1.2), 1.0); fass45(k, (((-1.25, 0, .55), .8),)); flagge45(k, (-1.2, 0, 1.2), 1.2); anker(k, 'laterne', (.15, 0, .55), .9); anker(k, 'schlot', (.3, 1.0, -1.15), 1.1, .1)
def h10b(k):      # Laternenmacher: Eckhaus mit Hutturm in Spielerfarbe, Laternen am Seil
    grund(k); gasse(k, (.42, 0, -.55), 1.3, 1.3, (.78, .62), 1.1, -.05, 0, tx=.1, fen=(1, 2), extra=lambda k, y, w, d: schlot45(k, (.38, y + .5, -.4), .85)); hutturm(k, (-.72, 0, -.5), .7, (1.15, .55), 1.15, D_PT, (-.12, .2), -.0)
    for x, z in ((-1.2, .75), (.1, .95)): k.rod(BA2, (x, 0, z), (x, 1.05, z), .03, 5)
    k.beam(ROPE, (-1.2, 1.02, .75), (.1, 1.02, .95), .02, .02, 0); [(k.cone(BA, (x, .84, .76 + (x + 1.2) * .15), .08, .09, 4), k.box(0xffc25a, (x, .7, .76 + (x + 1.2) * .15), (.09, .14, .09), b=0, m='g'), k.box(BA, (x, .67, .76 + (x + 1.2) * .15), (.11, .03, .11), b=0)) for x in (-.95, -.6, -.25)]; werkbank(k, (-.65, 0, 1.15), .7); kraeuter(k, (.85, 0, 1.05), .85, .42, 0, 4, 2); lat45(k, (1.2, 0, .5), 1.0); flagge45(k, (.38, 0, 1.25), 1.15); anker(k, 'laterne', (-.1, 0, .5), .9); anker(k, 'schlot', (1.0, 1.1, -1.1), 1.0, .1)
def h10c(k):      # Brennerei: breites Haus quer, große Destille unter Schleppdach
    grund(k); gasse(k, (-.7, 0, -.35), 1.05, 1.5, (.8, .5), 1.0, .06, 0, tx=0., fen=(0, 2), D=D_HO, extra=lambda k, y, w, d: schild45(k, (.5, y - .1, d / 2), 0, z_kolben, .15)); wand45(k, (.5, 0, -.9), 1.3, .85, .8); dach(k, (.5, .85, -.9), 1.3, .8, .7, 0, .16, .12, sag=.05, deck=D_DU, giebel=PU, rand=BA, first=BA, rc=BA); schlot45(k, (.95, 1.2, -.95), .95, .28)
    [k.beam(BA, (x, 0, .28), (x, .8, .28), .09, .09, 0) for x in (.0, 1.25)]; pultdach(k, (.62, 1.05, -.48), 1.45, .85, .24, 0, D_HO, .06); destille(k, (.45, 0, -.1), .74, .1, feuer=False); fass45(k, (((1.15, 0, .75), .9), ((.9, 0, .95), .8), ((1.05, .42, .82), .7))); kraeuter(k, (-.15, 0, 1.1), .95, .4, 0, 4, 2); lat45(k, (-1.25, 0, .7), .95); flagge45(k, (-.95, 0, 1.2), 1.15); anker(k, 'laterne', (.4, 0, .8), .9); anker(k, 'schlot', (.2, 1.0, -1.15), 1.1, .1)
def h20(k):      # Doppelhaus mit Gassenbrücke: zwei hohe Häuser neigen sich zueinander
    grund(k); gasse(k, (-.82, 0, -.45), .92, 1.35, (.8, .65, .6), 1.05, .05, 0, tx=-.05, fen=(0, 1, 1), seiten=False, extra=lambda k, y, w, d: schlot45(k, (-.3, y + .4, -.4), .85, .22)); gasse(k, (.82, 0, -.55), .86, 1.15, (.8, .6), .95, -.06, 0, tx=.05, fen=(0, 1), D=D_HO, c=PU3)
    wand_fach(k, (.03, 1.0, -.55), .9, .5, .5, PU2, BA, False, .45); dach(k, (.03, 1.5, -.55), .8, .5, .36, 0, .1, .02, sag=0, deck=D_DU, giebel=None, rand=None, first=BA); fen45(k, (.03, 1.1, -.3), .3, .28, 0, False); k.box(BA, (.03, .94, -.55), (.95, .08, .6), b=0); pf45(k, (.03, 0, .1), .8, 2.2); banner(k, (.03, .95, -.24), .32, .55, zeichen=z_maske, c2=MES); kraeuter(k, (.9, 0, .85), .8, .5, 0, 2, 1); flagge45(k, (.15, 0, 1.25), 1.2); anker(k, 'laterne', (-.3, 0, 1.2), .9); anker(k, 'schlot', (.5, 1.5, -1.0), 1.0, .1)
def h20b(k):      # Haus des Oberarztes: Hutturm in Spielerfarbe, Maske über der Tür
    grund(k); gasse(k, (.38, 0, -.5), 1.4, 1.45, (.85, .7), 1.35, -.03, .01, tx=.15, fen=(0, 1), auge=False, extra=lambda k, y, w, d: (maske(k, (0, y + .45, d / 2 + .1), .42), schlot45(k, (.45, y + .5, -.45), .95))); hutturm(k, (-.68, 0, -.45), .76, (1.35, .6), 1.4, D_PT, (-.14, .3), 0)
    kraeuter(k, (.95, 0, .95), .75, .45, 0, 3, 2); kraeuter(k, (-.85, 0, .85), .8, .4, 0, 2, 2); pf45(k, (.3, 0, .85), .5, 1.0); lat45(k, (-.2, 0, 1.2), 1.05); flagge45(k, (1.25, 0, .4), 1.2); anker(k, 'laterne', (.6, 0, 1.25), .95); anker(k, 'uhr', (-.8, .8, -.02), .2); anker(k, 'schlot', (1.0, 1.2, -1.15), 1.2, .1)
def h20c(k):      # Gelehrtenhaus: Glashaus auf dem Dach, Außentreppe
    grund(k); stein45(k, (-.05, 0, -.5), 1.9, .85, 1.4); sockel(k, 2.0, 1.5, .2, p=(-.05, -.5), c=(ST, ST2, ST3, ST)); k.box(BA, (-.05, .83, -.5), (2.2, .09, 1.7), b=0); wand_fach(k, (-.05, .9, -.5), 2.05, .65, 1.55, PU, BA, True, .5); k.box(BA, (-.05, 1.53, -.5), (2.2, .1, 1.7), b=0); glashaus(k, (-.3, 1.4, -.5), 1.3, 1.2, .45, .5); [fen45(k, (x, 1.08, .275), .3, .34, 0, x > .3) for x in (-.72, -.05, .62)]; tuer45(k, (-.35, 0, .2), .5, .74); fen45(k, (.4, .32, .2), .32, .34, 0, False); [fen45(k, (e * 1.025 - .05, 1.08, -.5), .3, .34, e * PI / 2, False) for e in (1, -1)]; zinnen(k, 2.1, 1.6, 1.62, (-.05, -.5), 'spitz', BA2, .12, .16, .3, .05); schlot45(k, (.75, 1.55, -.95), 1.0, .28); hutdach(k, (.72, 1.62, -.1), .24, .62, D_VIO, 4, (.14, 0), .1); schild45(k, (-.85, .8, .28), 0, z_kolben, .16)
    kraeuter(k, (.9, 0, .8), .8, .6, 0, 4, 3); kolben(k, (-1.0, 0, .75), .5, staender=True); banner(k, (.12, .95, .3), .32, .6, zeichen=z_maske, c2=MES); lat45(k, (.2, 0, 1.2), 1.05); flagge45(k, (-1.2, 0, 1.2), 1.2); pf45(k, (-.35, 0, .75), .6, .9); anker(k, 'laterne', (-.7, 0, 1.15), .95); anker(k, 'schlot', (.3, 1.55, -1.1), 1.1, .1)
# ---------- Haupthallen ----------
def hof45(k, w=5.7): platz(k, (0, 0, 0), w, 5.6, HOF, n=18)
def hall0(k):      # Altes Spital: Langhaus mit hohem Mittelgiebel und Maske, Kräutergarten, Destille
    hof45(k); sockel(k, 4.3, 1.9, .24, p=(-.1, -1.15), c=(ST, ST2, ST3, ST)); wand_fach(k, (-.1, 0, -1.15), 4.2, .95, 1.8, PU, BA, True, .6); dach(k, (-.1, .95, -1.15), 4.2, 1.8, 1.25, 0, .22, .18, sag=.09, deck=D_KUP, giebel=PU, rand=BA, first=BA, rc=BA); gasse(k, (-.1, 0, -.55), 1.5, 1.5, (1.05,), 1.35, 0, .03, D=D_PT, tx=0, fen=(0,), auge=False, extra=lambda k, y, w, d: (maske(k, (0, y + .42, d / 2 + .1), .5), schild45(k, (.66, y - .1, d / 2), 0, z_kolben, .17)))
    [fen45(k, (x - .1, .36, -.25), .32, .4) for x in (-1.7, -1.15, 1.15, 1.7)]; [schlot45(k, (x, 1.5, -1.5), 1.0, .3) for x in (-1.5, 1.3)]; destille(k, (2.0, 0, .3), 1.05, -.3, feuer=False); [kraeuter(k, (x, 0, z), 1.25, .62, 0, 6, 3) for x in (-1.55, 1.35) for z in (1.15, 2.1)]; pf45(k, (-.1, 0, 1.5), .8, 2.4); trocken(k, (-2.35, 0, .25), 1.0, PI / 2, 1.0, 4); brunnen(k, (-1.15, 0, .2), D_PT, .36, S3, True, BA); [lat45(k, (e * .62 - .1, 0, 2.5), 1.3, 0 if e > 0 else PI) for e in (1, -1)]; gelbfahne(k, (2.6, 0, 2.5), 1.4); [flagge45(k, (e * 1.0 - .1, 0, .75), 1.6) for e in (1, -1)]; [anker(k, 'laterne', (e * .55, 0, 1.0)) for e in (1, -1)]; anker(k, 'schlot', (.9, 1.3, -1.9), 1.6, .15)
def hall1(k):      # Ärztekollegium: drei Giebel, zwei Hüttürme, Glashaus
    hof45(k); gasse(k, (0, 0, -.95), 1.9, 2.4, (1.1, .85), 1.75, 0, .015, D=D_KUP, tx=0, fen=(0, 3), auge=False, extra=lambda k, y, w, d: (maske(k, (0, y + .6, d / 2 + .12), .62), schlot45(k, (.55, y + .7, -.7), 1.15, .32), schlot45(k, (-.55, y + .7, -.7), 1.0, .3)))
    for e in (1, -1): gasse(k, (e * 1.55, 0, -1.15), 1.25, 1.7, (.95, .6), 1.2, e * .02, 0, D=D_DU, tx=-e * .1, fen=(1, 2), c=PU3); hutturm(k, (e * 2.2, 0, -.1), .84, (1.4, .62), 1.5, D_PT, (e * .2, .2), 0)
    [fen45(k, (e * .72, .4, .27), .28, .42, 0, False) for e in (1, -1)]; glashaus(k, (-1.5, 0, 1.45), 1.5, 1.0, .55, .45); destille(k, (1.1, 0, 1.0), .95, .1, feuer=False); kraeuter(k, (1.7, 0, 1.95), 1.5, .8, 0, 7, 3); kraeuter(k, (-1.5, 0, 2.4), 1.5, .4, 0, 7, 1); pf45(k, (0, 0, 1.55), .9, 2.3); [lat45(k, (e * .62, 0, 2.5), 1.4, 0 if e > 0 else PI) for e in (1, -1)]; [flagge45(k, (e * .8, 0, .62), 1.7) for e in (1, -1)]; gelbfahne(k, (2.6, 0, 2.55), 1.4); [banner(k, (e * .55, 1.0, .28), .34, .8, zeichen=z_maske, c2=MES) for e in (1, -1)]; anker(k, 'uhr', (0, 1.2, .46), .24); [anker(k, 'laterne', (e * .6, 0, 1.2)) for e in (1, -1)]; anker(k, 'schlot', (.9, 1.8, -2.0), 1.9, .16)
def hall2(k):      # Große Hohe Schule der Ärzte: Riesenhut in Kupfergrün über dem Mittelbau, Seitenhäuser, Glasgang, Brauhof
    hof45(k, 5.85); stein45(k, (0, 0, -1.05), 2.5, 1.25, 2.3); sockel(k, 2.65, 2.45, .28, p=(0, -1.05), c=(ST, ST2, ST3, ST)); k.box(BA, (0, 1.22, -1.05), (2.8, .12, 2.6), b=0); wand_fach(k, (0, 1.3, -1.05), 2.66, .95, 2.46, PU, BA, True, .55); hutdach(k, (0, 2.22, -1.05), 1.33, 2.6, D_KUP, 4, (.62, .12), .34)
    [fen45(k, (x, 1.55, .19), .34, .5, 0, False) for x in (-.95, -.48, .48, .95)]; [fen45(k, (e * 1.34, 1.55, z), .32, .48, e * PI / 2, False) for e in (1, -1) for z in (-1.5, -.6)]; [fen45(k, (x, .45, .11), .3, .5, 0, False) for x in (-.9, .9)]
    gasse(k, (0, 0, .15), 1.2, .9, (1.3, .7), 1.15, 0, .03, D=D_PT, tx=0, fen=(0, 2), auge=False, seiten=False, extra=lambda k, y, w, d: maske(k, (0, y + .36, d / 2 + .1), .52)); schlot45(k, (-.95, 2.2, -1.9), 1.5, .36); schlot45(k, (.95, 2.2, -1.9), 1.3, .32)
    for e in (1, -1): gasse(k, (e * 2.05, 0, -1.35), 1.3, 1.9, (1.0, .7), 1.35, -e * .035, 0, D=D_DU, tx=e * .15, fen=(1, 2), c=PU3, extra=lambda k, y, w, d: e > 0 and schlot45(k, (.35, y + .6, -.5), .95, .26)); hutturm(k, (e * 2.24, 0, .35), .84, (1.55, .6), 1.6, D_PT, (e * .2, .25), 0)
    glashaus(k, (-1.55, 0, 1.55), 1.5, 1.0, .55, .45); destille(k, (1.5, 0, 1.25), 1.1, .0, feuer=False); kraeuter(k, (1.75, 0, 2.35), 1.6, .5, 0, 6, 2); kraeuter(k, (-1.55, 0, 2.45), 1.6, .4, 0, 7, 1); pf45(k, (0, 0, 1.75), 1.0, 2.0); [lat45(k, (e * .68, 0, 2.55), 1.45, 0 if e > 0 else PI) for e in (1, -1)]; [flagge45(k, (e * .82, 0, 1.0), 1.8) for e in (1, -1)]; gelbfahne(k, (2.7, 0, 2.6), 1.4); [banner(k, (e * 2.05, .95, -.32), .36, .7, zeichen=z_maske, c2=MES) for e in (1, -1)]; anker(k, 'uhr', (0, 1.5, .72), .24); [anker(k, 'laterne', (e * .6, 0, 1.5)) for e in (1, -1)]; anker(k, 'schlot', (1.25, 2.2, -2.1), 1.8, .16); anker(k, 'zier', (.62, 4.8, -.93), 1)
# ---------- Sonderbau: Großes Destillarium ----------
def uniq45(k):
    platz(k, (0, 0, 0), 4.35, 4.3, HOF, n=16); pf45(k, (0, 0, 1.3), 1.2, 1.7); c = (0, 0, -.45); R = 1.35; k.cyl(ST, c, R + .22, .16, 8, ph=PI / 8); k.cyl(ST2, (0, .14, -.45), R + .1, .08, 8, ph=PI / 8)
    for x, _, z, a in ringsum(8, R, c, PI / 8): k.beam(BA, (x, .2, z), (x, 1.5, z), .15, .15, 0); k.box(ST, (x, .1, z), (.26, .34, .26), (0, a, 0), b=.02)
    for x, _, z, a in ringsum(8, R * .924, c):
        with k.at((x, 0, z), a): k.box(BA, (0, 1.42, 0), (1.06, .12, .12), b=0); [k.beam(BA, (e * .5, 1.05, 0), (e * .2, 1.42, 0), .08, .08, 0) for e in (1, -1)]; abs(a) > .1 and a < TAU - .1 and (k.box(ST, (0, .2, 0), (.95, .36, .14), b=0), k.box(ST2, (0, .55, 0), (.99, .05, .2), b=0))
    RR = lambda f: .52 + (R + .28 - .52) * f ** .85; YY = lambda f: 1.48 + .85 * (1 - f) ** 1.2
    for s in range(8):
        with k.at(c, s * TAU / 8): decken(k, lambda x, f: (x, YY(f), RR(f)), lambda f: math.tan(PI / 8) * RR(f), D_PT); G = [(-math.tan(PI / 8) * RR(f), YY(f) + .03, RR(f)) for f in (0, .5, 1)]; [k.beam(BA, u, v, .07, .07, 0) for u, v in zip(G, G[1:])]
    with k.at(c):      # Riesendestille, der Helm ragt durch das Dach
        k.cyl(ST, (0, .2, 0), .72, .46, 12); [(flach(k, DUNKEL, (S_(a) * .74, .24, C_(a) * .74), .32, .3, a), flach(k, 0xff9a3a, (S_(a) * .75, .25, C_(a) * .75), .24, .2, a, 'g')) for a in (0, PI / 2, -PI / 2)]; dreh(k, [KUP2, KUP, tint(KUP, 1.1), KUP, MES, KUP, tint(KUP, 1.12), KUP, KUP2], [(.55, .64), (.72, .9), (.7, 1.3), (.5, 1.75), (.4, 2.0), (.46, 2.05), (.44, 2.2), (.56, 2.45), (.4, 2.85), (.0, 3.05)], 14); [knauf(k, MES, (S_(a) * .71, 1.12, C_(a) * .71), .04) for a in [i * TAU / 10 for i in range(10)]]
        P = [(.05, 2.9, 0), (.42, 3.15, .08), (.85, 3.0, .2), (1.25, 2.5, .5), (1.45, 1.9, .95), (1.5, 1.1, 1.35)]; zug(k, KUP, P, .15, 8, zu=.5); [k.cyl(MES, p, .17 - .018 * i, .07, 8, 1, (0, 0, 0)) for i, p in enumerate(P[1:4])]
    k.cyl(EICHE3, (1.5, 0, .9), .34, .5, 9); kolben(k, (1.5, .5, .9), .85)
    zug(k, KUP, [(-.5, 1.1, -.2), (-1.3, 1.25, .1), (-1.55, .9, .5), (-1.55, .7, .85)], .07, 6); k.cyl(EICHE3, (-1.55, 0, .85), .26, .32, 8); kolben(k, (-1.55, .32, .85), .6, 0xe08a20); schlot45(k, (-.75, 1.5, -1.25), 1.35, .34); schlot45(k, (.75, 1.5, -1.3), 1.1, .3); k.mark('smoke', (0, 3.05, -.45))
    kraeuter(k, (-1.35, 0, 1.75), 1.2, .6, 0, 6, 2); kraeuter(k, (1.35, 0, 1.8), 1.2, .55, 0, 6, 2); fass45(k, (((1.95, 0, -.6), 1.), ((1.9, 0, -1.0), .9), ((1.92, .48, -.8), .8))); kisten(k, ((-1.9, 0, -.6), (-1.85, 0, -1.05, .34))); maske(k, (0, 1.78, .98), .46); [lat45(k, (e * .68, 0, 1.95), 1.3, 0 if e > 0 else PI) for e in (1, -1)]; gelbfahne(k, (-2.0, 0, .2), 1.4); flagge45(k, (2.05, 0, .3), 1.5); [anker(k, 'laterne', (e * .6, 0, 1.25)) for e in (1, -1)]; anker(k, 'kessel', (-1.75, 0, -1.6), .8); anker(k, 'schlot', (1.5, .1, -1.5), 2.2, .15)
# ---------- Heilhäuser ----------
def temple0(k):      # Pesthaus: niedriger Krankensaal, offener Giebel, Räucherschale
    platz(k, (0, 0, 0), 4.35, 4.3, HOF, n=16); wand_fach(k, (0, 0, -1.05), 3.4, .85, 1.5, PU3, BA, True, .6); sockel(k, 3.5, 1.6, .22, p=(0, -1.05), c=(ST, ST2, ST3, ST)); dach(k, (0, .85, -1.05), 3.4, 1.5, 1.15, 0, .2, .18, sag=.08, deck=D_VIO, giebel=PU3, rand=BA, first=BA, rc=BA); gasse(k, (0, 0, -.55), 1.25, 1.35, (.95,), 1.2, 0, .03, D=D_VIO, tx=0, fen=(0,), auge=False, c=PU3, extra=lambda k, y, w, d: maske(k, (0, y + .36, d / 2 + .1), .42)); [fen45(k, (x, .32, -.3), .3, .38) for x in (-1.3, -.88, .88, 1.3)]; schlot45(k, (1.1, 1.3, -1.4), .9, .28); hutdach(k, (-1.1, 1.72, -1.05), .22, .8, D_PT, 4, (-.16, 0), .12); wand_fach(k, (-1.1, 1.3, -1.05), .42, .45, .42, PU, BA, False, .4)
    [kraeuter(k, (e * 1.3, 0, z), 1.35, .6, 0, 6, 3) for e in (1, -1) for z in (.85, 1.7)]; pf45(k, (0, 0, 1.15), .8, 1.9); kohlebecken(k, (-.75, 0, .35), .5, MES, True, True); k.fire.clear(); k.mark('fire', (-.75, .5, .35)); [flagge45(k, (e * .62, 0, 2.0), 1.4) for e in (1, -1)]; gelbfahne(k, (1.9, 0, .2), 1.3); trocken(k, (-2.0, 0, -.1), .8, PI / 2, .95, 3); [anker(k, 'laterne', (e * .5, 0, .9)) for e in (1, -1)]; anker(k, 'schlot', (.5, 1.2, -1.7), 1.4, .13)
def temple1(k):      # Hohes Heilhaus: violettes Hutdach, Flügel mit Laubengang, Glashaus
    platz(k, (0, 0, 0), 4.35, 4.3, HOF, n=16); stein45(k, (0, 0, -1.05), 1.55, 1.3, 1.55); k.box(BA, (0, 1.28, -1.05), (1.8, .1, 1.8), b=0); wand_fach(k, (0, 1.35, -1.05), 1.7, .65, 1.7, PU3, BA, False, .55); hutdach(k, (0, 1.98, -1.05), .85, 1.75, D_VIO, 4, (.44, .08), .28); [fen45(k, (x, 1.48, -.2), .28, .36, 0, False) for x in (-.45, .45)]; rundaug(k, (0, 1.66, -.19), .17, 0, SUD)
    for e in (1, -1):
        wand_fach(k, (e * 1.36, 0, -1.2), 1.35, .85, 1.3, PU3, BA, True, .6); dach(k, (e * 1.36, .85, -1.2), 1.3, 1.3, .95, 0, .16, .1, sag=.05, deck=D_DU, giebel=PU3, rand=BA, first=BA, rc=BA); [fen45(k, (e * x, .32, -.55), .28, .36, 0, False) for x in (1.1, 1.66)]; schlot45(k, (e * 1.6, 1.2, -1.5), .8, .26)
    gasse(k, (0, 0, -.15), .95, .7, (1.1,), .95, 0, .03, D=D_PT, tx=0, fen=(0,), auge=False, seiten=False, c=PU3, extra=lambda k, y, w, d: maske(k, (0, y + .3, d / 2 + .1), .38)); glashaus(k, (-1.4, 0, .5), 1.3, .8, .5, .4); destille(k, (1.15, 0, .35), .85, 0, feuer=False); [kraeuter(k, (e * 1.3, 0, 1.6), 1.35, .75, 0, 6, 3) for e in (1, -1)]; pf45(k, (0, 0, 1.25), .8, 1.7); [lat45(k, (e * .56, 0, 1.95), 1.25, 0 if e > 0 else PI) for e in (1, -1)]; flagge45(k, (-.62, 0, .62), 1.5); flagge45(k, (.62, 0, .62), 1.5); gelbfahne(k, (1.75, 0, 1.05), 1.3); [anker(k, 'laterne', (e * .5, 0, 1.3)) for e in (1, -1)]; anker(k, 'uhr', (0, .98, .22), .16); anker(k, 'schlot', (.8, 1.2, -1.9), 1.7, .14)
# ---------- Türme ----------
def tower0(k):      # Laternenwarte: schiefes Holzgerüst, Hutdach, große grüne Lampe
    platz(k, (0, 0, .02), 2.75, 2.75, HOF)
    with schraeg(k, (0, 0, -.1), .045):
        [k.beam(BA, (x * .62, 0, z * .62), (x * .42, 1.75, z * .42), .12, .12, 0) for x in (1, -1) for z in (1, -1)]
        for y, q in ((.55, .56), (1.2, .48)):
            for a in range(4):
                with k.at((0, 0, 0), a * PI / 2): k.beam(BA2, (-q, y, q), (q, y, q), .07, .07, 0); y < 1 and k.beam(BA2, (-q, y + .05, q), (q * .86, 1.2, .48), .06, .06, 0)
        k.box(BA2, (0, 1.72, 0), (1.25, .09, 1.25), b=0); wand_fach(k, (0, 1.8, 0), 1.0, .22, 1.0, PU, BA, False, .5); [k.beam(BA, (x * .46, 1.95, z * .46), (x * .46, 2.5, z * .46), .08, .08, 0) for x in (1, -1) for z in (1, -1)]; k.cyl(MES, (0, 1.98, 0), .15, .06, 8); dreh(k, SUD, [(.0, 2.02), (.16, 2.1), (.2, 2.25), (.1, 2.42), (0, 2.44)], 8, 'g'); hutdach(k, (0, 2.48, 0), .52, 1.25, D_PT, 4, (.34, .05), .24); leiter_(k, (0, 0, 1.0), (0, 1.75, .6), .3, None, BA2)
    kohlebecken(k, (-.95, 0, .75), .5, MES, True, False); k.mark('fire', (-.95, .5, .75)); kraeuter(k, (.9, 0, .9), .75, .5, 0, 4, 2); fass45(k, (((-.95, 0, -.85), .85),)); flagge45(k, (1.15, 0, -.6), 1.3); anker(k, 'laterne', (.5, 0, 1.2), .95); anker(k, 'schlot', (-1.1, 0, -.9), 1.6, .1)
def tower1(k):      # Lichtturm: schiefer Steinturm mit Glaslaterne und hohem Hut
    platz(k, (0, 0, .02), 2.75, 2.75, HOF)
    with schraeg(k, (0, 0, -.15), -.035):
        sockel(k, 1.45, 1.45, .3, c=(ST, ST2, ST3, ST)); wand_stein(k, (0, 0, 0), 1.3, 1.9, 1.3, ST, (ST2, ST2, ST3), ST2, 14, .06); k.box(BA, (0, 1.88, 0), (1.5, .1, 1.5), b=0); [k.beam(BA, (x * .58, 1.6, z * .58), (x * .72, 1.9, z * .72), .09, .09, 0) for x in (1, -1) for z in (1, -1)]; wand_fach(k, (0, 1.96, 0), 1.4, .55, 1.4, PU, BA, False, .5); [fen45(k, (S_(a) * .7, 2.07, C_(a) * .7), .3, .3, a, False) for a in (0, PI / 2, -PI / 2, PI)]; k.box(BA, (0, 2.5, 0), (1.56, .08, 1.56), b=0)
        for a in range(4):
            with k.at((0, 2.57, 0), a * PI / 2): [flach(k, SUD if i % 2 else 0xc9f2a0, (-.32 + i * .32, 0, .48), .32, .42, m='g') for i in range(3)]; [k.beam(BA, (x, 0, .49), (x, .44, .49), .05, .05, 0) for x in (-.48, -.16, .16, .48)]
        hutdach(k, (0, 2.98, 0), .52, 1.5, D_PT, 4, (-.4, .06), .28); tuer45(k, (0, 0, .65), .5, .85); fen45(k, (0, 1.2, .62), .24, .4, 0, False); maske(k, (0, 1.78, .78), .34); schlot45(k, (-.45, 2.3, -.72), .9, .2)
    kraeuter(k, (.95, 0, .95), .7, .5, 0, 4, 2); lat45(k, (-.85, 0, 1.1), 1.1); fass45(k, (((1.1, 0, -.4), .85),)); flagge45(k, (-1.2, 0, -.2), 1.4); anker(k, 'laterne', (.45, 0, 1.25), .95); anker(k, 'uhr', (-.1, 1.0, .5), .2); anker(k, 'schlot', (1.05, 0, -.95), 1.9, .1)
# ---------- Mauer, Tor, Burg ----------
def walls(k): mauer_a(k, h=.74, t=.44, c=ST, c2=(ST2, ST3, 0x8a8e84), ck=ST2, art='spitz', band=T, steine=5, zh=.24, bh=.17)
def pfosten45(k): k.ao = .6; k.aos = .5; k.box(tint(ST, .86), (0, 0, 0), (.66, .15, .66), b=.02); mauer(k, (0, .1, 0), .52, .78, .52, 6, ST, c2=(ST2, ST3), ce=ST2); k.box(BA, (0, .86, 0), (.62, .08, .62), b=0); hutdach(k, (0, .92, 0), .24, .62, D_PT.neu(la=.22, br=.24), 4, (.14, .04), .1)
def torturm(k, e):
    with schraeg(k, (0, 0, 0), -e * .03):
        stein45(k, (0, 0, 0), .9, 1.45, 1.2); k.box(tint(ST, .85), (0, 0, 0), (1.0, .22, 1.3), b=.02); k.box(BA, (0, 1.42, 0), (1.06, .1, 1.36), b=0); wand_fach(k, (0, 1.5, 0), 1.0, .6, 1.28, PU, BA, False, .5); [fen45(k, (0, 1.62, q * .64), .28, .32, 0 if q > 0 else PI, False) for q in (1, -1)]; hutdach(k, (0, 2.08, 0), .5, 1.25, D_PT, 4, (-e * .36, .0), .16)
    [banner(k, (0, 1.36, q * .62), .42, .9, 0 if q > 0 else PI, c2=MES, zeichen=z_maske) for q in (1, -1)]
def tormitte(k):
    [bogenwand(k, (0, 0, q * .4), 1.62, 1.7, .3, 1, 1.5, 1.34, 'rund', ST, ST2, 0 if q > 0 else PI, kaempfer=False, deckel=False) for q in (1, -1)]; k.box(BA, (0, 1.66, 0), (1.7, .1, 1.15), b=0); wand_fach(k, (0, 1.74, 0), 1.5, .45, .9, PU, BA, False, .5); dach(k, (0, 2.18, 0), 1.5, .9, .6, 0, .14, 0, sag=.04, deck=D_DU, giebel=None, rand=None, first=BA); [maske(k, (0, 1.95, q * .52), .36, 0 if q > 0 else PI) for q in (1, -1)]
def gates(k): tor_kern(k, walls, torturm, tormitte, BA2, MES)
def castle(k):      # Festung: Ringmauer, vier Hüttürme, hoher Bergfried mit Riesenhut, Palas
    platz(k, (0, 0, 0), 5.5, 5.5, HOF, n=18); W = [((-2.4, 2.4), (-.8, 2.4)), ((.8, 2.4), (2.4, 2.4)), ((2.4, 2.4), (2.4, -2.4)), ((2.4, -2.4), (-2.4, -2.4)), ((-2.4, -2.4), (-2.4, 2.4))]; [mauerzug(k, a, b, 1.15, .36, ST, (ST2, ST3), 'spitz', ST2) for a, b in W]
    for x in (1, -1):
        for z in (1, -1): hutturm(k, (x * 2.3, 0, z * 2.3), .8, (1.5, .5), 1.15, D_PT, (-x * .24, 0), 0, 0, fen=False)
    for e in (1, -1): stein45(k, (e * .78, 0, 2.4), .5, 1.6, .7); hutdach(k, (e * .78, 1.6, 2.4), .3, .8, D_DU, 4, (-e * .2, 0), .12)
    bogenwand(k, (0, 0, 2.5), 1.1, 1.5, .3, 1, .9, 1.1, 'rund', ST, ST2, 0); k.box(ST2, (0, 1.48, 2.5), (1.15, .1, .5), b=0); flach(k, DUNKEL, (0, 0, 2.3), .9, 1.05); [rel(k, BA2, (x, .25, 2.5), .07, .8, .05) for x in (-.3, -.1, .1, .3)]; maske(k, (0, 1.62, 2.66), .36); gasse(k, (-.7, 0, -.9), 1.7, 2.2, (1.2, .8), 1.5, .0, 0, D=D_DU, tx=.1, fen=(1, 2), extra=lambda k, y, w, d: (schlot45(k, (-.5, y + .6, -.5), 1.0, .3), schlot45(k, (-.5, y + .6, .2), .8, .26)))
    hutturm(k, (1.05, 0, -1.05), 1.25, (2.3, .7), 1.9, D_VIO, (.5, .06), 0, 0); [banner(k, (1.05 + x, 1.85, -.42), .38, 1.0, zeichen=z_maske, c2=MES) for x in (0,)]; destille(k, (1.5, 0, .8), .85, -.2, feuer=False); kraeuter(k, (-1.3, 0, 1.35), 1.2, .6, 0, 6, 2); kohlebecken(k, (.1, 0, 1.3), .5, MES, True, False); k.mark('fire', (.1, .5, 1.3)); [banner(k, (e * 1.55, 1.0, 2.6), .34, .7, zeichen=z_maske, c2=MES) for e in (1, -1)]; flagge45(k, (.55, 0, .5), 1.6); [anker(k, 'laterne', (e * .5, 0, 2.95)) for e in (1, -1)]; anker(k, 'schlot', (-.3, 2.3, -2.0), 1.8, .16); anker(k, 'uhr', (1.05, 2.0, -.42), .22)
# ---------- Dienstbauten ----------
def kaserne0(k): exerzierhof(k, c=HOF, rand=BA2); gasse(k, (-1.0, 0, -1.2), 1.5, 1.6, (.85,), 1.3, .04, 0, tx=.1, fen=(1,), extra=lambda k, y, w, d: (schlot45(k, (-.35, y + .5, -.4), .9), schild45(k, (.7, y, d / 2), 0, z_maske, .17))); wand_fach(k, (.85, 0, -1.35), 2.1, .75, 1.2, PU2, BA, True, .6); dach(k, (.85, .75, -1.35), 2.1, 1.2, .95, 0, .18, .12, sag=.06, deck=D_PT, giebel=PU2, rand=BA, first=BA, rc=BA); [fen45(k, (x, .28, -.75), .28, .34, 0, x > 1) for x in (.25, 1.5)]; tuer45(k, (.85, 0, -.75), .46, .66); schlot45(k, (1.5, 1.1, -1.6), .8, .24); kohlebecken(k, (-1.9, 0, .4), .45, MES); k.fire.clear(); flagge45(k, (-1.75, 0, 1.1), 1.5); flagge45(k, (2.0, 0, 1.1), 1.5); kraeuter(k, (-1.7, 0, 1.75), .7, .4, 0, 3, 2)
def kaserne1(k):
    exerzierhof(k, c=HOF, rand=BA2); gasse(k, (-.55, 0, -1.15), 1.6, 1.7, (1.0, .75), 1.35, 0, .02, tx=0, fen=(1, 2), auge=False, extra=lambda k, y, w, d: (maske(k, (0, y + .42, d / 2 + .1), .42), schlot45(k, (.45, y + .55, -.5), .9))); stein45(k, (1.05, 0, -1.3), 1.9, 1.0, 1.3); wand_fach(k, (1.05, 1.0, -1.3), 2.0, .5, 1.4, PU2, BA, False, .6); dach(k, (1.05, 1.5, -1.3), 2.0, 1.4, 1.05, 0, .17, .1, sag=.06, deck=D_DU, giebel=PU2, rand=BA, first=BA, rc=BA); [(fen45(k, (x, 1.1, -.6), .28, .3, 0, False), fen45(k, (x, .4, -.65), .26, .38, 0, False)) for x in (.6, 1.1, 1.6)]; schlot45(k, (1.6, 2.0, -1.6), .75, .26); hutturm(k, (-1.55, 0, -1.3), .7, (1.5, .5), 1.1, D_PT, (-.28, 0)); schlot45(k, (.6, 2.0, -1.6), .7, .24)
    flagge45(k, (-1.75, 0, .2), 1.7); flagge45(k, (2.0, 0, .25), 1.6); banner(k, (1.1, .95, -.62), .34, .6, zeichen=z_maske, c2=MES) if False else None; kraeuter(k, (-1.7, 0, 1.4), .7, .9, 0, 3, 3); anker(k, 'uhr', (-.55, 1.1, -.2), .2); anker(k, 'schlot', (.3, 1.6, -2.0), 1.4, .13); kohlebecken(k, (-1.15, 0, .15), .45, MES); k.fire.clear()
def schuetzen0(k): schuetzenhof(k, HOF, 0x8f9a66, BA2, A.zaun); gasse(k, (-1.3, 0, -1.1), 1.35, 1.6, (.85,), 1.2, .05, 0, tx=-.15, fen=(1,), D=D_PT, extra=lambda k, y, w, d: schild45(k, (.6, y, d / 2), 0, z_kolben, .16)); flagge45(k, (-2.0, 0, .6), 1.5); flagge45(k, (2.05, 0, 1.7), 1.3); kraeuter(k, (-1.4, 0, .5), .8, .4, 0, 4, 2)
def schuetzen1(k): schuetzenhof(k, HOF, 0x8f9a66, BA2, A.zaun); gasse(k, (-1.15, 0, -1.1), 1.5, 1.6, (.9, .65), 1.25, .03, 0, tx=-.15, fen=(1, 2), extra=lambda k, y, w, d: (schlot45(k, (.4, y + .5, -.45), .85), schlot45(k, (-.45, y + .5, .2), .7, .22))); hutturm(k, (-1.6, 0, .35), .6, (1.55, .55), 1.3, D_PT, (-.28, .05)); pultdach(k, (.8, 1.15, -1.85), 2.5, .8, .2, 0, D_DU, .08); [k.beam(BA, (x, 0, -1.15), (x, .98, -1.15), .09, .09, 0) for x in (-.15, .8, 1.9)]; [k.beam(BA, (x, 0, -1.9), (x, 1.15, -1.9), .09, .09, 0) for x in (-.15, .8, 1.9)]; flagge45(k, (2.05, 0, 1.7), 1.3); flagge45(k, (-2.05, 0, 1.6), 1.4); anker(k, 'schlot', (-.4, 1.0, -1.9), 1.5, .12)
def stall0(k):
    koppelhof(k, A.zaun, 0x94876a, trog=BA2); boxen_(k, .35, 2.9, .95); [k.beam(BA, (x, 0, z), (x, .98, z), .11, .11, 0) for x in (-1.1, -.13, .83, 1.8) for z in (-1.95, -.72)]; k.beam(BA, (-1.15, .98, -.72), (1.85, .98, -.72), .11, .11, 0); dach(k, (.35, 1.0, -1.35), 2.9, 1.25, .95, 0, .2, .14, sag=.09, deck=D_PT, giebel=PU2, rand=BA, first=BA, rc=BA); gasse(k, (-1.6, 0, -1.25), .95, 1.4, (.85,), 1.0, -.04, 0, tx=0, fen=(0,)); flagge45(k, (-.95, 0, .1), 1.4); flagge45(k, (2.0, 0, -.5), 1.4); lat45(k, (.45, 0, 2.05), 1.0)
def stall1(k):
    koppelhof(k, A.zaun, 0x94876a, trog=BA2); boxen_(k, .55, 2.9, 1.0); [k.beam(BA, (x, 0, z), (x, 1.04, z), .12, .12, 0) for x in (-.9, .07, 1.03, 2.0) for z in (-1.95, -.72)]; k.box(BA, (.55, 1.02, -1.35), (3.05, .1, 1.45), b=0); wand_fach(k, (.55, 1.1, -1.35), 3.0, .5, 1.35, PU, BA, True, .6); [fen45(k, (x, 1.2, -.67), .3, .3, 0, False) for x in (-.5, .55, 1.6)]; dach(k, (.55, 1.6, -1.35), 3.0, 1.35, 1.0, 0, .18, .12, sag=.08, deck=D_DU, giebel=PU, rand=BA, first=BA, rc=BA); hutturm(k, (-1.42, 0, -1.25), .94, (1.75, .6), 1.5, D_PT, (-.1, .3)); tuer45(k, (-1.55, 0, -.75), .46, .8); schild45(k, (-1.2, 1.3, -.72), 0, z_maske, .17); flagge45(k, (-1.0, 0, .0), 1.5); flagge45(k, (2.0, 0, -.5), 1.4); lat45(k, (.45, 0, 2.05), 1.1)
def markt0(k):
    M = D_TUCH_T; platz(k, (0, 0, 0), 4.35, 4.3, HOF, n=16); pf45(k, (0, 0, 0), 1.5, 1.5); k.cyl(ST, (0, .03, 0), .55, .2, 8); k.cyl(ST2, (0, .2, 0), .36, .16, 8); k.cyl(BA2, (0, .34, 0), .06, .7, 6); kolben(k, (0, 1.0, 0), .5); [marktstand(k, (x, 0, z), 1.25, a, D, w, BA2) for x, z, a, D, w in ((-1.4, -1.35, .3, D_TUCH_T, ((0x8a68b0, 0x6f9a58), (GELB, 0xc06a92))), (1.4, -1.35, -.3, D_TUCH, ((0x58c03e, 0xe08a20), (0x8a5ad0, 0x6f9a58))), (-1.5, .95, .25, D_TUCH, ((0xd0342c, 0xe6a52e), (0x7fae4a, 0xf2ead2))))]; karren(k, (1.25, 0, .9), -1.0, .95, 'kisten', BA2); trocken(k, (.1, 0, -1.8), 1.0, 0, 1.0, 4); destille(k, (1.7, 0, -.2), .6, -.6, feuer=False); k.mark('smoke', (1.7, .85, -.2)); k.mark('fire', (1.55, .1, .0)); kraeuter(k, (.1, 0, 1.75), 1.0, .4, 0, 5, 2); lat45(k, (-.55, 0, .8), 1.2); [anker(k, 'laterne', (x, 0, 1.5)) for x in (-.6, .9)]; flagge45(k, (2.0, 0, 1.9), 1.4)
def markt1(k):      # Apothekermarkt: zwei schiefe Häuser mit Durchgang, Hutturm in der Mitte, Stände davor
    platz(k, (0, 0, 0), 4.35, 4.3, HOF, n=16); pf45(k, (0, 0, .8), 2.2, 2.2); [gasse(k, (e * 1.35, 0, -1.2), 1.3, 1.6, (.95, .7), 1.2, -e * .03, 0, D=(D_HO if e > 0 else D_DU), tx=e * .15, fen=(1, 2), c=(PU3 if e > 0 else PU), extra=lambda k, y, w, d: (schlot45(k, (e * .35, y + .45, -.4), .8, .24), schild45(k, (-e * .55, y - .65, d / 2 - .1), 0, z_kolben, .16))) for e in (1, -1)]; bogenwand(k, (0, 0, -.7), 1.35, 1.35, .3, 1, .95, 1.1, 'rund', ST, ST2); stein45(k, (0, 1.3, -1.2), 1.2, .35, 1.1); wand_fach(k, (0, 1.6, -1.2), 1.15, .5, 1.15, PU, BA, False, .55); fen45(k, (0, 1.7, -.62), .3, .3, 0, False); hutdach(k, (0, 2.1, -1.2), .58, 1.25, D_PT, 4, (.34, .04), .2)
    [marktstand(k, (x, 0, z), 1.2, a, D, w, BA2) for x, z, a, D, w in ((-1.5, .75, .35, D_TUCH_T, ((0x8a68b0, 0x6f9a58), (GELB, 0xc06a92))), (1.5, .75, -.35, D_TUCH, ((0x58c03e, 0xe08a20), (0x8a5ad0, 0x6f9a58))))]; k.cyl(ST2, (0, .0, .75), .4, .24, 8); kolben(k, (0, .24, .75), .55); kisten(k, ((-.9, 0, 1.75), (-.55, 0, 1.85, .26), (1.9, 0, 1.6, .34))); korb(k, (.6, 0, 1.75), .16, ware=(0x8a68b0, 0x6f9a58)); fass45(k, (((1.3, 0, 1.75), .9),)); lat45(k, (-1.9, 0, 1.7), 1.2); flagge45(k, (2.05, 0, 1.95), 1.4); anker(k, 'uhr', (0, 1.38, -.64), .18); [anker(k, 'laterne', (e * .7, 0, 1.5)) for e in (1, -1)]; anker(k, 'schlot', (.4, 1.6, -1.9), 1.3, .12)
def werk(k): platz(k, (0, 0, 0), 4.35, 4.3, HOF, n=16); werkhof(k, ST, 1.9); [k.beam(BA, (x, 0, z), (x, 1.5, z), .13, .13, 0) for x in (-2.0, -.6, .85) for z in (-2.0, -.15)]; [k.beam(BA, (-2.1, 1.48, z), (.95, 1.48, z), .13, .13, 0) for z in (-2.0, -.15)]; [k.beam(BA, (x, 1.1, -.15), (x + e * .3, 1.46, -.15), .08, .08, 0) for x, e in ((-2.0, 1), (-.6, 1), (-.6, -1), (.85, -1))]; dach(k, (-.58, 1.52, -1.08), 2.95, 1.85, 1.2, 0, .2, .14, sag=.1, deck=D_PT, giebel=PU2, rand=BA, first=BA, rc=BA); maske(k, (-.58, 1.62, .06), .38); hutdach(k, (1.5, 0, -1.9), .01, .01, D_DU) if False else None; flagge45(k, (-2.05, 0, .9), 1.5); flagge45(k, (2.05, 0, 1.9), 1.3); k.mark('smoke', (.25, 1.95, -1.7)) if not k.smoke else None
def schleif45(k, p, s=.34):
    with k.at((p[0], 0, p[2])): [k.beam(BA2, (e * .2, 0, z), (e * .03, p[1], z), .05, .05, 0) for e in (1, -1) for z in (.1, -.1)]
    with k.at(p): dreh(k, [0xa9adb6, 0x989ca6, 0xa9adb6], [(0, -.05), (s * .55, -.05), (s * .55, .05), (0, .05)], 12, r=(PI / 2, 0, 0)); k.rod(EISEN, (0, 0, -.13), (0, 0, .15), .02, 5)
def schmiede45(k): grund(k); gasse(k, (-.68, 0, -.45), 1.2, 1.5, (.85, .5), 1.1, .05, 0, tx=-.1, fen=(1, 2), extra=lambda k, y, w, d: schild45(k, (.55, y - .1, d / 2), 0, z_maske, .16)); esse(k, (.85, 0, -1.0), 0, ST, 2.05); [k.beam(BA, (x, 0, .25), (x, .95, .25), .1, .1, 0) for x in (.2, 1.3)]; pultdach(k, (.75, 1.25, -.8), 1.3, 1.1, .28, 0, D_PT, .06); amboss(k, (.55, 0, .1), .3); schleif45(k, (1.0, .36, .75)); waffenstaender(k, (-.3, 0, 1.15), 0, 'schwert'); fass45(k, (((1.25, 0, .35), .8),)); holzstoss(k, (-1.15, 0, .95), 3, .45, 0); lat45(k, (.3, 0, 1.25), .95); flagge45(k, (1.25, 0, 1.25), 1.2); anker(k, 'laterne', (-.2, 0, .7), .9); anker(k, 'kessel', (1.15, 0, -.3), .5)
def wissen45(k):      # Lehrturm: hohes Hutdach mit Glaskuppel, Lesepult, Riesenkolben
    grund(k); hutturm(k, (-.45, 0, -.45), 1.3, (1.45, .75), 1.75, D_PT, (.46, .06), .02); tuer45(k, (-.45, 0, .2), .5, .84); glashaus(k, (.85, 0, -.65), .9, 1.2, .55, .4); maske(k, (-.42, 1.28, .3), .36); schlot45(k, (-1.05, 1.5, -.9), 1.1, .24); kolben(k, (.85, 0, .55), .62, staender=True); k.box(BA2, (-.25, 0, 1.1), (.12, .5, .12), b=0); k.box(WEISS, (-.25, .5, 1.1), (.42, .05, .3), (.35, 0, 0), b=0); kraeuter(k, (-1.0, 0, 1.0), .6, .6, 0, 3, 3); lat45(k, (.3, 0, 1.25), 1.1); flagge45(k, (1.25, 0, 1.2), 1.3); anker(k, 'uhr', (-.45, 1.0, .2), .18); anker(k, 'laterne', (.15, 0, .8), .95); anker(k, 'schlot', (.3, .9, -1.2), 1.5, .1)
def lager45(k): lagerhof(k, HOF); stein45(k, (-.6, 0, -.6), 2.3, .6, 1.25); wand_fach(k, (-.6, .6, -.6), 2.4, .6, 1.35, PU2, BA, True, .6); dach(k, (-.6, 1.2, -.6), 2.4, 1.35, 1.1, 0, .2, .14, sag=.08, deck=D_PT, giebel=PU2, rand=BA, first=BA, rc=BA); tuer45(k, (-.6, 0, .025), .62, .58); [fen45(k, (x, .78, .075), .28, .28, 0, False) for x in (-1.35, .15)]; gaube(k, (-.6, 1.32, .22), .42, .5, 0, PU, D_DU, .7); k.beam(BA, (-.6, 1.98, .1), (-.6, 1.98, .55), .07, .07, 0); k.beam(ROPE, (-.6, 1.96, .5), (-.6, 1.2, .5), .02, .02, 0); kisten(k, ((-.6, .92, .5, .28),)); trocken(k, (1.0, 0, -1.1), .8, .0, .95, 3); flagge45(k, (-1.95, 0, .35), 1.4); lat45(k, (.35, 0, 1.3), 1.0); anker(k, 'laterne', (-.1, 0, .7), .95); anker(k, 'schlot', (-1.5, 1.2, -1.2), 1.1, .1)
def holz45(k): holzhof(k, 0xa39a7c); gasse(k, (-1.1, 0, -.6), 1.35, 1.25, (.8,), 1.1, .06, 0, tx=-.1, fen=(1,), D=D_PT, extra=lambda k, y, w, d: schlot45(k, (.35, y + .4, -.35), .8, .22)); flagge45(k, (-.2, 0, .3), 1.4); lat45(k, (1.95, 0, .2), .95); anker(k, 'laterne', (-.6, 0, .7), .9); anker(k, 'kessel', (.0, 0, -1.1), .6)
def stein45_(k): bruchhof(k, (ST, ST3, ST2), 0x9a9480, BA, lambda k: dach(k, (0, .1, 0), .9, .8, .55, 0, .14, .1, sag=.03, deck=D_PT, giebel=None, rand=BA, first=BA), 0x8ac06a, None, (0x6a7f4a, 0x5a6f42)); flagge45(k, (2.0, 0, .2), 1.3); lat45(k, (-2.0, 0, .7), .9); anker(k, 'laterne', (.2, 0, .9), .9); anker(k, 'kessel', (1.8, 0, -1.1), .6)
def hafen45(k):
    hafenhof(k, (ST, (ST2, ST3, 0x8a8e84)), pc=BA, boden=HOF, steg=2.9); gasse(k, (-1.15, 0, -1.78), 1.5, 1.5, (1.0, .7), 1.35, .02, 0, tx=-.3, fen=(1, 2), D=D_DU, extra=lambda k, y, w, d: (schlot45(k, (.45, y + .5, -.45), .85), maske(k, (0, y + .42, d / 2 + .1), .36)), auge=False); stein45(k, (.75, 0, -1.84), 1.9, .95, 1.38); wand_fach(k, (.75, .95, -1.84), 2.0, .5, 1.48, PU2, BA, True, .6); dach(k, (.75, 1.45, -1.84), 2.0, 1.48, 1.15, 0, .16, .1, sag=.07, deck=D_PT, giebel=PU2, rand=BA, first=BA, rc=BA); tuer45(k, (.75, 0, -1.15), .66, .86); [fen45(k, (x, .4, -1.15), .28, .36, 0, False) for x in (.1, 1.4)]; [fen45(k, (x, 1.08, -1.1), .28, .28, 0, False) for x in (.2, 1.3)]
    for x, t in ((.75, .6), (-1.15, .44)): tuer45(k, (x, 0, -2.53 if x > 0 else -2.53), t, .84, PI)
    [fen45(k, (x, 1.08, -2.58), .28, .3, PI, False) for x in (.1, 1.4)]; [fen45(k, (-1.15 + x, 1.25, -2.63), .28, .34, PI, False) for x in (-.35, .35)]; banner(k, (.75, 1.5, -2.6), .36, .55, PI, zeichen=z_maske, c2=MES); schlot45(k, (1.4, 1.9, -2.2), .8, .24); frachtschiff(k, (0, 0, 1.75), PI, 1.4, BA2, T, 1.5); lat45(k, (-.45, .2, .05), 1.1); flagge45(k, (2.0, 0, -1.2), 1.7); anker(k, 'schlot', (-.2, 1.2, -2.5), 1.5, .13)
ALL = volk(45, A, uniq=uniq45, fhome_0=h00, fhome_0_b=h00b, fhome_0_c=h00c, fhome_1=h10, fhome_1_b=h10b, fhome_1_c=h10c, fhome_2=h20, fhome_2_b=h20b, fhome_2_c=h20c, hall_0=hall0, hall_1=hall1, hall_2=hall2, temple_0=temple0, temple_1=temple1, tower_0=tower0, tower_1=tower1, walls_a=walls, walls_c=pfosten45, gates=gates, castle_0=castle, barracks_0=kaserne0, barracks_1=kaserne1, range_0=schuetzen0, range_1=schuetzen1, stable_0=stall0, stable_1=stall1, market_0=markt0, market_1=markt1, siege_0=werk, arms_0=schmiede45, know_0=wissen45, store_0=lager45, wood_0=holz45, stone_0=stein45_, harbor_0=hafen45)
if __name__ == '__main__': bauen(45, ALL)
