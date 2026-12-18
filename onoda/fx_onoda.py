"""Effect + set-dressing sprites for the Onoda Short (writes into ./fx relative to cwd)."""
import subprocess, io, math, os, random
from PIL import Image, ImageDraw, ImageFont
INK = "#2B1F2D"
os.makedirs('fx', exist_ok=True)
def SO(w=12): return f'stroke="{INK}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'
L = f'fill="none" stroke="{INK}" stroke-linecap="round" stroke-linejoin="round"'
def R(body, name, w=400, h=400, z=1.5, defs=''):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs>'
           '<filter id="b" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="26"/></filter>'
           '<filter id="b8" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="8"/></filter>'
           f'{defs}</defs>{body}</svg>')
    Image.open(io.BytesIO(subprocess.run(['rsvg-convert', '-z', str(z)], input=svg.encode(), capture_output=True, check=True).stdout)).convert('RGBA').save(f'fx/{name}.png')

# ---- polaroid target cards (440 x 520)
def polaroid(inner, name, label):
    R(f'<g transform="translate(20 20)"><rect x="0" y="0" width="400" height="480" rx="14" fill="#FBF6EA" {SO(12)}/>'
      f'<rect x="34" y="34" width="332" height="332" rx="6" fill="#8FB8C8"/><clipPath id="pc"><rect x="34" y="34" width="332" height="332" rx="6"/></clipPath>'
      f'<g clip-path="url(#pc)">{inner}</g><rect x="34" y="34" width="332" height="332" rx="6" fill="none" {SO(9)}/>'
      f'<text x="200" y="438" font-family="Montserrat" font-weight="800" font-size="50" text-anchor="middle" fill="{INK}">{label}</text>'
      f'<rect x="150" y="-14" width="100" height="44" fill="#F2D890" opacity="0.85" transform="rotate(-4 200 8)"/></g>', name, 440, 520)
jungle_bg = ('<rect x="0" y="0" width="400" height="400" fill="#5E9A5A"/>' + ''.join(
    f'<path d="M{x},400 C{x + 20},300 {x - 30},200 {x + 10},{120 + (x * 7) % 60}" stroke="#3E7A44" stroke-width="40" fill="none"/>' for x in range(30, 400, 70))
    + '<ellipse cx="200" cy="420" rx="260" ry="90" fill="#2E5A34"/>')
soldier_sil = (jungle_bg + f'<g transform="translate(200 230)"><path d="M-60,-120 C-60,-170 60,-170 60,-120 L66,-100 L-66,-100Z" fill="#1A1414"/>'
               f'<circle cx="0" cy="-60" r="58" fill="#1A1414"/><path d="M-70,0 C-80,60 -70,140 -60,180 L60,180 C70,140 80,60 70,0 C40,-20 -40,-20 -70,0Z" fill="#1A1414"/>'
               f'<path d="M-40,60 L150,-40" stroke="#1A1414" stroke-width="16"/><text x="0" y="-40" font-family="Montserrat" font-weight="800" font-size="90" text-anchor="middle" fill="#F2C24A">?</text></g>')
panda = ('<rect x="0" y="0" width="400" height="400" fill="#9CC88A"/>' + ''.join(f'<path d="M{x},400 L{x + 30},230" stroke="#5A8A3A" stroke-width="12"/>' for x in range(10, 400, 40))
         + f'<g transform="translate(200 230)"><circle cx="-90" cy="-90" r="42" fill="#222" {SO(8)}/><circle cx="90" cy="-90" r="42" fill="#222" {SO(8)}/>'
         f'<ellipse cx="0" cy="0" rx="130" ry="118" fill="#FFFFFF" {SO(10)}/><ellipse cx="-50" cy="-10" rx="34" ry="44" fill="#222" transform="rotate(-25 -50 -10)"/>'
         f'<ellipse cx="50" cy="-10" rx="34" ry="44" fill="#222" transform="rotate(25 50 -10)"/><circle cx="-46" cy="-16" r="10" fill="#fff"/><circle cx="46" cy="-16" r="10" fill="#fff"/>'
         f'<ellipse cx="0" cy="40" rx="22" ry="15" fill="#222"/><path d="M-20,66 Q0,80 20,66" {L} stroke-width="7"/>'
         f'<path d="M-130,110 C-110,170 110,170 130,110" fill="#222"/></g>')
