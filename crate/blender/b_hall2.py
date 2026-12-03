# Crate & Caliber – Anbau „Halle 2“ → crate/assets/hall2.glb (Wurzel hall2, gleiche Weltkoordinaten wie hall.glb; siehe crate/AUSBAU.md).
# Headless:
#   /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python crate/blender/b_hall2.py [-- --noao --nopreview]
#
# Lage (Blender-Achsen, Meter, Boden z = 0): westlich an die Halle angebaut, innen x −36,30…−16,36, y −10,94…10,94 (≈ 20 × 22 m).
#   Die Westwand der Halle (hall.glb) ist die Ostwand von Halle 2. Durchbruch y 5,7…10,7 (5 m breit, 3,2 m hoch) im Nordteil dieser Wand,
#   in hall.glb verschlossen durch das Teil `annex_wall` (Rolltor, Ursprung oben Mitte, eigene col).
#   Süd: Hochregal-Gasse (2 Reihen à 4 Plätze spot_hrack_1..8, Gang 3,4 m) · Nordwest: Galerie 8 × 5 m auf 3,2 m (Gruppe `h2_gallery`,
#   Prop upgrade = gallery) mit gerader Treppe an der Nordwand · Ost: Bereitstellung, Stapler-Ladestation, Wickelmaschine.
#   Satteldach (Binder-Oberkante First 7,4 m, Traufe 6,2 m) – liegt unter dem Giebel und den Lüftungsgittern der Halle.
# Nach dem Export: Prüfung beider GLBs (nav-Kanten gegen col-Quader, Möbel, Maschinen, Zäune; Zusammenhang; Zonen dicht per
# Flutfüllung; Pflicht-Marken) und Vorschauen work/crate-preview/hall2-*.png.
import os, ast
_HALL = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'b_hall.py')
_SRC = open(_HALL).read()
exec(compile(_SRC[:_SRC.index('# @@ENDE_HILFEN')], _HALL, 'exec'))      # Palette, add/ACC, bx/beam/tube, Text, sheet, segs, AO-Bake
Z_LINE, Z_HAZ, Z_TXT = .002, .0025, .003                                       # (Standardwerte der übernommenen Funktionen)
_REUSE = {'WP', 'onw', 'wadd', 'col', 'colw', 'colbm', 'colr', 'wave', 'bricks', 'window', 'grid_bm', 'yline', 'hazard', 'rect_lines',
          'arrow', 'plate_text', 'sign', 'extinguisher', 'drum', 'pallet', 'pallet_stack', 'ibeam', 'fixture',
          'zebra', 'walk_line', 'dashed', 'bollard', 'chips_cyl', 'chips_box'}
for _n in ast.parse(_SRC).body:                                                # gleiche Bauteile wie in der Halle (Fenster, Ziegel, Schilder …)
    if isinstance(_n, ast.FunctionDef) and _n.name in _REUSE:
        exec(compile(ast.Module(body=[_n], type_ignores=[]), _HALL, 'exec'))
pi = math.pi
ONLY_CHECK = '--check' in ARGS

# ---------------------------------------------------------------- Maße Halle 2
X_E, X_W = -16.36, -36.36                  # Ostwand = Außenfläche Westwand Halle 1; Wandlinie West (Innenfläche −36,30)
CX2 = (X_E + X_W) / 2; LNS = (X_E - X_W) / 2
HY = 11.0
BRI, BRO = -0.06, 0.36
RIDGE, EAVE = 7.4, 6.2
ROOF_A = math.atan2(RIDGE - EAVE, HY)
def zr(t): return RIDGE - (RIDGE - EAVE) * abs(t) / HY
def rn(side): return Vector((0, side * math.sin(ROOF_A), math.cos(ROOF_A)))
def RP(x, side, t, n=0.0): return Vector((x, side * t, zr(t) + .16)) + rn(side) * n
ROT = {'N': 0.0, 'S': pi, 'W': pi / 2}
OFF = {'N': (CX2, HY), 'S': (CX2, -HY), 'W': (X_W, 0.0)}
HALF = {'N': LNS, 'S': LNS, 'W': HY}
INW = {w: (WP(w, 0, 0, -1) - WP(w, 0, 0, 0)) for w in 'NSW'}
def sx(w, x): return x - CX2 if w == 'N' else CX2 - x                    # Weltkoordinate x → s auf Nord-/Südwand
def srng(w, x0, x1):
    a, b = sx(w, x0), sx(w, x1); return (min(a, b), max(a, b))
def top_in(w): return (lambda s: EAVE + .16) if w in 'NS' else (lambda s: zr(s) + .155)
def top_out(w): return (lambda s: EAVE + .10) if w in 'NS' else (lambda s: zr(s) + .155)
GX0, GX1, GY0, GY1, ZD = -36.24, -28.3, 5.94, 10.88, 3.2                  # Galerie
ANX_Y0, ANX_Y1, ANX_H = 5.7, 10.7, 3.2                                     # Durchbruch (wie b_hall.py)
ANX_C = (ANX_Y0 + ANX_Y1) / 2
LAB_Y0, LAB_Y1, LAB_H = .45, 1.55, 2.2                                     # Öffnung zur Geheimtür des Labors (lab.glb, Westanbau)
COLS = []; LIGHTS = []
GAL = set()                                                                  # Namen der Kollisionsquader des Kistenlagers (Gruppe 'cs', Ausbau cratestore)
ALPHA['hall_pvc'] = .5                                                       # PVC-Streifenvorhang (durchscheinend)
rd = random.Random(77)
# Vorschlag A (Leon 02.12.2026): Galerie + Treppe entfallen → Kistenlager (Bodenplätze für Holzkisten, Ausbau cratestore), gerader Fahrweg
# vom Durchbruch, Querweg zu Bereitstellung/Ladestation/Hochregal-Gasse, Stapler-Parkplatz an der Ladestation, Streifenvorhang am Durchbruch,
# Fußweg zum Labor. Deko-/Nutz-Insel (x −33,6…−23,4, y −4,4…2,8) kommt aus decor.glb (b_decor_mid.py).
DRV_Y0, DRV_Y1 = 6.1, 9.2                    # Fahrweg Ost–West
QW_X0, QW_X1 = -22.4, -19.3                  # Querweg Nord–Süd
CRATE_W = [(-32.6 + i * 1.45 + .725, 10.1) for i in range(9)]               # Waffenkisten: 9 Bodenplätze an der Nordwand, Front nach Süden
CRATE_A = [(-34.4 + i * 1.45 + .725, 5.35) for i in range(8)]               # Munitionskisten: 8 Bodenplätze südlich des Fahrwegs, Front nach Norden
CS_W, CS_D = 1.35, 1.3

