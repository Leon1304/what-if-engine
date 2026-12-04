# Crate & Caliber – Pausenecke & Konsumgüter (Leon 04.12.2026) → crate/assets/consume.glb (Logik: crate/js/consume.js)
#   /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python crate/blender/b_consume.py [-- --nopreview]
#   danach (aus crate/): node tools/compress.mjs assets/consume.glb
# Achsen Blender: x rechts, y hinten (Bedienseite = −y), z oben. Ursprung = Mitte Unterseite (Wandkasten: Mitte Unterkante der Rückwand).
# Alle Namen/Marken erfunden (keine echten Marken).
#
# Stationen (Wurzel p_<name>, col-Quader als Kinder, bewegliche Teile mit Prop part, Marken m_*/light_*):
#   p_vend_cig    Zigarettenautomat 0,78 × 0,52 × 1,82 m: 16 Zugschubladen mit Sortenfeldern, Leuchtkopf „TOBACCO“, Münzprüfer, Kartenleser,
#                 Alters-Scanner, Anzeige; Ausgabefach mit Klappe (Teil flap, Achse x, open). Marken m_out (Fachboden), m_stand, m_screen, light_sign
#   p_vend_drink  Getränkeautomat 0,92 × 0,80 × 1,94 m: Glasfront mit 5 beleuchteten Fächern voller Dosen/Flaschen, Tastenfeld, Anzeige, Münz-/Kartenteil,
#                 Ausgabeschacht mit Klappe (flap). m_out, m_stand, m_screen, light_in
#   p_vend_snack  Snackautomat 0,92 × 0,80 × 1,88 m: 5 Spiralfächer à 4 Spiralen mit Chips, Riegeln, Keksen, Brezeln; Tastenfeld, Anzeige, Klappe (flap).
#                 m_out, m_stand, m_screen, light_in
#   p_coffee      Kaffeevollautomat 0,30 × 0,42 × 0,41 m (steht auf der Küchenzeile): Bohnenbehälter, Display, Tasten, Doppelauslauf, Tropfgitter, Wassertank.
#                 m_cup (Tassenplatz), m_steam (Auslauf), m_stand, light_led
#   p_water       Wasserspender 0,31 × 0,33 × 1,52 m mit 19-l-Flasche, Kalt/Heiß-Hahn, Becherspender. m_cup, m_stand; Teil water (Wasserstand, Achse z)
#   p_fridge      Getränkekühlschrank 0,60 × 0,62 × 1,82 m, Glastür (Teil door, Achse z, Scharnier links), 4 Gitterböden mit 12 Proteinshakes (Teile s_0..s_11),
#                 Leuchtkopf. m_stand, light_in
#   p_firstaid    Erste-Hilfe-Wandschrank 0,46 × 0,17 × 0,56 m mit Schild, Klemmen fürs Gitter; Ursprung = Mitte Unterkante der Rückwand (y = 0, Schrank bei −y).
#                 Tür (door, Achse z, Scharnier links), Innen 4 Verbandstaschen kit_0..3 + 4 Tablettendosen pill_0..3. m_stand
#   p_humidor     Humidor-Kiste 0,32 × 0,23 × 0,14 m (Mahagoni, Glasdeckel = Teil lid, Achse x, Scharnier hinten), Hygrometer, 10 Zigarren c_0..c_9. m_stand
#   p_whisky      Whisky-Tablett 0,36 × 0,24 m: Flasche „OLD FORGE 12“ mit Füllung (Teil fill, Ursprung Flaschenboden innen, das Spiel skaliert z), 2 Tumbler. m_glass
#   p_gum         Kaugummi-Thekendisplay 0,24 × 0,15 × 0,21 m, 12 Päckchen g_0..g_11 (3 Stufen à 4)
#   p_scooter     Lieferroller 0,66 × 1,72 × 1,18 m (Front −y) mit Pizza-Topcase: Räder wheel_f / wheel_r (Achse x), Lenker bars (Achse z),
#                 Koffer-Deckel boxlid (Achse x). Marken m_seat, m_box, light_head, light_tail
#   p_moto_helmet Motorradhelm des Kuriers (Ursprung Kopfmitte unten)
# Waren (Wurzel food_<id> bzw. refill_<id>, Ursprung Mitte Unterseite, x = Länge L, y = Tiefe D, z = Höhe H wie data.js CONSUME/REFILL):
#   food_cigs food_coffee food_water food_energy food_choco food_chips food_pizza food_doner food_shake food_gum food_cigar food_whisky food_medkit food_pills
#   refill_firstaid refill_shake refill_cigar refill_whisky refill_gum
# Ansicht beim Rauchen: v_cig (Zigarette, Glut = Teil ember), v_cigar (angezündete Zigarre, ember)
import os, re
_B = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'b_bench.py'); _S = open(_B).read()
exec(compile(_S[:_S.index('# @@ENDE_HILFEN')], _B, 'exec'))          # core.py + Hilfen (Kit, col, text_bm, ao …)
NOPREV = '--nopreview' in ARGS

PAL.update({
    'cs_cig':     ('#6e1b1f', .45, .25),   # Zigarettenautomat: dunkles Weinrot (Lack)
    'cs_cig_d':   ('#4a1215', .5, .25),
    'cs_signw':   ('#fff1d6', .4, 0),      # Leuchtfläche warmweiß
    'cs_drk':     ('#1d5aa6', .4, .3),     # Getränkeautomat Blau
    'cs_drk_d':   ('#163f73', .45, .3),
    'cs_snk':     ('#2b2f35', .45, .35),   # Snackautomat Anthrazit
    'cs_snk_o':   ('#e8731c', .5, .1),     # Orange-Akzent
    'cs_inner':   ('#eef3f7', .5, 0),      # beleuchtete Rückwand (emit)
    'cs_lcd':     ('#62ff8a', .3, 0),      # grüne Anzeige
    'cs_lcdb':    ('#8fd4ff', .3, 0),      # blaue Anzeige
    'cs_red_led': ('#ff3b2f', .3, 0),
    'cs_steel':   ('#b9bec4', .3, .85),    # gebürsteter Edelstahl
    'cs_black':   ('#16171a', .4, .2),     # glänzend schwarz
    'cs_smoke':   ('#4b3a2c', .1, 0),      # Rauchglas (alpha)
    'cs_bean':    ('#3a2112', .6, 0),
    'cs_coffee':  ('#2b1608', .15, 0),
    'cs_crema':   ('#b37a45', .4, 0),
    'cs_mug':     ('#e9e4da', .3, 0),      # Porzellan
    'cs_mug_r':   ('#c8372d', .35, 0),
    'cs_bottle':  ('#8cc7ea', .05, 0),     # Wasserflasche (alpha)
    'cs_water':   ('#5aa6d8', .05, 0),     # Wasser (alpha)
    'cs_cup':     ('#f2f0ea', .8, 0),      # Pappbecher
    'cs_fridge':  ('#e9ecef', .35, .2),
    'cs_aidg':    ('#17874a', .45, .1),    # Erste-Hilfe-Grün
    'cs_aidw':    ('#f4f4f1', .45, 0),
    'cs_kitred':  ('#c9302c', .6, 0),
    'cs_pill':    ('#e48a21', .25, 0),     # orange Dose (alpha)
    'cs_mahog':   ('#5a2617', .35, 0),     # Mahagoni lackiert
    'cs_cedar':   ('#b5774a', .8, 0),      # Zedernholz
    'cs_cigar':   ('#6b4126', .85, 0),
    'cs_cigar_d': ('#4d2c18', .85, 0),
    'cs_gold':    ('#d6a843', .3, .9),
    'cs_tray':    ('#c7cbcf', .25, .9),    # Silbertablett
    'cs_amberg':  ('#9a5a1c', .05, 0),     # Bernsteinglas (alpha)
    'cs_whisky':  ('#b8681a', .05, 0),     # Whisky (alpha)
    'cs_glass2':  ('#dfeef4', .03, 0),     # Kristallglas (alpha)
    'cs_vglass':  ('#d8ecf4', .02, 0),     # Automaten-/Kühlschrankscheibe, klar (alpha)
    'cs_paper':   ('#f3ecd9', .85, 0),
    'cs_gumb':    ('#2d7fd1', .5, 0),      # Kaugummi Blau
    'cs_gumm':    ('#3bc5a1', .5, 0),      # Mint
    'cs_card':    ('#c99b62', .9, 0),      # Karton
    'cs_scoot':   ('#c8302b', .35, .2),    # Roller rot
    'cs_scoot_w': ('#f1f1ee', .35, .1),
    'cs_seat':    ('#1b1c1f', .7, 0),
    'cs_lamp':    ('#fff6dd', .2, 0),      # Scheinwerfer (emit)
    'cs_tail':    ('#ff2a1c', .3, 0),      # Rücklicht (emit)
    'cs_volt':    ('#a6ff1e', .35, .3),    # Energy-Dose „VOLT“ limette
    'cs_volt_k':  ('#141414', .35, .4),
    'cs_cola':    ('#c4161c', .35, .4),
    'cs_orange':  ('#ff8a1d', .35, .4),
    'cs_aqua':    ('#7fd0f2', .1, 0),      # Wasserflasche im Automaten (alpha)
    'cs_choco':   ('#5b2d1a', .5, 0),
    'cs_wrap_p':  ('#7a3fa0', .35, .3),    # Riegel-Folie lila
    'cs_wrap_y':  ('#f2c12e', .35, .3),
    'cs_chips_r': ('#d8352a', .35, .4),    # Chipstüte rot (Folie)
    'cs_chips_g': ('#2f9d48', .35, .4),
    'cs_chips_b': ('#2a5bd7', .35, .4),
    'cs_cookie':  ('#c28a4b', .8, 0),
    'cs_foil':    ('#d9dbdc', .25, .9),
    'cs_doner':   ('#f5f1e3', .9, 0),      # Einwickelpapier
    'cs_pizza':   ('#d9c4a0', .9, 0),      # Pizzakarton
    'cs_shake_c': ('#6b3b22', .4, 0),      # Shake Schoko
    'cs_shake_v': ('#efe1b8', .4, 0),      # Vanille
    'cs_shake_s': ('#e6798f', .4, 0),      # Erdbeere
    'cs_ember':   ('#ff6a1a', .4, 0),      # Glut (emit)
    'cs_filter':  ('#d59a4f', .8, 0),      # Zigarettenfilter
    'cs_ash':     ('#8d8a85', .95, 0),
    'cs_green':   ('#1f6b3a', .5, 0),
})
EMIT.update({'cs_signw': 2.2, 'cs_inner': 1.4, 'cs_lcd': 1.8, 'cs_lcdb': 1.8, 'cs_red_led': 2.0, 'cs_lamp': 2.5, 'cs_tail': 1.5, 'cs_ember': 3.0})
ALPHA.update({'cs_smoke': .55, 'cs_bottle': .4, 'cs_water': .55, 'cs_pill': .7, 'cs_amberg': .45, 'cs_whisky': .75, 'cs_glass2': .3, 'cs_aqua': .6, 'cs_vglass': .14})

# ================================================================ kleine Hilfen
def TXT(body, h, x, y, z, font='din', w=None, rz=0.0, extrude=0.0):
    """Schrift, Vorderseite −y (nach rz-Drehung um z), Mitte bei (x, y, z)."""
    bm = text_bm(body, height=h, width=w, font=font, extrude=extrude)
    if rz: R(bm, rz, 'Z')
    return move(bm, (x, y, z))

def screws(k, pts, y, r=.006, mat='chrome'):
    for x, z in pts: k(CY(r, .004, (x, y - .002, z), 'Y', seg=8), mat)

def vents(k, x0, x1, z0, z1, y, n, mat='frame_dark', horiz=True):
    for i in range(n):
        if horiz:
            z = z0 + (z1 - z0) * (i + .5) / n; k(BX(x0, x1, y - .003, y + .001, z - .004, z + .004), mat)
        else:
            x = x0 + (x1 - x0) * (i + .5) / n; k(BX(x - .004, x + .004, y - .003, y + .001, z0, z1), mat)

def feet(k, w, d, h=.06, r=.025):
    for sx in (-1, 1):
        for sy in (-1, 1):
            k(CY(r, h * .6, (sx * (w / 2 - .06), sy * (d / 2 - .06), h * .3), seg=10), 'rubber')
            k(CY(.008, h * .5, (sx * (w / 2 - .06), sy * (d / 2 - .06), h * .75), seg=6), 'chrome')

