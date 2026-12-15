# Sparsame Bauteile für Figuren über der Dreiecksgrenze (tools/features.mjs): in großen Schlachten stehen über tausend Figuren im Bild. Die Teile sehen aus wie in
# units.py und tracht.py, nur fallen Deckel weg, die im Körper stecken oder nach unten zeigen, und gebogene Rohre sind ohne Fugen gebaut.
# schlank(v, r, G) baut Figur r der Tracht v damit: solange sie entsteht, gelten die Teile aus LEICHT (und tausch) in den Modulen G, Arme und Reiterbeine in tracht.figur.
# Genutzt von volk_d.py und volk_imm.py.
from tracht import *
import tracht as TR
from kit import rot
def rohr(k, c, p, r, h, n=8, top=1., rot_=(0, 0, 0), m='v', jit=None, ph=0., sq=1., unten=False, oben=False):
    """Wie k.cyl ohne Fase, Deckel nur wo sichtbar (unten, oben)"""
    spitz = r * top <= 1e-4; V = [(math.cos(ph + a / n * TAU) * q, y, math.sin(ph + a / n * TAU) * q * sq) for q, y in ((r, 0), (r * top, h)) for a in range(n)]
    F = [((a + 1) % n, a, n + a) if spitz else ((a + 1) % n, a, n + a, n + (a + 1) % n) for a in range(n)] + ([tuple(reversed(range(n, 2 * n)))] if oben and not spitz else []) + ([tuple(range(n))] if unten else [])
    k.add(V, F, c, m, Matrix.Translation(p) @ rot(rot_), jit=jit)
def stange(k, c, a, b, r=.04, n=6, top=1., m='v', jit=None, anfang=False, ende=False):
    """Wie k.rod, Deckel nur wo sichtbar; top fast 0 = offene Spitze aus Dreiecken"""
    a, b = Vector(a), Vector(b); d = b - a; q = Vector((0, 1, 0)).rotation_difference(d.normalized()).to_matrix().to_4x4(); spitz = r * top <= 1e-4
    V = [(math.cos(i / n * TAU) * e, y, math.sin(i / n * TAU) * e) for e, y in ((r, 0), (r * top, d.length)) for i in range(n)]
    F = [((i + 1) % n, i, n + i) if spitz else ((i + 1) % n, i, n + i, n + (i + 1) % n) for i in range(n)] + ([tuple(range(n))] if anfang else []) + ([tuple(reversed(range(n, 2 * n)))] if ende and not spitz else [])
    k.add(V, F, c, m, Matrix.Translation(a) @ q, jit=jit)
def schlauch(k, C, P, R, n=5, m=None, jit=None, anfang=False, ende=False):
    """Gebogenes Rohr durch P mit Radien R, an den Knicken ohne Fuge (k.tube lässt dort Keile offen, die nur Deckel schließen); C = Farbe je Abschnitt oder eine"""
    P = [Vector(p) for p in P]; C = C if isinstance(C, list) else [C] * (len(P) - 1); D = [(P[i + 1] - P[i]).normalized() for i in range(len(P) - 1)]; t = D[0]; u = t.orthogonal().normalized(); Q = []
    for i, p in enumerate(P):
        e = D[0] if i == 0 else D[-1] if i == len(P) - 1 else (D[i - 1] + D[i]).normalized(); u = t.rotation_difference(e) @ u; t = e; v = u.cross(t)
        Q.append([tuple(p + (u * math.cos(j / n * TAU) + v * math.sin(j / n * TAU)) * R[i]) for j in range(n)])
    for i, c in enumerate(C):
        spitz = R[i + 1] <= 1e-4; F = [((j + 1) % n, j, n + j) if spitz else ((j + 1) % n, j, n + j, n + (j + 1) % n) for j in range(n)]
        k.add(Q[i] + Q[i + 1], F + ([tuple(range(n))] if anfang and i == 0 else []) + ([tuple(reversed(range(n, 2 * n)))] if ende and i == len(C) - 1 and not spitz else []), c, m or mt(c), jit=jit)
def kiste(k, c, p, d, r=(0, 0, 0), m='v', jit=None, ohne=(0,)):
    """Wie k.box ohne Fase; ohne = weggelassene Seiten: 0 unten, 1 oben, 2 vorn, 3 hinten, 4 rechts, 5 links"""
    w, h, t = d[0] / 2, d[1], d[2] / 2; V = [(-w, 0, -t), (w, 0, -t), (w, 0, t), (-w, 0, t), (-w, h, -t), (w, h, -t), (w, h, t), (-w, h, t)]
    k.add(V, [f for i, f in enumerate([(0, 1, 2, 3), (4, 7, 6, 5), (3, 2, 6, 7), (1, 0, 4, 5), (2, 1, 5, 6), (0, 3, 7, 4)]) if i not in ohne], c, m, Matrix.Translation(p) @ rot(r), jit=jit)
def perle(k, c, p, r, m='v'):
    """Kleine Kugel als Achtflach (Zierknopf, Edelstein, Niete): 8 statt 20 Dreiecke"""
    x, y, z = p; V = [(x + r, y, z), (x - r, y, z), (x, y + r, z), (x, y - r, z), (x, y, z + r), (x, y, z - r)]
    k.add(V, [(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)], c, m)
