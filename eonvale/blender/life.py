# Menschen (aus Teilen: Körper, Arme, Beine, Werkzeug, Last), Soldaten, Angreifer, Tiere und die Modelle der Ereignisse.
# Maße Mensch: 0.62 hoch, Hüfte y .19, Schulter (±.1, .385). Arme und Beine hängen am Ursprung nach unten. 't' färbt das Spiel ein.
from parts import *
SKIN = [0xf0c49a, 0xd9a070, 0xa66a42, 0xe8b489]
HAIR = [0x4a2f1c, 0x2a1d16, 0xb5773a, 0xd8b25a, 0x8a8a8a, 0x8f3f22]
HIP, SHO = .19, .385
def arm(k, age, skin=SKIN[0], sleeve='t', s=1):
    k.rod(0xf4f0e8 if sleeve == 't' else sleeve, (0, .012, 0), (s * .022, -.085, .006), .034, 6, .85, m='t' if sleeve == 't' else 'v'); k.rod(skin, (s * .022, -.08, .006), (s * .016, -.15, .022), .023, 6, .9); k.ball(skin, (s * .016, -.165, .026), .028, 0)
def leg(k, age, c=None):
    c = c or [SKIN[0], SKIN[0], 0x5a4a3a][age]; k.rod(c, (0, 0, 0), (0, -.12, 0), .036, 6, .85); k.box([HIDE2, 0x8a5a32, 0x4a3222][age], (0, -.19, .016), (.062, .075 if age == 2 else .045, .1), b=.012); age == 1 and k.rod(0x8a5a32, (-.0, -.13, .0), (0, -.1, 0), .034, 6)
def head(k, v, age, hat=None, hair=None, skin=None, beard=False, y=.4):
    skin = skin or SKIN[v % 4]; hair = hair or HAIR[(v * 2 + age) % 6]
    with k.at((0, y, 0)):
        k.rod(skin, (0, 0, 0), (0, .05, 0), .032, 6); k.blob(skin, (0, .115, 0), (.078, .085, .076), 2, .012); k.ball(tint(skin, .93), (0, .105, .08), .014, 0); [k.ball(0x2a1d16, (s * .03, .125, .07), .0105, 0) for s in (1, -1)]; [k.box(hair, (s * .03, .146, .07), (.026, .008, .01), (0, 0, s * -.15), b=0) for s in (1, -1)]; k.box(0xa8503a, (0, .077, .073), (.026, .007, .006), b=0); [k.ball(skin, (s * .078, .11, 0), .016, 0) for s in (1, -1)]
        if hat != 'helm': hat in ('hood', 'veil', 'cap') or k.blob(hair, (0, .152, -.016), (.084, .06, .08), 1, .07); k.blob(hair, (0, .105, -.05), (.076, .07, .045), 1, .07)
        if v % 2: k.blob(hair, (0, .06, -.062), (.055, .085, .03), 1, .08); k.ball(hair, (0, .18, -.06), .034, 1) if v == 1 else [k.tube(hair, [(s * .062, .12, -.01), (s * .075, .06, .015), (s * .062, -.0, .03)], [.02, .018, .008], 5) for s in (1, -1)]
        if beard: k.blob(hair, (0, .055, .05), (.052, .045, .032), 1, .1)
        if hat == 'straw': k.cyl(STRAW, (0, .165, 0), .15, .014, 12, .95); k.cyl(STRAW, (0, .175, 0), .078, .06, 10, .8); k.cyl(0xb5382e, (0, .177, 0), .08, .016, 10)
        elif hat == 'hood': k.cone(0xf4f0e8, (0, .12, -.01), .1, .15, 8, (-.2, 0, 0), m='t')
        elif hat == 'cap': k.cyl(0xf4f0e8, (0, .165, 0), .088, .045, 9, .85, m='t'); k.rod(0xf2ede0, (.06, .2, 0), (.12, .28, -.04), .01, 4, .4)
        elif hat == 'band': k.cyl(0xb5382e, (0, .14, 0), .086, .02, 10); k.rod(0xf2ede0, (.05, .15, -.05), (.07, .27, -.08), .014, 4, .3); k.rod(0xd98a2e, (.03, .15, -.06), (.03, .25, -.1), .012, 4, .3)
        elif hat == 'laurel': [k.blob(0x7fae4a, (math.cos(a) * .084, .155, math.sin(a) * .08), (.02, .009, .013), 0) for a in [i / 9 * TAU for i in range(9)]]
        elif hat == 'veil': k.blob(0xf2e8d4, (0, .145, -.02), (.092, .072, .086), 1, .03); k.blob(0xf2e8d4, (0, .05, -.06), (.065, .1, .035), 1, .05)
def torso(k, age, v, cloth='t', skirt=None):
    m = 't' if cloth == 't' else 'v'; c = 0xf4f0e8 if cloth == 't' else cloth; dress = v % 2 == 1
    k.cyl(c, (0, HIP + .035, 0), .092, .185, 9, .82, m=m, sq=.78); k.cyl(c, (0, HIP - (.115 if dress else .06), 0), .135 if dress else .112, .165 if dress else .1, 10, .7 if dress else .82, m=m, sq=.82); k.ball(c, (0, .4, 0), (.08, .03, .058), 1, 0, (0, 0, 0), m=m)
    k.cyl([HIDE2, 0xd9b04a, 0x4a3222][age], (0, HIP + .045, 0), .095, .026, 10, sq=.82); k.box(0xd9b04a if age else BONE, (0, HIP + .043, .078), (.03, .03, .012), b=0); k.box([HIDE, 0x8a5a32, 0x6b4a2e][age], (.085, HIP - .03, .03), (.035, .06, .05), b=.01)
    if age == 0: k.blob(HIDE, (-.02, .385, 0), (.11, .04, .085), 1, .12); k.beam(HIDE2, (-.08, .4, .05), (.06, HIP + .05, .085), .045, .016, 0); [k.ball(BONE, (math.sin(a) * .06, .395 - math.cos(a) * .015, .06), .011, 0) for a in (-.8, -.3, .3, .8)]
    elif age == 1: k.beam(0xf2e8d4, (-.085, .405, .045), (.07, HIP + .05, .085), .07, .018, 0); k.beam(0xf2e8d4, (-.085, .405, -.045), (.07, HIP + .05, -.085), .07, .018, 0); k.ball(0xd9b04a, (-.08, .41, .05), .016, 0)
    else: k.cyl(0xe8dcc0, (0, .395, 0), .058, .022, 9, 1.1, sq=.9); v in (1, 2) and k.box(0xe8dcc0, (0, HIP - .07, .092), (.11, .15, .014), (-.08, 0, 0), b=0); v == 3 and k.box(0xe8dcc0, (0, HIP - .06, .1), (.09, .14, .012), (-.14, 0, 0), b=0)