def build():
    global G
    log('Halle 2: Wände')
    OPEN = {'N': [], 'S': [], 'W': []}
    for xc in (-33.86, -28.86, -23.86, -18.86):
        for w in 'NS':
            s = sx(w, xc); OPEN[w].append((s - 1.4, s + 1.4, 3.5, 5.3, 'hwin'))
    for yc in (-8.25, -2.75, 2.75, 8.25): OPEN['W'].append((yc - 1.3, yc + 1.3, 3.5, 5.3, 'hwin'))
    OPEN['W'].append((LAB_Y0, LAB_Y1, 0.0, LAB_H, 'lab'))
    d0, d1 = srng('S', -21.4, -20.4); OPEN['S'].append((d0, d1, 0.0, 2.15, 'exit'))
    for w in OPEN: OPEN[w].sort()
    COLPOS = {'N': [-5.0, 0.0, 5.0], 'S': [-5.0, 0.0, 5.0], 'W': [-5.5, 0.0, 5.5]}
    globals().update(OPEN=OPEN, COLPOS=COLPOS)
    TL = [3.3, 4.2, 5.3]; BL = [.35, .7, 1.2, 1.9]
    for w in 'NSW':
        H = [h[:4] for h in OPEN[w]]; Din = INW[w]
        if w == 'W':
            r_in, r_bin, r_out, r_bout, r_tout = (-HY, HY), (-(HY + BRI), HY + BRI), (-(HY + BRO), HY + BRO), (-(HY + BRO), HY + BRO), (-(HY + .3), HY + .3)
        else:
            r_in, r_bin = srng(w, X_W, X_E), srng(w, X_W - BRI, X_E)
            r_bout, r_tout = srng(w, X_W - BRO, X_E), srng(w, X_W - .3, X_E)
        add('shell', 'tin_red', sheet(lambda s, t, n, w=w: WP(w, s, t, -n), r_in[0], r_in[1], 2.6, top_in(w), H, .25, .035, TL, Din))
        add('shell', 'tin_red', sheet(lambda s, t, n, w=w: WP(w, s, t, .3 + n), r_tout[0], r_tout[1], 2.6, top_out(w), H, .25, .035, TL[::2], -Din))
        add('shell', 'brick', sheet(lambda s, t, n, w=w: WP(w, s, t, BRI), r_bin[0], r_bin[1], 0, 2.6, H, .8, 0, BL, Din))
        add('shell', 'brick', sheet(lambda s, t, n, w=w: WP(w, s, t, BRO), r_bout[0], r_bout[1], -.05, 2.6, H, 1.2, 0, BL[::2], -Din))
        add('shell', 'hall_socle', sheet(lambda s, t, n, w=w: WP(w, s, t, BRI - .004), r_bin[0], r_bin[1], 0,
                                         lambda s, w=w: wave(s, ord(w) + 11), H, .3, 0, (), Din))
        add('shell', 'hall_socle', sheet(lambda s, t, n, w=w: WP(w, s, t, BRO + .004), r_bout[0], r_bout[1], -.05,
                                         lambda s, w=w: wave(s, ord(w) + 14) + .12, H, .3, 0, (), -Din))
        cl = (-(HY - .11), HY - .11) if w == 'W' else srng(w, X_W - .42, X_E)
        for a, b in segs(cl[0], cl[1], [(h[0], h[1]) for h in H if h[2] < 2.69 and h[3] > 2.6]):
            wadd('shell', 'hall_coping', w, bx(a, b, -.11, .42, 2.6, 2.69), (.02, 2))
        for s in COLPOS[w]:
            ztop = EAVE if w in 'NS' else zr(s) - .46
            wadd('shell', 'steel_blue', w, bx(s - .13, s + .13, -.10, -.06, 0, ztop), (.008, 1))
            wadd('shell', 'steel_blue', w, bx(s - .012, s + .012, -.06, 0, 2.69, ztop))
            wadd('shell', 'steel_blue', w, bx(s - .19, s + .19, -.17, -.06, 0, .025), (.006, 1))
            for ds in (-.14, .14): wadd('shell', 'steel_grey', w, cyl(.018, .04, at=(s + ds, -.145, .025), seg=6))
        top = EAVE + .3 if w in 'NS' else RIDGE + .3
        rr = (-(HY + .36), HY + .36) if w == 'W' else srng(w, X_W - .36, X_E)
        if w == 'W':                                                            # Westwand: Öffnung zum Labor (links/rechts + Sturz)
            colw('col_h2_wall_W0', w, rr[0], LAB_Y0, -.10, .36, 0, top); colw('col_h2_wall_W1', w, LAB_Y1, rr[1], -.10, .36, 0, top)
            colw('col_h2_lintel_W', w, LAB_Y0, LAB_Y1, -.10, .36, LAB_H, top)
        else: colw(f'col_h2_wall_{w}', w, rr[0], rr[1], -.10, .36, 0, top)      # Notausgang ist Deko (bleibt zu)
    # Laibung der Laböffnung: Ziegel-Leibungen, Betonsturz innen/außen, Schwelle
    w = 'W'
    for (a, b) in ((LAB_Y0 - .005, LAB_Y0), (LAB_Y1, LAB_Y1 + .005)):
        wadd('shell', 'brick', w, bx(a, b, BRI, BRO, 0, LAB_H))
        for k in range(1, 9):
            z = k * LAB_H / 9; wadd('shell', 'brick_d', w, bx(a - .002 if a < LAB_Y0 else b - .003, a + .003 if a < LAB_Y0 else b + .002, BRI + .01, BRO - .01, z - .006, z + .006))
    wadd('shell', 'hall_coping', w, bx(LAB_Y0, LAB_Y1, BRI, BRO, LAB_H, LAB_H + .006))
    for (d0, d1) in ((BRI - .012, BRI + .02), (BRO - .02, BRO + .012)):
        wadd('shell', 'hall_coping', w, bx(LAB_Y0 - .18, LAB_Y1 + .18, d0, d1, LAB_H, LAB_H + .2), (.012, 1))
    wadd('shell', 'concrete_d', w, bx(LAB_Y0, LAB_Y1, BRI, BRO, -.02, .012), (.006, 1))
    log('Ziegel, Fenster')
    globals()['rnd'] = random.Random(17)
    for w in 'NSW': bricks(w, BRI, -1, int(HALF[w] * 2 * 3.0))
    bricks('S', BRO, +1, 30); bricks('W', BRO, +1, 30); bricks('N', BRO, +1, 30)
    for w in 'NSW':
        for h in OPEN[w]:
            if h[4] == 'hwin': window(w, h[0], h[1], h[2], h[3], False)
    for d0, d1 in ((-.08, 0), (.3, .38)):                                    # Lüftungsgitter im Westgiebel
        wadd('shell', 'hall_frame', 'W', bx(-.75, .75, d0, d1, 6.45, 6.52), (.008, 1))
        wadd('shell', 'hall_frame', 'W', bx(-.75, .75, d0, d1, 7.08, 7.15), (.008, 1))
        for s in (-.75, .75): wadd('shell', 'hall_frame', 'W', bx(s - .04, s + .04, d0, d1, 6.45, 7.15), (.008, 1))
        for i in range(4): wadd('shell', 'frame_dark', 'W', bx(-.71, .71, d0 + .01, d1 - .01, 6.56 + i * .13, 6.59 + i * .13))
    # Notausgang Südwand (geschlossen, Deko): Zarge, Blatt mit Panikstange, Schild
    w = 'S'; s0, s1 = srng('S', -21.4, -20.4)
    for b in (bx(s0 - .1, s0, -.12, .42, 0, 2.25), bx(s1, s1 + .1, -.12, .42, 0, 2.25), bx(s0 - .1, s1 + .1, -.12, .42, 2.15, 2.25)):
        wadd('shell', 'hall_frame', w, b, (.012, 1))
    leaf = bx(s0 + .01, s1 - .01, .1, .15, 0, 2.14); recess(leaf, (0, -1, 0), .12, .012); recess(leaf, (0, 1, 0), .12, .012)
    wadd('shell', 'green_door', w, leaf, (.006, 1))
    wadd('shell', 'steel_grey', w, bx(s0 + .05, s1 - .05, .085, .1, 0, .25), (.004, 1))
    wadd('in', 'hall_alu', w, tube((s0 + .1, .0, 1.0), (s1 - .1, .0, 1.0), .02, 8))
    for q in (s0 + .1, s1 - .1): wadd('in', 'hall_alu', w, bx(q - .03, q + .03, .0, .1, .97, 1.03))
    wadd('in', 'hall_exit', w, bx(s0 + .18, s1 - .18, -.2, -.06, 2.36, 2.58), (.008, 1))
    plate_text('in', w, 'EXIT', .17, (s0 + s1) / 2, 2.47, -.205, 'paint_w')

    log('Boden, Markierungen')
    add('shell', 'concrete', grid_bm(X_W - .36, X_E, -HY - .36, HY + .36, 0, .5))
    for x in (-31.36, -26.36, -21.36): add('shell', 'concrete_d', fquad(x - .008, x + .008, -HY, HY, .001))
    for y in (-5.5, 0.0, 5.5): add('shell', 'concrete_d', fquad(X_W + .06, X_E, y - .008, y + .008, .001))
    # Hochregal-Gasse: Fußabdrücke, Gangkanten, Nummern
    for (x, y, rz), n in zip(HRACKS, range(1, 9)):
        y0, y1 = y - .6, y + .6
        rect_lines(x - 1.45, x + 1.45, y0, y1, .06)
        ty = y + (.95 if rz == pi else -.95)
        floor_text('in', 'paint_w', str(n), .5, x, ty, 0 if rz == pi else pi)
    yline(-34.0, -9.45, -21.9, -9.45, .1); yline(-34.0, -6.35, -21.9, -6.35, .1)
    for x in (-24.9, -30.9): arrow(x, -7.9, pi, 1.0)
    floor_text('in', 'hazard_y', 'HIGH BAY', .5, -20.9, -7.9, -pi / 2, maxw=2.6)
    # Gehweg vom Durchbruch, Sperrfläche davor (wie auf der Hallenseite)
    rect_lines(-17.55, -16.42, ANX_Y0 + .05, ANX_Y1 - .05, .08, 'nsw')
    for k in range(9):
        y0 = ANX_Y0 + .05 + k * .55
        pq = [(-17.55, y0), (-17.55, y0 + .2), (-16.42, y0 + .2 + 1.13), (-16.42, y0 + 1.13)]
        pq = [(x, max(ANX_Y0 + .05, min(ANX_Y1 - .05, yy))) for x, yy in pq]
        if abs(pq[1][1] - pq[0][1]) + abs(pq[2][1] - pq[3][1]) > .02: add('in', 'hazard_y', fpoly(pq, Z_LINE))
    floor_text('in', 'paint_w', 'HALL 2', .7, -19.4, ANX_C, pi / 2, maxw=3.2)
    for y in (1.0, 4.0): arrow(-21.8, y, -pi / 2, 1.0)
    # Bereitstellung (3 Palettenplätze), Ladeplatz Stapler
    for i, yc in enumerate((-1.6, .4, 2.4)):
        rect_lines(-19.3, -17.0, yc - .9, yc + .9, .07)
        floor_text('in', 'paint_w', f'S{i + 1}', .32, -19.0, yc, pi / 2)
    floor_text('in', 'hazard_y', 'STAGING', .42, -20.0, .4, pi / 2, maxw=2.0)
    rect_lines(-18.4, -16.6, -6.6, -2.5, .08, 'nsw')
    floor_text('in', 'paint_w', 'FORKLIFT', .3, -18.95, -4.55, pi / 2, maxw=2.2)
    floor_text('in', 'paint_w', 'CHARGING', .26, -17.5, -2.85, 0, maxw=1.4)
    # Fahrweg vom Durchbruch (gelbe Kanten), Querweg, Zebrastreifen am Fußweg zum Labor, grüne Fußweg-Kanten
    yline(-34.0, DRV_Y0, QW_X0, DRV_Y0, .1); yline(QW_X1, DRV_Y0, -17.6, DRV_Y0, .1); yline(-32.75, DRV_Y1, -17.6, DRV_Y1, .1)
    yline(QW_X0, -6.2, QW_X0, 2.85, .1); yline(QW_X0, 4.45, QW_X0, DRV_Y0, .1); yline(QW_X1, -6.35, QW_X1, -2.55, .1)
    for x in (-26.0, -31.0): arrow(x, 7.15, 0, 1.0); arrow(x, 8.2, pi, 1.0)
    floor_text('in', 'hazard_y', 'CRATE STORE', .42, -23.6, 7.65, 0, maxw=2.6)
    zebra(QW_X0 + .05, QW_X1 - .05, 2.95, 4.35, 'y')
    walk_line(-34.0, 2.9, QW_X0, 2.9); walk_line(-34.0, 4.4, QW_X0, 4.4)
    walk_line(-36.25, 2.6, -34.0, 2.6); walk_line(-34.0, -.4, -34.0, 2.6)
    # Poller an den Ecken des Querwegs und am Parkplatz
    for i, (x, y) in enumerate(((QW_X0 - .05, DRV_Y0 - .12), (QW_X1 + .05, DRV_Y0 - .12), (QW_X1 + .12, -2.75))):
        bollard('in', x, y, f'h2_{i}', rr=rd)

    # ---------------------------------------------------------------- Hallenseite des Durchbruchs (Außenfläche Westwand Halle 1)
    log('Durchbruch, Ausstattung')
    for yj, sg in ((ANX_Y0, -1), (ANX_Y1, 1)):
        for k in range(7):
            add('in', 'hazard_y' if k % 2 == 0 else 'hazard_k', bx(-16.46, -16.42, yj - sg * .01, yj + sg * .16, k * .2, k * .2 + .2))
        for z0, z1, m in ((0, .3, 'hazard_y'), (.3, .5, 'hazard_k'), (.5, .8, 'hazard_y'), (.8, 1.0, 'hazard_k'), (1.0, 1.2, 'hazard_y')):
            add('in', m, bx(-16.58, -16.46, yj + sg * .02, yj + sg * .17, z0, z1), (.01, 1))
    def plate_text_x(body, size, y, z, mat):                                  # Schrift auf der Hallenwand, lesbar aus Halle 2 (−x)
        b = text_bm(body, size); b.transform(Matrix.Translation((-16.43, y, z)) @ Matrix.Rotation(-pi / 2, 4, 'Z') @ TXT_FRONT); add('in', mat, b)
    add('in', 'hazard_k', bx(-16.44, -16.42, ANX_C - .9, ANX_C + .9, 3.36, 3.48))
    plate_text_x('HALL 1', .1, ANX_C, 3.42, 'paint_w')
    # Stapler-Ladestation an der Ostwand
    cy0, cy1 = -4.85, -4.15
    add('in', 'hall_cab', bx(-16.76, -16.42, cy0, cy1, .35, 1.55), (.015, 2))
    add('in', 'frame_dark', bx(-16.78, -16.76, cy0 + .08, cy1 - .08, 1.05, 1.4), (.004, 1))
    add('in', 'screen', bx(-16.785, -16.78, cy0 + .14, cy1 - .14, 1.15, 1.32))
    for i, m in enumerate(('hall_exit', 'hall_exit', 'hall_red_lamp')): add('in', m, cyl(.016, .01, at=(-16.785, cy0 + .2 + i * .08, .95), seg=8, axis='X'))
    for k in range(5): add('in', 'frame_dark', bx(-16.765, -16.76, cy0 + .1, cy1 - .1, .45 + k * .06, .47 + k * .06))
    add('in', 'hazard_y', bx(-16.77, -16.76, cy0 + .05, cy1 - .05, 1.47, 1.52))
    for z in (.5, 1.4): add('in', 'steel_grey', bx(-16.44, -16.38, cy0 + .05, cy1 - .05, z - .03, z + .03))
    pts = [Vector((-16.77, -4.3, .6)), Vector((-16.95, -4.25, .35)), Vector((-17.05, -4.5, .3)), Vector((-16.95, -4.75, .45)), Vector((-16.79, -4.7, .75))]
    for a, b in zip(pts, pts[1:]): add('in', 'rubber', tube(a, b, .02, 8))
    add('in', 'sign_red', bx(-16.84, -16.78, -4.75, -4.62, .7, .86), (.008, 1))
    plate_text_x('CHARGE', .09, -4.5, 1.7, 'hazard_k')
    col('col_h2_charger', -16.8, -16.36, cy0, cy1, .3, 1.6)
    # Wickelmaschine (Drehteller, Mast, Folienwagen, Bedienpult) mit gewickelter Palette
    wx, wy = -17.7, 4.15                                                     # Vorschlag A: neben die Bereitstellung (Südostecke = Rohbau Geheimraum)
    add('in', 'steel_grey', cyl(.85, .08, at=(wx, wy, 0), seg=24), (.01, 1))
    add('in', 'hazard_y', cyl(.86, .02, at=(wx, wy, .08), seg=24))
    add('in', 'steel_grey', cyl(.8, .03, at=(wx, wy, .1), seg=24))
    add('in', 'steel_blue', bx(wx + .95, wx + 1.25, wy - .7, wy - .4, 0, .12), (.01, 1))
    add('in', 'steel_blue', bx(wx + 1.0, wx + 1.18, wy - .64, wy - .46, .12, 2.5), (.01, 1))
    add('in', 'steel_grey', bx(wx + .82, wx + 1.0, wy - .72, wy - .38, 1.0, 1.35), (.01, 1))
    add('in', 'paint_w', cyl(.07, .5, at=(wx + .78, wy - .55, .92), seg=12))
    add('in', 'hall_cab', bx(wx + .95, wx + 1.3, wy + .45, wy + .75, 0, 1.15), (.012, 1))
    add('in', 'screen', bx(wx + 1.0, wx + 1.25, wy + .44, wy + .45, .9, 1.05))
    add('in', 'sign_red', cyl(.035, .03, at=(wx + 1.12, wy + .44, .75), seg=10, axis='Y'))
    random.seed(23); pallet('in', wx, wy, .11)
    for i in range(3):
        for j in range(2):
            for k in range(2):
                add('in', 'cardboard' if (i + j + k) % 2 else 'cardboard_d', bx(wx - .58 + j * .58, wx + j * .58, wy - .38 + k * .38, wy + k * .38, .26 + i * .36, .61 + i * .36), (.01, 1))
    add('in', 'glass', bx(wx - .61, wx + .61, wy - .41, wy + .41, .25, 1.36))
    col('col_h2_wrap', wx - .9, wx + 1.3, wy - .9, wy + .9, 0, 1.4); col('col_h2_wrapmast', wx + 1.0, wx + 1.18, wy - .64, wy - .46, 0, 2.5)
    # Bereitstellung: Palettenstapel, gewickelte Ladung, Fässer
    random.seed(29)
    drum(-16.72, -.3, 'hall_drum_b'); drum(-16.75, .38, 'hall_drum_g')       # Bereitstellung S1–S3 bleibt frei (spot_stage_h2_*)
    extinguisher('S', sx('S', -21.9)); extinguisher('W', -4.6); extinguisher('N', sx('N', -21.9))
    # Erste-Hilfe-Kasten
    w = 'W'; s = -5.6
    wadd('in', 'paint_w', w, bx(s - .2, s + .2, -.16, -.06, 1.35, 1.75), (.01, 1))
    wadd('in', 'hall_exit', w, bx(s - .06, s + .06, -.165, -.16, 1.5, 1.6)); wadd('in', 'paint_w', w, bx(s - .025, s + .025, -.17, -.165, 1.515, 1.585))
    wadd('in', 'paint_w', w, bx(s - .045, s + .045, -.17, -.165, 1.53, 1.57))
    # großes Hallenschild im Westgiebel
    wadd('in', 'hazard_k', 'W', bx(-1.35, 1.35, -.2, -.18, 3.62, 4.48), (.01, 1))      # zwischen den Fenstern, vor der Wandstütze
    for q in (-1.0, 1.0): wadd('in', 'steel_grey', 'W', bx(q - .03, q + .03, -.18, -.06, 3.9, 4.2))
    plate_text('in', 'W', 'HALL 2', .6, 0.0, 4.05, -.205, 'hazard_y', 2.4)
    # Rohre hoch an Süd-/Westwand (über den Regalen)
    for w in 'SW':
        L = HALF[w] - .2
        a, b = (-L, L)
        wadd('roof', 'steel_grey', w, tube((a, -.32, 5.6), (b, -.32, 5.6), .07, 10, caps=False))
        wadd('roof', 'sign_red', w, tube((a, -.24, 5.82), (b, -.24, 5.82), .045, 8, caps=False))
        q = a + .4
        while q < b:
            wadd('roof', 'frame_dark', w, bx(q - .03, q + .03, -.4, -.06, 5.5, 5.53)); q += 2.5

    # ---------------------------------------------------------------- Käfiglager unter der Galerie
    cx0, cx1, cy0, cy1, ch = -36.2, -32.9, 8.45, 10.84, 2.4
    for (x, y) in ((cx0 + .03, cy0), (cx1, cy0), (cx1, cy1 - .03)):
        add('in', 'frame_dark', bx(x - .03, x + .03, y - .03, y + .03, 0, ch), (.005, 1))
    for z in (.05, ch - .03):
        add('in', 'frame_dark', bx(cx0, cx1, cy0 - .02, cy0 + .02, z - .02, z + .02)); add('in', 'frame_dark', bx(cx1 - .02, cx1 + .02, cy0, cy1, z - .02, z + .02))
    n = int((cx1 - cx0) / .1)
    for i in range(1, n):
        x = cx0 + i * (cx1 - cx0) / n
        if not (-34.2 < x < -33.3): add('in', 'steel_grey', bx(x - .005, x + .005, cy0 - .005, cy0 + .005, .07, ch - .05))
    n = int((cy1 - cy0) / .1)
    for i in range(1, n):
        y = cy0 + i * (cy1 - cy0) / n; add('in', 'steel_grey', bx(cx1 - .005, cx1 + .005, y - .005, y + .005, .07, ch - .05))
    for z in (.6, 1.2, 1.8):
        add('in', 'steel_grey', bx(cx0, -34.2, cy0 - .006, cy0 + .006, z - .005, z + .005)); add('in', 'steel_grey', bx(-33.3, cx1, cy0 - .006, cy0 + .006, z - .005, z + .005))
        add('in', 'steel_grey', bx(cx1 - .006, cx1 + .006, cy0, cy1, z - .005, z + .005))
    add('in', 'frame_dark', bx(-34.22, -33.28, cy0 - .03, cy0 + .03, .05, 2.1))                   # Tür (Rahmen)
    add('in', 'steel_grey', bx(-34.18, -33.32, cy0 - .008, cy0 + .008, .1, 2.05))
    add('in', 'sign_y', bx(-33.42, -33.36, cy0 - .06, cy0 - .02, 1.0, 1.1), (.006, 1))
    for i, (x, y, z, m) in enumerate(((-35.6, 10.3, 0, 'cardboard'), (-35.0, 10.35, 0, 'cardboard_d'), (-35.3, 10.3, .5, 'cardboard_d'), (-34.2, 10.4, 0, 'case_od'))):
        add('in', m, bx(x - .28, x + .28, y - .22, y + .22, z, z + .48), (.01, 1))
    col('col_h2_cage', cx0, cx1, cy0 - .03, cy1, 0, ch)

    # ---------------------------------------------------------------- Kistenlager (Gruppe 'cs' = Teil cratestore: Spiel zeigt es erst nach dem Kauf)
    log('Kistenlager, Vorhang')
    def cs_place(x, y, n, front, word):
        """Bodenplatz für eine Holzkiste: gelber Rahmen mit Eckwinkeln, Nummer, Radstopp-Leiste an der Rückseite (Wand bzw. Fußweg)."""
        x0, x1, y0, y1 = x - CS_W / 2, x + CS_W / 2, y - CS_D / 2, y + CS_D / 2
        for a_ in ((x0, x1, y0, y0 + .06), (x0, x1, y1 - .06, y1), (x0, x0 + .06, y0, y1), (x1 - .06, x1, y0, y1)): add('cs', 'hazard_y', fquad(*a_, Z_LINE))
        for cx_, cy_, sx_, sy_ in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
            add('cs', 'paint_w', fquad(min(cx_, cx_ + sx_ * .22), max(cx_, cx_ + sx_ * .22), min(cy_, cy_ + sy_ * .05), max(cy_, cy_ + sy_ * .05), Z_TXT))
        floor_text('cs', 'paint_w', f'{word}{n}', .2, x, y + front * (CS_D / 2 - .2), 0 if front < 0 else pi, z=Z_TXT)
        yb = y - front * (CS_D / 2 - .06)                                         # Radstopp hinten (gelb-schwarz, abgerundet, verschraubt)
        add('cs', 'hazard_y', bx(x - .5, x + .5, yb - .05, yb + .05, 0, .09), (.02, 2))
        for k_ in range(4): add('cs', 'hazard_k', bx(x - .5 + k_ * .25 + .06, x - .5 + k_ * .25 + .16, yb - .052, yb + .052, .02, .088))
        for dx_ in (-.38, .38): add('cs', 'steel_grey', cyl(.018, .01, at=(x + dx_, yb, .09), seg=6))
        if rd.random() < .5: add('cs', 'hall_oil', fquad(x + rd.uniform(-.4, .1), x + rd.uniform(.15, .45), y - .2, y + rd.uniform(-.05, .2), .0018))
    for i, (x, y) in enumerate(CRATE_W, 1): cs_place(x, y, i, -1, 'W')
    for i, (x, y) in enumerate(CRATE_A, 1): cs_place(x, y, i, 1, 'A')
    floor_text('cs', 'hazard_y', 'WEAPON CRATES · 2 HIGH', .26, -26.0, 9.36, 0, maxw=4.0)
    floor_text('cs', 'hazard_y', 'AMMO CRATES · 2 HIGH', .26, -28.6, 4.58, 0, maxw=4.0)
    # Wandschild an der Nordwand + Pfostenschild am Fußweg, Wandleuchte (light_h2_8, Ausbau cratestore)
    for x_ in (-29.0, -22.5):
        sign('cs', (x_, 10.9, 2.55), pi, 1.4, .42, 'yellow', ('CRATE STORE', 'MAX 2 HIGH'))
    for x_ in (-30.0, -24.5):
        add('cs', 'steel_grey', bx(x_ - .09, x_ + .09, 4.5, 4.68, 0, .012), (.003, 1)); add('cs', 'frame_dark', bx(x_ - .03, x_ + .03, 4.56, 4.62, .012, 1.9), (.005, 1))
        sign('cs', (x_, 4.545, 1.62), 0, .72, .46, 'yellow', ('AMMO CRATES', 'STACK MAX 2'))
        col(f'col_h2_cssign_{int(-x_)}', x_ - .05, x_ + .05, 4.54, 4.64, 0, 1.92); GAL.add(f'col_h2_cssign_{int(-x_)}')
    add('cs', 'hall_frame', bx(-26.6, -25.4, 10.78, 10.94, 3.55, 3.7), (.01, 1)); add('cs', 'light_warm', bx(-26.55, -25.45, 10.7, 10.78, 3.56, 3.6))
    # PVC-Streifenvorhang am Durchbruch (Hallen-2-Seite, ohne Kollision): Laufschiene, überlappende Streifen, untere Kanten leicht versetzt
    xr = X_E - .12
    add('in', 'steel_grey', bx(xr - .05, xr + .05, ANX_Y0 + .02, ANX_Y1 - .02, ANX_H - .02, ANX_H + .08), (.006, 1))
    for yy in (ANX_Y0 + .15, ANX_C, ANX_Y1 - .15): add('in', 'frame_dark', bx(xr - .02, X_E, yy - .03, yy + .03, ANX_H + .02, ANX_H + .06))
    y = ANX_Y0 + .06; k_ = 0
    while y < ANX_Y1 - .1:
        e = min(y + .3, ANX_Y1 - .06); dz = rd.uniform(0, .04); dx = (k_ % 2) * .012
        add('in', 'hall_pvc', bx(xr - .006 - dx, xr - dx, y, e + .04, .05 + dz, ANX_H - .02))
        add('in', 'steel_grey', bx(xr - .03, xr + .01, y + .05, e - .05, ANX_H - .06, ANX_H - .01))
        y = e; k_ += 1

    # ---------------------------------------------------------------- Dach
    log('Dach')
    G = 'roof'
    TRX2 = [-31.36, -26.36, -21.36]
    for x in TRX2 + [X_W + .16, X_E - .14]:
        for side in (-1, 1):
            ibeam((x, 0, zr(0)), (x, side * 10.96, zr(10.96)), .45, .2, rn(side))
            if x in TRX2:
                yb = side * 9.3; zb = zr(9.3) - .45 / math.cos(ROOF_A)
                add(G, 'steel_blue', beam((x, side * 10.88, EAVE - 1.25), (x, yb, zb), .1, .1, up=(1, 0, 0)), (.005, 1))
        add(G, 'steel_blue', bx(x - .11, x + .11, -.35, .35, zr(0) - .5, zr(0) - .02), (.005, 1))
    PT = [.3, 2.35, 4.4, 6.45, 8.5, 10.55]
    for side in (-1, 1):
        for t in PT: ibeam(RP(X_W - .2, side, t), RP(X_E - .04, side, t), .16, .065, rn(side), 'steel_grey', .006, .006)
        for xa, xb in ((X_W + .16, -31.36), (-21.36, X_E - .14)):
            for ta, tb in ((PT[1], PT[3]), (PT[3], PT[1]), (PT[3], PT[5]), (PT[5], PT[3])):
                add(G, 'frame_dark', tube(RP(xa, side, ta, -.25), RP(xb, side, tb, -.25), .012, 4, caps=False))
    SKY = [(xc - 1.1, xc + 1.1, 5.45, 7.35) for xc in (-33.86, -28.86, -23.86, -18.86)]
    for side in (-1, 1):
        add(G, 'roof', sheet(lambda s, t, n, side=side: RP(s, side, t, n), X_W - .5, X_E - .02, 0.0, 11.62, SKY, .3, .04,
                             [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11], D=-rn(side)))
        for (x0, x1, t0, t1) in SKY:
            gb = bmesh.new()
            gb.faces.new([gb.verts.new(RP(x0, side, t0, .14)), gb.verts.new(RP(x1, side, t0, .14)), gb.verts.new(RP(x1, side, t1, .14)), gb.verts.new(RP(x0, side, t1, .14))])
            add(G, 'glass', gb)
            for (pa, pb) in (((x0, t0), (x1, t0)), ((x0, t1), (x1, t1)), ((x0, t0), (x0, t1)), ((x1, t0), (x1, t1))):
                add(G, 'hall_alu', beam(RP(pa[0], side, pa[1], .02), RP(pb[0], side, pb[1], .02), .08, .32, rn(side)), (.008, 1))
        zg = zr(11.62) + .16 - .06
        add(G, 'hall_frame', bx(X_W - .5, X_E - .25, side * 11.55 - .08, side * 11.55 + .08, zg - .1, zg + .06), (.012, 1))
        add(G, 'hall_frame', beam(RP(X_W - .47, side, 0, 0), RP(X_W - .47, side, 11.62, 0), .06, .24, rn(side)), (.008, 1))
        add(G, 'hall_frame', beam(RP(X_W - .5, side, .2, .06), RP(X_E - .02, side, .2, .06), .42, .025, rn(side)), (.006, 1))
        # Anschlussblech an die Hallenwand (Wandanschluss)
        add(G, 'hall_frame', beam(RP(X_E - .12, side, 0, .07), RP(X_E - .12, side, 11.62, .07), .2, .02, rn(side)), (.004, 1))
        add(G, 'hall_frame', beam(RP(X_E + .005, side, 0, .2), RP(X_E + .005, side, 11.62, .2), .03, .3, Vector((1, 0, 0))), (.004, 1))
    for ys in (-11.55, 11.55):
        add('shell', 'hall_frame', tube((X_W - .45, ys, .05), (X_W - .45, ys, zr(11.62) + .02), .055, 8))
        add('shell', 'hall_frame', tube((X_W - .45, ys, .05), (X_W - .7, ys, .02), .055, 8))
    for side in (-1, 1):                                                     # Sprinkler
        y = side * 4.4; z = zr(4.4) - .3
        add(G, 'sign_red', tube((X_W + .1, y, z), (X_E - .1, y, z), .05, 8, caps=False))
        x = X_W + 1.3
        while x < X_E - .5:
            add(G, 'frame_dark', tube((x, y, z + .05), (x, y, zr(4.4)), .008, 4, caps=False))
            add(G, 'sign_red', tube((x + 1.3, y, z - .05), (x + 1.3, y, z - .16), .012, 6))
            add(G, 'brass', cyl(.03, .02, at=(x + 1.3, y, z - .18), seg=6)); x += 2.5
    for i, (x, y, z, ln) in enumerate(((-24.5, -7.9, 5.65, 3.0), (-30.5, -7.9, 5.65, 3.0), (-20.0, 1.0, 5.8, 1.5), (-27.0, 1.5, 5.8, 1.5),
                                       (-33.5, 1.5, 5.8, 1.5), (-19.5, ANX_C, 5.8, 1.5), (-32.3, 8.4, 5.75, 1.5)), 1):
        fixture(x, y, z, 'x', ln); LIGHTS.append((f'light_h2_{i}', (x, y, z - .1), '#ffe2a8', 900 if ln < 2 else 700, 'point', None, None))
    LIGHTS.append(('light_h2_8', (-26.0, 10.6, 3.45), '#ffe9c0', 260, 'point', None, 'cratestore'))      # Wandleuchte Kistenlager
    for side, nm in ((-1, 's'), (1, 'n')):
        colbm(f'col_h2_roof_{nm}', beam(RP(X_W - .5, side, 5.81, .12), RP(X_E, side, 5.81, .12), 11.85, .2, rn(side)))

