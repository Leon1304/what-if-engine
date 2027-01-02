# Ausrüstung im neuen Bildstil: kleine Zusätze, die js/gear.js über die Truppen aller Völker legt. Tracht, Gesicht und Kopfbedeckung bleiben frei.
#   Blender -b --factory-startup --python bannermark/blender/stil_ausruestung.py      danach: node bannermark/tools/pack.mjs sk
#   … -- bild.png [fern] k_plate_a k_mail_a …      nur ansehen, an einer Musterfigur
# k_plate_<stil>_<1–5> Schulterstücke (armR, armL), Brustzier (rock), Beinreif (leg0, leg1)     · Forschung Schutz gegen Hiebe
# k_mail_<stil>_<1–5>  Kragen auf den Schultern (Rumpf), Gürtel mit Hüftplatten (rock)          · Forschung Schutz gegen Geschosse
# k_rang_<stil>_<1–5>  Schärpe mit Abzeichen (Rumpf), Umhang (rock), der mit der Stufe länger wird · Truppenstufe
# k_rf_<a|h>_<3–5> Rückenfahne · k_ross_<a|h>_<1–5> Vorderzeug (Rumpf) und Kruppendecke (rock) · k_ele_<1–5> Elefantenschmuck · k_war_<1–5> Heckflagge, Nullpunkt = Fuß des Stocks
# Teile sind Gruppen, die js/gear.js je Figur ausblendet, wo nichts sitzt. Gebaut wird in den Maßen von stil.py ohne UP (Schulter y .495), gear.js rückt an die Figur: fern als st_k_…, nah als sh_k_…
import sys, os, math; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from stilkit import *
S.GOLD = M_GOLD; MATT, BLANK, EISEN, SILBER, TUERKIS, KNOCHEN, RINDE, BLATT, BLATT2, DUNKEL, LACK, ROTLACK = 0x76818d, 0x8e99a5, STAHL2, 0xc4ccd6, 0x2fa39a, 0xeee4cc, 0x6b4a30, 0x5f8a3a, 0x86a848, 0x35303a, 0x2c2a33, 0x9c2e26
# Stufe 1–5 je Stil: (Fläche, Zweitton, Rand)
F_ = {'a': [(LED, LED2, LED3), (EISEN, LED2, EISEN), (MATT, EISEN, LED2), (BLANK, MATT, M_GOLD), (BLANK, T, M_GOLD)],                                   # Europa: Leder, Eisen, Stahl, Gold
      'b': [(LED3, WEISS, LED2), (M_KUPFER, WEISS, LED2), (M_BRONZE, LED2, M_KUPFER), (M_BRONZE, ROT, BLANK), (M_GOLD, T, BLANK)],                         # Antike: Leder, Bronze
      'l': [(LED2, LED3, LED3), (0x4b4d57, LED2, T), (LACK, T, M_BRONZE), (ROTLACK, LACK, M_GOLD), (LACK, M_GOLD, M_GOLD)],                                  # Ostasien: Lamellen, Lack, Schnüre
      'o': [(LED, WEISS, LED3), (EISEN, LED2, M_BRONZE), (MATT, ROT, M_BRONZE), (BLANK, ROT, M_GOLD), (M_GOLD, TUERKIS, BLANK)],                         # Orient: Spiegelplatten, Seide
      'n': [(FELL_BRAUN, LED2, LED3), (FELL_BRAUN, LED2, EISEN), (FELL_GRAU, LED2, STAHL), (FELL_GRAU, BLANK, M_BRONZE), (FELL_HELL, BLANK, M_GOLD)],      # Norden und Steppe: Fell, Eisen
      'h': [(LED3, WEISS, LED), (WEISS, ROT, LED3), (T, WEISS, ROT), (TUERKIS, WEISS, M_KUPFER), (TUERKIS, KNOCHEN, M_GOLD)],                              # Perlen, Baumwolle, Federn
      'p': [(STROH, LED2, LED2), (STROH, KNOCHEN, LED2), (ROT, KNOCHEN, LED2), (ROT, 0xe8c04a, KNOCHEN), (0xe8c04a, ROT, KNOCHEN)],                          # Südsee: Flechtwerk, Federn, Bein, Grünstein
      'w': [(RINDE, BLATT, BLATT), (RINDE, BLATT, BLATT2), (BLATT, RINDE, BLATT2), (BLATT, BLATT2, 0xd99a3a), (BLATT2, BLATT, 0xf0c050)],                  # Wald: Rinde, Laub, Bernstein
      'u': [(T, WEISS, WEISS), (T, WEISS, MESSING), (WEISS, T, MESSING), (M_GOLD, T, M_GOLD), (M_GOLD, WEISS, M_GOLD)],                                    # Uniform: Schulterklappen, Fransen, Ringkragen
      's': [(DUNKEL, LED2, LED2), (DUNKEL, LED2, EISEN), (DUNKEL, EISEN, STAHL), (DUNKEL, T, SILBER), (DUNKEL, T, BLANK)]}                                 # Schatten, Ärzte: dunkles Leder, Silber
seiten_ = ((1, 'armR'), (-1, 'armL'))
def eck(w, h): return [(-w, -h), (w, -h), (w, h), (-w, h)]
def tafel(w, h): return [(-w * .45, -h), (w * .45, -h), (w, -h * .35), (w * .92, h), (-w * .92, h), (-w, -h * .35)]      # Schildform
def rund(r, n=10): n = q(n, 6); return [(math.cos(i / n * TAU) * r, math.sin(i / n * TAU) * r) for i in range(n)]
def blatt_(w, l): return [(0, -l), (w, -l * .45), (w * .8, l * .25), (0, l * .4), (-w * .8, l * .25), (-w, -l * .45)]
def auf(k, c, O, d, p, r=(0, 0, 0), rand=None, wolb=.008, br=1.16):
    """Platte mit Rand dahinter"""
    rand and platte(k, rand, [(x * br, y * br) for x, y in O], d * .7, (p[0], p[1], p[2]), r, wolb * .6, mt(rand)); platte(k, c, O, d, (p[0] + math.sin(r[1]) * d * .45, p[1], p[2] + math.cos(r[1]) * d * .45), r, wolb, mt(c))
