"""Finish the Onoda Short: join chunks (one take), bloom/grade/vignette, Turkish 1-2 word captions, ElevenLabs SFX placed on story frames,
music ducked under the narration, loudness to about -14 LUFS.   python3 post_onoda.py <render_dir> <out.mp4>"""
import sys, subprocess, glob, os, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); AUD = os.path.join(HERE, 'audio')
sys.path.insert(0, AUD); from words import W as WORDS
R, OUT = sys.argv[1], sys.argv[2]
W_, H_, FPS = 1080, 1920, 30; TOTAL = 2460; DUR = TOTAL / FPS
TMP = os.path.join(HERE, 'build', 'post'); os.makedirs(TMP, exist_ok=True)
chunks = sorted(glob.glob(f'{R}/ch*_f1_*.mp4')); print(chunks)
def frames():
    for c in chunks:
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', c, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
        while True:
            b = p.stdout.read(W_ * H_ * 3)
            if len(b) < W_ * H_ * 3: break
            yield np.frombuffer(b, np.uint8).reshape(H_, W_, 3)
        p.wait()
# ---------------- captions: 1-2 words per card, timed to the narration
def clean(w): return w.replace('"', '').replace('“', '').replace('”', '')
chunks_w, cur = [], []
for w, a, b in WORDS:
    w = clean(w)
    if cur and (len(cur) == 2 or len(' '.join(x[0] for x in cur)) + len(w) > 13 or cur[-1][0][-1] in '.,!?;:'):
        chunks_w.append(cur); cur = []
    cur.append((w, a, b))
