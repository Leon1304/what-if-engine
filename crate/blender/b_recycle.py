# Crate & Caliber – Recycling-Station (Schredder für übrige Waffenteile, Aufsätze, Munition …) → crate/assets/recycle.glb
# (Leon 02.12.2026: „Es soll auch eine Recycling-Station geben, wo man übrige Waffenteile etc. reinwerfen kann.“)
#   /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python crate/blender/b_recycle.py [-- --nopreview]
#   danach (aus crate/): node tools/compress.mjs assets/recycle.glb
# Achsen Blender: x rechts, y hinten (Bedienseite = −y), z oben. Ursprung = Mitte Unterseite der Aufstellfläche.
#
# Wurzel p_recycle (≈ 1,62 × 1,22 × 1,80 m inkl. Warnleuchte): grünes Schreddergehäuse auf Kufen mit Staplertaschen, Einwurftrichter mit
#   gelb-schwarzem Warnrand und Gummilamellen im Schacht, Schneidkammer mit Sichtfenster (zwei Schneidwalzen, Innenlicht), Bedientafel mit
#   Not-Aus, Start/Reset, Schlüsselschalter und Anzeige, Schild „RECYCLING · SCRAP / WERTSTOFFE · METALL“ als Prallwand hinter dem Trichter,
#   Auswurfrutsche links in eine Gitterbox für Metallschrott, Getriebemotor hinten, Kabel/Stecker, Öl, Rost, Kratzer, Aufkleber, AO.
#   Kinder (Teile, Ursprung = Drehpunkt, Prop axis in Blender-Achsen):
#     p_recycle.roll_l / .roll_r   Schneidwalzen (part roll_l/roll_r, axis y; dreht das Spiel gegenläufig)
#     p_recycle.flap               Pendelklappe an der Rutschenmündung (part flap, axis y, open = Öffnungswinkel; Scharnier oben)
#     p_recycle.beacon             Drehspiegel + Glühlampe der Warnleuchte (part beacon, axis z, spin)
#     p_recycle.scrap              Schrotthaufen in der Gitterbox (part scrap, Ursprung = Boden der Box; das Spiel hebt ihn mit dem Füllstand an)
#   Marken: m_in (Mitte Trichteroberkante; w, d = Öffnung, h = Tiefe bis zum Schacht) · m_stand (Standplatz des Spielers) ·
#           m_out (Rutschenmündung) · m_win (Mitte Sichtfenster, für Funken) · m_bin (Boden der Gitterbox; w, d, h) ·
#           light_warn (Warnleuchte; color, power, kind = point)
#   col: Gehäuse, Motor, Bedientafel, Gitterbox, Rutsche, Trichter (Boden + 4 schräge Wände), Schild, Leuchtenmast
import os
_B = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'b_bench.py'); _S = open(_B).read()
exec(compile(_S[:_S.index('# @@ENDE_HILFEN')], _B, 'exec'))          # core.py + Hilfen (Kit, col, text_bm, ao …)
NOPREV = '--nopreview' in ARGS

PAL.update({
    'rcy_body':    ('#3d6b4e', .55, .35),   # Industriegrün (Gehäuse)
    'rcy_body_d':  ('#2b4d3a', .6, .3),     # dunkleres Grün (Leisten, Türen)
    'rcy_steel':   ('#5b6066', .4, .75),    # Stahl (Kufen, Rahmen, Wellen)
    'rcy_blade':   ('#a3a9af', .28, .9),    # Schneidscheiben (blank)
    'rcy_dark':    ('#151618', .85, .2),    # Innenraum der Schneidkammer
    'rcy_oil':     ('#0d0b09', .12, 0),     # Öl (glänzend)
    'rcy_galv':    ('#8d949a', .42, .8),    # verzinkt (Gitterbox)
    'rcy_wire':    ('#a3a9ae', .38, .85),
    'rcy_ylw':     ('#e3ad17', .55, .15),   # gelbe Eckpfosten
    'rcy_rust':    ('#7b3f1c', .95, 0),
    'rcy_scrap':   ('#767b82', .42, .75),   # Schrott hell
    'rcy_scrap_d': ('#3b3f44', .55, .6),    # Schrott dunkel / brüniert
    'rcy_copper':  ('#b8734a', .4, .8),
    'rcy_btn_g':   ('#2fa84f', .45, 0),
    'rcy_btn_r':   ('#d1261f', .4, 0),
    'rcy_dome':    ('#ff7a12', .2, 0),      # Leuchtenkuppel (durchscheinend)
    'rcy_bulb':    ('#ffb347', .4, 0),      # Glühlampe der Warnleuchte (Spiel schaltet das Leuchten)
    'rcy_lcd':     ('#8dffa8', .3, 0),      # Anzeige
    'rcy_led':     ('#e8f0ff', .4, 0),      # Innenlicht der Kammer
    'rcy_plug':    ('#c4302a', .5, 0),      # CEE-Stecker
    'rcy_green':   ('#2e7d44', .55, 0),     # Recycling-Grün (Schild)
})
EMIT.update({'rcy_bulb': 1.2, 'rcy_lcd': 1.6, 'rcy_led': 2.2})
ALPHA.update({'rcy_dome': .55})

# ---------------------------------------------------------------- Maße
BX0, BX1, BY0, BY1 = -.28, .80, -.42, .42    # Gehäuse
MX = (BX0 + BX1) / 2                          # Mitte des Gehäuses (x)
KZ = .09                                      # Oberkante der Kufen
BZ = 1.0                                      # Gehäuse-Oberseite
HZ = 1.28                                     # Trichter-Oberkante
HX0, HX1, HY0, HY1 = -.2, .72, -.38, .38     # Trichteröffnung oben
TX0, TX1, TY0, TY1 = .06, .46, -.18, .18     # Schacht (Hals des Trichters)
WX0, WX1, WZ0, WZ1 = -.12, .5, .3, .8        # Sichtfenster
RZ, RX = .55, (.05, .33)                      # Walzenachsen
RY0, RY1 = -.37, .0                           # Walzenlänge (y)
GX0, GX1, GY0, GY1, GH = -.8, -.3, -.28, .28, .55   # Gitterbox
CS, CE = Vector((-.27, 0, .76)), Vector((-.5, 0, .63))   # Rutsche: Mitte am Gehäuse → Mündung
SIGN = (-.22, .74, 1.34, 1.74)               # Schild x0, x1, z0, z1 (Vorderseite y = .37)
BEA = Vector((.78, .34, 1.62))               # Warnleuchte (Sockel)

