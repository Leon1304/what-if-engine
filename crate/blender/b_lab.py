# Crate & Caliber – geheimes Labor → crate/assets/lab.glb (Wurzel `lab`, WELT-Koordinaten wie hall.glb/hall2.glb; siehe crate/LABOR.md Abschnitt 5)
# Lage: Anbau an der freien WESTSEITE von Halle 2 (außen x −48,30…−36,76, y −4,30…4,30; Halle-2-Westwand außen x −36,72…−36,76).
#   Zugang: Geheimtür in der Westwand von Halle 2 (innen x −36,30), getarnt als Werkzeug-Lochwand (Teil `door`, Drehgelenk x −36,17 / y 0,42,
#   Achse z, open −1,5 = schwenkt in die Halle). Dahinter Wandöffnung y 0,55…1,75, z 0…2,2 (muss in hall2.glb ausgeschnitten werden, siehe Bericht),
#   kurzer Gang/Schleuse (x −38,85…−36,76: Schutzanzüge/Masken/Stiefel – hazmat_corner(), Spinde, Waschbecken, Regal), Streifenvorhang, Laborraum x −48,05…−39,00, y −4,05…4,05.
#   Pultdach (3,36 m an der Hallenwand → 3,02 m Traufe West) unter den Fensterbänken der Halle 2 (3,44 m).
# Inhalt: Folie/Latten an den Wänden, Epoxidboden mit Ablauf, Fliesen hinter dem Reaktor, Abzugshaube mit Rohr durchs Dach, Lüftungsrohre,
#   Grow-Lichtleisten, Leuchtstoffröhren, Kabelpritschen + Steckdosen, Verteilerkasten, Planen, Fantasie-Gefahrstoffschilder, zugeschweißte Hintertür.
# Marken: spot_lab_door, spot_lab_switch_h/_g (Türschalter Halle/Gang), spot_growbox_1..2, spot_dryrack, spot_reactor, spot_press, spot_packtable, spot_stash, spot_lab_rack_1..2,
#   light_lab_1..6, nav_lab_0..12 (Prop links; nav_lab_0 ↔ nav_h2_4 in hall2.glb), col-Quader lab.col_<n>.
# Labor 2.0 (Leon 02.12.2026): Anbau West (Teil `wing`, Prop show_if z_lab2: Betonsteinwände, dunkle Folie, LED-Leisten, Arbeitsinsel,
#   Spots spot_extractor/_shroom/_mixer, spot_lab_rack_3..4, Lampen light_lab2_1..4 mit need z_lab2, nav_lab_13..22 Zone z_lab2) durch die
#   alte Hintertür: Teil `backdoor` (Prop hide_if z_lab2) = Wandstück + zugeschweißte Tür + Gerümpel außen, verschwindet mit dem Anbau.
#   Helfer-Plätze im alten Raum: spot_sprinkler (vor Growbox 1), spot_vacuum (neben dem Packtisch), spot_analyzer (NO-Ecke), spot_climate
#   (Wandgerät West, 2,05 m). Lampen mit Prop rt = Echtzeit-Lampen (Pool in lab.js; bake_gi backt sie nur indirekt).
#   /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python crate/blender/b_lab.py [-- --nopreview --noao]
import os, ast, re
_B = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'b_bench.py'); _S = open(_B).read()
exec(compile(_S[:_S.index('# @@ENDE_HILFEN')], _B, 'exec'))          # core.py + Hilfen (Kit, col, text_bm, ao …)
_K = os.path.join(HERE, 'b_labkit.py'); _KS = open(_K).read()          # gleiche lab_-Farben wie labkit.glb (gleiche Materialnamen = gleiche Werte)
_REUSE = {'place', 'ring_pts', 'hazard_diamond', 'label_y', 'flask', 'beaker', 'mush', 'table'}
for _n in ast.parse(_KS).body:
    if (isinstance(_n, ast.Expr) and isinstance(_n.value, ast.Call) and getattr(_n.value.func, 'attr', '') == 'update'
            and getattr(_n.value.func.value, 'id', '') in ('PAL', 'EMIT')) or (isinstance(_n, ast.FunctionDef) and _n.name in _REUSE):
        exec(compile(ast.Module(body=[_n], type_ignores=[]), _K, 'exec'))
NOPREV, NOAO = '--nopreview' in ARGS, '--noao' in ARGS

PAL.update({
    'labr_tin':     ('#5f6b73', .6, .3),     # Trapezblech des Anbaus
    'labr_socle':   ('#3f1e16', .9, 0),
    'labr_coping':  ('#8d8379', .85, 0),
    'labr_brick_l': ('#98523a', .9, 0),
    'labr_foil':    ('#e2e8e6', .35, 0),     # Bauplane/Folie an den Wänden
    'labr_foil_d':  ('#bfc9c6', .4, 0),
    'labr_batten':  ('#a8865a', .8, 0),
    'labr_tile':    ('#e8ede9', .3, 0),
    'labr_grout':   ('#9fa7a3', .8, 0),
    'labr_floor':   ('#4c5b56', .34, 0),     # Epoxidboden (Labor 2.0: dunkler, leicht glänzend)
    'labr_floor_d': ('#444f4b', .42, 0),
    'labr_ceiling': ('#d7dad6', .85, 0),
    'labr_tarp_b':  ('#2f5f9e', .7, 0),
    'labr_tarp_g':  ('#55663a', .75, 0),
    'labr_strip':   ('#cfe3e1', .15, 0),     # PVC-Streifenvorhang
    'labr_ply':     ('#c39a63', .8, 0),
    'labr_suit':    ('#ecebe3', .85, 0),     # Einweg-Overall (Vlies, weiß)
    'labr_suit_d':  ('#cdc9bb', .85, 0),     #   Gummizüge, Leiste
    'labr_suit_in': ('#6f6c63', .92, 0),     #   Kapuze innen
    'labr_suit_o':  ('#e0711d', .6, 0),      # Chemikalienschutz-Overall (orange)
    'labr_suit_od': ('#ad5218', .62, 0),     #   abgeklebte Nähte, Gummizüge
    'labr_suit_oi': ('#5e3417', .85, 0),     #   Kapuze innen
    'labr_nitrile_b': ('#4b5bd0', .42, 0),   # Nitrilhandschuhe
    'labr_nitrile_g': ('#2f7d4a', .45, 0),
    'labr_tape':    ('#a3a9ae', .38, .35),   # Gewebeband silber
    'labr_tape_y':  ('#e8c62a', .45, 0),     # Chemie-Klebeband gelb
    'labr_masking': ('#e4d8aa', .9, 0),      # Malerkrepp (Namensband)
    'labr_grime':   ('#c6bfab', .95, 0),     # Staub/Schmutz auf weißem Vlies
    'labr_grime_o': ('#a4521f', .8, 0),      # Schmutz auf Orange
    'labr_splash':  ('#cdb53c', .4, 0),      # Chemikalienspritzer (getrocknet)
    'labr_mud':     ('#4a3d2e', .9, 0),      # Dreck an den Stiefeln
    'labr_mask':    ('#2b2f33', .62, 0),     # Masken-Gummi
    'labr_visor':   ('#6d8e9b', .05, .2),    # Sichtscheibe (getönt, glänzend)
    'labr_filter':  ('#3a3f45', .5, 0),      # Filterpatrone
    'labr_filt_b':  ('#8b5a2b', .55, 0),     #   Farbring A (braun)
    'labr_filt_m':  ('#d23c96', .5, 0),      #   Farbring P3 (magenta)
    'labr_gbox':    ('#3f6fd2', .7, 0),      # Handschuhbox
    'labr_gbox_v':  ('#7b52c7', .7, 0),
    'labr_bag':     ('#bfd6e2', .25, 0),     # Folienbeutel (Ersatz-Overalls)
    'labr_boot':    ('#e3b51f', .55, 0),     # Gummistiefel gelb
    'labr_boot_g':  ('#3d5a3c', .5, 0),      # Gummistiefel grün
    'labr_tube':    ('#eef7ff', .4, 0),      # Leuchtstoffröhre
    'labr_tar':     ('#2b2d2f', .9, 0),      # Dachpappe
    'labr_locker':  ('#6f8a93', .5, .4),
    'labr_rust':    ('#8a4b2b', .85, .2),
    'labr_weed':    ('#6f8c3f', .85, 0),
    'labr_white':   ('#f1f0eb', .6, 0),
    'labr_board':   ('#f4f4f0', .3, 0),      # Whiteboard
    'labr_marker':  ('#2a55c8', .6, 0),
    # Labor 2.0
    'labr_block':   ('#8e908b', .92, 0),     # Betonstein Anbau
    'labr_block_d': ('#72746f', .92, 0),
    'labr_liner':   ('#22282a', .5, 0),      # schwarze Teichfolie innen
    'labr_floor2':  ('#2e3938', .3, 0),      # Epoxid dunkel (Anbau)
    'labr_ceil_d':  ('#3f454a', .85, 0),
    'labr_led_c':   ('#7ff0ff', .3, 0),      # LED-Leiste cyan (leuchtet)
    'labr_led_m':   ('#ff6ae8', .3, 0),      # LED-Leiste magenta (leuchtet)
    'labr_cabinet': ('#e2b324', .5, .15),    # Sicherheitsschrank
    'labr_cork':    ('#b98d5e', .9, 0),
})
EMIT.update({'labr_tube': 2.6, 'labr_led_c': 2.4, 'labr_led_m': 2.4})
PI = math.pi

# ---------------------------------------------------------------- Maße (Blender-Achsen, Meter)
XE = -36.76                       # Außenfläche Westwand Halle 2 = Ostkante des Anbaus
XWO, XWI = -48.30, -48.05         # Westwand außen/innen
YNO, YNI, YSI, YSO = 4.30, 4.05, -4.05, -4.30
XP0, XP1 = -39.00, -38.85         # Trennwand Labor | Gang
DY0, DY1, DH = .45, 1.55, 2.2     # Türöffnung (Hallenwand + Trennwand)
HWI = -36.30                      # Innenfläche Westwand Halle 2
CEIL = 2.85
XR0, XR1, ZR0, ZR1 = XWO - .25, XE, 3.02, 3.36          # Pultdach: Traufe West → Hallenwand
def roofz(x): return ZR0 + (x - XR0) / (XR1 - XR0) * (ZR1 - ZR0)
HINGE = Vector((-36.17, .32, 0))  # Drehgelenk der Geheimtür
DX0, DX1, DOPH = -2.75, -1.75, 2.18                       # alte Hintertür West (y-Bereich, Höhe) = Durchbruch zum Anbau
XW_O, XW_I, CEIL2 = -54.55, -54.30, 2.55                  # Anbau: Westwand außen/innen, Decke
ZB2 = 2.2                                                 # Oberkante Betonstein (darüber Trapezblech)
def wz(x): return 2.88 - (XWO - x) * .03                  # Pultdach Anbau (Oberkante), fällt nach Westen
DOOR_W, DOOR_H = 1.30, 2.32

# Plätze der Stationen (Mitte unten, rz = Drehung; Bedienseite = lokale −y gedreht)
SPOTS = [
    ('spot_growbox_1', (-47.20, 3.25, 0), 0.0, dict(w=1.5, d=1.5, upgrade='growbox1')),
    ('spot_growbox_2', (-45.45, 3.25, 0), 0.0, dict(w=1.5, d=1.5, upgrade='growbox2')),
    ('spot_dryrack',   (-43.40, 3.70, 0), 0.0, dict(w=1.85, d=.62, upgrade='dryrack')),
    ('spot_stash',     (-41.20, 3.25, 0), 0.0, dict(w=1.4, d=1.2, upgrade='stash')),
    ('spot_reactor',   (-47.30, -.30, 0), PI / 2, dict(w=1.4, d=1.32, upgrade='reactor')),
    ('spot_press',     (-43.90, -3.60, 0), PI, dict(w=1.0, d=.9, upgrade='press')),
    ('spot_packtable', (-41.90, -3.62, 0), PI, dict(w=2.0, d=.8, upgrade='packtable')),
    ('spot_lab_rack_1', (-46.40, -3.60, 0), PI, dict(w=3.1, d=.85)),
    ('spot_lab_rack_2', (-39.46, -1.90, 0), -PI / 2, dict(w=3.1, d=.85)),
    # Labor 2.0: Helfer im alten Raum, Stationen + Regale im Anbau
    ('spot_sprinkler', (-47.70, 1.20, 0), PI / 2, dict(w=.6, d=.44, upgrade='sprinkler')),
    ('spot_vacuum',    (-40.45, -3.70, 0), PI, dict(w=.7, d=.5, upgrade='vacuum')),
    ('spot_analyzer',  (-39.70, 3.65, 0), 0.0, dict(w=.72, d=.5, upgrade='analyzer')),
    ('spot_climate',   (-47.92, 1.95, 2.05), PI / 2, dict(w=.9, d=.26, upgrade='climate', wall=1)),
    ('spot_extractor', (-53.80, .40, 0), PI / 2, dict(w=1.6, d=.9, upgrade='extractor')),
    ('spot_shroom',    (-52.80, 3.50, 0), 0.0, dict(w=1.84, d=.96, upgrade='shroom')),
    ('spot_mixer',     (-52.60, -3.55, 0), PI, dict(w=1.4, d=.8, upgrade='mixer')),
    ('spot_lab_rack_3', (-49.95, 3.60, 0), 0.0, dict(w=3.1, d=.85, need='z_lab2')),
    ('spot_lab_rack_4', (-49.95, -3.60, 0), PI, dict(w=3.1, d=.85, need='z_lab2')),
]
# name, Lage, Farbe, Leistung, Props (rt = Echtzeit-Lampe im Pool von lab.js; need = Ausbau)
LIGHTS = [('light_lab_1', (-43.0, -1.2, 2.72), '#eef5ff', 260, dict(rt=1)), ('light_lab_2', (-46.2, 3.0, 2.62), '#d77dff', 170, dict(rt=1)),
          ('light_lab_3', (-47.45, -.3, 2.12), '#fff0dc', 110, {}), ('light_lab_4', (-40.8, -2.2, 2.72), '#f6f8ff', 180, dict(rt=1)),
          ('light_lab_5', (-37.8, 1.15, 2.62), '#ffd59a', 90, {}), ('light_lab_6', (-41.5, 2.2, 2.72), '#eef5ff', 140, {}),
          ('light_lab2_1', (-51.0, .2, 2.28), '#f2f6ff', 220, dict(rt=1, need='z_lab2')), ('light_lab2_2', (-52.8, 3.0, 2.3), '#b58cff', 130, dict(need='z_lab2')),
          ('light_lab2_3', (-53.55, .4, 2.36), '#ffb060', 140, dict(rt=1, need='z_lab2')), ('light_lab2_4', (-50.4, -2.9, 2.4), '#9fdcff', 120, dict(need='z_lab2'))]
NAV = [  # name, (x, y), Nachbarn, Station
    ('nav_lab_0', (-35.45, 1.0), ['nav_h2_4', 'nav_lab_1'], 'lab_door'),
    ('nav_lab_1', (-37.80, 1.0), ['nav_lab_0', 'nav_lab_2'], None),
    ('nav_lab_2', (-40.30, 1.0), ['nav_lab_1', 'nav_lab_3', 'nav_lab_10', 'nav_lab_12'], None),
    ('nav_lab_3', (-43.30, .50), ['nav_lab_2', 'nav_lab_4', 'nav_lab_6', 'nav_lab_7', 'nav_lab_8', 'nav_lab_9', 'nav_lab_11', 'nav_lab_13'], None),
    ('nav_lab_4', (-45.45, 1.90), ['nav_lab_3', 'nav_lab_5'], 'growbox2'),
    ('nav_lab_5', (-47.20, 1.90), ['nav_lab_4'], 'growbox1'),
    ('nav_lab_6', (-46.00, -.30), ['nav_lab_3', 'nav_lab_9'], 'reactor'),
    ('nav_lab_7', (-43.90, -2.45), ['nav_lab_3', 'nav_lab_8'], 'press'),
    ('nav_lab_8', (-41.90, -2.60), ['nav_lab_3', 'nav_lab_7', 'nav_lab_10'], 'packtable'),
    ('nav_lab_9', (-46.40, -2.50), ['nav_lab_3', 'nav_lab_6', 'nav_lab_13'], 'lab_rack_1'),
    ('nav_lab_10', (-40.60, -1.90), ['nav_lab_2', 'nav_lab_8'], 'lab_rack_2'),
    ('nav_lab_11', (-43.40, 2.75), ['nav_lab_3', 'nav_lab_12'], 'dryrack'),
    ('nav_lab_12', (-41.20, 2.10), ['nav_lab_2', 'nav_lab_11'], 'stash'),
    # Labor 2.0: Durchbruch + Anbau (Zone z_lab2)
    ('nav_lab_13', (-47.30, -2.25), ['nav_lab_9', 'nav_lab_3', 'nav_lab_14'], None),
    ('nav_lab_14', (-48.18, -2.25), ['nav_lab_13', 'nav_lab_15'], None),
    ('nav_lab_15', (-49.20, -2.25), ['nav_lab_14', 'nav_lab_16', 'nav_lab_19', 'nav_lab_22'], None),
    ('nav_lab_16', (-49.95, -2.55), ['nav_lab_15', 'nav_lab_19'], 'lab_rack_4'),
    ('nav_lab_17', (-52.60, -2.50), ['nav_lab_19', 'nav_lab_18'], 'mixer'),
    ('nav_lab_18', (-52.65, .40), ['nav_lab_17', 'nav_lab_20'], 'extractor'),
    ('nav_lab_19', (-50.20, -1.30), ['nav_lab_15', 'nav_lab_16', 'nav_lab_17', 'nav_lab_22'], None),
    ('nav_lab_20', (-52.80, 2.40), ['nav_lab_18', 'nav_lab_21'], 'shroom'),
    ('nav_lab_21', (-49.95, 2.55), ['nav_lab_20', 'nav_lab_22'], 'lab_rack_3'),
    ('nav_lab_22', (-49.40, .30), ['nav_lab_15', 'nav_lab_19', 'nav_lab_21'], None),
]
NAV2 = {f'nav_lab_{i}' for i in range(13, 23)}

# ---------------------------------------------------------------- Bauhelfer
def grid(o, u, v, nu, nv, n):
    """Ebene o + a·u + b·v (a, b ∈ 0…1), nu × nv Felder, Normale zeigt nach n (für AO-Verläufe auf großen Flächen)."""
    o, u, v, n = map(Vector, (o, u, v, n)); bm = bmesh.new()
    V = [[bm.verts.new(o + u * (i / nu) + v * (j / nv)) for j in range(nv + 1)] for i in range(nu + 1)]
    for i in range(nu):
        for j in range(nv):
            f = bm.faces.new((V[i][j], V[i + 1][j], V[i + 1][j + 1], V[i][j + 1]))
            f.normal_update()
            if f.normal.dot(n) < 0: f.normal_flip()
    return bm

def sagsheet(p0, p1, p2, p3, sag, nu=8, nv=6, n=(0, 0, -1), seed=0):
    """Durchhängende Plane zwischen 4 Ecken (p0 p1 p2 p3 im Kreis), Durchhang sag in −z bzw. entlang −n."""
    P = [Vector(p) for p in (p0, p1, p2, p3)]; rnd = random.Random(seed); bm = bmesh.new(); V = []
    for i in range(nu + 1):
        row = []
        for j in range(nv + 1):
            a, b = i / nu, j / nv
            p = P[0].lerp(P[1], a).lerp(P[3].lerp(P[2], a), b)
            d = sag * 16 * a * (1 - a) * b * (1 - b) * (1 + rnd.uniform(-.15, .15))
            row.append(bm.verts.new(p + Vector(n) * d))
        V.append(row)
    for i in range(nu):
        for j in range(nv): bm.faces.new((V[i][j], V[i + 1][j], V[i + 1][j + 1], V[i][j + 1]))
    return bm

def ribs_x(k, x0, x1, y, z0, ztop, step, mat, sg, depth=.03, w=.06):
    """Senkrechte Trapezblech-Rippen auf einer Wand y = const (Außenseite in Richtung sg)."""
    x = x0 + step / 2
    while x < x1:
        zt = ztop(x) if callable(ztop) else ztop
        k(BX(x - w / 2, x + w / 2, y if sg > 0 else y - depth, y + depth if sg > 0 else y, z0, zt), mat); x += step

def tufts(k, pts, seed):
    rnd = random.Random(seed); bm = bmesh.new()
    for (x, y) in pts:
        for i in range(rnd.randint(3, 6)):
            a = rnd.uniform(0, 2 * PI); L = rnd.uniform(.12, .3); w = .02
            c = Vector((x + rnd.uniform(-.1, .1), y + rnd.uniform(-.1, .1), 0)); d = Vector((math.cos(a), math.sin(a), 0)); nn = Vector((-d.y, d.x, 0))
            tip = c + d * L * .4 + Vector((0, 0, L))
            bm.faces.new([bm.verts.new(c - nn * w), bm.verts.new(c + nn * w), bm.verts.new(tip)])
    k(bm, 'labr_weed')

