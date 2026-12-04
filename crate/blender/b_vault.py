# Crate & Caliber – geheimer Waffenraum hinter dem Büro → crate/assets/vault.glb (Logik: crate/js/vault.js)
#   vault        Innenausbau eines Rohbau-Raums 4,0 × 3,0 m (Höhe ≥ 2,6 m). Ursprung = Raummitte am Boden, Tür-/Bürowand bei −y (= three.js +z).
#                Wandverkleidung 2,5 cm vor dem Rohbau (unten Stahlblech mit Riffelblech-Sockel, Handlauf-Profil, oben Lochblech, C-Pfosten),
#                Decke mit Rasterprofilen, 2 LED-Paneele (light_vault_0/1), Lüftungsgitter, Rauchmelder, Kamera, Kabelrinne mit Kabeln,
#                Epoxidboden mit Kratzern/Abrieb, Schwenkbereich wird vom Türmodell markiert.
#                2 verglaste Waffenschränke (je 4 Reihen, Marken hook_0..7 = Auflage-Linie der Reihe, Props cab, w, h; Glastüren als Teile
#                cab<i>_wl / cab<i>_wr, Achse z, open), Munitions-/Aufsatzregal (Marken slot_<ebene>_<fach>, Props w, d, h), Westenständer
#                (Marken vest_0..3 = Haken der Bügel, Props w, h), Geldkäfig mit Halbpalette (Marke m_cash, Props w, d, h) und zwei Geldkassetten
#                (Deckel als Teile box_lid_0/1), Reinigungstisch, Luftentfeuchter, Feuerlöscher, Schilder.
#                Bürowand (−y) als Streifen front_lo_<i>/front_hi_<i> (0,125 m breit): das Spiel blendet die Streifen vor der Türöffnung aus.
#                Teil shell: eigene Außenwände + Dach (nur Ersatzplatz ohne Hallen-Marken, mit eigener Kollision).
#                col-Quader mit Prop grp (cab0, cab1, cage, shelf, vest, bench, wall, ceil) → Besitzer im Spiel.
#   vault_door   Geheimtür in der Wandöffnung 1,0 × 2,1 m (Ursprung Mitte Öffnung am Boden, Wandmitte; Büro bei −y). Nennwandstärke t = 0,24:
#                Teil leaf (Bücherregal-Türblatt, Drehpunkt hintere Ecke rechts, Achse z, öffnet in den Raum) mit Kind-Teil book (Schalter-Buch,
#                kippt um die untere Vorderkante, Achse x), Teil casing_o (Holz-Zarge mit Kranzgesims im Büro, Ursprung Büro-Wandfläche),
#                casing_v (Stahlzarge, Schwenkbereich am Boden, Kabelrohr – Ursprung Raum-Wandfläche), reveal (Leibungsbleche + Schwelle,
#                das Spiel skaliert es auf die echte Wandstärke). Marke m_book (Buchrücken-Mitte).
#   /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python crate/blender/b_vault.py [-- --nopreview]
#   danach (aus crate/): node tools/compress.mjs assets/vault.glb
import os
_B = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'b_bench.py'); _S = open(_B).read()
exec(compile(_S[:_S.index('# @@ENDE_HILFEN')], _B, 'exec'))          # core.py + Hilfen (Kit, col, text_bm, ao …)

PI = math.pi
PAL.update({
    'vault_panel':  ('#4d5754', .55, .5),    # Wandblech unten (graugrün)
    'vault_perf':   ('#79817e', .5, .55),    # Lochblech oben
    'vault_hole':   ('#121415', .9, 0),      # Löcher (dunkel)
    'vault_post':   ('#2d3236', .5, .55),    # C-Profile, Leisten, Regalböden
    'vault_tread':  ('#858b8f', .42, .75),   # Riffelblech
    'vault_floor':  ('#5b6063', .62, .05),   # Epoxidboden
    'vault_scuff':  ('#3d4143', .8, 0),      # Abrieb, Reifen-/Schuhspuren
    'vault_ceil':   ('#a4a8aa', .7, .1),     # Deckenplatten
    'vault_cab':    ('#262b2f', .45, .55),   # Waffenschrank (Pulverbeschichtung)
    'vault_felt':   ('#2b4a36', .95, 0),     # grüner Filz
    'vault_peg':    ('#454b50', .5, .5),     # Lochblech im Schrank
    'vault_led':    ('#eef5ff', .3, 0),      # LED-Paneel (leuchtet)
    'vault_ledg':   ('#3dff7a', .3, 0),      # kleine Kontroll-LED
    'vault_galv':   ('#8d949a', .42, .8),    # verzinkt (Geldkäfig)
    'vault_wire':   ('#a3a9ae', .38, .85),   # Drahtgitter
    'vault_pallet': ('#b48c5a', .85, 0),     # Halbpalette
    'vault_box':    ('#5b6a78', .45, .45),   # Geldkassette
    'vault_mat':    ('#2f5642', .9, 0),      # Reinigungsmatte
    'vault_oil':    ('#c99a2a', .25, 0),     # Öl in der Flasche
    'vault_rag':    ('#b9a98c', .95, 0),     # Putzlappen
    'vault_wood':   ('#6e4528', .62, 0),     # Bücherregal
    'vault_wood_d': ('#4b2e19', .65, 0),
    'vault_bk_r':   ('#7a2622', .75, 0),     # Buchrücken
    'vault_bk_b':   ('#273a57', .75, 0),
    'vault_bk_g':   ('#2c4a35', .75, 0),
    'vault_bk_t':   ('#a8895a', .8, 0),
    'vault_bk_k':   ('#232120', .7, 0),
    'vault_bk_c':   ('#d6cbaf', .85, 0),
    'vault_bk_o':   ('#a35a2a', .75, 0),
    'vault_gold':   ('#c9a24a', .35, .8),    # Goldprägung
    'vault_leather':('#5e1714', .55, 0),     # Schalter-Buch (Leder, abgegriffen)
    'vault_vest':   ('#3a3f2e', .85, 0),     # Westen-Platzhalter (nur Deko-Teile: Helme)
    'vault_hyd':    ('#d9dcde', .5, .1),     # Luftentfeuchter
})
EMIT.update({'vault_led': 2.6, 'vault_ledg': 2.0})

# ---------------------------------------------------------------- Maße
RX, RY, RH = 2.0, 1.5, 2.6          # Rohbau innen: ±x, ±y, Deckenhöhe
GAP, PT = .025, .02                 # Abstand der Verkleidung zum Rohbau, Blechstärke
XL, XR, YB, YF = -RX + GAP + PT, RX - GAP - PT, RY - GAP - PT, -RY + GAP + PT   # Verkleidungs-Sichtflächen
LC = 2.55                           # Unterkante Decke
ZK, ZL, ZR = .12, 1.05, 1.10        # Sockel bis, Unterblech bis, Handlauf bis
STRIP = .125                        # Streifenbreite der Bürowand
CABS = ((-1.20, 0), (.28, 1))       # Waffenschränke: Mitte x, Nummer
CW, CD, CH = 1.40, .50, 2.05
CYF = YB - CD                       # Vorderkante Schrank
ROWS = (.20, .62, 1.04, 1.46)       # Auflage-Linie der Waffen je Reihe
CAGE = (1.04, XR, .30, YB, 2.2)     # Geldkäfig x0, x1, y0, y1, Höhe
SHELF = (XL, -1.52, -.80, .15)      # Regal x0, x1, y0, y1
LEVELS = (.12, .56, 1.00, 1.44, 1.88)
VEST_X, VEST_Y, VEST_Z = XR - .28, (-.50, -.28, -.06, .16), 1.82
BENCH = (1.42, XR, -1.45, -.70)     # Reinigungstisch
DOOR_W, DOOR_H, TN, DD = 1.0, 2.1, .24, .24   # Öffnung, Nennwandstärke, Türblatt-Tiefe
WC = DOOR_W - .02                   # lichte Breite zwischen den Leibungsblechen
LEAF_W = WC - .035                  # Türblatt (Spalt auf der Schlossseite, damit die Vorderkante beim Schwenken frei läuft)
HINGE = (WC / 2, -TN / 2 + DD)      # Drehpunkt (hintere Ecke rechts)

# ---------------------------------------------------------------- kleine Hilfen
def dots(pts, o, u, v, s, n):
    """Kleine Quadrate (Löcher) in der Ebene o + a·u + b·v, Normale n."""
    o, u, v, n = map(Vector, (o, u, v, n)); bm = bmesh.new()
    for a, b in pts:
        c = o + u * a + v * b
        f = bm.faces.new([bm.verts.new(c + u * dx + v * dy) for dx, dy in ((-s, -s), (s, -s), (s, s), (-s, s))])
        f.normal_update()
        if f.normal.dot(n) < 0: f.normal_flip()
    return bm

def wbox(W, a0, a1, z0, z1, d0, d1):
    """Quader in Wandkoordinaten: a entlang der Wand, d von der Sichtfläche in den Raum (negativ = dahinter)."""
    o, u, n = W['o'], W['u'], W['n']
    p0 = o + u * a0 + n * d0; p1 = o + u * a1 + n * d1
    return BX(min(p0.x, p1.x), max(p0.x, p1.x), min(p0.y, p1.y), max(p0.y, p1.y), z0, z1)

