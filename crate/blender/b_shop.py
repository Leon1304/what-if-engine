# Crate & Caliber – Hinterhofladen → crate/assets/shop.glb (crate/LABOR.md Abschnitt 3 + 5). Welt-Koordinaten wie hall.glb.
#   /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python crate/blender/b_shop.py [-- --noao --nopreview]
#
# Lage (Blender-Achsen, Meter, Hofboden z = 0): Backsteinanbau im Südhof an der Hofgrenze (Zaunlinie y = −20),
#   außen x 32,4…37,4, y −20,1…−16,1 (5,0 × 4,0 m), innen x 32,7…37,1, y −19,8…−16,4, Decke 2,72 m, Attika 3,1 m.
#   Spielerzugang: Stahltür in der Nordwand (Hofseite) x 32,95…33,9, Weg über nav_shop_yard (32,6 / −11,4) an die Hof-nav
#   nav_60 (YS1) und nav_61 (YS2) – frei, ohne Zone. Verkaufsfenster mit Gitter, Durchreiche und Rollgitter (Teil `shutter`)
#   in der Südwand x 35,0…36,6 zur Seitengasse zwischen Hofzaun (y −20) und Nachbarhalle KESTREL (y −24).
#   Kundschaft kommt vom Gehweg der Hauptstraße (Gassenmündung x ≈ 41,5) durch die Gasse, steht in der Schlange (y ≈ −20,85)
#   und geht südlich am Baum vorbei zurück (Kundenweg nav_shop_c0…c9, Prop next = Reihenfolge). Lkw-Fahrwege |y| < 7,58 bleiben weit weg.
#   ACHTUNG Hof: der Zaun s2 (b_hall.py, y = −20) läuft durch die Südwand → dort im Zaun eine Lücke x 32,4…37,4 vorsehen (siehe Bericht).
# Inhalt: Theke unter dem Fenster, Kasse, Kartenterminal, Klingel, Hocker, Rückwandregal (12 Fächer shop_slot_*), Plakate,
#   Graffiti, Neonröhren, Überwachungsmonitor, Feuerlöscher, Uhr; außen Anstrich mit Abplatzern, Ziegel, Sockel, Attika,
#   Fallrohr, Klimagerät, Zählerkasten, Lampen, Kisten; Gassenpflaster mit „WAIT HERE“.
# Ausbau-Wurzeln (Ursprung Mitte unten, Bedienseite −y): p_shop_neon, p_shop_case (Marken case_slot_*), p_shop_cam.
import os, ast
_HALL = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'b_hall.py')
_SRC = open(_HALL).read()
exec(compile(_SRC[:_SRC.index('# @@ENDE_HILFEN')], _HALL, 'exec'))      # Palette, add/ACC, bx/beam/tube/fpoly, Text, AO-Bake
_REUSE = {'sign', 'strip', 'blob', 'slab', 'tape', 'graffiti', 'wallM', 'tuft', 'ico', 'bush', 'chips_box', 'plate_text'}
for _n in ast.parse(_SRC).body:
    if isinstance(_n, ast.FunctionDef) and _n.name in _REUSE:
        exec(compile(ast.Module(body=[_n], type_ignores=[]), _HALL, 'exec'))
pi = math.pi
TAGS = ['KRZ', 'ZONE 7', 'DUKE', 'KAOS', 'SNK', 'VEX', 'GHOST', 'CREW', 'X13', 'OMEN', 'RAZE', 'LUX']
GRC = ['hall_gr_p', 'hall_gr_c', 'hall_gr_g', 'hall_gr_o', 'hall_gr_v', 'paint_w', 'sign_y']

PAL.update({
    'shop_paint':   ('#2f6f6a', .8, 0),      # Anstrich Gassenseite (petrol)
    'shop_paint_d': ('#245652', .8, 0),
    'shop_plaster': ('#d9d2bd', .9, 0),      # Wand innen oben
    'shop_dado':    ('#3d5a4e', .7, 0),      # Wand innen unten (Ölfarbe)
    'shop_tile_a':  ('#cfc8b6', .45, 0),     # Linoleum-Karo
    'shop_tile_b':  ('#2c2f33', .45, 0),
    'shop_ceiling': ('#c9c6bd', .9, 0),
    'shop_counter': ('#4a3a2c', .7, 0),      # Thekenkorpus (dunkles Holz)
    'shop_top':     ('#9b7a52', .4, 0),      # Thekenplatte
    'shop_reg':     ('#cbbf9f', .5, 0),      # Kasse
    'shop_tube':    ('#eef6ff', .3, 0),      # Leuchtröhre (emit)
    'shop_crate_r': ('#b2302a', .6, 0),      # Kunststoffkisten
    'shop_crate_b': ('#2a5a9c', .6, 0),
    'shop_crate_y': ('#d9a21c', .6, 0),
    'shop_bin':     ('#5c6a6e', .45, .6),
    'shop_neon_p':  ('#ff3fa8', .4, 0),      # Neon pink (emit)
    'shop_led':     ('#ff2020', .3, 0),
})
EMIT['shop_tube'] = 3.0; EMIT['shop_neon_p'] = 4.0; EMIT['shop_led'] = 3.0

# ---------------------------------------------------------------- Maße
X0, X1, Y0, Y1 = 32.4, 37.4, -20.1, -16.1          # außen
XI0, XI1, YI0, YI1 = 32.7, 37.1, -19.8, -16.4      # innen
H, ZC = 3.0, 2.72                                  # Mauerkrone, Decke
WX0, WX1, WZ0, WZ1 = 35.0, 36.6, 1.05, 2.1         # Verkaufsfenster (Süd)
DX0, DX1, DZ1 = 32.95, 33.9, 2.15                  # Tür (Nord)
EY0, EY1, EZ0, EZ1 = -18.2, -17.3, 1.6, 2.2        # kleines Fenster (Ost)
WXC = (WX0 + WX1) / 2
FACES = {'S': ((0, Y0), (0, -1)), 'N': ((0, Y1), (0, 1)), 'E': ((X1, 0), (1, 0)), 'W': ((X0, 0), (-1, 0)),
         'iS': ((0, YI0), (0, 1)), 'iN': ((0, YI1), (0, -1)), 'iE': ((XI1, 0), (-1, 0)), 'iW': ((XI0, 0), (1, 0))}
def FM(face, a=0.0, z=0.0, d=0.0):
    """Fassaden-Matrix: lokale x entlang der Wand (von vorn gesehen nach rechts), y oben, z aus der Wand heraus."""
    (ox, oy), n = FACES[face]
    return wallM((ox + n[0] * d, oy + n[1] * d, 0), n, a, z)
def fadd(grp, mat, face, bm, bev=None, sharp=40):
    bm.transform(FM(face)); add(grp, mat, bm, bev, sharp)
def A(face, x=None, y=None):
    """Weltkoordinate → a auf der Fläche."""
    return {'S': x, 'iN': x, 'N': -x if x is not None else None, 'iS': -x if x is not None else None,
            'E': y, 'iW': y, 'W': -y if y is not None else None, 'iE': -y if y is not None else None}[face]
HOLES = {'S': [(WX0, WX1, WZ0, WZ1)], 'N': [(-DX1, -DX0, 0, DZ1)], 'E': [(EY0, EY1, EZ0, EZ1)], 'W': [],
         'iS': [(-WX1, -WX0, WZ0, WZ1)], 'iN': [(DX0, DX1, 0, DZ1)], 'iE': [(-EY1, -EY0, EZ0, EZ1)], 'iW': []}
SPAN = {'S': (X0, X1), 'N': (-X1, -X0), 'E': (Y0, Y1), 'W': (-Y1, -Y0), 'iS': (-XI1, -XI0), 'iN': (XI0, XI1), 'iE': (-YI1, -YI0), 'iW': (YI0, YI1)}
rs = random.Random(5)
SCOL = []                                            # Kollisionsquader (Name, x0, x1, y0, y1, z0, z1)
def scol(name, x0, x1, y0, y1, z0, z1): SCOL.append((name, min(x0, x1), max(x0, x1), min(y0, y1), max(y0, y1), z0, z1))

def face_band(grp, mat, face, z0, z1, d0, d1, bev=None, a0=None, a1=None):
    """Band entlang einer Fläche (lokal z0…z1 hoch, d0…d1 vor der Wand), Öffnungen ausgespart."""
    s0, s1 = SPAN[face]; s0 = s0 if a0 is None else a0; s1 = s1 if a1 is None else a1
    holes = [(h0, h1) for h0, h1, hz0, hz1 in HOLES[face] if hz0 < z1 and hz1 > z0]
    for a, b in segs(s0, s1, holes): fadd(grp, mat, face, bx(a, b, z0, z1, d0, d1), bev)

# ================================================================ Rohbau
log('Rohbau')
G = 'shell'
add(G, 'brick', bx(X0, WX0, Y0, YI0, 0, H)); add(G, 'brick', bx(WX1, X1, Y0, YI0, 0, H))                       # Süd
add(G, 'brick', bx(WX0, WX1, Y0, YI0, 0, WZ0)); add(G, 'brick', bx(WX0, WX1, Y0, YI0, WZ1, H))
add(G, 'brick', bx(X0, DX0, YI1, Y1, 0, H)); add(G, 'brick', bx(DX1, X1, YI1, Y1, 0, H)); add(G, 'brick', bx(DX0, DX1, YI1, Y1, DZ1, H))   # Nord
add(G, 'brick', bx(X0, XI0, YI0, YI1, 0, H))                                                                       # West
add(G, 'brick', bx(XI1, X1, YI0, EY0, 0, H)); add(G, 'brick', bx(XI1, X1, EY1, YI1, 0, H))                       # Ost
add(G, 'brick', bx(XI1, X1, EY0, EY1, 0, EZ0)); add(G, 'brick', bx(XI1, X1, EY0, EY1, EZ1, H))
for nm, a in (('wall_s1', (X0, WX0, Y0, YI0, 0, H)), ('wall_s2', (WX1, X1, Y0, YI0, 0, H)), ('wall_s3', (WX0, WX1, Y0, YI0, 0, WZ0)),
              ('wall_s4', (WX0, WX1, Y0, YI0, WZ1, H)), ('wall_n1', (X0, DX0, YI1, Y1, 0, H)), ('wall_n2', (DX1, X1, YI1, Y1, 0, H)),
              ('wall_n3', (DX0, DX1, YI1, Y1, DZ1, H)), ('wall_w', (X0, XI0, YI0, YI1, 0, H)), ('wall_e1', (XI1, X1, YI0, EY0, 0, H)),
              ('wall_e2', (XI1, X1, EY1, YI1, 0, H)), ('wall_e3', (XI1, X1, EY0, EY1, 0, EZ0)), ('wall_e4', (XI1, X1, EY0, EY1, EZ1, H))):
    scol(nm, *a)
