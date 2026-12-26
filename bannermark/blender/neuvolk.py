# Gemeinsame Bausteine der Völker ab 23: späte Truppen in der Tracht des Volkes (Gardist, Repetierschütze, Kürassier) und Anbauten der Kaiser- und Dampfzeit.
# Das Volk liefert nur noch seine eigenen Formen: Gardehut, Laterne, Schlot, Werkstatt, Türme, Leinenschmuck.
from tracht import *
import spaet as SP
from late import BRASS
from schlank import schlank
class SpaetN(SP.Spaet):
    """Wie spaet.Spaet, Gardehut, Panzerfarbe und Riemen kommen vom Volk"""
    def __init__(s, v, u, garde, blank, riemen): super().__init__(v, u); s.g = garde; s.b = blank; s.ri = riemen
    def __call__(s, feld, r, k, *a):
        alt = SP.GARDE, SP.BLANK, SP.RIEMEN; SP.GARDE, SP.BLANK, SP.RIEMEN = {s.nr: s.g}, {s.nr: s.b}, {s.nr: s.ri}
        try: return SP.Spaet.__call__(s, feld, r, k, *a)
        finally: SP.GARDE, SP.BLANK, SP.RIEMEN = alt
def spaete(v, garde, blank=STL, riemen=CREAM, G=None):
    """u_guard, u_rep, u_cuir. G = globals() des Volkes: Figuren in Sparbauweise"""
    class Nur(SpaetN):
        def __init__(s, v_, **feld): SpaetN.__init__(s, v_.v, v_.u, garde, blank, riemen)
    def eine(u):
        q = SpaetN(v, u, garde, blank, riemen); return figur(q, SP.BASIS[u][0])
    return {f'u_{u}_f{v.nr}': U(sparsam(eine(u), G)) for u in SP.BASIS}
def sparsam(f, G):
    """Baut die Figur f mit den Teilen aus schlank.py (weniger Dreiecke, gleiches Bild); G = globals() der Tracht oder eine Liste davon"""
    import schlank as SL, tracht as TR
    def g(k):
        neu = [(D, {n: q for n, q in SL.LEICHT.items() if n in D}) for D in (G if isinstance(G, list) else [G] if G else [])] + [(TR.__dict__, dict(arm=SL.arm_s, rlegs=SL.rlegs_s))]; alt = [(D, {n: D[n] for n in L}) for D, L in neu]
        try:
            for D, L in neu: D.update(L)
            return f(k)
        finally:
            for D, L in alt: D.update(L)
    return g
# ====================================================================== Anbauten
def anbau(f, M, eig, turm, plan, licht, esse, werk, h4=None, k4h=None, ohne_dach=(), gauben=False):
    """ALL der Gruppe l<f>. M = Modul mit den Grundmodellen. eig = Farben wie annex.ART. plan = Plätze am Haupthaus wie annex_imm.PLAN.
    licht(k, p, s) · esse(k, p, h, r, rauch, n) · werk(k, w, d, h) steht im Ursprung · turm(k, p) · h4/k4h(k, B) = zusätzlicher Schmuck an Haupthaus und Wohnhaus.
    ohne_dach = Modelle ohne aufgesetzte Laternenkuppel und Glasdach (haben schon eine Kuppel)"""
    import annex as AN, annex_imm as AI
    from annex import hang, GOLD
    AI.EIG[f] = eig; AI.TURM[f] = turm; AI.PLAN[f] = plan; AN.MODS.update(M.ALL)
    L, E, W = AI.licht2, AI.esse2, AI.werk2
    def licht_(k, g, p, s=1.): licht(k, p, s) if g == f else L(k, g, p, s)
    def esse_(k, p, h, g, r=.16, rauch=True, n=9): esse(k, p, h, r, rauch, n) if g == f else E(k, p, h, g, r, rauch, n)
    def werk_(k, p, g, w=1.1, d=.9, h=.85, ry=0):
        if g != f: return W(k, p, g, w, d, h, ry)
        with k.at(p, ry): werk(k, w, d, h)
    def haupt4(k, B, g):
        P = plan; x, z = P['turm']; [turm(k, (q * x, 0, z)) for q in (1, -1)]; [licht(k, (q * x, 0, z), 1.) for x, z in P['licht'] for q in (1, -1)]; x, z = P['wimpel']
        [(k.rod(eig['m'], (q * x, 0, z), (q * x, 1.75, z), .035, 5), k.ball(GOLD, (q * x, 1.8, z), .06, 0)) for q in (1, -1)]; AN.wimpel(k, (-x, 1.7, z), (x, 1.7, z), 13, .3); x, y, z = B.peak(); AN.spitze(k, (x, y - .05, z), .9); h4 and h4(k, B)
    def haupt5(k, B, g): AI.h5(k, B, g)
    def haus4(k, B, g):
        w = B.w; [licht(k, (x, 0, z), .8) for x, z in AN.ecken(B, 1)]; x, y, z = B.peak(); AN.spitze(k, (x, y - .04, z), .7); P = [(s * w * .5, w * .9) for s in (1, -1)]
        if k4h: k4h(k, B)
        elif all(AN.frei(B, *q, .08) for q in P): [k.rod(eig['m'], (q[0], 0, q[1]), (q[0], 1.15, q[1]), .025, 5) for q in P]; AN.wimpel(k, (P[0][0], 1.1, P[0][1]), (P[1][0], 1.1, P[1][1]), 6, .12)
    def mach(fn, n, *a):
        innen = AI.mach2(fn, n, *a)
        def g(k):
            alt = AI.licht2, AI.esse2, AI.werk2, AN.kuppel, AN.glasdach, AN.gaube; AI.licht2, AI.esse2, AI.werk2 = licht_, esse_, werk_
            if n in ohne_dach: AN.kuppel = AN.glasdach = lambda *a, **w: None
            if not gauben: AN.gaube = lambda *a, **w: None
            try: innen(k)
            finally: AI.licht2, AI.esse2, AI.werk2, AN.kuppel, AN.glasdach, AN.gaube = alt
        return g
    A = {f'l4_hall_2_{f}': mach(haupt4, f'hall_2_{f}', f), f'l5_hall_2_{f}': mach(haupt5, f'hall_2_{f}', f)}
    for n in [f'fhome_{f}_{l}{v}' for l in (0, 1, 2) for v in ('', '_b', '_c')]: A[f'l4_{n}'] = mach(haus4, n, f); A[f'l5_{n}'] = mach(AN.k5, n, f, 'haus')
    for q, art in AN.SMALL:
        n = f'n{f}_{q}'
        if n in AN.MODS: A[f'l4_{n}'] = mach(AN.k4, n, f, art); A[f'l5_{n}'] = mach(AN.k5, n, f, art)
    return A
