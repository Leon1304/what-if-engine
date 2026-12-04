# Crate & Caliber – Grundstück Süd, Garage, Chef-Lounge, Wachhaus (EMPIRE.md, Leon 04.12.2026) → crate/assets/estate.glb
#   /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python crate/blender/b_estate.py [-- --noao --nopreview]
#   danach (aus crate/): node tools/compress.mjs assets/estate.glb
# Welt-Koordinaten wie hall.glb (Blender-Achsen, Meter, Boden z = 0). Spiel: x = x, z = −y.
#
# Lage: Gasse hinter den Hallen, x −36,5…16,4, y −36,0…−11,0 (Hallen-Südwände im Norden). Zufahrt vom Hof durch ein Schiebetor im
#   Hofzaun x = 16,4, y −18,4…−13,2 (hall.glb: Zaunlücke). Die Kulisse dahinter (Block x −38…4, Kestrel-Halle ab x 8) rückt in b_hall.py
#   nach Süden bzw. Osten (Block y −54…−38, Kestrel ab x 18).
# Gruppen = Wurzeln (Prop upgrade = Ausbau, ab dem die Gruppe sichtbar ist; Spiel blendet ein/aus):
#   estate_base   immer: Grundstücksmauern S/W/O mit Pfeilern und Abdeckung, Schiebetor (Teil lot_gate, Achse y, Prop slide)
#   estate_old    vor dem Kauf (Prop until = lot_south): Unkraut, Schutt, alte Reifen, Paletten, Kette + Schloss + „FOR SALE“ am Tor
#   estate_lot    lot_south: Pflaster mit Fugen, Granitbänder, Brunnen, Pflanzkübel, Laternen (light_est_*), Bänke, Fahnenmast, Kameras
#   estate_garage garage3: Garage 3 Stellplätze (Schwingtore gdoor_0..2, Achse x), Epoxidboden, Werkzeugwand, Reifenregal, Werkbank;
#                 Marken car_0..2 (Stellplatz, Fahrzeug-Front −y = zum Tor hinaus ist +y), light_garage_*
#   estate_lounge lounge: Chef-Lounge (Glastür ldoor_l/ldoor_r, Achse z), Bar mit Rückbuffet und Flaschen, Hocker, Billardtisch mit Kugeln,
#                 Queue-Halter, 2 Spielautomaten (Walzen slot_reel_0..2 + Hebel slot_lever, Achse x, am ersten), Jukebox, L-Sofa, Sessel,
#                 Fernseher (Marke m_tv = Bildmitte), Trophäenwand mit 6 Nischen (Marken troph_<id>), Teppich, Pflanzen; light_lounge_*
#   estate_guard  guardhouse: Wachhaus im Hof neben der Einfahrt (x 38,7…41,3, y 9,3…11,9): Pult mit Monitoren, Stuhl, Funk, Kamera, Licht
import os, ast
_HALL = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'b_hall.py')
_SRC = open(_HALL).read()
exec(compile(_SRC[:_SRC.index('# @@ENDE_HILFEN')], _HALL, 'exec'))      # Palette, add/ACC, bx/beam/tube/fpoly, Text, AO-Bake
_REUSE = {'ico', 'tuft', 'bush', 'tree', 'ivy', 'graffiti', 'wallM', 'blob', 'pallet', 'tape', 'grid_bm', 'drum', 'whirly'}
for _n in ast.parse(_SRC).body:
    if isinstance(_n, ast.FunctionDef) and _n.name in _REUSE:
        exec(compile(ast.Module(body=[_n], type_ignores=[]), _HALL, 'exec'))
pi = math.pi
LEAF = ('hall_leaf_a', 'hall_leaf_b', 'hall_leaf_a', 'hall_leaf_c')
TAGS = ['KRZ', 'ZONE 7', 'DUKE', 'KAOS', 'SNK', 'VEX', 'GHOST', 'X13']
GRC = ['hall_gr_p', 'hall_gr_c', 'hall_gr_g', 'hall_gr_o', 'hall_gr_v', 'paint_w', 'sign_y']
COLS = []
def col(name, x0, x1, y0, y1, z0, z1): pass                          # tree()/planter() aus b_hall – Kollision legt dieses Skript selbst an

PAL.update({
    'est_pave':     ('#bdb7ab', .82, 0),     # Großformat-Betonplatten hell
    'est_pave_d':   ('#6a665f', .85, 0),     # Plattenband dunkel
    'est_joint':    ('#57534d', .95, 0),
    'est_granite':  ('#46474b', .45, 0),     # Granit (Bordstein, Bänder, Treppenstufe)
    'est_render':   ('#dcd6c9', .9, 0),      # heller Putz
    'est_render_d': ('#2e3236', .85, 0),     # Anthrazit-Putz (Garage, Lounge-Sockel)
    'est_clinker':  ('#3b302d', .85, 0),     # dunkler Klinker (Lounge)
    'est_clinker_l':('#4a3c37', .85, 0),
    'est_cedar':    ('#9a6438', .6, 0),      # Holzlamellen (Zeder)
    'est_black':    ('#17181a', .4, .55),
    'est_tv':       ('#0b0d10', .12, .2),     # ausgeschalteter Bildschirm (glänzend schwarz; Spiel legt Bild auf m_tv)    # schwarzer Stahl (Rahmen, Tore)
    'est_brass':    ('#c8a25a', .28, .95),
    'est_gold':     ('#e6b843', .22, 1.0),
    'est_oak':      ('#5b3a23', .45, 0),     # Fischgrätparkett dunkel
    'est_oak_l':    ('#6d472a', .45, 0),
    'est_walnut':   ('#3b2617', .5, 0),      # Wandvertäfelung, Theke
    'est_green':    ('#1d3a2e', .88, 0),     # Wand oben (Flaschengrün)
    'est_ceil':     ('#242628', .9, 0),
    'est_marble':   ('#ebe7df', .14, 0),
    'est_marble_v': ('#9a958c', .2, 0),      # Marmoradern
    'est_leather':  ('#6e3b20', .5, 0),      # Cognac-Leder
    'est_leather_k':('#232120', .5, 0),
    'est_felt':     ('#1e6a3b', .95, 0),     # Billardtuch
    'est_bot_g':    ('#24583a', .08, 0), 'est_bot_a': ('#8a4a14', .08, 0), 'est_bot_c': ('#c9d6d8', .06, 0), 'est_bot_k': ('#1a1512', .1, 0),
    'est_backlit':  ('#ffb65c', .4, 0),      # hinterleuchtetes Rückbuffet (emit)
    'est_led':      ('#fff1d2', .3, 0),      # LED-Leisten/Spots (emit)
    'est_neon_g':   ('#ffd27a', .3, 0),      # Leuchtschrift gold (emit)
    'est_epoxy':    ('#8f959b', .28, 0),     # Garagenboden
    'est_gdoor':    ('#3b4046', .45, .45),   # Garagentor (Paneele)
    'est_water':    ('#4f8aa3', .04, 0),
    'est_rug':      ('#5a1e23', .95, 0), 'est_rug_b': ('#c4a05e', .95, 0),
    'est_slot':     ('#9e1520', .35, .3),    # Spielautomat Rot
    'est_hedge':    ('#3a662d', .85, 0),
    'est_booth':    ('#dfe2e4', .55, .1),    # Wachhaus-Paneele
    'est_blue':     ('#1f4f9a', .5, .1),
    'est_chalk':    ('#4aa3d8', .7, 0),      # Kreide (Queue-Spitzen)
    'est_ball_r':   ('#c0262d', .2, 0), 'est_ball_y': ('#e9b21f', .2, 0), 'est_ball_b': ('#1f45a8', .2, 0), 'est_ball_p': ('#5a2a8a', .2, 0),
    'est_ball_o':   ('#e0661f', .2, 0), 'est_ball_g': ('#1f7a3a', .2, 0), 'est_ball_m': ('#7a1f22', .2, 0), 'est_ball_w': ('#f3efe4', .2, 0),
    'est_ball_k':   ('#141414', .2, 0),
    # Ausbau Garage/Lounge (Leon 04.12.2026: „mehr Details“)
    'est_panel':    ('#c3c8cc', .55, 0),     # Wandpaneele, Leuchtengehäuse, Verteiler (Kunststoff hellgrau)
    'est_panel_d':  ('#4f555b', .55, .15),   # Sockelleiste, Schrankkorpus anthrazit
    'est_cab_r':    ('#a3262b', .4, .25),    # Werkstattschrank-Fronten rot
    'est_duct':     ('#e9e7e1', .5, 0),      # Kabelkanal, Steckdosen
    'est_aid':      ('#1d8a4a', .5, 0),      # Erste Hilfe
    'est_mirror':   ('#d5dadd', .03, 1.0),   # Spiegel hinter der Bar
    'est_gravel':   ('#8b877e', .95, 0), 'est_gravel_d': ('#686460', .95, 0),
    'est_velvet':   ('#5a161c', .85, 0),     # Samtvorhänge
    'est_art_sky':  ('#8fb3c9', .8, 0), 'est_art_sun': ('#e9b04a', .8, 0), 'est_art_hill': ('#4d6b3a', .8, 0),
    'est_art_dark': ('#2a2622', .8, 0), 'est_art_red': ('#9b2f2a', .8, 0), 'est_art_cream': ('#e6d8b8', .8, 0),
    'est_crystal':  ('#e8f2f6', .05, 0),     # Kronleuchter-Behang
    'est_copper':   ('#b0683c', .35, .9),    # Kältemittelleitungen
})
EMIT.update({'est_backlit': 2.2, 'est_led': 3.0, 'est_neon_g': 4.0})

# ---------------------------------------------------------------- Maße (Blender-Achsen)
LX0, LX1, LY0, LY1 = -36.5, 16.4, -36.0, -11.0      # Grundstück (Nordrand = Hallenwände)
WT, WH = .3, 2.5                                    # Grundstücksmauer: Dicke, Höhe (Abdeckung +.1)
GY0, GY1 = -18.4, -13.2                             # Tor im Hofzaun x = 16,4
GOPEN = 5.35                                        # Torflügel fährt nach −y auf
PY = -12.4                                          # Pflaster beginnt (Kiesstreifen 1 m an den Hallenwänden)
# Garage
GX0, GX1, GYS, GYN, GH = 3.4, 15.8, -35.7, -27.0, 3.3
GBAY = [(GX0 + WT + (GX1 - GX0 - 2 * WT) / 3 * (i + .5)) for i in range(3)]
GDW, GDH = 3.0, 2.4
# Lounge
LGX0, LGX1, LGYS, LGYN, LGH = -35.9, -14.5, -35.7, -24.2, 4.2
LDX0, LDX1, LDH = -26.2, -24.2, 2.6                 # Eingang (Doppel-Glastür)
LWIN = [(-34.6, -32.2), (-31.0, -28.6), (-21.8, -19.4), (-18.2, -15.8)]
LWZ0, LWZ1 = .55, 3.05
LIX0, LIX1, LIYS, LIYN = LGX0 + WT, LGX1 - WT, LGYS + WT, LGYN - WT
# Wachhaus
BX0, BX1, BY0, BY1, BH = 37.7, 40.3, 9.3, 11.9, 2.7                # Kübel col_planter_gate_n (hall.glb) ab x 40,5

rs = random.Random(11)
SCOL = []                                           # (Gruppe, Name, x0, x1, y0, y1, z0, z1)
def scol(grp, name, x0, x1, y0, y1, z0, z1): SCOL.append((grp, name, min(x0, x1), max(x0, x1), min(y0, y1), max(y0, y1), z0, z1))
LIGHTS = []                                         # (Gruppe, Name, Ort, Farbe, Leistung, Art, Ziel)
MARKS = []                                          # (Gruppe, Name, Ort, rz, Props)
PARTS = []                                          # (Gruppe, Name, items, Drehpunkt, Props, Kollisionsquader)
def P(grp, name, items, pivot, props, cols=()): PARTS.append((grp, name, items, pivot, props, cols))
# Einrichtungsstücke: pb(G, name) … pe() misst die Weltbox aller add() dazwischen (Prüfung: steckt nicht in Wänden, nicht in Freiflächen);
# pe(col=True) legt die Box zugleich als Kollider an.
PIECES = []                                         # (Gruppe, Name, [x0, x1, y0, y1, z0, z1])
_PC = []
_add0 = add
def add(grp, mat, bm, bev=None, sharp=40):
    if _PC and len(bm.verts):
        b = _PC[-1][2]
        for v in bm.verts:
            c = v.co
            if c.x < b[0]: b[0] = c.x
            if c.x > b[1]: b[1] = c.x
            if c.y < b[2]: b[2] = c.y
            if c.y > b[3]: b[3] = c.y
            if c.z < b[4]: b[4] = c.z
            if c.z > b[5]: b[5] = c.z
    _add0(grp, mat, bm, bev, sharp)
def pb(grp, name): _PC.append([grp, name, [1e9, -1e9, 1e9, -1e9, 1e9, -1e9]])
def pe(col=False, z0=None):
    grp, name, b = _PC.pop()
    if b[0] > b[1]: return None
    PIECES.append((grp, name, b))
    if col: scol(grp, name, b[0], b[1], b[2], b[3], max(0.0, b[4]) if z0 is None else z0, b[5])
    return b
def LA(grp, at, rz=0.0):
    """lokaler Baukasten für Wand- und Standstücke: Rückseite lokal y = 0 (an der Wand), Vorderseite −y.
    rz = 0 → Front −y (Nordwand innen), pi → +y (Südwand innen), pi/2 → +x (Westwand innen), −pi/2 → −x (Ostwand innen)."""
    M4 = Matrix.Translation(Vector(at)) @ Matrix.Rotation(rz, 4, 'Z')
    def A(m, b, bev=None): b.transform(M4); add(grp, m, b, bev)
    return A
def vpoly(pts, y=0.0):
    """senkrechte Fläche [(x, z), …] in der Ebene y, Vorderseite −y (Aufkleber, Bildmotive)."""
    bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x, y, z)) for x, z in pts]); f.normal_update()
    if f.normal.y > 0: f.normal_flip()
    return bm
def ltext(A, body, size, x, z, m, d=-.002, maxw=None):
    t = text_bm(body, size, maxw); t.transform(Matrix.Translation((x, d, z)) @ TXT_FRONT); A(m, t)
def slab_holes(grp, mat, x0, x1, y0, y1, z0, z1, holes, bev=None):
    """Platte mit rechteckigen Löchern [(x0, x1, y0, y1)] (in Streifen zerlegt)."""
    xs = sorted({x0, x1} | {v for h in holes for v in (h[0], h[1]) if x0 < v < x1})
    for a, b in zip(xs, xs[1:]):
        for c, d in segs(y0, y1, [(h[2], h[3]) for h in holes if h[0] <= a + 1e-6 and h[1] >= b - 1e-6]): add(grp, mat, bx(a, b, c, d, z0, z1), bev)
# Hallentür zum Grundstück (b_hall.py schreibt hall_doors.json; Feld apron = Vorfeld, Blender-Achsen)
_HD = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hall_doors.json')
def _door_lot():
    try: d = json.load(open(_HD))
    except Exception: return None, 'hall_doors.json fehlt – Platzhalter'
    if isinstance(d, dict) and 'door_lot' in d: d = d['door_lot']
    elif isinstance(d, list): d = next((e for e in d if isinstance(e, dict) and e.get('name') == 'door_lot'), None)
    if not isinstance(d, dict) or 'apron' not in d: return None, 'hall_doors.json ohne door_lot/apron – Platzhalter'
    a = d['apron']
    if isinstance(a, dict): a = [a[k] for k in ('x0', 'y0', 'x1', 'y1')]
    a = [float(v) for v in a[:4]]                                                # Reihenfolge laut b_hall.py: [x0, y0, x1, y1]
    x0, x1, y0, y1 = min(a[0], a[2]), max(a[0], a[2]), min(a[1], a[3]), max(a[1], a[3])
    if y0 > 0: y0, y1 = -y1, -y0                                              # Spielachsen (z = −y) → Blender
    return (x0, x1, y0, y1), 'hall_doors.json'
DLOT, DLOT_SRC = _door_lot()
if DLOT is None: DLOT = (-7.6, -5.4, -14.4, -11.36)                               # Platzhalter bis b_hall.py die Tür setzt

def wall_run(grp, mat, axis, fixed0, fixed1, u0, u1, z0, z1, holes=(), bev=None):
    """Wandstück entlang x (axis 'x': y = fixed0…fixed1) bzw. y; holes = [(a, b, hz0, hz1)] in u (Öffnungen)."""
    def B(a, b, c0, c1): return bx(a, b, fixed0, fixed1, c0, c1) if axis == 'x' else bx(fixed0, fixed1, a, b, c0, c1)
    cuts = sorted(holes); u = u0
    for a, b, hz0, hz1 in cuts:
        if a > u: add(grp, mat, B(u, a, z0, z1), bev)
        if hz0 > z0: add(grp, mat, B(a, b, z0, hz0), bev)
        if hz1 < z1: add(grp, mat, B(a, b, hz1, z1), bev)
        u = max(u, b)
    if u < u1: add(grp, mat, B(u, u1, z0, z1), bev)
def brick_relief(grp, axis, fixed, sgn, u0, u1, z0, z1, rr, n, mats=('hall_brick_l', 'hall_brick_l2', 'brick_d'), holes=()):
    """einzelne vorstehende Ziegel (Lebendigkeit der Fläche); sgn = Außennormale (+1/−1) auf der festen Achse.
    Ziegel sitzen 2 mm in der Wand (kein Spalt, kein Schweben), stehen 4…9 mm vor, gefast; holes = [(a, b, hz0, hz1)] (Öffnungen,
    Anbauteile) bleiben frei. RELIEF merkt sich jeden Ziegel für die Prüfung."""
    for _ in range(n):
        a = rr.uniform(u0 + .1, u1 - .35); z = rr.uniform(z0 + .05, z1 - .12); d = rr.uniform(.004, .009); m = rr.choice(mats)
        if any(a + .23 > h0 - .05 and a < h1 + .05 and z + .07 > hz0 - .05 and z < hz1 + .05 for h0, h1, hz0, hz1 in holes): continue
        if any(r[1] == axis and abs(r[2] - fixed) < .05 and a < r[4] + .02 and a + .23 > r[3] - .02 and z < r[6] + .02 and z + .07 > r[5] - .02 for r in RELIEF): continue   # nicht übereinander
        f0, f1 = (fixed - sgn * .002, fixed + sgn * d) if sgn > 0 else (fixed + sgn * d, fixed - sgn * .002)
        add(grp, m, bx(a, a + .23, f0, f1, z, z + .07) if axis == 'x' else bx(f0, f1, a, a + .23, z, z + .07), (.004, 1))
        RELIEF.append((grp, axis, fixed, a, a + .23, z, z + .07, holes))
RELIEF = []
def window(grp, axis, fixed, sgn, a, b, z0, z1, mull=2, frame='est_black', sill='est_granite', depth=.3, lit=False):
    """Fenster in einer Öffnung: Stahlrahmen außen bündig, Glas, Sprossen, Fensterbank außen, Laibung."""
    out = fixed + sgn * .0
    def B(u0_, u1_, d0, d1, c0, c1):
        f0, f1 = sorted((fixed + sgn * d0, fixed + sgn * d1))
        return bx(u0_, u1_, f0, f1, c0, c1) if axis == 'x' else bx(f0, f1, u0_, u1_, c0, c1)
    fw = .06
    for bm in (B(a, a + fw, -.08, .0, z0, z1), B(b - fw, b, -.08, .0, z0, z1), B(a, b, -.08, .0, z0, z0 + fw), B(a, b, -.08, .0, z1 - fw, z1)):
        add(grp, frame, bm, (.006, 1))
    add(grp, 'glass', B(a + fw, b - fw, -.05, -.04, z0 + fw, z1 - fw))
    if lit: add(grp, 'hall_window_l', B(a + fw, b - fw, -.2, -.19, z0 + fw, z1 - fw))
    for k in range(1, mull):
        u = a + (b - a) * k / mull; add(grp, frame, B(u - .025, u + .025, -.07, -.01, z0 + fw, z1 - fw), (.004, 1))
    add(grp, frame, B(a + fw, b - fw, -.07, -.01, z0 + (z1 - z0) * .72, z0 + (z1 - z0) * .72 + .045), (.004, 1))
    add(grp, sill, B(a - .06, b + .06, -.02, .07, z0 - .06, z0), (.01, 1))
    for u in (a, b): add(grp, 'est_granite', B(u - .015, u + .015, -depth, -.08, z0, z1))
def lamp_post(grp, x, y, name, h=3.6, rot=0.0):
    """schlanke Mastleuchte (schwarz, Laternenkopf mit Opalglas), Sockel mit Schraubkappen."""
    add(grp, 'est_black', cyl(.16, .06, at=(x, y, 0), seg=12), (.01, 1))
    for k in range(4):
        a = k * pi / 2 + pi / 4; add(grp, 'gun_steel', cyl(.02, .03, at=(x + math.cos(a) * .11, y + math.sin(a) * .11, .06), seg=6))
    add(grp, 'est_black', cyl(.055, h - .5, at=(x, y, .06), seg=10, r2=.04))
    add(grp, 'est_black', cyl(.08, .08, at=(x, y, h - .5), seg=10))
    add(grp, 'est_black', cyl(.17, .05, at=(x, y, h - .42), seg=8, r2=.14))
    add(grp, 'est_led', cyl(.13, .3, at=(x, y, h - .37), seg=8, r2=.15))
    for k in range(4):
        a = k * pi / 2; add(grp, 'est_black', bx(x + math.cos(a) * .14 - .012, x + math.cos(a) * .14 + .012, y + math.sin(a) * .14 - .012, y + math.sin(a) * .14 + .012, h - .37, h - .07))
    add(grp, 'est_black', cyl(.2, .06, at=(x, y, h - .07), seg=8, r2=.05), (.008, 1))
    add(grp, 'est_brass', cyl(.03, .07, at=(x, y, h - .02), seg=6, r2=.005))
    scol(grp, f'lamp_{name}', x - .14, x + .14, y - .14, y + .14, 0, h)
    LIGHTS.append((grp, f'light_est_{name}', (x, y, h - .22), '#ffd9a0', 220, 'point', None))
def planter_box(grp, x0, x1, y0, y1, seed, kind='hedge', h=.62, name=None):
    """Pflanzkübel aus Cortenstahl-optik (dunkel), Erde, Hecke/Buchskugeln/Gräser."""
    rr = random.Random(seed)
    add(grp, 'est_render_d', bx(x0, x1, y0, y1, 0, h), (.02, 2))
    add(grp, 'est_black', bx(x0 - .015, x1 + .015, y0 - .015, y1 + .015, h - .04, h + .01), (.006, 1))
    add(grp, 'hall_soil', bx(x0 + .05, x1 - .05, y0 + .05, y1 - .05, h - .06, h - .04))
    L = max(x1 - x0, y1 - y0); n = max(1, int(L / .55))
    if kind == 'hedge':
        for k in range(n):
            t = (k + .5) / n; cx = x0 + (x1 - x0) * t if x1 - x0 > y1 - y0 else (x0 + x1) / 2; cy = (y0 + y1) / 2 if x1 - x0 > y1 - y0 else y0 + (y1 - y0) * t
            add(grp, 'est_hedge', ico(.36, (cx, cy, h + .22), 2, rr.randint(0, 9999), .1, 1.0, 1.0))
    elif kind == 'ball':
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; add(grp, 'est_hedge', ico(min(x1 - x0, y1 - y0) * .42, (cx, cy, h + .32), 2, seed, .06))
    else:
        for k in range(n * 2): tuft(grp, rr.uniform(x0 + .1, x1 - .1), rr.uniform(y0 + .1, y1 - .1), .55, rr.randint(0, 9999), 'hall_leaf_c', z=h - .05)
    scol(grp, name or f'planter_{seed}', x0, x1, y0, y1, 0, h + (.5 if kind == 'hedge' else .3))

# ================================================================ BASE: Grundstücksmauern, Tor
log('Mauern, Tor')
G = 'base'
def lot_wall(axis, fixed0, fixed1, u0, u1, inner_sgn, seed, out_flush=False):
    """Klinkermauer 2,5 m mit Betonabdeckung, Pfeilern alle 4 m (innen vorstehend), Sockel, Ziegelrelief, Efeu innen stellenweise."""
    rr = random.Random(seed)
    wall_run(G, 'brick', axis, fixed0, fixed1, u0, u1, 0, WH)
    def B(a, b, f0, f1, c0, c1): return bx(a, b, f0, f1, c0, c1) if axis == 'x' else bx(f0, f1, a, b, c0, c1)
    fi = fixed1 if inner_sgn > 0 else fixed0                                   # Innenseite
    ov_ = [.06, .06]
    if out_flush: ov_[0 if inner_sgn > 0 else 1] = 0.0                         # außen bündig (Nachbarzaun steht direkt daneben)
    add(G, 'concrete_d', B(u0 - .02, u1 + (0 if out_flush else .02), min(fixed0, fixed1) - ov_[0], max(fixed0, fixed1) + ov_[1], WH, WH + .1), (.015, 2))
    add(G, 'hall_socle', B(u0, u1, min(fi, fi + inner_sgn * .02), max(fi, fi + inner_sgn * .02), 0, .4))
    u = u0 + .02; k = 0
    while u < u1 - .3:
        f0, f1 = sorted((fi, fi + inner_sgn * .14))
        add(G, 'brick_d', B(u, min(u + .44, u1), f0, f1, 0, WH + .12), (.01, 1))
        add(G, 'concrete_d', B(u - .03, min(u + .47, u1 + .03), f0 - .03, f1 + .03, WH + .12, WH + .2), (.012, 1))
        pc = (u, min(u + .44, u1), f0, f1) if axis == 'x' else (f0, f1, u, min(u + .44, u1))
        if not any(pc[0] < a1 and pc[1] > a0 and pc[2] < b1 and pc[3] > b0 for a0, a1, b0, b1 in BLDG):   # Pfeiler in Gebäudewänden: kein Kollider
            scol(G, f'pier_{seed}_{k}', *pc, 0, WH + .2)
        u += 4.0; k += 1
    brick_relief(G, axis, fi, inner_sgn, u0, u1, .45, WH - .1, rr, int((u1 - u0) * 2.2))
    for _ in range(int((u1 - u0) / 6)):                                        # Mörtelflecken/Ausbesserungen
        a = rr.uniform(u0 + .5, u1 - 1.5); z = rr.uniform(.6, 2.0); f0, f1 = sorted((fi, fi + inner_sgn * .004))
        add(G, 'mortar', B(a, a + rr.uniform(.3, .8), f0, f1, z, z + rr.uniform(.15, .4)))
    if axis == 'x': scol(G, f'wall_{seed}', u0, u1, min(fixed0, fixed1), max(fixed0, fixed1), 0, WH + .1)
    else: scol(G, f'wall_{seed}', min(fixed0, fixed1), max(fixed0, fixed1), u0, u1, 0, WH + .1)
BLDG = [(GX0, GX1, GYS, GYN), (LGX0, LGX1, LGYS, LGYN)]                         # Gebäude-Grundrisse
lot_wall('x', LY0, LY0 + WT, LX0, LX1, 1, 1)                                    # Süd (innen +y)
lot_wall('y', LX0, LX0 + WT, LY0 + WT, -11.6, 1, 2)                             # West (innen +x), endet an der Südwestecke von Halle 2
lot_wall('y', LX1 - WT, LX1, LY0 + WT, -20.15, -1, 3, out_flush=True)           # Ost (innen −x) bis ans Fundament des Hofzaun-Eckpfostens (y −20,14)
# Torpfeiler (Klinker, Betonkappe, Messingkugel, Leuchte) an beiden Enden der Toröffnung
for k, y in enumerate((GY1 + .22, GY0 - .22)):
    add(G, 'est_clinker', bx(LX1 - .25, LX1 + .2, y - .22, y + .22, 0, 2.65), (.015, 2))
    add(G, 'concrete_d', bx(LX1 - .3, LX1 + .25, y - .27, y + .27, 2.65, 2.75), (.015, 2))
    add(G, 'est_brass', ico(.09, (LX1 - .025, y, 2.84), 2, 3 + k, .0))
    add(G, 'est_black', bx(LX1 + .2, LX1 + .23, y - .07, y + .07, 1.9, 2.2), (.004, 1))
    add(G, 'est_led', bx(LX1 + .23, LX1 + .235, y - .05, y + .05, 1.95, 2.15))
    scol(G, f'gatepost_{k}', LX1 - .25, LX1 + .2, y - .22, y + .22, 0, 2.75)
    LIGHTS.append((G, f'light_est_gate_{k}', (LX1 + .4, y, 2.05), '#ffd9a0', 60, 'point', None))
# Laufschiene im Boden (Tor fährt nach −y hinter die Ostmauer, innen)
add(G, 'est_black', bx(LX1 - .55, LX1 - .5, GY0 - GOPEN - .2, GY1 + .1, 0, .012))
# Schiebetor (Teil lot_gate): Stabgitter schwarz, Spitzen vergoldet, Rahmen, Rollen, Schloss; Ursprung = Mitte unten im geschlossenen Zustand
GX = LX1 - .52; gc = (GX, (GY0 + GY1) / 2, 0)
gi = []
L_ = GY1 - GY0 + .1; ya, yb = GY0 - .05, GY1 + .05
gi += [('est_black', bx(GX - .04, GX + .04, ya, yb, .1, .2), (.008, 1)), ('est_black', bx(GX - .04, GX + .04, ya, yb, 2.05, 2.13), (.008, 1)),
       ('est_black', bx(GX - .035, GX + .035, ya, yb, 1.05, 1.11), (.006, 1))]
for yy in (ya, yb): gi.append(('est_black', bx(GX - .05, GX + .05, yy - .05, yy + .05, .1, 2.2), (.008, 1)))
y = ya + .14
while y < yb - .1:
    gi.append(('est_black', bx(GX - .016, GX + .016, y - .016, y + .016, .2, 2.32)))
    gi.append(('est_gold', cyl(.03, .1, at=(GX, y, 2.32), seg=6, r2=.002)))
    y += .14
for t in (.25, .5, .75):                                                       # Zierringe zwischen Mittel- und Obergurt
    yy = ya + (yb - ya) * t; gi.append(('est_gold', torus(.16, .018, at=(GX, yy, 1.58), seg=12, seg2=4, axis='X')))
for yy in (ya + .35, yb - .35):
    gi.append(('est_black', bx(GX - .06, GX + .06, yy - .12, yy + .12, .02, .1), (.006, 1)))
    gi.append(('rubber', cyl(.05, .05, at=(GX - .025, yy, .05), seg=10, axis='X')))
gi.append(('est_black', bx(GX + .04, GX + .12, yb - .2, yb - .05, .95, 1.2), (.006, 1)))                       # Schlosskasten
gi.append(('est_brass', cyl(.012, .02, at=(GX + .12, yb - .12, 1.08), seg=8, axis='X')))
P(G, 'lot_gate', gi, gc, {'part': 'lot_gate', 'axis': 'y', 'slide': -GOPEN}, cols=[(GX - .06, GX + .06, ya, yb, 0, 2.3)])

# ================================================================ OLD: Zustand vor dem Kauf (verwilderte Gasse)
log('Gasse alt')
G = 'old'
for k in range(70):
    x, y = rs.uniform(LX0 + .5, LX1 - .8), rs.uniform(LY0 + .6, -11.8)
    tuft(G, x, y, rs.uniform(.3, .7), 400 + k)
for k in range(9):
    blob(G, 'hall_soil', rs.uniform(LX0 + 2, LX1 - 3), rs.uniform(LY0 + 2, -13), rs.uniform(.6, 1.6), .004, 500 + k)
for k in range(5):
    blob(G, 'hall_puddle', rs.uniform(LX0 + 2, LX1 - 3), rs.uniform(LY0 + 2, -13), rs.uniform(.4, 1.0), .006, 520 + k, sy=.6)
for k, (x, y) in enumerate(((-30.5, -33.6), (-8.0, -34.5), (7.5, -15.0))):                                   # alte Reifen
    for j in range(rs.randint(1, 3)):
        add(G, 'tire', torus(.3, .1, at=(x + j * .1, y + rs.uniform(-.05, .05), .1 + j * .2), seg=14, seg2=6, axis='Z'))
