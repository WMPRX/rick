"""Cast for 'Onoda: the last soldier' Short, built with the Ricks Clips character system (gen.py + castlib.py).
Writes painted PNG layers into OUT: legs_*, <tag>_body, <tag>_h_<face>, <tag>_a_<pose>.
Onoda's arm layers are drawn on a double-wide canvas (1480 px, pivot x 740) so the rifle can reach past the card edge."""
import sys, os, copy, re
OUT_DIR = sys.argv[1] if len(sys.argv) > 1 else 'assets/ch'
sys.argv = [sys.argv[0], OUT_DIR]
exec(open('/home/claude/oil/castlib.py').read())
from PIL import Image

for k in ('stand', 'a', 'b', 'wide'): R(legs(k), f'legs_{k}')

HDRW = '<svg xmlns="http://www.w3.org/2000/svg" width="1480" height="1600" viewBox="-370 -120 1480 1720">'

def SHEEN(col, rim='#FFE2B8'):
    return (f'<path d="M180,700 C160,800 166,930 200,1040" stroke="{col}" stroke-width="30" fill="none" opacity="0.6" stroke-linecap="round" filter="url(#b8)"/>'
            '<path d="M196,720 C186,800 188,880 204,960" stroke="#FFFFFF" stroke-width="9" fill="none" opacity="0.75" stroke-linecap="round"/>'
            f'<path d="M560,720 C600,820 600,940 570,1050" stroke="{rim}" stroke-width="14" fill="none" opacity="0.45" stroke-linecap="round" filter="url(#b8)"/>'
            '<path d="M250,640 C330,610 420,610 500,640" stroke="#FFFFFF" stroke-width="16" fill="none" opacity="0.35" filter="url(#b8)"/>')
def GLOSS(x0, y0, x1, y1, col='#FFFFFF', w=20):
    mx, my = (x0 + x1) / 2 - 20, (y0 + y1) / 2 - 30
    return (f'<path d="M{x0},{y0} Q{mx},{my} {x1},{y1}" stroke="{col}" stroke-width="{w}" fill="none" opacity="0.6" stroke-linecap="round" filter="url(#b8)"/>'
            f'<path d="M{x0 + 8},{y0 - 4} Q{mx + 6},{my + 4} {x1 - 8},{y1 + 2}" stroke="#FFFFFF" stroke-width="{w * 0.38:.0f}" fill="none" opacity="0.85" stroke-linecap="round"/>')
def btns(xs, ys, col, r=15): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" {SO(6)}/><circle cx="{x - 4}" cy="{y - 4}" r="4" fill="#FFF6D8"/>' for y in ys for x in xs)
def sides(col): return f'<path d="M100,230 C104,310 118,360 146,396 C150,340 170,290 206,252Z" fill="{col}"/><path d="M640,230 C640,310 630,360 606,396 C600,340 584,290 548,252Z" fill="{col}"/>'
def top_hair(col, h=250): return f'<path d="M100,200 L650,200 L650,{h} C520,{h - 24} 240,{h - 24} 100,{h + 6}Z" fill="{col}"/>'
def moust(col, y=428, w=1.0):
    return (f'<g transform="translate(372 {y}) scale({w} 1) translate(-372 {-y})"><path d="M276,{y} C300,{y - 30} 346,{y - 30} 372,{y - 10} C398,{y - 30} 444,{y - 30} 468,{y} C440,{y + 18} 404,{y + 16} 372,{y + 6} C340,{y + 16} 304,{y + 18} 276,{y}Z" fill="{col}" {SO(9)}/></g>')
GLASSES = dict(glasses=True)

