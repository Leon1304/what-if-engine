# Volk 39 Hunnen (4.–5. Jahrhundert), frei nach der Geschichte: hohe spitze Filzzelte in Rost, Ocker und Dunkelbraun mit aufgenähten Widderhörnern und Pelzsaum, darüber gekreuzte Stangen;
# Holzhallen nach dem Bericht des Priskos über Attilas Hof: geglättete Bohlen, gedrechselte Pfosten, Holztürme, Palisadenringe, Dächer aus Häuten und Fellen, gekreuzte Pferdeköpfe am Giebel.
# Rossschweife mit Goldscheiben, große Bronzekessel mit Pilzhenkeln, Goldschmuck mit roten Granaten, graue Steppenrinder, Wagen, Pferde. Bewusst anders als die weißen Jurten von Volk 15.
# Spielerfarbe in umlaufenden Filzbahnen, Wandfriesen, Dachbahnen, Tüchern, Satteldecken.
# Haupthallen, Wohnhäuser (je Stufe drei Fassungen), Volksbau Großzelt des Khans, alle Bauten, Mauern, Tor; dazu u_khanzelt (abgebautes Großzelt auf dem Ochsenwagen).
from imm import *
from schlank import kiste, schlauch
from sea import fq
from gallier import spirale
from nations import fell, boxen, net, steg, see, heil, beet
def bx(k, c, p, d, r=(0, 0, 0), m=None, ohne=(0,)): kiste(k, c, p, d, r, m or mt(c), None, ohne if not (r[0] or r[2]) else ())
FI, FI2, FI3, FID = 0xa85a34, 0xc98d4e, 0x7b4a34, 0x3a231b               # Filz: Rost, Ocker, Braun, Innenschatten
CR, CR2 = 0xf0dfb8, 0xd9bf90                                            # heller Filz, Aufnäher
HO, HO2, HO3, HOD = 0xb98149, 0x935f35, 0xd6a266, 0x452c1e               # geglättetes Holz
HA, HA2, HA3, HA4 = 0x9a7350, 0x7c5a40, 0xb89468, 0x5e4433               # Häute und Felle
BR, BR2 = 0xb87836, 0xdba052                                            # Bronze
GO, GR = 0xf2b63c, 0xb5202e                                             # Gold, Granat
ROSS, ROSS2 = 0x231815, 0x8e2f22                                        # Rosshaar schwarz, rot gefärbt
GND, HAUT, DUNK = 0xb3a45e, 0xc58f62, 0x24170f
# ====================================================================== Zeichen und Schmuck
WH = [(0, -.5), (0, -.05), (.05, .22), (.2, .42), (.4, .36), (.46, .16), (.34, .02), (.22, .12)]
def widder(k, p, s=.12, ry=0, rx=0, c=CR, m=6):
    """Aufnäher Widderhorn: Stiel, der sich in zwei Schnecken teilt"""
    n = len(WH); L = []
    for i, (x, y) in enumerate(WH): a, b = WH[max(0, i - 1)], WH[min(n - 1, i + 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; q = math.hypot(dx, dy); w = .062 * (1.1 - .05 * i); L += [(x - dy / q * w, y + dx / q * w), (x + dy / q * w, y - dx / q * w)]
    L[0], L[1], L[2] = (0, -.55), (.09, -.5), (0, -.05)
    with k.at(p, ry), k.at((0, 0, 0), 0, 1, rx): k.add([(e * x * s, y * s, 0) for e in (1, -1) for x, y in L], [f[::e] for e, o in ((1, 0), (-1, 2 * n)) for i in range(n - 1) for f in ((o + 2 * i, o + 2 * i + 1, o + 2 * i + 3, o + 2 * i + 2),)], c, mt(c), jit=0)
def fibel(k, p, r=.12, ry=0, n=8, st=5):
    """Goldscheibe mit Granaten, Blick +z"""
    with k.at(p, ry): rng(k, GO, (0, 0, 0), r, .03, n); disc(k, GR, (0, 0, .032), r * .84, n); disc(k, GO, (0, 0, .036), r * .5, n); [disc(k, GO, (math.sin(a) * r * .67, math.cos(a) * r * .67, .037), r * .13, 4) for a in [i / st * TAU for i in range(st)]]; k.ball(GR, (0, 0, .04), r * .26, 0)
PK = [(-.2, 0), (-.2, .3), (-.13, .58), (0, .8), (.02, 1.0), (.12, .86), (.26, .78), (.58, .5), (.61, .4), (.54, .32), (.42, .36), (.27, .46), (.16, .44), (.12, .24), (.17, 0)]
def pkopf(k, p, s=.4, ry=0, c=HO2, t=.055, rz=0, mane=ROSS, auge=True):
    """Geschnitzter Pferdekopf als dicke Bohle, Blick nach +x: Kammmähne, Ohr, Nüster, Granatauge, Farbband am Hals"""
    with k.at(p, ry, s, 0, rz):
        n = len(PK); t = t / s; M = [(0, 14, 13, 1), (1, 13, 12, 2), (2, 12, 11, 3), (3, 11, 6, 5), (3, 5, 4), (11, 10, 7, 6), (10, 9, 8, 7)]
        for z in (1, -1): k.add([(x, y, z * t / 2) for x, y in PK], [f[::z] for f in M], c, jit=.03)
        k.add([(x, y, t / 2) for x, y in PK] + [(x, y, -t / 2) for x, y in PK], [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n - 1)], tint(c, .8), jit=.03)
        A = [(-.2, .06), (-.2, .3), (-.13, .58), (0, .8), (.02, .97)]; B = [(-.29, .1), (-.31, .33), (-.23, .66), (-.1, .9), (-.0, 1.03)]; u = t * .3; V = [(x, y, z) for z in (u, -u) for x, y in A + B]; k.add(V, [f for i in range(4) for f in ((i, i + 1, 6 + i, 5 + i), (11 + i, 10 + i, 15 + i, 16 + i), (5 + i, 6 + i, 16 + i, 15 + i))] + [(0, 5, 15, 10), (4, 14, 19, 9)], mane, mt(mane), jit=.05)
        for z in (1, -1):
            q = z * (t / 2 + .008); f = lambda P, c_: k.add([(x, y, q) for x, y in P], [tuple(range(len(P)))[::z]], c_, mt(c_), jit=0); f([(-.2, .12), (.145, .12), (.12, .22), (-.2, .22)], T); auge and f([(.13, .67), (.18, .62), (.24, .66), (.18, .71)], GR); f([(.5, .44), (.545, .42), (.54, .47)], HOD)
def schweif(k, p, l=.4, c=ROSS, n=5, r=.05):
    """Hängender Rossschweif mit Goldhülse"""
    x, y, z = p; lat(k, [(r * .5, .04), (r * .75, -.02)], GO, 6, p, cap=False); schlauch(k, c, [(x, y, z), (x + .01, y - l * .3, z + .01), (x + .03, y - l * .72, z + .015), (x + .05, y - l, z)], [r * .55, r, r * .85, .001], n)
def rossstab(k, p, h=1.9, s=1., c=ROSS, tuch_=False):
    """Feldzeichen: Goldscheibe mit Mondhorn, Querholz mit drei Rossschweifen"""
    with k.at(p):
        k.rod(HO2, (0, 0, 0), (0, h, 0), .028, 5, .75); w = .21 * s; k.rod(GO, (-w, h - .16, 0), (w, h - .16, 0), .018, 4); [schweif(k, (x, h - .17, 0), l * s, q, 5, .055 * s) for x, l, q in ((-w, .42, c), (w, .42, c))]; schweif(k, (0, h - .2, .035), .55 * s, T, 5, .06 * s)
        for q in (0, PI): fibel(k, (0, h + .04, 0), .105 * s, q, 8, 5)
        schlauch(k, GO, [(-.13 * s, h + .3 * s, 0), (-.12 * s, h + .19 * s, 0), (0, h + .13 * s, 0), (.12 * s, h + .19 * s, 0), (.13 * s, h + .3 * s, 0)], [.004, .018, .024, .018, .004], 4)
        if tuch_: widderfahne(k, (0, h - .3, 0))
def fahne(k, p, h=1.5, w=.52, l=.4): mast(k, p, h, w, l, 'swallow', knob=GO)
KB, KB2, KG = 0x84571f, 0xa87428, 0x4f8f78                                # Kesselbronze mit Grünspan
def hkessel(k, p, s=1., feuer=True, voll=0x6a3a22):
    """Hunnischer Bronzekessel: schlanker Topf auf Kegelfuß, Rippen, eckige Henkel mit Pilzköpfen"""
    with k.at(p, 0, s):
        lat(k, [(.16, 0), (.06, .13), (.14, .2), (.215, .34), (.225, .66), (.25, .7), (.25, .745), (.2, .745), (.2, .68)], [KB, KB, KG, KB, KG, BR2, BR2, KB], 10, cap=voll)
        [k.beam(BR2, (math.sin(a) * .222, .3, math.cos(a) * .222), (math.sin(a) * .232, .68, math.cos(a) * .232), .02, .02, 0) for a in [i / 5 * TAU for i in range(5)]]
        for e in (1, -1):
            for z in (-.09, .09): k.beam(KB2, (e * .225, .7, z), (e * .225, .95, z), .035, .035, 0)
            bx(k, KB2, (e * .225, .93, 0), (.04, .04, .24)); [(k.rod(KB, (e * .225, .96, z), (e * .225, 1.02, z), .013, 4), k.cone(BR2, (e * .225, 1.0, z), .04, .055, 6)) for z in (-.09, 0, .09)]
        if feuer: [k.rod(BARK, (math.cos(a) * .33, .03, math.sin(a) * .33), (math.cos(a) * .1, .09, math.sin(a) * .1), .032, 4) for a in [i / 5 * TAU for i in range(5)]]; [k.ball(EMBER, (math.cos(a) * .19, .05, math.sin(a) * .19), .055, 0, .2, m='g') for a in (.5, 1.8, 3.1, 4.4, 5.6)]; k.mark('fire', (0, .1, .16)); k.mark('smoke', (0, .8, 0))
def hu(k, p, ry=0, c=T, hut=HA2, s=1.):
    """Zierfigur mit Pelzkappe und spitzem Filzkopf"""
    leute(k, p, ry, c, HAUT, s); x, y, z = p; lat(k, [(.063, .42), (.07, .45), (.055, .465), (.03, .53), (0, .565)], [hut, hut, FI, FI], 6, (x, y, z), s=s)
def rind(k, p, ry=0, c=0xcfc6b8, s=1.):
    """Graues Steppenrind mit ausladenden Hörnern"""
    with k.at(p, ry, s): [k.rod(tint(c, .8), (x, 0, z), (x, .26, z), .034, 4, 1.25) for x in (.08, -.08) for z in (.19, -.2)]; k.blob(c, (0, .36, -.02), (.15, .15, .31), 1, .02); rindkopf(k, c); k.rod(tint(c, .7), (0, .42, -.31), (0, .14, -.36), .018, 4, 1.4)
def rindkopf(k, c, n=4):
    k.rod(c, (0, .4, .2), (0, .44, .37), .1, 6, .75); k.blob(tint(c, 1.06), (0, .42, .46), (.06, .065, .11), 0, 0); k.blob(0x4a3a34, (0, .39, .55), (.04, .038, .035), 0, 0); [schlauch(k, [CR, CR, 0x3a2c24], [(g * .045, .48, .42), (g * .17, .52, .41), (g * .235, .62, .43), (g * .22, .74, .45)], [.026, .023, .016, .002], n) for g in (1, -1)]
def ross(k, p, ry=0, c=0x8a5a34, s=1., decke_=True, mane=ROSS): nag(k, p, ry, c, s, decke_, mane, 'pony')
FELLE = (HA, HA2, HA3, HA, HA2, HA4)
def haut_(k, p, w=.4, h=.55, ry=0, c=None, rx=PI / 2):
    """Haut, hängt flach an der Wand"""
    if not rx: return fell(k, p, w, h, ry, c or k.pick(FELLE), 0)
    c = c or k.pick(FELLE); P = [(-.12, -.5), (.12, -.5), (.34, -.62), (.42, -.45), (.33, -.2), (.35, .12), (.52, .34), (.44, .5), (.2, .4), (.1, .6), (-.1, .6), (-.2, .4), (-.44, .5), (-.52, .34), (-.35, .12), (-.33, -.2), (-.42, -.45), (-.34, -.62)]; n = len(P)
    with k.at(p, ry): k.add([(x * w, y * h, .05) for x, y in P] + [(0, 0, .075)], [(i, (i + 1) % n, n) for i in range(n)], c, jit=.05); k.add([(x * w * .5, y * h * .55, .078 - .0) for x, y in ((-.3, -.4), (.3, -.4), (.36, .3), (0, .6), (-.36, .3))], [(0, 1, 2, 3, 4)], tint(c, 1.18), jit=.02)
def spannrahmen(k, p, ry=0, w=.6, h=.75, c=None):
    """Holzrahmen mit aufgespannter Haut"""
    with k.at(p, ry), k.at((0, 0, 0), 0, 1, -.14):
        [k.rod(HO2, (e * w / 2, 0, 0), (e * w / 2, h, 0), .025, 4) for e in (1, -1)]; [k.rod(HO2, (-w / 2 - .05, y, 0), (w / 2 + .05, y, 0), .022, 4) for y in (.1, h - .06)]; P = [(-.32, .17), (.32, .17), (.36, .3), (.27, .45), (.36, .62), (.14, .6), (0, .66), (-.14, .6), (-.36, .62), (-.27, .45), (-.36, .3)]; q = c or k.pick(FELLE); V = [(x * w / .8, y * h / .78, .0) for x, y in P]; k.add(V, [tuple(range(11)), tuple(reversed(range(11)))], q)
        [k.rod(ROPE, V[i], (math.copysign(w / 2, V[i][0]), V[i][1], 0), .006, 3) for i in (2, 3, 9, 10)]
def filzbild(k, p, w=.6, h=.7, ry=0, c=T):
    """Wandteppich aus Filz mit Widderhörnern und Fransen, p = Mitte oben"""
    with k.at(p, ry): k.rod(HO2, (-w / 2 - .05, 0, .02), (w / 2 + .05, 0, .02), .02, 4); V = [(-w / 2, 0, .03), (w / 2, 0, .03), (w / 2, -h, .045), (-w / 2, -h, .045)]; k.add(V, [(3, 2, 1, 0), (0, 1, 2, 3)], FI3 if c == T else T, mt(FI3 if c == T else T)); V = [(-w * .42, -h * .07, .04), (w * .42, -h * .07, .04), (w * .42, -h * .9, .053), (-w * .42, -h * .9, .053)]; k.add(V, [(3, 2, 1, 0)], c, mt(c)); widder(k, (0, -h * .42, .06), min(w, h) * .5); [k.add([(x - w / 10, -h, .045), (x + w / 10, -h, .045), (x, -h - .08, .045)], [(1, 0, 2), (0, 1, 2)], CR) for x in [-w / 2 + w * (i + .5) / 5 for i in range(5)]]
def satz(k, p, ry=0, s=1.):
    """Hoher Holzsattel mit Goldblech auf einem Bock"""
    with k.at(p, ry, s): [k.beam(HO2, (e * .13, 0, z), (e * .02, .34, z), .035, .035, 0) for e in (1, -1) for z in (.16, -.16)]; k.rod(HO, (0, .34, -.24), (0, .34, .24), .05, 6); k.add([(-.13, .27, -.15), (0, .4, -.15), (.13, .27, -.15), (.13, .27, .15), (0, .4, .15), (-.13, .27, .15)], [(0, 1, 4, 5), (1, 2, 3, 4), (5, 4, 1, 0), (4, 3, 2, 1)], T, 't'); [k.add([(-.1, .34, z), (.1, .34, z), (.07, .5, z * 1.15), (0, .54, z * 1.15), (-.07, .5, z * 1.15)], [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], GO) for z in (.15, -.15)]; k.ball(GR, (0, .46, .175), .022, 0)
def bogenst(k, p, ry=0, s=1., n=2):
    """Ständer mit langen ungleichen Bögen und Köchern"""
    with k.at(p, ry, s):
        [k.beam(HO2, (e * .42, 0, q * .13), (e * .42, .62, 0), .045, .045, 0) for e in (1, -1) for q in (1, -1)]; bx(k, HO, (0, .56, 0), (.98, .05, .06)); [hbogen(k, (-.26 + i * .36, .46, .07), .42) for i in range(n)]
        for x in (-.05, .32): lat(k, [(.04, 0), (.055, .3)], T, 6, (x, .2, .08), cap=DUNK, rx=.12); [k.box(CR, (x - .02 + j * .02, .5, .11 + (j % 2) * .015), (.012, .09, .012), b=0) for j in range(3)]
def hbogen(k, p, L=.4, ry=0, c=HO2, r=.014):
    """Hunnenbogen: oberer Arm länger als der untere, Knochenenden"""
    with k.at(p, ry): schlauch(k, [CR, c, FI, c, c, CR], [(.0, -L * .72, 0), (.07, -L * .55, 0), (.115, -L * .25, 0), (.075, 0, 0), (.13, L * .4, 0), (.08, L * .85, 0), (-.02, L * 1.12, 0)], [r * .7, r, r * 1.3, r * 1.5, r * 1.3, r, r * .6], 4); k.rod(CR, (0, -L * .72, 0), (-.02, L * 1.12, 0), .004, 3)
def pfade(k, p, w, d, c=0xc9b578):
    """Festgetretener Platz"""
    lat(k, [(1., 0), (.97, .012)], c, 14, (p[0], .043, p[2]), s=(w / 2, 1, d / 2))
# ====================================================================== Filzzelte
def kegel(k, p, r, h, n=12, rows=4, C=(FI, FI2), band=1, muster='widder', spitz=1.32, saum=True, tip='stangen', ph=0., rt=.07, boden=True):
    """Hoher, eingezogener Filzkegel: Bahnen im Wechsel, Band in Spielerfarbe mit Aufnähern, Pelzsaum, gekreuzte Stangen. p = Mitte auf Traufhöhe"""
    with k.at(p):
        A = [(math.sin(ph + i / n * TAU), math.cos(ph + i / n * TAU)) for i in range(n)]; g = lambda i: (i + 1) % n; R = lambda t: rt + (r - rt) * (1 - t) ** spitz; q = math.cos(PI / n); B = band if isinstance(band, tuple) else (band,)
        for j in range(rows):
            a, b = j / rows, (j + 1) / rows; ra, rb, ya, yb = R(a), R(b), a * h, b * h; t = j in B
            for i in range(n):
                c = T if t else C[(i // (2 if n >= 12 else 1)) % len(C)]; k.add([(A[i][0] * ra, ya, A[i][1] * ra), (A[g(i)][0] * ra, ya, A[g(i)][1] * ra), (A[g(i)][0] * rb, yb, A[g(i)][1] * rb), (A[i][0] * rb, yb, A[i][1] * rb)], [(0, 1, 2, 3)], c, mt(c), jit=.05)
                if t and muster:
                    m = ph + (i + .5) / n * TAU; rm, ym = (ra + rb) / 2 * q + .008, (ya + yb) / 2; w = (yb - ya); kip = -math.atan2((ra - rb) * q, w); o = (math.sin(m) * rm, ym, math.cos(m) * rm); s = min(2 * rm * math.tan(PI / n) * .74, w * .8)
                    if muster == 'widder': widder(k, (o[0], ym + s * .16, o[2]), s * .92, m, kip, CR, 5)
                    else:
                        with k.at(o, m), k.at((0, 0, 0), 0, 1, kip): disc(k, CR, (0, 0, .004), s * .42, 4); disc(k, FI3, (0, 0, .008), s * .22, 4)
            if t:
                for y, rr in ((ya, ra), (yb, rb)): lat(k, [(rr + .004, y - .02), (rr + .012, y), (rr - .002, y + .022)], CR, n, ph=ph, cap=False)
        if saum:                                                         # Pelzsaum mit ungleichen Zotten
            c = HA4
            for i in range(n):
                a, b = A[i], A[g(i)]; m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); f = lambda v, rr, y: (v[0] * rr, y, v[1] * rr); u = [f(a, r + .035, .015), f(b, r + .035, .015)]; o = (m[0], .3, m[1]); fq(k, [f(a, R(.09) + .012, h * .09), f(b, R(.09) + .012, h * .09), u[1], u[0]], o, k.pick((HA4, HA2, HA)), jit=.08)
                [fq(k, [f(x, r + .035, .015), f(y, r + .035, .015), f(((x[0] + y[0]) / 2, (x[1] + y[1]) / 2), r + .02, -k.R(.06, .11))], (m[0], 0, m[1]), k.pick((HA4, HA2)), jit=.08) for x, y in ((a, m), (m, b))]
        if boden: k.add([(x * r, .0, z * r) for x, z in A], [tuple(range(n))[::-1]], FID)
        lat(k, [(rt + .03, h - .07), (rt + .035, h + .02), (rt + .005, h + .03)], CR2, 8, cap=DUNK)
        if tip in ('stangen', 'schweif'): l = .16 + .14 * min(1.3, r); [k.rod(HO2, (math.sin(a) * rt * .5, h - .04, math.cos(a) * rt * .5), (-math.sin(a) * l * .62, h + l, -math.cos(a) * l * .62), .02, 4, .7) for a in [i / 5 * TAU + .3 for i in range(5)]]
        if tip == 'schweif': l = .55; k.rod(HO2, (0, h, 0), (0, h + l, 0), .022, 5); [fibel(k, (0, h + l + .07, 0), .095, q_) for q_ in (0, PI)]; schweif(k, (.0, h + l, .03), .42, T); schweif(k, (.03, h + l, -.03), .42, ROSS)
def tuerz(k, z, w=.36, h=.62, c=T, y=0.):
    """Zelttür: geschnitzter Rahmen mit Goldscheibe, zurückgeschlagene Filzklappe"""
    with k.at((0, y, z)): [bx(k, HO2, (e * (w / 2 + .03), 0, -.06), (.06, h, .2)) for e in (1, -1)]; bx(k, HO, (0, h, -.06), (w + .22, .07, .24), ohne=()); bild_(k, DUNK, [(-w / 2, 0), (w / 2, 0), (w / 2, h), (-w / 2, h)], .0); k.add([(-w / 2, h, .03), (w * .1, h, .035), (-w * .16, h * .5, .07), (-w * .36, 0, .05), (-w / 2, 0, .04)], [(4, 3, 2, 1, 0), (0, 1, 2, 3, 4)], c, mt(c)); fibel(k, (0, h + .04, .065), .06, 0, 6, 3)
def bild_(k, c, P, z=0., m=None): k.add([(x, y, z) for x, y in P], [tuple(range(len(P)))], c, m or mt(c), jit=.01)
def zelt(k, p, r=.8, h=1.5, ry=0, n=10, C=(FI, FI2), wand=.4, band=1, muster='raute', tip='stangen', tuer=True, rows=4, wc=None, seile=False, tw=.34):
    """Filzzelt: schräge Filzwand mit Lattengürtel, darüber der hohe Kegel"""
    with k.at(p, ry):
        ph = PI / n; q = math.cos(PI / n); wc = wc or C[0]; hw = wand
        lat(k, [(r * 1.02, 0), (r * 1.0, .07)], FID, n, ph=ph, cap=False); lat(k, [(r, .07), (r * .94, hw)], wc, n, ph=ph, cap=False); lat(k, [(r * .985 + .012, .16), (r * .98 + .012, .2)], ROPE, n, ph=ph, cap=False)
        for i in range(n):                                               # Zacken in Creme rings um die Wand
            a, b = ph + i / n * TAU, ph + (i + 1) / n * TAU; m = (a + b) / 2; f = lambda a_, y, o=.012: (math.sin(a_) * (r * (1 - .06 * (y - .07) / max(.1, hw - .07)) + o), y, math.cos(a_) * (r * (1 - .06 * (y - .07) / max(.1, hw - .07)) + o)); v = f(m, hw * .52, 0); v = (v[0] * q * 1.012, v[1], v[2] * q * 1.012); fq(k, [f(a, hw - .01), f(b, hw - .01), v], (math.sin(m), 0, math.cos(m)), CR, jit=.03)
        kegel(k, (0, hw, 0), r * 1.1, h, n, rows, C, band, muster, tip=tip, ph=ph)
        tuer and tuerz(k, r * q + .1, tw, hw + .2)
        if seile: [(k.rod(ROPE, (math.sin(a) * r * .8, hw + h * .25, math.cos(a) * r * .8), (math.sin(a) * (r + .42), .04, math.cos(a) * (r + .42)), .009, 3), k.rod(HO2, (math.sin(a) * (r + .42), 0, math.cos(a) * (r + .42)), (math.sin(a) * (r + .46), .13, math.cos(a) * (r + .46)), .018, 4)) for a in [i / 6 * TAU + PI / 6 for i in range(6)]]
        k.mark('smoke', (0, hw + h + .1, 0))
def spitzzelt(k, p, r=.6, h=1.3, ry=0, n=8, C=(FI3, HA3), band=1):
    """Einfaches Hautzelt: Kegel bis zum Boden, offene Klappe"""
    with k.at(p, ry):
        ph = PI / n; kegel(k, (0, .05, 0), r, h, n, 4, C, band, 'raute', 1.12, True, 'stangen', ph, boden=False); q = r * math.cos(ph); kip = -math.atan2(q * .8, h * .75)
        with k.at((0, .05, q + .05), 0, 1, kip): bild_(k, DUNK, [(-.14, 0), (.14, 0), (.05, .56), (-.05, .56)], .02); [k.add([(e * .14, 0, .025), (e * .3, .02, .06), (e * .18, .36, .06), (e * .05, .56, .025)], [(0, 1, 2, 3), (3, 2, 1, 0)], T, 't') for e in (1, -1)]
# ====================================================================== Holzbau
def pfosten(k, p, h, r=.055, c=HO, c2=T):
    """Gedrechselter Pfosten mit Farbring und Goldkappe"""
    lat(k, [(r * 1.4, 0), (r * 1.35, .07), (r * .85, .11), (r * 1.15, h * .3), (r * .8, h * .45), (r * 1.25, h * .5), (r * .8, h * .56), (r * 1.1, h * .74), (r * .85, h - .1), (r * 1.4, h - .04), (r * 1.4, h)], [HO2, HO2, c, c, c2, c2, c, c, GO, GO], 7, p)
def fenh(k, p, ry=0, w=.17, h=.22):
    """Fenster im geschnitzten Rahmen mit Rautengitter"""
    with k.at(p, ry): pl(k, HO3, (0, -.035, 0), (w + .09, h + .08, .035)); qd(k, GLOW, (0, 0, .038), (w, h), 'g'); qd(k, HOD, (0, 0, .042), (.022, h)); qd(k, HOD, (0, h / 2 - .01, .043), (w, .02)); pl(k, HO2, (0, h + .05, 0), (w + .15, .035, .06))
def torh(k, p, w=.42, h=.68, ry=0, c=HO2):
    """Hallentor: Bohlen, Bronzebänder, gedrechselte Pfosten, geschnitzter Sturz"""
    with k.at(p, ry): qd(k, DUNK, (0, 0, .012), (w + .04, h + .02)); [pl(k, mix(c, HOD, k.R(0, .4)), (-w / 2 + w * (i + .5) / 4, .01, .012), (w / 4 * .9, h * .97, .02)) for i in range(4)]; [pl(k, BR2, (0, h * y, .028), (w * .94, .04, .012)) for y in (.22, .7)]; [pl(k, T, (e * (w / 2 + .05), 0, 0), (.09, h, .055)) for e in (1, -1)]; pl(k, HO3, (0, h, -.01), (w + .32, .1, .1)); fibel(k, (0, h + .05, .09), .055, 0, 6, 3); bx(k, HO2, (0, 0, .1), (w + .24, .05, .2))
def bohlen(k, w, h, d, c=HO, fries=True, seiten='vhlr', st=.19):
    """Wände aus senkrechten geglätteten Bohlen, Schwelle, Rähm und Farbfries mit Goldscheiben"""
    bx(k, HO2, (0, 0, 0), (w, h, d)); bx(k, HOD, (0, 0, 0), (w + .1, .08, d + .1))
    for q, L, o, r in (('v', w, d / 2, 0), ('h', w, d / 2, PI), ('r', d, w / 2, PI / 2), ('l', d, w / 2, -PI / 2)):
        if q not in seiten: continue
        with k.at((0, 0, 0), r), k.at((0, 0, o)):
            n = max(3, round(L / st)); [pl(k, mix(c, HO3 if i % 2 else HO2, k.R(0, .45)), (-L / 2 + L * (i + .5) / n, .08, 0), (L / n * .9, h - .08, .022)) for i in range(n)]
            if fries: pl(k, T, (0, h - .25, 0), (L + .05, .14, .034)); [pl(k, GO, (0, y, 0), (L + .06, .02, .042)) for y in (h - .265, h - .112)]; m = max(2, round(L / .36)); [(disc(k, GO, (-L / 2 + L * (i + .5) / m, h - .18, .038), .048, 6), disc(k, GR, (-L / 2 + L * (i + .5) / m, h - .18, .043), .026, 4)) for i in range(m)]
def felldach(k, p, w, L, h, over=.24, eo=.24, ry=0, rows=3, n=None, band=lambda i, n: abs(i - (n - 1) / 2) < .8, sch=.1, koepfe=.42, ort=HO2, first=T, C=FELLE):
    """Dach aus überlappenden Häuten mit zottigen Unterkanten, First entlang z, an den Enden hochgezogen, gekreuzte Pferdeköpfe"""
    X = w / 2 + over; y0 = -h * over / (w / 2) * .72; Z = L / 2 + eo; H = h - y0; n = n or max(3, round(2 * Z / .42)); t0 = .05; dl = math.hypot(X, H); nx, ny = H / dl * t0, X / dl * t0
    with k.at(p, ry):
        f = lambda t, z: (X * (1 - t), y0 + H * (t * .86 + .14 * t * t) + sch * (z / Z) ** 2 * (.35 + .65 * t))
        for s in (1, -1):
            for j in range(rows):
                a, b = j / rows, (j + 1) / rows
                for i in range(n):
                    z0, z1 = -Z + 2 * Z * i / n, -Z + 2 * Z * (i + 1) / n; q = band and band(i, n); c = T if q else k.pick(C); m = mt(c); A, B, D, E = f(a, z0), f(a, z1), f(b, z1), f(b, z0); o = (s * H, X, 0); zm = (z0 + z1) / 2; u = f(max(0, a - .05), zm); th = 1. + .25 * ((i + j) % 2)
                    fq(k, [(s * (A[0] + nx * th), A[1] + ny * th, z0), (s * (u[0] + nx * th), u[1] + ny * th - (.05 if j == 0 else .0), zm), (s * (B[0] + nx * th), B[1] + ny * th, z1), (s * (D[0] + nx * .25), D[1] + ny * .25, z1), (s * (E[0] + nx * .25), E[1] + ny * .25, z0)], o, c, m, .07)
                    fq(k, [(s * (A[0] + nx * th), A[1] + ny * th, z0), (s * (u[0] + nx * th), u[1] + ny * th - (.05 if j == 0 else 0), zm), (s * (B[0] + nx * th), B[1] + ny * th, z1), (s * (B[0] - nx * .2), B[1] - ny * .2, z1), (s * (A[0] - nx * .2), A[1] - ny * .2, z0)], (s, -.8, 0), tint(c, .7) if c != T else T, m, .05)
            for a, b, e in ((-Z, 0, 1), (0, Z, 1)): P = [f(0, a), f(0, b), f(1, b), f(1, a)]; fq(k, [(s * max(0, x[0] - nx * .8), x[1] - ny * .8, z) for x, z in zip(P, (a, b, b, a))], (-s * H, -X, 0), HOD)
            for e in (1, -1): A, B = f(0, Z), f(1, Z); k.beam(ort, (s * (A[0] + nx * .4), A[1] + ny * .2, e * (Z + .015)), (0, B[1] + ny * .1, e * (Z + .015)), .05, .13, 0)
        P = [(0, f(1, z)[1] + .035, z) for z in (-Z - .03, -Z * .5, 0, Z * .5, Z + .03)]; [k.beam(first if first != T else ort, P[i], P[i + 1], .12, .1, 0) for i in range(4)]
        if first == T: [k.beam(T, (0, f(1, z - .0)[1] + .055, z - .13), (0, f(1, z)[1] + .055, z + .13), .15, .1, 0, m='t') for z in (-Z * .62, 0, Z * .62)]
        if koepfe:
            y = f(1, Z)[1]
            for e in (1, -1): [pkopf(k, (s * .06, y - .02, e * (Z + .02 + .028 * s)), koepfe, 0 if s > 0 else PI, HO, .05, .22 if s < 0 else -.22) for s in (1, -1)]
def giebel(k, w, h, z, c=HO, r=.13, e=1):
    """Bretterdreieck unter dem Dach mit Goldscheibe; z = Ebene, e = Blickrichtung"""
    with k.at((0, 0, 0), 0 if e > 0 else PI), k.at((0, 0, z)):
        bild_(k, HO2, [(-w / 2, 0), (w / 2, 0), (0, h)], 0); n = max(4, round(w / .24))
        for i in range(n): x0, x1 = -w / 2 + w * (i + .06) / n, -w / 2 + w * (i + .94) / n; f = lambda x: h * (1 - abs(x) / (w / 2)) * .96; P = [(x0, 0), (x1, 0), (x1, f(x1)), (x0, f(x0))]; bild_(k, mix(c, HO3 if i % 2 else HO2, k.R(0, .45)), P, .016)
        r and fibel(k, (0, h * .36, .02), r)
def halle(k, p, w=1.8, h=.9, L=1.8, rh=.9, ry=0, tuer=0., f=(), vor=0., over=.24, koepfe=.42, band=None, fries=True, hinten=True, tw=.42, th=.66, c=HO, r=.13, seitf=2, sch=.1, rows=3, seiten='vhlr'):
    """Bohlenhalle mit Giebel nach vorn; vor = Tiefe der offenen Laube, seitf = Fenster je Längsseite"""
    with k.at(p, ry):
        bohlen(k, w, h, L, c, fries, seiten); [pfosten(k, (x * (w / 2 - .0), 0, z * (L / 2 + .02)), h - .1, .055) for x in (1, -1) for z in (1, -1)]
        with k.at((0, h, 0)): giebel(k, w + .02, rh * .97, L / 2 + .01, c, r); giebel(k, w + .02, rh * .97, L / 2 + .01, c, r * .8, -1)
        felldach(k, (0, h, vor / 2), w, L + vor, rh, over, .22, 0, rows, band=band or (lambda i, n: abs(i - (n - 1) / 2) < .8), koepfe=koepfe, sch=sch)
        if tuer is not None: torh(k, (tuer, 0, L / 2 + .02), tw, min(th, h - .24 if fries else h - .1))
        hz = min(.34, h * .36); [fenh(k, (x, hz, L / 2 + .02)) for x in f]; [fenh(k, (e * (w / 2 + .02), hz, -L / 2 + L * (i + .5) / seitf), e * PI / 2) for e in (1, -1) if 'rl'[e < 0] in seiten for i in range(seitf)]; hinten and [fenh(k, (x, hz, -L / 2 - .02), PI) for x in ((-w * .24, w * .24) if w > 1.2 else (0,))]
        if vor: [pfosten(k, (e * (w / 2 - .02), 0, L / 2 + vor), h + .02, .065) for e in (1, -1)]; bx(k, HO2, (0, h - .02, L / 2 + vor), (w + .2, .09, .1), ohne=()); bx(k, HO3, (0, .0, L / 2 + vor / 2 + .04), (w + .06, .06, vor + .06))
def stab(k, x, z, h, r=.05, c=HO2):
    lat(k, [(r, 0), (r * .96, h - .13), (0, h)], [c, HO3], 5, (x, 0, z), k.R())
def pali(k, P, h=.75, r=.055, riegel=True, felle=0, st=None):
    """Palisade aus gespitzten Stämmen durch die Punkte P (x, z), Riegel, dazwischen Häute"""
    st = st or r * 2.15
    for a, b in zip(P, P[1:]):
        L = math.dist(a, b); n = max(1, round(L / st)); [stab(k, a[0] + (b[0] - a[0]) * (i + .5) / n, a[1] + (b[1] - a[1]) * (i + .5) / n, h * k.R(.9, 1.06), r, k.pick((HO2, HO, 0x855631))) for i in range(n)]
        if riegel:
            dx, dz = (b[1] - a[1]) / L * r * 1.3, -(b[0] - a[0]) / L * r * 1.3; [k.beam(HOD, (a[0] + e * dx, h * .62, a[1] + e * dz), (b[0] + e * dx, h * .62, b[1] + e * dz), .035, .055, 0) for e in (1, -1)]
def bogen_(r, a0, a1, n, p=(0, 0)): return [(p[0] + math.sin(a0 + (a1 - a0) * i / n) * r, p[1] + math.cos(a0 + (a1 - a0) * i / n) * r) for i in range(n + 1)]
def wturm(k, p, w=.8, h=1.6, ry=0, dach=.9, wache=True, C=(FI, FI2), leiter=True, zu=.0, felle=True):
    """Holzturm: vier schräge Stämme mit Kreuzstreben, Bohlenbühne mit Brüstung, spitzes Filzdach. zu = verbohlter Sockel"""
    with k.at(p, ry):
        o, u = w * .4, w * .55; [k.rod(HO2, (x * u, 0, z * u), (x * o, h + .75, z * o), .05, 5, .8) for x in (1, -1) for z in (1, -1)]
        for a in range(4):
            with k.at((0, 0, 0), a * PI / 2): y0, y1 = max(.2, zu), h - .1; g = lambda y: u + (o - u) * y / (h + .75); k.beam(HO, (-g(y0), y0, g(y0) + .03), (g(y1), y1, g(y1) + .03), .045, .045, 0); k.beam(HO, (g(y0), y0, g(y0) - .03), (-g(y1), y1, g(y1) - .03), .045, .045, 0)
        if zu: stumpf(k, HO2, (0, 0, 0), u * 2.12, u * 2.12, u * 2.0, u * 2.0, zu); [k.beam(mix(HO, HO3, k.R()), (math.cos(a) * x + math.sin(a) * u * 1.065, .02, -math.sin(a) * x + math.cos(a) * u * 1.065), (math.cos(a) * x + math.sin(a) * u * 1.01, zu, -math.sin(a) * x + math.cos(a) * u * 1.01), .1, .035, 0) for a in (0, PI / 2, PI, -PI / 2) for x in (-u * .62, -u * .2, u * .22, u * .64)]
        W = w * 1.12; bx(k, HO3, (0, h, 0), (W, .07, W), ohne=()); [k.beam(HO2, (e * W * .44, h - .04, -W * .56), (e * W * .44, h - .04, W * .56), .07, .08, 0) for e in (1, -1)]
        for a in range(4):
            with k.at((0, h + .07, 0), a * PI / 2): n = 5; [pl(k, mix(HO, HO2, k.R()), (-W / 2 + W * (i + .5) / n, 0, W / 2 - .03), (W / n * .92, .32 + .05 * (i % 2), .035)) for i in range(n)]; tuch(k, (0, .27, W / 2 + .005), W * .5, .3, 0, T, CR, 1); a % 2 == 0 and widder(k, (0, .16, W / 2 + .045), .16)
        for a in range(4):                                               # Innenseite der Brüstung
            with k.at((0, h + .07, 0), a * PI / 2): k.add([(-W / 2, 0, W / 2 - .034), (W / 2, 0, W / 2 - .034), (W / 2, .3, W / 2 - .034), (-W / 2, .3, W / 2 - .034)], [(3, 2, 1, 0)], HO2)
        n = 8; kegel(k, (0, h + .74, 0), w * .76, dach, n, 3, C, 1, 'raute', 1.25, ph=PI / 8, tip='stangen'); wache and hu(k, (.05, h + .07, .02), .2)
        if leiter: ladder(k, (w * .2, 0, u + .5), (w * .2, h + .02, W / 2 + .03), .2)
def rad_(k, p, r=.25, ry=0, rz=0, t=.055, n=10, sp=6, c=HO2):
    """Speichenrad mit Bronzereif, Achse z"""
    with k.at(p, ry, 1, 0, rz):
        A = [(math.cos(i / n * TAU), math.sin(i / n * TAU)) for i in range(n)]; g = lambda i: (i + 1) % n; w = r * .2; V = [(x * q, y * q, z) for z in (t / 2, -t / 2) for q in (r, r - w) for x, y in A]
        k.add(V, [f for i in range(n) for f in ((i, g(i), n + g(i), n + i), (2 * n + i, 3 * n + i, 3 * n + g(i), 2 * n + g(i)), (n + i, n + g(i), 3 * n + g(i), 3 * n + i))], c, jit=.05); k.add(V, [(i, 2 * n + i, 2 * n + g(i), g(i)) for i in range(n)], BR)
        [k.beam(HO, (0, 0, 0), (math.cos(a) * (r - w * .5), math.sin(a) * (r - w * .5), 0), r * .13, t * .6, 0) for a in [i / sp * TAU for i in range(sp)]]; k.cyl(BR2, (0, 0, -t * .9), r * .2, t * 1.8, 6, 1, (PI / 2, 0, 0))
def wagen(k, p, ry=0, s=1., plane=True, last=None):
    """Wohnwagen der Steppe: vier Speichenräder, Bohlenkasten, gewölbte Filzplane mit Bändern. Achse x, Deichsel +x"""
    with k.at(p, ry, s):
        bx(k, HO2, (0, .28, 0), (1.15, .06, .56), ohne=()); [bx(k, HO, (0, .34, e * .27), (1.15, .16, .04)) for e in (1, -1)]; [bx(k, HO, (e * .56, .34, 0), (.04, .16, .5)) for e in (1, -1)]; [rad_(k, (x, .25, e * .34), .25, 0 if e > 0 else PI, .2) for x in (-.36, .36) for e in (1, -1)]; [k.rod(HOD, (x, .25, -.33), (x, .25, .33), .025, 4) for x in (-.36, .36)]; k.rod(HO2, (.55, .3, 0), (1.05, .1, 0), .028, 4)
        if plane:
            n = 7; A = [(-.31 * math.cos(i / n * PI), .5 + .42 * math.sin(i / n * PI) ** .85) for i in range(n + 1)]; m = 5
            for j in range(m): x0, x1 = -.6 + 1.2 * j / m, -.6 + 1.2 * (j + 1) / m; c = T if j in (1, 3) else (FI, FI2, FI)[j // 2]; k.add([(x, y, z) for x in (x0, x1) for z, y in A], [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], c, mt(c), jit=.05)
            for e in (1, -1): P = [(e * .57, y, z) for z, y in A]; k.add(P, [tuple(range(n + 1)) if e < 0 else tuple(range(n + 1))[::-1]], FID); schlauch(k, HO3, [(e * .6, y + .012, z * 1.03) for z, y in A], [.022] * (n + 1), 4)
        elif last == 'holz': [k.rod(k.pick((BARK, HO2)), (-.5, .42 + j * .12, -.16 + i * .16 + j * .08), (.55, .42 + j * .12, -.16 + i * .16 + j * .08), .07, 6) for j in range(2) for i in range(3 - j)]
        elif last == 'beute': [sck(k, (x, .34, z), .9, c) for x, z, c in ((-.38, .08, CR2), (-.2, -.1, FI2), (.36, .1, CR2))]; bx(k, HO3, (.08, .34, 0), (.34, .2, .26)); bx(k, GO, (.08, .54, 0), (.35, .03, .27)); [k.ball(GO, (.0 + i * .07, .58, (-1) ** i * .04), .04, 0) for i in range(3)]; ballen(k, (-.35, .5, 0), .8, FI2)
        elif last: [k.rock(last, (x, .34, z), .16, 8) for x, z in ((-.3, .08), (0, -.06), (.28, .06), (-.1, .12))]
def feuer(k, p, s=1.): feuerstelle(k, p, s)
def pferch(k, P, h=.42):
    for a, b in zip(P, P[1:]): rail(k, a, b, HO2, h)
def schaedel(k, p, h=1.0, ry=0):
    """Pferdeschädel auf Pfahl"""
    x, y, z = p; k.rod(HO2, p, (x, y + h, z), .026, 5)
    with k.at((x, y + h, z), ry): k.add([(-.05, .1, -.04), (.05, .1, -.04), (.06, .02, .02), (-.06, .02, .02), (-.025, -.13, .15), (.025, -.13, .15), (-.05, 0, -.06), (.05, 0, -.06)], [(0, 3, 2, 1), (3, 4, 5, 2), (0, 1, 7, 6), (1, 2, 7), (0, 6, 3), (3, 6, 4), (2, 5, 7), (6, 7, 5, 4)], CR, jit=.03); [disc(k, DUNK, (e * .035, .03, .034), .018, 4) for e in (1, -1)]; schweif(k, (0, -.02, -.07), .3, ROSS2, 4, .04)
def schildr(k, p, r=.17, ry=0, rx=-.1, c=T):
    """Rundschild mit Goldbuckel und Rand"""
    with k.at(p, ry), k.at((0, 0, 0), 0, 1, rx): rng(k, BR, (0, 0, 0), r * 1.1, .025, 9); disc(k, c, (0, 0, .028), r, 9); [disc(k, CR, (math.sin(a) * r * .66, math.cos(a) * r * .66, .033), r * .16, 4) for a in [i / 5 * TAU for i in range(5)]]; k.cone(GO, (0, 0, .028), r * .32, .06, 6, (PI / 2, 0, 0))
# ====================================================================== Haupthallen (4 × 4)
def hall_0_39(k):                                                       # Häuptlingslager: hohes Filzzelt, zwei Hautzelte, Wohnwagen, Kessel, Pferde
    bod(k, 5.85, 5.85, GND); pfade(k, (0, 0, 1.0), 3.2, 2.6); zelt(k, (0, 0, -.75), 1.35, 2.75, 0, 14, (FI, FI2), .55, 1, 'widder', 'schweif', seile=True, tw=.46)
    spitzzelt(k, (-2.05, 0, -1.35), .62, 1.35, .5); spitzzelt(k, (2.05, 0, -1.5), .66, 1.45, -.5, C=(HA2, HA3)); wagen(k, (2.05, 0, .35), PI / 2 + .25); hkessel(k, (-.95, 0, 1.25), .95)
    pferch(k, [(-2.6, -.2), (-2.6, 1.7), (-1.55, 1.7)]); ross(k, (-2.15, 0, .55), .5); ross(k, (-1.75, 0, 1.2), 1.1, 0xb98a5a, .95); [k.rod(BARK, (.6 + i * .13, .06, 1.15), (.95 + i * .12, .06, 1.4), .05, 5) for i in range(3)]; spannrahmen(k, (1.15, 0, 1.75), -.5); satz(k, (-.35, 0, 1.75), .3); [haut_(k, (x, .02, z), .5, .6, r, c, 0) for x, z, r, c in ((.45, 1.0, .5, HA3), (-.55, .75, -.4, HA2))]
    hu(k, (.35, 0, .85), -.4); hu(k, (-.5, 0, 1.2), -1.2, FI2); [rossstab(k, (e * 1.3, 0, 2.3), 1.95) for e in (1, -1)]; [schaedel(k, (e * 2.4, 0, 2.15), .95) for e in (1, -1)]; k.mark('spots', (0, 0, 2.4), PI)
def hall_1_39(k):                                                       # Bohlenhalle des Fürsten: Giebel mit Pferdeköpfen, Laube, Filzkegel, Holzturm, Palisadenbogen
    bod(k, 5.85, 5.85, GND); pfade(k, (0, 0, 1.3), 2.6, 2.4); halle(k, (0, 0, -1.0), 2.4, 1.1, 2.2, 1.35, 0, 0, (-.8, .8), .55, koepfe=.62, r=.2, seitf=3, tw=.5, th=.8, band=lambda i, n: i % 3 == 1, rows=4)
    zelt(k, (-2.05, 0, -.4), .68, 1.35, .35, 10, (FI3, FI2), .42); wturm(k, (2.1, 0, -1.3), .78, 1.55, -.2)
    pali(k, bogen_(2.7, PI * .16, PI * .44, 5), .72); pali(k, bogen_(2.7, -PI * .44, -PI * .16, 5), .72); pali(k, bogen_(2.72, PI * .7, PI * 1.3, 8), .72); hkessel(k, (1.35, 0, .95), 1.); [pkopf(k, (e * 1.02, 0, 2.5), 1.15, 0 if e > 0 else PI, HO2, .13) for e in (1, -1)]; wagen(k, (-1.75, 0, 1.15), .7, .92, False, 'beute'); satz(k, (.95, 0, 1.75), -.4)
    hu(k, (.55, 0, .95), -.3); hu(k, (-.5, 0, 1.7), .3, FI2); hu(k, (-.35, .06, .4), 0, T); [rossstab(k, (e * .72, 0, 2.35), 2.0) for e in (1, -1)]; k.mark('spots', (0, 0, 2.6), PI)
def hall_2_39(k):                                                       # Attilas Hof nach Priskos: zweistöckige Königshalle, Querflügel, Holztürme, Palisadenring mit Pferdekopftor, Badehaus aus Stein
    bod(k, 5.9, 5.9, GND, 22); pfade(k, (0, 0, 1.2), 3.2, 2.5); bx(k, HO2, (0, .02, -1.2), (4.0, .16, 2.35)); bx(k, HO3, (0, .1, -1.2), (4.1, .1, 2.45)); [bx(k, HO3, (0, .02, .1 + i * .14), (1.1, .15 - i * .05, .15)) for i in range(2)]
    with k.at((0, .2, -1.2)):
        for e in (1, -1): halle(k, (e * 1.35, 0, -.1), 1.15, .82, 1.75, .72, 0, None, (-.0,), koepfe=.42, seitf=2, r=.12, over=.16, seiten='vh' + 'rl'[e < 0])
        halle(k, (0, 0, .0), 1.75, 1.75, 2.1, 1.25, 0, 0, (-.6, .6), 0, koepfe=.7, r=.24, seitf=0, seiten='vh', tw=.52, th=.82, hinten=True, band=lambda i, n: i % 3 == 1, rows=4)
        [fenh(k, (x, 1.12, 1.07), 0, .2, .28) for x in (-.55, 0, .55)]; [fenh(k, (x, 1.12, -1.07), PI) for x in (-.45, .45)]
        bx(k, HO3, (0, .98, 1.22), (1.9, .06, .34), ohne=()); [pfosten(k, (x, 0, 1.34), .98, .055) for x in (-.86, .86)]; [k.rod(GO, (-.9 + i * .3, 1.04, 1.36), (-.9 + i * .3, 1.22, 1.36), .014, 4) for i in range(7)]; k.rod(HO3, (-.94, 1.23, 1.36), (.94, 1.23, 1.36), .024, 5); tuch(k, (0, 1.0, 1.385), 1.8, .16, 0, T, CR, 9)
    [wturm(k, (e * 2.3, 0, -2.2), .74, 1.7, 0, .95, leiter=False) for e in (1, -1)]; pali(k, bogen_(2.72, PI * .12, PI * .55, 7), .8); pali(k, bogen_(2.72, -PI * .55, -PI * .12, 7), .8); [pali(k, [(e * 1.9, -2.6), (e * .2, -2.65)], .8) for e in (1, -1)]
    for e in (1, -1): pkopf(k, (e * .95, 0, 2.5), 1.55, 0 if e > 0 else PI, HO, .15); rossstab(k, (e * .55, 0, 2.2), 2.1); hu(k, (e * .5, 0, 1.55), 0)
    with k.at((-1.75, 0, .85)): lat(k, [(.5, 0), (.48, .5)], [0xb9b0a0], 12); [lat(k, [(.505, y), (.5, y + .02)], 0x938a7b, 12, cap=False) for y in (.16, .32)]; kegel(k, (0, .5, 0), .58, .5, 12, 3, (CR2, FI2), 1, 'raute', 1.1, tip=None); qd(k, DUNK, (0, 0, .5), (.24, .36)); pl(k, HO, (0, .36, .47), (.36, .06, .06)); k.mark('smoke', (0, 1.05, 0))
    hkessel(k, (1.6, 0, .95), 1.15); wagen(k, (1.75, 0, 1.75), .9, .75, False, 'beute'); satz(k, (.9, 0, 1.2), -.6); [ross(k, (-1.15, 0, 1.6), .6, 0xd9cfc0, .9)]; hu(k, (1.1, 0, .75), .5, FI2); k.mark('spots', (0, 0, 2.8), PI)
# ====================================================================== Wohnhäuser (2 × 2)
def fhome_39_0(k):                                                      # a: kleines Filzzelt mit Feuer und Pferd
    bod(k, 2.85, 2.85, GND); zelt(k, (-.15, 0, -.35), .8, 1.4, 0, 10); feuer(k, (.35, 0, .85)); ross(k, (.98, 0, .3), -.4, 0xa97548, .82); ballen(k, (-.95, 0, .65), .9, FI2); fahne(k, (-1.15, 0, .95), 1.2, .42, .32)
def fhome_39_0_b(k):                                                    # b: Hautzelt mit Spannrahmen und Trockenfleisch
    bod(k, 2.85, 2.85, GND); spitzzelt(k, (.2, 0, -.4), .85, 1.75, 0, 10); spannrahmen(k, (-.95, 0, .3), .4); [k.rod(HO2, (x, 0, .8), (x, .6, .8), .024, 4) for x in (.25, 1.05)]; k.rod(HO2, (.2, .58, .8), (1.1, .58, .8), .02, 4); [k.box(c, (.35 + i * .14, .36, .8), (.05, .21, .03), b=0) for i, c in enumerate((0x9c3a2a, 0x8a3024, 0x9c3a2a, 0x7c2a20, 0x9c3a2a))]; hu(k, (-.4, 0, .9), .3, FI2); fahne(k, (-1.15, 0, -.5), 1.2, .42, .32)
def fhome_39_0_c(k):                                                    # c: Wohnwagen mit Vordach und Rind
    bod(k, 2.85, 2.85, GND); wagen(k, (-.1, 0, -.45), 0, 1.2); [k.rod(HO2, (x, 0, .55), (x, .72, .55), .024, 4) for x in (-.75, .45)]; [k.add([(-.8 + i * .26, 1.02, -.12), (-.54 + i * .26, 1.02, -.12), (-.54 + i * .26, .7, .6), (-.8 + i * .26, .7, .6)], [(3, 2, 1, 0), (0, 1, 2, 3)], T if i % 2 else FI2, 't' if i % 2 else 'v') for i in range(5)]; k.add([(-.8, .7, .6), (.5, .7, .6), (.5, .58, .62), (-.8, .58, .62)], [(3, 2, 1, 0), (0, 1, 2, 3)], CR); rind(k, (.75, 0, .95), -1.1, s=.85); feuer(k, (-.55, 0, 1.05), .9); [topf(k, (x, 0, .4), .9, 0x8a5236) for x in (-.4, -.18)]; fahne(k, (1.2, 0, -.7), 1.3, .42, .32)
def fhome_39_1(k):                                                      # a: Bohlenhaus mit Pferdeköpfen
    bod(k, 2.9, 2.9, GND); halle(k, (-.05, 0, -.45), 1.45, .8, 1.35, .85, 0, .3, (-.35,), koepfe=.42, seitf=1); [stp(k, (-1.05, 0, .55), 2, 3, .5, .06, PI / 2, BARK, HO3)]; topf(k, (.85, 0, .55), 1.1, 0x8a5236); hkessel(k, (-.3, 0, .98), .6); fahne(k, (1.15, 0, .75), 1.4)
def fhome_39_1_b(k):                                                    # b: hohes Doppelzelt mit Vorzelt
    bod(k, 2.9, 2.9, GND); zelt(k, (0, 0, -.35), .95, 1.7, 0, 12, (FI2, FI3), .5, 1, 'widder', tw=.38); [k.rod(HO2, (x, 0, 1.0), (x, .76, 1.0), .028, 5) for x in (-.38, .38)]; k.add([(-.34, .95, .5), (.34, .95, .5), (.46, .74, 1.06), (-.46, .74, 1.06)], [(3, 2, 1, 0), (0, 1, 2, 3)], FI); tuch(k, (0, .75, 1.04), .92, .13, 0, T, CR, 7); satz(k, (-.95, 0, .75), .4, .9); ballen(k, (1.0, 0, .55), 1., FI2); ballen(k, (1.05, .2, .5), .85, CR2); fahne(k, (1.2, 0, -.9), 1.5)
def fhome_39_1_c(k):                                                    # c: Haus des Gerbers: Langhaus quer, Häute an der Wand, Bottich
    bod(k, 2.9, 2.9, GND); halle(k, (0, 0, -.6), 1.1, .72, 1.9, .75, PI / 2, None, (), koepfe=.4, seitf=0, hinten=False); torh(k, (.35, 0, -.03), .32, .48); fenh(k, (-.65, .28, -.03)); fenh(k, (-.1, .28, -.03)); [fenh(k, (x, .28, -1.17), PI) for x in (-.5, .5)]; spannrahmen(k, (-.85, 0, .55), .25); spannrahmen(k, (-.15, 0, .7), -.1, c=HA3); lat(k, [(.24, 0), (.27, .28), (.23, .28), (.22, .2)], [HO2, HO, HOD], 9, (.75, 0, .65), cap=0x6a4a2c); hu(k, (.75, 0, 1.05), PI, FI2); fahne(k, (1.2, 0, .3), 1.4)
def fhome_39_2(k):                                                      # a: Stockwerkhalle mit Laube und Goldscheiben
    bod(k, 2.95, 2.95, GND); halle(k, (0, 0, -.5), 1.5, 1.4, 1.4, .95, 0, 0, (-.52, .52), 0, koepfe=.5, r=.17, seitf=1); [fenh(k, (x, .82, .22), 0, .17, .26) for x in (-.35, 0, .35)]; [fenh(k, (e * .77, .82, -.5), e * PI / 2) for e in (1, -1)]; [fenh(k, (x, .82, -1.22), PI) for x in (-.3, .3)]; bx(k, HO3, (0, .7, .36), (1.6, .05, .3), ohne=()); [pfosten(k, (e * .74, 0, .46), .7, .048) for e in (1, -1)]; tuch(k, (0, .72, .5), 1.5, .13, 0, T, CR, 9); pali(k, [(-1.3, .55), (-1.3, 1.2), (-.6, 1.25)], .4, .045); satz(k, (.85, 0, 1.0), -.4, .9); fahne(k, (1.25, 0, .55), 1.5)
def fhome_39_2_b(k):                                                    # b: Halle mit Filzkegel als Festraum
    bod(k, 2.95, 2.95, GND); halle(k, (.5, 0, -.5), 1.1, .95, 1.5, .85, 0, 0, (), koepfe=.46, r=.15, seitf=2); zelt(k, (-.68, 0, -.25), .62, 1.45, 0, 10, (FI, FI2), .5, 1, 'raute', 'schweif', tw=.28); hkessel(k, (-.55, 0, .95), .7); hu(k, (0, 0, 1.0), -1., FI2); topf(k, (1.15, 0, .55), 1.2, 0x8a5236); fahne(k, (1.25, 0, 1.0), 1.5)
def fhome_39_2_c(k):                                                    # c: Kaufmannshof: Querhalle, kleiner Turm, Beutewagen
    bod(k, 2.95, 2.95, GND); halle(k, (-.25, 0, -.65), 1.15, .95, 1.75, .85, PI / 2, None, (), koepfe=.46, seitf=0, hinten=False, r=.15); torh(k, (-.3, 0, -.05), .38, .6); [fenh(k, (x, .36, -.05)) for x in (-.85, .28)]; [fenh(k, (x, .36, -1.25), PI) for x in (-.7, 0, .3)]; wturm(k, (1.0, 0, -.55), .52, 1.35, 0, .7, False, leiter=False); wagen(k, (.35, 0, .75), .15, .85, False, 'beute'); hu(k, (-.75, 0, .7), .2); fahne(k, (-1.2, 0, .55), 1.5)
# ====================================================================== Volksbau: Großzelt des Khans
def uniq_39(k):                                                         # Großzelt des Khans: Bohlenboden auf Kufen, breiter Unterbau, hoher Oberkegel, Baldachin, Rossschweife, Thronplatz; nichts ist fest gegründet
    bod(k, 4.45, 4.45, GND, 22)
    with k.at((0, 0, -.45)):
        for x in (-1.3, -.45, .45, 1.3): k.rod(HO2, (x, .06, -1.55), (x, .06, 1.6), .055, 5)
        n = 14; ph = PI / n; lat(k, [(1.72, .08), (1.72, .17)], HO2, n, ph=ph, cap=HO3); q = math.cos(ph)
        for i in range(-7, 8): z = math.sqrt(max(.04, (1.68 * q) ** 2 - (i * .22) ** 2)); bx(k, tint(HO3, .82), (i * .22, .172, 0), (.02, .006, 2 * z))
        lat(k, [(1.5, .17), (1.42, .72)], FI3, n, ph=ph, cap=False)
        for i in range(n):                                                # Wandfelder: abwechselnd Widderhorn auf Spielerfarbe und Goldscheibe
            a = i / n * TAU
            if i == 0: continue
            with k.at((math.sin(a) * 1.46 * q, .44, math.cos(a) * 1.46 * q), a), k.at((0, 0, 0), 0, 1, -.14):
                if i % 2: k.add([(-.24, -.2, .012), (.24, -.2, .012), (.24, .2, .012), (-.24, .2, .012)], [(0, 1, 2, 3)], T, 't'); widder(k, (0, .04, .02), .24)
                else: k.add([(0, -.2, .012), (.2, 0, .012), (0, .2, .012), (-.2, 0, .012)], [(0, 1, 2, 3)], FI2); fibel(k, (0, 0, .012), .09)
        [lat(k, [(r_ + .012, y), (r_ + .009, y + .025)], CR, n, ph=ph, cap=False) for y, r_ in ((.18, 1.5), (.69, 1.425))]
        H = 1.0; R1, R2 = 1.62, .86; A = [(math.sin(ph + i / n * TAU), math.cos(ph + i / n * TAU)) for i in range(n)]     # unteres Dach
        for j in range(3):
            a, b = j / 3, (j + 1) / 3; f = lambda t: R2 + (R1 - R2) * (1 - t) ** 1.25; c = [None, T, None][j]
            for i in range(n): g = (i + 1) % n; cc = c or (FI, FI2)[i % 2]; k.add([(A[i][0] * f(a), .72 + H * a * .72, A[i][1] * f(a)), (A[g][0] * f(a), .72 + H * a * .72, A[g][1] * f(a)), (A[g][0] * f(b), .72 + H * b * .72, A[g][1] * f(b)), (A[i][0] * f(b), .72 + H * b * .72, A[i][1] * f(b))], [(0, 1, 2, 3)], cc, mt(cc), jit=.05)
            if j == 1:
                for i in range(n): m = i / n * TAU; rm = (f(a) + f(b)) / 2 * q + .01; ym = .72 + H * .5 * .72; widder(k, (math.sin(m) * rm, ym + .02, math.cos(m) * rm), .2, m, -math.atan2((f(a) - f(b)) * q, .24), CR, 6)
        for i in range(n): g = (i + 1) % n; m = i + .5; o = (A[i][0] + A[g][0], 0, A[i][1] + A[g][1]); M = (o[0] / 2, o[2] / 2); [fq(k, [(x[0] * (R1 + .03), .735, x[1] * (R1 + .03)), (y[0] * (R1 + .03), .735, y[1] * (R1 + .03)), ((x[0] + y[0]) / 2 * (R1 + .02), .735 - k.R(.1, .16), (x[1] + y[1]) / 2 * (R1 + .02))], o, k.pick((HA4, HA2)), jit=.08) for x, y in ((A[i], M), (M, A[g]))]; fq(k, [(A[i][0] * (R1 + .03), .735, A[i][1] * (R1 + .03)), (A[g][0] * (R1 + .03), .735, A[g][1] * (R1 + .03)), (A[g][0] * 1.52, .8, A[g][1] * 1.52), (A[i][0] * 1.52, .8, A[i][1] * 1.52)], (o[0], 2, o[2]), HA4, jit=.08)
        k.add([(x * R1, .72, z * R1) for x, z in A], [tuple(range(n))[::-1]], FID)
        lat(k, [(.86, 1.42), (.8, 1.86)], T, n, ph=ph, cap=False); [lat(k, [(.86 + d, y), (.86 + d, y + .025)], GO, n, ph=ph, cap=False) for y, d in ((1.44, .008), (1.8, -.04))]; [fibel(k, (math.sin(i / 7 * TAU) * .838 * q, 1.62, math.cos(i / 7 * TAU) * .838 * q), .1, i / 7 * TAU) for i in range(7)]
        kegel(k, (0, 1.86, 0), .9, 1.75, n, 4, (FI, FI2), 1, 'widder', 1.35, ph=ph, tip='schweif')
        for e in (1, -1):                                                 # Baldachin vorn
            pfosten(k, (e * .62, .17, 2.02), .95, .06); schlauch(k, HO2, [(e * .62, .16, 2.05), (e * .62, .1, 2.05)], [.09, .09], 6); k.rod(ROPE, (e * .62, 1.1, 2.02), (e * 1.2, .04, 2.35), .01, 3)
        bx(k, HO3, (0, .09, 1.85), (1.5, .08, .55)); k.add([(-.6, 1.08, 1.25), (.6, 1.08, 1.25), (.74, 1.12, 2.1), (-.74, 1.12, 2.1), (0, 1.32, 1.2), (0, 1.3, 2.1)], [(0, 4, 5, 3)[::-1], (4, 1, 2, 5)[::-1], (3, 5, 4, 0)[::-1], (5, 2, 1, 4)[::-1]], T, 't'); k.add([(-.74, 1.12, 2.1), (.74, 1.12, 2.1), (0, 1.3, 2.1)], [(0, 1, 2), (2, 1, 0)], FI); fibel(k, (0, 1.19, 2.11), .06, 0, 6, 3); [k.add([(-.74 + i * .148, 1.12, 2.105), (-.74 + (i + 1) * .148, 1.12, 2.105), (-.74 + (i + .5) * .148, .99, 2.105)], [(2, 1, 0), (0, 1, 2)], (CR, GR)[i % 2]) for i in range(10)]
        tuerz(k, 1.62, .5, .72, T, .17)
    [k.rod(ROPE, (math.sin(a) * 1.35, 1.0, -.45 + math.cos(a) * 1.35), (math.sin(a) * 2.02, .05, -.45 + math.cos(a) * (2.02 if math.cos(a) > 0 else 1.62)), .01, 3) for a in (PI * .32, PI * .5, PI * .68, PI * .86, -PI * .32, -PI * .5, -PI * .68, -PI * .86)]
    [rossstab(k, (e * x, 0, z), h, 1.15) for e in (1, -1) for x, z, h in ((1.15, 1.75, 2.3), (1.85, 1.45, 2.0))]; [pkopf(k, (e * .5, 0, 2.02), .62, 0 if e > 0 else PI, HO, .1) for e in (1, -1)]; [hu(k, (e * .85, 0, 1.95), 0) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
# ====================================================================== Bauten (3 × 3)
def puppe(k, p, ry=0):
    """Übungsfigur aus Strohbündeln mit Filzkappe"""
    with k.at(p, ry): k.rod(HO2, (0, 0, 0), (0, .62, 0), .035, 5); k.rod(HO2, (-.24, .48, 0), (.24, .48, 0), .028, 4); lat(k, [(.08, .22), (.13, .34), (.12, .5), (.05, .57)], [0xd2b067, T, 0xd2b067], 7); k.ball(0xd2b067, (0, .66, 0), .075, 0); lat(k, [(.085, .67), (.04, .78), (0, .82)], FI, 6, cap=False); schildr(k, (-.2, .42, .08), .11, 0)
def n39_barracks_0(k):                                                  # Kriegerlager: drei Zelte im Bogen, Übungsplatz, Schilde, Feldzeichen
    bod(k, 4.45, 4.45, GND); pfade(k, (0, 0, .65), 2.7, 1.9); zelt(k, (0, 0, -1.25), .92, 1.6, 0, 12, (FI, FI2), .45, 1, 'widder', tw=.38); zelt(k, (-1.5, 0, -.8), .56, 1.1, .5, 8, (FI3, FI2), .34, tw=.28); zelt(k, (1.5, 0, -.8), .56, 1.1, -.5, 8, (FI3, FI2), .34, tw=.28)
    [puppe(k, (x, 0, z), r) for x, z, r in ((-.75, .75, .5), (.75, .75, -.5))]; stand_(k, (-1.65, 0, .65), PI / 2 - .2, .8, 'spear', 5, HO2); stand_(k, (1.65, 0, .65), -PI / 2 + .2, .7, 'axe', 3, HO2); hkessel(k, (1.4, 0, 1.55), .7); [schildr(k, (x, .2, -.3), .16, 0, -.3) for x in (-.62, .62)]; hu(k, (-.35, 0, 1.0), .9); hu(k, (.4, 0, .2), 0, FI2); [rossstab(k, (e * 1.95, 0, 1.75), 1.6, .9) for e in (1, -1)]; k.mark('spots', (0, 0, 1.8), PI)
def n39_barracks_1(k):                                                  # Gefolgschaftshalle: lange Bohlenhalle, Holzturm, Übungshof hinter Palisaden
    bod(k, 4.45, 4.45, GND); pfade(k, (0, 0, .85), 2.9, 1.7); halle(k, (-.45, 0, -1.1), 1.45, 1.05, 2.9, 1.0, PI / 2, None, (), koepfe=.55, r=.17, seitf=0, hinten=False, band=lambda i, n: i % 3 == 1)
    with k.at((-.45, 0, -.36)): torh(k, (0, 0, .0), .48, .72); [fenh(k, (x, .34, 0)) for x in (-1.1, -.62, .62, 1.1)]; [schildr(k, (x, .66, .04), .1, 0, 0) for x in (-.86, .86)]
    [fenh(k, (x, .36, -1.845), PI) for x in (-1.4, -.45, .5)]; wturm(k, (1.6, 0, -1.2), .72, 1.7, 0, .9); pali(k, [(-2.0, -.1), (-2.0, 1.75), (-.8, 1.8)], .62); pali(k, [(2.0, .6), (2.0, 1.75), (.8, 1.8)], .62); [puppe(k, (x, 0, z), r) for x, z, r in ((-1.3, 1.05, .6), (1.3, 1.15, -.6), (-.55, 1.35, .2))]; stand_(k, (.9, 0, .15), 0, .8, 'spear', 5, HO2); hu(k, (.35, 0, .95), -.7); hu(k, (-.2, .0, .3), 0, FI2); [rossstab(k, (e * .72, 0, 1.95), 1.7, .95) for e in (1, -1)]; k.mark('spots', (0, 0, 1.9), PI)
def scheibe(k, p, ry=0, s=1.):
    """Ziel aus gespannter Haut mit Farbringen auf drei Stangen"""
    with k.at(p, ry, s): [k.beam(HO2, (e * .26, 0, .02), (e * .1, .82, -.05), .035, .035, 0) for e in (1, -1)]; k.beam(HO2, (0, 0, -.36), (0, .75, -.07), .035, .035, 0); k.cyl(HA3, (0, .44, 0), .29, .04, 10, 1, (PI / 2, 0, 0)); [disc(k, c, (0, .44, .046 + i * .006), r, 10) for i, (c, r) in enumerate(((T, .235), (CR, .15), (GR, .07)))]; [(k.rod(HO3, (x, y, .05), (x * 1.3, y + .05, .3), .009, 3), k.box(CR, (x * 1.28, y + .03, .27), (.045, .035, .045), b=0)) for x, y in ((.06, .48), (-.08, .38))]
def n39_range_0(k):                                                     # Bogenplatz der Reiter: Scheiben, Kürbis auf hoher Stange, Bogenbauzelt
    bod(k, 4.45, 4.45, GND); pfade(k, (.4, 0, .4), 2.9, 2.5); zelt(k, (-1.35, 0, -1.15), .72, 1.4, .4, 10, (FI2, FI3), .42, tw=.3); [scheibe(k, (x, 0, z), 0, s) for x, z, s in ((-.1, -1.55, 1.05), (.75, -1.65, 1.15), (1.6, -1.5, 1.05))]
    k.rod(HO2, (1.75, 0, .2), (1.75, 2.3, .2), .04, 5, .7); k.ball(GO, (1.75, 2.36, .2), .11, 1); schweif(k, (1.75, 2.24, .22), .4, T); bogenst(k, (-1.45, 0, .45), .6); ross(k, (.75, 0, .75), PI * .85, 0x6b4630, .95); 
    with k.at((.75, .32, .75), PI * .85): hu(k, (0, 0, 0), .4)
    [k.box(HOD, (.75 + dx, .3, .75), (.05, .22, .07), b=0) for dx in (.12, -.12)]; k.rod(T, (.8, .64, .7), (.93, .62, .52), .028, 4, m='t'); hbogen(k, (.94, .62, .5), .27, 2.2); hu(k, (-.6, 0, .9), 2.6, FI2); hbogen(k, (-.5, .28, .74), .26, 1.2); fahne(k, (-1.95, 0, 1.6), 1.5); rossstab(k, (1.95, 0, 1.75), 1.5, .85); k.mark('spots', (0, 0, 1.8), PI)
def n39_range_1(k):                                                     # Bogenhalle: Haus der Bogenbauer mit offener Laube, Scheiben vor der Palisade, Schießturm
    bod(k, 4.45, 4.45, GND); pfade(k, (.3, 0, .8), 2.9, 1.8); halle(k, (-1.1, 0, -.95), 1.4, .95, 1.5, .95, 0, 0, (-.48, .48), .5, koepfe=.5, r=.15); pali(k, [(-.2, -1.95), (2.0, -1.95), (2.0, -.4)], .95); [scheibe(k, (x, 0, -1.45), 0, 1.05) for x in (.15, .8, 1.45)]; wturm(k, (1.6, 0, .55), .62, 1.4, -.3, .75, leiter=False); bogenst(k, (-1.75, 0, .75), .5); bogenst(k, (-.35, 0, .25), -.3, .9); ross(k, (.35, 0, 1.15), 2.5, 0xd9cfc0, .92); hu(k, (-.75, 0, 1.0), 2.4); hbogen(k, (-.62, .28, .85), .26, 1.1); [rossstab(k, (x, 0, 1.85), 1.7, .95) for x in (-1.1, 1.1)]; k.mark('spots', (0, 0, 1.85), PI)
def n39_stable_0(k):                                                    # Pferdekoppel: Ring aus Stangen, Sattelzelt, zottige Pferde
    bod(k, 4.45, 4.45, GND); P = bogen_(1.45, PI * .12, PI * 1.88, 10, (.4, -.25)); pferch(k, P, .46); pfade(k, (.4, 0, -.25), 2.6, 2.6, 0xc2ad70); [ross(k, (x, 0, z), r, c, s, d, m) for x, z, r, c, s, d, m in ((.1, -.8, .6, 0x8a5a34, 1.05, True, ROSS), (.95, -.45, -1.0, 0xd9cfc0, 1.05, True, 0x6a5a4c), (.2, .25, 1.9, 0x5a3a2a, 1.0, False, ROSS), (1.05, .4, 2.7, 0xb98a5a, .8, False, 0xe8d8b8))]
    zelt(k, (-1.5, 0, -1.2), .6, 1.2, .5, 9, (FI, FI2), .36, tw=.28); satz(k, (-1.65, 0, .2), .9); satz(k, (-1.5, 0, .85), 1.1); hayb(k, (-.95, 0, 1.45), .4); hayb(k, (-.75, .0, 1.7), 1.2); trough(k, (.4, 0, -1.25), 0, .8, HO2); hu(k, (-.75, 0, .95), .7); rossstab(k, (-1.95, 0, 1.75), 1.6); fahne(k, (1.95, 0, 1.7), 1.4); k.mark('spots', (.2, 0, 1.75), PI)
def n39_stable_1(k):                                                    # Marstall: Winkel aus zwei Bohlenställen mit Boxen, geschnitzte Pferdepfosten, Koppel
    bod(k, 4.45, 4.45, GND); halle(k, (.15, 0, -1.45), 1.1, .95, 3.3, .85, PI / 2, None, (), koepfe=.55, seitf=0, hinten=False, r=.14, band=lambda i, n: i % 3 == 1)
    with k.at((.15, 0, -.88)): boxen(k, (-.78, .0, 0), 3, 1.65, .66, (0x8a5a34, 0xd9cfc0, 0x4a3226), HO, HO2); boxen(k, (.88, 0, 0), 2, 1.15, .66, (0xb98a5a, 0x5a3a2a), HO, HO2)
    [fenh(k, (x, .36, -2.025), PI) for x in (-1.1, -.3, .5, 1.3)]; halle(k, (-1.55, 0, .35), .95, .8, 1.35, .7, 0, 0, (), koepfe=.42, r=.11, tw=.34, seitf=1); pferch(k, [(1.95, -.7), (1.95, 1.35), (.35, 1.35), (.35, .3)], .44); pfade(k, (1.15, 0, .45), 1.4, 1.5, 0xc2ad70); ross(k, (1.0, 0, .35), .8, 0x6b4630, 1.05); ross(k, (1.5, 0, .85), 2.4, 0xd9cfc0, 1., False, 0x6a5a4c)
    [pkopf(k, (x, 0, 1.6), .85, 0 if x > -.5 else PI, HO, .1) for x in (.05, -.95)]; trough(k, (1.15, 0, 1.1), 0, .7, HO2); satz(k, (-.55, 0, .35), .3); hayb(k, (-.2, 0, -.1), .2); hu(k, (-.45, 0, 1.0), .5); rossstab(k, (-1.95, 0, 1.7), 1.7); fahne(k, (1.95, 0, 1.75), 1.5); k.mark('spots', (-.2, 0, 1.8), PI)
def stand39(k, p, art=0, ry=0):
    """Marktstand unter schräger Filzbahn: Felle, Gold, Waffen, Vorräte"""
    with k.at(p, ry):
        [k.rod(HO2, (x, 0, z), (x, h, z), .026, 4) for x in (-.48, .48) for z, h in ((-.3, 1.0), (.34, .78))]; V = [(-.55, 1.02, -.38), (.55, 1.02, -.38), (.55, .8, .44), (-.55, .8, .44)]; n = 4
        for i in range(n): f = lambda u, v: tuple(V[0][q] * (1 - u) * (1 - v) + V[1][q] * u * (1 - v) + V[2][q] * u * v + V[3][q] * (1 - u) * v for q in range(3)); a, b = i / n, (i + 1) / n; c = T if i % 2 == 0 else FI; k.add([f(a, 0), f(b, 0), f(b, 1), f(a, 1)], [(3, 2, 1, 0), (0, 1, 2, 3)], c, mt(c)); u, w_ = f(a, 1), f(b, 1); k.add([u, w_, ((u[0] + w_[0]) / 2, u[1] - .12, u[2])], [(2, 1, 0), (0, 1, 2)], CR)
        bx(k, HO, (0, .26, .08), (.92, .05, .42)); [bx(k, HO2, (x, 0, .08), (.05, .26, .36)) for x in (-.4, .4)]
        if art == 0: [k.blob(k.pick(FELLE), (-.28 + i * .19, .35 + (i % 2) * .02, .08), (.1, .06, .17), 0, .1) for i in range(4)]; haut_(k, (-.22, .62, -.3), .32, .4, 0, HA3); haut_(k, (.22, .62, -.3), .32, .4, 0, HA2)
        elif art == 1: bx(k, GR, (0, .31, .08), (.8, .012, .34)); [fibel(k, (-.26 + i * .26, .4, .1), .075) for i in range(3)]; [lat(k, [(.03, 0), (.055, .05), (.03, .1), (.045, .13)], GO, 6, (-.13 + i * .26, .32, .02)) for i in range(2)]; k.tube(GO, [(.3 + math.cos(a) * .06, .33, .2 + math.sin(a) * .06) for a in [i / 6 * 5.4 for i in range(7)]], .012, 4)
        elif art == 2: [k.beam(0xc8d0d6, (-.34 + i * .16, .33, .24), (-.32 + i * .16, .33, -.06), .035, .015, 0) for i in range(3)]; [bx(k, GO, (-.34 + i * .16, .32, .26), (.09, .03, .02)) for i in range(3)]; schildr(k, (.26, .42, .06), .13, -.2, -.4)
        else: [sck(k, (x, .31, .08), .75, c) for x, c in ((-.3, CR2), (-.08, FI2))]; topf(k, (.14, .31, .1), .8, 0x8a5236); topf(k, (.34, .31, .06), .9, 0xb06a40)
        hu(k, (0, 0, -.14), 0, (FI2, T, FI3, FI)[art], s=.98)
def n39_market_0(k):                                                    # Beutemarkt am Wagen: Felle, Gold, Rinder
    bod(k, 4.45, 4.45, GND); pfade(k, (0, 0, .3), 2.7, 2.4); wagen(k, (-1.1, 0, -1.45), 0, 1.05); wagen(k, (1.15, 0, -1.45), PI - .15, .95, False, 'beute'); stand39(k, (-1.45, 0, .25), 0, .5); stand39(k, (0, 0, -.5), 1); stand39(k, (1.45, 0, .25), 3, -.5); rind(k, (1.45, 0, 1.35), -2.2, s=.9); ballen(k, (-1.3, 0, 1.35), 1., FI2); ballen(k, (-1.05, 0, 1.55), .9, CR2); hu(k, (.25, 0, .55), 3.0); hu(k, (-.5, 0, .7), 2.4, FI2); [rossstab(k, (e * 1.95, 0, 1.8), 1.6, .9) for e in (1, -1)]; k.mark('spots', (0, 0, 1.8), PI)
def n39_market_1(k):                                                    # Tauschhalle: offene Pfostenhalle mit Fellen, zwei Stände, Goldwaage
    bod(k, 4.45, 4.45, GND); pfade(k, (0, 0, .7), 3.0, 1.9); w, L, h = 1.35, 3.1, 1.05
    with k.at((0, 0, -1.2), PI / 2):
        bx(k, HO3, (0, 0, 0), (w + .1, .08, L + .1)); [pfosten(k, (x * w / 2, .08, -L / 2 + L * i / 4), h - .24, .06) for x in (1, -1) for i in range(5)]; [bx(k, HO2, (e * w / 2, h - .18, 0), (.1, .1, L + .1), ohne=()) for e in (1, -1)]; [bx(k, HO2, (0, h - .17, -L / 2 + L * i / 4), (w, .09, .08), ohne=()) for i in range(5)]
        with k.at((0, h + .06, 0)): giebel(k, w, .9, L / 2 + .02, HO, .15); giebel(k, w, .9, L / 2 + .02, HO, .15, -1)
        felldach(k, (0, h + .06, 0), w, L, .95, .24, .24, band=lambda i, n: i % 3 == 1, koepfe=.55)
        with k.at((-w / 2, 0, 0), -PI / 2): [filzbild(k, (-1.16 + i * .775, h - .2, -.02), .58, .62, PI, c) for i, c in enumerate((T, FI2, T, FI))]
    [bx(k, HO, (x, .34, -.95), (.6, .05, .36)) for x in (-1.15, 0, 1.15)]; [bx(k, HO2, (x + e * .25, .08, -.95), (.05, .27, .3)) for x in (-1.15, 0, 1.15) for e in (1, -1)]; [k.blob(k.pick(FELLE), (-1.3 + i * .15, .43, -.95), (.08, .05, .15), 0, .1) for i in range(3)]; [fibel(k, (-.14 + i * .14, .45, -.9), .055) for i in range(3)]; [topf(k, (1.0 + i * .15, .39, -.95), .7, 0x8a5236) for i in range(3)]; [hu(k, (x, .08, -1.35), 0, c) for x, c in ((-1.1, FI2), (.05, T), (1.15, FI))]
    stand39(k, (-1.5, 0, .75), 2, .45); stand39(k, (1.5, 0, .75), 3, -.45); hkessel(k, (0, 0, .45), .8); ballen(k, (-.75, 0, 1.6), .9, FI2); ballen(k, (.8, 0, 1.55), 1., CR2); hu(k, (.55, 0, .95), 2.6); [rossstab(k, (e * 2.0, 0, 1.75), 1.7, .95) for e in (1, -1)]; k.mark('spots', (0, 0, 1.85), PI)
def kraut(k, p, ry=0, w=.8):
    """Trockengestell mit Kräuterbündeln"""
    with k.at(p, ry): [k.rod(HO2, (e * w / 2, 0, 0), (e * w / 2, .66, 0), .026, 4) for e in (1, -1)]; k.rod(HO2, (-w / 2 - .06, .64, 0), (w / 2 + .06, .64, 0), .02, 4); [k.cone(c, (-w / 2 + w * (i + .5) / 5, .62, 0), .05, -.24, 5) for i, c in enumerate((0x7f9a4a, 0x9a78b8, 0x6d8a3e, 0xd9b04a, 0x7f9a4a))]
def n39_temple_0(k):                                                    # Heilerzelt: Schwitzzelt, Kräuter, Kessel mit Sud
    bod(k, 4.45, 4.45, GND); pfade(k, (0, 0, .7), 2.6, 1.7); zelt(k, (.35, 0, -1.0), 1.05, 1.8, 0, 12, (CR2, FI2), .5, 1, 'widder', 'schweif', tw=.4); heil(k, (.35, 1.02, .16), .1)
    with k.at((-1.4, 0, -.95), .5): kegel(k, (0, .04, 0), .62, .62, 10, 3, (HA3, HA2), 1, 'raute', .8, tip=None, ph=PI / 10, boden=False, rt=.12); bild_(k, DUNK, [(-.15, 0), (.15, 0), (.1, .3), (-.1, .3)], .615); [k.rock(STONE2, (x, 0, .75), .07, 6) for x in (-.22, .22)]; k.mark('smoke', (0, .7, 0))
    kessel(k, (-.55, 0, .55), 1.3, BR, 0x7fc48a); kraut(k, (-1.6, 0, .55), .5); kraut(k, (1.65, 0, .3), -.6); [beet(k, (e * 1.35, 0, 1.45), .9, .42, 4, 0, edge=HO2) for e in (1, -1)]; hu(k, (-.2, 0, .85), -1.1, 0xf2ead6); [topf(k, (x, 0, z), .9, 0x8a5236) for x, z in ((.75, .5), (.92, .62))]; [fahne(k, (e * 1.95, 0, .9), 1.4) for e in (1, -1)]; k.mark('spots', (0, 0, 1.8), PI)
def n39_temple_1(k):                                                    # Halle der Heiler: Kegelzelt zwischen zwei Bohlenflügeln, Badestein, Kräuterhof
    bod(k, 4.45, 4.45, GND); pfade(k, (0, 0, .8), 2.6, 1.8); zelt(k, (0, 0, -1.05), 1.0, 1.95, 0, 12, (CR2, FI2), .75, 1, 'widder', 'schweif', tw=.44); heil(k, (0, 1.28, .1), .12); [halle(k, (e * 1.5, 0, -.9), .95, .85, 1.7, .72, 0, 0, (), koepfe=.42, r=.11, tw=.34, over=.18, seitf=2) for e in (1, -1)]
    with k.at((0, 0, .85)): lat(k, [(.44, 0), (.42, .2), (.34, .2), (.34, .12)], [0xb9b0a0, 0xd0c8b8, 0x938a7b], 10, cap=0x63b8b4)
    [beet(k, (e * 1.3, 0, 1.0), .95, .45, 4, 0, edge=HO2) for e in (1, -1)]; kraut(k, (-1.35, 0, 1.65), 0, .9); kraut(k, (1.35, 0, 1.65), 0, .9); kessel(k, (.75, 0, .35), 1.1, BR, 0x7fc48a); hu(k, (-.6, 0, .55), .8, 0xf2ead6); [fahne(k, (e * 2.02, 0, 1.45), 1.5) for e in (1, -1)]; k.mark('spots', (0, 0, 1.85), PI)
def n39_siege_0(k):                                                     # Belagerungsplatz: Rammbock unter Häuten, Sturmturmgerüst, Werkdach
    bod(k, 4.45, 4.45, GND); pfade(k, (0, 0, .5), 3.0, 2.0)
    with k.at((-.95, 0, .35), .25):                                     # Widder auf vier Rädern mit Pferdekopf aus Bronze
        [bx(k, HO, (e * .34, .22, 0), (.1, .1, 1.6)) for e in (1, -1)]; [bx(k, HO2, (0, .22, z), (.78, .08, .1)) for z in (-.65, 0, .65)]; [rad_(k, (e * .46, .2, z), .2, PI / 2 if e > 0 else -PI / 2) for e in (1, -1) for z in (-.5, .5)]; [k.beam(HO2, (e * .34, .3, z), (e * .04, 1.12, z), .07, .07, 0) for e in (1, -1) for z in (-.6, .6)]; k.rod(HOD, (0, 1.12, -.75), (0, 1.12, .75), .04, 5)
        k.rod(HO, (0, .55, -.8), (0, .55, .92), .1, 7); pkopf(k, (0, .2, 1.0), .72, -PI / 2, BR2, .17, mane=GR); [k.rod(ROPE, (0, 1.1, z), (0, .62, z), .012, 3) for z in (-.45, .45)]
        for e in (1, -1):
            for i in range(3): z0, z1 = -.72 + i * .48, -.72 + (i + 1) * .48; c = T if i == 1 else k.pick(FELLE); P = [(e * .46, .46, z0), (e * .47, .4, (z0 + z1) / 2), (e * .46, .46, z1), (e * .03, 1.18, z1), (e * .03, 1.18, z0)]; two_(k, P, c)
    with k.at((1.05, 0, -.95)):                                         # halbfertiger Sturmturm
        [k.rod(HO, (x * .5, 0, z * .5), (x * .36, 2.0, z * .36), .055, 5, .8) for x in (1, -1) for z in (1, -1)]
        for y in (.08, .8, 1.5): q = .5 - .07 * y; [k.beam(HO2, (-q, y, e * q), (q, y, e * q), .06, .06, 0) for e in (1, -1)]; [k.beam(HO2, (e * q, y, -q), (e * q, y, q), .06, .06, 0) for e in (1, -1)]
        bx(k, HO3, (0, .84, 0), (.92, .05, .92), ohne=()); bx(k, HO3, (0, 1.54, 0), (.8, .05, .8), ohne=()); [k.beam(HO2, (-.44, .1, z), (.4, .8, z), .045, .045, 0) for z in (.51, -.51)]; k.add([(-.43, .82, .5), (.43, .82, .5), (.4, 1.5, .44), (-.4, 1.5, .44)], [(0, 1, 2, 3), (3, 2, 1, 0)], T, 't'); widder(k, (0, 1.22, .49), .34, 0, -.09); ladder(k, (.75, 0, .75), (.3, 1.55, .42)); k.add([(.5, .2, -.45), (.5, .2, .45)] + [(.42, 1.45, .4), (.42, 1.45, -.4)], [(0, 3, 2, 1), (0, 1, 2, 3)], HA2); hu(k, (0, 1.59, 0), .3)
    with k.at((-1.05, 0, -1.4)): [pfosten(k, (x, 0, z), .82, .05) for x in (-.72, .72) for z in (-.42, .42)]; felldach(k, (0, .82, 0), .9, 1.5, .5, .14, .12, PI / 2, 2, band=lambda i, n: i == 1, koepfe=.36); brt(k, (-.2, 0, 0), 4, .5, 1.0, 0, HO3, HO2)
    stp(k, (1.35, 0, .65), 2, 4, 1.0, .08, .2, BARK, HO3); hu(k, (.15, 0, .9), -.9); hu(k, (.35, 0, -.1), .7, FI2); [rossstab(k, (e * 1.95, 0, 1.75), 1.6, .9) for e in (1, -1)]; k.mark('spots', (.3, 0, 1.7), PI)
def two_(k, V, c): i = tuple(range(len(V))); k.add(V, [i, i[::-1]], c, mt(c), jit=.05)
# ====================================================================== kleine Bauten
def n39_tower_0(k):                                                     # Ausguck: Holzgerüst mit spitzem Filzdach, Rossschweif, Feuer
    bod(k, 2.85, 2.85, GND); wturm(k, (0, 0, -.15), .95, 1.75, 0, 1.0); feuer(k, (-.85, 0, .75)); [schildr(k, (e * .3, .28, .46), .15, 0, -.25) for e in (-1,)]; ballen(k, (.95, 0, -.75), .9, FI2); rossstab(k, (-1.05, 0, -.85), 1.7, .9); schaedel(k, (1.05, 0, 1.0), .7); k.mark('spots', (0, 0, 1.15), PI)
def n39_tower_1(k):                                                     # Bohlenturm: verbohlter Schaft in zwei Absätzen, Wehrgang mit Schilden, hoher Filzkegel
    bod(k, 2.85, 2.85, GND); bx(k, 0xa39a88, (0, 0, -.1), (1.75, .16, 1.75))
    with k.at((0, .1, -.1)):
        bohlen(k, 1.4, 1.15, 1.4, HO); [pfosten(k, (x * .71, 0, z * .71), 1.17, .065) for x in (1, -1) for z in (1, -1)]; torh(k, (0, 0, .72), .42, .66); [fenh(k, (e * .72, .4, 0), e * PI / 2) for e in (1, -1)]; fenh(k, (0, .4, -.72), PI); bx(k, HO3, (0, 1.15, 0), (1.62, .07, 1.62), ohne=())
        with k.at((0, 1.22, 0)): bohlen(k, 1.1, .85, 1.1, HO2, False); [[fenh(k, (math.sin(a) * .57, .3, math.cos(a) * .57), a) for _ in (0,)] for a in (0, PI / 2, PI, -PI / 2)]
        W = 1.62; bx(k, HO3, (0, 2.07, 0), (W, .07, W), ohne=()); [k.beam(HO2, (sx * .5, 1.75, sz * .5), (sx * .76, 2.07, sz * .76), .06, .06, 0) for sx in (1, -1) for sz in (1, -1)]
        for a in range(4):
            with k.at((0, 2.14, 0), a * PI / 2): [pl(k, mix(HO, HO2, k.R()), (-W / 2 + W * (i + .5) / 8, 0, W / 2 - .04), (W / 8 * .92, .34 + .06 * (i % 2), .04)) for i in range(8)]; k.add([(-W / 2, 0, W / 2 - .042), (W / 2, 0, W / 2 - .042), (W / 2, .33, W / 2 - .042), (-W / 2, .33, W / 2 - .042)], [(3, 2, 1, 0)], HO2); [schildr(k, (x, .2, W / 2 + .005), .14, 0, 0, c) for x, c in ((-.5, T), (0, GR), (.5, T))]
        [k.rod(HO2, (x * .58, 2.1, z * .58), (x * .58, 2.95, z * .58), .04, 5) for x in (1, -1) for z in (1, -1)]; hu(k, (.1, 2.14, .2), .2); kegel(k, (0, 2.9, 0), .98, 1.15, 12, 4, (FI, FI2), 1, 'widder', 1.3, ph=PI / 12, tip='schweif')
    [rossstab(k, (e * 1.05, 0, 1.0), 1.5, .85) for e in (1, -1)]; k.mark('spots', (0, 0, 1.2), PI)
def n39_arms_0(k):                                                      # Schmiede: offenes Dach auf gedrechselten Pfosten, Esse mit Blasebalg, Goldschmied
    bod(k, 2.85, 2.85, GND); [pfosten(k, (x, 0, z), .95, .055) for x in (-.95, .55) for z in (-1.1, -.05)]; felldach(k, (-.2, .95, -.57), 1.1, 1.6, .72, .2, .16, PI / 2, 3, band=lambda i, n: i in (1, 3), koepfe=.42); bx(k, HO2, (-.2, 0, -1.14), (1.6, .8, .06), ohne=()); [pl(k, mix(HO, HO3, k.R()), (-.93 + i * .183, .04, -1.17), (.165, .74, .02), PI) for i in range(9)]; fenh(k, (-.2, .3, -1.195), PI)
    with k.at((-.55, 0, -.6)): lat(k, [(.32, 0), (.3, .34), (.22, .34), (.2, .28)], [0x938a7b, 0xb9b0a0, 0x6d665a], 9, cap=EMBER); [k.ball(EMBER, (x, .32, z), .06, 0, .2, m='g') for x, z in ((0, 0), (.09, .06), (-.08, .05))]; k.mark('fire', (0, .38, 0)); k.mark('smoke', (0, 1.6, 0)); k.blob(HA2, (.5, .2, 0), (.14, .1, .1), 0); k.rod(HOD, (.4, .2, 0), (.28, .24, 0), .025, 4); k.beam(HO2, (.44, .3, 0), (.78, .42, 0), .04, .03, 0)
    bx(k, BARK, (.1, 0, .3), (.24, .24, .24)); bx(k, IRON, (.1, .24, .3), (.34, .08, .14)); k.cone(IRON, (.27, .28, .3), .045, .13, 5, (0, 0, -PI / 2)); bx(k, EMBER, (.06, .325, .3), (.26, .015, .04), m='g'); hu(k, (.1, 0, -.02), 0, HA2)
    stand_(k, (1.05, 0, -.45), -PI / 2, .8, 'sword', 4, HO2); bx(k, HO, (-.8, .28, .72), (.72, .05, .34)); [bx(k, HO2, (-.8 + x, 0, .72), (.05, .28, .3)) for x in (-.3, .3)]; bx(k, GR, (-.8, .33, .72), (.6, .012, .28)); [fibel(k, (-1.0 + i * .2, .41, .74), .065) for i in range(3)]; schildr(k, (.72, .2, .55), .16, -.3, -.3); fahne(k, (1.2, 0, .85), 1.4); k.mark('spots', (.1, 0, 1.15), PI)
def n39_know_0(k):                                                      # Zelt der Schulterblattdeuter: Orakelknochen, Trommel, Gesandtentisch mit Schriftrollen
    bod(k, 2.85, 2.85, GND); zelt(k, (-.2, 0, -.5), .85, 1.65, 0, 11, (FI3, FI), .46, 1, 'widder', 'schweif', tw=.36)
    for x, z in ((.62, .75), (.98, .55)): k.rod(HO2, (x, 0, z), (x, .5, z), .025, 4); k.add([(x - .05, .48, z + .03), (x + .05, .48, z + .03), (x + .15, .8, z + .02), (x - .13, .84, z + .02)], [(0, 1, 2, 3), (3, 2, 1, 0)], CR); [k.beam(DUNK, (x + a, .56, z + .036), (x + b, .78, z + .032), .01, .008, 0) for a, b in ((0, .06), (.01, -.06))]
    with k.at((-1.0, 0, .55), .6): [k.beam(HO2, (e * .2, 0, 0), (e * .2, .62, 0), .04, .04, 0) for e in (1, -1)]; bx(k, HO2, (0, .6, 0), (.5, .05, .05)); k.cyl(CR, (0, .34, -.03), .17, .06, 10, 1, (PI / 2, 0, 0)); disc(k, T, (0, .34, .034), .08, 4)
    bx(k, HO, (.1, .2, .85), (.6, .05, .34)); [bx(k, HO2, (.1 + x, 0, .85), (.05, .2, .3)) for x in (-.24, .24)]; [k.rod(CR, (-.05 + i * .13, .28, .74), (-.05 + i * .13, .28, .96), .03, 5) for i in range(3)]; [k.rod(GR, (-.05 + i * .13, .28, .83), (-.05 + i * .13, .28, .87), .034, 5) for i in range(3)]; hu(k, (.1, 0, .5), 0); feuer(k, (-.5, 0, 1.0), .8); fahne(k, (1.2, 0, -.5), 1.4); k.mark('spots', (0, 0, 1.2), PI)
def n39_castle_0(k):                                                    # Holzburg der Hunnen: doppelter Palisadenring, vier Türme, Wagenburg, Königshalle auf dem Hügel
    bod(k, 6.0, 6.0, GND, 24); W = 2.5; lat(k, [(1.75, .0), (1.5, .26), (1.46, .3)], [0x9c8f50, 0xb3a45e], 14, (0, 0, -.5), cap=0xc2ad70)
    pali(k, [(-W, -W), (W, -W)], 1.05, .07); pali(k, [(-W, -W), (-W, W)], 1.05, .07); pali(k, [(W, -W), (W, W)], 1.05, .07); pali(k, [(-W, W), (-.85, W)], 1.05, .07); pali(k, [(.85, W), (W, W)], 1.05, .07)
    for a, b in (((-W + .3, -W + .24), (W - .3, -W + .24)), ((-W + .24, -W + .3), (-W + .24, W - .3)), ((W - .24, -W + .3), (W - .24, W - .3))): k.beam(HO3, (a[0], .6, a[1]), (b[0], .6, b[1]), .3 if a[0] == b[0] else .3, .05, 0); [k.rod(HO2, (a[0] + (b[0] - a[0]) * i / 4, 0, a[1] + (b[1] - a[1]) * i / 4), (a[0] + (b[0] - a[0]) * i / 4, .6, a[1] + (b[1] - a[1]) * i / 4), .04, 4) for i in range(5)]
    [wturm(k, (x * (W - .02), 0, z * (W - .02)), .78, 1.6, 0, .95, leiter=False, wache=(x + z) != 0) for x in (1, -1) for z in (1, -1)]
    [haut_(k, (x, .55, W + .1), .5, .7, 0) for x in (-1.45, 1.45)]; [schildr(k, (x, .62, W + .12), .17, 0, 0) for x in (-1.9, -1.1, 1.1, 1.9)]
    with k.at((0, .3, -.55)): halle(k, (0, 0, 0), 1.75, 1.35, 1.75, 1.2, 0, 0, (-.6, .6), .4, koepfe=.7, r=.22, tw=.5, th=.8, rows=4, band=lambda i, n: i % 3 == 1); [fenh(k, (x, .82, -.895), PI) for x in (0,)]
    [bx(k, HO3, (0, .0, 1.08 + i * .13), (.9, .27 - i * .08, .14)) for i in range(3)]; zelt(k, (-1.65, 0, .95), .55, 1.1, .6, 9, (FI, FI2), .36, tw=.28); wagen(k, (1.65, 0, .85), PI / 2 + .3, .75); hkessel(k, (.85, 0, 1.55), .85); ross(k, (-1.05, 0, 1.75), .9, 0xd9cfc0, .9); hu(k, (.35, 0, 1.65), .4, FI2)
    [pkopf(k, (e * .72, 0, W), 1.6, 0 if e > 0 else PI, HO, .16) for e in (1, -1)]; [hu(k, (e * .5, 0, 2.0), 0) for e in (1, -1)]; [rossstab(k, (e * .62, 0, 2.75), 2.0) for e in (1, -1)]; k.mark('spots', (0, 0, 2.75), PI)
def n39_store_0(k):                                                     # Vorrat: Pfostenspeicher mit Leiter, Wagen mit Säcken, Trockenfleisch, Rind
    bod(k, 4.4, 2.9, GND); [k.rod(HO2, (-1.2 + x * .55, 0, -.6 + z * .42), (-1.2 + x * .55, .5, -.6 + z * .42), .065, 6) for x in (1, 0, -1) for z in (1, -1)]; [lat(k, [(.12, .42), (.12, .46)], 0xa39a88, 7, (-1.2 + x * .55, 0, -.6 + z * .42)) for x in (1, 0, -1) for z in (1, -1)]
    with k.at((-1.2, .48, -.6)): bx(k, HO3, (0, 0, 0), (1.5, .06, 1.25), ohne=()); halle(k, (0, .06, 0), .98, .62, 1.3, .68, PI / 2, None, (), koepfe=.42, seitf=0, hinten=False, r=.1); torh(k, (0, .06, .51), .32, .4)
    ladder(k, (-1.2, 0, .55), (-1.2, .54, .02), .22); spitzzelt(k, (.35, 0, -.75), .6, 1.25, 0, C=(HA2, HA3)); wagen(k, (1.45, 0, -.55), .1, .9, False, 'beute'); [k.rod(HO2, (x, 0, .7), (x, .62, .7), .026, 4) for x in (.35, 1.25)]; k.rod(HO2, (.28, .6, .7), (1.32, .6, .7), .02, 4); [k.box(c, (.45 + i * .14, .36, .7), (.055, .23, .03), b=0) for i, c in enumerate((0x9c3a2a, 0x8a3024, 0x9c3a2a, 0x7c2a20, 0x9c3a2a, 0x8a3024))]
    [sck(k, (x, 0, z), 1.05, CR2) for x, z in ((-.35, .35), (-.15, .5), (-.4, .6))]; [bar(k, (x, 0, z), 1., HO2) for x, z in ((-1.85, .5), (-1.6, .7))]; hu(k, (-.75, 0, .8), .3); rind(k, (1.75, 0, .75), -.5, s=.72); fahne(k, (-2.0, 0, 1.0), 1.5); k.mark('spots', (0, 0, 1.15), PI)
def n39_wood_0(k):                                                      # Holzplatz: Stämme am Dreibein, Spaltklotz, Bohlen, Wagen
    bod(k, 4.4, 2.9, GND); [pfosten(k, (-1.25 + x * .72, 0, -.75 + z * .42), .85, .05) for x in (1, -1) for z in (1, -1)]; felldach(k, (-1.25, .85, -.75), .9, 1.5, .55, .16, .14, PI / 2, 2, band=lambda i, n: i in (1, 3), koepfe=.4); brt(k, (-1.25, 0, -.75), 5, .55, 1.15, 0, HO3, HO2); stp(k, (.55, 0, -.85), 3, 4, 1.3, .11, 0, BARK, HO3); wagen(k, (1.6, 0, -.35), PI / 2 + .1, .85, False, 'holz')
    with k.at((-.15, 0, .5)): [k.beam(HO2, (x + s * .15, 0, 0), (x - s * .12, .48, 0), .05, .05, 0) for x in (-.32, .32) for s in (1, -1)]; lg(k, (0, .32, 0), 1.05, .09, 0, BARK)
    lat(k, [(.17, 0), (.15, .24)], BARK, 8, (-1.35, 0, .65), cap=HO3); axe(k, (-1.35, .2, .65), .4, .35, .5); [k.rod(HO3, (-1.75 + i * .1, .04, .95), (-1.6 + i * .1, .05, 1.15), .035, 4) for i in range(4)]; hu(k, (-1.0, 0, .5), -1.); hu(k, (.65, 0, .55), -.8, FI2); [pkopf(k, (.95, 0, .85), .7, .4, HO3, .09, mane=HO2)]; fahne(k, (2.0, 0, 1.0), 1.5); k.mark('spots', (0, 0, 1.15), PI)
def n39_stone_0(k):                                                     # Steinbruch und Goldwäsche: Felswand, Dreibein mit Seil, Waschrinne, Erzwagen
    bod(k, 4.4, 2.9, GND); [k.rock(mix(0x9a9184, 0xb8a98c, k.R()), (x, 0, z), (w, h, d), 13) for x, z, w, h, d in ((-1.75, -.95, .5, .95, .42), (-1.05, -.98, .7, 1.4, .42), (-.3, -1.05, .5, .85, .4), (-1.45, -.35, .3, .4, .3))]; [k.ball(GO, (x, y, z), .045, 0) for x, y, z in ((-1.1, .75, -.68), (-.9, .5, -.7), (-1.65, .55, -.6), (-.3, .5, -.72))]
    [k.rod(HO2, (.15 + math.sin(a) * .5, 0, -.35 + math.cos(a) * .5), (.15, 1.35, -.35), .04, 5) for a in (.5, 2.6, 4.7)]; k.rod(ROPE, (.15, 1.3, -.35), (.15, .5, -.35), .012, 3); bx(k, 0xb8a98c, (.15, .2, -.35), (.32, .3, .26), ohne=()); bx(k, ROPE, (.15, .195, -.35), (.33, .31, .05), ohne=())
    with k.at((.95, 0, .6), -.12): k.beam(HO, (-.7, .42, 0), (.6, .2, 0), .34, .04, 0); [k.beam(HO3, (-.7, .5, e * .17), (.6, .28, e * .17), .035, .12, 0) for e in (1, -1)]; k.beam(0x63b8c4, (-.68, .455, 0), (.6, .238, 0), .29, .015, 0); [bx(k, HO2, (x, 0, 0), (.06, h, .32)) for x, h in ((-.6, .4), (.45, .22))]; [k.ball(GO, (x, .455 - (x + .68) * .17, z), .025, 0) for x, z in ((-.3, .06), (0, -.05), (.3, .04))]; wasser(k, (.85, 0, 0), .4, .45, 0x4f9fb4, 0x9fd4dc, .05, HO2)
    wagen(k, (1.35, 0, -.6), .05, .85, False, 0xa39a88); [k.rock(0xa39a88, (x, 0, z), .12, 8) for x, z in ((-.7, .2), (-.45, .4), (-.75, .5))]; hu(k, (.45, 0, 1.0), .0, FI2); hu(k, (-.35, 0, -.0), PI); fahne(k, (-2.0, 0, 1.0), 1.5); k.mark('spots', (0, 0, 1.15), PI)
def boot(k, p, ry=0, s=1.):
    """Flacher Nachen am Steg"""
    with k.at(p, ry, s):
        U_ = [(-.5, .7, .16), (-.3, 1., .08), (0, 1.1, .06), (.3, 1., .08), (.5, .6, .18)]; w = .22; V = []
        for z, b, y in U_: V += [(-w * b, y + .06, z * 1.5), (w * b, y + .06, z * 1.5), (-w * b * .75, -.04, z * 1.4), (w * b * .75, -.04, z * 1.4)]
        k.add(V, [f for i in range(4) for a in (i * 4,) for f in ((a, a + 2, a + 6, a + 4), (a + 1, a + 5, a + 7, a + 3), (a + 2, a + 3, a + 7, a + 6))] + [(0, 1, 3, 2), (16, 18, 19, 17)], HO2, jit=.05); k.add([(-w, .03, -.62), (w, .03, -.62), (w, .03, .62), (-w, .03, .62)], [(3, 2, 1, 0)], HOD); [schlauch(k, HO3, [(e * w * b, y + .06, z * 1.5) for z, b, y in U_], [.022] * 5, 4) for e in (1, -1)]; [bx(k, HO, (0, .09, z), (.42, .03, .1), ohne=()) for z in (-.3, .3)]; ballen(k, (0, .05, 0), .75, FI2)
def n39_harbor_0(k):                                                    # Flusshafen: Bohlenkai, Bohlenspeicher, Holzturm mit Feuer, Nachen an den Stegen
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, GND)
    see(k); bx(k, HO2, (0, -.45, -.25), (4.35, .62, 1.05)); [bx(k, mix(HO, HO3, k.R()), (-2.17 + 4.35 * (i + .5) / 16, .17, -.25), (4.35 / 16 * .93, .04, 1.08)) for i in range(16)]; [lat(k, [(.07, -1.4), (.07, .32), (0, .4)], HO2, 6, (x, 0, .32)) for x in (-2.05, -.98, -.0, .98, 2.05)]; [steg(k, x, .7, .25, 2.7, (HO, HO2), HOD) for x in (-1.45, .45)]
    halle(k, (-1.05, .0, -1.75), 1.1, .9, 1.7, .85, PI / 2, None, (), koepfe=.48, seitf=0, hinten=False, r=.13); torh(k, (-1.05, 0, -1.18), .42, .6); [fenh(k, (x, .34, -1.18)) for x in (-1.62, -.48)]; [fenh(k, (x, .34, -2.32), PI) for x in (-1.6, -1.05, -.5)]; wturm(k, (1.3, 0, -1.8), .8, 1.55, 0, .85, leiter=False); spannrahmen(k, (.25, 0, -1.2), .1)
    boot(k, (-.5, -.14, 1.5), .05); boot(k, (1.3, -.14, 1.75), -.06, 1.05); [ballen(k, (x, .2, z), 1., c) for x, z, c in ((-.55, -.4, FI2), (-.3, -.5, CR2))]; [bar(k, (x, .2, z), 1., HO2) for x, z in ((1.55, -.4), (1.8, -.3))]; net(k, (-1.8, .2, -.55), .7, .55, 0, 0xc9b07a, T); lampe39(k, (.95, .2, -.45)); [mast(k, (x, .2, .1), 1.6, .62, .42, knob=GO) for x in (-1.98, 1.98)]; hu(k, (.45, .22, .3), 0); hu(k, (-1.2, .2, -.35), .5, FI2); k.mark('spots', (-.4, .2, .1), PI)
def lampe39(k, p, h=.75): x, y, z = p; k.rod(HO2, p, (x, y + h, z), .03, 5); lat(k, [(.04, h), (.11, h + .08), (.12, h + .12)], BR2, 7, p, cap=DUNK); k.ball(EMBER, (x, y + h + .15, z), .07, 0, .2, m='g'); k.mark('fire', (x, y + h + .15, z))
# ====================================================================== Mauern und Tor
def n39_walls_c(k):                                                     # Pfosten: Bündel gespitzter Stämme mit Goldband und Rossschweif
    k.ao = .6; k.aos = .5; [stab(k, math.sin(a) * .2, math.cos(a) * .2, 1.0 + .1 * (i % 2), .115, (HO2, HO, 0x855631)[i % 3]) for i, a in enumerate([i / 7 * TAU for i in range(7)])]; stab(k, 0, 0, 1.3, .13, HO); lat(k, [(.335, .5), (.335, .64)], T, 9, cap=False, m='t'); [lat(k, [(.33, y), (.35, y + .02), (.33, y + .04)], BR2, 9, cap=False) for y in (.47, .63)]; lat(k, [(.335, .1), (.335, .15)], ROPE, 9, cap=False); schweif(k, (0, 1.16, .16), .42, ROSS, 5, .055)
def n39_walls_a(k):                                                     # Mauerstück: ungleiche gespitzte Stämme, Riegel, aufgespannte Haut, Rad
    k.ao = .6; k.aos = .35; [stab(k, .06 + i * .125, 0, h, .066, (HO2, HO, 0x855631)[i % 3]) for i, h in enumerate((.95, 1.02, .9, 1.05, .94, 1.0))]; [k.beam(HOD, (0, y, e * .08), (.75, y, e * .08), .045, .06, 0) for y in (.26, .7) for e in (1, -1)]
    for e, c in ((1, HA2), (-1, HA3)): haut_(k, (.375, .5, e * .07), .5, .5, 0 if e > 0 else PI, c)
    bx(k, 0x9c8f50, (.375, 0, 0), (.75, .06, .3), ohne=(0, 4, 5))
def n39_gates(k):                                                       # Tor: zwei Holztürme, Querbalken mit Pferdeköpfen und Rossschweifen
    bod(k, 4.4, 1.5, GND, 18); k.ao = .9; k.aos = .5
    for s in (1, -1): pali(k, [(s * 1.65, 0), (s * 2.22, 0)], 1.0, .066); wturm(k, (s * 1.22, 0, 0), .62, 1.7, 0, .8, leiter=False, zu=.9); [hang(k, (s * 1.22, 1.3, e * .4), .34, .6, 0 if e > 0 else PI) for e in (1, -1)]
    [k.beam(HO2, (-.95, y, 0), (.95, y, 0), .16, .14, 0) for y in (1.42,)]; [pkopf(k, (s * .28, 1.46, 0), .62, 0 if s > 0 else PI, HO, .11) for s in (1, -1)]; [[fibel(k, (0, 1.62, e * .07), .16, 0 if e > 0 else PI), [schweif(k, (x, 1.36, e * .07), .28, ROSS if abs(x) > .4 else T, 4, .045) for x in (-.6, -.3, .3, .6)]] for e in (1, -1)]
    with k.part('door', (0, 0, 0)): [stab(k, -.6 + i * .15, 0, 1.0 + .1 * (i % 2), .072, (HO2, HO, 0x855631)[i % 3]) for i in range(9)]; [[bx(k, HOD, (0, y, e * .075), (1.36, .08, .04), ohne=()) for y in (.25, .75)] for e in (1, -1)]; [schildr(k, (x, .52, e * .1), .15, 0 if e > 0 else PI, 0) for x in (-.33, .33) for e in (1, -1)]
# ====================================================================== Großzelt auf dem Ochsenwagen (Einheit, Teile wie u_yurtcart)
def u_khanzelt(k):                                                      # zwei graue Steppenrinder vor dem schweren Wagen: gerollte Filzbahnen, Zeltstangen, Tür, Goldscheibe, liegende Rossschweife
    k.ao = .25; X = .19; Z0 = .62; F = 0xcfc6b8, 0xa89a88
    for i, (x, z) in enumerate(((.08, .19), (-.08, .19), (.08, -.2), (-.08, -.2))):
        with k.part(f'leg{i}', (X + x, .27, Z0 + z)): [(k.rod(tint(c, .82), (dx, .03, 0), (dx, -.22, 0), .038, 4, .8), k.box(0x2a211c, (dx, -.27, .004), (.052, .05, .056), b=0)) for dx, c in ((0, F[0]), (-2 * X, F[1]))]
    for s, c in ((1, F[0]), (-1, F[1])):
        with k.at((s * X, 0, Z0)): k.blob(c, (0, .38, -.02), (.145, .15, .31), 1, .02); rindkopf(k, c, 3); k.rod(tint(c, .7), (0, .44, -.31), (0, .16, -.36), .018, 4, 1.4); decke39(k)
    k.rod(HO2, (-.36, .57, Z0 + .2), (.36, .57, Z0 + .2), .026, 5); [k.ball(GO, (e * .37, .57, Z0 + .2), .035, 0) for e in (1, -1)]; k.rod(HO2, (0, .55, Z0 + .2), (0, .34, -.1), .026, 4)
    zc = -.68; B = .4; k.box(HO2, (0, .33, zc), (.62, .07, 1.12), b=0); [k.box(HO, (e * .31, .37, zc), (.04, .15, 1.12), b=0) for e in (1, -1)]; [k.box(HO, (0, .37, zc + e * .55), (.62, .15, .04), b=0) for e in (1, -1)]; [k.box(T, (e * .333, .39, zc), (.012, .1, .9), b=0, m='t') for e in (1, -1)]; k.rod(HOD, (-.36, .32, zc), (.36, .32, zc), .035, 5)
    for i, (x, y, r, c) in enumerate(((-.18, .13, .125, FI), (.09, .13, .125, FI2), (-.05, .34, .125, FI3), (.21, .32, .09, FI2))):       # Filzrollen längs mit Spiralenden
        k.cyl(c, (x, B + y, zc - .46), r, .86, 9, 1, (PI / 2, 0, 0)); [spirale(k, (x, B + y, zc + (.402 if e > 0 else -.462)), r * .8, 0 if e > 0 else PI, CR, r * .14, 1, 8, 1.8) for e in (1, -1)]
    [k.rod(HO3, (-.25 + (i % 5) * .035, B + .52 + (i // 5) * .035, zc - .66), (-.17 + (i % 5) * .035, B + .5 + (i // 5) * .035, zc + .66), .015, 4) for i in range(8)]                                   # Zeltstangen
    V = [(-.33, .56, .0), (-.24, .8, .0), (.0, .965, .0), (.22, .87, .0), (.33, .56, .0)]; P = [(x, y + .035, zc + z) for z in (-.25, .22) for x, y, _ in V]; k.add(P, [f for i in range(4) for f in ((i, 5 + i, 6 + i, 1 + i), (1 + i, 6 + i, 5 + i, i))], T, 't')              # Spannbahn in Spielerfarbe
    for e, z in ((1, .225), (-1, -.255)): k.tube(ROPE, [(x * 1.02, y + .045, zc + z) for x, y, _ in V], .012, 3)
    with k.at((-.345, .5, zc + .3), -PI / 2), k.at((0, 0, 0), 0, 1, -.12): k.box(HO2, (0, 0, 0), (.3, .42, .035), b=0); k.box(HO3, (0, .04, .02), (.22, .34, .012), b=0); widder(k, (0, .24, .034), .16)                       # Zelttür seitlich
    with k.at((0, .56, zc - .575), PI, 1.): fibel(k, (0, 0, 0), .15, 0, 9, 6)
    for x, c in ((-.29, ROSS), (.29, T)): k.rod(HO2, (x, .5, zc - .5), (x * 1.02, 1.12, zc - .52), .018, 5); fibel(k, (x * 1.02, 1.17, zc - .52), .07, 0, 6, 3); fibel(k, (x * 1.02, 1.17, zc - .52), .07, PI, 6, 3); schweif(k, (x * 1.02, 1.1, zc - .5), .36, c, 5, .055)
    for i, s in enumerate((1, -1)):
        with k.part(f'wheel{i}', (s * .4, .33, zc)): rad39(k, .33, .06)
def decke39(k): V = [(-.155, .4, .13), (-.1, .53, .13), (.1, .53, .13), (.155, .4, .13)]; k.add([(x, y, z * s_) for s_ in (1, -1) for x, y, z in V], [(i, i + 1, 5 + i, 4 + i) for i in range(3)], T, 't')
def rad39(k, r, t, n=12, sp=6):
    """Speichenrad, Achse x, beidseitig gleich"""
    with k.at((0, 0, 0), PI / 2):
        A = [(math.cos(i / n * TAU), math.sin(i / n * TAU)) for i in range(n)]; g = lambda i: (i + 1) % n; w = r * .2; V = [(x * q, y * q, z) for z in (t / 2, -t / 2) for q in (r, r - w) for x, y in A]
        k.add(V, [f for i in range(n) for f in ((i, g(i), n + g(i), n + i), (2 * n + i, 3 * n + i, 3 * n + g(i), 2 * n + g(i)), (n + i, n + g(i), 3 * n + g(i), 3 * n + i))], HO2, jit=.05); k.add(V, [(i, 2 * n + i, 2 * n + g(i), g(i)) for i in range(n)], BR, jit=.03); [k.beam(HO, (-math.cos(a) * (r - w * .5), -math.sin(a) * (r - w * .5), 0), (math.cos(a) * (r - w * .5), math.sin(a) * (r - w * .5), 0), r * .13, t * .6, 0) for a in [i / sp * PI for i in range(sp // 2 + 0)]]; k.cyl(BR2, (0, 0, -t * .9), r * .2, t * 1.8, 7, 1, (PI / 2, 0, 0))
# ====================================================================== Verzeichnis
_G = dict(globals())
ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_39|fhome_39_\d(_[bc])?|uniq_39|n39_\w+|u_khanzelt)$', n)}
