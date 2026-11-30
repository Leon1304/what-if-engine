# Crate & Caliber – Automaten und Lager (auto.glb): Förderband (+ Ende), Sortierer, Montageautomat, Industrieroboter, Serverschrank,
# Druckluftstation, Mod-Lehre, Hochregal, Europalette, Bauzaun, Sperrschild. Vorgaben: crate/AUSBAU.md Abschnitt 5 „auto.glb“,
# crate/ASSETS.md (Look, Achsen, Physik-col, Teile mit Drehpunkt).
#   /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python crate/blender/b_auto.py [-- --nopreview]
# Teile-Achsen (Prop axis) sind Blender-Achsen wie in props.glb (x rechts, y hinten, z oben); im GLB: x, y = oben, z = −Blender-y.
import os; __core__ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'core.py'); exec(compile(open(__core__).read(), __core__, 'exec'))

PI = math.pi
PAL.update({
    'auto_orange':  ('#e8871e', .55, .2),    # Traversen, Akzente (wie die Regale)
    'auto_robot':   ('#f2a21c', .42, .15),   # Roboterlack gelb-orange
    'auto_robot_d': ('#c9741a', .5, .15),    # dunkleres Orange (Gelenkdeckel)
    'auto_motor':   ('#41607e', .45, .4),    # Getriebemotoren
    'auto_mach':    ('#c9ccc6', .5, .2),     # Maschinenverkleidung hellgrau
    'auto_mach_d':  ('#8f959a', .5, .3),     # Innenraum, Rückwände
    'auto_belt':    ('#2a2c2f', .85, 0),     # Gurt
    'auto_alu':     ('#b7bcc1', .35, .8),    # Aluprofile, Greifer
    'auto_plate':   ('#d3d6d9', .3, .85),    # Typenschilder
    'auto_galv':    ('#a3a9ae', .42, .75),   # verzinkte Rohre (Bauzaun, Auflagen)
    'auto_concrete':('#9d9a94', .92, 0),     # Bauzaunfüße
    'auto_banner':  ('#ebe8df', .85, 0),     # Bauzaunplane
    'auto_server':  ('#1f2227', .5, .35),    # Serverschrank
    'auto_bezel':   ('#33373e', .45, .3),    # Server-Fronten
    'auto_tank':    ('#c23a2c', .45, .25),   # Kompressor-Kessel
    'auto_hose':    ('#d8462e', .6, 0),      # Druckluftschlauch
    'auto_blue':    ('#2f6fb0', .55, 0),     # Kunststoffteile, Pneumatikschläuche
    'auto_wood':    ('#c49a62', .88, 0),     # Palettenholz frisch
    'auto_wood_d':  ('#a37a48', .88, 0),
    'auto_green':   ('#3c9a4a', .45, 0),     # Taster
    'auto_red':     ('#c62f25', .45, 0),     # Not-Aus
    'auto_led_g':   ('#46ff7a', .3, 0),      # LEDs (leuchten)
    'auto_led_b':   ('#43aaff', .3, 0),
    'auto_led_a':   ('#ffb12a', .3, 0),
    'auto_laser':   ('#ff2a1a', .3, 0),
    'auto_amber':   ('#ff9a1f', .25, 0),     # Rundumleuchte
})
EMIT.update({'auto_led_g': 3.0, 'auto_led_b': 3.0, 'auto_led_a': 3.0, 'auto_laser': 4.0, 'auto_amber': 2.5})

# ================================================================ Geometrie-Hilfen (wie b_props.py)
AX = {'X': Vector((1, 0, 0)), 'Y': Vector((0, 1, 0)), 'Z': Vector((0, 0, 1))}

def frange(a, b, s):
    out = []; x = a
    while x <= b + 1e-6: out.append(round(x, 5)); x += s
    return out

def R(bm, a, axis='Z', cent=(0, 0, 0)):
    bmesh.ops.rotate(bm, cent=cent, matrix=Matrix.Rotation(a, 3, axis), verts=bm.verts); return bm

def B(sx, sy, sz, x=0, y=0, z=0, rz=0): return box(sx, sy, sz, at=(x, y, z), rz=rz)
def BX(x0, x1, y0, y1, z0, z1): return box(abs(x1 - x0), abs(y1 - y0), abs(z1 - z0), at=((x0 + x1) / 2, (y0 + y1) / 2, min(z0, z1)))

def CY(r, L, c, axis='Z', seg=12, r2=None):
    at = Vector(c) - AX[axis] * L / 2; return cyl(r, L, at=tuple(at), seg=seg, r2=r2, axis=axis)

def bar(p, q, w, th, nh=(0, -1, 0)):
    """Kantstab von p nach q: Breite w, Dicke th (Dicke zeigt Richtung nh)."""
    p, q = Vector(p), Vector(q); t = (q - p).normalized(); a = Vector(nh); a = (a - t * a.dot(t)).normalized(); b = a.cross(t)
    bm = box(w, th, (q - p).length)
    bmesh.ops.transform(bm, matrix=Matrix((b, a, t)).transposed().to_4x4(), verts=bm.verts)
    return move(bm, p)

def rod(p, q, r, seg=6):
    p, q = Vector(p), Vector(q); d = q - p; bm = cyl(r, d.length, seg=seg)
    t = d.normalized(); a = Vector((0, 0, 1)) if abs(t.z) < .95 else Vector((1, 0, 0)); a = (a - t * a.dot(t)).normalized(); b = a.cross(t)
    bmesh.ops.transform(bm, matrix=Matrix((b, a, t)).transposed().to_4x4(), verts=bm.verts)
    return move(bm, p)

def loft(rings, cap0=False, cap1=False, loop=False, recalc=True, flip=False):
    bm = bmesh.new(); vs = [[bm.verts.new(p) for p in r] for r in rings]; n = len(vs[0])
    pairs = list(zip(vs, vs[1:])) + ([(vs[-1], vs[0])] if loop else [])
    for a, b in pairs:
        for i in range(n):
            f = (a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]); bm.faces.new(f[::-1] if flip else f)
    if cap0: bm.faces.new(vs[0][::-1])
    if cap1: bm.faces.new(vs[-1])
    if recalc: bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm

def rr(w, d, z, cx=0, cy=0): return [Vector(p) for p in ((cx - w / 2, cy - d / 2, z), (cx + w / 2, cy - d / 2, z), (cx + w / 2, cy + d / 2, z), (cx - w / 2, cy + d / 2, z))]

def rshell(w0, d0, w1, d1, z0, z1, t):
    """Hohler Rechteck-Schacht/Trichter (Wandstärke t) von z0 (w0 × d0) nach z1 (w1 × d1), oben/unten offen."""
    return loft([rr(w0, d0, z0), rr(w1, d1, z1), rr(w1 - 2 * t, d1 - 2 * t, z1), rr(w0 - 2 * t, d0 - 2 * t, z0)], loop=True)

def tube(pts, r, seg=6):
    """Kabel/Rohr entlang einer Punktfolge (parallel transportierter Querschnitt)."""
    pts = [Vector(p) for p in pts]; rings = []; u = None
    for i, p in enumerate(pts):
        t = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
        if u is None:
            ref = Vector((0, 0, 1)) if abs(t.z) < .9 else Vector((1, 0, 0)); u = t.cross(ref).normalized()
        else: u = (u - t * u.dot(t)).normalized()
        v = t.cross(u); rings.append([p + (u * math.cos(2 * PI * j / seg) + v * math.sin(2 * PI * j / seg)) * r for j in range(seg)])
    return loft(rings, True, True)

def sag(p, q, d, n=8):
    p, q = Vector(p), Vector(q); return [p.lerp(q, i / n) - Vector((0, 0, d * 4 * (i / n) * (1 - i / n))) for i in range(n + 1)]

