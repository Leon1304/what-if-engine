# Crate & Caliber – Modelle für die Zufallsereignisse „Laden & Unterwelt“ (crate/EVENTS.md, Spiel: crate/js/events.js) → crate/assets/events.glb
#   /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python crate/blender/b_events.py [-- --nopreview]
#   danach (aus crate/): node tools/compress.mjs assets/events.glb
#
# 1) Kleidung/Requisiten für Sonderkunden (Wurzeln acc_<name>, Prop attach = Körperteil hips|torso|head|forearm_l|forearm_r):
#    Geometrie liegt im FIGUREN-RAUM von people.glb/staff.glb (Ruhepose, Blick −y, z oben, rechte Hand bei x −0,248), die Wurzel im Ursprung.
#    Das Spiel (people.js dress) hängt die Gruppe an das Körperteil und verschiebt sie um dessen Ruhelage → läuft mit Gang und Posen mit.
#    Gelenke wie b_staff.py: NECK (0, .008, 1.452), Hand rechts (−.248, −.046, .827), links (.248, −.046, .827), Kopf oben ≈ 1.79.
# 2) p_uvlamp  UV-Prüflampe für die Ladentheke (Ursprung Mitte unten, Bedienseite −y): Sockel mit Schublade, Bügel mit UV-Röhre
#    (Material ev_uv_tube leuchtet, das Spiel schaltet es), Reflektor, Kippschalter, Leuchtdiode (ev_led), Netzkabel. Marken m_note (Schein unter der Lampe),
#    m_led. Kollision: ein col-Quader.
# 3) ev_cash   Geldbündel (6 Scheine, Banderole), Kind ev_cash.strip (Prop part = strip: Sicherheitsstreifen, leuchtet unter UV, fehlt bei Blüten).
# 4) ev_bucket Eimer mit Wasser, Schwamm und Bürste (Graffiti abwaschen). Ursprung Mitte unten.
# 5) ev_van    Kastenwagen des Schwarzhändlers (Front +x, Boden z = 0): Hecktüren als Teile door_l/door_r (Drehpunkt am Scharnier, Achse z,
#    geschlossen in Ruhelage), Räder wheel_0..3, Laderaum innen mit Regalen und Kisten, Hängelampe (ev_van_lamp leuchtet).
#    Marken m_goods_0..5 (Warenplätze, Props w/d), m_dealer (Standplatz Händler hinten rechts), m_drop (gekaufte Ware landet hier),
#    m_rear (Mitte Heckkante), light_in (Innenlicht). Kollision: col-Quader Kabine/Laderaum (Türen ohne).
import os
_STAFF = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'b_staff.py')
_SRC = open(_STAFF).read(); _CUT = '\nclear_scene()\nFIG = {}'
assert _CUT in _SRC, 'b_staff.py: Marke „clear_scene(); FIG = {}“ fehlt'
exec(compile(_SRC[:_SRC.index(_CUT)], _STAFF, 'exec'))
clear_scene()
PI = math.pi
NOPREV = '--nopreview' in ARGS

PAL.update({
    'ev_felt':      ('#6b4a7a', .95, 0),     # Filzhut der Oma (pflaume)
    'ev_felt_d':    ('#4e3459', .95, 0),
    'ev_ribbon':    ('#2c2433', .6, 0),
    'ev_petal':     ('#e88aa8', .8, 0),
    'ev_petal_c':   ('#f3d36b', .7, 0),
    'ev_pearl':     ('#f1ece0', .2, .1),
    'ev_wire':      ('#b8954a', .3, .9),     # Brillengestell gold
    'ev_lens':      ('#cfe3ea', .05, 0),
    'ev_bag':       ('#7a2f2a', .45, 0),     # Lackleder-Handtasche
    'ev_bag_d':     ('#561f1b', .5, 0),
    'ev_cane':      ('#4b2e1c', .45, 0),
    'ev_rubber':    ('#232426', .85, 0),
    'ev_mask':      ('#3a3f36', .7, 0),      # Gasmaske (oliv-grau Gummi)
    'ev_mask_d':    ('#24271f', .75, 0),
    'ev_filter':    ('#6d6f4a', .5, .3),
    'ev_glass_k':   ('#1c262c', .08, .3),
    'ev_pack':      ('#5b6238', .85, 0),     # Rucksack oliv
    'ev_pack_d':    ('#434a28', .85, 0),
    'ev_strap':     ('#2b2d24', .8, 0),
    'ev_roll':      ('#2f5f7a', .85, 0),     # Isomatte
    'ev_pot':       ('#a9adb2', .35, .8),
    'ev_orange':    ('#e06a1f', .6, 0),
    'ev_bandana':   ('#b3262b', .85, 0),
    'ev_gold':      ('#d9a93a', .28, 1.0),
    'ev_mirror':    ('#7b8a99', .05, .95),   # verspiegelte Gläser
    'ev_bowler':    ('#1d1c1f', .55, 0),
    'ev_bucket_h':  ('#b6a57a', .9, 0),      # Fischerhut khaki
    'ev_cam':       ('#1b1c1e', .5, .2),
    'ev_cam_l':     ('#2b2e33', .35, .5),
    'ev_board':     ('#9b7346', .7, 0),      # Klemmbrett
    'ev_paper':     ('#f2efe6', .9, 0),
    'ev_ink':       ('#3a4f8a', .8, 0),
    'ev_steel':     ('#9aa0a6', .3, .85),
    'ev_steel_d':   ('#5c6167', .4, .8),
    'ev_plume':     ('#c42a2a', .9, 0),
    'ev_card':      ('#c8a46a', .85, 0),     # Pappschild
    'ev_tape':      ('#b8bcbf', .5, .2),     # Klebeband
    'ev_phone':     ('#141518', .25, .3),
    'ev_screen':    ('#7fd0ff', .3, 0),
    'ev_ring':      ('#fff4e0', .4, 0),      # Ringlicht (leuchtet)
    'ev_earp':      ('#d8c6b0', .5, 0),      # Ohrhörer hautfarben
    'ev_coil':      ('#e9e2d4', .45, 0),
    'ev_radio':     ('#25282c', .55, .1),
    'ev_led_r':     ('#ff3020', .4, 0),
    'ev_tag':       ('#f6f1e2', .9, 0),
    'ev_tag_r':     ('#d03a2e', .7, 0),
    'ev_felt_k':    ('#232023', .7, 0),      # Fedora
    'ev_cigar':     ('#6a4325', .8, 0),
    'ev_ash':       ('#a7a39c', .95, 0),
    'ev_ember':     ('#ff6a1c', .5, 0),
    'ev_cap':       ('#1f3f74', .8, 0),
    'ev_cap_w':     ('#eeeae0', .8, 0),
    'ev_nylon':     ('#202225', .6, 0),      # Bauchtasche
    'ev_case_k':    ('#18191b', .4, .2),     # Aktenkoffer
    'ev_mat':       ('#7d4ea8', .9, 0),      # Yogamatte
    'ev_mug':       ('#f1efe8', .35, 0),
    'ev_mug_r':     ('#c63a2f', .4, 0),
    'ev_coffee':    ('#3b2414', .2, 0),
    # UV-Lampe
    'ev_uv_body':   ('#e2e0da', .45, 0),
    'ev_uv_dark':   ('#2a2c30', .55, .1),
    'ev_uv_tube':   ('#9b6bff', .3, 0),
    'ev_uv_refl':   ('#c9ccd2', .15, .95),
    'ev_led':       ('#3be06a', .4, 0),
    'ev_uv_label':  ('#5a2bd1', .6, 0),
    # Geld
    'ev_note':      ('#9cbf8a', .85, 0),
    'ev_note_d':    ('#6f9460', .85, 0),
    'ev_note_l':    ('#d6e6c8', .85, 0),
    'ev_band':      ('#d8c48a', .8, 0),
    'ev_uv_strip':  ('#7bffb0', .4, 0),
    # Eimer
    'ev_zinc':      ('#a3a8ab', .35, .85),
    'ev_water':     ('#5f8fa6', .05, 0),
    'ev_sponge':    ('#f2c12e', .95, 0),
    'ev_scour':     ('#2f8a3e', .95, 0),
    'ev_brush':     ('#c43b2a', .6, 0),
    'ev_bristle':   ('#e8d9a8', .9, 0),
    # Lieferwagen
    'ev_van':       ('#d9d6cc', .45, .25),   # verblichenes Weiß
    'ev_van_d':     ('#b9b5a8', .5, .2),
    'ev_rust':      ('#7a4a2c', .9, .1),
    'ev_trim':      ('#1b1c1e', .65, .1),
    'ev_glass':     ('#2a3640', .08, .45),
    'ev_head':      ('#f3efe0', .12, 0),
    'ev_tail':      ('#b3161b', .25, 0),
    'ev_amber':     ('#ef8a1d', .3, 0),
    'ev_ply':       ('#b48a58', .8, 0),      # Sperrholz Laderaum
    'ev_ply_d':     ('#8a6640', .85, 0),
    'ev_shelf':     ('#4a5058', .5, .6),
    'ev_van_lamp':  ('#ffd89a', .4, 0),
    'ev_duffel':    ('#1e2a22', .85, 0),
    'ev_crate':     ('#6a5a3a', .8, 0),
    'ev_sticker':   ('#2c78b8', .6, 0),
    'ev_plate':     ('#f1efe6', .5, 0),
    'ev_text_k':    ('#16171a', .6, 0),
    'ev_seat':      ('#33302d', .85, 0),
    'ev_tire':      ('#1b1c1e', .92, 0),
    'ev_rim':       ('#7d8288', .4, .8),
    'ev_curtain':   ('#5a2a2a', .95, 0),
})
EMIT.update({'ev_uv_tube': 3.5, 'ev_led': 2.0, 'ev_ring': 2.5, 'ev_ember': 3.0, 'ev_screen': 1.6, 'ev_head': 1.6, 'ev_tail': 1.2, 'ev_van_lamp': 3.0, 'ev_led_r': 1.5})
ALPHA.update({'ev_lens': .35, 'ev_water': .75})

ROOTS = []
# ---------------------------------------------------------------- Hilfen
class K:
    """Sammelt Meshes eines Teils; done() fügt sie zu einem Objekt (Ursprung = pivot) unter parent zusammen."""
    def __init__(s): s.o = []
    def __call__(s, bm, mat, bev=None, sharp=None):
        if sharp is None: sharp = 50 if id(bm) in HARD else 180
        HARD.discard(id(bm)); s.o.append(obj('_k', bm, mat, bev=bev, sharp=sharp)); return s
    def done(s, name, parent, pivot=(0, 0, 0), **props):
        o = join(s.o, name); s.o = []; pv = Vector(pivot)
        o.data.transform(Matrix.Translation(-pv)); o.parent = parent; o.location = pv - wpos(parent)
        for kk, v in props.items(): o[kk] = v if isinstance(v, (int, float, str)) else json.dumps(v)
        return o
def wpos(o):
    p = Vector()
    while o: p += o.location; o = o.parent
    return p
def hard(bm): HARD.add(id(bm)); return bm
def BX(x0, x1, y0, y1, z0, z1): return hard(box(abs(x1 - x0), abs(y1 - y0), abs(z1 - z0), at=((x0 + x1) / 2, (y0 + y1) / 2, min(z0, z1))))
def CY(r_, L, c, axis='Z', seg=12, r2=None):
    AXV = {'X': Vector((1, 0, 0)), 'Y': Vector((0, 1, 0)), 'Z': Vector((0, 0, 1))}
    return hard(cyl(r_, L, at=tuple(Vector(c) - AXV[axis] * L / 2), seg=seg, r2=r2, axis=axis))
