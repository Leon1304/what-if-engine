# Crate & Caliber – Hallenmitte + Neon (Teil von b_decor.py, wird dort per exec im selben Namensraum geladen; Leons Wunsch 01.12.2026:
# „die Halle wirkt in der Mitte so leer … mehr Dekoobjekte, detailliert, und ein paar mehr Neonschilder auch draußen“).
# Drei Inseln zwischen den Laufwegen (Abstand ≥ 0,8 m zu allen nav-Kanten, von check() in b_decor.py geprüft):
#   A  x −4,1…−0,6, y −4,5…−0,2   Umschlagplatz: Bodenmarkierung, Palette mit Kartons + Stretchfolie, Palette mit Munitionskästen
#                                  + Spanngurten, Stapel olivgrüner Waffenkisten (eine offen), Folienabroller, Klemmbrett, Warnaufsteller, Leitkegel
#   B  schräger Streifen zwischen nav_22–39 und nav_23–41: Kleinwagen unter einer Plane (Räder, Stoßstange schauen heraus), Unterlegkeile, Kanister
#   D  x 5,4…8,5, y 1,75…3,85     Lkw-Werkstatt: Werkstattkran (gelb) mit Motorblock am Haken, Ölwanne, Reifenstapel, roter Werkzeugwagen
# Neon (Röhren = Schriftkontur mit bevel_depth, nicht gefüllt): außen Giebel-Logo „CRATE & CALIBER“ (Ost), senkrechtes OPEN-Schild (Ost, Nordecke),
#   „LOADING“-Pfeile zwischen Tor 2 und 3, Revolver + „ARMS · PARTS · AMMO“ an der Südfassade; innen „ALL SALES / FINAL“ (Nordwand, zweizeilig) und „CASH ONLY“ (Ostwand).

PAL.update({
    'decor_neon_r':   ('#ff2d3c', .4, 0),    'decor_neon_g':   ('#38ff78', .4, 0),
    'decor_neon_w':   ('#fff0da', .4, 0),    'decor_neon_p':   ('#ff4fd8', .4, 0),
    'decor_raceway':  ('#2a2d31', .5, .6),   'decor_film':     ('#c9d3d8', .22, 0),
    'decor_card_box': ('#b68752', .9, 0),    'decor_card_box2':('#9d7144', .9, 0),
    'decor_tape':     ('#cfa86c', .45, 0),   'decor_label':    ('#efece3', .8, 0),
    'decor_ammo':     ('#4d5b37', .5, .35),  'decor_ammo_d':   ('#39432a', .55, .3),
    'decor_strap':    ('#e2701c', .7, 0),    'decor_pallet':   ('#c39a63', .85, 0),
    'decor_pallet_d': ('#9e7746', .85, 0),   'decor_olive':    ('#58623f', .75, 0),
    'decor_olive_d':  ('#454e31', .75, 0),   'decor_tarp':     ('#3c4b5c', .85, 0),
    'decor_tarp_d':   ('#2d3a48', .85, 0),   'decor_tire':     ('#1c1d1f', .92, 0),
    'decor_rim':      ('#80868c', .4, .7),   'decor_hoist':    ('#e0ad1a', .5, .2),
    'decor_engine':   ('#4b5056', .5, .6),   'decor_engine_r': ('#9a2b22', .45, .3),
    'decor_chest':    ('#b4261f', .42, .3),  'decor_cone':     ('#ff6512', .6, 0),
    'decor_jerry':    ('#5b6a39', .6, .3),   'decor_oil':      ('#121110', .12, 0),
    'decor_floor_y':  ('#e3b424', .75, 0),   'decor_rope':     ('#a88b5b', .9, 0),
    'decor_foam':     ('#2b2b2e', .95, 0),   'decor_bumper':   ('#c8ccd0', .25, .9),
    'decor_carpaint': ('#7a1d1d', .35, .3),  'decor_sack':     ('#cdb68a', .95, 0),
    'decor_sack_d':   ('#a8915f', .95, 0),   'decor_mesh':     ('#7f878d', .4, .7),
    'decor_glass':    ('#dfe8ea', .1, .2),   'decor_ind':      ('#ff8a1a', .35, 0),
})
EMIT.update({'decor_neon_r': 4.0, 'decor_neon_g': 4.0, 'decor_neon_w': 3.5, 'decor_neon_p': 4.0})

