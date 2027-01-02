# Neuer Bildstil: Truppen des Terrakotta-Heers (Volk 49) aus stilkit.py: gebrannte Krieger, jeder Mann in eigenem Ton, mit Rissen, Haarknoten, Plattenpanzer und Resten der Bemalung; Dolchaxt, Bronzeschwert, große Armbrust, Viergespann
#   Blender -b --factory-startup --python bannermark/blender/stilf_49.py [-- bild.png fern u_musk_v49 …]      danach: node bannermark/tools/pack.mjs st49 sh49
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
import stilkit as K
from stilextra_besondere import z_tonkopf
from stilextra_orient import fest
from stilextra_altorient import wagenrad, leute, festbeine
from stilextra_ostasien import schwarzhaar, spitzbart, hornbogen
schwarzhaar(0x74483a); S.GOLD = M_BRONZE; S.GRENZE[False] = (1740, 2530)
ZIEG, OCK, GRAUT, BLASS, DKL = 0xc27a52, 0xcf9c6c, 0xa69584, 0xd9b08c, 0x8a4f38      # fünf Brände
PL, PL2, PLG, RISS, HOLZR, KNO = 0x7f4934, 0x9d5c40, 0x6e6259, 0x4a2a1e, 0x6b4632, 0xeadfc8
def risse(k, c=RISS):
    """Sprünge im Ton: gezackte Linien über Brust, Rücken und Wange, eine abgeplatzte Stelle"""
    z = lambda y: vorn_z(y, 1.1) + .008
    with wichtig(k): platte(k, tint(c, 1.2), [(-.07, .1), (-.045, .05), (-.06, .02), (-.03, -.04), (-.042, -.01), (-.028, .03), (-.032, .055), (-.055, .105)][::-1], .004, (0, .39, z(.39)), (-.1, 0, 0))
    q(1, 0) and [strang(k, c, [(x, y, vorn_z(y, 1.1) * f + .004) for x, y in P], .0035, 4) for f, P in ((1, [(.05, .47), (.035, .44), (.055, .41), (.04, .37), (.06, .33)]), (1, [(.055, .41), (.08, .395)]))]
    with im_kopf(k): q(1, 0) and strang(k, c, [(.045, .14, .065), (.052, .12, .067), (.045, .1, .071), (.055, .08, .066), (.05, .062, .065)], .0024, 4)
def rock(k, c, saum=T, l=.1): hemdrock(k, c, saum); q(1, 0) and risse(k)
def panzer(k, c=PL, lang=True): lamellen(k, c, T, q(6, 4), .262, .5, lang)
def knoten(k, band=T, seite=.028, c=None):
    """Haarknoten, seitlich auf dem Scheitel, mit Band in Spielerfarbe"""
    haar(k, 'kurz')
    with im_kopf(k), wichtig(k): rohr(k, band, [(seite, .165, -.015, .03, .03), (seite * 1.1, .185, -.018, .027, .027)], q(10, 6), 1, mt(band)); rohr(k, K.HAAR[0], [(seite * 1.1, .18, -.018, .026, .026), (seite * 1.25, .21, -.022, .037, .035), (seite * 1.3, .24, -.026, .022, .022), (seite * 1.3, .25, -.026, .004, .004)], q(10, 6), q(2, 1))
def kappe(k, c=T, band=PL2):
    """Flache Tuchkappe mit Kinnband"""
    with im_kopf(k), wichtig(k): haube(k, c, [(.084, .105), (.087, .135), (.076, .165), (.045, .182), (0, .185)], .05); reifband(k, band, .115, .088, .018)
def beamtenhut(k, c=PL, stufen=1):
    """Hoher, nach vorn geneigter Hut der Offiziere, unter dem Kinn gebunden"""
    haar(k, 'kurz')
    with im_kopf(k), wichtig(k): k.beam(c, (0, .17, -.06), (0, .215, .07), .1, .025, .004); k.beam(tint(c, 1.15), (0, .165, -.07), (0, .27, -.085), .105, .03, .004); [strang(k, T, [(e * .05, .175, .03), (e * .077, .1, .035), (e * .05, .015, .05)], .007, 4) for e in (1, -1)]; stufen > 1 and [rohr(k, T, [(e * .03, .2, -.05, .011, .011), (e * .065, .32, -.07, .009, .026), (e * .09, .4, -.1, .003, .006)], 6, 1, 't', up=(0, 0, 1)) for e in (1, -1)]
