# Neuer Bildstil: Truppen der Saporoger Kosaken (Volk 41). Geschorene Köpfe mit langem Haarschopf und hängendem Schnurrbart, weite Pluderhosen mit breiter Schärpe, Lammfellmützen mit Tuchbeutel, lange Schupane mit geschlitzten Ärmeln, krumme Säbel; dazu Kampfwagen und Wagenburg
#   Blender -b --factory-startup --python bannermark/blender/stilf_41.py      danach: node bannermark/tools/pack.mjs st41 sh41      Ansehen: … -- bild.png [fern] [musk …]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilf_39 import rohr_kragen, spitzhut
from stilf_56 import schnuere, bz, weste, ross
import stilkit as K
from stilextra_steppe import grob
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
S.GOLD = M_GOLD; S.GRENZE[False] = (1180, 1830); S.GRENZE[True] = (7900, 11200)
KARM, LEINEN, LAMM, LAMMD, BLAUH, GELBS, SCHILF, STF, GRUENK = 0xb8323c, 0xf3ead6, 0xb9b4ae, 0x4a423f, 0x35609a, 0xe3ab38, 0xa9a258, 0x352c2e, 0x4b7a4a
def kosakenkopf(k, haut=HAUT, schopf=True, lang=.085, voll=False):
    """Geschorener Kopf mit Haarschopf (Osseledez) über dem Ohr und langem, hängendem Schnurrbart"""
    kopf(k, haut, None, 'voll' if voll else 'schnurr', haare=False); schopf and haar(k, 'schopf')
    if not voll:
        with im_kopf(k), wichtig(k): [rohr(k, HAAR[0], [(e * .012, .066, .088, .011, .009), (e * .036, .056, .084, .012, .009), (e * .05, .02, .078, .009, .007), (e * .052, .066 - lang, .076, .003, .003)], q(7, 4), q(2, 1), 'v') for e in (1, -1)]
def pluder(k, c=KARM, stiefel=LED2, weite=1.45): pluderhose(k, c, stiefel, False, weite=weite)
def bund(k, c=GELBS): schaerpe(k, c)
def lammmuetze(k, c=T, pelz=LAMM, h=.2, feder=None, zipfel=.16):
    """Lammfellmütze mit hohem Rand und seitlich hängendem Tuchbeutel (Schlyk) mit Quaste"""
    with im_kopf(k), wichtig(k):
        rohr(k, pelz, [(0, .112, -.004, .09, .092), (0, .13, -.003, .101, .102), (0, h - .012, -.004, .104, .104), (0, h, -.004, .09, .09), (0, h, -.004, .04, .04)], q(22, 10), q(2, 1), 'v' if pelz in (LAMM, LAMMD) else mt(pelz), (.86, 1.22), fold=lambda t, a: 1 + .035 * math.cos(a * 9 + t * 12) * math.cos(t * 14))
        rohr(k, c, [(0, h - .005, -.004, .085, .085), (-.045, h + .04, -.008, .06, .055), (-.11, h + .01, -.01, .042, .04), (-.14, h - .07, -.01, .026, .025), (-.145, h - zipfel, -.01, .007, .007)], q(10, 6), q(2, 1), mt(c)); kugel(k, GOLD, (-.145, h - zipfel - .015, -.01), (.016, .024, .016), 7)
        if feder: kugel(k, GOLD, (.03, h - .05, .1), .016, 7); rohr(k, feder, [(.03, h - .04, .098, .007, .007), (.05, h + .07, .08, .017, .008), (.075, h + .15, .045, .003, .003)], 6, q(2, 1), mt(feder))
def schupan(k, c=T, futter=GELBS, weste_=LEINEN, guert=KARM, l=.1):
    """Langer Rock mit offenem Vorderteil, Borten und breiter Schärpe"""
    mantelkleid(k, c, futter, l, .15, weste_, None); bund(k, guert)
def schlitzaermel(k, s, c=KARM, futter=GELBS):
    """Lose hängende Oberärmel des Kuntusch, am Rücken fliegend"""
    rohr(k, c, [(s * .02, .02, -.02, .044, .04), (s * .045, -.08, -.05, .04, .03), (s * .05, -.2, -.075, .036, .02), (s * .045, -.27, -.085, .02, .01)], q(8, 5), q(2, 1), mt(c), (1, .8)); kugel(k, futter, (s * .046, -.27, -.085), (.022, .012, .016), 6)
def spindel(k):
    """Bestickter Brustschlitz des weißen Hemdes"""
    with wichtig(k): tuch(k, KARM, lambda u, v: ((u - .5) * .034, .5 - .14 * v, vorn_z(max(.3, .5 - .14 * v), 1.06) + .012), 1, 3, lambda u, v: KARM if int(v * 6) % 2 == 0 else GELBS); [strang(k, KARM, [(e * .022, .49, bz(e * .022, .49, 1.05, .012)), (e * .022, .36, bz(e * .022, .36, 1.05, .012))], .005, 4) for e in (1, -1)]
