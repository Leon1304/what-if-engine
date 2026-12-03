# Crate & Caliber – events_hall.glb: Modelle der Hallen-Ereignisse (Leon 02.12.2026: Zufallsereignisse mit Humor – Halle, Personal, Lkw/Wetter).
#   /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python crate/blender/b_events_hall.py [-- --nopreview]
#   danach (aus crate/): node tools/compress.mjs assets/events_hall.glb
# Achsen Blender: x rechts, y hinten (Vorderseite/Bedienseite = −y), z oben. Tiere (Tauben, Katze) sind animierte Funktionen in js/animals.js.
#
# Wurzeln (Ursprung je Wurzel siehe Zeile; Spiel: js/ev_hall.js, js/ev_staff.js, js/radio.js, js/ev_truck.js):
#   p_fusebox     Sicherungskasten (Hauptverteilung) an der Wand. Ursprung = Boden an der Wandfläche (Rückwand des Kastens bei y = 0, Kasten 1,12–1,92 m hoch).
#                 Teile: door (Tür, Scharnier links, Achse z, Prop open), lever (Hauptschalter-Hebel rechts außen, Drehpunkt im Lager, Achse x, Prop up = Winkel „Ein“).
#                 Innen 4 Reihen Sicherungsautomaten, Kabelkanal, Rohre nach oben. Marken m_lever (Knauf), m_led (Statuslampe), m_stand (Standplatz). col: Kasten.
#   p_emerg       Notleuchte (Wandkasten mit zwei Strahlern, Fluchtweg-Piktogramm). Ursprung = Befestigungspunkt Mitte Rückseite. Marke light_0.
#   p_radio       Kofferradio (Lautsprecher mit Gittern, Kassettenfach, Display, Tasten, Griff). Teile dial (Senderknopf, Achse y), antenna (Antenne, Achse x).
#                 Ursprung Mitte Unterseite. Marken m_lcd (w, h: Display, Spiel schreibt Sender drauf), m_spk (Lautsprecher-Mitte). col: Gehäuse.
#   p_whiteboard  Wandtafel 1,2 × 0,8 m (Unterkante 1,0 m; Wandhalter, Stifteablage mit Markern/Schwamm, Magnete). Ursprung = Boden an der Wandfläche (Rückseite y = 0).
#                 Marke m_board (Mitte der Schreibfläche vorn; w, h = Fläche – das Spiel legt die Notizen als Textur darauf). col: Tafel.
#   p_catbed      Katzenkorb (Weidengeflecht, Kissen mit Karomuster, Decke). Ursprung Mitte unten. Marke m_lie (Liegeplatz).
#   p_catbowl     Doppelnapf auf Fischmatte (Futter + Wasser). Ursprung Mitte unten. Marken m_food, m_water.
#   p_cake        Geburtstagstorte (2 Stockwerke, Glasur-Nasen, Streusel, 6 Kerzen) mit Tellern und Tortenheber. Marken m_flame_0..5 (Dochtspitzen).
#   x_rubberchicken  Ware: Gummihuhn (liegt auf der Seite), ca. 0,42 × 0,13 × 0,11 m. Ursprung Mitte Unterseite. col: ein Quader.
#   t_bucket      Ware: Auffangeimer (blauer Kunststoff, Rippen, Bügel mit Griff, Etikett). Ursprung Mitte Boden. col: ein Quader.
#   p_hardhat     Schutzhelm des Prüfers (Kamm, Schirm, Innenausstattung, Aufkleber). Ursprung = Kopfauflage (Mitte unten am Rand).
#   p_clipboard   Klemmbrett mit Prüfliste, Kugelschreiber an Schnur. Ursprung = Griffpunkt (linke Kante Mitte).
import os; __core__ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'core.py'); exec(compile(open(__core__).read(), __core__, 'exec'))

PAL.update({
    'ev_box':     ('#9aa1a3', .5, .55),     # Schaltschrank-Blech (RAL 7035)
    'ev_box_d':   ('#5b6064', .5, .6),
    'ev_breaker': ('#ecebe6', .55, 0),      # Sicherungsautomat
    'ev_toggle':  ('#2c6fc2', .5, 0),       # Kipphebel blau
    'ev_red':     ('#c0322a', .5, 0),
    'ev_yellow':  ('#f2c21b', .55, 0),
    'ev_black':   ('#1b1c1e', .7, 0),
    'ev_copper':  ('#b8733a', .35, .9),
    'ev_conduit': ('#8c9295', .5, .3),
    'ev_led_g':   ('#38e05a', .3, 0),       # Statuslampe (emit, Spiel schaltet)
    'ev_led_r':   ('#ff3b2a', .3, 0),
    'ev_lamp':    ('#fff6dc', .3, 0),       # Strahler der Notleuchte (emit)
    'ev_exit':    ('#2fbf5a', .4, 0),       # Fluchtweg-Grün (emit)
    'ev_plastic': ('#2a2c2f', .55, 0),      # Radio-Gehäuse
    'ev_plast_r': ('#a52a25', .5, 0),       # rote Front
    'ev_chrome':  ('#cfd2d6', .2, 1.0),
    'ev_grille':  ('#45484d', .45, .7),
    'ev_lcd':     ('#9bd86a', .3, 0),       # Display (emit)
    'ev_board':   ('#f4f4f0', .22, 0),      # Schreibfläche (glänzend)
    'ev_alu':     ('#b9bec4', .3, .85),
    'ev_marker_b':('#1d4fb8', .5, 0),
    'ev_marker_g':('#1f8a3c', .5, 0),
    'ev_sponge':  ('#3b3d40', .9, 0),
    'ev_felt':    ('#d8d4c8', .95, 0),
    'ev_paper':   ('#f1ecdc', .9, 0),
    'ev_wicker':  ('#b8874c', .85, 0),      # Weidengeflecht
    'ev_wicker_d':('#8a5f30', .85, 0),
    'ev_plaid_r': ('#b3352d', .9, 0),
    'ev_plaid_k': ('#5a1612', .9, 0),
    'ev_blanket': ('#5d7f9e', .95, 0),
    'ev_steel':   ('#c9ccd0', .25, .9),     # Edelstahlnapf
    'ev_kibble':  ('#7a4a22', .85, 0),
    'ev_water':   ('#6fb2d8', .05, 0),
    'ev_mat':     ('#e0603a', .8, 0),       # Fischmatte
    'ev_sponge_c':('#f3d9a8', .8, 0),       # Biskuit
    'ev_frost':   ('#f7f1e8', .45, 0),      # Glasur
    'ev_frost_p': ('#f39ab8', .45, 0),      # rosa Glasur
    'ev_choc':    ('#5a3420', .6, 0),
    'ev_candle1': ('#5fb6e8', .5, 0), 'ev_candle2': ('#f6c344', .5, 0), 'ev_candle3': ('#e55a8a', .5, 0),
    'ev_wick':    ('#222222', .9, 0),
    'ev_gold':    ('#d8b04a', .35, .9),
    'ev_plate':   ('#f6f5f0', .25, 0),
    'ev_chick_y': ('#f6c625', .38, 0),      # Gummihuhn
    'ev_chick_d': ('#d9a316', .45, 0),
    'ev_chick_r': ('#d62e23', .4, 0),
    'ev_chick_o': ('#f08a1c', .4, 0),
    'ev_eye_w':   ('#f5f5f0', .3, 0),
    'ev_eye_k':   ('#111111', .2, 0),
    'ev_bucket':  ('#2f72c4', .45, 0),      # blauer Eimer
    'ev_bucket_d':('#23579a', .5, 0),
    'ev_handle':  ('#8f959b', .35, .85),
    'ev_label':   ('#f3efe2', .8, 0),
    'ev_hat':     ('#f4c21a', .35, 0),      # Helm
    'ev_strap':   ('#2a2b2d', .8, 0),
    'ev_board_w': ('#a8834f', .7, 0),       # Klemmbrett (Hartfaser)
})

