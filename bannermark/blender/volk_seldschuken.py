# Trachten des Volkes 64 Seldschuken, siehe tracht.py: schräg geschlossene Kaftane mit Schmuckbändern an den Oberarmen und Riemengürtel, Pelzmützen mit dreieckigem Stirnschild (Scharbusch), hohe Filzhüte, zottige Turkmenenmützen,
# spitze Helme mit Ringgeflecht rundum und zwei Hörnerquasten, Lamellenpanzer in Reihen, lange Zöpfe, Rundschilde mit achtstrahligem Stern, Kilidsch mit breiter Spitze, Reflexbögen, Steppenpferde mit geknotetem Schweif.
# Zeichen: Bogen und Pfeil, achtstrahliger Stern. Bewusst anders als 12 (hohe Janitscharenhauben), 36 (Turbane, Burnusse), 39 (Trichterhelme, Felljacken) und 15 (Mongolenhelme, Deel). Keine Schrift, keine Mondsichel.
from tracht import *
import tracht as TR, copy
from neuvolk import spaete, sparsam
from schlank import ringe_s as ringe, schlauch, stange, kiste, perle, rohr
import spaet as SP
H64, HB64, HC64, HD64 = 0xdca97e, 0xbf885c, 0xefc49e, 0x99663f              # Hauttöne
SW_, BR, RB, GR = 0x241812, 0x5a3622, 0x8a4a26, 0xa8a098                    # Haar
WE, CR, TK, TK2, TK3, KO, KR, OK, GO = 0xf7f1e2, 0xe8dcc0, 0x23a6a6, 0x14757c, 0x86d6cc, 0x274a8c, 0xa8352c, 0xd2973a, 0xe6b342
PZ, PZ2, PZ3, PZ4 = 0x5c3f2a, 0x8d6a48, 0x2f241d, 0xd8cbb2                  # Pelz: Marder, Fuchs, Lamm schwarz, Schaf
LED, LED2, HO, EIS, EIS2, STA = 0x86552f, 0x3d291b, 0x8f623a, 0xa3acb4, 0x6c757e, 0xdfe5ea
def fl(k, P, c, m=None): two(k, P, [tuple(range(len(P)))], c, m or mt(c))
# ---------- Zeichen ----------
def stern(k, s=.06, c=WE, z=.006, c2=None):
    """Achtstrahliger Stern"""
    q = s * .7071; k.add([(-s, 0, z), (0, -s, z), (s, 0, z), (0, s, z)], [(0, 1, 2, 3)], c, mt(c)); k.add([(-q, -q, z + .003), (q, -q, z + .003), (q, q, z + .003), (-q, q, z + .003)], [(0, 1, 2, 3)], c, mt(c)); c2 and k.add([(-s * .45, 0, z + .006), (0, -s * .45, z + .006), (s * .45, 0, z + .006), (0, s * .45, z + .006)], [(0, 1, 2, 3)], c2, mt(c2))
def bogenpfeil(k, s=.1, c=WE, z=.006, c2=GO):
    """Gespannter Bogen mit Pfeil nach oben"""
    B = [(-.98, -.42), (-.62, .16), (-.3, .3), (0, .16), (.3, .3), (.62, .16), (.98, -.42)]; d = .12; k.add([(x * s, (y + (d if 0 < i < 6 else .03)) * s, z) for i, (x, y) in enumerate(B)] + [(x * s, (y - (d if 0 < i < 6 else .03)) * s, z) for i, (x, y) in enumerate(B)], [(i, 7 + i, 8 + i, i + 1) for i in range(6)], c, mt(c)); [k.add([(e * .97 * s, -.46 * s, z), (e * .97 * s, -.38 * s, z), (0, -.62 * s, z), (0, -.72 * s, z)], [(0, 1, 2, 3)[::-e]], c, mt(c)) for e in (1, -1)]
    k.add([(-.06 * s, -.85 * s, z + .003), (.06 * s, -.85 * s, z + .003), (.06 * s, .75 * s, z + .003), (-.06 * s, .75 * s, z + .003)], [(0, 1, 2, 3)], c2, mt(c2)); k.add([(-.22 * s, .66 * s, z + .003), (.22 * s, .66 * s, z + .003), (0, 1.08 * s, z + .003)], [(0, 1, 2)], c2, mt(c2))
# ---------- Rumpf ----------
def kaftan(k, c=T, rand=GO, w=1., lang=True, gurt=LED2, kr=None, saum=True, unten=None):
    """Kaftan, von links schräg über die Brust geschlossen, Borte am Verschluss und Saum, Riemengürtel mit Beschlägen"""
    u = unten or c; torso(k, c, mt(c), u, mt(u), gurt, w, lang); y0, r = (.05, .15) if lang else (.115, .128)
    two(k, [(.075, .418, .058 * w), (.045, .418, .07 * w), (-.055, .255, .083 * w), (-.022, .255, .088 * w)], [(0, 1, 2, 3)], rand, mt(rand)); saum and lat(k, [(r * w * 1.03, y0 - .004), (r * w * .985, y0 + .03)], rand, 8, s=(1, 1, .82), cap=False, m=mt(rand)); kr and lat(k, [(.075, .41), (.056, .45)], kr, 8, s=(1, 1, .9), cap=False, m=mt(kr))
    [kiste(k, GO, (x * w, .222, z * w), (.02, .036, .012), ohne=(0, 1, 3)) for x, z in ((-.05, .072), (.05, .072))]
def lamellen(k, c=EIS, c2=EIS2, w=1.05, n=4, rock=True, naht=T):
    """Lamellenpanzer: Reihen kleiner Platten, jede steht über der nächsten vor, farbige Schnürung; rock = Plattenreihen über den Schenkeln"""
    h = .165 / n
    for i in range(n): y = .245 + i * h; q = (.112 - .004 * i) * w; lat(k, [(q, y - .004), (q * .955, y + h * .93)], (c, c2)[i % 2], 9, ph=PI / 9, s=(1, 1, .8), cap=False, jit=.1)
    lat(k, [(.098 * w, .405), (.06, .428)], c, 9, ph=PI / 9, s=(1, 1, .82), cap=False); [two(k, [(x - .008, .25, .0915 * w), (x + .008, .25, .0915 * w), (x + .007, .4, .081 * w), (x - .007, .4, .081 * w)], [(0, 1, 2, 3)], naht, mt(naht)) for x in (-.032, .032)]
    if rock: lappen(k, c, 6, w * 1.04, .06); lappen(k, c2, 6, w * 1.12, .062, .0, .182)
