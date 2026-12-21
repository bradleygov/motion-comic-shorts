#!/usr/bin/env python3
"""render_v2.py - graphic-novel Shorts renderer (v2 format).
Layered parallax (rembg masks), impact frames, police strobes, dust, grain,
stamped titles, kinetic upper-middle captions (ASS), procedural SFX bed.
spec.aspect "16:9" (optional) renders 1920x1080 for the weekly long-form video; default is 1080x1920.
Usage: python3 render_v2.py spec_v2.json img_dir mask_dir vo.mp3 starts.json out.mp4 [music.mp3]
music.mp3 (optional) = background bed from the catalogue's 'Background Music Prompt' (column I).
It is looped if short, levelled to about -27 LUFS, ducked under the voiceover, faded in/out.
spec.music_gain_db (optional) nudges the bed louder (+) or quieter (-).
"""
import json, sys, math, subprocess, os, random
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
from scipy.signal import butter, sosfilt

SPEC, IMG, MASK, VO, STARTS, OUT = sys.argv[1:7]
MUSIC = sys.argv[7] if len(sys.argv) > 7 and os.path.isfile(sys.argv[7]) else None
HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, 'fonts')
W, H, FPS, SR = 1080, 1920, 30, 48000
spec = json.load(open(SPEC)); shots = spec['shots']
if spec.get('aspect') == '16:9': W, H = 1920, 1080   # weekly long-form (landscape)
CAP_X, CAP_Y0 = W // 2, int(H * 0.40)
FS, FS_PW = (128, 210) if H > W else (104, 170)
starts = json.load(open(STARTS))            # vidIQ line startSeconds
vo_len = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', VO]))
TAIL = 0.7
TOTAL = vo_len + TAIL
ends = starts[1:] + [TOTAL]
rng = np.random.default_rng(7)

# ---------------- per-shot direction (from the spec: shots[].dir) ----------------
# dir = {motion:[zoom0,zoom1,dx0,dx1,dy0,dy1,rot0,rot1], ease:'inout'|'out', fg:parallax gain (1.6),
#        fx:[...], sfx:[...], split:{at,zoom,cx,cy}, crop_border:bool, cap_y:int,
#        title:{text,cx,cy,w,rot,color:[r,g,b],appear,font}}   (title cx/cy/w in 768x1376 source px)
M, TITLES, SFX, CAP_Y = {}, {}, {}, {}
for _s in shots:
    _d = dict(_s.get('dir', {})); _n = _s['n']
    M[_n] = dict(m=tuple(_d.get('motion', [1.0, 1.08, 0, 0, 0, 0, 0, 0])), fx=_d.get('fx', ['dust']))
    for _k in ('ease', 'fg', 'split', 'crop_border'):
        if _k in _d: M[_n][_k] = _d[_k]
    SFX[_n] = _d.get('sfx', [])
    if 'cap_y' in _d: CAP_Y[_n] = _d['cap_y']
    if _d.get('title'):
        _t = dict(_d['title']); _t['color'] = tuple(_t.get('color', [232, 226, 214]))
        _t.setdefault('font', 'BlackOpsOne-Regular.ttf'); _t.setdefault('appear', 0.2); _t.setdefault('rot', -3)
        TITLES[_n] = _t

