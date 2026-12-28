"""Things people carry ({you up with=car}) and things that stand in a scene ({prop car 1300})."""
import math, skia
from .draw import *

R = skia.Rect.MakeLTRB
def B(c, x, y, w, h, q, r=8, ol=6, sh=(10, -6), amt=.22): cel(c, rrect(x, y, w, h, r), q, ol, sh, amt)
def O(c, x, y, rx, ry, q, ol=6, sh=(8, -6), hi=False): cel(c, oval(x, y, rx, ry), q, ol, sh, .22, INK, hi)
def wheel(c, x, y, r): O(c, x, y, r, r, '#33304a'); O(c, x, y, r * .5, r * .5, '#c7ccd9', 4)
def hoop(c, x, y, rx, ry, w=8, q='#8c93a8'): p = smooth([(x - rx, y), (x - rx * .7, y - ry), (x + rx * .7, y - ry), (x + rx, y)], False); c.drawPath(p, line(INK, w + 8)); c.drawPath(p, line(q, w))


# every item: origin at bottom centre
def sack(c, t, s): cel(c, smooth([(-86, -8), (-98, -90), (-60, -190), (-30, -214), (30, -214), (60, -190), (98, -90), (86, -8), (0, 4)]), '#e6cfa0', 7, (16, -8)); c.drawLine(-46, -196, 46, -196, line('#a5713f', 14)); text(c, s or 'FLOUR', 0, -80, 44, '#8a5532', maxw=150)
def bucket(c, t, s): hoop(c, 0, -120, 62, 90); cel(c, poly((-70, -126), (70, -126), (52, 0), (-52, 0)), '#7f9fb8', 7); c.drawPath(oval(0, -126, 70, 18), fill('#8fe0ff')); c.drawPath(oval(0, -126, 70, 18), line(INK, 6))
def broom(c, t, s): c.drawLine(0, -430, 0, -110, line(INK, 26)); c.drawLine(0, -430, 0, -110, line('#a66a3b', 14)); cel(c, poly((-26, -130), (26, -130), (66, 0), (-66, 0)), '#e2b45a', 7); [c.drawLine(i * 13, -100, i * 24, -8, line('#a5713f', 4)) for i in (-2, -1, 0, 1, 2)]; c.drawLine(-32, -108, 32, -108, line('#c9423a', 14))
def cup(c, t, s): hoop(c, 44, -26, 22, 20, 6, '#ffffff'); cel(c, poly((-42, -70), (42, -70), (30, 0), (-30, 0)), '#ffffff', 6); c.drawLine(-36, -44, 34, -44, line('#4db2ef', 9))
def tray(c, t, s): B(c, -150, -16, 300, 18, '#c7ccd9', 9); [(c.save(), c.translate(x, -14), cup(c, t, s), c.restore()) for x in (-92, 0, 92)]
def teapot(c, t, s): hoop(c, 0, -118, 50, 60, 9, '#33304a'); cel(c, smooth([(70, -70), (128, -110), (140, -96), (90, -30)]), '#c9446b', 6); O(c, 0, -62, 84, 64, '#e2607f', 7, hi=True); O(c, 0, -128, 14, 14, '#ffcf4a', 5)
def car(c, t, s, q='#e5533d'):
    cel(c, smooth([(-190, -130), (-130, -236), (90, -240), (180, -140)]), q, 8); [cel(c, poly(*p), '#bfe9ff', 6) for p in (((-140, -140), (-104, -212), (-26, -214), (-26, -140)), ((0, -140), (0, -214), (76, -214), (128, -140)))]
    cel(c, smooth([(-300, -50), (-296, -130), (-180, -146), (190, -146), (300, -112), (306, -44), (0, -36)]), q, 8, (0, -16)); O(c, 288, -98, 16, 20, '#fff1a8', 5); c.drawLine(-60, -96, -24, -96, line(INK, 8)); wheel(c, -176, -46, 50); wheel(c, 180, -46, 50)
