# Volk 31 Preußen (Mark Brandenburg, 15.–18. Jahrhundert), frei nach der Geschichte: märkisches Fachwerk mit Ziegelgefach, Rohrdächer mit gekreuzten Pferdeköpfen, Feldsteinkirche und Backsteingiebel mit
# weißen Blenden; später friderizianischer Barock: ockergelbe Wände, weiße Pilaster, Mansarddächer in Ziegelrot, Dreiecksgiebel mit goldenem Adler, Kupferkuppel, alles streng symmetrisch.
# Dazu Kartoffeläcker, Formbäume, Roland, Reiterstandbild, Kanonen und Trommeln. Der Adler ist ein schlichter goldener Vogel auf Spielerfarbe. Spielerfarbe in Türen, Läden, Dachkanten, Fahnen, Behängen, Lafetten.
# Haupthallen, Wohnhäuser (je Stufe drei Varianten), Volksbau Exerzierplatz, alle Bauten, Mauern, Tor.
from polen import *
from schweiz import bruch, spitzhelm, piken, zaun27 as koppel
OCK, OCK2, WP, WP2, SOC, SOC2 = 0xe3b55a, 0xd4a349, 0xf7f1e3, 0xe4dac4, 0xb9b1a0, 0x9a9386          # Ockerputz, Kalkweiß, Sandsteinsockel
BACK, BACK2, BACK3, BLK, BLK2, EICH, EICH2 = 0xa44c37, 0x8a3c2c, 0xbb6248, 0x3e2e26, 0x523c30, 0x8a6442, 0x6b4a32      # Backstein, Balken, Eiche
MARK, KIES, PFL1, PFL2, PBL, ROTP, GUSS = 0x97894f, 0xb5a582, 0xb3aa9b, 0x8f887c, 0x2b4470, 0xb23a30, 0x343b40        # Sandboden, Kies, Pflaster, Preußischblau, Krapprot, Eisenguss
KUP, KUP2, BRZ, BRZ2 = 0x74ab92, 0x5c937c, 0x8a7a4c, 0x6e613c
ZR = (0xb8553c, 0xa24632, 0xc96a4a, .3, .045, .02)                      # Biberschwanz, ziegelrot
ZD = (0x9a4a36, 0x86402f, 0xad5a42, .3, .045, .05)                      # ältere Ziegel
ROHR = (0x988865, 0x82744f, 0x6f6446, .35, .075, .3)                    # Schilfrohr, graubraun
KANTE = lambda u, i: u < .08 or u > .92
STR2 = lambda u, i: .1 < u < .2 or .8 < u < .9
SAUM = lambda u, i: i == 0
# ====================================================================== Zeichen, Fahnen, Figuren
def adler31(k, p, s=1., ry=0, c=GOLD, krone=True):
    """Schlichter Adler als flaches Relief, Kopf nach links, Schwingen offen; s = halbe Spannweite"""
    with k.at(p, ry):
        for e in (1, -1): P = [(.1, .3), (.42, .72), (.86, .8), (.74, .5), (1.0, .42), (.74, .22), (.88, .04), (.58, .0), (.62, -.24), (.12, -.2)]; V = [(e * x * s, y * s, .004) for x, y in P]; F = [(0, 1, 3), (1, 2, 3), (0, 3, 5), (3, 4, 5), (0, 5, 7), (5, 6, 7), (0, 7, 9), (7, 8, 9)]; k.add(V, [f[::-1] if e > 0 else f for f in F], c, jit=.03)
        k.add([(x * s, y * s, .008) for x, y in ((0, .5), (-.16, .18), (-.13, -.2), (0, -.36), (.13, -.2), (.16, .18))], [(0, 1, 2, 3, 4, 5)], tint(c, 1.1), jit=0); k.add([(x * s, y * s, .008) for x, y in ((0, -.3), (-.24, -.72), (0, -.6), (.24, -.72))], [(0, 1, 2, 3)], c, jit=0); disc(k, tint(c, 1.1), (0, .6 * s, .012), .15 * s, 6); k.add([(x * s, y * s, .012) for x, y in ((-.1, .68), (-.34, .56), (-.1, .54))], [(0, 1, 2)], c, jit=0)
        krone and k.add([(x * s, y * s, .014) for x, y in ((-.13, .74), (.13, .74), (.18, .94), (.06, .84), (0, 1.0), (-.06, .84), (-.18, .94))], [(0, 1, 3), (0, 3, 5), (0, 5, 6), (1, 2, 3), (3, 4, 5)], c, jit=0)
def schild31(k, p, r=.16, ry=0):
    """Ovale Kartusche in Spielerfarbe mit Adler, Goldrand"""
    with k.at(p, ry, (1, 1.18, 1)): rng(k, GOLD, (0, 0, 0), r * 1.2, .028, 12); disc(k, T, (0, 0, .032), r, 12); adler31(k, (0, -.06 * r, .033), r * .74)
def keile(k, w, h, f=lambda u: 0., e=.007, t=.3, c=WP):
    """Weiße Keile aus den vier Ecken zur Mitte, beide Seiten; Fläche 0…w × 0…h"""
    for a, b, d in (((0, 0), (t, 0), (0, t)), ((1, 0), (1, t), (1 - t, 0)), ((1, 1), (1 - t, 1), (1, 1 - t)), ((0, 1), (0, 1 - t), (t, 1))):
        for q in (e, -e): P = [a, b, (.5 + (a[0] - .5) * .42 , .5 + (a[1] - .5) * .42), d]; k.add([(u * w, v * h, f(u * w) + q) for u, v in P], [(0, 1, 2), (0, 2, 3)] if q > 0 else [(2, 1, 0), (3, 2, 0)], c, jit=0)
def flagge31(k, p, h=1.7, w=.52, l=.44, ry=0, r=.026):
    """Fahne in Spielerfarbe mit weißen Eckkeilen und Adler; weht beim rechten Mast nach innen"""
    x, y, z = p; ry = PI if not ry and x > .95 else ry; k.rod(WP, p, (x, y + h, z), r, 6, .7); k.ball(GOLD, (x, y + h + .03, z), .045, 0)
    with k.at((x, y + h - l - .05, z), ry):
        X = [(0, 0), (w * .34, .03), (w * .67, -.02), (w, .035)]; f = lambda u: next(a[1] + (b[1] - a[1]) * (u - a[0]) / (b[0] - a[0]) for a, b in zip(X, X[1:]) if u <= b[0] + 1e-6)
        for a, b in zip(X, X[1:]): k.add([(a[0], 0, a[1]), (b[0], 0, b[1]), (b[0], l, b[1]), (a[0], l, a[1])], [(0, 1, 2, 3), (3, 2, 1, 0)], T, 't', jit=0)
        keile(k, w, l, f); [adler31(k, (w / 2, l / 2 - .01, f(w / 2) + e * .022), l * .27, 0 if e > 0 else PI, krone=False) for e in (1, -1)]
def behang31(k, p, w=.3, h=.7, ry=0):
    """Wandbanner in Spielerfarbe, weiß gesäumt, mit Goldfransen und Adler"""
    with k.at(p, ry): k.rod(GOLD, (-w / 2 - .05, .01, .025), (w / 2 + .05, .01, .025), .018, 4); qd(k, WP, (0, -h, .03), (w, h)); qd(k, T, (0, -h * .96, .034), (w * .84, h * .96)); qd(k, GOLD, (0, -h - .035, .031), (w, .035)); adler31(k, (0, -h * .5, .036), w * .34)
def lt31(k, p, ry=0, c=T, s=1., hut='drei', gewehr=False, haut=HAUT):
    """Zierfigur: Soldat oder Bürger mit Dreispitz, Grenadiermütze (mitra) oder Haube (frau)"""
    with k.at(p, ry, s):
        lat(k, [(.065, 0), (.095, .17), (.06, .355)], [WP if hut != 'frau' else c, c], 6); k.ball(haut, (0, .4, 0), .055, 0)
        if hut == 'drei': k.cyl(0x26221f, (0, .43, 0), .11, .035, 3, .8, ph=PI / 2); k.cyl(T, (0, .46, 0), .05, .03, 5, .7, m='t')
        elif hut == 'mitra': k.add([(-.06, .42, .03), (.06, .42, .03), (0, .42, -.06), (0, .64, .0)], [(0, 1, 3), (1, 2, 3), (2, 0, 3)], ROTP); k.add([(-.05, .43, .036), (.05, .43, .036), (.03, .54, .02), (0, .6, .012), (-.03, .54, .02)], [(0, 1, 2, 3, 4)], GOLD, jit=0)
        elif hut == 'frau': k.ball(WP, (0, .425, -.015), (.062, .05, .06), 0)
        if hut != 'frau': k.beam(WP, (-.075, .19, .07), (.05, .34, .062), .022, .012, 0)
        if gewehr: k.rod(EICH2, (.1, .1, .05), (.1, .52, .0), .014, 4); k.cone(STEEL, (.1, .52, 0), .012, .13, 3)
def pferdekopf(k, p, ry=0, s=1., c=T):
    """Gekreuzte Giebelbretter mit Pferdeköpfen, p = Firstende"""
    with k.at(p, ry, s):
        for e in (1, -1): P = [(-.05, -.12), (.03, -.13), (.13, .1), (.24, .1), (.25, .17), (.15, .24), (.12, .3), (.07, .21)]; V = [(e * x, y, e * .012 + q) for q in (.012, -.012) for x, y in P]; n = 8; F = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [((i + 1) % n, i, n + i, n + (i + 1) % n) for i in range(n)]; k.add(V, F if e > 0 else [f[::-1] for f in F], c, mt(c), jit=.03)
# ====================================================================== Putzbau
def fenster(k, p, w=.17, h=.3, ry=0, art=0, rahm=WP, licht=True):
    """Sprossenfenster mit weißer Faschen-Umrahmung; art 1 = kleine Dreiecksverdachung, 2 = Schürze in Spielerfarbe, 3 = beides"""
    with k.at(p, ry):
        pl(k, rahm, (0, -.03, 0), (w + .075, h + .06, .022)); qd(k, GLOW if licht else 0x51606a, (0, 0, .024), (w, h), 'g' if licht else 'v'); qd(k, rahm, (0, 0, .028), (.018, h)); [qd(k, rahm, (0, h * t, .029), (w, .016)) for t in ((.36, .68) if h > .27 else (.5,))]; pl(k, tint(rahm, .9), (0, -.055, 0), (w + .12, .028, .045))
        if art in (1, 3): k.add([(-w / 2 - .07, h + .03, .03), (w / 2 + .07, h + .03, .03), (0, h + .03 + w * .45, .03)], [(0, 1, 2)], rahm, jit=0)
        if art in (2, 3): qd(k, T, (0, -.055 - h * .3, .006), (w + .03, h * .24))
def pilaster(k, x, z, y0, y1, w=.1, t=.03, c=WP):
    """Flacher Pilaster mit Basis und Kapitell"""
    pl(k, c, (x, y0, z), (w, y1 - y0, t)); pl(k, tint(c, .92), (x, y0, z), (w * 1.4, .06, t * 1.6)); pl(k, tint(c, .96), (x, y1 - .1, z), (w * 1.45, .06, t * 1.7))
def tuer31(k, p, w=.34, h=.6, ry=0, bogen=True, stufen=2, rahm=WP):
    """Zweiflügelige Tür in Spielerfarbe mit weißem Gewände und Freitreppe"""
    with k.at(p, ry):
        pl(k, rahm, (0, 0, 0), (w + .15, h + .03, .04)); qd(k, T, (0, 0, .042), (w, h)); [qd(k, WP, (e * w * .25, h * y, .046), (w * .3, h * q)) for e in (1, -1) for y, q in ((.1, .32), (.52, .36))]; [qd(k, T, (e * w * .25, h * y, .05), (w * .2, h * q)) for e in (1, -1) for y, q in ((.13, .26), (.55, .3))]; k.ball(GOLD, (.03, h * .47, .055), .018, 0)
        if bogen: disc_half(k, rahm, (0, h + .02, .04), w / 2 + .075, 8); disc_half(k, GLOW, (0, h + .025, .046), w / 2 - .01, 8); [k.beam(rahm, (0, h + .025, .05), (math.cos(a) * w * .47, h + .025 + math.sin(a) * w * .47, .05), .016, .008, 0) for a in (PI / 4, PI / 2, 3 * PI / 4)]
        stufen and stu(k, (0, 0, .02), w + .22, stufen, .1, .05, SOC)
def dreieck(k, p, w, h, tief=.5, ry=0, S=ZR, adler=True, feld=T):
    """Dreiecksgiebel mit weißem Gesims, Feld in Spielerfarbe, goldenem Adler und Satteldach nach hinten; p = Mitte unten vorn"""
    with k.at(p, ry):
        k.add([(-w / 2, .04, .05), (w / 2, .04, .05), (0, h, .05)], [(0, 1, 2)], feld, mt(feld), jit=.02); bx(k, WP, (0, -.02, 0), (w + .14, .07, .14)); a = V3((w / 2 + .07, .03, 0)); b = V3((0, h + .07, 0))
        for e in (1, -1):
            k.beam(WP, (e * a.x, a.y, 0), (0, b.y, 0), .07, .14, 0); q = [(e * (a.x + .03), a.y + .02, .08), (0, b.y + .05, .08), (0, b.y + .05, -tief), (e * (a.x + .03), a.y + .02, -tief)]; k.add(q, [(0, 1, 2, 3)[::-1] if e < 0 else (0, 3, 2, 1)[::-1], (0, 1, 2, 3) if e < 0 else (0, 3, 2, 1)], S[0], jit=.03)
        adler and adler31(k, (0, h * .38, .058), min(h * .42, w * .2))
def gaube31(k, p, ry=0, w=.22, h=.24, t=.3):
    """Stehende Mansardgaube, weiß, mit kleinem Dreiecksdach in Spielerfarbe"""
    with k.at(p, ry):
        bx(k, WP, (0, 0, -t / 2), (w, h, t)); qd(k, GLOW, (0, .04, .003), (w * .6, h * .72), 'g'); qd(k, WP, (0, .04, .006), (.015, h * .72)); q = w / 2 + .04; k.add([(-q, h, .035), (q, h, .035), (0, h + .12, .035), (-q, h, -t), (q, h, -t), (0, h + .12, -t)], [(0, 1, 2), (1, 4, 5, 2), (3, 0, 2, 5)], T, 't', jit=.03)
def mansard(k, p, w, d, h, S=ZR, over=.12, rows=3, tw=.3, ry=0, ring=T, fr=None):
    """Mansarddach: steile Unterfläche, Kante in Spielerfarbe, flache Walmhaube; gibt (halbe Breite, halbe Tiefe, Höhe) der Kante zurück"""
    W, D = w / 2 + over, d / 2 + over; h0 = h * .6; i = h0 * .34; w1, d1 = W - i, D - i
    with k.at(p, ry):
        a = [(-W, 0, D), (W, 0, D), (W, 0, -D), (-W, 0, -D)]; b = [(-w1, h0, d1), (w1, h0, d1), (w1, h0, -d1), (-w1, h0, -d1)]
        for j in range(4): q = (j + 1) % 4; slope(k, a[j], a[q], b[q], b[j], S, rows, max(2, round(math.dist(a[j], a[q]) / tw)), None, wide=.02); k.rod(tint(S[1], .85), a[j], b[j], .035, 4)
        bx(k, ring or WP, (0, h0 - .01, 0), (2 * w1 + .1, .085, 2 * d1 + .1), ohne=()); wf(k, S, (0, h0 + .07, 0), 2 * w1 - .02, 2 * d1 - .02, h * .4, .03, 0, max(2, rows - 1), tw, None, None, fr, False)
    return w1, d1, h0