# ---------- Mensch: wie units.py und tracht.py, nur ohne verdeckte Flächen ----------
def torso_s(k, c=T, m='t', skirt=T, sm='t', belt=LEA2, w=1., robe=False, chest=None, pads=None, padm='v', trim=None, kern=True):
    """Wie torso; kern=False lässt die Brust weg, wenn Ringe sie ganz bedecken"""
    rohr(k, skirt, (0, .05 if robe else .115, 0), (.15 if robe else .128) * w, .19 if robe else .125, 8, .62 if robe else .74, m=sm, sq=.82); rohr(k, belt, (0, HIP + .035, 0), .1 * w, .032, 8, sq=.8)
    kern and rohr(k, chest or c, (0, HIP + .06, 0), .098 * w, .165, 8, 1.04 if chest else .95, m='v' if chest else m, sq=.76); rohr(k, chest or c, (0, .414, 0), .1 * w, .028, 8, .5, m='v' if chest else m, sq=.76, oben=True)
    if chest: kiste(k, c, (0, HIP + .06, .074 * w), (.085, .165, .02), m=m, ohne=(0, 3))
    if trim: rohr(k, trim, (0, .112, 0), .132 * w, .02, 8, .97, sq=.82)
    if pads: [k.ball(pads, (s * SX * 1.03, .408, 0), (.062, .044, .07), 0, 0, (0, 0, 0), m=padm) for s in (1, -1)]
def schal_s(k, c=T, r=.12, y=.385): rohr(k, c, (0, y, 0), r, .05, 8, .6, m=mt(c), sq=.84, oben=True)
def ringe_s(k, c, c2, n=3, w=1., bis=None):
    """Wie ringe ohne Deckel; bis = Oberkante des obersten Rings, dann ersetzen die Ringe die Brust"""
    for i in range(n): q = c if i % 2 == 0 else c2; rohr(k, q, (0, .25 + i * .05, 0), (.104 + .002 * i) * w, bis - .25 - i * .05 if bis and i == n - 1 else .054, 8, .94, m=mt(q), sq=.78)
def head_s(k, skin=SK, hair=0x4a2f1c, beard=None, y=.415, hairs=True):
    stange(k, skin, (0, y - .01, 0), (0, y + .04, 0), .035, 5); k.ball(skin, (0, y + .105, .004), (.082, .088, .08), 1, 0, (0, 0, 0), jit=.02); [k.add([(s * .031 - .011, y + .105, .083), (s * .031 + .011, y + .105, .083), (s * .031 + .011, y + .13, .083), (s * .031 - .011, y + .13, .083)], [(0, 1, 2, 3)], 0x22160f, jit=0) for s in (1, -1)]
    if hairs: k.ball(hair, (0, y + .135, -.018), (.09, .07, .084), 0, 0, (0, 0, 0))
    if beard: k.ball(beard, (0, y + .052, .05), (.06, .055, .04), 0, 0, (0, 0, 0))
def zopf_s(k, c, p=(0, .5, -.085), l=.15, r=.026): stange(k, c, p, (p[0], p[1] - l, p[2] - .025), r, 4, .5)
def arm_s(k, s, c=T, m='t', skin=SK, bend=True, fist=None, w=1., E=None, H=None):
    E = E or ((s * .03, -.095, .0) if bend else (s * .022, -.085, .006)); H = H or ((s * .02, -.125, .105) if bend else (0, -.165, .026))
    stange(k, c, (0, .012, 0), E, .04 * w, 5, .88, m=m, anfang=True); stange(k, fist or skin, E, H, .03 * w, 5, .92, anfang=True); k.ball(fist or skin, H, .034 * w, 0); return H
def hose_s(k, c, schuh, w=1., wade=None):
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .052, HIP, 0)): stange(k, c, (0, -.1, 0), (0, .015, 0), .048 * w, 5, .95); stange(k, wade or c, (0, -.17, 0), (0, -.085, 0), .034, 5, 1.15); kiste(k, schuh, (0, -.19, .016), (.066, .045, .115))
def bootlegs_s(k, c, boot, cuff=None):
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .052, HIP, 0)): stange(k, c, (0, .01, 0), (0, -.08, 0), .042, 5, .95); stange(k, boot, (0, -.16, 0), (0, -.07, 0), .036, 5, 1.1); rohr(k, cuff or boot, (0, -.095, 0), .044, .035, 6, 1.28, jit=0); kiste(k, boot, (0, -.19, .018), (.07, .05, .12))
def rlegs_s(k, leg_, boot):
    for s in (1, -1): stange(k, leg_, (s * .06, .21, .02), (s * .155, .14, .09), .045, 5, .9, ende=True); stange(k, boot, (s * .155, .15, .09), (s * .16, -.01, .05), .036, 5, .9, anfang=True); kiste(k, boot, (s * .16, -.045, .07), (.05, .045, .11))