WALLS = {
    'back':  {'o': Vector((XL, YB, 0)), 'u': Vector((1, 0, 0)), 'n': Vector((0, -1, 0)), 'L': XR - XL},
    'left':  {'o': Vector((XL, YF, 0)), 'u': Vector((0, 1, 0)), 'n': Vector((1, 0, 0)), 'L': YB - YF},
    'right': {'o': Vector((XR, YB, 0)), 'u': Vector((0, -1, 0)), 'n': Vector((-1, 0, 0)), 'L': YB - YF},
    'front': {'o': Vector((XR, YF, 0)), 'u': Vector((-1, 0, 0)), 'n': Vector((0, 1, 0)), 'L': XR - XL},
}

def lining(k, W, a0, a1, z0=0.0, z1=LC, seed=1, posts=True, cornice=True):
    """Wandverkleidung zwischen a0..a1 (Wandkoordinate) und z0..z1: Riffelblech-Sockel, Unterblech, Handlauf-Profil, Lochblech, Pfosten."""
    rnd = random.Random(seed); o, u, n = W['o'], W['u'], W['n']
    up = Vector((0, 0, 1))
    def seg(za, zb): return max(z0, za), min(z1, zb)
    za, zb = seg(0, ZK)
    if zb > za:
        k(wbox(W, a0, a1, za, zb, -PT, .004), 'vault_tread')
        pts = [(a, z) for a in frange(a0 + .03, a1 - .02, .05) for z in frange(.025, ZK - .02, .035) if za < z < zb]
        if pts: k(dots(pts, o + n * .0045, u, up, .006, n), 'vault_post')
    za, zb = seg(ZK, ZL)
    if zb > za: k(wbox(W, a0, a1, za, zb, -PT, 0), 'vault_panel')
    za, zb = seg(ZL, ZR)
    if zb > za: k(wbox(W, a0, a1, za, zb, -PT, .014), 'vault_post', bev=(.003, 1) if a1 - a0 > .2 else None)
    za, zb = seg(ZR, 2.45)
    if zb > za:
        k(wbox(W, a0, a1, za, zb, -PT, 0), 'vault_perf')
        pts = [(a, z) for a in frange(a0 + .03, a1 - .02, .06) for z in frange(ZR + .06, 2.40, .06) if za + .01 < z < zb - .01]
        if pts: k(dots(pts, o + n * .0008, u, up, .0085, n), 'vault_hole')
    za, zb = seg(2.45, LC)
    if zb > za and cornice: k(wbox(W, a0, a1, za, zb, -PT, .02), 'vault_post')
    # Fugenleisten / C-Pfosten je volle Meter
    if posts:
        for a in frange(math.ceil((a0 + .01) * 1.0), a1 - .01, 1.0):
            if a0 + .02 < a < a1 - .02: k(wbox(W, a - .025, a + .025, max(z0, 0), min(z1, LC), 0, .012), 'vault_post', bev=(.003, 1))
    # Nieten an den Blechstößen, Kratzer im Unterblech
    for a in frange(a0 + .06, a1 - .04, .5):
        for z in (ZK + .04, ZL - .04, ZR + .05, 2.4):
            if z0 < z < z1: k(move(CY(.006, .004, (0, 0, 0), 'Z', seg=6), tuple(o + u * a + n * .002 + up * z)), 'vault_post')
    for i in range(int((a1 - a0) * 2)):
        a = rnd.uniform(a0 + .05, a1 - .05); z = rnd.uniform(.2, .9)
        if z0 < z < z1: k(dots([(a, z)], o + n * .0006, u, up, rnd.uniform(.01, .03), n), 'vault_scuff')

def strip_parts(r):
    """Bürowand als Streifen (Teile): unten bis 2,15 m und oben (Sturz) getrennt."""
    W = WALLS['front']; out = []
    n = int(round((XR - XL) / STRIP)); sw = (XR - XL) / n
    for i in range(n):
        a0, a1 = i * sw, (i + 1) * sw
        for part, z0, z1 in (('front_lo_%d' % i, 0, 2.15), ('front_hi_%d' % i, 2.15, LC)):
            k = Kit(part); lining(k, W, a0, a1, z0, z1, seed=100 + i, posts=(i % 8 == 0 and i > 0))
            x = W['o'].x - (a0 + a1) / 2
            o = k.done('vault.' + part, r, pivot=(x, YF, z0), part=part, strip=1, x0=round(W['o'].x - a1, 4), x1=round(W['o'].x - a0, 4))
            out.append(o)
    return out

# ---------------------------------------------------------------- Raum
def build_room():
    r = root('vault', kind='vault', w=2 * RX, d=2 * RY, h=RH, lc=LC, gap=GAP + PT, yf=YF)
    k = Kit('vroom'); rnd = random.Random(7)
    # Boden: Epoxid, Randfuge, Abrieb, Ablauf
    k(BX(XL - .02, XR + .02, YF - .02, YB + .02, .003, .011), 'vault_floor', bev=(.003, 1))
    for i in range(70):
        x, y = rnd.uniform(XL + .1, XR - .1), rnd.uniform(YF + .1, YB - .1)
        k(disc(rnd.uniform(.02, .07), .0115, 9, x, y, rnd.uniform(.3, 1), .3, seed=i), 'vault_scuff')
    for i in range(14):   # Schleifspuren vor den Schränken
        x = rnd.uniform(-1.8, .9); k(dots_z([(x, rnd.uniform(.55, .85))], .0118, rnd.uniform(.08, .25), .006, rnd.uniform(-.2, .2)), 'vault_scuff')
    k(CY(.09, .004, (.15, .45, .012), seg=16), 'vault_post'); k(dots_z([(.15 + dx, .45) for dx in frange(-.06, .06, .024)], .0142, .006, .07), 'vault_hole')
    # Gummimatte vor den Waffenschränken
    k(BX(-1.82, .90, .36, .86, .011, .019), 'rubber', bev=(.004, 1))
    k(dots_z([(x, y) for x in frange(-1.76, .86, .08) for y in frange(.40, .82, .08)], .0195, .012, .012, .785), 'frame_dark')
    # Wände
    for nm, sd in (('back', 2), ('left', 3), ('right', 4)):
        W = WALLS[nm]; lining(k, W, 0, W['L'], seed=sd)
    # Ecken-Winkelleisten
    for x, y in ((XL, YB), (XR, YB), (XL, YF), (XR, YF)):
        k(BX(x - .02 if x > 0 else x, x if x > 0 else x + .02, y - .02 if y > 0 else y, y if y > 0 else y + .02, 0, LC), 'vault_post', bev=(.003, 1))
    # Decke: Platten, Raster, LED-Paneele, Lüftung, Rauchmelder, Kamera
    k(BX(XL, XR, YF, YB, LC, LC + .012), 'vault_ceil')
    for x in frange(-1.0, 1.0, 1.0): k(BX(x - .015, x + .015, YF, YB, LC - .012, LC), 'vault_post')
    for y in (-.75, 0.0, .75): k(BX(XL, XR, y - .015, y + .015, LC - .012, LC), 'vault_post')
    for i, (lx, ly) in enumerate(((-.9, .1), (.55, .1))):
        k(BX(lx - .64, lx + .64, ly - .19, ly + .19, LC - .035, LC - .012), 'vault_post', bev=(.006, 1))
        k(BX(lx - .6, lx + .6, ly - .15, ly + .15, LC - .038, LC - .034), 'vault_led')
        for s in (-1, 1): k(rod((lx + s * .5, ly, LC - .035), (lx + s * .5, ly, LC), .003, 5), 'chrome')
        mark('light_vault_%d' % i, (lx, ly, LC - .12), r, color='#e6efff', power=110, kind='point')
    vx, vy = 0.0, -.72
    k(BX(vx - .24, vx + .24, vy - .24, vy + .24, LC - .03, LC - .012), 'vault_post', bev=(.005, 1))
    for j in range(9): k(BX(vx - .2, vx + .2, vy - .2 + j * .05 - .008, vy - .2 + j * .05 + .008, LC - .034, LC - .028), 'vault_hole')
    k(CY(.055, .03, (.05, .62, LC - .027), seg=14), 'paint_w', bev=(.004, 1)); k(CY(.008, .003, (.05, .62, LC - .043), seg=6), 'vault_ledg')
    cam = Vector((XR - .12, YF + .12, LC - .02))
    k(CY(.045, .02, tuple(cam), seg=12), 'paint_w', bev=(.004, 1)); k(move(dome(.04, seg=12, rings=4, h=.045), tuple(cam - Vector((0, 0, .055)))), 'frame_dark')
    k(rod(cam - Vector((0, 0, .02)), cam + Vector((0, -.0, -.01)) + Vector((-.3, 0, 0)), .006), 'frame_dark')
    # Kabelrinne links oben mit Kabeln, Abgänge
    W = WALLS['left']
    k(wbox(W, .05, W['L'] - .05, 2.36, 2.38, 0, .16), 'vault_galv')
    for d0 in (0, .14): k(wbox(W, .05, W['L'] - .05, 2.38, 2.44, d0, d0 + .02), 'vault_galv')
    for i, (dd, col_) in enumerate(((.04, 'frame_dark'), (.07, 'sign_red'), (.1, 'frame_dark'), (.12, 'hazard_y'))):
        k(tube([Vector((XL + dd, y, 2.4 + .01 * (i % 2))) for y in frange(YF + .1, YB - .1, .4)], .008), col_)
    k(tube([(XL + .05, -1.2, 2.38), (XL + .03, -1.2, 2.2), (XL + .03, -1.2, 1.95)], .01), 'vault_post')     # zum Entfeuchter
    k(tube([(XL + .08, .4, 2.38), (XL + .03, .5, 2.2), (XL + .03, .5, 2.0)], .01), 'vault_post')
    # Schild über den Schränken
    k(BX(-.55, .25, YB - .008, YB, 2.12, 2.34), 'sign_y', bev=(.003, 1))
    k(move(text_bm('AUTHORIZED PERSONNEL ONLY', height=.05, width=.74, font='din'), (-.15, YB - .0095, 2.255)), 'hazard_k')
    k(move(text_bm('ALL WEAPONS MUST BE UNLOADED', height=.032, width=.7, font='din'), (-.15, YB - .0095, 2.17)), 'hazard_k')
    k.done('vault.body', r)
    # Raum-Kollision: Verkleidungen seitlich/hinten (die Bürowand rechnet das Spiel um die Öffnung herum), Decke
    for c_ in (colx(r, XL - .03, XL, YF, YB, 0, LC), colx(r, XR, XR + .03, YF, YB, 0, LC), colx(r, XL, XR, YB, YB + .03, 0, LC)): c_['grp'] = 'wall'
    colx(r, XL, XR, YF, YB, LC, LC + .05)['grp'] = 'ceil'
    return r

