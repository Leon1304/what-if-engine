# Crate & Caliber – Hallen-Deko „Schwarzmarkt“ → crate/assets/decor.glb (Wurzel `decor`, WELT-Koordinaten wie hall.glb, statisch).
# Mehr Leben + Gangster-Atmosphäre, ohne Gewalt: Lounge vor dem Büro (Geldzähltisch, Pokertisch, Sessel, Feuertonne, Pendelleuchte),
# Kundensofa im Schauraum, Pausenecke (Bier-Neon, Radio-Regal, Wanduhr, Pizza, Müll), Büro (Monitorwand mit Kamerabildern),
# Planungs-Pinnwand mit Karte/Fotos/roten Fäden, Fahndungsplakate, Graffiti, Fenstergitter, Überwachungskameras (Teil cam),
# Holzkisten mit Schablonenschrift + offene Kiste mit Stroh, Ölfässer mit Feuerkorb, Deckenventilatoren (Teil blades),
# Rohre/Kabel an Wänden und Decke.
# Alles nur an Wänden, Ecken und freien Nischen; Prüfung gegen hall.glb (spot_*, nav_*-Kanten ≥ 0,8 m, zone_*, col-Quader).
#   /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python crate/blender/b_decor.py [-- --nopreview]
import os
_B = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'b_bench.py'); _S = open(_B).read()
exec(compile(_S[:_S.index('# @@ENDE_HILFEN')], _B, 'exec'))          # core.py + Hilfen (Kit, col, text_bm, ao …)
from mathutils.bvhtree import BVHTree
import numpy as np

PAL.update({
    'decor_felt':     ('#2f6b45', .95, 0),    'decor_rail':     ('#2a1a14', .45, 0),
    'decor_leather':  ('#6a3b26', .55, 0),    'decor_leather_d':('#45261a', .6, 0),
    'decor_chip_r':   ('#c0392b', .4, 0),     'decor_chip_b':   ('#2e5fa8', .4, 0),
    'decor_chip_w':   ('#ece8dc', .4, 0),     'decor_chip_k':   ('#1e1e22', .4, 0),
    'decor_card':     ('#f4f1e8', .6, 0),     'decor_card_b':   ('#a3252b', .6, 0),
    'decor_whisky':   ('#b8661f', .12, 0),    'decor_cig':      ('#f2efe6', .9, 0),
    'decor_cig_pack': ('#c9302c', .5, 0),     'decor_ash':      ('#6f6a64', .95, 0),
    'decor_drum_r':   ('#8a3b22', .6, .35),   'decor_drum_b':   ('#2b4f7a', .55, .35),
    'decor_rust':     ('#6e3b1e', .9, .2),    'decor_log':      ('#4a2e1b', .9, 0),
    'decor_fire':     ('#ff5a00', .5, 0),     'decor_ember':    ('#e8300c', .5, 0),
    'decor_straw':    ('#d8b65a', .95, 0),    'decor_crate':    ('#a37446', .85, 0),
    'decor_crate_d':  ('#76512f', .85, 0),    'decor_stencil':  ('#1f1d1a', .9, 0),
    'decor_cork':     ('#b08a5c', .95, 0),    'decor_map':      ('#ddd2a8', .9, 0),
    'decor_map_w':    ('#86b6c8', .9, 0),     'decor_map_g':    ('#a9c08a', .9, 0),
    'decor_string':   ('#c0141b', .6, 0),     'decor_note':     ('#f3dc5a', .9, 0),
    'decor_photo':    ('#7d8a92', .4, 0),     'decor_poster':   ('#e6d6ae', .95, 0),
    'decor_ink':      ('#2a2018', .9, 0),
    'decor_spray_r':  ('#d8262e', .7, 0),     'decor_spray_b':  ('#2f7fd6', .7, 0),
    'decor_spray_p':  ('#8b3fc4', .7, 0),     'decor_spray_g':  ('#3cbf5a', .7, 0),
    'decor_spray_w':  ('#f2f2ee', .7, 0),     'decor_spray_k':  ('#141416', .7, 0),
    'decor_spray_y':  ('#f2c12e', .7, 0),
    'decor_neon_y':   ('#ffc23a', .4, 0),     'decor_neon_b':   ('#39c6ff', .4, 0),
    'decor_pizza':    ('#d9c5a0', .9, 0),     'decor_cheese':   ('#f0c040', .7, 0),
    'decor_sauce':    ('#b8321e', .7, 0),     'decor_bag':      ('#1c1d20', .35, 0),
    'decor_can_r':    ('#c0262b', .3, .8),    'decor_can_g':    ('#2f8a3a', .3, .8),
    'decor_news':     ('#d6d2c4', .9, 0),     'decor_cam':      ('#e6e6e2', .45, .1),
    'decor_led':      ('#ff2a1a', .3, 0),     'decor_feed':     ('#16303d', .5, 0),
    'decor_band':     ('#c6623a', .7, 0),     'decor_counter':  ('#d7d9d6', .5, .1),
    'decor_duffel':   ('#22302a', .85, 0),    'decor_beercrate':('#2c6e3f', .6, 0),
    'decor_bottle':   ('#3d6b2a', .15, 0),    'decor_bottle_b': ('#5a3412', .15, 0),
    'decor_fan':      ('#d8dad6', .45, .3),   'decor_board':    ('#1d2025', .6, .2),
    'decor_shade':    ('#2f5d4a', .35, .1),   'decor_wood_c':   ('#5b3a22', .6, 0),
    'decor_pipe_r':   ('#b23a2a', .5, .3),    'decor_conduit':  ('#9aa0a4', .45, .6),
})
EMIT.update({'decor_fire': 1.3, 'decor_ember': 1.2, 'decor_neon_y': 4.0, 'decor_neon_b': 4.0, 'decor_led': 3.0})

# ================================================================ Halle laden (nur zum Prüfen, Ausrichten an Wandflächen und für die Vorschau)
clear_scene()
for m in list(bpy.data.materials): bpy.data.materials.remove(m)
HALL = import_glb(os.path.join(ASSETS, 'hall.glb'), 'H_')
HALL2 = import_glb(os.path.join(ASSETS, 'hall2.glb'), 'H2_') if os.path.exists(os.path.join(ASSETS, 'hall2.glb')) else []
bpy.context.view_layer.update()
HO = {o['_orig']: o for o in HALL}
HO2 = {o['_orig']: o for o in HALL2}
for n, o in HO2.items():
    if (o.type == 'EMPTY' and o.get('mark')) or (o.type == 'MESH' and o.get('col')): HO.setdefault(n, o)
HMARK = {n: o for n, o in HO.items() if o.type == 'EMPTY' and o.get('mark')}
HCOL = {n: o for n, o in HO.items() if o.type == 'MESH' and o.get('col')}
def wbb(o):
    ps = [o.matrix_world @ v.co for v in o.data.vertices]
    return [min(p.x for p in ps), max(p.x for p in ps), min(p.y for p in ps), max(p.y for p in ps), min(p.z for p in ps), max(p.z for p in ps)]
_vs, _ps = [], []
for n, o in HO.items():
    if o.type != 'MESH' or o.get('col') or not (n.startswith('hall_shell') or n.startswith('hall_in') or n.startswith('annex')) or o not in HALL: continue
    mw = o.matrix_world; base = len(_vs)
    _vs += [mw @ v.co for v in o.data.vertices]; _ps += [[base + i for i in p.vertices] for p in o.data.polygons]
BVH = BVHTree.FromPolygons(_vs, _ps)
print('HALLE', len(HMARK), 'Marken', len(HCOL), 'col', len(_ps), 'Flächen')

# ================================================================ Wände
# Wand w: Blickrichtung zur Wand, s = Weltkoordinate entlang der Wand (x bei N/S, y bei W/E), d = Abstand von der Backstein-Innenfläche in die Halle.
# Lokale Bauweise für Wandteile: Wandfläche bei y = 0, Teil ragt nach −y (zum Betrachter), x = rechts (vom Betrachter aus), z = Welthöhe.
WT = {'N': 0.0, 'S': PI, 'W': PI / 2, 'E': -PI / 2}
WN = {'N': Vector((0, -1, 0)), 'S': Vector((0, 1, 0)), 'W': Vector((1, 0, 0)), 'E': Vector((-1, 0, 0))}
def wpos(w, s, z, d=0.0):
    return {'N': Vector((s, 10.94 - d, z)), 'S': Vector((s, -10.94 + d, z)), 'W': Vector((-15.94 + d, s, z)), 'E': Vector((15.94 - d, s, z))}[w]

def front(w, s, z, hw, hh, n=6):
    """Wie weit ragt die Wand (Ziegel, Rahmen, Wellblech) im Rechteck s±hw, z±hh in die Halle? → d der vordersten Fläche."""
    best = 0.0; nrm = WN[w]; right = Vector((math.cos(WT[w]), math.sin(WT[w]), 0))
    for i in range(n):
        for j in range(n):
            p = wpos(w, s, z, .8) + right * (-hw + 2 * hw * i / (n - 1)) + Vector((0, 0, -hh + 2 * hh * j / (n - 1)))
            hit = BVH.ray_cast(p, -nrm, 1.5)
            if hit[0] is not None: best = max(best, .8 - hit[3])
    return best

def spread(bm, base=0.0, f=3.0, depth=.012):
    """Flache Lagen (Schrift, Foto, Zettel) dicht vor einer Fläche bei lokal y = base auseinanderziehen (Faktor f): sonst Z-Fighting
    auf Entfernung/schräg (schwarzes Flackern der Wandschriften, Leon 01.12.2026)."""
    for v in bm.verts:
        dy = v.co.y - base
        if -depth < dy <= 0: v.co.y = base + dy * f
    return bm

def onwall(bm, w, s, d=0.0):
    """Lokal gebautes Wandteil (Wand bei y = 0, Mitte bei x = 0, z = Welthöhe) an die Wand w setzen."""
    R(bm, WT[w]); return move(bm, wpos(w, s, 0, d))

ROOT = root('decor', kind='decor')
GROUPS = {}            # Gruppenname → (Objekt, Bodenteil?)
def done(k, name, floor, ground=True):
    o = k.done(f'decor.{name}', ROOT); GROUPS[name] = (o, floor, ground); return o
CHK = []               # (Name, x0, x1, y0, y1, z0, z1) Bodenflächen zur Prüfung
def colw(x0, x1, y0, y1, z0, z1, name=''):
    colx(ROOT, x0, x1, y0, y1, z0, z1); CHK.append((name, x0, x1, y0, y1, z0, z1))
def colr(cx, cy, sx, sy, z0, z1, rz=0.0, name=''):
    col(ROOT, sx, sy, z1 - z0, (cx, cy, (z0 + z1) / 2), rz=rz)
    c, s_ = abs(math.cos(rz)), abs(math.sin(rz)); ex, ey = (sx * c + sy * s_) / 2, (sx * s_ + sy * c) / 2
    CHK.append((name, cx - ex, cx + ex, cy - ey, cy + ey, z0, z1))

def xf(bm, rz=0.0, at=(0, 0, 0)):
    if rz: R(bm, rz)
    return move(bm, at)

# ================================================================ Möbel-Bausteine
def chair(k, x, y, face, seed=0, mat='decor_wood_c'):
    """Holzstuhl, Sitzfläche 0,46 m, schaut in Richtung face (rad, 0 = +x)."""
    rz = face - PI / 2                     # lokal: Vorderseite −y → Blick +y dreht… lokal vorn = +y
    parts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append((B(.035, .035, .44, sx * .19, sy * .19, 0), mat))
    parts.append((B(.44, .44, .04, 0, 0, .44), mat))
    for sx in (-1, 1): parts.append((B(.035, .035, .48, sx * .19, -.19, .48), mat))
    for z in (.74, .86): parts.append((B(.42, .025, .06, 0, -.19, z), mat))
    for sy in (-1, 1): parts.append((B(.02, .4, .025, sy * .19, 0, .12), mat))
    parts.append((B(.4, .02, .025, 0, .19, .12), mat))
    rnd = random.Random(seed); jit = rnd.uniform(-.12, .12)
    for bm, m in parts: k(xf(bm, rz + jit, (x, y, 0)), m, bev=(.006, 1))
    return rz + jit

def table_legs(k, cx, cy, w, d, h, mat='frame_dark', top='decor_wood_c', inset=.06):
    k(B(w, d, .035, cx, cy, h - .035), top, bev=(.008, 2))
    for sx in (-1, 1):
        for sy in (-1, 1): k(B(.04, .04, h - .035, cx + sx * (w / 2 - inset), cy + sy * (d / 2 - inset), 0), mat, bev=(.004, 1))
    k(B(w - 2 * inset, .025, .05, cx, cy + d / 2 - inset, h - .09), mat); k(B(w - 2 * inset, .025, .05, cx, cy - d / 2 + inset, h - .09), mat)

