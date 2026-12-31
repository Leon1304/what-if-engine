# Der schlafende Riese → karte_riese.glb. Lage: js/maps_riese.js, Bild: js/mapview_riese.js.
# kgr_… = der Leib selbst (Gesicht, Lider, Rippen, Gürtel, Hand, Zehen, Ohren), kg_… = kleine Bauten seiner einstigen Hüter, pherz = das Herz.
# Der Leib ist für eine Karte von 144 Zellen (216 m) gebaut, das Spiel verkleinert oder vergrößert ihn mit der Karte und legt ihn auf den Boden: y = 0 ist überall die Höhe des Geländes.
# Gesicht: x nach rechts, z zum Kinn. Hand: Handgelenk im Ursprung, Finger nach +z, Handrücken oben (y = 3,4), Daumen nach −x.
from common import *
from mathutils import noise as NO, Vector
from kit import rgb, mix, tint; from karten1 import stein, pal, moss, vine, MOSS, MOSS2
S144 = 216.; FELS = (0x9c9078, 0xb0a387, 0x867a63, 0xa3957a); RISS = 0x4b4133; GRUEN = (0x6f8440, 0x86994b, 0x5b7136); FLECHTE = (0xc6b273, 0xd2cbb0); GLUT, GLUT2 = 0xffb347, 0xffe19a; RUINE = (0xa99c82, 0xc0b292, 0x8d8069, 0xb3a487)
sm = lambda a, b, v: (lambda t: t * t * (3 - 2 * t))(min(1, max(0, (v - a) / (b - a)))); G = lambda d, s: math.exp(-(d / s) ** 2); cl = lambda v, a=0., b=1.: min(b, max(a, v)); hy = math.hypot
def nz(x, y, z=0., s=1.): return NO.noise(Vector((x / s, y / s, z / s)))                          # −1 … 1
def rau(x, y, z=0., s=1., o=3): return NO.fractal(Vector((x / s, y / s, z / s)), 1., 2., o)
def kante(x, y, z=0., s=1.): return 1 - abs(nz(x, y, z, s)) * 2                                  # 1 auf dem Grat
def farbe(p, n, tief=0., gruen=.5, seed=0.):
    """Farbe einer Steinfläche: drei Töne, dunkle Risse, Moos auf allem, was nach oben zeigt, Flechten"""
    x, y, z = p; t = .5 + rau(x + seed, y, z, 7.) * .5; c = mix(FELS[2], FELS[1], cl(t + nz(x, y, z + seed, 1.3) * .22)); c = mix(c, FELS[0], .4 * cl(.5 + nz(x, y, z, 3.1)))
    if tief > 0: c = mix(c, RISS, cl(tief) * .85)
    g = sm(.5, .86, n[1] + nz(x + 9, y, z + seed, 4.5) * .5 + nz(x, y, z, 1.1) * .22 - (1 - gruen) * .62) * (1 - cl(tief) * .4)
    if g > .02: c = mix(c, mix(GRUEN[2], GRUEN[1], cl(.5 + nz(x, z, y, 2.2) * .9)), g * .92)
    fl = sm(.3, .62, nz(x + 40, y, z, 1.5)) * (1 - g)
    if fl > 0: c = mix(c, FLECHTE[0 if nz(x, y, z, 6.) > 0 else 1], .32 * fl)
    return c
def netz(k, V, F, col, m='v'):
    """Freies Netz mit eigener Farbe je Fläche: col(Mitte, Normale) → Farbe; None lässt die Fläche weg"""
    v, f, c, mat = k.L[k.cur]; M = k.st[-1]; flip = M.determinant() < 0; n = len(v); v.extend((M @ Vector(p))[:] for p in V)
    for q in F:
        P = [Vector(V[i]) for i in q]; N = (P[1] - P[0]).cross(P[-1] - P[0]); N = N.normalized() if N.length > 1e-9 else Vector((0, 1, 0)); w = col(sum(P, Vector()) / len(P), N)
        if w is None: continue
        f.append([n + a for a in (reversed(q) if flip else q)]); c.append(tuple(min(1, x * (1 + k.R(-.035, .035))) for x in rgb(w))); mat.append(m)