HATS = [[None, None, 'band', None], ['laurel', 'veil', None, None], ['hood', 'veil', 'straw', 'cap']]
def man(k, age, v): k.ao = .18; k.jit = .035; torso(k, age, v); head(k, v, age, HATS[age][v], beard=v == 2 or (v == 0 and age != 1))
def hero(k, age):
    k.ao = .18; k.jit = .03; torso(k, age, 0, [0xc9a878, 0xf4efe4, 0xe8dcc0][age]); head(k, 0, age, None, beard=False, hair=0x6b4226)
    P = [(-.085, .41, -.06), (.085, .41, -.06), (.135, .1, -.12), (.05, .06, -.17), (-.05, .06, -.17), (-.135, .1, -.12)]; k.add(P, [(0, 1, 2, 3, 4, 5), (5, 4, 3, 2, 1, 0)], 0xf4f0e8, 't'); k.cyl(0xf4f0e8, (0, .39, 0), .082, .04, 9, .85, m='t'); k.ball(0xd9b04a, (0, .4, .07), .02, 0)
    with k.at((0, .4, 0)):
        if age == 0: k.cyl(0xf4f0e8, (0, .145, 0), .088, .025, 10, m='t'); [k.rod(0xf2ede0, (x, .16, -.05), (x * 1.6, .3 - abs(x), -.07), .015, 4, .3) for x in (-.05, 0, .05)]
        elif age == 1: [k.blob(0xd9b04a, (math.cos(a) * .088, .155, math.sin(a) * .084), (.022, .011, .014), 0) for a in [i / 10 * TAU for i in range(10)]]
        else: k.cyl(0xd9b04a, (0, .16, 0), .084, .03, 10); [k.cone(0xd9b04a, (math.cos(a) * .08, .185, math.sin(a) * .08), .018, .04, 4) for a in [i / 6 * TAU for i in range(6)]]
# ---------- Werkzeuge: Ursprung = Hand, Stiel nach vorn/oben ----------
def stick(k, l=.34, c=WOOD, r=.011): k.rod(c, (0, -.06, -.02), (0, l - .06, .05), r, 5)
def t_axe(k): stick(k, .3); k.rock(STONE3, (0, .2, .07), (.025, .045, .06), 9, 0)
def t_axe2(k): stick(k, .34); k.box(0xc9ccd0, (0, .22, .075), (.016, .08, .08), (.2, 0, 0), b=0); k.box(IRON, (0, .23, .04), (.03, .06, .04), b=0)
def t_pick(k): stick(k, .36); k.beam(0x7d838c, (0, .25, -.07), (0, .31, .05), .028, .028, 0); k.beam(0x7d838c, (0, .31, .05), (0, .22, .16), .026, .026, 0)
def t_hammer(k): stick(k, .26); k.box(0x7d838c, (0, .17, .04), (.05, .055, .11), b=.008)
def t_hoe(k): stick(k, .46); k.box(0x7d838c, (0, .36, .09), (.1, .014, .08), (.5, 0, 0), b=0)
def t_sickle(k): stick(k, .14); k.tube(0xc9ccd0, [(0, .08, .03), (0, .17, .07), (0, .19, .15), (0, .12, .2)], [.013, .012, .01, .004], 4)
def t_basket(k): k.cyl(STRAW2, (0, -.1, .06), .065, .085, 8, 1.3); k.tube(DARK, [(-.08, -.02, .06), (0, .06, .06), (.08, -.02, .06)], .009, 4); [k.ball(k.pick([0xc0303a, 0xe6a52e]), (k.R(-.05, .05), -.01, .06 + k.R(-.05, .05)), .026, 0) for _ in range(7)]
def t_scroll(k): k.cyl(0xf2e8cf, (-.07, 0, .05), .02, .14, 7, 1, (0, 0, -PI / 2)); k.box(0xf7f0dc, (0, -.0, .09), (.13, .006, .09), (.5, 0, 0), b=0)
def t_book(k): k.box(0x8f3f2c, (0, 0, .06), (.16, .015, .11), (.4, 0, 0), b=0); k.box(0xf7f0dc, (0, .012, .065), (.145, .02, .1), (.4, 0, 0), b=0)
def t_staff(k): stick(k, .62, WOOD, .014); k.ball(0x7fd0c0, (0, .58, .06), .035, 0)
def t_sack(k): sack(k, (0, -.08, .07), 0xe4d4b0, .62)
def t_bread(k): k.box(WOOD2, (0, -.02, .1), (.2, .014, .14), b=0); [k.blob(0xc98a45, (x, .015, .1 + z), (.035, .025, .03), 0) for x in (-.05, .05) for z in (-.035, .035)]
def t_spear(k): k.rod(WOOD, (0, -.2, -.03), (0, .42, .06), .011, 5); k.cone(STONE3, (0, .42, .06), .026, .09, 4); k.cyl(HIDE2, (0, .4, .057), .018, .03, 5)
def t_sword(k): k.box(0xd5d9de, (0, .02, .02), (.026, .3, .01), (.25, 0, 0), b=0); k.box(0xd9b04a, (0, .01, .015), (.09, .02, .025), (.25, 0, 0), b=0); k.ball(0xd9b04a, (0, -.04, .005), .016, 0)
def t_sword2(k): k.box(0xe2e6ea, (0, .03, .02), (.034, .36, .012), (.25, 0, 0), b=0); k.box(IRON, (0, .015, .015), (.12, .022, .026), (.25, 0, 0), b=0); k.ball(IRON, (0, -.045, .003), .02, 0)
def t_bow(k): k.tube(WOOD2, [(0, -.17, -.02), (0, -.09, .05), (0, 0, .07), (0, .09, .05), (0, .17, -.02)], [.007, .012, .014, .012, .007], 5); k.rod(0xf2ede0, (0, -.17, -.02), (0, .17, -.02), .003, 3); k.rod(WOOD, (0, 0, -.04), (0, 0, .17), .005, 3); k.cone(0xc9ccd0, (0, 0, .17), .012, .03, 4, (PI / 2, 0, 0))
def t_horn(k): k.tube(BONE, [(0, 0, .02), (.02, .03, .1), (.05, .1, .15)], [.012, .025, .045], 6)
def c_wood(k): [log(k, (0, y, z), .34, .032, 0, mix(BARK, WOOD, k.R())) for y, z in ((0, .07), (0, .13), (.05, .1))]
def c_stone(k): k.rock(STONE2, (0, -.03, .11), (.09, .1, .08), 11)
def c_food(k): k.cyl(STRAW2, (0, -.05, .11), .075, .08, 8, 1.3); [k.ball(k.pick([0xc0303a, 0xe6a52e, 0x7fae4a]), (k.R(-.06, .06), .04, .11 + k.R(-.05, .05)), .03, 0) for _ in range(7)]
def c_ore(k): k.cyl(WOOD, (0, -.05, .11), .075, .09, 8, 1.2); [k.rock(k.pick([0xb0703c, 0x6d5a52]), (k.R(-.05, .05), .03, .11 + k.R(-.04, .04)), .035, 8) for _ in range(5)]
def shield(k, c=0xf4f0e8, r=.1, kind='round', m='t'):
    """An den linken Arm: Ursprung = Hand"""
    with k.at((.03, 0, .02), PI / 2):
        if kind == 'round': k.cyl(c, (0, 0, 0), r, .02, 12, .96, (PI / 2, 0, 0), m=m); k.cyl(0xd9b04a, (0, 0, -.004), r * 1.1, .016, 12, 1, (PI / 2, 0, 0)); k.ball(0xd9b04a, (0, 0, .02), .03, 0)
        elif kind == 'hide': k.blob(HIDE, (0, 0, .005), (r * .85, r * 1.15, .018), 1, .05); k.beam(BONE, (0, -r, .026), (0, r, .026), .02, .012, 0); [k.ball(0xa83a26, (q * .04, 0, .025), .018, 0) for q in (1, -1)]
        else: k.add([(-r * .8, r, 0), (r * .8, r, 0), (r * .8, 0, 0), (0, -r * 1.25, 0), (-r * .8, 0, 0), (0, r, .03), (0, -r * 1.1, .03)], [(0, 4, 3, 6, 5), (5, 6, 3, 2, 1), (1, 2, 3, 4, 0)], c, m); k.box(0xd9b04a, (0, -r * .6, .03), (.022, r * 1.4, .01), b=0); k.box(0xd9b04a, (0, r * .2, .03), (r * 1.2, .022, .01), b=0)