def gazyri(k, c=M_GOLD):
    """Patronenhülsen auf der Brust des Tscherkessenrocks"""
    with wichtig(k): [[rohr(k, c, [(e * (.032 + i * .017), .4, bz(e * (.032 + i * .017), .4, 1.08, .007), .007, .007), (e * (.032 + i * .017), .445, bz(e * (.032 + i * .017), .445, 1.08, .007), .007, .007)], 5, 1, mt(c)) for i in range(q(4, 2))] for e in (1, -1)]
def rschild(k, H, pf=False, r=.125, art='sonne', c2=GELBS, c3=KARM):
    """Kleiner Rundschild (Kalkan)"""
    schild(k, ((-.045, H[1], H[2] + .05) if not pf else (-.1, H[1] + .03, H[2])), 'rund', (r, r), -.4 if not pf else -1.05, -.08, muster(art, T, c2, c3), LED2, .022, GOLD)
AR = dict(c=LEINEN, auf=KARM, haut=HAUT)
# ---------- Fußvolk ----------
def speer(k): hemd(k, LEINEN); spindel(k); weste(k, T, GOLD); bund(k); pluder(k, BLAUH); kosakenkopf(k); arme(k, 'steht', lambda k, H: stange(k, H, 'blatt', 1.02, band=T), rschild, **AR)
def speer1(k): schupan(k, T, GELBS, LEINEN, KARM, .13); lederpanzer(k) if 0 else riemen(k, 1); pluder(k, KARM, LED); kosakenkopf(k, HAUT, False); lammmuetze(k, KARM, LAMMD); arme(k, 'steht', lambda k, H: stange(k, H, 'partisane', 1.1, band=T), lambda k, H: rschild(k, H, r=.155, art='wirbel'), c=LEINEN, auf=T, beide=lambda k, s: schlitzaermel(k, s, T))
def saebel(k): hemd(k, LEINEN); spindel(k); schaerpe(k, T); scheide(k, krumm=.3); pluder(k, KARM, LED); riemen(k, 1); kosakenkopf(k, HAUT2); arme(k, 'steht', lambda k, H: klinge(k, H, .46, 'saebel', parier=GOLD), lambda k, H: rschild(k, H, r=.13, art='ringe'), c=LEINEN, auf=T, haut=HAUT2)
def saebel1(k): kettenhemd(k, KETTE, .15, KARM) if S.FEIN[0] else hemdrock(k, KETTE, KARM); S.FEIN[0] and rohr_kragen(k, T); schaerpe(k, T); S.FEIN[0] and scheide(k, krumm=.3); pluder(k, BLAUH, LED); kosakenkopf(k, HAUT, False, voll=True); zischaegge(k, STAHL, GOLD, T); arme(k, 'steht', lambda k, H: klinge(k, H, .52, 'saebel', parier=GOLD), lambda k, H: rschild(k, H, r=.16), c=T, auf=GOLD, schiene=STAHL)
def tatar(k): mantelkleid(k, T, GELBS, .13, .14, LEINEN, KARM, schraeg=True); koecher(k); stiefelbeine(k, 0x6a5440, LED); kopf(k, HAUT_OLIV, None, 'schnurr', haare=False); spitzhut(k, GRUENK, LAMMD, .2); arme(k, 'bogen', pfeil, rueckbogen, c=T, auf=GELBS, haut=HAUT_OLIV, schiene=LED2)
def tatar1(k): mantelkleid(k, T, GOLD, .12, .145, KARM, GELBS, schraeg=True); lamellen(k, LED3, GOLD) if 0 else None; koecher(k); stiefelbeine(k, KARM, LED); S.FEIN[0] and rohr_kragen(k, FELL_BRAUN); kopf(k, HAUT_OLIV, None, 'voll', haare=False); spitzkappe(k, STAHL, GOLD, FELL_BRAUN, KETTE, KARM); arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .4), c=T, auf=GOLD, haut=HAUT_OLIV, schiene=LED2)
def armbruster(k): steppwams(k, 0xa88a5e, LED2, .14); schaerpe(k, T); riemen(k, -1); koecher(k); pluder(k, GRUENK, LED2); kosakenkopf(k, HAUT2, False, voll=True); kapuze(k, T, True, .08); arme(k, 'armbrust', armbrust, None, c=0xa88a5e, auf=T, haut=HAUT2, schiene=LED2)
def bauer(k): hemd(k, LEINEN); spindel(k); schaerpe(k, T); pluder(k, 0x6a7ea0, HAUT, 1.35); kosakenkopf(k); tasche(k); arme(k, 'haengt', None, None, c=LEINEN, auf=T)
def baeuerin(k):
    robe(k, KARM, GELBS, .03, None, None, .165, None); hemd(k, LEINEN); weste(k, T, GOLD); schuerze(k, T, .06, .12); barfuss(k, HAUT, schuh=KARM); kopf(k, HAUT, HAAR, None); haar(k, 'zopf', band=KARM); perlen(k); blumenkranz(k); arme(k, 'haengt', None, None, **AR)