def sign_plate(k, at, nrm, w, h, lines, bg='labr_white', ink='lab_ink', hz=None, hzfill='hazard_y'):
    """Schild an einer Wand: nrm = Richtung, in die es schaut ('+x', '-x', '+y', '-y'). Text in Zeilen."""
    kk = Kit('_sign'); y0 = 0.0
    kk(BX(-w / 2, w / 2, -.006, 0, -h / 2, h / 2), bg, bev=(.002, 1))
    kk(BX(-w / 2, w / 2, -.0065, -.006, h / 2 - .02, h / 2), ink); kk(BX(-w / 2, w / 2, -.0065, -.006, -h / 2, -h / 2 + .02), ink)
    zz = h / 2 - .06 if hz else h / 2 - .02
    if hz:
        hazard_diamond(kk, h * .38, 0, -.0068, h / 2 - h * .3, hzfill, hz); zz = h / 2 - h * .58
    n = len(lines)
    for i, (body, size) in enumerate(lines):
        t = text_bm(body, height=size, width=w * .86, font='impact'); kk(move(t, (0, -.0068, zz - size * .6 - i * size * 1.35)), ink)
    o = join(kk.o, '_signtmp'); rot = {'-y': 0, '+y': PI, '+x': PI / 2, '-x': -PI / 2}[nrm]
    o.data.transform(Matrix.Translation(Vector(at)) @ Matrix.Rotation(rot, 4, 'Z')); k.o.append(o)

def floor_tape(K, name, at, rz, pr, m=.1, w=.05):
    """Gelbes Klebeband (Rechteck) um einen Stationsplatz auf dem Boden, Ecken schwarz."""
    c, s_ = abs(math.cos(rz)), abs(math.sin(rz)); hx = (pr['w'] * c + pr['d'] * s_) / 2 + m; hy = (pr['w'] * s_ + pr['d'] * c) / 2 + m
    x0, x1, y0, y1 = at[0] - hx, at[0] + hx, at[1] - hy, at[1] + hy; z = .0095
    for (a0, a1, b0, b1) in ((x0, x1, y0, y0 + w), (x0, x1, y1 - w, y1), (x0, x0 + w, y0 + w, y1 - w), (x1 - w, x1, y0 + w, y1 - w)):
        K(BX(a0, a1, b0, b1, z - .0004, z), 'hazard_y')
    for (xx, yy) in ((x0, y0), (x1 - .12, y0), (x0, y1 - w), (x1 - .12, y1 - w)): K(BX(xx, xx + .12, yy, yy + w, z, z + .0003), 'hazard_k')

# ---------------------------------------------------------------- Schleuse: Einweg-Schutzanzüge, Vollmasken, Gummistiefel, Wandspender
# An der Trennwand (Gangseite, Wandfläche x = XP1), alles innerhalb des Kollisionsquaders x XP1…XP1+0,42 / y 2,10…3,45 (Spender: y 1,69…2,04).
# Stoff, Masken und Stiefel sind Flächen-Funktionen (Winkel/Höhe → Punkt): Ringe, Leisten, Etiketten, Klebeband und Flecken liegen auf
# derselben Fläche wie der Stoff (keine schwebenden Aufkleber).
def _st(a, b, x):
    t = max(0.0, min(1.0, (x - a) / (b - a))); return t * t * (3 - 2 * t)

def _tab(T, h):
    """Stückweise lineare Tabelle [(h, wert), …]."""
    if h <= T[0][0]: return T[0][1]
    for (h0, a), (h1, b) in zip(T, T[1:]):
        if h <= h1: return a + (b - a) * (h - h0) / (h1 - h0)
    return T[-1][1]

def _se(t, e): return math.copysign(abs(t) ** (2 / e), t)          # Superellipse (e > 2: kantiger)

def fsheet(F, us, vs, cap0=False, cap1=False):
    """Fläche F(u, v) → Vector als Loft: Ringe über u (geschlossen), Folge über v."""
    return loft([[F(u, v) for u in us] for v in vs], cap0, cap1)

def fnormal(F, C, u, v, e=1e-3):
    p = F(u, v); n = (F(u + e, v) - F(u - e, v)).cross(F(u, v + e) - F(u, v - e))
    if n.length < 1e-12: n = p - C(u, v)
    n.normalize()
    return -n if n.dot(p - C(u, v)) < 0 else n

def _orient(bm, n):
    for f in bm.faces:
        f.normal_update()
        if f.normal.dot(n) < 0: f.normal_flip()
    return bm

SNAP = {}                                                       # Fläche F → BVH ihres gebauten Meshes (Aufkleber liegen auf den Sehnen)
def snap_to(bm, *Fs):
    from mathutils.bvhtree import BVHTree
    t = BVHTree.FromBMesh(bm.copy())
    for F in Fs: SNAP[F] = t
    return bm

def fsurf(F, C, u, v, off):
    """Punkt der Fläche F + off entlang der Normale; mit SNAP[F] auf das tatsächliche (facettierte) Mesh gelegt."""
    p = F(u, v); n = fnormal(F, C, u, v); b = SNAP.get(F)
    if b:
        hit = b.ray_cast(p + n * .02, -n, .045)
        if hit[0] is not None: p = hit[0]
    return p + n * off

def fdecal(F, C, u0, v0, du, dv, seed, off=.0025, n=7, rmin=.5):
    """Unregelmäßiger Fleck auf der Fläche F (C(u, v) = Punkt innen, gibt die Außenseite an), Größe du × dv in Flächenkoordinaten."""
    rnd = random.Random(seed); bm = bmesh.new(); rs = [rnd.uniform(rmin, 1.0) for _ in range(n)]
    def P(fr, i):
        a = 2 * PI * i / n; u, v = u0 + du * fr * rs[i] * math.cos(a), v0 + dv * fr * rs[i] * math.sin(a)
        return bm.verts.new(fsurf(F, C, u, v, off))
    cn = fnormal(F, C, u0, v0); c = bm.verts.new(fsurf(F, C, u0, v0, off))
    mid = [P(.5, i) for i in range(n)]; out = [P(1.0, i) for i in range(n)]
    for i in range(n):
        j = (i + 1) % n; bm.faces.new((c, mid[i], mid[j])); bm.faces.new((mid[i], out[i], out[j], mid[j]))
    return _orient(bm, cn)

def fpatch(F, C, u0, u1, v0, v1, nu=2, nv=2, off=.003):
    """Rechteckiges Stück (Etikett, Klebeband, Gummizug) auf der Fläche F, Außenseite je Feld."""
    bm = bmesh.new()
    def P(i, j):
        u, v = u0 + (u1 - u0) * i / nu, v0 + (v1 - v0) * j / nv; return bm.verts.new(fsurf(F, C, u, v, off))
    V = [[P(i, j) for j in range(nv + 1)] for i in range(nu + 1)]
    for i in range(nu):
        for j in range(nv):
            f = bm.faces.new((V[i][j], V[i + 1][j], V[i + 1][j + 1], V[i][j + 1])); f.normal_update()
            if f.normal.dot(fnormal(F, C, u0 + (u1 - u0) * (i + .5) / nu, v0 + (v1 - v0) * (j + .5) / nv)) < 0: f.normal_flip()
    return bm

def xform(bm, M4):
    bmesh.ops.transform(bm, matrix=M4, verts=bm.verts); return bm

def ftube(pts, rs, seg=6, cap=True, closed=False):
    """Wie tube(), aber Radius je Punkt (Liste oder Zahl); closed = geschlossener Ring (Gummizug, Dichtwulst)."""
    pts = [Vector(p) for p in pts]; rings = []; u = None; n = len(pts)
    for i, p in enumerate(pts):
        if closed: t = (pts[(i + 1) % n] - pts[i - 1]).normalized()
        else: t = (pts[min(i + 1, n - 1)] - pts[max(i - 1, 0)]).normalized()
        if u is None:
            ref = Vector((0, 0, 1)) if abs(t.z) < .9 else Vector((1, 0, 0)); u = t.cross(ref).normalized()
        else: u = (u - t * u.dot(t)).normalized()
        v = t.cross(u); r = rs[i] if isinstance(rs, (list, tuple)) else rs
        rings.append([p + (u * math.cos(2 * PI * j / seg) + v * math.sin(2 * PI * j / seg)) * r for j in range(seg)])
    return loft(rings, cap and not closed, cap and not closed, loop=closed)

def ribbon(pts, w, th, up):
    """Flacher Riemen (Breite w, Dicke th) entlang pts; up(p) = Richtung der Flächennormale am Punkt."""
    pts = [Vector(p) for p in pts]; rings = []
    for i, p in enumerate(pts):
        t = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized(); n = Vector(up(p)); n = (n - t * n.dot(t)).normalized(); s = t.cross(n)
        rings.append([p - s * w / 2 - n * th / 2, p + s * w / 2 - n * th / 2, p + s * w / 2 + n * th / 2, p - s * w / 2 + n * th / 2])
    return loft(rings, True, True)

def crom(P, s):
    """Catmull-Rom durch die Punkte P (s = 0…1)."""
    n = len(P) - 1; x = min(max(s, 0.0), 1.0) * n; i = min(int(x), n - 1); t = x - i
    p0, p1, p2, p3 = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, n)]
    return .5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t * t * t)

def ann(r0, r1, z0, z1, seg=16, c=(0, 0)):
    """Ring mit Loch (Klebebandrolle, Dichtring), Achse z."""
    return loft([circ(r1, z0, seg, *c), circ(r1, z1, seg, *c), circ(r0, z1, seg, *c), circ(r0, z0, seg, *c)], loop=True)

def hz_suit(g, yc, T, chem, seed, name_tag=None):
    """Einweg-Overall an der Kapuzenschlaufe (Haken-Unterkante bei XP1 + .083 / T + .026). chem: orange Chemikalienschutz mit
    abgeklebten Nähten, sonst weißer Einweg-Overall (Typ 5/6). Rumpf, Kapuze, Ärmel, Beine als Flächen mit echten Falten."""
    S, Sd, Si = ('labr_suit_o', 'labr_suit_od', 'labr_suit_oi') if chem else ('labr_suit', 'labr_suit_d', 'labr_suit_in')
    GR = 'labr_grime_o' if chem else 'labr_grime'
    GL, TP = ('labr_nitrile_g', 'labr_tape_y') if chem else ('labr_nitrile_b', 'labr_tape')
    ph = seed * 1.7; rnd = random.Random(seed)
    def Wp(u, v, z): return Vector((XP1 + u, yc + v, z))
    # ---------- Rumpf (h = Abstand unter der Kapuzenspitze)
    TW = [(.25, .07), (.29, .098), (.33, .15), (.37, .178), (.43, .19), (.53, .192), (.63, .186), (.675, .172), (.7, .176), (.76, .184), (.84, .182), (.93, .168)]
    TD = [(.25, .044), (.33, .05), (.45, .056), (.6, .055), (.68, .05), (.78, .055), (.93, .048)]
    def tuc(h): return _tab(TD, h) + .034 + .014 * _st(.45, .93, h)
    QUIET = [(-.095, .47, .075, .06)] + ([(.1, .5, .06, .03)] if name_tag else [])          # Etikett/Namensband: dort glatt
    FOLDS = [(-.02, -.34, .026, .013, .3, .9), (.025, .3, .028, .014, .3, .88), (-.06, -.12, .02, .009, .4, .93), (.07, .1, .022, .01, .38, .93),
             (-.15, .03, .028, .012, .36, .9), (.15, -.04, .026, .012, .36, .9), (0.0, .02, .02, -.007, .5, .93), (-.11, .2, .02, .007, .55, .92),
             (.12, -.25, .018, .007, .62, .93)]
    def tfold(v, h):
        d = 0.0
        for (v0, sl, w, A, h0, h1) in FOLDS:                                           # Hängefalten: laufen vom Hals schräg nach außen
            env = _st(h0, h0 + .1, h) * (1 - _st(h1 - .08, h1, h))
            vi = v0 + sl * (h - .3) + .012 * math.sin(h * 9 + v0 * 30 + ph)
            d += A * env * math.exp(-((v - vi) / w) ** 2)
        d += .005 * math.exp(-((h - .69) / .022) ** 2) * math.sin(v / .017 * PI + ph)   # Gummizug in der Taille: Kräuselfalten
        d += .0018 * math.sin(v * 41 + h * 23 + ph) * math.sin(h * 37 - v * 19)
        for (qv, qh, rv, rh) in QUIET: d *= 1 - math.exp(-(((v - qv) / rv) ** 2 + ((h - qh) / rh) ** 2))
        return d
    def torso(a, h):
        c, s = math.cos(a), math.sin(a); W, D = _tab(TW, h), _tab(TD, h)
        v = W * _se(s, 2.5); u = tuc(h) + D * _se(c, 2.5)
        fd = tfold(v, h) * (1.0 if c > 0 else .3)
        u += fd * math.copysign(abs(c) ** .5, c); v += fd * s * .4
        hz = h - .085 * max(0.0, 1 - abs(v) / .095) * _st(.84, .93, h)                # Schritt: Mitte höher als die Seiten
        return Wp(u, v, T - hz)
    TC = lambda a, h: Wp(tuc(h), 0, T - h)
    tb = fsheet(torso, [2 * PI * i / 32 for i in range(32)], [.25, .27, .3, .33, .37, .42, .48, .55, .62, .66, .685, .71, .76, .83, .93])
    def tfront(v, h, F=torso):
        lo, hi = -PI / 2 + .02, PI / 2 - .02
        for _ in range(22):
            m = (lo + hi) / 2
            if F(m, h).y - yc < v: lo = m
            else: hi = m
        return F((lo + hi) / 2, h)
    FR = lambda v, h: tfront(v, h)                                       # Vorderseite in (v, h)
    FC = lambda v, h: Wp(tuc(h) - .1, v, T - h)
    g(snap_to(tb, torso, FR), S)
    def conform(t, off):                                                 # flachen Text auf die gewölbte Vorderseite legen
        for vx in t.verts:
            v_, h_ = vx.co.y - yc, T - vx.co.z; vx.co.x = fsurf(FR, FC, v_, h_, off).x
        return t
    # Reißverschluss (Zähne, Schieber, Zuglasche) unter einer Abdeckleiste mit Klebestreifen, oben Kinnlasche
    zr = []
    for h in frange(.365, .86, .055):
        zr.append([fsurf(FR, FC, -.008, h, .001), fsurf(FR, FC, .022, h, .001), fsurf(FR, FC, .022, h, .008), fsurf(FR, FC, -.008, h, .008)])
    g(loft(zr, True, True), S)
    g(fpatch(FR, FC, -.006, .006, .29, .4, 1, 2, off=.0016), Sd)                         # Zahnreihe (oben sichtbar)
    for h in frange(.295, .36, .009): g(fpatch(FR, FC, -.005, .005, h, h + .003, 1, 1, off=.0024), 'lab_steel_d' if chem else Sd)
    zp = fsurf(FR, FC, -.001, .36, .005)
    g(B(.008, .012, .02, zp.x, zp.y, zp.z - .006), 'lab_steel_d', bev=(.002, 1)); g(bar(zp + Vector((.006, 0, 0)), zp + Vector((.012, -.003, -.034)), .009, .003, nh=(1, 0, 0)), 'lab_steel_d')
    g(fpatch(FR, FC, .006, .03, .29, .34, 1, 1, off=.004), Sd)                          # Kinnlasche mit Klebestreifen
    g(fpatch(FR, FC, .016, .021, .37, .85, 1, 6, off=.0085), Sd)                        # Steppnaht der Leiste
    # Brust-Etikett (links) mit Aufdruck, rechts ggf. Namensband (Malerkrepp, Edding)
    lp = FR(-.095, .47)
    g(fpatch(FR, FC, -.135, -.055, .445, .495, 4, 2, off=.0035), 'labr_white')
    rows = (('CHEMTEX 4', .016, -.006), ('TYPE 3 · 4 · 5 · 6', .008, .011)) if chem else (('PROTEX 500', .016, -.006), ('CAT III · TYPE 5/6', .008, .011))
    for body, hh, dz in rows:
        t = text_bm(body, height=hh, width=.07, font='impact', res=1); R(t, PI / 2, 'Z'); g(conform(move(t, lp + Vector((0, 0, -dz))), .0075), 'lab_ink' if chem else 'labr_marker')
    if chem:                                                                             # Gefahrstoff-Piktogramm neben dem Etikett
        g(fpatch(FR, FC, -.05, -.02, .45, .48, 1, 1, off=.003), 'labr_white')
        pp = fsurf(FR, FC, -.035, .465, .0045); pb = bmesh.new()
        pb.faces.new([pb.verts.new(pp + Vector((0, dy, dz))) for dy, dz in ((0, -.011), (.011, 0), (0, .011), (-.011, 0))]); g(pb, 'lab_zone_r')
    if name_tag:
        g(fpatch(FR, FC, .066, .134, .486, .514, 3, 1, off=.0035), 'labr_masking')
        t = text_bm(name_tag, height=.02, width=.056, font='marker', res=1); R(t, PI / 2, 'Z'); g(conform(move(t, FR(.1, .5)), .0075), 'lab_ink')
    # ---------- Kapuze mit Gummizug-Gesichtsöffnung (Öffnung eingedellt, innen dunkel)
    HW = [(0, .016), (.015, .048), (.04, .082), (.08, .1), (.13, .106), (.18, .102), (.22, .093), (.26, .084), (.3, .08)]
    HD = [(0, .012), (.015, .03), (.04, .048), (.08, .058), (.13, .062), (.18, .06), (.22, .055), (.26, .05), (.3, .05)]
    OV = (0.0, .14, .058, .068)
    def hood_e(v, h): return ((v - OV[0]) / OV[2]) ** 2 + ((h - OV[1]) / OV[3]) ** 2
    def hood(a, h, dent=True):
        c, s = math.cos(a), math.sin(a); W, D = _tab(HW, h), _tab(HD, h)
        v = W * _se(s, 2.3); u = .03 + D + .012 * _st(.05, .2, h) + D * _se(c, 2.3)
        if c > 0:
            e = hood_e(v, h)
            if dent and e < 1: u -= .05 * (1 - e) ** .6 * c
            u += (.006 * math.exp(-((e - 1) / .22) ** 2) + .0012 * math.sin(a * 7 + h * 30 + ph)) * c
        return Wp(u, v, T - h)
    HA = [2 * PI * i / 24 for i in range(24)]
    HH = [0, .014, .036, .06, .078, .094, .108, .122, .136, .15, .164, .178, .193, .21, .24, .3]
    hb = fsheet(hood, HA, HH, cap0=True); hi = hb.copy()
    hfront = lambda v, h: tfront(v, h, F=lambda a, hh: hood(a, hh, dent=False)); HC = lambda v, h: Wp(.03, v, T - h)
    snap_to(hb, hfront)
    def inside(f):
        c = f.calc_center_median(); return c.x - XP1 > .06 and hood_e(c.y - yc, T - c.z) < .93
    bmesh.ops.delete(hb, geom=[f for f in hb.faces if inside(f)], context='FACES')
    bmesh.ops.delete(hi, geom=[f for f in hi.faces if not inside(f)], context='FACES')
    g(hb, S); g(hi, Si)
    rim = []
    for i in range(24):
        p_ = 2 * PI * i / 24; k = 1 + .018 * math.sin(p_ * 9 + ph)
        v, h = OV[0] + OV[2] * .97 * k * math.cos(p_), OV[1] + OV[3] * .97 * k * math.sin(p_)
        rim.append(fsurf(hfront, HC, v, h, .003 + .0012 * math.sin(p_ * 9 + 1)))
    g(ftube(rim, .0072, 4, closed=True), Sd)
    loop = [(.044, -.002), (.05, .016), (.06, .03), (.072, .036), (.084, .035), (.092, .027), (.089, .015), (.076, .006)]
    g(ftube([Wp(u, 0, T + z) for u, z in loop], .0032, 4), Sd)                           # Aufhängeschlaufe über dem Haken
    # ---------- Ärmel (hängen an der Seite, Ellbogenfalten, Gummizug) mit angeklebten Handschuhen
    for sy in (-1, 1):
        u0 = tuc(.4)
        P = [Vector((u0 - .012, sy * .1, .29)), Vector((u0 - .004, sy * .165, .36)), Vector((u0 + .006, sy * .2, .45)), Vector((u0 + .016, sy * .208, .57)),
             Vector((u0 + .03, sy * .208, .68)), Vector((u0 + .04, sy * .202, .8)), Vector((u0 + .046, sy * .195, .9))]
        def path(s): q = crom(P, s); return Wp(q.x, q.y, T - q.z)
        def frame(s):
            t = (path(min(s + .01, 1)) - path(max(s - .01, 0))).normalized(); nu = Vector((1, 0, 0)); nu = (nu - t * nu.dot(t)).normalized()
            return t, nu, t.cross(nu)
        RS = [(0, .03), (.12, .048), (.25, .052), (.55, .048), (.8, .045), (.9, .048), (.95, .036), (1, .034)]
        def SF(a, s, P=P, path=path, frame=frame):
            t, nu, nv = frame(s); r = _tab(RS, s)
            d = (.006 * math.sin(a * 2 + s * 55 + ph + sy) * _st(.38, .5, s) * (1 - _st(.62, .72, s))
                 + .005 * math.sin(s * 95 + a + ph) * _st(.76, .82, s) * (1 - _st(.9, .93, s)) + .003 * math.sin(3 * a + ph * sy))
            return path(s) + nu * math.cos(a) * (r * .78 + d) + nv * math.sin(a) * (r + d)
        SC = lambda a, s, path=path: path(s)
        g(snap_to(fsheet(SF, [2 * PI * i / 10 for i in range(10)], [0, .06, .12, .19, .27, .36, .44, .5, .56, .62, .69, .77, .83, .88, .92, .95, .975, 1.0]), SF), S)
        if chem: g(fpatch(SF, SC, -.14, .14, .06, .45, 1, 5, off=.0018), Sd)            # abgeklebte Ärmelnaht
        if rnd.random() < .8: g(fdecal(SF, SC, .4 * sy, .84, .4, .025, seed + sy * 7, off=.0022, n=9, rmin=.7), GR)
        # Handschuh: Stulpe über dem Ärmelende, Klebeband-Wicklung, leere Hand mit hängenden Fingern
        t, nu, nv = frame(1.0); o = path(1.0) - t * .0; d = t
        def L(l, a, b): return o + d * l + nu * a + nv * b
        cuff = [[L(l, ra * math.cos(2 * PI * j / 12), rb * math.sin(2 * PI * j / 12)) for j in range(12)]
                for (l, ra, rb) in ((-.07, .044, .05), (-.04, .043, .048), (-.005, .038, .043), (.03, .031, .036))]
        g(loft(cuff), GL)
        tape = [[L(l, ra * math.cos(2 * PI * j / 14), rb * math.sin(2 * PI * j / 14)) for j in range(14)]
                for (l, ra, rb) in ((-.064, .044, .05), (-.062, .0465, .0525), (-.03, .0455, .0505), (-.028, .043, .048))]
        g(loft(tape, loop=False), TP)
        ta = .9 + .4 * sy; tb_ = bmesh.new()                                             # umgeschlagenes Bandende
        q0, q1 = L(-.062, .047 * math.cos(ta), .053 * math.sin(ta)), L(-.03, .046 * math.cos(ta), .051 * math.sin(ta))
        out_ = (nu * math.cos(ta) + nv * math.sin(ta)).normalized()
        tb_.faces.new([tb_.verts.new(p) for p in (q0, q1, q1 + out_ * .016 + d * .006, q0 + out_ * .018 - d * .004)]); g(tb_, TP)
        palm = []
        for (l, wa, tb) in ((.025, .036, .03), (.06, .044, .016), (.092, .046, .013), (.112, .041, .011)):
            palm.append([L(l, wa * _se(math.cos(2 * PI * j / 12), 2.6), tb * _se(math.sin(2 * PI * j / 12), 2.6)) for j in range(12)])
        g(loft(palm, False, True), GL)
        for k_, (a_, ln) in enumerate(((-.03, .06), (-.01, .072), (.01, .076), (.03, .066))):
            cu_ = (.006 + .004 * rnd.random()) * -sy; sp = a_ * .25
            g(ftube([L(.106, a_, 0), L(.106 + ln * .5, a_ + sp, cu_ * .5), L(.106 + ln, a_ + sp * 1.6, cu_ * 1.6)], [.0098, .0092, .0078], 5), GL)
        g(ftube([L(.035, .038, 0), L(.06, .055, -sy * .004), L(.085, .06, -sy * .01)], [.011, .0098, .0085], 5), GL)
    # ---------- Beine (Ziehharmonika über dem Gummizug, Kniefalten), Gummizug-Bündchen, Gebrauchsspuren
    LW = [(.8, .095), (.9, .09), (.95, .087), (1.1, .076), (1.25, .068), (1.36, .065), (1.41, .067), (1.45, .057), (1.47, .043), (1.5, .04)]
    for sy in (-1, 1):
        def LF(a, h, sy=sy):
            c, s = math.cos(a), math.sin(a); W = _tab(LW, h); D = W * (.66 + .14 * (1 - _st(.8, 1.0, h)))
            vc = sy * (.094 - .012 * _st(.8, 1.5, h)); uc_ = tuc(.88) + .012 * math.exp(-((h - 1.12) / .12) ** 2) - .006 * _st(1.2, 1.5, h)
            d = (.0065 * math.exp(-((a - .35 * sy) / .4) ** 2) * _st(.82, .95, h) * (1 - _st(1.0, 1.15, h))
                 + .005 * math.sin(2 * a + h * 55 + ph + sy) * math.exp(-((h - 1.12) / .07) ** 2)
                 + .006 * math.sin(h * 2 * PI / .03 + a * 1.5 + ph) * _st(1.28, 1.36, h) * (1 - _st(1.42, 1.45, h))
                 + .0015 * math.sin(a * 5 + h * 31 + ph))
            return Wp(uc_ + (D + d) * _se(c, 2.3), vc + (W + d) * _se(s, 2.3), T - h)
        LC = lambda a, h, sy=sy: Wp(tuc(.88), sy * .09, T - h)
        g(snap_to(fsheet(LF, [2 * PI * i / 12 for i in range(12)], [.8, .87, .95, 1.03, 1.09, 1.14, 1.2, 1.27, 1.32, 1.36, 1.39, 1.42, 1.45, 1.47, 1.49, 1.5], cap1=True), LF), S)
        g(fpatch(LF, LC, 0, 2 * PI, 1.462, 1.492, 12, 1, off=.0018), Sd)                   # Gummizug am Knöchel
        if chem: g(fpatch(LF, LC, PI / 2 * sy - .12, PI / 2 * sy + .12, .82, 1.44, 1, 6, off=.0018), Sd)   # abgeklebte Seitennaht
        for i in range(2):                                                               # Schmutz unten, Knie
            g(fdecal(LF, LC, rnd.uniform(-1.0, 1.0), rnd.uniform(1.33, 1.42), .3, .022, seed * 10 + i + sy, off=.0024, n=9, rmin=.7), GR)
        g(fdecal(LF, LC, .1 * sy, 1.13, .38, .03, seed * 3 + sy, off=.0026, n=9, rmin=.7), GR)
        if not chem and sy > 0:                                                          # geflickter Riss am Knie (Gewebeband über Kreuz)
            g(fpatch(LF, LC, -.5, .35, 1.085, 1.11, 3, 1, off=.0032), 'labr_tape')
            g(fpatch(LF, LC, -.2, .05, 1.06, 1.14, 1, 2, off=.0038), 'labr_tape')
        if chem and sy < 0:                                                              # Chemikalienspritzer (Lauf nach unten)
            g(fdecal(LF, LC, .25, 1.02, .14, .07, 77, off=.0026, rmin=.3), 'labr_splash')
    if chem: g(fdecal(torso, TC, .3, .6, .1, .045, seed + 99, off=.003, rmin=.3), 'labr_splash')