def gear(k, age, archer):
    """Rüstung über der Figur (gleicher Ursprung wie der Körper)"""
    k.ao = .12
    with k.at((0, .4, 0)):
        if age == 0: k.blob(HIDE2, (0, .165, -.015), (.093, .06, .09), 1, .08); archer or [k.tube(BONE, [(s * .07, .18, 0), (s * .14, .22, .0), (s * .15, .3, .02)], [.02, .015, .005], 5) for s in (1, -1)]; archer and [k.rod(0xf2ede0, (x, .18, -.06), (x * 2, .33, -.1), .014, 4, .3) for x in (-.03, .03)]
        elif age == 1: k.blob(0xc98a3a, (0, .16, -.008), (.094, .07, .092), 1, .01); k.cyl(0xc98a3a, (0, .12, -.01), .097, .03, 10); [k.box(0xc98a3a, (s * .075, .05, .03), (.022, .08, .05), b=0) for s in (1, -1)]; archer or [k.box(0xb5382e, (0, .2 + math.cos(a) * .05, -.02 - math.sin(a) * .1), (.028, .055, .05), (-a, 0, 0), b=0) for a in (-.6, -.1, .4, .9, 1.4)]
        elif archer: k.blob(0x4f6b3a, (0, .15, -.02), (.094, .075, .09), 1, .04); k.cone(0x4f6b3a, (0, .17, -.05), .07, .14, 7, (-1.0, 0, 0)); k.blob(0x4f6b3a, (0, .0, -.02), (.1, .04, .08), 1, .05)
        else: k.cyl(0xb9c0c8, (0, .07, 0), .09, .1, 10, 1.0); k.cone(0xb9c0c8, (0, .165, 0), .092, .085, 10); k.box(0x2a1d16, (0, .115, .085), (.12, .018, .012), b=0); k.box(0xd9b04a, (0, .07, .09), (.016, .12, .01), b=0); k.rod(0xb5382e, (0, .24, 0), (0, .31, -.06), .022, 5, .4)
    if archer: k.cyl(0x6b4a2e, (.03, .22, -.1), .035, .2, 7, 1.1, (.0, 0, -.25)); [k.rod(0xf2ede0, (.07 + i * .016, .41, -.1 + (i % 2) * .015), (.085 + i * .016, .47, -.1), .007, 3) for i in range(4)]
    elif age: k.cyl([0, 0xc98a3a, 0xb9c0c8][age], (0, HIP + .07, 0), .1, .15, 9, .86, sq=.84); [k.ball([0, 0xc98a3a, 0xb9c0c8][age], (s * .1, .4, 0), (.045, .035, .05), 1, 0, (0, 0, 0)) for s in (1, -1)]
    else: [k.box(BONE, (x, HIP + .07, .085), (.02, .12, .015), b=0) for x in (-.05, -.015, .02, .055)]
# ---------- Ganze Figuren (stehend) für Ereignisse und Angreifer ----------
def figure(k, p=(0, 0, 0), ry=0, age=1, v=0, cloth=0x3f78a8, hat=None, beard=False, arms=(0, 0), s=1., skin=None, hair=None, legs=True, hold=None):
    with k.at(p, ry, s):
        torso(k, age, v, cloth); head(k, v, age, hat, hair, skin, beard); 
        for i, q in enumerate((1, -1)):
            with k.at((q * .1, SHO, 0), 0, 1, -arms[i]):
                arm(k, age, skin or SKIN[v % 4], cloth, q)
                if i == 0 and hold:
                    with k.at((.016, -.165, .026), 0, 1, arms[0]): hold(k)
            if legs:
                with k.at((q * .045, HIP, 0)): leg(k, age)
def foe(k, kind):
    k.ao = .18; k.jit = .04
    if kind == 'tribe': torso(k, 0, 0, 0x5a3c34); head(k, 0, 0, 'band', 0x2a1d16, SKIN[1], True); [k.box(0xe8e0d0, (s * .045, .495, .074), (.012, .035, .006), b=0) for s in (1, -1)]; [k.rod(BONE, (s * .05, .42, -.06), (s * .12, .56, -.1), .014, 4, .3) for s in (1, -1)]
    elif kind == 'pirate': torso(k, 1, 0, 0x2f3a4a); head(k, 2, 1, None, 0x2a1d16, SKIN[1], True); k.blob(0xb5382e, (0, .555, -.01), (.09, .05, .086), 1, .02); k.blob(0xb5382e, (.03, .52, -.1), (.03, .05, .02), 0); k.box(0x1c1512, (.03, .515, .078), (.035, .025, .006), b=0)
    elif kind == 'horde': torso(k, 1, 0, 0x7a3a2a); head(k, 0, 1, None, 0x2a1d16, SKIN[1], True); k.blob(HIDE2, (0, .53, 0), (.1, .04, .1), 1, .12); k.cone(0x8a8f96, (0, .55, 0), .08, .1, 8)
    else: torso(k, 2, 0, 0x2a2f3a); gear(k, 2, False); k.box(0x7a1f1f, (0, HIP - .06, .1), (.1, .26, .012), b=0)