def tonhelm(k, c=PLG, busch=True):
    """Helm aus Steinplättchen mit Nackenschutz und Busch"""
    with im_kopf(k), wichtig(k): haube(k, c, [(.094, .075), (.098, .1), (.094, .13), (.075, .165), (.04, .188), (0, .195)], .03); [reifband(k, tint(c, 1.2 - .1 * i), y, r, .012) for i, (y, r) in enumerate(((.105, .1), (.14, .092)))]; rohr(k, M_BRONZE, [(0, .185, 0, .022, .022), (0, .21, 0, .014, .014)], 6, 1); busch and rohr(k, T, [(0, .205, 0, .01, .01), (0, .25, -.005, .03, .03), (0, .29, -.03, .03, .03), (0, .27, -.075, .005, .005)], q(8, 5), q(2, 1), 't')
    nackenschutz(k, c, .09, .95)
def beine(k, ton, c=None, gam=PL2): stiefelbeine(k, c or ton, PL, None, None, gam)
def ge(L=1.15, tief=.33):
    """Dolchaxt: Speerspitze mit quer stehender Klinge"""
    def f(k, H):
        stange(k, H, 'blatt', L, tief, M_BRONZE, HOLZR, s=.9); b = schaft(k, H, L - .1, tief, HOLZR, .0125)
        with k.at(b): platte(k, M_BRONZE, [(-.05, -.018), (.05, -.024), (.15, .006), (.19, .05), (.12, .035), (.04, .03), (-.05, .026)], .016, (0, 0, .004))
    return fest(f)
def jian(L=.46): return fest(lambda k, H: schwert(k, H, L, 'gerade', M_BRONZE, parier=M_BRONZE, griff_=HOLZR))
def schildz(r=.15, reiter=False): return lambda k, H: schild(k, (-.1, H[1], H[2]) if reiter else (-.045, H[1], H[2] + .05), 'acht', (r * .9, r * 1.18), -1.05 if reiter else -.4, -.1, T, M_BRONZE, .03, None, lambda k: z_tonkopf(k, r * .6, KNO))
# ---------- Fußvolk ----------
def dolchaxt(k, stufe=0):
    t = ZIEG if not stufe else GRAUT; rock(k, t, T); stufe and panzer(k, PLG); guertel(k, PL); beine(k, t); halstuch(k, T); kopf(k, t, None, 'schnurr' if stufe else None); beamtenhut(k, PL2) if stufe else knoten(k); arme(k, 'steht', ge(1.1 if not stufe else 1.25), schildz(.15), c=t, auf=T, haut=t, schiene=None if not stufe else PLG, beide=(lambda k, s: schulter(k, s, PLG, T)) if stufe else None)
def schwertmann(k, stufe=0):
    t = OCK if not stufe else DKL; rock(k, T if not stufe else t, t if not stufe else T); stufe and panzer(k, PL); guertel(k, PL); beine(k, t, gam=PL if not stufe else PL2); halstuch(k, PL2); kopf(k, t, None, 'voll' if stufe else 'schnurr'); tonhelm(k) if stufe else knoten(k, PL2, -.028); arme(k, 'steht', jian(.44 if not stufe else .54), schildz(.15), c=T if not stufe else t, auf=t, haut=t, schiene=None, beide=(lambda k, s: schulter(k, s, PL, T)) if stufe else None)
def bogner(k, stufe=0):
    t = GRAUT if not stufe else ZIEG; rock(k, t if stufe else BLASS, T); koecher(k); stufe and (panzer(k, PL2, False), schulterkragen(k, T, .15, .42)); schaerpe(k, T); beine(k, t); kopf(k, t, None, None if not stufe else 'schnurr'); knoten(k, T, .03) if not stufe else kappe(k, PL2, T); stufe or halstuch(k, T); arme(k, 'bogen', pfeil, lambda k, H: hornbogen(k, H, .36, HOLZR, 0xd9b27c), c=T if not stufe else t, auf=t, haut=t, schiene=PL2)