def bus(c, t, s):
    B(c, -560, -330, 1120, 290, '#ffc02e', 30, 9, (0, -26)); c.drawRect(R(-556, -160, 556, -138), fill(INK)); [B(c, x, -296, 128, 104, '#bfe9ff', 10, 6) for x in range(-520, 380, 146)]; B(c, 412, -296, 120, 220, '#e9a01e', 8, 6); text(c, s or 'SCHOOL BUS', -60, -82, 56, INK); wheel(c, -360, -44, 58); wheel(c, 330, -44, 58); O(c, 548, -92, 14, 22, '#fff1a8', 5)
def barbell(c, t, s): c.drawLine(-330, -90, 330, -90, line(INK, 26)); c.drawLine(-330, -90, 330, -90, line('#c7ccd9', 14)); [B(c, q * x - w / 2, -90 - h, w, h * 2, k, 10, 7) for q in (-1, 1) for x, w, h, k in ((210, 40, 90, '#e5533d'), (256, 40, 90, '#3c7fb0'), (298, 32, 64, '#4a4668'))]; text(c, s, 0, -128, 60, '#ffffff', INK, 14) if s else None
def scale_(c, t, s): B(c, -230, -44, 460, 44, '#8c93a8', 8, 7); B(c, 206, -330, 34, 300, '#8c93a8', 6, 6); B(c, 116, -430, 214, 116, '#1f2a4a', 14, 7); text(c, s or '0 KG', 223, -352, 58, '#6dfbb0', maxw=190)
def well(c, t, s):
    [B(c, x, -400, 26, 280, '#8a5532', 4, 6) for x in (-130, 104)]; cel(c, poly((-190, -380), (0, -500), (190, -380)), '#c9563d', 8); c.drawLine(-120, -330, 120, -330, line(INK, 26)); c.drawLine(-120, -330, 120, -330, line('#a66a3b', 14)); c.drawLine(0, -330, 0, -150, line('#e6cfa0', 9)); B(c, -160, -170, 320, 170, '#9aa3b8', 18, 8); [c.drawLine(-150, y, 150, y, line('#6d7690', 5)) for y in (-116, -60)]
def irondoor(c, t, s): B(c, -140, -520, 280, 520, '#5d6780', 8, 9); [O(c, x, y, 10, 10, '#aab2c6', 4) for x in (-112, 112) for y in range(-486, 0, 90)]; O(c, 84, -250, 22, 22, '#ffcf4a', 6); B(c, -90, -440, 180, 110, '#727d99', 8, 5); text(c, s, 0, -366, 50, '#ffffff', maxw=160) if s else None
def ball(c, t, s): c.save(); c.translate(0, -56); c.rotate(t * 160); O(c, 0, 0, 56, 56, '#ffffff', 7); c.drawPath(poly((0, -24), (23, -7), (14, 20), (-14, 20), (-23, -7)), fill(INK)); [c.drawLine(24 * math.cos(a), 24 * math.sin(a), 52 * math.cos(a), 52 * math.sin(a), line(INK, 6)) for a in [math.radians(-90 + i * 72) for i in range(5)]]; c.restore()
def alarm(c, t, s):
    [O(c, x, -196, 40, 30, '#ffcf4a') for x in (-52, 52)]; [c.drawLine(x, -30, x * 1.4, 0, line(INK, 18)) for x in (-56, 56)]; O(c, 0, -100, 104, 100, '#c9423a', 8); B(c, -80, -140, 160, 78, '#1f2a4a', 12, 6); text(c, s or '10', 0, -80, 58, '#ffd35a', maxw=140)