def hz_filter(K, band='labr_filt_m', band2='labr_filt_b'):
    """Filterpatrone (Gewinde-Rundfilter) entlang +z ab z = 0: Rillen, Farbringe, Lochgitter vorn. K = Liste (bm, Material)."""
    prof = [(0, .036), (.004, .045), (.009, .045), (.011, .042), (.013, .045), (.034, .045), (.04, .037)]
    K.append((loft([circ(r, z, 12) for z, r in prof], True, False), 'labr_filter'))
    K.append((loft([circ(.0458, .016, 12), circ(.0458, .022, 12)]), band))                # Farbringe (Filterklasse)
    K.append((loft([circ(.0458, .025, 12), circ(.0458, .03, 12)]), band2))
    K.append((loft([circ(.037, .04, 12), circ(.031, .037, 12), circ(.011, .037, 12)], False, True), 'labr_filter'))
    hb = bmesh.new()                                                                     # Lochgitter
    for i in range(8):
        a = 2 * PI * i / 8; c = Vector((math.cos(a) * .022, math.sin(a) * .022, .0372)); s = .0035
        hb.faces.new([hb.verts.new(c + Vector(dv)) for dv in ((-s, -s, 0), (s, -s, 0), (s, s, 0), (-s, s, 0))])
    K.append((hb, 'labr_mask'))

def hz_mask(hang_local, gdir, filt=('labr_filt_m', 'labr_filt_b')):
    """Atemschutz-Vollmaske, lokal: Mitte im Ursprung, Blick +y, oben +z. hang_local = Punkt der Kopfbänderung (Spinne),
    gdir = Schwerkraft in lokalen Achsen (für den Durchhang der Riemen). Gibt [(bm, Material)] in lokalen Koordinaten."""
    K = []
    def oval(rx, rz, y, zc=0.0, n=20):
        return [Vector((rx * math.cos(2 * PI * i / n) * (1 - .16 * max(0, -math.sin(2 * PI * i / n))), y, zc + rz * math.sin(2 * PI * i / n))) for i in range(n)]
    body = [oval(.097, .128, -.085), oval(.104, .135, -.079), oval(.1, .131, -.058), oval(.091, .121, -.024), oval(.083, .11, -.008)]
    K.append((loft(body, True, True), 'labr_mask'))
    K.append((ftube(oval(.101, .133, -.082), .005, 4, closed=True), 'labr_mask'))        # Dichtwulst
    vz = .03
    def shield(rx, rz, y, n=20):                                                         # Panorama-Scheibe: breit, oben runder, unten flacher
        return [Vector((rx * math.cos(2 * PI * i / n), y, vz + rz * math.sin(2 * PI * i / n) * (1 if math.sin(2 * PI * i / n) > 0 else .72))) for i in range(n)]
    K.append((loft([shield(.084, .074, -.006), shield(.078, .068, .01), shield(.058, .049, .021), shield(.024, .02, .027)], False, True), 'labr_visor'))
    K.append((ftube(shield(.087, .077, -.004), .0072, 4, closed=True), 'frame_dark'))     # Klemmrahmen
    for sx in (-1, 1): K.append((CY(.008, .014, (sx * .09, -.003, vz), 'Y', seg=8), 'lab_steel_d'))
    K.append((B(.026, .014, .012, 0, -.004, vz - .064), 'frame_dark'))
    # Ausatemventil/Sprechmembran unten vorn
    K.append((CY(.032, .03, (0, .006, -.078), 'Y', seg=12), 'frame_dark'))
    K.append((CY(.027, .004, (0, .022, -.078), 'Y', seg=12), 'labr_mask'))
    for dz in (-.012, 0, .012): K.append((B(.04, .004, .004, 0, .024, -.08 + dz), 'frame_dark'))
    # Filteranschlüsse links/rechts mit Rundfiltern
    for sx in (-1, 1):
        ax = Vector((sx * .62, .62, -.42)).normalized(); base = Vector((sx * .058, -.002, -.06))
        rot = Vector((0, 0, 1)).rotation_difference(ax).to_matrix().to_4x4()
        K.append((xform(CY(.024, .022, (0, 0, .011), seg=10), Matrix.Translation(base) @ rot), 'frame_dark'))
        FK = []; hz_filter(FK, *filt)
        for bm, m in FK: K.append((xform(bm, Matrix.Translation(base + ax * .018) @ rot), m))
    # Kopfbänderung: 5 Riemen von den Schnallen zur Spinne
    H = Vector(hang_local); gd = Vector(gdir).normalized()
    for ang in (90, 30, 150, -35, -145):
        a = math.radians(ang); p0 = Vector((math.cos(a) * .1 * (1 - .16 * max(0, -math.sin(a))), -.088, math.sin(a) * .13))
        K.append((B(.018, .008, .014, p0.x, p0.y - .002, p0.z - .007), 'lab_steel_d'))
        pts = [p0.lerp(H, i / 3) + gd * .02 * math.sin(PI * i / 3) for i in range(4)]
        K.append((ribbon(pts, .016, .003, lambda p: (p - Vector((0, .02, 0))).normalized()), 'labr_mask'))
    sp = bmesh.new(); sp.faces.new([sp.verts.new(H + Vector((math.cos(2 * PI * i / 5) * .022, -.002, math.sin(2 * PI * i / 5) * .022))) for i in range(5)])
    K.append((sp, 'labr_mask'))
    return K

def boot_pt(th, z):
    """Gummistiefel: Punkt des Umrisses in Höhe z (th = 0 zeigt zur Spitze +x; Ursprung = Ferse hinten unten)."""
    c, s = math.cos(th), math.sin(th); f = (1 + c) / 2
    wy = .046 + .012 * _st(-.3, .6, c)
    F = Vector((.15 + .15 * _se(c, 2.4), wy * _se(s, 2.2), 0))
    gr = 1 + .13 * _st(.16, .36, z)
    S = Vector((.082 + .063 * gr * c, .057 * gr * s, 0))
    p = F.lerp(S, _st(.018 + .04 * f, .1 + .13 * f ** 1.4, z)); return Vector((p.x, p.y, z))

def hz_boot(mat, band='rubber', tread=False, seed=0, n=16):
    """Gummistiefel mit Laufsohle (Profil am Rand, optional unten), Rand, Fersensporn, Schaftband, Zuglasche, hohlem Schaft."""
    K = []; rnd = random.Random(seed)
    def ring(z, off=0.0, src=None, zig=0.0):
        P = [boot_pt(2 * PI * i / n, src if src is not None else z) for i in range(n)]; out = []
        for i in range(n):
            tg = P[(i + 1) % n] - P[i - 1]; nn = Vector((tg.y, -tg.x, 0)).normalized()
            if nn.dot(P[i] - Vector((.13, 0, P[i].z))) < 0: nn = -nn
            o = off - (zig if i % 2 else 0); out.append(Vector((P[i].x + nn.x * o, P[i].y + nn.y * o, z)))
        return out
    K.append((loft([ring(0, -.004, .015), ring(.006, 0, .015), ring(.014, 0, .015, zig=.0045), ring(.026, .005, .015),
                    ring(.036, .005, .02), ring(.041, -.002, .03)], True, False), 'rubber'))
    up = [ring(z) for z in (.036, .055, .08, .105, .135, .165, .2, .25, .3, .34)]
    up += [ring(.349, .004), ring(.357, .002), ring(.359, -.004), ring(.352, -.008), ring(.29, -.008)]
    BF = lambda th, z: boot_pt(th, z); BC = lambda th, z: Vector((.12, 0, z))
    K.append((snap_to(loft(up, False, True), BF), mat))
    K.append((loft([ring(.311, .0012), ring(.315, .003), ring(.337, .003), ring(.341, .0012)]), band))
    bp = boot_pt(PI, .33)
    K.append((ftube([bp + Vector((.002, 0, -.012)), bp + Vector((-.012, 0, .002)), bp + Vector((-.012, 0, .03)), bp + Vector((.003, 0, .042))], .0045, 4), band))
    K.append((B(.03, .05, .022, .006, 0, .036), 'rubber', ))
    K.append((fdecal(BF, BC, PI / 2 + .25, .245, .3, .022, seed, off=.0015, n=8, rmin=.95), 'labr_white'))
    for i in range(3):
        K.append((fdecal(BF, BC, rnd.uniform(-2.6, 2.6), rnd.uniform(.05, .11), .35, .025, seed * 7 + i, off=.0015, n=7, rmin=.35), 'labr_mud'))
    if tread:                                                                            # Profil unter der Sohle (nur am umgekippten Stiefel sichtbar)
        for x in frange(.02, .285, .03):
            if .11 < x < .165: continue
            w = boot_pt(PI / 2, .015).y * (.75 if x < .1 else .85)
            for sy in (-1, 1):
                K.append((bar((x, sy * w, -.0035), (x + .014, 0, -.0035), .011, .007, nh=(0, 0, 1)), 'rubber'))
    return K

def hazmat_corner(g):
    """Schleuse: Garderobenleiste mit Doppelhaken, 2 Schutzanzüge, Vollmaske am Haken, Ablage mit Maske/Handschuhen/Klebeband/Anzug-
    Packungen, 4 Gummistiefel (einer umgekippt), Wandhalter mit Handschuhboxen und Überschuh-Spender."""
    X = XP1
    def put(K, M4):
        for bm, m in K: g(xform(bm, M4), m)
    # Garderobenleiste (Hartholz, 4 Senkkopfschrauben) mit Hakenrosetten
    g(BX(X, X + .022, 2.12, 3.42, 1.94, 2.04), 'wood', bev=(.004, 1))
    for yy in (2.16, 2.55, 2.93, 3.38):
        for zz in (1.962, 2.018):
            g(CY(.0062, .003, (X + .0235, yy, zz), 'X', seg=6), 'steel_grey'); g(BX(X + .0245, X + .0255, yy - .005, yy + .005, zz - .0007, zz + .0007), 'frame_dark')
    def hook(yy, double=True):
        g(BX(X + .022, X + .026, yy - .014, yy + .014, 1.958, 2.032), 'lab_steel_d', bev=(.0015, 1))
        for zz in (1.966, 2.024): g(CY(.0038, .002, (X + .027, yy, zz), 'X', seg=6), 'steel_grey')
        lo = [(.026, 1.997), (.05, 1.983), (.07, 1.967), (.085, 1.966), (.093, 1.978), (.094, 1.995)]
        g(ftube([Vector((X + u, yy, z)) for u, z in lo], .0055, 5), 'lab_steel_d'); g(CY(.0072, .008, (X + .094, yy, 1.997), seg=6), 'lab_steel_d')
        if double:
            up = [(.026, 2.008), (.04, 2.018), (.05, 2.032), (.053, 2.046)]
            g(ftube([Vector((X + u, yy, z)) for u, z in up], .005, 5), 'lab_steel_d'); g(CY(.0068, .007, (X + .053, yy, 2.048), seg=6), 'lab_steel_d')
    SA, MA, SB = 2.36, 2.725, 3.09
    for yy in (SA, SB): hook(yy)
    hook(MA, double=False)
    hz_suit(g, SA, 1.94, False, 3, name_tag='MIKE')
    hz_suit(g, SB, 1.94, True, 8)
    # Vollmaske am mittleren Haken: hängt an der Spinde der Kopfbänderung, Blick leicht nach unten (Schwerpunkt unter dem Haken)
    Hl = Vector((0, -.075, .2)); Hw = Vector((X + .08, MA, 1.972)); tilt = math.atan2(.075 - .01, .22)
    probe = [v.co.copy() for bm, m in hz_mask(Hl, (0, 0, -1)) for v in bm.verts]
    while tilt > -.8:                                                                    # liegt sie an der Wand an, kippt das Kinn nach vorn
        Rm = Matrix.Rotation(tilt, 4, 'Y') @ Matrix.Rotation(-PI / 2, 4, 'Z'); Mm = Matrix.Translation(Hw - Rm @ Hl) @ Rm
        if min((Mm @ p_).x for p_ in probe) > X + .004: break
        tilt -= .03
    put(hz_mask(Hl, Rm.to_3x3().inverted() @ Vector((0, 0, -1))), Mm)
    # Ablage darüber (3 Winkel), darauf zweite Maske, Handschuhboxen, Klebeband, Ersatzfilter, verpackte Overalls
    ZS = 2.24
    g(BX(X, X + .25, 2.12, 3.42, ZS, ZS + .022), 'labr_ply', bev=(.003, 1)); g(BX(X + .246, X + .252, 2.12, 3.42, ZS - .012, ZS + .022), 'labr_batten', bev=(.002, 1))
    for yy in (2.2, 2.77, 3.34):
        g(BX(X, X + .004, yy - .015, yy + .015, ZS - .17, ZS), 'steel_grey'); g(BX(X, X + .2, yy - .015, yy + .015, ZS - .004, ZS), 'steel_grey')
        g(bar((X + .004, yy, ZS - .15), (X + .17, yy, ZS - .006), .022, .004, nh=(0, 1, 0)), 'steel_grey')
        for zz in (ZS - .14, ZS - .05): g(CY(.0045, .003, (X + .0055, yy, zz), 'X', seg=6), 'frame_dark')
    Rs = Matrix.Rotation(-.42, 4, 'Y') @ Matrix.Rotation(-PI / 2 - .25, 4, 'Z')        # zweite Maske: sitzt, Blick schräg nach oben
    Hs = Vector((0, -.12, -.06)); KS = hz_mask(Hs, Rs.to_3x3().inverted() @ Vector((0, 0, -1)), ('labr_filt_b', 'hazard_y'))
    vs_ = [Rs @ v.co for bm, m in KS for v in bm.verts]
    lo_ = Vector((min(v.x for v in vs_), 0, min(v.z for v in vs_)))
    put(KS, Matrix.Translation(Vector((X + .012 - lo_.x, 3.05, ZS + .022 - lo_.z))) @ Rs)
    for i, (y0, m) in enumerate(((2.15, 'labr_gbox'), (2.16, 'labr_gbox_v'))):            # Handschuhboxen (gestapelt)
        z0 = ZS + .022 + i * .066; rz = (-.06, .08)[i]
        bx_ = B(.125, .24, .065, 0, 0, 0); R(bx_, rz); g(move(bx_, (X + .1, y0 + .14, z0)), m, bev=(.004, 1))
        ob = disc(.03, 0, 10, squash=2.2); R(ob, rz); g(move(ob, (X + .1, y0 + .14, z0 + .0655)), 'lab_ink')
        tf = bmesh.new(); bmesh.ops.create_icosphere(tf, subdivisions=1, radius=.03); jitter(tf, .012, seed=i + 3)
        for v in tf.verts: v.co.z = abs(v.co.z) * 1.3; v.co.y *= 1.6
        R(tf, rz); g(move(tf, (X + .1, y0 + .14, z0 + .062)), ('labr_nitrile_b', 'labr_nitrile_g')[i])
        t = text_bm('NITRILE · ' + 'ML'[i], height=.02, width=.2, font='impact', res=1); R(t, PI / 2, 'Z'); g(move(t, (X + .1626 + .0005, y0 + .14, z0 + .033)), 'labr_white')
    g(ann(.03, .052, ZS + .022, ZS + .07, 16, (X + .1, 2.6)), 'labr_tape'); g(ann(.027, .03, ZS + .022, ZS + .07, 12, (X + .1, 2.6)), 'cardboard')
    tb2 = bmesh.new(); tb2.faces.new([tb2.verts.new(v) for v in ((X + .152, 2.59, ZS + .07), (X + .152, 2.61, ZS + .07), (X + .168, 2.612, ZS + .03), (X + .168, 2.592, ZS + .03))]); g(tb2, 'labr_tape')
    FK = []; hz_filter(FK, 'labr_filt_m', 'labr_filt_b')                                # Ersatzfilter liegend
    put(FK, Matrix.Translation((X + .12, 2.79, ZS + .022 + .046)) @ Matrix.Rotation(-PI / 2, 4, 'X') @ Matrix.Rotation(.4, 4, 'Z'))
    for i in range(2):                                                                   # verpackte Overalls (Folienbeutel mit Etikett)
        z0 = ZS + .022 + i * .042; bg = B(.2, .19, .04, 0, 0, 0); R(bg, (.05, -.09)[i]); g(move(bg, (X + .12, 3.31, z0)), 'labr_bag', bev=(.012, 2))
        g(BX(X + .2205, X + .2215, 3.26, 3.36, z0 + .008, z0 + .032), 'labr_white')
        t = text_bm('COVERALL ' + ('L', 'XL')[i], height=.011, width=.09, font='impact', res=1); R(t, PI / 2, 'Z'); g(move(t, (X + .222, 3.31, z0 + .02)), 'lab_ink')
    # Gummistiefel: Paar gelb (unter Anzug A), grün stehend + grün umgekippt (Sohle zum Gang)
    for (yy, rz, mat, band, sd) in ((2.235, -.1, 'labr_boot', 'rubber', 1), (2.49, .07, 'labr_boot', 'rubber', 2), (2.95, .04, 'labr_boot_g', 'labr_boot', 3)):
        put(hz_boot(mat, band, seed=sd), Matrix.Translation((X + .045, yy, 0)) @ Matrix.Rotation(rz, 4, 'Z'))
    Rb = Matrix(((0, 0, -1), (1, 0, 0), (0, -1, 0))).to_4x4()
    put(hz_boot('labr_boot_g', 'labr_boot', tread=True, seed=4), Matrix.Translation((X + .398, 3.115, .066)) @ Matrix.Rotation(-.06, 4, 'X') @ Rb)
    # Wandhalter mit zwei Handschuhboxen + Überschuh-Spender (links neben den Anzügen, über Hüfthöhe)
    YH0, YH1 = 1.71, 2.01
    g(BX(X, X + .006, YH0, YH1, 1.1, 1.4), 'lab_steel', bev=(.002, 1))
    g(BX(X, X + .08, YH0, YH1, 1.1, 1.108), 'lab_steel', bev=(.002, 1))
    for zz in (1.16, 1.3):
        g(ftube([(X + .006, YH0 + .004, zz), (X + .078, YH0 + .004, zz), (X + .078, YH1 - .004, zz), (X + .006, YH1 - .004, zz)], .0025, 4), 'lab_steel')
    for yy in (YH0 + .025, YH1 - .025):
        for zz in (1.13, 1.38): g(CY(.004, .003, (X + .0075, yy, zz), 'X', seg=6), 'frame_dark')
    for i, (m, gm) in enumerate((('labr_gbox', 'labr_nitrile_b'), ('labr_gbox_v', 'labr_nitrile_b'))):
        yc_ = YH0 + .077 + i * .146
        g(BX(X + .008, X + .072, yc_ - .062, yc_ + .062, 1.108, 1.348), m, bev=(.004, 1))
        ob = disc(.022, 0, 10, squash=2.4); R(ob, PI / 2, 'Y'); g(move(ob, (X + .0725, yc_, 1.29)), 'lab_ink')
        tf = bmesh.new(); bmesh.ops.create_icosphere(tf, subdivisions=1, radius=.024); jitter(tf, .01, seed=i + 7)
        for v in tf.verts: v.co.x = abs(v.co.x) * 1.4; v.co.z = v.co.z * 1.5 - .01
        g(move(tf, (X + .072, yc_, 1.28)), gm)
        g(BX(X + .0721, X + .0726, yc_ - .05, yc_ + .05, 1.15, 1.2), 'labr_white')
        t = text_bm('NITRILE ' + 'ML'[i], height=.016, width=.09, font='impact', res=1); R(t, PI / 2, 'Z'); g(move(t, (X + .0729, yc_, 1.175)), 'lab_ink')
    YD0, YD1, ZD0, ZD1 = 1.73, 1.99, .8, 1.06                                            # Überschuh-Spender
    g(BX(X, X + .14, YD0, YD1, ZD0, ZD1), 'labr_white', bev=(.008, 2))
    g(BX(X + .14, X + .143, YD0 + .04, YD1 - .04, ZD0 + .09, ZD1 - .03), 'frame_dark'); g(BX(X + .135, X + .1435, YD0 + .05, YD1 - .05, ZD0 + .1, ZD1 - .04), 'lab_blue')
    g(BX(X + .1435, X + .145, YD0 + .05, YD1 - .05, ZD0 + .1, ZD1 - .04), 'glass')
    g(BX(X + .14, X + .1425, YD0 + .05, YD1 - .05, ZD0 + .03, ZD0 + .06), 'lab_ink')
    sh_ = bmesh.new(); bmesh.ops.create_icosphere(sh_, subdivisions=1, radius=.045); jitter(sh_, .008, seed=12)
    for v in sh_.verts: v.co.x = max(v.co.x, -.01) * .5; v.co.z *= .35
    g(move(sh_, (X + .143, (YD0 + YD1) / 2 + .02, ZD0 + .04)), 'lab_blue')
    t = text_bm('OVERSHOES', height=.022, width=.2, font='impact', res=1); R(t, PI / 2, 'Z'); g(move(t, (X + .1415, (YD0 + YD1) / 2, ZD1 - .018)), 'lab_ink')
    for yy in (YD0 + .02, YD1 - .02): g(CY(.005, .003, (X + .1415, yy, ZD1 - .02), 'X', seg=6), 'steel_grey')