# ---------------------------------------------------------------- Plätze, Wege
# Hochregale: Reihe B (Nord, Bedienseite −y) und Reihe A (an der Südwand, Bedienseite +y); Nummern von der Einfahrt (Ost) aus
HRACKS = []
for x in (-23.5, -26.5, -29.5, -32.5):
    HRACKS += [(x, -5.65, 0.0), (x, -10.15, pi)]
NAV2 = [  # key, (x, y, z), station, zone   (Nummern bleiben: nav_h2_4 = CW ist der Anschluss des Labors, lab.glb)
    ('E0', (-17.4, ANX_C, 0), 'hall2', 'hall2'), ('E1', (-20.85, 7.65, 0), None, 'hall2'), ('E2', (-21.2, -7.9, 0), None, 'hall2'),
    ('C', (-27.0, 3.65, 0), None, 'hall2'), ('CW', (-34.6, 1.5, 0), None, 'hall2'), ('AW', (-35.0, -7.9, 0), None, 'hall2'),
    ('SF', (-24.1, 7.65, 0), None, 'hall2'), ('G0', (-29.0, 7.65, 0), None, 'hall2'), ('G1', (-32.3, 7.65, 0), 'cratestore', 'hall2'),
]
for i, x in enumerate((-23.5, -26.5, -29.5, -32.5)):
    NAV2.append((f'AI{i}', (x, -7.9, 0), None, 'hall2'))
