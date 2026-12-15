# Volk 17 Mexica (Tenochtitlan und das Becken von Mexiko, 15./16. Jahrhundert), frei nach der Geschichte: Plattformen mit geböschtem Sockel (Talud), weißer und ockerfarbener Putz
# mit roten und blauen Bändern, Flachdächer mit Zinnen, Treppen mit Wangen (Alfardas), Doppeltempel mit zwei Schreinen (ohne Opferszenen), Chinampas mit Kanälen und Ahuejote-Weiden,
# Einbäume, Speicher aus Lehm (Cuexcomatl), Schwitzbad (Temazcal), Agaven und Feigenkakteen. Spielerfarbe in Tüchern, Federfahnen, Schilden und Bändern.
# Haupthallen, Wohnhäuser (je Stufe drei Varianten: fhome_17_<stufe>, …_b, …_c), Volksbau Tempelpyramide, alle Bauten, Mauern, Tor.
from imm import *
from inka import acker, urpu, kegel, dach, walm
PUTZ, PUTZ2, OCK, OCK2 = 0xf1ebdd, 0xe0d4bc, 0xdcae63, 0xc89850
ROT, ROT2, BLAU, TUERK, GRUEN = 0xb8442f, 0x9a3626, 0x3d8fb5, 0x3faa9a, 0x4f8a4a
TEZ, TEZ2, BAS, BAS2 = 0x8f4f3e, 0x74402f, 0x7a736b, 0x625c56
ADOBE, ADOBE2, HOLZ, DUNK, SCHW, GELB = 0xc9a67a, 0xb08d63, 0x8a6440, 0x2e241c, 0x2b2522, 0xe6b83a
GND, ERD = 0xbfae84, 0x7a5a3a
# ====================================================================== Grundformen
def almenas(k, w, d, y, c=PUTZ, sp=.32, s=.12, seiten='vlrh'):
    """Zinnen auf dem Flachdach: kleine gestufte Aufsätze entlang der Kanten (Mitte bei 0, Kante w × d)"""
    for e, (L, f) in (('v', (w, lambda t: (t, d / 2 - s * .3))), ('h', (w, lambda t: (t, -d / 2 + s * .3))), ('l', (d, lambda t: (-w / 2 + s * .3, t))), ('r', (d, lambda t: (w / 2 - s * .3, t)))):
        if e not in seiten: continue
        n = max(2, round(L / sp))
        for i in range(n):
            t = -L / 2 + L * (i + .5) / n; x, z = f(t); r = (0, 0 if e in 'vh' else PI / 2, 0); bx(k, c, (x, y, z), (s, s * .75, s * .5), r); bx(k, c, (x, y + s * .75, z), (s * .55, s * .5, s * .45), r)
def dachzeug(k, p, w, d, ry=0):
    """Dinge auf dem Flachdach: Matte mit trocknenden Chilis oder Mais, Krüge, Tuch zum Trocknen"""
    with k.at(p, ry):
        a = k.r.random(); x0 = -w * .22
        bx(k, 0xc9a45c, (x0, 0, 0), (w * .38, .015, d * .45)); [k.ball(k.pick((0xc8302a, 0xe8c95a, 0xd9682a)), (x0 + k.R(-w * .15, w * .15), .03, k.R(-d * .17, d * .17)), .035, 0, .2) for _ in range(6)]
        urpu(k, (w * .28, 0, -d * .2), .8, TEZ, OCK); a > .4 and urpu(k, (w * .34, 0, d * .05), .7, TEZ, OCK)
        a > .5 and [k.rod(HOLZ, (w * e * .4, 0, d * .3), (w * e * .4, .3, d * .3), .012, 3) for e in (1, -1)]; a > .5 and k.add([(-w * .38, .28, d * .3), (w * .38, .28, d * .3), (w * .38, .1, d * .31), (-w * .38, .1, d * .31)], [(0, 1, 2, 3), (3, 2, 1, 0)], T, 't', jit=.02)
def kasten(k, p, w, h, d, c=PUTZ, ry=0, band=ROT, bh=.1, zinnen=True, zc=None, sims=True, seiten='vlrh', zeug=False):
    """Putzbau mit Farbband unter der Dachkante, Flachdach mit Gesims und Zinnen; p = Mitte unten"""
    with k.at(p, ry):
        k.box(c, (0, 0, 0), (w, h, d), b=.02); band and bx(k, band, (0, h - bh - .07, 0), (w + .014, bh, d + .014), m=mt(band))
        sims and bx(k, tint(c, .94), (0, h, 0), (w + .1, .07, d + .1)); bx(k, mix(c, 0xa89878, .4), (0, h + .07, 0), (w - .02, .01, d - .02))
        zinnen and almenas(k, w + .06, d + .06, h + .07, zc or c, seiten=seiten); zeug and dachzeug(k, (0, h + .08, 0), w * .85, d * .8)
def talud(k, p, w, d, h, c=PUTZ, ry=0, b=.22, deck=None, band=None, tab=0.):
    """Geböschter Sockel (Talud), oben optional senkrechtes Brett (Tablero) mit Farbband"""
    stumpf(k, c, p, w, d, w - 2 * b * h, d - 2 * b * h, h, ry)
    if tab:
        with k.at((p[0], p[1] + h, p[2]), ry): k.box(PUTZ, (0, 0, 0), (w - 2 * b * h + .06, tab, d - 2 * b * h + .06), b=.015); band and bx(k, band, (0, tab * .3, 0), (w - 2 * b * h + .075, tab * .4, d - 2 * b * h + .075), m=mt(band))
    deck and bx(k, deck, (p[0], p[1] + h + tab - .005, p[2]), (w - 2 * b * h + (.06 if tab else 0) - .02, .012, d - 2 * b * h + (.06 if tab else 0) - .02))
def stufen(k, p, w, d, L, c=PUTZ, ry=0, bands=(ROT, BLAU)):
    """Stufenpyramide: L = [(höhe, einzug)], jede Stufe als Talud mit Brett; gibt die Gesamthöhe zurück"""
    y = 0; ww, dd = w, d
    for i, (h, e) in enumerate(L): talud(k, (p[0], p[1] + y, p[2]), ww, dd, h * .72, c if i % 2 == 0 else OCK, ry, .16, None, bands[i % len(bands)] if bands else None, h * .28); y += h; ww -= 2 * e; dd -= 2 * e
    return y
def treppe17(k, p, w, H, D, n=None, c=PUTZ2, alf=PUTZ, ry=0, kopf=False):
    """Treppe mit Wangen: steigt von p (vorn unten) nach −z bis Höhe H auf Tiefe D; oben senkrechter Würfel der Wangen; kopf = Schlangenköpfe am Fuß"""
    n = n or max(3, round(H / .11)); h, q = H / n, D / n
    with k.at(p, ry):
        [bx(k, mix(c, PUTZ2, k.R(0, .3)), (0, 0, -q * (n - i) / 2 - q * i), (w, (i + 1) * h, q * (n - i))) for i in range(n)]
        for e in (1, -1):
            x0, x1 = e * w / 2, e * (w / 2 + .14); V = [(x0, 0, .02), (x1, 0, .02), (x1, H + .1, -D + .05), (x0, H + .1, -D + .05), (x0, 0, -D), (x1, 0, -D)]
            k.add(V, [(0, 1, 2, 3)[::e], (1, 5, 2)[::e], (0, 3, 4)[::e]], alf)
            bx(k, alf, ((x0 + x1) / 2, H - .05, -D - .02), (.14, .3, .2))
            kopf and schlange(k, ((x0 + x1) / 2, 0, .1), 0)
def schlange(k, p, ry=0, s=1.):
    """Steinerner Schlangenkopf am Treppenfuß, bemalt, mit Federkranz (ohne Schrecken)"""
    with k.at(p, ry, s): k.blob(0x8fae7a, (0, .1, .0), (.1, .09, .13), 1, .04); bx(k, 0x8fae7a, (0, .02, -.05), (.18, .1, .2)); [k.ball(GELB, (e * .055, .15, .07), .025, 0) for e in (1, -1)]; [k.ball(SCHW, (e * .056, .155, .09), .012, 0) for e in (1, -1)]; bx(k, ROT, (0, .05, .1), (.14, .03, .06)); [k.cone(TUERK, (e * .09, .14, -.04), .03, .09, 4, (0, 0, -e * .9)) for e in (1, -1)]
def tuer17(k, p, w=.36, h=.6, ry=0, sturz=BAS, c=DUNK, vorhang=T):
    """Rechteckige Tür mit Steinsturz, oben Tuch in Spielerfarbe"""
    with k.at(p, ry): qd(k, c, (0, 0, .012), (w, h)); pl(k, sturz, (0, h, .0), (w + .14, .08, .04)); vorhang is not None and qd(k, vorhang, (0, h * .55, .02), (w * .96, h * .45)); vorhang is not None and qd(k, GELB, (0, h * .55, .022), (w * .96, .03))