# ================================================================ Bau
def build():
    lab = root('lab', kind='lab', upgrade='z_lab', door_need='z_lab')
    rnd = random.Random(17)
    # ------------------------------------------------ Außenhülle (Backstein unten, Trapezblech oben, Sockel, Abdeckung)
    ex = Kit('ext'); ZB = 2.45
    for (y0, y1, sg) in ((YNI, YNO, 1), (YSO, YSI, -1)):                    # Nord- und Südwand (Oberkante folgt dem Dach)
        yo = y1 if sg > 0 else y0
        ex(BX(XWO, XE, y0, y1, 0, ZB), 'brick', bev=(.015, 1))
        pts = [(XWO, ZB), (XE, ZB), (XE, roofz(XE) - .1), (XWO, roofz(XWO) - .1)]
        b = prism(pts, y1 - y0, y0); ex(b, 'labr_tin')
        ex(BX(XWO - .02, XE, yo - (.02 if sg < 0 else 0), yo + (.02 if sg > 0 else 0), 0, .45), 'labr_socle')
        ex(BX(XWO - .04, XE, yo - (.05 if sg < 0 else -.0), yo + (.05 if sg > 0 else 0), ZB, ZB + .08), 'labr_coping', bev=(.01, 1))
        ribs_x(ex, XWO, XE, yo, ZB + .08, lambda x: roofz(x) - .12, .22, 'labr_tin', sg)
        for zl in (.75, 1.25, 1.85):
            ex(BX(XWO, XE, yo - (.006 if sg < 0 else 0), yo + (.006 if sg > 0 else 0), zl, zl + .012), 'brick_d')
        for _ in range(28):
            x = rnd.uniform(XWO + .3, XE - .5); z = rnd.uniform(.5, 2.3)
            ex(BX(x, x + .23, yo - (.02 if sg < 0 else 0), yo + (.02 if sg > 0 else 0), z, z + .07), rnd.choice(('labr_brick_l', 'brick_d')))
    bd = BD = Kit("backdoor"); yd = Kit("yard")                                     # Teile backdoor/yard (hide_if z_lab2): verschwinden mit dem Anbau
    for (y0, y1) in ((YSO, DX0), (DX1, YNO)): ex(BX(XWO, XWI, y0, y1, 0, ZB), 'brick', bev=(.015, 1))   # Westwand mit Durchbruch DX0…DX1
    ex(BX(XWO, XWI, DX0, DX1, DOPH, ZB), 'brick', bev=(.015, 1)); bd(BX(XWO, XWI, DX0, DX1, 0, DOPH), 'brick', bev=(.015, 1))
    ex(BX(XWO, XWI, YSO, YNO, ZB, roofz(XWO) - .1), 'labr_tin')
    for (y0, y1) in ((YSO - .02, DX0), (DX1, YNO + .02)): ex(BX(XWO - .02, XWO, y0, y1, 0, .45), 'labr_socle')
    bd(BX(XWO - .02, XWO, DX0, DX1, 0, .45), 'labr_socle')
    ex(BX(XWO - .05, XWO, YSO - .05, YNO + .05, ZB, ZB + .08), 'labr_coping', bev=(.01, 1))
    y = YSO + .11
    while y < YNO:
        ex(BX(XWO - .03, XWO, y - .03, y + .03, ZB + .08, roofz(XWO) - .12), 'labr_tin'); y += .22
    for zl in (.75, 1.25, 1.85):
        for (y0, y1) in ((YSO, DX0), (DX1, YNO)): ex(BX(XWO - .006, XWO, y0, y1, zl, zl + .012), 'brick_d')
        bd(BX(XWO - .006, XWO, DX0, DX1, zl, zl + .012), 'brick_d')
    for _ in range(18):
        yy = rnd.uniform(YSO + .3, YNO - .5); z = rnd.uniform(.5, 2.3)
        (bd if yy + .23 > DX0 and yy < DX1 and z < DOPH else ex)(BX(XWO - .02, XWO, yy, yy + .23, z, z + .07), rnd.choice(('labr_brick_l', 'brick_d')))
    ex(BX(XWO - .06, XE, YSO - .06, YNO + .06, -.03, .05), 'concrete_d', bev=(.02, 1))   # Streifenfundament
    # Pultdach: Platte + Trapezrippen entlang des Gefälles, Ortgang, Anschlussblech an der Halle, Rinne + Fallrohr
    rb = bmesh.new(); ys = (YSO - .2, YNO + .2)
    V = [rb.verts.new((x, yy, roofz(x) + dz)) for x in (XR0, XR1) for yy in ys for dz in (-.08, 0)]
    for f in ((0, 2, 6, 4), (1, 5, 7, 3), (0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6)): rb.faces.new([V[i] for i in f])
    bmesh.ops.recalc_face_normals(rb, faces=rb.faces); ex(rb, 'labr_tin')
    yy = ys[0] + .1
    while yy < ys[1]:
        rr = bmesh.new(); vv = [rr.verts.new(p) for p in ((XR0, yy - .03, roofz(XR0)), (XR1, yy - .03, roofz(XR1)), (XR1, yy, roofz(XR1) + .035),
                                                             (XR0, yy, roofz(XR0) + .035), (XR1, yy + .03, roofz(XR1)), (XR0, yy + .03, roofz(XR0)))]
        rr.faces.new((vv[0], vv[1], vv[2], vv[3])); rr.faces.new((vv[3], vv[2], vv[4], vv[5])); ex(rr, 'labr_tin'); yy += .2
    for sy in ys:
        ex(bar((XR0, sy, roofz(XR0) - .02), (XR1, sy, roofz(XR1) - .02), .05, .12, nh=(0, 1, 0)), 'labr_coping')
    ex(BX(XE - .12, XE + .02, ys[0], ys[1], roofz(XE) - .02, roofz(XE) + .06), 'steel_grey', bev=(.01, 1))  # Anschlussblech
    gb = bmesh.new()                                                                                        # Rinne (Halbrohr) an der Westtraufe
    ring = [Vector((XR0 - .09 + .09 * math.cos(a), 0, roofz(XR0) - .1 - .09 * math.sin(a))) for a in [i * PI / 6 for i in range(7)]]
    rings = [[p + Vector((0, yy, 0)) for p in ring] for yy in ys]
    yd(loft(rings, False, False), 'steel_grey')                               # Rinne + Fallrohr West: weichen dem Anbau
    DP = Vector((XR0 - .09, YSO - .05))
    yd(tube([(DP.x, DP.y, roofz(XR0) - .16), (DP.x + .05, DP.y, roofz(XR0) - .5), (XWO - .08, DP.y, 2.6), (XWO - .08, DP.y, .25), (XWO - .25, DP.y, .05)], .045, 8), 'steel_grey')
    for z in (.8, 1.6, 2.3): yd(BX(XWO - .14, XWO, DP.y - .05, DP.y + .05, z, z + .04), 'frame_dark')
    # Abluftrohr der Abzugshaube durchs Dach mit Regenhaube, Pilzlüfter über dem Grow-Bereich
    SX, SY = -47.62, -.3
    ex(CY(.16, 1.0, (SX, SY, roofz(SX) + .45), seg=14), 'lab_steel'); ex(CY(.24, .05, (SX, SY, roofz(SX) + .02), seg=14), 'labr_tar')
    ex(loft([ring_pts(.3, roofz(SX) + 1.05, 14, SX, SY), ring_pts(.06, roofz(SX) + 1.22, 14, SX, SY)], True, True), 'lab_steel')
    for i in range(3):
        a = i * 2 * PI / 3; ex(rod((SX + math.cos(a) * .15, SY + math.sin(a) * .15, roofz(SX) + .92), (SX + math.cos(a) * .26, SY + math.sin(a) * .26, roofz(SX) + 1.07), .01, 4), 'lab_steel_d')
    for (fx, fy) in ((-45.4, 3.0), (-42.0, 3.4)):
        ex(CY(.2, .12, (fx, fy, roofz(fx) + .06), seg=12), 'lab_steel_d'); ex(CY(.17, .3, (fx, fy, roofz(fx) + .27), seg=12), 'lab_steel')
        ex(loft([ring_pts(.3, roofz(fx) + .42, 14, fx, fy), ring_pts(.3, roofz(fx) + .48, 14, fx, fy), ring_pts(.08, roofz(fx) + .6, 14, fx, fy)], True, True), 'lab_steel')
    # Klimagerät + Lüftungsgitter an der Nordwand, Stromzähler + Kabelrohr von der Halle an der Südwand
    ex(BX(-44.9, -44.0, YNO, YNO + .38, 1.55, 2.15), 'labr_white', bev=(.015, 2))
    ex(CY(.22, .01, (-44.42, YNO + .385, 1.85), 'Y', seg=16), 'frame_dark')
    for i in range(5): ex(BX(-44.62 + i * .1, -44.6 + i * .1, YNO + .38, YNO + .395, 1.65, 2.05), 'frame_dark')
    for sx in (-44.8, -44.1): ex(bar((sx, YNO, 1.5), (sx, YNO + .35, 1.5), .04, .04), 'frame_dark')
    ex(tube([(-44.05, YNO + .2, 1.6), (-43.9, YNO + .05, 1.4), (-43.9, YNO + .02, 1.0), (-43.9, YNO, .9)], .015, 5), 'rubber')
    ex(BX(-42.4, -41.8, YNO, YNO + .06, 1.9, 2.3), 'steel_grey', bev=(.008, 1))
    for i in range(6): ex(BX(-42.36, -41.84, YNO + .06, YNO + .08, 1.94 + i * .06, 1.96 + i * .06), 'frame_dark')
    ex(BX(-38.0, -37.5, YSO - .2, YSO, 1.1, 1.7), 'steel_grey', bev=(.01, 1)); ex(BX(-37.9, -37.6, YSO - .205, YSO - .2, 1.4, 1.6), 'lab_ink')
    ex(CY(.06, .005, (-37.75, YSO - .208, 1.3), 'Y', seg=12), 'glass')
    ex(tube([(XE - .02, YSO - .08, 2.3), (-37.4, YSO - .08, 2.3), (-37.6, YSO - .08, 1.7)], .025, 6), 'steel_grey')
    # vernagelte Fenster (Nord + Süd), zugeschweißte Hintertür West mit Gitter und Kette
    for (sg, yo) in ((1, YNO), (-1, YSO)):
        x0, x1 = -40.6, -39.6
        ex(BX(x0 - .06, x1 + .06, yo - (.03 if sg < 0 else 0), yo + (.03 if sg > 0 else 0), 1.24, 2.16), 'frame_dark')
        for i in range(4):
            z = 1.3 + i * .21; b_ = BX(x0 - .08, x1 + .08, yo - (.045 if sg < 0 else 0), yo + (.045 if sg > 0 else 0), z, z + .18)
            R(b_, rnd.uniform(-.06, .06), 'Y', cent=((x0 + x1) / 2, yo, z + .09)); ex(b_, 'labr_ply', bev=(.005, 1))
        ex(BX(x0 - .2, x1 + .2, yo - (.03 if sg < 0 else 0), yo + (.03 if sg > 0 else 0), 1.16, 1.24), 'labr_coping')
    # Hintertür West (y DX0…DX1): zugeschweißt, Gitter, Kette – alles im Teil backdoor; Schild bleibt (im Anbau über dem Durchbruch)
    bd(BX(XWO - .05, XWO, DX0 - .08, DX1 + .08, 0, DOPH), 'frame_dark', bev=(.006, 1))
    bd(BX(XWO - .06, XWO - .01, DX0, DX1, .02, 2.1), 'labr_rust', bev=(.006, 1))
    for yy in frange(DX0 + .08, DX1 - .08, .14): bd(BX(XWO - .1, XWO - .06, yy - .012, yy + .012, .05, 2.05), 'frame_dark')
    for z in (.4, 1.1, 1.8): bd(BX(XWO - .11, XWO - .06, DX0 - .1, DX1 + .1, z, z + .04), 'frame_dark')
    for i in range(8): bd(torus(.025, .007, at=(XWO - .13, DX1 - .2 + i * .02, 1.0 - i * .045), seg=8, seg2=3, axis='Y' if i % 2 else 'Z'), 'steel_grey')
    bd(BX(XWO - .16, XWO - .12, DX1 - .3, DX1 - .22, .6, .7), 'brass', bev=(.006, 1))
    sign_plate(ex, (XWO - .07, (DX0 + DX1) / 2, 2.38), '-x', .5, .14, [('NO ENTRY', .07)], 'sign_y')
    tufts(yd, [(XWO - .2, yy) for yy in frange(YSO, YNO, .9)], 4)
    tufts(ex, [(xx, YNO + .2) for xx in frange(XWO, XE, 1.1)] + [(xx, YSO - .2) for xx in frange(XWO, XE - 1.0, 1.3)], 3)
    o_ext = ex.done('lab.ext', lab)

    # ------------------------------------------------ Innenhülle: Boden, Folie, Fliesen, Decke, Trennwand mit Vorhang
    sh = Kit('shell')
    sh(grid((XWI, YSI, .006), (XP0 - XWI, 0, 0), (0, YNI - YSI, 0), 18, 16, (0, 0, 1)), 'labr_floor')          # Epoxidboden
    sh(BX(XWI, XP0, YSI, YNI, -.02, .004), 'labr_floor_d')
    sh(grid((XP1, YSI, .006), (XE - XP1, 0, 0), (0, YNI - YSI, 0), 4, 16, (0, 0, 1)), 'concrete_d')              # Gang: Beton
    sh(BX(XP1, XE, YSI, YNI, -.02, .004), 'concrete_d')
    for (x0, x1, y0, y1) in ((XWI, XP0, YNI - .1, YNI), (XWI, XP0, YSI, YSI + .1), (XWI, XWI + .1, YSI, DX0), (XWI, XWI + .1, DX1, YNI)):   # Hohlkehle
        sh(BX(x0, x1, y0, y1, .006, .1), 'labr_floor_d', bev=(.02, 1))
    bd(BX(XWI, XWI + .1, DX0, DX1, .006, .1), 'labr_floor_d', bev=(.02, 1))
    DR = Vector((-44.2, .1))                                                                                    # Bodenablauf
    sh(BX(DR.x - .2, DR.x + .2, DR.y - .2, DR.y + .2, .006, .012), 'lab_steel_d', bev=(.004, 1))
    for i in range(7): sh(BX(DR.x - .17 + i * .055, DR.x - .15 + i * .055, DR.y - .17, DR.y + .17, .012, .014), 'lab_ink')
    for i in range(14):
        a = rnd.uniform(0, 2 * PI); rr = rnd.uniform(.3, 1.4)
        sh(move(disc(rnd.uniform(.06, .22), 0, 10, wob=.3, seed=i), (DR.x + math.cos(a) * rr, DR.y + math.sin(a) * rr, .0068 + i * .0001)), 'labr_floor_d')
    for name, at, rz, pr in SPOTS:                                                                              # Klebeband um die Stationsplätze
        if pr.get('wall') or at[0] < XWI: continue
        floor_tape(sh, name, at, rz, pr)
    for (cx, cy, w, d) in ((-46.0, -.3, .9, 1.4), (-43.9, -2.6, 1.0, .8), (-41.9, -2.7, 2.0, .8), (-46.3, 1.85, 3.2, .7)):    # Gummimatten
        sh(BX(cx - w / 2, cx + w / 2, cy - d / 2, cy + d / 2, .006, .016), 'rubber', bev=(.006, 1))
    sh(BX(-37.6, -36.8, DY0 - .05, DY1 + .05, .006, .016), 'rubber', bev=(.006, 1))
    for (x0, x1) in ((XP1, -37.9), (-37.7, XE)):                                                                 # Bodenmarkierung im Gang
        sh(BX(x0, x1, DY0 - .12, DY0 - .07, .006, .009), 'hazard_y'); sh(BX(x0, x1, DY1 + .07, DY1 + .12, .006, .009), 'hazard_y')
    # Folie an den Innenwänden (unterteilt), Latten, Faltenstreifen
    def foilwall(o, u, n, nu, battens=True, K=None, ceil=CEIL, mat='labr_foil', mat_d='labr_foil_d', top=None):
        K = K or sh; top = top or ceil
        K(grid(o, u, (0, 0, top - Vector(o).z), nu, 4, n), mat)
        L = Vector(u).length; dirn = Vector(u).normalized(); nn = Vector(n)
        a = .6
        while battens and a < L - .2:
            p = Vector(o) + dirn * a + nn * .012
            K(bar(p + Vector((0, 0, .12)), p + Vector((0, 0, ceil - .12)), .045, .02, nh=tuple(nn)), 'labr_batten'); a += 1.2
        for zz in ((.12, ceil - .14) if battens else ()):
            p = Vector(o) + nn * .012; K(bar(p + Vector((0, 0, zz)), p + dirn * L + Vector((0, 0, zz)), .05, .02, nh=tuple(nn)), 'labr_batten')
        for i in range(int(L / .9) if battens else 0):
            a0 = rnd.uniform(.2, L - .3); p = Vector(o) + dirn * a0 + nn * .006
            K(bar(p + Vector((0, 0, rnd.uniform(.3, .9))), p + dirn * rnd.uniform(-.25, .25) + Vector((0, 0, rnd.uniform(1.6, ceil - .35))), .02, .004, nh=tuple(nn)), mat_d)
    foilwall((XWI + .01, YNI - .01, .1), (XP0 - XWI - .02, 0, 0), (0, -1, 0), 14)
    foilwall((XWI + .01, YSI + .01, .1), (XP0 - XWI - .02, 0, 0), (0, 1, 0), 14)
    foilwall((XWI + .01, YSI + .01, .1), (0, DX0 - YSI - .01, 0), (1, 0, 0), 3)                     # West: Süd- und Nordstück, Durchbruch
    foilwall((XWI + .01, DX1, .1), (0, YNI - .01 - DX1, 0), (1, 0, 0), 9)
    foilwall((XWI + .01, DX0, .1), (0, DX1 - DX0, 0), (1, 0, 0), 2, battens=False, K=bd, top=DOPH)
    sh(grid((XWI + .01, DX0, DOPH), (0, DX1 - DX0, 0), (0, 0, CEIL - DOPH), 2, 2, (1, 0, 0)), 'labr_foil')
    # Fliesenspiegel hinter dem Reaktor (Westwand)
    TY0, TY1 = -1.25, .85
    sh(BX(XWI + .02, XWI + .035, TY0, TY1, .1, 2.2), 'labr_tile')
    for zz in frange(.25, 2.15, .15): sh(BX(XWI + .035, XWI + .038, TY0, TY1, zz, zz + .006), 'labr_grout')
    for yy in frange(TY0 + .15, TY1 - .05, .15): sh(BX(XWI + .035, XWI + .038, yy, yy + .006, .1, 2.2), 'labr_grout')
    # Trennwand Labor | Gang (Holzständer mit Folie, Öffnung mit Streifenvorhang)
    for (y0, y1) in ((YSI, DY0), (DY1, YNI)):
        sh(BX(XP0, XP1, y0, y1, 0, CEIL), 'labr_ply', bev=(.006, 1))
        sh(grid((XP0 - .006, y0, .1), (0, y1 - y0, 0), (0, 0, CEIL - .1), max(2, int((y1 - y0) / .8)), 4, (-1, 0, 0)), 'labr_foil')
    sh(BX(XP0, XP1, DY0, DY1, DH, CEIL), 'labr_ply', bev=(.006, 1))
    for yy in (DY0, DY1): sh(BX(XP0 - .02, XP1 + .02, yy - .03 if yy == DY0 else yy, yy if yy == DY0 else yy + .03, 0, DH + .03), 'lab_steel_d')
    sh(BX(XP0 - .02, XP1 + .02, DY0 - .03, DY1 + .03, DH, DH + .05), 'lab_steel_d')
    n_st = 7; ws = (DY1 - DY0) / n_st
    for i in range(n_st):                                                     # PVC-Streifen (leicht überlappend, unten aufgefächert)
        yc = DY0 + ws * (i + .5); st = bmesh.new()
        vs = [(XP0 - .02 + (i % 2) * .008, yc - ws * .58, DH - .01), (XP0 - .02 + (i % 2) * .008, yc + ws * .58, DH - .01),
              (XP0 - .02 + (i % 2) * .008 - rnd.uniform(0, .03), yc + ws * .58 + rnd.uniform(-.02, .02), .04), (XP0 - .02 + (i % 2) * .008 - rnd.uniform(0, .03), yc - ws * .58 + rnd.uniform(-.02, .02), .04)]
        st.faces.new([st.verts.new(v) for v in vs]); sh(st, 'labr_strip')
    # Decke mit Balken (unterteilt für AO)
    sh(grid((XWI, YSI, CEIL), (XE - XWI, 0, 0), (0, YNI - YSI, 0), 22, 14, (0, 0, -1)), 'labr_ceiling')
    sh(BX(XWO, XE, YSO, YNO, CEIL, CEIL + .04), 'labr_ceiling')
    x = XWI + .55
    while x < XE - .2:
        sh(BX(x - .04, x + .04, YSI, YNI, CEIL - .14, CEIL), 'labr_batten', bev=(.006, 1)); x += 1.15
    # Gang: Innenseite der Hallenwand ist alte Backstein-Außenwand von Halle 2 (in hall2.glb); Nord-/Südwand des Gangs verputzt
    for (y0, y1, n) in ((YNI - .01, YNI, (0, -1, 0)), (YSI, YSI + .01, (0, 1, 0))):
        sh(grid((XP1, y0 if n[1] < 0 else y1, .006), (XE - XP1, 0, 0), (0, 0, CEIL - .006), 3, 4, n), 'labr_coping')
    o_shell = sh.done('lab.shell', lab)

    # ------------------------------------------------ Einbauten Labor (statisch)
    eq = Kit('equip')
    # Abzugshaube über dem Reaktor (Wand West), Kanal durch die Decke
    HX0, HX1, HY0, HY1, HZ0 = XWI, XWI + 1.2, -1.05, .45, 2.2
    hb = loft([[Vector(p) for p in ((HX0, HY0, HZ0), (HX1, HY0, HZ0), (HX1, HY1, HZ0), (HX0, HY1, HZ0))],
               [Vector(p) for p in ((HX0, HY0 + .05, HZ0 + .12), (HX1, HY0 + .05, HZ0 + .12), (HX1, HY1 - .05, HZ0 + .12), (HX0, HY1 - .05, HZ0 + .12))],
               [Vector(p) for p in ((HX0, -.55, CEIL - .12), (HX0 + .5, -.55, CEIL - .12), (HX0 + .5, -.05, CEIL - .12), (HX0, -.05, CEIL - .12))]], False, True)
    eq(hb, 'lab_steel', bev=(.008, 1))
    eq(BX(HX0, HX1 + .02, HY0 - .02, HY1 + .02, HZ0 - .04, HZ0), 'lab_steel_d', bev=(.006, 1))
    for i in range(6): eq(BX(HX0 + .1, HX1 - .1, HY0 + .12 + i * .2, HY0 + .15 + i * .2, HZ0 + .002, HZ0 + .01), 'lab_ink')      # Fettfilter
    eq(BX(HX1 - .25, HX1 - .05, HY0 - .03, HY0 - .021, HZ0 + .02, HZ0 + .1), 'lab_ink'); eq(B(.03, .006, .02, HX1 - .1, HY0 - .03, HZ0 + .05), 'lab_led_g')
    eq(BX(HX0 + .3, HX0 + .7, -.4, -.2, HZ0 - .045, HZ0 - .04), 'labr_tube')                          # Haubenlicht
    eq(CY(.17, .3, (HX0 + .25, -.3, CEIL - .02), seg=14), 'lab_steel')
    sign_plate(eq, (HX1 + .01, HY0 + .5, HZ0 + .06), '+x', .36, .1, [('EXHAUST ON', .05)], 'hazard_y')
    # Lüftungsrohr Grow-Bereich: Flexrohr unter der Decke → Wandlüfter Nord
    dpts = [Vector(p) for p in ((-47.9, 3.3, 2.5), (-46.6, 3.38, 2.56), (-45.2, 3.3, 2.5), (-43.8, 3.4, 2.55), (-42.6, 3.55, 2.45), (-42.1, YNI - .25, 2.1))]
    eq(tube(dpts, .1, 10), 'lab_duct')
    for i in range(1, 40):
        t = i / 40; seg_i = min(int(t * 5), 4); p = dpts[seg_i].lerp(dpts[seg_i + 1], t * 5 - seg_i)
        d = (dpts[seg_i + 1] - dpts[seg_i]).normalized(); tr = torus(.102, .006, seg=10, seg2=3, axis='Z')
        bmesh.ops.transform(tr, matrix=d.to_track_quat('Z', 'Y').to_matrix().to_4x4(), verts=tr.verts); eq(move(tr, p), 'lab_steel_d')
    eq(BX(-42.45, -41.75, YNI - .2, YNI, 1.85, 2.35), 'lab_ledbar', bev=(.01, 1)); eq(CY(.16, .02, (-42.1, YNI - .21, 2.1), 'Y', seg=14), 'lab_ink')
    for x in (-47.0, -45.2, -43.6):                                            # Hänger
        eq(rod((x, 3.33, CEIL), (x, 3.33, 2.6), .006, 4), 'lab_steel_d')
    # Grow-Lichtleisten an der Decke über den Zelten, Leuchtstoffröhren im Raum und im Gang
    for (x0, x1, yy) in ((-47.9, -44.6, 2.6), (-47.9, -44.6, 3.95)):
        eq(BX(x0, x1, yy - .05, yy + .05, CEIL - .2, CEIL - .14), 'lab_ledbar', bev=(.006, 1))
        eq(BX(x0 + .03, x1 - .03, yy - .035, yy + .035, CEIL - .204, CEIL - .2), 'lab_grow')
        for x in (x0 + .3, x1 - .3): eq(rod((x, yy, CEIL - .14), (x, yy, CEIL), .005, 4), 'lab_steel_d')
    for (fx, fy, L) in ((-44.6, -1.2, 1.5), (-41.2, -1.2, 1.5), (-41.6, 2.2, 1.5), (-37.8, 2.8, 1.2)):
        eq(BX(fx - L / 2, fx + L / 2, fy - .1, fy + .1, CEIL - .26, CEIL - .2), 'labr_white', bev=(.01, 1))
        for dy in (-.05, .05): eq(CY(.016, L - .1, (fx, fy + dy, CEIL - .272), 'X', seg=8), 'labr_tube')
        for sx in (-1, 1): eq(rod((fx + sx * L * .35, fy, CEIL - .2), (fx + sx * L * .35, fy, CEIL), .004, 4), 'lab_steel_d')
    eq(CY(.05, .1, (-37.8, 1.15, CEIL - .08), seg=10), 'frame_dark'); eq(CY(.045, .1, (-37.8, 1.15, CEIL - .18), seg=10), 'labr_tube')   # Gang: Käfigleuchte
    for i in range(4):
        a = i * PI / 2; eq(rod((-37.8 + math.cos(a) * .05, 1.15 + math.sin(a) * .05, CEIL - .13), (-37.8 + math.cos(a) * .055, 1.15 + math.sin(a) * .055, CEIL - .24), .004, 4), 'frame_dark')
    # Kabelpritschen Nord/Süd, Steckdosen hinter den Plätzen, Kabel herab
    for (yy, sg) in ((YNI - .2, 1), (YSI + .2, -1)):
        eq(BX(XWI + .3, XP0 - .2, yy - .1, yy + .1, 2.55, 2.57), 'steel_grey')
        for sy in (-1, 1): eq(BX(XWI + .3, XP0 - .2, yy + sy * .1 - .006, yy + sy * .1 + .006, 2.55, 2.62), 'steel_grey')
        for x in frange(XWI + .6, XP0 - .4, 1.15): eq(bar((x, yy + sg * .1, 2.55), (x, yy + sg * .21, 2.62), .03, .006, nh=(0, 0, 1)), 'steel_grey')
        for j, mt in enumerate(('rubber', 'lab_ink', 'lab_blue', 'rubber')):
            eq(BX(XWI + .3, XP0 - .2, yy - .07 + j * .04, yy - .045 + j * .04, 2.57, 2.595), mt)
    for (sx, sy, wall) in ((-47.2, YNI, 'n'), (-45.45, YNI, 'n'), (-43.4, YNI, 'n'), (-41.2, YNI, 'n'), (-43.9, YSI, 's'), (-41.9, YSI, 's'), (-46.4, YSI, 's')):
        sg = -1 if wall == 'n' else 1; yy = sy + sg * .02
        eq(BX(sx + .5, sx + .66, yy - .05 if sg > 0 else yy, yy if sg > 0 else yy + .05, 1.1, 1.3), 'labr_white', bev=(.008, 1))
        for dz in (.15, .24): eq(CY(.022, .006, (sx + .58, yy + sg * .055, 1.1 + dz - .05), 'Y', seg=10), 'frame_dark')
        eq(tube([(sx + .58, yy + sg * .03, 1.3), (sx + .6, yy + sg * .03, 2.0), (sx + .62, sy + sg * .2, 2.55)], .01, 5), 'rubber')
    eq(BX(XWI + .02, XWI + .2, -1.6, -1.35, 1.0, 1.3), 'labr_white', bev=(.008, 1))                    # Reaktor-Anschluss Westwand
    eq(tube([(XWI + .1, -1.47, 1.3), (XWI + .1, -1.47, 1.36), (XWI + .022, -1.47, 1.44), (XWI + .022, -1.47, 2.4), (XWI + .2, YSI + .25, 2.56)], .012, 5), 'rubber')   # Kabel hinter dem Schild
    # Verteilerkasten an der Trennwand (Laborseite) + Kabelbaum
    VB = (XP0 - .2, 2.45, 1.3)
    eq(BX(XP0 - .2, XP0, 2.3, 3.2, 1.2, 2.0), 'steel_grey', bev=(.012, 2)); eq(BX(XP0 - .205, XP0 - .2, 2.35, 3.15, 1.25, 1.95), 'labr_white')
    for i in range(6): eq(BX(XP0 - .21, XP0 - .2, 2.42 + i * .12, 2.5 + i * .12, 1.7, 1.82), ('frame_dark', 'lab_zone_r')[i % 2])
    for i in range(5): eq(tube([(XP0 - .1, 2.45 + i * .17, 2.0), (XP0 - .1, 2.45 + i * .17, 2.45), (XP0 - .25, YNI - .2 + (i - 2) * .01, 2.56)], .01, 5), ('rubber', 'lab_ink', 'lab_blue', 'rubber', 'lab_ink')[i])
    sign_plate(eq, (XP0 - .21, 2.75, 1.5), '-x', .32, .16, [('HIGH VOLTAGE', .045), ('ZONE 7', .035)], 'hazard_y', hz='star')
    # Schilder (Fantasie-Gefahrstoffzeichen), Feuerlöscher, Augendusche, Erste Hilfe, Uhr, Whiteboard
    sign_plate(eq, (XWI + .04, -1.45, 1.75), '+x', .42, .5, [('CAUTION', .06), ('AZUR + KOBALT', .04), ('KEEP APART', .04)], hz='spiral', hzfill='lab_zone_r')
    sign_plate(eq, (-44.6, YSI + .02, 2.0), '+y', .4, .44, [('MASK ON', .07), ('AT ALL TIMES', .04)], hz='drop', hzfill='lab_blue')
    sign_plate(eq, (-46.3, YNI - .03, 2.28), '-y', .5, .16, [('GROW ZONE · UV', .06)], 'labr_white')
    sign_plate(eq, (XP0 - .01, -.1, 2.05), '-x', .42, .3, [('NO OPEN FLAME', .06), ('NO PHONES', .05)], hz='star', hzfill='lab_zone_r')
    sign_plate(eq, (XP1 + .01, 1.86, 1.71), '+x', .4, .37, [('SEALED AREA', .06), (' ', .034), ('SUIT · MASK · GLOVES', .034)], hz='spiral', hzfill='hazard_y')
    EXT = Vector((XP0 - .08, .3, .0))                                           # Feuerlöscher an der Trennwand
    eq(CY(.075, .5, EXT + Vector((0, 0, .55)), seg=12), 'lab_zone_r', bev=(.008, 1)); eq(CY(.03, .08, EXT + Vector((0, 0, .84)), seg=8), 'frame_dark')
    eq(tube([EXT + Vector((0, 0, .86)), EXT + Vector((-.05, -.08, .8)), EXT + Vector((-.06, -.08, .4))], .01, 4), 'rubber')
    eq(BX(EXT.x + .03, EXT.x + .08, EXT.y - .08, EXT.y + .08, .5, .9), 'frame_dark')
    eq(BX(XP0 - .08, XP0, -.3, .1, 1.25, 1.65), 'lab_zone_g', bev=(.01, 1));
    t = text_bm('+', height=.14, font='impact'); R(t, -PI / 2, 'Z'); eq(move(t, (XP0 - .082, -.1, 1.45)), 'labr_white')
    eq(BX(XWI + .02, XWI + .18, .5, .8, 1.2, 1.55), 'labr_white', bev=(.01, 1))                        # Augendusche
    for dy in (-.07, .07): eq(CY(.05, .2, (XWI + .12, .65 + dy, 1.28), seg=10), 'lab_zone_g', bev=(.006, 1))
    eq(CY(.16, .04, (-42.5, YSI + .03, 2.3), 'Y', seg=20), 'labr_white', bev=(.006, 1)); eq(CY(.14, .004, (-42.5, YSI + .052, 2.3), 'Y', seg=20), 'labr_board')
    for a, L in ((.5, .09), (2.3, .12)): eq(bar((-42.5, YSI + .056, 2.3), (-42.5 + math.cos(a) * L, YSI + .056, 2.3 + math.sin(a) * L), .008, .003), 'lab_ink')
    WB = (-46.2, YSI + .03)                                                    # Whiteboard über Regal 1 → besser Westwand Nordteil
    wbx, wby, wbz = XWI + .03, 1.85, 1.6
    eq(BX(wbx, wbx + .03, wby - .55, wby + .55, wbz - .4, wbz + .4), 'steel_grey', bev=(.006, 1)); eq(BX(wbx + .03, wbx + .034, wby - .52, wby + .52, wbz - .37, wbz + .37), 'labr_board')
    for (body, yy, zz, sz) in (('AZ + KB', -.25, .2, .09), ('→ ★ ★', .22, .2, .08), ('BATCH 14', -.2, -.05, .07), ('H: 2/4  P: OK', .15, -.2, .06)):
        t = text_bm(body, height=sz, font='marker' if '★' not in body else 'impact'); R(t, PI / 2, 'Z'); eq(move(t, (wbx + .036, wby + yy, wbz + zz)), 'labr_marker')
    eq(bar((wbx + .036, wby - .45, wbz + .32), (wbx + .036, wby + .4, wbz + .3), .006, .002, nh=(1, 0, 0)), 'lab_zone_r')
    # Planen: blaue Plane durchhängend unter der Decke über dem Reaktor-/Grow-Bereich, grüne Plane über dem Südfenster
    eq(sagsheet((XWI + .05, 1.0, CEIL - .16), (XWI + 2.25, 1.0, CEIL - .16), (XWI + 2.25, 2.3, CEIL - .16), (XWI + .05, 2.3, CEIL - .16), .18, 8, 6, seed=2), 'labr_tarp_b')
    for (x, yy) in ((XWI + .05, 1.0), (XWI + 2.25, 1.0), (XWI + 2.25, 2.3), (XWI + .05, 2.3)): eq(CY(.02, .03, (x, yy, CEIL - .17), seg=6), 'steel_grey')
    eq(sagsheet((-40.75, YSI + .04, 2.3), (-39.45, YSI + .04, 2.3), (-39.45, YSI + .14, 1.05), (-40.75, YSI + .14, 1.05), .05, 6, 6, n=(0, 1, 0), seed=3), 'labr_tarp_g')
    eq(sagsheet((-40.75, YNI - .04, 2.3), (-39.45, YNI - .04, 2.3), (-39.45, YNI - .1, 1.05), (-40.75, YNI - .1, 1.05), .05, 6, 6, n=(0, -1, 0), seed=4), 'labr_foil_d')
    # Innenseite der Hintertür (Westwand): Blechtür mit Querriegel und Vorhängeschloss
    bd(BX(XWI, XWI + .04, DX0 - .06, DX1 + .06, 0, DOPH), 'frame_dark', bev=(.006, 1)); bd(BX(XWI + .01, XWI + .05, DX0, DX1, .02, 2.1), 'labr_rust', bev=(.006, 1))
    bd(BX(XWI + .05, XWI + .11, DX0 - .2, DX1 + .2, 1.0, 1.08), 'frame_dark', bev=(.006, 1))
    for yy in (DX0 - .15, DX1 + .15): bd(BX(XWI + .02, XWI + .12, yy - .04, yy + .04, .95, 1.13), 'steel_grey')
    bd(torus(.03, .008, at=(XWI + .13, DX1 + .1, .98), seg=10, seg2=4, axis='X'), 'steel_grey'); bd(BX(XWI + .11, XWI + .15, DX1 + .07, DX1 + .13, .88, .96), 'brass', bev=(.005, 1))
    # Deko: Hocker, Abfalltonne, Fass, Eimer, Kanister
    for (hx, hy) in ((-44.6, -1.6), (-46.1, 1.2)):
        eq(CY(.17, .04, (hx, hy, .64), seg=14), 'frame_dark', bev=(.008, 1))
        for i in range(3):
            a = i * 2 * PI / 3; eq(rod((hx + math.cos(a) * .12, hy + math.sin(a) * .12, .62), (hx + math.cos(a) * .2, hy + math.sin(a) * .2, 0), .012, 5), 'lab_steel_d')
        eq(torus(.15, .008, at=(hx, hy, .25), seg=12, seg2=3, axis='Z'), 'lab_steel_d')
    DRUM = Vector((-47.65, -2.55))                                              # Fass vor der alten Hintertür (Teil backdoor; die Tonne steht jetzt im Anbau)
    bd(CY(.29, .88, (DRUM.x, DRUM.y, .44), seg=16), 'lab_blue', bev=(.01, 1))
    for z in (.3, .6): bd(CY(.295, .03, (DRUM.x, DRUM.y, z), seg=16), 'lab_blue')
    bd(CY(.04, .03, (DRUM.x + .15, DRUM.y + .1, .89), seg=8), 'frame_dark')
    for (bx_, by_, mt) in ((-44.55, .55, 'hazard_y'), (-43.85, .65, 'labr_white')):
        eq(CY(.14, .3, (bx_, by_, .15), seg=12, r2=.16), mt, bev=(.006, 1)); eq(torus(.15, .006, at=(bx_, by_, .29), seg=12, seg2=3, axis='Z'), 'steel_grey')
    # Wandbord über Presse/Packtisch (Südwand) mit Flaschen, Dosen, Kanistern, Messbechern
    for (x0, x1) in ((-44.5, -40.8),):
        eq(BX(x0, x1, YSI + .02, YSI + .3, 1.98, 2.01), 'labr_ply', bev=(.004, 1))
        for x in (x0 + .25, (x0 + x1) / 2, x1 - .25): eq(bar((x, YSI + .02, 1.98), (x, YSI + .26, 1.98), .03, .12, nh=(0, 0, -1)), 'steel_grey')
        rr = random.Random(5); x = x0 + .12
        while x < x1 - .12:
            kind = rr.random()
            if kind < .3: eq(CY(.045, .2, (x, YSI + .16, 2.11), seg=10), rr.choice(('lab_azur', 'lab_flamingo', 'labr_white')), bev=(.004, 1)); eq(CY(.018, .03, (x, YSI + .16, 2.225), seg=8), 'frame_dark'); x += .12
            elif kind < .55: eq(B(.18, .12, .24, x + .05, YSI + .15, 2.01), rr.choice(('lab_azur', 'lab_kobalt', 'lab_fert')), bev=(.015, 2)); x += .25
            elif kind < .8: eq(CY(.05, .12, (x, YSI + .15, 2.07), seg=12), 'lab_tin', bev=(.003, 1)); eq(CY(.052, .02, (x, YSI + .15, 2.12), seg=12), 'lab_tin_band'); x += .13
            else: eq(B(.22, .16, .14, x + .06, YSI + .15, 2.01), 'cardboard', bev=(.006, 1)); x += .27
    # außen: Fässer, Palette, Müllsäcke an der Hintertür
    for i, (fx, fy, m) in enumerate(((-49.0, -3.6, 'lab_blue'), (-48.95, -3.0, 'labr_rust'))):
        yd(CY(.29, .88, (fx, fy, .44), seg=16), m, bev=(.01, 1)); yd(CY(.295, .03, (fx, fy, .3), seg=16), m); yd(CY(.295, .03, (fx, fy, .6), seg=16), m)
    pal = Kit('_pal')
    for i in range(5): pal(BX(-.6, .6, -.4 + i * .19, -.31 + i * .19, .1, .12), 'wood', bev=(.005, 1))
    for yy in (-.38, 0, .38): pal(BX(-.6, .6, yy - .05, yy + .05, 0, .1), 'wood_d', bev=(.005, 1))
    po = join(pal.o, '_paltmp'); po.data.transform(Matrix.Translation((XWO - .14, 2.6, .02)) @ Matrix.Rotation(PI / 2, 4, 'Z') @ Matrix.Rotation(-1.35, 4, 'X')); yd.o.append(po)
    for i, (bx_, by_) in enumerate(((-48.9, 1.0), (-49.1, .55), (-48.85, .2))):
        b_ = bmesh.new(); bmesh.ops.create_icosphere(b_, subdivisions=2, radius=.28); jitter(b_, .04, seed=i)
        for v in b_.verts: v.co.z = max(v.co.z, -.2) * .8
        yd(move(b_, (bx_, by_, .2)), 'rubber')
    # Labor 2.0: LED-Leisten (cyan) unter den Kabelpritschen, Abtropfgestell mit Glaswaren an der Nordwand
    for yy in (YNI - .2, YSI + .2): eq(BX(XWI + .35, XP0 - .25, yy - .012, yy + .012, 2.53, 2.55), 'labr_led_c')
    eq(BX(-42.42, -41.98, YNI - .02, YNI, 1.2, 1.75), 'labr_white', bev=(.006, 1))
    for i in range(3):
        for j in range(2):
            x, z = -42.35 + i * .15, 1.32 + j * .25; eq(rod((x, YNI - .02, z), (x, YNI - .12, z + .05), .005, 4), 'lab_steel_d')
            flask(eq, (x, YNI - .12, z + .16), .045, neck=.012, nl=.05, fill=.25, liq='lab_mist') if (i + j) % 2 else beaker(eq, (x, YNI - .12, z + .03), .03, .09, .2, 'lab_mist')
    o_eq = eq.done('lab.equip', lab)

    # ------------------------------------------------ Gang / Schleuse
    g = Kit('gang')
    # Spinde an der Nordwand
    for i in range(3):
        x0 = -38.45 + i * .5
        g(BX(x0, x0 + .48, YNI - .48, YNI - .02, .1, 1.9), 'labr_locker', bev=(.01, 1))
        g(BX(x0 + .03, x0 + .45, YNI - .485, YNI - .48, .15, 1.85), 'labr_locker')
        for k_ in range(4): g(BX(x0 + .12, x0 + .36, YNI - .487, YNI - .484, 1.6 + k_ * .04, 1.62 + k_ * .04), 'frame_dark')
        g(BX(x0 + .38, x0 + .41, YNI - .5, YNI - .485, .9, 1.05), 'steel_grey'); g(BX(x0 + .12, x0 + .3, YNI - .487, YNI - .484, 1.35, 1.43), 'labr_white')
    g(BX(-38.47, -36.97, YNI - .5, YNI - .02, 0, .1), 'frame_dark')
    g(BX(-38.47, -36.97, YNI - .5, YNI - .02, 1.9, 1.93), 'labr_locker')
    # Schutzanzüge, Vollmasken, Ablage, Gummistiefel, Handschuh-/Überschuh-Spender (Trennwand, Gangseite, nördlich der Öffnung)
    hazmat_corner(g)
    # Edelstahl-Waschbecken mit Seife und Papierspender (Trennwand Gangseite, südlich)
    SK = (XP1, -1.6, -.6)
    g(BX(SK[0], SK[0] + .55, SK[1], SK[2], .8, .9), 'lab_steel', bev=(.01, 2))
    g(BX(SK[0] + .07, SK[0] + .48, SK[1] + .07, SK[2] - .07, .78, .901), 'lab_steel_d')
    for (yy) in (SK[1] + .04, SK[2] - .04): g(BX(SK[0] + .45, SK[0] + .5, yy - .02, yy + .02, 0, .8), 'lab_steel_d')
    g(tube([(SK[0] + .05, -1.1, .95), (SK[0] + .05, -1.1, 1.2), (SK[0] + .25, -1.1, 1.22), (SK[0] + .27, -1.1, 1.12)], .015, 6), 'lab_steel')
    g(CY(.03, .06, (SK[0] + .05, -1.3, .93), seg=8), 'lab_steel_d'); g(B(.08, .06, .16, SK[0] + .05, -.75, 1.05), 'lab_zone_g', bev=(.008, 1))
    g(BX(SK[0], SK[0] + .14, -1.35, -.85, 1.4, 1.75), 'labr_white', bev=(.01, 1)); g(BX(SK[0] + .13, SK[0] + .141, -1.25, -.95, 1.38, 1.42), 'labr_white')
    g(BX(SK[0] + .002, SK[0] + .006, -1.5, -.7, 1.0, 1.35), 'labr_tile')
    MB = Vector((-37.9, -1.2))                                                                              # Mopp-Eimer
    g(CY(.18, .32, (MB.x, MB.y, .2), seg=12, r2=.2), 'hazard_y', bev=(.008, 1)); g(CY(.05, .04, (MB.x, MB.y, .02), seg=8), 'rubber')
    g(rod((MB.x, MB.y + .05, .3), (MB.x - .25, MB.y + .3, 1.55), .014, 6), 'labr_batten'); g(CY(.08, .18, (MB.x - .02, MB.y + .07, .38), seg=8, r2=.1), 'labr_white')
    # Regal Südwand mit Eimern, Handschuhkartons, Kanistern, gerollter Plane
    for x in (-38.55, -37.1):
        for yy in (YSI + .05, YSI + .5): g(BX(x - .025, x + .025, yy - .02, yy + .02, 0, 1.8), 'steel_grey', bev=(.004, 1))
    for z in (.15, .7, 1.25, 1.78): g(BX(-38.6, -37.05, YSI + .02, YSI + .53, z, z + .03), 'labr_ply', bev=(.004, 1))
    for i in range(3): g(B(.24, .12, .12, -38.4 + i * .26, YSI + .3, .73), ('labr_white', 'lab_blue', 'labr_white')[i], bev=(.006, 1))
    for i in range(2): g(CY(.13, .3, (-38.3 + i * .35, YSI + .28, .33), seg=12, r2=.14), ('labr_white', 'hazard_y')[i], bev=(.006, 1))
    g(CY(.12, 1.3, (-37.75, YSI + .3, 1.42), 'X', seg=10), 'labr_tarp_b', bev=(.01, 1))
    for i in range(3): g(B(.2, .13, .28, -38.4 + i * .24, YSI + .28, 1.28), ('lab_azur', 'lab_kobalt', 'lab_fert')[i], bev=(.02, 2))
    # Türzarge in der Hallenwand (Laibung: wird erst sichtbar, wenn hall2.glb dort geöffnet ist) + Schwelle
    # Stahlzarge innen in der Ziegel-Laibung von hall2.glb (Öffnung y 0,45…1,55, z 0…2,2) + Flansch auf der Gangseite
    for (y0, y1) in ((DY0 + .002, DY0 + .032), (DY1 - .032, DY1 - .002)):
        g(BX(XE - .02, HWI + .02, y0, y1, 0, DH - .002), 'lab_steel_d', bev=(.004, 1))
    g(BX(XE - .02, HWI + .02, DY0 + .002, DY1 - .002, DH - .032, DH - .002), 'lab_steel_d', bev=(.004, 1))
    for (y0, y1) in ((DY0 - .08, DY0 + .032), (DY1 - .032, DY1 + .08)):
        g(BX(XE - .045, XE - .02, y0, y1, 0, DH + .06), 'lab_steel_d', bev=(.004, 1))
    g(BX(XE - .045, XE - .02, DY0 - .08, DY1 + .08, DH - .032, DH + .06), 'lab_steel_d', bev=(.004, 1))
    g(BX(XE - .04, HWI, DY0, DY1, 0, .015), 'lab_plate', bev=(.004, 1))
    # Halle-2-Seite: Schleifspuren der Geheimtür am Boden (Bogen, Radius = Türbreite)
    arc = bmesh.new(); prev = None
    for i in range(19):
        phi = i * (PI / 2) / 18; c = HINGE.xy + Vector((math.sin(phi), math.cos(phi))) * (DOOR_W - .06)
        n_ = Vector((math.sin(phi), math.cos(phi))) * .025
        a_ = arc.verts.new((c.x - n_.x, c.y - n_.y, .0025)); b_ = arc.verts.new((c.x + n_.x, c.y + n_.y, .0025))
        if prev: arc.faces.new((prev[0], prev[1], b_, a_))
        prev = (a_, b_)
    g(arc, 'concrete_d')
    o_gang = g.done('lab.gang', lab)

    # ------------------------------------------------ Geheimtür (Teil door): Werkzeug-Lochwand im Stahlrahmen, Halle-2-Seite
    d = Kit('door'); XB, XF = -36.27, -36.17; Y0d, Y1d = HINGE.y, HINGE.y + DOOR_W; Z0d, Z1d = .02, DOOR_H
    d(BX(XB, XF, Y0d, Y1d, Z0d, Z1d), 'frame_dark', bev=(.01, 2))
    d(BX(XF - .002, XF + .004, Y0d + .06, Y1d - .06, Z0d + .3, Z1d - .06), 'pegboard')
    hb_ = bmesh.new()
    for yy in frange(Y0d + .1, Y1d - .1, .05):
        for zz in frange(Z0d + .36, Z1d - .1, .05):
            vs = [(XF + .0045, yy - .005, zz - .005), (XF + .0045, yy + .005, zz - .005), (XF + .0045, yy + .005, zz + .005), (XF + .0045, yy - .005, zz + .005)]
            hb_.faces.new([hb_.verts.new(v) for v in vs])
    d(hb_, 'frame_dark')
    d(BX(XF, XF + .25, Y0d + .06, Y1d - .06, Z0d + .26, Z0d + .3), 'steel_grey', bev=(.006, 1))            # Ablage unten
    for i, (yy, h_, m) in enumerate(((Y0d + .2, .16, 'lab_blue'), (Y0d + .42, .2, 'lab_zone_r'), (Y0d + .66, .14, 'hazard_y'), (Y1d - .35, .18, 'steel_grey'))):
        d(CY(.07, h_, (XF + .12, yy, Z0d + .3 + h_ / 2), seg=12), m, bev=(.006, 1))
    d(BX(XF, XF + .03, Y0d + .06, Y1d - .06, Z0d, Z0d + .26), 'frame_dark')
    def hook(yy, zz, L=.12):
        d(rod((XF, yy, zz), (XF + L, yy, zz + .03), .005, 4), 'steel_grey')
    for i in range(5):                                                                                       # Schraubenschlüssel
        yy = Y0d + .16 + i * .07; L = .18 + i * .035; hook(yy, 1.95)
        d(BX(XF + .03, XF + .045, yy - .012, yy + .012, 1.95 - L, 1.94), 'steel_grey', bev=(.004, 1))
        d(CY(.025, .015, (XF + .038, yy, 1.95 - L), 'X', seg=8), 'steel_grey')
    hook(Y0d + .62, 1.7); d(BX(XF + .03, XF + .06, Y0d + .6, Y0d + .64, 1.3, 1.69), 'wood', bev=(.006, 1))            # Hammer
    d(BX(XF + .02, XF + .08, Y0d + .54, Y0d + .7, 1.66, 1.72), 'steel_grey', bev=(.006, 1))
    hook(Y0d + .9, 1.9); sw = bmesh.new()                                                                    # Säge
    vs = [(XF + .03, Y0d + .82, 1.86), (XF + .03, Y0d + 1.18, 1.86), (XF + .03, Y0d + 1.18, 1.76), (XF + .03, Y0d + .82, 1.62)]
    sw.faces.new([sw.verts.new(v) for v in vs]); d(sw, 'steel_grey'); d(BX(XF + .025, XF + .055, Y0d + 1.12, Y0d + 1.28, 1.7, 1.9), 'lab_zone_r', bev=(.008, 1))
    hook(Y0d + 1.0, 1.4, .18)                                                                                # Kabeltrommel
    d(torus(.13, .035, at=(XF + .12, Y0d + 1.0, 1.25), seg=16, seg2=5, axis='X'), 'hazard_y')
    hook(Y0d + .4, 1.4, .2); d(dome(.13, at=(XF + .14, Y0d + .4, 1.22), seg=12, rings=4, h=.12), 'hazard_y')                # Helm
    d(CY(.15, .015, (XF + .14, Y0d + .4, 1.22), seg=12), 'hazard_y')
    d(BX(XF + .005, XF + .02, Y0d + .95, Y0d + 1.25, 2.0, 2.2), 'labr_white')
    t = text_bm('TOOLS', height=.08, font='impact'); R(t, PI / 2, 'Z'); d(move(t, (XF + .021, Y0d + 1.1, 2.1)), 'lab_ink')
    for (yy) in (Y0d + .02, Y1d - .02):
        for zz in (.2, 1.2, 2.2): d(CY(.012, .008, (XF + .004, yy, zz), 'X', seg=6), 'steel_grey')
    for zz in (.25, 1.15, 2.05): d(CY(.025, .12, (XF - .03, Y0d + .005, zz), seg=8), 'frame_dark')            # Bänder am Gelenk
    door = d.done('lab.door', lab, pivot=tuple(HINGE), part='door', axis='z', open=-1.5, hinge='left', need='z_lab', w=DOOR_W, h=DOOR_H)
    col(door, XF + .25 - XB, DOOR_W, DOOR_H, ((XB + XF + .25) / 2, (Y0d + Y1d) / 2, DOOR_H / 2))

    # ------------------------------------------------ Labor 2.0: Anbau West (Teil wing, erscheint mit z_lab2)
    wg = Kit('wing'); CW = []                                                   # CW: Kollision des Anbaus (an lab.wing)
    def cw(x0, x1, y0, y1, z0, z1): CW.append((min(x0, x1), max(x0, x1), min(y0, y1), max(y0, y1), z0, z1))
    rw = random.Random(23)
    XE0 = XW_O - .22                                                            # Traufe West
    # Außenwände Betonstein (unten) + Trapezblech bis unter das Pultdach
    walls = [((XW_O, XW_I, YSO, YNO), (-1, 0)), ((XW_O, XWO, YNI, YNO), (0, 1)), ((XW_O, XWO, YSO, YSI), (0, -1))]
    for (x0, x1, y0, y1), nrm in walls:
        wg(BX(x0, x1, y0, y1, 0, ZB2), 'labr_block', bev=(.012, 1))
        wg(BX(x0 - (.02 if nrm[0] < 0 else 0), x1, y0 - (.02 if nrm[1] < 0 else 0), y1 + (.02 if nrm[1] > 0 else 0), 0, .3), 'labr_socle')
        wg(BX(x0 - (.04 if nrm[0] < 0 else 0), x1, y0 - (.04 if nrm[1] < 0 else 0), y1 + (.04 if nrm[1] > 0 else 0), ZB2, ZB2 + .06), 'labr_coping', bev=(.008, 1))
    for (y0, y1, sg) in ((YNI, YNO, 1), (YSO, YSI, -1)):                        # Blechgiebel Nord/Süd (Oberkante = Dach)
        wg(prism([(XW_O, ZB2 + .06), (XWO, ZB2 + .06), (XWO, wz(XWO) - .06), (XW_O, wz(XW_O) - .06)], y1 - y0, y0), 'labr_tin')
        yo = y1 if sg > 0 else y0
        x = XW_O + .1
        while x < XWO - .05:
            wg(BX(x - .03, x + .03, yo - (.025 if sg < 0 else 0), yo + (.025 if sg > 0 else 0), ZB2 + .06, wz(x) - .08), 'labr_tin'); x += .22
    wg(BX(XW_O, XW_I, YSO, YNO, ZB2 + .06, wz(XW_O) - .06), 'labr_tin')
    y = YSO + .1
    while y < YNO - .05: wg(BX(XW_O - .025, XW_O, y - .03, y + .03, ZB2 + .06, wz(XW_O) - .08), 'labr_tin'); y += .22
    # Fugen (nur Außenflächen): Lagerfugen + versetzte Stoßfugen
    def joints(o, u, n, L, zs=.2, bl=.4):
        o, u, n = Vector(o), Vector(u).normalized(), Vector(n); zc = 0
        z = zs
        while z < ZB2 - .05:
            wg(grid(o + n * .002 + Vector((0, 0, z)), u * L, (0, 0, .012), 1, 1, tuple(n)), 'labr_block_d'); z += zs
        for i in range(int(ZB2 / zs)):
            a = (bl / 2 if i % 2 else 0) + .05
            while a < L - .05:
                wg(grid(o + n * .002 + u * a + Vector((0, 0, i * zs + .3 if i == 0 else i * zs)), u * .012, (0, 0, zs if i else zs - .3), 1, 1, tuple(n)), 'labr_block_d'); a += bl
    joints((XW_O, YSO, 0), (0, 1, 0), (-1, 0, 0), YNO - YSO)
    joints((XW_O, YNO, 0), (1, 0, 0), (0, 1, 0), XWO - XW_O)
    joints((XW_O, YSO, 0), (1, 0, 0), (0, -1, 0), XWO - XW_O)
    for _ in range(26):                                                         # einzelne hellere/dunklere Steine, Wasserflecken
        side = rw.choice((0, 1, 2)); z = rw.randrange(2, 10) * .2 + .01
        if side == 0: yy = rw.uniform(YSO + .2, YNO - .6); wg(BX(XW_O - .006, XW_O, yy, yy + .39, z, z + .19), rw.choice(('labr_block_d', 'concrete_d')))
        else:
            xx = rw.uniform(XW_O + .2, XWO - .6); yo = YNO if side == 1 else YSO; s_ = 1 if side == 1 else -1
            wg(BX(xx, xx + .39, yo - (.006 if s_ < 0 else 0), yo + (.006 if s_ > 0 else 0), z, z + .19), rw.choice(('labr_block_d', 'concrete_d')))
    wg(BX(XW_O - .06, XWO, YSO - .06, YNO + .06, -.03, .05), 'concrete_d', bev=(.02, 1))       # Fundament
    # Pultdach (Trapezblech) unter der alten Traufe, Wasserblech am Altbau, Rinne + Fallrohr West
    rf = [Vector((XE0, YSO - .12, wz(XE0))), Vector((XWO + .02, YSO - .12, wz(XWO))), Vector((XWO + .02, YNO + .12, wz(XWO))), Vector((XE0, YNO + .12, wz(XE0)))]
    wg(loft([rf, [p - Vector((0, 0, .04)) for p in rf]], True, True), 'labr_tin')
    y = YSO - .08
    while y < YNO + .1:
        wg(bar(Vector((XE0, y, wz(XE0) + .015)), Vector((XWO, y, wz(XWO) + .015)), .05, .03, nh=(0, 0, 1)), 'labr_tin'); y += .25
    wg(BX(XWO - .12, XWO + .02, YSO - .12, YNO + .12, wz(XWO), wz(XWO) + .05), 'labr_coping')   # Anschlussblech
    for i in range(6): wg(BX(XWO - .08, XWO, YSO + .1 + i * 1.45, YSO + .14 + i * 1.45, wz(XWO) + .05, wz(XWO) + .09), 'steel_grey')
    GX = XE0 - .07
    wg(loft([[Vector((GX + math.cos(a) * .07, yy, wz(XE0) - .08 + math.sin(a) * .07)) for a in [PI + i * PI / 6 for i in range(7)]] for yy in (YSO - .14, YNO + .14)], False, False), 'steel_grey')
    for yy in (YSO - .14, YNO + .14): wg(BX(GX - .07, GX + .07, yy - .004, yy + .004, wz(XE0) - .15, wz(XE0) - .08), 'steel_grey')
    DPy = YNO - .35
    wg(tube([(GX, DPy, wz(XE0) - .14), (GX + .02, DPy, wz(XE0) - .4), (XW_O - .08, DPy, 2.0), (XW_O - .08, DPy, .2), (XW_O - .3, DPy, .04)], .045, 8), 'steel_grey')
    for z in (.7, 1.5): wg(BX(XW_O - .14, XW_O, DPy - .05, DPy + .05, z, z + .04), 'frame_dark')
    for i in range(3):                                                          # Kalk-/Rostspuren unter der Rinne
        yy = rw.uniform(YSO + .5, YNO - 1.2); wg(grid((XW_O - .003, yy, ZB2 - rw.uniform(.6, 1.2)), (0, rw.uniform(.08, .2), 0), (0, 0, rw.uniform(.5, 1.0)), 1, 1, (-1, 0, 0)), 'labr_block_d')
    # Lüfterhaube + Abluftrohr (Extraktor) auf dem Dach
    FX, FY = -51.6, 1.9
    wg(BX(FX - .3, FX + .3, FY - .3, FY + .3, wz(FX) - .02, wz(FX) + .1), 'labr_coping', bev=(.01, 1))
    wg(CY(.2, .22, (FX, FY, wz(FX) + .21), seg=16), 'steel_grey'); wg(move(dome(.26, seg=16, rings=4, h=.16), (FX, FY, wz(FX) + .34)), 'steel_grey')
    for i in range(12): a = i * PI / 6; wg(B(.01, .05, .2, FX + math.cos(a) * .21, FY + math.sin(a) * .21, wz(FX) + .12, rz=a), 'frame_dark')
    SX, SY = -54.23, .2                                                          # über dem Abluftarm des Extraktors
    SL = wz(SX) + .55 - CEIL2 + .1; wg(CY(.07, SL, (SX, SY, CEIL2 - .1 + SL / 2), seg=12), 'lab_duct'); wg(CY(.11, .03, (SX, SY, wz(SX) - .01), seg=12), 'labr_coping')
    wg(move(dome(.14, seg=12, rings=3, h=.07), (SX, SY, wz(SX) + .6)), 'steel_grey')
    for a in (0, PI / 2, PI, 3 * PI / 2): wg(rod((SX + math.cos(a) * .065, SY + math.sin(a) * .065, wz(SX) + .52), (SX + math.cos(a) * .12, SY + math.sin(a) * .12, wz(SX) + .6), .006, 4), 'steel_grey')
    # außen: Lüftungsgitter, Zählerkasten, Schlauchtrommel, Mülltonne, Gras
    wg(BX(XW_O - .03, XW_O, -1.6, -1.2, 2.0, 2.18), 'frame_dark', bev=(.004, 1))
    for i in range(5): wg(BX(XW_O - .045, XW_O - .03, -1.58, -1.22, 2.02 + i * .032, 2.035 + i * .032), 'steel_grey')
    wg(BX(XW_O - .18, XW_O, 1.0, 1.42, 1.1, 1.62), 'labr_locker', bev=(.01, 1)); wg(BX(XW_O - .185, XW_O - .17, 1.05, 1.37, 1.15, 1.57), 'steel_grey')
    wg(rod((XW_O - .09, 1.2, 1.1), (XW_O - .09, 1.2, .3), .012, 6), 'rubber'); wg(rod((XW_O - .09, 1.2, .3), (XW_O - .09, 1.2, .02), .012, 6), 'rubber')
    wg(CY(.2, .12, (XW_O - .1, 2.4, .9), 'X', seg=16), 'labr_rust'); wg(CY(.14, .1, (XW_O - .11, 2.4, .9), 'X', seg=16), 'lab_blue')
    for i in range(5): wg(torus(.15 - i * .005, .012, at=(XW_O - .1, 2.4, .9), seg=14, seg2=4, axis='X'), 'lab_zone_g')
    WB = Vector((XW_O - .5, -3.2))
    wg(BX(WB.x - .3, WB.x + .3, WB.y - .28, WB.y + .28, 0, 1.0), 'labr_locker', bev=(.03, 2)); wg(BX(WB.x - .33, WB.x + .33, WB.y - .31, WB.y + .31, 1.0, 1.06), 'frame_dark', bev=(.02, 1))
    for sy in (-1, 1): wg(CY(.08, .05, (WB.x - .2, WB.y + sy * .2, .08), 'Y', seg=10), 'rubber')
    cw(WB.x - .33, WB.x + .33, WB.y - .31, WB.y + .31, 0, 1.06)
    tufts(wg, [(XW_O - .15, yy) for yy in frange(YSO, YNO, .8)] + [(xx, YNO + .15) for xx in frange(XW_O, XWO, 1.0)] + [(xx, YSO - .15) for xx in frange(XW_O, XWO, 1.1)], 9)
    # ---- innen: Boden, Hohlkehle, Folie, Decke
    wg(grid((XW_I, YSI, .006), (XWO - XW_I, 0, 0), (0, YNI - YSI, 0), 12, 16, (0, 0, 1)), 'labr_floor2')
    wg(BX(XW_I, XWO, YSI, YNI, -.02, .004), 'labr_floor2')
    for i in range(16):
        wg(move(disc(rw.uniform(.08, .3), 0, 10, wob=.3, seed=40 + i), (rw.uniform(XW_I + .3, XWO - .3), rw.uniform(YSI + .3, YNI - .3), .0068 + i * .0001)), 'labr_floor_d')
    wg(BX(XWO - .02, XWI + .02, DX0, DX1, .004, .014), 'lab_steel_d', bev=(.004, 1))                        # Schwelle im Durchbruch
    for i in range(9): wg(BX(XWO + .01 + i * .028, XWO + .02 + i * .028, DX0 + .05, DX1 - .05, .014, .017), 'lab_ink')
    for (x0, x1, y0, y1) in ((XW_I, XWO, YNI - .1, YNI), (XW_I, XWO, YSI, YSI + .1), (XW_I, XW_I + .1, YSI, YNI)):
        wg(BX(x0, x1, y0, y1, .006, .1), 'labr_floor_d', bev=(.02, 1))
    foilwall((XW_I + .01, YSI + .01, .1), (0, YNI - YSI - .02, 0), (1, 0, 0), 10, K=wg, ceil=CEIL2, mat='labr_liner', mat_d='frame_dark')
    foilwall((XW_I, YNI - .01, .1), (XWO - XW_I, 0, 0), (0, -1, 0), 8, K=wg, ceil=CEIL2, mat='labr_liner', mat_d='frame_dark')
    foilwall((XW_I, YSI + .01, .1), (XWO - XW_I, 0, 0), (0, 1, 0), 8, K=wg, ceil=CEIL2, mat='labr_liner', mat_d='frame_dark')
    wg(grid((XW_I, YSI, CEIL2), (XWO - XW_I, 0, 0), (0, YNI - YSI, 0), 6, 8, (0, 0, -1)), 'labr_ceil_d')
    wg(BX(XW_I, XWO, YSI, YNI, CEIL2, CEIL2 + .06), 'labr_ceil_d')
    x = XW_I + .5
    while x < XWO - .3: wg(BX(x - .035, x + .035, YSI, YNI, CEIL2 - .12, CEIL2), 'labr_batten', bev=(.005, 1)); x += 1.2
    # Stahlrahmen um den Durchbruch (beide Seiten)
    for (xa, xb) in ((XWO - .06, XWO), (XWI, XWI + .05)):
        for yy in (DX0 - .09, DX1): wg(BX(xa, xb, yy, yy + .09, 0, DOPH + .09), 'frame_dark', bev=(.006, 1))
        wg(BX(xa, xb, DX0 - .09, DX1 + .09, DOPH, DOPH + .12), 'frame_dark', bev=(.006, 1))
        for yy in (DX0 - .045, DX1 + .045):
            for z in (.3, 1.1, 1.9): wg(CY(.01, .008, (xa - .002 if xa < XWO else xb + .002, yy, z), 'X', seg=6), 'steel_grey')
    for yy in (DX0, DX1 - .01): wg(BX(XWO, XWI, yy, yy + .01, 0, DOPH), 'lab_steel_d')                   # Laibung (Stahlblech)
    wg(BX(XWO, XWI, DX0, DX1, DOPH - .01, DOPH), 'lab_steel_d')
    for i in range(6):                                                          # Warnstreifen am Rahmen (Anbauseite)
        wg(plate([(0, 0), (.09, 0), (.09, .06), (0, .06)], (XWO - .062, DX0 - .09, .2 + i * .12), (0, 1, 0), (0, 0, 1), (-1, 0, 0), .001), 'hazard_y' if i % 2 else 'hazard_k')
    # LED-Leisten: cyan Nord/Süd, magenta West; Kabelpritsche mit Kabeln
    for yy in (YNI - .03, YSI + .03): wg(BX(XW_I + .2, XWO - .2, yy - .012, yy + .012, CEIL2 - .05, CEIL2 - .03), 'labr_led_c')
    wg(BX(XW_I + .02, XW_I + .045, YSI + .3, YNI - .3, CEIL2 - .05, CEIL2 - .03), 'labr_led_m')
    wg(BX(XW_I + .3, XWO, -1.0, -.8, CEIL2 - .2, CEIL2 - .18), 'steel_grey')
    for yy in (-.98, -.82): wg(BX(XW_I + .3, XWO, yy - .005, yy + .005, CEIL2 - .2, CEIL2 - .15), 'steel_grey')
    for i, m in enumerate(('frame_dark', 'lab_zone_r', 'lab_blue', 'frame_dark')):
        wg(rod((XW_I + .3, -.95 + i * .035, CEIL2 - .17), (XWO, -.95 + i * .035, CEIL2 - .17), .011, 6), m)
    for x in frange(XW_I + .6, XWO - .2, 1.4): wg(rod((x, -.9, CEIL2 - .18), (x, -.9, CEIL2), .008, 4), 'steel_grey')
    # Leuchten (Marken light_lab2_*)
    def tube_lamp(c, L, axis='x', mat='labr_tube'):
        c = Vector(c); hx, hy = (L / 2, .07) if axis == 'x' else (.07, L / 2)
        wg(BX(c.x - hx, c.x + hx, c.y - hy, c.y + hy, c.z + .03, c.z + .09), 'labr_white', bev=(.01, 1))
        wg(BX(c.x - hx + .03, c.x + hx - .03, c.y - hy + .02, c.y + hy - .02, c.z + .01, c.z + .03), mat)
        for s in (-1, 1):
            p = c + (Vector((s * (L / 2 - .15), 0, 0)) if axis == 'x' else Vector((0, s * (L / 2 - .15), 0)))
            wg(rod(p + Vector((0, 0, .09)), Vector((p.x, p.y, CEIL2)), .004, 4), 'steel_grey')
    tube_lamp((-51.0, .2, 2.28), 1.25); tube_lamp((-50.4, -2.9, 2.4), 1.0, 'y')
    for (lx, ly, lz) in ((-52.8, 3.0, 2.3),):                                   # Grow-LED über der Pilzkammer
        wg(BX(lx - .5, lx + .5, ly - .1, ly + .1, lz + .04, lz + .07), 'frame_dark', bev=(.006, 1))
        for i in range(8): wg(BX(lx - .45 + i * .12, lx - .39 + i * .12, ly - .06, ly + .06, lz + .02, lz + .04), 'labr_led_m')
        for s in (-1, 1): wg(rod((lx + s * .4, ly, lz + .07), (lx + s * .4, ly, CEIL2), .003, 4), 'steel_grey')
    LC = Vector((-53.55, .4, 2.36))                                              # Käfiglampe (bernstein) über dem Extraktor, an der Wand
    wg(BX(XW_I + .01, XW_I + .05, LC.y - .08, LC.y + .08, LC.z - .05, LC.z + .12), 'frame_dark')
    wg(rod((XW_I + .04, LC.y, LC.z + .04), (LC.x - .06, LC.y, LC.z + .04), .012, 6), 'frame_dark')
    wg(CY(.06, .1, (LC.x, LC.y, LC.z - .02), seg=10), 'labr_tube')
    for i in range(6): a = i * PI / 3; wg(rod((LC.x + math.cos(a) * .07, LC.y + math.sin(a) * .07, LC.z - .06), (LC.x + math.cos(a) * .07, LC.y + math.sin(a) * .07, LC.z + .09), .004, 4), 'frame_dark')
    wg(torus(.07, .005, at=(LC.x, LC.y, LC.z - .06), seg=10, seg2=3, axis='Z'), 'frame_dark'); wg(torus(.07, .005, at=(LC.x, LC.y, LC.z + .09), seg=10, seg2=3, axis='Z'), 'frame_dark')
    wg(CY(.075, .03, (SX, SY, CEIL2 - .03), seg=12), 'steel_grey')                                       # Deckenkragen Abluft
    # Arbeitsinsel (Edelstahl, Kollision) mit Glaswaren, Waage, Notizen, Ernteschale
    IX, IY, IW, ID, IT = -51.0, .2, .8, .4, .92
    kt = Kit('_isl'); table(kt, IW, ID, IT); io = join(kt.o, '_isltmp'); io.data.transform(Matrix.Translation((IX, IY, 0)) @ Matrix.Rotation(PI / 2, 4, 'Z')); wg.o.append(io)
    cw(IX - ID, IX + ID, IY - IW, IY + IW, 0, IT + .03)
    T_ = IT + .03
    for i, (dx, dy) in enumerate(((-.2, -.55), (-.05, -.45), (.15, -.58))):
        flask(wg, (IX + dx, IY + dy, T_ + .055 - i * .008), .055 - i * .008, fill=.4, liq=('lab_neon', 'lab_wax', 'lab_mist')[i])
    for i, (dx, dy) in enumerate(((.22, -.3), (.25, -.15))): beaker(wg, (IX + dx, IY + dy, T_), .035, .09, .5, ('lab_syrup', 'lab_neon')[i])
    wg(BX(IX - .15, IX + .15, IY + .05, IY + .3, T_, T_ + .04), 'frame_dark', bev=(.006, 1)); wg(BX(IX - .12, IX + .12, IY + .08, IY + .27, T_ + .04, T_ + .046), 'lab_steel')
    wg(BX(IX - .14, IX - .02, IY + .051, IY + .06, T_ + .01, T_ + .03), 'lab_zone_g')                    # Waagen-Display
    wg(BX(IX + .05, IX + .3, IY + .45, IY + .62, T_, T_ + .012), 'labr_white'); wg(BX(IX + .07, IX + .28, IY + .47, IY + .6, T_ + .012, T_ + .013), 'lab_label')
    for i in range(5): wg(BX(IX + .09, IX + .09 + rw.uniform(.08, .17), IY + .49 + i * .022, IY + .495 + i * .022, T_ + .013, T_ + .0135), 'lab_ink')
    wg(rod((IX + .02, IY + .5, T_ + .006), (IX + .02, IY + .64, T_ + .006), .005, 6), 'lab_blue')
    trb = BX(IX - .3, IX - .02, IY + .4, IY + .7, T_, T_ + .03); recess(trb, (0, 0, 1), .01, .02); wg(trb, 'lab_blue', bev=(.004, 1))
    for (dx, dy) in ((-.25, .47), (-.17, .55), (-.08, .48), (-.22, .63), (-.1, .64)): mush(wg, (IX + dx, IY + dy, T_ + .012), rw.uniform(.04, .06), rw.uniform(.02, .03), (rw.uniform(-.01, .01), rw.uniform(-.01, .01)), rw, seg=8)
    for i in range(3): wg(CY(.06, .14, (IX - .25 + i * .2, IY - .1, .32), seg=12), ('lab_mist', 'lab_syrup', 'lab_cap_v')[i], bev=(.006, 1))   # Kanister unten
    # Sicherheitsschrank (gelb) an der Westwand
    SC0, SC1 = -2.62, -1.62
    wg(BX(XW_I, XW_I + .5, SC0, SC1, 0, 1.15), 'labr_cabinet', bev=(.012, 1))
    wg(BX(XW_I + .5, XW_I + .506, SC0 + .02, (SC0 + SC1) / 2 - .005, .05, 1.1), 'labr_cabinet'); wg(BX(XW_I + .5, XW_I + .506, (SC0 + SC1) / 2 + .005, SC1 - .02, .05, 1.1), 'labr_cabinet')
    for s in (-1, 1): wg(BX(XW_I + .506, XW_I + .53, (SC0 + SC1) / 2 + s * .04 - .01, (SC0 + SC1) / 2 + s * .04 + .01, .5, .8), 'frame_dark')
    t = text_bm('FLAMMABLE', height=.07, width=.6, font='impact'); R(t, PI / 2, 'X'); R(t, -PI / 2, 'Z'); wg(move(t, (XW_I + .507, (SC0 + SC1) / 2, .95)), 'hazard_k')
    wg(BX(XW_I + .507, XW_I + .509, SC0 + .1, SC0 + .34, .55, .79), 'lab_zone_r'); wg(BX(XW_I + .507, XW_I + .509, SC1 - .34, SC1 - .1, .55, .79), 'lab_zone_r')
    cw(XW_I, XW_I + .53, SC0, SC1, 0, 1.15)
    # Pinnwand + Abfalltonne (gelb) Westwand Nord, Notdusche/Augendusche am Altbau, Feuerlöscher
    wg(BX(XW_I + .01, XW_I + .04, 1.65, 2.65, 1.2, 1.85), 'labr_cork', bev=(.006, 1))
    for i in range(7):
        yy, zz = rw.uniform(1.72, 2.45), rw.uniform(1.27, 1.7); wg(BX(XW_I + .04, XW_I + .042, yy, yy + .14, zz, zz + .1), rw.choice(('labr_white', 'lab_label', 'sign_y')))
        wg(CY(.006, .008, (XW_I + .046, yy + .07, zz + .09), 'X', seg=6), rw.choice(('lab_zone_r', 'lab_blue', 'lab_zone_g')))
    for i in range(3): wg(rod((XW_I + .043, 1.75 + i * .25, 1.3 + i * .1), (XW_I + .043, 1.95 + i * .2, 1.6 - i * .05), .0015, 3), 'lab_zone_r')
    BN = Vector((-53.95, 2.2))
    wg(CY(.22, .7, (BN.x, BN.y, .35), seg=14, r2=.2), 'labr_locker', bev=(.01, 1)); wg(CY(.24, .06, (BN.x, BN.y, .73), seg=14), 'hazard_y', bev=(.01, 1))
    hazard_diamond(wg, .14, BN.x, BN.y - .214, .45, 'hazard_y', 'drop')
    cw(BN.x - .24, BN.x + .24, BN.y - .24, BN.y + .24, 0, .76)
    EW = Vector((XWO - .02, -.9))
    wg(BX(EW.x - .06, EW.x, EW.y - .2, EW.y + .2, 1.1, 1.6), 'lab_zone_g', bev=(.008, 1))
    for s in (-1, 1): wg(CY(.04, .06, (EW.x - .1, EW.y + s * .08, 1.12), seg=10), 'lab_zone_g'); wg(CY(.025, .02, (EW.x - .1, EW.y + s * .08, 1.18), seg=10), 'paint_w')
    wg(rod((EW.x - .03, EW.y, 1.1), (EW.x - .03, EW.y, .02), .015, 6), 'steel_grey')
    t = text_bm('EYE WASH', height=.045, width=.32, font='impact'); R(t, PI / 2, 'X'); R(t, PI / 2, 'Z'); wg(move(t, (EW.x - .061, EW.y, 1.45)), 'paint_w')
    FE = Vector((XWO - .1, -1.4))
    wg(CY(.07, .48, (FE.x, FE.y, .27), seg=12), 'lab_zone_r', bev=(.01, 1)); wg(CY(.025, .08, (FE.x, FE.y, .55), seg=8), 'frame_dark')
    wg(rod((FE.x, FE.y, .58), (FE.x - .1, FE.y + .06, .42), .01, 6), 'rubber'); wg(BX(FE.x + .06, FE.x + .1, FE.y - .06, FE.y + .06, .35, .75), 'frame_dark')
    # Bodenmarkierung um Stationen und Regale im Anbau
    for name, at, rz, pr in SPOTS:
        if at[0] < XWO and not pr.get('wall'): floor_tape(wg, name, at, rz, pr)
    for (x0, x1) in ((XWO - .9, XWO - .1),):                                    # Laufweg-Pfeile am Durchbruch
        for i in range(2):
            wg(plate([(0, -.08), (.18, -.08), (.18, -.15), (.32, 0), (.18, .15), (.18, .08), (0, .08)], (x0 - i * .5, (DX0 + DX1) / 2, .0066), (-1, 0, 0), (0, 1, 0), (0, 0, 1), 0), 'hazard_y')
    o_wing = wg.done('lab.wing', lab, part='wing', show_if='z_lab2')
    for c_ in CW + [(XW_O, XW_I, YSO, YNO, 0, 2.9), (XW_O, XWO, YNI, YNO, 0, 2.9), (XW_O, XWO, YSO, YSI, 0, 2.9), (XW_O, XWO, YSO, YNO, CEIL2, CEIL2 + .1)]:
        colx(o_wing, *c_)
    CW += [(XW_O, XW_I, YSO, YNO, 0, 2.9), (XW_O, XWO, YNI, YNO, 0, 2.9), (XW_O, XWO, YSO, YSI, 0, 2.9)]
    o_bd = BD.done('lab.backdoor', lab, part='backdoor', hide_if='z_lab2')
    o_yd = yd.done('lab.yard', lab, part='yard', hide_if='z_lab2')                # Gerümpel außen West (nur ohne Anbau; bake_gi blendet es aus)

    # ------------------------------------------------ Kollision
    C = []
    def cx(x0, x1, y0, y1, z0, z1): C.append((min(x0, x1), max(x0, x1), min(y0, y1), max(y0, y1), z0, z1))
    cx(XWO, XE, YNI, YNO, 0, 3.3); cx(XWO, XE, YSO, YSI, 0, 3.3); cx(XWO, XWI, YSI, DX0, 0, 3.1); cx(XWO, XWI, DX1, YNI, 0, 3.1); cx(XWO, XWI, DX0, DX1, DOPH, 3.1)
    cx(XP0, XP1, YSI, DY0, 0, CEIL); cx(XP0, XP1, DY1, YNI, 0, CEIL); cx(XP0, XP1, DY0, DY1, DH, CEIL)
    cx(XWO, XE, YSO, YNO, CEIL, CEIL + .1)
    cx(HX0, HX1, HY0, HY1, HZ0, CEIL)
    cx(-38.47, -36.97, YNI - .5, YNI, 0, 1.93)                                 # Spinde
    cx(XP1, XP1 + .42, 2.1, 3.45, .0, 2.55)                                    # Anzüge, Stiefel, Ablage
    cx(XP1, XP1 + .15, 1.69, 2.04, .78, 1.41)                                  # Handschuh-/Überschuh-Spender
    cx(SK[0], SK[0] + .55, SK[1], SK[2], 0, .9)                                # Waschbecken
    cx(-38.6, -37.05, YSI, YSI + .55, 0, 1.81)                                 # Regal
    cx(XE - .045, HWI + .02, DY0, DY0 + .032, 0, DH); cx(XE - .045, HWI + .02, DY1 - .032, DY1, 0, DH); cx(XE - .045, HWI + .02, DY0, DY1, DH - .032, 2.6)
    cx(EXT.x - .08, EXT.x + .08, EXT.y - .08, EXT.y + .08, 0, .9)
    cx(XP0 - .2, XP0, 2.3, 3.2, 1.2, 2.0)
    cx(-44.9, -44.0, YNO, YNO + .38, 1.55, 2.15)                               # Klimagerät außen
    for c_ in C: colx(lab, *c_)
    CB = [(XWO, XWI, DX0, DX1, 0, DOPH), (XWO - .16, XWO, DX0 - .1, DX1 + .1, 0, DOPH),                  # Teil backdoor: Wandstück, Gitter, Fass
          (DRUM.x - .29, DRUM.x + .29, DRUM.y - .29, DRUM.y + .29, 0, .9)]
    for c_ in CB: colx(o_bd, *c_)
    for c_ in [(-49.29, -48.66, -3.89, -2.71, 0, .9), (XWO - .3, XWO - .16, 2.0, 3.2, 0, 1.2)]: colx(o_yd, *c_)   # Teil yard: Fässer, Palette
    # ------------------------------------------------ Marken
    for name, at, rz, pr in SPOTS: mark(name, at, lab, rz, **pr)
    mark('spot_lab_door', (XF + .02, HINGE.y + DOOR_W / 2, 0), lab, PI / 2, w=DOOR_W, h=DOOR_H, hinge=json.dumps(list(HINGE)), open=-1.5,
         opening=json.dumps([HWI, XE, DY0, DY1, 0, DH]))
    # Türschalter der Geheimtür (p_labswitch aus labkit.glb, Ursprung an der Wand, Bedienseite −y): Halle (Innenfläche) und Gang (Außenfläche
    # der Hallenwand), je auf der Schlossseite 0,42 m neben der Öffnung. lab.js nimmt diese Marken; fehlen sie (lab.glb älter), rechnet es
    # dieselben Plätze aus dem Prop opening von spot_lab_door.
    for name, xw, rz in (('spot_lab_switch_h', HWI + .003, PI / 2), ('spot_lab_switch_g', XE - .003, -PI / 2)):
        mark(name, (xw, DY1 + .42, 1.0), lab, rz, kind='labswitch')
    def b2t(v): return [round(v[0], 3), round(v[2], 3), round(-v[1], 3)]
    for name, at, colr_, power, lp in LIGHTS: mark(name, at, lab, 0.0, color=colr_, power=power, kind='point', **lp)
    mark('spot_lab_idle', (-44.5, 1.35, 0), lab, -PI / 2)                       # Laborant wartet hier (staff.js)
    for name, (x, y), links, st in NAV:
        pr = dict(links=json.dumps(links), zone='z_lab2' if name in NAV2 else 'z_lab')
        if st: pr['station'] = st
        mark(name, (x, y, 0), lab, 0.0, **pr)
    return lab, [o_ext, o_shell, o_eq, o_gang, door, o_wing, o_bd, o_yd], C + CW