# ---------------------------------------------------------------- Waffenschrank
def build_cabinet(r, cx, idx):
    k = Kit('cab%d' % idx); rnd = random.Random(30 + idx)
    x0, x1, y0, y1 = cx - CW / 2, cx + CW / 2, CYF, YB
    k(BX(x0 + .03, x1 - .03, y0 + .03, y1, 0, .08), 'frame_dark', bev=(.006, 1))                       # Sockel
    for xa, xb in ((x0, x0 + .03), (x1 - .03, x1)): k(BX(xa, xb, y0, y1, .08, CH), 'vault_cab', bev=(.008, 2))
    k(BX(x0, x1, y0, y1, CH - .03, CH), 'vault_cab', bev=(.008, 2))
    k(BX(x0 - .01, x1 + .01, y0 - .01, y1, CH - .005, CH + .025), 'vault_cab', bev=(.008, 2))            # Abschlusskante
    k(BX(x0 + .03, x1 - .03, y0, y1, .08, .11), 'vault_cab'); k(BX(x0 + .03, x1 - .03, y0 + .01, y1 - .03, .11, .116), 'vault_felt')
    k(BX(x0 + .03, x1 - .03, y1 - .02, y1, .11, CH - .03), 'vault_cab')
    PB = y1 - .035
    k(BX(x0 + .035, x1 - .035, PB, y1 - .02, .14, CH - .06), 'vault_peg')
    pts = [(x, z) for x in frange(x0 + .07, x1 - .07, .045) for z in frange(.18, CH - .1, .045)]
    k(dots(pts, (0, PB - .0006, 0), (1, 0, 0), (0, 0, 1), .0055, (0, -1, 0)), 'vault_hole')
    # Reihen: Auflage-Arme (Stahl, Gummi-Hülse), Reihenschild
    n0 = idx * len(ROWS)
    for j, z in enumerate(ROWS):
        for sx in (-.36, .36):
            x = cx + sx
            k(rod((x, PB, z - .03), (x, PB - .1, z - .012), .008, 8), 'chrome')
            k(rod((x, PB - .1, z - .012), (x, PB - .115, z + .03), .008, 8), 'chrome')
            k(rod((x, PB - .02, z - .022), (x, PB - .095, z - .008), .012, 8), 'rubber')
            k(BX(x - .025, x + .025, PB - .004, PB, z - .06, z), 'vault_post', bev=(.002, 1))
        k(BX(cx - .05, cx + .05, PB - .003, PB, z - .1, z - .07), 'paper')
        k(move(text_bm('%s-%d' % ('AB'[idx], j + 1), height=.018, width=.08, font='din'), (cx, PB - .0035, z - .085)), 'hazard_k')
        mark('hook_%d' % (n0 + j), (cx, PB, z), r, cab=idx, row=j, w=round(CW - .1, 3), h=.4)
    # Innenleuchte (LED-Leiste oben), Entfeuchter-Säckchen, Schlüsselschild
    k(BX(x0 + .06, x1 - .06, y0 + .06, y0 + .085, CH - .045, CH - .035), 'vault_led')
    k(BX(cx + .45, cx + .58, y1 - .06, y1 - .035, .14, .24), 'paint_w', bev=(.006, 1))
    k(move(text_bm('DESICCANT', height=.012, width=.11, font='din'), (cx + .515, y1 - .061, .19)), 'hazard_k')
    k(BX(x0 + .1, x0 + .4, y0 - .001, y0, CH - .02, CH + .015), 'hazard_y')
    k(move(text_bm('GUN SAFE %s' % 'AB'[idx], height=.02, width=.27, font='din'), (x0 + .25, y0 - .0015, CH - .002)), 'hazard_k')
    for i in range(6):   # Kratzer an den Seiten
        z = rnd.uniform(.2, 1.8); k(dots([(rnd.uniform(y0 + .05, y1 - .05), z)], (x0 - .0006, 0, 0), (0, 1, 0), (0, 0, 1), rnd.uniform(.008, .02), (-1, 0, 0)), 'vault_galv')
    body = k.done('vault.cab%d' % idx, r)
    # Glastüren (Rahmen, Glas, Griffe, Scharniere, Schloss)
    ww = CW / 2 - .004; yd0, yd1 = y0 - .026, y0 - .002
    for side, sgn in (('wl', 1), ('wr', -1)):
        px = x0 + .002 if sgn > 0 else x1 - .002
        kw = Kit('w'); a = lambda t: px + sgn * t   # Abstand vom Scharnier
        def xs(t0, t1): return min(a(t0), a(t1)), max(a(t0), a(t1))
        xa, xb = xs(0, ww)
        k2 = kw
        k2(BX(xa, xb, yd0, yd1, .09, .15), 'vault_cab', bev=(.004, 1)); k2(BX(xa, xb, yd0, yd1, CH - .07, CH - .012), 'vault_cab', bev=(.004, 1))
        for t0, t1 in ((0, .05), (ww - .05, ww)):
            q0, q1 = xs(t0, t1); k2(BX(q0, q1, yd0, yd1, .09, CH - .012), 'vault_cab', bev=(.004, 1))
        g0, g1 = xs(.05, ww - .05); k2(BX(g0, g1, yd0 + .009, yd1 - .009, .15, CH - .07), 'glass')
        for zz in (.15, CH - .07):   # Gummidichtung
            k2(BX(g0, g1, yd0 + .006, yd1 - .006, zz - .004, zz + .004), 'rubber')
        hx = a(ww - .035)
        k2(rod((hx, yd0, .95), (hx, yd0 - .035, .97), .007, 8), 'chrome'); k2(rod((hx, yd0, 1.35), (hx, yd0 - .035, 1.33), .007, 8), 'chrome')
        k2(rod((hx, yd0 - .035, .96), (hx, yd0 - .035, 1.34), .01, 10), 'chrome')
        for zz in (.3, 1.05, 1.8):
            k2(CY(.009, .09, (a(-.002), yd1 - .012, zz), seg=10), 'vault_post')
        if sgn < 0:
            k2(CY(.014, .012, (a(ww - .07), yd0 - .002, 1.15), 'Y', seg=12), 'brass'); k2(B(.003, .002, .012, a(ww - .07), yd0 - .009, 1.144), 'frame_dark')
        k2(dots([(a(ww * .5), .9)], (0, yd0 - .0007, 0), (1, 0, 0), (0, 0, 1), .02, (0, -1, 0)), 'vault_scuff')
        o = kw.done('vault.cab%d_%s' % (idx, side), r, pivot=(px, (yd0 + yd1) / 2, 0), part='cab%d_%s' % (idx, side), axis='z',
                    open=round(-1.6 * sgn, 3), cab=idx)
        cc = col(o, ww - .01, .026, CH - .1, (px + sgn * ww / 2, (yd0 + yd1) / 2, .09 + (CH - .1) / 2)); cc['grp'] = 'cab%d' % idx
    # Kollision: hohl (Seiten, Deckel, Boden, Rückwand), damit man an die Waffen kommt
    for c_ in (colx(r, x0, x0 + .03, y0, y1, 0, CH), colx(r, x1 - .03, x1, y0, y1, 0, CH), colx(r, x0, x1, y0, y1, CH - .03, CH + .025),
               colx(r, x0, x1, y0, y1, 0, .116), colx(r, x0, x1, PB, y1, .116, CH - .03)):
        c_['grp'] = 'cab%d' % idx
    return body