def schulterlappen(k, c=EIS, c2=EIS2, w=1.):
    """Schulterplatten in zwei Reihen"""
    for s in (1, -1):
        for i, q in enumerate((c, c2)): a = .02 + i * .034; two(k, [(s * (.075 + a) * w, .43 - i * .032, -.055), (s * (.075 + a) * w, .43 - i * .032, .055), (s * (.128 + a) * w, .398 - i * .04, .062), (s * (.128 + a) * w, .398 - i * .04, -.062)], [(0, 1, 2, 3)], q)
def spiegel(k, w=1.05, c=STA, r=.058):
    """Spiegelpanzer: blanke Scheibe mit Stern auf der Brust"""
    with k.at((0, .325, .083 * w), 0, 1, -.06): lat(k, [(r * 1.12, 0), (r, .012), (r * .5, .02)], [GO, c], 10, rx=PI / 2, cap=c); stern(k, r * .55, GO, .023)
    [two(k, [(q * .04, .36, .085 * w), (q * .055, .35, .083 * w), (q * .095, .42, .045), (q * .08, .425, .05)], [(0, 1, 2, 3)], LED2) for q in (1, -1)]
def kittel(k, c=T, hemd=CR, w=1., gurt=KR, rock=None): r = rock or c; torso(k, c, mt(c), r, mt(r), gurt, w); two(k, [(-.03, .418, .073 * w), (.03, .418, .073 * w), (.012, .3, .082 * w), (-.012, .3, .082 * w)], [(0, 1, 2, 3)], hemd, mt(hemd))
def koecher(k, n=4, c=KR):
    """Köcher an der rechten Hüfte, breit nach hinten"""
    kiste(k, c, (.135, .09, -.05), (.045, .19, .08), (.3, 0, -.12), mt(c)); kiste(k, GO, (.146, .15, -.068), (.05, .028, .084), (.3, 0, -.12)); [kiste(k, WE, (.153, .27, -.125 + i * .02), (.012, .055, .012), (.3, 0, -.12)) for i in range(n)]
def bogenfutteral(k, c=LED): kiste(k, c, (-.135, .07, -.03), (.035, .22, .09), (.35, 0, .1), mt(c)); kiste(k, GO, (-.146, .15, -.06), (.04, .02, .094), (.35, 0, .1))
def saebel_s(k): schlauch(k, LED2, [(-.12, .235, .05), (-.142, .14, -.06), (-.148, .1, -.18)], [.016, .018, .014], 4, ende=True); stange(k, GO, (-.118, .235, .05), (-.112, .28, .105), .011, 4, ende=True); kiste(k, GO, (-.119, .222, .045), (.028, .02, .055))
def mantel(k, c=T, rand=GO, l=.3, w=.13, pelz=None):
    """Schulterumhang, unten Borte; pelz = Kragen"""
    m = sum(len(q[0]) for q in k.L.values()); cape(k, c, mt(c), l - .035, w, .38, 1.35, -.088); m = sum(len(q[0]) for q in k.L.values()) - m
    if m < 40: two(k, [(-w * 1.35, .415 - l * .9, -.171), (0, .421 - l * .9, -.196), (w * 1.35, .415 - l * .9, -.171), (w * 1.38, .412 - l, -.18), (0, .418 - l, -.205), (-w * 1.38, .412 - l, -.18)], [(0, 1, 4, 5), (1, 2, 3, 4)], rand, mt(rand))
    else:                                                                # Nahmodell (fein.py cape_f): Borte folgt den Falten
        V = []; n = 14; g = l - .035
        for q in (.89, 1.01):
            f = .85 + .5 * q ** .8; b = -.012 + .1 * q ** .9
            for i in range(n + 1): u = i / n * 2 - 1; V.append((u * w * f * 1.01, .38 - g * q - .012 * q * math.cos(u * 9), -.094 - b - .03 * (1 - u * u) + .02 * abs(u) ** 3 + (.004 + .013 * q) * math.cos(u * 11 + q * .8)))
        two(k, V, [(i, n + 1 + i, n + 2 + i, i + 1) for i in range(n)], rand, mt(rand))
    pelz and lat(k, [(.135, .385), (.12, .425), (.07, .445)], pelz, 8, ph=PI / 8, s=(1, 1, .86), cap=False, jit=.1)
def filzmantel(k, c=PZ4, l=.27, rand=T):
    """Hirtenmantel aus Filz mit breiten Schultern"""
    lat(k, [(.19, .43 - l), (.17, .34), (.13, .41), (.058, .44)], [tint(c, .92), c, rand], 8, ph=PI / 8, s=(1, 1, .84), cap=False, m='v') if rand is None else (lat(k, [(.19, .43 - l), (.165, .35)], c, 8, ph=PI / 8, s=(1, 1, .84), cap=False), lat(k, [(.165, .35), (.13, .41), (.058, .44)], rand, 8, ph=PI / 8, s=(1, 1, .84), cap=False, m=mt(rand)))
# ---------- Kopf ----------
def kopf64(k, haut=H64, haar=SW_, bart_=1, zoepfe=False, haare=True):
    """bart_: 0 glatt, 1 kurzer Bart, 2 Schnurrbart mit Kinnbart, 3 Vollbart; zoepfe = lange Zöpfe über die Schultern"""
    head(k, haut, haar, haar if bart_ == 3 else None, hairs=False); haare and k.ball(haar, (0, .5, -.03), (.083, .062, .062), 0, 0, (0, 0, 0))
    if bart_ in (1, 2, 3): two(k, [(-.058, .466, .078), (-.022, .49, .088), (0, .496, .092), (.022, .49, .088), (.058, .466, .078), (0, .478, .091)], [(0, 1, 5), (1, 2, 5), (2, 3, 5), (3, 4, 5)], haar)
    if bart_ in (1, 2): b = .05 if bart_ == 1 else .026; two(k, [(-b, .465, .072), (0, .47, .088), (b, .465, .072), (0, .405 if bart_ == 2 else .42, .082)], [(0, 1, 3), (1, 2, 3)], haar)
    if zoepfe:
        for q in (1, -1): schlauch(k, haar, [(q * .08, .52, .02), (q * .1, .42, .055), (q * .075, .31, .1)], [.02, .021, .013], 4, ende=False); perle(k, GO, (q * .074, .305, .102), .017)