def wallarmbrust(k): t = BLASS; rock(k, T, KNO); koecher(k); panzer(k, PL2, False); guertel(k, PL); beine(k, t); kopf(k, t, None, None); kappe(k); arme(k, 'armbrust', armbrust, None, c=t, auf=T, haut=t)
def feuerrohr(k): t = GRAUT; mantelkleid(k, t, T, .1, .148, T, PL, schraeg=True); q(1, 0) and risse(k); beine(k, t); pulverhorn(k); riemen(k, 1, PL, .034); halstuch(k, T); kopf(k, t, None, 'schnurr'); knoten(k, T, .03); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZR, M_BRONZE, lauf=M_BRONZE), None, c=t, auf=T, haut=t)
def bronzerohr(k): t = OCK; rock(k, t, T); umhang(k, T, .24); riemen(k, 1, PL, .034); tasche(k, 1); beine(k, t); kopf(k, t, None, None); haar(k, 'zopf'); q(1, 1) and reif_(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'buechse', HOLZR, M_BRONZE, lauf=M_BRONZE), None, c=t, auf=T, haut=t, schiene=PL2)
def reif_(k):
    with im_kopf(k), wichtig(k): reifband(k, T, .125, .087, .024)
def scherben(k, H):
    """Brandkrug mit Lunte"""
    with wichtig(k), k.at((H[0], H[1] - .02, H[2] + .02)): dreh(k, [PL, ZIEG, T, ZIEG, PL], [(.03, 0), (.062, .05), (.066, .08), (.05, .115), (.028, .135), (.036, .15)], q(12, 7)); rohr(k, KNO, [(0, .145, 0, .009, .009), (.02, .2, .01, .006, .006)], 5, 1); kugel(k, 0xff8a2a, (.022, .205, .01), .016, 6, 'g')
def krugwerfer(k): t = ZIEG; rock(k, t, T); panzer(k, PLG, False); schuerze(k, T, .09, .12, .22, .13); beine(k, t); kopf(k, t, None, 'voll'); tonhelm(k, PL, False); arme(k, 'wurf', scherben, None, c=t, auf=T, haut=t, beide=lambda k, s: schulter(k, s, PLG, T))
def toepferrohr(k): t = DKL; rock(k, BLASS, T); schaerpe(k, T); beine(k, t); pulverhorn(k); kopf(k, t, None, 'voll'); kappe(k, T, PL); halstuch(k, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'donner', HOLZR, M_BRONZE, lauf=M_BRONZE), None, c=BLASS, auf=T, haut=t)
def leibwache(k): t = GRAUT; rock(k, T, KNO); panzer(k, PLG); umhang(k, T, .36); beine(k, t); kopf(k, t, None, None); spitzbart(k, .09, 0x74483a); beamtenhut(k, PL, 2); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZR, M_BRONZE, lauf=M_BRONZE, bajonett=True), None, c=T, auf=PLG, haut=t, beide=lambda k, s: schulter(k, s, PLG, T))
def zweirohr(k): t = BLASS; rock(k, t, T); panzer(k, PL, False); patronengurt(k, 1, PL); beine(k, t); kopf(k, t, None, 'schnurr'); knoten(k, T, -.03); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZR, M_BRONZE, lauf=M_BRONZE), None, c=t, auf=T, haut=t, beide=lambda k, s: schulter(k, s, PL, T))
def ofenmann(k): t = ZIEG; rock(k, BLASS, T); schuerze(k, PL, .09, .1, .21, .13); beine(k, t); kopf(k, t, None, 'voll'); kappe(k, T, PL); arme(k, 'fass', None, None, c=t, auf=t, haut=t, schiene=PL); pulverfass(k, c=ZIEG, band=T, reif_=M_BRONZE)
def toepfer(k, stufe=0):
    t = OCK if not stufe else BLASS
    if stufe: robe(k, BLASS, T, -.01, c2=T, mitte=PL2, guertel_=PL); q(1, 0) and risse(k); barfuss(k, t, None, None, PL); kopf(k, t, None, None); haar(k, 'lang'); reif_(k)
    else: rock(k, t, T); schuerze(k, T, .09, .12, .23, .13); tasche(k, 1); beine(k, t); kopf(k, t, None, 'schnurr'); knoten(k)
    arme(k, 'haengt', None, None, c=T if stufe else t, auf=BLASS if stufe else T, haut=t)