# ---------------------------------------------------------------- Regal links (Munition, Aufsätze)
def build_shelf(r):
    k = Kit('shelf'); x0, x1, y0, y1 = SHELF; rnd = random.Random(55)
    for x in (x0 + .005, x1 - .035):
        for y in (y0, y1 - .03):
            k(BX(x, x + .03, y, y + .03, 0, LEVELS[-1] + .03), 'vault_post', bev=(.003, 1))
            k(dots([(z, 0) for z in frange(.05, LEVELS[-1], .05)], (x + .015, y + .015 + (-.0155 if y < 0 else .0155), 0), (0, 0, 1), (1, 0, 0), .004, (0, -1, 0) if y < 0 else (0, 1, 0)), 'vault_hole')
            k(BX(x - .01, x + .04, y - .01, y + .04, 0, .008), 'vault_post')
    for j, z in enumerate(LEVELS):
        k(BX(x0 + .01, x1, y0, y1, z - .025, z), 'vault_post', bev=(.004, 1))
        k(BX(x1 - .004, x1 + .012, y0, y1, z - .045, z + .012), 'vault_post', bev=(.003, 1))              # Vorderkante mit Kantenschutz
        k(BX(x1 + .0125, x1 + .013, y0 + .1, y0 + .3, z - .04, z - .005), 'paper')
        if j < 4:
            for i in range(2):
                yc = y0 + .0225 + .2275 + i * .455
                mark('slot_%d_%d' % (j, i), ((x0 + .01 + x1) / 2, yc, z), r, rz=PI / 2, w=.43, d=.38, h=.38)
                k(move(text_bm('%d-%d' % (j + 1, i + 1), height=.016, width=.05, font='din'), (0, 0, 0)), 'hazard_k') if False else None
    # Rückwand-Kreuzstreben, Seitenbleche
    for zb, zt in zip(LEVELS[:-1], LEVELS[1:]):
        k(rod((x0 + .02, y0 + .03, zb), (x0 + .02, y1 - .03, zt - .03), .006, 5), 'vault_post'); k(rod((x0 + .02, y1 - .03, zb), (x0 + .02, y0 + .03, zt - .03), .006, 5), 'vault_post')
    for y in (y0 + .015, y1 - .015): k(BX(x0 + .035, x1 - .035, y - .004, y + .004, .1, LEVELS[-1]), 'vault_post')
    # Deko oben: zwei Munitionskisten (olive), Reinigungskoffer
    for i, (yy, w_) in enumerate(((-.62, .3), (-.25, .3))):
        k(BX(x0 + .06, x0 + .36, yy - w_ / 2, yy + w_ / 2, LEVELS[-1], LEVELS[-1] + .18), 'case_od', bev=(.008, 2))
        k(BX(x0 + .045, x0 + .375, yy - w_ / 2 + .02, yy + w_ / 2 - .02, LEVELS[-1] + .17, LEVELS[-1] + .2), 'case_od_l', bev=(.006, 1))
        k(BX(x0 + .36, x0 + .366, yy - .08, yy + .08, LEVELS[-1] + .06, LEVELS[-1] + .12), 'stencil')
    k(BX(x0 + .05, x0 + .4, -.05, .12, LEVELS[-1], LEVELS[-1] + .12), 'case_black', bev=(.01, 2))
    k(BX(x0 + .4, x0 + .41, .0, .07, LEVELS[-1] + .05, LEVELS[-1] + .08), 'latch')
    k.done('vault.shelf', r)
    cs = [colx(r, x0, x1 + .012, y0, y1, z - .025, z) for z in LEVELS]
    cs += [colx(r, x0, x0 + .03, y0, y1, 0, LEVELS[-1]), colx(r, x0, x1, y0, y0 + .03, 0, LEVELS[-1]), colx(r, x0, x1, y1 - .03, y1, 0, LEVELS[-1])]
    cs += [colx(r, x1 - .004, x1 + .012, y0, y1, z, z + .012) for z in LEVELS[:-1]]
    for c_ in cs: c_['grp'] = 'shelf'

# ---------------------------------------------------------------- Geldkäfig mit Halbpalette und Geldkassetten
def build_cage(r):
    k = Kit('cage'); x0, x1, y0, y1, h = CAGE
    P = .04
    for x, y in ((x0, y0), (x0, y1 - P), (x1 - P, y0)):
        k(BX(x, x + P, y, y + P, 0, h), 'vault_galv', bev=(.004, 1)); k(BX(x - .015, x + P + .015, y - .015, y + P + .015, 0, .006), 'vault_galv')
    for z in (.05, 1.1, h - .03):
        k(BX(x0, x1, y0, y0 + P * .75, z, z + .03), 'vault_galv'); k(BX(x0, x0 + P * .75, y0, y1, z, z + .03), 'vault_galv')
    WS, wt = .05, .0025
    def mesh_x(xa, xb, y, za, zb):   # Drahtgitter in einer x-z-Ebene
        for x in frange(xa + WS / 2, xb - .01, WS): k(BX(x - wt, x + wt, y - wt, y + wt, za, zb), 'vault_wire')
        for z in frange(za + WS / 2, zb - .01, WS): k(BX(xa, xb, y - wt, y + wt, z - wt, z + wt), 'vault_wire')
    def mesh_y(x, ya, yb, za, zb):
        for y in frange(ya + WS / 2, yb - .01, WS): k(BX(x - wt, x + wt, y - wt, y + wt, za, zb), 'vault_wire')
        for z in frange(za + WS / 2, zb - .01, WS): k(BX(x - wt, x + wt, ya, yb, z - wt, z + wt), 'vault_wire')
    # Front: festes Feld + Tür (Schiebetür mit Vorhängeschloss), Seite
    gx = x0 + .48
    mesh_x(x0 + P, gx, y0 + .02, .08, h - .03); mesh_x(gx + .02, x1, y0 + .028, .08, h - .03)
    k(BX(gx - .01, gx + .03, y0, y0 + .04, 0, h), 'vault_galv', bev=(.004, 1))
    k(BX(gx + .02, x1, y0 + .015, y0 + .04, h - .07, h - .04), 'vault_galv')                               # Laufschiene
    for xr in (gx + .1, x1 - .12): k(CY(.018, .012, (xr, y0 + .045, h - .055), 'Y', seg=12), 'frame_dark')
    k(BX(gx + .02, gx + .05, y0 + .02, y0 + .05, .08, h - .08), 'vault_galv')
    k(BX(gx - .03, gx + .0, y0 - .02, y0 + .0, 1.05, 1.12), 'vault_galv'); k(BX(gx + .02, gx + .05, y0 - .02, y0 + .0, 1.05, 1.12), 'vault_galv')
    k(B(.05, .025, .055, gx + .01, y0 - .04, .97), 'brass', bev=(.004, 1)); k(torus(.017, .004, at=(gx + .01, y0 - .04, 1.04), seg=12, seg2=4, axis='Y'), 'chrome')
    mesh_y(x0 + .02, y0 + P, y1, .08, h - .03)
    k(BX(x0, x1, y0, y1, h - .006, h), 'vault_galv'); mesh_y_top = [k(BX(x - wt, x + wt, y0, y1, h - .004, h + .001), 'vault_wire') for x in frange(x0 + .05, x1 - .02, .1)]
    k(BX(x0 + .1, x0 + .4, y0 - .004, y0, 1.5, 1.62), 'sign_red', bev=(.002, 1))
    k(move(text_bm('CASH', height=.06, width=.26, font='impact'), (x0 + .25, y0 - .0045, 1.56)), 'paint_w')
    # Bodenmarkierung vor dem Käfig
    for i in range(8):
        xx = x0 + .03 + i * .11
        k(plate([(0, 0), (.05, 0), (.09, .05), (.04, .05)], (xx, y0 - .08, .0115), (1, 0, 0), (0, 1, 0), (0, 0, 1), 0), 'hazard_y')
    # Halbpalette
    px0, px1, py0, py1 = 1.20, 1.80, .50, 1.30
    for xx in (px0, (px0 + px1) / 2 - .05, px1 - .1):
        k(BX(xx, xx + .1, py0, py1, .022, .1), 'vault_pallet', bev=(.004, 1))
    for yy in frange(py0, py1 - .1, .115): k(BX(px0, px1, yy, yy + .1, .1, .122), 'vault_pallet', bev=(.003, 1))
    for yy in (py0, (py0 + py1) / 2 - .05, py1 - .1): k(BX(px0, px1, yy, yy + .1, 0, .022), 'vault_pallet', bev=(.003, 1))
    k(BX(px0 + .02, px1 - .02, py0 + .02, py1 - .02, .122, .124), 'cardboard')                         # Zwischenlage
    mark('m_cash', ((px0 + px1) / 2, (py0 + py1) / 2, .124), r, w=.56, d=.76, h=1.15)
    # Wandbord im Käfig mit zwei Geldkassetten (Deckel = Teile) und Zählmaschine
    sz = 1.55
    k(BX(x0 + .06, x1 - .02, y1 - .2, y1, sz - .02, sz), 'vault_galv', bev=(.003, 1))
    for xx in (x0 + .12, x1 - .1): k(bar((xx, y1, sz - .02), (xx, y1 - .17, sz - .02 - .0), .025, .02, nh=(0, 0, -1)), 'vault_galv')
    lids = []
    for i, bx_ in enumerate((x0 + .2, x0 + .5)):
        k(BX(bx_ - .13, bx_ + .13, y1 - .17, y1 - .02, sz, sz + .085), 'vault_box', bev=(.006, 2))
        k(BX(bx_ - .04, bx_ + .04, y1 - .1705, y1 - .17, sz + .03, sz + .06), 'chrome')
        kl = Kit('lid'); hy = y1 - .02
        kl(BX(bx_ - .132, bx_ + .132, y1 - .172, hy, sz + .085, sz + .1), 'vault_box', bev=(.005, 1))
        kl(rod((bx_ - .05, y1 - .1, sz + .1), (bx_ + .05, y1 - .1, sz + .1), .006, 6), 'chrome')
        kl(rod((bx_ - .05, y1 - .1, sz + .1), (bx_ - .05, y1 - .1, sz + .115), .005, 5), 'chrome'); kl(rod((bx_ + .05, y1 - .1, sz + .1), (bx_ + .05, y1 - .1, sz + .115), .005, 5), 'chrome')
        kl(rod((bx_ - .05, y1 - .1, sz + .115), (bx_ + .05, y1 - .1, sz + .115), .005, 5), 'chrome')
        lids.append(kl.done('vault.box_lid_%d' % i, r, pivot=(bx_, hy, sz + .092), part='box_lid_%d' % i, axis='x', open=-1.1))
        for j in range(3): k(BX(bx_ - .1 + j * .07, bx_ - .04 + j * .07, y1 - .15, y1 - .04, sz + .075, sz + .085), 'cash')
    cm = (x1 - .2, y1 - .1)
    k(BX(cm[0] - .1, cm[0] + .1, cm[1] - .08, cm[1] + .08, sz, sz + .14), 'paint_w', bev=(.012, 2))
    k(BX(cm[0] - .07, cm[0] + .07, cm[1] - .081, cm[1] - .07, sz + .09, sz + .12), 'screen')
    k(BX(cm[0] - .06, cm[0] + .06, cm[1] - .02, cm[1] + .06, sz + .14, sz + .16), 'frame_dark', bev=(.004, 1))
    k(BX(cm[0] - .055, cm[0] + .055, cm[1] - .1, cm[1] - .08, sz + .02, sz + .05), 'frame_dark')
    k.done('vault.cage', r)
    cs = [colx(r, x0, x1, y0 - .02, y0 + .05, 0, h), colx(r, x0 - .005, x0 + .045, y0, y1, 0, h), colx(r, x0, x1, y0, y1, h - .01, h + .01),
          colx(r, px0, px1, py0, py1, 0, .124)]
    for c_ in cs: c_['grp'] = 'cage'
    return lids