def scharbusch(k, pelz=PZ, c=T, haut=H64, haar=SW_, bart_=1, zoepfe=True, h=.69, feder=None):
    """Pelzverbrämte Kappe mit aufragendem dreieckigem Stirnschild und goldenem Stern"""
    kopf64(k, haut, haar, bart_, zoepfe); lat(k, [(.1, .53), (.124, .56), (.12, .6), (.092, .618)], pelz, 9, (0, 0, -.006), PI / 9, cap=False, jit=.1); lat(k, [(.093, .612), (.07, h - .025), (0, h)], c, 8, (0, 0, -.006), PI / 8, m=mt(c)); fl(k, [(-.075, .575, .108), (.075, .575, .108), (0, .75, .085)], pelz)
    with k.at((0, .632, .1), 0, 1, -.13): stern(k, .031, GO, .008)
    feder and feather(k, (.09, .6, -.02), .2, feder, PZ3, .02, (-.4, .2, -.35))
def zottel(k, c=PZ, haut=HB64, haar=SW_, bart_=2, zoepfe=True, h=.73, w=1., tuch_=T):
    """Große zottige Fellmütze der Turkmenen mit eingesetztem Tuchdeckel"""
    kopf64(k, haut, haar, bart_, zoepfe); lat(k, [(.105 * w, .52), (.146 * w, .562), (.146 * w, h - .06), (.112 * w, h - .01)], [tint(c, .85), c, tint(c, 1.15)], 9, (0, 0, -.008), PI / 9, jit=.16, cap=False); lat(k, [(.114 * w, h - .014), (.07 * w, h + .04), (0, h + .062)], tuch_, 9, (0, 0, -.008), PI / 9, m=mt(tuch_))
    for i in range(9): a = (i + .5) * TAU / 9; x, z = math.sin(a), math.cos(a); two(k, [(x * .143 * w + z * .035, .585, z * .143 * w - x * .035 - .008), (x * .143 * w - z * .035, .585, z * .143 * w + x * .035 - .008), (x * .165 * w, .525, z * .165 * w - .008)], [(0, 1, 2)], tint(c, .78 + .14 * (i % 3)))
def spitzhut(k, c=WE, rand=PZ, haut=H64, haar=SW_, bart_=1, zoepfe=False, h=.82, band=T, knick=.02):
    """Hoher spitzer Filzhut mit aufgeschlagenem Rand"""
    kopf64(k, haut, haar, bart_, zoepfe); lat(k, [(.103, .535), (.13, .552), (.116, .598)], rand, 8, (0, 0, -.006), PI / 8, cap=False, m=mt(rand), jit=.05); lat(k, [(.1, .575), (.078, .65)], band, 8, (0, 0, -.006), PI / 8, cap=False, m=mt(band)); lat(k, [(.078, .65), (.036, h - .05), (0, h)], c, 8, (0, 0, -.006 - knick), PI / 8, cap=False, m=mt(c))
def tuchhut(k, c=T, tuch_=WE, haut=H64, haar=SW_, bart_=1, zoepfe=False, h=.7, ende=True):
    """Spitze Kappe, breit mit Tuch umwickelt, Ende fällt in den Nacken"""
    kopf64(k, haut, haar, bart_, zoepfe); lat(k, [(.098, .53), (.124, .555), (.122, .59), (.085, .622)], [tint(tuch_, .93), tuch_, tuch_], 9, (0, 0, -.008), PI / 9, cap=False, jit=.05, m=mt(tuch_)); lat(k, [(.086, .615), (0, h)], c, 8, (0, 0, -.008), PI / 8, cap=False, m=mt(c)); ende and fl(k, [(-.03, .56, -.125), (.035, .56, -.125), (.045, .4, -.12), (-.02, .38, -.12)], tuch_)
def helm(k, c=EIS, ring=EIS2, haut=H64, haar=SW_, bart_=1, zier=GO, quasten=T, h=.8, gesicht=False, busch_=None, horn=False):
    """Spitzer geriefter Helm, Ringgeflecht fällt rundum auf die Schultern; horn = zwei Hörnerquasten seitlich oben"""
    kopf64(k, haut, haar, bart_, False, False); lat(k, [(.104, .55), (.103, .605), (.066, .69), (.02, h - .035)], [c, tint(c, 1.12), c], 8, (0, 0, -.004), PI / 8, cap=False, jit=.06); lat(k, [(.02, h - .035), (0, h + .035)], zier, 5, (0, 0, -.004), cap=False); lat(k, [(.11, .54), (.109, .57)], zier, 8, (0, 0, -.004), PI / 8, cap=False)
    a0 = .5 if gesicht else .78; n = 6; A = [a0 + i * (TAU - 2 * a0) / n for i in range(n + 1)]; two(k, [(math.sin(a) * r, y, math.cos(a) * r * .95 - .004) for r, y in ((.104, .55), (.112, .47), (.145, .395)) for a in A], [(j * 7 + i, j * 7 + 7 + i, j * 7 + 8 + i, j * 7 + 1 + i) for j in range(2) for i in range(n)], ring, jit=.02) if False else [two(k, [(math.sin(a) * r, y, math.cos(a) * r * .95 - .004) for r, y in q for a in A], [(i, 7 + i, 8 + i, 1 + i) for i in range(n)], cc) for q, cc in ((((.104, .55), (.112, .47)), ring), (((.112, .47), (.146, .395)), tint(ring, 1.12)))]
    if gesicht: two(k, [(-.052, .497, .088), (0, .502, .1), (.052, .497, .088), (.07, .41, .1), (0, .4, .115), (-.07, .41, .1)], [(0, 1, 4, 5), (1, 2, 3, 4)], ring)
    kiste(k, zier, (0, .492, .1), (.014, .085, .012)) if not gesicht else None
    if horn:
        for q in (1, -1): stange(k, zier, (q * .062, .66, 0), (q * .115, .735, -.005), .016, 4); schlauch(k, quasten, [(q * .115, .73, -.005), (q * .165, .76, -.02), (q * .195, .69, -.045), (q * .195, .58, -.06)], [.016, .036, .034, .004], 5, mt(quasten), anfang=True)
    if busch_: schlauch(k, busch_, [(0, h + .01, -.004), (0, h + .04, -.05), (0, h - .06, -.12), (0, h - .2, -.145)], [.016, .035, .032, .003], 4, mt(busch_))