# ---------------------------------------------------------------- props
def rifle(x0, y0, x1, y1, bayonet=False):
    """Arisaka-style rifle from butt (x0,y0) to muzzle (x1,y1)"""
    import math
    dx, dy = x1 - x0, y1 - y0; Lr = math.hypot(dx, dy); a = math.degrees(math.atan2(dy, dx))
    s = f'<g transform="translate({x0} {y0}) rotate({a:.1f})">'
    s += (f'<path d="M0,-34 L{Lr * 0.30:.0f},-16 L{Lr * 0.34:.0f},-14 L{Lr * 0.78:.0f},-12 L{Lr * 0.78:.0f},8 L{Lr * 0.36:.0f},10 L{Lr * 0.30:.0f},26 L{Lr * 0.24:.0f},12 L0,40 Z" fill="#8A5530" {SO(11)}/>'
          f'<path d="M10,-20 L{Lr * 0.28:.0f},-6" stroke="#C88A52" stroke-width="9" stroke-linecap="round" opacity="0.9"/>'
          f'<path d="M{Lr * 0.30:.0f},-16 L{Lr:.0f},-16 L{Lr:.0f},-4 L{Lr * 0.30:.0f},-4Z" fill="#3A3A48" {SO(8)}/>'
          f'<path d="M{Lr * 0.36:.0f},-22 h{Lr * 0.12:.0f} v-8 h-{Lr * 0.12:.0f}Z" fill="#4A4A5A" {SO(6)}/>'
          f'<circle cx="{Lr * 0.40:.0f}" cy="10" r="11" fill="#4A4A5A" {SO(6)}/>'
          f'<path d="M{Lr * 0.45:.0f},-12 v22 M{Lr * 0.66:.0f},-12 v22" stroke="#3A3A48" stroke-width="12"/>'
          f'<path d="M{Lr * 0.40:.0f},-18 h{Lr * 0.5:.0f}" stroke="#9A9AAE" stroke-width="4" opacity="0.8"/>')
    if bayonet:
        s += f'<path d="M{Lr:.0f},-12 L{Lr + 150:.0f},-10 L{Lr:.0f},-2Z" fill="#D6D8E4" {SO(6)}/>'
    return s + '</g>'
def leaflet(x, y, w=230, h=170, rot=0):
    lines = ''.join(f'<path d="M{x + 26},{y + 70 + i * 22} h{w - 52 - (i % 2) * 40}" stroke="#4A3A40" stroke-width="7" stroke-linecap="round"/>' for i in range(4))
    return (f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#FBF3DE" {SO(9)}/>'
            f'<circle cx="{x + 46}" cy="{y + 38}" r="20" fill="#D83A30"/><path d="M{x + 82},{y + 30} h{w - 110} M{x + 82},{y + 48} h{w - 140}" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>{lines}</g>')
def order_paper(x, y, w=250, h=200):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#FFF8E8" {SO(9)}/>'
            + ''.join(f'<path d="M{x + 30},{y + 40 + i * 28} h{w - 60 - (i % 3) * 30}" stroke="#4A3A40" stroke-width="7" stroke-linecap="round"/>' for i in range(5))
            + f'<circle cx="{x + w - 46}" cy="{y + h - 36}" r="22" fill="none" stroke="#D83A30" stroke-width="7"/>')
def book(x, y):
    return (f'<path d="M{x},{y} C{x + 60},{y - 20} {x + 110},{y - 10} {x + 130},{y + 10} C{x + 150},{y - 10} {x + 200},{y - 20} {x + 260},{y} L{x + 260},{y + 150} C{x + 200},{y + 130} {x + 150},{y + 140} {x + 130},{y + 160} C{x + 110},{y + 140} {x + 60},{y + 130} {x},{y + 150}Z" fill="#FBF3DE" {SO(10)}/>'
            f'<path d="M{x + 130},{y + 10} V{y + 160}" stroke="{INK}" stroke-width="7"/>'
            + ''.join(f'<path d="M{x + 24},{y + 30 + i * 22} q50,-8 90,0 M{x + 146},{y + 30 + i * 22} q50,-8 90,0" stroke="#9A8A80" stroke-width="5" fill="none"/>' for i in range(5)))
def torch(x, y, ang=-10):
    return (f'<g transform="rotate({ang} {x} {y})"><path d="M{x},{y - 40} L{x + 900},{y - 230} L{x + 900},{y + 230} L{x},{y + 40}Z" fill="#FFF4B0" opacity="0.28"/>'
            f'<rect x="{x - 70}" y="{y - 20}" width="80" height="40" rx="8" fill="#3A3A48" {SO(8)}/><rect x="{x}" y="{y - 30}" width="26" height="60" rx="6" fill="#FFE68A" {SO(8)}/></g>')
def mega(x, y):
    return (f'<path d="M{x},{y - 20} L{x + 150},{y - 80} L{x + 150},{y + 80} L{x},{y + 20}Z" fill="#E8E2D2" {SO(10)}/><ellipse cx="{x + 150}" cy="{y}" rx="22" ry="80" fill="#C8C0AE" {SO(9)}/>'
            f'<path d="M{x + 20},{y - 14} L{x + 130},{y - 60}" stroke="#fff" stroke-width="8" opacity="0.7" stroke-linecap="round"/>')