def plate(pts, o, u, v, n, t):
    """Flaches Polygon pts [(a, b)] in der Ebene o + a·u + b·v, um t entlang n aufgedickt."""
    o, u, v, n = map(Vector, (o, u, v, n)); bm = bmesh.new()
    f = bm.faces.new([bm.verts.new(o + u * a + v * b) for a, b in pts])
    ex = bmesh.ops.extrude_face_region(bm, geom=[f])
    bmesh.ops.translate(bm, vec=n * t, verts=[x for x in ex['geom'] if isinstance(x, bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return bm

def clip(poly, x0, x1, y0, y1):
    for ax, val, ge in ((0, x0, True), (0, x1, False), (1, y0, True), (1, y1, False)):
        out = []
        for i in range(len(poly)):
            a, b = poly[i - 1], poly[i]
            ia = a[ax] >= val if ge else a[ax] <= val; ib = b[ax] >= val if ge else b[ax] <= val
            if ia != ib:
                t = (val - a[ax]) / (b[ax] - a[ax]); out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
            if ib: out.append(b)
        poly = out
        if len(poly) < 3: return []
    return poly

def stripes(w, h, sw=.1, off=0.0):
    polys = []; x = -h - (off % (2 * sw))
    while x < w:
        c = clip([(x, 0), (x + sw, 0), (x + sw + h, h), (x + h, h)], 0, w, 0, h)
        if len(c) >= 3: polys.append(c)
        x += 2 * sw
    return polys

def hazard(k, o, u, v, n, w, h, sw=.1, off=0.0, t=.003, base=True):
    """Gelb-schwarze Warnstreifen auf eine Fläche (o = Ecke, u entlang der Breite w, v nach oben h, n nach außen)."""
    if base: k(plate([(0, 0), (w, 0), (w, h), (0, h)], o, u, v, n, t), 'hazard_y')
    for p in stripes(w, h, sw, off): k(plate(p, o, u, v, n, t + .0015), 'hazard_k')

def dots(pts, o, u, v, n, sa, sb=None):
    """Kleine Rechtecke (Löcher, LEDs, Schlitze, Linien) in der Ebene o + a·u + b·v, Vorderseite zeigt nach n."""
    sb = sb or sa; o, u, v, n = map(Vector, (o, u, v, n)); bm = bmesh.new(); flip = u.cross(v).dot(n) < 0
    for a, b in pts:
        c = o + u * a + v * b
        vs = [bm.verts.new(c + u * da + v * db) for da, db in ((-sa, -sb), (sa, -sb), (sa, sb), (-sa, sb))]
        bm.faces.new(vs[::-1] if flip else vs)
    return bm

def dots_y(pts, y, sx, sz=None): return dots(pts, (0, y, 0), (1, 0, 0), (0, 0, 1), (0, -1, 0), sx, sz)
def dots_z(pts, z, sx, sy=None): return dots(pts, (0, 0, z), (1, 0, 0), (0, 1, 0), (0, 0, 1), sx, sy)

def chrect(y0, y1, z0, z1, c):
    """Rechteck-Profil mit gefasten Ecken (8 Punkte) für xprof()."""
    return [(y0 + c, z0), (y1 - c, z0), (y1, z0 + c), (y1, z1 - c), (y1 - c, z1), (y0 + c, z1), (y0, z1 - c), (y0, z0 + c)]

def xprof(pts, x0, x1):
    """Profil [(y, z)] von x0 bis x1 gezogen – Stirnseiten ungefast, damit Bandstücke bündig aneinanderstoßen."""
    return loft([[Vector((x0, y, z)) for y, z in pts], [Vector((x1, y, z)) for y, z in pts]], True, True)

def ring8(c, axis, a, b, ch):
    """Achteck-Ring (Rechteck a × b Halbmaße, Fase ch) senkrecht zu axis ('x' oder 'z') um c – für Roboterarme."""
    c = Vector(c); pts = [(a, b - ch), (a - ch, b), (-a + ch, b), (-a, b - ch), (-a, -b + ch), (-a + ch, -b), (a - ch, -b), (a, -b + ch)]
    if axis == 'z': return [c + Vector((p, q, 0)) for p, q in pts]
    return [c + Vector((0, p, q)) for p, q in pts]

def rivet(c, nrm, r=.012):
    bm = dome(r, seg=6, rings=2, h=r * .6)
    if nrm == '-y': R(bm, PI / 2, 'X')
    elif nrm == '+y': R(bm, -PI / 2, 'X')
    elif nrm == '+x': R(bm, PI / 2, 'Y')
    elif nrm == '-x': R(bm, -PI / 2, 'Y')
    elif nrm == '-z': R(bm, PI, 'X')
    return move(bm, c)

def hexbolt(c, axis='Y', r=.009, L=.006): return CY(r, L, c, axis, seg=6)

def tplate(k, o, u, v, n, w=.14, h=.08, head='auto_orange'):
    """Typenschild: Aluplatte, farbiger Kopf, Textzeilen, 4 Nieten. o = linke untere Ecke auf der Fläche."""
    o, u, v, n = map(Vector, (o, u, v, n))
    k(plate([(0, 0), (w, 0), (w, h), (0, h)], o, u, v, n, .0015), 'auto_plate')
    o2 = o + n * .0016
    k(dots([(w / 2, h - .014)], o2, u, v, n, w / 2 - .005, .008), head)
    k(dots([(w * .42, h - .033 - i * .012) for i in range(4)] + [(w * .85, .018)], o2, u, v, n, w * .34, .0022), 'frame_dark')
    k(dots([(.006, .006), (w - .006, .006), (.006, h - .006), (w - .006, h - .006)], o2 + n * .0003, u, v, n, .0022), 'gun_metal')

def warn(k, o, u, v, n, s=.08):
    """Dreieckiges Warnschild (gelb, schwarzer Rand, Ausrufezeichen); o = Mitte unten."""
    o, u, v, n = map(Vector, (o, u, v, n)); h = s * .87
    k(plate([(-s / 2, 0), (s / 2, 0), (0, h)], o, u, v, n, .0012), 'hazard_k')
    k(plate([(-s / 2 + .009, .005), (s / 2 - .009, .005), (0, h - .01)], o + n * .0012, u, v, n, .0008), 'hazard_y')
    k(dots([(0, h * .48), (0, h * .2)], o + n * .0021, u, v, n, s * .045, s * .14), 'hazard_k')
    bm = dots([(0, h * .2)], o + n * .0022, u, v, n, s * .045, s * .03); k(bm, 'hazard_k')

WP = {}   # Welt-Drehpunkt je Teil (verschachtelte Teile: Ursprung relativ zum Eltern-Teil)

class Kit:
    """Sammelt Einzelteile (je eigenes Material/Fase) und fügt sie am Ende zu einem Mesh zusammen."""
    def __init__(s, name): s.name, s.o = name, []
    def __call__(s, bm, mat, bev=None, sharp=40):
        o = obj('_k', bm, mat, bev=bev, sharp=sharp); s.o.append(o); return o
    def done(s, name, parent, pivot=None, **props):
        o = join(s.o, name); s.o = []; pv = Vector(pivot) if pivot is not None else Vector()
        o.data.transform(Matrix.Translation(-pv)); o.location = pv - WP.get(parent.name, Vector()); o.parent = parent
        WP[name] = pv
        for kk, v in props.items(): o[kk] = v if isinstance(v, (int, float, str)) else json.dumps(v)
        return o

def col(parent, sx, sy, sz, c, rz=0.0, rx=0.0):
    """Unsichtbarer Physik-Quader <parent>.col_<n> (8 Ecken, keine Fase). c = Mitte in Modell-Koordinaten."""
    n = sum(1 for ch in parent.children if ch.get('col'))
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=bm.verts)
    if rx: R(bm, rx, 'X')
    if rz: R(bm, rz, 'Z')
    move(bm, Vector(c) - WP.get(parent.name, Vector()))
    me = bpy.data.meshes.new(f'{parent.name}.col_{n}'); bm.to_mesh(me); bm.free(); me.materials.append(M('frame_dark'))
    o = bpy.data.objects.new(f'{parent.name}.col_{n}', me); bpy.context.scene.collection.objects.link(o)
    o.parent = parent; o['col'] = 1; o.hide_render = True
    return o

def colx(parent, x0, x1, y0, y1, z0, z1): return col(parent, x1 - x0, y1 - y0, z1 - z0, ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))

def markp(name, at, parent, **kw):
    """Marke in Modell-Koordinaten, auch unter einem (verschachtelten) Teil."""
    return mark(name, tuple(Vector(at) - WP.get(parent.name, Vector())), parent, **kw)

def text_mesh(s, width, depth=0.0015, bevel=0.0, font='Arial Black.ttf'):
    """Text → bmesh in der x-z-Ebene (liest nach −y), Breite width, Mitte x = 0, Unterkante z = 0."""
    fp = '/System/Library/Fonts/Supplemental/' + font
    cu = bpy.data.curves.new('auto_txt', 'FONT'); cu.body = s
    if os.path.exists(fp):
        try: cu.font = bpy.data.fonts.load(fp, check_existing=True)
        except Exception as e: print('font fallback:', e)
    cu.align_x = 'CENTER'; cu.resolution_u = 2; cu.size = 1.0
    to = bpy.data.objects.new('auto_txt', cu); bpy.context.scene.collection.objects.link(to)
    def ev():
        dg = bpy.context.evaluated_depsgraph_get(); return bpy.data.meshes.new_from_object(to.evaluated_get(dg))
    me = ev(); xs = [v.co.x for v in me.vertices]; w0 = max(xs) - min(xs); bpy.data.meshes.remove(me)
    cu.size = width / w0; cu.extrude = depth; cu.bevel_depth = bevel
    me = ev(); bm = bmesh.new(); bm.from_mesh(me); bpy.data.meshes.remove(me)
    bpy.data.objects.remove(to, do_unlink=True)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    R(bm, PI / 2, 'X'); zs = [v.co.z for v in bm.verts]; move(bm, (0, 0, -min(zs))); return bm

# ================================================================ Förderband-Bausteine
BT, BW = .8, .3       # Bandoberkante, halbe Gurtbreite

def leg_pair(k, x, z1=.655, brace=True):
    for s in (-1, 1):
        k(BX(x - .0225, x + .0225, s * .31 - .0225, s * .31 + .0225, .035, z1), 'steel_blue', bev=(.004, 1))
        k(BX(x - .055, x + .055, s * .31 - .055, s * .31 + .055, 0, .008), 'steel_grey')
        k(CY(.011, .03, (x, s * .31, .022), seg=8), 'gun_steel'); k(CY(.019, .01, (x, s * .31, .03), seg=6), 'gun_steel')
        k(dots_z([(x - .038, s * .31 - .038), (x + .038, s * .31 + .038)], .0085, .007), 'gun_metal')
    if brace:
        k(BX(x - .015, x + .015, -.29, .29, .2, .23), 'steel_blue'); k(BX(x - .015, x + .015, -.29, .29, .6, .625), 'steel_blue')
        k(bar((x, -.29, .23), (x, .29, .6), .028, .01, nh=(1, 0, 0)), 'steel_blue')

def belt_run(k, kb, x0, x1, legs=(), guides=None, rollers=True, labels=True):
    """Bandstück x0..x1 (Förderrichtung +x): C-Profil-Rahmen, Gurt oben + Rücklauf (kb), Rücklaufrollen, Achsschrauben,
    gelbe Seitenführung (guides = {s: [(a, b), …]}), Beine an legs."""
    prof = [(0, .655), (.045, .655), (.045, .663), (.008, .663), (.008, .807), (.045, .807), (.045, .815), (0, .815)]
    for s in (-1, 1):
        k(xprof([(s * (.31 + d), z) for d, z in prof], x0, x1), 'steel_blue')
        for x in frange(x0 + .125, x1 - .1, .25): k(hexbolt((x, s * .3205, .74)), 'steel_grey')
    kb(xprof(chrect(-BW, BW, BT - .015, BT, .004), x0, x1), 'auto_belt')
    kb(xprof(chrect(-BW + .01, BW - .01, .67, .685, .003), x0, x1), 'auto_belt')
    kb(dots_z([(x, 0) for x in frange(x0 + .125, x1 - .1, .25)], BT + .0004, .003, BW - .01), 'rubber')
    if rollers:
        for x in frange(x0 + .25, x1 - .2, .5):
            k(CY(.02, .6, (x, 0, .65), 'Y', seg=10), 'steel_grey')
            for s in (-1, 1): k(BX(x - .018, x + .018, s * .305 - .001, s * .318, .628, .656), 'steel_blue')
    guides = guides if guides is not None else {-1: [(x0, x1)], 1: [(x0, x1)]}
    for s, rs in guides.items():
        for a, b in rs:
            k(xprof(chrect(min(s * .295, s * .315), max(s * .295, s * .315), .835, .885, .005), a, b), 'hazard_y')
            L = b - a; xs = [a + L / 2] if L < .6 else [a + .25, b - .25]
            for x in xs:
                k(BX(x - .015, x + .015, min(s * .312, s * .335), max(s * .312, s * .335), .815, .86), 'steel_grey')
                k(hexbolt((x, s * .3375, .85)), 'gun_steel')
    for x in legs: leg_pair(k, x)
    if labels:
        warn(k, (x0 + .2, -.318, .69), (1, 0, 0), (0, 0, 1), (0, -1, 0), .085)

# ================================================================ p_belt
def build_belt():
    r = root('p_belt', kind='belt', len=1.0, top=BT, dir='+x'); k = Kit('belt'); kb = Kit('band')
    belt_run(k, kb, -.5, .5, legs=(0,))
    k.done('p_belt.body', r)
    kb.done('p_belt.band', r, pivot=(0, 0, BT), part='band', axis='x')
    mark('m_in', (-.5, 0, BT), r); mark('m_out', (.5, 0, BT), r)
    colx(r, -.5, .5, -.36, .36, .63, BT); colx(r, -.5, .5, -.315, -.295, BT, .89); colx(r, -.5, .5, .295, .315, BT, .89)
    colx(r, -.04, .04, -.34, .34, 0, .63)
    return r

# ================================================================ p_belt_end
def build_belt_end():
    r = root('p_belt_end', kind='belt_end', len=.3, top=BT, dir='+x'); k = Kit('bend'); kb = Kit('bband')
    X0, DX, DZ = -.15, .04, .735
    arc = [(DX + .08 * math.cos(a), DZ + .08 * math.sin(a)) for a in [-PI / 2 + PI * i / 12 for i in range(13)]]
    for s in (-1, 1):
        k(plate([(X0, .655)] + arc + [(X0, .815)], (0, s * .31, 0), (1, 0, 0), (0, 0, 1), (0, s, 0), .008), 'steel_blue')
        for z0 in (.655, .807): k(xprof(chrect(min(s * .31, s * .355), max(s * .31, s * .355), z0, z0 + .008, .001), X0, DX - .02), 'steel_blue')
        k(BX(DX - .045, DX + .045, min(s * .318, s * .348), max(s * .318, s * .348), DZ - .05, DZ + .035), 'gun_metal')
        k(CY(.026, .02, (DX, s * .356, DZ), 'Y', seg=12), 'gun_steel')
        for dx in (-.03, .03): k(hexbolt((DX + dx, s * .35, DZ - .03), r=.007), 'steel_grey')
        k(hexbolt((X0 + .06, s * .3205, .74)), 'steel_grey')
        # Führung mit nach außen gebogenem Auslauf
        k(xprof(chrect(min(s * .295, s * .315), max(s * .295, s * .315), .835, .885, .005), X0, .02), 'hazard_y')
        k(bar((.02, s * .305, .835), (.085, s * .335, .835), .02, .05, nh=(0, 0, 1)), 'hazard_y')
        k(BX(X0 + .07, X0 + .1, min(s * .312, s * .335), max(s * .312, s * .335), .815, .86), 'steel_grey')
    k(CY(.05, .6, (DX, 0, DZ), 'Y', seg=16), 'gun_steel'); k(CY(.013, .74, (DX, 0, DZ), 'Y', seg=8), 'gun_metal')
    # Gurt: oben, Umlenkung um die Trommel, Rücklauf
    kb(xprof(chrect(-BW, BW, BT - .015, BT, .004), X0, DX), 'auto_belt')
    kb(xprof(chrect(-BW + .01, BW - .01, .67, .685, .003), X0, DX), 'auto_belt')
    rings = []
    for i in range(13):
        a = PI / 2 - PI * i / 12; c, s_ = math.cos(a), math.sin(a)
        rings.append([Vector((DX + rr_ * c, y, DZ + rr_ * s_)) for rr_, y in ((.065, -BW), (.065, BW), (.05, BW), (.05, -BW))])
    kb(loft(rings, True, True), 'auto_belt')
    # Getriebemotor (+y, Rückseite): Winkelgetriebe auf der Trommelwelle, Motor hängt nach unten
    k(BX(DX - .065, DX + .065, .365, .48, .655, .8), 'auto_motor', bev=(.012, 1))
    k(CY(.04, .02, (DX, .36, DZ), 'Y', seg=12), 'auto_motor')
    for dx, dz in ((-.045, .68), (.045, .68), (-.045, .78), (.045, .78)): k(hexbolt((DX + dx, .483, dz), r=.008), 'steel_grey')
    k(CY(.065, .26, (DX, .42, .52), seg=14), 'auto_motor', bev=(.006, 1))
    for z in frange(.45, .6, .05): k(CY(.073, .012, (DX, .42, z), seg=14), 'auto_motor')
    k(CY(.068, .05, (DX, .42, .37), seg=14), 'frame_dark', bev=(.006, 1))
    k(dots_z([(DX + .03 * math.cos(a), .42 + .03 * math.sin(a)) for a in frange(0, 5.5, .785)], .3445, .006), 'rubber')
    k(BX(DX - .04, DX + .04, .48, .53, .49, .6), 'auto_motor', bev=(.006, 1)); k(CY(.012, .025, (DX, .54, .5), 'Y', seg=8), 'frame_dark')
    tplate(k, (DX - .035, .5305, .545), (-1, 0, 0), (0, 0, 1), (0, 1, 0), .07, .045)
    k(tube([(DX, .54, .5), (DX, .58, .46), (DX + .02, .6, .2), (DX + .02, .62, .02), (-.2, .7, .012), (-.45, .72, .012)], .009), 'rubber')
    k(bar((DX - .06, .42, .64), (DX - .1, .33, .66), .03, .01, nh=(0, 0, 1)), 'steel_grey')
    # Beine, Schaltkasten (−y) mit Start/Stopp und Not-Aus
    leg_pair(k, -.07)
    k(BX(-.1, -.05, -.36, -.335, .5, .66), 'steel_grey')
    k(BX(-.13, -.01, -.44, -.36, .48, .66), 'hazard_y', bev=(.008, 1))
    k(CY(.013, .012, (-.1, -.445, .62), 'Y', seg=10), 'auto_green'); k(CY(.013, .012, (-.04, -.445, .62), 'Y', seg=10), 'auto_red')
    k(CY(.026, .006, (-.07, -.443, .54), 'Y', seg=14), 'hazard_y'); k(CY(.018, .02, (-.07, -.452, .54), 'Y', seg=12), 'auto_red', bev=(.006, 1))
    k(dots_y([(-.1, .6), (-.04, .6)], -.4405, .012, .004), 'paint_w')
    k(tube([(-.07, -.4, .48), (-.07, -.4, .3), (-.07, -.38, .05), (-.07, -.36, .012), (-.3, -.3, .012)], .007), 'rubber')
    hazard(k, (.09, -.318, .665), (1, 0, 0), (0, 0, 1), (0, -1, 0), .035, .14, .025)
    hazard(k, (.125, .318, .665), (-1, 0, 0), (0, 0, 1), (0, 1, 0), .035, .14, .025)
    warn(k, (-.1, -.318, .69), (1, 0, 0), (0, 0, 1), (0, -1, 0), .075)
    tplate(k, (-.04, .318, .67), (-1, 0, 0), (0, 0, 1), (0, 1, 0), .1, .06)
    k.done('p_belt_end.body', r)
    kb.done('p_belt_end.band', r, pivot=(0, 0, BT), part='band', axis='x')
    mark('m_in', (X0, 0, BT), r); mark('m_out', (DX + .065, 0, BT), r)
    colx(r, X0, .125, -.36, .36, .63, BT); colx(r, X0, .06, -.315, -.295, BT, .89); colx(r, X0, .06, .295, .315, BT, .89)
    colx(r, DX - .07, DX + .08, .36, .55, .34, .8); colx(r, -.1, -.04, -.34, .34, 0, .63); colx(r, -.13, -.01, -.45, -.36, .48, .66)
    return r

# ================================================================ p_sorter
def build_sorter():
    r = root('p_sorter', kind='sorter', len=1.2, top=BT, dir='+x'); k = Kit('sort'); kb = Kit('sband')
    belt_run(k, kb, -.6, .6, legs=(-.38, .38), guides={-1: [(-.6, -.04)], 1: [(-.6, .04)]}, labels=False)
    warn(k, (-.5, -.318, .69), (1, 0, 0), (0, 0, 1), (0, -1, 0), .085)
    # Scanner-Bogen
    SX = -.3
    for s in (-1, 1):
        k(BX(SX - .035, SX + .035, s * .41 - .035, s * .41 + .035, .008, 1.34), 'steel_blue', bev=(.006, 1))
        k(BX(SX - .07, SX + .07, s * .41 - .07, s * .41 + .07, 0, .01), 'steel_grey')
        k(dots_z([(SX - .05, s * .41 - .05), (SX + .05, s * .41 + .05)], .0105, .008), 'gun_metal')
        k(BX(SX - .035, SX + .035, min(s * .355, s * .375), max(s * .355, s * .375), .7, .78), 'steel_grey')
    hb = BX(SX - .12, SX + .12, -.49, .49, 1.33, 1.48); recess(hb, (0, 0, 1), .03, -.006); k(hb, 'auto_mach', bev=(.014, 2))
    k(BX(SX - .08, SX + .08, -.42, .42, 1.322, 1.332), 'frame_dark')
    k(dots_z([(SX, y) for y in (-.3, -.1, .1, .3)], 1.3215, .01), 'auto_laser')
    k(dots_z([(SX, 0)], BT + .0016, .0025, BW - .015), 'auto_laser')
    for xf, nx in ((SX - .12, -1), (SX + .12, 1)):
        hazard(k, (xf, .44 * nx, 1.36), (0, -nx, 0), (0, 0, 1), (nx, 0, 0), .88, .07, .05)
    k(dots_y([(SX - .08 + i * .012, 1.42) for i in range(14) if i % 4 != 2], -.4905, .003, .025), 'frame_dark')
    tplate(k, (SX - .06, -.4905, 1.345), (1, 0, 0), (0, 0, 1), (0, -1, 0), .12, .05)
    k(CY(.03, .03, (SX, .4, 1.495), seg=12), 'frame_dark')
    for i, m in enumerate(('auto_red', 'auto_led_a', 'auto_led_g')): k(CY(.026, .045, (SX, .4, 1.53 + i * .047), seg=12), m)
    k(CY(.028, .012, (SX, .4, 1.676), seg=12), 'frame_dark')
    k(tube([(SX + .05, -.46, 1.33), (SX + .05, -.452, 1.2), (SX + .05, -.452, .1), (SX + .05, -.47, .015), (SX + .35, -.55, .012), (.6, -.56, .012)], .008), 'rubber')
    for z in (.4, .9): k(BX(SX + .03, SX + .07, -.458, -.445, z, z + .03), 'gun_metal')
    # Bildschirm am vorderen Pfosten (geneigt)
    k(BX(SX - .03, SX + .03, -.53, -.445, 1.02, 1.1), 'steel_grey')
    def tilt(bm, ang=-.22, at=(SX, -.57, 1.12)): return move(R(bm, ang, 'X'), at)
    k(tilt(BX(-.19, .19, -.035, .0, -.13, .13)), 'frame_dark', bev=(.008, 1))
    k(tilt(BX(-.08, .08, -.005, .04, -.06, .06)), 'frame_dark')
    k(tilt(dots([(-.16 + i * .016, -.118) for i in range(5)], (0, -.0365, 0), (1, 0, 0), (0, 0, 1), (0, -1, 0), .004, .003)), 'auto_led_g')
    sk = Kit('sscr'); sk(tilt(BX(-.17, .17, -.038, -.034, -.105, .115)), 'screen')
    k(tilt(BX(-.12, .12, -.06, .02, -.2, -.16)), 'frame_dark', bev=(.006, 1))
    k(tilt(dots([(-.1 + i * .022, -.17) for i in range(10)] + [(-.1 + i * .022, -.185) for i in range(10)], (0, -.0605, 0), (1, 0, 0), (0, 0, 1), (0, -1, 0), .008, .005)), 'auto_mach_d')
    scr_c = Matrix.Rotation(-.22, 4, 'X') @ Vector((0, -.039, .005)) + Vector((SX, -.57, 1.12))
    # Weiche: Stellantrieb (fest) + Schwenkarm (Teil gate)
    GX, GY, GZ = .0, -.33, .85
    k(BX(GX - .07, GX + .04, -.46, -.355, .78, .815), 'steel_grey', bev=(.004, 1))
    k(BX(GX - .07, GX + .04, -.46, -.365, .815, .96), 'auto_mach', bev=(.01, 2))
    k(BX(GX - .045, GX + .02, -.375, -.325, .915, .94), 'steel_grey', bev=(.004, 1))
    k(dots_y([(GX - .015, .93)], -.4605, .02, .006), 'auto_led_g'); k(dots_y([(GX - .015, .88)], -.4605, .03, .02), 'auto_mach_d')
    warn(k, (GX - .015, -.4605, .82), (1, 0, 0), (0, 0, 1), (0, -1, 0), .05)
    k(tube([(GX - .07, -.42, .84), (GX - .12, -.42, .82), (GX - .2, -.38, .66), (-.36, -.32, .5), (-.38, -.31, .3)], .006), 'rubber')
    g = Kit('gate')
    g(CY(.022, .11, (GX, GY, GZ), seg=12), 'gun_steel', bev=(.003, 1))
    g(BX(GX + .01, GX + .5, GY - .012, GY + .012, .812, .89), 'auto_orange', bev=(.005, 1))
    g(BX(GX + .03, GX + .49, GY + .012, GY + .02, .818, .884), 'rubber', bev=(.002, 1))
    g(BX(GX + .01, GX + .5, GY - .016, GY - .012, .842, .858), 'hazard_k')
    for x in (.12, .26, .4): g(hexbolt((GX + x, GY - .0135, .87), 'Y', .006, .004), 'steel_grey')
    gate = g.done('p_sorter.gate', r, pivot=(GX, GY, GZ), part='gate', axis='z', open=.9)
    col(gate, .5, .035, .08, (GX + .255, GY + .003, GZ))
    # Ausschleus-Rutsche (+y) mit Rollen
    Y0, Z0, Y1, Z1 = .36, .79, .9, .57; ang = math.atan2(Z1 - Z0, Y1 - Y0)
    for x in (.07, .53):
        k(bar((x, Y0 - .02, Z0 - .005), (x, Y1, Z1 - .005), .08, .012, nh=(1, 0, 0)), 'steel_blue', bev=(.003, 1))
        k(BX(x - .02, x + .02, Y1 - .05, Y1 - .01, .008, Z1 - .05), 'steel_blue', bev=(.004, 1))
        k(BX(x - .05, x + .05, Y1 - .08, Y1 + .02, 0, .008), 'steel_grey')
        k(bar((x, .355, .76), (x, Y0 + .04, .76), .03, .01, nh=(0, 0, 1)), 'steel_grey')
    for i in range(7):
        t = .06 + i * .14; y = Y0 + (Y1 - Y0) * t; z = Z0 + (Z1 - Z0) * t
        k(CY(.022, .44, (.3, y, z - .01), 'X', seg=8), 'steel_grey')
    k(BX(.07, .53, Y1 - .005, Y1 + .02, Z1 - .04, Z1 + .08), 'hazard_y', bev=(.005, 1))
    hazard(k, (.07, Y1 - .005, Z1 - .03), (1, 0, 0), (0, 0, 1), (0, -1, 0), .46, .1, .04, base=False)
    k.done('p_sorter.body', r)
    sk.done('p_sorter.screen', r)
    kb.done('p_sorter.band', r, pivot=(0, 0, BT), part='band', axis='x')
    mark('m_in', (-.6, 0, BT), r); mark('m_out', (.6, 0, BT), r); mark('m_side', (.3, Y1 - .08, Z1 + .03), r); mark('m_scan', (SX, 0, BT), r)
    mark('m_screen', tuple(scr_c), r)
    colx(r, -.6, .6, -.36, .36, .63, BT); colx(r, -.6, -.04, -.315, -.295, BT, .89); colx(r, -.6, .04, .295, .315, BT, .89)
    colx(r, -.42, .42, -.34, .34, 0, .63)
    for s in (-1, 1): colx(r, SX - .035, SX + .035, s * .41 - .035, s * .41 + .035, 0, 1.33)
    colx(r, SX - .12, SX + .12, -.49, .49, 1.33, 1.48)
    col(r, .46, math.hypot(Y1 - Y0, Z1 - Z0), .03, (.3, (Y0 + Y1) / 2, (Z0 + Z1) / 2 - .005), rx=ang)
    colx(r, .07, .53, Y1 - .005, Y1 + .02, Z1 - .04, Z1 + .08); colx(r, -.5, -.1, -.64, -.5, .95, 1.27)
    colx(r, GX - .07, GX + .04, -.46, -.355, .78, .96)
    return r

# ================================================================ p_assembler
def build_assembler():
    r = root('p_assembler', kind='assembler'); k = Kit('asm')
    # Sockel mit Stellfüßen und Staplertaschen
    k(BX(-.95, .95, -.43, .43, .03, .12), 'frame_dark', bev=(.01, 1))
    for x in (-.88, .88):
        for y in (-.36, .36): k(CY(.035, .02, (x, y, .01), seg=10), 'rubber'); k(CY(.012, .025, (x, y, .03), seg=6), 'gun_steel')
    for x in (-.45, .45): k(BX(x - .14, x + .14, -.431, -.42, .045, .105), 'rubber')
    hazard(k, (-.95, -.432, .045), (1, 0, 0), (0, 0, 1), (0, -1, 0), .3, .06, .04)
    hazard(k, (.65, -.432, .045), (1, 0, 0), (0, 0, 1), (0, -1, 0), .3, .06, .04)
    # Zuführung links mit Einfülltrichter
    fb = BX(-.95, -.45, -.42, .42, .12, 1.05); recess(fb, (0, -1, 0), .05, .01); k(fb, 'auto_mach', bev=(.012, 2))
    k(rod((-.53, -.43, .45), (-.53, -.43, .75), .009, 8), 'chrome')
    for z in (.45, .75): k(rod((-.53, -.42, z), (-.53, -.43, z), .006, 6), 'chrome')
    k(dots_y([(-.85 + i * .025, .25) for i in range(9)], -.4205, .006, .05), 'frame_dark')
    tplate(k, (-.87, -.4205, .85), (1, 0, 0), (0, 0, 1), (0, -1, 0), .16, .09)
    HX = -.7
    k(move(rshell(.36, .44, .6, .72, 1.05, 1.42, .02), (HX, 0, 0)), 'steel_grey', bev=(.004, 1))
    k(move(rshell(.64, .76, .64, .76, 1.42, 1.47, .04), (HX, 0, 0)), 'hazard_y', bev=(.004, 1))
    off = 0.0
    for o, u, n, L in (((HX - .32, -.38, 1.425), (1, 0, 0), (0, -1, 0), .64), ((HX + .32, -.38, 1.425), (0, 1, 0), (1, 0, 0), .76),
                       ((HX + .32, .38, 1.425), (-1, 0, 0), (0, 1, 0), .64), ((HX - .32, .38, 1.425), (0, -1, 0), (-1, 0, 0), .76)):
        hazard(k, o, u, (0, 0, 1), n, L, .04, .05, off, base=False); off += L
    k(BX(HX - .17, HX + .17, -.21, .21, 1.05, 1.062), 'frame_dark')
    k(CY(.05, .1, (-.96, .1, .9), 'X', seg=12), 'auto_motor', bev=(.006, 1)); k(BX(-.97, -.95, .03, .17, .85, .95), 'steel_grey')
    for z in (.82, .98): k(hexbolt((-.96, .1, z), 'X', .01), 'steel_grey')
    k(BX(-.5, -.4, -.16, .16, .95, 1.06), 'steel_grey', bev=(.006, 1))
    # Hauptteil: Unterschrank, Arbeitsraum mit Fenster, Dachteil
    k(BX(-.45, .95, -.42, .45, .12, .86), 'auto_mach', bev=(.012, 2))
    for x0, x1 in ((-.42, .22), (.25, .93)):
        k(BX(x0, x1, -.43, -.42, .17, .8), 'auto_mach', bev=(.005, 1))
        k(rod((x1 - .06, -.445, .4), (x1 - .06, -.445, .6), .008, 8), 'chrome')
        for z in (.4, .6): k(rod((x1 - .06, -.43, z), (x1 - .06, -.445, z), .006, 6), 'chrome')
    k(dots_y([(-.38 + i * .03, .28) for i in range(8)], -.4305, .008, .05), 'frame_dark')
    k(BX(-.45, -.35, -.42, .45, .86, 1.65), 'auto_mach', bev=(.01, 2))
    k(BX(.6, .95, -.42, .45, .86, 1.65), 'auto_mach', bev=(.01, 2))
    k(BX(-.35, .6, .35, .45, .86, 1.65), 'auto_mach_d')
    k(BX(-.35, .6, -.36, .35, .86, .9), 'steel_grey')
    k(BX(-.45, .95, -.42, .45, 1.65, 1.9), 'auto_mach', bev=(.014, 2))
    k(dots_y([(.05 + i * .045, 1.775) for i in range(9)], -.4205, .015, .07), 'frame_dark')
    tplate(k, (-.35, -.4205, 1.71), (1, 0, 0), (0, 0, 1), (0, -1, 0), .22, .12)
    hazard(k, (-.45, -.422, 1.865), (1, 0, 0), (0, 0, 1), (0, -1, 0), 1.4, .03, .04)
    # Fensterrahmen + Glas, Gummivorhang am Auswurf
    for x0, x1, z0, z1 in ((-.35, .6, .98, 1.03), (-.35, .6, 1.6, 1.65), (-.35, -.3, 1.03, 1.6), (.55, .6, 1.03, 1.6)):
        k(BX(x0, x1, -.445, -.4, z0, z1), 'frame_dark', bev=(.006, 1))
    k(BX(-.3, .55, -.427, -.419, 1.03, 1.6), 'glass')
    k(BX(-.35, .6, -.43, -.4, .86, .9), 'auto_mach', bev=(.005, 1))
    for x in frange(-.31, .53, .04): k(BX(x, x + .036, -.415, -.41, .905, .978), 'rubber')
    for x in (-.32, .57):
        for z in (1.08, 1.55): k(hexbolt((x, -.447, z), r=.007), 'steel_grey')
    # Innenraum: Licht, Spannvorrichtung, Pressenzylinder (fest)
    k(BX(-.3, .55, -.32, -.27, 1.615, 1.645), 'light_warm')
    for x in (-.15, .35): k(BX(x - .05, x + .05, -.12, .12, .9, .96), 'frame_dark', bev=(.006, 1))
    k(BX(-.25, .45, -.02, .02, .9, .905), 'auto_orange')
    k(CY(.08, .15, (.12, 0, 1.575), seg=16), 'steel_grey', bev=(.008, 1)); k(CY(.095, .02, (.12, 0, 1.64), seg=16), 'frame_dark')
    k(tube([(.21, 0, 1.6), (.3, .1, 1.62), (.45, .3, 1.62), (.5, .35, 1.4)], .012), 'rubber')
    # Druckluft/Elektro rechts außen
    eb = BX(.95, 1.0, -.3, .3, .35, 1.4); recess(eb, (1, 0, 0), .03, .006); k(eb, 'auto_mach', bev=(.008, 1))
    k(rod((1.02, -.2, .8), (1.02, -.2, 1.0), .008, 8), 'chrome')
    k(tube([(.98, .25, 1.4), (.99, .3, 1.6), (.95, .35, 1.9), (.8, .38, 1.96), (.5, .4, 1.96)], .016), 'frame_dark')
    warn(k, (.975, -.0, 1.2), (0, 1, 0), (0, 0, 1), (1, 0, 0), .09)
    # Rundumleuchte-Sockel
    BXc, BYc = .78, -.28
    k(CY(.06, .03, (BXc, BYc, 1.915), seg=14), 'frame_dark', bev=(.004, 1))
    # Ausgabeschale vorn (links offen)
    k(BX(-.4, .56, -.82, -.42, .855, .875), 'steel_grey', bev=(.004, 1))
    k(BX(-.38, .53, -.8, -.44, .875, .879), 'rubber')
    k(BX(-.4, .56, -.84, -.8, .855, .93), 'auto_orange', bev=(.005, 1)); k(BX(.53, .56, -.82, -.42, .855, .93), 'auto_orange', bev=(.005, 1))
    for x in (-.25, .4): k(bar((x, -.42, .65), (x, -.78, .85), .03, .01, nh=(1, 0, 0)), 'steel_grey')
    hazard(k, (-.4, -.8405, .875), (1, 0, 0), (0, 0, 1), (0, -1, 0), .93, .04, .04)
    # Bedienpult rechts vorn
    k(BX(.7, .9, -.74, -.54, 0, .9), 'auto_mach', bev=(.01, 2)); k(BX(.68, .92, -.76, -.52, 0, .03), 'frame_dark', bev=(.006, 1))
    k(BX(.75, .85, -.54, -.42, .62, .72), 'steel_grey')
    def tilt(bm, ang=.42, at=(.8, -.66, .97)): return move(R(bm, ang, 'X'), at)
    k(tilt(BX(-.17, .17, -.14, .14, -.05, .0)), 'auto_mach', bev=(.008, 2))
    k(tilt(BX(-.16, .16, -.13, .13, .0, .002)), 'frame_dark')
    k(tilt(BX(-.14, .02, -.02, .11, .002, .005)), 'screen')
    k(tilt(CY(.022, .012, (.09, .06, .008), seg=12)), 'hazard_y'); k(tilt(dome(.02, at=(.09, .06, .014), seg=12, rings=3, h=.018)), 'auto_red')
    for i, m in enumerate(('auto_green', 'auto_red', 'paint_w')): k(tilt(CY(.011, .01, (-.11 + i * .04, -.07, .007), seg=10)), m)
    k(tilt(CY(.012, .012, (.08, -.07, .008), seg=10)), 'chrome'); k(tilt(B(.004, .014, .004, .08, -.07, .014)), 'frame_dark')
    k(tilt(dots_z([(-.11 + i * .04, -.1) for i in range(3)], .0055, .012, .004)), 'paint_w')
    k(tube([(.8, -.54, .3), (.8, -.47, .3), (.8, -.43, .32)], .015), 'frame_dark')
    k.done('p_assembler.body', r)
    # Presse/Schrauber (fährt in z): Kolbenstange, Kopf mit 3 Spindeln, Führungsstangen
    p = Kit('press'); PZ = 1.5
    p(CY(.03, .2, (.12, 0, PZ - .1), seg=12), 'chrome')
    p(BX(-.12, .36, -.13, .13, 1.2, 1.28), 'auto_orange', bev=(.01, 2))
    p(BX(-.12, .36, -.135, -.13, 1.225, 1.255), 'hazard_k')
    for x in (-.06, .3): p(CY(.012, .3, (x, 0, 1.43), seg=8), 'chrome'); p(CY(.025, .03, (x, 0, 1.6), seg=10), 'frame_dark')
    for x in (.0, .12, .24):
        p(CY(.025, .05, (x, 0, 1.175), seg=10), 'gun_metal'); p(CY(.008, .05, (x, 0, 1.125), seg=6), 'gun_steel')
    press = p.done('p_assembler.press', r, pivot=(.12, 0, PZ), part='press', axis='z', mode='slide', travel=-.2)
    # Rundumleuchte (dreht um z)
    bk = Kit('beacon')
    bk(CY(.05, .09, (BXc, BYc, 1.975), seg=14), 'auto_amber'); bk(dome(.05, at=(BXc, BYc, 2.02), seg=14, rings=3, h=.04), 'auto_amber')
    bk(BX(BXc - .006, BXc + .006, BYc - .052, BYc + .052, 1.935, 2.02), 'chrome')
    bk(CY(.054, .012, (BXc, BYc, 1.936), seg=14), 'frame_dark')
    beacon = bk.done('p_assembler.beacon', r, pivot=(BXc, BYc, 1.93), part='beacon', axis='z', spin=1)
    mark('m_in', (HX, 0, 1.47), r); mark('m_out', (.08, -.62, .88), r); mark('m_work', (.12, 0, .96), r)
    mark('light_asm', (.12, -.25, 1.6), r, color='#ffe2a8', power=40, kind='point')
    colx(r, -.95, -.45, -.43, .43, 0, 1.05)
    colx(r, HX - .32, HX + .32, -.38, -.34, 1.05, 1.47); colx(r, HX - .32, HX + .32, .34, .38, 1.05, 1.47)
    colx(r, HX - .32, HX - .28, -.34, .34, 1.05, 1.47); colx(r, HX + .28, HX + .32, -.34, .34, 1.05, 1.47)
    colx(r, -.45, 1.0, -.43, .45, 0, 1.9)
    colx(r, -.4, .56, -.84, -.42, .82, .875); colx(r, -.4, .56, -.84, -.8, .875, .93); colx(r, .53, .56, -.82, -.42, .875, .93)
    colx(r, .68, .92, -.8, -.52, 0, 1.06)
    return r

# ================================================================ p_robot
def build_robot():
    r = root('p_robot', kind='robot', reach=1.6, rest='arm1 senkrecht, arm2 waagerecht nach +x, Greifer nach unten')
    k = Kit('rbody'); BZ = .45
    # Sockel
    k(BX(-.4, .4, -.4, .4, 0, .03), 'frame_dark', bev=(.008, 1))
    for x in (-.34, .34):
        for y in (-.34, .34): k(CY(.03, .008, (x, y, .034), seg=10), 'gun_steel'); k(hexbolt((x, y, .05), 'Z', .016, .025), 'gun_steel')
    pb = BX(-.27, .27, -.27, .27, .03, .42); recess(pb, (0, -1, 0), .05, .008); k(pb, 'steel_blue', bev=(.015, 2))
    off = 0.0
    for o, u, n in (((-.27, -.2705, .35), (1, 0, 0), (0, -1, 0)), ((.2705, -.27, .35), (0, 1, 0), (1, 0, 0)),
                    ((.27, .2705, .35), (-1, 0, 0), (0, 1, 0)), ((-.2705, .27, .35), (0, -1, 0), (-1, 0, 0))):
        hazard(k, o, u, (0, 0, 1), n, .54, .05, .045, off, base=True); off += .54
    for x, y, a in ((0, -.27, 0), (.27, 0, PI / 2), (0, .27, PI), (-.27, 0, -PI / 2)):
        k(move(R(plate([(0, 0), (.09, 0), (0, .12)], (-.01, 0, 0), (0, -1, 0), (0, 0, 1), (1, 0, 0), .02), a), (x, y, .03)), 'steel_blue', bev=(.003, 1))
    k(CY(.3, .03, (0, 0, .435), seg=24), 'frame_dark', bev=(.006, 1))
    k(BX(-.09, .09, .27, .33, .1, .24), 'frame_dark', bev=(.008, 1))
    for i in range(3): k(CY(.022, .02, (-.05 + i * .05, .34, .2), 'Y', seg=10), 'gun_metal')
    for i in range(3):
        k(tube([(-.05 + i * .05, .35, .2), (-.05 + i * .05, .4, .17), (-.04 + i * .04, .45, .03), (-.03 + i * .03, .55, .012), (-.02 + i * .02, .9, .012)], .012 if i == 1 else .009), 'rubber' if i != 2 else 'auto_orange')
    tplate(k, (-.08, -.2805, .12), (1, 0, 0), (0, 0, 1), (0, -1, 0), .16, .09)
    k.done('p_robot.body', r)
    colx(r, -.4, .4, -.4, .4, 0, .03); colx(r, -.28, .28, -.28, .28, .03, .45); colx(r, -.1, .1, .27, .34, .1, .24)
    # base: Drehturm (dreht um z)
    b = Kit('base')
    b(CY(.27, .04, (0, 0, BZ + .02), seg=24), 'auto_robot_d', bev=(.006, 1))
    b(dots_z([(.24 * math.cos(2 * PI * i / 16), .24 * math.sin(2 * PI * i / 16)) for i in range(16)], BZ + .0405, .008), 'gun_metal')
    b(loft([ring8((.0, 0, BZ + .04), 'z', .25, .23, .07), ring8((.02, 0, .68), 'z', .23, .21, .06), ring8((.04, 0, .78), 'z', .18, .19, .05)], True, True), 'auto_robot', sharp=50)
    SH = Vector((.1, 0, .88))
    for s in (-1, 1):
        b(CY(.15, .06, (SH.x, s * .155, SH.z), 'Y', seg=22), 'auto_robot', bev=(.008, 1))
        b(BX(SH.x - .15, SH.x + .15, s * .125, s * .185, .7, SH.z), 'auto_robot', bev=(.008, 1))
        b(CY(.07, .012, (SH.x, s * .19, SH.z), 'Y', seg=16), 'frame_dark')
    b(CY(.095, .13, (SH.x, .25, SH.z), 'Y', seg=16), 'gun_metal', bev=(.008, 1)); b(CY(.075, .03, (SH.x, .325, SH.z), 'Y', seg=16), 'frame_dark', bev=(.005, 1))
    b(CY(.075, .22, (-.2, 0, .69), seg=14), 'gun_metal', bev=(.008, 1)); b(CY(.06, .03, (-.2, 0, .815), seg=14), 'frame_dark')
    for z in frange(.6, .78, .045): b(CY(.08, .01, (-.2, 0, z), seg=14), 'gun_metal')
    b(tube([(-.2, .05, .82), (-.17, .14, .86), (-.02, .2, .84), (.02, .24, .8)], .014), 'rubber')
    b(dots_y([(-.06 + i * .03, .6) for i in range(5)], -.2305, .006, .03), 'frame_dark')
    b(dots_y([(.0, .52)], -.236, .05, .012), 'hazard_k')
    base = b.done('p_robot.base', r, pivot=(0, 0, BZ), part='base', axis='z', min=-3.0, max=3.0)
    col(base, .55, .48, .5, (.02, 0, .68))
    # arm1: Oberarm (Schulter, dreht um y)
    a1 = Kit('arm1'); EL = Vector((.1, 0, 1.73))
    a1(CY(.13, .24, SH, 'Y', seg=22), 'auto_robot', bev=(.01, 1))
    a1(loft([ring8((SH.x, 0, .95), 'z', .11, .1, .035), ring8((SH.x, 0, 1.3), 'z', .1, .095, .033), ring8((SH.x, 0, 1.65), 'z', .08, .09, .03)], True, True), 'auto_robot', sharp=50)
    a1(CY(.1, .22, EL, 'Y', seg=20), 'auto_robot', bev=(.008, 1))
    a1(loft([ring8((SH.x, 0, 1.18), 'z', .104, .099, .036), ring8((SH.x, 0, 1.24), 'z', .103, .098, .036)], True, True), 'hazard_k', sharp=50)
    for s in (-1, 1): a1(CY(.06, .01, (SH.x, s * .125, SH.z), 'Y', seg=16), 'auto_robot_d'); a1(CY(.05, .01, (EL.x, s * .114, EL.z), 'Y', seg=16), 'auto_robot_d')
    tplate(a1, (SH.x - .05, -.0965, 1.38), (1, 0, 0), (0, 0, 1), (0, -1, 0), .1, .06)
    pts = [(SH.x - .06, -.13, .98), (SH.x - .1, -.17, 1.2), (SH.x - .1, -.17, 1.45), (SH.x - .06, -.13, 1.66)]
    a1(tube(pts, .022, 8), 'rubber')
    for p_ in pts[1:3]:
        a1(torus(.026, .007, at=p_, seg=10, seg2=4, axis='Z'), 'frame_dark')
        a1(bar(p_, (SH.x - .02, -.09, p_[2]), .02, .012, nh=(0, 0, 1)), 'frame_dark')
    for z in frange(1.02, 1.62, .07): a1(torus(.024, .004, at=(SH.x - .08 - .02 * math.sin((z - .98) / .68 * PI), -.15 - .02 * math.sin((z - .98) / .68 * PI), z), seg=10, seg2=3, axis='Z'), 'frame_dark')
    arm1 = a1.done('p_robot.arm1', base, pivot=tuple(SH), part='arm1', axis='y', len=round(EL.z - SH.z, 3), min=-1.6, max=1.6)
    col(arm1, .22, .22, .82, (SH.x, 0, (SH.z + EL.z) / 2))
    # arm2: Unterarm (Ellenbogen, dreht um y)
    a2 = Kit('arm2'); WR = Vector((.85, 0, 1.73))
    a2(CY(.115, .18, EL, 'Y', seg=22), 'auto_robot', bev=(.01, 1))
    a2(loft([ring8((EL.x, 0, EL.z), 'x', .09, .1, .03), ring8((-.2, 0, EL.z), 'x', .085, .09, .03)], True, True), 'auto_robot', sharp=50)
    for y, z in ((0, EL.z + .06), (-.05, EL.z - .045), (.05, EL.z - .045)):
        a2(CY(.042, .14, (-.27, y, z), 'X', seg=12), 'gun_metal', bev=(.006, 1)); a2(CY(.034, .02, (-.35, y, z), 'X', seg=12), 'frame_dark')
    a2(loft([ring8((EL.x + .08, 0, EL.z), 'x', .085, .09, .03), ring8((.45, 0, EL.z), 'x', .075, .078, .026), ring8((.76, 0, EL.z), 'x', .065, .065, .022)], True, True), 'auto_robot', sharp=50)
    for s in (-1, 1):
        a2(BX(.74, .86, min(s * .062, s * .095), max(s * .062, s * .095), EL.z - .055, EL.z + .055), 'auto_robot_d', bev=(.006, 1))
        a2(CY(.058, .033, (WR.x, s * .0785, WR.z), 'Y', seg=16), 'auto_robot_d', bev=(.005, 1))
        a2(CY(.035, .008, (WR.x, s * .099, WR.z), 'Y', seg=12), 'frame_dark')
    a2(dots_y([(.3 + i * .05, EL.z) for i in range(5)], -.0785, .015, .004), 'hazard_k')
    pts = [(EL.x + .02, .03, EL.z + .1), (.35, .02, EL.z + .1), (.6, .01, EL.z + .085), (.76, 0, EL.z + .07)]
    a2(tube(pts, .016, 8), 'rubber')
    for p_ in pts[1:3]: a2(BX(p_[0] - .015, p_[0] + .015, -.025, .045, EL.z + .065, p_[2] + .02), 'frame_dark')
    arm2 = a2.done('p_robot.arm2', arm1, pivot=tuple(EL), part='arm2', axis='y', len=round(WR.x - EL.x, 3), min=-2.4, max=2.4)
    col(arm2, 1.05, .2, .22, (.27, 0, EL.z))
    # wrist: Handgelenk (dreht um y)
    w = Kit('wrist'); FL = Vector((WR.x, 0, 1.585))
    w(CY(.056, .124, WR, 'Y', seg=16), 'auto_robot', bev=(.006, 1))
    w(CY(.055, .12, (WR.x, 0, 1.64), seg=16), 'auto_robot', bev=(.006, 1))
    w(CY(.065, .015, (WR.x, 0, FL.z + .0075), seg=16), 'frame_dark', bev=(.003, 1))
    w(dots_z([(WR.x + .05 * math.cos(2 * PI * i / 6), .05 * math.sin(2 * PI * i / 6)) for i in range(6)], FL.z + .0005, .005), 'gun_metal')
    w(dots(([(0, 1.66)]), (WR.x, -.0555, 0), (1, 0, 0), (0, 0, 1), (0, -1, 0), .02, .004), 'hazard_k')
    wrist = w.done('p_robot.wrist', arm2, pivot=tuple(WR), part='wrist', axis='y', len=round(WR.z - FL.z, 3), min=-2.0, max=2.0)
    # grip: Parallelgreifer (dreht um z = Werkzeugachse)
    gk = Kit('grip'); TCP = Vector((WR.x, 0, 1.385))
    gk(CY(.06, .02, (WR.x, 0, FL.z - .01), seg=16), 'auto_alu', bev=(.003, 1))
    gk(BX(WR.x - .08, WR.x + .08, -.04, .04, 1.49, 1.575), 'frame_dark', bev=(.008, 1))
    gk(BX(WR.x - .085, WR.x + .085, -.016, .016, 1.48, 1.49), 'auto_alu')
    for s in (-1, 1):
        fx = WR.x + s * .045
        gk(BX(fx - .0125, fx + .0125, -.03, .03, 1.37, 1.49), 'auto_alu', bev=(.003, 1))
        gk(BX(min(fx - s * .0125, fx - s * .019), max(fx - s * .0125, fx - s * .019), -.025, .025, 1.375, 1.44), 'rubber')
        gk(hexbolt((fx, -.031, 1.465), 'Y', .005, .003), 'gun_steel')
        gk(CY(.008, .015, (WR.x + s * .03, .047, 1.54), 'Y', seg=8), 'chrome')
        gk(tube([(WR.x + s * .03, .055, 1.54), (WR.x + s * .03, .07, 1.56), (WR.x + s * .02, .07, 1.6), (WR.x + s * .01, .06, 1.64)], .005), 'auto_blue')
    gk(dots_y([(WR.x, 1.535)], -.0405, .05, .015), 'hazard_y'); gk(dots_y([(WR.x - .055, 1.535)], -.041, .006, .006), 'auto_led_g')
    grip = gk.done('p_robot.grip', wrist, pivot=tuple(FL), part='grip', axis='z', len=round(FL.z - TCP.z, 3), open=.05)
    col(grip, .18, .09, .2, (WR.x, 0, 1.475))
    markp('m_tcp', TCP, grip)
    return r

# ================================================================ p_server
def build_server():
    r = root('p_server', kind='server'); k = Kit('srv')
    k(BX(-.3, .3, -.5, .5, .04, .09), 'frame_dark', bev=(.006, 1))
    for x in (-.24, .24):
        for y in (-.42, .42): k(CY(.03, .025, (x, y, .03), 'X', seg=10), 'rubber'); k(BX(x - .015, x + .015, y - .02, y + .02, .03, .045), 'steel_grey')
    for s in (-1, 1):
        sp = BX(s * .3 - .015, s * .3 + .015, -.48, .48, .09, 1.96)
        recess(sp, (s, 0, 0), .05, .006); k(sp, 'auto_server', bev=(.006, 1))
        k(dots([(y, z) for y in frange(-.35, .35, .07) for z in (1.75, 1.8, 1.85)], (s * .3155, 0, 0), (0, 1, 0), (0, 0, 1), (s, 0, 0), .025, .006), 'frame_dark')
    for x0, x1, z0, z1 in ((-.3, -.255, .09, 1.96), (.255, .3, .09, 1.96), (-.255, .255, 1.925, 1.96), (-.255, .255, .09, .115)):
        k(BX(x0, x1, -.5, -.46, z0, z1), 'auto_server', bev=(.005, 1))
    k(BX(-.255, .255, .4, .46, .09, 1.925), 'frame_dark')
    k(BX(-.285, .285, .46, .48, .09, 1.96), 'auto_server')
    tb = BX(-.3, .3, -.5, .5, 1.96, 2.0); k(tb, 'auto_server', bev=(.008, 2))
    for y in (-.15, .2):
        k(torus(.085, .008, at=(0, y, 2.0), seg=18, seg2=4, axis='Z'), 'frame_dark')
        k(dots_z([(.06 * math.cos(a), y + .06 * math.sin(a)) for a in frange(0, 6.1, .52)] + [(0, y)], 2.0006, .009), 'frame_dark')
    k(BX(-.12, .12, .3, .4, 2.0, 2.004), 'rubber')
    for i, m in enumerate(('auto_blue', 'hazard_y', 'rubber')): k(tube([(-.05 + i * .05, .35, 2.0), (-.05 + i * .05, .36, 2.15), (-.04 + i * .04, .37, 2.35)], .012), m)
    # Rack-Schienen + Einbauten (Höheneinheit 44,5 mm)
    for x in (-.245, .245):
        k(BX(x - .012, x + .012, -.45, -.44, .1, 1.93), 'steel_grey')
        k(dots_y([(x, z) for z in frange(.12, 1.9, .0445)], -.4505, .003, .004), 'frame_dark')
    U = .0445; z = .12
    units = [('ups', 4), ('srv', 2), ('srv', 2), ('srv', 1), ('srv', 1), ('srv', 2), ('blank', 1), ('srv', 2), ('srv', 1), ('srv', 1),
             ('srv', 2), ('nas', 3), ('blank', 1), ('srv', 1), ('srv', 1), ('patch', 1), ('switch', 1), ('srv', 1), ('blank', 2),
             ('srv', 2), ('srv', 2), ('blank', 1), ('srv', 1), ('nas', 3), ('blank', 1)]
    rnd = random.Random(7); led_g, led_b, led_a, port = [], [], [], []
    for i, (kind, n) in enumerate(units):
        h = n * U; z0, z1 = z + .002, z + h - .002; zc = (z0 + z1) / 2; yf = -.455
        if kind == 'blank':
            k(BX(-.24, .24, yf, yf + .02, z0, z1), 'auto_server')
            k(dots_y([(x, zc) for x in frange(-.2, .2, .04)], yf - .0005, .012, .003), 'frame_dark')
        else:
            k(BX(-.235, .235, yf, yf + .3, z0, z1), 'auto_bezel' if kind != 'ups' else 'auto_server', bev=(.002, 1))
            for x in (-.245, .245): k(BX(x - .012, x + .012, yf - .006, yf, z0, z1), 'steel_grey')
            if kind == 'srv':
                bays = [(x, zc) for x in frange(-.17, .1, .045)] if n == 1 else [(x, zc + dz) for x in frange(-.17, .1, .045) for dz in (-.0105, .0105)]
                k(dots_y(bays, yf - .0005, .019, .007 if n == 1 else .0085), 'gun_metal')
                led_g += [(x + .012, zz) for x, zz in bays if rnd.random() < .6]
                (led_b if rnd.random() < .5 else led_a if rnd.random() < .3 else led_g).append((.2, zc))
                k(dots_y([(.16, zc)], yf - .0005, .012, min(.012, h / 2 - .006)), 'frame_dark')
            elif kind == 'ups':
                k(dots_y([(.12, zc + .03)], yf - .0005, .06, .025), 'screen')
                k(dots_y([(x, zc - .035) for x in frange(-.2, .05, .02)], yf - .0005, .006, .02), 'frame_dark'); led_g.append((.2, zc - .03)); led_a.append((.17, zc - .03))
            elif kind == 'nas':
                k(dots_y([(x, zc + dz) for x in frange(-.19, .15, .057) for dz in (-.03, 0, .03)], yf - .0005, .025, .011), 'gun_metal')
                led_b += [(x + .018, zc + dz) for x in frange(-.19, .15, .057) for dz in (-.03, 0, .03) if rnd.random() < .7]
            elif kind in ('patch', 'switch'):
                pts = [(x, zc) for x in frange(-.2, .17, .0155)]; port += pts
                if kind == 'switch': led_g += [(x, zc + .013) for x, _ in pts if rnd.random() < .7]
        z += h
    k(dots_y(port, -.4555, .0055, .005), 'frame_dark')
    k(dots_y(led_g, -.4565, .0028), 'auto_led_g'); k(dots_y(led_b, -.4565, .0028), 'auto_led_b'); k(dots_y(led_a, -.4565, .0028), 'auto_led_a')
    zp = .12 + U * sum(n for _, n in units[:15]) + U / 2; zs = zp + U
    for x0, m in ((-.19, 'auto_blue'), (-.144, 'hazard_y'), (-.097, 'auto_blue'), (-.035, 'sign_red'), (.011, 'auto_blue'), (.073, 'auto_blue'), (.12, 'paint_w')):
        x1 = x0 + .0155
        k(tube([(x0, -.458, zp), (x0, -.474, zp - .006), (x0 + .006, -.486, (zp + zs) / 2), (x1, -.474, zs + .006), (x1, -.458, zs)], .0032, 5), m)
    tplate(k, (.3155, -.42, .3), (0, 1, 0), (0, 0, 1), (1, 0, 0), .14, .08)
    warn(k, (.3155, -.25, .25), (0, 1, 0), (0, 0, 1), (1, 0, 0), .08)
    k(dots_y([(-.2 + i * .05, 1.985) for i in range(3)], -.5005, .006, .004), 'auto_led_g')
    # Monitor am Schwenkarm (rechts) mit Tastaturablage
    k(BX(.315, .33, -.3, -.14, 1.25, 1.45), 'steel_grey', bev=(.003, 1))
    k(rod((.33, -.22, 1.35), (.47, -.4, 1.35), .016, 8), 'steel_grey'); k(rod((.47, -.4, 1.35), (.52, -.58, 1.3), .016, 8), 'steel_grey')
    for p_ in ((.33, -.22, 1.35), (.47, -.4, 1.35)): k(CY(.024, .05, p_, seg=10), 'frame_dark')
    k(BX(.5, .54, -.62, -.58, 1.24, 1.32), 'frame_dark', bev=(.004, 1))
    k(BX(.3, .74, -.66, -.62, 1.11, 1.43), 'frame_dark', bev=(.008, 1))
    k(dots_y([(.7, 1.125)], -.6605, .006, .003), 'auto_led_b')
    k(BX(.3, .72, -.8, -.6, 1.0, 1.015), 'steel_grey', bev=(.003, 1))
    k(BX(.33, .69, -.79, -.64, 1.015, 1.03), 'frame_dark', bev=(.003, 1))
    k(dots_z([(x, y) for x in frange(.35, .67, .022) for y in frange(-.77, -.68, .022)], 1.0305, .008), 'auto_mach_d')
    k(rod((.51, -.6, 1.01), (.51, -.58, 1.24), .012, 6), 'steel_grey')
    k(tube([(.52, -.6, 1.2), (.4, -.5, 1.15), (.33, -.4, 1.1), (.31, -.3, .9)], .006), 'rubber')
    k.done('p_server.body', r)
    sk = Kit('scr'); sk(BX(.315, .725, -.664, -.66, 1.13, 1.415), 'screen'); sk.done('p_server.screen', r)
    mark('m_screen', (.52, -.665, 1.27), r)
    # Glastür (Scharnier links)
    d = Kit('door'); DY = -.51
    for x0, x1, z0, z1 in ((-.3, .3, .1, .14), (-.3, .3, 1.91, 1.95), (-.3, -.26, .14, 1.91), (.26, .3, .14, 1.91)):
        d(BX(x0, x1, DY - .015, DY + .01, z0, z1), 'auto_server', bev=(.004, 1))
    d(BX(-.26, .26, DY - .006, DY + .002, .14, 1.91), 'glass')
    d(BX(.265, .285, DY - .045, DY - .015, .9, 1.15), 'chrome', bev=(.004, 1)); d(CY(.01, .01, (.275, DY - .05, 1.12), 'Y', seg=8), 'gun_metal')
    for z in (.3, 1.75): d(CY(.012, .06, (-.3, DY, z), seg=8), 'chrome')
    door = d.done('p_server.door', r, pivot=(-.3, DY, 0), part='door', hinge='left', axis='z', open=-1.9)
    col(door, .6, .03, 1.85, (0, DY, 1.025))
    colx(r, -.3, .3, -.5, .5, 0, 2.0); colx(r, .3, .74, -.8, -.58, 1.0, 1.43)
    return r

# ================================================================ p_air
def build_air():
    r = root('p_air', kind='air'); k = Kit('air')
    TZ, TR, TX0, TX1 = .32, .19, -.46, .22
    k(CY(TR, TX1 - TX0, ((TX0 + TX1) / 2, 0, TZ), 'X', seg=22), 'auto_tank')
    for x, s in ((TX0, -1), (TX1, 1)):
        dm = dome(TR, seg=22, rings=4, h=.08); R(dm, s * PI / 2, 'Y'); k(move(dm, (x, 0, TZ)), 'auto_tank')
        k(torus(TR, .006, at=(x, 0, TZ), seg=22, seg2=4, axis='X'), 'auto_tank')
    tplate(k, (-.3, -.195, .27), (1, 0, 0), (0, 0, 1), (0, -1, 0), .14, .08)
    k(BX(-.12, .02, -.2, -.19, .26, .3), 'paint_w')
    for i in range(3): k(BX(-.11, .01 - i * .03, -.2015, -.2005, .27 + i * .01, .275 + i * .01), 'frame_dark')
    # Füße vorn, Räder hinten, Schiebebügel
    k(BX(.08, .2, -.21, .21, .1, .16), 'frame_dark', bev=(.006, 1))
    for y in (-.17, .17): k(BX(.1, .18, y - .04, y + .04, 0, .1), 'rubber', bev=(.01, 2))
    k(BX(-.42, -.32, -.2, .2, .1, .16), 'frame_dark', bev=(.006, 1))
    k(CY(.012, .56, (-.38, 0, .1), 'Y', seg=8), 'gun_steel')
    for y in (-.25, .25):
        k(CY(.1, .055, (-.38, y, .1), 'Y', seg=18), 'tire', bev=(.012, 2)); k(CY(.055, .06, (-.38, y, .1), 'Y', seg=12), 'auto_orange')
        k(CY(.022, .07, (-.38, y, .1), 'Y', seg=8), 'gun_steel')
        k(BX(-.4, -.36, y * .8 - .01, y * .8 + .01, .1, .2), 'frame_dark')
    for y in (-.15, .15): k(tube([(-.44, y, .45), (-.55, y, .62), (-.6, y, .88)], .014, 8), 'frame_dark')
    k(CY(.014, .34, (-.6, 0, .88), 'Y', seg=8), 'frame_dark'); k(CY(.02, .2, (-.6, 0, .88), 'Y', seg=10), 'rubber', bev=(.004, 1))
    k(CY(.012, .03, (-.12, 0, TZ - TR - .01), seg=8), 'brass'); k(CY(.02, .012, (-.12, 0, TZ - TR - .03), seg=8), 'auto_orange')
    # Aggregat oben: Grundplatte, V2-Pumpe mit Kühlrippen, Motor, Lüfterschutz
    k(BX(-.36, .2, -.17, .17, .5, .525), 'frame_dark', bev=(.004, 1))
    k(BX(-.33, -.13, -.1, .1, .525, .66), 'gun_metal', bev=(.012, 2))
    for s in (-1, 1):
        cx = -.23 + s * .055; ang = s * .3
        parts = [(CY(.05, .16, (0, 0, .08), seg=12), 'gun_metal')] + [(CY(.066, .008, (0, 0, z), seg=12), 'gun_metal') for z in frange(.03, .14, .025)]
        parts += [(CY(.058, .03, (0, 0, .175), seg=12), 'steel_grey'), (BX(-.03, .03, -.03, .03, .19, .21), 'steel_grey')]
        for bm_, m in parts: k(move(R(bm_, ang, 'Y'), (cx, 0, .63)), m, bev=None)
    k(CY(.08, .22, (.04, 0, .62), 'X', seg=16), 'auto_motor', bev=(.008, 1))
    for i in range(8):
        a = 2 * PI * i / 8; k(move(R(BX(-.1, .1, -.006, .006, .08, .095), a, 'X'), (.04, 0, .62)), 'auto_motor')
    k(CY(.083, .04, (.17, 0, .62), 'X', seg=16), 'frame_dark', bev=(.006, 1))
    k(dots([(y, z) for y in frange(-.05, .05, .025) for z in frange(.57, .67, .025)], (.1905, 0, 0), (0, 1, 0), (0, 0, 1), (1, 0, 0), .007), 'rubber')
    k(BX(-.02, .08, -.11, -.07, .62, .7), 'auto_motor', bev=(.005, 1))
    # Schwungradschutz (orange) mit Lüftungsschlitzen
    k(CY(.13, .045, (-.23, -.14, .62), 'Y', seg=20), 'auto_orange', bev=(.006, 1))
    k(dots_y([(-.23 + .08 * math.cos(a), .62 + .08 * math.sin(a)) for a in frange(0, 6.1, .52)], -.1631, .008, .02), 'frame_dark')
    warn(k, (-.23, -.1633, .67), (1, 0, 0), (0, 0, 1), (0, -1, 0), .05)
    # Druckschalter, Manometer, Druckminderer, Schnellkupplung, Sicherheitsventil
    k(CY(.018, .14, (.12, -.02, .58), seg=8), 'brass')
    k(BX(.07, .2, -.07, .05, .62, .74), 'auto_mach', bev=(.008, 1)); k(CY(.022, .03, (.13, -.01, .755), seg=10), 'sign_red', bev=(.004, 1))
    k(BX(.06, .22, -.12, -.07, .56, .64), 'gun_metal', bev=(.005, 1))
    for x in (.095, .185):
        k(CY(.032, .02, (x, -.13, .66), 'Y', seg=16), 'chrome'); k(CY(.027, .004, (x, -.141, .66), 'Y', seg=16), 'paint_w')
        k(bar((x, -.1435, .66), (x + .012, -.1435, .68), .004, .001), 'sign_red'); k(CY(.008, .02, (x, -.12, .63), seg=6), 'brass')
    k(CY(.022, .04, (.14, -.09, .52), seg=10), 'rubber')
    k(CY(.014, .04, (.14, -.14, .58), 'Y', seg=8), 'brass'); k(CY(.018, .02, (.14, -.17, .58), 'Y', seg=8), 'chrome')
    k(CY(.012, .05, (-.05, .1, .55), seg=8), 'brass'); k(torus(.018, .004, at=(-.05, .1, .58), seg=8, seg2=4, axis='Z'), 'brass')
    # Schlauchtrommel auf Gestell (+x)
    RX, RZ = .62, .42
    k(BX(.42, .82, -.22, .22, 0, .03), 'frame_dark', bev=(.006, 1))
    for s in (-1, 1):
        k(plate([(-.16, 0), (.16, 0), (.04, .48), (-.04, .48)], (RX, s * .17, .03), (1, 0, 0), (0, 0, 1), (0, s, 0), .015), 'steel_blue', bev=(.003, 1))
        k(CY(.035, .02, (RX, s * .19, RZ), 'Y', seg=12), 'gun_metal')
    k(CY(.07, .3, (RX, 0, RZ), 'Y', seg=14), 'steel_grey')
    for y in (-.145, .145): k(CY(.2, .012, (RX, y, RZ), 'Y', seg=24), 'auto_orange', bev=(.003, 1))
    for y in frange(-.12, .121, .03): k(torus(.095, .013, at=(RX, y, RZ), seg=16, seg2=5, axis='Y'), 'auto_hose')
    for y in frange(-.105, .106, .03): k(torus(.12, .013, at=(RX, y, RZ), seg=16, seg2=5, axis='Y'), 'auto_hose')
    k(rod((RX, .2, RZ), (RX, .26, RZ), .01, 6), 'gun_steel'); k(bar((RX, .26, RZ), (RX + .14, .26, RZ + .05), .025, .012), 'frame_dark')
    k(CY(.014, .07, (RX + .14, .3, RZ + .05), 'Y', seg=8), 'rubber')
    k(tube(sag((.14, -.2, .58), (RX - .02, -.24, RZ), .1, 8), .011, 6), 'auto_hose')
    k(CY(.03, .05, (RX, -.215, RZ), 'Y', seg=10), 'gun_metal')
    # Werkzeughalter mit Druckluftschrauber
    k(BX(.78, .84, -.08, .08, .42, .6), 'frame_dark', bev=(.005, 1)); k(bar((RX + .03, .17, .5), (.8, .06, .5), .03, .01, nh=(0, 0, 1)), 'frame_dark')
    TX = Vector((.86, 0, .56))
    k(BX(TX.x - .02, TX.x + .025, -.03, .03, .44, .58), 'rubber', bev=(.008, 2))
    k(BX(TX.x - .025, TX.x + .03, -.035, .035, .58, .64), 'auto_orange', bev=(.01, 2))
    k(CY(.03, .12, (TX.x + .005, 0, .7), seg=12), 'auto_orange', bev=(.006, 1)); k(CY(.012, .06, (TX.x + .005, 0, .78), seg=6), 'gun_steel')
    k(BX(TX.x + .025, TX.x + .035, -.008, .008, .54, .57), 'frame_dark')
    k(tube([(RX, -.02, RZ + .135), (RX + .1, -.03, RZ + .2), (TX.x - .06, -.04, .4), (TX.x, -.02, .43)], .01, 6), 'auto_hose')
    k.done('p_air.body', r)
    mark('m_tool', (TX.x + .005, 0, .6), r); mark('m_reel', (RX, 0, RZ), r)
    colx(r, -.5, .3, -.27, .27, 0, .52); colx(r, -.36, .24, -.18, .18, .52, .86); colx(r, -.64, -.5, -.18, .18, .45, .92)
    colx(r, .42, .82, -.22, .22, 0, .63); colx(r, .78, .9, -.08, .08, .42, .76)
    return r

# ================================================================ p_jig
def build_jig():
    r = root('p_jig', kind='jig'); k = Kit('jig'); T = .86
    for x in (-.52, .52):
        for y in (-.22, .22):
            k(BX(x - .04, x + .04, y - .04, y + .04, .145, .155), 'steel_grey', bev=(.002, 1))
            for s in (-1, 1): k(BX(x - .025, x + .025, y + s * .022 - .004, y + s * .022 + .004, .06, .145), 'steel_grey')
            k(CY(.058, .03, (x, y, .06), 'Y', seg=14), 'tire', bev=(.006, 1)); k(CY(.03, .034, (x, y, .06), 'Y', seg=10), 'auto_orange')
            if x < 0: k(BX(x + .03, x + .07, y - .02, y + .02, .1, .12), 'auto_red', bev=(.004, 1))
    for x in (-.56, .56):
        for y in (-.26, .26): k(BX(x - .02, x + .02, y - .02, y + .02, .155, T - .04), 'steel_blue', bev=(.004, 1))
    k(BX(-.59, .59, -.29, .29, .2, .23), 'steel_blue', bev=(.006, 1))
    for y in (-.29, .29): k(BX(-.59, .59, y - .006, y + .006, .23, .27), 'steel_blue', bev=(.003, 1))
    k(BX(-.6, .6, -.3, .3, T - .04, T), 'steel_blue', bev=(.01, 2))
    # Schublade, Handgriff
    k(BX(.05, .5, -.302, -.29, T - .12, T - .045), 'steel_grey', bev=(.004, 1)); k(rod((.2, -.31, T - .08), (.35, -.31, T - .08), .006, 6), 'chrome')
    k(BX(.22, .33, -.3025, -.3015, T - .065, T - .05), 'paper')
    for y in (-.22, .22): k(tube([(-.6, y, T - .02), (-.66, y, T + .04), (-.68, y, 1.05)], .013, 8), 'frame_dark')
    k(CY(.013, .46, (-.68, 0, 1.05), 'Y', seg=8), 'frame_dark'); k(CY(.019, .3, (-.68, 0, 1.05), 'Y', seg=10), 'rubber', bev=(.004, 1))
    # Lehre: Grundplatte mit Nuten, Prismen, Spanner, Referenzschiene, Messuhr
    k(BX(-.45, .45, -.2, .2, T, T + .03), 'auto_alu', bev=(.004, 1))
    k(dots_z([(0, y) for y in (-.12, .0, .12)], T + .0305, .43, .006), 'frame_dark')
    k(dots_y([(x, T + .015) for x in frange(-.43, .43, .02)], -.2005, .001, .006), 'frame_dark')
    k(dots_y([(x, T + .012) for x in frange(-.4, .4, .1)], -.2006, .0012, .011), 'frame_dark')
    for x in (-.25, .25):
        k(plate([(-.08, T + .03), (.08, T + .03), (.08, T + .1), (.035, T + .1), (0, T + .065), (-.035, T + .1), (-.08, T + .1)],
                (x - .035, 0, 0), (0, 1, 0), (0, 0, 1), (1, 0, 0), .07), 'auto_orange', bev=(.003, 1))
        for s in (-1, 1): k(bar((x, s * .035, T + .1), (x, 0, T + .065), .066, .004, nh=(0, -s, 1)), 'rubber')
        for y in (-.06, .06): k(hexbolt((x, y, T + .1), 'Z', .007, .003), 'gun_steel')
        # Kniehebelspanner
        cx = x + .08; k(BX(cx - .025, cx + .025, .09, .15, T + .03, T + .05), 'steel_grey', bev=(.004, 1))
        k(bar((cx, .12, T + .05), (cx, .06, T + .14), .02, .012, nh=(1, 0, 0)), 'steel_grey')
        k(bar((cx, .06, T + .14), (cx - .07, .02, T + .14), .02, .012, nh=(0, 0, 1)), 'steel_grey')
        k(CY(.006, .05, (cx - .07, .02, T + .11), seg=6), 'gun_steel'); k(CY(.012, .012, (cx - .07, .02, T + .083), seg=8), 'rubber')
        k(bar((cx, .12, T + .06), (cx + .02, .2, T + .2), .022, .016, nh=(1, 0, 0)), 'sign_red', bev=(.004, 1))
    k(BX(-.4, .4, .16, .19, T + .03, T + .2), 'auto_alu', bev=(.004, 1))
    k(BX(-.36, .36, .155, .195, T + .2, T + .215), 'gun_black', bev=(.002, 1))
    k(dots_z([(x, .175) for x in frange(-.34, .34, .02)], T + .2155, .004, .018), 'gun_metal')
    k(dots_y([(x, T + .14) for x in frange(-.38, .38, .02)], .1595, .001, .006), 'frame_dark')
    k(BX(-.2, -.1, .15, .2, T + .215, T + .24), 'gun_black', bev=(.004, 1)); k(CY(.022, .1, (-.15, .175, T + .27), 'X', seg=12), 'gun_black', bev=(.004, 1))
    k(CY(.019, .004, (-.2, .175, T + .27), 'X', seg=12), 'lens_red')
    k(BX(.12, .2, .15, .2, T + .215, T + .235), 'gun_black'); k(CY(.018, .12, (.2, .175, T + .255), 'X', seg=10), 'gun_black', bev=(.004, 1))
    k(CY(.016, .004, (.26, .175, T + .255), 'X', seg=10), 'paper')
    # Messuhr auf Stativ
    k(CY(.025, .03, (.38, -.13, T + .03), seg=10), 'frame_dark'); k(rod((.38, -.13, T + .06), (.38, -.13, T + .3), .007, 6), 'chrome')
    k(rod((.38, -.13, T + .28), (.22, -.06, T + .28), .006, 6), 'chrome')
    k(CY(.032, .018, (.2, -.06, T + .26), 'Y', seg=16), 'chrome'); k(CY(.028, .002, (.2, -.07, T + .26), 'Y', seg=16), 'paint_w')
    k(bar((.2, -.0715, T + .26), (.212, -.0715, T + .282), .003, .001), 'sign_red'); k(CY(.004, .07, (.2, -.06, T + .2), seg=6), 'gun_steel')
    # Unterboden: Kleinteilekästen, Mod-Karton
    for i in range(3):
        bm = BX(-.5 + i * .17, -.36 + i * .17, -.2, .05, .23, .31); recess(bm, (0, 0, 1), .01, .065); k(bm, 'auto_blue', bev=(.004, 1))
        k(BX(-.47 + i * .17, -.39 + i * .17, -.2015, -.2005, .26, .29), 'paper')
    k(BX(.05, .45, -.18, .2, .23, .38), 'cardboard', bev=(.006, 1)); k(BX(.05, .45, -.005, .005, .38, .382), 'cardboard_d')
    k(BX(.15, .3, -.181, -.18, .26, .33), 'paper')
    tplate(k, (-.5, -.3005, T - .037), (1, 0, 0), (0, 0, 1), (0, -1, 0), .11, .034)
    k.done('p_jig.body', r)
    mark('m_jig', (0, 0, T + .07), r); mark('m_grip', (-.68, 0, 1.05), r)
    colx(r, -.6, .6, -.3, .3, 0, T); colx(r, -.45, .45, -.2, .2, T, T + .065); colx(r, -.4, .4, .15, .2, T + .065, T + .215)
    colx(r, -.7, -.6, -.25, .25, T - .05, 1.08)
    return r

# ================================================================ p_hrack
HL = [.15, 1.45, 2.75, 4.05]; HC = [-.64, .64]
def build_hrack():
    r = root('p_hrack', kind='hrack', w=2.8, d=1.1, h=5.2, levels=4, places=2); k = Kit('hrack'); H = 5.2
    UX, UY = [-1.36, 1.36], [-.5, .5]
    for x in UX:
        for y in UY:
            k(BX(x - .045, x + .045, y - .035, y + .035, .01, H), 'steel_blue', bev=(.006, 1))
            k(BX(x - .08, x + .08, y - .07, y + .07, 0, .012), 'steel_grey', bev=(.003, 1))
            k(dots_z([(x - .055, y - .045), (x + .055, y + .045)], .0125, .012), 'gun_steel')
            ny = -1 if y < 0 else 1
            k(dots([(z, s * .02) for z in frange(.3, H - .1, .075) for s in (-1, 1)], (x, y + ny * .0355, 0), (0, 0, 1), (1, 0, 0), (0, ny, 0), .012, .005), 'frame_dark')
            k(BX(x - .046, x + .046, y - .036, y + .036, H - .01, H + .005), 'rubber')
        zs = [.12, .7, 1.3, 1.9, 2.5, 3.1, 3.7, 4.3, 4.9, 5.1]
        for z in (.12, 5.1): k(BX(x - .02, x + .02, -.465, .465, z, z + .035), 'steel_blue')
        for i in range(len(zs) - 1):
            y0, y1 = (-.465, .465) if i % 2 == 0 else (.465, -.465)
            k(bar((x, y0, zs[i] + .03), (x, y1, zs[i + 1]), .03, .02, nh=(1, 0, 0)), 'steel_blue')
        # Anfahrschutz vorn
        g = BX(x - .07, x + .07, -.6, -.46, 0, .42); recess(g, (0, 0, 1), .025, .2); k(g, 'hazard_y', bev=(.01, 2))
        hazard(k, (x - .07, -.601, .02), (1, 0, 0), (0, 0, 1), (0, -1, 0), .14, .38, .05, base=False)
        k(dots_z([(x - .05, -.58), (x + .05, -.48)], .0005, .01), 'gun_steel')
    for li, L in enumerate(HL):
        for y in UY:
            ny = -1 if y < 0 else 1
            k(BX(-1.315, 1.315, y - .025, y + .025, L - .12, L), 'auto_orange', bev=(.008, 1))
            for x in (-1.315, 1.315):
                k(BX(x - .005 if x > 0 else x - .002, x + .002 if x > 0 else x + .005, y - .035, y + .035, L - .14, L + .01), 'steel_grey')
                k(hexbolt((x - .03 * (1 if x > 0 else -1), y + ny * .0255, L - .06), 'Y', .007, .003), 'gun_steel')
        for c in HC:
            for dx in (-.45, 0, .45): k(BX(c + dx - .02, c + dx + .02, -.475, .475, L, L + .03), 'auto_galv')
            # Fach-Etikett mit Strichcode + Ebenen-Nummer
            k(BX(c - .3, c - .14, -.5255, -.5252 - .0003, L - .1, L - .03), 'paper')
            k(dots_y([(c - .29 + i * .012, L - .06) for i in range(10) if i % 3 != 1], -.5265, .003, .018), 'frame_dark')
            k(dots_y([(c - .17 + j * .012, L - .06) for j in range(li + 1)], -.5265, .003, .022), 'sign_red')
            markp(f'pal_{li}_{HC.index(c)}', (c, 0, L + .03), r, w=1.2, d=.8)
        if L > 1: k(BX(-1.315, 1.315, .515, .54, L + .55, L + .6), 'steel_blue')
    # Traglastschild
    k(BX(-1.4055, -1.4045, -.16, .16, 1.55, 1.85), 'sign_y')
    k(BX(-1.407, -1.406, -.14, .14, 1.8, 1.83), 'hazard_k')
    for i in range(4): k(BX(-1.407, -1.406, -.12, .12 - i * .03, 1.6 + i * .045, 1.615 + i * .045), 'hazard_k')
    for y in (-.14, .14): k(hexbolt((-1.408, y, 1.82), 'X', .006, .004), 'chrome')
    k(BX(-1.41, -1.405, -.04, .04, 1.55, 1.6), 'auto_plate')
    k.done('p_hrack.body', r)
    for li, L in enumerate(HL):
        for c in HC: colx(r, c - .62, c + .62, -.53, .53, L - .12, L + .03)
    for x in UX:
        for y in UY: colx(r, x - .045, x + .045, y - .035, y + .035, 0, H)
    for x in UX: colx(r, x - .07, x + .07, -.6, -.46, 0, .42)
    return r

# ================================================================ p_pallet
def build_pallet():
    r = root('p_pallet', kind='pallet', w=1.2, d=.8, h=.144); k = Kit('pal')
    BXs, BYs = [-.5275, 0, .5275], [-.3275, 0, .3275]
    for i, y in enumerate(BYs):
        k(BX(-.6, .6, y - (.05 if i != 1 else .0725), y + (.05 if i != 1 else .0725), 0, .022), 'auto_wood_d', bev=(.004, 1))
    for i, x in enumerate(BXs):
        for j, y in enumerate(BYs):
            hx = .0725 if i == 1 else .0725; hy = .05 if j != 1 else .0725
            k(BX(x - hx, x + hx, y - hy, y + hy, .022, .1), 'auto_wood' if (i + j) % 2 else 'auto_wood_d', bev=(.005, 1))
        k(BX(x - .0725, x + .0725, -.4, .4, .1, .122), 'auto_wood', bev=(.004, 1))
    ws = [.145, .1, .145, .1, .145]; gap = (.8 - sum(ws)) / 4; y = -.4
    for i, w in enumerate(ws):
        k(BX(-.6, .6, y, y + w, .122, .144), 'auto_wood' if i % 2 == 0 else 'auto_wood_d', bev=(.004, 1)); y += w + gap
    nails = []; y = -.4
    for w in ws:
        for x in BXs: nails += [(x - .03, y + w / 2), (x + .03, y + w / 2)]
        y += w + gap
    k(dots_z(nails, .1442, .004), 'gun_metal')
    for x in (-.5275, .5275):
        k(dots_y([(x, .061)], -.4002, .045, .022), 'frame_dark'); k(dots_y([(x, .061)], -.4006, .036, .016), 'auto_wood')
        k(dots_y([(x - .02, .061), (x, .061), (x + .02, .061)], -.401, .005, .008), 'frame_dark')
    k(dots_y([(0, .061)], -.4002, .05, .012), 'frame_dark')
    k.done('p_pallet.body', r)
    colx(r, -.6, .6, -.4, .4, .1, .144)
    for x in BXs:
        for j, y in enumerate(BYs): colx(r, x - .0725, x + .0725, y - (.05 if j != 1 else .0725), y + (.05 if j != 1 else .0725), 0, .1)
    mark('m_top', (0, 0, .144), r)
    return r

# ================================================================ p_fence
def build_fence():
    r = root('p_fence', kind='fence', w=2.4, h=2.0); k = Kit('fence'); XT = 1.12
    for s in (-1, 1):
        k(CY(.021, 1.93, (s * XT, 0, .08 + .965), seg=8), 'auto_galv')
        f = BX(s * .92, s * 1.2, -.1, .1, 0, .14); f = jitter(f, .003, seed=3 + s); k(f, 'auto_concrete', bev=(.012, 2))
        k(dots_z([(s * XT, 0), (s * 1.0, 0)], .1415, .022), 'frame_dark')
        for z in (.6, 1.45):
            k(torus(.026, .006, at=(s * XT, 0, z), seg=10, seg2=4, axis='Z'), 'gun_steel')
            k(BX(min(s * (XT + .02), s * (XT + .07)), max(s * (XT + .02), s * (XT + .07)), -.008, .008, z - .02, z + .02), 'gun_steel')
            k(hexbolt((s * (XT + .055), 0, z), 'Y', .008, .03), 'gun_steel')
    for z in (.2, 1.97): k(CY(.021, 2 * XT, (0, 0, z), 'X', seg=8), 'auto_galv')
    for x in frange(-1.07, 1.071, .1): k(BX(x - .002, x + .002, -.002, .002, .2, 1.97), 'auto_galv')
    for z in frange(.45, 1.71, .25): k(BX(-XT, XT, -.002, .002, z - .002, z + .002), 'auto_galv')
    # Plane mit Warnbändern und Text auf beiden Seiten
    PX, Z0, Z1 = 1.06, .5, 1.6; yb = -.012
    k(BX(-PX, PX, yb - .003, yb, Z0, Z1), 'auto_banner')
    for side in (-1, 1):
        yy = yb - .003 if side < 0 else yb
        u = (1, 0, 0) if side < 0 else (-1, 0, 0); ox = -PX if side < 0 else PX
        hazard(k, (ox, yy, Z1 - .09), u, (0, 0, 1), (0, side, 0), 2 * PX, .07, .07, t=.0008)
        hazard(k, (ox, yy, Z0 + .02), u, (0, 0, 1), (0, side, 0), 2 * PX, .07, .07, t=.0008)
        for txt, wdt, zb, m in (('KEEP OUT', 1.5, 1.08, 'sign_red'), ('· COMING SOON ·', 1.4, .7, 'hazard_k')):
            tb = text_mesh(txt, wdt, .0008)
            if side > 0: R(tb, PI, 'Z')
            k(move(tb, (0, yy + side * .0002 + (0 if side > 0 else -.0008), zb)), m)
    for x, z in ((-1.0, Z1 - .04), (1.0, Z1 - .04), (0, Z1 - .04), (-1.0, Z0 + .04), (1.0, Z0 + .04), (0, Z0 + .04)):
        k(torus(.012, .004, at=(x, yb - .0035, z), seg=8, seg2=4, axis='Y'), 'gun_steel')
        k(tube([(x, yb - .004, z), (x, -.005, z + (.06 if z > 1 else -.06)), (x + .006, .004, z + (.07 if z > 1 else -.07)), (x + .012, -.004, z + (.07 if z > 1 else -.07))], .003, 4), 'rubber')
    k.done('p_fence.body', r)
    colx(r, -1.14, 1.14, -.03, .03, .14, 2.0)
    for s in (-1, 1): colx(r, min(s * .92, s * 1.2), max(s * .92, s * 1.2), -.1, .1, 0, .14)
    return r

# ================================================================ p_sign_locked
def build_sign():
    r = root('p_sign_locked', kind='sign_locked'); k = Kit('sign')
    k(CY(.22, .035, (0, 0, .0175), seg=22), 'rubber', bev=(.008, 1)); k(CY(.16, .03, (0, 0, .05), seg=20), 'frame_dark', bev=(.006, 1))
    for i in range(3): a = 2 * PI * i / 3 + .5; k(hexbolt((.12 * math.cos(a), .12 * math.sin(a), .07), 'Z', .012, .01), 'gun_steel')
    PY = .04
    k(CY(.025, 1.4, (0, PY, .065 + .7), seg=10), 'steel_grey'); k(CY(.027, .01, (0, PY, 1.47), seg=10), 'rubber')
    for z in (1.0, 1.4):
        k(torus(.03, .006, at=(0, PY, z), seg=10, seg2=4, axis='Z'), 'gun_steel'); k(BX(-.04, .04, .02, .03, z - .025, z + .025), 'gun_steel')
    bd = BX(-.32, .32, -.006, .02, .88, 1.52); recess(bd, (0, -1, 0), .03, .004); k(bd, 'frame_dark', bev=(.008, 2))
    k(BX(-.29, .29, -.004, .0, .91, 1.49), 'sign_y')
    hazard(k, (-.29, -.0042, 1.43), (1, 0, 0), (0, 0, 1), (0, -1, 0), .58, .06, .045, t=.001)
    # Schloss-Symbol
    k(BX(-.085, .085, -.022, -.004, 1.13, 1.29), 'hazard_k', bev=(.012, 2))
    k(tube([(-.055, -.013, 1.28), (-.055, -.013, 1.33)] + [(-.055 * math.cos(a), -.013, 1.33 + .055 * math.sin(a)) for a in frange(.3, 2.9, .4)] + [(.055, -.013, 1.33), (.055, -.013, 1.28)], .014, 8), 'hazard_k')
    k(CY(.018, .004, (0, -.024, 1.225), 'Y', seg=12), 'sign_y'); k(BX(-.008, .008, -.0262, -.0222, 1.17, 1.22), 'sign_y')
    # leeres Preisfeld
    k(BX(-.25, .25, -.008, -.004, .92, 1.09), 'frame_dark', bev=(.002, 1))
    k(BX(-.24, .24, -.0095, -.008, .93, 1.08), 'paint_w')
    k.done('p_sign_locked.body', r)
    mark('m_label', (0, -.0096, 1.005), r, w=.48, h=.15)
    colx(r, -.22, .22, -.22, .22, 0, .08); colx(r, -.03, .03, .01, .07, .08, .88); colx(r, -.32, .32, -.01, .03, .88, 1.52)
    return r

# ================================================================ Bau, Prüfung, Export, Vorschau
clear_scene()
BUILD = [build_belt, build_belt_end, build_sorter, build_assembler, build_robot, build_server, build_air, build_jig, build_hrack,
         build_pallet, build_fence, build_sign]
roots = [b() for b in BUILD]
bpy.context.view_layer.update()

REQ = {
    'p_belt': ['p_belt.band', 'm_in', 'm_out'], 'p_belt_end': ['p_belt_end.band', 'm_in', 'm_out'],
    'p_sorter': ['p_sorter.band', 'p_sorter.gate', 'p_sorter.gate.col_0', 'p_sorter.screen', 'm_in', 'm_out', 'm_side', 'm_screen'],
    'p_assembler': ['p_assembler.press', 'p_assembler.beacon', 'm_in', 'm_out'],
    'p_robot': ['p_robot.base', 'p_robot.arm1', 'p_robot.arm2', 'p_robot.wrist', 'p_robot.grip', 'm_tcp'],
    'p_server': ['p_server.screen', 'p_server.door', 'p_server.door.col_0', 'm_screen'], 'p_air': ['m_tool'], 'p_jig': ['m_jig'],
    'p_hrack': [f'pal_{a}_{b}' for a in range(4) for b in range(2)], 'p_pallet': [], 'p_fence': [], 'p_sign_locked': ['m_label'],
}
MINCOL = {'p_belt': 4, 'p_belt_end': 6, 'p_sorter': 10, 'p_assembler': 9, 'p_robot': 3, 'p_server': 2, 'p_air': 5, 'p_jig': 4,
          'p_hrack': 14, 'p_pallet': 10, 'p_fence': 3, 'p_sign_locked': 3}
PARTS = {'p_belt.band': ('band', 'x'), 'p_belt_end.band': ('band', 'x'), 'p_sorter.band': ('band', 'x'), 'p_sorter.gate': ('gate', 'z'),
         'p_assembler.press': ('press', 'z'), 'p_assembler.beacon': ('beacon', 'z'), 'p_robot.base': ('base', 'z'),
         'p_robot.arm1': ('arm1', 'y'), 'p_robot.arm2': ('arm2', 'y'), 'p_robot.wrist': ('wrist', 'y'), 'p_robot.grip': ('grip', 'z'),
         'p_server.door': ('door', 'z')}
BUDGET = {'p_belt': 2500, 'p_belt_end': 2500, 'p_pallet': 1000}

def tris_of(r): return sum(len(p.vertices) - 2 for o in _desc(r) if o.type == 'MESH' and not o.get('col') for p in o.data.polygons)

def check():
    bad = []
    for r in roots:
        import re
        names = {re.sub(r'\.\d\d\d$', '', o.name): o for o in _desc(r)}   # Blender-Suffix .001 schneidet das Spiel ab (markName)
        for n in REQ[r.name]:
            if n not in names: bad.append(f'{r.name}: fehlt {n}')
        cols = [o for o in names.values() if o.get('col')]
        if len([o for o in cols if o.parent == r]) < MINCOL.get(r.name, 1): bad.append(f'{r.name}: zu wenige col-Quader ({len(cols)})')
        for o in cols:
            if len(o.data.vertices) != 8 or not o.name.startswith(o.parent.name + '.col_'): bad.append(f'{o.name}: kein 8-Ecken-Quader/Name')
        for o in names.values():
            if o.type == 'EMPTY' and o is not r and not o.get('mark'): bad.append(f'{o.name}: Empty ohne mark')
            if o.type == 'MESH' and o.name.startswith('_k'): bad.append(f'{o.name}: Rest-Objekt')
        t = tris_of(r)
        if t > BUDGET.get(r.name, 9000): bad.append(f'{r.name}: {t} Dreiecke > Budget {BUDGET.get(r.name, 9000)}')
        # Ursprung Mitte unten: Unterkante bei z = 0
        ms = [o for o in names.values() if o.type == 'MESH' and not o.get('col')]
        z0 = min((o.matrix_world @ Vector(c)).z for o in ms for c in o.bound_box)
        if abs(z0) > .01: bad.append(f'{r.name}: Unterkante z = {z0:.3f}')
    for n, (p, ax) in PARTS.items():
        o = bpy.data.objects.get(n)
        if not o or o.get('part') != p or o.get('axis') != ax: bad.append(f'{n}: Prop part/axis != {p}/{ax}')
    # Drehpunkte der Roboter-Teile liegen auf den Gelenken
    for n, wp in (('p_robot.base', (0, 0, .45)), ('p_robot.arm1', (.1, 0, .88)), ('p_robot.arm2', (.1, 0, 1.73)), ('p_robot.wrist', (.85, 0, 1.73)), ('p_robot.grip', (.85, 0, 1.585))):
        if (bpy.data.objects[n].matrix_world.translation - Vector(wp)).length > 1e-4: bad.append(f'{n}: Drehpunkt verschoben')
    if (bpy.data.objects['m_tcp'].matrix_world.translation - Vector((.85, 0, 1.385))).length > 1e-4: bad.append('m_tcp: falsche Lage')
    for n in ('p_sorter.screen', 'p_server.screen'):
        if bpy.data.objects[n].data.materials[0].name != 'screen': bad.append(f'{n}: Material')
    # Hochregal: Palettenplätze von vorn frei (keine col zwischen Auflage und nächster Ebene im Palettenbereich)
    hr = bpy.data.objects['p_hrack']
    for li, L in enumerate(HL):
        for c in HC:
            for o in [x for x in hr.children if x.get('col')]:
                bb = [o.matrix_world @ Vector(v) for v in o.bound_box]
                lo = Vector((min(v.x for v in bb), min(v.y for v in bb), min(v.z for v in bb))); hi = Vector((max(v.x for v in bb), max(v.y for v in bb), max(v.z for v in bb)))
                if lo.x < c + .6 and hi.x > c - .6 and lo.z < L + .03 + 1.0 and hi.z > L + .031: bad.append(f'p_hrack: {o.name} versperrt pal_{li}_{HC.index(c)}')
    # Palette: Einfahröffnungen frei (Gabel 0,1 m breit auf z 0,03–0,09 längs y bei x = ±0,26 und längs x bei y = ±0,16)
    pl = bpy.data.objects['p_pallet']
    for o in [x for x in pl.children if x.get('col')]:
        bb = [o.matrix_world @ Vector(v) for v in o.bound_box]
        lo = Vector((min(v.x for v in bb), min(v.y for v in bb), min(v.z for v in bb))); hi = Vector((max(v.x for v in bb), max(v.y for v in bb), max(v.z for v in bb)))
        for fx in (-.26, .26):
            if lo.x < fx + .05 and hi.x > fx - .05 and lo.z < .09 and hi.z > .03: bad.append(f'p_pallet: {o.name} sperrt Gabel längs y bei x={fx}')
        for fy in (-.16, .16):
            if lo.y < fy + .04 and hi.y > fy - .04 and lo.z < .09 and hi.z > .03: bad.append(f'p_pallet: {o.name} sperrt Gabel längs x bei y={fy}')
    print('CHECK', 'OK' if not bad else 'FEHLER'); [print('  ', b) for b in bad]
    return not bad

def stats():
    for r in roots:
        ms = [o for o in _desc(r) if o.type == 'MESH' and not o.get('col')]
        pts = [o.matrix_world @ Vector(c) for o in ms for c in o.bound_box]
        lo = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts))); hi = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
        d = hi - lo; ncol = len([o for o in _desc(r) if o.get('col')])
        print(f'STAT {r.name:14s} {tris_of(r):6d} tris  {d.x:.2f} x {d.y:.2f} x {d.z:.2f} m  x {lo.x:.2f}..{hi.x:.2f} y {lo.y:.2f}..{hi.y:.2f}  col {ncol}')

