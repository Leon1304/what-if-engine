# Crate & Caliber – mods.glb: Mods, Munition, Bausätze, Auftragskiste, Deko-Kisten, Wertsachen (Vorgaben: crate/ASSETS.md „mods.glb“).
#   /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python crate/blender/b_mods.py [-- --nopreview]
# Achsen Blender: x rechts (Mündung +x), y hinten (linke Waffenseite / Vorderseite der Kisten = −y), z oben.
import os; __core__ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'core.py'); exec(compile(open(__core__).read(), __core__, 'exec'))

PAL.update({
    'mod_can':       ('#56613a', .55, .35),   # Munitionsdose (lackierter Stahl)
    'mod_can_d':     ('#434c2d', .6, .4),
    'mod_foam':      ('#2c2e31', .95, 0),     # Schaumstoff in Kisten
    'mod_box_blue':  ('#2d4f86', .85, 0),     # Munitionsschachteln (Karton bedruckt)
    'mod_box_red':   ('#a8322b', .85, 0),
    'mod_box_grn':   ('#3d7448', .85, 0),
    'mod_box_dark':  ('#34373c', .85, 0),
    'mod_print':     ('#26282b', .8, 0),      # Druckfarbe
    'mod_tape':      ('#c9a865', .35, 0),     # Packband
    'mod_copper':    ('#b8693a', .35, .9),    # Geschossspitzen, Führungsbänder
    'mod_lamplens':  ('#f3efd8', .06, 0),     # Lampenglas
    'mod_reflector': ('#d7dadd', .12, 1.0),
    'mod_gren':      ('#706b34', .5, .3),     # 40-mm-Geschoss (oliv-gold)
    'mod_rope':      ('#b39867', .95, 0),
    'mod_cash_d':    ('#5c7c50', .85, 0),
    'mod_gold_d':    ('#a9802a', .4, 1.0),
    'mod_hull':      ('#b8302a', .6, 0),      # Schrothülse
    'mod_alu':       ('#a7abb0', .38, .45),   # Lampenkörper (Alu natur) – hebt sich von Schwarz, Sand, Oliv und Holz ab
    'mod_laser':     ('#687079', .55, .15),   # Lasergehäuse (Wolfsgrau) – auf schwarzen und sandfarbenen Handschützen erkennbar
    'tray_shell':    ('#3e4437', .62, 0),     # Teilesatz-Tablett (Spritzguss oliv-anthrazit)
    'tray_shell_d':  ('#30352b', .7, 0),
    'tray_rim':      ('#e2862a', .5, 0),      # C&C-Orange (Griffmulden, Kantenschutz)
    'tray_foam':     ('#26282b', .97, 0),     # Schaumeinlage (Teile liegen darauf)
    'tray_foam_cut': ('#1b1c1e', .98, 0),     # Schnittfugen im Schaum
    'mod_tray':      ('#d8d4c8', .42, 0),     # Kunststoff-Steckeinsatz in Patronenschachteln
    'mod_hole':      ('#1e1c1a', .95, 0),     # Löcher/Aufnahmen (leer sichtbar)
    'mod_lead':      ('#7c8086', .5, .55),    # Blei (Hohlspitz)
    'mod_tipg':      ('#3f8a3a', .55, 0),     # grüne Geschossspitze (M855)
    'mod_brass_d':   ('#8e6f2e', .45, .8),    # dunkles Messing (Zündhütchen-Ring)
})

QUICK = '--nopreview' in ARGS
FONT_PATH = '/System/Library/Fonts/Supplemental/Impact.ttf'
OPEN = -1.9   # Öffnungswinkel der Deckel (rx, Radiant) – nur Hinweis fürs Spiel (Prop open) und für die Vorschau

# ================================================================ Geometrie-Hilfen
def cb(sx, sy, sz, cx=0, cy=0, cz=0):
    """Quader sx × sy × sz mit Mittelpunkt (cx, cy, cz)."""
    return box(sx, sy, sz, at=(cx, cy, cz - sz / 2))

def rot(bm, rx=0, ry=0, rz=0, c=(0, 0, 0)):
    for ax, a in (('X', rx), ('Y', ry), ('Z', rz)):
        if a: bmesh.ops.rotate(bm, cent=c, matrix=Matrix.Rotation(a, 3, ax), verts=bm.verts)
    return bm

H = math.pi / 2
def orient(bm, facing):
    """Teil, das nach +z (bzw. entlang +x bei Drehkörpern) gebaut wurde, in Richtung facing drehen (um den Ursprung)."""
    return {'+z': lambda: bm, '-z': lambda: rot(bm, rx=math.pi), '-y': lambda: rot(bm, rx=H), '+y': lambda: rot(bm, rx=-H),
            '+x': lambda: rot(bm, ry=H), '-x': lambda: rot(bm, ry=-H)}[facing]()

def lathe(pts, seg=14, axis='X', at=(0, 0, 0), phase=0.0):
    """Drehkörper: pts [(a, r), …] entlang der Achse (a wächst), r = 0 schließt mit einem Fächer. axis X/-X/Y/-Y/Z/-Z."""
    bm = bmesh.new(); rings = []
    for a, r in pts:
        if r <= 1e-7: rings.append([bm.verts.new((a, 0, 0))])
        else: rings.append([bm.verts.new((a, r * math.cos(2 * math.pi * k / seg + phase), r * math.sin(2 * math.pi * k / seg + phase))) for k in range(seg)])
    for r0, r1 in zip(rings, rings[1:]):
        if len(r0) == 1 and len(r1) == 1: continue
        for k in range(seg):
            k1 = (k + 1) % seg
            if len(r0) == 1: bm.faces.new((r0[0], r1[k1], r1[k]))
            elif len(r1) == 1: bm.faces.new((r0[k], r0[k1], r1[0]))
            else: bm.faces.new((r0[k], r0[k1], r1[k1], r1[k]))
    if len(rings[0]) > 1: bm.faces.new(list(reversed(rings[0])))
    if len(rings[-1]) > 1: bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if axis == '-X': rot(bm, rz=math.pi)
    elif axis == 'Y': rot(bm, rz=H)
    elif axis == '-Y': rot(bm, rz=-H)
    elif axis == 'Z': rot(bm, ry=-H)
    elif axis == '-Z': rot(bm, ry=H)
    return move(bm, at)

def lens(r, at, facing='+x', h=None, seg=14):
    """Leicht gewölbte Linse (Kugelkappe) mit Grundfläche auf at, gewölbt in Richtung facing."""
    bm = dome(r, seg=seg, rings=3, h=h or r * .18); orient(bm, facing); return move(bm, at)

def frame(lx, ly, t, h, z0=0.0):
    """Rechteckiger Rahmen/Ring (außen lx × ly, Wandstärke t, Höhe h ab z0) – Bänder um hohle Kisten."""
    bm = bmesh.new()
    def rv(w, d, z): return [bm.verts.new(p) for p in ((-w / 2, -d / 2, z), (w / 2, -d / 2, z), (w / 2, d / 2, z), (-w / 2, d / 2, z))]
    ob, ot = rv(lx, ly, z0), rv(lx, ly, z0 + h); ib, it = rv(lx - 2 * t, ly - 2 * t, z0), rv(lx - 2 * t, ly - 2 * t, z0 + h)
    for i in range(4):
        j = (i + 1) % 4
        for q in ((ob[i], ob[j], ot[j], ot[i]), (ib[j], ib[i], it[i], it[j]), (ot[i], ot[j], it[j], it[i]), (ob[j], ob[i], ib[i], ib[j])):
            bm.faces.new(q)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return bm

def screw(at, facing='+z', r=.0025, h=.0012, slot=True):
    """Schraubenkopf (Linsenkopf mit Schlitz), gebaut nach +z, dann gedreht."""
    bm = cyl(r, h, seg=8)
    if slot: bm2 = cb(r * 1.7, r * .35, .0005, 0, 0, h); bm.from_mesh(_tmp_mesh(bm2))
    orient(bm, facing); return move(bm, at)

def _tmp_mesh(bm):
    me = bpy.data.meshes.new('_tmp'); bm.to_mesh(me); bm.free(); _TMP.append(me); return me
_TMP = []

def merge(*bms):
    out = bmesh.new()
    for b in bms: out.from_mesh(_tmp_mesh(b))
    return out

_FONT = []
def text(s, size, facing='-y', at=(0, 0, 0), align='CENTER', extrude=0.0):
    """Flacher Schriftzug als Mesh (Impact, sonst Blender-Schrift), lesbar von der Seite facing aus."""
    if not _FONT: _FONT.append(bpy.data.fonts.load(FONT_PATH) if os.path.exists(FONT_PATH) else None)
    cu = bpy.data.curves.new('_t', 'FONT'); cu.body = s; cu.size = size; cu.align_x = align; cu.align_y = 'CENTER'
    cu.resolution_u = 1; cu.extrude = extrude
    if _FONT[0]: cu.font = _FONT[0]
    ob = bpy.data.objects.new('_t', cu); bpy.context.scene.collection.objects.link(ob); bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bm = bmesh.new(); bm.from_mesh(me)
    bpy.data.objects.remove(ob); bpy.data.curves.remove(cu); bpy.data.meshes.remove(me)
    if extrude: move(bm, (0, 0, extrude))
    if facing == '-y': rot(bm, rx=H)
    elif facing == '+y': rot(bm, rx=H, rz=math.pi)
    elif facing == '+x': rot(bm, rx=H, rz=H)
    elif facing == '-x': rot(bm, rx=H, rz=-H)
    return move(bm, at)