def schleier(k, c=T, haut=HC64, haar=BR, band=GO):
    """Frauen: hohe Kappe mit Goldband, Schleiertuch über Schultern und Rücken"""
    head(k, haut, haar, hairs=False); fl(k, [(-.07, .56, .07), (0, .585, .084), (.07, .56, .07), (.06, .6, .055), (-.06, .6, .055)], haar); lat(k, [(.094, .585), (.09, .615)], band, 8, (0, 0, -.012), PI / 8, cap=False); lat(k, [(.09, .612), (.078, .675), (0, .69)], c, 8, (0, 0, -.012), PI / 8, m=mt(c)); n = 5; A = [1.05 + i * (TAU - 2.1) / n for i in range(n + 1)]; two(k, [(math.sin(a) * r, y, math.cos(a) * r * .9 - d) for r, y, d in ((.092, .6, .012), (.1, .47, .012), (.14, .3, .035)) for a in A], [(j * 6 + i, j * 6 + 6 + i, j * 6 + 7 + i, j * 6 + 1 + i) for j in range(2) for i in range(n)], WE); perle(k, TK, (0, .605, .083), .018)
# ---------- Schilde und Waffen ----------
def kalkan(k, p, ry, r=.115, C=(T, T), rand=GO, c=WE, n=10):
    """Rundschild mit achtstrahligem Stern"""
    rund(k, p, ry, r, C, rand, None, n, .022)
    with k.at(p, ry), k.at((0, 0, .02)): stern(k, r * .56, c, .004, KR if c == WE else T)
TROPF = [(-.62, .82), (-.98, .35), (-.9, -.15), (-.45, -.75), (0, -1.15), (.45, -.75), (.9, -.15), (.98, .35), (.62, .82), (0, 1)]
def setzschild(k, p, ry, w=.125, h=.2, rand=TK2):
    """Hoher Tropfenschild mit Stern und Flechtstreifen"""
    form(k, p, ry, [(x * w, y * h) for x, y in TROPF], T, rand, 1.1, .03)
    with k.at(p, ry), k.at((0, .03, .031)): stern(k, w * .52, WE, .003, TK)
def kilidsch(k, H, L=1., c=STA):
    """Kilidsch: gekrümmte Klinge, vorderes Drittel deutlich breiter mit Rückenschneide"""
    with k.at(H, 0, L, .5), k.at((0, 0, 0), -PI / 2 + .25): stange(k, LED2, (.012, -.055, 0), (-.004, .04, 0), .015, 4, anfang=True); kiste(k, GO, (0, .036, 0), (.115, .018, .024), ohne=()); perle(k, GO, (.018, -.06, 0), .02); plate(k, [(-.017, .055), (.02, .055), (.03, .2), (.02, .3), (.024, .33), (-.004, .43), (-.075, .52), (-.055, .4), (-.03, .3), (-.012, .2)], .013, c)
def spiess(k, H, L=.98, s=1., schweif_=None, low=-.26):
    """Spieß mit schlankem Rautenblatt, darunter Rosshaar"""
    b, a = schaft(k, H, L, low, HO, .0135); klinge_(k, b, a, [(-.012, -.04), (.012, -.04), (.034 * s, .06 * s), (0, .21 * s), (-.034 * s, .06 * s)], STA, .014); schweif_ and lat(k, [(.012, -.03), (.034, -.08), (.028, -.13), (.004, -.18)][::-1], schweif_, 5, b, cap=False, m=mt(schweif_))
def reiterlanze(k, H, L=1.2, low=-.35, wimpel=T, s=1., schweif_=None):
    """Lange Stoßlanze mit gezacktem Wimpel"""
    b, a = schaft(k, H, L, low, HO, .0135); klinge_(k, b, a, [(-.011, -.03), (.011, -.03), (.026 * s, .05 * s), (0, .18 * s), (-.026 * s, .05 * s)], STA, .013); x, y, z = b
    if wimpel: two(k, [(x, y - .05, z - .006), (x, y - .19, z - .02), (x - .015, y - .2, z - .15), (x + .01, y - .145, z - .13), (x - .02, y - .125, z - .27), (x + .01, y - .1, z - .13), (x - .015, y - .055, z - .16)], [(0, 1, 2, 3), (0, 3, 5), (3, 4, 5), (0, 5, 6)], wimpel, mt(wimpel))
    schweif_ and lat(k, [(.004, -.4), (.032, -.33), (.036, -.27), (.012, -.22)], schweif_, 5, b, cap=False, m=mt(schweif_))
def streitkolben(k, H, L=.36):
    """Rippenkolben mit Messingkopf"""
    with k.at(H, 0, 1, .45): stange(k, HO, (0, -.12, 0), (0, L, 0), .014, 5, anfang=True); lat(k, [(.02, L - .02), (.052, L + .02), (.052, L + .065), (.02, L + .105), (0, L + .125)], GO, 6, cap=False, jit=.12); [plate(k, [(.045, L), (.075, L + .03), (.075, L + .06), (.045, L + .09)], .01, STA) for _ in (0,)]; stange(k, T, (0, .05, 0), (0, .1, 0), .02, 5, m='t')
def tscharch(k, H, s=1., rad=False):
    """Tscharch: schwere Armbrust mit doppelt geschwungenem Hornbogen, rad = Winde mit Kurbelrad"""
    with k.at((H[0] - .02, H[1] + .03, H[2]), 0, s):
        kiste(k, HO, (0, -.025, .06), (.045, .05, .4), ohne=()); kiste(k, GO, (0, -.03, .2), (.05, .06, .03)); schlauch(k, [WE, KR, KR, KR, KR, WE], [(-.25, .02, .13), (-.2, .02, .105), (-.1, .02, .2), (0, .02, .22), (.1, .02, .2), (.2, .02, .105), (.25, .02, .13)], [.008, .015, .021, .023, .021, .015, .008], 4, anfang=True, ende=True); [stange(k, 0xf2ede0, (q * .245, .02, .13), (0, .035, -.0), .0045, 3) for q in (1, -1)]; stange(k, WE, (0, .036, .0), (0, .036, .25), .008, 3); k.cone(STA, (0, .036, .25), .018, .05, 4, (PI / 2, 0, 0))
        if rad: rohr(k, EIS2, (0, .0, -.08), .024, .09, 6, 1, (0, 0, PI / 2)) if False else (stange(k, EIS2, (-.055, .012, -.1), (.055, .012, -.1), .018, 6, anfang=True, ende=True), [k.beam(GO, (.058, .012 + a, -.1 + b), (.058, .012 - a, -.1 - b), .014, .014, 0) for a, b in ((.05, 0), (0, .05))])