# ---------- Schulterstücke: sitzen auf der Armkugel (Halbmesser .053; eigene Platten der Figur bis .077) und drehen mit dem Arm ----------
def kappe(k, s, c, rand, r=.072, lagen=1, hoch=.05, c2=None, mitte=None):
    """Flache Schale mit vorstehendem Rand, darunter Schienen; mitte = Kuppe in zweiter Farbe"""
    if not FEIN[0]: lagen = min(lagen, 2)
    def ring(R, y, cc): dreh(k, cc, [(R * 1.06, y - .004), (R * 1.03, y + .01)] if not FEIN[0] else [(R * .97, y - .006), (R * 1.07, y - .003), (R * 1.06, y + .006), (R * .95, y + .012)], 18, mt(cc), s=(1, 1, 1.06), g=(.9, 1.1))
    with k.at((s * .007, .01, 0), 0, 1, 0, -s * .45):
        cc = mitte or c; dreh(k, c, [(r, -.014), (r * .95, .012), (r * .78, hoch * .72)][::1 if FEIN[0] else 2], 18, mt(c), s=(1, 1, 1.06), g=(.82, 1.1)); dreh(k, cc, [(r * .78, hoch * .72), (r * .45, hoch * .95), (0, hoch)][::1 if FEIN[0] else 2], 18, mt(cc), s=(1, 1, 1.06), g=(1., 1.1)); mitte and FEIN[0] and dreh(k, rand, [(r * .8, hoch * .68), (r * .81, hoch * .78), (r * .74, hoch * .82)], 18, mt(rand), s=(1, 1, 1.06))
        for i in range(1, lagen): dreh(k, c2 or c, [(r * (1.06 + .03 * i), -.016 - .021 * i), (r * 1.0, -.01 - .021 * (i - 1))], 18, mt(c2 or c), s=(1, 1, 1.05), g=(.7, .95))
        ring(r * (1 + .05 * (lagen - 1)), -.014 - .021 * (lagen - 1), rand)
def haenger(k, s, C, n, L, r=.078, w=.014, form=None, y=-.03, spitz=True):
    """Streifen, Federn oder Blätter, die außen vom Schulterstück fallen"""
    for i in range(n): a = s * (PI / 2 + (i - (n - 1) / 2) * 2.0 / max(1, n - 1 or 1) * .8); c = C[i % len(C)]; O = form or ([(-w, 0), (-w, -L * .8), (0, -L), (w, -L * .8), (w, 0)] if spitz else [(-w, 0), (-w, -L), (w, -L), (w, 0)]); platte(k, c, O, .009, (math.sin(a) * r + s * .006, y, math.cos(a) * r), (-.16, a, 0), .002, mt(c))
def schulter_(stil, n, k, s):
    c, d, e = F_[stil][n - 1]; r = .0635 + .0015 * n
    if stil == 'a': kappe(k, s, c, e, r, (1, 1, 2, 2, 3)[n - 1], .034 + .002 * n, mitte=T if n == 5 else None)
    elif stil == 'b': kappe(k, s, c, e, r, 1, .034 + .002 * n, mitte=T if n == 5 else None); n > 1 and haenger(k, s, (d, d if n < 4 else WEISS), q(5, 3) if n < 4 else q(6, 4), .045 + .006 * n, r, .0135 if FEIN[0] else .019)
    elif stil == 'l':                                                                    # Sode: Reihen aus Lamellen, außen am Arm
        kappe(k, s, c, e, r * .98, 1, .038)
        for j in range((1, 2, 2, 3, 3)[n - 1]): w = .05 + .004 * j + .002 * n; platte(k, (c, d)[j % 2] if n != 3 else (c, c)[j % 2], [(-w, -.021), (w, -.021), (w * .97, .016), (-w * .97, .016)], .013, (s * (.066 + .007 * j), -.018 - .031 * j, 0), (-.16, s * PI / 2, 0), .006, mt((c, d)[j % 2] if n != 3 else c)); n > 1 and platte(k, e, eck(w, .0045), .016, (s * (.07 + .007 * j), -.0375 - .031 * j, 0), (-.16, s * PI / 2, 0), .003, mt(e))
    elif stil == 'o': kappe(k, s, c, e, r, 2 if n > 3 else 1, .035 + .002 * n); auf(k, e if n > 2 else c, rund(.026 + .002 * n), .01, (s * .061, .02, .0), (-.55, s * PI / 2, 0), d, .008, 1.25); n > 2 and haenger(k, s, (d,), q(5, 3), .05, r, .008 if FEIN[0] else .013)
    elif stil == 'n': kugel(k, c, (s * .006, .012, 0), (.06 + .0015 * n, .04 + .0015 * n, .063 + .0015 * n), 13); rohr(k, c, [(s * .008, .005, 0, .064, .068), (s * .016, -.028, 0, .071, .075), (s * .018, -.05, 0, .064, .069)], 14, 1, 'v', (1.1, .7), (False, False), fold=lambda t, h: 1 + .1 * t * math.cos(h * 6)); n > 1 and auf(k, e, rund(.024 + .0025 * n), .012, (s * .062, .026, .012), (-.7, s * PI / 2, 0), d if n > 3 else None, .01, 1.22)
    elif stil == 'h':
        for j in range((1, 2, 2, 2, 3)[n - 1]):
            with k.at((s * .007, .01, 0), 0, 1, 0, -s * .42): dreh(k, (c, d, e)[j], [(r * (.94 - .2 * j), -.012 + .022 * j), (r * (1.02 - .2 * j), -.006 + .022 * j), (r * (.95 - .2 * j), .016 + .018 * j), (r * (.72 - .22 * j), .03 + .016 * j)], 18, mt((c, d, e)[j]), s=(1, 1, 1.07), g=(.8, 1.15))
        n > 1 and haenger(k, s, ((d,), (d, e), (WEISS, T), (WEISS, ROT, T), (WEISS, T, 0xe8c04a))[n - 1], q(6, 3), .05 + .008 * n, r, .011 if FEIN[0] else .018)
    elif stil == 'p':
        with k.at((s * .007, .01, 0), 0, 1, 0, -s * .42): dreh(k, [e, c, c], [(r, -.02), (r * 1.03, -.008), (r * .86, .022), (r * .5, .048)], 18, mt(c), s=(1, 1, 1.07), g=(.8, 1.15), defo=(lambda h, R, y: (R * (1 + .03 * math.cos(h * 9)), y)))
        n > 1 and haenger(k, s, (c, d) if n > 2 else (d,), q(7, 4), .035 + .009 * n, r, .013 if FEIN[0] else .018)
    elif stil == 'w': kappe(k, s, RINDE if n < 4 else c, e, r, 1, .048); n > 1 and haenger(k, s, (d if n < 3 else c, e if n < 4 else BLATT2), q(5, 3), 0, r * .98, form=blatt_(.024 + .001 * n, .045 + .004 * n), y=-.012)
    elif stil == 'u':
        platte(k, c, [(-.03, -.045), (.03, -.045), (.03, .035), (0, .05), (-.03, .035)], .012, (s * .012, .052, 0), (-PI / 2, -s * PI / 2, 0), .006, mt(c)) if n < 3 else None; n == 2 and platte(k, e, eck(.032, .007), .016, (s * .04, .05, 0), (-PI / 2, -s * PI / 2, 0))
        if n > 2:
            with k.at((s * .008, .03, 0), 0, 1, 0, -s * .3): dreh(k, [e, c, c], [(.056, 0), (.066 + .001 * n, .008), (.052, .024), (0, .03)], 16, mt(c), g=(.9, 1.1)); n > 3 and dreh(k, tint(e, .85), [(.072, -.03 - .004 * n), (.062, .004)], 18, defo=lambda h, R, y: (R * (1 + .05 * math.cos(h * 14) * (y < 0)), y))
    else: kappe(k, s, c, e, r, (1, 2, 2, 3, 3)[n - 1], .038, c2=d if n in (3,) else None); n > 3 and auf(k, T, rund(.016), .008, (s * .062, .026, 0), (-.7, s * PI / 2, 0), e, .004, 1.35)