def A(lp, lh, rp, rh, under='', over='', wide=False, lhand=True, rhand=True):
    return ((HDRW if wide else HDR) + SH + under + f'<path d="{lp}" {L} stroke-width="38"/>' + (hand(*lh) if lhand else '')
            + f'<path d="{rp}" {L} stroke-width="38"/>' + (hand(*rh) if rhand else '') + over + '</svg>')
def arm_set(tag, poses, seed, wide=False):
    for pn, a in poses.items():
        if isinstance(a, tuple) and len(a) == 2 and isinstance(a[0], str) and a[0] in LA:
            svg = arms(*a)
            if wide: svg = svg.replace(HDR, HDRW, 1)
        else:
            svg = a
        R(svg, f'{tag}_a_{pn}', seed + 2, 0.8)
def make2(tag, sp, heads, poses, seed, wide=False, behind_body=''):
    sp = dict(sp, pose='none'); body, _ = split(gen.char(sp))
    if behind_body:
        i = body.index('<path d="' + gen.TOR + '" fill="url(#body)"/>'); body = body[:i] + behind_body + body[i:]
    R(body, f'{tag}_body', seed, 1.0)
    for hn, ov in heads.items():
        c = copy.deepcopy(sp); c.update(ov)
        if 'face' in ov and 'face' in sp: c['face'] = sp['face'] + ov['face']
        R(split(gen.char(c))[1], f'{tag}_h_{hn}', seed + 1, 0.55)
    arm_set(tag, poses, seed, wide)

STUB = ''.join(f'<circle cx="{x}" cy="{y}" r="4" fill="#6A5A60" opacity="0.55"/>' for x, y in
               [(230 + (i * 37) % 290, 470 + (i * 53) % 130) for i in range(46)] if not (300 < x < 460 and 440 < y < 500))
TEAR = drop(300, 440, 0.9) + drop(458, 436, 0.9)
HN2 = dict(HN, tear=dict(blink=True, face=TEAR), angry=dict(expr='sus', face=f'<path d="M250,300 L346,330 M494,300 L398,330" {L} stroke-width="16"/>'))

# ================================================================ ONODA: ragged IJA uniform, field cap with neck flaps, rifle
OLV = ('#B6A468', '#A09052', '#8C7C46', '#6C5F34', '#594E2A')
patches = (f'<path d="M190,820 l70,-10 l8,70 l-72,8Z" fill="#7A6A3A" {SO(6)}/><path d="M200,830 l50,-6 M206,850 l50,-6" stroke="#5A4E2A" stroke-width="4"/>'
           f'<path d="M470,940 l80,6 l-6,66 l-80,-6Z" fill="#9A8A50" {SO(6)}/>')
