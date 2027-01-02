# Neuer Bildstil: Truppen der Hunnen (Volk 39). Zottige Felle über groben Kitteln, hohe Filzspitzhüte mit Goldreif, geflochtene Zöpfe und Nackenschöpfe, Langschwerter und lange ungleiche Bogen, Goldplättchen; verbündete Goten, Gepiden und Alanen mit eigener Tracht
#   Blender -b --factory-startup --python bannermark/blender/stilf_39.py      danach: node bannermark/tools/pack.mjs st39 sh39      Ansehen: … -- bild.png [fern] [musk …]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilf_15 import rad_f, ochse_f
import stilkit as _K
def _fest(alt):
    """Beim Kürzen der Fernfassung bleiben Unterarme stehen, sonst schwebt die Hand"""
    def f(k, *a, **kw):
        if getattr(k, '_grob', 0): return alt(k, *a, **kw)
        with wichtig(k): return alt(k, *a, **kw)
    return f
_K.arm = _fest(_K.arm)
stange = _K.stange = _fest(_K.stange); axt = _K.axt = _fest(_K.axt)      # Spitzen und Schneiden ebenso
def klinge(k, H, *a, **kw):
    """Schwert, dessen Griff auch in der Fernfassung stehen bleibt"""
    with wichtig(k): schwert(k, H, *a, **kw)
S.GOLD = M_GOLD; S.GRENZE[False] = (1480, 2180); S.GRENZE[True] = (7900, 11200)
LEDER, LEDER2, GROB, GROB2, BLUT, HAUTF, HAUTF2, KNOCHEN, HOSE = 0x8a5a38, 0x66432c, 0xb99b6c, 0x9a7d54, 0x9c3229, 0xb98a5c, 0x8f6140, 0xe9dcc0, 0x6a5440
H1, H2 = HAUT_OLIV, HAUT2
def spitzhut(k, c=T, pelz=FELL_BRAUN, h=.24, gold=True, neig=.05):
    """Hoher weicher Filzhut, Spitze fällt nach hinten, Goldreif und Ohrenklappen"""
    with im_kopf(k), wichtig(k):
        rohr(k, c, [(0, .11, -.004, .096, .099), (0, .155, -.002, .091, .094), (0, .155 + h * .32, -.014, .07, .074), (0, .155 + h * .55, -.045 - neig * .6, .038, .038), (0, .155 + h * .5, -.085 - neig, .012, .012)], q(18, 10), q(2, 1), mt(c), (.85, 1.1), up=(0, 0, 1))
        gold and dreh(k, M_GOLD, [(.097, .142), (.101, .15), (.095, .164)], q(18, 10), s=(1, 1, 1.03))
        n = q(18, 10); pelz and rohr(k, pelz, [(math.sin(a) * .092, .125 - .03 * max(0, -math.cos(a)), math.cos(a) * .095, .016, .022) for a in [i / n * TAU for i in range(n + 1)]], q(7, 5), 1, mt(pelz), up=(0, 1, 0), ends=(False, False), fold=lambda t, h_: 1 + .1 * math.cos(h_ * 4 + t * 60))
        [platte(k, pelz or c, [(-.022, .03), (.022, .03), (.014, -.055), (-.014, -.055)], .012, (e * .086, .09, -.006), (0, e * PI / 2, 0), m=mt(pelz or c)) for e in (1, -1)]
def bundhelm(k, c=STAHL, schweif=0x2c241f, schale=FELL_GRAU):
    """Spangenhelm mit Goldbändern, Wangenklappen und Pelznacken"""
    with im_kopf(k), wichtig(k):
        haube(k, [c, tint(c, 1.1), c, c], [(.093, .115), (.094, .14), (.078, .19), (.04, .235), (0, .25)], .03); dreh(k, M_GOLD, [(.096, .112), (.101, .118), (.096, .132)], q(18, 10), s=(1, 1, 1.03)); [rohr(k, M_GOLD, [(math.sin(a) * r, y, math.cos(a) * r * 1.03, .009, .005) for r, y in ((.096, .135), (.083, .188), (.045, .236), (.005, .255))], 5, 1) for a in [i / 4 * TAU for i in range(4)]]; kugel(k, M_GOLD, (0, .258, 0), .017, 8)
        [platte(k, c, [(-.022, .03), (.022, .03), (.018, -.04), (-.004, -.055)], .008, (e * .083, .08, .012), (0, e * PI / 2 - e * .2, 0)) for e in (1, -1)]; schweif is not None and rohr(k, schweif, [(0, .26, 0, .012, .012), (0, .3, -.03, .024, .022), (0, .25, -.1, .026, .022), (0, .16, -.13, .008, .008)], q(8, 5), q(2, 1), mt(schweif))
    schale is not None and rohr_kragen(k, schale)