ok = check(); stats()
if '--nobake' not in ARGS:
    for r in roots:
        ms = [o for o in _desc(r) if o.type == 'MESH' and not o.get('col')]
        dist = .5 if r.name == 'p_hrack' else .2 if r.name in ('p_pallet', 'p_belt', 'p_belt_end') else .3
        for i, o in enumerate(ms):
            bake_ao(o, strength=.55, dist=dist, samples=24, keep=ms)
            wear(o, bottom=.35 if r.name != 'p_hrack' else .6, seed=i + 3)
export_lib(roots, 'auto')

# ---------------------------------------------------------------- Vorschau
INST = []
def inst(r, off, rz=0.0):
    Mx = Matrix.Translation(off) @ Matrix.Rotation(rz, 4, 'Z'); out = []
    for o in _desc(r):
        if o.type != 'MESH' or o.get('col'): continue
        n = bpy.data.objects.new(o.name + '_i', o.data); bpy.context.scene.collection.objects.link(n); n.matrix_world = Mx @ o.matrix_world; out.append(n)
    INST.extend(out); return out

def show(objs):
    allo = [x for q in roots for x in _desc(q)] + INST
    for o in allo: o.hide_render = True
    for o in objs:
        if not o.get('col'): o.hide_render = False

if '--nopreview' not in ARGS:
    bpy.context.view_layer.update()
    M('concrete')['_prev_ao'] = 1   # Vorschau-Boden ohne AO-Vertexfarbe (sonst wird er ab der 2. Vorschau dunkel)
    RT = {r.name: r for r in roots}; D = lambda n: _desc(RT[n])
    only = [a for a in ARGS if not a.startswith('--')]
    def want(n): return not only or n in only
    # Übersicht
    if want('overview'):
        LAY = {'p_hrack': (-6.0, 3.2), 'p_robot': (-3.2, 3.0), 'p_assembler': (-.5, 3.0), 'p_server': (1.9, 3.0), 'p_air': (3.6, 3.0),
               'p_belt': (-4.6, -.3), 'p_sorter': (-3.5, -.3), 'p_belt_end': (-2.75, -.3), 'p_jig': (-.7, -.3), 'p_sign_locked': (1.3, -.5),
               'p_fence': (5.4, -.3), 'p_pallet': (-6.0, 1.4)}
        for n, (x, y) in LAY.items(): RT[n].location = (x, y, 0)
        bpy.context.view_layer.update(); show([o for r in roots for o in _desc(r)])
        preview('auto-overview', (-.4, -8.6, 4.6), (-.4, 1.4, 1.2), lens=24, res=(1600, 900))
        for r in roots: r.location = (0, 0, 0)
        bpy.context.view_layer.update()
    # Roboter in zwei Posen
    if want('robot'):
        show(D('p_robot')); O = bpy.data.objects
        for i, (b, a1, a2, w, g) in enumerate(((.5, .45, .55, .75, .4), (-1.1, .95, .35, .2, 0))):
            O['p_robot.base'].rotation_euler.z = b; O['p_robot.arm1'].rotation_euler.y = a1; O['p_robot.arm2'].rotation_euler.y = a2
            O['p_robot.wrist'].rotation_euler.y = w; O['p_robot.grip'].rotation_euler.z = g
            preview(f'auto-robot-{i + 1}', (-.9, -3.4, 1.9), (.3, 0, 1.0), lens=35)
        for n in ('p_robot.base', 'p_robot.arm1', 'p_robot.arm2', 'p_robot.wrist', 'p_robot.grip'): O[n].rotation_euler = (0, 0, 0)
        show(D('p_robot')); preview('auto-robot-0', (-1.6, -2.8, 1.7), (.3, 0, 1.0), lens=35)
    # Band 4-fach gekachelt mit Ende
    if want('belt'):
        objs = []
        for i in range(4): objs += inst(RT['p_belt'], (-1.5 + i, 0, 0))
        objs += inst(RT['p_belt_end'], (2.15, 0, 0))
        show(objs); preview('auto-belt', (-2.4, -3.1, 1.9), (.4, 0, .7), lens=32)
        preview('auto-belt-2', (3.0, 1.7, 1.4), (1.6, 0, .6), lens=32)
    if want('hrack'):
        objs = list(D('p_hrack'))
        for li, c, rz in ((0, 0, 0), (0, 1, 0), (1, 0, 0), (2, 1, 0), (3, 0, 0)):
            m = bpy.data.objects[f'pal_{li}_{c}'].matrix_world.translation; objs += inst(RT['p_pallet'], m, rz)
        objs += inst(RT['p_pallet'], (.64, -1.5, 0))
        show(objs); preview('auto-hrack', (-3.6, -7.2, 3.0), (0, 0, 2.3), lens=30, res=(1100, 900))
    for n, views in (('p_assembler', [((-1.6, -3.3, 2.1), (.0, -.1, 1.0), 35), ((2.6, -2.0, 1.6), (.2, -.2, 1.0), 35)]),
                     ('p_sorter', [((-1.9, -2.6, 1.9), (0, .05, .85), 35), ((1.8, 2.4, 1.7), (0, .2, .8), 35)]),
                     ('p_server', [((1.3, -3.3, 1.7), (.15, -.2, 1.05), 32), ((-1.6, -2.6, 2.6), (.1, 0, 1.1), 32)]),
                     ('p_air', [((-1.0, -2.2, 1.2), (.15, 0, .45), 35)]),
                     ('p_jig', [((-1.0, -1.9, 1.6), (0, 0, .75), 35)]),
                     ('p_fence', [((-1.2, -4.4, 1.5), (.3, 0, 1.0), 35), ((1.5, 3.4, 1.3), (0, 0, 1.0), 35)]),
                     ('p_sign_locked', [((-.7, -1.7, 1.2), (0, 0, .95), 35)]),
                     ('p_pallet', [((-1.3, -1.7, .7), (0, 0, .05), 35)]),
                     ('p_belt_end', [((1.0, -1.1, 1.2), (0, 0, .6), 35)])):
        if not want(n): continue
        show(D(n))
        for vi, (eye, tgt, lens) in enumerate(views):
            bpy.data.objects['p_server.door'].rotation_euler.z = -1.9 if (n == 'p_server' and vi == 0) else 0
            preview(f'auto-{n[2:]}' + (f'-{vi + 1}' if vi else ''), eye, tgt, lens=lens, res=(1100, 680))
        if n == 'p_server': bpy.data.objects['p_server.door'].rotation_euler.z = 0
print('DONE', 'CHECK OK' if ok else 'CHECK FEHLER')