# Leibungen (Putzkante in den Öffnungen) und Stürze
for x in (WX0, WX1): add(G, 'concrete_d', bx(x - .02, x + .02, Y0 - .005, YI0 + .005, WZ0, WZ1))
add(G, 'concrete_d', bx(WX0 - .08, WX1 + .08, Y0 - .02, YI0, WZ1, WZ1 + .16), (.015, 2))                      # Betonsturz
add(G, 'concrete_d', bx(DX0 - .1, DX1 + .1, YI1, Y1 + .02, DZ1, DZ1 + .16), (.015, 2))
add(G, 'concrete_d', bx(XI1, X1 + .02, EY0 - .06, EY1 + .06, EZ1, EZ1 + .1), (.012, 1))
add(G, 'hall_coping', bx(XI1 - .02, X1 + .06, EY0 - .05, EY1 + .05, EZ0 - .05, EZ0), (.01, 1))
# Sockel (dunkel gestrichen), Attika-Abdeckung
for f in ('S', 'N', 'E', 'W'): face_band(G, 'hall_socle', f, 0, .42, -.001, .018, (.006, 1))
for x0, x1, y0, y1 in ((X0 - .05, X1 + .05, Y0 - .05, Y0 + .33), (X0 - .05, X1 + .05, Y1 - .33, Y1 + .05),
                       (X0 - .05, X0 + .33, Y0 + .33, Y1 - .33), (X1 - .33, X1 + .05, Y0 + .33, Y1 - .33)):
    add(G, 'hall_coping', bx(x0, x1, y0, y1, H, H + .1), (.02, 2))
# Boden innen: Linoleum-Karo
add(G, 'shop_tile_a', bx(XI0, XI1, YI0, YI1, -.02, .02))
add(G, 'shop_tile_a', bx(DX0, DX1, YI1, Y1, -.02, .02))
add(G, 'gun_steel', bx(DX0, DX1, Y1 - .12, Y1 + .02, .02, .028), (.004, 1))                                   # Schwelle
TS = .4
for i in range(int((XI1 - XI0) / TS) + 1):
    for j in range(int((YI1 - YI0) / TS) + 1):
        if (i + j) % 2: continue
        x0, y0 = XI0 + i * TS, YI0 + j * TS
        add(G, 'shop_tile_b', fquad(x0, min(x0 + TS, XI1), y0, min(y0 + TS, YI1), .0205))
# Dach: Decke, Dachhaut mit Aufkantung, Dachrinne/Speier, Dachluke, Lüfter, Klimagerät
add(G, 'shop_ceiling', bx(XI0, XI1, YI0, YI1, ZC - .02, ZC))
add(G, 'roof', bx(XI0, XI1, YI0, YI1, ZC, 2.84))
scol('roof', X0, X1, Y0, Y1, ZC, H + .1)
add(G, 'hall_asph_p', bx(XI0 + .05, XI1 - .05, YI0 + .05, YI1 - .05, 2.84, 2.855), (.01, 1))
for x in (33.6, 35.0, 36.4): add(G, 'hall_crack', bx(x - .01, x + .01, YI0 + .05, YI1 - .05, 2.855, 2.858))    # Bahnenstöße
add(G, 'frame_dark', bx(33.0, 33.8, -17.6, -16.9, 2.84, 3.05), (.02, 2))                                          # Dachluke
add(G, 'hall_frame', bx(32.97, 33.83, -17.63, -16.87, 3.05, 3.09), (.015, 2))
add(G, 'hall_cab', bx(35.2, 36.3, -17.9, -16.9, 2.84, 3.32), (.03, 2))                                            # Dach-Klimagerät
add(G, 'frame_dark', cyl(.32, .03, at=(35.75, -17.4, 3.32), seg=16))
for k in range(6): add(G, 'hall_frame', beam((35.75 + .3 * math.cos(k * pi / 3), -17.4 + .3 * math.sin(k * pi / 3), 3.36), (35.75, -17.4, 3.36), .02, .01))
add(G, 'hall_frame', cyl(.05, .04, at=(35.75, -17.4, 3.34), seg=8))
for x in (35.25, 36.25):
    for y in (-17.85, -16.95): add(G, 'hall_rust', bx(x - .04, x + .04, y - .04, y + .04, 2.84, 2.9))
add(G, 'hall_frame', cyl(.06, .5, at=(34.4, -18.9, 2.84), seg=10)); add(G, 'hall_frame', cyl(.1, .06, at=(34.4, -18.9, 3.34), seg=10, r2=.04))  # Entlüftung
add(G, 'rubber', tube((35.25, -17.9, 2.95), (35.25, -18.6, 2.86), .02, 6)); add(G, 'rubber', tube((35.25, -18.6, 2.86), (36.9, -18.6, 2.86), .02, 6))
# Speier + Fallrohr an der Südostecke (Ostfassade)
add(G, 'hall_frame', bx(X1 - .05, X1 + .2, -19.65, -19.5, 2.82, 2.9), (.01, 1))
add(G, 'hall_frame', bx(X1 + .1, X1 + .32, -19.7, -19.45, 2.6, 2.9), (.015, 1))
add(G, 'hall_frame', cyl(.05, 2.6, at=(X1 + .21, -19.575, 0.0), seg=10))
add(G, 'hall_frame', cyl(.065, .18, at=(X1 + .21, -19.575, 0.0), seg=10, r2=.055))
for z in (.6, 1.4, 2.2): add(G, 'hall_frame', bx(X1, X1 + .27, -19.6, -19.55, z, z + .04))
scol('downpipe', X1, X1 + .3, -19.7, -19.45, 0, 2.9)

# ================================================================ Fassaden: Ziegel, Anstrich, Graffiti, Plakate
log('Fassaden')
G = 'ext'
def mortar(face, z0, z1, a0=None, a1=None):
    s0, s1 = SPAN[face]; s0 = s0 if a0 is None else a0; s1 = s1 if a1 is None else a1
    z = z0
    while z < z1:
        holes = [(h0, h1) for h0, h1, hz0, hz1 in HOLES[face] if hz0 - .01 < z < hz1 + .01]
        for a, b in segs(s0 + .01, s1 - .01, holes): fadd(G, 'mortar', face, fquad(a, b, z - .006, z + .006, .0015))
        z += .075
def reliefs(face, n, z0, z1, seed, a0=None, a1=None, avoid=()):
    rr = random.Random(seed); s0, s1 = SPAN[face]; s0 = s0 if a0 is None else a0; s1 = s1 if a1 is None else a1
    k = 0
    while k < n:
        a = rr.uniform(s0 + .15, s1 - .15); z = z0 + .075 * rr.randint(0, int((z1 - z0) / .075)) + .0375
        if any(h0 - .2 < a < h1 + .2 and hz0 - .1 < z < hz1 + .1 for h0, h1, hz0, hz1 in list(HOLES[face]) + list(avoid)): continue
        w = rr.choice((.22, .22, .11)); m = rr.choice(('hall_brick_l', 'hall_brick_l2', 'brick_d', 'hall_brick_l'))
        fadd(G, m, face, bx(a - w / 2, a + w / 2, z - .031, z + .031, 0, rr.uniform(.008, .02)), (.005, 1)); k += 1
for f in ('N', 'E', 'W'): mortar(f, .45, 2.98)
mortar('S', 2.72, 2.98)
reliefs('N', 34, .45, 2.95, 11, avoid=[(-37.4, -34.0, .0, 2.0)]); reliefs('E', 26, .45, 2.95, 12); reliefs('W', 26, .45, 2.95, 13)
reliefs('S', 10, 2.74, 2.95, 14)
# Anstrich Gassenseite mit gezackter Oberkante, Abplatzer (Ziegel sichtbar)
def jag(a0, a1, z, amp, seed, step=.18):
    rr = random.Random(seed); pts = []; a = a0
    while a < a1: pts.append((a, z + rr.uniform(-amp, amp))); a += step * rr.uniform(.6, 1.3)
    pts.append((a1, z + rr.uniform(-amp, amp))); return pts
def paint_piece(a0, a1, z0, top, seed):
    pts = [(a0, z0), (a1, z0)] + list(reversed(jag(a0, a1, top, .06, seed))) if isinstance(top, float) else [(a0, z0), (a1, z0), (a1, top), (a0, top)]
    fadd(G, 'shop_paint', 'S', fpoly(pts, .004))
paint_piece(X0 + .03, WX0 - .07, .42, 2.66, 1); paint_piece(WX1 + .07, X1 - .03, .42, 2.6, 2); paint_piece(WX0 - .07, WX1 + .07, .42, WZ0 - .06, 3)
fadd(G, 'shop_paint_d', 'S', bx(X0 + .03, X1 - .03, .42, .5, .0045, .006))                                     # dunkler Spritzsockel
for i, (a, z, r_) in enumerate(((32.9, 1.95, .22), (34.3, .8, .16), (37.0, 1.4, .2), (33.6, 2.45, .14), (36.95, 2.35, .12))):   # Abplatzer
    rr = random.Random(40 + i); pts = []
    for k in range(9):
        t = 2 * pi * k / 9; f = rr.uniform(.6, 1.15); pts.append((a + math.cos(t) * r_ * f * 1.4, z + math.sin(t) * r_ * f))
    fadd(G, 'brick', 'S', fpoly(pts, .0055))
    for k in range(3): fadd(G, 'mortar', 'S', fquad(a - r_ * 1.1, a + r_ * 1.1, z - .1 + k * .075 - .005, z - .1 + k * .075 + .005, .0058)) if k * .075 < r_ * 1.6 else None
# Fensterrahmen, Fensterbank, Durchreiche, Glas, Gitter
fadd(G, 'hall_frame', 'S', bx(WX0 - .07, WX1 + .07, WZ1, WZ1 + .07, -.02, .05), (.008, 1))
for a in (WX0 - .07, WX1): fadd(G, 'hall_frame', 'S', bx(a, a + .07, WZ0, WZ1, -.02, .05), (.008, 1))
add(G, 'hall_coping', bx(WX0 - .1, WX1 + .1, Y0 - .1, Y0 + .02, WZ0 - .07, WZ0 - .01), (.01, 1))               # Fensterbank außen
add(G, 'steel_grey', bx(WX0 + .04, WX1 - .04, Y0 - .3, YI0 + .25, WZ0 - .01, WZ0 + .015), (.005, 1))          # Durchreiche (Blech)
for x in (WX0 + .2, WX1 - .2): add(G, 'frame_dark', beam((x, Y0 - .27, WZ0 - .01), (x, Y0 - .02, WZ0 - .2), .025, .01))   # Konsolen
add(G, 'hall_alu', bx(WX0, WX1, -19.97, -19.93, 1.33, 1.38), (.004, 1))                                         # Kämpfer
add(G, 'hall_alu', bx(WXC - .025, WXC + .025, -19.97, -19.93, 1.38, WZ1), (.004, 1))
add(G, 'glass', bx(WX0 + .02, WX1 - .02, -19.96, -19.945, 1.38, WZ1 - .01))
add(G, 'hall_alu', bx(WX0 + .05, WX0 + .55, -19.99, -19.97, WZ0 + .02, 1.33), (.003, 1))                       # Schiebeklappe (offen, links)
add(G, 'glass', bx(WX0 + .07, WX0 + .53, -19.985, -19.975, WZ0 + .04, 1.31))
scol('window_glass', WX0, WX1, -19.99, -19.93, 1.33, WZ1)
x = WX0 + .08
while x < WX1 - .05:                                                                                              # Gitterstäbe
    add(G, 'frame_dark', cyl(.011, WZ1 - 1.33, at=(x, Y0 - .09, 1.33), seg=6)); x += .105