def kraeutermann(k): t = BLASS; mantelkleid(k, KNO, T, .0, .155, T, PL2, schraeg=True); q(1, 0) and risse(k); barfuss(k, t, None, None, PL); kopf(k, t, None, None); spitzbart(k, .12, 0x74483a); beamtenhut(k, T); heilertasche(k, PL2); arme(k, 'locker', lambda k, H: heilstab(k, H, art='licht', holz=HOLZR, z=M_BRONZE), None, c=KNO, auf=T, haut=t)
def bannertraeger(k): t = ZIEG; rock(k, t, T); panzer(k, PL); schulterkragen(k, T, .155, .42); beine(k, t); kopf(k, t, None, 'schnurr'); beamtenhut(k, PL2, 2); arme(k, 'steht', lambda k, H: banner(k, H, 'zungen', .5, .5, lambda k: z_tonkopf(k, .15, KNO), saum=M_BRONZE), None, c=t, auf=T, haut=t, beide=lambda k, s: schulter(k, s, PL, T))
# ---------- Besondere ----------
def urkrieger(k):
    """Terrakottakrieger: großer, grauer Brand, voller Plattenpanzer mit blauen Schnüren, tiefe Risse, Dolchaxt"""
    t = GRAUT; rock(k, t, T); panzer(k, PL); schuppen(k, PL, PL2, .4, .5, 2) if False else None; schulterkragen(k, T, .165, .425); beine(k, t); kopf(k, t, None, 'schnurr'); knoten(k, T, .03)
    with im_kopf(k), wichtig(k): platte(k, RISS, [(-.008, .05), (-.016, .02), (.0, -.005), (-.012, -.05), (.004, -.006), (-.006, .02), (.002, .05)][::-1], .004, (-.045, .11, .0725), (0, -.5, 0))
    arme(k, 'steht', ge(1.32), lambda k, H: schildz(.165)(k, H), c=t, auf=T, haut=t, beide=lambda k, s: schulter(k, s, PL, T), w=1.05)
def grossarmbrust(k, H):
    """Schwere Bronzearmbrust mit breitem Bogen"""
    armbrust(k, H)
    with wichtig(k): rohr(k, M_BRONZE, [(H[0] - .23, H[1] + .03, H[2] + .02, .006, .01), (H[0] - .13, H[1] + .035, H[2] + .15, .011, .018), (H[0], H[1] + .036, H[2] + .2, .013, .022), (H[0] + .13, H[1] + .035, H[2] + .15, .011, .018), (H[0] + .23, H[1] + .03, H[2] + .02, .006, .01)], 6, 1, up=(0, 1, 0))
def kniesch(k):
    """Armbruster der ersten Reihe: schwerer bemalter Panzer, Bolzenkasten, große Bronzearmbrust"""
    t = DKL; rock(k, T, KNO); panzer(k, PLG); guertel(k, PL); beine(k, t); halstuch(k, KNO); kopf(k, t, None, 'voll'); knoten(k, T, .032)
    with wichtig(k): k.box(HOLZR, (0, .28, -.19), (.17, .2, .09), b=.01); k.box(T, (0, .34, -.192), (.178, .05, .096), b=0, m='t'); [k.beam(KNO, (x, .47, -.19), (x, .55, -.2), .018, .018, 0) for x in (-.05, 0, .05)]
    arme(k, 'armbrust', grossarmbrust, None, c=T, auf=PLG, haut=t, beide=lambda k, s: schulter(k, s, PLG, T))
def tonross(k, x, z, c, m, i0):
    """Zugpferd aus Ton, schlank gerechnet; Beine je Reihe im gemeinsamen Teil"""
    F = K.FEIN[0]
    with k.at((x, 0, z)):
        rohr(k, c, [(0, .47, -.34, .03, .04), (0, .49, -.24, .1, .115), (0, .47, -.02, .098, .11), (0, .48, .17, .1, .118), (0, .5, .27, .05, .07)], q(10, 6), 1, up=(0, 1, 0)); rohr(k, c, [(0, .5, .18, .065, .09), (0, .66, .28, .045, .065), (0, .78, .33, .035, .045)], q(9, 5), 1); rohr(k, c, [(0, .8, .28, .036, .04), (0, .75, .4, .042, .046), (0, .67, .5, .03, .032)], q(8, 5), 1, up=(0, 1, 0))
        k.beam(m, (0, .6, .17), (0, .84, .3), .025, .06, 0); k.beam(m, (0, .5, -.33), (0, .24, -.42), .045, .05, 0); [k.cone(c, (e * .025, .8, .3), .016, .06, 3) for e in (1, -1)]
        with wichtig(k): rohr(k, T, [(0, .487, -.2, .108, .122), (0, .475, .06, .108, .12)], q(10, 6), 1, 't', ends=(False, False), up=(0, 1, 0)); rohr(k, T, [(0, .83, .32, .01, .01), (0, .9, .32, .026, .026), (0, .95, .3, .004, .004)], 5, 1, 't')
        F and [strang(k, PL, [(e * .03, .77, .42), (e * .05, .68, .3), (e * .08, .6, .1)], .007, 4) for e in (1, -1)]
    for n, (lx, lz) in enumerate(((.06, .19), (-.06, .19), (.06, -.19), (-.06, -.19))):
        with k.part(f'leg{n}', (0, .36, z + lz)): rohr(k, tint(c, .92), [(x + lx, .06, 0, .05, .055), (x + lx, -.14, .012, .028, .03), (x + lx, -.33, 0, .024, .026)], q(7, 4), 1); k.box(PL, (x + lx, -.36, .008), (.06, .05, .075), b=0)