chunks_w.append(cur)
CAPS = [(' '.join(x[0] for x in c), c[0][1], c[-1][2]) for c in chunks_w]
CAPS = [(t.rstrip(',;:.'), a, min(CAPS[i + 1][1], e + 0.6) if i + 1 < len(CAPS) else e + 0.8) for i, (t, a, e) in enumerate(CAPS)]
F = '/usr/share/fonts/truetype/montserrat/Montserrat-ExtraBold.ttf'
cache = {}
def cap_img(txt):
    if txt not in cache:
        size = 82
        while True:
            font = ImageFont.truetype(F, size)
            if font.getbbox(txt)[2] < W_ - 120 or size < 50: break
            size -= 4
        im = Image.new('RGBA', (W_, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.text((W_ // 2 + 4, 104), txt, font=font, fill=(20, 12, 24, 150), anchor='mm', stroke_width=10, stroke_fill=(20, 12, 24, 150))
        im = Image.fromarray(cv2.GaussianBlur(np.asarray(im), (9, 9), 0)); d = ImageDraw.Draw(im)
        hi = any(k in txt.lower() for k in ('1974', 'onoda', 'suzuki', 'silahsız', 'cesareti', 'kocaayak', 'pandayı', 'askerini', 'otuz', 'dört gün', 'yirmi', '24'))
        d.text((W_ // 2, 100), txt, font=font, fill='#FFD54A' if hi else 'white', anchor='mm', stroke_width=9, stroke_fill='#1E1424')
        a = np.asarray(im).astype(np.float32); cache[txt] = (a[..., :3], a[..., 3:] / 255)
    return cache[txt]
def caption(fr, t):
    for txt, a, b in CAPS:
        if a <= t < b:
            lf = (t - a) * FPS; sc = 1.0 + 0.18 * max(0, 1 - lf / 4) ** 2
            rgb, al = cap_img(txt)
            if sc != 1.0:
                Mx = np.array([[sc, 0, (1 - sc) * W_ / 2], [0, sc, (1 - sc) * 100]], np.float32)
                rgb = cv2.warpAffine(rgb, Mx, (W_, 200)); al = cv2.warpAffine(al, Mx, (W_, 200))[..., None]
            y0 = int(H_ * 0.70) - 100; fr[y0:y0 + 200] = fr[y0:y0 + 200] * (1 - al) + rgb * al
            break
    return fr
yy, xx = np.mgrid[0:H_, 0:W_]; VIG = (1 - 0.2 * (((xx - W_ / 2) / (W_ / 2)) ** 2 * 0.6 + ((yy - H_ / 2) / (H_ / 2)) ** 2 * 0.5)).astype(np.float32)[..., None]
x = np.linspace(0, 1, 256); x2 = x ** 0.95; LUT = np.clip(255 * (x2 + 0.05 * (x2 - 0.5) * (1 - abs(2 * x2 - 1)) * 2), 0, 255)
def grade(fr):
    small = cv2.resize(fr, (W_ // 4, H_ // 4)); hi = np.clip(small - 185, 0, 255) * 1.3
    bloom = cv2.resize(cv2.GaussianBlur(hi, (0, 0), 9) + cv2.GaussianBlur(hi, (0, 0), 24), (W_, H_))
    fr = (fr + bloom * 0.35 - 128) * 1.06 + 128
    fr = np.interp(np.clip(fr, 0, 255), np.arange(256), LUT)
    g = fr.mean(axis=2, keepdims=True); fr = g + (fr - g) * 1.12
    return np.clip(fr * VIG, 0, 255)
SILENT = os.path.join(TMP, 'silent.mp4')
if '--audio-only' not in sys.argv:
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W_}x{H_}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', SILENT], stdin=subprocess.PIPE)
    n = 0; last = None
    for fr in frames():
        if n >= TOTAL: break
        out = caption(grade(fr.astype(np.float32)), n / FPS); last = out
        enc.stdin.write(np.clip(out, 0, 255).astype(np.uint8).tobytes()); n += 1
    while n < TOTAL:                                   # safety: hold the last frame
        enc.stdin.write(np.clip(caption(last.copy(), n / FPS), 0, 255).astype(np.uint8).tobytes()); n += 1
    enc.stdin.close(); assert enc.wait() == 0; print('video frames', n)

# ================================================================ SFX bus (ElevenLabs sound effects placed on story frames)
SR = 44100; N = int(DUR * SR) + SR
def load(name):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(AUD, 'sfx', name + '.mp3'), '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    return np.frombuffer(p, np.float32).reshape(-1, 2).copy()
LIB = {}
def S(name):
    if name not in LIB: LIB[name] = load(name)
    return LIB[name]
bus = np.zeros((N, 2), np.float32)
def put(f, name, g=1.0, fade_in=0.0, fade_out=0.0, length=None):
    x = S(name).copy()
    if length: x = x[:int(length * SR)]
    if fade_in: k = min(len(x), int(fade_in * SR)); x[:k] *= np.linspace(0, 1, k)[:, None]
    if fade_out: k = min(len(x), int(fade_out * SR)); x[-k:] *= np.linspace(1, 0, k)[:, None]
    i = int(f / FPS * SR); n_ = min(len(x), N - i)
    if n_ > 0: bus[i:i + n_] += x[:n_] * g
def bed(f0, f1, name, g):
    """loop an ambience between two story frames with soft edges"""
    x = S(name); L_ = int((f1 - f0) / FPS * SR); reps = int(np.ceil(L_ / len(x))) + 1
    y = np.concatenate([x] * reps)[:L_].copy(); k = min(L_ // 3, int(0.8 * SR))
    y[:k] *= np.linspace(0, 1, k)[:, None]; y[-k:] *= np.linspace(1, 0, k)[:, None]
    i = int(f0 / FPS * SR); bus[i:i + L_] += y[:N - i] * g
bed(0, 520, 'tokyo', 0.45); bed(590, 1440, 'jungle', 0.4); bed(1432, 2010, 'night', 0.45); bed(2040, 2130, 'tokyo', 0.35); bed(2150, TOTAL, 'jungle', 0.35)
bed(490, 640, 'wind', 0.5); bed(1998, 2060, 'wind', 0.45); bed(2120, 2168, 'wind', 0.45)
for f in (155, 255, 466, 600, 640, 774, 844, 938, 1012, 1086, 1202, 1425, 1513, 1539, 1566, 1667, 1782, 2046, 2150, 2264, 2332, 2384):
    put(f - 3, 'whoosh', 0.35)
put(150, 'binthud', 0.7)
for f in (303, 400, 451, 2102, 2400): put(f, 'pop', 0.6)
put(404, 'gasp', 0.55)
put(916, 'megaphone', 0.45)
put(928, 'propflyby', 0.8); put(958, 'leaflets', 0.6)
put(1053, 'crumple', 0.8)
put(1090, 'cock', 0.8); put(1476, 'cock', 0.8)
put(1165, 'shot', 1.0); put(1172, 'shot', 0.9); put(1168, 'birds', 0.6)
put(1206, 'footsteps', 0.4); put(1376, 'footsteps', 0.35, length=1.6, fade_out=0.4)
put(1433, 'timelapse', 0.6)
put(1644, 'bow', 0.6)
put(2004, 'jetpass', 0.6); put(2128, 'jetpass', 0.6)
put(2251, 'bow', 0.5); put(2418, 'chime', 0.7)
pk = np.abs(bus).max() + 1e-9; bus *= 0.9 / pk
import wave
SFXW = os.path.join(TMP, 'sfx.wav')
with wave.open(SFXW, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((bus[:int(DUR * SR)] * 32767).astype(np.int16).tobytes())
# ---------------- mix: voice up front, music ducked under the voice, SFX underneath, loudness ~ -14 LUFS
fc = (f'[1:a]aresample=44100,aformat=channel_layouts=stereo,volume=2.5dB,apad=whole_dur={DUR}[v];'
      f'[v]asplit=2[v1][vk];'
      f'[2:a]aresample=44100,aformat=channel_layouts=stereo,volume=-9dB,afade=t=out:st={DUR - 1.5:.2f}:d=1.5,apad=whole_dur={DUR}[m0];'
      f'[m0][vk]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=400[m];'
      f'[3:a]aresample=44100,volume=-8dB[s];'
      f'[v1][m][s]amix=inputs=3:duration=first:normalize=0,loudnorm=I=-14:TP=-1.2:LRA=11[a]')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', SILENT, '-i', os.path.join(AUD, 'voice_doga.mp3'), '-i', os.path.join(AUD, 'music.mp3'), '-i', SFXW,
                '-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', f'{DUR:.3f}', '-movflags', '+faststart', OUT], check=True)
print('done', OUT, len(CAPS), 'caption cards')