def rod(p, q, r_, seg=6):
    p, q = Vector(p), Vector(q); d = q - p; bm = cyl(r_, d.length, seg=seg)
    t = d.normalized(); a = Vector((0, 0, 1)) if abs(t.z) < .95 else Vector((1, 0, 0)); a = (a - t * a.dot(t)).normalized(); b = a.cross(t)
    bmesh.ops.transform(bm, matrix=Matrix((b, a, t)).transposed().to_4x4(), verts=bm.verts)
    return hard(move(bm, p))
def ering(cx, cy_, z, rx, ry, n=16, t0=-PI / 2, ryb=None):
    """Ellipsen-Ring (vorn ry, hinten ryb) bei Höhe z."""
    out = []
    for i in range(n):
        t = t0 + 2 * PI * i / n; s_ = math.sin(t)
        out.append(Vector((cx + rx * math.cos(t), cy_ + (ry if s_ < 0 or ryb is None else ryb) * s_, z)))
    return out
def tube(rings):
    """Geschlossener Ringkörper (Profil um die Achse): rings[0] … rings[-1] … zurück zu rings[0]."""
    bm = bmesh.new(); vs = [[bm.verts.new(p) for p in r] for r in rings]; n = len(vs[0])
    for a, b in zip(vs, vs[1:] + vs[:1]):
        for i in range(n): bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return bm
def headring(z, off, n=18): return [HEAD.pt(z, -PI / 2 + 2 * PI * i / n, off) for i in range(n)]
def torring(z, off, n=18, sc=1.0): return [TOR.pt(z, -PI / 2 + 2 * PI * i / n, off) * 1.0 for i in range(n)]
def arc_pts(c, r, a0, a1, n, plane='XZ'):
    c = Vector(c); out = []
    for i in range(n):
        a = a0 + (a1 - a0) * i / (n - 1)
        out.append(c + (Vector((math.cos(a) * r, 0, math.sin(a) * r)) if plane == 'XZ' else Vector((0, math.cos(a) * r, math.sin(a) * r)) if plane == 'YZ' else Vector((math.cos(a) * r, math.sin(a) * r, 0))))
    return out