def brustzier(stil, n, k):
    """Zeichen auf der Brust unter dem Bart: höchstens handgroß"""
    c, d, e = F_[stil][n - 1]; z = .097; p = (0, .4, z); R = (-.05, 0, 0)
    if n == 1: return
    gurt = lambda cc: [platte(k, cc, eck(.008, .052), .007, (s * .048, .43, z - .016), (-.1, s * .35, -s * .62), .0, mt(cc)) for s in (1, -1)]
    if stil == 'a': gurt(LED2); auf(k, c, tafel(.022 + .004 * n, .022 + .0045 * n), .01, p, R, e if n > 2 else None, .012); n > 3 and platte(k, T if n == 4 else M_GOLD, stern(.02 if n == 4 else .026)[::-1], .008, (0, .402, z + .024), R, .004, 't' if n == 4 else 'v')
    elif stil == 'b': gurt(d if n < 5 else LED2); auf(k, c, rund(.022 + .0038 * n, 14), .01, p, R, e, .014); n > 3 and platte(k, d, rund(.018), .008, (0, .398, z + .022), R, .006, mt(d))
    elif stil == 'l':
        for j in range(2 if n < 4 else 3): w = .05 + .003 * n - .006 * j; platte(k, c if j % 2 == 0 else d, eck(w, .0125), .011, (0, .424 - .027 * j, z - .001 * j), R, .008, mt(c if j % 2 == 0 else d))
        n > 2 and platte(k, e, rund(.014 + .002 * n), .01, (0, .412, z + .012), R, .005, mt(e))
    elif stil == 'o': gurt(ROT if n > 2 else LED2); auf(k, c, eck(.02 + .0038 * n, .02 + .0035 * n), .01, p, R, e, .01, 1.18); n > 2 and platte(k, d, rund(.012 + .002 * n), .008, (0, .398, z + .02), R, .006, mt(d))
    elif stil == 'n': gurt(LED2); auf(k, e, rund(.022 + .004 * n, 12), .012, p, R, LED2 if n < 4 else d, .012); n > 3 and kugel(k, ROT, (0, .398, z + .024), (.012, .012, .008), 8)
    elif stil == 'h':                                                                       # Röhrenperlen in Reihen
        for j in range(n): platte(k, (KNOCHEN, c)[j % 2] if n != 3 else (KNOCHEN, T)[j % 2], eck(.046 + .002 * n - .003 * j, .0062), .009, (0, .428 - .0165 * j, z + .001), R, .006, 't' if n == 3 and j % 2 else mt((KNOCHEN, c)[j % 2]))
        n > 3 and platte(k, e, rund(.016), .01, (0, .428 - .0165 * n - .008, z + .004), R, .005)
    elif stil == 'p': rohr(k, d, [(-.05, .45, z - .02, .0045, .0045), (0, .41, z + .006, .0045, .0045), (.05, .45, z - .02, .0045, .0045)], 6, 2); platte(k, TUERKIS if n > 2 else KNOCHEN, [(0, -.03), (.014, -.016), (.012, .014), (-.012, .014), (-.014, -.016)], .012, (0, .385, z + .008), R, .005); n > 3 and [platte(k, KNOCHEN, [(0, -.022), (.006, .008), (-.006, .008)], .008, (x, .412 + abs(x) * .55, z + .005 - abs(x) * .15), R) for x in (-.034, -.019, .019, .034)]
    elif stil == 'w': [platte(k, (c, d)[i % 2] if n > 2 else BLATT, blatt_(.017 + .001 * n, .036 + .002 * n), .008, (x, .405, z + .002), (-.05, 0, x * 16), .004) for i, x in enumerate((-.03, .03, 0) if n > 2 else (-.02, .02))]; n > 2 and kugel(k, 0xe09a30, (0, .41, z + .014), (.011 + .001 * n, .013 + .001 * n, .009), 8)
    elif stil == 'u':                                                                      # Ringkragen: Mondsichel an der Kette
        w = .03 + .004 * n; platte(k, BLANK if n < 4 else M_GOLD, [(-w, .018), (-w * .9, -.012), (-w * .45, -.03), (0, -.036), (w * .45, -.03), (w * .9, -.012), (w, .018), (w * .6, -.002), (0, -.012), (-w * .6, -.002)], .01, (0, .435, z - .004), (-.12, 0, 0), .0); n > 2 and platte(k, T, rund(.009), .008, (0, .41, z + .009), R, .004, 't'); n > 3 and [(platte(k, T if i else ROT, eck(.007, .012), .007, (-.045 + .02 * i, .385, z + .0), R, 0, 't' if i else 'v'), platte(k, e, stern(.011, 5)[::-1], .007, (-.045 + .02 * i, .363, z + .002), R)) for i in range(n - 3)]
    else: [platte(k, LED2, eck(.009, .075), .008, (0, .405, z), (-.05, 0, s * .8), 0) for s in (1, -1)]; auf(k, e, [(0, -.024), (.02, 0), (0, .024), (-.02, 0)], .01, (0, .405, z + .008), R, None if n < 4 else T, .006, 1.35)