# ---------------------------------------------------------------- Westenständer (rechte Wand)
def build_vests(r):
    k = Kit('vest'); x0 = XR; ya, yb = -.62, .26
    for y in (ya + .03, yb - .03):   # Wandkonsolen
        k(BX(VEST_X - .05, x0, y - .02, y + .02, VEST_Z + .02, VEST_Z + .06), 'vault_post', bev=(.004, 1))
        k(bar((x0, y, VEST_Z - .25), (VEST_X + .05, y, VEST_Z + .03), .03, .02, nh=(0, 1, 0)), 'vault_post', bev=(.003, 1))
        k(BX(x0 - .01, x0, y - .04, y + .04, VEST_Z - .3, VEST_Z + .1), 'vault_post', bev=(.002, 1))
    k(rod((VEST_X, ya + .02, VEST_Z + .04), (VEST_X, yb - .02, VEST_Z + .04), .014, 10), 'chrome')
    for i, yv in enumerate(VEST_Y):
        # Bügel: Haken auf der Stange, breite Schulterbügel quer zur Wand
        k(tube([(VEST_X, yv, VEST_Z + .04), (VEST_X, yv - .02, VEST_Z + .07), (VEST_X, yv - .045, VEST_Z + .045), (VEST_X, yv - .03, VEST_Z + .02), (VEST_X, yv, VEST_Z)], .004, 6), 'chrome')
        k(bar((VEST_X - .21, yv, VEST_Z - .1), (VEST_X, yv, VEST_Z - .01), .03, .012, nh=(0, 1, 0)), 'frame_dark', bev=(.004, 1))
        k(bar((VEST_X, yv, VEST_Z - .01), (VEST_X + .21, yv, VEST_Z - .1), .03, .012, nh=(0, 1, 0)), 'frame_dark', bev=(.004, 1))
        k(CY(.012, .03, (VEST_X, yv, VEST_Z - .005), 'Y', seg=8), 'frame_dark')
        mark('vest_%d' % i, (VEST_X, yv, VEST_Z), r, w=.2, h=.75)
    # Bord darüber mit zwei Helmen, Schild
    k(BX(x0 - .32, x0, ya, yb, 2.1, 2.125), 'vault_post', bev=(.004, 1))
    for y in (ya + .05, yb - .05): k(bar((x0, y, 1.95), (x0 - .28, y, 2.1), .03, .015, nh=(0, 1, 0)), 'vault_post')
    for i, yh in enumerate((-.38, .02)):
        hm = dome(.13, seg=14, rings=5, h=.14); bmesh.ops.scale(hm, vec=(1.1, .95, 1), verts=hm.verts); k(move(hm, (x0 - .17, yh, 2.125)), 'vault_vest' if i else 'frame_dark')
        k(torus(.125, .012, at=(x0 - .17, yh, 2.13), seg=16, seg2=4, axis='Z'), 'rubber')
    k(BX(x0 - .004, x0, -.35, .0, 1.25, 1.33), 'sign_y', bev=(.002, 1))
    k(move(R(text_bm('ARMOR', height=.045, width=.3, font='din'), -PI / 2, 'Z'), (x0 - .0045, -.175, 1.29)), 'hazard_k')
    # Kiste für Schutzplatten darunter
    k(BX(VEST_X - .18, x0 - .02, -.55, .18, 0, .32), 'case_od', bev=(.01, 2)); k(BX(VEST_X - .2, x0 - .01, -.56, .19, .3, .34), 'case_od_l', bev=(.008, 1))
    for i in range(4): k(BX(VEST_X - .15 + i * .07, VEST_X - .1 + i * .07, -.45, .08, .34, .42), 'frame_dark', bev=(.006, 1))
    k.done('vault.vests', r)
    # Zielfläche über die ganze Höhe der hängenden Westen (Bügel bis knapp über die Plattenkiste): sonst trifft das Fadenkreuz auf eine
    # Weste die Wand dahinter und Rechtsklick legt die Weste frei ab, statt sie aufzuhängen
    for c_ in (colx(r, VEST_X - .22, x0, ya, yb, .42, VEST_Z + .08), colx(r, VEST_X - .2, x0, -.56, .19, 0, .42), colx(r, x0 - .32, x0, ya, yb, 2.1, 2.13)):
        c_['grp'] = 'vest'

# ---------------------------------------------------------------- Reinigungstisch (rechte vordere Ecke)
def build_bench(r):
    k = Kit('vbench'); x0, x1, y0, y1 = BENCH; T = .9; rnd = random.Random(77)
    k(BX(x0, x1, y0, y1, T - .035, T), 'steel_grey', bev=(.008, 2))
    for x in (x0 + .03, x1 - .06):
        for y in (y0 + .03, y1 - .06): k(BX(x, x + .035, y, y + .035, 0, T - .035), 'vault_post', bev=(.004, 1))
    k(BX(x0 + .05, x1 - .02, y0 + .04, y1 - .04, .12, .14), 'vault_post')
    k(BX(x0 + .06, x1 - .04, y0 + .2, y1 - .05, .14, .6), 'bench_red' if 'bench_red' in PAL else 'sign_red', bev=(.01, 2))
    for z in (.2, .35, .5): k(rod((x0 + .055, y0 + .35, z), (x0 + .055, y0 + .55, z), .006, 6), 'chrome')
    k(BX(x0 + .02, x1 - .02, y0 + .02, y1 - .02, T, T + .004), 'vault_mat', bev=(.002, 1))
    # Waffenwiege mit zerlegtem Gewehr (Lauf, Gehäuse, Schaft), Pistolenschlitten, Werkzeug
    cx_, cy_ = (x0 + x1) / 2 + .02, -1.08
    for y in (cy_ - .25, cy_ + .22):
        k(BX(cx_ - .05, cx_ + .05, y - .025, y + .025, T + .004, T + .08), 'gun_orange', bev=(.006, 1))
        k(BX(cx_ - .02, cx_ + .02, y - .027, y + .027, T + .06, T + .085), 'rubber')
    k(CY(.012, .55, (cx_, cy_ - .05, T + .1), 'Y', seg=10), 'gun_steel')
    k(BX(cx_ - .022, cx_ + .022, cy_ + .14, cy_ + .34, T + .085, T + .145), 'gun_black', bev=(.004, 1))
    k(BX(cx_ - .015, cx_ + .015, cy_ - .33, cy_ - .2, T + .088, T + .118), 'gun_black', bev=(.004, 1))
    k(BX(x0 + .05, x0 + .12, y0 + .05, y0 + .25, T + .004, T + .03), 'gun_black', bev=(.004, 1))   # Pistolenschlitten
    k(CY(.008, .12, (x0 + .085, y0 + .32, T + .012), 'Y', seg=8), 'gun_steel')
    for i in range(3): k(rod((x1 - .06 - i * .03, y0 + .08, T + .008), (x1 - .07 - i * .03, y0 + .55, T + .008), .0035, 5), 'chrome')
    k(CY(.025, .12, (x1 - .09, y1 - .08, T + .064), seg=10), 'vault_oil', bev=(.004, 1)); k(CY(.008, .04, (x1 - .09, y1 - .08, T + .14), seg=6), 'sign_red')
    k(CY(.04, .14, (x1 - .17, y1 - .1, T + .074), seg=12), 'steel_blue', bev=(.006, 1)); k(CY(.015, .02, (x1 - .17, y1 - .1, T + .154), seg=8), 'frame_dark')
    for i in range(5): k(disc(.04, T + .0045 + i * .0004, 8, x0 + .1 + rnd.uniform(0, .08), y0 + .33 + rnd.uniform(-.04, .04), .8, .25, seed=200 + i), 'paint_w')
    k(BX(x1 - .2, x1 - .03, y1 - .32, y1 - .19, T + .004, T + .03), 'vault_rag', bev=(.012, 2))
    # Platz für den Humidor (Ausbau „Humidor“, consume.js stellt p_humidor auf m_humidor; Front zum Raum −x)
    mark('m_humidor', (x0 + .14, y1 - .165, T + .004), r, -PI / 2)
    for i in range(4): k(disc(.05, T + .0042, 9, x0 + rnd.uniform(.1, .4), rnd.uniform(y0 + .1, y1 - .1), .7, .4, seed=300 + i), 'bench_burn' if 'bench_burn' in PAL else 'vault_scuff')
    # Lupenleuchte an der Wand
    lb = Vector((x1 - .01, y0 + .45, 1.3))
    k(BX(lb.x - .012, lb.x, lb.y - .05, lb.y + .05, lb.z - .05, lb.z + .05), 'paint_w')
    a1 = lb + Vector((-.25, -.05, .12)); a2 = a1 + Vector((-.15, -.1, -.18))
    k(rod(lb + Vector((-.01, 0, 0)), a1, .008, 6), 'paint_w'); k(rod(a1, a2, .008, 6), 'paint_w')
    k(torus(.07, .012, at=tuple(a2), seg=16, seg2=5, axis='Z'), 'paint_w'); k(CY(.06, .004, tuple(a2), seg=16), 'glass')
    k(torus(.065, .004, at=tuple(a2 - Vector((0, 0, .008))), seg=16, seg2=3, axis='Z'), 'vault_led')
    # Steckdosenleiste
    k(BX(x1 - .012, x1, y0 + .1, y0 + .4, 1.05, 1.11), 'paint_w', bev=(.004, 1))
    for i in range(3): k(CY(.018, .003, (x1 - .013, y0 + .15 + i * .1, 1.08), 'X', seg=10), 'frame_dark')
    k.done('vault.bench', r)
    for c_ in (colx(r, x0, x1, y0, y1, T - .035, T + .02), colx(r, x0 + .03, x1, y0 + .03, y1 - .03, 0, T - .035)): c_['grp'] = 'bench'

