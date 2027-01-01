"""Baukasten für die Gebäude aller Völker im neuen Bildstil. Setzt auf stilbau.py auf (Grundteile, Deckungen, Satteldach, Turmdach, Fenster, Tür, bauen).

SO GEHT EIN NEUES VOLK (Beispiel Volk 12; stilb_8.py ist das ausführliche Muster mit vielen eigenen Bauten, stilbau.py unten das knappe):

    import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from stilbaukit import *
    A = Art(wand=partial(wand_papier, c=0xf3ead6), wand2=wand_papier, deck=[D_MOENCH_T, D_MOENCH, D_SCHILF],            # Wand unten, oben; Dach 0 wichtig (Spielerfarbe), 1 Nebendach, 2 Schuppen
            form=lambda k, A, p, w, d, h, rang, ry, over, seite: asiadach(k, p, w, d, h, ry, over, A.deck[rang]),       # eigene Dachform (None = Satteldach)
            turm=lambda k, A, p, r, h, rang, n: walmdach(k, p, 2 * r - .5, 2 * r - .5, h, 0, .25, A.deck[rang], 1.5, .2, lang=.02),
            fenster=fenster_gitter, tuer=partial(tuer_art, art='flach', c=0x8c2f22), pfosten=lambda k, p, h: saeule(k, p, h, .09, 'rund', 0x8c2f22),
            steil=.6, rauch=None, hof=HOF_OST, baum='bambus', holz=0x5a3626, platz=0xd8c9a0)
    def turmhaus(k): platz(k, (0, 0, 0), 4.3, 4.3); y = podest(k, (0, 0, -.6), 2.6, 2.6, .3); pagode(k, (0, y, -.6), 1.9, 4); herdstelle(k, (1.5, 0, 1.4))
    ALL = volk(12, A, uniq=turmhaus, temple_1=lambda k: tempel(k, A, 1, bau_=lambda k: pagode(k, (-.5, 0, -.8), 1.7, 3)), walls_a=lambda k: mauer_a(k, art='spitz'))
    if __name__ == '__main__': bauen(12, ALL)

    Bauen: Blender -b --factory-startup --python bannermark/blender/stilb_12.py [-- nur=hall_2_12,fhome*]   danach: node bannermark/tools/pack.mjs sb12
    nur=… baut nur diese Modelle neu, den Rest holt bauen() aus dem Zwischenspeicher. Nach einer Änderung an Grundteilen oder an der Art alles bauen.
    bauen() vergleicht mit dem alten Modell und meldet ACHTUNG: zu viele Dreiecke, Maß, Höhe, fehlende Rauchstelle, Zahl der Feuermarken, fehlende Teile und Namen, FEHLER mit Fundstelle.

WICHTIG: volk(…) liefert nur das Grundgerüst. Umriss und Kultur entstehen erst durch eigene Bauten (Halle, Sonderbau, Tempel, Häuser, Turm, Tor) nach dem Inhalt des alten Modells. Nie ein Volk nur mit
anderer Art an denselben Gerüsten abgeben: Die Gerüste sind für Lager, Holzplatz, Steinbruch, Hafen, Markt, Stall gedacht, alles Auffällige bekommt eine eigene Funktion.

REGELN: y hoch, Front +z, Mensch .8, Zelle 1,5. p = Mitte unten, ry dreht um y (PI/2 zeigt nach +x). Jede Wandzier (rel, flach, fenster, tuer, wappen, banner) bekommt p auf der Wandfläche, sonst schwebt oder steckt sie.
Der Dachüberstand deckt von schräg oben alles darunter zu: Zeichen unter die Traufe als banner hängen, nicht als wappen an die Dachkante. Oberste Fensterkante mindestens .1 unter die Traufe, sonst sticht sie durchs Dach.
T nur im Netz m='t' (Deck(…, 't'), flach(k, T, …, m='t'), faces(…, 't')); im Netz 'v' ist T fast weiß. Stroh braucht helle Gelbtöne (HALM), sonst zeichnet das Spiel Holzmaserung darauf.
Böden nur mit platz(…)/pflaster(…): platz stapelt sich selbst, zwei gleich hohe Flächen flimmern. Marken: k.mark('smoke', p) an der Öffnung, wichtigste zuerst; k.mark('fire', p) macht Flammen und Licht, Zahl wie beim alten Modell
(k.fire.clear() nimmt überzählige weg). Anbauten der späten Zeitalter entstehen von selbst, wenn das Gebäude Anker setzt: anker(k, 'laterne'|'uhr'|'zier'|'leiste'|'schlot'|'kessel'|'rohr', …), siehe stilbau.py.

GRUNDTEILE (stilbau.py)  rel (aufgesetzter Stein/Balken, 10 Dreiecke) · leiste (Balken auf Wand von a nach b) · flach (2) · knauf (8) · balken · stein · sockel · kern (glatter Wandkörper, zu = Böschung) · ecken_ · mauer · fachwand
  dreh (Drehkörper) · kugel · rohr · koerper · faces · dach (Satteldach) · spitzdach (n Seiten) · firstziegel · tuer · fenster · kamin · fass · kiste · laterne · wappen · banner · fahne · wimpel · zaun · platten · busch · holzstoss · bluehen
DECKUNGEN  D_T Ziegel in Spielerfarbe · D_TON · D_HOLZ · D_SCHIEFER · D_MOENCH_T · D_MOENCH · D_GLASUR(farbe) · D_STROH · D_SCHILF · D_GRAS · D_PALME · D_BOHLE · D_STEIN · D_KUPFER · D_BLEI · D_GOLD · D_TUCH (gestreift) · D_TUCH_T · D_LEDER
  eigene: Deck(art, farben, m, br, la) mit art schindel, platte, moench, stroh, gras, bohle, tuch, blech; D.neu(br=.3) ändert Felder. Jede Deckung geht auf jede Form.
WÄNDE (k, p, w, h, d)  wand_stein · wand_quader · wand_ziegel · wand_lehm · wand_putz (Band, Gesims) · wand_fach · wand_block · wand_bretter · wand_flecht · wand_papier · wand_marmor; anpassen mit partial(wand_ziegel, c=…, baender=(.5,))
DÄCHER (k, p, w, d, h)  dach Satteldach · walmdach (kurve, auf = Ecken hoch) · asiadach Fußwalm · pagode · atriumdach · pultdach · tonnendach · kuppel (form rund, flach, zwiebel, spitz, glocke, ei, stupa) · flachdach mit zinnen (art block, spitz, rund, stufe, schwalbe)
GANZE HÜTTEN  zelt · rundzelt · jurte · tipi · rundhuette · langhaus
SÄULEN, BÖGEN  saeule (dorisch, ionisch, aegypt, persisch, holz, rund, ziegel) · bogenwand (rund, spitz, kiel, hufeisen, stufen, flach) · giebelfront · treppe · podest · stufenpyramide
ÖFFNUNGEN (k, p, w, h, ry)  fenster_bogen · fenster_schlitz · fenster_gitter · fenster_rund · tuer_art(art=…) · mondtor · fell_tuer
RAUCH UND FEUER  kamin · rauchloch · herdstelle(feuer=) · backofen · kohlebecken(rauch=, feuer=) · fackel · esse; jurte, tipi, rundhuette bringen ihre Marke mit
HOF  amphore · korb · sack · heuballen · heuhaufen · karren · rad_ · brunnen · becken · waschleine · bank · beet · bienenkorb · teppich · sonnensegel · trockengestell · laterne_stein · platz · pflaster · baum (laub, obst, zypresse, tanne, bambus, kirsche, olive, palme)
  hecke · palisade · steinmaeuerchen · scheibe · strohmann · waffenstaender · schildreihe · amboss · werkbank · marktstand · katapult · kran · saegebock · bretterstapel · stege · kai · netz · boot · schaf · huhn · pferd · fels · statue
  Hoflisten je Kulturkreis, drei Varianten: HOF_NORD · HOF_SUED · HOF_ORIENT · HOF_OST · HOF_WILD
GERÜSTE (k, A, stufe)  haus(stufe, var, form) · halle · kaserne · schiessstand · stall(tier=) · markt(mitte=) · tempel(bau_=) · wachturm · turm_holz  |  (k, A)  werkstatt · hafen · schmiede · wissen · lager · holzplatz · steinbruch(marmor=) · burg(rund=) · mauer_a · mauer_c · tor(oben=, turm_=)
  Bausteine darin: bau (Baukörper mit Sockel, Wand, Obergeschoss, Dach) · turm · akzent (blaues Vordach) · rauchstelle
"""
from stilbau import *
import stilbau
from functools import partial
MARMOR, MARMOR2, MARMOR3, LEHM, LEHM2, BACK, BACK2, SAND = 0xf3ece0, 0xe2d8c6, 0xcdc1ac, 0xd9a869, 0xc08f55, 0xb5563a, 0x9c452e, 0xdcc48c
WASSER, LILA, KREIDE, TEER, GELBHOLZ, ROT = 0x4fa9c4, 0x8e6bd8, 0xf4eedf, 0x2c2420, 0xb98a5a, 0xb5392c
# ====================================================================== Deckungen: jede passt auf jede Dachform
D_T = DT                                                                        # große Ziegel in Spielerfarbe
D_TON = Deck('schindel', [TON, TON2, 0xd0744a], hell=(.85, 1.08), unter=0x5a2c1c)  # Biberschwanz aus Ton
D_HOLZ = Deck('schindel', [0x8f6238, 0x7d5530, 0x9c6e42], br=.27, la=.3, hell=(.8, 1.08))
D_SCHIEFER = Deck('schindel', [SCHIEFER, 0x7d8490, 0x5f6672], br=.28, la=.28, hell=(.85, 1.1), unter=0x3a3e46)
D_MOENCH_T = Deck('moench', ZIEGEL, 't', .29, .42)                               # Mönch und Nonne in Spielerfarbe (Mittelmeer, Asien)
D_MOENCH = Deck('moench', [TON, 0xcf7044, 0xb9583a], 'v', .29, .42, (.9, 1.08))
D_GLASUR = lambda c: Deck('moench', [c], 'v', .28, .42, (.85, 1.1))             # glasierte Ziegel in fester Farbe
D_STROH = Deck('stroh', [HALM, HALM2, 0xd4b47a], br=.34, la=.36, hell=(.98, 1.08), dick=.07)
D_SCHILF = Deck('stroh', [0xb59a5e, 0xa38a50], br=.3, la=.34, hell=(.88, 1.08), dick=.06)
D_GRAS = Deck('gras', [0x6f9440, 0x5f8638, 0x84a64c], br=.3, la=.36, hell=(.88, 1.1), dick=.07)
D_PALME = Deck('stroh', [0x8fa04e, 0xa9a050, 0x7c8c42], br=.2, la=.4, hell=(.85, 1.1), dick=.07)
D_BOHLE = Deck('bohle', [0x8f6238, 0x7d5530, 0xa87a4a], br=.24, hell=(.85, 1.08), dick=.05)
D_STEIN = Deck('platte', [0xa39c92, 0x8f887e, 0xb5ada0], br=.42, la=.4, hell=(.85, 1.08), unter=0x55504a)
D_KUPFER, D_BLEI, D_GOLD = Deck('blech', [VERDI], br=.4, hell=(.9, 1.08)), Deck('blech', [0x7f8894], br=.4, hell=(.9, 1.08)), Deck('blech', [GOLD], br=.4, hell=(.9, 1.1))
D_TUCH = Deck('tuch', [T], 't', .26, c2=0xf1e6cc)                                # gestreift: Spielerfarbe und Leinen
D_TUCH_T = Deck('tuch', [T], 't', .5)
D_LEDER = Deck('tuch', [0xc9a877, 0xb89663, 0xd3b385], 'v', .42)
# ====================================================================== Wände: alle (k, p, w, h, d); p = Mitte unten. Mit partial(…) anpassen
def wand_stein(k, p, w, h, d, c=FELS, c2=(FELS2, FELS2, FELS3), ce=FELS2, n=None, zu=0., ecken=True): mauer(k, p, w, h, d, n if n is not None else round((w + d) * h * 1.9), c, ecken, zu, c2, ce)
def wand_quader(k, p, w, h, d, c=MARMOR2, c2=(MARMOR, MARMOR3, 0xd8c9a8), hh=.32, dichte=.45, zu=0., ecken=True, tief=.04):
    """Quader in waagerechten Lagen; dichte = Anteil der vortretenden Blöcke"""
    with k.at(p):
        kern(k, c, w, h, d, zu=zu); m = max(1, round(h / hh))
        for L, t, ry in ((w, d, 0), (d, w, PI / 2), (w, d, PI), (d, w, -PI / 2)):
            with k.at((0, 0, 0), ry):
                for j in range(m):
                    y = h * j / m; l = L - 2 * zu * y; n = max(1, round(l / .55)); s = (j % 2) * .5
                    for i in range(n):
                        x0, x1 = max(-l / 2 + .22, -l / 2 + l * (i + s) / n), min(l / 2 - .22, -l / 2 + l * (i + s + 1) / n)
                        if x1 - x0 > .15 and k.r.random() < dichte * (1 if ry == 0 else .7): rel(k, mix(c, k.pick(c2), k.R(.3, 1)), ((x0 + x1) / 2, y + .008, t / 2 - zu * (y + h / m)), x1 - x0 - .016, h / m - .016, tief, b=.015)
        if ecken: ecken_(k, w, h, d, c2[0], c, hh, zu)
def wand_ziegel(k, p, w, h, d, c=BACK, c2=(0xc8694a, BACK2, 0xd07f5c), band=MARMOR2, baender=(.5,), ce=MARMOR2, n=None, zu=0.):
    """Backstein: einzelne Ziegel treten vor, helle Steinbänder in den Höhen baender (Anteil), Ecksteine ce"""
    with k.at(p):
        kern(k, c, w, h, d, zu=zu)
        for L, t, ry, f in ((w, d, 0, 1.), (d, w, PI / 2, .6), (w, d, PI, .5), (d, w, -PI / 2, .6)):
            with k.at((0, 0, 0), ry):
                for _ in range(round(L * h * 4.5 * f) if n is None else n): y = round(k.R(.05, max(.06, h - .15)) / .11) * .11; rel(k, mix(c, k.pick(c2), k.R(.4, 1)), (k.R(-.5, .5) * max(0, L - .6), y, t / 2 - zu * y), .22, .09, .025, b=.01)
                if band is not None: [rel(k, band, (0, min(h * b - .05, h - .17), t / 2 - zu * h * b), L - 2 * zu * h * b + .04, .1, .04, b=.012) for b in baender]
        if ce is not None: ecken_(k, w, h, d, ce, band or c, .36, zu)
