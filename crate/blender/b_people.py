# Crate & Caliber – Leute für den Hinterhofladen (people.glb), siehe crate/LABOR.md Abschnitt 5:
#   f_cust_0  Kapuzenpulli (Kapuze auf), Jogginghose, Umhängetasche          · schlank, Haut dunkel
#   f_cust_1  schwarze Lederjacke (Schrägreißverschluss), schwarze Jeans     · breit, Haut hell, Tolle + Stoppelbart
#   f_cust_2  Trainingsanzug mit Streifen, Goldkette                          · kräftig, Haut mittel, Kurzhaar + Kinnbart
#   f_cust_3  Anzug mit Krawatte, Sonnenbrille                                · schlank, Haut sehr hell, gegeltes Haar
#   f_cust_4  Arbeitsjacke (Canvas, Cordkragen), Cargohose, Kapuze im Nacken  · breit, Haut tiefbraun, Glatze + Vollbart
#   f_cust_5  Jeansjacke, Strickmütze, lange Haare, schwarze Jeans            · zierlich, Haut hell-mittel
#   f_clerk   Verkäufer: rotes Hemd (Ärmel hochgekrempelt), Steppweste, Bistroschürze, Brille, Schnurrbart
#   f_cop_0/1 Polizei: Uniformhemd, Schirmmütze, Schutzweste (schwarz bzw. Warngelb) mit POLICE-Schriftzug, Funkgerät,
#             Einsatzgürtel mit Taschen – KEINE Waffe
#   f_burglar_0..2  Einbrecher (Verteidigung, js/burglars.js): Sturmhaube mit Augenschlitz, dunkle Kleidung, Handschuhe –
#             0 schwarzer Hoodie + Cargohose · 1 olivgrüne Bomberjacke + dunkle Jeans · 2 dunkelblaue Trainingsjacke (kräftig)
#   f_guard_0..2  Wachleute (Sicherheitsdienst, js/guards.js): dunkle Uniform, Plattenträger-Weste mit SECURITY vorn/hinten, Funkgerät an der
#             Schulter (Spiralkabel, Schultermikro), Einsatzgürtel mit Holster + Taschenlampe, Stiefel –
#             0 Kappe (breit, hell, Stoppelbart) · 1 Barett (zierlich, Haut tiefbraun, Dutt) · 2 Kappe (kräftig, Haut mittel, Vollbart)
#   v_police  Streifenwagen (Limousine schwarz/weiß, Lichtbalken als Teil `lightbar` mit Glow blau/rot, Räder wheel_0..3, Front +x)
#
#   /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python crate/blender/b_people.py [-- --nopreview | --burglars | --guards]
#
# Figuren GENAU wie staff.glb (b_staff.py): gleiche Teile hips/torso/head/arm_*/forearm_*/leg_*/shin_*, gleiche Gelenkpositionen,
# Hierarchie, Ruhepose, Marken m_hand_l/r, m_carry, m_head_top, drei col-Quader. Dafür wird der Hilfsteil von b_staff.py
# (alles vor dem Figurenbau „clear_scene(); FIG = {}“) unverändert übernommen: Gelenke, Profile, patch/solid/sweep, Hände, Schuhe,
# Part/Side, check-Tabellen, Posen. Körperformen nur über die Querschnitte (Breite/Tiefe), Gelenke bleiben gleich.
import os
_STAFF = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'b_staff.py')
_SRC = open(_STAFF).read(); _CUT = '\nclear_scene()\nFIG = {}'
assert _CUT in _SRC, 'b_staff.py: Marke „clear_scene(); FIG = {}“ fehlt'
exec(compile(_SRC[:_SRC.index(_CUT)], _STAFF, 'exec'))
STAFF_FIGS = FIGS

PAL.update({
    'ppl_skin_e':    ('#5e3a28', .6, 0),       # Haut tiefbraun
    'ppl_skin_f':    ('#b98262', .62, 0),      # Haut hell-mittel
    'ppl_hair_bl':   ('#c79a55', .72, 0),      # dunkelblond
    'ppl_hair_rd':   ('#6e2f1d', .7, 0),       # kastanie
    'ppl_hood':      ('#2f3237', .92, 0),      # Kapuzenpulli anthrazit
    'ppl_hood_d':    ('#202226', .92, 0),
    'ppl_jog':       ('#7b7f86', .9, 0),       # Jogginghose grau
    'ppl_jog_d':     ('#5d6168', .9, 0),
    'ppl_bag':       ('#3a4a3a', .75, 0),      # Umhängetasche
    'ppl_leather':   ('#211d1c', .38, .05),    # Lederjacke (glänzt)
    'ppl_leather_d': ('#141212', .45, .05),
    'ppl_jeans_k':   ('#2b2e35', .86, 0),      # schwarze Jeans
    'ppl_jeans_kd':  ('#1d1f24', .86, 0),
    'ppl_track':     ('#2550a6', .55, 0),      # Trainingsanzug (Polyester, leicht glänzend)
    'ppl_track_d':   ('#1b3a7a', .55, 0),
    'ppl_suit':      ('#2c2f37', .7, 0),       # Anzug
    'ppl_suit_d':    ('#1f2128', .7, 0),
    'ppl_shirt_w':   ('#eeece6', .75, 0),
    'ppl_tie':       ('#7a1d24', .55, 0),
    'ppl_shades':    ('#0f1114', .08, .4),     # Sonnenbrille
    'ppl_dress':     ('#16171a', .3, .1),      # Lederschuh poliert
    'ppl_canvas':    ('#a8783f', .85, 0),      # Arbeitsjacke Canvas
    'ppl_canvas_d':  ('#8a5f30', .85, 0),
    'ppl_cord':      ('#4a2f1d', .9, 0),       # Cordkragen
    'ppl_cargo':     ('#5a5f46', .86, 0),
    'ppl_cargo_d':   ('#464a36', .86, 0),
    'ppl_grey_h':    ('#8d9299', .92, 0),      # grauer Pulli unter der Arbeitsjacke
    'ppl_denim':     ('#5878a4', .86, 0),      # Jeansjacke
    'ppl_denim_d':   ('#3f5c86', .86, 0),
    'ppl_copper':    ('#b0703a', .35, .8),     # Kupferknöpfe
    'ppl_beanie':    ('#c3962a', .95, 0),      # Strickmütze senf
    'ppl_beanie_d':  ('#a67c1e', .95, 0),
    'ppl_white_sn':  ('#e9e7e2', .7, 0),       # weiße Turnschuhe
    'ppl_red_sn':    ('#b33a2f', .7, 0),
    'ppl_flannel':   ('#963028', .9, 0),       # Hemd Verkäufer
    'ppl_flannel_d': ('#6e211c', .9, 0),
    'ppl_puffer':    ('#1f2a3a', .5, 0),       # Steppweste (Nylon)
    'ppl_puffer_d':  ('#151d29', .5, 0),
    'ppl_apron':     ('#2f4a3a', .85, 0),      # Bistroschürze
    'ppl_cop':       ('#263553', .82, 0),      # Uniformhemd
    'ppl_cop_d':     ('#1a2438', .82, 0),      # Uniformhose, Mütze
    'ppl_vest_k':    ('#1b1d22', .7, 0),       # Schutzweste schwarz
    'ppl_vest_y':    ('#cfe03a', .6, 0),       # Warnweste gelbgrün
    'ppl_check':     ('#e9e9e9', .6, 0),       # Mützenband-Karos
    'ppl_badge':     ('#c7cbd1', .25, .9),     # Dienstabzeichen
    'ppl_visor':     ('#0e0f12', .15, .2),     # Mützenschirm Lack
    # Streifenwagen
    'pol_black':     ('#16181c', .32, .45),    # Lack schwarz
    'pol_white':     ('#eceeef', .28, .25),    # Lack weiß
    'pol_trim':      ('#0c0d0f', .6, .1),      # Kunststoff schwarz matt
    'pol_glow_b':    ('#2e6bff', .2, 0),       # Blaulicht (Glow)
    'pol_glow_r':    ('#ff2b2b', .2, 0),       # Rotlicht (Glow)
    'pol_lens_w':    ('#e8eef5', .1, 0),       # Arbeitslicht/Frontblitzer klar
    'pol_seat':      ('#2a2c30', .85, 0),
    'pol_dash':      ('#1e2024', .75, 0),
    'pol_plate':     ('#f1efe6', .5, 0),
    'pol_tail':      ('#b4161b', .25, 0),
    'pol_amber':     ('#f08a1c', .3, 0),
    'pol_head':      ('#f2ecd8', .1, 0),
    # Einbrecher
    'bg_mask':       ('#16171a', .95, 0),      # Sturmhaube (Strick)
    'bg_mask_d':     ('#0e0f11', .95, 0),      # Rippenbund, Nähte
    'bg_glove':      ('#1a1b1d', .55, 0),      # Handschuhe (Kunstleder)
    'bg_glove_d':    ('#2c2e31', .7, 0),       # Knöchelpolster
    'bg_black':      ('#1d1f23', .9, 0),       # Hoodie schwarz
    'bg_black_d':    ('#131417', .9, 0),
    'bg_olive':      ('#363d2b', .7, 0),       # Bomberjacke (Nylon)
    'bg_olive_d':    ('#262b1e', .7, 0),
    'bg_orange':     ('#c4611c', .7, 0),       # Innenfutter Bomber (Akzent)
    'bg_navy':       ('#1b2233', .6, 0),       # Trainingsjacke
    'bg_navy_d':     ('#121827', .6, 0),
    'bg_cargo':      ('#2a2c2a', .88, 0),      # dunkle Cargohose
    'bg_cargo_d':    ('#1c1e1c', .88, 0),
    'bg_denim':      ('#252a33', .86, 0),      # dunkle Jeans
    'bg_denim_d':    ('#1a1e25', .86, 0),
    # Wachleute
    'ppl_sec':       ('#2b313a', .84, 0),      # Uniformhemd dunkles Schiefergrau
    'ppl_sec_d':     ('#1b2027', .84, 0),      # Hose, Kragen, Nähte
    'ppl_sec_v':     ('#141619', .72, 0),      # Plattenträger schwarz (Cordura)
    'ppl_sec_w':     ('#1f2226', .66, 0),      # Gurtbänder/MOLLE etwas heller
    'ppl_sec_t':     ('#ecebe4', .55, 0),      # Aufdruck SECURITY
    'ppl_sec_y':     ('#d9a924', .45, .3),     # Ärmelabzeichen gold
    'ppl_beret':     ('#4b1820', .95, 0),      # Barett weinrot (Filz)
    'ppl_beret_d':   ('#2e0f14', .95, 0),
})
EMIT['pol_glow_b'] = 3.0; EMIT['pol_glow_r'] = 3.0

# ================================================================ Körperformen (nur Querschnitte; Gelenke wie b_staff)
def sprof(P, f):
    return Prof([(z, rx * f(z)[0], ryf * f(z)[1], ryb * f(z)[2], cx, cy) for z, rx, ryf, ryb, cx, cy in P.rows], P.p)
def bump(z, c, w): return max(0.0, 1 - ((z - c) / w) ** 2)
def const(kx, kf=None, kb=None):
    kf = kx if kf is None else kf; kb = kx if kb is None else kb
    return lambda z: (kx, kf, kb)
def keep_sh(f, z0=1.36, z1=1.40):
    """Schulter/Hals bleiben unverändert (Arme und Kopf sitzen sonst nicht)."""
    def g(z):
        a = f(z); t = 0 if z <= z0 else (1 if z >= z1 else (z - z0) / (z1 - z0))
        return tuple(x + (1 - x) * t for x in a)
    return g
BODIES = {
    'avg':   dict(tor=const(1), pel=const(1), thigh=1, shin=1, up=1, fo=1),
    'slim':  dict(tor=keep_sh(const(.93, .9, .93)), pel=const(.95), thigh=.92, shin=.94, up=.92, fo=.93),
    'heavy': dict(tor=keep_sh(lambda z: (1 + .07 * bump(z, 1.13, .22), 1 + .34 * bump(z, 1.12, .2), 1 + .08 * bump(z, 1.12, .25))),
                  pel=const(1.07, 1.16, 1.1), thigh=1.1, shin=1.05, up=1.08, fo=1.05),
    'broad': dict(tor=keep_sh(lambda z: (1 + .05 * bump(z, 1.27, .16), 1 + .12 * bump(z, 1.28, .14), 1 + .06 * bump(z, 1.27, .16)), 1.385, 1.42),
                  pel=const(1.02), thigh=1.06, shin=1.04, up=1.12, fo=1.08),
    'fem':   dict(tor=keep_sh(lambda z: (1 - .1 * bump(z, 1.11, .12), 1 - .06 * bump(z, 1.11, .1) + .07 * bump(z, 1.27, .07), 1 - .05 * bump(z, 1.11, .12))),
                  pel=const(1.06, 1.0, 1.1), thigh=1.0, shin=.97, up=.9, fo=.9),
}
def body(kind):
    b = BODIES[kind]
    return dict(TOR=sprof(TOR, b['tor']), PEL=sprof(PEL, b['pel']), THIGH=sprof(THIGH, const(b['thigh'])),
                SHIN=lambda low, k=b['shin']: sprof(shin_prof(low), const(k)), UPPER=sprof(UPPER, const(b['up'])), FORE=sprof(FORE, const(b['fo'])))

# ================================================================ Text (Schriftzüge POLICE, Kennzeichen) – wie b_hall.py
_FONTS = {}
def font(name='impact'):
    if name not in _FONTS:
        p = {'impact': '/System/Library/Fonts/Supplemental/Impact.ttf', 'din': '/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf'}[name]
        _FONTS[name] = bpy.data.fonts.load(p) if os.path.exists(p) else None
    return _FONTS[name]
def text_bm(body_, size, maxw=None, fnt='impact', res=2):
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