for z in (1.33, 1.72, 2.06): add(G, 'frame_dark', bx(WX0 - .02, WX1 + .02, Y0 - .11, Y0 - .07, z, z + .03), (.004, 1))
scol('window_bars', WX0, WX1, Y0 - .12, Y0 - .06, 1.33, WZ1)
# Rollladenkasten + Führungsschienen
add(G, 'hall_frame', bx(WX0 - .12, WX1 + .12, Y0 - .3, Y0, WZ1 + .02, WZ1 + .33), (.02, 2))
for x in (WX0 - .12, WX1 + .12): add(G, 'frame_dark', bx(x - .01, x + .01, Y0 - .3, Y0 - .02, WZ1 + .04, WZ1 + .31))
for x in (WX0 - .09, WX1 + .02): add(G, 'frame_dark', bx(x, x + .07, Y0 - .27, Y0 - .02, WZ0, WZ1 + .03), (.006, 1))
add(G, 'latch', bx(WX1 + .03, WX1 + .08, Y0 - .3, Y0 - .27, WZ0 + .08, WZ0 + .18), (.005, 1))                  # Schloss-Öse
# Lampe über dem Fenster (Gassenlicht)
def bulkhead(at, face_n, cage=True):
    p = Vector(at); n = Vector((face_n[0], face_n[1], 0))
    m = Matrix.Translation(p) @ Matrix.Rotation(math.atan2(n.x, -n.y), 4, 'Z')
    parts = [('frame_dark', bx(-.09, .09, -.02, 0.0, -.12, .12), (.01, 1)), ('frame_dark', bx(-.05, .05, -.2, -.02, .02, .06), (.01, 1)),
             ('frame_dark', cyl(.1, .05, at=(0, -.24, -.02), seg=12), None), ('light_warm', dome(.085, at=(0, -.24, -.02), seg=12, rings=3, h=-.07), None)]
    for mat, b, bv in parts:
        b.transform(m); add(G, mat, b, bv)
    if cage:
        for k in range(4):
            a = k * pi / 2 + pi / 4; c = Vector((math.cos(a) * .09, -.24 + math.sin(a) * .09, -.02))
            b = tube(c, Vector((0, -.24, -.12)), .005, 4); b.transform(m); add(G, 'frame_dark', b)
bulkhead((34.55, Y0, 2.62), (0, -1)); bulkhead(((DX0 + DX1) / 2, Y1, 2.55), (0, 1))
add(G, 'rubber', tube((34.55, Y0 - .01, 2.74), (34.55, Y0 - .01, 2.98), .012, 6))
# Graffiti, Plakate, Aufkleber, gemalte Schrift
graffiti(G, FM('S', 33.6, .95, .007), .42, 3, ['KRZ', 'SNK', 'VEX'])
graffiti(G, FM('E', -18.9, 1.1, .02), .38, 4, ['ZONE 7', 'OMEN'])
graffiti(G, FM('W', A('W', y=-18.0), 1.2, .02), .5, 5, ['GHOST', 'CREW', 'KAOS'], 2.0)
graffiti(G, FM('N', -36.3, 1.55, .02), .32, 6, ['LUX', 'X13'])
def poster(grp, face, a, z, w, h, base, title, tmat, seed, rot=0.0, lines=3, d=.008, sub=None):
    rr = random.Random(seed); M4 = FM(face, a, z, d) @ Matrix.Rotation(rot, 4, 'Z')
    b = bx(-w / 2, w / 2, -h / 2, h / 2, 0, .003); b.transform(M4); add(grp, base, b)
    blk = rr.choice(('sign_red', 'hazard_k', 'hall_gr_v', 'steel_blue', 'hall_gr_o'))
    b = bx(-w * .42, w * .42, -h * .05, h * .3, .0032, .0042); b.transform(M4); add(grp, blk, b)         # Bildfläche
    for k in range(rr.randint(1, 3)):
        c = (rr.uniform(-w * .3, w * .3), rr.uniform(0, h * .22)); r_ = rr.uniform(.02, .06) * w / .4
        b = cyl(r_, .001, at=(c[0], c[1], .0042), seg=8); b.transform(M4)
        add(grp, rr.choice(('sign_y', 'paint_w', 'hall_gr_c', 'hall_gr_p')), b)
    t = text_bm(title, h * .14, w * .86); t.transform(Matrix.Translation((0, h * .38, .0045))); t.transform(M4); add(grp, tmat, t)
    if sub:
        t = text_bm(sub, h * .07, w * .8); t.transform(Matrix.Translation((0, -h * .14, .0045))); t.transform(M4); add(grp, tmat, t)
    for k in range(lines):
        lw = w * rr.uniform(.4, .75); b = bx(-lw / 2, lw / 2, -h * (.24 + k * .07) - .006, -h * (.24 + k * .07) + .006, .0032, .0042); b.transform(M4); add(grp, 'hazard_k', b)
    for sx, sy in ((-1, 1), (1, 1)): tape(grp, M4 @ Matrix.Rotation(-pi / 2, 4, 'X'), sx * (w / 2 - .02), sy * (h / 2 - .02), rr.uniform(-.5, .5), .08, .03, -.0045)
poster(G, 'S', 33.1, 1.45, .42, .6, 'paper', 'BASEMENT', 'hazard_k', 21, .03, sub='LIVE · FRI')
poster(G, 'S', 33.62, 1.55, .38, .55, 'sign_y', 'BLOCK PARTY', 'hazard_k', 22, -.05, sub='SAT 9PM')
poster(G, 'S', 34.3, 1.35, .36, .5, 'paint_w', 'LOST CAT', 'sign_red', 23, .02, lines=4, sub='REWARD')
poster(G, 'E', -16.9, 1.5, .4, .56, 'hall_gr_c', 'NIGHT MARKET', 'paint_w', 24, .04, sub='EVERY THURSDAY')
poster(G, 'N', -36.5, 1.45, .36, .5, 'paper', 'ROOM TO LET', 'hazard_k', 25, -.03, lines=4)
fadd(G, 'sign_y', 'S', bx(34.55, 34.93, 1.75, 1.89, .006, .012), (.003, 1))                                     # „CASH ONLY“
t = text_bm('CASH ONLY', .07, .34); t.transform(FM('S', 34.74, 1.82, .0125)); add(G, 'hazard_k', t)
fadd(G, 'paint_w', 'S', bx(34.55, 34.93, 1.45, 1.7, .006, .01), (.003, 1))
t = text_bm('NO LOITERING', .042, .34); t.transform(FM('S', 34.74, 1.64, .011)); add(G, 'sign_red', t)
t = text_bm('RING FOR SERVICE', .03, .34); t.transform(FM('S', 34.74, 1.54, .011)); add(G, 'hazard_k', t)
# Tür (Nordwand): Rahmen, Schild, Fußmatte
fadd(G, 'hall_frame', 'N', bx(-DX1 - .07, -DX0 + .07, DZ1, DZ1 + .07, -.02, .045), (.008, 1))
for a in (-DX1 - .07, -DX0): fadd(G, 'hall_frame', 'N', bx(a, a + .07, 0, DZ1, -.02, .045), (.008, 1))
for k in range(3): add(G, 'rubber', bx(DX0 + .05, DX1 - .05, Y1 + .15 + k * .2, Y1 + .32 + k * .2, 0, .015), (.004, 1))   # Gummimatte
# Ostseite: Klimagerät mit Konsole und Tropfspur, Zählerkasten Westseite
fadd(G, 'hall_cab', 'E', bx(-19.3, -18.5, 2.15, 2.65, .02, .38), (.02, 2))
for k in range(5): fadd(G, 'frame_dark', 'E', bx(-19.25 + k * .05, -19.22 + k * .05, 2.22, 2.58, .38, .385))
fadd(G, 'frame_dark', 'E', bx(-18.86, -18.58, 2.26, 2.54, .38, .386))
x = EY0 + .1                                                                                                     # Ostfenster: Milchglas + Gitter
add(G, 'glass', bx(X1 - .2, X1 - .19, EY0, EY1, EZ0, EZ1))
while x < EY1 - .05: add(G, 'frame_dark', cyl(.01, EZ1 - EZ0, at=(X1 + .04, x, EZ0), seg=6)); x += .12
for z in (EZ0 + .05, EZ1 - .06): add(G, 'frame_dark', bx(X1 + .02, X1 + .06, EY0 - .03, EY1 + .03, z, z + .025))
for a in (-19.2, -18.6): fadd(G, 'frame_dark', 'E', bx(a - .02, a + .02, 2.05, 2.15, 0, .38))
fadd(G, 'rubber', 'E', tube((-18.55, 2.15, .1), (-18.55, .05, .08), .01, 5))
fadd(G, 'hall_oil', 'E', fpoly([(-18.6, .45), (-18.5, .45), (-18.53, 2.1), (-18.57, 2.1)], .003))
fadd(G, 'hall_cab', 'W', bx(16.9, 17.4, 1.2, 1.9, .02, .22), (.015, 2))                                         # Zählerkasten
fadd(G, 'glass', 'W', bx(17.0, 17.3, 1.55, 1.75, .22, .23))
fadd(G, 'hall_frame', 'W', bx(17.13, 17.17, 1.9, 2.95, .03, .07))
add(G, 'sign_y', xf(bx(-.08, .08, -.004, 0, -.07, .07), pi / 2, (X0 - .225, -17.15, 1.62)))
# Kisten-Stapel und Mülltonne an der Hofseite (östlich der Tür, Laufweg bleibt frei)
def crate(x, y, z, rz, m):
    for b, mm, bv in ((bx(-.2, .2, -.15, .15, 0, .28), m, (.015, 2)), (bx(-.17, .17, -.152, -.149, .05, .22), 'frame_dark', None),
                      (bx(-.18, .18, -.12, .12, .28, .282), 'frame_dark', None)):
        add(G, mm, xf(b, rz, (x, y, z)), bv)
    for i in range(3):
        for j in range(2): add(G, 'hall_drum_g', xf(cyl(.025, .05, at=(-.12 + i * .12, -.06 + j * .12, .24), seg=6), rz, (x, y, z)))