rags = ''.join(f'<path d="M{x},1096 l18,46 l18,-46Z" fill="#594E2A"/>' for x in range(170, 560, 44))
onoda = dict(name='onoda', bounce='#D8D0A8', body=OLV,
    clothes=SHEEN('#E8DCA0') + patches + f'<path d="M300,600 L372,700 L452,600Z" fill="#E4D8B4" {SO(8)}/><path d="M372,700 V1080" stroke="#594E2A" stroke-width="8"/>'
            + btns((340, 404), (760, 860), '#8C7A4A', 12) + f'<path d="M220,760 h100 v70 h-100Z M430,760 h100 v70 h-100Z" fill="none" stroke="#594E2A" stroke-width="7"/>'
            + f'<path d="M120,980 C260,994 470,990 610,976 L610,1036 C470,1050 260,1052 130,1042Z" fill="#5A3A22"/>'
            + ''.join(f'<rect x="{x}" y="978" width="58" height="62" rx="8" fill="#6E4A2A" {SO(6)}/>' for x in (180, 250, 450, 520))
            + f'<rect x="346" y="982" width="52" height="54" rx="6" fill="#B8A060" {SO(6)}/>' + rags
            + f'<path d="M540,610 L190,980" stroke="{INK}" stroke-width="30"/><path d="M540,610 L190,980" stroke="#7A5A32" stroke-width="18"/>',
    over=f'<path d="M232,646 C300,616 460,612 520,646 L500,680 C440,656 300,660 252,684Z" fill="#9A8A50" {SO(9)}/>',
    behind=(f'<path d="M110,240 C90,380 100,520 150,640 L250,600 C210,500 200,380 210,250Z" fill="#C8B888" {SO(12)}/>'
            f'<path d="M640,240 C660,380 650,520 600,640 L500,600 C540,500 550,380 540,250Z" fill="#C8B888" {SO(12)}/>'
            f'<path d="M140,330 C130,430 140,520 170,600 M610,330 C620,430 610,520 580,600" stroke="#A89868" stroke-width="8" fill="none" stroke-linecap="round"/>'),
    inhead=FACE_GLOW + top_hair('#2A1E1E', 236) + sides('#2A1E1E') + '<path d="M150,420 C170,520 230,600 300,630" stroke="#C8A890" stroke-width="20" fill="none" opacity="0.35" filter="url(#b8)"/>',
    face=STUB + '<path d="M196,520 C220,540 240,544 260,540 M560,520 C536,540 516,544 496,540" stroke="#B89A92" stroke-width="7" fill="none" stroke-linecap="round" opacity="0.7"/>',
    defs=grad('ocap', ('#A8985C', '#968648', '#83743E', '#62562E', '#524826'), 110, 640),
    hat=('<g transform="translate(0 -30)">' + f'<path d="M126,250 C110,120 240,44 376,44 C512,44 644,116 628,250 C520,226 236,226 126,250Z" fill="url(#ocap)" {SO(14)}/>'
         + GLOSS(200, 190, 320, 90, '#F0E4B0', 20)
         + f'<path d="M126,244 C250,222 510,222 630,246 L630,282 C510,258 250,258 126,282Z" fill="#6C5F34" {SO(10)}/>'
         + f'<path d="M150,276 C260,256 500,256 610,278 C620,310 560,330 380,332 C200,330 140,308 150,276Z" fill="#4A4026" {SO(11)}/>'
         + f'<path d="M378,120 l14,30 l33,4 l-24,22 l7,32 l-30,-16 l-30,16 l7,-32 l-24,-22 l33,-4Z" fill="#F2C24A" {SO(7)}/>'
         + '<path d="M210,110 l40,40 M520,90 l-30,50" stroke="#5A4E2A" stroke-width="6" stroke-linecap="round"/></g>'))
POSES = dict(hang=('hang', 'hang'), hip=('hip', 'hip'), up=('up', 'up'), cheek=('cheek', 'cheek'), hip1=('hip', 'hang'), walkA=('hang', 'hang'), walkB=('hang', 'hang'), high=('high', 'high'))
ON = {}
# rifle held upright at the right side, butt on the ground
ON['hang'] = A(LA['hang'][0], LA['hang'][1], 'M560,650 C612,730 640,830 646,910 C652,960 650,990 640,1010', (640, 1016),
               under=rifle(650, 1530, 676, 400), wide=True)
ON['hip'] = A(LA['hip'][0], LA['hip'][1], 'M560,650 C612,730 640,830 646,910 C652,960 650,990 640,1010', (640, 1016),
              under=rifle(650, 1530, 676, 400), wide=True)
# aiming to screen right: stock at the shoulder, barrel far past the card edge
ON['aim'] = A('M232,660 C320,780 560,760 760,640', (770, 636), 'M560,650 C600,720 620,720 610,690', (606, 684),
              under=rifle(470, 670, 1100, 610, bayonet=True), wide=True)
ON['aim2'] = A('M232,660 C320,780 560,750 760,620', (770, 616), 'M560,650 C600,720 620,720 610,680', (606, 676),
               under=rifle(470, 650, 1100, 560, bayonet=True), wide=True)
# port arms: rifle diagonal across the chest
ON['hold'] = A('M232,660 C190,800 250,900 320,900', (326, 896), 'M560,650 C650,700 640,760 560,700', (552, 696),
               under=rifle(220, 1060, 690, 320), wide=True)
ON['salute'] = A(LA['hang'][0], LA['hang'][1], 'M560,650 C760,640 800,420 700,250', (694, 240), wide=True)
ON['read'] = A('M232,660 C190,760 220,850 280,850', (284, 846), 'M560,650 C600,760 540,850 470,850', (466, 846),
               over=leaflet(250, 740, 250, 180, -6) + hand(284, 846) + hand(466, 846), wide=True)