def horn64(k, H):
    """Langes gebogenes Büffelhorn"""
    schlauch(k, [LED2, CR, LED2], [(H[0], H[1], H[2] - .02), (H[0] - .01, H[1] + .03, H[2] + .08), (H[0] - .02, H[1] + .1, H[2] + .16), (H[0] - .015, H[1] + .19, H[2] + .18)], [.011, .021, .034, .048], 6, ende=True); stange(k, GO, (H[0] - .008, H[1] + .022, H[2] + .055), (H[0] - .011, H[1] + .037, H[2] + .09), .027, 5)
def sternstab(k, H):
    """Heilerstab: Messingstern über gebundenen Kräutern, Licht"""
    x, y, z = stab_(k, H, .7, c=HO)
    for e in (1, -1):
        with k.at((x, y + .06, z), 0 if e > 0 else PI): stern(k, .088, GO, .005)
    licht(k, (x, y + .06, z + .01), .05); stange(k, T, (x, y - .09, z), (x, y - .03, z), .025, 5, m='t'); [fl(k, [(x + q * .012, y - .05, z), (x + q * .03, y - .05, z), (x + q * .06, y - .2, z - .02), (x + q * .03, y - .23, z - .02)], c, mt(c)) for q, c in ((1, T), (-1, TK))]
def arzneikorb(k, H): lat(k, [(.045, -.09), (.066, -.02)], 0xc79a58, 7, (H[0], H[1] - .02, H[2] + .03), cap=0x5c8a48); perle(k, KR, (H[0] - .02, H[1] - .02, H[2] + .04), .022); rohr(k, TK, (H[0] + .02, H[1] - .04, H[2] + .03), .02, .06, 5, .6, oben=True); schlauch(k, 0x8a5c30, [(H[0] - .06, H[1] - .04, H[2] + .03), (H[0], H[1] + .01, H[2] + .03), (H[0] + .06, H[1] - .04, H[2] + .03)], [.008] * 3, 3)
def fahne64(k, H):
    """Feldzeichen: Rossschweif unter Messingkugel, Banner in Spielerfarbe mit Bogen und Pfeil"""
    x, y, z = mast_(k, H, 1.2, c=HO, knauf=None); k.ball(GO, (x, y + .02, z), .04, 0); schlauch(k, PZ3, [(x, y - .01, z), (x + .05, y - .03, z - .04), (x + .075, y - .17, z - .06), (x + .07, y - .28, z - .06)], [.014, .034, .028, .003], 5); stange(k, HO, (x - .18, y - .08, z + .02), (x + .18, y - .08, z + .02), .012, 4, anfang=True, ende=True); tuch(k, x, y - .08, z, .33, .4, 'zungen', T, lambda k: bogenpfeil(k, .125), GO)
def feuerkugel(k, H, c=0xb5673a, r=1., docht=True):
    """Gebrannte Tonkugel mit geritztem Muster und Lunte"""
    x, y, z = H; p = (x, y - .035, z + .05); lat(k, [(.0, -.06 * r), (.05 * r, -.035 * r), (.064 * r, 0), (.05 * r, .036 * r), (.02 * r, .055 * r)], [c, T, c, tint(c, .85)], 7, p, cap=LED2); docht and (schlauch(k, ROPE, [(p[0], p[1] + .045 * r, p[2]), (p[0] + .012, p[1] + .085 * r, p[2] + .012)], [.009, .009], 3), k.ball(0xffb04a, (p[0] + .014, p[1] + .095 * r, p[2] + .014), .024, 0, m='g'))
# ---------- Pferde ----------
def knoten(k, c, p=(0, .53, -.28), s=1.):
    """Geknoteter Schweif: kurz geflochten, dicker Knoten mit farbiger Binde, kurzes Büschel"""
    x, y, z = p; schlauch(k, c, [(x, y, z), (x, y - .025, z - .07), (x, y - .09, z - .1)], [.034, .032, .03], 4); k.ball(c, (x, y - .125, z - .105), (.052 * s, .046 * s, .05 * s), 0, .06); rohr(k, T, (x, y - .185, z - .105), .03, .03, 5, 1, m='t'); lat(k, [(.012, -.29), (.046 * s, -.225), (.03, -.18)], c, 5, (x, y, z - .108), cap=False, jit=.08)
def steppenpferd(k, c=0x9a6236, mane=SW_, sock=None, maehne='kurz', dick=1.04, blesse=None):
    """Gedrungenes Steppenpferd mit Stehmähne und geknotetem Schweif (Körper wie schlank.pferd_s)"""
    for i, (x, z) in enumerate(((.075, .19), (-.075, .19), (.075, -.19), (-.075, -.19))):
        with k.part(f'leg{i}', (x, .36, z)): stange(k, c, (0, .03, 0), (0, -.17, 0), .05 * dick, 5, .66, anfang=True); stange(k, sock or tint(c, .88), (0, -.16, 0), (0, -.32, 0), .034 * dick, 4, .9); rohr(k, mane, (0, -.36, .004), .046 * dick, .05, 4, .8, ph=PI / 4, oben=True)
    d = dick; loft(k, c, [(0, .47, -.3, .05, .07), (0, .46, -.24, .115 * d, .12), (0, .44, -.06, .115 * d, .118 * d), (0, .46, .18, .112 * d, .128), (0, .5, .29, .05, .07)], 7); stange(k, c, (0, .5, .2), (0, .7, .36), .085 * d, 6, .7, ende=True); k.rod(c, (0, .735, .33), (0, .655, .52), .062, 6, .66); [rohr(k, c, (q * .035, .765, .33), .022, .06, 4, 1e-5) for q in (1, -1)]; blesse and fl(k, [(-.018, .795, .37), (.018, .795, .37), (.012, .712, .515), (-.012, .712, .515)], blesse)
    two(k, [(0, .56, .13), (0, .68, .18), (0, .845, .3), (0, .835, .37), (0, .72, .32)], [(0, 1, 2, 3, 4)], mane) if maehne == 'kurz' else (two(k, [(0, .5, .12), (0, .62, .17), (0, .8, .31), (0, .79, .38), (0, .7, .32), (0, .56, .2)], [(0, 1, 2, 3, 4, 5)], mane), two(k, [(.02, .8, .32), (.075, .7, .24), (.085, .58, .2), (.02, .6, .2)], [(0, 1, 2, 3)], mane))
    knoten(k, mane); return SY