# ================================================================ Neonröhren-Schrift
def neon_bm(body, height, width=None, font='din', r=.011, res=2):
    """Neonschrift als Röhren entlang der Buchstabenkontur (Mesh, Vorderseite −y, Mitte im Ursprung, Röhrenradius r in Metern)."""
    cu = bpy.data.curves.new('_neon', 'FONT'); cu.body = body; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.resolution_u = res
    if font not in _FONT_CACHE:
        p = FONTS.get(font); _FONT_CACHE[font] = bpy.data.fonts.load(p) if p and os.path.exists(p) else None
    if _FONT_CACHE[font]: cu.font = _FONT_CACHE[font]
    to = bpy.data.objects.new('_neon', cu); bpy.context.scene.collection.objects.link(to)
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(to.evaluated_get(dg))
    xs = [v.co.x for v in me.vertices]; ys = [v.co.y for v in me.vertices]; bpy.data.meshes.remove(me)
    w0, h0 = max(xs) - min(xs), max(ys) - min(ys); cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    s = height / h0
    if width and w0 * s > width: s = width / w0
    cu.fill_mode = 'NONE'; cu.bevel_depth = r / s; cu.bevel_resolution = 0
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(to.evaluated_get(dg))
    bpy.data.objects.remove(to, do_unlink=True); bpy.data.curves.remove(cu)
    bm = bmesh.new(); bm.from_mesh(me); bpy.data.meshes.remove(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    bmesh.ops.translate(bm, vec=(-cx, -cy, 0), verts=bm.verts); bmesh.ops.scale(bm, vec=(s, s, s), verts=bm.verts)
    R(bm, PI / 2, 'X')
    return bm

def strip_bm(lo, hi):
    """Offener Streifen aus zwei Punktreihen (Folienband, Gurt)."""
    bm = bmesh.new(); A_ = [bm.verts.new(v) for v in lo]; B_ = [bm.verts.new(v) for v in hi]
    for i in range(len(lo) - 1):
        if (lo[i] - lo[i + 1]).length < 1e-6: continue
        bm.faces.new((A_[i], A_[i + 1], B_[i + 1], B_[i]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6); return bm

def neon_line(pts, r=.011):
    """Freie Neonröhre entlang einer Punktfolge (lokale Wandkoordinaten (x, y, z))."""
    return tube(pts, r, 6)

# ================================================================ Außenwände: Platzierung vor der äußeren Fassadenfläche
# Lokale Bauweise wie onwall(): Wandfläche bei y = 0, Teil ragt nach −y (zum Betrachter draußen), x = rechts aus Sicht des Betrachters, z = Welthöhe.
OUT_BASE = {'E': 16.36, 'S': -11.36, 'N': 11.36, 'W': -16.36}
OUT_ROT = {'E': WT['W'], 'S': WT['N'], 'N': WT['S'], 'W': WT['E']}
OUT_N = {'E': Vector((1, 0, 0)), 'S': Vector((0, -1, 0)), 'N': Vector((0, 1, 0)), 'W': Vector((-1, 0, 0))}
_ovs, _ops = [], []
for o in HALL:
    n = o['_orig']
    if o.type != 'MESH' or o.get('col') or n.startswith(('hall_far', 'hall_roof')): continue
    mw = o.matrix_world; base = len(_ovs)
    _ovs += [mw @ v.co for v in o.data.vertices]; _ops += [[base + i for i in p.vertices] for p in o.data.polygons]
BVH_OUT = BVHTree.FromPolygons(_ovs, _ops)

def opos(w, s, z, d=0.0):
    b = OUT_BASE[w]
    return {'E': Vector((b + d, s, z)), 'W': Vector((b - d, s, z)), 'S': Vector((s, b - d, z)), 'N': Vector((s, b + d, z))}[w]

def ofront(w, s, z, hw, hh, n=7):
    """Wie weit ragt die Fassade (Wellblech, Schilder, Lampen) im Rechteck s±hw, z±hh nach außen? → d der vordersten Fläche."""
    best = -1.0; nrm = OUT_N[w]; right = Vector((math.cos(OUT_ROT[w]), math.sin(OUT_ROT[w]), 0))
    for i in range(n):
        for j in range(n):
            p = opos(w, s, z, 1.2) + right * (-hw + 2 * hw * i / (n - 1)) + Vector((0, 0, -hh + 2 * hh * j / (n - 1)))
            hit = BVH_OUT.ray_cast(p, -nrm, 2.0)
            if hit[0] is not None: best = max(best, 1.2 - hit[3])
    return max(best, 0.0)

def outwall(bm, w, s, d=0.0):
    R(bm, OUT_ROT[w]); return move(bm, opos(w, s, 0, d))

def neon_board(k, place, x0, x1, z0, z1, rails=True, back=True):
    """Trägerprofile (Raceway) + Abstandshalter + Trafo-Kasten hinter einer Neonschrift; place(bm) setzt lokal gebautes Teil an die Wand."""
    if back:
        bd = BX(x0, x1, -.025, 0, z0, z1); recess(bd, (0, -1, 0), .03, .006); k(place(bd), 'decor_board', bev=(.008, 1))
    if rails:
        for zz in (z0 + (z1 - z0) * .22, z0 + (z1 - z0) * .72):
            k(place(BX(x0 + .06, x1 - .06, -.07, -.025, zz - .03, zz + .03)), 'decor_raceway', bev=(.006, 1))
        k(place(BX(x1 - .34, x1 - .1, -.11, -.025, z0 + .04, z0 + .2)), 'decor_raceway', bev=(.01, 1))       # Trafo
        k(place(dots_y([(x1 - .3, z0 + .17), (x1 - .14, z0 + .17)], -.111, .012)), 'decor_led')
    return z0, z1

def standoffs(k, place, pts, y0=-.07, y1=-.03):
    for x, z in pts: k(place(CY(.006, y1 - y0, (x, y0, z), 'Y', seg=6)), 'chrome')

# ================================================================ Bausteine für die Inseln
def euro_pallet(k, x, y, rz=0.0, z=0.0, seed=0):
    """Europalette 1,2 × 0,8 × 0,144 (Deckbretter, Klötze, Bodenbretter, Brandzeichen)."""
    rnd = random.Random(seed)
    for i, px in enumerate((-.5275, -.3, 0, .3, .5275)):          # Deckbretter quer
        w = .145 if i in (0, 4) else .1
        k(xf(B(w, .8, .022, px, 0, .122), rz, (x, y, z)), 'decor_pallet' if (i + seed) % 3 else 'decor_pallet_d', bev=(.003, 1))
    for py in (-.35, 0, .35):
        k(xf(B(1.2, .145 if py else .145, .022, 0, py, .1), rz, (x, y, z)), 'decor_pallet_d', bev=(.003, 1))
        for px in (-.525, 0, .525): k(xf(B(.145, .1 if py == 0 else .145, .078, px, py, .022), rz, (x, y, z)), 'decor_pallet', bev=(.004, 1))
        k(xf(B(1.2, .1, .022, 0, py, 0), rz, (x, y, z)), 'decor_pallet_d', bev=(.003, 1))
    tb = text_bm('EUR', height=.035, font='din'); R(tb, -PI / 2); move(tb, (-.6 - .004, -.35, .061)); k(xf(tb, rz, (x, y, z)), 'decor_ink')
    return z + .144

def card_box(k, cx, cy, z, w, d, h, rz=0.0, seed=0, label=True):
    rnd = random.Random(seed)
    k(xf(B(w, d, h, 0, 0, 0), rz, (cx, cy, z)), 'decor_card_box' if seed % 2 else 'decor_card_box2', bev=(.006, 1))
    k(xf(B(.07, d + .003, .002, 0, 0, h), rz, (cx, cy, z)), 'decor_tape')                       # Klebeband über den Deckel
    k(xf(B(.07, .002, .08, 0, -d / 2 - .001, h - .08), rz, (cx, cy, z)), 'decor_tape')
    k(xf(B(.07, .002, .08, 0, d / 2 + .001, h - .08), rz, (cx, cy, z)), 'decor_tape')
    if label and rnd.random() < .8:
        lx = rnd.uniform(-w * .25, w * .25)
        k(xf(B(.1, .002, .07, lx, -d / 2 - .002, h * .45), rz, (cx, cy, z)), 'decor_label')
        k(xf(dots_y([(lx - .03 + i * .012, h * .45 + .045) for i in range(5)], -d / 2 - .0055, .006, .03), rz, (cx, cy, z)), 'decor_ink')   # Strichcode
    if rnd.random() < .55:                                                    # Grifflöcher an den Stirnseiten
        for sx in (-1, 1): k(xf(B(.004, .1, .035, sx * (w / 2 + .002), 0, h * .7), rz, (cx, cy, z)), 'frame_dark')
    if rnd.random() < .4: k(xf(B(w * .86, .002, .022, 0, -d / 2 - .0025, .05), rz, (cx, cy, z)), 'sign_red' if seed % 3 else 'decor_map_w')   # Druckstreifen
    if rnd.random() < .25:
        k(xf(move(text_bm('↑↑' if False else 'THIS SIDE UP', height=.022, width=w * .7, font='din'), (0, -d / 2 - .004, h * .78)), rz, (cx, cy, z)), 'sign_red')

def ammo_can(k, cx, cy, z, rz=0.0, seed=0, big=False):
    """Munitionskasten (Stahl, oliv): Deckel mit Bügelverschluss, Klappgriff, Sicken, Schablonenschrift."""
    L, W, H = (.43, .24, .32) if big else (.3, .155, .19)
    k(xf(B(L, W, H - .03, 0, 0, 0), rz, (cx, cy, z)), 'decor_ammo', bev=(.008, 1))
    k(xf(B(L + .01, W + .01, .035, 0, 0, H - .035), rz, (cx, cy, z)), 'decor_ammo_d', bev=(.006, 1))
    for sx in (-1, 1): k(xf(B(.03, .004, H - .1, sx * L * .3, -W / 2 - .002, .04), rz, (cx, cy, z)), 'decor_ammo_d')      # Sicken
    k(xf(bar((-.07, 0, H + .004), (.07, 0, H + .004), .022, .01, nh=(0, 0, 1)), rz, (cx, cy, z)), 'gun_steel')          # Griff
    k(xf(B(.05, .02, .05, L / 2 - .025, 0, H - .06), rz, (cx, cy, z)), 'gun_steel', bev=(.004, 1))                     # Verschluss
    k(xf(B(L + .014, W + .014, .006, 0, 0, H - .042), rz, (cx, cy, z)), 'rubber')                                        # Dichtung
    k(xf(bar((L / 2 + .008, -W * .3, H - .03), (L / 2 + .008, W * .3, H - .07), .02, .006, nh=(1, 0, 0)), rz, (cx, cy, z)), 'gun_steel')   # Bügelhebel
    for sy in (-1, 1): k(xf(CY(.008, .04, (-L / 2 - .004, sy * W * .3, H - .03), 'Y', seg=6), rz, (cx, cy, z)), 'gun_steel')      # Scharniere
    if seed % 3 == 0:
        tb = text_bm('7.62' if seed % 2 else '5.56', height=H * .22, width=L * .5, font='din'); move(tb, (-L * .12, -W / 2 - .004, H * .5))
        k(xf(tb, rz, (cx, cy, z)), 'decor_stencil')
    return H

def weapon_crate(k, cx, cy, z, rz=0.0, seed=0, open_=False):
    """Lange olivgrüne Waffenkiste 1,25 × 0,46 × 0,3: Bretter, Eckbeschläge, Seilgriffe, Klappverschlüsse, Schablonenschrift."""
    L, W, H = 1.25, .46, .3
    for i in range(3):
        zz = i * H / 3
        k(xf(BX(-L / 2, L / 2, -W / 2, W / 2, zz + .002, zz + H / 3 - .002), rz, (cx, cy, z)), 'decor_olive' if (i + seed) % 2 else 'decor_olive_d', bev=(.004, 1))
    for sx in (-1, 1):
        for sy in (-1, 1):
            k(xf(BX(sx * L / 2 - (.06 if sx > 0 else -.0), sx * L / 2 + (0 if sx > 0 else .06), sy * W / 2 - (.008 if sy > 0 else 0), sy * W / 2 + (0 if sy > 0 else .008), 0, H),
                 rz, (cx, cy, z)), 'gun_steel', bev=(.003, 1))
        k(xf(tube([(sx * (L / 2 + .005), -.09, H * .55), (sx * (L / 2 + .05), -.06, H * .45), (sx * (L / 2 + .05), .06, H * .45), (sx * (L / 2 + .005), .09, H * .55)], .012, 6),
             rz, (cx, cy, z)), 'decor_rope')
    for x in (-L * .3, L * .3):
        k(xf(B(.06, .012, .07, x, -W / 2 - .006, H - .08), rz, (cx, cy, z)), 'gun_steel', bev=(.003, 1))        # Überfalle
        k(xf(torus(.012, .003, at=(x, -W / 2 - .014, H - .045), seg=8, seg2=4, axis='Z'), rz, (cx, cy, z)), 'gun_steel')
        k(xf(CY(.01, .09, (x, W / 2 + .008, H - .01), 'X', seg=8), rz, (cx, cy, z)), 'gun_steel')                # Scharnier hinten
    for sy in (-1, 1): k(xf(B(L - .14, .006, .012, 0, sy * (W / 2 + .003), H - .008), rz, (cx, cy, z)), 'gun_steel')   # Kantenschiene
    k(xf(B(.06, .002, H * .7, -L / 2 + .12, -W / 2 - .0035, H * .15), rz, (cx, cy, z)), 'decor_floor_y')              # Farbmarke
    tb = text_bm('RIFLE 2 EA · 7.62×39', height=.05, width=L * .6, font='din'); move(tb, (0, -W / 2 - .004, H * .55)); k(xf(tb, rz, (cx, cy, z)), 'decor_stencil')
    tb = text_bm('LOT 07-C&C  NET WT 18 KG', height=.025, width=L * .5, font='din'); move(tb, (0, -W / 2 - .004, H * .3)); k(xf(tb, rz, (cx, cy, z)), 'decor_stencil')
    if not open_:
        k(xf(B(L + .01, W + .01, .03, 0, 0, H), rz, (cx, cy, z)), 'decor_olive_d', bev=(.005, 1))
        return H + .03
    # offen: Schaumstoff-Einlage mit Aussparungen, Deckel hochgeklappt nach hinten
    k(xf(B(L - .05, W - .05, .02, 0, 0, H - .04), rz, (cx, cy, z)), 'decor_foam')
    for yy in (-.09, .09):
        k(xf(B(L * .72, .07, .021, -.05, yy, H - .039), rz, (cx, cy, z)), 'frame_dark')
        k(xf(B(.18, .035, .03, L * .22, yy - .02, H - .035), rz, (cx, cy, z)), 'frame_dark')
    lid = B(L + .01, .03, W + .01, 0, W / 2 + .02, H); k(xf(lid, rz, (cx, cy, z)), 'decor_olive_d', bev=(.005, 1))
    k(xf(B(L - .06, .02, W - .06, 0, W / 2 + .005, H + .03), rz, (cx, cy, z)), 'decor_foam')
    return H

def strap(k, pts, w=.045):
    for a, b in zip(pts, pts[1:]): k(bar(a, b, w, .004, nh=(0, 0, 1) if abs(a[2] - b[2]) < 1e-3 else (1, 0, 0)), 'decor_strap')

def cone(k, x, y, s=1.0):
    k(CY(.17 * s, .03, (x, y, 0), seg=4), 'decor_cone', bev=(.01, 1))
    k(loft([circ(.11 * s, .03, 14, x, y), circ(.025 * s, .5 * s, 14, x, y)], False, True), 'decor_cone')
    for z0, z1 in ((.2, .27), (.35, .4)):
        r0 = .11 * s - (.085 * s) * (z0 - .03) / (.47 * s); r1 = .11 * s - (.085 * s) * (z1 - .03) / (.47 * s)
        k(loft([circ(r0 + .002, z0 * s, 14, x, y), circ(r1 + .002, z1 * s, 14, x, y)], False, False), 'paint_w')

def tire(k, x, y, z, R_=.5, w=.28, rim=True, lying=True, rz=0.0):
    if lying:
        k(torus(R_ - w * .32, w * .5, at=(x, y, z + w / 2), seg=22, seg2=8, axis='Z'), 'decor_tire')
        for i in range(16):                       # Profilblöcke
            a = i * 2 * PI / 16 + rz
            k(xf(B(.06, .05, w * .8, 0, 0, 0), a, (x + (R_ - .01) * math.cos(a), y + (R_ - .01) * math.sin(a), z + w * .1)), 'decor_tire')
        if rim:
            k(CY(R_ * .5, w * .7, (x, y, z + w * .15), seg=18), 'decor_rim', bev=(.008, 1))
            for i in range(8):
                a = i * PI / 4; k(CY(.018, .02, (x + R_ * .32 * math.cos(a), y + R_ * .32 * math.sin(a), z + w * .85), seg=6), 'gun_steel')
            k(CY(R_ * .16, .03, (x, y, z + w * .85), seg=12), 'gun_steel')
            k(CY(R_ * .42, .008, (x, y, z + w * .86), seg=18), 'decor_rim')
            k(rod(Vector((x + R_ * .45, y, z + w * .8)), Vector((x + R_ * .45, y, z + w * .95)), .006, 5), 'rubber')            # Ventil
        k(torus(R_ - w * .02, .012, at=(x, y, z + w * .97), seg=22, seg2=4, axis='Z'), 'decor_tire')                          # Flankenwulst

def jerrycan(k, x, y, rz=0.0, mat='decor_jerry'):
    k(xf(B(.165, .35, .47, 0, 0, 0), rz, (x, y, 0)), mat, bev=(.02, 2))
    for sy in (-1, 1): k(xf(B(.168, .008, .3, 0, sy * .06, .08), rz, (x, y, 0)), mat)          # X-Prägung (vereinfacht)
    for py in (-.09, 0, .09): k(xf(bar((0, py - .035, .5), (0, py + .035, .5), .03, .02, nh=(1, 0, 0)), rz, (x, y, 0)), mat)   # drei Griffe
    k(xf(CY(.025, .05, (0, .14, .47), seg=10), rz, (x, y, 0)), 'gun_steel')

def sack(k, cx, cy, z, rz=0.0, seed=0, label=True):
    """Gewebesack 0,6 × 0,38 × 0,14 (Kissenform, Naht, Aufdruck)."""
    rnd = random.Random(seed)
    bm = B(.6, .38, .14, 0, 0, 0); bevel(bm, .045, 2); jitter(bm, .008, seed=seed)
    for v in bm.verts: v.co.z = max(0, v.co.z) * (1 - .25 * (abs(v.co.x) / .3) ** 4)
    k(xf(bm, rz + rnd.uniform(-.08, .08), (cx, cy, z)), 'decor_sack' if seed % 2 else 'decor_sack_d')
    k(xf(B(.02, .36, .03, .29, 0, .05), rz, (cx, cy, z)), 'decor_sack_d')                                            # Naht
    if label:
        k(xf(B(.22, .14, .002, -.02, 0, .142), rz, (cx, cy, z)), 'decor_label')
        k(xf(B(.18, .025, .002, -.02, .03, .1445), rz, (cx, cy, z)), 'sign_red'); k(xf(B(.14, .012, .002, -.02, -.025, .1445), rz, (cx, cy, z)), 'decor_ink')

def roll_container(k, cx, cy, rz=0.0):
    """Rollcontainer (Gitterwagen) 0,7 × 0,6 × 1,55 mit Zwischenboden, Rollen, Kartons darin."""
    T = lambda bm: xf(bm, rz, (cx, cy, 0)); W_, D_, H_ = .7, .6, 1.55
    k(T(BX(-W_ / 2, W_ / 2, -D_ / 2, D_ / 2, .1, .13)), 'decor_mesh', bev=(.005, 1))
    k(T(BX(-W_ / 2 + .02, W_ / 2 - .02, -D_ / 2 + .02, D_ / 2 - .02, .8, .82)), 'decor_mesh')
    for sx in (-1, 1):
        for sy in (-1, 1):
            k(T(CY(.04, .035, (sx * (W_ / 2 - .06), sy * (D_ / 2 - .06), .04), 'Y', seg=10)), 'rubber')
            k(T(BX(sx * (W_ / 2 - .06) - .02, sx * (W_ / 2 - .06) + .02, sy * (D_ / 2 - .06) - .02, sy * (D_ / 2 - .06) + .02, .06, .1)), 'gun_steel')
    for side in ('x', 'y'):                                                    # Gitterwände (drei Seiten, vorn offen)
        for sgn in ((-1, 1) if side == 'x' else (1,)):
            for i in range(9):
                t = -1 + 2 * i / 8
                if side == 'x': a, b = (sgn * W_ / 2, t * D_ / 2, .13), (sgn * W_ / 2, t * D_ / 2, H_)
                else: a, b = (t * W_ / 2, sgn * D_ / 2, .13), (t * W_ / 2, sgn * D_ / 2, H_)
                k(T(rod(Vector(a), Vector(b), .005, 4)), 'decor_mesh')
            for zz in (.13, .45, .8, 1.15, H_):
                if side == 'x': a, b = (sgn * W_ / 2, -D_ / 2, zz), (sgn * W_ / 2, D_ / 2, zz)
                else: a, b = (-W_ / 2, sgn * D_ / 2, zz), (W_ / 2, sgn * D_ / 2, zz)
                k(T(rod(Vector(a), Vector(b), .008 if zz in (.13, H_) else .005, 5)), 'decor_mesh')
    card_box(k, cx, cy, .13, .5, .4, .3, rz + .05, seed=21); card_box(k, cx, cy, .43, .42, .36, .24, rz - .08, seed=22)
    card_box(k, cx + .02, cy, .82, .56, .44, .32, rz + .03, seed=23)

def convex_loop(circles, n=12):
    """Konvexe Hülle mehrerer Kreise (y, z, r) als geschlossener Punktzug (für Keilriemen)."""
    P = [(y + r * math.cos(2 * PI * i / n), z + r * math.sin(2 * PI * i / n)) for y, z, r in circles for i in range(n)]
    P = sorted(set(P))
    def cross(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, hi = [], []
    for p in P:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(P):
        while len(hi) >= 2 and cross(hi[-2], hi[-1], p) <= 0: hi.pop()
        hi.append(p)
    h = lo[:-1] + hi[:-1]; return h + [h[0]]

# ================================================================ Insel A: Umschlagplatz
def build_island_a():
    k = Kit('mid_a')
    # Bodenmarkierung: gelber Rahmen mit Schraffur in den Ecken + Schablonenschrift (4 mm über dem Boden, nicht koplanar)
    x0, x1, y0, y1, t, zf = -4.15, -.75, -4.45, -.25, .08, .004
    for a in ((x0, x1, y0, y0 + t), (x0, x1, y1 - t, y1), (x0, x0 + t, y0, y1), (x1 - t, x1, y0, y1)):
        k(BX(a[0], a[1], a[2], a[3], 0, zf), 'decor_floor_y')
    for cx, cy, sx, sy in ((x0, y0, 1, 1), (x1, y1, -1, -1)):
        for i in range(4):
            o = .12 + i * .16
            k(bar((cx + sx * o, cy + sy * t, zf / 2), (cx + sx * t, cy + sy * o, zf / 2), .05, zf, nh=(0, 0, 1)), 'decor_floor_y')
    tb = text_bm('STAGING  B', height=.2, width=1.6, font='din'); R(tb, -PI / 2, 'X'); move(tb, (-2.4, -4.2, zf + .0005)); k(tb, 'decor_floor_y')
    # Palette 1 mit Kartons und Stretchfolie
    px, py, prz = -3.35, -3.55, .06
    z = euro_pallet(k, px, py, prz, seed=1)
    rnd = random.Random(4)
    layers = [[(-.3, -.2, .58, .38, .36), (.3, -.2, .58, .38, .36), (-.3, .2, .58, .38, .36), (.3, .2, .58, .38, .36)],
              [(-.3, 0, .56, .78, .3), (.3, -.2, .56, .38, .3), (.3, .2, .56, .38, .3)],
              [(-.18, -.1, .8, .55, .26), (.38, .12, .38, .5, .22)]]
    zz = z
    for li, L_ in enumerate(layers):
        hmax = 0
        for bi, (bx_, by_, w, d, h) in enumerate(L_):
            ca, sa = math.cos(prz), math.sin(prz)
            card_box(k, px + ca * bx_ - sa * by_, py + sa * bx_ + ca * by_, zz, w - .01, d - .01, h, prz + rnd.uniform(-.03, .03), seed=li * 7 + bi)
            hmax = max(hmax, h)
        zz += hmax
    # Stretchfolie: Spiralbänder um die unteren zwei Lagen (leicht abstehend, halb durchscheinend wirkend durch helle Farbe)
    for i in range(4):
        zc = z + .06 + i * .17
        ring = [Vector((x_, y_, zc + .03 * j / 8)) for j, (x_, y_) in enumerate([(-.6, -.4), (.6, -.4), (.6, .4), (-.6, .4), (-.6, -.4)])]
        pts = []
        for a, b in zip(ring, ring[1:]):
            for s_ in range(4): pts.append(a.lerp(b, s_ / 4))
        pts.append(ring[-1])
        band = strip_bm([Vector((p.x * 1.012, p.y * 1.02, p.z - .03)) for p in pts], [Vector((p.x * 1.012, p.y * 1.02, p.z + .03)) for p in pts])
        R(band, prz); k(move(band, (px, py, 0)), 'decor_film')
    # Rest der Folie hängt lose herunter
    k(move(jitter(xf(B(.18, .004, .5, 0, 0, 0), prz, (0, 0, 0)), .01, seed=3), (px + .6, py - .38, z + .02)), 'decor_film')
    # Lieferschein in der Hülle oben
    k(xf(B(.22, .3, .004, .1, .05, 0), prz + .2, (px, py, zz + .001)), 'decor_label')
    for sx in (-1, 1):                                                         # Kantenschutz-Winkel an den Stapelecken
        for sy in (-1, 1):
            cx0, cy0 = sx * .605, sy * .405; ang = math.atan2(sy, sx)
            for a2 in (ang - PI / 4 * sx * sy, ang + PI / 4 * sx * sy):
                pass
            kb = BX(-.05, .004, -.004, .05, z + .02, zz - .02) if False else None
            k(xf(BX(cx0 - (.05 if sx > 0 else -.004), cx0 + (.004 if sx > 0 else .05), cy0 - .004, cy0 + .004, z + .02, zz - .02) if False else BX(min(cx0, cx0 - sx * .05), max(cx0, cx0 - sx * .05), cy0 - .003, cy0 + .003, z + .02, zz - .02), prz, (px, py, 0)), 'decor_card_box2')
            k(xf(BX(cx0 - .003, cx0 + .003, min(cy0, cy0 - sy * .05), max(cy0, cy0 - sy * .05), z + .02, zz - .02), prz, (px, py, 0)), 'decor_card_box2')
    colr(px, py, 1.22, .82, 0, zz, prz, 'Palette Kartons')
    # Palette 2: Munitionskästen in drei Lagen mit zwei orangen Spanngurten
    qx, qy, qrz = -1.85, -3.7, -.04
    z = euro_pallet(k, qx, qy, qrz, seed=2)
    zz = z; ca, sa = math.cos(qrz), math.sin(qrz)
    for lay in range(3):
        big = lay == 0
        nx, ny = (2, 3) if big else (4, 4)
        L_, W_ = (.43, .24) if big else (.3, .155)
        h = 0
        for ix in range(nx):
            for iy in range(ny):
                lx = (ix - (nx - 1) / 2) * (L_ + .02) * (1.0 if big else 1.0); ly = (iy - (ny - 1) / 2) * (W_ + .02)
                if not big and lay == 2 and ix == 3 and iy >= 2: continue      # oben eine Lücke
                h = ammo_can(k, qx + ca * lx - sa * ly, qy + sa * lx + ca * ly, zz, qrz, seed=ix + iy + lay, big=big)
        zz += h + .004
    for gx in (-.3, .3):          # Spanngurte über alles (von Palettenunterkante über die Kästen)
        P = [(gx, -.42, .06), (gx, -.42, zz + .01), (gx, .42, zz + .01), (gx, .42, .06)]
        Pw = [(qx + ca * a - sa * b, qy + sa * a + ca * b, c) for a, b, c in P]
        k(bar(Pw[0], Pw[1], .045, .004, nh=(-sa, ca, 0) if False else (sa * 0 + -sa, ca, 0)), 'decor_strap')
        k(bar(Pw[1], Pw[2], .045, .004, nh=(0, 0, 1)), 'decor_strap')
        k(bar(Pw[2], Pw[3], .045, .004, nh=(-sa, ca, 0)), 'decor_strap')
        rx_, ry_ = qx + ca * gx - sa * (-.425), qy + sa * gx + ca * (-.425)
        k(xf(B(.07, .03, .09, 0, 0, 0), qrz, (rx_, ry_, zz * .55)), 'gun_steel', bev=(.005, 1))      # Ratsche
    colr(qx, qy, 1.22, .82, 0, zz, qrz, 'Palette Munition')
    # Waffenkisten: zwei gestapelt + eine offen daneben (längs x)
    wx, wy = -3.05, -1.3
    h1 = weapon_crate(k, wx, wy, 0, .03, seed=1)
    h2 = weapon_crate(k, wx + .02, wy + .01, h1, -.02, seed=2)
    weapon_crate(k, wx + .05, wy - .02, h1 + h2, .05, seed=3, open_=True)
    colr(wx + .02, wy, 1.33, .56, 0, h1 + h2 + .3, 0, 'Waffenkisten')
    roll_container(k, -3.75, -2.45, .04); colr(-3.75, -2.45, .72, .62, 0, 1.56, .04, 'Rollcontainer')
    # Palette mit Säcken (quer)
    sx_, sy_, srz = -1.65, -2.6, PI / 2
    zs = euro_pallet(k, sx_, sy_, srz, seed=5); ca, sa = math.cos(srz), math.sin(srz)
    for lay in range(2):
        for j in range(3):
            lx, ly = (-.38 + j * .38, 0) if lay == 0 else (-.19 + (j % 2) * .38, 0)
            if lay == 1 and j == 2: break
            sack(k, sx_ + ca * ly - sa * lx, sy_ + sa * ly + ca * lx, zs + lay * .13, srz + PI / 2, seed=lay * 3 + j, label=lay == 1 or j == 1)
    colr(sx_, sy_, 1.22, .82, 0, zs + .28, srz, 'Palette Säcke')
    weapon_crate(k, -1.6, -1.7, 0, 0, seed=4)
    colr(-1.6, -1.7, 1.33, .56, 0, .33, 0, 'Waffenkiste flach')
    # Klemmbrett + Becher auf der flachen Kiste, Folienabroller angelehnt
    k(xf(B(.23, .32, .006, 0, 0, 0), .5, (-1.8, -1.68, .332)), 'decor_wood_c', bev=(.002, 1))
    k(xf(B(.2, .27, .002, 0, -.01, .006), .5, (-1.8, -1.68, .332)), 'paper')
    k(xf(B(.08, .03, .015, 0, .14, .006), .5, (-1.8, -1.68, .332)), 'chrome')
    k(CY(.04, .1, (-1.3, -1.78, .332), seg=12), 'sign_red'); k(CY(.033, .003, (-1.3, -1.78, .432), seg=12), 'decor_oil')
    # Folienabroller (Stange + Rolle) an Palette 1 gelehnt
    a0, a1 = Vector((-2.62, -3.05, 0)), Vector((-2.64, -3.1, 1.05))
    k(rod(a0, a1, .012, 6), 'steel_grey'); k(rod(a0 + Vector((0, .0, .25)), a0 + Vector((.0, -.0, .25)) + (a1 - a0).normalized() * .45, .055, 14), 'decor_film')
    k(rod(a1, a1 + Vector((.08, 0, .02)), .016, 6), 'rubber')
    colr(-2.63, -3.07, .15, .15, 0, 1.05, 0, 'Abroller')
    # Warnaufsteller (A-Rahmen) + zwei Leitkegel an der Ecke zum Hauptweg
    ax, ay = -1.05, -.55
    for sgn in (-1, 1):
        pl = BX(-.2, .2, -.012, .012, 0, .62); R(pl, sgn * .22, 'X'); move(pl, (0, sgn * .12, 0)); k(xf(pl, .6, (ax, ay, 0)), 'decor_floor_y', bev=(.006, 1))
        tb = text_bm('CAUTION', height=.06, width=.3, font='din'); R(tb, sgn * .22, 'X'); move(tb, (0, sgn * .12 + sgn * .015 * 0 - (.0135 if sgn < 0 else -.0135) * 1, .45))
        if sgn > 0: R(tb, PI, 'Z', (0, sgn * .12, 0))
        k(xf(tb, .6, (ax, ay, 0)), 'decor_ink')
        tb = text_bm('FORKLIFT', height=.04, width=.3, font='din'); R(tb, sgn * .22, 'X'); move(tb, (0, sgn * .12 - (.0135 if sgn < 0 else -.0135), .34))
        if sgn > 0: R(tb, PI, 'Z', (0, sgn * .12, 0))
        k(xf(tb, .6, (ax, ay, 0)), 'decor_ink')
    colr(ax, ay, .45, .45, 0, .62, .6, 'Warnaufsteller')
    cone(k, -4.0, -.4); cone(k, -4.0, -4.3); cone(k, -.95, -4.2, .9)
    for cx_, cy_ in ((-4.0, -.4), (-4.0, -4.3), (-.95, -4.2)): colr(cx_, cy_, .3, .3, 0, .5, 0, 'Kegel')
    done(k, 'mid_a', True)

# ================================================================ Insel B: Kleinwagen unter Plane (schräger Streifen)
def build_island_b():
    k = Kit('mid_b')
    cx, cy = 4.0, -2.02; rz = math.atan2(-.898, .439); SX = .92          # SX: Kleinwagen (3,45 m), sonst < 0,8 m an nav_22-23 / nav_39-41          # Längsachse entlang des Streifens (Front zeigt nach Süden)
    L, W = 3.75, 1.68
    # Plane: geschlossene Querschnitte (fast senkrechte Seiten, runde Schultern, Saum auf Radhöhe → Reifen schauen unten heraus),
    # an beiden Enden ein abgehängter, kleinerer Ring + Deckel; Falten als leichte Wellen. Längsschnitt (x vorn +): (x, Höhe, halbe Breite)
    prof = [(-1.86, .66, .66), (-1.7, .8, .74), (-1.2, .86, .78), (-.75, 1.3, .7), (.35, 1.34, .7), (.85, .92, .78), (1.18, .9, .78)]   # vorn zurückgeschlagen (Haube frei)
    hem = .3; rings = []; rnd = random.Random(7)
    def ring(x, h, hw, i):
        pts = []
        for j in range(17):
            a = PI * j / 16; c, sn = math.cos(a), math.sin(a)
            yy = -math.copysign(abs(c) ** .3, c) * hw; zz = hem + (h - hem) * sn ** .45
            fold = .02 * math.sin(j * 1.7 + i * 2.1) * sn + rnd.uniform(-.006, .006)
            pts.append(Vector((x * SX, yy * (1 + fold), zz + fold * .5)))
        return pts
    x0, h0, w0 = prof[0]; rings.append(ring(x0 - .06, h0 * .82, w0 * .9, 0))
    for i, (x, h, hw) in enumerate(prof):
        rings.append(ring(x, h, hw, i))
        if i < len(prof) - 1:
            x2, h2, hw2 = prof[i + 1]; rings.append(ring((x + x2) / 2, (h + h2) / 2, (hw + hw2) / 2, i + .5))
    x1, h1, w1 = prof[-1]; rings.append(ring(x1 + .03, h1 * .97, w1 * .99, 9))
    tarp = loft(rings, True, True)
    R(tarp, rz); k(move(tarp, (cx, cy, 0)), 'decor_tarp')
    RM = Matrix.Rotation(rz, 3, 'Z'); WP = lambda v: tuple(RM @ Vector(v) + Vector((cx, cy, 0)))
    def CAR(bm): R(bm, rz); return move(bm, (cx, cy, 0))
    # zurückgeschlagene Plane: Rolle quer über die Karosserie
    fold = [Vector((1.2 * SX + .02, p.y * 1.03, p.z + .025)) for p in ring(1.2, .9, .78, 3)]
    k(CAR(tube(fold, .045, 8)), 'decor_tarp_d')
    # sichtbarer Vorderwagen: Haube, Kotflügel, Grill mit Lamellen, Scheinwerfer, Blinker
    k(CAR(BX(1.12, 1.62, -.74, .74, .3, .74)), 'decor_carpaint', bev=(.05, 3))
    hood = BX(1.1, 1.6, -.66, .66, .74, .79); recess(hood, (0, 0, 1), .05, -.006); k(CAR(hood), 'decor_carpaint', bev=(.02, 2))
    k(CAR(BX(1.6, 1.66, -.42, .42, .42, .6)), 'frame_dark', bev=(.01, 1))
    for i in range(6): k(CAR(BX(1.655, 1.668, -.4, .4, .44 + i * .028, .452 + i * .028)), 'chrome')
    for s_ in (-1, 1):
        k(CAR(CY(.085, .03, (1.64, s_ * .56, .6), 'X', seg=16)), 'chrome'); k(CAR(CY(.07, .012, (1.66, s_ * .56, .6), 'X', seg=16)), 'decor_glass')
        k(CAR(BX(1.6, 1.655, s_ * .56 - .06, s_ * .56 + .06, .45, .5)), 'decor_ind')
        k(CAR(BX(1.2, 1.5, s_ * .745 - .004, s_ * .745 + .004, .45, .47)), 'chrome')                               # Zierleiste
    tb = text_bm('C&C 07', height=.06, width=.4, font='din'); R(tb, -PI / 2); move(tb, (1.742, 0, .265)); k(CAR(tb), 'decor_ink')
    # orange Spanngurte über die Plane mit Ratschen
    for xs in (-.55, .45):
        st = ring(xs, [h for x, h, hw in prof if True][0] if False else (1.32 if -.75 <= xs <= .35 else .9), .79, 1)
        pts = [Vector((xs * SX, p.y * 1.025, p.z + .014)) for p in st]
        for a_, b_ in zip(pts, pts[1:]):                                     # Gurt als flache Quader entlang der Plane (beidseitig sichtbar)
            nrm = Vector((0, a_.y + b_.y, a_.z + b_.z - 2 * .6)).normalized() if (a_ - b_).length > 1e-4 else Vector((0, 0, 1))
            k(CAR(bar(a_, b_, .045, .006, nh=tuple(nrm))), 'decor_strap')
        k(CAR(BX(xs * SX - .035, xs * SX + .035, .8, .83, .5, .58)), 'gun_steel', bev=(.005, 1))
    for s_ in (-1, 1): k(CAR(move(dome(.09, seg=10, rings=3, h=.06), (.66 * SX, s_ * .8, .92))), 'decor_tarp')       # Spiegel unter der Plane
    # Ladegerät am Boden, Kabel unter die Plane zur Batterie
    chg = WP((.7, -1.15, 0))
    k(xf(BX(-.13, .13, -.09, .09, 0, .17), rz, chg), 'decor_chest', bev=(.015, 1)); k(xf(BX(-.08, .08, -.092, -.088, .08, .14), rz, chg), 'screen')
    k(xf(bar((-.09, 0, .17), (.09, 0, .17), .025, .015, nh=(0, 1, 0)), rz, chg), 'frame_dark')
    k(tube(sag(WP((.75, -1.06, .12)), WP((1.25, -.74, .34)), .12, 8), .007, 5), 'sign_red')
    k(tube(sag(WP((.65, -1.06, .12)), WP((1.3, -.7, .3)), .1, 8), .007, 5), 'frame_dark')
    colr(chg[0], chg[1], .3, .3, 0, .2, rz, 'Ladegerät')
    # Spannseile unter der Karosserie (sichtbare Schlaufen am Saum) + Ösen
    for x in (-1.1, 0, 1.1):
        for s_ in (-1, 1):
            p = Vector((x, s_ * .78, hem + .01)); R_ = Matrix.Rotation(rz, 3, 'Z')
            k(move(torus(.025, .006, at=(0, 0, 0), seg=8, seg2=4, axis='Y'), tuple(R_ @ p + Vector((cx, cy, 0)))), 'chrome')
            k(rod(R_ @ p + Vector((cx, cy, 0)), R_ @ Vector((x * .9, s_ * .35, .16)) + Vector((cx, cy, 0)), .006, 5), 'decor_rope')
    # Räder unter dem Saum (Reifen + Felge), Stoßstange vorn und Kennzeichenhalter schauen heraus
    for x in (-1.15, 1.1):
        for s_ in (-1, 1):
            p = Matrix.Rotation(rz, 3, 'Z') @ Vector((x, s_ * .7, .3)) + Vector((cx, cy, 0))
            wb = torus(.22, .085, at=(0, 0, 0), seg=18, seg2=8, axis='Y'); R(wb, rz); k(move(wb, tuple(p)), 'decor_tire')
            hb = CY(.15, .06, (0, s_ * .04, 0), 'Y', seg=14); R(hb, rz); k(move(hb, tuple(p)), 'decor_rim')
            for j in range(5):                                                   # Radkappe mit Speichen
                a = j * 2 * PI / 5; sp = BX(-.012, .012, s_ * .072 - .004, s_ * .072 + .004, .02, .12); R(sp, a, 'Y'); R(sp, rz); k(move(sp, tuple(p)), 'chrome')
            cc = CY(.04, .02, (0, s_ * .08, 0), 'Y', seg=10); R(cc, rz); k(move(cc, tuple(p)), 'chrome')
    bp = BX(1.64, 1.73, -.58, .58, .2, .32); R(bp, rz); k(move(bp, (cx, cy, 0)), 'decor_bumper', bev=(.02, 2))
    bp = BX(-1.73, -1.64, -.56, .56, .22, .32); R(bp, rz); k(move(bp, (cx, cy, 0)), 'decor_bumper', bev=(.02, 2))
    lp = BX(1.73, 1.74, -.24, .24, .22, .31); R(lp, rz); k(move(lp, (cx, cy, 0)), 'paint_w')
    # Unterlegkeile + Kanister
    for x in (1.1 + .3, -1.15 - .3):
        wk = prism([(-.1, 0), (.1, 0), (-.1, .12)], .12, -.06); R(wk, rz); k(move(wk, tuple(Matrix.Rotation(rz, 3, 'Z') @ Vector((x, .7, 0)) + Vector((cx, cy, 0)))), 'decor_cone')
    for f in (-1, 0, 1):             # drei Stücke entlang der Längsachse (die Prüfung rechnet mit achsparallelen Hüllen)
        c3 = Matrix.Rotation(rz, 3, 'Z') @ Vector((f * L * SX * .3, 0, 0)) + Vector((cx, cy, 0)); colr(c3.x, c3.y, L * SX * .3, W * .95, 0, 1.36, rz, 'Auto')
    jerrycan(k, 3.3, -3.75, 0.0, 'sign_red'); colr(3.3, -3.75, .2, .38, 0, .53, 0, 'Kanister')
    done(k, 'mid_b', True)

# ================================================================ Insel D: Lkw-Werkstatt (Werkstattkran mit Motor, Reifen, Werkzeugwagen)
def build_island_d():
    k = Kit('mid_d')
    # Werkstattkran: H-Fuß mit Lenkrollen, Mast, Ausleger mit Hydraulikzylinder, Kette + Haken, Motorblock hängt in 0,45 m
    hx, hy, hrz = 6.3, 2.75, 0.0
    T = lambda bm: xf(bm, hrz, (hx, hy, 0))
    for sy in (-1, 1):
        k(T(BX(-.55, .75, sy * .38 - .045, sy * .38 + .045, .09, .17)), 'decor_hoist', bev=(.01, 1))
        for x in (-.5, .7):
            k(T(CY(.05, .04, (x, sy * .38, .05), 'Y', seg=12)), 'rubber'); k(T(BX(x - .03, x + .03, sy * .38 - .03, sy * .38 + .03, .07, .1)), 'gun_steel')
    k(T(BX(-.6, -.5, -.42, .42, .09, .19)), 'decor_hoist', bev=(.01, 1))
    k(T(BX(-.58, -.48, -.06, .06, .19, 1.55)), 'decor_hoist', bev=(.012, 1))                       # Mast
    k(T(bar((-.53, 0, .5), (-.18, 0, .19), .07, .05, nh=(0, 1, 0))), 'decor_hoist')                # Strebe
    boom0, boom1 = Vector((-.53, 0, 1.5)), Vector((.72, 0, 1.78))
    k(T(bar(boom0, boom1, .09, .07, nh=(0, 1, 0))), 'decor_hoist')
    k(T(rod(Vector((-.53, 0, .75)), Vector((.05, 0, 1.6)), .04, 10)), 'frame_dark'); k(T(rod(Vector((-.25, 0, 1.17)), Vector((.05, 0, 1.6)), .025, 10)), 'chrome')   # Hydraulik
    k(T(rod(Vector((-.6, .05, .85)), Vector((-.85, .12, .62)), .012, 6)), 'frame_dark')               # Pumpenhebel
    tb = text_bm('2 TON', height=.05, width=.3, font='din'); move(tb, (.1, -.046, 1.66)); R(tb, math.atan2(.28, 1.25), 'Y', (.1, -.046, 1.66)); k(T(tb), 'frame_dark')
    hook = Vector((.7, 0, 1.68))
    for i in range(9):                                                                              # Kettenglieder
        z0 = 1.68 - i * .05
        k(T(torus(.018, .005, at=(.7, 0, z0), seg=8, seg2=4, axis='Y' if i % 2 else 'X')), 'gun_steel')
    k(T(torus(.04, .01, at=(.7, 0, 1.2), seg=10, seg2=4, axis='Y')), 'gun_steel')
    # Motorblock (V8-artig): Block, Ölwanne, zwei Ventildeckel (rot), Krümmer, Riemenscheiben vorn
    mz = .62
    k(T(BX(.35, 1.05, -.24, .24, mz, mz + .36)), 'decor_engine', bev=(.02, 2))
    k(T(BX(.4, 1.0, -.2, .2, mz - .14, mz)), 'decor_engine', bev=(.015, 1))
    for sy in (-1, 1):
        vc = BX(.38, 1.02, -.09, .09, 0, .08); R(vc, sy * .55, 'X'); move(vc, (0, sy * .24, mz + .36)); k(T(vc), 'decor_engine_r', bev=(.015, 2))
        for i in range(4): k(T(rod(Vector((.45 + i * .16, sy * .26, mz + .2)), Vector((.45 + i * .16, sy * .34, mz + .12)), .022, 8)), 'decor_rust')
    for i, r in enumerate((.11, .08, .06)): k(T(CY(r, .03, (1.06 + i * .035, 0, mz + .12 + i * .08), 'X', seg=16)), 'gun_steel' if i else 'frame_dark')
    k(T(BX(.6, .8, -.1, .1, mz + .42, mz + .5)), 'decor_engine', bev=(.01, 1))
    for sx in (.5, .9): k(T(tube([(.7, 0, 1.2), (sx, -.15, mz + .5), (sx, -.2, mz + .36)], .006, 5)), 'gun_steel')    # Kette am Motor
    k(T(BX(.25, 1.15, -.35, .35, 0, .012)), 'decor_oil')                                            # Ölwanne am Boden
    belt = [Vector((1.085, y, z)) for y, z in convex_loop([(0, mz + .12, .115), (.17, mz + .34, .06), (-.13, mz + .3, .065)])]
    k(T(tube(belt, .009, 4)), 'rubber')                                                              # Keilriemen
    k(T(CY(.065, .12, (1.02, .17, mz + .34), 'X', seg=14)), 'gun_steel'); k(T(CY(.06, .02, (1.085, .17, mz + .34), 'X', seg=12)), 'frame_dark')   # Lichtmaschine
    k(T(CY(.07, .02, (1.085, -.13, mz + .3), 'X', seg=12)), 'frame_dark')
    k(T(CY(.17, .07, (.7, 0, mz + .54), seg=20)), 'decor_engine_r', bev=(.01, 1)); k(T(CY(.03, .03, (.7, 0, mz + .61), seg=6)), 'chrome')   # Luftfilter
    for sy in (-1, 1):
        k(T(tube([(.42, sy * .36, mz + .14), (.35, sy * .4, mz + .02), (.22, sy * .38, mz - .12), (.1, sy * .3, mz - .2)], .028, 8)), 'decor_rust')   # Krümmer
        for i in range(4): k(T(tube(sag((.45 + i * .16, sy * .3, mz + .3), (.25, sy * .05, mz + .52), .04, 5), .004, 4)), 'sign_red')   # Zündkabel
    k(T(CY(.04, .1, (.25, 0, mz + .45), seg=10)), 'frame_dark'); k(T(CY(.05, .02, (.25, 0, mz + .55), seg=10)), 'sign_red')   # Verteiler
    k(T(rod(Vector((.95, -.22, mz + .2)), Vector((.98, -.24, mz + .5)), .004, 4)), 'chrome'); k(T(torus(.015, .004, at=(.98, -.24, mz + .51), seg=8, seg2=3, axis='Z')), 'decor_floor_y')   # Ölmessstab
    # Lappen über dem Fuß des Krans
    rag = jitter(B(.25, .2, .01, 0, 0, 0), .02, seed=4); R(rag, .3, 'X'); k(T(move(rag, (-.45, .38, .19))), 'paper')
    k(T(BX(.27, 1.13, -.33, .33, .012, .045)), 'gun_steel') if False else None
    colr(hx + .1, hy, 1.45, .95, 0, 1.8, hrz, 'Werkstattkran')
    # Reifenstapel (Lkw-Reifen) und ein angelehnter Reifen
    tx, ty = 8.0, 2.35
    z = 0
    for i in range(3):
        tire(k, tx + (i % 2) * .03, ty, z, .5, .3, rim=i < 2, rz=i * .4); z += .3
    colr(tx + .015, ty, 1.05, 1.05, 0, z, 0, 'Reifen')
    # Werkzeugwagen (rot, 7 Schubladen, Griffleisten, Rollen, Werkzeug obenauf)
    cx_, cy_, crz = 6.0, 3.55, .0
    C = lambda bm: xf(bm, crz, (cx_, cy_, 0))
    k(C(BX(-.36, .36, -.23, .23, .12, .98)), 'decor_chest', bev=(.015, 2))
    for i in range(7):
        z0 = .16 + i * .115
        k(C(BX(-.33, .33, -.236, -.23, z0, z0 + .1)), 'decor_chest', bev=(.004, 1))
        k(C(BX(-.24, .24, -.255, -.236, z0 + .07, z0 + .085)), 'chrome', bev=(.003, 1))
    for sx in (-1, 1):
        for sy in (-1, 1): k(C(CY(.045, .035, (sx * .29, sy * .17, .045), 'X', seg=10)), 'rubber'); k(C(BX(sx * .29 - .03, sx * .29 + .03, sy * .17 - .03, sy * .17 + .03, .08, .12)), 'gun_steel')
    k(C(tube([(-.36, -.15, .9), (-.44, -.15, .9), (-.44, .15, .9), (-.36, .15, .9)], .014, 6)), 'chrome')
    tb = text_bm('C&C TOOLS', height=.035, width=.3, font='impact'); move(tb, (0, -.2565, .95)); k(C(tb), 'paint_w')
    k(C(BX(-.3, .05, -.06, .06, .98, 1.02)), 'frame_dark', bev=(.004, 1))                         # Ratschenkasten
    k(C(rod(Vector((.1, -.1, 1.0)), Vector((.32, .05, 1.0)), .012, 6)), 'chrome'); k(C(CY(.025, .03, (.1, -.1, .985), seg=8)), 'chrome')
    k(C(BX(.0, .3, .08, .2, .98, 1.0)), 'decor_rag' if 'decor_rag' in PAL else 'paper')
    for i, L_ in enumerate((.2, .18, .16, .14, .12, .1)):                                        # Schlüsselreihe
        x = -.28 + i * .045; k(C(bar((x, -.18, 1.026), (x, -.18 + L_, 1.026), .014, .005, nh=(0, 0, 1))), 'chrome')
        k(C(torus(.014, .005, at=(x, -.18 + L_ + .01, 1.026), seg=8, seg2=3, axis='Z')), 'chrome')
    for i, col in enumerate(('sign_red', 'decor_floor_y', 'decor_map_w')):                         # Schraubendreher
        y = -.08 + i * .05; k(C(rod(Vector((.08, y, 1.03)), Vector((.22, y, 1.03)), .004, 5)), 'chrome'); k(C(CY(.013, .08, (.04, y, 1.03), 'X', seg=8)), col)
    k(C(rod(Vector((.12, .12, 1.035)), Vector((.3, .14, 1.035)), .012, 6)), 'wood'); k(C(BX(.28, .34, .09, .19, 1.02, 1.05)), 'gun_steel', bev=(.004, 1))   # Hammer
    # offene Schublade mit Nüssen
    z0 = .16 + 5 * .115
    k(C(BX(-.32, .32, -.46, -.24, z0, z0 + .095)), 'frame_dark'); k(C(BX(-.33, .33, -.466, -.46, z0, z0 + .1)), 'decor_chest', bev=(.004, 1))
    k(C(BX(-.24, .24, -.486, -.466, z0 + .07, z0 + .085)), 'chrome')
    for i in range(10): k(C(CY(.012 + (i % 5) * .002, .03, (-.26 + i * .055, -.35 - (i % 2) * .06, z0 + .03), seg=8)), 'chrome')
    # Rollbrett (Liegebrett mit Kopfpolster und Lenkrollen)
    rbx, rby, rrz = 5.95, 2.02, .1
    RB = lambda bm: xf(bm, rrz, (rbx, rby, 0))
    k(RB(BX(-.46, .46, -.2, .2, .07, .1)), 'frame_dark', bev=(.02, 2)); k(RB(BX(-.42, .3, -.17, .17, .1, .12)), 'decor_chest', bev=(.015, 2))
    k(RB(BX(.3, .44, -.15, .15, .1, .15)), 'decor_chest', bev=(.02, 2))
    for sx in (-.38, 0, .38):
        for sy in (-.15, .15): k(RB(CY(.03, .025, (sx, sy, .035), 'Y', seg=8)), 'rubber')
    colr(rbx, rby, .94, .42, 0, .16, rrz, 'Rollbrett')
    # zwei Unterstellböcke
    for j, (bx_, by_) in enumerate(((8.07, 3.12), (8.32, 3.22))):
        for i in range(3):
            a = i * 2 * PI / 3 + j; k(rod(Vector((bx_ + .13 * math.cos(a), by_ + .13 * math.sin(a), 0)), Vector((bx_, by_, .3)), .012, 5), 'decor_engine_r')
        k(CY(.025, .27, (bx_, by_, .43), seg=8), 'gun_steel'); k(BX(bx_ - .05, bx_ + .05, by_ - .025, by_ + .025, .56, .59), 'gun_steel')   # Stütze bis unter die Auflage
    colr(8.195, 3.17, .5, .4, 0, .58, 0, 'Unterstellböcke')
    # Ölkanne
    k(CY(.06, .16, (7.3, 1.98, .08), seg=12), 'decor_chest', bev=(.005, 1)); k(rod(Vector((7.34, 1.98, .15)), Vector((7.45, 1.98, .26)), .006, 5), 'gun_steel')
    colr(7.3, 1.98, .14, .14, 0, .17, 0, 'Ölkanne')
    colr(cx_, cy_, .9, .55, 0, 1.03, crz, 'Werkzeugwagen')
    # zwei Kanister am Reifenstapel
    jerrycan(k, 7.2, 3.6, .4); jerrycan(k, 7.55, 3.55, .1, 'sign_red')
    colr(7.37, 3.58, .78, .48, 0, .53, .25, 'Kanister D')
    done(k, 'mid_d', True)

# ================================================================ Neon außen
def build_neon_out():
    # N1 Ostgiebel: „CRATE & CALIBER“ zwischen UNIT-7-Schild (bis z 6,5) und Lüftungsgitter (ab 7,55)
    k = Kit('neon_logo'); w, s0, zc = 'E', 0.0, 7.0
    d0 = ofront(w, s0, zc, 3.4, .3)
    P = lambda bm: outwall(bm, w, s0, d0)
    neon_board(k, P, -3.45, 3.45, zc - .32, zc + .32, back=False)
    standoffs(k, P, [(x, zc + dz) for x in (-3.1, -1.6, 0, 1.6, 3.1) for dz in (-.25, .25)])
    for part, x, mat in (('CRATE', -1.85, 'decor_neon_y'), ('&', -.05, 'decor_neon_r'), ('CALIBER', 1.75, 'decor_neon_y')):
        tb = neon_bm(part, .46, 2.6 if part != '&' else .4, 'din', .013); move(tb, (x, -.09, zc + .02)); k(P(tb), mat)
    k(P(neon_line([(-3.2, -.09, zc - .3), (3.2, -.09, zc - .3)], .009)), 'decor_neon_b')                   # Unterstrich
    for sx in (-1, 1):                                                                                      # Patrone als Röhrenumriss
        bx_ = sx * 3.32
        k(P(neon_line([(bx_ - .06 * sx, -.09, zc - .18), (bx_ - .06 * sx, -.09, zc + .1), (bx_, -.09, zc + .2), (bx_ + .06 * sx, -.09, zc + .1), (bx_ + .06 * sx, -.09, zc - .18), (bx_ - .06 * sx, -.09, zc - .18)], .008)), 'decor_neon_r')
    k(P(tube([(3.28, -.07, zc - .3), (3.5, -.05, zc - .9), (3.55, -.03, 5.2)], .009, 6)), 'rubber')
    done(k, 'neon_logo', False, ground=False)
    # N2 senkrechtes Ausleger-Schild „OPEN“ (doppelseitig) an der Ostwand nahe der Nordecke, z 4,8…6,7 (über dem Hof-Sperrbereich)
    k = Kit('neon_blade'); w, s0, z0, z1 = 'E', 10.2, 4.85, 6.75
    d0 = ofront(w, s0, (z0 + z1) / 2, .1, (z1 - z0) / 2)
    base = OUT_BASE[w] + d0
    for zz in (z0 + .15, z1 - .15):                                                                         # Wandkonsolen
        k(BX(base, base + .95, s0 - .025, s0 + .025, zz - .03, zz + .03), 'decor_raceway', bev=(.006, 1))
        k(BX(base, base + .02, s0 - .09, s0 + .09, zz - .09, zz + .09), 'decor_raceway', bev=(.004, 1))
    k(BX(base + .2, base + .95, s0 - .07, s0 + .07, z0, z1), 'decor_board', bev=(.02, 2))
    for sy in (-1, 1):                                                                                      # Glühbirnen-Rand je Seite
        for i in range(14):
            t = i / 13; zz = z0 + .05 + (z1 - z0 - .1) * t
            for xx in (base + .25, base + .9): k(CY(.014, .012, (xx, s0 + sy * .072, zz), 'Y', seg=8), 'decor_neon_w')
        for j, ch in enumerate('OPEN'):
            tb = neon_bm(ch, .3, .3, 'din', .011)
            if sy > 0: R(tb, PI)
            move(tb, (base + .575, s0 + sy * .09, z1 - .3 - j * .4)); k(tb, 'decor_neon_r')
        tb = neon_bm('24/7', .1, .5, 'din', .006)
        if sy > 0: R(tb, PI)
        move(tb, (base + .575, s0 + sy * .09, z0 + .12)); k(tb, 'decor_neon_b')
    done(k, 'neon_blade', False, ground=False)
    # N3 zwischen Tor 2 und Tor 3: Pfeile ← LOADING → (z 4,75…5,45)
    k = Kit('neon_loading'); w, s0, zc = 'E', 3.0, 5.12
    d0 = ofront(w, s0, zc, .95, .3)
    P = lambda bm: outwall(bm, w, s0, d0)
    neon_board(k, P, -1.0, 1.0, zc - .3, zc + .3)
    tb = neon_bm('LOADING', .17, 1.1, 'din', .008); move(tb, (0, -.04, zc + .06)); k(P(tb), 'decor_neon_w')
    for sx in (-1, 1):
        ax0 = sx * .62
        k(P(neon_line([(ax0 - sx * .25, -.04, zc - .13), (ax0 + sx * .25, -.04, zc - .13), (ax0 + sx * .13, -.04, zc - .05), (ax0 + sx * .25, -.04, zc - .13),
                       (ax0 + sx * .13, -.04, zc - .21)], .009)), 'decor_neon_g')
    done(k, 'neon_loading', False, ground=False)
    # N4 Südfassade (x −8,0…−2,6 fensterfrei): Revolver (Röhrenumriss) + „ARMS · PARTS · AMMO“ + „EST. 1987“
    k = Kit('neon_south'); w, s0, zc = 'S', -5.3, 5.15
    d0 = ofront(w, s0, zc, 2.2, .7)
    P = lambda bm: outwall(bm, w, s0, d0)
    neon_board(k, P, -2.2, 2.2, zc - .7, zc + .7)
    gun = [(-1.6, .1), (-.55, .1), (-.5, .2), (-.3, .22), (-.15, .3), (.25, .3), (.3, .18), (.55, .1), (.62, -.12), (.42, -.14), (.45, -.55), (.25, -.62), (.08, -.6),
           (.15, -.2), (0, -.14), (-.12, -.25), (-.25, -.25), (-.3, -.1), (-1.6, -.08), (-1.6, .1)]
    k(P(neon_line([(x * .55 - .9, -.06, zc + .08 + z * .55) for x, z in gun], .011)), 'decor_neon_r')
    k(P(neon_line([(-.9 - .18 + .1 * math.cos(a), -.06, zc + .08 + .1 * math.sin(a)) for a in [i * 2 * PI / 12 for i in range(13)]], .008)), 'decor_neon_r')   # Trommel
    k(P(neon_line([(-.9 - .34, -.06, zc + .08 - .18 * .55), (-.9 - .25, -.06, zc + .08 - .42 * .55), (-.9 - .13, -.06, zc + .08 - .18 * .55)], .007)), 'decor_neon_r')   # Abzugbügel
    tb = neon_bm('ARMS · PARTS · AMMO', .2, 2.2, 'din', .009); move(tb, (.95, -.06, zc + .18)); k(P(tb), 'decor_neon_b')
    tb = neon_bm('EST. 1987', .13, 1.2, 'din', .007); move(tb, (.95, -.06, zc - .2)); k(P(tb), 'decor_neon_w')
    k(P(neon_line([(-2.0, -.06, zc - .55), (2.0, -.06, zc - .55)], .008)), 'decor_neon_y')
    standoffs(k, P, [(x, z) for x in (-1.9, -.6, .6, 1.9) for z in (zc - .45, zc + .45)])
    done(k, 'neon_south', False, ground=False)

# ================================================================ Neon innen
def build_neon_in():
    # I1 Nordwand über dem Fenster (x 1,2…4,1, z 5,75…6,4): „ALL SALES FINAL“
    k = Kit('neon_final'); w, s0, zc = 'N', 3.05, 6.05             # rechts neben der Gang-C-Leuchte (x 1,33), links von der Stütze x 5,33
    d0 = front(w, s0, zc, 1.4, .36)
    P = lambda bm: onwall(bm, w, s0, d0)
    neon_board(k, P, -1.38, 1.38, zc - .36, zc + .36)
    tb = neon_bm('ALL SALES', .24, 2.5, 'din', .013); move(tb, (0, -.05, zc + .15)); k(P(tb), 'decor_neon_p')
    tb = neon_bm('FINAL', .22, 2.0, 'din', .013); move(tb, (0, -.05, zc - .14)); k(P(tb), 'decor_neon_w')
    done(k, 'neon_final', False, ground=False)
    # I2 Ostwand innen zwischen Tor 2 und Tor 3 (y 3,0 wäre die Stütze → y 4,0 … nein: über Tor 2, z 5,3…5,9)
    k = Kit('neon_cash'); w, s0, zc = 'E', 0.0, 5.62
    d0 = front(w, s0, zc, .8, .27)
    P = lambda bm: onwall(bm, w, s0, d0)
    neon_board(k, P, -.85, .85, zc - .27, zc + .27)
    tb = neon_bm('CASH ONLY', .2, 1.15, 'din', .009); move(tb, (.15, -.05, zc)); k(P(tb), 'decor_neon_g')
    k(P(neon_line([(-.62 + .09 * math.cos(a), -.05, zc + .09 * math.sin(a)) for a in [i * 2 * PI / 14 for i in range(15)]], .008)), 'decor_neon_g')
    tb = neon_bm('$', .13, .1, 'din', .007); move(tb, (-.62, -.05, zc)); k(P(tb), 'decor_neon_g')
    done(k, 'neon_cash', False, ground=False)

def moved(fn, dx, dy, rz=0.0, pivot=(0.0, 0.0)):
    """Hallen-Umbau Vorschlag A (02.12.2026): eine Insel unverändert bauen und dann um pivot drehen (rz) und verschieben (dx, dy).
    Gruppen-Meshes liegen in Weltkoordinaten (Ursprung 0) und werden nachträglich bewegt; Kollision + Prüfquader entstehen gleich an der
    neuen Stelle (colr/colw werden während des Baus umgelenkt, damit gedrehte Quader nicht als aufgeblähte Hüllen landen)."""
    g = globals(); colr0, colw0 = g['colr'], g['colw']
    T = Matrix.Translation((dx + pivot[0], dy + pivot[1], 0)) @ Matrix.Rotation(rz, 4, 'Z') @ Matrix.Translation((-pivot[0], -pivot[1], 0))
    def colr_t(cx, cy, sx, sy, z0, z1, r=0.0, name=''):
        c = T @ Vector((cx, cy, 0)); colr0(c.x, c.y, sx, sy, z0, z1, r + rz, name)
    def colw_t(x0, x1, y0, y1, z0, z1, name=''): colr_t((x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0, z0, z1, 0.0, name)
    ch0 = set(ROOT.children)
    g['colr'], g['colw'] = colr_t, colw_t
    try: fn()
    finally: g['colr'], g['colw'] = colr0, colw0
    for o in [o for o in ROOT.children if o not in ch0]:
        if o.get('col'): continue                                            # schon an der neuen Stelle
        if o.type == 'MESH' and o.location.length < 1e-6: o.data.transform(T)
        else: o.matrix_world = T @ o.matrix_world

def build_mid():
    # Vorschlag A: Insel A (Umschlagplatz) und B (Auto unter Plane) lagen auf den neuen Fußwegen der Halle 1 → Nutz-Insel in Halle 2
    # (x −33,6…−22,4, y −4,4…2,8, zwischen Hochregal-Gasse und Fußweg zum Labor); Insel D (Werkstattkran) aus der Bereitstellung nach Süden.
    moved(build_island_a, -29.25, .75)
    moved(build_island_b, -31.4, -.88, rz=1.117, pivot=(4.0, -2.02))
    moved(build_island_d, -2.5, -4.3)
    build_neon_out(); build_neon_in()