for i, (x, y, z, rz, m) in enumerate(((35.6, -15.85, 0, .03, 'shop_crate_r'), (35.62, -15.85, .28, -.05, 'shop_crate_b'), (35.58, -15.86, .56, .08, 'shop_crate_y'),
                                      (36.1, -15.85, 0, -.04, 'shop_crate_b'), (36.08, -15.84, .28, .02, 'shop_crate_r'))):
    crate(x, y, z, rz, m)
scol('crates_n', 35.38, 36.32, -16.03, -15.67, 0, .84)
add(G, 'shop_bin', cyl(.25, .82, at=(36.85, -15.78, 0), seg=14), (.01, 1)); add(G, 'shop_bin', cyl(.27, .06, at=(36.85, -15.78, .82), seg=14), (.01, 1))
for z in (.2, .55): add(G, 'shop_bin', torus(.255, .012, at=(36.85, -15.78, z), seg=14, seg2=3, axis='Z'))
add(G, 'frame_dark', bx(36.8, 36.9, -15.8, -15.76, .88, .92))
scol('bin_n', 36.58, 37.12, -16.05, -15.51, 0, .9)

# ================================================================ Gasse: Pflaster, „WAIT HERE“, Mülleimer, Kartons, Aufsteller
log('Gasse')
G = 'alley'
TREES = [(38.6, -22.0, .5), (32.0, -22.4, .6)]
x = X0
while x < 41.9:
    y = Y0
    while y > -23.1:
        if y < -22.35 and x < 35.4: y -= .75; continue
        cx, cy_ = x + .375, y - .375
        if any(math.hypot(cx - tx, cy_ - ty) < tr for tx, ty, tr in TREES): y -= .75; continue
        dz = rs.uniform(-.004, .004)
        add(G, 'concrete_d' if rs.random() < .3 else 'concrete', xf(bx(-.365, .365, -.365, .365, -.05, .004 + dz), rs.uniform(-.02, .02), (cx, cy_, 0)), (.008, 1))
        if rs.random() < .35: tuft(G, x + rs.uniform(-.05, .05), y + rs.uniform(-.05, .05), rs.uniform(.1, .2), rs.randint(0, 9999))
        y -= .75
    x += .75
for tx, ty, tr in TREES: blob(G, 'hall_soil', tx, ty, tr * .9, -.01, 7, n=10)
add(G, 'sign_y', bx(36.28, 36.36, -21.35, -20.35, .005, .007))                                                    # Haltelinie
add(G, 'sign_y', xf(text_bm('WAIT HERE', .16, .9), -pi / 2, (36.55, -20.85, .0075)))
add(G, 'shop_bin', cyl(.22, .75, at=(32.85, -20.5, 0), seg=12), (.01, 1)); add(G, 'frame_dark', cyl(.235, .05, at=(32.85, -20.5, .75), seg=12, r2=.2))
scol('bin_alley', 32.62, 33.08, -20.73, -20.27, 0, .8)
for i, (x, y, z, sx, sy, sz, rz) in enumerate(((33.5, -20.45, 0, .5, .4, .35, .1), (33.55, -20.47, .35, .4, .32, .25, -.15), (34.05, -20.42, 0, .36, .3, .3, .3))):
    add(G, 'cardboard' if i != 1 else 'cardboard_d', xf(bx(-sx / 2, sx / 2, -sy / 2, sy / 2, 0, sz), rz, (x, y, z)), (.01, 1))
    add(G, 'hall_tape', xf(bx(-sx / 2 - .002, sx / 2 + .002, -.03, .03, sz, sz + .002), rz, (x, y, z)))
scol('boxes_alley', 33.2, 34.25, -20.7, -20.2, 0, .6)
# Aufsteller (A-Schild) „OPEN“
for s in (1, -1):
    m = Matrix.Translation((34.6, -20.7, 0)) @ Matrix.Rotation(s * .22, 4, 'X')
    b = bx(-.25, .25, -.015 * s - .01, -.015 * s + .01, 0, .85); b.transform(m); add(G, 'hazard_k', b, (.006, 1))
    b = bx(-.21, .21, -.015 * s - .011 * s - .001, -.015 * s - .011 * s + .001, .12, .78); b.transform(m); add(G, 'hazard_k', b)
    t = text_bm('OPEN', .1, .36); t.transform(Matrix.Rotation(pi / 2, 4, 'X') if s < 0 else Matrix.Rotation(pi / 2, 4, 'X') @ Matrix.Rotation(pi, 4, 'Y'))
    t.transform(Matrix.Translation((0, -.028 * s, .55))); t.transform(m); add(G, 'paint_w', t)
    t = text_bm('SNACKS · DRINKS', .045, .38); t.transform(Matrix.Rotation(pi / 2, 4, 'X') if s < 0 else Matrix.Rotation(pi / 2, 4, 'X') @ Matrix.Rotation(pi, 4, 'Y'))
    t.transform(Matrix.Translation((0, -.028 * s, .4))); t.transform(m); add(G, 'sign_y', t)
scol('aframe', 34.33, 34.87, -20.95, -20.45, 0, .85)
for i in range(14): add(G, 'paint_w' if i % 3 else 'hall_tape', xf(cyl(.004, .03, seg=4), rs.uniform(0, pi), (rs.uniform(35.2, 39.5), rs.uniform(-21.3, -20.3), .006)))   # Kippen

# ================================================================ Innen
log('Innen')
G = 'int'
for f in ('iS', 'iN', 'iE', 'iW'):                                                                    # Ölfarbe unten, Putz oben, Leiste, Sockel
    face_band(G, 'shop_dado', f, .1, 1.2, 0, .012)
    face_band(G, 'shop_plaster', f, 1.2, ZC - .02, 0, .01)
    face_band(G, 'wood_d', f, 1.2, 1.24, 0, .025, (.006, 1))
    face_band(G, 'wood_d', f, .02, .11, 0, .02, (.005, 1))
# Laibungen innen (Fenster, Tür) in Putz
for x in (WX0, WX1): add(G, 'shop_plaster', bx(x - .015, x + .015, YI0 - .2, YI0 + .005, WZ0, WZ1))
for x in (DX0, DX1): add(G, 'hall_frame', bx(x - .03, x + .03, YI1 - .01, Y1 + .01, 0, DZ1))
# Abplatzer innen (Ziegel sichtbar)
for i, (f, a, z, r_) in enumerate((('iW', -18.6, 2.1, .18), ('iN', 33.3, 2.45, .12), ('iE', A('iE', y=-17.8), .7, .14))):
    rr = random.Random(60 + i); pts = []
    for k in range(8):
        t = 2 * pi * k / 8; ff = rr.uniform(.6, 1.15); pts.append((a + math.cos(t) * r_ * ff * 1.4, z + math.sin(t) * r_ * ff))
    fadd(G, 'brick', f, fpoly(pts, .0125))
# Decke: Leuchtröhren, Kabelkanal
LIGHTS = []
for i, y in enumerate((-18.85, -17.3), 1):
    add(G, 'hall_frame', bx(34.1, 36.5, y - .07, y + .07, ZC - .07, ZC - .02), (.01, 1))
    for dy in (-.035, .035): add(G, 'shop_tube', cyl(.016, 2.2, at=(34.2, y + dy, ZC - .085), seg=8, axis='X'))
    for x in (34.15, 36.45): add(G, 'frame_dark', bx(x - .02, x + .02, y - .06, y + .06, ZC - .11, ZC - .07))
    LIGHTS.append((f'light_shop_{i}', (35.3, y, ZC - .15), '#e9f2ff', 160, 'point', None))
add(G, 'hall_frame', bx(XI0 + .3, 34.1, -17.35, -17.25, ZC - .05, ZC - .02))
add(G, 'hall_frame', bx(DX0 - .3, DX0 - .2, YI1 - .05, YI1, 1.1, ZC - .02))                                    # Kabelkanal zum Schalter
add(G, 'paint_w', bx(DX0 - .32, DX0 - .18, YI1 - .03, YI1, 1.02, 1.16), (.006, 1))
# Theke unter dem Fenster
CT0, CT1, CY0, CY1, CZ = 34.05, XI1, YI0, -19.18, 1.0
add(G, 'hall_socle', bx(CT0 + .03, CT1, CY0, CY1 - .05, 0, .08))
add(G, 'shop_counter', bx(CT0, CT1, CY0, CY1, .08, CZ - .03), (.012, 2))
for i, (a, b) in enumerate(((CT0 + .06, 34.95), (34.99, 35.88), (35.92, 36.81))):                       # Fronten (Füllungen, Griffe)
    add(G, 'shop_counter', bx(a, b, CY1 - .02, CY1 + .005, .14, CZ - .1), (.01, 1))
    add(G, 'wood_d', bx(a + .06, b - .06, CY1 - .002, CY1 + .012, .22, CZ - .18), (.008, 1))
    add(G, 'latch', bx((a + b) / 2 - .06, (a + b) / 2 + .06, CY1 + .01, CY1 + .03, CZ - .16, CZ - .14), (.005, 1))
add(G, 'shop_counter', bx(36.85, CT1, CY1 - .02, CY1 + .005, .14, CZ - .1))
add(G, 'shop_top', bx(CT0 - .03, CT1, CY0, CY1 + .04, CZ - .03, CZ + .01), (.012, 2))
add(G, 'gun_steel', bx(CT0 - .03, CT1, CY1 + .035, CY1 + .045, CZ - .03, CZ + .01))
scol('counter', CT0 - .03, CT1, CY0, CY1 + .04, 0, CZ + .01)
# Kasse
R0 = Vector((36.62, -19.47, CZ + .01))
def at(v, b): b.transform(Matrix.Translation(R0 + Vector(v))); return b
add(G, 'shop_reg', at((0, 0, 0), bx(-.2, .2, -.17, .17, 0, .1)), (.015, 2))
add(G, 'hazard_k', at((0, 0, 0), bx(-.18, .18, .171, .175, .02, .08)))                                       # Schublade (zur Spielerseite +y)
add(G, 'latch', at((0, 0, 0), bx(-.04, .04, .175, .185, .045, .06)), (.004, 1))
kpad = bmesh.new(); vv = [kpad.verts.new(R0 + Vector(p)) for p in ((-.19, -.02, .17), (.19, -.02, .17), (.19, .16, .1), (-.19, .16, .1),
                                                                   (-.19, -.02, .1), (.19, -.02, .1), (.19, .16, .099), (-.19, .16, .099))]