def beinreif(stil, n, k):
    if n < 3: return
    c, d, e = F_[stil][n - 1]; c = {'u': MESSING, 'n': LED2, 'h': c, 'p': KNOCHEN, 'w': BLATT}.get(stil, c)
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * HX, HIP, 0)):
            rohr(k, c, [(s * .004, -.185, .002, .05, .053), (s * .004, -.175, .002, .056, .059), (s * .004, -.15 + .008 * (n - 3), .003, .058, .061), (s * .004, -.14 + .008 * (n - 3), .003, .051, .054)][0 if FEIN[0] else 1:][:4 if FEIN[0] else 2], 12, 1, mt(c), (.85, 1.1), (FEIN[0],) * 2)
            n > 3 and stil in 'ablos' and platte(k, c, [(-.024, -.026), (.024, -.026), (.028, .018), (0, .036), (-.028, .018)], .012, (s * .004, -.118, .056), (-.05, 0, 0), .01, mt(c))
def plate(stil, n):
    def f(k):
        with k.part('rock', (0, 0, 0)): brustzier(stil, n, k)
        for s, a in seiten_:
            with k.part(a, (s * SX, SHO, 0)): schulter_(stil, n, k, s)
        beinreif(stil, n, k)
    return f
# ---------- Kragen und Gürtel ----------
def ringe(k, P, c, e=None, n=22, zack=0, tief=.0, g=(.8, 1.12), sz=.8):
    """Kragen aus (Halbmesser, Höhe), e = Saum"""
    fo = (lambda h, R, y: (R, y - tief * (.5 + .5 * math.cos(h * zack)) * (y < P[1][1] - .001))) if zack else None; dreh(k, c, P, n, mt(c), s=(1, 1, sz), g=g, defo=fo); e and dreh(k, e, [(P[0][0] * 1.0, P[0][1] - .003), (P[0][0] * 1.035, P[0][1] + .004), (P[0][0] * 1.01, P[0][1] + .012)], n, mt(e), s=(1, 1, sz), defo=fo)
def mail(stil, n):
    def f(k):
        c, d, e = F_[stil][n - 1]; K = [(.122, .48), (.114, .503), (.1, .525), (.07, .541)]
        if stil in 'ab': c_ = {1: LED, 2: KETTE, 3: KETTE, 4: c, 5: c}[n] if stil == 'a' else c; ringe(k, K, c_, e if n > 2 else None, zack=10 if n in (2, 3) and stil == 'a' else 0, tief=.02)
        elif stil == 'l': [ringe(k, [(.124 - .018 * j, .478 + .021 * j), (.11 - .018 * j, .503 + .021 * j)], (c, d)[j % 2], None, g=(.95, 1.1)) for j in range(3)]; n > 2 and ringe(k, [(.128, .474), (.125, .484)], e)
        elif stil == 'o': ringe(k, K, KETTE if n > 1 else LED, e, zack=12, tief=.016); n > 2 and ringe(k, [(.112, .518), (.078, .542)], d)
        elif stil == 'n': ringe(k, [(.128, .48), (.125, .503), (.104, .529), (.07, .543)], c, None, zack=9, tief=.022); n > 1 and ringe(k, [(.082, .533), (.088, .54), (.07, .552)], e)
        elif stil == 'h': C = [(c, d), (c, d, c), (T, WEISS, ROT), (TUERKIS, WEISS, ROT, TUERKIS), (TUERKIS, WEISS, T, 0xe8c04a)][n - 1]; m = len(C); [ringe(k, [(.126 - .052 * i / m, .476 + .066 * i / m), (.126 - .052 * (i + 1.05) / m, .476 + .066 * (i + 1.05) / m)], cc, None, g=(.95, 1.1)) for i, cc in enumerate(C)]
        elif stil == 'p': ringe(k, K, c, None, zack=14, tief=.022); n > 1 and ringe(k, [(.112, .516), (.104, .532), (.076, .543)], d)
        elif stil == 'w': ringe(k, K, BLATT if n > 1 else RINDE, None, zack=8, tief=.03); n > 2 and ringe(k, [(.113, .508), (.108, .526), (.072, .544)], BLATT2, None, zack=7, tief=.018); n > 3 and [kugel(k, e, (math.sin(a) * .116, .508, math.cos(a) * .096), .01, 7) for a in (-.9, 0, .9)]
        elif stil == 'u': ringe(k, [(.11, .508), (.1, .53), (.076, .545)], (WEISS, WEISS, T, T, T)[n - 1], e if n > 1 else None)
        else: ringe(k, K, c, e if n > 2 else None, zack=6 if n > 1 else 0, tief=.02)
        with k.part('rock', (0, 0, 0)):                                                       # Gürtel .106/.091 der Figur liegt darunter
            g_ = {'h': d, 'p': STROH, 'w': RINDE, 'u': WEISS, 'n': LED2, 'l': T if n > 2 else LED2, 'b': LED2, 'o': (LED, LED, ROT, ROT, TUERKIS)[n - 1]}.get(stil, LED2); rohr(k, g_, [(0, .262, 0, .117, .103), (0, .294, 0, .117, .103)], 22, 1, mt(g_), (.9, 1.1)); z_ = {'h': TUERKIS, 'p': KNOCHEN, 'w': BLATT2}.get(stil, e if n > 1 else MESSING)
            auf(k, z_, rund(.02 + .001 * n) if stil in 'bohpw' else eck(.019 + .002 * n, .018), .01, (0, .278, .108), (0, 0, 0), None, .006)
            if n > 1:                                                                             # Hüftplatten, Lücke vorn: der Rock bleibt sichtbar
                A = ((.95, -.95), (.62, 1.35, -.62, -1.35))[n > 2]; L = .034 + .006 * n; w = .034 if n > 2 else .04
                for i, a in enumerate(A):
                    cc = {'a': KETTE if n == 2 else c, 's': c, 'u': LED2, 'n': LED2, 'h': (c, d)[i % 2], 'p': (STROH, KNOCHEN)[i % 2], 'w': (BLATT, BLATT2)[i % 2], 'o': KETTE if n < 4 else c, 'b': WEISS if n < 4 else c}.get(stil, c); x, z = math.sin(a), math.cos(a); O = blatt_(w * .9, L * 1.25) if stil in 'pw' else [(-w, L * .8), (-w * 1.08, -L * .6), (0, -L), (w * 1.08, -L * .6), (w, L * .8)][::1]; pp = (x * .131, .262 - L * .8, z * .118)
                    if stil == 'u': n > 2 and abs(a) > 1 and (platte(k, LED2, eck(.026, .022), .03, (x * .13, .25, z * .116), (0, a, 0), .004), platte(k, MESSING, rund(.01), .008, (x * .147, .25, z * .132), (0, a, 0), .003)); continue
                    auf(k, cc, O, .01, pp, (-.17, a, 0), e if n > 2 and stil not in 'pwh' else None, .008, 1.12); stil in 'hp' and n > 2 and platte(k, e, eck(w * .9, .006), .014, (pp[0] * 1.02, pp[1] + .004, pp[2] * 1.02), (-.17, a, 0), .004, mt(e))
    return f