for n, (x, y, rz) in enumerate(HRACKS, 1):
    NAV2.append((f'H{n}', (x, -6.95 if rz == 0 else -8.85, 0), f'hrack_{n}', 'hall2'))
EDGES2 = 'E0-E1 E1-QX QX-E2 QX-C C-LW LW-CW CW-AW E2-AI0 AI0-AI1 AI1-AI2 AI2-AI3 AI3-AW E1-SF SF-G0 G0-G1'.split()
for n in range(1, 9): EDGES2.append(f'AI{(n - 1) // 2}-H{n}')
NAV2 += [('QX', (-20.85, 3.65, 0), None, 'hall2'), ('LW', (-34.6, 3.65, 0), None, 'hall2')]      # Querweg × Fußweg Labor, Ecke zum Labor
NAVN2 = {k: f'nav_h2_{i}' for i, (k, *_r) in enumerate(NAV2)}

if not ONLY_CHECK:
    build()
    # ---------------------------------------------------------------- Objekte
    log('Objekte')
    hall2 = root('hall2', kind='hall2', size=json.dumps([20, 22]), floor=0.0, upgrade='hall2')
    galg = bpy.data.objects.new('h2_cratestore', None); bpy.context.scene.collection.objects.link(galg); galg.parent = hall2
    galg['upgrade'] = 'cratestore'; galg['part'] = 'cratestore'; galg['axis'] = 'z'
    OBJ = {}
    for (grp, mat), bm in ACC.items():
        me = bpy.data.meshes.new(f'hall2_{grp}_{mat}'); bm.to_mesh(me); bm.free(); me.materials.append(M(mat))
        o = bpy.data.objects.new(me.name, me); bpy.context.scene.collection.objects.link(o); o.parent = galg if grp == 'cs' else hall2
        OBJ[(grp, mat)] = o
    ACC.clear()
    tris = {}
    for (grp, mat), o in OBJ.items(): tris[grp] = tris.get(grp, 0) + sum(len(p.vertices) - 2 for p in o.data.polygons)
    log('Dreiecke je Gruppe:', tris, 'gesamt', sum(tris.values()))
    glassy = {'glass', 'light_warm', 'hall_red_lamp', 'hall_exit', 'screen'}
    if NOAO:
        for o in OBJ.values(): white_ao(o)
    else:
        log('AO-Bake …')
        gal_objs = [o for (g, m), o in OBJ.items() if g == 'cs']
        for o in gal_objs: o.hide_render = True                              # Halle ohne Kistenlager backen (es ist ein Ausbau)
        bake_all([o for (g, m), o in OBJ.items() if m not in glassy and g != 'cs' and m != 'hall_pvc'], dist=1.5)
        for o in OBJ.values(): o.hide_render = False
        # Galerie mit sichtbarer Halle (bake_all blendet nur OBJ-Objekte außerhalb der Liste aus → hier OBJ kurz leeren)
        _keep = dict(OBJ); OBJ.clear()
        bake_all([o for o in gal_objs if not any(o is _keep[k] for k in _keep if k[1] in glassy)], dist=1.0)
        OBJ.update(_keep)
        for (g, m), o in OBJ.items():
            if m in glassy: white_ao(o)
        log('AO fertig')
    for key in (('shell', 'brick'), ('shell', 'tin_red')):
        if key in OBJ: wear(OBJ[key], bottom=.7 if key[1] == 'brick' else 0, amount=.22, seed=8)
    rs = random.Random(13)
    spots = [((rs.uniform(-36, -17), rs.uniform(-10.5, 10.5)), rs.uniform(.6, 2.2), rs.uniform(.04, .1)) for _ in range(40)]
    spots += [((x, -7.9 + rs.uniform(-.6, .6)), rs.uniform(1.0, 1.6), .07) for x in np.arange(-34, -20, 1.6)]
    spots += [((rs.uniform(-21, -17), rs.uniform(-1, 9)), rs.uniform(.8, 1.6), .06) for _ in range(8)]
    grime(OBJ[('shell', 'concrete')], spots)

    # ---------------------------------------------------------------- Kollision + Marken
    log('Kollision, Marken')
    seen = set()
    for name, bm in COLS:
        nm = name; k = 1
        while nm in seen: k += 1; nm = f'{name}_{k}'
        seen.add(nm)
        me = bpy.data.meshes.new(nm); bm.to_mesh(me); bm.free()
        o = bpy.data.objects.new(nm, me); bpy.context.scene.collection.objects.link(o); o['col'] = 1
        o.parent = galg if name in GAL else hall2
        if name in ('col_h2_stair', 'col_h2_gdeck'): o['walk'] = 1
        o.hide_render = True; o.display_type = 'WIRE'
    log(len(COLS), 'col-Quader')
    for n, (x, y, rz) in enumerate(HRACKS, 1):
        mark(f'spot_hrack_{n}', (x, y, 0), hall2, rz, w=2.8, d=1.1, h=5.2)
    # Kistenlager: Bodenplätze (Marke = Kistenmitte, lokale −y = Vorderseite/Gabeltaschen zum Fahrweg), je 2 Kisten übereinander
    for i, (x, y) in enumerate(CRATE_W, 1): mark(f'spot_crate_w_{i}', (x, y, 0), hall2, 0.0, stack=2, w=CS_W, d=CS_D, kind='w', upgrade='cratestore')
    for i, (x, y) in enumerate(CRATE_A, 1): mark(f'spot_crate_a_{i}', (x, y, 0), hall2, pi, stack=2, w=CS_W, d=CS_D, kind='a', upgrade='cratestore')
    mark('spot_cratestore', (-26.0, 7.65, 0), hall2, 0.0, w=14.0, d=6.0, upgrade='cratestore')
    mark('spot_forklift_h2', (-17.5, -4.45, 0), hall2, pi / 2, foot=json.dumps([3.9, 1.2]))      # Stapler-Parkplatz an der Ladestation (mit Halle 2)
    for i, yc in enumerate((-1.6, .4, 2.4), 1): mark(f'spot_stage_h2_{i}', (-18.15, yc, 0), hall2, pi / 2, pallet=1)
    def b2t(v): return [round(v[0], 3), round(v[2], 3), round(-v[1], 3)]
    for name, at, colr_, power, kind, aim, upg in LIGHTS:
        pr = dict(color=colr_, power=power, kind=kind)
        if upg: pr['upgrade'] = upg
        mark(name, at, hall2, 0.0, **pr)
    LINKS2 = {k: [] for k, *_r in NAV2}
    for e in EDGES2:
        a, b = e.split('-'); LINKS2[a].append(NAVN2[b]); LINKS2[b].append(NAVN2[a])
    LINKS2['E0'].append('nav_7')                                             # Knoten vor dem Durchbruch in hall.glb
    for k, at, st, zn in NAV2:
        pr = {'links': json.dumps(LINKS2[k]), 'zone': zn}
        if st: pr['station'] = st
        mark(NAVN2[k], at, hall2, 0.0, **pr)
    out = export_lib([hall2], 'hall2')
    log('Export fertig')