def saeulen(k, p, w, n, h, c=PUTZ, ry=0, ring=ROT):
    """Pfeilerreihe vor einer Halle"""
    with k.at(p, ry): [(k.box(c, (-w / 2 + w * i / (n - 1), 0, 0), (.16, h, .16), b=.015), bx(k, ring, (-w / 2 + w * i / (n - 1), h * .78, 0), (.17, .08, .17), m=mt(ring))) for i in range(n)]
def flachdach_halle(k, p, w, d, h, c=PUTZ, band=ROT, ry=0, n=4, zinnen=True):
    """Halle mit offener Pfeilerfront: Rückwand, Seiten, Pfeiler vorn, Flachdach mit Zinnen"""
    with k.at(p, ry):
        k.box(c, (0, 0, -d / 2 + .1), (w, h, .2), b=.015); [k.box(c, (e * (w / 2 - .1), 0, 0), (.2, h, d), b=.015) for e in (1, -1)]; qd(k, 0x5a4636, (0, 0, -d / 2 + .205), (w - .4, h * .92))
        saeulen(k, (0, 0, d / 2 - .1), w - .3, n, h, c); bx(k, c, (0, h, 0), (w + .08, .1, d + .08)); band and bx(k, band, (0, h + .015, 0), (w + .09, .07, d + .09), m=mt(band)); bx(k, tint(c, .94), (0, h + .1, 0), (w + .14, .06, d + .14)); bx(k, mix(c, 0xa89878, .4), (0, h + .16, 0), (w + .1, .008, d + .1))
        zinnen and almenas(k, w + .1, d + .1, h + .16, c)
# ====================================================================== Kleinteile
def ahuejote(k, p, s=1.):
    """Ahuejote: hohe, schmale Weide an den Chinampas"""
    with k.at(p, k.R(0, 6), s): k.rod(0x7a6248, (0, 0, 0), (0, .9, 0), .045, 5, .6); [k.blob(mix(0x6f9a4a, 0x8db35a, k.R()), (k.R(-.03, .03), y, k.R(-.03, .03)), (.13, .26, .13), 1, .12) for y in (.55, .85, 1.12)]
def maguey(k, p, s=1., c=0x7fa08a):
    """Agave: Rosette aus dicken, spitzen Blättern"""
    with k.at(p, k.R(0, 6), s): [k.rod(mix(c, 0x9ab894, k.R()), (0, .02, 0), (math.cos(a) * L, .12 + L * .55, math.sin(a) * L), .05, 4, .05) for i, (a, L) in enumerate([(i * 2.4, .2 + (i % 3) * .05) for i in range(9)])]; k.rod(c, (0, 0, 0), (0, .3, 0), .045, 4, .05)
def nopal(k, p, s=1.):
    """Feigenkaktus aus flachen Gliedern mit roten Früchten"""
    with k.at(p, k.R(0, 6), s):
        for x, y, r in ((0, .12, 0), (.08, .3, .5), (-.09, .28, -.5), (.02, .45, .2)): k.blob(0x6a9a4e, (x, y, 0), (.08, .11, .025), 1, .05); k.ball(0xc23b5a, (x + .03, y + .11, 0), .02, 0)
def mais(k, p, n=3, s=1.):
    with k.at(p, 0, s): [(k.rod(0x9ab04a, (x, 0, 0), (x, .4, 0), .014, 3), k.add([(x, .2, 0), (x + .12, .28, .03), (x + .02, .23, 0)], [(0, 1, 2), (2, 1, 0)], 0x86ab4c), k.cone(0xe8c95a, (x, .38, 0), .022, .07, 3)) for x in [(i - (n - 1) / 2) * .1 for i in range(n)]]
def chinampa(k, p, w, d, art=0, ry=0, wasser_=True):
    """Chinampa: erhöhtes Gartenbeet mit Flechtrand und Pfählen, Wasser rundum, Ahuejote an den Ecken"""
    with k.at(p, ry):
        if wasser_: wasser(k, (0, 0, 0), w + .5, d + .5, 0x4f9fb4, 0x7cc4d8, .03)
        bx(k, ERD, (0, 0, 0), (w, .14, d)); [bx(k, 0x9a7a4e, (0, .1, e * d / 2), (w + .02, .06, .03)) for e in (1, -1)]; [bx(k, 0x9a7a4e, (e * w / 2, .1, 0), (.03, .06, d)) for e in (1, -1)]
        [k.rod(0x8a6a44, (x, 0, e * (d / 2 + .02)), (x, .2, e * (d / 2 + .02)), .015, 3) for x in [-w / 2 + w * i / 5 for i in range(6)] for e in (1, -1)]
        acker(k, (0, .14, 0), w - .12, d - .12, art); [ahuejote(k, (e * (w / 2 - .05), .1, q * (d / 2 - .05)), .8) for e, q in ((1, 1), (-1, -1))]
def kanu(k, p, ry=0, L=1.0, fracht=None, s=1.):
    """Einbaum mit Paddel, fracht: Farbe der Ladung"""
    with k.at(p, ry, s): k.blob(0x7a5232, (0, .06, 0), (.13, .07, L / 2), 1, .0); k.blob(0x4a3220, (0, .1, 0), (.095, .04, L / 2 - .07), 1, 0); k.rod(HOLZ, (.06, .12, -.2), (.12, .16, .25), .012, 3); k.box(HOLZ, (.12, .15, .27), (.05, .01, .1), b=0); fracht and [ballen(k, (0, .08, z), .5, fracht) for z in (-.15, .12)]
def cuex(k, p, s=1.):
    """Cuexcomatl: Maisspeicher aus Lehm auf Steinsockel mit Strohhut"""
    with k.at(p, 0, s): lat(k, [(.3, 0), (.3, .14)], BAS, 9, cap=BAS2); lat(k, [(.2, .14), (.3, .35), (.31, .58), (.22, .82), (.17, .88)], [ADOBE, ADOBE, tint(ADOBE, 1.05), ADOBE], 9, cap=False); conic(k, 0xd9ba66, 0xbf9e48, (0, .84, 0), .32, .32, 9, 2, .07, fine=1.0); bx(k, DUNK, (0, .6, .28), (.1, .12, .03))
def temazcal(k, p, s=1., ry=0):
    """Schwitzbad: Kuppel aus Lehm, kleine Tür, Feuerkammer an der Seite, Rauch"""
    with k.at(p, ry, s): lat(k, [(.48, 0), (.46, .18), (.38, .38), (.22, .52), (0, .58)], [ADOBE, tint(ADOBE, 1.04), ADOBE, tint(ADOBE, 1.06)], 10); qd(k, DUNK, (0, 0, .47), (.2, .22)); pl(k, BAS, (0, .22, .45), (.3, .05, .04)); k.box(ADOBE2, (.48, 0, -.1), (.24, .28, .26), b=.02); k.ball(EMBER, (.6, .08, -.1), .05, 0, m='g'); k.mark('smoke', (.5, .4, -.1)); k.mark('fire', (.6, .1, -.1))
def schild17(k, p, r=.16, ry=0, c=T, c2=0xf2ead6, rx=0):
    """Rundschild mit Federrand unten und Muster in Spielerfarbe"""
    with k.at(p, ry, 1, rx): disc(k, c2, (0, 0, .0), r, 12); [k.add([(math.sin(a) * r * .9, math.cos(a) * r * .9, .006), (math.sin(b) * r * .9, math.cos(b) * r * .9, .006), (0, 0, .006)], [(0, 1, 2)[::-1]], c, mt(c)) for a, b in [(i / 6 * TAU, (i + .5) / 6 * TAU) for i in range(6)]]; disc(k, GELB, (0, 0, .01), r * .3, 8); [k.add([(x - .025, -r * .8, .004), (x + .025, -r * .8, .004), (x, -r * 1.35, .02)], [(0, 1, 2), (2, 1, 0)], (GRUEN, TUERK, GELB)[i % 3]) for i, x in enumerate([(j - 2) * .05 for j in range(5)])]
def federfahne(k, p, h=1.4, ry=0):
    """Fahnenmast mit Federbusch an der Spitze"""
    mast(k, p, h, .5, .38, 'swallow', ry, knob=GELB); [k.rod(c, (p[0], p[1] + h, p[2]), (p[0] + math.sin(a) * .1, p[1] + h + .18, p[2] + math.cos(a) * .1), .015, 3, .3) for a, c in ((0, GRUEN), (2.1, TUERK), (4.2, ROT))]
def becken(k, p, s=1.):
    """Hohes Räucherbecken aus Ton mit Glut"""
    with k.at(p, 0, s): lat(k, [(.1, 0), (.07, .2), (.07, .3), (.15, .4), (.17, .46)], [TEZ, OCK, TEZ, ROT], 8, cap=EMBER); k.mark('fire', (0, .48, 0)); k.mark('smoke', (0, .7, 0))