# ================================================================ Figuren
FIGS = {
    'f_cust_0': dict(role='customer', label='Hoodie', outfit='hoodie', body='slim', skin='staff_skin_c', hair='staff_hair_bk', style='crop',
                     top='ppl_hood', top_d='ppl_hood_d', sleeve=.008, pants='ppl_jog', pants_d='ppl_jog_d', waist='elastic',
                     shoe='sneaker', shoe_mat='ppl_white_sn', sole='staff_sole_l', stripe='ppl_hood', hand='bare', cuff='ppl_hood_d',
                     brow=(-.002, .002), nose=.95, beard=None),
    'f_cust_1': dict(role='customer', label='Leather', outfit='leather', body='broad', skin='staff_skin_a', hair='staff_hair_bk', style='slick',
                     top='ppl_leather', top_d='ppl_leather_d', sleeve=.008, pants='ppl_jeans_k', pants_d='ppl_jeans_kd', waist='belt',
                     shoe='boot', shoe_mat='staff_boot', sole='staff_sole', hand='bare', cuff='ppl_leather_d', brow=(.0, -.003), nose=1.08, beard='stubble'),
    'f_cust_2': dict(role='customer', label='Tracksuit', outfit='track', body='heavy', skin='staff_skin_b', hair='staff_hair_dk', style='buzz',
                     top='ppl_track', top_d='ppl_track_d', sleeve=.007, pants='ppl_track', pants_d='ppl_track_d', waist='elastic',
                     shoe='sneaker', shoe_mat='ppl_white_sn', sole='staff_sole_l', stripe='ppl_track', hand='bare', cuff='ppl_track_d',
                     brow=(.002, -.002), nose=1.12, beard='goatee'),
    'f_cust_3': dict(role='customer', label='Suit', outfit='suit', body='slim', skin='staff_skin_d', hair='staff_hair_dk', style='slick',
                     top='ppl_suit', top_d='ppl_suit_d', sleeve=.006, pants='ppl_suit', pants_d='ppl_suit_d', waist='belt',
                     shoe='dress', shoe_mat='ppl_dress', sole='ppl_dress', hand='bare', cuff='ppl_suit', brow=(-.001, -.004), nose=1.0, beard=None),
    'f_cust_4': dict(role='customer', label='Workwear', outfit='work', body='broad', skin='ppl_skin_e', hair='staff_hair_bk', style='bald',
                     top='ppl_canvas', top_d='ppl_canvas_d', sleeve=.01, pants='ppl_cargo', pants_d='ppl_cargo_d', waist='belt',
                     shoe='boot', shoe_mat='staff_boot_br', sole='staff_sole', hand='bare', cuff='ppl_canvas_d', brow=(.002, .0), nose=1.1, beard='full'),
    'f_cust_5': dict(role='customer', label='Denim', outfit='denim', body='fem', skin='ppl_skin_f', hair='ppl_hair_rd', style='long',
                     top='ppl_denim', top_d='ppl_denim_d', sleeve=.008, pants='ppl_jeans_k', pants_d='ppl_jeans_kd', waist='belt',
                     shoe='sneaker', shoe_mat='ppl_red_sn', sole='staff_sole_l', stripe='ppl_white_sn', hand='bare', cuff='ppl_denim_d',
                     brow=(-.003, .004), nose=.9, beard=None),
    'f_clerk':  dict(role='clerk', label='Clerk', outfit='clerk', body='heavy', skin='staff_skin_b', hair='staff_hair_gy', style='short',
                     top='ppl_flannel', top_d='ppl_flannel_d', sleeve=.003, pants='staff_jeans', pants_d='staff_jeans_d', waist='belt',
                     shoe='boot', shoe_mat='staff_boot_br', sole='staff_sole', hand='rolled', cuff='ppl_flannel', brow=(.003, .002), nose=1.06, beard='mustache'),
    'f_cop_0':  dict(role='cop', label='Officer', outfit='cop', body='broad', skin='staff_skin_d', hair='staff_hair_au', style='crop', vest='ppl_vest_k',
                     top='ppl_cop', top_d='ppl_cop_d', sleeve=.004, pants='ppl_cop_d', pants_d='ppl_vest_k', waist='duty',
                     shoe='boot', shoe_mat='staff_boot', sole='staff_sole', hand='bare', cuff='ppl_cop', brow=(.0, -.002), nose=1.04, beard=None),
    'f_cop_1':  dict(role='cop', label='Officer', outfit='cop', body='fem', skin='staff_skin_c', hair='staff_hair_bk', style='bun', vest='ppl_vest_y',
                     top='ppl_cop', top_d='ppl_cop_d', sleeve=.004, pants='ppl_cop_d', pants_d='ppl_vest_k', waist='duty',
                     shoe='boot', shoe_mat='staff_boot', sole='staff_sole', hand='bare', cuff='ppl_cop', brow=(-.003, .003), nose=.92, beard=None),
    'f_burglar_0': dict(role='burglar', label='Burglar', outfit='burglar', var=0, body='avg', skin='staff_skin_b', hair='bg_mask', style='buzz', mask=True, glove='bg_glove',
                     top='bg_black', top_d='bg_black_d', sleeve=.008, pants='bg_cargo', pants_d='bg_cargo_d', waist='belt',
                     shoe='boot', shoe_mat='staff_boot', sole='staff_sole', hand='bare', cuff='bg_black_d', brow=(.0, -.002), nose=1.02, beard=None),
    'f_burglar_1': dict(role='burglar', label='Burglar', outfit='burglar', var=1, body='broad', skin='staff_skin_a', hair='bg_mask', style='buzz', mask=True, glove='bg_glove',
                     top='bg_olive', top_d='bg_olive_d', sleeve=.01, pants='bg_denim', pants_d='bg_denim_d', waist='belt',
                     shoe='sneaker', shoe_mat='staff_boot', sole='staff_sole', stripe='bg_black_d', hand='bare', cuff='bg_olive_d', brow=(.002, .0), nose=1.1, beard=None),
    'f_burglar_2': dict(role='burglar', label='Burglar', outfit='burglar', var=2, body='heavy', skin='staff_skin_d', hair='bg_mask', style='buzz', mask=True, glove='bg_glove',
                     top='bg_navy', top_d='bg_navy_d', sleeve=.008, pants='bg_cargo', pants_d='bg_cargo_d', waist='elastic',
                     shoe='sneaker', shoe_mat='bg_black', sole='staff_sole', stripe='bg_navy_d', hand='bare', cuff='bg_navy_d', brow=(-.002, .002), nose=.96, beard=None),
    'f_guard_0': dict(role='guard', label='Guard', outfit='guard', var=0, hat='cap', body='broad', skin='staff_skin_a', hair='staff_hair_dk', style='crop',
                     top='ppl_sec', top_d='ppl_sec_d', sleeve=.005, pants='ppl_sec_d', pants_d='ppl_sec_v', waist='duty',
                     shoe='boot', shoe_mat='staff_boot', sole='staff_sole', hand='bare', cuff='ppl_sec', brow=(.001, -.003), nose=1.06, beard='stubble'),
    'f_guard_1': dict(role='guard', label='Guard', outfit='guard', var=1, hat='beret', body='fem', skin='ppl_skin_e', hair='staff_hair_bk', style='bun',
                     top='ppl_sec', top_d='ppl_sec_d', sleeve=.005, pants='ppl_sec_d', pants_d='ppl_sec_v', waist='duty',
                     shoe='boot', shoe_mat='staff_boot', sole='staff_sole', hand='bare', cuff='ppl_sec', brow=(-.003, .004), nose=.94, beard=None),
    'f_guard_2': dict(role='guard', label='Guard', outfit='guard', var=2, hat='cap', body='heavy', skin='staff_skin_c', hair='staff_hair_bk', style='buzz',
                     top='ppl_sec', top_d='ppl_sec_d', sleeve=.005, pants='ppl_sec_d', pants_d='ppl_sec_v', waist='duty',
                     shoe='boot', shoe_mat='staff_boot_br', sole='staff_sole', hand='bare', cuff='ppl_sec', brow=(.003, .0), nose=1.1, beard='full'),
}
JACKET_SKIRT = {   # Saum über der Hose (am Becken): Material, z unten, z oben, Abstand, Lücke vorn (rad), Bund
    'hoodie': ('top', .915, 1.06, .017, 0.0, ('top_d', .915, .955)),
    'leather': ('top', .965, 1.06, .019, .02, ('top_d', .965, .995)),
    'track': ('top', .94, 1.06, .017, .0, ('top_d', .94, .975)),
    'suit': ('top', .80, 1.06, .021, .2, None),
    'work': ('top', .89, 1.06, .022, .03, ('top_d', .89, .93)),
    'denim': ('top', .985, 1.06, .02, .03, ('top_d', .985, 1.03)),
    'clerk': ('ppl_puffer', .97, 1.06, .024, .03, ('ppl_puffer_d', .97, 1.0)),
    'burglar': ('top', .93, 1.06, .019, .02, ('top_d', .93, .965)),
}

def M_(F, k): return F[k] if k in F else k

# ---------------------------------------------------------------- Becken (hips)
def build_hips(f, F, r, B):
    P = B['PEL']; K = Part(f, 'hips', HIPS, r); o = F['outfit']; pants, pd = F['pants'], F['pants_d']
    K(solid(P, PEL_Z, 12, .79, 1.105), pants)
    K(patch(P, -PI / 2 - .05, -PI / 2 + .05, 2, .885, .975, 3, .003, lip=.004), pd)                        # Schlitz/Naht
    for s in (1, -1):
        if F['waist'] != 'elastic': K(sweep([P.ps(z, -PI / 2 + s * a, .003) for z, a in ((.972, .52), (.94, .68), (.905, .86), (.885, 1.02))], [.0035] * 4, n=5), pd)
        else: K(sweep([P.ps(z, (0 if s > 0 else PI) - s * .05, .003) for z in (.97, .93, .89)], [.003] * 3, n=4), pd)       # Seitennaht
        K(patch(P, PI / 2 - s * .46 - .2, PI / 2 - s * .46 + .2, 3, .875, .95, 2, .005, lip=.005), pants)    # Gesäßtaschen
        K(sweep([P.ps(.951, PI / 2 - s * .46 + u * .19, .006) for u in (-1, 0, 1)], [.003] * 3, n=4), pd)
    w = F['waist']
    if w == 'elastic':
        K(patch(P, -PI / 2, 3 * PI / 2, 16, .975, 1.03, 2, .008, closed=True), pd)                          # Gummibund + Kordel
        for s in (1, -1):
            a = P.ps(1.0, -PI / 2 + s * .07, .012)
            K(sweep([a, a + Vector((s * .006, -.01, -.04)), a + Vector((s * .01, -.008, -.09))], [.0035] * 3, n=4), 'staff_white')
            K(cy(.005, .016, a + Vector((s * .01, -.008, -.098)), seg=6), 'latch')
    elif w == 'duty':                                                                                      # Einsatzgürtel (ohne Waffe)
        K(patch(P, -PI / 2, 3 * PI / 2, 16, .955, 1.035, 2, .018, closed=True), 'ppl_vest_k')
        K(onsurf(P, .995, -PI / 2, .022, rb(.06, .012, .05)), 'ppl_badge', bev=(.004, 1))                    # Schnalle
        for a, sx, sz, m in ((-PI / 2 + .75, .06, .085, 'ppl_vest_k'), (-PI / 2 - .75, .055, .08, 'ppl_vest_k'), (-.25, .07, .1, 'ppl_vest_k'),
                             (-PI + .25, .05, .09, 'ppl_vest_k'), (PI / 2, .07, .07, 'ppl_vest_k')):
            K(onsurf(P, .985, a, .04, rb(sx, .04, sz)), m, bev=(.008, 1) if a == -.25 else None)                                    # Taschen, Handschellen-Etui
            K(onsurf(P, 1.02, a, .062, rb(sx + .004, .012, .03)), 'ppl_vest_k')
            K(onsurf(P, 1.017, a, .07, rb(.012, .004, .012)), 'latch')
        m = face_to(P.nrm(.97, -.62)); c = P.ps(.97, -.62, .03)                                              # Taschenlampe im Ring
        K(mv(xf(cy(.016, .2, (0, -.006, -.06), seg=8), m), c), 'rubber'); K(mv(xf(cy(.021, .05, (0, -.006, .055), seg=8), m), c), 'rubber')
        if o == 'guard':                                                                                   # Wachmann: Holster rechts, Schlüssel, Linse der Lampe
            K(mv(xf(cy(.017, .006, (0, -.006, .082), seg=8), m), c), 'lens')
            t = PI - .2; m = face_to(P.nrm(.95, t)); c = P.ps(.95, t, .045)
            K(mv(xf(rb(.05, .05, .17, (0, -.004, -.055)), m), c), 'ppl_sec_v', bev=(.008, 1))                # Holstertasche
            K(mv(xf(rb(.044, .042, .03, (0, -.004, -.15)), m), c), 'ppl_sec_v')                              # Mündungsende
            K(mv(xf(rb(.034, .03, .075, (0, -.01, .055), m=Matrix.Rotation(.22, 4, 'X')), m), c), 'staff_radio', bev=(.006, 1))   # Pistolengriff
            K(mv(xf(rb(.054, .056, .014, (0, -.004, .018)), m), c), 'latch', bev=(.003, 1))                 # Sicherungsriemen + Druckknopf
            K(mv(xf(cy(.007, .005, (0, -.033, .018), seg=6, m=Matrix.Rotation(PI / 2, 4, 'X')), m), c), 'gun_steel')
            K(mv(xf(rb(.06, .014, .06, (0, .03, .04)), m), c), 'ppl_sec_v')                                  # Gürtelschlaufe
    else:
        K(patch(P, -PI / 2, 3 * PI / 2, 20, .975, 1.025, 2, .010, closed=True), 'staff_belt')
        K(onsurf(P, 1.0, -PI / 2, .014, rb(.054, .010, .044)), 'latch', bev=(.004, 1))
        K(onsurf(P, 1.0, -PI / 2, .019, rb(.034, .006, .026)), 'staff_belt', bev=(.003, 1))
        for a in (-PI / 2 + .62, -PI / 2 - .62, -.15, -PI + .15, PI / 2):
            K(onsurf(P, 1.0, a, .015, rb(.014, .007, .058)), pants)
    sk = JACKET_SKIRT.get(o)
    if sk:                                                                                                 # Jacken-/Pullisaum über der Hose
        mat, z0, z1, off, gap, band = sk
        K(patch(P, -PI / 2 + gap, 3 * PI / 2 - gap, 16, z0, z1, 2, off, closed=(gap == 0)), M_(F, mat))
        if band: K(patch(P, -PI / 2 + gap, 3 * PI / 2 - gap, 16, band[1], band[2], 2, off + .004, closed=(gap == 0), lip=.004), M_(F, band[0]))
        if o == 'suit':
            for s in (1, -1): K(patch(P, -PI / 2 + s * .62 - .1, -PI / 2 + s * .62 + .1, 2, .9, .915, 2, off + .003, lip=.003), 'ppl_suit_d')   # Pattentaschen
        if o == 'work':
            for s in (1, -1):
                K(patch(P, -PI / 2 + s * .78 - .17, -PI / 2 + s * .78 + .17, 3, .925, 1.03, 3, off + .006, lip=.004), F['top'])
                K(sweep([P.ps(1.03 - u * .07, -PI / 2 + s * (.62 + u * .1), off + .008) for u in (0, .5, 1)], [.003] * 3, n=4), F['top_d'])
        if o == 'clerk':                                                                                   # Bistroschürze (unter der Weste)
            ro, ri = [], []
            for z in (.985, .9, .78, .62):
                ts = [-PI / 2 - .85 + 1.7 * i / 5 for i in range(6)]; zz = max(z, .86); fl = (.86 - z) / .24 if z < .86 else 0
                row = [P.ps(zz, t, .03) + Vector((P.nrm(zz, t).x * .03 * fl, -.07 * fl, z - zz)) for t in ts]
                ro.append(row); ri.append([p + Vector((0, .006, 0)) for p in row])
            K(sheet(ro, ri), 'ppl_apron', sharp=60)
            K(onsurf(P, .84, -PI / 2 + .25, .1, rb(.12, .008, .09)), 'ppl_apron')
    if o == 'hoodie':                                                                                      # Umhängetasche rechts
        t = -PI / 2 + .5; m = face_to(P.nrm(.9, t)); c = P.ps(.9, t, .062)
        K(mv(xf(rb(.2, .07, .15), m), c), 'ppl_bag', bev=(.02, 2))
        K(mv(xf(rb(.205, .074, .05, (0, -.002, .055)), m), c), 'rubber', bev=(.01, 1))
        K(mv(xf(rb(.17, .004, .012, (0, -.037, -.02)), m), c), 'staff_white')
        K(mv(xf(rb(.03, .006, .03, (0, -.04, .03)), m), c), 'latch', bev=(.004, 1))
    return K

# ---------------------------------------------------------------- Oberkörper (torso)
def zipper(K, T, z0, z1, off, mat='latch', pull=True, t=-PI / 2):
    K(patch(T, t - .025, t + .025, 2, z0, z1, 8, off, lip=.003), mat)
    if pull: K(onsurf(T, z1 - .03, t, off + .005, rb(.012, .006, .026)), 'latch', bev=(.003, 1))

def stand_collar(K, T, mat, off=.016, z0=1.40, z1=1.50, gap=.2):
    K(patch(T, -PI / 2 + gap, 3 * PI / 2 - gap, 14, z0, z1, 2, off), mat)

def police_text(K, T, z, t, off, size, mat, plate=None, pw=None):
    if plate: K(onsurf(T, z, t, off - .001, rb(pw, .004, size * 1.35)), plate, bev=(.004, 1))
    K(onsurf(T, z, t, off + .002, text_bm('POLICE', size, maxw=pw and pw * .9, fnt='din', res=1)), mat)

def word_text(K, T, z, t, off, size, mat, word, plate=None, pw=None, ph=None):
    """Schriftzug (Impact/DIN) flach auf die Fläche, optional auf einem Schild (Breite pw, Höhe ph)."""
    if plate: K(onsurf(T, z, t, off - .001, rb(pw, .004, ph or size * 1.35)), plate, bev=(.003, 1))
    K(onsurf(T, z, t, off + .002, text_bm(word, size, maxw=pw and pw * .88, fnt='din', res=1)), mat)