bigfoot = ('<rect x="0" y="0" width="400" height="400" fill="#6E8AA8"/>' + ''.join(f'<path d="M{x},400 L{x + 40},{150 + (x * 13) % 80} L{x + 80},400Z" fill="#2E4A3A"/>' for x in range(-20, 400, 60))
           + '<g transform="translate(200 240)" filter="url(#b8)" opacity="0.95"><circle cx="0" cy="-110" r="48" fill="#3A2418"/>'
           '<path d="M-80,-60 C-110,0 -100,80 -60,120 L-50,180 L-10,180 L0,120 L10,180 L50,180 L60,120 C100,80 110,0 80,-60 C40,-90 -40,-90 -80,-60Z" fill="#3A2418"/>'
           '<path d="M-80,-50 C-130,0 -140,60 -130,100 M80,-50 C130,0 140,60 130,100" stroke="#3A2418" stroke-width="34" stroke-linecap="round" fill="none"/></g>'
           f'<text x="330" y="90" font-family="Montserrat" font-weight="800" font-size="80" text-anchor="middle" fill="#F2C24A" {SO(6)}>?</text>')
polaroid(soldier_sil, 'card_soldier', 'ASKER')
polaroid(panda, 'card_panda', 'PANDA')
polaroid(bigfoot, 'card_bigfoot', 'KOCAAYAK')
R(f'<path d="M70,210 L160,300 L340,90" fill="none" stroke="{INK}" stroke-width="62" stroke-linecap="round" stroke-linejoin="round"/>'
  f'<path d="M70,210 L160,300 L340,90" fill="none" stroke="#E0332A" stroke-width="40" stroke-linecap="round" stroke-linejoin="round"/>', 'check')
# ---- leaflet (falls from the planes)
R(f'<g transform="rotate(-4 200 150)"><rect x="40" y="40" width="320" height="230" rx="8" fill="#FBF3DE" {SO(10)}/><circle cx="96" cy="94" r="30" fill="#D83A30"/>'
  f'<path d="M146,82 h180 M146,108 h140" stroke="{INK}" stroke-width="13" stroke-linecap="round"/>'
  + ''.join(f'<path d="M70,{150 + i * 26} h{260 - (i % 2) * 50}" stroke="#5A4A50" stroke-width="8" stroke-linecap="round"/>' for i in range(4)) + '</g>', 'leaflet', 400, 300)
# ---- muzzle flash, smoke, sparks
pts = ' '.join(f'{200 + (190 if i % 2 == 0 else 70) * math.cos(i * math.pi / 8):.0f},{200 + (110 if i % 2 == 0 else 46) * math.sin(i * math.pi / 8):.0f}' for i in range(16))
R(f'<polygon points="{pts}" fill="#FFB02E" stroke="{INK}" stroke-width="11" stroke-linejoin="round"/><polygon points="{pts}" fill="#FFF6B8" transform="translate(200 200) scale(0.5) translate(-200 -200)"/>', 'flash')
R(f'<path d="M80,260 C30,240 40,170 100,170 C100,110 180,90 210,130 C250,80 340,110 320,180 C380,190 370,270 310,270 C290,320 200,320 180,290 C140,320 70,310 80,260Z" fill="#E8E4EE" {SO(10)}/>'
  '<path d="M130,230 q30,-30 60,0 M220,200 q30,-26 60,4" fill="none" stroke="#B8B2C4" stroke-width="8" stroke-linecap="round"/>', 'smoke')