def eggfoam(lx, ly, nx, ny, zc, h):
    """Noppenschaum (Pyramiden), Spitzen zeigen nach unten, Grundfläche bei zc."""
    bm = bmesh.new(); dx, dy = lx / nx, ly / ny
    for i in range(nx):
        for j in range(ny):
            x, y = -lx / 2 + dx * (i + .5), -ly / 2 + dy * (j + .5)
            vs = [bm.verts.new((x + sx * dx / 2, y + sy * dy / 2, zc)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            ap = bm.verts.new((x, y, zc - h))
            for k in range(4):
                f = bm.faces.new((vs[k], vs[(k + 1) % 4], ap)); f.normal_update()
                if f.normal.z > 0: f.normal_flip()
    return bm

def flat(pts, z, th=.0006):
    """Flache Form pts [(x, y), …] liegend auf Höhe z (Aussparung im Schaum, Aufdruck)."""
    bm = prism([(x, y) for x, y in pts], th)   # Umriss in xz, Tiefe nach +y
    rot(bm, rx=-H)                               # Umriss-z → +y, Tiefe → −z
    return move(bm, (0, 0, z + th))

class B:
    """Sammelt Teile (bmesh, Material, Fase) und fügt sie zu einem Mesh zusammen."""
    def __init__(s): s.p = []
    def __call__(s, bm, mat, bev=None): s.p.append((bm, mat, bev)); return bm
    def make(s, name, parent, loc=(0, 0, 0), off=None, **props):
        objs = []
        for i, (bm, mat, bev) in enumerate(s.p):
            if off: move(bm, off)
            if bev and bev[1] > 1 and bm.verts:   # Kleinteile: eine Fase reicht
                xs = [v.co for v in bm.verts]
                if max(max(c[k] for c in xs) - min(c[k] for c in xs) for k in range(3)) < .025: bev = (bev[0], 1)
            objs.append(obj(f'{name}#{i}', bm, mat, bev=bev))
        if '--dbg' in ARGS:
            tl = sorted(((sum(len(q.vertices) - 2 for q in x.data.polygons), x.data.materials[0].name, i) for i, x in enumerate(objs)), reverse=True)
            print('DBG', name, sum(t[0] for t in tl), tl[:8])
        o = join(objs, name); o.parent = parent; o.location = loc
        for k, v in props.items(): o[k] = v
        s.p = []; return o

def col(name, parent, sx, sy, sz, c, off=(0, 0, 0)):
    """Unsichtbarer Kollisionsquader (8 Ecken, keine Fase), Prop col = 1."""
    bm = cb(sx, sy, sz, c[0] + off[0], c[1] + off[1], c[2] + off[2])
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.parent = parent; o['col'] = 1
    return o

# ================================================================ Mods – Optiken (Ursprung: Mitte Unterseite Fuß, Okular −x)
def rail_clamp(b, L, W, Hh, x=0, knobs=1, mat='gun_black'):
    """Picatinny-Fuß mit Klemmleiste und Klemmschrauben auf der linken Seite (−y)."""
    b(cb(L, W, Hh, x, 0, Hh / 2), mat, (.0015, 2))
    b(cb(L * .86, .005, Hh * .8, x, -W / 2 - .002, Hh * .45), 'gun_metal', (.001, 1))   # Klemmleiste
    for i in range(knobs):
        kx = x + (i - (knobs - 1) / 2) * L * .5
        b(lathe([(0, 0), (0, .0058), (.0015, .0062), (.0055, .0062), (.0065, .0045), (.0065, 0)], 10, '-Y', at=(kx, -W / 2 - .004, Hh * .45)), 'gun_metal')
        b(screw((kx, -W / 2 - .0105, Hh * .45), '-y', r=.0028, h=.0008), 'gun_steel')

def m_rmr(r):
    b = B()
    b(cb(.046, .029, .008, 0, 0, .004), 'gun_black', (.0015, 2))                       # Montageplatte
    b(cb(.036, .027, .008, -.002, 0, .012), 'gun_black', (.0018, 2))                   # Gehäuse
    prof = [(-.012, .015), (.019, .015), (.019, .032), (.006, .034), (-.012, .025)]
    for y in (-.0145, .0105): b(prism(prof, .004, y=y), 'gun_black', (.0012, 2))      # Haubenwangen
    b(cb(.015, .029, .0035, .0125, 0, .0325), 'gun_black', (.0012, 2))                 # Haubenbrücke
    b(move(rot(cb(.0015, .021, .0165), ry=-.12), (.012, 0, .0235)), 'lens_red')            # Reflexscheibe
    b(cb(.012, .02, .006, -.016, 0, .019), 'gun_black', (.0012, 2))                    # LED-Gehäuse hinten
    b(lens(.0013, (-.010, 0, .019), '+x', h=.0007, seg=8), 'lens_red')
    for x in (-.008, .004): b(cb(.006, .002, .0035, x, -.0146, .012), 'rubber', (.0006, 1))   # Tasten links
    for x in (-.0195, .0195): b(screw((x, 0, .008), '+z', r=.0026), 'gun_steel')       # Befestigungsschrauben
    b(screw((-.016, 0, .022), '+z', r=.002), 'gun_steel')                               # Höhenverstellung
    b(screw((-.006, .0135, .012), '+y', r=.0018), 'gun_steel')                          # Seitenverstellung
    return b.make('mod_rmr.body', r)

def m_reddot(r):
    b = B(); zc = .046
    rail_clamp(b, .052, .03, .011, knobs=1)
    b(cb(.034, .022, .02, 0, 0, .021), 'gun_black', (.002, 2))                          # Ring-Sockel
    b(lathe([(-.034, 0), (-.034, .0105), (-.036, .012), (-.036, .0158), (-.03, .0162), (-.024, .015), (.022, .015), (.026, .0168),
             (.036, .0172), (.036, .0128), (.032, .0125), (.032, 0)], 14, at=(0, 0, zc)), 'gun_black')
    b(lathe([(-.016, .0154), (-.016, .0163), (.016, .0163), (.016, .0154)], 16, at=(0, 0, zc)), 'gun_black')   # Klemmring
    b(lens(.0107, (-.034, 0, zc), '-x'), 'lens')
    b(lens(.0127, (.032, 0, zc), '+x'), 'lens_red')
    tur = [(0, 0), (0, .0078), (.007, .0078), (.0075, .0072), (.0105, .0072), (.0105, 0)]
    b(lathe(tur, 12, 'Z', at=(.0, 0, zc + .012)), 'gun_black')             # Höhe oben
    b(lathe(tur, 12, 'Y', at=(.0, .012, zc)), 'gun_black')                  # Seite rechts
    b(lathe([(0, 0), (0, .0092), (.01, .0092), (.0115, .0082), (.0115, 0)], 12, '-Y', at=(-.002, -.012, zc)), 'gun_black')  # Batterie links
    b(torus(.0089, .0011, at=(-.002, -.0225, zc), seg=12, seg2=4, axis='Y'), 'gun_black')
    for x in (-.007, .007): b(screw((x, 0, zc + .017), '+z', r=.0016), 'gun_steel')
    return b.make('mod_reddot.body', r)

def m_holo(r):
    b = B()
    rail_clamp(b, .085, .032, .012, knobs=2)
    b(cb(.078, .046, .018, -.004, 0, .021), 'gun_black', (.003, 2))                    # Batteriegehäuse
    b(lathe([(0, 0), (0, .0095), (.008, .0095), (.0095, .0085), (.0095, 0)], 12, 'X', at=(.035, 0, .021)), 'gun_black')   # Batteriekappe vorn
    for y in (-.0205, .0205):   # Haube: vorn/hinten Pfosten, seitlich offen
        for x in (-.0235, .0275): b(cb(.009, .004, .046, x, y, .053), 'gun_black', (.0012, 2))
        b(cb(.056, .004, .006, .002, y, .033), 'gun_black', (.001, 1))
    b(cb(.058, .045, .0045, .002, 0, .0775), 'gun_black', (.0015, 2))                  # Haubendach
    for x in (-.026, .03): b(cb(.004, .045, .005, x, 0, .0315), 'gun_black', (.001, 1))   # Fensterrahmen unten
    b(cb(.0015, .037, .041, .028, 0, .053), 'lens')                                     # Frontscheibe
    b(cb(.0015, .037, .041, -.024, 0, .053), 'lens')                                    # Heckscheibe
    for z in (.024, .016): b(cb(.003, .012, .005, -.043, 0, z), 'rubber', (.0008, 1))  # Helligkeitstasten hinten
    b(screw((.0, .0225, .055), '+y', r=.0035), 'gun_metal')                              # Seitenverstellung
    b(screw((.012, .0, .08), '+z', r=.003), 'gun_metal')                                  # Höhe
    b(cb(.03, .003, .006, -.01, -.0235, .036), 'paint_w', (.0005, 1))                    # Typenschild
    return b.make('mod_holo.body', r)

def scope(r, name, L, tr, orr, ocr, rings, zoom=True, sun=0.0, side=False, cap=False):
    b = B(); zc = max(orr, ocr) + .007; x0, x1 = -L / 2, L / 2
    pts = [(x0 + .007, 0), (x0 + .007, ocr * .74), (x0, ocr * .8), (x0, ocr), (x0 + .028, ocr), (x0 + .034, ocr * .9)]
    a = x0 + .038
    if zoom:   # Vergrößerungsring mit Riffeln
        pts += [(a, tr * 1.3)]
        for i in range(3): pts += [(a + .005 + i * .008, tr * 1.38), (a + .009 + i * .008, tr * 1.38), (a + .011 + i * .008, tr * 1.3)]
        a += .03; pts += [(a, tr * 1.3)]
    pts += [(a + .012, tr), (-.024, tr), (-.02, tr * 1.22), (.02, tr * 1.22), (.024, tr)]
    xb = x1 - (.07 + sun)
    pts += [(xb, tr), (xb + .03, orr), (x1 - .004 - sun, orr)]
    if sun: pts += [(x1 - sun, orr * .97), (x1 - sun + .003, orr * .97), (x1 - sun + .004, orr)]
    pts += [(x1, orr), (x1, orr * .84), (x1 - .006, orr * .8), (x1 - .006, 0)]
    b(lathe(pts, 12, at=(0, 0, zc)), 'gun_black')
    b(lens(ocr * .74, (x0 + .007, 0, zc), '-x'), 'lens')
    b(lens(orr * .8, (x1 - .006, 0, zc), '+x'), 'lens')
    b(lathe([(x0 - .0, ocr * 1.0), (x0 + .012, ocr * 1.03), (x0 + .012, ocr * .9), (x0, ocr * .86)], 12, at=(0, 0, zc)), 'rubber')   # Augenmuschel
    tur = [(0, 0), (0, tr * .95), (.008, tr * .95), (.009, tr * .88), (.012, tr * .88), (.013, tr * .95), (.022, tr * .95), (.024, tr * .8), (.024, 0)]
    b(lathe(tur, 12, 'Z', at=(0, 0, zc + tr * .9)), 'gun_black')            # Höhenturm
    b(lathe(tur, 12, 'Y', at=(0, tr * .9, zc)), 'gun_black')                 # Seitenturm
    b(cb(.0012, .003, .0006, 0, -tr * .9, zc + tr * .9 + .0242), 'paint_w')              # Strichmarke
    if side:   # Parallaxe/Leuchtpunkt links
        b(lathe([(0, 0), (0, tr * 1.05), (.012, tr * 1.05), (.014, tr * .9), (.018, tr * .9), (.018, 0)], 14, '-Y', at=(0, -tr * .9, zc)), 'gun_black')
        b(lens(.003, (0, -tr * .9 - .018, zc), '-y', h=.0008, seg=8), 'lens_red')
    # Montage: Grundplatte, Sockel, Ringe mit Deckelschrauben, Klemmknöpfe links
    span = rings[1] - rings[0]; xm = (rings[0] + rings[1]) / 2
    rail_clamp(b, span + .03, .026, .008, x=xm, knobs=2)
    for xr in rings:
        b(cb(.016, .022, zc - tr - .006, xr, 0, .008 + (zc - tr - .006) / 2), 'gun_black', (.0015, 2))
        b(lathe([(xr - .008, 0), (xr - .008, tr + .0035), (xr + .008, tr + .0035), (xr + .008, 0)], 12, at=(0, 0, zc)), 'gun_black')
        b(cb(.016, .004, .006, xr, -(tr + .004), zc), 'gun_black', (.001, 1))       # Ringteilung
        for dx in (-.0045, .0045): b(screw((xr + dx, -(tr + .006), zc), '-y', r=.0018, h=.0008), 'gun_steel')
    if cap:   # aufgeklappter Objektivdeckel
        b(cyl(orr * 1.06, .005, at=(x1 - .002, 0, zc + orr + orr * 1.06 + .002), axis='X', seg=16), 'gun_black', (.001, 1))
        b(cb(.01, .01, .01, x1 - .002, 0, zc + orr + .003), 'gun_black', (.001, 1))
    return b.make(name + '.body', r)

# ================================================================ Mods – Mündung (Ursprung: hinterer Gewindeanfang, ragt nach +x)
def thread(x0, n, rr, pitch=.002):
    pts = [(x0, 0)]
    for i in range(n): pts += [(x0 + i * pitch, rr * .9), (x0 + i * pitch + pitch / 2, rr)]
    return pts + [(x0 + n * pitch, rr * .9)]

def grooves(x0, x1, R, step, w=.004, d=.0012):
    pts = []; g = x0
    while g + w < x1:
        pts += [(g, R), (g + .0008, R - d), (g + w - .0008, R - d), (g + w, R)]; g += step
    return pts

def m_supp(r, name, R, L, tr, tlen, mat, cap_mat, hexr=0):
    b = B()
    t = thread(0, int(tlen / .003), tr, pitch=.003)
    b(lathe(t + [(tlen, tr * .9), (tlen, 0)], 12), 'gun_metal')
    x = tlen
    if hexr:   # Schlüsselfläche
        b(cyl(hexr, .016, at=(x, 0, 0), axis='X', seg=6), cap_mat, (.0012, 1)); x += .016
    body = [(x, 0), (x, R * .75), (x + .004, R)] + grooves(x + .022, L - .03, R, .024, w=.005) + [(L - .02, R), (L - .02, R * .98), (L - .019, 0)]
    b(lathe(body, 14), mat)
    b(lathe([(L - .02, 0), (L - .02, R * .99), (L - .004, R * .99), (L, R * .88), (L, .0062), (L - .008, .0058), (L - .008, 0)], 16), cap_mat, (.0008, 1))
    b(cyl(.0057, .001, at=(L - .0085, 0, 0), axis='X', seg=10), 'rubber')
    return b.make(name + '.body', r)

def m_comp(r):
    b = B(); R = .0118
    b(lathe(thread(0, 5, .0065) + [(.01, .006), (.01, 0)], 12), 'gun_metal')
    b(lathe([(.01, 0), (.01, R * .8), (.012, R), (.054, R), (.06, R * .82), (.06, .0058), (.052, .0055), (.052, 0)], 12), 'gun_metal')
    for i, x in enumerate((.026, .035, .044)):                                           # Ports oben
        b(cb(.0042, .009 - i * .001, .004, x, 0, R - .0013), 'rubber')
    for y in (-1, 1):
        for x in (.03, .042): b(cyl(.0024, .004, at=(x, -R - .0003 if y < 0 else R + .0003 - .004, .003), axis='Y', seg=8), 'rubber')
    b(cb(.03, .0008, .0035, .036, -R - .0002, -.005), 'gun_steel')                       # Gravurstreifen
    return b.make('mod_comp.body', r)

def m_brake(r):
    b = B()
    b(lathe(thread(0, 6, .0075) + [(.012, .007), (.012, 0)], 12), 'gun_metal')
    b(cyl(.0118, .007, at=(.012, 0, 0), axis='X', seg=6), 'gun_metal', (.001, 1))       # Kontermutter
    b(cyl(.0075, .06, at=(.018, 0, 0), axis='X', seg=12), 'rubber')                        # Seele (dunkel)
    for x, w in ((.023, .012), (.038, .007), (.051, .007), (.067, .011)):                 # Prallflächen
        b(cb(w, .034, .025, x, 0, 0), 'gun_metal', (.0018, 2))
    for z in (-.0105, .0105): b(cb(.055, .022, .004, .045, 0, z), 'gun_metal', (.0012, 1))   # Brücken oben/unten
    b(cyl(.005, .0008, at=(.0725, 0, 0), axis='X', seg=10), 'rubber')                     # Bohrung
    for x in (.03, .044, .058): b(cyl(.0016, .002, at=(x, 0, .012), seg=6), 'rubber')    # Kompensatorlöcher oben
    return b.make('mod_brake.body', r)

# ================================================================ Mods – unten (Ursprung: Mitte Oberseite, hängt nach −z)
def under_clamp(b, L=.056, W=.028):
    b(cb(L, W, .013, 0, 0, -.0065), 'gun_black', (.0018, 2))
    for y in (-1, 1): b(cb(L, .004, .005, 0, y * (W / 2 - .002), .0015), 'gun_black', (.0008, 1))   # Klauen
    b(lathe([(0, 0), (0, .006), (.0015, .0065), (.006, .0065), (.0072, .004), (.0072, 0)], 10, '-Y', at=(0, -W / 2, -.0065)), 'gun_metal')
    b(screw((0, -W / 2 - .0072, -.0065), '-y', r=.0028, h=.0007), 'gun_steel')

def m_vgrip(r):
    b = B(); under_clamp(b)
    pts = [(0, .0128), (.004, .0136)]
    for i in range(7): d = .016 + i * .01; pts += [(d, .0146), (d + .0015, .0134), (d + .0045, .0134), (d + .006, .0146)]
    pts = [(.0, 0)] + pts + [(.094, .0146), (.096, .0146), (.096, 0)]
    b(lathe(pts, 12, '-Z', at=(0, 0, -.012)), 'gun_black')
    b(lathe([(0, 0), (0, .0158), (.01, .016), (.014, .0135), (.016, 0)], 14, '-Z', at=(0, 0, -.106)), 'rubber')   # Endkappe
    b(cb(.006, .03, .006, 0, 0, -.018), 'gun_black', (.001, 1))                          # Kragen
    return b.make('mod_vgrip.body', r)

def m_agrip(r):
    b = B(); under_clamp(b, L=.08)
    prof = [(-.05, -.01), (-.04, -.013), (.004, -.05), (.012, -.056), (.022, -.057), (.029, -.05), (.034, -.016), (.04, -.012), (.042, -.01)]
    b(prism(list(reversed(prof)), .026, y=-.013), 'gun_black', (.003, 2))
    p0, p1 = Vector((-.04, -.013)), Vector((.004, -.05)); d = (p1 - p0).normalized(); ang = math.atan2(d.y, d.x)
    for i in range(6):   # Riffelung auf der Griff-Schräge
        p = p0 + (p1 - p0) * (.12 + i * .15); n = Vector((d.y, -d.x))
        rb = cb(.0028, .022, .0024); rot(rb, ry=-ang); move(rb, (p.x + n.x * .0008, 0, p.y + n.y * .0008))
        b(rb, 'rubber', (.0006, 1))
    b(cb(.016, .027, .005, .019, 0, -.0565), 'rubber', (.001, 1))                        # Fingeranschlag
    return b.make('mod_agrip.body', r)

def m_bipod(r):
    b = B(); under_clamp(b, L=.05, W=.03)
    b(cb(.06, .052, .02, 0, 0, -.023), 'gun_black', (.003, 2))                            # Joch
    b(lathe([(0, 0), (0, .007), (.008, .007), (.009, .005), (.009, 0)], 10, 'X', at=(.03, 0, -.023)), 'gun_metal')   # Schwenkknopf
    for s in (-1, 1):
        lb = B()
        lb(lathe([(0, 0), (0, .0068), (.1, .0068), (.1, 0)], 10, '-Z'), 'gun_black')   # Oberrohr
        lb(lathe([(0, 0), (0, .0078), (.01, .0078), (.012, .0068), (.012, 0)], 10, '-Z', at=(0, 0, -.094)), 'gun_metal')   # Klemmhülse
        lb(lathe([(0, 0), (0, .0049), (.085, .0049), (.085, 0)], 10, '-Z', at=(0, 0, -.1)), 'gun_steel')   # Innenrohr
        for k in range(4): lb(torus(.0049, .0009, at=(0, 0, -.112 - k * .016), seg=8, seg2=3, axis='Z'), 'gun_metal')   # Rastkerben
        lb(lathe([(0, 0), (0, .0062), (.006, .0092), (.016, .0092), (.02, .006), (.02, 0)], 10, '-Z', at=(0, 0, -.183)), 'rubber')   # Fuß
        lb(cyl(.0012, .07, at=(0, -.009, -.08), seg=6), 'gun_steel')                           # Feder
        lb(cyl(.0075, .018, at=(-.009, 0, 0), axis='X', seg=12), 'gun_metal', (.001, 1))     # Gelenk
        lb(cb(.012, .012, .012, 0, 0, -.004), 'gun_black', (.0015, 1))
        for bm, mat, bev in lb.p:
            rot(bm, rx=s * .36, ry=-.12); move(bm, (0, s * .024, -.03)); b(bm, mat, bev)
        b(cyl(.0028, .02, at=(-.01, s * .024, -.03), axis='X', seg=8), 'gun_steel')          # Gelenkbolzen
    return b.make('mod_bipod.body', r)

# ================================================================ Mods – Seite (Ursprung: Mitte Anlagefläche, ragt nach −y)
def m_laser(r):
    b = B()
    b(cb(.05, .007, .028, 0, -.0035, 0), 'gun_black', (.0015, 2))                        # Klemmbacke
    b(lathe([(0, 0), (0, .005), (.006, .005), (.007, .0035), (.007, 0)], 10, '-Z', at=(0, -.0035, -.014)), 'gun_metal')
    b(cb(.07, .028, .032, 0, -.021, 0), 'mod_laser', (.003, 2))                           # Gehäuse
    b(cb(.05, .02, .004, -.004, -.021, .017), 'mod_laser', (.0015, 2))                    # Deckelrippe
    for y, z, rr, m in ((-.027, .007, .004, 'lens_red'), (-.0135, -.006, .0055, 'lens')):
        b(lathe([(0, 0), (0, rr + .0022), (.005, rr + .0022), (.005, rr + .0006), (.0035, rr), (.0035, 0)], 12, 'X', at=(.035, y, z)), 'gun_black')
        b(lens(rr, (.0385, y, z), '+x', seg=12), m)
    b(screw((-.014, -.021, .019), '+z', r=.0032), 'gun_metal')                             # Höhenschraube
    b(screw((-.014, -.035, .004), '-y', r=.0032), 'gun_metal')                             # Seitenschraube
    b(cb(.006, .014, .018, -.038, -.021, 0), 'gun_black', (.0012, 1))                       # Schalterblock hinten
    b(move(rot(cb(.004, .006, .014), ry=.35), (-.0425, -.021, .002)), 'rubber', (.0008, 1))   # Kippschalter
    b(cb(.02, .014, .004, .008, -.021, .0175), 'rubber', (.0012, 1))                       # Drucktaster oben
    b(cb(.024, .0006, .012, .008, -.0353, -.006), 'hazard_y')                              # Warnschild
    b(text('LASER', .0062, '-y', (.008, -.0360, -.006)), 'hazard_k')
    return b.make('mod_laser.body', r)

def m_light(r):
    b = B(); yc = -.028; x0 = -.06
    b(cb(.04, .008, .026, -.004, -.004, 0), 'gun_black', (.0015, 2))                       # Klemmbacke
    b(cb(.03, .01, .015, -.004, -.012, 0), 'gun_black', (.0015, 2))                        # Arm
    b(screw((-.004, -.004, -.013), '-z', r=.003), 'gun_steel')
    pts = [(0, 0), (0, .0085), (.002, .0125), (.022, .0125), (.024, .0116)]
    for i in range(6): a = .028 + i * .0055; pts += [(a, .0126), (a + .0025, .0117)]
    pts += [(.062, .0125), (.08, .0125), (.08, 0)]
    b(lathe(pts, 14, at=(x0, yc, 0)), 'mod_alu')                                        # Körper Alu natur (auf schwarzen Waffen sichtbar)
    head = [(.08, 0), (.08, .0125), (.094, .0168), (.118, .0168), (.12, .0158), (.12, .0138), (.114, .0136), (.114, 0)]
    b(lathe(head, 14, at=(x0, yc, 0)), 'gun_black')                                     # Kopf schwarz
    b(cyl(.0134, .0006, at=(x0 + .114, yc, 0), axis='X', seg=16), 'mod_reflector')
    b(lens(.0034, (x0 + .1146, yc, 0), '+x', h=.002, seg=10), 'mod_lamplens')            # LED
    b(lens(.0135, (x0 + .1147, yc, 0), '+x', h=.0016, seg=16), 'glass')
    for k in range(4):   # Zinnenkranz am Kopf
        t = cb(.004, .006, .004, 0, 0, .0152); rot(t, rx=k * H + math.pi / 4); move(t, (x0 + .12, yc, 0)); b(t, 'gun_black', (.0008, 1))
    b(lens(.0078, (x0, yc, 0), '-x', h=.0035, seg=12), 'rubber')                          # Heckschalter
    b(cb(.016, .006, .003, -.03, yc, .0128), 'rubber', (.0008, 1))                        # Druckschalterleiste
    return b.make('mod_light.body', r)

# ================================================================ Pistolen-Aufsätze (Leon 03.12.2026: eigene, kleinere Modelle)
# Unterschienen-Zubehör (Slot side, nur Pistolen): gebaut im Hilfsrahmen F – Schienenfläche bei z = 0, Gehäuse wächst nach +z (vom Rahmen weg),
# Seiten ±y (+y = Sichtseite), Lichtaustritt +x. pistol_side() dreht F um x (+90°): F-z → −y (ragt wie jeder Seitenaufsatz nach −y), F+y → +z.
# An Vex P9/Duke 45 ist m_side um +90° um x gedreht (Unterschiene, Aufsatz hängt nach unten, F+y zeigt nach links), an der Viper (Seitenschiene links) nicht.
def pistol_side(b):
    for bm, mat, bev in b.p: rot(bm, rx=H)

def ptext(s_, size, at):
    """Schrift auf der Sichtseite F+y, Oberkante zur Schiene (an der Pistole von links lesbar, nicht kopfüber)."""
    bm = text(s_, size, '+y'); rot(bm, ry=math.pi); return move(bm, at)

def p_clamp(b, L, x=0.0, W=.0205):
    """Schienenklemme mit Klauen links/rechts, Querbolzen (Schlitzkopf +y, Mutter −y)."""
    b(cb(L, W, .0058, x, 0, .0029), 'gun_black', (.0012, 2))
    for sy in (-1, 1): b(cb(L * .92, .0017, .0042, x, sy * (W / 2 + .0002), -.0009), 'gun_black', (.0006, 1))   # Klauen um die Schiene
    xb = x - L * .26
    b(cyl(.0024, W + .004, at=(xb, -W / 2 - .002, .0032), axis='Y', seg=8), 'gun_steel')                        # Querbolzen
    b(screw((xb, W / 2 + .002, .0032), '+y', r=.0031, h=.0011), 'gun_steel')
    b(cyl(.0034, .0016, at=(xb, -W / 2 - .0036, .0032), axis='Y', seg=6), 'gun_metal')                          # Sechskantmutter
    b(cb(.0035, W * .56, .0012, x + L * .22, 0, -.0005), 'gun_metal', (.0004, 1))                                # Querriegel (in der Schienennut)

def p_housing(b, x0, x1, d0, d1, W, mat, rear_cut=.006, front_cut=.0):
    """Gehäuse: Seitenprofil (x, Tiefe) mit abgeschrägter Hinterkante, über W extrudiert, kräftige Fase."""
    pts = [(x0, d0), (x1, d0), (x1, d1 - front_cut), (x1 - front_cut, d1), (x0 + rear_cut, d1), (x0, d1 - rear_cut)]
    b(prism(pts, W, -W / 2), mat, (.0032, 2))

def p_paddles(b, x, d, W):
    """Beidseitige Wippschalter hinten (gummiert, mit Riffeln)."""
    for sy in (-1, 1):
        y = sy * (W / 2 + .0002)
        pr = [(x - .0035, d - .0055), (x + .0055, d - .0055), (x + .007, d + .0055), (x - .0045, d + .0065)]
        b(prism(pr, .0022, y if sy > 0 else y - .0022), 'rubber', (.0006, 1))
        for k in range(3): b(cb(.0012, .0006, .0085, x - .001 + k * .0028, y + sy * .0024, d + .0004), 'gun_black')

def p_ribs(b, x0, n, d, W, step=.003, h=.009):
    for sy in (-1, 1):
        for k in range(n): b(cb(.0013, .0007, h, x0 + k * step, sy * (W / 2 + .0002), d), 'gun_black')

def m_light_p(r):
    """Kompakte Pistolenlampe (Alu natur, schwarzer Kopf): 56 mm lang, 23,5 mm breit, hängt 28 mm unter der Schiene."""
    b = B(); W = .0235; zc = .0172
    p_clamp(b, .03, x=-.003)
    p_housing(b, -.024, .02, .0055, .028, W, 'mod_alu', rear_cut=.007)
    b(lathe([(.019, 0), (.019, .0104), (.0205, .0112), (.0275, .0112), (.029, .0105), (.029, .0094), (.0278, .0091), (.0278, 0)], 16, at=(0, 0, zc)), 'gun_black')   # Kopf
    for k in range(4):   # Zinnen am Kopf
        t = cb(.003, .004, .003, .0275, 0, .0109); rot(t, rx=k * H + math.pi / 4, c=(0, 0, 0)); move(t, (0, 0, zc)); b(t, 'gun_black', (.0006, 1))
    b(cyl(.0092, .0006, at=(.0276, 0, zc), axis='X', seg=16), 'mod_reflector')
    b(lens(.0026, (.0282, 0, zc), '+x', h=.0016, seg=10), 'mod_lamplens')                                       # LED
    b(lens(.0092, (.0284, 0, zc), '+x', h=.0012, seg=16), 'glass')
    p_paddles(b, -.0175, .0175, W)
    p_ribs(b, -.008, 5, .019, W)
    for sy in (-1, 1): b(cb(.03, .0006, .0013, -.002, sy * (W / 2 + .0001), .0095), 'gun_black')                 # Gehäusefuge
    b(cb(.024, .015, .0008, -.004, 0, .0283), 'gun_black', (.0003, 1))                                            # Batteriedeckel (außen)
    b(screw((-.0145, 0, .0287), '+z', r=.0016, h=.0006), 'gun_steel'); b(screw((.0065, 0, .0287), '+z', r=.0016, h=.0006), 'gun_steel')
    b(ptext('PL-1', .0042, (.0045, W / 2 + .0005, .021)), 'gun_black')                                       # Typenschild Sichtseite
    b(cb(.011, .0005, .0016, .0045, W / 2 + .0003, .0158), 'paint_w')                                            # Lumen-Streifen
    pistol_side(b); return b.make('mod_light_p.body', r)

def m_laser_p(r):
    """Kompakter Pistolenlaser (Wolfsgrau): 34 mm lang, rote Austrittsöffnung vorn unten, Justierschrauben, Warnschild."""
    b = B(); W = .021; zc = .0175
    p_clamp(b, .026, x=-.002, W=.0195)
    p_housing(b, -.018, .016, .0052, .0235, W, 'mod_laser', rear_cut=.006, front_cut=.003)
    b(lathe([(.0155, 0), (.0155, .0046), (.0172, .0046), (.0186, .0041), (.0186, .0032), (.0178, .003), (.0178, 0)], 12, at=(0, 0, zc)), 'gun_black')   # Fassung
    b(lens(.0029, (.0179, 0, zc), '+x', h=.0012, seg=10), 'lens_red')
    b(screw((-.002, W / 2 + .0002, .0175), '+y', r=.0022, h=.0007), 'gun_metal')                                 # Seitenjustage
    b(screw((-.002, 0, .0236), '+z', r=.0022, h=.0007), 'gun_metal')                                             # Höhenjustage
    for sy in (-1, 1): b(cb(.0075, .0016, .007, -.0125, sy * (W / 2 + .0004), .0145), 'rubber', (.0006, 1))       # Drucktaster beidseitig
    b(cb(.014, .0005, .0062, .0045, W / 2 + .0003, .0115), 'hazard_y')                                            # Warnschild
    b(ptext('LASER', .0028, (.0045, W / 2 + .0007, .0115)), 'hazard_k')
    b(cb(.02, .0005, .0011, -.001, -W / 2 - .0002, .0105), 'gun_black')                                          # Fuge rechts
    b(cb(.016, .012, .0007, -.003, 0, .0237), 'gun_black', (.0003, 1))                                            # Batteriedeckel
    pistol_side(b); return b.make('mod_laser_p.body', r)

def m_combo_p(r):
    """Lampe + Laser für die Pistolen-Unterschiene: Wolfsgrau, Alu-Lampenring, Laser unter dem Reflektor, 54 mm lang."""
    b = B(); W = .025; zl = .0158; zr = .0278; f = -.004   # f: Front gegenüber dem ersten Entwurf zurückgesetzt (frei vom Abzugbügel, bündig mit dem Schlitten)
    p_clamp(b, .03, x=-.004, W=.0205)
    p_housing(b, -.026, .024 + f, .0055, .0325, W, 'mod_laser', rear_cut=.008)
    b(lathe([(.023, 0), (.023, .0098), (.0245, .0106), (.0305, .0106), (.032, .0099), (.032, .0088), (.0308, .0085), (.0308, 0)], 16, at=(f, 0, zl)), 'mod_alu')   # Lampenring
    b(cyl(.0086, .0006, at=(.0306 + f, 0, zl), axis='X', seg=16), 'mod_reflector')
    b(lens(.0024, (.0312 + f, 0, zl), '+x', h=.0015, seg=10), 'mod_lamplens')
    b(lens(.0086, (.0314 + f, 0, zl), '+x', h=.0011, seg=16), 'glass')
    b(cb(.006, .016, .0062, .027 + f, 0, zr), 'gun_black', (.0012, 2))                                           # Laserfenster-Block
    b(lathe([(.0298, 0), (.0298, .0026), (.0304, .0023), (.0304, 0)], 10, at=(f, 0, zr)), 'gun_black')
    b(lens(.002, (.0302 + f, 0, zr), '+x', h=.0009, seg=8), 'lens_red')
    p_paddles(b, -.019, .02, W)
    p_ribs(b, -.008, 4, .022, W, h=.01)
    b(screw((.009, W / 2 + .0002, .027), '+y', r=.0019, h=.0006), 'gun_metal'); b(screw((.009, 0, .0327), '+z', r=.0019, h=.0006), 'gun_metal')   # Laser-Justage
    b(cb(.015, .0005, .0055, .0095, W / 2 + .0003, .0205), 'hazard_y')                                           # Warnschild zwischen Rippen und Lampenring
    b(ptext('LASER', .0025, (.0095, W / 2 + .0007, .0205)), 'hazard_k')
    b(ptext('CL-2', .0042, (-.004, W / 2 + .0005, .0135)), 'gun_black')
    b(cb(.028, .018, .0008, -.004, 0, .0328), 'gun_black', (.0003, 1))                                           # Batteriedeckel
    for x in (-.0155, .0075): b(screw((x, 0, .0332), '+z', r=.0015, h=.0006), 'gun_steel')
    pistol_side(b); return b.make('mod_combo_p.body', r)

# Pistolen-Mündung (Slot muzzle, nur Pistolen): Ursprung = hintere Stirnfläche auf der Laufachse, ragt nach +x, Innengewinde (das Laufgewinde
# verschwindet darin). m_muzzle der Pistolen sitzt direkt vor dem Schlitten (Vex P9, Duke 45) bzw. am Gewindeanfang (Viper).
def m_comp_p(r):
    """Kurzer Pistolen-Kompensator im Schlittenprofil: 30 mm, drei Gasschlitze oben, Klemmschrauben beidseitig."""
    b = B(); W = .0225
    prof = [(0, -.0118), (.0255, -.0118), (.03, -.0075), (.03, .0085), (.026, .0124), (0, .0124)]
    b(prism(prof, W, -W / 2), 'gun_black', (.0028, 2))
    for i, x in enumerate((.009, .0155, .022)):                                                                 # Gasschlitze oben
        b(cb(.0036, .0105 - i * .0012, .0016, x, 0, .0118), 'rubber', (.0005, 1))
    for sy in (-1, 1):
        for x in (.012, .021): b(cb(.0042, .0012, .0034, x, sy * (W / 2 - .0002), .0035), 'rubber', (.0004, 1))    # Seitenports
        b(screw((.0055, sy * (W / 2 + .0001), -.0045), '+y' if sy > 0 else '-y', r=.0019, h=.0006), 'gun_steel')   # Klemmschrauben
        b(cb(.018, .0005, .0011, .015, sy * (W / 2 + .0001), -.0085), 'gun_metal')                               # Zierlinie
    b(lathe([(.0296, 0), (.0296, .0052), (.0303, .0048), (.0303, 0)], 12), 'rubber')                              # Bohrung vorn
    b(lathe([(-.0004, 0), (-.0004, .0072), (.0006, .0072), (.0006, 0)], 12), 'gun_metal')                       # Innengewinde-Kragen hinten
    b(text('C&C', .0034, '-y', (.015, -W / 2 - .0005, -.0035)), 'gun_metal')
    return b.make('mod_comp_p.body', r)

def m_supp_p(r):
    """Kurzer Pistolen-Schalldämpfer (Ø 27 mm, 118 mm): gerändelter Gewindekragen hinten, Rohr mit Rillen, Frontkappe mit Schlüsselbohrungen."""
    b = B(); R = .0135; L = .118
    body = [(0, 0), (0, R * .62), (.0008, R * .9)]
    for k in range(10): x = .002 + k * .0024; body += [(x, R * .99), (x + .0012, R * .93)]                     # Rändel hinten
    body += [(.026, R * .93), (.027, R)] + grooves(.04, L - .03, R, .019, w=.004, d=.0009) + [(L - .016, R), (L - .016, 0)]
    b(lathe(body, 16), 'gun_black')
    b(lathe([(-.0004, 0), (-.0004, .0072), (.001, .0072), (.001, 0)], 12), 'gun_metal')                         # Innengewinde
    b(lathe([(.0258, R * .935), (.0258, R * 1.003), (.0272, R * 1.003), (.0272, R * .935)], 16), 'gun_metal')   # Trennring
    b(lathe([(L - .016, 0), (L - .016, R * .995), (L - .004, R * .995), (L, R * .86), (L, .0058), (L - .006, .0054), (L - .006, 0)], 16), 'gun_metal', (.0008, 1))
    b(cyl(.0052, .0009, at=(L - .0065, 0, 0), axis='X', seg=10), 'rubber')                                       # Bohrung
    for k in range(4):   # Schlüsselbohrungen in der Frontkappe
        a = k * H + math.pi / 4; b(cyl(.0013, .001, at=(L - .0002, .0088 * math.cos(a), .0088 * math.sin(a)), axis='X', seg=6), 'rubber')
    b(text('C&C  9MM', .0036, '-y', (.07, -R - .0004, 0)), 'paint_w')
    return b.make('mod_supp_p.body', r)

# Magazinverlängerung (Slot mag, nur Pistolen): Ursprung = Mitte Oberseite am Magazinschacht, hängt nach −z; m_mag der Pistolen ist um den
# Griffwinkel gedreht. Kurz (Vex P9, Duke 45: Griff 42 mm länger) und lang (Viper, Variante 'long' über die Marken-Prop var).
def m_extmag_p(r, name='mod_extmag_p', long=False):
    b = B()
    if long:   # 33er-Stangenmagazin für die Viper (Werksmagazin ist schon 85 mm lang)
        d, w, Lb = .03, .024, .132
        b(cb(d, w, Lb + .004, 0, 0, .002 - (Lb + .004) / 2), 'gun_black', (.003, 2))
        for sx in (-1, 1): b(cb(.0045, w + .0026, Lb - .03, sx * d * .26, 0, -.012 - (Lb - .03) / 2), 'gun_black', (.0012, 1))   # Längsrippen
        for k in range(7): b(cyl(.0022, .0008, at=(-d * .05, -w / 2 - .0006, -.016 - k * .015), axis='Y', seg=8), 'brass')         # Sichtlöcher
        b(text('33', .0068, '-y', (d * .12, -w / 2 - .0008, -.09)), 'gun_steel')
        zb = -Lb
    else:      # Verlängerungshülse im Griffprofil + Bodenplatte: Griff 42 mm länger
        d, w, Ls = .0305, .0285, .028
        sl = [(-d / 2, .004), (d / 2, .004), (d / 2 + .002, -Ls * .45), (d / 2 + .001, -Ls), (-d / 2 - .001, -Ls), (-d / 2, -Ls * .5)]
        b(prism(sl, w, -w / 2), 'gun_black', (.0025, 2))
        for k in range(4): b(cb(.0015, w + .0012, .0026, d / 2 + .0013 - k * .0002, 0, -.006 - k * .0055), 'gun_black', (.0005, 1))   # Fingerrillen vorn
        for sy in (-1, 1):
            for k in range(3):
                for j in range(4): b(cb(.0014, .0005, .0014, -.009 + j * .006 + (k % 2) * .003, sy * (w / 2 + .0001), -.008 - k * .006), 'rubber')   # Griffstruktur
        b(cyl(.0022, .0008, at=(-.0035, -w / 2 - .0005, -.017), axis='Y', seg=8), 'brass')                       # Sichtloch
        b(cb(d * .8, .0006, .0012, 0, -w / 2 - .0002, -.0015), 'gun_metal')                                         # Fuge Griff/Hülse
        zb = -Ls
    # Bodenplatte (Alu) mit Frontlippe, Halteschraube und Gravur
    bw = w + .004; bd = d + .006
    pl = [(-bd / 2, zb), (bd / 2, zb), (bd / 2 + .003, zb - .005), (bd / 2 + .001, zb - .0125), (-bd / 2 + .003, zb - .0125), (-bd / 2 - .001, zb - .007)]
    b(prism(pl, bw, -bw / 2), 'mod_alu', (.0022, 2))
    b(cb(bd * .55, bw * .72, .0012, -.002, 0, zb - .0126), 'gun_black', (.0004, 1))                                 # Gummi-Auflage
    b(screw((-.002, 0, zb - .0139), '-z', r=.0021, h=.0007), 'gun_steel')
    for sy in (-1, 1): b(cb(bd * .7, .0005, .0011, .001, sy * (bw / 2 + .0001), zb - .0035), 'gun_black')           # Zierfuge
    b(text('+5' if not long else '+13', .0042, '-y', (.0, -bw / 2 - .0004, zb - .008)), 'gun_black')
    return b.make(name + '.body', r)

# ================================================================ Mods – Magazine (Ursprung: Mitte Oberseite, hängt nach −z)
def mag_top(b, w=.05):
    for y in (-1, 1): b(cb(w, .004, .006, -.003, y * .009, -.002), 'gun_black', (.0008, 1))   # Lippen
    b(cyl(.0048, .03, at=(-.022, 0, .0005), axis='X', seg=10), 'brass')
    b(cyl(.0048, .012, at=(.008, 0, .0005), axis='X', seg=10, r2=.0016), 'mod_copper')

def m_extmag(r):
    b = B(); Lm = .26; N = 8
    def off(t): return .03 * t * t
    def hw(t): return .031 - .003 * t
    back = [(off(i / N) - hw(i / N), -(Lm - .012) * i / N) for i in range(N + 1)]
    front = [(off(i / N) + hw(i / N), -(Lm - .012) * i / N) for i in range(N, -1, -1)]
    b(prism(back + front, .026, y=-.013), 'gun_black', (.003, 2))
    for s in (-.25, .3):   # Seitenrippen beidseitig
        rib = [(off(i / N) + s * hw(i / N) - .003, -.03 - (Lm - .07) * i / N) for i in range(N + 1)]
        rib += [(off(i / N) + s * hw(i / N) + .003, -.03 - (Lm - .07) * i / N) for i in range(N, -1, -1)]
        b(prism(rib, .0015, y=-.0145), 'gun_black', (.0006, 1)); b(prism(rib, .0015, y=.013), 'gun_black', (.0006, 1))
    for k in range(6):   # Sichtlöcher links
        t = .15 + k * .12; b(cyl(.0024, .0007, at=(off(t) - hw(t) * .62, -.0137, -(Lm - .012) * t), axis='Y', seg=8), 'brass')
    a = -math.atan(2 * .03 / (Lm - .012))
    bp = cb(.074, .033, .014, 0, 0, -.007); rot(bp, ry=a); move(bp, (off(1) + .0, 0, -(Lm - .012) + .002)); b(bp, 'gun_orange', (.003, 2))
    b(move(rot(cb(.05, .0336, .004, 0, 0, -.016), ry=a), (off(1), 0, -(Lm - .012) + .002)), 'gun_black', (.0015, 1))   # Bodenplatten-Lippe
    mag_top(b)
    return b.make('mod_extmag.body', r)

def m_drum(r):
    b = B(); zc = -.13
    b(cb(.058, .026, .07, 0, 0, -.035), 'gun_black', (.003, 2))                           # Zuführturm
    for z in (-.025, -.05): b(cb(.06, .028, .004, 0, 0, z), 'gun_black', (.001, 1))
    mag_top(b)
    b(lathe([(0, 0), (0, .058), (.003, .065), (.007, .0705), (.049, .0705), (.053, .065), (.056, .058), (.056, 0)], 22, 'Y', at=(0, -.028, zc)), 'gun_black')
    b(lathe([(-.004, .0702), (-.004, .0712), (.004, .0712), (.004, .0702)], 22, 'Y', at=(0, 0, zc)), 'gun_orange')   # Farbring
    for y, f in ((-.028, '-y'), (.028, '+y')):
        b(torus(.046, .0028, at=(0, y, zc), seg=18, seg2=5, axis='Y'), 'gun_black')
    b(lathe([(0, 0), (0, .017), (.006, .017), (.007, .014), (.007, 0)], 14, '-Y', at=(0, -.028, zc)), 'gun_metal')   # Nabe
    b(cb(.05, .006, .009, 0, -.0375, zc), 'gun_metal', (.0015, 1))                          # Aufzugsschlüssel
    b(lathe([(0, 0), (0, .0055), (.011, .0055), (.012, 0)], 10, '-Y', at=(.022, -.0405, zc)), 'rubber')
    for k in range(6):   # Patronen im Sichtfenster
        a = math.radians(205 + k * 12)
        b(cyl(.0042, .002, at=(.056 * math.cos(a), -.0296, zc + .056 * math.sin(a)), axis='Y', seg=8), 'brass')
    b(text('100', .012, '-y', (0, -.0284, zc + .03)), 'paint_w')
    return b.make('mod_drum.body', r)

# ================================================================ Munition (Ursprung: Mitte Unterseite; L = x, D = y, H = z)
# Leon 03.12.2026: „Wenn ich Magazine fülle, sollen die Munitionskisten aufgehen und die Patronen darin weniger werden.“
# Schachteln/Dosen sind hohl, der Deckel ist ein eigenes Teil (Prop part = lid, Ursprung = Scharnier, axis/open wie die Teilesatz-Tabletts;
# Dosen zusätzlich der Verschlusshebel als Teil latch). Die Patronen setzt das Spiel selbst ein (crate/js/ammobox.js): Modell round_<aid>
# (eine Patrone, Ursprung Mitte Boden, Achse +z) im Raster der Marke m_rounds (Props nx, ny, nz, px, py, pz, spin; Marke = Mitte der
# untersten Lage, Drehung der Marke = Lage der Patrone). Offene Schachteln (Schrot, 40 mm) tragen die volle Füllung zusätzlich als
# Teil fill (dieselben Patronen, im Lager sichtbar; das Spiel blendet sie aus, sobald es die Patronen selbst zeichnet).
OPEN_BOX, OPEN_CAN, OPEN_LATCH = -1.95, 1.85, -.55
# Patronen: len = Gesamtlänge, case = Hülsenlänge, r = sichtbarer Körperradius (Löcher im Einsatz), seg = Rundungsteilung
RND = {
    'a9':   dict(len=.0297, case=.0192, r=.00495, seg=10),
    'a45':  dict(len=.0324, case=.0228, r=.0061, seg=10),
    'a357': dict(len=.0400, case=.0330, r=.0048, seg=10),
    'a556': dict(len=.0574, case=.0447, r=.00478, seg=10),
    'a762': dict(len=.0711, case=.0512, r=.006, seg=10),
    'a50':  dict(len=.138, case=.099, r=.0102, seg=12),
    'a12':  dict(len=.070, case=.070, r=.0104, seg=10),
    'a40':  dict(len=.089, case=.050, r=.0204, seg=14),
}

def _zl(pts, seg): return lathe(pts, seg, 'Z')

def round_parts(aid):
    """Eine Patrone als Liste (bmesh, Material), stehend: Boden bei z = 0, Spitze nach +z."""
    s = RND[aid]['seg']; P = []
    def add(bm, mat): P.append((bm, mat))
    if aid == 'a9':
        add(_zl([(0, 0), (0, .0046), (.0005, .00495), (.0011, .00495), (.0013, .0041), (.0023, .0041), (.0029, .00493), (.0185, .00483), (.0192, .00478), (.0192, .0045)], s), 'brass')
        add(_zl([(.0189, .00452), (.0215, .00452), (.0245, .0041), (.027, .0031), (.0287, .0017), (.0297, 0)], s), 'mod_copper')
    elif aid == 'a45':
        add(_zl([(0, 0), (0, .0058), (.0006, .0061), (.0012, .0061), (.0015, .0052), (.0026, .0052), (.0032, .006), (.0222, .00595), (.0228, .0059), (.0228, .0057)], s), 'brass')
        add(_zl([(.0225, .0057), (.0262, .0057), (.0285, .005), (.0305, .0036), (.0318, .002), (.0324, 0)], s), 'mod_copper')
    elif aid == 'a357':   # Randpatrone, Teilmantel-Hohlspitz: Kupfermantel, Bleikappe, Höhlung
        add(_zl([(0, 0), (0, .0066), (.0005, .0069), (.0011, .0069), (.0014, .0048), (.0300, .0048), (.0302, .00465), (.0306, .00465), (.0308, .0048), (.0328, .0047), (.033, .0045)], s), 'brass')
        add(_zl([(.0327, .00452), (.0362, .00452), (.0373, .0042), (.0373, .0035)], s), 'mod_copper')
        add(_zl([(.0371, .0042), (.0388, .0036), (.0398, .0027), (.0398, .0013), (.0392, .001), (.0392, 0)], s), 'mod_lead')
        for k in range(6):   # Kerben der Spitze
            a = 2 * math.pi * k / 6; nb = cb(.0016, .0004, .0012, .003 * math.cos(a), .003 * math.sin(a), .0392); rot(nb, rz=a, c=(.003 * math.cos(a), .003 * math.sin(a), 0)); add(nb, 'mod_hole')
    elif aid == 'a556':   # Flaschenhals, M855 mit grüner Spitze
        add(_zl([(0, 0), (0, .0045), (.0006, .00478), (.0011, .00478), (.0014, .004), (.0024, .004), (.003, .00475), (.036, .0046), (.0397, .0032), (.0447, .00315), (.0447, .0029)], s), 'brass')
        add(_zl([(.044, .00286), (.0475, .00286), (.0515, .0024), (.0545, .0016)], s), 'mod_copper')
        add(_zl([(.0544, .0016), (.0565, .0009), (.0574, 0)], s), 'mod_tipg')
    elif aid == 'a762':
        add(_zl([(0, 0), (0, .0055), (.0006, .006), (.0012, .006), (.0016, .0051), (.0028, .0051), (.0034, .00597), (.039, .0057), (.0432, .0044), (.0512, .0043), (.0512, .0039)], s), 'brass')
        add(_zl([(.0505, .0039), (.056, .0039), (.0625, .0032), (.0675, .0018), (.0711, 0)], s), 'mod_copper')
    elif aid == 'a50':    # .50 BMG mit Gurtglied (M9): zwei Schlaufen um die Hülse, Brücke zur Nachbarpatrone (+y)
        add(_zl([(0, 0), (0, .0098), (.0012, .0102), (.003, .0102), (.0036, .0086), (.0062, .0086), (.007, .0101), (.076, .0094), (.081, .0071), (.099, .0069), (.099, .0066)], s), 'brass')
        add(_zl([(.098, .0065), (.108, .0065), (.12, .0055), (.131, .0032), (.138, 0)], s), 'mod_copper')
        for z, rc in ((.026, .0099), (.064, .0096)):
            add(torus(rc + .0011, .0011, at=(0, 0, z), seg=12, seg2=4, axis='Z'), 'gun_metal')
            add(cb(.0018, .0135, .0032, -rc * .72, .0118, z), 'gun_metal')                    # Brücke (oben, wenn die Patrone liegt)
        add(cb(.0018, .006, .04, -.0096, .0128, .045), 'gun_metal')                                # Steg zwischen den Schlaufen
    elif aid == 'a12':    # Schrotpatrone: Messingboden mit Zündhütchen und Bodenstempel, Kunststoffhülse mit Sternfaltung (steckt unten im Pappgitter)
        add(_zl([(0, 0), (0, .0108), (.0012, .0111), (.0016, .0104), (.013, .0104), (.0135, .0102), (.0135, .0098)], s), 'brass')
        add(_zl([(.0128, .0101), (.066, .0101), (.0685, .0098), (.07, .0082), (.0697, .002), (.0694, 0)], s), 'mod_hull')
        add(cyl(.0028, .0004, at=(0, 0, -.0003), seg=10), 'gun_steel')
        add(cyl(.0045, .0002, at=(0, 0, -.0002), seg=10), 'mod_brass_d')                                # Zündhütchen-Ring
        for s_, x in (('12', -.0068), ('GA', .0068)):
            t_ = text(s_, .0032, '+z'); rot(t_, rx=math.pi); rot(t_, rz=H if x > 0 else -H); move(t_, (x, 0, -.0002)); add(t_, 'mod_print')
    elif aid == 'a40':    # 40-mm-Granate M433: Alu-Hülse, Führungsband, Ogive oliv-gold mit gelbem Ring, Zünderkappe
        add(_zl([(0, 0), (0, .0198), (.0006, .0206), (.0026, .0206), (.0031, .019), (.0046, .019), (.0052, .0199), (.05, .0199), (.0502, .0195)], s), 'gun_steel')
        add(_zl([(.0498, .0197), (.0535, .0197), (.0535, .0204), (.0585, .0204), (.0585, .0201), (.061, .0201)], s), 'mod_copper')
        add(_zl([(.0605, .0201), (.067, .0201), (.077, .017), (.085, .0105), (.0885, .0055), (.0888, 0)], s), 'mod_gren')
        add(_zl([(.0617, .0203), (.0657, .0203)], s), 'sign_y')
        add(_zl([(.0868, .0072), (.0886, .0062), (.0893, .004), (.0895, 0)], s), 'gun_metal')
    return P

def round_root(aid):
    r = root('round_' + aid, kind='round'); b = B()
    for bm, mat in round_parts(aid): b(bm, mat)
    b.make(r.name + '.body', r); return r

def fill_part(r, aid, mk):
    """Volle Füllung als Teil fill (gleiche Patronen wie round_<aid> an den Rasterplätzen der Marke m_rounds)."""
    b = B(); u = mk; M = mk.matrix_basis.copy()
    for i, j, k in grid(u):
        T = Matrix.Translation(Vector((u.location.x + (i - (u['nx'] - 1) / 2) * u['px'], u.location.y + (j - (u['ny'] - 1) / 2) * u['py'], u.location.z + k * u['pz'])))
        R = M.to_3x3().to_4x4()
        for bm, mat in round_parts(aid):
            bm.transform(T @ R); b(bm, mat)
    return b.make(r.name + '.fill', r, part='fill')

def grid(m): return [(i, j, k) for k in range(m['nz']) for j in range(m['ny']) for i in range(m['nx'])]

def rounds_mark(r, at, nx, ny, nz=1, px=0, py=0, pz=0, spin=1, rx=0.0, ry=0.0):
    e = mark('m_rounds', at, r, nx=nx, ny=ny, nz=nz, px=round(px, 5), py=round(py, 5), pz=round(pz, 5), spin=spin)
    e.rotation_euler = (rx, ry, 0); return e

def holes(b, nx, ny, px, py, z, rr, cx=0.0, cy=0.0):
    """Dunkle Löcher im Einsatz unter jeder Patrone (sichtbar, wenn sie herausgenommen ist)."""
    for i in range(nx):
        for j in range(ny):
            b(cyl(rr, .0004, at=(cx + (i - (nx - 1) / 2) * px, cy + (j - (ny - 1) / 2) * py, z), seg=10), 'mod_hole')

def ammo_box(r, aid, L, D, Hh, body, band, cal, sub, band_txt='paper', nx=10, ny=5, px=.0116, py=.0145):
    """Karton-Schachtel (50 Patronen) mit Klappdeckel: Deckel = Deckelplatte + Hülse vorn/seitlich + Einstecklasche (Teil lid, Scharnier = Falz
    hinten oben, Achse x); hinten bleibt der Hülsenstreifen am Körper. Innen ein Kunststoff-Steckeinsatz mit nx × ny Löchern."""
    R = RND[aid]; n = r.name; lt = .0025; sk = .016
    sink = R['case'] * .45                                     # so tief stecken die Hülsen im Einsatz
    zt = Hh - lt - .0015 - (R['len'] - sink)                   # Oberkante Einsatz: Spitzen 1,5 mm unter der Deckelplatte
    b = B()
    sh = box(L, D, Hh - .002); bevel(sh, .0025, 2); recess(sh, (0, 0, 1), inset=.0012, depth=Hh - .002 - (zt - .002)); b(sh, body)   # hohler Körper
    w_in = .0037; iw, idp = L - 2 * w_in, D - 2 * w_in; ib = B()                                       # Innenleben: Teil inner (geschlossen nicht gezeichnet)
    ib(frame(iw - .0002, idp - .0002, .0005, Hh - .0025 - zt, zt), 'cardboard')                       # Innenseite (Rohkarton)
    ib(cb(iw - .0004, idp - .0004, .002, 0, 0, zt - .001), 'mod_tray', (.0004, 1))                    # Einsatz (Platte)
    ib(frame(iw - .0012, idp - .0012, .0016, .004, zt - .0002), 'mod_tray', (.0004, 1))               # Einsatzrand
    for j in range(ny - 1): ib(cb(nx * px - .002, .0012, .0012, 0, (j - (ny - 2) / 2) * py, zt + .0004), 'mod_tray')   # Rippen zwischen den Reihen
    holes(ib, nx, ny, px, py, zt, min(R['r'] * 1.12, px * .47, py * .47))
    ib.make(n + '.inner', r, part='inner')
    b(cb(L + .0024, .0012, sk - .002, 0, D / 2 + .0006, Hh - .002 - (sk - .002) / 2), body, (.0005, 1))  # Hülsenstreifen hinten (bleibt am Körper)
    b(cb(L + .0012, D + .0012, Hh * .3, 0, 0, Hh * .4), band, (.0008, 1))                              # Farbband
    b(text(cal, Hh * .2, '-y', (0, -(D / 2 + .0013), Hh * .4)), band_txt)
    b(text(cal, Hh * .2, '+y', (0, D / 2 + .0013, Hh * .4)), band_txt)
    b(text('50 CARTRIDGES', Hh * .075, '-y', (0, -(D / 2 + .0009), Hh * .13)), 'mod_print')
    b(text(cal, Hh * .17, '+x', (L / 2 + .0013, 0, Hh * .4)), band_txt)
    b.make(n + '.body', r)
    # Deckel (Drehpunkt: Falz hinten oben)
    piv = Vector((0, D / 2 + .0012, Hh - lt / 2)); l = B()
    l(cb(L + .0024, D + .0024, lt, 0, 0, Hh - lt / 2), body, (.0011, 2))                              # Deckelplatte
    l(cb(L + .0024, .0012, sk, 0, -(D / 2 + .0006), Hh - sk / 2), body, (.0005, 1))                     # Hülse vorn
    for sx in (-1, 1): l(cb(.0012, D + .0012, sk, sx * (L / 2 + .0006), -.0006, Hh - sk / 2), body, (.0005, 1))   # Hülse seitlich
    l(cb(L * .78, .0012, .012, 0, -(D / 2 + .0018), Hh - .021), body, (.0005, 1))                      # Einstecklasche
    l(cb(L - .002, D - .002, .0006, 0, 0, Hh - lt - .0003), 'cardboard')                                 # Deckel innen (Rohkarton)
    l(cb(L * .5, .0006, .0016, 0, D * .18, Hh - lt - .0014), 'cardboard_d')                              # Falzrille innen
    l(cb(L * .72, D * .62, .0008, 0, 0, Hh + .0004), 'paper')                                            # Etikett oben
    l(text(cal, D * .17, '+z', (-L * .06, D * .06, Hh + .0009)), 'mod_print')
    l(text(sub, D * .07, '+z', (-L * .06, -D * .14, Hh + .0009)), 'mod_print')
    l(cb(.016, .005, .0004, L * .25, D * .07, Hh + .001), 'brass')                                       # Patronen-Bild
    l(cb(.006, .005, .0004, L * .25 + .011, D * .07, Hh + .001), 'mod_copper')
    lid = l.make(n + '.lid', r, loc=tuple(piv), off=tuple(-piv), part='lid', axis='x', open=OPEN_BOX)
    rounds_mark(r, (0, 0, zt - sink), nx, ny, px=px, py=py)
    return [lid]

def ammo_can(r, aid, L, D, Hh, band, cal, sub, grid_=None):
    """Munitionsdose (M2A1-Art): hohl mit Pappeinsatz, Deckel (Teil lid) am Scharnier +x (Achse y), Verschlusshebel −x (Teil latch, klappt nach außen)."""
    R = RND[aid]; n = r.name
    b = B(); lh = .034; bh = Hh - lh; bw, bd = L - .008, D - .008; wall = .005 + .0015
    iw, idp = bw - 2 * wall, bd - 2 * wall
    g = grid_; lay = g.get('nz', 1)
    if g.get('lie'): zi = bh - .012 - lay * g['pz']                      # liegend: Lagen übereinander
    else: zi = bh - .011 - R['len']                                       # stehend: Spitzen 11 mm unter dem Rand
    b(cb(L - .024, D - .024, .006, 0, 0, .003), 'mod_can_d', (.002, 1))                   # Bodenfalz
    bm = box(bw, bd, bh - .005, at=(0, 0, .005))
    recess(bm, (0, -1, 0), inset=.03, depth=-.003); recess(bm, (0, 1, 0), inset=.03, depth=-.003)
    bevel(bm, .005, 2); recess(bm, (0, 0, 1), inset=.0015, depth=bh - zi); b(bm, 'mod_can')                   # hohl bis zum Einsatz
    b(frame(bw + .0018, bd + .0072, .0056, .028, bh * .5 - .014), band, (.0008, 1))                         # Schablonen-Farbband
    b(frame(bw - .004, bd - .004, .0045, .004, bh - .002), 'rubber', (.0008, 1))                              # Dichtung
    ib = B()                                                                                                   # Innenleben: Teil inner
    ib(cb(iw - .0006, idp - .0006, .002, 0, 0, zi + .001), 'cardboard', (.0004, 1))                         # Pappeinsatz: Boden
    if not g.get('lie'):                                                                                       # stehend: Pappwanne, Laschen, Trennstreifen
        hd = .03
        ib(frame(iw - .0002, idp - .0002, .0006, bh - zi - .006, zi), 'mod_can_d')                             # Innenwand
        ib(frame(iw - .0016, idp - .0016, .0009, hd, zi + .002), 'cardboard', (.0003, 1))
        for sx in (-1, 1): ib(cb(.0009, idp * .6, .008, sx * (iw / 2 - .0035), 0, zi + .002 + hd + .002), 'cardboard_d', (.0003, 1))   # hochgebogene Laschen
        for j in range(g['ny'] - 1): ib(cb(g['nx'] * g['px'], .0008, hd * .8, 0, (j - (g['ny'] - 2) / 2) * g['py'], zi + .002 + hd * .4), 'cardboard', (.0002, 1))
        ib(cb(.05, .035, .0005, iw / 2 - .035, idp / 2 - .025, zi + .0024), 'paper')                          # Packzettel unter den Patronen
    else:                                                                                                      # Gurt liegt auf Packpapier
        ib(cb(iw * .7, .05, .0005, 0, 0, zi + .0024), 'paper')
        for sy in (-1, 1): ib(cb(iw * .9, .0009, .012, 0, sy * (idp / 2 - .002), zi + .008), 'cardboard', (.0003, 1))
    ib.make(n + '.inner', r, part='inner')
    ex = -L / 2
    b(cyl(.0045, D * .56, at=(ex - .005, -D * .28, bh - .024), axis='Y', seg=10), 'mod_can_d')            # Hebellager am Körper
    for sy in (-1, 1): b(cb(.006, .008, .014, ex - .002, sy * D * .29, bh - .024), 'mod_can_d', (.0015, 1))
    b(cyl(.006, D * .62, at=(L / 2 + .002, -D * .31, bh), axis='Y', seg=10), 'mod_can_d')                  # Scharnierrohr (+x)
    b(cb(.003, D * .62, .026, bw / 2 + .0015, 0, bh - .013), 'mod_can_d', (.001, 1))                      # Scharnierlappen unten
    fy = -(bd / 2 + .003)
    b(text(cal, bh * .17, '-y', (0, fy - .0004, bh * .7)), 'stencil')
    b(text(sub, bh * .075, '-y', (0, fy - .0004, bh * .3)), 'stencil')
    b(text(cal, bh * .17, '+y', (0, -fy + .0004, bh * .7)), 'stencil')
    b.make(n + '.body', r)
    # Deckel: Drehpunkt in der Scharnierachse (+x, oben am Körper)
    piv = Vector((L / 2 + .002, 0, bh)); l = B()
    lid = box(L, D, lh, at=(0, 0, bh)); recess(lid, (0, 0, 1), inset=min(.026, D * .2), depth=.006); recess(lid, (0, 0, -1), inset=.012, depth=.004)
    l(lid, 'mod_can', (.005, 2))
    l(frame(bw - .008, bd - .008, .004, .0025, bh - .0015), 'rubber')                                          # Dichtung im Deckel
    hx = L * .24                                                                          # Tragegriff in der Mulde
    for s in (-1, 1): l(cb(.012, .022, .008, s * hx, 0, Hh - .006 + .002), 'mod_can_d', (.002, 1))
    l(cb(2 * hx - .01, .016, .008, 0, -.006, Hh - .0058), 'case_black', (.0035, 2))
    for s in (-1, 1): l(cyl(.0022, .02, at=(s * hx, -.016, Hh - .0058), axis='Y', seg=8), 'gun_steel')
    l(cb(.003, D * .62, .02, L / 2 + .0015, 0, bh + .011), 'mod_can_d', (.001, 1))                         # Scharnierlappen oben
    l(text(cal, lh * .4, '-y', (0, -(D / 2 + .0004), bh + lh * .45)), 'stencil')
    lido = l.make(n + '.lid', r, loc=tuple(piv), off=tuple(-piv), part='lid', axis='y', open=OPEN_CAN)
    # Verschlusshebel: dreht im Lager am Körper nach außen (−x)
    lp = Vector((ex - .005, 0, bh - .024)); v = B()
    lev = cb(.007, D * .5, .056, ex - .0045, 0, bh + .001); rot(lev, ry=-.06, c=(ex, 0, bh)); v(lev, 'mod_can_d', (.002, 2))
    v(cb(.016, D * .5, .007, ex - .006, 0, bh + .028), 'mod_can_d', (.002, 2))
    lat = v.make(n + '.latch', r, loc=tuple(lp), off=tuple(-lp), part='latch', axis='y', open=OPEN_LATCH)
    if g.get('lie'):   # liegend (Gurt): Achse +x, zwei Spalten, Lagen übereinander
        rounds_mark(r, (-R['len'] / 2, 0, zi + .002 + g['pz'] / 2), g['nx'], g['ny'], lay, px=g['px'], py=g['py'], pz=g['pz'], spin=0, ry=H)
    else:
        rounds_mark(r, (0, 0, zi + .002), g['nx'], g['ny'], px=g['px'], py=g['py'])
    return [lido, lat]

def ammo_shells(r, L, D, Hh):
    """Offene Schrot-Schachtel (Deckel hinten heruntergeklappt), Pappgitter, 6 × 4 Patronen kopfüber (Teil fill)."""
    b = B(); wh = .058; nx, ny, p = 6, 4, .0236; zi = .0085
    bm = box(L, D, wh); recess(bm, (0, 0, 1), inset=.0025, depth=wh - .004); b(bm, 'mod_box_grn', (.0015, 2))
    b(frame(L + .0012, D + .0012, .0026, .018, .021), 'sign_y', (.0006, 1))                       # Farbband (Ring, innen frei)
    b(text('12 GAUGE', .013, '-y', (0, -(D / 2 + .0011), .03)), 'mod_print')
    b(text('12 GA', .012, '+x', (L / 2 + .0011, 0, .03)), 'mod_print')
    b(text('25 SHOTSHELLS  2 3/4"', .0055, '-y', (0, -(D / 2 + .0007), .048)), 'paper')
    lid = cb(L, .0016, .052, 0, D / 2 + .004, wh - .028); rot(lid, rx=-.06, c=(0, D / 2, wh)); b(lid, 'mod_box_grn', (.0006, 1))   # Deckel hinten heruntergeklappt
    b(cb(L, .0015, .004, 0, D / 2 + .002, wh - .001), 'mod_box_grn')
    for sx in (-1, 1):   # Staublaschen seitlich ausgeklappt
        fl = cb(.0015, D * .8, .02, sx * (L / 2 + .0008), 0, wh + .009); rot(fl, ry=sx * .5, c=(sx * L / 2, 0, wh)); b(fl, 'mod_box_grn', (.0005, 1))
    iw, idp = L - .005, D - .005
    b(cb(iw - .0004, idp - .0004, zi - .004, 0, 0, (zi + .004) / 2), 'cardboard', (.0005, 1))     # Pappboden
    gh = .036
    for i in range(1, nx): b(cb(.0008, ny * p, gh, (i - nx / 2) * p, 0, zi + gh / 2), 'cardboard', (.0002, 1))   # Pappgitter
    for j in range(1, ny): b(cb(nx * p, .0008, gh, 0, (j - ny / 2) * p, zi + gh / 2), 'cardboard', (.0002, 1))
    b(frame(nx * p + .002, ny * p + .002, .0008, gh, zi), 'cardboard', (.0002, 1))
    holes(b, nx, ny, p, p, zi, .0085)
    b.make(r.name + '.body', r)
    mk = rounds_mark(r, (0, 0, zi + RND['a12']['len']), nx, ny, px=p, py=p, rx=math.pi)   # kopfüber: Boden (Ursprung) oben
    fill_part(r, 'a12', mk); return []

def ammo_40(r, L, D, Hh):
    """Offene 40-mm-Kiste: Schaumeinlage mit sechs Aufnahmen (3 × 2), Granaten stehen darin (Teil fill)."""
    b = B(); nx, ny, px, py = 3, 2, .1, .1; zf = .085
    bm = box(L, D, Hh); recess(bm, (0, 0, 1), inset=.012, depth=Hh - .014); b(bm, 'case_od_l', (.006, 2))
    b(cb(L + .002, D + .002, .022, 0, 0, .06), 'sign_y', (.0008, 1))
    b(text('40MM HE', .015, '-y', (0, -(D / 2 + .0012), .06)), 'hazard_k')
    b(text('CTG 40MM  M433  HEDP  6 RDS', .0075, '-y', (0, -(D / 2 + .0005), .105)), 'stencil')
    b(text('40MM', .014, '+x', (L / 2 + .0012, 0, .06)), 'hazard_k')
    b(cb(L - .024, D - .024, zf - .014, 0, 0, (zf + .014) / 2), 'mod_foam', (.002, 1))          # Schaumblock bis zur Oberkante
    holes(b, nx, ny, px, py, zf, .0215)
    for i in range(nx):                                                                           # Fingermulden zwischen den Aufnahmen
        for j in range(ny): b(cyl(.007, .0004, at=((i - (nx - 1) / 2) * px + .036, (j - (ny - 1) / 2) * py, zf), seg=8), 'mod_hole')
    for sx in (-1, 1):
        for sy in (-1, 1):   # Eckwinkel
            b(cb(.03, .0025, .1, sx * (L / 2 - .015), sy * (D / 2 + .0012), .07), 'latch', (.0008, 1))
            b(cb(.0025, .03, .1, sx * (L / 2 + .0012), sy * (D / 2 - .015), .07), 'latch', (.0008, 1))
        b(torus(.026, .005, at=(sx * (L / 2 + .007), 0, .085), seg=12, seg2=5, axis='X'), 'mod_rope')   # Seilgriff
        for sy in (-1, 1): b(cyl(.008, .008, at=(sx * (L / 2 - .001), sy * .026, .108), axis='X', seg=8), 'mod_rope')
    b.make(r.name + '.body', r)
    mk = rounds_mark(r, (0, 0, .039), nx, ny, px=px, py=py)
    fill_part(r, 'a40', mk); return []

# ================================================================ Bausätze
def kit_box(r, L, D=.32, Hh=.16):
    b = B()
    b(cb(L, D, Hh, 0, 0, Hh / 2), 'cardboard', (.004, 2))
    b(cb(L - .006, .003, .0016, 0, 0, Hh - .0002), 'cardboard_d')                         # Fuge der Deckellaschen
    for sy in (-1, 1): b(cb(L - .006, .0025, .0016, 0, sy * (D / 2 - .004), Hh - .0002), 'cardboard_d')   # Laschenkanten
    b(cb(L + .002, .05, .0012, 0, 0, Hh + .0006), 'mod_tape')                              # Klebeband
    for sx in (-1, 1): b(cb(.0012, .05, .07, sx * (L / 2 + .0006), 0, Hh - .035), 'mod_tape')
    b(cb(.22, .13, .0008, 0, 0, Hh + .0016), 'paper')                                        # Etikettenfläche (m_label)
    for k in range(14):   # Strichcode am Etikettrand
        b(cb(.0012 + .0012 * (k % 3 == 0), .022, .0003, .075 + k * .0026, -.042, Hh + .0021), 'mod_print')
    b(cb(.2, .0015, .0003, 0, .055, Hh + .0021), 'mod_print')
    b(text('C&C PARTS KIT', .045, '-y', (-L * .12, -(D / 2 + .0007), Hh * .58)), 'mod_print')
    b(text('KEEP DRY  •  HANDLE WITH CARE  •  ASSEMBLY REQUIRED', .013, '-y', (-L * .12, -(D / 2 + .0007), Hh * .3)), 'mod_print')
    for s in (-1, 1):   # Pfeile „oben“
        ax = L / 2 - .06
        b(flat_arrow((s * ax, -(D / 2 + .0007), Hh * .5)), 'mod_print')
    for sx in (-1, 1): b(cb(.0012, .1, .026, sx * (L / 2 + .0004), 0, Hh * .62), 'rubber', (.0004, 1))   # Grifflöcher
    b(text('THIS SIDE UP', .012, '+y', (0, D / 2 + .0007, Hh * .5)), 'mod_print')
    return b.make(r.name + '.body', r)

def flat_arrow(at):
    pts = [(-.006, 0), (.006, 0), (.006, .022), (.014, .022), (0, .038), (-.014, .022), (-.006, .022)]
    bm = prism(pts, .0006); return move(bm, (at[0], at[1] - .0006, at[2] - .019))

# ================================================================ Teilesatz-Tablett (Leon 02.12.2026: statt Karton/loser Teile)
# Flaches Spritzguss-Tablett mit Schaumeinlage und Klappdeckel (Teil lid, Drehpunkt hinten oben, Achse x).
# Die Waffenteile setzt das Spiel selbst auf die Schaumfläche (m_bed); das Etikett mit Waffenbild klebt es auf m_label (Deckel oben).
def kit_tray(r, L, D, hb=.072, hl=.032):
    n = r.name; w = .011; piv = Vector((0, D / 2 + .004, hb)); fy = -D / 2
    b = B(); iw, idp = L - 2 * w - .012, D - 2 * w - .012
    sh = box(L - .012, D - .012, hb - .006, at=(0, 0, .006)); recess(sh, (0, 0, 1), inset=w, depth=hb - .02); b(sh, 'tray_shell', (.006, 2))
    b(frame(L, D, .008, .016, .004), 'tray_shell_d', (.004, 2))                                   # Fußrand
    b(frame(L - .006, D - .006, .007, .012, hb - .012), 'tray_shell', (.004, 2))                  # Oberrand (Dichtfläche)
    for sx in (-1, 1):                                                                             # Stapelfüße
        for sy in (-1, 1): b(cb(.05, .03, .006, sx * (L / 2 - .05), sy * (D / 2 - .04), .003), 'rubber', (.002, 1))
    for sx in (-1, 1):                                                                             # Eck-Kantenschutz (orange)
        for sy in (-1, 1):
            b(cb(.03, .03, hb - .01, sx * (L / 2 - .013), sy * (D / 2 - .013), (hb - .01) / 2 + .004), 'tray_rim', (.008, 2))
    nr = max(4, int(L / .07))                                                                      # Längsrippen außen (vorn/hinten)
    for i in range(nr):
        x = -L / 2 + .06 + i * (L - .12) / (nr - 1)
        for sy in (-1, 1): b(cb(.008, .006, hb - .03, x, sy * (D / 2 - .004), (hb - .03) / 2 + .012), 'tray_shell_d', (.0025, 1))
    for sx in (-1, 1):                                                                             # Griffmulden an den Stirnseiten
        gm = cb(.012, .13, .028, sx * (L / 2 - .001), 0, hb * .52); b(gm, 'tray_rim', (.004, 2))
        b(cb(.004, .1, .012, sx * (L / 2 + .0035), 0, hb * .52), 'tray_shell_d', (.0015, 1))
    for x in (-L * .3, L * .3):                                                                    # Schnappverschlüsse vorn (Körper)
        b(cb(.05, .006, .03, x, fy - .001, hb - .02), 'latch', (.002, 2))
        b(cb(.044, .009, .036, x, fy - .006, hb - .014), 'tray_rim', (.0025, 2))
        b(cb(.03, .011, .005, x, fy - .009, hb - .033), 'latch', (.0015, 1))
    b(cb(.14, .003, .034, 0, fy - .0005, hb * .5), 'paper', (.001, 1))                             # Lieferschein-Tasche vorn
    for k in range(16): b(cb(.0012 + .0012 * (k % 3 == 0), .0004, .014, -.05 + k * .0034, fy - .0021, hb * .5 - .004), 'mod_print')
    b(text('C&C PARTS', .016, '-y', (0, fy - .0022, hb * .5 + .01)), 'mod_print')
    for sx in (-1, 1):                                                                             # Scharniere hinten (Körper)
        b(cyl(.0065, .04, at=(sx * L * .32 - .02, piv.y, hb), axis='X', seg=10), 'latch')
    # Schaumeinlage: Platte mit Schnittfugen-Raster (Teile liegen darauf)
    fz = hb - .022
    b(cb(iw, idp, .03, 0, 0, fz - .015), 'tray_foam', (.003, 1))
    nx, ny = max(3, int(iw / .14)), 2
    for i in range(1, nx): b(cb(.004, idp - .02, .0008, -iw / 2 + i * iw / nx, 0, fz + .0004), 'tray_foam_cut')
    b(cb(iw - .02, .004, .0008, 0, 0, fz + .0004), 'tray_foam_cut')
    for sx in (-1, 1):                                                                             # Fingerausschnitte im Schaum
        for sy in (-1, 1): b(cyl(.018, .0009, at=(sx * (iw / 2 - .03), sy * (idp / 2 - .03), fz), seg=12), 'tray_foam_cut')
    b.make(n + '.body', r)
    # Deckel: flach, Kreuzrippen, vertieftes Etikettfeld (m_label), Stapelmulden
    l = B()
    ld = box(L - .012, D - .012, hl, at=(0, 0, hb)); recess(ld, (0, 0, -1), inset=w, depth=hl - .01); l(ld, 'tray_shell', (.006, 2))
    l(frame(L - .006, D - .006, .007, .01, hb), 'tray_shell_d', (.003, 1))
    for sx in (-1, 1):
        for sy in (-1, 1): l(cb(.03, .03, hl, sx * (L / 2 - .013), sy * (D / 2 - .013), hb + hl / 2), 'tray_rim', (.008, 2))
    top = hb + hl
    for sx in (-1, 1):                                                                             # Rippen längs/quer (um das Etikettfeld)
        l(cb(.006, D - .07, .004, sx * (L / 2 - .07), 0, top + .002), 'tray_shell_d', (.002, 1))
        l(cb((L - .3) / 2 - .02, .006, .004, sx * (L / 4 + .065), 0, top + .002), 'tray_shell_d', (.002, 1))
    for sy in (-1, 1): l(cb(L - .14, .006, .004, 0, sy * (D / 2 - .04), top + .002), 'tray_shell_d', (.002, 1))
    l(cb(.25, .15, .0012, 0, 0, top + .0006), 'tray_shell_d')                                    # Etikettfeld (leicht vertieft wirkend)
    for x in (-L * .3, L * .3): l(cb(.04, .008, .014, x, fy - .002, hb + .005), 'latch', (.002, 1))   # Verschlusshaken
    for sx in (-1, 1):
        for dx in (-.027, .027): l(cyl(.0065, .022, at=(sx * L * .32 - .02 + dx, piv.y, hb), axis='X', seg=10), 'latch')
    l(text('C&C', .022, '+z', (-L / 2 + .07, D / 2 - .06, top + .0012)), 'tray_rim')
    lido = l.make(n + '.lid', r, loc=tuple(piv), off=tuple(-piv), part='lid', axis='x', open=OPEN)
    col(n + '.col_0', r, L, D, hb, (0, 0, hb / 2))
    col(n + '.lid.col_0', lido, L, D, hl, (0, 0, hl / 2), off=tuple(Vector((0, 0, hb)) - piv))
    mark('m_bed', (0, 0, fz + .0012), r, w=round(iw - .02, 3), d=round(idp - .02, 3))
    mark('m_label', (0, 0, top + .0014), r, w=.24, d=.14)
    return lido

# ================================================================ Auftragskiste (wichtigstes Objekt)
CC = dict(bw=1.22, bd=.72, hb=.52, hl=.10, wall=.04, floor=.05)

def case_contract(r):
    bw, bd, hb, hl, wall, fl = CC['bw'], CC['bd'], CC['hb'], CC['hl'], CC['wall'], CC['floor']
    piv = Vector((0, bd / 2 + .025, hb))
    b = B(); m = 'case_od'
    sh = box(bw, bd, hb); recess(sh, (0, 0, 1), inset=wall, depth=hb - fl); b(sh, m, (.014, 2))   # Schale (hohl)
    b(frame(bw + .03, bd + .03, .045, .07, 0), m, (.014, 2))                                   # Sockelband
    b(frame(bw + .03, bd + .03, .045, .055, hb - .055), m, (.012, 2))                         # Randband (Trennfuge)
    cx, cy = (bw + .08) / 2 - .0425, (bd + .08) / 2 - .0425
    for sx in (-1, 1):
        for sy in (-1, 1):
            b(cb(.085, .085, hb - .004, sx * cx, sy * cy, (hb - .004) / 2), m, (.02, 2))       # Eckpolster
            b(cb(.05, .05, .01, sx * (cx - .005), sy * (cy - .005), .005), 'rubber', (.004, 1))   # Füße
    for x in (-.44, -.2, .2, .44):
        for sy in (-1, 1): b(cb(.04, .03, .39, x, sy * (bd / 2 + .01), .07 + .195), m, (.01, 2))   # Rippen vorn/hinten
    for y in (-.17, .17):
        for sx in (-1, 1): b(cb(.03, .04, .39, sx * (bw / 2 + .01), y, .07 + .195), m, (.01, 2))  # Rippen an den Enden
    fy = -bd / 2
    b(cb(.30, .006, .16, 0, fy - .003, .27), 'case_od_l', (.004, 2))                          # Etikettenfeld
    for x in (-.32, .32):   # Klappverschlüsse (Körper-Teil)
        b(cb(.08, .008, .075, x, fy - .004, .435), 'latch', (.003, 2))
        lev = cb(.066, .009, .085, x, fy - .012, .455); b(lev, 'latch', (.003, 2))
        b(cb(.05, .016, .008, x, fy - .018, .413), 'latch', (.003, 1))                       # Zuglasche
        b(cyl(.0055, .074, at=(x - .037, fy - .009, .413), axis='X', seg=10), 'latch')
        for dx in (-.026, .026): b(cyl(.0026, .04, at=(x + dx, fy - .018, .49), seg=8), 'latch')   # Bügel
        b(cyl(.0028, .058, at=(x - .029, fy - .018, .51), axis='X', seg=8), 'latch')
        for dx in (-.03, .03):
            for dz in (.405, .468): b(screw((x + dx, fy - .008, dz), '-y', r=.004, h=.0015), 'gun_metal')
        b(torus(.011, .0035, at=(x + math.copysign(.06, x), fy - .006, .455), seg=10, seg2=5, axis='X'), 'latch')   # Vorhängeschloss-Öse
    b(lathe([(0, 0), (0, .02), (.004, .02), (.006, .016), (.014, .016), (.016, .01), (.016, 0)], 14, '-Y', at=(.52, fy, .40)), 'case_black')   # Druckausgleichsventil
    b(text('PRESS', .008, '-y', (.52, fy - .0165, .40)), 'paint_w')
    for sx in (-1, 1):   # Klappgriffe an den Enden
        ex = sx * bw / 2
        for y in (-.11, .11): b(cb(.03, .035, .045, ex + sx * .014, y, .41), 'case_black', (.006, 2))
        for y in (-.115, .115): b(cb(.012, .012, .09, ex + sx * .027, y, .36), 'case_black', (.004, 1))
        b(cyl(.015, .25, at=(ex + sx * .027, -.125, .315), axis='Y', seg=12), 'rubber', (.003, 1))
        for k in range(4): b(torus(.0152, .002, at=(ex + sx * .027, -.075 + k * .05, .315), seg=8, seg2=4, axis='Y'), 'rubber')
    for x in (-.32, 0, .32):   # Scharniere (Körper-Teil)
        b(cyl(.013, .05, at=(x - .025, piv.y, hb), axis='X', seg=12), 'latch', (.002, 1))
        b(cb(.05, .006, .055, x, bd / 2 + .003, hb - .03), 'latch', (.002, 1))
        for dz in (-.045, -.02): b(screw((x, bd / 2 + .006, hb + dz), '+y', r=.0035), 'gun_metal')
    b(cb(bw - 2 * wall - .01, bd - 2 * wall - .01, .012, 0, 0, fl + .006), 'mod_foam', (.003, 1))   # Schaumboden
    b(text('GROSS 38 KG', .02, '-y', (0, fy - .0005, .11)), 'stencil')
    body = b.make('case_contract.body', r)

    # ---------- Deckel (eigenes Teil, Ursprung = Scharnierlinie hinten oben)
    l = B(); z0 = hb
    lid = box(bw, bd, hl, at=(0, 0, z0)); recess(lid, (0, 0, -1), inset=wall, depth=hl - .04); recess(lid, (0, 0, 1), inset=.1, depth=.012)
    l(lid, m, (.014, 2))
    l(frame(bw + .03, bd + .03, .045, .05, z0), m, (.012, 2))
    for sx in (-1, 1):
        for sy in (-1, 1):
            l(cb(.085, .085, hl, sx * cx, sy * cy, z0 + hl / 2), m, (.02, 2))
            l(cb(.13, .11, .006, sx * (bw / 2 - .1), sy * (bd / 2 - .09), z0 + hl - .009), m, (.004, 1))   # Stapelnasen (in der Mulde)
    for x in (-.44, -.2, .2, .44):
        for sy in (-1, 1): l(cb(.04, .03, .065, x, sy * (bd / 2 + .01), z0 + .0375), m, (.01, 2))
    for y in (-.17, .17):
        for sx in (-1, 1): l(cb(.03, .04, .065, sx * (bw / 2 + .01), y, z0 + .0375), m, (.01, 2))
    for x in (-.4, .4): l(cb(.04, bd - .22, .012, x, 0, z0 + hl - .006), m, (.006, 2))   # Deckelrippen in der Mulde
    for x in (-.32, .32):   # Schließbleche
        l(cb(.064, .014, .03, x, fy - .006, z0 + .006), 'latch', (.003, 2))
        l(cb(.05, .008, .012, x, fy - .015, z0 + .0), 'latch', (.002, 1))
    for x in (-.32, 0, .32):   # Scharnier-Teil am Deckel
        for dx in (-.04, .04): l(cyl(.013, .03, at=(x + dx - .015, piv.y, hb), axis='X', seg=12), 'latch', (.002, 1))
        l(cb(.11, .006, .045, x, bd / 2 + .003, hb + .025), 'latch', (.002, 1))
        l(cyl(.006, .112, at=(x - .056, piv.y, hb), axis='X', seg=8), 'gun_steel')
    l(cb(bw - 2 * wall - .01, bd - 2 * wall - .01, .012, 0, 0, z0 + hl - .04 - .006), 'mod_foam', (.003, 1))
    l(eggfoam(bw - 2 * wall - .03, bd - 2 * wall - .03, 13, 7, z0 + hl - .052, .024), 'mod_foam')   # Noppenschaum
    l(text('CRATE & CALIBER', .05, '+z', (0, -.12, z0 + hl - .0118)), 'stencil')
    l(text('CONTRACT FREIGHT  •  THIS SIDE UP', .02, '+z', (0, .13, z0 + hl - .0118)), 'stencil')
    lido = l.make('case_contract.lid', r, loc=tuple(piv), off=tuple(-piv), part='lid', axis='x', open=OPEN)
    # ---------- Marken + Kollision
    mark('m_inside', (0, 0, fl + .012), r)
    mark('m_label', (0, fy - .006, .27), r)
    col('case_contract.col_0', r, bw, bd, fl + .012, (0, 0, (fl + .012) / 2))
    col('case_contract.col_1', r, bw + .03, wall + .015, hb, (0, -(bd / 2 - wall / 2) - .0075, hb / 2))
    col('case_contract.col_2', r, bw + .03, wall + .015, hb, (0, (bd / 2 - wall / 2) + .0075, hb / 2))
    col('case_contract.col_3', r, wall + .015, bd - 2 * wall, hb, (-(bw / 2 - wall / 2) - .0075, 0, hb / 2))
    col('case_contract.col_4', r, wall + .015, bd - 2 * wall, hb, ((bw / 2 - wall / 2) + .0075, 0, hb / 2))
    col('case_contract.lid.col_0', lido, bw + .03, bd + .03, hl, (0, 0, hl / 2), off=tuple(Vector((0, 0, hb)) - piv))
    return [body, lido]

# ================================================================ Deko: Hartschalenkoffer, Holzkiste, Wertsachen
def hardcase(r, L, D, hb, hl, m, nl, kind):
    n = r.name; w = .012; piv = Vector((0, D / 2 + .004, hb))
    b = B(); iw, idp = L - .02 - 2 * w, D - .02 - 2 * w
    sh = box(L - .02, D - .02, hb); recess(sh, (0, 0, 1), inset=w, depth=hb - .015); b(sh, m, (.007, 2))
    b(frame(L, D, .016, .018, 0), m, (.006, 2)); b(frame(L, D, .016, .016, hb - .016), m, (.005, 2))
    for sx in (-1, 1):
        for sy in (-1, 1): b(cb(.04, .04, hb - .003, sx * (L / 2 - .02), sy * (D / 2 - .02), (hb - .003) / 2), m, (.01, 2))
    b(cb(iw - .002, idp - .002, .03, 0, 0, .03), 'mod_foam', (.002, 1))
    if kind == 'pistol':
        sil = [(-.1, .04), (.1, .04), (.1, .008), (-.015, .008), (-.025, -.065), (-.07, -.065), (-.06, -.004), (-.1, .004)]
        b(flat(sil, .045), 'rubber'); b(flat([(.03, -.03), (.05, -.03), (.05, -.08), (.03, -.08)], .045), 'rubber')
    else:
        sil = [(-.47, .02), (-.2, .04), (-.04, .04), (.0, .03), (.44, .03), (.44, .015), (.06, .012), (.035, -.03), (-.01, -.07),
               (-.045, -.07), (-.04, -.02), (-.2, -.018), (-.47, -.075)]
        b(flat(sil, .045), 'rubber'); b(flat([(.09, -.03), (.13, -.03), (.13, -.11), (.09, -.11)], .045), 'rubber')
    xs = [-L * .38, -L * .17, L * .17, L * .38] if nl > 2 else [-L * .27, L * .27]
    fy = -D / 2
    for x in xs:   # Verschlüsse (Körper)
        b(cb(.045, .006, .035, x, fy - .002, hb - .022), 'latch', (.002, 2))
        b(cb(.04, .009, .042, x, fy - .007, hb - .014), 'latch', (.0025, 2))
        b(cb(.03, .012, .006, x, fy - .01, hb - .037), 'latch', (.002, 1))
    hx = [0] if L < .6 else [0]
    for x in hx:   # Tragegriff vorn
        for s in (-1, 1): b(cb(.025, .022, .03, x + s * .07, fy - .008, hb - .02), 'case_black', (.004, 2))
        b(cb(.13, .022, .02, x, fy - .03, hb - .045), 'case_black', (.007, 2))
    hxs = [-L * .3, L * .3] if L > .6 else [-.1, .1]
    for x in hxs:   # Scharniere (Körper)
        b(cyl(.007, .03, at=(x - .015, piv.y, hb), axis='X', seg=10), 'latch')
    body = b.make(n + '.body', r)
    l = B()
    ld = box(L - .02, D - .02, hl, at=(0, 0, hb)); recess(ld, (0, 0, -1), inset=w, depth=hl - .012); recess(ld, (0, 0, 1), inset=.035, depth=.004)
    l(ld, m, (.007, 2)); l(frame(L, D, .016, .016, hb), m, (.005, 2))
    for sx in (-1, 1):
        for sy in (-1, 1): l(cb(.04, .04, hl, sx * (L / 2 - .02), sy * (D / 2 - .02), hb + hl / 2), m, (.01, 2))
    for x in xs: l(cb(.035, .01, .016, x, fy - .004, hb + .006), 'latch', (.002, 1))
    for x in hxs:
        for dx in (-.025, .025): l(cyl(.007, .02, at=(x + dx - .01, piv.y, hb), axis='X', seg=10), 'latch')
    l(eggfoam(iw - .01, idp - .01, max(4, int(iw / .06)), max(3, int(idp / .06)), hb + hl - .012, .012), 'mod_foam')
    l(cb(.08, .035, .0015, 0, 0, hb + hl - .0035), 'latch', (.0006, 1))                     # Namensschild
    l(text('C&C', .02, '+z', (0, 0, hb + hl - .0019)), 'case_black')
    lido = l.make(n + '.lid', r, loc=tuple(piv), off=tuple(-piv), part='lid', axis='x', open=OPEN)
    col(n + '.col_0', r, L, D, hb, (0, 0, hb / 2))
    col(n + '.lid.col_0', lido, L, D, hl, (0, 0, hl / 2), off=tuple(Vector((0, 0, hb)) - piv))
    return [body, lido]

def crate_wood(r, L=.9, D=.5, hb=.395):
    n = r.name; piv = Vector((0, D / 2 + .012, hb)); b = B(); t = .02
    for y in (-.17, .17): b(cb(L - .04, .07, .03, 0, y, .015), 'wood_d', (.005, 2))          # Kufen
    b(cb(L, D, .02, 0, 0, .04), 'wood', (.004, 2))                                             # Boden
    ph = (hb - .05 - .008) / 3
    for k in range(3):   # Bretter
        zc = .05 + ph / 2 + k * (ph + .004)
        for sy in (-1, 1): b(cb(L, t, ph, 0, sy * (D / 2 - t / 2), zc), 'wood', (.004, 2))
        for sx in (-1, 1): b(cb(t, D - 2 * t, ph, sx * (L / 2 - t / 2), 0, zc), 'wood', (.004, 2))
    for sy in (-1, 1):   # Rahmenleisten vorn/hinten
        yy = sy * (D / 2 + .01)
        for sx in (-1, 1): b(cb(.07, .02, hb - .03, sx * (L / 2 - .035), yy, .03 + (hb - .03) / 2), 'wood_d', (.004, 2))
        b(cb(L - .14, .02, .06, 0, yy, hb - .03), 'wood_d', (.004, 2))
        b(cb(L - .14, .02, .05, 0, yy, .055), 'wood_d', (.004, 2))
    for sx in (-1, 1):   # Leisten an den Enden + Seilgriffe
        xx = sx * (L / 2 + .01)
        for sy in (-1, 1): b(cb(.02, .06, hb - .03, xx, sy * (D / 2 - .03), .03 + (hb - .03) / 2), 'wood_d', (.004, 2))
        b(torus(.05, .008, at=(xx + sx * .012, 0, .27), seg=14, seg2=5, axis='X'), 'mod_rope')
        for sy in (-1, 1): b(cyl(.014, .012, at=(xx - .006, sy * .05, .3), axis='X', seg=8), 'mod_rope')
    nails = []
    for sy in (-1, 1):
        yy = sy * (D / 2 + .02)
        for sx in (-1, 1):
            for z in (.09, .2, .32): nails.append(((sx * (L / 2 - .035), yy, z), '-y' if sy < 0 else '+y'))
    for at, f in nails: b(screw(at, f, r=.0035, h=.001, slot=False), 'gun_metal')
    fy = -(D / 2 + .0002)
    b(text('CRATE & CALIBER', .045, '-y', (0, fy - .0003, .23)), 'hazard_k')
    b(text('GENERAL STORES  •  LOT 26-11  •  FRAGILE', .016, '-y', (0, fy - .0003, .17)), 'hazard_k')
    b(text('C&C', .05, '-x', (-(L / 2 + .0002), 0, .14)), 'hazard_k')
    b(cb(.05, .006, .05, 0, -(D / 2 + .023), hb - .03), 'latch', (.002, 1))                # Überfalle (Krampe)
    b(torus(.012, .003, at=(0, -(D / 2 + .028), hb - .045), seg=10, seg2=4, axis='Z'), 'latch')
    for x in (-.28, .28):
        b(cb(.06, .004, .05, x, D / 2 + .022, hb - .03), 'latch', (.001, 1))
        b(cyl(.007, .06, at=(x - .03, piv.y, hb), axis='X', seg=10), 'latch')
    body = b.make(n + '.body', r)
    l = B(); lt = .022; pw = (D - .012) / 4
    for k in range(4): l(cb(L, pw, lt, 0, -D / 2 + pw / 2 + k * (pw + .004), hb + lt / 2), 'wood', (.004, 2))
    for x in (-(L / 2 - .06), 0, L / 2 - .06): l(cb(.07, D, .02, x, 0, hb + lt + .01), 'wood_d', (.004, 2))
    for x in (-(L / 2 - .06), L / 2 - .06):
        for y in (-.18, -.06, .06, .18): l(screw((x, y, hb + lt + .02), '+z', r=.0035, h=.001, slot=False), 'gun_metal')
    l(cb(.03, .03, .05, 0, -(D / 2 + .013), hb - .01), 'latch', (.002, 1))                # Überfalle am Deckel
    for x in (-.28, .28):
        l(cb(.06, .16, .003, x, D / 2 - .07, hb + lt + .0015), 'latch', (.001, 1))
        l(cyl(.0072, .03, at=(x - .045, piv.y, hb), axis='X', seg=10), 'latch')
    l(text('C&C', .07, '+z', (L * .25, -.11, hb + lt + .0004)), 'hazard_k')
    lido = l.make(n + '.lid', r, loc=tuple(piv), off=tuple(-piv), part='lid', axis='x', open=OPEN)
    mark('m_label', (0, -(D / 2 + .02), .23), r)
    col(n + '.col_0', r, L + .04, D + .04, hb, (0, 0, hb / 2))
    col(n + '.lid.col_0', lido, L, D, .042, (0, 0, .021), off=tuple(Vector((0, 0, hb)) - piv))
    return [body, lido]

def cash_stack(r):
    b = B(); Lb, Db, hb = .156, .067, .0112
    for k, (rz, dx, dy) in enumerate(((0, 0, 0), (.05, .004, -.002), (-.035, -.003, .002))):
        z = k * hb; parts = []
        parts.append((cb(Lb, Db, hb * .5, 0, 0, z + hb * .25), 'cash', (.0012, 2)))
        parts.append((cb(Lb - .0015, Db - .001, hb * .5, .0008, .0004, z + hb * .75), 'cash', (.0012, 2)))
        parts.append((cb(.032, Db + .0012, hb + .0006, 0, 0, z + hb / 2), 'cash_band', (.0005, 1)))
        parts.append((text('$10,000', .0055, '+z', (0, 0, z + hb + .0007)), 'mod_print', None))
        e = cyl(.012, .0003, at=(-.048, 0, z + hb), seg=14); bmesh.ops.scale(e, vec=(1, 1.25, 1), verts=e.verts); move(e, (0, 0, 0))
        parts.append((e, 'mod_cash_d', None))
        parts.append((cyl(.009, .0004, at=(.05, 0, z + hb), seg=12), 'mod_cash_d', None))
        parts.append((text('100', .007, '+z', (-.07, -.022, z + hb + .0004)), 'mod_cash_d', None))
        parts.append((text('100', .007, '+z', (.068, .022, z + hb + .0004)), 'mod_cash_d', None))
        for bm, mat, bev in parts:
            rot(bm, rz=rz); move(bm, (dx, dy, 0)); b(bm, mat, bev)
    return b.make('cash_stack.body', r)

def gold_bar(r):
    b = B(); bm = box(.25, .08, .044)
    for v in bm.verts:
        if v.co.z > .02: v.co.x *= .9; v.co.y *= .76
    recess(bm, (0, 0, 1), inset=.012, depth=.0022)
    b(bm, 'gold', (.004, 2))
    b(text('999.9', .018, '+z', (-.03, .002, .044 - .0022 + .0004)), 'mod_gold_d')
    b(text('FINE GOLD', .0085, '+z', (.05, .008, .044 - .0022 + .0004)), 'mod_gold_d')
    b(text('C&C 0426', .0075, '+z', (.05, -.008, .044 - .0022 + .0004)), 'mod_gold_d')
    return b.make('gold_bar.body', r)

# ================================================================ Eigenes AO-Backen (Boden unter dem ganzen Asset, nicht je Teil)
def bake_asset(r, dist, strength=.55, samples=24):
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

# ================================================================ Aufbau
clear_scene()
MOD_SLOTS = dict(rmr='optic', reddot='optic', holo='optic', scope4='optic', scope8='optic', scope12='optic', supp_p='muzzle', supp_s='muzzle', supp_r='muzzle',
                 comp_p='muzzle', comp='muzzle', brake='muzzle', vgrip='under', agrip='under', bipod='under', light_p='side', laser_p='side', combo_p='side',
                 laser='side', light='side', extmag_p='mag', extmag_p_long='mag', extmag='mag', drum='mag')   # extmag_p_long: Variante (Marke m_mag var=long, Viper)
BUILD_MOD = {
    'rmr': m_rmr, 'reddot': m_reddot, 'holo': m_holo,
    'scope4': lambda r: scope(r, 'mod_scope4', .26, .015, .02, .019, (-.04, .045)),
    'scope8': lambda r: scope(r, 'mod_scope8', .31, .015, .026, .02, (-.055, .05), side=True, cap=True),
    'scope12': lambda r: scope(r, 'mod_scope12', .38, .017, .031, .021, (-.07, .055), sun=.035, side=True, cap=True),
    'supp_p': m_supp_p,
    'supp_s': lambda r: m_supp(r, 'mod_supp_s', .0165, .165, .0062, .012, 'gun_black', 'gun_black'),   # MP-Schalldämpfer (bis 03.12.2026 supp_p)
    'supp_r': lambda r: m_supp(r, 'mod_supp_r', .0215, .205, .0078, .016, 'gun_tan', 'gun_black', hexr=.0205),
    'comp_p': m_comp_p, 'comp': m_comp, 'brake': m_brake, 'vgrip': m_vgrip, 'agrip': m_agrip, 'bipod': m_bipod,
    'light_p': m_light_p, 'laser_p': m_laser_p, 'combo_p': m_combo_p, 'laser': m_laser, 'light': m_light,
    'extmag_p': m_extmag_p, 'extmag_p_long': lambda r: m_extmag_p(r, 'mod_extmag_p_long', long=True), 'extmag': m_extmag, 'drum': m_drum,
}
AMMO = {   # L, H, D aus crate/js/data.js
    'a9': (.13, .07, .09), 'a45': (.13, .07, .09), 'a357': (.12, .07, .08), 'a556': (.28, .18, .12),
    'a762': (.28, .18, .12), 'a12': (.15, .08, .1), 'a50': (.3, .2, .15), 'a40': (.34, .14, .22),
}
ROOTS, LAYOUT, LIDS = [], {}, []

def place(r, x, y): LAYOUT[r.name] = (x, y)

for i, (mid, fn) in enumerate(BUILD_MOD.items()):
    r = root('mod_' + mid, kind='mod', slot=MOD_SLOTS[mid]); fn(r); ROOTS.append(r)
    row = 7 if mid.endswith(('_p', '_p_long')) else {'optic': 0, 'muzzle': 1, 'under': 1, 'side': 2, 'mag': 2}[MOD_SLOTS[mid]]   # Pistolen-Aufsätze: eigene Reihe
    place(r, None, row)
for aid, (L, Hh, D) in AMMO.items():
    r = root('ammo_' + aid, kind='ammo'); ROOTS.append(r)
    if aid == 'a9': LIDS.extend(ammo_box(r, aid, L, D, Hh, 'paper', 'mod_box_blue', '9MM', '9MM LUGER  115 GR FMJ', px=.0116, py=.0145))
    elif aid == 'a45': LIDS.extend(ammo_box(r, aid, L, D, Hh, 'cardboard', 'mod_box_red', '.45 ACP', '.45 AUTO  230 GR FMJ', px=.0121, py=.015))
    elif aid == 'a357': LIDS.extend(ammo_box(r, aid, L, D, Hh, 'mod_box_dark', 'sign_y', '.357', '.357 MAG  158 GR JHP', band_txt='mod_print', px=.011, py=.013))
    elif aid == 'a556': LIDS.extend(ammo_can(r, aid, L, D, Hh, 'sign_y', '5.56MM', 'CTG 5.56MM BALL M855  LOT 26-11', dict(nx=20, ny=6, px=.0125, py=.0155)))
    elif aid == 'a762': LIDS.extend(ammo_can(r, aid, L, D, Hh, 'sign_red', '7.62MM', 'CTG 7.62MM BALL M80  LOT 26-07', dict(nx=20, ny=5, px=.0125, py=.018)))
    elif aid == 'a50': LIDS.extend(ammo_can(r, aid, L, D, Hh, 'gun_orange', '.50 CAL', 'CTG CAL .50 M33 BALL  LINKED', dict(nx=2, ny=5, nz=2, px=.139, py=.025, pz=.021, lie=1)))
    elif aid == 'a12': ammo_shells(r, L, D, Hh)
    elif aid == 'a40': ammo_40(r, L, D, Hh)
    place(r, None, 3)
for aid in AMMO: r = round_root(aid); ROOTS.append(r); place(r, None, 8)   # einzelne Patronen (ammobox.js setzt sie in offene Schachteln)
for nm, L, D in (('kit_tray', .58, .36), ('kit_tray_long', .86, .42)):   # Teilesatz-Tablett (Bausatz 'k:<wid>', Leergut 'e:…')
    r = root(nm, kind='kit'); LIDS.append(kit_tray(r, L, D)); ROOTS.append(r); place(r, None, 4)
r = root('cash_stack', kind='valuable'); cash_stack(r); ROOTS.append(r); place(r, None, 4)
r = root('gold_bar', kind='valuable'); gold_bar(r); ROOTS.append(r); place(r, None, 4)
r = root('case_contract', kind='case'); LIDS.append(case_contract(r)[1]); ROOTS.append(r); place(r, None, 5)
r = root('case_pistol', kind='deco'); LIDS.append(hardcase(r, .42, .33, .075, .035, 'case_black', 2, 'pistol')[1]); ROOTS.append(r); place(r, None, 6)
r = root('case_rifle', kind='deco'); LIDS.append(hardcase(r, 1.18, .40, .09, .05, 'case_tan', 4, 'rifle')[1]); ROOTS.append(r); place(r, None, 6)
r = root('crate_wood', kind='deco'); LIDS.append(crate_wood(r)[1]); ROOTS.append(r); place(r, None, 6)
for me in _TMP:
    if me.users == 0: bpy.data.meshes.remove(me)

# ---------------------------------------------------------------- Aufstellung (Reihen) – nur für Bake/Vorschau, Export mit Ursprung 0
def bounds(r):
    bpy.context.view_layer.update()
    vs = [o.matrix_world @ v.co for o in _desc(r) if o.type == 'MESH' and not o.get('col') for v in o.data.vertices]
    return Vector((min(v.x for v in vs), min(v.y for v in vs), min(v.z for v in vs))), Vector((max(v.x for v in vs), max(v.y for v in vs), max(v.z for v in vs)))
ROW_Y = {0: 0, 1: .7, 2: 1.4, 7: 2.1, 3: 3.0, 8: 3.6, 4: 5.0, 5: 8.0, 6: 11.0}
GAP = {0: .1, 1: .12, 2: .12, 7: .05, 3: .12, 8: .03, 4: .2, 5: .4, 6: .35}
POS = {}
for row in sorted(ROW_Y):
    rs = [r for r in ROOTS if LAYOUT[r.name][1] == row]; ext = []
    for r in rs: lo, hi = bounds(r); ext.append((lo, hi))
    tot = sum(hi.x - lo.x for lo, hi in ext) + GAP[row] * (len(rs) - 1); x = -tot / 2
    for r, (lo, hi) in zip(rs, ext):
        POS[r.name] = Vector((x - lo.x, ROW_Y[row], -lo.z)); x += hi.x - lo.x + GAP[row]
for r in ROOTS: r.location = POS[r.name]

# ---------------------------------------------------------------- AO + Abnutzung
def lid_set(o, f):
    """Bewegliches Teil (Deckel, Hebel) zu f × Öffnungswinkel (Props axis/open) drehen."""
    a = o.get('open', OPEN) * f
    if o.get('axis', 'x') == 'y': o.rotation_euler.y = a
    else: o.rotation_euler.x = a
def ao_white(o):
    me = o.data; ca = me.color_attributes.get('AO') or me.color_attributes.new('AO', 'BYTE_COLOR', 'CORNER'); me.color_attributes.active_color = ca
    for d in ca.data: d.color = (1, 1, 1, 1)
for lid in LIDS: lid_set(lid, .92)   # offen backen: Innenraum und Deckel innen bekommen echte AO
for r in ROOTS:
    k = r.get('kind')
    if k == 'round': continue
    bake_asset(r, .05 if k == 'mod' else .1 if k in ('ammo', 'valuable') else .25)
for lid in LIDS: lid_set(lid, 0)
for i, r in enumerate(ROOTS):
    k = r.get('kind')
    for o in _desc(r):
        if o.type != 'MESH' or o.get('col'): continue
        if k == 'round' or o.get('part') == 'fill': ao_white(o)   # Patronen ohne AO: einzeln (round_*) und als Füllung (fill) gleich hell
        elif k == 'mod': wear(o, bottom=0, seed=i, amount=.1)
        elif o.get('part') in ('lid', 'latch', 'inner'): wear(o, bottom=0, seed=i + 50)
        else: wear(o, bottom={'ammo': .05, 'kit': .06, 'valuable': 0}.get(k, .2), seed=i + 50, amount=.15 if k != 'case' else .2)

# ---------------------------------------------------------------- Export (Wurzeln im Ursprung)
for r in ROOTS: r.location = (0, 0, 0)
export_lib(ROOTS, 'mods')
for r in ROOTS:
    tris = sum(len(p.vertices) - 2 for o in _desc(r) if o.type == 'MESH' and not o.get('col') for p in o.data.polygons)
    print(f'TRIS {r.name}: {tris}')
for r in ROOTS: r.location = POS[r.name]
for o in bpy.data.objects:
    if o.get('col'): o.hide_render = True

# ---------------------------------------------------------------- Munitions-Vorschau (-- --ammo): zu und offen mit Patronen (vorn links fehlen 35 %)
if '--ammo' in ARGS:
    QUICK = True
    gb = bmesh.new(); bmesh.ops.create_grid(gb, x_segments=1, y_segments=1, size=60); g = obj('_prev_ground', gb, 'concrete'); g['nogame'] = 1
    ca = g.data.color_attributes.new('AO', 'BYTE_COLOR', 'CORNER')
    for d in ca.data: d.color = (1, 1, 1, 1)
    AR = [r for r in ROOTS if r.get('kind') == 'ammo']
    def shot(name, rs, dirv, lens=50, fill=1.1):
        bb = [bounds(r) for r in rs]
        lo = Vector((min(b[0].x for b in bb), min(b[0].y for b in bb), 0)); hi = Vector((max(b[1].x for b in bb), max(b[1].y for b in bb), max(b[1].z for b in bb)))
        c = (lo + hi) / 2; c.z = hi.z * .4; hf = 2 * math.atan(18 / lens); w = max(hi.x - lo.x, (hi.y - lo.y) * .6, hi.z * 1.9)
        preview('mods-' + name, tuple(c + Vector(dirv).normalized() * ((w / 2) / math.tan(hf / 2) * fill + (hi.y - lo.y) / 2)), tuple(c), lens=lens)
    shot('ammo-closed-boxes', [bpy.data.objects[n] for n in ('ammo_a9', 'ammo_a45', 'ammo_a357', 'ammo_a12')], (-.3, -1, .8), fill=1.0)
    shot('ammo-closed-cans', [bpy.data.objects[n] for n in ('ammo_a556', 'ammo_a762', 'ammo_a50', 'ammo_a40')], (-.3, -1, .8), fill=1.0)
    for r in AR:
        mk = next((c for c in r.children if c.name.startswith('m_rounds')), None); src = bpy.data.objects.get('round_' + r.name[5:] + '.body')
        if not mk or not src: continue
        for o in r.children:
            if o.get('part') == 'fill': o.hide_render = True
        sl = sorted(grid(mk), key=lambda s_: (s_[2], -s_[1], -s_[0])); sl = sl[:max(1, round(len(sl) * .65))]
        R_ = mk.matrix_basis.to_3x3().to_4x4()
        for i, j, k in sl:
            o = bpy.data.objects.new('_pr', src.data); bpy.context.scene.collection.objects.link(o); o.parent = r
            o.matrix_basis = Matrix.Translation(Vector((mk.location.x + (i - (mk['nx'] - 1) / 2) * mk['px'], mk.location.y + (j - (mk['ny'] - 1) / 2) * mk['py'], mk.location.z + k * mk['pz']))) @ R_
    for lid in LIDS: lid_set(lid, 1)
    for r in AR: shot('ammo-open-' + r.name[5:], [r], (-.35, -1, 1.25), fill=1.25)
    shot('ammo-rounds', [r for r in ROOTS if r.get('kind') == 'round'], (-.2, -1, .35), fill=1.0)

# ---------------------------------------------------------------- Vorschau
if not QUICK:
    gb = bmesh.new(); bmesh.ops.create_grid(gb, x_segments=1, y_segments=1, size=60); g = obj('_prev_ground', gb, 'concrete'); g['nogame'] = 1
    ca = g.data.color_attributes.new('AO', 'BYTE_COLOR', 'CORNER')
    for d in ca.data: d.color = (1, 1, 1, 1)
    def pv(name, row_names, dirv, lens=50, res=(1280, 720), fill=1.15):
        rs = [bpy.data.objects[n] for n in row_names]; bb = [bounds(r) for r in rs]
        lo = Vector((min(b[0].x for b in bb), min(b[0].y for b in bb), 0)); hi = Vector((max(b[1].x for b in bb), max(b[1].y for b in bb), max(b[1].z for b in bb)))
        c = (lo + hi) / 2; c.z = hi.z * .4
        hf = 2 * math.atan(18 / lens); w = max(hi.x - lo.x, (hi.y - lo.y) * .6, hi.z * 1.9)
        d = (w / 2) / math.tan(hf / 2) * fill + (hi.y - lo.y) / 2
        eye = c + Vector(dirv).normalized() * d
        preview('mods-' + name, tuple(eye), tuple(c), lens=lens, res=res)
    rows = {k: [r.name for r in ROOTS if LAYOUT[r.name][1] == k] for k in ROW_Y}
    pv('optics', rows[0], (0, -1, .45))
    pv('muzzle-under', rows[1], (0, -1, .4))
    pv('side-mag', rows[2], (0, -1, .35))
    pv('pistol', rows[7], (-.25, -1, .5), fill=1.0)
    pv('pistol-r', rows[7], (.3, 1, .45), fill=1.0)
    pv('ammo', rows[3], (0, -1, .6))
    pv('kits', rows[4], (0, -1, .8))
    pv('case-closed', rows[5], (-.5, -1, .7), lens=40, fill=1.4)
    for lid in LIDS: lid_set(lid, 1)
    pv('case-open', rows[5], (-.35, -1, .95), lens=40, fill=1.5)
    for lid in LIDS: lid_set(lid, 0)
    pv('deco', rows[6], (0, -1, .7), lens=40)
    for nm, names, dv in (('cu-dots', ['mod_rmr', 'mod_reddot', 'mod_holo'], (-.35, -1, .45)), ('cu-scopes', ['mod_scope4', 'mod_scope8', 'mod_scope12'], (-.2, -1, .5)),
                          ('cu-muzzle', ['mod_supp_s', 'mod_supp_r', 'mod_comp', 'mod_brake'], (-.3, -1, .5)),
 ('cu-under', ['mod_vgrip', 'mod_agrip', 'mod_bipod'], (-.35, -1, .3)),
                          ('cu-side-mag', ['mod_laser', 'mod_light', 'mod_extmag', 'mod_drum'], (-.3, -1, .3)), ('cu-boxes', ['ammo_a9', 'ammo_a45', 'ammo_a357', 'ammo_a12'], (-.3, -1, .8)),
                          ('cu-cans', ['ammo_a556', 'ammo_a762', 'ammo_a50', 'ammo_a40'], (-.3, -1, .8)), ('cu-valuables', ['cash_stack', 'gold_bar'], (-.3, -1, .9))):
        pv(nm, names, dv, fill=1.05)
    for lid in LIDS: lid_set(lid, 1)
    pv('deco-open', rows[6], (0, -1, 1.0), lens=40)