# ---------- Rang: Schärpe, Abzeichen und Umhang ----------
LANG = (.11, .16, .21, .27, .32)
def umhang_(k, stil, n):
    L = LANG[n - 1] * (.72 if stil in 'up' else 1); w = .098 + .004 * n; r_ = stil in 'nws'; nu, nv = (q(12, 4), q(8, 3)) if stil != 'u' else (q(8, 4), q(5, 3)); za = {'l': 2, 'h': 0, 'p': 6, 'w': 5, 's': 4, 'n': 4}.get(stil, 0)
    saum = {'a': (LED3, WEISS, BLANK, M_GOLD, M_GOLD), 'b': (WEISS, WEISS, M_BRONZE, M_GOLD, M_GOLD), 'l': (WEISS, LACK, M_BRONZE, M_GOLD, M_GOLD), 'o': (WEISS, ROT, M_BRONZE, M_GOLD, M_GOLD), 'n': (FELL_BRAUN, FELL_BRAUN, FELL_GRAU, FELL_GRAU, FELL_HELL), 'h': (WEISS, ROT, WEISS, TUERKIS, 0xe8c04a), 'p': (STROH, KNOCHEN, ROT, 0xe8c04a, 0xe8c04a), 'w': (BLATT, BLATT, BLATT2, 0xd99a3a, 0xf0c050), 'u': (WEISS, WEISS, MESSING, M_GOLD, M_GOLD), 's': (DUNKEL, DUNKEL, EISEN, SILBER, SILBER)}[stil][n - 1]
    def P(u, t): f = 1 + .5 * t ** .9; a = math.cos(u * 8 + .5); y = .508 - L * t - .016 * abs(u) ** 3 * (1 - t); y += (.03 * (1 - abs(math.cos(u * PI * za / 2))) * (t > .95) if za else 0); return (u * w * f, y, -.083 - .2 * L * t - .03 * t + .045 * abs(u) ** 2.4 * (1 - .4 * t) + (.003 + .012 * t) * a * FEIN[0])
    T_ = [0, .34, .84 - .012 * n, 1] if not FEIN[0] else [0, .12, .3, .5, .7, .84 - .012 * n, .93 - .004 * n, 1]; nv = len(T_) - 1; us = q(3, 1)
    def farbe(j, i):
        h = 1.05 - .28 * j / nv; u = (i + .5) / nu
        if j >= nv - q(2, 1): return (saum if not (FEIN[0] and n == 5 and stil in 'abou' and j == nv - 2 and i % 2) else T, h)
        if FEIN[0] and n > 3 and stil != 'u' and i in (0, nu - 1): return (saum, h)
        if stil == 'h': return ((T, WEISS, T, (ROT, TUERKIS)[n > 3])[j % 4], h) if n > 2 else (T, h)
        if stil == 'p': return ((T, c_)[(i + j) % 2], h) if n > 1 else (T, h)
        if stil == 'n' and j == 0 or stil == 's' and j > 0: return ((FELL_GRAU if n < 5 else FELL_HELL) if stil == 'n' else DUNKEL, h)
        if stil == 'w': return ((T, BLATT)[(i + j) % 2], h)
        return (T, h)
    c_ = ROT if n > 3 else KNOCHEN; gitter(k, [[P(i / nu * 2 - 1, t) for i in range(nu + 1)] for t in T_], farbe, False, (0, 0, -1), True, .6)