def build_torso(f, F, hips, B):
    T = B['TOR']; K = Part(f, 'torso', SPINE, hips); o = F['outfit']; top, td = F['top'], F['top_d']
    K(solid(T, TOR_Z, 12, .93, 1.47), top)
    if o == 'hoodie':
        K(torus(.075, .026, at=(0, .012, 1.452), seg=12, seg2=5, axis='Z'), top)                             # Kragen der aufgesetzten Kapuze
        K(patch(T, -PI / 2 - .55, -PI / 2 + .55, 6, 1.04, ftab([(0, 1.18), (.4, 1.18), (.55, 1.1)]), 3, .01, lip=.005), top)   # Bauchtasche
        for s in (1, -1): K(sweep([T.ps(z, -PI / 2 + s * a, .013) for z, a in ((1.045, .54), (1.1, .5), (1.17, .38))], [.003] * 3, n=4), td)
        K(sweep([T.ps(1.18, -PI / 2 + u * .38, .012) for u in (-1, 0, 1)], [.0025] * 3, n=4), td)
        for s in (1, -1):                                                                                  # Kordeln
            a = Vector((s * .035, -.072, 1.425))
            K(sweep([a, a + Vector((0, -.022, -.05)), a + Vector((s * .004, -.05, -.14))], [.0035] * 3, n=5), 'staff_white')
            K(cy(.0055, .02, a + Vector((s * .004, -.05, -.15)), seg=6), 'latch')
        K(onsurf(T, 1.30, -PI / 2 + .42, .004, rb(.06, .003, .04)), 'staff_white', bev=(.002, 1))           # kleines Logo
        K(onsurf(T, 1.30, -PI / 2 + .42, .006, rb(.035, .002, .012)), 'gun_red')
        st = [T.ps(1.385, -PI / 2 - .55, .02), T.ps(1.28, -PI / 2 - .1, .03), T.ps(1.16, -PI / 2 + .45, .03),   # Gurt der Umhängetasche
              T.ps(1.06, -PI / 2 + .62, .026), T.ps(.99, -PI / 2 + .6, .03)]
        K(sweep(st, [(.022, .004)] * len(st), n=4, ref=(0, -1, .3)), 'rubber')
        st = [T.ps(1.385, -PI / 2 - .55, .02), T.ps(1.36, PI / 2 + .6, .022), T.ps(1.2, PI / 2 - .1, .022), T.ps(1.05, .35, .02), T.ps(.99, .1, .03)]
        K(sweep(st, [(.022, .004)] * len(st), n=4, ref=(0, 1, .3)), 'rubber')
        K(onsurf(T, 1.24, -PI / 2 - .25, .033, rb(.03, .008, .04)), 'latch', bev=(.003, 1))
    if o == 'leather':
        K(torus(.055, .006, at=(0, .006, 1.462), seg=12, seg2=4, axis='Z'), 'staff_white')                   # T-Shirt
        K(patch(T, -PI / 2 - .2, -PI / 2 + .2, 3, 1.36, 1.448, 3, .003, lip=.003), 'staff_white')
        zp = [T.ps(z, -PI / 2 + a, .012) for z, a in ((1.03, .42), (1.12, .36), (1.22, .26), (1.30, .12), (1.36, -.05), (1.40, -.22))]
        K(sweep(zp, [.0045] * len(zp), n=5), 'gun_steel')                                                  # Schrägreißverschluss
        K(onsurf(T, 1.39, -PI / 2 - .2, .017, rb(.012, .006, .028)), 'gun_steel', bev=(.003, 1))
        for s in (1, -1):                                                                                  # Revers
            lo = ftab([(0, 1.30), (.6, 1.44)]) if s > 0 else ftab([(0, 1.33), (.6, 1.44)])
            K(patch(T, -PI / 2 + s * .08 - .26 * (s < 0), -PI / 2 + s * .08 + .26 * (s > 0) + .0001, 4, lo, 1.45, 3, .016, lip=.005), td)
            for zz in (1.33, 1.41): K(onsurf(T, zz, -PI / 2 + s * .5, .02, cy(.007, .006, seg=8, m=Matrix.Rotation(PI / 2, 4, 'X'))), 'gun_steel')
            K(sweep([T.ps(1.12 + u * .09, -PI / 2 + s * (.62 - u * .2), .013) for u in (0, .5, 1)], [.003] * 3, n=4), 'gun_steel')   # Taschenzipper
            K(rb(.1, .045, .012, (s * .13, 0, 1.438), m=Matrix.Rotation(s * .3, 4, 'Y')), td, bev=(.004, 1))        # Schulterklappe
            K(cy(.006, .006, (s * .09, 0, 1.452), seg=6), 'gun_steel')
        stand_collar(K, T, td, .017, 1.41, 1.50, .55)
        K(patch(T, -PI / 2, 3 * PI / 2, 22, 1.0, 1.04, 2, .016, closed=True), td)                           # Bund
        K(onsurf(T, 1.02, -PI / 2 + .9, .022, rb(.04, .008, .03)), 'gun_steel', bev=(.003, 1))
    if o == 'burglar':
        v = F.get('var', 0)
        zipper(K, T, 1.0, 1.44, .006, 'latch' if v != 2 else 'staff_white')
        stand_collar(K, T, td, .016, 1.40, 1.49, .3)
        for s in (1, -1):                                                                                    # Brusttaschen mit Patte + Zipper
            K(patch(T, -PI / 2 + s * .32 - .2, -PI / 2 + s * .32 + .2, 4, 1.24, 1.33, 2, .009, lip=.004), td)
            K(patch(T, -PI / 2 + s * .32 - .21, -PI / 2 + s * .32 + .21, 3, 1.315, 1.345, 2, .013, lip=.003), td)
            K(onsurf(T, 1.3, -PI / 2 + s * .32, .016, rb(.008, .004, .02)), 'latch', bev=(.002, 1))
        if v == 1:                                                                                           # Bomber: Rippbund, Ärmeltasche, Futter am Kragen
            K(patch(T, -PI / 2, 3 * PI / 2, 14, .97, 1.03, 2, .02, closed=True), td)
            K(patch(T, -PI / 2 - .12, -PI / 2 + .12, 2, 1.44, 1.47, 2, .016, lip=.003), 'bg_orange')
        else:
            K(patch(T, -PI / 2, 3 * PI / 2, 14, .99, 1.03, 2, .017, closed=True), td)
        if v == 2:
            for s in (1, -1): K(patch(T, s * 1.25 - .03, s * 1.25 + .03, 2, 1.0, 1.42, 3, .012, lip=.003), 'staff_white')   # Seitenstreifen der Trainingsjacke
        st = [T.ps(1.40, -PI / 2 + .55, .02), T.ps(1.28, -PI / 2 + .1, .03), T.ps(1.16, -PI / 2 - .45, .03), T.ps(1.06, -PI / 2 - .62, .026), T.ps(.99, -PI / 2 - .6, .03)]
        K(sweep(st, [(.026, .004)] * len(st), n=4, ref=(0, -1, .3)), 'rubber')                                # Gurt der Beutetasche (Brust schräg)
        st = [T.ps(1.40, -PI / 2 + .55, .02), T.ps(1.37, PI / 2 - .6, .022), T.ps(1.22, PI / 2 + .1, .022), T.ps(1.06, PI - .35, .02), T.ps(.99, PI - .1, .03)]
        K(sweep(st, [(.026, .004)] * len(st), n=4, ref=(0, 1, .3)), 'rubber')
        K(onsurf(T, 1.30, -PI / 2 + .3, .032, rb(.034, .01, .05)), 'latch', bev=(.003, 1))                     # Gurtschnalle
        K(onsurf(T, 1.18, PI / 2, .07, rb(.24, .12, .26)), 'rubber', bev=(.016, 1))                             # Rucksack für die Beute
        K(onsurf(T, 1.25, PI / 2, .135, rb(.2, .012, .1)), 'bg_black_d', bev=(.006, 1))                        # Außentasche
        K(onsurf(T, 1.31, PI / 2, .135, rb(.19, .006, .006)), 'latch')                                         # Reißverschluss
        for s in (1, -1): K(sweep([T.ps(1.42, PI / 2 + s * .5, .02), T.ps(1.32, PI / 2 + s * .55, .06), T.ps(1.12, PI / 2 + s * .55, .07)], [(.03, .006)] * 3, n=4, ref=(0, 1, 0)), 'rubber')
    if o == 'track':
        zipper(K, T, 1.0, 1.44, .006, 'staff_white')
        stand_collar(K, T, td, .015, 1.40, 1.50, .25)
        K(patch(T, -PI / 2 + .25, 3 * PI / 2 - .25, 18, 1.475, 1.49, 2, .018, lip=.003), 'staff_white')
        K(onsurf(T, 1.30, -PI / 2 + .45, .004, rb(.05, .003, .035)), 'staff_white', bev=(.002, 1))
        for s in (1, -1): K(patch(T, s * .0 + (0 if s > 0 else PI) - .05, (0 if s > 0 else PI) + .05, 2, 1.0, 1.36, 6, .004, lip=.003), 'staff_white')   # Seitenstreifen
        K(torus(.088, .006, at=(0, -.004, 1.43), seg=14, seg2=4, axis='Z'), 'gold')                           # Goldkette + Anhänger
        K(onsurf(T, 1.34, -PI / 2, .03, rb(.028, .006, .036)), 'gold', bev=(.004, 1))
    if o == 'suit':
        V = lambda t: 1.22 + abs(t + PI / 2) / .4 * .22
        K(patch(T, -PI / 2 - .4, -PI / 2 + .4, 6, V, 1.47, 4, .004, lip=.003), 'ppl_shirt_w')                 # Hemd im V
        K(torus(.054, .008, at=(0, .006, 1.46), seg=12, seg2=4, axis='Z'), 'ppl_shirt_w')
        for s in (1, -1):                                                                                  # Hemdkragen-Ecken
            K(ell(Vector((s * .03, -.05, 1.452)), (.022, .006, .016), 6, 3, Matrix.Rotation(-s * .5, 4, 'Y')), 'ppl_shirt_w')
        tie = [T.ps(z, -PI / 2, .008 + .004 * (1.44 - z) / .2) for z in (1.44, 1.38, 1.3, 1.24)]
        K(sweep(tie, [(.012, .003), (.016, .003), (.02, .003), (.022, .003)], n=4, ref=(0, -1, 0)), 'ppl_tie')   # Krawatte
        K(ell(Vector((0, -.062, 1.442)), (.014, .008, .012), 6, 3), 'ppl_tie')
        for s in (1, -1):                                                                                  # Revers
            pts = [T.ps(V(-PI / 2 + s * a), -PI / 2 + s * (a + .03), .012) for a in (.0, .12, .24, .34, .4)]
            pts = [pts[0] + Vector((0, 0, -.03))] + pts
            K(sweep(pts, [(.028, .004)] * len(pts), n=4, ref=(0, -1, 0)), 'ppl_suit_d')
        for zz in (1.08, 1.17): K(onsurf(T, zz, -PI / 2 + .03, .008, cy(.009, .005, seg=8, m=Matrix.Rotation(PI / 2, 4, 'X'))), 'ppl_suit_d')
        K(onsurf(T, 1.31, -PI / 2 + .55, .006, rb(.09, .004, .012)), 'ppl_suit_d', bev=(.002, 1))              # Brusttasche + Einstecktuch
        K(onsurf(T, 1.325, -PI / 2 + .55, .008, rb(.05, .004, .02, m=Matrix.Rotation(.2, 4, 'Y'))), 'ppl_shirt_w', bev=(.003, 1))
    if o == 'work':
        K(patch(T, -PI / 2 - .2, -PI / 2 + .2, 3, 1.37, 1.45, 2, .003, lip=.003), 'ppl_grey_h')               # Pulli am Hals
        hood = [Vector(p) for p in [(.08, -.03, 1.41), (.11, .02, 1.44), (.09, .08, 1.47), (.0, .118, 1.48)]]
        hood = hood + [mx(p) for p in reversed(hood[:-1])]
        K(sweep(hood, [(.028, .02), (.044, .032), (.052, .038), (.057, .042), (.052, .038), (.044, .032), (.028, .02)], n=8, ref=(0, 0, 1)), 'ppl_grey_h')
        K(patch(T, -PI / 2 + .22, 3 * PI / 2 - .22, 18, 1.40, 1.485, 2, .02), 'ppl_cord')                    # Cordkragen
        for k in range(5): K(sweep([T.ps(1.405, -PI / 2 + .3 + k * 1.0, .021), T.ps(1.48, -PI / 2 + .3 + k * .62, .021)], [.003] * 2, n=3), 'staff_hair_dk')
        K(patch(T, -PI / 2 - .04, -PI / 2 + .04, 2, 1.0, 1.42, 8, .012, lip=.003), F['top_d'])              # Knopfleiste
        for zz in (1.08, 1.18, 1.28, 1.38): K(onsurf(T, zz, -PI / 2, .015, cy(.008, .004, seg=8, m=Matrix.Rotation(PI / 2, 4, 'X'))), 'latch')
        for s in (1, -1):
            t = -PI / 2 + s * .5
            K(onsurf(T, 1.24, t, .011, rb(.095, .012, .11)), top, bev=(.004, 1))                               # Brusttaschen mit Klappe
            K(onsurf(T, 1.30, t, .018, rb(.1, .01, .04)), F['top_d'], bev=(.003, 1))
            K(onsurf(T, 1.295, t, .024, cy(.006, .004, seg=6, m=Matrix.Rotation(PI / 2, 4, 'X'))), 'latch')
        K(onsurf(T, 1.32, PI / 2, .006, rb(.09, .004, .05)), 'staff_patch', bev=(.002, 1))                  # Label hinten
    if o == 'denim':
        K(torus(.055, .006, at=(0, .006, 1.462), seg=12, seg2=4, axis='Z'), 'staff_white')
        K(patch(T, -PI / 2 - .22, -PI / 2 + .22, 3, 1.35, 1.45, 3, .003, lip=.003), 'staff_white')
        for s in (1, -1):
            K(patch(T, -PI / 2 + s * .14 - .05, -PI / 2 + s * .14 + .05, 2, 1.04, 1.36, 8, .011, lip=.003), F['top_d'])   # Knopfleisten
            t = -PI / 2 + s * .5
            K(sweep([T.ps(1.33, t + u * .5, .006) for u in (-.6, -.2, .2, .6)], [.003] * 4, n=4), F['top_d'])            # Passe
            K(onsurf(T, 1.24, t, .01, rb(.09, .012, .1)), top, bev=(.004, 1))
            K(onsurf(T, 1.29, t, .016, rb(.095, .01, .04, m=Matrix.Rotation(0, 4, 'Y'))), F['top_d'], bev=(.003, 1))
            K(onsurf(T, 1.282, t, .022, cy(.006, .004, seg=6, m=Matrix.Rotation(PI / 2, 4, 'X'))), 'ppl_copper')
            for zz in (1.07, 1.16, 1.25, 1.34): K(onsurf(T, zz, -PI / 2 + s * .14, .016, cy(.0065, .004, seg=6, m=Matrix.Rotation(PI / 2, 4, 'X'))), 'ppl_copper') if s > 0 else None
        K(sweep([T.ps(1.3, PI / 2 + u * .9, .006) for u in (-1, -.5, 0, .5, 1)], [.003] * 5, n=4), F['top_d'])
        for s in (1, -1): K(ell(T.ps(1.425, -PI / 2 + s * .42, .03), (.055, .03, .018), 6, 3, Matrix.Rotation(s * .55, 4, 'Y') @ Matrix.Rotation(.5, 4, 'X')), F['top_d'])   # Kragen
        K(patch(T, -PI / 2 + .5, 3 * PI / 2 - .5, 14, 1.42, 1.5, 2, .016), F['top_d'])
    if o == 'clerk':
        vz = ftab([(0, 1.30), (.25, 1.37), (.5, 1.43), (.75, 1.445), (PI, 1.45)])
        K(patch(T, -PI / 2, 3 * PI / 2, 16, 1.03, vz, 5, .02, closed=True), 'ppl_puffer')                   # Steppweste
        for z0 in (1.12, 1.22, 1.32):
            K(patch(T, -PI / 2, 3 * PI / 2, 16, z0, z0 + .008, 2, .0215, closed=True, lip=.003), 'ppl_puffer_d')
        zipper(K, T, 1.03, 1.30, .022, 'ppl_puffer_d')
        stand_collar(K, T, 'ppl_puffer', .024, 1.40, 1.47, 1.15)
        K(patch(T, -PI / 2 - .18, -PI / 2 + .18, 3, 1.34, 1.46, 3, .004, lip=.003), F['top'])                # Hemd + Kragen
        for s in (1, -1): K(ell(Vector((s * .036, -.052, 1.452)), (.026, .007, .018), 5, 3, Matrix.Rotation(-s * .5, 4, 'Y')), F['top'])
        K(onsurf(T, 1.24, -PI / 2 - .55, .025, rb(.075, .004, .028)), 'staff_white', bev=(.002, 1))          # Namensschild
        K(onsurf(T, 1.24, -PI / 2 - .55, .0275, rb(.05, .001, .007)), 'ppl_puffer_d')
        K(onsurf(T, 1.26, -PI / 2 + .55, .026, cy(.005, .07, seg=6)), 'staff_cutter')                        # Stift
    if o == 'cop':
        vest = F['vest']; hv = vest == 'ppl_vest_y'
        K(patch(T, -PI / 2 - .04, -PI / 2 + .04, 2, 1.0, 1.43, 8, .004, lip=.003), F['top_d'])               # Knopfleiste
        stand_collar(K, T, top, .012, 1.40, 1.49, .32)
        K(sweep([T.ps(z, -PI / 2, .008) for z in (1.44, 1.38, 1.32)], [(.011, .003), (.013, .003), (.014, .003)], n=4, ref=(0, -1, 0)), 'ppl_vest_k')  # Clip-Krawatte
        vz = ftab([(0, 1.32), (.3, 1.36), (.5, 1.425), (.7, 1.44), (PI, 1.445)])
        K(patch(T, -PI / 2, 3 * PI / 2, 14, 1.03, vz, 4, .022, closed=True), vest)                          # Schutzweste
        for s in (1, -1):
            K(onsurf(T, 1.1, -PI / 2 + s * .55, .028, rb(.08, .03, .09)), vest, bev=(.006, 1))              # Taschen
            K(onsurf(T, 1.15, -PI / 2 + s * .55, .044, rb(.085, .01, .025)), vest)
            K(onsurf(T, 1.2, s * .0 + (0 if s > 0 else PI), .024, rb(.06, .004, .14)), 'ppl_vest_k')       # Klettverschluss seitlich
        if hv:
            for z0 in (1.08, 1.17):
                K(patch(T, -PI / 2, 3 * PI / 2, 10, z0, z0 + .03, 2, .0245, closed=True, lip=.004), 'staff_reflect')
        police_text(K, T, 1.26, PI / 2, .027, .055, 'ppl_vest_y' if not hv else 'ppl_cop_d', None, .24)       # POLICE hinten
        K(onsurf(T, 1.31, -PI / 2 + .45, .03, rb(.04, .006, .05)), 'ppl_badge', bev=(.005, 1))              # Abzeichen
        c = T.ps(1.34, -PI / 2 + .35, .032); m = face_to(T.nrm(1.34, -PI / 2 + .35))                        # Funkgerät + Spiralkabel
        K(mv(xf(rb(.05, .03, .085), m), c), 'staff_radio', bev=(.006, 1))
        K(mv(xf(cy(.005, .05, (.015, 0, .065), seg=6), m), c), 'rubber')
        K(mv(xf(rb(.036, .004, .04, (0, -.016, .01)), m), c), 'staff_pants_d')
        sp = [c + Vector((-.01, -.01, -.04)), c + Vector((.02, -.03, -.08)), T.ps(1.42, -.35, .03), T.ps(1.445, .05, .02)]
        K(sweep(sp, [.006] * len(sp), n=4), 'rubber')
        K(onsurf(T, 1.43, -.2, .035, rb(.04, .025, .05)), 'staff_radio')                     # Schultermikro
    if o == 'guard':
        v, vs, vw = F.get('var', 0), 'ppl_sec_v', 'ppl_sec_w'
        K(patch(T, -PI / 2 - .04, -PI / 2 + .04, 2, 1.0, 1.43, 8, .004, lip=.003), td)                      # Knopfleiste
        stand_collar(K, T, top, .012, 1.40, 1.49, .3)
        for s in (1, -1): K(ell(Vector((s * .038, -.056, 1.458)), (.03, .008, .02), 5, 3, Matrix.Rotation(-s * .55, 4, 'Y')), top)   # Kragenecken
        vz = ftab([(0, 1.33), (.3, 1.36), (.5, 1.425), (.7, 1.44), (PI, 1.445)])                         # Plattenträger: Front/Rücken + Schultergurte
        K(patch(T, -PI / 2, 3 * PI / 2, 16, 1.0, vz, 7, .028, closed=True), vs)
        K(patch(T, -PI / 2, 3 * PI / 2, 16, 1.0, 1.02, 2, .03, closed=True, lip=.004), vw)                 # Saumband
        for z0 in (1.09, 1.15):                                                                              # MOLLE-Schlaufen vorn und hinten
            for c0 in (-PI / 2, PI / 2):
                K(patch(T, c0 - .62, c0 + .62, 6, z0, z0 + .024, 2, .03, lip=.003), vw)
        for s in (1, -1):
            K(patch(T, s * .0 + (0 if s > 0 else PI) - .2, (0 if s > 0 else PI) + .2, 3, 1.02, 1.26, 3, .031, lip=.004), vw)   # Seitenteile (Kummerbund)
            K(onsurf(T, 1.1, -PI / 2 + s * .62, .046, rb(.07, .036, .095)), vs, bev=(.008, 1))              # Magazin-/Handschuhtaschen
            K(onsurf(T, 1.16, -PI / 2 + s * .62, .066, rb(.074, .01, .025)), vw, bev=(.003, 1))
            K(onsurf(T, 1.155, -PI / 2 + s * .62, .072, rb(.014, .004, .014)), 'latch')
        word_text(K, T, 1.27, PI / 2, .031, .06, 'ppl_sec_t', 'SECURITY', None, .3)                         # SECURITY hinten (groß)
        word_text(K, T, 1.215, -PI / 2, .031, .026, 'ppl_sec_t', 'SECURITY', vw, .16, .04)                  # SECURITY vorn auf dem Klettschild
        K(onsurf(T, 1.31, -PI / 2 - .42, .03, rb(.055, .004, .075)), 'staff_white', bev=(.003, 1))          # Dienstausweis am Clip (rechts)
        K(onsurf(T, 1.315, -PI / 2 - .42, .033, rb(.04, .002, .028)), 'ppl_sec_d')
        K(onsurf(T, 1.282, -PI / 2 - .42, .033, rb(.045, .002, .008)), 'gun_red')
        K(onsurf(T, 1.355, -PI / 2 - .42, .034, rb(.016, .006, .02)), 'latch', bev=(.002, 1))
        c = T.ps(1.385, -PI / 2 + .42, .044); m = face_to(T.nrm(1.385, -PI / 2 + .42))                    # Funkgerät am Schultergurt links + Spiralkabel
        K(mv(xf(rb(.052, .032, .09), m), c), 'staff_radio', bev=(.006, 1))
        K(mv(xf(cy(.005, .055, (.016, 0, .07), seg=6), m), c), 'rubber')
        K(mv(xf(rb(.038, .004, .042, (0, -.017, .012)), m), c), 'staff_pants_d')
        K(mv(xf(cy(.006, .004, (-.014, -.018, -.03), seg=6, m=Matrix.Rotation(PI / 2, 4, 'X')), m), c), 'gun_red')
        sp = [c + Vector((-.012, -.012, -.045)), c + Vector((.01, -.03, -.085)), T.ps(1.38, -.6, .034), T.ps(1.43, -.2, .034), T.ps(1.448, .1, .024)]
        K(sweep(sp, [.006] * len(sp), n=4), 'rubber')
        K(onsurf(T, 1.438, -.22, .036, rb(.042, .026, .055)), 'staff_radio', bev=(.006, 1))                # Schultermikro mit Taste
        K(onsurf(T, 1.438, -.22, .062, rb(.018, .006, .018)), 'gun_red')
        K(onsurf(T, 1.33, PI / 2, .037, rb(.12, .02, .06)), vs, bev=(.006, 1))                              # Tragegriff hinten
        if v == 1: K(onsurf(T, 1.30, -PI / 2 + .5, .032, rb(.016, .006, .09)), 'staff_cutter')               # Kugelschreiber
    return K