def rohr_kragen(k, c): n = q(16, 9); rohr(k, c, [(math.sin(a) * .1, .5 - .006 * math.cos(a), math.cos(a) * .078 - .004, .03, .028) for a in [i / n * TAU for i in range(n + 1)]], q(8, 5), 1, mt(c), up=(0, 1, 0), ends=(False, False), fold=lambda t, h: 1 + .14 * math.cos(h * 4 + t * 50))
def fellrock(k, c=FELL_BRAUN, y=.17, w=.142):
    """Zottiger Fellschurz über dem Kittel"""
    rohr(k, c, [(0, .31, 0, .112, .092), (0, .24, 0, .128, .106), (0, y, 0, w, w * .86)], q(22, 10), q(2, 1), mt(c), (1.1, .8), fold=lambda t, h: 1 + (.03 + .1 * t) * math.cos(h * 9 + t * 4))
def kittel(k, c=GROB, l=.13, saum=T): hemd(k, c, 1.06, 1.08); schoss(k, c, l, .143, .29, 8, .05, saum)
def plaettchen(k, n=5, y=.44):
    """Aufgenähte Goldplättchen quer über der Brust"""
    with wichtig(k): [platte(k, M_GOLD, [(0, .014), (.012, 0), (0, -.014), (-.012, 0)], .006, (x, y - j * .035, vorn_z(y - j * .035, 1.16) + .008 - abs(x) * .22), (-.15, x * 4, 0)) for j in range(2) for x in [(-.5 + i / (n - 1)) * .13 for i in range(n)]]
