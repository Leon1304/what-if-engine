# Crate & Caliber – Straßenverkehr (traffic.glb): eigene zivile Low-Poly-Fahrzeuge für die Straße vor dem Hof (outdoor.js)
#   v_sedan   Stufenheck-Limousine (viertürig), Innenraum durch die Scheiben sichtbar
#   v_hatch   Kleinwagen mit Schrägheck, Dachreling
#   v_van     Kastenwagen (Lieferwagen): Fahrerhaus verglast, Laderaum geschlossen, Hecktüren mit Fenstern
#   v_pickup  Pick-up mit Doppelkabine und offener Ladefläche (Bordwände, Heckklappe, Überrollbügel)
# Alle: Front +x, links +y, Boden z = 0, Räder als Teile wheel_0..3 (Ursprung Nabe, Prop part = wheel, radius), Marken
# light_l/light_r (Scheinwerfer, Blick +x), tail_l/tail_r (Rückleuchten). Lack = Material trf_paint (das Spiel tönt je Wagen um),
# Scheinwerfer trf_head / Rückleuchten trf_tail leuchten (das Spiel schaltet sie nachts hoch). Keine col-Quader (fährt nur auf der Straße).
#   /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python crate/blender/b_traffic.py [-- --nopreview]
#   danach: node crate/tools/compress.mjs crate/assets/traffic.glb
import os; __core__ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'core.py'); exec(compile(open(__core__).read(), __core__, 'exec'))

PI = math.pi
PAL.update({
    'trf_paint':  ('#8a2424', .3, .35),    # Lack (wird im Spiel je Wagen umgefärbt)
    'trf_trim':   ('#121315', .62, .1),    # Kunststoff schwarz matt
    'trf_glass':  ('#27333b', .08, .45),   # getöntes Glas (Laderaum/Van, undurchsichtig)
    'trf_head':   ('#f3efe0', .12, 0),     # Scheinwerfer (Glow)
    'trf_tail':   ('#b3161b', .25, 0),     # Rückleuchten (Glow)
    'trf_amber':  ('#ef8a1d', .3, 0),
    'trf_plate':  ('#f1efe6', .5, 0),
    'trf_seat':   ('#33302d', .85, 0),
    'trf_dash':   ('#1d1f22', .75, 0),
    'trf_bed':    ('#24262a', .9, 0),      # Ladeflächen-Wanne (Kunststoff)
    'trf_rust':   ('#6e4a33', .9, .1),
})
EMIT['trf_head'] = 1.6; EMIT['trf_tail'] = 1.2

# ---------------------------------------------------------------- Hilfen (wie b_people.py)
def BX(x0, x1, y0, y1, z0, z1): return box(abs(x1 - x0), abs(y1 - y0), abs(z1 - z0), at=((x0 + x1) / 2, (y0 + y1) / 2, min(z0, z1)))
def CY(r_, L, c, axis='Z', seg=12, r2=None):
    AXV = {'X': Vector((1, 0, 0)), 'Y': Vector((0, 1, 0)), 'Z': Vector((0, 0, 1))}
    return cyl(r_, L, at=tuple(Vector(c) - AXV[axis] * L / 2), seg=seg, r2=r2, axis=axis)
def rod(p, q, r_, seg=6):
    p, q = Vector(p), Vector(q); d = q - p; bm = cyl(r_, d.length, seg=seg)
    t = d.normalized(); a = Vector((0, 0, 1)) if abs(t.z) < .95 else Vector((1, 0, 0)); a = (a - t * a.dot(t)).normalized(); b = a.cross(t)
    bmesh.ops.transform(bm, matrix=Matrix((b, a, t)).transposed().to_4x4(), verts=bm.verts)
    return move(bm, p)