# ---------------------------------------------------------------- Kopf (head)
HL.update({
    'buzz':  [(0, 1.714), (.5, 1.705), (.9, 1.684), (1.08, 1.635), (1.25, 1.635), (1.36, 1.676), (1.8, 1.676), (2.05, 1.63), (2.5, 1.592), (PI, 1.58)],
    'slick': [(0, 1.716), (.5, 1.708), (.9, 1.684), (1.08, 1.625), (1.25, 1.625), (1.36, 1.672), (1.8, 1.672), (2.05, 1.63), (2.5, 1.59), (PI, 1.578)],
    'bun':   [(0, 1.712), (.5, 1.703), (.9, 1.68), (1.08, 1.62), (1.25, 1.62), (1.36, 1.672), (1.8, 1.672), (2.05, 1.625), (2.5, 1.588), (PI, 1.575)],
})
BEARD_STUB = [(0, 1.538), (.3, 1.545), (.55, 1.568), (.85, 1.598), (1.1, 1.626), (1.4, 1.642)]

def glasses(K, frame, lens, dark=False):
    for s in (1, -1):
        te = -PI / 2 + s * .40; n = HEAD.nrm(1.645, te); c = HEAD.ps(1.645, te, .022 if dark else .02)
        m = face_to(n)
        if dark:
            K(mv(xf(ell(Vector(), (.027, .006, .019), 8, 3), m), c), 'ppl_shades')
            K(mv(xf(torus(.027, .0028, seg=10, seg2=3, axis='Y'), m @ Matrix.Diagonal((1, 1, .72, 1))), c), frame)
        else:
            K(mv(xf(torus(.022, .0024, seg=8, seg2=3, axis='Y'), m @ Matrix.Diagonal((1, 1, .78, 1))), c), frame)
            K(mv(xf(cy(.021, .002, seg=10, m=Matrix.Rotation(PI / 2, 4, 'X') @ Matrix.Diagonal((1, .78, 1, 1))), m), c), lens)
        ea = HEAD.pt(1.648, 0 if s > 0 else PI)
        K(sweep([HEAD.ps(1.648, -PI / 2 + s * .66, .018 if dark else .016), ea + Vector((s * .012, -.02, 0)), ea + Vector((s * .012, .012, -.008))], [.003] * 3, n=4), frame)
    K(sweep([HEAD.ps(1.652, -PI / 2 + u * .14, .026 if dark else .024) for u in (-1, 0, 1)], [.003] * 3, n=4), frame)

def balaclava(K, F):
    """Sturmhaube: ganzer Kopf + Hals im Strick, vorn ein Augenschlitz (z 1.624…1.668), Wölbungen über Nase, Mund, Ohren; Rippenbund am Hals."""
    m, md, off = 'bg_mask', 'bg_mask_d', .011
    K(patch(NECKP, -PI / 2, 3 * PI / 2, 8, 1.41, 1.53, 2, off + .004, closed=True), m)                                     # Hals
    K(patch(NECKP, -PI / 2, 3 * PI / 2, 8, 1.41, 1.44, 2, off + .008, closed=True), md)                                    # Rippenbund
    K(patch(HEAD, -PI / 2, 3 * PI / 2, 12, 1.505, 1.624, 3, off, closed=True), m)                                         # unten bis unter die Augen
    K(patch(HEAD, -PI / 2 + .66, 3 * PI / 2 - .66, 12, 1.62, 1.672, 2, off), m)                                          # seitlich/hinten auf Augenhöhe
    K(patch(HEAD, -PI / 2, 3 * PI / 2, 14, 1.668, 1.783, 3, off, closed=True, pole=HEAD_TOP), m)                           # oben (Kappe)
    for z in (1.622, 1.67):                                                                                              # Schlitzkanten (gesäumt)
        K(sweep([HEAD.ps(z, -PI / 2 + u * .66, off + .002) for u in (-1, -.5, 0, .5, 1)], [.0045] * 5, n=4), md)
    K(ell(HEAD.ps(1.607, -PI / 2, .006), (.017, .016, .024), 6, 4, Matrix.Rotation(.25, 4, 'X')), m)                     # Nase
    K(ell(HEAD.ps(1.566, -PI / 2, .004), (.026, .008, .011), 6, 3), m)                                                     # Mund
    for k in range(3): K(cy(.0035, .004, HEAD.ps(1.566, -PI / 2 + (k - 1) * .09, off + .004), seg=6, m=Matrix.Rotation(PI / 2, 4, 'X')), md)   # Atemlöcher
    for s in (1, -1):
        ea = HEAD.pt(1.632, 0 if s > 0 else PI)
        K(ell(ea + Vector((s * .012, .004, 0)), (.016, .03, .04), 6, 4, Matrix.Rotation(-.12, 4, 'X')), m)                 # Ohren unter dem Strick
    for k in range(3):                                                                                                   # Strickrippen am Hinterkopf
        t = PI / 2 + (k - 1) * .35
        K(sweep([HEAD.ps(z, t, off + .002) for z in (1.53, 1.6, 1.68, 1.74)], [.0022] * 4, n=3), md)
    return HEAD_TOP + off

