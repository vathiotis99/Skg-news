import subprocess, math, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
F_BLACK = "/usr/share/fonts/truetype/google-fonts/ofl/firasans/FiraSans-Black.ttf"
F_BOLD = "/usr/share/fonts/truetype/google-fonts/ofl/firasans/FiraSans-Bold.ttf"
# Χρήση: python3 tools/make_video.py video/<slug>.mp4 img/<slug>-video-poster.jpg config.json
# Πρωτότυπο κάθετο βίντεο 1080x1920 με υπότιτλους SKG News (χωρίς υλικό τρίτων).
OUT = sys.argv[1]
POSTER = sys.argv[2]

import json
CFG = json.load(open(sys.argv[3]))  # {"label": "ΔΙΕΘΝΗ · ΗΠΑ", "slides": [[["γραμμή 1","γραμμή 2"], "λέξη-έμφαση", 3.5], ...]}
SLIDES = [tuple(x) for x in CFG["slides"]]
TOTAL = sum(s[2] for s in SLIDES) + 2.5  # + end card

fbig = ImageFont.truetype(F_BLACK, 84)
fsmall = ImageFont.truetype(F_BOLD, 40)
fbrand = ImageFont.truetype(F_BLACK, 58)

def background(t):
    # dark gradient + pulsing police glows (drawn small, blurred, upscaled)
    sw, sh = 108, 192
    im = Image.new("RGB", (sw, sh), (8, 10, 22))
    d = ImageDraw.Draw(im)
    for y in range(sh):
        v = int(8 + 18 * (y / sh))
        d.line([(0, y), (sw, y)], fill=(v // 2, v // 2, v + 6))
    phase = (math.sin(t * 2 * math.pi * 1.4) + 1) / 2
    r = int(170 * phase) + 30
    b = int(170 * (1 - phase)) + 30
    glow = Image.new("RGB", (sw, sh), (0, 0, 0))
    g = ImageDraw.Draw(glow)
    g.ellipse([-30, -20, 50, 60], fill=(r, 0, 10))
    g.ellipse([58, -20, 138, 60], fill=(0, 20, b))
    g.ellipse([-20, 150, 40, 210], fill=(b // 3, 0, 0))
    g.ellipse([70, 150, 130, 210], fill=(0, 0, r // 3))
    glow = glow.filter(ImageFilter.GaussianBlur(14))
    im = Image.fromarray(__import__("numpy").clip(
        __import__("numpy").asarray(im, dtype="int16") + __import__("numpy").asarray(glow, dtype="int16"), 0, 255).astype("uint8"))
    return im.resize((W, H), Image.BILINEAR)

def header(d):
    d.rounded_rectangle([60, 90, 360, 170], 18, fill=(200, 16, 46))
    d.text((210, 130), "SKG News", font=fbrand, fill="white", anchor="mm")
    d.text((390, 130), CFG.get("label", ""), font=fsmall, fill=(230, 230, 240), anchor="lm")

def caption(im, lines, hl, k):
    # k: 0..1 appear progress (ease)
    d = ImageDraw.Draw(im)
    lh = 112
    y0 = H // 2 - (len(lines) * lh) // 2 + int((1 - k) * 60)
    alpha = int(255 * k)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    maxw = max(ld.textlength(l, font=fbig) for l in lines)
    font = fbig if maxw <= W - 140 else ImageFont.truetype(F_BLACK, int(84 * (W - 140) / maxw))
    for i, line in enumerate(lines):
        words = line.split(" ")
        widths = [ld.textlength(w, font=font) for w in words]
        sp = ld.textlength(" ", font=font)
        total = sum(widths) + sp * (len(words) - 1)
        x = (W - total) / 2
        y = y0 + i * lh
        for w, wd in zip(words, widths):
            if hl and hl in w:
                ld.rounded_rectangle([x - 14, y - 6, x + wd + 14, y + 108], 16, fill=(220, 20, 40, alpha))
            ld.text((x, y), w, font=font, fill=(255, 255, 255, alpha),
                    stroke_width=5, stroke_fill=(0, 0, 0, int(alpha * 0.85)))
            x += wd + sp
    im.paste(layer, (0, 0), layer)

def endcard(im, k):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    a = int(255 * k)
    ld.rounded_rectangle([190, 820, 890, 1000], 30, fill=(200, 16, 46, a))
    ld.text((W // 2, 910), "SKG News", font=ImageFont.truetype(F_BLACK, 120), fill=(255, 255, 255, a), anchor="mm")
    ld.text((W // 2, 1080), "Ειδήσεις από τη Θεσσαλονίκη και τον κόσμο", font=fsmall, fill=(235, 235, 245, a), anchor="mm")
    im.paste(layer, (0, 0), layer)

def progress(d, t):
    d.rectangle([0, H - 14, int(W * t / TOTAL), H], fill=(220, 20, 40))

cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
       "-i", "-", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest",
       "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k",
       "-movflags", "+faststart", OUT]
p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
n = int(TOTAL * FPS)
bounds = []
acc = 0
for s in SLIDES:
    bounds.append((acc, acc + s[2], s)); acc += s[2]
for f in range(n):
    t = f / FPS
    im = background(t)
    d = ImageDraw.Draw(im)
    header(d)
    for a0, a1, (lines, hl, dur) in bounds:
        if a0 <= t < a1:
            lt = t - a0
            k = min(1, lt / 0.35); k = 1 - (1 - k) ** 3
            out = max(0, (lt - (dur - 0.25)) / 0.25)
            caption(im, lines, hl, k * (1 - out))
            if f == int((bounds[0][0] + 1.2) * FPS):
                pass
    if t >= acc:
        endcard(im, min(1, (t - acc) / 0.5))
    progress(d, t)
    if f == int(1.5 * FPS):
        im.save(POSTER, quality=88)
    p.stdin.write(im.tobytes())
p.stdin.close(); p.wait()
print("ok", TOTAL)
