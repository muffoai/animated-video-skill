"""More places: grandmother's garden, cellar, fair, gym, hotel, pier and the underwater world."""
from .sets import *
from .sets import R, W, H, FLOOR
from . import items


def garden(c, tm, rn):
    sky(c, tm); n = tm == 'night'; hills(c, 780, ['#a7d3c0', '#86c28d', '#6cb06a'] if not n else ['#22356a', '#1e2f55', '#1a2947'])
    for i in range(5): x = 620 + i * 210; box(c, x, 640 - (i % 2) * 26, 120, 90, '#f3dcb8' if not n else '#4a4a7a', 3, 4); cel(c, poly((x - 14, 642 - (i % 2) * 26), (x + 60, 576 - (i % 2) * 26), (x + 134, 642 - (i % 2) * 26)), '#d2653f', 4)
    g = '#79c25f' if not n else '#264a52'; c.drawRect(R(0, 740, W, H), fill('#fff', shader=vgrad(740, H, dark(g, .1), light(g, .12)))); c.drawPath(smooth([(300, 850), (560, 850), (1100, 1100), (300, 1100)]), fill('#ecd6a6' if not n else '#54567a'))
    box(c, -40, 250, 540, 600, '#f7e3c0', 4, 7, (18, 0)); cel(c, poly((-80, 270), (230, 60), (560, 270)), '#c9563d', 7); door(c, 250, 560, 150, 290, '#2f7f86', True, tm); window(c, 40, 470, 130, 140, tm, '#e2607f'); [cel(c, oval(x, 640, 26, 22), q, 4) for x, q in ((50, '#ff6f8f'), (90, '#ffd35a'), (130, '#ff6f8f'), (168, '#c08bf0'))]; box(c, 26, 650, 160, 30, '#a66a3b', 4, 4)
    tree(c, 1730, 830, 1.6, {'evening': '#e0913f', 'night': '#2c5a5c'}.get(tm, '#58a852')); hedge(c, 1180, 800, 380, 64, '#4c9a4b' if not n else '#1f4048')
    for i in range(12): x, y = 1180 + i * 34, 812 + (i % 2) * 14; c.drawCircle(x, y, 9, fill('#e5344e')); c.drawCircle(x + 3, y - 3, 3, fill('#ffffff', 190))


def cellar(c, tm, rn):
    c.drawRect(R(0, 0, W, 800), fill('#fff', shader=vgrad(0, 800, '#3f3654', '#6a5a72')))
    for j in range(9):
        for i in range(11): box(c, i * 190 - 95 * (j % 2), j * 90, 184, 84, mix('#7a6a80', '#5a4f68', rn.random()), 14, 3)
    cel(c, smooth([(760, 800), (760, 330), (960, 190), (1160, 330), (1160, 800)]), '#2a2140', 8); [shelf(c, x, 170, 440, 560, '#8a5532', x) for x in (90, 1400)]; floor(c, '#6a5a72', 800, 'tile'); c.drawLine(960, 0, 960, 150, line(INK, 8)); c.drawCircle(960, 200, 260, fill('#ffe9a0', 110, blur=80)); cel(c, oval(960, 180, 30, 36), '#fff1a8', 5)


def fair(c, tm, rn):
    sky(c, tm); n = tm in ('night', 'evening'); hills(c, 790, ['#8fb7c9', '#7dbf83'] if not n else ['#3a3478', '#2a2a5f']); g = '#d9b77f' if not n else '#4a4470'
    x, y, r = 1380, 400, 330; [c.drawLine(x, y, x + d, 810, line(INK, 30)) for d in (-190, 190)]; [c.drawLine(x, y, x + d, 810, line('#8c93a8', 18)) for d in (-190, 190)]
    for w, q in ((26, INK), (12, '#ffcf4a')): c.drawCircle(x, y, r, line(q, w)); [c.drawLine(x, y, x + r * math.cos(a * math.pi / 6), y + r * math.sin(a * math.pi / 6), line(q, w * .6)) for a in range(12)]
    for a in range(12): c.save(); c.translate(x + r * math.cos(a * math.pi / 6), y + r * math.sin(a * math.pi / 6) + 90); c.scale(.36, .36); items.draw(c, 'cabin', 0, ['#e2607f', '#4db2ef', '#6fd08c', '#c08bf0'][a % 4]); c.restore()
    c.drawRect(R(0, 790, W, H), fill('#fff', shader=vgrad(790, H, dark(g, .15), g)))
    for i, q in enumerate(('#c9423a', '#2f7f86', '#8b62b5')):
        X = 30 + i * 300; box(c, X, 560, 240, 250, '#f7e3c0', 3, 6); [cel(c, poly((X - 20 + k * 47, 500), (X + 27 + k * 47, 500), (X + 27 + k * 47, 580), (X - 20 + k * 47, 580)), q if k % 2 == 0 else '#fff6e0', 4) for k in range(6)]; text(c, ('CANDY', 'TICKETS', 'PRIZES')[i], X + 120, 660, 46, q)
    for i in range(26): X = i * 78; Y = 110 + 40 * math.sin(i * .8); c.drawCircle(X, Y, 22, fill('#ffe08a', 80, blur=10)); c.drawCircle(X, Y, 9, fill('#ffe08a')); c.drawLine(X, Y - 8, X + 78, 102 + 40 * math.sin((i + 1) * .8), line(INK, 3))