def rang(stil, n):
    def f(k):
        gold = {'h': WEISS, 'p': KNOCHEN, 'w': BLATT2, 's': SILBER, 'n': M_BRONZE}.get(stil, M_GOLD) if n > 2 else {'h': WEISS, 'p': STROH, 'w': BLATT}.get(stil, WEISS); b = .02 + .0028 * n
        def band(c, br, o): V = []; m = q(8, 3); R = [rad(.487 - .2 * i / m + .0) for i in range(m + 1)]; P = [(-.082 + .158 * i / m, .487 - .2 * i / m) for i in range(m + 1)]; gitter(k, [[(x + e * .78 * br, y + e * .62 * br, r[2] + (r[1] * 1.09 + o) * math.sqrt(max(.05, 1 - min(.97, abs(x + e * .78 * br) / (r[0] * 1.09 + o)) ** 2))) for e in (-.5, .5)] for (x, y), r in zip(P, R)], lambda j, i: c, False, (0, 0, 1))
        n > 1 and band(gold, b + .013, .006); band(T if stil != 'u' or n < 3 else WEISS, b, .01 if n > 1 else .007)
        p = (.055, .335, .098)                                                              # Abzeichen am unteren Ende der Schärpe, an der Hüfte
        if n > 1: platte(k, gold if n > 2 else MESSING if stil not in 'hpw' else KNOCHEN, rund(.011 + .0022 * n) if n < 4 or stil in 'hpw' else stern(.014 + .003 * n, 8 if n == 5 else 5)[::-1], .01, p, (0, .55, 0), .005); n > 3 and platte(k, ROT if stil not in 'hp' else TUERKIS, rund(.009), .008, (p[0] + .005, p[1], p[2] + .009), (0, .55, 0), .003)
        with k.part('rock', (0, 0, 0)):
            umhang_(k, stil, n); [kugel(k, gold if n > 1 else LED2, (s * (.088 + .003 * n), .505, -.045), (.013 + .001 * n, .013 + .001 * n, .011), 8) for s in (1, -1)]
    return f
def rfahne(stil, n):
    """Rückenfahne: Stock steckt in einem Köcher auf einer Rückenplatte"""
    def f(k):
        g = M_GOLD if stil != 'h' else KNOCHEN; h = .8 + .06 * (n - 3); z = -.118; platte(k, LED2, eck(.034, .055), .016, (0, .4, -.1), (0, PI, 0), .004); rohr(k, LED, [(0, .33, z, .014, .014), (0, .45, z, .017, .017)], 9, 1); [platte(k, LED2, eck(.008, .05), .008, (s * .045, .462, -.084), (.35, PI, s * .9)) for s in (1, -1)]; rohr(k, HOLZ2, [(0, .34, z, .008, .008), (0, h, z - .03, .007, .007)], 7, 1); dreh(k, g, [(.012, 0), (.016, .01), (.008, .022), (0, .055)], 8, p=(0, h, z - .03))
        if stil == 'h': [federn_(k, (T, WEISS, ROT)[j % 3], s, h - .03 - j * .05, z - .028, .1) for j in range(n - 1) for s in (1, -1)]; return
        with k.part('cloth', (0, 0, z - .03)):
            H, l = .13 + .02 * (n - 3), .17 + .02 * (n - 3); m = q(7, 3); gitter(k, [[(l * i / m, h - .02 - (H if v else 0) * (1 if i < m or n < 4 else .82), 0) for i in range(m + 1)] for v in (0, 1)], lambda j, i: T, False, (0, 0, 1), True, .8); [gitter(k, [[(l * i / m, h - .02 - y, .002 * o) for i in range(m + 1)] for y in ((0, .014) if a else (H - .02, H - .006))], lambda j, i: M_GOLD, False, (0, 0, o), False) for o in (1, -1) for a in ((1, 0) if n > 3 else (1,))]
    return f
def eigen_(art):
    """Eigene Rückenfahnen, auch ohne Rang: 10 Sashimono der Samurai, 6 Stufenbanner der Jadeläufer"""
    def f(k):
        z = -.118; platte(k, LED2, eck(.034, .055), .016, (0, .4, -.1), (0, PI, 0), .004); rohr(k, LED, [(0, .33, z, .014, .014), (0, .45, z, .017, .017)], 9, 1); samu = art == 10; h = 1.12 if samu else .98; zz = lambda y: z - (.03 if samu else .2 * (y - .34)); rohr(k, LACK if samu else HOLZ2, [(0, .34, z, .009, .009), (0, h, zz(h), .008, .008)], 7, 1)
        def tuch(x0, x1, y0, y1, c, o): gitter(k, [[(x, y, zz(y) + o) for x in (x0, (x0 + x1) / 2, x1)] for y in (y1, y0)], lambda j, i: c, False, (0, 0, 1), o == 0, .8)
        if samu:
            rohr(k, LACK, [(-.012, h - .02, zz(h), .007, .007), (.2, h - .02, zz(h), .007, .007)], 6, 1); tuch(.012, .195, .72, h - .025, T, 0)
            for o in (.005, -.005): tuch(.012, .195, .745, .785, WEISS, o); platte(k, WEISS, [(0, -.05), (.05, 0), (0, .05), (-.05, 0)], .004, (.104, .95, zz(.95) + o), (0, 0 if o > 0 else PI, 0), 0)
        else:
            rohr(k, M_GOLD, [(-.135, h - .05, zz(h), .009, .009), (.135, h - .05, zz(h), .009, .009)], 7, 1); [kugel(k, TUERKIS, (x, h - .05, zz(h)), (.017, .022, .017), 7) for x in (-.14, .14)]; [tuch(-w, w, y0, y1, T, 0) for w, y0, y1 in ((.12, .69, h - .055), (.06, .63, .69))]
            for o in (.006, -.006): [tuch(-w, w, y, y + .032, M_GOLD, o) for w, y in ((.075, .74), (.05, .772), (.025, .804))]
    return f