def bench(c, t, s): [B(c, -250, y, 500, 30, '#a66a3b', 6, 6) for y in (-236, -186)]; B(c, -262, -128, 524, 30, '#c48a55', 6, 6); [B(c, x, -106, 24, 106, '#3d4a6b', 4, 5) for x in (-220, 196)]
def suitcase(c, t, s): hoop(c, 0, -140, 40, 42, 10, '#5a3b26'); B(c, -104, -146, 208, 146, '#b9713c', 14, 7); [c.drawLine(x, -142, x, -6, line('#7a4526', 12)) for x in (-62, 62)]
def harmonica(c, t, s): B(c, -58, -30, 116, 32, '#c7ccd9', 8, 5); [c.drawRect(R(x, -20, x + 8, -8), fill(INK)) for x in range(-46, 46, 15)]
def lantern(c, t, s): c.drawCircle(0, -60, 130, fill('#fff1a8', 90, blur=40)); hoop(c, 0, -110, 30, 46, 7); B(c, -40, -112, 80, 112, '#ffe08a', 12, 6); [c.drawLine(x, -108, x, -4, line(INK, 6)) for x in (-16, 16)]
def camera(c, t, s): B(c, -62, -80, 124, 80, '#e5344e', 14, 6); O(c, 6, -40, 28, 28, '#33304a', 5); O(c, 6, -40, 13, 13, '#8fe6ff', 4); B(c, -40, -96, 40, 20, '#33304a', 5, 5)
def chest(c, t, s): B(c, -130, -120, 260, 120, '#a5662f', 8, 7); cel(c, smooth([(-136, -112), (-120, -190), (0, -212), (120, -190), (136, -112)]), '#c48a55', 7); B(c, -22, -146, 44, 56, '#ffcf4a', 6, 5)
def beam(c, t, s): B(c, -900, -80, 1800, 84, '#7a8298', 4, 8, (0, -14)); [c.drawLine(x, -70, x + 60, -8, line('#565e74', 8)) for x in range(-880, 860, 90)]
def cabin(c, t, s): c.drawLine(0, -300, 0, -220, line(INK, 14)); cel(c, smooth([(-150, -200), (0, -250), (150, -200)]), '#ffcf4a', 7); [B(c, x, -204, 14, 110, '#8c93a8', 3, 4) for x in (-120, 106)]; cel(c, smooth([(-146, -110), (146, -110), (120, -10), (0, 4), (-120, -10)]), s if s.startswith('#') else '#e2607f', 7)
def fridge(c, t, s): B(c, -110, -400, 220, 400, '#dfe8f0', 16, 8); c.drawLine(-106, -260, 106, -260, line(INK, 6)); [c.drawLine(78, a, 78, b, line(INK, 12)) for a, b in ((-360, -300), (-220, -120))]
def piano(c, t, s): B(c, -240, -330, 480, 330, '#4a2f35', 10, 8); B(c, -262, -170, 524, 60, '#ffffff', 4, 7); [c.drawRect(R(x, -168, x + 14, -138), fill(INK)) for x in range(-240, 240, 36)]
def boat(c, t, s): c.drawLine(-60, -150, -60, -380, line(INK, 20)); B(c, 10, -270, 170, 130, '#f4ead2', 8, 7); B(c, 40, -244, 60, 50, '#bfe9ff', 6, 5); cel(c, smooth([(-360, -170), (0, -140), (380, -190), (290, -20), (0, 6), (-280, -16)]), '#c9423a', 9, (0, -26)); text(c, s or 'MARLENE', 0, -56, 52, '#ffffff')
def sandwich(c, t, s): cel(c, smooth([(-66, -34), (-50, -74), (0, -84), (50, -74), (66, -34)]), '#e9a24c'); c.drawLine(-62, -30, 62, -30, line('#5fae55', 16)); B(c, -62, -24, 124, 24, '#dba055', 9, 5)
def trophy(c, t, s): hoop(c, 0, -110, 82, -50, 10, '#f0b43c'); cel(c, smooth([(-60, -170), (60, -170), (46, -80), (0, -50), (-46, -80)]), '#ffcf4a', 6); B(c, -44, -36, 88, 36, '#6a4a3a', 6, 5)
def notebook(c, t, s): B(c, -54, -130, 108, 130, '#8b62b5', 8, 6); B(c, -34, -108, 68, 34, '#fff6e0', 4, 4)
def mic(c, t, s): c.drawLine(0, 0, 0, -80, line(INK, 28)); c.drawLine(0, 0, 0, -80, line('#4a4668', 16)); O(c, 0, -104, 32, 34, '#aab2c6')
def bell(c, t, s): c.save(); c.translate(0, -190); c.rotate(9 * math.sin(t * 6)); O(c, 0, 180, 24, 24, '#e2a23b'); cel(c, smooth([(-34, 0), (34, 0), (64, 100), (110, 170), (-110, 170), (-64, 100)]), '#ffcf4a', 7, hi=True); c.restore()
def sofa(c, t, s): B(c, -300, -260, 600, 180, '#c94f3c', 40, 8); B(c, -260, -140, 520, 90, '#e06a52', 24, 7); [B(c, x, -190, 80, 170, '#c94f3c', 30, 8) for x in (-340, 260)]; [c.drawLine(x, -20, x, 0, line(INK, 18)) for x in (-270, 270)]
def pole(c, t, s): c.drawLine(0, 0, 0, -640, line(INK, 30)); c.drawLine(0, 0, 0, -640, line('#5d6780', 18)); c.drawCircle(70, -630, 110, fill('#fff1a8', 100, blur=36)); c.drawLine(0, -640, 70, -650, line(INK, 26)); O(c, 78, -636, 36, 22, '#fff1a8')
def table(c, t, s): B(c, -260, -190, 520, 34, '#c48a55', 8, 7); [B(c, x, -158, 26, 158, '#a66a3b', 4, 6) for x in (-230, 204)]
def rope(c, t, s): c.drawLine(-900, -40, 900, -40, line(INK, 26)); c.drawLine(-900, -40, 900, -40, line('#e6cfa0', 14)); [c.drawLine(x, -46, x + 16, -34, line('#a5713f', 4)) for x in range(-890, 890, 34)]