# ================================================================ Prüfung (beide GLBs frisch importiert)
log('Prüfung')
clear_scene()
for m in list(bpy.data.materials):
    if m.users == 0: bpy.data.materials.remove(m)
def imp(path):
    before = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=path); return [o for o in bpy.data.objects if o not in before]
IMP_H = imp(os.path.join(ASSETS, 'hall.glb')); IMP_2 = imp(os.path.join(ASSETS, 'hall2.glb'))
ALLO = IMP_H + IMP_2
bpy.context.view_layer.update()
def obb(o):
    W = {}
    for v in o.data.vertices:
        p = o.matrix_world @ v.co; W[(round(p.x, 3), round(p.y, 3), round(p.z, 3))] = p
    W = list(W.values())
    lo = Vector([min(p[i] for p in W) for i in range(3)]); hi = Vector([max(p[i] for p in W) for i in range(3)])
    aabb = ((lo + hi) / 2, [Vector((1, 0, 0)), Vector((0, 1, 0)), Vector((0, 0, 1))], [(hi - lo)[i] / 2 + 1e-4 for i in range(3)])
    if len(W) != 8: return aabb
    v0 = W[0]; others = sorted(W[1:], key=lambda p: (p - v0).length); ax = []
    for p in others:                                  # drei zueinander senkrechte Kanten ab Ecke 0
        e = p - v0
        if e.length < 1e-5 or any(abs(e.normalized().dot(a.normalized())) > .03 for a in ax): continue
        ax.append(e)
        if len(ax) == 3: break
    if len(ax) < 3: return aabb
    c = sum(W, Vector()) / 8
    return (c, [a.normalized() for a in ax], [a.length / 2 for a in ax])
def pdist(p, B):
    c, ax, h = B; d = p - c; out = 0.0
    for a, hh in zip(ax, h):
        t = d.dot(a); e = max(0.0, abs(t) - hh); out += e * e
    return math.sqrt(out)