def legs4(k, pts, h, r, c, hoof=0x2a1d16, sw=None):
    for i, (x, z) in enumerate(pts):
        with k.part(f'leg{i}', (x, h, z)): k.rod(c, (0, .02, 0), (0, -h * .55, 0), r, 6, .75); k.rod(tint(c, .9), (0, -h * .5, 0), (0, -h + .02, 0), r * .72, 6, .9); k.cyl(hoof, (0, -h, 0), r * .9, .045, 6, .85)
def horse(k, c=0x7a4a2c, mane=0x2a1d16, rider=None, saddle=0xb5382e):
    k.ao = .4; legs4(k, [(.07, .17), (-.07, .17), (.07, -.17), (-.07, -.17)], .34, .036, c); k.blob(c, (0, .43, 0), (.115, .125, .25), 1, .03); k.blob(c, (0, .46, .17), (.095, .115, .11), 1, .03); k.tube(c, [(0, .5, .2), (0, .64, .31), (0, .7, .35)], [.075, .06, .05], 7); k.blob(c, (0, .71, .41), (.045, .055, .1), 1, .02); k.ball(0x2a1d16, (.04, .735, .41), .012, 0); k.ball(0x2a1d16, (-.04, .735, .41), .012, 0); [k.cone(c, (s * .028, .76, .35), .018, .05, 4) for s in (1, -1)]
    [k.box(mane, (0, .53 + i * .045, .17 + i * .035), (.022, .07, .05), (.5, 0, 0), b=0) for i in range(6)]; k.tube(mane, [(0, .5, -.24), (0, .45, -.32), (0, .28, -.35)], [.025, .035, .012], 5)
    if rider: k.box(saddle, (0, .53, 0), (.2, .035, .2), b=.01); k.box(saddle, (0, .4, 0), (.245, .15, .16), b=.01); rider()
def wolf(k, c=0x6f747c):
    k.ao = .25; legs4(k, [(.05, .12), (-.05, .12), (.05, -.12), (-.05, -.12)], .2, .025, tint(c, .85)); k.blob(c, (0, .25, 0), (.075, .08, .18), 1, .06); k.blob(tint(c, 1.15), (0, .27, .11), (.085, .095, .09), 1, .1); k.blob(c, (0, .34, .22), (.055, .055, .065), 1, .03); k.box(tint(c, 1.2), (0, .3, .28), (.045, .04, .08), b=.01); k.ball(0x1c1512, (0, .335, .325), .014, 0); [k.cone(c, (s * .035, .375, .2), .024, .06, 4) for s in (1, -1)]; [k.ball(0xf2d04a, (s * .027, .355, .272), .011, 0, m='g') for s in (1, -1)]; k.tube(c, [(0, .28, -.17), (0, .26, -.27), (0, .2, -.35)], [.025, .038, .01], 6)
def dragon(k):
    k.ao = .9; c, b = 0x8f2f2a, 0xe0b060; k.tube(c, [(0, .5, -1.5), (.1, .5, -1.1), (0, .55, -.7), (0, .62, -.3), (0, .68, .1), (0, .72, .45), (0, .9, .75), (0, 1.12, .95)], [.04, .1, .18, .27, .31, .26, .17, .14], 9); k.blob(b, (0, .52, .0), (.2, .2, .5), 1, .03); k.blob(c, (0, 1.2, 1.1), (.16, .14, .22), 1, .04); k.box(c, (0, 1.09, 1.28), (.16, .12, .3), b=.03); k.box(tint(c, .7), (0, 1.03, 1.26), (.13, .05, .26), b=.01); k.box(EMBER, (0, 1.08, 1.3), (.1, .02, .2), b=0, m='g'); [k.ball(0xffe070, (s * .11, 1.26, 1.2), .032, 0, m='g') for s in (1, -1)]; [k.tube(BONE, [(s * .08, 1.28, 1.0), (s * .14, 1.4, .88), (s * .16, 1.46, .7)], [.04, .028, .006], 5) for s in (1, -1)]
    [k.cone(b, (0, .66 + [0, .06, .16, .24, .27, .2, .1, .04][min(7, i)] + (i > 5) * (i - 5) * .16, -1.3 + i * .27), .05, .16, 4, (-.3, 0, 0)) for i in range(8)]; k.cone(c, (0, .5, -1.5), .13, .2, 4, (-PI / 2, 0, 0))
    for s in (1, -1):
        with k.part('wingL' if s > 0 else 'wingR', (s * .2, .85, .2)):
            P = [(0, 0, 0), (s * .7, .18, .25), (s * 1.5, .1, .05), (s * 1.25, .0, -.45), (s * .85, -.02, -.4), (s * .5, 0, -.62), (s * .05, -.05, -.5)]; k.add(P, [(0, 1, 6), (1, 5, 6), (1, 4, 5), (1, 3, 4), (1, 2, 3)] + [(6, 1, 0), (6, 5, 1), (5, 4, 1), (4, 3, 1), (3, 2, 1)], 0xb5503a); k.tube(c, [P[0], P[1], P[2]], [.06, .045, .015], 6); [k.rod(c, P[1], P[i], .022, 4, .5) for i in (3, 4, 5)]; k.cone(BONE, P[1], .03, .12, 4)
        k.rod(c, (s * .17, .55, -.1), (s * .28, .3, .02), .09, 6, .7); k.rod(c, (s * .28, .3, .02), (s * .26, .12, -.05), .055, 6, .8); [k.cone(BONE, (s * .26 + q * .05, .1, .0), .02, .1, 4, (PI / 2, 0, 0)) for q in (-1, 0, 1)]
def ram(k):
    k.ao = .5; [k.beam(WOOD, (x * .24, .16, z * .4), (0, .78, z * .4), .07, .07) for x in (1, -1) for z in (1, -1)]; k.box(WOOD, (0, .12, 0), (.5, .07, 1.0)); roof_ = roof
    with k.at((0, .62, 0), PI / 2): roof(k, 'plank', (0, 0, 0), 1.0, .6, .3, .08)
    with k.part('ram', (0, .42, .1)): k.rod(BARK, (0, 0, -.5), (0, 0, .55), .085, 8); k.cyl(IRON, (0, 0, .5), .1, .16, 8, .55, (PI / 2, 0, 0))
    [k.cyl(DARK, (s * .29 - .025, .13, z), .13, .05, 10, 1, (0, 0, -PI / 2)) for s in (1, -1) for z in (.33, -.33)]