ON['crumple'] = A(LA['hip'][0], LA['hip'][1], 'M560,650 C680,700 720,600 700,470', (700, 460),
                  over=f'<path d="M660,420 l40,-20 l36,14 l10,40 l-24,34 l-40,6 l-30,-30Z" fill="#FBF3DE" {SO(9)}/><path d="M680,430 l40,20 M690,470 l30,-30" stroke="#8A7A70" stroke-width="5"/>' + hand(700, 460), wide=True)
ON['give'] = A('M232,660 C200,760 210,850 236,880', (240, 884), 'M560,650 C590,760 560,850 520,880', (516, 884),
               under=rifle(40, 890, 760, 870), wide=True)
ON['empty'] = arms('hang', 'hang').replace(HDR, HDRW, 1)
ON['up'] = arms('up', 'up').replace(HDR, HDRW, 1)
ON['cheek'] = arms('cheek', 'cheek').replace(HDR, HDRW, 1)
ON['cross'] = A('M232,660 C200,820 400,860 520,800', (526, 796), 'M560,650 C600,820 380,870 250,820', (244, 816), wide=True)
ON['walkA'] = ON['hang']; ON['walkB'] = ON['hang']
make2('onoda', onoda, HN2, ON, 301, wide=True)

# ================================================================ SUZUKI: 24, long hair, denim jacket, yellow tee, big backpack
DEN = ('#6E9EE0', '#5888D0', '#4A78BE', '#34599A', '#2A4A86')
pack = (f'<path d="M150,640 C120,700 110,860 130,1000 L620,1000 C640,860 630,700 600,640 C520,590 230,590 150,640Z" fill="#E0572E" {SO(13)}/>'
        f'<path d="M190,600 C220,500 520,500 560,600" fill="#C8441E" {SO(12)}/><path d="M250,560 C300,520 450,520 500,560" stroke="#FFB08A" stroke-width="12" fill="none" opacity="0.7" stroke-linecap="round"/>'
        f'<rect x="110" y="980" width="530" height="70" rx="34" fill="#4A8A4A" {SO(10)}/><path d="M150,1000 h450" stroke="#7ABA6A" stroke-width="8"/>')
suzuki = dict(name='suzuki', bounce='#D8E4FA', body=DEN,
    clothes=SHEEN('#B8D4FF') + f'<path d="M286,600 L372,1120 L462,600Z" fill="#FFD43E"/><path d="M330,700 C350,740 400,740 420,700" stroke="#E0A818" stroke-width="10" fill="none"/>'
            + f'<path d="M286,600 L340,1120 M462,600 L408,1120" stroke="{INK}" stroke-width="9" fill="none"/>'
            + f'<path d="M200,760 h80 v70 h-80Z M470,760 h80 v70 h-80Z" fill="none" stroke="#2A4A86" stroke-width="7"/>' + btns((236, 510), (796,), '#E8E0D0', 10)
            + ''.join(f'<path d="M{x},640 V1120" stroke="#C8441E" stroke-width="30"/><path d="M{x},640 V1120" stroke="{INK}" stroke-width="4" opacity="0.5"/>' for x in (238, 512))
            + f'<path d="M120,1060 C260,1074 470,1070 610,1056 L610,1140 L120,1140Z" fill="#2A3A5A"/>',
    over=f'<path d="M246,640 L300,620 L340,700 L300,720Z M500,640 L448,620 L408,700 L448,720Z" fill="#5888D0" {SO(9)}/>',
    behind=f'<path d="M96,300 C70,460 90,580 150,640 L220,560 C190,480 190,380 210,300Z" fill="#241A1C" {SO(12)}/><path d="M650,300 C676,460 656,580 596,640 L526,560 C556,480 556,380 536,300Z" fill="#241A1C" {SO(12)}/>',
    inhead=FACE_GLOW + '<path d="M90,210 L660,210 L660,330 C600,260 520,236 470,250 C420,300 330,290 280,250 C220,250 150,280 90,340Z" fill="#241A1C"/><path d="M200,230 C260,212 320,214 360,240" stroke="#5A4A50" stroke-width="10" fill="none" stroke-linecap="round"/>' + sides('#241A1C'),
    hat=(f'<path d="M110,280 C80,140 220,60 376,58 C532,60 672,140 640,280 C600,230 520,210 470,226 C420,276 330,270 280,226 C220,220 150,240 110,280Z" fill="#2E2226" {SO(13)}/>'
         + GLOSS(180, 200, 330, 100, '#8A7A8A', 22) + '<path d="M420,90 C470,110 520,150 540,200" stroke="#5A4A50" stroke-width="9" fill="none" stroke-linecap="round"/>'))