EMIT.update({'ev_led_g': 2.0, 'ev_led_r': 2.0, 'ev_lamp': 2.5, 'ev_exit': 1.4, 'ev_lcd': 1.2})
QUICK = '--nopreview' in ARGS
FONT_IMPACT = '/System/Library/Fonts/Supplemental/Impact.ttf'
FONT_DIN = '/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf'
H = math.pi / 2
rnd = random.Random(7)

# ================================================================ Hilfen (eigene Kopie wie b_woodcrate.py: keine Abhängigkeit)
def cb(sx, sy, sz, cx=0, cy=0, cz=0):
    """Quader sx × sy × sz mit Mittelpunkt (cx, cy, cz)."""
    return box(sx, sy, sz, at=(cx, cy, cz - sz / 2))

def rot(bm, rx=0, ry=0, rz=0, c=(0, 0, 0)):
    for ax, a in (('X', rx), ('Y', ry), ('Z', rz)):
        if a: bmesh.ops.rotate(bm, cent=c, matrix=Matrix.Rotation(a, 3, ax), verts=bm.verts)
    return bm

def scl(bm, s, c=(0, 0, 0)):
    bmesh.ops.scale(bm, vec=s, space=Matrix.Translation(Vector(c)).inverted(), verts=bm.verts); return bm

def ell(rx, ry, rz, at=(0, 0, 0), u=14, v=9):
    """Ellipsoid mit Mittelpunkt at."""
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=u, v_segments=v, radius=1)
    bmesh.ops.scale(bm, vec=(rx, ry, rz), verts=bm.verts); return move(bm, at)

def lathe(prof, seg=20, at=(0, 0, 0), close_top=False, close_bot=False):
    """Drehkörper um z: prof = [(r, z), …] von unten nach oben (r = 0 → Spitze)."""
    bm = bmesh.new(); rings = []
    for r, z in prof:
        if r <= 1e-5: rings.append([bm.verts.new((0, 0, z))]); continue
        rings.append([bm.verts.new((r * math.cos(2 * math.pi * k / seg), r * math.sin(2 * math.pi * k / seg), z)) for k in range(seg)])
    for a, b in zip(rings, rings[1:]):
        if len(a) == 1 and len(b) == 1: continue
        if len(a) == 1:
            for k in range(seg): bm.faces.new((a[0], b[k], b[(k + 1) % seg]))
        elif len(b) == 1:
            for k in range(seg): bm.faces.new((a[k], a[(k + 1) % seg], b[0]))
        else:
            for k in range(seg): bm.faces.new((a[k], a[(k + 1) % seg], b[(k + 1) % seg], b[k]))
    if close_bot and len(rings[0]) > 1: bm.faces.new(list(reversed(rings[0])))
    if close_top and len(rings[-1]) > 1: bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return move(bm, at)

def loft_x(secs, seg=12):
    """Rumpf längs x: secs = [(x, cy, cz, ry, rz), …] (Ellipsen-Querschnitte, Mitte (cy, cz)); Enden geschlossen."""
    bm = bmesh.new(); rings = []
    for x, cy, cz, ry, rz in secs:
        if ry < 1e-5: rings.append([bm.verts.new((x, cy, cz))]); continue
        rings.append([bm.verts.new((x, cy + ry * math.cos(2 * math.pi * k / seg), cz + rz * math.sin(2 * math.pi * k / seg))) for k in range(seg)])
    for a, b in zip(rings, rings[1:]):
        if len(a) == 1:
            for k in range(seg): bm.faces.new((a[0], b[(k + 1) % seg], b[k]))
        elif len(b) == 1:
            for k in range(seg): bm.faces.new((a[k], a[(k + 1) % seg], b[0]))
        else:
            for k in range(seg): bm.faces.new((a[k], a[(k + 1) % seg], b[(k + 1) % seg], b[k]))
    if len(rings[0]) > 1: bm.faces.new(rings[0])
    if len(rings[-1]) > 1: bm.faces.new(list(reversed(rings[-1])))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return bm

def tube(pts, r, seg=8):
    """Rohr/Schnur entlang einer Punktliste (Blender-Koordinaten)."""
    bm = bmesh.new(); rings = []
    P = [Vector(p) for p in pts]
    for i, p in enumerate(P):
        d = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized()
        a = d.orthogonal().normalized(); b = d.cross(a).normalized()
        rings.append([bm.verts.new(p + (a * math.cos(2 * math.pi * k / seg) + b * math.sin(2 * math.pi * k / seg)) * r) for k in range(seg)])
    for A_, B_ in zip(rings, rings[1:]):
        for k in range(seg): bm.faces.new((A_[k], A_[(k + 1) % seg], B_[(k + 1) % seg], B_[k]))
    bm.faces.new(list(reversed(rings[0]))); bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return bm