def plate_pts(pts2, depth, axis='Y', at=0.0):
    """Flache Form aus 2D-Umriss: axis Y → Punkte (x, z) bei y=at, Dicke nach +y; axis X → Punkte (y, z) bei x=at, Dicke nach +x."""
    bm = bmesh.new()
    if axis == 'Y': vs = [bm.verts.new((x, at, z)) for x, z in pts2]
    else: vs = [bm.verts.new((at, y, z)) for y, z in pts2]
    f = bm.faces.new(vs); ex = bmesh.ops.extrude_face_region(bm, geom=[f])
    d = Vector((0, depth, 0)) if axis == 'Y' else Vector((depth, 0, 0))
    bmesh.ops.translate(bm, vec=d, verts=[v for v in ex['geom'] if isinstance(v, bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return hard(bm)
_FONTS = {}
def font():
    if 'f' not in _FONTS:
        p = next((x for x in ('/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf', '/System/Library/Fonts/Supplemental/Impact.ttf') if os.path.exists(x)), None)
        _FONTS['f'] = bpy.data.fonts.load(p) if p else None
    return _FONTS['f']
def text_bm(body_, size, maxw=None):
    """Flacher Text, Vorderseite −y (hochkant), Mitte im Ursprung."""
    cu = bpy.data.curves.new('_txt', 'FONT'); cu.body = body_; cu.size = size; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
    f = font()
    if f: cu.font = f
    cu.resolution_u = 2; cu.extrude = .0012
    o = bpy.data.objects.new('_txt', cu); bpy.context.scene.collection.objects.link(o)
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
    bpy.data.objects.remove(o); bpy.data.curves.remove(cu)
    bm = bmesh.new(); bm.from_mesh(me); bpy.data.meshes.remove(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    if maxw and bm.verts:
        xs = [v.co.x for v in bm.verts]; w = max(xs) - min(xs)
        if w > maxw: bmesh.ops.scale(bm, vec=(maxw / w, maxw / w, 1), verts=bm.verts)
    bmesh.ops.rotate(bm, cent=(0, 0, 0), matrix=Matrix.Rotation(PI / 2, 3, 'X'), verts=bm.verts)
    return hard(bm)
def rotm(bm, m, c=(0, 0, 0)): bmesh.ops.rotate(bm, cent=c, matrix=m, verts=bm.verts); return bm
def acc(name, attach, **props):
    r = root('acc_' + name, attach=attach, **props); ROOTS.append(r); return r

HAND_R = Vector((-.248, -.046, .827)); HAND_L = Vector((.248, -.046, .827))
HEADC = Vector((0, -.004, 1.64))

# ================================================================ 1) Kleidung / Requisiten
# ---- Filzhut der Oma (Glocke mit Krempe, Band, Filzblume, Hutnadel)
def b_hat_cloche():
    r = acc('hat_cloche', 'head'); k = K(); off = .034
    crown = [headring(1.700, off), headring(1.735, off + .002), headring(1.765, off + .004), headring(1.790, off + .002)]
    k(loft_rings(crown, None, Vector((0, .01, 1.842))), 'ev_felt')
    lo = [p + Vector((0, 0, -.002)) for p in headring(1.700, off + .002)]
    mid = [HEAD.pt(1.69, -PI / 2 + 2 * PI * i / 18, off + .045) - Vector((0, 0, .018)) for i in range(18)]
    out = [HEAD.pt(1.69, -PI / 2 + 2 * PI * i / 18, off + .07) - Vector((0, 0, .04)) for i in range(18)]
    out2 = [p + Vector((0, 0, -.008)) for p in out]; mid2 = [p + Vector((0, 0, -.01)) for p in mid]; lo2 = [p + Vector((0, 0, -.012)) for p in lo]
    k(tube([lo, mid, out, out2, mid2, lo2]), 'ev_felt_d')
    k(tube([[p + Vector((0, 0, dz)) for p in headring(1.712, off + .004 + e)] for dz, e in ((0, 0), (0, .004), (.022, .004), (.022, 0))]), 'ev_ribbon')
    fc = HEAD.ps(1.726, -PI / 2 + .9, off + .012)
    for j in range(6):
        a = 2 * PI * j / 6; d = Vector((math.cos(a) * .022, 0, math.sin(a) * .022))
        m = face_to(HEAD.nrm(1.72, -PI / 2 + .9)); k(ell(fc + (m @ d), (.014, .006, .009), 8, 4, m @ Matrix.Rotation(a, 4, 'Y')), 'ev_petal')
    k(ell(fc + face_to(HEAD.nrm(1.72, -PI / 2 + .9)) @ Vector((0, -.006, 0)), (.01, .006, .01), 8, 4), 'ev_petal_c')
    k(rod(HEAD.ps(1.76, PI / 2 - .5, off + .03), HEAD.ps(1.74, PI / 2 + .1, off + .03), .0016, 5), 'ev_steel')
    k(ell(HEAD.ps(1.76, PI / 2 - .5, off + .03), (.006, .006, .006), 6, 4), 'ev_pearl')
    k.done('acc_hat_cloche.body', r)

# ---- runde Drahtbrille
def b_glasses_round(name='glasses_round', mat='ev_wire', lens='ev_lens'):
    r = acc(name, 'head'); k = K()
    for s in (1, -1):
        te = -PI / 2 + s * .40; n = HEAD.nrm(1.645, te); c = HEAD.ps(1.645, te, .024); m = face_to(n)
        k(mv(xf(torus(.021, .0021, seg=14, seg2=4, axis='Y'), m), c), mat)
        k(mv(xf(cy(.0205, .0015, seg=14, m=Matrix.Rotation(PI / 2, 4, 'X')), m), c), lens)
        ea = HEAD.pt(1.648, 0 if s > 0 else PI)
        k(sweep([HEAD.ps(1.648, -PI / 2 + s * .64, .02), ea + Vector((s * .012, -.02, 0)), ea + Vector((s * .012, .012, -.012))], [.0018] * 3, n=4), mat)
        k(ell(ea + Vector((s * .012, .014, -.014)), (.003, .006, .004), 5, 3), 'ev_rubber')
    k(sweep([HEAD.ps(1.652 + .004 * (1 - u * u), -PI / 2 + u * .17, .028) for u in (-1, -.5, 0, .5, 1)], [.0018] * 5, n=4), mat)
    k.done(f'acc_{name}.body', r)

# ---- Perlenkette
def b_pearls():
    r = acc('pearls', 'torso'); k = K(); n = 26
    for i in range(n):
        u = i / (n - 1); t = -PI / 2 - 1.35 + 2.7 * u; sag = .05 * math.sin(PI * u) ** 1.5
        p = TOR.ps(1.428 - sag, t, .03 + .012 * math.sin(PI * u))
        k(ell(p, (.0068, .0068, .0068), 8, 5), 'ev_pearl')
    k(ell(TOR.ps(1.37, -PI / 2, .045), (.009, .006, .011), 8, 5), 'ev_gold')
    k.done('acc_pearls.body', r)

# ---- Handtasche (linke Hand)
def b_handbag():
    r = acc('handbag', 'forearm_l'); k = K(); h = HAND_L + Vector((.012, 0, -.01)); top = h.z - .1
    prof = [(-.12, 0), (.12, 0), (.105, .17), (-.105, .17)]
    # Taschenkörper: Umriss in y-z-Ebene (Tasche hängt seitlich, Breite entlang y)
    body = plate_pts([(h.y + y, top - .18 + z) for y, z in prof], .085, 'X', h.x - .0425)
    k(body, 'ev_bag', bev=(.012, 2))
    k(BX(h.x - .045, h.x + .045, h.y - .108, h.y + .108, top - .012, top - .002), 'ev_bag_d', bev=(.003, 1))
    k(CY(.009, .012, Vector((h.x - .046, h.y, top - .04)), 'X', seg=10), 'ev_gold')
    k(BX(h.x - .05, h.x - .044, h.y - .02, h.y + .02, top - .07, top - .03), 'ev_gold', bev=(.002, 1))
    for s in (1, -1):
        pts = [Vector((h.x + s * .02, h.y + dy, top + dz)) for dy, dz in ((-.07, 0), (-.05, .06), (-.015, .095), (.015, .095), (.05, .06), (.07, 0))]
        k(sweep(pts, [.0055] * 6, n=6), 'ev_bag_d')
    for y in (-.09, .09):
        for z in (top - .175, top - .02): k(ell(Vector((h.x, h.y + y, z)), (.046, .008, .008), 6, 3), 'ev_gold')
    k.done('acc_handbag.body', r)

# ---- Gehstock (rechte Hand)
def b_cane():
    r = acc('cane', 'forearm_r'); k = K(); h = HAND_R + Vector((-.005, 0, .0))
    hook = [h + Vector((0, -.06 * math.sin(a), .045 * math.cos(a) - .0)) for a in [i * PI / 7 for i in range(8)]]
    hook = [h + Vector((0, .055 - .055 * math.cos(a), .05 * math.sin(a))) for a in [PI * i / 8 for i in range(9)]]
    shaft = [h + Vector((0, 0, 0)), h + Vector((0, -.02, -.4)), Vector((h.x, h.y - .04, .03))]
    k(sweep([hook[-1] + Vector((0, .0, -.0))] + hook[::-1][1:] + [Vector((h.x, h.y - .01, h.z - .2)), Vector((h.x, h.y - .03, .45)), Vector((h.x, h.y - .045, .04))], [.0105] * 12, n=8), 'ev_cane')
    k(CY(.013, .035, Vector((h.x, h.y - .045, .02)), 'Z', seg=10), 'ev_rubber', bev=(.003, 1))
    k(torus(.0118, .0035, at=(h.x, h.y - .044, .045), seg=10, seg2=4, axis='Z'), 'ev_gold')
    k(torus(.0112, .003, at=(h.x, h.y - .002, h.z - .06), seg=10, seg2=4, axis='Z'), 'ev_gold')
    k.done('acc_cane.body', r)

# ---- Gasmaske (Prepper)
def b_gasmask():
    r = acc('gasmask', 'head'); k = K(); off = .03
    k(patch(HEAD, -PI / 2 - 1.05, -PI / 2 + 1.05, 12, 1.535, lambda t: 1.712 - .02 * abs(t + PI / 2), 5, off, lip=.008), 'ev_mask')
    for s in (1, -1):
        te = -PI / 2 + s * .40; n = HEAD.nrm(1.655, te); c = HEAD.ps(1.655, te, off + .012); m = face_to(n)
        k(mv(xf(torus(.026, .0055, seg=16, seg2=5, axis='Y'), m), c), 'ev_mask_d')
        k(mv(xf(cy(.024, .004, seg=16, m=Matrix.Rotation(PI / 2, 4, 'X')), m), c + n * .002), 'ev_glass_k')
    fc = HEAD.ps(1.575, -PI / 2, off + .02); nn = HEAD.nrm(1.575, -PI / 2); m = face_to(nn) @ Matrix.Rotation(-.35, 4, 'X')
    k(mv(xf(cy(.032, .034, seg=14, m=Matrix.Rotation(PI / 2, 4, 'X')), m), fc + Vector((0, -.012, -.01))), 'ev_mask_d')
    k(mv(xf(cy(.041, .052, seg=16, m=Matrix.Rotation(PI / 2, 4, 'X')), m), fc + Vector((0, -.048, -.026))), 'ev_filter', bev=(.004, 1))
    for j in range(4): k(mv(xf(torus(.0415, .0025, seg=16, seg2=3, axis='Y'), m), fc + Vector((0, -.03 - j * .011, -.017 - j * .0045))), 'ev_mask_d')
    for s in (1, -1):
        k(mv(xf(cy(.012, .02, seg=10, m=Matrix.Rotation(PI / 2, 4, 'X')), face_to(HEAD.nrm(1.58, -PI / 2 + s * .75))), HEAD.ps(1.58, -PI / 2 + s * .75, off + .01)), 'ev_mask_d')
    for z0, z1 in ((1.66, 1.70), (1.58, 1.555)):
        pts = [HEAD.ps(z0 + (z1 - z0) * abs(math.sin(t)) * 0, t, off + .016) for t in [-PI / 2 + .95 + (2 * PI - 1.9) * i / 10 for i in range(11)]]
        k(sweep(pts, [(.009, .002)] * 11, n=4, ref=(0, 0, 1)), 'ev_strap')
    k.done('acc_gasmask.body', r)

# ---- großer Rucksack (Prepper)
def b_backpack():
    r = acc('backpack', 'torso'); k = K(); y0 = .135
    k(BX(-.17, .17, y0, y0 + .22, 1.0, 1.52), 'ev_pack', bev=(.04, 3))
    k(BX(-.175, .175, y0 + .02, y0 + .23, 1.5, 1.58), 'ev_pack_d', bev=(.03, 2))                       # Deckeltasche
    k(BX(-.12, .12, y0 + .215, y0 + .27, 1.06, 1.3), 'ev_pack_d', bev=(.025, 2))                       # Fronttasche
    for s in (1, -1):
        k(BX(s * .17 - .045, s * .17 + .045, y0 + .03, y0 + .19, 1.05, 1.27), 'ev_pack_d', bev=(.02, 2))   # Seitentaschen
        k(sweep([Vector((s * .11, y0 + .01, 1.47)), TOR.ps(1.43, -PI / 2 + s * 1.15, .03) + Vector((0, 0, .03)), TOR.ps(1.3, -PI / 2 + s * .62, .03), TOR.ps(1.12, -PI / 2 + s * .7, .028), Vector((s * .15, y0 + .01, 1.05))], [(.028, .006)] * 5, n=6, ref=(0, 1, 0)), 'ev_strap')
        k(CY(.012, .02, Vector((s * .13, y0 + .23, 1.2)), 'Y', seg=8), 'ev_steel')
    k(sweep([TOR.ps(1.27, -PI / 2 - .62, .04), TOR.ps(1.275, -PI / 2, .055), TOR.ps(1.27, -PI / 2 + .62, .04)], [(.012, .004)] * 3, n=5), 'ev_strap')   # Brustgurt
    k(CY(.075, .46, Vector((0, y0 + .11, 1.64)), 'X', seg=14), 'ev_roll', bev=(.01, 1))                  # Isomatte
    for x in (-.15, .15): k(torus(.077, .006, at=(x, y0 + .11, 1.64), seg=14, seg2=4, axis='X'), 'ev_strap')
    k(CY(.07, .1, Vector((.0, y0 + .3, 1.18)), 'Y', seg=14), 'ev_pot', bev=(.004, 1))                     # Kochtopf
    k(torus(.06, .004, at=(0, y0 + .35, 1.18), seg=14, seg2=4, axis='Y'), 'ev_steel_d')
    k(rod((0, y0 + .26, 1.25), (0, y0 + .26, 1.32), .004), 'ev_steel_d')
    k(rod((.19, y0 + .09, 1.52), (.24, y0 + .1, 1.98), .006), 'ev_steel_d')                              # Fahnenstange
    k(plate_pts([(.24 + x, 1.97 + z) for x, z in ((.0, 0), (.16, -.02), (.15, -.1), (0, -.09))], .004, 'Y', y0 + .1), 'ev_orange')   # Wimpel
    for z in (1.12, 1.36): k(BX(-.13, .13, y0 + .215, y0 + .235, z, z + .022), 'ev_strap')
    k.done('acc_backpack.body', r)

# ---- Stirnband / Bandana (Möchtegern-Actionheld, Yogalehrerin umgefärbt)
def b_bandana():
    r = acc('bandana', 'head'); k = K(); off = .012
    rings = [[p + Vector((0, 0, dz)) for p in headring(1.70, off + e, 22)] for dz, e in ((-.016, 0), (-.016, .006), (.016, .006), (.016, 0))]
    k(tube(rings), 'ev_bandana')
    kb = HEAD.ps(1.70, PI / 2, off + .012)
    k(ell(kb, (.018, .014, .016), 8, 5), 'ev_bandana')
    for s in (1, -1):
        k(sweep([kb + Vector((s * .008, .006, 0)), kb + Vector((s * .03, .03, -.06)), kb + Vector((s * .045, .045, -.13))], [(.016, .004), (.014, .004), (.009, .003)], n=5, ref=(0, 1, 0)), 'ev_bandana')
    k.done('acc_bandana.body', r)

# ---- Pilotenbrille (verspiegelt)
def b_aviators():
    r = acc('aviators', 'head'); k = K()
    for s in (1, -1):
        te = -PI / 2 + s * .41; n = HEAD.nrm(1.642, te); c = HEAD.ps(1.642, te, .026); m = face_to(n) @ Matrix.Rotation(s * .15, 4, 'Y')
        k(mv(xf(ell(Vector(), (.029, .005, .023), 10, 3), m), c + Vector((0, 0, -.004))), 'ev_mirror')
        k(mv(xf(torus(.028, .0018, seg=14, seg2=3, axis='Y'), m @ Matrix.Diagonal((1, 1, .82, 1))), c + Vector((0, 0, -.003))), 'ev_gold')
        ea = HEAD.pt(1.65, 0 if s > 0 else PI)
        k(sweep([HEAD.ps(1.652, -PI / 2 + s * .7, .02), ea + Vector((s * .012, -.02, 0)), ea + Vector((s * .012, .012, -.012))], [.0018] * 3, n=4), 'ev_gold')
    for dz in (.0, .016): k(sweep([HEAD.ps(1.645 + dz, -PI / 2 + u * .16, .03) for u in (-1, 0, 1)], [.0016] * 3, n=4), 'ev_gold')
    k.done('acc_aviators.body', r)

# ---- Melone (Sammler)
def b_bowler():
    r = acc('bowler', 'head'); k = K(); c = Vector((0, -.002, 1.715))
    prof = [(.0, .165), (.06, .163), (.1, .15), (.122, .12), (.13, .08), (.128, .03), (.124, 0)]
    rings = [ering(c.x, c.y, c.z + z, r_ * 1.0, r_ * 1.06, 20) for r_, z in prof if r_ > 0]
    k(loft_rings(rings[::-1], None, c + Vector((0, 0, .165))), 'ev_bowler')
    br = [ering(c.x, c.y, c.z + dz, rx, rx * 1.1, 20) for rx, dz in ((.124, -.004), (.16, .0), (.175, .012), (.172, .004), (.158, -.01), (.122, -.012))]
    k(tube(br), 'ev_bowler')
    k(tube([ering(c.x, c.y, c.z + z, .128 + e, (.128 + e) * 1.06, 20) for z, e in ((.004, 0), (.004, .004), (.03, .004), (.03, 0))]), 'ev_ribbon')
    k.done('acc_bowler.body', r)

# ---- Monokel mit Kette (rechtes Auge)
def b_monocle():
    r = acc('monocle', 'head'); k = K(); te = -PI / 2 - .40; n = HEAD.nrm(1.645, te); c = HEAD.ps(1.645, te, .012); m = face_to(n)
    k(mv(xf(torus(.019, .0024, seg=16, seg2=4, axis='Y'), m), c), 'ev_gold')
    k(mv(xf(cy(.0185, .0012, seg=16, m=Matrix.Rotation(PI / 2, 4, 'X')), m), c), 'ev_lens')
    pts = [c + Vector((-.016, 0, -.012)), HEAD.ps(1.6, -PI / 2 - .7, .02), HEAD.ps(1.55, -PI / 2 - .85, .03), Vector((-.09, -.06, 1.47))]
    for i in range(14):
        u = i / 13; p = pts[0].lerp(pts[1], u * 3) if u < 1 / 3 else pts[1].lerp(pts[2], (u - 1 / 3) * 3) if u < 2 / 3 else pts[2].lerp(pts[3], (u - 2 / 3) * 3)
        k(mv(xf(torus(.0035, .0009, seg=6, seg2=3, axis='Y' if i % 2 else 'X'), Matrix()), p), 'ev_gold')
    k.done('acc_monocle.body', r)

# ---- Fischerhut (Tourist)
def b_bucket_hat():
    r = acc('bucket_hat', 'head'); k = K(); off = .03
    crown = [headring(1.70, off), headring(1.74, off + .004), headring(1.775, off), headring(1.795, off - .01)]
    k(loft_rings(crown, None, Vector((0, .006, 1.825))), 'ev_bucket_h')
    br = [[HEAD.pt(1.70, -PI / 2 + 2 * PI * i / 18, off + e) - Vector((0, 0, dz)) for i in range(18)] for e, dz in ((0, 0), (.04, .012), (.07, .024), (.07, .03), (.04, .018), (0, .006))]
    k(tube(br), 'ev_bucket_h')
    for z in (1.718, 1.74, 1.762): k(tube([[p + Vector((0, 0, dz)) for p in headring(z, off + .004 + e, 18)] for dz, e in ((0, 0), (0, .002), (.003, .002), (.003, 0))]), 'ev_ribbon')
    for s in (1, -1): k(torus(.006, .0018, at=tuple(HEAD.ps(1.765, s * .2, off + .006)), seg=8, seg2=3, axis='X'), 'ev_steel')
    k.done('acc_bucket_hat.body', r)

# ---- Spiegelreflexkamera am Hals (Tourist)
def b_camera():
    r = acc('camera', 'torso'); k = K(); y = -.205; z = 1.2
    k(BX(-.075, .075, y - .02, y + .04, z - .045, z + .045), 'ev_cam', bev=(.01, 2))
    k(BX(-.03, .03, y - .015, y + .03, z + .04, z + .065), 'ev_cam', bev=(.008, 1))                   # Sucher-Buckel
    k(BX(.03, .065, y - .02, y + .03, z + .045, z + .055), 'ev_cam_l', bev=(.003, 1))
    k(CY(.008, .01, Vector((-.05, y + .01, z + .05)), 'Z', seg=10), 'ev_cam_l', bev=(.002, 1))           # Wahlrad
    k(CY(.034, .06, Vector((0, y - .05, z)), 'Y', seg=16), 'ev_cam_l', bev=(.004, 1))
    k(CY(.037, .025, Vector((0, y - .09, z)), 'Y', seg=16), 'ev_cam', bev=(.004, 1))
    k(CY(.028, .004, Vector((0, y - .103, z)), 'Y', seg=16), 'ev_glass_k')
    k(torus(.034, .003, at=(0, y - .07, z), seg=16, seg2=3, axis='Y'), 'ev_orange')
    for s in (1, -1):
        k(sweep([Vector((s * .075, y + .01, z + .03)), TOR.ps(1.34, -PI / 2 + s * .75, .04), TOR.ps(1.43, -PI / 2 + s * 1.1, .03), NECKP.ps(1.47, s * .1, .012) if False else Vector((s * .05, .04, 1.475))], [(.009, .002)] * 4, n=4, ref=(0, -1, 0)), 'ev_strap')
    k(sweep([Vector((-.05, .04, 1.475)), Vector((0, .07, 1.49)), Vector((.05, .04, 1.475))], [(.009, .002)] * 3, n=4, ref=(0, 0, 1)), 'ev_strap')
    k.done('acc_camera.body', r)

# ---- Klemmbrett (linke Hand, Beamter)
def b_clipboard():
    r = acc('clipboard', 'forearm_l'); k = K(); h = HAND_L + Vector((.025, -.02, 0))
    k(BX(h.x, h.x + .008, h.y - .13, h.y + .09, h.z - .26, h.z + .06), 'ev_board', bev=(.003, 1))
    k(BX(h.x + .008, h.x + .011, h.y - .12, h.y + .08, h.z - .25, h.z + .03), 'ev_paper')
    for i in range(7): k(BX(h.x + .011, h.x + .012, h.y - .1, h.y + .05 - (i % 3) * .02, h.z - .2 + i * .028, h.z - .196 + i * .028), 'ev_ink')
    k(BX(h.x + .005, h.x + .022, h.y - .04, h.y + .0, h.z + .035, h.z + .07), 'ev_steel', bev=(.003, 1))
    k(CY(.006, .045, Vector((h.x + .016, h.y - .02, h.z + .04)), 'Y', seg=8), 'ev_steel_d')
    k(rod(Vector((h.x + .02, h.y + .07, h.z - .2)), Vector((h.x + .02, h.y + .07, h.z - .06)), .0045, 6), 'ev_ink')     # Kuli
    k.done('acc_clipboard.body', r)

# ---- Topfhelm mit Federbusch (LARP-Ritter)
def b_helmet_knight():
    r = acc('helmet_knight', 'head'); k = K(); c = Vector((0, -.004, 1.48)); R = .148
    rings = [ering(c.x, c.y, c.z + z, R * f, R * f * 1.04, 20) for z, f in ((0, 1.02), (.12, 1.0), (.26, 1.0), (.34, .96), (.385, .8))]
    k(loft_rings(rings, None, c + Vector((0, 0, .405))), 'ev_steel', bev=None)
    k(tube([ering(c.x, c.y, c.z + z, R * 1.02 + e, (R * 1.02 + e) * 1.04, 20) for z, e in ((-.005, 0), (-.005, .006), (.02, .006), (.02, 0))]), 'ev_steel_d')
    for z in (.17, .2):                                                                                       # Sehschlitze
        k(BX(-.1, -.012, c.y - R * 1.06, c.y - R * .95, c.z + z, c.z + z + .016), 'ev_rubber')
        k(BX(.012, .1, c.y - R * 1.06, c.y - R * .95, c.z + z, c.z + z + .016), 'ev_rubber')
    k(BX(-.012, .012, c.y - R * 1.09, c.y - R * .98, c.z + .02, c.z + .36), 'ev_steel_d', bev=(.003, 1))     # Kreuz
    k(BX(-.11, .11, c.y - R * 1.07, c.y - R * .98, c.z + .225, c.z + .245), 'ev_steel_d', bev=(.003, 1))
    for i in range(8):
        x = (-1 if i < 4 else 1) * (.03 + (i % 4) * .016); z = c.z + .06 + (i % 2) * .03
        k(CY(.0045, .02, Vector((x, c.y - R * 1.0, z)), 'Y', seg=6), 'ev_rubber')
    for j in range(16): k(ell(Vector((math.cos(j) * .02, c.y + .02 * math.sin(j), c.z + .41 + .006 * j)), (.018, .03, .055), 6, 4, Matrix.Rotation(.4 * math.sin(j * 2.3), 4, 'X') @ Matrix.Rotation(.3 * math.cos(j * 1.7), 4, 'Y')), 'ev_plume')
    for a in range(10):
        t = 2 * PI * a / 10; k(ell(Vector((R * 1.04 * math.cos(t), c.y + R * 1.08 * math.sin(t), c.z + .01)), (.005, .005, .005), 5, 3), 'ev_steel_d')
    k.done('acc_helmet_knight.body', r)

# ---- Pappschild (LARP, linke Hand)
def b_shield():
    r = acc('shield', 'forearm_l'); k = K(); h = HAND_L
    out = [(-.2, .25), (.2, .25), (.2, .02), (.15, -.18), (0, -.3), (-.15, -.18), (-.2, .02)]
    sh = plate_pts([(h.y + y, h.z + .05 + z) for y, z in out], .014, 'X', h.x + .045)
    k(sh, 'ev_card', bev=(.004, 1))
    k(plate_pts([(h.y + y, h.z + .05 + z) for y, z in [(-.025, .22), (.025, .22), (.025, -.26), (-.025, -.26)]], .003, 'X', h.x + .058), 'ev_plume')
    k(plate_pts([(h.y + y, h.z + .05 + z) for y, z in [(-.17, .07), (.17, .07), (.17, .02), (-.17, .02)]], .003, 'X', h.x + .058), 'ev_plume')
    for y, z, a in ((-.17, .18, .5), (.15, -.12, -.6), (.05, .23, .1)):
        k(rotm(BX(h.x + .058, h.x + .062, h.y + y - .05, h.y + y + .05, h.z + .05 + z - .013, h.z + .05 + z + .013), Matrix.Rotation(a, 3, 'X'), (h.x, h.y + y, h.z + .05 + z)), 'ev_tape')
    k(BX(h.x + .02, h.x + .046, h.y - .06, h.y + .06, h.z - .01, h.z + .02), 'ev_strap', bev=(.004, 1))
    k.done('acc_shield.body', r)

# ---- Selfie-Stick mit Handy und Ringlicht (rechte Hand, Influencerin)
def b_selfiestick():
    r = acc('selfiestick', 'forearm_r'); k = K(); h = HAND_R; tip = Vector((h.x - .02, h.y - .38, 1.72))
    k(rod(h + Vector((0, .02, -.04)), tip, .009, 8), 'ev_steel')
    for f in (.3, .55, .8): k(CY(.0115, .02, h.lerp(tip, f), 'Y', seg=8), 'ev_steel_d') if False else None
    k(CY(.014, .08, h + Vector((0, .0, -.01)), 'Z', seg=10), 'ev_rubber', bev=(.004, 1))
    m = face_to(Vector((0, 1, 0)) - Vector((0, 0, .25)))
    k(mv(xf(rb(.075, .009, .15), m), tip + Vector((0, -.01, 0))), 'ev_phone', bev=(.006, 2))
    k(mv(xf(rb(.066, .002, .136), m), tip + Vector((0, -.004, 0))), 'ev_screen')
    k(mv(xf(torus(.085, .011, seg=24, seg2=6, axis='Y'), m), tip + Vector((0, -.02, 0))), 'ev_ring')
    k(mv(xf(torus(.085, .006, seg=24, seg2=4, axis='Y'), m), tip + Vector((0, -.012, 0))), 'ev_phone')
    k(mv(xf(rb(.02, .03, .03), m), tip + Vector((0, .01, -.08))), 'ev_phone', bev=(.004, 1))
    k.done('acc_selfiestick.body', r)

# ---- Ohrhörer mit Spiralkabel (Zivilfahnder, rechtes Ohr)
def b_earpiece():
    r = acc('earpiece', 'head'); k = K(); ea = HEAD.pt(1.632, PI) + Vector((-.012, -.004, 0))
    k(ell(ea + Vector((-.004, 0, 0)), (.009, .008, .009), 8, 5), 'ev_earp')
    k(sweep([ea + Vector((-.006, .004, -.006)), ea + Vector((-.012, .02, -.04)), ea + Vector((-.006, .03, -.075))], [.0025] * 3, n=5), 'ev_coil')
    st = ea + Vector((-.006, .03, -.075)); n = 26
    pts = [st + Vector((.006 * math.cos(i * 1.2), .03 * 0 + .006 * math.sin(i * 1.2), -.0055 * i)) for i in range(n)]
    pts = [p + Vector((.0012 * i, .0016 * i, 0)) for i, p in enumerate(pts)]
    k(sweep(pts, [.0016] * n, n=4), 'ev_coil')
    k.done('acc_earpiece.body', r)

# ---- Funkgerät am Gürtel (Zivilfahnder)
def b_radio():
    r = acc('radio', 'hips'); k = K(); c = Vector((.2, .03, .98))
    k(BX(c.x - .022, c.x + .022, c.y - .034, c.y + .034, c.z - .06, c.z + .06), 'ev_radio', bev=(.008, 2))
    k(BX(c.x - .026, c.x - .022, c.y - .02, c.y + .02, c.z - .03, c.z + .05), 'ev_steel_d', bev=(.002, 1))   # Gürtelclip
    k(CY(.006, .1, Vector((c.x + .004, c.y + .018, c.z + .11)), 'Z', seg=8, r2=.004), 'ev_rubber')
    k(CY(.008, .02, Vector((c.x - .002, c.y - .018, c.z + .07)), 'Z', seg=10), 'ev_rubber', bev=(.002, 1))
    k(BX(c.x + .021, c.x + .025, c.y - .02, c.y + .02, c.z - .045, c.z + .02), 'ev_steel_d')                 # Lautsprechergitter
    for i in range(5): k(BX(c.x + .024, c.x + .026, c.y - .018, c.y + .018, c.z - .04 + i * .012, c.z - .036 + i * .012), 'ev_rubber')
    k(ell(Vector((c.x + .022, c.y - .026, c.z + .045)), (.003, .003, .003), 5, 3), 'ev_led_r')
    k(BX(c.x - .004, c.x + .02, c.y - .036, c.y - .03, c.z - .01, c.z + .03), 'ev_rubber', bev=(.002, 1))   # Sprechtaste
    k.done('acc_radio.body', r)

# ---- Zettel in der Hand (Zivilfahnder liest ab)
def b_note():
    r = acc('note', 'forearm_r'); k = K(); h = HAND_R + Vector((-.01, -.035, -.02))
    bm = BX(h.x - .002, h.x + .002, h.y - .045, h.y + .045, h.z - .1, h.z + .03)
    for v in bm.verts: v.co.x += .012 * math.sin((v.co.z - h.z) * 18)
    k(bm, 'ev_paper')
    for i in range(5): k(BX(h.x - .0045, h.x - .002, h.y - .035, h.y + .02 - (i % 2) * .015, h.z - .08 + i * .02, h.z - .077 + i * .02), 'ev_ink')
    k.done('acc_note.body', r)

# ---- Preisschild am Ärmel (Zivilfahnder: Jacke noch neu)
def b_pricetag():
    r = acc('pricetag', 'forearm_l'); k = K(); a = Vector((.262, -.01, .905))
    k(sweep([a, a + Vector((.004, -.01, -.03)), a + Vector((.006, -.012, -.05))], [.0009] * 3, n=4), 'ev_ink')
    t0 = a + Vector((.006, -.012, -.05))
    k(BX(t0.x - .0012, t0.x + .0012, t0.y - .018, t0.y + .018, t0.z - .05, t0.z), 'ev_tag', bev=(.001, 1))
    k(BX(t0.x + .0012, t0.x + .0022, t0.y - .016, t0.y + .016, t0.z - .03, t0.z - .02), 'ev_tag_r')
    k(BX(t0.x + .0012, t0.x + .0022, t0.y - .014, t0.y + .01, t0.z - .042, t0.z - .036), 'ev_ink')
    k(BX(t0.x - .0022, t0.x - .0012, t0.y - .016, t0.y + .016, t0.z - .03, t0.z - .02), 'ev_tag_r')
    k.done('acc_pricetag.body', r)

# ---- Fedora (Rivalen-Boss)
def b_fedora():
    r = acc('fedora', 'head'); k = K(); c = Vector((0, -.004, 1.712))
    rings = []
    for z, rx in ((0, .124), (.05, .122), (.1, .115), (.13, .1)):
        ring = ering(c.x, c.y, c.z + z, rx, rx * 1.12, 20)
        if z >= .1: ring = [p + Vector((0, 0, -.025 * max(0, -math.sin(math.atan2(p.y - c.y, p.x - c.x))) ** 2)) for p in ring]   # Kniff vorn
        rings.append(ring)
    k(loft_rings(rings, None, c + Vector((0, .01, .125))), 'ev_felt_k')
    k(BX(-.006, .006, c.y + .02, c.y + .11, c.z + .118, c.z + .132), 'ev_felt_k', bev=(.005, 1)) if False else None
    br = [[p + Vector((0, 0, dz + .02 * max(0, math.sin(math.atan2(p.y - c.y, p.x - c.x))) * (1 if e > .03 else 0))) for p in ering(c.x, c.y, c.z, .124 + e, (.124 + e) * 1.12, 20)] for e, dz in ((0, -.002), (.05, -.008), (.072, .0), (.072, -.006), (.05, -.014), (0, -.008))]
    k(tube(br), 'ev_felt_k')
    k(tube([ering(c.x, c.y, c.z + z, .124 + e, (.124 + e) * 1.12, 20) for z, e in ((.002, 0), (.002, .004), (.026, .003), (.026, 0))]), 'ev_ribbon')
    k(ell(Vector((.12, c.y + .03, c.z + .015)), (.006, .018, .012), 6, 4), 'ev_plume')
    k.done('acc_fedora.body', r)

# ---- Zigarre (Mundwinkel)
def b_cigar():
    r = acc('cigar', 'head'); k = K(); p0 = HEAD.ps(1.566, -PI / 2 + .3, -.004); d = Vector((.045, -.12, -.03)).normalized()
    k(rod(p0, p0 + d * .11, .0085, 10), 'ev_cigar')
    k(torus(.0088, .002, at=tuple(p0 + d * .03), seg=10, seg2=3, axis='Y'), 'ev_gold') if False else k(rod(p0 + d * .025, p0 + d * .037, .0093, 10), 'ev_gold')
    k(rod(p0 + d * .11, p0 + d * .125, .0083, 10), 'ev_ash')
    k(ell(p0 + d * .127, (.006, .006, .006), 6, 4), 'ev_ember')
    k.done('acc_cigar.body', r)

# ---- Goldkette mit Anhänger
def b_chain_gold():
    r = acc('chain_gold', 'torso'); k = K(); n = 30
    for i in range(n):
        u = i / (n - 1); t = -PI / 2 - 1.3 + 2.6 * u; sag = .1 * math.sin(PI * u) ** 1.4
        p = TOR.ps(1.43 - sag, t, .04 + .02 * math.sin(PI * u)); ax = 'X' if i % 2 else 'Z'
        k(torus(.0085, .0028, at=tuple(p), seg=8, seg2=4, axis=ax), 'ev_gold')
    c = TOR.ps(1.315, -PI / 2, .065)
    k(CY(.028, .006, c, 'Y', seg=16), 'ev_gold', bev=(.002, 1))
    k(mv(text_bm('$', .04), c + Vector((0, -.004, 0))), 'ev_gold')
    k.done('acc_chain_gold.body', r)

# ---- Basecap verkehrt herum (Schwarzhändler)
def b_cap_back():
    r = acc('cap_back', 'head'); k = K(); off = .018
    crown = [headring(1.705, off), headring(1.74, off + .002), headring(1.77, off - .002), headring(1.79, off - .012)]
    k(loft_rings(crown, None, Vector((0, .01, 1.815))), 'ev_cap')
    bb = HEAD.ps(1.706, PI / 2, off)
    bill = [Vector((x, bb.y + 0, bb.z)) for x in (-.07, -.035, 0, .035, .07)]
    k(sheet([[Vector((x, bb.y - .005, bb.z + .002)) for x in (-.08, -.04, 0, .04, .08)], [Vector((x * .88, bb.y + .08 - .012 * (x / .08) ** 2, bb.z - .012)) for x in (-.08, -.04, 0, .04, .08)]],
              [[Vector((x, bb.y - .005, bb.z - .004)) for x in (-.08, -.04, 0, .04, .08)], [Vector((x * .88, bb.y + .08 - .012 * (x / .08) ** 2, bb.z - .018)) for x in (-.08, -.04, 0, .04, .08)]]), 'ev_cap_w')
    k(ell(Vector((0, .01, 1.815)), (.009, .009, .005), 6, 3), 'ev_cap_w')
    fp = HEAD.ps(1.712, -PI / 2, off + .002)
    k(BX(-.035, .035, fp.y - .004, fp.y + .004, fp.z - .012, fp.z + .012), 'ev_cap_w', bev=(.003, 1))     # Verschluss vorn
    for i in range(6):
        t = -PI / 2 + 2 * PI * i / 6
        k(sweep([HEAD.ps(1.712, t, off + .003), HEAD.ps(1.76, t, off + .003), Vector((0, .01, 1.812))], [.0012] * 3, n=3), 'ev_cap_w')
    k.done('acc_cap_back.body', r)

# ---- Bauchtasche (schräg über die Hüfte)
def b_bumbag():
    r = acc('bumbag', 'hips'); k = K(); c = Vector((.03, -.135, .96))
    k(ell(c, (.11, .035, .055), 12, 6), 'ev_nylon')
    k(sweep([c + Vector((-.1, .01, .0)), c + Vector((0, -.035, .022)), c + Vector((.1, .01, 0))], [.0016] * 3, n=4), 'ev_steel')
    k(BX(c.x - .02, c.x + .02, c.y - .04, c.y - .03, c.z - .02, c.z + .0), 'ev_orange', bev=(.002, 1))
    ring = [PEL.ps(.97 + .03 * math.sin(t), t, .015) for t in [-PI / 2 + 2 * PI * i / 20 for i in range(20)]]
    k(sweep(ring + ring[:1], [(.012, .002)] * 21, n=4, ref=(0, 0, 1)), 'ev_strap')
    k(BX(-.15, -.1, c.y + .0, c.y + .03, .955, .99), 'ev_rubber', bev=(.004, 1))
    k.done('acc_bumbag.body', r)

# ---- Aktenkoffer (linke Hand, VIP)
def b_briefcase():
    r = acc('briefcase', 'forearm_l'); k = K(); h = HAND_L + Vector((.0, 0, -.02)); top = h.z - .045
    k(BX(h.x - .05, h.x + .05, h.y - .22, h.y + .22, top - .32, top), 'ev_case_k', bev=(.012, 2))
    k(BX(h.x - .052, h.x + .052, h.y - .222, h.y + .222, top - .165, top - .155), 'ev_gold')
    for y in (-.13, .13):
        k(BX(h.x - .056, h.x + .056, h.y + y - .02, h.y + y + .02, top - .025, top - .005), 'ev_gold', bev=(.003, 1))
    for y in (-.22, .22):
        for z in (top - .32, top): k(ell(Vector((h.x, h.y + y, z)), (.054, .012, .012), 6, 3), 'ev_gold')
    k(sweep([Vector((h.x, h.y - .07, top)), Vector((h.x, h.y - .06, top + .035)), Vector((h.x, h.y + .06, top + .035)), Vector((h.x, h.y + .07, top))], [(.011, .007)] * 4, n=6, ref=(1, 0, 0)), 'ev_case_k')
    k.done('acc_briefcase.body', r)

# ---- Yogamatte auf dem Rücken
def b_yogamat():
    r = acc('yogamat', 'torso'); k = K(); a = Vector((-.2, .2, 1.05)); b = Vector((.2, .19, 1.5))
    k(rod(a, b, .06, 16), 'ev_mat')
    for f in (.0, 1.0): k(torus(.045, .008, at=tuple(a.lerp(b, f)), seg=14, seg2=4, axis='X'), 'ev_mat') if False else None
    k(rod(a - (b - a).normalized() * .002, a + (b - a).normalized() * .002, .045, 16), 'ev_felt_d')
    k(rod(b - (b - a).normalized() * .002, b + (b - a).normalized() * .002, .045, 16), 'ev_felt_d')
    for f in (.2, .8):
        p = a.lerp(b, f); k(rod(p - (b - a).normalized() * .012, p + (b - a).normalized() * .012, .063, 16), 'ev_strap')
    k(sweep([a.lerp(b, .2) + Vector((0, -.06, 0)), TOR.ps(1.3, -PI / 2 + .9, .03), TOR.ps(1.43, -PI / 2 + 1.25, .025) + Vector((0, 0, .02)), a.lerp(b, .8) + Vector((0, -.06, 0))], [(.015, .004)] * 4, n=4, ref=(0, 1, 0)), 'ev_strap')
    k.done('acc_yogamat.body', r)

# ---- Kaffeebecher (rechte Hand, Nachbar im Bademantel)
def b_mug():
    r = acc('mug', 'forearm_r'); k = K(); c = HAND_R + Vector((.0, -.055, -.03))
    k(CY(.04, .095, c, 'Z', seg=16), 'ev_mug', bev=(.005, 1))
    k(CY(.034, .004, c + Vector((0, 0, .035)), 'Z', seg=16), 'ev_coffee')
    k(BX(-.041, .041, -.0, .0, 0, 0), 'ev_mug') if False else None
    k(tube([[c + Vector((.041 * math.cos(t), .041 * math.sin(t), z)) for t in [2 * PI * i / 16 for i in range(16)]] for z in (-.01, .01)] + [[c + Vector((.0415 * math.cos(t), .0415 * math.sin(t), z)) for t in [2 * PI * i / 16 for i in range(16)]] for z in (.01, -.01)]), 'ev_mug_r')
    k(sweep([c + Vector((0, .04, .03)), c + Vector((0, .07, .02)), c + Vector((0, .07, -.02)), c + Vector((0, .04, -.03))], [.007] * 4, n=6), 'ev_mug')
    k.done('acc_mug.body', r)

# ================================================================ 2) UV-Prüflampe
def b_uvlamp():
    r = root('p_uvlamp', kind='uvlamp', label='UV note checker'); ROOTS.append(r); k = K()
    W, D = .26, .19
    k(BX(-W / 2, W / 2, -D / 2, D / 2, .006, .036), 'ev_uv_body', bev=(.008, 2))                               # Sockel
    for x in (-W / 2 + .025, W / 2 - .025):
        for y in (-D / 2 + .025, D / 2 - .025): k(CY(.012, .006, Vector((x, y, .003)), 'Z', seg=10), 'ev_rubber')
    k(BX(-.1, .1, -D / 2 - .002, D / 2 - .03, .03, .034), 'ev_uv_dark', bev=(.002, 1))                        # Prüfschale (dunkel)
    for i in range(5): k(BX(-.095 + i * .045, -.09 + i * .045, -D / 2 + .01, D / 2 - .04, .0335, .035), 'ev_uv_body')   # Rillen
    k(BX(-.07, .07, -D / 2 - .004, -D / 2 + .004, .012, .028), 'ev_uv_dark', bev=(.002, 1))                   # Schublade
    k(BX(-.02, .02, -D / 2 - .01, -D / 2 - .004, .016, .024), 'ev_steel', bev=(.002, 1))
    # Bügel mit Haube
    for s in (-1, 1):
        k(BX(s * W / 2 - .018 * s - .012, s * W / 2 - .018 * s + .012, D / 2 - .06, D / 2 - .01, .03, .16), 'ev_uv_body', bev=(.006, 2))
    hood = BX(-W / 2 + .004, W / 2 - .004, -D / 2 + .035, D / 2 - .005, .145, .19)
    k(hood, 'ev_uv_body', bev=(.012, 2))
    k(BX(-W / 2 + .02, W / 2 - .02, -D / 2 + .045, D / 2 - .02, .138, .146), 'ev_uv_refl')                    # Reflektor
    k(CY(.011, W - .06, Vector((0, -.005, .128)), 'X', seg=12), 'ev_uv_tube')                                 # UV-Röhre
    for s in (-1, 1): k(CY(.016, .02, Vector((s * (W / 2 - .03), -.005, .128)), 'X', seg=12), 'ev_uv_dark', bev=(.002, 1))
    k(BX(-W / 2 + .004, W / 2 - .004, -D / 2 + .03, -D / 2 + .04, .12, .19), 'ev_uv_dark', bev=(.003, 1))    # Blende vorn
    k(mv(text_bm('UV CHECK', .022, .12), Vector((-.03, -D / 2 + .029, .162))), 'ev_uv_label')
    k(BX(.075, .11, -D / 2 + .025, -D / 2 + .031, .15, .175), 'ev_uv_dark')
    k(ell(Vector((.092, -D / 2 + .027, .1625)), (.006, .004, .006), 6, 3), 'ev_led')                         # Leuchtdiode
    k(BX(W / 2 - .05, W / 2 - .02, -D / 2 + .01, -D / 2 + .03, .036, .05), 'ev_uv_dark', bev=(.003, 1))      # Kippschalter
    k(rod((W / 2 - .035, -D / 2 + .02, .048), (W / 2 - .035, -D / 2 + .006, .068), .004), 'ev_steel')
    k(sweep([Vector((-W / 2 + .03, D / 2, .02)), Vector((-W / 2 + .02, D / 2 + .06, .006)), Vector((-W / 2 - .06, D / 2 + .12, .006)), Vector((-W / 2 - .2, D / 2 + .1, .006))], [.0035] * 4, n=6), 'ev_rubber')
    k(BX(-W / 2 - .24, -W / 2 - .2, D / 2 + .085, D / 2 + .115, .0, .02), 'ev_uv_dark', bev=(.003, 1))       # Stecker
    k(BX(-W / 2 + .01, -W / 2 + .07, -D / 2 + .05, -D / 2 + .09, .036, .037), 'ev_paper')                    # Aufkleber
    k.done('p_uvlamp.body', r)
    c = obj('p_uvlamp.col', BX(-W / 2, W / 2, -D / 2, D / 2, 0, .19), 'ev_uv_dark'); c.parent = r; c['col'] = 1
    mark('m_note', (0, -.01, .036), r); mark('m_led', (.092, -D / 2 + .027, .1625), r); mark('m_tube', (0, -.005, .128), r)

# ================================================================ 3) Geldbündel
def b_cash():
    r = root('ev_cash', kind='cash'); ROOTS.append(r); k = K(); L, Wd = .156, .066
    for i in range(6):
        a = (i * 37 % 7 - 3) * .012; dz = i * .0028
        bm = BX(-L / 2, L / 2, -Wd / 2, Wd / 2, dz, dz + .0024); rotm(bm, Matrix.Rotation(a, 3, 'Z')); k(bm, 'ev_note')
    t = .0168
    k(BX(-L / 2 + .006, L / 2 - .006, -Wd / 2 + .005, Wd / 2 - .005, t, t + .0004), 'ev_note_d')
    k(BX(-L / 2 + .012, L / 2 - .012, -Wd / 2 + .009, Wd / 2 - .009, t + .0004, t + .0007), 'ev_note')
    k(mv(xf(ell(Vector(), (.017, .021, .0004), 10, 2), Matrix()), Vector((.035, 0, t + .0008))), 'ev_note_l')   # Wasserzeichen-Feld
    k(mv(xf(ell(Vector(), (.012, .016, .0005), 10, 2), Matrix()), Vector((-.03, 0, t + .0009))), 'ev_note_d')   # Porträt
    for x, y in ((-.064, -.022), (.064, .022)): k(BX(x - .008, x + .008, y - .006, y + .006, t + .0006, t + .0009), 'ev_note_d')
    k(BX(-.018, .018, -Wd / 2 - .002, Wd / 2 + .002, -.0005, t + .0012), 'ev_band', bev=(.0008, 1))           # Banderole
    k.done('ev_cash.body', r)
    s = K(); s(BX(-.0505, -.0465, -Wd / 2 + .003, Wd / 2 - .003, t + .0007, t + .0012), 'ev_uv_strip'); s.done('ev_cash.strip', r, pivot=(-.0485, 0, t), part='strip')   # Sicherheitsfaden quer, neben dem Porträt (nicht unter der Banderole)

# ================================================================ 4) Eimer mit Schwamm
def b_bucket():
    r = root('ev_bucket', kind='bucket'); ROOTS.append(r); k = K()
    rings = [ering(0, 0, z, rr, rr, 20) for z, rr in ((0, .12), (.02, .123), (.28, .15), (.3, .152))]
    inner = [ering(0, 0, z, rr, rr, 20) for z, rr in ((.3, .143), (.03, .114))]
    k(loft_rings(rings + inner, None, Vector((0, 0, .03))), 'ev_zinc')
    k(torus(.152, .006, at=(0, 0, .3), seg=20, seg2=4, axis='Z'), 'ev_zinc')
    for z in (.1, .2): k(torus(.123 + .027 * (z - .02) / .26 + .002, .004, at=(0, 0, z), seg=20, seg2=3, axis='Z'), 'ev_zinc')
    k(CY(.139, .005, Vector((0, 0, .24)), 'Z', seg=20), 'ev_water')
    for s in (1, -1): k(CY(.012, .02, Vector((s * .152, 0, .27)), 'X', seg=8), 'ev_steel_d')
    k(sweep([Vector((-.158, 0, .27)), Vector((-.12, 0, .4)), Vector((0, 0, .45)), Vector((.12, 0, .4)), Vector((.158, 0, .27))], [.0035] * 5, n=5), 'ev_steel')
    sp = BX(-.06, .06, -.04, .04, .235, .27); rotm(sp, Matrix.Rotation(.25, 3, 'Z'), (0, 0, .25)); rotm(sp, Matrix.Rotation(.15, 3, 'X'), (0, 0, .25)); k(sp, 'ev_sponge', bev=(.008, 2))
    sc = BX(-.06, .06, -.04, .04, .27, .282); rotm(sc, Matrix.Rotation(.25, 3, 'Z'), (0, 0, .25)); rotm(sc, Matrix.Rotation(.15, 3, 'X'), (0, 0, .25)); k(sc, 'ev_scour', bev=(.003, 1))
    br = BX(-.03, .03, -.1, .1, 0, .035); k(move(rotm(br, Matrix.Rotation(-.5, 3, 'Z')), (.25, .05, 0)), 'ev_brush', bev=(.006, 2))
    for i in range(10):
        y = -.08 + i * .018; k(move(rotm(BX(-.022, .022, y - .006, y + .006, -.03, .0), Matrix.Rotation(-.5, 3, 'Z')), (.25, .05, 0.002)), 'ev_bristle') if False else None
    k(move(rotm(BX(-.024, .024, -.09, .09, -.004, .002), Matrix.Rotation(-.5, 3, 'Z')), (.25, .05, .004)), 'ev_bristle', bev=(.002, 1))
    k.done('ev_bucket.body', r)

# ================================================================ 5) Lieferwagen des Schwarzhändlers
def wheel(k, c, s, RW=.36, wid=.22):
    t = CY(RW - .01, wid, c, 'Y', seg=22); recess(t, (0, s, 0), RW * .3, .03); k(t, 'ev_tire', bev=(.03, 2))
    for j in range(20):
        a = 2 * PI * j / 20; dy = wid * .2 if j % 2 else -wid * .2
        bm = box(.05, wid * .45, .008, at=(0, dy, RW - .012)); rotm(bm, Matrix.Rotation(a, 3, 'Y')); k(move(bm, c), 'ev_tire')
    yd = s * (wid / 2 - .03)
    k(CY(RW * .6, .03, c + Vector((0, yd, 0)), 'Y', seg=18), 'ev_rim', bev=(.004, 1))
    for j in range(5):
        a = 2 * PI * j / 5; k(CY(.016, .02, c + Vector((math.cos(a) * RW * .38, yd + s * .02, math.sin(a) * RW * .38)), 'Y', seg=8), 'ev_steel_d')
    k(CY(RW * .2, .035, c + Vector((0, yd + s * .02, 0)), 'Y', seg=12), 'ev_steel', bev=(.005, 1))
    for j in range(6):
        a = 2 * PI * j / 6 + .3; k(CY(.01, .014, c + Vector((math.cos(a) * RW * .13, yd + s * .042, math.sin(a) * RW * .13)), 'Y', seg=6), 'ev_trim')

def b_van():
    r = root('ev_van', kind='van', label='Black-market van', length=5.0); ROOTS.append(r); k = K()
    XR, XC, XF = -2.45, 1.32, 2.5            # Heck, Trennwand, Front
    YW = .98; ZB, ZT = .48, 2.28              # Boden des Aufbaus, Dach
    AR, AF, RW = -1.55, 1.78, .36             # Radachsen
    def arch_outline(x0, x1, z0, z1, axles):
        pts = [(x0, z0)]
        for ax in sorted(axles):
            pts += [(ax - .46, z0)] + [(ax - .46 * math.cos(a), z0 + .02 + .44 * math.sin(a) - .0) for a in [PI * i / 10 for i in range(1, 10)]] + [(ax + .46, z0)]
        return pts + [(x1, z0), (x1, z1), (x0, z1)]
    # Seitenwände Laderaum (mit Radausschnitt)
    for s in (1, -1):
        y0 = s * YW - (.04 if s > 0 else 0)
        sw = plate_pts(arch_outline(XR, XC + .02, ZB, ZT - .05, [AR]), .04, 'Y', y0); k(sw, 'ev_van', bev=(.012, 2))
        for z in (1.05, 1.6): k(BX(XR + .1, XC - .1, s * (YW + .002), s * (YW + .012), z, z + .03), 'ev_van_d', bev=(.008, 1))      # Sicken
        k(BX(XR + .02, XC, s * (YW - .002), s * (YW + .014), ZB - .02, ZB + .06), 'ev_trim', bev=(.008, 1))                          # Schweller
        k(plate_pts([(AR - .52 + .52 * (1 - math.cos(a)) - 0, ZB + .02 + .5 * math.sin(a)) for a in [PI * i / 12 for i in range(13)]] + [(AR + .4, ZB + .02 + .38 * math.sin(PI * 0)), (AR - .4, ZB + .02)], .05, 'Y', s * YW - (.03 if s > 0 else .02)), 'ev_trim', bev=(.008, 1)) if False else None
        arc = [Vector((AR - .5 * math.cos(a), s * (YW + .005), ZB + .02 + .48 * math.sin(a))) for a in [PI * i / 14 for i in range(15)]]
        k(sweep(arc, [(.03, .02)] * 15, n=5, ref=(0, s, 0)), 'ev_trim')
        arcf = [Vector((AF - .5 * math.cos(a), s * (YW + .005), ZB + .02 + .48 * math.sin(a))) for a in [PI * i / 14 for i in range(15)]]
        k(sweep(arcf, [(.03, .02)] * 15, n=5, ref=(0, s, 0)), 'ev_trim')
        for x, y_, z, rr in ((-1.9, .0, 1.35, .14), (.4, .0, .8, .09), (-.6, .0, 1.95, .11)):                                       # Rostflecken (unregelmäßig)
            pts = [(x + rr * (1 + .3 * math.sin(3 * a + x)) * math.cos(a), z + rr * .6 * (1 + .25 * math.cos(2 * a + z)) * math.sin(a)) for a in [2 * PI * i / 12 for i in range(12)]]
            k(plate_pts(pts, .004, 'Y', s * (YW + .002) - (0 if s > 0 else .004) + s * .008), 'ev_rust')
    # Aufkleber „FRESH FISH“ auf beiden Seiten (Tarnung)
    for s in (1, -1):
        txt = text_bm('FRESH FISH', .3, 1.8); m = Matrix.Rotation(PI if s > 0 else 0, 4, 'Z'); xf(txt, m); k(mv(txt, Vector((-.6, s * (YW + .016), 1.55))), 'ev_sticker')
        sub = text_bm('SINCE 1987 · NO QUESTIONS', .09, 1.6); xf(sub, m); k(mv(sub, Vector((-.6, s * (YW + .016), 1.33))), 'ev_text_k')
        fx = .65 if s < 0 else -1.85; fd = -1 if s < 0 else 1                                                                       # Fisch-Logo
        body = [(fx + fd * .18 * math.cos(a), 1.47 + .075 * math.sin(a)) for a in [2 * PI * i / 14 for i in range(14)]]
        k(plate_pts(body, .004, 'Y', s * (YW + .012) - (0 if s > 0 else .004)), 'ev_sticker')
        k(plate_pts([(fx - fd * .16, 1.47), (fx - fd * .27, 1.54), (fx - fd * .25, 1.47), (fx - fd * .27, 1.4)], .004, 'Y', s * (YW + .012) - (0 if s > 0 else .004)), 'ev_sticker')
        k(CY(.012, .006, Vector((fx + fd * .11, s * (YW + .016), 1.49)), 'Y', seg=8), 'ev_plate')
    # Dach, Boden, Trennwand
    k(BX(XR, XC + .02, -YW, YW, ZT - .06, ZT), 'ev_van', bev=(.03, 2))
    for x in (-2.0, -1.2, -.4, .4): k(BX(x - .03, x + .03, -YW + .05, YW - .05, ZT, ZT + .015), 'ev_van_d', bev=(.008, 1))
    k(BX(XR + .02, XC, -YW + .04, YW - .04, ZB, ZB + .06), 'ev_ply', bev=(.006, 1))
    for i in range(6): k(BX(XR + .1 + i * .6, XR + .12 + i * .6, -YW + .06, YW - .06, ZB + .06, ZB + .065), 'ev_ply_d')
    k(BX(XC - .04, XC, -YW + .04, YW - .04, ZB + .06, ZT - .06), 'ev_ply_d', bev=(.006, 1))
    k(BX(XR + .02, XC - .04, -YW + .04, -YW + .06, ZB + .3, ZT - .1), 'ev_ply')                                  # Innenverkleidung
    k(BX(XR + .02, XC - .04, YW - .06, YW - .04, ZB + .3, ZT - .1), 'ev_ply')
    # Unterbau, Stoßstange hinten, Rahmen der Hecköffnung
    k(BX(XR + .1, XF - .2, -.75, .75, .25, ZB), 'ev_trim', bev=(.02, 1))
    k(BX(XR - .08, XR + .25, -YW + .02, YW - .02, .3, .5), 'ev_trim', bev=(.025, 2))
    k(BX(XR - .1, XR - .06, -.3, .3, .32, .46), 'ev_steel_d', bev=(.01, 1))                                       # Trittstufe
    for s in (1, -1):
        k(BX(XR, XR + .08, s * YW - .06 * s - .04, s * YW - .06 * s + .04, ZB, ZT), 'ev_van', bev=(.01, 1))       # Heckpfosten
        k(BX(XR - .015, XR + .01, s * (YW - .07) - .03, s * (YW - .07) + .03, 1.65, 1.95), 'ev_tail', bev=(.008, 1))
        k(BX(XR - .015, XR + .01, s * (YW - .07) - .03, s * (YW - .07) + .03, 1.55, 1.64), 'ev_amber', bev=(.006, 1))
    k(BX(XR, XR + .08, -YW + .02, YW - .02, ZT - .1, ZT), 'ev_van', bev=(.01, 1))
    k(BX(XR - .09, XR - .08, -.17, .17, .34, .44), 'ev_plate', bev=(.004, 1))
    pt = text_bm('HOT 4 U', .08, .3); xf(pt, Matrix.Rotation(-PI / 2, 4, 'Z')); k(mv(pt, Vector((XR - .095, 0, .39))), 'ev_text_k')
    # Fahrerhaus (Profil in x-z, über die volle Breite)
    cab = [(XC, .48), (XF - .05, .48), (XF + .02, .6), (XF + .02, .98), (XF - .45, 1.16), (XC + .12, 2.22), (XC, 2.26)]
    cab = [(XC, ZB)] + [(AF - .5 * math.cos(a), ZB + .02 + .48 * math.sin(a)) for a in [PI * i / 10 for i in range(11)]] + [(XF - .05, ZB), (XF + .02, .62), (XF + .02, .98), (XF - .45, 1.16), (XC + .14, 2.22), (XC, ZT)]
    k(plate_pts(cab, 2 * YW, 'Y', -YW), 'ev_van', bev=(.03, 2))
    k(plate_pts([(XF - .43, 1.2), (XC + .18, 2.18), (XC + .3, 2.18), (XF - .35, 1.2)], 1.82, 'Y', -.91), 'ev_glass')                  # Frontscheibe
    for s in (1, -1):
        k(plate_pts([(XC + .1, 1.3), (XF - .55, 1.3), (XF - .55, 1.18), (XC + .2, 2.05), (XC + .1, 2.05)], .012, 'Y', s * YW - (0 if s > 0 else .012) + s * .004), 'ev_glass')
        k(BX(XC + .58, XC + .72, s * (YW + .01), s * (YW + .03), 1.0, 1.04), 'ev_trim', bev=(.008, 1))                               # Türgriff
        k(BX(XC + .05, XC + .06, s * (YW + .002), s * (YW + .01), ZB + .05, 2.1), 'ev_trim')                                          # Türfuge
        k(BX(XF - .6, XF - .45, s * (YW + .02), s * (YW + .16), 1.5, 1.68), 'ev_trim', bev=(.02, 2))                                  # Spiegel
        k(rod(Vector((XF - .5, s * YW, 1.45)), Vector((XF - .52, s * (YW + .1), 1.55)), .012), 'ev_trim')
        k(BX(XF - .02, XF + .03, s * .62 - .17, s * .62 + .17, .78, .92), 'ev_head', bev=(.012, 2))                                   # Scheinwerfer
        k(BX(XF - .01, XF + .035, s * .86 - .05, s * .86 + .05, .78, .86), 'ev_amber', bev=(.008, 1))
    k(BX(XF - .02, XF + .04, -.44, .44, .72, .96), 'ev_trim', bev=(.015, 2))                                                          # Kühlergrill
    for i in range(5): k(BX(XF + .03, XF + .045, -.4, .4, .75 + i * .045, .765 + i * .045), 'ev_steel_d')
    k(BX(XF - .1, XF + .1, -YW + .02, YW - .02, .32, .55), 'ev_trim', bev=(.03, 2))                                                   # Stoßstange vorn
    k(BX(XF + .1, XF + .11, -.17, .17, .38, .48), 'ev_plate', bev=(.004, 1))
    pf = text_bm('HOT 4 U', .08, .3); xf(pf, Matrix.Rotation(PI / 2, 4, 'Z')); k(mv(pf, Vector((XF + .115, 0, .43))), 'ev_text_k')
    k(BX(XC + .25, XC + .7, -.7, .7, .48, .98), 'ev_seat', bev=(.04, 2))                                                               # Sitze (durch die Scheibe)
    k(BX(XC + .15, XC + .3, -.7, .7, .9, 1.55), 'ev_seat', bev=(.04, 2))
    k(BX(XF - .75, XF - .55, -.85, .85, 1.0, 1.15), 'ev_trim', bev=(.02, 1))                                                           # Armaturenbrett
    k(CY(.18, .03, Vector((XF - .72, .45, 1.2)), 'X', seg=16), 'ev_trim')                                                               # Lenkrad
    k(rod(Vector((XR - .02, .55, .42)), Vector((XR + .3, .55, .35)), .03, 8), 'ev_steel_d')                                             # Auspuff
    # Innenausbau: Regale links/rechts, Kisten, Hängelampe, Vorhang hinter der Kabine
    goods = []
    for s in (1, -1):
        yy = s * (YW - .3)
        for z in (1.02, 1.5):
            k(BX(XR + .35, XC - .6, yy - .22, yy + .22, z - .03, z), 'ev_shelf', bev=(.006, 1))
            k(BX(XR + .35, XC - .6, s * (YW - .08) - .01, s * (YW - .08) + .01, z, z + .07), 'ev_shelf')                              # Absturzkante hinten
        for x in (XR + .37, -.6, XC - .62):
            k(BX(x - .02, x + .02, yy + s * .2 - .02, yy + s * .2 + .02, ZB + .06, 1.85), 'ev_shelf', bev=(.004, 1))
        for i, x in enumerate((-1.95, -1.3)): goods.append((Vector((x, yy - s * .02, 1.0 + .002)), 'shelf'))
        goods.append((Vector((-1.62, yy - s * .02, 1.5 + .002)), 'shelf'))
    for s in (1, -1):                                                                                                                   # Radkästen innen
        k(BX(AR - .48, AR + .48, s * (YW - .04), s * (YW - .38), ZB + .06, ZB + .34), 'ev_ply_d', bev=(.05, 2))
        k(BX(AR - .5, AR + .5, s * (YW - .04), s * (YW - .4), ZB + .06, ZB + .08), 'ev_trim', bev=(.01, 1))
    k(BX(-1.2, -.5, -.42, .12, ZB + .06, ZB + .5), 'ev_crate', bev=(.02, 2))
    for x in (-1.12, -.58): k(BX(x - .02, x + .02, -.43, .13, ZB + .1, ZB + .46), 'ev_ply_d')
    k(mv(text_bm('FRAGILE', .07, .3), Vector((-.85, -.432, ZB + .3))), 'ev_tag_r')
    k(BX(-.45, .4, .1, .62, ZB + .06, ZB + .36), 'ev_duffel', bev=(.08, 3))
    k(rod(Vector((-.3, .36, ZB + .4)), Vector((.25, .36, ZB + .4)), .015), 'ev_strap')
    k(BX(-1.0, .2, -.75, -.45, ZB + .5, ZB + .64), 'ev_case_k', bev=(.03, 2))                                                          # Gewehrkoffer
    for x in (-.8, -.4, .0): k(BX(x - .03, x + .03, -.76, -.74, ZB + .54, ZB + .6), 'ev_steel')
    k(rod(Vector((-1.05, 0, ZT - .06)), Vector((-1.05, 0, ZT - .3)), .004), 'ev_trim')
    k(ell(Vector((-1.05, 0, ZT - .36)), (.045, .045, .06), 10, 6), 'ev_van_lamp')
    k(CY(.05, .04, Vector((-1.05, 0, ZT - .3)), 'Z', seg=12, r2=.03), 'ev_trim')
    for i in range(9):
        y = -YW + .1 + i * .2; k(BX(XC - .1, XC - .06, y - .1, y + .1, ZB + .1, ZT - .12), 'ev_curtain', bev=(.02, 1)) if i % 2 == 0 else k(BX(XC - .12, XC - .08, y - .1, y + .1, ZB + .1, ZT - .12), 'ev_curtain', bev=(.02, 1))
    k(rod(Vector((XC - .1, -YW + .05, ZT - .1)), Vector((XC - .1, YW - .05, ZT - .1)), .008), 'ev_steel')
    # Gekaufte Ware landet hinten auf dem Boden: Ablage (alte Decke)
    k(BX(XR - 1.35, XR - .35, -.55, .55, 0, .012), 'ev_curtain', bev=(.004, 1))
    k.done('ev_van.body', r)
    # Hecktüren (Teile, geschlossen; Drehpunkt am äußeren Scharnier)
    for s, nm in ((1, 'door_l'), (-1, 'door_r')):
        d = K(); hx, hy = XR - .02, s * (YW - .02)
        y0, y1 = sorted((hy, s * .01))
        d(BX(hx - .04, hx, y0, y1, ZB + .02, ZT - .04), 'ev_van', bev=(.012, 2))
        d(BX(hx - .045, hx - .038, min(y0, y1) + .08, max(y0, y1) - .08, 1.55, 2.05), 'ev_glass')
        d(BX(hx - .05, hx - .04, min(y0, y1) + .06, max(y0, y1) - .06, 1.5, 1.54), 'ev_trim')
        d(BX(hx - .006, hx + .004, min(y0, y1) + .05, max(y0, y1) - .05, ZB + .1, 1.4), 'ev_ply_d', bev=(.005, 1))            # Innenverkleidung
        if s < 0: d(BX(hx - .07, hx - .045, -.12, -.06, 1.05, 1.1), 'ev_trim', bev=(.008, 1))                                 # Griff
        for z in (ZB + .3, 1.95):
            d(BX(hx - .055, hx - .03, hy - s * .12, hy + s * .02, z - .04, z + .04), 'ev_steel_d', bev=(.006, 1))             # Scharniere
        d(mv(xf(ell(Vector(), (.002, .12, .08), 8, 2), Matrix()), Vector((hx - .041, s * .5, .95))), 'ev_rust')
        d(BX(hx - .045, hx - .04, s * .45 - .08, s * .45 + .08, .78, .9), 'ev_tail' if s > 0 else 'ev_amber', bev=(.004, 1))   # Reflektor
        d.done('ev_van.' + nm, r, pivot=(hx, hy, ZB), part=nm, axis='z', open=(-1.75 if s > 0 else 1.75))   # offen: nach hinten-außen
    # Räder
    for i, (x, s) in enumerate(((AF, 1), (AF, -1), (AR, 1), (AR, -1))):
        w = K(); c = Vector((x, s * (YW - .14), RW)); wheel(w, c, s, RW)
        w.done(f'ev_van.wheel_{i}', r, pivot=tuple(c), part='wheel', idx=i, axis='y', radius=RW)
    # Marken
    for i, (p, kind_) in enumerate(goods): mark(f'm_goods_{i}', tuple(p), r, w=.5, d=.4, kind=kind_)
    mark('m_dealer', (XR - .9, -1.25, 0), r, rz=PI / 2 + .5)
    mark('m_drop', (XR - .85, 0, .05), r)
    mark('m_rear', (XR - .05, 0, ZB + .06), r)
    mark('light_in', (-1.05, 0, ZT - .45), r, color='#ffd08a', power=60, kind='point')
    for nm_, b in (('cab', BX(XC, XF + .1, -YW, YW, .25, 2.26)), ('roof', BX(XR, XC, -YW, YW, ZT - .06, ZT)), ('floor', BX(XR, XC, -YW, YW, .25, ZB + .06)),
                   ('wl', BX(XR, XC, YW - .06, YW, ZB, ZT)), ('wr', BX(XR, XC, -YW, -YW + .06, ZB, ZT)), ('goods', BX(XR + .3, XC, -YW, YW, ZB, ZT))):
        c = obj(f'ev_van.col_{nm_}', b, 'ev_trim'); c.parent = r; c['col'] = 1

# ================================================================ Bauen, prüfen, exportieren
for f in (b_hat_cloche, b_glasses_round, b_pearls, b_handbag, b_cane, b_gasmask, b_backpack, b_bandana, b_aviators, b_bowler, b_monocle, b_bucket_hat,
          b_camera, b_clipboard, b_helmet_knight, b_shield, b_selfiestick, b_earpiece, b_radio, b_note, b_pricetag, b_fedora, b_cigar, b_chain_gold,
          b_cap_back, b_bumbag, b_briefcase, b_yogamat, b_mug, b_uvlamp, b_cash, b_bucket, b_van):
    f()

bad = []
def tris(r): return sum(len(p.vertices) - 2 for o in _desc(r) if o.type == 'MESH' and not o.get('col') for p in o.data.polygons)
for r in ROOTS:
    n = tris(r); lim = 24000 if r.name == 'ev_van' else 4500 if r.name.startswith('p_') else 3500
    print(f'  {r.name:22s} {n:6d} tris')
    if n > lim: bad.append(f'{r.name}: {n} Dreiecke > {lim}')
    if r.name.startswith('acc_') and r.get('attach') not in ('hips', 'torso', 'head', 'forearm_l', 'forearm_r'): bad.append(f'{r.name}: attach fehlt')
names = {o.name for o in bpy.data.objects}
for m in ['m_goods_0', 'm_goods_5', 'm_dealer', 'm_drop', 'm_rear', 'light_in', 'm_note', 'ev_van.door_l', 'ev_van.door_r', 'ev_cash.strip']:
    if m not in names: bad.append('fehlt: ' + m)
for i in range(4):
    if f'ev_van.wheel_{i}' not in names: bad.append(f'fehlt: ev_van.wheel_{i}')
print('CHECK', 'OK' if not bad else 'FEHLER: ' + '; '.join(bad))

bake_lib([r for r in ROOTS if not r.name.startswith('acc_')], dist=.3)
bake_lib([r for r in ROOTS if r.name.startswith('acc_')], dist=.05)
for r in ROOTS:
    for o in _desc(r):
        if o.type == 'MESH' and not o.get('col'): wear(o, bottom=.4 if r.name == 'ev_van' else .05, seed=hash(o.name) % 97, amount=.22 if r.name == 'ev_van' else .1)
export_lib(ROOTS, 'events')

if not NOPREV:
    # Vorschau: Requisiten an den echten Figuren aus people.glb (Fahrzeug/Lampe vorher zur Seite)
    for nm_, x_ in (('ev_van', 14), ('p_uvlamp', 20), ('ev_cash', 20), ('ev_bucket', 20.55)): bpy.data.objects[nm_].location.x = x_
    PPL = os.path.join(ASSETS, 'people.glb')
    if os.path.exists(PPL):
        before = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=PPL); new = [o for o in bpy.data.objects if o not in before]
        figs = {o.name: o for o in new if o.parent is None and o.name.startswith('f_')}
        for o in new:
            if o.parent is None and not o.name.startswith('f_'):
                for d_ in _desc(o): d_.hide_render = True
        for o in new:
            if o.get('col') or 'col' in o.name: o.hide_render = True
        LOOKS = [('f_cust_5', ['hat_cloche', 'glasses_round', 'pearls', 'handbag', 'cane']), ('f_cust_0', ['gasmask', 'backpack']),
                 ('f_cust_2', ['bandana', 'aviators']), ('f_cust_3', ['bowler', 'monocle']), ('f_cust_4', ['bucket_hat', 'camera']),
                 ('f_cust_0', ['helmet_knight', 'shield']), ('f_cust_5', ['selfiestick', 'aviators']), ('f_cust_4', ['earpiece', 'radio', 'note', 'pricetag']),
                 ('f_cust_1', ['fedora', 'cigar', 'chain_gold']), ('f_cust_4', ['cap_back', 'bumbag']), ('f_cust_3', ['briefcase', 'chain_gold']),
                 ('f_cust_5', ['yogamat', 'bandana']), ('f_cust_4', ['mug', 'glasses_round']), ('f_cust_3', ['clipboard', 'glasses_round'])]
        used = {}
        for r_ in ROOTS:
            if r_.name.startswith('acc_'):
                for d_ in _desc(r_): d_.hide_render = True
        for i, (fn, accs) in enumerate(LOOKS):
            src = figs.get(fn)
            if not src: continue
            x = (i % 7) * .9 - 2.7; y = (i // 7) * 1.4
            if used.get(fn):
                cp = {}
                def dup(o, par):
                    c = o.copy(); bpy.context.scene.collection.objects.link(c); c.parent = par; cp[o] = c
                    for ch in o.children: dup(ch, c)
                    return c
                fig = dup(src, None)
            else: fig = src; used[fn] = True
            fig.location = (x, y, 0)
            for a in accs:
                ar = bpy.data.objects['acc_' + a]
                for ch in ar.children:
                    c = ch.copy(); bpy.context.scene.collection.objects.link(c); c.parent = None; c.location = Vector((x, y, 0)); c.hide_render = False
        preview('events-looks', (0, -5.2, 1.6), (0, .6, 1.1), lens=40, res=(1600, 800))
        preview('events-looks-heads', (-1.8, -2.0, 1.75), (-1.8, 0, 1.6), lens=50, res=(1400, 700))
        preview('events-looks-heads2', (1.0, -2.0, 1.75), (1.0, 0, 1.6), lens=50, res=(1400, 700))
        preview('events-looks-back', (0, 6.5, 1.8), (0, .6, 1.1), lens=40, res=(1600, 800))
    for o in bpy.data.objects:
        if o.type == 'MESH' and o.get('col'): o.hide_render = True
    van = bpy.data.objects['ev_van']; van.location = (14, 0, 0)
    for d_, a in (('ev_van.door_l', -1.75), ('ev_van.door_r', 1.75)): bpy.data.objects[d_].rotation_euler = (0, 0, a)
    preview('events-van', (14 - 7.5, -5.5, 3.2), (14, 0, 1.0), lens=35, res=(1400, 800))
    preview('events-van-front', (14 + 6.5, -4.5, 2.5), (14, 0, 1.0), lens=35, res=(1400, 800))
    preview('events-van-in', (14 - 5.0, -.8, 1.7), (14 - 1.2, 0, 1.2), lens=30, res=(1400, 800))
    lamp = bpy.data.objects['p_uvlamp']; lamp.location = (20, 0, 0)
    cash = bpy.data.objects['ev_cash']; cash.location = (20, -.01, .036)
    bk = bpy.data.objects['ev_bucket']; bk.location = (20.55, 0, 0)
    preview('events-uvlamp', (20 + .45, -.75, .55), (20.2, 0, .1), lens=40, res=(1400, 800))
print('DONE', 'CHECK OK' if not bad else 'CHECK FEHLER')