# ---------------- assets ----------------
BASE_W = int(W * 1.30)
def load(n):
    im = Image.open(f'{IMG}/s{n:02d}.jpg').convert('RGB')
    if M[n].get('crop_border'):
        w0, h0 = im.size; im = im.crop((int(w0*.04), int(h0*.03), int(w0*.96), int(h0*.97)))
    t = TITLES.get(n)
    title_layer = None
    if t:
        title_layer = Image.new('RGBA', im.size, (0, 0, 0, 0))
        f = ImageFont.truetype(os.path.join(FONTS, t['font']), 100)
        bb = f.getbbox(t['text']); size = int(100 * t['w'] / (bb[2]-bb[0]))
        f = ImageFont.truetype(os.path.join(FONTS, t['font']), size)
        bb = f.getbbox(t['text'])
        txt = Image.new('RGBA', (bb[2]-bb[0]+40, bb[3]-bb[1]+40), (0, 0, 0, 0))
        ImageDraw.Draw(txt).text((20-bb[0], 20-bb[1]), t['text'], font=f, fill=t['color']+(235,))
        a = np.array(txt); noise = rng.random(a.shape[:2])  # distressed paint
        a[..., 3] = (a[..., 3] * np.clip((noise > 0.16) * 1.0 * (0.75 + 0.25*rng.random(a.shape[:2])), 0, 1)).astype(np.uint8)
        txt = Image.fromarray(a).rotate(t['rot'], expand=True, resample=Image.BICUBIC)
        title_layer.paste(txt, (int(t['cx']-txt.width/2), int(t['cy']-txt.height/2)), txt)
    s = BASE_W / im.width
    size = (BASE_W, int(im.height * s))
    rgb = np.array(im.resize(size, Image.LANCZOS)).astype(np.float32)
    m = Image.open(f'{MASK}/m{n:02d}.png').convert('L')
    if M[n].get('crop_border'):
        w0, h0 = m.size; m = m.crop((int(w0*.04), int(h0*.03), int(w0*.96), int(h0*.97)))
    m = np.array(m.resize(size, Image.BILINEAR)).astype(np.float32) / 255
    m = cv2.GaussianBlur(m, (0, 0), 3)
    # background plate: inpaint where the subject was so parallax doesn't double edges
    hole = (cv2.dilate((m > 0.4).astype(np.uint8), np.ones((25, 25), np.uint8)) * 255)
    small = cv2.resize(rgb.astype(np.uint8), None, fx=0.25, fy=0.25)
    hs = cv2.resize(hole, (small.shape[1], small.shape[0]), interpolation=cv2.INTER_NEAREST)
    bg = cv2.resize(cv2.inpaint(small, hs, 6, cv2.INPAINT_TELEA), (size[0], size[1]), interpolation=cv2.INTER_CUBIC).astype(np.float32)
    hb = cv2.GaussianBlur(hole.astype(np.float32)/255, (0, 0), 8)[..., None]
    bg = rgb*(1-hb) + bg*hb
    tl = None
    if title_layer is not None:
        tl = np.array(title_layer.resize(size, Image.LANCZOS)).astype(np.float32)
    return rgb, bg, m, tl

def ease(x, kind='inout'):
    x = min(max(x, 0), 1)
    if kind == 'out': return 1 - (1-x)**3
    return x*x*(3-2*x)

def affine(src_w, src_h, zoom, dx, dy, rot, cx=0.5, cy=0.5):
    base = max(W/src_w, H/src_h) * zoom
    Mx = cv2.getRotationMatrix2D((src_w*cx, src_h*cy), rot, base)
    Mx[0, 2] += W/2 - src_w*cx + dx
    Mx[1, 2] += H/2 - src_h*cy + dy
    return Mx

# dust particles (shared field, re-seeded per shot)
def dust_layer(frame_idx, n, density=70, soft=False):
    r = np.random.default_rng(n)
    pts = r.random((density, 2)) * [W, H]; vel = (r.random((density, 2)) - [0.5, 0.8]) * [30, 40]
    rad = r.integers(2, 6, density); alpha = r.random(density) * (0.35 if soft else 0.6)
    lay = np.zeros((H, W), np.float32)
    p = (pts + vel * frame_idx / FPS * 2.2) % [W, H]
    for (x, y), rr, a in zip(p, rad, alpha):
        cv2.circle(lay, (int(x), int(y)), int(rr), float(a), -1, cv2.LINE_AA)
    return cv2.GaussianBlur(lay, (0, 0), 1.6)[..., None]