def coinpanel(k, x, y, z, w=.12):
    """Münzeinwurf, Rückgabeknopf, Kartenleser, Alters-Scanner – Front bei y, Mitte (x, z)."""
    k(BX(x - w / 2, x + w / 2, y - .012, y, z - .17, z + .17), 'cs_steel', bev=(.004, 1))
    k(BX(x - .03, x + .03, y - .016, y - .011, z + .1, z + .14), 'frame_dark', bev=(.002, 1))
    k(BX(x - .018, x + .018, y - .018, y - .015, z + .118, z + .122), 'cs_black')                       # Münzschlitz
    k(CY(.012, .01, (x + .035, y - .016, z + .12), 'Y', seg=10), 'cs_red_led')                          # Rückgabe
    k(BX(x - .045, x + .045, y - .03, y - .011, z - .02, z + .07), 'cs_black', bev=(.006, 1))            # Kartenleser
    k(BX(x - .03, x + .03, y - .032, y - .029, z + .045, z + .06), 'cs_lcd')
    k(BX(x - .035, x + .035, y - .034, y - .03, z + .005, z + .009), 'frame_dark')                       # Kartenschlitz
    k(CY(.004, .004, (x + .036, y - .033, z + .02), 'Y', seg=6), 'cs_lcd')
    k(BX(x - .04, x + .04, y - .018, y - .011, z - .15, z - .06), 'frame_dark', bev=(.004, 1))            # Alters-Scanner
    k(BX(x - .032, x + .032, y - .02, y - .017, z - .14, z - .07), 'cs_lcdb')
    k(CY(.016, .002, (x, y - .0125, z - .033), 'Y', seg=12), 'sign_red'); k(TXT('18+', .014, x, y - .0145, z - .033, w=.026), 'paint_w')

def lcd(k, x, y, z, w, h, text, mat='cs_lcd'):
    k(BX(x - w / 2 - .008, x + w / 2 + .008, y - .01, y, z - h / 2 - .008, z + h / 2 + .008), 'cs_black', bev=(.003, 1))
    k(BX(x - w / 2, x + w / 2, y - .012, y - .009, z - h / 2, z + h / 2), 'frame_dark')
    if text: k(TXT(text, h * .62, x, y - .0125, z, w=w * .9), mat)

def keypad(k, x, y, z, cols=3, rows=4, s=.026, mat='cs_steel'):
    for i in range(cols):
        for j in range(rows):
            bx_, bz_ = x + (i - (cols - 1) / 2) * s * 1.25, z + ((rows - 1) / 2 - j) * s * 1.2
            k(BX(bx_ - s / 2, bx_ + s / 2, y - .008, y, bz_ - s * .45, bz_ + s * .45), mat, bev=(.003, 1))
            k(BX(bx_ - s * .18, bx_ + s * .18, y - .0085, y - .0075, bz_ - s * .12, bz_ + s * .12), 'frame_dark')

def flap_part(r, name, x0, x1, zt, y, h, mat='cs_black', text=None):
    """Ausgabeklappe: Scharnier oben (z = zt), hängt nach unten vor der Öffnung, schwenkt nach innen (+y)."""
    kf = Kit(name); piv = Vector(((x0 + x1) / 2, y, zt))
    kf(BX(x0, x1, y - .012, y, zt - h, zt - .005), mat, bev=(.004, 1))
    kf(BX(x0 + .02, x1 - .02, y - .016, y - .011, zt - h + .02, zt - h + .05), 'chrome', bev=(.003, 1))
    kf(CY(.006, x1 - x0 - .01, (piv.x, y - .006, zt - .004), 'X', seg=6), 'chrome')
    if text: kf(TXT(text, .022, piv.x, y - .0125, zt - h * .45, w=(x1 - x0) * .6), 'paint_w')
    return kf.done(f'{r.name}.{name}', r, pivot=tuple(piv), part='flap', axis='x', open=-1.1)

def finish(r, dist=.3, wear_h=.25):
    ms = [o for o in _desc(r) if o.type == 'MESH' and not o.get('col')]
    for i, o in enumerate(ms):
        ao(o, keep=ms, dist=dist, strength=.55)
        if wear_h: wear(o, bottom=wear_h, seed=i + 3, amount=.14)
    return r

# ================================================================ 1) Zigarettenautomat
BRANDS = [('CAPE', 'cs_aidw', 'sign_red'), ('NORD', 'steel_blue', 'paint_w'), ('RED 8', 'sign_red', 'paint_w'), ('LUX', 'frame_dark', 'cs_gold'),
          ('SLIM', 'cs_aidw', 'cs_gumb'), ('MINT', 'cs_gumm', 'paint_w'), ('GOLD', 'cs_gold', 'frame_dark'), ('BLUE', 'cs_gumb', 'paint_w'),
          ('OAK', 'cs_cedar', 'paint_w'), ('ROYAL', 'cs_wrap_p', 'cs_gold'), ('ICE', 'cs_aqua', 'steel_blue'), ('VEGA', 'cs_aidw', 'cs_green'),
          ('STAR', 'frame_dark', 'sign_y'), ('DUNE', 'case_tan', 'frame_dark'), ('FIRE', 'cs_orange', 'frame_dark'), ('NOIR', 'cs_black', 'paint_w')]
def build_vend_cig():
    r = root('p_vend_cig', kind='vend', item='cigs'); k = Kit('vc')
    W, D, H = .78, .52, 1.82; x0, x1, y0, y1 = -W / 2, W / 2, -D / 2, D / 2
    k(BX(x0 + .03, x1 - .03, y0 + .03, y1 - .03, 0, .08), 'cs_black', bev=(.01, 1))
    body = BX(x0, x1, y0, y1, .08, H); k(body, 'cs_cig', bev=(.014, 2))
    for sx in (-1, 1):                                                                       # Seitenrippen + Schrauben
        for yy in (-.1, .1): k(BX(sx * W / 2 - .004, sx * W / 2 + .004, yy - .012, yy + .012, .2, H - .1), 'cs_cig_d', bev=(.003, 1))
    # Leuchtkopf
    k(BX(x0 + .025, x1 - .025, y0 - .012, y0 + .02, 1.56, 1.79), 'cs_cig_d', bev=(.006, 1))
    k(BX(x0 + .045, x1 - .045, y0 - .016, y0 - .01, 1.58, 1.77), 'cs_signw')
    k(TXT('TOBACCO', .085, 0, y0 - .018, 1.695, font='impact', w=.6), 'cs_cig_d')
    k(TXT('OPEN 24/7  ·  ID CHECK', .022, 0, y0 - .018, 1.605, w=.5), 'frame_dark')
    # Schubladenfeld 4 × 4
    gx0, gx1, gz0, gz1 = x0 + .04, .19, .62, 1.53
    k(BX(gx0 - .012, gx1 + .012, y0 - .008, y0 + .01, gz0 - .012, gz1 + .012), 'cs_steel', bev=(.004, 1))
    k(BX(gx0, gx1, y0 - .01, y0 - .006, gz0, gz1), 'cs_black')
    cw, rh = (gx1 - gx0) / 4, (gz1 - gz0) / 4
    for j in range(4):
        for i in range(4):
            cx, cz = gx0 + cw * (i + .5), gz1 - rh * (j + .5); nm, bg, fg = BRANDS[j * 4 + i]
            k(BX(cx - cw * .42, cx + cw * .42, y0 - .022, y0 - .01, cz - rh * .05, cz + rh * .44), bg, bev=(.003, 1))      # Sortenfeld (Packungsbild)
            k(BX(cx - cw * .42, cx + cw * .42, y0 - .0235, y0 - .0215, cz + rh * .12, cz + rh * .2), fg)                     # Band
            k(TXT(nm, rh * .1, cx, y0 - .024, cz + rh * .3, w=cw * .7), fg)
            k(BX(cx - cw * .4, cx + cw * .4, y0 - .016, y0 - .01, cz - rh * .2, cz - rh * .1), 'paint_w')                      # Preisschild
            k(TXT(f'${10 + (i + j) % 4 * 2}.00', rh * .07, cx, y0 - .0165, cz - rh * .15, w=cw * .6), 'frame_dark')
            k(BX(cx - cw * .25, cx + cw * .25, y0 - .05, y0 - .03, cz - rh * .42, cz - rh * .3), 'chrome', bev=(.006, 2))       # Zuggriff
            for sx in (-1, 1): k(BX(cx + sx * cw * .23 - .006, cx + sx * cw * .23 + .006, y0 - .032, y0 - .01, cz - rh * .4, cz - rh * .32), 'chrome')
    # Bezahlteil rechts
    lcd(k, .29, y0 - .004, 1.44, .12, .045, '$12.00')
    coinpanel(k, .29, y0 - .004, 1.12, w=.13)
    for i in range(3): k(BX(.24 + i * .05 - .016, .24 + i * .05 + .016, y0 - .012, y0 - .004, .84, .87), ('cs_lcd', 'sign_y', 'sign_red')[i], bev=(.003, 1))
    k(TXT('SELECT · PAY · PULL', .016, .29, y0 - .0045, .8, w=.13), 'paint_w')
    # Ausgabefach
    ox0, ox1, oz0, oz1 = -.27, .2, .3, .52
    k(BX(ox0 - .02, ox1 + .02, y0 - .01, y0 + .004, oz0 - .02, oz1 + .02), 'cs_steel', bev=(.004, 1))
    k(BX(ox0, ox1, y0 - .012, y0 + .2, oz0 - .004, oz0), 'frame_dark')                                 # Fachboden
    k(BX(ox0, ox1, y0 + .19, y0 + .2, oz0, oz1), 'cs_black')                                           # Rückwand des Fachs
    for sx, xx in ((-1, ox0), (1, ox1)): k(BX(xx - .004 * (sx < 0), xx + .004 * (sx > 0), y0 - .01, y0 + .2, oz0, oz1), 'cs_black')
    k(BX(ox0, ox1, y0 - .01, y0 + .2, oz1, oz1 + .004), 'cs_black')
    flap_part(r, 'flap', ox0 + .005, ox1 - .005, oz1, y0 - .004, oz1 - oz0 - .01, text='PUSH')
    # Unterteil: Lüftung, Schloss, Aufkleber
    vents(k, -.3, .3, .12, .26, y0, 7)
    k(CY(.014, .012, (.31, y0 - .01, .2), 'Y', seg=12), 'chrome'); k(BX(.306, .314, y0 - .017, y0 - .015, .192, .208), 'frame_dark')
    k(BX(-.36, -.24, y0 - .002, y0, .55, .6), 'sign_y')
    k(TXT('NO SALE UNDER 18', .012, -.3, y0 - .0025, .575, w=.11), 'frame_dark')
    screws(k, [(x0 + .03, .1), (x1 - .03, .1), (x0 + .03, H - .03), (x1 - .03, H - .03)], y0)
    k.done('p_vend_cig.body', r)
    mark('m_out', (-.035, y0 + .08, oz0 + .002), r); mark('m_stand', (0, y0 - .55, 0), r); mark('m_screen', (.29, y0 - .02, 1.44), r)
    mark('light_sign', (0, y0 - .25, 1.68), r, color='#ffcf95', power=14, kind='point')
    colx(r, x0, x1, y0, y1, 0, H)
    return finish(r)

# ================================================================ Dosen/Flaschen für Automaten und Waren
def can_bm(k, x, y, z, mat, band='cs_volt_k', r=.033, h=.168, seg=12, logo=True):
    k(CY(r * .86, .01, (x, y, z + .005), seg=seg), 'cs_steel')
    k(CY(r, h - .024, (x, y, z + .01 + (h - .024) / 2), seg=seg), mat, sharp=60)
    k(CY(r * .86, .012, (x, y, z + h - .008), seg=seg, r2=r * .8), 'cs_steel')
    if band: k(CY(r * 1.01, .03, (x, y, z + h * .55), seg=seg), band, sharp=60)
    if logo: k(BX(x - r * .45, x + r * .45, y - r - .002, y - r + .006, z + h * .3, z + h * .45), band or 'paint_w')

def bottle_bm(k, x, y, z, mat, cap='frame_dark', r=.032, h=.2, seg=10, label='paint_w'):
    k(loft([circ(r * .9, z, seg, x, y), circ(r, z + .01, seg, x, y), circ(r, z + h * .62, seg, x, y), circ(r * .45, z + h * .82, seg, x, y),
            circ(r * .38, z + h * .9, seg, x, y)], True, True), mat, sharp=60)
    k(CY(r * .42, h * .1, (x, y, z + h * .95), seg=seg), cap)
    if label: k(CY(r * 1.01, h * .26, (x, y, z + h * .35), seg=seg), label, sharp=60)

def shake_bm(k, x, y, z, flav):
    """Proteinshake-Flasche Ø 0,065 × 0,2 m: Schraubkappe schwarz, Etikett je Sorte."""
    r = .0325; seg = 12
    k(loft([circ(r * .92, z, seg, x, y), circ(r, z + .008, seg, x, y), circ(r, z + .14, seg, x, y), circ(r * .82, z + .16, seg, x, y)], True, True), 'cs_aidw', sharp=60)
    k(CY(r * .84, .04, (x, y, z + .18), seg=seg), 'cs_black')
    for i in range(8): a = 2 * PI * i / 8; k(BX(x + math.cos(a) * r * .84 - .002, x + math.cos(a) * r * .84 + .002, y + math.sin(a) * r * .84 - .002, y + math.sin(a) * r * .84 + .002, z + .162, z + .198), 'frame_dark')
    k(CY(r * 1.012, .09, (x, y, z + .075), seg=seg), flav, sharp=60)
    k(BX(x - .02, x + .02, y - r - .004, y - r + .002, z + .06, z + .09), 'cs_black')