def perlen(k): strang(k, KARM, [(x, .487 - .03 * (1 - (x / .05) ** 2), bz(x, .47, 1.12, .012)) for x in (-.05, -.025, 0, .025, .05)], .009, 5)
def blumenkranz(k):
    """Blütenkranz mit langen bunten Bändern am Hinterkopf"""
    with im_kopf(k), wichtig(k):
        m = q(12, 7); [kugel(k, (KARM, GELBS, LEINEN, T)[i % 4], (math.sin(a) * .088, .158, math.cos(a) * .09), .0215, q(7, 5), mt((KARM, GELBS, LEINEN, T)[i % 4])) for i, a in enumerate([j / m * TAU for j in range(m)])]
        for i, (x, c) in enumerate(((-.05, T), (0, GELBS), (.05, KARM))[:q(3, 2)]): tuch(k, c, lambda u, v, x=x: (x + (u - .5) * .028 + .01 * math.sin(v * 7), .14 - .26 * v, -.09 - .05 * math.sin(v * 2)), 1, 4)
def bunt_(k):
    """Liegender Halbmond, Sonne und Stern"""
    platte(k, GOLD, [(-.1, .02), (-.075, -.055), (0, -.09), (.075, -.055), (.1, .02), (.06, -.025), (0, -.045), (-.06, -.025)], .012); platte(k, GOLD, stern(.045, 6), .012, (0, .05, 0))
def bannertraeger(k): schupan(k, KARM, GOLD, T, T, .1); umhang(k, T, .28); pluder(k, BLAUH, LED); kosakenkopf(k, HAUT, False); lammmuetze(k, T, LAMM, .21, WEISS); arme(k, 'steht', lambda k, H: banner(k, H, 'zungen', .42, .46, bunt_), None, c=LEINEN, auf=GOLD, beide=lambda k, s: schlitzaermel(k, s, KARM))
def samopal(k): hemd(k, LEINEN); weste(k, T, GOLD); bund(k, KARM); patronengurt(k, 1); pulverhorn(k); pluder(k, 0xa88452, LED2); kosakenkopf(k, HAUT2, False); hut_stroh(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ), None, c=LEINEN, auf=T, haut=HAUT2)
def hut_stroh(k):
    """Breiter Strohhut (Bryl)"""
    with im_kopf(k), wichtig(k): dreh(k, [STROH, tint(STROH, 1.15), tint(STROH, .85), STROH], [(.07, .122), (.17, .115), (.172, .124), (.085, .138)], q(22, 11), 'v'); dreh(k, STROH, [(.084, .13), (.078, .185), (.05, .2), (0, .203)], q(16, 9), 'v'); reifband(k, T, .137, .083, .022)
def register(k): schupan(k, T, GELBS, KARM, GELBS, .11); schnuere(k, GOLD, 4, 1.14, .05, .012); patronengurt(k, 1); pluder(k, KARM, LED2); kosakenkopf(k, HAUT, False); lammmuetze(k, KARM, LAMM, .22); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete'), None, c=T, auf=GELBS)
def jaeger(k): hemd(k, 0xb8a878); schoss(k, 0xb8a878, .19, .135, .285, 9); lederpanzer(k) if 0 else weste(k, 0x6f7c48, T); schaerpe(k, T); umhang(k, SCHILF, .27); pulverhorn(k); tasche(k); pluder(k, 0x6a7044, LED2, 1.3); kosakenkopf(k, HAUT, False, voll=True); pelzmuetze(k, T, FELL_BRAUN, .19); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'buechse', HOLZ), None, c=0xb8a878, auf=T)
def werfer(k): nackt(k, HAUT2); riemen(k, 1, T); riemen(k, -1, LED2); schaerpe(k, T); pluder(k, KARM, LED); kosakenkopf(k, HAUT2); tasche(k); [dreh(k, [LED2, HOLZ, LED2], [(.028, -.03), (.036, 0), (.028, .03)], 8, p=(x, .25, .125)) for x in q((.07, -.01), (.07,))]; arme(k, 'wurf', granate, None, c=HAUT2, auf=HAUT2, haut=HAUT2, schiene=T)
def heilerin(k):
    """Kräuterfrau mit weißem Kopftuch, Kranz und besticktem Hemd"""
    robe(k, LEINEN, KARM, .0, T, KARM, .165); weste(k, T, GOLD); heilertasche(k); barfuss(k, HAUT, schuh=LED); kopf(k, HAUT, HAAR, None); kopftuch(k, LEINEN, None, .16, KARM); blumenkranz(k); arme(k, 'locker', lambda k, H: heilstab(k, H, art='ast'), korb, c=LEINEN, auf=KARM)