SZ = dict(POSES)
SZ['wave'] = ('hip', 'high')
SZ['promise'] = A(LA['hip'][0], LA['hip'][1], 'M560,650 C640,700 708,690 712,610 C714,570 708,530 700,496', (698, 484),
                  over=f'<path d="M700,470 L704,380" {L} stroke-width="22"/>')
SZ['bow'] = A('M232,660 C230,800 300,980 350,1040', (352, 1046), 'M560,650 C560,800 470,980 400,1040', (398, 1046))
SZ['open'] = A('M232,660 C150,760 80,780 40,720', (36, 712), 'M560,650 C640,760 700,780 730,720', (734, 712))
SZ['talk'] = A(LA['hang'][0], LA['hang'][1], 'M560,650 C660,720 700,760 690,680', (688, 670))
make2('suzuki', suzuki, HN2, SZ, 401, behind_body=pack)

# ================================================================ TANIGUCHI: old major turned bookseller; glasses, grey moustache
GREY = '#C9C4CE'
tani_face = moust('#D8D4DC', 432) + '<path d="M200,300 C230,290 260,292 280,300 M470,296 C500,288 530,290 556,300" stroke="#8E8898" stroke-width="5" fill="none" opacity="0.6"/>'
tanib = dict(name='tanib', bounce='#F0E0D0', body=('#B88A5A', '#A27448', '#8E623C', '#6E4A2C', '#5A3C24'),
    clothes=SHEEN('#F0C8A0') + f'<path d="M290,600 L372,1110 L456,600Z" fill="#F4EEE0"/><path d="M350,640 L372,900 L394,640 L372,610Z" fill="#2E4E8A" {SO(6)}/>'
            + f'<path d="M290,600 L350,1110 M456,600 L396,1110" stroke="{INK}" stroke-width="9" fill="none"/>' + btns((330, 414), (930, 1010), '#6E4A2C', 11)
            + ''.join(f'<path d="M{x},640 C{x - 10},800 {x + 10},960 {x},1110" stroke="#8E623C" stroke-width="6" fill="none" opacity="0.7"/>' for x in range(170, 600, 46))
            + f'<path d="M130,1000 C260,1030 480,1030 600,1000 L610,1140 L120,1140Z" fill="#3E5A3A" opacity="0.92"/><path d="M190,1010 h80 M480,1010 h80" stroke="#2A3E28" stroke-width="8"/>',
    over='', inhead=FACE_GLOW + top_hair(GREY, 228) + sides(GREY), face=tani_face, **GLASSES,
    hat=f'<path d="M150,250 C150,150 240,100 376,96 C512,100 600,150 600,250 C540,220 470,200 376,206 C280,200 210,220 150,250Z" fill="#DCD8E0" {SO(12)}/>' + GLOSS(200, 210, 300, 140, '#FFFFFF', 18))
TB = dict(POSES)
TB['book'] = A('M232,660 C190,760 220,850 250,850', (254, 846), 'M560,650 C600,760 540,850 500,850', (496, 846), over=book(244, 760) + hand(254, 846) + hand(496, 846))
TB['point'] = ('hip', 'up')
make2('tanib', tanib, HN2, TB, 501)