def chain(c, t, s): [O(c, 0, y, 22 if k % 2 else 12, 36, '#8c93a8', 6) for k, y in enumerate(range(-1300, -230, 52))]; cel(c, smooth([(-150, -20), (-170, -150), (-90, -240), (80, -250), (170, -160), (150, -20), (0, 0)]), '#8f8aa0', 9, (24, -18)); text(c, s or '2 TONS', 0, -100, 60, '#ffffff', INK, 12)
def grip(c, t, s): pass


ITEMS = {'scale': scale_, **{f.__name__: f for f in (sack, bucket, broom, cup, tray, teapot, car, bus, barbell, well, irondoor, ball, alarm, bench, suitcase, harmonica, lantern, camera, chest, beam, cabin, fridge, piano, boat, sandwich, trophy, notebook, mic, bell, sofa, pole, table, rope, chain, grip)}}
HANG = {'sack': 214, 'bucket': 204, 'suitcase': 180, 'lantern': 154, 'teapot': 176}      # carried by the top
BIG = {'car', 'bus', 'barbell', 'beam', 'fridge', 'piano', 'boat', 'sofa', 'table', 'irondoor', 'cabin', 'scale', 'chest', 'bench', 'rope'}


def draw(c, name, t=0, label=''): ITEMS[name](c, t, label or '')


def held(c, spec, LH, RH, pose, t, f):
    """Draw a carried item at the hands. spec: 'name' or 'name:LABEL'."""
    n, _, lab = spec.partition(':'); lab = lab.replace('_', ' ')
    if n not in ITEMS: return
    mx, my = (LH[0] + RH[0]) / 2, (LH[1] + RH[1]) / 2; h = RH if f >= 0 else LH; c.save()
    if pose in ('up', 'cheer') or n in BIG and pose not in ('hold', 'reach'): c.translate(mx, min(LH[1], RH[1]) - 12)
    elif pose in ('hold', 'pray', 'reach', 'cross'): c.translate(mx + 26 * (1 if f >= 0 else -1), my + (90 if n in HANG or n in BIG else 30))
    elif n in HANG: c.translate(h[0], h[1] + HANG[n] - 8); c.rotate(3 * math.sin(t * 3))
    elif n == 'broom': c.translate(h[0], h[1] + 226)
    else: c.translate(h[0], h[1] + 8)
    draw(c, n, t, lab); c.restore()