def sprenger(k): hemd(k, LEINEN); spindel(k); schaerpe(k, KARM); pluder(k, T, LED); riemen(k, 1); kosakenkopf(k, HAUT2); arme(k, 'fass', None, None, c=LEINEN, auf=T, haut=HAUT2); pulverfass(k)
def serdjuk(k): schupan(k, BLAUH, GOLD, T, T, .09); schnuere(k, GOLD, 5, 1.14, .055, .012); stiefelbeine(k, KARM, 0xd9b04a); umhang(k, T, .24); kosakenkopf(k, HAUT, False); lammmuetze(k, KARM, LAMMD, .27, WEISS); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ2, GOLD, bajonett=True), None, c=T, auf=GOLD, beide=lambda k, s: schlitzaermel(k, s, BLAUH, GOLD))
def kuban(k): mantelkleid(k, 0x5a4a56, T, .1, .145, T, None); gazyri(k); guertel(k, LED2); scheide(k, .3); stiefelbeine(k, 0x6b7686, STF, streifen_=KARM); rohr(k, T, [(-.03, .49, -.1, .05, .03), (0, .42, -.14, .1, .025), (0, .3, -.16, .075, .02)], q(9, 6), q(2, 1), 't') if 0 else None; kopf(k, HAUT, None, 'voll', haare=False); papacha(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier'), None, c=0x5a4a56, auf=T)
def papacha(k, c=T, pelz=LAMMD, h=.215):
    """Hohe flache Lammfellmütze mit farbigem Deckel"""
    with im_kopf(k), wichtig(k): rohr(k, pelz, [(0, .11, -.004, .088, .09), (0, .13, -.004, .098, .098), (0, h, -.006, .112, .11), (0, h + .012, -.006, .1, .1)], q(20, 10), q(2, 1), 'v', (.85, 1.3), fold=lambda t, a: 1 + .035 * math.cos(a * 11 + t * 10)); dreh(k, c, [(.1, h + .008), (.06, h + .024), (0, h + .028)], q(14, 8), mt(c), (0, 0, -.006)); platte(k, GOLD, stern(.026, 6), .01, (0, .175, .108), (-.12, 0, 0))
def saporoger(k):
    """Saporoger: offene rote Jacke über nackter Brust, Pistole rechts, Säbel links, zweite Pistole in der Schärpe"""
    nackt(k, HAUT); umhang(k, KARM, .24)
    with wichtig(k): [tuch(k, KARM, lambda u, v, e=e: (e * (.045 + .055 * u), .5 - .21 * v, bz(e * (.045 + .055 * u), .5 - .21 * v, 1.12, .008)), 3, 4, lambda u, v: GELBS if u < .25 else KARM) for e in (1, -1)]
    schaerpe(k, T); pluder(k, T, LED, 1.6); kosakenkopf(k, HAUT, True, .12); pistole(k, (.05, .3, .11), .9)
    with im_kopf(k): kugel(k, M_GOLD, (-.082, .07, .0), (.006, .016, .014), 7)
    arme(k, 'gewehr' if 0 else 'steht', lambda k, H: pistole(k, H, -.1, .19), lambda k, H: klinge(k, H, .44, 'saebel', parier=GOLD), c=KARM, auf=GELBS)
def schilfmantel(k, l=.2):
    """Tarnumhang aus Schilfhalmen in zwei Lagen"""
    with wichtig(k):
        for y0, r0, r1, L, n in ((.5, .07, .155, .17, q(15, 8)), (.39, .115, .175, .19, q(17, 9))):
            for i in range(n): a = PI * (.33 + 1.34 * i / (n - 1)); c = (SCHILF, 0x8a9448, 0xc4b468)[i % 3]; rohr(k, c, [(math.sin(a) * r0, y0, math.cos(a) * r0 * .9 - .01, .02, .01), (math.sin(a) * r1, y0 - L * .6, math.cos(a) * r1 * .95 - .01, .02, .01), (math.sin(a) * (r1 + .01), y0 - L - .02 * (i % 2), math.cos(a) * (r1 + .01) - .01, .004, .003)], 4, 1, up=(math.sin(a), 0, math.cos(a)))
def schilfkappe(k, hoch=1.):
    with im_kopf(k), wichtig(k): haube(k, SCHILF, [(.088, .108), (.09, .135), (.07, .172), (.03, .192), (0, .195)], .04); reifband(k, T, .118, .092, .02); [rohr(k, (0x8a9448, 0xc4b468)[i % 2], [(math.sin(a) * .07, .15, math.cos(a) * .07 - .01, .012, .008), (math.sin(a) * .1, .15 + .08 * hoch, math.cos(a) * .1 - .02, .012, .006), (math.sin(a) * .14, .15 + (.11 + .03 * (i % 2)) * hoch, math.cos(a) * .14 - .03, .002, .002)], 4, 1, up=(math.sin(a), 0, math.cos(a))) for i, a in enumerate([.6 + j * (TAU - 1.2) / q(8, 5) for j in range(q(9, 6))])]
def plastun(k): hemd(k, 0xb8a878); schaerpe(k, T); schilfmantel(k); pluder(k, 0x6a7044, LED2, 1.3); tasche(k); kosakenkopf(k, HAUT2, False); schilfkappe(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail' if 0 else 'buechse', HOLZ, L=.62), None, c=T, auf=SCHILF, haut=HAUT2)
def plastun1(k):
    """Plastun im Anschlag: liegt flach unter dem Schilfumhang, Büchse auf einer Astgabel"""
    with k.at((0, .1, -.39), 0, 1, PI / 2): hemd(k, 0xb8a878); schaerpe(k, T, False); schilfmantel(k)
    with k.at((0, -.43, .175)): kosakenkopf(k, HAUT2, False); schilfkappe(k, .3)
    with k.part('armR', (.078, .15, .285)), wichtig(k): rohr(k, T, [(.03, .0, -.1, .045, .045), (.09, -.07, .0, .042, .042), (.03, -.045, .09, .032, .032)], q(10, 6), q(2, 1), 't'); kugel(k, HAUT2, (.01, -.035, .11), .032, 8); gewehr(k, (-.035, -.02, .11), 'buechse', HOLZ, L=.6)
    with k.part('armL', (.072, .15, .46)), wichtig(k): rohr(k, T, [(-.18, -.02, -.26, .044, .044), (-.2, -.1, -.13, .04, .04), (-.06, -.055, .0, .03, .03)], q(10, 6), q(2, 1), 't'); kugel(k, HAUT2, (-.035, -.04, .015), .032, 8)
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .055, .07, -.12)), wichtig(k): rohr(k, 0x6a7044, [(0, .01, .03, .055, .052), (s * .03, .005, -.08, .066, .056), (s * .05, -.01, -.17, .04, .038)], q(10, 6), q(2, 1)); rohr(k, LED2, [(s * .05, -.01, -.15, .038, .036), (s * .06, -.02, -.22, .032, .032), (s * .065, -.005, -.275, .03, .045)], q(8, 5), 1)
    [rohr(k, HOLZ, [(.04 + e * .05, .0, .66, .008, .008), (.04, .13, .66, .008, .008)], 5, 1) for e in (1, -1)]