def hosen(k, c=HOSE): pluderhose(k, c, LEDER2, False, weite=.85)
def zopf(k, haut=H1, bart='schnurr', hr='zopf'): kopf(k, haut, HAAR, bart); haar(k, hr)
def rsch(k, H, r=.14, art='rad', pf=False, c2=HAUTF, form='rund', hh=None): schild(k, ((-.045, H[1], H[2] + .05) if not pf else (-.1, H[1], H[2])), form, (r, hh or r), -.4 if not pf else -1.05, -.1 if not pf else 0, muster(art, T, c2, BLUT), LEDER2, .03, M_GOLD)
def hbogen(k, H, L=.34, c=LEDER): rueckbogen(k, H, L, c, KNOCHEN)
AR = dict(c=GROB, auf=T, haut=H1)
# ---------- Fußvolk ----------
def gepide(k): kittel(k, GROB, .14); umhang(k, T, .28); beine(k, HOSE, LEDER2); guertel(k, LEDER2); kopf(k, H2, HAAR, 'voll'); haar(k, 'lang'); arme(k, 'steht', lambda k, H: stange(k, H, 'blatt', .98, band=T), lambda k, H: rsch(k, H, .13, 'viertel'), **{**AR, 'haut': H2})
def gepide1(k): kittel(k, T, .13, GOLD); schuppen(k, STAHL2, STAHL); guertel(k, LEDER2); beine(k, HOSE, LEDER2); fellumhang(k, FELL_BRAUN, .3, False); kopf(k, H2, None, 'voll', haare=False); bundhelm(k, STAHL, None, None); arme(k, 'steht', lambda k, H: stange(k, H, 'fluegel', 1.08, band=T), lambda k, H: rsch(k, H, .165, 'viertel'), c=T, auf=GOLD, haut=H2)
def ostgote(k): kittel(k, T, .14, BLUT); scheide(k); guertel(k, LEDER2); beine(k, HOSE, LEDER2); rohr_kragen(k, FELL_GRAU); kopf(k, HAUT, HAAR, 'schnurr'); haar(k, 'dutt'); arme(k, 'steht', lambda k, H: klinge(k, H, .46, 'gerade', parier=M_GOLD), lambda k, H: rsch(k, H, .135, 'wirbel'), c=T, auf=BLUT, haut=HAUT)
def ostgote1(k): kettenhemd(k, KETTE, .15, T); guertel(k, LEDER2); beine(k, HOSE, LEDER2); umhang(k, T, .32); kopf(k, HAUT, None, 'voll', haare=False); bundhelm(k, M_GOLD, BLUT, FELL_GRAU); arme(k, 'steht', lambda k, H: klinge(k, H, .52, 'gerade', parier=M_GOLD), lambda k, H: rsch(k, H, .17, 'wirbel'), c=KETTE, auf=T, haut=HAUT, schiene=M_GOLD)
def bogner(k): kittel(k, GROB, .14); riemen(k, 1, LEDER2); schaerpe(k, T, False); koecher(k); hosen(k); zopf(k, H1, None); spitzhut(k, T, None, .18, False); arme(k, 'bogen', pfeil, hbogen, **AR)
def bogner1(k): kittel(k, T, .13, GOLD); lederpanzer(k, LEDER, LEDER2); koecher(k); hosen(k); rohr_kragen(k, FELL_BRAUN); kopf(k, H1, None, 'schnurr', haare=False); bundhelm(k, STAHL, 0x2c241f, None); arme(k, 'bogen', pfeil, lambda k, H: hbogen(k, H, .4), c=T, auf=GOLD, haut=H1, schiene=M_GOLD)
def knochenspitz(k): kittel(k, HAUTF2, .13, T); fellrock(k, FELL_GRAU); guertel(k, LEDER2); koecher(k); hosen(k); kopf(k, H1, None, 'schnurr', haare=False); tierkopf(k, 'wolf', 0x6f6a66); schaerpe(k, T, False); arme(k, 'bogen', pfeil, lambda k, H: hbogen(k, H, .43, KNOCHEN), c=HAUTF2, auf=T, haut=H1, schiene=KNOCHEN)
def arbeiter(k): kittel(k, GROB2, .14, T); schaerpe(k, T); hosen(k); zopf(k, H1, 'schnurr', 'kurz'); spitzhut(k, HAUTF2, None, .12, False); arme(k, 'haengt', None, None, c=GROB2, auf=T, haut=H1)
def arbeiterin(k):
    robe(k, GROB, T, .04, None, BLUT, .15); schulterkragen(k, T, .14, .42, 9, GOLD); barfuss(k, H1, schuh=LEDER2); kopf(k, H1, HAAR, None); haar(k, 'zopf')
    with im_kopf(k), wichtig(k): reifband(k, T, .118, .09, .026); [kugel(k, M_GOLD, (math.sin(a) * .094, .132, math.cos(a) * .096), .009, 6) for a in (-.7, -.35, 0, .35, .7)]
    arme(k, 'haengt', None, None, c=GROB, auf=T, haut=H1)
def zeichen39(k): kugel(k, GOLD, (0, .05, .004), (.022, .028, .008), 8); [platte(k, GOLD, [(0, .04), (e * .055, .0), (e * .07, -.09), (e * .01, -.05)][::e], .008, (0, 0, 0)) for e in (1, -1)]
def banner_(k):
    kittel(k, T, .12, GOLD); q(1, 0) and schuppen(k, M_GOLD, tint(M_GOLD, .8)); guertel(k, LEDER2); hosen(k); q(fellumhang, umhang)(k, FELL_GRAU, .36); kopf(k, H1, None, 'voll', haare=False); bundhelm(k, M_GOLD, T, None)
    def spitze(k): [rohr(k, M_GOLD, [(0, -.01, 0, .016, .016), (e * .05, .03, 0, .014, .014), (e * .09, .1, 0, .01, .01), (e * .07, .17, 0, .003, .003)], q(7, 5), q(2, 1), up=(0, 0, 1)) for e in (1, -1)]; kugel(k, M_GOLD, (0, .05, 0), .035, 9); kugel(k, BLUT, (0, .05, .028), .016, 7); [rohr(k, 0x2c241f, [(e * .2, -.05, 0, .012, .012), (e * .205, -.16, 0, .022, .022), (e * .2, -.27, 0, .003, .003)], q(6, 4), 1) for e in (1, -1)]
    arme(k, 'steht', lambda k, H: banner(k, H, 'quer', .42, .44, zeichen39, spitze, c2=BLUT), lambda k, H: horn(k, H, KNOCHEN), c=T, auf=GOLD, haut=H1)