# ---------- Tiere ----------
def quad(k, c, body, h, r, hd, pts, hoof=0x2a1d16, nose=None, horns=None, ears=.03, tail=True, spots=None):
    k.ao = .25; legs4(k, pts, h, r, tint(c, .9), hoof); k.blob(c, (0, h + body[1] * .7, 0), body, 1, .05); y, z, s = hd; k.rod(c, (0, h + body[1], body[2] * .7), (0, y, z), s * .8, 6, .85)
    with k.part('head', (0, y, z)):
        k.blob(c, (0, 0, .02), (s * .8, s * .85, s * 1.25), 1, .03); k.blob(nose or tint(c, 1.25), (0, -s * .25, s * 1.2), (s * .5, s * .45, s * .5), 0); [k.ball(0x1c1512, (q * s * .7, s * .25, s * .6), s * .17, 0) for q in (1, -1)]; [k.blob(tint(c, .85), (q * s * .95, s * .55, -s * .1), (ears, ears * .45, ears * .6), 0) for q in (1, -1)]
        if horns == 'cow': [k.tube(BONE, [(q * s * .5, s * .7, 0), (q * s * 1.1, s * 1.0, 0), (q * s * 1.2, s * 1.5, .01)], [.016, .013, .004], 4) for q in (1, -1)]
        if horns == 'deer': [k.tube(0x8a6a42, [(q * s * .4, s * .7, 0), (q * s * 1.3, s * 2.0, -.02), (q * s * 1.1, s * 3.2, .0)], [.013, .011, .004], 4) or k.rod(0x8a6a42, (q * s * 1.2, s * 1.9, -.02), (q * s * 2.0, s * 2.6, .02), .009, 4, .4) for q in (1, -1)]
        if horns == 'goat': [k.tube(0x8a7a62, [(q * s * .35, s * .7, 0), (q * s * .5, s * 1.5, -.03), (q * s * .6, s * 1.6, -.1)], [.015, .012, .004], 4) for q in (1, -1)]; k.cone(c, (0, -s * .6, s * .9), .012, -.05, 4) if False else None
    if tail: k.tube(c, [(0, h + body[1] * 1.1, -body[2] * .95), (0, h + body[1] * .4, -body[2] * 1.15)], [.014, .008], 4)
    if spots: [k.blob(spots, (s_ * body[0] * .75, h + body[1] * k.R(.5, 1.1), z_), (.035, .05, .065), 0, .1) for s_ in (1, -1) for z_ in (-.1, .07)]
F4 = lambda x, z: [(x, z), (-x, z), (x, -z), (-x, -z)]
def a_sheep(k): quad(k, 0xf2ede0, (.12, .115, .17), .14, .022, (.3, .2, .052), F4(.06, .1), nose=0x3a3230)
def a_cow(k): quad(k, 0xf2ead8, (.15, .15, .27), .24, .035, (.5, .34, .075), F4(.085, .18), nose=0xe0a0a0, horns='cow', spots=0x6b3f26)
def a_goat(k): quad(k, 0xb89a78, (.085, .09, .16), .19, .02, (.4, .22, .048), F4(.05, .1), horns='goat')
def a_deer(k): quad(k, 0xb5774a, (.085, .095, .18), .28, .02, (.58, .25, .05), F4(.05, .12), horns='deer', nose=0x3a2a20)
def a_boar(k): quad(k, 0x5a4536, (.1, .11, .19), .13, .026, (.27, .22, .07), F4(.06, .12), nose=0xb08878, ears=.035)
def a_hen(k, c=0xf2ead8):
    k.ao = .12; [k.rod(0xe0a030, (s * .025, 0, 0), (s * .025, .06, 0), .007, 4) for s in (1, -1)]; k.blob(c, (0, .1, 0), (.05, .05, .065), 1, .05); k.cone(c, (0, .11, -.04), .04, .1, 5, (-1.0, 0, 0))
    with k.part('head', (0, .14, .05)): k.ball(c, (0, .02, 0), .03, 1); k.cone(0xe0a030, (0, .018, .025), .012, .03, 4, (PI / 2, 0, 0)); k.box(0xd0342c, (0, .042, 0), (.01, .022, .03), b=0); [k.ball(0x1c1512, (s * .022, .028, .014), .006, 0) for s in (1, -1)]
def a_dog(k): quad(k, 0xc98a4a, (.06, .065, .12), .12, .018, (.27, .16, .05), F4(.035, .08), nose=0x3a2a20, ears=.032)
def a_duck(k): k.ao = 0; k.blob(0xe8e0d0, (0, .03, 0), (.05, .04, .075), 1, .04); k.rod(0x3f6b4a, (0, .05, .05), (0, .11, .07), .02, 5); k.ball(0x3f6b4a, (0, .12, .075), .03, 1); k.box(0xe0a030, (0, .108, .11), (.025, .01, .035), b=0); k.cone(0x8a7a62, (0, .045, -.06), .03, .05, 4, (-1.2, 0, 0))
def a_bird(k):
    k.ao = 0; k.blob(0x3a4550, (0, 0, 0), (.025, .022, .06), 0); k.cone(0xe0a030, (0, 0, .055), .01, .03, 4, (PI / 2, 0, 0))
    for s in (1, -1):
        with k.part('wingL' if s > 0 else 'wingR', (s * .02, .01, 0)): k.add([(0, 0, .035), (s * .16, .0, .0), (s * .05, 0, -.04), (0, 0, -.03)], [(0, 1, 2, 3), (3, 2, 1, 0)], 0x4a5866)