# ---------- Reiter ----------
def reiter_(k, koerper_, kopf_, haltung='reiter', re=None, li=None, haut=HAUT, hose=KARM, stiefel=LED2, hr=True, voll=False, lang=.085, **kw):
    reitbeine(k, hose, stiefel)
    with sitz(k): koerper_(k); kosakenkopf(k, haut, hr, lang, voll); kopf_ and kopf_(k)
    arme_reiter(k, haltung, re, li, **{**AR, 'haut': haut, **kw})
def tschura(k): ross(k, 0xa86c3e, 0x3a2418, GELBS, .19, 4); reiter_(k, lambda k: (hemd(k, LEINEN), spindel(k), weste(k, T, GOLD), bund(k)), None, 'reiter', lambda k, H: stange(k, H, 'blatt', 1.06, band=T, quaste=KARM), lambda k, H: rschild(k, H, True), hose=BLAUH)
def tschura1(k): ross(k, 0x5a3626, 0x221713, GOLD, .22, 4); reiter_(k, lambda k: (kettenhemd(k, KETTE, .2), rohr_kragen(k, T), bund(k, KARM)), lambda k: lammmuetze(k, T, LAMMD, .2, WEISS), 'reiter', lambda k, H: stange(k, H, 'blatt', 1.14, band=T, quaste=KARM), lambda k, H: rschild(k, H, True, .15, 'wirbel'), hr=False, c=LEINEN, auf=T, beide=lambda k, s: schlitzaermel(k, s, T))
def kompanijez(k):
    pferd(k, 0xe0dad0, 0x9a928a); schabracke(k, T, GOLD); S.FEIN[0] and brustgurt(k, KARM, GOLD); umh = None
    reiter_(k, lambda k: (kettenhemd(k, KETTE, .2), kuerass(k, STAHL, GOLD, False), umhang(k, KARM, .25)), lambda k: (spitzkappe(k, STAHL, GOLD, LAMM and None, KETTE, T)), 'reiter', lambda k, H: stange(k, H, 'blatt', 1.18, band=T, quaste=KARM if S.FEIN[0] else None), lambda k, H: rschild(k, H, True, .15), hr=False, c=STAHL2, auf=T, schiene=STAHL, beide=lambda k, s: schulter(k, s, STAHL))
def botenjunge(k):
    ross(k, 0xc79a62, 0xe6d6b0, KARM, .15, 4); reitbeine(k, BLAUH, LED)
    with sitz(k): hemd(k, LEINEN); spindel(k); schaerpe(k, T); kopf(k, HAUT, HAAR, None); haar(k, 'kurz'); lammmuetze(k, T, LAMM, .17)
    arme_reiter(k, 'zuegel', None, None, **AR)
def schuetze(k): ross(k, 0x6b4630, 0x1f1612, KARM, .2, 3); reiter_(k, lambda k: (schupan(k, GRUENK, T, LEINEN, T, .2), patronengurt(k, 1)), lambda k: lammmuetze(k, T, LAMMD, .2), 'gewehr', lambda k, H: gewehr(k, H, 'karabiner', HOLZ, GOLD), None, hr=False, voll=True, c=GRUENK, auf=T)
def hetmansreiter(k):
    """Reiter des Hetmans: Pelzmantel über dem Harnisch, Reiherfedern, Säbel"""
    pferd(k, 0x3a302c, 0x1d1613); schabracke(k, T, GOLD); S.FEIN[0] and rossstirn(k); S.FEIN[0] and brustgurt(k, KARM, GOLD)
    reiter_(k, lambda k: (S.FEIN[0] and hemd(k, KARM), kuerass(k, STAHL, GOLD), umhang(k, T, .24), S.FEIN[0] and rohr_kragen(k, FELL_BRAUN)), lambda k: lammmuetze(k, KARM, LAMMD, .24, WEISS), 'reiter', lambda k, H: klinge(k, H, .58, 'saebel', parier=GOLD), None, hr=False, c=KARM, auf=GOLD, schiene=STAHL, beide=lambda k, s: schulter(k, s, STAHL))