def federn_(k, c, s, y, z, l): rohr(k, c, [(s * .006, y, z, .004, .004), (s * l * .45, y + .035, z - .004, .016, .006), (s * l * .9, y + .035, z - .01, .013, .005), (s * l, y + .02, z - .012, .003, .003)], 7, 2, mt(c), (.8, 1.1), up=(0, 1, 0))
# ---------- Pferd: Rumpf wie pferd() in stil.py ----------
RU = [(-.3, .44, .046, .05), (-.27, .445, .092, .092), (-.18, .435, .118, .118), (-.05, .42, .112, .114), (.08, .42, .114, .118)]
def leib(z):
    for a, b in zip(RU, RU[1:]):
        if a[0] <= z <= b[0]: t = (z - a[0]) / (b[0] - a[0]); return [a[i] + (b[i] - a[i]) * t for i in (1, 2, 3)]
    return RU[0][1:]
def ross(stil, n):
    def f(k):
        h = stil == 'h'; g = (LED3, MESSING, M_BRONZE, M_GOLD, M_GOLD)[n - 1] if not h else (WEISS, ROT, WEISS, TUERKIS, 0xe8c04a)[n - 1]; gu = LED2 if not h else T
        rohr(k, gu, [(0, .428, .196, .121, .097), (0, .452, .196, .121, .097)], 18, 1, mt(gu), up=(0, 1, 0), ends=(False, False))      # Brustgurt
        zf = lambda x: .196 + .099 * math.sqrt(1 - min(.96, abs(x) / .121) ** 2)
        for x in ((0,) if n < 2 else (-.06, 0, .06)): auf(k, g, rund(.017 + .0015 * n), .01, (x, .441, zf(x)), (-.1, x * 8, 0), None, .006); n > 1 and (h or n == 2) and rohr(k, T if not h else (T, ROT)[x == 0], [(x, .425, zf(x) + .002, .007, .007), (x, .4, zf(x) + .004, .014, .012), (x, .35, zf(x) - .002, .009, .008)], 7, 1, 't' if not h or x else 'v')
        if n > 2 and not h: c = (STAHL, BLANK, BLANK)[n - 3]; [auf(k, c, [(-.02, -.03), (.018, -.03), (.022, .018), (-.022, .018)] if x else tafel(.024 + .002 * n, .03 + .003 * n), .01, (x, .398, zf(x) - .006), (.04, x * 8, 0), g if n > 3 else LED2, .01, 1.14) for x in (-.07, 0, .07)]; n == 5 and platte(k, T, stern(.018)[::-1], .008, (0, .4, zf(0) + .012), (.04, 0, 0), .004, 't')
        if n == 5: kugel(k, g, (0, .782, .36), (.014, .016, .014), 8); [rohr(k, T if not s else WEISS, [(s * .008, .79, .352, .009, .009), (s * .018, .85, .345, .019, .02), (s * .024, .875, .305, .018, .02), (s * .024, .85, .265, .005, .006)], 9, 2, 't' if not s else 'v', (.75, 1.06)) for s in ((0, 1, -1) if FEIN[0] else (0,))]
        with k.part('rock', (0, 0, 0)):                                                            # Kruppendecke, folgt dem Leib
            l = (.03, .05, .07, .09, .11)[n - 1]; nu = q(16, 8); z0, z1 = -.262, -.165
            def P(u, v, o=0.): z = z0 + (z1 - z0) * v; y, rx, ry = leib(z); a = (u - .5) * 2; s = 1 if a > 0 else -1; w = abs(a); W = min(1, w / .7) * 1.75; x = math.sin(W) * (rx + .011 + o); yy = y + math.cos(W) * (ry + .013 + o); return (s * (x + (.012 * (w - .7) / .3 if w > .7 else 0)), yy - (l * (w - .7) / .3 if w > .7 else 0), z)
            gitter(k, [[P(i / nu, v) for i in range(nu + 1)] for v in (0, .5, 1)[::1 if FEIN[0] else 2]], lambda j, i: (T, 1.05 - .35 * abs((i + .5) / nu - .5)) if not h or i % 3 else (WEISS, 1), False, (0, 1, 0), True); [gitter(k, [[P(i / nu, v, .003) for i in range(nu + 1)] for v in V], lambda j, i: g, False, (0, 1, 0), True) for V in ((0, .13), (.87, 1))]
            for s in (1, -1):
                x, y, z = P(.5 + s * .5, .5); n > 1 and rohr(k, g, [(x, y + .006, z, .006, .03 if n > 2 else .01), (x, y - .01, z, .01, .042 if n > 2 else .014), (x, y - .026, z, .007, .036 if n > 2 else .01)], 8, 1, mt(g))
    return f
# ---------- Elefant: Maße wie elefant() in stilkit.py ----------
def ele(n):
    def f(k):
        g = M_BRONZE if n < 3 else M_GOLD
        for s in (1, -1):
            A = [(-.44 + .22 * i) for i in range(4)]; zz = lambda a, o=0.: (s * (.451 + o + .03 * (a - 1.57)), 1.05 - (a - 1.57) * .33)
            x, y = zz(2.42, .004); [rohr(k, T if i % 2 else g, [(x, y + .01, z, .012, .012), (x, y - .03, z, .026, .026), (x, y - .1, z, .014, .014)], 8, 1, 't' if i % 2 else 'v') for i, z in enumerate(A) if n > 1]
            if n > 2: x, y = zz(1.9, .002); [auf(k, BLANK if n < 5 else M_GOLD, rund(.06 + .004 * n, 14), .022, (x, y, z), (.06, s * PI / 2, 0), M_GOLD if n < 5 else BLANK, .03, 1.2) for z in (-.33, .11)]
        with k.part('head', (0, 1.24, .6)):
            for s in (1, -1): rohr(k, g, [(s * .137, -.215, .375, .056, .056), (s * .158, -.264, .432, .053, .053)], 12, 1); n > 3 and rohr(k, g, [(s * .163, -.294, .68, .037, .037), (s * .14, -.22, .825, .009, .009)], 10, 1)
            if n > 3: platte(k, g, tafel(.078, .1), .018, (0, .14, .448), (-.8, 0, 0), .018); platte(k, T, rund(.04, 12), .014, (0, .15, .468), (-.8, 0, 0), .014, 't')
            if n == 5: [rohr(k, T if not s else WEISS, [(s * .03, .3, .28, .02, .02), (s * .07, .43, .25, .045, .04), (s * .1, .5, .16, .04, .04), (s * .1, .46, .07, .01, .01)], 10, 2, 't' if not s else 'v') for s in (0, 1, -1)]
        with k.part('trunk', (0, 1.17, 1.0)): rohr(k, g, [(0, -.2, .034, .124, .123), (0, -.26, .044, .117, .114)], 14, 1); n > 2 and rohr(k, T, [(0, -.35, .057, .106, .102), (0, -.4, .061, .099, .095)], 14, 1, 't')
    return f