def build_head(f, F, torso):
    K = Part(f, 'head', NECK, torso); skin = F['skin']; hair = F['hair']; st = F['style']; o = F['outfit']
    K(solid(NECKP, [1.40, 1.47, 1.53, 1.60], 8, 1.395, 1.605), skin)
    K(solid(HEAD, HEAD_Z, 16, Vector((0, -.03, 1.493)), HEAD_TOP), skin)
    for s in (1, -1):
        te = -PI / 2 + s * .40
        m = Matrix.Rotation(te + PI / 2, 4, 'Z')
        e = HEAD.ps(1.645, te, -.0015)
        K(ell(e, (.0125, .009, .0165), 8, 4, m), 'staff_eye')
        K(ell(e + (m @ Vector((-s * .0035, -.0085, .0055))), (.0036, .002, .0036), 5, 3), 'staff_eye_w')
        if F.get('mask'): continue                                                                         # unter der Sturmhaube: keine Brauen/Ohren
        bs, bt = F['brow']
        pts = [HEAD.ps(1.681 + .0045 * (1 - u * u) + bt * u + bs, -PI / 2 + s * (.40 + u * .16), .003) for u in (-1, -.35, .35, 1)]
        K(sweep(pts, [(.0045, .0035), (.0062, .004), (.0058, .004), (.004, .003)], n=5, ref=(0, 0, 1)), hair if st != 'bald' else 'staff_hair_bk')
        ea = HEAD.pt(1.632, 0 if s > 0 else PI)
        K(ell(ea + Vector((s * .004, .004, 0)), (.012, .024, .034), 6, 4, Matrix.Rotation(-.12, 4, 'X')), skin)
        if f in ('f_cust_1', 'f_cust_2'): K(ell(ea + Vector((s * .008, -.004, -.034)), (.0045, .0045, .0045), 5, 3), 'gold')
    ns = F['nose']
    if not F.get('mask'): K(ell(HEAD.ps(1.613, -PI / 2, .002), (.0145 * ns, .02, .026 * ns), 8, 5, Matrix.Rotation(.25, 4, 'X')), skin)
    if not F.get('mask'): K(ell(HEAD.ps(1.598, -PI / 2, .014 * ns), (.0135 * ns, .012, .0115), 6, 4), skin)
    if not F.get('mask'): K(sweep([HEAD.ps(1.566 + .004 * u * u, -PI / 2 + u * .22, .001) for u in (-1, -.5, 0, .5, 1)], [.0028, .0034, .0036, .0034, .0028], n=6), 'staff_lip')
    top_z = HEAD_TOP
    # Frisur
    if F.get('mask'): top_z = balaclava(K, F)
    elif st == 'bald':
        K(patch(HEAD, PI / 2 - 1.75, PI / 2 + 1.75, 12, ftab([(0, 1.578), (1.5, 1.6), (PI, 1.62)]), ftab([(0, 1.6), (1.5, 1.63), (PI, 1.645)]), 2, .004), hair)
        top_z = HEAD_TOP + .002
    else:
        hoff = {'crop': .011, 'part': .016, 'long': .015, 'short': .009, 'buzz': .007, 'slick': .012, 'bun': .01}[st]
        covered = o in ('hoodie', 'denim', 'cop') or (o == 'guard' and F.get('hat') == 'cap')                                                          # unter Kapuze/Mütze: einfache Kappe
        K(patch(HEAD, -PI / 2, 3 * PI / 2, 12 if covered else 16, ftab(HL[st]), 1.783, 2 if covered or st == 'buzz' else 4, hoff, closed=True, pole=HEAD_TOP, lip=.007), hair)
        top_z = HEAD_TOP + hoff
    if st == 'slick' and not F.get('mask'):                                                                # zurückgekämmt, Tolle
        K(ell(Vector((0, -.035, 1.775)), (.07, .07, .028), 8, 4, Matrix.Rotation(.3, 4, 'X')), hair)
        for k in range(5): K(sweep([HEAD.ps(1.73, -PI / 2 + (k - 2) * .3, .03), HEAD.ps(1.765, -PI / 2 + (k - 2) * .25 + PI * .25, .03), HEAD.ps(1.72, PI / 2 + (k - 2) * .2, .025)], [.006, .005, .003], n=4), hair)
        top_z = HEAD_TOP + .028
    if st == 'long':                                                                                       # lange Haare unter der Mütze
        K(ell(Vector((0, .065, 1.56)), (.095, .05, .1), 8, 5), hair)
        for s in (1, -1):
            K(sweep([HEAD.ps(z, PI / 2 - s * a, .02) + Vector((0, 0, 0)) for z, a in ((1.66, 1.2), (1.6, 1.15), (1.52, 1.05))] + [Vector((s * .1, .04, 1.44)), Vector((s * .12, .05, 1.39))],
                    [.022, .024, .026, .022, .01], n=5), hair)
            K(sweep([HEAD.ps(1.66, -PI / 2 + s * .9, .016), HEAD.ps(1.6, -PI / 2 + s * 1.0, .016), HEAD.ps(1.54, -PI / 2 + s * 1.1, .012)], [.015, .013, .006], n=5), hair)
    if st == 'bun':
        K(ell(Vector((0, .1, 1.66)), (.04, .036, .038), 6, 4), hair)
        K(torus(.028, .006, at=(0, .075, 1.665), seg=6, seg2=3, axis='Y'), 'ppl_cop_d')
    if st == 'crop' and o != 'hoodie' and not F.get('mask'):
        K(ell(Vector((.01, -.055, 1.768)), (.05, .036, .014), 6, 4, Matrix.Rotation(-.35, 4, 'X')), hair)
    # Bart
    b = F['beard']
    if b == 'stubble': K(patch(HEAD, -PI / 2 - 1.35, -PI / 2 + 1.35, 12, 1.50, ftab(BEARD_STUB), 3, .003), hair)
    if b == 'goatee':
        K(patch(HEAD, -PI / 2 - .38, -PI / 2 + .38, 4, 1.505, 1.556, 2, .007), hair)
        K(sweep([HEAD.ps(1.582 - .006 * abs(u) ** 1.4, -PI / 2 + u * .26, .004) for u in (-1, -.5, 0, .5, 1)], [(.0035, .003), (.005, .004), (.0055, .004), (.005, .004), (.0035, .003)], n=5, ref=(0, 0, 1)), hair)
        for s in (1, -1): K(sweep([HEAD.ps(z, -PI / 2 + s * .26, .006) for z in (1.582, 1.565, 1.545)], [.004] * 3, n=4), hair)
    if b == 'full':
        K(patch(HEAD, -PI / 2 - 1.35, -PI / 2 + 1.35, 12, 1.50, ftab(BEARD_TOP), 3, .022), hair)
        K(ell(Vector((0, -.07, 1.505)), (.055, .04, .042), 6, 4), hair)
        K(sweep([HEAD.ps(1.584 - .016 * abs(u) ** 1.5, -PI / 2 + u * .33, .009) for u in (-1, -.6, -.2, .2, .6, 1)],
                [(.006, .005), (.01, .007), (.011, .008), (.011, .008), (.01, .007), (.006, .005)], n=6, ref=(0, 0, 1)), hair)
    if b == 'mustache':
        K(sweep([HEAD.ps(1.584 - .014 * abs(u) ** 1.6, -PI / 2 + u * .34, .006) for u in (-1, -.6, -.2, .2, .6, 1)],
                [(.005, .004), (.009, .006), (.01, .007), (.01, .007), (.009, .006), (.005, .004)], n=6, ref=(0, 0, 1)), hair)
    # Brillen, Kopfbedeckungen
    if o == 'suit': glasses(K, 'ppl_shades', None, dark=True)
    if o == 'clerk':
        glasses(K, 'staff_radio', 'glass')
        ea = HEAD.pt(1.67, 0)
        K(cy(.0045, .11, ea + Vector((.012, -.01, .0)), seg=6, m=Matrix.Rotation(1.25, 4, 'X')), 'staff_cutter')   # Bleistift hinterm Ohr
    if o == 'hoodie':                                                                                      # Kapuze auf
        zl = ftab([(0, 1.708), (.42, 1.695), (.72, 1.615), (.92, 1.53), (1.15, 1.49), (PI, 1.485)])
        K(patch(HEAD, -PI / 2, 3 * PI / 2, 22, zl, 1.783, 6, .032, closed=True, pole=HEAD_TOP, lip=.01), F['top'])
        rim = [HEAD.ps(zl(-PI / 2 + u * 1.15), -PI / 2 + u * 1.15, .03) for u in (-1, -.8, -.6, -.4, -.2, 0, .2, .4, .6, .8, 1)]
        K(sweep(rim, [.013] * len(rim), n=6), F['top_d'])
        K(sweep([HEAD.ps(z, PI / 2, .045) for z in (1.74, 1.66, 1.56)], [.004] * 3, n=3), F['top_d'])       # Naht hinten
        top_z = HEAD_TOP + .034
    if o == 'denim':                                                                                       # Strickmütze
        bz = ftab([(0, 1.708), (1.2, 1.69), (PI, 1.655)])
        K(patch(HEAD, -PI / 2, 3 * PI / 2, 16, bz, 1.783, 4, .024, closed=True, pole=HEAD_TOP + .02, lip=.006), 'ppl_beanie')
        K(patch(HEAD, -PI / 2, 3 * PI / 2, 16, bz, lambda t: bz(t) + .045, 2, .032, closed=True, lip=.006), 'ppl_beanie_d')
        for k in range(6):
            t = -PI / 2 + 2 * PI * k / 6
            K(sweep([HEAD.ps(bz(t) + .05, t, .025), HEAD.ps(1.74, t, .024)], [.0035] * 2, n=3), 'ppl_beanie_d')
        K(ell(Vector((0, .0, HEAD_TOP + .04)), (.03, .03, .022), 6, 4), 'ppl_beanie')
        top_z = HEAD_TOP + .058
    if o == 'cop':                                                                                         # Schirmmütze
        cz = ftab([(0, 1.70), (1.4, 1.68), (PI, 1.645)])
        rings, base = [], []
        for k, (dz, sc, off) in enumerate(((0, 1.0, .02), (.04, 1.02, .026), (.085, 1.2, .04), (.1, 1.18, .04))):
            ring = []
            for i in range(16):
                t = -PI / 2 + 2 * PI * i / 16; p = HEAD.ps(cz(t) + dz, t, off); ring.append(Vector((p.x * sc, (p.y + .01) * sc - .01 - .012 * (k >= 2), p.z + (.01 if k >= 2 and math.sin(t) < 0 else 0))))
            rings.append(ring)
        K(loft_rings(rings, None, Vector((0, -.012, HEAD_TOP + .065))), 'ppl_cop_d')
        K(loft_rings([[p + Vector((0, 0, -.004)) for p in rings[0]], [p * 1.0 for p in rings[1]]]), 'ppl_vest_k')
        for i in range(5):                                                                                 # Karoband
            t = -PI / 2 - .6 + 1.2 * i / 4
            K(onsurf(HEAD, cz(t) + .011 + (.012 if i % 2 else 0), t, .03, rb(.018, .003, .011)), 'ppl_check')
        K(onsurf(HEAD, cz(-PI / 2) + .06, -PI / 2, .055, rb(.03, .006, .036, m=Matrix.Rotation(-.25, 4, 'X'))), 'ppl_badge', bev=(.004, 1))
        ro, ri = [], []                                                                                    # Schirm
        us = [-1 + 2 * i / 8 for i in range(9)]
        for k, fr in enumerate((0, .5, 1)):
            row = []
            for u in us:
                t = -PI / 2 + u * .9; base_ = HEAD.ps(cz(t) + .002, t, .022)
                d = HEAD.nrm(cz(t), t); d = Vector((d.x, d.y, 0)).normalized()
                L = .062 * (1 - u * u) ** .55 + .004
                row.append(base_ + d * L * fr + Vector((0, 0, -.024 * fr)))
            ro.append(row); ri.append([p + Vector((0, 0, -.006)) for p in row])
        K(sheet(ro, ri), 'ppl_visor', sharp=50)
        top_z = HEAD_TOP + .07
    if o == 'guard' and F.get('hat') == 'cap':                                                            # Baseballkappe mit SECURITY
        cz = ftab([(0, 1.705), (1.3, 1.688), (PI, 1.652)])
        K(patch(HEAD, -PI / 2, 3 * PI / 2, 16, cz, 1.783, 4, .024, closed=True, pole=HEAD_TOP + .008, lip=.006), 'ppl_sec_v')
        K(patch(HEAD, -PI / 2, 3 * PI / 2, 16, cz, lambda t: cz(t) + .012, 2, .027, closed=True, lip=.004), 'ppl_sec_w')     # Schweißband-Kante
        for k in range(6):                                                                                 # Nähte der sechs Bahnen
            t = -PI / 2 + 2 * PI * k / 6
            K(sweep([HEAD.ps(cz(t) + .014, t, .025), HEAD.ps(1.745, t, .025), HEAD.ps(1.775, t, .02)], [.0028] * 3, n=3), 'ppl_sec_w')
        K(ell(Vector((0, 0, HEAD_TOP + .03)), (.011, .011, .005), 6, 3), 'ppl_sec_w')                           # Knopf
        for s in (1, -1): K(onsurf(HEAD, 1.738, -PI / 2 + s * 1.05, .026, cy(.004, .004, seg=6, m=Matrix.Rotation(PI / 2, 4, 'X'))), 'latch')   # Luftlöcher
        K(onsurf(HEAD, 1.73, -PI / 2, .03, rb(.07, .003, .024)), 'ppl_sec_t', bev=(.003, 1))               # Stickerei-Schild (weiß, Goldstreifen)
        K(onsurf(HEAD, 1.73, -PI / 2, .032, rb(.06, .002, .006)), 'ppl_sec_y')
        K(onsurf(HEAD, cz(PI / 2) + .02, PI / 2, .026, rb(.05, .006, .016)), 'ppl_sec_w', bev=(.003, 1))     # Verschluss hinten
        ro, ri = [], []                                                                                    # Schirm (vorgebogen)
        us = [-1 + 2 * i / 8 for i in range(9)]
        for k, fr in enumerate((0, .5, 1)):
            row = []
            for u in us:
                t = -PI / 2 + u * .95; base_ = HEAD.ps(cz(t) + .003, t, .024)
                d = HEAD.nrm(cz(t), t); d = Vector((d.x, d.y, 0)).normalized()
                L = .074 * (1 - u * u) ** .5 + .004
                row.append(base_ + d * L * fr + Vector((0, 0, -.016 * fr - .008 * fr * fr * (1 - abs(u)))))
            ro.append(row); ri.append([p + Vector((0, 0, -.007)) for p in row])
        K(sheet(ro, ri), 'ppl_sec_v', sharp=50)
        K(sweep([r_ + Vector((0, 0, -.0035)) for r_ in ro[2][1:-1]], [.0035] * 7, n=4), 'ppl_sec_w')        # Schirmkante
        top_z = HEAD_TOP + .032
    if o == 'guard' and F.get('hat') == 'beret':                                                          # Barett (nach links gezogen) mit Abzeichen rechts
        bz = ftab([(0, 1.712), (1.4, 1.70), (PI, 1.678)])
        K(patch(HEAD, -PI / 2, 3 * PI / 2, 18, bz, lambda t: bz(t) + .018, 2, .016, closed=True, lip=.004), 'ppl_beret_d')   # Lederband
        K(patch(HEAD, -PI / 2, 3 * PI / 2, 16, lambda t: bz(t) + .012, 1.783, 3, .02, closed=True, pole=HEAD_TOP + .012, lip=.005), 'ppl_beret')   # Krone über dem Kopf
        K(ell(Vector((.04, .012, HEAD_TOP - .004)), (.118, .114, .03), 14, 5, Matrix.Rotation(.24, 4, 'Y')), 'ppl_beret')   # Stoff nach links gezogen
        K(ell(Vector((.0, .0, HEAD_TOP + .012)), (.008, .008, .006), 6, 3), 'ppl_beret_d')                    # Zipfel
        c = HEAD.ps(bz(-PI / 2 - .55) + .045, -PI / 2 - .55, .03); m = face_to(HEAD.nrm(bz(-PI / 2 - .55) + .04, -PI / 2 - .55))
        K(mv(xf(rb(.034, .006, .04), m), c), 'ppl_sec_y', bev=(.006, 1))                                 # Abzeichen (Schild)
        K(mv(xf(rb(.02, .004, .022, (0, -.004, .002)), m), c), 'ppl_sec_v')
        for s in (1, -1): K(sweep([HEAD.ps(bz(PI / 2) + .004, PI / 2 + s * .04, .02), HEAD.ps(bz(PI / 2) - .03, PI / 2 + s * .07, .022)], [.002] * 2, n=3), 'ppl_beret_d')   # Bandenden
        top_z = HEAD_TOP + .03
    K.top_z = top_z
    return K

# ---------------------------------------------------------------- Arme
def build_arm(f, F, torso, s, B):
    U = B['UPPER']; sfx = 'l' if s > 0 else 'r'; pv = SH if s > 0 else mx(SH)
    K = Part(f, 'arm_' + sfx, pv, torso); S = Side(K, s, M_UP); o = F['outfit']; e = F['sleeve']
    S(solid(U, UPPER_Z, 8, -.33, .056, off=e), F['top'])
    if o == 'track':
        for dt in (-.16, 0, .16): S(patch(U, dt - .045, dt + .045, 2, -.32, .03, 3, e + .003, lip=.003), 'staff_white')
    if o == 'cop':
        S(patch(U, -.4, .4, 4, -.13, -.05, 2, e + .004, lip=.004), 'ppl_cop_d')                              # Ärmelabzeichen
        S(rb(.1, .045, .012, (-.02, 0, .05)), 'ppl_cop_d', bev=(.004, 1))                                     # Schulterklappe
    if o == 'guard':
        S(rb(.1, .046, .012, (-.02, 0, .05)), F['top_d'], bev=(.004, 1))                                     # Schulterklappe + Knopf
        S(cy(.006, .005, (.02, 0, .058), seg=6), 'ppl_badge')
        S(onsurf(U, -.09, 0, e + .003, rb(.07, .004, .08)), 'ppl_sec_v', bev=(.01, 1))                    # Ärmelabzeichen (Schild)
        S(onsurf(U, -.09, 0, e + .006, rb(.05, .003, .012)), 'ppl_sec_y')
        S(onsurf(U, -.113, 0, e + .006, rb(.032, .003, .012)), 'ppl_sec_y')
    if o == 'denim' or o == 'work':
        S(patch(U, PI / 2 - .04, PI / 2 + .04, 2, -.3, .02, 6, e + .002, lip=.003), F['top_d'])              # Naht hinten
    if o == 'leather':
        S(sweep([U.ps(z, -.2, e + .003) for z in (-.08, -.02, .03)], [.0025] * 3, n=4), 'gun_steel')
    return K