def donnerrohr(k): kittel(k, GROB2, .13, BLUT); fellweste(k, FELL_BRAUN); riemen(k, 1, T); tasche(k); hosen(k); zopf(k, H1, 'voll', 'schopf'); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'donner', HOLZ2, M_BRONZE), None, c=T, auf=BLUT, haut=H1)
def akatzir(k): kittel(k, T, .12, GOLD); rohr_kragen(k, FELL_BRAUN); patronengurt(k, 1); pulverhorn(k); hosen(k); kopf(k, H1, None, 'schnurr', haare=False); spitzhut(k, HAUTF, FELL_BRAUN, .22); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ, M_GOLD), None, c=T, auf=GOLD, haut=H1)
def schleicher(k): kittel(k, 0x7d7a4c, .13, T); riemen(k, 1); pulverhorn(k); hosen(k); umhang(k, 0x6f7048, .3); kopf(k, H1, None, None, haare=False); kapuze(k, 0x6f7048, True, .08); [platte(k, c, [(-.012, 0), (.012, 0), (0, .07)], .006, (x, .78, -.02), (-.3, 0, r), m=mt(c)) for x, r, c in ((-.03, .4, T), (.02, -.3, 0x8f9a52), (.05, -.8, T))]; arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HOLZ), None, c=0x7d7a4c, auf=T, haut=H1)
def pechwerfer(k): kittel(k, GROB2, .14, T); schuerze(k, LEDER2); riemen(k, 1, T); [kugel(k, 0xa55c34, (e * .105, .23, .07), (.032, .038, .032), 8) for e in (1, -1)]; hosen(k); zopf(k, H1, 'schnurr', 'schopf'); arme(k, 'wurf', lambda k, H: topf(k, H, 0xa55c34), None, c=LEDER2, auf=T, haut=H1)
def kraeuterfrau(k):
    robe(k, KNOCHEN, T, .0, None, BLUT, .156); schulterkragen(k, FELL_HELL, .15, .42, 9); [strang(k, M_GOLD if j else BLUT, [(-.06, .5, .07), (-.03, .44 - j * .03, .105), (.03, .44 - j * .03, .105), (.06, .5, .07)], .008, 5) for j in range(2)]; stiefelbeine(k, HOSE, LEDER2); heilertasche(k); kopf(k, H1, 0xd6d3cc, None); haar(k, 'zopf', 0xd6d3cc)
    with im_kopf(k), wichtig(k): haube(k, [T, KNOCHEN, T, T], [(.094, .118), (.1, .17), (.085, .24), (.07, .29), (0, .3)], .02); dreh(k, M_GOLD, [(.1, .165), (.106, .172), (.1, .184)], q(18, 10))
    arme(k, 'locker', lambda k, H: heilstab(k, H, art='krumm'), korb, c=KNOCHEN, auf=T, haut=H1)