def palais(k, p, w, h, d, rh, ry=0, c=OCK, st=2, nf=5, ris=0., tuer=True, gaub=2, S=ZR, ns=2, gh=None, verd=1, rtief=.1, tx=0., saeul=False, hinten=True, stufen=2):
    """Friderizianischer Putzbau: Sockel, Eckpilaster, Gurt, Kranzgesims, Fensterachsen, Mansarddach mit Gauben; ris = Breite des Mittelrisalits mit Dreiecksgiebel"""
    with k.at(p, ry):
        s0, z = .13, d / 2; bx(k, SOC, (0, 0, 0), (w + .07, s0, d + .07)); bx(k, c, (0, s0, 0), (w, h - s0, d)); [bx(k, WP, (x * (w / 2 - .035), s0, y * (d / 2 - .035)), (.13, h - s0 - .05, .13)) for x in (1, -1) for y in (1, -1)]; bx(k, WP, (0, h - .07, 0), (w + .15, .085, d + .15)); q = (h - s0 - .06) / st
        for j in range(1, st): bx(k, WP, (0, s0 + q * j - .02, 0), (w + .045, .045, d + .045))
        fw, fh = min(.18, w / nf * .46), q * .54; X = [(i - (nf - 1) / 2) * (w - .12) / nf for i in range(nf)]
        for j in range(st):
            y = s0 + q * j + q * .25
            for x in X:
                if abs(x) < ris / 2 + .04 and ris or (tuer and j == 0 and abs(x - tx) < .27): continue
                fenster(k, (x, y, z), fw, fh, 0, verd if j == st - 1 and st > 1 else 0)
            [fenster(k, (x, y, -z), fw, fh, PI) for x in X[::2]] if hinten else None
            [fenster(k, (e * w / 2, y, (i - (ns - 1) / 2) * (d - .1) / ns), fw, fh, e * PI / 2) for e in (1, -1) for i in range(ns)]
        w1, d1, h0 = mansard(k, (0, h + .015, 0), w, d, rh, S)
        for i in range(gaub):
            x = (i - (gaub - 1) / 2) * w / gaub if not ris else ((i // 2 + .5) / (gaub / 2) * (w - ris) / 2 + ris / 2) * (1 if i % 2 else -1); gaube31(k, (x, h + .1, z + .06), 0, min(.24, w / 7 + .06), min(.26, h0 * .7))
        if ris:
            t = rtief; bx(k, SOC, (0, 0, z + t / 2), (ris + .06, s0, t)); bx(k, mix(c, WP, .25), (0, s0, z + t / 2), (ris, h - s0, t), ohne=(0, 3)); zz = z + t; m = 4 if ris > .8 else 2; n = 3 if ris > 1.05 else 1
            [(saeule(k, (x, s0 - .02, zz + .09), h - s0 - .04, .05, WP) if saeul else pilaster(k, x, zz, s0, h - .03, .09)) for x in [(-1 + 2 * i / (m - 1)) * (ris / 2 - .06) for i in range(m)]]
            for j in range(st): [fenster(k, ((i - (n - 1) / 2) * ris / 3, s0 + q * j + q * .22, zz), min(fw * 1.05, .19), fh * 1.08, 0, 2 if j else 0) for i in range(n) if j or not tuer or abs(i - (n - 1) / 2) > .1]
            tuer and tuer31(k, (0, s0 - .02 if stufen else 0, zz), min(.34, ris * .36), q * .62, 0, True, 0); stufen and stu(k, (0, 0, zz + (.18 if saeul else .02)), min(ris, .8) + (.25 if saeul else 0), 3, .09, .043, SOC); saeul and bx(k, SOC, (0, 0, zz + .09), (ris + .06, s0, .2)); dreieck(k, (0, h + .0, zz + (.13 if saeul else .03)), ris + (.08 if saeul else 0), gh or ris * .34, d * .3)
        elif tuer: tuer31(k, (tx, 0, z), min(.32, w * .2), min(.52, q * .72), 0, q > .7, stufen)
    return h0
def kuppel31(k, p, r, h=None, lat_=True, c=KUP, c2=KUP2, figur=True):
    """Tambour mit Rundbogenfenstern, Kupferkuppel mit Goldrippen, Laterne und Bekrönung; p = Mitte auf Dachhöhe"""
    h = h or r * 1.1
    with k.at(p):
        lat(k, [(r * 1.08, 0), (r * 1.08, .07), (r * .94, .09), (r * .94, r * .75), (r * 1.12, r * .79), (r * 1.12, r * .88)], [WP2, WP2, WP, WP, WP], 12, ph=PI / 12); y = r * .88
        for i in range(12):
            with k.at((0, 0, 0), i * TAU / 12): pilaster(k, 0, r * .91, .09, r * .75, .06, .03) if i % 2 else (qd(k, GLOW, (0, .17, r * .918), (r * .26, r * .36), 'g'), disc_half(k, GLOW, (0, .17 + r * .36, r * .918), r * .13, 6))
        lat(k, [(r * 1.04, y), (r * 1.06, y + .05), (r * .98, y + h * .34), (r * .74, y + h * .68), (r * .4, y + h * .92), (r * .22, y + h)], [T, c, c, c2, c2], 12, ph=PI / 12)
        [k.tube(GOLD, [(math.sin(a) * q * r, y + t * h, math.cos(a) * q * r) for q, t in ((1.05, .06), (.99, .34), (.75, .68), (.41, .92))], .014, 3) for a in [(i + .5) * TAU / 6 for i in range(6)]]
        lat(k, [(r * .24, y + h * .98), (r * .22, y + h * 1.3), (r * .3, y + h * 1.34), (r * .2, y + h * 1.5), (.02, y + h * 1.66)], [WP, WP, c, c], 8); k.ball(GOLD, (0, y + h * 1.68, 0), .05, 0)
        if figur: yy = y + h * 1.7; lat(k, [(.05, 0), (.06, .1), (.035, .2)], GOLD, 5, (0, yy, 0)); k.ball(GOLD, (0, yy + .24, 0), .035, 0); [k.rod(GOLD, (e * .03, yy + .17, 0), (e * .12, yy + .28, .02), .014, 3) for e in (1, -1)]
def schorn(k, p, h=.5, w=.2): chimney(k, p, h, BACK, w, False); bx(k, WP2, (p[0], p[1] + h * .86, p[2]), (w + .03, .04, w + .03))
# ====================================================================== Fachwerk und Backstein
def fach(k, p, w, h, d, ry=0, c=BACK, c2=WP, sockel=.12, streben=True, r=.42, hell=.0):
    """Fachwerkwand: Feldsteinsockel, Schwelle, Ständer, Riegel, Streben; untere Gefache Ziegel (c), obere gekalkt (c2)"""
    with k.at(p, ry):
        bruch(k, (0, 0, 0), w + .07, sockel, d + .07, 0, FELD, 6); bx(k, c, (0, sockel, 0), (w, h - sockel, d)); ym = sockel + (h - sockel) * .5
        for L, D, a, vorn in ((w, d, 0, 1), (d, w, PI / 2, 1), (w, d, PI, 0), (d, w, -PI / 2, 1)):
            with k.at((0, 0, 0), a):
                z = D / 2; n = max(2, round(L / r)) if vorn else max(2, round(L / r / 1.5)); qd(k, c2, (0, ym, z + .004), (L, h - ym)); [pl(k, mix(c, k.pick((BACK2, BACK3)), .8), (k.R(-.45, .45) * L, k.R(sockel + .06, ym - .1), z), (.12, .045, .01)) for _ in range(n)]
                [pl(k, BLK, (0, y, z), (L + .02, .055, .026)) for y in (sockel, ym - .02, h - .055)]; [pl(k, mix(BLK, BLK2, k.R()), (-L / 2 + .03 + (L - .06) * i / n, sockel, z), (.055, h - sockel, .022)) for i in range(n + 1)]
                if streben and vorn:
                    for e in (1, -1): q = (L - .06) / n; pl(k, BLK2, (e * (L / 2 - .05), ym, z), (.045, math.hypot(q, h - ym) * .94, .018), rz=e * math.atan2(q * .86, h - ym))
def gefach(k, x, w, h, s, c=WP, ry_=0, ho=None):
    """Giebelfläche mit Ständern an der Stelle x, Blick s; Breite w entlang z, Höhe h, bei Krüppelwalm oben bei ho gekappt"""
    ho = ho or h; f = 1 - ho / h; V = [(0, 0, 1), (0, 0, -1)]; z = w / 2; k.add([(x, 0, s * z), (x, 0, -s * z), (x, ho, -s * z * f)] + ([(x, ho, s * z * f)] if f > .02 else []), [(0, 1, 2, 3) if f > .02 else (0, 1, 2)], c, mt(c), jit=.03)
    with k.at((x, 0, 0), s * PI / 2):
        [pl(k, BLK, (u, 0, 0), (.05, max(.04, min(ho, h * (1 - abs(u) / z)) - .02), .02)) for u in ((-z * .5, 0, z * .5) if w < 1.3 else (-z * .62, -z * .3, 0, z * .3, z * .62))]; pl(k, BLK, (0, 0, 0), (w, .055, .026)); h > .55 and pl(k, BLK, (0, h * .4, 0), (w * .6, .045, .022))
def kwd(k, S, p, w, d, h, over=.24, eo=.24, ry=0, f=.58, rows=4, tw=.3, band=None, gf=WP):
    """Krüppelwalmdach, First entlang x: Giebel unten Fachwerk, oben kleiner Walm; p = Mitte auf Traufhöhe"""
    with k.at(p, ry):
        [gefach(k, s * w / 2, d, h, s, gf, 0, h * f) for s in (1, -1)]
        with k.at((0, .045, 0)):
            W, D, y0, y1 = w / 2 + eo, d / 2 + over, -h * over / (d / 2), h * f; zf = d / 2 * (1 - f); e = max(.1, W - zf * 1.05); n = max(2, round(2 * W / tw)); r1 = max(2, round(rows * f)); r2 = max(1, rows - r1)
            for s in (1, -1):
                m = 1 if s > 0 else .5; b = band and (band if s > 0 else lambda u, i: band(1 - u, i)); slope(k, (-s * W, y0, s * D), (s * W, y0, s * D), (s * W, y1, s * zf), (-s * W, y1, s * zf), S, r1, max(2, round(n * m)), b); slope(k, (-s * W, y1, s * zf), (s * W, y1, s * zf), (s * e, h, 0), (-s * e, h, 0), S, r2, max(2, round(n * m)), None); slope(k, (s * W, y1, s * zf), (s * W, y1, -s * zf), (s * e, h, 0), (s * e, h, 0), S, r2, 3, None); [k.beam(BLK, (q * W, y0 - .03, s * D), (q * W, y1, s * zf), .045, .09, 0) for q in (1, -1)]
            bx(k, tint(S[1], .85), (0, h - .02, 0), (2 * e + .08, .08, .14)); [k.beam(BLK, (q * W, y1 - .02, zf), (q * W, y1 - .02, -zf), .05, .05, 0) for q in (1, -1)]
def sdach(k, S, p, w, d, h, over=.24, eo=.24, ry=0, rows=4, tw=.3, band=None, gf=WP, koepfe=True, sides=(1, -1)):
    """Satteldach mit Fachwerkgiebeln und Pferdeköpfen an den Firstenden"""
    with k.at(p, ry): [gefach(k, s * w / 2, d, h, s, gf) for s in (1, -1)]; rf(k, S, (0, 0, 0), w, d, h, over, 0, rows, tw, band, BLK, eo, None, sides); koepfe and [pferdekopf(k, (s * (w / 2 + eo + .02), h + .08, 0), s * PI / 2) for s in (1, -1)]
def laden31(k, p, w=.19, h=.22, ry=0, laden=True, kasten=False):
    """Kleines Sprossenfenster im Fachwerk mit Läden in Spielerfarbe"""
    with k.at(p, ry):
        pl(k, WP, (0, -.03, .01), (w + .06, h + .06, .025)); qd(k, GLOW, (0, 0, .037), (w, h), 'g'); qd(k, WP, (0, 0, .041), (.018, h)); qd(k, WP, (0, h * .5, .042), (w, .018))
        if laden: [(pl(k, T, (s * (w / 2 + .085), -.03, .01), (.1, h + .06, .025)), qd(k, WP, (s * (w / 2 + .085), h * .5, .038), (.05, .025))) for s in (1, -1)]
        if kasten: pl(k, EICH2, (0, -.12, .01), (w + .06, .07, .09)); [k.ball(q, (u * w * .36, -.03, .06), .035, 0) for u, q in ((-1, ROTP), (0, WP), (1, ROTP))]
def btor(k, p, w=.36, h=.56, ry=0, c=T, rahm=BLK):
    """Brettertür des Bauernhauses, zweigeteilt (Klöntür)"""
    with k.at(p, ry): pl(k, rahm, (0, 0, .01), (w + .1, h + .05, .025)); qd(k, c, (0, 0, .037), (w, h)); [qd(k, WP, (0, h * y, .041), (w * .8, h * q)) for y, q in ((.08, .035), (.42, .035), (.56, .035), (.9, .035))]; k.beam(WP, (-w * .36, h * .12, .043), (w * .36, h * .4, .043), .03, .006, 0); k.ball(GOLD, (w * .34, h * .48, .05), .016, 0); bx(k, SOC2, (0, 0, .12), (w + .12, .045, .18))
def scheunentor(k, p, w=.7, h=.72, ry=0):
    """Große Dielentür: zwei Flügel mit Andreaskreuz, Inschriftbalken"""
    with k.at(p, ry):
        pl(k, BLK, (0, 0, .01), (w + .12, h + .07, .03)); [qd(k, EICH if e > 0 else tint(EICH, .92), (e * w / 4, .02, .043), (w / 2 - .02, h - .02)) for e in (1, -1)]
        for e in (1, -1): [k.beam(EICH2, (e * .03, a, .05), (e * (w / 2 - .03), b, .05), .035, .014, 0) for a, b in ((.05, h - .05), (h - .05, .05))]
        qd(k, T, (0, h + .0, .043), (w, .055)); [qd(k, GOLD, ((i - 2.5) * w / 7, h + .015, .046), (w / 14, .025)) for i in range(6)]
def back(k, p, w, h, d, ry=0, n=None, c=BACK): ziegelbau(k, p, w, h, d, c, ry, .16, False, True, n)
def blende(k, p, w=.16, h=.5, ry=0, fenster_=False):
    """Weiß geputzte Spitzbogenblende im Backstein"""
    with k.at(p, ry): V = [(-w / 2, 0), (w / 2, 0), (w / 2, h - w * .7), (w * .3, h - w * .28), (0, h), (-w * .3, h - w * .28), (-w / 2, h - w * .7)]; k.add([(x, y, .008) for x, y in V], [tuple(range(7))], WP, jit=.02); fenster_ and k.add([(x * .55, .05 + y * .78, .014) for x, y in V], [tuple(range(7))], GLOW, 'g', jit=0)
def pfeilergiebel(k, p, w, h, ry=0, n=5, t=.14, c=BACK, schild=True):
    """Norddeutscher Pfeilergiebel: gestaffelte Felder mit weißen Blenden, dazwischen schlanke Pfeiler mit Spitzen; p = Mitte auf Traufhöhe"""
    with k.at(p, ry):
        q = w / n; H = [h * (1 - abs(i - (n - 1) / 2) / (n / 2 + .1)) + .06 for i in range(n)]
        for i, y in enumerate(H): x = -w / 2 + q * (i + .5); bx(k, c, (x, 0, 0), (q, y, t)); bx(k, BACK2, (x, y, 0), (q + .02, .045, t + .05)); y > .32 and [blende(k, (x, .07, e * t / 2), q * .52, y - .16, 0 if e > 0 else PI) for e in (1, -1)]
        for i in range(n + 1): y = max(H[max(0, i - 1)], H[min(n - 1, i)]) if 0 < i < n else H[0 if i == 0 else -1]; x = -w / 2 + q * i; bx(k, BACK3, (x, 0, 0), (.085, y + .1, t + .06)); k.cone(BACK2, (x, y + .1, 0), .075, .17, 4, ph=PI / 4)
        schild and schild31(k, (0, h * .47, t / 2 + .012), min(.13, q * .4))
def schweifgiebel(k, p, w, h, ry=0, t=.12, c=BACK, rand=WP):
    """Holländischer Glockengiebel: geschweifter Umriss, weiß gesäumt; p = Mitte auf Traufhöhe"""
    with k.at(p, ry):
        R = [(.5, 0), (.5, .16), (.4, .24), (.34, .42), (.3, .62), (.2, .74), (.17, .84)]; P = [(x * w, y * h) for x, y in R]; Q = P + [(0, h)] + [(-x, y) for x, y in P[::-1]]; n = len(Q); m = len(R)
        F = [(i, n - 1 - i, n - 2 - i, i + 1)[::-1] for i in range(m - 1)] + [(m - 1, m, m + 1)]; F = [f if f == (m - 1, m, m + 1) else f for f in F]
        for z, s, col, g in ((t / 2, 1, c, .88), (-t / 2, -1, c, 1.), (t / 2 - .004, 1, rand, 1.)):
            V = [(x * g * s, y * g if g < 1 else y, z) for x, y in Q]; k.add(V, [f[::-1] if f[-1] != m + 1 else f for f in F], col, mt(col), jit=.02)
        k.add([(x, y, z) for z in (t / 2 + .02, -t / 2 - .02) for x, y in Q], [((i + 1) % n, i, n + i, n + (i + 1) % n)[::-1] for i in range(n - 1)], rand, mt(rand), jit=.03); bx(k, rand, (0, h - .03, 0), (w * .3, .045, t + .05)); k.ball(rand, (0, h + .05, 0), .042, 0)
def hollaender(k, p, w, h, d, rh, ry=0, tx=0., nf=3, c=BACK, S=ZR, st=2):
    """Haus im Holländischen Viertel: Backstein mit weißen Fugen und Rahmen, Läden in Spielerfarbe, Glockengiebel zur Straße"""
    with k.at(p, ry):
        back(k, (0, 0, 0), w, h, d, 0, 10, c); rf(k, S, (0, h - .01, 0), d - .1, w, rh * .64, .04, PI / 2, 3, .28, None, None, .0); [schweifgiebel(k, (0, h, e * (d / 2 - .06)), w + .02, rh, 0 if e > 0 else PI, .12, c) for e in (1, -1)]; bx(k, WP, (0, h - .03, 0), (w + .06, .05, d + .06)); q = (h - .16) / st; z = d / 2
        for j in range(st): [laden31(k, (x, .16 + q * j + q * .28, z - .008), min(.17, w / nf * .42), q * .46) for x in [(i - (nf - 1) / 2) * w / nf for i in range(nf)] if j or abs(x - tx) > .24]; [fenster(k, (e * w / 2, .16 + q * j + q * .26, y), .15, q * .46, e * PI / 2) for e in (1, -1) for y in (-d * .24, d * .24)]
        tuer31(k, (tx, 0, z), .25, min(.5, q * .74), 0, False, 2); [fenster(k, (x, .16 + q * j + q * .28, -z), .16, q * .42, PI) for x in (-w * .24, w * .24) for j in range(st)]; fenster(k, (0, h + rh * .18, z + .002), .16, .2); disc(k, T, (0, h + rh * .66, z + .006), .06, 8)
# ====================================================================== Hof und Garten
def kartoffeln(k, p, w, d, n=4, ry=0):
    """Kartoffelacker: gehäufelte Dämme mit Stauden, Blüten und ausgegrabenen Knollen"""
    with k.at(p, ry):
        bx(k, 0x7a5a3a, (0, 0, 0), (w, .06, d))
        for j in range(n):
            z = -d / 2 + d * (j + .5) / n; q = d / n * .42; k.add([(-w / 2 + .03, .05, z + q), (w / 2 - .03, .05, z + q), (w / 2 - .08, .13, z), (-w / 2 + .08, .13, z), (w / 2 - .03, .05, z - q), (-w / 2 + .03, .05, z - q)], [(0, 1, 2, 3), (3, 2, 4, 5), (1, 4, 2), (5, 0, 3)], 0x6a4a30, jit=.05); m = max(2, round(w / .24))
            for i in range(m):
                x = -w / 2 + w * (i + .5) / m
                if j == n - 1 and i > m - 3: [k.ball(0xd8b06a, (x + k.R(-.07, .07), .12, z + k.R(-.05, .05)), .038, 0, .15) for _ in range(3)]
                else: k.blob(mix(0x55803c, 0x6f9a48, k.R()), (x, .17, z), (.085, .08, .075), 0, .15); (i + j) % 2 and k.ball(WP if (i + j) % 4 == 1 else 0xb59ad0, (x + .02, .26, z), .024, 0)
def formbaum(k, p, s=1., art='kegel'):
    """Formbaum im weißen Kasten: Kegel oder Kugelbaum"""
    with k.at(p, 0, s):
        bx(k, WP, (0, 0, 0), (.24, .18, .24)); bx(k, T, (0, .06, 0), (.25, .05, .25))
        if art == 'kegel': k.cone(0x3f6f3a, (0, .16, 0), .15, .62, 7, jit=.09)
        else: k.rod(EICH2, (0, .16, 0), (0, .5, 0), .025, 4); k.blob(0x4a7d3e, (0, .6, 0), (.17, .16, .17), 1, .05)
def kiefer(k, p, s=1.):
    """Märkische Kiefer: hoher kahler Stamm, flache Krone"""
    with k.at(p, k.R(0, 6), s): k.tube(0x9a5f3c, [(0, 0, 0), (.02, .6, 0), (-.02, 1.15, .02)], [.055, .045, .03], 5); [k.blob(mix(0x3f6440, 0x5a7f4c, k.R()), (x, y, z), (r, r * .5, r), 0, .12) for x, y, z, r in ((0, 1.25, 0, .3), (.18, 1.05, .08, .2), (-.18, 1.12, -.08, .22))]
def lat31(k, a, b, h=.34):
    """Staketenzaun mit weißen Spitzen"""
    L = math.dist(a, b); n = max(2, round(L / .13)); r = math.atan2(-(b[1] - a[1]), b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r): [bx(k, EICH2, (0, h * t, -.02), (L, .035, .025)) for t in (.28, .7)]; [bx(k, WP if i % 6 else T, (-L / 2 + L * (i + .5) / n, 0, 0), (.045, h * (1 if i % 6 else 1.15), .025), ohne=(0, 3)) for i in range(n)]
def trommel(k, p, s=1., schlegel=True):
    with k.at(p, 0, s): lat(k, [(.125, 0), (.13, .03), (.125, .04), (.125, .19), (.13, .2), (.125, .23)], [WP, WP, T, WP, WP], 9, cap=KREIDE); [k.beam(GOLD, (math.sin(a) * .127, .04, math.cos(a) * .127), (math.sin(a + .35) * .127, .19, math.cos(a + .35) * .127), .012, .008, 0) for a in [i / 6 * TAU for i in range(6)]]; schlegel and [k.rod(EICH, (e * .09, .24, -.05), (-e * .07, .25, .07), .01, 3) for e in (1, -1)]
def gewehre(k, p, s=1.):
    """Gewehrpyramide mit Bajonetten"""
    with k.at(p, 0, s):
        for a in [i / 4 * TAU + .4 for i in range(4)]: A, B = (math.sin(a) * .2, 0, math.cos(a) * .2), (-math.sin(a) * .03, .62, -math.cos(a) * .03); k.rod(EICH2, A, tuple(V3(A).lerp(V3(B), .7)), .022, 4, .7); k.rod(0x8d949a, tuple(V3(A).lerp(V3(B), .55)), B, .012, 4); k.cone(STEEL, B, .012, .17, 3)
        lat(k, [(.075, .46), (.075, .5)], T, 6, cap=False)
def kanone31(k, p, ry=0, s=1.):
    """Feldgeschütz: Bronzerohr auf Lafette in Spielerfarbe, Speichenräder mit Eisenreif"""
    with k.at(p, ry, s):
        for e in (1, -1):
            with k.at((e * .21, .21, 0), PI / 2): lat(k, [(.21, -.02), (.21, .02), (.165, .02), (.165, -.02)], [GUSS, T, T], 12, cap=False, rx=PI / 2); [k.beam(T, (math.cos(a) * -.17, math.sin(a) * -.17, 0), (math.cos(a) * .17, math.sin(a) * .17, 0), .03, .025, 0, 't') for a in (0, PI / 3, 2 * PI / 3)]; k.cyl(GUSS, (0, 0, -.04), .04, .08, 6, 1, (PI / 2, 0, 0))
        k.rod(GUSS, (-.24, .21, 0), (.24, .21, 0), .022, 4); [k.beam(T, (e * .07, .27, .1), (e * .05, .05, -.62), .035, .1, 0, 't') for e in (1, -1)]; k.box(T, (0, .1, -.4), (.1, .05, .06), b=0, m='t'); k.rod(BRONZE, (0, .31, -.2), (0, .38, .5), .072, 8, .74); [k.rod(BRONZE, (0, y, z), (0, y + .006, z + .05), r, 8) for y, z, r in ((.373, .46, .066), (.345, .16, .076), (.315, -.18, .084))]; k.ball(BRONZE, (0, .3, -.24), .045, 0)
def moerser(k, p, ry=0, s=1.):
    with k.at(p, ry, s): bx(k, T, (0, 0, 0), (.36, .12, .46)); [bx(k, GUSS, (e * .15, .12, 0), (.05, .16, .2)) for e in (1, -1)]; k.rod(BRONZE, (0, .16, -.04), (0, .42, .16), .11, 9, 1.05); disc_(k, 0x1d1815, (0, .425, .163), .08); k.rod(BRONZE, (0, .37, .125), (0, .41, .157), .125, 9)
def disc_(k, c, p, r):
    with k.at(p, 0, 1, -PI / 2 + .9): disc(k, c, (0, 0, .004), r, 8)
def kugeln(k, p, n=3): x, y, z = p; [k.ball(GUSS, (x + (i - (n - 1 - j) / 2) * .13, y + .06 + j * .105, z + (.0 if j % 2 else 0)), .062, 0) for j in range(n) for i in range(n - j)]
def schilderhaus(k, p, ry=0, posten=True):
    """Schilderhaus in Spielerfarbe mit spitzem Dach und goldenem Knauf"""
    with k.at(p, ry):
        bx(k, SOC, (0, 0, 0), (.36, .05, .36)); bx(k, T, (0, .05, -.02), (.29, .6, .26)); qd(k, 0x2a211c, (0, .06, .114), (.18, .44)); disc_half(k, 0x2a211c, (0, .5, .114), .09, 6); [pl(k, WP, (e * .125, .05, .11), (.035, .6, .015)) for e in (1, -1)]; k.add([(-.19, .65, .16), (.19, .65, .16), (.19, .65, -.19), (-.19, .65, -.19), (0, .9, -.02)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], ZR[0], jit=.05); k.ball(GOLD, (0, .93, -.02), .035, 0); posten and lt31(k, (.0, .04, .2), 0, T, .95, 'mitra', True)
def puppe31(k, p, ry=0):
    """Übungspuppe: Strohmann am Pfahl mit altem Hut"""
    with k.at(p, ry): k.rod(EICH2, (0, 0, 0), (0, .5, 0), .035, 5); bx(k, EICH2, (0, 0, 0), (.3, .05, .3)); lat(k, [(.06, .16), (.11, .26), (.1, .44), (.04, .48)], [STRAW, T, STRAW2], 7, cap=False); k.ball(STRAW2, (0, .54, 0), .07, 0); k.rod(EICH2, (-.23, .4, 0), (.23, .4, 0), .022, 4); [k.cone(STRAW, (e * .17, .4, 0), .045, .09, 5, (0, 0, -e * PI / 2)) for e in (1, -1)]; k.cyl(0x3a322c, (0, .59, 0), .11, .035, 3, .75, ph=PI / 2)
def laterne31(k, p, h=.95): lampost(k, p, h, GUSS, 1.25); lat(k, [(.075, 0), (.05, .16)], SOC, 6, p, cap=SOC2)
def roland(k, p, s=1., ry=0):
    """Roland von Brandenburg: steinerner Ritter mit erhobenem Schwert und Schild"""
    with k.at(p, ry, s):
        bx(k, SOC2, (0, 0, 0), (.62, .12, .62)); bx(k, SOC, (0, .12, 0), (.42, .4, .42)); qd(k, T, (0, .2, .214), (.26, .24)); adler31(k, (0, .3, .218), .1); g = 0xcdc4b2
        with k.at((0, .52, 0)): [k.rod(g, (e * .07, 0, 0), (e * .06, .36, 0), .05, 6, 1.15) for e in (1, -1)]; lat(k, [(.15, .32), (.11, .42), (.14, .62), (.05, .69)], g, 8, s=(1, 1, .8)); k.ball(g, (0, .76, 0), (.07, .08, .07), 1); k.ball(tint(g, .8), (0, .79, -.02), (.085, .07, .08), 0); k.rod(g, (.13, .6, 0), (.2, .46, .1), .042, 5); k.rod(tint(g, 1.1), (.2, .4, .1), (.2, 1.15, .06), .03, 4, .5); bx(k, GOLD, (.2, .5, .095), (.17, .03, .04)); k.rod(g, (-.13, .6, 0), (-.18, .45, .08), .042, 5); form31(k, (-.17, .46, .13))
def form31(k, p, s=.13): x, y, z = p; k.add([(x - s, y + s, z), (x + s, y + s, z), (x + s, y - s * .3, z), (x, y - s * 1.2, z), (x - s, y - s * .3, z)], [(4, 3, 2, 1, 0), (0, 1, 2, 3, 4)], T, 't'); adler31(k, (x, y, z + .004), s * .7, krone=False)
def reiterbild(k, p, s=1., ry=0):
    """Bronzenes Reiterstandbild mit Dreispitz auf hohem Sockel"""
    with k.at(p, ry, s):
        bx(k, SOC2, (0, 0, 0), (.86, .1, 1.05)); bx(k, SOC, (0, .1, 0), (.7, .08, .9)); bx(k, WP2, (0, .18, 0), (.5, .5, .7)); bx(k, SOC, (0, .68, 0), (.62, .07, .82)); schild31(k, (0, .43, .352), .12); [behang_(k, (e * .252, .24, 0), e) for e in (1, -1)]
        nag(k, (0, .75, .0), 0, BRZ, .92, False, BRZ2)
        with k.at((0, 1.13, -.03)): lat(k, [(.1, .1), (.085, .22), (.1, .32), (.04, .37)], BRZ, 7); k.ball(BRZ, (0, .42, 0), .06, 0); k.cyl(BRZ2, (0, .455, 0), .12, .04, 3, .8, ph=PI / 2); [k.rod(BRZ, (e * .05, .14, .02), (e * .14, -.06, .1), .035, 4, .8) for e in (1, -1)]; k.rod(BRZ, (.09, .29, 0), (.15, .2, .13), .026, 4); k.rod(BRZ, (-.09, .29, 0), (-.08, .16, .13), .026, 4); two_(k, [(-.09, .34, -.05), (.09, .34, -.05), (.15, .02, -.2), (-.15, .02, -.2)], BRZ2)
def behang_(k, p, e): 
    with k.at(p, e * PI / 2): qd(k, T, (0, .0, .004), (.36, .3)); [qd(k, GOLD, (0, y, .006), (.36, .02)) for y in (0, .28)]
def two_(k, V, c): k.add(V, [tuple(range(len(V))), tuple(range(len(V)))[::-1]], c, mt(c), jit=.03)
def pumpe(k, p, ry=0, s=1.):
    """Schwengelpumpe mit Sandsteintrog"""
    with k.at(p, ry, s): bx(k, SOC, (0, 0, .18), (.62, .22, .34)); bx(k, 0x5fa9c0, (0, .221, .18), (.5, .006, .22)); bx(k, T, (0, 0, -.1), (.16, .78, .16)); bx(k, WP, (0, .78, -.1), (.2, .04, .2)); k.cone(GOLD, (0, .82, -.1), .05, .12, 5); k.tube(GUSS, [(.08, .7, -.1), (.24, .74, -.1), (.3, .36, -.1)], .016, 4); k.tube(GUSS, [(0, .48, -.02), (0, .5, .1), (0, .42, .14)], .024, 5); k.rod(0xbfe3ec, (0, .42, .14), (0, .23, .15), .012, 3)
def stand31(k, p, ry=0, art='kartoffel', w=1.1):
    """Marktstand mit gestreiftem Tuch"""
    with k.at(p, ry):
        [k.rod(EICH2, (x * w / 2, 0, z), (x * w / 2, .95 if z < 0 else .74, z), .03, 5) for x in (1, -1) for z in (-.3, .3)]; awn(k, (0, .97, -.34), w + .16, .72, .24, 6); bx(k, EICH, (0, .3, .05), (w - .06, .05, .46)); bx(k, EICH2, (0, 0, .05), (w - .16, .3, .36))
        for i in range(4):
            x = -w / 2 + w * (i + .5) / 4
            if art == 'kartoffel': lat(k, [(.08, 0), (.11, .1)], 0xb08a52, 6, (x, .35, .05), cap=False); [k.ball(0xd8b06a if i % 2 == 0 else 0xc8604a, (x + q * .045, .45, .05 + r * .045), .045, 0) for q in (1, -1) for r in (1, -1)]
            elif art == 'tuch': bx(k, (T, PBL, ROTP, T)[i], (x, .35, .05), (.17, .1 + .06 * (i % 2), .3))
            else: [topf(k, (x + q * .05, .35, .05), .55, (0xf2efe6, 0x4a6fa8)[(i + (q > 0)) % 2]) for q in (1, -1)]
def loren(k, p, ry=0, c=(BACK, BACK3), s=1.): karre(k, p, ry, c, EICH2, s)
# ====================================================================== Haupthallen
def hall_0_31(k):                                                       # Märkischer Schulzenhof: langes Fachwerkhaus unter Rohrdach, Stall, Kartoffelacker, Ziehbrunnen, Backofen, Gänse
    bod(k, 5.85, 5.85, MARK); pfl(k, (0, 0, .35), 1.6, 1.3, FELD, FELD2, .36); fach(k, (0, 0, -1.4), 3.7, 1.22, 1.6); kwd(k, ROHR, (0, 1.22, -1.4), 3.7, 1.6, 1.2, .16, .2, 0, .6, 5, .3, STR2); scheunentor(k, (0, .02, -.59), .72, .74); [laden31(k, (x, .46, -.592), .2, .28, 0, True, True) for x in (-1.5, -.88, .88, 1.5)]; [laden31(k, (x, .38, -2.208), .2, .25, PI) for x in (-1.2, 0, 1.2)]; [laden31(k, (e * 1.858, .38, -1.4), .2, .25, e * PI / 2) for e in (1, -1)]; schorn(k, (.55, 2.05, -1.45), .62, .26)
    schild31(k, (0, .98, -.58), .09); fach(k, (-2.0, 0, .75), 1.15, .72, 1.5, 0, BACK, WP, .1); sdach(k, ROHR, (-2.0, .72, .75), 1.5, 1.15, .82, .2, .16, PI / 2, 4, .3, KANTE); btor(k, (-1.42, .02, .95), .34, .5, PI / 2); laden31(k, (-1.418, .32, .35), .16, .18, PI / 2); scheunentor(k, (-2.0, .02, 1.506), .5, .5)
    with k.at((2.1, 0, -.35)): lat(k, [(.42, 0), (.4, .2), (.3, .42), (.08, .54)], [FELD, BACK, BACK], 9, s=(1, 1, 1.2)); schorn(k, (0, .42, -.25), .42, .16); qd(k, 0x2a1c14, (0, .1, .5), (.24, .22)); qd(k, 0xff9a3c, (0, .1, .504), (.16, .12), 'g')
    kartoffeln(k, (1.75, 0, 1.6), 1.6, 1.3, 5); lat31(k, (.85, 2.55), (2.6, 2.55)); lat31(k, (2.62, 2.5), (2.62, .75)); brunnen22(k, (.45, 0, 1.55), .85, -.25); [gans(k, (x, 0, z), r) for x, z, r in ((-.85, 1.8, .5), (-.6, 2.0, 1.4), (-1.0, 2.15, -.4))]; lt31(k, (-.75, 0, .4), .4, T); lt31(k, (.62, 0, .1), -.6, 0x6a5a8a, .95, 'frau'); [kiefer(k, (x, 0, z), s) for x, z, s in ((-2.45, -2.4, 1.4), (2.45, -2.35, 1.55), (2.6, -1.6, 1.1))]; [flagge31(k, (x, 0, -.15), 1.95, .56, .46, r) for x, r in ((-1.05, .01), (1.05, PI))]; hayb(k, (-2.3, 0, 2.1), .3); hayb(k, (-1.9, 0, 2.25), -.2); k.mark('spots', (-.2, 0, 2.5), PI)
def hall_1_31(k):                                                       # Märkische Stadt: Backsteinrathaus mit Pfeilergiebel und Laubengang, Fachwerkflügel, Roland, Pumpe
    bod(k, 5.85, 5.85, mix(MARK, PFL2, .4)); pfl(k, (0, 0, 1.0), 4.0, 2.9, PFL1, PFL2, .42)
    with k.at((.75, 0, -1.25)):
        w, h, d, rh = 2.3, 1.75, 2.1, 1.5; back(k, (0, 0, 0), w, h, d, 0, 26); rf(k, ZR, (0, h - .02, 0), d - .2, w, rh * .9, .1, PI / 2, 5, .28, None, None, .0); pfeilergiebel(k, (0, h, d / 2 - .07), w + .04, rh, 0, 7); pfeilergiebel(k, (0, h, -d / 2 + .07), w + .04, rh * .92, PI, 5, .14, BACK, False)
        z = d / 2; [fenster(k, (x, 1.1, z), .2, .38, 0, 2) for x in (-.8, -.27, .27, .8)]; [blende(k, (e * w / 2, .5, y), .24, .95, e * PI / 2, True) for e in (1, -1) for y in (-.62, 0, .62)]; [fenster(k, (x, y, -z), .2, .38, PI) for x in (-.62, 0, .62) for y in (.35, 1.1)]
        with k.at((0, 0, z + .3)): [(bx(k, BACK3, (x, 0, 0), (.16, .72, .16)), bx(k, WP, (x, .68, 0), (.2, .05, .2))) for x in (-1.05, -.36, .36, 1.05)]; [arch31(k, (x, .55, .075), q) for x, q in ((-.7, .22), (0, .25), (.7, .22))]; bx(k, BACK, (0, .8, .0), (2.36, .16, .18)); rf(k, ZR, (0, .97, -.13), 2.3, .5, .22, .06, 0, 2, .28, SAUM, None, .04, None, (1,))
        qd(k, 0x3a2a22, (0, .16, z + .004), (2.0, .56)); tuer31(k, (0, .0, z + .01), .36, .56, 0, False, 0)
        with k.at((0, 2.95, -.1)): bx(k, BLK2, (0, -.1, 0), (.42, .5, .42)); [qd(k, WP, (0, .05, .213), (.24, .26)), qd(k, 0x2a211c, (0, .08, .216), (.16, .2))]; spitzhelm(k, (0, .4, 0), .42, .85, ZR, .08, 3, SAUM_)
    fach(k, (-1.6, 0, -1.3), 2.0, 1.45, 1.55); kwd(k, ZR, (-1.6, 1.45, -1.3), 2.0, 1.55, 1.05, .2, .14, 0, .6, 4, .28, STR2); [laden31(k, (x, y, -.522), .19, .25, 0, True, y > .8) for x in (-2.25, -1.6, -.95) for y in (.32, .98) if not (x == -1.6 and y < .8)]; [laden31(k, (x, y, -2.078), .19, .25, PI) for x in (-2.15, -1.2) for y in (.32, .98)]; btor(k, (-1.6, .02, -.522), .34, .54); schorn(k, (-1.95, 2.1, -1.5), .5, .22)
    roland(k, (-1.35, 0, 1.05), 1.05); pumpe(k, (1.85, 0, 1.45), -.3); loren(k, (-2.2, 0, 2.05), .3, (0xd8b06a, 0xc8a05a)); [sck(k, p, 1.1) for p in ((-1.5, 0, 2.3), (-1.25, 0, 2.35))]; lt31(k, (.3, 0, .75), .3, T); lt31(k, (.95, 0, 1.75), 2.2, T, 1., 'drei', True); lt31(k, (1.2, 0, 1.55), -1.0, 0x9a5a4a, .95, 'frau'); [flagge31(k, (x, 0, z), 1.95) for x, z in ((-.5, .55), (2.5, .2))]; [kiefer(k, (x, 0, z), s) for x, z, s in ((-2.55, -2.45, 1.35), (2.55, -2.4, 1.2))]; [laterne31(k, (e * 1.0, 0, 2.55)) for e in (1, -1)]; k.mark('spots', (0, 0, 2.7), PI)
SAUM_ = lambda i, j: j == 0
def arch31(k, p, r, c=BACK3, n=8, t=.14):
    """Rundbogen aus Backstein, vorn und hinten offen"""
    x, y, z = p; P = [(x + math.cos(i / n * PI) * r * q, y + math.sin(i / n * PI) * r * q, z) for q in (1, 1.35) for i in range(n + 1)]; k.add(P, [(i, n + 1 + i, n + 2 + i, i + 1) for i in range(n)], c, jit=.03); k.add([(a, b, z - t * e) for e in (0, 1) for a, b, _ in P[:n + 1]], [(i, i + 1, n + 2 + i, n + 1 + i)[::-1] for i in range(n)], tint(c, .7), jit=.02)
def pavillon(k, p, w=1.2, h=.95, d=1.25, c=OCK, e=1):
    """Kavaliershaus: ein Geschoss, Säulen vor der Mitte, Mansarddach"""
    with k.at(p): palais(k, (0, 0, 0), w, h, d, .78, 0, c, 1, 3, .52, True, 0, ZR, 2, .24, 0, .08, 0, False, True, 2)
def hall_2_31(k):                                                       # Residenz: Hauptbau mit Säulenrisalit, Adlergiebel und Kupferkuppel, zwei Kavaliershäuser, Reiterstandbild, Formbäume
    bod(k, 5.9, 5.9, mix(KIES, PFL1, .4)); pfl(k, (0, 0, 1.35), 4.4, 2.5, PFL1, PFL2, .44)
    palais(k, (0, 0, -1.4), 4.25, 1.72, 1.85, 1.15, 0, OCK, 2, 7, 1.55, True, 4, ZR, 2, .62, 1, .14, 0, True); kuppel31(k, (0, 2.55, -1.35), .56, .66)
    bx(k, WP, (0, 2.3, -1.35), (1.35, .3, 1.2)); [k.ball(GOLD, (x * .58, 2.66, -1.35 + z * .5), .055, 0) for x in (1, -1) for z in (1, -1)]
    [pavillon(k, (e * 2.08, 0, .72)) for e in (1, -1)]; reiterbild(k, (0, 0, 1.4), 1.0); [formbaum(k, (e * x, 0, z), s, a) for e in (1, -1) for x, z, s, a in ((1.12, .02, 1., 'kegel'), (1.12, 2.0, .9, 'kugel'))]; [flagge31(k, (e * .95, 0, 1.0), 2.05, .54, .46, .01 if e < 0 else PI) for e in (1, -1)]
    [lt31(k, (e * .62, 0, .35), 0, T, 1.05, 'mitra', True) for e in (1, -1)]; [laterne31(k, (e * 1.55, 0, 2.55)) for e in (1, -1)]; [behang31(k, (e * 1.02, 1.6, -.46), .24, .5) for e in (1, -1)]; k.mark('spots', (0, 0, 2.8), PI)
# ====================================================================== Wohnhäuser
def fhome_31_0(k):                                                      # a: Kossätenhaus, Fachwerk mit Rohrdach und Pferdeköpfen, Kartoffelacker
    bod(k, 2.85, 2.85, MARK); fach(k, (-.15, 0, -.6), 1.7, .94, 1.05); sdach(k, ROHR, (-.15, .94, -.6), 1.7, 1.05, .82, .13, .18, 0, 4, .3, STR2); btor(k, (.1, .02, -.072), .32, .5); [laden31(k, (x, .34, -.072), .17, .2) for x in (-.6,)]; laden31(k, (.708, .3, -.6), .17, .2, PI / 2); schorn(k, (.35, 1.45, -.7), .42, .2); kartoffeln(k, (-.6, 0, .8), 1.15, .75, 4); lat31(k, (-1.25, 1.28), (.05, 1.28)); [gans(k, (x, 0, z), r) for x, z, r in ((.55, .75, .4), (.8, .95, 1.3))]; flagge31(k, (1.2, 0, .1), 1.35, .4, .32, PI); kiefer(k, (1.15, 0, -1.15), .95)
def fhome_31_0_b(k):                                                    # b: Mittelflurhaus, Giebel mit großer Dielentür nach vorn, Heu, Ziehbrunnen
    bod(k, 2.85, 2.85, MARK); fach(k, (-.3, 0, -.45), 1.45, .74, 1.45); sdach(k, ROHR, (-.3, .74, -.45), 1.45, 1.45, 1.05, .2, .2, PI / 2, 5, .3, KANTE); scheunentor(k, (-.3, .02, .278), .56, .56); [laden31(k, (x, .3, .278), .13, .18, 0, False) for x in (-.83, .23)]; laden31(k, (-.3, .92, .285), .15, .17, 0, False); [laden31(k, (e * .73 - .3, .3, -.45), .17, .2, e * PI / 2) for e in (1, -1)]
    brunnen22(k, (.95, 0, .72), .62, .2); [hayb(k, (x, 0, z), r) for x, z, r in ((.95, -.35, .2), (.98, -.7, -.1))]; hayb(k, (.95, .24, -.52), .1); [garbe(k, (x, 0, z)) for x, z in ((-1.05, .75), (-.85, .95))]; lt31(k, (-.2, 0, .9), .3, T); flagge31(k, (-1.22, 0, .45), 1.35, .4, .32, .01)
def fhome_31_0_c(k):                                                    # c: Fischerkate an der Havel: niedriges Haus mit Vorlaube auf Pfosten, Netz, Kahn
    bod(k, 2.85, 2.85, MARK); fach(k, (-.1, 0, -.7), 1.75, .92, .85); kwd(k, ROHR, (-.1, .92, -.7), 1.75, .85, .74, .1, .16, 0, .6, 4, .3, STR2, WP); [k.rod(BLK2, (x, 0, .12), (x, .66, .12), .035, 5) for x in (-.8, -.27, .27)]; k.beam(BLK, (-.86, .66, .12), (.33, .66, .12), .06, .06, 0); pf(k, ROHR, (-.27, .68, -.08), 1.1, .42, .16, .05, 0, 2, .3); btor(k, (-.5, .02, -.268), .3, .46); laden31(k, (.05, .3, -.268), .16, .18); laden31(k, (.5, .3, -.268), .16, .18); schorn(k, (.3, 1.15, -.75), .4, .18)
    with k.at((.55, .12, .9), -1.2):
        U = [(-.5, .06, .16), (-.25, .16, .06), (.1, .17, .05), (.5, .05, .18)]; V = [q for z, w, y in U for q in ((-w, y, z), (w, y, z), (-w * .6, -.1 + max(0, abs(z) - .3) * .5, z * .9), (w * .6, -.1 + max(0, abs(z) - .3) * .5, z * .9))]; k.add(V, [f for i in range(3) for a in (i * 4,) for f in ((a, a + 2, a + 6, a + 4), (a + 1, a + 5, a + 7, a + 3), (a + 2, a + 3, a + 7, a + 6), (a + 4, a + 6, a + 2, a), (a + 3, a + 7, a + 5, a + 1), (a + 6, a + 7, a + 3, a + 2))] + [(0, 1, 3, 2), (12, 14, 15, 13)], EICH2, jit=.05); [k.tube(T, [(e * w, y, z) for z, w, y in U], .02, 3, 't') for e in (1, -1)]
    net(k, (-.75, 0, .85), .75, .55, .25, 0xc9b07a, T); [bar(k, (x, 0, z), .75) for x, z in ((1.05, -.15), (1.15, .1))]; [k.rod(EICH, (.95, 0, -.6), (1.05, 1.1, -.5), .014, 3)]; weide(k, (1.12, 0, -1.1), .75); flagge31(k, (-1.24, 0, .3), 1.3, .4, .32, .01)
def fhome_31_1(k):                                                      # a: Kolonistenhaus: verputzt, ein Geschoss, Mansarddach, Vorgarten
    bod(k, 2.9, 2.9, MARK); palais(k, (0, 0, -.5), 2.05, .92, 1.3, .92, 0, 0xecd9a8, 1, 5, 0., True, 3, ZR, 2, None, 0, .1, 0, False, True, 1); schorn(k, (.45, 1.5, -.6), .5, .2); pfl(k, (0, 0, .75), .5, 1.0, PFL1, PFL2, .25); [beet(k, (e * .7, 0, .72), .72, .5, 4, 0, (ROTP, 0xf2b705, WP, 0x7fae4a), SOC) for e in (1, -1)]; lat31(k, (-1.3, 1.3), (-.3, 1.3), .28); lat31(k, (.3, 1.3), (1.3, 1.3), .28); lt31(k, (.0, 0, 1.0), .2, T); [formbaum(k, (e * 1.22, 0, .15), .75, 'kegel') for e in (1, -1)]; flagge31(k, (-1.28, 0, .85), 1.35, .38, .32, .01)
def fhome_31_1_b(k):                                                    # b: Vorlaubenhaus: Fachwerkgiebel auf Pfosten vor dem Haus, Ziegeldach
    bod(k, 2.9, 2.9, MARK); fach(k, (-.15, 0, -.65), 1.75, 1.0, 1.25); kwd(k, ZR, (-.15, 1.0, -.65), 1.75, 1.25, .9, .18, .14, 0, .6, 4, .28, STR2)
    with k.at((-.15, 0, .25)): [bx(k, BLK2, (x, 0, .24), (.08, .62, .08)) for x in (-.48, 0, .48)]; [k.beam(BLK, (x, .42, .24), (x + s * .18, .62, .24), .05, .05, 0) for x, s in ((-.48, 1), (0, 1), (0, -1), (.48, -1))]; fach(k, (0, .6, .0), 1.1, .52, .62, 0, WP, WP, .03, True, .36); sdach(k, ZR, (0, 1.12, -.12), .86, 1.1, .7, .12, .12, PI / 2, 3, .28, KANTE); [laden31(k, (x, .78, .312), .15, .2, 0, False) for x in (-.27, .27)]
    btor(k, (-.15, .02, -.022), .32, .5); [laden31(k, (x, .36, -.022), .16, .22) for x in (-.82, .52)]; [laden31(k, (e * .878 - .15, .4, -.65), .17, .22, e * PI / 2) for e in (1, -1)]; schorn(k, (.4, 1.6, -.8), .45, .2); loren(k, (.98, 0, .55), 1.4, 'hay', .8); [bar(k, (x, 0, z), .8) for x, z in ((-1.1, .25), (-1.18, -.02))]; bx(k, EICH, (-.15, .2, .9), (.6, .04, .18)); [bx(k, EICH2, (-.15 + x, 0, .9), (.05, .2, .16)) for x in (-.24, .24)]; lt31(k, (.55, 0, 1.05), -.4, T); flagge31(k, (-1.25, 0, .8), 1.4, .4, .34, .01)
def fhome_31_1_c(k):                                                    # c: Dorfschmiede und Bauernhaus aus Backstein: Pfeilergiebel, Anbau, Birnbaum
    bod(k, 2.9, 2.9, MARK); back(k, (-.35, 0, -.5), 1.4, 1.05, 1.5, 0, 14); rf(k, ZR, (-.35, 1.04, -.5), 1.35, 1.4, .88, .1, PI / 2, 4, .28, STR2, None, .0); pfeilergiebel(k, (-.35, 1.05, .18), 1.44, 1.0, 0, 5); pfeilergiebel(k, (-.35, 1.05, -1.18), 1.44, .95, PI, 5, .14, BACK, False); [laden31(k, (x, .42, .242), .17, .26) for x in (-.8, .1)]; btor(k, (-.35, .02, .242), .3, .52); [fenster(k, (e * .7 - .35, .4, z), .16, .28, e * PI / 2) for e, z in ((-1, -.85), (-1, -.2), (1, -.95))]
    fach(k, (.8, 0, -.45), .85, .62, 1.05); pf(k, ZD, (.8, .62, -.45), .85, 1.05, .34, .12, 0, 3, .28, KANTE); scheunentor(k, (.8, .02, .082), .44, .44); schorn(k, (.0, 1.55, -.8), .45, .2)
    with k.at((.95, 0, .85)): k.rod(EICH2, (0, 0, 0), (0, .5, 0), .05, 5, .8); k.blob(0x6f9a48, (0, .72, 0), (.3, .3, .3), 1, .1); [k.ball(0xe8c24a, (math.sin(a) * .27, .62 + .1 * (i % 3), math.cos(a) * .27), .035, 0) for i, a in enumerate((0, 1, 2.2, 3.4, 5))]
    kartoffeln(k, (-.65, 0, .92), 1.0, .5, 3); lt31(k, (.3, 0, .8), .6, 0x7a5a42); flagge31(k, (-1.27, 0, .35), 1.45, .4, .34, .01)
def fhome_31_2(k):                                                      # a: Bürgerhaus in Potsdam: zwei Geschosse, Risalit mit Adlergiebel, Mansarddach
    bod(k, 2.95, 2.95, PFL2); pfl(k, (0, 0, .95), 2.4, .8, PFL1, PFL2, .38); palais(k, (0, 0, -.45), 2.2, 1.5, 1.4, .95, 0, OCK, 2, 5, .85, True, 2, ZR, 2, .36); schorn(k, (.55, 2.1, -.6), .5, .2); schorn(k, (-.55, 2.1, -.6), .5, .2); [formbaum(k, (e * .72, 0, .55), .8, 'kugel') for e in (1, -1)]; laterne31(k, (-1.2, 0, 1.0), .8); lt31(k, (.45, 0, 1.0), 2.4, T); lt31(k, (.25, 0, 1.1), .8, 0x9a5a7a, .95, 'frau'); flagge31(k, (1.26, 0, .75), 1.5, .4, .34, PI)
def fhome_31_2_b(k):                                                    # b: Holländisches Viertel: drei Backsteinhäuser mit weißen Glockengiebeln
    bod(k, 2.95, 2.95, PFL2); pfl(k, (0, 0, .95), 2.4, .8, PFL1, PFL2, .38); [hollaender(k, (x, 0, -.45), .84, h, 1.5, .85, 0, -.2 * (1 if x < .5 else -1), 2, c) for x, h, c in ((-.87, 1.45, BACK), (0, 1.62, 0x9a4634), (.87, 1.45, BACK))]; schorn(k, (-.45, 1.85, -.8), .5, .17); schorn(k, (.45, 1.85, -.8), .5, .17); bx(k, EICH, (.0, .22, .55), (.6, .04, .18)); [bx(k, GUSS, (x, 0, .55), (.04, .22, .16)) for x in (-.24, .24)]; laterne31(k, (1.2, 0, 1.05), .8); lt31(k, (-.45, 0, .95), .4, T); [formbaum(k, (x, 0, .5), .7, 'kegel') for x in (-1.3, 1.3)]; flagge31(k, (-1.28, 0, 1.0), 1.45, .4, .34, .01)
def fhome_31_2_c(k):                                                    # c: Eckpalais in Rosé: Rundbau mit Kupferhaube an der Ecke, Balkon, Gartenmauer mit Vase
    c = 0xdf9f82; bod(k, 2.95, 2.95, PFL2); pfl(k, (0, 0, .95), 2.4, .8, PFL1, PFL2, .38); palais(k, (.12, 0, -.5), 1.95, 1.45, 1.35, .9, 0, c, 2, 4, 0., True, 2, ZR, 2, None, 1, .1, .2)
    with k.at((-.86, 0, .12)):
        lat(k, [(.42, 0), (.4, .13)], SOC, 12); lat(k, [(.37, .13), (.37, 1.62)], c, 12); [lat(k, [(.385, y), (.385, y + .05)], WP, 12, cap=False) for y in (.78,)]; lat(k, [(.43, 1.6), (.43, 1.68)], WP, 12); [fenster(k, (math.sin(a) * .355, y, math.cos(a) * .355), .14, .34, a) for a in (0, PI / 3, -PI / 3, -2 * PI / 3) for y in (.3, .98)]; [pilaster(k, 0, 0, 0, 0) for _ in ()]
        lat(k, [(.43, 1.68), (.44, 1.76), (.4, 1.98), (.24, 2.2), (.1, 2.32), (.09, 2.42), (0, 2.6)], [T, KUP, KUP, KUP2, WP, KUP], 12); k.ball(GOLD, (0, 2.62, 0), .045, 0)
    bx(k, WP, (.7, .82, .28), (.62, .05, .24)); [bx(k, GUSS, (.7 + x, .87, .39), (.02, .16, .02)) for x in (-.28, -.14, 0, .14, .28)]; bx(k, GUSS, (.7, 1.02, .39), (.62, .025, .03)); schorn(k, (.55, 1.95, -.7), .5, .2); bx(k, OCK, (1.32, 0, .55), (.12, .42, 1.1)); bx(k, WP, (1.32, .42, .55), (.17, .05, 1.14)); lat(k, [(.05, .47), (.11, .58), (.12, .66)], WP, 7, (1.32, 0, 1.05), cap=0x5f8f3f); k.blob(0x5f8f3f, (1.32, .72, 1.05), (.11, .08, .11), 0, .1); beet(k, (.8, 0, .85), .7, .4, 4, 0, (ROTP, WP, 0xd86bb0, 0x7fae4a), SOC); lt31(k, (-.1, 0, .95), .3, T); flagge31(k, (-1.32, 0, .95), 1.5, .4, .34, .01)
# ====================================================================== Volksbau
def uniq_31(k):                                                         # Exerzierplatz: Neue Wache mit Säulen, hoher Fahnenmast, angetretenes Glied, Trommeln, Strohpuppen, Kanone, Gewehrpyramiden
    bod(k, 4.45, 4.45, KIES); pfl(k, (0, 0, .75), 3.9, 2.7, PFL1, PFL2, .42); [bx(k, WP, (x, .05, z), d) for x, z, d in ((0, 2.08, (3.9, .03, .05)), (1.93, .75, (.05, .03, 2.66)), (-1.93, .75, (.05, .03, 2.66)))]
    palais(k, (-.45, 0, -1.4), 2.5, 1.02, 1.15, .9, 0, OCK, 1, 5, 1.25, True, 2, ZR, 2, .5, 0, .06, 0, True); [schilderhaus(k, (x, 0, -.55), 0, False) for x in (-1.62, .72)]
    with k.at((1.45, 0, -1.15)):                                        # Fahnenmast auf Stufensockel mit Trophäe
        [lat(k, [(r, y), (r, y + .1)], c, 8, ph=PI / 8) for r, y, c in ((.55, 0, SOC2), (.42, .1, SOC), (.29, .2, WP2))]; k.rod(WP, (0, .3, 0), (0, 3.5, 0), .045, 7, .55); lat(k, [(.06, 1.0), (.06, 1.1)], T, 7, cap=False); k.ball(GOLD, (0, 3.52, 0), .06, 0); adler31(k, (0, 3.66, 0), .15); adler31(k, (0, 3.66, 0), .15, PI)
        with k.at((-.04, 2.62, 0), PI): w, l = .95, .72; f = lambda u: .05 * math.sin(u * 5.2); X = [w * i / 4 for i in range(5)]; [k.add([(a, 0, f(a)), (b, 0, f(b)), (b, l, f(b)), (a, l, f(a))], [(0, 1, 2, 3), (3, 2, 1, 0)], T, 't', jit=0) for a, b in zip(X, X[1:])]; keile(k, w, l, f, .012); [adler31(k, (w / 2, l / 2, f(w / 2) + e * .04), .2, 0 if e > 0 else PI) for e in (1, -1)]
    [lt31(k, (-1.35 + i * .3, .05, .35), 0, T, 1.05, 'mitra', True) for i in range(6)]; lt31(k, (.75, .05, .75), -PI / 2, T, 1.05, 'drei'); trommel(k, (.55, .06, 1.3), 1.05); trommel(k, (.85, .06, 1.45), 1.05); trommel(k, (.7, .3, 1.36), .85, False); [puppe31(k, (x, .04, 1.65)) for x in (-1.5, -1.0, -.5)]; kanone31(k, (1.45, .05, .5), .0, 1.1); kugeln(k, (1.5, .05, 1.3)); [gewehre(k, (x, .05, 1.1)) for x in (-1.55, -.15)]; [laterne31(k, (e * 2.0, 0, 1.95), .85) for e in (1, -1)]; k.mark('spots', (0, 0, 2.1), PI)
# ====================================================================== Höfe
def n31_barracks_0(k):                                                  # Wachthaus: Fachwerk, Piken, Strohpuppen, Trommel
    bod(k, 4.45, 4.45, MARK); pfl(k, (0, 0, .4), 2.4, 1.1, FELD, FELD2, .38); fach(k, (0, 0, -1.25), 2.6, 1.22, 1.3); kwd(k, ROHR, (0, 1.22, -1.25), 2.6, 1.3, 1.0, .14, .2, 0, .6, 5, .3, STR2); btor(k, (0, .02, -.597), .38, .58); [laden31(k, (x, .4, -.597), .18, .22) for x in (-.95, .95)]; [laden31(k, (x, .4, -1.903), .18, .22, PI) for x in (-.7, .7)]; [behang31(k, (x, .98, -.57), .2, .55) for x in (-.44, .44)]; schorn(k, (.6, 1.7, -1.35), .45, .22)
    piken(k, (-1.65, 0, .3), PI / 2 - .3, 7, 1.1, 1.6); piken(k, (1.7, 0, .3), -PI / 2 + .3, 6, 1.0, 1.6); [puppe31(k, (x, 0, z)) for x, z in ((-1.0, 1.65), (0, 1.75), (1.0, 1.65))]; trommel(k, (.65, 0, .55), 1.1); lt31(k, (-.55, 0, .7), .2, T); [flagge31(k, (x, 0, -.3), 1.95, .5, .44, r) for x, r in ((-2.0, .01), (2.0, PI))]; kiefer(k, (-1.85, 0, -1.75), 1.3); kiefer(k, (1.85, 0, -1.8), 1.1); k.mark('spots', (0, 0, 1.4), PI)
def n31_barracks_1(k):                                                  # Kaserne: langer Putzbau, Wachtposten, Kanone, angetretene Grenadiere
    bod(k, 4.45, 4.45, PFL2); pfl(k, (0, 0, .75), 3.7, 2.2, PFL1, PFL2, .44); palais(k, (0, 0, -1.2), 3.7, 1.5, 1.35, .98, 0, OCK, 2, 7, 1.15, True, 4, ZR, 2, .46); [schorn(k, (x, 2.1, -1.35), .5, .22) for x in (-1.0, 1.0)]; [schilderhaus(k, (e * .95, 0, -.25), 0, False) for e in (1, -1)]; [lt31(k, (-1.4 + i * .3, 0, .75), 0, T, 1.05, 'mitra', True) for i in range(5)]; kanone31(k, (1.45, 0, .75), .0, 1.1); kugeln(k, (1.45, 0, 1.6)); trommel(k, (.3, 0, .95), 1.05); [gewehre(k, (x, 0, 1.6)) for x in (-1.3, -.6)]; [flagge31(k, (x, 0, 1.35), 1.95, .5, .44, r) for x, r in ((-2.02, .01), (2.02, PI))]; k.mark('spots', (.1, 0, 1.75), PI)
def scheibe31(k, p, ry=0, s=1.):
    """Schützenscheibe mit gemaltem Adler auf Ständer"""
    with k.at(p, ry, s): [k.beam(EICH2, (e * .3, 0, .1), (e * .2, 1.0, -.05), .05, .05, 0) for e in (1, -1)]; k.beam(EICH2, (0, 0, -.35), (0, .9, -.06), .05, .05, 0); rng(k, EICH, (0, .62, -.02), .36, .05, 12); [disc(k, c, (0, .62, .035 + i * .006), r, 12) for i, (c, r) in enumerate(((WP, .32), (T, .24), (WP, .16), (T, .08)))]
def n31_range_0(k):                                                     # Schießplatz: offener Fachwerkstand, Scheiben, Kugelfang aus Rasen
    bod(k, 4.45, 4.45, MARK); scheune(k, (-1.0, 0, -1.3), 1.9, .95, 1.1, ROHR); stand_(k, (-1.0, 0, -1.2), 0, 1.1, 'bow', 4, EICH2); [scheibe31(k, (x, 0, -1.2), 0, 1.05) for x in (.75, 1.65)]; k.add([(.1, .0, -1.6), (2.12, 0, -1.6), (2.0, .5, -1.85), (.25, .5, -1.85), (2.05, 0, -2.12), (.15, 0, -2.12)], [(0, 1, 2, 3), (3, 2, 4, 5), (1, 4, 2), (5, 0, 3)], 0x7a9448, jit=.05); koppel(k, (.15, .55), (2.0, .55)); [hayb(k, (x, 0, z), r) for x, z, r in ((-1.95, .1, .3), (-1.75, .45, -.2))]; puppe31(k, (-1.0, 0, .9)); [lt31(k, (.8, 0, 1.1), PI, T), lt31(k, (1.4, 0, 1.15), PI, PBL)]; pumpe(k, (-1.55, 0, 1.6), .2, .9); [flagge31(k, (x, 0, z), 1.8, .48, .42, r) for x, z, r in ((-2.05, -.5, .01), (2.05, .9, PI))]; kiefer(k, (-.15, 0, -1.95), 1.15); k.mark('spots', (0, 0, 1.95), PI)
def n31_range_1(k):                                                     # Schützenhaus: Putzbau mit Bogengang, Scheiben vor Ziegelmauer, Gewehrständer
    bod(k, 4.45, 4.45, KIES); pfl(k, (-.7, 0, .4), 2.7, 1.3, PFL1, PFL2, .42)
    with k.at((-.85, 0, -1.1)): palais(k, (0, 0, 0), 2.3, 1.42, 1.5, .95, 0, 0xecd9a8, 2, 5, 0., False, 3, ZR, 2, None, 1); qd(k, 0x4a3b30, (0, .14, .753), (1.8, .5)); arkade(k, (0, .1, .755), 1.9, .66, 4, 0, WP, 0x4a3b30, .035)
    [scheibe31(k, (x, 0, -1.4), 0, 1.) for x in (1.05, 1.8)]; back(k, (1.42, 0, -1.9), 1.5, 1.1, .16, 0, 8); bx(k, WP2, (1.42, 1.1, -1.9), (1.56, .06, .24)); [bx(k, EICH2, (1.1 + i * .36, 0, .5), (.04, .5, .04)) for i in range(3)]; bx(k, EICH, (1.46, .46, .5), (.9, .05, .06)); [(k.rod(EICH2, (1.12 + i * .17, .02, .62), (1.12 + i * .17, .4, .52), .02, 4), k.rod(0x8d949a, (1.12 + i * .17, .36, .53), (1.12 + i * .17, .74, .44), .012, 4)) for i in range(5)]
    [flagge31(k, (x, 0, z), 1.9, .5, .44, r) for x, z, r in ((-2.05, .45, .01), (2.05, 0, PI))]; lt31(k, (-.6, 0, .75), .4, T); lt31(k, (.9, 0, 1.2), PI, 0x3f6a46, 1.05, 'drei', True); [formbaum(k, (x, 0, .1), .8, 'kegel') for x in (-1.75, .05)]; pumpe(k, (-1.5, 0, 1.4), .2, .9); k.mark('spots', (0, 0, 1.75), PI)
def ross31(k, p, ry=0, c=0x6a4630, s=1.):
    """Dienstpferd mit Schabracke in Spielerfarbe, weiß gesäumt"""
    nag(k, p, ry, c, s)
    with k.at(p, ry, s): [k.add([(e * .13, .34, -.22), (e * .13, .34, .1), (e * .137, .46, .1), (e * .137, .46, -.22)], [(0, 1, 2, 3) if e < 0 else (3, 2, 1, 0)], T, 't') for e in (1, -1)]; [k.rod(WP, (e * .136, .34, -.22), (e * .136, .34, .1), .013, 3) for e in (1, -1)]
def n31_stable_0(k):                                                    # Gestüt: Fachwerkstall mit Boxen, Koppel, Heu
    bod(k, 4.45, 4.45, MARK); fach(k, (-.2, 0, -1.25), 3.1, 1.2, 1.25, 0, BACK, WP, .12, False); boxen(k, (-.2, .06, -.61), 4, 2.9, .74, (0x8a5a34, None, 0x5a3c26, 0xd8cbb4), EICH, EICH2, 0x2b1f16); [laden31(k, (x, .5, -1.878), .18, .2, PI) for x in (-1.2, .8)]; kwd(k, ROHR, (-.2, 1.2, -1.25), 3.1, 1.25, .95, .13, .2, 0, .6, 5, .32, STR2); koppel(k, (-2.0, .4), (-1.95, 1.8)); koppel(k, (-1.95, 1.8), (-.6, 1.95)); ross31(k, (-1.3, 0, 1.0), .7, 0x8a5a34); ross31(k, (1.3, 0, .8), -.9, 0x2f2622, 1.05); lt31(k, (.85, 0, .95), .8, T); pumpe(k, (1.55, 0, 1.6), .2, .95); hayb(k, (1.9, 0, -.2), .2); hayb(k, (1.8, 0, -.55), -.1); hayb(k, (1.85, .24, -.38), .1); flagge31(k, (2.05, 0, .1), 1.8, .48, .42, PI); kiefer(k, (1.85, 0, -1.8), 1.3); k.mark('spots', (0, 0, 2.05), PI)
def n31_stable_1(k):                                                    # Marstall: langer Ockerbau mit Boxen, Mittelgiebel mit Pferdekopf, Reitbahn
    bod(k, 4.45, 4.45, KIES); pfl(k, (0, 0, .1), 3.7, 1.0, PFL1, PFL2, .44); w, h, d = 3.7, 1.12, 1.3
    with k.at((0, 0, -1.25)):
        bx(k, SOC, (0, 0, 0), (w + .07, .13, d + .07)); bx(k, OCK, (0, .13, 0), (w, h - .13, d)); [bx(k, WP, (x * (w / 2 - .035), .13, z * (d / 2 - .035)), (.13, h - .18, .13)) for x in (1, -1) for z in (1, -1)]; bx(k, WP, (0, h - .07, 0), (w + .15, .085, d + .15)); [boxen(k, (e * 1.18, .06, d / 2), 2, 1.2, .74, C, T, WP, 0x2b1f16) for e, C in ((1, (0x5a3c26, 0xd8cbb4)), (-1, (0x8a5a34, 0x2f2622)))]; mansard(k, (0, h + .015, 0), w, d, .9); [gaube31(k, (e * x, h + .1, d / 2 + .06), 0, .24, .26) for e in (1, -1) for x in (.98, 1.5)]
        bx(k, mix(OCK, WP, .25), (0, .0, d / 2 + .06), (1.0, h, .14)); [pilaster(k, x, d / 2 + .13, .1, h - .03, .1) for x in (-.43, .43)]; tuer31(k, (0, 0, d / 2 + .13), .48, .6, 0, True, 0); dreieck(k, (0, h, d / 2 + .16), 1.0, .42, .45, 0, ZR, False); [fenster(k, (e * w / 2, .4, 0), .18, .32, e * PI / 2) for e in (1, -1)]; [fenster(k, (x, .4, -d / 2), .18, .32, PI) for x in (-1.2, 0, 1.2)]
        with k.at((-.02, h + .13, d / 2 + .215)): k.add([(x * .9, y * .9, .012) for x, y in ((-.1, -.04), (.08, -.04), (.1, .1), (.02, .24), (-.03, .22), (-.15, .12), (-.12, .07), (-.03, .1))], [(0, 1, 2, 7), (7, 2, 3, 4), (4, 5, 6, 7)], GOLD, jit=0)
    ross31(k, (.95, 0, .75), -1., 0x3a2a20, 1.05); lt31(k, (.5, 0, .65), 1.2, T); ross31(k, (-1.0, 0, 1.3), .9, 0xd8cbb4); pumpe(k, (-1.55, 0, .5), 0, .95); [hayb(k, (1.85, y, z), .1) for y, z in ((0, 1.5), (0, 1.8), (.24, 1.65))]; [flagge31(k, (x, 0, z), 1.9, .5, .44, r) for x, z, r in ((-2.05, .1, .01), (2.05, .5, PI))]; k.mark('spots', (0, 0, 2.05), PI)
def n31_market_0(k):                                                    # Dorfmarkt: Stände mit Kartoffeln, Tuch und Bürgeler Töpferware, Scheune, Pumpe
    bod(k, 4.45, 4.45, MARK); pfl(k, (0, 0, .1), 2.5, 2.1, FELD, FELD2, .42); fach(k, (1.2, 0, -1.4), 1.35, 1.0, 1.1); sdach(k, ROHR, (1.2, 1.0, -1.4), 1.35, 1.1, .85, .14, .16, 0, 4, .3, KANTE); scheunentor(k, (1.2, .02, -.848), .54, .56); stand31(k, (-1.25, 0, -1.2), .15, 'kartoffel'); stand31(k, (-1.55, 0, .45), PI / 2 - .2, 'topf'); stand31(k, (1.55, 0, .6), -PI / 2 + .2, 'tuch'); pumpe(k, (0, 0, -1.5), 0, 1.05); loren(k, (.95, 0, 1.75), .2, (0xd8b06a, 0xc8a05a)); [sck(k, p, 1.1) for p in ((-.9, 0, 1.7), (-.65, 0, 1.8))]; [lt31(k, p, r, c, 1., q) for p, r, c, q in (((-.85, 0, -.4), PI, T, 'drei'), ((.6, 0, .6), 1.5, 0x9a5a4a, 'frau'), ((-.6, 0, .7), -1.6, 0x5a7a5a, 'frau'))]; [gans(k, (x, 0, 1.3), r) for x, r in ((.1, .4), (.3, 1.2))]; [flagge31(k, (x, 0, z), 1.8, .48, .42, r) for x, z, r in ((-2.0, -.45, .01), (2.05, -.4, PI))]; k.mark('spots', (0, 0, 1.95), PI)
def n31_market_1(k):                                                    # Packhof: Putzbau mit Kolonnade, Stände, Waage, Handelswagen
    bod(k, 4.45, 4.45, PFL2); pfl(k, (0, 0, .75), 3.7, 2.0, PFL1, PFL2, .44); palais(k, (0, 0, -1.35), 3.5, 1.42, 1.2, .95, 0, 0xecd9a8, 2, 7, 1.1, False, 4, ZR, 2, .44)
    with k.at((0, 0, -.55)): bx(k, SOC, (0, 0, -.05), (3.5, .08, .42)); [saeule(k, (x, .08, .08), .62, .045, WP) for x in (-1.65, -1.2, -.75, -.3, .3, .75, 1.2, 1.65)]; bx(k, WP, (0, .7, -.03), (3.6, .08, .36)); bx(k, T, (0, .78, -.03), (3.5, .035, .3))
    tuer31(k, (0, .02, -.648), .4, .52, 0, False, 0); stand31(k, (-1.45, 0, .75), .3, 'topf'); stand31(k, (1.45, 0, .75), -.3, 'tuch')
    with k.at((0, 0, .85)): lat(k, [(.2, 0), (.18, .1)], SOC, 8); k.rod(GUSS, (0, .1, 0), (0, 1.0, 0), .035, 6); k.rod(GOLD, (-.42, .95, 0), (.42, .95, 0), .022, 5); [([k.rod(ROPE, (e * .4, .95, 0), (e * .4 + math.sin(a) * .13, .46, math.cos(a) * .13), .008, 3) for a in (0, 2.1, 4.2)], lat(k, [(.09, .42), (.16, .47)], GOLD, 8, (e * .4, 0, 0), cap=BRONZE)) for e in (1, -1)]; k.ball(GOLD, (0, 1.04, 0), .05, 0); sck(k, (.4, .47, 0), .55); bx(k, GUSS, (-.4, .47, 0), (.12, .12, .12))
    [bar(k, (x, 0, z), .95) for x, z in ((-1.75, 1.7), (-1.5, 1.8))]; [ballen(k, (x, 0, z), 1.0) for x, z in ((1.6, 1.75), (1.25, 1.85))]; [lt31(k, p, r, c, 1., q) for p, r, c, q in (((.55, 0, .35), .5, T, 'drei'), ((-.65, 0, 1.55), 2.4, 0x9a5a7a, 'frau'), ((.7, 0, 1.5), -2., PBL, 'drei'))]; [flagge31(k, (x, 0, -.1), 2.0, .48, .44, r) for x, r in ((-2.08, .01), (2.08, PI))]; k.mark('spots', (0, 0, 1.85), PI)
def kreuzgrab(k, p): x, y, z = p; bx(k, GUSS, p, (.04, .34, .04)); bx(k, GUSS, (x, y + .2, z), (.18, .045, .04)); bx(k, SOC, p, (.16, .06, .12))
def n31_temple_0(k):                                                    # Feldsteinkirche der Mark: Granitquader, Staffelgiebel aus Backstein, Bretterturm mit Schindelhelm, Friedhof
    bod(k, 4.45, 4.45, MARK); pfl(k, (0, 0, 1.1), .8, 1.6, FELD, FELD2, .3)
    with k.at((0, 0, -.7)):
        bruch(k, (0, 0, 0), 1.7, 1.2, 2.3, 0, 0xa79f92, 46); [bx(k, BACK, (x * .85, .1 + i * .27, z * 1.15), (.11 if i % 2 else .19, .17, .19 if i % 2 else .11)) for x in (1, -1) for z in (1, -1) for i in range(4)]; rf(k, ZD, (0, 1.19, 0), 2.15, 1.7, 1.15, .14, PI / 2, 5, .28, STR2, None, .0); pfeilergiebel(k, (0, 1.2, -1.08), 1.74, 1.2, PI, 5, .14, BACK, False)
        [blende(k, (s * .854, .42, z), .2, .62, s * PI / 2, True) for s in (1, -1) for z in (-.75, 0, .75)]
        bruch(k, (0, 0, 1.0), 1.75, 1.75, .7, 0, 0xa79f92, 26); [bx(k, BACK, (x * .87, .1 + i * .3, 1.33), (.11 if i % 2 else .2, .18, .13)) for x in (1, -1) for i in range(5)]; arch31(k, (0, .5, 1.375), .22); qd(k, 0x3a2a22, (0, .02, 1.352), (.44, .5)); disc_half(k, 0x3a2a22, (0, .5, 1.352), .22, 8); btor(k, (0, .02, 1.345), .32, .54, 0, T, BACK2); [blende(k, (x, .9, 1.352), .18, .5, 0, x == 0) for x in (-.5, 0, .5)]; [behang31(k, (e * .56, .82, 1.37), .2, .5) for e in (1, -1)]
        for i in range(7): bx(k, mix(BLK2, EICH2, k.R()), (-.66 + i * .22, 1.75, 1.0), (.21, .85, .62)); 
        [qd(k, WP, (x, 2.1, 1.313), (.2, .3)) for x in (-.3, .3)]; [qd(k, 0x2a211c, (x, 2.13, 1.317), (.13, .24)) for x in (-.3, .3)]; wf(k, ZD, (0, 2.6, 1.0), 1.56, .64, .55, .1, 0, 3, .26, lambda u, j, i: j == 0, None, .4)
        spitzhelm(k, (0, 3.02, 1.0), .36, .95, ZD, .08, 3, None, True)
    [kreuzgrab(k, (x, 0, z)) for x, z in ((-1.5, .3), (-1.75, .7), (-1.4, 1.0), (-1.8, -.1))]; lat31(k, (-2.05, 1.6), (-.6, 1.75), .3); lat31(k, (.6, 1.75), (2.05, 1.6), .3); [kiefer(k, (x, 0, z), s) for x, z, s in ((1.75, -1.6, 1.4), (1.7, -.4, 1.1), (-1.75, -1.6, 1.25))]; lt31(k, (1.1, 0, 1.1), -.6, 0x2f2c30, 1.); flagge31(k, (2.0, 0, .65), 1.7, .44, .4, PI); k.mark('spots', (0, 0, 2.05), PI)
def n31_temple_1(k):                                                    # Kuppelkirche am Markt: Zentralbau mit Säulenvorhalle, hohem Tambour und Kupferkuppel
    bod(k, 4.45, 4.45, KIES); pfl(k, (0, 0, 1.3), 2.2, 1.5, PFL1, PFL2, .4)
    with k.at((0, 0, -.65)):
        for w, d in ((2.7, 1.35), (1.35, 2.5)): bx(k, SOC, (0, 0, 0), (w + .08, .14, d + .08)); bx(k, OCK, (0, .14, 0), (w, 1.3, d)); [bx(k, WP, (x * (w / 2 - .03), .14, z * (d / 2 - .03)), (.13, 1.25, .13)) for x in (1, -1) for z in (1, -1)]; bx(k, WP, (0, 1.38, 0), (w + .14, .09, d + .14))
        [bx(k, OCK2, (x * .78, .1, z * .78), (.42, 1.3, .42), (0, PI / 4, 0)) for x in (1, -1) for z in (1, -1)]
        for a in range(4):
            with k.at((0, 0, 0), a * PI / 2): D = 1.35 if a % 2 else 1.25; rf(k, ZR, (0, 1.46, D / 2 + .2), D, 1.35, .42, .06, PI / 2, 2, .28, None, None, .0, None); dreieck(k, (0, 1.45, D + .03 + (.3 if a == 0 else 0)), 1.35, .46, .5 if a else .7, 0, ZR, a != 2); a and [fenster(k, (x, .45, D), .2, .6, 0, 1) for x in (-.33, .33)]
        with k.at((0, 0, 1.25)): bx(k, SOC, (0, 0, .15), (1.45, .14, .36)); [saeule(k, (x, .14, .2), 1.24, .06, WP) for x in (-.6, -.24, .24, .6)]; tuer31(k, (0, .12, 0), .38, .72, 0, True, 0); stu(k, (0, 0, .33), 1.2, 3, .1, .045, SOC)
        [bx(k, WP, (0, 1.5, 0), (1.3, .55, 1.3))]; kuppel31(k, (0, 2.0, 0), .66, .8)
    [formbaum(k, (e * x, 0, z), .95, 'kegel') for e in (1, -1) for x, z in ((1.05, .85), (1.75, .75))]; [behang31(k, (e * .47, 1.2, .615), .18, .55) for e in ()]; [flagge31(k, (e * 2.0, 0, .3), 1.8, .46, .42, .01 if e < 0 else PI) for e in (1, -1)]; lt31(k, (-.7, 0, 1.4), .5, 0x2f2c30); lt31(k, (.75, 0, 1.6), -.7, 0x9a5a7a, .95, 'frau'); [laterne31(k, (e * 1.5, 0, 1.75), .85) for e in (1, -1)]; k.mark('spots', (0, 0, 2.05), PI)
def n31_siege_0(k):                                                     # Stückgießerei: Backsteinofen mit Glut, Ziegelhalle, Rohre auf Böcken, Mörser, Feldgeschütz
    bod(k, 4.45, 4.45, PFL2); scheune(k, (-.85, 0, -1.3), 2.3, 1.05, 1.15, ZR)
    with k.at((1.15, 0, -1.25)): back(k, (0, 0, 0), 1.15, 1.0, 1.1, 0, 12); bx(k, WP2, (0, 1.0, 0), (1.22, .06, 1.17)); k.add([(-.5, 1.06, .48), (.5, 1.06, .48), (.5, 1.06, -.48), (-.5, 1.06, -.48), (-.17, 1.65, .17), (.17, 1.65, .17), (.17, 1.65, -.17), (-.17, 1.65, -.17)], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], BACK2, jit=.04); bx(k, BACK, (0, 1.6, 0), (.32, .85, .32)); bx(k, T, (0, 2.1, 0), (.34, .07, .34)); bx(k, BACK2, (0, 2.45, 0), (.4, .07, .4)); bx(k, 0x17120f, (0, 2.52, 0), (.22, .01, .22)); arch31(k, (0, .42, .56), .24, WP2); qd(k, 0x2b1f16, (0, .1, .555), (.46, .34)); disc_half(k, 0x2b1f16, (0, .43, .555), .23, 8); qd(k, 0xff9a3c, (0, .12, .56), (.32, .28), 'g'); k.mark('smoke', (0, 2.6, 0)); k.mark('fire', (0, .2, .56))
    [(k.rod(BRONZE, (-1.7, .3, z), (-.6, .33, z), .11, 9, .72), [bx(k, EICH2, (x, 0, z), (.12, .22, .3)) for x in (-1.45, -.8)]) for z in (-1.45, -1.05)]; kanone31(k, (.95, 0, .4), -.3, 1.25); moerser(k, (-1.25, 0, .8), .2, 1.25); moerser(k, (-.5, 0, .85), .1, 1.05); kugeln(k, (1.65, 0, 1.2), 3); brt(k, (-1.4, 0, 1.75), 3, .4, .9, .1); lt31(k, (.3, 0, -.3), .6, T); lt31(k, (.2, 0, 1.5), -2.2, 0x7a5a42); [flagge31(k, (x, 0, -.3), 1.9, .5, .44, r) for x, r in ((-2.08, .01), (2.08, PI))]; k.mark('spots', (.1, 0, 1.75), PI)
# ====================================================================== kleine Bauten
def n31_tower_0(k):                                                     # Warte: Feldsteinsockel, Backsteinschaft mit Blenden, auskragende Fachwerkstube
    bod(k, 2.85, 2.85, MARK); bruch(k, (0, 0, -.1), 1.3, .55, 1.3, 0, FELD, 20); back(k, (0, .4, -.1), 1.12, 1.15, 1.12, 0, 14)
    for a in (0, PI / 2, PI, -PI / 2):
        with k.at((0, 0, -.1), a): [blende(k, (x, .75, .56), .2, .55) for x in (-.3, .3)]; qd(k, 0x241c18, (0, .85, .564), (.07, .28)); [k.beam(BLK, (x, 1.4, .56), (x, 1.58, .74), .07, .07, 0) for x in (-.45, 0, .45)]
    with k.at((0, 0, -.1)): bx(k, BLK, (0, 1.55, 0), (1.56, .07, 1.56), ohne=()); fach(k, (0, 1.6, 0), 1.46, .62, 1.46, 0, BACK, WP, .03, True, .36); [laden31(k, (math.sin(a) * .74 + math.cos(a) * x, 1.83, math.cos(a) * .74 - math.sin(a) * x), .15, .18, a, False) for a in (0, PI / 2, -PI / 2, PI) for x in (-.35, .35)]; spitzhelm(k, (0, 2.24, 0), 1.46, 1.05, ZR, .16, 4, SAUM_)
    btor(k, (0, .02, .56), .3, .46); schild31(k, (0, 1.9, .66), .12); trommel(k, (.75, 0, .85), .9); flagge31(k, (1.18, 0, .5), 1.6, .42, .38, PI); kugeln(k, (-.85, 0, .85), 2); kiefer(k, (-1.1, 0, -1.1), .8); k.mark('spots', (0, 0, 1.25), PI)
def n31_tower_1(k):                                                     # Stadtturm im Barock: Quaderfuß mit Geschützpforten, Pilaster, Uhr, Kupferhaube
    bod(k, 2.85, 2.85, PFL2); pfl(k, (0, 0, .95), 1.6, .6, PFL1, PFL2, .34)
    with k.at((0, 0, -.1)):
        stumpf(k, SOC, (0, 0, 0), 1.62, 1.62, 1.46, 1.46, .72); [bx(k, SOC2, (0, y, 0), (1.62 - y * .2, .02, 1.62 - y * .2)) for y in (.24, .48)]; bx(k, WP, (0, .72, 0), (1.54, .07, 1.54)); bx(k, OCK, (0, .79, 0), (1.26, 1.5, 1.26)); [bx(k, WP, (x * .6, .79, z * .6), (.15, 1.46, .15)) for x in (1, -1) for z in (1, -1)]; bx(k, WP, (0, 2.24, 0), (1.44, .09, 1.44)); bx(k, WP, (0, 1.5, 0), (1.31, .05, 1.31))
        for a in range(4):
            with k.at((0, 0, 0), a * PI / 2): a and (qd(k, 0x1f1a18, (0, .26, .775), (.3, .24)), k.rod(BRONZE, (0, .38, .6), (0, .4, .95), .065, 8, .85)); fenster(k, (0, .96, .63), .2, .38, 0, 3); uhr31(k, (0, 1.88, .632), .25)
        mansard(k, (0, 2.33, 0), 1.26, 1.26, .62, ZR, .12, 2, .3); kuppel_ = lat(k, [(.4, 2.86), (.36, 3.2), (.44, 3.24), (.43, 3.32), (.36, 3.5), (.16, 3.68), (.1, 3.74), (.09, 3.86), (0, 4.05)], [WP, WP, T, KUP, KUP, KUP2, WP, KUP], 8, ph=PI / 8); [qd8(k, GLOW, i, .355, 2.95, .13, .2) for i in range(0, 8, 2)]; k.ball(GOLD, (0, 4.07, 0), .05, 0)
    tuer31(k, (0, 0, .69), .34, .46, 0, False, 2); [flagge31(k, (x, 0, .85), 1.55, .4, .36, r) for x, r in ((-1.2, .01), (1.2, PI))]; lt31(k, (.6, 0, .95), 0, T, 1., 'mitra', True); k.mark('spots', (0, 0, 1.25), PI)
def uhr31(k, p, r=.2, ry=0):
    """Turmuhr: Goldring, weißes Blatt, zwölf Striche, Zeiger"""
    with k.at(p, ry): rng(k, GOLD, (0, 0, 0), r, .03, 14); disc(k, KREIDE, (0, 0, .033), r * .86, 14); [disc(k, 0x2a2420, (math.sin(a) * r * .7, math.cos(a) * r * .7, .037), r * .07, 4) for a in [i / 12 * TAU for i in range(12)]]; k.beam(0x2a2420, (0, -.1 * r, .04), (.36 * r, .36 * r, .04), r * .09, .008, 0); k.beam(0x2a2420, (0, -.14 * r, .042), (-.16 * r, .68 * r, .042), r * .07, .008, 0)
def n31_arms_0(k):                                                      # Gewehrmanufaktur: Fachwerkwerkstatt mit Esse, Amboss, Gewehrständer, Küriss
    bod(k, 2.85, 2.85, PFL2); fach(k, (-.3, 0, -.75), 1.6, 1.0, 1.0); sdach(k, ZR, (-.3, 1.0, -.75), 1.6, 1.0, .72, .18, .12, 0, 4, .28, KANTE, WP, False); qd(k, 0x2b1f16, (.1, .06, -.224), (.66, .6)); [pl(k, BLK, (.1 + e * .36, .02, -.25), (.07, .68, .04)) for e in (1, -1)]; pl(k, BLK, (.1, .66, -.25), (.8, .07, .05)); qd(k, 0xff9a3c, (.1, .12, -.22), (.3, .22), 'g'); k.mark('fire', (.1, .2, -.2)); laden31(k, (-.72, .4, -.248), .17, .22)
    back(k, (.85, 0, -.8), .55, 1.45, .6, 0, 8); bx(k, BACK, (.85, 1.45, -.8), (.36, .75, .36)); bx(k, T, (.85, 1.95, -.8), (.38, .06, .38)); bx(k, BACK2, (.85, 2.2, -.8), (.44, .07, .44)); bx(k, 0x17120f, (.85, 2.27, -.8), (.24, .01, .24)); k.mark('smoke', (.85, 2.4, -.8))
    k.cyl(EICH2, (.2, 0, .35), .13, .24, 7); bx(k, GUSS, (.2, .24, .35), (.12, .07, .12)); bx(k, GUSS, (.2, .31, .35), (.36, .09, .15)); k.cone(GUSS, (.38, .36, .35), .05, .15, 5, (0, 0, -PI / 2)); [bx(k, EICH2, (-.95 + e * .32, 0, .45), (.05, .5, .05)) for e in (1, -1)]; bx(k, EICH, (-.95, .46, .45), (.74, .05, .07)); [(k.rod(EICH2, (-1.2 + i * .12, .02, .6), (-1.2 + i * .12, .4, .48), .02, 4), k.rod(0x9aa1a7, (-1.2 + i * .12, .36, .49), (-1.2 + i * .12, .78, .38), .012, 4)) for i in range(5)]
    with k.at((.95, 0, .35)): k.rod(EICH2, (0, 0, 0), (0, .36, 0), .03, 4); lat(k, [(.09, .3), (.14, .42), (.13, .58), (.06, .64)], 0x8d949c, 8, s=(1, 1, .8)); schild31(k, (0, .47, .108), .045)
    gewehre(k, (-.55, 0, .95), .9); bar(k, (1.15, 0, -.15), .8); lt31(k, (.25, 0, .72), PI, 0x7a5a42); flagge31(k, (1.22, 0, .85), 1.5, .4, .36, PI); k.mark('spots', (0, 0, 1.2), PI)
def n31_know_0(k):                                                      # Akademie der Wissenschaften: Säulenrisalit, Sternwartenkuppel, Himmelsglobus, Fernrohr, Buch
    bod(k, 2.85, 2.85, KIES); pfl(k, (0, 0, .85), 2.3, .75, PFL1, PFL2, .36); palais(k, (0, 0, -.5), 2.1, 1.25, 1.25, .75, 0, 0xecd9a8, 2, 5, .8, True, 0, ZR, 2, .34, 0, .08, 0, True); kuppel31(k, (0, 1.85, -.5), .33, .38, figur=False); bx(k, WP, (0, 1.72, -.5), (.8, .16, .7))
    with k.at((.95, 0, .65)): lat(k, [(.14, 0), (.12, .08), (.05, .12), (.05, .36)], GUSS, 7); k.ball(PBL, (0, .56, 0), .19, 1); rng_(k, GOLD, (0, .56, 0), .225); [k.ball(GOLD, (math.sin(a) * .185, .56 + b, math.cos(a) * .185), .018, 0) for a, b in ((.2, .05), (.8, -.04), (-.5, .08), (-1., -.03))]
    with k.at((-.95, 0, .65), .5): [k.rod(EICH2, (0, .5, 0), (math.sin(a) * .2, 0, math.cos(a) * .2), .018, 4) for a in (0, 2.1, 4.2)]; k.rod(GOLD, (0, .44, -.22), (0, .76, .3), .045, 7, 1.25); k.rod(T, (0, .52, -.09), (0, .6, .04), .056, 7, m='t')
    book(k, (.42, .3, .85), .8, -.2); bx(k, WP, (.42, 0, .85), (.22, .3, .2)); lt31(k, (-.35, 0, .85), .5, PBL); flagge31(k, (-1.25, 0, .15), 1.6, .4, .36, .01); laterne31(k, (1.22, 0, .1), .8); k.mark('spots', (0, 0, 1.2), PI)
def rng_(k, c, p, r):
    x, y, z = p; n = 12; P = [(x + math.cos(i / n * TAU) * r, y + math.sin(i / n * TAU) * r * .92, z + math.sin(i / n * TAU) * r * .4) for i in range(n + 1)]; k.tube(c, P, .014, 3)
# ====================================================================== Festung
def wall31(k, a, b, h=.95, t=.62):
    """Festungswall: Ziegelböschung, Kordonstein, Erdbrustwehr mit Rasen (a, b in x/z)"""
    L = math.dist(a, b); r = math.atan2(-(b[1] - a[1]), b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r): stumpf(k, BACK, (0, 0, 0), L, t + .16, L, t, h * .78); bx(k, WP2, (0, h * .78, 0), (L, .06, t + .08)); stumpf(k, 0x7c9148, (0, h * .78 + .06, 0), L, t, L, t * .5, h * .22); [pl(k, mix(BACK, k.pick((BACK2, BACK3)), .8), (k.R(-.45, .45) * L, k.R(.05, h * .3), e * (t / 2 + .055)), (.16, .055, .012), 0 if e > 0 else PI) for e in (1, -1) for _ in range(int(L * 3))]
def bastion(k, p, ry, s=1., h=1.05):
    """Fünfeckige Bastion mit Geschütz und Wachttürmchen; Spitze zeigt nach +z"""
    with k.at(p, ry, s):
        P = [(-.62, -.45), (.62, -.45), (.78, .2), (0, .95), (-.78, .2)]; n = 5; f = lambda q, y: [(x * q, y, z * q) for x, z in P]; F = [(i, (i + 1) % n, n + (i + 1) % n, n + i)[::-1] for i in range(n)]
        for q0, y0, q1, y1, c in ((1.1, 0, 1.0, h * .8, BACK), (1.06, h * .8, 1.06, h * .8 + .07, WP2), (1.0, h * .8 + .07, .82, h, 0x7c9148)): k.add(f(q0, y0) + f(q1, y1), F, c, jit=.05)
        k.add(f(1.06, h * .8 + .07), [tuple(range(n))[::-1]], WP2, jit=0); k.add(f(.82, h), [tuple(range(n))[::-1]], 0x8a9a52, jit=0); [bx(k, SOC, (x * 1.02, .1 + i * .27, z * 1.02), (.14, .17, .14), (0, PI / 4, 0)) for x, z in P[2:] for i in range(3)]
        with k.at((0, h * .8 + .1, .86)): lat(k, [(.09, -.12), (.15, .02), (.15, .3), (.18, .32)], [WP2, WP, WP2], 8); k.cone(ZR[0], (0, .32, 0), .2, .24, 8); k.ball(GOLD, (0, .58, 0), .03, 0); qd(k, 0x1f1a18, (0, .1, .142), (.05, .13))
        kanone31(k, (0, h, .1), 0, .8)
def n31_castle_0(k):                                                    # Zitadelle: vier Bastionen mit Geschützen, Ziegelwälle, Kommandantenhaus, runder Backsteinturm, Barocktor
    bod(k, 6.0, 6.0, mix(MARK, KIES, .5)); pfl(k, (0, 0, .5), 2.4, 2.6, PFL1, PFL2, .48)
    wall31(k, (-1.75, 2.15), (-.62, 2.15)); wall31(k, (.62, 2.15), (1.75, 2.15)); wall31(k, (-2.2, -1.7), (-2.2, 1.6)); wall31(k, (2.2, -1.7), (2.2, 1.6)); wall31(k, (-1.75, -2.2), (1.75, -2.2))
    [bastion(k, (x * 2.1, 0, z * 2.1), math.atan2(x, z), .92) for x in (1, -1) for z in (1, -1)]
    with k.at((0, 0, 2.2)):                                             # Tor
        [bx(k, OCK, (e * .5, 0, 0), (.4, 1.35, .78)) for e in (1, -1)]; bx(k, OCK, (0, .95, 0), (1.3, .42, .78)); [([bx(k, WP, (x, 0, e * .41), (.12, 1.3, .06)) for x in (-.62, -.38, .38, .62)], arch31(k, (0, .74, e * .4 if e > 0 else -.4), .3, WP2, 9, .1 if e > 0 else -.1)) for e in (1, -1)]; qd(k, 0x241c18, (0, .02, -.1), (.62, 1.0)); [k.rod(GUSS, (x, .02, .22), (x, .98, .22), .018, 4) for x in (-.21, -.07, .07, .21)]; bx(k, WP, (0, 1.33, 0), (1.45, .09, .95)); dreieck(k, (0, 1.42, .4), 1.25, .4, .85, 0, ZR); [trophae(k, (e * .62, 1.42, .3), .8) for e in (1, -1)]
    with k.at((-1.0, 0, -1.05)):                                        # Turm
        rturm(k, (0, 0, 0), .72, 3.1, BACK, 14, True, .22, 22); [blende(k, (math.sin(a) * .69, 1.7, math.cos(a) * .69), .2, .7, a, i % 2 == 0) for i, a in enumerate([j / 8 * TAU for j in range(8)])]; [lat(k, [(.712, y), (.71, y + .07)], WP2, 14, cap=False) for y in (1.5,)]; cf(k, ZR, (0, 3.08, 0), .62, .75, 10, 3, SAUM_, 0, None); flagge31(k, (0, 3.75, 0), 1.0, .5, .42, .01); schild31(k, (0, 1.15, .72), .2)
    palais(k, (.92, 0, -1.15), 1.9, 1.45, 1.35, .95, 0, OCK, 2, 5, .75, True, 2, ZR, 2, .34); schorn(k, (1.35, 2.0, -1.3), .5, .2); kanone31(k, (1.1, 0, .6), 0, 1.0); kugeln(k, (.55, 0, .45), 3); moerser(k, (-1.1, 0, .75), 0, 1.05); [lt31(k, (e * .38, 0, 1.35), 0, T, 1.05, 'mitra', True) for e in (1, -1)]; trommel(k, (-.5, 0, .7)); lt31(k, (.1, 0, .35), .3, T); k.mark('spots', (0, 0, 2.85), PI)
def trophae(k, p, s=1.):
    """Waffentrophäe aus Sandstein: Harnisch, Helm, Fahnen"""
    with k.at(p, 0, s): lat(k, [(.08, 0), (.11, .12), (.1, .24), (.04, .3)], WP2, 7); k.ball(WP2, (0, .36, 0), .06, 0); k.cone(T, (0, .4, -.02), .035, .13, 4, (-.4, 0, 0), m='t'); [k.rod(GOLD, (e * .02, .02, -.03), (e * .24, .46, -.05), .014, 3) for e in (1, -1)]; [k.add([(e * .24, .45, -.05), (e * .1, .2, -.045), (e * .26, .16, -.05), (e * .32, .34, -.05)], [(0, 1, 2, 3), (3, 2, 1, 0)], T, 't') for e in (1, -1)]
def n31_store_0(k):                                                     # Kornspeicher: hohes Fachwerk mit Ladeluken und Kranbalken, Kartoffelkarren, Säcke
    bod(k, 4.4, 2.9, MARK); pfl(k, (0, 0, .6), 3.2, .8, FELD, FELD2, .38); fach(k, (-.85, 0, -.5), 2.1, 1.6, 1.35, 0, BACK, WP); [pl(k, BLK, (-.85, 1.02, .175), (2.1, .05, .026))]; sdach(k, ZR, (-.85, 1.6, -.5), 2.1, 1.35, .95, .12, .14, 0, 5, .28, STR2, WP, True); scheunentor(k, (-.85, .02, .18), .64, .66); btor(k, (-.85, .98, .18), .36, .42); [laden31(k, (x, y, .178), .16, .2, 0, True) for x in (-1.55, -.15) for y in (.36, 1.1)]; [laden31(k, (x, y, -1.178), .16, .2, PI) for x in (-1.4, -.3) for y in (.36, 1.1)]; k.beam(BLK, (-.85, 1.72, -.2), (-.85, 1.72, .75), .08, .08, 0); k.rod(ROPE, (-.85, 1.7, .7), (-.85, .95, .7), .013, 4); ballen(k, (-.85, .76, .7), .85)
    fach(k, (1.0, 0, -.65), 1.15, .78, 1.05); kwd(k, ZD, (1.0, .78, -.65), 1.15, 1.05, .7, .16, .12, 0, .6, 3, .28, None); btor(k, (1.0, .02, -.122), .36, .5); loren(k, (1.25, 0, .85), .15, (0xd8b06a, 0xc8a05a), 1.1); [sck(k, p, 1.15) for p in ((.1, 0, .55), (.35, 0, .45), (.2, 0, .85))]; [bar(k, (x, 0, z), .9) for x, z in ((1.85, -.35), (1.9, -.05))]; lt31(k, (-.2, 0, .95), .5, T); flagge31(k, (-2.05, 0, .5), 1.6, .44, .38, .01); k.mark('spots', (.3, 0, 1.2), PI)
def n31_wood_0(k):                                                      # Sägemühle an der Spree: Wasserrad, offene Halle, Kiefernstämme, Bretter
    bod(k, 4.4, 2.9, MARK); wasser(k, (-1.75, 0, 0), .5, 2.1, 0x4f93a8, 0x86bccb); scheune(k, (-.45, 0, -.65), 1.75, .95, 1.1, ROHR)
    with k.at((-1.62, .5, -.6)): [k.beam(EICH, (e * .1, math.cos(a) * .5, math.sin(a) * .5), (e * .1, math.cos(a + TAU / 8) * .5, math.sin(a + TAU / 8) * .5), .04, .07, 0) for a in [i / 8 * TAU for i in range(8)] for e in (1, -1)]; [k.beam(EICH2, (0, math.cos(a) * .4, math.sin(a) * .4), (0, math.cos(a) * .56, math.sin(a) * .56), .24, .03, 0) for a in [i / 8 * TAU for i in range(8)]]; [k.beam(EICH2, (0, math.cos(a) * .5, math.sin(a) * .5), (0, -math.cos(a) * .5, -math.sin(a) * .5), .05, .05, 0) for a in (0, PI / 2)]; k.rod(BLK2, (-.16, 0, 0), (.4, 0, 0), .05, 6)
    lg(k, (-.45, .22, -.55), 1.2, .12, 0, 0x9a5f3c); [bx(k, EICH2, (x, 0, -.55), (.12, .22, .3)) for x in (-.85, -.05)]; [bx(k, STEEL, (-.35, .3, -.55), (.02, .5, .1))]; stp(k, (1.25, 0, -.65), 3, 4, 1.3, .12, 0, 0x9a5f3c, EICH); brt(k, (1.35, 0, .55), 4, .5, 1.1, .1); axe(k, (.55, .0, .75), 0, .3, .5); lt31(k, (.35, 0, .5), 1.2, T); lt31(k, (-.6, 0, .45), -.4, 0x7a5a42); flagge31(k, (2.0, 0, .05), 1.6, .44, .38, PI); [kiefer(k, (x, 0, z), s) for x, z, s in ((.55, -1.15, 1.2), (.2, -1.25, .95))]; k.mark('spots', (0, 0, 1.0), PI)
def n31_stone_0(k):                                                     # Ziegelei am Kalkbruch: helle Felswand, runder Brennofen, Ziegelstapel, Kran
    bod(k, 4.4, 2.9, mix(MARK, WP2, .35)); [k.rock(mix(0xd9d2c0, 0xb9b1a0, k.R()), (x, .05, z), d, 13) for x, z, d in ((-1.5, -.85, (.6, 1.15, .5)), (-.7, -1.05, (.65, .8, .4)), (-1.8, -.1, (.32, .5, .4)))]; [bx(k, mix(0xd9d2c0, SOC, k.R()), (x, y, z), (.36, .22, .26)) for x, y, z in ((-1.2, 0, .5), (-.8, 0, .55), (-1.0, .22, .52))]
    with k.at((.35, 0, -.75)): lat(k, [(.58, 0), (.58, .6), (.46, .95), (.2, 1.2), (.17, 1.55), (.22, 1.58), (.22, 1.66)], [BACK, BACK3, BACK, BACK2, WP2, BACK2], 12, cap=0x17120f); lat(k, [(.595, .5), (.595, .57)], T, 12, cap=False); arch31(k, (0, .34, .6), .17, WP2); qd(k, 0x2b1f16, (0, .04, .59), (.34, .3)); qd(k, 0xff9a3c, (0, .06, .596), (.22, .2), 'g'); k.mark('smoke', (0, 1.75, 0)); k.mark('fire', (0, .15, .6))
    [[bx(k, mix(BACK, BACK3, k.R()), (x + (i % 2) * .02, i * .075, z), (.42, .07, .24)) for i in range(n)] for x, z, n in ((1.35, -.35, 7), (1.85, -.35, 5), (1.35, -.7, 6))]; loren(k, (.95, 0, .55), .35, (BACK, BACK3)); lt31(k, (.3, 0, .55), .9, T); lt31(k, (-.35, 0, .25), -1.5, 0x7a5a42); bx(k, 0xb08a5a, (1.75, 0, .75), (.62, .05, .4)); [bx(k, BACK3, (1.55 + (i % 4) * .13, .05, .66 + (i // 4) * .16), (.1, .04, .12)) for i in range(8)]; flagge31(k, (2.05, 0, .25), 1.6, .44, .38, PI); kiefer(k, (1.95, 0, -1.15), 1.05); k.mark('spots', (.4, 0, 1.1), PI)
def kahn31(k, p, ry=0, s=1., segel=True):
    """Oderkahn: flacher Lastkahn, Sprietsegel in Spielerfarbe"""
    with k.at(p, ry, s):
        U = [(-.72, .17, .2), (-.45, .24, .12), (0, .26, .11), (.42, .22, .14), (.74, .13, .28)]; V = []
        for z, w, y in U: V += [(-w, y, z), (w, y, z), (-w * .8, -.12 + max(0, z - .4) * .55, z * .94), (w * .8, -.12 + max(0, z - .4) * .55, z * .94)]
        k.add(V, [f for i in range(4) for a in (i * 4,) for f in ((a, a + 2, a + 6, a + 4), (a + 1, a + 5, a + 7, a + 3), (a, a + 4, a + 5, a + 1))] + [(0, 1, 3, 2), (16, 18, 19, 17)], EICH2, jit=.05); [k.tube(T, [(e * w, y + .01, z) for z, w, y in U], .022, 4, m='t') for e in (1, -1)]; bx(k, 0xd8b06a, (0, .11, -.1), (.3, .1, .34)); bx(k, BACK, (0, .11, -.5), (.26, .16, .2)); bx(k, WP, (0, .27, -.5), (.3, .03, .24))
        if segel: k.rod(EICH, (0, .1, .25), (0, 1.1, .25), .022, 5); k.rod(EICH2, (0, .35, .25), (.02, 1.15, -.35), .014, 4); k.add([(0, 1.05, .23), (.0, .4, .23), (.09, .42, -.38), (.02, 1.12, -.34)], [(0, 1, 2, 3), (3, 2, 1, 0)], T, 't', jit=0); k.add([(.03, .72, .05), (.055, .72, -.16), (.03, .9, -.1)], [(0, 1, 2), (2, 1, 0)], WP, jit=0)
def n31_harbor_0(k):                                                    # Hafen: Speicher mit Glockengiebeln, Tretkran, zwei Stege, Oderkähne
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, PFL2)
    see(k); bx(k, FELD, (0, -.45, -.25), (4.35, .65, 1.05)); pfl(k, (0, 0, -.25), 4.25, 1.0, PFL1, PFL2, .4, .205); [steg(k, x, .7, .25, 2.7, (EICH, 0xa58258), EICH2) for x in (-1.45, .45)]; stu(k, (1.5, -.45, .27), .5, 5, .1, .13, SOC)
    [hollaender(k, (x, 0, -1.75), .95, h, 1.35, .85, 0, 0., 2, c) for x, h, c in ((-1.6, 1.35, BACK), (-.62, 1.5, 0x9a4634))]
    with k.at((.95, 0, -1.7)): fach(k, (0, 0, 0), 1.15, 1.0, 1.05); sdach(k, ZR, (0, 1.0, 0), 1.05, 1.15, .6, .14, .1, PI / 2, 3, .26, KANTE, WP, False); btor(k, (-.25, .02, .528), .3, .5); k.beam(BLK, (.25, .85, .45), (.25, 1.45, 1.5), .11, .11, 0); k.beam(BLK, (.25, .55, .55), (.25, 1.15, 1.0), .08, .08, 0); k.rod(ROPE, (.25, 1.42, 1.45), (.25, .8, 1.45), .014, 4); ballen(k, (.25, .58, 1.45), .95); laden31(k, (0, 1.12, .54), .15, .18, 0, False)
    kahn31(k, (-.5, -.3, 1.5), .05, 1.2); kahn31(k, (1.5, -.3, 1.95), -.06, 1.0); [bar(k, (x, .2, z), .85) for x, z in ((-.85, -.45), (-.6, -.3))]; [ballen(k, (x, .2, -.4), .95) for x in (1.65, 1.95)]; laterne31(k, (-1.0, .2, .12), .8); lt31(k, (.3, .2, -.1), 0, T); lt31(k, (-1.5, .2, -.2), .4, T, 1., 'drei', True); [flagge31(k, (x, .2, .1), 1.6, .46, .4, r) for x, r in ((-2.02, .01), (2.02, PI))]; k.mark('spots', (-.4, .2, .1), PI)
# ====================================================================== Mauern und Tor
def n31_walls_c(k):                                                     # Pfosten: Backsteinpfeiler mit Sandsteinecken, Kugelhaube
    k.ao = .6; k.aos = .5; bx(k, SOC2, (0, 0, 0), (.74, .16, .74)); bx(k, BACK, (0, .16, 0), (.64, .86, .64)); [bx(k, SOC, (x * .3, .16 + i * .29, z * .3), (.1 if i % 2 else .16, .2, .16 if i % 2 else .1)) for x in (1, -1) for z in (1, -1) for i in range(3)]; bx(k, WP2, (0, 1.02, 0), (.76, .07, .76)); k.add([(-.33, 1.09, .33), (.33, 1.09, .33), (.33, 1.09, -.33), (-.33, 1.09, -.33), (0, 1.36, 0)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], T, 't', jit=.03); k.ball(WP2, (0, 1.42, 0), .1, 1); [qd_(k, 0x241c18, a) for a in (0, PI / 2, PI, -PI / 2)]
def qd_(k, c, a):
    with k.at((0, 0, 0), a): qd(k, c, (0, .5, .325), (.07, .24))
def n31_walls_a(k):                                                     # Mauerstück: Backstein mit Blendnischen und Sandsteinabdeckung
    k.ao = .6; k.aos = .35; bx(k, SOC2, (.375, 0, 0), (.75, .16, .5)); bx(k, BACK, (.375, .16, 0), (.75, .66, .38)); [pl(k, k.pick((BACK2, BACK3)), (x, y, e * .19), (.13, .05, .012), 0 if e > 0 else PI) for x, y in ((.08, .3), (.68, .24), (.38, .74), (.1, .72)) for e in (1, -1)]; [blende(k, (x, .28, e * .192), .17, .4, 0 if e > 0 else PI) for x in (.22, .53) for e in (1, -1)]; bx(k, WP2, (.375, .82, 0), (.75, .07, .48)); k.add([(0, .89, .2), (.75, .89, .2), (.75, 1.0, 0), (0, 1.0, 0), (.75, .89, -.2), (0, .89, -.2)], [(0, 1, 2, 3), (3, 2, 4, 5)], ZR[0], jit=.03)
def n31_gates(k):                                                       # Stadttor im Barock: Durchfahrt zwischen Säulenpaaren, Attika mit Trophäen, Adler
    bod(k, 4.4, 1.5, PFL2, 18); k.ao = .9; k.aos = .5
    for s in (1, -1):
        bx(k, SOC2, (s * 1.72, 0, 0), (1.06, .16, .5)); bx(k, BACK, (s * 1.72, .16, 0), (1.06, .66, .38)); [blende(k, (s * x, .28, e * .192), .17, .4, 0 if e > 0 else PI) for x in (1.45, 1.75, 2.05) for e in (1, -1)]; bx(k, WP2, (s * 1.72, .82, 0), (1.06, .07, .48)); k.add([(s * 1.2, .89, .2), (s * 2.24, .89, .2), (s * 2.24, 1.0, 0), (s * 1.2, 1.0, 0), (s * 2.24, .89, -.2), (s * 1.2, .89, -.2)], [f if s > 0 else f[::-1] for f in ((0, 1, 2, 3), (3, 2, 4, 5))], ZR[0], jit=.03)
        bx(k, SOC, (s * 1.03, 0, 0), (.5, .2, 1.06)); bx(k, OCK, (s * 1.03, .2, 0), (.46, 1.75, .86)); [saeule(k, (s * x, .18, e * .5), 1.62, .06, WP) for x in (.88, 1.18) for e in (1, -1)]; [fenster(k, (s * 1.262, .55, 0), .2, .4, s * PI / 2, 2)]
    [(arch31(k, (0, 1.0, e * .46 if e > 0 else -.46), .6, WP2, 11, .06 * e), k.add([(-.82, 1.95, e * .431), (-.82, 1.0, e * .431)] + [(math.cos(PI - i / 10 * PI) * .8, 1.0 + math.sin(i / 10 * PI) * .8, e * .431) for i in range(11)] + [(.82, 1.0, e * .431), (.82, 1.95, e * .431)], [f if e > 0 else f[::-1] for f in [(0, 1, 2, 3), (0, 3, 4), (0, 4, 5), (0, 5, 6), (0, 6, 7, 14), (14, 7, 8), (14, 8, 9), (14, 9, 10), (14, 10, 11), (14, 11, 12, 13)]], OCK, jit=.03)) for e in (1, -1)]
    k.add([(math.cos(PI - i / 10 * PI) * .8, 1.0 + math.sin(i / 10 * PI) * .8, e * .43) for e in (1, -1) for i in range(11)], [(i, i + 1, 12 + i, 11 + i)[::-1] for i in range(10)], OCK2, jit=.03)
    bx(k, WP, (0, 1.88, 0), (2.62, .1, 1.24), ohne=()); bx(k, ZR[0], (0, 1.98, 0), (2.5, .03, 1.12)); bx(k, OCK, (0, 1.98, 0), (2.3, .38, .8)); bx(k, WP, (0, 2.36, 0), (2.42, .07, .92)); bx(k, ZR[1], (0, 2.43, 0), (2.3, .025, .8)); [bx(k, WP, (x, 1.98, e * .41), (.09, .38, .04)) for x in (-1.1, -.62, .62, 1.1) for e in (1, -1)]
    for e in (0, PI):
        with k.at((0, 0, 0), e): dreieck(k, (0, 2.43, .4), 1.25, .42, .42, 0, ZR); [behang31(k, (x, 1.8, .47), .26, .6) for x in ()]; [qd(k, T, (x, 2.03, .405), (.36, .27)) for x in (-.86, .86)]; [k.ball(GOLD, (x, 2.17, .41), .05, 0) for x in (-.86, .86)]; [trophae(k, (x, 2.43, .25), .95) for x in (-1.0, 1.0)]
    with k.part('door', (0, 0, 0)): [bx(k, mix(EICH, EICH2, k.R()), (-.66 + i * .19, .04, 0), (.18, 1.18, .07)) for i in range(8)]; [bx(k, GUSS, (0, y, 0), (1.52, .05, .1)) for y in (.2, .6, 1.02)]; [bx(k, T, (e * .38, .7, 0), (.3, .26, .09)) for e in (1, -1)]
# ====================================================================== Verzeichnis
_G = dict(globals())
ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_31|fhome_31_\d(_[bc])?|uniq_31|n31_\w+)$', n)}