# ---------- Kampfwagen ----------
WZ, HOW, HOW2, HOWD = -.64, 0x9c6e42, 0xb07f4e, 0x6b4a2e
def rosskoerper(k, c, maehne):
    """Zugpferd ohne Beine, mit Kummet"""
    n = q(13, 7); s = q(2, 1); rohr(k, c, [(0, .44, -.3, .045, .05), (0, .445, -.26, .095, .095), (0, .425, -.05, .112, .114), (0, .432, .18, .11, .12), (0, .447, .27, .05, .06)], n, s, 'v', (.95, 1.05), up=(0, 1, 0)); rohr(k, c, [(0, .45, .17, .078, .105), (0, .6, .29, .054, .076), (0, .74, .35, .03, .042)], n, s); rohr(k, c, [(0, .745, .31, .03, .034), (0, .7, .39, .047, .052), (0, .607, .487, .034, .034), (0, .592, .502, .02, .02)], q(12, 6), s, up=(0, 1, 0))
    for e in (1, -1): rohr(k, c, [(e * .028, .76, .325, .014, .01), (e * .03, .835, .332, .003, .003)], 5, 1); kugel(k, 0x160e0a, (e * .041, .71, .395), (.008, .011, .011), 6)
    rohr(k, maehne, [(0, .8, .33, .016, .02), (.008, .68, .25, .022, .045), (.006, .53, .12, .012, .02)], q(9, 5), s, 'v', (1.2, .9)); rohr(k, maehne, [(0, .5, -.28, .022, .022), (0, .47, -.35, .036, .036), (0, .25, -.385, .034, .03), (0, .17, -.37, .006, .006)], q(9, 5), s); rohr(k, LED2, [(0, .722, .372, .052, .057), (0, .71, .383, .051, .056)], q(10, 6), 1, up=(0, 1, 0))
    rohr(k, KARM, [(0, .47, .13, .125, .14), (0, .51, .17, .118, .135)], q(14, 8), 1, up=(0, 1, 0)); tuch(k, T, lambda u, v: ((u - .5) * .25, .575 - .6 * (u - .5) ** 2, -.2 + .26 * v), 6, 2)
def fest(k, p, ry, koerper, haltung, r=None, l=None, s=.86, **kw):
    """Unbewegter Mann im Wagen: Rumpf, Kopf und Arme ohne bewegliche Teile; p = Hüfthöhe"""
    with grob(k, 0, .085, False), k.at((p[0], p[1] - .27 * s, p[2]), ry, s):
        koerper(k)
        for e, (E, H), f in zip((1, -1), K.HALTUNG[haltung], (r, l)):
            with k.at((e * K.SX, K.SHO, 0)): h = K.arm(k, e, E, H, **kw); f and f(k, h)
def rad4(k, n=8):
    m = q(16, 9); r = .23; dreh(k, [HOW2, 0x77808c, HOW2, HOWD], [(r - .045, -.022), (r, -.022), (r, .022), (r - .045, .022), (r - .045, -.022)], m, r=(0, 0, PI / 2)); dreh(k, KARM, [(0, -.045), (.042, -.04), (.042, .04), (0, .045)], 7, r=(0, 0, PI / 2)); [rohr(k, HOW2, [(0, 0, 0, .014, .014), (0, math.cos(a) * (r - .03), math.sin(a) * (r - .03), .012, .012)], 4, 1, up=(1, 0, 0)) for a in [j / q(n, 6) * TAU for j in range(q(n, 6))]]
