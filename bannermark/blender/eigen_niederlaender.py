# Eigene Truppen und Spezialeinheiten von Volk 42 Niederländer, Gruppe v42, nach dem Muster von eigen_preussen.py: xbow Doelenschütze · musk Musketier der Kompanie · guard Leibgardist mit Partisanenhut ·
# skirm Roerjäger aus dem Polder · gren Grenadier der Belagerungstruppe · cuir Kürassier der Staatischen Reiterei · u_sp42a Wassergeuse mit Enterbeil · u_sp42b Schwarzer Reiter mit Radschlosspistole
from eigen import *
import volk_niederlaender as M42
from volk_niederlaender import *
from volk_niederlaender import V42 as v, G42, G31
ALL = {}
def n42(einheit, rolle, von=None, bau=figur, **feld): ALL[f'u_{einheit}_v42'] = U(sparsam(bau(Neu(v, von, **feld), rolle), [G42, G31, globals()]))
n42('xbow', 'xbow', None, rumpf=lambda k: (doublet(k, T, 1.03, .085, LE, None, False), harnisch(k, STA2, 1.04, False, False, None), koecher27(k, 2)), kopf=lambda k: hut42(k, FI2, T, (), .145, .08, lang=False), arm=a_(T, zier=stulpe(WE)), bein=PL(CR, WE, 1.15))
n42('musk', 'musk', None, rumpf=lambda k: (doublet(k, T, 1.04, .08, LE, WE), schaerpe(k, OR, 1, 1.04, .04), bandelier(k, -1, 1.06, 4, LE, 0x4f7f8c)), kopf=lambda k: hut42(k, FI, OR, (T,), .175, .095, 0x6a4228, .045), arm=a_(T, None, 1.04, stulpe(WE, 1.18)), bein=PL(0x54606e, WE, 1.22), gewehr=dict(L=.84, r=.0175, stock=EI, lunte=True, metal=STA2), flinte=gabelmuskete)
n42('guard', 'musk', None, rumpf=lambda k: (doublet(k, T, 1.07, .075, GO, GO, True, GO), strap(k, 1, OR, .054, o=.004, f=1.07), rapier(k)), arm=a_(T, WE, 1.06, beide(schlitzaermel(OR, 1.06), stulpe(WE, 1.2))), kopf=lambda k: g42(k), bein=PL(T, WE, 1.28), gewehr=dict(L=.8, r=.016, stock=0x5a2f1e, bay=True), ruecken=NIX)
n42('skirm', 'skirm', None, rumpf=lambda k: (doublet(k, T, 1.01, .11, LE, None, False), kragen(k, 0x5a6a44, .135, .35, .445, 8), horn_(k)), arm=a_(T, zier=stulpe(0x5a6a44, 1.15)), kopf=lambda k: muetze42(k, 0x5a4636, 0x8fae58, 0x6a4228, .045), bein=PL(0x5a6a44, LE, 1.12, LE), ruecken=lambda k: (deckenrolle(k, CR), k.blob(0x4f7f5a, (-.12, .15, -.07), (.03, .07, .035), 0, 0)), gewehr=dict(L=.74, r=.0165, stock=EI, metal=STA2))
n42('gren', 'gren', None, rumpf=lambda k: (doublet(k, T, 1.08, .08, LE, None, False), harnisch(k, SWA, 1.09, False, False, None), strap(k, 1, OR, .036, o=.034, f=1.03), tasche(k, LE, -1)), kopf=lambda k: morion42(k, SWA, T, None, GO), arm=a_(T, LE, 1.07, stulpe(WE, 1.18)), bein=PL(T, 0xe9ddc2, 1.26), ruecken=lambda k: ruecklast(k, LE, (.14, .12, .06), .25))
n42('cuir', 'knight', {'*': 'knight'}, rumpf=lambda k: (schoesse(k, T, 1.08, .1, WE), wams(k, T, None, T, 1.04, LE), harnisch(k, STA2, 1.1, False, True, None), kragen42(k, .125, .385), schaerpe(k, OR, 1, 1.05, .05, .03)), kopf=lambda k: sturmhelm42(k, STA2, (T, WE), True, GO), arm=a_(T, LE, 1.05, stulpe(STA, 1.2)), schild=NIX, lanze=lambda k, H: pallasch(k, H, .5), ruecken=NIX, ross=lambda k: ross42_(k, 0x7a4a2c, 0x15100e, True), sitz=(T, LE))
# ---------- Spezialeinheiten ----------
def halbmond(k, y=.615, z=.088, s=.036, c=WE):
    """Geusenabzeichen: Halbmond vorn am Hut"""
    n = 6; A = [-math.pi * .5 + (i / (n - 1) - .5) * math.pi * 1.35 for i in range(n)]; P = [(math.cos(a) * s, y + math.sin(a) * s, z) for a in A] + [(math.cos(a) * s * .72, y + s * .34 + math.sin(a) * s * .74, z + .002) for a in A]; two(k, P, [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], c)