CB = []
for o in ALLO:
    if o.type == 'MESH' and o.get('col'):
        B = obb(o); zs = [(o.matrix_world @ v.co).z for v in o.data.vertices]
        c, ax, h = B; ex = [sum(abs(ax[k][i]) * h[k] for k in range(3)) for i in range(3)]
        CB.append(dict(name=o.name, B=B, z0=min(zs), z1=max(zs), walk=bool(o.get('walk')), annex=o.get('of') in ('annex_wall', 'door_yard'),
                       gal=o.parent is not None and o.parent.name == 'h2_gallery', lo=(c.x - ex[0], c.y - ex[1]), hi=(c.x + ex[0], c.y + ex[1])))
MK = {o.name: o for o in ALLO if o.type == 'EMPTY'}
NODES = {}
for n, o in MK.items():
    if n.startswith('nav_'):
        NODES[n] = dict(p=o.matrix_world.translation.copy(), links=json.loads(o['links']), zone=o.get('zone'), station=o.get('station'))
ERR = []; WARN = []
# 1) Pflicht-Marken aus AUSBAU.md
need = ['annex_wall', 'spot_sorter', 'spot_assembler', 'spot_modbot', 'spot_server', 'spot_air', 'spot_cart', 'spot_jack', 'spot_forklift',
        'spot_pallets', 'spot_belt_0', 'spot_belt_1', 'spot_fill_w', 'spot_fill_a', 'spot_returns', 'spot_jig', 'spot_recycle', 'spot_forklift_h2',
        'spot_crate_w_1', 'spot_crate_w_9', 'spot_crate_a_1', 'spot_crate_a_8', 'spot_stage_1', 'spot_stage_h2_1', 'spot_vault', 'spot_vault_door',
        'spot_door_yard', 'spot_dumpster', 'hall.door_yard'] + [f'spot_packbot_{i}' for i in (1, 2, 3)] + [f'spot_staff_{i}' for i in range(1, 5)] + [f'spot_hrack_{i}' for i in range(1, 9)]
need += [f'spot_loader_{b}_0' for b in (1, 2, 3)] + [f'spot_loader_{b}_1' for b in (1, 2, 3)]
names = {o.name for o in ALLO}
for n in need:
    if n not in names: ERR.append(f'Marke fehlt: {n}')
for zid in ('z_racks', 'z_workshop', 'z_dock2', 'z_dock3', 'z_showroom', 'z_range'):
    if f'zone_{zid}_1' not in names: ERR.append(f'Zone fehlt: {zid}')
if not any(n.startswith('light_h2_') for n in names): ERR.append('light_h2_* fehlen')
if not any(n.startswith('nav_h2_') for n in names): ERR.append('nav_h2_* fehlen')
for n in ('spot_spawn', 'spot_rack_1', 'spot_pack_1', 'spot_bench_1', 'spot_chute', 'spot_pad', 'spot_range', 'spot_bay_1', 'spot_shutter_1'):
    if n not in names: ERR.append(f'alte Marke fehlt: {n}')
annex = next((o for o in ALLO if o.get('part') == 'annex_wall'), None)
if not annex or not any(c.get('col') for c in annex.children): ERR.append('annex_wall ohne eigene col')
# 2) Links beidseitig, Ziele vorhanden, Zusammenhang
for n, d in NODES.items():
    for l in d['links']:
        if l not in NODES: ERR.append(f'{n} → unbekannter Nachbar {l}')
        elif n not in NODES[l]['links']: ERR.append(f'Link nur einseitig: {n} → {l}')
seen = {'nav_0'}; st = ['nav_0']
while st:
    n = st.pop()
    for l in NODES[n]['links']:
        if l in NODES and l not in seen: seen.add(l); st.append(l)
for n in NODES:
    if n not in seen: ERR.append(f'nav nicht verbunden: {n}')
# 3) Grundflächen von Möbeln/Maschinen (2D-Quader, lokal) an den Marken
PFOOT = {'rack': (-1.59, 1.59, -.455, .455), 'bench': (-1.7, 1.7, -.65, .5), 'pack': (-1.05, 1.1, -.62, .62),     # bench = p_workbench + Sammelkiste, pack = p_packlow 'desk': (-.805, .805, -1.037, .405),
         'safe': (-.467, .485, -.452, .353), 'pegwall': (-1.6, 1.6, -.25, .45), 'range': (-.86, .86, -3.87, 3.85), 'hrack': (-1.4, 1.4, -.55, .55)}
FOOT = []
def foot2(name, at, rz, x0, x1, y0, y1, kind):
    c, s_ = math.cos(rz), math.sin(rz)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    C = Vector((at.x + cx * c - cy * s_, at.y + cx * s_ + cy * c, 0))
    FOOT.append(dict(name=name, kind=kind, B=(C, [Vector((c, s_, 0)), Vector((-s_, c, 0)), Vector((0, 0, 1))], [(x1 - x0) / 2, (y1 - y0) / 2, 50.0])))
for n, o in MK.items():
    if not n.startswith('spot_'): continue
    at = o.matrix_world.translation; rz = o.matrix_world.to_euler().z; k = n.split('_')[1]
    if k in PFOOT: foot2(n, at, rz, *PFOOT[k], 'prop')
    elif o.get('foot'):
        fw, fd = json.loads(o['foot']) if isinstance(o['foot'], str) else list(o['foot'])
        foot2(n, at, rz, -fw / 2, fw / 2, -fd / 2, fd / 2, 'machine')
for grp in ('belt', 'loader_1', 'loader_2', 'loader_3'):
    pts = [MK[f'spot_{grp}_{i}'].matrix_world.translation for i in range(6) if f'spot_{grp}_{i}' in MK]
    for a, b in zip(pts, pts[1:]):
        d = (b - a); L = d.length; rz = math.atan2(d.y, d.x)
        foot2(f'{grp}:{a.x:.1f},{a.y:.1f}', a, rz, -.35, L + .35, -.35, .35, 'machine')
FENCE = []
for n, o in MK.items():
    if n.startswith('zone_'):
        at = o.matrix_world.translation; rz = o.matrix_world.to_euler().z; d = Vector((math.cos(rz), math.sin(rz), 0))
        hl = float(o.get('len', 2.4)) / 2                    # Feldlänge (Prop len, Standard 2,4 m)
        FENCE.append(dict(name=n, zone=o['zone'], a=at - d * hl, b=at + d * hl, rz=rz, at=at, hl=hl))
def seg_x(p, q, a, b):                                    # schneiden sich die Strecken p–q und a–b (2D)?
    def cr(o, u, v): return (u.x - o.x) * (v.y - o.y) - (u.y - o.y) * (v.x - o.x)
    d1, d2, d3, d4 = cr(a, b, p), cr(a, b, q), cr(p, q, a), cr(p, q, b)
    return (d1 * d2 < 0) and (d3 * d4 < 0)
def seg_d(p, a, b):
    ab = b - a; t = max(0, min(1, (p - a).dot(ab) / max(ab.length_squared, 1e-9))); return (a + ab * t - p).length
# 4) Kanten: ≥ 0,6 m zu col-Quadern (Gang ≥ 1,2 m), ≥ 0,35 m zu Möbeln/Maschinen, Zäune nur in die eigene Zone
R_COL, R_FOOT = .58, .35
done = set(); minc = []
for n, d in NODES.items():
    for l in d['links']:
        if (l, n) in done or l not in NODES: continue
        done.add((n, l)); a3, b3 = d['p'], NODES[l]['p']
        zones = {d['zone'], NODES[l]['zone']}
        L = (b3 - a3).length; steps = max(2, int(L / .08))
        worst = (9, None)
        ex0, ex1 = min(a3.x, b3.x) - 1, max(a3.x, b3.x) + 1; ey0, ey1 = min(a3.y, b3.y) - 1, max(a3.y, b3.y) + 1
        near = [C for C in CB if C['hi'][0] > ex0 and C['lo'][0] < ex1 and C['hi'][1] > ey0 and C['lo'][1] < ey1]
        for i in range(steps + 1):
            p = a3.lerp(b3, i / steps)
            for C in near:
                if C['walk'] or C['annex']: continue
                if C['z1'] < p.z + .31 or C['z0'] > p.z + 1.75: continue
                for hgt in (.35, .9, 1.5):
                    q = p + Vector((0, 0, hgt))
                    if q.z < C['z0'] - .01 or q.z > C['z1'] + .01: continue
                    dd = pdist(q, C['B'])
                    if dd < worst[0]: worst = (dd, C['name'])
            for F in FOOT:
                if abs(p.z) > .5: continue
                dd = pdist(Vector((p.x, p.y, 0)), F['B'])
                if dd < R_FOOT: ERR.append(f'Kante {n}–{l} durch Platz {F["name"]} ({dd:.2f} m)'); break
        minc.append((worst[0], n, l, worst[1]))
        thr = .42 if {d['station'], NODES[l]['station']} & {'vault', 'vault_door', 'door_yard'} else R_COL   # Durchgang durch 1-m-Tür
        if worst[0] < thr: ERR.append(f'Kante {n}–{l} zu nah an {worst[1]} ({worst[0]:.2f} m)')
        if abs(a3.z) < .5 and abs(b3.z) < .5:
            for F in FENCE:
                if seg_x(a3.to_2d(), b3.to_2d(), F['a'].to_2d(), F['b'].to_2d()) and F['zone'] not in zones:
                    ERR.append(f'Kante {n}–{l} kreuzt Zaun {F["name"]} (Zone {F["zone"]}) ohne Zonen-Knoten')
                elif F['zone'] not in zones:
                    dd = min(seg_d(F['a'].to_2d(), a3.to_2d(), b3.to_2d()), seg_d(F['b'].to_2d(), a3.to_2d(), b3.to_2d()),
                             seg_d(a3.to_2d(), F['a'].to_2d(), F['b'].to_2d()), seg_d(b3.to_2d(), F['a'].to_2d(), F['b'].to_2d()))
                    if dd < R_FOOT: ERR.append(f'Kante {n}–{l} streift Zaun {F["name"]} ({dd:.2f} m)')