for q in ((0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)): kpad.faces.new([vv[i] for i in q])
bmesh.ops.recalc_face_normals(kpad, faces=kpad.faces); add(G, 'shop_reg', kpad)
for i in range(4):
    for j in range(4):
        u, v = -.12 + i * .06, .02 + j * .035
        add(G, 'hazard_k' if (i, j) != (3, 0) else 'sign_red', at((u, v, .1 + .07 * (.16 - v) / .18 - .004), bx(-.022, .022, -.013, .013, 0, .012)))
add(G, 'hazard_k', at((.0, -.13, .1), bx(-.08, .08, -.025, .025, 0, .2)), (.008, 1))                            # Anzeige-Turm
add(G, 'screen', at((0, -.104, .25), bx(-.07, .07, -.002, .002, -.03, .03)))
add(G, 'paper', at((.14, -.12, .1), cyl(.03, .07, seg=8, axis='X')))
add(G, 'hazard_k', at((-.38, .02, 0), bx(-.04, .04, -.07, .07, 0, .02)), (.004, 1))                             # Kartenterminal
add(G, 'hazard_k', at((-.38, .04, .02), bx(-.035, .035, -.03, .05, 0, .02)), (.004, 1))
add(G, 'screen', at((-.38, .01, .041), bx(-.025, .025, -.02, .02, 0, .002)))
add(G, 'chrome', dome(.04, at=(35.25, -19.42, CZ + .01), seg=10, rings=3, h=.035)); add(G, 'hazard_k', cyl(.045, .012, at=(35.25, -19.42, CZ + .01), seg=10))  # Klingel
add(G, 'chrome', cyl(.006, .012, at=(35.25, -19.42, CZ + .045), seg=6))
add(G, 'steel_grey', bx(WXC - .17, WXC + .17, -19.98, -19.72, CZ + .04, CZ + .055), (.004, 1))                # Wechselgeldschale
for i in range(3): add(G, 'paper', xf(bx(-.08, .08, -.11, .11, i * .012, i * .012 + .01), rs.uniform(-.2, .2), (34.45, -19.45, CZ + .01)))   # Tüten
add(G, 'glass', cyl(.06, .16, at=(34.85, -19.55, CZ + .01), seg=10)); add(G, 'sign_red', cyl(.062, .025, at=(34.85, -19.55, CZ + .17), seg=10))
for k in range(7): add(G, rs.choice(('sign_red', 'sign_y', 'hall_gr_g', 'hall_gr_p')), ico(.022, (34.85 + rs.uniform(-.03, .03), -19.55 + rs.uniform(-.03, .03), CZ + .04 + k * .017), 1, k))
# Hocker
SX, SY = 34.45, -18.8
add(G, 'hazard_k', cyl(.17, .05, at=(SX, SY, .7), seg=14), (.012, 2)); add(G, 'sign_red', cyl(.16, .04, at=(SX, SY, .74), seg=14), (.012, 1))
for k in range(4):
    a = k * pi / 2 + pi / 4; add(G, 'gun_steel', tube((SX + .1 * math.cos(a), SY + .1 * math.sin(a), .7), (SX + .19 * math.cos(a), SY + .19 * math.sin(a), 0), .013, 6))
add(G, 'gun_steel', torus(.15, .01, at=(SX, SY, .25), seg=12, seg2=3, axis='Z'))
scol('stool', SX - .2, SX + .2, SY - .2, SY + .2, 0, .78)
# Rückwandregal (Nordwand, Front nach Süden): 3 Felder × 4 Böden → Marken shop_slot_0..11
RX0, RX1, RY0, RY1 = 34.36, 37.06, -16.82, YI1 - .01
BW = (RX1 - RX0 - .04) / 3; BOARDS = [.12, .57, 1.02, 1.47, 1.92]
for i in range(4):
    x = RX0 + i * (BW + .0133)
    add(G, 'wood', bx(x, x + .03, RY0, RY1, 0, 2.0), (.008, 1))
add(G, 'wood_d', bx(RX0, RX1, RY1 - .015, RY1, .05, 2.0))
SLOTS = []
for k, z in enumerate(BOARDS):
    add(G, 'wood', bx(RX0, RX1, RY0, RY1 - .015, z - .025, z), (.006, 1))
    add(G, 'steel_blue', bx(RX0, RX1, RY0 - .008, RY0, z - .045, z), (.003, 1))                                 # Preisleiste
    if k < 4:
        for c in range(3):
            xc = RX0 + .03 + BW * (c + .5) + c * .0
            SLOTS.append((xc, (RY0 + RY1) / 2, z))
            add(G, 'paper', bx(xc - .05, xc + .05, RY0 - .01, RY0 - .008, z - .04, z - .008))
add(G, 'wood', bx(RX0 - .02, RX1, RY0 - .02, RY1, 2.0, 2.04), (.008, 1))
scol('shelf', RX0, RX1, RY0, RY1, 0, 2.04)
for i, (x, w_, h_, m) in enumerate(((34.55, .3, .22, 'cardboard'), (34.9, .26, .3, 'cardboard_d'), (36.7, .32, .2, 'cardboard'))):   # Kartons oben
    add(G, m, bx(x - w_ / 2, x + w_ / 2, RY0 + .03, RY1 - .02, 2.04, 2.04 + h_), (.01, 1))
add(G, 'hazard_k', bx(35.6, 35.95, -16.7, -16.5, 2.04, 2.2), (.02, 2)); add(G, 'chrome', cyl(.05, .01, at=(35.68, -16.71, 2.12), seg=10, axis='Y'))   # Radio
add(G, 'chrome', tube((35.9, -16.6, 2.2), (35.98, -16.6, 2.45), .004, 4))
add(G, 'paint_w', cyl(.14, .03, at=(36.2, -16.62, 2.04), seg=12)); add(G, 'paint_w', cyl(.02, .2, at=(36.2, -16.62, 2.07), seg=8))     # Ventilator
add(G, 'frame_dark', torus(.13, .008, at=(36.2, -16.66, 2.38), seg=14, seg2=3, axis='Y'))
for k in range(3):
    b = bx(-.03, .03, -.005, .005, -.11, 0); b.transform(Matrix.Translation((36.2, -16.66, 2.38)) @ Matrix.Rotation(k * 2 * pi / 3, 4, 'Y')); add(G, 'paint_w', b)
# Überwachungsmonitor (Ostwand, schräg zur Theke)
MP = Vector((37.04, -19.15, 2.12))
add(G, 'frame_dark', bx(XI1 - .03, XI1, -19.22, -19.08, 1.98, 2.2), (.005, 1)); add(G, 'frame_dark', tube(MP, MP + Vector((-.22, 0, 0)), .015, 6))
mrot = Matrix.Translation(MP + Vector((-.26, 0, 0))) @ Matrix.Rotation(-1.96, 4, 'Z') @ Matrix.Rotation(.12, 4, 'X')
for mat, b, bv in (('hazard_k', bx(-.2, .2, -.04, .04, -.14, .14), (.012, 2)), ('screen', bx(-.18, .18, -.042, -.041, -.12, .12), None),
                   ('hazard_k', bx(-.004, .004, -.043, -.042, -.12, .12), None), ('hazard_k', bx(-.18, .18, -.043, -.042, -.004, .004), None),
                   ('shop_led', bx(.15, .165, -.044, -.043, .095, .11), None)):
    b.transform(mrot); add(G, mat, b, bv)
add(G, 'rubber', tube(MP + Vector((-.02, 0, -.02)), Vector((XI1 - .01, -19.15, ZC - .02)), .006, 4))
# Uhr über dem Fenster, Feuerlöscher, Plakate/Kalender/Schilder innen, Mülleimer
cm = FM('iS', -WXC, 2.42, .015)
for mat, b in (('paint_w', cyl(.15, .025, seg=16)), ('hazard_k', torus(.15, .012, seg=16, seg2=3, axis='Z')), ('hazard_k', bx(-.004, .004, 0, .1, .026, .03)),
               ('hazard_k', bx(0, .07, -.004, .004, .026, .03)), ('sign_red', bx(-.002, .002, -.12, 0, .031, .033))):
    b.transform(cm); add(G, mat, b)
fp = Vector((XI0 + .1, -17.4, 0))
add(G, 'sign_red', cyl(.075, .45, at=(fp.x, fp.y, .75), seg=12), (.008, 1)); add(G, 'sign_red', dome(.075, at=(fp.x, fp.y, 1.2), seg=12, rings=3, h=.05))
add(G, 'hazard_k', cyl(.02, .08, at=(fp.x, fp.y, 1.24), seg=6)); add(G, 'rubber', tube((fp.x, fp.y - .02, 1.27), (fp.x + .03, fp.y - .1, .85), .012, 5))
add(G, 'frame_dark', bx(XI0, XI0 + .03, fp.y - .05, fp.y + .05, .7, 1.15))
poster(G, 'iW', A('iW', y=-18.75), 1.7, .44, .6, 'hall_gr_v', 'NEON NIGHTS', 'paint_w', 31, .02, sub='CLUB VELVET')
poster(G, 'iW', A('iW', y=-18.1), 1.62, .34, .48, 'paper', 'LOTTO', 'sign_red', 32, -.03, lines=2, sub='JACKPOT 2.000.000')
poster(G, 'iN', 33.45, 2.42, .34, .26, 'paint_w', 'DECEMBER', 'hazard_k', 33, 0, lines=5)          # Kalender über der Tür
poster(G, 'iE', A('iE', y=-17.05), 1.6, .38, .5, 'sign_y', 'NO CREDIT', 'hazard_k', 34, .01, lines=2, sub='DONT EVEN ASK')
add(G, 'shop_bin', cyl(.15, .4, at=(32.87, -16.6, .02), seg=12), (.006, 1)); add(G, 'hazard_k', cyl(.155, .02, at=(32.87, -16.6, .42), seg=12))
scol('bin_in', 32.71, 33.03, -16.76, -16.44, 0, .44)

# ================================================================ Objekte
log('Objekte')
shop = root('shop', kind='shop', size=json.dumps([5.0, 4.0]), floor=0.0, upgrade='shop')
OBJ = {}
for (grp, mat), bm in ACC.items():
    me = bpy.data.meshes.new(f'shop_{grp}_{mat}'); bm.to_mesh(me); bm.free(); me.materials.append(M(mat))
    o = bpy.data.objects.new(me.name, me); bpy.context.scene.collection.objects.link(o); o.parent = shop; OBJ[(grp, mat)] = o
ACC.clear()