def geusenhut(k): kopf42(k, 0x8a4a26, .075, True); krempe(k, .562, .165, FI2, T, .07, .092, None, 10, .012); halbmond(k, .6, .1)
def tauwerk(k): k.tube(ROPE, [(math.sin(a) * .075, .3 + math.cos(a) * .085, -.115) for a in [i / 7 * TAU for i in range(8)]], .017, 4)
def geusenwams(k):
    """Kurze Seemannsjacke in Spielerfarbe, offenes Hemd, breiter Gürtel mit Dolch, geteerte Weste"""
    wams(k, T, None, T, 1.05, LE); schoesse(k, T, 1.04, .12); k.add([(-.03, .405, .078), (.03, .405, .078), (.012, .27, .094), (-.012, .27, .094)], [(3, 2, 1, 0)], WE, jit=0); lat(k, [(.128, .38), (.12, .41), (.072, .458)], OR, 8, s=(1, 1, .86), cap=False); two(k, [(-.03, .4, .09), (.03, .4, .09), (.03, .32, .1), (0, .29, .102), (-.02, .32, .1)], [(0, 1, 2, 3, 4)], OR); k.box(GO, (0, .238, .088), (.045, .036, .012), b=0); dolch(k, 1)
def enterbeil(k, H): axt(k, H, .4, KL, EI, .5, 1.25, False, T)
n42('sp42a', 'sword', None, klinge=enterbeil, schild=lambda k, p, ry: rund(k, p, -.3, .088, (STA2, STA), T, GO, 9, .034, 1.14), rumpf=geusenwams, kopf=geusenhut, arm=a_(T, None, 1.06, stulpe(WE, 1.05, .3, .62)), bein=PL(WE, H42, 1.32, SW), ruecken=tauwerk)
def schwarzharnisch(k):
    """Geschwärzter Harnisch über Schößen in Spielerfarbe, breite Schärpe in Spielerfarbe, weißer Kragen"""
    schoesse(k, T, 1.1, .09, WE); wams(k, SWA, None, SWA, 1.04, LE); harnisch(k, SWA, 1.1, False, True, None); schaerpe(k, T, 1, 1.08, .066, .028); kragen42(k, .124, .388)
def reiterpistole(k, p, L=.36, r=.017, **kw):
    """Lange Radschlosspistole mit Kugelknauf"""
    with k.at(p): k.rod(0x4a2f1e, (0, .008, -.02), (0, .012, L * .72), .02, 5); k.rod(STA, (0, .026, -.01), (0, .026, L), r, 6, .85); k.rod(0x4a2f1e, (0, .008, -.01), (0, -.05, -.1), .017, 5, 1.2); k.ball(GO, (0, -.062, -.115), .027, 0); k.cyl(GO, (.02, .014, .035), .026, .012, 7, 1, (0, 0, math.pi / 2)); k.rod(STA2, (.026, .03, .02), (.026, .058, .05), .007, 3); k.add([(-.012, .027, L + .001), (.012, .027, L + .001), (.012, .038, L + .001), (-.012, .038, L + .001)], [(0, 1, 2, 3)], 0x15110e, jit=0)
def rappe(k): h = ross42_(k, 0x24222a, 0x121014, True, sock=0xe9e2d4); [(k.rod(LE, (s * .15, .5, .2), (s * .165, .36, .27), .03, 5, .8), k.ball(GO, (s * .148, .535, .185), .026, 0)) for s in (1, -1)]; return h
n42('sp42b', 'drag', None, rumpf=schwarzharnisch, kopf=lambda k: sturmhelm42(k, SWA2, (T, WE, T), True, T), arm=a_(SWA, LE, 1.05, stulpe(T, 1.12)), gewehr=dict(L=.4, r=.018), flinte=reiterpistole, ross=rappe, sitz=(SWA, SW))