def kasten(k, hoch=.3):
    """Bohlenkasten auf Achsen, längs z, Mitte im Ursprung, Boden y .33; schräg nach außen, mit Schießluken"""
    for z in (.4, -.4): rohr(k, HOWD, [(-.3, .23, z, .024, .024), (.3, .23, z, .024, .024)], 6, 1); rohr(k, HOWD, [(-.2, .29, z, .03, .03), (.2, .29, z, .03, .03)], 5, 1)
    platte(k, HOWD, [(-.22, -.55), (.22, -.55), (.22, .55), (-.22, .55)], .04, (0, .33, 0), (-PI / 2, 0, 0))
    with wichtig(k):
        for e in (1, -1):
            for j in range(3): y = .35 + j * hoch / 3; x = e * (.225 + .02 * j); rohr(k, (HOW, HOW2, tint(HOW, .9))[j], [(x, y + hoch / 6, -.57 - .01 * j, .015, hoch / 6 - .003), (x, y + hoch / 6, .57 + .01 * j, .015, hoch / 6 - .003)], 4, 1, up=(1, 0, 0), ) if 0 else platte(k, (HOW, HOW2, tint(HOW, .9))[j], [(-.57, 0), (.57, 0), (.58, hoch / 3 - .006), (-.58, hoch / 3 - .006)], .03, (x, y, 0), (0, e * PI / 2, 0))
            platte(k, T, [(-.56, -.045), (.56, -.045), (.56, .045), (-.56, .045)], .012, (e * .284, .35 + hoch * .83, 0), (0, e * PI / 2, 0), m='t'); [platte(k, GOLD, [(0, -.032), (.032, 0), (0, .032), (-.032, 0)], .01, (e * .292, .35 + hoch * .83, z), (0, e * PI / 2, 0)) for z in q((-.4, -.13, .13, .4), (-.27, .27))]; [platte(k, 0x1f1713, [(-.05, -.02), (.05, -.02), (.05, .02), (-.05, .02)], .01, (e * .264, .35 + hoch * .5, z), (0, e * PI / 2, 0)) for z in (-.3, .25)]
        for z, ry in ((.56, 0), (-.56, PI)): platte(k, HOW2, [(-.22, 0), (.22, 0), (.26, hoch * .8), (-.26, hoch * .8)], .03, (0, .35, z), (0, ry, 0))
def rossfahne(k, p, h=1.05):
    """Feldzeichen: Rossschweif unter goldener Kugel, dazu Tuch in Spielerfarbe"""
    with k.at(p), wichtig(k): rohr(k, HOLZ2, [(0, 0, 0, .015, .015), (0, h, 0, .012, .012)], 6, 1); kugel(k, M_GOLD, (0, h + .025, 0), .032, 8); rohr(k, 0xe9e0d0, [(.02, h - .02, 0, .012, .012), (.045, h - .1, .01, .028, .028), (.04, h - .25, .015, .004, .004)], q(8, 5), 1); tuch(k, T, lambda u, v: (.006 + .012 * math.sin(u * 5), h - .06 - (.26 - .1 * u * (1 if v > .5 else .0)) * v, -.02 - .3 * u), 4, 3)