tanim = dict(tanib, name='tanim', body=('#A8A070', '#968E5C', '#827A4E', '#625C38', '#524C2E'),
    clothes=SHEEN('#ECE4B0') + f'<path d="M300,600 L372,700 L452,600Z" fill="#F4EEE0" {SO(8)}/><path d="M372,700 V1080" stroke="#524C2E" stroke-width="8"/>'
            + btns((372,), (760, 840, 920), '#E8B84A', 13) + f'<path d="M210,760 h100 v70 h-100Z M440,760 h100 v70 h-100Z" fill="none" stroke="#524C2E" stroke-width="7"/>'
            + f'<path d="M120,990 C260,1004 470,1000 610,986 L610,1044 C470,1058 260,1060 130,1050Z" fill="#4A3020"/><rect x="342" y="990" width="60" height="58" rx="6" fill="#E8B84A" {SO(6)}/>'
            + f'<path d="M200,700 h70 M200,716 h60" stroke="#D83A30" stroke-width="10" stroke-linecap="round"/><path d="M480,700 h70 M490,716 h60" stroke="#E8B84A" stroke-width="10" stroke-linecap="round"/>',
    hat=('<g transform="translate(0 -46)">' + f'<path d="M132,240 C112,120 240,52 376,52 C512,52 640,120 624,240 C520,218 236,218 132,240Z" fill="#8E8656" {SO(14)}/>'
         + GLOSS(190, 190, 320, 100, '#F0E8B8', 20)
         + f'<path d="M128,232 C250,210 510,210 628,234 L628,282 C510,258 250,258 128,282Z" fill="#C83A30" {SO(10)}/>'
         + f'<path d="M140,276 C260,254 500,254 616,276 C640,316 580,340 380,342 C190,340 110,316 140,276Z" fill="#2A2420" {SO(11)}/><path d="M230,306 C320,322 450,320 540,302" stroke="#6A6058" stroke-width="7" fill="none" stroke-linecap="round"/>'
         + f'<path d="M378,110 l14,30 l33,4 l-24,22 l7,32 l-30,-16 l-30,16 l7,-32 l-24,-22 l33,-4Z" fill="#F2C24A" {SO(7)}/></g>'))
TM = dict(POSES)
TM['read'] = A('M232,660 C190,760 220,850 260,850', (264, 846), 'M560,650 C600,760 540,850 490,850', (486, 846), over=order_paper(250, 700, 250, 200) + hand(264, 846) + hand(486, 846))
TM['point'] = ('hip', 'up')
make2('tanim', tanim, HN2, TM, 601)

# ================================================================ FRIENDS: gakuran student with cap, and a girl in a yellow sweater
gak = dict(name='fr1', bounce='#D0D4E8', body=('#3A3A52', '#2E2E44', '#26263A', '#1A1A2A', '#141422'),
    clothes=SHEEN('#8A8AB8') + f'<path d="M372,620 V1110" stroke="#0E0E18" stroke-width="10"/>' + btns((372,), (700, 780, 860, 940, 1020), '#E8B84A', 13)
            + f'<path d="M290,606 C330,630 420,630 462,606 L462,640 C420,660 330,660 290,640Z" fill="#26263A" {SO(8)}/>',
    over='', inhead=FACE_GLOW + top_hair('#1E1618', 240) + sides('#1E1618'), **GLASSES,
    hat=('<g transform="translate(0 -40)">' + f'<path d="M150,240 C140,150 250,110 376,110 C502,110 612,150 604,240 C520,224 236,224 150,240Z" fill="#26263A" {SO(13)}/>'
         + f'<path d="M150,236 C260,220 500,220 604,236 L604,266 C500,250 260,250 150,266Z" fill="#14141E" {SO(9)}/>'
         + f'<path d="M160,262 C260,248 500,248 600,262 C610,296 560,312 380,314 C200,312 150,296 160,262Z" fill="#0E0E16" {SO(10)}/>'
         + f'<circle cx="378" cy="196" r="22" fill="#E8B84A" {SO(7)}/>' + GLOSS(200, 210, 300, 150, '#8A8AB8', 14) + '</g>'))
make2('fr1', gak, HN2, dict(POSES, point=('hip', 'up')), 701)
girl = dict(name='fr2', bounce='#FAE6C8', body=('#FFD45A', '#F8C440', '#EEB430', '#C88E20', '#B07C18'),
    clothes=SHEEN('#FFF0B0') + ''.join(f'<path d="M{x},640 C{x - 8},800 {x + 8},960 {x},1110" stroke="#D89A20" stroke-width="7" fill="none" opacity="0.7"/>' for x in range(160, 600, 36))
            + f'<path d="M290,606 C330,660 420,660 462,606" fill="#FFFFFF" {SO(8)}/>' + f'<path d="M120,1040 C260,1054 470,1050 610,1036 L610,1140 L120,1140Z" fill="#B8342C"/>',
    over='', behind=f'<path d="M100,300 C60,520 90,700 170,760 C220,700 210,560 240,480 C500,480 520,560 510,760 C600,700 680,520 640,300 C600,160 160,160 100,300Z" fill="#1E1618" {SO(13)}/>',
    inhead=FACE_GLOW + '<path d="M90,200 L660,200 L660,300 C600,250 520,250 470,280 C420,250 330,250 280,280 C220,250 150,250 90,300Z" fill="#1E1618"/>',
    hat=f'<path d="M110,300 C90,150 230,70 376,70 C522,70 660,150 640,300 C600,250 520,240 470,270 C420,240 330,240 280,270 C220,240 150,250 110,300Z" fill="#241A1C" {SO(12)}/>' + GLOSS(190, 210, 330, 120, '#7A6A7A', 20)
        + f'<circle cx="560" cy="170" r="30" fill="#E0463C" {SO(8)}/>')