def fass_(k): nackt(k, H1); schoss(k, T, .14, .138, .29, 8, .05, BLUT); guertel(k, LEDER2); riemen(k, 1); riemen(k, -1); hosen(k); zopf(k, H1, 'voll', 'glatze'); arme(k, 'fass', None, None, c=H1, auf=H1, haut=H1, hand=LEDER2, schiene=LEDER2); pulverfass(k)
def palastwache(k): kittel(k, BLUT, .1, GOLD); lamellen(k, M_GOLD, T, 6, .262, .5, True); hosen(k); fellumhang(k, FELL_BRAUN, .36); kopf(k, H1, None, 'voll', haare=False); bundhelm(k, M_GOLD, T, FELL_BRAUN); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ2, M_GOLD, bajonett=True), None, c=BLUT, auf=T, haut=H1, beide=lambda k, s: schulterfell(k, s, FELL_BRAUN))
def nachhut(k): feldmantel(k, LEDER, .05, M_GOLD, T, LEDER2); patronengurt(k, 1); patronengurt(k, -1); hosen(k); kopf(k, H1, None, 'schnurr', haare=False); spitzhut(k, T, FELL_GRAU, .2); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, c=LEDER, auf=T, haut=H1)
def pluenderer(k):
    """Axt, Fackel und praller Beutesack"""
    kittel(k, T, .14, BLUT); fellweste(k, FELL_BRAUN); guertel(k, LEDER2); hosen(k); kopf(k, H1, None, 'voll', haare=False); tierkopf(k, 'baer', 0x6a4a33)
    with wichtig(k): rohr(k, GROB, [(-.03, .25, -.15, .05, .04), (-.04, .33, -.19, .1, .09), (-.03, .43, -.18, .075, .07), (-.02, .48, -.15, .03, .03), (-.02, .52, -.14, .05, .045)], q(14, 8), q(2, 1)); rohr(k, BLUT, [(-.02, .475, -.15, .034, .034), (-.02, .495, -.147, .034, .034)], 8, 1); kugel(k, M_GOLD, (.03, .5, -.17), .022, 8); kugel(k, M_GOLD, (-.06, .515, -.16), .018, 8)
    arme(k, 'steht', lambda k, H: axt(k, H, .36, 'bart', s=1.3), lambda k, H: fackel(k, H, .22), c=H1, auf=H1, haut=H1, schiene=LEDER2)
# ---------- Reiter ----------
def ross(k, c, maehne, saum=BLUT, l=.2, za=4, fell=FELL_BRAUN):
    pferd(k, c, maehne); decke(k, T, saum, l, za); brustgurt(k, LEDER2, M_GOLD); fell and decke_fell(k, fell)
def decke_fell(k, c): gitter(k, [[(x, y + .012, z) for x, y in ((-.135, .43), (-.1, .52), (0, .555), (.1, .52), (.135, .43))] for z in (-.16, -.05, .08)], lambda a, b: (c, 1 + .1 * ((a + b) % 2)), False, (0, 1, 0), False)
def reiter_(k, koerper_, kopf_, haltung='reiter', re=None, li=None, bart='schnurr', haut=H1, hose=HOSE, hr=None, **kw):
    reitbeine(k, hose, LEDER2)
    with sitz(k): koerper_(k); kopf(k, haut, HAAR if hr else None, bart, **({} if hr else dict(haare=False))); hr and haar(k, hr); kopf_(k)
    arme_reiter(k, haltung, re, li, **{**AR, 'haut': haut, **kw})