ZW = -.5
def viergespann(k):
    """Bronzewagen: vier Tonpferde nebeneinander, offener Kasten, großer Schirm in Spielerfarbe, Lenker und Armbruster"""
    for x, c, m in ((.165, OCK, PL), (-.165, GRAUT, 0x4f443c), (.48, ZIEG, PL), (-.48, DKL, 0x4a2a1e)): tonross(k, x, .2, c, m, 0)
    B, B2 = M_BRONZE, 0x8a6a36; k.beam(HOLZR, (0, .27, ZW + .2), (0, .58, .34), .05, .05, 0); k.beam(HOLZR, (-.6, .62, .33), (.6, .62, .33), .05, .05, 0); [kugel(k, B, (s * .6, .62, .33), .035, 7) for s in (1, -1)]
    with k.at((0, 0, ZW)):
        k.box(HOLZR, (0, .24, 0), (.62, .05, .5), b=0); k.beam(B2, (-.4, .25, 0), (.4, .25, 0), .05, .05, 0); [k.box(T, (0, .29, .25), (.62, .26, .03), b=0, m='t'), [k.box(T, (s * .305, .29, 0), (.03, .22, .5), b=0, m='t') for s in (1, -1)]]; k.beam(B, (-.33, .56, .25), (.33, .56, .25), .045, .045, 0); [k.beam(B, (s * .31, .52, -.25), (s * .31, .56, .25), .04, .04, 0) for s in (1, -1)]; [k.beam(B, (s * .31, .25, z), (s * .31, .56, z), .035, .035, 0) for s in (1, -1) for z in (.25, -.25)]
        with wichtig(k), k.at((0, .42, .235)): z_tonkopf(k, .11, KNO)
        with wichtig(k):
            rohr(k, B2, [(0, .28, -.2, .018, .018), (0, 1.45, -.2, .014, .014)], 6, 1); n = q(18, 11); Z = (0, 0, -.2); dreh(k, [T, tint(T, .92)], [(.46, 1.33), (.25, 1.43), (.0, 1.49)], n, 't', p=Z); dreh(k, tint(T, .65), [(0, 1.44), (.45, 1.315)], n, 't', p=Z); dreh(k, KNO, [(.45, 1.29), (.47, 1.335), (.435, 1.35)], n, p=Z); kugel(k, B, (0, 1.51, -.2), .04, 7)
    [wagenrad(k, i, (s * .38, .25, ZW), .25, 8 if K.FEIN[0] else 4, HOLZR, B, .05, B) for i, s in enumerate((1, -1))]; [strang(k, PL, [(s * .05, .68, ZW + .28), (s * .12, .68, 0), (s * .17, .72, .5)], .006, 4) for s in (1, -1)]
    def lenker(k): festbeine(k, GRAUT, PL); hemdrock(k, GRAUT, T); K.FEIN[0] and lamellen(k, PLG, T, 5); kopf(k, GRAUT, None, 'schnurr'); beamtenhut(k, PL2)
    def schuetze(k): festbeine(k, ZIEG, PL); hemdrock(k, ZIEG, T); K.FEIN[0] and lamellen(k, PL, T, 5); halstuch(k, T); kopf(k, ZIEG, None, None); knoten(k)
    leute(k, (-.19, .48, ZW + .06), 0, lenker, 'zuegel', None, None, .84, c=GRAUT, haut=GRAUT); leute(k, (.03, .44, ZW - .13), 0, schuetze, 'armbrust', lambda k, H: armbrust(k, H), None, .88, lebend='RL', c=ZIEG, auf=T, haut=ZIEG)