# ================================================================ Prüfung (nav-Kanten gegen col und Stationsflächen, Marken)
def footprints():
    """Stationsflächen (Weltkoordinaten, achsparallel) aus den Plätzen."""
    out = []
    for name, at, rz, pr in SPOTS:
        w, d_ = pr['w'], pr['d']; c, s = abs(math.cos(rz)), abs(math.sin(rz)); hx, hy = (w * c + d_ * s) / 2, (w * s + d_ * c) / 2
        out.append((name, at[0] - hx, at[0] + hx, at[1] - hy, at[1] + hy))
    return out

def check(lab, C):
    bad = []
    names = {re.sub(r'\.\d\d\d$', '', o.name) for o in _desc(lab)}
    req = ['spot_lab_door', 'spot_growbox_1', 'spot_growbox_2', 'spot_dryrack', 'spot_reactor', 'spot_press', 'spot_packtable', 'spot_stash',
           'spot_lab_rack_1', 'spot_lab_rack_2', 'lab.door', 'lab.wing', 'lab.backdoor', 'lab.yard', 'spot_lab_idle', 'spot_lab_switch_h', 'spot_lab_switch_g'] + [n for n, *_ in SPOTS] + [n for n, *_ in NAV] + [n for n, *_ in LIGHTS]
    bad += [f'fehlt {n}' for n in req if n not in names]
    bad += [b for b in check_cols([lab])]
    FP = footprints()
    WALL = {n for n, at, rz, pr in SPOTS if pr.get('wall')}                 # Wandgeräte (hoch montiert): nicht am Boden prüfen
    for n, at, rz, pr in SPOTS:
        if n in WALL and not (XWI < at[0] < XWI + .4 and at[2] > 1.9): bad.append(f'{n}: Wandgerät nicht an der Westwand/zu tief')
    FP = [f for f in FP if f[0] not in WALL]
    for i, a in enumerate(FP):                                              # Stationen überlappen sich nicht und liegen im Raum (alt oder Anbau)
        x0r, x1r = (XW_I, XWO) if a[2] < XWO else (XWI, XP0)
        if a[1] < x0r - .01 or a[2] > x1r + .01 or a[3] < YSI - .01 or a[4] > YNI + .01: bad.append(f'{a[0]} ragt aus dem Raum')
        for b in FP[i + 1:]:
            if a[1] < b[2] - .01 and b[1] < a[2] - .01 and a[3] < b[4] - .01 and b[3] < a[4] - .01: bad.append(f'{a[0]} überlappt {b[0]}')
    P = {n: Vector((x, y)) for n, (x, y), *_ in NAV}; P['nav_h2_4'] = Vector((-34.6, 1.5))
    def blocked(p, r):
        for (x0, x1, y0, y1, z0, z1) in C:
            if z1 > .2 and z0 < 1.7 and x0 - r < p.x < x1 + r and y0 - r < p.y < y1 + r: return 'col'
        for (nm, x0, x1, y0, y1) in FP:
            if x0 - r < p.x < x1 + r and y0 - r < p.y < y1 + r: return nm
        return None
    for n, (x, y), links, st in NAV:
        for l in links:
            if l != 'nav_h2_4' and n not in dict((a, c) for a, b, c, d in NAV)[l]: bad.append(f'Link einseitig {n} → {l}')
            if (n in NAV2) != (l in NAV2) and {n, l} != {'nav_lab_13', 'nav_lab_9'} and {n, l} != {'nav_lab_13', 'nav_lab_3'}: bad.append(f'Zonenwechsel {n} → {l}')
            a, b = P[n], P[l]; steps = int((b - a).length / .05) + 1
            for s in range(steps + 1):
                p = a.lerp(b, s / steps); hit = blocked(p, .25)
                if hit: bad.append(f'nav {n}–{l} stößt an {hit} bei ({p.x:.2f}, {p.y:.2f})'); break
    # Geheimtür: geschlossen vor der Öffnung, offen frei vom nav-Weg nav_h2_4 → nav_h2_5 (Halle 2)
    tip = HINGE.xy + Vector((math.sin(1.5), math.cos(1.5))) * DOOR_W
    if tip.x > -34.85: bad.append(f'offene Tür ragt bis x {tip.x:.2f}')
    if HINGE.y > DY0 - .1 or HINGE.y + DOOR_W < DY1 + .05: bad.append('Türblatt deckt die Öffnung nicht')
    print('CHECK', 'OK' if not bad else 'FEHLER'); [print('  ', b) for b in bad]
    return bad