# ---------------------------------------------------------------- Ecke links vorn: Luftentfeuchter, Kanister, Feuerlöscher
def build_misc(r):
    k = Kit('misc')
    y = -1.2
    k(BX(XL, XL + .2, y - .2, y + .2, 1.55, 1.95), 'vault_hyd', bev=(.015, 2))
    for i in range(7): k(BX(XL + .2, XL + .202, y - .16 + i * .045, y - .14 + i * .045, 1.62, 1.88), 'frame_dark')
    k(BX(XL + .2, XL + .203, y + .1, y + .17, 1.9, 1.93), 'screen'); k(CY(.005, .003, (XL + .2015, y - .17, 1.915), 'X', seg=6), 'vault_ledg')
    k(tube([(XL + .1, y, 1.55), (XL + .12, y - .02, 1.0), (XL + .14, y - .08, .35), (XL + .12, y - .12, .3)], .008), 'glass')
    k(BX(XL + .02, XL + .2, y - .21, y - .03, 0, .3), 'paint_w', bev=(.02, 2)); k(CY(.025, .04, (XL + .11, y - .12, .32), seg=10), 'gun_orange')
    k(BX(XL + .021, XL + .199, y - .209, y - .031, .0, .14), 'steel_blue')
    ey = -.95
    k(BX(XL, XL + .02, ey - .06, ey + .06, .55, .75), 'vault_post')
    k(CY(.075, .52, (XL + .1, ey, .3), seg=14), 'sign_red', bev=(.01, 2)); k(dome(.075, at=(XL + .1, ey, .56), seg=14, rings=3, h=.04), 'sign_red')
    k(CY(.02, .06, (XL + .1, ey, .62), seg=8), 'frame_dark'); k(tube([(XL + .1, ey, .64), (XL + .15, ey + .05, .62), (XL + .17, ey + .08, .4)], .009), 'rubber')
    k(BX(XL + .17, XL + .176, ey - .04, ey + .04, .3, .4), 'paint_w')
    k(BX(XL, XL + .004, ey - .08, ey + .08, .82, .98), 'sign_red', bev=(.002, 1))
    k.done('vault.misc', r)
    for c_ in (colx(r, XL + .02, XL + .2, y - .21, y - .03, 0, .34), colx(r, XL, XL + .2, y - .2, y + .2, 1.55, 1.95), colx(r, XL, XL + .18, ey - .08, ey + .08, .0, .66)):
        c_['grp'] = 'wall'

# ---------------------------------------------------------------- Ersatz-Außenhülle (nur ohne Hallen-Marken)
def build_shell(r):
    k = Kit('shell'); T_ = .24; rnd = random.Random(90)
    x0, x1, y0, y1, h = -RX - T_, RX + T_, -RY, RY + T_, RH + .25
    walls = [(x0, -RX, y0, y1), (RX, x1, y0, y1), (-RX, RX, RY, y1)]
    for a in walls:
        k(BX(a[0], a[1], a[2], a[3], 0, h), 'concrete', bev=(.01, 1))
    # Steinfugen außen
    for z in frange(.2, h - .1, .2):
        k(BX(x0 - .003, x0, y0, y1, z - .006, z), 'concrete_d'); k(BX(x1, x1 + .003, y0, y1, z - .006, z), 'concrete_d'); k(BX(-RX - T_, RX + T_, y1, y1 + .003, z - .006, z), 'concrete_d')
    for i in range(40):
        z = rnd.uniform(.1, h - .1); s = rnd.uniform(.2, .45)
        k(dots([(rnd.uniform(y0 + .1, y1 - .1), z)], (x0 - .004, 0, 0), (0, 1, 0), (0, 0, 1), s * .2, (-1, 0, 0)), 'concrete_d')
    # Dach mit Attika, Abdeckblech, Regenrinne, Fallrohr
    k(BX(-RX, RX, -RY, RY, RH, RH + .2), 'concrete_d')
    k(BX(x0 - .03, x1 + .03, y0, y1 + .03, h, h + .05), 'steel_grey', bev=(.01, 1))
    k(BX(-RX, RX, -RY + .01, RY, RH + .2, RH + .22), 'roof')
    k(CY(.05, x1 - x0, (0, y1 + .07, h - .04), 'X', seg=10), 'steel_grey'); k(CY(.04, h, (x1 - .15, y1 + .07, h / 2), seg=10), 'steel_grey')
    k(BX(x1 - .3, x1, y1, y1 + .4, 0, .03), 'concrete')
    sh = k.done('vault.shell', r, part='shell', fallback=1)
    for a in walls:
        cc = colx(sh, a[0], a[1], a[2], a[3], 0, h); cc['grp'] = 'wall'
    cc = colx(sh, -RX, RX, -RY, RY, RH, RH + .2); cc['grp'] = 'ceil'
    return sh

# ---------------------------------------------------------------- Geheimtür
BOOKS = ('vault_bk_r', 'vault_bk_b', 'vault_bk_g', 'vault_bk_t', 'vault_bk_k', 'vault_bk_c', 'vault_bk_o')
SH_Z = (.10, .52, .94, 1.36, 1.78)          # Oberkanten der Regalböden im Türblatt (unterster = Sockel)
BOOK_AT = (.105, 3)                          # Schalter-Buch: x-Mitte, Fach (über Boden 3)
def books_row(k, xa, xb, zb, zt, yf, rnd, skip=None):
    """Bücher zwischen xa..xb auf Boden zb (Fachhöhe bis zt), Rücken an yf (Büroseite)."""
    x = xa + .01
    while x < xb - .03:
        if skip and skip[0] - .004 < x + .02 < skip[1] + .02: x = skip[1] + .004; continue
        r_ = rnd.random()
        if r_ < .1 and x < xb - .2:   # liegender Stapel
            hh = 0.0
            for j in range(rnd.randint(2, 4)):
                w_, d_, t_ = rnd.uniform(.16, .22), rnd.uniform(.13, .17), rnd.uniform(.025, .045)
                k(BX(x, x + w_, yf + .01, yf + .01 + d_, zb + hh, zb + hh + t_), rnd.choice(BOOKS), bev=(.003, 1))
                k(BX(x - .0005, x + w_ + .0005, yf + .0095, yf + .011, zb + hh + t_ * .3, zb + hh + t_ * .5), 'vault_gold')
                hh += t_
            x += .23; continue
        if r_ < .14 and x < xb - .12:   # Deko: kleiner Kasten / Bilderrahmen
            if rnd.random() < .5:
                k(BX(x, x + .1, yf + .03, yf + .11, zb, zb + .07), 'vault_wood_d', bev=(.006, 1)); k(BX(x + .03, x + .07, yf + .025, yf + .03, zb + .03, zb + .045), 'brass')
            else:
                fb = B(.11, .015, .15, x + .055, yf + .07, zb); R(fb, .18, 'X', cent=(x + .055, yf + .07, zb)); k(fb, 'frame_dark', bev=(.004, 1))
            x += .12; continue
        w_ = rnd.uniform(.022, .048); h_ = min(zt - zb - .03, rnd.uniform(.2, .31)); d_ = rnd.uniform(.14, .19)
        lean = rnd.random() < .06 and x > xa + .05
        bm = BX(x, x + w_, yf + .004, yf + .004 + d_, zb, zb + h_)
        m = rnd.choice(BOOKS)
        if lean: R(bm, -.12, 'Y', cent=(x, 0, zb))
        k(bm, m, bev=(.0025, 1))
        if not lean:
            for zz in (.035, h_ - .05):   # Goldbänder auf dem Rücken
                if rnd.random() < .7: k(BX(x + .002, x + w_ - .002, yf + .0035, yf + .0042, zb + zz, zb + zz + .007), 'vault_gold')
            if rnd.random() < .5: k(BX(x + w_ * .25, x + w_ * .75, yf + .0035, yf + .0042, zb + h_ * .45, zb + h_ * .62), 'paper')
        x += w_ + rnd.uniform(.0, .004)