def chips_bm(k, x, y, z, mat, w=.11, h=.15, d=.045):
    """Chipstüte stehend (Kissenform), Vorderseite −y."""
    rings = []
    for t in (0, .12, .5, .88, 1):
        zz = z + h * t; sq = .35 + .65 * math.sin(PI * min(1, max(0, (t - .02) / .96)))
        rings.append([Vector((x + w / 2 * math.cos(a), y + d / 2 * sq * math.sin(a), zz)) for a in [2 * PI * i / 10 for i in range(10)]])
    k(loft(rings, True, True), mat, sharp=70)
    k(BX(x - w * .3, x + w * .3, y - d / 2 * .9 - .002, y - d / 2 * .7, z + h * .45, z + h * .62), 'sign_y')
    k(BX(x - w * .5, x + w * .5, y - .004, y + .004, z + h - .012, z + h), mat)
    k(BX(x - w * .5, x + w * .5, y - .004, y + .004, z, z + .012), mat)

def bar_bm(k, x, y, z, mat, L=.15, w=.05, h=.022, stand=True):
    """Schokoriegel in Folie (stehend: Länge in z)."""
    if stand:
        k(BX(x - w / 2, x + w / 2, y - h / 2, y + h / 2, z + .01, z + L - .01), mat, bev=(.004, 1))
        for zz in (z, z + L - .01): k(BX(x - w / 2 - .002, x + w / 2 + .002, y - .002, y + .002, zz, zz + .01), mat)
        k(BX(x - w * .35, x + w * .35, y - h / 2 - .002, y - h / 2, z + L * .35, z + L * .6), 'sign_y' if mat != 'cs_wrap_y' else 'cs_choco')
    else:
        k(BX(x - L / 2 + .01, x + L / 2 - .01, y - w / 2, y + w / 2, z, z + h), mat, bev=(.004, 1))
        for xx in (x - L / 2, x + L / 2 - .01): k(BX(xx, xx + .01, y - w / 2 - .002, y + w / 2 + .002, z + h / 2 - .002, z + h / 2 + .002), mat)

def coil(k, x, y0, y1, z, r=.032, turns=4, mat='chrome'):
    pts = []; n = turns * 7
    for i in range(n + 1):
        a = 2 * PI * i / 7; pts.append((x + r * math.cos(a), y0 + (y1 - y0) * i / n, z + r + r * math.sin(a)))
    k(tube(pts, .0028, 4), mat, sharp=80)
    k(CY(.012, .03, (x, y1 + .015, z + r), 'Y', seg=8), 'frame_dark')

# ================================================================ 2) Getränkeautomat
def glassfront(k, x0, x1, z0, z1, y0, depth, inner='cs_inner', frame='cs_black'):
    fr = .03                                                                                     # Rahmen (vier Leisten, innen frei)
    for bx0, bx1, bz0, bz1 in ((x0 - fr, x1 + fr, z0 - fr, z0), (x0 - fr, x1 + fr, z1, z1 + fr), (x0 - fr, x0, z0, z1), (x1, x1 + fr, z0, z1)):
        k(BX(bx0, bx1, y0 - .014, y0 + .004, bz0, bz1), frame, bev=(.004, 1))
    k(BX(x0, x1, y0 + .004, y0 + depth, z0 - .004, z0), 'cs_inner'); k(BX(x0, x1, y0 + .004, y0 + depth, z1, z1 + .004), 'cs_inner')
    k(BX(x0, x1, y0 + depth - .01, y0 + depth, z0, z1), inner)                                    # Leuchtrückwand
    k(BX(x0 - .01, x0, y0, y0 + depth, z0, z1), 'cs_inner'); k(BX(x1, x1 + .01, y0, y0 + depth, z0, z1), 'cs_inner')
    k(BX(x0, x1, y0 - .008, y0 - .004, z0, z1), 'cs_vglass')

def build_vend_drink():
    r = root('p_vend_drink', kind='vend', item='energy'); k = Kit('vd')
    W, D, H = .92, .8, 1.94; x0, x1, y0, y1 = -W / 2, W / 2, -D / 2, D / 2
    feet(k, W, D)
    k(BX(x0, x1, y0, y1, .06, H), 'cs_drk', bev=(.016, 2))
    k(BX(x0 + .01, x1 - .01, y0 + .01, y1 - .01, H, H + .01), 'cs_drk_d')
    for sx in (-1, 1):                                                                             # Blitz-Grafik an den Seiten
        bm = plate([(-.12, .3), (.05, .3), (-.02, .05), (.12, .05), (-.08, -.35), (-.01, -.05), (-.12, -.05)], (sx * (W / 2 + .001), 0, 1.0), (0, -sx, 0), (0, 0, 1), (sx, 0, 0), 0)
        k(bm, 'cs_volt')
    gx0, gx1, gz0, gz1, dep = x0 + .05, .14, .6, 1.82, .66
    glassfront(k, gx0, gx1, gz0, gz1, y0, dep)
    shelves = [('cs_volt', 'cs_volt_k'), ('cs_cola', 'paint_w'), ('aqua', None), ('cs_orange', 'paint_w'), ('cs_volt_k', 'cs_volt')]
    for j, (m1, m2) in enumerate(shelves):
        z = gz0 + .02 + j * .24
        k(BX(gx0, gx1, y0, y0 + dep - .02, z - .012, z), 'chrome')                                   # Fachboden
        k(BX(gx0, gx1, y0 + .005, y0 + .012, z - .045, z - .012), 'paint_w')                          # Preisleiste
        for i in range(5):
            cx = gx0 + .055 + i * (gx1 - gx0 - .11) / 4
            k(TXT(f'{j + 1}{i + 1}', .016, cx, y0 + .0045, z - .03, w=.03), 'frame_dark')
            for dd in (.08, .19):
                if m1 == 'aqua': bottle_bm(k, cx, y0 + dd, z, 'cs_aqua', cap='cs_gumb', r=.03, h=.2, seg=8, label='cs_gumb')
                else: can_bm(k, cx, y0 + dd, z, m1, band=m2, seg=10, logo=dd < .1)
    # Bedienteil rechts
    px = .3
    k(BX(.17, x1 - .03, y0 - .006, y0, 1.5, 1.86), 'cs_drk_d', bev=(.004, 1))
    k(TXT('VOLT', .085, px, y0 - .007, 1.72, font='impact', w=.22), 'cs_volt')
    k(plate([(-.03, .05), (.01, .05), (-.005, .005), (.03, .005), (-.02, -.06), (-.002, -.01), (-.03, -.01)], (px, y0 - .007, 1.58), (1, 0, 0), (0, 0, 1), (0, -1, 0), 0), 'cs_volt')
    k(TXT('ICE COLD', .02, px, y0 - .007, 1.53, w=.2), 'paint_w')
    lcd(k, px, y0, 1.38, .16, .045, 'SELECT')
    keypad(k, px, y0, 1.18, 3, 4, .03)
    coinpanel(k, px, y0, .86, w=.18)
    # Ausgabeschacht
    ox0, ox1, oz0, oz1 = -.38, .1, .16, .46
    k(BX(ox0 - .025, ox1 + .025, y0 - .012, y0 + .004, oz0 - .025, oz1 + .025), 'cs_black', bev=(.006, 1))
    k(BX(ox0, ox1, y0 - .012, y0 + .3, oz0 - .004, oz0), 'frame_dark')
    k(BX(ox0, ox1, y0 + .29, y0 + .3, oz0, oz1), 'cs_black')
    k(BX(ox0, ox1, y0 - .012, y0 + .3, oz1, oz1 + .004), 'cs_black')
    flap_part(r, 'flap', ox0 + .005, ox1 - .005, oz1, y0 - .006, oz1 - oz0 - .01, mat='cs_smoke', text='PUSH')
    k(CY(.04, .04, (px, y0 - .02, .42), 'Y', seg=12), 'cs_black'); k(CY(.03, .01, (px, y0 - .04, .42), 'Y', seg=12), 'frame_dark')    # Wechselgeld
    vents(k, .18, x1 - .05, .1, .3, y0, 5)
    k(CY(.014, .012, (.4, y0 - .008, 1.0), 'Y', seg=12), 'chrome')
    k.done('p_vend_drink.body', r)
    mark('m_out', (-.14, y0 + .1, oz0 + .002), r); mark('m_stand', (0, y0 - .55, 0), r); mark('m_screen', (px, y0 - .02, 1.38), r)
    mark('light_in', (-.14, y0 + .2, 1.25), r, color='#e8f4ff', power=18, kind='point')
    colx(r, x0, x1, y0, y1, 0, H + .01)
    return finish(r)

# ================================================================ 3) Snackautomat
def build_vend_snack():
    r = root('p_vend_snack', kind='vend', item='choco'); k = Kit('vs')
    W, D, H = .92, .8, 1.88; x0, x1, y0, y1 = -W / 2, W / 2, -D / 2, D / 2
    feet(k, W, D)
    k(BX(x0, x1, y0, y1, .06, H), 'cs_snk', bev=(.016, 2))
    for sx in (-1, 1): k(BX(sx * W / 2 - .003, sx * W / 2 + .003, y0 + .04, y1 - .04, H - .2, H - .12), 'cs_snk_o')
    gx0, gx1, gz0, gz1, dep = x0 + .05, .14, .52, 1.78, .62
    glassfront(k, gx0, gx1, gz0, gz1, y0, dep)
    prods = [('chips', 'cs_chips_r'), ('chips', 'cs_chips_g'), ('bar', 'cs_wrap_p'), ('bar', 'cs_wrap_y'),
             ('chips', 'cs_chips_b'), ('cookie', 'cs_cookie'), ('bar', 'cs_choco'), ('chips', 'cs_snk_o')]
    for j in range(5):
        z = gz0 + .02 + j * .25
        k(BX(gx0, gx1, y0, y0 + dep - .02, z - .012, z), 'cs_steel')
        k(BX(gx0, gx1, y0 + .002, y0 + .01, z - .04, z - .012), 'cs_snk_o')
        for i in range(4):
            cx = gx0 + .065 + i * (gx1 - gx0 - .13) / 3
            coil(k, cx, y0 + .06, y0 + dep - .05, z, r=.03, turns=4)
            kind_, m = prods[(i + j * 3) % len(prods)]
            for dd in (.06, .2):
                if kind_ == 'chips': chips_bm(k, cx, y0 + dd, z + .005, m, w=.1, h=.17, d=.05)
                elif kind_ == 'bar': bar_bm(k, cx, y0 + dd, z + .005, m, L=.15, w=.055, h=.02)
                else:
                    k(BX(cx - .045, cx + .045, y0 + dd - .02, y0 + dd + .02, z + .005, z + .13), m, bev=(.006, 1))
                    k(BX(cx - .035, cx + .035, y0 + dd - .022, y0 + dd - .019, z + .03, z + .1), 'cs_paper')
            k(TXT(f'{"ABCDE"[j]}{i + 1}', .016, cx, y0 + .0015, z - .026, w=.03), 'paint_w')
    px = .3
    k(BX(.17, x1 - .03, y0 - .006, y0, 1.5, 1.8), 'cs_snk_o', bev=(.004, 1))
    k(TXT('MUNCH', .07, px, y0 - .007, 1.69, font='impact', w=.22), 'cs_snk')
    k(TXT('SNACKS · SWEETS', .018, px, y0 - .007, 1.56, w=.2), 'cs_snk')
    lcd(k, px, y0, 1.36, .16, .045, 'A1-E4')
    keypad(k, px, y0, 1.14, 3, 4, .03, mat='cs_snk_o')
    coinpanel(k, px, y0, .84, w=.18)
    ox0, ox1, oz0, oz1 = -.38, .1, .14, .42
    k(BX(ox0 - .025, ox1 + .025, y0 - .012, y0 + .004, oz0 - .025, oz1 + .025), 'cs_black', bev=(.006, 1))
    k(BX(ox0, ox1, y0 - .012, y0 + .3, oz0 - .004, oz0), 'frame_dark')
    k(BX(ox0, ox1, y0 + .29, y0 + .3, oz0, oz1), 'cs_black')
    k(BX(ox0, ox1, y0 - .012, y0 + .3, oz1, oz1 + .004), 'cs_black')
    flap_part(r, 'flap', ox0 + .005, ox1 - .005, oz1, y0 - .006, oz1 - oz0 - .01, mat='cs_smoke', text='PUSH')
    vents(k, .18, x1 - .05, .1, .3, y0, 5)
    k(CY(.014, .012, (.4, y0 - .008, .98), 'Y', seg=12), 'chrome')
    k.done('p_vend_snack.body', r)
    mark('m_out', (-.14, y0 + .1, oz0 + .002), r); mark('m_stand', (0, y0 - .55, 0), r); mark('m_screen', (px, y0 - .02, 1.36), r)
    mark('light_in', (-.14, y0 + .2, 1.2), r, color='#fff2e0', power=16, kind='point')
    colx(r, x0, x1, y0, y1, 0, H)
    return finish(r)