_FONTS = {}
def text(s, size, facing='-y', at=(0, 0, 0), font=FONT_IMPACT, align='CENTER', maxw=None, rz=0.0):
    """Flacher Schriftzug (Mesh), lesbar von der Seite facing aus; maxw = höchstens so breit."""
    if font not in _FONTS: _FONTS[font] = bpy.data.fonts.load(font) if os.path.exists(font) else None
    cu = bpy.data.curves.new('_t', 'FONT'); cu.body = s; cu.size = size; cu.align_x = align; cu.align_y = 'CENTER'; cu.resolution_u = 1
    if _FONTS[font]: cu.font = _FONTS[font]
    ob = bpy.data.objects.new('_t', cu); bpy.context.scene.collection.objects.link(ob); bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bm = bmesh.new(); bm.from_mesh(me)
    bpy.data.objects.remove(ob); bpy.data.curves.remove(cu); bpy.data.meshes.remove(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    if maxw and bm.verts:
        xs = [v.co.x for v in bm.verts]; w = max(xs) - min(xs)
        if w > maxw: bmesh.ops.scale(bm, vec=(maxw / w, maxw / w, 1), verts=bm.verts)
    if rz: rot(bm, rz=rz)
    if facing == '-y': rot(bm, rx=H)
    elif facing == '+z': pass
    elif facing == '+x': rot(bm, rx=H, rz=H)
    return move(bm, at)

class B:
    """Sammelt Teile (bmesh, Material, Fase) und fügt sie zu einem Mesh zusammen."""
    def __init__(s): s.p = []
    def __call__(s, bm, mat, bev=None): s.p.append((bm, mat, bev)); return bm
    def make(s, name, parent, loc=(0, 0, 0), off=None, **props):
        objs = []
        for i, (bm, mat, bev) in enumerate(s.p):
            if off: move(bm, off)
            if bev and bev[1] > 1 and bm.verts:
                xs = [v.co for v in bm.verts]
                if max(max(c[k] for c in xs) - min(c[k] for c in xs) for k in range(3)) < .025: bev = (bev[0], 1)
            objs.append(obj(f'{name}#{i}', bm, mat, bev=bev))
        o = join(objs, name); o.parent = parent; o.location = loc
        for k, v in props.items(): o[k] = v
        s.p = []; return o

def col(name, parent, sx, sy, sz, c):
    """Unsichtbarer Kollisionsquader (8 Ecken, keine Fase), Prop col = 1."""
    bm = cb(sx, sy, sz, *c)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.parent = parent; o['col'] = 1
    return o

def bake_asset(r, dist, strength=.55, samples=20):
    scn = bpy.context.scene; bpy.context.view_layer.update()
    meshes = [o for o in _desc(r) if o.type == 'MESH' and not o.get('col')]
    z0 = min((o.matrix_world @ v.co).z for o in meshes for v in o.data.vertices)
    prev = scn.render.engine; scn.render.engine = 'CYCLES'; scn.cycles.samples = samples; scn.cycles.seed = 0
    if hasattr(scn.cycles, 'device'): scn.cycles.device = 'CPU'
    if scn.world is None: scn.world = bpy.data.worlds.new('World')
    scn.world.light_settings.distance = dist
    gbm = bmesh.new(); bmesh.ops.create_grid(gbm, x_segments=1, y_segments=1, size=50); move(gbm, (r.matrix_world.translation.x, r.matrix_world.translation.y, z0 - .002))
    gme = bpy.data.meshes.new('_ao_ground'); gbm.to_mesh(gme); gbm.free(); g = bpy.data.objects.new('_ao_ground', gme); scn.collection.objects.link(g)
    hidden = [x for x in scn.objects if x is not g and x not in meshes and not x.hide_render]
    for x in hidden: x.hide_render = True
    try:
        for o in meshes:
            me = o.data
            for a in [a for a in me.color_attributes if a.name == 'AO']: me.color_attributes.remove(a)
            ca = me.color_attributes.new('AO', 'BYTE_COLOR', 'CORNER'); me.color_attributes.active_color = ca
            bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
            scn.render.bake.target = 'VERTEX_COLORS'; bpy.ops.object.bake(type='AO')
            ca = me.color_attributes['AO']
            for d in ca.data: v = 1 - strength * (1 - d.color[0]); d.color = (v, v, v, 1)
    finally:
        for x in hidden: x.hide_render = False
        bpy.data.objects.remove(g, do_unlink=True); bpy.data.meshes.remove(gme); scn.render.engine = prev

def screw(b, at, r=.006, facing='-y', mat='ev_chrome'):
    """Schraubenkopf mit Schlitz."""
    hd = cyl(r, .003, seg=8, axis='Y'); move(hd, at); b(hd, mat)
    sl = cb(r * 1.6, .001, r * .35, at[0], at[1] - .003, at[2]); b(sl, 'ev_black')

# ================================================================ Sicherungskasten
def fusebox(r):
    b = B(); W, D, Z0, Z1 = .58, .2, 1.12, 1.92; Hh = Z1 - Z0
    # Korpus: Rückwand an y = 0, Front bei y = −D (offen, Tür davor), Wandstärke 1,5 mm sichtbar als Falz
    b(cb(W, .012, Hh, 0, -.006, (Z0 + Z1) / 2), 'ev_box', (.003, 1))                         # Rückwand
    for sx in (-1, 1): b(cb(.014, D, Hh, sx * (W / 2 - .007), -D / 2, (Z0 + Z1) / 2), 'ev_box', (.004, 2))
    b(cb(W, D, .014, 0, -D / 2, Z1 - .007), 'ev_box', (.004, 2)); b(cb(W, D, .014, 0, -D / 2, Z0 + .007), 'ev_box', (.004, 2))
    for sx in (-1, 1): b(cb(.008, .006, Hh - .03, sx * (W / 2 - .018), -D + .006, (Z0 + Z1) / 2), 'ev_black')   # Türdichtung (Gummi) links/rechts
    for z in (Z0 + .018, Z1 - .018): b(cb(W - .03, .006, .008, 0, -D + .006, z), 'ev_black')                     # … oben/unten
    # Montageplatte + 4 Reihen Hutschienen mit Sicherungsautomaten (Kipphebel unterschiedlich hoch)
    b(cb(W - .05, .008, Hh - .06, 0, -.016, (Z0 + Z1) / 2), 'ev_box_d')
    for row in range(4):
        z = Z0 + .14 + row * .155
        b(cb(W - .09, .012, .035, 0, -.03, z), 'ev_alu')
        n = 10 if row < 3 else 6
        for i in range(n):
            x = -(W - .11) / 2 + .0255 + i * .0485 * (10 / n if row == 3 else 1)
            if row == 3 and i >= 6: break
            w_ = .017 if row < 3 else .034
            b(cb(w_, .05, .08, x, -.06, z), 'ev_breaker', (.002, 1))
            b(cb(w_ * .8, .004, .018, x, -.087, z + .022), 'ev_black')                          # Beschriftungsfeld
            up = rnd.random() < .85
            tg = cb(.007, .016, .016, x, -.093, z + (.006 if up else -.006)); rot(tg, rx=(.4 if up else -.4), c=(x, -.088, z)); b(tg, 'ev_toggle' if row < 3 else 'ev_red')
        # Kabelkanal oberhalb der Reihe (grau, mit Schlitzen)
        b(cb(W - .09, .04, .03, 0, -.04, z + .075), 'ev_conduit', (.003, 1))
        for i in range(12): b(cb(.003, .041, .012, -(W - .1) / 2 + i * .042, -.04, z + .07), 'ev_box_d')
    # Hauptschalter im Kasten (Drehschalter rot/gelb, wird von außen über den Hebel betätigt)
    b(cb(.1, .05, .1, .18, -.05, Z1 - .1), 'ev_yellow', (.004, 2)); b(cyl(.028, .02, at=(.18, -.075, Z1 - .1), axis='Y', seg=14), 'ev_red')
    # Kupferschiene + Erdung
    b(cb(.36, .006, .012, -.05, -.03, Z0 + .055), 'ev_copper')
    for i in range(7): screw(b, (-.2 + i * .05, -.034, Z0 + .055), .0045, mat='ev_chrome')
    # Rohre/Kabeleinführungen oben, Kabelkanal zur Decke, Rohrschellen
    for i, x in enumerate((-.18, -.06, .08)):
        b(cyl(.022, .03, at=(x, -.08, Z1), seg=12), 'ev_black')                                 # Kabelverschraubung
        b(cyl(.016, 3.15 - Z1, at=(x, -.08, Z1 + .03), seg=10), 'ev_conduit')
        for z in (Z1 + .35, Z1 + .85):
            b(cb(.05, .01, .018, x, -.055, z), 'ev_chrome'); screw(b, (x - .018, -.064, z), .0035); screw(b, (x + .018, -.064, z), .0035)
    b(cb(.22, .06, .04, .18, -.03, Z0 - .02), 'ev_conduit', (.004, 1))                           # Kabelkanal unten
    # Warn-Aufkleber + Typenschild auf der rechten Außenseite
    b(text('400 V', .035, facing='+x', at=(W / 2 + .0015, -.11, Z1 - .2), font=FONT_DIN), 'ev_black')
    r_ = b.make('p_fusebox.body', r)
    # ---------- Tür (Scharnier links vorn, Achse z) ----------
    hx, hy = -W / 2, -D - .004
    d = B()
    d(cb(W - .006, .012, Hh - .006, 0, -D - .01, (Z0 + Z1) / 2), 'ev_box', (.004, 2))
    d(recess(cb(W - .05, .004, Hh - .05, 0, -D - .018, (Z0 + Z1) / 2), (0, -1, 0), .012, -.002), 'ev_box')
    for i in range(6): d(cb(.16, .006, .007, -.12, -D - .02, Z0 + .1 + i * .02), 'ev_box_d')   # Lüftungsschlitze unten
    for i in range(6): d(cb(.16, .006, .007, .12, -D - .02, Z0 + .1 + i * .02), 'ev_box_d')
    # gelbes Warndreieck mit Blitz
    tri = prism([(-.06, 0), (.06, 0), (0, .1)], .002); move(tri, (0, -D - .021, Z1 - .2)); d(tri, 'ev_yellow')
    tri2 = prism([(-.05, .008), (.05, .008), (0, .09)], .002); move(tri2, (0, -D - .0225, Z1 - .2)); d(tri2, 'ev_black')
    tri3 = prism([(-.042, .014), (.042, .014), (0, .08)], .002); move(tri3, (0, -D - .0235, Z1 - .2)); d(tri3, 'ev_yellow')
    bolt = prism([(-.004, .02), (.012, .045), (.002, .045), (.01, .07), (-.008, .04), (.002, .04)], .002); move(bolt, (0, -D - .025, Z1 - .2)); d(bolt, 'ev_black')
    d(text('HAUPTVERTEILUNG · MAIN', .022, at=(0, -D - .021, Z1 - .27), font=FONT_DIN, maxw=W - .12), 'ev_black')
    d(cb(.22, .002, .05, 0, -D - .021, Z1 - .33), 'ev_paper'); d(text('NICHT SCHLAGEN / DO NOT HIT', .011, at=(0, -D - .0225, Z1 - .33), font=FONT_DIN, maxw=.2), 'ev_red')
    # Schloss (Vierkant) + Griffmulde rechts
    d(cyl(.016, .012, at=(W / 2 - .05, -D - .022, (Z0 + Z1) / 2), axis='Y', seg=12), 'ev_chrome'); d(cb(.008, .004, .008, W / 2 - .05, -D - .035, (Z0 + Z1) / 2), 'ev_black')
    d(recess(cb(.03, .01, .09, W / 2 - .05, -D - .02, (Z0 + Z1) / 2 - .1), (0, -1, 0), .006, .005), 'ev_box_d')
    # Scharniere
    for z in (Z0 + .1, Z1 - .1): d(cyl(.008, .07, at=(hx + .002, hy - .008, z - .035), seg=8), 'ev_chrome')
    door = d.make('p_fusebox.door', r, loc=(hx, hy, 0), off=(-hx, -hy, 0), part='door', axis='z', open=-1.9)
    # ---------- Hebel (rechts außen, Drehpunkt im Lager, Achse x; Ruhe = „Aus“ = unten) ----------
    px, pz = W / 2 + .03, (Z0 + Z1) / 2
    b(cb(.03, .1, .12, W / 2 + .015, -.1, pz), 'ev_box_d', (.004, 2))                          # Lagerbock am Kasten
    for zz in (pz - .045, pz + .045): screw(b, (W / 2 + .031, -.07, zz), .004, mat='ev_chrome')
    l = B()
    l(cyl(.022, .03, at=(px - .015, -.1, pz), axis='X', seg=14), 'ev_box_d')                   # Nabe
    l(cb(.016, .022, .2, px + .012, -.1, pz - .1), 'ev_red', (.004, 2))                           # Arm nach unten
    knob = cyl(.024, .1, at=(px + .012 - .05, -.1, pz - .2), axis='X', seg=14); l(knob, 'ev_black', (.004, 1))   # Querknauf
    for i in range(5): l(torus(.0245, .0018, at=(px - .03 + i * .018, -.1, pz - .2), seg=14, seg2=4, axis='X'), 'ev_black')   # Griffrillen
    lev = l.make('p_fusebox.lever', r, loc=(px, -.1, pz), off=(-px, .1, -pz), part='lever', axis='x', up=-2.6)
    # Status-LED über dem Hebel
    b(cb(.03, .03, .03, W / 2 + .015, -.13, pz + .14), 'ev_box_d', (.004, 1))
    b.make('p_fusebox.trim', r)
    led = B(); led(cyl(.009, .01, at=(W / 2 + .015, -.145, pz + .14), axis='Y', seg=10), 'ev_led_g'); led.make('p_fusebox.led', r, part='led')
    mark('m_lever', (px + .012, -.1, pz - .2), r); mark('m_led', (W / 2 + .015, -.15, pz + .14), r); mark('m_stand', (.15, -.85, 0), r)
    col('p_fusebox.col_0', r, W, D, Hh, (0, -D / 2, (Z0 + Z1) / 2))
    return [door, lev]

def emerg(r):
    """Notleuchte: Kasten an der Wand, zwei schwenkbare Strahler, grünes Fluchtweg-Piktogramm, Akku-LED."""
    b = B()
    b(cb(.34, .1, .13, 0, -.05, 0), 'ev_breaker', (.008, 2))
    b(cb(.3, .004, .07, 0, -.101, -.015), 'ev_exit')                                                # grünes Schild
    man = prism([(-.01, -.03), (.005, -.03), (.012, 0), (.02, .02), (.01, .02), (0, 0), (-.012, .015), (-.02, .01)], .002); move(man, (-.07, -.104, -.015)); b(man, 'ev_breaker')
    hd = ell(.011, .011, .011, (-.064, -.104, .012), 8, 6); b(hd, 'ev_breaker')
    arr = prism([(0, -.012), (.06, -.012), (.06, -.022), (.085, 0), (.06, .022), (.06, .012), (0, .012)], .002); move(arr, (.0, -.104, -.015)); b(arr, 'ev_breaker')
    b(cyl(.004, .004, at=(.14, -.103, .045), axis='Y', seg=8), 'ev_led_r')
    for sx in (-1, 1):
        x = sx * .1
        b(cyl(.012, .05, at=(x, -.06, .065), seg=10), 'ev_box_d')                                 # Gelenk
        hdm = cyl(.042, .07, at=(x, -.075, .1), axis='Y', seg=14, r2=.036); rot(hdm, rx=-.35, c=(x, -.075, .1)); b(hdm, 'ev_box', (.004, 1))
        lens = cyl(.035, .004, at=(x, -.146, .126), axis='Y', seg=14); rot(lens, rx=-.35, c=(x, -.146, .126)); b(lens, 'ev_lamp')
    b(text('NOTLICHT · EMERGENCY', .012, at=(0, -.102, .045), font=FONT_DIN, maxw=.22), 'ev_black')
    b.make('p_emerg.body', r)
    mark('light_0', (0, -.25, .05), r)

# ================================================================ Radio
def radio(r):
    b = B(); W, D, Hh = .44, .15, .24
    body = cb(W, D, Hh, 0, 0, .03 + Hh / 2); b(body, 'ev_plastic', (.018, 3))
    b(cb(W - .02, .006, Hh - .05, 0, -D / 2 - .001, .03 + Hh / 2 - .005), 'ev_plast_r', (.003, 1))   # rote Frontplatte
    for sx in (-1, 1):                                                                                   # Füße
        b(cb(.05, .1, .02, sx * .16, 0, .02), 'ev_black', (.006, 2))
    for sx in (-1, 1):                                                                                   # Lautsprecher: Ring, Gitter, Kalotte
        cx, cz = sx * .135, .03 + Hh / 2 - .01
        b(torus(.072, .009, at=(cx, -D / 2 - .006, cz), seg=24, seg2=6), 'ev_chrome')
        b(cyl(.068, .006, at=(cx, -D / 2 - .002, cz), axis='Y', seg=24), 'ev_grille')
        for k in range(5): b(torus(.012 + k * .012, .0016, at=(cx, -D / 2 - .007, cz), seg=20, seg2=4), 'ev_black')
        b(dome(.018, seg=12, rings=4, h=.01), 'ev_chrome'); move(b.p[-1][0], (0, 0, 0))
        dm = b.p.pop()[0]; rot(dm, rx=H); move(dm, (cx, -D / 2 - .008, cz)); b(dm, 'ev_chrome')
    # Mitte: Kassettenfach mit Sichtfenster, Display, Tastenreihe
    b(cb(.12, .006, .07, 0, -D / 2 - .003, .09), 'ev_black', (.002, 1))
    b(cb(.08, .004, .03, 0, -D / 2 - .006, .095), 'glass')
    for sx in (-1, 1): b(cyl(.008, .004, at=(sx * .02, -D / 2 - .007, .095), axis='Y', seg=10), 'ev_breaker')
    b(cb(.12, .004, .045, 0, -D / 2 - .003, .2), 'ev_black')
    lcd = cb(.1, .004, .03, 0, -D / 2 - .005, .2); b(lcd, 'ev_lcd')
    for i in range(6): b(cb(.016, .03, .012, -.05 + i * .02, -.03, .03 + Hh + .004), ['ev_breaker', 'ev_chrome', 'ev_chrome', 'ev_red', 'ev_chrome', 'ev_chrome'][i], (.002, 1))
    # Griff: zwei Stützen + Bügel
    for sx in (-1, 1): b(cb(.03, .05, .05, sx * .16, 0, .03 + Hh + .02), 'ev_plastic', (.006, 2))
    hb = tube([(-.16, 0, .03 + Hh + .04), (-.12, 0, .03 + Hh + .085), (.12, 0, .03 + Hh + .085), (.16, 0, .03 + Hh + .04)], .012, 10); b(hb, 'ev_black')
    # Seiten: Lautstärkeregler, Buchsen
    b(cyl(.018, .014, at=(W / 2, -.02, .2), axis='X', seg=14), 'ev_chrome')
    for i in range(3): b(cyl(.005, .004, at=(-W / 2 - .002, -.03 + i * .02, .1), axis='X', seg=8), 'ev_black')
    b(text('CC FM', .022, at=(0, -D / 2 - .007, .145), font=FONT_IMPACT), 'ev_chrome')
    b.make('p_radio.body', r)
    # Senderknopf rechts vorne (Achse y)
    k = B(); k(cyl(.022, .018, at=(.135, -D / 2 - .012, .245), axis='Y', seg=16), 'ev_chrome', (.003, 1))
    for i in range(16): a = 2 * math.pi * i / 16; k(cb(.003, .016, .004, .135 + .022 * math.cos(a), -D / 2 - .013, .245 + .022 * math.sin(a)), 'ev_black')
    k(cb(.003, .004, .014, .135, -D / 2 - .031, .255), 'ev_red')
    dial = k.make('p_radio.dial', r, loc=(.135, -D / 2 - .012, .245), off=(-.135, D / 2 + .012, -.245), part='dial', axis='y')
    # Teleskop-Antenne (Drehpunkt hinten rechts oben)
    a = B(); ax, az = .19, .03 + Hh
    a(cyl(.008, .02, at=(ax, .05, az), seg=10), 'ev_chrome')
    for i, (rr, L) in enumerate(((.005, .16), (.004, .14), (.003, .12))): a(cyl(rr, L, at=(ax, .05, az + .02 + i * .13), seg=8), 'ev_chrome')
    a(ell(.006, .006, .006, (ax, .05, az + .02 + 3 * .13 - .01), 8, 6), 'ev_black')
    ant = a.make('p_radio.antenna', r, loc=(ax, .05, az), off=(-ax, -.05, -az), part='antenna', axis='x')
    ant.rotation_euler = (0, -.5, 0)
    mark('m_lcd', (0, -D / 2 - .008, .2), r, w=.1, h=.03); mark('m_spk', (0, -D / 2 - .01, .15), r)
    col('p_radio.col_0', r, W, D, Hh + .03, (0, 0, (Hh + .03) / 2))
    return [dial, ant]

# ================================================================ Wandtafel
def whiteboard(r):
    """Wandtafel zum Aufhängen (Rückseite an der Wand bei y = 0): Alurahmen, Kunststoffecken, Wandhalter, Stifteablage, Magnete."""
    b = B(); BW, BH, Z0, Y = 1.2, .8, 1.0, -.035          # Tafel 1,2 × 0,8 m, Unterkante 1,0 m, Schreibfläche vorn bei y = Y − .0125
    b(cb(BW, .025, BH, 0, Y, Z0 + BH / 2), 'ev_board', (.004, 1))
    b(cb(BW - .02, .01, BH - .02, 0, Y + .015, Z0 + BH / 2), 'ev_box_d')                   # Trägerplatte hinten
    for z in (Z0, Z0 + BH): b(cb(BW + .04, .04, .03, 0, Y, z), 'ev_alu', (.006, 2))   # Rahmen oben/unten
    for sx in (-1, 1): b(cb(.03, .04, BH + .04, sx * (BW / 2 + .015), Y, Z0 + BH / 2), 'ev_alu', (.006, 2))
    for sx in (-1, 1):                                                                   # Ecken (Kunststoff)
        for z in (Z0, Z0 + BH): b(cb(.05, .05, .05, sx * (BW / 2 + .015), Y, z), 'ev_black', (.008, 2))
    for sx in (-1, 1):                                                                   # Wandhalter (Winkel mit Dübelschrauben)
        for z in (Z0 + .12, Z0 + BH - .12):
            b(cb(.06, .022, .05, sx * (BW / 2 - .12), -.011, z), 'ev_alu', (.003, 1))
            screw(b, (sx * (BW / 2 - .12), -.0225, z), .0045)
    # Ablage mit Markern und Schwamm
    b(cb(BW * .6, .08, .012, 0, Y - .045, Z0 - .02), 'ev_alu', (.003, 1)); b(cb(BW * .6, .006, .025, 0, Y - .085, Z0 - .008), 'ev_alu')
    for sx in (-1, 1): b(cb(.012, .06, .04, sx * BW * .28, Y - .03, Z0 - .035), 'ev_alu')                       # Konsolen der Ablage
    for i, m in enumerate(('ev_marker_b', 'ev_red', 'ev_marker_g', 'ev_black')):
        x = -.26 + i * .08
        b(cyl(.009, .12, at=(x - .06, Y - .05, Z0 - .004), axis='X', seg=10), 'ev_breaker'); b(cyl(.0095, .03, at=(x + .06, Y - .05, Z0 - .004), axis='X', seg=10), m)
    b(cb(.12, .05, .035, .24, Y - .045, Z0 - .014), 'ev_sponge', (.006, 2)); b(cb(.12, .05, .012, .24, Y - .045, Z0 - .02), 'ev_felt')
    # Magnete in den Ecken (das Spiel legt die eigentlichen Notizen als Textur auf m_board)
    for (x, z, m) in ((-.54, Z0 + .74, 'ev_red'), (.54, Z0 + .74, 'ev_marker_b'), (-.54, Z0 + .06, 'ev_yellow'), (.52, Z0 + .07, 'ev_marker_g')):
        b(cyl(.018, .012, at=(x, Y - .014, z), axis='Y', seg=12), m, (.003, 1))
    b(text('CREW BOARD', .04, at=(0, Y - .0135, Z0 + BH - .05), font=FONT_IMPACT), 'ev_marker_b')
    b.make('p_whiteboard.body', r)
    mark('m_board', (0, Y - .0135, Z0 + BH / 2 - .03), r, w=1.08, h=.62)
    col('p_whiteboard.col_0', r, BW + .06, .06, BH + .06, (0, -.03, Z0 + BH / 2))

# ================================================================ Katzenkorb + Napf
def catbed(r):
    b = B(); R0, R1, Hh = .25, .28, .16
    # Geflecht: senkrechte Staken + versetzte Ringe
    n = 28
    for i in range(n):
        a = 2 * math.pi * i / n; c, s = math.cos(a), math.sin(a)
        b(tube([(R0 * c, R0 * s, .01), (R1 * c, R1 * s, Hh)], .006, 5), 'ev_wicker_d')
    for k in range(7):
        z = .02 + k * .021; rr = R0 + (R1 - R0) * z / Hh
        ring = torus(rr, .011, at=(0, 0, z), seg=36, seg2=5, axis='Z')
        for v in ring.verts: v.co.z += .004 * math.sin(math.atan2(v.co.y, v.co.x) * n / 2 + k * math.pi)
        b(ring, 'ev_wicker' if k % 2 else 'ev_wicker_d')
    b(torus(R1 + .005, .02, at=(0, 0, Hh + .008), seg=36, seg2=7, axis='Z'), 'ev_wicker')      # dicker Randwulst
    b(cyl(R0 + .005, .02, at=(0, 0, 0), seg=28), 'ev_wicker_d')                                  # Boden
    # Kissen mit Karo (Streifen-Auflage)
    cu = lathe([(0, .02), (R0 - .02, .02), (R0 - .005, .045), (R0 - .012, .085), (R0 - .04, .098), (0, .1)], 28); b(cu, 'ev_plaid_r')   # Kissen (Wulst + flache Mulde)
    for i in range(-3, 4):                                                                          # Karo: dünne dunkle Bahnen auf der flachen Oberseite
        L = 2 * math.sqrt(max(0, (R0 - .045) ** 2 - (i * .05) ** 2))
        if L < .04: continue
        b(cb(.007, L, .0015, i * .05, 0, .1), 'ev_plaid_k'); b(cb(L, .007, .0015, 0, i * .05, .1005), 'ev_plaid_k')
    b(torus(R0 - .03, .006, at=(0, 0, .091), seg=28, seg2=4, axis='Z'), 'ev_plaid_k')               # Keder am Kissenrand
    # zusammengeschobene Decke über dem Rand
    bl = loft_x([(-.16, R1 - .02, .14, 0, 0), (-.14, R1 - .02, .14, .06, .025), (0, R1 - .01, .16, .08, .03), (.14, R1 - .02, .14, .06, .025), (.16, R1 - .02, .14, 0, 0)], 10)
    b(bl, 'ev_blanket')
    b.make('p_catbed.body', r)
    mark('m_lie', (0, 0, .11), r)

def catbowl(r):
    b = B()
    # Fischmatte
    fish = prism([(-.22, 0), (-.12, -.11), (.1, -.11), (.16, -.04), (.24, -.12), (.24, .12), (.16, .04), (.1, .11), (-.12, .11)], .006)
    rot(fish, rx=-H); move(fish, (0, 0, .006)); b(fish, 'ev_mat')
    b(cyl(.012, .002, at=(-.16, -.02, .006), seg=10), 'ev_eye_w'); b(cyl(.006, .003, at=(-.16, -.02, .006), seg=8), 'ev_eye_k')
    for sx in (-1, 1):
        cx = sx * .075
        prof = [(.05, .006), (.065, .008), (.072, .045), (.07, .048), (.06, .046), (.046, .014), (0, .013)]
        b(lathe(prof, 22, at=(cx, 0, 0)), 'ev_steel')
    for i in range(26):                                                                         # Trockenfutter links
        a = rnd.uniform(0, 2 * math.pi); rr = rnd.uniform(0, .045)
        k = cb(.012, .012, .008, -.075 + rr * math.cos(a), rr * math.sin(a), .03 + rnd.uniform(0, .01)); rot(k, rz=rnd.uniform(0, 3), c=(-.075 + rr * math.cos(a), rr * math.sin(a), .03)); b(k, 'ev_kibble')
    b(cyl(.058, .002, at=(.075, 0, .034), seg=22), 'ev_water')
    b(text('MEOW', .022, facing='+z', at=(.0, -.093, .0125), font=FONT_IMPACT), 'ev_breaker')
    b.make('p_catbowl.body', r)
    mark('m_food', (-.075, 0, .05), r); mark('m_water', (.075, 0, .05), r)

# ================================================================ Torte
def cake(r):
    b = B()
    b(cyl(.2, .012, at=(0, 0, 0), seg=32), 'ev_gold', (.003, 1))                                  # Tortenplatte
    b(torus(.2, .006, at=(0, 0, .009), seg=32, seg2=5, axis='Z'), 'ev_gold')
    def tier(R, z, h, frost):
        b(cyl(R, h, at=(0, 0, z), seg=32), 'ev_sponge_c')
        b(cyl(R + .004, .012, at=(0, 0, z + h - .004), seg=32), frost, (.004, 2))
        for i in range(18):                                                                     # Glasur-Nasen
            a = 2 * math.pi * i / 18 + rnd.uniform(-.06, .06); L = rnd.uniform(.02, .05)
            dr = ell(.012, .008, L / 2, (0, 0, 0), 6, 4); rot(dr, rz=a); move(dr, ((R + .002) * math.cos(a), (R + .002) * math.sin(a), z + h - L / 2 + .004)); b(dr, frost)
        for i in range(20):                                                                     # Sahnetupfen Rand
            a = 2 * math.pi * i / 20; b(ell(.011, .011, .009, ((R - .012) * math.cos(a), (R - .012) * math.sin(a), z + h + .01), 6, 4), 'ev_frost')
        for i in range(30):                                                                     # Streusel
            a = rnd.uniform(0, 2 * math.pi); rr = rnd.uniform(0, R - .03)
            s = cb(.008, .002, .002, rr * math.cos(a), rr * math.sin(a), z + h + .01); rot(s, rz=rnd.uniform(0, 3), c=(rr * math.cos(a), rr * math.sin(a), z + h)); b(s, rnd.choice(['ev_candle1', 'ev_candle2', 'ev_candle3', 'ev_choc']))
    tier(.17, .012, .09, 'ev_frost_p'); tier(.11, .114, .075, 'ev_frost')
    b(text('HAPPY BDAY', .022, facing='-y', at=(0, -.172, .06), font=FONT_IMPACT, maxw=.2), 'ev_choc')
    flames = []
    for i in range(6):                                                                          # Kerzen mit Spiralstreifen
        a = 2 * math.pi * i / 6 + .3; x, y = .07 * math.cos(a), .07 * math.sin(a); z0 = .2
        b(cyl(.0055, .065, at=(x, y, z0), seg=8), ['ev_candle1', 'ev_candle2', 'ev_candle3'][i % 3])
        for k in range(4): b(torus(.0058, .0012, at=(x, y, z0 + .008 + k * .015), seg=8, seg2=3, axis='Z'), 'ev_frost')
        b(cyl(.0012, .01, at=(x, y, z0 + .065), seg=5), 'ev_wick'); flames.append((x, y, z0 + .08))
    # Teller-Stapel + Tortenheber
    for i in range(4): b(lathe([(.0, .0), (.06, 0), (.09, .012), (.088, .014), (.058, .004), (0, .004)], 22, at=(.32, .05, .02 * 0 + i * .0105)), 'ev_plate')
    sv = cb(.06, .045, .003, -.3, -.02, .003); b(sv, 'ev_steel', (.002, 1)); b(cb(.12, .016, .012, -.39, -.02, .008), 'ev_black', (.004, 2))
    b.make('p_cake.body', r)
    for i, p in enumerate(flames): mark(f'm_flame_{i}', p, r)
    mark('m_top', (0, 0, .2), r)

# ================================================================ Gummihuhn (Ware)
def rubber_chicken(r):
    b = B()
    # Rumpf längs x (Kopf bei +x), liegt auf der Seite: Höhe z klein, Breite y = „Körperhöhe“ des Huhns
    secs = [(-.215, 0, .052, 0, 0), (-.205, 0, .052, .012, .01), (-.18, -.005, .053, .03, .028), (-.13, -.008, .056, .052, .046), (-.07, -.006, .056, .062, .052),
            (-.01, -.002, .055, .058, .05), (.035, .006, .052, .042, .038), (.065, .012, .05, .024, .022), (.1, .016, .049, .017, .017), (.135, .018, .05, .016, .016),
            (.155, .02, .051, .022, .021), (.178, .022, .052, .026, .024), (.198, .022, .052, .02, .02), (.208, .022, .052, 0, 0)]
    body = loft_x(secs, 16)
    for v in body.verts:                                                                          # Gänsehaut: feine Dellen
        v.co.z += .0012 * math.sin(v.co.x * 220) * math.sin(v.co.y * 260)
    b(body, 'ev_chick_y')
    # Schwanzfedern (drei flache Zipfel)
    for i, a in enumerate((-.4, 0, .4)):
        f = ell(.03, .009, .022, (-.225, -.004 + a * .02, .055), 10, 6); rot(f, rz=a * .6, c=(-.205, 0, .055)); b(f, 'ev_chick_d')
    # Flügel (angelegt, oben und unten liegend)
    for sz in (-1, 1):
        w_ = ell(.06, .035, .01, (-.06, -.01, .056 + sz * .05), 12, 6); rot(w_, rz=-.15, c=(-.06, -.01, .056)); b(w_, 'ev_chick_d')
        for k in range(3): b(ell(.012, .006, .004, (-.105 - k * .012, -.018 + k * .006, .056 + sz * .058), 6, 4), 'ev_chick_d')
    # Kamm (5 Zacken) + Kehllappen
    for i in range(5): b(ell(.011, .009, .007, (.172 + i * .009, .045 + .004 * math.sin(i * 1.4), .052), 8, 6), 'ev_chick_r')
    for sz in (-1, 1): b(ell(.012, .016, .006, (.195, -.005, .052 + sz * .006), 8, 6), 'ev_chick_r')
    # Schnabel offen (zwei Kegel)
    up = cyl(.011, .036, at=(.2, .01, .052), axis='X', seg=10, r2=.001); rot(up, rz=.25, c=(.2, .01, .052)); b(up, 'ev_chick_o')
    lo = cyl(.009, .03, at=(.2, .0, .052), axis='X', seg=10, r2=.001); rot(lo, rz=-.35, c=(.2, 0, .052)); b(lo, 'ev_chick_o')
    # Augen (beide Seiten, groß + Lichtpunkt)
    for sz in (-1, 1):
        b(ell(.009, .009, .004, (.178, .022, .052 + sz * .022), 10, 6), 'ev_eye_w')
        b(ell(.005, .005, .003, (.182, .023, .052 + sz * .025), 8, 5), 'ev_eye_k')
    # Beine: Oberschenkel, Lauf, 3 Zehen + Sporn (stehen schräg vom Körper ab)
    for sz in (-1, 1):
        hip = Vector((-.03, -.05, .056 + sz * .018)); knee = hip + Vector((.0, -.04, sz * .01)); ank = knee + Vector((-.012, -.055, sz * .006))
        b(tube([hip, knee], .011, 8), 'ev_chick_y'); b(tube([knee, ank], .0055, 6), 'ev_chick_o')
        for a in (-.6, 0, .6):
            toe = ank + Vector((math.sin(a) * .028, -math.cos(a) * .028 * .6 - .012, sz * .004))
            b(tube([ank, toe], .0035, 5), 'ev_chick_o')
        b(tube([ank, ank + Vector((.012, .006, 0))], .003, 5), 'ev_chick_o')
    # Pfeif-Ventil am Schwanz (schwarzer Ring)
    b(torus(.008, .0022, at=(-.212, 0, .052), seg=12, seg2=4, axis='X'), 'ev_black')
    b.make('x_rubberchicken.body', r)
    col('x_rubberchicken.col_0', r, .42, .13, .1, (0, -.005, .05))

# ================================================================ Eimer (Ware)
def bucket(r):
    b = B(); R0, R1, Hh, T = .125, .155, .29, .006
    outer = [(R0 - .01, 0), (R0, .008), (R0 + (R1 - R0) * .5, Hh * .5), (R1, Hh - .012), (R1 + .012, Hh - .008), (R1 + .012, Hh), (R1 - T, Hh)]
    inner = [(R1 - T, Hh), (R1 - T - .002, Hh - .01), (R0 - T, .012), (0, .012)]
    b(lathe(outer + inner[1:], 28, close_bot=True), 'ev_bucket')
    for z in (.06, .14, .22): rr = R0 + (R1 - R0) * z / Hh + .002; b(torus(rr, .004, at=(0, 0, z), seg=28, seg2=4, axis='Z'), 'ev_bucket_d')
    # Bügel mit Griff, Ösen
    for sx in (-1, 1): b(cb(.012, .03, .03, sx * (R1 + .004), 0, Hh - .03), 'ev_bucket_d', (.004, 1))
    pts = [(-(R1 + .012), 0, Hh - .03)] + [((R1 + .012) * math.cos(math.pi - math.pi * i / 10), 0, Hh - .03 + .17 * math.sin(math.pi * i / 10)) for i in range(1, 10)] + [((R1 + .012), 0, Hh - .03)]
    b(tube(pts, .0035, 6), 'ev_handle')
    b(cyl(.012, .1, at=(-.05, 0, Hh + .14), axis='X', seg=10), 'ev_black', (.003, 1))
    # Etikett (gebogen über 8 Facetten)
    for i in range(8):
        a = -math.pi / 2 - .35 + i * .1; rr = R0 + (R1 - R0) * .5 + .0035
        p_ = cb(.0155, .002, .07, 0, 0, 0); rot(p_, rz=a + H); move(p_, (rr * math.cos(a), rr * math.sin(a), Hh * .5)); b(p_, 'ev_label')
    b(text('BUCKET', .022, at=(0, -(R0 + (R1 - R0) * .5) - .006, Hh * .5 + .012), font=FONT_IMPACT, maxw=.075), 'ev_bucket_d')
    b(text('10 L', .016, at=(0, -(R0 + (R1 - R0) * .5) - .006, Hh * .5 - .016), font=FONT_DIN), 'ev_black')
    b.make('t_bucket.body', r)
    col('t_bucket.col_0', r, 2 * R1, 2 * R1, Hh, (0, 0, Hh / 2))

# ================================================================ Prüfer: Helm + Klemmbrett
def hardhat(r):
    b = B()
    shell = dome(.13, seg=24, rings=8, h=.12); scl(shell, (1, 1.18, 1)); b(shell, 'ev_hat')
    ridge = cb(.03, .27, .02, 0, 0, .115); b(ridge, 'ev_hat', (.008, 2))
    for sx in (-1, 1): b(cb(.012, .2, .012, sx * .05, -.01, .103), 'ev_hat', (.004, 1))
    brim = lathe([(0, 0), (.13, 0), (.15, -.005), (.152, -.002), (.132, .006), (0, .006)], 24); scl(brim, (1, 1.2, 1)); move(brim, (0, 0, 0)); b(brim, 'ev_hat')
    peak = ell(.08, .06, .01, (0, -.16, .0), 14, 6); b(peak, 'ev_hat')
    b(torus(.11, .006, at=(0, 0, .02), seg=24, seg2=4, axis='Z'), 'ev_strap')                     # Innenausstattung
    for a in range(4): b(cb(.015, .2, .004, 0, 0, .07), 'ev_strap'); rot(b.p[-1][0], rz=a * math.pi / 4)
    st = cb(.09, .002, .05, 0, -.138, .07); rot(st, rx=-.35, c=(0, -.138, .07)); b(st, 'ev_breaker')
    b(text('SAFETY', .02, at=(0, -.141, .07), font=FONT_IMPACT, maxw=.08), 'ev_red')
    b.make('p_hardhat.body', r)

def clipboard(r):
    b = B()
    b(cb(.23, .32, .006, .115, 0, .003), 'ev_board_w', (.003, 1))                                 # Platte (liegt in x-y, Griff an x = 0)
    for i in range(3): b(cb(.21, .28, .0012, .12 + i * .002, -.012 - i * .003, .007 + i * .0012), 'ev_paper')
    for i in range(9):                                                                             # Prüfliste: Kästchen + Zeilen
        y = .09 - i * .026
        b(cb(.012, .012, .0008, .035, y, .0108), 'ev_black'); b(cb(.14, .0025, .0008, .13, y, .0108), 'ev_black')
        if i % 3 != 1: ck = cb(.016, .003, .0008, .035, y, .0112); rot(ck, rz=.7, c=(.035, y, .011)); b(ck, 'ev_red')
    b(cb(.11, .045, .02, .115, .14, .012), 'ev_chrome', (.003, 1))                                 # Klemme
    b(cyl(.006, .1, at=(.065, .16, .02), axis='X', seg=8), 'ev_chrome')
    b(cyl(.004, .14, at=(.2, -.05, .015), axis='Y', seg=8), 'ev_marker_b'); b(cyl(.0042, .02, at=(.2, -.12, .015), axis='Y', seg=8), 'ev_chrome')
    b(tube([(.2, .09, .015), (.215, .13, .012), (.17, .15, .015)], .0012, 4), 'ev_black')
    b.make('p_clipboard.body', r)

# ================================================================ Aufbau
clear_scene()
ROOTS, MOVERS = [], []
r = root('p_fusebox', kind='fusebox'); MOVERS += fusebox(r); ROOTS.append(r)
r = root('p_emerg', kind='emerg'); emerg(r); ROOTS.append(r)
r = root('p_radio', kind='radio'); MOVERS += radio(r); ROOTS.append(r)
r = root('p_whiteboard', kind='whiteboard'); whiteboard(r); ROOTS.append(r)
r = root('p_catbed', kind='catbed'); catbed(r); ROOTS.append(r)
r = root('p_catbowl', kind='catbowl'); catbowl(r); ROOTS.append(r)
r = root('p_cake', kind='cake'); cake(r); ROOTS.append(r)
r = root('x_rubberchicken', kind='ware'); rubber_chicken(r); ROOTS.append(r)
r = root('t_bucket', kind='ware'); bucket(r); ROOTS.append(r)
r = root('p_hardhat', kind='prop'); hardhat(r); ROOTS.append(r)
r = root('p_clipboard', kind='prop'); clipboard(r); ROOTS.append(r)

POS = {'p_fusebox': (0, 0, 0), 'p_emerg': (1.0, 0, 2.0), 'p_radio': (1.0, -.6, 0), 'p_whiteboard': (3.0, 0, 0), 'p_catbed': (-1.2, -.6, 0), 'p_catbowl': (-1.2, -1.3, 0),
       'p_cake': (1.8, -.9, 0), 'x_rubberchicken': (.3, -1.2, 0), 't_bucket': (-.4, -1.4, 0), 'p_hardhat': (2.4, -1.4, 0), 'p_clipboard': (2.8, -1.6, 0)}
for r in ROOTS: r.location = POS[r.name]
for r in ROOTS:
    k = r.get('kind')
    bake_asset(r, .06 if k in ('ware', 'prop', 'radio', 'cake', 'catbowl') else .2, strength=.55)
for i, r in enumerate(ROOTS):
    for o in _desc(r):
        if o.type != 'MESH' or o.get('col'): continue
        wear(o, bottom=.12 if r.get('kind') in ('fusebox', 'whiteboard') else .03, seed=i + 11, amount=.16 if r.get('kind') not in ('cake', 'ware') else .06)
for r in ROOTS: r.location = (0, 0, 0)
export_lib(ROOTS, 'events_hall')
for r in ROOTS:
    tris = sum(len(p.vertices) - 2 for o in _desc(r) if o.type == 'MESH' and not o.get('col') for p in o.data.polygons)
    print(f'TRIS {r.name}: {tris}')
for r in ROOTS: r.location = POS[r.name]
for o in bpy.data.objects:
    if o.get('col'): o.hide_render = True

if not QUICK:
    gb = bmesh.new(); bmesh.ops.create_grid(gb, x_segments=1, y_segments=1, size=60); g = obj('_prev_ground', gb, 'concrete'); g['nogame'] = 1
    ca = g.data.color_attributes.new('AO', 'BYTE_COLOR', 'CORNER')
    for d in ca.data: d.color = (1, 1, 1, 1)
    preview('evhall-all', (1.0, -5.2, 2.4), (1.0, 0, .9), lens=34)
    preview('evhall-fusebox', (.4, -1.2, 1.7), (0, -.1, 1.5), lens=40)
    door = bpy.data.objects['p_fusebox.door']; door.rotation_euler.z = -1.9; bpy.data.objects['p_fusebox.lever'].rotation_euler.x = -2.6
    preview('evhall-fusebox-open', (.9, -1.6, 1.75), (0, -.1, 1.5), lens=40)
    preview('evhall-small', (.6, -2.6, .7), (.6, -1.3, .1), lens=45)
    preview('evhall-radio', (1.2, -1.3, .45), (1.0, -.6, .15), lens=45)
    preview('evhall-cat', (-1.0, -2.3, .8), (-1.2, -1.0, .05), lens=45)
    preview('evhall-chicken', (.5, -1.7, .35), (.3, -1.2, .05), lens=50)