def codex(k, p, ry=0, s=1.):
    """Faltbuch: Zickzack aus Leporello-Seiten mit Bildfeldern"""
    with k.at(p, ry, s):
        for i in range(5): x = (i - 2) * .07; e = .025 * (1 if i % 2 else -1); k.add([(x - .035, 0, -e), (x + .035, 0, e), (x + .035, .13, e), (x - .035, .13, -e)], [(0, 1, 2, 3), (3, 2, 1, 0)], 0xf2ead6, jit=.02); k.add([(x - .02, .03, -e * .6 + .003), (x + .02, .03, e * .6 + .003), (x + .02, .09, e * .6 + .003), (x - .02, .09, -e * .6 + .003)], [(0, 1, 2, 3)], (ROT, BLAU, GELB, T, GRUEN)[i], mt((ROT, BLAU, GELB, T, GRUEN)[i]), jit=0)
def kalender(k, p, r=.4, ry=0):
    """Steinerne Kalenderscheibe mit Ringen (Tageszeichen als Felder), aufrecht"""
    with k.at(p, ry): k.cyl(BAS, (0, 0, -.04), r, .08, 16, 1, (PI / 2, 0, 0)); [disc(k, c, (0, 0, .045 + i * .003), r * f, 16) for i, (c, f) in enumerate(((0xa49a8c, .9), (BAS2, .72), (0xa49a8c, .55), (OCK, .26)))]; [bx(k, BAS2, (math.sin(a) * r * .8, math.cos(a) * r * .8 - .02, .045), (.05, .05, .01)) for a in [i / 20 * TAU for i in range(20)]]
def matte17(k, p, w, d, ry=0, c=0xc9a45c, waren=()):
    """Petate (Binsenmatte) mit Waren"""
    with k.at(p, ry): bx(k, c, (0, 0, 0), (w, .02, d)); [bx(k, tint(c, .85), (0, .001, -d / 2 + d * (i + .5) / 5), (w * 1.002, .02, .012)) for i in range(5)]; [korb(k, (-w / 2 + w * (i + .5) / len(waren), .02, 0), .8, f) for i, f in enumerate(waren)]
def kakao(k, p, s=1.): korb(k, p, s, 0x6a3a22)
def baumwolle(k, p, s=1.): korb(k, p, s, 0xf6f2ea)
def chili(k, p, s=1.): korb(k, p, s, 0xc8302a)
def dach17(k, p, w, d, h, ry=0, giebel=ADOBE): dach(k, p, w, d, h, ry, .12, giebel, False)
def lehmhaus(k, p, w, d, h, ry=0, rh=None, vorhang=T, giebel=True):
    """Bauernhaus (Xacalli) aus Lehmziegeln mit Strohsatteldach"""
    with k.at(p, ry): k.box(ADOBE, (0, 0, 0), (w, h, d), b=.03); bx(k, ADOBE2, (0, 0, 0), (w + .03, .12, d + .03)); dach17(k, (0, h, 0), w, d, rh or d * .62, 0, ADOBE if giebel else None); tuer17(k, (0, 0, d / 2), .34, min(.56, h * .78), 0, HOLZ, DUNK, vorhang)
def wand17(k, a, b, h=.5, c=PUTZ, d=.2, band=ROT, zinnen=False):
    L = math.dist(a, b); r = math.atan2(-(b[1] - a[1]), b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r): k.box(c, (0, 0, 0), (L, h, d), b=.02); band and bx(k, band, (0, h - .1, 0), (L + .01, .06, d + .01), m=mt(band)); zinnen and almenas(k, L, d, h, c, .3, .1, 'v')
def schrein(k, p, w, d, h, art='blau', ry=0):
    """Schrein auf dem Tempel: blau-weiß (Regen und Wasser) oder rot-weiß (Sonne und Krieg); hoher Dachkamm, Tür mit Tuch"""
    c, c2 = (BLAU, PUTZ) if art == 'blau' else (ROT, PUTZ)
    with k.at(p, ry):
        k.box(PUTZ, (0, 0, 0), (w, h, d), b=.02); qd(k, DUNK, (0, 0, d / 2 + .005), (w * .42, h * .72)); qd(k, T, (0, h * .42, d / 2 + .01), (w * .42, h * .3)); bx(k, c, (0, h - .14, 0), (w + .02, .1, d + .02))
        y = h; [(k.box(c if i % 2 == 0 else c2, (0, y + i * .16, 0), (w * (1 - i * .08), .16, d * (1 - i * .08)), b=.01)) for i in range(4)]
        if art == 'blau': [k.box(c2 if i % 2 else c, (-w * .36 + w * .72 * i / 5, y + .64, d * .3), (w * .1, .34, .06), b=0) for i in range(6)]; [rng(k, c2, (x, y + .3, d * (1 - .08) / 2 + .01), .06, .02, 8) for x in (-w * .25, 0, w * .25)]
        else: [k.box(c2 if i % 2 else c, (-w * .36 + w * .72 * i / 5, y + .64, d * .3), (w * .1, .3 + (.08 if i in (2, 3) else 0), .06), b=0) for i in range(6)]; [k.ball(c2, (x, y + .3, d * (1 - .08) / 2 + .01), .035, 0) for x in (-w * .3, -w * .1, w * .1, w * .3)]
# ====================================================================== Haupthallen
def hall_0_17(k):                                                       # Lager: Lehmhaus mit Strohdach, Chinampa am Kanal, Einbaum, Maisspeicher, kleiner Altarsockel mit Federfahne
    bod(k, 5.85, 5.85, GND); lehmhaus(k, (-.5, 0, -1.4), 2.6, 1.35, 1.05, 0, .95); cuex(k, (1.55, 0, -1.6), 1.1); cuex(k, (2.25, 0, -1.0), .9)
    talud(k, (.0, 0, .45), 1.0, 1.0, .3, PUTZ, 0, .2, None, ROT, .12); treppe17(k, (0, 0, 1.05), .4, .42, .25, 4); becken(k, (0, .42, .4), .9); federfahne(k, (.3, .42, .2), 1.3)
    chinampa(k, (-1.7, 0, 1.3), 1.4, .9, 1); kanu(k, (-.4, .03, 2.3), PI / 2 + .1, 1.2, 0xe6c24a); wasser(k, (.2, 0, 2.3), 3.6, .5, 0x4f9fb4, 0x7cc4d8, .03)
    feuerstelle(k, (1.4, 0, .4)); [urpu(k, (x, 0, z), 1.0, TEZ, OCK) for x, z in ((1.85, .1), (1.95, .3))]; matte17(k, (1.5, 0, 1.3), .8, .5, .2, waren=(0xe8c95a, 0xc8302a)); [maguey(k, (x, 0, z), .9) for x, z in ((-2.4, -.2), (2.45, 1.8), (2.5, -2.4))]; nopal(k, (-2.45, 0, .5), .9)
    [federfahne(k, (e * 2.45, 0, -2.5), 1.7) for e in (1, -1)]; leute(k, (.8, 0, .9), .5); k.mark('spots', (.7, 0, 2.0), PI)
def hall_1_17(k):                                                       # Dorf: Haus der Gemeinschaft auf Putzsockel, Hof mit kleinem Tempelsockel, Chinampas und Kanal
    bod(k, 5.85, 5.85, GND); talud(k, (0, 0, -1.6), 4.6, 2.0, .35, OCK, 0, .2, None, ROT, .1); kasten(k, (0, .45, -1.75), 3.6, 1.15, 1.35, PUTZ, 0, ROT, zeug=True); treppe17(k, (0, 0, -.42), 1.0, .45, .2, 4)
    [tuer17(k, (x, .45, -1.075), .38, .66) for x in (-1.0, 0, 1.0)]; [k.box(OCK, (x, .45, -1.06), (.08, 1.0, .03), b=0) for x in (-1.5, -.5, .5, 1.5)]; [schild17(k, (x, 1.15, -1.05), .13) for x in (-.5, .5)]
    talud(k, (1.6, 0, .55), 1.1, 1.1, .45, PUTZ, 0, .18, None, BLAU, .14); treppe17(k, (1.6, 0, 1.25), .4, .6, .3, 5); becken(k, (1.4, .59, .45), .8); becken(k, (1.8, .59, .45), .8); federfahne(k, (1.6, .59, .3), 1.2)
    chinampa(k, (-1.6, 0, .75), 1.5, .8, 0); chinampa(k, (-1.6, 0, 2.0), 1.5, .8, 2); wasser(k, (.45, 0, 2.55), 2.0, .4, 0x4f9fb4, 0x7cc4d8, .03); kanu(k, (.5, .03, 2.55), PI / 2, 1.1, 0xf2ead6)
    [cuex(k, (x, 0, -.4), .8) for x in (-2.35,)]; [maguey(k, (x, 0, z), .85) for x, z in ((.0, .6), (2.5, 1.9))]; [federfahne(k, (e * 2.45, .35, -2.45), 1.8) for e in (1, -1)]; leute(k, (.3, 0, 1.2), .3); k.mark('spots', (0, 0, 2.3), PI)