# ================================================================ 4) Kaffeevollautomat
def build_coffee():
    r = root('p_coffee', kind='coffee', item='coffee'); k = Kit('co')
    W, D, H = .3, .42, .41; x0, x1, y0, y1 = -W / 2, W / 2, -D / 2 + .04, D / 2
    k(BX(x0, x1, y0, y1, .0, .05), 'cs_black', bev=(.008, 2))                                       # Sockel
    k(BX(x0 + .005, x1 - .005, y0 + .07, y1, .05, H - .03), 'cs_steel', bev=(.012, 2))                # Gehäuse (Edelstahl)
    k(BX(x0, x1, y0 + .06, y0 + .1, .05, H), 'cs_black', bev=(.01, 2))                               # Front schwarz
    k(BX(x0 + .005, x1 - .005, y0 + .1, y1 - .005, H - .03, H), 'cs_black', bev=(.008, 1))           # Deckel
    k(BX(x0 + .02, x1 - .02, y1 - .14, y1 - .03, H, H + .006), 'cs_steel')                           # Tassenwärmer
    k(loft([rrect(.11, .1, H, .02, 3, -.06, .07), rrect(.12, .11, H + .035, .025, 3, -.06, .07)], False, True), 'cs_smoke')   # Bohnenbehälter
    k(BX(-.11, -.01, .025, .115, H + .002, H + .03), 'cs_bean')
    # Bedienfeld
    lcd(k, 0, y0 + .06, .33, .12, .045, 'READY', 'cs_lcdb')
    for i, (bx_, bz_) in enumerate([(-.1, .33), (.1, .33), (-.1, .27), (-.05, .27), (.05, .27), (.1, .27)]):
        k(CY(.011, .006, (bx_, y0 + .057, bz_), 'Y', seg=12), 'cs_steel'); k(CY(.005, .002, (bx_, y0 + .053, bz_), 'Y', seg=8), 'cs_lcdb' if i < 2 else 'paint_w')
    k(CY(.018, .014, (0, y0 + .052, .27), 'Y', seg=16), 'chrome')                                   # Drehknopf
    # Auslauf
    k(BX(-.04, .04, y0 - .005, y0 + .07, .17, .23), 'cs_black', bev=(.01, 2))
    for sx in (-1, 1): k(CY(.006, .02, (sx * .014, y0 + .01, .16), seg=8), 'chrome')
    k(BX(-.035, .035, y0 - .008, y0 - .004, .205, .222), 'cs_steel')
    k(TXT('C&C', .012, 0, y0 - .009, .213), 'frame_dark')
    # Tropfschale mit Gitter
    k(BX(-.13, .13, y0 - .05, y0 + .07, .0, .03), 'cs_black', bev=(.006, 1))
    for i in range(9): x = -.12 + i * .03; k(BX(x - .006, x + .006, y0 - .045, y0 + .065, .03, .034), 'cs_steel')
    k(CY(.008, .004, (.1, y0 - .051, .015), 'Y', seg=10), 'sign_red')
    # Wassertank rechts (Rauchglas) + Wasser
    k(BX(x1 - .005, x1 + .03, .02, y1 - .03, .06, .35), 'cs_smoke', bev=(.006, 1))
    k(BX(x1, x1 + .025, .025, y1 - .035, .065, .25), 'cs_water')
    k(CY(.004, .004, (x1 - .003, y0 + .14, .37), 'Y', seg=6), 'cs_lcdb')
    k.done('p_coffee.body', r)
    mark('m_cup', (0, y0 + .015, .034), r); mark('m_steam', (0, y0 + .01, .16), r); mark('m_stand', (0, y0 - .55, 0), r)
    mark('light_led', (0, y0 - .02, .3), r, color='#8fd4ff', power=1.2, kind='point')
    colx(r, x0, x1 + .03, y0 - .05, y1, 0, H + .04)
    return finish(r, dist=.12, wear_h=0)

# ================================================================ 5) Wasserspender
def build_water():
    r = root('p_water', kind='water', item='water'); k = Kit('wa')
    W, D = .31, .33; x0, x1, y0, y1 = -W / 2, W / 2, -D / 2, D / 2
    k(BX(x0 + .01, x1 - .01, y0 + .01, y1 - .01, 0, .05), 'frame_dark', bev=(.006, 1))
    k(BX(x0, x1, y0, y1, .05, 1.02), 'paint_w', bev=(.02, 2))
    k(BX(x0 + .02, x1 - .02, y0 - .004, y0 + .01, .1, .42), 'steel_grey', bev=(.006, 1))             # Tür unten
    vents(k, x0 + .05, x1 - .05, .15, .3, y0 - .004, 6)
    # Zapfnische
    k(BX(x0 + .03, x1 - .03, y0 - .005, y0 + .1, .55, .9), 'steel_grey', bev=(.01, 1))
    k(BX(x0 + .045, x1 - .045, y0 - .006, y0 + .09, .57, .88), 'frame_dark')
    k(BX(x0 + .05, x1 - .05, y0 - .04, y0 + .08, .55, .58), 'cs_black', bev=(.004, 1))                # Tropfschale
    for i in range(7): k(BX(x0 + .06 + i * .03 - .004, x0 + .06 + i * .03 + .004, y0 - .035, y0 + .07, .58, .584), 'chrome')
    for sx, m in ((-1, 'cs_gumb'), (1, 'sign_red')):
        k(BX(sx * .06 - .022, sx * .06 + .022, y0 - .04, y0 + .02, .8, .84), m, bev=(.006, 2))
        k(CY(.008, .03, (sx * .06, y0 - .02, .77), seg=8), 'chrome')
    k(TXT('COLD', .014, -.06, y0 - .007, .86, w=.05), 'cs_gumb'); k(TXT('HOT', .014, .06, y0 - .007, .86, w=.05), 'sign_red')
    k(CY(.003, .003, (0, y0 - .006, .95), 'Y', seg=6), 'cs_lcd'); k(CY(.003, .003, (.03, y0 - .006, .95), 'Y', seg=6), 'cs_red_led')
    # Becherspender rechts
    k(CY(.042, .3, (x1 + .045, -.04, .78), seg=12), 'glass')
    for i in range(12): k(CY(.036, .02, (x1 + .045, -.04, .64 + i * .022), seg=10, r2=.04), 'cs_cup')
    k(BX(x1, x1 + .01, -.08, 0, .7, .86), 'steel_grey')
    # Flasche 19 l
    k(BX(x0 + .01, x1 - .01, y0 + .01, y1 - .01, 1.02, 1.05), 'steel_grey', bev=(.006, 1))
    bz = 1.05
    k(loft([circ(.04, bz, 16), circ(.06, bz + .03, 16), circ(.13, bz + .1, 16), circ(.135, bz + .16, 16), circ(.13, bz + .2, 16), circ(.135, bz + .26, 16),
            circ(.13, bz + .3, 16), circ(.135, bz + .36, 16), circ(.12, bz + .44, 16), circ(.1, bz + .47, 16)], True, True), 'cs_bottle', sharp=70)
    kw = Kit('water')
    kw(loft([circ(.11, bz + .1, 14), circ(.122, bz + .14, 14), circ(.122, bz + .4, 14)], True, True), 'cs_water', sharp=70)
    kw.done('p_water.water', r, pivot=(0, 0, bz + .1), part='water', axis='z')
    k(BX(-.05, .05, -.136, -.12, bz + .2, bz + .3), 'cs_gumb')
    k.done('p_water.body', r)
    mark('m_cup', (0, y0 + .02, .585), r); mark('m_stand', (0, y0 - .55, 0), r)
    colx(r, x0, x1 + .09, y0 - .04, y1, 0, 1.05); colx(r, -.135, .135, -.135, .135, 1.05, 1.52)
    return finish(r, dist=.2)

# ================================================================ 6) Getränkekühlschrank (Proteinshakes)
FLAV = ['cs_shake_c', 'cs_shake_v', 'cs_shake_s']
def build_fridge():
    r = root('p_fridge', kind='fridge', item='shake', stock=12); k = Kit('fr')
    W, D, H = .6, .62, 1.82; x0, x1, y0, y1 = -W / 2, W / 2, -D / 2, D / 2
    k(BX(x0, x1, y0 + .04, y1, 0, H), 'cs_fridge', bev=(.016, 2))
    k(BX(x0 + .02, x1 - .02, y0 + .02, y0 + .05, .02, .14), 'cs_black'); vents(k, x0 + .06, x1 - .06, .03, .13, y0 + .02, 5)
    k(BX(x0 + .01, x1 - .01, y0 + .02, y0 + .05, H - .22, H - .02), 'cs_black', bev=(.006, 1))       # Leuchtkopf
    k(BX(x0 + .03, x1 - .03, y0 + .016, y0 + .02, H - .2, H - .04), 'cs_signw')
    k(TXT('PROTEIN', .07, 0, y0 + .014, H - .1, font='impact', w=.42), 'cs_black')
    k(TXT('STAY STRONG · ICE COLD', .018, 0, y0 + .014, H - .17, w=.42), 'cs_black')
    # Innenraum
    ix0, ix1, iz0, iz1 = x0 + .04, x1 - .04, .16, H - .25
    k(BX(ix0, ix1, y1 - .06, y1 - .05, iz0, iz1), 'cs_inner')
    k(BX(ix0 - .01, ix0, y0 + .06, y1 - .05, iz0, iz1), 'cs_fridge'); k(BX(ix1, ix1 + .01, y0 + .06, y1 - .05, iz0, iz1), 'cs_fridge')
    SH = [.2, .52, .84, 1.16]; si = 0
    for z in SH:
        for i in range(9): x = ix0 + .01 + i * (ix1 - ix0 - .02) / 8; k(rod((x, y0 + .08, z), (x, y1 - .07, z), .003, 4), 'chrome')
        k(rod((ix0, y0 + .08, z), (ix1, y0 + .08, z), .004, 4), 'chrome')
        k(BX(ix0, ix1, y0 + .07, y0 + .085, z - .03, z), 'paint_w')
        for i in range(3):
            ks = Kit(f's_{si}'); x = ix0 + .085 + i * (ix1 - ix0 - .17) / 2
            shake_bm(ks, x, -.02, z + .003, FLAV[(si + i) % 3])
            ks.done(f'p_fridge.s_{si}', r, pivot=(x, -.02, z), part=f's_{si}'); si += 1
    # Tür mit Glas: Band rechts (Spielplatz an der Westwand, Front nach Osten → Tür schwenkt nach Norden, weg von der Küchenzeile)
    kd = Kit('door'); hx, hy = x1 - .01, y0 + .02
    for bx0, bx1, bz0, bz1 in ((x0 + .01, x1 - .01, .15, .2), (x0 + .01, x1 - .01, H - .28, H - .23), (x0 + .01, x0 + .05, .2, H - .28), (x1 - .05, x1 - .01, .2, H - .28)):
        kd(BX(bx0, bx1, y0, y0 + .04, bz0, bz1), 'cs_black', bev=(.006, 1))
    kd(BX(x0 + .05, x1 - .05, y0 + .016, y0 + .024, .2, H - .28), 'cs_vglass')
    kd(BX(x0 + .035, x0 + .05, y0 - .05, y0 - .03, .5, 1.25), 'chrome', bev=(.006, 1))
    for zz in (.6, 1.15): kd(BX(x0 + .035, x0 + .05, y0 - .03, y0, zz - .012, zz + .012), 'chrome')
    kd(TXT('PUSH TO CLOSE', .014, 0, y0 - .002, .17, w=.3), 'paint_w')
    # Glasfläche braucht Löcher nicht: Glas liegt über dem Rahmen (alpha)
    kd.done('p_fridge.door', r, pivot=(hx, hy, 0), part='door', axis='z', open=1.6)   # + = nach außen (Band rechts)
    k.done('p_fridge.body', r)
    mark('m_stand', (0, y0 - .6, 0), r); mark('light_in', (0, 0, 1.3), r, color='#e8f6ff', power=10, kind='point')
    colx(r, x0, x1, y0, y1, 0, H)
    return finish(r)