def barfuss_s(k, haut, schuh=None, band=None):
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .052, HIP, 0)): stange(k, haut, (0, .01, 0), (0, -.17, 0), .041, 5, .8); kiste(k, schuh or haut, (0, -.19, .018), (.058, .035, .108)); band and rohr(k, band, (0, -.12, 0), .042, .035, 5, 1.1, m=mt(band), oben=True)
def quiver_s(k, n=4): rohr(k, LEA, (.045, .24, -.1), .038, .2, 6, 1.15, (-.1, 0, -.35), oben=True); [kiste(k, 0xf7f2e6, (.115 + i * .02, .425 + (i % 2) * .015, -.12 + (i % 2) * .02), (.014, .05, .014), (0, 0, -.35)) for i in range(n)]
# ---------- Pferd: wie tracht.py, ohne verdeckte Deckel an Beinen, Hals und Ohren, Schweif ohne Fuge ----------
def pferd_s(k, c, mane=0x2a1d16, sock=None, huf=None, zottel=None, blesse=None, maehne='lang', dick=1.):
    for i, (x, z) in enumerate(((.075, .19), (-.075, .19), (.075, -.19), (-.075, -.19))):
        with k.part(f'leg{i}', (x, .36, z)): stange(k, c, (0, .03, 0), (0, -.17, 0), .05 * dick, 5, .66, anfang=True); stange(k, sock or tint(c, .88), (0, -.16, 0), (0, -.32, 0), .034 * dick, 4, .9); rohr(k, huf or mane, (0, -.36, .004), .046 * dick, .05, 4, .8, ph=PI / 4, oben=True); zottel and k.cone(zottel, (0, -.335, 0), .056 * dick, .1, 5)
    d = dick; loft(k, c, [(0, .47, -.3, .05, .07), (0, .46, -.24, .115 * d, .12), (0, .44, -.06, .115 * d, .118 * d), (0, .46, .18, .112 * d, .128), (0, .5, .29, .05, .07)], 7); stange(k, c, (0, .5, .2), (0, .7, .36), .085 * d, 6, .7, ende=True); k.rod(c, (0, .735, .33), (0, .655, .52), .062, 6, .66); [rohr(k, c, (q * .035, .765, .33), .022, .06, 4, 1e-5) for q in (1, -1)]; blesse and k.beam(blesse, (0, .772, .37), (0, .703, .51), .03, .018, 0)
    if maehne == 'kurz': two(k, [(0, .56, .13), (0, .67, .19), (0, .835, .31), (0, .825, .37), (0, .72, .32)], [(0, 1, 2, 3, 4)], mane)
    elif maehne == 'zopf': [k.box(mane, (0, .6 + i * .075, .165 + i * .065), (.05, .05, .05), (.7, 0, 0), b=0) for i in range(3)]
    elif maehne: two(k, [(0, .5, .12), (0, .62, .17), (0, .8, .31), (0, .79, .38), (0, .7, .32), (0, .56, .2)], [(0, 1, 2, 3, 4, 5)], mane); two(k, [(.02, .8, .32), (.075, .7, .24), (.085, .58, .2), (.02, .6, .2)], [(0, 1, 2, 3)], mane) if maehne == 'voll' else None
    schlauch(k, mane, [(0, .53, -.28), (0, .46, -.37), (0, .2, -.36)], [.035, .042, .014], 4); return SY
def rossstirn_s(k, c, horn=None): k.rod(c, (0, .742, .33), (0, .668, .5), .069, 6, .7); stange(k, c, (0, .5, .21), (0, .71, .37), .093, 6, .72, ende=True); horn and k.cone(horn, (0, .765, .41), .018, .1, 4, (.6, 0, 0))
# ---------- Einbau ----------
LEICHT = dict(torso=torso_s, schal=schal_s, head=head_s, zopf=zopf_s, hose=hose_s, bootlegs=bootlegs_s, barfuss=barfuss_s, quiver=quiver_s, pferd=pferd_s, rossstirn=rossstirn_s)
class Schlank(Volk):
    """Tracht v mit Einträgen, die nur für diese Figur gelten (feld = Funktion wie im Volk)"""
    def __init__(s, v, **feld): s.v, s.nr, s.haut, s.flinte, s.eigen = v, v.nr, v.haut, v.flinte, feld
    def __call__(s, feld, r, k, *a): return s.eigen[feld](k, *a) if feld in s.eigen else s.v(feld, r, k, *a)
def schlank(v, r, G, tausch={}, **feld):
    """Figur r der Tracht v aus den sparsamen Teilen; G = Globale der Module, deren Trachtteile sie aufrufen (eins oder Liste), tausch = weitere Teile nur hier"""
    f = figur(Schlank(v, **feld), r); G = G if isinstance(G, list) else [G]
    def g(k):
        neu = [(D, {n: q for n, q in {**LEICHT, **tausch}.items() if n in D}) for D in G] + [(TR.__dict__, dict(arm=arm_s, rlegs=rlegs_s))]; alt = [(D, {n: D[n] for n in L}) for D, L in neu]
        try:
            for D, L in neu: D.update(L)
            return f(k)
        finally:
            for D, L in alt: D.update(L)
    return g