def hall_2_17(k):                                                       # Stadt: Palast (Tecpan) auf hohem Sockel, Pfeilerhalle mit Zinnen, Prunktreppe, Gartenhof mit Becken, zwei Flügel
    bod(k, 5.9, 5.9, GND); talud(k, (0, 0, -1.3), 5.4, 3.0, .55, OCK, 0, .2, None, ROT, .2); treppe17(k, (0, 0, .85), 1.5, .75, .65, 6, kopf=True)
    flachdach_halle(k, (0, .75, -1.85), 3.0, 1.45, 1.35, PUTZ, ROT, 0, 6); kasten(k, (0, 2.26, -2.05), 2.0, .75, .9, PUTZ, 0, BLAU); [tuer17(k, (x, 2.26, -1.6), .3, .5) for x in (-.5, .5)]; federfahne(k, (0, 3.08, -2.2), 1.2)
    for e in (1, -1): kasten(k, (e * 2.1, .75, -1.25), .95, 1.0, 1.7, PUTZ, 0, BLAU if e > 0 else ROT); tuer17(k, (e * 2.1, .75, -.4), .32, .6); schild17(k, (e * 2.1, 1.25, -.385), .14)
    [tuch(k, (x, 1.95, -1.12), .3, .5, 0, T, PUTZ, 3) for x in (-1.1, 1.1)]; kalender(k, (0, 1.05, -2.32), .36)
    bx(k, PUTZ2, (0, .75, -.45), (2.8, .02, .45)); [becken(k, (x, .75, -.35), .8) for x in (-1.3, 1.3)]
    for e in (1, -1): wasser(k, (e * 1.75, 0, 1.4), 1.3, .9, 0x4f9fb4, 0x7cc4d8, .05, PUTZ); [k.ball(0xd34a7a if i % 2 else 0xf2ead6, (e * 1.75 + k.R(-.4, .4), .06, 1.4 + k.R(-.25, .25)), .04, 0) for i in range(5)]; ahuejote(k, (e * 2.55, 0, .8), 1.0); maguey(k, (e * .95, 0, 2.3), .9); federfahne(k, (e * 2.6, .55, -2.6), 1.6)
    talud(k, (0, 0, 2.35), 1.4, .6, .2, PUTZ, 0, .2, None, BLAU, .08); schild17(k, (0, .2, 2.66), .16); leute(k, (-.7, 0, 1.9), .2, T); leute(k, (.7, 0, 1.95), -.3, T); k.mark('spots', (0, 0, 2.7), PI)
# ====================================================================== Wohnhäuser
def fhome_17_0(k):                                                      # a: Lehmhaus mit Strohdach, Maisfeld, Agave, Wasserkrüge
    bod(k, 2.85, 2.85, GND); lehmhaus(k, (-.2, 0, -.55), 1.6, 1.0, .8); acker(k, (.55, 0, .75), .95, .6, 1); [urpu(k, (x, 0, z), 1.0, TEZ, OCK) for x, z in ((-.9, .3), (-.7, .45))]; maguey(k, (-1.05, 0, .95)); mast(k, (1.1, 0, -.8), 1.2, .48, .32)
def fhome_17_0_b(k):                                                    # b: Rundhütte mit Kegeldach, Maisspeicher, Feigenkaktus, Feuerstelle
    bod(k, 2.85, 2.85, GND); lat(k, [(.6, 0), (.58, .75)], ADOBE, 12, (-.3, 0, -.35), cap=ADOBE2); kegel(k, (-.3, .73, -.35), .8, .85, 10, 3); tuer17(k, (-.3, 0, .24), .3, .52)
    cuex(k, (.8, 0, -.6), .95); nopal(k, (1.0, 0, .7)); feuerstelle(k, (.35, 0, .55), .8); acker(k, (-.6, 0, .95), .95, .45, 0); mast(k, (-1.15, 0, -1.05), 1.2, .46, .32)
def fhome_17_0_c(k):                                                    # c: Flachdachhaus aus Lehm mit Hofmauer, Mahlstein, Agaven
    bod(k, 2.85, 2.85, GND); kasten(k, (.3, 0, -.6), 1.5, .8, 1.0, ADOBE, 0, None, zinnen=False); bx(k, ADOBE2, (.3, 0, -.6), (1.53, .1, 1.03)); tuer17(k, (.3, 0, -.1), .32, .56)
    [k.rod(HOLZ, (.3 + x, .76, -.1), (.3 + x, .76, .08), .03, 4) for x in (-.6, -.3, 0, .3, .6)]; wand17(k, (-1.25, -.2), (-1.25, 1.15), .42, ADOBE, .16, None); wand17(k, (-1.25, 1.15), (.0, 1.15), .42, ADOBE, .16, None)
    bx(k, BAS, (-.6, 0, .45), (.3, .1, .2)); k.rod(BAS2, (-.68, .13, .45), (-.52, .13, .45), .025, 5); [maguey(k, (x, 0, z), .85) for x, z in ((.9, .6), (1.1, .95))]; urpu(k, (-.85, 0, .1), 1.0, TEZ, OCK); mast(k, (1.15, 0, -1.1), 1.2, .46, .32)
def fhome_17_1(k):                                                      # a: Putzhaus auf niedrigem Sockel mit rotem Band und Zinnen, Treppe, Chinampa am Kanal
    bod(k, 2.9, 2.9, GND); talud(k, (0, 0, -.55), 2.2, 1.45, .22, PUTZ2, 0, .2); kasten(k, (0, .22, -.62), 1.8, .9, 1.05, PUTZ, 0, ROT, zeug=True); tuer17(k, (0, .22, -.09), .36, .6); treppe17(k, (0, 0, .4), .5, .22, .2, 2)
    chinampa(k, (-.5, 0, .95), 1.4, .5, 2, 0, True); kanu(k, (.85, .03, .95), PI / 2, .7); mast(k, (-1.15, .22, -1.1), 1.3, .48, .32); schild17(k, (.65, .65, -.085), .12)
def fhome_17_1_b(k):                                                    # b: Winkelhaus um einen Hof mit Schwitzbad, Ockerputz, Kakteen
    bod(k, 2.9, 2.9, GND); kasten(k, (-.35, 0, -.8), 1.9, .85, .8, OCK, 0, ROT, zeug=True); kasten(k, (.85, 0, .0), .8, .85, 1.0, OCK, 0, ROT); [tuer17(k, (x, 0, -.4), .32, .58) for x in (-.7,)]; tuer17(k, (.45, 0, .1), .3, .56, -PI / 2)
    temazcal(k, (-.6, 0, .45), .75, .3); nopal(k, (.3, 0, 1.0), .9); maguey(k, (-1.15, 0, 1.05)); [urpu(k, (x, 0, .9), .9, TEZ, OCK) for x in (.7, .9)]; mast(k, (1.15, .85, -.8), 1.0, .44, .3)
def fhome_17_1_c(k):                                                    # c: Kanalhaus: Haus am Wasser mit Anlegestelle, Einbaum mit Waren, Weide
    bod(k, 2.9, 2.9, GND); kasten(k, (-.35, 0, -.65), 1.6, .9, 1.1, PUTZ, 0, BLAU, zeug=True); tuer17(k, (-.35, 0, -.1), .34, .6); wasser(k, (0, 0, .9), 2.8, .7, 0x4f9fb4, 0x7cc4d8, .03, PUTZ2)
    [bx(k, mix(HOLZ, 0xb89a5c, k.R()), (.75 + i * .02, .06, .4 + i * .14), (.55, .04, .12)) for i in range(3)]; kanu(k, (-.3, .02, .9), PI / 2, 1.1, T); ahuejote(k, (1.1, 0, -.4), .9); [ballen(k, (x, 0, -.0), .8) for x in (.6, .8)]; mast(k, (-1.15, 0, .25), 1.3, .46, .32)
def fhome_17_2(k):                                                      # a: Stadthaus auf hohem Sockel, Obergeschoss, Treppe mit Wangen, Federfahne
    bod(k, 2.95, 2.95, GND); talud(k, (0, 0, -.5), 2.4, 1.7, .4, OCK, 0, .2, None, ROT, .12); kasten(k, (0, .52, -.7), 2.0, 1.0, 1.1, PUTZ, 0, ROT, zeug=True); kasten(k, (-.35, 1.6, -.85), 1.0, .7, .7, PUTZ, 0, BLAU)
    [tuer17(k, (x, .52, -.15), .34, .58) for x in (-.4, .4)]; tuer17(k, (-.35, 1.67, -.5), .26, .44); treppe17(k, (.0, 0, .75), .6, .52, .4, 4); federfahne(k, (.55, 1.67, -.9), 1.0); [maguey(k, (x, 0, 1.1), .85) for x in (-1.0, 1.0)]
