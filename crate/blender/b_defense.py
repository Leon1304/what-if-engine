# Crate & Caliber – defense.glb: Verteidigung gegen Einbrecher (js/defense.js, js/burglars.js, js/blood.js), Leon 02.12.2026.
#   /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python crate/blender/b_defense.py [-- --nopreview]
#   danach (aus crate/): node tools/compress.mjs assets/defense.glb
# Achsen Blender: x rechts, y hinten, z oben (glTF: Blender −y = vorn). Ursprung jeder Wurzel = Mitte Unterseite (Ausnahme belt_rig: Gürtelmitte).
#
# Wurzeln (alle in voller Detailstufe):
#   mag_p9 · mag_p45 · mag_s9 · mag_s45 · mag_r556 · mag_r762 · mag_d762 · mag_x50 · mag_sg12 · mag_b556
#       Magazine stehend (x = Tiefe vorn/hinten, Patronen zeigen nach +x, y = Dicke): Körper (Stahl/Polymer, Banane gebogen), Bodenplatte mit
#       Farbcode, Zuführlippen, oberste Patrone (Hülse + Geschoss), Kontrolllöcher bzw. Griffrippen, Rückensteg; b556 = Gurtkasten mit Gurt.
#   vest_light · vest_medium · vest_heavy
#       Westen GETRAGEN gebaut (aufrecht, Brust −y, Hals oben, innen hohl): Front-/Rückenteil, Schulterträger, Kummerbund; light = weiche
#       Unterziehweste mit Klettgurten; medium = Plattenträger mit MOLLE-Reihen, Dreifach-Magazintasche, Admin-Tasche, Klettfeld, Ziehgriff;
#       heavy = zusätzlich Seitenplatten, Kragen, Unterleibsschutz, Schulterpolster.   col: 1 Quader
#   clean_mop      Mopp liegend (Stiel längs x, Kopf bei +x): Stiel mit Griffhülle + Aufhängeöse, Klemme mit Flügelschraube, Fransen.   col: Stiel + Kopf
#   clean_bucket   Putzeimer (gelb, oben offen, innen hohl), Bügel mit Griff, Ausguss, Füllstriche, Siebeinsatz; Marke m_water (Wasserspiegel leer, h = Füllhöhe)
#   p_dumpster     Müllcontainer 1100 l (Front −y schräg): Körper mit Rippen, Gabeltaschen, Zapfen, 4 Lenkrollen, Aufkleber, Graffiti, Rost;
#                  Teile lid_l / lid_r (Ursprung = Scharnier hinten oben, Achse x, Prop open = Öffnungswinkel), Marke m_drop. col: Körper
#   p_sink         Ausgussbecken der Putzecke: Edelstahlbecken auf Beinen, Ablage, Fliesenspiegel, Wandarmatur, Siphon, Seifenspender,
#                  Papierrolle, Hakenleiste mit Lappen, Bodenablauf; Marken m_tap, m_bucket (Eimer), m_mop (Mopp aufrecht an der Wand).   col: Becken+Gestell, Fliesenspiegel
#   belt_rig       Einsatzgürtel um die Hüfte (Vorderseite +y = Blickrichtung des Spielers!): Gurt, Kobra-Schnalle, 4 Magazintaschen,
#                  Holster rechts; Marken m_pouch_0..3 (Taschenboden), m_holster (Griffpunkt der Pistole: Mündung nach unten, Griff nach hinten)
import os
_WC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'b_woodcrate.py')
_SRC = open(_WC).read(); _CUT = '# ================================================================ Holz-Bauteile'
assert _CUT in _SRC, 'b_woodcrate.py: Abschnitt „Holz-Bauteile“ fehlt'
exec(compile(_SRC[:_SRC.index(_CUT)], _WC, 'exec'))   # core.py + cb, rot, orient, text, nail, rivet, B, col, bake_asset

PAL.update({
    # Magazine
    'mag_steel':   ('#2b2d31', .42, .75),     # brünierter Stahl
    'mag_poly':    ('#1e2023', .7, 0),        # Polymer schwarz
    'mag_tan':     ('#9c8358', .72, 0),       # Polymer sand (FDE)
    'mag_hole':    ('#0b0c0d', .85, 0),
    'mag_copper':  ('#b8673c', .32, .9),      # Geschoss (Kupfermantel)
    'mag_shell':   ('#a8282a', .55, 0),       # Schrotpatrone rot
    'mag_blue':    ('#2d5fa8', .6, 0),        # Farbcode Bodenplatte
    'mag_green':   ('#3f8a4a', .6, 0),
    'mag_white':   ('#e6e3da', .7, 0),
    # Westen
    'vst_soft':    ('#2f3540', .9, 0),        # Unterziehweste (Stoff)
    'vst_soft_d':  ('#22272f', .9, 0),
    'vst_coy':     ('#8b7452', .88, 0),       # Coyote
    'vst_coy_d':   ('#6c5a3e', .88, 0),
    'vst_rg':      ('#414b37', .88, 0),       # Ranger Green
    'vst_rg_d':    ('#323a2a', .88, 0),
    'vst_web_k':   ('#17181a', .8, 0),        # Gurtband schwarz
    'vst_loop':    ('#5d5f5a', .95, 0),       # Klettfläche
    'vst_label':   ('#e9e6dc', .8, 0),
    'vst_red':     ('#9e2a25', .7, 0),
    'vst_buckle':  ('#141516', .5, 0),        # Kunststoffschnalle
    # Putzzeug
    'cln_y':       ('#f0c419', .45, 0),       # Eimer gelb
    'cln_y_d':     ('#c99c0e', .5, 0),
    'cln_blue':    ('#2f6db5', .45, 0),
    'cln_handle':  ('#3b6fb0', .35, .2),      # Stiel lackiert
    'cln_strand':  ('#d9d4c4', .95, 0),       # Mopp-Fransen
    'cln_strand_d':('#b5ad97', .95, 0),
    'cln_metal':   ('#b9bdc2', .3, .85),
    'cln_inner':   ('#d8ad16', .5, 0),
    # Container
    'dmp_green':   ('#2f5a3a', .55, .25),     # pulverbeschichteter Stahl
    'dmp_green_d': ('#244630', .6, .25),
    'dmp_lid':     ('#1f3326', .5, 0),        # Kunststoffdeckel
    'dmp_rust':    ('#7a3d1e', .9, 0),
    'dmp_trash':   ('#141516', .6, 0),        # Müllsäcke
    'dmp_trash_b': ('#2c3a52', .6, 0),
    'dmp_sticker': ('#efece2', .7, 0),
    'dmp_pink':    ('#d6418a', .6, 0),        # Graffiti
    'dmp_cyan':    ('#33b5c9', .6, 0),
    # Waschbecken
    'snk_steel':   ('#c4c8cc', .22, .9),
    'snk_steel_d': ('#8e9399', .3, .85),
    'snk_tile':    ('#e8ebe8', .2, 0),
    'snk_grout':   ('#9aa09c', .9, 0),
    'snk_paper':   ('#f1efe8', .9, 0),
    'snk_rag':     ('#5c7fa8', .95, 0),
    'snk_soap':    ('#57b38a', .3, 0),
})

ROOTS = []
D = math.pi