def a_rat(k): k.ao = 0; k.blob(0x6f6058, (0, .04, 0), (.035, .035, .065), 1, .05); k.cone(0x6f6058, (0, .045, .05), .025, .05, 5, (PI / 2, 0, 0)); [k.ball(0xd8a0a0, (s * .02, .075, .045), .013, 0) for s in (1, -1)]; k.tube(0xd8a0a0, [(0, .03, -.06), (.02, .015, -.12), (-.01, .01, -.18)], [.008, .006, .003], 4)
# ---------- Ereignisse (stehen am Ereignisplatz) ----------
def mammoth(k):
    k.ao = .9; c = 0x7a5236; legs4(k, F4(.28, .42), .55, .15, tint(c, .85), 0x3a2a20); k.blob(c, (0, .95, -.05), (.48, .5, .72), 2, .06); k.blob(tint(c, 1.1), (0, 1.35, .25), (.32, .25, .35), 1, .1)
    for i in range(34): a = k.R(0, TAU); z = k.R(-.7, .5); k.beam(tint(c, k.R(.75, 1.1)), (math.copysign(.44, math.sin(a)) * (1 - abs(z) * .25), .85 + k.R(-.05, .1), z), (math.copysign(.47, math.sin(a)) * (1 - abs(z) * .25), .4 + k.R(-.05, .1), z + .03), .09, .05, 0)
    with k.part('head', (0, 1.25, .62)):
        k.blob(c, (0, .05, .12), (.3, .36, .28), 1, .05); k.blob(tint(c, .7), (0, .38, .08), (.17, .14, .16), 1, .12); k.tube(c, [(0, -.05, .36), (0, -.35, .5), (0, -.65, .47), (0, -.8, .58)], [.12, .09, .07, .05], 7); [k.tube(BONE, [(s * .15, -.15, .32), (s * .3, -.45, .6), (s * .25, -.4, .95), (s * .08, -.2, 1.05)], [.06, .055, .045, .012], 7) for s in (1, -1)]; [k.blob(tint(c, .85), (s * .3, .08, .02), (.05, .17, .13), 1, .05) for s in (1, -1)]; [k.ball(0x1c1512, (s * .2, .1, .33), .03, 0) for s in (1, -1)]
    k.tube(tint(c, .7), [(0, 1.0, -.72), (0, .6, -.82)], [.05, .02], 5)
def ev_mammoth(k): mammoth(k)
def ev_meteor(k):
    for i in range(16): a = i / 16 * TAU; k.rock(k.pick([MUD, 0x5a4a40, STONE3]), (math.cos(a) * 1.0, 0, math.sin(a) * 1.0), (k.R(.2, .32), k.R(.14, .3), k.R(.2, .32)), 11)
    k.cyl(0x2a211c, (0, 0, 0), .95, .04, 16); k.rock(0x3a3436, (0, .0, 0), (.5, .55, .46), 18); [k.rock(EMBER, (math.cos(a) * .4, k.R(.05, .3), math.sin(a) * .36), k.R(.07, .12), 8) for a in (0.4, 1.7, 2.9, 4.1, 5.3)]; [k.ball(EMBER, (math.cos(a) * .46, k.R(.1, .34), math.sin(a) * .42), k.R(.05, .09), 0, .2, m='g') for a in (.9, 2.2, 3.4, 4.7, 5.8, .1)]; k.mark('fire', (0, .5, 0))
def ev_salmon(k):
    k.cyl(0x4f9fbf, (0, .0, 0), 1.0, .03, 16); [k.rock(STONE, (math.cos(a) * 1.02, 0, math.sin(a) * 1.02), k.R(.1, .2), 10) for a in [i / 14 * TAU for i in range(14)]]
    for i in range(5):
        with k.part(f'fish{i}', (math.cos(i * 1.26) * .5, .05, math.sin(i * 1.26) * .5)): k.blob(0xe08a6a, (0, .1, 0), (.07, .09, .2), 1, .03); k.blob(0xc9d0d4, (0, .06, .01), (.06, .05, .18), 1, .03); k.add([(0, .1, -.17), (0, .22, -.3), (0, .0, -.3)], [(0, 1, 2), (2, 1, 0)], 0xc05a42); k.ball(0x1c1512, (.05, .13, .13), .014, 0); k.ball(0x1c1512, (-.05, .13, .13), .014, 0); k.cone(0xc05a42, (0, .17, 0), .03, .07, 4)
    basket(k, (1.1, 0, .7), 1.6, 0xe08a6a)
def ev_wanderers(k):
    for i, (x, z, v, c) in enumerate(((0, .1, 0, 0x8a6a42), (-.45, -.15, 1, 0x9c5a3a), (.45, -.2, 2, 0x6f7a4a), (.15, -.5, 3, 0xa8804a))): figure(k, (x, 0, z), k.R(-.2, .2), 0, v, c, 'band' if v == 2 else None, v in (0, 2), (.9 if v == 0 else .2, .1), 1.25 if v < 3 else 1.0, hold=t_staff if v == 0 else t_basket if v == 1 else None)
    sack(k, (-.7, 0, .2), HIDE, 1.2); k.box(HIDE2, (.8, 0, .1), (.4, .16, .2)); k.rod(WOOD, (.55, .08, .22), (1.05, .08, .22), .02, 5)
def ev_games(k):
    [k.box(MARBLE, (x, 0, -.3), (.5, h, .5), b=.03) for x, h in ((0, .42), (-.55, .28), (.55, .18))]; figure(k, (0, .42, -.3), 0, 1, 0, 0xf4efe4, 'laurel', False, (2.9, 2.9), 1.25); figure(k, (-.55, .28, -.3), 0, 1, 2, 0xb5432f, 'laurel', True, (.3, 2.6), 1.2); figure(k, (.55, .18, -.3), 0, 1, 1, 0x3f78a8, None, False, (2.5, .2), 1.2); [banner(k, (s * 1.1, 0, -.4), 1.5, [0xb5432f, 0x3f78a8][s > 0], .3) for s in (1, -1)]; [k.cyl(0xd9b04a, (x, 0, .5), .05, .1, 8, 1.6) or k.cyl(0xd9b04a, (x, .1, .5), .09, .12, 8, 1.1) for x in (-.4, .4)]; [torch(k, (s * .95, 0, .5), .7) for s in (1, -1)]
def ev_treasure(k):
    k.cyl(0x3a2a1c, (0, 0, 0), .55, .03, 12); [k.rock(MUD, (math.cos(a) * .62, 0, math.sin(a) * .6), (k.R(.14, .24), k.R(.1, .2), k.R(.14, .24)), 10) for a in [i / 11 * TAU for i in range(11)]]; k.box(WOOD, (0, .02, 0), (.7, .32, .42)); [k.box(0xd9b04a, (x, .02, 0), (.06, .34, .45), b=0) for x in (-.28, 0, .28)]
    with k.at((0, .34, -.2), 0, 1, -1.0): k.box(WOOD, (0, 0, .2), (.7, .12, .42)); [k.box(0xd9b04a, (x, 0, .2), (.06, .14, .45), b=0) for x in (-.28, 0, .28)]
    [k.ball(k.pick([0xffd75a, 0xffe58a, 0xf2b705]), (k.R(-.28, .28), .34 + k.R(0, .06), k.R(-.15, .15)), k.R(.03, .05), 0, m='g') for _ in range(26)]; k.cone(0x4fc3d9, (.1, .4, .05), .05, .1, 5); k.cone(0xd0342c, (-.15, .39, .08), .045, .09, 5)
    with k.at((.75, 0, .3), .4): k.rod(WOOD, (0, 0, 0), (.1, .75, -.1), .022, 5); k.box(IRON, (0, -.02, 0), (.16, .2, .03), b=0)