def build_door():
    r = root('vault_door', kind='vaultdoor', w=DOOR_W, h=DOOR_H, t=TN, leaf_d=DD, hinge=json.dumps([round(HINGE[0], 4), round(HINGE[1], 4)]))
    rnd = random.Random(12)
    yo, yv = -TN / 2, TN / 2                 # Büro-Wandfläche, Raum-Wandfläche
    # ---- Leibungsbleche + Schwelle (Teil reveal, Ursprung Wandmitte; das Spiel skaliert y auf die echte Wandstärke)
    k = Kit('rev')
    for sx in (-1, 1):
        k(BX(sx * DOOR_W / 2 - (.01 if sx > 0 else 0), sx * DOOR_W / 2 + (.0 if sx > 0 else .01), yo, yv, 0, DOOR_H), 'vault_post')
        k(BX(sx * (DOOR_W / 2 - .012) - .003, sx * (DOOR_W / 2 - .012) + .003, yo + .02, yv - .02, .02, DOOR_H - .02), 'rubber')
    k(BX(-DOOR_W / 2, DOOR_W / 2, yo, yv, DOOR_H - .01, DOOR_H), 'vault_post')
    k(BX(-DOOR_W / 2, DOOR_W / 2, yo - .015, yv + .015, 0, .012), 'vault_tread', bev=(.003, 1))
    k(dots_z([(x, y) for x in frange(-.46, .46, .05) for y in frange(yo, yv, .045)], .0125, .006, .018, .6), 'vault_post')
    k.done('vault_door.reveal', r, part='reveal')
    # ---- Holz-Zarge im Büro (Teil casing_o, Ursprung Büro-Wandfläche)
    k = Kit('cso'); CWD = .09; yc = yo - .022
    for sx in (-1, 1):
        xa, xb = sorted((sx * DOOR_W / 2, sx * (DOOR_W / 2 + CWD)))
        k(BX(xa, xb, yc, yo, 0, DOOR_H + CWD), 'vault_wood', bev=(.006, 2))
        k(BX(xa + .02, xb - .02, yc - .004, yc, .14, DOOR_H + CWD - .02), 'vault_wood_d')                       # Profilnut
        k(BX(xa - .008, xb + .008, yc - .012, yo, 0, .13), 'vault_wood_d', bev=(.005, 1))                       # Sockelklotz
    k(BX(-DOOR_W / 2 - CWD, DOOR_W / 2 + CWD, yc, yo, DOOR_H, DOOR_H + CWD), 'vault_wood', bev=(.006, 2))
    k(BX(-DOOR_W / 2 - CWD - .05, DOOR_W / 2 + CWD + .05, yc - .05, yo, DOOR_H + CWD, DOOR_H + CWD + .035), 'vault_wood', bev=(.008, 2))   # Kranzgesims
    k(BX(-DOOR_W / 2 - CWD - .07, DOOR_W / 2 + CWD + .07, yc - .07, yo, DOOR_H + CWD + .035, DOOR_H + CWD + .06), 'vault_wood_d', bev=(.008, 2))
    k(BX(-DOOR_W / 2 - CWD - .03, DOOR_W / 2 + CWD + .03, yc - .03, yo, DOOR_H + CWD - .03, DOOR_H + CWD), 'vault_wood_d', bev=(.005, 1))
    # Bilderleuchte (Messing) über dem Regal
    lz = DOOR_H + CWD + .06
    k(BX(-.04, .04, yc - .07, yc - .06, lz - .05, lz), 'brass')
    k(rod((0, yc - .07, lz - .02), (0, yc - .2, lz + .06), .006, 6), 'brass')
    k(CY(.022, .5, (0, yc - .21, lz + .06), 'X', seg=10), 'brass'); k(BX(-.24, .24, yc - .225, yc - .2, lz + .04, lz + .045), 'light_warm')
    k.done('vault_door.casing_o', r, pivot=(0, yo, 0), part='casing_o')
    # ---- Türblatt (Teil leaf, Drehpunkt hintere rechte Ecke)
    k = Kit('leaf'); L0, L1 = WC / 2 - LEAF_W, WC / 2; yb_ = yo + DD; zb0, zt0 = .016, DOOR_H - .016
    k(BX(L0, L0 + .022, yo, yb_ - .012, zb0, zt0), 'vault_wood', bev=(.004, 1)); k(BX(L1 - .022, L1, yo, yb_ - .012, zb0, zt0), 'vault_wood', bev=(.004, 1))
    k(BX(L0, L1, yo, yb_ - .012, zt0 - .03, zt0), 'vault_wood', bev=(.004, 1))
    for j, z in enumerate(SH_Z):
        if j == 0: k(BX(L0 + .022, L1 - .022, yo, yb_ - .012, zb0, z), 'vault_wood', bev=(.004, 1)); k(BX(L0 + .03, L1 - .03, yo - .002, yo, zb0 + .02, z - .02), 'vault_wood_d')
        else: k(BX(L0 + .022, L1 - .022, yo, yb_ - .012, z - .022, z), 'vault_wood', bev=(.003, 1))
    k(BX(L0 + .022, L1 - .022, yb_ - .032, yb_ - .012, zb0, zt0), 'vault_wood_d')                       # Rückwand (Holz)
    k(BX(L0, L1, yb_ - .012, yb_, zb0, zt0), 'vault_cab', bev=(.003, 1))                                 # Stahlplatte (Raumseite)
    for a_, b_ in (((L0 + .05, zb0 + .05), (L1 - .05, zt0 - .05)), ((L0 + .05, zt0 - .05), (L1 - .05, zb0 + .05))):   # Diagonalstreben
        k(bar((a_[0], yb_, a_[1]), (b_[0], yb_, b_[1]), .05, .015, nh=(0, 1, 0)), 'vault_post', bev=(.003, 1))
    k(BX(L0 + .03, L1 - .03, yb_, yb_ + .015, zb0 + .02, zb0 + .07), 'vault_post'); k(BX(L0 + .03, L1 - .03, yb_, yb_ + .015, zt0 - .07, zt0 - .02), 'vault_post')
    k(CY(.014, zt0 - zb0 - .1, (L1 - .004, yb_ + .006, (zb0 + zt0) / 2), seg=10), 'vault_post')            # Klavierband (Scharnier)
    for zz in (.25, 1.05, 1.85): k(BX(L1 - .05, L1 - .005, yb_, yb_ + .02, zz - .06, zz + .06), 'chrome', bev=(.003, 1))
    k(rod((L0 + .08, yb_, .95), (L0 + .08, yb_ + .06, .97), .01, 8), 'chrome'); k(rod((L0 + .08, yb_, 1.25), (L0 + .08, yb_ + .06, 1.23), .01, 8), 'chrome')
    k(rod((L0 + .08, yb_ + .06, .96), (L0 + .08, yb_ + .06, 1.24), .014, 10), 'chrome')                      # Zuziehgriff
    k(BX(L0 + .002, L0 + .03, yb_, yb_ + .03, 1.0, 1.2), 'frame_dark', bev=(.003, 1))                          # Magnetschloss
    k(BX(L0 + .1, L0 + .28, yb_ + .0155, yb_ + .016, 1.5, 1.6), 'hazard_y')
    k(move(text_bm('PUSH', height=.035, width=.15, font='din'), (L0 + .19, yb_ + .0162, 1.55)), 'hazard_k') if False else None
    for i in range(5): k(dots([(rnd.uniform(L0 + .1, L1 - .1), rnd.uniform(.2, 1.9))], (0, yb_ + .0003, 0), (1, 0, 0), (0, 0, 1), rnd.uniform(.01, .025), (0, 1, 0)), 'vault_galv')
    # Bücher (Büroseite) – im Fach über Boden 3 bleibt Platz für das Schalter-Buch
    bx_, bfach = BOOK_AT
    for j in range(1, len(SH_Z)):
        zb = SH_Z[j - 1] if j > 1 else SH_Z[0]
        zt = SH_Z[j] - .022
        skip = (bx_ - .018, bx_ + .018) if j - 1 == bfach else None
        books_row(k, L0 + .022, L1 - .022, zb, zt, yo, rnd, skip)
    books_row(k, L0 + .022, L1 - .022, SH_Z[-1], zt0 - .03, yo, rnd)
    leaf = k.done('vault_door.leaf', r, pivot=(HINGE[0], HINGE[1], 0), part='leaf', axis='z', open=-1.6)
    cc = col(leaf, LEAF_W - .02, DD - .004, zt0 - zb0 - .01, ((L0 + L1) / 2, yo + DD / 2, (zb0 + zt0) / 2)); cc['grp'] = 'leaf'
    # ---- Schalter-Buch (Kind-Teil book: kippt um die untere Vorderkante)
    k = Kit('book'); zb = SH_Z[bfach]; bw, bh, bd = .034, .27, .19
    k(BX(bx_ - bw / 2, bx_ + bw / 2, yo + .003, yo + .003 + bd, zb, zb + bh), 'vault_leather', bev=(.004, 1))
    k(BX(bx_ - bw / 2 + .002, bx_ + bw / 2 - .002, yo + .02, yo + bd, zb + .004, zb + bh - .004), 'vault_bk_c')   # Seiten
    for zz in (.03, .07, bh - .06, bh - .035): k(BX(bx_ - bw / 2 + .001, bx_ + bw / 2 - .001, yo + .0024, yo + .003, zb + zz, zb + zz + .006), 'vault_gold')
    k(BX(bx_ - .009, bx_ + .009, yo + .0024, yo + .003, zb + .12, zb + .16), 'vault_gold')
    for i in range(6): k(dots([(bx_ + rnd.uniform(-.012, .012), zb + rnd.uniform(.08, .22))], (0, yo + .0021, 0), (1, 0, 0), (0, 0, 1), .004, (0, -1, 0)), 'vault_bk_k')  # abgegriffen
    pv = Vector((bx_, yo + .003, zb))
    book = k.done('vault_door.book', r, pivot=tuple(pv), part='book', axis='x', open=.42)
    book.parent = leaf; book.location = pv - Vector((HINGE[0], HINGE[1], 0))
    mb = mark('m_book', (0, -.0, bh * .55), book)
    # ---- Stahlzarge im Raum, Schwenkbereich am Boden, Kabelrohr (Teil casing_v, Ursprung Raum-Wandfläche)
    k = Kit('csv'); SW_ = .14; ya, yb2 = yv, yv + .065
    for sx in (-1, 1):
        xa, xb = sorted((sx * DOOR_W / 2, sx * (DOOR_W / 2 + SW_)))
        k(BX(xa, xb, ya, yb2, 0, DOOR_H + SW_), 'vault_post', bev=(.005, 1))
        k(BX(xa + .015, xb - .015, yb2, yb2 + .002, .1, DOOR_H + SW_ - .02), 'vault_cab')
    k(BX(-DOOR_W / 2 - SW_, DOOR_W / 2 + SW_, ya, yb2, DOOR_H, DOOR_H + SW_), 'vault_post', bev=(.005, 1))
    for i in range(10):   # Warnstreifen auf dem Sturz
        xx = -DOOR_W / 2 - .08 + i * .13
        k(plate([(0, 0), (.05, 0), (.1, .1), (.05, .1)], (xx, yb2 + .0025, DOOR_H + .02), (1, 0, 0), (0, 0, 1), (0, 1, 0), 0), 'hazard_y')
    # Schwenkbereich: gestrichelter Viertelkreis + Rand
    hx, hy = HINGE[0], yv; R0 = math.hypot(LEAF_W, DD) + .04
    for i in range(12):
        a0 = PI - (PI / 2) * i / 12; a1 = PI - (PI / 2) * (i + .55) / 12
        pts = []
        for a in (a0, a1):
            for rr in (R0 - .025, R0 + .025): pts.append((hx + rr * math.cos(a), hy + rr * math.sin(a)))
        bm = bmesh.new(); vs = [bm.verts.new((x, y, .0128)) for x, y in (pts[0], pts[1], pts[3], pts[2])]; bm.faces.new(vs); k(bm, 'hazard_y')
    k(BX(hx - .02, hx + .0, hy, hy + R0, .0128, .013), 'hazard_y'); k(BX(hx - R0, hx, hy - .0, hy + .025, .0128, .013), 'hazard_y')
    k(move(text_bm('KEEP CLEAR', height=.05, width=.36, font='din'), (0, 0, 0)), 'hazard_y') if False else None
    # Kabelrohr vom Türschalter (links neben der Öffnung, 1,0–1,42 m) zur Decke, Abzweigdose
    sx_ = -DOOR_W / 2 - .35; yl = yv + GAP + PT          # Schaltkasten auf der Verkleidung (Raumseite), Hebel = Teil lever
    k(BX(sx_ - .07, sx_ + .07, yl, yl + .06, 1.05, 1.35), 'vault_cab', bev=(.008, 2))
    k(BX(sx_ - .06, sx_ + .06, yl + .06, yl + .062, 1.06, 1.34), 'hazard_y')
    k(BX(sx_ - .045, sx_ + .045, yl + .062, yl + .064, 1.07, 1.12), 'hazard_k')
    k(move(text_bm('DOOR', height=.028, width=.08, font='din'), (sx_, yl + .0645, 1.095)), 'paint_w') if False else None
    k(CY(.007, .004, (sx_ + .04, yl + .063, 1.3), 'Y', seg=8), 'vault_ledg'); k(CY(.007, .004, (sx_ - .04, yl + .063, 1.3), 'Y', seg=8), 'sign_red')
    for zz in (1.08, 1.32):
        for dx in (-.055, .055): k(CY(.005, .004, (sx_ + dx, yl + .062, zz), 'Y', seg=6), 'chrome')
    k(BX(sx_ - .03, sx_ + .03, yl + .06, yl + .075, 1.17, 1.23), 'frame_dark', bev=(.003, 1))
    k(tube([(sx_, yl + .03, 1.35), (sx_, yb2 + .02, 2.3), (sx_ + .05, yb2 + .02, 2.42), (sx_ + .05, yb2 + .02, LC + .02)], .011), 'paint_w')
    k(BX(sx_ - .05, sx_ + .05, yb2, yb2 + .05, 2.18, 2.28), 'paint_w', bev=(.006, 1))
    for zz in (1.7, 2.0): k(BX(sx_ - .02, sx_ + .02, yb2, yb2 + .035, zz - .008, zz + .008), 'chrome')
    k(BX(DOOR_W / 2 + .2, DOOR_W / 2 + .5, yb2, yb2 + .004, 1.45, 1.6), 'sign_y', bev=(.002, 1))
    k(move(R(text_bm('DOOR SWING', height=.04, width=.26, font='din'), PI, 'Z'), (DOOR_W / 2 + .35, yb2 + .0045, 1.525)), 'hazard_k')
    cv = k.done('vault_door.casing_v', r, pivot=(0, yv, 0), part='casing_v')
    # Hebel am Schaltkasten (Kind-Teil lever von casing_v: oben = Tür zu, klappt nach unten)
    kl = Kit('lever'); pv = Vector((sx_, yl + .075, 1.2))
    kl(CY(.016, .09, tuple(pv), 'X', seg=10), 'chrome')
    kl(rod(pv, pv + Vector((0, .01, .13)), .008, 8), 'chrome')
    kl(CY(.018, .05, tuple(pv + Vector((0, .01, .15))), 'Z', seg=10), 'sign_red', bev=(.004, 1))
    lv = kl.done('vault_door.lever', r, pivot=tuple(pv), part='lever', axis='x', open=-1.1)
    lv.parent = cv; lv.location = pv - Vector((0, yv, 0))
    mark('m_lever', (0, .01, .1), lv)
    return r, leaf, book