def gym(c, tm, rn):
    room(c, '#4a7a9f', '#d9a15f', '#2f5a7f'); [window(c, x, 90, 230, 170, tm, None) for x in (240, 850, 1460)]; box(c, 90, 300, 40, 420, '#c48a55', 4, 5); box(c, 330, 300, 40, 420, '#c48a55', 4, 5); [box(c, 100, 330 + i * 66, 260, 18, '#e2b45a', 6, 4) for i in range(6)]
    box(c, 860, 290, 200, 130, '#ffffff', 6, 6); c.drawPath(oval(960, 440, 50, 14), line('#e5533d', 12)); [c.drawLine(912 + i * 16, 446, 924 + i * 12, 500, line('#ffffff', 4)) for i in range(7)]; box(c, 1480, 640, 330, 40, '#3c7fb0', 8, 5); box(c, 1500, 600, 300, 40, '#e5533d', 8, 5); c.drawPath(oval(960, 940, 460, 90), line('#ffffff', 9, 170))


def hotel(c, tm, rn):
    room(c, '#e9b95a', '#a5562f', '#8a3f4f'); window(c, 120, 170, 320, 280, tm, '#2f7f86', view='city'); picture(c, 540, 190, 170, 130); box(c, 1040, 180, 620, 330, '#7a4526', 8, 6)
    for j in range(3):
        for i in range(6): box(c, 1062 + i * 98, 200 + j * 100, 84, 84, '#5a2f2a', 5, 4); (c.drawCircle(1104 + i * 98, 240 + j * 100, 12, line('#ffcf4a', 6)), c.drawLine(1104 + i * 98, 252 + j * 100, 1104 + i * 98, 276 + j * 100, line('#ffcf4a', 6))) if rn.random() < .7 else None
    box(c, 980, 610, 760, 220, '#a5562f', 8, 7); box(c, 950, 580, 820, 44, '#e2b45a', 8, 6); text(c, 'RECEPTION', 1360, 745, 70, '#ffe08a'); c.save(); c.translate(1080, 580); c.scale(.4, .4); items.draw(c, 'bell'); c.restore(); plant(c, 800, 820, 1.2); plant(c, 1840, 820, 1.1); rug(c, 860, 950, 620, 74, '#8a3f4f', '#ffcf4a')


def pier(c, tm, rn):
    sky(c, tm, 640); q = {'evening': '#7a4f9a', 'night': '#16306a'}.get(tm, '#2f9fc4'); c.drawRect(R(0, 560, W, H), fill('#fff', shader=vgrad(560, H, light(q, .2), dark(q, .15))))
    for i in range(60): x, y = rn.random() * W, 580 + rn.random() * 300; c.drawLine(x, y, x + 40 + rn.random() * 90, y, line('#ffffff', 4, 110))
    box(c, 1540, 210, 110, 370, '#ffffff', 6, 6); [c.drawRect(R(1543, y, 1647, y + 54), fill('#c9423a')) for y in (260, 370, 480)]; box(c, 1524, 150, 142, 66, '#ffe08a', 8, 6); cel(c, poly((1514, 152), (1595, 90), (1676, 152)), '#c9423a', 6); cel(c, smooth([(1400, 600), (1500, 560), (1700, 556), (1800, 600)]), '#7a8298', 6)
    box(c, -20, 850, 1960, 90, '#a66a3b', 3, 6); [c.drawLine(x, 852, x, 936, line('#6a3f25', 5)) for x in range(0, W, 96)]; c.drawRect(R(0, 940, W, H), fill('#8a5532')); [c.drawLine(x - 30, 940, x - 60, H, line('#5a3520', 5)) for x in range(0, W + 100, 96)]
    for x in (160, 720, 1290, 1800): box(c, x, 740, 38, 130, '#7a4a2a', 6, 6); c.drawLine(x + 18, 770, x + 580, 770, line('#e6cfa0', 9)) if x < 1700 else None