minc.sort()
log('engste Kanten:', ', '.join(f'{a}–{b} {d:.2f} m ({c})' for d, a, b, c in minc[:6]))
# 5) Maschinenplätze nicht in Wänden/col (Bodenquader ≤ 1,9 m) und nicht übereinander
for F in FOOT:
    if F['kind'] != 'machine': continue
    for C in CB:
        if C['walk'] or C['z0'] > 1.6 or C['z1'] < .3 or C['annex']: continue
        c, ax, h = F['B']; pts = [c + ax[0] * sx_ * h[0] * .98 + ax[1] * sy_ * h[1] * .98 + Vector((0, 0, 1.0)) for sx_ in (-1, 0, 1) for sy_ in (-1, 0, 1)]
        if any(pdist(q, C['B']) < .005 for q in pts) and not C['name'].startswith('col_chain'):
            ERR.append(f'Maschinenplatz {F["name"]} überlappt {C["name"]}')
# 6) Flutfüllung (Spielfigur r = 0,32): Startzustand – Zonen dicht, freie Stationen erreichbar; je Zone offen; alles offen
RES, RP_ = .05, .32
gx = np.arange(-36.5, 16.0, RES); gy = np.arange(-11.0, 11.0, RES)
GXX, GYY = np.meshgrid(gx, gy, indexing='ij')
def rast(mask, c, ax, h, r):
    ext = abs(ax[0].x) * h[0] + abs(ax[1].x) * h[1] + r, abs(ax[0].y) * h[0] + abs(ax[1].y) * h[1] + r
    i0, i1 = np.searchsorted(gx, c.x - ext[0]), np.searchsorted(gx, c.x + ext[0])
    j0, j1 = np.searchsorted(gy, c.y - ext[1]), np.searchsorted(gy, c.y + ext[1])
    if i1 <= i0 or j1 <= j0: return
    X = GXX[i0:i1, j0:j1] - c.x; Y = GYY[i0:i1, j0:j1] - c.y
    m = (np.abs(X * ax[0].x + Y * ax[0].y) <= h[0] + r) & (np.abs(X * ax[1].x + Y * ax[1].y) <= h[1] + r)
    mask[i0:i1, j0:j1] |= m
def flat(B):                                           # Quader mit (fast) senkrechter Achse → 2D
    c, ax, h = B; k = max(range(3), key=lambda i: abs(ax[i].z))
    o2 = [i for i in range(3) if i != k]
    a0, a1 = Vector((ax[o2[0]].x, ax[o2[0]].y, 0)), Vector((ax[o2[1]].x, ax[o2[1]].y, 0))
    return c, [a0.normalized() if a0.length > 1e-6 else a0, a1.normalized() if a1.length > 1e-6 else a1], [h[o2[0]] * a0.length, h[o2[1]] * a1.length]
BASE = np.zeros(GXX.shape, bool)
for C in CB:
    if C['walk'] or C['z1'] < .31 or C['z0'] > 1.75 or C['annex'] or C['gal']: continue
    c, ax, h = flat(C['B']); rast(BASE, c, ax, h, RP_)
def fences(mask, skip=()):
    for F in FENCE:
        if F['zone'] in skip: continue
        d = (F['b'] - F['a']).normalized(); rast(mask, F['at'], [Vector((d.x, d.y, 0)), Vector((-d.y, d.x, 0))], [F['hl'], .05], RP_)
def feet(mask, which):
    for F in FOOT:
        if which(F['name']): c, ax, h = F['B']; rast(mask, c, ax, h, RP_)
def flood(mask, start):
    free = ~mask; i, j = np.searchsorted(gx, start[0]), np.searchsorted(gy, start[1])
    try:
        from scipy import ndimage
        lab, _ = ndimage.label(free); return lab == lab[i, j]
    except Exception:
        reach = np.zeros_like(free); reach[i, j] = True; st = [(i, j)]; W_, H_ = free.shape
        while st:
            a, b = st.pop()
            for da, db in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                p, q = a + da, b + db
                if 0 <= p < W_ and 0 <= q < H_ and free[p, q] and not reach[p, q]: reach[p, q] = True; st.append((p, q))
        return reach
def at_node(R, n):
    p = NODES[n]['p']; i, j = np.searchsorted(gx, p.x), np.searchsorted(gy, p.y)
    return bool(R[max(0, i - 1):i + 2, max(0, j - 1):j + 2].any())
START_PROPS = lambda nm: nm in ('spot_rack_1', 'spot_rack_2', 'spot_bench_1', 'spot_pack_1', 'spot_desk', 'spot_safe')
SPAWN = (-13.0, 9.3)
annex_mask = np.zeros(GXX.shape, bool)
for C in CB:
    if C['annex']: c, ax, h = flat(C['B']); rast(annex_mask, c, ax, h, RP_)
m0 = BASE | annex_mask; fences(m0); feet(m0, START_PROPS)
R0 = flood(m0, SPAWN)
INSIDE = lambda d: abs(d['p'].z) < .5 and gx[0] < d['p'].x < 15.85
for n, d in NODES.items():
    if not INSIDE(d): continue
    r = at_node(R0, n)
    if d['zone'] is None and not r: ERR.append(f'Start: freier Knoten {n} ({d["station"]}) nicht erreichbar')
    if d['zone'] not in (None, 'hall2') and r: ERR.append(f'Start: Zone {d["zone"]} nicht dicht – {n} ({d["station"]}) erreichbar')
    if n.startswith('nav_h2') and r: ERR.append(f'Start: Halle 2 erreichbar über {n}')
DEP = {'z_dock3': ('z_dock2',)}
for zid in ('z_racks', 'z_workshop', 'z_dock2', 'z_dock3', 'z_showroom', 'z_range'):
    m = BASE | annex_mask; fences(m, skip=(zid,) + DEP.get(zid, ())); feet(m, START_PROPS); R = flood(m, SPAWN)
    for n, d in NODES.items():
        if not INSIDE(d): continue
        if d['zone'] == zid and not at_node(R, n): ERR.append(f'Zone {zid} offen: {n} ({d["station"]}) trotzdem nicht erreichbar')
        if d['zone'] not in (None, 'hall2', zid) + DEP.get(zid, ()) and at_node(R, n): ERR.append(f'Zone {zid} offen: fremde Zone {d["zone"]} erreichbar ({n})')
mall = BASE.copy(); feet(mall, lambda nm: True)
for C in CB:
    if C['gal'] and not C['walk'] and C['z0'] < 1.75 and C['z1'] > .31: c, ax, h = flat(C['B']); rast(mall, c, ax, h, RP_)
RA = flood(mall, SPAWN)
for n, d in NODES.items():
    if INSIDE(d) and not at_node(RA, n): ERR.append(f'Voll ausgebaut (alle Möbel/Maschinen/Galerie): {n} ({d["station"]}) nicht erreichbar')
log(f'Prüfung: {len(NODES)} nav-Knoten, {len(done)} Kanten, {len(CB)} col-Quader, {len(FOOT)} Plätze, {len(FENCE)} Zaunfelder')
ERR = list(dict.fromkeys(ERR))
for e in ERR: print('PRÜFUNG FEHLER:', e)
print('PRÜFUNG OK' if not ERR else f'PRÜFUNG: {len(ERR)} Fehler')
if NOPREV or ONLY_CHECK: raise SystemExit

# ================================================================ Vorschauen (nur Ansicht; nach dem Export)
log('Vorschau')
sc = bpy.context.scene
try: sc.eevee.taa_render_samples = 24
except Exception: pass
for o in ALLO:
    if o.type == 'MESH' and (o.get('col') or o.name.startswith('col_')): o.hide_render = True
    if o.type == 'MESH' and len(o.data.color_attributes) and 'AO' not in o.data.color_attributes:
        src = o.data.color_attributes[0]; n = len(src.data); buf = np.empty(n * 4, dtype=np.float32); src.data.foreach_get('color', buf)
        dst = o.data.color_attributes.new('AO', src.data_type, src.domain); dst.data.foreach_set('color', buf)
def pmat(name, hexc, emit=0):
    m = _g['mat']('_prev_' + name, hexc, .6, 0, emit=hexc if emit else None, ei=emit or 1.0); m['_prev_ao'] = 1; return m
def pobj(name, bm, m, tag):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m)
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); o['nogame'] = 1; o['_tag'] = tag; return o
PO = []
# echte Einrichtung aus props.glb an die Plätze (Regale, Werkbänke, Packplätze, Tisch, Tresor, Lochwände, Schießstand, Lkw)
PROPMAP = {'rack': 'p_rack', 'bench': 'p_bench', 'pack': 'p_pack', 'desk': 'p_desk', 'safe': 'p_safe', 'chute': 'p_chute',
           'pegwall': 'p_pegwall', 'range': 'p_range', 'bay': 'p_truck', 'shutter': 'p_shutter'}
IMP_P = imp(os.path.join(ASSETS, 'props.glb'))
for o in IMP_P:
    o.hide_render = True
    if o.type == 'MESH' and len(o.data.color_attributes) and 'AO' not in o.data.color_attributes:
        src = o.data.color_attributes[0]; n = len(src.data); buf = np.empty(n * 4, dtype=np.float32); src.data.foreach_get('color', buf)
        dst = o.data.color_attributes.new('AO', src.data_type, src.domain); dst.data.foreach_set('color', buf)
proots = {o.name: o for o in IMP_P if o.parent is None}
def dup(o, parent=None):
    c = o.copy(); sc.collection.objects.link(c); c['nogame'] = 1; c['_tag'] = 'prop'
    if parent: c.parent = parent; c.matrix_parent_inverse = o.matrix_parent_inverse.copy()
    c.hide_render = 'col' in o.name or o.type != 'MESH'
    for ch in o.children: dup(ch, c)
    return c
for n, o in MK.items():
    k = n.split('_')[1] if n.startswith('spot_') else None
    if k in PROPMAP and PROPMAP[k] in proots:
        c = dup(proots[PROPMAP[k]]); c.matrix_world = o.matrix_world.copy()
# Platzhalter: Bauzaun (p_fence kommt aus auto.glb), Band, Maschinen, Hochregale, Fahrzeuge
M_F, M_T, M_C = pmat('fence', '#9aa0a6'), pmat('tarp', '#e8762b'), pmat('foot', '#8d8a84')
for F in FENCE:
    at, rz = F['at'], F['rz']; parts = []
    for s_ in (-1.18, 1.18): parts.append((M_F, bx(s_ - .02, s_ + .02, -.02, .02, .12, 2.0)))
    for z in (.14, 1.98): parts.append((M_F, bx(-1.18, 1.18, -.015, .015, z - .015, z + .015)))
    parts.append((M_T, bx(-1.15, 1.15, -.01, .0, .35, 1.75)))
    for s_ in (-1.2, 1.2): parts.append((M_C, bx(s_ - .1, s_ + .1, -.33, .33, 0, .14)))
    for m, b in parts: b.transform(Matrix.Translation(at) @ Matrix.Rotation(rz, 4, 'Z')); PO.append(pobj('_fence', b, m, 'fence'))