# ---- birds (flushed by the shots)
R(f'<path d="M60,200 C110,130 170,140 200,200 C230,140 290,130 340,200 C290,170 240,180 200,230 C160,180 110,170 60,200Z" fill="#2B1F2D"/>', 'bird')
# ---- jungle foliage
def frond(name, col, dark, n=13, curve=40):
    s = ''
    for i in range(n):
        t = (i + 1) / (n + 1); x = 40 + t * 520; y = 200 + curve * math.sin(t * math.pi) * -1
        ln = 150 * math.sin(t * math.pi) + 30
        for sgn in (-1, 1):
            s += f'<path d="M{x:.0f},{y:.0f} Q{x + 30:.0f},{y + sgn * ln * 0.6:.0f} {x + 60:.0f},{y + sgn * ln:.0f} Q{x + 10:.0f},{y + sgn * ln * 0.5:.0f} {x:.0f},{y:.0f}Z" fill="{col}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
    s += f'<path d="M30,200 Q300,{200 - curve * 1.2:.0f} 580,200" stroke="{dark}" stroke-width="12" fill="none" stroke-linecap="round"/>'
    R(s, name, 620, 400)
frond('frond', '#4E9A44', '#2E5A26'); frond('frond2', '#6AB04A', '#3A6A2A', 11, 60)
def fern(name, col):
    s = ''
    for k in range(9):
        a = -math.pi / 2 + (k - 4) * 0.34; x1 = 300 + 260 * math.cos(a); y1 = 420 + 300 * math.sin(a)
        s += f'<path d="M300,420 Q{(300 + x1) / 2 + 30:.0f},{(420 + y1) / 2 - 40:.0f} {x1:.0f},{y1:.0f}" stroke="{col}" stroke-width="44" fill="none" stroke-linecap="round" stroke-dasharray="26 8"/>'
        s += f'<path d="M300,420 Q{(300 + x1) / 2 + 30:.0f},{(420 + y1) / 2 - 40:.0f} {x1:.0f},{y1:.0f}" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    R(s, name, 600, 440)
fern('fern', '#3E8A3E'); fern('fern2', '#5AA048')
def monstera(name, col):
    R(f'<path d="M200,380 C60,360 20,220 60,130 C100,50 200,30 260,60 C350,100 380,220 330,300 C300,350 250,380 200,380Z" fill="{col}" {SO(9)}/>'
      + ''.join(f'<path d="M{200 + 60 * math.cos(a):.0f},{230 + 60 * math.sin(a):.0f} L{200 + 170 * math.cos(a):.0f},{230 + 170 * math.sin(a):.0f}" stroke="#1E4A22" stroke-width="16" stroke-linecap="round"/>' for a in (-2.6, -2.0, -1.4, -0.6, 0.1, 0.8))
      + f'<path d="M200,380 C210,300 210,230 200,150" stroke="#9AD07A" stroke-width="8" fill="none"/>', name)
monstera('leafbig', '#3A8A40'); monstera('leafbig2', '#2E7A3A')
R(''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {SO(7)}/>' for x, y, r, c in
          ((120, 260, 90, '#2E6A34'), (220, 200, 110, '#3E8A40'), (320, 260, 90, '#2E7A3A'), (200, 300, 90, '#4E9A44'), (90, 320, 60, '#3E8A40'), (330, 320, 60, '#4E9A44')))
  + '<path d="M150,180 q30,-30 70,-20 M250,150 q30,-10 50,20" stroke="#8AC86A" stroke-width="10" fill="none" stroke-linecap="round"/>', 'bush')
R('<ellipse cx="200" cy="200" rx="170" ry="120" fill="#FFFFFF" opacity="0.7" filter="url(#b)"/>', 'mist')
# ---- campfire flames (two frames) and glow
for k, sh in enumerate((0, 1)):
    R(f'<path d="M200,380 C110,370 100,280 150,220 C150,260 170,270 180,250 C170,190 200,130 250,90 C240,150 290,190 290,250 C310,240 316,210 310,190 C350,250 330,370 200,380Z" fill="#FF7A1E" {SO(9)}/>'
      f'<path d="M200,370 C150,360 150,300 180,270 C190,300 200,300 210,280 C220,250 240,240 250,220 C260,270 280,300 260,340 C250,360 230,370 200,370Z" fill="#FFD84A"/>', f'flame{k}')
    if sh: pass