def koecher_(k): rohr(k, LEDER2, [(-.16, .36, -.1, .035, .035), (-.168, .57, -.16, .045, .045)], q(9, 6), 1); [rohr(k, KNOCHEN if i % 2 else T, [(-.168 + x, .57, -.16 + z, .008, .008), (-.17 + x, .66, -.18 + z, .015, .004)], 5, 1, 'v' if i % 2 else 't') for i, (x, z) in enumerate(((-.018, 0), (.018, .01), (0, -.02), (0, .022)))]
def bogenreiter(k): ross(k, 0x8f5c38, 0x2a1b14); koecher_(k); reiter_(k, lambda k: (hemd(k, GROB), plaettchen(k), rohr_kragen(k, FELL_BRAUN), schaerpe(k, T, False)), lambda k: spitzhut(k, T, FELL_BRAUN, .25), 'bogen', pfeil, lambda k, H: hbogen(k, H, .36))
def raider(k): ross(k, 0x6f4a30, 0x1f1512); reiter_(k, lambda k: (hemd(k, T), rohr_kragen(k, FELL_GRAU), schaerpe(k, BLUT, False)), lambda k: None, 'reiter', lambda k, H: stange(k, H, 'blatt', .98, band=T), lambda k, H: rsch(k, H, .115, 'rad', True), hr='schopf', c=T, auf=BLUT)
def raider1(k): ross(k, 0x3a2a22, 0xcdb48c, GOLD, .22, 5); reiter_(k, lambda k: (hemd(k, GROB), lederpanzer(k, LEDER, LEDER2), rohr_kragen(k, FELL_BRAUN)), lambda k: bundhelm(k, STAHL, T, None), 'reiter', lambda k, H: stange(k, H, 'widerhaken', 1.06, band=T, quaste=0x2c241f), lambda k, H: rsch(k, H, .14, 'rad', True), bart='voll')
def logades(k): ross(k, 0xe3d6c0, 0x8a7a66, GOLD, .25, 6, FELL_HELL); reiter_(k, lambda k: (hemd(k, BLUT), lamellen(k, M_GOLD, T, 6, .262, .5, False), fellumhang(k, FELL_BRAUN, .3, False)), lambda k: bundhelm(k, M_GOLD, T, None), 'reiter', lambda k, H: stange(k, H, 'breit', 1.14, band=T, quaste=BLUT), lambda k, H: rsch(k, H, .15, 'sonne', True), bart='voll', c=BLUT, auf=GOLD)
def spaeher(k): ross(k, 0xb98a5a, 0x4a3020, KNOCHEN, .15, 3); reiter_(k, lambda k: (hemd(k, GROB2), umhang(k, T, .26)), lambda k: spitzhut(k, HAUTF, FELL_GRAU, .16, False), 'zuegel', lambda k, H: horn(k, H, KNOCHEN, s=1.2), None, c=GROB2)
def alanenschuetze(k): ross(k, 0xa8794c, 0x2c1c14); satteltaschen(k, LEDER); reiter_(k, lambda k: (hemd(k, T), patronengurt(k, 1), rohr_kragen(k, FELL_BRAUN)), lambda k: spitzhut(k, BLUT, FELL_BRAUN, .2), 'gewehr', lambda k, H: gewehr(k, H, 'karabiner', HOLZ, M_GOLD), None, c=T, auf=GOLD, haut=H2)
def alane(k): pferd(k, 0x4a3a32, 0x1f1815); panzerdecke(k, STAHL2, tint(STAHL2, .72)); decke(k, T, GOLD, .17, 5); reiter_(k, lambda k: (schuppen(k, STAHL2, STAHL, .25, .5, q(5, 4)), rohr_kragen(k, FELL_BRAUN), S.FEIN[0] and schaerpe(k, T, False)), lambda k: bundhelm(k, STAHL, T, None), 'reiter', lambda k, H: klinge(k, H, .56, 'gerade', parier=M_GOLD), None, bart='voll', haut=H2, c=T, auf=STAHL2, schiene=M_GOLD, beide=lambda k, s: schulter(k, s, STAHL))
def lasso(k):
    """Lassoreiter: aufgerolltes Seil in der Linken, Schlinge über der rechten Hand"""
    ross(k, 0x9a6a42, 0x33221a, KNOCHEN)
    def schl(k, H):
        n = q(20, 12); rohr(k, LEDER2, [(H[0], H[1] - .07, H[2], .012, .012), (H[0], H[1] + .08, H[2] + .02, .012, .012)], 6, 1)
        with wichtig(k): strang(k, KNOCHEN, [(H[0] + .05 + math.sin(a) * .17, H[1] + .22 + math.cos(a) * .13, H[2] + .06 - math.cos(a) * .08) for a in [i / n * TAU + PI for i in range(n + 1)]], .01, 5); strang(k, KNOCHEN, [(H[0] + .05, H[1] + .09, H[2] + .14), (H[0], H[1] + .02, H[2] + .03), (H[0] - .08, H[1] - .08, H[2] - .02), (H[0] - .2, H[1] - .1, H[2] - .02)], .009, 5)
    def rolle_s(k, H): [strang(k, KNOCHEN, [(H[0] - .02 - j * .014, H[1] - .06 + math.cos(a) * .075, H[2] + math.sin(a) * .06) for a in [i / q(14, 8) * TAU for i in range(q(14, 8) + 1)]], .009, 5) for j in range(q(3, 2))]
    reiter_(k, lambda k: (hemd(k, T), lederpanzer(k, LEDER, LEDER2), rohr_kragen(k, FELL_GRAU), schaerpe(k, BLUT)), lambda k: spitzhut(k, T, FELL_GRAU, .27), 'reiter', schl, rolle_s)