def satteldecke(k, saum=GO, low=.3, stern_=True, Z=((-.2, .115), (.14, .125))):
    """Sattelteppich mit Stern an den Flanken"""
    decke(k, list(Z), low, T, saum); w = Z[0][1] + .031
    if stern_:
        for q in (1, -1):
            with k.at((q * (w + .012), low + .085, -.09), q * PI / 2, 1, -.1): stern(k, .042, WE, .004)
def halbbarde(k, c=EIS, c2=EIS2):
    """Halbe Pferdedecke aus Lamellen: Brust und Hals bis zum Sattel, drei Plattenreihen"""
    for i in range(3):
        y = .53 - i * .085; q = c if i % 2 == 0 else c2; g = .008 * i; A = [(-.15 - g, .08), (-.152 - g, .2), (-.085 - g, .325 + g), (.085 + g, .325 + g), (.152 + g, .2), (.15 + g, .08)]; two(k, [(x * (.9 if i == 0 else 1), y, z) for x, z in A] + [(x * 1.03, y - .092, z + (.004 if z > .3 else 0)) for x, z in A], [(j, j + 1, j + 7, j + 6) for j in range(5)], q)
    stange(k, c, (0, .5, .21), (0, .7, .365), .094, 6, .72); two(k, [(-.156, .368, .078), (-.158, .368, .2), (-.09, .368, .336), (.09, .368, .336), (.158, .368, .2), (.156, .368, .078), (.16, .33, .078), (.162, .33, .2), (.092, .33, .345), (-.092, .33, .345), (-.162, .33, .2), (-.16, .33, .078)], [(0, 1, 10, 11), (1, 2, 9, 10), (2, 3, 8, 9), (3, 4, 7, 8), (4, 5, 6, 7)], T, 't') if False else None
def ross64(k, c=0x9a6236, mane=SW_, saum=GO, zeug=KR, low=.3, quast=3, stern_=True, lang=False, **kw):
    """Steppenpferd mit Sattelteppich, Quastenzeug und Knotenschweif"""
    steppenpferd(k, c, mane, **kw)
    if lang: decke(k, LANG, .25, T, saum, None); brust(k, T, .25)
    else: satteldecke(k, saum, low, stern_)
    zaum(k, zeug, GO); lang or gurt(k, zeug, quast and T, quast); return SY