def ev_quake(k):
    [k.rock(k.pick([STONE, STONE2, STONE3]), (k.R(-1, 1), 0, k.R(-.7, .7)), k.R(.14, .42), 13) for _ in range(13)]; column(k, (-.4, 0, -.2), .7, .12)
    with k.at((.3, .12, .5), .5, 1, 0, PI / 2): k.cyl(MARBLE, (0, 0, 0), .12, .9, 9, .9)
    k.box(MARBLE, (.7, .1, -.3), (.7, .16, .3), (.3, .5, .2)); [k.beam(0x2a1d16, (a, .012, b), (a + .5, .012, b + k.R(-.3, .3)), .06, .02, 0) for a, b in ((-1.2, .6), (-.7, .75), (-.2, .6), (.3, .85))]
def ev_drought(k):
    k.cyl(0xc9a26a, (0, 0, 0), 1.1, .03, 14); [k.beam(0x7a5a36, (math.cos(a) * .35, .035, math.sin(a) * .35), (math.cos(a + .2) * 1.0, .035, math.sin(a + .2) * 1.0), .035, .012, 0) for a in [i / 9 * TAU for i in range(9)]]; well(k, (0, 0, 0), 'tile'); [k.tube(BARK, [(x, 0, z), (x + .05, .35, z), (x + .2, .6, z + .05)], [.05, .035, .01], 5) for x, z in ((.8, -.3), (-.85, .1))]; skull(k, (.6, 0, .55)); jar(k, (-.5, 0, .6), 1.2); k.cyl(TERRA, (-.25, .09, .72), .09, .2, 8, .6, (0, 0, 1.4))
def skull(k, p, s=1.):
    import age0; age0.skull(k, p, s)
def ev_caravan(k):
    with k.at((-.1, 0, 0), PI / 2 - .3): camel(k)
    with k.at((-1.25, 0, -.2), PI / 2 - .3): camel(k, 0xb58a52)
    figure(k, (.95, 0, .35), PI / 2 - .6, 1, 0, 0x8e44ad, 'veil', True, (.8, .2), 1.3, hold=t_staff); jar(k, (.3, 0, .75), 1.3); crate(k, (-.2, 0, .85), .3, .2, 0xe6a52e); k.cyl(0xb5382e, (-.75, .07, .8), .08, .5, 8, 1, (0, .3, -PI / 2))
def camel(k, c=0xd0a468):
    for x, z in F4(.09, .22): k.rod(c, (x, .5, z), (x, .02, z), .04, 6, .7); k.cyl(0x6b4a2e, (x, 0, z), .04, .05, 6, .9)
    k.blob(c, (0, .58, 0), (.16, .16, .34), 1, .04); k.blob(tint(c, .92), (0, .76, -.02), (.1, .14, .13), 1, .06); k.tube(c, [(0, .58, .3), (0, .55, .45), (0, .78, .56)], [.08, .06, .05], 6); k.blob(c, (0, .84, .62), (.05, .055, .1), 1, .02); k.box(0xb5382e, (0, .69, -.02), (.36, .05, .36), b=.01); [k.blob(k.pick([0xd2b98a, 0xb5823e, 0x3f78a8]), (s * .22, .58, -.02), (.09, .13, .16), 1, .06) for s in (1, -1)]; [k.ball(0xd9b04a, (math.cos(a) * .07, .66 + math.sin(a) * .07, .5), .014, 0) for a in (0, 1, 2, 3, 4, 5)]
def ev_oracle(k): k.cyl(MARBLE, (0, 0, 0), .8, .1, 14, .95); [column(k, (math.sin(a) * .62, .1, math.cos(a) * .62), 1.05, .07) for a in (2.2, 3.14, 4.08)]; k.box(MARBLE, (0, 1.15, -.55), (1.2, .12, .25)); [k.rod(0xc98a3a, (math.cos(a) * .16, .1, .15 + math.sin(a) * .16), (math.cos(a) * .1, .45, .15 + math.sin(a) * .1), .02, 5) for a in (.5, 2.6, 4.7)]; k.cyl(0xc98a3a, (0, .42, .15), .1, .1, 9, 1.7); k.ball(0x9a6aff, (0, .54, .15), .1, 1, .1, m='g'); figure(k, (0, .1, -.25), 0, 1, 1, 0x8e6bd8, 'veil', False, (2.4, 2.4), 1.35); k.mark('smoke', (0, .7, .15))
def ev_sage(k): figure(k, (0, 0, 0), 0, 1, 2, 0xf4efe4, None, True, (1.2, .1), 1.5, hair=0xe8e4dc, hold=t_scroll); [k.cyl(0xf2e8cf, (x, .03, .5), .035, .3, 7, 1, (0, .4, -PI / 2)) for x in (-.4, -.25)]; k.box(MARBLE, (.6, 0, 0), (.5, .2, .35)); k.box(0x8f3f2c, (.55, .2, 0), (.2, .05, .16), (0, .3, 0), b=0); k.box(0x3f78a8, (.55, .25, 0), (.18, .05, .15), (0, -.1, 0), b=0); tree(k, (-.75, 0, -.35), 1.1, 'olive')
def ev_fair(k):
    for x, c, q in ((-.85, 0xb5382e, .0), (.9, 0x3f6f9a, .1)):
        with k.at((x, 0, -.35), q): k.cyl(0xf4ead2, (0, 0, 0), .42, .55, 12, 1); [k.box(c, (math.sin(a) * .42, 0, math.cos(a) * .42), (.12, .55, .02), (0, a, 0), b=0) for a in [i / 6 * TAU for i in range(6)]]; [k.add([(math.sin(a) * .5, .52, math.cos(a) * .5), (math.sin(a + TAU / 12) * .5, .52, math.cos(a + TAU / 12) * .5), (0, 1.05, 0)], [(0, 1, 2)], c if i % 2 else 0xf4ead2) for i, a in enumerate([i / 12 * TAU for i in range(12)])]; k.rod(WOOD, (0, 1.0, 0), (0, 1.25, 0), .012, 4); k.tri(0xf2b705, [(0, 1.25, 0), (.2, 1.19, 0), (0, 1.12, 0)]); k.box(0x2b1c12, (0, 0, .41), (.2, .4, .03), b=0)
    with k.part('ring', (0, 0, .45), [0, .7, 0]):                        # Karussell
        k.cyl(WOOD2, (0, 0, 0), .55, .06, 14); k.cyl(0xd9b04a, (0, .06, 0), .05, .8, 8); [k.add([(math.sin(a) * .6, .78, math.cos(a) * .6), (math.sin(a + TAU / 12) * .6, .78, math.cos(a + TAU / 12) * .6), (0, 1.05, 0)], [(0, 1, 2), (2, 1, 0)], 0xe4572e if i % 2 else 0xf4ead2) for i, a in enumerate([i / 12 * TAU for i in range(12)])]
        for i in range(5):
            a = i / 5 * TAU
            with k.at((math.sin(a) * .4, .12 + (i % 2) * .08, math.cos(a) * .4), a + PI / 2, .5): k.rod(0xd9b04a, (0, 0, 0), (0, 1.3, 0), .02, 5); c = k.pick([0xf2ede0, 0x7a4a2c, 0xc98a4a]); k.blob(c, (0, .42, 0), (.1, .11, .23), 1, .03); k.tube(c, [(0, .48, .17), (0, .68, .3)], [.07, .05], 6); k.blob(c, (0, .7, .36), (.045, .05, .09), 0); [k.rod(c, (x, .38, z), (x, .14, z + .05), .03, 5) for x, z in F4(.06, .14)]