def wand_lehm(k, p, w, h, d, c=LEHM, zu=.05, balkenkoepfe=True, c2=None, fuss=None, flecken=4):
    """Stampflehm/Adobe: geböscht, Balkenköpfe unter der Krone, abgeplatzte Stellen zeigen Ziegel"""
    c2 = c2 or mix(c, 0x8a5a30, .5)
    with k.at(p):
        kern(k, c, w, h, d, zu=zu)
        for L, t, ry in ((w, d, 0), (d, w, PI / 2), (w, d, PI), (d, w, -PI / 2)):
            with k.at((0, 0, 0), ry):
                rel(k, fuss or tint(c, .82), (0, -.02, t / 2), L + .06, .16, .06); y = h * .84; z = t / 2 - zu * y
                if balkenkoepfe: n = max(2, round(L / .42)); [k.rod(EICHE, (-L / 2 + L * (i + .5) / n, y, z - .05), (-L / 2 + L * (i + .5) / n, y + k.R(-.01, .01), z + .17), .045, 5) for i in range(n)]
                for _ in range(flecken if ry == 0 else flecken // 2): x, yy = k.R(-.35, .35) * L, k.R(.2, max(.25, h * .6)); [rel(k, tint(c2, k.R(.9, 1.15)), (x + i * .1 * (1 if j else -1), yy + j * .085, t / 2 - zu * yy), .15, .07, .015, b=.008) for j in range(2) for i in range(2)]
def wand_putz(k, p, w, h, d, c=PUTZ, fuss=None, fussh=.3, band=None, bandm='v', gesims=MARMOR, ecken=None, zu=0.):
    """Glatter Putz: farbiger Fuß, gemaltes Band unter dem Gesims (bandm = 't' in Spielerfarbe), Eckquader"""
    with k.at(p):
        kern(k, c, w, h, d, zu=zu)
        for L, t, ry in ((w, d, 0), (d, w, PI / 2), (w, d, PI), (d, w, -PI / 2)):
            with k.at((0, 0, 0), ry):
                if fuss is not None: rel(k, fuss, (0, 0, t / 2), L + .05, fussh, .03, b=.01)
                q = 2 * zu * h
                if band is not None: flach(k, band, (0, h * .8, t / 2 - q / 2 * .8 + .012), L - q, h * .1, m=bandm)
                if gesims is not None: rel(k, gesims, (0, h - .16, t / 2 - q / 2), L - q + .12, .1, .07, b=.015)
        if ecken is not None: ecken_(k, w, h, d, ecken, c, .36, zu)
def wand_fach(k, p, w, h, d, c=PUTZ, rc=EICHE, streben=True, feld=.7): fachwand(k, p, w, h, d, max(2, round(w / feld)), c, streben, max(1, round(d / .75)), rc)
def wand_block(k, p, w, h, d, c=(0x8a5f38, 0x7a5230, 0x9a6e42), r=.11):
    """Blockbau: liegende Stämme, an den Ecken verkämmt"""
    with k.at(p):
        k.box(tint(c[1], .6), (0, 0, 0), (w - .1, h, d - .1), b=0); n = max(2, round(h / (r * 1.85)))
        for i in range(n):
            y = h * (i + .5) / n; [k.rod(tint(k.pick(c), k.R(.9, 1.1)), (-w / 2 - .14, y - .02, z * (d / 2 - r * .5)), (w / 2 + .14, y - .02, z * (d / 2 - r * .5)), r * .98, 6) for z in (1, -1)]; [k.rod(tint(k.pick(c), k.R(.9, 1.1)), (x * (w / 2 - r * .5), y + .05, -d / 2 - .14), (x * (w / 2 - r * .5), y + .05, d / 2 + .14), r * .98, 6) for x in (1, -1)]
def wand_bretter(k, p, w, h, d, c=(0x9a6a3c, 0x85592f, 0xa97a48), liegend=False, rc=EICHE):
    """Stehende (oder liegende) Bretter mit Eckpfosten"""
    with k.at(p):
        k.box(tint(c[1], .55), (0, 0, 0), (w - .02, h, d - .02), b=0)
        for L, t, ry in ((w, d, 0), (d, w, PI / 2), (w, d, PI), (d, w, -PI / 2)):
            with k.at((0, 0, 0), ry):
                if liegend: n = max(2, round(h / .2)); [rel(k, k.pick(c), (0, h * i / n, t / 2 - .01), L, h / n * .95, .035, b=.012) for i in range(n)]
                else: n = max(2, round(L / .24)); [rel(k, k.pick(c), (-L / 2 + L * (i + .5) / n, 0, t / 2 - .01), L / n * .95, h * k.R(.97, 1), .035, b=.012) for i in range(n)]
                [leiste(k, rc, (s * L / 2, 0, t / 2), (s * L / 2, h, t / 2), .13, .06) for s in (1, -1)]; leiste(k, rc, (-L / 2, h - .06, t / 2), (L / 2, h - .06, t / 2), .12, .07)
def wand_flecht(k, p, w, h, d, c=(0xb08a52, 0x9a7542, 0xc29c62), rc=EICHE, lehm=None):
    """Flechtwerk zwischen Pfählen; lehm = Farbe eines Lehmbewurfs im unteren Teil"""
    with k.at(p):
        for L, t, ry in ((w, d, 0), (d, w, PI / 2), (w, d, PI), (d, w, -PI / 2)):
            with k.at((0, 0, 0), ry):
                n, m = max(2, round(L / .26)), max(2, round(h / .17)); V, F, C = [], [], []
                for j in range(m):
                    for i in range(n): x0, x1, y0, y1 = -L / 2 + L * i / n, -L / 2 + L * (i + 1) / n, h * j / m, h * (j + 1) / m; z = t / 2 + (.035 if (i + j) % 2 else -.01); o = len(V); V += [(x0, y0, t / 2), (x0, y1, t / 2), ((x0 + x1) / 2, y0, z), ((x0 + x1) / 2, y1, z), (x1, y0, t / 2), (x1, y1, t / 2)]; q = tint(k.pick(c), k.R(.85, 1.1)); F += [(o, o + 2, o + 3, o + 1), (o + 2, o + 4, o + 5, o + 3)]; C += [tint(q, 1.08), tint(q, .86)]
                faces(k, V, F, C); lehm and rel(k, lehm, (0, 0, t / 2), L, h * .45, .05); [leiste(k, rc, (-L / 2 + L * i / 3, 0, t / 2), (-L / 2 + L * i / 3, h + .05, t / 2), .09, .07) for i in range(4)]
        faces(k, [(x * w / 2, h, z * d / 2) for x, z in ((-1, 1), (1, 1), (1, -1), (-1, -1))], [(0, 1, 2, 3)], [rgb(c[1])])
def wand_papier(k, p, w, h, d, c=0xf3ead6, rc=0x5a3626, feld=.5, fuss=True):
    """Asiatischer Ständerbau: helle Felder zwischen dunklen Pfosten, feines Gitter"""
    with k.at(p):
        kern(k, c, w, h, d)
        for L, t, ry in ((w, d, 0), (d, w, PI / 2), (w, d, PI), (d, w, -PI / 2)):
            with k.at((0, 0, 0), ry):
                n = max(2, round(L / feld)); z = t / 2; [leiste(k, rc, (-L / 2, h * y, z), (L / 2, h * y, z), .09, .05) for y in (.04, .95)]; fuss and [rel(k, tint(rc, 1.5), (-L / 2 + L * (i + .5) / n, .06, z), L / n - .06, h * .28, .02, b=.01) for i in range(n)]
                for i in range(n + 1): x = -L / 2 + L * i / n; leiste(k, rc, (x, 0, z), (x, h, z), .1, .06)
                [flach(k, rc, (-L / 2 + L * (i + .5) / n, h * .36, z + .01), .025, h * .56) for i in range(n)]; [flach(k, rc, (0, h * y, z + .011), L, .025) for y in (.5, .72)]
def wand_marmor(k, p, w, h, d, c=MARMOR, n=None, fries=T, pc=MARMOR2):
    """Marmorwand mit Wandpfeilern, Sockel und Fries in Spielerfarbe"""
    with k.at(p):
        kern(k, c, w, h, d)
        for L, t, ry in ((w, d, 0), (d, w, PI / 2), (w, d, PI), (d, w, -PI / 2)):
            with k.at((0, 0, 0), ry): m = n or max(1, round(L / .9)); rel(k, pc, (0, 0, t / 2), L + .1, .16, .06, b=.015); [rel(k, pc, (-L / 2 + .07 + (L - .14) * i / m, .14, t / 2), .15, h - .36, .05, b=.015) for i in range(m + 1)]; fries is not None and flach(k, fries, (0, h - .3, t / 2 + .012), L, .13, m='t' if fries == T else 'v'); rel(k, pc, (0, h - .17, t / 2), L + .14, .11, .08, b=.015)
# ====================================================================== Dachformen. Alle: p = Mitte auf Traufhöhe, w × d = Grundriss der Wand, h = Höhe über der Traufe; Rückgabe = Firsthöhe
# dach(…) und spitzdach(…) stehen in stilbau.py: Satteldach und Turmdach mit n Seiten
def walmdach(k, p, w, d, h, ry=0, over=.28, deck=DT, kurve=1.15, auf=0., grat=EICHE2, first=None, lang=None, gratm='v'):
    """Walm-, Zelt- und geschwungenes Dach. kurve > 1.4 schwingt aus, auf = so hoch heben sich die Ecken (Asien .2 bis .35), lang = halbe Firstlänge"""
    Z, X = d / 2 + over, w / 2 + over; r0 = max(.02, (w - d) / 2 if lang is None else lang); H = lambda f: h * max(0., 1 - f) ** kurve; b = H((d / 2) / Z); lift = lambda q, f: auf * abs(q) ** 3 * f * f
    Wl, Wk = lambda f: r0 + (X - r0) * f, lambda f: max(.004, Z * f)
    with k.at(p, ry):
        for s in (0, PI):
            with k.at((0, 0, 0), s): decken(k, lambda x, f: (x, H(f) - b + lift(x / Wl(f), f), f * Z), Wl, deck)
            with k.at((0, 0, 0), s + PI / 2): decken(k, lambda x, f: (x, H(f) - b + lift(x / Wk(f), f), r0 + (X - r0) * f), Wk, deck, .03)
        for a in (1, -1):
            for c in (1, -1):
                G = [(a * (r0 + (X - r0) * f), H(f) - b + lift(1, f) + .05, c * Z * f) for f in (.0, .35, .7, 1.03)]
                for q, r in zip(G, G[1:]): firstziegel(k, grat if grat is not None else deck.c[0], q, r, .075, gratm, .3) if deck.art == 'moench' else k.beam(tint(grat or deck.c[0], k.R(.9, 1.1)), q, r, .1, .1, 0)
                if auf: q = G[-1]; k.beam(grat or deck.c[0], q, (q[0] * 1.03, q[1] + auf * .55, q[2] * 1.03), .07, .07, 0)
        fc = first if first is not None else grat; y = H(0) - b + .06
        if r0 > .05: k.beam(fc, (-r0 - .08, y, 0), (r0 + .08, y, 0), .15, .17, .02)
        if auf and r0 > .05: [(k.beam(fc, (e * (r0 + .02), y - .02, 0), (e * (r0 + .2), y + .24, 0), .1, .1, 0)) for e in (1, -1)]
        return y
def asiadach(k, p, w, d, h, ry=0, over=.34, deck=D_MOENCH_T, auf=.24, grat=0x4a4f58, giebel=0xf3ead6, zier=GOLD):
    """Fußwalmdach: unten geschwungener Walm, oben kleiner Giebel (Tempel, Hallen in China, Korea, Japan, Vietnam)"""
    with k.at(p, ry): h1 = h * .5; lang = w / 2 - d * .2; walmdach(k, (0, 0, 0), w, d, h1 * 1.5, 0, over, deck, 1.5, auf, grat, lang=lang); y = h1 * .42; f = dach(k, (0, y, 0), 2 * lang + .1, d * .5, h * .78, 0, .1, .12, deck=deck, kurve=1.25, sag=.1, giebel=giebel, fach=False, rand=grat, first=grat); [dreh(k, zier, [(.05, 0), (.09, .08), (.03, .2), (0, .32)], 6, p=(e * (lang + .2), y + f + .16, 0)) for e in (1, -1)]; return y + f
def atriumdach(k, p, w, d, hof=(1., .8), h=.4, ry=0, over=.16, deck=D_MOENCH, grat=MARMOR2, innen=True):
    """Umlaufendes Dach um einen offenen Innenhof (römisches Atrium, chinesischer Hof, Riad); p = Mitte auf Traufhöhe, hof = Öffnung. Rückgabe = Höhe am Hofrand"""
    X1, Z1, X0, Z0 = w / 2 + over, d / 2 + over, hof[0] / 2, hof[1] / 2
    with k.at(p, ry):
        for s, (a0, a1, b0, b1) in ((0, (X0, X1, Z0, Z1)), (PI / 2, (Z0, Z1, X0, X1)), (PI, (X0, X1, Z0, Z1)), (-PI / 2, (Z0, Z1, X0, X1))):
            with k.at((0, 0, 0), s): decken(k, lambda x, f: (x, h * (1 - f), b0 + (b1 - b0) * f), lambda f: a0 + (a1 - a0) * f, deck); flach(k, PUTZ, (0, -.4, -b0), 2 * a0, h + .4) if innen else None; k.beam(grat, (-a0 - .03, h + .02, b0), (a0 + .03, h + .02, b0), .1, .1, 0); firstziegel(k, deck.c[0] if deck.m == 'v' else TON, (a0, h + .03, b0), (a1, .03, b1), .07, 'v', .3)
    return p[1] + h
def pagode(k, p, w, n=3, h=.85, wand=None, deck=D_MOENCH_T, auf=.2, grat=0x4a4f58, schmal=.8):
    """n Stockwerke, jedes mit geschwungenem Dach; oben Ringspitze"""
    wand = wand or wand_papier; y = p[1]
    for i in range(n): v = w * schmal ** i; hh = h * (.94 ** i); wand(k, (p[0], y, p[2]), v, hh, v); y += hh; e = walmdach(k, (p[0], y, p[2]), v, v, v * (.62 if i == n - 1 else .5), 0, .3, deck, 1.4, auf, grat, lang=.02 if i == n - 1 else v * .32); y += e if i == n - 1 else v * .14
    k.rod(GOLD, (p[0], y - .1, p[2]), (p[0], y + .7, p[2]), .03, 5, .5); [dreh(k, GOLD, [(.03, 0), (.13 - i * .025, .03), (.03, .06)], 8, p=(p[0], y + .08 + i * .13, p[2])) for i in range(4)]; return y + .7
def pultdach(k, p, w, d, h=.3, ry=0, deck=D_BOHLE, seite=.1, kurve=1., rand=EICHE2):
    """Schleppdach: p = Mitte der hohen Hinterkante, fällt um h nach vorn (+z) über die Tiefe d"""
    with k.at(p, ry): decken(k, lambda x, f: (x, -h * max(0., f) ** (1 / kurve), d * f), lambda f: w / 2 + seite, deck, unten=True); rand is not None and [k.beam(rand, (e * (w / 2 + seite), .02, 0), (e * (w / 2 + seite), -h + .0, d + .03), .07, .12, 0) for e in (1, -1)]
def tonnendach(k, p, w, d, h, ry=0, over=.1, seite=.1, deck=D_MOENCH, stirn=PUTZ):
    """Tonnengewölbe, Achse entlang x"""
    Z = d / 2 + over; L = w / 2 + seite; S = lambda x, f: (x, h * math.cos(f * PI / 2), Z * math.sin(f * PI / 2))
    with k.at(p, ry):
        for s in (0, PI):
            with k.at((0, 0, 0), s): decken(k, S, lambda f: L, deck)
        if stirn is not None: O = [(math.sin(a) * (Z - .05), math.cos(a) * (h - .03)) for a in [(-.5 + i / 10) * PI for i in range(11)]]; [faces(k, [(e * w / 2, y, z) for z, y in O], [tuple(range(11)) if e < 0 else tuple(reversed(range(11)))], [rgb(stirn)]) for e in (1, -1)]; [[leiste(k, tint(stirn, 1.1), (e * L, a[1], a[0]), (e * L, b[1], b[0]), .12, .05, (e, 0, 0)) for a, b in zip(O, O[1:])] for e in (1, -1)]
    return h
FORMEN = {'rund': ((1, 0), (.97, .25), (.87, .5), (.7, .71), (.5, .87), (.26, .97), (0, 1)), 'flach': ((1, 0), (.9, .3), (.72, .58), (.45, .84), (.2, .96), (0, 1)), 'zwiebel': ((.8, 0), (1.02, .14), (1.1, .3), (1.0, .48), (.72, .64), (.38, .78), (.14, .9), (0, 1)), 'spitz': ((1, 0), (1.0, .2), (.9, .42), (.7, .62), (.42, .8), (.16, .93), (0, 1)), 'glocke': ((1.15, 0), (.98, .1), (.86, .35), (.72, .55), (.4, .74), (.16, .84), (.1, .95), (0, 1)), 'ei': ((.95, 0), (1.05, .22), (1.0, .48), (.8, .7), (.45, .9), (0, 1)), 'stupa': ((1, 0), (1.02, .3), (.95, .55), (.7, .78), (.3, .92), (.2, 1), (0, 1))}
def kuppel(k, p, r, h=None, form='rund', c=T, c2=None, n=14, rippen=None, spitze=GOLD, ring=MARMOR2, m=None):
    """Kuppel oder Zwiebel: form siehe FORMEN; c = T in Spielerfarbe, c2 = Wechselfarbe je Feld, rippen = Farbe der Grate, ring = Farbe des Auflagers"""
    h = h or r; P = [(a * r, b * h) for a, b in FORMEN[form]]
    with k.at(p):
        V = [(math.sin(w / n * TAU) * a, b, math.cos(w / n * TAU) * a) for a, b in P[:-1] for w in range(n)] + [(0, h, 0)]; q = len(P) - 1; F, C, MM = [], [], []
        for i in range(q):
            for w in range(n):
                x = (w + 1) % n; F.append((i * n + w, i * n + x, (i + 1) * n + x, (i + 1) * n + w) if i < q - 1 else (i * n + w, i * n + x, q * n)); zwei = c2 is not None and w % 2; cc = c2 if zwei else c; t = cc == T; C.append(tint(ZIEGEL if t else cc, ((.56 if w % 2 else .64) if t else k.R(.94, 1.05)) * (.9 + .25 * i / q))); MM.append(m or ('t' if t else 'v'))
        for mm in set(MM): faces(k, V, [f for f, z in zip(F, MM) if z == mm], [f for f, z in zip(C, MM) if z == mm], mm)
        if rippen is not None: [k.beam(rippen, (math.sin(w) * a[0], a[1], math.cos(w) * a[0]), (math.sin(w) * b[0], b[1], math.cos(w) * b[0]), .05, .05, 0) for w in [i / (n // 2) * TAU for i in range(n // 2)] for a, b in zip(P[:-1], P[1:-1])]
        if ring is not None: dreh(k, ring, [(P[0][0] * 1.0, -.1), (P[0][0] * 1.12, -.08), (P[0][0] * 1.12, .03), (P[0][0] * .98, .05)], n)
        if spitze is not None: dreh(k, spitze, [(r * .1, h - .03), (r * .14, h + r * .1), (r * .04, h + r * .2), (r * .07, h + r * .3), (0, h + r * .55)], 7)
    return h
def zinnen(k, w, d, y, p=(0, 0), art='block', c=FELS2, s=.24, h=.24, abst=.44, t=.14, seiten=(0, 1, 2, 3), deckel=None):
    """Zinnenkranz auf einem Rechteck. art: block · spitz · rund (Lehm) · stufe (Orient) · schwalbe (Italien)"""
    U = {'spitz': [(-.5, 0), (.5, 0), (.5, .6), (0, 1.1), (-.5, .6)], 'rund': [(-.5, 0), (.5, 0), (.42, .6), (.2, .95), (-.2, .95), (-.42, .6)], 'stufe': [(-.6, 0), (.6, 0), (.6, .4), (.36, .4), (.36, .75), (.14, .75), (.14, 1.1), (-.14, 1.1), (-.14, .75), (-.36, .75), (-.36, .4), (-.6, .4)], 'schwalbe': [(-.5, 0), (.5, 0), (.5, 1.1), (0, .65), (-.5, 1.1)]}.get(art)
    for i, (L, q) in enumerate(((w, d), (d, w), (w, d), (d, w))):
        if i not in seiten: continue
        n = max(2, round(L / abst))
        with k.at((p[0], y, p[1]), i * PI / 2):
            for j in range(n):
                x = -L / 2 + s / 2 + (L - s) * j / (n - 1); col = tint(c, k.R(.9, 1.08))
                if U: m = len(U); faces(k, [(x + a * s, b * h, q / 2 - z) for z in (0, t) for a, b in U], [tuple(range(m)), tuple(reversed(range(m, 2 * m)))] + [(a, m + a, m + (a + 1) % m, (a + 1) % m) for a in range(1, m)], [col, tint(col, .9)] + [tint(col, 1.12)] * (m - 1))
                else: k.box(col, (x, 0, q / 2 - t / 2), (s, h * k.R(.92, 1.06), t), b=0); deckel and k.box(deckel, (x, h, q / 2 - t / 2), (s + .05, .05, t + .05), b=0)
def flachdach(k, p, w, d, art='rund', c=LEHM, h=.22, decke=None, rand=.1, **kw):
    """Flachdach mit Brüstung und Zinnen; decke = Farbe der Dachfläche"""
    with k.at(p): k.box(c, (0, 0, 0), (w + .06, rand, d + .06), b=0); k.box(decke or tint(c, .86), (0, rand - .03, 0), (w - .2, .04, d - .2), b=0); zinnen(k, w + .06, d + .06, rand, art=art, c=c, h=h, **kw)
    return rand
def zelt(k, p, w, d, h, ry=0, deck=D_TUCH, offen=True, c=0xe9dcc0, stange=EICHE2):
    """Firstzelt bis zum Boden, Eingang an +z; w = Breite, d = Tiefe"""
    with k.at(p, ry):
        for s in (1, -1):
            with k.at((0, 0, 0), s * PI / 2): decken(k, lambda x, f: (x * (1 + .03 * f), h * max(0., 1 - f) ** 1.12 + .1, w / 2 * f), lambda f: d / 2, deck)
        for e in (1, -1):
            z = e * (d / 2 - .04); O = [(0, h + .05), (-w / 2 * .5, h * .46 + .1), (-w / 2 * .96, .05), (w / 2 * .96, .05), (w / 2 * .5, h * .46 + .1)]
            if e < 0 or not offen: faces(k, [(x, y, z) for x, y in O], [tuple(range(5)) if e > 0 else tuple(reversed(range(5)))], [rgb(c)])
            else: faces(k, [(x, y, z - .15) for x, y in O], [tuple(range(5))], [rgb(0x3a2a20)]); [faces(k, [(0, h, z), (s * .07, h * .6, z + .03), (s * w * .3, .05, z + .12), (s * w / 2 * .96, .05, z), (s * w / 2 * .5, h * .46 + .1, z)], [(0, 1, 2, 3, 4) if s < 0 else (4, 3, 2, 1, 0)], [tint(c, .96 if s > 0 else 1.04)]) for s in (1, -1)]
            k.rod(stange, (0, 0, e * (d / 2 + .02)), (0, h + .3, e * (d / 2 + .02)), .035, 5); knauf(k, GOLD, (0, h + .34, e * (d / 2 + .02)), .055)
        [k.beam(ROPE, (s * w * .5, .14, z), (s * (w * .5 + .22), 0, z), .02, .02, 0) for s in (1, -1) for z in (-d * .36, 0, d * .36)]
def rundzelt(k, p, r, h, wandh=.6, deck=D_TUCH, n=10, c=0xe9dcc0, tuer_=True):
    """Rundes Festzelt mit senkrechter Wand"""
    with k.at(p): dreh(k, [tint(c, .9)], [(r, 0), (r * .97, wandh)], n, r=(0, PI / n, 0)); spitzdach(k, (0, wandh - .03, 0), r * 1.12 * math.cos(PI / n), h, n=n, deck=deck.neu(br=9, la=.5), R=lambda f: r * 1.12 * (.08 + .92 * max(0., f) ** .9)) if deck.c2 is None else [None for s in range(n) for _ in [0] if _einfeld(k, r * 1.12, h, wandh - .03, n, s, deck)]; tuer_ and flach(k, 0x3a2a20, (0, 0, r * .97), r * .6, wandh * .95); k.rod(EICHE2, (0, wandh + h * .9, 0), (0, wandh + h + .35, 0), .035, 5)
def _einfeld(k, r, h, y, n, s, D):
    with k.at((0, y, 0), s * TAU / n): tw = math.tan(PI / n); decken(k, lambda x, f: (x, h * max(0., 1 - f) ** 1.1, r * f), lambda f: max(.004, tw * r * f), Deck('tuch', [D.c2 if s % 2 else D.c[0]], 'v' if s % 2 else D.m, 9), .02)
def jurte(k, p, r=1., h=.75, kh=.55, c=0xece3d0, band=T, tuerc=0xb5392c, seil=0x8a5a34):
    """Filzjurte: Wand, Kuppeldach, Rauchring mit Rauchmarke, bemalte Tür nach +z"""
    with k.at(p):
        dreh(k, [tint(c, .86), c, tint(c, .94), c, tint(c, 1.04), 0x6a4630], [(r * .97, 0), (r, h * .3), (r, h), (r * 1.05, h + .02), (r * .68, h + kh * .6), (r * .25, h + kh), (r * .22, h + kh + .08)], 16); dreh(k, band, [(r * 1.012, h * .62), (r * 1.012, h * .84)], 16, 't' if band == T else 'v'); [dreh(k, seil, [(r * 1.015, y), (r * 1.03, y + .025), (r * 1.015, y + .05)], 16) for y in (h * .22, h * .5)]
        [k.beam(seil, (math.sin(a) * r * 1.06, h + .02, math.cos(a) * r * 1.06), (math.sin(a) * r * .26, h + kh + .03, math.cos(a) * r * .26), .03, .03, 0) for a in [i / 8 * TAU + .2 for i in range(8)]]; flach_oben(k, 0x1c1512, (0, h + kh + .085, 0), r * .2); k.mark('smoke', (0, h + kh + .1, 0)); rel(k, EICHE2, (0, 0, r * .98), .62, h * .95, .08); rel(k, tuerc, (0, .04, r * .98 + .07), .46, h * .82, .03); sternchen(k, (0, h * .5, r * .98 + .11), .12)
def tipi(k, p, r=.9, h=2., deck=None, band=T, n=9):
    """Stangenzelt aus Häuten, Rauch an der Spitze"""
    with k.at(p):
        c = 0xd9bf94; dreh(k, [tint(c, .8), T if band == T else band, c, tint(c, 1.06), 0x6a5038], [(r, 0), (r * .86, h * .14), (r * .74, h * .26), (r * .4, h * .6), (r * .12, h * .9), (r * .1, h * .92)], n) if band != T else [dreh(k, q, P, n, m) for q, P, m in ((tint(c, .8), [(r, 0), (r * .86, h * .14)], 'v'), (T, [(r * .86, h * .14), (r * .74, h * .26)], 't'), ([c, tint(c, 1.06)], [(r * .74, h * .26), (r * .4, h * .6), (r * .12, h * .9)], 'v'))]
        [k.beam(EICHE2, (math.sin(a) * r * .12, h * .86, math.cos(a) * r * .12), (-math.sin(a) * r * .22, h * 1.12, -math.cos(a) * r * .22), .035, .035, 0) for a in [i / 6 * TAU for i in range(6)]]; k.mark('smoke', (0, h * .98, 0))
        with k.at((0, 0, r * .99), 0, 1, -math.atan(r / h)): faces(k, [(-.2, 0, .02), (.2, 0, .02), (.0, h * .42, .02)], [(0, 1, 2)], [rgb(0x3a2a20)]); [faces(k, [(s * .2, 0, .025), (s * .32, 0, .1), (0, h * .44, .03)], [(0, 1, 2) if s > 0 else (1, 0, 2)], [tint(c, 1.1)]) for s in (1, -1)]
def rundhuette(k, p, r=1., h=.8, dh=1.1, c=LEHM, deck=D_STROH, band=None, n=10, tuer_=True, spitze=EICHE2, rauch=True):
    """Runde Lehmhütte mit Kegeldach; band = bemalter Streifen"""
    with k.at(p):
        dreh(k, [tint(c, .84), c, c], [(r * 1.04, 0), (r, .18), (r * .97, h * .6), (r * .96, h)], 14); band is not None and dreh(k, band, [(r * .995, h * .5), (r * .985, h * .68)], 14, 't' if band == T else 'v'); spitzdach(k, (0, h - .05, 0), r * 1.28, dh, n=n, deck=deck, spitze=False, R=lambda f: r * 1.28 * max(0., f) ** .95)
        k.cone(spitze, (0, h + dh - .2, 0), .12, .4, 6); rauch and k.mark('smoke', (0, h + dh + .1, 0))
        if tuer_: flach(k, 0x2c2018, (0, .02, r * 1.02), .42, h * .8); [rel(k, EICHE2, (s * .25, 0, r * .96), .1, h * .84, .1) for s in (1, -1)]; rel(k, EICHE2, (0, h * .8, r * .96), .62, .1, .12)
def langhaus(k, p, w, d, h=1.6, ry=0, wandh=.55, deck=D_GRAS, bauch=.16, wand=(0x8a5f38, 0x7a5230, 0x9a6e42), giebelzier=True, first=EICHE2, rc=EICHE):
    """Langhaus: bauchiger Grundriss, Dach fast bis zum Boden, gekreuzte Giebelbretter. First entlang x, Rückgabe Firsthöhe"""
    with k.at(p, ry):
        Z = lambda x: (d / 2 + .3) * (1 - bauch * (2 * x / w) ** 2); L = w + .3; Y = lambda x, f: wandh + h * max(0., 1 - f) ** 1.15 - .12 + .16 * (2 * x / L) ** 2 * (1 - f)
        for s in (0, PI):
            with k.at((0, 0, 0), s): decken(k, lambda x, f: (x, Y(x, f), f * Z(x)), lambda f: L / 2, deck); n = 8; [rel(k, k.pick(wand), ((-.5 + (i + .5) / (2 * n)) * w, 0, Z((-.5 + (i + .5) / (2 * n)) * w) - .34), w / 2 / n * .95, wandh + .1, .07) for i in range(2 * n)]
        for e in (1, -1):
            x = e * w / 2; z = Z(x) - .2; O = [(-z, 0), (z, 0), (z, wandh), (0, Y(x, 0) - .05), (-z, wandh)]; faces(k, [(x, y, a) for a, y in O], [tuple(range(5)) if e < 0 else tuple(reversed(range(5)))], [rgb(tint(wand[0], .8))]); [leiste(k, k.pick(wand), (x, 0, a), (x, wandh + (Y(x, 0) - wandh) * (1 - abs(a) / z) - .05, a), .2, .05, (e, 0, 0)) for a in [-z + 2 * z * (i + .5) / 7 for i in range(7)]]
            xe = e * (L / 2 + .03); [k.beam(rc, (xe, Y(xe, 1) - .05, s * Z(xe) * 1.05), (xe, Y(xe, 0) + (.35 if giebelzier else 0), -s * (.24 if giebelzier else 0)), .1, .16, 0) for s in (1, -1)]
        firstkappe(k, first, [(x, Y(x, 0) + .05, 0) for x in (-L / 2 - .1, 0, L / 2 + .1)], .1); return Y(0, 0)
# ====================================================================== Säulen, Bögen, Treppen, Podeste
def saeule(k, p, h=1.3, r=.1, art='dorisch', c=MARMOR, c2=None, m='v'):
    """art: dorisch · ionisch · aegypt (Papyrus) · persisch (Stierkapitell) · holz (Pfosten mit Kopfband) · rund (glatt, Asien) · ziegel"""
    c2 = c2 or c
    with k.at(p):
        if art == 'holz': balken(k, (0, 0, 0), (0, h, 0), r * 1.9, c if c != MARMOR else EICHE); k.box(FELS, (0, -.02, 0), (r * 3, .1, r * 3), b=0); return [k.beam(c if c != MARMOR else EICHE, (0, h - .34, 0), (e * .3, h - .02, 0), r * 1.1, r * 1.1, 0) for e in (1, -1)]
        if art == 'rund': k.box(FELS2, (0, 0, 0), (r * 2.8, .08, r * 2.8), b=0); return dreh(k, [c, c2], [(r, .08), (r * .95, h - .12), (r * .95, h)], 8, m)
        if art == 'ziegel': return wand_ziegel(k, (0, 0, 0), r * 2.4, h, r * 2.4, n=1, baender=(.95,), ce=None)
        k.box(c2, (0, 0, 0), (r * 2.7, .08, r * 2.7), b=0); P = {'dorisch': [(r * 1.12, .07), (r, .16), (r * .82, h - .18), (r * 1.25, h - .08)], 'ionisch': [(r * 1.25, .07), (r * 1.2, .13), (r * .92, .17), (r * .8, h - .2), (r * 1.1, h - .09)], 'aegypt': [(r * .8, .07), (r * 1.15, .2), (r, h * .7), (r * .75, h * .76), (r * .8, h * .8), (r * 1.6, h - .08)], 'persisch': [(r * 1.5, .07), (r * .9, .24), (r * .72, h - .34), (r * 1.1, h - .28), (r * .7, h - .2), (r * 1.1, h - .08)]}[art]
        dreh(k, [c2] + [c] * (len(P) - 2) if art != 'aegypt' else [c, c, c2, GOLD, c2], P, 9, m); k.box(c2, (0, h - .09, 0), (r * 2.9, .09, r * 2.9), b=0)
        if art == 'ionisch': [k.rod(c2, (e * r * 1.1, h - .13, -r * 1.1), (e * r * 1.1, h - .13, r * 1.1), r * .42, 6) for e in (1, -1)]
        if art == 'persisch': [k.box(c2, (e * r * 1.7, h - .26, 0), (r * 1.5, .17, r * 1.4), b=0) for e in (1, -1)]
def bogenlinie(w, h, art='rund', n=8):
    """Umriss einer Bogenöffnung der Breite w, Scheitelhöhe h: Punkte von links nach rechts über den Scheitel"""
    a = w / 2
    if art == 'flach': return [(-a, h), (a, h)]
    if art == 'stufen': return [(-a, h * .6), (-a * .66, h * .6), (-a * .66, h * .8), (-a * .33, h * .8), (-a * .33, h), (a * .33, h), (a * .33, h * .8), (a * .66, h * .8), (a * .66, h * .6), (a, h * .6)]
    if art == 'spitz': y0 = h - a * 1.5; L = [(-a * math.cos(t * PI / 2) ** .8, y0 + (h - y0) * math.sin(t * PI / 2) ** 1.25) for t in [i / (n // 2) for i in range(n // 2 + 1)]]; return L + [(-x, y) for x, y in reversed(L[:-1])]
    if art == 'kiel': y0 = h - a * 1.5; L = [(-a, y0), (-a * .94, y0 + a * .5), (-a * .7, y0 + a * .9), (-a * .3, y0 + a * 1.15), (0, h)]; return L + [(-x, y) for x, y in reversed(L[:-1])]
    if art == 'hufeisen': R = a * 1.0; y0 = h - R; return [(-a * .84, y0 - R * .55)] + [(-math.cos(i / n * PI) * R, y0 + math.sin(i / n * PI) * R) for i in range(n + 1)] + [(a * .84, y0 - R * .55)]
    return [(-math.cos(i / n * PI) * a, h - a + math.sin(i / n * PI) * a) for i in range(n + 1)]
def bogenwand(k, p, w, h, d=.3, n=3, bw=None, bh=None, art='rund', c=PUTZ, cb=MARMOR2, ry=0, steine=True, hinten=True, kaempfer=True, dunkel=None, deckel=True):
    """Mauer mit n offenen Bögen (Laubengang, Aquädukt, Kreuzgang). cb = Farbe der Bogensteine, dunkel = geschlossene Rückwand in dieser Farbe"""
    s = w / n; bw = bw or s * .68; bh = bh or h * .8; O = bogenlinie(bw, bh, art)
    with k.at(p, ry):
        for i in range(n):
            x0 = -w / 2 + s * (i + .5); Q = [(-bw / 2, 0)] + O + [(bw / 2, 0)]; Q = [(x, max(0, y)) for x, y in Q]; V, F, C = [], [], []
            for z, v in ((d / 2, 1), (-d / 2, -1)):
                if v < 0 and not hinten: continue
                o = len(V); m = len(O); V += [(x0 + x, y, z) for x, y in O] + [(x0 + x, h, z) for x, y in O]; g = [(o + j, o + j + 1, o + m + j + 1, o + m + j) for j in range(m - 1) if abs(O[j][0] - O[j + 1][0]) > 1e-4]; q = len(V); xl, xr = -s / 2, s / 2; V += [(x0 + a, b, z) for a, b in ((xl, 0), (-bw / 2, 0), O[0], (O[0][0], h), (xl, h), (xr, h), (O[-1][0], h), O[-1], (bw / 2, 0), (xr, 0))]; g += [(q, q + 1, q + 2, q + 3, q + 4), (q + 5, q + 6, q + 7, q + 8, q + 9)]; F += g if v > 0 else [tuple(reversed(f)) for f in g]; C += [tint(c, k.R(.97, 1.03)) for _ in g]
            o = len(V); V += [(x0 + x, y, z) for z in (d / 2, -d / 2) for x, y in Q]; m = len(Q); F += [(o + j, o + m + j, o + m + j + 1, o + j + 1) for j in range(m - 1)]; C += [tint(c, .86)] * (m - 1); faces(k, V, F, C)
            if steine and art not in ('flach', 'stufen'): [leiste(k, mix(cb, MARMOR3, k.R(0, .5)), (x0 + a[0], a[1], d / 2), (x0 + b[0], b[1], d / 2), .15, .05) for a, b in zip(O, O[1:])]
            elif steine: rel(k, cb, (x0, bh, d / 2), bw + .2, .13, .06)
            if kaempfer and art != 'flach': [rel(k, cb, (x0 + e * (bw / 2 + .08), max(.1, O[0][1] - .08), d / 2), .2, .1, .07, b=.015) for e in (1, -1)]
            if dunkel is not None: flach(k, dunkel, (x0, 0, -d / 2 + .01), bw + .02, bh + .01)
        [faces(k, [(e * w / 2, 0, -e * d / 2), (e * w / 2, 0, e * d / 2), (e * w / 2, h, e * d / 2), (e * w / 2, h, -e * d / 2)], [(1, 0, 3, 2)], [rgb(c)]) for e in (1, -1)]
        if deckel: k.box(cb, (0, h, 0), (w + .08, .09, d + .12), b=0)
def treppe(k, p, w, n=3, ry=0, c=FELS2, tief=.22, h=.1, wange=None):
    """n Stufen, p = Fuß der Wand oben an der Treppe, läuft nach +z aus; wange = Farbe der Seitenmauern"""
    with k.at(p, ry): [k.box(tint(c, k.R(.94, 1.05)), (0, 0, tief * (n - i) / 2), (w + k.R(-.01, .02), h * (i + 1), tief * (n - i)), b=0) for i in range(n)]; wange is not None and [k.box(wange, (e * (w / 2 + .1), 0, tief * n / 2), (.2, h * n + .06, tief * n + .06), b=.02) for e in (1, -1)]
def podest(k, p, w, d, h=.3, n=1, c=MARMOR2, c2=MARMOR, stufe=.12):
    """Stufenunterbau eines Tempels, n Absätze. Gibt die Oberkante zurück"""
    for i in range(n): k.box(c2 if i == n - 1 else tint(c, k.R(.95, 1.03)), (p[0], p[1] + h * i / n, p[2]), (w + 2 * stufe * (n - 1 - i), h / n, d + 2 * stufe * (n - 1 - i)), b=.02)
    return p[1] + h
def stufenpyramide(k, p, w, d, h, n=4, c=SAND, c2=None, schmal=.5, treppe_=True, wand=None, rand=None, zu=.12):
    """n geböschte Stufen; schmal = Breite oben im Verhältnis zu unten; treppe_ = Treppe auf der Vorderseite. Gibt (Höhe, Breite oben, Tiefe oben) zurück"""
    hh = h / n
    with k.at(p):
        for i in range(n):
            f = 1 - (1 - schmal) * i / max(1, n - 1); a, b = w * f, d * f
            with k.at((0, hh * i, 0)): (wand or (lambda k, q, a, hh, b: kern(k, c if i % 2 == 0 else c2 or c, a, hh, b, zu=zu)))(k, (0, 0, 0), a, hh, b); rand is not None and [rel(k, rand, (math.sin(r) * (q / 2 - zu * hh), hh - .11, math.cos(r) * (q / 2 - zu * hh)), l - 2 * zu * hh + .06, .11, .05, r) for r, q, l in ((0, b, a), (PI / 2, a, b), (PI, b, a), (-PI / 2, a, b))]
        if treppe_: m = max(4, round(h / .14)); z1, z0 = d * schmal / 2, d / 2 + .25; tw = w * schmal * .55; [k.box(tint(c, 1.06 if j % 2 else .96), (0, 0, z1 / 2 + (z0 + (z1 - z0) * j / m) / 2 - .1), (tw, h * (j + 1) / m, z0 + (z1 - z0) * j / m - z1 + .2), b=0) for j in range(m)]; [k.beam(c2 or tint(c, 1.1), (e * (tw / 2 + .08), .08, z0 + .05), (e * (tw / 2 + .08), h + .1, z1 + .02), .16, .2, 0) for e in (1, -1)]
    return p[1] + h, w * schmal, d * schmal
def giebelfront(k, p, w, d=.8, h=1.3, n=4, c=MARMOR, deck=D_MOENCH_T, dh=None, art='dorisch', feld=None, r=.09, ry=0, tiefe=None, stufen=2, schild=.17, hinten=True, feldm='v'):
    """Säulenvorhalle mit Giebel; p = Mitte der Rückseite am Boden, ragt d nach vorn. tiefe = Länge des Dachs nach hinten (Standard d). Gibt die Firsthöhe zurück"""
    dh = dh or w * .26
    with k.at(p, ry):
        for i in range(stufen): k.box(tint(MARMOR2, 1 - .03 * i), (0, i * .09, d / 2 + .06), (w + .3 - i * .14, .09, d + .36 - i * .16), b=0)
        y = stufen * .09; [saeule(k, (-w / 2 + .12 + (w - .24) * i / (n - 1), y, d - .08), h, r, art, c) for i in range(n)]; hinten and [saeule(k, (e * (w / 2 - .12), y, .1), h, r, art, c) for e in (1, -1)]
        k.box(c, (0, y + h, d / 2 - .02), (w + .1, .16, d + .12), b=0); flach(k, T, (0, y + h + .035, d + .045), w + .02, .085, m='t'); t = tiefe or d; f = dach(k, (0, y + h + .16, d + .04 - t / 2), t, w, dh, PI / 2, .14, .06, deck=deck, kurve=1, sag=0, giebel=feld if feld is not None else MARMOR2, fach=False, rand=c, first='ziegel'); rel(k, c, (0, y + h + .14, d + .04), w + .2, .07, .1, b=.01)
        schild and wappen(k, (0, y + h + .2 + dh * .3, d + .08), schild); return y + h + .16 + f
# ====================================================================== Fenster und Türen je Kultur
def fenster_bogen(k, p, w=.34, h=.56, ry=0, art='rund', c=MARMOR2, licht=GLUT, gitter=EICHE, bank=True, tuch=None):
    """Bogenfenster (rund, spitz, kiel, hufeisen) mit Rahmen und Gitter; tuch = Klapptuch in Spielerfarbe"""
    with k.at(p, ry):
        O = bogenlinie(w, h, art, 6); faces(k, [(w / 2, 0, .015)] + [(x, y, .015) for x, y in reversed(O)] + [(-w / 2, 0, .015)], [tuple(range(len(O) + 2))], [rgb(licht)], 'g'); [leiste(k, c, (a[0], a[1], 0), (b[0], b[1], 0), .1, .05) for a, b in zip(O, O[1:])]; [rel(k, c, (e * (w / 2 + .015), 0, 0), .1, O[0][1] + .01, .05, b=.01) for e in (1, -1)]; bank and rel(k, c, (0, -.09, 0), w + .24, .1, .1, b=.015)
        if gitter is not None: flach(k, gitter, (0, 0, .025), .03, h * .97); [flach(k, gitter, (0, h * y, .026), w * .97, .03) for y in (.3, .6)]
        if tuch: pultdach(k, (0, h + .08, .02), w + .1, .34, .2, 0, D_TUCH_T, 0, rand=None)
def fenster_schlitz(k, p, w=.12, h=.42, ry=0, c=FELS2, licht=GLUT):
    with k.at(p, ry): flach(k, licht, (0, 0, .015), w, h, m='g'); [rel(k, c, (e * (w / 2 + .05), -.02, 0), .12, h + .04, .06) for e in (1, -1)]; rel(k, c, (0, h, 0), w + .22, .1, .07); rel(k, c, (0, -.1, 0), w + .22, .1, .07)
def fenster_gitter(k, p, w=.46, h=.4, ry=0, c=0x5a3626, licht=GLUT, n=4):
    """Papierfenster mit Holzgitter (Ostasien)"""
    with k.at(p, ry): flach(k, licht, (0, 0, .015), w, h, m='g'); [flach(k, c, (-w / 2 + w * i / n, 0, .022), .025, h) for i in range(1, n)]; [flach(k, c, (0, h * y, .023), w, .025) for y in (.33, .66)]; [rel(k, c, (e * (w / 2 + .03), -.04, 0), .07, h + .08, .05, b=.01) for e in (1, -1)]; [rel(k, c, (0, y, 0), w + .16, .07, .06, b=.01) for y in (-.07, h)]
def fenster_rund(k, p, r=.2, ry=0, c=FELS2, licht=GLUT, gitter=EICHE, n=8):
    with k.at(p, ry): faces(k, [(math.cos(i / n * TAU) * r, math.sin(i / n * TAU) * r, .015) for i in range(n)], [tuple(range(n))], [rgb(licht)], 'g'); [leiste(k, c, (math.cos(a) * r, math.sin(a) * r, 0), (math.cos(b) * r, math.sin(b) * r, 0), .1, .06) for a, b in [(i / n * TAU, (i + 1) / n * TAU) for i in range(n)]]; flach(k, gitter, (0, -r, .025), .03, 2 * r); flach(k, gitter, (0, -.015, .026), 2 * r, .03)
def tuer_art(k, p, w=.56, h=1., ry=0, art='spitz', c=EICHE2, rahmen=FELS2, band=EISEN, offen=False, stufe=True, fluegel=2, knaeufe=GOLD):
    """Tür mit Bogen art (spitz, kiel, hufeisen, flach, stufen, rund) und Steinrahmen; offen = dunkler Eingang; für runde Bohlentüren reicht tuer(…)"""
    with k.at(p, ry):
        O = bogenlinie(w, h, art, 6); O = [(x, max(0, y)) for x, y in O]; V = [(w / 2, 0, .015)] + [(x, y, .015) for x, y in reversed(O)] + [(-w / 2, 0, .015)]; faces(k, V, [tuple(range(len(V)))], [rgb(0x2c2018 if offen else c)]); [leiste(k, mix(rahmen, MARMOR3, k.R(0, .3)), (a[0], a[1], 0), (b[0], b[1], 0), .14, .08) for a, b in zip(O, O[1:])]; [rel(k, rahmen, (e * (w / 2 + .03), 0, 0), .15, O[0][1] + .01, .08) for e in (1, -1)]
        if not offen: y1 = O[0][1]; fluegel > 1 and flach(k, 0x2c2018, (0, 0, .03), .025, h * .96); [flach(k, band, (0, y1 * q, .028), w * .94, .05) for q in (.2, .55, .9)]; [knauf(k, knaeufe, (e * w * .12, h * .42, .05), .03) for e in ((1, -1) if fluegel > 1 else (1,))]
        if stufe: k.box(rahmen, (0, -.02, .2), (w + .3, .1, .3), b=0)
def mondtor(k, p, r=.5, ry=0, c=MARMOR2, innen=0x3a2a20):
    """Rundes Tor (China)"""
    with k.at(p, ry): n = 14; faces(k, [(math.cos(i / n * TAU) * r, r * .86 + math.sin(i / n * TAU) * r, .015) for i in range(n)], [tuple(range(n))], [rgb(innen)]); [leiste(k, c, (math.cos(a) * r, r * .86 + math.sin(a) * r, 0), (math.cos(b) * r, r * .86 + math.sin(b) * r, 0), .15, .08) for a, b in [(i / n * TAU, (i + 1) / n * TAU) for i in range(n)]]
def fell_tuer(k, p, w=.46, h=.8, ry=0, c=0x8a6a48, rahmen=EICHE):
    with k.at(p, ry): flach(k, 0x241a14, (0, 0, .015), w, h); faces(k, [(-w / 2, h, .05), (w * .1, h, .06), (-w * .1, .05, .1), (-w / 2, .0, .06)], [(3, 2, 1, 0)], [rgb(c)]); [rel(k, rahmen, (e * (w / 2 + .05), 0, 0), .12, h + .05, .1) for e in (1, -1)]; rel(k, rahmen, (0, h, 0), w + .36, .13, .12)
# ====================================================================== Rauchstellen (js/site.js lässt es an der ersten smoke-Marke rauchen)
def rauchloch(k, p, w=.34, c=EICHE2, deck=None):
    """Kleine Haube über einem Rauchloch im First (Langhaus, Blockhaus, Palmdach); p = Punkt auf dem First"""
    with k.at(p): k.box(0x1c1512, (0, -.05, 0), (w, .08, w * .7), b=0); [k.beam(c, (e * w * .42, -.1, z * w * .32), (e * w * .42, .2, z * w * .32), .045, .045, 0) for e in (1, -1) for z in (1, -1)]; [k.add([(-w * .62, .2, s * w * .55), (w * .62, .2, s * w * .55), (w * .62, .36, 0), (-w * .62, .36, 0)], [(0, 1, 2, 3), (3, 2, 1, 0)] if s > 0 else [(3, 2, 1, 0), (0, 1, 2, 3)], c) for s in (1, -1)]; k.mark('smoke', (0, .2, 0))
def herdstelle(k, p, r=.24, topf=True, feuer=True, c=(FELS, FELS2, FELS3)):
    """Offene Kochstelle im Hof mit Steinkranz, Dreibein und Kessel; feuer = Flammenmarke, damit unter dem Rauch ein Feuer zu sehen ist"""
    with k.at(p): [k.box(k.pick(c), (math.sin(a) * r, 0, math.cos(a) * r), (.15, .1, .12), (0, a, 0), b=0) for a in [i / 7 * TAU for i in range(7)]]; flach_oben(k, 0x2a211c, (0, .03, 0), r * .9); [k.beam(EICHE, (math.sin(a) * r * .7, .03, math.cos(a) * r * .7), (-math.sin(a) * .04, .12, -math.cos(a) * .04), .05, .05, 0) for a in (0, 2.1, 4.2)]; knauf(k, 0xff9a3a, (0, .1, 0), .085, 'g'); topf and ([k.beam(EICHE2, (math.sin(a) * r * 1.1, 0, math.cos(a) * r * 1.1), (0, .72, 0), .03, .03, 0) for a in (.5, 2.6, 4.7)], dreh(k, [EISEN, EISEN, 0x6a5038], [(.06, .24), (.13, .3), (.12, .42), (0, .41)], 8)); k.mark('smoke', (0, .5 if topf else .25, 0)); feuer and k.mark('fire', (0, .1, 0))
def backofen(k, p, s=1., ry=0, c=LEHM):
    """Kuppelofen aus Lehm, Rauch aus der Öffnung oben"""
    with k.at(p, ry, s): k.box(FELS, (0, 0, 0), (.66, .18, .62), b=.03); dreh(k, [tint(c, .9), c, tint(c, 1.06), 0x6a4630], [(.3, .16), (.29, .32), (.2, .48), (.08, .55), (.07, .6)], 10); O = [(math.cos(i / 5 * PI) * .12, .2 + math.sin(i / 5 * PI) * .17) for i in range(6)]; faces(k, [(x, y, .3) for x, y in O], [tuple(range(6))], [rgb(0x241a14)]); flach(k, 0xff9a3a, (0, .21, .305), .13, .07, m='g'); k.beam(EICHE2, (.3, 0, .36), (.2, .7, .3), .03, .03, 0); k.mark('smoke', (0, .62, 0))
def kohlebecken(k, p, h=.5, c=EISEN, rauch=False, feuer=True):
    """Feuerschale auf Dreibein (Flammenmarke)"""
    with k.at(p): [k.beam(c, (math.sin(a) * .15, 0, math.cos(a) * .15), (math.sin(a) * .07, h * .8, math.cos(a) * .07), .03, .03, 0) for a in (0, 2.1, 4.2)]; dreh(k, [c, tint(c, 1.2), 0xff8a2a], [(.06, h * .72), (.18, h * .95), (.19, h), (0, h - .02)], 8); [knauf(k, 0xffa03a, (math.sin(a) * .06, h + .02, math.cos(a) * .06), .06, 'g') for a in (0, 2, 4)]; feuer and k.mark('fire', (0, h, 0)); rauch and k.mark('smoke', (0, h + .1, 0))
def fackel(k, p, h=.75): k.rod(EICHE2, p, (p[0], p[1] + h, p[2]), .03, 5); k.cyl(EISEN, (p[0], p[1] + h - .06, p[2]), .05, .1, 6, 1.3); knauf(k, 0xffa03a, (p[0], p[1] + h + .08, p[2]), .07, 'g'); k.mark('fire', (p[0], p[1] + h + .01, p[2]))
def esse(k, p, ry=0, c=FELS, h=2.2, haube=None, dach_=None):
    """Offene Schmiedeesse mit Haube und Schornstein; Rauch an der Mündung, Feuer in der Glut"""
    with k.at(p, ry):
        mauer(k, (0, 0, 0), .85, .42, .7, 5, c, ecken=False); k.box(0x2a211c, (0, .42, .03), (.7, .02, .52), b=0); [knauf(k, 0xff8a2a, (k.R(-.2, .2), .46, k.R(-.08, .2)), .07, 'g') for _ in range(5)]; flach(k, 0xff8a2a, (0, .43, -.2), .5, .14, m='g'); [k.box(c, (e * .36, .42, -.24), (.13, .55, .2), b=0) for e in (1, -1)]; V = [(x * .43, .95, z) for x, z in ((-1, .2), (1, .2), (1, -.36), (-1, -.36))] + [(x * .17, 1.35, z) for x, z in ((-1, -.02), (1, -.02), (1, -.36), (-1, -.36))]; faces(k, V, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (3, 2, 1, 0)], [tint(haube or c, t) for t in (1.05, .95, .9, .95, .6)])
        with k.at((0, 1.3, -.19)): kern(k, c, .34, h - 1.3, .34, .6, oben=False); [rel(k, mix(c, FELS2, k.R(.3, 1)), (k.R(-.05, .05), (h - 1.3) * (i + .2) / 3, .17), .2, .13, .035) for i in range(3)]; k.box(FELS2, (0, h - 1.32, 0), (.46, .1, .46), b=.02); flach_oben(k, 0x1c1512, (0, h - 1.215, 0), .12); k.mark('smoke', (0, h - 1.2, 0))
        k.mark('fire', (0, .5, .1))
# ====================================================================== Hofzubehör
def amphore(k, p, s=1., c=TON, kippen=0.): 
    with k.at(p, 0, s, 0, kippen): dreh(k, [tint(c, .85), c, tint(c, 1.1), tint(c, .9), tint(c, 1.1)], [(.05, 0), (.14, .18), (.13, .3), (.055, .4), (.07, .48), (0, .46)], 7); [k.beam(tint(c, .9), (e * .12, .32, 0), (e * .07, .45, 0), .03, .03, 0) for e in (1, -1)]
def korb(k, p, r=.16, c=0xc79a58, ware=(0xd0342c, 0xe6a52e)): dreh(k, [tint(c, .85), tint(c, 1.05), c], [(r * .75, 0), (r, r * .8), (r * 1.06, r * 1.1), (r * .9, r * 1.1)], 7, p=p); ware and ([knauf(k, k.pick(ware), (p[0] + math.sin(a) * r * .5, p[1] + r * 1.15, p[2] + math.cos(a) * r * .5), r * .42) for a in (0, 1.6, 3.1, 4.7)], knauf(k, k.pick(ware), (p[0], p[1] + r * 1.4, p[2]), r * .42))
def sack(k, p, s=1., c=0xd6c39a): 
    with k.at(p, k.R(0, 3), s): dreh(k, [tint(c, .85), c, tint(c, 1.08), 0x8a5a34, c], [(.1, 0), (.15, .1), (.13, .25), (.045, .33), (.05, .35), (.08, .41)], 7)
def heuballen(k, p, ry=0, s=1.):
    with k.at(p, ry, s): k.box(HALM, (0, 0, 0), (.42, .28, .28), b=.03); [flach(k, EICHE2, (x, 0, .145), .025, .28) for x in (-.11, .11)]
def heuhaufen(k, p, r=.4): dreh(k, [HALM2, HALM, 0xecc87a], [(r, 0), (r * .9, r * .5), (r * .5, r * 1.1), (0, r * 1.4)], 8, p=p); k.rod(EICHE2, (p[0], p[1] + r, p[2]), (p[0] + .03, p[1] + r * 1.8, p[2]), .025, 4)
def karren(k, p, ry=0, s=1., ladung='tuch', c=EICHE2):
    """Zweirädriger Karren; ladung: tuch (Spielerfarbe), heu, kisten, erz, None"""
    with k.at(p, ry, s):
        k.box(c, (0, .3, 0), (.5, .07, .8), b=0); [k.box(tint(c, 1.15), (e * .25, .34, 0), (.05, .2, .8), b=0) for e in (1, -1)]; [k.box(tint(c, 1.1), (0, .34, e * .4), (.5, .2, .05), b=0) for e in (1, -1)]; [k.beam(c, (e * .2, .33, .35), (e * .17, .1, 1.0), .05, .05, 0) for e in (1, -1)]; [rad_(k, (e * .31, .24, -.05), .24) for e in (1, -1)]
        if ladung == 'tuch': kugel(k, T, (0, .48, 0), (.24, .17, .38), 8, 't')
        elif ladung == 'heu': kugel(k, HALM, (0, .52, 0), (.28, .24, .42), 8)
        elif ladung == 'kisten': kiste(k, (-.06, .37, .15), .26, .2); kiste(k, (.05, .37, -.18), .3, -.2)
        elif ladung == 'erz': [k.rock(k.pick([GOLD, FELS, FELS3]), (k.R(-.14, .14), .42, k.R(-.28, .28)), .13, 7) for _ in range(5)]
def rad_(k, p, r=.24, ry=0, c=0x9a6a3c, n=8, t=.05):
    """Speichenrad, Achse entlang x"""
    with k.at(p, ry): A = [(math.cos(i / n * TAU), math.sin(i / n * TAU)) for i in range(n)]; V = [(x, a * q, b * q) for q, x in ((r * .8, t / 2), (r, t / 2), (r, -t / 2), (r * .8, -t / 2)) for a, b in A]; koerper(k, V + [(0, 0, 0)], [], c); faces(k, V, [tuple(reversed((j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i))) for j in range(3) for i in range(n)], [tint(c, (1., 1.15, .9)[j] * (1.05 if i % 2 else .95)) for j in range(3) for i in range(n)]); [k.beam(tint(c, 1.15), (0, a[0] * r * .85, a[1] * r * .85), (0, -a[0] * r * .85, -a[1] * r * .85), t * .6, t * .8, 0) for a in A[:n // 2:2]]; knauf(k, EISEN, (0, 0, 0), t * 1.1)
def brunnen(k, p, deck=D_HOLZ, r=.42, c=(FELS, FELS2, FELS3), dach_=True, holz=EICHE):
    with k.at(p):
        for y in range(2): [rel(k, mix(c[0], k.pick(c[1:]), k.R(0, .9)), (math.sin(a) * r * .82, y * .22 - .01, math.cos(a) * r * .82), r * .78, .22, .1, a) for a in [(i + y * .5) / 8 * TAU for i in range(8)]]
        dreh(k, [c[1], c[2]], [(r * 1.02, .42), (r * .98, .46), (r * .74, .46), (r * .74, .3)], 8); flach_oben(k, WASSER, (0, .34, 0), r * .76, 8)
        if dach_: [balken(k, (s * (r + .04), 0, 0), (s * (r + .04), 1.15, 0), .1, holz) for s in (1, -1)]; k.rod(tint(holz, 1.2), (-r - .08, .9, 0), (r + .08, .9, 0), .05, 6); k.beam(ROPE, (0, .9, 0), (0, .55, 0), .02, .02, 0); dreh(k, EICHE2, [(.08, .42), (.11, .57), (0, .55)], 7); dach(k, (0, 1.12, 0), 2 * r + .1, r * 1.3, r * 1.3, 0, .16, .1, deck=deck.neu(br=.24, la=.24), sag=.03, giebel=None, fach=False)
def becken(k, p, r=.45, c=MARMOR, strahl=True, n=8):
    """Steinernes Wasserbecken, strahl = Schale mit Wasser in der Mitte"""
    with k.at(p): dreh(k, [tint(c, .9), c, tint(c, 1.05), tint(c, .8)], [(r, 0), (r * 1.02, .2), (r * 1.08, .26), (r * .84, .26), (r * .84, .14)], n); flach_oben(k, WASSER, (0, .19, 0), r * .86, n); strahl and (dreh(k, [c, c, tint(c, 1.08), WASSER], [(.07, .1), (.05, .4), (.19, .48), (.16, .5), (0, .5)], 7), k.cone(0xdff2f6, (0, .48, 0), .035, .2, 5))
def waschleine(k, p, w=1.1, ry=0, h=.85, n=4):
    """Wäscheleine zwischen zwei Pfählen, ein Stück in Spielerfarbe"""
    with k.at(p, ry):
        [k.beam(EICHE2, (e * w / 2, 0, 0), (e * (w / 2 + .03), h, 0), .06, .06, 0) for e in (1, -1)]; k.beam(ROPE, (-w / 2, h - .04, 0), (w / 2, h - .04, 0), .016, .016, 0)
        for i in range(n): x = -w / 2 + w * (i + .5) / n; a, b = w / n * k.R(.32, .42), k.R(.28, .46); c, m = (T, 't') if i % 3 == 1 else (k.pick([0xf1e9d8, 0xe7d3b0, 0xd8b59a]), 'v'); V = [(x - a, h - .05, .005), (x + a, h - .05, .005), (x + a, h - .05 - b, k.R(.02, .07)), (x - a, h - .05 - b, k.R(.02, .07))]; faces(k, V, [(3, 2, 1, 0)], [rgb(c)], m); faces(k, [(u, v, z - .008) for u, v, z in V], [(0, 1, 2, 3)], [tint(c, .8)], m)
def bank(k, p, w=.7, ry=0, c=EICHE2):
    with k.at(p, ry): k.box(c, (0, .2, 0), (w, .06, .22), b=0); [k.box(EICHE, (e * w * .36, 0, 0), (.08, .2, .18), b=0) for e in (1, -1)]
def beet(k, p, w=.9, d=.42, ry=0, rand=EICHE2, c=(0xe2483a, 0xf3ead2, 0xf0b83a), reihen=2, art='blumen'):
    """Beet mit Einfassung; art: blumen · gemuese (Kohl und Rüben) · kraeuter"""
    with k.at(p, ry):
        k.box(rand, (0, 0, 0), (w, .1, d), b=0); flach_oben_r(k, 0x5a3c26, .105, w - .1, d - .1)
        for j in range(reihen):
            z = (j - (reihen - 1) / 2) * d * .42
            if art == 'gemuese': [(knauf(k, k.pick([0x7fae4a, 0x94bf58]), (x, .16, z), .085), knauf(k, 0xe07b2c, (x + .05, .12, z + .05), .045)) for x in [(-.5 + (i + .5) / 4) * (w - .1) for i in range(4)]]
            else: bluehen(k, (0, .13, z), w - .12, 4, c if art == 'blumen' else (LILA, 0xd8c84a, 0xf3ead2), t=.045)
def flach_oben_r(k, c, y, w, d, p=(0, 0), m='v'): faces(k, [(p[0] + x * w / 2, y, p[1] + z * d / 2) for x, z in ((-1, 1), (1, 1), (1, -1), (-1, -1))], [(0, 1, 2, 3)], [rgb(c)], m)
def platz(k, p, w, d, c=SAND, rand=None, ry=0, n=12):
    """Festgetretener Platz; rand = Farbe der Einfassung (Balken oder Steine)"""
    with k.at(p, ry):
        if rand is None: k.__dict__['lage'] = y = k.__dict__.get('lage', .014) + .008; O = [(math.copysign(abs(math.cos(a)) ** .55, math.cos(a)) * w / 2 * k.R(.94, 1.02), math.copysign(abs(math.sin(a)) ** .55, math.sin(a)) * d / 2 * k.R(.94, 1.02)) for a in [-i / n * TAU for i in range(n)]]; return faces(k, [(x, y, z) for x, z in O], [tuple(range(n))], [rgb(c)])
        flach_oben_r(k, c, .035, w, d); [k.box(tint(rand, k.R(.92, 1.08)), (0, 0, e * d / 2), (w + .12, .1, .12), b=0) for e in (1, -1)]; [k.box(tint(rand, k.R(.92, 1.08)), (e * w / 2, 0, 0), (.12, .1, d - .1), b=0) for e in (1, -1)]
def pflaster(k, p, w, d, c=(MARMOR2, MARMOR3, 0xd6c6a4), s=.55, ry=0):
    """Große Bodenplatten im Verband"""
    with k.at(p, ry):
        m = max(1, round(d / s))
        for j in range(m):
            n = max(1, round(w / s)); X = [-w / 2] + [-w / 2 + w * (i + (.5 if j % 2 else 0)) / n for i in range(0 if j % 2 else 1, n)] + [w / 2]
            for a, b in zip(X, X[1:]): z0, z1 = -d / 2 + d * j / m + .012, -d / 2 + d * (j + 1) / m - .012; y = k.R(.028, .05); q = tint(k.pick(c), k.R(.94, 1.06)); faces(k, [(a + .012, y, z1), (b - .012, y, z1), (b - .012, y, z0), (a + .012, y, z0), (a + .012, 0, z1), (b - .012, 0, z1)], [(0, 1, 2, 3), (4, 5, 1, 0)], [q, tint(q, .8)])
def baum(k, p, s=1., art='laub', c=None):
    """art: laub · obst (rote Früchte) · zypresse · tanne · bambus · kirsche · olive · palme"""
    if art == 'palme': return palm(k, p, s)
    with k.at(p, k.R(0, 6), s):
        if art == 'zypresse': k.cyl(EICHE, (0, 0, 0), .05, .2, 5); return dreh(k, [0x3f6a38, 0x4a7a40, 0x568a48], [(.05, .12), (.17, .35), (.15, .8), (0, 1.35)], 7)
        if art == 'tanne': k.cyl(EICHE, (0, 0, 0), .07, .3, 5); return [dreh(k, tint(0x3f6f3c, 1 + i * .1), [(.0, .2 + i * .34), (.42 - i * .1, .22 + i * .34), (0, .78 + i * .34)], 7) for i in range(3)]
        if art == 'bambus': return [(k.rod(0x9aa84e, (x, 0, z), (x * 1.3, 1.5 * t, z * 1.3), .028, 5), [knauf(k, 0x86a84a, (x * 1.3 + k.R(-.14, .14), 1.5 * t * q, z * 1.3 + k.R(-.14, .14)), .1) for q in (.7, .88, 1.02)]) for x, z, t in ((0, 0, 1), (.15, .08, .85), (-.13, .06, .92), (.03, -.13, .78))]
        B = {'laub': (BLATT, BLATT2), 'obst': (0x5a8a38, 0x8db850), 'kirsche': (0xe79ab4, 0xf3c3d2), 'olive': (0x7f9468, 0x9fb086)}[art] if c is None else c
        k.cyl(EICHE, (0, 0, 0), .075, .55, 6, .7); [k.blob(mix(*B, k.R(0, 1)), q, (r, r * .85, r), sub, .12) for q, r, sub in (((0, .85, 0), .36, 1), ((.24, .68, .1), .24, 0), ((-.22, .72, .12), .25, 0), ((.02, .74, -.22), .25, 0))]; art == 'obst' and [knauf(k, 0xd0342c, (math.sin(a) * .33, .72 + .16 * math.cos(a * 3), math.cos(a) * .33), .05) for a in (0, 1.3, 2.9, 4.4)]
def hecke(k, a, b, h=.26, c=(BLATT, BLATT2)):
    L = math.dist(a, b)
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), math.atan2(-(b[1] - a[1]), b[0] - a[0])): n = max(1, round(L / .5)); [k.box(mix(*c, k.R(0, .8)), (-L / 2 + L * (i + .5) / n, 0, 0), (L / n * .98, h * k.R(.92, 1.08), .22), b=.05) for i in range(n)]
def palisade(k, a, b, h=.6, c=(0x8a5f38, 0x7a5230, 0x9a6e42), r=.085):
    """Reihe angespitzter Pfähle"""
    L = math.dist(a, b); n = max(1, round(L / (r * 2)))
    for i in range(n): t = (i + .5) / n; x, z = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t; hh = h * k.R(.9, 1.1); dreh(k, [k.pick(c), 0xd9b27c], [(r, 0), (r * .95, hh - .13), (0, hh + .05)], 5, p=(x, 0, z))
def steinmaeuerchen(k, a, b, h=.34, c=(FELS, FELS2, FELS3)):
    L = math.dist(a, b); n = max(1, round(L / .34))
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), math.atan2(-(b[1] - a[1]), b[0] - a[0])): [k.box(mix(c[0], k.pick(c[1:]), k.R(0, 1)), (-L / 2 + L * (i + .5) / n, 0, 0), (L / n * .97, h * k.R(.85, 1.1), .24), (0, k.R(-.06, .06), 0), b=.035) for i in range(n)]
def scheibe(k, p, ry=0, s=1.):
    """Zielscheibe auf Ständer mit Pfeilen, Ring in Spielerfarbe"""
    with k.at(p, ry, s):
        [k.beam(EICHE2, a, b, .05, .05, 0) for a, b in (((-.22, 0, .02), (-.05, .7, -.08)), ((.22, 0, .02), (.05, .7, -.08)), ((0, 0, -.36), (0, .6, -.1)))]
        with k.at((0, .44, 0), 0, 1, -.16): dreh(k, [HALM2, HALM], [(.3, -.05), (.3, .03), (.26, .045)], 12, r=(PI / 2, 0, 0)); [dreh(k, c, [(a, .045), (b, .045)], 12, m, r=(PI / 2, 0, 0)) for a, b, c, m in ((.26, .17, T, 't'), (.17, .08, 0xf7efd8, 'v'), (.08, 0, ROT, 'v'))]; [k.beam(EICHE2, (x, y, .05), (x * 1.4, y + .06, .32), .02, .02, 0) for x, y in ((.05, .03), (-.08, .09))]
def strohmann(k, p, ry=0, helm=True):
    """Übungspuppe mit Rock in Spielerfarbe"""
    with k.at(p, ry): k.beam(EICHE, (0, 0, 0), (0, .8, 0), .07, .07, 0); k.beam(EICHE, (-.32, .6, 0), (.32, .6, 0), .06, .06, 0); dreh(k, [HALM2, HALM], [(.1, .5), (.13, .62), (.06, .7)], 7); dreh(k, T, [(.17, .28), (.14, .45), (.1, .53)], 7, 't'); kugel(k, 0xe3c47a, (0, .82, 0), .1, 7); [knauf(k, HALM, (s * .34, .6, 0), .07) for s in (1, -1)]; helm and dreh(k, [STAHL, STAHL2], [(.13, .84), (.11, .9), (0, .99)], 8)
def waffenstaender(k, p, ry=0, art='speer', c=EICHE):
    """art: speer · bogen · schwert"""
    with k.at(p, ry):
        [k.beam(c, (s * .45, 0, 0), (s * .45, .62, 0), .08, .08, 0) for s in (1, -1)]; [k.beam(EICHE2, (-.52, y, .01), (.52, y, .01), .07, .07, 0) for y in (.55, .15)]
        for x in (-.3, -.1, .1, .3):
            if art == 'bogen': P = [(x - .02, .1, .07), (x + .09, .32, .1), (x + .09, .55, .09), (x - .02, .8, .06)]; [k.beam(0x9a6a3c, a, b, .03, .03, 0) for a, b in zip(P, P[1:])]; k.beam(0xefe6d0, P[0], P[-1], .01, .01, 0)
            elif art == 'schwert': k.beam(STAHL, (x, .12, .09), (x, .62, .03), .05, .015, 0); k.beam(GOLD, (x - .07, .62, .03), (x + .07, .62, .03), .03, .03, 0); k.beam(LED2, (x, .62, .03), (x, .76, .02), .03, .03, 0)
            else: k.beam(0x9a6a3c, (x, .05, .12), (x, .95, -.04), .03, .03, 0); k.cone(STAHL, (x, .94, -.04), .045, .2, 4)
def schildreihe(k, P, r=.17, ry=0): [wappen(k, p, r, ry) for p in P]
def amboss(k, p, ry=0):
    with k.at(p, ry): k.cyl(EICHE, (0, 0, 0), .15, .26, 7, .9); k.box(0x565c66, (0, .26, 0), (.16, .07, .13), b=0); k.box(0x6d737c, (0, .33, 0), (.36, .09, .16), b=.015); k.cone(0x6d737c, (.18, .375, 0), .065, .17, 5, (0, 0, -PI / 2)); k.beam(0xff8a2a, (-.12, .44, 0), (.06, .44, .02), .04, .03, 0, m='g'); k.beam(EICHE2, (-.02, .47, .16), (.14, .45, .02), .03, .03, 0); k.box(EISEN, (-.03, .43, .14), (.08, .08, .13), b=0)
def werkbank(k, p, w=.8, ry=0):
    with k.at(p, ry): k.box(EICHE2, (0, .34, 0), (w, .07, .36), b=0); [k.box(EICHE, (e * w * .42, 0, z * .12), (.07, .34, .07), b=0) for e in (1, -1) for z in (1, -1)]; k.beam(STAHL, (-.2, .43, -.05), (.12, .43, .05), .05, .02, 0); knauf(k, GOLD, (.24, .44, 0), .04)
def marktstand(k, p, w=1.25, ry=0, deck=D_TUCH, ware=((0xd0342c, 0xe6a52e), (0x7fae4a, 0xf2ead2)), c=EICHE2, tief=.72, form='pult'):
    """Marktstand mit Auslage; form: pult (Schleppdach) · giebel (Satteldach aus Tuch)"""
    with k.at(p, ry):
        k.box(c, (0, 0, .16), (w, .4, .4), b=0); n = max(3, round(w / .28)); [rel(k, tint(c, 1.1), (-w / 2 + w * (i + .5) / n, .02, .36), w / n * .93, .36, .025) for i in range(n)]; [k.beam(EICHE, (e * w * .47, 0, z), (e * w * .47, 1.18 if z < 0 else .98, z), .07, .07, 0) for e in (1, -1) for z in (-.3, .4)]
        for i in range(3): x = (i - 1) * w * .31; k.box(0xb98a4e, (x, .4, .18), (w * .27, .07, .32), b=0); q = ware[i % len(ware)]; [knauf(k, k.pick(q), (x + a * .07, .5, .18 + b * .08), .06) for a in (-1, 0, 1) for b in (-1, 1)]
        if form == 'giebel': dach(k, (0, 1.05, .05), w, tief + .1, .42, 0, .14, .1, deck=deck, kurve=1, sag=.02, giebel=None, rand=None, first=None)
        else: pultdach(k, (0, 1.24, -.36), w, tief + .3, .28, 0, deck, .08, rand=None)
def katapult(k, p, ry=0, s=1.):
    """Halbfertiges Katapult"""
    with k.at(p, ry, s): C = 0xc79a5e; [k.box(C, (e * .36, .2, 0), (.13, .17, 1.7), b=0) for e in (1, -1)]; [k.box(EICHE2, (0, .22, z), (.84, .13, .13), b=0) for z in (-.72, .1, .72)]; [k.beam(C, (e * .36, .34, .35), (e * .32, 1.1, .12), .12, .12, 0) for e in (1, -1)]; [k.beam(EICHE2, (e * .36, .34, -.5), (e * .32, 1.02, .08), .09, .09, 0) for e in (1, -1)]; k.box(EICHE2, (0, 1.02, .1), (.84, .14, .15), b=0); k.rod(ROPE, (-.4, .42, .1), (.4, .42, .1), .1, 7); k.beam(C, (0, .42, .1), (0, 1.0, -.95), .11, .11, 0); dreh(k, [EICHE2, EICHE3], [(.08, 0), (.18, .11), (0, .06)], 8, p=(0, 1.0, -1.0)); [rad_(k, (e * .5, .25, z), .26) for e, z in ((1, -.5), (1, .5), (-1, -.5))]; k.box(FELS2, (-.5, 0, .5), (.26, .2, .24), b=.03)
def kran(k, p, ry=0, h=2.1, l=1.5, last='kiste', c=EICHE):
    """Hebekran mit Tretrad; last: kiste · block · None"""
    with k.at(p, ry): balken(k, (0, 0, 0), (0, h, 0), .2, c); [k.beam(c, (a * .4, .02, b * .4), (a * .06, h * .5, b * .06), .09, .09, 0) for a in (1, -1) for b in (1, -1)]; balken(k, (.0, h * .85, -.45), (0, h * 1.2, l), .14, c); k.beam(c, (0, h * .5, .05), (0, h * 1.02, l * .6), .09, .09, 0); rad_(k, (.28, h * .5, 0), .46, 0, n=10, t=.08); k.beam(ROPE, (0, h * 1.18, l - .04), (0, h * .45, l - .04), .025, .025, 0); last == 'kiste' and kiste(k, (0, h * .45 - .28, l - .04), .34, .3); last == 'block' and k.box(MARMOR, (0, h * .45 - .3, l - .04), (.44, .3, .34), b=.03)
def saegebock(k, p, ry=0, l=1.7):
    with k.at(p, ry): [k.beam(EICHE2, (x, 0, e * .25), (x, .62, -e * .1), .09, .09, 0) for x in (-l * .36, l * .36) for e in (1, -1)]; k.cyl(0x8a5f38, (-l / 2, .62, 0), .14, l, 8, 1, (0, 0, -PI / 2)); k.box(STAHL, (.16, .32, 0), (.16, .8, .02), b=0); [k.box(EICHE2, (.16, y, 0), (.07, .07, .42), b=0) for y in (.28, 1.1)]; [k.box(0xe0bd8c, (k.R(-.4, .6), .01, k.R(.2, .42)), (.13, .03, .07), (0, k.R(0, 3), 0), b=0) for _ in range(5)]
def bretterstapel(k, p, n=5, w=.55, l=1.2, ry=0):
    with k.at(p, ry): [k.box(k.pick([0xd0a468, 0xc29458, 0xdcb47c]), (k.R(-.03, .03), i * .085, 0), (w * k.R(.94, 1.03), .075, l * k.R(.96, 1.03)), (0, k.R(-.03, .03), 0), b=0) for i in range(n)]
def stege(k, xs=(1.72, -1.72), w=.78, z0=.2, z1=2.95, y=.22, c=(EICHE2, 0x9a6a3c), pc=EICHE, tau=ROPE):
    """Bohlenstege ins Wasser, Pfähle bis y = −1,4 (Maß des Hafens: nicht ändern)"""
    for x in xs:
        [k.box(pc, (x + e * (w / 2 - .1), y - .17, (z0 + z1) / 2), (.12, .12, z1 - z0), b=0) for e in (1, -1)]; n = round((z1 - z0) / .27); [k.box(tint(k.pick(c), k.R(.88, 1.1)), (x + k.R(-.02, .02), y - .05, z0 + (z1 - z0) * (i + .5) / n), (w * k.R(.98, 1.04), .07, (z1 - z0) / n * .9), (0, k.R(-.02, .02), 0), b=0) for i in range(n)]
        for i in range(3):
            z = z0 + .14 + (z1 - z0 - .28) * i / 2
            for e in (1, -1): h = y + (.34 if i == 2 else -.06); dreh(k, [pc, 0xd0a468], [(.085, -1.4), (.08, h), (0, h + .05)], 6, p=(x + e * (w / 2 + .02), 0, z)); i == 2 and dreh(k, tau, [(.095, h - .16), (.11, h - .11), (.095, h - .06)], 6, p=(x + e * (w / 2 + .02), 0, z))
def kai(k, c=FELS, c2=(FELS2, FELS3, FELS2), belag=None, w=4.36, z0=-.72, z1=.26, y=.2):
    """Kaimauer am Ufer: reicht bis unter Wasser, Oberkante y. belag = Farben der Bohlen/Platten"""
    k.box(c, (0, -1.1, (z0 + z1) / 2), (w, 1.1 + y - .05, z1 - z0), b=0); n = 9; [rel(k, mix(c, k.pick(c2), k.R(.2, 1)), (-w / 2 + w * (i + .5 * (j % 2) + .25) / n, y - .3 - j * .27, z1), w / n * .96, .25, .06) for j in range(3) for i in range(n if j % 2 == 0 else n - 1)]; m = round(w / .44); [k.box(tint(k.pick(belag or (EICHE2, 0x9a6a3c, 0x8f6236)), k.R(.9, 1.1)), (-w / 2 + w * (i + .5) / m, y - .06, (z0 + z1) / 2 + .02), (w / m * .95, .07, z1 - z0 + .06), b=0) for i in range(m)]
def netz(k, p, w=.95, h=.62, ry=0, c=0xcdbb8a, boje=ROT):
    with k.at(p, ry): [k.beam(EICHE2, (e * w / 2, 0, 0), (e * w / 2, h + .08, 0), .06, .06, 0) for e in (1, -1)]; k.beam(EICHE2, (-w / 2 - .06, h, 0), (w / 2 + .06, h, 0), .05, .05, 0); [k.beam(c, ((i / 6 - .5) * w * .94, h, .01), ((i / 6 - .5) * w * .86, h * .25, .08), .014, .014, 0) for i in range(7)]; [k.beam(c, (-w * .46, h * y, .09 - y * .08), (w * .46, h * y, .09 - y * .08), .014, .014, 0) for y in (.3, .5, .72)]; [knauf(k, boje, (x * w, h * .24, .1), .06) for x in (-.4, 0, .4)]
def boot(k, p, ry=0, l=1.4, c=EICHE2, segel=True):
    """Ruderboot; segel = eingerolltes Tuch in Spielerfarbe"""
    with k.at(p, ry): O = [(-.5, 0), (-.3, .2), (0, .25), (.3, .2), (.5, 0)]; V = []; [V.extend([(x * l, .34 if abs(x) > .4 else .24, s * z) for x, z in O]) for s in (1, -1)]; V += [(x * l * .8, 0, 0) for x, _ in O]; F = [(10 + i, 11 + i, 1 + i, i) for i in range(4)] + [(11 + i, 10 + i, 5 + i, 6 + i) for i in range(4)]; faces(k, V, F, [tint(c, 1 + .08 * (i % 2)) for i in range(8)]); faces(k, [(x, y, z * .86) for x, y, z in V], [tuple(reversed(f)) for f in F], [tint(EICHE3, 1.1)] * 8); [k.box(0xc29458, (x * l, .15, 0), (.1, .04, .38), b=0) for x in (-.18, .18)]; segel and k.rod(T, (-l * .3, .3, .06), (l * .3, .3, .0), .06, 6, m='t')
def schaf(k, p, ry=0, c=0xf1ebdc): 
    with k.at(p, ry): kugel(k, c, (0, .2, 0), (.1, .1, .16), 7); kugel(k, 0x4a3a30, (0, .26, .17), (.045, .05, .07), 6); [k.beam(0x4a3a30, (x, 0, z), (x, .15, z), .03, .03, 0) for x in (.05, -.05) for z in (.08, -.08)]
def huhn(k, p, ry=0, c=0xf3ead6):
    with k.at(p, ry): knauf(k, c, (0, .1, 0), .08); knauf(k, c, (0, .18, .06), .045); knauf(k, ROT, (0, .225, .06), .02); k.cone(0xe6a52e, (0, .17, .1), .015, .04, 3, (PI / 2, 0, 0)); k.beam(tint(c, .8), (0, .12, -.05), (0, .2, -.13), .05, .03, 0)
def pferd(k, p, ry=0, c=0x8a5a34, maehne=0x2a1d16, decke=True):
    with k.at(p, ry): rohr(k, c, [(0, .44, -.3, .06, .07), (0, .46, -.2, .12, .13), (0, .45, .05, .115, .125), (0, .48, .22, .1, .12), (0, .62, .33, .065, .085), (0, .74, .4, .055, .065), (0, .7, .54, .035, .04)], 7, 1, up=(0, 1, 0)); [k.beam(tint(c, .8), (x, 0, z), (x, .4, z), .06, .06, 0) for x in (.07, -.07) for z in (.18, -.2)]; k.beam(maehne, (0, .58, .2), (0, .82, .36), .03, .07, 0); k.beam(maehne, (0, .48, -.3), (0, .18, -.4), .04, .05, 0); [k.cone(c, (e * .03, .78, .38), .02, .07, 3) for e in (1, -1)]; decke and rohr(k, T, [(0, .47, -.14, .135, .145), (0, .465, .1, .13, .14)], 8, 1, 't', ends=(False, False), up=(0, 1, 0))
def felswand(k, p, d, c=(FELS, FELS3, 0x8d8a84), n=5, ry=0):
    """Gewachsener Fels aus Schichten: versetzte Bänke mit Bruchkanten, Simsen und Klüften. d = (Breite, Höhe, Tiefe), p = Mitte am Boden"""
    w, h, t = d; N = 7; y = 0.; R = k.R; H = [R(.9, 1.5) if i % 2 == 0 else R(.3, .6) for i in range(n)]; s = sum(H); dreh_ = R(0, TAU); ecke = [R(.78, 1.2) for _ in range(N)]; kluft = k.r.randrange(N) if hasattr(k, 'r') else int(R(0, N - .01))
    with k.at(p, ry):
        for i, q in enumerate(H):
            dy = h * q / s; z = (1 - .42 * (i / n) ** 1.3) * (1.05 if i % 2 else .95); ox, oz = R(-.1, .1) * w, -i / n * t * .16 + R(-.05, .05) * t; farbe = tint(mix(c[0], k.pick(c[1:]), R()), .78 if i % 2 else R(.95, 1.1)); O = []
            for j in range(N):
                a = dreh_ + (j + R(-.2, .2)) / N * TAU; r = ecke[j] * R(.84, 1.14) * z * (.78 if j == kluft else 1); O.append((ox + math.sin(a) * r * w / 2, oz + math.cos(a) * r * t / 2))
            u = R(.94, .99); kipp = [R(-.16, .1) * dy for _ in range(N)]; V = [(x, y - .02, zz) for x, zz in O] + [(ox + (x - ox) * u, y + dy + e, oz + (zz - oz) * u) for (x, zz), e in zip(O, kipp)] + [(ox, y + dy * 1.02, oz)]
            F = [(j, (j + 1) % N, N + (j + 1) % N, N + j) for j in range(N)] + [(N + j, N + (j + 1) % N, 2 * N) for j in range(N)]; faces(k, V, F, [tint(farbe, R(.86, 1.06)) for _ in range(N)] + [tint(farbe, R(1.1, 1.2))] * N); y += dy
def fels(k, p, d, c=(FELS, FELS3, 0x8d8a84)): k.rock(mix(c[0], k.pick(c[1:]), k.R()), p, d, 11)
def statue(k, p, h=.9, c=GOLD, sockelc=MARMOR2, speer=True):
    """Stehende Figur auf Sockel"""
    with k.at(p): k.box(sockelc, (0, 0, 0), (.42, .34, .42), b=.02); k.box(tint(sockelc, 1.05), (0, .34, 0), (.5, .07, .5), b=0); s = h / .9; dreh(k, c, [(.1 * s, .4), (.13 * s, .42), (.08 * s, .7 * s + .1), (.13 * s, .86 * s + .1), (.05 * s, .95 * s + .1)], 7); kugel(k, c, (0, 1.02 * s + .1, 0), .075 * s, 7); k.beam(c, (.11 * s, .8 * s + .1, 0), (.24 * s, 1.0 * s + .1, .06), .05 * s, .05 * s, 0); k.beam(c, (-.11 * s, .8 * s + .1, 0), (-.18 * s, .56 * s + .1, .08), .05 * s, .05 * s, 0); speer and k.beam(c, (.25 * s, .45, .06), (.25 * s, 1.3 * s + .1, .06), .025, .025, 0)
# ====================================================================== Bauart eines Volkes: austauschbare Wand-, Dach- und Zierfunktionen für die Grundgerüste
class Art:
    """Alle Felder lassen sich überschreiben (Standard: nördliches Mittelalter). Funktionen haben immer die gezeigte Signatur."""
    def __init__(s, **kw):
        s.wand, s.wand2 = wand_stein, wand_fach                # (k, p, w, h, d)   unten / Obergeschoss
        s.wand0 = None                                          # Wand der ersten Zeit (Stufe 0), Standard wand2
        s.deck = [DT, D_STROH, D_HOLZ]                          # Deckung: [wichtige Dächer in Spielerfarbe, Nebendach, Schuppen]
        s.dachart = dict(kurve=1.28, sag=.14, giebel=PUTZ, fach=True, rand=EICHE2, first=EICHE2)      # weitere Angaben an dach(…)
        s.form = None                                           # eigene Dachform: (k, A, p, w, d, h, rang, ry, over, seite) → Firsthöhe; None = Satteldach
        s.steil, s.over, s.seite = .95, .26, .2                 # Dachhöhe je Tiefe, Überstand Traufe / Giebel
        s.turm = lambda k, A, p, r, h, rang, n: spitzdach(k, p, r, h, n=n, deck=A.deck[rang].neu(br=.38, la=.38) if n > 4 else A.deck[rang])     # Turmdach
        s.sockel = lambda k, w, d, h, p=(0, 0): sockel(k, w, d, h, p=p)                            # None = ohne
        s.tuer = tuer; s.fenster = fenster; s.fenster2 = None                       # (k, p, w, h, ry)
        s.pfosten = lambda k, p, h: saeule(k, p, h, .075, 'holz', EICHE)
        s.zaun = zaun; s.krone = lambda k, w, d, y, p=(0, 0): zinnen(k, w, d, y, p)
        s.zier = None                                           # (k, p) auf dem First wichtiger Häuser
        s.rauch = lambda k, p, h: kamin(k, p, h, .32)           # Schornstein; None = Herdstelle im Hof
        s.boden, s.holz, s.stein, s.platz = (FELS2, FELS, 0xc2b08f), EICHE, (FELS, FELS2, FELS3), SAND
        s.stand = D_TUCH; s.baum = 'obst'; s.zeichen = None
        s.hof = HOF_NORD                                        # Liste von Hofausstattungen, je Hausvariante eine andere
        s.__dict__.update(kw); s.wand0 = s.wand0 or s.wand2; s.fenster2 = s.fenster2 or (partial(fenster, blumen=False) if s.fenster is fenster else s.fenster)
    def dach(A, k, p, w, d, h=None, rang=0, ry=0, over=None, seite=None, **kw):
        h = h or d * A.steil; over = A.over if over is None else over; seite = A.seite if seite is None else seite
        if A.form and kw.get('giebel', 1) is not None: return A.form(k, A, p, w, d, h, rang, ry, over, seite)
        q = dict(A.dachart); q.update(kw); D = A.deck[rang]
        if rang and D.art in ('stroh', 'gras') and 'first' not in kw: q['first'] = 'stroh'
        return dach(k, p, w, d, h, ry, over, seite, deck=D, **q)
def bau(k, A, p, w, d, h=1.1, h2=0., ry=0, rang=0, dh=None, so=.28, vor=.08, wand=None, wand2=None, over=None, seite=None, **kw):
    """Baukörper: Sockel, Erdgeschoss h, Obergeschoss h2 (kragt vor), Dach mit First entlang x (ry = π/2: Giebel nach vorn, dann ist w die Tiefe!). Gibt (Traufhöhe, Firsthöhe) zurück"""
    with k.at(p, ry):
        y = 0
        if so and A.sockel: A.sockel(k, w + .12, d + .12, so); y = so - .06
        (wand or A.wand)(k, (0, y, 0), w, h, d); y += h
        if h2: w += vor; d += vor; (wand2 or A.wand2)(k, (0, y - .03, 0), w, h2, d); y += h2 - .03
        f = A.dach(k, (0, y, 0), w, d, dh, rang, 0, over, seite, **kw); return p[1] + y, p[1] + y + (f or 0)
def turm(k, A, p, w=1.1, h=2.4, h2=.6, dh=1.2, rang=0, rund=False, n=4, wand=None, so=.34, kranz=True, fensterh=(), over=.16):
    """Turm: unten Stein, oben auskragende Stube, Turmdach. Gibt (Höhe der Stube, Spitze) zurück"""
    with k.at(p):
        if rund:
            c = A.stein; r = w / 2; dreh(k, [c[2], c[0], c[0], c[0], c[1]], [(r * 1.14, 0), (r * 1.04, .26), (r * .96, h * .6), (r * .94, h), (r * 1.1, h + .1), (r * 1.12, h + .18)], 16); [rel(k, mix(c[0], k.pick(c[1:]), k.R(.3, .9)), (math.sin(a) * r * .95, k.R(.3, h - .25), math.cos(a) * r * .95), k.R(.2, .3), k.R(.13, .2), .05, a) for a in [k.R(-1.9, 1.9) for _ in range(14)]]
            if h2: nn = 8; dreh(k, PUTZ, [(r * 1.08, h + .15), (r * 1.08, h + h2)], 16); [balken(k, (math.sin(a) * r * 1.07, h + .15, math.cos(a) * r * 1.07), (math.sin(a) * r * 1.07, h + h2, math.cos(a) * r * 1.07), .11, A.holz) for a in [(i + .5) / nn * TAU for i in range(nn)]]; dreh(k, A.holz, [(r * 1.12, h + .1), (r * 1.18, h + .14), (r * 1.18, h + .24), (r * 1.1, h + .26)], 16)
            A.turm(k, A, (0, h + h2, 0), r * 1.34, dh, rang, 8)
        else:
            if so and A.sockel: A.sockel(k, w + .2, w + .2, so)
            (wand or A.wand)(k, (0, .1, 0), w, h - .1, w); v = w
            if kranz: k.box(A.holz, (0, h - .02, 0), (w + .34, .12, w + .34), b=.02); v = w + .2
            if h2: A.wand2(k, (0, h + .08, 0), v, h2, v); k.box(A.holz, (0, h + .06 + h2, 0), (v + .14, .08, v + .14), b=0)
            A.turm(k, A, (0, h + .1 + h2, 0), v / 2 + over, dh, rang, n)
    return p[1] + h + .1, p[1] + h + h2 + dh
# ---------- Hofausstattung: jede Liste hat je Variante (ohne Zusatz, _b, _c) eine Funktion (k) für den Streifen vor dem Haus: x −1,4 … 1,4, z 0,75 … 1,4
HOF_NORD = [lambda k: (holzstoss(k, (1.2, 0, .35), 3, .4, PI / 2), beet(k, (.72, 0, 1.18), .95, .4, art='gemuese'), bank(k, (-1.05, 0, .85), .5, .2), busch(k, (-1.25, 0, 1.2), .17), huhn(k, (-.2, 0, 1.25), .8)),
    lambda k: (waschleine(k, (.72, 0, 1.15), 1.1, -.08), fass(k, (1.28, 0, .7)), korb(k, (.3, 0, .95), .13), beet(k, (-1.0, 0, 1.2), .7, .36), kiste(k, (-1.25, 0, .7), .28, .2)),
    lambda k: (bienenkorb(k, (.95, 0, 1.05)), karren(k, (-1.0, 0, 1.0), 1.3, .62, 'heu'), zaun(k, (.35, 1.38), (1.38, 1.38)), baum(k, (1.2, 0, .65), .75, 'obst'), huhn(k, (.1, 0, 1.3), 1.))]
HOF_SUED = [lambda k: (amphore(k, (1.25, 0, .85)), amphore(k, (1.05, 0, 1.0), .85, 0xb9583a), beet(k, (-.9, 0, 1.2), .9, .38, rand=MARMOR2, art='kraeuter'), baum(k, (1.2, 0, 1.25), .6, 'olive'), bank(k, (.45, 0, 1.2), .6, 0, MARMOR2)),
    lambda k: (backofen(k, (1.05, 0, 1.0), .85), waschleine(k, (-.8, 0, 1.2), 1.0), korb(k, (.5, 0, 1.15), .14), amphore(k, (-1.3, 0, .8), .9)),
    lambda k: (becken(k, (.0, 0, 1.12), .28), baum(k, (-1.15, 0, 1.1), .8, 'zypresse'), baum(k, (1.15, 0, 1.1), .8, 'zypresse'), beet(k, (.68, 0, 1.25), .5, .26, rand=MARMOR2), beet(k, (-.68, 0, 1.25), .5, .26, rand=MARMOR2))]
HOF_ORIENT = [lambda k: (teppich(k, (-.85, 0, 1.1), .6, .9, .2), amphore(k, (1.2, 0, .9)), korb(k, (.9, 0, 1.15), .15, ware=(0xe07b2c, 0xc79a44)), baum(k, (1.15, 0, 1.3), .55, 'palme')), lambda k: (waschleine(k, (.75, 0, 1.15), 1.1), sack(k, (-1.15, 0, .9)), sack(k, (-.95, 0, 1.05), .9), kiste(k, (-1.2, 0, 1.25), .26)), lambda k: (backofen(k, (1.0, 0, 1.0), .85), sonnensegel(k, (-.9, .9, .6), 1., .7), korb(k, (-.9, 0, 1.0), .15))]
HOF_OST = [lambda k: (baum(k, (1.15, 0, 1.05), .8, 'bambus'), fass(k, (-1.2, 0, .9), .9), platten(k, [(0, 1.0), (.1, 1.28)], .18), beet(k, (-.75, 0, 1.25), .6, .3, rand=FELS2, art='gemuese')), lambda k: (baum(k, (-1.1, 0, 1.05), .85, 'kirsche'), waschleine(k, (.75, 0, 1.2), 1.0), korb(k, (1.25, 0, .9), .14)), lambda k: (amphore(k, (1.2, 0, .85), 1, 0x8a5a3c), amphore(k, (1.0, 0, 1.02), .9, 0x6f8f8a), bank(k, (-.85, 0, 1.0), .7), laterne_stein(k, (1.15, 0, 1.3)))]
HOF_WILD = [lambda k: (trockengestell(k, (.95, 0, 1.1), .8), korb(k, (-1.0, 0, 1.0), .15), holzstoss(k, (-1.15, 0, .75), 3, .4, .3)), lambda k: (beet(k, (.85, 0, 1.15), .9, .45, art='gemuese'), amphore(k, (-1.1, 0, .9), .9, 0x9a5a38), korb(k, (-.85, 0, 1.15), .14, ware=(0xe6a52e, 0xd0882c))), lambda k: (kiste(k, (1.1, 0, .9), .28, .3), trockengestell(k, (-.95, 0, 1.1), .7, fisch=True), sack(k, (1.2, 0, 1.2)))]
def bienenkorb(k, p): bank(k, p, .75); [dreh(k, [HALM2, HALM, HALM2, HALM], [(.14, 0), (.15, .08), (.13, .16), (.08, .24), (0, .28)], 6, p=(p[0] + e * .19, p[1] + .26, p[2])) for e in (1, -1)]; [flach(k, 0x2c2018, (p[0] + e * .19, p[1] + .29, p[2] + .15), .05, .05) for e in (1, -1)]
def teppich(k, p, w=.6, d=.9, ry=0):
    with k.at(p, ry): flach_oben_r(k, 0xf1e6cc, .03, w, d); flach_oben_r(k, T, .036, w * .86, d * .88, m='t'); flach_oben_r(k, GOLD, .042, w * .5, d * .5); flach_oben_r(k, ROT, .048, w * .36, d * .36)
def sonnensegel(k, p, w=1.2, d=.8, ry=0, deck=D_TUCH_T, h=.2):
    """Tuch von der Wand auf zwei Stangen"""
    pultdach(k, p, w, d, h, ry, deck, 0, rand=None)
    with k.at(p, ry): [k.rod(EICHE2, (e * w / 2, -p[1], d - .04), (e * w / 2, -h + .05, d - .04), .03, 5) for e in (1, -1)]
def laterne_stein(k, p, h=.7):
    with k.at(p): k.box(FELS2, (0, 0, 0), (.26, .08, .26), b=0); k.cyl(FELS, (0, .08, 0), .06, h * .45, 6); k.box(FELS2, (0, h * .52, 0), (.24, .05, .24), b=0); k.box(GLUT, (0, h * .59, 0), (.14, .14, .14), b=0, m='g'); k.cone(FELS3, (0, h * .78, 0), .22, .16, 4, ph=PI / 4)
def trockengestell(k, p, w=.8, ry=0, fisch=False):
    with k.at(p, ry): [k.beam(EICHE2, (e * w / 2, 0, s * .14), (e * w / 2, .8, -s * .03), .05, .05, 0) for e in (1, -1) for s in (1, -1)]; k.beam(EICHE2, (-w / 2 - .08, .78, 0), (w / 2 + .08, .78, 0), .05, .05, 0); [rel(k, k.pick([0x9fb0b4, 0x8a9ca2] if fisch else [0xa5683c, 0x8a5230, 0xc79a6a]), (x * w, .78 - (.3 if fisch else .42), -.015), .08 if fisch else w * .25, .3 if fisch else .42, .03) for x in ((-.36, -.18, 0, .18, .36) if fisch else (-.3, 0, .3))]
# ====================================================================== Grundgerüste: je Gebäudeart ein fertiges Haus aus der Bauart A, Maße und Front wie im Spiel verlangt
# Haus, Schmiede, Wissen, Turm: Grundriss 3 × 3 (±1,45) · Kaserne, Schießstand, Stall, Markt, Tempel, Werkstatt: ±2,2 · Lager, Holz, Stein: ±2,1 × ±1,45 · Halle, Burg: ±3
def akzent(k, A, p, w, t=.42, h=.24, ry=0, deck=None):
    """Kleines Vordach in Spielerfarbe auf zwei Streben: macht Häuser mit Stroh- oder Tondach auf einen Blick zugehörig"""
    with k.at(p, ry): pultdach(k, (0, h, 0), w, t, h, 0, (deck or A.deck[0]).neu(la=.24), .05); [k.beam(A.holz, (e * w * .42, -.26, .02), (e * w * .42, .04, t * .8), .07, .07, 0) for e in (1, -1)]
def rauchstelle(k, A, p, h=.9, hof=(1.1, 0, .8)):
    """Schornstein der Bauart an p (im Dach) oder, wenn das Volk keine Schornsteine baut (A.rauch = None), Herdstelle bei hof"""
    A.rauch(k, p, h) if A.rauch else herdstelle(k, hof)
def haus(k, A, stufe=0, var=0, form=None, rang=None, hof=True):
    """Wohnhaus. stufe 0–2 (erste Zeit, Mittelalter, reich), var 0–2 (ohne Zusatz, _b, _c). form: laengs · giebel · schlepp · winkel · turm · doppel. rang = Dach 0 blau, 1 Nebendach, 2 Schuppen"""
    form = form or getattr(A, 'hausform', (('laengs', 'giebel', 'schlepp'), ('winkel', 'giebel', 'laengs'), ('turm', 'winkel', 'doppel')))[stufe][var]; rang = getattr(A, 'hausrang', ((1, 1, 1), (0, 1, 2), (0, 0, 1)))[stufe][var] if rang is None else rang
    platz(k, (0, 0, .2), 2.8, 2.45, mix(A.platz, 0x8a8a4a, .25)); platten(k, [(-.02, .78), (.06, 1.08), (-.04, 1.36)][:3 if stufe < 2 else 1], .2, A.boden); h, h2 = (.95, .95, 1.0)[stufe], (0, .66, .74)[stufe]; w0 = A.wand0 if not stufe else None; z = .36; F = lambda x, y, zz=None, ry=0, w=.34, hh=.38: (A.fenster2 if y < .7 and h2 else A.fenster)(k, (x, y, z if zz is None else zz), w, hh, ry); yo = .22 + h + .14
    def vorn(x=0., tx=None):      # Tür, Vordach, Banner
        A.tuer(k, (x, .16, z), .54, .9, 0); rang and form != 'doppel' and akzent(k, A, (x, 1.12, z), .95)
    if form in ('laengs', 'schlepp', 'turm'):
        b = form == 'turm'; w, x0 = (1.7, -.42) if b else (2.3, 0); t, f = bau(k, A, (x0, 0, -.38), w, 1.36, h, h2, 0, rang, 1.36 * A.steil * (1 if stufe else .82), .28, .1, w0); vorn(x0 - (.12 if b else 0)); [F(x0 + e * w * .33 - (.1 if b and e > 0 else 0), .5) for e in ((1, -1) if not b else (1,))]
        if h2: [F(x0 + e * w * .3, yo, z + .05) for e in ((1, 0, -1) if w > 2 else (1, -1))]
        else: F(1.17, .5, -.4, PI / 2)
        rauchstelle(k, A, (x0 + w * .27, t + .25, -.72), f - t + (.15 if stufe else -.1)); anker(k, 'schlot', (x0 - w * .3, t + .3, -.75), f - t + .2, .1); A.zier and A.zier(k, (x0 - w * .5, f, -.38))
        if form == 'schlepp': bau(k, A, (.98, 0, .42), .78, .9, .6, 0, 0, 2, .5, .0, 0, lambda *a: wand_bretter(*a, rc=A.holz), fach=False) if A.form is None else None; A.form is None and [rel(k, EICHE3, (.98, .05, .87), .4, .5, .02)]
        if b: y, s = turm(k, A, (.88, 0, -.35), .9, 2.0, .62, 1.05, 0 if rang else 1, so=.3, over=.12); A.fenster(k, (.92, y + .1, -.35 + .56), .28, .34, 0); F(.92, 1.1, .12, 0, .24, .36); A.tuer(k, (.92, .14, .12), .44, .78, 0)
    elif form == 'giebel':
        t, f = bau(k, A, (-.1, 0, -.28), 1.9, 1.62, h, h2, PI / 2, rang, 1.62 * A.steil * (.95 if stufe else .85), .28, .1, w0); z = .67; vorn(-.1); [F(-.1 + e * .55, .5, None, 0, .26) for e in (1, -1)]; h2 and [F(-.1 + e * .4, yo, z + .05) for e in (1, -1)]; wappen(k, (-.1, t + .28, z + .1), .18) if stufe else None; F(.72, .5, -.5, PI / 2)
        rauchstelle(k, A, (.42, t + .1, -.75), f - t + .35); anker(k, 'schlot', (-.6, t + .1, -.8), f - t + .2, .1); pultdach(k, (.74, 1.08 + .1, -.55), 1.1, .62, .34, PI / 2, A.deck[2], .05); [k.beam(A.holz, (1.3, 0, q), (1.3, .88, q), .08, .08, 0) for q in (-1.02, -.08)]; holzstoss(k, (1.04, 0, -.55), 4, .5, 0) if A.rauch else kiste(k, (1.04, 0, -.6), .32)
    elif form in ('winkel', 'doppel'):
        t, f = bau(k, A, (.45, 0, -.55), 1.6, 1.2, h, h2, 0, rang, None, .28, .1, w0); z = .05; [F(x, .5) for x in ((.35, .95) if form == 'winkel' else (.95,))]; h2 and [F(x, yo, z + .05) for x in ((.3, .92) if form == 'winkel' else (.78,))]
        t2, f2 = bau(k, A, (-.62, 0, -.1), 1.5, 1.16, h + (.0 if form == 'winkel' else .25), h2 * (1 if form == 'winkel' else 1.15), PI / 2, rang if form == 'winkel' else (0 if rang else 1), 1.16 * A.steil * 1.08, .28, .1, w0); z = .65; vorn(-.62); h2 and F(-.62, yo + (.0 if form == 'winkel' else .25), z + .05); stufe == 2 and wappen(k, (-.62, t2 + .22, z + .12), .17)
        rauchstelle(k, A, (.75, t + .15, -.92), f - t + .35); anker(k, 'schlot', (.15, t + .2, -.95), f - t + .25, .1)
    anker(k, 'laterne', (.42 if form != 'turm' else .1, 0, 1.0), .95)
    if rang and stufe < 2: banner(k, (.66 if form != 'giebel' else .5, 1.1 if not stufe else 1.62, (.36 if form in ('laengs', 'schlepp') else .67 if form == 'giebel' else .05) + .03), .26, .5)
    if stufe == 2: fahne(k, (-1.28, 0, .98), 1.35, .42, .28)
    hof and A.hof[var](k)
def halle(k, A, stufe=2):
    """Haupthalle 6 × 6: Langhaus, Torgiebel, ab stufe 1 Turm, ab stufe 2 Obergeschoss, zweiter Kamin, Brunnen"""
    platz(k, (0, 0, .1), 5.9, 5.8, A.platz, n=18); platten(k, [(x + k.R(-.1, .1), z + k.R(-.08, .08)) for z in (1.95, 2.32, 2.7) for x in (-.1, .5, 1.1)], .28, A.boden); h, h2 = (1.0, 1.05, 1.15)[stufe], (0, .7, 1.0)[stufe]; yo = .36 + h + .2
    t, f = bau(k, A, (.3, 0, -1.25), 4.6, 2.3, h, h2, 0, 0 if stufe else 1, (1.75, 2.0, 2.2)[stufe], .42, .15, A.wand0 if not stufe else None); [A.fenster(k, (x, .62, -.1), .4, .44, 0) for x in (2.15, -1.0)[:2 if stufe else 1]]; h2 and [A.fenster(k, (x, yo, -.01), .4, .44 if stufe > 1 else .32, 0) for x in (2.1,)]
    t2, f2 = bau(k, A, (.5, 0, .35), 2.0, 1.9, h + .28, h2 * .7, PI / 2, 0, (1.5, 1.7, 1.95)[stufe], .42, .12, A.wand0 if not stufe else None); z = 1.37; A.tuer(k, (.5, .18, z), (.8, .9, 1.0)[stufe], (1.15, 1.25, 1.35)[stufe], 0); treppe(k, (.5, 0, z), 1.35, 2, c=A.stein[1]); wappen(k, (.5, t2 + .42, z + .14), .3 + .05 * stufe, zeichen=A.zeichen); [banner(k, (.5 + e * .74, t2 - .08, z + .1), .32, .78) for e in (1, -1)]; [laterne(k, (.5 + e * .74, .95, z + .02)) for e in (1, -1)]
    rauchstelle(k, A, (1.75, t + .5, -1.95), f - t + .0, (2.0, 0, 1.1)); stufe > 1 and A.rauch and rauchstelle(k, A, (-.35, t + .5, -1.95), f - t - .1)
    if stufe:
        y, s = turm(k, A, (-1.95, 0, -.35), (1.3, 1.5)[stufe - 1], (2.5, 3.3)[stufe - 1], .85, (1.4, 1.75)[stufe - 1], 0, so=.45, over=.28); v = (1.5, 1.7)[stufe - 1] / 2; [A.fenster(k, (-1.95 + e * .32, y + .2, -.35 + v), .26, .4, 0) for e in (1, -1)]; banner(k, (-1.95, y - .55, -.35 + v - .07), .56, 1.25, zeichen=A.zeichen); fahne(k, (-1.95, s - .15, -.35), .95, .75, .44); anker(k, 'uhr', (-1.95, .95, -.35 + v - .1), .28)
    else: palisade(k, (-2.8, -2.6), (-2.8, 2.5), .8); palisade(k, (-2.7, 2.7), (-1.1, 2.7), .8); palisade(k, (2.8, .4), (2.8, 2.5), .8); palisade(k, (2.0, 2.7), (2.7, 2.7), .8); turm_holz(k, A, (-1.9, 0, 1.5), 1.0, 1.35, .75)
    [fahne(k, (x, 0, 2.75), 1.9, .62, .4) for x in (-.55, 1.6)]
    if stufe: brunnen(k, (-2.05, 0, 1.75), A.deck[2]); zaun_(k, A, (-2.85, 2.7), (-1.3, 2.7)); zaun_(k, A, (-2.85, 1.1), (-2.85, 2.6)); beet(k, (2.25, 0, 2.55), 1.0, .45)
    fass(k, (2.1, 0, .45), 1.1); fass(k, (2.5, 0, .5), .95); kiste(k, (2.45, 0, 1.45), .38, .3); busch(k, (-1.0, 0, .55), .24); karren(k, (2.2, 0, 1.75), 1.9, .8, 'kisten'); [anker(k, 'laterne', (x, 0, 2.15)) for x in (-.5, 1.5)]; [anker(k, 'zier', (x, f + .1, -1.25)) for x in (-.9, 2.2)]; anker(k, 'leiste', (-.5, t2 - .03, z + .2), (1.5, t2 - .03, z + .2)); anker(k, 'kessel', (2.6, 0, -.1), 1.15); anker(k, 'rohr', (2.6, .9, -.1), [(2.6, 1.7, -.1), (2.76, 1.7, -.8), (2.76, t, -1.3)]); anker(k, 'schlot', (2.25, t + .4, -1.9), 1.9, .2); anker(k, 'schlot', (.75, t + .5, -2.0), 1.7, .17)
def zaun_(k, A, a, b): A.zaun(k, a, b)
def turm_holz(k, A, p, w=1.1, h=2.2, dh=.9, rang=0, leiter=True):
    """Hölzerner Ausguck auf vier Pfosten mit Leiter und Brüstung. Gibt die Dachspitze zurück"""
    with k.at(p):
        q = w / 2; [balken(k, (x * q * 1.15, 0, z * q * 1.15), (x * q * .9, h + .8, z * q * .9), .13, A.holz) for x in (1, -1) for z in (1, -1)]; [k.beam(A.holz, (x * q * 1.1, .15, q * 1.12), (-x * q * .95, h * .85, q * .97), .07, .05, 0) for x in (1, -1)]; [k.beam(A.holz, (e * q * 1.12, .15, x * q * 1.1), (e * q * .97, h * .85, -x * q * .95), .07, .05, 0) for e in (1, -1) for x in (1,)]
        k.box(tint(A.holz, 1.3), (0, h, 0), (w * 1.25, .1, w * 1.25), b=0)
        for L in range(4):
            with k.at((0, h + .1, 0), L * PI / 2): [rel(k, k.pick([0x9a6a3c, 0x85592f, 0xa97a48]), (-w * .6 + w * 1.2 * (i + .5) / 5, 0, w * .6), w * .225, .34 * k.R(.9, 1.1), .04) for i in range(5)]; flach(k, tint(A.holz, .7), (0, 0, w * .59), w * 1.2, .3, PI)
        A.turm(k, A, (0, h + .78, 0), q * 1.25, dh, rang, 4); leiter and [[k.beam(EICHE2, (q * .2 + e * .13, 0, q + .75), (q * .2 + e * .13, h + .2, q + .18), .05, .05, 0) for e in (1, -1)], [k.beam(EICHE2, (q * .2 - .15, h * i / 7, q + .75 - .57 * i / 7), (q * .2 + .15, h * i / 7, q + .75 - .57 * i / 7), .04, .04, 0) for i in range(1, 7)]]
    return p[1] + h + .78 + dh
def kaserne(k, A, stufe=1):
    """Kaserne ±2,2: 0 = Langhaus mit Übungsplatz hinter Pfählen, 1 = Steinhaus mit Torgiebel und Rundturm"""
    platz(k, (0, 0, 0), 4.4, 4.3, mix(A.platz, 0x8a8a4a, .2), n=16); platz(k, (.45, 0, 1.15), 2.9, 1.75, A.platz, tint(A.holz, 1.3))
    if not stufe:
        t, f = bau(k, A, (-.1, 0, -1.25), 3.4, 1.5, 1.0, 0, 0, 1, None, .32, wand=A.wand0); z = -.44; A.tuer(k, (-.5, .18, z), .64, .95, 0); akzent(k, A, (-.5, 1.17, z), 1.1, .5); [A.fenster(k, (x, .55, z), .34, .38, 0) for x in (.5, 1.2, -1.4)]; rauchstelle(k, A, (.95, t + .3, -1.65), f - t + .1, (-1.6, 0, .4)); palisade(k, (-2.1, .1), (-2.1, 2.05), .62); palisade(k, (-2.05, 2.1), (-.7, 2.1), .62); palisade(k, (2.1, -.3), (2.1, 2.05), .62); schildreihe(k, [(.05, .62, z + .02), (.86, .72, z + .02)], .16); fahne(k, (-1.3, 0, 1.75), 1.9, .6, .38)
    else:
        t, f = bau(k, A, (-.3, 0, -1.2), 3.2, 1.7, .95, .72, 0, 0, None, .34, .12); z = -.34; [A.fenster(k, (x, 1.42, z + .06), .34, .38, 0) for x in (.05, .7)]; schildreihe(k, [(x, .62, z + .02) for x in (.05, .5, .95)], .17)
        t2, f2 = bau(k, A, (-1.05, 0, -.25), 1.4, 1.35, 1.2, .45, PI / 2, 0, 1.3, .34, .08); A.tuer(k, (-1.05, .14, .46), .7, 1.0, 0); wappen(k, (-1.05, t2 + .22, .6), .22, zeichen=A.zeichen); [laterne(k, (-1.05 + e * .55, .95, .47)) for e in (1, -1)]; y, s = turm(k, A, (1.5, 0, -.65), 1.15, 2.4, .6, 1.1, 0, rund=A.stein is not None and not getattr(A, 'eckig', False)); banner(k, (1.5, 1.95, -.05), .32, .85, zeichen=A.zeichen); rauchstelle(k, A, (.55, t + .35, -1.75), f - t + .15, (-1.7, 0, 1.2)); fahne(k, (1.5, s - .1, -.65), .6, .5, .32); fahne(k, (-1.95, 0, 1.9), 1.8, .55, .36)
        [anker(k, 'laterne', (x, 0, 1.0), 1.1) for x in (-1.75, -.3)]; anker(k, 'uhr', (-1.05, 1.36, .5), .17); [anker(k, 'zier', (x, f + .08, -1.2)) for x in (-1.5, .7)]; anker(k, 'kessel', (2.0, 0, .2), .8); anker(k, 'rohr', (2.0, .6, .2), [(2.0, 1.2, .1), (2.05, 1.2, -1.2)]); anker(k, 'schlot', (-.5, t + .4, -1.75), 1.4, .15)
    strohmann(k, (.0, 0, 1.3), .2); strohmann(k, (.85, 0, 1.45), -.25); scheibe(k, (1.55, 0, .75), -.3); waffenstaender(k, (.35, 0, .45), 0, 'speer' if not stufe else 'schwert'); fass(k, (-1.8, 0, .25)); kiste(k, (-1.85, 0, .75), .32, .2); zaun_(k, A, (-.95, 2.1), (.1, 2.1)) if stufe else None; stufe and zaun_(k, A, (1.0, 2.1), (2.1, 2.1))
def schiessstand(k, A, stufe=0):
    """Schießstand ±2,2: Schützenhaus links, Bahnen mit Scheiben rechts, Bogenständer vorn"""
    platz(k, (0, 0, 0), 4.4, 4.3, mix(A.platz, 0x7f9a4a, .45), n=16); platz(k, (.75, 0, .1), 2.5, 2.9, mix(A.platz, 0x8a8a4a, .15)); w = 1.5 if not stufe else 1.7
    t, f = bau(k, A, (-1.2, 0, -.95), 1.9, w, .95, 0 if not stufe else .6, PI / 2, 1 if not stufe else 0, w * A.steil * (.95 if stufe else .75), .28, wand=A.wand0 if not stufe else None); z = .04; A.tuer(k, (-1.2, .15, z), .58, .92, 0); akzent(k, A, (-1.2, 1.1, z + (.05 if stufe else 0)), 1.1) if not stufe else [A.fenster(k, (-1.2 + e * .4, 1.33, z + .05), .28, .34, 0) for e in (1, -1)]; wappen(k, (-1.2, t + .25, z + .1), .19, zeichen=A.zeichen); rauchstelle(k, A, (-.75, t + .15, -1.45), f - t + (.2 if stufe else -.05), (-1.7, 0, .9))
    if stufe: k.box(tint(A.holz, 1.2), (.85, 0, -1.9), (2.4, .12, .5), b=0); [balken(k, (x, 0, -1.6), (x, 1.35, -1.6), .1, A.holz) for x in (-.25, .9, 2.0)]; k.box(tint(A.holz, 1.1), (.85, .1, -2.05), (2.4, 1.2, .08), b=0); pultdach(k, (.85, 1.68, -2.1), 2.4, .95, .38, 0, A.deck[1], .08)
    [scheibe(k, (x, 0, -1.25 + .1 * abs(i - 1)), (1 - i) * .12, 1.15) for i, x in enumerate((.05, .9, 1.7))]; [k.box(0xe9dcc0, (x, .02, .25), (.05, .025, 1.7), b=0) for x in (.47, 1.3)]; k.beam(A.holz, (-.2, .42, 1.25), (1.95, .42, 1.25), .08, .08, 0); [k.beam(A.holz, (x, 0, 1.25), (x, .46, 1.25), .08, .08, 0) for x in (-.15, .9, 1.9)]; waffenstaender(k, (-1.35, 0, 1.15), 0, 'bogen')
    [(fass(k, (x, 0, 1.55), .8), [k.beam(EICHE2, (x + a, .25, 1.55), (x + a * 1.6, .62, 1.53), .025, .025, 0) for a in (-.06, 0, .06)], [knauf(k, 0xf3ead6, (x + a * 1.6, .62, 1.53), .035) for a in (-.06, 0, .06)]) for x in (.3, 1.5)]; bank(k, (.9, 0, 1.85), .9); fahne(k, (2.05, 0, .9), 1.7, .58, .36); fahne(k, (-2.0, 0, 1.5), 1.5, .5, .32); heuballen(k, (2.0, 0, -.3), .5); [anker(k, 'laterne', (x, 0, 1.0), 1.05) for x in (-.55, 2.0)]; anker(k, 'zier', (-1.2, f + .06, -.1)); anker(k, 'schlot', (-1.65, t + .1, -1.5), f - t + .3, .12); anker(k, 'kessel', (-2.0, 0, .55), .75)
def stall(k, A, stufe=0, tier=None, farben=(0x8a5a34, 0x5a3a24, 0xe6dccb), boxen=3):
    """Stall ±2,2: offene Boxen hinten, Koppel vorn; tier(k, p, ry, c) = Reittier des Volkes (Standard pferd)"""
    tier = tier or (lambda k, p, ry, c: pferd(k, p, ry, c)); platz(k, (0, 0, 0), 4.4, 4.3, mix(A.platz, 0x7a5a34, .25), n=16); h = 1.05 if not stufe else 1.15; x0 = .1 if not stufe else .55; w = 3.9 if not stufe else 3.0
    k.box(tint(A.holz, .5), (x0, 0, -1.95), (w, h + .18, .12), b=0); [A.wand(k, (x0 + e * (w / 2 - .09), 0, -1.35), .2, h + .18, 1.3) for e in (1, -1)]; n = boxen
    for i in range(n + 1): saeule_(k, A, (x0 - w / 2 + .18 + (w - .36) * i / n, 0, -.72), h + .18)
    for i in range(n): x = x0 - w / 2 + .18 + (w - .36) * (i + .5) / n; [rel(k, k.pick([0x9a6a3c, 0x85592f]), (x, .08 + .17 * j, -.76), (w - .36) / n - .1, .15, .05) for j in range(3)]; flach_oben_r(k, HALM, .03, (w - .36) / n - .1, 1.0, (x, -1.35)); i % 2 == 0 and tier(k, (x, 0, -1.25), 0, farben[i % 3]); i % 2 and heuballen(k, (x, 0, -1.3), .2)
    f = A.dach(k, (x0, h + .18, -1.33), w, 1.4, 1.4 * A.steil * .92, 1 if not stufe else 0, 0, giebel=None if A.form else A.dachart.get('giebel')); yf = h + .18 + (f or 0); [banner(k, (x0 + x, h + .06, -.66), .28, .5, zeichen=A.zeichen) for x in ((-1.28, 1.28) if not stufe else (-.5, .5))]
    if stufe: t, f2 = bau(k, A, (-1.45, 0, -.75), 2.2, 1.35, 1.1, .6, PI / 2, 0, 1.25, .3); k.box(EICHE3, (-1.45, .1, .38), (.74, .95, .03), b=0); [rel(k, EICHE2, (-1.45 + e * .2, .1, .39), .36, .92, .04) for e in (1, -1)]; [leiste(k, A.holz, (-1.45 + e * .36, .14, .43), (-1.45 + e * .04, .96, .43), .07, .03) for e in (1, -1)]; A.fenster(k, (-1.45, 1.35, .43), .36, .38, 0); rauchstelle(k, A, (-1.85, t + .1, -1.4), f2 - t + .2, (-1.9, 0, 1.3))
    else: akzent(k, A, (x0, h - .44, -.62), 1.2, .4)
    a = -2.1 if not stufe else -.65; zaun_(k, A, (a, 2.1), (.1, 2.1)); zaun_(k, A, (1.0, 2.1), (2.1, 2.1)); zaun_(k, A, (2.12, -.5), (2.12, 2.0)); not stufe and zaun_(k, A, (-2.12, -.5), (-2.12, 2.0)); tier(k, (.3, 0, .55), .9, farben[1]); tier(k, (1.2, 0, 1.2), -2.3, farben[2]); k.box(EICHE2, (1.75, 0, .25), (.34, .26, .95), b=.02); flach_oben_r(k, WASSER, .265, .24, .84, (1.75, .25)); heuballen(k, (-.1, 0, 1.75), .3); heuballen(k, (.3, 0, 1.8), -.1); heuhaufen(k, (-1.5, 0, .9), .36) if not stufe else karren(k, (-1.6, 0, 1.45), .5, .85, 'heu'); fahne(k, (2.05, 0, 2.05), 1.7, .58, .36)
    anker(k, 'laterne', (-.55, 0, .9), 1.05); anker(k, 'laterne', (1.0, 0, 1.95), 1.05); anker(k, 'zier', (1.8, yf + .05, -1.33)); anker(k, 'schlot', (.9, h + .7, -1.75), 1.2, .13); anker(k, 'kessel', (-.45, 0, .1), .7)
def saeule_(k, A, p, h): A.pfosten(k, p, h)
def markt(k, A, stufe=0, mitte=None, ware=(((0xd0342c, 0xe6a52e), (0x7fae4a, 0xf2ead2)), ((0xe07b2c, 0x7fae4a), (0x8e6bd8, 0xd0342c)), ((0xc79a5e, 0xe6c15a), (0xd0342c, 0x7fae4a)))):
    """Markt ±2,2: 0 = Platz mit Marktsäule (mitte(k)) und drei Ständen, 1 = offene Halle mit Dachreiter und Ständen davor"""
    platz(k, (0, 0, 0), 4.4, 4.3, mix(A.platz, 0x8a8a4a, .1), n=16)
    if not stufe:
        platten(k, [(math.sin(a) * r, math.cos(a) * r) for r, n in ((.55, 6), (1.05, 10)) for a in [i / n * TAU for i in range(n)]], .27, A.boden); (mitte or (lambda k: (dreh(k, [A.stein[1], A.stein[0], A.stein[1], A.stein[0]], [(.62, 0), (.6, .16), (.44, .16), (.42, .32), (0, .32)], 8), balken(k, (0, .3, 0), (0, 2.0, 0), .2, A.holz), [balken(k, (0, 1.62, 0), (e * .55, 1.72, 0), .1, A.holz) for e in (1, -1)], wappen(k, (0, 1.95, .12), .26, zeichen=A.zeichen), [banner(k, (e * .42, 1.6, .03), .26, .55, hinten=True, zeichen=A.zeichen) for e in (1, -1)])))(k)
        marktstand(k, (-1.35, 0, -1.3), 1.35, .35, A.stand, ware[0]); marktstand(k, (1.35, 0, -1.3), 1.35, -.35, D_TUCH.neu(c=[0xe2b23e], m='v') if A.stand is D_TUCH else A.stand, ware[1]); marktstand(k, (-1.5, 0, .95), 1.3, .15, A.stand, ware[2], form='giebel'); karren(k, (1.15, 0, .85), -1.0, .95); kiste(k, (1.85, 0, .2), .32, .2); korb(k, (1.85, 0, .7), .16); korb(k, (.6, 0, 1.7), .17, ware=(0xe6a52e, 0xe07b2c)); kiste(k, (.15, 0, 1.75), .34, -.2); sack(k, (1.75, 0, 1.5)); sack(k, (1.95, 0, 1.75), .9); fahne(k, (-2.05, 0, 1.9), 1.7); fahne(k, (2.05, 0, -.4), 1.7)
    else:
        pflaster(k, (0, 0, 1.15), 4.2, 2.0, A.boden, .6); k.box(A.stein[0], (0, 0, -1.15), (4.0, .14, 2.0), b=0); h = 1.15; [saeule_(k, A, (x, .1, z), h) for z in (-.28, -2.0) for x in (-1.8, -.6, .6, 1.8)]; A.wand(k, (0, .1, -2.02), 3.6, h, .16); k.box(A.holz, (0, h + .06, -1.14), (3.9, .14, 1.9), b=0); A.wand2(k, (0, h + .18, -1.14), 3.9, .55, 1.85); [A.fenster(k, (x, h + .34, -.2), .28, .28, 0) for x in (-1.45, -.7, .7, 1.45)]; wappen(k, (0, h + .44, -.18), .22, zeichen=A.zeichen)
        f = A.dach(k, (0, h + .73, -1.14), 3.9, 1.85, None, 0); y = h + .73 + (f or 0); k.box(A.holz, (0, y - .25, -1.14), (.62, .5, .62), b=0); [flach(k, GLUT, (0, y - .06, -1.14 + e * .315), .34, .24, 0 if e > 0 else PI, 'g') for e in (1, -1)]; A.turm(k, A, (0, y + .25, -1.14), .5, .8, 1, 4); anker(k, 'uhr', (0, y + .08, -.82), .17); [banner(k, (x, h + .1, -.2), .3, .5, zeichen=A.zeichen) for x in (-1.2, 0, 1.2)]
        [(kiste(k, (x, .14, -1.5), .4, .2), sack(k, (x + .4, .14, -1.3)), fass(k, (x - .4, .14, -1.55))) for x in (-1.2, 1.1)]; marktstand(k, (-1.45, 0, .65), 1.25, .25, A.stand, ware[0]); marktstand(k, (1.45, 0, .65), 1.25, -.25, A.stand, ware[1]); marktstand(k, (.1, 0, 1.5), 1.25, 0, D_TUCH.neu(c=[0xe2b23e], m='v') if A.stand is D_TUCH else A.stand, ware[2], form='giebel'); karren(k, (-1.6, 0, 1.75), 1.2, .8, 'heu'); fass(k, (1.7, 0, 1.8)); korb(k, (1.35, 0, 1.95), .16); [anker(k, 'laterne', (x, 0, 1.15)) for x in (-.7, .85)]; anker(k, 'zier', (0, y + 1.05, -1.14)); anker(k, 'schlot', (1.5, y - .9, -1.7), 1.5, .14)
def tempel(k, A, stufe=0, bau_=None, zeichen=None, rang=0):
    """Tempel/Heilhaus ±2,2: 0 = runde Kate mit Kräutergarten, 1 = Kapelle mit Turm und Flügel. bau_(k) ersetzt den Hauptbau (Pagode, Kuppelbau, Säulentempel …), Garten und Brunnen bleiben"""
    platz(k, (0, 0, 0), 4.4, 4.3, mix(A.platz, 0x7f9a4a, .5), n=16); platten(k, [(-.45 if not stufe else -.6, z) for z in (.9, 1.25, 1.6, 1.95)], .22, A.boden); kreuz = zeichen or (lambda k, r: (flach(k, 0xf6ecd0, (0, -r, .03), r * .55, 2 * r), flach(k, 0xf6ecd0, (0, -r * .28, .031), 2 * r, r * .55)))
    if bau_: bau_(k)
    elif not stufe: herdstelle(k, (.5, 0, 1.25), .2, True, True, A.stein); dreh(k, [A.stein[2], PUTZ, PUTZ], [(1.28, 0), (1.22, .28), (1.2, .28), (1.18, 1.05)], 14, p=(-.45, 0, -.7)); [leiste(k, A.holz, (-.45 + math.sin(a) * 1.19, .25, -.7 + math.cos(a) * 1.19), (-.45 + math.sin(a) * 1.18, 1.05, -.7 + math.cos(a) * 1.18), .13, .06, (math.sin(a), 0, math.cos(a))) for a in [(i + .5) / 10 * TAU for i in range(10)]]; spitzdach(k, (-.45, 1.0, -.7), 1.62, 1.5, n=10, deck=A.deck[rang]); bau(k, A, (-.45, 0, .42), .7, .85, .78, 0, PI / 2, 0, .72, .0, over=.14, seite=.1); A.tuer(k, (-.45, .06, .79), .52, .78, 0); wappen(k, (-.45, 1.05, .9), .17, zeichen=kreuz); rauchstelle(k, A, (-.95, 1.35, -1.3), 1.15, (1.5, 0, 1.3)); [A.fenster(k, (-.45 + math.sin(a) * 1.18, .48, -.7 + math.cos(a) * 1.18), .26, .34, a) for a in (-.85, .95)]
    else:
        t, f = bau(k, A, (-.35, 0, -1.0), 2.5, 1.7, 1.35, 0, 0, rang, 1.6, .34); [A.fenster(k, (x, .7, -.12), .32, .62, 0) for x in (.1, .65)]; y, s = turm(k, A, (-1.2, 0, -.15), 1.1, 2.45, .62, 1.35, 0, so=.34); wappen(k, (-1.2, 2.05, .42), .24, zeichen=kreuz); A.tuer(k, (-1.2, .18, .41), .6, 1.0, 0); [A.fenster(k, (-1.2 + e * .28, y + .12, .52), .22, .34, 0) for e in (1, -1)]; t2, f2 = bau(k, A, (1.5, 0, -1.05), 1.8, 1.05, .9, 0, PI / 2, 1, 1.0, .28); A.fenster(k, (1.5, .5, -.13), .34, .38, 0); rauchstelle(k, A, (1.78, t2 + .1, -1.6), 1.35, (1.7, 0, .2)); k.rod(GOLD, (-1.2, s, -.15), (-1.2, s + .34, -.15), .025, 5); k.beam(GOLD, (-1.33, s + .22, -.15), (-1.07, s + .22, -.15), .04, .04, 0); anker(k, 'uhr', (-1.2, 1.42, .42), .18); anker(k, 'zier', (.7, f + .08, -1.0)); [anker(k, 'laterne', (x, 0, .95)) for x in (-1.75, -.6)]; anker(k, 'schlot', (.5, t + .5, -1.5), 1.6, .14); anker(k, 'kessel', (2.05, 0, .1), .7)
    [beet(k, (1.5, 0, z), 1.0, .4, art=a) for z, a in ((.35 if stufe else -.9, 'kraeuter'), (.9 if stufe else -.35, 'gemuese'), (1.45 if stufe else .2, 'kraeuter'))]; brunnen(k, (-1.7, 0, 1.45), A.deck[2], .34, A.stein); bank(k, (.4, 0, 1.15), .7); trockengestell(k, (1.5, 0, 1.95), .9); fahne(k, (.5, 0, 1.9), 1.7, .55, .36); busch(k, (-.95 if not stufe else .2, 0, 1.25), .2); baum(k, (2.0, 0, -1.9) if not stufe else (.35, 0, .55), .8, A.baum)
def werkstatt(k, A):
    """Belagerungswerkstatt ±2,2: offene Halle mit Katapult, Kran, Holz"""
    platz(k, (0, 0, 0), 4.4, 4.4, A.platz, n=16); h = 1.45; [saeule_(k, A, (x, 0, z), h) for z in (-.1, -2.0) for x in (-1.9, -.7, .7)]; A.wand(k, (-.6, 0, -2.05), 2.7, h, .2); k.box(A.holz, (-.6, h, -1.05), (2.9, .13, 2.1), b=0) if A.form else [k.beam(A.holz, (-2.05, h + .03, z), (.85, h + .03, z), .13, .13, 0) for z in (-.1, -2.0)]
    f = A.dach(k, (-.6, h + .08, -1.05), 2.9, 2.0, 1.45 if A.steil > .7 else None, 0); y = h + .08 + (f or 0); [banner(k, (x, h, .0), .34, .62, zeichen=A.zeichen) for x in (-1.3, .05)]; katapult(k, (-.6, 0, .35), 0, 1.1); [rad_(k, (-1.85, .28, .5 + .12 * i), .28, 0) for i in range(2)]; kran(k, (1.45, 0, -.9), .35, 2.1, 1.5); werkbank(k, (-1.5, 0, -1.6), .9); esse(k, (.25, 0, -1.72), 0, A.stein[0], y + .25); k.fire.clear(); bretterstapel(k, (1.6, 0, 1.0), 6, .6, 1.3, .1); holzstoss(k, (-1.6, 0, 1.6), 5, 1.0, .1, .085); [k.cyl(FELS2, (.55 + i * .26, 0, 1.75), .12, .22, 7) for i in range(3)]; fass(k, (.5, 0, .2)); kiste(k, (2.0, 0, .05), .36, .2); kiste(k, (.15, 0, 1.9), .3, -.2); fahne(k, (2.05, 0, 1.95), 1.8); saegebock(k, (.9, 0, .8), 1.4, 1.1)
    [anker(k, 'laterne', (x, 0, 1.15)) for x in (-1.3, .25)]; anker(k, 'zier', (-1.9, y + .05, -1.05)); anker(k, 'kessel', (1.95, 0, -1.9), 1.0); anker(k, 'rohr', (1.95, .8, -1.9), [(1.95, 1.5, -1.9), (.9, 1.5, -1.9)]); anker(k, 'schlot', (-1.5, h + .5, -1.7), 1.5, .16)
def hafen(k, A, kaic=None, belag=None, kran_=True):
    """Hafen: Speicher an Land (z −3 … −0,75), Kai, zwei Stege (x ±1,72) ins Wasser"""
    platz(k, (0, 0, -1.9), 4.3, 2.2, A.platz, n=14); kai(k, *(kaic or (A.stein[0], A.stein[1:] * 2)), belag=belag); stege(k, pc=A.holz); t, f = bau(k, A, (-.45, 0, -1.85), 2.9, 1.6, 1.0, .68, 0, 0, None, .3); z = -1.03; k.box(EICHE3, (-.6, .1, z), (.95, .95, .02), b=0); [rel(k, EICHE2, (-.6 + e * .24, .1, z), .46, .94, .05) for e in (1, -1)]; [A.fenster(k, (x, .5, z), .3, .36, 0) for x in (-1.55, .55)]; [A.fenster(k, (x, 1.44, z + .05), .32, .36, 0) for x in (-1.45, -.45, .55)]; rauchstelle(k, A, (.35, t + .2, -2.35), f - t + .2, (1.9, 0, -2.4)); banner(k, (.02, 1.3, z + .03), .28, .62, zeichen=A.zeichen)
    kran_ and kran(k, (1.62, .18, -.75), .15, 2.3, 1.45); kiste(k, (-1.85, .2, -.35), .36, .2); kiste(k, (-1.45, .2, -.45), .3, -.2); fass(k, (-1.0, .2, -.35), .95); fass(k, (-.72, .2, -.5), .85); korb(k, (.1, .2, -.3), .17, ware=(0xa9bcc2, 0x8fa4ac)); korb(k, (.45, .2, -.42), .15, ware=(0xa9bcc2, 0xd0342c)); netz(k, (-.1, 0, -.72), 1.0, .6); fahne(k, (-2.0, .2, .05), 1.6, .55, .36); [mastlaterne(k, (x, .2, 2.72), .7) for x in (1.98, -1.98)]; sack(k, (1.6, .22, .7)); kiste(k, (-1.85, .22, 1.1), .3, .1)
    anker(k, 'laterne', (1.1, .2, 0)); anker(k, 'schlot', (-1.4, t + .3, -2.35), 1.4, .14)
def schmiede(k, A):
    """Schmiede 3 × 3: Haus links, offene Werkstatt mit Esse rechts"""
    platz(k, (0, 0, 0), 2.85, 2.85, mix(A.platz, 0x4a4038, .3)); t, f = bau(k, A, (-.68, 0, -.55), 1.5, 1.1, 1.0, 0, PI / 2, 0, None, .28); z = .26; A.tuer(k, (-.72, .15, z), .52, .9, 0); wappen(k, (-.72, t + .18, z + .1), .17, zeichen=lambda k, r: (rel(k, STAHL, (0, 0, .05), r * 1.3, r * .6, .03), rel(k, EICHE2, (0, -r, .05), r * .35, 1.1 * r, .03)))
    esse(k, (.82, 0, -.85), 0, A.stein[0], max(2.2, f + .1)); [balken(k, (1.36, 0, q), (1.36, 1.15 if q > 0 else 1.5, q), .1, A.holz) for q in (.35, -1.2)]; balken(k, (.1, 0, .38), (.1, 1.12, .38), .1, A.holz); pultdach(k, (.72, 1.62, -.62), 1.3, 1.15, .42, 0, A.deck[2], .06); amboss(k, (.62, 0, .05), .3); waffenstaender(k, (-.6, 0, .9), 0, 'schwert'); fass(k, (1.2, 0, .1), .9); flach_oben(k, WASSER, (1.2, .36, .1), .11); karren(k, (.95, 0, .95), .4, .68, 'erz'); schildreihe(k, [(-1.2, .55, z + .03)], .14); rad_(k, (1.42, .26, .62), .25); kiste(k, (-1.2, 0, .6), .3, .2); holzstoss(k, (-1.2, 0, 1.15), 3, .5, .2); k.box(0x2c2622, (.2, 0, 1.2), (.34, .16, .3), b=.03)
    anker(k, 'laterne', (-.15, 0, .6), 1.0); anker(k, 'zier', (-.72, f + .05, .1)); anker(k, 'schlot', (.3, 1.3, -1.15), 1.5, .13); anker(k, 'kessel', (1.2, 0, -.35), .6)
def wissen(k, A, turm_=True):
    """Schule/Bibliothek 3 × 3: Saal mit großen Fenstern, Turm, Lesepult, Baum mit Bank"""
    platz(k, (0, 0, 0), 2.85, 2.85, mix(A.platz, 0x7f9a4a, .4)); t, f = bau(k, A, (.25, 0, -.62), 1.9, 1.35, 1.1, .55, 0, 0, None, .28); z = .1; [A.fenster(k, (x, .5, z), .32, .55, 0) for x in (.45, .95)]; [A.fenster(k, (x, 1.5, z + .05), .28, .34, 0) for x in (.4, .9)]
    if turm_: y, s = turm(k, A, (-.72, 0, -.15), .95, 2.1, .5, 1.05, 0, so=.3); A.tuer(k, (-.72, .14, .33), .5, .9, 0); dreh(k, GOLD, [(.12, y + .12), (.1, y + .2), (.06, y + .32), (0, y + .36)], 7, p=(-.72, 0, .38)); wappen(k, (-.72, 1.5, .34), .18, zeichen=lambda k, r: (flach(k, 0xf6ecd0, (-r * .5, -r * .5, .03), r * .9, r, 0, 'v', .12), flach(k, 0xf6ecd0, (r * .5, -r * .5, .031), r * .9, r, 0, 'v', -.12))); anker(k, 'uhr', (-.72, 1.14, .34), .16); anker(k, 'zier', (-.72, s - .05, -.15), .7)
    rauchstelle(k, A, (.9, t + .2, -1.0), f - t + .15, (1.15, 0, .6)); baum(k, (.95, 0, .92), .8, 'laub'); [bank(k, (.95 + math.sin(a) * .38, 0, .92 + math.cos(a) * .38), .42, a) for a in (0, -1.6)]; k.beam(A.holz, (-.05, 0, .95), (-.05, .5, .95), .08, .08, 0); k.box(EICHE2, (-.05, .5, .95), (.42, .05, .3), (.35, 0, 0), b=0); k.box(0xf6ecd0, (-.05, .55, .96), (.34, .03, .22), (.35, 0, 0), b=0); beet(k, (-.95, 0, 1.2), .7, .3); fahne(k, (-1.3, 0, 1.25), 1.05, .4, .27); korb(k, (.3, 0, .5), .11, ware=(0xf6ecd0, 0xe6c15a)); anker(k, 'laterne', (-.25, 0, .6), 1.0); anker(k, 'schlot', (.2, t + .2, -1.05), f - t + .2, .11)
def lager(k, A):
    """Kornspeicher ±2,1 × ±1,45 auf Steinfüßen, Rampe, Karren, Garben"""
    platz(k, (0, 0, 0), 4.2, 2.85, mix(A.platz, 0x8a8a4a, .15), n=14); [dreh(k, [A.stein[2], A.stein[0], A.stein[1]], [(.16, 0), (.11, .24), (.22, .27), (.16, .36), (0, .36)], 7, p=(x, 0, z)) for x in (-1.5, -.55, .4) for z in (-1.05, -.05)]; k.box(A.holz, (-.55, .34, -.55), (2.5, .12, 1.45), b=0); t, f = bau(k, A, (-.55, .44, -.55), 2.35, 1.3, .92, 0, 0, 1, None, 0, wand=A.wand0); z = .11; k.box(EICHE3, (-.55, .48, z), (.66, .76, .02), b=0); [rel(k, EICHE2, (-.55 + e * .17, .48, z), .32, .75, .05) for e in (1, -1)]; akzent(k, A, (-.55, 1.33, z), 1.1, .5); k.add([(-.9, .44, .18), (-.2, .44, .18), (-.15, .02, 1.0), (-.95, .02, 1.0), (-.9, .36, .18), (-.2, .36, .18)], [(0, 3, 2, 1), (1, 2, 5), (0, 4, 3)], 0xa97a48); [k.box(A.holz, (-.55, .44 - .07 * i * 1.3 - .03, .28 + i * .16), (.74, .05, .05), b=0) for i in range(5)]
    [A.fenster(k, (x, .8, z), .26, .26, 0) for x in (-1.35, .28)]; karren(k, (1.55, 0, .55), .35, 1.0); [dreh(k, [HALM2, ROPE, HALM], [(.15, 0), (.07, .26), (.08, .32), (.19, .58), (0, .6)], 7, p=p) for p in ((1.25, 0, -.75), (1.65, 0, -.6), (1.45, 0, -1.1), (1.9, 0, -1.0))]; [sack(k, p) for p in ((-1.75, 0, .65), (-1.5, 0, .8), (-1.62, .3, .72))]; fass(k, (.35, 0, .7)); kiste(k, (.75, 0, .85), .34, .2); fahne(k, (-2.0, 0, 1.2), 1.6, .55, .36); huhn(k, (.1, 0, 1.2), .8); huhn(k, (-1.2, 0, 1.25), 2, 0xb5744a)
def holzplatz(k, A):
    """Holzfällerhütte ±2,1 × ±1,45: Schuppen, Sägebock, Stämme"""
    platz(k, (0, 0, 0), 4.2, 2.85, 0xc79a5e, n=14); t, f = bau(k, A, (-1.0, 0, -.6), 1.9, 1.3, .85, 0, 0, 2, 1.3 * A.steil * .78, .2, wand=A.wand0); A.tuer(k, (-1.3, .1, .06), .5, .82, 0); A.fenster(k, (-.55, .45, .06), .3, .34, 0); akzent(k, A, (-1.3, 1.02, .06), .85, .42); rauchstelle(k, A, (-.5, t + .2, -.95), f - t - .1, (-.2, 0, .5)); holzstoss(k, (1.1, 0, -.75), 5, 1.5, PI / 2, .14, 3); bretterstapel(k, (.25, 0, .85), 6, .55, 1.1, .1); saegebock(k, (1.25, 0, .65), .15, 1.5); k.cyl(0x8a5f38, (-1.35, 0, .85), .2, .26, 8); k.beam(EICHE2, (-1.3, .26, .85), (-1.05, .68, .8), .045, .045, 0); k.box(STAHL, (-1.36, .26, .85), (.18, .13, .05), (0, 0, -.5), b=0); [k.box(0xe0bd8c, (-1.35 + math.sin(a) * .38, 0, .85 + math.cos(a) * .32), (.1, .07, .22), (0, a * 2, 0), b=0) for a in range(6)]; fahne(k, (-2.0, 0, 1.1), 1.5, .5, .32); [dreh(k, [EICHE, 0xe0bd8c], [(.17, 0), (.14, .2), (0, .21)], 7, p=(x, 0, z)) for x, z in ((1.95, 1.1), (.55, -1.2))]
def steinbruch(k, A, marmor=False):
    """Steinbruch/Mine ±2,1 × ±1,45: Felsen mit Stollen, Haspel, Lore, Erz"""
    platz(k, (0, 0, 0), 4.2, 2.85, mix(A.platz, FELS2, .5), n=14); C = (MARMOR2, MARMOR3, 0xd8ccb8) if marmor else (FELS, FELS3, 0x8d8a84); [felswand(k, p, d, C, n) for p, d, n in (((-1.35, 0, -.85), (1.25, 1.35, 1.0), 5), ((-.5, 0, -.9), (1.35, 1.95, .95), 7), ((.4, 0, -.9), (1.05, 1.2, .85), 5), ((-1.75, 0, -.2), (.6, .5, .6), 3), ((.95, 0, -.8), (.6, .5, .55), 2), ((.35, 0, -.35), (.5, .32, .4), 2))]; [stein(k, (x, 0, z), (.2, .15, .18)) for x, z in ((.1, .1), (-1.35, .25), (.5, .2), (-.15, .45))]
    flach(k, 0x1f1814, (-.75, 0, -.28), .66, .88); [balken(k, (-.75 + e * .4, 0, -.24), (-.75 + e * .36, .95, -.24), .15, A.holz) for e in (1, -1)]; balken(k, (-1.3, 1.0, -.22), (-.2, 1.0, -.22), .18, A.holz); wappen(k, (-.75, 1.05, -.1), .17, zeichen=A.zeichen); [k.beam(EISEN, (-.75 + e * .14, .04, -.25), (-.5 + e * .14, .04, 1.1), .03, .03, 0) for e in (1, -1)]; [k.box(EICHE, (-.72 + i * .055, 0, -.05 + i * .25), (.5, .04, .09), b=0) for i in range(5)]
    with k.at((-.55, .05, .75), .18): k.box(EICHE2, (0, .14, 0), (.42, .3, .56), b=.02); [rad_(k, (e * .2, .1, z), .1, n=6, t=.03) for e in (1, -1) for z in (.17, -.17)]; [k.rock(GOLD if not marmor else MARMOR, (k.R(-.1, .1), .46, k.R(-.16, .16)), .13, 7) for _ in range(5)]
    [k.beam(A.holz, (1.35 + a * .42, 0, -.35 + b * .32), (1.35 + a * .05, 1.5, -.35 + b * .05), .1, .1, 0) for a in (1, -1) for b in (1, -1)]; k.rod(EICHE2, (.95, .85, -.35), (1.75, .85, -.35), .09, 7); k.beam(ROPE, (1.35, .85, -.35), (1.35, .35, -.35), .025, .025, 0); dreh(k, EICHE2, [(.1, .2), (.13, .38), (0, .36)], 7, p=(1.35, 0, -.35)); spitzdach(k, (1.35, 1.35, -.35), .72, .62, n=4, deck=A.deck[0].neu(la=.26, br=.28)); [stein(k, (1.1 + i * .33, 0, .85 - (i % 2) * .1), (.3, .24, .28), MARMOR if marmor else None) for i in range(3)]; stein(k, (1.3, .23, .82), (.3, .22, .26), MARMOR2 if marmor else FELS2); [k.rock(GOLD, p, .14, 7) for p in ((.95, .5, -.78), (.35, .33, -.33), (-1.75, .5, -.18))] if not marmor else None; k.beam(EICHE2, (-1.5, 0, .75), (-1.3, .7, .6), .045, .045, 0); k.beam(STAHL, (-1.5, .66, .6), (-1.12, .68, .64), .05, .05, 0); fahne(k, (1.95, 0, 1.2), 1.5, .5, .32); kiste(k, (-1.7, 0, 1.1), .3, .2); mastlaterne(k, (.2, 0, 1.2), .8)
def wachturm(k, A, stufe=0):
    """Wachturm 3 × 3: 0 = Holzgerüst mit Leiter, 1 = Steinturm mit auskragender Stube"""
    platz(k, (0, 0, 0), 2.8, 2.8, mix(A.platz, 0x7f9a4a, .35))
    if not stufe: sockel(k, 1.7, 1.7, .34, c=(*A.stein, A.stein[0])); s = turm_holz(k, A, (0, .2, 0), 1.25, 1.85, 1.1); banner(k, (-.25, 2.45, .78), .36, .75, zeichen=A.zeichen); fahne(k, (0, s - .1, 0), .55, .5, .32); palisade(k, (-1.35, -1.2), (-1.35, .9), .5); palisade(k, (1.35, -1.2), (1.35, .3), .5)
    else: y, s = turm(k, A, (0, 0, -.1), 1.45, 2.75, .7, 1.35, 0, so=.4, over=.24); A.tuer(k, (0, .18, .62), .56, .95, 0); [A.fenster(k, (e * .38, y + .15, .74), .28, .36, 0) for e in (1, -1)]; fenster_schlitz(k, (0, 1.95, .62), .14, .42, 0, A.stein[1]); banner(k, (-.42, 2.5, .64), .28, .8, zeichen=A.zeichen); banner(k, (.42, 2.5, .64), .28, .8, zeichen=A.zeichen); fahne(k, (0, s - .1, -.1), .55, .5, .32); fackel(k, (.42, 0, .85)); steinmaeuerchen(k, (-1.3, .9), (-.5, 1.3), c=A.stein)
    waffenstaender(k, (-.85, 0, .75) if stufe else (.95, 0, .85), .3 if stufe else -.5); fass(k, (1.1, 0, .55) if stufe else (-1.05, 0, .55)); kiste(k, (1.1, 0, 1.0) if stufe else (.55, 0, 1.25), .3, .2); anker(k, 'laterne', (.55, 0, 1.15), 1.0); anker(k, 'zier', (0, s + (.5 if stufe else .45), 0), .6); anker(k, 'schlot', (-.45, s - (1.5 if stufe else 1.6), -.55), 1.0, .11); anker(k, 'kessel', (.95, 0, -.85), .65)
def burg(k, A, rund=True, palas=True):
    """Burg ±3: Mauerring, vier Ecktürme, Torbau, Palas mit Bergfried"""
    platz(k, (0, 0, 0), 6, 6, A.platz, n=18); R = 2.2; h = 1.5
    for (x0, z0), (x1, z1), ry in (((-R, -R), (R, -R), PI), ((-R, -R), (-R, R), -PI / 2), ((R, -R), (R, R), PI / 2)):
        with k.at(((x0 + x1) / 2, 0, (z0 + z1) / 2), ry): A.wand(k, (0, 0, 0), 2 * R, h, .5); zinnen(k, 2 * R - 1, .5, h, c=A.stein[1], seiten=(0,))
    for e in (1, -1):
        with k.at((e * 1.45, 0, R)): A.wand(k, (0, 0, 0), 1.3, h, .5); zinnen(k, 1.2, .5, h, c=A.stein[1], seiten=(0,))
    for x in (1, -1):
        for z in (1, -1): y, s = turm(k, A, (x * R, 0, z * R), 1.25, 2.25, .55, 1.2, 0 if z > 0 else 1, rund=rund); z > 0 and banner(k, (x * R, 1.9, z * R + .62), .36, 1.0, zeichen=A.zeichen); fahne(k, (x * R, s - .1, z * R), .55, .5, .32)
    t, f = bau(k, A, (0, 0, R + .1), 1.15, 1.75, 1.5, .5, PI / 2, 0, 1.15, .0); k.box(0x241a14, (0, 0, R + .68), (.9, 1.25, .03), b=0); O = bogenlinie(.95, 1.35); [leiste(k, mix(A.stein[1], A.stein[0], k.R(0, .6)), (a[0], a[1], R + .68), (b[0], b[1], R + .68), .2, .1) for a, b in zip(O, O[1:])]; [k.beam(EISEN, (x, .0, R + .74), (x, 1.3 - abs(x) * .7, R + .74), .045, .03, 0) for x in (-.3, -.1, .1, .3)]; [k.beam(EISEN, (-.42, y, R + .74), (.42, y, R + .74), .045, .03, 0) for y in (.35, .75)]; wappen(k, (0, t + .2, R + .82), .24, zeichen=A.zeichen); [A.fenster(k, (e * .5, 1.7, R + .74), .24, .3, 0) for e in (1, -1)]; treppe(k, (0, 0, R + .7), 1.3, 1, c=A.stein[1])
    if palas:
        t, f = bau(k, A, (.15, 0, -.75), 2.9, 1.8, 2.0, .8, 0, 0, 1.75, .3); [A.fenster(k, (x, 2.36, .22), .34, .38, 0) for x in (-.1, .55, 1.2)]; y, s = turm(k, A, (-1.0, 0, -.25), 1.35, 3.6, .75, 1.55, 0, so=.4, over=.26); [A.fenster(k, (-1.0 + e * .32, y + .15, .53), .24, .36, 0) for e in (1, -1)]; banner(k, (-1.0, 3.3, .46), .55, 1.2, zeichen=A.zeichen); fahne(k, (-1.0, s - .1, -.25), .7, .6, .38); rauchstelle(k, A, (1.1, t + .4, -1.25), f - t + .1, (1.0, 0, 1.0)); A.tuer(k, (.4, .1, .18), .7, 1.0, 0); anker(k, 'uhr', (-1.0, 1.75, .46), .22); anker(k, 'zier', (1.2, f + .06, -.75)); anker(k, 'schlot', (.5, t + .5, -1.35), 1.7, .17); strohmann(k, (.9, 0, .95)); fass(k, (-.6, 0, .9)); karren(k, (-.9, 0, 1.3), 1.0, .7, 'heu')
    [anker(k, 'laterne', (x, 0, 2.93), 1.0) for x in (-.85, .85)]; anker(k, 'kessel', (1.3, 0, .9), .9)
def mauer_a(k, A=None, h=.72, t=.44, c=FELS, c2=(FELS2, FELS3, 0xb0a698), ck=FELS2, art='block', sockel_=.1, band=None, steine=5, zh=.2, bh=.2):
    """Mauerstück (Arm x 0 … 0,75): wird im Spiel gebogen und zerschnitten, Steine und Zinnen wiederholen sich deshalb nahtlos alle 0,375. t = Dicke, art = Zinnenform (block, spitz, rund, stufe, schwalbe, pfahl)"""
    k.ao, k.aos = .6, .35
    for z in (1, -1):
        with k.at((.375, 0, 0), 0 if z > 0 else PI):
            if art == 'pfahl': [dreh(k, [k.pick(c2), 0xd9b27c], [(.1, 0), (.1, h + .1), (0, h + .28)], 5, p=(-.28 + i * .1875, 0, t / 2 - .07)) for i in range(4)]; flach(k, c, (0, 0, t / 2 - .1), .75, h); faces(k, [(-.375, h, t / 2 - .05), (.375, h, t / 2 - .05), (.375, h, 0), (-.375, h, 0)], [(0, 1, 2, 3)], [rgb(c)]); continue
            faces(k, [(x, y, q) for y, q in ((0, t / 2 + .05), (.14, t / 2 + .05), (.17, t / 2), (h - .1, t / 2), (h - .08, t / 2 + .05), (h, t / 2 + .05), (h, 0)) for x in (-.375, .375)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(6)], [tint(c, q) for q in (.82, .95, 1, .75, 1.08, 1.05)]); R = [(-.27, .2, .2), (.02, .22, .24), (.27, .2, .17), (-.14, .41, .24), (.16, .42, .22), (-.3, .42, .1)][:steine]; [rel(k, mix(c, k.pick(c2), k.R(.3, 1)), (x, y, t / 2), w, .17, .035) for x, y, w in R]; band is not None and flach(k, band, (0, h - .09, t / 2 + .055), .75, .08, m='t' if band == T else 'v')
            for x in (-.1875, .1875):
                if art == 'block': k.box(tint(ck, k.R(.94, 1.06)), (x, h, t / 2 - .035), (bh, zh, .12), b=0)
                else:
                    with k.at((x, h, t / 2)): _zinne(k, art, ck, bh, zh)
def _zinne(k, art, c, s, h, t=.1):
    U = {'spitz': [(-.5, 0), (.5, 0), (.5, .6), (0, 1.1), (-.5, .6)], 'rund': [(-.5, 0), (.5, 0), (.42, .6), (.2, .95), (-.2, .95), (-.42, .6)], 'stufe': [(-.6, 0), (.6, 0), (.6, .4), (.36, .4), (.36, .75), (.14, .75), (.14, 1.1), (-.14, 1.1), (-.14, .75), (-.36, .75), (-.36, .4), (-.6, .4)], 'schwalbe': [(-.5, 0), (.5, 0), (.5, 1.1), (0, .65), (-.5, 1.1)]}[art]; m = len(U); faces(k, [(a * s, b * h, .02 - z) for z in (0, t) for a, b in U], [tuple(range(m)), tuple(reversed(range(m, 2 * m)))] + [(a, m + a, m + (a + 1) % m, (a + 1) % m) for a in range(1, m)], [rgb(c), tint(c, .9)] + [tint(c, 1.12)] * (m - 1))
def mauer_c(k, A, w=.6, h=.84, dh=.36, c=FELS, wand=None, spitze=None, rang=0):
    """Mauerpfosten ±0,4: kleiner Turm mit Dach (spitze(k, y) ersetzt das Dach)"""
    k.ao = .6; k.aos = .5; k.box(tint(c, .9), (0, 0, 0), (w + .14, .15, w + .14), b=.03); (wand or (lambda k, p, w, h, d: mauer(k, p, w, h, d, 7, c, c2=(A.stein[1], A.stein[2]), ce=A.stein[1])))(k, (0, .1, 0), w, h - .1, w); k.box(A.holz, (0, h, 0), (w + .12, .08, w + .12), b=.015); spitze(k, h + .08) if spitze else spitzdach(k, (0, h + .06, 0), (w + .12) / 2 + .0, dh, n=4, deck=A.deck[rang].neu(la=.2, br=.24), spitze=False, R=lambda f: ((w + .14) / 2) * f) ; spitze or knauf(k, GOLD, (0, h + .06 + dh, 0), .05)
def tor(k, A, arm, h=2.0, h2=.62, dh=1.0, wand=None, bogen='rund', oben=None, bh=1.28, rang=0, tb=.92, tiefe=1.25, tuerc=EICHE2, turm_=None):
    """Stadttor ±2,25 × ±0,82: zwei Türme, Gang darüber, Mauerstümpfe aus arm(k) (dieselbe Funktion wie das Mauerstück), bewegliches Teil 'door'. oben(k, y) = Aufbau über dem Durchgang, turm_(k, x) ersetzt die Türme"""
    for e in (0, PI):
        with k.at((0, 0, 0), e):
            with k.at((1.5, 0, 0)): arm(k)
    k.ao, k.aos = .9, .74
    for e in (1, -1):
        x = e * 1.25
        if turm_: turm_(k, x); continue
        (wand or A.wand)(k, (x, 0, 0), tb, h, tiefe); k.box(tint(A.stein[0], .9), (x, 0, 0), (tb + .1, .24, tiefe + .12), b=.03); k.box(A.holz, (x, h - .02, 0), (tb + .1, .12, tiefe + .2), b=.02); A.wand2(k, (x, h + .08, 0), tb + .04, h2, tiefe + .12)
        with k.at((x, h + .06 + h2, 0)): {'sattel': lambda: A.dach(k, (0, 0, 0), tiefe + .1, tb + .06, dh, rang, PI / 2, .1, .1, fach=False), 'walm': lambda: walmdach(k, (0, 0, 0), tiefe + .1, tb + .06, dh, PI / 2, .12, A.deck[rang], lang=.18, grat=A.dachart.get('rand')), 'zinnen': lambda: zinnen(k, tb + .06, tiefe + .1, 0, c=A.stein[1])}[getattr(A, 'tordach', 'sattel') if not A.form else getattr(A, 'tordach', 'walm')]()
        for q in (1, -1): [A.fenster(k, (x + w * .2, h + .2, q * (tiefe / 2 + .07)), .22, .28, 0 if q > 0 else PI) for w in (1, -1)]; banner(k, (x, h - .12, q * (tiefe / 2 + .02)), .44, 1.0, 0 if q > 0 else PI, zeichen=A.zeichen)
        fahne(k, (x, h + h2 + dh - .1, 0), .7, .55, .34)
    yb = bh + .5
    for q in (1, -1): bogenwand(k, (0, 0, q * .42), 1.62, yb, .3, 1, 1.52 if bogen == 'flach' else 1.5, bh + .06, bogen, A.stein[0], A.stein[1], 0 if q > 0 else PI, kaempfer=False, deckel=False); wappen(k, (0, yb - .22, q * .59), .19, 0 if q > 0 else PI, zeichen=A.zeichen)
    k.box(tint(A.holz, 1.15), (0, yb - .04, 0), (1.62, .1, 1.1), b=0); oben(k, yb + .06) if oben else [zinnen(k, 1.5, 1.12, yb + .05, c=A.stein[1], seiten=(0, 2), h=.22)]
    with k.part('door', (0, 0, 0)): k.box(EICHE3, (0, 0, 0), (1.5, 1.17, .05), b=0); [[rel(k, tuerc, (-.75 + 1.5 * (i + .5) / 8, 0, q * .025), .18, 1.18, .03, 0 if q > 0 else PI) for i in range(8)] for q in (1, -1)]; [[rel(k, EISEN, (0, y, q * .05), 1.48, .08, .02, 0 if q > 0 else PI) for y in (.22, .85)] for q in (1, -1)]; [knauf(k, GOLD, (e * .14, .55, .06), .04) for e in (1, -1)]
def volk(f, A, uniq, **anders):
    """Alle Gebäude eines Volkes aus der Bauart A: gibt das Verzeichnis für bauen(f, …) zurück. uniq(k) = Sonderbau, anders = eigene Funktionen für einzelne Gebäude, z. B. temple_1=lambda k: …, fhome_2_c=…, hall_2=…, walls_a=… (Name ohne n<f>_ bzw. _<f>)"""
    G = {'arms_0': schmiede, 'know_0': wissen, 'siege_0': werkstatt, 'harbor_0': hafen, 'store_0': lager, 'wood_0': holzplatz, 'stone_0': steinbruch, 'castle_0': burg, 'walls_a': lambda k, A: mauer_a(k, c=A.stein[0], c2=A.stein[1:], ck=A.stein[1]), 'walls_c': mauer_c, **{f'{n}_{s}': (lambda b, s: lambda k, A: b(k, A, s))(b, s) for n, b in (('barracks', kaserne), ('range', schiessstand), ('stable', stall), ('market', markt), ('temple', tempel), ('tower', wachturm)) for s in (0, 1)}}; arm = anders.get('walls_a') or (lambda k: G['walls_a'](k, A)); G['gates'] = lambda k, A: tor(k, A, arm)
    O = {f'fhome_{f}_{s}{z}': anders.get(f'fhome_{s}{z}') or (lambda s, v: lambda k: haus(k, A, s, v))(s, v) for s in range(3) for v, z in enumerate(('', '_b', '_c'))}; O.update({f'hall_{s}_{f}': anders.get(f'hall_{s}') or (lambda s: lambda k: halle(k, A, s))(s) for s in range(3)}); O[f'uniq_{f}'] = uniq; O.update({f'n{f}_{n}': anders.get(n) or (lambda b: lambda k: b(k, A))(b) for n, b in G.items()}); return O