bn = lambda c, s=LED2, w=1., wd=None: lambda k: hose(k, c, s, w, wd)
st = lambda c, s=LED, cuff=None: lambda k: bootlegs(k, c, s, cuff)
AS = lambda c=T, z=GO, w=1.04, f=None, haut=None: a_(c, f, w, z and oberarm_s(z), haut)      # Schmuckband am Oberarm (Tiraz)
def oberarm_s(c, w=1.): return lambda k, s, E, H: (lambda p, q: stange(k, c, p + (q - p) * .4, p + (q - p) * .72, .0455 * w, 5, .98, m=mt(c)))(V3((0, .012, 0)), V3(E))
def panzerarm(c=EIS, w=1.06, haut=None): return a_(T, None, w, lambda k, s, E, H: (lambda p, q: stange(k, c, p + (q - p) * .25, p + (q - p) * .8, .036 * w, 5, 1.08))(V3(E), V3(H)), haut)
V64 = Volk(64, H64,
    bein={'*': st(KR), 'worker': bn(CR, LED2, 1.1, LED2), 'worker_1': bn(KO, LED2, 1.05), 'spear': bn(CR, LED, 1.12, LED), 'spear_1': st(KR, LED2, GO), 'sword': st(KO), 'sword_1': st(KR, EIS2, EIS), 'archer': bn(KO, LED), 'archer_1': st(KR, LED, GO), 'xbow': bn(LED, LED2, 1.06, LED2), 'healer': bn(WE, KR), 'banner': st(KO, GO, GO),
          'gunner': bn(LED, LED2, 1.02), 'musk': st(KO, LED2), 'skirm': bn(PZ2, LED2, 1.04, CR), 'gren': bn(LED2, LED, 1.06), 'keg': bn(CR, LED2, 1.12, LED2)},
    arm={'*': AS(), 'worker': a_(CR, None, 1.08), 'worker_1': a_(WE, None, 1.06, None, HC64), 'scout': AS(T, CR), 'spear': a_(CR, None, 1.06, oberarm_s(KR), HB64), 'spear_1': panzerarm(EIS2, 1.05), 'sword': AS(), 'sword_1': panzerarm(EIS, 1.08, HB64), 'archer': AS(T, CR, 1.03, None, HB64), 'archer_1': AS(), 'xbow': a_(CR, None, 1.06, oberarm_s(T), HD64), 'healer': a_(WE, None, 1.1, oberarm_s(GO)), 'banner': AS(), 'knight': panzerarm(EIS2, 1.08), 'rider': AS(T, CR, 1.04, None, HB64), 'rider_1': panzerarm(EIS),
         'gunner': AS(T, LED, 1.02, None, HB64), 'musk': AS(T, WE), 'skirm': a_(PZ4, None, 1.08), 'gren': a_(LED, None, 1.08, stulpe(T, 1.12, .3, .6), HB64), 'keg': a_(HD64, None, 1.06, stulpe(LED, 1.1), HD64), 'drag': AS(T, GO)},
    rumpf={'*': lambda k: kaftan(k), 'worker': lambda k: kittel(k), 'worker_1': lambda k: (kittel(k, T, WE, 1., KR, KO), schuerze(k, OK, .12, .15, .1, .112)), 'scout': lambda k: kaftan(k, T, CR, .98, False, saum=False), 'spear': lambda k: kaftan(k, T, CR, 1.02, False, LED2, None, True, T),
           'spear_1': lambda k: (kaftan(k, T, GO, 1.03, True), lamellen(k, 0xb08a52, 0x8c6838, 1.05, 4, False, KR)), 'sword': lambda k: (kaftan(k), saebel_s(k)), 'sword_1': lambda k: (kaftan(k, T, GO, 1.04, False), lamellen(k, EIS, EIS2, 1.07), schulterlappen(k)), 'archer': lambda k: kaftan(k, T, CR, .98, True, KR), 'archer_1': lambda k: kaftan(k, T, GO, 1.02, True, LED2, PZ),
           'xbow': lambda k: kaftan(k, T, KR, 1.02, False), 'healer': lambda k: (kaftan(k, WE, T, 1., True, T), schuerze(k, T, .1, .16, .07, .137)), 'banner': lambda k: kaftan(k, T, GO, 1.04, True, KR, PZ),
           'knight': lambda k: (kaftan(k, T, GO, 1.04, False, saum=False), lamellen(k, EIS2, 0x565e66, 1.07, 4, False)), 'rider': lambda k: kaftan(k, T, KR, 1., False, saum=False), 'rider_1': lambda k: (kaftan(k, T, GO, 1.03, False, saum=False), lamellen(k, EIS, EIS2, 1.05, 4, False)),
           'gunner': lambda k: (kaftan(k, T, LED, 1.03, False), strap(k, 1, LED, .028, f=1.06), tasche(k, LED, -1)), 'musk': lambda k: (kaftan(k, T, WE, 1.02, True, WE), strap(k, 1, LED2, .026, f=1.08), kiste(k, LED2, (.1, .15, -.05), (.06, .07, .08))), 'skirm': lambda k: (kittel(k, T, PZ4, 1., LED), strap(k, -1, LED, .026, f=1.05)),
           'gren': lambda k: (kaftan(k, T, KR, 1.06, False), schuerze(k, LED, .14, .26, .09, .12), strap(k, 1, LED2, .026, f=1.1)), 'drag': lambda k: (kaftan(k, T, WE, 1.02, False, saum=False), strap(k, 1, WE, .026, f=1.08)), 'keg': lambda k: (kittel(k, T, HD64, 1.06, LED), schuerze(k, LED, .14, .16, .1, .13))},
    kopf={'*': lambda k: scharbusch(k), 'worker': lambda k: spitzhut(k, CR, T, HB64, SW_, 2, False, .74, CR), 'worker_1': lambda k: schleier(k), 'scout': lambda k: zottel(k, PZ2, H64, BR, 2, False, .7, .94), 'spear': lambda k: spitzhut(k, WE, PZ, HB64, SW_, 2, False, .84), 'spear_1': lambda k: helm(k, 0xc49a5a, EIS2, H64, BR, 1, STA), 'sword': lambda k: scharbusch(k, PZ, T, H64, SW_, 1, True), 'sword_1': lambda k: helm(k, EIS, EIS2, HB64, SW_, 1, GO, busch_=T),
          'archer': lambda k: scharbusch(k, PZ2, T, HB64, SW_, 2, False), 'archer_1': lambda k: scharbusch(k, PZ3, T, H64, BR, 1, True, .7, WE), 'xbow': lambda k: tuchhut(k, KR, CR, HD64, SW_, 3), 'healer': lambda k: tuchhut(k, T, WE, H64, GR, 3, False, .74), 'banner': lambda k: scharbusch(k, PZ3, T, HC64, RB, 2, True, .7, None), 'knight': lambda k: helm(k, EIS2, EIS, H64, SW_, 1, GO, h=.8, gesicht=True, busch_=T), 'rider': lambda k: zottel(k, PZ, HB64, SW_, 2, True, .72, .96), 'rider_1': lambda k: helm(k, EIS, EIS2, H64, BR, 1, GO, busch_=KR),
          'gunner': lambda k: tuchhut(k, T, OK, HB64, SW_, 1), 'musk': lambda k: spitzhut(k, T, PZ3, H64, SW_, 1, False, .8, WE), 'skirm': lambda k: zottel(k, PZ2, HC64, RB, 2, False, .67, .9), 'gren': lambda k: helm(k, 0xa8743e, EIS2, HB64, SW_, 3, STA, h=.74), 'drag': lambda k: scharbusch(k, PZ2, T, HB64, SW_, 1, True, .7, WE), 'keg': lambda k: tuchhut(k, CR, KR, HD64, SW_, 0)},
    ruecken={'*': lambda k: None, 'worker': lambda k: ruecklast(k, 0xcfa04e, (.17, .13, .08), .26), 'spear': lambda k: filzmantel(k, PZ4, .22), 'spear_1': lambda k: mantel(k, T, TK, .3), 'sword': lambda k: None, 'sword_1': lambda k: mantel(k, T, GO, .31), 'archer': lambda k: koecher(k, 3), 'archer_1': lambda k: (koecher(k, 4), bogenfutteral(k)), 'banner': lambda k: mantel(k, T, GO, .32, .135), 'knight': lambda k: mantel(k, T, GO, .29),
             'rider': lambda k: koecher(k, 3), 'rider_1': lambda k: koecher(k, 3), 'scout': lambda k: koecher(k, 3, LED), 'musk': lambda k: ruecklast(k, LED, (.15, .13, .06), .25), 'skirm': lambda k: (kiste(k, LED, (-.03, .16, -.13), (.14, .12, .06)), stange(k, KR, (-.09, .37, -.12), (.09, .37, -.12), .036, 6, anfang=True, ende=True)), 'xbow': lambda k: kiste(k, LED, (.12, .1, -.05), (.05, .16, .08))},
    schild={'*': lambda k, p, ry: kalkan(k, p, ry, .11), 'spear': lambda k, p, ry: kalkan(k, p, -.35, .125, (T,), PZ, WE), 'spear_1': lambda k, p, ry: setzschild(k, p, -.35), 'sword': lambda k, p, ry: kalkan(k, p, -.35, .12), 'sword_1': lambda k, p, ry: kalkan(k, p, -.35, .135, (T, T), EIS, GO), 'rider_1': lambda k, p, ry: kalkan(k, p, ry, .125), 'knight': lambda k, p, ry: kalkan(k, p, ry, .13, (T,), EIS, GO)},
    speer={'*': spiess, 'spear_1': lambda k, H: spiess(k, H, 1.12, 1.15, KR), 'rider': lambda k, H: reiterlanze(k, H, 1.1, -.3), 'rider_1': lambda k, H: reiterlanze(k, H, 1.3, -.38, T, 1.1)}, klinge={'*': kilidsch, 'sword_1': lambda k, H: kilidsch(k, H, 1.15)}, lanze=lambda k, H: reiterlanze(k, H, 1.5, -.48, T, 1.3),
    bogen={'*': dict(L=.28, wood=0x9a4a2a, rec=True, tip=WE), 'archer_1': dict(L=.31, wood=0x7a2f22, rec=True, tip=GO)}, armbrust=tscharch, signal=horn64, stab=sternstab, linke={'healer': arzneikorb, '*': lambda k, H: None}, fahne=fahne64, bombe=feuerkugel,
    gewehr={'gunner': dict(L=.5, r=.022, lunte=True, stock=HO, metal=0x9a7a48), 'musk': dict(L=.74, r=.0145, lunte=True, stock=0x7a4426), 'skirm': dict(L=.86, r=.0125, stock=0x5a3420), 'drag': dict(L=.44, r=.016, stock=0x7a4426)},
    fass=lambda k: (lat(k, [(.088, 0), (.122, .07), (.122, .15), (.088, .225)], [HO, T, HO], 9, cap=LED2), [lat(k, [(.125, y), (.125, y + .016)], GO, 9, cap=False) for y in (.055, .15)], funke(k, LUNTE)),
    ross={'*': ross64, 'scout': lambda k: ross64(k, 0xc99a5c, 0x3a281c, CR, LED, .34, 0, False), 'rider': lambda k: ross64(k, 0x74452a, SW_, KR), 'rider_1': lambda k: ross64(k, 0xcfc6b8, 0x6d665e, GO), 'knight': lambda k: (ross64(k, 0x3a2820, 0x17110e, GO, KR, lang=True), rossstirn(k, EIS2))[0], 'drag': lambda k: ross64(k, 0x8a5630, SW_, WE, sock=WE)},
    sitz={'*': (KR, LED), 'scout': (CR, LED2), 'rider': (KO, LED), 'rider_1': (KR, LED2), 'knight': (EIS2, EIS2), 'drag': (KO, LED2)})
