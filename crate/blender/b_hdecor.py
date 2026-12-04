# Crate & Caliber – Deko zum Selbst-Aufstellen (Laptop „Gestalten“ → Deko; Leon 03.12.2026: Halle und Labor gestalten) → crate/assets/hdecor.glb
#   /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python crate/blender/b_hdecor.py [-- --nopreview] [-- --only=hd_sofa]
#   danach (aus crate/): node tools/compress.mjs assets/hdecor.glb
# Achsen Blender: x rechts, y hinten, z oben. Vorderseite zeigt nach −y.
#   Bodenstücke (Prop kind = floor): Ursprung = Mitte Unterseite.  Wandstücke (kind = wall): Ursprung = Mitte der Rückseite (liegt an der Wand, y = 0),
#   das Stück ragt nach −y in den Raum. Props w, d, h = Maße (Platzieren, Abstände). noAutoCol = 1 (alle Kollisionen hier gebaut).
# Teile (Prop part, Ursprung = Drehpunkt): Uhr hand_h/hand_m/hand_s (axis y), Boxsack bag (Aufhängung, schwingt), Pokalvitrine t0…t11
# (ein Pokal je Erfolg sichtbar). Banner: Vorderseite des Tuchs im Material hd_banner (das Spiel legt das Firmenlogo darauf).
# Marke light_glow (color, power): Leuchten von Automat, Spielautomat, Neon, Vitrine.
import os
_B = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'b_bench.py'); _S = open(_B).read()
exec(compile(_S[:_S.index('# @@ENDE_HILFEN')], _B, 'exec'))          # core.py + Hilfen (Kit, col, text_bm, ao …)
NOPREV = '--nopreview' in ARGS
ONLY = next((a.split('=', 1)[1] for a in ARGS if a.startswith('--only=')), None)

PAL.update({
    'hd_leather':  ('#6b3a22', .55, 0),    'hd_leather_d': ('#4a2616', .6, 0),    'hd_leather_l': ('#8a5233', .5, 0),
    'hd_wood_d':   ('#3b2618', .6, 0),     'hd_wood':      ('#8a5f3b', .7, 0),    'hd_pallet':    ('#b48a58', .85, 0),
    'hd_pallet_d': ('#8e6a40', .85, 0),    'hd_wool':      ('#c7b48c', .95, 0),   'hd_wool_r':    ('#8e2f26', .95, 0),
    'hd_pot':      ('#8c8a84', .9, 0),     'hd_pot_d':     ('#6c6a65', .9, 0),    'hd_soil':      ('#2b1f16', .98, 0),
    'hd_bark':     ('#5c3d25', .95, 0),    'hd_leaf':      ('#2f6b2e', .7, 0),    'hd_leaf_d':    ('#1f4d22', .7, 0),
    'hd_leaf_y':   ('#8a9a35', .75, 0),    'hd_stem':      ('#4c6b2a', .8, 0),    'hd_leaf_l':    ('#5c9a3c', .65, 0),
    'hd_coir':     ('#7a5a36', .98, 0),    'hd_tag':       ('#f2efe6', .8, 0),
    'hd_inox':     ('#b9bec3', .3, .9),    'hd_steel_b':   ('#2b2e33', .5, .6),   'hd_black':     ('#151618', .7, .1),
    'hd_butcher':  ('#a8784a', .6, 0),     'hd_cup':       ('#efece6', .35, 0),   'hd_coffee':    ('#2a170c', .2, 0),
    'hd_gauge':    ('#f4f1e8', .4, 0),     'hd_red':       ('#c42a22', .45, .1),  'hd_glass_t':   ('#6d4a2a', .15, 0),
    'hd_vend':     ('#a8221c', .4, .3),    'hd_vend_d':    ('#6e1511', .45, .3),  'hd_vend_glow': ('#fff4e0', .3, 0),
    'hd_bottle_a': ('#d63a2a', .3, 0),     'hd_bottle_b':  ('#2f8fd8', .3, 0),    'hd_bottle_c':  ('#e8b821', .3, 0),
    'hd_bottle_d': ('#41b55a', .3, 0),     'hd_lcd':       ('#7dffa0', .3, 0),
    'hd_arc_side': ('#18181c', .5, .1),    'hd_arc_art1': ('#ff3f8e', .5, 0),     'hd_arc_art2':  ('#2ec5ff', .5, 0),
    'hd_arc_art3': ('#ffd23a', .5, 0),     'hd_tmold':    ('#e8c21d', .4, .2),    'hd_screen':    ('#0b1424', .2, 0),
    'hd_px_a':     ('#58f0ff', .4, 0),     'hd_px_b':     ('#ff5ad1', .4, 0),     'hd_px_c':      ('#ffe14a', .4, 0),
    'hd_marquee':  ('#ffe9b8', .3, 0),     'hd_coin':     ('#ff3b2a', .4, 0),
    'hd_bagred':   ('#9c1f1b', .55, 0),    'hd_tape_w':   ('#e6e2d8', .8, 0),    'hd_plate':     ('#232427', .5, .6),
    'hd_chain':    ('#9aa0a6', .35, .9),
    'hd_felt':     ('#5a1c22', .95, 0),    'hd_gold':     ('#d9a72e', .25, 1),   'hd_silver':    ('#c9ced3', .22, 1),
    'hd_bronze':   ('#a86a36', .3, 1),     'hd_led':      ('#fff1d6', .3, 0),    'hd_crystal':   ('#cfe8f2', .05, 0),
    'hd_rug_a':    ('#7a2324', .97, 0),    'hd_rug_b':    ('#22304a', .97, 0),   'hd_rug_c':     ('#d8c79f', .97, 0),
    'hd_rug_d':    ('#b8862f', .97, 0),
    'hd_clockface':('#f0ece0', .6, 0),
    'hd_dart_k':   ('#1a1a1a', .8, 0),     'hd_dart_c':   ('#e8dcbc', .8, 0),    'hd_dart_r':    ('#b5241f', .7, 0),
    'hd_dart_g':   ('#1f7a3a', .7, 0),     'hd_chalk':    ('#1f2a24', .95, 0),   'hd_chalk_w':   ('#d8d8d0', .95, 0),
    'hd_flight_a': ('#e0301e', .6, 0),     'hd_flight_b': ('#2a74d6', .6, 0),
    'hd_poster_bg':('#3c4430', .9, 0),     'hd_poster_fg':('#e3741e', .85, 0),   'hd_paper':     ('#e9e3d0', .9, 0),
    'hd_alu':      ('#9aa1a7', .35, .85),
    'hd_banner':   ('#d8d4c8', .85, 0),    'hd_cloth_b':  ('#2a2b2e', .9, 0),    'hd_brass':     ('#c29a3a', .3, 1),
    'hd_neon_c':   ('#3ff0ff', .4, 0),     'hd_neon_p':   ('#ff4fd8', .4, 0),    'hd_acryl':     ('#0e0f12', .15, .1),
    'hd_neon_y':   ('#ffb84a', .4, 0),     'hd_vend_w':   ('#f1ede4', .5, .1),   'hd_can':       ('#c9ced3', .25, .9),
})
EMIT.update({'hd_vend_glow': 1.0, 'hd_lcd': 1.6, 'hd_screen': .6, 'hd_px_a': 2.4, 'hd_px_b': 2.4, 'hd_px_c': 2.4, 'hd_marquee': 1.8,
             'hd_coin': 1.6, 'hd_led': 2.2, 'hd_neon_c': 4.0, 'hd_neon_p': 4.0, 'hd_neon_y': 4.0})
ALPHA.update({'hd_glass_t': .55, 'hd_crystal': .45})

def lathe(prof, seg=16, cx=0, cy=0, z0=0, cap0=True, cap1=True):
    """Drehkörper aus Profil [(r, z)] (unten → oben)."""
    return loft([circ(max(r, .0005), z0 + z, seg, cx, cy) for r, z in prof], cap0, cap1)