# ================================================================ 7) Erste-Hilfe-Wandschrank (Ursprung: Mitte Unterkante der Rückwand)
def medkit_bm(k, x, y, z, L=.19, D=.12, Hh=.065, rot=False):
    """Verbandstasche rot mit weißem Kreuz, Reißverschluss; liegend (L in x) oder hochkant (rot=True: L in z)."""
    if not rot:
        k(BX(x - L / 2, x + L / 2, y - D / 2, y + D / 2, z, z + Hh), 'cs_kitred', bev=(.012, 2))
        k(BX(x - L / 2 - .002, x + L / 2 + .002, y - D / 2 - .002, y + D / 2 + .002, z + Hh * .62, z + Hh * .7), 'frame_dark')
        k(BX(x - .03, x + .03, y - .01, y + .01, z + Hh, z + Hh + .002), 'paint_w'); k(BX(x - .01, x + .01, y - .03, y + .03, z + Hh, z + Hh + .002), 'paint_w')
        k(BX(x + L / 2 - .01, x + L / 2 + .012, y - .01, y + .01, z + Hh * .55, z + Hh * .75), 'chrome')
    else:
        k(BX(x - D / 2, x + D / 2, y - Hh / 2, y + Hh / 2, z, z + L), 'cs_kitred', bev=(.012, 2))
        k(BX(x - .025, x + .025, y - Hh / 2 - .002, y - Hh / 2, z + L / 2 - .008, z + L / 2 + .008), 'paint_w')
        k(BX(x - .008, x + .008, y - Hh / 2 - .002, y - Hh / 2, z + L / 2 - .025, z + L / 2 + .025), 'paint_w')
        k(BX(x - D / 2 - .002, x + D / 2 + .002, y + Hh * .1, y + Hh * .18, z, z + L), 'frame_dark')

def pills_bm(k, x, y, z, r=.0225, h=.085):
    k(CY(r, h * .78, (x, y, z + h * .39), seg=12), 'cs_pill', sharp=70)
    k(CY(r * 1.06, h * .22, (x, y, z + h * .78 + h * .11), seg=12), 'cs_aidw')
    for i in range(10): a = 2 * PI * i / 10; k(BX(x + math.cos(a) * r * 1.06 - .0015, x + math.cos(a) * r * 1.06 + .0015, y + math.sin(a) * r * 1.06 - .0015, y + math.sin(a) * r * 1.06 + .0015, z + h * .8, z + h * .98), 'paint_w')
    k(CY(r * 1.01, h * .4, (x, y, z + h * .36), seg=12), 'cs_aidw', sharp=70)
    k(BX(x - .01, x + .01, y - r - .002, y - r + .002, z + h * .25, z + h * .45), 'sign_red')

def build_firstaid():
    r = root('p_firstaid', kind='firstaid', item='medkit', stock=8, wall=1); k = Kit('fa')
    W, D, H = .46, .17, .56; x0, x1, y0, y1 = -W / 2, W / 2, -D, 0
    k(BX(x0 - .03, x1 + .03, -.012, 0, -.03, H + .26), 'steel_grey', bev=(.006, 1))                  # Montageplatte (mit Schildfeld)
    for zz in (.05, H - .05, H + .2):                                                              # Gitterklemmen hinten
        for sx in (-1, 1):
            k(BX(sx * .16 - .02, sx * .16 + .02, 0, .045, zz - .012, zz + .012), 'frame_dark', bev=(.003, 1))
            k(BX(sx * .16 - .02, sx * .16 + .02, .035, .045, zz - .05, zz + .012), 'frame_dark')
    k(BX(x0, x1, y0, -.012, 0, H), 'cs_aidg', bev=(.012, 2))
    k(BX(x0 + .02, x1 - .02, y0 + .02, -.014, .02, H - .02), 'cs_aidw')                                # Innenraum
    for z in (.19, .37): k(BX(x0 + .02, x1 - .02, y0 + .02, -.014, z - .008, z), 'cs_aidw', bev=(.002, 1))
    # Schild über dem Schrank
    k(BX(x0 + .02, x1 - .02, -.02, -.012, H + .04, H + .24), 'cs_aidg', bev=(.004, 1))
    k(BX(x0 + .04, x0 + .2, -.022, -.019, H + .06, H + .22), 'paint_w')
    k(BX(x0 + .1, x0 + .14, -.024, -.021, H + .08, H + .2), 'cs_aidg'); k(BX(x0 + .06, x0 + .18, -.024, -.021, H + .12, H + .16), 'cs_aidg')
    k(TXT('FIRST', .05, .08, -.023, H + .18, font='impact', w=.2), 'paint_w'); k(TXT('AID', .05, .08, -.023, H + .1, font='impact', w=.2), 'paint_w')
    # Inhalt: Verbandstaschen (unten/mitte), Tablettendosen (oben)
    for i in range(4):
        kk = Kit(f'kit_{i}'); x = (-.105, .105, -.105, .105)[i]; z = .022 if i < 2 else .2
        medkit_bm(kk, x, y0 + .08, z, L=.17, D=.11, Hh=.06)
        kk.done(f'p_firstaid.kit_{i}', r, pivot=(x, y0 + .08, z), part=f'kit_{i}')
    for i in range(4):
        kp = Kit(f'pill_{i}'); x = -.15 + i * .1; z = .372
        pills_bm(kp, x, y0 + .08, z)
        kp.done(f'p_firstaid.pill_{i}', r, pivot=(x, y0 + .08, z), part=f'pill_{i}')
    # Tür
    kd = Kit('door')
    kd(BX(x0, x1, y0 - .02, y0, 0, H), 'cs_aidg', bev=(.01, 2))
    kd(BX(x0 + .05, x1 - .05, y0 - .022, y0 - .019, .06, H - .06), 'paint_w', bev=(.002, 1))
    kd(BX(-.03, .03, y0 - .025, y0 - .021, .12, H - .12), 'cs_aidg'); kd(BX(-.12, .12, y0 - .025, y0 - .021, H / 2 - .03, H / 2 + .03), 'cs_aidg')
    kd(BX(x1 - .045, x1 - .025, y0 - .045, y0 - .02, H / 2 - .06, H / 2 + .06), 'chrome', bev=(.004, 1))
    kd(BX(x0 + .005, x0 + .015, y0 - .025, y0 - .015, .05, .12), 'chrome'); kd(BX(x0 + .005, x0 + .015, y0 - .025, y0 - .015, H - .12, H - .05), 'chrome')
    kd(TXT('IN CASE OF INJURY', .014, 0, y0 - .023, .035, w=.3), 'frame_dark')
    kd.done('p_firstaid.door', r, pivot=(x0 + .01, y0 - .01, 0), part='door', axis='z', open=-1.7)
    k.done('p_firstaid.body', r)
    mark('m_stand', (0, -.65, 0), r)
    colx(r, x0, x1, y0 - .03, 0, 0, H)
    return finish(r, dist=.12, wear_h=0)

# ================================================================ 8) Humidor
def cigar_bm(k, x, y, z, L=.15, rr=.0105, axis='Y', band=True):
    seg = 10
    if axis == 'Y':
        pts = [(0, .6), (.02, 1), (L - .012, 1), (L - .004, .85), (L, .55)]
        rings = [circ(rr * s, 0, seg) for _, s in pts]
        bm = loft([[Vector((p.x, t - L / 2, p.y)) for p in ring] for (t, _), ring in zip(pts, rings)], True, True)
        k(move(bm, (x, y, z + rr)), 'cs_cigar', sharp=70)
        if band: k(CY(rr * 1.06, .018, (x, y - L / 2 + .035, z + rr), 'Y', seg=seg), 'cs_gold', sharp=70); k(CY(rr * 1.065, .006, (x, y - L / 2 + .035, z + rr), 'Y', seg=seg), 'sign_red', sharp=70)
    else:
        pts = [(0, .6), (.02, 1), (L - .012, 1), (L - .004, .85), (L, .55)]
        bm = loft([[Vector((t - L / 2, p.x, p.y)) for p in circ(rr * s, 0, seg)] for t, s in pts], True, True)
        k(move(bm, (x, y, z + rr)), 'cs_cigar', sharp=70)
        if band: k(CY(rr * 1.06, .018, (x - L / 2 + .035, y, z + rr), 'X', seg=seg), 'cs_gold', sharp=70); k(CY(rr * 1.065, .006, (x - L / 2 + .035, y, z + rr), 'X', seg=seg), 'sign_red', sharp=70)

def build_humidor():
    r = root('p_humidor', kind='humidor', item='cigar', stock=10); k = Kit('hu')
    W, D, H = .32, .23, .095; x0, x1, y0, y1 = -W / 2, W / 2, -D / 2, D / 2
    for sx in (-1, 1):
        for sy in (-1, 1): k(CY(.012, .008, (sx * (W / 2 - .025), sy * (D / 2 - .025), .004), seg=10), 'cs_gold')
    k(BX(x0, x1, y0, y1, .008, H), 'cs_mahog', bev=(.006, 2))
    k(BX(x0 + .012, x1 - .012, y0 + .012, y1 - .012, .02, H + .001), 'cs_cedar')                        # Zedernfutter
    k(BX(x0 - .001, x1 + .001, y0 - .001, y1 + .001, .03, .034), 'cs_gold')                              # Intarsienlinie
    k(CY(.024, .008, (-.07, y0 - .004, .055), 'Y', seg=16), 'cs_gold'); k(CY(.019, .002, (-.07, y0 - .008, .055), 'Y', seg=16), 'cs_aidw')   # Hygrometer
    k(BX(-.0715, -.0685, y0 - .0095, y0 - .0085, .055, .072), 'frame_dark')
    k(TXT('70%', .006, -.07, y0 - .0092, .046), 'frame_dark')
    k(BX(.06, .09, y0 - .006, y0, H - .03, H), 'cs_gold', bev=(.002, 1))                                 # Schließe
    for i in range(10):
        kc = Kit(f'c_{i}'); x = x0 + .03 + i * (W - .06) / 9
        cigar_bm(kc, x, 0, .021, L=.15, rr=.0105, axis='Y')
        kc.done(f'p_humidor.c_{i}', r, pivot=(x, 0, .021), part=f'c_{i}')
    kl = Kit('lid')
    kl(BX(x0, x1, y0, y1, H, H + .04), 'cs_mahog', bev=(.006, 2))
    kl(BX(x0 + .035, x1 - .035, y0 + .035, y1 - .035, H + .036, H + .042), 'glass')
    kl(BX(-.04, .04, -.02, .02, H + .002, H + .012), 'steel_grey')                                       # Befeuchter innen
    kl(BX(-.055, .055, y0 + .008, y0 + .03, H + .041, H + .0415), 'cs_gold')
    bm = text_bm('RESERVA', height=.009, width=.09, font='din'); R(bm, -PI / 2, 'X'); move(bm, (0, y0 + .019, H + .0418)); kl(bm, 'cs_mahog')
    kl.done('p_humidor.lid', r, pivot=(0, y1, H), part='lid', axis='x', open=-1.2)
    for sx in (-1, 1): k(BX(sx * .09 - .015, sx * .09 + .015, y1, y1 + .004, H - .015, H + .01), 'cs_gold')
    k.done('p_humidor.body', r)
    mark('m_stand', (0, y0 - .5, 0), r)
    colx(r, x0, x1, y0, y1, .025, H + .04)   # Boden 2,5 cm höher: Tisch-Kollision im Geheimraum ist etwas dicker als die Platte
    return finish(r, dist=.06, wear_h=0)

# ================================================================ 9) Whisky-Tablett
def whisky_bottle(k, x, y, z, fill=None):
    """Kantige Flasche 0,075 × 0,075 × 0,26 m (Bernsteinglas) mit Etikett; fill = eigenes Kit für die Füllung."""
    s = .0375
    k(loft([rrect(.075, .075, z, .008, 2, x, y), rrect(.075, .075, z + .17, .008, 2, x, y), rrect(.05, .05, z + .195, .012, 2, x, y)], True, True), 'cs_amberg', sharp=60)
    k(CY(.014, .03, (x, y, z + .21), seg=10), 'cs_amberg')
    k(CY(.017, .028, (x, y, z + .234), seg=12), 'cs_black')
    k(BX(x - .032, x + .032, y - s - .002, y - s + .001, z + .05, z + .13), 'cs_paper')
    k(BX(x - .032, x + .032, y - s - .0025, y - s - .0015, z + .108, z + .118), 'cs_black')
    k(TXT('OLD FORGE', .011, x, y - s - .003, z + .096, w=.055), 'cs_black'); k(TXT('12', .02, x, y - s - .003, z + .072, font='impact'), 'cs_cigar')
    if fill is not None: fill(BX(-.033, .033, -.033, .033, 0, .16), 'cs_whisky')

