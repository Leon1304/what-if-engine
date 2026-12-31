# Eigene Truppen für Volk 30 Spanier (u_<einheit>_v30, Gruppe v30): xbow Ballestero im Halbharnisch · musk Musketier des Tercios mit Gabelstock · guard Königliche Garde in Gelb und Rot ·
# skirm Miquelet · gren Granadero · cuir Herreruelo im schwarzen Harnisch · u_sp30a Jinete: leichter Speerwurfreiter mit Adarga · u_sp30b Tercio-Arkebusier mit Lunte und Zwölf Aposteln
from eigen import *
import volk_spanier as M30
from volk_spanier import V30 as v, G30, WEIS, KREM, SCHW, BUR, GEL, OCK, KOB, OLI, EIS, EIS2, EIS3, LED, HOL, GRA, BRA, KL, wams, harnisch, jubon, coselete, krause, pluder, puff, beide, morion, sturmhaube, capacete, hut30, birrete, kopftuch, barretina, montera, koecher27, dolch, apostel, schaerpe, schaerpe30, ausschnitt, adarga, wurfspeer, ross30, degen_seite, kopf30, federn
from neuvolk import sparsam
ALL = {}
def n30(einheit, rolle, von=None, bau=figur, **feld): ALL[f'u_{einheit}_v30'] = U(sparsam(bau(Neu(v, von, **feld), rolle), [G30, globals()]))
def gabel(k): k.rod(HOL, (-.12, .04, -.1), (-.09, .5, -.13), .011, 4); k.tube(EIS2, [(-.125, .56, -.13), (-.09, .5, -.13), (-.055, .56, -.13)], .008, 3)
n30('xbow', 'xbow', None, rumpf=lambda k: (wams(k, T, None, BUR, 1.04), harnisch(k, EIS, 1.03, False, False, None), koecher27(k, 2)), kopf=lambda k: capacete(k, EIS, BUR), arm=a_(BUR), bein=lambda k: pluder(k, T, None, WEIS, LED, 1.04))
n30('musk', 'musk', None, rumpf=lambda k: (jubon(k, T, None, 1.05, SCHW, True, 2, OCK), apostel(k, 5)), arm=a_(OCK, None, 1.04, puff(T, OCK, 1.1)), kopf=lambda k: hut30(k, SCHW, T, (BUR, WEIS), .172, .06), bein=lambda k: pluder(k, OCK, None, T, SCHW, 1.08), ruecken=gabel, gewehr=dict(L=.86, r=.0165, lunte=True, stock=HOL))
def streif30(k, c=GEL):
    """Senkrechte Streifen der Garde auf Rumpf und Schoß"""
    for i in range(6): a = i / 6 * TAU; q = lambda d, r, y: (math.sin(a + d) * r * 1.05, y, math.cos(a + d) * r * .84); k.add([q(-.18, .1, .25), q(.18, .1, .25), q(.16, .102, .415), q(-.16, .102, .415)], [(0, 1, 2, 3)], c, mt(c), jit=0); k.add([q(-.17, .131, .16), q(.17, .131, .16), q(.17, .103, .228), q(-.17, .103, .228)], [(0, 1, 2, 3)], c, mt(c), jit=0)
n30('guard', 'musk', None, rumpf=lambda k: (wams(k, T, None, T, 1.05, BUR), streif30(k), krause(k)), arm=a_(T, None, 1.05, puff(GEL, BUR, 1.15)), kopf=lambda k: morion(k, EIS, BUR, (BUR, GEL), GEL, 0), bein=lambda k: pluder(k, T, GEL, BUR, SCHW, 1.1), ruecken=NIX, gewehr=dict(L=.78, r=.014, stock=0x5a3524, bay=True))
n30('skirm', 'skirm', None, rumpf=lambda k: (wams(k, KOB, None, OCK, 1.03, T), ausschnitt(k), strap(k, 1, LED, .024), horn_(k)), arm=a_(WEIS, zier=stulpe(T)), kopf=lambda k: barretina(k, T), bein=lambda k: hose(k, OCK, LED, 1.02, WEIS), ruecken=lambda k: deckenrolle(k, BUR))
n30('gren', 'gren', None, rumpf=lambda k: (wams(k, T, None, OCK, 1.06, LED), harnisch(k, EIS2, 1.05, False, True, None), tasche(k, LED, -1), tasche(k, LED, 1), schuerze(k, LED, .12, .13, .11, .118)), kopf=lambda k: sturmhaube(k, EIS, BUR, (WEIS,)), arm=a_(T, None, 1.07, stulpe(LED, 1.1)), bein=lambda k: pluder(k, OCK, T, BUR, LED, 1.06))
n30('cuir', 'knight', {'*': 'knight'}, rumpf=lambda k: (wams(k, BUR, None, T, 1.05), coselete(k, EIS3, 1.1, GEL, False), schaerpe(k, T, 1.1)), kopf=lambda k: (sturmhaube(k, EIS3, GEL, (T, BUR)), k.box(EIS3, (0, .47, .062), (.1, .05, .05), b=0)), arm=a_(EIS3, None, 1.05, stulpe(GEL)), schild=NIX, lanze=lambda k, H: M30.ropera(k, H, .44), ruecken=lambda k: cape(k, T, 't', .24, .12, flare=1.4), ross=lambda k: (ross30(k, 0x2b2422, 0x14100e, True, WEIS), rossstirn(k, EIS3, T))[0])
# ---------- Spezialeinheiten ----------
def jinrumpf(k):
    """Ärmelloses Kettenhemd unter kurzer Weste, Schärpe, Ersatzspeere am Rücken"""
    wams(k, T, None, WEIS, 1.03, BUR); ausschnitt(k); schaerpe30(k, BUR); [(k.rod(HOL, (-.07 + i * .05, .16, -.14), (.05 + i * .05, .82, -.17), .009, 4), k.cone(KL, (.05 + i * .05, .82, -.17), .02, .09, 4)) for i in range(2)]
def ross_jin(k):
    """Kleiner Andalusier: Apfelschimmel, langer Schweif, Quasten statt schwerer Decke"""
    pferd(k, 0xcfc8bd, 0xf4efe4, maehne='voll', dick=.96); decke(k, SATTEL, .37, T, GEL, None); zaum(k, BUR, GEL); gurt(k, BUR, T); return SY
n30('sp30a', 'rider', None, rumpf=jinrumpf, kopf=lambda k: (kopftuch(k, T), lat(k, [(.1, .565), (.102, .592)], WEIS, 8, cap=False)), arm=a_(WEIS, None, 1.02, stulpe(LED, 1.06)), speer=lambda k, H: wurfspeer(k, H, .98), schild=lambda k, p, ry: adarga(k, p, ry, WEIS, 1.12), ross=ross_jin, sitz=(BUR, LED))
n30('sp30b', 'musk', None, rumpf=lambda k: (jubon(k, T, None, 1.05, LED, False, 2, BUR), harnisch(k, EIS, 1.04, False, True, None), apostel(k, 6), krause(k)), arm=a_(BUR, None, 1.05, puff(T, WEIS, 1.12)), kopf=lambda k: morion(k, EIS, T, (T, WEIS), GEL), bein=lambda k: pluder(k, T, WEIS, BUR, SCHW, 1.1), ruecken=NIX, gewehr=dict(L=.66, r=.0195, lunte=True, stock=HOL, metal=EIS3))