def part_obj(name, items, pivot, parent):
    """Teil aus (Material, bmesh, Fase) – Ursprung auf dem Drehpunkt (Weltkoordinaten)."""
    objs = []
    for it in items:
        mat, b = it[0], it[1]; bv = it[2] if len(it) > 2 else None; objs.append(obj('_p', b, mat, bev=bv))
    o = join(objs, name); o.data.transform(Matrix.Translation(-Vector(pivot))); o.parent = parent; o.location = Vector(pivot) - parent.location
    return o
def pcol(o, name, x0, x1, y0, y1, z0, z1):
    """col-Quader als Kind eines Teils (Weltkoordinaten)."""
    n = sum(1 for c in o.children if c.get('col'))
    b = bx(x0, x1, y0, y1, z0, z1); b.transform(Matrix.Translation(-o.matrix_world.translation))
    me = bpy.data.meshes.new(f'{o.name}.col_{n}'); b.to_mesh(me); b.free(); me.materials.append(M('frame_dark'))
    c = bpy.data.objects.new(me.name, me); bpy.context.scene.collection.objects.link(c); c.parent = o; c['col'] = 1; c['what'] = name; c.hide_render = True
    return c

# Rollgitter (Teil shutter, Ursprung oben Mitte, hängt geschlossen nach −z; Spiel skaliert z wie p_shutter)
SH_TOP, SH_BOT, SH_Y = WZ1 + .04, WZ0 + .005, Y0 - .19
items = []; z = SH_TOP - .035; row = 0
while z > SH_BOT + .06:
    items.append(('steel_grey', tube((WX0 - .06, SH_Y, z), (WX1 + .06, SH_Y, z), .009, 6), None))
    x = WX0 - .04 + (.07 if row % 2 else 0)
    while x < WX1 + .03:
        items.append(('steel_grey', bx(x, x + .1, SH_Y - .004, SH_Y + .004, z - .07, z), None)); x += .14
    z -= .07; row += 1
items.append(('hall_frame', bx(WX0 - .08, WX1 + .08, SH_Y - .03, SH_Y + .03, SH_BOT, SH_BOT + .06), (.008, 1)))
items.append(('rubber', bx(WX0 - .07, WX1 + .07, SH_Y - .02, SH_Y + .02, SH_BOT - .01, SH_BOT + .005), None))
for x in (WXC - .25, WXC + .25): items.append(('frame_dark', bx(x - .05, x + .05, SH_Y - .055, SH_Y - .03, SH_BOT + .01, SH_BOT + .045), (.005, 1)))
items.append(('latch', bx(WX1 + .02, WX1 + .07, SH_Y - .05, SH_Y - .02, SH_BOT + .01, SH_BOT + .05), (.004, 1)))
shutter = part_obj('shop.shutter', items, (WXC, SH_Y, SH_TOP), shop)
shutter['part'] = 'shutter'; shutter['h'] = round(SH_TOP - SH_BOT, 3); shutter['w'] = round(WX1 - WX0 + .16, 3); shutter['open_scale'] = .06
pcol(shutter, 'shutter', WX0 - .08, WX1 + .08, SH_Y - .04, SH_Y + .04, SH_BOT, SH_TOP)

# Stahltür (Teil door, Ursprung Scharnier Ostkante; Ruhelage offen an der Fassade, Prop close = Drehung um z bis zu)
HX, HY = DX1 - .02, Y1 + .03; OPEN = -2.9
items = [('green_door', bx(DX0 + .02, DX1 - .02, Y1, Y1 + .05, .01, DZ1 - .01), (.008, 1))]
for z0_, z1_ in ((.12, .98), (1.12, 2.0)): items.append(('green_door', bx(DX0 + .1, DX1 - .1, Y1 + .045, Y1 + .06, z0_, z1_), (.006, 1)))
items += [('steel_grey', bx(DX0 + .04, DX1 - .04, Y1 + .045, Y1 + .056, .02, .28)),                                # Trittblech
          ('latch', bx(DX0 + .06, DX0 + .1, Y1 + .05, Y1 + .1, 1.0, 1.04), (.005, 1)), ('latch', bx(DX0 + .06, DX0 + .1, Y1 + .08, Y1 + .1, .9, 1.04), (.004, 1)),
          ('latch', cyl(.018, .015, at=(DX0 + .08, Y1 + .045, 1.12), seg=8, axis='Y')),
          ('paint_w', bx(DX0 + .22, DX1 - .22, Y1 + .06, Y1 + .064, 1.5, 1.72), (.003, 1)),
          ('frame_dark', bx(DX0 + .02, DX1 - .02, Y1 - .006, Y1, .9, .95))]                                      # Panikstange innen
t = text_bm('STAFF', .07, .4); t.transform(Matrix.Translation(((DX0 + DX1) / 2, Y1 + .066, 1.65)) @ Matrix.Rotation(pi / 2, 4, 'X') @ Matrix.Rotation(pi, 4, 'Y')); items.append(('sign_red', t, None))
t = text_bm('ONLY', .07, .4); t.transform(Matrix.Translation(((DX0 + DX1) / 2, Y1 + .066, 1.56)) @ Matrix.Rotation(pi / 2, 4, 'X') @ Matrix.Rotation(pi, 4, 'Y')); items.append(('sign_red', t, None))
for z in (.25, 1.0, 1.85): items.append(('frame_dark', cyl(.018, .12, at=(HX, HY, z), seg=8), None))
door = part_obj('shop.door', items, (HX, HY, 0), shop)
door.data.transform(Matrix.Rotation(OPEN, 4, 'Z')); door['part'] = 'door'; door['axis'] = 'z'; door['close'] = round(-OPEN, 3)
bpy.context.view_layer.update()
dw = door.matrix_world
pts_ = [dw @ Vector(c) for c in door.bound_box]
pcol(door, 'door', min(p.x for p in pts_), max(p.x for p in pts_), min(p.y for p in pts_), max(p.y for p in pts_), 0, DZ1)

# ================================================================ Ausbau-Wurzeln (lokal, Ursprung Mitte unten, Bedienseite −y)
log('Ausbauten')
def lcol(r, x0, x1, y0, y1, z0, z1):
    n = sum(1 for c in r.children if c.get('col')); b = bx(x0, x1, y0, y1, z0, z1)
    me = bpy.data.meshes.new(f'{r.name}.col_{n}'); b.to_mesh(me); b.free(); me.materials.append(M('frame_dark'))
    c = bpy.data.objects.new(me.name, me); bpy.context.scene.collection.objects.link(c); c.parent = r; c['col'] = 1; c.hide_render = True
def kit_obj(r, name, items):
    objs = [obj('_p', it[1], it[0], bev=it[2] if len(it) > 2 else None) for it in items]; o = join(objs, f'{r.name}.{name}'); o.parent = r; return o