VIG = None
def vignette():
    global VIG
    if VIG is None:
        yy, xx = np.mgrid[0:H, 0:W]
        d = np.sqrt(((xx-W/2)/(W*0.75))**2 + ((yy-H/2)/(H*0.7))**2)
        VIG = np.clip(1.15 - d**2 * 0.55, 0.55, 1)[..., None].astype(np.float32)
    return VIG

# ---------------- build cut list (long shots split into two angles) ----------------
cuts = []
for i, s in enumerate(shots):
    n = s['n']; t0, t1 = starts[i], ends[i]
    sp = M[n].get('split')
    if sp and (t1 - t0) > 3.0:
        tm = t0 + (t1-t0)*sp['at']
        cuts += [dict(n=n, t0=t0, t1=tm, part=0), dict(n=n, t0=tm, t1=t1, part=1)]
    else:
        cuts.append(dict(n=n, t0=t0, t1=t1, part=0))
print('cuts', len(cuts), 'avg', round(TOTAL/len(cuts), 2), 's')

# ---------------- video ----------------
tmp_video = OUT + '.video.mp4'
ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                       '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', tmp_video], stdin=subprocess.PIPE)
cache = {}
impact_times = []  # for SFX sync
frame = 0
nframes = int(round(TOTAL * FPS))
for c in cuts:
    n = c['n']; d = M[n]
    if n not in cache:
        cache.clear(); cache[n] = load(n)
    rgb, bg, mask, tl = cache[n]
    sh, sw = rgb.shape[:2]
    f0, f1 = int(round(c['t0']*FPS)), int(round(c['t1']*FPS))
    if c is cuts[-1]: f1 = nframes
    L = max(f1 - f0, 1)
    z0, z1, dx0, dx1, dy0, dy1, r0, r1 = d['m']
    cx, cy = 0.5, 0.5
    if c['part'] == 1:
        sp = d['split']; z0, z1 = sp['zoom'], sp['zoom']*1.05; cx, cy = sp['cx'], sp['cy']; dx0 = dx1 = 0; dy0 = dy1 = 0; r0 = r1 = 0
    fg_gain = d.get('fg', 1.6)
    fx = d['fx']
    imp = []
    if 'impact0' in fx: imp = [0]
    if 'impact_mid' in fx: imp = [int(L*0.35)]
    if 'shots2' in fx: imp = [2, 2+8]
    for k in imp: impact_times.append(c['t0'] + k/FPS)
    for k in range(L):
        u = k / L
        e = ease(u, d.get('ease', 'inout'))
        zoom = z0 + (z1-z0)*e; dx = dx0 + (dx1-dx0)*e; dy = dy0 + (dy1-dy0)*e; rot = r0 + (r1-r0)*e
        # shakes
        shx = shy = 0.0
        for ik in imp:
            if 0 <= k-ik < 12:
                a = 22 * (1 - (k-ik)/12); shx += rng.normal()*a; shy += rng.normal()*a
        if 'shake_light' in fx and k < 8: shx += rng.normal()*7; shy += rng.normal()*7
        if 'roar' in fx: a = 6 + 8*math.sin(math.pi*u); shx += rng.normal()*a; shy += rng.normal()*a
        if 'beat' in fx and (k % 15) < 3 and k < 30: zoom *= 1.015
        if 'breathe' in fx: zoom *= 1 + 0.012*math.sin(2*math.pi*k/50)
        Mb = affine(sw, sh, zoom, dx+shx, dy+shy, rot, cx, cy)
        Mf = affine(sw, sh, 1 + (zoom-1)*fg_gain + 0.02, dx*fg_gain+shx, dy*fg_gain+shy, rot, cx, cy)
        B = cv2.warpAffine(bg, Mb, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        Fm = cv2.warpAffine(mask, Mf, (W, H), flags=cv2.INTER_LINEAR)[..., None]
        Fr = cv2.warpAffine(rgb, Mf, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        img = B*(1-Fm) + Fr*Fm
        if tl is not None and c['part'] == 0:
            t = TITLES[n]
            if u*(c['t1']-c['t0']) >= t['appear'] and not (k % 9 == 0 and u < 0.35):
                T = cv2.warpAffine(tl, Mb, (W, H), flags=cv2.INTER_LINEAR)
                a = T[..., 3:4]/255
                img = img*(1-a) + T[..., :3]*a
        if 'blur_in' in fx and k < 6:
            kk = 31 - k*5
            img = cv2.blur(img, (max(kk, 1), 1))
        if 'speed' in fx:
            img = img*0.85 + cv2.blur(img, (25, 1))*0.15
        if 'dust' in fx: img = img + dust_layer(k, n) * np.array([255, 210, 150], np.float32)
        if 'dust_soft' in fx: img = img + dust_layer(k, n, 40, True) * np.array([255, 210, 150], np.float32)
        if 'haze' in fx: img = img*0.92 + 255*0.08*np.array([0.95, 0.75, 0.45], np.float32)*(0.6+0.4*math.sin(k/9))
        if 'flicker' in fx and (k % 23) in (0, 1): img *= 0.7
        if 'debris' in fx and k < 14: img = img + dust_layer(k*3, n+99, 140) * 200
        if 'strobe' in fx or 'strobe_face' in fx:
            phase = (k // 8) % 2
            col = np.array([255, 40, 50], np.float32) if phase == 0 else np.array([40, 90, 255], np.float32)
            gx = np.linspace(1, 0, W, dtype=np.float32)[None, :, None] if phase == 0 else np.linspace(0, 1, W, dtype=np.float32)[None, :, None]
            strength = 0.28 if 'strobe_face' in fx else 0.2
            img = img*(1-strength*gx) + col*strength*gx
        if 'redflash' in fx and any(0 <= k-ik < 3 for ik in imp):
            img = img*0.5 + np.array([200, 16, 46], np.float32)*0.5
        if 'desat' in fx and u < 0.6:
            g = img.mean(axis=2, keepdims=True); red = np.clip((img[..., :1]-img[..., 1:2])/80, 0, 1)
            img = img*red + g*(1-red)
        if 'warm' in fx: img = img*(1 + np.array([0.10, 0.03, -0.08], np.float32)*u)
        if 'bars_in' in fx and u < 0.3:
            off = int((1-u/0.3) * W*0.6)
            for bx in range(0, W, 140):
                x = bx + off
                if 0 <= x < W: img[:, x:x+28] = img[:, x:x+28]*0.15
        if 'flare' in fx:
            yy = int(H*0.25); img[max(yy-3, 0):yy+3] = img[max(yy-3, 0):yy+3]*0.6 + 255*0.4*np.array([1, .8, .5])
        # impact frames: inversion then white flash
        for ik in imp:
            if k == ik: img = 255 - img
            elif k == ik+1: img = img*0.3 + 255*0.7
        # graphic-novel finish: vignette + grain
        img = img * vignette()
        if k % 2 == 0: GR = rng.normal(0, 4.5, (H//4, W//4, 1)).repeat(4, 0).repeat(4, 1).astype(np.float32)
        img = img + GR
        if 'fade_out' in fx and (L-k) < 9: img *= (L-k)/9
        ff.stdin.write(np.clip(img, 0, 255).astype(np.uint8).tobytes())
        frame += 1
    print(f"cut {n}{'b' if c['part'] else ''} {L}f", flush=True)
ff.stdin.close(); ff.wait()

# ---------------- captions (ASS) ----------------
def ts(t):
    h = int(t//3600); m = int(t % 3600//60); s = t % 60
    return f'{h}:{m:02d}:{s:05.2f}'
AMBER = '&H003AA2F2&'
ass = ['[Script Info]', 'ScriptType: v4.00+', f'PlayResX: {W}', f'PlayResY: {H}', 'WrapStyle: 0', '',
       '[V4+ Styles]',
       'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding',
       f'Style: Burst,Anton,{FS},&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,1,0,1,9,0,5,50,50,0,1',
       '', '[Events]', 'Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
for i, s in enumerate(shots):
    n = s['n']; t0 = starts[i]; t1 = ends[i] if i < len(shots)-1 else vo_len
    bursts = s['bursts']; words = [max(len(b.replace('**', '').split()), 1) for b in bursts]
    tot = sum(words); y = CAP_Y.get(n, CAP_Y0); t = t0 + 0.04
    for b, wct in zip(bursts, words):
        dur = (t1 - t0 - 0.08) * wct / tot
        parts = b.split('**'); txt = ''
        for j, p in enumerate(parts):
            p = p.upper()
            if not p: continue
            if j % 2 == 1:  # power word: oversized distressed comic lettering + shake/pop
                txt += ('{\\fnBangers\\fs' + str(FS_PW) + '\\c' + AMBER + '\\bord11\\fscx150\\fscy150\\t(0,110,\\fscx100\\fscy100)'
                        '\\t(110,150,\\frz-4)\\t(150,190,\\frz4)\\t(190,230,\\frz-2)\\t(230,270,\\frz0)}' + p + '{\\r}')
            else:
                txt += p
        ass.append(f'Dialogue: 0,{ts(t)},{ts(t+dur)},Burst,,0,0,0,,{{\\pos({CAP_X},{y})\\fad(30,0)\\fscx112\\fscy112\\t(0,90,\\fscx100\\fscy100)}}{txt.strip()}')
        t += dur
open(OUT + '.ass', 'w').write('\n'.join(ass))

# ---------------- SFX ----------------
def env(n, a=0.005, r=0.3):
    t = np.arange(n)/SR; return np.minimum(t/a, 1) * np.exp(-t/r)
def noise(sec): return rng.standard_normal(int(sec*SR)).astype(np.float32)
def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], 'bandpass', fs=SR, output='sos'), x)
def lp(x, f): return sosfilt(butter(2, f, 'lowpass', fs=SR, output='sos'), x)
def hp(x, f): return sosfilt(butter(2, f, 'highpass', fs=SR, output='sos'), x)
def sine(f, sec, phase=0):
    t = np.arange(int(sec*SR))/SR
    f = np.broadcast_to(f, t.shape) if np.ndim(f) else np.full(t.shape, f)
    return np.sin(2*np.pi*np.cumsum(f)/SR + phase)
def thump(f=60, sec=0.5, r=0.18): return sine(np.linspace(f*1.8, f, int(sec*SR)), sec) * env(int(sec*SR), 0.002, r)
def hit(sec=0.4, r=0.08): x = noise(sec); return (lp(x, 3000)*env(len(x), 0.001, r))*0.8 + thump(55, sec, 0.15)
def gun(): x = noise(0.6); return hp(x, 300)*env(len(x), 0.0005, 0.06)*1.4 + thump(70, 0.6, 0.1)
def mix_at(buf, x, t, g):
    i = int(t*SR); x = np.asarray(x, np.float32)*g; j = min(len(buf), i+len(x))
    if i < len(buf): buf[i:j] += x[:j-i]
def gen(name, dur):
    if name == 'drone': x = (sine(55, dur)*0.5 + sine(82.4, dur)*0.25) * np.linspace(0, 1, int(dur*SR)); return [(0, x, 0.35)]
    if name == 'heartbeat': return [(0.0, thump(48, 0.4), 0.9), (0.28, thump(44, 0.4), 0.7)]
    if name == 'heartbeat_muffled': return [(0.05, lp(thump(45, 0.5), 300), 0.9), (0.4, lp(thump(42, 0.5), 300), 0.7), (1.0, lp(thump(45, 0.5), 300), 0.6)]
    if name == 'rumble': x = lp(noise(min(dur, 2.5)), 120); return [(0, x*env(len(x), 0.3, 1.2), 1.6)]
    if name == 'siren': f = 850 + 200*np.sin(2*np.pi*np.arange(int(dur*SR))/SR*2.2) - np.linspace(0, 180, int(dur*SR)); x = sine(f, dur)*np.linspace(0.9, 0.2, int(dur*SR)); return [(0, x, 0.10)]
    if name in ('steps', 'boots'): return [(0.1+k*0.27, lp(noise(0.15), 900)*env(int(.15*SR), .002, .03), 0.9) for k in range(int(dur/0.27))]
    if name == 'radio': x = bp(noise(1.2), 1500, 3500)*(rng.random(int(1.2*SR)) > 0.7); return [(0.05, x*env(len(x), 0.01, 0.6), 0.35)]
    if name == 'rattle': return [(k*0.045, bp(noise(0.12), 2000, 7000)*env(int(.12*SR), .001, .05), 0.7*(1-k/12)) for k in range(12)]
    if name == 'creak': f = 180 + 60*np.sin(np.linspace(0, 9, int(1.2*SR))); x = sine(f, 1.2)*(0.5+0.5*np.sign(np.sin(np.linspace(0, 140, int(1.2*SR))))); return [(0, bp(x, 150, 1500)*env(len(x), 0.1, 0.6), 0.25)]
    if name == 'crunch': return [(k*0.18, bp(noise(0.1), 800, 5000)*env(int(.1*SR), .001, .03), 0.5) for k in range(5)]
    if name == 'exhale': x = bp(noise(1.0), 300, 1500); return [(0.5, x*np.hanning(len(x)), 0.4)]
    if name == 'hoot': f = np.linspace(380, 300, int(0.5*SR)); return [(0.2, sine(f, 0.5)*np.hanning(int(0.5*SR)), 0.15)]
    if name == 'chestbeat': return [(0.0, hit(0.35, 0.05), 0.8), (0.22, hit(0.35, 0.05), 0.8)]
    if name == 'whoosh': x = noise(0.4); return [(0, bp(x, 400, 3000)*np.hanning(len(x)), 0.6)]
    if name in ('thud', 'slam'): return [(0.0, hit(0.6, 0.12), 1.1)]
    if name == 'gunshots': ring = sine(3900, 1.4)*env(int(1.4*SR), 0.01, 0.6); return [(2/FPS, gun(), 1.0), (10/FPS, gun(), 1.0), (0.4, ring, 0.04)]
    if name == 'gunshot_far': return [(1.2, lp(gun(), 1800), 0.6)]
    if name in ('roar', 'growl'):
        sec = min(dur, 2.2) if name == 'roar' else 1.6; t = np.arange(int(sec*SR))/SR
        x = bp(noise(sec), 120, 900) * (0.6 + 0.4*np.sin(2*np.pi*28*t)) + sine(70, sec)*0.4
        return [(0.05, x*np.hanning(len(x)), 1.0 if name == 'roar' else 0.6)]
    if name == 'scuffle': return [(rng.random()*1.6, bp(noise(0.15), 300, 3000)*env(int(.15*SR), .002, .05), 0.7) for _ in range(7)] + [(0.8, bp(noise(0.3), 3000, 9000)*env(int(.3*SR), .001, .08), 0.5)]
    if name == 'thwip': x = noise(0.25); f = hp(x, 2500)*np.hanning(len(x)); return [(0.1, f, 0.7)]
    if name == 'wheels': x = lp(noise(dur), 400)*(0.7 + 0.3*np.sin(np.linspace(0, 60, int(dur*SR)))); return [(0, x, 0.5)]
    if name == 'beeps': return [(k*0.75, sine(1000, 0.12)*env(int(.12*SR), .002, .1), 0.18) for k in range(int(dur/0.75)+1)]
    if name == 'beep_steady': return [(k*0.6, sine(1000, 0.1)*env(int(.1*SR), .002, .08), 0.14) for k in range(int(dur/0.6)+1)]
    if name == 'piano': x = sum(sine(220*h, 2.5)*(0.5**h) for h in range(1, 5))*env(int(2.5*SR), .005, .9); return [(0.25, x, 0.35)]
    if name == 'shutter': return [(0.0, hp(noise(0.05), 3000)*env(int(.05*SR), .0005, .01), 0.8)]
    if name == 'cellslam': ring = sum(sine(f, 1.2) for f in (310, 523, 811))*env(int(1.2*SR), .001, .35); return [(0.15, hit(0.6, 0.1), 1.1), (0.15, ring, 0.12)]
    if name == 'wind': x = lp(noise(dur), 600)*(0.6 + 0.4*np.sin(np.linspace(0, 4, int(dur*SR)))); return [(0, x*np.hanning(len(x)), 0.35)]
    if name == 'bell': x = sum(sine(f, 3.0)*a for f, a in ((110, 1), (276, .5), (440, .3), (623, .2)))*env(int(3*SR), .002, 1.2); return [(0.05, x, 0.5)]
    return []
sfx = np.zeros(int((TOTAL+3)*SR), np.float32)
for i, s in enumerate(shots):
    dur = ends[i]-starts[i]
    for name in SFX.get(s['n'], []):
        for off, x, g in gen(name, dur): mix_at(sfx, x, starts[i]+off, g)
for t in impact_times: mix_at(sfx, hit(0.5, 0.06), t, 0.6)  # extra punch on impact frames
bed = (lp(noise(TOTAL+3), 90)*0.5 + sine(41.2, TOTAL+3)*0.25).astype(np.float32)  # low tension bed
sfx += bed * (0.04 if MUSIC else 0.12)  # music replaces most of the drone
sfx = sfx[:int(TOTAL*SR)]
sfx = sfx / (np.abs(sfx).max() + 1e-6) * 0.5
import wave
with wave.open(OUT + '.sfx.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((sfx*32767).astype(np.int16).tobytes())

# ---------------- mux ----------------
def music_chain(total, gain_db=0.0):
    """Background-music bed: level, duck under VO (sidechain), fade."""
    fo = max(0.0, total - 2.5)
    return (f"[3:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{total:.3f},asetpts=PTS-STARTPTS,"
            f"loudnorm=I=-27:TP=-8:LRA=7,volume={gain_db:+.1f}dB,"
            f"afade=t=in:d=0.8,afade=t=out:st={fo:.3f}:d=2.5[m0];"
            f"[m0][vosc]sidechaincompress=threshold=0.025:ratio=6:attack=15:release=450:knee=4[mus];")
spec_gain = 0.0
try: spec_gain = float(json.load(open(SPEC)).get('music_gain_db', 0))
except Exception: pass
inputs = ['-i', tmp_video, '-i', VO, '-i', OUT + '.sfx.wav']
if MUSIC:
    inputs += ['-stream_loop', '-1', '-i', MUSIC]
    fc = (f"[0:v]ass={OUT}.ass:fontsdir={FONTS}[v];[1:a]apad,atrim=0:{TOTAL:.3f},asplit=2[vo][vosc];[2:a]volume=0.55[fx];"
          + music_chain(TOTAL, spec_gain) +
          "[vo][fx][mus]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
else:
    fc = f"[0:v]ass={OUT}.ass:fontsdir={FONTS}[v];[1:a]apad,atrim=0:{TOTAL:.3f}[vo];[2:a]volume=0.55[fx];[vo][fx]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]"
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *inputs, '-filter_complex', fc,
    '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-maxrate', '12M', '-bufsize', '24M', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
    '-movflags', '+faststart', '-t', f'{TOTAL:.3f}', OUT], check=True)
print('done', OUT, '(music: ' + (os.path.basename(MUSIC) if MUSIC else 'none') + ')')