def build_forearm(f, F, arm, s, B):
    Fo = B['FORE']; sfx = 'l' if s > 0 else 'r'; pv = ELB if s > 0 else mx(ELB)
    K = Part(f, 'forearm_' + sfx, pv, arm); S = Side(K, s, M_FO); o = F['outfit']; e = F['sleeve']; skin = F['skin']
    if F['hand'] == 'rolled':
        S(solid(Fo, FORE_Z, 8, None, .05, off=0), skin)
        S(solid(Fo, [-.05, 0, .018, .036], 8, None, .05, off=e + .003), F['top'])
        S(torus(.05, .013, at=(0, 0, -.048), seg=8, seg2=4, axis='Z'), F['top'])
    else:
        S(solid(Fo, FORE_Z, 8, None, .05, off=e), F['top'])
        S(solid(Prof([(-.245, .033, .031, .031, 0, 0), (-.235, .036, .035, .035, 0, 0), (-.20, .039, .038, .038, 0, 0), (-.19, .036, .035, .035, 0, 0)]),
                [-.245, -.235, -.20, -.19], 8, off=e), F['cuff'])
        if o == 'suit':                                                                                   # Hemdmanschette schaut heraus
            S(solid(Prof([(-.262, .027, .026, .026, 0, 0), (-.24, .03, .029, .029, 0, 0)]), [-.262, -.24], 8, off=e), 'ppl_shirt_w')
            for k in range(3): S(cy(.0045, .004, (.03 + e, -.012 + k * .011, -.225), seg=6, m=Matrix.Rotation(PI / 2, 4, 'Y')), 'ppl_suit_d')
    if o == 'track':
        for dt in (-.16, 0, .16): S(patch(Fo, dt - .045, dt + .045, 2, -.19, .03, 3, e + .003, lip=.003), 'staff_white')
    if F.get('glove'):   # Handschuhe: Stulpe über dem Bündchen, Knöchelpolster
        hand(S, F['glove'], True)
        S(solid(Prof([(-.262, .034, .033, .033, 0, 0), (-.236, .037, .036, .036, 0, 0), (-.222, .035, .034, .034, 0, 0)]), [-.262, -.236, -.222], 8, off=e + .002), F['glove'])
        S(rb(.012, .056, .02, (-.03, -.002, -.322)), 'bg_glove_d', bev=(.004, 1))
    else: hand(S, skin, False)
    if s > 0 and o == 'guard':   # Armbanduhr links (schwarz, Taucheruhr)
        S(torus(.033, .005, at=(0, 0, -.212), seg=8, seg2=3, axis='Z'), 'staff_radio')
        S(cy(.013, .008, (.035, 0, -.212), seg=8, m=Matrix.Rotation(PI / 2, 4, 'Y')), 'gun_steel')
        S(cy(.0105, .002, (.04, 0, -.212), seg=8, m=Matrix.Rotation(PI / 2, 4, 'Y')), 'lens')
    if s > 0 and o == 'suit':   # Armbanduhr links (gold)
        S(torus(.033, .0045, at=(0, 0, -.212), seg=8, seg2=3, axis='Z'), 'gold' if o == 'suit' else 'staff_radio')
        S(cy(.012, .007, (.034, 0, -.212), seg=8, m=Matrix.Rotation(PI / 2, 4, 'Y')), 'gold' if o == 'suit' else 'gun_steel')
        S(cy(.0095, .002, (.038, 0, -.212), seg=8, m=Matrix.Rotation(PI / 2, 4, 'Y')), 'lens')
    if s < 0 and o == 'track': S(torus(.034, .005, at=(0, 0, -.214), seg=8, seg2=3, axis='Z'), 'gold')
    hm = M_FO @ Vector((-.025, -.006, -.29))
    K.hand_at = hm if s > 0 else mx(hm)
    return K

# ---------------------------------------------------------------- Beine
def build_leg(f, F, hips, s, B):
    Th = B['THIGH']; sfx = 'l' if s > 0 else 'r'; pv = HIP if s > 0 else mx(HIP)
    K = Part(f, 'leg_' + sfx, pv, hips); S = Side(K, s); o = F['outfit']
    S(solid(Th, THIGH_Z, 8, .44, .995), F['pants'])
    if o == 'work' or o == 'guard' or (o == 'burglar' and F.get('var') != 1):                            # Cargotaschen
        S(onsurf(Th, .69, 0, .012, rb(.12, .024, .14)), F['pants'], bev=(.006, 1))
        S(onsurf(Th, .75, 0, .024, rb(.125, .012, .04)), F['pants_d'], bev=(.004, 1))
        S(onsurf(Th, .75, 0, .032, cy(.006, .004, seg=6, m=Matrix.Rotation(PI / 2, 4, 'X'))), 'latch')
    if o == 'track':
        for dt in (-.13, 0, .13): S(patch(Th, dt - .035, dt + .035, 2, .48, .95, 3, .003, lip=.003), 'staff_white')
    if o in ('leather', 'denim', 'clerk') or (o == 'burglar' and F.get('var') == 1):
        S(patch(Th, -.03, .03, 2, .48, .86, 4, .002, lip=.003), F['pants_d'])
    if o == 'suit':
        S(patch(Th, -PI / 2 - .025, -PI / 2 + .025, 2, .48, .9, 4, .002, lip=.003), F['pants_d'])            # Bügelfalte
    if o == 'cop':
        S(patch(Th, -.035, .035, 2, .48, .95, 4, .003, lip=.003), 'ppl_vest_k')
    if o == 'hoodie' and s > 0:
        S(onsurf(Th, .8, -.2, .006, rb(.06, .004, .04)), 'staff_white', bev=(.002, 1))
    return K

def shoe(S, F, low):
    """Wie boot() in b_staff.py, mit eigenen Materialien (Sohle, Streifen) und Lederschuh."""
    x = .09; mat, sole = F['shoe_mat'], F['sole']; kind = F['shoe']
    def ysec(secs, n=8, p=4.0):
        rings = []
        for y, w, z0, z1 in secs:
            zc, h = (z0 + z1) / 2, (z1 - z0) / 2
            rings.append([Vector((x + w * sup(math.cos(2 * PI * i / n), p), y, zc + h * sup(math.sin(2 * PI * i / n), p))) for i in range(n)])
        return loft_rings(rings)
    if kind == 'dress':
        S(ysec([(.08, .022, .004, .026), (.07, .041, .0, .03), (.0, .044, .012, .03), (-.12, .051, .0, .026),
                (-.2, .042, .0, .028), (-.228, .018, .006, .03)], p=3.2), sole)
        S(rb(.07, .07, .03, (x, .045, .014)), sole)                                                         # Absatz
        S(ysec([(.074, .03, .024, .07), (.06, .043, .022, .086), (.01, .047, .022, .088), (-.06, .049, .022, .076),
                (-.14, .049, .022, .058), (-.2, .039, .022, .046), (-.222, .016, .025, .04)], p=2.4), mat)
        for k in range(3):
            yy = -.04 - k * .022; zz = interp([(-.1, .074), (-.04, .085)], yy)
            S(rb(.04, .005, .004, (x, yy, zz + .003), Matrix.Rotation(-.35, 4, 'X')), 'ppl_dress')
        S(torus(.046, .006, at=(x, .016, .086), seg=8, seg2=4, axis='Z'), mat)
        return
    if low:
        S(ysec([(.084, .024, .004, .03), (.074, .043, .0, .034), (.0, .046, .0, .031), (-.12, .054, .0, .031),
                (-.19, .046, .002, .036), (-.218, .022, .009, .039)], p=3.2), sole)
        S(ysec([(.074, .03, .028, .072), (.062, .043, .026, .088), (.01, .048, .026, .091), (-.06, .05, .026, .082),
                (-.13, .051, .026, .066), (-.188, .042, .028, .056), (-.212, .02, .033, .047)], p=2.6), mat)
        S(ell(Vector((x, -.178, .043)), (.047, .04, .022), 8, 4), sole)
        for k in range(3):
            yy = -.035 - k * .028; zz = interp([(-.1, .078), (-.035, .089)], yy)
            S(rb(.05, .007, .006, (x, yy, zz + .004), Matrix.Rotation(-.35, 4, 'X')), 'staff_lace')
        if F.get('stripe'):
            for sd in (1, -1):
                S(sweep([(x + sd * .049, .03, .05), (x + sd * .051, -.03, .06), (x + sd * .053, -.08, .05)], [(.004, .012)] * 3, n=5, ref=(sd, 0, 0)), F['stripe'])
        S(torus(.046, .008, at=(x, .018, .09), seg=8, seg2=4, axis='Z'), mat)
        return
    S(ysec([(.084, .024, .004, .03), (.074, .043, .0, .034), (.0, .046, .0, .031), (-.12, .054, .0, .031),
            (-.19, .046, .002, .036), (-.218, .022, .009, .039)], p=3.2), sole)
    S(ysec([(.072, .028, .03, .085), (.06, .042, .03, .118), (.01, .049, .03, .126), (-.06, .05, .03, .098),
            (-.13, .051, .03, .074), (-.19, .042, .03, .061), (-.214, .02, .035, .048)], p=2.6), mat)
    S(solid(Prof([(.07, .047, .048, .05, x, .012), (.13, .049, .049, .051, x, .012), (.165, .05, .05, .052, x, .012)]), [.07, .13, .165], 8), mat)
    S(ell(Vector((x, -.176, .046)), (.05, .046, .03), 8, 4), sole)
    S(rb(.07, .03, .05, (x, .068, .06), Matrix.Rotation(-.15, 4, 'X')), sole)
    S(rb(.05, .012, .11, (x, -.045, .118), Matrix.Rotation(.45, 4, 'X')), mat)
    for k in range(4):
        yy = -.03 - k * .022; zz = .14 - k * .017
        S(rb(.06, .006, .006, (x, yy - .012, zz), Matrix.Rotation(-.5, 4, 'X')), 'staff_lace')

def build_shin(f, F, leg, s, B):
    sfx = 'l' if s > 0 else 'r'; pv = KNEE if s > 0 else mx(KNEE)
    K = Part(f, 'shin_' + sfx, pv, leg); S = Side(K, s); o = F['outfit']; low = F['shoe'] in ('sneaker', 'dress')
    P = B['SHIN'](low); zs = [r[0] for r in P.rows]
    S(solid(P, zs, 8, None, .555), F['pants'])
    if F['waist'] == 'elastic':                                                                            # Bündchen
        S(patch(P, -PI / 2, 3 * PI / 2, 10, zs[0] + .002, zs[0] + .04, 2, .006, closed=True, lip=.004), F['pants_d'])
    else:
        S(patch(P, -PI / 2, 3 * PI / 2, 10, zs[0] + .001, zs[0] + .014, 2, .003, closed=True, lip=.003), F['pants_d'])
    if o == 'track':
        for dt in (-.13, 0, .13): S(patch(P, dt - .035, dt + .035, 2, zs[0] + .045, .53, 3, .003, lip=.003), 'staff_white')
    if o == 'suit': S(patch(P, -PI / 2 - .025, -PI / 2 + .025, 2, zs[0] + .02, .53, 4, .002, lip=.003), F['pants_d'])
    if o == 'cop': S(patch(P, -.035, .035, 2, zs[0] + .02, .53, 4, .003, lip=.003), 'ppl_vest_k')
    if o == 'guard': S(patch(P, -PI / 2 - .5, -PI / 2 + .5, 4, .44, .52, 2, .004, lip=.003), F['top_d'])   # Kniedoppelung
    if o == 'work': S(patch(P, -PI / 2 - .8, -PI / 2 + .8, 6, .43, .53, 3, .005, lip=.004), F['pants_d'])
    if o == 'burglar' and F.get('var') != 1: S(patch(P, -PI / 2 - .8, -PI / 2 + .8, 4, .43, .53, 2, .005, lip=.004), F['pants_d'])   # Knieschoner-Polster
    shoe(S, F, low)
    return K

# ---------------------------------------------------------------- Zusammenbau
def build_person(f):
    F = FIGS[f]; B = body(F['body'])
    r = root(f, kind='person', role=F['role'], label=F['label'], outfit=F['outfit'], build=F['body'])
    P = {}
    P['hips'] = build_hips(f, F, r, B); P['hips'].done()
    P['torso'] = build_torso(f, F, P['hips'], B); P['torso'].done()
    P['head'] = build_head(f, F, P['torso']); P['head'].done()
    for s, x in ((1, 'l'), (-1, 'r')):
        P['arm_' + x] = build_arm(f, F, P['torso'], s, B); P['arm_' + x].done()
        P['forearm_' + x] = build_forearm(f, F, P['arm_' + x], s, B); P['forearm_' + x].done()
        P['leg_' + x] = build_leg(f, F, P['hips'], s, B); P['leg_' + x].done()
        P['shin_' + x] = build_shin(f, F, P['leg_' + x], s, B); P['shin_' + x].done()
    P['forearm_l'].mark('m_hand_l', P['forearm_l'].hand_at)
    P['forearm_r'].mark('m_hand_r', P['forearm_r'].hand_at)
    P['torso'].mark('m_carry', CARRY)
    P['head'].mark('m_head_top', (0, .01, P['head'].top_z))
    r['height'] = round(P['head'].top_z, 3)
    return r, P

clear_scene()
FIG = {}
for f in FIGS: FIG[f] = build_person(f)
# m_carry wie in b_staff.py aus der Trage-Pose (gleiche Gelenke → gleicher Punkt für alle)
_r, _P = FIG['f_cust_0']; pose(_P, POSE_CARRY)
hl = [o for o in _desc(_r) if o.name.startswith('m_hand_l')][0].matrix_world.translation.copy()
hr = [o for o in _desc(_r) if o.name.startswith('m_hand_r')][0].matrix_world.translation.copy()
tm = _P['torso'].obj.matrix_world.copy(); mid = tm.inverted() @ ((hl + hr) / 2)
pose(_P, {})
for f in FIGS:
    for o in _desc(FIG[f][0]):
        if o.name.startswith('m_carry'): o.location = mid
print(f'CARRY m_carry (lokal torso) = {tuple(round(v, 3) for v in mid)}')