def stroh_ladung(k, p): rohr(k, 0xd9bd78, [(p[0] - .13, p[1], p[2], .08, .07), (p[0] + .13, p[1], p[2], .08, .07)], q(9, 6), 1); [rohr(k, LED2, [(p[0] + x - .012, p[1], p[2], .084, .074), (p[0] + x + .012, p[1], p[2], .084, .074)], q(9, 6), 1) for x in (-.06, .06)]
def fass_f(k, p): dreh(k, [HOWD, HOW, HOW, HOWD], [(.055, 0), (.075, .05), (.075, .1), (.055, .15), (0, .15)], q(10, 6), p=p)
def mann1(k): hemd(k, LEINEN); spindel(k); weste(k, T, GOLD); kosakenkopf(k, HAUT)
def mann2(k): hemd(k, KARM); schnuere(k, GOLD, 3); kosakenkopf(k, HAUT2, False); lammmuetze(k, T, LAMM, .2)
def kutscher(k): hemd(k, LEINEN); schaerpe(k, T, False); kosakenkopf(k, HAUT, False, voll=True); hut_stroh(k); [rohr(k, BLAUH, [(e * .05, .27, 0, .06, .06), (e * .07, .24, .16, .055, .055), (e * .07, .08, .19, .04, .04)], q(8, 5), 1) for e in (1, -1)]
def kampfwagen(k):
    """Kampfwagen in Fahrt: zwei Pferde, Kutscher, zwei Schützen hinter Bohlenwänden"""
    X, Z = .17, .68
    for i, (x, z) in enumerate(((.075, .19), (-.075, .19), (.075, -.19), (-.075, -.19))):
        with k.part(f'leg{i}', (X + x, .36, z + Z)), wichtig(k):
            k.gleich = 1
            for dx, c in ((0, 0x7a4a2c), (-2 * X, 0xb9ada0)): rohr(k, c, [(dx, .04, 0, .048, .06), (dx, -.14, 0, .028, .03), (dx, -.3, 0, .024, .026)], q(8, 5), 1); rohr(k, 0x2c1e16, [(dx, -.3, .002, .03, .033), (dx, -.36, .01, .037, .042)], q(8, 5), 1)
            k.gleich = 0
    with grob(k, 0, .07), k.at((X, 0, Z)): rosskoerper(k, 0x7a4a2c, 0x221813)
    with grob(k, 0, .07), k.at((-X, 0, Z)): rosskoerper(k, 0xb9ada0, 0x4a433e)
    rohr(k, HOWD, [(0, .28, -.1, .022, .022), (0, .45, 1.0, .018, .018)], 6, 1); rohr(k, HOWD, [(-.26, .44, .95, .018, .018), (.26, .44, .95, .018, .018)], 5, 1); rohr(k, HOWD, [(-.27, .32, .16, .018, .018), (.27, .32, .16, .018, .018)], 5, 1)
    with k.at((0, 0, WZ)):
        kasten(k); platte(k, HOW2, [(-.23, -.07), (.23, -.07), (.23, .07), (-.23, .07)], .04, (0, .58, .45), (-PI / 2, 0, 0)); fest(k, (0, .62, .42), 0, kutscher, 'zuegel', s=.82, c=LEINEN, auf=T)
        fest(k, (.1, .62, .07), .35, mann2, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner', HOLZ), c=KARM, auf=GOLD, haut=HAUT2); fest(k, (-.1, .62, -.25), -.3, mann1, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ2), c=LEINEN, auf=T); stroh_ladung(k, (0, .42, -.48)); rossfahne(k, (-.2, .36, -.5))
    [strang(k, LED2, [(e * .05, .66, .0), (e * .12, .66, .3), (e * X, .68, 1.02)], .007, 4) for e in (1, -1)]
    for i, (e, z) in enumerate(((1, .4), (-1, .4), (1, -.4), (-1, -.4))):
        with k.part(f'wheel{i}', (e * .325, .23, WZ + z)), wichtig(k): rad4(k)
def wagenburg(k):
    """Wagenburg: derselbe Wagen quer, hohe Bohlenwand mit Zinnen und Luken nach vorn, Ketten zum Nachbarwagen; beweglich sind nur vier Pulverfässchen am hinteren Bord"""
    with k.at((0, 0, -.06), PI / 2):
        kasten(k, .22)
        for e, z in ((1, .4), (-1, .4), (1, -.4), (-1, -.4)):
            with k.at((e * .325, .23, z)): rad4(k, 6)
    with wichtig(k):
        n = 7; b = 1.72 / n
        for i in range(n): h = .8 if i % 2 == 0 else .68; platte(k, (HOW, HOW2, tint(HOW, .88))[i % 3], [(-b / 2 + .004, .03), (b / 2 - .004, .03), (b / 2 - .004, h - .03), (0, h + (.03 if i % 2 == 0 else -.03)), (-b / 2 + .004, h - .03)], .05, (-.86 + b * (i + .5), 0, .335))
        rohr(k, HOWD, [(-.86, .17, .37, .03, .012), (.86, .17, .37, .03, .012)], 4, 1, up=(0, 0, 1)); platte(k, T, [(-.86, -.055), (.86, -.055), (.86, .055), (-.86, .055)], .012, (0, .5, .368), m='t'); [platte(k, GOLD, [(0, -.04), (.04, 0), (0, .04), (-.04, 0)], .01, (-.86 + b * (i + .5), .5, .377)) for i in (0, 2, 4, 6)]; [platte(k, 0x1f1713, [(-.055, -.024), (.055, -.024), (.055, .024), (-.055, .024)], .01, (-.86 + b * (i + .5), .61, .364)) for i in (1, 3, 5)]; [rohr(k, HOWD, [(x, .04, .44, .022, .022), (x, .44, .36, .02, .02)], 5, 1) for x in (-.5, .5)]; [strang(k, 0x77808c, [(e * .6, .36, .385), (e * .72, .27, .395), (e * .85, .34, .385)], .016, 5) for e in (1, -1)]
    fest(k, (-.27, .64, -.03), .1, mann1, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ2), c=LEINEN, auf=T); fest(k, (.24, .64, -.05), -.12, mann2, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner', HOLZ), c=KARM, auf=GOLD, haut=HAUT2); rossfahne(k, (.55, .35, -.2), 1.05); rohr(k, HOWD, [(-.55, .425, -.41, .06, .012), (.55, .425, -.41, .06, .012)], 4, 1, up=(0, 0, 1))
    for i, x in enumerate((-.42, -.14, .14, .42)):
        with k.part(f'wheel{i}', (x, .5, -.41)), wichtig(k): dreh(k, [HOWD, HOW, GOLD, HOW, HOWD], [(0, -.076), (.036, -.075), (.055, -.03), (.055, .03), (.036, .075), (0, .076)], q(9, 7), r=(0, 0, PI / 2))
FIG = volk(u_sword_f41=saebel, u_sword_f41_1=saebel1, u_spear_f41=speer, u_spear_f41_1=speer1, u_archer_f41=tatar, u_archer_f41_1=tatar1, u_xbow_v41=armbruster, u_worker_f41=bauer, u_worker_f41_1=baeuerin, u_banner_f41=bannertraeger, u_musk_v41=register, u_skirm_v41=jaeger, u_gren_v41=werfer, u_gunner_f41=samopal, u_healer_f41=heilerin, u_keg_f41=sprenger, u_guard_v41=serdjuk, u_rep_f41=kuban, u_sp41a_v41=saporoger, u_sp41b_v41=plastun, u_sp41b_v41_1=plastun1,
    u_f41=kampfwagen, u_f41_1=wagenburg, u_knight_f41=kompanijez, u_rider_f41=tschura, u_rider_f41_1=tschura1, u_scout_f41=botenjunge, u_drag_f41=schuetze, u_cuir_v41=hetmansreiter, reiter=('u_f41', 'u_f41_1'))
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(41, FIG)