def tumbler(k, x, y, z, whisky=True):
    k(loft([circ(.038, z, 14, x, y), circ(.04, z + .085, 14, x, y), circ(.036, z + .085, 14, x, y), circ(.034, z + .022, 14, x, y)], True, False), 'cs_glass2', sharp=70)
    if whisky: k(CY(.034, .022, (x, y, z + .022), seg=14), 'cs_whisky')

def build_whisky():
    r = root('p_whisky', kind='whisky', item='whisky', stock=12); k = Kit('wh')
    W, D = .36, .24
    k(loft([rrect(W, D, 0, .03, 3), rrect(W, D, .006, .03, 3), rrect(W - .01, D - .01, .022, .028, 3), rrect(W - .02, D - .02, .022, .025, 3), rrect(W - .02, D - .02, .008, .025, 3)], True, True), 'cs_tray', sharp=50)
    for sx in (-1, 1): k(torus(.022, .004, at=(sx * (W / 2 + .012), 0, .016), seg=10, seg2=4, axis='Z'), 'cs_tray')
    bx_, by_ = -.07, .02
    kf = Kit('fill')
    whisky_bottle(k, bx_, by_, .008, fill=lambda bm, m: kf(move(bm, (bx_, by_, .012)), m))
    kf.done('p_whisky.fill', r, pivot=(bx_, by_, .012), part='fill', axis='z')
    tumbler(k, .07, -.04, .008, True); tumbler(k, .1, .06, .008, False)
    k(CY(.03, .002, (.07, .06, .008), seg=10), 'cs_cedar')
    k.done('p_whisky.body', r)
    mark('m_glass', (.1, .06, .008), r); mark('m_stand', (0, -.55, 0), r)
    colx(r, -W / 2, W / 2, -D / 2, D / 2, 0, .26)
    return finish(r, dist=.06, wear_h=0)

# ================================================================ 10) Kaugummi-Display
def gum_bm(k, x, y, z, mat='cs_gumb', stand=False):
    """Kaugummipäckchen 0,078 × 0,022 × 0,018 (liegend, Länge x); stand: hochkant (Länge z, Front −y)."""
    if stand:
        k(BX(x - .011, x + .011, y - .009, y + .009, z, z + .078), mat, bev=(.002, 1))
        k(BX(x - .0112, x + .0112, y - .0093, y - .008, z + .02, z + .05), 'paint_w')
        k(BX(x - .0112, x + .0112, y - .0095, y - .009, z + .06, z + .068), 'cs_gumm' if mat != 'cs_gumm' else 'cs_gumb')
    else:
        k(BX(x - .039, x + .039, y - .011, y + .011, z, z + .018), mat, bev=(.002, 1))
        k(BX(x - .02, x + .01, y - .0113, y + .0113, z + .003, z + .015), 'paint_w')
        k(BX(x + .022, x + .03, y - .0115, y + .0115, z + .001, z + .017), 'cs_gumm' if mat != 'cs_gumm' else 'cs_gumb')
        k(TXT('FROST', .006, x - .005, y - .0118, z + .009, w=.026), 'cs_gumb')

def build_gum():
    r = root('p_gum', kind='gum', item='gum', stock=12); k = Kit('gu')
    W, D = .24, .15
    for j in range(3):                                                                              # 3 Stufen (Karton)
        y0 = -D / 2 + j * .045; z0 = j * .045
        k(BX(-W / 2, W / 2, y0, D / 2, 0, z0 + .03), 'cs_card' if j % 2 == 0 else 'cs_gumb', bev=(.003, 1))
        k(BX(-W / 2, W / 2, y0 - .002, y0, z0 + .012, z0 + .03), 'cs_gumb' if j % 2 == 0 else 'paint_w')
    k(BX(-W / 2, W / 2, D / 2 - .012, D / 2, 0, .29), 'cs_gumb', bev=(.004, 1))                    # Rückwand mit Kopf
    k(TXT('FROST', .045, 0, D / 2 - .013, .255, font='impact', w=.2), 'paint_w')
    k(TXT('ICE MINT GUM', .014, 0, D / 2 - .013, .222, w=.2), 'cs_gumm')
    for j in range(3):
        for i in range(4):
            n = j * 4 + i; kg = Kit(f'g_{n}'); x = -.084 + i * .056; y = -D / 2 + .02 + j * .045; z = j * .045 + .03
            gum_bm(kg, x, y, z, ('cs_gumb', 'cs_gumm', 'cs_gumb', 'cs_wrap_p')[i], stand=True)
            kg.done(f'p_gum.g_{n}', r, pivot=(x, y, z), part=f'g_{n}')
    k(BX(-.06, .06, -D / 2 - .003, -D / 2 - .001, .005, .025), 'sign_y'); k(TXT('$3', .012, 0, -D / 2 - .0035, .015), 'frame_dark')
    k.done('p_gum.body', r)
    colx(r, -W / 2, W / 2, -D / 2, D / 2, 0, .29)
    return finish(r, dist=.05, wear_h=0)

# ================================================================ 11) Lieferroller mit Pizza-Topcase (Front −y)
def wheel(r, name, y, rad=.16):
    kw = Kit(name)
    kw(torus(rad - .035, .035, at=(0, y, rad), seg=20, seg2=8, axis='X'), 'tire', sharp=80)
    kw(CY(rad - .055, .05, (0, y, rad), 'X', seg=16), 'steel_grey')
    for i in range(5): a = 2 * PI * i / 5; kw(rod((0, y, rad), (0, y + math.cos(a) * (rad - .06), rad + math.sin(a) * (rad - .06)), .009, 5), 'chrome')
    kw(CY(.035, .07, (0, y, rad), 'X', seg=12), 'chrome')
    return kw.done(f'p_scooter.{name}', r, pivot=(0, y, rad), part=name, axis='x')

def build_scooter():
    r = root('p_scooter', kind='scooter'); k = Kit('sc')
    YF, YR, RAD = -.6, .56, .16
    wheel(r, 'wheel_f', YF, RAD); wheel(r, 'wheel_r', YR, RAD)
    # Rahmen, Trittbrett, Verkleidung
    k(BX(-.17, .17, -.32, .3, .2, .27), 'cs_scoot_w', bev=(.02, 2))                                    # Trittbrett
    k(BX(-.16, .16, -.3, .28, .27, .275), 'rubber')
    k(loft([rrect(.34, .1, .27, .04, 3, 0, -.36), rrect(.36, .1, .9, .04, 3, 0, -.45), rrect(.26, .08, 1.0, .03, 3, 0, -.5)], True, True), 'cs_scoot', sharp=50)   # Beinschild
    k(loft([rrect(.3, .5, .27, .06, 3, 0, .35), rrect(.36, .52, .5, .08, 3, 0, .38), rrect(.32, .54, .72, .06, 3, 0, .36), rrect(.2, .4, .76, .05, 3, 0, .4)], True, True), 'cs_scoot', sharp=50)   # Heckverkleidung
    k(loft([rrect(.26, .56, .74, .05, 3, 0, .3), rrect(.28, .58, .8, .06, 3, 0, .3), rrect(.24, .54, .84, .05, 3, 0, .31)], True, True), 'cs_seat', sharp=50)   # Sitzbank
    k(BX(-.12, .12, .58, .62, .62, .72), 'cs_tail')                                                     # Rücklicht
    k(BX(-.09, .09, .62, .63, .42, .54), 'paint_w'); k(TXT('CC-PZ 24', .03, 0, .633, .48, rz=PI, w=.16), 'frame_dark')   # Kennzeichen (zeigt nach hinten +y)
    # Gabel, Kotflügel, Lenker-Rohr
    for sx in (-1, 1): k(rod((sx * .055, YF, RAD), (sx * .055, -.5, .9), .018, 8), 'chrome')
    k(BX(-.07, .07, YF - .14, YF + .14, RAD + .17, RAD + .2), 'cs_scoot', bev=(.02, 2))                # Kotflügel
    k(rod((0, -.5, .9), (0, -.52, 1.0), .03, 10), 'steel_grey')
    # Auspuff
    k(rod((.12, .2, .2), (.13, .55, .26), .03, 10), 'chrome'); k(CY(.033, .02, (.13, .56, .26), 'Y', seg=10), 'frame_dark')
    # Ständer (ausgeklappt)
    k(rod((-.12, .1, .2), (-.24, .2, .01), .012, 6), 'frame_dark')
    # Gepäckträger + Topcase
    for sx in (-1, 1): k(rod((sx * .12, .34, .78), (sx * .13, .7, .82), .01, 6), 'chrome')
    k(BX(-.15, .15, .4, .72, .82, .84), 'chrome', bev=(.005, 1))
    BOX = (-.23, .23, .36, .78, .84, 1.16)
    bx0, bx1, by0, by1, bz0, bz1 = BOX
    k(BX(bx0, bx1, by0, by1, bz0, bz1 - .04), 'cs_scoot', bev=(.012, 2))
    k(BX(bx0 + .02, bx1 - .02, by0 + .02, by1 - .02, bz0 + .02, bz1 - .039), 'steel_grey')
    for sx in (-1, 1):
        k(BX(sx * bx1 - .002 * sx, sx * bx1 + .002 * sx, by0 + .04, by1 - .04, bz0 + .05, bz1 - .08), 'cs_scoot_w')
        bm = TXT('PIZZA', .07, 0, 0, 0, font='impact', w=.3); R(bm, sx * PI / 2, 'Z'); move(bm, (sx * (bx1 + .004), (by0 + by1) / 2, (bz0 + bz1) / 2 - .02)); k(bm, 'cs_scoot')
    bm = TXT("NONNA'S", .04, 0, 0, 0, font='impact', w=.3); R(bm, PI, 'Z'); move(bm, (0, by1 + .002, (bz0 + bz1) / 2)); k(bm, 'paint_w')
    kl = Kit('boxlid')
    kl(BX(bx0, bx1, by0, by1, bz1 - .04, bz1), 'cs_scoot', bev=(.01, 2))
    kl(BX(-.08, .08, by0 - .006, by0, bz1 - .035, bz1 - .015), 'chrome')
    kl.done('p_scooter.boxlid', r, pivot=(0, by1, bz1 - .04), part='boxlid', axis='x', open=-1.4)
    # Lenker (Teil, dreht um z)
    kb = Kit('bars'); hc = Vector((0, -.53, 1.02))
    kb(loft([rrect(.3, .1, hc.z - .02, .03, 3, 0, hc.y), rrect(.32, .12, hc.z + .08, .04, 3, 0, hc.y + .01)], True, True), 'cs_scoot_w', sharp=50)
    kb(CY(.012, .66, (0, hc.y + .02, hc.z + .06), 'X', seg=8), 'chrome')
    for sx in (-1, 1):
        kb(CY(.018, .11, (sx * .28, hc.y + .02, hc.z + .06), 'X', seg=10), 'rubber')
        kb(rod((sx * .22, hc.y + .02, hc.z + .07), (sx * .26, hc.y - .02, hc.z + .3), .006, 5), 'chrome')
        kb(CY(.04, .015, (sx * .26, hc.y - .025, hc.z + .32), 'Y', seg=12), 'cs_black'); kb(CY(.034, .003, (sx * .26, hc.y - .033, hc.z + .32), 'Y', seg=12), 'chrome')
        kb(rod((sx * .2, hc.y + .02, hc.z + .06), (sx * .25, hc.y - .02, hc.z + .04), .004, 4), 'chrome')   # Bremshebel
    kb(CY(.05, .04, (0, hc.y - .05, hc.z + .02), 'Y', seg=14), 'cs_scoot_w'); kb(CY(.044, .006, (0, hc.y - .07, hc.z + .02), 'Y', seg=14), 'cs_lamp')   # Scheinwerfer
    kb(BX(-.05, .05, hc.y + .02, hc.y + .06, hc.z + .08, hc.z + .13), 'cs_black'); kb(BX(-.04, .04, hc.y + .015, hc.y + .02, hc.z + .09, hc.z + .12), 'cs_lcdb')
    kb.done('p_scooter.bars', r, pivot=tuple(hc), part='bars', axis='z')
    k.done('p_scooter.body', r)
    mark('m_seat', (0, .3, .84), r); mark('m_box', (0, (by0 + by1) / 2, bz0 + .03), r)
    mark('light_head', (0, -.62, 1.04), r, color='#fff2d0', power=8, kind='point'); mark('light_tail', (0, .64, .67), r, color='#ff2a1c', power=2, kind='point')
    colx(r, -.2, .2, YF - .18, YR + .18, 0, .84); colx(r, bx0, bx1, by0, by1, bz0, bz1)
    return finish(r, dist=.2, wear_h=.2)

def build_helmet():
    r = root('p_moto_helmet'); k = Kit('he')
    k(dome(.145, at=(0, 0, 0), seg=18, rings=6, h=.17), 'cs_scoot', sharp=70)
    k(BX(-.11, .11, -.15, -.13, .02, .08), 'cs_smoke', bev=(.01, 2))
    k(BX(-.135, .135, -.02, .02, 0, .02), 'cs_black')
    k(BX(-.02, .02, -.1, .12, .165, .175), 'cs_scoot_w', bev=(.006, 1))
    k.done('p_moto_helmet.body', r)
    return finish(r, dist=.05, wear_h=0)