def strap(b, pts, w, t, mat, bev=(.002, 1)):
    """Band (Breite w quer in x, Dicke t) entlang Punktfolge pts in der y-z-Ebene bei festem x."""
    for p0, p1 in zip(pts, pts[1:]):
        p0, p1 = Vector(p0), Vector(p1); d = p1 - p0; L = d.length
        bm = cb(w, L + t * .6, t); rot(bm, rx=math.atan2(d.z, d.y)); b(move(bm, tuple((p0 + p1) / 2)), mat, bev)

def ring_band(b, rx, ry, z, h, t, mat, a0=0, a1=2 * D, n=24, bev=(.002, 1)):
    """Band um eine Ellipse (Halbachsen rx, ry) in Höhe z (Mitte), Höhe h, Dicke t, Bogen a0..a1 (Winkel ab +x, gegen den Uhrzeigersinn)."""
    for i in range(n):
        u0, u1 = a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n
        p0 = Vector((rx * math.cos(u0), ry * math.sin(u0), z)); p1 = Vector((rx * math.cos(u1), ry * math.sin(u1), z))
        d = p1 - p0; bm = cb(d.length + .002, t, h); rot(bm, rz=math.atan2(d.y, d.x)); b(move(bm, tuple((p0 + p1) / 2)), mat, bev)

def hollow(rb_, rt, h, wall, floor, seg=24, z0=0.0):
    """Offener Becher (Eimer): Außenwand rb_→rt, innen um wall kleiner, Boden floor dick, oben Rand."""
    bm = bmesh.new(); ob, ot, ib, it = [], [], [], []
    for k in range(seg):
        a = 2 * D * k / seg; c, s = math.cos(a), math.sin(a)
        ob.append(bm.verts.new((rb_ * c, rb_ * s, z0))); ot.append(bm.verts.new((rt * c, rt * s, z0 + h)))
        ib.append(bm.verts.new(((rb_ - wall) * c, (rb_ - wall) * s, z0 + floor))); it.append(bm.verts.new(((rt - wall) * c, (rt - wall) * s, z0 + h)))
    for k in range(seg):
        j = (k + 1) % seg
        bm.faces.new((ob[k], ob[j], ot[j], ot[k]))          # außen
        bm.faces.new((it[k], it[j], ib[j], ib[k]))          # innen
        bm.faces.new((ot[k], ot[j], it[j], it[k]))          # Rand
    bm.faces.new(list(reversed(ob))); bm.faces.new(ib)      # Boden unten / innen
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces:   # Innenflächen zeigen nach innen (recalc kann bei offenen Körpern irren)
        c = f.calc_center_median()
        if f.verts[0] in ib or all(v in it or v in ib for v in f.verts):
            pass
    return bm

# ================================================================ Magazine
MAGS = {   # L (Tiefe x), H, D (Dicke y), Bogen (rad), Körper, Bodenplatte, Farbcode, Art
    'p9':   (.034, .135, .024, 0,   'mag_steel', 'mag_poly',  'gun_orange', 'steel'),
    'p45':  (.035, .13,  .023, 0,   'mag_steel', 'mag_poly',  'mag_blue',   'steel'),
    's9':   (.036, .23,  .025, 0,   'mag_steel', 'mag_steel', 'mag_green',  'steel'),
    's45':  (.04,  .22,  .027, 0,   'mag_steel', 'mag_poly',  'gun_red',    'steel'),
    'r556': (.068, .19,  .026, .12, 'mag_poly',  'mag_poly',  'mag_white',  'poly'),
    'r762': (.082, .2,   .03,  .38, 'mag_steel', 'mag_steel', 'gun_orange', 'banana'),
    'd762': (.06,  .11,  .03,  0,   'mag_tan',   'mag_tan',   'gun_red',    'poly'),
    'x50':  (.08,  .12,  .036, 0,   'mag_steel', 'mag_steel', 'mag_white',  'steel'),
    'sg12': (.075, .17,  .04,  .08, 'mag_poly',  'mag_poly',  'gun_red',    'shell'),
}