def pool(c, tm, rn):
    c.drawRect(R(0, 0, W, H), fill('#fff', shader=vgrad(0, H, '#6fe0f2', '#1f8fc9')))
    for x in range(0, W, 96): c.drawLine(x, 0, x, 850, line('#ffffff', 4, 90)); c.drawLine(x, 850, 960 + (x - 960) * 1.5, H, line('#ffffff', 4, 90))
    for y in range(80, 850, 96): c.drawLine(0, y, W, y, line('#ffffff', 4, 90))
    c.drawLine(0, 850, W, 850, line('#1b6f9f', 8)); box(c, 1200, 260, 480, 330, '#cdf6ff', 30, 14); c.drawPath(poly((1260, 270), (1360, 270), (1290, 580), (1210, 580)), fill('#ffffff', 90)); text(c, '2.0 m', 340, 420, 90, '#1b6f9f'); [c.drawPath(poly((x, 0), (x + 120, 0), (x - 200, H), (x - 420, H)), fill('#ffffff', 36, blur=20)) for x in (500, 1000, 1700)]


def _sea(c, tm, a, b, sand):
    n = tm in ('night',); a, b = (dark(a, .6), dark(b, .55)) if n else (a, b); c.drawRect(R(0, 0, W, H), fill('#fff', shader=vgrad(0, H, a, b)))
    if not n: [c.drawPath(poly((x, 0), (x + 90, 0), (x - 160, 980), (x - 420, 980)), fill('#ffffff', 30, blur=18)) for x in (420, 900, 1300, 1800)]
    s = dark(sand, .5) if n else sand; c.drawPath(smooth([(-60, 850), (300, 820), (800, 860), (1300, 815), (1980, 850), (1980, 1200), (-60, 1200)]), fill(s)); c.drawPath(smooth([(-60, 850), (300, 820), (800, 860), (1300, 815), (1980, 850)], False), line(light(s, .4), 8, 160))


def _weed(c, x, y, h, q): p = smooth([(x, y), (x - 26, y - h * .3), (x + 22, y - h * .6), (x - 10, y - h)], False); c.drawPath(p, line(INK, 32)); c.drawPath(p, line(q, 20))
def _coral(c, x, y, s, q):
    for a in (-.7, -.25, .2, .65): X, Y = x + math.sin(a) * 130 * s, y - math.cos(a) * 170 * s; limb(c, [(x, y), ((x + X) / 2 + 12 * s, (y + Y) / 2), (X, Y)], 30 * s, q, 6)


def underwater(c, tm, rn):
    _sea(c, tm, '#59d3ee', '#1763b0', '#f0d9a0'); k = .45 if tm == 'night' else 0; D = lambda q: dark(q, k)
    for i, (x, s) in enumerate(((60, 1.3), (1800, 1.5), (1480, .8))): cel(c, smooth([(x - 220 * s, 870), (x - 170 * s, 700), (x - 40 * s, 620 - 40 * s), (x + 120 * s, 690), (x + 230 * s, 870)]), D('#6f7fae'), 7, (26, -14))
    [_weed(c, x, 880, h, D(q)) for x, h, q in ((330, 380, '#3fae6a'), (390, 260, '#58c27a'), (1290, 300, '#3fae6a'), (1640, 440, '#58c27a'), (1700, 300, '#3fae6a'))]; [_coral(c, x, 890, s, D(q)) for x, s, q in ((140, 1, '#ff7f9f'), (520, .7, '#ffb04a'), (1180, .7, '#c08bf0'), (1850, 1, '#ff7f9f'))]
    for _ in range(14): x, y = rn.random() * W, 180 + rn.random() * 380; q = rn.choice(['#ffcf4a', '#ff8f5a', '#ffffff']); c.drawPath(oval(x, y, 20, 10), fill(D(q), 200)); c.drawPath(poly((x - 16, y), (x - 34, y - 10), (x - 34, y + 10)), fill(D(q), 200))


