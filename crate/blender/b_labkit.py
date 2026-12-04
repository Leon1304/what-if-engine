# Crate & Caliber – Labor-Stationen und Labor-Waren → crate/assets/labkit.glb + crate/assets/labgoods.glb (siehe crate/LABOR.md, Abschnitt 5)
#   labkit.glb   p_growbox (Zelt, LED-Lampe, 4 Töpfe; Teile plant_0..3 mit Ursprung am Topf, Kinder stage_0..3 = Wachstumsstufen; m_harvest)
#                p_dryrack (Gestell mit 4 Netzböden; m_in, m_out, m_tray_0..3) · p_reactor (Edelstahlkessel mit Abzug; Teile lid, gauge_needle, valve;
#                m_in, m_out, m_gauge) · p_press (Pillenpresse; Teile ram (fährt in z), lever; m_in, m_out) · p_packtable (Waage, Tütchen-/Döschen-
#                spender, Etikettendrucker, Schweißgerät; m_in, m_out, m_scale) · p_stash (Bodenluke im Stahlpodest, Teil hatch; m_inside)
#   Labor 2.0: p_extractor (Kessel, Glassäule, Kühler, Kolben; Teil gauge_needle; m_in, m_out, m_steam, m_gauge) · p_shroom (Drahtregal in
#                Folien-Gewächshaus, 6 Substratblöcke; Teile plant_0..5 mit stage_0..3 = Pilz-Büschel; m_in, m_out, m_water, m_harvest)
#                p_mixer (Rührkessel, Teil paddle Achse z; m_in, m_out) · Helfer p_sprinkler, p_vacuum, p_analyzer, p_climate (Wandgerät)
#                p_labswitch (Türschalter der Geheimtür, Wandgerät: Teile lever (Achse x, open), lamp_r, lamp_g; m_lever, m_front)
#   labgoods.glb Wurzeln lab_<id> für alle Waren aus LABOR.md Abschnitt 1 (Zutaten, Zwischenprodukte, Ware; Prime mit Gold-Etikett)
# Inhaltsregel: alles erfunden und abstrakt (Fantasienamen, Fantasie-Pflanze mit runden Dreierblättern, keine echten Stoffe/Verfahren).
# Vorgaben: crate/ASSETS.md (Look, Achsen, props.glb, Physik). Bedienseite −y, Ursprung Mitte unten, col-Quader als Kinder (Prop col = 1).
#   /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python crate/blender/b_labkit.py [-- --nopreview --only=kit|goods]
import os
_B = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'b_bench.py'); _S = open(_B).read()
exec(compile(_S[:_S.index('# @@ENDE_HILFEN')], _B, 'exec'))          # core.py + Hilfen (Kit, col, text_bm, ao …)
NOPREV = '--nopreview' in ARGS
ONLY = next((a.split('=', 1)[1] for a in ARGS if a.startswith('--only=')), None)

PAL.update({
    'lab_steel':    ('#c4c9cd', .24, .9),    # Edelstahl
    'lab_steel_d':  ('#8e959b', .35, .85),
    'lab_tent':     ('#1d1f21', .85, 0),     # Zeltstoff schwarz
    'lab_mylar':    ('#d8dcdf', .18, .85),   # Reflexfolie innen
    'lab_pole':     ('#d9dcdc', .45, .4),    # Zeltstangen
    'lab_grow':     ('#e46cff', .4, 0),      # Grow-LED (leuchtet)
    'lab_ledbar':   ('#2b2f33', .45, .5),
    'lab_duct':     ('#b8bdc1', .3, .85),    # Alu-Flexrohr
    'lab_filter':   ('#2c3135', .6, .3),
    'lab_pot':      ('#2a2b2c', .9, 0),      # Stofftopf
    'lab_soil':     ('#3a2a1d', .95, 0),
    'lab_stem':     ('#5f8a3a', .7, 0),
    'lab_leaf_a':   ('#4f9a3c', .6, 0),      # Fantasie-Pflanze: runde Dreierblätter
    'lab_leaf_b':   ('#6db64b', .6, 0),
    'lab_bud':      ('#a6d65e', .75, 0),     # Blütenähren hellgrün …
    'lab_bud_v':    ('#a66ee0', .65, 0),      # … mit violetten Spitzen
    'lab_net':      ('#3b4a40', .8, 0),      # Trockennetz
    'lab_cord':     ('#d7cfb8', .9, 0),
    'lab_press':    ('#3e6a5d', .45, .35),   # Pressen-Guss (grün lackiert)
    'lab_cast':     ('#2e3236', .5, .55),
    'lab_lcd':      ('#9fe07a', .3, 0),
    'lab_led_r':    ('#ff3324', .3, 0),
    'lab_led_g':    ('#38e06a', .3, 0),
    'lab_dial':     ('#f2efe6', .5, 0),
    'lab_zone_g':   ('#3cb85a', .5, 0),      # grüner Bereich der Druckanzeige
    'lab_zone_r':   ('#d63a2e', .5, 0),
    'lab_blue':     ('#2f7fe0', .5, .1),
    'lab_label':    ('#f3f1ea', .7, 0),
    'lab_ink':      ('#1f2226', .8, 0),
    'lab_plate':    ('#8b9197', .38, .75),   # Riffelblech
    'lab_hatch':    ('#5e666c', .42, .7),
    'lab_rubber_y': ('#e8c22a', .6, 0),
    # Waren
    'lab_azur':     ('#2a74d8', .45, 0),     # Kanister „Azur“
    'lab_kobalt':   ('#6a737b', .5, 0),      # Kanister „Kobalt“
    'lab_fert':     ('#3e8f46', .5, 0),      # Nährlösung
    'lab_cap':      ('#20242a', .6, 0),
    'lab_flamingo': ('#ef5fa3', .35, 0),     # Farbstoff
    'lab_sack':     ('#ebe7dc', .9, 0),      # Pressbasis-Sack
    'lab_tin':      ('#b9bec2', .3, .85),    # Dose
    'lab_tin_band': ('#e0702c', .5, .1),
    'lab_caps':     ('#f4d35e', .4, 0),      # Kapseln
    'lab_bag':      ('#dfeef0', .15, 0),     # Klarsichttütchen
    'lab_zip':      ('#c33a3a', .5, 0),
    'lab_haze':     ('#79b04a', .75, 0),     # Inhalt Green Haze
    'lab_haze_d':   ('#4f7f2f', .8, 0),
    'lab_ice':      ('#6fd2ff', .06, .1),    # Kristalle Blue Ice
    'lab_ice_d':    ('#2f9fd8', .08, .1),
    'lab_pill':     ('#ff86c2', .45, 0),     # Pink Panther
    'lab_pill_d':   ('#e2549c', .5, 0),
    'lab_jar':      ('#f2d9e6', .3, 0),      # Döschen
    'lab_jar_cap':  ('#2b2b30', .5, 0),
    'lab_tray':     ('#9aa0a6', .3, .85),
    'lab_string':   ('#c9b48a', .9, 0),
})
EMIT.update({'lab_grow': 3.2, 'lab_lcd': 1.3, 'lab_led_r': 3.0, 'lab_led_g': 3.0})

# ================================================================ kleine Hilfen
def place(bm, at=(0, 0, 0), yaw=0.0, pitch=0.0, roll=0.0):
    """Teil um x rollen, um −y nicken (positiv = Spitze +x hebt sich), um z drehen, verschieben."""
    if roll: R(bm, roll, 'X')
    if pitch: R(bm, -pitch, 'Y')
    if yaw: R(bm, yaw, 'Z')
    return move(bm, at)

def ring_pts(r, z, seg, cx=0.0, cy=0.0, jit=0.0, rnd=None, sq=1.0):
    return [Vector((cx + r * (1 + (rnd.uniform(-jit, jit) if rnd else 0)) * math.cos(2 * PI * i / seg),
                    cy + r * sq * (1 + (rnd.uniform(-jit, jit) if rnd else 0)) * math.sin(2 * PI * i / seg), z)) for i in range(seg)]

def label_y(k, body, w, h, x, y, z, mat='lab_label', ink='lab_ink', font='impact', th=.0015, text_h=None, text_w=None):
    """Etikett auf einer Fläche, die nach −y schaut (Platte + Schrift davor)."""
    k(BX(x - w / 2, x + w / 2, y - th, y, z - h / 2, z + h / 2), mat)
    if body:
        t = text_bm(body, height=text_h or h * .55, width=text_w or w * .88, font=font); k(move(t, (x, y - th - .0004, z)), ink)

def hazard_diamond(k, s, x, y, z, fill='hazard_y', sym='spiral', ink='lab_ink'):
    """Fantasie-Gefahrstoffzeichen (Raute mit Spirale/Tropfen/Stern), Vorderseite −y, Mitte (x, y, z), Kantenlänge s."""
    d = s / math.sqrt(2)
    k(plate([(0, -d), (d, 0), (0, d), (-d, 0)], (x, y, z), (1, 0, 0), (0, 0, 1), (0, 1, 0), .002), ink)
    e = d * .82
    k(plate([(0, -e), (e, 0), (0, e), (-e, 0)], (x, y - .0005, z), (1, 0, 0), (0, 0, 1), (0, -1, 0), 0), fill)
    if sym == 'spiral':
        pts = []
        for i in range(22):
            a = i * .55; rr = d * .06 + d * .022 * a; pts.append((x + rr * math.cos(a), z + rr * math.sin(a)))
        bm = bmesh.new()
        for (a0, b0), (a1, b1) in zip(pts, pts[1:]):
            dx, dz = a1 - a0, b1 - b0; L = math.hypot(dx, dz) or 1; nx, nz = -dz / L * d * .035, dx / L * d * .035
            bm.faces.new([bm.verts.new((a0 - nx, y - .001, b0 - nz)), bm.verts.new((a1 - nx, y - .001, b1 - nz)),
                          bm.verts.new((a1 + nx, y - .001, b1 + nz)), bm.verts.new((a0 + nx, y - .001, b0 + nz))])
        k(bm, ink)
    elif sym == 'drop':
        pts = [(math.sin(t) * d * .28 * (1 - .55 * (t / PI) ** 3) * (1 if t < PI else 1), -math.cos(t) * d * .36) for t in [i * PI / 8 for i in range(9)]]
        poly = [(x + px, z + pz - d * .05) for px, pz in pts] + [(x - px, z + pz - d * .05) for px, pz in reversed(pts[1:-1])]
        k(plate([(px - x, pz - z) for px, pz in poly], (x, y - .001, z), (1, 0, 0), (0, 0, 1), (0, -1, 0), 0), ink)
    else:   # Stern
        poly = [((d * .42 if i % 2 == 0 else d * .17) * math.cos(PI / 2 + i * PI / 5), (d * .42 if i % 2 == 0 else d * .17) * math.sin(PI / 2 + i * PI / 5)) for i in range(10)]
        k(plate(poly, (x, y - .001, z), (1, 0, 0), (0, 0, 1), (0, -1, 0), 0), ink)

def screws_y(k, pts, y, r=.006, mat='lab_steel_d'):
    for x, z in pts: k(CY(r, .004, (x, y - .002, z), 'Y', seg=6), mat)

def stat(roots):
    for r in roots:
        ms = [o for o in _desc(r) if o.type == 'MESH' and not o.get('col')]
        pts = [o.matrix_world @ Vector(c) for o in ms for c in o.bound_box]
        lo = [min(p[i] for p in pts) for i in range(3)]; hi = [max(p[i] for p in pts) for i in range(3)]
        print(f'STAT {r.name:14s} {mesh_tris(ms):6d} tris  {hi[0]-lo[0]:.3f} x {hi[1]-lo[1]:.3f} x {hi[2]-lo[2]:.3f} m  col {len([o for o in _desc(r) if o.get("col")])}')