def war(n):
    """Heckflagge mit Laterne, Nullpunkt am Fuß des Stocks"""
    def f(k):
        h = .62 + .1 * n; g = MESSING if n < 3 else M_GOLD; rohr(k, HOLZ2, [(0, -.12, .02, .03, .03), (0, h, -.1, .018, .018)], 8, 1); kugel(k, g, (0, h + .02, -.102), .04 + .004 * n, 10)
        H = .2 + .035 * n; L = .3 + .07 * n; m = q(8, 4); zi = lambda i, o=0.: (.03 * math.sin(i / m * 5) + o, -.09 - L * i / m); G = lambda y0, y1, c, o=0.: gitter(k, [[(zi(i, o)[0], h - .04 - y * (1 if i < m or n < 4 else .9) - .05 * (i / m) ** 2, zi(i)[1]) for i in range(m + 1)] for y in (y0, y1)], lambda j, i: c, False, (1, 0, 0), True, .8)
        G(0, H, T); [G(a, b, g if n > 1 else WEISS, o) for a, b in ((.0, .03), (H - .03, H))[:1 if n < 3 else 2] for o in (.004, -.004)]
        if n > 2: [(rohr(k, g, [(x, .1, -.02, .05, .05), (x, .13, -.02, .06, .06)], 8, 1), rohr(k, 0xffc860, [(x, .13, -.02, .042, .042), (x, .23, -.02, .05, .05)], 8, 1, 'g'), dreh(k, g, [(.066, .23), (.05, .27), (.012, .3), (0, .33)], 8, p=(x, 0, -.02)), rohr(k, EISEN, [(0, .1, 0, .012, .012), (x, .11, -.02, .012, .012)], 6, 1)) for x in ((.0,) if n < 5 else (.13, -.13)) for x in (x or .1,)]
    return f
ST = 'ablonhpwus'; ALLE = {**{f'k_{t}_{s}_{n}': g(s, n) for t, g in (('plate', plate), ('mail', mail), ('rang', rang)) for s in ST for n in range(1, 6)}, **{f'k_rf_{s}_{n}': rfahne(s, n) for s in 'ah' for n in (3, 4, 5)}, **{f'k_rf_{a}': eigen_(a) for a in (10, 6)}, **{f'k_ross_{s}_{n}': ross(s, n) for s in 'ah' for n in range(1, 6)}, **{f'k_{t}_{n}': g(n) for t, g in (('ele', ele), ('war', war)) for n in range(1, 6)}}
GR = {'plate': (140, 500), 'mail': (112, 360), 'rang': (96, 350), 'rf': (110, 380), 'ross': (220, 560), 'ele': (600, 1300), 'war': (220, 500)}      # Dreiecke (fern, nah)
def bauen_():
    RAW = os.path.join(HERE, '..', 'assets', 'raw'); os.makedirs(RAW, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); S.SPAR[0] = True; coll = bpy.data.collections.new('sk'); bpy.context.scene.collection.children.link(coll); summe = {}
    for f, fein in (('st', False), ('sh', True)):
        FEIN[0] = fein
        for n, b in ALLE.items():
            k = Kit(1); k.ao = .12; k.aos = .6; k.jit = 0; k.cull = False; b(k); g = GR[n.split('_')[1]][fein]; a, t = S.kuerzen(k, g); summe.setdefault((f, n.split('_')[1]), []).append(t); t > g and print(f, n, t, 'ÜBER DER GRENZE', g, flush=True); alt = set(coll.objects); [k.L.pop(x) for x in [x for x, l in k.L.items() if x and not l[1]]]
            if not k.L[''][1]: k.add([(0, .4, 0), (.001, .4, 0), (0, .401, 0)], [(0, 1, 2)], 0x808080)      # ein Modell braucht ein Netz am Rumpf
            o = k.build(f'{f}_{n}', coll); S.malen([p for p in coll.objects if p not in alt]); [setattr(p, 'parent', o) for p in coll.objects if p.get('part') and p.parent is None and p.get('m') == o['m']]
    for a, l in summe.items(): print(*a, 'Dreiecke', min(l), '–', max(l), 'Summe', sum(l))
    S.export(os.path.join(RAW, 'sk.glb'), coll); S.liste('k', ALLE)
if __name__ == '__main__':
    import bpy; A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    if A:
        def puppe(k): rumpf(k, kragen=None, offen=False); beine(k); kopf(k); arme(k, 'steht', None, None, schiene=None)
        def reittier(k): S.pferd(k)
        def an(L):
            def f(k):
                art = L[0].split('_')[1]; (S.pferd if art == 'ross' else (lambda k: elefant(k)) if art == 'ele' else (lambda k: None) if art == 'war' else puppe)(k); [ALLE[n](k) for n in L]
            return f
        X = {}; [X.setdefault('+'.join(A[1:]) + f'_{n}', an([a + f'_{n}' for a in ('k_plate_' + s, 'k_mail_' + s, 'k_rang_' + s)])) for s in A[1:] if s in ST and len(s) == 1 for n in range(1, 6)] if 0 else None
        for s in A[1:]:
            for n in range(1, 6):
                L = [a + f'_{n}' for a in ((f'k_plate_{s}', f'k_mail_{s}', f'k_rang_{s}') if s in ST else (s,))]; L = [a for a in L if a in ALLE]
                if L: X[f'{s}_{n}'] = an(L)
        schau(X, A[0], 'fern' not in A, 5, dreh_=float(next((a[5:] for a in A if a.startswith('dreh=')), .35)))
    else: bauen_()