# ================================================================ v_police – Streifenwagen (Front +x, links = +y)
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
    """Seitenriss (x, z) → Körper zwischen y0 und y1."""
    bm = bmesh.new(); a = [bm.verts.new((x, y0, z)) for x, z in pts]; b = [bm.verts.new((x, y1, z)) for x, z in pts]
    bm.faces.new(a); bm.faces.new(b[::-1])
    for i in range(len(pts)):
        j = (i + 1) % len(pts); bm.faces.new((a[i], a[j], b[j], b[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return bm
def lofted(rings, p0=None, p1=None): return loft_rings([[Vector(p) for p in r_] for r_ in rings], p0, p1)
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
def vcol(parent, x0, x1, y0, y1, z0, z1):
    n = sum(1 for ch in parent.children if ch.get('col'))
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=(x1 - x0, y1 - y0, z1 - z0), verts=bm.verts)
    move(bm, Vector(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)) - wpos(parent))
    me = bpy.data.meshes.new(f'{parent.name}.col_{n}'); bm.to_mesh(me); bm.free(); me.materials.append(M('frame_dark'))
    o = bpy.data.objects.new(f'{parent.name}.col_{n}', me); bpy.context.scene.collection.objects.link(o)
    o.parent = parent; o['col'] = 1; o.hide_render = True; return o

RW, WB, TR = .335, 2.86, .8     # Radradius, Radstand, halbe Spur
XF, XR = 1.43, -1.43            # Achsen
def car_wheel(r, i, cx, cy_):
    k = Kit('w'); s = 1 if cy_ > 0 else -1; c = Vector((cx, cy_, RW)); wid = .235
    t = CY(RW - .012, wid, c, 'Y', seg=20); recess(t, (0, s, 0), RW * .3, .03); k(t, 'tire', bev=(.035, 2))
    for j in range(20):
        a = 2 * PI * j / 20; dy = wid * .18 if j % 2 else -wid * .18
        bm = box(.05, wid * .5, .014, at=(0, dy, RW - .016)); bmesh.ops.rotate(bm, cent=(0, dy, 0), matrix=Matrix.Rotation(.3 if j % 2 else -.3, 3, 'Z'), verts=bm.verts)
        bmesh.ops.rotate(bm, cent=(0, 0, 0), matrix=Matrix.Rotation(a, 3, 'Y'), verts=bm.verts); k(move(bm, c), 'tire')
    yd = s * (wid / 2 - .035)
    k(CY(RW * .66, .03, c + Vector((0, yd, 0)), 'Y', seg=18), 'pol_black', bev=(.004, 1))                 # Stahlfelge schwarz
    k(torus(RW * .64, .012, at=tuple(c + Vector((0, yd + s * .016, 0))), seg=18, seg2=4, axis='Y'), 'pol_black')
    for j in range(8):
        a = 2 * PI * j / 8; k(CY(.022, .01, c + Vector((math.cos(a) * RW * .45, yd + s * .02, math.sin(a) * RW * .45)), 'Y', seg=6), 'pol_trim')
    k(CY(RW * .3, .025, c + Vector((0, yd + s * .025, 0)), 'Y', seg=14), 'chrome', bev=(.006, 1))              # Radkappe
    k(CY(RW * .12, .02, c + Vector((0, yd + s * .04, 0)), 'Y', seg=10), 'pol_black')
    for j in range(5):
        a = 2 * PI * j / 5; k(CY(.008, .015, c + Vector((math.cos(a) * RW * .19, yd + s * .038, math.sin(a) * RW * .19)), 'Y', seg=6), 'gun_steel')
    w = k.done(f'v_police.wheel_{i}', r, pivot=tuple(c), part='wheel', idx=i, axis='y', radius=RW, steer=int(cx > 0))
    vcol(w, cx - RW * .7, cx + RW * .7, cy_ - wid / 2, cy_ + wid / 2, RW - RW * .7, RW + RW * .7)
    return w

def build_police():
    r = root('v_police', kind='police', seats=2, label='Patrol car'); k = Kit('pol')
    W = .92                                                        # halbe Breite Karosserie
    # --- Unterbau: Seitenriss mit Radläufen (Kreisbögen), weiche Kanten
    def arch(xc, n=9, rr=RW + .07):                                # Radlauf von hinten (x − rr) über oben nach vorn (x + rr)
        return [(xc + rr * math.cos(a), .335 + rr * math.sin(a)) for a in [PI - PI * i / (n - 1) for i in range(n)]]
    prof = [(2.42, .36), (2.47, .52), (2.42, .74), (2.2, .86), (1.25, .95), (.6, .98), (-1.2, .99), (-2.0, .98), (-2.38, .9), (-2.45, .72), (-2.44, .38)]
    body_pts = [(2.3, .25)] + prof + [(-2.3, .25)]
    for xc in (XR, XF):
        a_ = arch(xc); body_pts += [(a_[0][0], .25)] + a_ + [(a_[-1][0], .25)]
    k(side_prism(body_pts, -W, W), 'pol_black', bev=(.05, 3), sharp=50)
    k(BX(-1.5, 1.15, -.8, .8, .97, .99), 'pol_dash')                                                    # Innenraum-Boden (sichtbar durch die Scheiben)
    for s in (1, -1):
        ys = sorted((s * W, s * (W + .006)))
        k(side_prism([(1.0, .30), (-1.02, .30), (-1.02, .925), (1.0, .915)], *ys), 'pol_white', bev=(.003, 1))   # Türen weiß (zweifarbig)
        for x in (.98, -.02, -1.0):                                                                     # Türfugen
            k(BX(x - .006, x + .006, *sorted((s * (W + .004), s * (W + .009))), .32, .93), 'pol_trim')
        for x in (.62, -.4):                                                                            # Türgriffe
            k(BX(x - .07, x + .07, *sorted((s * (W + .006), s * (W + .026))), .84, .865), 'chrome', bev=(.006, 1))
        t = text_bm('POLICE', .2, maxw=1.3); bmesh.ops.rotate(t, cent=(0, 0, 0), matrix=Matrix.Rotation(PI if s > 0 else 0, 3, 'Z'), verts=t.verts)
        k(move(t, (0, s * (W + .011), .6)), 'pol_black')
        k(BX(-.8, .8, *sorted((s * (W + .007), s * (W + .009))), .43, .45), 'pol_tail')                   # Zierlinie
        n_ = text_bm('PD 27', .09); bmesh.ops.rotate(n_, cent=(0, 0, 0), matrix=Matrix.Rotation(PI if s > 0 else 0, 3, 'Z'), verts=n_.verts)
        k(move(n_, (-1.98, s * (W + .003), .8)), 'pol_white')
        k(CY(.045, .012, (-2.12, s * (W + .003), .66), 'Y', seg=10), 'pol_trim')                         # Tankdeckel
        k(BX(-1.05, 1.05, *sorted((s * (W - .03), s * (W + .012))), .24, .3), 'pol_trim', bev=(.01, 1))      # Schweller
        for xc in (XF, XR):                                                                             # Radhausschalen (offen)
            ring = lambda yy: [(xc + (RW + .068) * math.cos(a), yy, .335 + (RW + .068) * math.sin(a)) for a in [PI * i / 10 for i in range(11)]]
            bm = bmesh.new(); r0 = [bm.verts.new(p) for p in ring(s * (W + .002))]; r1 = [bm.verts.new(p) for p in ring(s * (W - .32))]
            for i in range(10): bm.faces.new((r0[i], r0[i + 1], r1[i + 1], r1[i]))
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces); k(bm, 'pol_trim', sharp=80)
            bm = bmesh.new(); rr_ = [[bm.verts.new((xc + rad * math.cos(a), s * (W + dy), .335 + rad * math.sin(a))) for a in [PI * i / 10 for i in range(11)]]
                                     for rad, dy in ((RW + .07, .018), (RW + .1, .018), (RW + .1, -.01))]          # Radlauf-Wulst (offen, kein Deckel)
            for r0_, r1_ in zip(rr_, rr_[1:]):
                for i in range(10): bm.faces.new((r0_[i], r0_[i + 1], r1_[i + 1], r1_[i]))
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces); k(bm, 'pol_trim', sharp=80)
    # --- Fahrgastzelle: Brüstungsring, Säulen, Dach, Scheiben (innen hohl → Sitze, Lenkrad, Gitter sichtbar)
    def cab_ring(z, inset, xf_, xr_):
        w = W - .05 - inset
        return [(xf_, -w, z), (xf_, w, z), (xr_, w, z), (xr_, -w, z)]
    def ring_strip(rings):
        bm = bmesh.new(); vs = [[bm.verts.new(p) for p in r_] for r_ in rings]; n = len(vs[0])
        for a_, b_ in zip(vs, vs[1:]):
            for i in range(n): bm.faces.new((a_[i], a_[(i + 1) % n], b_[(i + 1) % n], b_[i]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return bm
    A0, A1 = cab_ring(1.06, .02, .98, -1.42), cab_ring(1.42, .17, .12, -.92)
    k(ring_strip([cab_ring(.96, 0, 1.2, -1.58), cab_ring(1.06, .02, .98, -1.42)]), 'pol_black', sharp=50)
    roof = lofted([A1, cab_ring(1.462, .2, .03, -.84)]); bevel(roof, .04, 2); k(roof, 'pol_white', sharp=50)
    def lerp(a_, b_, t): return Vector(a_).lerp(Vector(b_), t)
    def beamv(p, q, w, d, nrm):
        p, q = Vector(p), Vector(q); t = (q - p).normalized(); a_ = Vector(nrm); a_ = (a_ - t * a_.dot(t)).normalized(); b_ = a_.cross(t)
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=(w, d, (q - p).length), verts=bm.verts)
        bmesh.ops.transform(bm, matrix=Matrix.Translation((p + q) / 2) @ Matrix((b_, a_, t)).transposed().to_4x4(), verts=bm.verts); return bm
    for i, nrm in ((0, (1, -1, 0)), (1, (1, 1, 0)), (2, (-1, 1, 0)), (3, (-1, -1, 0))):                    # A- und C-Säulen
        k(beamv(A0[i], A1[i], .09, .05, nrm), 'pol_black', bev=(.012, 1))
    for s in (1, -1):
        i0, i1 = (1, 2) if s > 0 else (0, 3)
        k(beamv(lerp(A0[i0], A0[i1], .53), lerp(A1[i0], A1[i1], .47), .08, .05, (0, s, 0)), 'pol_black', bev=(.012, 1))   # B-Säule
    def glass_plate(pts):
        bm = bmesh.new(); f = bm.faces.new([bm.verts.new(Vector(p)) for p in pts]); bmesh.ops.recalc_face_normals(bm, faces=[f])
        f.normal_update(); n = f.normal.copy()
        ex = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=-n * .005, verts=[v for v in ex['geom'] if isinstance(v, bmesh.types.BMVert)])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return bm
    k(glass_plate([A0[0], A0[1], A1[1], A1[0]]), 'glass'); k(glass_plate([A0[3], A1[3], A1[2], A0[2]]), 'glass')
    for s in (1, -1):
        i0, i1 = (1, 2) if s > 0 else (0, 3)
        k(glass_plate([A0[i0], A0[i1], A1[i1], A1[i0]]), 'glass')
        for t0, t1 in ((.05, .47), (.55, .9)):                                                         # Fensterrahmen (Gummi)
            for u in (.04, .96): k(beamv(lerp(lerp(A0[i0], A0[i1], t0), lerp(A1[i0], A1[i1], t0), u), lerp(lerp(A0[i0], A0[i1], t1), lerp(A1[i0], A1[i1], t1), u), .012, .02, (0, s, 0)), 'pol_trim')
        mpos = Vector((1.02, s * (W + .1), 1.08))                                                       # Spiegel
        k(rod((1.0, s * (W - .05), 1.03), tuple(mpos), .02), 'pol_black')
        k(box(.08, .2, .11, at=tuple(mpos - Vector((0, 0, .05)))), 'pol_black', bev=(.02, 1))
        k(box(.004, .16, .08, at=tuple(mpos + Vector((-.042, 0, -.04)))), 'chrome')
    # --- Front: Grill, Scheinwerfer, Rammschutz, Kennzeichen
    k(BX(2.4, 2.47, -.42, .42, .52, .7), 'pol_trim', bev=(.015, 1))
    for z in (.56, .6, .64): k(BX(2.465, 2.475, -.38, .38, z, z + .018), 'chrome')
    for s in (1, -1):
        k(BX(2.3, 2.45, *sorted((s * .5, s * .84)), .6, .72), 'pol_trim', bev=(.02, 2))
        k(BX(2.43, 2.462, *sorted((s * .53, s * .81)), .62, .7), 'pol_head', bev=(.01, 1))
        k(BX(2.44, 2.47, *sorted((s * .53, s * .58)), .62, .7), 'pol_amber')
        k(BX(2.43, 2.465, *sorted((s * .66, s * .76)), .43, .48), 'pol_lens_w', bev=(.008, 1))         # Nebel
        k(BX(2.462, 2.47, *sorted((s * .3, s * .38)), .62, .66), 'pol_glow_b' if s > 0 else 'pol_glow_r')  # Frontblitzer im Grill
    k(BX(2.44, 2.5, -.88, .88, .3, .44), 'pol_trim', bev=(.03, 2))                                       # Stoßfänger
    k(BX(2.495, 2.505, -.26, .26, .32, .43), 'pol_plate', bev=(.005, 1))
    t = text_bm('PD 4417', .075); bmesh.ops.rotate(t, cent=(0, 0, 0), matrix=Matrix.Rotation(-PI / 2, 3, 'Z'), verts=t.verts); k(move(t, (2.508, 0, .375)), 'pol_trim')
    for s in (1, -1):                                                                                   # Rammschutz
        k(rod((2.48, s * .35, .3), (2.62, s * .35, .3), .03), 'pol_trim')
        k(rod((2.62, s * .35, .28), (2.66, s * .35, .74), .03, 8), 'pol_trim')
        k(BX(2.63, 2.69, *sorted((s * .3, s * .4)), .45, .7), 'rubber', bev=(.01, 1))
        k(BX(2.6, 2.7, *sorted((s * .44, s * .5)), .55, .62), 'pol_glow_b' if s > 0 else 'pol_glow_r', bev=(.006, 1))
    k(rod((2.66, -.38, .72), (2.66, .38, .72), .028, 8), 'pol_trim'); k(rod((2.64, -.38, .5), (2.64, .38, .5), .022, 8), 'pol_trim')
    # Motorhaube-Fuge, Haubenhalter
    k(BX(1.2, 1.24, -.86, .86, .95, .962), 'pol_trim')
    # --- Heck
    for s in (1, -1):
        k(BX(-2.47, -2.4, *sorted((s * .5, s * .86)), .7, .84), 'pol_trim', bev=(.015, 1))
        k(BX(-2.48, -2.44, *sorted((s * .55, s * .83)), .72, .82), 'pol_tail', bev=(.01, 1))
        k(BX(-2.485, -2.47, *sorted((s * .55, s * .62)), .72, .82), 'pol_lens_w')
    k(BX(-2.5, -2.42, -.9, .9, .3, .46), 'pol_trim', bev=(.03, 2))
    k(BX(-2.505, -2.495, -.26, .26, .55, .66), 'pol_plate', bev=(.005, 1))
    t = text_bm('PD 4417', .075); bmesh.ops.rotate(t, cent=(0, 0, 0), matrix=Matrix.Rotation(PI / 2, 3, 'Z'), verts=t.verts); k(move(t, (-2.508, 0, .605)), 'pol_trim')
    k(rod((-2.35, -.55, .27), (-2.55, -.55, .27), .03, 8), 'gun_steel')                                    # Auspuff
    t = text_bm('POLICE', .1); bmesh.ops.rotate(t, cent=(0, 0, 0), matrix=Matrix.Rotation(PI / 2, 3, 'Z'), verts=t.verts); k(move(t, (-2.455, 0, .88)), 'pol_white')
    # --- Dachaufbauten: Antennen, Suchscheinwerfer
    k(rod((-.7, .2, 1.45), (-.72, .2, 1.85), .004, 4), 'pol_trim'); k(CY(.02, .02, (-.7, .2, 1.455), seg=8), 'pol_trim')
    k(rod((-.1, -.3, 1.45), (-.1, -.3, 1.54), .006, 5), 'pol_trim'); k(CY(.03, .012, (-.1, -.3, 1.46), seg=8), 'pol_trim')
    k(rod((.95, .78, .98), (.92, .8, 1.16), .012, 6), 'pol_trim')
    k(CY(.06, .1, (.95, .82, 1.2), 'X', seg=10), 'pol_trim', bev=(.008, 1)); k(CY(.05, .01, (1.005, .82, 1.2), 'X', seg=10), 'pol_lens_w')
    # --- Innenraum (durch die Scheiben sichtbar; Unterbau ist bis 0,98 m voll)
    k(BX(.62, 1.02, -.8, .8, .98, 1.1), 'pol_dash', bev=(.03, 1))
    k(BX(.82, 1.0, -.78, .78, 1.08, 1.11), 'pol_dash', bev=(.02, 1))
    for s in (1, -1):
        ys = s * .42
        k(box(.13, .46, .34, at=(-.22, ys, .96)), 'pol_seat', bev=(.04, 2))                                  # Lehnen
        k(box(.1, .24, .12, at=(-.24, ys, 1.33)), 'pol_seat', bev=(.03, 1))                            # Kopfstützen
        k(rod((-.23, ys - .06, 1.29), (-.23, ys - .06, 1.34), .006, 4), 'gun_steel'); k(rod((-.23, ys + .06, 1.29), (-.23, ys + .06, 1.34), .006, 4), 'gun_steel')
    k(box(.14, 1.5, .3, at=(-1.15, 0, .96)), 'pol_seat', bev=(.04, 2))
    k(torus(.16, .016, at=(.55, .42, 1.12), seg=14, seg2=4, axis='X'), 'pol_trim')                          # Lenkrad (links)
    k(rod((.55, .42, 1.12), (.75, .42, 1.04), .02), 'pol_trim')
    k(BX(.38, .44, -.12, .12, 1.0, 1.1), 'pol_dash', bev=(.01, 1)); k(BX(.36, .4, -.13, .13, 1.1, 1.26), 'pol_dash', bev=(.01, 1))   # Laptop-Halter
    k(BX(.352, .358, -.11, .11, 1.12, 1.24), 'screen')
    for y in [-.7 + .1 * i for i in range(15)]: k(rod((-.36, y, .98), (-.33, y, 1.4), .006, 4), 'gun_steel')   # Trenngitter
    k(rod((-.34, -.75, 1.4), (-.34, .75, 1.4), .012, 6), 'gun_steel'); k(rod((-.36, -.75, 1.0), (-.36, .75, 1.0), .012, 6), 'gun_steel')
    k(BX(-2.38, 1.9, -.86, .86, .22, .3), 'pol_trim')                                                      # Unterboden
    for x in (XF, XR): k(CY(.04, 1.5, (x, 0, RW), 'Y', seg=8), 'frame_dark')
    body = k.done('v_police.body', r)
    # --- Lichtbalken (Teil lightbar, Ursprung Mitte unten auf dem Dach)
    lb = Kit('lb'); z0 = 1.462; LX = -.42
    lb(BX(LX - .16, LX + .16, -.62, .62, z0, z0 + .035), 'pol_trim', bev=(.01, 1))
    for s in (1, -1):
        lb(BX(LX - .04, LX + .04, *sorted((s * .5, s * .56)), z0 - .005, z0 + .01), 'pol_trim')
        lb(BX(LX - .13, LX + .13, *sorted((s * .1, s * .6)), z0 + .035, z0 + .12), 'pol_glow_b' if s > 0 else 'pol_glow_r', bev=(.03, 2))
        for k_ in range(3): lb(BX(LX - .125, LX + .125, *sorted((s * (.18 + k_ * .14), s * (.19 + k_ * .14))), z0 + .036, z0 + .118), 'pol_trim')
        lb(BX(LX - .14, LX + .14, *sorted((s * .6, s * .63)), z0 + .03, z0 + .125), 'pol_trim', bev=(.01, 1))
    lb(BX(LX - .13, LX + .13, -.1, .1, z0 + .035, z0 + .12), 'pol_lens_w', bev=(.02, 1))
    lb(BX(LX - .135, LX + .135, -.105, .105, z0 + .12, z0 + .13), 'pol_trim')
    bar = lb.done('v_police.lightbar', r, pivot=(LX, 0, z0), part='lightbar', glow=json.dumps({'left': 'pol_glow_b', 'right': 'pol_glow_r'}))
    mark('light_bar_b', (0, .35, .08), bar, color='#2e6bff', power=300, kind='point')
    mark('light_bar_r', (0, -.35, .08), bar, color='#ff2b2b', power=300, kind='point')
    for i, (x, y) in enumerate(((XF, TR), (XF, -TR), (XR, TR), (XR, -TR))): car_wheel(r, i, x, y)
    mark('light_l', (2.46, .67, .66), r, rz=PI / 2, color='#fff2d0', power=200, kind='spot')
    mark('light_r', (2.46, -.67, .66), r, rz=PI / 2, color='#fff2d0', power=200, kind='spot')
    mark('m_seat_0', (.1, .42, .52), r, rz=-PI / 2); mark('m_seat_1', (.1, -.42, .52), r, rz=-PI / 2)
    mark('m_exit_l', (.3, 1.55, 0), r, rz=0.0); mark('m_exit_r', (.3, -1.55, 0), r, rz=PI)
    vcol(r, -2.5, 2.5, -.92, .92, .25, .98); vcol(r, -1.5, 1.15, -.86, .86, .98, 1.47); vcol(r, 2.5, 2.7, -.45, .45, .28, .76)
    return r