# ================================================================ Ablauf
clear_scene()
for m in list(bpy.data.materials): bpy.data.materials.remove(m)
lab, parts, C = build()
bpy.context.view_layer.update()
bad = check(lab, C)
tris = mesh_tris([o for o in _desc(lab)])
for o in parts: print(f'STAT {o.name:12s} {mesh_tris([o]):6d} tris')
print('STAT lab gesamt', tris, 'Dreiecke', '(Budget 130000)', 'OK' if tris <= 130000 else 'ZU VIEL')
if not NOAO:
    for i, o in enumerate(parts):
        ao(o, keep=parts, dist=.6 if o.name != 'lab.door' else .2, strength=.55, samples=16)
        wear(o, bottom=.35, seed=i + 11, amount=.16)
export_lib([lab], 'lab')

# ================================================================ Vorschau mit Halle 2 und den Stationen (nur zum Ansehen)
if not NOPREV:
    hall2 = import_glb(os.path.join(ASSETS, 'hall2.glb'), 'H2_')
    kit = import_glb(os.path.join(ASSETS, 'labkit.glb'), 'L_')
    props = import_glb(os.path.join(ASSETS, 'props.glb'), 'P_')
    prev_ao_materials()
    for o in hall2 + kit + props:
        if o.get('col') or o.name.endswith('_col') or re.search(r'col(_?\d+)?$', o.get('_orig', '')): o.hide_render = True
    proots = {o['_orig']: o for o in props if o.parent is None}
    for o in props: o.hide_render = True
    kroots = {o['_orig']: o for o in kit if o.parent is None}
    # Stationen an die Plätze stellen (labkit), Regale aus props.glb (p_rack) duplizieren
    place_map = {'spot_growbox_1': 'p_growbox', 'spot_dryrack': 'p_dryrack', 'spot_stash': 'p_stash', 'spot_reactor': 'p_reactor',
                 'spot_press': 'p_press', 'spot_packtable': 'p_packtable', 'spot_extractor': 'p_extractor', 'spot_shroom': 'p_shroom',
                 'spot_mixer': 'p_mixer', 'spot_sprinkler': 'p_sprinkler', 'spot_vacuum': 'p_vacuum', 'spot_analyzer': 'p_analyzer', 'spot_climate': 'p_climate'}
    def dup_tree(r):
        new = {}
        for o in _desc(r):
            c = o.copy(); bpy.context.scene.collection.objects.link(c); new[o] = c
        for o, c in new.items():
            if o.parent in new: c.parent = new[o.parent]
        return new[r]
    for name, at, rz, pr in SPOTS:
        src = place_map.get(name) or ('p_growbox' if name == 'spot_growbox_2' else ('p_rack' if 'rack' in name else None))
        if not src: continue
        base = kroots.get(src) or proots.get(src)
        r = base if (name in place_map and base.get('_used') is None) else dup_tree(base)
        base['_used'] = 1
        r.rotation_mode = 'XYZ'; r.location = at; r.rotation_euler = (0, 0, rz)
        for o in _desc(r): o.hide_render = bool(o.get('col')) or bool(re.search(r'col_\d+$', o.get('_orig', o.name)))
    bpy.context.view_layer.update()
    for o in bpy.data.objects:                                                # Pflanzen: Stufe 3 bzw. 2 zeigen
        nm = o.get('_orig', o.name)
        if '.stage_' in nm: o.hide_render = not nm.endswith('stage_3')
    for o in _desc(lab):
        if o.get('col'): o.hide_render = True
    # Halle-2-Wand an der Türöffnung für die Vorschau ausschneiden (zeigt, was hall2.glb braucht)
    # (hall2.glb hat die Öffnung y 0,45…1,55 / z 0…2,2 jetzt selbst – b_hall2.py LAB_Y0/LAB_Y1/LAB_H)
    # Lichter aus den Marken (Punktlichter) + Raumlicht im Gang
    for name, at, colr_, power, _lp in LIGHTS:
        L = bpy.data.lights.new(name, 'POINT'); L.energy = power * .35; c_ = colr_.lstrip('#'); L.color = tuple(int(c_[i:i + 2], 16) / 255 for i in (0, 2, 4))
        L.shadow_soft_size = .3; L.use_shadow = name in ('light_lab_1', 'light_lab_5', 'light_lab2_1'); lo = bpy.data.objects.new('_L_' + name, L); bpy.context.scene.collection.objects.link(lo); lo.location = at
    hl = bpy.data.lights.new('_h2', 'POINT'); hl.energy = 900; lo = bpy.data.objects.new('_h2', hl); bpy.context.scene.collection.objects.link(lo); lo.location = (-33.5, 1.0, 3.0)
    sc = bpy.context.scene
    try: sc.eevee.taa_render_samples = 32
    except Exception: pass
    roofish = [o for o in hall2 if any(s in o.get('_orig', '') for s in ('roof', 'gal_'))]
    lab_roof = [p for p in parts]
    def set_hidden(objs, h):
        for o in objs:
            if not o.get('col'): o.hide_render = h
    door = bpy.data.objects['lab.door']
    # 1) Geheimtür zu, aus Halle 2
    set_hidden(roofish, True)
    preview('lab-door-zu', (-32.2, -1.6, 1.75), (-36.2, 1.15, 1.2), lens=30, res=(1280, 800), ground=False)
    # 2) Geheimtür offen
    door.rotation_euler = (0, 0, -1.5)
    preview('lab-door-offen', (-33.0, 2.6, 1.7), (-36.6, .9, 1.1), lens=30, res=(1280, 800), ground=False)
    preview('lab-gang', (-33.6, 1.0, 1.65), (-40, 1.0, 1.15), lens=30, res=(1280, 800), ground=False)
    preview('lab-door-gang', (-38.4, -.6, 1.6), (-36.3, 1.0, 1.1), lens=26, res=(1280, 800), ground=False)
    if '--doorshots' in ARGS: raise SystemExit
    # 3) Innenraum (Decke/Dach sichtbar, Licht aus den Marken)
    preview('lab-innen', (-39.4, 3.6, 2.25), (-45.0, -.8, .9), lens=20, res=(1400, 850), ground=False)
    preview('lab-innen-2', (-47.6, -2.6, 2.2), (-41.5, 1.2, .9), lens=20, res=(1400, 850), ground=False)
    preview('lab-innen-3', (-44.0, 1.6, 1.7), (-47.5, -.6, 1.2), lens=24, res=(1400, 850), ground=False)
    yard_ = [o for o in _desc(bpy.data.objects['lab.yard'])] + [o for o in _desc(bpy.data.objects['lab.backdoor'])]
    set_hidden(yard_, True)                                                    # Anbau gebaut: alte Hintertür + Gerümpel weg
    preview('lab-anbau', (-48.6, 3.7, 2.2), (-53.0, -1.2, .9), lens=20, res=(1400, 850), ground=False)
    preview('lab-anbau-2', (-53.9, -3.4, 2.1), (-49.5, 1.5, .9), lens=20, res=(1400, 850), ground=False)
    preview('lab-anbau-tuer', (-44.5, -.6, 1.7), (-49.5, -2.4, 1.1), lens=24, res=(1400, 850), ground=False)
    preview('lab-helfer', (-44.6, 2.2, 2.0), (-47.6, 1.4, 1.2), lens=24, res=(1400, 850), ground=False)
    # 4) außen
    set_hidden(roofish, False)
    preview('lab-aussen', (-60.0, 10.5, 6.5), (-45.0, 0.0, 1.6), lens=30, res=(1400, 850))
    set_hidden(yard_, False); set_hidden(list(_desc(bpy.data.objects['lab.wing'])), True)
    preview('lab-aussen-alt', (-56.0, 10.5, 6.5), (-42.0, 0.0, 1.6), lens=30, res=(1400, 850))
    set_hidden(yard_, True); set_hidden(list(_desc(bpy.data.objects['lab.wing'])), False)
    # 5) Draufsicht ohne Decke/Dach
    ext, shell = bpy.data.objects['lab.ext'], bpy.data.objects['lab.shell']
    # Dach & Decke ausblenden: getrennte Kopie ohne Dach geht nicht einfach → Kamera unter die Decke hängen ist zu eng: Decke per Material ausblenden
    for o in (ext, shell, bpy.data.objects['lab.wing']):
        for i, m in enumerate(o.data.materials):
            if m and m.name in ('labr_ceiling', 'labr_tin', 'labr_coping', 'labr_batten', 'labr_ceil_d', 'labr_led_c', 'labr_led_m', 'labr_tube', 'steel_grey', 'lab_duct'):
                o.data.materials[i] = bpy.data.materials.get('_inv') or bpy.data.materials.new('_inv')
    inv = bpy.data.materials['_inv']; inv.use_nodes = True
    nt = inv.node_tree; [nt.nodes.remove(n) for n in list(nt.nodes)]
    outn = nt.nodes.new('ShaderNodeOutputMaterial'); tr = nt.nodes.new('ShaderNodeBsdfTransparent'); nt.links.new(tr.outputs[0], outn.inputs[0])
    try: inv.surface_render_method = 'BLENDED'
    except Exception: pass
    eq_ = bpy.data.objects['lab.equip']
    preview('lab-top', (-45.6, -.2, 22.0), (-45.6, 0.0, 0), lens=30, res=(1400, 1000), ground=False)
    preview('lab-schnitt', (-42.0, -9.5, 7.5), (-43.0, .2, .6), lens=24, res=(1400, 900), ground=False)
print('DONE', 'CHECK OK' if not bad else 'CHECK FEHLER')