def wreck(c, tm, rn):
    _sea(c, tm, '#3fb0d6', '#174f96', '#d9c08f'); k = .4 if tm == 'night' else 0; D = lambda q: dark(q, k); cel(c, smooth([(-80, 860), (-80, 330), (500, 300), (1300, 330), (1640, 250), (1480, 860)]), D('#8a5f5a'), 10, (0, -40)); [c.drawLine(-60, y, 1500, y - 12, line(D('#5f3f44'), 6)) for y in range(420, 850, 90)]
    for i in range(6): x = 140 + i * 220; O = oval(x, 520, 64, 64); c.drawPath(O, fill(D('#ffd978') if i % 2 else D('#24406f'))); c.drawPath(O, line(INK, 26)); c.drawPath(O, line(D('#c9973f'), 14))
    box(c, 330, 90, 400, 220, D('#a5756a'), 8, 8); [box(c, 370 + i * 120, 140, 80, 80, D('#24406f'), 6, 6) for i in range(3)]; [_weed(c, x, 890, h, D('#3fae6a')) for x, h in ((60, 260), (760, 200), (1560, 420), (1640, 300), (1800, 460))]; _coral(c, 1720, 890, 1, D('#ff7f9f')); _coral(c, 280, 890, .6, D('#ffb04a'))


def deep(c, tm, rn):
    c.drawRect(R(0, 0, W, H), fill('#fff', shader=vgrad(0, H, '#0d2a5f', '#050b26'))); cel(c, smooth([(-60, 1100), (-60, 300), (120, 420), (200, 700), (420, 900), (1500, 900), (1720, 640), (1800, 380), (1980, 260), (1980, 1100)]), '#0f1c44', 8, (0, -20))
    for _ in range(90): x, y = rn.random() * W, rn.random() * H; q = rn.choice(['#6dfbe0', '#8fd0ff', '#c0a0ff']); c.drawCircle(x, y, 14, fill(q, 60, blur=8)); c.drawCircle(x, y, 2 + rn.random() * 3, fill(q, 220))
    for x, y, s in ((420, 330, 1), (1400, 250, 1.3), (1080, 520, .7)):
        c.drawCircle(x, y, 130 * s, fill('#8fe6ff', 70, blur=30)); [c.drawPath(smooth([(x + i * 26 * s, y), (x + i * 30 * s + 14, y + 90 * s), (x + i * 24 * s - 10, y + 170 * s)], False), line('#c9b0ff', 6, 170)) for i in (-2, -1, 0, 1, 2)]; cel(c, smooth([(x - 80 * s, y + 10), (x - 60 * s, y - 60 * s), (x, y - 86 * s), (x + 60 * s, y - 60 * s), (x + 80 * s, y + 10), (x, y + 22)]), '#a98bf0', 5, hi=True)


def _pine(c, x, y, s): c.drawRect(R(x - 12 * s, y - 40 * s, x + 12 * s, y), fill('#6a4530')); [(cel(c, poly((x - w * s, y - b * s), (x, y - (b + 130) * s), (x + w * s, y - b * s)), '#3f8068', 5), cel(c, poly((x - w * .45 * s, y - (b + 72) * s), (x, y - (b + 130) * s), (x + w * .45 * s, y - (b + 72) * s), (x, y - (b + 56) * s)), '#ffffff', 0)) for w, b in ((100, 30), (82, 100), (60, 170))]


def snow(c, tm, rn):
    sky(c, tm); n = tm == 'night'; [cel(c, poly((x - 380, 820), (x, 820 - h), (x + 380, 820)), '#8fa3cf', 6, (40, 0)) or cel(c, poly((x - 110, 820 - h * .71), (x, 820 - h), (x + 110, 820 - h * .71), (x + 40, 820 - h * .64), (x - 30, 820 - h * .74)), '#ffffff', 0) for x, h in ((260, 470), (940, 560), (1640, 500))]
    g = {'night': '#8fa0d8', 'evening': '#e6d9f2'}.get(tm, '#f2f8ff'); c.drawPath(smooth([(-60, 800), (400, 760), (960, 810), (1500, 760), (1980, 800), (1980, 1200), (-60, 1200)]), fill('#fff', shader=vgrad(760, H, dark(g, .1), g))); c.drawPath(smooth([(-60, 800), (400, 760), (960, 810), (1500, 760), (1980, 800)], False), line(INK, 5)); [_pine(c, x, y, s) for x, y, s in ((120, 850, 1.5), (430, 810, 1), (1500, 810, 1.1), (1800, 860, 1.7))]