# ================================================================ 12) Dartscheibe (Wandmontage, Ursprung = Wand unten Mitte, Front −y; Scheibenmitte z 1,73)
DART_ORDER = [20, 1, 18, 4, 13, 6, 10, 15, 2, 17, 3, 19, 7, 16, 8, 11, 14, 9, 12, 5]       # im Uhrzeigersinn ab oben
DZ, DFACE = 1.73, -.065                                                                    # Mitte, Vorderfläche (y)
def ring_sector(r0, r1, a0, a1, y0, y1, cz, n=4):
    """Kreisring-Sektor in der x/z-Ebene (Winkel a von +x gegen den Uhrzeigersinn, Blick von −y), Dicke y0…y1."""
    bm = bmesh.new(); A = [a0 + (a1 - a0) * i / n for i in range(n + 1)]
    def V(r, a, y): return bm.verts.new((r * math.cos(a), y, cz + r * math.sin(a)))
    fo = [V(r1, a, y0) for a in A]; fi = [V(r0, a, y0) for a in A] if r0 > 0 else [V(0, 0, y0)]
    bo = [V(r1, a, y1) for a in A]; bi = [V(r0, a, y1) for a in A] if r0 > 0 else [V(0, 0, y1)]
    if r0 > 0:
        for i in range(n):
            bm.faces.new((fi[i], fi[i + 1], fo[i + 1], fo[i])); bm.faces.new((bo[i], bo[i + 1], bi[i + 1], bi[i]))
            bm.faces.new((fo[i], fo[i + 1], bo[i + 1], bo[i])); bm.faces.new((bi[i], bi[i + 1], fi[i + 1], fi[i]))
        bm.faces.new((fi[0], fo[0], bo[0], bi[0])); bm.faces.new((fo[n], fi[n], bi[n], bo[n]))
    else:
        for i in range(n):
            bm.faces.new((fi[0], fo[i + 1], fo[i])); bm.faces.new((bi[0], bo[i], bo[i + 1])); bm.faces.new((fo[i], fo[i + 1], bo[i + 1], bo[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return bm

def dart_bm(k, flight='sign_red', L=.15):
    """Dartpfeil: Spitze im Ursprung, Körper entlang +y (Spitze zeigt nach −y)."""
    k(CY(.0012, .03, (0, .015, 0), 'Y', seg=6), 'chrome', sharp=80)
    k(CY(.0004, .004, (0, -.001, 0), 'Y', seg=6, r2=.0012), 'chrome', sharp=80)
    for i in range(6): k(CY(.0036 if i % 2 else .0033, .0075, (0, .034 + i * .0075, 0), 'Y', seg=10), 'cs_steel' if i % 2 else 'frame_dark', sharp=80)   # gerändeltes Wolfram-Barrel
    k(CY(.0022, .036, (0, .097, 0), 'Y', seg=8), 'cs_black', sharp=80)                    # Schaft
    for a in (0, PI / 2):                                                                  # Flight (Kreuz aus zwei Blättern)
        bm = plate([(0, 0), (.009, .006), (.017, .03), (.017, .04), (0, .04), (-.017, .04), (-.017, .03), (-.009, .006)], (0, .108, 0), (math.cos(a), 0, math.sin(a)), (0, 1, 0), (-math.sin(a), 0, math.cos(a)), .0008)
        k(bm, flight)

def build_dartboard():
    r = root('p_dartboard', kind='dartboard', face=DFACE, cz=DZ, r_board=.2255); k = Kit('db')
    # Rückwand (Kork auf Sperrholz) und Wandschutz-Ring
    k(BX(-.33, .33, -.022, 0, DZ - .38, DZ + .38), 'cs_cedar', bev=(.006, 2))
    k(BX(-.315, .315, -.025, -.021, DZ - .365, DZ + .365), 'cs_cookie')
    for sx in (-1, 1):
        for sz in (-1, 1): k(CY(.008, .004, (sx * .29, -.027, DZ + sz * .34), 'Y', seg=8), 'chrome')
    k(ring_sector(.226, .325, 0, 2 * PI, -.05, -.022, DZ, n=48), 'cs_black', sharp=70)      # Schaumstoff-Surround
    for i in range(12): a = 2 * PI * i / 12 + .1; k(BX(.28 * math.cos(a) - .006, .28 * math.cos(a) + .006, -.0505, -.049, DZ + .28 * math.sin(a) - .004, DZ + .28 * math.sin(a) + .004), 'frame_dark')   # Einstichspuren
    # Sisal-Scheibe: 20 Sektoren × 4 Ringe, Bull
    Y0, Y1 = DFACE, -.025
    rings = [(.0159, .099, 's'), (.099, .107, 'm'), (.107, .162, 's'), (.162, .17, 'm')]
    for i, num in enumerate(DART_ORDER):
        ac = PI / 2 - i * 2 * PI / 20; a0, a1 = ac - PI / 20, ac + PI / 20
        for r0, r1, kind in rings:
            m = ('cs_black' if i % 2 == 0 else 'cs_paper') if kind == 's' else ('sign_red' if i % 2 == 0 else 'cs_green')
            k(ring_sector(r0, r1, a0, a1, Y0 + (0 if kind == 's' else -.0005), Y1, DZ, n=3), m, sharp=80)
        k(ring_sector(.17, .2255, a0, a1, Y0 + .003, Y1, DZ, n=3), 'cs_black', sharp=80)            # Zahlenring
        tb = text_bm(str(num), height=.026, width=.04, font='din'); move(tb, (.197 * math.cos(ac), Y0 + .0015, DZ + .197 * math.sin(ac))); k(tb, 'cs_aidw')
        k(rod((.0159 * math.cos(a0), Y0 - .0012, DZ + .0159 * math.sin(a0)), (.17 * math.cos(a0), Y0 - .0012, DZ + .17 * math.sin(a0)), .0007, 4), 'cs_steel')   # Spinne radial
    k(ring_sector(.00635, .0159, 0, 2 * PI, Y0, Y1, DZ, n=20), 'cs_green', sharp=80)
    k(ring_sector(0, .00635, 0, 2 * PI, Y0 - .0005, Y1, DZ, n=12), 'sign_red', sharp=80)
    for rr in (.00635, .0159, .099, .107, .162, .17):
        k(torus(rr, .0008, at=(0, Y0 - .0012, DZ), seg=max(16, int(rr * 400)), seg2=3, axis='Y'), 'chrome')
    k(ring_sector(.2255, .229, 0, 2 * PI, Y0 + .004, -.022, DZ, n=40), 'chrome', sharp=70)          # Metallreif
    k(TXT('C&C DARTS', .012, 0, Y0 + .002, DZ - .212, w=.09), 'cs_gold')
    # Lampe (LED-Bogen oben am Arm)
    k(BX(-.03, .03, -.03, 0, DZ + .4, DZ + .44), 'frame_dark', bev=(.004, 1))
    k(rod((0, -.02, DZ + .42), (0, -.32, DZ + .52), .008, 6), 'frame_dark')
    k(CY(.07, .02, (0, -.33, DZ + .52), 'Z', seg=16), 'frame_dark'); k(CY(.06, .004, (0, -.33, DZ + .508), 'Z', seg=16), 'cs_lamp')
    # Ablage unten: Kreidetafel + 3 Pfeile (Teile d_0..d_2) + Kreide
    k(BX(-.2, .2, -.09, 0, DZ - .45, DZ - .43), 'cs_cedar', bev=(.004, 1))
    for sx in (-1, 1): k(BX(sx * .17 - .01, sx * .17 + .01, -.01, 0, DZ - .5, DZ - .43), 'frame_dark')
    k(BX(-.04, -.03, -.06, -.05, DZ - .43, DZ - .42), 'cs_aidw')
    for i, fl in enumerate(('sign_red', 'cs_gumb', 'sign_y')):
        kd = Kit(f'd_{i}'); x = -.12 + i * .1; p0 = Vector((x, -.03, DZ - .425))
        dart_bm(kd, fl); kd.done(f'p_dartboard.d_{i}', r, pivot=(0, 0, 0), part=f'd_{i}')
        o = bpy.data.objects[f'p_dartboard.d_{i}']
        for v in o.data.vertices: v.co = Matrix.Rotation(-PI / 2, 3, 'Z') @ v.co           # liegend, Spitze nach −x
        o.data.update(); o.location = p0 + Vector((-.07, 0, .004))
    k.done('p_dartboard.body', r)
    mark('m_face', (0, DFACE, DZ), r, r=.2255); mark('m_stand', (0, -2.55, 0), r)
    mark('light_board', (0, -.36, DZ + .45), r, color='#fff4dc', power=6, kind='point')
    colx(r, -.33, .33, -.09, -.04, DZ - .5, DZ + .44); colx(r, -.07, .07, -.4, -.26, DZ + .48, DZ + .54)   # hinten 4 cm Luft: Wand-Kollision ist etwas dicker als die Wand
    return finish(r, dist=.08, wear_h=0)

# ================================================================ Waren
def build_items():
    out = []
    def item(name, fn, dist=.04, **props):
        r = root(name, **props); k = Kit(name); fn(k); k.done(name + '.body', r)
        b = [r.matrix_world @ Vector(c) for o in _desc(r) if o.type == 'MESH' for c in o.bound_box]
        colx(r, min(p.x for p in b), max(p.x for p in b), min(p.y for p in b), max(p.y for p in b), 0, max(p.z for p in b))
        out.append(finish(r, dist=dist, wear_h=0)); return r
    # Zigarettenschachtel (liegend: L .088 in x, D .055 in y, H .022 in z)
    def cigs(k):
        k(BX(-.044, .044, -.0275, .0275, 0, .022), 'cs_aidw', bev=(.002, 1))
        k(BX(.018, .0442, -.0277, .0277, -.0002, .0222), 'sign_red')                                   # Klappdeckel-Seite rot
        k(BX(.017, .0175, -.0278, .0278, 0, .0222), 'frame_dark')
        k(BX(-.035, .01, -.0277, .0277, .006, .016), 'sign_red')
        k(BX(-.03, .005, -.012, .012, .0222, .0224), 'sign_red')
        bm = text_bm('CAPE', height=.012, width=.04, font='impact'); R(bm, -PI / 2, 'X'); move(bm, (-.012, 0, .0226)); k(bm, 'paint_w')
        k(BX(-.04, -.02, -.0279, -.0275, .004, .018), 'cs_gold')                                       # Steuerbanderole
        k(BX(-.03, .03, .0275, .0279, .004, .018), 'paint_w')
        k(TXT('SMOKING KILLS', .004, -.004, .028, .011, rz=PI, w=.05), 'frame_dark')
    item('food_cigs', cigs)
    def coffee(k):
        k(loft([circ(.036, 0, 16), circ(.04, .004, 16), circ(.042, .09, 16), circ(.0385, .09, 16), circ(.035, .012, 16)], True, False), 'cs_mug_r', sharp=70)
        k(CY(.0385, .002, (0, 0, .078), seg=16), 'cs_coffee'); k(CY(.03, .001, (0, 0, .0802), seg=12), 'cs_crema')
        k(torus(.022, .006, at=(.05, 0, .048), seg=10, seg2=5, axis='Y'), 'cs_mug_r')
        k(BX(-.016, .016, -.0425, -.04, .03, .055), 'paint_w')
    item('food_coffee', coffee)
    def water(k):
        k(loft([circ(.024, 0, 14), circ(.034, .09, 14), circ(.036, .092, 14), circ(.0335, .092, 14), circ(.023, .004, 14)], True, False), 'cs_cup', sharp=70)
        k(CY(.031, .002, (0, 0, .07), seg=14), 'cs_water')
        k(BX(-.012, .012, -.03, -.029, .03, .05), 'cs_gumb')
    item('food_water', water)
    def energy(k): can_bm(k, 0, 0, 0, 'cs_volt', band='cs_volt_k', r=.033, h=.168, seg=14); k(TXT('VOLT', .02, 0, -.0335, .1, font='impact', w=.04), 'cs_volt_k')
    item('food_energy', energy)
    def choco(k): bar_bm(k, 0, 0, 0, 'cs_wrap_p', L=.16, w=.05, h=.022, stand=False); bm = text_bm('MOOSE', height=.012, width=.05, font='impact'); R(bm, -PI / 2, 'X'); move(bm, (0, 0, .0226)); k(bm, 'sign_y')
    item('food_choco', choco)
    def chips(k):
        rings = []
        for t in (0, .1, .5, .9, 1):
            xx = -.09 + .18 * t; sq = .3 + .7 * math.sin(PI * min(1, max(0, (t - .02) / .96)))
            rings.append([Vector((xx, .065 * math.cos(a), .025 + .025 * sq * math.sin(a))) for a in [2 * PI * i / 10 for i in range(10)]])
        k(loft(rings, True, True), 'cs_chips_r', sharp=70)
        k(BX(-.04, .03, -.03, .03, .049, .051), 'sign_y')
        for xx in (-.09, .084): k(BX(xx, xx + .006, -.065, .065, .021, .029), 'cs_chips_r')
    item('food_chips', chips)
    def pizza(k):
        k(BX(-.17, .17, -.17, .17, 0, .045), 'cs_pizza', bev=(.004, 1))
        k(CY(.1, .001, (0, 0, .045), seg=20), 'sign_red'); k(CY(.085, .0012, (0, 0, .045), seg=20), 'cs_pizza')
        bm = text_bm("NONNA'S", height=.03, width=.15, font='impact'); R(bm, -PI / 2, 'X'); move(bm, (0, .005, .0465)); k(bm, 'sign_red')
        bm = text_bm('HOT & FRESH', height=.012, width=.1, font='din'); R(bm, -PI / 2, 'X'); move(bm, (0, -.03, .0466)); k(bm, 'frame_dark')
        for i in range(6): k(BX(-.17 + i * .06, -.15 + i * .06, -.1705, -.1695, .03, .04), 'cs_card')
    item('food_pizza', pizza)
    def doner(k):
        k(loft([[Vector((x, .036 * math.cos(a), .034 + .032 * math.sin(a))) for a in [2 * PI * i / 10 for i in range(10)]] for x in (-.1, -.09, .06, .1)], True, True), 'cs_doner', sharp=60)
        k(loft([[Vector((x, .037 * math.cos(a), .034 + .033 * math.sin(a))) for a in [2 * PI * i / 10 for i in range(10)]] for x in (-.1, -.03)], False, False), 'cs_foil', sharp=60)
        k(BX(.02, .05, -.036, -.035, .025, .045), 'sign_red')
    item('food_doner', doner)
    def shake(k): shake_bm(k, 0, 0, 0, 'cs_shake_c')
    item('food_shake', shake)
    def gum(k): gum_bm(k, 0, 0, 0, 'cs_gumb')
    item('food_gum', gum)
    def cigar(k): cigar_bm(k, 0, 0, 0, L=.155, rr=.0105, axis='X')
    item('food_cigar', cigar)
    def whisky(k): tumbler(k, 0, 0, 0, True); k(BX(-.012, .012, -.012, .012, .03, .052), 'cs_glass2', bev=(.004, 1))
    item('food_whisky', whisky)
    def medkit(k): medkit_bm(k, 0, 0, 0, L=.19, D=.12, Hh=.065)
    item('food_medkit', medkit)
    def pills(k): pills_bm(k, 0, 0, 0)
    item('food_pills', pills)
    # Nachfüllsets
    def carton(k, w, d, h, mat='cs_card'):
        k(BX(-w / 2, w / 2, -d / 2, d / 2, 0, h), mat, bev=(.005, 1))
        k(BX(-w / 2 - .001, w / 2 + .001, -.025, .025, h - .002, h + .001), 'bench_film')
        k(BX(-w * .3, w * .3, -d / 2 - .002, -d / 2, h * .2, h * .8), 'paint_w')
    def r_first(k):
        carton(k, .4, .28, .2)
        k(BX(-.03, .03, -.142, -.14, .05, .15), 'cs_aidg'); k(BX(-.05, .05, -.142, -.14, .08, .12), 'cs_aidg')
        k(TXT('FIRST AID REFILL', .016, .1, -.142, .1, w=.12), 'cs_aidg')
        bm = text_bm('+', height=.08, font='impact'); R(bm, -PI / 2, 'X'); move(bm, (0, 0, .2015)); k(bm, 'cs_aidg')
    item('refill_firstaid', r_first)
    def r_shake(k):
        k(BX(-.105, .105, -.07, .07, 0, .02), 'cs_card', bev=(.003, 1))
        for i in range(3):
            for j in range(2): shake_bm(k, -.07 + i * .07, -.035 + j * .07, .004, FLAV[(i + j) % 3])
        k(BX(-.107, .107, -.072, .072, .0, .205), 'glass')
    item('refill_shake', r_shake)
    def r_cigar(k):
        k(BX(-.13, .13, -.09, .09, 0, .06), 'cs_cedar', bev=(.004, 1))
        k(BX(-.131, .131, -.091, .091, .055, .062), 'cs_mahog')
        k(BX(-.08, .08, -.05, .05, .0621, .0625), 'cs_paper'); k(BX(-.06, .06, -.015, .015, .0626, .0628), 'cs_gold')
        k(BX(-.131, .131, -.01, .01, .03, .0625), 'cs_gold')
        k(TXT('RESERVA', .016, 0, -.0915, .03, font='typewriter', w=.12), 'cs_mahog')
    item('refill_cigar', r_cigar)
    def r_whisky(k):
        k(BX(-.055, .055, -.055, .055, 0, .32), 'cs_black', bev=(.006, 1))
        k(BX(-.045, .045, -.0565, -.0555, .1, .26), 'cs_gold')
        k(TXT('OLD FORGE', .016, 0, -.057, .21, w=.08), 'cs_black'); k(TXT('12', .05, 0, -.057, .15, font='impact'), 'cs_cigar')
    item('refill_whisky', r_whisky)
    def r_gum(k):
        carton(k, .26, .16, .1, 'cs_gumb')
        k(TXT('FROST · 12 PACKS', .016, 0, -.082, .05, w=.18), 'paint_w')
    item('refill_gum', r_gum)
    # Ansicht beim Rauchen (keine Ware): Zigarette und Zigarre mit Glut
    for name, L, rr, mat in (('v_cig', .085, .004, 'cs_aidw'), ('v_cigar', .14, .0105, 'cs_cigar')):
        r = root(name); k = Kit(name)
        if name == 'v_cig':
            k(CY(rr, L - .025, (-.0125 + .0025, 0, 0), 'X', seg=8), 'cs_aidw', sharp=80); k(CY(rr, .025, (L / 2 - .0125, 0, 0), 'X', seg=8), 'cs_filter', sharp=80)
        else:
            cigar_bm(k, 0, 0, -rr, L=L, rr=rr, axis='X')
        k(CY(rr * 1.01, .004, (-L / 2 + .002, 0, 0), 'X', seg=8), 'cs_ash')
        k.done(name + '.body', r)
        ke = Kit('ember'); ke(CY(rr * .9, .003, (-L / 2 - .0015, 0, 0), 'X', seg=8), 'cs_ember'); ke.done(name + '.ember', r, pivot=(-L / 2, 0, 0), part='ember')
        for o in _desc(r):
            if o.type == 'MESH': white_ao(o)
        out.append(r)
    for name, fl in (('v_dart', 'sign_red'), ('v_dart_b', 'cs_gumb'), ('v_dart_y', 'sign_y')):
        r = root(name); k = Kit(name); dart_bm(k, fl); k.done(name + '.body', r)
        for o in _desc(r):
            if o.type == 'MESH': white_ao(o)
        out.append(r)
    return out

# ================================================================ Bau, Prüfung, Export, Vorschau
clear_scene()
for m in list(bpy.data.materials): bpy.data.materials.remove(m)
STATIONS = [build_vend_cig(), build_vend_drink(), build_vend_snack(), build_coffee(), build_water(), build_fridge(), build_firstaid(), build_humidor(), build_whisky(), build_gum(), build_scooter(), build_helmet(), build_dartboard()]
ITEMS = build_items()
roots = STATIONS + ITEMS
bpy.context.view_layer.update()
bad = check_cols(roots)
for r_ in roots:
    tris = mesh_tris(_desc(r_)); ms = [o for o in _desc(r_) if o.type == 'MESH' and not o.get('col')]
    pts = [o.matrix_world @ Vector(c) for o in ms for c in o.bound_box]
    lo = [min(p[i] for p in pts) for i in range(3)]; hi = [max(p[i] for p in pts) for i in range(3)]
    lim = 16000 if r_.name.startswith('p_') else 1800
    if tris > lim: bad.append(f'{r_.name}: {tris} Dreiecke > {lim}')
    if r_.name.startswith(('food_', 'refill_')) and lo[2] < -.002: bad.append(f'{r_.name}: ragt unter den Boden ({lo[2]:.3f})')
    print(f'STAT {r_.name:16s} {tris:6d} tris  {hi[0]-lo[0]:.3f} x {hi[1]-lo[1]:.3f} x {hi[2]-lo[2]:.3f} m  z {lo[2]:.3f}..{hi[2]:.3f}')
need = {'p_vend_cig': ['m_out', 'm_stand', 'light_sign', 'p_vend_cig.flap'], 'p_vend_drink': ['m_out', 'm_stand', 'light_in', 'p_vend_drink.flap'],
        'p_vend_snack': ['m_out', 'm_stand', 'light_in', 'p_vend_snack.flap'], 'p_coffee': ['m_cup', 'm_steam'], 'p_water': ['m_cup', 'p_water.water'],
        'p_fridge': ['p_fridge.door'] + [f'p_fridge.s_{i}' for i in range(12)], 'p_firstaid': ['p_firstaid.door'] + [f'p_firstaid.kit_{i}' for i in range(4)] + [f'p_firstaid.pill_{i}' for i in range(4)],
        'p_humidor': ['p_humidor.lid'] + [f'p_humidor.c_{i}' for i in range(10)], 'p_whisky': ['p_whisky.fill'], 'p_gum': [f'p_gum.g_{i}' for i in range(12)],
        'p_dartboard': ['m_face', 'light_board', 'p_dartboard.d_0', 'p_dartboard.d_2'], 'p_scooter': ['p_scooter.wheel_f', 'p_scooter.wheel_r', 'p_scooter.bars', 'p_scooter.boxlid', 'm_seat', 'm_box']}
for r_ in roots:
    names = {re.sub(r'\.\d{3}$', '', o.name) for o in _desc(r_)}
    for n in need.get(r_.name, []):
        if n not in names: bad.append(f'{r_.name}: fehlt {n}')
print('CHECK', 'OK' if not bad else 'FEHLER'); [print('  ', b) for b in bad]
export_lib(roots, 'consume')
if not NOPREV:
    prev_ao_materials()
    for r_ in roots:
        for o in _desc(r_): o.hide_render = bool(o.get('col'))
    # Aufstellung für die Vorschau: Automaten nebeneinander, Kleinteile auf einem Tisch davor
    lay = {'p_fridge': (-1.75, 0), 'p_vend_cig': (-1.0, 0), 'p_vend_drink': (-.1, 0), 'p_vend_snack': (.85, 0), 'p_water': (1.6, 0)}
    for r_ in roots:
        if r_.name not in lay: r_.location = (0, 30, 0)
    for n, (x, y) in lay.items(): bpy.data.objects[n].location = (x, y, 0)
    preview('consume-row', (0, -4.6, 1.5), (0, 0, 1.0), lens=30, res=(1600, 900))
    preview('consume-row-l', (-1.9, -2.2, 1.7), (-1.2, 0, 1.1), lens=35, res=(1400, 900))
    preview('consume-row-r', (1.7, -2.3, 1.6), (.6, 0, 1.0), lens=35, res=(1400, 900))
    for n in lay: bpy.data.objects[n].location = (0, 30, 0)
    small = {'p_coffee': (-.75, 0, 0), 'p_humidor': (-.3, 0, 0), 'p_whisky': (.12, 0, 0), 'p_gum': (.5, 0, 0)}
    for n, p in small.items(): bpy.data.objects[n].location = p
    bpy.data.objects['p_firstaid'].location = (.95, .1, .0)
    preview('consume-small', (0, -1.6, .75), (.05, 0, .2), lens=40, res=(1600, 900))
    for n in list(small) + ['p_firstaid']: bpy.data.objects[n].location = (0, 30, 0)
    bpy.data.objects['p_dartboard'].location = (0, 0, 0)
    preview('consume-dart', (.35, -1.1, 1.75), (0, 0, 1.68), lens=45, res=(1200, 1000))
    bpy.data.objects['p_dartboard'].location = (0, 30, 0)
    bpy.data.objects['p_scooter'].location = (0, 0, 0)
    preview('consume-scooter', (1.9, -1.8, 1.2), (0, 0, .6), lens=35, res=(1400, 900))
    bpy.data.objects['p_scooter'].location = (0, 30, 0)
    for i, r_ in enumerate(ITEMS): r_.location = ((i % 7) * .26 - .78, (i // 7) * .3 - .2, 0)
    preview('consume-items', (0, -1.15, .75), (0, .15, .02), lens=38, res=(1600, 1000))
print('DONE', 'CHECK OK' if not bad else 'CHECK FEHLER')