R('<ellipse cx="200" cy="200" rx="150" ry="150" fill="#FFB24A" opacity="0.8" filter="url(#b)"/>', 'glow')
R(f'<circle cx="200" cy="200" r="150" fill="#F4F0E0" {SO(10)}/><circle cx="150" cy="170" r="26" fill="#D8D2C0"/><circle cx="240" cy="250" r="34" fill="#D8D2C0"/>', 'moon')
R(''.join(f'<path d="M{x},{y} l6,-16 l6,16 l16,6 l-16,6 l-6,16 l-6,-16 l-16,-6Z" fill="#FFF6C8"/>' for x, y in ((80, 80), (300, 60), (200, 160), (60, 260), (330, 280), (180, 330))), 'stars')
R('<path d="M40,200 C120,150 280,150 360,200 C280,250 120,250 40,200Z" fill="#FFFFFF" opacity="0.9"/><path d="M80,200 C150,175 250,175 320,200" stroke="#BFE6F8" stroke-width="12" fill="none"/>', 'wake')
R(f'<path d="M200,40 C230,120 300,150 360,160 C300,180 230,210 200,300 C170,210 100,180 40,160 C100,150 170,120 200,40Z" fill="#FFF6B8" {SO(8)}/>', 'spark')

# ---- shop signs with kanji (vertical boards)
FJ = '/usr/share/fonts/truetype/fonts-japanese-gothic.ttf'
def sign(name, txt, bg, fg, w=220, vertical=True):
    h = 120 + 200 * len(txt) if vertical else 240; W_ = w if vertical else 140 + 210 * len(txt)
    im = Image.new('RGBA', (W_, h), bg); d = ImageDraw.Draw(im); f = ImageFont.truetype(FJ, 170)
    d.rectangle((6, 6, W_ - 7, h - 7), outline=(43, 31, 45), width=14)
    for i, ch in enumerate(txt):
        if vertical: d.text((W_ // 2, 110 + i * 200), ch, font=f, fill=fg, anchor='mt')
        else: d.text((90 + i * 210 + 90, h // 2), ch, font=f, fill=fg, anchor='mm')
    im.save(f'fx/{name}.png')
sign('sign_univ', '大学', '#F4EEE0', '#2B1F2D')
sign('sign_book', '本屋', '#2E4E8A', '#FFF4E0')
sign('sign_cafe', '喫茶', '#C8342C', '#FFF4E0')
sign('sign_ramen', '拉麺', '#F2C24A', '#2B1F2D')
sign('sign_news', '新聞', '#3A7A4A', '#FFF4E0')
sign('sign_univ_h', '法政大学', '#2B2A30', '#F2C24A', vertical=False)
# book spines for the shop shelves
im = Image.new('RGB', (1024, 512), '#5A3A22'); d = ImageDraw.Draw(im); rr = random.Random(4)
cols = ['#C8342C', '#2E58B8', '#E8B84A', '#3A8A4A', '#F4EEE0', '#8A3A8A', '#E07A3A', '#2A2A3A']
for row in range(4):
    x = 8; y0 = row * 128 + 10
    while x < 1010:
        w = rr.randint(18, 40); h = rr.randint(86, 112); c = rr.choice(cols)
        d.rectangle((x, y0 + 112 - h, x + w, y0 + 112), fill=c, outline='#2B1F2D', width=3); d.line((x + 4, y0 + 112 - h + 14, x + w - 4, y0 + 112 - h + 14), fill='#F2E8C8', width=3); x += w + 2
    d.rectangle((0, y0 + 112, 1024, y0 + 124), fill='#3A2414')
im.save('fx/books.png')
print('fx ok', len(os.listdir('fx')))