def fhome_17_2_b(k):                                                    # b: Hofhaus mit Pfeilergang, Gartenbecken und Blumen
    bod(k, 2.95, 2.95, GND); flachdach_halle(k, (0, 0, -.75), 2.4, 1.0, 1.05, PUTZ, ROT, 0, 4); kasten(k, (1.0, 0, .35), .7, .9, 1.0, OCK, 0, ROT)
    wasser(k, (-.35, 0, .55), 1.0, .7, 0x4f9fb4, 0x7cc4d8, .06, PUTZ2); [k.ball(0xd34a7a if i % 2 else 0xf6e06a, (-.35 + k.R(-.35, .35), .07, .55 + k.R(-.2, .2)), .035, 0) for i in range(5)]
    [maguey(k, (x, 0, z), .8) for x, z in ((-1.15, 1.1), (.3, 1.15))]; ahuejote(k, (-1.15, 0, .1), .85); schild17(k, (1.0, .55, .855), .12); mast(k, (1.15, .9, .3), 1.0, .44, .3)
def fhome_17_2_c(k):                                                    # c: Haus mit Dachgarten und blauem Band, Außentreppe, Kanal
    bod(k, 2.95, 2.95, GND); kasten(k, (0, 0, -.6), 2.1, 1.25, 1.2, PUTZ, 0, BLAU); tuer17(k, (-.5, 0, 0), .34, .62); [qd(k, DUNK, (x, .8, .005), (.22, .22)) for x in (.2, .6)]
    acker(k, (.3, 1.32, -.6), 1.0, .8, 2); [k.rod(0x9a7a4e, (x, 1.32, -.6 + e * .4), (x, 1.5, -.6 + e * .4), .012, 3) for x in (-.15, .75) for e in (1, -1)]; [bx(k, PUTZ2, (-.85, .25 * i, .2 + .0), (.3, .25, .3)) for i in range(1)]
    [bx(k, PUTZ2, (1.15, 0, -.8 + i * .14), (.3, 1.25 - i * .18, .16)) for i in range(6)]; wasser(k, (0, 0, 1.1), 2.8, .5, 0x4f9fb4, 0x7cc4d8, .03, PUTZ2); kanu(k, (.3, .02, 1.1), PI / 2, .9, 0xc8302a); federfahne(k, (-.8, 1.32, -.95), 1.0); nopal(k, (-1.1, 0, .5), .85)
# ====================================================================== Volksbau: Tempelpyramide mit Doppeltreppe und zwei Schreinen
def uniq_17(k):
    bod(k, 4.45, 4.45, GND, 22); pfl(k, (0, 0, 0), 4.2, 4.2, PUTZ2, 0xd2c6ae, .5, .056)
    H = stufen(k, (0, 0, -.35), 3.7, 3.3, [(.6, .3), (.6, .3), (.6, .28), (.55, 0)], PUTZ, 0, (ROT, BLAU))
    for e in (1, -1): treppe17(k, (e * .45, 0, 1.85), .62, H, 2.0, 16, PUTZ2, PUTZ, kopf=True)
    schrein(k, (-.48, H, -.75), .86, .7, 1.0, 'blau'); schrein(k, (.48, H, -.75), .86, .7, 1.0, 'rot'); [becken(k, (x, H, -.35), .8) for x in (-.95, -.25, .25, .95)]
    [federfahne(k, (x, 0, 1.9), 1.5) for x in (-1.9, 1.9)]; [federfahne(k, (e * .9, H, -.25), .9) for e in (1, -1)]; [maguey(k, (x, 0, z), .85) for x, z in ((-1.95, .9), (1.95, .9))]; k.mark('spots', (0, 0, 2.05), PI)
# ====================================================================== Höfe (3 × 3)
def n17_barracks_0(k):                                                  # Haus der Jugend: Lehmhalle, Übungsplatz, Speer- und Schildgestelle, Ballspielring an der Mauer
    bod(k, 4.45, 4.45, GND); kasten(k, (0, 0, -1.4), 3.6, 1.0, 1.2, ADOBE, 0, ROT, zc=ADOBE); [tuer17(k, (x, 0, -.8), .36, .62) for x in (-1.1, 0, 1.1)]; [schild17(k, (x, .7, -.79), .12) for x in (-.55, .55)]
    sand(k, (0, 0, .6), 2.8, 1.6); stand_(k, (-1.7, 0, -.2), .3, .8, 'spear', 4, HOLZ); [schild17(k, (1.5 + i * .25, .02, -.3), .14, -.2, T, 0xf2ead6, -1.2) for i in range(2)]
    [k.rock(BAS, (x, 0, z), .06, 6) for x, z in ((-.3, .1), (-.15, .2), (0, .05))]; [target(k, (x, 0, 1.75), r, .9) for x, r in ((-.8, .2), (.8, -.2))]; [leute(k, (x, 0, .6), r, T) for x, r in ((-.6, .3), (.5, -.4))]; [federfahne(k, (e * 1.95, 0, 1.7), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 1.3), PI)