def leaf_bm(p0, yaw, elev, L, W, droop=.35, n=7, t=.004, curl=.18):
    """Blatt als dünne Schale: Mittelrippe gebogen (Anstieg elev, Durchhang droop), Breite W, leicht V-förmig (curl)."""
    h = Vector((math.cos(yaw), math.sin(yaw), 0)); z = Vector((0, 0, 1)); s = h.cross(z).normalized(); p0 = Vector(p0)
    bm = bmesh.new(); top = []; bot = []
    for i in range(n + 1):
        u = i / n; c = p0 + h * (L * math.cos(elev) * u) + z * (L * (math.sin(elev) * u - droop * u * u))
        w = W * (math.sin(math.pi * min(1, u * 1.08)) ** .8) * (1 if i < n else 0) + .002
        row_t = [c - s * w + z * (-curl * w), c + z * .002, c + s * w + z * (-curl * w)]
        top.append([bm.verts.new(v) for v in row_t]); bot.append([bm.verts.new(v - z * t) for v in row_t])
    for i in range(n):
        for j in range(2):
            bm.faces.new((top[i][j], top[i][j + 1], top[i + 1][j + 1], top[i + 1][j]))
            bm.faces.new((bot[i][j + 1], bot[i][j], bot[i + 1][j], bot[i + 1][j + 1]))
        for j in (0, 2):
            q = (top[i][j], top[i + 1][j], bot[i + 1][j], bot[i][j]); bm.faces.new(q if j == 0 else q[::-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm

def finish(r, kind, w, d, h, **props):
    r['kind'] = kind; r['w'] = round(w, 3); r['d'] = round(d, 3); r['h'] = round(h, 3); r['noAutoCol'] = 1
    for k, v in props.items(): r[k] = v
    return r

# ================================================================ Pflanze (Monstera am Kokosstab im Betonkübel)
def bez(a, c, b, n=6):
    a, c, b = Vector(a), Vector(c), Vector(b); return [a * (1 - t) ** 2 + c * 2 * t * (1 - t) + b * t * t for t in [i / n for i in range(n + 1)]]

def monstera(p0, yaw, elev, L, droop=.3, fold=.1, cut=True, t=.003):
    """Monstera-Blatt: herzförmig mit Buchten am Stielansatz, Schlitze vom Rand zur Mittelrippe, leicht gefaltet, hängende Spitze.
    Gibt (Blatt-bmesh, Punkte der Mittelrippe) zurück."""
    h = Vector((math.cos(yaw), math.sin(yaw), 0)); z = Vector((0, 0, 1)); sd = h.cross(z).normalized(); p0 = Vector(p0); Wm = L * .43
    def mid(u): return p0 + h * (L * math.cos(elev) * u) + z * (L * (math.sin(elev) * u - droop * u * abs(u)))
    def wid(u): return Wm * .82 * math.sqrt(max(0, 1 - (u / .15) ** 2)) if u < 0 else Wm * (1 - u) ** .55 * (.82 + .18 * min(1, u / .15))
    def inn(u): return .12 * Wm * (-u / .13) if u < 0 else 0
    def P(u, tt, sg, sk=0): return mid(u + sk) + sd * (sg * tt) + z * (fold * tt * (1 - 1.5 * max(u, 0)))
    us = [-.13, -.07, 0, .12, .24, .36, .48, .6, .72, .84, .93, 1.0]; bm = bmesh.new()
    def quad(a, b, c, d):
        vs = [bm.verts.new(v) for v in (a, b, c, d)]; f = bm.faces.new(vs); f.normal_update()
        if f.normal.z < 0: f.normal_flip()
        dn = z * t; g = bm.faces.new([bm.verts.new(v - dn) for v in (a, b, c, d)]); g.normal_update()
        if g.normal.z > 0: g.normal_flip()
    for i in range(len(us) - 1):
        ua, ub = us[i], us[i + 1]
        for sg in (-1, 1):
            wa, wb = wid(ua), wid(ub); ka = .42 if ua > 0 else 1; kb = .42 if (ub > 0 and ua > 0) else 1
            if not cut or ua <= 0 or ub >= .99:
                quad(P(ua, inn(ua), sg), P(ua, max(wa, inn(ua) + .002), sg), P(ub, max(wb, inn(ub) + .002), sg), P(ub, inn(ub), sg)); continue
            quad(P(ua, 0, sg), P(ua, wa * .42, sg), P(ub, wb * .42, sg), P(ub, 0, sg))
            uc = ua + (ub - ua) * .68                                                   # Lappen: endet vor dem nächsten → Schlitz
            quad(P(ua, wa * .42, sg), P(ua, wa, sg, .05), P(uc, wid(uc) * 1.02, sg, .07), P(uc, wid(uc) * .42, sg))
    return bm, [mid(u) + z * (.002 + 0 * u) for u in (0, .2, .4, .6, .8, .97)]

def build_plant():
    r = root('hd_plant'); k = Kit('hd_plant'); rs = random.Random(3); ZS = .53
    prof = [(.2, 0), (.215, .02), (.24, .1), (.27, .4), (.285, .52), (.295, .54), (.3, .56)]
    k(lathe(prof, 24), 'hd_pot', bev=(.006, 2))
    k(torus(.292, .018, at=(0, 0, .56), seg=24, seg2=6, axis='Z'), 'hd_pot_d')                       # Wulstrand
    for z_ in (.14, .3): k(torus(.25 + z_ * .1, .006, at=(0, 0, z_), seg=24, seg2=4, axis='Z'), 'hd_pot_d')   # Schalungsfugen
    k(lathe([(.25, 0), (.3, .012), (.315, .03), (.31, .034), (.27, .02)], 24), 'hd_pot_d')           # Untersetzer
    for a in (0, 2.1, 4.2): k(BX(-.02, .02, -.012, .012, 0, .012), 'hd_pot_d') if False else None
    k(disc(.275, ZS, 20, wob=.04, seed=2), 'hd_soil')
    for i in range(22):                                                                              # Rindenmulch + Kiesel
        a, rr = rs.uniform(0, 2 * PI), rs.uniform(.06, .25); x, y = rr * math.cos(a), rr * math.sin(a)
        if i % 3: b = B(rs.uniform(.02, .045), rs.uniform(.012, .028), .008, x, y, ZS); R(b, rs.uniform(0, PI), 'Z', (x, y, ZS)); k(b, 'hd_bark')
        else: k(dome(rs.uniform(.01, .018), at=(x, y, ZS), seg=6, rings=2, h=.008), 'hd_pot')
    # Kokosstab mit Schnur, Hauptstamm windet sich hoch, Luftwurzeln
    PT = 1.42; pole = cyl(.034, PT - ZS + .04, at=(0, 0, ZS - .04), seg=10); jitter(pole, .003, seed=4); k(pole, 'hd_coir')
    k(dome(.034, at=(0, 0, PT), seg=10, rings=3, h=.02), 'hd_coir')
    k(tube([(.037 * math.cos(i * .7), .037 * math.sin(i * .7), ZS + .03 + i * (PT - ZS - .06) / 90) for i in range(91)], .0035, seg=4), 'hd_wool')
    stem = [(.06 * math.cos(1 + i * .55), .06 * math.sin(1 + i * .55), ZS - .02 + i * .075) for i in range(13)]
    k(tube(stem, .017, seg=7), 'hd_stem')
    for i in (2, 4, 6, 8, 10): k(torus(.019, .005, at=stem[i], seg=8, seg2=4, axis='Z'), 'hd_leaf_d')            # Knoten
    for i, (n0, a) in enumerate(((3, .4), (6, 2.6), (8, 4.4))):                                      # Luftwurzeln
        p = Vector(stem[n0]); q = Vector((.17 * math.cos(a), .17 * math.sin(a), ZS)); k(tube(bez(p, (p + q) / 2 + Vector((.05 * math.cos(a), .05 * math.sin(a), .12)), q, 6), .0045, seg=4), 'hd_bark')
    # Blätter an gebogenen Stielen
    for i in range(12):
        yaw = i * 2.39996 + rs.uniform(-.25, .25); big = i < 8; L = rs.uniform(.3, .38) if big else rs.uniform(.17, .24)
        zc = rs.uniform(.95, 1.62) if big else rs.uniform(.72, 1.0); rad = rs.uniform(.16, .27) if big else rs.uniform(.2, .3)
        o = Vector((math.cos(yaw), math.sin(yaw), 0)); b = Vector(stem[min(12, 2 + i % 10)]) + o * .01; p0 = o * rad + Vector((0, 0, zc))
        k(tube(bez(b, o * (rad * .2) + Vector((0, 0, zc + .1)), p0, 7), .0085 if big else .006, seg=6), 'hd_stem')
        elev = rs.uniform(-.35, .2); mat = 'hd_leaf_y' if i == 10 else ('hd_leaf_d' if i % 3 == 0 else ('hd_leaf_l' if not big else 'hd_leaf'))
        lf, rib = monstera(p0, yaw + rs.uniform(-.35, .35), elev, L, droop=rs.uniform(.25, .5), fold=rs.uniform(.06, .16), cut=big)
        k(lf, mat); k(tube(rib, .0035 if big else .0025, seg=4), 'hd_leaf_l' if mat != 'hd_leaf_l' else 'hd_stem')
    sp = cyl(.016, .26, at=(0, 0, 0), seg=7, r2=.003); R(sp, .25, 'Y'); move(sp, (.02, .03, PT - .02)); k(sp, 'hd_leaf_l')   # neues, noch gerolltes Blatt
    lf, rib = monstera((.33, -.2, .012), -.6, 0, .2, droop=0, fold=.03, cut=True); k(lf, 'hd_leaf_y')            # abgefallenes Blatt
    k(BX(.15, .153, -.11, -.07, ZS - .02, ZS + .1), 'hd_tag'); k(BX(.1495, .15, -.105, -.075, ZS + .04, ZS + .09), 'hd_leaf')   # Pflanzstecker
    for i in range(3): k(BX(.1492, .1495, -.1, -.08, ZS + .012 + i * .008, ZS + .015 + i * .008), 'hd_black')
    o = k.done('hd_plant.body', r)
    col(r, .5, .5, .56, (0, 0, .28)); col(r, .5, .5, .9, (0, 0, 1.1))
    return finish(r, 'floor', .95, .95, 1.8)

# ================================================================ Ledersofa (Chesterfield-Art)
def build_sofa():
    r = root('hd_sofa'); k = Kit('hd_sofa'); rs = random.Random(5)
    W, D = 2.0, .9; AW = .2
    k(BX(-W / 2 + AW - .02, W / 2 - AW + .02, -D / 2 + .02, D / 2, .1, .42), 'hd_leather_d', bev=(.03, 2))   # Sockel
    for s in (-1, 1):                                                                                        # Armlehnen mit Rolle
        x0, x1 = sorted((s * (W / 2 - AW), s * W / 2))
        k(BX(x0, x1, -D / 2, D / 2, .1, .62), 'hd_leather', bev=(.035, 2))
        k(CY(.115, D + .02, ((x0 + x1) / 2, 0, .64), 'Y', seg=14), 'hd_leather', bev=(.01, 2))
        k(CY(.1, .02, ((x0 + x1) / 2, -D / 2 - .012, .64), 'Y', seg=14), 'hd_leather_d', bev=(.006, 2))      # Stirnscheibe
        for zz in frange(.2, .54, .11):                                                                      # Knöpfe außen
            for yy in frange(-.33, .33, .165): k(rivet((s * (W / 2 + .001), yy + (.08 if round(zz / .11) % 2 else 0), zz), '+x' if s > 0 else '-x', .012), 'hd_leather_d')
    k(BX(-W / 2 + AW, W / 2 - AW, D / 2 - .2, D / 2, .42, .82), 'hd_leather', bev=(.035, 2))                   # Rückenlehne
    k(CY(.11, W - 2 * AW + .1, (0, D / 2 - .1, .82), 'X', seg=14), 'hd_leather', bev=(.01, 2))
    for xx in frange(-.66, .66, .165):                                                                       # Knopfheftung Rücken
        for zz, off in ((.88, 0), (.78, .08)): k(rivet((xx + off, D / 2 - .21, zz), '-y', .011), 'hd_leather_d')
    cw = (W - 2 * AW) / 3
    for i in range(3):                                                                                       # Sitz- und Rückenkissen
        x = -W / 2 + AW + cw * (i + .5); sb = BX(x - cw / 2 + .006, x + cw / 2 - .006, -D / 2 + .01, D / 2 - .2, .42, .55)
        jitter(sb, .004, seed=i + 1); k(sb, 'hd_leather' if i != 1 else 'hd_leather_l', bev=(.04, 2))
        k(tube([(x - cw / 2 + .03, -D / 2 + .008, .515), (x + cw / 2 - .03, -D / 2 + .008, .515)], .006, seg=5), 'hd_leather_d')  # Keder
        bb = BX(x - cw / 2 + .01, x + cw / 2 - .01, -.02, .14, .0, .32); R(bb, -.2, 'X'); move(bb, (0, D / 2 - .24, .53)); jitter(bb, .004, seed=i + 9)
        k(bb, 'hd_leather', bev=(.045, 2))
    for x_, y_, r_ in ((.1, -.12, .07), (-.48, -.05, .05)): k(disc(r_, .5503, 12, cx=x_, cy=y_, wob=.25, seed=int(r_ * 100)), 'hd_leather_l')   # abgewetzte Stellen
    for s in (-1, 1):                                                                                        # Ziernägel um die Stirnscheiben
        xc = s * (W / 2 - AW / 2)
        for i in range(16): a = i * 2 * PI / 16; k(rivet((xc + .105 * math.cos(a), -D / 2 - .022, .64 + .105 * math.sin(a)), '-y', .006), 'hd_brass')
        for zz in frange(.14, .52, .045): k(rivet((xc + s * (AW / 2 - .012), -D / 2 - .001, zz), '-y', .006), 'hd_brass')
    k(tube([(-W / 2 + AW, D / 2 - .205, .935), (W / 2 - AW, D / 2 - .205, .935)], .006, seg=5), 'hd_leather_d')                  # Keder Rückenlehne
    pl = BX(-.2, .2, -.07, .07, -.2, .2); bmesh.ops.subdivide_edges(pl, edges=pl.edges, cuts=2, use_grid_fill=True)          # Zierkissen
    for v in pl.verts: f_ = (1 - (v.co.x / .2) ** 2 * .35) * (1 - (v.co.z / .2) ** 2 * .35); v.co.y *= f_ * 1.2
    R(pl, -.35, 'X'); R(pl, .5, 'Z'); move(pl, (W / 2 - AW - .26, D / 2 - .33, .72)); k(pl, 'hd_wool_r', bev=(.02, 2))
    for x in (-W / 2 + .08, W / 2 - .08):                                                                    # gedrechselte Füße
        for y in (-D / 2 + .08, D / 2 - .08): k(lathe([(.03, 0), (.035, .02), (.025, .06), (.04, .1)], 10, x, y), 'hd_wood_d', bev=(.003, 1))
    # Wolldecke über der linken Armlehne (Streifen)
    xa = -W / 2 + AW / 2; rings = []
    for i in range(9):
        a = -PI * .1 + PI * 1.05 * i / 8; zc = .64 + .13 * math.sin(a); xc = xa + .17 * math.cos(a) * -1
        rings.append([Vector((xc, -.32, zc)), Vector((xc, .12, zc)), Vector((xc + .006, .12, zc + .006)), Vector((xc + .006, -.32, zc + .006))])
    k(loft(rings, True, True), 'hd_wool')
    for i, yy in enumerate((-.24, -.1, .04)):
        st = [[p + Vector((0, 0, .002)) for p in [Vector((rg[0].x, yy, rg[0].z)), Vector((rg[0].x, yy + .04, rg[0].z)), Vector((rg[0].x + .004, yy + .04, rg[0].z + .004)), Vector((rg[0].x + .004, yy, rg[0].z + .004))]] for rg in rings]
        k(loft(st, True, True), 'hd_wool_r')
    k.done('hd_sofa.body', r)
    colx(r, -W / 2, W / 2, -D / 2, D / 2, 0, .42); colx(r, -W / 2, -W / 2 + AW, -D / 2, D / 2, .42, .76); colx(r, W / 2 - AW, W / 2, -D / 2, D / 2, .42, .76)
    colx(r, -W / 2 + AW, W / 2 - AW, D / 2 - .22, D / 2, .42, .93)
    return finish(r, 'floor', W, D, .93)

# ================================================================ Couchtisch aus einer Palette auf Rollen, Glasplatte, Kram
def build_table():
    r = root('hd_table'); k = Kit('hd_table'); rs = random.Random(8)
    W, D, Z = 1.2, .8, .1
    for i in range(7):                                                                                       # Deckbretter oben
        x = -W / 2 + .07 + i * (W - .14) / 6; b = BX(x - .065, x + .065, -D / 2, D / 2, Z + .22, Z + .24); jitter(b, .0015, seed=i)
        k(b, 'hd_pallet' if i % 2 else 'hd_pallet_d', bev=(.004, 1))
        for y in (-D / 2 + .05, 0, D / 2 - .05): k(rivet((x, y, Z + .2405), '+z', .006), 'hd_steel_b')       # Nagelköpfe
    for y in (-D / 2 + .05, 0, D / 2 - .05):
        k(BX(-W / 2, W / 2, y - .045, y + .045, Z + .14, Z + .22), 'hd_pallet_d', bev=(.004, 1))              # Querbretter
        for x in (-W / 2 + .05, 0, W / 2 - .05): k(BX(x - .05, x + .05, y - .045, y + .045, Z + .03, Z + .14), 'hd_pallet', bev=(.006, 1))   # Klötze
    for i in range(3):
        x = -W / 2 + .1 + i * (W - .2) / 2; k(BX(x - .07, x + .07, -D / 2, D / 2, Z + .01, Z + .03), 'hd_pallet_d', bev=(.003, 1))
    for x in (-W / 2 + .1, W / 2 - .1):                                                                      # Lenkrollen
        for y in (-D / 2 + .1, D / 2 - .1):
            k(BX(x - .045, x + .045, y - .045, y + .045, Z, Z + .01), 'hd_steel_b')
            k(BX(x - .03, x + .03, y - .012, y + .012, .035, Z), 'hd_steel_b', bev=(.003, 1))
            k(torus(.034, .014, at=(x, y, .048), seg=12, seg2=5, axis='Y'), 'hd_black')
    k(BX(-W / 2 + .03, W / 2 - .03, -D / 2 + .03, D / 2 - .03, Z + .247, Z + .259), 'glass', bev=(.003, 1))   # Glasplatte
    for x in (-W / 2 + .12, W / 2 - .12):
        for y in (-D / 2 + .12, D / 2 - .12): k(CY(.012, .007, (x, y, Z + .2435), 'Z', seg=8), 'hd_black')
    zt = Z + .259
    for i, (x, y, a, m) in enumerate(((-.32, .08, .3, 'hd_red'), (-.28, .02, .05, 'hd_bottle_b'))):          # Magazine
        mb = B(.21, .28, .006 + .002 * i, x, y, zt + i * .007); R(mb, a, 'Z', (x, y, 0)); k(mb, m, bev=(.002, 1))
    k(lathe([(.04, 0), (.042, .01), (.045, .1), (.047, .105)], 14, .22, -.1, zt), 'hd_cup', bev=(.002, 1))   # Becher
    k(disc(.04, zt + .085, 12, .22, -.1), 'hd_coffee')
    k(tube([(.267, -.1, zt + .085), (.3, -.1, zt + .075), (.3, -.1, zt + .03), (.267, -.1, zt + .022)], .007, seg=5), 'hd_cup')
    k(lathe([(.06, 0), (.065, .02), (.058, .028), (.045, .02)], 12, .3, .16, zt), 'glass')                    # Aschenbecher
    for i in range(3): k(rod((.3 + .02 * i, .16 - .01 * i, zt + .02), (.33 + .02 * i, .14, zt + .025), .004, seg=5), 'hd_cup')
    for i in range(5):                                                                                       # Spielkarten
        cb = B(.063, .088, .0012, .02 + i * .03, .12 - i * .01, zt + i * .0012); R(cb, .4 * i - .6, 'Z', (.02 + i * .03, .12, 0)); k(cb, 'hd_paper')
    for x in (-W / 2 + .05, 0, W / 2 - .05):                                                                  # Brandstempel auf den Klötzen
        t = text_bm('EPAL' if x == 0 else 'EUR', .022, .08, 'din'); move(t, (x, -D / 2 + .005 - .0012, Z + .085)); k(t, 'hd_steel_b')
    rb_ = B(.05, .16, .018, -.05, -.18, zt); R(rb_, .5, 'Z', (-.05, -.18, zt)); k(rb_, 'hd_black', bev=(.006, 2))         # Fernbedienung
    k(dots_z([(-.05 + .025 * math.cos(.5 + PI / 2) * (i - 2) * 1.0 + (j - 1) * .012 * math.cos(.5), -.18 + .025 * math.sin(.5 + PI / 2) * (i - 2) + (j - 1) * .012 * math.sin(.5)) for i in range(4) for j in range(3)], zt + .0185, .004, .004, rot=.5), 'hd_inox')
    k(CY(.045, .004, (.45, .22, zt + .002), 'Z', seg=14), 'hd_butcher')                                        # Untersetzer + Flasche
    k(lathe([(.03, 0), (.032, .01), (.032, .13), (.014, .18), (.013, .22), (.015, .225)], 12, .45, .22, zt + .004), 'hd_glass_t')
    k(CY(.0335, .06, (.45, .22, zt + .05), 'Z', seg=12), 'hd_paper'); k(CY(.016, .008, (.45, .22, zt + .229), 'Z', seg=10), 'hd_gold')
    k.done('hd_table.body', r)
    colx(r, -W / 2, W / 2, -D / 2, D / 2, 0, Z + .26)
    return finish(r, 'floor', W, D, .38)

# ================================================================ Kaffeestation (Schrank, Siebträgermaschine, Mühle, Tassen)
def build_coffee():
    r = root('hd_coffee'); k = Kit('hd_coffee'); W, D, CZ = 1.0, .6, .9
    k(BX(-W / 2, W / 2, -D / 2 + .03, D / 2, .08, CZ - .04), 'hd_steel_b', bev=(.008, 2))                    # Schrank
    k(BX(-W / 2 + .03, W / 2 - .03, -D / 2 + .06, D / 2 - .02, 0, .08), 'hd_black')                         # Sockel
    for s in (-1, 1):
        x0, x1 = sorted((s * .006, s * (W / 2 - .02)))
        k(BX(x0, x1, -D / 2 + .018, -D / 2 + .03, .1, CZ - .06), 'hd_steel_b', bev=(.004, 2))                # Türen
        k(BX(x0 + .03, x1 - .03, -D / 2 + .014, -D / 2 + .018, .14, CZ - .1), 'hd_black')                    # Füllung
        k(bar((s * .05, -D / 2 + .005, .55), (s * .05, -D / 2 + .005, .75), .014, .01), 'hd_inox', bev=(.003, 1))   # Griffe
    k(BX(-W / 2 - .01, W / 2 + .01, -D / 2, D / 2 + .005, CZ - .04, CZ), 'hd_butcher', bev=(.006, 2))        # Arbeitsplatte
    for i in range(12): k(BX(-W / 2 + i * W / 12, -W / 2 + i * W / 12 + .002, -D / 2 - .0005, D / 2, CZ - .035, CZ - .005), 'hd_wood')   # Leimfugen
    # Siebträgermaschine
    mx, my, MW, MD, MH = -.12, .04, .56, .44, .42
    k(BX(mx - MW / 2, mx + MW / 2, my - MD / 2, my + MD / 2, CZ + .03, CZ + MH), 'hd_inox', bev=(.012, 2))
    k(BX(mx - MW / 2 + .01, mx + MW / 2 - .01, my - MD / 2 - .004, my - MD / 2, CZ + .2, CZ + MH - .03), 'hd_steel_b', bev=(.004, 1))   # Front
    for x in (mx - MW / 2 + .03, mx + MW / 2 - .03):
        for y in (my - MD / 2 + .03, my + MD / 2 - .03): k(CY(.018, .03, (x, y, CZ + .015), 'Z', seg=8), 'hd_black')
    for x in (mx - MW / 2 + .02, mx + MW / 2 - .02): k(rod((x, my - MD / 2 + .03, CZ + MH + .03), (x, my + MD / 2 - .03, CZ + MH + .03), .006, seg=6), 'hd_inox')
    k(rod((mx - MW / 2 + .02, my - MD / 2 + .03, CZ + MH + .03), (mx + MW / 2 - .02, my - MD / 2 + .03, CZ + MH + .03), .006, seg=6), 'hd_inox')
    for x in (mx - .12, mx + .12):                                                                            # Brühgruppen + Siebträger
        k(CY(.045, .06, (x, my - MD / 2 - .02, CZ + .2), 'Z', seg=14), 'hd_inox', bev=(.003, 1))
        k(CY(.038, .03, (x, my - MD / 2 - .03, CZ + .16), 'Z', seg=14), 'hd_steel_b')
        k(rod((x, my - MD / 2 - .05, CZ + .155), (x, my - MD / 2 - .2, CZ + .145), .014, seg=8), 'hd_black')
        k(CY(.012, .03, (x, my - MD / 2 - .03, CZ + .125), 'Z', seg=8), 'hd_inox')
    k(BX(mx - MW / 2 + .02, mx + MW / 2 - .02, my - MD / 2 - .12, my - MD / 2 + .02, CZ + .03, CZ + .06), 'hd_inox', bev=(.003, 1))   # Abtropfschale
    k(dots_z([(mx - .22 + i * .04, my - MD / 2 - .05 + j * .04) for i in range(12) for j in range(2)], CZ + .0605, .012, .004), 'hd_black')
    for x, c in ((mx - .05, 'hd_red'), (mx + .05, 'hd_steel_b')):                                              # Manometer
        k(CY(.035, .012, (x, my - MD / 2 - .008, CZ + .33), 'Y', seg=16), 'hd_inox')
        k(CY(.03, .002, (x, my - MD / 2 - .015, CZ + .33), 'Y', seg=16), 'hd_gauge')
        k(bar((x, my - MD / 2 - .017, CZ + .33), (x + .02, my - MD / 2 - .017, CZ + .345), .003, .001), c)
    k(tube([(mx + MW / 2 - .04, my - MD / 2 - .01, CZ + .3), (mx + MW / 2 - .02, my - MD / 2 - .08, CZ + .28), (mx + MW / 2 - .01, my - MD / 2 - .12, CZ + .12)], .006, seg=6), 'hd_inox')   # Dampflanze
    k(CY(.012, .03, (mx + MW / 2 - .04, my - MD / 2 - .01, CZ + .3), 'Y', seg=8), 'hd_black')
    k(BX(mx - MW / 2 + .03, mx - MW / 2 + .07, my - MD / 2 - .01, my - MD / 2 - .002, CZ + .27, CZ + .3), 'hd_red', bev=(.002, 1))   # Schalter
    for i in range(6):                                                                                        # Tassen auf dem Wärmer
        x = mx - .2 + (i % 3) * .07; y = my - .05 + (i // 3) * .1
        k(lathe([(.025, 0), (.03, .01), (.034, .055)], 10, x, y, CZ + MH, cap1=False), 'hd_cup')
    # Mühle
    gx = .32
    k(BX(gx - .09, gx + .09, -.05, .15, CZ, CZ + .3), 'hd_black', bev=(.012, 2))
    k(lathe([(.04, 0), (.08, .12), (.09, .16)], 14, gx, .05, CZ + .3), 'hd_glass_t')
    k(CY(.092, .02, (gx, .05, CZ + .47), 'Z', seg=14), 'hd_black')
    k(BX(gx - .04, gx + .04, -.09, -.05, CZ + .1, CZ + .16), 'hd_inox')
    k(lathe([(.035, 0), (.04, .1), (.03, .12)], 10, .38, -.2, CZ), 'hd_inox', bev=(.002, 1))                 # Milchkännchen
    k(BX(.17, .29, -.26, -.14, CZ, CZ + .09), 'hd_black', bev=(.006, 1))                                      # Abklopfbehälter
    k(rod((.17, -.2, CZ + .07), (.29, -.2, CZ + .07), .007), 'hd_inox')
    yt = -D / 2 - .002                                                                                       # Kreidetafel an der linken Tür
    k(BX(-.44, -.12, yt - .012, yt, .42, .74), 'hd_wood', bev=(.004, 1)); k(BX(-.43, -.13, yt - .014, yt - .012, .43, .73), 'hd_chalk')
    for i, (txt, h_, z_) in enumerate((('COFFEE', .045, .67), ('ESPRESSO  $1', .022, .6), ('LATTE  $2', .022, .56), ('FOR STAFF ONLY', .016, .47))):
        t = text_bm(txt, h_, .27, 'din' if i else 'impact'); move(t, (-.28, yt - .0145, z_)); k(t, 'hd_chalk_w')
    k(tube([(-.42, yt - .015, .5), (-.4, yt - .015, .52), (-.38, yt - .015, .5)], .0015, seg=3), 'hd_chalk_w')
    k(rod((-.4, yt - .006, .74), (-.28, yt - .006, .8), .0012, seg=3), 'hd_black'); k(rod((-.16, yt - .006, .74), (-.28, yt - .006, .8), .0012, seg=3), 'hd_black')
    for i in range(6): k(lathe([(.03, 0), (.037, .09), (.039, .095)], 10, .42, .18, CZ + i * .016, cap1=False), 'hd_cup')   # Pappbecher-Stapel
    k(lathe([(.035, 0), (.037, .08), (.033, .09)], 10, .43, -.05, CZ), 'glass'); k(CY(.03, .05, (.43, -.05, CZ + .03), 'Z', seg=10), 'hd_cup')   # Zuckerdose
    k(lathe([(.02, 0), (.036, .01), (.03, .012)], 10, .43, -.05, CZ + .09), 'hd_inox')
    k.done('hd_coffee.body', r)
    colx(r, -W / 2, W / 2, -D / 2, D / 2, 0, CZ); colx(r, mx - MW / 2, mx + MW / 2, my - MD / 2 - .12, my + MD / 2, CZ, CZ + MH + .1)
    colx(r, gx - .09, gx + .09, -.05, .15, CZ, CZ + .49)
    return finish(r, 'floor', W, D, 1.4)

# ================================================================ Getränkeautomat
def build_vending():
    r = root('hd_vending'); k = Kit('hd_vending'); W, D, H = .95, .82, 1.92; y0 = -D / 2
    gx0, gx1, gz0, gz1 = -W / 2 + .05, .14, .52, 1.74; yi = y0 + .22
    k(BX(-W / 2, W / 2, yi, D / 2, .05, H), 'hd_vend', bev=(.02, 2))                                          # Gehäuse hinten
    for xa, xb, za, zb in ((-W / 2, gx0 - .028, .05, H), (gx1 + .028, W / 2, .05, H), (gx0 - .03, gx1 + .03, .05, gz0 - .028), (gx0 - .03, gx1 + .03, gz1 + .028, H)):
        k(BX(xa, xb, y0 + .02, yi + .01, za, zb), 'hd_vend', bev=(.012, 2))                                   # Rahmen um den Warenschacht
    k(BX(-W / 2 + .02, W / 2 - .02, y0 + .03, D / 2 - .02, .0, .05), 'hd_black')                              # Sockelblende
    k(BX(-W / 2 + .08, W / 2 - .08, -D / 2 + .1, D / 2 - .1, H, H + .012), 'hd_vend_d', bev=(.004, 1))        # Deckel mit Lüftungsschlitzen
    for i in range(9): k(BX(-.3 + i * .075, -.26 + i * .075, -.2, .2, H + .012, H + .014), 'hd_black')
    for s_ in (-1, 1):                                                                                       # Seitendekor: Welle + Schrift
        xs = s_ * (W / 2 + .0008)
        k(plate([(-.38, .25), (.38, .6), (.38, .95), (-.38, .55)], (xs, 0, 0), (0, 1, 0), (0, 0, 1), (s_, 0, 0), 0), 'hd_vend_w')
        k(plate([(-.38, .62), (.38, 1.02), (.38, 1.09), (-.38, .68)], (xs, 0, 0), (0, 1, 0), (0, 0, 1), (s_, 0, 0), 0), 'hd_vend_d')
        t = text_bm('ICE COLD', .16, .7, 'impact'); R(t, s_ * PI / 2, 'Z'); move(t, (xs + s_ * .0006, 0, 1.45)); k(t, 'hd_vend_w')
        t = text_bm('DRINKS', .07, .5, 'din'); R(t, s_ * PI / 2, 'Z'); move(t, (xs + s_ * .0006, 0, 1.3)); k(t, 'hd_vend_w')
    for x in (-W / 2 + .06, W / 2 - .06):
        for y in (y0 + .1, D / 2 - .1): k(CY(.03, .05, (x, y, .025), 'Z', seg=8), 'hd_black')
    for xa, xb, za, zb in ((gx0 - .03, gx0, gz0 - .03, gz1 + .03), (gx1, gx1 + .03, gz0 - .03, gz1 + .03), (gx0, gx1, gz0 - .03, gz0), (gx0, gx1, gz1, gz1 + .03)):
        k(BX(xa, xb, y0 + .003, y0 + .02, za, zb), 'hd_vend_d', bev=(.004, 1))                               # Fensterrahmen
    k(BX(gx0 - .03, gx1 + .03, yi - .012, yi + .002, gz0 - .03, gz1 + .03), 'hd_inox')                          # Innenraum: Rückwand
    for xa in (gx0 - .029, gx1 + .019): k(BX(xa, xa + .01, y0 + .02, yi, gz0, gz1), 'hd_black')                  # Seitenwände
    k(BX(gx0, gx1, y0 + .03, yi - .02, gz1 + .012, gz1 + .024), 'hd_led')                                # Innenlicht
    k(BX(gx0, gx1, y0 + .006, y0 + .009, gz0, gz1), 'glass')
    cols = ('hd_bottle_a', 'hd_bottle_b', 'hd_bottle_c', 'hd_bottle_d', 'hd_bottle_a')
    for j in range(5):                                                                                       # 5 Fächer mit Flaschen
        z = gz0 + .03 + j * (gz1 - gz0 - .04) / 5
        k(BX(gx0 - .02, gx1 + .02, y0 + .02, yi - .01, z - .012, z), 'hd_inox')
        for i in range(6):
            x = gx0 + .045 + i * (gx1 - gx0 - .08) / 5
            for dy, sg in ((.075, 8), (.15, 6)):                                                             # zwei Reihen hintereinander (hinten einfacher)
                if j % 2:
                    k(lathe([(.024, 0), (.03, .008), (.03, .105), (.025, .115)], sg, x, y0 + dy, z), cols[(i + j) % 5])
                    if sg == 8: k(CY(.024, .004, (x, y0 + dy, z + .117), 'Z', seg=8), 'hd_can'); k(CY(.0305, .035, (x, y0 + dy, z + .06), 'Z', seg=8), 'hd_vend_w')
                else:
                    k(lathe([(.026, 0), (.028, .01), (.028, .12), (.012, .17), (.011, .2)], sg, x, y0 + dy, z), cols[(i + j) % 5])
                    if sg == 8: k(CY(.012, .016, (x, y0 + dy, z + .205), 'Z', seg=6), 'hd_cup'); k(CY(.0285, .05, (x, y0 + dy, z + .075), 'Z', seg=8), 'hd_vend_w')
            k(tube([(x + .03 * math.cos(q * 1.4), y0 + .035 + q * .015, z + .05 + .03 * math.sin(q * 1.4)) for q in range(11)], .0022, seg=3), 'hd_can')   # Förderspirale
            k(BX(x - .02, x + .02, y0 + .019, y0 + .022, z - .01, z), 'hd_paper')                            # Preisschild
    k(BX(-W / 2 + .03, W / 2 - .03, y0 + .004, y0 + .02, gz1 + .04, H - .04), 'hd_vend_glow', bev=(.006, 1))   # Leuchtkopf
    for za, zb in ((gz1 + .035, gz1 + .05), (H - .05, H - .035)): k(BX(-W / 2 + .025, W / 2 - .025, y0 + .001, y0 + .02, za, zb), 'hd_vend_d', bev=(.003, 1))
    t = text_bm('ICE COLD', .075, .62, 'impact', extrude=.004); move(t, (0, y0 - .001, (gz1 + H) / 2)); k(t, 'hd_vend_d')
    for s_ in (-1, 1):
        for j in range(3): k(bar((s_ * (.36 + j * .025), y0 + .003, gz1 + .06), (s_ * (.39 + j * .025), y0 + .003, H - .06), .012, .001), 'hd_vend')
    px = .3                                                                                                  # Bedienleiste rechts
    k(BX(gx1 + .05, W / 2 - .04, y0 + .008, y0 + .02, .5, 1.7), 'hd_steel_b', bev=(.005, 1))
    k(BX(px - .07, px + .07, y0 + .004, y0 + .008, 1.5, 1.58), 'hd_lcd')
    for i in range(4):
        for j in range(3): k(B(.035, .012, .03, px - .05 + j * .05, y0 + .002, 1.2 + i * .07), 'hd_inox', bev=(.003, 1))
    k(BX(px - .02, px + .02, y0 + .002, y0 + .008, 1.06, 1.12), 'hd_black'); k(BX(px - .004, px + .004, y0, y0 + .002, 1.07, 1.11), 'hd_inox')   # Münzeinwurf
    k(BX(px - .05, px + .05, y0 + .002, y0 + .008, .86, .96), 'hd_black'); k(BX(px - .04, px + .04, y0, y0 + .002, .9, .91), 'hd_lcd')   # Geldschein
    k(BX(px - .04, px + .04, y0 + .002, y0 + .01, .62, .7), 'hd_inox', bev=(.004, 1))                         # Rückgabe
    k(BX(-W / 2 + .08, .14, y0 + .004, y0 + .02, .14, .4), 'hd_black', bev=(.006, 1))                         # Ausgabefach
    k(BX(-W / 2 + .1, .12, y0 + .001, y0 + .006, .2, .38), 'hd_vend_d', bev=(.004, 1))                        # Klappe
    k(bar((-W / 2 + .14, y0 + .0, .36), (.08, y0, .36), .012, .006), 'hd_inox')
    for z in frange(.15, .45, .03): k(BX(W / 2 + .0005, W / 2 + .002, -.2, .2, z, z + .012), 'hd_black')       # Lüftung seitlich
    st = B(.16, .002, .1, -.3, y0 + .004, .44); k(st, 'hd_paper')                                            # Aufkleber
    t = text_bm('NO REFUNDS', .018, .14, 'din'); move(t, (-.3, y0 + .002, .49)); k(t, 'hd_red')
    k.done('hd_vending.body', r)
    mark('light_glow', (0, y0 - .25, 1.2), r, color='#ffe2c4', power=.55)
    colx(r, -W / 2, W / 2, y0, D / 2, 0, H)
    return finish(r, 'floor', W, D, H)

# ================================================================ Spielautomat (eigener Entwurf „OVERDRIVE“)
def build_arcade():
    r = root('hd_arcade'); k = Kit('hd_arcade'); W = .7; T = .022
    prof = [(.42, 0), (-.38, 0), (-.38, .84), (-.5, .9), (-.5, .95), (-.3, 1.04), (-.3, 1.08), (-.2, 1.5), (-.3, 1.56), (-.3, 1.86), (.36, 1.86), (.42, 1.3)]
    for s in (-1, 1):                                                                                        # Seitenwände (Profil y-z, Dicke in x)
        pts = [(y, z) for y, z in prof]; bm = prism(pts, T); R(bm, PI / 2, 'Z'); move(bm, (s * (W / 2 - T / 2) + T / 2, 0, 0))
        k(bm, 'hd_arc_side', bev=(.004, 1))
        xs = s * (W / 2 + .0006)
        for (a, b), m in ((((.42, .1), (-.38, .55)), 'hd_arc_art1'), (((.42, .45), (-.22, 1.62)), 'hd_arc_art2')):   # Blitzstreifen
            ln = [Vector((xs, a[0], a[1])), Vector((xs, b[0], b[1]))]
            k(bar(ln[0], ln[1], .09, .001, nh=(s, 0, 0)), m)
        k(bar(Vector((xs, .3, 1.2)), Vector((xs, -.1, 1.62)), .05, .001, nh=(s, 0, 0)), 'hd_arc_art3')
        edge = [Vector((s * (W / 2 + .002), y, z)) for y, z in prof] + [Vector((s * (W / 2 + .002), prof[0][0], prof[0][1]))]
        k(tube(edge[1:-1], .006, seg=5), 'hd_tmold')                                                          # T-Profil vorn
    xi = W / 2 - T
    k(BX(-xi, xi, -.38, -.36, .06, .84), 'hd_black')                                                          # Front unten
    k(BX(-.12, .12, -.385, -.37, .2, .55), 'hd_steel_b', bev=(.004, 1))                                       # Münztür
    for x in (-.05, .05):
        k(BX(x - .02, x + .02, -.392, -.385, .42, .5), 'hd_coin', bev=(.003, 1)); k(BX(x - .003, x + .003, -.394, -.392, .43, .49), 'hd_black')
    k(CY(.012, .01, (0, -.39, .3), 'Y', seg=8), 'hd_inox')
    cp = plate([(-xi, 0), (xi, 0), (xi, .23), (-xi, .23)], (0, -.5, .95), (1, 0, 0), Vector((0, .2, .09)).normalized(), Vector((0, -.09, .2)).normalized(), -.03)
    k(cp, 'hd_arc_side')
    nrm = Vector((0, -.09, .2)).normalized(); u = Vector((0, .2, .09)).normalized()
    def on_cp(x, v, h=0): return Vector((x, -.5, .95)) + u * v + nrm * h
    k(plate([(-xi + .02, .02), (xi - .02, .02), (xi - .02, .21), (-xi + .02, .21)], Vector((0, -.5, .95)) + nrm * .001, (1, 0, 0), u, nrm, 0), 'hd_arc_art1')
    jp = on_cp(-.18, .12); k(rod(jp, jp + nrm * .08, .008), 'hd_inox'); k(dome(.025, at=tuple(jp + nrm * .075), seg=10, rings=4, h=.05), 'hd_coin')
    for i, (x, v) in enumerate(((-.02, .08), (.05, .1), (.12, .12), (-.02, .14), (.05, .16), (.12, .18))):
        c = on_cp(x, v)
        k(CY(.017, .014, tuple(c + nrm * .007), 'Z', seg=10), ('hd_px_a', 'hd_px_b', 'hd_px_c')[i % 3])
    for x in (.22, .27): k(CY(.01, .01, tuple(on_cp(x, .19) + nrm * .005), 'Z', seg=8), 'hd_gauge')
    # Bildschirm (schräg) mit Rahmen und Pixelbild
    a0, a1 = Vector((0, -.3, 1.08)), Vector((0, -.2, 1.5)); sv = (a1 - a0).normalized(); sn = Vector((0, -sv.z, sv.y))
    k(plate([(-xi, 0), (xi, 0), (xi, (a1 - a0).length), (-xi, (a1 - a0).length)], a0, (1, 0, 0), sv, -sn, .02), 'hd_black')
    L_ = (a1 - a0).length
    k(plate([(-.26, .04), (.26, .04), (.26, L_ - .04), (-.26, L_ - .04)], a0 + sn * .001, (1, 0, 0), sv, sn, 0), 'hd_screen')
    sprite = ['..#..#..', '.######.', '##.##.##', '########', '#.#..#.#']
    for j, row in enumerate(sprite):
        for i, ch in enumerate(row):
            if ch == '#':
                for ox, oz, m in ((-.12, .3, 'hd_px_b'), (.1, .27, 'hd_px_b'), (-.01, .22, 'hd_px_c')):
                    c = a0 + sn * .002 + sv * (oz - j * .012) + Vector((ox + i * .012, 0, 0))
                    k(plate([(-.005, -.005), (.005, -.005), (.005, .005), (-.005, .005)], c, (1, 0, 0), sv, sn, 0), m)
    ship = ['...#...', '..###..', '.#####.', '##.#.##']
    for j, row in enumerate(ship):
        for i, ch in enumerate(row):
            if ch == '#': c = a0 + sn * .002 + sv * (.1 - j * .012) + Vector((-.04 + i * .012, 0, 0)); k(plate([(-.005, -.005), (.005, -.005), (.005, .005), (-.005, .005)], c, (1, 0, 0), sv, sn, 0), 'hd_px_a')
    for j in range(8): c = a0 + sn * .0015 + sv * (.15 + j * .02) + Vector((0, 0, 0)); k(plate([(-.001, -.004), (.001, -.004), (.001, .004), (-.001, .004)], c, (1, 0, 0), sv, sn, 0), 'hd_px_a')
    for txt, x_, v_, m_ in (('1UP 04200', -.13, L_ - .07, 'hd_px_b'), ('HI 99999', .14, L_ - .07, 'hd_px_c'), ('INSERT COIN', 0, .045, 'hd_px_a')):
        t = text_bm(txt, .022, .2, 'din'); bmesh.ops.transform(t, matrix=Matrix((Vector((1, 0, 0)), -sn, sv)).transposed().to_4x4(), verts=t.verts)
        move(t, tuple(a0 + sn * .0025 + sv * v_ + Vector((x_, 0, 0)))); k(t, m_)
    k(BX(-xi, xi, -.39, -.38, .0, .06), 'hd_inox', bev=(.002, 1))                                             # Trittblech
    k(dots_y([(x, .03) for x in frange(-.28, .28, .04)], -.3905, .006, .004), 'hd_steel_b')
    k(BX(-.1, .1, -.3925, -.39, .23, .27), 'hd_gauge'); t = text_bm('25¢ = 1 CREDIT', .014, .17, 'din'); move(t, (0, -.393, .25)); k(t, 'hd_black')
    for x in (-.18, .18):
        for z in frange(1.2, 1.7, .04): k(BX(x - .08, x + .08, .361, .363, z, z + .015), 'hd_steel_b')        # Lüftung hinten
    for x_, z_ in ((.17, .9705), (-.24, .97)): k(disc(.008, 0, 7, wob=.3, seed=int(z_ * 99)), 'hd_black') if False else None
    k(BX(-xi, xi, -.31, -.29, 1.56, 1.86), 'hd_marquee')                                                       # Leuchtkopf
    t = text_bm('OVERDRIVE', .14, .58, 'impact', extrude=.006); move(t, (0, -.318, 1.71)); k(t, 'hd_arc_art1')
    k(BX(-xi, xi, -.3, -.2, 1.5, 1.56), 'hd_black')
    k(dots_y([(x, z) for x in frange(-.2, .2, .025) for z in (1.53,)], -.3005, .006), 'hd_steel_b')          # Lautsprecher
    k(BX(-xi, xi, .34, .36, .1, 1.8), 'hd_black')                                                             # Rückwand
    k(BX(-xi, xi, -.3, .36, 1.84, 1.86), 'hd_arc_side')
    k(tube([(.1, .36, .3), (.13, .4, .05), (.16, .41, .005)], .008, seg=5), 'hd_black')                       # Netzkabel
    k.done('hd_arcade.body', r)
    mark('light_glow', (0, -.62, 1.3), r, color='#9fc4ff', power=.45)
    colx(r, -W / 2, W / 2, -.38, .42, 0, .84); colx(r, -W / 2, W / 2, -.5, .1, .84, 1.06); colx(r, -W / 2, W / 2, -.3, .4, 1.06, 1.86)
    return finish(r, 'floor', W, .92, 1.86)

# ================================================================ Boxsack am Ständer (Sack schwingt: Teil bag)
def build_bag():
    r = root('hd_bag'); k = Kit('hd_bag'); PY = .3
    for x in (-.32, .32): k(BX(x - .03, x + .03, -.5, .45, 0, .06), 'hd_steel_b', bev=(.006, 1))             # Füße
    k(BX(-.32, .32, .38, .45, 0, .06), 'hd_steel_b', bev=(.006, 1))
    for x in (-.32, .32):
        k(CY(.02, .2, (x, .3, .16), 'Z', seg=10), 'hd_inox')
        for i in range(3): k(lathe([(.03, 0), (.14, 0), (.15, .01), (.15, .025), (.14, .035), (.03, .035)], 18, x, .3, .065 + i * .037), 'hd_plate', bev=(.002, 1))
    k(BX(-.04, .04, PY + .06, PY + .14, .06, 2.15), 'hd_steel_b', bev=(.008, 2))                             # Mast
    k(BX(-.035, .035, -.5, PY + .14, 2.08, 2.15), 'hd_steel_b', bev=(.008, 2))                              # Ausleger
    for d in (1,):
        g = plate([(0, 0), (.3, 0), (0, .3)], (0, PY + .06, 2.08), (0, -1, 0), (0, 0, -1), (1, 0, 0), .01); move(g, (-.005, 0, 0)); k(g, 'hd_steel_b')
    for x in (-.04, .04):
        for z in (.5, 1.0, 1.5): k(rivet((x + (.002 if x > 0 else -.002), PY + .1, z), '+x' if x > 0 else '-x', .008), 'hd_inox')
    k(torus(.02, .005, at=(0, -.42, 2.065), seg=10, seg2=4, axis='Y'), 'hd_chain')                           # Öse
    k(tube([(.04, PY + .1, 1.3), (.1, PY + .05, 1.25), (.12, PY + .0, 1.15)], .006, seg=5), 'hd_chain')     # Haken + Handschuhe
    for i, (dx, dz) in enumerate(((.12, 1.02), (.16, 1.0))):
        g = dome(.06, at=(dx, PY - .02, dz), seg=10, rings=4, h=.11); R(g, PI, 'X', (dx, PY - .02, dz)); k(g, 'hd_red', bev=None)
        k(CY(.045, .06, (dx, PY - .02, dz + .03), 'Z', seg=10), 'hd_tape_w')
    o = k.done('hd_bag.frame', r)
    kb = Kit('hd_bag.bag'); top = Vector((0, -.42, 2.05))                                                    # Sack (Teil)
    def link(c, d, pp):
        return tube([c + d * (.017 * math.cos(t_ * 2 * PI / 10)) + pp * (.008 * math.sin(t_ * 2 * PI / 10)) for t_ in range(11)], .0028, seg=4)
    kb(torus(.02, .005, at=tuple(top + Vector((0, 0, .005))), seg=10, seg2=4, axis='Y'), 'hd_chain')               # Wirbel
    kb(CY(.012, .04, tuple(top + Vector((0, 0, -.02))), 'Z', seg=8), 'hd_inox')
    for i in range(4):
        a = i * PI / 2 + PI / 4; p = top + Vector((math.cos(a) * .12, math.sin(a) * .12, -.32)); st = top + Vector((0, 0, -.04)); d = (p - st).normalized()
        pp = d.cross(Vector((0, 0, 1))).normalized(); pq = d.cross(pp).normalized(); n_ = int((p - st).length / .026)
        for j in range(n_): kb(link(st + d * (.013 + j * .026), d, pp if j % 2 else pq), 'hd_chain')
    kb(torus(.13, .01, at=tuple(top + Vector((0, 0, -.32))), seg=14, seg2=4, axis='Z'), 'hd_chain')
    zb = top.z - .34
    kb(lathe([(.0, 0), (.12, .01), (.16, .05), (.17, .12), (.17, .9), (.16, .97), (.12, 1.0), (0, 1.01)], 16, top.x, top.y, zb - 1.01), 'hd_bagred', bev=None)
    for zz in (zb - .08, zb - .5, zb - .92): kb(CY(.173, .06, (top.x, top.y, zz), 'Z', seg=16), 'hd_tape_w')
    kb(lathe([(.14, 0), (.172, .02), (.172, .04), (.0, .06)], 16, top.x, top.y, zb - .03), 'hd_leather_d')            # Lederkappe
    for i in range(4):
        a = i * PI / 2 + PI / 4; c_ = top + Vector((math.cos(a) * .125, math.sin(a) * .125, -.315))
        kb(torus(.012, .003, at=tuple(c_), seg=8, seg2=3, axis='Z' if False else ('X' if i % 2 else 'Y')), 'hd_inox')  # D-Ringe
    t = text_bm('HEAVY', .06, .2, 'impact'); move(t, (top.x, top.y - .172, zb - .3)); kb(t, 'hd_tape_w')
    t = text_bm('40 KG', .03, .1, 'din'); move(t, (top.x, top.y - .172, zb - .37)); kb(t, 'hd_tape_w')
    for zz in frange(zb - .88, zb - .14, .03): kb(BX(top.x - .0015, top.x + .0015, top.y + .1715, top.y + .1725, zz, zz + .015), 'hd_tape_w')   # Naht hinten
    for a in range(4): kb(bar(Vector((top.x + .171 * math.cos(a * PI / 2), top.y + .171 * math.sin(a * PI / 2), zb - .9)), Vector((top.x + .171 * math.cos(a * PI / 2), top.y + .171 * math.sin(a * PI / 2), zb - .12)), .006, .002, nh=(math.cos(a * PI / 2), math.sin(a * PI / 2), 0)), 'hd_leather_d')
    kb.done('hd_bag.bag', r, pivot=tuple(top), part='bag')
    colx(r, -.36, .36, -.5, .45, 0, .06); colx(r, -.04, .04, PY + .06, PY + .14, 0, 2.15); colx(r, -.18, .18, -.6, -.24, .7, 1.73)
    return finish(r, 'floor', .94, 1.05, 2.15)

# ================================================================ Pokalvitrine (ein Pokal je Erfolg)
def trophy(kk, i, x, y, z):
    m = ('hd_gold', 'hd_silver', 'hd_bronze')[i % 3]; v = i % 6
    if v == 0:   # Pokal mit Henkeln
        kk(lathe([(.04, 0), (.04, .02), (.015, .03), (.01, .08), (.02, .1), (.05, .16), (.055, .2), (.0, .2)], 14, x, y, z + .03), m)
        for s in (-1, 1): kk(tube([(x + s * .045, y, z + .21), (x + s * .085, y, z + .19), (x + s * .07, y, z + .14), (x + s * .03, y, z + .12)], .005, seg=5), m)
    elif v == 1: # Stern auf Säule
        kk(CY(.012, .14, (x, y, z + .1), 'Z', seg=8), m)
        pts = [(x + (.05 if j % 2 == 0 else .022) * math.cos(PI / 2 + j * PI / 5), z + .2 + (.05 if j % 2 == 0 else .022) * math.sin(PI / 2 + j * PI / 5)) for j in range(10)]
        kk(prism(pts, .012, y=y - .006), m, bev=(.002, 1))
    elif v == 2: # Plakette
        kk(BX(x - .06, x + .06, y - .012, y + .012, z + .03, z + .19), 'hd_wood_d', bev=(.004, 1))
        kk(BX(x - .045, x + .045, y - .015, y - .012, z + .07, z + .17), m)
        for j in range(3): kk(BX(x - .03, x + .03, y - .016, y - .015, z + .14 - j * .025, z + .148 - j * .025), 'hd_black')
    elif v == 3: # Medaille am Band (auf Ständer)
        kk(BX(x - .004, x + .004, y - .004, y + .004, z + .03, z + .2), 'hd_steel_b')
        kk(bar((x - .03, y - .01, z + .2), (x, y - .01, z + .12), .02, .002), 'hd_red'); kk(bar((x + .03, y - .01, z + .2), (x, y - .01, z + .12), .02, .002), 'hd_bottle_b')
        kk(CY(.035, .006, (x, y - .014, z + .1), 'Y', seg=16), m)
    elif v == 4: # Schützenfigur (Silhouette)
        pts = [(-.012, 0), (.012, 0), (.014, .07), (.03, .1), (.08, .11), (.08, .118), (.025, .118), (.012, .14), (.016, .17), (-.006, .18), (-.016, .16), (-.014, .1), (-.02, .06)]
        kk(prism([(x + a, z + .03 + b) for a, b in pts], .014, y=y - .007), m, bev=(.002, 1))
    else:        # Kristall-Obelisk
        kk(loft([rrect(.05, .05, z + .03, .004, 2, x, y), rrect(.03, .03, z + .2, .004, 2, x, y)], True, False), 'hd_crystal')
        kk(lathe([(.012, 0), (0, .02)], 4, x, y, z + .2), 'hd_crystal')
    kk(BX(x - .045, x + .045, y - .045, y + .045, z, z + .03), 'hd_wood_d', bev=(.004, 1))                    # Sockel
    kk(BX(x - .025, x + .025, y - .0465, y - .045, z + .008, z + .022), m)

def build_trophy():
    r = root('hd_trophy'); k = Kit('hd_trophy'); W, D, H = 1.2, .45, 1.95; y0 = -D / 2
    for s in (-1, 1): k(BX(s * W / 2 - (.04 if s > 0 else 0), s * W / 2 + (0 if s > 0 else .04), y0, D / 2, .1, H - .08), 'hd_wood_d', bev=(.006, 2))
    k(BX(-W / 2 - .02, W / 2 + .02, y0 - .02, D / 2, 0, .12), 'hd_wood_d', bev=(.008, 2))                      # Sockel
    k(BX(-W / 2 - .03, W / 2 + .03, y0 - .03, D / 2 + .01, H - .08, H - .03), 'hd_wood_d', bev=(.008, 2))      # Kranz
    k(BX(-W / 2 - .01, W / 2 + .01, y0 - .01, D / 2, H - .03, H), 'hd_wood', bev=(.006, 2))
    k(BX(-W / 2 + .04, W / 2 - .04, D / 2 - .02, D / 2, .12, H - .08), 'hd_felt')                               # Rückwand (Filz)
    k(BX(-W / 2 + .04, W / 2 - .04, y0 + .02, D / 2 - .02, H - .1, H - .08), 'hd_wood_d')
    k(BX(-W / 2 + .06, W / 2 - .06, -.02, .02, H - .102, H - .1), 'hd_led')                                     # LED-Leiste
    shelves = (.12, .72, 1.3)
    for z in shelves[1:]: k(BX(-W / 2 + .04, W / 2 - .04, y0 + .03, D / 2 - .02, z - .012, z), 'glass')
    for x in (-W / 2 + .1, W / 2 - .1):
        for z in shelves[1:]: k(CY(.008, .02, (x, D / 2 - .05, z - .02), 'Z', seg=6), 'hd_inox')
    for s in (-1, 1):                                                                                          # Glastüren
        x0, x1 = sorted((s * .003, s * (W / 2 - .04)))
        for xa, xb in ((x0, x0 + .025), (x1 - .025, x1)): k(BX(xa, xb, y0, y0 + .02, .12, H - .08), 'hd_wood_d', bev=(.003, 1))
        for za, zb in ((.12, .17), (H - .13, H - .08)): k(BX(x0, x1, y0, y0 + .02, za, zb), 'hd_wood_d', bev=(.003, 1))
        k(BX(x0 + .025, x1 - .025, y0 + .008, y0 + .012, .17, H - .13), 'glass')
        k(rod((s * .04, y0 - .02, .9), (s * .04, y0 - .02, 1.1), .007), 'hd_brass')
        for zz in (.92, 1.08): k(rod((s * .04, y0, zz), (s * .04, y0 - .02, zz), .005), 'hd_brass')
        k(CY(.012, .012, (s * .015, y0 - .002, .99), 'Y', seg=8), 'hd_brass') if s < 0 else None             # Schloss
    k(BX(-.22, .22, y0 - .032, y0 - .03, H - .075, H - .035), 'hd_brass', bev=(.002, 1))                       # Messingschild
    t = text_bm('HALL OF FAME', .026, .4, 'din'); move(t, (0, y0 - .0335, H - .055)); k(t, 'hd_wood_d')
    for s in (-1, 1): k(BX(s * (W / 2 - .046) - .004, s * (W / 2 - .046) + .004, y0 + .03, y0 + .04, .14, H - .12), 'hd_led')   # LED-Leisten seitlich
    for s in (-1, 1):
        for y_ in (y0 + .02, D / 2 - .03): k(lathe([(.03, 0), (.025, .015), (.03, .03)], 10, s * (W / 2 - .02), y_, -.0), 'hd_brass') if False else None
    k(BX(-.07, .07, D / 2 - .021, D / 2 - .02, .78, .98), 'hd_paper')                                         # Foto an der Rückwand
    k(BX(-.06, .06, D / 2 - .022, D / 2 - .021, .8, .96), 'hd_bottle_b')
    k.done('hd_trophy.body', r)
    xs = (-.42, -.14, .14, .42); n = 0
    for z in shelves:
        for x in xs:
            kk = Kit(f'hd_trophy.t{n}'); trophy(kk, n, x, .02, z + (.0 if z > .2 else .0)); kk.done(f'hd_trophy.t{n}', r, pivot=(x, .02, z), part=f't{n}'); n += 1
    mark('light_glow', (0, -.05, H - .2), r, color='#ffe8c4', power=.35)
    colx(r, -W / 2, W / 2, y0, D / 2, 0, H)
    return finish(r, 'floor', W + .06, D + .04, H)

# ================================================================ Teppich (begehbar, keine Kollision)
def build_rug():
    r = root('hd_rug'); k = Kit('hd_rug'); W, D, T = 2.4, 1.6, .016                 # dick genug, um über Riffelblech und Bodenflecken (z .0135) zu liegen
    k(BX(-W / 2, W / 2, -D / 2, D / 2, 0, T), 'hd_rug_a', bev=(.003, 1))
    def frame_(m, w0, d0, b, z):
        for x0, x1, y0, y1 in ((-w0, w0, -d0, -d0 + b), (-w0, w0, d0 - b, d0), (-w0, -w0 + b, -d0 + b, d0 - b), (w0 - b, w0, -d0 + b, d0 - b)):
            k(dots_z([((x0 + x1) / 2, (y0 + y1) / 2)], z, (x1 - x0) / 2, (y1 - y0) / 2), m)
    frame_('hd_rug_b', W / 2 - .06, D / 2 - .06, .14, T + .0005); frame_('hd_rug_c', W / 2 - .22, D / 2 - .22, .03, T + .0005)
    for i in range(16):                                                                                        # Bordürenmuster
        x = -W / 2 + .2 + i * (W - .4) / 15
        for y in (-D / 2 + .13, D / 2 - .13): k(dots_z([(x, y)], T + .001, .03, .03, rot=PI / 4), 'hd_rug_d')
    for i in range(10):
        y = -D / 2 + .25 + i * (D - .5) / 9
        for x in (-W / 2 + .13, W / 2 - .13): k(dots_z([(x, y)], T + .001, .03, .03, rot=PI / 4), 'hd_rug_d')
    for rr, m, z in ((.5, 'hd_rug_b', T + .0005), (.38, 'hd_rug_c', T + .001), (.26, 'hd_rug_d', T + .0015), (.12, 'hd_rug_a', T + .002)):   # Medaillon
        k(plate([(-rr * 1.5, 0), (0, -rr), (rr * 1.5, 0), (0, rr)], (0, 0, z), (1, 0, 0), (0, 1, 0), (0, 0, 1), 0), m)
    for sx in (-1, 1):
        for sy in (-1, 1):
            c = (sx * (W / 2 - .42), sy * (D / 2 - .38))
            k(plate([(-.14, 0), (0, -.09), (.14, 0), (0, .09)], (c[0], c[1], T + .0005), (1, 0, 0), (0, 1, 0), (0, 0, 1), 0), 'hd_rug_d')
    for sx in (-1, 1):                                                                                         # Fransen
        for i in range(40):
            y = -D / 2 + .03 + i * (D - .06) / 39; k(BX(sx * W / 2 + (0 if sx > 0 else -.07), sx * W / 2 + (.07 if sx > 0 else 0), y - .004, y + .004, 0, .004), 'hd_rug_c')
    k(plate([(0, 0), (.22, 0), (0, .16)], (W / 2 - .22 - .0, -D / 2, T + .0005), (1, 0, 0), (0, 1, 0), (0, 0, 1), .004), 'hd_rug_a')   # umgeschlagene Ecke
    k(plate([(0, 0), (.22, 0), (0, .16)], (W / 2, -D / 2 + .16, T + .0045), (-1, 0, 0), (0, -1, 0), (0, 0, 1), .001), 'hd_rug_b')
    k.done('hd_rug.body', r)
    return finish(r, 'floor', W + .14, D, .02, flat=1)

# ================================================================ Wanduhr (Zeiger zeigen die Spielzeit)
def build_clock():
    r = root('hd_clock'); k = Kit('hd_clock'); RR, DP = .25, .06; YF = -DP - .001      # Gehäuse y −DP…0, Zifferblatt davor, dann Zeiger, Glas, Lünette
    k(CY(RR, DP, (0, -DP / 2, 0), 'Y', seg=32), 'hd_steel_b', bev=(.006, 2))
    k(CY(RR - .012, .002, (0, YF, 0), 'Y', seg=32), 'hd_clockface')
    for i in range(60):
        a = PI / 2 - i * 2 * PI / 60; big = i % 5 == 0; r0 = RR - .03; r1 = r0 - (.03 if big else .012)
        k(bar((r0 * math.cos(a), YF - .0015, r0 * math.sin(a)), (r1 * math.cos(a), YF - .0015, r1 * math.sin(a)), .008 if big else .003, .001), 'hd_black')
    for h in range(1, 13):
        a = PI / 2 - h * 2 * PI / 12; rr = RR - .095; t = text_bm(str(h), .03, .05, 'din'); move(t, (rr * math.cos(a), YF - .0016, rr * math.sin(a))); k(t, 'hd_black')
    t = text_bm('CALIBER', .014, .1, 'din'); move(t, (0, YF - .0016, .07)); k(t, 'hd_red')
    k(torus(RR - .006, .014, at=(0, YF - .006, 0), seg=32, seg2=6, axis='Y'), 'hd_inox')               # Lünette
    k(CY(RR - .014, .002, (0, YF - .016, 0), 'Y', seg=32), 'glass')
    k.done('hd_clock.body', r)
    for name, L, w, m, y in (('hand_h', .12, .014, 'hd_black', YF - .004), ('hand_m', .18, .009, 'hd_black', YF - .007), ('hand_s', .2, .003, 'hd_red', YF - .01)):
        kh = Kit(f'hd_clock.{name}')
        kh(bar((0, y, -.03 if name != 'hand_s' else -.05), (0, y, L), w, .002), m)
        if name == 'hand_s': kh(CY(.008, .002, (0, y, -.04), 'Y', seg=8), m)
        kh(CY(.012 if name == 'hand_h' else .008, .003, (0, y - .001, 0), 'Y', seg=10), m)
        kh.done(f'hd_clock.{name}', r, pivot=(0, y, 0), part=name, axis='y')
    colx(r, -RR, RR, -DP - .02, 0, -RR, RR)
    return finish(r, 'wall', 2 * RR, DP + .02, 2 * RR)

# ================================================================ Dartscheibe im Schrank (Türen offen, Kreidetafeln)
def build_dart():
    r = root('hd_dart'); k = Kit('hd_dart'); W, H, DP = .62, .72, .09; RB = .225
    k(BX(-W / 2, W / 2, -DP, 0, -H / 2, H / 2), 'hd_wood_d', bev=(.006, 2))
    k(BX(-W / 2 + .03, W / 2 - .03, -DP - .001, -DP + .03, -H / 2 + .03, H / 2 - .03), 'hd_felt')
    yb = -DP - .002
    k(CY(RB + .03, .03, (0, yb + .015, .02), 'Y', seg=40), 'hd_dart_k')
    order = [20, 1, 18, 4, 13, 6, 10, 15, 2, 17, 3, 19, 7, 16, 8, 11, 14, 9, 12, 5]
    def ring(ra, rb, i, m, dy):
        a0 = PI / 2 + (i - .5) * 2 * PI / 20; a1 = a0 + 2 * PI / 20; n = 3
        pts = [(ra * math.cos(a0 + (a1 - a0) * j / n), ra * math.sin(a0 + (a1 - a0) * j / n)) for j in range(n + 1)] + [(rb * math.cos(a1 - (a1 - a0) * j / n), rb * math.sin(a1 - (a1 - a0) * j / n)) for j in range(n + 1)]
        k(plate([(x, z + .02) for x, z in pts], (0, yb - dy, 0), (1, 0, 0), (0, 0, 1), (0, -1, 0), 0), m)
    for i in range(20):
        dark = i % 2 == 0
        ring(.016, RB * .58, i, 'hd_dart_k' if dark else 'hd_dart_c', .001); ring(RB * .63, RB * .94, i, 'hd_dart_k' if dark else 'hd_dart_c', .001)
        ring(RB * .58, RB * .63, i, 'hd_dart_r' if dark else 'hd_dart_g', .0012); ring(RB * .94, RB, i, 'hd_dart_r' if dark else 'hd_dart_g', .0012)
        a = PI / 2 + i * 2 * PI / 20; t = text_bm(str(order[i]), .018, .03, 'din'); move(t, ((RB + .016) * math.cos(a), yb - .001, .02 + (RB + .016) * math.sin(a))); k(t, 'hd_chalk_w')
    k(CY(.016, .002, (0, yb - .0015, .02), 'Y', seg=12), 'hd_dart_g'); k(CY(.007, .002, (0, yb - .0025, .02), 'Y', seg=10), 'hd_dart_r')
    for rr in (RB * .58, RB * .63, RB * .94, RB): k(torus(rr, .0012, at=(0, yb - .0015, .02), seg=40, seg2=3, axis='Y'), 'hd_inox')
    for i, (x, z, m) in enumerate(((.03, .1, 'hd_flight_a'), (-.06, -.03, 'hd_flight_a'), (.09, .02, 'hd_flight_b'))):   # Pfeile
        p = Vector((x, yb, z)); q = p + Vector((.0, -.13, .02))
        k(rod(p, p + (q - p) * .15, .0015, seg=5), 'hd_inox'); k(rod(p + (q - p) * .15, p + (q - p) * .6, .004, seg=8), 'hd_steel_b')
        k(rod(p + (q - p) * .6, q, .002, seg=5), 'hd_black')
        for a in (0, PI / 2): f = plate([(0, 0), (.04, 0), (.05, .018), (0, .018)], q - Vector((0, -.0, 0)), Vector((0, -1, .15)).normalized(), Vector((math.cos(a), 0, math.sin(a))), Vector((-math.sin(a), 0, math.cos(a))), 0); k(f, m)
    for s in (-1, 1):                                                                                            # offene Türen
        hx = s * W / 2; x1 = hx + s * .3
        k(BX(min(hx, x1), max(hx, x1), -DP - .02, -DP, -H / 2, H / 2), 'hd_wood_d', bev=(.005, 2))
        k(BX(min(hx, x1) + .025, max(hx, x1) - .025, -DP - .022, -DP - .02, -H / 2 + .025, H / 2 - .025), 'hd_chalk')
        for j in range(5): k(BX(hx + s * .05, hx + s * (.12 + .02 * (j % 3)), -DP - .023, -DP - .022, .22 - j * .07, .23 - j * .07), 'hd_chalk_w')
        k(bar((hx + s * .16, -DP - .023, .27), (hx + s * .16, -DP - .023, -.3), .004, .001), 'hd_chalk_w')
        t = text_bm('501', .04, .1, 'din'); move(t, (hx + s * .2, -DP - .023, .28)); k(t, 'hd_chalk_w') if s > 0 else None
        for zz in (.25, -.25): k(CY(.008, .03, (hx, -DP - .01, zz), 'Z', seg=6), 'hd_brass')
    k.done('hd_dart.body', r)
    colx(r, -W / 2 - .3, W / 2 + .3, -DP - .03, 0, -H / 2, H / 2)
    return finish(r, 'wall', W + .6, DP + .15, H)

# ================================================================ Poster im Alurahmen (eigenes Motiv „SAFETY ON“)
def build_poster():
    r = root('hd_poster'); k = Kit('hd_poster'); W, H, DP = .64, .9, .025
    for (a, b) in (((-W / 2, -H / 2), (W / 2, -H / 2)), ((W / 2, -H / 2), (W / 2, H / 2)), ((W / 2, H / 2), (-W / 2, H / 2)), ((-W / 2, H / 2), (-W / 2, -H / 2))):
        k(bar((a[0], -DP / 2, a[1]), (b[0], -DP / 2, b[1]), .025, DP, nh=(0, -1, 0)), 'hd_alu', bev=(.003, 1))
    k(BX(-W / 2 + .01, W / 2 - .01, -.012, -.004, -H / 2 + .01, H / 2 - .01), 'hd_poster_bg')
    yy = -.0125
    for rr in (.2, .14): k(torus(rr, .007, at=(0, yy, .1), seg=36, seg2=3, axis='Y'), 'hd_poster_fg')
    for a in range(4): ca, sa = math.cos(a * PI / 2), math.sin(a * PI / 2); k(bar((ca * .05, yy, .1 + sa * .05), (ca * .25, yy, .1 + sa * .25), .012, .001), 'hd_poster_fg')
    k(CY(.012, .001, (0, yy, .1), 'Y', seg=10), 'hd_poster_fg')
    t = text_bm('SAFETY', .08, .5, 'impact'); move(t, (0, yy - .0005, -.22)); k(t, 'hd_paper')
    t = text_bm('ALWAYS  ON', .035, .4, 'din'); move(t, (0, yy - .0005, -.31)); k(t, 'hd_poster_fg')
    for i in range(10): k(plate([(-W / 2 + .03 + i * .06, -H / 2 + .03), (-W / 2 + .06 + i * .06, -H / 2 + .03), (-W / 2 + .09 + i * .06, -H / 2 + .07), (-W / 2 + .06 + i * .06, -H / 2 + .07)], (0, yy - .0004, 0), (1, 0, 0), (0, 0, 1), (0, -1, 0), 0), 'hd_tmold')
    k(BX(-W / 2 + .03, W / 2 - .03, yy - .0003, yy, -H / 2 + .07, -H / 2 + .075), 'hd_paper')
    k(BX(-W / 2 + .012, W / 2 - .012, -.0165, -.0145, -H / 2 + .012, H / 2 - .012), 'glass')
    k.done('hd_poster.body', r)
    colx(r, -W / 2, W / 2, -DP, 0, -H / 2, H / 2)
    return finish(r, 'wall', W, DP, H)

# ================================================================ Firmenbanner an Stange (Tuch trägt das Logo aus dem Spiel)
def build_banner():
    r = root('hd_banner'); k = Kit('hd_banner'); W, H, OFF = 1.6, .9, .14
    k(CY(.015, W + .16, (0, -OFF, .0), 'X', seg=10), 'hd_brass')
    for s in (-1, 1):
        b = lathe([(.0, 0), (.025, .01), (.032, .035), (.02, .06), (0, .07)], 10); R(b, -s * PI / 2, 'Y'); move(b, (s * (W / 2 + .08), -OFF, 0)); k(b, 'hd_brass')
        x = s * (W / 2 - .1)
        k(BX(x - .025, x + .025, -.006, 0, -.05, .05), 'hd_steel_b', bev=(.003, 1))                               # Wandhalter
        k(rod((x, -.006, 0), (x, -OFF, 0), .008, seg=8), 'hd_steel_b')
        k(torus(.022, .006, at=(x, -OFF, 0), seg=10, seg2=4, axis='X'), 'hd_steel_b')
    n, m = 12, 6; rows_f = []; rows_b = []
    for j in range(m + 1):
        z = -.04 - j * H / m; rf = []; rb = []
        for i in range(n + 1):
            x = -W / 2 + i * W / n; y = -OFF + .012 * math.sin(i * 1.3 + j * .4) * (j / m) - .004
            rf.append(Vector((x, y - .002, z))); rb.append(Vector((x, y + .002, z)))
        rows_f.append(rf); rows_b.append(rb)
    bm = bmesh.new(); F = [[bm.verts.new(p) for p in row] for row in rows_f]
    for j in range(m):
        for i in range(n): bm.faces.new((F[j][i], F[j + 1][i], F[j + 1][i + 1], F[j][i + 1]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces:
        f.normal_update()
        if f.normal.y > 0: f.normal_flip()
    k(bm, 'hd_banner')
    bm = bmesh.new(); Bv = [[bm.verts.new(p) for p in row] for row in rows_b]
    for j in range(m):
        for i in range(n): bm.faces.new((Bv[j][i], Bv[j][i + 1], Bv[j + 1][i + 1], Bv[j + 1][i]))
    for f in bm.faces:
        f.normal_update()
        if f.normal.y < 0: f.normal_flip()
    k(bm, 'hd_cloth_b')
    k(CY(.03, W + .02, (0, -OFF, -.02), 'X', seg=10), 'hd_cloth_b')                                                # Tunnelsaum oben
    k(CY(.012, W, (0, -OFF, -.04 - H - .01), 'X', seg=8), 'hd_cloth_b')                                            # Saum unten
    for i in range(9):                                                                                             # Fransen
        x = -W / 2 + .05 + i * (W - .1) / 8; k(rod((x, -OFF, -.05 - H), (x, -OFF, -.05 - H - .06), .004, seg=5), 'hd_brass')
    k.done('hd_banner.body', r)
    colx(r, -W / 2 - .12, W / 2 + .12, -OFF - .04, 0, -H - .12, .04)
    return finish(r, 'wall', W + .2, OFF + .04, H + .16, top=.04)

# ================================================================ Neonschild (Pistolen-Umriss + „OPEN“ aus gebogenen Röhren)
def rpath(pts, rad=.012, n=3, closed=False):
    """Linienzug mit ausgerundeten Ecken (Glasröhre): jede Ecke wird ein kleiner Bogen. closed: Naht liegt mitten auf einer Geraden."""
    P_ = [Vector(p) for p in pts]; N_ = len(P_); out = []
    rng = range(N_) if closed else range(1, N_ - 1)
    if not closed: out.append(P_[0])
    for i in rng:
        a, b, c = P_[(i - 1) % N_], P_[i], P_[(i + 1) % N_]; r0 = min(rad, (a - b).length * .45, (c - b).length * .45)
        s0 = b + (a - b).normalized() * r0; s1 = b + (c - b).normalized() * r0
        out += [s0 * (1 - t) ** 2 + b * 2 * t * (1 - t) + s1 * t * t for t in [q / n for q in range(n + 1)]]
    if closed: m = (out[-1] + out[0]) / 2; out = [m] + out + [m]
    else: out.append(P_[-1])
    return out

def build_neon():
    r = root('hd_neon'); k = Kit('hd_neon'); W, H, DP = .96, .56, .06; YT = -DP + .012
    def V2(x, z): return Vector((x, YT, z))
    bp = bmesh.new(); f = bp.faces.new([bp.verts.new(Vector((p.x, -.006, p.y))) for p in rrect(W, H, 0, .035, 4)])       # Acrylplatte mit runden Ecken
    ex = bmesh.ops.extrude_face_region(bp, geom=[f]); bmesh.ops.translate(bp, vec=(0, -.01, 0), verts=[e for e in ex['geom'] if isinstance(e, bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bp, faces=bp.faces); k(bp, 'hd_acryl', bev=(.002, 1))
    for x in (-W / 2 + .045, W / 2 - .045):                                                                             # Abstandshalter
        for z in (-H / 2 + .045, H / 2 - .045): k(CY(.011, .012, (x, -.007, z), 'Y', seg=10), 'hd_inox'); k(CY(.008, .006, (x, -.019, z), 'Y', seg=10), 'hd_inox'); k(CY(.003, .002, (x, -.023, z), 'Y', seg=6), 'hd_black')
    ox, oz = -.03, .1                                                                                                 # Pistole (Lauf nach links)
    gun = [(-.33, .105), (.13, .105), (.155, .07), (.2, .05), (.205, .03), (.17, .015), (.215, -.17), (.2, -.19), (.085, -.19), (.07, -.17), (.055, -.045),
           (.03, -.04), (.02, -.09), (-.02, -.105), (-.09, -.1), (-.105, -.03), (-.11, .01), (-.31, .01), (-.33, .03)]
    k(tube(rpath([V2(x + ox, z + oz) for x, z in gun], .014, 3, True), .0075, seg=7), 'hd_neon_c')
    k(tube(rpath([V2(-.3 + ox, .06 + oz), V2(.12 + ox, .06 + oz)], .01), .005, seg=6), 'hd_neon_c')                     # Trennfuge Schlitten
    k(tube(rpath([V2(-.02 + ox, -.045 + oz), V2(-.03 + ox, -.075 + oz), V2(-.005 + ox, -.085 + oz)], .012), .005, seg=6), 'hd_neon_c')   # Abzug
    for i in range(4): k(tube([V2(.06 + i * .022 + ox, .07 + oz), V2(.068 + i * .022 + ox, .096 + oz)], .004, seg=5), 'hd_neon_c')       # Spannrillen
    for i in range(3): k(tube([V2(.1 + i * .03 + ox, -.07 - i * .0 + oz), V2(.115 + i * .03 + ox, -.15 + oz)], .004, seg=5), 'hd_neon_c') if i < 2 else None   # Griffrillen
    for a in (-.5, 0, .5):                                                                                              # Mündungsblitz
        c = V2(-.345 + ox, .068 + oz); d = Vector((-math.cos(a), 0, math.sin(a))); k(tube([c + d * .02, c + d * (.06 if a else .08)], .005, seg=6), 'hd_neon_y')
    lx, lz, lh, lw = -.385, -.19, .1, .055                                                                                  # OPEN: einzügige Röhrenbuchstaben
    L_ = {'O': [[(0, 0), (lw, 0), (lw, lh), (0, lh)]], 'P': [[(0, 0), (0, lh), (lw, lh), (lw, lh * .48), (0, lh * .48)]],
          'E': [[(lw, lh), (0, lh), (0, 0), (lw, 0)], [(0, lh * .5), (lw * .8, lh * .5)]], 'N': [[(0, 0), (0, lh), (lw, 0), (lw, lh)]]}
    for i, ch in enumerate('OPEN'):
        for st in L_[ch]:
            pts = [V2(lx + i * (lw + .025) + a, lz + b) for a, b in st]
            k(tube(rpath(pts, .016 if ch in 'OP' else .008, 3, ch == 'O'), .0065, seg=7), 'hd_neon_p')
    fw = 4 * lw + 3 * .025 + .07                                                                                         # Rahmen um OPEN
    k(tube(rpath([V2(lx - .035, lz - .035), V2(lx - .035 + fw, lz - .035), V2(lx - .035 + fw, lz + lh + .035), V2(lx - .035, lz + lh + .035)], .03, 4, True), .005, seg=6), 'hd_neon_y')
    hold = [(-.33 + ox, .105 + oz), (.0 + ox, .105 + oz), (.2 + ox, -.1 + oz), (-.2 + ox, .01 + oz), (.1 + ox, -.19 + oz), (lx, lz), (lx + fw - .07, lz), (lx + .1, lz + lh + .035), (lx + fw - .035, lz + .05)]
    for x, z in hold: k(rod((x, YT, z), (x, -.016, z), .003, seg=5), 'glass'); k(CY(.007, .003, (x, -.0175, z), 'Y', seg=6), 'hd_inox')   # Röhrenhalter
    for x, z in ((-.33 + ox, .03 + oz), (lx, lz + lh)): k(rod((x, YT, z), (x, -.016, z), .0045, seg=6), 'hd_black')     # Elektroden-Kappen
    k(BX(-.12, .12, -.05, -.016, -H / 2 - .085, -H / 2 - .015), 'hd_steel_b', bev=(.005, 2))                            # Trafo
    k(BX(-.09, .01, -.0508, -.05, -H / 2 - .07, -H / 2 - .03), 'hd_tmold'); t = text_bm('9 kV', .018, .08, 'din'); move(t, (-.04, -.0512, -H / 2 - .05)); k(t, 'hd_black')
    for i in range(5): k(BX(.04 + i * .014, .048 + i * .014, -.0508, -.05, -H / 2 - .072, -H / 2 - .028), 'hd_black')    # Kühlschlitze
    for x in (-.06, .06): k(tube([(x, -.03, -H / 2 - .015), (x, -.03, -H / 2 + .01), (x, -.016, -H / 2 + .03)], .004, seg=5), 'hd_black')
    k(tube(sag((.1, -.03, -H / 2 - .085), (.18, -.012, -H / 2 - .62), -.03, 8), .0045, seg=5), 'hd_black')              # Netzkabel
    for i in range(9): k(dome(.004, at=(-.1, -.035, -H / 2 - .095 - i * .012), seg=5, rings=2, h=.006), 'hd_chain')      # Zugschalter-Kette
    k(lathe([(.0, 0), (.008, .004), (.008, .02), (.003, .026)], 8, -.1, -.035, -H / 2 - .225), 'hd_brass')
    k.done('hd_neon.body', r)
    mark('light_glow', (0, -.35, 0), r, color='#ff7ae0', power=.4)
    colx(r, -W / 2, W / 2, -DP, 0, -H / 2 - .085, H / 2)
    return finish(r, 'wall', W, DP, H + .085)

BUILDERS = [build_plant, build_sofa, build_table, build_coffee, build_vending, build_arcade, build_bag, build_trophy, build_rug,
            build_clock, build_dart, build_poster, build_banner, build_neon]

# ================================================================ Bau, Prüfung, Export, Vorschau
clear_scene()
for m in list(bpy.data.materials): bpy.data.materials.remove(m)
roots = []
for b in BUILDERS:
    if ONLY and b.__name__ != 'build_' + ONLY.replace('hd_', ''): continue
    roots.append(b())
bpy.context.view_layer.update()
bad = check_cols(roots)
for r0 in roots:
    ms = [o for o in _desc(r0) if o.type == 'MESH' and not o.get('col')]
    tris = mesh_tris(ms); nc = len([o for o in r0.children if o.get('col')])
    pts = [o.matrix_world @ Vector(c) for o in ms for c in o.bound_box]
    lo = [min(p[i] for p in pts) for i in range(3)]; hi = [max(p[i] for p in pts) for i in range(3)]
    print(f'STAT {r0.name:12s} {tris:6d} tris  {hi[0]-lo[0]:.2f} x {hi[1]-lo[1]:.2f} x {hi[2]-lo[2]:.2f} m  y {lo[1]:.2f}..{hi[1]:.2f}  z {lo[2]:.2f}..{hi[2]:.2f}  col {nc}')
    if tris > 14000: bad.append(f'{r0.name}: {tris} Dreiecke > 14000')
    if r0['kind'] == 'wall' and hi[1] > .002: bad.append(f'{r0.name}: ragt hinter die Wand ({hi[1]:.3f})')
    if r0['kind'] == 'floor' and lo[2] < -.002: bad.append(f'{r0.name}: unter dem Boden ({lo[2]:.3f})')
    if not r0.get('flat') and nc < 1: bad.append(f'{r0.name}: keine col')
print('CHECK', 'OK' if not bad else 'FEHLER'); [print('  ', b) for b in bad]
for r0 in roots:
    ms = [o for o in _desc(r0) if o.type == 'MESH' and not o.get('col')]
    for i, o in enumerate(ms):
        ao(o, keep=ms, dist=.25, strength=.5, ground=r0['kind'] == 'floor')
        wear(o, bottom=.2 if r0['kind'] == 'floor' else 0, seed=i + 3, amount=.14)
if not ONLY: export_lib(roots, 'hdecor')
if not NOPREV:
    prev_ao_materials()
    for r0 in roots:
        for x in roots:
            for o in _desc(x): o.hide_render = (x is not r0) or bool(o.get('col'))
        w, h = r0['w'], r0['h']; s = max(w, h, .6)
        if r0['kind'] == 'floor': preview(r0.name, (s * .9, -s * 1.7, h * .75 + s * .35), (0, 0, h * .45), lens=40, res=(900, 700))
        else:
            r0.location.z = 1.3; bpy.context.view_layer.update()
            preview(r0.name, (s * .5, -s * 1.9, 1.3 + s * .2), (0, -r0['d'] / 2, 1.3), lens=40, res=(900, 700))
print('DONE', 'CHECK OK' if not bad else 'CHECK FEHLER')