make2('fr2', girl, HN2, dict(POSES, point=('hip', 'up')), 801)

# ================================================================ SEARCH PARTY: US marine (gen.py) with torch, Japanese soldier with megaphone
mar = copy.deepcopy(gen.marine); mar['name'] = 'mar'
make2('mar', mar, HN2, dict(POSES, torch=A('M232,660 C200,780 250,830 330,820', (334, 816), 'M560,650 C640,740 680,740 700,700', (704, 696), over=torch(720, 690, -8))), 901)
js = dict(onoda, name='js', clothes=SHEEN('#E8DCA0') + f'<path d="M300,600 L372,700 L452,600Z" fill="#E4D8B4" {SO(8)}/><path d="M372,700 V1080" stroke="#594E2A" stroke-width="8"/>'
          + btns((372,), (760, 840, 920), '#B8A060', 12) + f'<path d="M120,980 C260,994 470,990 610,976 L610,1036 C470,1050 260,1052 130,1042Z" fill="#5A3A22"/>',
          face='', behind='')
make2('js', js, HN2, dict(POSES, mega=A('M232,660 C200,780 250,830 330,820', (334, 816), 'M560,650 C680,640 640,520 560,500', (556, 496), over=mega(560, 470))), 1001)

# ---------------------------------------------------------------- contact sheet
def comp(tag, h, a, lg='stand', wide=False):
    base = Image.open(f'{OUT}/legs_{lg}.png'); W0, H0 = base.size
    im = Image.new('RGBA', (W0 * 2 if wide else W0, H0), (0, 0, 0, 0)); ox = W0 // 2 if wide else 0
    im.alpha_composite(base, (ox, 0)); im.alpha_composite(Image.open(f'{OUT}/{tag}_body.png'), (ox, 0))
    ar = Image.open(f'{OUT}/{tag}_a_{a}.png'); im.alpha_composite(ar, (0 if ar.size[0] > W0 else ox, 0))
    hd = Image.open(f'{OUT}/{tag}_h_{h}.png'); hd = hd.resize((int(W0 * 1.2), int(H0 * 1.2)))
    nx, ny = int(370 * 1.5), int(716 * 1.5); lay = Image.new('RGBA', im.size, (0, 0, 0, 0))
    lay.paste(hd, (ox + nx - int(nx * 1.2), ny - int(ny * 1.2)), hd); im.alpha_composite(lay)
    return im
if __name__ == '__main__':
    cs = [('onoda', 'sus', 'aim', True), ('onoda', 'tear', 'salute', True), ('onoda', 'angry', 'hold', True), ('suzuki', 'happy', 'up', False), ('suzuki', 'smug', 'promise', False),
          ('tanib', 'shock', 'book', False), ('tanim', 'deadpan', 'read', False), ('fr1', 'happy', 'point', False), ('fr2', 'shock', 'cheek', False), ('mar', 'sus', 'torch', False), ('js', 'deadpan', 'mega', False)]
    tiles = []
    for c in cs:
        im = comp(c[0], c[1], c[2], wide=c[3]); tiles.append(im.resize((im.size[0] // 4, im.size[1] // 4)))
    Wt = sum(t.size[0] for t in tiles); S_ = Image.new('RGBA', (Wt, tiles[0].size[1]), '#6E8F6A'); x = 0
    for t in tiles: S_.alpha_composite(t, (x, 0)); x += t.size[0]
    S_.convert('RGB').save(os.path.join(os.path.dirname(OUT), 'cast_sheet.jpg'), quality=88); print('ok', len(os.listdir(OUT)))