def n17_barracks_1(k):                                                  # Haus der Adler: Putzbau auf Sockel mit Pfeilerhalle, zwei Adlerköpfe am Eingang, Schildwand, Exerzierplatz
    bod(k, 4.45, 4.45, GND); talud(k, (0, 0, -1.3), 4.0, 1.6, .4, OCK, 0, .2, None, ROT, .12); flachdach_halle(k, (0, .52, -1.4), 3.4, 1.2, 1.2, PUTZ, ROT, 0, 5); treppe17(k, (0, 0, -.05), 1.0, .52, .45, 4)
    for e in (1, -1):
        with k.at((e * .7, .52, -.6)): bx(k, PUTZ2, (0, 0, 0), (.3, .3, .3)); k.blob(0x8a5a34, (0, .42, 0), (.12, .14, .12), 1, .04); k.cone(GELB, (0, .44, .1), .05, .12, 4, (PI / 2, 0, 0)); [k.ball(SCHW, (q * .06, .48, .08), .015, 0) for q in (1, -1)]; k.cone(0x8a5a34, (0, .54, -.02), .1, .14, 5)
    [schild17(k, (x, 1.0, -1.98), .15) for x in (-1.2, -.6, 0, .6, 1.2)]; sand(k, (0, 0, 1.0), 3.0, 1.4); stand_(k, (1.5, 0, .6), -.3, .8, 'spear', 4, HOLZ); [leute(k, (x, 0, 1.1), PI, T) for x in (-.8, -.3, .2)]; [federfahne(k, (e * 1.95, 0, 1.8), 1.7) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n17_range_0(k):                                                     # Schießplatz: Lehmwall mit Strohscheiben, Schattendach, Bogen- und Speerschleuder-Gestelle
    bod(k, 4.45, 4.45, GND); stumpf(k, ADOBE2, (0, 0, -1.75), 4.0, .9, 3.6, .35, .55); [target(k, (x, .1, -1.2), 0, 1.0) for x in (-1.2, 0, 1.2)]; [hayb(k, (x, 0, -1.0), .1) for x in (-.6, .6)]
    awn(k, (0, .95, .9), 1.8, .8, .2, 6, T, 0xf2e2bd); [k.rod(HOLZ, (e * .88, 0, z), (e * .88, .95 - (.0 if z < 1 else .2), z), .035, 4) for e in (1, -1) for z in (.9, 1.65)]; stand_(k, (-1.5, 0, 1.15), .3, .8, 'bow', 4, HOLZ); stand_(k, (1.5, 0, 1.2), -.3, .7, 'spear', 4, HOLZ)
    [korb(k, (x, 0, z), 1.0, 0x2a2422) for x, z in ((-.4, 1.25), (.4, 1.3))]; [leute(k, (x, 0, .55), PI, T) for x in (-.5, .5)]; [federfahne(k, (e * 1.95, 0, -.4), 1.5) for e in (1, -1)]; maguey(k, (1.9, 0, 1.9)); k.mark('spots', (0, 0, 1.8), PI)
def n17_range_1(k):                                                     # Schützenhof: Pfeilerhalle auf Sockel, Scheiben vor der Putzmauer, Wachplattform
    bod(k, 4.45, 4.45, GND); wand17(k, (-2.0, -1.95), (2.0, -1.95), .95, PUTZ, .3, ROT, True); [target(k, (x, 0, -1.5), 0, 1.05) for x in (-1.3, -.4, .5)]
    talud(k, (0, 0, .7), 3.2, 1.0, .25, PUTZ2, 0, .2); flachdach_halle(k, (0, .25, .65), 2.8, .9, 1.0, PUTZ, BLAU, 0, 5)
    with k.at((1.6, 0, -1.3)): talud(k, (0, 0, 0), .9, .9, 1.2, PUTZ, 0, .12, None, ROT, .2); almenas(k, .7, .7, 1.4, PUTZ); federfahne(k, (0, 1.4, 0), .9)
    stand_(k, (-1.5, 0, 1.75), .2, .8, 'bow', 4, HOLZ); [korb(k, (x, 0, 1.75), .9, 0x2a2422) for x in (.4, .65)]; k.mark('spots', (0, 0, 1.8), PI)
def n17_stable_0(k):                                                    # Pferch: Lehmmauer, Strohschuppen, Pferde, Tränke, Futtermais
    bod(k, 4.45, 4.45, GND); [wand17(k, a, b, .45, ADOBE, .2, None) for a, b in (((-2.0, -1.0), (2.0, -1.0)), ((-2.0, -1.0), (-2.0, 1.75)), ((2.0, -1.0), (2.0, 1.75)), ((-2.0, 1.75), (-.5, 1.75)), ((.5, 1.75), (2.0, 1.75)))]
    with k.at((0, 0, -1.6)): [k.rod(HOLZ, (x, 0, .3), (x, .95, .3), .04, 5) for x in (-1.6, 0, 1.6)]; k.box(ADOBE, (0, 0, -.25), (3.5, .95, .3), b=.02); dach17(k, (0, .95, 0), 3.4, .8, .5, 0, None)
    [nag(k, (x, 0, z), r, c) for x, z, r, c in ((-1.0, .2, .4, 0x8a5a34), (.2, .55, -.3, 0x5a3c28), (1.2, .0, 2.6, 0xc9a06a))]; trough(k, (0, 0, -.65), 0, .9, HOLZ); [cuex(k, (x, 0, 1.3), .7) for x in (-1.5,)]; [mais(k, (x, 0, 1.3), 3, .9) for x in (1.2,)]; federfahne(k, (-2.0, .45, 1.75), 1.2); k.mark('spots', (0, 0, 2.0), PI)
def n17_stable_1(k):                                                    # Reiterhof: Putzstall mit Boxen, Hofmauer mit Zinnen, Brunnenbecken, Weide
    bod(k, 4.45, 4.45, GND); kasten(k, (0, 0, -1.4), 3.8, 1.1, 1.2, PUTZ, 0, ROT); boxen(k, (0, 0, -.79), 4, 3.2, .78, (0x8a5a34, 0x5a3c28, None, 0xc9a06a), HOLZ, 0xa07848, DUNK)
    [wand17(k, a, b, .55, PUTZ, .22, ROT, True) for a, b in (((-2.0, -.75), (-2.0, 1.8)), ((2.0, -.75), (2.0, 1.8)))]; wasser(k, (1.25, 0, .6), .8, .6, 0x4f9fb4, 0x7cc4d8, .1, PUTZ2); nag(k, (-.5, 0, .7), .5, 0xd8c3a0); trough(k, (-1.4, 0, .4), PI / 2, .8, HOLZ); ahuejote(k, (1.6, 0, 1.5), .9); [federfahne(k, (e * 2.0, .55, 1.8), 1.2) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n17_market_0(k):                                                    # Markt (Tianguis): Binsenmatten mit Mais, Kakao, Chili, Baumwolle, Töpfen; Sonnensegel; Einbaum mit Waren am Kanal
    bod(k, 4.45, 4.45, GND); pfl(k, (0, 0, -.3), 3.8, 3.0, PUTZ2, 0xd2c6ae, .5, .056); wasser(k, (0, 0, 1.75), 4.2, .6, 0x4f9fb4, 0x7cc4d8, .03, PUTZ2); kanu(k, (-.6, .02, 1.75), PI / 2, 1.2, 0xe8c95a); kanu(k, (1.0, .02, 1.75), PI / 2 + .1, 1.0, 0xf6f2ea)
    for x, c in ((-1.05, T), (1.05, 0xc98a3a)): awn(k, (x, .95, -1.65), 1.5, .85, .22, 5, c, 0xf2e2bd, 0, mt(c), 'v'); [k.rod(HOLZ, (x + e * .72, 0, z), (x + e * .72, .95 - (.22 if z > -1 else 0), z), .03, 4) for e in (1, -1) for z in (-1.65, -.8)]
    matte17(k, (-1.05, 0, -1.2), 1.2, .55, 0, waren=(0xe8c95a, 0x6a3a22, 0xc8302a)); matte17(k, (1.05, 0, -1.2), 1.2, .55, 0, waren=(0xf6f2ea, 0x5f9a3e)); [urpu(k, (1.05 + x, .02, -1.3), .8, TEZ, OCK) for x in (-.45,)]
    matte17(k, (-1.0, 0, .4), 1.1, .6, .2, waren=(0x8a3a6a, 0xe8c95a)); matte17(k, (1.0, 0, .35), 1.1, .6, -.2, waren=(0x3d8fb5, 0xc8302a)); [urpu(k, (x, 0, z), .9, TEZ, OCK) for x, z in ((1.75, .9), (1.6, 1.05))]
    [leute(k, (x, 0, z), r, c) for x, z, r, c in ((-1.0, .95, PI, T), (1.0, .9, PI, 0xc98a3a), (0, .0, .5, T))]; [federfahne(k, (e * 2.0, 0, -.3), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 1.1), PI)
def n17_market_1(k):                                                    # Markthalle: Pfeilerhalle auf Sockel, Richterplattform, Stände unter Tuch, Kanal mit Booten
    bod(k, 4.45, 4.45, GND); talud(k, (0, 0, -1.45), 3.8, 1.3, .3, PUTZ2, 0, .2); flachdach_halle(k, (0, .3, -1.5), 3.4, 1.05, 1.1, PUTZ, ROT, 0, 6); [matte17(k, (x, .3, -1.6), .7, .4, 0, waren=(c,)) for x, c in ((-1.0, 0xe8c95a), (0, 0x6a3a22), (1.0, 0xc8302a))]
    talud(k, (0, 0, .05), .9, .7, .35, PUTZ, 0, .2, None, BLAU, .1); [leute(k, (x, .45, .05), PI * 0, T) for x in (-.15, .15)]
    for e in (1, -1): awn(k, (e * 1.35, .9, -.05), 1.1, .75, .2, 4, T, 0xf2e2bd); [k.rod(HOLZ, (e * 1.35 + q * .52, 0, z), (e * 1.35 + q * .52, .9 - (.2 if z > .3 else 0), z), .03, 4) for q in (1, -1) for z in (-.05, .7)]; matte17(k, (e * 1.35, 0, .35), .8, .45, 0, waren=(0xf6f2ea, 0x8a3a6a))
    wasser(k, (0, 0, 1.75), 4.2, .55, 0x4f9fb4, 0x7cc4d8, .03, PUTZ2); kanu(k, (.5, .02, 1.75), PI / 2, 1.1, 0xe8c95a); [federfahne(k, (e * 1.95, .3, -1.95), 1.4) for e in (1, -1)]; k.mark('spots', (0, 0, 1.2), PI)
def n17_temple_0(k):                                                    # Heilstätte: Schwitzbad, Kräuterbeete, Haus der Heilkundigen, Wasserkrüge
    bod(k, 4.45, 4.45, GND); kasten(k, (1.0, 0, -1.35), 1.8, .9, 1.1, PUTZ, 0, TUERK); tuer17(k, (1.0, 0, -.8), .34, .6); heil(k, (1.0, 1.25, -.78), .14); temazcal(k, (-1.1, 0, -1.2), 1.1, .3)
    beet(k, (-1.2, 0, .5), 1.1, .6, 5, 0, (0x8e6bd8, 0x7fae4a, 0xf2b705, 0x5f9440), ADOBE2); beet(k, (1.1, 0, .55), 1.1, .6, 5, 0, (0xd34a7a, 0x7fae4a, 0xf2b705), ADOBE2); [maguey(k, (x, 0, 1.6), .9) for x in (-1.7, 1.7)]; kessel(k, (0, 0, .3), .9); [urpu(k, (x, 0, 1.4), .9, TEZ, OCK) for x in (-.25, .0)]; federfahne(k, (-1.95, 0, -.3), 1.3); leute(k, (.3, 0, 1.0), PI, T); k.mark('spots', (0, 0, 1.9), PI)
def n17_temple_1(k):                                                    # Haus der Heilung: Hof mit Pfeilerhalle, zwei Schwitzbäder, Garten mit Wasserbecken und Blumen
    bod(k, 4.45, 4.45, GND); talud(k, (0, 0, -1.5), 3.8, 1.2, .3, PUTZ2, 0, .2); flachdach_halle(k, (0, .3, -1.55), 3.2, 1.0, 1.15, PUTZ, TUERK, 0, 5); heil(k, (0, 1.75, -1.0), .16)
    [temazcal(k, (e * 1.5, 0, -.1), .85, -e * .4) for e in (1, -1)]; wasser(k, (0, 0, .7), 1.6, .9, 0x4f9fb4, 0x7cc4d8, .08, PUTZ2); [k.ball(0xd34a7a if i % 2 else 0xf6e06a, (k.R(-.6, .6), .09, .7 + k.R(-.3, .3)), .04, 0) for i in range(6)]
    for e in (1, -1): beet(k, (e * 1.4, 0, 1.4), 1.0, .5, 4, 0, (0x8e6bd8, 0x7fae4a, 0xf2b705), ADOBE2); ahuejote(k, (e * 1.95, 0, .8), .9); federfahne(k, (e * 1.95, .3, -1.95), 1.2)
    kessel(k, (0, 0, 1.75), .9); k.mark('spots', (0, 0, 1.9), PI)
def n17_siege_0(k):                                                     # Werkplatz für Belagerungsgerät: Strohschuppen, Holz, Seile, Katapult in Arbeit
    bod(k, 4.45, 4.45, GND)
    with k.at((0, 0, -1.42)): [k.rod(HOLZ, (x, 0, .45), (x, 1.05, .45), .05, 5) for x in (-1.7, -.55, .55, 1.7)]; k.box(ADOBE, (0, 0, -.3), (3.7, 1.05, .32), b=.02); dach17(k, (0, 1.05, .05), 3.7, 1.0, .6, 0, None); brt(k, (-1.0, 0, 0), 5, .5, 1.0); [k.cyl(0xc9b07a, (x, 0, .1), .2, .12, 9) for x in (.5, .95)]
    onager(k, (-.8, 0, .55), .35, 1.1); [k.rock(BAS, (x, 0, z), .16, 9) for x, z in ((.9, .4), (1.25, .6), (1.05, .78))]; stp(k, (1.3, 0, 1.6), 2, 3, .9, .08, .2, HOLZ, 0xb89a5c); lg(k, (-.2, 0, 1.5), 1.1, .1, .3, HOLZ); leute(k, (.3, 0, .9), .4, T); federfahne(k, (-1.95, 0, 1.4), 1.5); k.mark('spots', (.2, 0, 1.0), PI)
# ====================================================================== kleine Bauten
def n17_tower_0(k):                                                     # Ausguck: Holzgerüst auf Steinsockel mit Strohdach, Leiter, Signaltrommel
    bod(k, 2.85, 2.85, GND); talud(k, (0, 0, -.15), 1.2, 1.2, .5, BAS, 0, .15); [k.rod(HOLZ, (x, .5, z), (x * .8, 2.5, z * .8), .05, 5) for x in (-.4, .4) for z in (-.55, .25)]; bx(k, HOLZ, (0, 2.45, -.15), (1.0, .08, 1.0)); [k.rod(HOLZ, (x, 2.5, z), (x, 2.85, z), .03, 4) for x in (-.42, .42) for z in (-.57, .27)]
    walm(k, (0, 2.85, -.15), 1.0, 1.0, .55); ladder(k, (.45, .5, .55), (.4, 2.4, .2)); lat(k, [(.12, 2.53), (.12, 2.75)], 0x8a5a34, 8, (-.2, 0, -.1), cap=0xe9dcc0); federfahne(k, (0, 3.4, -.15), .6); k.mark('spots', (0, 0, 1.15), PI)
def n17_tower_1(k):                                                     # Wachturm: Putzturm auf Talud mit Zinnen, roten und blauen Bändern, Fahnen
    bod(k, 2.85, 2.85, GND); talud(k, (0, 0, -.1), 1.6, 1.6, .6, OCK, 0, .15, None, ROT, .15); kasten(k, (0, .75, -.1), 1.15, 2.2, 1.15, PUTZ, 0, BLAU); tuer17(k, (0, .75, .475), .32, .58); [qd(k, DUNK, (0, y, .478), (.16, .2)) for y in (1.8, 2.3)]
    schild17(k, (0, 1.5, .48), .14); [federfahne(k, (e * .85, 0, .75), 1.4) for e in (1, -1)]; federfahne(k, (0, 3.03, -.1), .8); k.mark('spots', (0, 0, 1.2), PI)
def n17_arms_0(k):                                                      # Werkstatt der Klingen: Obsidiankerne, Schlagplatz, Holzschwerter mit Steinkanten im Gestell, Kupferofen
    bod(k, 2.85, 2.85, GND); kasten(k, (-.4, 0, -.75), 1.6, .85, .8, ADOBE, 0, ROT, zc=ADOBE); awn(k, (-.4, .8, -.35), 1.5, .6, .18, 5, T, 0xf2e2bd)
    [k.rock(0x1c1a20, (x, 0, z), (.1, .12, .1), 9) for x, z in ((.6, .1), (.8, .25), (.7, -.05))]; [k.ball(0x2a2a34, (x, .03, z), .03, 0) for x, z in ((.4, .5), (.5, .55), (.3, .45), (.55, .4))]
    with k.at((-.8, 0, .4)): [k.beam(HOLZ, (e * .4, 0, 0), (e * .4, .5, 0), .05, .05, 0) for e in (1, -1)]; bx(k, HOLZ, (0, .46, 0), (.95, .05, .06)); [(bx(k, 0x8a6440, (x, .05, .07), (.06, .55, .025), (-.2, 0, 0)), [bx(k, 0x1c1a20, (x + q * .035, .25 + i * .1, .075), (.015, .05, .02), (-.2, 0, 0)) for q in (1, -1) for i in range(3)]) for x in (-.25, 0, .25)]
    with k.at((.75, 0, -.6)): lat(k, [(.25, 0), (.22, .35), (.12, .6)], [TEZ, ADOBE2], 8, cap=DUNK); k.ball(0xffb04a, (0, .62, 0), .07, 0, m='g'); k.mark('fire', (0, .65, 0)); k.mark('smoke', (0, .8, 0))
    leute(k, (.3, 0, .2), .4, T); federfahne(k, (1.15, 0, .95), 1.2); k.mark('spots', (0, 0, 1.15), PI)
def n17_know_0(k):                                                      # Haus der Bücher: Putzhaus mit Pfeilern, Faltbücher auf Pulten, Kalenderscheibe, Schreibmatte
    bod(k, 2.85, 2.85, GND); flachdach_halle(k, (0, 0, -.6), 2.2, 1.0, 1.05, PUTZ, BLAU, 0, 4); [codex(k, (x, .45, -.75), 0, 1.0) for x in (-.5, .45)]; [bx(k, HOLZ, (x, 0, -.75), (.4, .44, .25)) for x in (-.5, .45)]
    kalender(k, (-.75, 0, .75), .32); bx(k, BAS2, (-.75, 0, .75), (.5, .06, .2)); [korb(k, (x, 0, z), .9, f) for x, z, f in ((-1.15, .3, 0xf2ead6), (-.95, .2, 0x3d8fb5))]; becken(k, (1.15, 0, .5), .8); matte17(k, (.55, 0, .65), .7, .45, 0); [codex(k, (.55 + x, .02, .65), 0, .8) for x in (-.15, .2)]; leute(k, (.55, 0, .3), PI * 0, T, 0x9a6a44, .9); federfahne(k, (1.15, 0, -.2), 1.3); k.mark('spots', (0, 0, 1.2), PI)
def n17_castle_0(k):                                                    # Festung: geböschte Ringmauer mit Zinnen und Ecktürmen, Tor, im Inneren Stufenbau mit Kriegerhalle, Fahnen
    bod(k, 6.0, 6.0, GND, 24); W = 2.6
    for a, b in (((-W, -W), (W, -W)), ((-W, -W), (-W, W)), ((W, -W), (W, W)), ((-W, W), (-.65, W)), ((.65, W), (W, W))):
        L = math.dist(a, b); r = math.atan2(-(b[1] - a[1]), b[0] - a[0])
        with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r): talud(k, (0, 0, 0), L + .2, .7, .5, OCK, 0, .2); k.box(PUTZ, (0, .5, 0), (L, .55, .44), b=.02); bx(k, ROT, (0, .88, 0), (L + .01, .08, .45)); almenas(k, L, .44, 1.05, PUTZ, .34, .13, 'vh')
    for x, z in ((-W, -W), (W, -W), (-W, W), (W, W), (-.8, W), (.8, W)): talud(k, (x, 0, z), .9, .9, .8, OCK, 0, .14, None, BLAU, .2); almenas(k, .72, .72, 1.0, PUTZ, .25, .13)
    [federfahne(k, (x, 1.0, W), 1.1) for x in (-.8, .8)]; [federfahne(k, (x, 1.0, z), 1.0) for x, z in ((-W, -W), (W, -W))]
    H = stufen(k, (0, 0, -.7), 3.0, 2.4, [(.55, .25), (.55, .25), (.5, 0)], PUTZ, 0, (ROT, BLAU)); treppe17(k, (0, 0, .95), .8, H, 1.2, 12, kopf=True); flachdach_halle(k, (0, H, -.95), 2.0, 1.0, 1.0, PUTZ, ROT, 0, 4); federfahne(k, (0, H + 1.16, -1.15), 1.1)
    [becken(k, (x, H, -.35), .8) for x in (-.7, .7)]; [schild17(k, (x, H + .6, -.44), .14) for x in (-.55, .55)]; [maguey(k, (x, 0, z), .9) for x, z in ((-1.8, 1.6), (1.8, 1.6), (-1.8, -1.9))]; k.mark('spots', (0, 0, 2.75), PI)
def n17_store_0(k):                                                     # Speicher: vier Cuexcomatl auf Steinsockeln, Lagerhaus, Säcke und Körbe mit Mais und Bohnen
    bod(k, 4.4, 2.9, GND); [cuex(k, (x, 0, -.6), 1.05) for x in (-1.75, -1.05, -.35)]; kasten(k, (1.1, 0, -.6), 1.6, .95, 1.05, ADOBE, 0, ROT, zc=ADOBE, zeug=True); tuer17(k, (1.1, 0, -.075), .36, .62)
    [sck(k, (x, 0, z), 1.0) for x, z in ((-1.6, .55), (-1.35, .7), (-1.5, .85))]; [korb(k, (x, 0, z), 1.0, f) for x, z, f in ((-.6, .6, 0xe8c95a), (-.35, .75, 0x6a3a22), (.2, .7, 0xc8302a))]; leute(k, (.8, 0, .7), .3, T); federfahne(k, (2.0, 0, .9), 1.5); k.mark('spots', (0, 0, .95), PI)
def n17_wood_0(k):                                                      # Holzplatz: Schuppen, Stämme, halbfertiger Einbaum, Weiden am Kanal
    bod(k, 4.4, 2.9, GND)
    with k.at((-1.1, 0, -.65)): [k.rod(HOLZ, (x, 0, .45), (x, .9, .45), .04, 5) for x in (-.8, .8)]; k.box(ADOBE, (0, 0, -.35), (1.8, .9, .3), b=.02); dach17(k, (0, .9, .05), 1.8, .95, .55, 0, None); brt(k, (0, 0, .0), 5, .5, 1.0)
    stp(k, (1.0, 0, -.75), 3, 4, 1.5, .1, 0, BARK, HOLZ); kanu(k, (.1, 0, .55), PI / 2, 1.3); axe(k, (-.6, .05, .7), .4, .3, .55, 0xc98a3a); [ahuejote(k, (x, 0, z), .95) for x, z in ((1.9, .7), (1.5, 1.05), (-1.95, .9))]; leute(k, (.5, 0, .9), .6, T); federfahne(k, (.95, 0, 1.0), 1.3); k.mark('spots', (.2, 0, .95), PI)
def n17_stone_0(k):                                                     # Steinbruch: rote Tezontle-Felsen und graue Basaltblöcke, behauene Quader, Schlitten
    bod(k, 4.4, 2.9, GND); [k.rock(mix(c, c2, k.R()), (x, 0, z), (w, h, d), 12) for x, z, w, h, d, c, c2 in ((-1.5, -1.0, .7, .9, .5, TEZ, TEZ2), (-.6, -1.1, .65, 1.15, .45, BAS, BAS2), (.3, -1.05, .6, .85, .5, TEZ, TEZ2), (1.2, -1.1, .55, .7, .45, BAS, BAS2))]
    [bx(k, mix(TEZ, TEZ2, k.R()), (x, 0, z), (.32, .22, .26), (0, k.R(-.3, .3), 0)) for x, z in ((-1.6, .6), (-1.3, .8), (-1.5, .85))]; [bx(k, BAS, (x, 0, z), (.3, .2, .3), (0, k.R(-.3, .3), 0)) for x, z in ((.9, .5), (1.15, .7))]
    with k.at((-.2, 0, .35)): [lg(k, (x, 0, 0), .8, .05, PI / 2, HOLZ) for x in (-.3, .3)]; bx(k, TEZ, (0, .1, 0), (.6, .35, .5)); [k.tube(ROPE, [(e * .2, .3, .25), (e * .25, .1, .8)], .012, 3) for e in (1, -1)]
    leute(k, (.4, 0, .9), .3, T); federfahne(k, (2.0, 0, -.6), 1.5); k.mark('spots', (.4, 0, .95), PI)
def n17_harbor_0(k):                                                    # Kanalhafen: Putzkai mit Treppe, Lagerhaus mit Zinnen, Einbäume, Weiden
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, GND)
    see(k); k.box(PUTZ2, (0, -.45, -.25), (4.4, .67, 1.1), b=.02); bx(k, ROT, (0, .12, .3), (4.41, .05, .02)); [steg(k, x, .7, .3, 2.7, (0xb89a5c, 0xa07848), HOLZ) for x in (-1.45, .45)]; treppe17(k, (1.5, -.45, .9), .5, .65, .6, 5)
    kasten(k, (-.6, 0, -1.85), 2.4, 1.0, 1.0, PUTZ, 0, ROT, zeug=True); [tuer17(k, (x, 0, -1.35), .34, .6) for x in (-1.2, 0)]; cuex(k, (1.5, 0, -1.9), 1.0); [kanu(k, (x, .22, -.35), PI / 2 + r, 1.1, f) for x, r, f in ((-.1, 0, 0xe8c95a), (.9, .15, None))]
    with k.at((1.6, -.45, 2.25)): talud(k, (0, 0, 0), .8, .8, 1.3, PUTZ, 0, .1, None, BLAU, .2); becken(k, (0, 1.5, 0), .8)
    [sck(k, (x, .22, -.5), 1.0) for x in (-.9, -.7)]; [urpu(k, (x, .22, -.35), .9, TEZ, OCK) for x in (-2.0, -.55)]; [federfahne(k, (x, .22, .1), 1.5) for x in (-2.0, 2.0)]; ahuejote(k, (-1.5, 0, -1.1), .9); leute(k, (.45, .22, .0), 0, T); k.mark('spots', (-.4, .2, .1), PI)