G64 = globals()
# ====================================================================== eigene Einheit: Ghulam zu Pferd
def reflex(k, H, L=.33, c=0x8a2f22, neig=.22):
    """Reflexbogen: stark geschwungene Arme, helle Enden schnellen nach vorn"""
    with k.at(H, 0, 1.12, 0, neig): R = [(0, -L, -.045), (0, -L * .8, -.085), (0, -L * .42, .035), (0, 0, .0), (0, L * .42, .035), (0, L * .8, -.085), (0, L, -.045)]; schlauch(k, [WE, c, c, c, c, WE], R, [.009, .017, .024, .02, .024, .017, .009], 4, anfang=True, ende=True); stange(k, 0xf2ede0, R[0], R[-1], .0045, 3); stange(k, GO, (0, -.03, .003), (0, .03, .003), .026, 5)
def sattelsaebel(k):
    """Kilidsch am Sattel: Scheide schräg an der linken Flanke, Griff ragt vor dem Knie hoch"""
    schlauch(k, LED2, [(.2, .57, .06), (.205, .47, -.1), (.212, .42, -.27)], [.02, .021, .024], 5, ende=True); stange(k, GO, (.2, .555, .035), (.2, .585, .085), .026, 5, anfang=True, ende=True); stange(k, 0xf2ede0, (.2, .58, .078), (.196, .64, .13), .014, 4); perle(k, GO, (.195, .65, .138), .021); [stange(k, GO, a, b, .0245, 5) for a, b in (((.204, .487, -.072), (.206, .463, -.115)),)]
def bogenreiter(k, haut, z=GO, L=.33, c=0x8a2f22):
    S = oberarm_s(z); arms(k, lambda k: (bowR(k, T, 't', haut), S(k, 1, (.055, -.075, -.015), (-.035, -.05, .085))), lambda k: (reflex(k, arm(k, -1, T, 't', haut, E=(-.03, -.05, .08), H=(-.005, -.04, .19)), L, c), S(k, -1, (-.03, -.05, .08), (-.005, -.04, .19))), SY, SZ_)
def u_f64(k):
    """Ghulam zu Pferd: Lamellenpanzer, spitzer Helm mit Ringschutz und zwei Hörnerquasten, halbe Pferdedecke aus Lamellen, Bogen in der Hand, Kilidsch am Sattel"""
    steppenpferd(k, 0xd8d0c4, 0x4a4038); satteldecke(k, GO, .31, True, ((-.24, .118), (.09, .125))); halbbarde(k); zaum(k, KR, GO); sattelsaebel(k)
    with k.at((0, SY, SZ_)): kaftan(k, T, GO, 1.03, False, saum=False); lamellen(k, EIS, EIS2, 1.06, 4, False); schulterlappen(k); helm(k, EIS, EIS2, H64, SW_, 1, GO, T, .82, horn=True); rlegs(k, KR, EIS2); koecher(k, 4)
    bogenreiter(k, H64)
def g64(k):
    """Leibgardist: hoher Scharbusch aus schwarzem Lamm, große Goldagraffe, drei Reiherfedern"""
    kopf64(k, HC64, BR, 1, True); lat(k, [(.1, .53), (.128, .56), (.12, .7), (.09, .73)], PZ3, 9, (0, 0, -.006), PI / 9, cap=False, jit=.12); lat(k, [(.09, .725), (.06, .8), (0, .83)], T, 8, (0, 0, -.006), PI / 8, m='t'); fl(k, [(-.085, .58, .115), (.085, .58, .115), (0, .82, .095)], GO)
    with k.at((0, .655, .112), 0, 1, -.09): stern(k, .042, T, .006, WE)
    [fl(k, [(q * .02, .79, .08), (q * .06 + .02, .91, .06), (q * .1, 1.0 - abs(q) * .05, .02), (q * .06 - .02, .91, .06)], WE if q else T, mt(T) if q == 0 else 'v') for q in (-1, 0, 1)]
SPAET = copy.copy(V64); SPAET.rumpf = {**V64.rumpf, 'knight': lambda k: kaftan(k, T, GO, 1.03, False, saum=False), 'sword_1': lambda k: kaftan(k, T, GO, 1.03, True, LED2)}; SPAET.sitz = {**V64.sitz, 'knight': (KR, LED2)}; SPAET.arm = {**V64.arm, 'sword_1': AS()}      # Gardist ohne Lamellen, der Kürassier bekommt den Panzer aus spaet.py
ALL = {n: U(sparsam(figur(V64, r), G64)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f64{'_1' if r.endswith('_1') else ''}"]} | {'u_f64': U(sparsam(u_f64, G64))} | spaete(SPAET, g64, EIS, WE, G64)