M_B, M_L = pmat('belt', '#2a6fd6'), pmat('belt_leg', '#3a3d42')
for grp in ('belt', 'loader_1', 'loader_2', 'loader_3'):
    pts = [MK[f'spot_{grp}_{i}'].matrix_world.translation for i in range(6) if f'spot_{grp}_{i}' in MK]
    for a, b in zip(pts, pts[1:]):
        d = b - a; L = d.length; rz = math.atan2(d.y, d.x)
        for m, bb in ((M_B, bx(-.35, L + .35, -.35, .35, .68, .8)), (M_L, bx(.05, .12, -.3, .3, 0, .68)), (M_L, bx(L - .12, L - .05, -.3, .3, 0, .68))):
            bb.transform(Matrix.Translation(a) @ Matrix.Rotation(rz, 4, 'Z')); PO.append(pobj('_belt', bb, m, 'machine'))
MCOL = {'sorter': '#2a6fd6', 'assembler': '#d6402a', 'modbot': '#e0a020', 'air': '#40a040', 'server': '#222a40', 'forklift': '#e0c020',
        'cart': '#c03030', 'jack': '#d07020', 'pallets': '#a87a49', 'staff': '#ffffff'}
MH = {'sorter': 1.9, 'assembler': 1.8, 'modbot': 1.6, 'air': 1.0, 'server': 2.0, 'forklift': 2.2, 'cart': 1.2, 'jack': 1.2, 'pallets': .86}
for F in FOOT:
    k = F['name'].split('_')[1] if F['name'].startswith('spot_') else None
    if k not in MH: continue
    c, ax, h = F['B']; rz = math.atan2(ax[0].y, ax[0].x)
    b = bx(-h[0], h[0], -h[1], h[1], 0, MH[k]); b.transform(Matrix.Translation((c.x, c.y, 0)) @ Matrix.Rotation(rz, 4, 'Z'))
    PO.append(pobj('_mach_' + k, b, pmat(k, MCOL[k]), 'machine'))
    fr = bx(-.1, .1, -h[1] - .12, -h[1], 0, MH[k] * .6); fr.transform(Matrix.Translation((c.x, c.y, 0)) @ Matrix.Rotation(rz, 4, 'Z'))
    PO.append(pobj('_machf_' + k, fr, pmat('front', '#ff2020'), 'machine'))
M_HU, M_HB, M_PAL = pmat('hr_up', '#2f5f9e'), pmat('hr_beam', '#e8762b'), pmat('hr_pal', '#a87a49')
for n, o in MK.items():
    if not n.startswith('spot_hrack_'): continue
    parts = []
    for s_ in (-1.38, 0, 1.38):
        for t_ in (-.5, .5): parts.append((M_HU, bx(s_ - .04, s_ + .04, t_ - .04, t_ + .04, 0, 5.2)))
    for z in (.0, 1.3, 2.6, 3.9):
        for t_ in (-.5, .5): parts.append((M_HB, bx(-1.4, 1.4, t_ - .03, t_ + .03, z + .12, z + .24)))
        if z < 3:
            for s_ in (-.69, .69): parts.append((M_PAL, bx(s_ - .6, s_ + .6, -.4, .4, z + .24, z + .9)))
    for m, b in parts: b.transform(o.matrix_world); PO.append(pobj('_hrack', b, m, 'hrack'))
for n, o in MK.items():                                                    # Sitzende Figuren-Platzhalter in der Pausenecke
    if n.startswith('spot_staff_'):
        b = cyl(.17, .75, at=(0, 0, .46), seg=10); b.transform(o.matrix_world); PO.append(pobj('_staff', b, pmat('staffc', '#f2f2f2'), 'machine'))
        b = dome(.13, at=(0, 0, 1.2), seg=10, rings=4); b.transform(o.matrix_world); PO.append(pobj('_staffh', b, pmat('staffh', '#d0a080'), 'machine'))
# nav-Netz als Linien, Knoten als Punkte (Zonen-Knoten orange, Galerie violett)
M_N, M_NZ, M_NG = pmat('nav', '#ff1d1d', 2.0), pmat('navz', '#ff9a1d', 2.0), pmat('navg', '#b040ff', 2.0)
for n, d in NODES.items():
    m = M_NG if d['zone'] == 'gallery' else M_NZ if d['zone'] else M_N
    b = cyl(.16, .06, at=(d['p'].x, d['p'].y, d['p'].z + .04), seg=10); PO.append(pobj('_navn', b, m, 'nav'))
for (n, l) in done:
    a, b = NODES[n]['p'] + Vector((0, 0, .07)), NODES[l]['p'] + Vector((0, 0, .07))
    PO.append(pobj('_nave', beam(a, b, .07, .025), M_N if not (NODES[n]['zone'] or NODES[l]['zone']) else M_NZ, 'nav'))
LBL = []
for n, o in MK.items():
    if n.startswith(('spot_', )) and not n.startswith(('spot_belt', 'spot_loader', 'spot_shutter')):
        at = o.matrix_world.translation; b = text_bm(n.replace('spot_', ''), .36); b.transform(Matrix.Translation((at.x, at.y, 9.8)))
        LBL.append(pobj('_lbl', b, pmat('label', '#101010'), 'label'))
for zid in ('z_racks', 'z_workshop', 'z_dock2', 'z_dock3', 'z_showroom', 'z_range'):
    fs = [F for F in FENCE if F['zone'] == zid]; c = sum((F['at'] for F in fs), Vector()) / len(fs)
    b = text_bm(zid, .5); b.transform(Matrix.Translation((c.x, c.y + .6, 9.8))); LBL.append(pobj('_lblz', b, pmat('labelz', '#b01010'), 'label'))
for o in ALLO:
    if o.type == 'EMPTY' and o.name.startswith('light_'):
        L = bpy.data.lights.new('_pl_' + o.name, 'SPOT' if o.get('kind') == 'spot' else 'POINT'); L.energy = float(o.get('power', 500)) * .9
        cc = o.get('color', '#ffe2a8'); L.color = tuple(_lin(int(cc[i:i + 2], 16) / 255) for i in (1, 3, 5))
        try: L.shadow_soft_size = .3
        except Exception: pass
        lo = bpy.data.objects.new('_pl_' + o.name, L); sc.collection.objects.link(lo); lo.location = o.matrix_world.translation; lo['nogame'] = 1
        if o.get('aim'):
            a = json.loads(o['aim']); lo.rotation_euler = (Vector((a[0], -a[2], a[1])) - lo.location).to_track_quat('-Z', 'Y').to_euler(); L.spot_size = 1.2
ROOFS = [o for o in ALLO if o.type == 'MESH' and ('_roof_' in o.name)]
GALS = [o for o in ALLO if o.type == 'MESH' and o.parent is not None and o.parent.name == 'h2_gallery' and not o.get('col')]
cam = bpy.data.objects.get('_prev_cam') or bpy.data.objects.new('_prev_cam', bpy.data.cameras.new('_prev_cam'))
if cam.name not in sc.collection.objects: sc.collection.objects.link(cam)
cam['nogame'] = 1
def shot(name, eye, target, lens=24, res=(1280, 720), roof=True, ortho=None, labels=False, nav=False, fences_=True, annex=True, sun=(.9, .3, .25), machines=True):
    for o in PO:
        t = o['_tag']; o.hide_render = (t == 'nav' and not nav) or (t == 'fence' and not fences_) or (t in ('machine',) and not machines)
    for o in LBL: o.hide_render = not labels
    for o in ROOFS: o.hide_render = not roof
    if annex is not None:                              # glTF-Import: Teil = Empty + Mesh-Kind (+ col)
        for o in [annex] + list(annex.children):
            if not o.get('col'): o.hide_render = not annex_vis[0]
    cam.data.type = 'ORTHO' if ortho else 'PERSP'
    if ortho: cam.data.ortho_scale = ortho
    preview(name, eye, target, lens=lens, res=res, ground=False, sun=sun)
annex_vis = [True]
def view(name, *a, annex_closed=True, **k): annex_vis[0] = annex_closed; shot(name, *a, annex=annex, **k)
view('hall2-top', (-10.2, -.001, 70), (-10.2, 0, 0), res=(1800, 900), roof=False, ortho=54, labels=True, nav=True, sun=(.3, .2, .4), annex_closed=False)
view('hall2-top-zaeune', (0, -.001, 60), (0, 0, 0), res=(1500, 1030), roof=False, ortho=34.5, labels=False, nav=False, sun=(.3, .2, .4), machines=False)
view('hall2-innen', (-17.6, 3.0, 2.1), (-31.0, 7.0, 2.4), lens=20, annex_closed=False)
view('hall2-galerie', (-21.0, -2.0, 1.7), (-31.0, 9.0, 2.6), lens=22, annex_closed=False)
view('hall2-gasse', (-20.2, -7.9, 1.65), (-36.0, -7.9, 2.2), lens=22, annex_closed=False)
view('hall2-durchbruch', (-8.6, 7.9, 1.65), (-24.0, 8.6, 1.6), lens=24, annex_closed=False)
view('hall2-annex-zu', (-9.4, 6.9, 1.65), (-16.0, 8.4, 1.6), lens=22, annex_closed=True, fences_=False, machines=False)
view('hall2-von-galerie', (-29.3, 9.8, ZD + 1.65), (-20.0, -3.0, 1.5), lens=20, annex_closed=False)
view('hall2-pause', (-10.6, -1.2, 1.7), (-15.2, -2.6, 1.0), lens=22, machines=False)
view('hall2-zaeune', (-1.5, -1.0, 2.6), (8.5, -6.0, 1.0), lens=22)
view('hall2-band', (-6.2, 1.4, 2.4), (-11.5, 5.0, .8), lens=22)
view('hall2-aussen', (-52.0, 26.0, 18.0), (-22.0, 0.0, 3.0), lens=30, annex_closed=False)
log('fertig')