# ====================================================================== Mauern und Tor
def n17_walls_c(k):
    k.ao = .6; k.aos = .55; talud(k, (0, 0, 0), .74, .74, .45, PUTZ2, 0, .12); k.box(PUTZ, (0, .45, 0), (.6, .65, .6), b=.02); bx(k, ROT, (0, .9, 0), (.61, .08, .61)); almenas(k, .6, .6, 1.1, PUTZ, .3, .12); k.rod(HOLZ, (0, 1.1, 0), (0, 1.35, 0), .02, 4); k.add([(0, 1.35, 0), (.22, 1.3, 0), (0, 1.22, 0)], [(0, 1, 2), (2, 1, 0)], T, 't', jit=0)
def n17_walls_a(k):
    k.ao = .6; k.aos = .35; talud(k, (.375, 0, 0), .75, .5, .35, PUTZ2, 0, .1); k.box(PUTZ, (.375, .35, 0), (.75, .55, .38), b=.015); bx(k, ROT, (.375, .76, 0), (.751, .06, .39))
def n17_gates(k):                                                       # Tor: zwei Talud-Türme mit Zinnen und Federfahnen, Durchgang mit Steinsturz und bemaltem Fries
    bod(k, 4.4, 1.5, GND, 18); k.ao = .9; k.aos = .5
    for s in (1, -1):
        talud(k, (s * 1.95, 0, 0), .6, .55, .4, PUTZ2, 0, .1); k.box(PUTZ, (s * 1.95, .4, 0), (.6, .5, .4), b=.015); x = s * 1.22
        talud(k, (x, 0, 0), .95, 1.4, .7, OCK, 0, .12, None, ROT, .2); kasten(k, (x, .9, 0), .78, 1.35, 1.2, PUTZ, 0, BLAU); [schild17(k, (x, 1.5, e * .61), .15, 0 if e > 0 else PI) for e in (1, -1)]; federfahne(k, (x, 2.33, 0), .7)
    bx(k, BAS, (0, 1.3, 0), (1.7, .14, 1.0)); k.box(PUTZ, (0, 1.44, 0), (1.62, .55, .9), b=.015); [bx(k, c, (0, 1.6, 0), (1.63, .1, .91), m=mt(c)) for c in (ROT,)]; [(bx(k, T, (x, 1.72, e * .455), (.1, .1, .01), m='t')) for x in (-.6, -.3, 0, .3, .6) for e in (1, -1)]; almenas(k, 1.62, .9, 1.99, PUTZ, .32, .12, 'vh')
    with k.part('door', (0, 0, 0)): [bx(k, mix(HOLZ, 0xa07848, k.R()), (-.66 + i * .19, .04, 0), (.15, 1.2, .08)) for i in range(8)]; [bx(k, 0x6a4a30, (0, y, 0), (1.52, .05, .11)) for y in (.25, .65, 1.05)]; schild17(k, (0, .65, .06), .16)
# ====================================================================== Verzeichnis
_G = dict(globals())
ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_17|fhome_17_\d(_[bc])?|uniq_17|n17_\w+)$', n)}