def bridge(c, tm, rn):
    snow(c, tm, rn); g = {'night': '#8fa0d8', 'evening': '#e6d9f2'}.get(tm, '#f2f8ff'); c.drawRect(R(0, 700, W, 900), fill('#fff', shader=vgrad(700, 900, '#4a5f9a', '#2f3f7a'))); [c.drawLine(x, 860, x + 90, 860, line('#8fb0e8', 6, 160)) for x in range(20, W, 210)]
    [box(c, x, 640, 36, 250, '#8f8aa0', 4, 6) for x in range(40, W, 260)]; [box(c, -10, y, 1940, 26, '#a59fb5', 4, 6) for y in (670, 750)]; [cel(c, smooth([(x - 14, 646), (x + 18, 622), (x + 50, 646)]), '#ffffff', 4) for x in range(40, W, 260)]; box(c, -10, 860, 1940, 260, g, 2, 6); [c.drawLine(x, 1000, x + 260, 1000, line('#b9c8ea', 10)) for x in range(-40, W, 400)]


def deck(c, tm, rn):
    c.drawRect(R(0, 0, W, H), fill('#fff', shader=vgrad(0, H, '#eef3f6', '#a9c0cc'))); [c.drawPath(oval(rn.random() * W, 200 + rn.random() * 500, 420, 80), fill('#ffffff', 120, blur=40)) for _ in range(12)]; [c.drawLine(x, 700 + 14 * (i % 3) * 3, x + 130, 700 + 14 * (i % 3) * 3, line('#7f9fb0', 6, 120)) for i, x in enumerate(range(0, W, 170))]
    box(c, 700, 260, 520, 560, '#f4ead2', 14, 8); box(c, 660, 226, 600, 56, '#c9423a', 10, 7); [box(c, 750 + i * 230, 340, 190, 180, '#bfe0ea', 10, 7) for i in range(2)]; c.drawLine(1500, 0, 1500, 820, line(INK, 34)); c.drawLine(1500, 0, 1500, 820, line('#a66a3b', 20)); cel(c, poly((-20, 740), (W + 20, 740), (W + 20, 850), (-20, 850)), '#c9423a', 8, (0, -30)); c.drawRect(R(0, 850, W, H), fill('#a66a3b')); [c.drawLine(0, y, W, y, line('#7a4a2a', 5)) for y in range(850, H, 46)]


def clouds(c, tm, rn):
    """High above the town: a soft floor of cloud, with the tiny town far below in a gap."""
    sky(c, tm, H); n = tm == 'night'; q = {'night': '#8a97d8', 'evening': '#ffd0c0'}.get(tm, '#ffffff'); g = '#7dbf83' if not n else '#22356a'
    c.drawPath(oval(960, 800, 520, 120), fill(g)); c.drawPath(oval(960, 800, 520, 120), line('#ffffff', 26, 120))
    for i in range(34): x, y = 960 + (rn.random() - .5) * 760, 745 + rn.random() * 110; w = 14 + rn.random() * 14; c.drawRect(R(x, y, x + w, y + w * .8), fill('#fff0d0' if not n else '#ffd978')); c.drawPath(poly((x - 4, y), (x + w / 2, y - w * .7), (x + w + 4, y)), fill(rn.choice(['#d2653f', '#8b62b5', '#3c7fb0'])))
    for x, y, r in ((40, 800, 210), (330, 840, 150), (1600, 830, 170), (1880, 790, 230)): c.drawCircle(x, y, r, fill(dark(q, .1)))
    for i in range(15): x = -40 + i * 145; r = 120 + rn.random() * 50; c.drawCircle(x, 1010, r + 12, fill(dark(q, .16))); c.drawCircle(x, 1022, r, fill(q))
    c.drawRect(R(0, 1000, W, H), fill(q))


MORE = {f.__name__: f for f in (garden, cellar, fair, gym, hotel, pier, pool, underwater, wreck, deep, snow, bridge, deck, clouds)}
WATER = {'pool', 'underwater', 'wreck', 'deep'}