def neon_text(body, size, maxw, d=.014):
    t = text_bm(body, size, maxw, fnt='din')
    ex = bmesh.ops.extrude_face_region(t, geom=t.faces[:]); bmesh.ops.translate(t, vec=(0, 0, -d), verts=[v for v in ex['geom'] if isinstance(v, bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(t, faces=t.faces); return t
# p_shop_neon: Leuchtschild „CORNER STORE · OPEN“ (Front −y, an der Wand: Rückseite y = 0)
pn = root('p_shop_neon', kind='shop_neon', upgrade='shop_neon', w=1.9, h=.55)
FR = Matrix.Rotation(pi / 2, 4, 'X')                       # Text (XY, +z) → hochkant, Vorderseite −y
items = [('frame_dark', bx(-.95, .95, -.08, -.02, 0, .55), (.015, 2)), ('hazard_k', bx(-.91, .91, -.083, -.08, .04, .51), None)]
for x in (-.7, .7):
    items += [('frame_dark', bx(x - .03, x + .03, -.02, 0, .05, .5), (.005, 1))]
t = neon_text('CORNER STORE', .26, 1.7); t.transform(Matrix.Translation((0, -.1, .36)) @ FR); items.append(('neon', t, None))
t = neon_text('OPEN', .14, .5); t.transform(Matrix.Translation((0, -.1, .14)) @ FR); items.append(('hall_neon_b', t, None))
for x in (-.45, .45): items.append(('shop_neon_p', ico(.025, (x, -.1, .14), 1, 3), None))                            # Punkte „·“
items.append(('hall_neon_b', tube((-.36, -.095, .06), (.36, -.095, .06), .008, 6), None)); items.append(('hall_neon_b', tube((-.36, -.095, .22), (.36, -.095, .22), .008, 6), None))
for x in (-.36, .36): items.append(('hall_neon_b', tube((x, -.095, .06), (x, -.095, .22), .008, 6), None))
for k in range(12): items.append(('frame_dark', cyl(.006, .03, at=(-.85 + k * .155, -.095, .5), seg=5, axis='Y'), None))   # Röhrenhalter
items.append(('hall_cab', bx(.75, .92, -.1, -.08, .03, .14), (.005, 1)))                                               # Trafo
items.append(('rubber', tube((.85, -.05, .03), (.85, -.02, -.25), .006, 5), None))
kit_obj(pn, 'body', items)
lcol(pn, -.95, .95, -.12, 0, 0, .55)
mark('light_neon', (0, -.25, .3), pn, color='#ff5a3c', power=120, kind='point')
# p_shop_case: Glasvitrine mit Fächern (Front −y), 1,2 × 0,55 × 1,0 m, Marken case_slot_0..5
pc = root('p_shop_case', kind='shop_case', upgrade='shop_case', w=1.2, d=.55, h=1.0)
items = [('hall_socle', bx(-.58, .58, -.25, .25, 0, .06), None), ('shop_counter', bx(-.6, .6, -.275, .275, .06, .36), (.012, 2)),
         ('wood_d', bx(-.55, .55, -.28, -.27, .1, .32), (.006, 1)), ('latch', bx(-.04, .04, -.29, -.28, .3, .33), (.004, 1)),
         ('hall_alu', bx(-.6, .6, -.275, .275, .36, .38), (.006, 1)), ('hall_alu', bx(-.6, .6, -.275, .275, .98, 1.0), (.006, 1)),
         ('glass', bx(-.58, .58, -.26, .26, .995, 1.005), None), ('glass', bx(-.59, .59, -.27, -.262, .38, .98), None),
         ('glass', bx(-.59, -.582, -.26, .26, .38, .98), None), ('glass', bx(.582, .59, -.26, .26, .38, .98), None),
         ('hazard_k', bx(-.57, .57, -.25, .25, .38, .39), None), ('light_warm', bx(-.55, .55, -.02, .02, .965, .975), None)]
for x in (-.6, .6):
    for y in (-.275, .275): items.append(('hall_alu', bx(x - .012 if x > 0 else x, x if x > 0 else x + .012, y - .012 if y > 0 else y, y if y > 0 else y + .012, .38, .98), None))
for x in (-.29, .29): items.append(('glass', bx(x - .28, x + .28, .255, .262, .39, .97), None))                       # Schiebetüren hinten
items.append(('latch', bx(-.03, .03, .262, .27, .5, .54), (.003, 1)))
CASE = []
for k, z in enumerate((.39, .58, .77)):
    if k: items.append(('glass', bx(-.57, .57, -.24, .24, z - .008, z), None))
    for c, x in enumerate((-.28, .28)):
        CASE.append((x, 0, z)); items.append(('paper', bx(x - .04, x + .04, -.245, -.243, z + .005, z + .03), None))
kit_obj(pc, 'body', items)
for i, (x, y, z) in enumerate(CASE): mark(f'case_slot_{i}', (x, y, z), pc, w=.52, d=.44, h=.17)
lcol(pc, -.6, .6, -.275, .275, 0, .38); lcol(pc, -.6, .6, -.275, .275, .98, 1.0); lcol(pc, -.6, .6, -.275, -.255, .38, .98)
lcol(pc, -.6, .6, .255, .275, .38, .98); lcol(pc, -.6, -.58, -.26, .26, .38, .98); lcol(pc, .58, .6, -.26, .26, .38, .98)
for z in (.58, .77): lcol(pc, -.57, .57, -.24, .24, z - .008, z)
# p_shop_cam: Kamera + Klingel (Wandmontage, Front −y, Ursprung Mitte unten an der Wand)
pq = root('p_shop_cam', kind='shop_cam', upgrade='shop_cam')
def ycyl(r_, h_, c, seg=10):
    b = cyl(r_, h_, seg=seg); b.transform(Matrix.Translation(c) @ Matrix.Rotation(pi / 2, 4, 'X')); return b   # entlang −y ab c
items = [('frame_dark', bx(-.07, .07, -.05, 0, 0, .2), (.01, 2)), ('chrome', bx(-.05, .05, -.052, -.05, .02, .18), None),
         ('sign_red', ycyl(.02, .015, (0, -.052, .06)), None), ('hazard_k', bx(-.035, .035, -.054, -.052, .11, .16), None)]
for k in range(4): items.append(('frame_dark', bx(-.03, .03, -.056, -.054, .12 + k * .012, .126 + k * .012), None))
t = text_bm('RING', .02, .08); t.transform(Matrix.Translation((0, -.0525, .095)) @ FR); items.append(('hazard_k', t, None))
items += [('hall_frame', bx(-.012, .012, -.03, -.01, .2, .92), None),                                                 # Kabelkanal
          ('frame_dark', bx(-.05, .05, -.02, 0, .9, 1.02), (.006, 1)), ('frame_dark', beam((0, -.01, .97), (0, -.16, .97), .03, .03), None)]
cm_ = Matrix.Translation((0, -.2, .95)) @ Matrix.Rotation(-.35, 4, 'X')
for mat, b, bv in (('paint_w', bx(-.045, .045, -.2, .0, -.045, .045), (.015, 2)), ('paint_w', bx(-.055, .055, -.22, .02, .045, .058), (.004, 1)),
                   ('hazard_k', ycyl(.035, .01, (0, -.2, 0)), None), ('lens', ycyl(.02, .01, (0, -.205, 0)), None),
                   ('shop_led', ycyl(.005, .008, (.03, -.2, .028), 6), None)):
    b.transform(cm_); items.append((mat, b, bv))
kit_obj(pq, 'body', items)
lcol(pq, -.07, .07, -.06, 0, 0, .2); lcol(pq, -.06, .06, -.3, 0, .85, 1.05)
mark('m_bell', (0, -.06, .06), pq); mark('m_lens', (0, -.32, .87), pq)
PROPS = [pn, pc, pq]

# ---------------------------------------------------------------- AO + Abnutzung
glassy = {'glass', 'light_warm', 'shop_tube', 'screen', 'neon', 'hall_neon_b', 'shop_neon_p', 'shop_led'}
if NOAO:
    for o in OBJ.values(): white_ao(o)
else:
    log('AO …')
    bake_all([o for (g, m), o in OBJ.items() if m not in glassy], dist=.8, samples=16)
    for (g, m), o in OBJ.items():
        if m in glassy: white_ao(o)
    log('AO fertig')
for (g, m), o in OBJ.items():
    if m in ('brick', 'shop_paint', 'hall_socle', 'shop_dado', 'mortar'): wear(o, bottom=.6, amount=.2, seed=hash(m) % 97)
grime(OBJ[('alley', 'concrete')], [((rs.uniform(33, 41), rs.uniform(-22.8, -20.3)), rs.uniform(.4, 1.0), rs.uniform(.05, .12)) for _ in range(18)] +
      [((35.8, -20.75), .7, .15), ((37.0, -20.9), 1.2, .1)])
grime(OBJ[('shell', 'shop_tile_a')], [((35.8, -18.75), .6, .15), ((33.4, -17.0), .7, .12), ((34.6, -18.45), .4, .1)])
parts = [shutter, door]
_pm = [o for o in parts]
for o in _pm: bake_ao(o, strength=.5, dist=.15, samples=16, keep=_pm)
for r in PROPS:
    ms = [o for o in _desc(r) if o.type == 'MESH' and not o.get('col')]
    for o in ms: bake_ao(o, strength=.5, dist=.2, samples=16, keep=ms); wear(o, bottom=.15, amount=.12, seed=3)

# ---------------------------------------------------------------- Kollision
for nm, x0, x1, y0, y1, z0, z1 in SCOL:
    b = bx(x0, x1, y0, y1, z0, z1); me = bpy.data.meshes.new(f'shop.col_{nm}'); b.to_mesh(me); b.free(); me.materials.append(M('frame_dark'))
    o = bpy.data.objects.new(me.name, me); bpy.context.scene.collection.objects.link(o); o.parent = shop; o['col'] = 1; o.hide_render = True; o.display_type = 'WIRE'

# ---------------------------------------------------------------- Marken
def b2t(v): return [round(v[0], 3), round(v[2], 3), round(-v[1], 3)]
SPOTS = [
    ('spot_shop_counter', (WXC, -18.75, 0), 0.0, {}),                     # Spieler hinter der Theke, Blick zum Fenster (Süden)
    ('spot_shop_window', (WXC, -20.75, 0), pi, {}),                       # Kunde am Fenster, Blick nach Norden
    ('spot_shop_queue_1', (36.75, -20.85, 0), -pi / 2, {}), ('spot_shop_queue_2', (37.65, -20.9, 0), -pi / 2, {}),
    ('spot_shop_queue_3', (38.55, -20.85, 0), -pi / 2, {}), ('spot_shop_queue_4', (39.45, -20.95, 0), -pi / 2, {}),
    ('spot_shop_spawn', (41.5, -21.5, 0), -pi / 2, {}),                   # Gassenmündung am Gehweg der Hauptstraße
    ('spot_shop_neon', (WXC, Y0, 2.46), 0.0, {}),                          # p_shop_neon über dem Rollladenkasten, Rückseite an der Wand
    ('spot_shop_case', (33.35, YI0 + .275, 0), pi, {}),                   # p_shop_case links neben der Theke, Front zum Raum
    ('spot_shop_cam', (37.08, Y0, 1.15), 0.0, {}),                         # p_shop_cam rechts vom Fenster, Klingel auf 1,2 m
    ('spot_shop_door', ((DX0 + DX1) / 2, Y1, 0), pi, {}),
    ('spot_shop_stool', (SX, SY, .78), 0.0, {'pose': 'sit', 'seat': .78}),
]
for name, at_, rz, pr in SPOTS: mark(name, at_, shop, rz, **pr)
for i, (x, y, z) in enumerate(SLOTS): mark(f'shop_slot_{i}', (x, y, z), shop, 0.0, w=round(BW - .04, 3), d=.36, h=.4, level=i // 3, col=i % 3)
LIGHTS += [('light_shop_alley', (34.55, Y0 - .3, 2.5), '#ffd79a', 350, 'spot', (36.5, -21.0, 0)),
           ('light_shop_door', ((DX0 + DX1) / 2, Y1 + .3, 2.45), '#ffd79a', 150, 'point', None),
           ('light_shop_monitor', (36.8, -19.0, 2.1), '#4fb0e0', 15, 'point', None)]
for name, at_, colr_, power, kind, aim in LIGHTS:
    pr = dict(color=colr_, power=power, kind=kind)
    if aim: pr['aim'] = json.dumps(b2t(aim)); pr['angle'] = .9
    mark(name, at_, shop, 0.0, **pr)
# Laufwege: Kundschaft (net = customer, Reihenfolge über next) – getrennt vom Hallen-nav
CUST = [('c0', (41.5, -21.5), 'shop_spawn'), ('c1', (39.45, -20.95), 'shop_queue_4'), ('c2', (38.55, -20.85), 'shop_queue_3'),
        ('c3', (37.65, -20.9), 'shop_queue_2'), ('c4', (36.75, -20.85), 'shop_queue_1'), ('c5', (WXC, -20.75), 'shop_window'),
        ('c6', (35.6, -21.75), None), ('c7', (37.3, -22.15), None), ('c8', (38.6, -22.75), None), ('c9', (40.3, -22.45), None)]
for i, (k, (x, y), st) in enumerate(CUST):
    nx = CUST[(i + 1) % len(CUST)][0]; pv_ = CUST[i - 1][0]
    pr = {'links': json.dumps([f'nav_shop_{pv_}', f'nav_shop_{nx}']), 'net': 'customer', 'next': f'nav_shop_{nx}', 'seq': i}
    if st: pr['station'] = st
    mark(f'nav_shop_{k}', (x, y, 0), shop, 0.0, **pr)
STAFF = [('yard', (32.6, -11.4), None, ['nav_60', 'nav_shop_door']),
         ('door', ((DX0 + DX1) / 2 - .05, -15.3), None, ['nav_shop_yard', 'nav_shop_in']),
         ('in', ((DX0 + DX1) / 2 - .05, -17.15), None, ['nav_shop_door', 'nav_shop_shelf', 'nav_shop_counter', 'nav_shop_case']),
         ('shelf', (35.7, -17.4), 'shop_shelf', ['nav_shop_in', 'nav_shop_counter']),
         ('counter', (WXC, -18.75), 'shop_counter', ['nav_shop_in', 'nav_shop_shelf']),
         ('case', (33.35, -18.55), 'shop_case', ['nav_shop_in'])]
for k, (x, y), st, ln in STAFF:
    pr = {'links': json.dumps(ln), 'net': 'staff'}
    if st: pr['station'] = st
    mark(f'nav_shop_{k}', (x, y, 0), shop, 0.0, **pr)

# ---------------------------------------------------------------- Prüfungen (Hof frei, Wege frei)
def seg_box_dist(p, q, b):
    """kleinster Abstand Strecke p–q (2D) zu Rechteck b = (x0, x1, y0, y1)."""
    best = 1e9
    for i in range(41):
        t = i / 40; x, y = p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t
        dx = max(b[0] - x, 0, x - b[1]); dy = max(b[2] - y, 0, y - b[3]); best = min(best, math.hypot(dx, dy))
    return best
bad = []; info = []
FREEJ = json.load(open(os.path.join(HERE, 'hall_free.json')))
FOOT = (X0 - .35, X1 + .35, Y0 - .35, Y1 + .1)
for rct in FREEJ['rects']:
    x0, y0, x1, y1 = rct['r']
    if rct['name'] == 'yard': continue                     # ganzer Hof = Deko-Sperre für decor.glb; der Laden ist ein Ausbau
    if FOOT[0] < x1 and FOOT[1] > x0 and FOOT[2] < y1 and FOOT[3] > y0: bad.append(f'Laden überlappt freie Fläche {rct["name"]}')
NODES = {f'nav_shop_{k}': (x, y) for k, (x, y), *_ in CUST} | {f'nav_shop_{k}': (x, y) for k, (x, y), *_ in STAFF}
NODES['nav_60'] = (27.0, -9.0); NODES['nav_61'] = (35.4, -9.0)
EDGES = set()
for k, *_r in CUST + STAFF:
    for o in bpy.data.objects:
        if o.name == f'nav_shop_{k}':
            for l in json.loads(o['links']): EDGES.add(tuple(sorted((f'nav_shop_{k}', l))))
LANES = (16.36, 76.0, -7.58, 7.58)
for a, b in EDGES:
    p, q = NODES[a], NODES[b]
    if seg_box_dist(p, q, LANES) < .6: bad.append(f'Weg {a}–{b} im Lkw-Fahrweg')
    for nm, x0, x1, y0, y1, z0, z1 in SCOL:
        if z0 > 1.9 or z1 < .1 or nm == 'roof': continue
        if seg_box_dist(p, q, (x0, x1, y0, y1)) < .3: bad.append(f'Weg {a}–{b} zu nah an col {nm} ({seg_box_dist(p, q, (x0, x1, y0, y1)):.2f} m)')
for pth in FREEJ['paths']:
    x0, y0, x1, y1 = pth['p']
    if seg_box_dist((x0, y0), (x1, y1), FOOT) < pth['w'] / 2: bad.append(f'Laden auf Hallen-Weg {pth["name"]}')
HALL_COLS = []

# ---------------------------------------------------------------- Export
for o in [o for o in bpy.data.objects if o.name.startswith('_p') or o.name.startswith('_k')]: bad.append(f'Rest-Objekt {o.name}')
tris = {}
for (g, m), o in OBJ.items(): tris[g] = tris.get(g, 0) + sum(len(p.vertices) - 2 for p in o.data.polygons)
for o in parts: tris[o.name] = sum(len(p.vertices) - 2 for p in o.data.polygons)
tt = sum(tris.values())
log('Dreiecke shop:', tris, 'gesamt', tt)
if tt > 40000: bad.append(f'shop: {tt} Dreiecke > 40000')
for r in PROPS:
    n = sum(len(p.vertices) - 2 for o in _desc(r) if o.type == 'MESH' and not o.get('col') for p in o.data.polygons); log(r.name, n, 'Dreiecke')
export_lib([shop] + PROPS, 'shop', ao=True)

# ---------------------------------------------------------------- Kontext-Prüfung gegen hall.glb (col-Quader der Halle)
hall_glb = os.path.join(ASSETS, 'hall.glb')
before = set(bpy.data.objects)
bpy.ops.import_scene.gltf(filepath=hall_glb)
HALLOBJ = [o for o in bpy.data.objects if o not in before]
for o in HALLOBJ:
    if not o.get('col') or o.type != 'MESH': continue
    bb = [o.matrix_world @ Vector(c) for c in o.bound_box]
    hb = (min(p.x for p in bb), max(p.x for p in bb), min(p.y for p in bb), max(p.y for p in bb))
    if hb[1] < 30 or hb[0] > 44 or hb[3] < -25 or hb[2] > -10: continue
    if hb[0] < X1 and hb[1] > X0 and hb[2] < Y1 and hb[3] > Y0: info.append(f'hall-col {o.name} schneidet den Laden ({", ".join(f"{v:.2f}" for v in hb)})')
    for a, b in EDGES:
        p, q = NODES[a], NODES[b]
        if seg_box_dist(p, q, hb) < .25: bad.append(f'Weg {a}–{b} zu nah an hall-col {o.name}')
print('CHECK', 'OK' if not bad else 'FEHLER'); [print('   ', b) for b in bad]; [print('   INFO', i) for i in info]

# ---------------------------------------------------------------- Vorschau (nach dem Export; Halle, Leute, Ausbauten als Kontext)
if not NOPREV:
    for o in HALLOBJ:
        if o.get('col'): o.hide_render = True
    # NUR Vorschau: Zaun s2 der Halle im Bereich des Ladens wegschneiden (so wie b_hall.py es künftig tun soll, siehe Kopf)
    CUT = (X0 - .02, X1 + .02, Y0 - .4, YI0 + .02, -.035, 3.0)
    for o in HALLOBJ:
        if o.type != 'MESH' or o.get('col'): continue
        bb = [o.matrix_world @ Vector(c) for c in o.bound_box]
        if max(p.x for p in bb) < CUT[0] or min(p.x for p in bb) > CUT[1] or max(p.y for p in bb) < CUT[2] or min(p.y for p in bb) > CUT[3]: continue
        bm = bmesh.new(); bm.from_mesh(o.data); mw = o.matrix_world; kill = []
        for f in bm.faces:
            ws = [mw @ v.co for v in f.verts]
            if all(CUT[0] < w.x < CUT[1] and CUT[2] < w.y < CUT[3] and CUT[4] < w.z < CUT[5] for w in ws) and not all(abs(w.z) < .006 or w.z < -.02 for w in ws): kill.append(f)
        if kill: bmesh.ops.delete(bm, geom=kill, context='FACES'); bm.to_mesh(o.data)
        bm.free()
    for o in bpy.data.objects:
        if o.get('col'): o.hide_render = True
    ppl = os.path.join(ASSETS, 'people.glb'); FIGR = {}
    if os.path.exists(ppl):
        b4 = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=ppl)
        for o in set(bpy.data.objects) - b4:
            if o.get('col'): o.hide_render = True
            if o.parent is None: FIGR[o.name] = o
    def put(name, at_, rz):
        r = FIGR.get(name)
        if r: r.location = at_; r.rotation_euler[2] = rz
    for nm in list(FIGR):
        if nm.startswith('v_'): FIGR[nm].location = (60, 60, -50)
    # Kunden in der Schlange, Verkäufer hinter der Theke
    put('f_cust_3', (WXC, -20.75, 0), pi); put('f_cust_0', (36.75, -20.85, 0), -pi / 2); put('f_cust_5', (37.65, -20.9, 0), -pi / 2)
    put('f_cust_2', (38.55, -20.85, 0), -pi / 2); put('f_cust_4', (39.45, -20.95, 0), -pi / 2); put('f_cust_1', (37.3, -22.15, 0), pi / 2 - .2)
    put('f_clerk', (60, 60, -50), 0); put('f_cop_0', (60, 60, -50), 0); put('f_cop_1', (60, 60, -50), 0)
    for r in PROPS:
        for nm, at_, rz, _p in SPOTS:
            if nm == 'spot_' + r.name[2:]: r.location = at_; r.rotation_euler = (0, 0, rz)
    shutter.scale.z = .06
    for name, at_, colr_, power, kind, aim in LIGHTS:                    # Vorschau-Lichter an den Licht-Marken
        L = bpy.data.lights.new(name, 'SPOT' if kind == 'spot' else 'POINT'); L.energy = power * .6
        L.color = tuple(int(colr_[i:i + 2], 16) / 255 for i in (1, 3, 5)); lo = bpy.data.objects.new('_L' + name, L)
        bpy.context.scene.collection.objects.link(lo); lo.location = at_
        if aim: lo.rotation_euler = (Vector(aim) - Vector(at_)).to_track_quat('-Z', 'Y').to_euler()
    bpy.context.view_layer.update()
    preview('shop-gasse', (40.9, -21.75, 1.75), (35.4, -20.3, 1.55), lens=26, res=(1600, 900), sun=(.95, .2, .9), ground=False)
    preview('shop-gasse-2', (34.2, -22.9, 1.6), (37.0, -20.2, 1.7), lens=24, res=(1600, 900), sun=(.95, .2, .9), ground=False)
    preview('shop-hof', (36.2, -9.8, 3.2), (34.9, -17.6, 1.3), lens=28, res=(1600, 900), sun=(.9, .2, .5), ground=False)
    preview('shop-innen-theke', (35.95, -18.25, 1.7), (35.8, -20.6, 1.2), lens=20, res=(1600, 900), sun=(.9, .2, .5), ground=False)
    put('f_clerk', (WXC, -18.75, 0), 0)
    preview('shop-innen-regal', (36.75, -19.55, 1.75), (34.2, -16.6, 1.0), lens=20, res=(1600, 900), sun=(.9, .2, .5), ground=False)
    for o in [o for o in bpy.data.objects if o.name in ('shop_shell_roof', 'shop_shell_shop_ceiling', 'shop_shell_hall_asph_p', 'shop_shell_hall_cab', 'shop_shell_frame_dark', 'shop_shell_hall_frame', 'shop_shell_hall_rust', 'shop_shell_hall_crack', 'shop_int_shop_tube', 'shop_int_hall_frame', 'shop_shell_hall_coping')]: o.hide_render = True
    sc = bpy.context.scene; cam = bpy.data.objects.get('_prev_cam')
    preview('shop-top', (35.4, -18.9, 30), (35.4, -18.9, 0), lens=55, res=(1600, 1100), sun=(.4, .2, .5), ground=False)
    for o in bpy.data.objects:
        if o.name.startswith('shop_') and o.type == 'MESH' and not o.get('col'): o.hide_render = False
    # Ausbauten einzeln
    for o in HALLOBJ + list(bpy.data.objects):
        if o.type in ('MESH',) and not any(o.name.startswith(p) for p in ('p_shop',)) and o.get('col') is None: pass
    for r, off in zip(PROPS, ((-1.7, 0, .3), (.3, 0, 0), (1.6, 0, .4))): r.location = Vector((48.0, -80, 0)) + Vector(off); r.rotation_euler = (0, 0, 0)
    preview('shop-ausbauten', (48.2, -85.2, 1.5), (48.1, -80, .6), lens=32, res=(1600, 800), sun=(.9, .2, .4), ground=False)
print('DONE', 'CHECK OK' if not bad else 'CHECK FEHLER')