def cash_bundle(k, x, y, z, rz=0.0, h=.018):
    k(xf(B(.156, .067, h, 0, 0, 0), rz, (x, y, z)), 'cash', bev=(.002, 1))
    k(xf(B(.03, .069, h + .002, 0, 0, -.001), rz, (x, y, z)), 'cash_band')

def drum(k, x, y, mat, h=.88, r=.29, open_top=False, seed=0):
    rnd = random.Random(seed)
    if open_top:
        k(loft([circ(r, 0, 18, x, y), circ(r, h, 18, x, y), circ(r - .012, h, 18, x, y), circ(r - .012, .03, 18, x, y)], cap0=True, cap1=True, recalc=False), mat)
    else:
        k(CY(r, h, (x, y, h / 2), seg=18), mat, bev=(.008, 1))
        k(CY(.03, .012, (x + r * .55, y, h + .006), seg=8), 'gun_steel'); k(CY(.02, .01, (x - r * .5, y + .1, h + .005), seg=8), 'gun_steel')
    for z in (.02, h * .33, h * .66, h - .02): k(torus(r + .004, .01, at=(x, y, z), seg=18, seg2=4, axis='Z'), mat)
    for i in range(4):                    # Rostflecken / Kratzer
        a = rnd.uniform(0, 2 * PI); z = rnd.uniform(.1, h - .1)
        c = Vector((x + (r + .0015) * math.cos(a), y + (r + .0015) * math.sin(a), z)); t = Vector((-math.sin(a), math.cos(a), 0))
        L = rnd.uniform(.04, .1); hgt = rnd.uniform(.02, .06)
        k(plate([(-L, -hgt), (L, -hgt * .6), (L * .8, hgt), (-L * .7, hgt * .8)], c, t, (0, 0, 1), (math.cos(a), math.sin(a), 0), 0), 'decor_rust')

def can(k, x, y, mat, lying=False, a=0.0, crushed=False):
    if lying:
        bm = CY(.033, .12 if not crushed else .07, (0, 0, .033), 'X', seg=10); R(bm, a); k(move(bm, (x, y, 0)), mat)
    else:
        k(CY(.033, .12, (x, y, .06), seg=10), mat); k(CY(.028, .002, (x, y, .121), seg=10), 'gun_steel')

def butts(k, pts, z):
    for i, (x, y) in enumerate(pts):
        bm = CY(.0045, .025, (0, 0, .0045), 'X', seg=6); R(bm, i * 1.7); k(move(bm, (x, y, z)), 'decor_cig')

def pizza_box(k, x, y, z, rz=0.0, open_=False, seed=0, w=.4):
    k(xf(B(w, w, .045, 0, 0, 0), rz, (x, y, z)), 'decor_pizza', bev=(.004, 1))
    k(xf(B(.18, .1, .002, 0, 0, .045), rz, (x, y, z)), 'sign_red')
    k(xf(move(text_bm('PIZZA', height=.03, font='impact'), (0, 0, 0)), 0, (0, 0, 0)), 'paint_w') if False else None
    if open_:
        lid = B(.4, .4, .006, 0, .2, 0); R(lid, -1.9, 'X', (0, 0, 0)); move(lid, (0, .2, .045)); k(xf(lid, rz, (x, y, z)), 'decor_pizza')
        rnd = random.Random(seed)
        for i in range(2):
            a = i * 2.3 + .3
            sl = prism([(0, 0), (.16, -.05), (.16, .05)], .012); R(sl, PI / 2, 'X'); R(sl, a); k(move(sl, (x + .02 * math.cos(a), y, z + .046)), 'decor_cheese')
        k(dots_z([(x + rnd.uniform(-.1, .1), y + rnd.uniform(-.1, .1)) for _ in range(5)], z + .059, .012), 'decor_sauce')