pallet(G, -20.0, -34.9, 0, .2); pallet(G, -19.6, -35.1, .14, .1); pallet(G, 11.0, -33.0, 0, -.4)
for k in range(4):                                                             # Bauschutt
    cx, cy = rs.choice(((-26.0, -20.0), (2.0, -30.0), (-12.0, -16.5), (-33.5, -15.0)))
    for j in range(8):
        add(G, rs.choice(('concrete_d', 'brick', 'hall_brick_g')), ico(rs.uniform(.08, .22), (cx + rs.uniform(-.7, .7), cy + rs.uniform(-.5, .5), .05), 1, 600 + k * 10 + j, .25))
for k, (x, y) in enumerate(((-28.0, -18.0), (-6.0, -26.0), (10.5, -24.0))):
    tree(G, x, y, rs.uniform(3.6, 4.6), rs.uniform(1.0, 1.4), 650 + k, 'leaf'); scol(G, f'tree_old_{k}', x - .25, x + .25, y - .25, y + .25, 0, 2.4)
# Kette + Vorhängeschloss am Tor (hofseitig, x > 16,4) und Schild „FOR SALE“
cz = 1.1
for k in range(16):
    t = k / 15; yy = GY1 - .25 - (GY1 - GY0 - .5) * t; z = cz - .12 * 4 * t * (1 - t)
    add(G, 'steel_grey', torus(.035, .008, at=(LX1 + .05, yy, z), seg=8, seg2=4, axis='Y' if k % 2 else 'Z'))
add(G, 'brass', bx(LX1 + .03, LX1 + .09, (GY0 + GY1) / 2 - .05, (GY0 + GY1) / 2 + .05, cz - .32, cz - .2), (.008, 1))
add(G, 'steel_grey', torus(.035, .009, at=(LX1 + .06, (GY0 + GY1) / 2, cz - .18), seg=8, seg2=4, axis='X'))
SX, SYc = LX1 + .08, (GY0 + GY1) / 2 + .9
add(G, 'paint_w', bx(SX, SX + .02, SYc - .6, SYc + .6, 1.25, 1.95), (.004, 1))
add(G, 'sign_red', bx(SX + .02, SX + .024, SYc - .6, SYc + .6, 1.75, 1.95))
FS = Matrix.Translation((SX + .026, SYc, 0)) @ Matrix.Rotation(pi / 2, 4, 'Z') @ TXT_FRONT
for body, z, sz, m in (('FOR SALE', 1.85, .13, 'paint_w'), ('PRIVATE LOT · 1 250 m²', 1.6, .07, 'hazard_k'), ('CALL 555-0142', 1.42, .08, 'sign_red')):
    t = text_bm(body, sz, 1.1); t.transform(Matrix.Translation((0, 0, z)) @ Matrix.Translation((SX + .026, SYc, 0)) @ Matrix.Rotation(pi / 2, 4, 'Z') @ TXT_FRONT); add(G, m, t)
for yy in (SYc - .5, SYc + .5): add(G, 'steel_grey', tube((SX + .01, yy, 1.9), (LX1 + .02, yy, 1.98), .006, 4))

# ================================================================ LOT: Pflaster, Brunnen, Kübel, Laternen
log('Grundstück')
G = 'lot'
IX0, IX1, IY0 = LX0 + WT, LX1 - WT, LY0 + WT                                    # Innenkanten der Mauern
FOOT = [(GX0, GX1, GYS, GYN), (LGX0, LGX1, LGYS, LGYN)]                         # Gebäude (keine Fugen darunter)
FC, FR = (-5.5, -30.0), 1.95                                                    # Brunnen
APRON = (2.6, IX1, GYN + .02, PY)                                               # dunkle Vorfahrt Garage/Tor
def inside(x, y, m=0.0): return any(a - m < x < b + m and c - m < y < d + m for a, b, c, d in FOOT)
def in_apron(x, y): return APRON[0] < x < APRON[1] and APRON[2] < y < APRON[3]
# Flächen: hell (Platz), dunkel (Vorfahrt), Kiesstreifen an den Hallen
add(G, 'est_pave', grid_bm(IX0, APRON[0], IY0, PY, 0.0, 2.0))
add(G, 'est_pave', grid_bm(APRON[0], IX1, IY0, APRON[2], 0.0, 2.0))
add(G, 'est_pave_d', grid_bm(APRON[0], APRON[1], APRON[2], APRON[3], 0.0, 2.0))
add(G, 'concrete_d', grid_bm(IX0, IX1, PY, -11.0, -.01, 2.0))
for k in range(260):                                                            # Kies (nicht auf dem Weg zur Hallentür)
    m_, r_, x_, y_ = rs.choice(('concrete_d', 'est_pave_d', 'est_pave', 'hall_brick_g')), rs.uniform(.025, .05), rs.uniform(IX0 + .1, IX1 - .1), rs.uniform(PY + .08, -11.15)
    if not DLOT[0] - .1 < x_ < DLOT[1] + .1: add(G, m_, ico(r_, (x_, y_, 0), 1, 700 + k, .3, .5))
add(G, 'est_granite', bx(IX0, IX1, PY - .1, PY + .02, -.02, .04), (.01, 1))   # Granitkante zum Kies
# Fugen: Läuferverband 1,0 × 0,5 m (Platz) bzw. 0,6 × 0,3 m (Vorfahrt), nicht unter Gebäuden, nicht im Brunnen
JZ = .0025
y = IY0 + .5; row = 0
while y < PY - .1:
    xs = IX0
    for a, b in ((IX0, APRON[0]), (APRON[0], IX1)):
        if b == IX1 and y > APRON[2]: continue
        segs_ = [(a, b)]
        for fa, fb, fc, fd in FOOT:
            if fc - .02 < y < fd + .02: segs_ = [s for s0, s1 in segs_ for s in ((s0, min(s1, fa)), (max(s0, fb), s1)) if s[1] - s[0] > .05]
        if abs(y - FC[1]) < FR:
            dx = math.sqrt(FR * FR - (y - FC[1]) ** 2) + .1
            segs_ = [s for s0, s1 in segs_ for s in ((s0, min(s1, FC[0] - dx)), (max(s0, FC[0] + dx), s1)) if s[1] - s[0] > .05]
        for s0, s1 in segs_: add(G, 'est_joint', fquad(s0, s1, y - .007, y + .007, JZ))
    x = IX0 + (.5 if row % 2 else 1.0)
    while x < APRON[0] - .05 or (y > APRON[2] and x < IX1 - .05):
        if not inside(x, y - .25, .05) and math.hypot(x - FC[0], y - .25 - FC[1]) > FR + .1: add(G, 'est_joint', fquad(x - .007, x + .007, y - .5, y, JZ))
        x += 1.0
    y += .5; row += 1
y = APRON[2] + .3; row = 0
while y < APRON[3] - .05:
    add(G, 'est_joint', fquad(APRON[0], APRON[1], y - .005, y + .005, JZ))
    x = APRON[0] + (.3 if row % 2 else .6)
    while x < APRON[1] - .05: add(G, 'est_joint', fquad(x - .005, x + .005, y - .3, y, JZ)); x += .6
    y += .3; row += 1
for (a, b, c, d) in ((APRON[0] - .12, APRON[0] + .12, APRON[2], APRON[3]), (APRON[0], IX1, APRON[3] - .2, APRON[3] - .02)):
    add(G, 'est_granite', bx(a, b, c, d, -.01, .006))
# Zierband um den Platz vor der Lounge (dunkle Platten) und Kompass-Einlage
for (a, b, c, d) in ((LGX0 + .2, LGX1 - .2, LGYN + .6, LGYN + .9), (LGX0 + .2, LGX1 - .2, PY - 1.4, PY - 1.1),
                     (LGX0 + .2, LGX0 + .5, LGYN + .6, PY - 1.1), (LGX1 - .5, LGX1 - .2, LGYN + .6, PY - 1.1)):
    add(G, 'est_pave_d', bx(a, b, c, d, -.01, .004))
CC = (-25.2, -18.6)
for k in range(16):                                                             # Windrose 3,2 m
    a = k * pi / 8; r = 1.6 if k % 2 == 0 else .9; w = .22 if k % 2 == 0 else .14
    p0 = Vector((CC[0], CC[1], 0)); d = Vector((math.cos(a), math.sin(a), 0)); n = Vector((-d.y, d.x, 0))
    for sgn, m in ((1, 'est_granite'), (-1, 'est_pave_d' if k % 2 else 'est_marble')):
        b = bmesh.new(); vs = [b.verts.new(p0 + Vector((0, 0, .005))), b.verts.new(p0 + d * r + Vector((0, 0, .005))), b.verts.new(p0 + n * sgn * w + Vector((0, 0, .005)))]
        f = b.faces.new(vs); f.normal_update()
        if f.normal.z < 0: f.normal_flip()
        add(G, m, b)
add(G, 'est_brass', cyl(.12, .008, at=(CC[0], CC[1], 0), seg=16))
ring = bmesh.new()
for i in range(48):
    a0, a1 = 2 * pi * i / 48, 2 * pi * (i + 1) / 48
    vs = [ring.verts.new((CC[0] + math.cos(a) * r, CC[1] + math.sin(a) * r, .004)) for a, r in ((a0, 1.72), (a1, 1.72), (a1, 1.8), (a0, 1.8))]
    ring.faces.new(vs)
add(G, 'est_brass', ring)
# Brunnen: Granitbecken, Wasser, Sockel, zwei Schalen, Goldkugel, Wasserstrahlen
add(G, 'est_granite', cyl(FR, .48, at=(FC[0], FC[1], 0), seg=32), (.02, 2))
add(G, 'est_marble', cyl(FR + .08, .08, at=(FC[0], FC[1], .48), seg=32), (.02, 2))
add(G, 'est_water', cyl(FR - .18, .02, at=(FC[0], FC[1], .36), seg=32))
add(G, 'est_marble', cyl(.32, .9, at=(FC[0], FC[1], .36), seg=16, r2=.22), (.01, 1))
add(G, 'est_marble', cyl(.25, .1, at=(FC[0], FC[1], 1.26), seg=24, r2=1.0), (.01, 1))
add(G, 'est_water', cyl(.92, .02, at=(FC[0], FC[1], 1.34), seg=24))
add(G, 'est_marble', cyl(.12, .55, at=(FC[0], FC[1], 1.36), seg=12, r2=.08), (.008, 1))
add(G, 'est_marble', cyl(.1, .08, at=(FC[0], FC[1], 1.91), seg=16, r2=.5), (.006, 1))
add(G, 'est_gold', ico(.11, (FC[0], FC[1], 2.08), 2, 7, .0))
for k in range(8):                                                              # Strahlen aus der oberen Schale ins Becken
    a = k * pi / 4; p0 = Vector((FC[0] + math.cos(a) * .95, FC[1] + math.sin(a) * .95, 1.33)); p1 = Vector((FC[0] + math.cos(a) * 1.45, FC[1] + math.sin(a) * 1.45, .38))
    pm = (p0 + p1) / 2 + Vector((math.cos(a) * .12, math.sin(a) * .12, .18))
    add(G, 'est_water', tube(p0, pm, .022, 5)); add(G, 'est_water', tube(pm, p1, .02, 5))
for k in range(12):
    a = k * pi / 6; add(G, 'gun_steel', cyl(.015, .04, at=(FC[0] + math.cos(a) * 1.55, FC[1] + math.sin(a) * 1.55, .36), seg=6))
scol(G, 'fountain', FC[0] - FR, FC[0] + FR, FC[1] - FR, FC[1] + FR, 0, .56); scol(G, 'fountain_c', FC[0] - .35, FC[0] + .35, FC[1] - .35, FC[1] + .35, 0, 2.2)
LIGHTS.append((G, 'light_est_fountain', (FC[0], FC[1], .5), '#bfe4ff', 80, 'point', None))
# Pflanzkübel an den Hallen (Notausgang Halle 2 x −21,4…−20,4 frei lassen), Buchskugeln am Lounge-Eingang, Gräser an der Garage
HEDGE = []                                                                       # Kübelzeile, um das Vorfeld der Hallentür door_lot geteilt
for a, b in ((-35.6, -31.8), (-29.6, -25.6), (-18.6, -14.6), (-12.0, -8.0), (-5.0, -1.0)):
    HEDGE += [(s0, s1) for s0, s1 in segs(a, b, [(DLOT[0] - .3, DLOT[1] + .3)]) if s1 - s0 > .9]
for k, (a, b) in enumerate(HEDGE):
    planter_box(G, a, b, PY - .75, PY - .1, 800 + k, 'hedge', name=f'hedge_{k}')
# Vorfeld door_lot: Plattenweg durch den Kiesstreifen bis zur Hallenwand, Granitschwelle
add(G, 'est_pave_d', bx(DLOT[0], DLOT[1], PY - .1, -11.36, -.01, .012), (.004, 1))
for x in [DLOT[0] + k * .6 for k in range(1, int((DLOT[1] - DLOT[0]) / .6) + 1) if DLOT[0] + k * .6 < DLOT[1] - .1]:
    add(G, 'est_joint', fquad(x - .005, x + .005, PY - .1, -11.36, .0125))
add(G, 'est_granite', bx(DLOT[0] - .05, DLOT[1] + .05, -11.6, -11.36, -.01, .02), (.006, 1))
for k, x in enumerate((LDX0 - 1.0, LDX1 + 1.0)):
    planter_box(G, x - .35, x + .35, LGYN + .25, LGYN + .95, 820 + k, 'ball', h=.7, name=f'ball_{k}')
planter_box(G, 1.2, 2.4, GYS + .4, GYN - .2, 830, 'grass', h=.5, name='grass_g')
# Laternen
for k, (x, y) in enumerate(((-32.8, -14.6), (-16.8, -14.6), (-3.0, -14.6), (9.5, -14.0), (-10.5, -30.0), (-0.5, -30.0), (2.2, -24.5))):
    lamp_post(G, x, y, str(k))
# Bänke am Brunnen (Holzlatten auf schwarzen Wangen)
def bench(x, y, rz, name):
    M4 = Matrix.Translation((x, y, 0)) @ Matrix.Rotation(rz, 4, 'Z')
    items = []
    for s in (-.75, .75):
        items += [('est_black', bx(s - .03, s + .03, -.22, .22, 0, .42)), ('est_black', bx(s - .03, s + .03, .17, .22, .42, .82))]
    for k in range(5): items.append(('est_cedar', bx(-.9, .9, -.22 + k * .085, -.22 + k * .085 + .07, .42, .46)))
    for k in range(3): items.append(('est_cedar', bx(-.9, .9, .2, .235, .5 + k * .1, .58 + k * .1)))
    for m, b in items: b.transform(M4); add(G, m, b, (.006, 1))
    if abs(math.sin(rz)) < .5: scol(G, f'bench_{name}', x - .95, x + .95, y - .3, y + .3, 0, .85)
    else: scol(G, f'bench_{name}', x - .3, x + .3, y - .95, y + .95, 0, .85)
bench(FC[0], FC[1] + 3.0, pi, 'n'); bench(FC[0] - 3.1, FC[1], -pi / 2, 'w')
# Fahnenmast mit Flagge (Wappen: goldene Krone auf Schwarz)
FPX, FPY = 1.4, -26.2
add(G, 'concrete_d', cyl(.3, .12, at=(FPX, FPY, 0), seg=12), (.01, 1))
add(G, 'gun_steel', cyl(.06, 7.6, at=(FPX, FPY, .12), seg=10, r2=.035))
add(G, 'est_gold', ico(.08, (FPX, FPY, 7.8), 2, 9, .0))
fl = bmesh.new(); W_, H_ = 1.8, 1.1; nx = 8; vs = []
for i in range(nx + 1):
    u = i / nx; dy = .1 * math.sin(u * pi * 1.6) * u
    vs.append([fl.verts.new((FPX + .06 + u * W_, FPY + dy, 7.4 - j * H_)) for j in (0, 1)])
for i in range(nx): fl.faces.new((vs[i][0], vs[i + 1][0], vs[i + 1][1], vs[i][1]))
fl2 = fl.copy(); bmesh.ops.reverse_faces(fl2, faces=fl2.faces)
add(G, 'hazard_k', fl); add(G, 'hazard_k', fl2)
for sgn in (-1, 1):
    cr = text_bm('C', .55, .6); cr.transform(Matrix.Translation((FPX + .06 + W_ / 2, FPY + sgn * .03 + .1 * math.sin(.5 * pi * 1.6) * .5, 6.85)) @ Matrix.Rotation(pi if sgn > 0 else 0, 4, 'Z') @ TXT_FRONT); add(G, 'est_gold', cr)
scol(G, 'flagpole', FPX - .3, FPX + .3, FPY - .3, FPY + .3, 0, 2.0)
# Kameras an den Mauerecken
for k, (x, y, rz) in enumerate(((IX0 + .1, IY0 + .1, pi * .75), (IX1 - .1, IY0 + .1, pi * 1.25), (IX1 - .2, PY - .3, -pi * .75))):
    M4 = Matrix.Translation((x, y, 2.75)) @ Matrix.Rotation(rz, 4, 'Z')
    for m, b in (('paint_w', bx(-.05, .05, -.05, .05, -.15, .05)), ('paint_w', bx(-.06, .06, -.36, -.06, -.05, .07)), ('hazard_k', cyl(.04, .02, at=(0, -.37, .01), seg=10, axis='Y')),
                 ('lens', cyl(.025, .012, at=(0, -.385, .01), seg=8, axis='Y')), ('lens_red', ico(.008, (.035, -.37, .05), 1, 1, 0)), ('paint_w', bx(-.007, .007, -.08, .0, .0, .14))):
        b.transform(M4); add(G, m, b, (.006, 1) if m == 'paint_w' else None)

# ================================================================ GARAGE (3 Stellplätze)
log('Garage')
G = 'garage'
GIX0, GIX1, GIYS, GIYN = GX0 + WT, GX1 - WT, GYS + WT, GYN - WT
WI = .015                                                                        # Wandpaneel-Stärke innen
DOORS_G = [(c - GDW / 2, c + GDW / 2, 0, GDH) for c in GBAY]
wall_run(G, 'est_render_d', 'x', GYN - WT, GYN, GX0, GX1, 0, GH, DOORS_G)       # Front mit 3 Toröffnungen
wall_run(G, 'est_render_d', 'x', GYS, GYS + WT, GX0, GX1, 0, GH)                # Rückwand
for x0_, x1_ in ((GX0, GX0 + WT), (GX1 - WT, GX1)): wall_run(G, 'est_render_d', 'y', x0_, x1_, GYS + WT, GYN - WT, 0, GH)
GSKY = [(c - .5, c + .5, -32.3, -31.2) for c in GBAY]                          # Lichtkuppeln (Öffnung in Dach und Decke)
slab_holes(G, 'roof', GX0, GX1, GYS, GYN, GH, GH + .22, GSKY)
add(G, 'est_render_d', bx(GX0, GX0 + .22, GYS, GYN, GH + .22, GH + .5))
for a, b, c, d in ((GX1 - .22, GX1, GYS, GYN), (GX0, GX1, GYS, GYS + .22), (GX0, GX1, GYN - .22, GYN)): add(G, 'est_render_d', bx(a, b, c, d, GH + .22, GH + .5))
add(G, 'est_black', bx(GX0 - .04, GX1 + .04, GYN - .26, GYN + .04, GH + .5, GH + .56), (.008, 1))
add(G, 'est_black', bx(GX0 - .04, GX1 + .04, GYS - .04, GYS + .26, GH + .5, GH + .56), (.008, 1))
for x0_, x1_ in ((GX0 - .04, GX0 + .26), (GX1 - .26, GX1 + .04)): add(G, 'est_black', bx(x0_, x1_, GYS, GYN, GH + .5, GH + .56), (.008, 1))
for a_, b_ in segs(GX0 - .02, GX1 + .02, [(a - .08, b + .08) for a, b, *_ in DOORS_G]):                       # Sockel Front (nicht vor den Toren)
    add(G, 'est_granite', bx(a_, b_, GYN - .02, GYN + .02, 0, .3))
for x0_, x1_ in ((GX0 - .02, GX0 + .02), (GX1 - .02, GX1 + .02)): add(G, 'est_granite', bx(x0_, x1_, GYS, GYN, 0, .3))
# Holzlamellen über den Toren, schwarze Torzargen, Wandleuchten zwischen den Toren, Hausnummer
for k in range(int((GX1 - GX0 - .2) / .09)):
    x = GX0 + .1 + k * .09; add(G, 'est_cedar', bx(x, x + .055, GYN, GYN + .05, GDH + .3, GH + .1), (.004, 1))
add(G, 'est_black', bx(GX0, GX1, GYN, GYN + .06, GDH + .24, GDH + .3), (.006, 1)); add(G, 'est_black', bx(GX0, GX1, GYN, GYN + .06, GH + .1, GH + .16), (.006, 1))
for a, b, z0, z1 in DOORS_G:
    for u in (a - .08, b):
        add(G, 'est_black', bx(u, u + .08, GYN - .12, GYN + .03, 0, GDH + .08), (.006, 1))
    add(G, 'est_black', bx(a - .08, b + .08, GYN - .12, GYN + .03, GDH, GDH + .08), (.006, 1))
    add(G, 'rubber', bx(a, b, GYN - .1, GYN - .02, 0, .015))
for k, x in enumerate([GX0 + .55] + [(GBAY[i] + GBAY[i + 1]) / 2 for i in range(2)] + [GX1 - .55]):
    add(G, 'est_black', bx(x - .07, x + .07, GYN, GYN + .1, 1.95, 2.25), (.008, 1)); add(G, 'est_led', bx(x - .05, x + .05, GYN + .1, GYN + .105, 1.98, 2.22))
    add(G, 'est_led', bx(x - .05, x + .05, GYN + .02, GYN + .09, 1.94, 1.945))
    LIGHTS.append((G, f'light_garage_out_{k}', (x, GYN + .25, 2.0), '#ffd9a0', 70, 'point', None))
t = text_bm('Nº 7', .26, .6); t.transform(Matrix.Translation((GX0 + .55, GYN + .052, 2.62)) @ Matrix.Rotation(pi, 4, 'Z') @ TXT_FRONT); add(G, 'est_brass', t)
# Fallrohre, Rinne
for x in (GX0 + .12, GX1 - .12):
    add(G, 'gun_steel', cyl(.045, GH + .4, at=(x, GYN + .12, 0), seg=8)); add(G, 'gun_steel', bx(x - .07, x + .07, GYN + .02, GYN + .2, GH + .3, GH + .42), (.006, 1))
for x in (GX0 + .12, GX1 - .12):                                                # Rohrschellen, Standrohr mit Reinigungsklappe, Rinnstein
    for z in (.9, 1.9, 2.9): add(G, 'gun_steel', bx(x - .06, x + .06, GYN + .02, GYN + .2, z, z + .04), (.006, 1)); add(G, 'gun_steel', bx(x - .015, x + .015, GYN, GYN + .07, z + .005, z + .035))
    add(G, 'frame_dark', cyl(.055, .6, at=(x, GYN + .12, 0), seg=10), (.006, 1)); add(G, 'frame_dark', bx(x - .04, x + .04, GYN + .16, GYN + .18, .3, .42), (.004, 1))
    add(G, 'concrete_d', bx(x - .15, x + .15, GYN + .02, GYN + .42, -.01, .02), (.006, 1))
    scol(G, f'downpipe_g_{int(x)}', x - .07, x + .07, GYN, GYN + .22, 0, GH + .45)
# Attika: Stoßfugen der Abdeckbleche, Notüberläufe; Dach: Bahnenstöße, Lüfter, Ventilator mit Kabeltrasse
for x in [GX0 + 2.0 * k for k in range(1, 7)]:
    for y0, y1 in ((GYN - .27, GYN + .05), (GYS - .05, GYS + .27)): add(G, 'hazard_k', bx(x - .004, x + .004, y0, y1, GH + .5, GH + .565))
for y in (-33.0, -29.5):
    for x0, x1 in ((GX0 - .05, GX0 + .27), (GX1 - .27, GX1 + .05)): add(G, 'hazard_k', bx(x0, x1, y - .004, y + .004, GH + .5, GH + .565))
for x in (6.1, 13.1):
    add(G, 'gun_steel', bx(x - .07, x + .07, GYN - .22, GYN + .3, GH + .24, GH + .26)); add(G, 'gun_steel', bx(x - .07, x - .06, GYN - .22, GYN + .3, GH + .24, GH + .32)); add(G, 'gun_steel', bx(x + .06, x + .07, GYN - .22, GYN + .3, GH + .24, GH + .32))
for x in [GX0 + .22 + k * 1.0 for k in range(1, 13)]:
    for a_, b_ in segs(GYS + .22, GYN - .22, [(y0 - .14, y1 + .14) for x0, x1, y0, y1 in GSKY if x0 - .14 < x < x1 + .14]):
        add(G, 'frame_dark', fquad(x - .025, x + .025, a_, b_, GH + .2215))
for k, (x, y) in enumerate(((5.0, -34.3), (8.0, -34.3))):
    whirly(x, y, GH + .22, G); scol(G, f'whirly_g{k}', x - .3, x + .3, y - .3, y + .3, GH + .22, GH + 1.1)
FX, FY = 11.2, -34.3                                                             # Abluftventilator (Kasten mit Haube), Kabeltrasse zur Attika-Dose
add(G, 'hall_alu', bx(FX - .35, FX + .35, FY - .35, FY + .35, GH + .22, GH + .62), (.015, 2)); add(G, 'hall_alu', bx(FX - .42, FX + .42, FY - .42, FY + .42, GH + .62, GH + .66), (.01, 1))
add(G, 'frame_dark', bx(FX - .3, FX + .3, FY - .36, FY - .35, GH + .3, GH + .56))
for k in range(5): add(G, 'hall_alu', bx(FX - .3, FX + .3, FY - .38, FY - .35, GH + .32 + k * .05, GH + .34 + k * .05))
add(G, 'est_panel_d', bx(FX + .35, FX + .5, FY - .1, FY + .1, GH + .3, GH + .5), (.006, 1))
scol(G, 'roof_fan', FX - .42, FX + .5, FY - .42, FY + .42, GH + .22, GH + .66)
TY = FY
for x in [FX + .7 + k * 1.1 for k in range(4)]: add(G, 'rubber', bx(x - .1, x + .1, TY - .15, TY + .15, GH + .22, GH + .3), (.01, 1))
for sy in (-.1, .1): add(G, 'steel_grey', bx(FX + .5, GX1 - .3, TY + sy - .006, TY + sy + .006, GH + .3, GH + .36))
x = FX + .55
while x < GX1 - .32: add(G, 'steel_grey', bx(x - .004, x + .004, TY - .1, TY + .1, GH + .3, GH + .306)); x += .15
add(G, 'hazard_k', tube((FX + .5, TY, GH + .32), (GX1 - .35, TY, GH + .32), .015, 6))
add(G, 'est_panel_d', bx(GX1 - .32, GX1 - .22, TY - .12, TY + .12, GH + .25, GH + .48), (.006, 1))
# Front außen: Codeschloss je Tor, Kamera an der Ecke, Außensteckdose an der Westseite
for i, x in enumerate((GX0 + .55, (GBAY[0] + GBAY[1]) / 2, (GBAY[1] + GBAY[2]) / 2)):
    pb(G, f'keypad_{i}')
    add(G, 'est_black', bx(x - .065, x + .065, GYN, GYN + .04, 1.15, 1.42), (.006, 1)); add(G, 'screen', bx(x - .045, x + .045, GYN + .04, GYN + .042, 1.36, 1.4))
    for r in range(4):
        for c_ in range(3): add(G, 'chrome', bx(x - .04 + c_ * .03 - .011, x - .04 + c_ * .03 + .011, GYN + .04, GYN + .047, 1.18 + r * .042, 1.207 + r * .042), (.002, 1))
    add(G, 'est_led', cyl(.005, .004, at=(x + .045, GYN + .04, 1.17), seg=6, axis='Y'))
    pe(col=True)
def camera(grp, x, y, z, rz):
    """Kuppelfreie Bullet-Kamera an Wandarm (Arm lokal −y), wie an den Mauerecken."""
    M4 = Matrix.Translation((x, y, z)) @ Matrix.Rotation(rz, 4, 'Z')
    for m, b in (('paint_w', bx(-.05, .05, -.05, .05, -.15, .05)), ('paint_w', bx(-.06, .06, -.36, -.06, -.05, .07)), ('hazard_k', cyl(.04, .02, at=(0, -.37, .01), seg=10, axis='Y')),
                 ('lens', cyl(.025, .012, at=(0, -.385, .01), seg=8, axis='Y')), ('lens_red', ico(.008, (.035, -.37, .05), 1, 1, 0)), ('paint_w', bx(-.007, .007, -.08, .0, .0, .14)),
                 ('paint_w', bx(-.07, .07, -.37, -.04, .07, .09))):
        b.transform(M4); add(grp, m, b, (.006, 1) if m == 'paint_w' else None)
camera(G, GX0 - .06, GYN - .3, 3.05, -pi * .78)
add(G, 'est_panel_d', bx(GX0 - .05, GX0, -28.3, -28.12, .38, .56), (.008, 1)); add(G, 'est_panel', bx(GX0 - .065, GX0 - .05, -28.29, -28.13, .4, .54), (.004, 1))
add(G, 'est_panel_d', bx(GX0 - .07, GX0 - .065, -28.25, -28.17, .52, .535))
add(G, 'est_panel_d', tube((GX0 - .025, -28.21, .56), (GX0 - .025, -28.21, 1.6), .01, 6))
# Mülltonnen (240 l) neben der Garage: Korpus, Deckel mit Griffleiste, Räder, Achse
def bin240(x, y, m, name, rz=0.0):
    pb(G, name)
    M4 = Matrix.Translation((x, y, 0)) @ Matrix.Rotation(rz, 4, 'Z')
    def B(mm, b, bev=None): b.transform(M4); add(G, mm, b, bev)
    B(m, prism([(-.27, .06), (.27, .06), (.3, 1.0), (-.3, 1.0)], .66, y=-.33), (.02, 2))
    B(m, bx(-.32, .32, -.36, .36, 1.0, 1.05), (.012, 1)); B(m, bx(-.3, .3, -.4, -.36, 1.0, 1.04), (.006, 1))
    B(m, bx(-.25, .25, .34, .4, .95, 1.0), (.006, 1)); B('gun_metal', tube((-.25, .38, .95), (.25, .38, .95), .015, 6))
    for sx in (-.26, .2): B('tire', cyl(.1, .06, at=(sx, .3, .1), seg=12, axis='X'))
    B('gun_steel', tube((-.27, .3, .1), (.27, .3, .1), .012, 6))
    B('paint_w', bx(-.12, .12, -.34, -.335, .6, .75))
    pe(col=True)
bin240(2.8, -26.38, 'hall_drum_g', 'bin_g0', pi); bin240(3.5, -26.38, 'est_blue', 'bin_g1', pi)
# Innen: Epoxidboden, Stellplatzlinien, Radstopper, Ölmatten, Wandfarbe, LED-Leisten
add(G, 'est_epoxy', bx(GIX0, GIX1, GIYS, GIYN + .3, -.01, .02))
add(G, 'est_render', bx(GIX0, GIX1, GIYS, GIYS + .005, .02, GH), None); add(G, 'est_render', bx(GIX0, GIX0 + .005, GIYS, GIYN, .02, GH)); add(G, 'est_render', bx(GIX1 - .005, GIX1, GIYS, GIYN, .02, GH))
add(G, 'est_render', bx(GIX0, GIX1, GIYN - .005, GIYN, GDH + .1, GH))
slab_holes(G, 'est_ceil', GIX0, GIX1, GIYS, GIYN, GH - .01, GH, GSKY)
def led_fixture(x, y, ln=1.44):
    """LED-Wannenleuchte an der Decke: Gehäuse mit Endkappen, opale Abdeckung, Klemmdose mit Leerrohr-Anschluss."""
    add(G, 'est_panel', bx(x - ln / 2, x + ln / 2, y - .085, y + .085, GH - .075, GH - .01), (.012, 2))
    add(G, 'est_led', bx(x - ln / 2 + .035, x + ln / 2 - .035, y - .06, y + .06, GH - .081, GH - .075))
    for s in (-1, 1): xe = x + s * (ln / 2 - .012); add(G, 'est_panel_d', bx(xe - .015, xe + .015, y - .09, y + .09, GH - .08, GH - .01), (.006, 1))
    add(G, 'est_panel_d', bx(x + ln / 2 + .04, x + ln / 2 + .14, y - .05, y + .05, GH - .06, GH - .01), (.006, 1))
    add(G, 'est_panel_d', tube((x + ln / 2, y, GH - .035), (x + ln / 2 + .04, y, GH - .035), .008, 6))
for i in range(4):
    x = GIX0 + (GIX1 - GIX0) * i / 3
    if 0 < i < 3: add(G, 'hazard_y', fquad(x - .05, x + .05, GIYS + .9, GIYN - .3, .022))