def quad_slab(a, b, c, d, t):
    """Platte aus dem Viereck a-b-c-d (gegen den Uhrzeigersinn von der Sichtseite), um t entgegen der Normalen aufgedickt."""
    a, b, c, d = map(Vector, (a, b, c, d)); n = (b - a).cross(d - a).normalized(); bm = bmesh.new()
    top = [bm.verts.new(p) for p in (a, b, c, d)]; bot = [bm.verts.new(p - n * t) for p in (a, b, c, d)]
    bm.faces.new(top); bm.faces.new(bot[::-1])
    for i in range(4): bm.faces.new((bot[i], bot[(i + 1) % 4], top[(i + 1) % 4], top[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return bm

def colr(parent, sx, sy, sz, c, rx=0.0, ry=0.0):
    """col-Quader mit Drehung um x und y (schräge Trichterwände)."""
    n = sum(1 for ch in parent.children if ch.get('col'))
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=bm.verts)
    if ry: R(bm, ry, 'Y')
    if rx: R(bm, rx, 'X')
    move(bm, Vector(c))
    me = bpy.data.meshes.new(f'{parent.name}.col_{n}'); bm.to_mesh(me); bm.free(); me.materials.append(M('frame_dark'))
    o = bpy.data.objects.new(f'{parent.name}.col_{n}', me); bpy.context.scene.collection.objects.link(o)
    o.parent = parent; o['col'] = 1; o.hide_render = True
    return o

def clip_x(poly, x0, x1):
    """Vieleck [(a, b)] auf x0 ≤ a ≤ x1 beschneiden (Sutherland-Hodgman an zwei senkrechten Geraden)."""
    for lim, keep in ((x0, lambda a: a >= x0 - 1e-9), (x1, lambda a: a <= x1 + 1e-9)):
        out = []
        for i, p in enumerate(poly):
            q = poly[i - 1]; ip, iq = keep(p[0]), keep(q[0])
            if ip != iq:
                t = (lim - q[0]) / (p[0] - q[0]); out.append((lim, q[1] + (p[1] - q[1]) * t))
            if ip: out.append(p)
        poly = out
        if not poly: return []
    return [p for i, p in enumerate(poly) if (abs(p[0] - poly[i - 1][0]) + abs(p[1] - poly[i - 1][1])) > 1e-6]

def stripes(k, x0, x1, z0, z1, y, w=.06, ny=-1):
    """Gelb-schwarze Warnstreifen (45°) auf einer Fläche, die nach ny·y schaut (Grund gelb, Streifen schwarz, 0,6/1,2 mm davor)."""
    k(BX(x0, x1, y + ny * .0006 - .0003, y + ny * .0006 + .0003, z0, z1), 'hazard_y')
    h = z1 - z0; xs = x0 - h
    while xs < x1:
        pts = clip_x([(xs + dx, z) for dx, z in ((0, z0), (w, z0), (w + h, z1), (h, z1))], x0, x1)
        if len(pts) >= 3: k(plate(pts, (0, y + ny * .0012, 0), (1, 0, 0), (0, 0, 1), (0, ny, 0), 0), 'hazard_k')
        xs += 2 * w

def on_y(bm, y):
    """bmesh (gebaut in der x-z-Ebene bei y = 0) an die Fläche y schieben."""
    return move(bm, (0, y, 0))

def warn_sticker(k, x, z, y, s=.07, ny=-1):
    """Warnaufkleber: gelbes Dreieck mit schwarzem Rand, Hand-in-Walze-Piktogramm."""
    tri = lambda r: [(x - r, z - r * .58), (x + r, z - r * .58), (x, z + r * 1.0)]
    for r, mat, dy in ((s, 'hazard_k', .0005), (s * .82, 'hazard_y', .001)):
        pts = tri(r) if ny < 0 else tri(r)[::-1]
        k(plate(pts, (0, y + ny * dy, 0), (1, 0, 0), (0, 0, 1), (0, ny, 0), 0), mat)
    k(CY(s * .19, .001, (x, y + ny * .0016, z - s * .12), 'Y', seg=8), 'hazard_k')                    # Walze
    k(BX(x - s * .08, x + s * .08, y + ny * .0018 - .0003, y + ny * .0018 + .0003, z + s * .05, z + s * .5), 'hazard_k')   # Hand/Finger

def recycle_symbol(k, cx, cz, y, r=.1, mat='paint_w'):
    """Drei gebogene Pfeile im Dreieck (Recycling-Zeichen) auf einer −y-Fläche."""
    for i in range(3):
        a0 = PI / 2 + i * 2 * PI / 3; a1 = a0 + 2 * PI / 3 * .72
        pts = [Vector((cx + r * math.cos(a0 + (a1 - a0) * s / 6), y, cz + r * math.sin(a0 + (a1 - a0) * s / 6))) for s in range(7)]
        for p, q in zip(pts, pts[1:]): k(bar(p, q, r * .2, .002, nh=(0, -1, 0)), mat)
        tip = pts[-1]; d = (pts[-1] - pts[-2]).normalized(); nrm = Vector((-d.z, 0, d.x))
        hw = r * .22
        tri = [(tip.x + nrm.x * hw, tip.z + nrm.z * hw), (tip.x + d.x * r * .3, tip.z + d.z * r * .3), (tip.x - nrm.x * hw, tip.z - nrm.z * hw)]
        bm = plate(tri, (0, y - .0006, 0), (1, 0, 0), (0, 0, 1), (0, -1, 0), 0); k(bm, mat)

def disc_profile(r0, r1, n, step=6):
    """Schneidscheibe mit n Hakenzähnen (Umriss in der x-z-Ebene)."""
    pts = []
    for i in range(n):
        a = 2 * PI * i / n; da = 2 * PI / n
        pts += [(r0 * math.cos(a), r0 * math.sin(a)), (r1 * math.cos(a + da * .32), r1 * math.sin(a + da * .32)),
                (r0 * .97 * math.cos(a + da * .42), r0 * .97 * math.sin(a + da * .42))]
        for s in range(1, 3): b = a + da * (.42 + .58 * s / 3); pts.append((r0 * math.cos(b), r0 * math.sin(b)))
    return pts

def build_roll(r, name, x, phase, sgn):
    """Schneidwalze: Sechskantwelle, 5 Schneidscheiben mit Hakenzähnen, Distanzringe; Ursprung = Achsmitte (Drehpunkt)."""
    k = Kit(name); piv = Vector((x, (RY0 + RY1) / 2, RZ))
    k(CY(.034, RY1 - RY0 + .05, piv, 'Y', seg=6), 'rcy_steel', bev=(.002, 1))
    pitch = (RY1 - RY0) / 5
    for i in range(5):
        y0 = RY0 + i * pitch + .006; t = pitch * .62
        prof = disc_profile(.098, .136, 5)
        a0 = phase + i * .55
        prof = [(px * math.cos(a0) - pz * math.sin(a0), px * math.sin(a0) + pz * math.cos(a0)) for px, pz in prof]
        prof = [(x + px, RZ + pz) for px, pz in prof]
        bm = plate(prof, (0, y0, 0), (1, 0, 0), (0, 0, 1), (0, 1, 0), t); k(bm, 'rcy_blade', bev=(.0025, 1), sharp=35)
        k(CY(.052, pitch - t, (x, y0 + t + (pitch - t) / 2, RZ), 'Y', seg=8), 'rcy_steel')                 # Distanzring
        k(CY(.06, .004, (x, y0 - .002, RZ), 'Y', seg=10), 'rcy_scrap_d')                                      # Nabenscheibe (Schatten)
    # Abrieb/Grat: dunkle Kanten an zwei Scheiben
    for i in (1, 3):
        k(CY(.1, .002, (x, RY0 + i * pitch + .006 - .0012, RZ), 'Y', seg=12), 'rcy_scrap_d')
    return k.done(f'p_recycle.{name}', r, pivot=tuple(piv), part=name, axis='y', dir=sgn)

def build():
    r = root('p_recycle', kind='recycle', w=round(GX1 - GX0 + BX1 - GX1, 3)); k = Kit('rcy'); rnd = random.Random(7)
    # ================================================================ Kufen mit Staplertaschen, Stellfüße
    for y in (BY0 + .05, BY1 - .05):
        k(BX(BX0 - .01, BX1 + .01, y - .05, y + .05, 0, .012), 'rcy_steel', bev=(.003, 1))           # Untergurt
        k(BX(BX0 - .01, BX1 + .01, y - .006, y + .006, .012, KZ - .012), 'rcy_steel')                  # Steg
        k(BX(BX0 - .01, BX1 + .01, y - .05, y + .05, KZ - .012, KZ), 'rcy_steel', bev=(.003, 1))      # Obergurt
    for x in (-.02, .54):                                                                             # Staplertaschen (Rechteckrohr)
        bm = BX(x - .1, x + .1, BY0 - .005, BY1 + .005, .012, KZ - .004); recess(bm, (0, -1, 0), .012, .3); recess(bm, (0, 1, 0), .012, .3)
        k(bm, 'rcy_steel', bev=(.003, 1))
    # ================================================================ Gehäuse (Frontplatte mit Fensteröffnung, Seiten, Rückwand, Deckplatte mit Schacht)
    FY = BY0 + .03
    k(BX(BX0, WX0, BY0, FY, KZ, BZ), 'rcy_body', bev=(.006, 2))
    k(BX(WX1, BX1, BY0, FY, KZ, BZ), 'rcy_body', bev=(.006, 2))
    k(BX(WX0 - .01, WX1 + .01, BY0, FY, KZ, WZ0), 'rcy_body', bev=(.006, 2))
    k(BX(WX0 - .01, WX1 + .01, BY0, FY, WZ1, BZ), 'rcy_body', bev=(.006, 2))
    k(BX(BX0, BX0 + .03, FY, BY1, KZ, BZ), 'rcy_body', bev=(.006, 2))
    k(BX(BX1 - .03, BX1, FY, BY1, KZ, BZ), 'rcy_body', bev=(.006, 2))
    k(BX(BX0 + .03, BX1 - .03, BY1 - .03, BY1, KZ, BZ), 'rcy_body', bev=(.006, 2))
    k(BX(BX0 + .03, BX1 - .03, FY, BY1 - .03, KZ, KZ + .03), 'rcy_steel')
    # Deckplatte um den Schacht
    for (a, b, c, d) in ((BX0, TX0, BY0, BY1), (TX1, BX1, BY0, BY1), (TX0, TX1, BY0, TY0), (TX0, TX1, TY1, BY1)):
        k(BX(a, b, c, d, BZ - .03, BZ), 'rcy_body_d', bev=(.005, 1))
    # Kantenleisten (Winkel) an den senkrechten Ecken, Fußleiste
    for x in (BX0, BX1):
        for y in (BY0, BY1):
            sx, sy = (1 if x < 0 else -1), (1 if y < 0 else -1)
            k(BX(x - sx * .006, x + sx * .035, y - sy * .006, y + sy * .006, KZ, BZ), 'rcy_body_d', bev=(.002, 1))
            k(BX(x - sx * .006, x + sx * .006, y - sy * .006, y + sy * .035, KZ, BZ), 'rcy_body_d', bev=(.002, 1))
    k(BX(BX0 - .004, BX1 + .004, BY0 - .008, BY1 + .008, KZ, KZ + .05), 'rcy_body_d', bev=(.004, 1))
    stripes(k, BX0 + .01, BX1 - .01, KZ + .006, KZ + .044, BY0 - .008, w=.04)                         # Warnstreifen an der Fußleiste
    # Hebeösen an den oberen Ecken
    for x in (BX0 + .07, BX1 - .07):
        for y in (BY0 + .07, BY1 - .07):
            k(B(.05, .012, .03, x, y, BZ), 'rcy_steel', bev=(.002, 1)); k(torus(.022, .006, at=(x, y, BZ + .045), seg=10, seg2=4, axis='Y'), 'rcy_steel')
    # ================================================================ Schneidkammer hinter dem Fenster (dunkel, Innenlicht), Schacht
    CY1 = .06
    k(BX(WX0 - .03, WX0, FY, CY1, WZ0, WZ1), 'rcy_dark'); k(BX(WX1, WX1 + .03, FY, CY1, WZ0, WZ1), 'rcy_dark')
    k(BX(WX0, WX1, CY1 - .03, CY1, WZ0, WZ1), 'rcy_dark')
    k(BX(WX0, WX1, FY, CY1, WZ0 - .03, WZ0), 'rcy_dark')
    for (a, b, c, d) in ((WX0, TX0, FY, CY1), (TX1, WX1, FY, CY1), (TX0, TX1, FY, TY0), (TX0, TX1, TY1, CY1)):
        k(BX(a, b, c, d, WZ1, WZ1 + .03), 'rcy_dark')
    for (a, b, c, d) in ((TX0 - .02, TX0, TY0 - .02, TY1 + .02), (TX1, TX1 + .02, TY0 - .02, TY1 + .02), (TX0, TX1, TY0 - .02, TY0), (TX0, TX1, TY1, TY1 + .02)):
        k(BX(a, b, c, d, WZ1 + .03, BZ - .03), 'rcy_dark')                                         # Schachtwände
    k(BX(WX0 + .02, WX1 - .02, FY + .02, FY + .035, WZ1 - .016, WZ1 - .006), 'rcy_led')            # LED-Leiste oben in der Kammer
    k(BX(WX0 + .02, WX1 - .02, FY + .035, FY + .05, WZ1 - .02, WZ1), 'rcy_steel')
    # Abwurfmulde unter den Walzen + zerkleinerte Stücke
    k(quad_slab((WX0, FY, WZ0 + .09), (WX1, FY, WZ0 + .09), (WX1, CY1 - .03, WZ0 + .01), (WX0, CY1 - .03, WZ0 + .01), .01), 'rcy_steel')
    for i in range(14):
        x = rnd.uniform(WX0 + .04, WX1 - .04); y = rnd.uniform(FY + .03, CY1 - .06); z = WZ0 + .09 - (y - FY) / (CY1 - .03 - FY) * .08 + .006
        k(B(rnd.uniform(.012, .03), rnd.uniform(.008, .02), .006, x, y, z, rz=rnd.uniform(0, PI)), rnd.choice(('rcy_scrap', 'rcy_scrap_d', 'rcy_copper')))
    # Lagerböcke der Walzen an der Kammer-Rückwand
    for x in RX:
        k(B(.11, .03, .12, x, CY1 - .045, RZ - .06), 'rcy_steel', bev=(.004, 1))
        k(CY(.045, .02, (x, CY1 - .06, RZ), 'Y', seg=12), 'rcy_steel')
    # ================================================================ Sichtfenster: Rahmen, Dichtung, Glas, Schrauben, Abstreifer-Kamm
    FY2 = BY0 - .025
    for (a, b, c, d) in ((WX0 - .045, WX1 + .045, WZ0 - .045, WZ0), (WX0 - .045, WX1 + .045, WZ1, WZ1 + .045),
                         (WX0 - .045, WX0, WZ0, WZ1), (WX1, WX1 + .045, WZ0, WZ1)):
        k(BX(a, b, FY2, BY0, c, d), 'rcy_steel', bev=(.004, 1))
    k(BX(WX0, WX1, BY0 - .006, BY0 + .006, WZ0, WZ1), 'glass')
    for (a, b, c, d) in ((WX0, WX1, WZ0, WZ0 + .008), (WX0, WX1, WZ1 - .008, WZ1), (WX0, WX0 + .008, WZ0, WZ1), (WX1 - .008, WX1, WZ0, WZ1)):
        k(BX(a, b, BY0 - .008, BY0 + .004, c, d), 'rubber')
    for x in frange(WX0 - .022, WX1 + .023, (WX1 - WX0 + .045) / 6):
        for z in (WZ0 - .022, WZ1 + .022): k(rivet((x, FY2 - .0005, z), '-y', .008), 'gun_steel')
    for z in frange(WZ0 + .06, WZ1 - .06, .13):
        for x in (WX0 - .022, WX1 + .022): k(rivet((x, FY2 - .0005, z), '-y', .008), 'gun_steel')
    # Kratzer und Ölschlieren auf dem Glas-Rahmen, Öl-Laufspuren unter dem Fenster
    k(dots_y([(WX0 + .1, WZ0 - .03), (WX1 - .08, WZ1 + .03), (WX0 + .3, WZ1 + .02)], FY2 - .001, .03, .002), 'paint_w')
    for x, L in ((WX0 + .05, .14), (WX0 + .21, .08), (WX1 - .1, .19)):
        k(BX(x - .004, x + .004, BY0 - .0012, BY0 - .0006, WZ0 - .045 - L, WZ0 - .045), 'rcy_oil')
    # ================================================================ Trichter: vier schräge Wände, Rand mit Warnstreifen, Gummilamellen im Schacht
    T, U = HZ, BZ
    walls = [((HX0, HY0, T), (HX1, HY0, T), (TX1, TY0, U), (TX0, TY0, U)),          # vorn
             ((HX1, HY1, T), (HX0, HY1, T), (TX0, TY1, U), (TX1, TY1, U)),          # hinten
             ((HX0, HY1, T), (HX0, HY0, T), (TX0, TY0, U), (TX0, TY1, U)),          # links
             ((HX1, HY0, T), (HX1, HY1, T), (TX1, TY1, U), (TX1, TY0, U))]          # rechts
    for w in walls:
        a, b, c, d = w; k(quad_slab(d, c, b, a, .012), 'rcy_body', sharp=30)
    # Außenhaut des Trichters bis zur Deckplatte (sonst sieht man unter die Schrägen)
    k(BX(HX0 - .015, HX1 + .015, HY0 - .015, HY0, BZ - .03, T), 'rcy_body', bev=(.004, 1))
    k(BX(HX0 - .015, HX1 + .015, HY1, HY1 + .015, BZ - .03, T), 'rcy_body', bev=(.004, 1))
    k(BX(HX0 - .015, HX0, HY0, HY1, BZ - .03, T), 'rcy_body', bev=(.004, 1))
    k(BX(HX1, HX1 + .015, HY0, HY1, BZ - .03, T), 'rcy_body', bev=(.004, 1))
    # Randbördel oben + Warnstreifen außen (vorn, links, rechts)
    k(BX(HX0 - .03, HX1 + .03, HY0 - .03, HY0 + .012, T - .004, T + .016), 'rcy_steel', bev=(.004, 1))
    k(BX(HX0 - .03, HX1 + .03, HY1 - .012, HY1 + .03, T - .004, T + .016), 'rcy_steel', bev=(.004, 1))
    k(BX(HX0 - .03, HX0 + .012, HY0, HY1, T - .004, T + .016), 'rcy_steel', bev=(.004, 1))
    k(BX(HX1 - .012, HX1 + .03, HY0, HY1, T - .004, T + .016), 'rcy_steel', bev=(.004, 1))
    stripes(k, HX0 - .015, HX1 + .015, BZ + .02, T - .01, HY0 - .015, w=.045)
    for sx, x in ((-1, HX0 - .015), (1, HX1 + .015)):                                               # Seitenstreifen (Fläche nach ±x)
        k(BX(x + sx * .0003 - .0003, x + sx * .0003 + .0003, HY0, HY1, BZ + .02, T - .01), 'hazard_y')
        for y in frange(HY0 - .24, HY1, .09):
            pts = clip_x([(y, BZ + .02), (y + .045, BZ + .02), (y + .045 + .2, T - .01), (y + .2, T - .01)], HY0, HY1)
            if len(pts) < 3: continue
            k(plate(pts if sx > 0 else pts[::-1], (x + sx * .0012, 0, 0), (0, 1, 0), (0, 0, 1), (sx, 0, 0), 0), 'hazard_k')
    # Gummilamellen: Klemmleiste hinten über dem Schacht, Streifen hängen schräg nach vorn über den Hals
    k(BX(TX0 - .02, TX1 + .02, TY1 - .01, TY1 + .025, BZ + .03, BZ + .06), 'rcy_steel', bev=(.004, 1))
    for x in frange(TX0, TX1, .1): k(CY(.008, .01, (x, TY1 - .015, BZ + .045), 'Y', seg=6), 'gun_steel')
    n = 7; sw = (TX1 - TX0) / n
    for i in range(n):
        x = TX0 + sw * (i + .5); sag_ = rnd.uniform(.0, .02); L = TY1 - TY0 + .02 - rnd.uniform(0, .03)
        p0 = Vector((x, TY1, BZ + .035)); p1 = Vector((x + rnd.uniform(-.005, .005), TY1 - L * .5, BZ + .012 - sag_)); p2 = Vector((x, TY1 - L, BZ - .004 - sag_ * .5))
        k(bar(p0, p1, sw - .008, .006, nh=(0, 0, 1)), 'rubber'); k(bar(p1, p2, sw - .008, .006, nh=(0, 0, 1)), 'rubber')
    # Abnutzung im Trichter: blanke Schleifspuren auf der Vorderwand, Rost in den Ecken
    for i in range(6):
        x = rnd.uniform(HX0 + .15, HX1 - .15)
        s = Vector((x, HY0 + .03, T - .03)); e = Vector((x + rnd.uniform(-.06, .06), TY0 - .03, U + .05))
        k(bar(s + Vector((0, .002, .003)), e + Vector((0, .002, .003)), .004, .0006, nh=(0, 1, 1)), 'rcy_scrap')
    for (x, y) in ((HX0 + .06, HY0 + .05), (HX1 - .06, HY1 - .05), (HX0 + .07, HY1 - .06)):
        k(disc(.03, T - .03, 8, x, y, .7, .3, seed=int(x * 100)), 'rcy_rust')
    # ================================================================ Bedientafel rechts vorn (schräges Pult)
    PX0, PX1 = .54, .79
    prof = [(BY0 + .002, .64), (BY0 - .16, .68), (BY0 - .16, .84), (BY0 - .07, .97), (BY0 + .002, .97)]
    k(plate(prof, (PX0, 0, 0), (0, 1, 0), (0, 0, 1), (1, 0, 0), PX1 - PX0), 'rcy_body_d', bev=(.006, 2))
    k(BX(PX0 + .01, PX1 - .01, BY0 - .162, BY0 - .155, .695, .83), 'rcy_steel')                    # Typenblech vorn
    tf = Vector((0, .09, .13)).normalized(); tn = Vector((0, -.13, .09)).normalized()               # Pultfläche: hoch / Normale
    P0 = Vector((0, BY0 - .16, .84))
    def on_panel(bm, x, s):                                                                            # bm entlang z gebaut → auf die Pultfläche
        R(bm, math.atan2(-tn.y, tn.z), 'X'); return move(bm, P0 + tf * s + Vector((x, 0, 0)))
    k(on_panel(BX(-.11, .11, -.027, .027, -.001, .003), (PX0 + PX1) / 2, .126), 'frame_dark')            # Anzeigenrahmen
    k(on_panel(BX(-.098, .098, -.02, .02, .002, .004), (PX0 + PX1) / 2, .126), 'rcy_lcd')
    bm = text_bm('SCRAP 25 %', height=.018, width=.16, font='din'); R(bm, -PI / 2, 'X'); k(on_panel(move(bm, (0, 0, .0045)), (PX0 + PX1) / 2, .126), 'frame_dark')
    for x, mat in ((PX0 + .05, 'rcy_btn_g'), (PX0 + .11, 'hazard_y')):
        k(on_panel(CY(.024, .008, (0, 0, 0), seg=14), x, .042), 'rcy_steel')
        k(on_panel(CY(.017, .016, (0, 0, .006), seg=14), x, .042), mat, bev=(.003, 1))
    k(on_panel(CY(.016, .012, (0, 0, 0), seg=10), PX1 - .05, .042), 'gun_steel')                    # Schlüsselschalter
    k(on_panel(B(.004, .018, .006, 0, 0, .011), PX1 - .05, .042), 'frame_dark')
    k(on_panel(B(.008, .004, .02, 0, 0, .012), PX1 - .052, .044), 'brass')
    for i, s_ in enumerate(('START', 'RESET', 'KEY')):
        bm = text_bm(s_, height=.008, font='din'); R(bm, -PI / 2, 'X')
        k(on_panel(move(bm, (0, 0, .0045)), (PX0 + .05, PX0 + .11, PX1 - .05)[i], .08), 'paint_w')
    # Not-Aus oben auf dem Pult: gelber Ring, roter Pilz
    NA = Vector(((PX0 + PX1) / 2 + .06, BY0 - .035, .97))
    k(CY(.045, .006, NA, seg=16), 'hazard_y'); k(CY(.03, .028, NA + Vector((0, 0, .006)), seg=12), 'frame_dark', bev=(.003, 1))
    k(dome(.038, at=tuple(NA + Vector((0, 0, .034))), seg=14, rings=4, h=.024), 'rcy_btn_r')
    bm = text_bm('NOT-AUS', height=.008, font='din'); R(bm, -PI / 2, 'X'); k(move(bm, NA + Vector((0, -.03, .0065))), 'hazard_k')
    for i in range(2): k(CY(.006, .006, (PX0 + .025 + i * .025, BY0 - .02, .97), seg=8), ('rcy_btn_g', 'rcy_btn_r')[i])   # Kontrollleuchten
    # Kabel von der Tafel nach unten/hinten (Wellrohr), Kabelverschraubung
    k(CY(.014, .02, (PX1 - .04, BY0 - .07, .64), seg=8), 'frame_dark')
    k(tube([(PX1 - .04, BY0 - .07, .635), (PX1 - .04, BY0 - .07, .45), (PX1 + .005, BY0 - .03, .32), (BX1 + .012, BY0 + .1, .2), (BX1 + .012, .2, .14), (BX1 + .012, BY1 - .06, .12)], .011, 6), 'rubber')
    # ================================================================ rechte Seite: Wartungstür mit Scharnieren und Griff, Lüftungsschlitze, Typenschild
    k(BX(BX1, BX1 + .006, -.3, .3, .2, .86), 'rcy_body_d', bev=(.003, 1))
    for z in (.27, .78): k(CY(.012, .07, (BX1 + .014, .3, z), seg=8), 'rcy_steel')
    k(B(.02, .1, .03, BX1 + .016, -.24, .52), 'frame_dark', bev=(.004, 1))
    for z in frange(.62, .8, .03): k(BX(BX1 + .006, BX1 + .016, -.12, .14, z, z + .012), 'rcy_body_d')
    k(B(.003, .16, .07, BX1 + .0075, .08, .32), 'chrome', bev=(.001, 1))
    bm = text_bm('C&C RX-400 SHREDDER', height=.012, width=.14, font='din'); R(bm, PI / 2, 'Z'); k(move(bm, (BX1 + .0095, .08, .34)), 'frame_dark')
    bm = text_bm('400 V · 7,5 kW', height=.009, width=.12, font='din'); R(bm, PI / 2, 'Z'); k(move(bm, (BX1 + .0095, .08, .305)), 'frame_dark')
    # ================================================================ Front: Beschriftung, Warnaufkleber, Kratzer, Schrauben
    warn_sticker(k, WX1 + .14, .55, BY0, .055)
    warn_sticker(k, BX0 + .062, .55, BY0, .042)
    bm = text_bm('KEINE HAND IN DEN TRICHTER', height=.016, width=.3, font='din'); k(move(bm, ((WX0 + WX1) / 2, BY0 - .0012, WZ1 + .098)), 'paint_w')
    bm = text_bm('NO HANDS · METAL SCRAP ONLY', height=.013, width=.3, font='din'); k(move(bm, ((WX0 + WX1) / 2, BY0 - .0012, WZ1 + .07)), 'paint_w')
    for x, z, L_, a in ((BX0 + .05, .3, .08, .4), (WX1 + .05, .3, .06, -.3), (BX0 + .1, .82, .05, .1), (WX1 + .12, .2, .09, .7)):
        s = Vector((x, BY0 - .0012, z)); e = s + Vector((math.cos(a) * L_, 0, math.sin(a) * L_)); k(bar(s, e, .003, .0006), 'paint_w')
    k(dots_y([(rnd.uniform(BX0 + .03, BX1 - .03), rnd.uniform(KZ + .06, .3)) for _ in range(8)], BY0 - .0013, .012, .006), 'rcy_rust')
    for x in (BX0 + .015, BX1 - .015):
        for z in frange(.2, .95, .25): k(rivet((x, BY0 - .0005, z), '-y', .007), 'gun_steel')
    # Delle vorn links (eingedrückte Platte mit Lackabplatzer)
    bm = disc(.035, 0, 9, 0, 0, .7, .35, seed=3); R(bm, PI / 2, 'X'); k(move(bm, (BX0 + .07, BY0 - .0014, .42)), 'rcy_scrap')
    # ================================================================ Auswurfrutsche links (Blechkanal) + Gitterbox
    cd_ = (CE - CS).normalized(); nz = Vector((-cd_.z, 0, cd_.x))                                         # nz: senkrecht zur Rutsche nach oben
    if nz.z < 0: nz = -nz
    RWID, RH_ = .28, .14
    for s in (-1, 1):
        k(bar(CS + Vector((0, s * (RWID / 2 - .006), 0)), CE + Vector((0, s * (RWID / 2 - .006), 0)), RH_, .012, nh=(0, s, 0)), 'rcy_body_d', bev=(.003, 1))
    k(bar(CS - nz * (RH_ / 2 - .006), CE - nz * (RH_ / 2 - .006), RWID, .012, nh=tuple(nz)), 'rcy_body_d', bev=(.003, 1))
    k(bar(CS + nz * (RH_ / 2 - .006), CE + nz * (RH_ / 2 - .006), RWID, .012, nh=tuple(nz)), 'rcy_body_d', bev=(.003, 1))
    k(bar(CS - nz * (RH_ / 2 - .014), CE - nz * (RH_ / 2 - .014), RWID - .03, .002, nh=tuple(nz)), 'rcy_scrap')   # blank gescheuerte Laufbahn
    k(BX(BX0 - .012, BX0, -RWID / 2 - .03, RWID / 2 + .03, CS.z - RH_ / 2 - .03, CS.z + RH_ / 2 + .03), 'rcy_steel', bev=(.003, 1))   # Anschlussflansch
    for y in (-RWID / 2 - .015, RWID / 2 + .015):
        for z in (CS.z - RH_ / 2 - .015, CS.z + RH_ / 2 + .015): k(CY(.007, .008, (BX0 - .016, y, z), 'X', seg=6), 'gun_steel')
    # Rost-/Öltropfen an der Mündung
    k(bar(CE - nz * (RH_ / 2) + Vector((0, -.05, 0)), CE - nz * (RH_ / 2) + Vector((0, -.05, -.02)), .006, .003), 'rcy_oil')
    # Gitterbox (verzinkt, gelbe Eckpfosten, Drahtgitter, Vorderwand halbhoch, Boden aus Blech)
    k(BX(GX0, GX1, GY0, GY1, .0, .1), 'rcy_galv', bev=(.004, 1))
    for x in (GX0 + .05, GX1 - .05):
        k(BX(x - .04, x + .04, GY0 + .02, GY1 - .02, 0, .015), 'rcy_galv')
    k(BX(GX0 + .02, GX1 - .02, GY0 + .02, GY1 - .02, .1, .108), 'rcy_galv')
    for sx in (-1, 1):
        for sy in (-1, 1):
            cx, cy = (GX0 if sx < 0 else GX1), (GY0 if sy < 0 else GY1)
            k(BX(cx, cx - sx * .05, cy, cy - sy * .006, .1, GH), 'rcy_ylw', bev=(.002, 1))                # Winkelprofil
            k(BX(cx, cx - sx * .006, cy, cy - sy * .05, .1, GH), 'rcy_ylw', bev=(.002, 1))
            k(CY(.016, .03, (cx - sx * .026, cy - sy * .026, GH), seg=8, r2=.009), 'rcy_galv')
    WS, wt = .045, .0028
    def grid_y(x0, x1, z0, z1, y, inn):
        for x in frange(x0, x1, WS): k(BX(x - wt, x + wt, y - wt, y + wt, z0, z1), 'rcy_wire')
        for z in frange(z0 + .02, z1 - .01, WS): k(BX(x0 - .008, x1 + .008, y + inn * .0056 - wt, y + inn * .0056 + wt, z - wt, z + wt), 'rcy_wire')
    def grid_x(y0, y1, z0, z1, x, inn):
        for y in frange(y0, y1, WS): k(BX(x - wt, x + wt, y - wt, y + wt, z0, z1), 'rcy_wire')
        for z in frange(z0 + .02, z1 - .01, WS): k(BX(x + inn * .0056 - wt, x + inn * .0056 + wt, y0 - .008, y1 + .008, z - wt, z + wt), 'rcy_wire')
    grid_y(GX0 + .05, GX1 - .05, .108, GH - .02, GY1 - .01, -1)
    grid_y(GX0 + .05, GX1 - .05, .108, .36, GY0 + .01, 1)                                          # vorn halbhoch
    grid_x(GY0 + .05, GY1 - .05, .108, GH - .02, GX0 + .01, 1)
    grid_x(GY0 + .05, GY1 - .05, .108, GH - .02, GX1 - .01, -1)
    k(BX(GX0 + .05, GX1 - .05, GY0, GY0 + .02, .34, .37), 'rcy_galv', bev=(.003, 1))               # Brüstung vorn
    k(BX(GX0 + .05, GX1 - .05, GY1 - .02, GY1, GH - .03, GH), 'rcy_galv', bev=(.003, 1))
    for x in (GX0, GX1 - .02): k(BX(x, x + .02, GY0 + .05, GY1 - .05, GH - .03, GH), 'rcy_galv', bev=(.003, 1))
    k(BX(GX0 + .1, GX1 - .1, GY0 - .002, GY0 + .002, .2, .3), 'paper')                               # Begleitzettel
    bm = text_bm('SCRAP · SCHROTT', height=.018, width=.24, font='din'); k(move(bm, ((GX0 + GX1) / 2, GY0 - .0025, .272)), 'frame_dark')
    bm = text_bm('NE / FE  MIX', height=.014, width=.2, font='din'); k(move(bm, ((GX0 + GX1) / 2, GY0 - .0025, .232)), 'frame_dark')
    k(dots_y([(rnd.uniform(GX0 + .05, GX1 - .05), rnd.uniform(.02, .09)) for _ in range(5)], GY0 - .001, .015, .004), 'rcy_rust')
    # ================================================================ Schild als Prallwand hinter dem Trichter
    sx0, sx1, sz0, sz1 = SIGN; SY = HY1 - .01
    for x in (sx0 + .04, sx1 - .04):
        k(BX(x - .018, x + .018, SY + .02, SY + .056, BZ - .03, sz1 - .02), 'rcy_steel', bev=(.003, 1))
        for z in (sz0 + .04, sz1 - .06): k(B(.044, .006, .012, x, SY + .017, z), 'rubber')              # Kabelbinder
    k(BX(sx0, sx1, SY, SY + .018, sz0, sz1), 'rcy_green', bev=(.004, 1))
    for (a, b, c, d) in ((sx0 + .012, sx1 - .012, sz1 - .022, sz1 - .012), (sx0 + .012, sx1 - .012, sz0 + .012, sz0 + .022)):
        k(BX(a, b, SY - .0012, SY, c, d), 'paint_w')
    recycle_symbol(k, sx0 + .12, (sz0 + sz1) / 2 + .01, SY - .0015, .085)
    tx = (sx0 + .22 + sx1) / 2
    k(move(text_bm('RECYCLING · SCRAP', height=.078, width=.7, font='impact'), (tx, SY - .002, sz1 - .085)), 'paint_w')
    k(move(text_bm('WERTSTOFFE · METALL', height=.04, width=.56, font='din'), (tx, SY - .002, sz1 - .175)), 'paint_w')
    k(move(text_bm('PARTS · MODS · AMMO  =  25 % CASH', height=.028, width=.62, font='din'), (tx, SY - .002, sz0 + .05)), 'hazard_y')
    for x in (sx0 + .02, sx1 - .02):
        for z in (sz0 + .03, sz1 - .03): k(CY(.006, .004, (x, SY - .002, z), 'Y', seg=6), 'gun_steel')
    k(dots_y([(sx1 - .08, sz0 + .1), (sx0 + .05, sz0 + .07), (sx1 - .2, sz0 + .03)], SY - .0025, .014, .003), 'paint_w')   # Kratzer
    k(bar(Vector((sx1 - .05, SY - .0026, sz0 + .02)), Vector((sx1 - .05, SY - .0026, sz0 - .06)), .006, .002), 'rcy_rust')   # Rostfahne
    # ================================================================ Warnleuchte auf Mast (Kuppel durchscheinend, Drehspiegel = Teil)
    k(CY(.018, BEA.z - BZ, (BEA.x, BEA.y, (BZ + BEA.z) / 2)), 'rcy_steel', bev=(.002, 1))
    k(B(.07, .07, .008, BEA.x, BEA.y, BZ), 'rcy_steel', bev=(.002, 1))
    k(CY(.052, .03, (BEA.x, BEA.y, BEA.z + .015), seg=16), 'frame_dark', bev=(.003, 1))
    k(dome(.048, at=(BEA.x, BEA.y, BEA.z + .03), seg=16, rings=4, h=.075), 'rcy_dome')
    k(CY(.05, .012, (BEA.x, BEA.y, BEA.z + .036), seg=16), 'rcy_dome')
    k(tube([(BEA.x, BEA.y + .02, BEA.z - .02), (BEA.x, BEA.y + .03, BEA.z - .3), (BEA.x - .02, BY1 - .02, BZ + .02)], .006, 5), 'rubber')
    # ================================================================ Getriebemotor hinten, Kabel zum CEE-Stecker
    MZ, MYc = .3, BY1 + .11
    k(B(.36, .18, .04, .45, MYc, KZ), 'rcy_steel', bev=(.004, 1))                                     # Konsole
    k(BX(.29, .61, BY1 - .003, MYc + .09, KZ, KZ + .02), 'rcy_steel')
    k(CY(.11, .26, (.42, MYc, MZ), 'X', seg=16), 'rcy_body_d', bev=(.006, 1))                          # Motor
    for x in frange(.31, .53, .03): k(CY(.118, .01, (x, MYc, MZ), 'X', seg=16), 'rcy_body_d')          # Kühlrippen
    k(CY(.1, .04, (.57, MYc, MZ), 'X', seg=16), 'frame_dark', bev=(.004, 1))                          # Lüfterhaube
    for i in range(8): a = i * PI / 4; k(B(.004, .06, .006, .592, MYc + math.cos(a) * .05, MZ + math.sin(a) * .05 - .003, rz=0), 'rcy_dark')
    k(B(.12, .1, .07, .42, MYc, MZ + .1), 'rcy_body_d', bev=(.004, 1))                                  # Klemmenkasten
    k(B(.14, .14, .18, .24, MYc, MZ - .1), 'rcy_steel', bev=(.006, 1))                                # Getriebe
    k(CY(.03, .08, (.24, (BY1 + MYc) / 2, MZ), 'Y', seg=10), 'rcy_steel')                               # Welle ins Gehäuse
    k(disc(.07, KZ + .021, 9, .38, MYc, .6, .3, seed=11), 'rcy_oil')                                   # Öl auf der Konsole
    k(dots_y([(.1, .4), (-.15, .27), (.62, .7)], BY1 + .0015, .02, .01), 'rcy_rust')
    k(CY(.012, .03, (.42, MYc + .05, MZ + .12), 'Y', seg=8), 'frame_dark')
    cab = [(.42, MYc + .06, MZ + .12), (.44, MYc + .12, MZ + .02), (.47, MYc + .14, .03), (.36, MYc + .16, .011), (.1, MYc + .13, .011), (-.05, MYc + .16, .011)]
    k(tube(cab, .013, 6), 'rubber')
    k(CY(.03, .11, (-.105, MYc + .16, .03), 'X', seg=10), 'rcy_plug', bev=(.004, 1))                  # CEE-Stecker (liegt auf dem Boden)
    k(CY(.022, .03, (-.175, MYc + .16, .03), 'X', seg=8), 'frame_dark')
    # ================================================================ Boden: Ölflecken, Späne, Schraube
    for i, (x, y, rr_) in enumerate(((.62, BY0 - .2, .11), (.1, BY0 - .12, .07), (-.45, GY0 - .1, .05), (.4, BY1 + .25, .09))):
        k(disc(rr_, .0012 + i * .0002, 11, x, y, .65, .35, seed=50 + i), 'rcy_oil')
    for i in range(10):
        k(B(rnd.uniform(.01, .025), rnd.uniform(.004, .012), .004, rnd.uniform(-.75, .2), rnd.uniform(-.55, -.3), .0015, rz=rnd.uniform(0, PI)), rnd.choice(('rcy_scrap', 'rcy_copper', 'rcy_scrap_d')))
    # ================================================================ Marken
    mark('m_in', (MX, 0, HZ), r, w=round(HX1 - HX0, 3), d=round(HY1 - HY0, 3), h=round(HZ - BZ, 3), throat=json.dumps([TX0, TX1, TY0, TY1]))
    mark('m_stand', (MX, BY0 - .75, 0), r)
    mark('m_out', tuple(CE - nz * .02), r)
    mark('m_win', ((WX0 + WX1) / 2, BY0 - .03, RZ), r)
    mark('m_bin', ((GX0 + GX1) / 2, 0, .108), r, w=round(GX1 - GX0 - .1, 3), d=round(GY1 - GY0 - .1, 3), h=round(GH - .108, 3))
    mark('light_warn', (BEA.x, BEA.y, BEA.z + .07), r, color='#ff8a1e', power=40, kind='point')
    body = k.done('p_recycle.body', r)
    # ================================================================ Teile
    build_roll(r, 'roll_l', RX[0], 0.0, 1)
    build_roll(r, 'roll_r', RX[1], .63, -1)
    # Pendelklappe an der Mündung (Scharnier oben quer, hängt senkrecht nach unten vor der Öffnung)
    kf = Kit('flap'); hinge = CE + nz * (RH_ / 2) - cd_ * .005
    kf(CY(.009, RWID + .02, hinge, 'Y', seg=8), 'rcy_steel')
    kf(BX(hinge.x - .008, hinge.x + .002, -RWID / 2 + .01, RWID / 2 - .01, hinge.z - RH_ - .03, hinge.z - .006), 'rubber', bev=(.002, 1))
    for y in frange(-RWID / 2 + .05, RWID / 2 - .05, .06): kf(BX(hinge.x - .011, hinge.x - .008, y - .002, y + .002, hinge.z - RH_ - .02, hinge.z - .02), 'rcy_scrap_d')
    kf.done('p_recycle.flap', r, pivot=tuple(hinge), part='flap', axis='y', open=.9)
    # Drehspiegel + Lampe in der Warnleuchte
    kc = Kit('beacon'); bc = Vector((BEA.x, BEA.y, BEA.z + .03))
    kc(CY(.012, .04, bc + Vector((0, 0, .02)), seg=8), 'rcy_bulb')
    bm = loft([[bc + Vector((.034 * math.cos(a), .034 * math.sin(a), z)) for a in [(-.8 + 1.6 * i / 6) + PI / 2 for i in range(7)]] for z in (.008, .06)])
    kc(bm, 'chrome', sharp=60)
    kc(CY(.02, .006, bc + Vector((0, 0, .006)), seg=10), 'frame_dark')
    kc.done('p_recycle.beacon', r, pivot=tuple(bc), part='beacon', axis='z', spin=1)
    # Schrotthaufen in der Gitterbox (Ursprung = Boden der Box); das Spiel schiebt ihn je Füllstand hoch
    ks = Kit('scrap'); rs = random.Random(5); bx, by, bz = (GX0 + GX1) / 2, 0, .108
    hill = dome(.19, at=(bx, by, bz - .02), seg=12, rings=4, h=.17); jitter(hill, .015, seed=4); bmesh.ops.scale(hill, vec=(1.05, 1.15, 1), verts=hill.verts, space=Matrix.Translation((-bx, -by, -(bz - .02))))
    ks(hill, 'rcy_scrap_d')
    for i in range(26):
        a = rs.uniform(0, 2 * PI); rr = rs.uniform(0, .17); x = bx + math.cos(a) * rr; y = by + math.sin(a) * rr * 1.1
        h = .14 * max(0, 1 - (rr / .2) ** 2) + bz - .02; kind_ = rs.random()
        if kind_ < .35:   # verbogenes Blech
            bm = B(rs.uniform(.05, .1), rs.uniform(.03, .06), .004, 0, 0, 0); R(bm, rs.uniform(-.6, .6), 'X'); R(bm, rs.uniform(-.6, .6), 'Y'); R(bm, rs.uniform(0, PI), 'Z')
            ks(move(bm, (x, y, h)), rs.choice(('rcy_scrap', 'rcy_body', 'gun_black')))
        elif kind_ < .6:  # Laufstück / Rohr
            bm = CY(rs.uniform(.009, .016), rs.uniform(.06, .13), (0, 0, 0), 'X', seg=6); R(bm, rs.uniform(-.4, .4), 'Y'); R(bm, rs.uniform(0, PI), 'Z')
            ks(move(bm, (x, y, h + .01)), rs.choice(('gun_metal', 'rcy_scrap')))
        elif kind_ < .75: # Feder
            for j in range(4): ks(torus(.012, .0025, at=(x + j * .009, y, h + .012), seg=8, seg2=3, axis='X'), 'gun_steel')
        elif kind_ < .9:  # Schredderstreifen
            bm = bar(Vector((0, 0, 0)), Vector((rs.uniform(.04, .08), 0, rs.uniform(.0, .03))), .012, .003); R(bm, rs.uniform(0, PI), 'Z')
            ks(move(bm, (x, y, h)), rs.choice(('rcy_scrap', 'rcy_copper')))
        else:             # Griffstück / Kunststoffbrocken
            bm = B(rs.uniform(.03, .05), rs.uniform(.02, .03), rs.uniform(.03, .05), 0, 0, 0); jitter(bm, .004, seed=i); R(bm, rs.uniform(0, PI), 'Z')
            ks(move(bm, (x, y, h - .01)), rs.choice(('gun_black', 'gun_tan', 'gun_od')))
    ks.done('p_recycle.scrap', r, pivot=(bx, by, bz), part='scrap', axis='z')
    # ================================================================ Physik
    colx(r, BX0, BX1, BY0, BY1, 0, BZ - .002)                                                         # Gehäuse (Oberseite = Trichterboden)
    colx(r, .16, .63, BY1, MYc + .12, 0, MZ + .17)                                                    # Motor + Getriebe
    colx(r, PX0, PX1, BY0 - .16, BY0, .64, .97)                                                       # Bedientafel
    colx(r, GX0, GX1, GY0, GY1, 0, .36)                                                               # Gitterbox (Brüstung vorn)
    colx(r, GX0, GX1, GY1 - .03, GY1, .36, GH)                                                        # Gitterbox hinten oben
    colx(r, BX0 - .27, BX0, -RWID / 2, RWID / 2, CE.z - .08, CS.z + RH_ / 2 + .01)                     # Rutsche
    # Trichter: Boden (Schacht) + vier schräge Wände (8 mm dick, liegen auf der Innenfläche)
    colx(r, TX0, TX1, TY0, TY1, BZ - .03, BZ + .005)
    ax = math.atan2(HZ - BZ, (TY0 - HY0)); ay = math.atan2(HZ - BZ, (TX0 - HX0))
    Lf = math.hypot(HZ - BZ, TY0 - HY0); Ls = math.hypot(HZ - BZ, TX0 - HX0)
    for s in (-1, 1):
        cy_ = s * (HY1 + TY1) / 2; colr(r, HX1 - HX0, Lf, .03, (MX, cy_ + s * .012, (HZ + BZ) / 2 - .012), rx=s * ax)
        cx_ = MX + s * ((HX1 - HX0) + (TX1 - TX0)) / 4; colr(r, Ls, HY1 - HY0, .03, (cx_ + s * .012, 0, (HZ + BZ) / 2 - .012), ry=-s * ay)
    colx(r, sx0, sx1, SY, SY + .06, BZ, sz1)                                                          # Schild + Pfosten (Prallwand)
    colx(r, BEA.x - .055, BEA.x + .055, BEA.y - .055, BEA.y + .055, BZ, BEA.z + .11)                   # Leuchtenmast
    return r

# ================================================================ Bau, Prüfung, Export, Vorschau
clear_scene()
for m in list(bpy.data.materials): bpy.data.materials.remove(m)
roots = [build()]
bpy.context.view_layer.update()
bad = check_cols(roots)
REQ = ['m_in', 'm_stand', 'm_out', 'm_win', 'm_bin', 'light_warn', 'p_recycle.roll_l', 'p_recycle.roll_r', 'p_recycle.flap', 'p_recycle.beacon', 'p_recycle.scrap']
r0 = roots[0]; names = {o.name for o in _desc(r0)}
bad += [f'fehlt {n}' for n in REQ if n not in names]
nc = len([o for o in r0.children if o.get('col')])
if nc < 12: bad.append(f'nur {nc} col-Quader')
tris = mesh_tris(_desc(r0))
if tris > 22000: bad.append(f'{tris} Dreiecke > 22000')
ms = [o for o in _desc(r0) if o.type == 'MESH' and not o.get('col')]
pts = [o.matrix_world @ Vector(c) for o in ms for c in o.bound_box]
lo = [min(p[i] for p in pts) for i in range(3)]; hi = [max(p[i] for p in pts) for i in range(3)]
if hi[0] - lo[0] > 1.75 or hi[1] - lo[1] > 1.5: bad.append(f'zu groß: {hi[0]-lo[0]:.2f} × {hi[1]-lo[1]:.2f}')
# Walzen passen ins Fenster, Zähne berühren sich nicht
if RX[1] - RX[0] < 2 * .136 + .005: bad.append('Walzen zu dicht')
if RX[0] - .136 < WX0 or RX[1] + .136 > WX1 or RZ - .136 < WZ0 or RZ + .136 > WZ1: bad.append('Walzen ragen aus der Kammer')
print('CHECK', 'OK' if not bad else 'FEHLER'); [print('  ', b) for b in bad]
print(f'STAT p_recycle {tris} tris  {hi[0]-lo[0]:.2f} x {hi[1]-lo[1]:.2f} x {hi[2]-lo[2]:.2f} m  x {lo[0]:.2f}..{hi[0]:.2f}  y {lo[1]:.2f}..{hi[1]:.2f}  col {nc}')
for i, o in enumerate(ms):
    ao(o, keep=ms, dist=.3, strength=.55)
    wear(o, bottom=.35, seed=i + 7)
export_lib(roots, 'recycle')
if not NOPREV:
    prev_ao_materials()
    for o in _desc(r0): o.hide_render = bool(o.get('col'))
    preview('recycle', (-1.5, -2.6, 1.9), (0, 0, .7), lens=32, res=(1280, 900))
    preview('recycle-2', (1.9, -1.7, 1.6), (.2, 0, .8), lens=32, res=(1280, 900))
    preview('recycle-win', (.2, -1.1, .75), (.2, 0, .55), lens=35, res=(1100, 800))
    preview('recycle-top', (.26, -.9, 2.2), (.26, 0, 1.0), lens=32, res=(1100, 800))
    preview('recycle-back', (-.9, 2.0, 1.5), (0, 0, .6), lens=32, res=(1100, 800))
print('DONE', 'CHECK OK' if not bad else 'CHECK FEHLER')