def khankarren(k):
    """Zusammengepacktes Großzelt auf hohem Wagen, rechts der Ochse davor, links die zweite Deichselstange"""
    ochse_f(k, .19, .62, 0x6a4a36, 0, .1, .27, T); [rad_f(k, i, (e * .4, .33, -.68), .33, BLUT, 8, .055) for i, e in enumerate((1, -1))]; rohr(k, LEDER2, [(-.4, .33, -.68, .024, .024), (.4, .33, -.68, .024, .024)], 6, 1); platte(k, HOLZ, [(-.33, -.58), (.33, -.58), (.33, .58), (-.33, .58)], .05, (0, .48, -.6), (-PI / 2, 0, 0)); [rohr(k, HOLZ, [(x, .46, -1.1, .02, .02), (x, .44, 0, .02, .02), (x, .44, .85, .016, .016)], 6, 1) for x in (.06, .33)]; rohr(k, BLUT, [(.02, .5, .84, .022, .022), (.37, .5, .84, .022, .022)], 7, 1)
    with wichtig(k):
        for x, y, r, c in ((-.18, .62, .115, HAUTF), (.07, .62, .12, HAUTF2), (.26, .6, .085, HAUTF), (-.06, .8, .115, 0xcfa87a), (.15, .78, .1, HAUTF)): rohr(k, c, [(x, y, -1.2, r, r), (x, y, -.04, r, r)], q(13, 8), 1); dreh(k, [tint(c, .7), tint(c, 1.1)], [(r * .7, 0), (r * .3, .006), (0, .006)], q(10, 6), p=(x, y, -.04), r=(PI / 2, 0, 0))
        gitter(k, [[(x, y, z) for x, y in ((-.32, .56), (-.3, .72), (-.18, .88), (-.02, .94), (.14, .91), (.28, .76), (.36, .58))] for z in (-1.02, -.9, -.44, -.32)], lambda a, b: GOLD if a != 1 else T, False, (0, 1, 0), True)
    [rohr(k, c, [(x, .55 + h * .5, -1.28, .016, .016), (x * .8, .62 + h * .5, -.1, .013, .013)], 5, 1) for x, h, c in ((-.33, .1, HOLZ), (-.34, .25, LED), (.37, .1, HOLZ), (.35, .28, LED))]; rohr(k, BLUT, [(-.25, .5, -.1, .014, .014), (-.25, 1.12, -.1, .011, .011)], 6, 1); dreh(k, M_GOLD, [(.014, 1.1), (.05, 1.115), (.014, 1.14), (0, 1.22)], 8, p=(-.25, 0, -.1)); [rohr(k, 0x2c241f, [(-.25 + math.sin(a) * .035, 1.11, -.1 + math.cos(a) * .035, .012, .012), (-.25 + math.sin(a) * .055, .95, -.1 + math.cos(a) * .055, .004, .004)], 4, 1) for a in [i / 6 * TAU for i in range(q(6, 4))]]; dreh(k, M_KUPFER, [(0, .52), (.06, .54), (.08, .66), (.095, .68), (.07, .67)], q(12, 7), p=(.2, 0, .03) if 0 else (-.1, 0, -.02))
FIG = volk(u_khanzelt=khankarren, u_sword_f39=ostgote, u_sword_f39_1=ostgote1, u_spear_f39=gepide, u_spear_f39_1=gepide1, u_archer_f39=bogner, u_archer_f39_1=bogner1, u_xbow_v39=knochenspitz, u_worker_f39=arbeiter, u_worker_f39_1=arbeiterin, u_banner_f39=banner_, u_musk_v39=akatzir, u_skirm_v39=schleicher, u_gren_v39=pechwerfer, u_gunner_f39=donnerrohr, u_healer_f39=kraeuterfrau, u_keg_f39=fass_, u_guard_v39=palastwache, u_rep_f39=nachhut, u_sp39a_v39=pluenderer,
    u_f39=bogenreiter, u_knight_f39=logades, u_rider_f39=raider, u_rider_f39_1=raider1, u_scout_f39=spaeher, u_drag_f39=alanenschuetze, u_cuir_v39=alane, u_sp39b_v39=lasso, reiter=('u_khanzelt', 'u_f39', 'u_sp39b_v39'))
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(39, FIG)