def gitter(nu, nv, um=False): return [((j * nu + i), ((j + 1) * nu + i), ((j + 1) * nu + (i + 1) % nu), (j * nu + (i + 1) % nu)) for j in range(nv - 1) for i in range(nu if um else nu - 1)]
def dreieck(F, V): return [t for a, b, c, d in F for t in (((a, b, c), (a, c, d)) if (Vector(V[a]) - Vector(V[c])).length < (Vector(V[b]) - Vector(V[d])).length else ((a, b, d), (b, c, d)))]
def wulst(k, P, r, n=16, m=60, hoch=1., seed=0., gruen=.6, ringe=2.3, rauh=.16, kant=0., col=None):
    """Steinerner Wulst entlang P (weiche Kurve durch die Punkte). r(q) = Halbmesser, hoch = Höhe zu Breite, ringe = Abstand der Querfugen"""
    P = [Vector(p) for p in P]; Q = [P[0] * 2 - P[1]] + P + [P[-1] * 2 - P[-2]]; L = len(P) - 1
    def at(q):
        s = min(L - 1e-6, max(0, q * L)); i = int(s); t = s - i; a, b, c, d = Q[i:i + 4]; return .5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)
    V, T, l = [], {}, 0.; C = [at(j / (m - 1)) for j in range(m)]
    for j in range(m):
        q = j / (m - 1); t = (C[min(m - 1, j + 1)] - C[max(0, j - 1)]).normalized(); l += (C[j] - C[j - 1]).length if j else 0; X = Vector((0, 1, 0)).cross(t); X = X.normalized() if X.length > .05 else Vector((1, 0, 0)); Y = t.cross(X); R0 = r(q); f = abs((l / ringe + nz(l, seed, 0, 5) * .3) % 1 - .5) * 2; fuge = sm(.8, .97, f)
        for i in range(n):
            a = i / n * TAU; u, w = math.cos(a), math.sin(a)
            if kant: g = (abs(u) ** 3.4 + abs(w) ** 3.4) ** (-1 / 3.4); u, w = u * g, w * g; u *= 1 - kant * (.5 + .5 * w) + .12 * nz(l, seed + 3, i // 4, 2.2); w *= 1 + .22 * nz(l, seed + 7, 0, 1.7) * (w > 0) + .1 * nz(l * 2.3, seed, i, 1.)
            p = C[j] + X * u * R0 + Y * w * R0 * hoch; e = 1 + rau(p.x + seed, p.y, p.z, 2.6) * rauh + nz(p.x, p.y + seed, p.z, .8) * rauh * .35; tr = max(0, kante(p.x + seed, p.y, p.z, 3.4) - .86) * 5; e -= fuge * .13 + tr * .1; T[len(V)] = max(fuge * .8, tr); V.append(C[j] + (X * u + Y * w * hoch) * R0 * e)
    F = gitter(n, m, True); F = dreieck(F, V)
    F = [tuple(reversed(q)) for q in F]
    tief = {}; 
    for q in F: tief[tuple(sum((Vector(V[i]) for i in q), Vector()) / 3)] = sum(T[i] for i in q) / 3
    netz(k, V, F, lambda p, N: (col or farbe)(p, N, tief.get(tuple(p), 0), gruen, seed)); netz(k, [V[i] for i in range(n)], [tuple(range(n))], lambda p, N: farbe(p, N, .3, 0)); netz(k, [V[(m - 1) * n + i] for i in range(n)], [tuple(reversed(range(n)))], lambda p, N: farbe(p, N, .3, 0)); return C
def busch(k, p, s=1.): [k.blob(mix(0x5b7a34, 0x8fae4c, k.R()), (p[0] + k.R(-.5, .5) * s, p[1] + k.R(.05, .35) * s, p[2] + k.R(-.5, .5) * s), (k.R(.35, .6) * s, k.R(.28, .5) * s, k.R(.35, .6) * s), 1, .18) for _ in range(4)]
def ranke(k, p, l, ry): vine(k, p, l, ry, max(5, int(l * 3)))
# ---------- Gesicht ----------
RX, RZ = .0625 * S144, .0785 * S144; AUGE = (.4 * RX, -.165 * RZ, 2.4)            # Augapfel: x, z, Halbmesser
def gesicht(x, z):
    """Höhe des Gesichts über dem Gelände und Tiefe der Schatten in den Furchen"""
    u, v = abs(x) / RX, z / RZ; s = 1 if x >= 0 else -1; r = hy(x / RX, v); h = 3.5 * math.sqrt(max(0, 1 - r ** 2.6)); t = 0.
    h += 1.0 * G(hy(u, (v + .62) * 1.2), .55)                                                      # Stirn
    b = -.355 - .07 * math.sin(cl(u / .8) * PI) + .10 * sm(.5, .95, u); d = v - b; w = sm(.02, .16, u) * sm(1.0, .74, u); h += w * (3.3 + .35 * math.sin(x * 3.1 + z * 2)) * (G(d, .1) if d < 0 else G(d, .055)); h += 1.3 * G(hy(u, v + .3), .12)      # Brauen, Nasenwurzel
    e = hy((u - .4) / .25, (v + .165) / .135); h -= 2.5 * sm(1.25, .55, e); t += .55 * sm(1.15, .8, e) * sm(.35, .8, e)      # Augenhöhlen
    n = cl((v + .3) / .46); if_ = v > -.32 and v < .235
    if if_: br = .075 + .09 * n; k = sm(br * 1.55, br * .45, u); h += k * (1.3 + 3.1 * n) * sm(.235, .15, v)                      # Nasenrücken und Spitze
    h += 1.7 * G(hy((u - .17) / .095, (v - .15) / .085), 1.) ; hole = G(hy((u - .105) / .05, (v - .215) / .035), 1.); h -= 1.7 * hole; t += hole * 1.3      # Nasenflügel, Nasenlöcher
    h += 1.5 * G(hy((u - .62) / .24, (v - .03) / .17), 1.); h -= 1.2 * G(hy((u - .62) / .2, (v - .33) / .16), 1.)             # Wangenknochen, eingefallene Wangen
    f = (u - (.2 + .22 * sm(.14, .5, v))); fw = G(f, .035) * sm(.12, .2, v) * sm(.62, .45, v); h -= .8 * fw; t += fw * .8                 # Falte zum Mundwinkel
    mu = v - .435 + .03 * u; q = sm(.4, .3, u); h += 1.35 * q * (G(mu + .055, .05) + 1.15 * G(mu - .065, .055)); mk = q * G(mu, .021); h -= 2.1 * mk; t += mk * 1.6      # Lippen und Mundspalte
    h += 1.6 * G(hy(u / .26, (v - .72) / .12), 1.)                                                  # Kinn
    ba = sm(.5, .66, v + max(0, u - .25) * .75) * sm(-.05, .2, v); 
    if ba > 0: lo = math.sin(x / .5 * (1.25 - .3 * v) + nz(x, z, 0, 5.) * 2.6 + math.sin(z * .55 + x * .3) * .8); h += ba * (.7 * lo + 1.5 + .9 * sm(.75, .55, u) * sm(1., .8, v)) ; t += ba * sm(-.35, -.95, lo) * .9           # Bart in dicken Strähnen
    sb = G((v - .335 - .1 * u * u) / .05, 1.) * sm(.42, .3, u) * sm(.02, .07, u); h += 1.5 * sb + sb * .4 * math.sin(u * RX * 2.4 + z * 1.2)                # Schnurrbart
    for i, a in enumerate((-.58, -.7, -.81)): o = G((v - a + .05 * math.cos(u * 4 + i)) / .017, 1.) * sm(.62 - i * .1, .4 - i * .1, u); h -= .5 * o; t += o * .8      # Stirnfalten
    ri = max(0, kante(x + 31, z, 0, 8.5) - .93) * 13 * sm(.1, .5, r); h -= ri * .7; t += ri; h += rau(x, z, 0, 3.4) * .5 + nz(x, z, 4, .95) * .16
    rand = sm(1.06, .93, r + nz(x, z, 0, 4) * .05); return h * rand - .9 * (1 - rand), t
def kgr_face(k):
    k.ao = 4.5; k.aos = .8; nx, nzz = 118, 146; X = lambda i: (i / (nx - 1) * 2 - 1) * RX * 1.07; Z = lambda j: (j / (nzz - 1) * 2 - 1) * RZ * 1.07; H = [[gesicht(X(i), Z(j)) for i in range(nx)] for j in range(nzz)]; V = [(X(i) + (nz(i, j, 1, 1.7) * .09), H[j][i][0], Z(j) + nz(i, j, 7, 1.7) * .09) for j in range(nzz) for i in range(nx)]; T = [H[j][i][1] for j in range(nzz) for i in range(nx)]
    F = [q for q in dreieck(gitter(nx, nzz), V) if max(V[a][1] for a in q) > -.75]; tief = {tuple(sum((Vector(V[i]) for i in q), Vector()) / 3): sum(T[i] for i in q) / 3 for q in F}
    def col(p, N):
        v = p.z / RZ; u = abs(p.x) / RX; bart = sm(.5, .7, v + max(0, u - .25) * .75); c = farbe(p, N, tief.get(tuple(p), 0), .2 + .75 * bart + .35 * sm(-.6, -.85, v)); return mix(c, 0x6f7a45, bart * .3)
    netz(k, V, F, col)
    # Runenkreis auf der Stirn, leuchtet
    h = lambda x, z: gesicht(x, z)[0]
    for i in range(20): a = i / 20 * TAU; x, z = math.sin(a) * 1.75, -.6 * RZ + math.cos(a) * 1.35; k.box(GLUT, (x, h(x, z) + .03, z), (.42, .14, .13), (0, a, 0), b=0, m='g')
    for a, l in ((0, .95), (2.1, .8), (4.2, .8)): x, z = math.sin(a) * .5, -.6 * RZ + math.cos(a) * .4; k.box(GLUT2, (x, h(x, z) + .05, z), (.17, .16, l), (0, a, 0), b=0, m='g')
    for _ in range(70):                                                                             # Bröckchen, Büsche und Farn in den Falten
        x, z = k.R(-1, 1) * RX, k.R(-1, 1) * RZ; r = hy(x / RX, z / RZ)
        if r > .97 or hy((abs(x) / RX - .4) / .3, (z / RZ + .17) / .2) < 1 or (abs(x) < .4 * RX and -.3 < z / RZ < .55): continue
        busch(k, (x, h(x, z) - .05, z), k.R(.35, .75)) if k.R() < .55 else k.rock(pal(k, FELS), (x, h(x, z) - .12, z), k.R(.25, .6), 9)
    for x, z, l in ((-6.6, -5.9, 2.2), (5.4, -6.3, 2.6), (7.9, -5.2, 1.9), (-3.2, -5.9, 1.6)): ranke(k, (x, h(x, z) + .1, z + .35), l, 0)      # Ranken hängen von den Brauen
    for s in (1, -1): [k.tube(mix(0x5b7a34, 0x7a6a3c, k.R()), [(s * (2.2 + i * .9), 3.1 - i * .1, .335 * RZ + i * .3), (s * (2.9 + i * 1.1), 2.6 - i * .15, .45 * RZ + i * .5), (s * (3.1 + i * 1.2), 1.7, .6 * RZ + i * .6)], [.3, .22, .1], 6) for i in range(3)]
def kgr_lid(k):                                                          # Ein Lid: Schale um den Augapfel, Drehpunkt im Ursprung, geschlossen. Dreht das Spiel sie um x zurück, liegt das Auge frei
    k.cull = False; k.ao = 0; r = AUGE[2] * 1.07; nu, nv = 26, 16; V = []
    for j in range(nv):
        for i in range(nu): b = -.12 * PI + 1.18 * PI * j / (nv - 1); a = -PI / 2 * .97 + PI * .97 * i / (nu - 1); R = r * (1 + .02 * nz(i, j, 0, 2.) + (.05 if j == nv - 1 else 0) - .035 * sm(.6, .95, math.sin(j * 1.9))); V.append((math.sin(a) * R * 1.22, math.cos(a) * math.sin(b) * R, -math.cos(a) * math.cos(b) * R))
    netz(k, V, [q for q in dreieck(gitter(nu, nv), V)], lambda p, N: farbe(p, N if N.y > 0 else -N, .15 if N.y < 0 else 0, .12, 3.)); netz(k, [tuple(c * .955 for c in p) for p in V], [tuple(reversed(q)) for q in dreieck(gitter(nu, nv), V)], lambda p, N: RISS)
    for i in range(1, nu - 1, 2): p = V[(nv - 1) * nu + i]; k.cone(FELS[2], (p[0], p[1], p[2]), .16, .55, 5, (1.9, 0, 0))      # steinerne Wimpern
def kgr_eye(k):                                                          # Augapfel: Glut mit dunkler Pupille, umgeben von Rissen
    k.cull = False; k.ao = 0; r = AUGE[2]; V, F = [], []; nu, nv = 24, 14
    for j in range(nv):
        for i in range(nu): b = j / (nv - 1) * PI / 2; a = i / nu * TAU; V.append((math.cos(a) * math.sin(b) * r * 1.2, math.cos(b) * r, math.sin(a) * math.sin(b) * r))
    q = [tuple(reversed(f)) for f in dreieck(gitter(nu, nv, True), V)]
    def glut(p, N): d = hy(p.x * .85, p.z) / r; return 0x2a0d05 if d < .2 and abs(p.x) < .28 else mix(0xfff0b0, 0xffa62e, sm(.2, .5, d)) if d < .52 else mix(0xff8a1e, 0x8a2a08, sm(.52, .95, d))
    netz(k, V, q, glut, 'g')
# ---------- Rippen ----------
def rippe(z0, P, seed):
    """Rippenpaar: P = Punkte in Anteilen der Karte, von innen nach außen, z bezogen auf HERZ + k·Abstand. Innen steigt die Rippe frei auf und neigt sich über das Herz"""
    def f(k):
        k.ao = 3.5; w = 2.7
        for s in (1, -1):
            Q = [(x * S144, 0, (z - z0) * S144) for x, z in P]; a, b = Q[0], Q[1]; hz = -(z0 * S144) * .22; I = [(a[0] - 7.2, 11.6, a[2] + hz * 1.1), (a[0] - 6.0, 9.4, a[2] + hz * .85), (a[0] - 3.7, 5.9, a[2] + hz * .45), (a[0] - .6, 2.2, a[2])]; E = Q[-1]; pts = I + [(b[0], 1.5, b[2]), (Q[2][0], 1.2, Q[2][2]), (E[0], .2, E[2]), (E[0] + 2.2, -1.4, E[2] + .5)]
            with k.at((0, 0, 0), 0, (s, 1, 1)):
                wulst(k, pts, lambda q: (.16 + 1.15 * sm(0, .3, q) + 1.1 * sm(.3, .5, q)) * (1 - .45 * sm(.75, 1, q)) * (1 + .12 * nz(q * 40, seed + s, 0, 3.)), 20, 104, 1.32, seed + s, .5, 9., .2, .42)
                for i in range(16): t = k.R(.42, .98); j = min(len(Q) - 2, int(t * (len(Q) - 1))); u = t * (len(Q) - 1) - j; x = Q[j][0] + (Q[j + 1][0] - Q[j][0]) * u; z = Q[j][2] + (Q[j + 1][2] - Q[j][2]) * u; e = k.pick((1, -1)) * w * k.R(.85, 1.1); k.rock(pal(k, FELS), (x + k.R(-.4, .4), -.15, z + e), (k.R(.3, .8), k.R(.3, .7), k.R(.3, .7)), 10) if i % 3 else busch(k, (x, 0, z + e), k.R(.5, .9))
                for t in (.3, .5, .72): j = min(len(Q) - 2, int(t * (len(Q) - 1))); u = t * (len(Q) - 1) - j; x = Q[j][0] + (Q[j + 1][0] - Q[j][0]) * u; z = Q[j][2] + (Q[j + 1][2] - Q[j][2]) * u; busch(k, (x, 3.2, z), .8); ranke(k, (x + .6, 3.0, z + 2.55), 1.9, 0)
                # Runen an der freien Spitze
                for i in range(5): t = .3 + i * .14; A, B = Vector(I[3]), Vector(I[1]); p = A.lerp(Vector(I[2]), t * 2) if t < .5 else Vector(I[2]).lerp(B, t * 2 - 1); rr = 1.35 - .55 * t; k.box(GLUT, (p.x, p.y - .2, p.z + rr), (.18 + .22 * (i % 2), .5, .16), (0, 0, .6), b=0, m='g')
    return f
# ---------- Gürtel ----------
def kgr_belt(k):                                                         # Gürtel über der Hüfte: zwei Mauerstücke aus Platten mit Nieten, dazwischen die offene Schnalle als Tor
    k.ao = 3.; x0, x1 = .04 * S144, .104 * S144
    for s in (1, -1):
        with k.at((0, 0, 0), 0, (s, 1, 1)):
            n = 5; w = (x1 - x0) / n
            for i in range(n):
                x = x0 + (i + .5) * w; z = i * .17; h = 2.5 - .18 * i + k.R(-.12, .12); ry = k.R(-.04, .04)
                with k.at((x, 0, z), ry):
                    k.box(pal(k, FELS), (0, -.6, 0), (w - .1, h + .6, 2.0), b=.16); k.box(FELS[2], (0, .32, 1.0), (w - .34, h - .72, .16), b=.05); k.box(FELS[1], (0, .5, 1.08), (w - .8, h - 1.1, .12), b=.04); k.box(FELS[2], (0, .32, -1.0), (w - .34, h - .72, .16), b=.05); k.box(FELS[1], (0, h - .05, 0), (w - .02, .24, 2.3), b=.07)
                    [k.ball(0xb98a3e, (a * (w / 2 - .34), y, 1.1), .13, 1) for a in (1, -1) for y in (.55, h - .62)]; [k.ball(0xb98a3e, (a * (w / 2 - .34), y, -1.1), .13, 1) for a in (1, -1) for y in (.55, h - .62)]
                    if i % 2 == 0: k.cyl(0xb98a3e, (0, h * .5, 1.1), .42, .1, 14, .92, (PI / 2, 0, 0)); k.cyl(0x7c5a28, (0, h * .5, 1.17), .3, .06, 14, .92, (PI / 2, 0, 0)); [k.box(0xd9ad5c, (math.sin(a) * .18, h * .5 + math.cos(a) * .18 - .03, 1.24), (.07, .07, .05), b=0) for a in [j / 6 * TAU for j in range(6)]]
                    else: k.rod(0xb98a3e, (-.35, h * .28, 1.15), (.35, h * .72, 1.15), .05, 5); k.rod(0xb98a3e, (.35, h * .28, 1.15), (-.35, h * .72, 1.15), .05, 5)
                    [k.blob(mix(MOSS, MOSS2, k.R()), (k.R(-.8, .8) * w / 2, h + .18, k.R(-.9, .9)), (k.R(.3, .7), k.R(.08, .16), k.R(.3, .6)), 1, .2) for _ in range(4)]
                    if k.R() < .7: ranke(k, (k.R(-.6, .6), h + .1, 1.2), h * .8, 0)
            for i in range(9): k.rock(pal(k, FELS), (x0 + k.R(0, 1) * (x1 - x0), -.1, k.pick((1, -1)) * k.R(1.2, 1.9) + .3), k.R(.2, .5), 9)
            # Torpfeiler der Schnalle
            with k.at((x0 + .3, 0, 0)):
                for j in range(6): q = 1 - j * .035; k.box(mix(FELS[1], RUINE[j % 4], .5), (k.R(-.05, .05), -.5 + j * 1.02, k.R(-.05, .05)), (2.0 * q, 1.0, 2.5 * q), (0, k.R(-.03, .03), 0), b=.1)
                k.box(0xb98a3e, (0, 5.55, 0), (2.1, .3, 2.6), b=.06); [k.box(0xb98a3e, (-1.02, y, 0), (.1, .16, 1.6), b=.02) for y in (1.2, 2.2, 3.2, 4.2)]; [k.box(GLUT, (0, 1.4 + i * .85, 1.24), (.22 + .2 * (i % 2), .5, .06), (0, 0, .4 * (-1) ** i), b=0, m='g') for i in range(4)]; busch(k, (.2, 5.9, .2), .8); ranke(k, (.4, 5.4, 1.3), 2.6, 0)
    P = [(math.cos(a) * -(x0 + .2), 5.7 + math.sin(a) * 4.0, 0) for a in [i / 12 * PI for i in range(13)]]                    # Bogen der Schnalle mit Dorn
    for i in range(12): a, b = Vector(P[i]), Vector(P[i + 1]); k.beam(mix(0xb98a3e, 0x8f6a30, k.R()), a, b, 1.25, .85, .1); k.beam(0xd9ad5c, a + Vector((0, 0, .48)), b + Vector((0, 0, .48)), .5, .12, .03)
    [k.ball(0xd9ad5c, P[i], .74, 1) for i in (2, 4, 6, 8, 10)]; k.beam(0x9c7434, (0, 9.6, .1), (0, 6.7, 1.1), .7, .5, .1); k.cone(0xd9ad5c, (0, 6.9, 1.02), .36, 1.2, 7, (PI - .33, 0, 0)); [ranke(k, (x, y, .5), l, 0) for x, y, l in ((-5.2, 8.2, 2.1), (4.4, 8.8, 2.6), (1.6, 9.5, 1.7))]
# ---------- Hand ----------
def block(k, V8, nu, nv, nw, seed, rund=.5, gruen=.75, tiefe=None):
    """Steinblock mit gewölbten Seiten zwischen zwei Querschnitten: V8 = (Breite, Höhe, z, x) hinten und vorn; oben y = 3,4"""
    (w0, h0, z0, x0), (w1, h1, z1, x1) = V8; V, T = [], []; n = 22; m = max(4, nv)
    for j in range(m + 1):
        t = j / m; e = 1 - rund * .34 * (sm(.13, 0, t) + sm(.87, 1, t)); w, h, z, x = (w0 + (w1 - w0) * t) * e, (h0 + (h1 - h0) * t) * e, z0 + (z1 - z0) * t, x0 + (x1 - x0) * t
        for i in range(n):
            a = (i + .5) / n * TAU; c, s = math.cos(a), math.sin(a); p = 3.4; q = (abs(c) ** p + abs(s) ** p) ** (-1 / p); X, Y = x + c * q * w / 2, 3.4 - (h0 + (h1 - h0) * t) / 2 + s * q * h / 2; d = rau(X + seed, Y, z, 2.2) * .2 + nz(X, Y, z + seed, .7) * .07; tr = max(0, kante(X + seed, Y, z, 3.) - .87) * 5; d -= tr * .16 + (tiefe(X, Y, z) if tiefe else 0) * .25; T.append(tr * .8 + (tiefe(X, Y, z) if tiefe else 0)); V.append((X + c * d, Y + s * d * (.45 if s > 0 else 1), z))
    F = [tuple(reversed(q)) for q in dreieck(gitter(n, m + 1, True), V)]; tief = {tuple(sum((Vector(V[i]) for i in q), Vector()) / 3): sum(T[i] for i in q) / 3 for q in F}; g = lambda p, N: farbe(p, N, tief.get(tuple(p), 0), gruen, seed)
    netz(k, V, F, g); netz(k, [V[i] for i in range(n)], [tuple(range(n))], lambda p, N: farbe(p, N, .45, 0)); netz(k, [V[m * n + i] for i in range(n)], [tuple(reversed(range(n)))], lambda p, N: farbe(p, N, .45, 0))
def deko(k, w, z0, z1, n, s=1.): [(busch(k, (k.R(-.42, .42) * w, 3.36, k.R(z0, z1)), k.R(.35, .6) * s) if i % 3 == 0 else tuft(k, (k.R(-.45, .45) * w, 3.38, k.R(z0, z1)), 3.2) if i % 3 == 1 else k.rock(pal(k, FELS), (k.R(-.45, .45) * w, 3.3, k.R(z0, z1)), k.R(.12, .28), 8)) for i in range(n)]
def kgr_wrist(k): k.cull = False; k.ao = 2.4; block(k, ((7.4, 3.8, -5.5, 0), (7.8, 3.8, 7.5, 0)), 0, 20, 0, 11., .8, .5); [k.rock(pal(k, FELS), (s * k.R(3.4, 4.2), .8, k.R(-4, 6)), k.R(.5, 1.1), 10) for s in (1, -1) for _ in range(5)]; deko(k, 6.5, -4, 6, 8)
def kgr_palm(k):                                                         # Handrücken: Sehnen, Knöchel, Runenring
    k.cull = False; k.ao = 2.4; X = (-4.35, -1.45, 1.45, 4.35)
    sehne = lambda x, y, z: (sum(G(x - (q * (.45 + .55 * cl(z / 14)) + 1.45 * (.5 + .5 * cl(z / 14))), .22) for q in X[:3]) * .9 * sm(3, 8, z)) if y > 2.6 else 0
    block(k, ((8.2, 3.8, 0, 0), (11.6, 3.8, 15.5, 0)), 0, 26, 0, 23., .55, .42, sehne)
    for x in X: k.blob(FELS[1], (x, 2.65, 14.9), (1.35, 1.05, 1.3), 2, .05); moss(k, [((x + k.R(-.4, .4), 3.66, 14.9), .7)])
    for i in range(18): a = i / 18 * TAU; k.box(GLUT, (math.sin(a) * 2.5, 3.44, 7.6 + math.cos(a) * 2.5), (.55, .13, .17), (0, a, 0), b=0, m='g')
    for a, l in ((0, 2.6), (2.09, 2.6), (4.19, 2.6)): k.box(GLUT2, (math.sin(a) * 1.2, 3.46, 7.6 + math.cos(a) * 1.2), (.2, .14, l), (0, a, 0), b=0, m='g')
    deko(k, 9, 1, 13, 14)
def kgr_fing(i):                                                         # Fingerglied: 0 Grundglied, 1 Mittelglied, 2 Endglied mit Nagel; Länge 10 / 8 / 7, Breite 2,8
    def f(k):
        k.cull = False; k.ao = 1.8; L = (10., 8., 7.)[i]; w = (2.85, 2.7, 2.6)[i]; block(k, ((w, 3.4, -.5, 0), (w * (.97 if i < 2 else .8), 3.3 if i < 2 else 2.3, L + .3, 0)), 0, 15, 0, 41. + i * 7, .75, .36)
        k.blob(FELS[1], (0, 2.55, 0), (w * .53, 1.05, 1.2), 2, .06); moss(k, [((0, 3.5, .1), .6)])
        if i == 2: k.box(mix(FELS[1], 0xe8dcc0, .5), (0, 2.9, L * .72), (w * .62, .4, L * .5), (.06, 0, 0), b=.16); k.cyl(mix(FELS[1], 0xe8dcc0, .5), (0, 2.88, L * .97), w * .31, .38, 12)
        deko(k, w * .8, 1, L - (4 if i == 2 else 1), 4, .7)
    return f
def kgr_boulder(k):                                                      # Schwebender Brocken mit glühenden Rissen: hält die losgelöste Hand am Arm
    k.cull = False; k.ao = 0; V, F = [], []; n, m = 14, 10
    for j in range(m + 1):
        for i in range(n): b = (j / m - .5) * PI; a = i / n * TAU; p = Vector((math.cos(a) * math.cos(b), math.sin(b) * .8, math.sin(a) * math.cos(b))); V.append(tuple(p * (1.15 + rau(p.x * 3, p.y * 3, p.z * 3, 1.6) * .32)))
    F = [tuple(reversed(q)) for q in dreieck(gitter(n, m + 1, True), V)]; heiss = lambda p: kante(p.x * 3 + 5, p.y * 3, p.z * 3, 1.5) > .72; netz(k, V, F, lambda p, N: None if heiss(p) else farbe(p, N, .1, .3)); netz(k, V, F, lambda p, N: mix(GLUT, 0xff6a1e, k.R()) if heiss(p) else None, 'g')
# ---------- Zehen und Ohren ----------
def kgr_toe(k):                                                          # Zeh, 6,5 breit, zeigt nach +z, mit Nagel
    k.ao = 2.5; V = []; n, m = 20, 18
    for j in range(m + 1):
        b = j / m * PI; 
        for i in range(n): a = i / n * TAU; p = Vector((math.cos(a) * math.sin(b) * 3.2, math.sin(a) * math.sin(b) * 3.6 + 1.2, -math.cos(b) * 4.6)); d = rau(p.x, p.y, p.z, 2.4) * .3; V.append((p.x * (1 + d * .12), p.y + d, p.z * (1 + d * .1)))
    netz(k, V, [tuple(reversed(q)) for q in dreieck(gitter(n, m + 1, True), V)], lambda p, N: None if p.y < -.6 else farbe(p, N, max(0, kante(p.x, p.y, p.z, 3.) - .85) * 5, .5)); k.box(mix(FELS[1], 0xe8dcc0, .55), (0, 3.5, 2.4), (3.4, .7, 3.6), (.42, 0, 0), b=.3); busch(k, (-.6, 4.4, -1.6), .9); ranke(k, (2.4, 3.4, 1.4), 2., .8); [k.rock(pal(k, FELS), (k.R(-3.4, 3.4), -.2, k.R(2.5, 4.8)), k.R(.3, .8), 9) for _ in range(7)]
def kgr_ear(k):                                                          # Ohrmuschel, Öffnung nach +x
    k.ao = 2.5; P = [(math.sin(a) * 1.1 + .6, 1.4 + math.cos(a * .5) * .6, -math.cos(a) * 4.0) for a in [.2 + i / 9 * (PI * 1.25) for i in range(10)]]; wulst(k, P, lambda q: 1.35 - .45 * q, 12, 40, 1.3, 77., .45, 2.4); wulst(k, [(.3, 1., -2.), (1.1, 1.5, -.4), (.6, 1.2, 1.3)], lambda q: .85, 10, 18, 1.2, 81., .3, 2.); busch(k, (1., 2.6, -3.6), .8)
# ---------- Das Herz ----------
def kristall(k, p, r, h, lean=(0., 0.), c=(0xe8481c, 0xff7f30, 0xffb85c), n=6, m='g'):
    x, y, z = p; a0 = k.R(0, 1); R = [(r * .72, 0.), (r, h * .3), (r * .82, h * .68), (0, h)]; V = [(x + math.cos(a0 + i / n * TAU) * q + lean[0] * v, y + v, z + math.sin(a0 + i / n * TAU) * q + lean[1] * v) for q, v in R[:3] for i in range(n)] + [(x + lean[0] * h, y + h, z + lean[1] * h)]
    for j in range(2): [k.add([V[j * n + i], V[j * n + (i + 1) % n], V[(j + 1) * n + (i + 1) % n], V[(j + 1) * n + i]], [(0, 3, 2, 1)], mix(c[i % 2], c[1 + (i + j) % 2], k.R()), m, jit=.1) for i in range(n)]
    [k.add([V[2 * n + i], V[2 * n + (i + 1) % n], V[-1]], [(0, 2, 1)], mix(c[1], c[2], k.R()), m, jit=.08) for i in range(n)]
def kgr_crystal(k):                                                      # Der Kristall selbst: pulst im Spiel mit eigenem Stoff
    k.cull = False; k.ao = 0
    kristall(k, (0, .1, 0), 1.08, 6.4, (.03, -.02), (0xf0501e, 0xff8a34, 0xffc46a), 8); [kristall(k, (math.sin(a) * .85, .05, math.cos(a) * .85), .36 * s, 2.3 * s, (math.sin(a) * .34, math.cos(a) * .34)) for a, s in ((.4, 1.1), (1.5, .8), (2.4, 1.25), (3.5, .9), (4.4, 1.15), (5.5, .75))]
def pherz(k):                                                            # Herz des Riesen, 4,5 × 4,5, eroberbar: Kristall in steinernen Adern, Banner in Spielerfarbe
    k.ao = 1.5; [k.box(pal(k, FELS), (math.sin(a) * 1.72, -.1, math.cos(a) * 1.72), (.86, .24, .66), (0, a, 0), b=.04) for a in [i / 13 * TAU for i in range(13)]]; k.cyl(FELS[2], (0, -.1, 0), 1.5, .3, 16, .94); k.cyl(EMBER, (0, .19, 0), 1.05, .03, 16, m='g')
    [kristall(k, (math.sin(a) * 1.35, .02, math.cos(a) * 1.35), .16, .8, (math.sin(a) * .3, math.cos(a) * .3)) for a in (.9, 2.1, 3.9, 5.)]
    for i in range(7):                                                                               # steinerne Adern greifen um den Kristall
        a = i / 7 * TAU + .2; q = lambda r, y, da=0.: (math.sin(a + da) * r, y, math.cos(a + da) * r); k.tube(mix(FELS[2], FELS[0], k.R()), [q(1.95, -.1), q(1.7, .7, .05), q(1.36, 1.35, .14), q(1.02, 1.95, .26), q(.86, 2.5, .4)], [.27, .23, .18, .13, .06], 7); k.tube(GLUT, [q(1.98, .12), q(1.76, .74, .05), q(1.42, 1.38, .14), q(1.08, 1.96, .26)], [.07, .06, .05, .03], 4, 'g'); k.rock(pal(k, FELS), q(1.95, -.1, .3), k.R(.2, .34), 9)
    for s in (1, -1): standard(k, (s * 1.85, 0, 1.45), 2.5, .62, 1.15); k.rock(FELS[1], (s * 1.85, -.05, 1.45), .3, 10); fire(k, (s * .75, .1, 1.95), .7)
    moss(k, [((-1.8, .12, .5), .24), ((1.75, .12, -.6), .26), ((.3, .12, -1.9), .24)]); [tuft(k, (math.sin(a) * 2.1, 0, math.cos(a) * 2.1), 1.6) for a in (1.1, 1.9, 3.0, 4.3, 5.2)]
# ---------- Bauten der Hüter ----------
def kg_hut(k):                                                           # Hüterhaus, 4,5 × 3: halb in den Hang gebaut, Dach aus Grassoden
    k.ao = 1.; masonry(k, (0, -.2, -.1), 3.3, 1.25, 2.0, RUINE[0], 34); k.box(RUINE[2], (0, -.2, -.1), (3.42, .34, 2.12), b=.03)
    for s in (1, -1):
        with k.at((0, 1.04, -.1), 0): V = [(x, .86 - .02 - .8 * f + .07 * math.sin(x * 2.3 + f), s * 1.28 * f) for f in (0, .5, 1) for x in [-1.95 + i * .39 for i in range(11)]]; F = gitter(11, 3); F = F if s > 0 else [tuple(reversed(q)) for q in F]; netz(k, V, F, lambda p, N: mix(GRUEN[2], GRUEN[1], cl(.5 + nz(p.x, p.z, 0, .5)))); netz(k, [(x, y - .16, z) for x, y, z in V], [tuple(reversed(q)) for q in F], lambda p, N: 0x5d4630); [k.box(0x6b5236, (-1.95 + i * .39, 1.02 - 1.0 + -.02, s * 1.27), (.3, .15, .1), b=.02) for i in range(11)]
    for s in (1, -1): k.add([(s * 1.66, 1.0, -1.1), (s * 1.66, 1.0, .9), (s * 1.66, 1.8, -.1)], [(0, 2, 1), (0, 1, 2)], RUINE[3]); k.beam(DARK, (s * 1.9, 1.0, 1.25), (s * 1.9, 1.98, -.22), .1, .13, 0); k.beam(DARK, (s * 1.9, 1.0, -1.45), (s * 1.9, 1.98, .02), .1, .13, 0)
    door(k, (-.55, .0, .93), 0, .52, .84, 'plank', WOOD2); [k.box(RUINE[1], (-.55 + s * .36, 0, .93), (.15, .95, .2), b=.03) for s in (1, -1)]; k.box(RUINE[1], (-.55, .92, .93), (.95, .16, .24), b=.03); window(k, (.75, .4, .93), 0, .34, .32, True); chimney(k, (1.0, 1.2, -.5), .95, RUINE[2], .3, True); k.mark('smoke', (1.0, 2.4, -.5))
    [busch(k, (k.R(-1.6, .6), 1.6, k.R(-.5, .3)), .3) for _ in range(3)]; [k.box(WOOD, (1.75 + i * .0, .1 + j * .13, .3 + i * .16), (.7, .12, .13), b=.02) for i in range(3) for j in range(3 - i)]; barrel(k, (.15, 0, 1.15), 1.); crate(k, (1.35, 0, 1.15), .3, .3); rail(k, (-1.95, 1.3), (-1.05, 1.35)); [tuft(k, (k.R(-2.1, 2.1), 0, k.R(1., 1.4)), 1.3) for _ in range(7)]; ranke(k, (-1.4, 1.05, .98), .9, 0)
def kg_shrine(k):                                                        # Schrein der Hüter, 4,5 × 4,5: Steinkreis mit liegendem Riesenkopf im Kleinen, Glutschale
    k.ao = 1.2; [k.box(pal(k, RUINE), (x * .62 + k.R(-.02, .02), -.1, z * .62), (.6, .2, .6), (k.R(-.03, .03), k.R(-.04, .04), k.R(-.03, .03)), b=.03) for x in range(-3, 4) for z in range(-3, 4) if hy(x, z) < 3.5 and k.R() > .1]
    for i in range(7):
        a = (i + .5) / 7 * TAU * .86 + .45 + .3; h = 2.3 + .5 * math.sin(i * 2.1); brk = i == 4; h = .9 if brk else h; x, z = math.sin(a) * 1.75, math.cos(a) * 1.75
        with k.at((x, 0, z), a, 1, 0, k.R(-.05, .05)): k.box(pal(k, RUINE), (0, -.3, 0), (.62, h + .3, .42), b=.07); brk or k.box(RUINE[1], (0, h - .02, 0), (.78, .24, .56), b=.05); [k.box(GLUT, (0, .6 + j * .36, -.215), (.1 + .16 * (j % 2), .2, .03), (0, 0, .5 * (-1) ** j), b=0, m='g') for j in range(2 if brk else 4)]; moss(k, [((0, h + (.0 if brk else .22), .05), .24)]); brk or ranke(k, (.15, h, .24), h * .6, 0)
    k.rock(RUINE[2], (.9, -.1, .8), (.5, .35, .4), 10); k.box(RUINE[0], (-1.1, .02, 1.3), (1.2, .4, .5), (.05, .5, .06), b=.06)
    with k.at((0, .1, 0)): k.cyl(RUINE[2], (0, 0, 0), .85, .3, 12, .92); k.cyl(RUINE[1], (0, .28, 0), .55, .5, 10, .8); k.cyl(RUINE[0], (0, .76, 0), .5, .26, 12, 1.35); k.cyl(EMBER, (0, 1.0, 0), .58, .03, 12, m='g'); [kristall(k, (math.sin(a) * .2, .98, math.cos(a) * .2), .1, .5 + .2 * (j % 2), (math.sin(a) * .3, math.cos(a) * .3)) for j, a in enumerate((.3, 1.7, 3., 4.4, 5.6))]; k.mark('fire', (0, 1.05, 0))
    [k.cyl(0xf0e6c8, (math.sin(a) * .98, .1, math.cos(a) * .98), .05, .16, 6) for a in (.2, 1.1, 2., 3.3, 4.6, 5.5)]; [k.ball(GLOW, (math.sin(a) * .98, .29, math.cos(a) * .98), .035, 0, m='g') for a in (.2, 1.1, 2., 3.3, 4.6, 5.5)]; [tuft(k, (math.sin(a) * 2.1, 0, math.cos(a) * 2.1), 1.5) for a in (.2, 1.2, 2.6, 3.9, 5.1)]
def kg_stones(k):                                                        # Steinmänner und Gebetsbänder, 3 × 3
    k.ao = .9
    for x, z, s in ((-.75, -.4, 1.15), (.7, -.65, .85), (.35, .75, 1.)):
        y = -.05
        for j in range(6): r = (.52 - j * .073) * s; h = (.3 - j * .028) * s; k.rock(pal(k, RUINE), (x + k.R(-.05, .05), y, z + k.R(-.05, .05)), (r, h, r * .9), 14); y += h * 1.02
        moss(k, [((x, .3, z + .4 * s), .16)])
    a, b = Vector((-.75, 1.72, -.4)), Vector((.7, 1.25, -.65)); P = [a.lerp(b, i / 10) - Vector((0, .34 * math.sin(i / 10 * PI), 0)) for i in range(11)]; k.tube(ROPE, P, .014, 4); [k.tri((0xc8503a, 0xe9dcb8, 0x4f8a8a, 0xd9a53c)[i % 4], [tuple(P[i] + Vector((-.06, 0, .01))), tuple(P[i] + Vector((.06, 0, .01))), tuple(P[i] + Vector((.02, -.26, .05)))]) for i in range(1, 10)]
    [k.rock(pal(k, FELS), (k.R(-1.3, 1.3), -.06, k.R(-1.3, 1.3)), k.R(.1, .24), 8) for _ in range(9)]; [tuft(k, (k.R(-1.3, 1.3), 0, k.R(-1.3, 1.3)), 1.4) for _ in range(8)]
def kg_tower(k):                                                         # Halb verfallener Wachturm mit Signalschale, 3 × 3
    k.ao = 1.3; from karten3 import rund, fenster; t = lambda a: 3.7 - 1.3 * max(0, math.cos(a - 2.2)); rund(k, 1.14, 3.8, RUINE, -.15, t, .3, .48, .1, .16); k.cyl(tint(RUINE[2], .72), (0, -.2, 0), .98, 2.7, 14, .9); k.cyl(tint(RUINE[2], .85), (0, -.2, 0), 1.3, .4, 14, .95); fenster(k, (0, .1, 1.16), .5, .95, 0, 0x1d1815, RUINE[1])
    [slit(k, (math.sin(a) * 1.07, 1.7, math.cos(a) * 1.07), a, .42) for a in (1.4, 4.2, 5.4)]; k.cyl(WOOD, (0, 2.5, 0), .88, .1, 12); [k.beam(DARK, (math.sin(a) * .75, 2.55, math.cos(a) * .75), (math.sin(a) * .22, 3.25, math.cos(a) * .22), .08, .08, 0) for a in (.5, 2.6, 4.7)]; k.cyl(IRON, (0, 3.2, 0), .26, .22, 10, 1.5); k.cyl(EMBER, (0, 3.4, 0), .33, .03, 10, m='g'); k.mark('fire', (0, 3.45, 0)); [ranke(k, (math.sin(a) * 1.18, 2.6, math.cos(a) * 1.18), 1.7, a) for a in (.9, 3.2, 5.)]
    for _ in range(12): a = k.R(1.3, 3.1); k.box(pal(k, RUINE), (math.sin(a) * k.R(1.25, 1.5), -.05, math.cos(a) * k.R(1.25, 1.5)), (k.R(.2, .4), .2, k.R(.18, .3)), (k.R(-.3, .3), k.R(0, 3), k.R(-.3, .3)), b=.03)
    moss(k, [((-.7, 2.95, .85), .2), ((.9, .1, .9), .22)]); [tuft(k, (math.sin(a) * 1.4, 0, math.cos(a) * 1.4), 1.5) for a in (.6, 1.8, 3.4, 4.6, 5.6)]
def kg_totem(k):                                                         # Kleiner Riese aus Stein, 1,5 × 1,5: sitzt mit offenen Augen Wache
    k.ao = .7; k.box(RUINE[2], (0, -.1, 0), (1.15, .28, 1.0), b=.05); k.box(RUINE[0], (0, .16, -.05), (.72, .62, .5), b=.12); k.box(RUINE[1], (0, .74, 0), (.56, .52, .5), b=.1); k.box(RUINE[2], (0, 1.04, .22), (.5, .1, .14), b=.03); k.box(RUINE[1], (0, .86, .27), (.11, .22, .12), b=.03); k.box(0x3a2f24, (0, .81, .255), (.26, .04, .02), b=0); [k.ball(GLOW, (s * .13, .98, .255), .045, 0, m='g') for s in (1, -1)]; [(k.box(RUINE[3], (s * .44, .22, .08), (.2, .5, .3), (-.25, 0, s * .1), b=.05), k.box(RUINE[0], (s * .22, .14, .36), (.24, .22, .42), b=.05), k.box(RUINE[1], (s * .3, .8, 0), (.08, .2, .2), b=.02)) for s in (1, -1)]
    moss(k, [((0, 1.27, -.03), .24), ((-.38, .72, .02), .13)]); [k.cyl(0xf0e6c8, (x, .18, .44), .035, .1, 6) for x in (-.42, .44)]; [k.blob(mix(0xe0c040, 0xd8703a, k.R()), (k.R(-.3, .3), .2, .5), (.04, .04, .04), 0) for _ in range(5)]; [tuft(k, (math.sin(a) * .68, 0, math.cos(a) * .68), 1.2) for a in (.8, 2.4, 3.8, 5.3)]
Y = -.045; ALL = {'kgr_face': kgr_face, 'kgr_lid': kgr_lid, 'kgr_eye': kgr_eye, 'kgr_rib0': rippe(-.074, ((.052, -.074), (.087, -.086), (.128, -.080), (.168, -.052)), 1.), 'kgr_rib1': rippe(0., ((.088, .002), (.123, -.012), (.140, -.006), (.168, .022)), 2.), 'kgr_rib2': rippe(.074, ((.052, .074), (.087, .062), (.112, .068), (.136, .086)), 3.), 'kgr_belt': kgr_belt, 'kgr_wrist': kgr_wrist, 'kgr_palm': kgr_palm, 'kgr_fing0': kgr_fing(0), 'kgr_fing1': kgr_fing(1), 'kgr_fing2': kgr_fing(2), 'kgr_boulder': kgr_boulder, 'kgr_toe': kgr_toe, 'kgr_ear': kgr_ear, 'kgr_crystal': kgr_crystal, 'kg_hut': kg_hut, 'kg_shrine': kg_shrine, 'kg_stones': kg_stones, 'kg_tower': kg_tower, 'kg_totem': kg_totem, 'pherz': pherz}