def newspaper(k, x, y, z, rz=0.0, seed=0):
    rnd = random.Random(seed)
    k(xf(jitter(B(.38, .28, .006, 0, 0, 0), .003, seed=seed), rz, (x, y, z)), 'decor_news')
    for i in range(6): k(xf(dots_z([(-.12 + (i % 2) * .16, .08 - (i // 2) * .07)], .0065, .07, .02), rz, (x, y, z)), 'decor_ink' if i == 0 else 'frame_dark')

def crumple(k, x, y, z, s=.035, seed=0):
    k(move(jitter(dome(s, seg=7, rings=3, h=s * 1.6), s * .3, seed=seed), (x, y, z)), 'paper')

def trash_bag(k, x, y, s=1.0, seed=0):
    bm = dome(.24 * s, seg=12, rings=5, h=.42 * s); jitter(bm, .04 * s, seed=seed); k(move(bm, (x, y, 0)), 'decor_bag')
    k(move(cyl(.05 * s, .08 * s, seg=8, r2=.02 * s), (x, y, .4 * s)), 'decor_bag')

def wood_crate(k, cx, cy, z, w, d, h, rz=0.0, lid=True, label=None, label2=None, seed=0, straw=False):
    """Holzkiste aus Brettern mit Rahmenleisten und Schablonenschrift auf der Vorderseite (lokal −y)."""
    rnd = random.Random(seed); parts = []
    t = .022
    n = max(2, round(h / .14))
    for sy in (-1, 1):
        for i in range(n):
            z0 = i * h / n; parts.append((BX(-w / 2, w / 2, sy * d / 2 - (t if sy > 0 else 0), sy * d / 2 + (0 if sy > 0 else t), z0 + .003, z0 + h / n - .003), 'decor_crate' if (i + seed) % 3 else 'decor_crate_d'))
    for sx in (-1, 1):
        for i in range(n):
            z0 = i * h / n; parts.append((BX(sx * w / 2 - (t if sx > 0 else 0), sx * w / 2 + (0 if sx > 0 else t), -d / 2 + t, d / 2 - t, z0 + .003, z0 + h / n - .003), 'decor_crate'))
    parts.append((BX(-w / 2 + t, w / 2 - t, -d / 2 + t, d / 2 - t, .0, .02), 'decor_crate_d'))
    fw = .07; ft = .018
    for sy in (-1, 1):                     # Rahmenleisten außen
        yy = sy * (d / 2 + ft / 2)
        parts.append((BX(-w / 2, w / 2, yy - ft / 2, yy + ft / 2, 0, fw), 'decor_crate_d')); parts.append((BX(-w / 2, w / 2, yy - ft / 2, yy + ft / 2, h - fw, h), 'decor_crate_d'))
        for sx in (-1, 1): parts.append((BX(sx * w / 2 - (fw if sx > 0 else 0), sx * w / 2 + (0 if sx > 0 else fw), yy - ft / 2, yy + ft / 2, fw, h - fw), 'decor_crate_d'))
        parts.append((bar((-w / 2 + fw, yy, fw), (w / 2 - fw, yy, h - fw), .06, ft, nh=(0, sy, 0)), 'decor_crate_d'))
    if lid:
        for i in range(max(2, round(w / .16))):
            m = max(2, round(w / .16)); x0 = -w / 2 + i * w / m
            parts.append((BX(x0 + .003, x0 + w / m - .003, -d / 2 - ft, d / 2 + ft, h, h + t), 'decor_crate' if (i + seed) % 2 else 'decor_crate_d'))
        for x in (-w / 2 + .1, w / 2 - .1): parts.append((BX(x - .035, x + .035, -d / 2 - ft, d / 2 + ft, h + t, h + t + .015), 'decor_crate_d'))
    for bm, m in parts: k(xf(bm, rz, (cx, cy, z)), m, bev=(.003, 1))
    # Nägel
    nails = [(x, -d / 2 - ft - .001, zz) for x in (-w / 2 + .035, w / 2 - .035) for zz in (fw / 2, h - fw / 2)]
    for p in nails:
        bm = CY(.006, .003, p, 'Y', seg=6); k(xf(bm, rz, (cx, cy, z)), 'gun_steel')
    if label:
        tb = text_bm(label, height=min(.11, h * .22), width=w * .75, font='din'); move(tb, (0, -d / 2 - ft - .002, h * .62)); k(xf(tb, rz, (cx, cy, z)), 'decor_stencil')
    if label2:
        tb = text_bm(label2, height=min(.05, h * .1), width=w * .6, font='din'); move(tb, (0, -d / 2 - ft - .002, h * .36)); k(xf(tb, rz, (cx, cy, z)), 'decor_stencil')
        # Pfeile „oben“
        for sx in (-1, 1):
            ar = plate([(-.02, 0), (.02, 0), (.02, .05), (.04, .05), (0, .09), (-.04, .05), (-.02, .05)], (sx * (w / 2 - .14), -d / 2 - ft - .002, h * .3),
                       (1, 0, 0), (0, 0, 1), (0, -1, 0), 0)
            k(xf(ar, rz, (cx, cy, z)), 'decor_stencil')
    if straw:
        rnd = random.Random(seed + 9); bm = bmesh.new()
        for i in range(130):
            px, py = rnd.uniform(-w / 2 + .04, w / 2 - .04), rnd.uniform(-d / 2 + .04, d / 2 - .04); a = rnd.uniform(0, PI); L = rnd.uniform(.05, .12)
            pz = h - .02 + rnd.uniform(-.02, .05)
            c, s_ = math.cos(a), math.sin(a)
            bm.faces.new([bm.verts.new((px + c * L, py + s_ * L, pz + rnd.uniform(-.02, .02))), bm.verts.new((px - c * L, py - s_ * L, pz + rnd.uniform(-.02, .02))),
                          bm.verts.new((px - c * L - s_ * .006, py - s_ * L + c * .006, pz + .012))])
        k(xf(bm, rz, (cx, cy, z)), 'decor_straw')
        k(xf(jitter(BX(-w / 2 + .03, w / 2 - .03, -d / 2 + .03, d / 2 - .03, h * .4, h - .03), .015, seed=seed), rz, (cx, cy, z)), 'decor_straw')

# ================================================================ 1) Lounge vor dem Büro (x −10,45…−8,0, y −8,15…−3,9)
def build_lounge():
    k = Kit('lounge')
    # ---- Geldzähltisch an der Büro-Glaswand
    tx, ty = -10.1, -4.7
    table_legs(k, tx, ty, .7, 1.4, .76, top='steel_grey')
    k(B(.68, 1.36, .004, tx, ty, .76), 'rubber', bev=(.002, 1))
    # Geldzählmaschine
    mx, my = tx + .02, ty + .35
    k(B(.26, .24, .16, mx, my, .764), 'decor_counter', bev=(.02, 2))
    k(prism([(-.1, .16), (.1, .16), (.06, .24), (-.06, .24)], .2, y=-.1), 'decor_counter') if False else None
    hop = loft([[Vector((mx + dx, my + .04 + dy, .924)) for dx, dy in ((-.1, -.06), (.1, -.06), (.1, .06), (-.1, .06))],
                [Vector((mx + dx, my + .08 + dy, .99)) for dx, dy in ((-.1, -.04), (.1, -.04), (.1, .04), (-.1, .04))]], recalc=True)
    k(hop, 'frame_dark')
    k(B(.2, .06, .005, mx, my - .1, .9), 'frame_dark'); k(B(.14, .004, .04, mx, my + .1205, .86), 'screen') if False else None
    k(B(.12, .004, .035, mx - .03, my - .1215, .86), 'screen'); k(B(.035, .004, .035, mx + .07, my - .1215, .86), 'bench_green' if 'bench_green' in PAL else 'sign_y')
    k(B(.18, .1, .004, mx, my - .17, .784), 'frame_dark')
    for i in range(3): cash_bundle(k, mx, my - .16, .79 + i * .02, .0)
    for i in range(6):
        cash_bundle(k, mx - .14 + (i % 2) * .0, my + .02 + (i // 2) * .0, .925 + .0 * i, 0) if False else None
    k(B(.15, .06, .03, mx, my + .07, .95), 'cash')                                     # Scheine im Trichter
    # Bündel-Stapel und lose Bündel, Gummibänder, Taschenrechner, Notizblock
    for j, (bx_, by_, n) in enumerate(((tx - .15, ty - .05, 5), (tx + .12, ty - .1, 4), (tx - .15, ty - .3, 3), (tx + .1, ty - .38, 6))):
        for i in range(n): cash_bundle(k, bx_, by_, .764 + i * .019, (i % 2) * .05 + j * .3)
    for i in range(4): cash_bundle(k, tx + .05 + i * .03, ty - .55 + i * .02, .764, .6 + i * .4)
    for i, (x, y) in enumerate(((tx - .2, ty + .1), (tx - .17, ty + .13), (tx - .22, ty + .16))):
        k(torus(.022, .003, at=(x, y, .766), seg=10, seg2=3, axis='Z'), 'decor_band')
    k(B(.08, .14, .015, tx + .2, ty + .55, .764), 'frame_dark', bev=(.004, 1)); k(B(.06, .04, .002, tx + .2, ty + .59, .779), 'bench_lcd')
    k(dots_z([(tx + .18 + (i % 3) * .02, ty + .5 + (i // 3) * .018) for i in range(9)], .7795, .006, .005), 'paint_w')
    k(B(.15, .2, .008, tx - .2, ty + .55, .764), 'paper', bev=(.002, 1)); k(B(.15, .02, .01, tx - .2, ty + .65, .764), 'sign_red')
    for i in range(5): k(B(.11, .004, .001, tx - .2, ty + .6 - i * .03, .772), 'decor_ink')
    k(rod((tx - .1, ty + .5, .766), (tx - .02, ty + .58, .766), .004, 6), 'chrome')
    chair(k, -9.45, -4.6, PI, seed=1, mat='frame_dark')
    # Sporttasche mit Geld am Boden (südlich vom Tisch)
    bx_, by_ = -10.2, -5.62
    bag = loft([[Vector((bx_ + x, by_ + .14 * math.cos(a), .14 + .13 * math.sin(a))) for a in [i * 2 * PI / 10 for i in range(10)]] for x in (-.3, -.27, .27, .3)], True, True)
    for v in bag.verts: v.co.z = max(v.co.z, .0)
    k(bag, 'decor_duffel', bev=(.01, 1))
    k(tube([(bx_ - .12, by_, .27), (bx_ - .08, by_, .38), (bx_ + .08, by_, .38), (bx_ + .12, by_, .27)], .012, 6), 'decor_duffel')
    k(B(.5, .004, .03, bx_, by_ - .02, .265), 'chrome')
    for i in range(3): cash_bundle(k, bx_ - .1 + i * .08, by_ + .01, .25 + (i % 2) * .01, .2 * i)
    # ---- Pokertisch (Achteck) mit 4 Stühlen
    px, py = -9.15, -6.45
    oct_ = lambda r_, z: [Vector((px + r_ * math.cos(PI / 8 + i * PI / 4), py + r_ * math.sin(PI / 8 + i * PI / 4), z)) for i in range(8)]
    k(loft([oct_(.6, .72), oct_(.66, .74), oct_(.66, .78), oct_(.6, .8), oct_(.53, .8), oct_(.53, .775)], cap1=True, recalc=True), 'decor_rail')
    k(loft([oct_(.535, .776)], cap0=False, cap1=True, recalc=False) if False else bmesh.new(), 'decor_felt')
    fb = bmesh.new(); fb.faces.new([fb.verts.new(p) for p in oct_(.535, .776)]); k(fb, 'decor_felt')
    k(loft([oct_(.6, .72), oct_(.6, .74)], cap0=True), 'decor_wood_c')
    k(CY(.07, .66, (px, py, .38), seg=10), 'decor_wood_c', bev=(.01, 1)); k(CY(.3, .05, (px, py, .025), seg=16, r2=.24), 'decor_wood_c', bev=(.01, 1))
    for i in range(8):
        a = PI / 8 + i * PI / 4; k(CY(.012, .01, (px + .63 * math.cos(a), py + .63 * math.sin(a), .801), seg=8), 'chrome')
    # Karten: 5 offen in der Mitte, verdeckte Hände, Stapel
    for i in range(5): k(B(.056, .08, .0015, px - .13 + i * .065, py + .02, .777), 'decor_card')
    for i in range(5): k(B(.02, .02, .0005, px - .13 + i * .065, py + .035, .7786), 'sign_red' if i % 2 else 'frame_dark')
    for j, a in enumerate((0, PI / 2, PI, 1.5 * PI)):
        cx, cy = px + .36 * math.cos(a), py + .36 * math.sin(a)
        for i in range(2): k(xf(B(.056, .08, .0015, 0, 0, 0), a + PI / 2 + (i - .5) * .3, (cx + i * .01, cy, .777 + i * .002)), 'decor_card_b')
        cols = ('decor_chip_r', 'decor_chip_b', 'decor_chip_w', 'decor_chip_k')
        for s_ in range(3):
            sx, sy = cx + .12 * math.cos(a + PI / 2) * (s_ - 1) - .1 * math.cos(a), cy + .12 * math.sin(a + PI / 2) * (s_ - 1) - .1 * math.sin(a)
            for c_ in range(3 + (s_ + j) % 4): k(CY(.02, .0034, (sx, sy, .7787 + c_ * .0036), seg=10), cols[(s_ + j + c_ // 3) % 4])
    for i in range(10): k(CY(.02, .0034, (px + .05 + (i % 4) * .012, py - .12 + (i % 3) * .01, .7787 + (i // 4) * .0036), seg=10), ('decor_chip_r', 'decor_chip_b', 'decor_chip_k')[i % 3])
    for i in range(8): k(B(.056, .08, .0015, px + .2, py + .18, .777 + i * .0016), 'decor_card_b')
    # Aschenbecher, Zigaretten, Whisky, Gläser, Zigarettenschachteln
    ax_, ay_ = px - .2, py - .25
    k(loft([circ(.06, .776, 12, ax_, ay_), circ(.065, .81, 12, ax_, ay_), circ(.05, .81, 12, ax_, ay_), circ(.045, .79, 12, ax_, ay_)], cap0=True, cap1=True, recalc=False), 'glass')
    k(CY(.045, .004, (ax_, ay_, .79), seg=12), 'decor_ash')
    butts(k, [(ax_ + .02, ay_ + .01), (ax_ - .015, ay_ + .02), (ax_, ay_ - .02)], .797)
    cg = CY(.0045, .07, (0, 0, .0045), 'X', seg=6); R(cg, .5); k(move(cg, (ax_ + .07, ay_ + .02, .806)), 'decor_cig')
    k(CY(.005, .006, (ax_ + .1, ay_ + .04, .8065), 'X', seg=6), 'decor_ember')
    for (x, y, a) in ((px + .28, py - .2, .4), (px - .32, py + .22, -.7)):
        k(xf(B(.055, .088, .022, 0, 0, 0), a, (x, y, .776)), 'decor_cig_pack', bev=(.003, 1)); k(xf(B(.056, .03, .023, 0, .03, 0), a, (x, y, .776)), 'paint_w')
    wx_, wy_ = px + .05, py + .28
    k(loft([circ(.04, .776, 12, wx_, wy_), circ(.04, .95, 12, wx_, wy_), circ(.016, 1.0, 12, wx_, wy_), circ(.014, 1.04, 12, wx_, wy_)], True, True), 'decor_whisky')
    k(CY(.0145, .018, (wx_, wy_, 1.04), seg=10), 'frame_dark'); k(CY(.041, .07, (wx_, wy_, .85), seg=12), 'decor_poster')
    for (x, y, f) in ((px - .3, py - .05, .6), (px + .3, py + .05, .3), (px - .05, py - .33, 0)):
        k(loft([circ(.03, .776, 10, x, y), circ(.032, .86, 10, x, y), circ(.028, .86, 10, x, y), circ(.026, .79, 10, x, y)], cap0=True, cap1=True, recalc=False), 'glass')
        if f: k(CY(.026, .03 * f + .002, (x, y, .79 + .015 * f), seg=10), 'decor_whisky')
    for a in (PI / 2, -PI / 2, 0, PI):
        chair(k, px + .85 * math.cos(a), py + .85 * math.sin(a), a + PI, seed=int(a * 10) + 3)
    # ---- Pendelleuchte über dem Pokertisch (Kabel bis zum Dach)
    lz = 1.72; roof = 9.0 - 2.0 * abs(py) / 11.0 + .1
    k(loft([circ(.3, lz, 20, px, py), circ(.26, lz + .08, 20, px, py), circ(.08, lz + .2, 20, px, py)], recalc=False), 'decor_shade')
    k(loft([circ(.29, lz + .002, 20, px, py), circ(.25, lz + .08, 20, px, py), circ(.075, lz + .19, 20, px, py)], recalc=False, flip=True), 'paint_w')
    k(torus(.3, .008, at=(px, py, lz), seg=20, seg2=4, axis='Z'), 'brass')
    k(CY(.04, .06, (px, py, lz + .22), seg=10), 'brass'); k(dome(.06, at=(px, py, lz + .1), seg=10, rings=3), 'light_warm')
    k(rod((px, py, lz + .25), (px, py, roof), .005, 6), 'rubber')
    mark('light_poker', (px, py, lz + .05), ROOT, color='#ffd38a', power=120, kind='spot', aim=json.dumps([0, -1, 0]), angle=1.0)
    # ---- Sessel (abgewetzt) mit Getränkekiste als Beistelltisch
    sx_, sy_ = -9.95, -7.6; sa = math.atan2(py - sy_, px - sx_)
    rz = sa - PI / 2; parts = []
    parts.append((B(.74, .72, .3, 0, 0, .06), 'decor_leather', (.03, 2)))
    parts.append((B(.56, .56, .14, 0, .04, .36), 'decor_leather_d', (.05, 3)))
    parts.append((B(.74, .18, .55, 0, -.27, .36), 'decor_leather', (.05, 3)))
    for sx in (-1, 1): parts.append((B(.15, .7, .28, sx * .295, .01, .36), 'decor_leather', (.05, 3)))
    for sx in (-1, 1):
        for sy in (-1, 1): parts.append((CY(.025, .06, (sx * .31, sy * .29, .03), seg=8, r2=.018), 'decor_wood_c', None))
    parts.append((B(.12, .004, .1, .16, -.361, .62), 'steel_grey', None))                              # Klebeband-Flicken (Rücken)
    parts.append((B(.004, .2, .05, -.371, .1, .47), 'steel_grey', None))                               # Flicken Armlehne
    parts.append((B(.2, .1, .002, -.05, .14, .501), 'decor_leather_d', None))                          # Riss im Polster
    for bm, m, bv in parts: k(xf(bm, rz, (sx_, sy_, 0)), m, bev=bv)
    newspaper(k, sx_ + .05, sy_ - .02, .52, .7, seed=2)
    bcx, bcy = -9.15, -7.84   # ≥ 0,1 m vor dem Showroom-Zaun (zone_z_showroom_1 ab y −8,1)
    for i in range(2):
        z0 = i * .29
        bm = B(.4, .3, .28, bcx, bcy, z0); recess(bm, (0, 0, 1), .015, .2); k(bm, 'decor_beercrate', bev=(.008, 1))
        for sx in (-1, 1): k(B(.004, .1, .04, bcx + sx * .2, bcy, z0 + .2), 'frame_dark')
    for i in range(6): k(CY(.03, .04, (bcx - .12 + (i % 3) * .12, bcy - .07 + (i // 3) * .14, .55), seg=8), 'decor_bottle_b')
    pizza_box(k, bcx, bcy, .58, .2, open_=True, seed=4)
    can(k, -9.7, -7.25, 'decor_can_r', lying=True, a=.6, crushed=True); can(k, -8.75, -5.55, 'decor_can_g', lying=True, a=2.0)
    crumple(k, -9.9, -5.25, .02, seed=3); crumple(k, -8.6, -7.15, .02, seed=5)
    butts(k, [(-9.6, -7.2), (-9.55, -7.25), (-8.7, -7.0)], .0045)
    newspaper(k, -10.25, -6.95, .003, -.4, seed=7)
    # ---- Feuertonne (Ölfass mit Feuerkorb)
    fire_barrel(k, -8.35, -7.66, seed=1)
    mark('light_fire_1', (-8.35, -7.66, 1.12), ROOT, color='#ff8a2a', power=140, kind='point', flicker=1)
    o = done(k, 'lounge', True)
    # Physik
    colw(tx - .35, tx + .35, ty - .7, ty + .7, 0, .78, 'Geldtisch')
    colr(-9.45, -4.6, .46, .46, 0, .9, 0, 'Stuhl Geldtisch')
    colw(bx_ - .31, bx_ + .31, by_ - .15, by_ + .15, 0, .3, 'Tasche')
    colr(px, py, 1.22, 1.22, 0, .8, 0, 'Pokertisch')
    for a in (PI / 2, -PI / 2, 0, PI): colr(px + .85 * math.cos(a), py + .85 * math.sin(a), .44, .44, 0, .9, 0, 'Stuhl Poker')
    colr(sx_, sy_, .74, .74, 0, .92, rz, 'Sessel')
    colw(bcx - .2, bcx + .2, bcy - .15, bcy + .15, 0, .63, 'Getränkekiste')
    colr(-8.35, -7.66, .6, .6, 0, .98, 0, 'Feuertonne')
    return o

def fire_barrel(k, x, y, seed=0):
    rnd = random.Random(seed); h = .88
    drum(k, x, y, 'decor_drum_r', h=h, open_top=True, seed=seed)
    for i in range(10):                                   # Luftlöcher (glühend)
        a = i * 2 * PI / 10 + .3; z = .18 + (i % 2) * .14
        c = Vector((x + .2915 * math.cos(a), y + .2915 * math.sin(a), z)); t = Vector((-math.sin(a), math.cos(a), 0))
        k(plate([(-.025, -.025), (.025, -.025), (.025, .025), (-.025, .025)], c, t, (0, 0, 1), (math.cos(a), math.sin(a), 0), 0), 'decor_ember')
    k(torus(.27, .012, at=(x, y, h + .02), seg=16, seg2=4, axis='Z'), 'frame_dark')      # Rost (Feuerkorb)
    for i in range(6):
        a = i * PI / 3; k(rod((x + .27 * math.cos(a), y + .27 * math.sin(a), h + .02), (x + .3 * math.cos(a), y + .3 * math.sin(a), h + .16), .008, 5), 'frame_dark')
    k(torus(.3, .01, at=(x, y, h + .16), seg=16, seg2=4, axis='Z'), 'frame_dark')
    for i in range(5):                                    # Holzscheite
        a = i * 1.3 + rnd.uniform(-.2, .2); L = .36
        p0 = Vector((x - math.cos(a) * L / 2, y - math.sin(a) * L / 2, h - .02 + i * .03)); p1 = Vector((x + math.cos(a) * L / 2, y + math.sin(a) * L / 2, h + .03 + i * .02))
        k(rod(p0, p1, .035, 6), 'decor_log')
    k(CY(.2, .015, (x, y, h - .03), seg=12), 'decor_ember')
    for i in range(7):                                    # Flammen (stilisierte Zungen)
        a = i * 2 * PI / 7 + rnd.uniform(-.2, .2); rr_ = rnd.uniform(.02, .14); hh = rnd.uniform(.2, .38)
        c = Vector((x + rr_ * math.cos(a), y + rr_ * math.sin(a), h + .04))
        fl = loft([circ(.07, 0, 6), circ(.055, hh * .4, 6), circ(.02, hh * .85, 6), circ(.004, hh, 6)], cap0=True, cap1=True)
        bmesh.ops.scale(fl, vec=(1, .6, 1), verts=fl.verts); R(fl, a); move(fl, c); k(fl, 'decor_fire' if i % 3 else 'decor_ember')

# ================================================================ 2) Kundensofa im Schauraum (zwischen den Lochwänden, unter dem Leuchtschild)
def build_sofa():
    k = Kit('sofa'); cx, cy = -5.33, -10.33; rnd = random.Random(2)
    parts = [(B(1.9, .86, .3, 0, 0, .08), 'decor_leather', (.03, 2)), (B(1.86, .24, .5, 0, .3, .36), 'decor_leather', (.05, 3))]
    for sx in (-1, 1): parts.append((B(.2, .86, .34, sx * .85, 0, .36), 'decor_leather', (.05, 3)))
    for i in range(3): parts.append((B(.5, .6, .14, -.52 + i * .52, -.08, .38), 'decor_leather' if i != 1 else 'decor_leather_d', (.05, 3)))
    for i in range(3): parts.append((B(.5, .16, .38, -.52 + i * .52, .2, .46), 'decor_leather', (.05, 3)))
    for sx in (-1, 1):
        for sy in (-1, 1): parts.append((CY(.03, .08, (sx * .88, sy * .36, .04), seg=8, r2=.02), 'decor_wood_c', None))
    for bm, m, bv in parts: k(move(bm, (cx, cy, 0)), m, bev=bv)
    k(B(.14, .004, .12, cx + .42, cy - .38, .4), 'steel_grey'); k(B(.004, .1, .06, cx - .96, cy + .1, .55), 'steel_grey')    # Klebeband-Flicken
    k(move(jitter(B(.7, .5, .04, 0, 0, 0), .02, seed=3), (cx + .45, cy - .05, .52)), 'decor_card_b', bev=(.01, 1))          # Decke
    k(move(jitter(B(.4, .3, .05, 0, 0, 0), .02, seed=4), (cx - .5, cy - .05, .52)), 'decor_shade', bev=(.015, 1))           # Kissen
    newspaper(k, cx - .05, cy - .1, .525, .3, seed=11)
    can(k, cx - .85, cy - .65, 'decor_can_r'); crumple(k, cx + .7, cy - .7, .02, seed=8)
    o = done(k, 'sofa', True)
    colw(cx - .95, cx + .95, cy - .43, cy + .43, 0, .86, 'Sofa')
    return o

# ================================================================ 3) Holzkisten an der Nordwand (x −9,7…−8,4) + Ölfässer/Feuer in der Nordostecke
CX_, CY_ = -31.9, 1.0          # Halle 2: Nutz-Insel am Fußweg zum Labor (Vorschlag A; vorher unter der Galerie)
def build_crates():
    k = Kit('crates')
    wood_crate(k, CX_, CY_, 0, 1.2, .72, .7, rz=0, label='MACHINE PARTS', label2='THIS SIDE UP', seed=1)
    wood_crate(k, CX_ - .03, CY_ + .03, .76, .92, .6, .55, rz=.06, label='FRAGILE', label2='HANDLE WITH CARE', seed=2)
    wood_crate(k, CX_ + 1.45, CY_, 0, .9, .6, .5, rz=-.05, lid=False, label='FRAGILE', seed=3, straw=True)
    wood_crate(k, CX_ - .2, CY_ + 1.3, 0, 1.0, .7, .6, rz=.04, label='AUTO PARTS', label2='KEEP DRY', seed=7)
    lid = B(.9, .62, .022, 0, 0, 0); R(lid, 1.2, 'X'); k(move(lid, (-8.62, 9.15, .05)), 'decor_crate_d', bev=(.004, 1)) if False else None
    newspaper(k, CX_ + .9, CY_ - .65, .003, .3, seed=4); crumple(k, CX_ + 1.6, CY_ - .55, .02, seed=6)
    trash_bag(k, CX_ + 1.4, CY_ + 1.2, .8, seed=3); trash_bag(k, CX_ + 1.75, CY_ + 1.0, .62, seed=5)
    for i in range(3): k(xf(B(.03, .03, .2, 0, 0, 0), i * .9, (-8.75 + i * .05, 9.0, .0)), 'decor_crate_d') if False else None
    o = done(k, 'crates', True)
    colw(CX_ - .62, CX_ + .62, CY_ - .38, CY_ + .38, 0, .74, 'Kiste MACHINE PARTS')
    colr(CX_ - .03, CY_ + .03, .94, .64, .74, 1.34, .06, 'Kiste FRAGILE')
    colr(CX_ + 1.45, CY_, .94, .64, 0, .52, -.05, 'offene Kiste')
    colr(CX_ - .2, CY_ + 1.3, 1.06, .76, 0, .64, .04, 'Kiste AUTO PARTS')
    colw(CX_ + 1.15, CX_ + 1.98, CY_ + .8, CY_ + 1.45, 0, .34, 'Müllsäcke')
    return o

FX_, FY_ = -24.1, -1.6         # Halle 2: Ostende der Nutz-Insel (Vorschlag A; vorher südlich der Galerie-Treppe = jetzt Fahrweg/Kistenlager)
def build_ne():
    k = Kit('ne')
    fx, fy = FX_, FY_
    fire_barrel(k, fx, fy, seed=4)
    drum(k, fx - .75, fy + .55, 'decor_drum_b', seed=5); drum(k, fx - 1.35, fy + .7, 'decor_drum_r', seed=8)
    wood_crate(k, fx + 1.05, fy + .5, 0, .8, .55, .45, rz=-.3, label='SPARE PARTS', seed=6)
    for i in range(2):                                         # Getränkekisten als Hocker
        bm = B(.4, .3, .28, fx + .2 + i * .02, fy - .85, i * .29); recess(bm, (0, 0, 1), .015, .2); k(bm, 'decor_beercrate', bev=(.008, 1))
    bm = B(.4, .3, .28, fx - .85, fy - .45, 0); recess(bm, (0, 0, 1), .015, .2); k(bm, 'decor_beercrate', bev=(.008, 1))
    for (x, y, m) in ((fx + .35, fy - .3, 'decor_can_r'), (fx + .42, fy - .22, 'decor_can_g')): can(k, x, y, m)
    can(k, fx - .4, fy - .7, 'decor_can_r', lying=True, a=1.1, crushed=True); crumple(k, fx + .6, fy - .5, .02, seed=9)
    butts(k, [(fx + .3, fy - .5), (fx - .3, fy - .45), (fx + .1, fy - .55)], .0045)
    for i in range(3): k(xf(B(.46, .08, .08, 0, 0, i * .08), .3 + i * .5, (fx + .7, fy - .35, 0)), 'decor_log', bev=(.01, 1))
    mark('light_fire_2', (fx, fy, 1.12), ROOT, color='#ff8a2a', power=140, kind='point', flicker=1)
    o = done(k, 'camp', True)
    colr(fx, fy, .6, .6, 0, .98, 0, 'Feuertonne H2'); colr(fx - .75, fy + .55, .6, .6, 0, .9, 0, 'Fass H2'); colr(fx - 1.35, fy + .7, .6, .6, 0, .9, 0, 'Fass H2b')
    colr(fx + 1.05, fy + .5, .84, .6, 0, .5, -.3, 'Kiste H2'); colr(fx + .7, fy - .35, .48, .48, 0, .24, 0, 'Holzscheite')
    colw(fx + .0, fx + .42, fy - 1.0, fy - .7, 0, .57, 'Hocker'); colw(fx - 1.05, fx - .65, fy - .6, fy - .3, 0, .28, 'Hocker 2')
    return o

# ================================================================ 4) Pausenecke: Bier-Neon, Radio-Regal, Wanduhr, Pizza + Müllsack
def build_break():
    k = Kit('break')
    # Neon „BEER“ auf schwarzer Platte (Westwand, y −3,5…−2,4, z 2,1…2,6)
    s0, z0 = -2.93, 2.38; d0 = front('W', s0, z0, .56, .27)          # über dem Whiteboard der Hallen-Ereignisse (spot_whiteboard, z 1,0…1,8)
    bd = BX(-.54, .54, -.03, 0, z0 - .25, z0 + .25); recess(bd, (0, -1, 0), .03, .008); k(onwall(bd, 'W', s0, d0), 'decor_board', bev=(.01, 2))
    tb = text_bm('BEER', height=.18, width=.6, font='marker', extrude=.012, bevel_d=.004); move(tb, (-.12, -.05, z0 + .05)); k(onwall(tb, 'W', s0, d0), 'neon')
    tb = text_bm('COLD  ·  OPEN 24/7', height=.05, width=.7, font='din', extrude=.006, bevel_d=.002); move(tb, (0, -.05, z0 - .16)); k(onwall(tb, 'W', s0, d0), 'decor_neon_b')
    mug = torus(.08, .009, at=(0, 0, 0), seg=16, seg2=4, axis='Y'); move(mug, (.32, -.05, z0 + .03)); k(onwall(mug, 'W', s0, d0), 'decor_neon_y')
    for zz in (.11, -.05):
        k(onwall(rod((.32 + .0, -.05, z0 + zz + .0), (.52, -.05, z0 + zz), .009, 6), 'W', s0, d0), 'decor_neon_y') if False else None
    k(onwall(loft([[Vector((.32, -.05, z0 - .1)), Vector((.52, -.05, z0 - .1)), Vector((.52, -.05, z0 + .14)), Vector((.32, -.05, z0 + .14))]], recalc=False) if False else tube([(.25, -.05, z0 - .08), (.25, -.05, z0 + .12), (.4, -.05, z0 + .12), (.4, -.05, z0 - .08), (.25, -.05, z0 - .08)], .009, 6), 'W', s0, d0), 'decor_neon_y')
    k(onwall(tube([(.4, -.05, z0 + .07), (.46, -.05, z0 + .07), (.46, -.05, z0 - .03), (.4, -.05, z0 - .03)], .009, 6), 'W', s0, d0), 'decor_neon_y')
    for x in (-.45, -.15, .15, .45): k(onwall(CY(.006, .045, (x, -.035, z0 + .06), 'Y', seg=6), 'W', s0, d0), 'frame_dark')
    k(onwall(tube([(-.5, -.02, z0 - .2), (-.53, -.03, z0 - .4), (-.5, -.03, 1.0), (-.5, -.03, .45)], .006), 'W', s0, d0), 'rubber')
    mark('light_neon_beer', tuple(wpos('W', s0, z0, d0 + .25)), ROOT, color='#ff5a3c', power=35, kind='point')
    # Regal mit Radio über der Küchenzeile (y −1,5…−0,6)
    s1, z1 = -1.05, 2.12; d1 = front('W', s1, z1 - .08, .47, .1)
    k(onwall(BX(-.46, .46, -.26, 0, z1 - .025, z1), 'W', s1, d1), 'wood', bev=(.005, 1))
    for x in (-.36, .36):
        k(onwall(BX(x - .015, x + .015, -.006, 0, z1 - .16, z1 - .025), 'W', s1, d1), 'frame_dark')
        k(onwall(bar((x, -.005, z1 - .15), (x, -.22, z1 - .025), .025, .008, nh=(1, 0, 0)), 'W', s1, d1), 'frame_dark')
    rx_ = -.1; rbz = z1
    k(onwall(B(.42, .13, .2, rx_, -.12, rbz), 'W', s1, d1), 'frame_dark', bev=(.015, 2))
    for sx in (-1, 1):
        k(onwall(CY(.07, .01, (rx_ + sx * .13, -.188, rbz + .1), 'Y', seg=14), 'W', s1, d1), 'gun_steel')
        k(onwall(CY(.055, .012, (rx_ + sx * .13, -.19, rbz + .1), 'Y', seg=14), 'W', s1, d1), 'rubber')
    k(onwall(B(.12, .004, .05, rx_, -.187, rbz + .13), 'W', s1, d1), 'decor_neon_y')
    for i in range(4): k(onwall(B(.016, .01, .012, rx_ - .045 + i * .03, -.19, rbz + .06), 'W', s1, d1), 'chrome')
    k(onwall(tube([(rx_ - .17, -.12, rbz + .2), (rx_ - .17, -.12, rbz + .25), (rx_ + .17, -.12, rbz + .25), (rx_ + .17, -.12, rbz + .2)], .008, 6), 'W', s1, d1), 'chrome')
    k(onwall(rod((rx_ + .18, -.08, rbz + .2), (rx_ + .42, -.08, rbz + .38), .004, 5), 'W', s1, d1), 'chrome')
    for i, x in enumerate((.18, .25, .32)):
        k(onwall(loft([circ(.028, rbz, 10, x, -.12), circ(.028, rbz + .14, 10, x, -.12), circ(.01, rbz + .2, 10, x, -.12), circ(.01, rbz + .23, 10, x, -.12)], True, True), 'W', s1, d1), 'decor_bottle' if i != 1 else 'decor_bottle_b')
    k(onwall(CY(.04, .1, (-.38, -.12, rbz + .05), seg=12), 'W', s1, d1), 'bench_mug' if 'bench_mug' in PAL else 'sign_red')
    k(onwall(tube([(rx_ - .2, -.03, rbz + .05), (rx_ - .3, -.01, z1 - .03), (-.47, -.005, z1 - .04), (-.5, -.005, z1 + .3)], .004), 'W', s1, d1), 'rubber')
    # Wanduhr über dem Spind (y −4,0, z 2,3): Zeiger als Teile
    s2, z2 = -4.0, 2.3; d2 = front('W', s2, z2, .2, .2)
    k(onwall(CY(.19, .03, (0, -.015, z2), 'Y', seg=24), 'W', s2, d2), 'frame_dark', bev=(.006, 1))
    k(onwall(CY(.17, .002, (0, -.031, z2), 'Y', seg=24), 'W', s2, d2), 'paint_w')
    k(onwall(dots_y([(.15 * math.sin(i * PI / 6), z2 + .15 * math.cos(i * PI / 6)) for i in range(12)], -.0325, .006, .013), 'W', s2, d2), 'frame_dark')
    k(onwall(move(text_bm('C&C', height=.025, font='din'), (0, -.033, z2 + .07)), 'W', s2, d2), 'sign_red')
    k(onwall(CY(.012, .006, (0, -.034, z2), 'Y', seg=8), 'W', s2, d2), 'frame_dark')
    o = done(k, 'break', False, ground=False)
    cpiv = wpos('W', s2, z2, d2 + .036)
    for nm, L, wdt, dz in (('hand_h', .09, .012, .0), ('hand_m', .14, .008, .003)):
        hk = Kit(nm); hb = BX(-wdt / 2, wdt / 2, -.002 - dz, 0 - dz, -.02, L); R(hb, WT['W']); hk(move(hb, cpiv), 'frame_dark')
        h = hk.done(f'decor.clock.{nm}', ROOT, pivot=tuple(cpiv))
        h['part'] = nm; h['axis'] = 'x'; h['axis3'] = json.dumps([1, 0, 0]); h['cw'] = -1
        GROUPS[f'clock_{nm}'] = (h, False, False)
    # Pizza-Kartons + Müllsack am Boden (zwischen Mülleimer und Küchenzeile)
    k = Kit('break_floor')
    for i in range(3): pizza_box(k, -15.66, -1.775, i * .046, .03 * i - .03, w=.34)
    trash_bag(k, -15.5, -4.85, .8, seed=3) if False else None
    can(k, -15.7, -1.48, 'decor_can_g') if False else None
    o2 = done(k, 'break_floor', True)
    colw(-15.84, -15.48, -1.955, -1.595, 0, .14, 'Pizza')
    return o

# ================================================================ 5) Büro: Monitorwand mit Kamerabildern (Südwand innen, x −12,8…−11,2)
def build_monitors():
    k = Kit('monitors'); s, zc = -11.975, 1.85
    d = front('S', s, zc, .85, .45)
    for x in (-.6, .6): k(onwall(BX(x - .02, x + .02, -.03, 0, zc - .45, zc + .45), 'S', s, d), 'frame_dark', bev=(.005, 1))
    for z in (zc - .2, zc + .2): k(onwall(BX(-.8, .8, -.06, -.03, z - .02, z + .02), 'S', s, d), 'gun_metal', bev=(.004, 1))
    rnd = random.Random(4); feeds = 0
    for row, z in enumerate((zc - .18, zc + .18)):
        for c, x in enumerate((-.53, 0, .53)):
            k(onwall(BX(x - .26, x + .26, -.1, -.06, z - .16, z + .16), 'S', s, d), 'frame_dark', bev=(.008, 2))
            k(onwall(BX(x - .24, x + .24, -.1015, -.1, z - .14, z + .14), 'S', s, d), 'screen')
            # Kamerabild: dunkle Silhouetten (Regal, Tor, Person) + REC-Punkt + Zeitstempel
            y_ = -.1025; sh = []
            if (row + c) % 3 == 0: sh = [(-.2, -.12, -.05, .06), (.03, -.12, .2, .06), (-.2, .07, .2, .09)]
            elif (row + c) % 3 == 1: sh = [(-.22, -.14, .22, -.1), (-.12, -.1, .12, .1), (.14, -.1, .17, .02)]
            else: sh = [(-.22, -.14, -.12, .12), (-.05, -.12, .02, .03), (.08, -.14, .22, -.06)]
            for x0, z0, x1, z1 in sh: k(onwall(BX(x + x0, x + x1, y_ - .0005, y_, z + z0, z + z1), 'S', s, d), 'decor_feed')
            k(onwall(CY(.008, .001, (x - .2, y_ - .001, z + .115), 'Y', seg=8), 'S', s, d), 'decor_led')
            k(onwall(BX(x + .08, x + .21, y_ - .001, y_ - .0005, z + .11, z + .12), 'S', s, d), 'paint_w')
            k(onwall(move(text_bm(f'CAM {row * 3 + c + 1}', height=.018, font='din'), (x - .15, y_ - .0012, z - .12)), 'S', s, d), 'paint_w')
            feeds += 1
    k(onwall(tube([(-.3, -.06, zc - .34), (-.35, -.04, zc - .5), (-.4, -.03, 1.2), (-.5, -.02, .3)], .008), 'S', s, d), 'rubber')
    k(onwall(tube([(.3, -.06, zc - .34), (.25, -.04, zc - .55), (.2, -.03, 1.35)], .008), 'S', s, d), 'rubber')
    mark('light_monitors', tuple(wpos('S', s, zc, d + .35)), ROOT, color='#5fb8ff', power=25, kind='point')
    o = done(k, 'monitors', False, ground=False)
    a = wpos('S', s, zc, d); colw(a.x - .8, a.x + .8, max(a.y, -10.89), a.y + .11, zc - .35, zc + .35, 'Monitorwand')
    return o

# ================================================================ 6) Wandschmuck: Pinnwand, Fahndungsplakate, Graffiti
def pinboard(k, w, s, zc, W=1.4, H=.9, seed=0):
    d = front(w, s, zc, W / 2 + .03, H / 2 + .03); rnd = random.Random(seed)
    def P(bm): return onwall(spread(bm, -.02), w, s, d)
    k(P(BX(-W / 2, W / 2, -.02, 0, zc - H / 2, zc + H / 2)), 'decor_cork', bev=(.004, 1))
    for (x0, x1, z0, z1) in ((-W / 2 - .03, W / 2 + .03, zc + H / 2, zc + H / 2 + .03), (-W / 2 - .03, W / 2 + .03, zc - H / 2 - .03, zc - H / 2),
                             (-W / 2 - .03, -W / 2, zc - H / 2, zc + H / 2), (W / 2, W / 2 + .03, zc - H / 2, zc + H / 2)):
        k(P(BX(x0, x1, -.03, 0, z0, z1)), 'wood_d', bev=(.006, 1))
    y = -.021
    # Stadtkarte mit Straßen, Fluss, Park, Markierungen
    mx0, mx1, mz0, mz1 = -.62, .05, zc - .38, zc + .36
    k(P(plate([(mx0, mz0), (mx1, mz0), (mx1, mz1), (mx0, mz1)], (0, y, 0), (1, 0, 0), (0, 0, 1), (0, -1, 0), 0)), 'decor_map')
    k(P(plate([(mx0, mz0 + .25), (mx0 + .3, mz0 + .32), (mx1, mz0 + .2), (mx1, mz0 + .26), (mx0 + .3, mz0 + .38), (mx0, mz0 + .31)], (0, y - .0005, 0), (1, 0, 0), (0, 0, 1), (0, -1, 0), 0)), 'decor_map_w')
    k(P(plate([(mx0 + .4, mz0 + .5), (mx0 + .58, mz0 + .5), (mx0 + .58, mz0 + .66), (mx0 + .4, mz0 + .66)], (0, y - .0005, 0), (1, 0, 0), (0, 0, 1), (0, -1, 0), 0)), 'decor_map_g')
    for i in range(6):
        xx = mx0 + .06 + i * .11; k(P(BX(xx - .004, xx + .004, y - .001, y - .0005, mz0, mz1)), 'paint_w')
    for i in range(6):
        zz = mz0 + .06 + i * .12; k(P(BX(mx0, mx1, y - .0012, y - .0007, zz - .004, zz + .004)), 'paint_w')
    pins = [(mx0 + .17, mz0 + .55), (mx0 + .5, mz0 + .14), (mx0 + .28, mz0 + .66)]
    for (x, z) in pins: k(P(CY(.018, .002, (x, y - .0015, z), 'Y', seg=10)), 'decor_string')
    # Fotos (Polaroid), Notizzettel, Zeitungsausschnitt
    photos = [(.22, zc + .25, .1), (.45, zc + .22, -.08), (.3, zc - .02, .05), (.55, zc - .1, -.12), (.2, zc - .28, .07)]
    for i, (x, z, a) in enumerate(photos):
        ca, sa = math.cos(a), math.sin(a)
        k(P(plate([(-.07, -.085), (.07, -.085), (.07, .085), (-.07, .085)], (x, y - .002 - i * .0004, z), (ca, 0, sa), (-sa, 0, ca), (0, -1, 0), 0)), 'paint_w')
        k(P(plate([(-.058, -.045), (.058, -.045), (.058, .07), (-.058, .07)], (x, y - .0025 - i * .0004, z), (ca, 0, sa), (-sa, 0, ca), (0, -1, 0), 0)), 'decor_photo')
        sil = [(0, .055), (.02, .045), (.022, .025), (.012, .012), (.045, -.005), (.05, -.045), (-.05, -.045), (-.045, -.005), (-.012, .012), (-.022, .025), (-.02, .045)]
        k(P(plate(sil, (x, y - .003 - i * .0004, z), (ca, 0, sa), (-sa, 0, ca), (0, -1, 0), 0)), 'frame_dark')
        if i in (1, 3): k(P(plate([(-.05, -.002), (.05, -.002), (.05, .002), (-.05, .002)], (x, y - .0035 - i * .0004, z), (math.cos(a + .8), 0, math.sin(a + .8)), (-math.sin(a + .8), 0, math.cos(a + .8)), (0, -1, 0), 0)), 'decor_string')
        pins.append((x - .055 * ca + .075 * -sa * 0, z + .07))
        k(P(CY(.012, .012, (x, y - .009 - i * .0004, z + .07), 'Y', seg=8)), 'decor_string')
    for (x, z, a) in ((-.1, zc + .38, .05), (.62, zc + .36, -.1), (.08, zc - .38, .12)):
        ca, sa = math.cos(a), math.sin(a)
        k(P(plate([(-.05, -.05), (.05, -.05), (.05, .05), (-.05, .05)], (x, y - .002, z), (ca, 0, sa), (-sa, 0, ca), (0, -1, 0), 0)), 'decor_note')
    # rote Fäden zwischen den Nadeln
    for a_, b_ in ((0, 3), (0, 4), (1, 6), (2, 5), (1, 7), (3, 5)):
        p, q = pins[a_], pins[b_]
        k(P(tube([(p[0], y - .012, p[1]), (q[0], y - .012, q[1])], .0018, 4)), 'decor_string')
    k(P(move(text_bm('TARGETS', height=.035, font='typewriter'), (.38, y - .002, zc + .4))), 'decor_ink')
    return d

def poster(k, w, s, zc, name='WANTED', reward='$ 50,000', seed=0, tilt=0.0):
    """Fahndungsplakat 0,42 × 0,6 m (vergilbtes Papier, Foto mit Silhouette, Text), mit Klebeband-Ecken."""
    W, H = .42, .6; d = front(w, s, zc, W / 2 + .02, H / 2 + .02) + .004; rnd = random.Random(seed)
    ca, sa = math.cos(tilt), math.sin(tilt)
    def P(bm, lift=0.0):
        spread(bm); R(bm, tilt, 'Y', (0, 0, zc)); return onwall(bm, w, s, d + lift)
    k(P(BX(-W / 2, W / 2, -.001, 0, zc - H / 2, zc + H / 2)), 'decor_poster')
    k(P(move(text_bm(name, height=.08, width=.36, font='impact'), (0, -.0015, zc + .23))), 'decor_ink')
    k(P(BX(-.13, .13, -.0015, -.001, zc - .1, zc + .17)), 'decor_ink')
    k(P(BX(-.12, .12, -.002, -.0015, zc - .09, zc + .16)), 'decor_photo')
    sil = [(0, .12), (.04, .105), (.045, .065), (.025, .035), (.1, -.0), (.11, -.09), (-.11, -.09), (-.1, -.0), (-.025, .035), (-.045, .065), (-.04, .105)]
    k(P(plate(sil, (0, -.0025, zc + .02), (1, 0, 0), (0, 0, 1), (0, -1, 0), 0)), 'frame_dark')
    for i in range(5): k(P(BX(-.1 + (i % 2) * .02, .02 + (i % 3) * .03, -.0015, -.001, zc + .14 - i * .02, zc + .143 - i * .02)), 'paint_w') if i == 0 else None
    k(P(move(text_bm('REWARD', height=.03, font='din'), (0, -.0015, zc - .14))), 'decor_ink')
    k(P(move(text_bm(reward, height=.05, width=.34, font='impact'), (0, -.0015, zc - .2))), 'sign_red')
    for i in range(3): k(P(BX(-.15, .15 - i * .04, -.0015, -.001, zc - .245 - i * .014, zc - .24 - i * .014)), 'decor_ink')
    for sx in (-1, 1):
        for sz in (-1, 1):
            a = sx * sz * .7
            k(P(plate([(-.03, -.01), (.03, -.01), (.03, .01), (-.03, .01)], (sx * (W / 2 - .01), -.002, zc + sz * (H / 2 - .01)), (math.cos(a), 0, math.sin(a)), (-math.sin(a), 0, math.cos(a)), (0, -1, 0), 0)), 'decor_band' if False else 'paper')
    # Eselsohr unten rechts
    k(P(plate([(W / 2 - .06, -H / 2), (W / 2, -H / 2), (W / 2, -H / 2 + .06)], (0, -.0018, zc), (1, 0, 0), (0, 0, 1), (0, -1, 0), 0)), 'decor_ink')

def graffiti(k, w, s, zc, text, height, width, fill, line='decor_spray_k', hi='decor_spray_w', shear=.2, font='impact', drips=6, seed=0, crown=False):
    sz = bm_size(text_bm(text, height=height, width=width, font=font, shear=shear))
    d = front(w, s, zc, sz[0] / 2 + .08, sz[1] / 2 + .12) + .004; rnd = random.Random(seed)
    def P(bm, lift): return onwall(spread(bm), w, s, d + lift)
    k(P(move(text_bm(text, height=height, width=width, font=font, shear=shear, grow=.09), (0, 0, zc)), 0), line)
    k(P(move(text_bm(text, height=height, width=width, font=font, shear=shear), (0, -.001, zc)), 0), fill)
    hb = text_bm(text, height=height, width=width, font=font, shear=shear)
    for v in hb.verts: v.co.z = v.co.z * .3 + height * .22
    k(P(move(hb, (0, -.0015, zc)), 0), hi)
    for i in range(drips):
        x = rnd.uniform(-sz[0] / 2 + .05, sz[0] / 2 - .05); L = rnd.uniform(.05, .22); top = zc - sz[1] * rnd.uniform(.3, .45)
        k(P(plate([(x - .006, top), (x + .006, top), (x + .004, top - L), (x, top - L - .012), (x - .004, top - L)], (0, -.0012, 0), (1, 0, 0), (0, 0, 1), (0, -1, 0), 0), 0), fill)
    if crown:
        cx, cz = -sz[0] / 2 + .05, zc + sz[1] / 2 + .1
        pts = [(-.12, 0), (.12, 0), (.14, .14), (.07, .07), (0, .16), (-.07, .07), (-.14, .14)]
        k(P(plate([(cx + x * 1.1, cz + z * 1.1 - .008) for x, z in pts], (0, 0, 0), (1, 0, 0), (0, 0, 1), (0, -1, 0), 0), 0), line)
        k(P(plate([(cx + x, cz + z) for x, z in pts], (0, -.001, 0), (1, 0, 0), (0, 0, 1), (0, -1, 0), 0), 0), 'decor_spray_y')
    return d

def build_wallart():
    k = Kit('wallart')
    pinboard(k, 'S', .02, 1.66, seed=1)
    poster(k, 'S', 11.25, 1.55, 'WANTED', '$ 50,000', seed=1, tilt=.03)
    poster(k, 'N', -15.15, 1.6, 'WANTED', '$ 25,000', seed=2, tilt=-.04)
    poster(k, 'S', -5.98, 1.55, 'WANTED', '$ 100,000', seed=3, tilt=.05)
    poster(k, 'S', -4.68, 1.5, 'MISSING', 'CALL 555-0137', seed=4, tilt=-.03)
    poster(k, 'S', 4.7, 1.52, 'WANTED', '$ 75,000', seed=5, tilt=.02)
    poster(k, 'W', -5.0, 1.85, 'WANTED', '$ 10,000', seed=6, tilt=-.05)
    graffiti(k, 'S', -2.75, 3.62, 'C&C', .3, .9, 'decor_spray_p', seed=1, crown=True, drips=4)
    graffiti(k, 'S', -8.0, 3.58, 'NO SNITCHES', .26, 2.3, 'decor_spray_r', shear=.15, seed=2, drips=5)
    graffiti(k, 'S', 9.85, 3.4, 'KINGS', .2, .6, 'decor_spray_y', shear=.25, seed=3, crown=True, drips=3)
    graffiti(k, 'S', 11.3, 2.2, '$$$', .22, .45, 'decor_spray_g', shear=.1, seed=4, drips=3)
    graffiti(k, 'S', 4.7, 2.28, 'C&C', .24, .55, 'decor_spray_b', seed=5, drips=3)
    graffiti(k, 'N', -15.0, .95, 'BLOCK 13', .16, .7, 'decor_spray_r', shear=.2, seed=6, drips=3)
    return done(k, 'wallart', False, ground=False)

# ================================================================ 7) Fenstergitter (alle hohen Fenster N/S/W)
HWIN = {'N': (-13.33, 8.0, 13.33), 'S': (-13.33, 2.67, 8.0, 13.33), 'W': (-8.25, -2.75)}      # nicht über Regalzone/Drop-Zone
def build_grilles():
    k = Kit('grilles')
    for w, ss in HWIN.items():
        for s in ss:
            z0, z1, hw = 3.5, 5.3, 1.4; d = front(w, s, (z0 + z1) / 2, hw + .05, .95) + .015
            def P(bm): return onwall(bm, w, s, d)
            fy = -.012
            for (x0, x1, za, zb) in ((-hw - .04, hw + .04, z0 - .04, z0), (-hw - .04, hw + .04, z1, z1 + .04), (-hw - .04, -hw, z0, z1), (hw, hw + .04, z0, z1)):
                k(P(BX(x0, x1, fy - .012, fy, za, zb)), 'frame_dark', bev=(.003, 1))
            for z in (z0 + .5, z1 - .5): k(P(BX(-hw, hw, fy - .01, fy, z - .02, z + .02)), 'frame_dark')
            n = 16
            for i in range(1, n):
                x = -hw + 2 * hw * i / n; k(P(CY(.011, z1 - z0, (x, fy - .016, (z0 + z1) / 2), seg=6)), 'frame_dark')
            for sx in (-1, 1):
                for z in (z0 - .02, z1 + .02):
                    k(P(BX(sx * (hw + .02) - .03, sx * (hw + .02) + .03, fy, d - .002, z - .02, z + .02)), 'frame_dark')
                    k(P(CY(.012, .01, (sx * (hw + .02), fy - .017, z), 'Y', seg=6)), 'gun_steel')
    return done(k, 'grilles', False, ground=False)

# ================================================================ 8) Überwachungskameras (Teil cam, schwenkt um die Hochachse)
CAMS = [('N', -15.35, 3.3, (-8.0, 3.0)), ('N', 15.15, 3.2, (6.0, 2.0)), ('S', 15.15, 3.2, (6.0, -3.0)),
        ('S', -10.15, 3.15, (-6.0, -4.0)), ('W', -3.0, 3.22, (-8.0, 0.0))]
def build_cams():
    out = []
    k = Kit('cam_mounts')
    pivots = []
    for i, (w, s, z, tgt) in enumerate(CAMS):
        d = front(w, s, z, .1, .12)
        k(onwall(BX(-.07, .07, -.02, 0, z - .1, z + .08), w, s, d), 'decor_cam', bev=(.006, 1))
        for x in (-.045, .045):
            for zz in (z - .07, z + .05): k(onwall(CY(.008, .005, (x, -.022, zz), 'Y', seg=6), w, s, d), 'gun_steel')
        k(onwall(rod((0, -.02, z), (0, -.24, z + .02), .018, 8), w, s, d), 'decor_cam')
        k(onwall(CY(.022, .05, (0, -.26, z + .0), seg=10), w, s, d), 'frame_dark')
        k(onwall(tube([(0, -.01, z - .1), (0, -.02, z - .25), (.03, -.02, z - .6)], .005), w, s, d), 'rubber')
        pivots.append(wpos(w, s, z, d + .26))
    done(k, 'cam_mounts', False, ground=False)
    for i, ((w, s, z, tgt), P) in enumerate(zip(CAMS, pivots)):
        ck = Kit(f'cam_{i}')
        hb = []
        hb.append((B(.04, .04, .06, 0, 0, -.06), 'frame_dark', (.005, 1)))
        body = B(.26, .11, .1, .1, 0, -.12); hb.append((body, 'decor_cam', (.012, 2)))
        hb.append((B(.3, .13, .012, .1, 0, -.017), 'decor_cam', (.004, 1)))
        hb.append((CY(.035, .02, (.235, 0, -.07), 'X', seg=12), 'frame_dark', None))
        hb.append((CY(.024, .004, (.246, 0, -.07), 'X', seg=12), 'lens', None))
        hb.append((CY(.006, .004, (.237, .04, -.04), 'X', seg=6), 'decor_led', None))
        hb.append((B(.08, .002, .03, .08, -.056, -.09), 'frame_dark', None))
        pan = math.atan2(tgt[1] - P.y, tgt[0] - P.x); tilt = math.atan2(P.z - 1.2, (Vector(tgt) - P.xy).length)
        for bm, m, bv in hb:
            R(bm, tilt, 'Y', (0, 0, -.06)); R(bm, pan); move(bm, P); ck(bm, m, bev=bv)
        o = ck.done(f'decor.cam_{i}', ROOT, pivot=tuple(P), part='cam', axis='z', axis3=[0, 1, 0], sweep=.6, speed=.25)
        GROUPS[f'cam_{i}'] = (o, False, False); out.append(o)
    return out

# ================================================================ 9) Deckenventilatoren (Teil blades dreht um die Hochachse)
FANS = [(-3.0, -1.6, 5.4, 1.5, 6), (5.0, -1.6, 5.4, 1.5, 6), (-9.35, -4.45, 3.7, .62, 4)]
def build_fans():
    for i, (x, y, z, Rb, nb) in enumerate(FANS):
        k = Kit(f'fan_{i}'); roof = 9.0 - 2.0 * abs(y) / 11.0 + .12
        k(CY(.025, roof - (z + .25), (x, y, (z + .25 + roof) / 2), seg=8), 'steel_grey')
        k(B(.16, .16, .03, x, y, roof - .2), 'steel_grey', bev=(.006, 1))
        k(CY(.17 if Rb > 1 else .1, .16, (x, y, z + .14), seg=16), 'decor_fan' if Rb > 1 else 'frame_dark', bev=(.015, 2))
        k(CY(.08, .06, (x, y, z + .24), seg=12), 'steel_grey')
        k(tube([(x + .05, y, z + .23), (x + .3, y + .1, z + .9), (x + .2, y + .1, roof - .3)], .007), 'rubber')
        done(k, f'fan_{i}', False, ground=False)
        bk = Kit(f'blades_{i}')
        bk(CY(.12 if Rb > 1 else .07, .05, (x, y, z + .03), seg=14), 'frame_dark' if Rb > 1 else 'brass', bev=(.008, 1))
        for j in range(nb):
            a = j * 2 * PI / nb
            if Rb > 1:
                bl = loft([[Vector((r_, -.09 * f, .0)), Vector((r_, .09 * f, .012)), Vector((r_, .09 * f, .022)), Vector((r_, -.09 * f, .016))]
                           for r_, f in ((.1, .6), (.35, 1.0), (Rb, .85))], True, True)
            else:
                bl = B(Rb - .08, .13, .008, (Rb + .08) / 2, 0, .02); R(bl, .12, 'X')
                bk(xf(B(.1, .03, .012, .1, 0, .015), a, (x, y, z)), 'brass')
            R(bl, a); bk(move(bl, (x, y, z)), 'decor_fan' if Rb > 1 else 'decor_wood_c', bev=(.004, 1) if Rb <= 1 else None)
        o = bk.done(f'decor.fan_{i}.blades', ROOT, pivot=(x, y, z), part='blades', axis='z', axis3=[0, 1, 0], spin=1.2 if Rb > 1 else 2.5)
        GROUPS[f'blades_{i}'] = (o, False, False)

# ================================================================ 10) Rohre und Kabel (Wände, Decke)
def build_pipes():
    k = Kit('pipes')
    # Leerrohr + Abzweigdosen an Nord-, Süd- und Westwand (vor den Stützen, d = 0,15)
    runs = [('S', -10.45, 15.2, 2.85), ('W', -10.85, -.75, 3.43)]
    for w, a, b, z in runs:
        d = .15
        k(onwall(CY(.022, b - a, ((a + b) / 2 - (0 if w in 'NW' else 0), -0, z), 'X', seg=8), w, 0, d) if False else bmesh.new(), 'decor_conduit')
        p0, p1 = wpos(w, a, z, d), wpos(w, b, z, d); k(rod(p0, p1, .022, 8), 'decor_conduit')
        p0, p1 = wpos(w, a, z - .06, d - .02), wpos(w, b, z - .06, d - .02); k(rod(p0, p1, .012, 6), 'rubber')
        n = int((b - a) / 1.6)
        for i in range(n + 1):
            s = a + (b - a) * i / n
            if any(abs(s - c_) < .3 for c_ in ((-10.67, -5.33, 0, 5.33, 10.67) if w in 'NS' else (-5.5, 0, 5.5))): continue
            bm = BX(-.015, .015, -d - .03, -.03, z - .09, z + .035); k(onwall(bm, w, s, 0), 'gun_steel')
        for s in (a, b) + tuple(a + (b - a) * f for f in (.33, .66)):
            k(onwall(BX(-.08, .08, -d - .05, -d + .05, z - .08, z + .08), w, s, 0), 'decor_conduit', bev=(.008, 1))
    # Abzweig Südwand hinunter zur Pinnwand-Ecke (x 0,95)
    k(rod(wpos('S', .95, 2.85, .15), wpos('S', .95, 1.32, .15), .018, 8), 'decor_conduit')
    k(onwall(BX(-.07, .07, -.2, -.1, 1.18, 1.32), 'S', .95, 0), 'paint_w', bev=(.008, 1))
    k(onwall(dots_y([(-.025, 1.25), (.025, 1.25)], -.2005, .012), 'S', .95, 0), 'frame_dark')
    # Decke: Sprinkler-Hauptrohr (rot) und Kabeltrasse quer durch die Halle unter dem First
    zs, ys = 7.55, .4
    k(rod((-9.6, ys, zs), (15.85, ys, zs), .05, 10), 'decor_pipe_r')
    for x in frange(-9.34, 14.67, 2.67):
        k(rod((x, ys, zs + .05), (x, ys, 9.1), .008, 5), 'steel_grey')
        k(torus(.055, .008, at=(x, ys, zs), seg=10, seg2=4, axis='X'), 'steel_grey')
        k(rod((x + .6, ys, zs - .05), (x + .6, ys, zs - .2), .012, 6), 'decor_pipe_r'); k(CY(.025, .02, (x + .6, ys, zs - .21), seg=8, r2=.01), 'brass')
    zt, yt = 7.4, -.45
    k(BX(-9.6, 15.85, yt - .15, yt + .15, zt - .006, zt), 'steel_grey')
    for sy in (-1, 1): k(BX(-9.6, 15.85, yt + sy * .15 - .004, yt + sy * .15 + .004, zt, zt + .06), 'steel_grey')
    for j in range(3): k(rod((-9.6, yt - .08 + j * .08, zt + .015), (15.85, yt - .08 + j * .08, zt + .015), .012, 6), 'rubber' if j != 1 else 'decor_pipe_r')
    for x in frange(-8.0, 14.0, 4.0):
        for sy in (-1, 1): k(rod((x, yt + sy * .15, zt + .06), (x, yt + sy * .15, 9.08), .007, 5), 'steel_grey')
    # durchhängende Kabel von der Trasse zu den Ventilatoren
    for (x, y, z, Rb, nb) in FANS[:2]:
        k(tube(sag((x, yt, zt), (x + .15, y + .1, z + .5), .5, 8), .01), 'rubber')
    o = done(k, 'pipes', False, ground=False)
    return o

# ================================================================ Hallenmitte + Neon (b_decor_mid.py, gleicher Namensraum)
_MID = os.path.join(HERE, 'b_decor_mid.py'); exec(compile(open(_MID).read(), _MID, 'exec'))

# ================================================================ Bauen
build_lounge(); build_sofa(); build_crates(); build_ne(); build_break(); build_monitors(); build_wallart(); build_grilles(); build_cams(); build_fans(); build_pipes(); build_mid()
bpy.context.view_layer.update()

# ================================================================ Prüfung gegen die Halle
def seg_rect_dist(p, q, r):
    """Abstand Strecke p–q zum Rechteck r = (x0, x1, y0, y1) in der Ebene (0 bei Schnitt)."""
    x0, x1, y0, y1 = r; p, q = Vector(p), Vector(q)
    def inside(a): return x0 <= a.x <= x1 and y0 <= a.y <= y1
    if inside(p) or inside(q): return 0.0
    corners = [Vector((x0, y0)), Vector((x1, y0)), Vector((x1, y1)), Vector((x0, y1))]
    def ss(a, b, c, d_):
        def cr(o, a_, b_): return (a_.x - o.x) * (b_.y - o.y) - (a_.y - o.y) * (b_.x - o.x)
        return (cr(a, b, c) * cr(a, b, d_) < 0) and (cr(c, d_, a) * cr(c, d_, b) < 0)
    for i in range(4):
        if ss(p, q, corners[i], corners[(i + 1) % 4]): return 0.0
    def pseg(a, b, c):
        ab = b - a; t = max(0, min(1, (c - a).dot(ab) / max(ab.length_squared, 1e-9))); return (a + ab * t - c).length
    return min([pseg(p, q, c) for c in corners] + [pseg(corners[i], corners[(i + 1) % 4], p) for i in range(4)] + [pseg(corners[i], corners[(i + 1) % 4], q) for i in range(4)])

def rect_poly(c, w, d, rz):
    ca, sa = math.cos(rz), math.sin(rz)
    return [Vector((c.x + ca * x - sa * y, c.y + sa * x + ca * y)) for x, y in ((-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2))]

def poly_overlap(A, Bp):
    for P_ in (A, Bp):
        for i in range(len(P_)):
            e = P_[(i + 1) % len(P_)] - P_[i]; n = Vector((-e.y, e.x))
            a = [n.dot(v) for v in A]; b = [n.dot(v) for v in Bp]
            if max(a) <= min(b) or max(b) <= min(a): return False
    return True

FOOT = {'rack': (3.1, .85), 'bench': (3.3, 1.2), 'pack': (2.3, 1.3), 'desk': (1.8, 1.8), 'safe': (.9, .7), 'pegwall': (3.3, .6),
        'spawn': (1.2, 1.2), 'staff': (.6, .6), 'chute': (5.0, 5.0), 'pad': (5.0, 5.0)}
def spot_polys():
    out = []
    for n, o in HMARK.items():
        if not n.startswith('spot_') or o.matrix_world.translation.z > .5: continue
        c = o.matrix_world.translation; rz = o.matrix_world.to_euler().z; key = n[5:].rsplit('_', 1)[0] if n[5:].rsplit('_', 1)[-1].isdigit() else n[5:]
        if key in ('bay', 'gate', 'belt', 'loader'): continue
        if o.get('foot'): w, d_ = json.loads(o['foot'])
        elif key == 'range':
            b = json.loads(o['bay']); out.append((n, [Vector((b[0], b[1])), Vector((b[2], b[1])), Vector((b[2], b[3])), Vector((b[0], b[3]))])); continue
        elif o.get('w') and o.get('d'): w, d_ = float(o['w']), float(o['d'])
        elif key in FOOT: w, d_ = FOOT[key]
        else: continue
        out.append((n, rect_poly(c, w, d_, rz)))
    return out

def nav_edges():
    pos = {n: o.matrix_world.translation.xy for n, o in HMARK.items() if n.startswith('nav_') and o.matrix_world.translation.z < 2.0}; E = set()   # Wege auf der Galerie (z 3,2) zählen nicht für den Boden
    for n, o in HMARK.items():
        if n in pos and o.get('links'):
            for m in json.loads(o['links']):
                if m in pos: E.add(tuple(sorted((n, m))))
    return [(a, b, pos[a], pos[b]) for a, b in E]

def lines():                                   # Band- und Verladeband-Strecken (0,7 m breit)
    out = []
    for pre in ('spot_belt_', 'spot_loader_1_', 'spot_loader_2_', 'spot_loader_3_'):
        pts = [HMARK[n].matrix_world.translation.xy for n in sorted(x for x in HMARK if x.startswith(pre))]
        out += [(pre, a, b) for a, b in zip(pts, pts[1:])]
    return out

def zone_segs():
    out = []
    for n, o in HMARK.items():
        if n.startswith('zone_'):
            c = o.matrix_world.translation.xy; rz = o.matrix_world.to_euler().z; L = float(o.get('len', 2.4)); t = Vector((math.cos(rz), math.sin(rz))) * L / 2
            out.append((n, c - t, c + t))
    return out

def check():
    bad = []
    names = {o.name for o in _desc(ROOT)}
    for n in ('light_fire_1', 'light_fire_2', 'light_poker', 'light_neon_beer', 'light_monitors', 'decor.clock.hand_h', 'decor.clock.hand_m') + \
             tuple(f'decor.cam_{i}' for i in range(len(CAMS))) + tuple(f'decor.fan_{i}.blades' for i in range(len(FANS))):
        if n not in names: bad.append(f'fehlt {n}')
    for o in _desc(ROOT):
        if o.get('part') and not o.get('axis'): bad.append(f'{o.name}: Teil ohne axis')
        if o.name.startswith('light_') and not (o.get('color') and o.get('power') and o.get('kind')): bad.append(f'{o.name}: Licht ohne color/power/kind')
    bad += check_cols([ROOT])
    if not any(m.name == 'neon' for g in GROUPS.values() for m in g[0].data.materials): bad.append('Material neon fehlt')
    if not any(m.name == 'screen' for g in GROUPS.values() for m in g[0].data.materials): bad.append('Material screen fehlt')
    SP, NV, LN, ZN = spot_polys(), nav_edges(), lines(), zone_segs()
    hc = [(n, wbb(o)) for n, o in HCOL.items() if not n.startswith(('col_roof', 'col_h2_roof'))]
    TRX = (-10.67, -5.33, 0.0, 5.33, 10.67)                     # Stahlstützen in den Wänden (Flansch ragt 0,10 m, Fuß 0,17 m in die Halle)
    for x in TRX: hc += [(f'Stütze N {x}', [x - .19, x + .19, 10.77, 11.0, 0, 7]), (f'Stütze S {x}', [x - .19, x + .19, -11.0, -10.77, 0, 7])]   # inkl. Fußplatte
    for y in (-5.5, 0.0, 5.5): hc.append((f'Stütze W {y}', [-16.0, -15.77, y - .19, y + .19, 0, 7]))
    for y in (-9.4, -3.0, 3.0, 9.4): hc.append((f'Stütze O {y}', [15.77, 16.0, y - .19, y + .19, 0, 7]))
    # Bodenflächen: alle col-Quader von decor + Bounding Box jeder Bodengruppe
    items = [c for c in CHK if c[5] < 2.0]
    for name, x0, x1, y0, y1, z0, z1 in items:
        r = (x0, x1, y0, y1); P = [Vector((x0, y0)), Vector((x1, y0)), Vector((x1, y1)), Vector((x0, y1))]
        in1 = x0 >= -15.94 and x1 <= 15.94; in2 = x0 >= -36.26 and x1 <= -16.36 and bool(HALL2)
        if not (in1 or in2) or y0 < -10.94 or y1 > 10.94: bad.append(f'{name}: außerhalb der Halle')
        for a, b, p, q in NV:
            dd = seg_rect_dist(p, q, r)
            if dd < .8: bad.append(f'{name}: {dd:.2f} m an Laufweg {a}–{b}')
        for n, poly in SP:
            if poly_overlap(P, poly): bad.append(f'{name}: auf {n}')
        for n, p, q in LN:
            if seg_rect_dist(p, q, r) < .55: bad.append(f'{name}: an Band {n}')
        for n, p, q in ZN:
            if seg_rect_dist(p, q, r) < .3: bad.append(f'{name}: an Bauzaun {n}')
        for n, bb in hc:
            if x0 < bb[1] - .01 and x1 > bb[0] + .01 and y0 < bb[3] - .01 and y1 > bb[2] + .01 and z0 < bb[5] - .01 and z1 > bb[4] + .01:
                bad.append(f'{name}: steckt in {n}')
    for i, a in enumerate(items):
        for b in items[i + 1:]:
            if a[1] < b[2] - .005 and a[2] > b[1] + .005 and a[3] < b[4] - .005 and a[4] > b[3] + .005 and a[5] < b[6] - .005 and a[6] > b[5] + .005 and a[0] != b[0]:
                bad.append(f'{a[0]} überlappt {b[0]}')
    for g, (o, floor, _) in GROUPS.items():        # jeder Eckpunkt der Bodengruppen (auch lose Dosen, Zeitungen) ≥ 0,8 m von Laufwegen
        if not floor: continue
        V = np.array([tuple(o.matrix_world @ v.co) for v in o.data.vertices]); V = V[V[:, 2] < 2.0][:, :2]
        for a, b, p, q in NV:
            P0, D = np.array(p), np.array(q) - np.array(p); t = np.clip(((V - P0) @ D) / max(D @ D, 1e-9), 0, 1)
            dmin = float(np.min(np.linalg.norm(V - (P0 + t[:, None] * D), axis=1)))
            if dmin < .8: bad.append(f'Gruppe {g}: Teil {dmin:.2f} m an Laufweg {a}–{b}')
    # Wandteile dürfen nicht in Fenster/Tore ragen: grob über die Gruppen-Bounding-Box der Kameras/Plakate entfällt (Raycast setzt sie vor die Wand)
    # gesperrte Flächen der Halle (crate/blender/hall_free.json, Blender-Achsen x0, y0, x1, y1) – wenn vorhanden
    fp = os.path.join(HERE, 'hall_free.json'); WALL_SPOTS = {'spot_neon'}
    if os.path.exists(fp):
        rects, segs = [], []
        def walk(v, nm=''):
            if isinstance(v, dict):
                if 'p' in v and 'w' in v: segs.append((v.get('name', nm), v['p'], float(v['w']))); return     # Laufweg = Strecke mit Breite, kein Rechteck
                if all(k_ in v for k_ in ('x0', 'y0', 'x1', 'y1')): rects.append((v.get('name', nm), v['x0'], v['y0'], v['x1'], v['y1'])); return
                for k_, w_ in v.items(): walk(w_, v.get('name', k_) if isinstance(k_, str) else nm)
            elif isinstance(v, (list, tuple)):
                if len(v) >= 4 and all(isinstance(a, (int, float)) for a in v[:4]): rects.append((nm, *v[:4])); return
                for w_ in v: walk(w_, nm)
        walk(json.load(open(fp)))
        print('hall_free.json:', len(rects), 'gesperrte Rechtecke,', len(segs), 'Laufweg-Strecken')
        for g, (o, floor, _) in GROUPS.items():
            if not floor: continue                       # Wandteile (Plakate, Neon, Rohre) liegen über den Flächen, sperren nichts am Boden
            V = np.array([tuple(o.matrix_world @ v.co) for v in o.data.vertices]); V = V[V[:, 2] < 2.0]
            for nm, p, wd in segs:
                P0, D = np.array(p[:2]), np.array(p[2:4]) - np.array(p[:2]); t = np.clip(((V[:, :2] - P0) @ D) / max(D @ D, 1e-9), 0, 1)
                dd = np.linalg.norm(V[:, :2] - (P0 + t[:, None] * D), axis=1)
                if (dd < wd / 2 + .2).any(): bad.append(f'Gruppe {g}: {int((dd < wd / 2 + .2).sum())} Punkte im Laufweg {nm} (Breite {wd})')
            for nm, a0, b0, a1, b1 in rects:
                if nm in WALL_SPOTS: continue   # hängt hoch an der Wand (Neon 3,9 m), sperrt den Boden darunter nicht
                xa, xb, ya, yb = min(a0, a1), max(a0, a1), min(b0, b1), max(b0, b1)
                hit = (V[:, 0] > xa) & (V[:, 0] < xb) & (V[:, 1] > ya) & (V[:, 1] < yb)
                if hit.any(): bad.append(f'Gruppe {g}: {int(hit.sum())} Punkte in gesperrter Fläche {nm} {[xa, ya, xb, yb]}')
    else: print('hall_free.json: (noch) nicht vorhanden')
    return bad

bad = check()
tri = {g: mesh_tris([o]) for g, (o, _, _) in GROUPS.items()}
total = sum(tri.values())
if total > 170000: bad.append(f'decor: {total} Dreiecke > 170000')     # 90k → 170k: Hallenmitte detailliert + Neon (Leons Wunsch 01.12.2026)
print('CHECK', 'OK' if not bad else 'FEHLER'); [print('  ', b) for b in bad]
for g in sorted(tri, key=lambda g: -tri[g]): print(f'STAT {g:14s} {tri[g]:6d} tris')
print(f'STAT gesamt {total} tris, {len([o for o in ROOT.children if o.get("col")])} col, {len([o for o in _desc(ROOT) if o.get("mark")])} Marken')

# ================================================================ AO, Abnutzung, Export
for g, (o, floor, ground) in GROUPS.items():
    ao(o, keep=[o], dist=.3, strength=.55, samples=16, ground=ground)
    wear(o, bottom=.35 if floor else 0, seed=len(g))
export_lib([ROOT], 'decor')

# ================================================================ Vorschau (nach dem Export): Halle dazu, Dach-Haut ausgeblendet
if '--nopreview' not in ARGS:
    prev_ao_materials()
    for o in HALL + HALL2:
        n = o['_orig']
        if o.get('col') or n.startswith(('hall_roof_roof', 'hall_roof_glass', 'hall_far', 'hall2_roof_roof', 'hall2_roof_glass')): o.hide_render = True
    for o in _desc(ROOT): o.hide_render = bool(o.get('col'))
    sc = bpy.context.scene
    def addlight(name, at, color, power, kind='point'):
        L = bpy.data.lights.new(name, 'POINT'); L.energy = power; L.color = tuple(_lin(int(color[i:i + 2], 16) / 255) for i in (1, 3, 5)); L.shadow_soft_size = .3
        o = bpy.data.objects.new(name, L); o.location = at; sc.collection.objects.link(o); o['nogame'] = 1; return o
    for n, o in HMARK.items():
        if n.startswith('light_hall') or n in ('light_office', 'light_racks', 'light_pack'): addlight('_L' + n, o.matrix_world.translation, o['color'], o['power'] * 1.2)
    for o in _desc(ROOT):
        if o.name.startswith('light_'): addlight('_L' + o.name, o.matrix_world.translation, o['color'], o['power'] * (3 if 'fire' in o.name else 2))
    try: sc.eevee.taa_render_samples = 24
    except Exception: pass
    V = [('decor-lounge', (-6.6, -3.0, 1.7), (-9.4, -6.3, .9), 26), ('decor-lounge-2', (-9.0, -9.0, 1.6), (-9.6, -5.0, 1.0), 24),
         ('decor-sofa', (-5.3, -7.2, 1.65), (-5.33, -10.6, 1.3), 30), ('decor-break', (-12.2, -.6, 1.7), (-15.9, -2.6, 1.6), 30),
         ('decor-showroom', (-5.0, -5.2, 2.0), (-5.3, -10.9, 2.4), 30), ('decor-workshop', (8.0, -6.0, 1.9), (9.0, -10.9, 2.3), 30),
         ('decor-h2-camp', (-21.0, 1.6, 1.75), (-24.6, -1.8, .8), 28), ('decor-h2-crates', (-27.6, 3.3, 1.55), (-31.4, .4, .7), 28), ('decor-office', (-12.3, -5.6, 1.6), (-12.2, -10.9, 1.8), 30),
         ('decor-pinboard', (.3, -7.8, 1.65), (.1, -10.9, 1.6), 30), ('decor-hall', (12.5, 7.5, 5.5), (-4.0, -4.0, 1.2), 22),
         ('decor-hall-2', (-14.5, 9.8, 2.2), (2.0, -4.0, 2.4), 22),
         ('decor-mid-a', (.6, .9, 1.75), (-2.6, -2.8, .5), 26), ('decor-mid-b', (1.0, -4.6, 1.7), (4.0, -2.0, .6), 26),
         ('decor-mid-d', (4.0, .2, 1.7), (6.8, 2.9, .8), 26), ('decor-mid-all', (-9.0, 4.5, 4.2), (2.0, -1.5, .5), 20),
         ('decor-neon-east', (30.0, 1.5, 3.0), (16.3, 1.5, 5.8), 24), ('decor-neon-blade', (24.0, 6.0, 4.0), (16.4, 10.2, 5.8), 30),
         ('decor-neon-south', (-5.3, -22.0, 2.5), (-5.3, -11.4, 5.0), 30), ('decor-neon-in', (2.0, -6.0, 2.2), (5.0, 3.0, 5.4), 22)]
    only = [a for a in ARGS if a.startswith('decor-')]
    for name, eye, tgt, lens in V:
        if only and name not in only: continue
        preview(name, eye, tgt, lens=lens, res=(1280, 720), ground=False)
    # Draufsicht: Deko + Spots (blau), Laufwege (rot, 0,8-m-Saum hell), Zäune (gelb), Bänder (grün)
    if not only or 'decor-top' in only:
        for o in HALL + HALL2:
            n = o['_orig']
            if n.startswith(('hall_roof', 'hall_shell_tin', 'hall2_roof', 'hall2_shell_tin', 'hall2_gal')): o.hide_render = True
        ov = bpy.data.materials.new('_ov'); ov.use_nodes = True
        def ovmat(name, hexc):
            m = bpy.data.materials.new(name); m.use_nodes = True; b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
            c = tuple(_lin(int(hexc[i:i + 2], 16) / 255) for i in (1, 3, 5)); b.inputs['Base Color'].default_value = (*c, 1)
            b.inputs['Emission Color'].default_value = (*c, 1); b.inputs['Emission Strength'].default_value = 1.5; return m
        def ovobj(name, bm, m):
            me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m); o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); return o
        mr, mrs, mb, my, mg, mm = ovmat('_ovr', '#ff2a2a'), ovmat('_ovrs', '#ffb0b0'), ovmat('_ovb', '#2a6aff'), ovmat('_ovy', '#ffd21a'), ovmat('_ovg', '#22cc55'), ovmat('_ovm', '#ff2ad4')
        for a, b, p, q in nav_edges():
            p3, q3 = Vector((p.x, p.y, 2.3)), Vector((q.x, q.y, 2.3))
            ovobj('_nv', bar(p3, q3, .08, .02, nh=(0, 0, 1)), mr); ovobj('_nvs', bar(p3 - Vector((0, 0, .1)), q3 - Vector((0, 0, .1)), 1.6, .01, nh=(0, 0, 1)), mrs)
        for n, poly in spot_polys():
            for i in range(len(poly)):
                a, b = poly[i], poly[(i + 1) % len(poly)]; ovobj('_sp', bar((a.x, a.y, 2.35), (b.x, b.y, 2.35), .07, .02, nh=(0, 0, 1)), mb)
        for n, p, q in zone_segs(): ovobj('_zn', bar((p.x, p.y, 2.36), (q.x, q.y, 2.36), .12, .02, nh=(0, 0, 1)), my)
        for n, p, q in lines(): ovobj('_ln', bar((p.x, p.y, 2.36), (q.x, q.y, 2.36), .7, .02, nh=(0, 0, 1)), mg)
        for name, x0, x1, y0, y1, z0, z1 in CHK:
            for (a, b) in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
                ovobj('_ck', bar((a[0], a[1], 2.4), (b[0], b[1], 2.4), .05, .02, nh=(0, 0, 1)), mm)
        cam = bpy.data.objects.get('_prev_cam')
        preview('decor-top', (0, 0, 40), (0, 0, 0), lens=35, res=(1600, 1100), ground=False)
        cam = bpy.data.objects['_prev_cam']; cam.data.type = 'ORTHO'; cam.data.ortho_scale = 33.5; cam.rotation_euler = (0, 0, 0)
        sc.render.filepath = os.path.join(PREVIEW, 'decor-top.png'); bpy.ops.render.render(write_still=True)
        cam.location = (-26.3, 0, 40); cam.data.ortho_scale = 22.5; sc.render.resolution_x, sc.render.resolution_y = (1100, 1100)
        sc.render.filepath = os.path.join(PREVIEW, 'decor-top-h2.png'); bpy.ops.render.render(write_still=True)
print('DONE', 'CHECK OK' if not bad else 'CHECK FEHLER')