def side_prism(pts, y0, y1):
    bm = bmesh.new(); a = [bm.verts.new((x, y0, z)) for x, z in pts]; b = [bm.verts.new((x, y1, z)) for x, z in pts]
    bm.faces.new(a); bm.faces.new(b[::-1])
    for i in range(len(pts)):
        j = (i + 1) % len(pts); bm.faces.new((a[i], a[j], b[j], b[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return bm
def wpos(o):
    p = Vector()
    while o: p += o.location; o = o.parent
    return p
class Kit:
    def __init__(s, name): s.name, s.o = name, []
    def __call__(s, bm, mat, bev=None, sharp=40):
        o = obj('_k', bm, mat, bev=bev, sharp=sharp); s.o.append(o); return o
    def done(s, name, parent, pivot=(0, 0, 0), **props):
        o = join(s.o, name); s.o = []; pv = Vector(pivot)
        o.data.transform(Matrix.Translation(-pv)); o.parent = parent; o.location = pv - wpos(parent)
        for kk, v in props.items(): o[kk] = v if isinstance(v, (int, float, str)) else json.dumps(v)
        return o
_FONTS = {}
def font(name='impact'):
    if name not in _FONTS:
        p = {'impact': '/System/Library/Fonts/Supplemental/Impact.ttf', 'din': '/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf'}[name]
        _FONTS[name] = bpy.data.fonts.load(p) if os.path.exists(p) else None
    return _FONTS[name]
def text_bm(body_, size, maxw=None, fnt='din', res=2):
    """Flacher Text, Vorderseite −y (hochkant), Mitte im Ursprung."""
    cu = bpy.data.curves.new('_txt', 'FONT'); cu.body = body_; cu.size = size; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
    f = font(fnt)
    if f: cu.font = f
    cu.resolution_u = res
    o = bpy.data.objects.new('_txt', cu); bpy.context.scene.collection.objects.link(o)
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
    bpy.data.objects.remove(o); bpy.data.curves.remove(cu)
    bm = bmesh.new(); bm.from_mesh(me); bpy.data.meshes.remove(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    if maxw and bm.verts:
        xs = [v.co.x for v in bm.verts]; w = max(xs) - min(xs)
        if w > maxw: bmesh.ops.scale(bm, vec=(maxw / w, maxw / w, 1), verts=bm.verts)
    for fc in bm.faces:
        fc.normal_update()
        if fc.normal.z < 0: fc.normal_flip()
    bmesh.ops.rotate(bm, cent=(0, 0, 0), matrix=Matrix.Rotation(PI / 2, 3, 'X'), verts=bm.verts)
    return bm
def lerp(a_, b_, t): return Vector(a_).lerp(Vector(b_), t)
def beamv(p, q, w, d, nrm):
    p, q = Vector(p), Vector(q); t = (q - p).normalized(); a_ = Vector(nrm); a_ = (a_ - t * a_.dot(t)).normalized(); b_ = a_.cross(t)
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=(w, d, (q - p).length), verts=bm.verts)
    bmesh.ops.transform(bm, matrix=Matrix.Translation((p + q) / 2) @ Matrix((b_, a_, t)).transposed().to_4x4(), verts=bm.verts); return bm
def plate(pts, thick=.005, inward=True):
    """Ebene Platte aus 3–4 Punkten, nach innen (−Normale) aufgedickt."""
    bm = bmesh.new(); f = bm.faces.new([bm.verts.new(Vector(p)) for p in pts]); bmesh.ops.recalc_face_normals(bm, faces=[f])
    f.normal_update(); n = f.normal.copy()
    ex = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=-n * thick if inward else n * thick, verts=[v for v in ex['geom'] if isinstance(v, bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return bm
def ring_strip(rings):
    bm = bmesh.new(); vs = [[bm.verts.new(p) for p in r_] for r_ in rings]; n = len(vs[0])
    for a_, b_ in zip(vs, vs[1:]):
        for i in range(n): bm.faces.new((a_[i], a_[(i + 1) % n], b_[(i + 1) % n], b_[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return bm
def loft_rings(rings, p1=None):
    bm = bmesh.new(); vs = [[bm.verts.new(p) for p in r_] for r_ in rings]; n = len(vs[0])
    for a_, b_ in zip(vs, vs[1:]):
        for i in range(n): bm.faces.new((a_[i], a_[(i + 1) % n], b_[(i + 1) % n], b_[i]))
    bm.faces.new(vs[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return bm

# ---------------------------------------------------------------- Rad (Reifen mit Profil, Felge, Radkappe, Muttern)
def car_wheel(r, name, i, cx, cy_, RW, wid=.21, rim='gun_steel', spokes=5):
    k = Kit('w'); s = 1 if cy_ > 0 else -1; c = Vector((cx, cy_, RW))
    t = CY(RW - .012, wid, c, 'Y', seg=20); recess(t, (0, s, 0), RW * .3, .03); k(t, 'tire', bev=(.03, 2))
    for j in range(22):                                                                                  # Profilblöcke (flach, keine Zacken)
        a = 2 * PI * j / 22; dy = wid * .18 if j % 2 else -wid * .18
        bm = box(.045, wid * .5, .007, at=(0, dy, RW - .0135)); bmesh.ops.rotate(bm, cent=(0, dy, 0), matrix=Matrix.Rotation(.3 if j % 2 else -.3, 3, 'Z'), verts=bm.verts)
        bmesh.ops.rotate(bm, cent=(0, 0, 0), matrix=Matrix.Rotation(a, 3, 'Y'), verts=bm.verts); k(move(bm, c), 'tire')
    yd = s * (wid / 2 - .03)
    k(CY(RW * .66, .03, c + Vector((0, yd, 0)), 'Y', seg=18), rim, bev=(.004, 1))                      # Felgenschüssel
    k(torus(RW * .64, .012, at=tuple(c + Vector((0, yd + s * .016, 0))), seg=18, seg2=4, axis='Y'), rim)  # Felgenhorn
    for j in range(spokes):                                                                              # Speichen
        a = 2 * PI * j / spokes + .3
        p0 = c + Vector((math.cos(a) * RW * .16, yd + s * .02, math.sin(a) * RW * .16)); p1 = c + Vector((math.cos(a) * RW * .6, yd + s * .012, math.sin(a) * RW * .6))
        k(beamv(p0, p1, .045, .02, (0, s, 0)), rim, bev=(.006, 1))
    k(CY(RW * .2, .03, c + Vector((0, yd + s * .028, 0)), 'Y', seg=12), 'chrome', bev=(.005, 1))          # Nabenkappe
    for j in range(4):
        a = 2 * PI * j / 4 + .4; k(CY(.008, .014, c + Vector((math.cos(a) * RW * .12, yd + s * .046, math.sin(a) * RW * .12)), 'Y', seg=6), 'frame_dark')
    k(CY(RW * .45, .01, c + Vector((0, yd - s * .02, 0)), 'Y', seg=14), 'frame_dark')                   # Bremsscheibe dahinter
    return k.done(f'{name}.wheel_{i}', r, pivot=tuple(c), part='wheel', idx=i, axis='y', radius=RW, steer=int(cx > 0))

# ---------------------------------------------------------------- Wagen aus Steckbrief
def build_car(name, P):
    r = root(name, kind='car', label=P['label'], length=P['L'], paint=P['paint']); k = Kit(name)
    W, RW, XF, XR = P['W'], P['RW'], P['XF'], P['XR']; xF, xB = P['L'] / 2, -P['L'] / 2
    PAINT = 'trf_paint'
    # --- Unterbau: Seitenriss mit Radläufen
    def arch(xc, n=9, rr=RW + .07):
        return [(xc + rr * math.cos(a), RW + rr * math.sin(a)) for a in [PI - PI * i / (n - 1) for i in range(n)]]
    zb = .22
    body_pts = [(xF - .1, zb)] + P['prof'] + [(xB + .1, zb)]
    for xc in (XR, XF):
        a_ = arch(xc); body_pts += [(a_[0][0], zb)] + a_ + [(a_[-1][0], zb)]
    k(side_prism(body_pts, -W, W), PAINT, bev=(.05, 3), sharp=50)
    zt = P['zbelt']                                             # Gürtellinie (Oberkante Unterbau)
    for s in (1, -1):
        ys = lambda a_, b_: sorted((s * a_, s * b_))
        for xa, xb_ in P['doors']:                              # Türfugen + Griffe
            for x in (xa, xb_): k(BX(x - .005, x + .005, *ys(W + .002, W + .007), .3, zt - .02), 'trf_trim')
            k(BX(xa + .12, xa + .26, *ys(W + .004, W + .022), zt - .12, zt - .095), 'chrome', bev=(.006, 1))
        k(BX(XR + RW + .12, XF - RW - .12, *ys(W - .03, W + .014), .2, .27), 'trf_trim', bev=(.01, 1))      # Schweller
        k(BX(XR + RW + .14, XF - RW - .14, *ys(W + .004, W + .009), .5, .53), 'trf_trim')                    # Zierleiste
        for xc in (XF, XR):                                                                                   # Radhäuser innen + Wulst
            ring = lambda yy: [(xc + (RW + .068) * math.cos(a), yy, RW + (RW + .068) * math.sin(a)) for a in [PI * i / 10 for i in range(11)]]
            bm = bmesh.new(); r0 = [bm.verts.new(p) for p in ring(s * (W + .002))]; r1 = [bm.verts.new(p) for p in ring(s * (W - .3))]
            for i in range(10): bm.faces.new((r0[i], r0[i + 1], r1[i + 1], r1[i]))
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces); k(bm, 'trf_trim', sharp=80)
            bm = bmesh.new(); rr_ = [[bm.verts.new((xc + rad * math.cos(a), s * (W + dy), RW + rad * math.sin(a))) for a in [PI * i / 10 for i in range(11)]]
                                     for rad, dy in ((RW + .07, .016), (RW + .095, .016), (RW + .095, -.01))]
            for r0_, r1_ in zip(rr_, rr_[1:]):
                for i in range(10): bm.faces.new((r0_[i], r0_[i + 1], r1_[i + 1], r1_[i]))
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces); k(bm, 'trf_trim', sharp=80)
        k(CY(.04, .012, (P['fuel'], s * (W + .003), zt - .14), 'Y', seg=10), 'trf_trim') if s < 0 else None    # Tankdeckel rechts
    # --- Fahrgastzelle: Ringe A0 (Gürtellinie) → A1 (Dachkante), Säulen, Dach, Scheiben, Innenraum
    def cab_ring(z, inset, xf_, xr_):
        w = W - .05 - inset
        return [(xf_, -w, z), (xf_, w, z), (xr_, w, z), (xr_, -w, z)]
    g = P['cab']
    A0, A1 = cab_ring(zt + .06, .02, g['xf0'], g['xr0']), cab_ring(g['z1'], g['in1'], g['xf1'], g['xr1'])
    k(ring_strip([cab_ring(zt - .03, 0, g['xf0'] + .2, g['xr0'] - (.14 if g['xr0'] > xB + .3 else 0)), A0]), PAINT, sharp=50)
    roof = loft_rings([A1, cab_ring(g['z1'] + .045, g['in1'] + .03, g['xf1'] - .08, g['xr1'] + (.07 if g['xr1'] > xB + .2 else 0))]); bevel(roof, .035, 2); k(roof, PAINT, sharp=50)
    for i, nrm in ((0, (1, -1, 0)), (1, (1, 1, 0)), (2, (-1, 1, 0)), (3, (-1, -1, 0))):                       # A- und C/D-Säulen
        k(beamv(A0[i], A1[i], .08, .05, nrm), PAINT if i > 1 else 'trf_trim', bev=(.012, 1))
    bt = g['b']                                                                                               # B-Säule (Anteil zwischen front und hinten)
    for s in (1, -1):
        i0, i1 = (1, 2) if s > 0 else (0, 3)
        k(beamv(lerp(A0[i0], A0[i1], bt), lerp(A1[i0], A1[i1], bt), .075, .05, (0, s, 0)), 'trf_trim', bev=(.012, 1))
    GL = 'glass'
    k(plate([A0[0], A0[1], A1[1], A1[0]]), GL)                                                                # Frontscheibe
    k(plate([A0[3], A1[3], A1[2], A0[2]]), 'trf_glass' if g.get('rear_closed') else GL)                       # Heckscheibe
    for s in (1, -1):
        i0, i1 = (1, 2) if s > 0 else (0, 3)
        q = lambda u, v: lerp(lerp(A0[i0], A0[i1], u), lerp(A1[i0], A1[i1], u), v)
        if g.get('cargo'):                                                                                    # Van: vorn Glas, Laderaum Blech
            k(plate([q(0, 0), q(bt, 0), q(bt, 1), q(0, 1)]), GL)
            k(plate([q(bt, 0), q(1, 0), q(1, 1), q(bt, 1)], .03), PAINT, bev=(.01, 1))
            for u in (.45, .7): k(beamv(q(u, .04), q(u, .96), .012, .02, (0, s, 0)), 'trf_trim')               # Sicken
            k(beamv(q(.62, .5), q(.68, .5), .03, .03, (0, s, 0)), 'chrome')                                    # Schiebetürgriff
        else:
            k(plate([q(0, 0), q(1, 0), q(1, 1), q(0, 1)]), GL)
        for t0, t1 in ((.03, bt - .02), (bt + .02, .97)):                                                     # Fenster-Gummis
            for v in (.03, .97): k(beamv(q(t0, v), q(t1, v), .012, .016, (0, s, 0)), 'trf_trim')
        mpos = Vector((A0[i0][0] - .02, s * (W + .1), zt + .1))                                                 # Außenspiegel
        k(rod((A0[i0][0] - .02, s * (W - .04), zt + .06), tuple(mpos), .018), 'trf_trim')
        k(box(.07, .18, .1, at=tuple(mpos - Vector((0, 0, .05)))), PAINT, bev=(.02, 1))
        k(box(.004, .14, .075, at=tuple(mpos + Vector((-.037, 0, -.038)))), 'chrome')
        k(box(.03, .03, .012, at=tuple(mpos + Vector((.02, s * .07, -.06)))), 'trf_amber')                    # Blinker im Spiegel
    # Scheibenwischer
    for yy in (-.25, .3):
        p0 = lerp(A0[0], A0[1], .5) + Vector((.02, yy, .01)); k(rod(p0, p0 + Vector((-.12, -.32 if yy > 0 else .3, .1)), .008, 4), 'trf_trim')
    # Innenraum (durch die Scheiben sichtbar)
    zi = zt - .02
    k(BX(g['xf0'] - .45, g['xf0'] - .02, -W + .1, W - .1, zi, zi + .12), 'trf_dash', bev=(.03, 1))           # Armaturenbrett
    k(BX(g['xf0'] - .2, g['xf0'] - .05, -W + .12, W - .12, zi + .1, zi + .15), 'trf_dash', bev=(.02, 1))
    xs = g['xf0'] - .95
    for s in (1, -1):
        ys_ = s * .4
        k(box(.12, .44, .36, at=(xs, ys_, zi - .08)), 'trf_seat', bev=(.04, 2))                                 # Lehnen vorn
        k(box(.09, .22, .12, at=(xs - .02, ys_, zi + .32)), 'trf_seat', bev=(.03, 1))                           # Kopfstützen
        k(rod((xs - .01, ys_ - .05, zi + .27), (xs - .01, ys_ - .05, zi + .33), .006, 4), 'gun_steel'); k(rod((xs - .01, ys_ + .05, zi + .27), (xs - .01, ys_ + .05, zi + .33), .006, 4), 'gun_steel')
    if g.get('rear_seat', True):
        xr_s = g['xr0'] + .3 if not g.get('pick') else xs - .75
        k(box(.13, 1.4, .34, at=(xr_s, 0, zi - .08)), 'trf_seat', bev=(.04, 2))
    k(torus(.15, .015, at=(g['xf0'] - .5, .4, zi + .16), seg=14, seg2=4, axis='X'), 'trf_trim')               # Lenkrad links
    k(rod((g['xf0'] - .5, .4, zi + .16), (g['xf0'] - .3, .4, zi + .08), .02), 'trf_trim')
    mi = lerp(lerp(A0[0], A0[1], .5), lerp(A1[0], A1[1], .5), .86) - Vector((.07, 0, 0))                     # Innenspiegel oben an der Scheibe
    k(box(.025, .2, .06, at=tuple(mi - Vector((0, 0, .03)))), 'trf_trim', bev=(.008, 1)); k(rod(tuple(mi), tuple(mi + Vector((.04, 0, .05))), .008, 4), 'trf_trim')
    if g.get('cargo'):                                                                                        # Trennwand Fahrerhaus/Laderaum
        xw = lerp(A0[1], A0[2], bt).x - .05
        k(BX(xw - .03, xw, -W + .08, W - .08, zt - .05, g['z1'] - .02), 'trf_dash')
    # --- Front: Kühlergrill, Scheinwerfer, Stoßfänger, Kennzeichen
    F = P['front']; hz0, hz1 = F['hz']
    k(BX(xF - .1, xF + .015, -F['gw'], F['gw'], F['gz'][0], F['gz'][1]), 'trf_trim', bev=(.015, 1))           # Grill
    for z in [F['gz'][0] + .03 + j * .035 for j in range(int((F['gz'][1] - F['gz'][0] - .04) / .035))]:
        k(BX(xF + .01, xF + .02, -F['gw'] + .03, F['gw'] - .03, z, z + .012), 'chrome' if F.get('chrome') else 'frame_dark')
    for s in (1, -1):
        ys = lambda a_, b_: sorted((s * a_, s * b_))
        k(BX(xF - .14, xF + .005, *ys(F['hy'][0] - .02, F['hy'][1] + .02), hz0 - .02, hz1 + .02), 'trf_trim', bev=(.02, 2))   # Gehäuse
        k(BX(xF - .02, xF + .012, *ys(F['hy'][0], F['hy'][1]), hz0, hz1), 'trf_head', bev=(.012, 1))                    # Glas (leuchtet)
        k(BX(xF - .005, xF + .016, *ys(F['hy'][1] - .06, F['hy'][1]), hz0 + .005, hz1 - .005), 'trf_amber')              # Blinker
        k(BX(xF - .03, xF + .02, *ys(F['hy'][1] - .14, F['hy'][1] - .03), .3, .36), 'trf_head', bev=(.008, 1))          # Nebel
        mark('light_l' if s > 0 else 'light_r', (xF + .02, s * (F['hy'][0] + F['hy'][1]) / 2, (hz0 + hz1) / 2), r, rz=0.0, color='#fff2d0', power=200, kind='spot')
    k(BX(xF - .05, xF + .06, -W + .02, W - .02, .24, .4), PAINT if F.get('paint_bumper') else 'trf_trim', bev=(.04, 2))   # Stoßfänger
    k(BX(xF + .05, xF + .062, -.25, .25, .27, .38), 'trf_plate', bev=(.005, 1))
    t = text_bm(P['plate'], .07, maxw=.42); bmesh.ops.rotate(t, cent=(0, 0, 0), matrix=Matrix.Rotation(PI / 2, 3, 'Z'), verts=t.verts); k(move(t, (xF + .065, 0, .325)), 'trf_trim')
    k(BX(xF - .2, xF + .07, -.55, .55, .22, .25), 'trf_trim')                                                   # Spoilerlippe
    # --- Heck: Rückleuchten, Stoßfänger, Kennzeichen, Auspuff
    R = P['rear']; tz0, tz1 = R['tz']
    for s in (1, -1):
        ys = lambda a_, b_: sorted((s * a_, s * b_))
        k(BX(xB - .02, xB + .1, *ys(R['ty'][0] - .02, R['ty'][1] + .02), tz0 - .02, tz1 + .02), 'trf_trim', bev=(.015, 1))
        k(BX(xB - .03, xB + .02, *ys(R['ty'][0], R['ty'][1]), tz0, tz1), 'trf_tail', bev=(.01, 1))
        k(BX(xB - .035, xB - .02, *ys(R['ty'][0], R['ty'][0] + .06), tz0 + .01, tz1 - .01), 'trf_head')           # Rückfahrlicht
        mark('tail_l' if s > 0 else 'tail_r', (xB - .03, s * (R['ty'][0] + R['ty'][1]) / 2, (tz0 + tz1) / 2), r, rz=PI, color='#ff2b2b', power=40, kind='point')
    k(BX(xB - .07, xB + .05, -W + .02, W - .02, .24, .4), 'trf_trim', bev=(.04, 2))
    pz = R['pz']
    k(BX(xB - .012, xB, -.25, .25, pz, pz + .11), 'trf_plate', bev=(.005, 1))
    t = text_bm(P['plate'], .07, maxw=.42); bmesh.ops.rotate(t, cent=(0, 0, 0), matrix=Matrix.Rotation(-PI / 2, 3, 'Z'), verts=t.verts); k(move(t, (xB - .015, 0, pz + .055)), 'trf_trim')
    k(rod((xB + .2, -.5, .25), (xB - .08, -.5, .25), .028, 8), 'gun_steel')
    k(BX(xB + .2, xF - .2, -W + .1, W - .1, .16, .22), 'trf_trim')                                              # Unterboden
    for x in (XF, XR): k(CY(.035, 2 * W - .3, (x, 0, RW), 'Y', seg=8), 'frame_dark')
    # --- Motorhaubenfuge, Antenne
    k(BX(P['hood'] - .02, P['hood'] + .02, -W + .06, W - .06, P['hood_z'], P['hood_z'] + .012), 'trf_trim')
    k(rod((g['xr1'] + .15, -.25, g['z1'] + .04), (g['xr1'] + .05, -.25, g['z1'] + .32), .004, 4), 'trf_trim')
    # --- Typ-Extras
    if P.get('rails'):                                                                                         # Dachreling
        for s in (1, -1):
            y = s * (W - .12 - g['in1'])
            k(rod((g['xf1'] - .02, y, g['z1'] + .09), (g['xr1'] + .1, y, g['z1'] + .09), .016, 6), 'trf_trim')
            for x in (g['xf1'] - .02, g['xr1'] + .1): k(BX(x - .04, x + .04, y - .02, y + .02, g['z1'] + .03, g['z1'] + .1), 'trf_trim', bev=(.01, 1))
    if P.get('van'):                                                                                           # Hecktüren + Stufe
        k(BX(xB - .012, xB + .01, -.006, .006, .45, g['z1'] - .05), 'trf_trim')
        for s in (1, -1):
            k(plate([(xB - .006, s * .12, 1.45), (xB - .006, s * .7, 1.45), (xB - .006, s * .7, 1.9), (xB - .006, s * .12, 1.9)], .004, inward=False), 'trf_glass')
            k(BX(xB - .03, xB, *sorted((s * .1, s * .18)), 1.05, 1.11), 'chrome', bev=(.006, 1))
            for z in (.7, 1.6): k(BX(xB - .02, xB + .02, *sorted((s * .86, s * .93)), z, z + .1), 'trf_trim')     # Scharniere
        k(BX(xB - .12, xB + .02, -.6, .6, .38, .42), 'gun_steel', bev=(.01, 1))
        t = text_bm(P['logo'], .2, maxw=1.6, fnt='impact')
        for s in (1, -1):
            tt = t.copy(); bmesh.ops.rotate(tt, cent=(0, 0, 0), matrix=Matrix.Rotation(PI if s > 0 else 0, 3, 'Z'), verts=tt.verts)
            k(move(tt, (-.55, s * (W + .035), 1.6)), 'trf_tail')
        t.free()
    if P.get('bed'):                                                                                           # Ladefläche: Wanne, Bordwände, Klappe, Bügel
        x0b, x1b, zb0, zb1 = xB + .04, g['xr0'] - .08, P['bed'][0], P['bed'][1]
        k(BX(x0b, x1b, -W + .06, W - .06, zb0 - .02, zb0), 'trf_bed')
        for j in range(6): yv = -W + .2 + j * (2 * W - .4) / 5; k(BX(x0b + .05, x1b - .05, yv - .03, yv + .03, zb0, zb0 + .02), 'trf_bed')
        for s in (1, -1):
            k(BX(x0b, x1b, *sorted((s * (W - .06), s * W)), zb0 - .1, zb1), PAINT, bev=(.015, 2))
            k(BX(x0b, x1b, *sorted((s * (W - .07), s * (W + .005))), zb1 - .015, zb1 + .01), 'trf_trim', bev=(.006, 1))
            for x in (x0b + .25, x1b - .2): k(CY(.025, .02, (x, s * (W - .07), zb1 - .07), 'Y', seg=8), 'gun_steel')   # Zurrösen
        k(BX(x1b - .05, x1b, -W + .02, W - .02, zb0 - .1, zb1), PAINT, bev=(.015, 2))                        # Stirnwand
        k(BX(x0b - .02, x0b + .05, -W + .04, W - .04, zb0 - .1, zb1), PAINT, bev=(.015, 2))                  # Heckklappe
        k(BX(x0b - .03, x0b - .015, -.18, .18, zb1 - .14, zb1 - .08), 'trf_trim', bev=(.006, 1))
        for s in (1, -1):                                                                                     # Überrollbügel
            k(rod((x1b - .15, s * (W - .1), zb1), (x1b - .15, s * (W - .1), g['z1'] - .05), .03, 8), 'trf_trim')
        k(rod((x1b - .15, -W + .1, g['z1'] - .05), (x1b - .15, W - .1, g['z1'] - .05), .03, 8), 'trf_trim')
        for x in (x1b - .6, x0b + .6): k(BX(x - .02, x + .02, -W + .1, W - .1, zb0, zb0 + .01), 'trf_rust')    # Kratzer
    body = k.done(f'{name}.body', r)
    for i, (x, y) in enumerate(((XF, P['TR']), (XF, -P['TR']), (XR, P['TR']), (XR, -P['TR']))):
        car_wheel(r, name, i, x, y, RW, wid=P.get('tw', .21), rim=P.get('rim', 'gun_steel'), spokes=P.get('spokes', 5))
    return r

SPECS = {
    'v_sedan': dict(label='Sedan', L=4.62, W=.88, RW=.32, XF=1.4, XR=-1.36, TR=.77, paint='#7d2226', plate='KX 4471', fuel=-1.75, hood=1.12, hood_z=.905,
        prof=[(2.32, .34), (2.35, .52), (2.3, .7), (2.12, .82), (1.2, .9), (.6, .93), (-1.2, .95), (-1.95, .95), (-2.25, .88), (-2.33, .7), (-2.31, .36)],
        zbelt=.94, doors=[(.95, -.02), (-.04, -.98)],
        cab=dict(xf0=.92, xr0=-1.38, z1=1.4, in1=.16, xf1=.06, xr1=-.86, b=.5),
        front=dict(hz=(.62, .7), hy=(.5, .8), gz=(.5, .7), gw=.38, chrome=True),
        rear=dict(tz=(.74, .84), ty=(.48, .82), pz=.52), rim='chrome', spokes=6),
    'v_hatch': dict(label='Hatchback', L=3.92, W=.83, RW=.3, XF=1.24, XR=-1.2, TR=.72, paint='#2e5f8a', plate='MB 2093', fuel=-1.4, hood=.95, hood_z=.86,
        prof=[(1.97, .33), (2.0, .48), (1.95, .66), (1.78, .78), (1.0, .86), (.5, .89), (-1.5, .92), (-1.9, .9), (-1.97, .72), (-1.95, .35)],
        zbelt=.9, doors=[(.86, -.32)],
        cab=dict(xf0=.82, xr0=-1.84, z1=1.42, in1=.14, xf1=.02, xr1=-1.66, b=.42), rails=True,
        front=dict(hz=(.6, .68), hy=(.46, .74), gz=(.44, .58), gw=.3),
        rear=dict(tz=(.76, .9), ty=(.52, .76), pz=.5), rim='gun_steel', spokes=5),
    'v_van': dict(label='Delivery van', L=5.2, W=.98, RW=.35, XF=1.78, XR=-1.62, TR=.85, paint='#e6e4dc', plate='DL 7720', fuel=-1.2, hood=1.62, hood_z=1.08,
        prof=[(2.62, .36), (2.66, .55), (2.62, .86), (2.4, 1.02), (1.8, 1.1), (1.3, 1.12), (-2.4, 1.12), (-2.6, 1.1), (-2.62, .38)],
        zbelt=1.12, doors=[(1.22, .28)], van=True, logo='FRESH & CO',
        cab=dict(xf0=1.24, xr0=-2.6, z1=2.3, in1=.04, xf1=.62, xr1=-2.58, b=.26, cargo=True, rear_closed=True, rear_seat=False),
        front=dict(hz=(.76, .88), hy=(.52, .86), gz=(.58, .86), gw=.42, paint_bumper=False),
        rear=dict(tz=(.62, 1.0), ty=(.86, .95), pz=.46), rim='paint_w', spokes=8),
    'v_pickup': dict(label='Pickup', L=5.3, W=.95, RW=.37, XF=1.78, XR=-1.58, TR=.82, paint='#4f5b3a', plate='TX 5118', fuel=-.95, hood=1.6, hood_z=1.09,
        prof=[(2.64, .38), (2.68, .6), (2.64, .9), (2.45, 1.04), (1.6, 1.1), (.95, 1.12), (-.8, 1.1), (-2.6, 1.08), (-2.65, .4)],
        zbelt=1.1, doors=[(.95, -.05), (-.07, -.7)], bed=(.95, 1.42),
        cab=dict(xf0=.94, xr0=-.74, z1=1.78, in1=.1, xf1=.22, xr1=-.66, b=.56, pick=True),
        front=dict(hz=(.86, .98), hy=(.48, .84), gz=(.62, .98), gw=.44, chrome=True),
        rear=dict(tz=(.98, 1.32), ty=(.86, .94), pz=.55), rim='gun_steel', spokes=6, tw=.24),
}
clear_scene()
ROOTS = [build_car(n, P) for n, P in SPECS.items()]
# Lackfarbe je Modell als eigene Kopie des Lackmaterials (gleicher Name trf_paint im Spiel → umgefärbt je Wagen; Vorschau zeigt Grundfarbe)
for r, (n, P) in zip(ROOTS, SPECS.items()):
    r['paint'] = P['paint']

# ---------------------------------------------------------------- Prüfung
def check():
    bad = []
    for r in ROOTS:
        names = {o.name: o for o in _desc(r)}
        for i in range(4):
            w = names.get(f'{r.name}.wheel_{i}')
            if not w or w.get('part') != 'wheel': bad.append(f'{r.name}.wheel_{i} fehlt')
        for m in ('light_l', 'light_r', 'tail_l', 'tail_r'):
            if not any(o.name.split('.')[0] == m and o.parent == r for o in names.values()): bad.append(f'{r.name}: Marke {m} fehlt')
        tris = sum(len(p.vertices) - 2 for o in names.values() if o.type == 'MESH' for p in o.data.polygons)
        if tris > 12000: bad.append(f'{r.name}: {tris} Dreiecke > 12000')
        for o in names.values():
            if o.type == 'MESH' and o.name.startswith('_k'): bad.append(f'{o.name}: Rest-Objekt')
        mats = {m.name for o in names.values() if o.type == 'MESH' for m in o.data.materials}
        for m in ('trf_paint', 'trf_head', 'trf_tail'):
            if m not in mats: bad.append(f'{r.name}: Material {m} fehlt')
    print('CHECK', 'OK' if not bad else 'FEHLER'); [print('  ', b) for b in bad]
    return not bad

def stats():
    for r in ROOTS:
        ms = [o for o in _desc(r) if o.type == 'MESH']
        tris = sum(len(p.vertices) - 2 for o in ms for p in o.data.polygons)
        pts = [o.matrix_world @ Vector(c) for o in ms for c in o.bound_box]
        lo = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts))); hi = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
        print(f'STAT {r.name:10s} {tris:6d} tris  {hi.x - lo.x:.2f} x {hi.y - lo.y:.2f} x {hi.z - lo.z:.2f} m  z {lo.z:.3f}..{hi.z:.3f}')

bpy.context.view_layer.update()
for r in ROOTS:
    ms = [o for o in _desc(r) if o.type == 'MESH']
    for o in ms: bake_ao(o, strength=.55, dist=.35, samples=24, keep=ms)
    for i, o in enumerate(ms): wear(o, bottom=.3, seed=60 + i, amount=.2)
ok = check(); stats()
export_lib(ROOTS, 'traffic')

if '--nopreview' not in ARGS:
    for i, r in enumerate(ROOTS): r.location = (0, -3.2 + i * 2.4, 0)
    bpy.context.view_layer.update()
    # Vorschau: Lack in Grundfarbe je Wagen (nur Vorschau)
    for r, (n, P) in zip(ROOTS, SPECS.items()):
        m = M('trf_paint').copy(); m.name = 'prev_' + n
        b = next(nn for nn in m.node_tree.nodes if nn.type == 'BSDF_PRINCIPLED')
        hx = P['paint'].lstrip('#'); b.inputs['Base Color'].default_value = (*[_lin(int(hx[j:j + 2], 16) / 255) for j in (0, 2, 4)], 1)
        for o in _desc(r):
            if o.type == 'MESH':
                for si, sm in enumerate(o.data.materials):
                    if sm and sm.name == 'trf_paint': o.data.materials[si] = m
    preview('traffic-front', (9.5, -7.5, 2.6), (0, .4, .8), lens=36, res=(1600, 900), sun=(.9, .2, .8))
    preview('traffic-back', (-9.5, 7.0, 2.8), (0, .4, .8), lens=36, res=(1600, 900), sun=(.9, .2, 2.4))
    preview('traffic-side', (0, -14, 1.2), (0, .4, .9), lens=42, res=(1600, 700), sun=(.9, .2, .3))
    for i, r in enumerate(ROOTS): r.location = (0, 0, 0) if i == 0 else (0, 0, -50)
    bpy.context.view_layer.update()
    preview('traffic-sedan-close', (3.4, -3.6, 1.7), (.2, 0, .8), lens=35, res=(1400, 900), sun=(.9, .2, .8))
print('DONE', 'CHECK OK' if ok else 'CHECK FEHLER')