# ================================================================ Fantasie-Pflanze (Wachstumsstufen)
def leaf_bm(L, W, fold=.3, n=4):
    """Rundes Blatt: Mittelrippe entlang +x, Ränder leicht hochgebogen (V), Ursprung am Stiel, Oberseite +z."""
    bm = bmesh.new(); ts = [i / n for i in range(n + 1)]
    mid = [bm.verts.new((L * t, 0, 0)) for t in ts]
    sides = []
    for sg in (1, -1):
        e = []
        for t in ts[1:-1]:
            w = W * .5 * math.sin(PI * t ** .8); e.append(bm.verts.new((L * t, sg * w, w * fold)))
        sides.append(e)
    for e in sides:
        bm.faces.new((mid[0], mid[1], e[0]))
        for i in range(len(e) - 1): bm.faces.new((mid[i + 1], mid[i + 2], e[i + 1], e[i]))
        bm.faces.new((mid[-2], mid[-1], e[-1]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces:
        if f.normal.z < 0: f.normal_flip()
    return bm

def trefoil(k, at, yaw, pitch, s, rnd, mats=('lab_leaf_a', 'lab_leaf_b')):
    """Dreierblatt (Fantasie, rund) am Ende eines kurzen Stiels."""
    at = Vector(at); d = Vector((math.cos(yaw) * math.cos(pitch), math.sin(yaw) * math.cos(pitch), math.sin(pitch)))
    tip = at + d * s * .35
    k(tube([at, tip], .0025 + s * .01, 4), 'lab_stem')
    for j, (dy, sc) in enumerate(((0, 1.0), (.75, .78), (-.75, .78))):
        k(place(leaf_bm(s * sc, s * sc * .62, .35), tip, yaw + dy + rnd.uniform(-.12, .12), pitch - .25 - abs(dy) * .25 + rnd.uniform(-.1, .1), rnd.uniform(-.2, .2)),
          mats[(j + rnd.randint(0, 1)) % 2])

def bud_spike(k, base, d, L, r, rnd, seg=6, rings=5):
    """Blütenähre: unregelmäßiger Kegel hellgrün, violette Spitzen (kleine Oktaeder)."""
    base, d = Vector(base), Vector(d).normalized()
    u = d.cross(Vector((0, 0, 1)) if abs(d.z) < .9 else Vector((1, 0, 0))).normalized(); v = d.cross(u)
    rings_ = []
    for i in range(rings + 1):
        t = i / rings; rr = r * (math.sin(PI * (.15 + .85 * t)) * (1 - .7 * t) + .08) * (1 + rnd.uniform(-.18, .18))
        c = base + d * L * t
        rings_.append([c + (u * math.cos(2 * PI * j / seg + i * .4) + v * math.sin(2 * PI * j / seg + i * .4)) * rr for j in range(seg)])
    bm = loft(rings_, True, True); k(bm, 'lab_bud')
    for _ in range(int(L / .022) + 3):
        t = rnd.uniform(.1, 1.0); a = rnd.uniform(0, 2 * PI); rr = r * (math.sin(PI * (.15 + .85 * t)) * (1 - .7 * t) + .08)
        p = base + d * L * t + (u * math.cos(a) + v * math.sin(a)) * rr * .95
        o = bmesh.new()
        s_ = r * rnd.uniform(.22, .34); vs = [Vector((s_, 0, 0)), Vector((-s_, 0, 0)), Vector((0, s_, 0)), Vector((0, -s_, 0)), Vector((0, 0, s_ * 1.4)), Vector((0, 0, -s_ * .6))]
        V = [o.verts.new(p + q) for q in vs]
        for a_, b_ in ((0, 2), (2, 1), (1, 3), (3, 0)): o.faces.new((V[a_], V[b_], V[4])); o.faces.new((V[b_], V[a_], V[5]))
        k(o, 'lab_bud_v' if rnd.random() < .55 else 'lab_bud')

def plant_stage(stage, seed):
    """Eine Wachstumsstufe als Kit-Inhalt, Ursprung = Topfmitte auf der Erde. Gibt Kit zurück."""
    rnd = random.Random(seed * 31 + stage); k = Kit('plant')
    H = (.07, .24, .5, .74)[stage]
    if stage == 0:
        k(tube([(0, 0, -.01), (.004, .002, .03), (0, .003, .055)], .003, 4), 'lab_stem')
        for sg in (1, -1): k(place(leaf_bm(.028, .022, .4, 3), (0, .003, .055), PI / 2 * sg + .3, .25), 'lab_leaf_b')
        trefoil(k, (0, .003, .06), rnd.uniform(0, PI), .9, .03, rnd)
        k(disc(.03, .002, 8, wob=.2, seed=seed), 'lab_soil')
        return k
    # Hauptstiel (leicht krumm)
    n = 12; pts = []
    for i in range(n + 1):
        t = i / n; pts.append(Vector((math.sin(t * 3 + seed) * .012 * stage, math.cos(t * 2.3 + seed) * .01 * stage, -.01 + H * t)))
    k(tube(pts, .004 + .0045 * stage, 5), 'lab_stem')
    nodes = (3, 4, 6)[stage - 1]
    tips = [pts[-1]]
    for i in range(nodes):
        t = .18 + .78 * i / max(1, nodes - 1); p = pts[int(t * n)]
        yaw0 = i * PI / 2 + rnd.uniform(-.25, .25) + seed
        s = (.06, .11, .13)[stage - 1] * (1.15 - .45 * t)
        for sg in (0, PI):
            yaw = yaw0 + sg
            if stage >= 2 and t < .75:          # Seitenast mit eigenem Blattpaar
                L = (.1, .18)[stage - 2] * (1.1 - t) + .04
                e = p + Vector((math.cos(yaw) * L, math.sin(yaw) * L, L * (.9 if stage == 3 else .6)))
                mid = p.lerp(e, .5) + Vector((0, 0, -.015))
                k(tube([p, mid, e], .003 + .0018 * stage, 4), 'lab_stem')
                trefoil(k, mid, yaw + .9, .05, s * .8, rnd); trefoil(k, e, yaw - .3, .35, s * .7, rnd)
                tips.append(e)
            trefoil(k, p, yaw, .15 - .2 * t + rnd.uniform(-.1, .1), s, rnd)
    trefoil(k, pts[-1], rnd.uniform(0, 2 * PI), 1.0, (.04, .07, .08)[stage - 1], rnd)
    if stage == 3:                              # Blütenähren an Spitze und Astenden
        for j, tp in enumerate(tips):
            d = (tp - Vector((0, 0, tp.z - .2))).normalized() if j else Vector((0, 0, 1))
            d = (d + Vector((0, 0, 2.2))).normalized()
            bud_spike(k, tp - d * .01, d, .17 if j == 0 else .1, .034 if j == 0 else .024, rnd)
    return k

# ================================================================ p_growbox
GB_W, GB_D, GB_H = 1.5, 1.5, 2.0
POT_Z = .27
POTS = [(-.36, -.34), (.36, -.34), (-.36, .36), (.36, .36)]

def build_growbox():
    r = root('p_growbox', kind='growbox', w=GB_W, d=GB_D, h=GB_H); k = Kit('gb')
    W, D, H = GB_W / 2, GB_D / 2, GB_H; t = .012
    # Stoffwände: außen schwarz, innen Reflexfolie (zwei Schalen), vorn Türöffnung 1,0 × 1,62 m mit hochgerollten Klappen
    for sx in (-1, 1):
        k(BX(sx * W - (t if sx > 0 else 0), sx * W + (0 if sx > 0 else t), -D, D, .02, H), 'lab_tent', bev=(.004, 1))
        k(BX(sx * (W - t) - (.002 if sx > 0 else 0), sx * (W - t) + (0 if sx > 0 else .002), -D + t, D - t, .03, H - t), 'lab_mylar')
    k(BX(-W, W, D - t, D, .02, H), 'lab_tent', bev=(.004, 1)); k(BX(-W + t, W - t, D - t - .002, D - t, .03, H - t), 'lab_mylar')
    k(BX(-W, W, -D, D, H - t, H), 'lab_tent', bev=(.004, 1)); k(BX(-W + t, W - t, -D + t, D - t, H - t - .002, H - t), 'lab_mylar')
    DW, DH = .5, 1.62                            # halbe Türbreite, Türhöhe
    for sx in (-1, 1):
        k(BX(sx * DW, sx * W, -D, -D + t, .02, H) if sx > 0 else BX(-W, -DW, -D, -D + t, .02, H), 'lab_tent', bev=(.003, 1))
        k(BX(sx * DW - .02, sx * DW + .02, -D - .004, -D + t, .05, DH), 'lab_ink')                     # Reißverschluss
        k(CY(.012, .03, (sx * DW, -D - .012, DH - .25), 'Y', seg=6), 'lab_steel_d')                  # Zipper
    k(BX(-DW, DW, -D, -D + t, DH, H), 'lab_tent', bev=(.003, 1))
    k(BX(-DW, DW, -D, -D + .004, .02, .2), 'lab_tent')                                                  # Schwelle
    k(CY(.065, 1.04, (0, -D - .055, DH + .02), 'X', seg=10), 'lab_tent', bev=(.006, 1))                 # hochgerollte Tür
    k(CY(.045, 1.04, (0, -D - .05, DH + .12), 'X', seg=8), 'lab_mylar')
    for sx in (-.36, .36):                                                                              # Halteschlaufen
        k(bar((sx, -D - .12, DH + .17), (sx, -D - .12, DH - .06), .04, .006), 'lab_ink')
    k(BX(-.3, .3, -D - .003, -D, 1.75, 1.92), 'lab_label'); k(move(text_bm('GROW ZONE', height=.08, width=.5, font='din'), (0, -D - .004, 1.835)), 'lab_ink')
    # Stangen an den Kanten (sichtbare Ecken, Kunststoffecken)
    for sx in (-1, 1):
        for sy in (-1, 1):
            k(BX(sx * W - .012, sx * W + .012, sy * D - .012, sy * D + .012, 0, H + .01), 'lab_pole', bev=(.004, 1))
            k(B(.07, .07, .07, sx * (W - .02), sy * (D - .02), H - .045), 'lab_pole', bev=(.01, 2))
            k(B(.06, .06, .04, sx * (W - .02), sy * (D - .02), 0), 'lab_pole', bev=(.01, 1))
    for sy in (-1, 1): k(BX(-W, W, sy * D - .012, sy * D + .012, H - .02, H + .01), 'lab_pole')
    for sx in (-1, 1): k(BX(sx * W - .012, sx * W + .012, -D, D, H - .02, H + .01), 'lab_pole')
    k(BX(-W + .02, W - .02, -.012, .012, H - .06, H - .03), 'lab_pole')                                # Querstange für die Lampe
    # Lüftungsöffnungen (Stoffkragen) an der Seite und oben
    k(CY(.11, .06, (W + .03, .35, 1.55), 'X', seg=12), 'lab_tent', bev=(.01, 1)); k(CY(.085, .065, (W + .03, .35, 1.55), 'X', seg=12), 'lab_ink')
    k(CY(.11, .06, (-.45, .4, H + .03), seg=12), 'lab_tent', bev=(.01, 1))
    # Bodenwanne
    k(BX(-W + .02, W - .02, -D + .02, D - .02, .0, .05), 'lab_pot', bev=(.012, 2))
    k(BX(-W + .05, W - .05, -D + .05, D - .05, .05, .052), 'lab_ink')
    # Lampe: LED-Balken an Ratschen
    LZ = 1.68
    k(BX(-.5, .5, -.04, .04, LZ + .05, LZ + .1), 'lab_ledbar', bev=(.006, 1))
    for i in range(6):
        y = -.45 + i * .18
        k(BX(-.55, .55, y - .03, y + .03, LZ, LZ + .05), 'lab_ledbar', bev=(.005, 1))
        k(BX(-.53, .53, y - .022, y + .022, LZ - .004, LZ), 'lab_grow')
        k(dots_z([(-.45 + j * .1, y) for j in range(10)], LZ - .005, .006, .012), 'paint_w')
    k(B(.22, .14, .06, 0, 0, LZ + .1), 'lab_ledbar', bev=(.008, 1)); k(B(.04, .01, .02, .07, -.07, LZ + .12), 'lab_led_g')
    for sx in (-1, 1):
        a = Vector((sx * .48, 0, LZ + .1)); b = Vector((sx * .45, 0, H - .05))
        k(tube([a, b], .004, 4), 'lab_ink'); k(B(.03, .02, .05, b.x, 0, b.z - .2), 'lab_ink', bev=(.004, 1))
    k(tube([(0, .05, LZ + .16), (.1, .15, LZ + .2), (.45, .5, 1.95), (.7, .6, 1.95)], .006, 5), 'lab_ink')   # Kabel zum Treiber
    # Ventilator + Aktivkohlefilter hinten oben, Flexrohr zur Seitenöffnung
    k(CY(.11, .5, (-.35, .45, 1.6), 'X', seg=14), 'lab_filter', bev=(.008, 1))
    for i in range(6): k(CY(.113, .012, (-.55 + i * .08, .45, 1.6), 'X', seg=14), 'lab_ink')
    k(CY(.09, .2, (.0, .45, 1.6), 'X', seg=12), 'lab_ledbar', bev=(.008, 1))
    pts = [Vector((.1, .45, 1.6)), Vector((.4, .42, 1.62)), Vector((.6, .38, 1.58)), Vector((W - .02, .35, 1.55))]
    k(tube(pts, .075, 10), 'lab_duct')
    for i in range(1, 9):
        p = pts[0].lerp(pts[-1], i / 9); k(torus(.077, .006, at=tuple(p), seg=10, seg2=3, axis='X'), 'lab_steel_d')
    for x in (-.55, .1): k(tube([(x, .45, 1.71), (x, .45, H - .03)], .003, 4), 'lab_ink')
    # Töpfe 2 × 2 mit Untersetzern
    for (px, py) in POTS:
        k(CY(.2, .02, (px, py, .06), seg=16), 'lab_pot', bev=(.004, 1))
        rnd = random.Random(int(px * 100 + py * 37))
        rings = [ring_pts(.15, .07, 14, px, py), ring_pts(.165, .2, 14, px, py, .03, rnd), ring_pts(.17, POT_Z, 14, px, py, .025, rnd)]
        k(loft(rings, True, False), 'lab_pot')
        k(torus(.168, .012, at=(px, py, POT_Z), seg=14, seg2=4, axis='Z'), 'lab_pot')
        k(loft([ring_pts(.158, POT_Z - .02, 14, px, py), ring_pts(.1, POT_Z - .005, 14, px, py, .1, rnd)], False, True), 'lab_soil')
        for sx in (-1, 1): k(bar((px + sx * .17, py, POT_Z - .03), (px + sx * .17, py, POT_Z + .03), .04, .008, nh=(sx, 0, 0)), 'lab_pot')
    # Hygrometer, Zeitschaltuhr, Kabel
    k(B(.08, .02, .1, -.62, .73, 1.2), 'paint_w', bev=(.006, 1)); k(B(.06, .004, .03, -.62, .719, 1.25), 'lab_lcd')
    k(B(.12, .08, .06, .62, -.95, .0), 'paint_w', bev=(.01, 1)); k(CY(.03, .012, (.62, -.995, .03), 'Y', seg=12), 'lab_blue')
    k(tube([(.62, -.9, .03), (.7, -.8, .01), (W + .01, -.4, .01), (W + .012, .2, .3), (W + .012, .3, 1.5)], .005, 4), 'lab_ink')
    mark('m_harvest', (0, -D - .3, 1.0), r, rz=0.0)
    mark('m_water', (0, -D + .15, .55), r)
    k.done('p_growbox.body', r)
    # Pflanzen: Teil plant_i (Ursprung Topfmitte auf der Erde), Kinder stage_0..3 (eigene Meshes, gemeinsam genutzt von je 2 Töpfen)
    shared = {}
    for i, (px, py) in enumerate(POTS):
        e = bpy.data.objects.new(f'p_growbox.plant_{i}', None); e.empty_display_size = .1
        bpy.context.scene.collection.objects.link(e); e.parent = r; e.location = (px, py, POT_Z - .005)
        e['part'] = f'plant_{i}'; e['idx'] = i; e['stages'] = 4
        for s in range(4):
            key = (s, i % 2)
            if key not in shared:
                kk = plant_stage(s, 3 + i % 2); o = kk.done(f'_plant_{s}_{i % 2}', None); shared[key] = o.data
                print('PLANT stage', s, 'variant', i % 2, mesh_tris([o]), 'tris')
                bpy.data.objects.remove(o, do_unlink=True)
            st = bpy.data.objects.new(f'p_growbox.plant_{i}.stage_{s}', shared[key]); bpy.context.scene.collection.objects.link(st)
            st.parent = e; st.rotation_euler = (0, 0, i * 1.9); st['stage'] = s
    colx(r, -W, W, D - .03, D, 0, H); colx(r, -W, -W + .03, -D, D, 0, H); colx(r, W - .03, W, -D, D, 0, H)
    colx(r, -W, W, -D, D, H - .03, H); colx(r, -W, W, -D, -D + .03, 0, .2); colx(r, -W, W, -D, D, 0, .05)
    return r

# ================================================================ p_dryrack
def build_dryrack():
    r = root('p_dryrack', kind='dryrack'); k = Kit('dry')
    W, D, H = .9, .3, 1.85
    TZ = (.36, .74, 1.12, 1.5)
    for sx in (-1, 1):                                                       # Seitenrahmen (Vierkantrohr) mit Rollen
        for sy in (-1, 1):
            k(BX(sx * W - .02, sx * W + .02, sy * D - .02, sy * D + .02, .1, H), 'lab_steel', bev=(.005, 1))
            k(CY(.035, .025, (sx * W, sy * D, .037), 'Y', seg=10), 'rubber', bev=(.004, 1))
            k(BX(sx * W - .025, sx * W + .025, sy * D - .03, sy * D + .03, .065, .1), 'lab_steel_d', bev=(.004, 1))
            k(B(.006, .045, .03, sx * W, sy * D, .035), 'lab_steel_d')
        for z in (.1, H - .02): k(BX(sx * W - .02, sx * W + .02, -D, D, z, z + .03), 'lab_steel', bev=(.004, 1))
        k(bar((sx * W, -D, .2), (sx * W, D, H - .2), .02, .015, nh=(1, 0, 0)), 'lab_steel_d')
    for sy in (-1, 1): k(BX(-W, W, sy * D - .015, sy * D + .015, H - .03, H), 'lab_steel', bev=(.004, 1))
    for j, z in enumerate(TZ):                                               # 4 Netzböden in Rahmen
        for (x0, x1, y0, y1) in ((-W + .02, W - .02, -D + .01, -D + .04), (-W + .02, W - .02, D - .04, D - .01), (-W + .02, -W + .05, -D + .01, D - .01), (W - .05, W - .02, -D + .01, D - .01)):
            k(BX(x0, x1, y0, y1, z - .02, z), 'lab_steel_d', bev=(.004, 1))
        k(BX(-W + .05, W - .05, -D + .04, D - .04, z - .012, z - .009), 'lab_net')
        for x in frange(-W + .1, W - .1, .1): k(BX(x - .002, x + .002, -D + .04, D - .04, z - .008, z - .004), 'lab_ink')
        for y in frange(-D + .08, D - .08, .1): k(BX(-W + .05, W - .05, y - .002, y + .002, z - .008, z - .004), 'lab_ink')
        k(BX(-W + .02, W - .02, -D + .005, -D + .02, z - .03, z + .02), 'lab_steel', bev=(.003, 1))
        k(B(.09, .004, .035, -W + .14, -D, z - .03), 'lab_label'); k(move(text_bm(f'T{j + 1}', height=.022, font='din'), (-W + .14, -D - .0025, z - .012)), 'lab_ink')
        mark(f'm_tray_{j}', (0, 0, z), r, w=2 * W - .1, d=2 * D - .08, h=(TZ[j + 1] - z - .06) if j < 3 else .3)
    # Klemmventilator oben, Kabel, Wäscheklammern
    fc = Vector((W - .2, -D + .02, H + .02))
    k(B(.1, .08, .04, fc.x, fc.y + .02, H), 'lab_ink', bev=(.006, 1)); k(rod(fc + Vector((0, .02, .04)), fc + Vector((0, .02, .2)), .012, 6), 'lab_ink')
    k(CY(.13, .07, fc + Vector((0, -.02, .3)), 'Y', seg=16), 'paint_w', bev=(.01, 1))
    for i in range(8):
        a = i * PI / 4; c = fc + Vector((0, -.06, .3))
        k(bar(c, c + Vector((math.cos(a) * .12, 0, math.sin(a) * .12)), .004, .004), 'paint_w')
    k(CY(.03, .03, fc + Vector((0, -.07, .3)), 'Y', seg=10), 'lab_ink')
    k(tube([fc + Vector((0, .05, 0)), Vector((W, D, H - .1)), Vector((W, D, .2)), Vector((W + .1, D + .05, .02))], .005, 4), 'lab_ink')
    for i in range(10):
        x = -W + .15 + i * .17; k(B(.012, .02, .05, x, D - .01, H - .06), 'lab_rubber_y' if i % 3 else 'lab_blue', bev=(.003, 1))
    k(B(.2, .004, .1, 0, -D - .002, H - .2), 'lab_label'); k(move(text_bm('DRY 60', height=.05, width=.17, font='impact'), (0, -D - .005, H - .15)), 'lab_ink')
    mark('m_in', (0, -.02, TZ[3]), r); mark('m_out', (0, -.02, TZ[0]), r)
    k.done('p_dryrack.body', r)
    for z in TZ: colx(r, -W, W, -D, D, z - .025, z)
    for sx in (-1, 1): colx(r, sx * W - .025, sx * W + .025, -D, D, 0, H)
    colx(r, -W, W, -D, D, H - .03, H)
    return r

# ================================================================ p_reactor
def build_reactor():
    r = root('p_reactor', kind='reactor'); k = Kit('rea')
    KC = Vector((-.05, .12)); KR = .42; Z0, Z1 = .52, 1.22          # Kessel
    # Edelstahl-Wanne als Sockel (Riffelblech, Ablauf)
    k(BX(-.7, .7, -.62, .65, 0, .07), 'lab_steel_d', bev=(.012, 2)); k(BX(-.66, .66, -.58, .61, .07, .075), 'lab_plate')
    k(dots_z([(x, y) for x in frange(-.6, .6, .1) for y in frange(-.52, .55, .1)], .076, .012, .004, rot=.7), 'lab_steel_d')
    # Beine
    for i in range(3):
        a = PI / 2 + i * 2 * PI / 3; p = Vector((KC.x + math.cos(a) * .36, KC.y + math.sin(a) * .36))
        k(rod((p.x, p.y, .075), (p.x * .95 + KC.x * .05, p.y * .95 + KC.y * .05, Z0 + .1), .028, 8), 'lab_steel')
        k(CY(.05, .025, (p.x, p.y, .0875), seg=10), 'lab_steel_d', bev=(.004, 1))
    # Kessel mit Klöpperboden, Doppelmantel-Ring, Schauglas
    rings = [ring_pts(.06, Z0 - .2, 20, KC.x, KC.y), ring_pts(.25, Z0 - .14, 20, KC.x, KC.y), ring_pts(.38, Z0 - .05, 20, KC.x, KC.y),
             ring_pts(KR, Z0 + .04, 20, KC.x, KC.y), ring_pts(KR, Z1, 20, KC.x, KC.y)]
    k(loft(rings, True, False), 'lab_steel', bev=None)
    k(torus(KR + .012, .022, at=(KC.x, KC.y, Z1 - .005), seg=24, seg2=5, axis='Z'), 'lab_steel')            # Flansch oben (Ring)
    k(loft([ring_pts(KR - .004, Z1, 20, KC.x, KC.y), ring_pts(KR - .004, Z0, 20, KC.x, KC.y), ring_pts(.3, Z0 - .12, 20, KC.x, KC.y)], False, True), 'lab_steel_d')   # Innenwand
    for z in (Z0 + .16, Z0 + .46): k(CY(KR + .018, .05, (KC.x, KC.y, z), seg=20), 'lab_steel_d', bev=(.006, 1))
    for i in range(10):                                                                           # Spannschrauben am Flansch
        a = i * 2 * PI / 10; k(CY(.012, .06, (KC.x + math.cos(a) * (KR + .04), KC.y + math.sin(a) * (KR + .04), Z1 - .04), seg=6), 'lab_steel_d')
    sg = Vector((KC.x + math.cos(-1.2) * KR, KC.y + math.sin(-1.2) * KR, Z0 + .3))                   # Schauglas
    k(rod(sg, sg + Vector((math.cos(-1.2), math.sin(-1.2), 0)) * .04, .06, 12), 'lab_steel_d'); k(rod(sg + Vector((math.cos(-1.2), math.sin(-1.2), 0)) * .04, sg + Vector((math.cos(-1.2), math.sin(-1.2), 0)) * .045, .045, 12), 'lab_ice')
    k(B(.26, .004, .14, KC.x - .02, KC.y - KR - .015, Z0 + .52), 'lab_label')
    k(move(text_bm('R-01', height=.07, width=.22, font='impact'), (KC.x - .02, KC.y - KR - .018, Z0 + .54)), 'lab_ink')
    hazard_diamond(k, .1, KC.x - .2, -.29, Z0 + .3, 'lab_zone_r', 'spiral', 'paint_w')
    # Abzug: fester Stutzen hinten am Kessel → Flexrohr nach oben (zur Haube des Raums, Oberkante 2,2 m)
    ex = Vector((KC.x + .18, KC.y + KR - .02, Z1 - .12))
    k(rod(ex, ex + Vector((0, .14, 0)), .07, 12), 'lab_steel'); k(CY(.08, .04, ex + Vector((0, .14, 0)), 'Y', seg=12), 'lab_steel_d')
    pts = [ex + Vector((0, .17, 0)), ex + Vector((0, .25, .1)), Vector((ex.x, .58, 1.55)), Vector((ex.x - .05, .55, 2.0)), Vector((ex.x - .05, .55, 2.2))]
    k(tube(pts, .075, 12), 'lab_duct')
    for i in range(1, 12):
        t = i / 12; p = pts[min(int(t * 4), 3)].lerp(pts[min(int(t * 4) + 1, 4)], (t * 4) % 1)
        k(torus(.077, .006, at=tuple(p), seg=12, seg2=3, axis='Z' if p.z > 1.4 else 'Y'), 'lab_steel_d')
    k(CY(.085, .06, (ex.x - .05, .55, 2.16), seg=12), 'lab_steel_d', bev=(.004, 1))
    k(bar((ex.x - .05, .62, 1.7), (ex.x - .05, .66, 1.7), .04, .01), 'lab_steel_d')
    # Ablauf unten vorn mit Kugelhahn (Teil valve), Auslauf über die Auffangschale
    OUT = Vector((KC.x, -.47, .5))
    k(tube([Vector((KC.x, KC.y, Z0 - .2)), Vector((KC.x, KC.y - .2, Z0 - .2)), Vector((KC.x, -.3, .5)), Vector((KC.x, -.4, .5))], .03, 10), 'lab_steel')
    k(B(.11, .12, .1, KC.x, -.36, .45), 'lab_steel_d', bev=(.01, 2))
    k(tube([Vector((KC.x, -.4, .5)), OUT, OUT + Vector((0, -.04, -.08))], .026, 10), 'lab_steel')
    k(B(.36, .32, .14, KC.x, -.47, .075), 'lab_steel_d', bev=(.01, 1))                             # Ständer der Auffangschale
    tr = BX(KC.x - .2, KC.x + .2, -.65, -.31, .215, .27); recess(tr, (0, 0, 1), .02, .04); k(tr, 'lab_tray', bev=(.006, 1))
    mark('m_out', (KC.x, -.48, .235), r, w=.36, d=.3)
    # Druckanzeige an eigenem Ständer vorn rechts (Ziffernblatt schaut nach −y, grüner Bereich)
    GC = Vector((.48, -.38, 1.3)); GR = .11
    k(rod((GC.x, GC.y + .06, .075), (GC.x, GC.y + .06, GC.z - .12), .018, 8), 'lab_steel')
    k(tube([Vector((GC.x, GC.y + .06, GC.z - .12)), Vector((GC.x, GC.y + .06, GC.z)), Vector((GC.x - .2, .0, Z1 - .2)), Vector((KC.x + KR * .7, KC.y - KR * .7, Z1 - .2))], .012, 6), 'lab_steel_d')
    k(CY(GR + .015, .06, (GC.x, GC.y + .03, GC.z), 'Y', seg=24), 'lab_steel', bev=(.006, 2))
    k(CY(GR, .004, (GC.x, GC.y - .001, GC.z), 'Y', seg=24), 'lab_dial')
    def arcband(a0, a1, r0, r1, mat, y):
        n = max(2, int(abs(a1 - a0) / .12)); bm = bmesh.new()
        for i in range(n):
            ta, tb = a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n
            vs = [(GC.x + rr * math.sin(t), y, GC.z + rr * math.cos(t)) for rr, t in ((r0, ta), (r1, ta), (r1, tb), (r0, tb))]
            bm.faces.new([bm.verts.new(v) for v in vs])
        k(bm, mat)
    A0, A1 = -2.36, 2.36                                                  # Skala: −135° … +135° (im Uhrzeigersinn von vorn)
    arcband(A0, A1, GR * .8, GR * .86, 'lab_ink', GC.y - .0035)
    arcband(A0 + (A1 - A0) * .55, A0 + (A1 - A0) * .8, GR * .62, GR * .8, 'lab_zone_g', GC.y - .0038)
    arcband(A0 + (A1 - A0) * .88, A1, GR * .62, GR * .8, 'lab_zone_r', GC.y - .0038)
    for i in range(11):
        t = A0 + (A1 - A0) * i / 10; c = (GC.x + GR * .74 * math.sin(t), GC.z + GR * .74 * math.cos(t))
        k(plate([(-.002, -.012), (.002, -.012), (.002, .012), (-.002, .012)], (c[0], GC.y - .004, c[1]), (math.cos(t), 0, -math.sin(t)), (math.sin(t), 0, math.cos(t)), (0, -1, 0), 0), 'lab_ink')
    k(torus(GR + .008, .009, at=tuple(GC + Vector((0, -.012, 0))), seg=24, seg2=4, axis='Y'), 'lab_steel')
    k(move(text_bm('PSI', height=.018, font='din'), (GC.x, GC.y - .0045, GC.z - .045)), 'lab_ink')
    mark('m_gauge', tuple(GC + Vector((0, -.02, 0))), r, sweep=A1 - A0, green=json.dumps([.55, .8]), red=.88)
    # Schaltkasten links mit Knöpfen, Display, Not-Aus
    k(BX(-.7, -.48, -.25, -.05, .075, 1.05), 'lab_steel_d', bev=(.012, 2))
    k(BX(-.68, -.5, -.252, -.25, .4, 1.0), 'lab_steel')
    k(B(.12, .004, .05, -.59, -.256, .9), 'lab_ink'); k(B(.1, .002, .03, -.59, -.259, .91), 'lab_lcd')
    for z, m in ((.78, 'lab_led_g'), (.7, 'lab_led_r')): k(CY(.012, .012, (-.63, -.258, z), 'Y', seg=10), m); k(CY(.02, .02, (-.55, -.26, z), 'Y', seg=12), 'lab_ink', bev=(.003, 1))
    k(CY(.035, .025, (-.59, -.265, .55), 'Y', seg=14), 'lab_zone_r', bev=(.005, 1)); k(CY(.045, .006, (-.59, -.254, .55), 'Y', seg=14), 'hazard_y')
    k(tube([Vector((-.59, -.05, .95)), Vector((-.5, .1, 1.1)), Vector((KC.x - KR, KC.y, Z1 - .25))], .01, 5), 'lab_ink')
    k(tube([Vector((-.62, -.1, .1)), Vector((-.62, .2, .08)), Vector((-.62, .6, .08))], .012, 5), 'lab_ink')
    # Kühlschlange am Mantel (Kupferrohr), Thermometer-Stutzen
    cp = [Vector((KC.x + math.cos(a) * (KR + .045), KC.y + math.sin(a) * (KR + .045), Z0 + .12 + a * .05)) for a in [i * .25 for i in range(26)]]
    k(tube(cp, .012, 6), 'brass')
    k(rod((KC.x - .3, KC.y - .2, Z1 + .01), (KC.x - .3, KC.y - .2, Z1 + .16), .012, 6), 'lab_steel_d')
    k.done('p_reactor.body', r)
    # Deckel (Teil lid): Scharnier hinten oben, Griff vorn, Einfüllstutzen
    d = Kit('lid'); HZ = Z1 + .015
    lr = [ring_pts(KR + .03, HZ, 24, KC.x, KC.y), ring_pts(KR + .03, HZ + .03, 24, KC.x, KC.y), ring_pts(KR * .8, HZ + .09, 24, KC.x, KC.y), ring_pts(KR * .4, HZ + .13, 24, KC.x, KC.y)]
    d(loft(lr, True, True), 'lab_steel')
    d(CY(.09, .06, (KC.x + .12, KC.y - .08, HZ + .1), seg=14), 'lab_steel_d', bev=(.005, 1))      # Einfüllstutzen mit Kappe
    d(CY(.1, .025, (KC.x + .12, KC.y - .08, HZ + .16), seg=14), 'lab_cap', bev=(.005, 1))
    for sx in (-1, 1): d(rod((KC.x + sx * .12, KC.y - KR - .01, HZ + .03), (KC.x + sx * .12, KC.y - KR - .09, HZ + .06), .012, 6), 'lab_steel')
    d(CY(.016, .26, (KC.x, KC.y - KR - .09, HZ + .06), 'X', seg=8), 'rubber')
    for sx in (-1, 1): d(BX(KC.x + sx * .15 - .03, KC.x + sx * .15 + .03, KC.y + KR - .02, KC.y + KR + .06, HZ, HZ + .04), 'lab_steel_d', bev=(.004, 1))
    d(CY(.02, .4, (KC.x, KC.y + KR + .05, HZ + .02), 'X', seg=10), 'lab_steel_d')
    d(CY(.035, .06, (KC.x - .18, KC.y + .05, HZ + .12), seg=10), 'lab_steel_d'); d(CY(.025, .015, (KC.x - .18, KC.y + .05, HZ + .18), seg=10), 'lab_zone_r')
    lid = d.done('p_reactor.lid', r, pivot=(KC.x, KC.y + KR + .05, HZ + .02), part='lid', axis='x', open=-1.7)
    col(lid, 2 * KR, 2 * KR, .1, (KC.x, KC.y, HZ + .05))
    mark('m_in', (KC.x, KC.y, Z1 - .05), r, r=KR - .03)
    # Zeiger (Teil gauge_needle, Achse y, zeigt in Ruhe auf 0 = −135°)
    g = Kit('needle'); nb = bmesh.new()
    vs = [Vector(v) for v in ((-.005, 0, -.015), (.005, 0, -.015), (.0015, 0, GR * .78), (-.0015, 0, GR * .78))]
    nb.faces.new([nb.verts.new(GC + Vector((0, -.006, 0)) + v) for v in vs]); g(nb, 'lab_zone_r')
    g(CY(.012, .01, GC + Vector((0, -.01, 0)), 'Y', seg=10), 'lab_ink')
    ndl = g.done('p_reactor.gauge_needle', r, pivot=tuple(GC), part='gauge_needle', axis='y', sweep=A1 - A0)
    ndl.rotation_euler = (0, A0, 0)          # Ruhelage auf „0“ (Drehung um +y = im Uhrzeigersinn von vorn)
    # Ventil (Teil valve): Handrad am Ablauf, Achse y
    VC = Vector((KC.x, -.43, .5)); v = Kit('valve')
    v(rod(VC + Vector((0, .02, 0)), VC + Vector((0, -.05, 0)), .012, 8), 'lab_steel_d')
    v(torus(.075, .01, at=tuple(VC + Vector((0, -.05, 0))), seg=18, seg2=5, axis='Y'), 'lab_zone_r')
    for i in range(4):
        a = i * PI / 2 + PI / 4; v(rod(VC + Vector((0, -.05, 0)), VC + Vector((math.cos(a) * .072, -.05, math.sin(a) * .072)), .006, 5), 'lab_zone_r')
    v(CY(.02, .03, VC + Vector((0, -.05, 0)), 'Y', seg=10), 'lab_steel_d')
    vv = v.done('p_reactor.valve', r, pivot=tuple(VC), part='valve', axis='y', turn=3.14)
    # Kollision
    colx(r, -.7, .7, -.62, .65, 0, .075)
    col(r, 2 * KR + .06, 2 * KR + .06, Z1 - .06 - .32, (KC.x, KC.y, (Z1 + .32) / 2 - .03))
    colx(r, -.7, -.48, -.25, -.05, .075, 1.05)
    colx(r, KC.x - .2, KC.x + .2, -.65, -.31, .075, .27)
    colx(r, GC.x - .14, GC.x + .14, GC.y - .04, GC.y + .1, .075, GC.z + .13)
    colx(r, ex.x - .14, ex.x + .05, .45, .66, 1.1, 2.2)
    return r

# ================================================================ p_press
def build_press():
    r = root('p_press', kind='press'); k = Kit('press')
    W, D, T = .5, .4, .78                                        # Ständer-Tisch
    k(BX(-W, W, -D, D, T - .05, T), 'lab_steel', bev=(.008, 2))
    for sx in (-1, 1):
        for sy in (-1, 1):
            k(BX(sx * (W - .04) - .025, sx * (W - .04) + .025, sy * (D - .04) - .025, sy * (D - .04) + .025, .03, T - .05), 'lab_steel_d', bev=(.004, 1))
            k(CY(.03, .03, (sx * (W - .04), sy * (D - .04), .015), seg=10), 'rubber')
    k(BX(-W + .05, W - .05, -D + .05, D - .05, .2, .23), 'lab_steel_d', bev=(.004, 1))
    for i, x in enumerate((-.3, -.05, .2)): k(B(.2, .25, .12, x, .05, .23), ('lab_blue', 'case_od', 'lab_blue')[i], bev=(.01, 1))
    # Gussrahmen (C-Form) + Kopf
    k(BX(-.3, .3, -.22, .25, T, T + .14), 'lab_press', bev=(.015, 2))
    for sx in (-1, 1): k(BX(sx * .16 - .05, sx * .16 + .05, .1, .25, T + .14, T + .85), 'lab_press', bev=(.015, 2))
    k(BX(-.24, .24, -.12, .25, T + .85, T + 1.02), 'lab_press', bev=(.015, 2))
    k(BX(-.1, .1, -.2, .1, T + .14, T + .2), 'lab_cast', bev=(.006, 1))                                 # Matrizentisch
    k(CY(.05, .025, (0, -.05, T + .2), seg=16), 'lab_steel', bev=(.004, 1)); k(CY(.03, .002, (0, -.05, T + .225), seg=16), 'lab_ink')
    for sx in (-1, 1): k(rod((sx * .16, .05, T + .14), (sx * .16, .05, T + .85), .02, 8), 'lab_steel')
    # Trichter oben (m_in)
    HC = Vector((0, .05, T + 1.02))
    k(loft([ring_pts(.05, HC.z, 14, HC.x, HC.y), ring_pts(.06, HC.z + .08, 14, HC.x, HC.y), ring_pts(.17, HC.z + .3, 14, HC.x, HC.y), ring_pts(.175, HC.z + .34, 14, HC.x, HC.y)], False, False), 'lab_steel')
    k(torus(.175, .008, at=(HC.x, HC.y, HC.z + .34), seg=16, seg2=4, axis='Z'), 'lab_steel_d')
    mark('m_in', (HC.x, HC.y, HC.z + .34), r, r=.17)
    # Schwungrad links (fest)
    FC = Vector((-.34, .1, T + .7))
    k(torus(.24, .025, at=tuple(FC), seg=24, seg2=6, axis='X'), 'lab_cast')
    for i in range(5):
        a = i * 2 * PI / 5; k(rod(FC, FC + Vector((0, math.cos(a) * .23, math.sin(a) * .23)), .013, 6), 'lab_cast')
    k(CY(.045, .08, FC + Vector((.04, 0, 0)), 'X', seg=12), 'lab_cast', bev=(.006, 1)); k(rod(FC + Vector((0, 0, 0)), FC + Vector((.2, 0, 0)), .02, 8), 'lab_steel')
    k(rod(FC + Vector((0, .2, .1)), FC + Vector((-.1, .2, .1)), .012, 6), 'lab_rubber_y')
    # Auswurfrutsche + Schale (m_out)
    ch = bmesh.new(); vs = [(-.07, -.18, T + .2), (.07, -.18, T + .2), (.07, -.38, T + .08), (-.07, -.38, T + .08)]
    ch.faces.new([ch.verts.new(v) for v in vs]); k(ch, 'lab_steel')
    for sx in (-1, 1): k(bar((sx * .07, -.18, T + .21), (sx * .07, -.38, T + .09), .03, .004, nh=(1, 0, 0)), 'lab_steel')
    k(B(.3, .22, .02, 0, -.3, T), 'lab_steel_d', bev=(.004, 1))
    tb = BX(-.13, .13, -.39, -.21, T + .02, T + .06); recess(tb, (0, 0, 1), .012, .03); k(tb, 'lab_tray', bev=(.004, 1))
    mark('m_out', (0, -.3, T + .035), r, w=.24, d=.16)
    # Schild, Gefahrzeichen, Kabel, Ölkanne
    k(B(.2, .004, .08, 0, -.124, T + .93), 'brass'); k(move(text_bm('PP-3', height=.045, width=.16, font='impact'), (0, -.127, T + .935)), 'lab_ink')
    hazard_diamond(k, .08, .2, -.224, T + .07, 'hazard_y', 'star')
    k(tube([Vector((.25, .2, T + .9)), Vector((.4, .35, T + .5)), Vector((.45, .38, .2)), Vector((.45, .45, .02))], .007, 5), 'lab_ink')
    k(CY(.04, .1, (.38, .25, T + .05), seg=10, r2=.03), 'lab_zone_r', bev=(.004, 1)); k(rod((.38, .25, T + .1), (.42, .1, T + .2), .004, 4), 'lab_steel_d')
    k.done('p_press.body', r)
    # Stempel (Teil ram): fährt in z (travel negativ = nach unten)
    m = Kit('ram'); RZ = T + .55
    m(CY(.035, .3, (0, -.05, RZ + .12), seg=12), 'lab_steel', bev=(.004, 1))
    m(BX(-.16, .16, -.07, .15, RZ + .28, RZ + .34), 'lab_cast', bev=(.008, 1))                          # Querhaupt an den Säulen
    for sx in (-1, 1): m(CY(.032, .06, (sx * .16, .05, RZ + .28), seg=10), 'lab_steel_d')
    m(CY(.028, .08, (0, -.05, RZ - .07), seg=12), 'lab_steel_d'); m(CY(.022, .02, (0, -.05, RZ - .12), seg=12), 'lab_steel')
    ram = m.done('p_press.ram', r, pivot=(0, -.05, RZ), part='ram', axis='z', travel=-.2)
    col(ram, .32, .22, .45, (0, .04, RZ + .1))
    # Hebel (Teil lever) rechts am Kopf, Drehachse x; pull = Winkel bis ganz unten
    LC = Vector((.27, .02, T + .9)); lv = Kit('lever')
    lv(CY(.05, .06, LC, 'X', seg=14), 'lab_cast', bev=(.006, 1))
    e = LC + Vector((.05, -.55, .12)); lv(rod(LC + Vector((.03, 0, 0)), e, .016, 8), 'lab_steel')
    lv(CY(.03, .12, e + Vector((0, -.06, 0)), 'Y', seg=10), 'lab_zone_r', bev=(.008, 1))
    lev = lv.done('p_press.lever', r, pivot=tuple(LC), part='lever', axis='x', pull=-.9)
    # Kollision
    colx(r, -W, W, -D, D, T - .05, T); colx(r, -W, W, -D, D, 0, T - .05)
    colx(r, -.3, .3, -.22, .25, T, T + .2); colx(r, -.24, .24, .1, .25, T + .2, T + 1.02); colx(r, -.24, .24, -.12, .1, T + .85, T + 1.02)
    col(r, .36, .36, .34, (HC.x, HC.y, HC.z + .17))
    col(r, .1, .5, .5, (FC.x, FC.y, FC.z))
    return r

# ================================================================ p_packtable
def build_packtable():
    r = root('p_packtable', kind='packtable'); k = Kit('pack')
    W, D, T = 1.0, .4, .92
    k(BX(-W, W, -D, D, T - .04, T), 'lab_steel', bev=(.008, 2))
    k(BX(-W, W, -D - .002, -D + .02, T - .07, T), 'lab_steel', bev=(.004, 1))
    for sx in (-1, 1):
        for sy in (-1, 1):
            k(BX(sx * (W - .05) - .022, sx * (W - .05) + .022, sy * (D - .05) - .022, sy * (D - .05) + .022, .03, T - .04), 'lab_steel_d', bev=(.004, 1))
            k(CY(.03, .03, (sx * (W - .05), sy * (D - .05), .015), seg=10), 'rubber')
    k(BX(-W + .03, W - .03, -D + .03, D - .03, .22, .25), 'lab_steel', bev=(.004, 1))                    # Unterboden
    # Rückwand mit Aufsatzbord
    k(BX(-W, W, D - .03, D, T, T + .62), 'lab_steel', bev=(.006, 1))
    for sx in (-1, 1): k(BX(sx * W - .02, sx * W + .02, D - .25, D, T + .4, T + .44), 'lab_steel_d')
    k(BX(-W, W, D - .25, D, T + .42, T + .45), 'lab_steel', bev=(.004, 1))
    # Waage links (m_scale) mit Anzeige
    SC = Vector((-.55, -.05, T))
    k(B(.34, .3, .05, SC.x, SC.y, T), 'paint_w', bev=(.01, 2)); k(B(.3, .26, .012, SC.x, SC.y - .01, T + .05), 'lab_steel', bev=(.003, 1))
    k(B(.14, .05, .045, SC.x, SC.y - .17, T), 'paint_w', bev=(.008, 1)); k(B(.1, .004, .025, SC.x, SC.y - .195, T + .012), 'lab_ink')
    k(B(.08, .002, .015, SC.x, SC.y - .197, T + .017), 'lab_lcd')
    for i, m in enumerate(('lab_led_g', 'lab_ink', 'lab_ink')): k(B(.015, .006, .008, SC.x + .045 - i * .02, SC.y - .195, T + .005), m)
    mark('m_scale', (SC.x, SC.y - .01, T + .062), r)
    # Tütchen-Rolle (Spender) auf dem Bord, Döschen-Stapelrohr, Etikettendrucker, Schweißgerät
    k(B(.36, .2, .03, -.45, D - .14, T + .45), 'lab_steel_d', bev=(.004, 1))
    for sx in (-1, 1): k(B(.02, .14, .18, -.45 + sx * .17, D - .14, T + .45), 'lab_steel_d', bev=(.003, 1))
    k(CY(.07, .3, (-.45, D - .14, T + .58), 'X', seg=16), 'lab_bag'); k(CY(.03, .32, (-.45, D - .14, T + .58), 'X', seg=10), 'cardboard')
    for i in range(4): k(BX(-.58, -.32, D - .21 - i * .002, D - .209 - i * .002, T + .32 + i * .06, T + .38 + i * .06), 'lab_bag')
    k(BX(-.58, -.32, D - .22, D - .2, T + .3, T + .52), 'lab_bag')                                     # Bahn hängt herunter
    for zz in (.08, .2, .32): k(BX(-.58, -.32, D - .223, D - .219, T + zz, T + zz + .004), 'lab_zip')
    for i in range(3):                                                                                    # Döschen-Rohre
        x = .05 + i * .1
        k(CY(.035, .4, (x, D - .1, T + .65), seg=12), 'lab_bag')
        for j in range(7): k(CY(.028, .045, (x, D - .1, T + .46 + j * .052), seg=10), ('lab_jar', 'lab_jar', 'lab_jar')[i])
        k(CY(.032, .015, (x, D - .1, T + .85), seg=10), 'lab_jar_cap')
    k(B(.32, .05, .12, .15, D - .07, T), 'lab_steel_d', bev=(.006, 1))
    # Etikettendrucker rechts hinten
    k(B(.22, .26, .16, .72, .1, T), 'paint_w', bev=(.015, 2)); k(B(.2, .2, .03, .72, .12, T + .16), 'lab_ink', bev=(.008, 1))
    k(B(.14, .02, .01, .72, -.035, T + .1), 'lab_ink'); k(BX(.67, .77, -.06, -.03, T + .02, T + .1), 'lab_label')
    k(move(text_bm('LBL', height=.02, font='din'), (.66, -.034, T + .14)), 'lab_ink'); k(B(.02, .004, .01, .79, -.032, T + .13), 'lab_led_g')
    k(tube([Vector((.72, .24, T + .05)), Vector((.8, .38, T + .02)), Vector((.95, .38, T - .2)), Vector((.95, .38, .3))], .005, 4), 'lab_ink')
    # Folienschweißgerät vorn rechts
    k(B(.36, .1, .05, .3, -.18, T), 'paint_w', bev=(.01, 1)); bh = B(.34, .05, .03, .3, -.2, T + .07); R(bh, .2, 'X', cent=(.3, -.17, T + .07)); k(bh, 'lab_blue', bev=(.006, 1))
    k(B(.3, .012, .006, .3, -.19, T + .05), 'lab_zone_r')
    # Kleinteile: Löffel, Pinsel, Handschuhkarton, Laborflaschen, Klemmlampe
    k(B(.22, .12, .1, -.85, .25, T), 'paint_w', bev=(.006, 1)); k(B(.08, .005, .02, -.85, .19, T + .1), 'lab_blue')
    k(bar((-.2, -.25, T + .005), (-.05, -.2, T + .005), .02, .004, nh=(0, 0, 1)), 'lab_steel')
    k(CY(.016, .01, (-.2, -.25, T), seg=8), 'lab_steel')
    for i, (x, y) in enumerate(((-.15, .2), (-.08, .25))):
        k(CY(.035, .12, (x, y, T + .06), seg=12), 'lab_bag'); k(CY(.015, .03, (x, y, T + .135), seg=8), ('lab_zone_r', 'lab_blue')[i])
    lb = Vector((.92, .3, T + .62)); k(B(.08, .05, .04, .92, D - .03, T + .58), 'lab_ink', bev=(.004, 1))
    k(rod(lb, lb + Vector((-.15, -.2, .25)), .01, 6), 'lab_ink'); k(rod(lb + Vector((-.15, -.2, .25)), lb + Vector((-.3, -.4, .15)), .01, 6), 'lab_ink')
    sh = loft([ring_pts(.03, 0, 10), ring_pts(.08, -.1, 10)], True, False); k(move(sh, lb + Vector((-.3, -.42, .16))), 'lab_blue')
    k(move(disc(.075, 0, 10), lb + Vector((-.3, -.42, .059))), 'light_warm')
    # Hinweisschilder an der Rückwand
    label_y(k, '5 PER BATCH', .38, .07, -.05, D - .031, T + .3, 'paint_w')
    hazard_diamond(k, .12, .45, D - .031, T + .28, 'lab_blue', 'drop', 'paint_w')
    k(BX(-W + .05, -W + .5, -.2, .2, T, T + .004), 'case_od')                                           # Arbeitsmatte links
    mark('m_in', (-.75, -.08, T + .004), r, w=.4, d=.36); mark('m_out', (.5, .05, T), r, w=.4, d=.3)
    k.done('p_packtable.body', r)
    colx(r, -W, W, -D, D, T - .04, T); colx(r, -W, W, -D, D, 0, T - .04); colx(r, -W, W, D - .25, D, T, T + .62)
    colx(r, .61, .83, -.03, .23, T, T + .19); colx(r, -.72, -.38, -.2, .1, T, T + .07)
    return r

# ================================================================ p_stash
def build_stash():
    r = root('p_stash', kind='stash'); k = Kit('stash')
    W, D, H, RW = .58, .48, .22, .12          # Stahlpodest 1,16 × 0,96 m (+ Rampen 0,12 m ringsum → 1,40 × 1,20 m), 0,22 m hoch
    HW, HD = .42, .32                          # Luke 0,84 × 0,64 m
    k(BX(-W, W, -D, D, 0, .02), 'lab_steel_d')
    for (x0, x1, y0, y1) in ((-W, -HW - .02, -D, D), (HW + .02, W, -D, D), (-HW - .02, HW + .02, -D, -HD - .02), (-HW - .02, HW + .02, HD + .02, D)):
        k(BX(x0, x1, y0, y1, .02, H), 'lab_plate', bev=(.004, 1))
    # Rampen ringsum (Keile), vorn/hinten schwarz-gelb gestreift
    for (ax, sg) in (('y', -1), ('y', 1), ('x', -1), ('x', 1)):
        L = W if ax == 'y' else D; bm = bmesh.new(); vs = []
        for u in (-L - RW, L + RW):
            if ax == 'y': vs.append([bm.verts.new((max(-L, min(L, u)), sg * D, H)), bm.verts.new((u, sg * (D + RW), 0)), bm.verts.new((max(-L, min(L, u)), sg * D, 0))])
            else: vs.append([bm.verts.new((sg * W, max(-L, min(L, u)), H)), bm.verts.new((sg * (W + RW), u, 0)), bm.verts.new((sg * W, max(-L, min(L, u)), 0))])
        a_, b_ = vs
        bm.faces.new((a_[0], b_[0], b_[1], a_[1])); bm.faces.new((a_[1], b_[1], b_[2], a_[2])); bm.faces.new((a_[2], b_[2], b_[0], a_[0]))
        bm.faces.new((a_[0], a_[1], a_[2])); bm.faces.new((b_[2], b_[1], b_[0]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        k(bm, 'hazard_y' if ax == 'y' else 'lab_steel_d', bev=(.004, 1))
        if ax == 'y':
            for i in range(8):
                x = -W + .02 + i * .15; q = bmesh.new()
                f = [(x, sg * (D + RW - .004), .004), (x + .06, sg * (D + RW - .004), .004), (x + .1, sg * (D + .003), H - .003), (x + .04, sg * (D + .003), H - .003)]
                vv = [q.verts.new((px, py + sg * .0015, pz + .0015)) for px, py, pz in f]; q.faces.new(vv if sg > 0 else vv[::-1]); k(q, 'hazard_k')
    # Riffelmuster auf dem Podest
    pts = [(x, y) for x in frange(-W + .05, W - .05, .07) for y in frange(-D + .05, D - .05, .07) if not (abs(x) < HW + .05 and abs(y) < HD + .05)]
    k(dots_z(pts, H + .001, .014, .004, rot=.7), 'lab_steel_d')
    # Fach darunter (dunkel ausgekleidet), Anschlagleisten, Scharniere
    k(BX(-HW - .02, HW + .02, -HD - .02, HD + .02, .02, .03), 'lab_tent')
    for (x0, x1, y0, y1) in ((-HW - .02, -HW - .01, -HD - .02, HD + .02), (HW + .01, HW + .02, -HD - .02, HD + .02), (-HW - .02, HW + .02, -HD - .02, -HD - .01), (-HW - .02, HW + .02, HD + .01, HD + .02)):
        k(BX(x0, x1, y0, y1, .03, H - .02), 'lab_tent')
    for (x0, x1, y0, y1) in ((-HW - .02, -HW, -HD - .02, HD + .02), (HW, HW + .02, -HD - .02, HD + .02), (-HW, HW, -HD - .02, -HD), (-HW, HW, HD, HD + .02)):
        k(BX(x0, x1, y0, y1, H - .03, H - .015), 'lab_steel_d')
    for sx in (-1, 1): k(CY(.016, .1, (sx * .25, HD + .02, H - .005), 'X', seg=8), 'lab_steel_d')
    for i in range(3): k(B(.12, .09, .05, -.2 + i * .14, .12, .03), 'cardboard_d', bev=(.006, 1))      # Kleinkram im Fach
    k(B(.2, .1, .03, .18, -.15, .03), 'case_black', bev=(.006, 1))
    mark('m_inside', (0, -.08, .03), r, w=2 * HW - .02, d=2 * HD - .2, h=H - .06)
    k.done('p_stash.body', r)
    # Luke (Teil hatch): Scharnier hinten, Achse x, open negativ = Vorderkante hebt sich
    h = Kit('hatch')
    h(BX(-HW + .005, HW - .005, -HD + .005, HD - .005, H - .015, H), 'lab_hatch', bev=(.004, 1))
    h(dots_z([(x, y) for x in frange(-HW + .05, HW - .05, .07) for y in frange(-HD + .05, HD - .05, .07)], H + .001, .014, .004, rot=.7), 'lab_steel_d')
    h(BX(-.1, .1, -HD + .04, -HD + .12, H, H + .006), 'lab_steel_d', bev=(.002, 1))
    h(torus(.035, .007, at=(0, -HD + .08, H + .008), seg=12, seg2=4, axis='Z'), 'lab_steel')
    h(BX(-.16, .16, -.02, .02, H, H + .002), 'hazard_y')
    hatch = h.done('p_stash.hatch', r, pivot=(0, HD + .02, H - .005), part='hatch', axis='x', open=-1.9)
    col(hatch, 2 * HW, 2 * HD, .02, (0, 0, H - .008))
    colx(r, -W, W, -D, D, 0, .03)
    colx(r, -W, -HW, -D, D, .03, H); colx(r, HW, W, -D, D, .03, H); colx(r, -HW, HW, -D, -HD, .03, H); colx(r, -HW, HW, HD, D, .03, H)
    return r

# ================================================================ Labor 2.0 (Leon 02.12.2026): Extraktor, Pilzkammer, Mischstation, Helfer-Geräte
# Alles erfunden und abstrakt: Fantasie-Apparate (Kessel → Säule → Kühler → Kolben), Fantasie-Pilz „Violet Cap“, Fantasie-Sirup „Neon“.
PAL.update({
    'lab_wax':      ('#e9a12a', .22, 0),     # Amber Wax (glasig)
    'lab_wax_d':    ('#b5661a', .3, 0),
    'lab_heat':     ('#ff6a1e', .4, 0),      # glühende Heizplatte (leuchtet)
    'lab_copper':   ('#c77a45', .32, .9),
    'lab_cool':     ('#a6ecff', .3, 0),      # kaltweiße LED (leuchtet)
    'lab_myc':      ('#efe9dc', .92, 0),     # Myzel weiß
    'lab_substr':   ('#8b6a45', .92, 0),     # Substrat/Beutel braun
    'lab_substr_b': ('#cfc3a8', .7, 0),      # Filterbeutel hell
    'lab_cap_v':    ('#6f43a8', .55, 0),     # Violet Cap
    'lab_cap_v2':   ('#9c6fd6', .55, 0),
    'lab_gill':     ('#dccbe9', .85, 0),
    'lab_stem_w':   ('#efe6d6', .75, 0),
    'lab_neon':     ('#53ffb5', .2, 0),      # Neon Drops (leuchtet leicht)
    'lab_neon2':    ('#ff4fd8', .25, 0),
    'lab_syrup':    ('#ffcc3d', .3, 0),
    'lab_wire':     ('#c3c8cc', .35, .8),    # Drahtregal verchromt
    'lab_mist':     ('#c8d8e6', .45, 0),     # Kanister „Mist“
    'lab_citrus':   ('#ff8a1f', .35, 0),
    'lab_chalk':    ('#e9e7e0', .9, 0),
    'lab_parch':    ('#efe4c4', .8, 0),      # Backpapier
    'lab_acryl':    ('#5d6b73', .1, 0),      # Rauchglas-Deckel (dunkel)
})
EMIT.update({'lab_heat': 2.2, 'lab_cool': 2.2, 'lab_neon': .9})

def gauge(k, GC, GR, face=(0, -1, 0), bands=(('lab_blue', 0, .35), ('lab_zone_g', .35, .7), ('lab_tin_band', .7, .88), ('lab_zone_r', .88, 1)), unit='°C'):
    """Rundes Messgerät, Zifferblatt schaut nach −y (Mitte GC, Radius GR): Gehäuse, Skala −135°…+135°, Farbbänder. Gibt (A0, A1) zurück."""
    k(CY(GR + .015, .05, (GC.x, GC.y + .025, GC.z), 'Y', seg=24), 'lab_steel', bev=(.006, 2))
    k(CY(GR, .004, (GC.x, GC.y - .001, GC.z), 'Y', seg=24), 'lab_dial')
    A0, A1 = -2.36, 2.36
    def arcband(a0, a1, r0, r1, mat, y):
        n = max(2, int(abs(a1 - a0) / .12)); bm = bmesh.new()
        for i in range(n):
            ta, tb = a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n
            vs = [(GC.x + rr * math.sin(t), y, GC.z + rr * math.cos(t)) for rr, t in ((r0, ta), (r1, ta), (r1, tb), (r0, tb))]
            bm.faces.new([bm.verts.new(v) for v in vs])
        k(bm, mat)
    arcband(A0, A1, GR * .8, GR * .86, 'lab_ink', GC.y - .0035)
    for mat, f0, f1 in bands: arcband(A0 + (A1 - A0) * f0, A0 + (A1 - A0) * f1, GR * .62, GR * .8, mat, GC.y - .0038)
    for i in range(11):
        t = A0 + (A1 - A0) * i / 10; c = (GC.x + GR * .74 * math.sin(t), GC.z + GR * .74 * math.cos(t))
        k(plate([(-.002, -.012), (.002, -.012), (.002, .012), (-.002, .012)], (c[0], GC.y - .004, c[1]), (math.cos(t), 0, -math.sin(t)), (math.sin(t), 0, math.cos(t)), (0, -1, 0), 0), 'lab_ink')
    k(torus(GR + .008, .009, at=tuple(GC + Vector((0, -.012, 0))), seg=24, seg2=4, axis='Y'), 'lab_steel')
    k(move(text_bm(unit, height=GR * .17, font='din'), (GC.x, GC.y - .0045, GC.z - GR * .42)), 'lab_ink')
    return A0, A1

def needle(r, name, GC, GR, A0, A1, col_='lab_zone_r'):
    g = Kit('needle'); nb = bmesh.new()
    vs = [Vector(v) for v in ((-.005, 0, -.015), (.005, 0, -.015), (.0015, 0, GR * .78), (-.0015, 0, GR * .78))]
    nb.faces.new([nb.verts.new(GC + Vector((0, -.006, 0)) + v) for v in vs]); g(nb, col_)
    g(CY(.012, .01, GC + Vector((0, -.01, 0)), 'Y', seg=10), 'lab_ink')
    o = g.done(name, r, pivot=tuple(GC), part='gauge_needle', axis='y', sweep=A1 - A0)
    o.rotation_euler = (0, A0, 0)
    return o

def table(k, W, D, T, up=.0, legs='lab_steel_d', top='lab_steel', shelf=.22):
    """Edelstahltisch W × D (halb), Höhe T, Aufkantung hinten (up), Unterboden auf shelf."""
    k(BX(-W, W, -D, D, T - .04, T), top, bev=(.008, 2))
    k(BX(-W, W, -D - .002, -D + .02, T - .07, T), top, bev=(.004, 1))
    if up: k(BX(-W, W, D - .03, D, T, T + up), top, bev=(.004, 1))
    for sx in (-1, 1):
        for sy in (-1, 1):
            k(BX(sx * (W - .05) - .022, sx * (W - .05) + .022, sy * (D - .05) - .022, sy * (D - .05) + .022, .03, T - .04), legs, bev=(.004, 1))
            k(CY(.03, .03, (sx * (W - .05), sy * (D - .05), .015), seg=10), 'rubber')
    if shelf: k(BX(-W + .03, W - .03, -D + .03, D - .03, shelf, shelf + .03), top, bev=(.004, 1))

def flask(k, c, rr, neck=.025, nl=.1, fill=.45, liq='lab_wax', glass='glass'):
    """Rundkolben (Glas) mit Hals, Mitte c (Kugelmitte), Füllung bis fill (0…1 der Höhe)."""
    c = Vector(c); seg = 14; rings = []
    for i in range(9):
        th = PI * i / 8; rings.append(ring_pts(max(.004, rr * math.sin(th)), c.z - rr * math.cos(th), seg, c.x, c.y))
    rings[-1] = ring_pts(neck, c.z + rr * .97, seg, c.x, c.y)
    rings.append(ring_pts(neck, c.z + rr + nl, seg, c.x, c.y)); rings.append(ring_pts(neck * 1.25, c.z + rr + nl + .008, seg, c.x, c.y))
    k(loft(rings, True, False), glass)
    zf = c.z - rr + 2 * rr * fill; lr = []
    for i in range(7):
        z = c.z - rr * .94 + (zf - c.z + rr * .94) * i / 6; h = z - c.z; lr.append(ring_pts(max(.004, math.sqrt(max(0, (rr * .94) ** 2 - h * h))), z, seg, c.x, c.y))
    k(loft(lr, True, True), liq)

def beaker(k, c, rr, h, fill=.5, liq='lab_wax', glass='glass'):
    c = Vector(c)
    k(loft([ring_pts(rr, c.z, 12, c.x, c.y), ring_pts(rr, c.z + h, 12, c.x, c.y), ring_pts(rr * 1.08, c.z + h + .004, 12, c.x, c.y)], True, False), glass)
    if fill: k(CY(rr * .92, h * fill, (c.x, c.y, c.z + .003 + h * fill / 2), seg=12), liq)

# ---------------------------------------------------------------- p_extractor (Kessel → Säule → Kühler → Kolben; Temperatur-Minispiel)
def build_extractor():
    r = root('p_extractor', kind='extractor'); k = Kit('extr')
    W, D, T = .8, .45, .86
    table(k, W, D, T)
    # Rückwand (Geräteträger) mit Kabelkanal, Schaltkasten, Messgerät, Schildern
    PT = T + 1.28
    k(BX(-W, W, D - .035, D, T, PT), 'lab_steel', bev=(.006, 1))
    for x in (-W + .02, W - .02): k(BX(x - .02, x + .02, D - .06, D - .035, T, PT), 'lab_steel_d', bev=(.004, 1))
    k(BX(-W + .04, W - .04, D - .07, D - .035, PT - .1, PT - .04), 'lab_steel_d', bev=(.004, 1))           # Kabelkanal oben
    for i in range(4): k(tube([Vector((-W + .2 + i * .35, D - .055, PT - .07)), Vector((-W + .22 + i * .35, D - .055, PT + .08)), Vector((-W + .22 + i * .35, D - .02, PT + .25))], .009, 5), ('rubber', 'lab_ink', 'lab_blue', 'rubber')[i])
    # Unten: Vakuumpumpe (grün) links, Umlaufkühler rechts
    k(B(.4, .3, .22, -.42, .02, .25), 'lab_press', bev=(.02, 2))
    k(CY(.095, .16, (-.7, .02, .37), 'X', seg=12), 'lab_cast', bev=(.006, 1))
    for i in range(5): k(CY(.098, .01, (-.75 + i * .025, .02, .37), 'X', seg=12), 'lab_steel_d')
    k(CY(.03, .05, (-.32, -.07, .49), seg=10), 'lab_steel_d'); k(CY(.022, .004, (-.32, -.1, .49), 'Y', seg=10), 'lab_wax')
    k(B(.44, .38, .52, .4, .0, .25), 'paint_w', bev=(.02, 2))
    k(B(.18, .004, .08, .44, -.19, .64), 'lab_ink'); k(B(.14, .002, .045, .44, -.193, .655), 'lab_lcd')
    k(move(text_bm('-12°', height=.03, font='din'), (.44, -.196, .66)), 'lab_ink')
    for i in range(7): k(BX(.22, .52, -.192, -.188, .3 + i * .035, .312 + i * .035), 'lab_ink')
    k(CY(.02, .015, (.6, -.192, .64), 'Y', seg=10), 'lab_led_g')
    # Kessel links mit Heizplatte, Heizmanschette, Schauglas, Einfüllstutzen
    BC = Vector((-.42, .05)); BR = .22; Z0 = T + .05; Z1 = T + .44
    k(CY(BR + .04, .045, (BC.x, BC.y, T + .022), seg=20), 'lab_cast', bev=(.006, 1))
    k(torus(BR + .015, .006, at=(BC.x, BC.y, T + .046), seg=24, seg2=3, axis='Z'), 'lab_heat')
    k(loft([ring_pts(BR * .7, Z0, 20, BC.x, BC.y), ring_pts(BR, Z0 + .04, 20, BC.x, BC.y), ring_pts(BR, Z1, 20, BC.x, BC.y), ring_pts(BR * .78, Z1 + .1, 20, BC.x, BC.y),
            ring_pts(.075, Z1 + .16, 20, BC.x, BC.y)], True, True), 'lab_steel')
    for z in (Z0 + .07, Z1 - .04): k(CY(BR + .012, .03, (BC.x, BC.y, z), seg=20), 'lab_steel_d', bev=(.004, 1))
    k(CY(BR + .018, .15, (BC.x, BC.y, Z0 + .2), seg=20), 'lab_tin_band', bev=(.006, 1))
    for i in range(3): k(CY(BR + .022, .01, (BC.x, BC.y, Z0 + .145 + i * .05), seg=20), 'lab_ink')
    k(tube([Vector((BC.x + BR + .02, BC.y + .06, Z0 + .2)), Vector((BC.x + BR + .09, BC.y + .14, Z0 + .1)), Vector((-.1, D - .08, T + .015)), Vector((-.1, D - .045, T + .4))], .009, 5), 'lab_ink')
    sgp = Vector((BC.x - .08, BC.y - BR, Z1 - .1))
    k(CY(.045, .03, sgp + Vector((0, -.008, 0)), 'Y', seg=12), 'lab_steel_d', bev=(.004, 1)); k(CY(.032, .004, sgp + Vector((0, -.025, 0)), 'Y', seg=12), 'lab_wax')
    k(CY(.06, .06, (BC.x, BC.y, Z1 + .19), seg=14), 'lab_steel_d', bev=(.004, 1)); k(CY(.07, .02, (BC.x, BC.y, Z1 + .23), seg=14), 'lab_cap', bev=(.004, 1))
    k(CY(.014, .1, (BC.x + .1, BC.y + .05, Z1 + .14), seg=8), 'lab_steel_d'); k(CY(.02, .02, (BC.x + .1, BC.y + .05, Z1 + .2), seg=8), 'lab_zone_r')   # Überdruckventil
    for i in range(3):                                                                                                       # Füße
        a = PI / 2 + i * 2 * PI / 3; k(B(.05, .05, .04, BC.x + math.cos(a) * (BR - .02), BC.y + math.sin(a) * (BR - .02), T), 'lab_steel_d', bev=(.006, 1))
    # Säule (Glas, Füllkörper bernsteinfarben) mitte, Flansche, Halteschellen zur Rückwand
    CC = Vector((.02, .14)); CR = .072; C0, C1 = T + .2, T + 1.12
    k(CY(.1, .2, (CC.x, CC.y, T + .1), seg=16), 'lab_steel', bev=(.008, 2))
    k(tube([Vector((BC.x + .12, BC.y + .03, Z1 + .1)), Vector((BC.x + .26, BC.y + .07, Z1 + .08)), Vector((CC.x - .16, CC.y, T + .14)), Vector((CC.x - .09, CC.y, T + .14))], .022, 8), 'lab_steel')
    k(CY(CR, C1 - C0, (CC.x, CC.y, (C0 + C1) / 2), seg=16), 'glass')
    for i in range(14): k(torus(CR * .7, .009, at=(CC.x, CC.y, C0 + .06 + i * .045), seg=10, seg2=4, axis='X' if i % 2 else 'Y'), 'lab_wax' if i < 9 else 'lab_wax_d')
    for z in (C0, (C0 + C1) / 2, C1): k(CY(CR + .022, .03, (CC.x, CC.y, z), seg=16), 'lab_steel', bev=(.005, 1))
    for z in (C0 + .25, C1 - .2):
        k(torus(CR + .012, .007, at=(CC.x, CC.y, z), seg=16, seg2=3, axis='Z'), 'lab_steel_d')
        k(bar((CC.x, CC.y + CR + .01, z), (CC.x, D - .035, z), .03, .006, nh=(0, 0, 1)), 'lab_steel_d')
    k(loft([ring_pts(CR + .02, C1 + .015, 16, CC.x, CC.y), ring_pts(CR, C1 + .1, 16, CC.x, CC.y), ring_pts(.03, C1 + .14, 16, CC.x, CC.y)], False, True), 'lab_steel')
    k(rod((CC.x - .03, CC.y, C1 + .12), (CC.x - .03, CC.y, C1 + .28), .006, 6), 'lab_steel_d'); k(CY(.014, .03, (CC.x - .03, CC.y, C1 + .29), seg=8), 'lab_ink')   # Thermometer
    k(CY(.016, .06, (CC.x + .03, CC.y, C1 + .16), seg=8), 'lab_steel_d'); k(CY(.022, .02, (CC.x + .03, CC.y, C1 + .2), seg=8), 'hazard_y')                       # Entlüftung
    mark('m_steam', (CC.x + .03, CC.y, C1 + .24), r)
    # Kühler rechts (Glasmantel, Kupferwendel), Schläuche zum Umlaufkühler
    KD = Vector((.46, .14)); KR_ = .06; K0, K1 = T + .44, T + .98
    k(tube([Vector((CC.x, CC.y, C1 + .1)), Vector((CC.x + .06, CC.y, C1 + .2)), Vector((KD.x - .1, KD.y, C1 + .2)), Vector((KD.x, KD.y, K1 + .1)), Vector((KD.x, KD.y, K1 + .02))], .02, 8), 'lab_steel')
    k(CY(KR_, K1 - K0, (KD.x, KD.y, (K0 + K1) / 2), seg=14), 'glass')
    for z in (K0, K1): k(CY(KR_ + .016, .03, (KD.x, KD.y, z), seg=14), 'lab_steel', bev=(.004, 1))
    k(tube([Vector((KD.x + math.cos(a) * .038, KD.y + math.sin(a) * .038, K0 + .03 + a * .019)) for a in [i * .35 for i in range(76)]], .008, 5), 'lab_copper')
    for z, mat, side in ((K0 + .05, 'lab_blue', 1), (K1 - .05, 'lab_zone_r', 1)):
        p0 = Vector((KD.x + KR_, KD.y, z)); k(rod(p0, p0 + Vector((.04, 0, 0)), .012, 8), 'glass')
        k(tube([p0 + Vector((.04, 0, 0)), p0 + Vector((.14, -.02, -.05)), Vector((.68, -.05, T + .02)), Vector((.68, -.05, T - .06)), Vector((.6, -.05, .78))], .012, 6), mat)
    k(bar((KD.x, KD.y + KR_ + .01, (K0 + K1) / 2), (KD.x, D - .035, (K0 + K1) / 2), .03, .006, nh=(0, 0, 1)), 'lab_steel_d')
    # Vorlage (Rundkolben) in Korkring, Ablaufrohr vom Kühler
    FL = Vector((.56, -.1, T + .13))
    k(torus(.075, .02, at=(FL.x, FL.y, T + .02), seg=14, seg2=4, axis='Z'), 'cardboard_d')
    flask(k, FL, .11, neck=.024, nl=.09, fill=.4, liq='lab_wax')
    k(tube([Vector((KD.x, KD.y, K0 - .015)), Vector((KD.x, KD.y, K0 - .06)), Vector((FL.x - .01, FL.y + .04, FL.z + .26)), Vector((FL.x, FL.y, FL.z + .2))], .012, 6), 'glass')
    k(CY(.03, .03, (FL.x, FL.y, FL.z + .23), seg=10), 'lab_steel_d')
    # Messgerät Temperatur (Teil gauge_needle) an der Rückwand über dem Kessel, Schaltkasten rechts
    GC = Vector((-.42, D - .065, T + .9)); GR = .1
    A0, A1 = gauge(k, GC, GR)
    k(B(.06, .04, .3, GC.x, D - .06, T + .55), 'lab_steel_d')                                     # Halter
    mark('m_gauge', tuple(GC + Vector((0, -.02, 0))), r, sweep=A1 - A0)
    SB = BX(.2, .7, D - .13, D - .035, T + .62, T + 1.02); k(SB, 'paint_w', bev=(.012, 2))
    k(B(.2, .004, .07, .36, D - .132, T + .9), 'lab_ink'); k(B(.17, .002, .045, .36, D - .135, T + .912), 'lab_lcd')
    k(move(text_bm('142°', height=.03, font='din'), (.36, D - .138, T + .925)), 'lab_ink')
    for i, (m_, z) in enumerate((('lab_led_g', .82), ('lab_tin_band', .76), ('lab_led_r', .7))):
        k(CY(.011, .01, (.27, D - .136, T + z), 'Y', seg=10), m_); k(CY(.022, .02, (.36 + i * .1, D - .14, T + .72), 'Y', seg=12), 'lab_ink', bev=(.003, 1))
    k(CY(.034, .025, (.62, D - .145, T + .88), 'Y', seg=14), 'lab_zone_r', bev=(.005, 1)); k(CY(.044, .006, (.62, D - .134, T + .88), 'Y', seg=14), 'hazard_y')
    label_y(k, 'FLAMMABLE · NO SPARKS', .4, .07, -.5, D - .036, T + 1.17, 'hazard_y')
    hazard_diamond(k, .11, .58, D - .036, T + 1.16, 'lab_zone_r', 'star', 'paint_w')
    k(BX(-.2, .2, D - .036, D - .035, T + 1.07, T + 1.1), 'lab_ink')
    # Absaugarm (Rüssel) über dem Säulenkopf, Flexrohr zur Decke
    AJ = Vector((-.2, D - .08, PT)); AE = Vector((CC.x - .02, CC.y - .05, C1 + .36))
    k(rod(AJ, AJ + Vector((0, 0, .08)), .025, 8), 'lab_steel_d')
    k(tube([AJ + Vector((0, 0, .06)), AJ + Vector((.05, -.06, .16)), AE + Vector((-.05, .05, .12)), AE + Vector((0, 0, .05))], .045, 10), 'lab_duct')
    k(loft([ring_pts(.05, AE.z + .05, 14, AE.x, AE.y), ring_pts(.13, AE.z - .03, 14, AE.x, AE.y), ring_pts(.13, AE.z - .05, 14, AE.x, AE.y)], False, False), 'lab_tin_band')
    k(tube([AJ + Vector((0, 0, .08)), AJ + Vector((0, .02, .22)), Vector((AJ.x, D - .02, 2.56))], .05, 10), 'lab_duct')
    # Zulauf: Ablage vorn links (m_in) – Eingaben (Haze + Lösemittel) kommen dort hin; Ausgabe-Schale vorn mitte (m_out)
    tr = BX(-.74, -.3, -.42, -.2, T, T + .03); recess(tr, (0, 0, 1), .015, .02); k(tr, 'lab_tray', bev=(.004, 1))
    mark('m_in', (-.52, -.31, T + .03), r, w=.4, d=.2)
    tr = BX(-.1, .3, -.42, -.2, T, T + .025); recess(tr, (0, 0, 1), .015, .018); k(tr, 'lab_parch', bev=(.004, 1))
    mark('m_out', (.1, -.31, T + .03), r, w=.38, d=.2)
    # Kleinkram: Becher, Thermometer, Notizbuch, Handschuhe
    beaker(k, (-.68, .25, T), .035, .1, .5, 'lab_wax'); beaker(k, (-.58, .3, T), .03, .08, .0)
    k(B(.16, .22, .015, .28, .22, T), 'lab_ink', bev=(.003, 1)); k(B(.15, .21, .004, .28, .22, T + .015), 'paper')
    k(rod((.22, .18, T + .022), (.34, .27, T + .022), .004, 5), 'lab_blue')
    k(B(.1, .14, .02, .66, .3, T), 'lab_blue', bev=(.006, 1))
    k.done('p_extractor.body', r)
    needle(r, 'p_extractor.gauge_needle', GC, GR, A0, A1)
    colx(r, -W, W, -D, D, 0, T); colx(r, -W, W, D - .14, D, T, PT)
    col(r, 2 * BR + .04, 2 * BR + .04, Z1 + .25 - T, (BC.x, BC.y, (T + Z1 + .25) / 2))
    colx(r, CC.x - .1, CC.x + .1, CC.y - .1, CC.y + .1, T, C1 + .2)
    colx(r, KD.x - .08, KD.x + .08, KD.y - .08, KD.y + .08, K0 - .05, K1 + .12)
    colx(r, FL.x - .12, FL.x + .12, FL.y - .12, FL.y + .12, T, FL.z + .24)
    return r

# ---------------------------------------------------------------- Fantasie-Pilz „Violet Cap“ (Wachstumsstufen) + p_shroom
def mush(k, base, h, cr, lean=(0, 0), rnd=None, mats=('lab_cap_v', 'lab_cap_v2'), seg=10):
    """Ein Pilz: krummer Stiel (Höhe h), Hut (Radius cr) mit Lamellen unten. base = Fuß."""
    base = Vector(base); top = base + Vector((lean[0], lean[1], h))
    mid = base.lerp(top, .5) + Vector((lean[1] * .3, -lean[0] * .3, 0))
    k(tube([base, mid, top], max(.003, cr * .2), 5), 'lab_stem_w')
    k(move(disc(cr * .32, 0, 6), base + Vector((0, 0, .002))), 'lab_myc')
    ch = cr * .7; m_ = mats[rnd.randint(0, 1) if rnd else 0]
    rings = [ring_pts(cr * .95, top.z - ch * .05, seg, top.x, top.y), ring_pts(cr, top.z + ch * .15, seg, top.x, top.y),
             ring_pts(cr * .85, top.z + ch * .55, seg, top.x, top.y), ring_pts(cr * .45, top.z + ch * .9, seg, top.x, top.y), ring_pts(.002, top.z + ch, seg, top.x, top.y)]
    k(loft(rings, False, True), m_)
    k(CY(cr * .92, .003, (top.x, top.y, top.z - ch * .05 - .0015), seg=seg), 'lab_gill')
    if cr > .025:                                                   # helle Tupfen auf großen Hüten
        for i in range(3):
            a = (rnd.uniform(0, 6.3) if rnd else i * 2.1); rr = cr * .55
            k(move(CY(cr * .1, .002, (0, 0, 0), seg=6), (top.x + math.cos(a) * rr, top.y + math.sin(a) * rr, top.z + ch * .72)), 'lab_gill')

def shroom_stage(stage, seed):
    """Pilz-Büschel auf einem Substratblock, Ursprung = Mitte der Oberseite. Gibt Kit zurück."""
    rnd = random.Random(seed * 17 + stage); k = Kit('mush')
    for i in range(5 + stage):                                       # Myzel-Polster
        b = bmesh.new(); s_ = rnd.uniform(.012, .022) * (1 + stage * .15)
        bmesh.ops.create_icosphere(b, subdivisions=1, radius=s_); jitter(b, s_ * .3, seed=seed + i)
        for v in b.verts: v.co.z *= .45
        k(move(b, (rnd.uniform(-.1, .1), rnd.uniform(-.09, .09), .002)), 'lab_myc')
    if stage == 0:
        for i in range(5):
            x, y = rnd.uniform(-.07, .07), rnd.uniform(-.06, .06)
            k(CY(.004, .016, (x, y, .008), seg=5), 'lab_stem_w'); k(move(dome(.007, seg=6, rings=2, h=.006), (x, y, .016)), 'lab_cap_v')
        return k
    n = (6, 7, 8)[stage - 1]; H = (.04, .085, .14)[stage - 1]; CR = (.014, .028, .048)[stage - 1]
    for i in range(n):
        a = i * 2 * PI / n + rnd.uniform(-.3, .3); rr = rnd.uniform(.02, .085) if i else 0
        b = (math.cos(a) * rr, math.sin(a) * rr, .004)
        out = (math.cos(a) * H * .25 * (rr / .085), math.sin(a) * H * .25 * (rr / .085))
        mush(k, b, H * rnd.uniform(.7, 1.15) * (1.15 if i == 0 else 1), CR * rnd.uniform(.75, 1.15) * (1.15 if i == 0 else 1), out, rnd, seg=8 if stage < 3 else 10)
    return k

SH_W, SH_D, SH_H = .9, .45, 2.0
SH_Z = (.3, .9, 1.5, 1.95)                     # Regalböden
SH_BAGS = [(-.56, .32), (0, .32), (.56, .32), (-.56, .92), (0, .92), (.56, .92)]   # (x, Bodenhöhe) der 6 Substratblöcke

def build_shroom():
    r = root('p_shroom', kind='shroom', w=2 * SH_W, d=2 * SH_D, h=SH_H); k = Kit('shr')
    W, D = SH_W - .04, SH_D - .04
    # Drahtregal verchromt: Pfosten, Böden mit Drahtgitter
    for sx in (-1, 1):
        for sy in (-1, 1):
            k(CY(.014, SH_H - .02, (sx * W, sy * D, (SH_H - .02) / 2), seg=8), 'lab_wire')
            k(CY(.022, .02, (sx * W, sy * D, .01), seg=8), 'rubber')
    for z in SH_Z:
        for (x0, x1, y0, y1) in ((-W, W, -D - .01, -D + .01), (-W, W, D - .01, D + .01), (-W - .01, -W + .01, -D, D), (W - .01, W + .01, -D, D)):
            k(BX(x0, x1, y0, y1, z - .025, z), 'lab_wire')
        for x in frange(-W + .08, W - .08, .08): k(BX(x - .003, x + .003, -D, D, z - .006, z), 'lab_wire')
        for y in (-D * .5, 0, D * .5): k(BX(-W, W, y - .004, y + .004, z - .014, z - .006), 'lab_wire')
    # Bodenwanne mit Erntekisten (m_out) unten
    k(BX(-W + .02, W - .02, -D + .02, D - .02, .03, .05), 'lab_pot', bev=(.008, 1))
    for i, x in enumerate((-.45, .1)):
        c = BX(x - .22, x + .22, -D + .06, D - .1, .05, .2); recess(c, (0, 0, 1), .012, .13); k(c, ('lab_blue', 'paint_w')[i], bev=(.006, 1))
    mark('m_out', (-.45, -.06, .2), r, w=.4, d=.28)
    # Substratblöcke (Filterbeutel) auf den unteren zwei Böden, Myzel an den Seiten
    rnd = random.Random(8)
    for i, (x, z) in enumerate(SH_BAGS):
        bw, bd, bh = .17, .15, .18
        b = loft([[Vector((p.x + x, p.y, z + .002)) for p in rrect(2 * bw, 2 * bd, 0, .035, 3)], [Vector((p.x + x, p.y, z + bh)) for p in rrect(2 * bw - .01, 2 * bd - .01, 0, .035, 3)]], True, True)
        k(b, 'lab_substr_b')
        k(BX(x - bw + .02, x + bw - .02, -bd - .002, -bd + .01, z + .03, z + bh - .03), 'lab_substr')       # Substrat durch den Beutel (vorn)
        for j in range(4): k(move(disc(rnd.uniform(.015, .03), 0, 8, wob=.3, seed=i * 9 + j), (x + rnd.uniform(-bw + .03, bw - .03), -bd - .003, z + rnd.uniform(.05, bh - .04))), 'lab_myc')   # (Fleck auf Vorderseite)
        k(BX(x + bw - .07, x + bw - .02, -bd - .003, -bd, z + bh - .07, z + bh - .02), 'lab_label')        # Filterflicken
        k(B(.06, .004, .03, x - .07, -bd - .003, z + .05), 'lab_label')
    # Oberster Boden: Luftbefeuchter (Tank, Nebeldüse, Schlauch), Hygrometer, Sprühflasche, Kisten
    HC = Vector((-.45, .05, SH_Z[2]))
    k(CY(.14, .26, (HC.x, HC.y, HC.z + .13), seg=16), 'paint_w', bev=(.01, 2))
    k(BX(HC.x - .04, HC.x + .04, HC.y - .142, HC.y - .13, HC.z + .05, HC.z + .2), 'lab_blue')
    k(CY(.05, .06, (HC.x, HC.y, HC.z + .29), seg=12), 'paint_w', bev=(.006, 1)); k(CY(.03, .01, (HC.x, HC.y, HC.z + .325), seg=12), 'lab_cool')
    k(tube([Vector((HC.x + .05, HC.y, HC.z + .3)), Vector((HC.x + .25, HC.y - .05, HC.z + .3)), Vector((.0, -.1, SH_Z[2] - .04)), Vector((.3, -.15, SH_Z[2] - .05)), Vector((.8, -.15, SH_Z[2] - .05))], .012, 6), 'lab_duct')
    for x in (-.56, 0, .56): k(CY(.012, .03, (x, -.15, SH_Z[2] - .07), seg=8), 'lab_steel_d')                              # Nebeldüsen
    k(B(.1, .03, .12, .35, -D + .02, HC.z), 'paint_w', bev=(.006, 1)); k(B(.07, .004, .04, .35, -D + .003, HC.z + .07), 'lab_lcd')
    k(move(text_bm('RH 92%', height=.014, font='din'), (.35, -D - .001, HC.z + .095)), 'lab_ink')
    k(CY(.035, .16, (.6, .1, HC.z + .08), seg=10), 'lab_cool'); k(CY(.02, .05, (.6, .1, HC.z + .185), seg=8), 'paint_w')
    k(B(.3, .3, .2, .15, .12, SH_Z[3]), 'lab_substr_b', bev=(.012, 1)); k(B(.3, .3, .2, -.45, .1, SH_Z[3]), 'paint_w', bev=(.012, 1))
    # LED-Leisten unter den Böden 2 und 3 (kaltweiß)
    for z in (SH_Z[1], SH_Z[2]):
        for y in (-.15, .15):
            k(BX(-W + .06, W - .06, y - .02, y + .02, z - .04, z - .028), 'lab_ledbar'); k(BX(-W + .07, W - .07, y - .014, y + .014, z - .043, z - .04), 'lab_cool')
    k(tube([Vector((W - .1, D - .02, SH_Z[1] - .03)), Vector((W - .02, D + .02, SH_Z[1] + .2)), Vector((W - .02, D + .02, SH_H - .1))], .005, 4), 'lab_ink')
    # Gewächshaus-Hülle (Klarsichtfolie) mit hochgerollter Front, Reißverschlüssen, Schild
    FW, FD, FH = SH_W, SH_D, SH_H + .04; t = .004
    for sx in (-1, 1): k(BX(sx * FW - (t if sx > 0 else 0), sx * FW + (0 if sx > 0 else t), -FD, FD, 0, FH), 'lab_film')
    k(BX(-FW, FW, FD - t, FD, 0, FH), 'lab_film'); k(BX(-FW, FW, -FD, FD, FH - t, FH), 'lab_film')
    for sx in (-1, 1):
        k(BX(sx * FW - .02, sx * FW + .02, -FD - .004, -FD + .004, 0, FH), 'lab_cool' if False else 'lab_ink')
        k(BX(sx * (FW - .09), sx * (FW - .09) + (.0 if sx > 0 else .0) + .004 * sx, -FD - .004, -FD, .02, FH - .1), 'lab_ink')
    k(CY(.06, 2 * FW - .02, (0, -FD - .05, FH - .1), 'X', seg=12), 'lab_film')
    k(CY(.035, 2 * FW - .02, (0, -FD - .05, FH - .1), 'X', seg=10), 'lab_substr_b')
    for x in (-.5, .5): k(bar((x, -FD - .11, FH - .03), (x, -FD - .11, FH - .2), .03, .005), 'lab_ink')
    k(BX(-.36, .36, -FD - .006, -FD - .002, FH + .02, FH + .14), 'labr_white' if 'labr_white' in PAL else 'lab_label')
    k(move(text_bm('MYCO CHAMBER · KEEP CLOSED', height=.045, width=.66, font='din'), (0, -FD - .008, FH + .08)), 'lab_ink')
    mark('m_in', (.0, -.32, SH_Z[0] + .02), r, w=1.2, d=.2)
    mark('m_water', (0, -.25, SH_Z[1] + .25), r)
    mark('m_harvest', (0, -FD - .3, 1.0), r)
    k.done('p_shroom.body', r)
    # Pflanzen (Pilz-Büschel): Teil plant_i, Kinder stage_0..3 (gemeinsame Meshes für je 3 Plätze)
    shared = {}
    for i, (x, z) in enumerate(SH_BAGS):
        e = bpy.data.objects.new(f'p_shroom.plant_{i}', None); e.empty_display_size = .08
        bpy.context.scene.collection.objects.link(e); e.parent = r; e.location = (x, -.02, z + .18)
        e['part'] = f'plant_{i}'; e['idx'] = i; e['stages'] = 4
        for s in range(4):
            key = (s, i % 2)
            if key not in shared:
                kk = shroom_stage(s, 5 + i % 2); o = kk.done(f'_mush_{s}_{i % 2}', None); shared[key] = o.data
                print('MUSH stage', s, 'variant', i % 2, mesh_tris([o]), 'tris')
                bpy.data.objects.remove(o, do_unlink=True)
            st = bpy.data.objects.new(f'p_shroom.plant_{i}.stage_{s}', shared[key]); bpy.context.scene.collection.objects.link(st)
            st.parent = e; st.rotation_euler = (0, 0, i * 1.3); st['stage'] = s
    colx(r, -FW, FW, FD - .03, FD, 0, FH); colx(r, -FW, -FW + .03, -FD, FD, 0, FH); colx(r, FW - .03, FW, -FD, FD, 0, FH)
    for z in SH_Z: colx(r, -FW, FW, -FD, FD, z - .025, z)
    colx(r, -FW, FW, -FD, FD, 0, .2)
    return r

# ---------------------------------------------------------------- p_mixer (Rührkessel mit Rührwerk, Sirup-Spender, Tropffläschchen)
def build_mixer():
    r = root('p_mixer', kind='mixer'); k = Kit('mix')
    W, D, T = .7, .4, .9
    table(k, W, D, T, up=.3)
    KC = Vector((-.18, .04)); KR = .25; K0, K1 = T, T + .38
    # Kessel (offen), Rand, Ablaufhahn vorn, Kühlmantel-Ringe
    for i in range(3):
        a = PI / 2 + i * 2 * PI / 3; k(B(.05, .05, .03, KC.x + math.cos(a) * (KR - .04), KC.y + math.sin(a) * (KR - .04), T), 'rubber', bev=(.006, 1))
    k(loft([ring_pts(KR * .6, K0 + .03, 20, KC.x, KC.y), ring_pts(KR, K0 + .1, 20, KC.x, KC.y), ring_pts(KR, K1, 20, KC.x, KC.y)], True, False), 'lab_steel')
    k(torus(KR + .01, .014, at=(KC.x, KC.y, K1), seg=24, seg2=4, axis='Z'), 'lab_steel')
    k(loft([ring_pts(KR - .008, K1, 20, KC.x, KC.y), ring_pts(KR - .008, K0 + .1, 20, KC.x, KC.y), ring_pts(KR * .6 - .006, K0 + .036, 20, KC.x, KC.y)], False, True), 'lab_steel_d')
    k(CY(KR - .012, .006, (KC.x, KC.y, K0 + .2), seg=20), 'lab_neon')                                # Rest Sirup (leuchtet)
    for z in (K0 + .16, K0 + .3): k(CY(KR + .012, .025, (KC.x, KC.y, z), seg=20), 'lab_steel_d', bev=(.004, 1))
    k(tube([Vector((KC.x, KC.y - KR + .02, K0 + .06)), Vector((KC.x, KC.y - KR - .05, K0 + .06)), Vector((KC.x, KC.y - KR - .07, K0 + .03))], .018, 8), 'lab_steel')
    k(bar((KC.x - .04, KC.y - KR - .05, K0 + .08), (KC.x + .04, KC.y - KR - .05, K0 + .08), .015, .01), 'lab_zone_r')
    # Rührwerk-Stativ hinten, Ausleger, Motorgehäuse (grün), Drehzahlknopf
    SP = Vector((KC.x, D - .1))
    k(B(.2, .14, .03, SP.x, SP.y, T), 'lab_cast', bev=(.006, 1))
    k(CY(.025, .95, (SP.x, SP.y, T + .475), seg=10), 'lab_steel')
    MZ = T + .64
    k(B(.08, .08, .08, SP.x, SP.y, MZ + .1), 'lab_cast', bev=(.008, 1))
    k(rod((SP.x, SP.y, MZ + .14), (KC.x, KC.y + .02, MZ + .14), .02, 8), 'lab_steel')
    k(CY(.075, .2, (KC.x, KC.y, MZ + .1), seg=14), 'lab_press', bev=(.01, 2))
    k(CY(.08, .02, (KC.x, KC.y, MZ + .2), seg=14), 'lab_cast', bev=(.004, 1))
    for i in range(8): a = i * PI / 4; k(B(.006, .02, .1, KC.x + math.cos(a) * .076, KC.y + math.sin(a) * .076, MZ + .04), 'lab_cast')
    k(CY(.02, .03, (KC.x + .03, KC.y - .075, MZ + .14), 'Y', seg=10), 'lab_ink', bev=(.003, 1)); k(B(.04, .004, .02, KC.x - .03, KC.y - .077, MZ + .14), 'lab_lcd')
    k(CY(.03, .04, (KC.x, KC.y, MZ - .02), seg=10), 'lab_steel_d')
    k(tube([Vector((KC.x + .07, KC.y + .03, MZ + .15)), Vector((KC.x + .2, D - .05, MZ + .1)), Vector((.3, D - .03, T + .2)), Vector((.3, D - .03, T - .1))], .007, 5), 'lab_ink')
    # Sirup-Spender auf Bord hinten rechts (Flaschen kopfüber mit Pumpe)
    k(BX(.08, .66, .05, D - .03, T + .32, T + .35), 'lab_steel', bev=(.004, 1))
    for x in (.1, .64): k(BX(x - .015, x + .015, D - .06, D - .03, T, T + .32), 'lab_steel_d')
    for i, (x, mat) in enumerate(((.2, 'lab_syrup'), (.37, 'lab_neon2'), (.54, 'lab_neon'))):
        k(loft([ring_pts(.025, T + .35, 12, x, .22), ring_pts(.06, T + .42, 12, x, .22), ring_pts(.06, T + .62, 12, x, .22), ring_pts(.045, T + .66, 12, x, .22)], True, True), mat)
        k(CY(.02, .05, (x, .22, T + .3), seg=10), 'paint_w'); k(rod((x, .22, T + .3), (x, .12, T + .29), .006, 6), 'paint_w')
        k(bar((x - .02, .14, T + .33), (x + .02, .14, T + .33), .02, .01, nh=(0, 0, 1)), 'lab_ink')
        k(B(.08, .004, .04, x, .156, T + .5), 'lab_label')
    # Tropffläschchen im Gestell vorn rechts, Abfüllschale (m_out)
    k(BX(.12, .6, -.36, -.08, T, T + .02), 'lab_tray', bev=(.004, 1))
    for j in range(2):
        for i in range(5):
            x, y = .18 + i * .09, -.3 + j * .1
            k(CY(.018, .055, (x, y, T + .045), seg=10), 'lab_neon' if (i + j) % 3 else 'lab_neon2'); k(CY(.008, .03, (x, y, T + .085), seg=8), 'paint_w')
    mark('m_out', (.36, -.22, T + .03), r, w=.44, d=.24)
    mark('m_in', (KC.x, KC.y, K1 - .05), r, r=KR - .05)
    # Trichter, Messbecher, Waage, Schild
    k(loft([ring_pts(.012, T + .05, 10, -.56, -.28), ring_pts(.012, T + .1, 10, -.56, -.28), ring_pts(.07, T + .18, 10, -.56, -.28)], False, False), 'lab_steel')
    beaker(k, (-.6, .2, T), .045, .13, .55, 'lab_neon'); beaker(k, (-.5, .27, T), .035, .1, .0)
    k(B(.2, .16, .03, -.58, -.05, T), 'paint_w', bev=(.008, 1)); k(B(.14, .12, .006, -.58, -.05, T + .03), 'lab_steel')
    label_y(k, 'STIR STEADY · NO SPLASH', .44, .06, .25, D - .031, T + .2, 'paint_w')
    hazard_diamond(k, .1, -.55, D - .031, T + .2, 'hazard_y', 'drop')
    k.done('p_mixer.body', r)
    # Rührwerk (Teil paddle, Achse z): Welle + zwei Flügelpaare
    p = Kit('paddle'); PC = Vector((KC.x, KC.y, MZ - .04))
    p(CY(.011, MZ - .04 - (K0 + .08), (KC.x, KC.y, (MZ - .04 + K0 + .08) / 2), seg=8), 'lab_steel')
    for z, L, rot_ in ((K0 + .1, .17, 0), (K0 + .24, .13, PI / 4)):
        for a in (rot_, rot_ + PI / 2):
            bb = B(2 * L, .012, .05, KC.x, KC.y, z); R(bb, a, 'Z', cent=(KC.x, KC.y, z)); R(bb, .3, 'X', cent=(KC.x, KC.y, z + .025)); p(bb, 'lab_steel', bev=(.003, 1))
        p(CY(.02, .03, (KC.x, KC.y, z + .025), seg=8), 'lab_steel_d')
    p.done('p_mixer.paddle', r, pivot=tuple(PC), part='paddle', axis='z')
    colx(r, -W, W, -D, D, 0, T); colx(r, -W, W, D - .03, D, T, T + .3)
    col(r, 2 * KR + .03, 2 * KR + .03, K1 - K0, (KC.x, KC.y, (K0 + K1) / 2))
    colx(r, SP.x - .05, SP.x + .05, SP.y - .05, SP.y + .05, T, T + .95)
    col(r, .16, .16, .26, (KC.x, KC.y, MZ + .1))
    colx(r, .08, .66, .05, D, T, T + .7)
    return r

# ---------------------------------------------------------------- Helfer-Geräte
def build_sprinkler():
    """Auto-Bewässerung: Wassertank mit Pumpe, Zeitschaltuhr, Verteiler und Tropfschläuchen (Bedienseite −y, Schläuche nach +x / oben)."""
    r = root('p_sprinkler', kind='sprinkler'); k = Kit('spr')
    W, D = .3, .22
    k(BX(-W, W, -D, D, 0, .04), 'lab_steel_d', bev=(.008, 1))
    TC = Vector((-.08, .0)); TR = .19
    k(loft([ring_pts(TR - .02, .04, 18, TC.x, TC.y), ring_pts(TR, .07, 18, TC.x, TC.y), ring_pts(TR, .72, 18, TC.x, TC.y), ring_pts(TR - .04, .78, 18, TC.x, TC.y)], True, True), 'lab_blue')
    for z in (.2, .45): k(torus(TR + .004, .008, at=(TC.x, TC.y, z), seg=18, seg2=3, axis='Z'), 'lab_blue')
    k(BX(TC.x - .025, TC.x + .025, TC.y - TR - .006, TC.y - TR + .02, .1, .68), 'lab_film')
    k(BX(TC.x - .018, TC.x + .018, TC.y - TR - .005, TC.y - TR + .01, .1, .5), 'lab_cool')                   # Füllstand
    for i in range(6): k(BX(TC.x + .03, TC.x + .05, TC.y - TR - .004, TC.y - TR, .15 + i * .1, .155 + i * .1), 'lab_ink')
    k(CY(.06, .04, (TC.x, TC.y, .8), seg=12), 'paint_w', bev=(.006, 1))
    k(B(.2, .16, .16, .18, -.04, .04), 'lab_press', bev=(.012, 2)); k(CY(.06, .1, (.18, -.04, .26), seg=12), 'lab_cast', bev=(.006, 1))
    k(B(.1, .04, .14, .18, -.14, .36), 'paint_w', bev=(.008, 1)); k(CY(.035, .01, (.18, -.165, .45), 'Y', seg=14), 'lab_dial'); k(B(.004, .002, .03, .18, -.172, .46), 'lab_ink')
    k(B(.04, .004, .015, .18, -.162, .39), 'lab_led_g')
    k(tube([Vector((TC.x + TR - .02, TC.y, .08)), Vector((.12, -.02, .1)), Vector((.14, -.04, .12))], .015, 6), 'lab_blue')
    k(BX(.02, .28, .1, .16, .55, .6), 'lab_steel_d', bev=(.004, 1))                                         # Verteiler
    for i in range(4):
        x = .05 + i * .07; k(CY(.012, .04, (x, .13, .53), seg=8), 'lab_steel'); k(B(.03, .01, .015, x, .112, .53), 'lab_zone_r')
        k(tube([Vector((x, .13, .6)), Vector((x, .14, .74 + i * .012)), Vector((x + .12, .15, .78 + i * .012)), Vector((1.2 + i * .025, .16, .78 + i * .012)),
                Vector((1.27 + i * .025, .17, .86)), Vector((1.27 + i * .025, .17, 1.92)), Vector((1.36 + i * .05, .19, 2.02)),
                Vector((1.45 + i * .1, .2 + i * .03, 2.05))], .006, 5), 'lab_ink')   # tief an der Wand entlang, dann hoch aufs Zeltdach der Growbox
        for z in (.5, 1.1, 1.6): k(BX(1.25 + i * .025, 1.29 + i * .025, .15, .19, z + i * .01, z + .015 + i * .01), 'frame_dark') if i == 0 else None
    k(tube([Vector((.18, .0, .32)), Vector((.18, .1, .45)), Vector((.15, .13, .55))], .012, 6), 'lab_blue')
    k(tube([Vector((.25, .1, .3)), Vector((W, .15, .2)), Vector((W + .1, .2, .02))], .007, 5), 'rubber')
    label_y(k, 'AUTO DRIP', .16, .05, TC.x, TC.y - TR - .008, .76, 'lab_label')
    k.done('p_sprinkler.body', r)
    colx(r, -W, W, -D, D, 0, .82)
    return r

def build_vacuum():
    """Vakuumierer auf Rollwagen: Kammergerät mit Rauchglas-Deckel, Folienrolle, Beutelkarton."""
    r = root('p_vacuum', kind='vacuum'); k = Kit('vac')
    W, D, T = .34, .24, .78
    for sx in (-1, 1):
        for sy in (-1, 1):
            k(BX(sx * (W - .03) - .015, sx * (W - .03) + .015, sy * (D - .03) - .015, sy * (D - .03) + .015, .1, T), 'lab_steel_d', bev=(.004, 1))
            k(CY(.035, .03, (sx * (W - .03), sy * (D - .03), .04), 'X', seg=10), 'rubber', bev=(.004, 1)); k(B(.04, .05, .04, sx * (W - .03), sy * (D - .03), .06), 'lab_steel_d')
    for z in (.12, .45, T - .03):
        b = BX(-W, W, -D, D, z, z + .03); recess(b, (0, 0, 1), .02, .015); k(b, 'lab_steel', bev=(.005, 1))
    k(bar((-W - .04, -D + .03, T + .02), (-W - .04, D - .03, T + .02), .025, .025), 'rubber'); k(bar((-W, -D + .03, T + .02), (-W - .05, -D + .03, T + .02), .02, .02), 'lab_steel_d'); k(bar((-W, D - .03, T + .02), (-W - .05, D - .03, T + .02), .02, .02), 'lab_steel_d')
    # Kammergerät
    k(B(.46, .34, .12, .02, .0, T), 'paint_w', bev=(.015, 2))
    k(BX(-.19, .23, -.15, .15, T + .12, T + .125), 'lab_steel_d')
    dm = loft([[Vector((p.x + .02, p.y, T + .125)) for p in rrect(.42, .3, 0, .04, 3)], [Vector((p.x + .02, p.y, T + .2)) for p in rrect(.38, .26, 0, .05, 3)]], False, True)
    k(dm, 'lab_acryl'); k(BX(-.19, .23, -.155, -.13, T + .118, T + .14), 'lab_steel', bev=(.004, 1))
    k(BX(-.16, .2, -.16, -.15, T + .02, T + .1), 'lab_ink'); k(B(.08, .004, .03, -.08, -.172, T + .06), 'lab_lcd')
    for i, m_ in enumerate(('lab_led_g', 'lab_blue', 'lab_zone_r')): k(B(.03, .006, .02, .05 + i * .045, -.172, T + .05), m_)
    k(BX(-.12, .16, -.03, .03, T + .126, T + .134), 'lab_zone_r')                                         # Schweißbalken
    # Folienrolle + Beutelkarton + fertige Vakuumpäckchen unten
    k(CY(.06, .4, (0, 0, .58), 'X', seg=14), 'lab_film'); k(CY(.025, .42, (0, 0, .58), 'X', seg=10), 'cardboard')
    for sx in (-1, 1): k(B(.02, .06, .1, sx * .21, 0, .48), 'lab_steel_d')
    k(B(.3, .2, .14, -.08, 0, .15), 'cardboard', bev=(.006, 1)); label_y(k, 'VAC BAGS', .2, .05, -.08, -.1, .22, 'lab_label')
    for i in range(3): k(B(.12, .08, .02, .2, -.05 + i * .02, .15 + i * .021), 'lab_film', bev=(.006, 1)); k(B(.1, .06, .012, .2, -.05 + i * .02, .154 + i * .021), 'lab_ice' if i % 2 else 'lab_haze')
    k(tube([Vector((.2, .17, T + .05)), Vector((.28, .22, T - .1)), Vector((.3, .22, .3)), Vector((.4, .3, .02))], .006, 4), 'lab_ink')
    k.done('p_vacuum.body', r)
    colx(r, -W - .06, W, -D, D, 0, T + .2)
    return r

def build_analyzer():
    """Analysegerät auf kleinem Labortisch: Gehäuse mit schrägem Bildschirm (Spektrum), Probenkarussell, Drucker, Probenständer."""
    r = root('p_analyzer', kind='analyzer'); k = Kit('ana')
    W, D, T = .36, .25, .8
    table(k, W, D, T, shelf=.18)
    # Gehäuse mit schrägem Bildschirm
    k(B(.42, .34, .2, -.08, .05, T), 'paint_w', bev=(.02, 2))
    sc = loft([[Vector(p) for p in ((-.29, -.12, T + .2), (.13, -.12, T + .2), (.13, .22, T + .2), (-.29, .22, T + .2))],
               [Vector(p) for p in ((-.29, .0, T + .34), (.13, .0, T + .34), (.13, .22, T + .34), (-.29, .22, T + .34))]], True, True)
    k(sc, 'paint_w', bev=(.012, 2))
    n = Vector((0, -.14, .12)).normalized()
    o = Vector((-.08, -.065, T + .272)) + n * .002; u = Vector((1, 0, 0)); v = Vector((0, .12, .14)).normalized()
    k(plate([(-.17, -.055), (.17, -.055), (.17, .055), (-.17, .055)], o, u, v, n, 0), 'lab_ink')
    k(plate([(-.15, -.045), (.15, -.045), (.15, .045), (-.15, .045)], o + n * .001, u, v, n, 0), 'screen')
    pts = [(-.14 + i * .014, -.03 + (.06 if i in (6, 7, 14) else .025 if i in (5, 8, 13, 15) else .006 * (i % 3))) for i in range(21)]
    for (a0, b0), (a1, b1) in zip(pts, pts[1:]):
        k(plate([(a0, b0), (a1, b1), (a1, b1 + .003), (a0, b0 + .003)], o + n * .0018, u, v, n, 0), 'lab_lcd')
    k(B(.36, .004, .03, -.08, -.122, T + .1), 'lab_ink'); k(move(text_bm('QX-7 ANALYZER', height=.016, font='din'), (-.08, -.125, T + .12)), 'paint_w')
    for i, m_ in enumerate(('lab_led_g', 'lab_tin_band')): k(CY(.008, .008, (.08 + i * .03, -.124, T + .06), 'Y', seg=8), m_)
    # Probenkarussell oben rechts mit Fläschchen
    CC = Vector((.22, .05, T))
    k(CY(.11, .06, (CC.x, CC.y, T + .03), seg=18), 'lab_steel_d', bev=(.006, 1)); k(CY(.1, .02, (CC.x, CC.y, T + .07), seg=18), 'lab_cast')
    for i in range(8):
        a = i * PI / 4; p = (CC.x + math.cos(a) * .07, CC.y + math.sin(a) * .07)
        k(CY(.011, .045, (p[0], p[1], T + .1), seg=8), 'glass'); k(CY(.009, .02, (p[0], p[1], T + .088), seg=8), ('lab_wax', 'lab_ice', 'lab_cap_v', 'lab_neon', 'lab_haze', 'lab_pill')[i % 6])
        k(CY(.012, .012, (p[0], p[1], T + .128), seg=8), ('lab_zone_r', 'lab_blue', 'paint_w')[i % 3])
    k(CY(.025, .06, (CC.x, CC.y, T + .11), seg=10), 'lab_steel')
    # Etikettendrucker mit Ausdruck, Probenständer, Pipette
    k(B(.12, .1, .06, -.28, .16, T + .2), 'lab_ink', bev=(.008, 1))
    k(plate([(-.04, 0), (.04, 0), (.04, .07), (-.04, .07)], (-.28, .11, T + .24), (1, 0, 0), (0, -.35, .94), (0, -1, 0), 0), 'paper')
    k(B(.18, .06, .04, -.22, -.18, T), 'lab_blue', bev=(.006, 1))
    for i in range(5): k(CY(.008, .07, (-.29 + i * .035, -.18, T + .055), seg=6), 'glass')
    k(rod((.1, -.17, T + .01), (.22, -.12, T + .02), .006, 6), 'paint_w'); k(CY(.01, .03, (.22, -.12, T + .035), seg=8), 'lab_zone_r')
    k(tube([Vector((-.08, .22, T + .05)), Vector((-.1, D + .02, T - .05)), Vector((-.1, D + .02, .25))], .007, 5), 'lab_ink')
    k.done('p_analyzer.body', r)
    colx(r, -W, W, -D, D, 0, T); colx(r, -.3, .14, -.13, .23, T, T + .35)
    return r

def build_climate():
    """Klimagerät (Wandgerät): Ursprung Mitte unten an der Wand, Gerät schaut nach −y; Kältemittelleitungen + Kondensatschlauch nach hinten/unten."""
    r = root('p_climate', kind='climate'); k = Kit('cli')
    W, D, H = .45, .12, .3
    body = loft([[Vector((p.x, p.y + .02, 0)) for p in rrect(2 * W, 2 * D - .04, 0, .04, 3)], [Vector((p.x, p.y, .06)) for p in rrect(2 * W, 2 * D, 0, .05, 3)],
                 [Vector((p.x, p.y, H - .05)) for p in rrect(2 * W, 2 * D, 0, .06, 3)], [Vector((p.x, p.y + .01, H)) for p in rrect(2 * W - .02, 2 * D - .02, 0, .05, 3)]], True, True)
    k(body, 'paint_w', bev=None)
    k(BX(-W + .03, W - .03, -D - .004, -D + .01, .04, .08), 'lab_ink')                                      # Luftauslass
    lv = B(2 * W - .08, .05, .008, 0, -D - .01, .07); R(lv, -.5, 'X', cent=(0, -D, .07)); k(lv, 'labr_white' if 'labr_white' in PAL else 'paint_w', bev=(.003, 1))
    for x in frange(-W + .05, W - .05, .06): k(BX(x - .002, x + .002, -.04, .08, H - .002, H + .002), 'lab_steel_d')   # Gitter oben
    k(B(.1, .004, .03, W - .12, -D - .002, H - .1), 'lab_ink'); k(B(.08, .002, .02, W - .12, -D - .005, H - .095), 'lab_lcd')
    k(move(text_bm('18°', height=.014, font='din'), (W - .12, -D - .006, H - .09)), 'lab_ink')
    k(CY(.006, .004, (W - .2, -D - .002, H - .085), 'Y', seg=8), 'lab_led_g')
    k(move(text_bm('COOLAIR', height=.025, font='din'), (-W + .12, -D - .002, H - .08)), 'lab_steel_d')
    for i, (m_, rr) in enumerate((('lab_steel_d', .012), ('lab_steel_d', .009), ('lab_ink', .007))):   # Leitungen + Kondensat hinten in die Wand
        k(tube([Vector((-W + .1 + i * .035, D - .03, .06)), Vector((-W + .1 + i * .035, D + .02, .04)), Vector((-W + .1 + i * .035, D + .06, .04))], rr, 6), m_)
    k(BX(-W + .05, -W + .26, D, D + .02, .0, .1), 'paint_w', bev=(.004, 1))                                 # Wanddurchführung
    k(BX(-W, W, D - .006, D, .02, H - .02), 'lab_steel_d')                                                  # Montageplatte
    k.done('p_climate.body', r)
    colx(r, -W, W, -D, D, 0, H)
    return r

# ---------------------------------------------------------------- Türschalter der Geheimtür (Leon 02.12.2026)
PAL.update({
    'lab_sw_box':   ('#b3b7ad', .55, .15),   # Schaltkasten, pulverbeschichtet lichtgrau
    'lab_sw_lid':   ('#c3c6bc', .5, .15),
    'lab_led_r0':   ('#4c1813', .18, 0),     # Leuchtmelder aus (dunkles Glas)
    'lab_led_g0':   ('#123b1d', .18, 0),
    'lab_chrome':   ('#dfe3e6', .14, 1.0),
    'lab_scratch':  ('#d3d6d2', .3, .8),     # Kratzer: blankes Metall
})

def build_labswitch():
    """Türschalter (Wandgerät, Ursprung Mitte unten AN DER WAND, Bedienseite −y): Montageplatte mit Warnstreifen und Senkschrauben,
    Schaltkasten (Deckel mit Dichtfuge, Scharniere, Deckelschrauben, Überfalle mit Vorhängeschloss), Schild, großer Kipphebel
    (Teil lever, Achse x, Ruhelage unten = zu, open = Winkel bis oben), Leuchtmelder rot/grün (Glas aus; Teile lamp_r/lamp_g = leuchtende
    Gläser, das Spiel blendet sie ein), Kabelrohr mit Schellen in eine Abzweigdose und zurück in die Wand, Kabelverschraubung unten,
    Kratzer, Warnaufkleber mit abgelöster Ecke. Marken m_lever (Drehpunkt), m_front (vor dem Hebel, Blickziel)."""
    r = root('p_labswitch', kind='labswitch'); k = Kit('lsw')
    PW, PH, PT = .13, .42, .008                                            # Montageplatte: halbe Breite, Höhe, Stärke
    BW, BY, Z0, Z1 = .088, -.084, .085, .325                               # Kasten: halbe Breite, Vorderkante, unten, oben
    LY = BY - .007                                                         # Deckel-Vorderfläche
    mp = BX(-PW, PW, -PT, 0, 0, PH); k(mp, 'steel_grey', bev=(.004, 1))
    # Warnstreifen unten
    k(BX(-PW + .008, PW - .008, -PT - .0006, -PT, .012, .05), 'hazard_y')
    for i in range(6):
        x = -PW + .012 + i * .04
        k(plate([(0, 0), (.016, 0), (.034, .036), (.018, .036)], (x, -PT - .0012, .013), (1, 0, 0), (0, 0, 1), (0, -1, 0), 0), 'hazard_k')
    # Senkschrauben der Platte (mit Schlitz)
    for x, z in ((-PW + .018, .07), (PW - .018, .07), (-PW + .018, PH - .02), (PW - .018, PH - .02)):
        k(CY(.008, .004, (x, -PT - .001, z), 'Y', seg=10), 'lab_steel_d')
        k(B(.011, .0012, .0018, x, -PT - .0032, z - .0009), 'lab_ink')
    # Kasten + Dichtfuge + Deckel (vertiefte Mittelfläche)
    k(BX(-BW, BW, BY, -PT, Z0, Z1), 'lab_sw_box', bev=(.012, 2))
    k(BX(-BW + .004, BW - .004, BY - .0015, BY + .002, Z0 + .004, Z1 - .004), 'lab_ink')
    lid = BX(-BW + .002, BW - .002, LY, BY - .0012, Z0 + .002, Z1 - .002); recess(lid, (0, -1, 0), .012, .002); k(lid, 'lab_sw_lid', bev=(.004, 1))
    for x, z in ((-BW + .013, Z0 + .013), (BW - .013, Z0 + .013), (-BW + .013, Z1 - .013), (BW - .013, Z1 - .013)):   # Deckelschrauben
        k(CY(.0055, .004, (x, LY - .0015, z), 'Y', seg=8), 'lab_chrome')
        k(B(.0075, .001, .0014, x, LY - .0036, z - .0007), 'lab_ink')
    for z in (Z0 + .04, Z1 - .04):                                          # Scharniere links
        k(CY(.0065, .045, (-BW - .002, LY + .002, z), seg=8), 'lab_sw_box')
        k(CY(.0025, .052, (-BW - .002, LY + .002, z), seg=6), 'lab_chrome')
    # Überfalle + Vorhängeschloss rechts
    k(BX(BW - .004, BW + .012, LY - .003, LY + .01, .19, .225), 'lab_chrome', bev=(.002, 1))
    k(BX(BW + .004, BW + .01, LY - .012, LY - .003, .2, .215), 'lab_chrome')
    k(B(.024, .012, .028, BW + .007, LY - .02, .158), 'brass', bev=(.003, 1))
    k(torus(.0085, .0022, at=(BW + .007, LY - .02, .19), seg=10, seg2=4, axis='Y'), 'lab_chrome')
    k(CY(.003, .002, (BW + .007, LY - .0265, .168), 'Y', seg=6), 'lab_ink')
    # Schild oben
    k(BX(-.062, .062, LY - .0016, LY, .284, .312), 'lab_ink', bev=(.001, 1))
    k(move(text_bm('DOOR CONTROL', height=.013, width=.11, font='din'), (0, LY - .0021, .298)), 'paint_w')
    # Leuchtmelder: Fassung, Chromring, Glas aus (das leuchtende Glas ist je ein Teil)
    LZ, LX = .255, .042
    for sx, m_ in ((-1, 'lab_led_r0'), (1, 'lab_led_g0')):
        x = sx * LX
        k(CY(.016, .006, (x, LY - .003, LZ), 'Y', seg=14), 'lab_cast', bev=(.002, 1))
        k(torus(.0145, .0028, at=(x, LY - .0065, LZ), seg=14, seg2=4, axis='Y'), 'lab_chrome')
        gl = dome(.012, seg=12, rings=4, h=.008); R(gl, PI / 2, 'X'); k(move(gl, (x, LY - .006, LZ)), m_)
        t = text_bm('CLOSED' if sx < 0 else 'OPEN', height=.0075, width=.04, font='din'); k(move(t, (x, LY - .0011, LZ - .025)), 'lab_ink')
    # Hebel-Schild (gelb) mit Pfeilen
    HZ = .165
    k(BX(-.045, .045, LY - .0018, LY - .0004, HZ - .068, HZ + .052), 'hazard_y', bev=(.001, 1))
    k(move(text_bm('OPEN', height=.011, width=.05, font='impact'), (0, LY - .0022, HZ + .038)), 'lab_ink')
    k(move(text_bm('CLOSE', height=.011, width=.05, font='impact'), (0, LY - .0022, HZ - .055)), 'lab_ink')
    for sz in (1, -1):
        zz = HZ + sz * .022
        k(plate([(-.008, 0), (.008, 0), (0, .009 * sz)], (-.032, LY - .0022, zz), (1, 0, 0), (0, 0, 1), (0, -1, 0), 0), 'lab_ink')
        k(plate([(-.008, 0), (.008, 0), (0, .009 * sz)], (.032, LY - .0022, zz), (1, 0, 0), (0, 0, 1), (0, -1, 0), 0), 'lab_ink')
    # Lagerbock des Hebels (fest)
    k(CY(.022, .012, (0, LY - .008, HZ), 'Y', seg=16), 'lab_cast', bev=(.002, 1))
    for sx in (-1, 1): k(BX(sx * .016 - .005, sx * .016 + .005, LY - .03, LY - .012, HZ - .014, HZ + .014), 'lab_cast', bev=(.002, 1))
    # Griffspuren/Kratzer rund um den Hebel und am Deckel
    rnd = random.Random(41)
    for i in range(9):
        cx_, cz_ = rnd.uniform(-.06, .06), rnd.uniform(Z0 + .02, Z1 - .06)
        if abs(cx_) < .05 and HZ - .07 < cz_ < HZ + .06: continue
        L = rnd.uniform(.008, .022); a = rnd.uniform(0, PI)
        k(plate([(-L / 2, -.0006), (L / 2, -.0006), (L / 2, .0006), (-L / 2, .0006)], (cx_, LY - .0005, cz_), (math.cos(a), 0, math.sin(a)), (-math.sin(a), 0, math.cos(a)), (0, -1, 0), 0), 'lab_scratch')
    for i in range(5):
        a = rnd.uniform(0, 2 * PI); rr = rnd.uniform(.03, .042); L = rnd.uniform(.006, .014)
        cx_, cz_ = math.cos(a) * rr, HZ + math.sin(a) * rr
        k(plate([(-L / 2, -.0005), (L / 2, -.0005), (L / 2, .0005), (-L / 2, .0005)], (cx_, LY - .0024, cz_), (-math.sin(a), 0, math.cos(a)), (math.cos(a), 0, math.sin(a)), (0, -1, 0), 0), 'lab_scratch')
    # Warnaufkleber unten links (Ecke löst sich)
    SC = Vector((-.058, 0, Z0 + .024)); s_ = .028
    k(plate([(-s_ / 2, -s_ * .38), (s_ / 2, -s_ * .38), (0, s_ * .5)], (SC.x, LY - .0019, SC.z), (1, 0, 0), (0, 0, 1), (0, -1, 0), 0), 'lab_ink')
    k(plate([(-s_ * .4, -s_ * .3), (s_ * .4, -s_ * .3), (0, s_ * .4)], (SC.x, LY - .0023, SC.z), (1, 0, 0), (0, 0, 1), (0, -1, 0), 0), 'hazard_y')
    k(move(text_bm('!', height=.011, font='impact'), (SC.x, LY - .0027, SC.z - .001)), 'lab_ink')
    k(plate([(0, 0), (.007, 0), (0, .007)], (SC.x + s_ * .5 - .007, LY - .0035, SC.z - s_ * .38), (1, 0, 0), (-.3, -.7, .65), (0, -1, -.4), 0), 'paper')
    # Kabelverschraubung unten + Kabel zurück in die Wand
    for x in (-.04, .04):
        k(CY(.009, .012, (x, (BY - PT) / 2, Z0 - .006), seg=8), 'lab_ink')
        k(CY(.0065, .006, (x, (BY - PT) / 2, Z0 - .015), seg=8), 'rubber')
    k(tube([Vector((-.04, (BY - PT) / 2, Z0 - .017)), Vector((-.04, (BY - PT) / 2, .06)), Vector((-.05, -.02, .035)), Vector((-.05, .006, .03))], .0045, 6), 'rubber')
    # Kabelrohr nach oben mit Schellen → Abzweigdose → Bogen zurück in die Wand
    CX, CYy, JZ = .045, -.03, .56
    k(CY(.011, JZ - Z1, (CX, CYy, (Z1 + JZ) / 2), seg=10), 'steel_grey')
    for z in (Z1 + .07, Z1 + .17):
        k(BX(CX - .016, CX + .016, CYy - .014, -PT, z - .007, z + .007), 'lab_steel_d', bev=(.002, 1))
        for sx in (-1, 1): k(CY(.004, .003, (CX + sx * .022, -PT - .0015, z), 'Y', seg=6), 'lab_chrome')
        k(BX(CX - .026, CX + .026, -PT - .0008, -PT, z - .006, z + .006), 'lab_steel_d')
    k(BX(CX - .042, CX + .042, -.062, -PT, JZ, JZ + .085), 'lab_sw_box', bev=(.006, 2))
    jl = BX(CX - .038, CX + .038, -.066, -.062, JZ + .004, JZ + .081); k(jl, 'lab_sw_lid', bev=(.002, 1))
    for sx in (-1, 1):
        for zz in (JZ + .012, JZ + .073): k(CY(.004, .003, (CX + sx * .03, -.0675, zz), 'Y', seg=6), 'lab_chrome')
    k(tube([Vector((CX, -.035, JZ + .085)), Vector((CX, -.035, JZ + .12)), Vector((CX, -.02, JZ + .14)), Vector((CX, .006, JZ + .145))], .011, 8), 'steel_grey')
    k(CY(.016, .008, (CX, -PT - .002, JZ + .145), 'Y', seg=10), 'lab_steel_d')                          # Wandrosette
    k.done('p_labswitch.body', r)
    # Kipphebel (Teil lever): Achse x durch den Lagerbock, gebaut in Ruhelage unten (zu); open = Winkel bis ganz oben
    PV = Vector((0, LY - .021, HZ)); lv = Kit('lsw_lever'); DOWN = .55
    lv(CY(.0085, .042, PV, 'X', seg=10), 'lab_chrome')
    lv(CY(.012, .02, PV, 'X', seg=12), 'lab_cast', bev=(.002, 1))
    arm = rod(PV, PV + Vector((0, -.085, 0)), .0065, 8); R(arm, DOWN, 'X', cent=PV); lv(arm, 'lab_chrome')
    kn = CY(.0145, .042, PV + Vector((0, -.1, 0)), 'Y', seg=12); R(kn, DOWN, 'X', cent=PV); lv(kn, 'lab_zone_r', bev=(.004, 1))
    kc = CY(.011, .004, PV + Vector((0, -.122, 0)), 'Y', seg=12); R(kc, DOWN, 'X', cent=PV); lv(kc, 'lab_ink')
    lv.done('p_labswitch.lever', r, pivot=tuple(PV), part='lever', axis='x', open=-2 * DOWN)
    # Leuchtende Gläser (Teile lamp_r / lamp_g)
    for sx, nm, m_ in ((-1, 'lamp_r', 'lab_led_r'), (1, 'lamp_g', 'lab_led_g')):
        lk = Kit('lsw_' + nm); gl = dome(.0128, seg=12, rings=4, h=.0088); R(gl, PI / 2, 'X'); lk(move(gl, (sx * LX, LY - .0058, LZ)), m_)
        lk.done('p_labswitch.' + nm, r, pivot=(sx * LX, LY - .006, LZ), part=nm)
    mark('m_lever', tuple(PV), r)
    mark('m_front', (0, -.32, HZ), r)
    # Kollision: Platte + Kasten, Hebel-Bereich, Kabelrohr/Dose
    colx(r, -PW, PW, BY - .01, 0, 0, PH); colx(r, -.03, .03, LY - .135, BY - .01, HZ - .09, HZ + .09)
    colx(r, CX - .045, CX + .045, -.07, 0, PH, JZ + .16)
    return r

# ================================================================ labgoods
GOODS = {}
def good(gid, key, name):
    def deco(fn):
        GOODS[gid] = (key, name, fn); return fn
    return deco

def canister(k, mat, title, sub, hz='spiral'):
    W, D, H = .1, .065, .28
    b = BX(-W, W, -D, D, 0, H - .03); recess(b, (0, -1, 0), .025, -.004); k(b, mat, bev=(.018, 2))
    k(BX(-W + .02, W - .02, -D + .01, D - .01, H - .03, H - .015), mat, bev=(.008, 1))
    k(bar((-W + .04, 0, H - .015), (-W + .04, 0, H + .02), .035, .03), mat, bev=(.006, 1))      # Griff
    k(bar((-W + .04, 0, H + .02), (W - .08, 0, H + .02), .035, .03), mat, bev=(.006, 1))
    k(bar((W - .08, 0, H + .02), (W - .08, 0, H - .015), .035, .03), mat, bev=(.006, 1))
    k(CY(.026, .03, (W - .035, -.02, H - .02), seg=12), mat); k(CY(.03, .03, (W - .035, -.02, H + .005), seg=12), 'lab_cap', bev=(.004, 1))
    for i in range(6): k(BX(-W + .01, -W + .013, -D + .015, D - .015, .03 + i * .035, .045 + i * .035), mat)   # Rippen seitlich
    k(BX(-W + .03, W - .03, -D - .004, -D - .001, .06, .2), 'lab_label')
    k(move(text_bm(title, height=.035, width=.14, font='impact'), (0, -D - .005, .165)), 'lab_ink')
    k(move(text_bm(sub, height=.012, width=.14, font='din'), (0, -D - .005, .13)), 'lab_ink')
    hazard_diamond(k, .045, -.04, -D - .005, .09, 'lab_zone_r' if hz == 'spiral' else 'hazard_y', hz)
    k(BX(.0, W - .04, -D - .005, -D - .004, .075, .085), mat); k(BX(.0, W - .06, -D - .005, -D - .004, .095, .1), mat)
    return (2 * W, 2 * D, H + .04)

def open_box(k, W, D, H, t=.005):
    """Oben offener Karton (Boden + 4 Wände, innen dunkler)."""
    k(BX(-W, W, -D, D, 0, .006), 'cardboard', bev=(.002, 1)); k(BX(-W + t, W - t, -D + t, D - t, .006, .008), 'cardboard_d')
    for (x0, x1, y0, y1) in ((-W, W, -D, -D + t), (-W, W, D - t, D), (-W, -W + t, -D + t, D - t), (W - t, W, -D + t, D - t)):
        k(BX(x0, x1, y0, y1, 0, H), 'cardboard', bev=(.002, 1))
    for (x0, x1, y0, y1) in ((-W + t, W - t, -D + t, -D + t + .001), (-W + t, W - t, D - t - .001, D - t), (-W + t, -W + t + .001, -D + t, D - t), (W - t - .001, W - t, -D + t, D - t)):
        k(BX(x0, x1, y0, y1, .008, H - .002), 'cardboard_d')
    k(BX(-W - .001, W + .001, -.012, .012, H - .03, H), 'hall_tape' if 'hall_tape' in PAL else 'lab_bag')

@good('lab_seeds', 'i:seeds', 'Haze-Setzlinge')
def g_seeds(k):
    W, D, H = .16, .11, .09
    open_box(k, W, D, H)
    for sx in (-1, 1): k(plate([(-D, 0), (D, 0), (D, .06), (-D, .06)], (sx * W, 0, H), (0, 1, 0), (sx * .5, 0, .86), (sx, 0, 0), .003), 'cardboard')
    rnd = random.Random(5)
    for i in range(4):
        for j in range(3):
            x, y = -W + .045 + i * .077, -D + .045 + j * .068
            k(B(.05, .05, .055, x, y, .02), 'lab_soil', bev=(.006, 1))
            kk = plant_stage(0, 7 + i + j)
            for o in kk.o: o.data.transform(Matrix.Translation((x, y, .075)) @ Matrix.Rotation(rnd.uniform(0, 6), 4, 'Z') @ Matrix.Scale(.9, 4)); k.o.append(o)
    label_y(k, 'HAZE SEEDLINGS', .2, .045, 0, -D, .05, 'lab_label', text_h=.022)
    k(move(text_bm('12 PCS', height=.01, font='din'), (.12, -D - .002, .02)), 'lab_ink')
    return (2 * W, 2 * D, .16)

@good('lab_fert', 'i:fert', 'Nährlösung')
def g_fert(k): return canister(k, 'lab_fert', 'VERDANT', 'GROW SOLUTION 5L', 'drop')

@good('lab_reag_a', 'i:reag_a', 'Reagenz Azur')
def g_reag_a(k): return canister(k, 'lab_azur', 'AZUR', 'REAGENT A · KEEP SEALED')

@good('lab_reag_b', 'i:reag_b', 'Reagenz Kobalt')
def g_reag_b(k): return canister(k, 'lab_kobalt', 'KOBALT', 'REAGENT B · KEEP SEALED', 'star')

@good('lab_cat', 'i:cat', 'Katalysator-Kapseln')
def g_cat(k):
    Rr, H = .05, .12
    k(CY(Rr, H - .01, (0, 0, (H - .01) / 2), seg=20), 'lab_tin', bev=(.003, 1))
    for z in (.008, H - .018): k(CY(Rr + .002, .008, (0, 0, z), seg=20), 'lab_tin')
    k(CY(Rr + .004, .015, (0, 0, H - .01), seg=20), 'lab_tin_band', bev=(.003, 1)); k(CY(.03, .002, (0, 0, H + .005), seg=16), 'lab_tin')
    k(CY(Rr + .001, .055, (0, 0, .055), seg=20), 'lab_tin_band')
    k(move(text_bm('ZENIT', height=.022, width=.07, font='impact'), (0, -Rr - .0015, .068)), 'paint_w')
    k(move(text_bm('CATALYST CAPS', height=.007, width=.07, font='din'), (0, -Rr - .0015, .045)), 'lab_ink')
    for i, a in enumerate((.2, 1.1, 2.0)):
        c = Vector((math.cos(a) * .08, math.sin(a) * .03 - .06, .008))
        k(place(CY(.007, .022, (0, 0, 0), 'X', seg=8), c, a), 'lab_caps')
    return (2 * Rr + .03, 2 * Rr + .03, H + .01)

@good('lab_base', 'i:base', 'Pressbasis (Sack)')
def g_base(k):
    W, D, H = .22, .15, .09
    rings = []
    for i in range(7):
        t = i / 6; z = H * (.5 - .5 * math.cos(PI * t)); s = .78 + .22 * math.sin(PI * t)
        rings.append([Vector((p.x * s, p.y * s, z)) for p in rrect(2 * W, 2 * D, 0, .05, 3)])
    k(loft(rings, True, True), 'lab_sack')
    k(B(.04, 2 * D * .8, .018, W - .01, 0, H * .3), 'lab_sack', bev=(.006, 1))                        # Naht
    for y in frange(-D * .7, D * .7, .03): k(B(.012, .004, .004, W - .01, y, H * .3 + .018), 'lab_ink')
    k(plate([(-.13, -.07), (.13, -.07), (.13, .07), (-.13, .07)], (-.02, 0, H + .001), (1, 0, 0), (0, 1, 0), (0, 0, 1), 0), 'lab_blue')
    t = text_bm('PRESS BASE', height=.035, width=.22, font='impact'); R(t, -PI / 2, 'X'); k(move(t, (-.02, .015, H + .002)), 'paint_w')
    t = text_bm('25 KG · WHITE', height=.014, width=.2, font='din'); R(t, -PI / 2, 'X'); k(move(t, (-.02, -.035, H + .002)), 'lab_ink')
    return (2 * W, 2 * D, H)

@good('lab_dye', 'i:dye', 'Farbstoff Flamingo')
def g_dye(k):
    rings = [ring_pts(.035, 0, 16), ring_pts(.04, .005, 16), ring_pts(.04, .13, 16), ring_pts(.032, .155, 16), ring_pts(.014, .17, 16), ring_pts(.014, .185, 16)]
    k(loft(rings, True, True), 'lab_flamingo')
    k(CY(.018, .03, (0, 0, .182), seg=12), 'paint_w', bev=(.003, 1))
    k(CY(.041, .07, (0, 0, .07), seg=16), 'lab_label')
    k(move(text_bm('FLAMINGO', height=.016, width=.06, font='impact'), (0, -.0415, .085)), 'lab_flamingo')
    k(move(text_bm('DYE · PINK', height=.007, width=.05, font='din'), (0, -.0415, .065)), 'lab_ink')
    hazard_diamond(k, .02, 0, -.0415, .048, 'hazard_y', 'drop')
    return (.09, .09, .21)

@good('lab_bags', 'i:bags', 'Verpackung')
def g_bags(k):
    W, D, H = .15, .11, .12
    open_box(k, W, D, H)
    for sy in (-1, 1): k(plate([(-W, 0), (W, 0), (W, .07), (-W, .07)], (0, sy * D, H), (1, 0, 0), (0, sy * .55, .83), (0, sy, 0), .003), 'cardboard')
    for i in range(5): k(BX(-W + .02, -.01, -D + .02 + i * .004, -D + .02 + i * .004 + .003, .03, .13 - i * .004), 'lab_bag')
    for i in range(3):
        for j in range(2): k(CY(.022, .05, (.045 + i * .045 - .02, -.03 + j * .06, H - .04), seg=12), 'lab_jar'); k(CY(.023, .012, (.045 + i * .045 - .02, -.03 + j * .06, H - .009), seg=12), 'lab_jar_cap')
    k(BX(-W + .02, -.01, .02, .09, .03, .1), 'lab_zip')
    label_y(k, 'PACKAGING', .16, .035, 0, -D, .055, 'lab_label', text_h=.018)
    return (2 * W, 2 * D, H + .06)

@good('lab_b_haze', 'b:haze', 'Haze-Ernte (Bündel)')
def g_b_haze(k):
    rnd = random.Random(9)
    for i in range(5):                                         # liegendes Bündel: Stiele + Ähren entlang +x
        y = -.03 + i * .015; z = .025 + (i % 2) * .015
        k(tube([(-.13, y * .3, .02), (-.05, y * .6, z), (.02, y, z + .005)], .004, 4), 'lab_stem')
        bud_spike(k, (-.02, y, z), (1, y * 1.5 + rnd.uniform(-.1, .1), rnd.uniform(-.05, .1)), .11 + rnd.uniform(0, .03), .026, rnd)
    for x in (-.07, -.055): k(torus(.018, .004, at=(x, 0, .025), seg=10, seg2=4, axis='X'), 'lab_string')
    k(tube([(-.06, 0, .043), (-.08, -.02, .06), (-.1, -.03, .045)], .002, 3), 'lab_string')
    return (.27, .1, .07)

@good('lab_b_ice', 'b:ice', 'Blue Ice (Kristallblech)')
def g_b_ice(k):
    W, D, H = .18, .13, .035
    t = BX(-W, W, -D, D, 0, H); recess(t, (0, 0, 1), .012, .025); k(t, 'lab_tray', bev=(.004, 1))
    rnd = random.Random(4)
    for i in range(46):
        x, y = rnd.uniform(-W + .03, W - .03), rnd.uniform(-D + .03, D - .03); s = rnd.uniform(.012, .03)
        bm = cyl(s * .5, s * rnd.uniform(.8, 1.6), at=(0, 0, 0), seg=rnd.choice((4, 5, 6)), r2=s * .15)
        R(bm, rnd.uniform(-.7, .7), 'X'); R(bm, rnd.uniform(-.7, .7), 'Y'); R(bm, rnd.uniform(0, 6), 'Z')
        k(move(bm, (x, y, .012)), 'lab_ice' if i % 3 else 'lab_ice_d')
    k(BX(-W + .015, W - .015, -D + .015, D - .015, .012, .016), 'lab_ice_d')
    for sx in (-1, 1): k(bar((sx * (W + .002), -.05, H - .01), (sx * (W + .002), .05, H - .01), .012, .006, nh=(sx, 0, 0)), 'lab_tray')
    return (2 * W, 2 * D, H + .03)

@good('lab_b_pills', 'b:pills', 'Pink Panther (Pillenschale)')
def g_b_pills(k):
    Rr, H = .12, .035
    k(loft([ring_pts(Rr - .02, 0, 24), ring_pts(Rr, H, 24), ring_pts(Rr - .006, H, 24), ring_pts(Rr - .024, .006, 24)], True, True), 'lab_tray')
    k(CY(Rr - .022, .01, (0, 0, .006), seg=24), 'lab_pill_d')
    rnd = random.Random(2)
    for i in range(34):
        a = rnd.uniform(0, 2 * PI); rr = math.sqrt(rnd.random()) * (Rr - .035)
        p = CY(.009, .0055, (0, 0, -.00275), seg=8); R(p, rnd.uniform(-.4, .4), 'X'); R(p, rnd.uniform(-.4, .4), 'Y')
        k(move(p, (math.cos(a) * rr, math.sin(a) * rr, .016 + rnd.uniform(0, .006))), 'lab_pill')
    return (2 * Rr, 2 * Rr, H)

# ---------------------------------------------------------------- Ware: durchsichtige Päckchen (Leons Wunsch 01.12.2026)
# Je Sorte eigene Form, Inhalt durch die Folie sichtbar; Prime = Gold (Etikett/Band/Kopfkarte). 16 × 10 cm, liegend, gut im Regal zu sehen.
# Folie (Material lab_film, durchsichtig) als eigenes Objekt <id>.film: AO nur auf dem Inhalt (Folie würde ihn sonst verdunkeln).
ALPHA['lab_film'] = .17
PAL['lab_film'] = ('#f4fbfc', .1, 0)
PAL['lab_bud'] = ('#5aa32e', .8, 0); PAL['lab_bud_d'] = ('#2f6e1f', .85, 0); PAL['lab_pistil'] = ('#e3812e', .7, 0)
PAL['lab_ice_core'] = ('#1d84d6', .12, .05); PAL['lab_pill_v'] = ('#ff5fae', .4, 0)
PAL['lab_tape_b'] = ('#1f6fd6', .55, 0)
FILM = []                                               # Folien-Teile des gerade gebauten Päckchens (build_goods legt sie als <id>.film an)
def film(bm, bev=None): FILM.append((bm, bev))

def pillow(W, D, H, puff, r=.008, x0=None, x1=None, n=7):
    """Prall gefüllter Folienbeutel: abgerundetes Rechteck, oben/unten eingezogen (puff), x0..x1 = Ausdehnung in x."""
    x0 = -W if x0 is None else x0; x1 = W if x1 is None else x1; cx, w = (x0 + x1) / 2, (x1 - x0)
    rings = []
    for i in range(n):
        t = i / (n - 1); z = .0012 + (H - .0024) * t; ins = puff * (1 - math.sin(PI * t)) ** 1.4
        rings.append([Vector((p.x + cx, p.y, z)) for p in rrect(w - 2 * ins, 2 * D - 2 * ins, 0, max(.002, r - ins * .3), 3)])
    return loft(rings, True, True)

def label_top(k, x, y, w, d, z, title, sub, prime, rot=0.0, base=None):
    k(plate([(-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2)], (x, y, z), (math.cos(rot), math.sin(rot), 0), (-math.sin(rot), math.cos(rot), 0), (0, 0, 1), .0008), base or ('gold' if prime else 'lab_label'))
    for txt, hh, off, mat in ((title, d * .34, d * .12, 'lab_ink'), (sub, d * .2, -d * .26, 'lab_ink')):
        t = text_bm(txt, height=hh, width=w * .86, font='impact' if txt == title else 'din'); R(t, -PI / 2, 'X'); R(t, rot, 'Z')
        k(move(t, (x - math.sin(rot) * off, y + math.cos(rot) * off, z + .0011)), mat)

def pack_haze(k, prime):
    W, D, H = .08, .05, .05
    film(pillow(W - .012, D, H, .013, x0=-W + .012, x1=W - .012))
    for sx in (-1, 1):                                              # Schweißnähte an den Enden (Folie, gerippt)
        film(BX(sx * (W - .013), sx * W, -D + .006, D - .006, H * .46, H * .54))
        for j in range(4): k(BX(sx * (W - .011 + j * .0028) - .0006, sx * (W - .011 + j * .0028) + .0006, -D + .008, D - .008, H * .455, H * .545), 'lab_bag')
    k(BX(W - .03, W - .024, -D + .012, D - .012, H - .006, H - .0035), 'lab_haze_d')   # grüner Zipper oben
    rnd = random.Random(11 + prime)
    for i in range(26):                                             # Blüten-Büschel, dicht an dicht
        c = Vector((rnd.uniform(-W + .03, W - .03), rnd.uniform(-D + .016, D - .016), rnd.uniform(.014, H - .016)))
        s_ = rnd.uniform(.012, .019); b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=1, radius=s_); jitter(b, s_ * .3, seed=i + 40)
        for v in b.verts: v.co.x *= 1.35; v.co.z *= .75
        R(b, rnd.uniform(0, 6.3), 'Z'); k(move(b, c), 'lab_bud_d' if i % 3 == 0 else 'lab_bud')
        if i % 2 == 0:                                              # helle Härchen
            for j in range(3): k(move(CY(.0012, .006, (0, 0, 0), seg=4), c + Vector((rnd.uniform(-s_, s_), rnd.uniform(-s_, s_) * .6, s_ * .7))), 'lab_pistil')
    label_top(k, -.012, 0, .072, .042, H - .0008, 'GREEN HAZE', 'PRIME' if prime else 'STANDARD', prime)
    for i in range(3):                                              # Blatt-Symbol (drei runde Blättchen)
        a = PI / 2 + i * 2 * PI / 3; k(move(CY(.0045, .0006, (0, 0, 0), seg=10), (.035 + math.cos(a) * .005, math.sin(a) * .005, H + .0004)), 'lab_fert')
    return (2 * W, 2 * D, H)

def pack_ice(k, prime):
    W, D, H = .08, .05, .038
    film(BX(-W, W, -D, D, .0005, H), bev=(.005, 2))                 # straff vakuumiert: fast ein Ziegel
    k(BX(-W + .005, W - .005, -D + .005, D - .005, .003, H - .009), 'lab_ice_core')
    rnd = random.Random(23 + prime)
    for i in range(64):                                             # Kristallsplitter an allen Seiten
        side = rnd.random(); s_ = rnd.uniform(.007, .014)
        if side < .55: c = Vector((rnd.uniform(-W + .01, W - .01), rnd.uniform(-D + .01, D - .01), H - .009 + rnd.uniform(0, .004)))
        elif side < .8: c = Vector((rnd.uniform(-W + .01, W - .01), rnd.choice((-1, 1)) * (D - .007), rnd.uniform(.008, H - .01)))
        else: c = Vector((rnd.choice((-1, 1)) * (W - .007), rnd.uniform(-D + .01, D - .01), rnd.uniform(.008, H - .01)))
        bm = cyl(s_ * .42, s_ * rnd.uniform(1, 1.7), at=(0, 0, -s_ * .6), seg=rnd.choice((4, 5, 6)), r2=s_ * .08)
        R(bm, rnd.uniform(.5, 1.5), 'X'); R(bm, rnd.uniform(0, 6.3), 'Z'); k(move(bm, c), 'lab_ice' if i % 4 else 'lab_ice_d')
    tape = 'gold' if prime else 'lab_tape_b'
    for x in (-.048, .048):                                         # zwei Klebebänder quer herum
        k(BX(x - .008, x + .008, -D - .0012, D + .0012, H, H + .0012), tape)
        for sy in (-1, 1): k(BX(x - .008, x + .008, sy * D - .0006, sy * D + sy * .0006 + (.0006 if sy < 0 else 0), .0005, H + .0012), tape)
    label_top(k, 0, 0, .06, .062, H + .0004, 'BLUE ICE', 'PRIME' if prime else 'STANDARD', prime, rot=PI / 2)
    return (2 * W, 2 * D, H + .002)

def pack_pills(k, prime):
    W, D, H = .08, .05, .03
    xc = W - .032                                                   # Kopfkarte x ∈ [xc, W]
    film(pillow(W, D, H, .007, r=.006, x0=-W, x1=xc + .004))
    card = 'gold' if prime else 'lab_flamingo'
    k(BX(xc, W, -D, D, H * .42, H * .42 + .0024), card, bev=(.0008, 1))
    for z in (H * .42 - .0002, H * .42 + .0026):                    # Aufhänge-Loch (Euro-Schlitz) als dunkle Ovale oben/unten
        k(plate([(math.cos(a) * .0045, math.sin(a) * .013) for a in [i * 2 * PI / 14 for i in range(14)]], (W - .009, 0, z), (1, 0, 0), (0, 1, 0), (0, 0, 1 if z > H * .42 else -1), 0), 'lab_ink')
    k(BX(xc - .008, xc - .003, -D + .006, D - .006, H - .0075, H - .005), 'lab_pill_d')   # Zipper
    t = text_bm('PINK PANTHER', height=.0075, width=.085, font='impact'); R(t, -PI / 2, 'X'); R(t, PI / 2, 'Z'); k(move(t, (xc + .011, 0, H * .42 + .0026)), 'lab_ink')
    t = text_bm('PRIME' if prime else '50 CT', height=.0045, width=.04, font='din'); R(t, -PI / 2, 'X'); R(t, PI / 2, 'Z'); k(move(t, (xc + .019, 0, H * .42 + .0026)), 'lab_ink')
    rnd = random.Random(31 + prime)
    for i in range(58):                                             # Pillen in zwei lockeren Lagen
        c = Vector((rnd.uniform(-W + .012, xc - .012), rnd.uniform(-D + .012, D - .012), .007 + (i % 2) * .009 + rnd.uniform(0, .003)))
        p = CY(.0072, .0045, (0, 0, 0), seg=10); R(p, rnd.uniform(-.5, .5), 'X'); R(p, rnd.uniform(-.5, .5), 'Y')
        k(move(p, c), 'lab_pill_v' if i % 4 else 'lab_pill_d')
    return (2 * W, 2 * D, H)

# ---------------------------------------------------------------- Labor 2.0: Zutaten, Zwischenprodukte, Ware (alles Fantasie)
@good('lab_solv', 'i:solv', 'Lösemittel Mist')
def g_solv(k): return canister(k, 'lab_mist', 'MIST', 'SOLVENT · FLAMMABLE', 'star')

@good('lab_syrup', 'i:syrup', 'Grundsirup Neon')
def g_syrup(k): return canister(k, 'lab_syrup', 'NEON', 'BASE SYRUP · 5L', 'drop')

@good('lab_spores', 'i:spores', 'Sporen-Set Mycel')
def g_spores(k):
    W, D, H = .1, .07, .05
    k(BX(-W, W, -D, D, 0, H), 'paint_w', bev=(.006, 2))
    k(BX(-W + .008, W - .008, -D + .008, D - .008, H - .012, H + .001), 'lab_ink')                 # Schaumeinlage
    for i in range(4):
        y = -D + .021 + i * .033
        k(CY(.009, .12, (-.01, y, H + .002), 'X', seg=8), 'glass'); k(CY(.0065, .08, (-.02, y, H + .002), 'X', seg=8), 'lab_myc')
        k(CY(.011, .025, (.06, y, H + .002), 'X', seg=8), 'lab_cap_v')
    k(BX(-W, W, D - .006, D + .004, H, H + .12), 'paint_w', bev=(.004, 1))                              # Deckel offen (steht hinten)
    label_y(k, 'MYCEL', .15, .05, 0, D - .006, H + .075, 'lab_cap_v', 'paint_w')
    k(move(text_bm('SPORE KIT · 4 VIALS', height=.009, width=.15, font='din'), (0, D - .0075, H + .035)), 'lab_ink')
    return (2 * W, 2 * D + .01, H + .12)

@good('lab_substr', 'i:substr', 'Substrat (Beutel)')
def g_substr(k):
    W, D, H = .12, .08, .15
    rings = []
    for i in range(6):
        t = i / 5; s_ = 1 + .06 * math.sin(PI * t); rings.append([Vector((p.x * s_, p.y * s_, H * t)) for p in rrect(2 * W, 2 * D, 0, .03, 3)])
    k(loft(rings, True, True), 'lab_substr_b')
    k(plate([(-W + .01, 0), (W - .01, 0), (W - .03, .05), (-W + .03, .05)], (0, 0, H), (1, 0, 0), (0, -.3, .95), (0, -1, 0), .003), 'lab_substr_b')   # umgeschlagene Lasche
    k(BX(-W + .02, W - .02, -D - .006, -D, .015, .09), 'lab_substr')                                        # Substrat sichtbar
    k(BX(.03, .09, -D - .007, -D - .005, .1, .14), 'lab_label')                                              # Filterflicken
    label_y(k, 'GROW SUBSTRATE', .15, .03, -.03, -D - .007, .12, 'lab_label', text_h=.014)
    k(move(text_bm('3 KG', height=.012, font='din'), (-.08, -D - .008, .1)), 'lab_ink')
    return (2 * W, 2 * D, H + .05)

@good('lab_flav', 'i:flav', 'Aroma Citrus Kick')
def g_flav(k):
    rings = [ring_pts(.032, 0, 16), ring_pts(.036, .005, 16), ring_pts(.036, .12, 16), ring_pts(.028, .145, 16), ring_pts(.012, .16, 16), ring_pts(.012, .175, 16)]
    k(loft(rings, True, True), 'lab_citrus')
    k(CY(.016, .03, (0, 0, .172), seg=12), 'paint_w', bev=(.003, 1))
    k(CY(.037, .065, (0, 0, .065), seg=16), 'lab_label')
    k(move(text_bm('CITRUS', height=.014, width=.055, font='impact'), (0, -.0375, .08)), 'lab_citrus')
    k(move(text_bm('KICK · FLAVOR', height=.006, width=.05, font='din'), (0, -.0375, .062)), 'lab_ink')
    for i in range(3): k(move(CY(.004, .001, (0, 0, 0), 'Y', seg=8), (-.018 + i * .018, -.0375, .045)), 'lab_zone_g')
    return (.08, .08, .2)

@good('lab_filler', 'i:filler', 'Füllstoff Chalk')
def g_filler(k):
    W, D, H = .16, .11, .07
    rings = []
    for i in range(7):
        t = i / 6; z = H * (.5 - .5 * math.cos(PI * t)); s_ = .8 + .2 * math.sin(PI * t)
        rings.append([Vector((p.x * s_, p.y * s_, z)) for p in rrect(2 * W, 2 * D, 0, .04, 3)])
    k(loft(rings, True, True), 'lab_chalk')
    for y in frange(-D * .6, D * .6, .025): k(B(.01, .004, .004, W - .008, y, H * .3 + .012), 'lab_ink')
    k(B(.03, 2 * D * .75, .014, W - .008, 0, H * .3), 'lab_chalk', bev=(.005, 1))
    k(plate([(-.1, -.055), (.1, -.055), (.1, .055), (-.1, .055)], (-.02, 0, H + .001), (1, 0, 0), (0, 1, 0), (0, 0, 1), 0), 'lab_steel_d')
    t = text_bm('CHALK', height=.03, width=.16, font='impact'); R(t, -PI / 2, 'X'); k(move(t, (-.02, .012, H + .002)), 'paint_w')
    t = text_bm('FILLER · 10 KG', height=.011, width=.16, font='din'); R(t, -PI / 2, 'X'); k(move(t, (-.02, -.03, H + .002)), 'lab_chalk')
    return (2 * W, 2 * D, H)

@good('lab_b_wax', 'b:wax', 'Amber Wax (Platten)')
def g_b_wax(k):
    W, D = .14, .1; rnd = random.Random(12)
    k(plate([(-W, -D), (W, -D), (W, D), (-W, D)], (0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), .002), 'lab_parch')
    k(plate([(W - .05, D), (W, D), (W, D - .05)], (0, 0, .002), (1, 0, 0), (0, 1, 0), (0, 0, 1), .001), 'lab_parch')   # Eselsohr
    k(tube([(-W, -D + .004 + i * .02, .004 + .006 * math.sin(i * .9) ** 2) for i in range(11)], .004, 5), 'lab_parch')  # eingerollte Kante
    def shard(x, y, w, h, th, m, seed):
        r_ = random.Random(seed); n = 9
        pts = [(math.cos(a) * w * (1 + r_.uniform(-.3, .15)), math.sin(a) * h * (1 + r_.uniform(-.3, .15))) for a in [j * 2 * PI / n + r_.uniform(-.2, .2) for j in range(n)]]
        b = plate(pts, (x, y, .003), (1, 0, 0), (0, 1, 0), (0, 0, 1), th)
        for v in b.verts:                                                                    # Bruchkanten: Oberseite schief und uneben
            if v.co.z > .0035: v.co.z += (v.co.x - x) * r_.uniform(-.06, .06) + r_.uniform(-.0015, .0015)
        k(b, m, bev=(.0012, 1))
    for i, (x, y, w, h) in enumerate(((-.05, .01, .06, .055), (.06, -.02, .05, .045), (.02, .055, .035, .025), (-.085, -.06, .03, .025), (.09, .055, .025, .02), (-.01, -.065, .022, .016))):
        shard(x, y, w, h, .009 - i * .001, 'lab_wax' if i % 3 else 'lab_wax_d', 20 + i)
    for i in range(14):                                                                      # Krümel
        x, y = rnd.uniform(-.12, .12), rnd.uniform(-.085, .085); c_ = B(rnd.uniform(.004, .009), rnd.uniform(.003, .007), rnd.uniform(.002, .004), x, y, .002)
        R(c_, rnd.uniform(0, PI), 'Z', (x, y, 0)); jitter(c_, .0008, seed=i); k(c_, 'lab_wax' if i % 2 else 'lab_wax_d')
    bl = BX(.035, .095, -.09, -.068, .002, .0028); R(bl, .25, 'Z', (.065, -.079, 0)); k(bl, 'gun_steel')   # Rasierklinge
    k(BX(.052, .078, -.0805, -.0775, .0028, .003), 'lab_steel_d') if False else None
    k(rod((-.13, .07, .006), (-.04, .095, .006), .0025, 6), 'lab_steel_d'); k(CY(.004, .012, (-.04, .095, .006), 'X', seg=6), 'lab_wax')   # Dab-Werkzeug mit Rest
    return (2 * W, 2 * D, .02)

@good('lab_b_caps', 'b:caps', 'Violet Cap (Ernte)')
def g_b_caps(k):
    W, D, H = .13, .09, .04
    t = BX(-W, W, -D, D, 0, H); recess(t, (0, 0, 1), .008, .032); k(t, 'lab_blue', bev=(.004, 1))
    rnd = random.Random(3)
    for (x, y) in ((-.08, -.035), (-.02, .03), (.05, -.03), (.085, .04), (-.075, .045), (.015, -.045), (.03, .04)):
        mush(k, (x, y, .009), rnd.uniform(.04, .07), rnd.uniform(.022, .032), (rnd.uniform(-.012, .012), rnd.uniform(-.012, .012)), rnd, seg=8)
    return (2 * W, 2 * D, .12)

@good('lab_b_drops', 'b:drops', 'Neon Drops (Flasche)')
def g_b_drops(k):
    rr = .055
    k(loft([ring_pts(rr - .004, 0, 16), ring_pts(rr, .006, 16), ring_pts(rr, .16, 16), ring_pts(.026, .2, 16), ring_pts(.02, .23, 16), ring_pts(.024, .236, 16)], True, False), 'glass')
    k(loft([ring_pts(rr * .9, .004, 16), ring_pts(rr * .9, .13, 16)], True, True), 'lab_neon')
    k(CY(.02, .03, (0, 0, .245), seg=10, r2=.023), 'cardboard_d')
    k(CY(rr + .0015, .045, (0, 0, .075), seg=16), 'lab_label')
    k(move(text_bm('NEON', height=.018, width=.07, font='impact'), (0, -rr - .002, .082)), 'lab_ink')
    k(move(text_bm('BATCH · 1L', height=.007, width=.06, font='din'), (0, -rr - .002, .064)), 'lab_ink')
    return (2 * rr, 2 * rr, .26)

def pack_wax(k, prime):
    W, D, H = .08, .05, .024
    film(pillow(W, D, H, .006, r=.008))
    rnd = random.Random(41 + prime)
    for i, (x, w) in enumerate(((-.02, .045), (.035, .03))):
        pts = [(math.cos(a) * w * (1 + rnd.uniform(-.22, .15)), math.sin(a) * .03 * (1 + rnd.uniform(-.22, .15))) for a in [j * 2 * PI / 8 for j in range(8)]]
        k(plate(pts, (x, 0, .005 + i * .002), (1, 0, 0), (0, 1, 0), (0, 0, 1), .008), 'lab_wax' if i == 0 else 'lab_wax_d')
    k(BX(W - .022, W - .016, -D + .01, D - .01, H - .006, H - .0035), 'lab_wax_d')                       # Zipper
    label_top(k, -.03, .024, .06, .03, H - .0008, 'AMBER WAX', 'PRIME' if prime else 'STANDARD', prime)
    return (2 * W, 2 * D, H)

def pack_caps(k, prime):
    W, D, H = .08, .05, .045
    film(pillow(W - .012, D, H, .012, x0=-W + .012, x1=W - .012))
    for sx in (-1, 1):
        film(BX(sx * (W - .013), sx * W, -D + .006, D - .006, H * .46, H * .54))
        for j in range(4): k(BX(sx * (W - .011 + j * .0028) - .0006, sx * (W - .011 + j * .0028) + .0006, -D + .008, D - .008, H * .455, H * .545), 'lab_bag')
    k(BX(W - .03, W - .024, -D + .012, D - .012, H - .006, H - .0035), 'lab_cap_v')
    rnd = random.Random(53 + prime)
    for i in range(22):                                              # getrocknete Hut-Stücke und Stiele
        c = Vector((rnd.uniform(-W + .03, W - .03), rnd.uniform(-D + .016, D - .016), rnd.uniform(.01, H - .016)))
        if i % 3:
            rr = rnd.uniform(.01, .016); b = dome(rr, seg=8, rings=3, h=rr * .55); R(b, rnd.uniform(-1.2, 1.2), 'X'); R(b, rnd.uniform(0, 6.3), 'Z')
            k(move(b, c), 'lab_cap_v' if i % 2 else 'lab_cap_v2')
        else:
            b = CY(.0035, rnd.uniform(.015, .025), (0, 0, 0), 'X', seg=6); R(b, rnd.uniform(0, 6.3), 'Z'); k(move(b, c), 'lab_stem_w')
    label_top(k, -.012, 0, .072, .042, H - .0008, 'VIOLET CAP', 'PRIME' if prime else 'STANDARD', prime)
    return (2 * W, 2 * D, H)

def pack_drops(k, prime):
    W, D = .08, .05
    card = 'gold' if prime else 'lab_neon2'
    k(BX(-W, W, -D, D, 0, .003), card, bev=(.001, 1))
    k(plate([(math.cos(a) * .0045, math.sin(a) * .012) for a in [i * 2 * PI / 12 for i in range(12)]], (W - .01, 0, .0032), (1, 0, 0), (0, 1, 0), (0, 0, 1), 0), 'lab_ink')
    film(BX(-W + .008, .028, -D + .008, D - .008, .003, .03), bev=(.006, 2))
    for y in (-.026, 0, .026):
        k(CY(.0105, .05, (-.03, y, .0145), 'X', seg=10), 'lab_neon'); k(CY(.009, .012, (.001, y, .0145), 'X', seg=10), 'paint_w')
        k(CY(.0045, .016, (.015, y, .0145), 'X', seg=8, r2=.002), 'paint_w')
    label_top(k, .055, 0, .085, .038, .0034, 'NEON DROPS', 'PRIME' if prime else '3 × 10 ML', prime, rot=PI / 2)
    return (2 * W, 2 * D, .032)

for _gid, _fn in (('lab_d_haze', pack_haze), ('lab_d_ice', pack_ice), ('lab_d_pills', pack_pills), ('lab_d_wax', pack_wax), ('lab_d_caps', pack_caps), ('lab_d_drops', pack_drops)):
    _n = {'lab_d_haze': 'Green Haze', 'lab_d_ice': 'Blue Ice', 'lab_d_pills': 'Pink Panther', 'lab_d_wax': 'Amber Wax', 'lab_d_caps': 'Violet Cap', 'lab_d_drops': 'Neon Drops'}[_gid]
    for _p in (False, True):
        GOODS[_gid + ('_p' if _p else '')] = ('d:' + _gid[6:] + ('_p' if _p else ''), _n + (' Prime' if _p else ''), (lambda f, p: (lambda k: f(k, p)))(_fn, _p))

def build_goods():
    roots = []
    order = ['lab_seeds', 'lab_fert', 'lab_reag_a', 'lab_reag_b', 'lab_cat', 'lab_base', 'lab_dye', 'lab_bags', 'lab_b_haze', 'lab_b_ice',
             'lab_b_pills', 'lab_d_haze', 'lab_d_haze_p', 'lab_d_ice', 'lab_d_ice_p', 'lab_d_pills', 'lab_d_pills_p',
             'lab_solv', 'lab_spores', 'lab_substr', 'lab_syrup', 'lab_flav', 'lab_filler', 'lab_b_wax', 'lab_b_caps', 'lab_b_drops',
             'lab_d_wax', 'lab_d_wax_p', 'lab_d_caps', 'lab_d_caps_p', 'lab_d_drops', 'lab_d_drops_p']
    for gid in order:
        key, name, fn = GOODS[gid]
        r = root(gid, kind='labgood', id=key, title=name, prime=1 if gid.endswith('_p') else 0); k = Kit(gid)
        FILM.clear(); size = fn(k)
        o = k.done(gid + '.body', r); objs = [o]
        if FILM:                                                    # Klarsichtfolie als eigenes Objekt (AO ohne Folie)
            kf = Kit(gid + 'f')
            for bm, bev in FILM: kf(bm, 'lab_film', bev=bev)
            objs.append(kf.done(gid + '.film', r)); FILM.clear()
        bb = [o_.matrix_world @ Vector(c) for o_ in objs for c in o_.bound_box]; lo = [min(p[i] for p in bb) for i in range(3)]; hi = [max(p[i] for p in bb) for i in range(3)]
        colx(r, lo[0], hi[0], lo[1], hi[1], max(0, lo[2]), hi[2])
        roots.append(r)
    return roots

# ================================================================ Prüfen, AO, Export, Vorschau
def check(roots, req, budget):
    bad = [b for b in check_cols(roots) if '.plant_' not in b.split(':')[0] or '.stage_' in b.split(':')[0]]
    for r in roots:
        import re; names = {re.sub(r'\.\d\d\d$', '', o.name) for o in _desc(r)}
        bad += [f'{r.name}: fehlt {n}' for n in req.get(r.name, []) if n not in names]
        if not any(o.get('col') for o in _desc(r)): bad.append(f'{r.name}: keine col')
        ms = [o for o in _desc(r) if o.type == 'MESH' and not o.get('col')]
        lo = min((o.matrix_world @ Vector(c)).z for o in ms for c in o.bound_box)
        if lo < -.002: bad.append(f'{r.name}: ragt unter z = 0 ({lo:.3f})')
    tot = sum(mesh_tris([o for r in roots for o in _desc(r)]) for _ in [0])
    if tot > budget: bad.append(f'{tot} Dreiecke > Budget {budget}')
    print('CHECK', 'OK' if not bad else 'FEHLER', f'({tot} Dreiecke)'); [print('  ', b) for b in bad]
    return bad

def finish(roots, dist):
    for r in roots:
        ms = [o for o in _desc(r) if o.type == 'MESH' and not o.get('col')]
        for i, o in enumerate(ms):
            if o.name.endswith('.film'): white_ao(o); continue       # Folie: keine AO/Abnutzung, verdunkelt sonst den Inhalt
            ao(o, keep=[m for m in ms if not m.name.endswith('.film')], dist=dist(r), strength=.55, samples=16)
            wear(o, bottom=.3 if dist(r) > .1 else .03, seed=i + 3, amount=.15)

def hide_all(roots, keep=None):
    for r in roots:
        for o in _desc(r): o.hide_render = True if keep is None or r not in keep else bool(o.get('col'))

if True:
    clear_scene()
    for m in list(bpy.data.materials): bpy.data.materials.remove(m)
    allbad = []
    if ONLY in (None, 'kit'):
        kit = [build_growbox(), build_dryrack(), build_reactor(), build_press(), build_packtable(), build_stash(),
               build_extractor(), build_shroom(), build_mixer(), build_sprinkler(), build_vacuum(), build_analyzer(), build_climate(), build_labswitch()]
        bpy.context.view_layer.update()
        REQ = {'p_growbox': ['m_harvest'] + [f'p_growbox.plant_{i}' for i in range(4)] + [f'p_growbox.plant_{i}.stage_{s}' for i in range(4) for s in range(4)],
               'p_dryrack': ['m_in', 'm_out'], 'p_reactor': ['m_in', 'm_out', 'm_gauge', 'p_reactor.lid', 'p_reactor.gauge_needle', 'p_reactor.valve'],
               'p_press': ['m_in', 'm_out', 'p_press.ram', 'p_press.lever'], 'p_packtable': ['m_in', 'm_out', 'm_scale'], 'p_stash': ['m_inside', 'p_stash.hatch'],
               'p_extractor': ['m_in', 'm_out', 'm_steam', 'm_gauge', 'p_extractor.gauge_needle'], 'p_mixer': ['m_in', 'm_out', 'p_mixer.paddle'],
               'p_shroom': ['m_in', 'm_out', 'm_harvest'] + [f'p_shroom.plant_{i}' for i in range(6)] + [f'p_shroom.plant_{i}.stage_{s}' for i in range(6) for s in range(4)],
               'p_labswitch': ['m_lever', 'm_front', 'p_labswitch.lever', 'p_labswitch.lamp_r', 'p_labswitch.lamp_g']}
        stat(kit); allbad += check(kit, REQ, 100000)   # + p_labswitch (≈ 4 100)
        finish(kit, lambda r: .3)
        export_lib(kit, 'labkit')
    if ONLY in (None, 'goods'):
        if ONLY is None: clear_scene()
        goods = build_goods(); bpy.context.view_layer.update()
        stat(goods); allbad += check(goods, {}, 45000)
        finish(goods, lambda r: .04)
        export_lib(goods, 'labgoods')
    if not NOPREV:
        prev_ao_materials()
        if ONLY in (None, 'kit'):
            if ONLY is None:          # Kit neu laden (Szene wurde für die Waren geleert)
                kit = [o for o in import_glb(os.path.join(ASSETS, 'labkit.glb'), 'L_') if o.get('_orig', '').startswith('p_') and o.parent is None]
                prev_ao_materials()
            byname = {r.get('_orig', r.name): r for r in kit}
            def show(nm, eye, tgt, file, lens=35, setup=None):
                hide_all(kit, [byname[nm]])
                for r in kit: r.location = (0, 0, 0)
                if setup: setup()
                preview(file, eye, tgt, lens=lens, res=(1100, 800))
            def stage_vis(s):
                def f():
                    for o in _desc(byname['p_growbox']):
                        nm_ = o.get('_orig', o.name)
                        if '.stage_' in nm_: o.hide_render = not nm_.endswith(f'stage_{s}')
                return f
            show('p_growbox', (1.6, -3.4, 1.7), (0, 0, .95), 'lab-growbox', 32, stage_vis(3))
            show('p_growbox', (.6, -2.2, 1.25), (0, 0, .6), 'lab-growbox-2', 30, stage_vis(2))
            # alle 4 Stufen nebeneinander (je ein Topf)
            hide_all(kit, []); pg = byname['p_growbox']
            for o in _desc(pg): o.hide_render = True
            plants = [o for o in _desc(pg) if o.get('_orig', o.name).endswith('.plant_0') or o.get('_orig', o.name).endswith('.plant_1')]
            for o in _desc(pg):
                nm_ = o.get('_orig', o.name)
                if '.stage_' in nm_ and ('plant_0' in nm_ or 'plant_1' in nm_): o.hide_render = False
            for o in _desc(pg):
                nm_ = o.get('_orig', o.name)
                if nm_.endswith('plant_0'): o.location = (-.6, 0, 0)
                if nm_.endswith('plant_1'): o.location = (.6, 0, 0)
            # zweite Zeile durch Verschieben einzelner Stufen
            for o in _desc(pg):
                nm_ = o.get('_orig', o.name)
                if '.stage_' in nm_:
                    s = int(nm_[-1]); o.location = ((s - 1.5) * .55 - (o.parent.location.x), 0 - o.parent.location.y, 0)
                    o.hide_render = not ('plant_0' in nm_)
            preview('lab-plants', (0, -2.6, .9), (0, 0, .35), lens=35, res=(1100, 700))
            for o in _desc(pg):
                nm_ = o.get('_orig', o.name)
                if '.stage_' in nm_: o.location = (0, 0, 0)
            byname['p_growbox'].hide_render = True
            show('p_dryrack', (1.6, -3.0, 1.9), (0, 0, 1.0), 'lab-dryrack', 32)
            show('p_reactor', (1.5, -2.6, 1.9), (0, 0, 1.0), 'lab-reactor', 32)
            def open_lid():
                for o in _desc(byname['p_reactor']):
                    if o.get('_orig', o.name) == 'p_reactor.lid': o.rotation_euler = (-1.2, 0, 0)
                    if o.get('_orig', o.name) == 'p_reactor.gauge_needle': o.rotation_euler = (0, -2.36 + 4.72 * .68, 0)
            show('p_reactor', (-.8, -1.8, 1.9), (0, -.1, 1.1), 'lab-reactor-2', 30, open_lid)
            show('p_press', (1.6, -2.5, 1.9), (0, 0, 1.05), 'lab-press', 32)
            show('p_packtable', (1.0, -2.4, 1.8), (0, 0, .95), 'lab-packtable', 32)
            def open_hatch():
                for o in _desc(byname['p_stash']):
                    if o.get('_orig', o.name) == 'p_stash.hatch': o.rotation_euler = (-1.4, 0, 0)
            show('p_stash', (1.3, -1.7, 1.3), (0, 0, .1), 'lab-stash', 32, open_hatch)
            def stage_sh(st_):
                def f():
                    for o in _desc(byname['p_shroom']):
                        nm_ = o.get('_orig', o.name)
                        if '.stage_' in nm_: o.hide_render = not nm_.endswith(f'stage_{st_}')
                return f
            show('p_extractor', (1.5, -2.7, 2.0), (0, 0, 1.15), 'lab-extractor', 32)
            show('p_extractor', (-.5, -1.3, 1.75), (-.1, .1, 1.5), 'lab-extractor-2', 30)
            show('p_shroom', (1.4, -3.2, 1.6), (0, 0, 1.0), 'lab-shroom', 32, stage_sh(3))
            show('p_shroom', (.3, -1.6, 1.2), (0, 0, 1.0), 'lab-shroom-2', 30, stage_sh(2))
            show('p_mixer', (1.3, -2.4, 1.85), (0, 0, 1.05), 'lab-mixer', 32)
            hide_all(kit, [byname[n] for n in ('p_sprinkler', 'p_vacuum', 'p_analyzer', 'p_climate')])
            for n, xx in (('p_sprinkler', -1.5), ('p_vacuum', -.6), ('p_analyzer', .35), ('p_climate', 1.35)): byname[n].location = (xx, 0, 1.4 if n == 'p_climate' else 0)
            preview('lab-helpers', (0, -3.6, 1.6), (0, 0, .8), lens=32, res=(1400, 800))
            for n in ('p_sprinkler', 'p_vacuum', 'p_analyzer', 'p_climate'): byname[n].location = (0, 0, 0)
            show('p_labswitch', (.32, -.75, .42), (0, -.05, .22), 'lab-switch', 40)
            hide_all(kit, [])
        if ONLY in (None, 'goods'):
            if ONLY is None: pass
            goods_r = [o for o in bpy.data.objects if o.name.startswith('lab_') and o.parent is None and o.type == 'EMPTY']
            ROWS = [['lab_fert', 'lab_reag_a', 'lab_reag_b', 'lab_dye', 'lab_cat'], ['lab_seeds', 'lab_bags', 'lab_base', 'lab_b_haze'],
                    ['lab_b_ice', 'lab_b_pills', 'lab_d_haze', 'lab_d_haze_p', 'lab_d_ice', 'lab_d_ice_p', 'lab_d_pills', 'lab_d_pills_p'],
                    ['lab_solv', 'lab_syrup', 'lab_spores', 'lab_substr', 'lab_flav', 'lab_filler'],
                    ['lab_b_wax', 'lab_b_caps', 'lab_b_drops', 'lab_d_wax', 'lab_d_wax_p', 'lab_d_caps', 'lab_d_caps_p', 'lab_d_drops', 'lab_d_drops_p']]
            byg = {r.get('_orig', r.name): r for r in goods_r}
            for j, row in enumerate(ROWS):
                xs = []; x = 0
                for g_ in row:
                    ms = [o for o in _desc(byg[g_]) if o.type == 'MESH' and not o.get('col')]
                    w = max(max((o.matrix_world @ Vector(c)).x for o in ms for c in o.bound_box) - min((o.matrix_world @ Vector(c)).x for o in ms for c in o.bound_box), .05)
                    xs.append(x + w / 2); x += w + .06
                for g_, xx in zip(row, xs): byg[g_].location = (xx - x / 2, .95 - j * .42, 0)
            for r in goods_r:
                for o in _desc(r): o.hide_render = bool(o.get('col'))
            preview('lab-goods', (0, -2.0, 1.9), (0, .05, .05), lens=34, res=(1300, 1000))
            preview('lab-goods-new', (.1, -1.25, .75), (.0, -.6, .0), lens=40, res=(1300, 800))
            preview('lab-goods-2', (.15, -.75, .28), (.15, -.3, .0), lens=42, res=(1300, 800))
    print('DONE', 'CHECK OK' if not allbad else 'CHECK FEHLER')