for i, c in enumerate(GBAY):
    for s in (-.85, .85):
        add(G, 'rubber', bx(c + s - .3, c + s + .3, -33.95, -33.75, .02, .12), (.02, 2)); add(G, 'hazard_y', bx(c + s - .28, c + s - .2, -33.96, -33.74, .02, .121))
        add(G, 'hazard_y', bx(c + s + .2, c + s + .28, -33.96, -33.74, .02, .121))
    add(G, 'hall_mat', fquad(c - .9, c + .9, -32.2, -30.6, .023))
    blob(G, 'hall_oil', c + rs.uniform(-.3, .3), -31.3 + rs.uniform(-.3, .3), rs.uniform(.15, .3), .024, 900 + i, sy=.7)
    for yy in (-33.2, -30.6, -28.2): led_fixture(c - .07, yy)
    LIGHTS.append((G, f'light_garage_{i}', (c, -31.0, GH - .2), '#f2f6ff', 160, 'point', None))
    MARKS.append((G, f'car_{i}', (c, -31.0, 0), pi, {'bay': i}))
# Werkbank (Rückwand, Bucht 3), Lochwand mit Werkzeug, Werkzeugwagen (Bucht 1), Reifenregal (Westwand), Feuerlöscher, Regal mit Autopflege
WBX0, WBX1 = GBAY[2] - 1.3, GBAY[2] + 1.3; WBY = GIYS + .03                  # Lochwand vor den Wandpaneelen
pb(G, 'workbench')
add(G, 'est_walnut', bx(WBX0, WBX1, WBY, WBY + .7, .88, .93), (.01, 1))
add(G, 'gun_metal', bx(WBX0 + .05, WBX1 - .05, WBY + .02, WBY + .66, .1, .88), (.01, 1))
for k in range(4):
    x = WBX0 + .1 + k * .62
    for z in (.18, .42, .66): add(G, 'steel_grey', bx(x, x + .55, WBY + .655, WBY + .665, z, z + .18), (.004, 1)); add(G, 'latch', bx(x + .2, x + .35, WBY + .665, WBY + .68, z + .13, z + .15))
add(G, 'pegboard', bx(WBX0, WBX1, WBY, WBY + .02, 1.05, 2.05), (.006, 1))
for k in range(9):                                                              # Schraubenschlüssel (Silhouetten)
    x = WBX0 + .25 + k * .11; L = .14 + k * .022; add(G, 'gun_steel', bx(x - .012, x + .012, WBY + .02, WBY + .032, 1.8 - L, 1.8))
    add(G, 'gun_steel', cyl(.025, .012, at=(x, WBY + .02, 1.8 + .01), seg=8, axis='Y'))
for k, (x, L, m) in enumerate(((WBX0 + 1.4, .3, 'gun_red'), (WBX0 + 1.55, .26, 'hazard_y'), (WBX0 + 1.7, .28, 'gun_red'), (WBX0 + 1.85, .24, 'est_blue'))):   # Schraubendreher
    add(G, m, bx(x - .015, x + .015, WBY + .02, WBY + .05, 1.55, 1.65)); add(G, 'gun_steel', bx(x - .004, x + .004, WBY + .03, WBY + .04, 1.55 - L * .6, 1.55))
add(G, 'gun_wood', bx(WBX0 + 2.05, WBX0 + 2.09, WBY + .02, WBY + .05, 1.3, 1.62)); add(G, 'gun_metal', bx(WBX0 + 1.99, WBX0 + 2.15, WBY + .02, WBY + .06, 1.62, 1.68))   # Hammer
add(G, 'gun_red', bx(WBX0 + .3, WBX0 + .75, WBY + .25, WBY + .5, .93, 1.15), (.01, 1)); add(G, 'gun_metal', bx(WBX0 + .42, WBX0 + .63, WBY + .36, WBY + .39, 1.15, 1.2))   # Werkzeugkoffer
add(G, 'gun_metal', bx(WBX1 - .55, WBX1 - .2, WBY + .1, WBY + .35, .93, 1.05), (.01, 1)); add(G, 'gun_steel', cyl(.05, .06, at=(WBX1 - .37, WBY + .22, 1.05), seg=10))   # Schraubstock
add(G, 'est_led', bx(WBX0 + .1, WBX1 - .1, WBY + .1, WBY + .14, 2.1, 2.13))
pe(); scol(G, 'workbench', WBX0, WBX1, GIYS, WBY + .7, 0, 1.2)
TCX, TCY = 5.95, GIYS + .45                                                     # Werkzeugwagen rot
pb(G, 'toolcart')
add(G, 'gun_red', bx(TCX - .38, TCX + .38, TCY - .25, TCY + .25, .12, 1.0), (.015, 2))
for k in range(6): add(G, 'gun_steel', bx(TCX - .34, TCX + .34, TCY + .248, TCY + .256, .16 + k * .14, .26 + k * .14), (.003, 1))
add(G, 'gun_metal', bx(TCX - .4, TCX + .4, TCY - .27, TCY + .27, 1.0, 1.03), (.006, 1))
for sx_ in (-.3, .3):
    for sy_ in (-.18, .18): add(G, 'rubber', cyl(.045, .04, at=(TCX + sx_, TCY + sy_, .045), seg=8, axis='X'))
pe(); scol(G, 'toolcart', TCX - .4, TCX + .4, TCY - .27, TCY + .27, 0, 1.05)
RX = GIX0 + .4                                                                  # Reifenregal mit 4 Sätzen (Westwand)
pb(G, 'tirerack')
for y0_ in (-34.9, -33.6):
    for z in (.05, .95, 1.85):
        add(G, 'hazard_y', bx(RX - .3, RX + .3, y0_, y0_ + 1.15, z, z + .04), (.004, 1))
    for yy in (y0_, y0_ + 1.11):
        for xx in (RX - .3, RX + .26): add(G, 'est_blue', bx(xx, xx + .04, yy, yy + .04, 0, 2.6))
    for z in (.09, .99):
        for j in range(4): add(G, 'tire', torus(.27, .1, at=(RX, y0_ + .18 + j * .26, z + .3), seg=14, seg2=6, axis='Y'))
pe(); scol(G, 'tirerack', RX - .31, RX + .31, -34.95, -32.4, 0, 2.6)
pb(G, 'extinguisher_g')
add(G, 'gun_red', cyl(.08, .5, at=(GX0 + WT + .13, GYN - WT - .35, .35), seg=10), (.01, 1)); add(G, 'hazard_k', cyl(.03, .08, at=(GX0 + WT + .13, GYN - WT - .35, .85), seg=8))
add(G, 'gun_red', dome(.08, at=(GX0 + WT + .13, GYN - WT - .35, .85), seg=10, rings=3, h=.05)); add(G, 'rubber', tube((GX0 + WT + .17, GYN - WT - .35, .9), (GX0 + WT + .2, GYN - WT - .27, .5), .012, 6))
add(G, 'est_black', bx(GX0 + WT + WI, GX0 + WT + WI + .02, GYN - WT - .5, GYN - WT - .2, .3, .38))
pe(col=True)
SHX = GIX1 - .25                                                                  # Regal Autopflege (Ostwand), 4 Ebenen
pb(G, 'shelf_care')
for z in (.3, .9, 1.5):
    add(G, 'steel_grey', bx(SHX - .22, SHX + .22, -34.6, -32.6, z, z + .03), (.004, 1))
    for j in range(7):
        m = rs.choice(('est_blue', 'gun_red', 'hazard_y', 'paint_w', 'hazard_k')); add(G, m, cyl(.05, rs.uniform(.16, .26), at=(SHX + rs.uniform(-.1, .1), -34.45 + j * .27, z + .03), seg=8), (.004, 1))
for yy in (-34.6, -32.65): add(G, 'steel_grey', bx(SHX - .22, SHX + .22, yy, yy + .04, 0, 1.9))
# --- Kleinteile (lokaler Baukasten A: Front −y) – Kanister, Ölflaschen, Sprühdosen, Kartons, Sichtlagerkästen, Eimer
def jerrycan(A, x, y, z, m, rz=0.0):
    """20-l-Kanister: Prägekreuz an beiden Seiten, Dreifachgriff, Ausguss mit Bügelverschluss."""
    M = Matrix.Translation((x, y, z)) @ Matrix.Rotation(rz, 4, 'Z')
    def J(mm, b, bev=None): b.transform(M); A(mm, b, bev)
    J(m, bx(-.17, .17, -.08, .08, 0, .4), (.02, 2))
    for sy in (-1, 1):
        for p0, p1 in (((-.12, .07), (.12, .33)), ((-.12, .33), (.12, .07))):
            J(m, beam((p0[0], sy * .082, p0[1]), (p1[0], sy * .082, p1[1]), .03, .006, up=(0, sy, 0)))
    J(m, bx(-.1, .17, -.018, .018, .44, .47), (.008, 1))
    for xx in (-.1, .02, .13): J(m, bx(xx, xx + .04, -.018, .018, .4, .45), (.006, 1))
    J('gun_metal', cyl(.028, .05, at=(-.13, 0, .4), seg=8)); J('gun_metal', bx(-.16, -.1, -.01, .01, .45, .46))
def oilbottle(A, x, y, z, m, h=.24):
    A(m, bx(x - .05, x + .05, y - .03, y + .03, z, z + h * .8), (.012, 2)); A(m, cyl(.02, h * .2, at=(x + .02, y, z + h * .8), seg=8))
    A('hazard_k', cyl(.023, .025, at=(x + .02, y, z + h), seg=8)); A('paper', bx(x - .043, x + .043, y - .032, y - .03, z + h * .2, z + h * .6))
def spraycan(A, x, y, z, m):
    A(m, cyl(.03, .19, at=(x, y, z), seg=10)); A('chrome', cyl(.03, .025, at=(x, y, z + .19), seg=10, r2=.012)); A('paint_w', cyl(.008, .015, at=(x, y, z + .215), seg=6))
def carton(A, x, y, z, sx, sy, sz, seed=0):
    A('cardboard', bx(x - sx / 2, x + sx / 2, y - sy / 2, y + sy / 2, z, z + sz), (.006, 1))
    A('hall_tape', bx(x - .03, x + .03, y - sy / 2 - .002, y + sy / 2 + .002, z + sz, z + sz + .002)); A('hall_tape', bx(x - .03, x + .03, y - sy / 2 - .002, y - sy / 2, z + sz * .7, z + sz))
    A('paper', bx(x - sx * .38, x - sx * .08, y - sy / 2 - .003, y - sy / 2, z + sz * .25, z + sz * .5))
def storebin(A, x, y, z, w, d, h, m='est_blue'):
    """Sichtlagerkasten: offene Front mit Griffmulde, Etikett."""
    for b_ in (bx(x - w / 2, x + w / 2, y - d / 2, y + d / 2, z, z + .015), bx(x - w / 2, x - w / 2 + .012, y - d / 2, y + d / 2, z, z + h),
               bx(x + w / 2 - .012, x + w / 2, y - d / 2, y + d / 2, z, z + h), bx(x - w / 2, x + w / 2, y + d / 2 - .012, y + d / 2, z, z + h),
               bx(x - w / 2, x + w / 2, y - d / 2, y - d / 2 + .012, z, z + h * .45)): A(m, b_, (.003, 1))
    A('paper', bx(x - w * .3, x + w * .3, y - d / 2 - .002, y - d / 2, z + h * .15, z + h * .35))
    A('steel_grey', bx(x - w / 2 + .02, x + w / 2 - .02, y - d / 2 + .02, y + d / 2 - .02, z + .015, z + h * .35))      # Kleinteile
def bucket(A, x, y, z, m='paint_w', lid='est_blue'):
    A(m, cyl(.13, .22, at=(x, y, z), seg=14, r2=.145), (.006, 1)); A(lid, cyl(.15, .02, at=(x, y, z + .22), seg=14)); A('steel_grey', torus(.14, .005, at=(x, y, z + .2), seg=12, seg2=4, axis='X'))
    A('paper', cyl(.139, .08, at=(x, y, z + .06), seg=14, r2=.143))
def rack(A, w, d, levels, fill, posts='est_blue', beams='hazard_y'):
    """Schwerlastregal: Rahmen mit Diagonalen, Traversen, verzinkte Böden; fill(A, Ebene, z) bestückt."""
    top = levels[-1] + .06
    for x in (-w / 2, w / 2 - .045):
        for y in (-d, -.045): A(posts, bx(x, x + .045, y, y + .045, 0, top), (.004, 1))
        for k in range(int(top / .55)): A(posts, beam((x + .022, -.04, .1 + k * .55), (x + .022, -d + .04, .1 + (k + 1) * .55), .02, .012, up=(1, 0, 0)))
        A('rubber', bx(x - .01, x + .055, -d - .01, .01, 0, .02))
    for i, z in enumerate(levels):
        A('steel_grey', bx(-w / 2 + .045, w / 2 - .045, -d + .02, -.02, z - .02, z), (.003, 1))
        for y0 in (-d, -.05): A(beams, bx(-w / 2 + .045, w / 2 - .045, y0, y0 + .05, z - .08, z), (.004, 1))
        fill(A, i, z)

log('Garage Ausbau')
# Regal Autopflege: Boden + Deckel, Ware auf Boden und Deckel
AE = LA(G, (GIX1 - WI, -33.6, 0), -pi / 2)                                       # lokal x → Welt −y
add(G, 'steel_grey', bx(SHX - .22, SHX + .22, -34.6, -32.6, 1.86, 1.89), (.004, 1))
for k, u in enumerate((-.72, -.18, .38)): storebin(AE, u, -.22, .02, .46, .36, .24, ('est_blue', 'gun_red', 'est_blue')[k])
carton(AE, -.55, -.22, 1.89, .5, .36, .26); carton(AE, .1, -.22, 1.89, .42, .34, .22); oilbottle(AE, .55, -.22, 1.89, 'hazard_y')
pe(); scol(G, 'shelf_care', SHX - .24, SHX + .24, -34.62, -32.6, 0, 2.2)

# Wandpaneele (Sockel 0…1,2 m mit Stoßfugen, Alu-Abschluss, Sockelleiste) an allen Innenwänden, Frontwand zwischen den Toren
GDOORX = [(a, b) for a, b, *_ in DOORS_G]
def WB(axis, fixed, sgn, a, b, d0, d1, c0, c1):
    f0, f1 = sorted((fixed + sgn * d0, fixed + sgn * d1)); return bx(a, b, f0, f1, c0, c1) if axis == 'x' else bx(f0, f1, a, b, c0, c1)
for axis, fixed, sgn, u0, u1, holes in (('x', GIYS, 1, GIX0, GIX1, ()), ('y', GIX0, 1, GIYS + WI, GIYN - WI, ()), ('y', GIX1, -1, GIYS + WI, GIYN - WI, ()), ('x', GIYN, -1, GIX0, GIX1, GDOORX)):
    for a, b in segs(u0, u1, holes):
        add(G, 'est_panel', WB(axis, fixed, sgn, a, b, 0, WI, .15, 1.2))
        add(G, 'est_panel_d', WB(axis, fixed, sgn, a, b, 0, WI + .01, .02, .15), (.003, 1))
        add(G, 'hall_alu', WB(axis, fixed, sgn, a, b, 0, WI + .014, 1.2, 1.225), (.003, 1))
        u = a + 1.2
        while u < b - .15: add(G, 'est_panel_d', WB(axis, fixed, sgn, u - .003, u + .003, WI, WI + .002, .17, 1.19)); u += 1.2
# Rammschutz an den Seitenwänden (Türhöhe der Autos in Bucht 1 und 3)
for fixed, sgn in ((GIX0, 1), (GIX1, -1)):
    add(G, 'rubber', WB('y', fixed, sgn, -32.2, -29.6, WI, WI + .045, .5, .72), (.012, 2))
    for k in range(6): y = -32.05 + k * .43; add(G, 'hazard_y', WB('y', fixed, sgn, y, y + .14, WI + .045, WI + .048, .53, .69))
# Kabelkanal mit Steckdosen, Leerrohre, Verteilerkasten
def duct(axis, fixed, sgn, u0, u1, z=1.3):
    add(G, 'est_duct', WB(axis, fixed, sgn, u0, u1, WI, WI + .055, z, z + .075), (.006, 1))
    add(G, 'est_panel', WB(axis, fixed, sgn, u0, u1, WI + .055, WI + .057, z + .035, z + .04))
    for u in (u0, u1): add(G, 'est_duct', WB(axis, fixed, sgn, u - .012, u + .012, WI, WI + .06, z - .005, z + .08), (.004, 1))
def socket(A, u, z=1.3, n=2):
    """Aufputz-Steckdose(n) auf dem Kanal (lokal: Kanalfront bei y = −.055)."""
    A('est_duct', bx(u - .045, u - .045 + n * .09, -.088, -.055, z - .004, z + .079), (.008, 2))
    for k in range(n):
        uu = u + k * .09
        A('est_panel', cyl(.028, .004, at=(uu, -.092, z + .037), seg=12, axis='Y'))
        for du in (-.01, .01): A('hazard_k', cyl(.0035, .004, at=(uu + du, -.093, z + .037), seg=6, axis='Y'))
duct('y', GIX0, 1, -32.3, -28.1); duct('y', GIX1, -1, -32.4, -27.5)
duct('x', GIYS, 1, 4.45, 5.45); duct('x', GIYS, 1, 7.95, 11.15, z=.93)
socket(LA(G, (GIX0 + WI, -31.5, 0), pi / 2), -.05); socket(LA(G, (GIX0 + WI, -28.5, 0), pi / 2), 0, n=1)
socket(LA(G, (GIX1 - WI, -32.0, 0), -pi / 2), 0); socket(LA(G, (GIX1 - WI, -28.0, 0), -pi / 2), 0, n=1)
socket(LA(G, (4.95, GIYS + WI, 0), pi), -.05); socket(LA(G, (8.4, GIYS + WI, 0), pi), 0, z=.93, n=3); socket(LA(G, (10.6, GIYS + WI, 0), pi), 0, z=.93)
def conduit(pts, r=.011, m='est_panel_d'):
    for p, q in zip(pts, pts[1:]): add(G, m, tube(p, q, r, 6))
    for p in pts[1:-1]: add(G, m, ico(r * 1.25, p, 1, 0, 0))
    for p, q in zip(pts, pts[1:]):                                              # Rohrschellen alle 0,8 m
        L = (Vector(q) - Vector(p)).length
        for k in range(1, int(L / .8) + 1): c = Vector(p).lerp(Vector(q), k * .8 / L); add(G, 'steel_grey', cyl(r * 1.6, .02, at=(c.x, c.y, c.z - .01), seg=6) if abs(q[2] - p[2]) > .1 else ico(r * 1.5, c, 1, 0, 0))
# Verteilerkasten (Westwand): Tür mit Griff, Warnzeichen, Typenschild, Leerrohre zur Decke und zum Kanal
pb(G, 'fusebox')
A = LA(G, (GIX0 + WI, -28.95, 0), pi / 2)
A('est_panel', bx(-.3, .3, -.15, 0, 1.5, 2.3), (.012, 2)); A('est_panel', bx(-.285, .285, -.162, -.15, 1.515, 2.285), (.006, 1))
A('est_panel_d', bx(.2, .235, -.18, -.162, 1.85, 1.98), (.004, 1)); A('hazard_k', cyl(.012, .006, at=(.217, -.186, 1.82), seg=8, axis='Y'))
A('hazard_k', vpoly([(-.13, 2.02), (.13, 2.02), (0, 2.24)], -.163)); A('sign_y', vpoly([(-.11, 2.035), (.11, 2.035), (0, 2.215)], -.164))
A('hazard_k', vpoly([(-.012, 2.18), (.02, 2.12), (0, 2.12), (.015, 2.06), (-.02, 2.125), (0, 2.125)], -.165))
A('paint_w', bx(-.2, .05, -.164, -.162, 1.58, 1.66)); ltext(A, '400 V  ·  UV 1', .035, -.075, 1.62, 'hazard_k', d=-.165, maxw=.22)
pe(col=True)
conduit([(GIX0 + WI + .07, -28.85, 2.3), (GIX0 + WI + .07, -28.85, GH - .03), (GIX0 + WI + .07, -30.42, GH - .03), (GIX1 - .1, -30.42, GH - .03)])
conduit([(GIX0 + WI + .03, -28.75, 1.375), (GIX0 + WI + .03, -28.75, 1.5)])
for x in (GIX0 + WI + .1, GIX0 + WI + .13): add(G, 'est_panel_d', tube((x, -29.1, 2.3), (x, -29.1, GH - .01), .014, 6))
# Erste-Hilfe-Kasten, Wanduhr, Blechschild, Feuerlöscher-Schild (Westwand)
pb(G, 'firstaid')
A = LA(G, (GIX0 + WI, -30.05, 0), pi / 2)
A('est_aid', bx(-.2, .2, -.12, 0, 1.55, 1.87), (.015, 2)); A('est_aid', bx(-.205, .205, -.125, -.115, 1.55, 1.56))
A('paint_w', bx(-.025, .025, -.124, -.12, 1.63, 1.79)); A('paint_w', bx(-.08, .08, -.124, -.12, 1.685, 1.735))
A('gun_metal', bx(-.07, .07, -.07, -.05, 1.87, 1.9), (.004, 1)); ltext(A, 'FIRST AID', .03, 0, 1.585, 'paint_w', d=-.125)
pe(col=True)
def wallclock(A, z, r=.17, rim='hazard_k', face='paint_w', d=.05, hm=(10, 9)):
    A(rim, cyl(r, d, at=(0, -d, z), seg=24, axis='Y'), (.01, 1)); A(face, cyl(r - .02, .004, at=(0, -d - .004, z), seg=24, axis='Y'))
    A('glass', cyl(r - .015, .003, at=(0, -d - .012, z), seg=24, axis='Y'))
    for k in range(12):
        a = k * pi / 6; r0 = r - .035; L = .05 if k % 3 == 0 else .025
        A('hazard_k', beam((math.sin(a) * r0, -d - .006, z + math.cos(a) * r0), (math.sin(a) * (r0 - L), -d - .006, z + math.cos(a) * (r0 - L)), .012 if k % 3 == 0 else .006, .002, up=(0, -1, 0)))
    ah, am = (hm[0] + hm[1] / 60) * pi / 6, hm[1] * pi / 30
    A('hazard_k', beam((0, -d - .008, z), (math.sin(ah) * r * .5, -d - .008, z + math.cos(ah) * r * .5), .014, .002, up=(0, -1, 0)))
    A('hazard_k', beam((0, -d - .009, z), (math.sin(am) * r * .78, -d - .009, z + math.cos(am) * r * .78), .009, .002, up=(0, -1, 0)))
    A('sign_red', beam((0, -d - .01, z), (math.sin(4.2) * r * .8, -d - .01, z + math.cos(4.2) * r * .8), .003, .002, up=(0, -1, 0)))
    A('hazard_k', cyl(.008, .012, at=(0, -d - .012, z), seg=8, axis='Y'))
pb(G, 'clock_g'); wallclock(LA(G, (GIX0 + WI, -30.75, 0), pi / 2), 2.45); pe(col=True)
pb(G, 'sign_oil')
A = LA(G, (GIX0 + WI, -31.75, 0), pi / 2)
A('gun_red', bx(-.3, .3, -.012, 0, 1.6, 2.4), (.006, 1)); A('sign_y', bx(-.27, .27, -.014, -.012, 1.63, 1.7)); A('sign_y', bx(-.27, .27, -.014, -.012, 2.3, 2.37))
ltext(A, 'MOTOR', .11, 0, 2.15, 'paint_w', d=-.015, maxw=.5); ltext(A, 'OIL', .2, 0, 1.94, 'sign_y', d=-.015, maxw=.5); ltext(A, 'SINCE 1952 · HIGH OCTANE', .028, 0, 1.76, 'paint_w', d=-.015, maxw=.48)
for xx in (-.27, .27):
    for zz in (1.64, 2.36): A('chrome', cyl(.008, .006, at=(xx, -.018, zz), seg=6, axis='Y'))
pe(col=True)
pb(G, 'sign_fire_g')
A = LA(G, (GIX0 + WI, -27.65, 0), pi / 2)
A('sign_red', bx(-.13, .13, -.008, 0, 1.15, 1.42), (.003, 1)); ltext(A, 'FIRE', .07, 0, 1.33, 'paint_w', d=-.009); ltext(A, 'EXTINGUISHER', .026, 0, 1.22, 'paint_w', d=-.009, maxw=.22)
pe(col=True)
# Ostwand: Sitzbank, Garagenordnung, Schlüsselkasten
pb(G, 'bench_g')
A = LA(G, (GIX1 - WI, -30.9, 0), -pi / 2)
for sx in (-.52, .52):
    A('gun_metal', bx(sx - .02, sx + .02, -.33, -.29, 0, .43), (.004, 1)); A('gun_metal', bx(sx - .02, sx + .02, -.33, -.03, .39, .43), (.004, 1))
    A('gun_metal', bx(sx - .02, sx + .02, -.07, -.03, 0, .43), (.004, 1)); A('rubber', bx(sx - .03, sx + .03, -.34, -.02, 0, .015))