POL = build_police()
roots = [FIG[f][0] for f in FIGS] + [POL]

# ---------------------------------------------------------------- Prüfung
def check():
    bad = []
    for f in FIGS:
        r, P = FIG[f]; names = {o.name: o for o in _desc(r)}
        for pn, par in HIER.items():
            o = names.get(f'{f}.{pn}')
            if not o: bad.append(f'{f}: Teil {pn} fehlt'); continue
            if o.get('part') != pn: bad.append(f'{f}.{pn}: Prop part')
            want = r if par is None else names.get(f'{f}.{par}')
            if o.parent != want: bad.append(f'{f}.{pn}: Eltern falsch')
            w = o.matrix_world.translation - r.matrix_world.translation
            if (w - PIV[pn]).length > 1e-5: bad.append(f'{f}.{pn}: Drehpunkt {tuple(round(v, 4) for v in w)} statt {tuple(PIV[pn])}')
            if any(abs(a) > 1e-9 for a in o.rotation_euler): bad.append(f'{f}.{pn}: nicht in Ruhepose')
        for mn, par in MARKS.items():
            ms = [o for o in names.values() if o.type == 'EMPTY' and o.name.split('.')[0] == mn]
            if len(ms) != 1: bad.append(f'{f}: Marke {mn} {len(ms)}×'); continue
            if not ms[0].get('mark') or ms[0].parent != names.get(f'{f}.{par}'): bad.append(f'{f}: Marke {mn} falsch eingehängt')
        cols = [o for o in names.values() if o.get('col')]
        if len(cols) < 2: bad.append(f'{f}: zu wenige col-Quader')
        for o in cols:
            if len(o.data.vertices) != 8 or o.parent != r or not o.name.startswith(f + '.col_'): bad.append(f'{o.name}: col falsch')
        for o in names.values():
            if o.type == 'EMPTY' and o is not r and not (o.get('mark') or o.get('pivot')): bad.append(f'{o.name}: Empty ohne mark')
            if o.type == 'MESH' and o.name.startswith('_k'): bad.append(f'{o.name}: Rest-Objekt')
        tris = sum(len(p.vertices) - 2 for o in names.values() if o.type == 'MESH' and not o.get('col') for p in o.data.polygons)
        lim = 8000 if FIGS[f]['role'] == 'guard' else 6000   # Wachleute: Plattenträger, Holster, Funkgerät, Kappe – höchstens 3 gleichzeitig im Bild
        if tris > lim: bad.append(f'{f}: {tris} Dreiecke > {lim}')
    names = {o.name: o for o in _desc(POL)}
    for i in range(4):
        w = names.get(f'v_police.wheel_{i}')
        if not w or w.get('part') != 'wheel' or not any(c.get('col') for c in w.children): bad.append(f'v_police.wheel_{i} fehlt/ohne col')
    lb = names.get('v_police.lightbar')
    if not lb or lb.get('part') != 'lightbar': bad.append('lightbar fehlt')
    elif not {'pol_glow_b', 'pol_glow_r'} <= {m.name for m in lb.data.materials}: bad.append('lightbar ohne Glow-Materialien')
    tris = sum(len(p.vertices) - 2 for o in names.values() if o.type == 'MESH' and not o.get('col') for p in o.data.polygons)
    if tris > 12000: bad.append(f'v_police: {tris} Dreiecke > 12000')
    print('CHECK', 'OK' if not bad else 'FEHLER'); [print('  ', b) for b in bad]
    return not bad

def stats():
    for r in roots:
        ms = [o for o in _desc(r) if o.type == 'MESH' and not o.get('col')]
        tris = sum(len(p.vertices) - 2 for o in ms for p in o.data.polygons)
        pts = [o.matrix_world @ Vector(c) for o in ms for c in o.bound_box]
        lo = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts))); hi = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
        print(f'STAT {r.name:10s} {tris:6d} tris  {hi.x - lo.x:.2f} x {hi.y - lo.y:.2f} x {hi.z - lo.z:.3f} m  z {lo.z:.3f}..{hi.z:.3f}')

# ---------------------------------------------------------------- Bake, Export
bpy.context.view_layer.update()
bake_lib([FIG[f][0] for f in FIGS], strength=.5, dist=.15, samples=24)
_pm = [o for o in _desc(POL) if o.type == 'MESH' and not o.get('col')]
for o in _pm: bake_ao(o, strength=.55, dist=.35, samples=24, keep=_pm)
for f in FIGS:
    for i, o in enumerate([o for o in _desc(FIG[f][0]) if o.type == 'MESH']):
        wear(o, bottom=.05, seed=i + 3, amount=.1)
for i, o in enumerate([o for o in _desc(POL) if o.type == 'MESH' and not o.get('col')]):
    wear(o, bottom=.3, seed=40 + i, amount=.18)
for f in FIGS:
    r = FIG[f][0]; wide = FIGS[f]['body'] in ('heavy', 'broad')
    col(r, .34, .26, .9, (0, .0, .45)); col(r, .48 if wide else .44, .34 if wide else .3, .58, (0, -.01 if wide else 0, 1.18)); col(r, .25, .27, .34, (0, -.005, 1.64))
ok = check(); stats()
if '--tris' in ARGS:
    for f in FIGS:
        print('TRIS', f, {o.name.split('.')[-1]: sum(len(p.vertices) - 2 for p in o.data.polygons) for o in _desc(FIG[f][0]) if o.type == 'MESH' and not o.get('col')})
export_lib(roots, 'people')

# ---------------------------------------------------------------- Vorschau (nach export_lib)
if '--nopreview' not in ARGS and '--burglars' not in ARGS and '--guards' not in ARGS:
    for o in bpy.data.objects:
        if o.get('col'): o.hide_render = True
    names = list(FIGS)
    def place(xs, y=0.0):
        for i, f in enumerate(names):
            x = xs[i] if i < len(xs) else None
            if x is None:
                for o in _desc(FIG[f][0]): o.hide_render = True
            else:
                FIG[f][0].location = (x, y, 0)
                for o in _desc(FIG[f][0]): o.hide_render = bool(o.get('col'))
        bpy.context.view_layer.update()
    for o in _desc(POL): o.hide_render = True
    xs = [-3.2 + .8 * i for i in range(9)]
    place(xs)
    preview('people-front', (0, -9.0, 1.05), (0, 0, .92), lens=42, res=(1900, 820))
    preview('people-oblique', (-4.2, -6.4, 1.8), (0, 0, .95), lens=38, res=(1900, 900), sun=(.9, .2, -.5))
    preview('people-back', (1.6, 8.6, 1.6), (0, 0, .95), lens=40, res=(1900, 820), sun=(.9, .2, 2.6))
    place([-3.0 + .75 * i for i in range(9)])
    preview('people-faces', (0, -6.0, 1.66), (0, 0, 1.64), lens=55, res=(1900, 560))
    # Laufpose (Lederjacke) und Polizistin seitlich
    place([None, 0, None, None, None, None, None, None, None]); pose(FIG['f_cust_1'][1], POSE_WALK)
    preview('people-walk', (-2.3, -2.6, 1.25), (0, 0, .9), lens=40, res=(1100, 900))
    pose(FIG['f_cust_1'][1], {})
    place([None, None, None, None, None, None, None, None, 0]); pose(FIG['f_cop_1'][1], POSE_WALK)
    preview('people-walk-cop', (-3.0, -1.0, 1.1), (0, 0, .9), lens=40, res=(1100, 900), sun=(.9, .2, -1.2))
    pose(FIG['f_cop_1'][1], {})
    place([None] * 9)
    for o in _desc(POL): o.hide_render = bool(o.get('col'))
    preview('people-police', (5.2, -5.0, 2.3), (0, 0, .7), lens=38, res=(1400, 900), sun=(.9, .2, .8))
    preview('people-police-back', (-5.0, 4.6, 2.6), (0, 0, .7), lens=38, res=(1400, 900), sun=(.9, .2, 2.4))
    preview('people-police-side', (0, -7.5, 1.0), (0, 0, .8), lens=40, res=(1400, 700), sun=(.9, .2, .3))
if '--burglars' in ARGS:   # nur die Einbrecher ansehen (schnell): vorn, Gesichter, hinten
    for o in bpy.data.objects:
        if o.get('col'): o.hide_render = True
    for f in FIGS:
        if not f.startswith('f_burglar'):
            for o in _desc(FIG[f][0]): o.hide_render = True
    for o in _desc(POL): o.hide_render = True
    for i, f in enumerate(['f_burglar_0', 'f_burglar_1', 'f_burglar_2']): FIG[f][0].location = (-.8 + .8 * i, 0, 0)
    bpy.context.view_layer.update()
    preview('burglars-front', (0, -4.2, 1.1), (0, 0, .95), lens=40, res=(1400, 900))
    preview('burglars-faces', (0, -2.4, 1.66), (0, 0, 1.64), lens=55, res=(1400, 600))
    preview('burglars-back', (1.2, 4.0, 1.5), (0, 0, .95), lens=40, res=(1400, 900), sun=(.9, .2, 2.6))
if '--guards' in ARGS or ('--nopreview' not in ARGS and '--burglars' not in ARGS):   # Wachleute: vorn, schräg, Gesichter, hinten, Laufpose
    for o in bpy.data.objects:
        if o.get('col'): o.hide_render = True
    for f in FIGS:
        if not f.startswith('f_guard'):
            for o in _desc(FIG[f][0]): o.hide_render = True
        else:
            for o in _desc(FIG[f][0]): o.hide_render = bool(o.get('col'))
    for o in _desc(POL): o.hide_render = True
    GU = ['f_guard_0', 'f_guard_1', 'f_guard_2']
    for i, f in enumerate(GU): FIG[f][0].location = (-.8 + .8 * i, 0, 0)
    bpy.context.view_layer.update()
    preview('guards-front', (0, -4.2, 1.1), (0, 0, .95), lens=40, res=(1400, 900))
    preview('guards-oblique', (-2.6, -3.4, 1.7), (0, 0, 1.0), lens=40, res=(1400, 900), sun=(.9, .2, -.5))
    preview('guards-faces', (0, -2.4, 1.68), (0, 0, 1.66), lens=55, res=(1400, 600))
    preview('guards-back', (1.2, 4.0, 1.5), (0, 0, .95), lens=40, res=(1400, 900), sun=(.9, .2, 2.6))
    preview('guards-side', (3.6, -.6, 1.2), (0, 0, .95), lens=40, res=(1400, 900), sun=(.9, .2, 1.4))
    preview('guards-heads-back', (.4, 2.2, 1.75), (0, 0, 1.62), lens=55, res=(1400, 600), sun=(.9, .2, 2.6))
    for i, f in enumerate(GU): FIG[f][0].location = (0 if i == 0 else 30, 0, 0)
    pose(FIG['f_guard_0'][1], POSE_WALK); bpy.context.view_layer.update()
    preview('guards-walk', (-2.3, -2.6, 1.25), (0, 0, .9), lens=40, res=(1100, 900))
    pose(FIG['f_guard_0'][1], {})
print('DONE', 'CHECK OK' if ok else 'CHECK FEHLER')