def mag(fam):
    L, Hh, Dd, curve, body, base, code, kind = MAGS[fam]
    r = root('mag_' + fam, kind='mag', fam=fam); b = B(); n = 10 if curve else 1
    z0, z1 = .012, Hh - .012
    K_ = curve * .5 * (z1 - z0)
    def at(z):   # Mittellinie: oben (Waffe) bei x = 0, Banane biegt sich nach unten nach vorn (+x = Patronenrichtung); θ = Neigung (rot ry)
        u = (z - z0) / (z1 - z0); return Vector((K_ * (1 - u) ** 2, 0, z)), math.atan(-curve * (1 - u))
    # Körper als ein gebogener Strang (Loft über n+1 Querschnitte)
    bm = bmesh.new(); rings = []
    for i in range(n + 1):
        z = z0 - .002 + (z1 - z0 + .004) * i / n; p, a = at(min(max(z, z0), z1)); p.z = z
        nx = Vector((math.cos(a), 0, -math.sin(a)))   # Querrichtung (Tiefe) senkrecht zur Mittellinie
        rings.append([bm.verts.new(p + nx * sx * L / 2 + Vector((0, sy * Dd / 2, 0))) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    for i in range(n):
        A_, B_ = rings[i], rings[i + 1]
        for k in range(4): bm.faces.new((A_[k], A_[(k + 1) % 4], B_[(k + 1) % 4], B_[k]))
    bm.faces.new(list(reversed(rings[0]))); bm.faces.new(rings[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    b(bm, body, (.0025, 2))
    for i in range(n):
        za, zb = z0 + (z1 - z0) * i / n, z0 + (z1 - z0) * (i + 1) / n; p, a = at((za + zb) / 2)
        if kind == 'banana':   # Sicken quer (Stahlblech)
            for sy in (-1, 1): bm = cb(L * .7, .0016, (zb - za) * .5); rot(bm, ry=a); b(move(bm, tuple(p + Vector((0, sy * (Dd / 2 + .0006), 0)))), 'mag_steel', (.0006, 1))
    if kind == 'poly':   # Griffrippen unten
        for k in range(5):
            zz = z0 + .02 + k * .009; p, a = at(zz)
            for sy in (-1, 1): bm = cb(L * .82, .0018, .0035); rot(bm, ry=a); b(move(bm, tuple(p + Vector((0, sy * (Dd / 2 + .0007), 0)))), body, (.0007, 1))
    # Rückensteg + Vorderkante
    for zz in [z0 + (z1 - z0) * k / 8 for k in range(8)]:
        p, a = at(zz + (z1 - z0) / 16); bm = cb(.004, Dd * .45, (z1 - z0) / 8 + .002); rot(bm, ry=a); b(move(bm, tuple(p + Vector((-L / 2 - .0012, 0, 0)))), body, (.001, 1))
    # Bodenplatte (größer, mit Lasche vorn und Farbcode)
    pb, ab = at(z0); bx = pb.x
    for part in ((cb(L + .008, Dd + .007, .012, 0, 0, .006), base, (.003, 2)), (cb(.012, Dd + .004, .006, L / 2 + .006, 0, .009), base, (.002, 1)),
                 (cb(.012, .0012, .006, -L * .2, -(Dd / 2 + .004), .006), code, None), (cb(.012, .0012, .006, -L * .2, (Dd / 2 + .004), .006), code, None)):   # Platte, Lasche, Farbstreifen
        bm_, m_, bv = part; rot(bm_, ry=ab, c=(0, 0, .006)); b(move(bm_, (bx, 0, 0)), m_, bv)
    # Kontrolllöcher (Stahl) mit Zahlen-Prägung als kleine Punkte
    if kind in ('steel', 'banana'):
        cnt = 5 if Hh > .15 else 4
        for k in range(cnt):
            zz = z0 + .02 + k * (z1 - z0 - .04) / cnt; p, a = at(zz)
            h_ = cyl(.0028, .0016, seg=8, axis='Y'); b(move(h_, (p.x - L * .28, -(Dd / 2 + .0002), zz)), 'mag_hole')
            b(cb(.004, .0008, .0016, p.x - L * .28 + .007, -(Dd / 2 + .0002), zz), 'mag_white')
    # Zuführlippen + oberste Patrone
    pt, at_ = at(z1)
    for sy in (-1, 1):
        bm = cb(L * .8, .003, .008); rot(bm, ry=-at_); b(move(bm, tuple(pt + Vector((0, sy * (Dd / 2 - .0015), .004)))), body, (.001, 1))
    if kind == 'shell':
        c = cyl(Dd * .34, L * .7, seg=10, axis='X'); rot(c, ry=at_); b(move(c, tuple(pt + Vector((-L * .35, 0, .006)))), 'mag_shell')
        c = cyl(Dd * .36, L * .14, seg=10, axis='X'); rot(c, ry=at_); b(move(c, tuple(pt + Vector((-L * .42, 0, .006)))), 'brass')
    else:
        cr = min(Dd * .28, .0065 if fam not in ('x50',) else .011)
        c = cyl(cr, L * .55, seg=10, axis='X'); rot(c, ry=at_); b(move(c, tuple(pt + Vector((-L * .38, 0, .005)))), 'brass')
        c = cyl(cr * .92, L * .28, seg=10, axis='X', r2=cr * .25); rot(c, ry=at_); b(move(c, tuple(pt + Vector((L * .17, 0, .005)))), 'mag_copper')
        if fam != 'x50':   # zweite Patrone versetzt darunter (Doppelreihe)
            c = cyl(cr, L * .5, seg=8, axis='X'); rot(c, ry=at_); b(move(c, tuple(pt + Vector((-L * .36, .0, -.004)))), 'brass')
    # Etikett / Prägung
    if kind == 'poly':
        b(text(fam.upper()[1:] if fam[0] in 'rd' else fam.upper(), .011, '-y', (at(Hh * .55)[0].x, -(Dd / 2 + .0011), Hh * .55), font=FONT_DIN, maxw=L * .7), 'mag_white')
    body_o = b.make(r.name + '.body', r)
    return r

def belt_box(r):
    """b556 – Gurtkasten 100 Schuss: Kasten mit Deckel, Riegel, Tragegurt, aus der Öffnung hängender Patronengurt."""
    b = B(); W, Dp, Hh = .16, .09, .12
    b(cb(W, Dp, Hh - .012, 0, 0, (Hh - .012) / 2), 'mag_poly', (.006, 2))
    b(cb(W + .006, Dp + .006, .014, 0, 0, Hh - .007), 'mag_poly', (.004, 2))           # Deckel
    b(cb(W * .9, .002, Hh * .5, 0, -(Dp / 2 + .001), Hh * .4), 'mag_steel', (.001, 1))   # Rippenfeld
    for k in range(4): b(cb(W * .86, .003, .006, 0, -(Dp / 2 + .002), Hh * .2 + k * .02), 'mag_poly', (.001, 1))
    b(cb(.03, .012, .03, W / 2 - .02, -(Dp / 2 + .004), Hh - .02), 'latch', (.002, 1))    # Riegel
    b(cb(.02, .008, .012, W / 2 - .02, -(Dp / 2 + .009), Hh - .02), 'gun_orange', (.002, 1))
    strap(b, [(-W / 2 + .015, 0, Hh), (-W / 2 + .03, 0, Hh + .04), (W / 2 - .03, 0, Hh + .04), (W / 2 - .015, 0, Hh)], .025, .004, 'vst_web_k')
    # Gurt: 5 Patronen mit Gliedern, aus der Öffnung oben vorn herausgeführt, nach unten hängend
    for k in range(6):
        z = Hh - .006 - k * .012; y = -(Dp / 2 + .006 + k * .004)
        c = cyl(.0028, .045, seg=8, axis='X'); b(move(c, (-W * .3, y, z)), 'brass')
        c = cyl(.0026, .012, seg=8, axis='X', r2=.0007); b(move(c, (-W * .3 + .045, y, z)), 'mag_copper')
        b(cb(.006, .006, .01, -W * .3 + .012, y + .002, z), 'mag_steel', (.001, 1))
        b(cb(.006, .006, .01, -W * .3 + .033, y + .002, z), 'mag_steel', (.001, 1))
    b(text('5.56 × 100', .016, '-y', (-W * .12, -(Dp / 2 + .0035), Hh * .78), font=FONT_DIN), 'mag_white')
    b.make(r.name + '.body', r)

# ================================================================ Westen (getragen gebaut)
VEST = {   # Farben, Plattenstärke, Ausstattung
    'light':  dict(c='vst_soft', d='vst_soft_d', w='vst_web_k', t=.022, molle=False, pouches=False, heavy=False),
    'medium': dict(c='vst_coy', d='vst_coy_d', w='vst_coy_d', t=.038, molle=True, pouches=True, heavy=False),
    'heavy':  dict(c='vst_rg', d='vst_rg_d', w='vst_rg_d', t=.05, molle=True, pouches=True, heavy=True),
}
YF, YB = -.125, .125   # Brust / Rücken (Innenseite)

def vest(k):
    S = VEST[k]; r = root('vest_' + k, kind='vest', level=k); b = B(); C, Dk, Wb, T = S['c'], S['d'], S['w'], S['t']
    rnd = random.Random({'light': 3, 'medium': 5, 'heavy': 9}[k])
    # Frontteil mit Schützenausschnitt oben, Rückenteil gerade
    fw, z0, z1 = .3, .07, .43
    front = [(-fw / 2, z0), (fw / 2, z0), (fw / 2, z1 - .06), (fw / 2 - .05, z1), (-fw / 2 + .05, z1), (-fw / 2, z1 - .06)]
    bm = prism(front, T, y=YF - T); b(bm, C, (.008, 2))
    back = [(-fw / 2 - .01, z0 - .01), (fw / 2 + .01, z0 - .01), (fw / 2 + .01, z1 - .02), (fw / 2 - .03, z1 + .015), (-fw / 2 + .03, z1 + .015), (-fw / 2 - .01, z1 - .02)]
    bm = prism(back, T, y=YB); b(bm, C, (.008, 2))
    # Kanten-Einfassung (Saum) rund um das Frontteil
    for (x0, zz0), (x1, zz1) in zip(front, front[1:] + front[:1]):
        p0, p1 = Vector((x0, YF - T - .002, zz0)), Vector((x1, YF - T - .002, zz1)); d = p1 - p0
        bm = cb(d.length + .006, .006, .01); rot(bm, ry=-math.atan2(d.z, d.x)); b(move(bm, tuple((p0 + p1) / 2)), Dk, (.002, 1))
    # Schulterträger (gepolstert) vorn oben → über die Schulter → hinten
    for sx in (-1, 1):
        x = sx * .1
        pts = [(x, YF - T * .5, z1 - .005), (x, YF + .01, z1 + .045), (x, 0, z1 + .06), (x, YB - .01, z1 + .05), (x, YB + T * .5, z1 + .005)]
        strap(b, pts, .055, .014, C, (.004, 2))
        strap(b, [(x, p[1], p[2] + .008) for p in pts[1:4]], .04, .006, Dk, (.002, 1))   # Polster obenauf
        b(cb(.05, .02, .016, x, YF - T - .006, z1 - .03), Wb, (.002, 1))                    # Schnalle Träger vorn
        b(cb(.03, .012, .02, x, YF - T - .012, z1 - .03), 'vst_buckle', (.003, 1))
    # Kummerbund: seitlich von vorn nach hinten um den Körper
    for sx in (-1, 1):
        a0, a1 = (-D / 2 + .55, D / 2 - .55) if sx > 0 else (D / 2 + .55, 3 * D / 2 - .55)
        ring_band(b, .205, .15, .16, .15, .012, C, a0, a1, n=8, bev=(.003, 1))
        ring_band(b, .213, .158, .16, .13, .004, Wb if S['molle'] else Dk, a0 + .08, a1 - .08, n=8, bev=(.0012, 1))
        if S['heavy']:   # Seitenplatte in der Tasche
            ring_band(b, .222, .166, .16, .13, .018, Dk, sx * 0 + (-.35 if sx > 0 else D - .35), (.35 if sx > 0 else D + .35), n=4, bev=(.004, 1))
        # Schnalle vorn am Kummerbund (Klett-Überlappung)
        b(cb(.06, .012, .13, sx * .165, YF - T * .3, .16), Dk, (.004, 1))
    # Gurtband-Reihen (MOLLE) bzw. Klettgurte (weich)
    if S['molle']:
        for zz in [z0 + .03 + i * .032 for i in range(6)]:
            b(cb(fw - .03, .003, .022, 0, YF - T - .0015, zz), Wb, (.0008, 1))
            for xx in [-fw / 2 + .03 + j * .038 for j in range(7)]: b(cb(.004, .004, .022, xx, YF - T - .0025, zz), 'vst_web_k')
        for zz in [z0 + .03 + i * .032 for i in range(6)]:
            b(cb(fw - .02, .003, .022, 0, YB + T + .0015, zz), Wb, (.0008, 1))
        # Ziehgriff hinten oben
        bm = torus(.03, .007, at=(0, YB + T + .01, z1 - .01), seg=10, seg2=5, axis='Y'); bmesh.ops.scale(bm, vec=(1.4, 1, .7), verts=bm.verts); b(bm, Wb)
    else:
        for zz in (.12, .2):
            for sx in (-1, 1): b(cb(.07, .006, .045, sx * .1, YF - T - .002, zz), 'vst_loop', (.002, 1))   # Klettlaschen der Seitengurte
        b(cb(.12, .004, .06, 0, YF - T - .002, z1 - .1), 'vst_label', (.002, 1))
        b(text('NIJ IIIA', .022, '-y', (0, YF - T - .0045, z1 - .09), font=FONT_DIN), 'vst_web_k')
        b(text('LOT 2611', .012, '-y', (0, YF - T - .0045, z1 - .115), font=FONT_DIN), 'vst_web_k')
    if S['pouches']:
        # Dreifach-Magazintasche unten vorn mit Gummizügen und Zuglaschen
        for j in (-1, 0, 1):
            x = j * .078
            b(cb(.07, .032, .1, x, YF - T - .018, z0 + .065), C, (.006, 2))
            b(cb(.072, .034, .012, x, YF - T - .019, z0 + .11), Dk, (.003, 1))          # Bündchen
            b(cb(.012, .006, .03, x, YF - T - .037, z0 + .125), 'vst_buckle', (.002, 1))  # Zuglasche
            b(cb(.06, .004, .006, x, YF - T - .036, z0 + .08), Wb, (.001, 1))
            # Magazin schaut heraus
            b(cb(.06, .022, .03, x, YF - T - .018, z0 + .125), 'mag_poly', (.003, 1))
        # Admin-Tasche mit Klettfeld + Patch
        b(cb(.17, .025, .07, 0, YF - T - .014, z1 - .07), C, (.005, 2))
        b(cb(.11, .004, .045, 0, YF - T - .028, z1 - .068), 'vst_loop', (.0015, 1))
        b(cb(.07, .003, .028, -.02, YF - T - .031, z1 - .066), 'vst_label', (.001, 1))
        b(text('O POS', .014, '-y', (-.02, YF - T - .0335, z1 - .066), font=FONT_DIN), 'vst_red')
        b(cb(.018, .003, .018, .04, YF - T - .031, z1 - .066), 'vst_red', (.001, 1))
        # Reißverschluss der Admin-Tasche
        b(cb(.15, .003, .003, 0, YF - T - .027, z1 - .036), 'latch')
        # Funkgerätetasche seitlich links
        b(cb(.05, .035, .09, -.2, -.06, .2), C, (.005, 2))
        b(cb(.01, .01, .05, -.2, -.06, .27), 'rubber', (.002, 1))
    if S['heavy']:
        # Kragen (Halsschutz) vorn + hinten, Unterleibsschutz, Schulterpolster
        ring_band(b, .1, .08, z1 + .035, .05, .02, C, -D / 2 - .9, -D / 2 + .9, n=6, bev=(.006, 1))
        ring_band(b, .1, .08, z1 + .04, .05, .02, C, D / 2 - .9, D / 2 + .9, n=6, bev=(.006, 1))
        groin = [(-.08, -.11), (.08, -.11), (.1, .0), (-.1, .0)]
        b(prism([(x, z0 + z) for x, z in groin], .02, y=YF - T - .002), C, (.006, 2))
        b(cb(.12, .004, .012, 0, YF - T - .02, z0 - .02), Dk, (.002, 1))
        for sx in (-1, 1):
            b(cb(.085, .11, .025, sx * .16, 0, z1 + .035), C, (.008, 2))
            b(cb(.07, .09, .004, sx * .16, 0, z1 + .049), Dk, (.002, 1))
    # Innenfutter (Abstandsgewirke) sichtbar am Halsausschnitt
    b(cb(fw - .02, .004, z1 - z0 - .02, 0, YF + .002, (z0 + z1) / 2), 'vst_web_k', (.002, 1))
    b(cb(fw - .02, .004, z1 - z0 - .02, 0, YB - .002, (z0 + z1) / 2), 'vst_web_k', (.002, 1))
    # Gebrauchsspuren: ausgefranste Stellen, Abrieb
    for _ in range(4):
        x = rnd.uniform(-.12, .12); zz = rnd.uniform(z0 + .02, z1 - .05)
        b(cb(rnd.uniform(.01, .03), .002, rnd.uniform(.004, .01), x, YF - T - .0008, zz), Dk)
    b.make(r.name + '.body', r)
    col(r.name + '.col_0', r, .44, .32, .48, (0, 0, .24))
    return r

# ================================================================ Mopp, Eimer
def mop():
    r = root('clean_mop', kind='clean'); b = B(); rnd = random.Random(21)
    x0, x1, R = -.66, .42, .012
    c = cyl(R, x1 - x0, seg=10, axis='X'); b(move(c, (x0, 0, R + .002)), 'cln_handle')
    c = cyl(R + .003, .14, seg=10, axis='X'); b(move(c, (x0, 0, R + .002)), 'cln_blue')                     # Griffhülle
    for k in range(6): b(move(torus(R + .003, .0012, at=(0, 0, 0), seg=10, seg2=3, axis='X'), (x0 + .02 + k * .02, 0, R + .002)), 'cln_blue')
    c = cyl(R + .004, .02, seg=10, axis='X'); b(move(c, (x0 - .02, 0, R + .002)), 'rubber')                  # Endkappe
    b(move(torus(.016, .004, at=(0, 0, 0), seg=10, seg2=4, axis='Z'), (x0 - .035, 0, R + .002)), 'cln_blue')   # Aufhängeöse
    b(text('PRO CLEAN', .016, '+z', (x0 + .32, 0, 2 * R + .0025), font=FONT_DIN), 'mag_white')
    # Klemme (Metallgabel) mit Flügelschraube
    b(cb(.07, .05, .03, x1 + .03, 0, R + .002), 'cln_metal', (.004, 2))
    c = cyl(R + .003, .04, seg=10, axis='X'); b(move(c, (x1 - .02, 0, R + .002)), 'cln_metal')
    b(cb(.012, .04, .012, x1 + .03, 0, 2 * R + .018), 'cln_blue', (.003, 1))
    c = cyl(.004, .02, seg=6); b(move(c, (x1 + .03, 0, 2 * R + .006)), 'cln_metal')
    b(cb(.03, .17, .02, x1 + .075, 0, .012), 'cln_strand_d', (.005, 2))                                  # Kopfband
    # Fransen: aufgefächert, leicht gewellt
    for k in range(24):
        a = (k / 23 - .5) * 1.3 + rnd.uniform(-.05, .05); L = rnd.uniform(.15, .21)
        mat = 'cln_strand' if k % 3 else 'cln_strand_d'
        for s in range(3):
            l0, l1 = L * s / 3, L * (s + 1) / 3
            bm = cb(l1 - l0 + .006, .011, .0055); rot(bm, rz=a + math.sin(k * 1.7 + s) * .12)
            cx = x1 + .085 + (l0 + l1) / 2 * math.cos(a); cy = ((k / 23 - .5) * .14) + (l0 + l1) / 2 * math.sin(a)
            b(move(bm, (cx, cy, .004 + (s == 1) * .003 + (k % 2) * .002)), mat, (.002, 1))
    b.make(r.name + '.body', r)
    col(r.name + '.col_0', r, x1 - x0 + .04, .04, .03, ((x0 + x1) / 2, 0, .015))
    col(r.name + '.col_1', r, .26, .3, .03, (x1 + .14, 0, .015))
    return r

def bucket():
    r = root('clean_bucket', kind='clean'); b = B(); Hh, rb_, rt = .3, .145, .172
    b(hollow(rb_, rt, Hh, .008, .012, seg=24), 'cln_y', (.002, 1))
    b(move(torus(rt + .004, .008, at=(0, 0, 0), seg=24, seg2=5, axis='Z'), (0, 0, Hh)), 'cln_y_d')              # Rand
    for z in (.08, .17): b(move(torus(rb_ + (rt - rb_) * z / Hh + .002, .004, at=(0, 0, 0), seg=24, seg2=4, axis='Z'), (0, 0, z)), 'cln_y_d')   # Rippen
    b(cb(.07, .04, .02, 0, -(rt + .01), Hh - .005), 'cln_y', (.006, 2))                                       # Ausguss
    # Füllstriche innen + Zahlen
    for k, z in enumerate((.09, .15, .21)):
        a = -D / 2 + .5; rr = rb_ + (rt - rb_) * z / Hh - .0085
        b(cb(.03, .002, .003, rr * math.cos(a), rr * math.sin(a), z), 'cln_y_d')
    # Bügel mit Griff
    for sx in (-1, 1):
        b(cb(.016, .03, .03, sx * (rt + .003), 0, Hh - .03), 'cln_y_d', (.005, 1))
        c = cyl(.006, .012, seg=8, axis='X'); b(move(c, (sx * (rt + .006) - .006 * (sx < 0), 0, Hh - .03)), 'cln_metal')
    pts = [(-rt - .012, Hh - .03)] + [(math.cos(D - D * u) * (rt + .012), Hh - .03 + math.sin(D * u) * .16) for u in (.15, .3, .5, .7, .85)] + [(rt + .012, Hh - .03)]
    for (xa, za), (xb, zb) in zip(pts, pts[1:]):
        d = Vector((xb - xa, 0, zb - za)); bm = cyl(.0035, d.length, seg=6, axis='X'); rot(bm, ry=-math.atan2(d.z, d.x)); b(move(bm, (xa, 0, za)), 'cln_metal')
    c = cyl(.012, .09, seg=10, axis='X'); b(move(c, (-.045, 0, Hh + .13)), 'cln_blue')
    # Siebeinsatz an einer Seite (Mopp ausdrücken), gelochte Platte
    b(cb(.12, .08, .006, 0, rt - .06, Hh - .03), 'cln_blue', (.003, 1))
    for i in range(5):
        for j in range(3): b(move(cyl(.005, .007, seg=6), (-.048 + i * .024, rt - .085 + j * .022, Hh - .034)), 'mag_hole')
    b(cb(.12, .006, .05, 0, rt - .1, Hh - .052), 'cln_blue', (.002, 1))
    # Aufkleber vorn
    a = -D / 2; rr = rb_ + (rt - rb_) * .5 + .001
    b(cb(.12, .002, .05, 0, -rr, Hh * .45), 'mag_white', (.001, 1))
    b(text('CAUTION', .022, '-y', (0, -rr - .0015, Hh * .47), font=FONT_IMPACT, maxw=.11), 'gun_red')
    b(text('NOT FOR DRINKING', .007, '-y', (0, -rr - .0015, Hh * .4), font=FONT_DIN, maxw=.1), 'vst_web_k')
    b.make(r.name + '.body', r)
    mark('m_water', (0, 0, .015), r, h=.24, r=.13)
    col(r.name + '.col_0', r, .34, .34, Hh, (0, 0, Hh / 2))
    return r

# ================================================================ Müllcontainer
def dumpster():
    r = root('p_dumpster', kind='dumpster'); b = B(); rnd = random.Random(33)
    W, Dp, Hh, slant = 1.9, 1.02, 1.12, .16
    # Körper: Quader, vorn oben nach vorn geneigt (Schütte)
    bm = cb(W, Dp, Hh - .14, 0, 0, .14 + (Hh - .14) / 2)
    for v in bm.verts:
        if v.co.y < 0 and v.co.z > .5: v.co.y -= slant
    b(bm, 'dmp_green', (.015, 2))
    # oberer Rand (Kantenprofil) rundum
    b(cb(W + .05, .05, .05, 0, -Dp / 2 - slant - .01, Hh - .02), 'dmp_green_d', (.01, 2))
    b(cb(W + .05, .05, .05, 0, Dp / 2 + .01, Hh - .02), 'dmp_green_d', (.01, 2))
    for sx in (-1, 1):
        bm = cb(.05, Dp + slant + .07, .05, sx * (W / 2 + .01), -slant / 2, Hh - .02); b(bm, 'dmp_green_d', (.01, 2))
    # Rippen: vorn senkrecht (der Neigung folgend), seitlich, hinten
    for x in (-.62, 0, .62):
        p0, p1 = Vector((x, -Dp / 2 - .015, .2)), Vector((x, -Dp / 2 - slant - .015, Hh - .06))
        d = p1 - p0; bm = cb(.05, .03, d.length); rot(bm, rx=-math.atan2(d.y, d.z)); b(move(bm, tuple((p0 + p1) / 2)), 'dmp_green', (.008, 2))
    for sx in (-1, 1):
        for y in (-.2, .25):
            b(cb(.03, .05, Hh - .3, sx * (W / 2 + .012), y, .2 + (Hh - .3) / 2), 'dmp_green', (.008, 2))
        # Gabeltasche (Rechteckrohr) + dunkle Öffnung
        b(cb(.12, Dp * .82, .1, sx * (W / 2 + .06), 0, .5), 'dmp_green_d', (.008, 2))
        b(cb(.08, .01, .06, sx * (W / 2 + .06), -Dp * .41 - .002, .5), 'mag_hole')
        b(cb(.08, .01, .06, sx * (W / 2 + .06), Dp * .41 + .002, .5), 'mag_hole')
        # Kippzapfen
        c = cyl(.045, .07, seg=12, axis='X'); b(move(c, (sx * (W / 2 + .12) - (.07 if sx > 0 else 0), .05, .82)), 'gun_metal')
        c = cyl(.06, .015, seg=12, axis='X'); b(move(c, (sx * (W / 2 + .19) - (.015 if sx > 0 else 0), .05, .82)), 'gun_metal')
    for x in (-.5, .5):
        b(cb(.05, .03, Hh - .3, x, Dp / 2 + .012, .2 + (Hh - .3) / 2), 'dmp_green', (.008, 2))
    # Querband
    b(cb(W + .02, .02, .07, 0, -Dp / 2 - slant * .32, .42), 'dmp_green_d', (.006, 1))
    # Boden-Kufen + 4 Lenkrollen
    for y in (-.36, .36): b(cb(W - .1, .08, .06, 0, y, .13), 'gun_metal', (.008, 1))
    for sx in (-1, 1):
        for y in (-.36, .36):
            x = sx * (W / 2 - .17)
            b(cb(.11, .11, .015, x, y, .095), 'gun_metal', (.003, 1))                       # Platte
            c = cyl(.02, .02, seg=10); b(move(c, (x, y, .075)), 'gun_metal')                 # Drehkranz
            b(cb(.06, .015, .05, x, y - .02, .05), 'gun_steel', (.003, 1))                   # Gabel
            b(cb(.06, .015, .05, x, y + .02, .05), 'gun_steel', (.003, 1))
            c = cyl(.045, .035, seg=14, axis='Y'); b(move(c, (x + .012, y + .0175, .045)), 'tire')
            c = cyl(.02, .04, seg=10, axis='Y'); b(move(c, (x + .012, y + .02, .045)), 'gun_steel')
    # Ablassstopfen, Typenschild, Aufkleber, Schablonenschrift, Graffiti, Rost
    c = cyl(.03, .02, seg=10, axis='Y'); b(move(c, (W / 2 - .25, Dp / 2 + .02, .22)), 'gun_metal')
    b(cb(.12, .004, .07, -W / 2 + .2, Dp / 2 + .002, .9), 'snk_steel', (.002, 1))
    fz = lambda z: -Dp / 2 - slant * (z - .14) / (Hh - .14) * ((z > .5) * 1.0) - .006   # Frontfläche bei Höhe z (nur grob: oben schräg)
    b(cb(.5, .004, .14, -.3, -Dp / 2 - slant * .62, .78), 'dmp_sticker', (.002, 1))
    b(text('NO HAZARDOUS WASTE', .042, '-y', (-.3, -Dp / 2 - slant * .62 - .003, .8), font=FONT_IMPACT, maxw=.46), 'gun_red')
    b(text('NO BODIES • NO BATTERIES', .022, '-y', (-.3, -Dp / 2 - slant * .62 - .003, .74), font=FONT_DIN, maxw=.44), 'vst_web_k')
    b(text('METRO WASTE  1100 L', .055, '-y', (.35, -Dp / 2 - .02, .3), font=FONT_DIN, maxw=.9), 'dmp_sticker')
    b(text('04-117', .05, '+y', (0, Dp / 2 + .03, .55), font=FONT_IMPACT), 'dmp_sticker')
    for k in range(9):   # Graffiti-Tag (Schwünge)
        a = k * .7; x = .45 + k * .05; z = .62 + math.sin(a) * .05
        bm = cb(.07, .003, .014); rot(bm, ry=math.cos(a) * .9); b(move(bm, (x, -Dp / 2 - slant * .5 - .008, z)), 'dmp_pink' if k % 3 else 'dmp_cyan')
    for k in range(10):  # Roststreifen unter dem Rand
        x = rnd.uniform(-W / 2 + .1, W / 2 - .1); L = rnd.uniform(.08, .25)
        b(cb(rnd.uniform(.01, .025), .003, L, x, -Dp / 2 - slant - .004 + .0, Hh - .07 - L / 2), 'dmp_rust')
    for k in range(6):
        x = rnd.uniform(-W / 2 + .1, W / 2 - .1); L = rnd.uniform(.06, .2)
        b(cb(rnd.uniform(.01, .02), .003, L, x, Dp / 2 + .004, Hh - .06 - L / 2), 'dmp_rust')
    # Inhalt (sichtbar bei offenem Deckel): Müllsäcke
    b(cb(W - .06, Dp + slant - .06, .02, 0, -slant / 2, Hh - .08), 'dmp_trash')
    for k in range(7):
        x = -.75 + k * .25 + rnd.uniform(-.05, .05); y = rnd.uniform(-.35, .3)
        bm = dome(rnd.uniform(.14, .2), seg=10, rings=4, h=rnd.uniform(.08, .14)); jitter(bm, .012, seed=k); b(move(bm, (x, y - slant / 2, Hh - .075)), 'dmp_trash' if k % 3 else 'dmp_trash_b')
    body = b.make(r.name + '.body', r)
    # Deckel (zwei Hälften), Scharnier hinten oben, Prop open
    lids = []
    for nm, sx in (('lid_l', -1), ('lid_r', 1)):
        piv = Vector((sx * W / 4, Dp / 2 + .035, Hh + .01)); L_ = Dp + slant + .09
        l = B()
        l(cb(W / 2 - .01, L_, .025, sx * W / 4, Dp / 2 + .035 - L_ / 2, Hh + .02), 'dmp_lid', (.008, 2))
        for k in range(4): l(cb(W / 2 - .12, .03, .012, sx * W / 4, Dp / 2 - .12 - k * .26, Hh + .038), 'dmp_lid', (.004, 1))   # Rippen
        l(cb(.3, .05, .03, sx * W / 4, -Dp / 2 - slant - .045, Hh + .01), 'dmp_lid', (.008, 2))                                # Griffleiste vorn
        l(text('PUSH', .03, '+z', (sx * W / 4, -Dp / 2 - slant + .05, Hh + .0335), font=FONT_DIN), 'dmp_sticker')
        for x in (-.18, .18): l(move(cyl(.025, .06, seg=10, axis='X'), (sx * W / 4 + x - .03, Dp / 2 + .035, Hh + .01)), 'gun_metal')   # Scharnier
        o = l.make(r.name + '.' + nm, r, loc=tuple(piv), off=tuple(-piv), part=nm, axis='x', open=-1.7)
        lids.append(o)
    mark('m_drop', (0, -slant / 2, Hh + .1), r)
    col(r.name + '.col_0', r, W + .1, Dp + .04, Hh + .04, (0, 0, (Hh + .04) / 2))
    col(r.name + '.col_1', r, W + .1, slant + .04, Hh - .5, (0, -Dp / 2 - slant / 2, .5 + (Hh - .5) / 2))
    return r, lids

# ================================================================ Ausgussbecken (Putzecke)
def sink():
    r = root('p_sink', kind='sink'); b = B(); W, Dp, Z = .62, .5, .88
    # Becken (Edelstahl) mit Vertiefung
    bm = cb(W, Dp, .24, 0, 0, Z - .12); recess(bm, (0, 0, 1), inset=.035, depth=.2); b(bm, 'snk_steel', (.006, 2))
    for sy in (-1, 1): b(cb(W + .02, .045, .015, 0, sy * (Dp / 2 - .0125), Z + .007), 'snk_steel', (.004, 2))   # Rand (Rahmen um die Wanne)
    for sx in (-1, 1): b(cb(.045, Dp - .06, .015, sx * (W / 2 - .0125), 0, Z + .007), 'snk_steel', (.004, 2))
    c = cyl(.03, .004, seg=12); b(move(c, (0, .02, Z - .2 + .001)), 'snk_steel_d')              # Ablauf
    for k in range(4): b(cb(.04, .003, .002, 0, .02 + (k - 1.5) * .008, Z - .195), 'mag_hole')
    # Beine, Füße, Ablageboden
    for sx in (-1, 1):
        for sy in (-1, 1):
            b(cb(.035, .035, Z - .24, sx * (W / 2 - .03), sy * (Dp / 2 - .03), (Z - .24) / 2), 'snk_steel_d', (.004, 1))
            c = cyl(.025, .02, seg=10); b(move(c, (sx * (W / 2 - .03), sy * (Dp / 2 - .03), 0)), 'rubber')
    b(cb(W - .04, Dp - .04, .015, 0, 0, .22), 'snk_steel_d', (.004, 1))
    # Ablage: Putzmittelflaschen, Schwämme, gefaltete Lappen
    for k, (x, col_) in enumerate(((-.2, 'cln_blue'), (-.11, 'snk_soap'), (-.02, 'gun_red'))):
        c = cyl(.03, .16, seg=10); b(move(c, (x, -.06, .23)), col_)
        c = cyl(.012, .03, seg=8); b(move(c, (x, -.06, .39)), 'mag_white')
        b(cb(.05, .002, .06, x, -.091, .3), 'mag_white', (.001, 1))
    b(cb(.12, .08, .04, .17, -.05, .25), 'cln_y', (.01, 2)); b(cb(.12, .08, .015, .17, -.05, .277), 'snk_soap', (.004, 1))
    b(cb(.14, .1, .05, .16, .12, .255), 'snk_rag', (.012, 2))
    # Siphon zur Wand
    c = cyl(.02, .3, seg=10); b(move(c, (0, .02, Z - .52)), 'snk_steel_d')
    b(move(torus(.05, .02, at=(0, 0, 0), seg=10, seg2=6, axis='X'), (0, .07, Z - .52)), 'snk_steel_d')
    c = cyl(.02, .2, seg=10, axis='Y'); b(move(c, (0, .12, Z - .47)), 'snk_steel_d')
    # Fliesenspiegel an der Wand (hinten), Fugenraster
    yb = Dp / 2 + .015
    b(cb(.9, .02, .6, 0, yb, Z + .3), 'snk_tile', (.003, 1))
    for i in range(1, 6): b(cb(.004, .004, .6, -.45 + i * .15, yb - .011, Z + .3), 'snk_grout')
    for j in range(1, 4): b(cb(.9, .004, .004, 0, yb - .011, Z + j * .15), 'snk_grout')
    # Wandarmatur: Körper, Auslauf, zwei Griffe (rot/blau), Schlauchgewinde
    b(cb(.16, .05, .04, 0, yb - .035, Z + .26), 'snk_steel', (.008, 2))
    c = cyl(.013, .18, seg=10, axis='Y'); b(move(c, (0, yb - .23, Z + .26)), 'snk_steel')
    c = cyl(.013, .05, seg=10); b(move(c, (0, yb - .23, Z + .21)), 'snk_steel')
    c = cyl(.016, .025, seg=10); b(move(c, (0, yb - .23, Z + .19)), 'snk_steel_d')
    for sx, colr in ((-1, 'gun_red'), (1, 'cln_blue')):
        c = cyl(.012, .03, seg=8, axis='Y'); b(move(c, (sx * .06, yb - .09, Z + .26)), 'snk_steel')
        for a in (0, D / 2): bm = cb(.06, .012, .012); rot(bm, ry=a); b(move(bm, (sx * .06, yb - .095, Z + .26)), 'snk_steel', (.004, 1))
        c = cyl(.008, .004, seg=8, axis='Y'); b(move(c, (sx * .06, yb - .102, Z + .26)), colr)
    # Seifenspender, Papierrollenhalter, Hakenleiste mit Lappen, Schild
    b(cb(.08, .06, .13, -.34, yb - .04, Z + .4), 'mag_white', (.01, 2)); b(cb(.05, .004, .05, -.34, yb - .072, Z + .42), 'snk_soap', (.003, 1))
    b(cb(.02, .02, .03, -.34, yb - .05, Z + .325), 'mag_poly', (.004, 1))
    c = cyl(.06, .22, seg=14, axis='X'); b(move(c, (.22, yb - .08, Z + .48)), 'snk_paper')
    c = cyl(.012, .25, seg=8, axis='X'); b(move(c, (.205, yb - .08, Z + .48)), 'snk_steel_d')
    for sx in (-1, 1): b(cb(.01, .08, .02, .33 + sx * .125, yb - .045, Z + .48), 'snk_steel_d', (.002, 1))
    b(cb(.6, .02, .03, 0, yb - .02, Z + .64), 'wood', (.004, 1))
    for x in (-.22, -.07, .08, .23): b(cb(.012, .05, .012, x, yb - .045, Z + .63), 'snk_steel', (.003, 1))
    b(cb(.1, .015, .2, -.07, yb - .075, Z + .53), 'snk_rag', (.006, 2))
    b(cb(.24, .004, .08, .2, yb - .012, Z + .58), 'dmp_sticker', (.002, 1))
    b(text('WASH HANDS', .03, '-y', (.2, yb - .0145, Z + .59), font=FONT_IMPACT, maxw=.22), 'cln_blue')
    b(text('MOP SINK ONLY', .016, '-y', (.2, yb - .0145, Z + .555), font=FONT_DIN, maxw=.2), 'vst_web_k')
    # Bodenablauf vorn (Gitter) + Wasserfleck
    b(cb(.16, .16, .006, 0, -Dp / 2 - .25, .003), 'snk_steel_d', (.002, 1))
    for k in range(5): b(cb(.004, .13, .002, -.052 + k * .026, -Dp / 2 - .25, .006), 'mag_hole')
    b.make(r.name + '.body', r)
    mark('m_tap', (0, yb - .23, Z + .18), r)
    mark('m_bucket', (W / 2 + .25, -.2, 0), r)
    mark('m_mop', (W / 2 + .2, .16, 0), r)            # Mopp steht hier aufrecht an der Wand (Kopf unten)
    col(r.name + '.col_0', r, W + .02, Dp + .02, Z + .02, (0, 0, (Z + .02) / 2))
    col(r.name + '.col_1', r, .9, .04, .7, (0, yb, Z + .35))
    return r

# ================================================================ Einsatzgürtel (Ego-Körper)
def belt_rig():
    r = root('belt_rig', kind='belt'); b = B(); RX, RY = .19, .145
    ring_band(b, RX, RY, 0, .045, .008, 'vst_web_k', 0, 2 * D, n=28, bev=(.002, 1))
    ring_band(b, RX + .005, RY + .005, 0, .03, .003, 'rubber', 0, 2 * D, n=28, bev=(.001, 1))      # Innengurt
    # Kobra-Schnalle vorn (+y = Blickrichtung)
    b(cb(.06, .012, .05, 0, RY + .008, 0), 'gun_metal', (.004, 2))
    b(cb(.03, .014, .03, 0, RY + .014, 0), 'gun_steel', (.003, 1))
    # 4 Magazintaschen (vorn links/rechts), Holster rechts (+x)
    pouch = [(-.11, -1), (-.06, -1), (.06, 1), (.11, 1)]
    for i, (x, s) in enumerate(pouch):
        a = math.atan2(1, 0) - x * 4.2; px, py = RX * math.cos(a) * 1.0, RY * math.sin(a) * 1.0
        px, py = x * 1.35, RY * math.sqrt(max(.05, 1 - (x * 1.35 / RX) ** 2)) + .02
        rz = -x * 4.0
        bm = cb(.04, .03, .09); rot(bm, rz=rz); b(move(bm, (px, py, -.03)), 'vst_rg', (.004, 2))
        bm = cb(.044, .034, .012); rot(bm, rz=rz); b(move(bm, (px, py, .012)), 'vst_rg_d', (.003, 1))
        bm = cb(.01, .006, .025); rot(bm, rz=rz); b(move(bm, (px + .02 * math.sin(rz), py + .018, .02)), 'vst_buckle', (.002, 1))
        mark(f'm_pouch_{i}', (px, py, -.07), r, rz=rz)
    # Holster (Kydex) rechts an der Hüfte, mit Sicherungsbügel
    hx = RX + .028
    b(cb(.04, .06, .17, hx, -.0, -.06), 'mag_poly', (.006, 2))
    b(cb(.046, .03, .05, hx, .02, .02), 'gun_metal', (.004, 1))
    b(cb(.012, .1, .012, hx + .02, .0, .04), 'mag_poly', (.004, 1))
    for z in (-.03, -.11): c = cyl(.005, .004, seg=8, axis='X'); b(move(c, (hx + .02, -.01, z)), 'gun_steel')
    b(cb(.045, .016, .06, hx - .015, .0, -.0), 'vst_web_k', (.002, 1))     # Gürtelschlaufe
    b.make(r.name + '.body', r)
    e = mark('m_holster', (hx, -.005, .035), r)
    e.rotation_euler = Matrix(((0, -1, 0), (0, 0, 1), (-1, 0, 0))).to_euler()   # Mündung (+x) → unten, Griff (−z) → hinten
    return r

# ================================================================ Bauen
clear_scene()
for fam in MAGS: ROOTS.append(mag(fam))
r = root('mag_b556', kind='mag', fam='b556'); belt_box(r); ROOTS.append(r)
for k in VEST: ROOTS.append(vest(k))
ROOTS.append(mop()); ROOTS.append(bucket())
DR, LIDS = dumpster(); ROOTS.append(DR)
ROOTS.append(sink()); ROOTS.append(belt_rig())

POS = {}
for i, r in enumerate(ROOTS):
    n = r.name
    if n.startswith('mag_'): POS[n] = (-1.2 + i * .14, -1.2, 0)
    elif n.startswith('vest_'): POS[n] = ({'vest_light': -1.0, 'vest_medium': -.4, 'vest_heavy': .2}[n], 0, 0)
    elif n == 'clean_mop': POS[n] = (1.3, -1.0, 0)
    elif n == 'clean_bucket': POS[n] = (1.0, -.3, 0)
    elif n == 'p_dumpster': POS[n] = (-.5, 2.6, 0)
    elif n == 'p_sink': POS[n] = (2.2, 1.4, 0)
    elif n == 'belt_rig': POS[n] = (1.0, .8, 1.0)
for r in ROOTS: r.location = POS[r.name]
bpy.context.view_layer.update()
# AO (Deckel offen gebacken) + Abnutzung
for l in LIDS: l.rotation_euler.x = -1.7
for r in ROOTS:
    dist = .03 if r.name.startswith('mag_') else .3 if r.name in ('p_dumpster', 'p_sink') else .1
    bake_asset(r, dist, strength=.55)
for l in LIDS: l.rotation_euler.x = 0
for i, r in enumerate(ROOTS):
    for o in _desc(r):
        if o.type != 'MESH' or o.get('col'): continue
        if r.name == 'p_dumpster': wear(o, bottom=.35, seed=i + 7, amount=.3)
        elif r.name.startswith('vest_'): wear(o, bottom=.08, seed=i + 3, amount=.15)
        elif r.name == 'belt_rig': wear(o, bottom=0, seed=i, amount=.1)
        else: wear(o, bottom=.04, seed=i + 11, amount=.12)
for r in ROOTS: r.location = (0, 0, 0)
export_lib(ROOTS, 'defense')
for r in ROOTS:
    tris = sum(len(p.vertices) - 2 for o in _desc(r) if o.type == 'MESH' and not o.get('col') for p in o.data.polygons)
    print(f'TRIS {r.name}: {tris}')
for r in ROOTS: r.location = POS[r.name]
for o in bpy.data.objects:
    if o.get('col'): o.hide_render = True
if not QUICK or '--look' in ARGS:
    preview('defense-mags', (-.55, -2.2, .5), (-.55, -1.2, .1), lens=45)
    preview('defense-vests', (-.4, -1.6, .9), (-.4, 0, .25), lens=40)
    preview('defense-vests-back', (-.2, 1.5, 1.0), (-.4, 0, .25), lens=40, sun=(.9, .2, 2.6))
    preview('defense-clean', (1.6, -2.0, 1.0), (1.2, -.6, .1), lens=40)
    for l in LIDS: l.rotation_euler.x = -1.7
    preview('defense-dumpster', (1.8, -.6, 2.4), (-.5, 2.6, .6), lens=35)
    for l in LIDS: l.rotation_euler.x = 0
    preview('defense-dumpster-closed', (-2.6, .2, 1.6), (-.5, 2.6, .6), lens=35)
    preview('defense-sink', (2.2, -.4, 1.4), (2.2, 1.4, .8), lens=35)
    preview('defense-belt', (1.0, 1.6, 1.6), (1.0, .8, 1.0), lens=45)
print('DONE')