for k in range(4): A('wood', bx(-.6, .6, -.36 + k * .085, -.36 + k * .085 + .07, .43, .465), (.006, 1))
A('wood', bx(-.6, .6, -.03, 0, .72, .84), (.008, 1))
A('est_leather_k', dome(.12, at=(.3, -.2, .465), seg=12, rings=4, h=.13)); A('gun_red', torus(.115, .012, at=(.3, -.2, .5), seg=12, seg2=4, axis='Z'))   # Helm
A('lens', bx(.2, .4, -.33, -.31, .52, .57))
A('hall_tape', bx(-.45, -.15, -.3, -.12, .465, .49), (.01, 1))                    # gefalteter Lappen
pe(col=True)
pb(G, 'sign_rules')
A = LA(G, (GIX1 - WI, -29.6, 0), -pi / 2)
A('paper', bx(-.25, .25, -.006, 0, 1.5, 2.2), (.002, 1)); A('hazard_k', bx(-.23, .23, -.008, -.006, 2.05, 2.15))
ltext(A, 'GARAGE RULES', .05, 0, 2.1, 'paint_w', d=-.009, maxw=.42)
for k in range(7): A('hazard_k', bx(-.2, -.2 + (.25 + (k * 37 % 13) / 80), -.008, -.006, 1.94 - k * .055, 1.955 - k * .055))
A('sign_red', cyl(.06, .002, at=(.13, -.008, 1.6), seg=16, axis='Y')); A('paint_w', cyl(.048, .002, at=(.13, -.009, 1.6), seg=16, axis='Y'))
A('sign_red', beam((.095, -.0105, 1.565), (.165, -.0105, 1.635), .012, .001, up=(0, -1, 0)))
for xx, zz in ((-.24, 2.19), (.24, 2.19)): A('gun_red', cyl(.012, .01, at=(xx, -.012, zz), seg=6, axis='Y'))
pe(col=True)
pb(G, 'keybox')
A = LA(G, (GIX1 - WI, -28.7, 0), -pi / 2)
A('gun_metal', bx(-.16, .16, -.08, 0, 1.5, 1.86), (.008, 1)); A('glass', bx(-.13, .13, -.083, -.08, 1.54, 1.82))
for k in range(6):
    xx = -.1 + (k % 3) * .1; zz = 1.72 - (k // 3) * .14
    A('steel_grey', cyl(.004, .012, at=(xx, -.06, zz), seg=5, axis='Y')); A(('sign_red', 'est_blue', 'sign_y')[k % 3], bx(xx - .012, xx + .012, -.06, -.055, zz - .06, zz - .015))
    A('chrome', torus(.01, .002, at=(xx, -.058, zz - .07), seg=8, seg2=3, axis='Y'))
A('latch', bx(.12, .14, -.09, -.08, 1.66, 1.72))
pe(col=True)
# Rückwand: Kompressor mit Schlauchtrommel, Wagenheber, Reifenstapel, Werkstattschränke mit Werkzeugwand, Hängeschränke, Regal, Fass, Kalender
pb(G, 'compressor')
A = LA(G, (4.92, GIYS + WI, 0), pi)
A('gun_red', cyl(.2, .64, at=(-.32, -.3, .32), seg=16, axis='X'), (.01, 1))
A('gun_red', cyl(.13, .06, at=(-.38, -.3, .32), seg=16, axis='X', r2=.2)); A('gun_red', cyl(.2, .06, at=(.32, -.3, .32), seg=16, axis='X', r2=.13))
for sx in (-.2, .2): A('gun_metal', bx(sx - .03, sx + .03, -.44, -.16, .1, .16))
for sy in (-.47, -.13): A('rubber', cyl(.09, .045, at=(-.26, sy - .022, .09), seg=12, axis='Y')); A('gun_steel', cyl(.035, .05, at=(-.26, sy - .025, .09), seg=8, axis='Y'))
A('rubber', bx(.24, .3, -.4, -.2, 0, .1))
A('gun_steel', tube((-.26, -.47, .09), (-.26, -.13, .09), .012, 6))
A('gun_metal', bx(-.22, .06, -.4, -.2, .5, .72), (.015, 2))                          # Motor mit Kühlrippen
for k in range(6): A('gun_metal', bx(-.21 + k * .045, -.19 + k * .045, -.405, -.195, .52, .7))
A('gun_steel', cyl(.07, .14, at=(.16, -.3, .5), seg=10), (.004, 1))
for k in range(4): A('gun_steel', torus(.075, .008, at=(.16, -.3, .56 + k * .025), seg=10, seg2=4, axis='Z'))
A('gun_red', bx(.07, .1, -.44, -.14, .48, .76), (.008, 1))                            # Riemenschutz
A('chrome', cyl(.05, .015, at=(-.05, -.45, .62), seg=14, axis='Y')); A('paint_w', cyl(.042, .002, at=(-.05, -.452, .62), seg=14, axis='Y'))
A('sign_red', beam((-.05, -.456, .62), (-.02, -.456, .65), .004, .002, up=(0, -1, 0)))
A('hazard_k', bx(-.3, -.22, -.3, -.2, .52, .62), (.006, 1)); A('sign_red', cyl(.012, .015, at=(-.26, -.31, .6), seg=8, axis='Y'))   # Druckschalter
A('gun_steel', tube((-.4, -.3, .5), (-.4, -.3, .88), .014, 6)); A('rubber', tube((-.4, -.3, .88), (-.4, -.15, .88), .02, 8))     # Griff
pe(col=True)
pb(G, 'hosereel')
A = LA(G, (4.92, GIYS + WI, 0), pi)
z = 1.58
A('gun_metal', bx(-.12, .12, -.02, 0, z - .2, z + .2), (.006, 1)); A('gun_metal', bx(-.03, .03, -.16, -.02, z - .03, z + .03))
for yy in (-.17, -.34): A('est_cab_r', cyl(.21, .012, at=(0, yy, z), seg=20, axis='Y'))
A('gun_metal', cyl(.06, .19, at=(0, -.35, z), seg=12, axis='Y'))
for k in range(4): A('hazard_y', torus(.1 + k * .022, .012, at=(0, -.255, z), seg=18, seg2=4, axis='Y'))
A('hazard_y', tube((.18, -.255, z - .05), (.24, -.3, z - .5), .012, 6)); A('hazard_y', tube((.24, -.3, z - .5), (.2, -.32, z - .62), .012, 6))
A('brass', cyl(.016, .07, at=(.2, -.32, z - .69), seg=8))
pe(col=True)
pb(G, 'jack')
A = LA(G, (6.72, GIYS + WI, 0), pi)
A('gun_red', bx(-.15, .15, -.74, -.12, .06, .19), (.015, 2)); A('gun_red', bx(-.13, .13, -.72, -.14, .19, .22))
for sx in (-.12, .12):
    A('gun_steel', cyl(.055, .04, at=(sx - .02 if sx < 0 else sx - .02, -.66, .055), seg=12, axis='X')); A('gun_metal', cyl(.035, .05, at=(sx - .025, -.2, .035), seg=8, axis='X'))
A('gun_red', beam((0, -.3, .2), (0, -.7, .3), .09, .05)); A('gun_metal', cyl(.065, .04, at=(0, -.72, .3), seg=12)); A('gun_metal', cyl(.07, .01, at=(0, -.72, .34), seg=12))
A('chrome', cyl(.035, .14, at=(0, -.24, .19), seg=10))
A('gun_steel', tube((0, -.16, .22), (0, -.05, 1.0), .016, 8)); A('rubber', tube((0, -.065, .9), (0, -.04, 1.08), .024, 8))
pe(col=True)
pb(G, 'tirestack')
for k in range(4):
    add(G, 'tire', torus(.27, .1, at=(7.4, -35.0, .1 + k * .2), seg=16, seg2=6, axis='Z')); add(G, 'gun_steel', cyl(.19, .16, at=(7.4, -35.0, .02 + k * .2), seg=14), (.004, 1))
    for j in range(5): a = j * 2 * pi / 5 + k; add(G, 'steel_grey', bx(7.4 + math.cos(a) * .13 - .015, 7.4 + math.cos(a) * .13 + .015, -35.0 + math.sin(a) * .13 - .015, -35.0 + math.sin(a) * .13 + .015, .18 + k * .2, .185 + k * .2))
pe(col=True)
# Werkstattschrank-Zeile (Bucht 2): Schubladen + Türen, Buche-Arbeitsplatte, Werkzeugwand (Schattenbrett), Hängeschränke mit Unterbauleuchte
def toolwall(A, w, z0, h):
    A('est_panel_d', bx(-w / 2, w / 2, -.02, 0, z0, z0 + h), (.006, 1))
    for xx in (-w / 2, w / 2 - .03): A('hall_alu', bx(xx, xx + .03, -.03, 0, z0, z0 + h))
    tools = []
    x = -w / 2 + .15
    for k in range(7): L = .14 + k * .025; tools.append(('wrench', x + k * .085, L))
    x2 = x + 7 * .085 + .1
    tools += [('hammer', x2, .3), ('pliers', x2 + .2, .22), ('pliers', x2 + .32, .2), ('saw', x2 + .6, .42), ('level', x2 + 1.0, .6), ('drv', x2 + 1.45, .25), ('drv', x2 + 1.53, .22), ('drv', x2 + 1.61, .2), ('drv', x2 + 1.69, .18)]
    zt = z0 + h - .08
    for kind, xx, L in tools:
        out = []
        if kind == 'wrench':
            out += [('gun_steel', bx(xx - .011, xx + .011, -.032, -.022, zt - L, zt - .03)), ('gun_steel', cyl(.024, .01, at=(xx, -.032, zt - .02), seg=8, axis='Y')), ('gun_steel', cyl(.018, .01, at=(xx, -.032, zt - L - .005), seg=8, axis='Y'))]
            sil = (xx - .03, xx + .03, zt - L - .03, zt + .01)
        elif kind == 'hammer':
            out += [('gun_wood', bx(xx - .015, xx + .015, -.035, -.022, zt - L, zt - .04)), ('gun_metal', bx(xx - .07, xx + .07, -.04, -.022, zt - .045, zt))]
            sil = (xx - .08, xx + .08, zt - L - .01, zt + .01)
        elif kind == 'pliers':
            out += [('gun_red', beam((xx - .03, -.03, zt - L), (xx, -.03, zt - .09), .02, .01, up=(0, -1, 0))), ('gun_red', beam((xx + .03, -.03, zt - L), (xx, -.03, zt - .09), .02, .01, up=(0, -1, 0))),
                    ('gun_steel', beam((xx, -.03, zt - .1), (xx, -.03, zt), .03, .012, up=(0, -1, 0)))]
            sil = (xx - .05, xx + .05, zt - L - .015, zt + .015)
        elif kind == 'saw':
            out += [('gun_steel', vpoly([(xx - .02, zt - L), (xx + .05, zt - L), (xx + .09, zt - .1), (xx - .02, zt - .1)], -.026)), ('gun_red', bx(xx - .04, xx + .04, -.036, -.022, zt - .1, zt))]
            sil = (xx - .05, xx + .1, zt - L - .01, zt + .01)
        elif kind == 'level':
            out += [('sign_y', bx(xx - L / 2, xx + L / 2, -.045, -.022, zt - .06, zt)), ('hall_leaf_b', bx(xx - .03, xx + .03, -.047, -.045, zt - .045, zt - .015))]
            sil = (xx - L / 2 - .01, xx + L / 2 + .01, zt - .07, zt + .01)
        else:
            out += [(('gun_red', 'sign_y', 'est_blue', 'gun_red')[int(xx * 100) % 4], bx(xx - .014, xx + .014, -.05, -.022, zt - .1, zt)), ('gun_steel', bx(xx - .004, xx + .004, -.034, -.026, zt - .1 - L * .6, zt - .1))]
            sil = (xx - .02, xx + .02, zt - .1 - L * .6 - .01, zt + .01)
        A('paint_w', bx(sil[0], sil[1], -.0215, -.02, sil[2], sil[3]))
        for m, b_ in out: A(m, b_)
    for k in range(3): A('steel_grey', bx(-w / 2 + 2.2 + k * .12, -w / 2 + 2.28 + k * .12, -.12, -.02, z0 + .08, z0 + .1))      # Ablagehaken
    for k in range(3): A('rubber', torus(.06, .01, at=(-w / 2 + 2.24 + k * .12, -.08, z0 + .02), seg=10, seg2=4, axis='X'))
def cabrun(A, w, nd, depth=.6, h=.88):
    A('hazard_k', bx(-w / 2 + .03, w / 2 - .03, -depth + .06, 0, 0, .1))
    A('est_panel_d', bx(-w / 2, w / 2, -depth + .02, 0, .1, h), (.01, 1))
    cw = w / nd
    for i in range(nd):
        x0 = -w / 2 + i * cw
        if i % 2 == 0:
            for j in range(4):
                z0 = .12 + j * .19
                A('est_cab_r', bx(x0 + .008, x0 + cw - .008, -depth, -depth + .02, z0, z0 + .175), (.006, 1))
                A('chrome', bx(x0 + cw * .28, x0 + cw * .72, -depth - .022, -depth, z0 + .13, z0 + .148), (.004, 1)); A('paper', bx(x0 + cw * .42, x0 + cw * .58, -depth - .003, -depth, z0 + .07, z0 + .1))
        else:
            A('est_cab_r', bx(x0 + .008, x0 + cw - .008, -depth, -depth + .02, .12, h - .015), (.006, 1))
            A('chrome', bx(x0 + cw - .08, x0 + cw - .06, -depth - .022, -depth, .5, .75), (.004, 1))
            for k in range(5): A('est_panel_d', bx(x0 + cw * .25, x0 + cw * .75, -depth - .002, -depth, .2 + k * .03, .21 + k * .03))
    A('wood', bx(-w / 2 - .01, w / 2 + .01, -depth - .03, 0, h, h + .04), (.008, 1))
def wallcab(A, w, n, z0, h=.6, depth=.35, led=True):
    A('est_panel_d', bx(-w / 2, w / 2, -depth + .02, 0, z0, z0 + h), (.01, 1))
    cw = w / n
    for i in range(n):
        x0 = -w / 2 + i * cw
        A('est_cab_r', bx(x0 + .006, x0 + cw - .006, -depth, -depth + .02, z0 + .01, z0 + h - .01), (.006, 1))
        A('chrome', bx(x0 + cw * .3, x0 + cw * .7, -depth - .02, -depth, z0 + .03, z0 + .045), (.004, 1))
    if led: A('est_led', bx(-w / 2 + .05, w / 2 - .05, -depth + .06, -depth + .09, z0 - .006, z0))
pb(G, 'cabrun')
A = LA(G, (9.55, GIYS + WI, 0), pi)
cabrun(A, 3.1, 6)
for xx, m in ((-1.2, 'est_blue'), (-1.05, 'hazard_k'), (-.92, 'sign_y')): oilbottle(A, xx, -.4, .92, m)
A('hazard_k', bx(-.5, -.15, -.45, -.2, .92, 1.1), (.015, 2)); A('sign_red', bx(-.44, -.36, -.452, -.448, 1.0, 1.06)); A('sign_y', bx(-.32, -.22, -.452, -.448, 1.0, 1.06))   # Ladegerät
A('gun_red', tube((-.3, -.3, 1.1), (-.1, -.45, .93), .008, 5)); A('hazard_k', tube((-.36, -.3, 1.1), (-.05, -.5, .93), .008, 5))
A('gun_metal', bx(.3, .7, -.45, -.2, .92, .96), (.006, 1))                             # Teileschale
for k in range(7): A('chrome', cyl(.012, .02, at=(.36 + k * .05, -.32 + (k % 2) * .05, .96), seg=6))
A('hazard_k', bx(.9, 1.25, -.4, -.22, .92, 1.12), (.02, 2)); A('chrome', cyl(.05, .01, at=(1.0, -.405, 1.02), seg=12, axis='Y')); A('hazard_k', tube((.95, -.31, 1.12), (1.2, -.31, 1.12), .008, 5))   # Radio
A('chrome', tube((1.25, -.25, 1.12), (1.32, -.25, 1.4), .003, 4))
pe(col=True)
pb(G, 'toolwall'); toolwall(LA(G, (9.55, GIYS + WI, 0), pi), 2.9, 1.03, .66); pe()
pb(G, 'wallcab_1'); wallcab(LA(G, (9.55, GIYS + WI, 0), pi), 3.1, 5, 1.78, h=.62); pe(col=True)
pb(G, 'wallcab_2'); wallcab(LA(G, ((WBX0 + WBX1) / 2, GIYS + WI, 0), pi), 2.4, 4, 2.2, h=.55, led=False); pe(col=True)
pb(G, 'rack_g')
def fill_g(A, i, z):
    if i == 0: jerrycan(A, -.2, -.25, z, 'gun_red'); jerrycan(A, .2, -.25, z, 'hall_drum_g', .05)
    elif i == 1:
        for k, m in enumerate(('est_blue', 'est_blue', 'hazard_k', 'sign_y', 'est_blue')): oilbottle(A, -.3 + k * .14, -.25, z, m)
    elif i == 2: carton(A, -.15, -.25, z, .4, .38, .3); spraycan(A, .2, -.3, z, 'gun_red'); spraycan(A, .28, -.25, z, 'sign_y'); spraycan(A, .2, -.18, z, 'paint_w')
    elif i == 3: bucket(A, -.18, -.25, z); storebin(A, .2, -.25, z, .3, .36, .2, 'sign_y')
rack(LA(G, (11.67, GIYS + WI, 0), pi), .8, .5, (.15, .7, 1.2, 1.7), fill_g)
pe(col=True)
pb(G, 'drum_g'); drum(15.17, -35.07, 'hall_drum_b', G); pe(col=True)
pb(G, 'calendar')
A = LA(G, (5.95, GIYS + WI, 0), pi)
A('paper', bx(-.28, .28, -.004, 0, 1.35, 2.0)); A('hall_leaf_b', bx(-.26, .26, -.006, -.004, 1.72, 1.97))
A('est_art_sky', vpoly([(-.26, 1.82), (.26, 1.82), (.26, 1.97), (-.26, 1.97)], -.007)); A('gun_red', vpoly([(-.15, 1.76), (.1, 1.76), (.06, 1.82), (-.08, 1.83)], -.008))
for r in range(5):
    for c_ in range(7): A('hazard_k' if (r * 7 + c_) % 9 else 'sign_red', bx(-.24 + c_ * .07, -.2 + c_ * .07, -.006, -.004, 1.4 + r * .06, 1.44 + r * .06))
A('steel_grey', cyl(.006, .01, at=(0, -.01, 1.99), seg=6, axis='Y'))
pe()
# Torknöpfe (Frontwand innen, auf den Pfeilern neben jedem Tor)
for i, x in enumerate((3.93, 7.63, 11.57)):
    pb(G, f'doorbtn_{i}')
    A = LA(G, (x, GIYN - WI, 0), 0)
    A('est_panel', bx(-.08, .08, -.045, 0, 1.2, 1.44), (.008, 1)); A('sign_y', bx(-.07, .07, -.047, -.045, 1.38, 1.42))
    for k, (zz, m) in enumerate(((1.33, 'est_ball_g'), (1.28, 'hazard_k'), (1.23, 'sign_red'))): A(m, cyl(.016, .012, at=(0, -.057, zz), seg=10, axis='Y'))
    ltext(A, str(i + 1), .03, 0, 1.4, 'hazard_k', d=-.048)
    add(G, 'est_panel_d', tube((x, GIYN - WI - .02, 1.44), (x, GIYN - WI - .02, 2.36), .009, 6))
    pe(col=True)
# Bodenabläufe zwischen den Buchten (Gussrost mit Schlitzen)
for x in ((GBAY[0] + GBAY[1]) / 2, (GBAY[1] + GBAY[2]) / 2):
    add(G, 'gun_metal', bx(x - .16, x + .16, -31.16, -30.84, .02, .026), (.004, 1))
    for k in range(7): add(G, 'hazard_k', fquad(x - .12, x + .12, -31.09 + k * .03 - .006, -31.09 + k * .03 + .006, .0265))
    blob(G, 'hall_oil', x + .1, -30.8, .25, .021, 950 + int(x), sy=.6)
# Decke: Laufschienen, Torsionsfedern, Antriebe mit Führungsschiene, Leerrohre; offenes Torblatt liegt bei z ≈ 2,38…2,46 zwischen den Schienen
YW = GIYN - WI; YE = -29.85
for i, (a, b, *_) in enumerate(DOORS_G):
    c = GBAY[i]
    for s, xo in ((-1, a), (1, b)):
        xa, xb = sorted((xo + s * .02, xo + s * .07)); xm = (xa + xb) / 2; pb(G, f'gdoor_track_{i}{"lr"[s > 0]}')
        add(G, 'steel_grey', bx(xa, xb, YW - .05, YW, .03, 2.105), (.004, 1))
        for zz in (.4, 1.0, 1.6, 2.0): add(G, 'gun_metal', cyl(.008, .006, at=(xm, YW - .056, zz), seg=6, axis='Y'))
        pts = [(YW - .025 - .3 * (1 - math.cos(t)), 2.105 + .3 * math.sin(t)) for t in [k * pi / 12 for k in range(7)]]
        for (y0, z0), (y1, z1) in zip(pts, pts[1:]): add(G, 'steel_grey', beam((xm, y0 + .004, z0 - .004), (xm, y1 - .004, z1 + .004), .05, .05, up=(1, 0, 0)))
        add(G, 'steel_grey', bx(xa, xb, YE, YW - .32, 2.38, 2.43), (.004, 1))
        add(G, 'rubber', bx(xa, xb, YE - .03, YE, 2.38, 2.43))
        for yh in (YE + .12, -28.5):
            add(G, 'gun_metal', bx(xm - .02, xm + .02, yh - .02, yh + .02, 2.43, GH - .01))
            add(G, 'gun_metal', beam((xm, yh, 2.95), (xm, yh + .45, GH - .02), .03, .006, up=(1, 0, 0)))
        pe()
    pb(G, f'gdoor_rig_{i}')
    add(G, 'steel_grey', tube((a - .16, YW - .09, 2.78), (b + .16, YW - .09, 2.78), .02, 8))                  # Federwelle
    for x in (a - .16, c, b + .16): add(G, 'gun_metal', bx(x - .035, x + .035, YW - .12, YW, 2.7, 2.86), (.004, 1))
    for x0_ in (c - .72, c + .1):
        for k in range(12): add(G, 'est_black', torus(.042, .008, at=(x0_ + .02 + k * .05, YW - .09, 2.78), seg=10, seg2=4, axis='X'))
        add(G, 'gun_red', cyl(.05, .04, at=(x0_ - .02, YW - .09, 2.78), seg=10, axis='X'))
    for x in (a - .11, b + .05): add(G, 'hall_alu', cyl(.07, .05, at=(x, YW - .09, 2.78), seg=12, axis='X'), (.004, 1))
    add(G, 'steel_grey', bx(c - .03, c + .03, YE + .05, YW, 2.56, 2.62), (.004, 1)); add(G, 'hazard_k', bx(c - .008, c + .008, YE + .05, YW, 2.555, 2.56))
    add(G, 'gun_metal', bx(c - .07, c + .07, YW - .03, YW, 2.5, 2.66), (.004, 1))
    add(G, 'hazard_k', bx(c - .05, c + .05, -27.75, -27.55, 2.5, 2.555), (.006, 1))
    add(G, 'est_panel', bx(c - .18, c + .18, -30.2, YE + .05, 2.48, 2.74), (.02, 2))
    add(G, 'est_led', bx(c - .1, c + .1, -30.12, -29.88, 2.474, 2.48)); add(G, 'est_panel_d', bx(c - .185, c + .185, -30.205, -29.795, 2.6, 2.615))
    for sx in (-.15, .15): add(G, 'steel_grey', bx(c + sx - .015, c + sx + .015, -30.02, -29.98, 2.74, GH - .01))
    add(G, 'steel_grey', bx(c - .17, c + .17, -30.02, -29.98, GH - .04, GH - .01))
    add(G, 'steel_grey', bx(c - .015, c + .015, -28.91, -28.89, 2.62, GH - .01)); add(G, 'steel_grey', bx(c - .1, c + .1, -28.92, -28.88, 2.62, 2.64))
    conduit([(c + .1, -30.42, GH - .03), (c + .1, -30.42, 2.65), (c + .1, -30.2, 2.65)])
    pe()
# Lichtkuppeln: Schacht (innen hell), Aufsetzkranz, Alu-Rahmen, Kuppel (doppelseitig)
for i, (x0, x1, y0, y1) in enumerate(GSKY):
    for b_ in (bx(x0, x1, y0, y0 + .02, GH - .01, GH + .52), bx(x0, x1, y1 - .02, y1, GH - .01, GH + .52), bx(x0, x0 + .02, y0 + .02, y1 - .02, GH - .01, GH + .52), bx(x1 - .02, x1, y0 + .02, y1 - .02, GH - .01, GH + .52)):
        add(G, 'est_panel', b_)
    for b_ in (bx(x0 - .12, x1 + .12, y0 - .12, y0, GH + .22, GH + .52), bx(x0 - .12, x1 + .12, y1, y1 + .12, GH + .22, GH + .52), bx(x0 - .12, x0, y0, y1, GH + .22, GH + .52), bx(x1, x1 + .12, y0, y1, GH + .22, GH + .52)):
        add(G, 'est_panel_d', b_, (.01, 1))
    for b_ in (bx(x0 - .14, x1 + .14, y0 - .14, y0 + .02, GH + .52, GH + .56), bx(x0 - .14, x1 + .14, y1 - .02, y1 + .14, GH + .52, GH + .56), bx(x0 - .14, x0 + .02, y0 + .02, y1 - .02, GH + .52, GH + .56), bx(x1 - .02, x1 + .14, y0 + .02, y1 - .02, GH + .52, GH + .56)):
        add(G, 'hall_alu', b_, (.006, 1))
    dm = bmesh.new(); n_ = 8; vv = []
    for j in range(n_ + 1):
        row_ = []
        for k in range(n_ + 1):
            u, v = -1 + 2 * k / n_, -1 + 2 * j / n_
            row_.append(dm.verts.new((x0 + .01 + (x1 - x0 - .02) * (u + 1) / 2, y0 + .01 + (y1 - y0 - .02) * (v + 1) / 2, GH + .56 + .26 * math.cos(pi / 2 * u) * math.cos(pi / 2 * v))))
        vv.append(row_)
    for j in range(n_):
        for k in range(n_): dm.faces.new((vv[j][k], vv[j][k + 1], vv[j + 1][k + 1], vv[j + 1][k]))
    bmesh.ops.recalc_face_normals(dm, faces=dm.faces)
    if sum(f.normal.z for f in dm.faces) < 0: bmesh.ops.reverse_faces(dm, faces=dm.faces)
    dm2 = dm.copy(); bmesh.ops.reverse_faces(dm2, faces=dm2.faces); add(G, 'glass', dm); add(G, 'glass', dm2)
    scol(G, f'skylight_{i}', x0 - .14, x1 + .14, y0 - .14, y1 + .14, GH + .22, GH + .84)
# Kollision Gebäude: Front als Stücke zwischen den Toren, Sturz je Tor, Seiten zwischen Front und Rückwand, Dachplatte innen (nichts überlappt)
xs_ = [GX0] + [v for a, b, *_ in DOORS_G for v in (a, b)] + [GX1]
for k in range(0, len(xs_), 2): scol(G, f'gfront_{k}', xs_[k], xs_[k + 1], GYN - WT, GYN, 0, GH + .5)
for i, (a, b, *_) in enumerate(DOORS_G): scol(G, f'glintel_{i}', a, b, GYN - WT, GYN, GDH, GH + .5)
scol(G, 'gback', GX0, GX1, GYS, GYS + WT, 0, GH + .5)
scol(G, 'gwest', GX0, GX0 + WT, GYS + WT, GYN - WT, 0, GH + .5); scol(G, 'geast', GX1 - WT, GX1, GYS + WT, GYN - WT, 0, GH + .5)
scol(G, 'groof', GX0 + WT, GX1 - WT, GYS + WT, GYN - WT, GH, GH + .22)
# Schwingtore (Teile gdoor_0..2): 5 Paneele mit Sicken, Fensterband, Griff, Gummilippe; Drehpunkt oben innen, Achse x, offen −90°
for i, (a, b, z0, z1) in enumerate(DOORS_G):
    yd = GYN - .16; items = []
    for k in range(5):
        zz0, zz1 = .02 + k * .476, .02 + (k + 1) * .476 - .012
        items.append(('est_gdoor', bx(a + .02, b - .02, yd - .02, yd + .02, zz0, zz1), (.006, 1)))
        if k == 3:
            for j in range(4):
                xw = a + .25 + j * (b - a - .5) / 4; items.append(('glass', bx(xw + .05, xw + (b - a - .5) / 4 - .05, yd + .02, yd + .025, zz0 + .12, zz1 - .12)))
                items.append(('est_black', bx(xw + .02, xw + (b - a - .5) / 4 - .02, yd + .018, yd + .022, zz0 + .09, zz1 - .09)))
        else:
            for j in (.33, .66): items.append(('est_gdoor', bx(a + .06, b - .06, yd + .02, yd + .026, zz0 + (zz1 - zz0) * j - .012, zz0 + (zz1 - zz0) * j + .012)))
    items += [('est_black', bx((a + b) / 2 - .2, (a + b) / 2 + .2, yd + .02, yd + .06, .95, .99), (.004, 1)), ('rubber', bx(a + .02, b - .02, yd - .025, yd + .025, 0, .03))]
    P(G, f'gdoor_{i}', items, ((a + b) / 2, yd, GDH + .02), {'part': f'gdoor_{i}', 'axis': 'x', 'open': -pi / 2, 'kind': 'garage_door'},
      cols=[(a, b, yd - .04, yd + .04, 0, GDH)])

# ================================================================ WACHHAUS (Hof, neben der Einfahrt)
log('Wachhaus')
G = 'guard'
add(G, 'concrete_d', bx(BX0 - .15, BX1 + .15, BY0 - .15, BY1 + .15, 0, .15), (.02, 2))
DY0, DY1 = 10.15, 11.05                                                          # Tür Westseite
for x, y in ((BX0, BY0), (BX1, BY0), (BX0, BY1), (BX1, BY1)): add(G, 'est_black', bx(x - .06, x + .06, y - .06, y + .06, .15, BH), (.006, 1))
def bwall(axis, fixed, u0, u1, sgn, door=None):
    def B(a, b, d0, d1, c0, c1):
        f0, f1 = sorted((fixed + sgn * d0, fixed + sgn * d1)); return bx(a, b, f0, f1, c0, c1) if axis == 'x' else bx(f0, f1, a, b, c0, c1)
    if door:
        add(G, 'est_booth', B(u0 + .06, door[0], -.06, .02, .15, 2.2), (.006, 1)); add(G, 'est_booth', B(door[1], u1 - .06, -.06, .02, .15, 2.2), (.006, 1))
        add(G, 'est_booth', B(door[0], door[1], -.06, .02, 2.05, 2.2), (.006, 1))
    else:
        add(G, 'est_booth', B(u0 + .06, u1 - .06, -.06, .02, .15, 1.0), (.006, 1))
        window(G, axis, fixed, sgn, u0 + .06, u1 - .06, 1.0, 2.15, mull=2)
    add(G, 'est_blue', B(u0 - .06, u1 + .06, -.06, .04, 2.2, 2.45), (.006, 1))
bwall('x', BY0, BX0, BX1, -1); bwall('x', BY1, BX0, BX1, 1); bwall('y', BX1, BY0, BY1, 1); bwall('y', BX0, BY0, BY1, -1, door=(DY0, DY1))
add(G, 'est_booth', bx(BX0 - .35, BX1 + .35, BY0 - .35, BY1 + .35, BH - .25, BH), (.02, 2))
add(G, 'est_black', bx(BX0 - .36, BX1 + .36, BY0 - .36, BY1 + .36, BH - .27, BH - .25))
for k, (x, y) in enumerate(((BX0 - .2, (BY0 + BY1) / 2), ((BX0 + BX1) / 2, BY0 - .2), (BX1 + .2, (BY0 + BY1) / 2))):
    add(G, 'est_led', cyl(.05, .005, at=(x, y, BH - .275), seg=10))
LIGHTS.append((G, 'light_guard_out', ((BX0 + BX1) / 2, BY0 - .4, BH - .4), '#f2f6ff', 120, 'point', None))
for face, M4 in (('S', Matrix.Translation(((BX0 + BX1) / 2, BY0 - .065, 2.325)) @ TXT_FRONT), ('E', Matrix.Translation((BX1 + .065, (BY0 + BY1) / 2, 2.325)) @ Matrix.Rotation(pi / 2, 4, 'Z') @ TXT_FRONT)):
    t = text_bm('SECURITY', .15, 2.0); t.transform(M4); add(G, 'paint_w', t)
# Tür (geschlossen, Fenster), Klinke
add(G, 'est_booth', bx(BX0 - .05, BX0 - .01, DY0, DY1, .16, 2.04), (.006, 1)); add(G, 'glass', bx(BX0 - .06, BX0 - .05, DY0 + .15, DY1 - .15, 1.2, 1.9))
add(G, 'est_black', bx(BX0 - .1, BX0 - .05, DY1 - .14, DY1 - .1, 1.0, 1.04))
# Dach: Klimagerät, Kamera, Rundumleuchte, Antenne
add(G, 'paint_w', bx(BX1 - .9, BX1 - .2, BY1 - .8, BY1 - .3, BH, BH + .45), (.02, 2)); add(G, 'frame_dark', cyl(.17, .01, at=(BX1 - .55, BY1 - .55, BH + .45), seg=12))
add(G, 'hall_lamp', cyl(.09, .04, at=(BX0 + .3, BY0 + .3, BH), seg=10)); add(G, 'hazard_y', dome(.08, at=(BX0 + .3, BY0 + .3, BH + .04), seg=10, rings=3, h=.12))
add(G, 'gun_steel', cyl(.008, 1.4, at=(BX0 + .25, BY1 - .25, BH), seg=5, r2=.003))
M4 = Matrix.Translation((BX1 + .2, BY0 - .2, BH - .1)) @ Matrix.Rotation(-pi * .25, 4, 'Z')
for m, b in (('paint_w', bx(-.05, .05, -.05, .05, -.15, .05)), ('paint_w', bx(-.06, .06, -.36, -.06, -.05, .07)), ('hazard_k', cyl(.04, .02, at=(0, -.37, .01), seg=10, axis='Y')), ('lens', cyl(.025, .012, at=(0, -.385, .01), seg=8, axis='Y'))):
    b.transform(M4); add(G, m, b)
LIGHTS.append((G, 'light_guard_beacon', (BX0 + .3, BY0 + .3, BH + .1), '#ffb030', 40, 'point', None))
# Innen: Pult unter dem Südfenster mit 3 Monitoren, Tastatur, Funkgerät, Tasse, Dienstbuch; Stuhl; Schlüsselkasten
add(G, 'est_epoxy', bx(BX0 + .02, BX1 - .02, BY0 + .02, BY1 - .02, .15, .17))
add(G, 'est_walnut', bx(BX0 + .1, BX1 - .1, BY0 + .06, BY0 + .62, .9, .94), (.008, 1)); add(G, 'gun_metal', bx(BX0 + .12, BX0 + .6, BY0 + .08, BY0 + .6, .17, .9), (.008, 1))
for k in range(3):
    x = BX0 + .6 + k * .6
    add(G, 'frame_dark', bx(x - .26, x + .26, BY0 + .2, BY0 + .24, 1.04, 1.36), (.005, 1)); add(G, 'screen', bx(x - .24, x + .24, BY0 + .243, BY0 + .245, 1.06, 1.34))
    add(G, 'frame_dark', bx(x - .03, x + .03, BY0 + .18, BY0 + .22, .94, 1.04)); add(G, 'frame_dark', bx(x - .1, x + .1, BY0 + .14, BY0 + .26, .94, .955))
add(G, 'frame_dark', bx(BX0 + .9, BX0 + 1.4, BY0 + .36, BY0 + .5, .94, .96)); add(G, 'paint_w', bx(BX0 + 1.6, BX0 + 1.9, BY0 + .36, BY0 + .56, .94, .96))
add(G, 'hazard_k', bx(BX1 - .45, BX1 - .35, BY0 + .3, BY0 + .36, .94, 1.14), (.006, 1)); add(G, 'hazard_k', cyl(.005, .12, at=(BX1 - .37, BY0 + .33, 1.14), seg=5))
add(G, 'paint_w', cyl(.04, .1, at=(BX1 - .7, BY0 + .45, .94), seg=10))
cx_, cy_ = (BX0 + BX1) / 2 + .1, BY0 + 1.05
add(G, 'rubber', cyl(.26, .06, at=(cx_, cy_, .5), seg=12), (.01, 1)); add(G, 'rubber', bx(cx_ - .22, cx_ + .22, cy_ + .18, cy_ + .24, .55, 1.05), (.02, 2))
add(G, 'gun_steel', cyl(.025, .32, at=(cx_, cy_, .18), seg=6))
for k in range(5): a = k * 2 * pi / 5; add(G, 'gun_metal', beam((cx_, cy_, .2), (cx_ + math.cos(a) * .3, cy_ + math.sin(a) * .3, .18), .04, .03))
add(G, 'steel_grey', bx(BX1 - .08, BX1 - .04, BY1 - .9, BY1 - .4, 1.4, 1.9), (.006, 1))
scol(G, 'booth', BX0 - .15, BX1 + .15, BY0 - .15, BY1 + .15, 0, BH)
for k, (x, y) in enumerate(((BX0 - .45, BY0 - .45), (BX1 + .45, BY0 - .45))):
    add(G, 'hazard_y', cyl(.1, .95, at=(x, y, 0), seg=10), (.01, 1));
    for z in (.2, .65): add(G, 'hazard_k', cyl(.102, .08, at=(x, y, z), seg=10))
    scol(G, f'bollard_g{k}', x - .1, x + .1, y - .1, y + .1, 0, .95)
# Ergänzungen: Fallrohr, Fußmatte, Besucherschild, Wandleuchte über der Tür, Abfallbehälter
pb(G, 'guard_pipe')
add(G, 'gun_steel', cyl(.04, BH - .2, at=(BX1 + .1, BY1 + .1, .15), seg=8)); add(G, 'gun_steel', tube((BX1 + .1, BY1 + .1, .2), (BX1 + .26, BY1 + .26, .16), .04, 8))
for z in (.8, 1.6): add(G, 'gun_steel', cyl(.046, .03, at=(BX1 + .1, BY1 + .1, z), seg=8))
add(G, 'gun_steel', bx(BX1 + .02, BX1 + .18, BY1 + .02, BY1 + .18, BH - .3, BH - .22))
pe()
add(G, 'rubber', bx(BX0 - .75, BX0 - .16, DY0 + .05, DY1 - .05, .0, .02)); add(G, 'hazard_y', bx(BX0 - .7, BX0 - .21, DY0 + .1, DY0 + .14, .02, .022))
pb(G, 'guard_sign')
add(G, 'paint_w', bx(BX0 - .08, BX0 - .065, BY0 + .12, BY0 + .72, 1.25, 1.65), (.004, 1)); add(G, 'est_blue', bx(BX0 - .082, BX0 - .08, BY0 + .14, BY0 + .7, 1.52, 1.62))
for body, z, sz, m in (('VISITORS', 1.57, .055, 'paint_w'), ('REPORT HERE', 1.43, .05, 'est_blue'), ('ID REQUIRED', 1.32, .035, 'hazard_k')):
    t = text_bm(body, sz, .5); t.transform(Matrix.Translation((BX0 - .083, BY0 + .42, z)) @ Matrix.Rotation(-pi / 2, 4, 'Z') @ TXT_FRONT); add(G, m, t)
pe()
add(G, 'est_black', bx(BX0 - .14, BX0 - .06, (DY0 + DY1) / 2 - .1, (DY0 + DY1) / 2 + .1, 2.22, 2.3), (.006, 1)); add(G, 'est_led', bx(BX0 - .13, BX0 - .07, (DY0 + DY1) / 2 - .08, (DY0 + DY1) / 2 + .08, 2.215, 2.22))
LIGHTS.append((G, 'light_guard_door', (BX0 - .3, (DY0 + DY1) / 2, 2.1), '#f2f6ff', 30, 'point', None))
pb(G, 'guard_bin')
GBX, GBY = BX0 - .45, BY1 + .45
add(G, 'gun_steel', cyl(.2, .75, at=(GBX, GBY, 0), seg=14), (.008, 1)); add(G, 'est_black', cyl(.21, .06, at=(GBX, GBY, .75), seg=14), (.006, 1)); add(G, 'est_black', dome(.21, at=(GBX, GBY, .81), seg=14, rings=3, h=.1))
for k in range(8): a = k * pi / 4; add(G, 'est_black', bx(GBX + math.cos(a) * .2 - .01, GBX + math.cos(a) * .2 + .01, GBY + math.sin(a) * .2 - .01, GBY + math.sin(a) * .2 + .01, .05, .72))
add(G, 'hazard_k', bx(GBX - .08, GBX + .08, GBY - .205, GBY - .2, .4, .6))
pe(col=True)
MARKS.append((G, 'spot_guard_post', (BX0 - .7, (BY0 + BY1) / 2, 0), -pi / 2, {}))

# ================================================================ LOUNGE: Rohbau, Fassade
log('Lounge außen')
G = 'lounge'
NH = [(a, b, LWZ0, LWZ1) for a, b in LWIN] + [(LDX0, LDX1, 0, LDH)]
EW = (-27.7, -25.3)                                                              # Fenster Ostwand (y)
wall_run(G, 'est_clinker', 'x', LGYN - WT, LGYN, LGX0, LGX1, 0, LGH, NH)
wall_run(G, 'est_clinker', 'x', LGYS, LGYS + WT, LGX0, LGX1, 0, LGH)
wall_run(G, 'est_clinker', 'y', LGX0, LGX0 + WT, LGYS + WT, LGYN - WT, 0, LGH)
wall_run(G, 'est_clinker', 'y', LGX1 - WT, LGX1, LGYS + WT, LGYN - WT, 0, LGH, [(EW[0], EW[1], LWZ0, LWZ1)])
rl = random.Random(31)
# Relief nur auf freier Wand: nicht vor Fenstern, Tür, Zedernpaneel, Sturz/Schriftzug, Vordach, Leuchten, Fallrohren, Leiter, Briefkasten …
FACE_N = [(a - .12, b + .12, LWZ0 - .1, LWZ1 + .1) for a, b in LWIN] + [(LDX0 - .15, LDX1 + .15, 0, LDH + .15), (-28.35, -26.2, .35, 3.15),
          (-29.45, -20.95, 3.15, 3.9), (-27.05, -23.35, 2.9, 3.9)] + [(x - .12, x + .12, 1.75, 2.35) for x in (LDX0 - .45, LDX1 + .45, -35.15, -15.25)] + \
         [(-35.9, -35.55, 0, LGH), (-14.85, -14.5, 0, LGH), (-23.6, -23.1, .75, 1.4), (-26.55, -26.3, 1.1, 1.6), (-28.3, -27.6, 1.4, 1.85), (-35.45, -35.15, 3.35, 3.8), (-15.25, -14.95, 3.35, 3.8)]
FACE_E = [(EW[0] - .12, EW[1] + .12, LWZ0 - .1, LWZ1 + .1), (-35.7, -33.7, 0, LGH), (-29.9, -27.3, 0, 1.0), (-25.0, -24.2, 0, LGH)]
brick_relief(G, 'x', LGYN, 1, LGX0, LGX1, .45, LGH - .2, rl, 110, ('est_clinker_l', 'est_clinker_l', 'est_clinker'), FACE_N)
brick_relief(G, 'y', LGX1, 1, LGYS, LGYN, .45, LGH - .2, rl, 60, ('est_clinker_l', 'est_clinker_l', 'est_clinker'), FACE_E)
for (a, b, c, d) in ((LGX0 - .02, LGX1 + .02, LGYN - .02, LGYN + .02), (LGX1 - .02, LGX1 + .02, LGYS, LGYN)):
    add(G, 'est_granite', bx(a, b, c, d, 0, .35))
add(G, 'roof', bx(LGX0, LGX1, LGYS, LGYN, LGH, LGH + .22))
for a, b, c, d in ((LGX0, LGX1, LGYN - .25, LGYN), (LGX0, LGX1, LGYS, LGYS + .25), (LGX0, LGX0 + .25, LGYS, LGYN), (LGX1 - .25, LGX1, LGYS, LGYN)):
    add(G, 'est_clinker', bx(a, b, c, d, LGH + .22, LGH + .6))
for a, b, c, d in ((LGX0 - .04, LGX1 + .04, LGYN - .29, LGYN + .04), (LGX0 - .04, LGX1 + .04, LGYS - .04, LGYS + .29), (LGX0 - .04, LGX0 + .29, LGYS, LGYN), (LGX1 - .29, LGX1 + .04, LGYS, LGYN)):
    add(G, 'est_black', bx(a, b, c, d, LGH + .6, LGH + .66), (.008, 1))
for a, b in LWIN: window(G, 'x', LGYN, 1, a, b, LWZ0, LWZ1, mull=2, lit=False)
window(G, 'y', LGX1, 1, EW[0], EW[1], LWZ0, LWZ1, mull=2)
# Stahlsturz + Fries mit Schriftzug über dem Eingang, Vordach (Stahl, Glas, Zugstangen), Wandleuchten, Granitstufe, Fußmatte
add(G, 'est_black', bx(-29.4, -21.0, LGYN, LGYN + .08, 3.2, 3.85), (.01, 1))
t = text_bm('CALIBER CLUB', .34, 7.6); t.transform(Matrix.Translation((-25.2, LGYN + .095, 3.38)) @ Matrix.Rotation(pi, 4, 'Z') @ TXT_FRONT); add(G, 'est_brass', t)
add(G, 'est_neon_g', bx(-29.3, -21.1, LGYN + .081, LGYN + .085, 3.22, 3.25))
for k in range(2):
    sgn = -1 if k == 0 else 1; x = -25.2 + sgn * 1.75
    add(G, 'est_black', tube((x, LGYN, 3.0), (x, LGYN + 1.75, 3.05), .045, 8)); add(G, 'gun_steel', tube((x, LGYN + 1.7, 3.08), (x, LGYN, 3.75), .012, 6))
add(G, 'est_black', bx(-27.0, -23.4, LGYN, LGYN + 1.85, 2.98, 3.1), (.008, 1)); add(G, 'glass', bx(-26.95, -23.45, LGYN + .05, LGYN + 1.8, 3.1, 3.115))
for x in (-26.4, -25.2, -24.0): add(G, 'est_led', cyl(.05, .005, at=(x, LGYN + .9, 2.975), seg=10))
LIGHTS.append((G, 'light_lounge_door', (-25.2, LGYN + .9, 2.8), '#ffd49a', 120, 'point', None))
for k, x in enumerate((LDX0 - .45, LDX1 + .45, -35.15, -15.25)):
    add(G, 'est_brass', bx(x - .07, x + .07, LGYN, LGYN + .07, 1.8, 2.25), (.006, 1)); add(G, 'est_led', cyl(.055, .3, at=(x, LGYN + .13, 1.85), seg=10, r2=.065))
    add(G, 'est_brass', cyl(.06, .03, at=(x, LGYN + .13, 2.15), seg=10))
    LIGHTS.append((G, f'light_lounge_wall_{k}', (x, LGYN + .35, 2.0), '#ffd49a', 50, 'point', None))
add(G, 'est_granite', bx(LDX0 - .4, LDX1 + .4, LGYN, LGYN + .7, -.01, .035), (.01, 1))
add(G, 'rubber', bx(LDX0 + .05, LDX1 - .05, LGYN + .1, LGYN + .6, .035, .045)); t = text_bm('C · C', .16, 1.2); t.transform(Matrix.Translation((-25.2, LGYN + .35, .046))); add(G, 'est_brass', t)
add(G, 'est_black', bx(LDX0 - .1, LDX0, LGYN - .12, LGYN + .02, 0, LDH + .1), (.006, 1)); add(G, 'est_black', bx(LDX1, LDX1 + .1, LGYN - .12, LGYN + .02, 0, LDH + .1), (.006, 1))
add(G, 'est_black', bx(LDX0 - .1, LDX1 + .1, LGYN - .12, LGYN + .02, LDH, LDH + .1), (.006, 1))
# Zedernholz-Paneel neben dem Eingang (zwischen Fenster 2 und Tür)
for k in range(int((LDX0 - .4 - LWIN[1][1] - .3) / .08)):
    x = LWIN[1][1] + .3 + k * .08; add(G, 'est_cedar', bx(x, x + .05, LGYN, LGYN + .05, .4, 3.1), (.004, 1))
# --- Dach: Kiesschüttung mit Plattenweg, Klimageräte mit Kältemittelleitungen auf Kabeltrasse, Lüfter, Dachluke mit Ausstiegshilfe, Blitzschutz
RZ = LGH + .22                                                                   # Dachfläche
RX0_, RX1_, RY0_, RY1_ = LGX0 + .25, LGX1 - .25, LGYS + .25, LGYN - .25
add(G, 'est_gravel', fquad(RX0_, RX1_, RY0_, RY1_, RZ + .003))
rg = random.Random(77)
for k in range(650):
    x, y = rg.uniform(RX0_ + .05, RX1_ - .05), rg.uniform(RY0_ + .05, RY1_ - .05)
    add(G, rg.choice(('est_gravel', 'est_gravel_d', 'concrete_d', 'est_gravel_d')), ico(rg.uniform(.025, .05), (x, y, RZ + .004), 1, 2000 + k, .35, .45))
for x in [RX0_ + .4 + k * .62 for k in range(int((RX1_ - RX0_ - .8) / .62) + 1)]:                       # Plattenweg Luke → Geräte
    add(G, 'concrete_d', bx(x - .28, x + .28, -30.5, -29.94, RZ, RZ + .045), (.008, 1))
for y in (-33.0, -32.4, -31.8, -31.2):
    add(G, 'concrete_d', bx(-33.88, -33.32, y - .28, y + .28, RZ, RZ + .045), (.008, 1))
def ac_unit(x, y, name):
    """Verflüssiger: Gehäuse auf Gummischienen, Lüftergitter oben, Lamellen, Serviceklappe, Anschlussstutzen (Süd)."""
    pb(G, name)
    for sx in (-.45, .45): add(G, 'rubber', bx(x + sx - .06, x + sx + .06, y - .55, y + .55, RZ, RZ + .1), (.01, 1))
    add(G, 'paint_w', bx(x - .6, x + .6, y - .5, y + .5, RZ + .1, RZ + .78), (.02, 2))
    add(G, 'frame_dark', cyl(.36, .015, at=(x, y, RZ + .78), seg=20))
    for r in (.12, .22, .32): add(G, 'hall_alu', torus(r, .008, at=(x, y, RZ + .8), seg=20, seg2=4, axis='Z'))
    for a in (0, pi / 2): add(G, 'hall_alu', beam((x - .35 * math.cos(a), y - .35 * math.sin(a), RZ + .8), (x + .35 * math.cos(a), y + .35 * math.sin(a), RZ + .8), .02, .012))
    add(G, 'hall_alu', cyl(.06, .03, at=(x, y, RZ + .79), seg=10))
    for k in range(10): add(G, 'steel_grey', bx(x - .55, x + .55, y + .5, y + .51, RZ + .16 + k * .055, RZ + .19 + k * .055))
    add(G, 'steel_grey', bx(x + .25, x + .55, y - .51, y - .5, RZ + .2, RZ + .6), (.003, 1)); ltext(LA(G, (x, y - .51, 0)), 'R32', .04, .4, RZ + .65, 'frame_dark')
    for dx, r in ((.35, .03), (.45, .02)): add(G, 'chrome', cyl(r, .06, at=(x + dx, y - .5 - .06, RZ + .3), seg=8, axis='Y'))
    pe(col=True)
ACU = [(-31.0, -31.75), (-20.0, -31.75)]
for k, (x, y) in enumerate(ACU): ac_unit(x, y, f'ac_{k}')
TRY = -30.85                                                                     # Kabeltrasse (Gitterrinne auf Dachständern) zwischen den Geräten
for x in [-30.2 + k * 1.15 for k in range(9)]: add(G, 'rubber', bx(x - .1, x + .1, TRY - .15, TRY + .15, RZ, RZ + .08), (.01, 1))
for sy in (-.1, .1): add(G, 'steel_grey', bx(-30.3, -20.7, TRY + sy - .005, TRY + sy + .005, RZ + .08, RZ + .14))
x = -30.25
while x < -20.7: add(G, 'steel_grey', bx(x - .004, x + .004, TRY - .1, TRY + .1, RZ + .08, RZ + .086)); x += .15
for x0_, x1_ in ((-30.3, -25.7), (-25.3, -20.7)):
    add(G, 'rubber', tube((x0_, TRY - .03, RZ + .115), (x1_, TRY - .03, RZ + .115), .026, 8)); add(G, 'est_copper', tube((x0_, TRY + .04, RZ + .1), (x1_, TRY + .04, RZ + .1), .009, 6))
for (x, y), sgn in zip(ACU, (1, -1)):
    for dx, r, m in ((.35, .028, 'rubber'), (.45, .012, 'est_copper')):
        p0 = Vector((x + dx, y - .62, RZ + .3)); p1 = Vector((x + dx, TRY - .25, RZ + .3)); p2 = Vector((x + dx, TRY - .25, RZ + .12)); p3 = Vector((-30.3 if sgn > 0 else -20.7, TRY - .25 if m == 'rubber' else TRY + .04, RZ + .12))
        for a_, b_ in ((p0, p1), (p1, p2)): add(G, m, tube(a_, b_, r, 8 if r > .02 else 6))
    add(G, 'rubber', tube((x + .35, TRY - .25, RZ + .12), ((-30.3 if sgn > 0 else -20.7), TRY - .03, RZ + .115), .026, 8))
    add(G, 'est_copper', tube((x + .45, TRY - .25, RZ + .12), ((-30.3 if sgn > 0 else -20.7), TRY + .04, RZ + .1), .009, 6))
pb(G, 'gooseneck')                                                               # Dachdurchführung (Schwanenhals)
add(G, 'gun_steel', cyl(.12, .5, at=(-25.5, TRY, RZ), seg=12), (.006, 1)); add(G, 'gun_steel', tube((-25.5, TRY, RZ + .5), (-25.5, TRY - .25, RZ + .62), .1, 10))
add(G, 'gun_steel', dome(.12, at=(-25.5, TRY, RZ + .5), seg=12, rings=3, h=.12)); add(G, 'rubber', cyl(.16, .05, at=(-25.5, TRY, RZ), seg=12))
pe(col=True)
for k, (x, y) in enumerate(((-33.6, -27.2), (-17.4, -27.2))):
    whirly(x, y, RZ, G); scol(G, f'whirly_l{k}', x - .3, x + .3, y - .3, y + .3, RZ, RZ + .9)
for k, (x, y) in enumerate(((-28.2, -34.4), (-22.2, -27.0))):                   # Pilzlüfter
    add(G, 'gun_steel', cyl(.08, .45, at=(x, y, RZ), seg=10)); add(G, 'gun_steel', cyl(.2, .08, at=(x, y, RZ + .45), seg=12, r2=.06), (.004, 1)); add(G, 'rubber', cyl(.14, .04, at=(x, y, RZ), seg=10))
    scol(G, f'mushroom_{k}', x - .2, x + .2, y - .2, y + .2, RZ, RZ + .55)
HX_, HY_ = -33.6, -34.1                                                          # Dachluke (geschlossen) mit Ausstiegshilfe
pb(G, 'roofhatch')
for b_ in (bx(HX_ - .55, HX_ + .55, HY_ - .55, HY_ - .45, RZ, RZ + .35), bx(HX_ - .55, HX_ + .55, HY_ + .45, HY_ + .55, RZ, RZ + .35), bx(HX_ - .55, HX_ - .45, HY_ - .45, HY_ + .45, RZ, RZ + .35), bx(HX_ + .45, HX_ + .55, HY_ - .45, HY_ + .45, RZ, RZ + .35)):
    add(G, 'est_panel_d', b_, (.01, 1))
add(G, 'est_black', bx(HX_ - .58, HX_ + .58, HY_ - .58, HY_ + .58, RZ + .35, RZ + .41), (.012, 2)); add(G, 'est_black', bx(HX_ - .5, HX_ + .5, HY_ - .5, HY_ + .5, RZ + .41, RZ + .44), (.01, 1))
for x in (HX_ - .35, HX_ + .35): add(G, 'gun_steel', bx(x - .05, x + .05, HY_ + .56, HY_ + .6, RZ + .3, RZ + .42), (.004, 1)); add(G, 'gun_steel', cyl(.015, .12, at=(x - .06, HY_ + .58, RZ + .4), seg=8, axis='X'))
add(G, 'gun_steel', tube((HX_ - .12, HY_ - .6, RZ + .38), (HX_ + .12, HY_ - .6, RZ + .38), .012, 6))
for x in (HX_ - .25, HX_ + .25):
    add(G, 'sign_y', tube((x, HY_ - .62, RZ), (x, HY_ - .62, RZ + 1.05), .022, 8)); add(G, 'sign_y', tube((x, HY_ - .62, RZ + 1.05), (x, HY_ - .45, RZ + 1.15), .022, 8))
    add(G, 'sign_y', bx(x - .06, x + .06, HY_ - .7, HY_ - .55, RZ, RZ + .02))
add(G, 'sign_y', tube((HX_ - .25, HY_ - .62, RZ + .6), (HX_ + .25, HY_ - .62, RZ + .6), .018, 6))
pe(col=True)
# Blitzschutz: Fangleitung auf Haltern über der Attika, zwei Fangstangen, Ableitung mit Trennstelle (Ostfassade)
ZC = LGH + .66
caps = [((LGX0 + .12, LGYN - .12), (LGX1 - .12, LGYN - .12)), ((LGX1 - .12, LGYN - .12), (LGX1 - .12, LGYS + .12)),
        ((LGX1 - .12, LGYS + .12), (LGX0 + .12, LGYS + .12)), ((LGX0 + .12, LGYS + .12), (LGX0 + .12, LGYN - .12))]
for (x0, y0), (x1, y1) in caps:
    L = math.hypot(x1 - x0, y1 - y0); n = int(L / 1.2)
    add(G, 'steel_grey', tube((x0, y0, ZC + .06), (x1, y1, ZC + .06), .005, 5))
    for k in range(n + 1):
        t = k / n; x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        add(G, 'concrete_d', bx(x - .03, x + .03, y - .03, y + .03, ZC, ZC + .04), (.006, 1)); add(G, 'steel_grey', bx(x - .006, x + .006, y - .006, y + .006, ZC + .04, ZC + .07))
for x, y in ((LGX1 - .12, LGYN - .12), (LGX0 + .12, LGYS + .12)):
    add(G, 'concrete_d', cyl(.12, .1, at=(x, y, ZC), seg=10), (.01, 1)); add(G, 'steel_grey', cyl(.01, 1.5, at=(x, y, ZC + .1), seg=6, r2=.004))
DCY = -24.65
add(G, 'steel_grey', tube((LGX1 - .12, DCY, ZC + .06), (LGX1 + .03, DCY, ZC + .06), .005, 5)); add(G, 'steel_grey', tube((LGX1 + .03, DCY, ZC + .06), (LGX1 + .03, DCY, .45), .005, 5))
for z in (.8, 1.8, 2.8, 3.8): add(G, 'steel_grey', bx(LGX1, LGX1 + .04, DCY - .012, DCY + .012, z, z + .02))
add(G, 'est_panel_d', bx(LGX1, LGX1 + .07, DCY - .07, DCY + .07, .3, .45), (.006, 1)); add(G, 'steel_grey', tube((LGX1 + .03, DCY, .3), (LGX1 + .03, DCY, -.05), .005, 5))
# --- Fassade: Fallrohre mit Speierkopf, Tropfbleche über den Fenstern, Briefkasten, Sprechanlage, Messingschild, Kameras, Stufenlicht, Pollerleuchten
for k, (x, y, sx, sy) in enumerate(((LGX0 + .15, LGYN + .12, 0, 1), (LGX1 - .15, LGYN + .12, 0, 1), (LGX1 + .12, LGYS + .25, 1, 0))):
    pb(G, f'downpipe_l{k}')
    add(G, 'gun_steel', cyl(.05, LGH + .3, at=(x, y, .06), seg=10)); add(G, 'gun_steel', bx(x - .11, x + .11, y - .1, y + .1, LGH + .2, LGH + .42), (.008, 1))
    for z in (1.0, 2.2, 3.4): add(G, 'gun_steel', cyl(.058, .035, at=(x, y, z), seg=10)); add(G, 'gun_steel', bx(x - .012, x + .012, y - .12, y, z + .005, z + .03) if sy else bx(x - .12, x, y - .012, y + .012, z + .005, z + .03))
    add(G, 'gun_steel', tube((x, y, .1), (x + sx * .18, y + sy * .18, .02), .05, 10))
    add(G, 'hazard_k', bx(x + sx * .18 - .12, x + sx * .18 + .12, y + sy * .18 - .12, y + sy * .18 + .12, -.01, .012))
    pe(); scol(G, f'downpipe_l{k}', x - .07, x + .07, y - .07, y + .07, 0, LGH + .2)
    add(G, 'gun_steel', bx(x - .05, x + .05, y - .3, y - .1, LGH + .3, LGH + .36) if sy else bx(x - .32, x - .1, y - .05, y + .05, LGH + .3, LGH + .36))   # Speier durch die Attika
for a, b in LWIN: add(G, 'est_black', bx(a - .1, b + .1, LGYN, LGYN + .1, LWZ1 + .02, LWZ1 + .05), (.004, 1)); add(G, 'est_black', bx(a - .1, b + .1, LGYN + .085, LGYN + .1, LWZ1 - .005, LWZ1 + .02))
add(G, 'est_black', bx(LGX1, LGX1 + .1, EW[0] - .1, EW[1] + .1, LWZ1 + .02, LWZ1 + .05), (.004, 1)); add(G, 'est_black', bx(LGX1 + .085, LGX1 + .1, EW[0] - .1, EW[1] + .1, LWZ1 - .005, LWZ1 + .02))
pb(G, 'mailbox')
add(G, 'est_brass', bx(-23.55, -23.15, LGYN, LGYN + .13, .95, 1.35), (.012, 2)); add(G, 'hazard_k', bx(-23.48, -23.22, LGYN + .13, LGYN + .135, 1.25, 1.27))
add(G, 'est_brass', bx(-23.5, -23.2, LGYN + .13, LGYN + .14, 1.22, 1.3), (.003, 1)); add(G, 'paint_w', bx(-23.42, -23.28, LGYN + .13, LGYN + .133, 1.05, 1.1))
add(G, 'est_brass', tube((-23.5, LGYN + .08, .86), (-23.2, LGYN + .08, .86), .045, 10))
pe(col=True)
pb(G, 'intercom')
add(G, 'chrome', bx(-26.52, -26.36, LGYN, LGYN + .03, 1.18, 1.56), (.006, 1)); add(G, 'hazard_k', cyl(.012, .004, at=(-26.44, LGYN + .03, 1.5), seg=10, axis='Y'))
for k in range(5): add(G, 'hazard_k', bx(-26.49, -26.39, LGYN + .03, LGYN + .033, 1.33 + k * .02, 1.34 + k * .02))
add(G, 'est_brass', cyl(.02, .01, at=(-26.44, LGYN + .03, 1.25), seg=12, axis='Y')); add(G, 'paper', bx(-26.5, -26.38, LGYN + .03, LGYN + .032, 1.2, 1.22))
pe(col=True)
pb(G, 'plaque')
add(G, 'est_brass', bx(-28.25, -27.65, LGYN + .06, LGYN + .075, 1.45, 1.8), (.004, 1))
for x in (-28.2, -27.7):
    for z in (1.49, 1.76): add(G, 'est_brass', cyl(.01, .012, at=(x, LGYN + .05, z), seg=6, axis='Y'))
for body, z, sz in (('CALIBER CLUB', 1.7, .055), ('MEMBERS ONLY', 1.6, .04), ('EST. MMXXVI', 1.52, .028)):
    t = text_bm(body, sz, .5); t.transform(Matrix.Translation((-27.95, LGYN + .077, z)) @ Matrix.Rotation(pi, 4, 'Z') @ TXT_FRONT); add(G, 'hazard_k', t)
pe()
camera(G, LGX0 + .6, LGYN + .06, 3.6, pi - .55); camera(G, LGX1 - .6, LGYN + .06, 3.6, pi + .55)
add(G, 'est_led', bx(LDX0 - .3, LDX1 + .3, LGYN + .7, LGYN + .705, .006, .02))
for k, x in enumerate((LDX0 - .55, LDX1 + .55)):
    pb(G, f'bollard_l{k}')
    add(G, 'est_black', cyl(.075, .62, at=(x, LGYN + 1.6, 0), seg=12), (.006, 1)); add(G, 'est_led', cyl(.068, .1, at=(x, LGYN + 1.6, .62), seg=12))
    add(G, 'est_black', cyl(.085, .04, at=(x, LGYN + 1.6, .72), seg=12), (.006, 1)); add(G, 'est_black', cyl(.1, .02, at=(x, LGYN + 1.6, 0), seg=12))
    pe(col=True); LIGHTS.append((G, f'light_lounge_bollard_{k}', (x, LGYN + 1.6, .68), '#ffd49a', 15, 'point', None))
# Ostfassade: Steigleiter mit Rückenschutz aufs Dach, Fahrradbügel mit angelehntem Rad
LDY0, LDY1 = -34.9, -34.3
pb(G, 'roofladder')
for y in (LDY0, LDY1):
    add(G, 'hall_alu', bx(LGX1 + .16, LGX1 + .22, y - .025, y + .025, .25, ZC + 1.0), (.006, 1))
    for z in (.6, 1.8, 3.0, 4.2): add(G, 'gun_metal', bx(LGX1, LGX1 + .16, y - .02, y + .02, z, z + .05))
    add(G, 'rubber', bx(LGX1 + .14, LGX1 + .24, y - .05, y + .05, 0, .25))
for k in range(int((ZC + .9 - .4) / .28)): z = .4 + k * .28; add(G, 'hall_alu', tube((LGX1 + .19, LDY0, z), (LGX1 + .19, LDY1, z), .016, 6))
LCY = (LDY0 + LDY1) / 2                                                         # Rückenschutz: offene Bügel, an den Holmen angeschweißt
for z in (2.4, 3.2, 4.0, 4.8):
    arc = [(LGX1 + .55 + .36 * math.cos(a), LCY + .36 * math.sin(a), z) for a in [-1.75 + 3.5 * k / 10 for k in range(11)]]
    for p, q in zip(arc, arc[1:]): add(G, 'hall_alu', tube(p, q, .014, 5))
    for p, y in ((arc[0], LDY0), (arc[-1], LDY1)): add(G, 'hall_alu', tube(p, (LGX1 + .21, y, z), .014, 5))
for a in (-.9, 0, .9):
    xa = LGX1 + .55 + .36 * math.cos(a); ya = LCY + .36 * math.sin(a); add(G, 'hall_alu', tube((xa, ya, 2.4), (xa, ya, 4.8), .012, 5))
add(G, 'sign_y', bx(LGX1 + .22, LGX1 + .235, LDY0 + .06, LDY1 - .06, 1.6, 1.9), (.003, 1))
pe(); scol(G, 'roofladder', LGX1, LGX1 + .92, LDY0 - .06, LDY1 + .06, 0, ZC + 1.15)
for y in (LDY0, LDY1):                                                           # Ausstiegsbügel über die Attika
    add(G, 'hall_alu', beam((LGX1 + .19, y, ZC + 1.0), (LGX1 - .22, y, ZC + 1.1), .05, .05)); add(G, 'hall_alu', tube((LGX1 - .22, y, ZC + 1.1), (LGX1 - .22, y, ZC), .022, 6))
pb(G, 'bikestand')
for y in (-29.4, -28.6, -27.8):
    add(G, 'chrome', tube((-13.9, y - .3, 0), (-13.9, y - .3, .62), .022, 8)); add(G, 'chrome', tube((-13.9, y + .3, 0), (-13.9, y + .3, .62), .022, 8))
    for k in range(6): a0, a1 = pi * k / 6, pi * (k + 1) / 6; add(G, 'chrome', tube((-13.9, y - .3 * math.cos(a0), .62 + .2 * math.sin(a0)), (-13.9, y - .3 * math.cos(a1), .62 + .2 * math.sin(a1)), .022, 8))
    for yy in (y - .3, y + .3): add(G, 'chrome', cyl(.05, .01, at=(-13.9, yy, 0), seg=10))
BXc, BY0_, BY1_ = -13.72, -29.55, -28.45                                            # Fahrrad (Rahmen, Laufräder, Lenker, Sattel)
for y in (BY0_, BY1_):
    add(G, 'tire', torus(.32, .02, at=(BXc, y, .34), seg=20, seg2=4, axis='X')); add(G, 'chrome', torus(.29, .01, at=(BXc, y, .34), seg=20, seg2=3, axis='X'))
    for k in range(8): a = k * pi / 4; add(G, 'chrome', tube((BXc, y, .34), (BXc, y + .29 * math.cos(a), .34 + .29 * math.sin(a)), .002, 3))
    add(G, 'gun_metal', cyl(.03, .05, at=(BXc - .025, y, .34), seg=8, axis='X'))
fr_ = [((BXc, BY0_, .34), (BXc, -29.05, .36)), ((BXc, -29.05, .36), (BXc, -29.15, .85)), ((BXc, -29.15, .82), (BXc, -28.6, .82)), ((BXc, -29.05, .36), (BXc, -28.6, .8)),
       ((BXc, BY1_, .34), (BXc, -28.58, .9)), ((BXc, BY0_, .34), (BXc, -29.13, .8))]
for p, q in fr_: add(G, 'est_cab_r', tube(p, q, .018, 6))
add(G, 'hazard_k', bx(BXc - .05, BXc + .05, -29.27, -29.07, .88, .92), (.01, 1)); add(G, 'chrome', tube((BXc - .25, -28.56, .95), (BXc + .25, -28.56, .95), .012, 6))
for sx in (-.25, .25): add(G, 'hazard_k', tube((BXc + sx * .8, -28.56, .95), (BXc + sx, -28.56, .95), .016, 6))
add(G, 'chrome', cyl(.06, .02, at=(BXc, -29.05, .34), seg=12, axis='X'))
pe(); scol(G, 'bikestand', -14.0, -13.45, -29.9, -27.45, 0, 1.0)
# Glas-Doppeltür (Teile ldoor_l, ldoor_r; Achse z, nach innen auf)
for side, hx, sgn in (('l', LDX0 + .02, 1), ('r', LDX1 - .02, -1)):
    a, b = sorted((hx, hx + sgn * (LDX1 - LDX0 - .04) / 2)); yd = LGYN - .08; items = []
    for bm in (bx(a, a + .07, yd - .03, yd + .03, .01, LDH - .02), bx(b - .07, b, yd - .03, yd + .03, .01, LDH - .02),
               bx(a, b, yd - .03, yd + .03, .01, .2), bx(a, b, yd - .03, yd + .03, LDH - .09, LDH - .02)):
        items.append(('est_black', bm, (.005, 1)))
    items.append(('glass', bx(a + .07, b - .07, yd - .008, yd + .008, .2, LDH - .09)))
    hx2 = b - .14 if sgn > 0 else a + .14
    items.append(('est_brass', cyl(.018, 1.1, at=(hx2, yd + .09, .7), seg=8))); items.append(('est_brass', cyl(.018, 1.1, at=(hx2, yd - .09, .7), seg=8)))
    for z in (.75, 1.75):
        for d in (.09, -.09): items.append(('est_brass', tube((hx2, yd, z), (hx2, yd + d, z), .01, 6)))
    P(G, f'ldoor_{side}', items, (hx, yd, 0), {'part': f'ldoor_{side}', 'axis': 'z', 'open': -pi / 2 * sgn, 'kind': 'lounge_door'}, cols=[(a, b, yd - .04, yd + .04, 0, LDH)])
# Kollision Rohbau
scol(G, 'ln_w', LGX0, LDX0, LGYN - WT, LGYN, 0, LGH + .6); scol(G, 'ln_e', LDX1, LGX1, LGYN - WT, LGYN, 0, LGH + .6); scol(G, 'ln_door', LDX0, LDX1, LGYN - WT, LGYN, LDH, LGH + .6)
scol(G, 'ls', LGX0, LGX1, LGYS, LGYS + WT, 0, LGH + .6); scol(G, 'lw', LGX0, LGX0 + WT, LGYS + WT, LGYN - WT, 0, LGH + .6); scol(G, 'le', LGX1 - WT, LGX1, LGYS + WT, LGYN - WT, 0, LGH + .6)
scol(G, 'lroof', LGX0 + WT, LGX1 - WT, LGYS + WT, LGYN - WT, LGH, LGH + .22)

# ================================================================ LOUNGE: Innenraum
log('Lounge innen')
# Dielenboden (Eiche, zwei Töne, versetzte Stöße), Decke mit Einbauspots, Wandverkleidung (Nussbaum-Kassetten unten, Flaschengrün oben, Gesims)
y = LIYS; row = 0; fr = random.Random(41)
while y < LIYN - .01:
    y1 = min(LIYN, y + .18); x = LIX0 - fr.uniform(0, 1.2)
    while x < LIX1:
        L = fr.uniform(1.2, 2.4); a, b = max(x, LIX0), min(x + L, LIX1)
        if b - a > .05: add(G, fr.choice(('est_oak', 'est_oak', 'est_oak_l')), fquad(a + .004, b - .004, y + .004, y1 - .004, .022))
        x += L
    y = y1; row += 1
add(G, 'est_joint', fquad(LIX0, LIX1, LIYS, LIYN, .019))
add(G, 'est_ceil', bx(LIX0, LIX1, LIYS, LIYN, LGH - .02, LGH))
for i in range(5):
    for j in range(3):
        x = LIX0 + 1.6 + i * 4.3; yy = LIYS + 1.8 + j * 3.6
        if (i, j) in ((1, 1), (2, 2)): continue                                  # dort hängen Pokerlampe bzw. Kronleuchter
        add(G, 'est_brass', cyl(.07, .01, at=(x, yy, LGH - .03), seg=12)); add(G, 'est_led', cyl(.05, .005, at=(x, yy, LGH - .035), seg=12))
IH = [(a, b, LWZ0, LWZ1) for a, b in LWIN] + [(LDX0, LDX1, 0, LDH)]
def lining(axis, fixed, sgn, u0, u1, holes):
    """Innenseite: Nussbaum-Sockelverkleidung mit Kassetten (0…1,1 m), Messing-Profil, grüne Wand, Gesims oben."""
    def B(a, b, d0, d1, c0, c1):
        f0, f1 = sorted((fixed + sgn * d0, fixed + sgn * d1)); return bx(a, b, f0, f1, c0, c1) if axis == 'x' else bx(f0, f1, a, b, c0, c1)
    hs = [(a, b) for a, b, hz0, hz1 in holes]
    for a, b in segs(u0, u1, [(h0, h1) for h0, h1, hz0, hz1 in holes if hz0 < 1.1]):
        add(G, 'est_walnut', B(a, b, 0, .03, .02, 1.1))
        u = a + .1
        while u + .7 < b - .05:
            add(G, 'est_walnut', B(u, u + .7, .03, .045, .22, .95), (.006, 1)); u += .85
        add(G, 'est_brass', B(a, b, .03, .05, 1.1, 1.13)); add(G, 'est_walnut', B(a, b, 0, .035, .02, .14), (.004, 1))
    for a, b in segs(u0, u1, [(h0, h1) for h0, h1, hz0, hz1 in holes]):
        add(G, 'est_green', B(a, b, 0, .01, 1.13, LGH - .2))
    for a, b, hz0, hz1 in holes:
        if hz0 > 1.13: add(G, 'est_green', B(a, b, 0, .01, 1.13, hz0))
        if hz1 < LGH - .2: add(G, 'est_green', B(a, b, 0, .01, hz1, LGH - .2))
        if hz0 < 1.1 and hz0 > .02: add(G, 'est_walnut', B(a, b, 0, .03, .02, hz0))
    add(G, 'est_walnut', B(u0, u1, 0, .08, LGH - .2, LGH - .02), (.01, 1))
lining('x', LIYN, -1, LIX0, LIX1, IH)
lining('x', LIYS, 1, LIX0, LIX1, [(-30.4, -29.5, 0, 2.2)])
lining('y', LIX0, 1, LIYS, LIYN, [])
lining('y', LIX1, -1, LIYS, LIYN, [(EW[0], EW[1], LWZ0, LWZ1)])
# Personaltür (Deko, Südwand)
add(G, 'est_walnut', bx(-30.4, -29.5, LIYS + .01, LIYS + .05, .02, 2.18), (.006, 1)); add(G, 'est_brass', bx(-29.65, -29.6, LIYS + .05, LIYS + .09, 1.0, 1.04))
add(G, 'est_brass', bx(-30.15, -29.75, LIYS + .05, LIYS + .055, 1.6, 1.72)); t = text_bm('PRIVATE', .05, .36); t.transform(Matrix.Translation((-29.95, LIYS + .056, 1.645)) @ Matrix.Rotation(pi, 4, 'Z') @ TXT_FRONT); add(G, 'hazard_k', t)

# --- Bar (Westseite): Theke mit Marmorplatte, Messing-Fußleiste, Zapfhähne, Kasse; Rückbuffet mit hinterleuchteten Flaschenregalen; 5 Hocker
BCX0, BCX1, BCY0, BCY1 = -32.6, -32.0, -33.6, -26.8
BBX0, BBX1, BBY0, BBY1 = LIX0, LIX0 + .5, -34.5, -26.2                            # Rückbuffet (Maße hier, Bau unten)
pb(G, 'bar')
add(G, 'est_walnut', bx(BCX0, BCX1, BCY0, BCY1, .02, 1.04), (.01, 1))
for y in [BCY0 + .15 + k * .2 for k in range(int((BCY1 - BCY0 - .2) / .2))]:
    add(G, 'est_walnut', bx(BCX1, BCX1 + .025, y, y + .1, .18, .96), (.004, 1))
add(G, 'est_marble', bx(BCX0 - .1, BCX1 + .15, BCY0 - .65, BCY1 + .05, 1.04, 1.1), (.012, 2))
for k in range(9): y = BCY0 + k * .8; add(G, 'est_marble_v', bx(BCX0 - .05, BCX1 + .12, y, y + .012, 1.1, 1.101))
add(G, 'est_brass', tube((BCX1 + .22, BCY0 - .4, .22), (BCX1 + .22, BCY1, .22), .025, 10))
for y in (BCY0 - .3, BCY0 + 1.8, BCY0 + 3.9, BCY1 - .1): add(G, 'est_brass', tube((BCX1, y, .22), (BCX1 + .22, y, .22), .015, 6))
add(G, 'est_led', bx(BCX1 + .14, BCX1 + .15, BCY0, BCY1, 1.03, 1.04))
for k, y in enumerate((-31.6, -31.3, -31.0)):                                   # Zapfanlage
    add(G, 'est_brass', cyl(.04, .4, at=(BCX0 + .2, y, 1.1), seg=10)); add(G, 'est_brass', tube((BCX0 + .2, y, 1.42), (BCX0 + .38, y, 1.42), .016, 6))
    add(G, ('est_walnut', 'est_bot_g', 'hazard_k')[k], cyl(.018, .18, at=(BCX0 + .2, y, 1.5), seg=8, r2=.025))
add(G, 'gun_steel', bx(BCX0 + .1, BCX0 + .45, -31.8, -30.8, 1.1, 1.115))
add(G, 'hazard_k', bx(BCX0 + .05, BCX0 + .4, -29.2, -28.8, 1.1, 1.28), (.01, 1)); add(G, 'screen', bx(BCX0 + .38, BCX0 + .41, -29.15, -28.85, 1.2, 1.36))
for k in range(6):                                                              # Gläser kopfüber auf der Matte
    add(G, 'rubber', bx(BCX0 + .05, BCX0 + .5, -27.9, -27.3, 1.1, 1.112)); add(G, 'est_bot_c', cyl(.035, .1, at=(BCX0 + .14 + (k % 3) * .13, -27.75 + (k // 3) * .3, 1.112), seg=8, r2=.03))
add(G, 'gun_steel', cyl(.1, .18, at=(BCX0 + .3, -32.6, 1.1), seg=12, r2=.12)); add(G, 'est_bot_g', cyl(.035, .3, at=(BCX0 + .3, -32.6, 1.15), seg=8))
pe(); scol(G, 'bar', BCX0 - .1, BCX1 + .25, BCY0, BCY1 + .05, 0, 1.12)
pb(G, 'bar_ret')                                                                 # Rücklauf bis ans Rückbuffet
add(G, 'est_walnut', bx(BBX1 + .05, BCX1, BCY0 - .6, BCY0, .02, 1.04), (.01, 1))
add(G, 'est_marble', bx(BBX1 + .05, BCX0 - .1, BCY0 - .65, BCY0 - .05, 1.04, 1.1), (.012, 2))
pe(); scol(G, 'bar_ret', BBX1 + .05, BCX0 - .1, BCY0 - .65, BCY0, 0, 1.12)
# Rückbuffet
pb(G, 'backbar')
add(G, 'est_walnut', bx(BBX0, BBX1, BBY0, BBY1, .02, .95), (.01, 1))
for k in range(int((BBY1 - BBY0) / .7)):
    y = BBY0 + .05 + k * .7; add(G, 'est_walnut', bx(BBX1, BBX1 + .02, y, y + .62, .12, .88), (.005, 1)); add(G, 'est_brass', bx(BBX1 + .02, BBX1 + .035, y + .27, y + .35, .78, .8))
add(G, 'est_marble', bx(BBX0, BBX1 + .05, BBY0, BBY1, .95, 1.0), (.008, 1))
add(G, 'est_backlit', bx(BBX0 + .005, BBX0 + .015, BBY0 + .1, BBY1 - .1, 1.1, 2.75))                    # Lichtrand um den Spiegel
add(G, 'est_mirror', bx(BBX0 + .015, BBX0 + .02, BBY0 + .22, BBY1 - .22, 1.16, 2.69))
add(G, 'est_brass', bx(BBX0 + .015, BBX0 + .03, BBY0 + .2, BBY1 - .2, 2.69, 2.71)); add(G, 'est_brass', bx(BBX0 + .015, BBX0 + .03, BBY0 + .2, BBY1 - .2, 1.14, 1.16))
for yy in (BBY0, BBY1 - .08): add(G, 'est_walnut', bx(BBX0, BBX0 + .32, yy, yy + .08, 1.0, 2.95), (.006, 1))
add(G, 'est_walnut', bx(BBX0, BBX0 + .4, BBY0, BBY1, 2.85, 3.0), (.01, 1)); add(G, 'est_led', bx(BBX0 + .1, BBX0 + .3, BBY0 + .1, BBY1 - .1, 2.845, 2.85))
bb = random.Random(57)
for z in (1.3, 1.78, 2.26):
    add(G, 'glass', bx(BBX0 + .02, BBX0 + .3, BBY0 + .08, BBY1 - .08, z - .012, z))
    y = BBY0 + .18
    while y < BBY1 - .2:
        m = bb.choice(('est_bot_g', 'est_bot_a', 'est_bot_a', 'est_bot_c', 'est_bot_k')); r = bb.uniform(.032, .045); h = bb.uniform(.18, .28); x = BBX0 + .16 + bb.uniform(-.03, .03)
        if bb.random() < .2: add(G, m, bx(x - r, x + r, y - r, y + r, z, z + h * .9))                       # eckige Flasche
        else: add(G, m, cyl(r, h * .72, at=(x, y, z), seg=8))
        add(G, m, cyl(r, h * .12, at=(x, y, z + h * .72), seg=8, r2=.014)); add(G, m, cyl(.014, h * .22, at=(x, y, z + h * .84), seg=6))
        add(G, bb.choice(('est_gold', 'est_black', 'sign_red', 'est_brass')), cyl(.017, .03, at=(x, y, z + h * 1.04), seg=6))
        if bb.random() < .6: add(G, bb.choice(('paper', 'stencil', 'hazard_k')), cyl(r + .002, h * .3, at=(x, y, z + h * .2), seg=8))
        y += 2 * r + bb.uniform(.02, .06)
add(G, 'est_brass', bx(BBX0 + .32, BBX0 + .34, BBY0 + .1, BBY1 - .1, 1.0, 1.02))
pe(); scol(G, 'backbar', BBX0, BBX1 + .05, BBY0, BBY1, 0, 3.0)
LIGHTS.append((G, 'light_lounge_bar', (-33.4, -30.2, LGH - .3), '#ffc884', 160, 'point', None))
LIGHTS.append((G, 'light_lounge_backbar', (BBX0 + .5, -30.3, 2.0), '#ffb060', 70, 'point', None))
def stool(x, y):
    pb(G, f'stool_{int(x * 10)}_{int(-y * 10)}')
    add(G, 'est_brass', cyl(.22, .03, at=(x, y, .02), seg=16), (.006, 1)); add(G, 'est_brass', cyl(.035, .68, at=(x, y, .05), seg=10))
    add(G, 'est_brass', torus(.17, .012, at=(x, y, .32), seg=16, seg2=4, axis='Z'))
    for k in range(3): a = k * 2 * pi / 3; add(G, 'est_brass', tube((x, y, .32), (x + math.cos(a) * .17, y + math.sin(a) * .17, .32), .01, 4))
    add(G, 'est_leather_k', cyl(.2, .09, at=(x, y, .72), seg=16), (.02, 2)); add(G, 'est_brass', cyl(.205, .015, at=(x, y, .71), seg=16))
    pe(); scol(G, f'stool_{int(x * 10)}_{int(-y * 10)}', x - .2, x + .2, y - .2, y + .2, 0, .82)
for k in range(5): stool(BCX1 + .62, BCY0 + .5 + k * 1.4)

# --- Billardtisch mit Kugeln, Queues, Pendelleuchte; Queue-Halter + Zählbrett an der Südwand
PX_, PY_ = -25.2, -30.4; PW, PL = 1.53, 2.74
pb(G, 'pool')
add(G, 'est_walnut', bx(PX_ - PL / 2, PX_ + PL / 2, PY_ - PW / 2, PY_ + PW / 2, .62, .8), (.02, 2))
add(G, 'est_felt', bx(PX_ - PL / 2 + .14, PX_ + PL / 2 - .14, PY_ - PW / 2 + .14, PY_ + PW / 2 - .14, .78, .8))
for (a, b, c, d) in ((PX_ - PL / 2 + .14, PX_ + PL / 2 - .14, PY_ - PW / 2 + .1, PY_ - PW / 2 + .14), (PX_ - PL / 2 + .14, PX_ + PL / 2 - .14, PY_ + PW / 2 - .14, PY_ + PW / 2 - .1),
                     (PX_ - PL / 2 + .1, PX_ - PL / 2 + .14, PY_ - PW / 2 + .14, PY_ + PW / 2 - .14), (PX_ + PL / 2 - .14, PX_ + PL / 2 - .1, PY_ - PW / 2 + .14, PY_ + PW / 2 - .14)):
    add(G, 'est_felt', bx(a, b, c, d, .8, .84), (.008, 1))
add(G, 'est_walnut', bx(PX_ - PL / 2, PX_ + PL / 2, PY_ - PW / 2, PY_ - PW / 2 + .1, .8, .85), (.01, 1)); add(G, 'est_walnut', bx(PX_ - PL / 2, PX_ + PL / 2, PY_ + PW / 2 - .1, PY_ + PW / 2, .8, .85), (.01, 1))
add(G, 'est_walnut', bx(PX_ - PL / 2, PX_ - PL / 2 + .1, PY_ - PW / 2, PY_ + PW / 2, .8, .85), (.01, 1)); add(G, 'est_walnut', bx(PX_ + PL / 2 - .1, PX_ + PL / 2, PY_ - PW / 2, PY_ + PW / 2, .8, .85), (.01, 1))
for k in range(6):                                                              # Diamant-Markierungen
    for yy in (PY_ - PW / 2 + .05, PY_ + PW / 2 - .05): add(G, 'est_marble', cyl(.01, .003, at=(PX_ - PL / 2 + .45 + k * .37, yy, .85), seg=6))
for x in (PX_ - PL / 2 + .12, PX_, PX_ + PL / 2 - .12):
    for y in (PY_ - PW / 2 + .12, PY_ + PW / 2 - .12):
        add(G, 'est_black', cyl(.06, .025, at=(x, y, .82), seg=12)); add(G, 'est_brass', cyl(.075, .03, at=(x, y, .83), seg=12, r2=.07))
for x in (PX_ - PL / 2 + .18, PX_ + PL / 2 - .18):
    for y in (PY_ - PW / 2 + .18, PY_ + PW / 2 - .18):
        add(G, 'est_walnut', cyl(.1, .1, at=(x, y, .02), seg=10, r2=.08), (.006, 1)); add(G, 'est_walnut', cyl(.07, .45, at=(x, y, .12), seg=10, r2=.09))
        add(G, 'est_brass', cyl(.085, .02, at=(x, y, .3), seg=10)); add(G, 'est_walnut', cyl(.11, .06, at=(x, y, .57), seg=10, r2=.1))
BALLS = ['est_ball_y', 'est_ball_b', 'est_ball_r', 'est_ball_p', 'est_ball_o', 'est_ball_g', 'est_ball_m', 'est_ball_k', 'est_ball_y', 'est_ball_b', 'est_ball_r', 'est_ball_p', 'est_ball_o', 'est_ball_g', 'est_ball_m']
k = 0; br = .0286
for row in range(5):
    for j in range(row + 1):
        x = PX_ + .55 + row * br * 1.75; y = PY_ + (j - row / 2) * br * 2.02
        add(G, BALLS[k], ico(br, (x, y, .8 + br), 2, 70 + k, 0)); k += 1
add(G, 'est_ball_w', ico(br, (PX_ - .7, PY_ + .05, .8 + br), 2, 99, 0))
add(G, 'est_walnut', tube((PX_ - .95, PY_ + .3, .86), (PX_ + .45, PY_ - .2, .86), .012, 6)); add(G, 'hazard_k', tube((PX_ - .95, PY_ + .3, .86), (PX_ - .6, PY_ + .17, .86), .015, 6))
add(G, 'est_chalk', bx(PX_ + PL / 2 - .1, PX_ + PL / 2 - .06, PY_ - .02, PY_ + .02, .85, .88))
pe(); scol(G, 'pool', PX_ - PL / 2, PX_ + PL / 2, PY_ - PW / 2, PY_ + PW / 2, 0, .86)
add(G, 'est_black', bx(PX_ - 1.0, PX_ + 1.0, PY_ - .12, PY_ + .12, 1.55, 1.62), (.008, 1))
for x in (PX_ - .8, PX_ + .8): add(G, 'est_black', tube((x, PY_, 1.62), (x, PY_, LGH - .02), .006, 4))
for x in (PX_ - .7, PX_, PX_ + .7):
    add(G, 'est_bot_g', cyl(.17, .14, at=(x, PY_, 1.41), seg=14, r2=.05)); add(G, 'est_led', cyl(.15, .005, at=(x, PY_, 1.405), seg=14)); add(G, 'est_brass', cyl(.03, .04, at=(x, PY_, 1.55), seg=8))
LIGHTS.append((G, 'light_lounge_pool', (PX_, PY_, 1.3), '#fff0cf', 140, 'spot', (PX_, PY_, .8)))
pb(G, 'cuerack')
add(G, 'est_walnut', bx(PX_ - .7, PX_ + .7, LIYS + .01, LIYS + .06, .9, 1.7), (.008, 1))      # Queue-Halter
for k in range(6):
    x = PX_ - .55 + k * .22
    add(G, 'est_walnut', cyl(.012, 1.45, at=(x, LIYS + .11, .05), seg=6, r2=.007)); add(G, 'hazard_k', cyl(.015, .35, at=(x, LIYS + .11, .05), seg=6, r2=.012))
    add(G, 'est_brass', bx(x - .03, x + .03, LIYS + .06, LIYS + .14, 1.48, 1.52))
add(G, 'est_walnut', bx(PX_ - .7, PX_ + .7, LIYS + .01, LIYS + .16, .05, .1), (.006, 1))
add(G, 'est_walnut', bx(PX_ - .6, PX_ + .6, LIYS + .01, LIYS + .05, 2.05, 2.25), (.006, 1))                  # Zählbrett
for row in (2.11, 2.19):
    add(G, 'est_brass', tube((PX_ - .55, LIYS + .07, row), (PX_ + .55, LIYS + .07, row), .004, 4))
    for k in range(12): add(G, 'est_walnut' if k % 5 else 'paint_w', cyl(.016, .025, at=(PX_ - .5 + k * .05 + (.3 if k > 7 else 0), LIYS + .07, row - .0125), seg=8, axis='X'))
pe(); scol(G, 'cuerack', PX_ - .72, PX_ + .72, LIYS, LIYS + .18, 0, 1.75)

# --- Spielautomaten (zwei an der Nordwand neben dem Eingang, Front −y); der erste hat bewegliche Walzen + Hebel
SLOTS_X = (-28.15, -27.1); SY_ = LIYN - .32
def slot_machine(cx, live):
    M4 = Matrix.Translation((cx, SY_, 0)); items = []; pb(G, f'slot_{int(-cx * 10)}')
    def A_(m, b, bev=None): b.transform(M4); add(G, m, b, bev)
    A_('est_black', bx(-.4, .4, -.3, .3, 0, .12), (.01, 1))
    A_('est_slot', bx(-.38, .38, -.28, .28, .12, 1.0), (.015, 2))
    A_('chrome', bx(-.39, .39, -.31, -.27, .12, .16)); A_('chrome', bx(-.39, -.36, -.31, .28, .12, 1.0)); A_('chrome', bx(.36, .39, -.31, .28, .12, 1.0))
    sl = bmesh.new(); vs = [sl.verts.new(v) for v in ((-.36, -.33, 1.0), (.36, -.33, 1.0), (.36, -.2, 1.12), (-.36, -.2, 1.12))]; sl.faces.new(vs)   # Bedienpult schräg
    ex = bmesh.ops.extrude_face_region(sl, geom=sl.faces[:]); bmesh.ops.translate(sl, vec=(0, 0, -.06), verts=[v for v in ex['geom'] if isinstance(v, bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(sl, faces=sl.faces)
    A_('est_black', sl)
    for k, (bxx, m) in enumerate(((-.24, 'est_ball_r'), (-.1, 'est_ball_y'), (.04, 'est_ball_g'), (.2, 'est_ball_w'))):
        b = cyl(.028, .02, at=(bxx, -.27, 1.06), seg=10); b.transform(Matrix.Translation((0, 0, 0))); A_(m, b)
    # Oberteil mit Walzenfenster: Gehäuse um die Öffnung, dunkle Rückwand, Trennstege, Chromrahmen, Scheibe
    A_('est_slot', bx(-.38, .38, .0, .28, 1.0, 1.62), (.015, 2))
    for b_ in (bx(-.38, -.24, -.2, .0, 1.0, 1.62), bx(.24, .38, -.2, .0, 1.0, 1.62), bx(-.24, .24, -.2, .0, 1.0, 1.16), bx(-.24, .24, -.2, .0, 1.44, 1.62)): A_('est_slot', b_, (.006, 1))
    A_('est_black', bx(-.24, .24, -.01, .0, 1.16, 1.44))
    for dx_ in (-.08, .08): A_('chrome', bx(dx_ - .006, dx_ + .006, -.19, -.01, 1.16, 1.44))
    for b_ in (bx(-.27, -.24, -.215, -.2, 1.13, 1.47), bx(.24, .27, -.215, -.2, 1.13, 1.47), bx(-.24, .24, -.215, -.2, 1.13, 1.16), bx(-.24, .24, -.215, -.2, 1.44, 1.47)): A_('chrome', b_, (.003, 1))
    A_('est_gold', bx(-.24, .24, -.205, -.198, 1.296, 1.304))                     # Gewinnlinie
    A_('glass', bx(-.24, .24, -.218, -.214, 1.16, 1.44))
    A_('est_led', bx(-.24, .24, -.2, -.19, 1.44, 1.45))
    A_('screen', bx(-.3, .3, -.205, -.2, 1.5, 1.6))
    A_('est_slot', cyl(.34, .76, at=(-.38, -.04, 1.75), seg=16, axis='X'), (.01, 1))         # Aufsatz (Rückseite 2 cm vor der Wand)
    A_('chrome', cyl(.35, .02, at=(-.39, -.04, 1.75), seg=16, axis='X')); A_('chrome', cyl(.35, .02, at=(.37, -.04, 1.75), seg=16, axis='X'))
    A_('est_slot', bx(-.38, .38, -.2, .28, 1.62, 1.75))
    t = text_bm('JACKPOT', .1, .62); t.transform(Matrix.Translation((0, -.39, 1.86)) @ TXT_FRONT); A_('est_neon_g', t)
    for sx_ in (-.4, .4):
        for k in range(9): a = pi * (.15 + .8 * k / 8); A_('est_led', ico(.016, (sx_, -.04 + .32 * math.cos(a), 1.75 + .32 * math.sin(a)), 1, k, 0))
    A_('chrome', bx(-.2, .2, -.33, -.24, .5, .56), (.006, 1)); A_('chrome', bx(-.2, .2, -.33, -.31, .56, .62)); A_('est_black', bx(-.08, .08, -.282, -.278, .85, .95))
    A_('est_gold', cyl(.012, .003, at=(-.1, -.3, .563), seg=8)); A_('est_gold', cyl(.012, .003, at=(.05, -.32, .563), seg=8))
    A_('chrome', cyl(.05, .1, at=(.38, 0, 1.2), seg=10, axis='X'))
    if not live:
        for k in range(3): A_(('est_ball_w', 'est_ball_w', 'est_ball_w')[k], cyl(.07, .14, at=(-.21 + k * .15 - .07, -.1, 1.3), seg=12, axis='X'))
        A_('chrome', tube((.43, 0, 1.2), (.43, -.05, 1.62), .014, 6)); A_('est_ball_r', ico(.045, (.43, -.05, 1.66), 2, 3, 0))
    pe(); scol(G, f'slot_{int(-cx * 10)}', cx - .42, cx + .48, SY_ - .33, SY_ + .3, 0, 2.15)
    MARKS.append((G, f'm_slot_{0 if live else 1}', (cx, SY_ - .75, 0), pi, {'live': 1 if live else 0}))
    if live:
        SYM = ['est_ball_r', 'est_ball_y', 'hazard_k', 'est_gold', 'est_ball_g', 'est_ball_w']
        for k in range(3):
            xr = cx - .16 + k * .16; items = [('est_ball_w', cyl(.075, .13, at=(xr - .065, SY_ - .1, 1.3), seg=12, axis='X'))]
            for j in range(6):
                a = j * pi / 3; c = Vector((xr, SY_ - .1 - math.sin(a) * .077, 1.3 + math.cos(a) * .077))
                b = bx(-.04, .04, -.003, .003, -.025, .025); b.transform(Matrix.Translation(c) @ Matrix.Rotation(-a, 4, 'X')); items.append((SYM[(j + k * 2) % 6], b))
            P(G, f'slot_reel_{k}', items, (xr, SY_ - .1, 1.3), {'part': f'slot_reel_{k}', 'axis': 'x', 'kind': 'slot_reel'})
        lv = [('chrome', tube((cx + .43, SY_, 1.2), (cx + .43, SY_ - .05, 1.62), .014, 6)), ('est_ball_r', ico(.045, (cx + .43, SY_ - .05, 1.66), 2, 3, 0))]
        P(G, 'slot_lever', lv, (cx + .43, SY_, 1.2), {'part': 'slot_lever', 'axis': 'x', 'pull': .9, 'kind': 'slot_lever'})
for k, x in enumerate(SLOTS_X): slot_machine(x, k == 0)
# --- Jukebox (Bogen mit Leuchtstreifen, Chromgrill, Plattenfenster)
JX, JY = -23.0, LIYN - .35
pb(G, 'jukebox')
add(G, 'est_walnut', bx(JX - .45, JX + .45, JY - .3, JY + .3, 0, 1.1), (.02, 2))
add(G, 'est_walnut', cyl(.45, .6, at=(JX, JY - .3, 1.1), seg=16, axis='Y'), (.01, 1))
for k, m in enumerate(('est_ball_r', 'est_neon_g', 'est_ball_b')):
    r = .42 - k * .06; add(G, m, torus(r, .018, at=(JX, JY - .31, 1.1), seg=20, seg2=4, axis='Y'))
add(G, 'glass', bx(JX - .3, JX + .3, JY - .31, JY - .3, 1.05, 1.35)); add(G, 'est_backlit', bx(JX - .28, JX + .28, JY - .29, JY - .28, 1.07, 1.33))
for k in range(9): add(G, 'chrome', bx(JX - .32, JX + .32, JY - .315, JY - .3, .25 + k * .07, .28 + k * .07))
for x in (JX - .42, JX + .42): add(G, 'est_neon_g', bx(x - .015, x + .015, JY - .31, JY - .29, .1, 1.1))
pe(); scol(G, 'jukebox', JX - .46, JX + .46, JY - .31, JY + .31, 0, 1.6)
LIGHTS.append((G, 'light_lounge_juke', (JX, JY - .6, 1.0), '#ff7a3a', 25, 'point', None))

# --- Sitzecke (Ostseite): Teppich, Chesterfield-Sofa, 2 Clubsessel, Couchtisch mit Karaffe, Fernseher an der Ostwand, Lowboard, Stehlampe
RX0, RX1, RY0, RY1 = -21.0, -15.4, -33.6, -28.6
add(G, 'est_rug', fquad(RX0, RX1, RY0, RY1, .026)); add(G, 'est_rug_b', fquad(RX0 + .15, RX1 - .15, RY0 + .15, RY1 - .15, .027))
add(G, 'est_rug', fquad(RX0 + .22, RX1 - .22, RY0 + .22, RY1 - .22, .028))
add(G, 'est_rug_b', fquad((RX0 + RX1) / 2 - .4, (RX0 + RX1) / 2 + .4, (RY0 + RY1) / 2 - .4, (RY0 + RY1) / 2 + .4, .029))   # Medaillon
TVY = (RY0 + RY1) / 2
def chesterfield(cx, cy, rz, w, name, seats=3):
    """Chesterfield (Front lokal +y): Sockel, Sitzpolster, Rückenlehne mit Knöpfen, Rollarmlehnen, Messingfüße."""
    M4 = Matrix.Translation((cx, cy, 0)) @ Matrix.Rotation(rz, 4, 'Z'); d = .95; pb(G, name)
    def A_(m, b, bev=None): b.transform(M4); add(G, m, b, bev)
    A_('est_leather', bx(-w / 2, w / 2, -d / 2, d / 2, .12, .42), (.03, 2))
    for k in range(seats):
        x0 = -w / 2 + .22 + k * (w - .44) / seats; A_('est_leather', bx(x0 + .01, x0 + (w - .44) / seats - .01, -d / 2 + .05, d / 2 - .02, .42, .56), (.05, 3))
    A_('est_leather', bx(-w / 2, w / 2, -d / 2, -d / 2 + .22, .42, .86), (.05, 3))
    for i in range(int(w / .16)):
        for j in range(3):
            x = -w / 2 + .3 + i * .16 + (.08 if j % 2 else 0)
            if x < w / 2 - .3: A_('est_leather_k', ico(.012, (x, -d / 2 + .225, .55 + j * .1), 1, i * 3 + j, 0))
    for sx_ in (-1, 1):
        A_('est_leather', bx(min(sx_ * w / 2, sx_ * (w / 2 - .22)), max(sx_ * w / 2, sx_ * (w / 2 - .22)), -d / 2, d / 2, .12, .62), (.04, 2))
        A_('est_leather', cyl(.13, d, at=(sx_ * (w / 2 - .11), -d / 2, .64), seg=12, axis='Y'), (.01, 1))
    for sx_ in (-1, 1):
        for sy_ in (-1, 1): A_('est_brass', cyl(.03, .12, at=(sx_ * (w / 2 - .08), sy_ * (d / 2 - .08), 0), seg=8, r2=.02))
    c0 = M4 @ Vector((-w / 2, -d / 2, 0)); c1 = M4 @ Vector((w / 2, d / 2, 0))
    pe(); scol(G, name, min(c0.x, c1.x), max(c0.x, c1.x), min(c0.y, c1.y), max(c0.y, c1.y), 0, .9)
    return M4
chesterfield(-19.85, TVY, -pi / 2, 2.6, 'sofa')                                  # Front nach +x (zum Fernseher)
for k, (cy, rz) in enumerate(((RY0 + .65, 0.0), (RY1 - .65, pi))):
    chesterfield(-17.6, cy, rz, 1.05, f'armchair_{k}', seats=1)
CTX, CTY = -18.15, TVY                                                           # Couchtisch
pb(G, 'coffeetable')
add(G, 'est_walnut', bx(CTX - .35, CTX + .35, CTY - .6, CTY + .6, .02, .08), (.01, 1))
for sx_ in (-1, 1):
    for sy_ in (-1, 1): add(G, 'est_brass', bx(CTX + sx_ * .33 - .015, CTX + sx_ * .33 + .015, CTY + sy_ * .58 - .015, CTY + sy_ * .58 + .015, .08, .42))
add(G, 'est_brass', bx(CTX - .36, CTX + .36, CTY - .61, CTY + .61, .42, .44)); add(G, 'glass', bx(CTX - .34, CTX + .34, CTY - .59, CTY + .59, .44, .455))
add(G, 'est_bot_c', cyl(.06, .16, at=(CTX - .1, CTY + .2, .455), seg=10)); add(G, 'est_bot_c', ico(.06, (CTX - .1, CTY + .2, .62), 1, 5, 0)); add(G, 'est_bot_a', cyl(.055, .08, at=(CTX - .1, CTY + .2, .46), seg=10))
for k in range(2): add(G, 'est_bot_c', cyl(.035, .08, at=(CTX + .1 + k * .1, CTY + .05, .455), seg=8)); add(G, 'est_bot_a', cyl(.032, .03, at=(CTX + .1 + k * .1, CTY + .05, .46), seg=8))
add(G, 'hazard_k', cyl(.08, .03, at=(CTX + .05, CTY - .3, .455), seg=12)); add(G, 'est_walnut', tube((CTX + .02, CTY - .32, .49), (CTX + .14, CTY - .26, .49), .01, 6))
add(G, 'sign_red', bx(CTX - .2, CTX + .05, CTY - .45, CTY - .25, .455, .49), (.004, 1))
pe(); scol(G, 'coffeetable', CTX - .37, CTX + .37, CTY - .62, CTY + .62, 0, .46)
TVX = LIX1                                                                      # Fernseher (Ostwand), Lowboard
pb(G, 'tv')
add(G, 'est_black', bx(TVX - .07, TVX - .01, TVY - 1.22, TVY + 1.22, 1.1, 2.45), (.006, 1)); add(G, 'est_tv', bx(TVX - .072, TVX - .07, TVY - 1.18, TVY + 1.18, 1.14, 2.41))
MARKS.append((G, 'm_tv', (TVX - .075, TVY, 1.775), -pi / 2, {'w': 2.36, 'h': 1.27}))
add(G, 'est_walnut', bx(TVX - .48, TVX - .01, TVY - 1.6, TVY + 1.6, .1, .52), (.01, 1)); add(G, 'est_black', bx(TVX - .46, TVX - .03, TVY - 1.58, TVY + 1.58, .02, .1))
for k in range(4): y = TVY - 1.55 + k * .78; add(G, 'est_walnut', bx(TVX - .49, TVX - .48, y + .02, y + .74, .14, .48), (.004, 1)); add(G, 'est_brass', bx(TVX - .5, TVX - .49, y + .33, y + .43, .44, .45))
add(G, 'est_black', bx(TVX - .25, TVX - .1, TVY - .5, TVY + .5, .52, .6), (.008, 1))
pe(); scol(G, 'tvconsole', TVX - .5, TVX, TVY - 1.6, TVY + 1.6, 0, .6)
FLX, FLY = -20.55, RY0 - .25                                                    # Stehlampe
pb(G, 'floorlamp')
add(G, 'est_brass', cyl(.16, .03, at=(FLX, FLY, .02), seg=14)); add(G, 'est_brass', cyl(.015, 1.5, at=(FLX, FLY, .05), seg=6))
add(G, 'paper', cyl(.22, .3, at=(FLX, FLY, 1.45), seg=14, r2=.15)); add(G, 'est_led', cyl(.13, .005, at=(FLX, FLY, 1.46), seg=10))
pe(); scol(G, 'floorlamp', FLX - .17, FLX + .17, FLY - .17, FLY + .17, 0, 1.75)
LIGHTS.append((G, 'light_lounge_floor', (FLX, FLY, 1.5), '#ffd08a', 45, 'point', None))
LIGHTS.append((G, 'light_lounge_sofa', (-18.0, TVY, LGH - .3), '#ffd49a', 140, 'point', None))
# --- Trophäenwand (Südwand x −22,2…−15,4): Nussbaum-Paneel, 6 Nischen mit grünem Samt, LED, Messingrahmen + Plakette; Marken troph_<id>
TROPH = [('kestrel', 0, 0), ('vexp9', 1, 0), ('brute', 2, 0), ('reaper', 0, 1), ('longshot', 1, 1), ('anvil', 2, 1)]
TW0, TW1 = -22.2, -15.4; TCW = (TW1 - TW0) / 3
pb(G, 'trophywall')
add(G, 'est_walnut', bx(TW0, TW1, LIYS + .01, LIYS + .07, .7, 2.95), (.01, 1))
add(G, 'est_walnut', bx(TW0 - .05, TW1 + .05, LIYS + .01, LIYS + .12, 2.92, 3.02), (.01, 1)); add(G, 'est_walnut', bx(TW0 - .05, TW1 + .05, LIYS + .01, LIYS + .12, .64, .72), (.01, 1))
for wid, col_, row in TROPH:
    cx = TW0 + TCW * (col_ + .5); z0, z1 = (.95, 1.65) if row == 0 else (1.95, 2.65)
    a, b = cx - TCW / 2 + .14, cx + TCW / 2 - .14
    add(G, 'est_felt', bx(a, b, LIYS + .07, LIYS + .075, z0, z1))
    for bm in (bx(a - .04, a, LIYS + .07, LIYS + .2, z0 - .04, z1 + .04), bx(b, b + .04, LIYS + .07, LIYS + .2, z0 - .04, z1 + .04),
               bx(a, b, LIYS + .07, LIYS + .2, z0 - .04, z0), bx(a, b, LIYS + .07, LIYS + .2, z1, z1 + .04)):
        add(G, 'est_brass', bm, (.004, 1))
    add(G, 'est_led', bx(a + .05, b - .05, LIYS + .12, LIYS + .16, z1 - .015, z1 - .005))
    add(G, 'glass', bx(a, b, LIYS + .195, LIYS + .2, z0, z1))
    for sx_ in (-.35, .35): add(G, 'est_brass', bx(cx + sx_ - .015, cx + sx_ + .015, LIYS + .075, LIYS + .12, (z0 + z1) / 2 - .06, (z0 + z1) / 2 - .03))
    add(G, 'est_brass', bx(cx - .22, cx + .22, LIYS + .07, LIYS + .085, z0 - .2, z0 - .09), (.003, 1))
    MARKS.append((G, f'troph_{wid}', (cx, LIYS + .13, (z0 + z1) / 2), pi, {'w': round(b - a, 3), 'h': round(z1 - z0, 3), 'weapon': wid}))
pe(); scol(G, 'trophywall', TW0, TW1, LIYS, LIYS + .2, 0, 3.0)
for k in range(3):                                                              # Bilderleuchten
    cx = TW0 + TCW * (k + .5); add(G, 'est_brass', tube((cx, LIYS + .07, 2.82), (cx, LIYS + .3, 2.76), .01, 6)); add(G, 'est_brass', cyl(.03, .5, at=(cx - .25, LIYS + .3, 2.72), seg=8, axis='X'))
    add(G, 'est_led', bx(cx - .23, cx + .23, LIYS + .28, LIYS + .32, 2.69, 2.7))
LIGHTS.append((G, 'light_lounge_troph', (-18.8, LIYS + .9, 2.9), '#fff0d0', 18, 'spot', (-18.8, LIYS, 1.8)))
t = text_bm('HALL OF FAME', .075, 3.0); t.transform(Matrix.Translation((-18.8, LIYS + .125, 2.935)) @ Matrix.Rotation(pi, 4, 'Z') @ TXT_FRONT); add(G, 'est_brass', t)
# --- Pflanzen, Humidor-Schrank, Garderobe
def plant(x, y, h, seed, avoid=None):
    pr = random.Random(seed); pb(G, f'plant_{seed}')
    add(G, 'est_black', cyl(.24, .5, at=(x, y, .02), seg=12, r2=.2), (.01, 1)); add(G, 'est_brass', cyl(.245, .03, at=(x, y, .5), seg=12)); add(G, 'hall_soil', cyl(.21, .01, at=(x, y, .5), seg=12))
    add(G, 'hall_bark', tube((x, y, .5), (x + pr.uniform(-.1, .1), y + pr.uniform(-.1, .1), h), .03, 5))
    for k in range(9):
        a = k * 2 * pi / 9 + pr.uniform(-.2, .2); L = pr.uniform(.45, .7); p0 = Vector((x, y, h)); d = Vector((math.cos(a), math.sin(a), pr.uniform(-.1, .35))).normalized()
        n = d.cross(Vector((0, 0, 1))).normalized(); tip = p0 + d * L + Vector((0, 0, -.3 * L))
        def bad_(q): return not (LIX0 + .1 < q.x < LIX1 - .1 and LIYS + .1 < q.y < LIYN - .1) or (avoid and avoid[0] - .14 < q.x < avoid[1] + .14 and avoid[2] - .14 < q.y < avoid[3] + .14)
        while L > .12 and (bad_(tip) or bad_(p0 + d * L * .5)):
            L *= .8; tip = p0 + d * L + Vector((0, 0, -.3 * L))                  # Blätter nicht in die Wand
        b = bmesh.new(); vs = [b.verts.new(p0), b.verts.new(p0 + d * L * .5 + n * .1), b.verts.new(tip), b.verts.new(p0 + d * L * .5 - n * .1)]; b.faces.new(vs)
        b2 = b.copy(); bmesh.ops.reverse_faces(b2, faces=b2.faces); add(G, 'hall_leaf_a' if k % 2 else 'hall_ivy', b); add(G, 'hall_leaf_a' if k % 2 else 'hall_ivy', b2)
    pe(); scol(G, f'plant_{seed}', x - .25, x + .25, y - .25, y + .25, 0, 1.0)
plant(LIX1 - .45, LIYN - .5, 1.55, 1); plant(LIX1 - .3, LIYS + .45, 1.4, 2, avoid=(TW0, TW1, LIYS + .21, LIYS + 1.2)); plant(-23.05, LIYS + .4, 1.5, 3, avoid=(TW0, TW1, LIYS + .21, LIYS + 1.2))
plant(LDX1 + .35, LIYN - .45, 1.35, 4, avoid=(LDX0 - .05, LDX1 + .05, LGYN - 2.2, LGYN - WT))
HUX, HUY = -14.85 - .3, -28.5                                                    # Humidor-Schrank (Ostwand nördlich vom Fernseher)
pb(G, 'humidor')
add(G, 'est_walnut', bx(HUX - .25, HUX + .25, HUY - .4, HUY + .4, .02, 1.7), (.012, 1)); add(G, 'glass', bx(HUX - .26, HUX - .25, HUY - .33, HUY + .33, .4, 1.6))
for z in (.6, .95, 1.3):
    add(G, 'est_walnut', bx(HUX - .2, HUX + .2, HUY - .35, HUY + .35, z, z + .02))
    for j in range(6): add(G, 'est_walnut', bx(HUX - .18, HUX + .02, HUY - .3 + j * .1, HUY - .22 + j * .1, z + .02, z + .07), (.003, 1))
add(G, 'est_brass', bx(HUX - .28, HUX - .26, HUY + .2, HUY + .25, .9, 1.1)); add(G, 'screen', bx(HUX - .265, HUX - .26, HUY - .1, HUY + .1, 1.62, 1.67))
pe(); scol(G, 'humidor', HUX - .28, HUX + .25, HUY - .4, HUY + .4, 0, 1.7)
LIGHTS.append((G, 'light_lounge_entry', (-25.2, LIYN - 1.6, LGH - .3), '#ffd49a', 110, 'point', None))
LIGHTS.append((G, 'light_lounge_slots', (-27.6, LIYN - .9, LGH - .4), '#ffb88a', 70, 'point', None))

# --- Ausbau Lounge (Leon 04.12.2026: „mehr Details“): Kassettendecke, Kronleuchter, Pokertisch, Bilder, Vorhänge, Garderobe, Wanduhr, Wandleuchten, Beistelltische
log('Lounge Ausbau')
LS = .01                                                                          # grüne Wandschicht (Wandstücke oberhalb 1,13 m sitzen davor)
BXS, BYS = [-31.85, -27.55, -23.25, -18.95], [-31.8, -28.2]                       # Balken zwischen den Spot-Feldern
ZB0, ZB1 = LGH - .36, LGH - .02
for x in BXS:
    add(G, 'est_walnut', bx(x - .12, x + .12, LIYS, LIYN, ZB0, ZB1), (.012, 1)); add(G, 'est_brass', bx(x - .02, x + .02, LIYS + .02, LIYN - .02, ZB0 - .006, ZB0))
    for y in (LIYS + .002, LIYN - .062): add(G, 'est_walnut', bx(x - .16, x + .16, y, y + .06, ZB0 - .12, ZB0 + .05), (.01, 1))      # Konsolen an der Wand
xs_ = [LIX0] + BXS + [LIX1]
for y in BYS:
    for a, b in zip(xs_, xs_[1:]):
        a2, b2 = a + (.12 if a != LIX0 else 0), b - (.12 if b != LIX1 else 0)
        add(G, 'est_walnut', bx(a2, b2, y - .12, y + .12, ZB0 + .02, ZB1), (.012, 1)); add(G, 'est_brass', bx(a2 + .02, b2 - .02, y - .02, y + .02, ZB0 + .014, ZB0 + .02))
ys_ = [LIYS] + BYS + [LIYN]
for a, b in zip(xs_, xs_[1:]):                                                    # Profilleiste in jeder Kassette
    for c, d in zip(ys_, ys_[1:]):
        a2, b2, c2, d2 = a + (.12 if a != LIX0 else .08), b - (.12 if b != LIX1 else .08), c + (.12 if c != LIYS else .08), d - (.12 if d != LIYN else .08)
        for bm_ in (bx(a2, b2, c2, c2 + .04, ZB1 - .05, ZB1), bx(a2, b2, d2 - .04, d2, ZB1 - .05, ZB1), bx(a2, a2 + .04, c2 + .04, d2 - .04, ZB1 - .05, ZB1), bx(b2 - .04, b2, c2 + .04, d2 - .04, ZB1 - .05, ZB1)):
            add(G, 'est_walnut', bm_, (.006, 1))
# Kronleuchter im Eingangsfeld: Baldachin, Kette, Schaft, zwei Arm-Kränze mit Kerzen, Kristallbehang
CHX, CHY = -25.4, -26.35
add(G, 'est_brass', cyl(.15, .05, at=(CHX, CHY, LGH - .07), seg=14, r2=.08), (.006, 1))
for k in range(9): add(G, 'est_brass', torus(.025, .006, at=(CHX, CHY, LGH - .1 - k * .055), seg=8, seg2=3, axis='X' if k % 2 else 'Y'))
add(G, 'est_brass', cyl(.03, .4, at=(CHX, CHY, 3.2), seg=10)); add(G, 'est_brass', ico(.08, (CHX, CHY, 3.28), 2, 5, 0)); add(G, 'est_brass', cyl(.1, .06, at=(CHX, CHY, 3.12), seg=12, r2=.03))
add(G, 'est_brass', cyl(.02, .12, at=(CHX, CHY, 3.0), seg=8, r2=.002)); add(G, 'est_crystal', ico(.035, (CHX, CHY, 2.98), 1, 3, .1, 1.6))
for tier, (n, r, z) in enumerate(((8, .5, 3.24), (6, .3, 3.5))):
    for k in range(n):
        a = k * 2 * pi / n + tier * .3; ca, sa = math.cos(a), math.sin(a)
        p0 = Vector((CHX + ca * .05, CHY + sa * .05, z + .06)); p1 = Vector((CHX + ca * r * .7, CHY + sa * r * .7, z - .06)); p2 = Vector((CHX + ca * r, CHY + sa * r, z + .04))
        add(G, 'est_brass', tube(p0, p1, .012, 6)); add(G, 'est_brass', tube(p1, p2, .012, 6))
        add(G, 'est_brass', cyl(.045, .03, at=(p2.x, p2.y, p2.z), seg=10, r2=.03)); add(G, 'paint_w', cyl(.015, .1, at=(p2.x, p2.y, p2.z + .03), seg=8)); add(G, 'est_led', ico(.02, (p2.x, p2.y, p2.z + .15), 1, k, 0, 1.6))
        for j in range(2): add(G, 'est_crystal', ico(.018, (p1.x + ca * j * .08, p1.y + sa * j * .08, p1.z - .07 - j * .03), 1, k * 3 + j, .1, 1.8))
    add(G, 'est_crystal', torus(r * .72, .008, at=(CHX, CHY, z - .1), seg=20, seg2=3, axis='Z'))
LIGHTS.append((G, 'light_lounge_chandelier', (CHX, CHY, 3.1), '#ffd9a0', 170, 'point', None))
# Pokertisch (achteckig, Filz, Lederrand, Chips, Karten) mit 6 Stühlen, grüner Pendelleuchte, Teppich
PKX, PKY = -29.3, -30.0
add(G, 'est_rug_b', fquad(PKX - 1.35, PKX + 1.35, PKY - 1.35, PKY + 1.35, .026)); add(G, 'est_rug', fquad(PKX - 1.22, PKX + 1.22, PKY - 1.22, PKY + 1.22, .027))
add(G, 'est_rug_b', fquad(PKX - 1.12, PKX + 1.12, PKY - 1.12, PKY - 1.08, .028)); add(G, 'est_rug_b', fquad(PKX - 1.12, PKX + 1.12, PKY + 1.08, PKY + 1.12, .028))
pb(G, 'poker')
add(G, 'est_walnut', cyl(.4, .08, at=(PKX, PKY, .02), seg=8, r2=.3), (.01, 1)); add(G, 'est_walnut', cyl(.11, .6, at=(PKX, PKY, .1), seg=10), (.006, 1))
add(G, 'est_brass', cyl(.115, .03, at=(PKX, PKY, .2), seg=10)); add(G, 'est_walnut', cyl(.3, .06, at=(PKX, PKY, .66), seg=8, r2=.6), (.006, 1))
add(G, 'est_walnut', cyl(.62, .06, at=(PKX, PKY, .72), seg=8), (.012, 1)); add(G, 'est_felt', cyl(.5, .012, at=(PKX, PKY, .775), seg=8))
add(G, 'est_leather_k', torus(.56, .045, at=(PKX, PKY, .8), seg=8, seg2=6, axis='Z'))
pk = random.Random(91); CHIPS = ('est_ball_r', 'est_ball_b', 'paint_w', 'hazard_k', 'est_ball_g')
for k in range(6):
    a = pi / 6 + k * pi / 3
    for j in range(pk.randint(2, 4)):
        cx_ = PKX + math.cos(a) * .4 + math.cos(a + pi / 2) * (j - 1.5) * .045; cy_ = PKY + math.sin(a) * .4 + math.sin(a + pi / 2) * (j - 1.5) * .045
        add(G, CHIPS[(k + j) % 5], cyl(.02, .006 * pk.randint(3, 9), at=(cx_, cy_, .787), seg=10))
    cx_, cy_ = PKX + math.cos(a) * .3, PKY + math.sin(a) * .3
    add(G, 'paint_w', xf(bx(-.03, .03, -.045, .045, .787, .79), a + .2, (cx_, cy_, 0))); add(G, 'sign_red', xf(bx(-.03, .03, -.045, .045, .79, .792), a - .1, (cx_ + .02, cy_, 0)))
for k in range(5): add(G, 'paint_w', xf(bx(-.03, .03, -.045, .045, .787, .79), pi / 2, (PKX - .2 + k * .1, PKY, 0)))
add(G, 'sign_red', bx(PKX + .25, PKX + .31, PKY - .2, PKY - .11, .787, .81)); add(G, 'paint_w', cyl(.025, .006, at=(PKX - .25, PKY + .15, .787), seg=12))
for k in range(5): add(G, CHIPS[k], cyl(.02, .04 + k * .008, at=(PKX + .05 + (k % 3) * .045, PKY + .12 + (k // 3) * .045, .787), seg=10))   # Pot
pe(); scol(G, 'poker', PKX - .5, PKX + .5, PKY - .5, PKY + .5, 0, .86)
def chair(x, y, rz, name):
    """Clubstuhl: Nussbaumgestell, Cognac-Leder, gesteppter Rücken, Messingschuhe (Front lokal −y)."""
    pb(G, name); A = LA(G, (x, y, 0), rz)
    for sx in (-.19, .19):
        for sy in (-.19, .19): A('est_walnut', cyl(.022, .45, at=(sx, sy, 0), seg=8, r2=.018)); A('est_brass', cyl(.024, .03, at=(sx, sy, 0), seg=8))
    A('est_walnut', bx(-.22, .22, -.22, .22, .4, .45), (.008, 1)); A('est_leather', bx(-.22, .22, -.23, .2, .45, .53), (.03, 2))
    for sx in (-.19, .19): A('est_walnut', bx(sx - .02, sx + .02, .17, .22, .45, .98), (.006, 1))
    A('est_leather', bx(-.2, .2, .17, .23, .58, .95), (.025, 2))
    for k in range(4): A('est_leather_k', ico(.01, (-.12 + k * .08, .165, .76 + (k % 2) * .08), 1, k, 0))
    A('est_walnut', bx(-.22, .22, .17, .23, .95, .99), (.01, 1))
    pe(col=True)
for k in range(6):
    a = pi / 6 + k * pi / 3 + pk.uniform(-.05, .05); r = 1.0 + pk.uniform(0, .06)
    chair(PKX + math.cos(a) * r, PKY + math.sin(a) * r, a - pi / 2 + pk.uniform(-.12, .12), f'pchair_{k}')
add(G, 'est_bot_g', cyl(.36, .16, at=(PKX, PKY, 1.5), seg=16, r2=.14), (.006, 1)); add(G, 'est_led', cyl(.33, .005, at=(PKX, PKY, 1.497), seg=16))
add(G, 'est_brass', cyl(.37, .02, at=(PKX, PKY, 1.49), seg=16)); add(G, 'est_brass', cyl(.06, .06, at=(PKX, PKY, 1.66), seg=10))
add(G, 'hazard_k', tube((PKX, PKY, 1.72), (PKX, PKY, LGH - .02), .006, 4)); add(G, 'est_brass', cyl(.07, .03, at=(PKX, PKY, LGH - .05), seg=10))
LIGHTS.append((G, 'light_lounge_poker', (PKX, PKY, 1.4), '#fff0cf', 110, 'spot', (PKX, PKY, .78)))
# Vorhänge (Samt, Faltenwurf) mit Messingstange an allen Fenstern; am Fenster 1 rechts schmal (Spielautomat daneben)
def curtain(A, u0, u1, z0=.05, z1=3.22, d0=.06):
    n = max(4, int((u1 - u0) / .07)); n += n % 2
    pts = [(u0, -d0), (u1, -d0)] + [(u1 - (u1 - u0) * i / n, -(d0 + (.1 if i % 2 else .035))) for i in range(n + 1)]
    bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x, y, z0)) for x, y in pts])
    ex = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=(0, 0, z1 - z0), verts=[v for v in ex['geom'] if isinstance(v, bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); A('est_velvet', bm)
    A('est_brass', bx(u0 - .012, u1 + .012, -(d0 + .115), -d0 + .005, 1.08, 1.12))        # Raffband
    for k in range(int((u1 - u0) / .1) + 1): A('est_brass', torus(.022, .005, at=(u0 + .03 + k * .1, -.12, z1 + .07), seg=8, seg2=3, axis='X'))
def rod(A, u0, u1, z=3.3):
    A('est_brass', tube((u0, -.12, z), (u1, -.12, z), .016, 8)); A('est_brass', ico(.035, (u0 - .02, -.12, z), 1, 1, 0)); A('est_brass', ico(.035, (u1 + .02, -.12, z), 1, 2, 0))
    for u in (u0 + .15, u1 - .15): A('est_brass', bx(u - .02, u + .02, -.13, 0, z - .02, z + .02)); A('est_brass', cyl(.035, .012, at=(u, -.012, z), seg=10, axis='Y'))
for k, (a, b) in enumerate(LWIN):
    A = LA(G, (0, LIYN, 0), 0)
    pb(G, f'curtain_{k}l'); curtain(A, a - .32, a + .14); pe(col=True)
    pb(G, f'curtain_{k}r'); curtain(A, b - .3, b - .04) if k == 1 else curtain(A, b - .14, b + .32); pe(col=True)
    rod(A, a - .42, b + (.0 if k == 1 else .42))
A = LA(G, (LIX1, (EW[0] + EW[1]) / 2, 0), -pi / 2); hw = (EW[1] - EW[0]) / 2
pb(G, 'curtain_el'); curtain(A, -hw - .32, -hw + .14); pe(col=True)
pb(G, 'curtain_er'); curtain(A, hw - .14, hw + .32); pe(col=True)
rod(A, -hw - .42, hw + .42)
# Bilder in Goldrahmen mit Bilderleuchte
def painting(A, w, h, z0, kind, light=False, seed=0):
    fr = .075; d = -.05
    for bm_ in (bx(-w / 2 - fr, w / 2 + fr, d, 0, z0 - fr, z0), bx(-w / 2 - fr, w / 2 + fr, d, 0, z0 + h, z0 + h + fr), bx(-w / 2 - fr, -w / 2, d, 0, z0, z0 + h), bx(w / 2, w / 2 + fr, d, 0, z0, z0 + h)):
        A('est_gold', bm_, (.012, 2))
    A('est_art_cream', bx(-w / 2, w / 2, -.025, 0, z0, z0 + h))
    D = -.026; P_ = lambda pts, m, k=0: A(m, vpoly([(-w / 2 + w * u, z0 + h * v) for u, v in pts], D - .0008 * k))
    if kind == 'land':
        P_([(0, .45), (1, .45), (1, 1), (0, 1)], 'est_art_sky'); A('est_art_sun', cyl(h * .09, .002, at=(w * .22, D - .003, z0 + h * .78), seg=16, axis='Y'))
        P_([(0, .3), (.25, .62), (.45, .48), (.7, .7), (1, .42), (1, 0), (0, 0)], 'est_art_hill', 2); P_([(0, 0), (1, 0), (1, .22), (.6, .3), (.3, .18), (0, .26)], 'est_green', 3)
        P_([(.62, .22), (.66, .22), (.66, .4), (.62, .4)], 'est_art_dark', 4); P_([(.56, .36), (.72, .36), (.64, .58)], 'est_art_hill', 5)
    elif kind == 'sea':
        P_([(0, .5), (1, .5), (1, 1), (0, 1)], 'est_art_cream', 1); P_([(0, 0), (1, 0), (1, .5), (0, .5)], 'est_blue', 2)
        P_([(.35, .42), (.68, .42), (.62, .34), (.4, .34)], 'est_art_dark', 3); P_([(.5, .44), (.52, .44), (.52, .85), (.5, .85)], 'est_art_dark', 4)
        P_([(.53, .46), (.66, .46), (.53, .82)], 'paint_w', 5); P_([(.49, .48), (.4, .48), (.49, .76)], 'paint_w', 6); A('est_art_sun', cyl(h * .07, .002, at=(w * .3, D - .006, z0 + h * .75), seg=16, axis='Y'))
    elif kind == 'portrait':
        P_([(0, 0), (1, 0), (1, 1), (0, 1)], 'est_art_dark', 1); P_([(.15, 0), (.85, 0), (.78, .32), (.5, .38), (.22, .32)], 'hazard_k', 2)
        P_([(.43, .3), (.57, .3), (.5, .2)], 'paint_w', 3); P_([(.47, .29), (.53, .29), (.5, .16)], 'est_art_red', 4)
        A('est_art_cream', cyl(w * .16, .002, at=(0, D - .004, z0 + h * .56), seg=16, axis='Y')); P_([(.33, .62), (.67, .62), (.62, .78), (.38, .78)], 'est_art_dark', 5)
    else:
        rr_ = random.Random(seed)
        for k in range(6):
            u, v = rr_.uniform(0, .7), rr_.uniform(0, .7); su, sv = rr_.uniform(.15, .35), rr_.uniform(.15, .35)
            P_([(u, v), (min(1, u + su), v), (min(1, u + su), min(1, v + sv)), (u, min(1, v + sv))], rr_.choice(('est_art_red', 'est_art_sun', 'est_blue', 'est_art_dark', 'est_art_sky')), k + 1)
    A('est_brass', bx(-.12, .12, d - .006, d, z0 - fr - .06, z0 - fr - .02))
    if light:
        A('est_brass', tube((0, -.01, z0 + h + fr + .08), (0, -.24, z0 + h + fr + .02), .01, 6)); A('est_brass', cyl(.03, w * .6, at=(-w * .3, -.24, z0 + h + fr - .02), seg=8, axis='X'))
        A('est_led', bx(-w * .28, w * .28, -.255, -.225, z0 + h + fr - .047, z0 + h + fr - .044))
for name, at_, rz, w, h, z0, kind, lt in (('paint_s1', (-27.9, LIYS + LS), pi, 2.0, 1.2, 1.45, 'land', True), ('paint_s2', (-33.6, LIYS + LS), pi, 1.3, .85, 1.6, 'sea', False),
                                          ('paint_n1', (-23.0, LIYN - LS), 0, .85, .62, 2.08, 'abstract', False), ('paint_n2', (-18.8, LIYN - LS), 0, .4, .58, 1.8, 'portrait', False),
                                          ('paint_e1', (LIX1 - LS, -33.6), -pi / 2, .9, 1.2, 1.5, 'portrait', True)):
    pb(G, name); painting(LA(G, (at_[0], at_[1], 0), rz), w, h, z0, kind, lt, seed=len(name)); pe(col=True)
# Wandleuchten (Messing, Stoffschirm)
def sconce(A, z=2.25):
    A('est_brass', bx(-.05, .05, -.015, 0, z - .1, z + .1), (.006, 1)); A('est_brass', tube((0, -.015, z - .04), (0, -.18, z + .02), .01, 6))
    A('paper', cyl(.08, .16, at=(0, -.18, z + .02), seg=12, r2=.055)); A('est_led', cyl(.07, .004, at=(0, -.18, z + .025), seg=10)); A('est_brass', cyl(.083, .01, at=(0, -.18, z + .17), seg=12))
for k, (at_, rz) in enumerate((((-31.6, LIYN - LS), 0), ((LIX1 - LS, -34.45), -pi / 2), ((LIX1 - LS, -32.75), -pi / 2), ((-30.95, LIYS + LS), pi))):
    pb(G, f'sconce_{k}'); sconce(LA(G, (at_[0], at_[1], 0), rz)); pe(col=True)
    LIGHTS.append((G, f'light_lounge_sconce_{k}', (at_[0] + math.sin(rz) * .2, at_[1] - math.cos(rz) * .2, 2.35), '#ffd08a', 22, 'point', None))
# Wanduhr über der Personaltür
pb(G, 'clock_l'); wallclock(LA(G, (-29.95, LIYS + LS, 0), pi), 2.68, r=.24, rim='est_brass', face='est_art_cream', d=.06, hm=(11, 52)); pe(col=True)
# Garderobe (Westwand neben dem Bar-Durchgang): Hakenleiste, Hutablage, Mäntel, Hut, Schirmständer
pb(G, 'wardrobe')
A = LA(G, (LIX0, -25.4, 0), pi / 2)
A('est_walnut', bx(-.7, .7, -.055, -.01, 1.52, 1.72), (.008, 1)); A('est_brass', bx(-.7, .7, -.06, -.055, 1.69, 1.7))
for k in range(6):
    u = -.55 + k * .22; A('est_brass', tube((u, -.055, 1.6), (u, -.15, 1.66), .009, 6)); A('est_brass', ico(.016, (u, -.155, 1.67), 1, k, 0))
A('est_walnut', bx(-.72, .72, -.33, -.01, 1.95, 1.985), (.006, 1))
for u in (-.6, 0, .6): A('est_walnut', beam((u, -.02, 1.78), (u, -.28, 1.95), .04, .025, up=(0, 0, 1)))
A('est_leather_k', cyl(.17, .012, at=(-.3, -.17, 1.985), seg=16)); A('est_leather_k', cyl(.1, .12, at=(-.3, -.17, 1.997), seg=14, r2=.09)); A('est_velvet', cyl(.102, .025, at=(-.3, -.17, 2.0), seg=14))
for u, m in ((-.44, 'est_velvet'), (.0, 'est_art_dark')):
    A(m, prism([(u - .25, .62), (u + .25, .62), (u + .2, 1.6), (u - .2, 1.6)], .15, y=-.21), (.03, 2))
    A(m, bx(u - .05, u + .05, -.215, -.2, .95, 1.55)); A('est_leather_k', prism([(u - .12, 1.48), (u + .12, 1.48), (u + .16, 1.64), (u - .16, 1.64)], .03, y=-.235))
    for zz in (1.35, 1.15, .95): A('est_brass', cyl(.012, .006, at=(u + .025, -.218, zz), seg=8, axis='Y'))
A('est_brass', cyl(.12, .52, at=(.5, -.16, .02), seg=14), (.006, 1))
for k, (du, m) in enumerate(((-.03, 'hazard_k'), (.04, 'est_ball_m'))):
    A(m, tube((.5 + du, -.16 + du, .1), (.5 + du * 2, -.16, .95), .025, 6)); A('est_walnut', torus(.04, .01, at=(.5 + du * 2 + .04, -.16, .95), seg=10, seg2=4, axis='Y'))
pe(col=True)
# Beistelltische mit Tischlampe, Zeitschriften
def sidetable(x, y, name, lamp=True, mags=False):
    pb(G, name)
    for k in range(3):
        a = k * 2 * pi / 3; add(G, 'est_brass', tube((x + math.cos(a) * .2, y + math.sin(a) * .2, 0), (x + math.cos(a) * .1, y + math.sin(a) * .1, .52), .012, 6))
    add(G, 'est_brass', torus(.14, .008, at=(x, y, .22), seg=14, seg2=4, axis='Z')); add(G, 'est_walnut', cyl(.15, .02, at=(x, y, .2), seg=14))
    add(G, 'est_marble', cyl(.25, .035, at=(x, y, .52), seg=18), (.008, 1)); add(G, 'est_brass', cyl(.255, .01, at=(x, y, .515), seg=18))
    if lamp:
        add(G, 'est_brass', cyl(.07, .02, at=(x, y, .555), seg=12)); add(G, 'est_bot_g', ico(.09, (x, y, .66), 2, 4, 0, 1.3)); add(G, 'est_brass', cyl(.012, .25, at=(x, y, .74), seg=6))
        add(G, 'paper', cyl(.17, .2, at=(x, y, .86), seg=14, r2=.12)); add(G, 'est_led', cyl(.11, .004, at=(x, y, .9), seg=10))
        LIGHTS.append((G, f'light_lounge_{name}', (x, y, .95), '#ffd08a', 28, 'point', None))
    if mags:
        for k, m in enumerate(('paper', 'est_ball_b', 'est_art_red')): add(G, m, xf(bx(-.1, .1, -.14, .14, .555 + k * .006, .561 + k * .006), .3 * k - .2, (x + .03 * k - .05, y, 0)))
    pe(col=True)
sidetable(-19.85, -32.75, 'side_0'); sidetable(-19.85, -29.45, 'side_1', mags=True)
for k, m in enumerate(('est_art_red', 'paper', 'est_blue')):                       # Zeitschriften auf dem Couchtisch
    add(G, m, xf(bx(-.1, .1, -.14, .14, .455 + k * .006, .461 + k * .006), .25 * k - .3, (CTX - .1 + .03 * k, CTY + .42, 0)))
# Läufer im Eingang
add(G, 'est_rug_b', fquad(-25.95, -24.45, -27.6, -24.62, .026)); add(G, 'est_rug', fquad(-25.85, -24.55, -27.5, -24.7, .027))

# ================================================================ Objekte (je Gruppe eine Wurzel)
log('Objekte')
GROUPS = {'base': {}, 'old': {'until': 'lot_south'}, 'lot': {'upgrade': 'lot_south'}, 'garage': {'upgrade': 'garage3'},
          'lounge': {'upgrade': 'lounge'}, 'guard': {'upgrade': 'guardhouse'}}
ROOTS = {g: root(f'estate_{g}', kind='estate', group=g, **pr) for g, pr in GROUPS.items()}
OBJ = {}
for (grp, mat), bm in ACC.items():
    me = bpy.data.meshes.new(f'estate_{grp}_{mat}'); bm.to_mesh(me); bm.free(); me.materials.append(M(mat))
    o = bpy.data.objects.new(me.name, me); bpy.context.scene.collection.objects.link(o); o.parent = ROOTS[grp]; OBJ[(grp, mat)] = o
ACC.clear()
def col_obj(parent, name, x0, x1, y0, y1, z0, z1, off=(0, 0, 0)):
    b = bx(x0, x1, y0, y1, z0, z1); b.transform(Matrix.Translation(-Vector(off)))
    me = bpy.data.meshes.new(f'{parent.name}.col_{name}'); b.to_mesh(me); b.free(); me.materials.append(M('frame_dark'))
    c = bpy.data.objects.new(me.name, me); bpy.context.scene.collection.objects.link(c); c.parent = parent; c['col'] = 1; c.hide_render = True; c.display_type = 'WIRE'
    return c
PARTOBJ = {}
for grp, name, items, pivot, props, cols in PARTS:
    objs = [obj('_p', it[1], it[0], bev=it[2] if len(it) > 2 else None) for it in items]
    o = join(objs, f'estate.{name}'); o.data.transform(Matrix.Translation(-Vector(pivot))); o.parent = ROOTS[grp]; o.location = Vector(pivot)
    for k, v in props.items(): o[k] = v
    for i, c in enumerate(cols): col_obj(o, f'{name}_{i}', *c, off=pivot)
    PARTOBJ[name] = o

# ---------------------------------------------------------------- AO + Abnutzung
glassy = {'glass', 'est_led', 'est_backlit', 'est_neon_g', 'screen', 'hall_window_l', 'est_water', 'est_bot_g', 'est_bot_a', 'est_bot_c', 'est_bot_k'}
if NOAO:
    for o in OBJ.values(): white_ao(o)
    for o in PARTOBJ.values(): white_ao(o)
else:
    log('AO …')
    for grp in GROUPS:
        objs = [o for (g, m), o in OBJ.items() if g == grp and m not in glassy]
        if objs: bake_all(objs, dist=.8, samples=16)
    for (g, m), o in OBJ.items():
        if m in glassy: white_ao(o)
    pm = list(PARTOBJ.values())
    for o in pm: bake_ao(o, strength=.5, dist=.15, samples=16, keep=pm)
    log('AO fertig')
for (g, m), o in OBJ.items():
    if m in ('brick', 'est_clinker', 'est_render_d', 'hall_socle', 'est_booth', 'concrete_d'): wear(o, bottom=.5, amount=.18, seed=hash(m) % 97)
if ('lot', 'est_pave_d') in OBJ:
    grime(OBJ[('lot', 'est_pave_d')], [((rs.uniform(4, 15), rs.uniform(-26, -14)), rs.uniform(.5, 1.4), rs.uniform(.04, .1)) for _ in range(14)] +
          [((c, -25.5), .9, .12) for c in GBAY] + [((14.5, -15.8), 1.6, .1)])
if ('lot', 'est_pave') in OBJ:
    grime(OBJ[('lot', 'est_pave')], [((rs.uniform(-34, 1), rs.uniform(-35, -13)), rs.uniform(.5, 1.6), rs.uniform(.03, .07)) for _ in range(30)] + [((-25.2, -23.0), 1.2, .1)])
if ('garage', 'est_epoxy') in OBJ:
    grime(OBJ[('garage', 'est_epoxy')], [((c + s, -30.0), .5, .12) for c in GBAY for s in (-.8, .8)] + [((c, -28.0), .8, .08) for c in GBAY])

# ---------------------------------------------------------------- Kollision, Marken, Lichter
for grp, nm, x0, x1, y0, y1, z0, z1 in SCOL: col_obj(ROOTS[grp], nm, x0, x1, y0, y1, z0, z1)
def b2t(v): return [round(v[0], 3), round(v[2], 3), round(-v[1], 3)]
for grp, name, at_, rz, pr in MARKS: mark(name, at_, ROOTS[grp], rz, **pr)
for grp, name, at_, colr_, power, kind, aim in LIGHTS:
    pr = dict(color=colr_, power=power, kind=kind)
    if aim: pr['aim'] = json.dumps(b2t(aim)); pr['angle'] = .9
    mark(name, at_, ROOTS[grp], 0.0, **pr)

export_lib(list(ROOTS.values()), 'estate', ao=True)

# ---------------------------------------------------------------- Prüfungen
bad = []; info = []
def ov(a, b, m=0.0): return a[0] < b[1] - m and a[1] > b[0] + m and a[2] < b[3] - m and a[3] > b[2] + m
def ov3(a, b, m=0.0): return all(a[2 * i] < b[2 * i + 1] - m and a[2 * i + 1] > b[2 * i] + m for i in range(3))
def pen(a, b): return min(min(a[2 * i + 1], b[2 * i + 1]) - max(a[2 * i], b[2 * i]) for i in range(3))   # Eindringtiefe (kleinste Achse)
LANES_ = [(16.36, 76.0, yc - 1.58, yc + 1.58) for yc in (-6.0, 0.0, 6.0)]
for grp, nm, x0, x1, y0, y1, z0, z1 in SCOL:
    for L in LANES_:
        if z0 < 4.3 and ov((x0, x1, y0, y1), L): bad.append(f'{grp}/{nm} im Lkw-Fahrweg')
    if grp in ('lot', 'garage', 'lounge') and not (LX0 - .1 <= x0 and x1 <= LX1 + .1 and LY0 - .1 <= y0 and y1 <= -11.0): bad.append(f'{grp}/{nm} außerhalb des Grundstücks')
# Kollider: feste (SCOL) + Teile geschlossen; Teile offen für Freiflächen/Erreichbarkeit
GDOOR = {f'gdoor_{i}': (a, b) for i, (a, b, *_) in enumerate(DOORS_G)}
ALLC = [(g, n, (x0, x1, y0, y1, z0, z1), n) for g, n, x0, x1, y0, y1, z0, z1 in SCOL if g not in ('old', 'base')]
OPENC = []
for g, n, items, piv, props, cols in PARTS:
    for c in cols:
        ALLC.append((g, n, tuple(c), n))
        if n == 'lot_gate': OPENC.append((g, n, (c[0], c[1], c[2] - GOPEN, c[3] - GOPEN, c[4], c[5])))
        elif n.startswith('gdoor_'): OPENC.append((g, n, (c[0], c[1], piv[1] - 2.42, piv[1] - .02, piv[2] - .04, piv[2] + .04)))
        elif n.startswith('ldoor_'): OPENC.append((g, n, (piv[0] - .04, piv[0] + .04, piv[1] - (c[1] - c[0]), piv[1], c[4], c[5])))
# a) keine Kollider-Überschneidungen (Ausnahmen: Pfeiler ↔ Mauer, Rohbau-Ecken sind schon ohne Überlappung gebaut)
def _ok_pair(A, B):
    na, nb = A[1], B[1]
    if {na.split('_')[0], nb.split('_')[0]} <= {'pier', 'wall', 'gatepost'}: return True
    if {na, nb} in ({'fountain', 'fountain_c'},): return True                   # Säule steht im Becken
    return False
for i in range(len(ALLC)):
    for j in range(i + 1, len(ALLC)):
        A, B = ALLC[i], ALLC[j]
        if A[3] == B[3] or not ov3(A[2], B[2], .01) or _ok_pair(A, B): continue
        bad.append(f'Überschneidung: {A[0]}/{A[1]} ↔ {B[0]}/{B[1]} ({pen(A[2], B[2]):.3f} m)')
# b) Einrichtung steckt nicht in Wänden/Decken (Rohbau-Kollider), Eindringtiefe > 1,5 cm
SHELL = {'garage': ('gfront_', 'glintel_', 'gback', 'gwest', 'geast', 'groof'), 'lounge': ('ln_', 'ls', 'lw', 'le', 'lroof'), 'guard': ('booth',)}
SHC = [(g, n, (x0, x1, y0, y1, z0, z1)) for g, n, x0, x1, y0, y1, z0, z1 in SCOL if g in SHELL and g != 'guard' and any(n == p or (p.endswith('_') and n.startswith(p)) for p in SHELL[g])]
SHC.append(('guard', 'booth', (BX0, BX1, BY0, BY1, .15, BH)))                    # Wachhaus: echte Wand (Kollider booth = Dachüberstand)
for g, n, b in PIECES:
    for g2, n2, s in SHC:
        if g2 == g and n2 != n and ov3(b, s) and pen(b, s) > .015: bad.append(f'In der Wand: {g}/{n} steckt {pen(b, s):.3f} m in {n2}')
# Klinker-Relief: liegt am Mauerwerk (2 mm eingelassen, ≤ 9 mm vor), nicht in Öffnungen/Anbauteilen, Ziegel nicht übereinander
for k, (g, axis, fixed, a, b, z0, z1, holes) in enumerate(RELIEF):
    if any(a + .0 < h1 + .05 and b > h0 - .05 and z1 > hz0 - .05 and z0 < hz1 + .05 for h0, h1, hz0, hz1 in holes): bad.append(f'Klinker in Öffnung/Anbauteil: {g} {axis}={fixed:.2f} u={a:.2f} z={z0:.2f}')
RB = []
for g, axis, fixed, a, b, z0, z1, holes in RELIEF:
    bb = (a, b, fixed - .01, fixed + .01, z0, z1) if axis == 'x' else (fixed - .01, fixed + .01, a, b, z0, z1); RB.append((g, bb))
for g, bb in RB:
    for g2, n2, b2 in [(g_, n_, b_) for g_, n_, b_ in PIECES] + [(A[0], A[1], A[2]) for A in ALLC if not any(A[1].startswith(p) for p in ('ln_', 'ls', 'lw', 'le', 'lroof', 'wall_', 'pier_', 'gfront', 'gback', 'gwest', 'geast', 'groof', 'glintel'))]:
        if g2 == g and ov3(bb, b2, .002): bad.append(f'Klinker unter Anbauteil {g2}/{n2} bei {bb[0]:.2f},{bb[2]:.2f},{bb[4]:.2f}'); break
nrel = 0
for i in range(len(RB)):
    for j in range(i + 1, len(RB)):
        if ov3(RB[i][1], RB[j][1]): nrel += 1
if nrel: bad.append(f'{nrel} Klinker liegen übereinander (Flimmern)')
# c) Kontext: Kollider aus hall/hall2/lab/shop (Prop col); was b_hall.py im Grundstück entfernt (CUT), nur als INFO
CUT = []                                                                          # b_hall.py hat Kulisse, Bäume, Zaunstück, Kestrel-West entfernt
CTX = []; CTXC = []
for f in ('hall', 'hall2', 'lab', 'shop'):
    p_ = os.path.join(ASSETS, f + '.glb')
    if not os.path.exists(p_): info.append(f'{f}.glb fehlt – Kontextprüfung ohne {f}'); continue
    b4 = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=p_); new = [o for o in bpy.data.objects if o not in b4]; CTX += new
    bpy.context.view_layer.update()
    for o in new:
        if o.get('col') and o.type == 'MESH':
            wb = [o.matrix_world @ Vector(v) for v in o.bound_box]
            bb = (min(v.x for v in wb), max(v.x for v in wb), min(v.y for v in wb), max(v.y for v in wb), min(v.z for v in wb), max(v.z for v in wb))
            cc = ((bb[0] + bb[1]) / 2, (bb[2] + bb[3]) / 2)
            gone = any(c[0] < cc[0] < c[1] and c[2] < cc[1] < c[3] for c in CUT)
            CTXC.append((f, o.name, bb, gone))
for o in CTX:
    if o.get('col') or o.type != 'MESH': o.hide_render = True
nctx = 0
for f, n, bb, gone in CTXC:
    for A in ALLC + [(g, n_, b_, n_) for g, n_, b_ in OPENC]:
        if ov3(A[2], bb, .01):
            if gone: info.append(f'Kontext {f}/{n} (wird in b_hall.py entfernt) ↔ {A[0]}/{A[1]}')
            else: bad.append(f'Überschneidung mit {f}.glb: {n} ↔ {A[0]}/{A[1]} ({pen(A[2], bb):.3f} m)'); nctx += 1
# d) Freiflächen (Kollider + Einrichtung, offene Türen/Tor zählen mit)
Z = []                                                                            # (Name, Box, erlaubte Namen)
Z.append(('Tor/Vorfahrt', (LX1 - 4.0, LX1 + 2.0, GY0 + .1, GY1 - .1, 0, 2.5), ('lot_gate',)))
for i, (a, b, *_) in enumerate(DOORS_G):
    c = GBAY[i]
    Z.append((f'Stellplatz {i}', (c - 1.05, c + 1.05, -33.4, -28.6, .06, 2.3), ()))
    Z.append((f'Ausfahrt {i}', (a, b, -28.65, GYN + 3.0, .06, 2.3), (f'gdoor_{i}',)))
Z.append(('Lounge-Eingang außen', (LDX0 - .3, LDX1 + .3, LGYN + .05, LGYN + 2.0, .06, 2.5), ('ldoor_l', 'ldoor_r')))
Z.append(('Lounge-Eingang innen', (LDX0 - .05, LDX1 + .05, LGYN - 2.2, LGYN - WT, .06, 2.5), ('ldoor_l', 'ldoor_r')))
Z.append(('Gang hinter der Bar', (BBX1 + .06, BCX0 - .11, BCY0, LIYN - .25, .06, 2.0), ()))
Z.append(('Queue-Freiraum', (PX_ - PL / 2 - 1.3, PX_ + PL / 2 + 1.3, PY_ - PW / 2 - 1.3, PY_ + PW / 2 + 1.3, .06, 1.4), ('pool',)))
Z.append(('Sofa ↔ TV', (-19.3, TVX - .5, TVY - 1.18, TVY + 1.18, .9, 2.45), ()))           # Blickhöhe sitzend ~1,1 m
Z.append(('Trophäenwand', (TW0, TW1, LIYS + .21, LIYS + 1.2, .06, 2.5), ()))
for k, cx in enumerate(SLOTS_X): Z.append((f'Automat {k}', (cx - .45, cx + .48, SY_ - 1.35, SY_ - .41, .06, 2.0), ()))   # Aufsatz ragt 6 cm über die Front
Z.append(('Personaltür', (-30.4, -29.5, LIYS, LIYS + 1.0, .06, 2.2), ()))
Z.append(('Vorfeld door_lot', (DLOT[0], DLOT[1], DLOT[2], DLOT[3], .06, 2.5), ()))
ZB = [(A[0], A[1], A[2]) for A in ALLC] + OPENC + [(g, n, tuple(b)) for g, n, b in PIECES] + [(f, n, bb) for f, n, bb, gone in CTXC if not gone]
for zn, zb, allow in Z:
    for g, n, b in ZB:
        if n in allow or not ov3(b, zb, .01): continue
        bad.append(f'Freifläche {zn}: {g}/{n} im Weg')
# Garagentore: Schwenkbereich (Viertelkreis um die Torachse) frei
for g, n, items, piv, props, cols in PARTS:
    if not n.startswith('gdoor_'): continue
    a, b = GDOOR[n]; py, pz, R_ = piv[1], piv[2], 2.44
    for g2, n2, bb in [(A[0], A[1], A[2]) for A in ALLC] + [(g_, n_, tuple(b_)) for g_, n_, b_ in PIECES]:
        if n2 == n or n2.startswith(('gfront', 'glintel', 'gdoor_rig')) or bb[1] <= a + .01 or bb[0] >= b - .01: continue
        qy0, qy1, qz0, qz1 = bb[2], min(bb[3], py), bb[4], min(bb[5], pz)
        if qy0 >= qy1 or qz0 >= qz1: continue
        dy, dz = py - min(max(py, qy0), qy1), pz - min(max(pz, qz0), qz1)
        if math.hypot(dy, dz) < R_: bad.append(f'Garagentor {n} schwenkt durch {g2}/{n2}')
# e) Erreichbarkeit: Spieler r = 0,3 m auf 0,1-m-Raster, Hindernisse = Kollider unter 1,8 m (Tor/Türen offen), Start am Tor
import numpy as np
from collections import deque
GX_0, GX_1, GY_0, GY_1, CS = -37.5, 45.0, -37.0, 14.0, .1
NX, NY = int(round((GX_1 - GX_0) / CS)), int(round((GY_1 - GY_0) / CS))
occ = np.zeros((NX, NY), bool)
OPN = {o[1] for o in OPENC}
OBST = [(A[0], A[1], A[2]) for A in ALLC if A[1] not in OPN] + OPENC + [(f, n, bb) for f, n, bb, gone in CTXC if not gone]
for g, n, b in OBST:
    if not (b[4] < 1.8 and b[5] > .25): continue
    i0 = max(0, int(math.ceil((b[0] - .3 - GX_0) / CS - .5))); i1 = min(NX - 1, int(math.floor((b[1] + .3 - GX_0) / CS - .5)))
    j0 = max(0, int(math.ceil((b[2] - .3 - GY_0) / CS - .5))); j1 = min(NY - 1, int(math.floor((b[3] + .3 - GY_0) / CS - .5)))
    if i0 <= i1 and j0 <= j1: occ[i0:i1 + 1, j0:j1 + 1] = True
def cell(x, y): return int((x - GX_0) / CS), int((y - GY_0) / CS)
reach = np.zeros((NX, NY), bool); s0 = cell(LX1 - 1.5, (GY0 + GY1) / 2)
if occ[s0]: bad.append('Erreichbarkeit: Startpunkt am Tor blockiert')
else:
    dq = deque([s0]); reach[s0] = True
    while dq:
        i, j = dq.popleft()
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            a_, b_ = i + di, j + dj
            if 0 <= a_ < NX and 0 <= b_ < NY and not reach[a_, b_] and not occ[a_, b_]: reach[a_, b_] = True; dq.append((a_, b_))
def reachable(x, y, r=.35):
    i0, j0 = cell(x - r, y - r); i1, j1 = cell(x + r, y + r)
    return bool(reach[max(0, i0):i1 + 1, max(0, j0):j1 + 1].any())
TGT = [('Sofa-Platz (m_tv)', -19.0, TVY), ('Lounge-Tür außen', (LDX0 + LDX1) / 2, LGYN + 1.0), ('Lounge-Tür innen', (LDX0 + LDX1) / 2, LGYN - 1.0),
       ('Vorfeld door_lot', (DLOT[0] + DLOT[1]) / 2, (DLOT[2] + DLOT[3]) / 2)]
for grp, name, at_, rz, pr in MARKS:
    if name.startswith('m_slot_') or name == 'spot_guard_post': TGT.append((name, at_[0], at_[1]))
    elif name.startswith('troph_'): TGT.append((name, at_[0], at_[1] + .6))
    elif name.startswith('car_'): TGT += [(name + ' links', at_[0] - 1.35, at_[1]), (name + ' rechts', at_[0] + 1.35, at_[1])]
for k in range(5): TGT.append((f'Barhocker {k}', BCX1 + .62 + .55, BCY0 + .5 + k * 1.4))
for i, c in enumerate(GBAY): TGT += [(f'Garagenbucht {i} innen', c, -28.2), (f'Garagenbucht {i} außen', c, GYN + 1.2)]
nre = 0
for nm, x, y in TGT:
    if not reachable(x, y): bad.append(f'Nicht erreichbar: {nm} ({x:.2f}, {y:.2f})'); nre += 1
log(f'Erreichbarkeit: {len(TGT) - nre}/{len(TGT)} Ziele, {int(reach.sum())} Felder begehbar')
tris = {}
for (g, m), o in OBJ.items(): tris[g] = tris.get(g, 0) + sum(len(p.vertices) - 2 for p in o.data.polygons)
for n, o in PARTOBJ.items(): tris['parts'] = tris.get('parts', 0) + sum(len(p.vertices) - 2 for p in o.data.polygons)
log('Dreiecke:', tris, 'gesamt', sum(tris.values()))
if sum(tris.values()) > 260000: bad.append(f'estate: {sum(tris.values())} Dreiecke > 260 000')
for o in [o for o in bpy.data.objects if o.name.startswith('_p')]: bad.append(f'Rest-Objekt {o.name}')
info.append(f'door_lot: {DLOT_SRC} {tuple(round(v, 2) for v in DLOT)}')
log(f'Prüfungen: {len(ALLC)} Kollider, {len(PIECES)} Stücke, {len(RELIEF)} Klinker, {len(CTXC)} Kontext-Kollider, {len(Z)} Freiflächen, {len(TGT)} Ziele')
print('CHECK', 'OK' if not bad else 'FEHLER'); [print('   ', b) for b in bad]; [print('   INFO', i) for i in info]

# ---------------------------------------------------------------- Vorschau (Kontext: Halle, Halle 2, Labor, Laden, Leute, goldene Waffen)
if not NOPREV:
    log('Vorschau')
    for o in bpy.data.objects:
        if o.get('col'): o.hide_render = True
    ppl = os.path.join(ASSETS, 'people.glb'); FIGR = {}
    if os.path.exists(ppl):
        b4 = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=ppl)
        for o in set(bpy.data.objects) - b4:
            if o.get('col'): o.hide_render = True
            if o.parent is None: FIGR[o.name] = o; o.location = (200, 200, -50)
    def put(name, at_, rz):
        r = FIGR.get(name)
        if r: r.location = at_; r.rotation_euler[2] = rz
    # goldene Trophäen an den Nischen
    wg = os.path.join(ASSETS, 'weapons.glb'); GOLD = M('est_gold').copy(); GOLD.name = '_prev_gold'
    gbs = next(n for n in GOLD.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); gbs.inputs['Metallic'].default_value = 1.0; gbs.inputs['Roughness'].default_value = .32
    for l_ in list(gbs.inputs['Base Color'].links): GOLD.node_tree.links.remove(l_)                    # nicht die Vertexfarbe der Waffen nehmen
    gbs.inputs['Base Color'].default_value = (.5, .27, .02, 1); GOLD['_prev_ao'] = 1   # kräftig, damit es hinter dem Vitrinenglas golden bleibt                       # Waffen haben keine AO-Farbe → sonst schwarz
    if os.path.exists(wg):
        b4 = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=wg); WN = {o.name: o for o in set(bpy.data.objects) - b4}
        for o in WN.values():
            if o.type == 'MESH':
                for i in range(len(o.material_slots)): o.material_slots[i].material = GOLD
            if o.get('col'): o.hide_render = True
            if o.parent is None: o.location = (200, 200, -60)
        for grp, name, at_, rz, pr in MARKS:
            if name.startswith('troph_') and WN.get('w_' + pr['weapon']):
                r = WN['w_' + pr['weapon']]; r.location = Vector(at_) + Vector((0, .02, 0)); r.rotation_euler = (0, 0, 0)
    for grp, name, at_, colr_, power, kind, aim in LIGHTS:
        if grp in ('old',): continue
        L = bpy.data.lights.new(name, 'SPOT' if kind == 'spot' else 'POINT'); L.energy = power * (1.0 if grp == 'lounge' else .7)
        L.color = tuple(int(colr_[i:i + 2], 16) / 255 for i in (1, 3, 5)); lo = bpy.data.objects.new('_L' + name, L)
        bpy.context.scene.collection.objects.link(lo); lo.location = at_
        if aim: lo.rotation_euler = (Vector(aim) - Vector(at_)).to_track_quat('-Z', 'Y').to_euler()
    gb = next(n for n in M('glass').node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); gb.inputs['Alpha'].default_value = .14
    def show(g, v):
        for o in _desc(ROOTS[g]):
            if not o.get('col'): o.hide_render = not v
    show('old', False)
    PARTOBJ['lot_gate'].location.y += -GOPEN
    PARTOBJ['gdoor_0'].rotation_euler.x = -pi / 2; PARTOBJ['gdoor_1'].rotation_euler.x = -pi / 2 * .0
    PARTOBJ['ldoor_l'].rotation_euler.z = PARTOBJ['ldoor_l']['open'] * .8; PARTOBJ['ldoor_r'].rotation_euler.z = PARTOBJ['ldoor_r']['open'] * .8
    put('f_cust_0', (-31.38, -30.3, 0), pi / 2); put('f_cust_3', (-24.0, -29.4, 0), pi * .8); put('f_clerk', (-34.2, -30.5, 0), -pi / 2)
    put('f_cust_2', (13.0, -16.5, 0), -pi / 2); put('f_cust_5', (38.4, 8.6, 0), pi)
    bpy.context.view_layer.update()
    R = (1600, 900)
    preview('estate-ueberblick', (26.0, -6.0, 22.0), (-9.0, -25.0, 0.0), lens=20, res=R, sun=(.95, .2, .75), ground=False)
    preview('estate-tor', (24.0, -15.6, 1.75), (6.0, -22.0, 1.2), lens=22, res=R, sun=(.95, .2, .75), ground=False)
    preview('estate-garage', (9.6, -18.0, 1.8), (9.6, -30.0, 1.5), lens=20, res=R, sun=(.95, .2, .75), ground=False)
    preview('estate-garage-innen', (14.9, -27.9, 1.7), (6.0, -34.6, .9), lens=18, res=R, sun=(.95, .2, .75), ground=False)
    preview('estate-lounge-aussen', (-21.0, -14.5, 1.75), (-26.5, -24.2, 2.0), lens=20, res=R, sun=(.95, .2, .75), ground=False)
    preview('estate-platz', (-33.5, -13.0, 2.4), (-4.0, -30.0, .8), lens=20, res=R, sun=(.95, .2, .75), ground=False)
    hide_roof = [OBJ[k] for k in OBJ if k[0] == 'lounge' and k[1] in ('roof', 'est_ceil')]
    preview('estate-lounge-bar', (-27.8, -26.4, 1.65), (-35.0, -31.5, 1.2), lens=17, res=R, sun=(.95, .2, .75), ground=False)
    preview('estate-lounge-billard', (-20.6, -25.6, 2.1), (-27.5, -32.5, .7), lens=17, res=R, sun=(.95, .2, .75), ground=False)
    preview('estate-lounge-sofa', (-23.2, -30.6, 1.6), (-14.8, -31.0, 1.4), lens=18, res=R, sun=(.95, .2, .75), ground=False)
    preview('estate-trophaeen', (-18.8, -30.4, 1.7), (-18.8, -35.4, 1.75), lens=20, res=R, sun=(.95, .2, .75), ground=False)
    preview('estate-spielautomat', (-27.4, -26.6, 1.55), (-27.6, -24.5, 1.2), lens=20, res=R, sun=(.95, .2, .75), ground=False)
    preview('estate-wachhaus', (32.5, 3.8, 2.0), (39.0, 10.6, 1.4), lens=22, res=R, sun=(.95, .2, .75), ground=False)
    preview('estate-garage-innen2', (5.0, -34.6, 1.7), (14.0, -27.6, 1.6), lens=18, res=R, sun=(.95, .2, .75), ground=False)
    preview('estate-garage-decke', (13.4, -33.6, 1.5), (11.6, -27.6, 2.9), lens=18, res=R, sun=(.95, .2, .75), ground=False)
    preview('estate-lounge-dach', (-12.0, -22.0, 9.5), (-25.0, -30.0, 4.4), lens=20, res=R, sun=(.95, .2, .75), ground=False)
    preview('estate-lounge-ost', (-9.5, -33.2, 1.9), (-14.5, -28.6, 2.6), lens=20, res=R, sun=(.95, .2, .75), ground=False)
    preview('estate-lounge-poker', (-26.2, -33.4, 2.3), (-30.5, -28.8, 1.0), lens=18, res=R, sun=(.95, .2, .75), ground=False)
    preview('estate-lounge-decke', (-17.0, -33.8, 1.3), (-27.0, -27.0, 3.6), lens=16, res=R, sun=(.95, .2, .75), ground=False)
    for o in hide_roof: o.hide_render = True
    for o in [OBJ[k] for k in OBJ if k[0] == 'garage' and k[1] in ('roof', 'est_ceil')]: o.hide_render = True
    preview('estate-lounge-oben', (-25.0, -30.0, 30.0), (-25.0, -29.95, 0), lens=36, res=(1600, 1000), sun=(.4, .2, .5), ground=False)
    for o in hide_roof: o.hide_render = False
    for g in ('lot', 'garage', 'lounge'): show(g, False)
    show('old', True); PARTOBJ['lot_gate'].location.y += GOPEN
    preview('estate-vorher', (24.0, -15.6, 1.75), (6.0, -22.0, 1.2), lens=22, res=R, sun=(.95, .2, .75), ground=False)
print('DONE', 'CHECK OK' if not bad else 'CHECK FEHLER')