# ================================================================ Bau, Prüfung, Export
if True:
    clear_scene()
    for m in list(bpy.data.materials): bpy.data.materials.remove(m)
    room = build_room()
    strips = strip_parts(room)
    for cx, i in CABS: build_cabinet(room, cx, i)
    build_shelf(room); lids = build_cage(room); build_vests(room); build_bench(room); build_misc(room); shell = build_shell(room)
    door, leaf, book = build_door()
    roots = [room, door]
    bpy.context.view_layer.update()
    bad = check_cols(roots)
    names = {o.name for r_ in roots for o in _desc(r_)}
    REQ = ['light_vault_0', 'light_vault_1', 'm_cash', 'm_book', 'm_lever'] + ['hook_%d' % i for i in range(8)] + ['vest_%d' % i for i in range(4)] + \
          ['slot_%d_%d' % (j, i) for j in range(4) for i in range(2)]
    bad += ['fehlt ' + n for n in REQ if n not in names]
    for o in (o for r_ in roots for o in _desc(r_)):
        if o.get('col') and not o.get('grp'): bad.append(o.name + ': col ohne grp')
    # Türblatt: Vorderkante läuft beim Schwenken frei an der Gegenleibung vorbei
    if math.hypot(LEAF_W - .03, DD) > WC - .002 or math.hypot(LEAF_W, DD - .03) > WC - .002: bad.append('Türblatt streift die Leibung')
    # Schwenkbereich der Tür (Raum, Tür mittig) und der Schranktüren frei von Möbeln
    Rsw = math.hypot(LEAF_W, DD) + .05
    for nm, (x0, x1, y0, y1) in (('Regal', SHELF), ('Tisch', BENCH), ('Käfig', CAGE[:4])):
        cx_ = min(max(HINGE[0], x0), x1); cy_ = min(max(YF, y0), y1)
        if math.hypot(cx_ - HINGE[0], cy_ - YF) < Rsw and x0 < HINGE[0] and y0 < YF + Rsw: bad.append('Türschwenk trifft ' + nm)
    if SHELF[3] > CYF - (CW / 2 - .004): bad.append('Schranktür A schlägt ans Regal')
    if CABS[1][0] + CW / 2 > CAGE[0] - .03: bad.append('Schranktür B schlägt an den Käfig')
    tri = {r_.name: mesh_tris([o for o in _desc(r_)]) for r_ in roots}
    print('TRIS', tri)
    if tri['vault'] > 160000 or tri['vault_door'] > 40000: bad.append('zu viele Dreiecke')
    print('CHECK', 'OK' if not bad else 'FEHLER'); [print('  ', b) for b in bad]
    noao = '--noao' in ARGS
    for r_ in roots:
        ms = [o for o in _desc(r_) if o.type == 'MESH' and not o.get('col')]
        for i, o in enumerate(ms):
            if noao or o.get('strip') or o.name.endswith('shell'): white_ao(o)
            else: ao(o, keep=ms, dist=.3, strength=.55, samples=16)
            wear(o, bottom=.3, seed=i + 3, amount=.12 if not o.get('strip') else .08)
    export_lib(roots, 'vault')
    if '--nopreview' not in ARGS:
        shell.hide_render = True
        for o in _desc(shell): o.hide_render = True
        door.location = (0, YF - GAP - PT - TN / 2, 0)
        for o in (o for r_ in roots for o in _desc(r_)):
            if o.get('col'): o.hide_render = True
        prev_ao_materials()
        preview('vault-room', (.3, -1.25, 1.6), (-.3, 1.2, 1.0), lens=18, res=(1280, 800), ground=False)
        preview('vault-office', (.6, -3.6, 1.5), (0, -1.62, 1.1), lens=28, res=(1100, 800), ground=False)
    print('DONE', 'CHECK OK' if not bad else 'CHECK FEHLER')