def ev_rats(k): crate(k, (-.5, 0, -.2), .36, .3); sack(k, (.1, 0, -.35), 0xe4d4b0, 1.5); sack(k, (.5, 0, -.2), 0xd2b98a, 1.3); barrel(k, (-.05, 0, .1), 1.2); [k.blob(0xd9b34a, (k.R(-.5, .7), .015, k.R(.1, .6)), (.12, .02, .1), 0) for _ in range(4)]
def ev_taxes(k):
    with k.at((-.35, 0, 0), PI / 2 - .25):
        k.box(0x5a2a6a, (0, .22, -.1), (.5, .42, .75), b=.04); k.box(0xd9b04a, (0, .42, -.1), (.52, .04, .77), b=0); k.box(0x4a2258, (0, .64, -.1), (.56, .07, .82)); window(k, (.26, .42, -.1), PI / 2, .2, .18); window(k, (-.26, .42, -.1), -PI / 2, .2, .18); [k.cyl(DARK, (s * .3 - .02, .17, z), .17, .04, 11, 1, (0, 0, -PI / 2)) or k.cyl(0xd9b04a, (s * .3 - .03, .17, z), .05, .06, 7, 1, (0, 0, -PI / 2)) for s in (1, -1) for z in (.2, -.4)]
        with k.at((0, 0, .75)): horse2(k, 0xf2ede0)
    figure(k, (.2, 0, .75), .2, 2, 0, 0x5a2a6a, 'cap', True, (1.3, .2), 1.3, hold=t_scroll); banner(k, (-1.0, 0, .55), 1.4, 0x5a2a6a, .3); k.box(WOOD, (.65, 0, .65), (.3, .18, .2)); [k.ball(0xffd75a, (.65 + k.R(-.1, .1), .2, .65 + k.R(-.06, .06)), .035, 0, m='g') for _ in range(8)]
def horse2(k, c):
    for x, z in F4(.07, .17): k.rod(c, (x, .34, z), (x, .02, z), .034, 6, .75); k.cyl(0x2a1d16, (x, 0, z), .032, .045, 6)
    k.blob(c, (0, .43, 0), (.115, .125, .25), 1, .03); k.tube(c, [(0, .48, .18), (0, .64, .31), (0, .7, .35)], [.08, .06, .05], 7); k.blob(c, (0, .71, .41), (.045, .055, .1), 1, .02); [k.box(0x4a3a2c, (0, .53 + i * .045, .17 + i * .035), (.022, .07, .05), (.5, 0, 0), b=0) for i in range(6)]; k.tube(0x4a3a2c, [(0, .5, -.24), (0, .28, -.33)], [.03, .012], 5)
def ev_minstrel(k):
    def lute(q): q.blob(0xb5773a, (0, 0, .05), (.07, .085, .04), 1, .02); q.rod(0x5a3c24, (0, .06, .06), (.12, .26, .03), .013, 5); q.ball(0x2b1c12, (0, 0, .09), .022, 0)
    k.cyl(WOOD2, (0, 0, 0), .6, .14, 12); figure(k, (0, .14, 0), 0, 2, 0, 0x2f8f6a, 'cap', False, (.8, .9), 1.4, hold=lute); bench(k, (-.7, 0, .75), .5); bench(k, (.7, 0, .75), -.5); [lantern(k, (math.cos(a) * .55, .14, math.sin(a) * .55), 1) for a in (.6, 2.5)]

def grp(prefix, fn, n): return {f'{prefix}_{i}': (lambda k, i=i: fn(k, i)) for i in range(n)}
ALL = {}
for a in range(3):
    for v in range(4): ALL[f'man_{a}_{v}'] = lambda k, a=a, v=v: man(k, a, v)
    ALL[f'hero_{a}'] = lambda k, a=a: hero(k, a)
    ALL[f'arm_{a}'] = lambda k, a=a: (setattr(k, 'ao', 0), arm(k, a)); ALL[f'leg_{a}'] = lambda k, a=a: (setattr(k, 'ao', 0), leg(k, a))
    ALL[f'guard_{a}'] = lambda k, a=a: gear(k, a, False); ALL[f'archer_{a}'] = lambda k, a=a: gear(k, a, True)
    ALL[f'shield_{a}'] = lambda k, a=a: (setattr(k, 'ao', 0), shield(k, kind=['hide', 'round', 'kite'][a], r=.11))
def tool(f): return lambda k: (setattr(k, 'ao', 0), f(k))
for n, f in list(globals().items()):
    if n[:2] in ('t_', 'c_') and callable(f): ALL[n] = tool(f)
    if n[:2] in ('a_',) or n[:3] == 'ev_': ALL[n] = f
for n in ('tribe', 'pirate', 'horde', 'knight'): ALL['foe_' + n] = lambda k, n=n: foe(k, n)
ALL['foe_arm'] = lambda k: (setattr(k, 'ao', 0), arm(k, 1, SKIN[1], 0x4a3a34)); ALL['foe_leg'] = lambda k: (setattr(k, 'ao', 0), leg(k, 2, 0x4a3a34)); ALL['foe_shield'] = lambda k: (setattr(k, 'ao', 0), shield(k, 0x2a2f3a, .11, 'kite', 'v'))
ALL['foe_wolf'] = wolf; ALL['foe_dragon'] = dragon; ALL['foe_ram'] = ram; ALL['foe_horse'] = lambda k: horse(k, 0x6b4226, rider=lambda: None)