# ---------- Reiter ----------
def tonreiter(k, stufe=0):
    t = ZIEG if not stufe else GRAUT; pferd(k, tint(t, .95), PL if not stufe else 0x4f443c); decke(k, T, KNO, .2, 0 if not stufe else 6); brustgurt(k, PL, M_BRONZE, T if stufe else None); stufe and rossstirn(k, M_BRONZE); sattel(k, PL); reitbeine(k, t, PL)
    with sitz(k): rock(k, t, T); panzer(k, PL2 if not stufe else PLG, False); halstuch(k, T); kopf(k, t, None, None if not stufe else 'schnurr'); kappe(k, T, PL2) if not stufe else tonhelm(k)
    arme_reiter(k, 'reiter', fest(lambda k, H: stange(k, H, 'blatt', 1.2, .34, M_BRONZE, HOLZR)) if not stufe else ge(1.35, .36), schildz(.13, True), c=t, auf=T, haut=t, beide=(lambda k, s: schulter(k, s, PLG, T)) if stufe else None)
def feldherr(k):
    t = BLASS; pferd(k, 0xb09c88, 0x5a4a40); schabracke(k, T, M_BRONZE); rossstirn(k, M_BRONZE); sattel(k, PL); reitbeine(k, t, PL, M_BRONZE)
    with sitz(k): rock(k, T, KNO); panzer(k, PL, False); umhang(k, T, .34); kopf(k, t, None, None); spitzbart(k, .1, 0x74483a); beamtenhut(k, PL, 2)
    arme_reiter(k, 'reiter', ge(1.45, .38), schildz(.145, True), c=T, auf=PL, haut=t, beide=lambda k, s: schulter(k, s, PL, T))
def tonspaeher(k):
    t = OCK; pferd(k, OCK, 0x8a5a3a); decke(k, T, None, .16); satteltaschen(k, PL2, KNO); sattel(k, PL); reitbeine(k, t, PL)
    with sitz(k): rock(k, t, T); koecher(k); umhang(k, T, .26); kopf(k, t, None, None); knoten(k, T, .03)
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, M_BRONZE, s=1.1), None, c=t, auf=T, haut=t)
def rohrreiter(k):
    t = DKL; pferd(k, 0xa56546, 0x4a2a1e); decke(k, T, KNO, .18); holster(k); brustgurt(k, PL, M_BRONZE); sattel(k, PL); reitbeine(k, t, PL)
    with sitz(k): mantelkleid(k, BLASS, T, .18, .14, T, PL, schraeg=True); riemen(k, 1, PL, .034); kopf(k, t, None, 'voll'); kappe(k, T, PL)
    arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner', HOLZR, M_BRONZE, lauf=M_BRONZE), None, c=BLASS, auf=T, haut=t)
def panzerreiter(k):
    t = GRAUT; pferd(k, 0x8d7f72, 0x3f3630); decke(k, T, M_BRONZE, .28, 7, .12, -.25, M_BRONZE); rossstirn(k, PLG); brustgurt(k, PL, M_BRONZE, T); sattel(k, PL); reitbeine(k, t, PL, PLG)
    with sitz(k): rock(k, T, KNO); panzer(k, PLG, False); umhang(k, T, .34); kopf(k, t, None, 'voll'); tonhelm(k, PLG)
    arme_reiter(k, 'zuegel', jian(.62), None, c=T, auf=PLG, haut=t, beide=lambda k, s: schulter(k, s, PLG, T))
FIG = volk(('u_sp49b_v49',), u_f49=urkrieger, u_spear_f49=dolchaxt, u_spear_f49_1=lambda k: dolchaxt(k, 1), u_sword_f49=schwertmann, u_sword_f49_1=lambda k: schwertmann(k, 1), u_archer_f49=bogner, u_archer_f49_1=lambda k: bogner(k, 1), u_xbow_v49=wallarmbrust, u_musk_v49=feuerrohr, u_skirm_v49=bronzerohr, u_gren_v49=krugwerfer, u_gunner_f49=toepferrohr, u_guard_v49=leibwache, u_rep_f49=zweirohr, u_keg_f49=ofenmann, u_worker_f49=toepfer, u_worker_f49_1=lambda k: toepfer(k, 1),
    u_rider_f49=tonreiter, u_rider_f49_1=lambda k: tonreiter(k, 1), u_knight_f49=feldherr, u_scout_f49=tonspaeher, u_drag_f49=rohrreiter, u_cuir_v49=panzerreiter, u_banner_f49=bannertraeger, u_healer_f49=kraeutermann, u_sp49a_v49=kniesch, u_sp49b_v49=viergespann)
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(49, FIG)
