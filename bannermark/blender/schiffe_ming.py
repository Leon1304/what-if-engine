# Schiffe von Volk 24 Chinesen (Ming), Gruppe m24, aus dem Baukasten schiffe.py: Kriegsdschunke (u_war_v24) mit hohem Heckaufbau, Drachenaugen, Bronzekanonen und zwei roten Lattensegeln,
# dazu das Sandschiff (u_cog_v24, u_troop_v24). Besatzung (js/ships.js HULL): Heckaufbau .82 bei z −1.5.
from schiffe import *
import ming as P
ROT, GE, HO_, HE = 0xb8352a, 0xe6b440, 0x6a4030, 0xb98a5c
def u_war_v24(k):
    h = rumpf(k, 4.1, .6, .46, .22, .5, -.34, (.28, .26), streif_(0x7a4a34, 0x5f3828, lambda i: (ROT, 'v') if i % 3 else (T, 't')), rail=GE, ends=(ROT, 0x5f3828), e=2., full=.4, pb=2.6); decks(k, h, (0xd0a070, 0xa8784c)); auge(k, h, .84, .36, .12); k.box(DARK, (0, -.32, -2.1), (.05, .85, .22), b=0)
    for z in (-.35, .15, .65):                                          # Bronzerohre in den Stückpforten
        for s in (1, -1): x = h.x(z / 2.05, .4); k.box(0x3a241a, (s * (x + .01), .33, z), (.03, .14, .17), b=0); k.cyl(0xa8803c, (s * (x - .04), .4, z), .045, .24, 7, .8, (0, 0, -s * PI / 2)); k.cyl(GE, (s * (x + .18), .4, z), .044, .025, 7, 1, (0, 0, -s * PI / 2))
    zinnen(k, -.42, .42, -1.95, -1.08, .82, .16, ROT, GE); [k.rod(ROT, (x, .3, z), (x, .82, z), .026, 5) for x in (.38, 0, -.38) for z in (-1.12, -1.9)]; k.box(0x8f2f26, (0, .25, -1.5), (.74, .55, .6), b=0); [(k.box(GLOW, (x, .45, -1.195), (.14, .2, .012), b=0, m='g'), [k.box(ROT, (x + u, .45, -1.188), (.014, .2, .012), b=0) for u in (-.04, .04)]) for x in (-.22, .22)]; k.box(HO_, (0, .27, -1.19), (.16, .42, .014), b=0)
    for x in (1, -1): k.rod(HO_, (x * .4, .8, -1.92), (x * .4, 1.75, -1.92), .015, 4); two(k, [(x * .4, 1.72, -1.93), (x * .4, 1.36, -1.93), (x * .4, 1.5, -2.42)], [(0, 1, 2)], T, 't'); P.lampion(k, (x * .4, .98, -2.02), .9, 0xe8702a)
    schilde(k, h, [-.55, -.1, .4, .85], .13, (T, GE), GE); k.box(HO_, (0, .42, 1.5), (.3, .1, .34), b=0); k.cyl(0xa8803c, (0, .56, 1.42), .075, .5, 8, .78, (PI / 2, 0, 0)); [k.cyl(GE, (0, .56, z), .08, .03, 8, 1, (PI / 2, 0, 0)) for z in (1.46, 1.7)]
    riemen(k, .6, .3, 4, -.75, .46, HE, l=.6, lo=-.3)
    mast_(k, lambda k: (dschunke(k, -.15, 2.4, 1.3, 7, .55, (ROT, 'v'), (T, 't'), .5), dschunke(k, 1.0, 1.7, .85, 5, .5, (T, 't'), (ROT, 'v'), .5, r=.038), k.ball(GE, (0, 2.45, -.15), .05, 0), two(k, [(0, 2.42, -.15), (0, 2.26, -.15), (.03, 2.36, -.62)], [(0, 1, 2)], GE)), .31, .05)
ALL = {'u_war_v24': lift(u_war_v24)} | {f'u_{t}_v24': lift(fracht('dschunke', t == 'troop', 0x8a5a3a, 0x6e4428, zwei(0xb8352a), 24)) for t in ('cog', 'troop')}
