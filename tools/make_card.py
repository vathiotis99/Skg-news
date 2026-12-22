"""Κάρτα εικόνας 1200x630 για πολιτικά άρθρα.

Αν στο img/politikoi/ υπάρχει φωτογραφία για το επώνυμο (index.json), μπαίνει μόνη της.
Προσοχή σε συνωνυμίες: για άλλο πρόσωπο με ίδιο επώνυμο βάλε "photos": false στο config.
Στα «Α vs Β» φωτογραφίες μπαίνουν μόνο αν υπάρχουν και για τους δύο. Αλλιώς βγαίνει κάρτα μόνο με όνομα.

Χρήση: python3 -I tools/make_card.py img/<slug>-card.jpg config.json
config: {"label": "ΠΟΛΙΤΙΚΗ", "names": ["ΚΩΝΣΤΑΝΤΟΠΟΥΛΟΥ", "ΓΕΩΡΓΙΑΔΗΣ"],
         "colors": ["#c8102e", "#0055a4"], "sub": "Σύγκρουση στη Βουλή"}
- 1 όνομα: μεγάλο όνομα στο κέντρο. 2 ονόματα: «Α vs Β», κάθε μισό με το χρώμα του.
- colors: χρώματα κομμάτων (ένα ανά όνομα). sub: σύντομη φράση-κλειδί (προαιρετική).
"""
import sys, os, json, unicodedata
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
F_BLACK = os.path.join(HERE, "fonts", "FiraSans-Black.ttf")
F_BOLD = os.path.join(HERE, "fonts", "FiraSans-Bold.ttf")
PHOTOS = os.environ.get("CARD_PHOTOS") or os.path.join(HERE, "..", "img", "politikoi")
W, H = 1200, 630


def caps(t):
    t = unicodedata.normalize("NFD", t)
    t = "".join(ch for ch in t if unicodedata.category(ch) != "Mn")
    return unicodedata.normalize("NFC", t).upper()


def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def grad(c, w, h, flip=False):
    im = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(im)
    dark = (14, 16, 22)
    for x in range(w):
        t = x / max(w - 1, 1)
        t = 1 - t if flip else t
        k = 0.85 - 0.55 * t
        d.line([(x, 0), (x, h)], fill=tuple(int(dark[i] + (c[i] - dark[i]) * k) for i in range(3)))
    return im


def fit(d, text, font_path, maxw, start):
    s = start
    while s > 30:
        f = ImageFont.truetype(font_path, s)
        if d.textlength(text, font=f) <= maxw:
            return f
        s -= 4
    return ImageFont.truetype(font_path, 30)


def photo(name):
    """Φωτογραφία από το img/politikoi/index.json με βάση το επώνυμο. Αν το όνομα έχει και μικρό, πρέπει να ταιριάζει."""
    try:
        idx = json.load(open(os.path.join(PHOTOS, "index.json"), encoding="utf-8"))
    except OSError:
        return None
    w = name.split()
    e = idx.get(w[-1])
    if not e or (len(w) > 1 and w[0] != e["first"]):
        return None
    p = os.path.join(PHOTOS, e["file"])
    return Image.open(p).convert("RGB") if os.path.exists(p) else None


def ramp(w, h, stops, vertical=False):
    n = h if vertical else w
    m = Image.new("L", (1, n) if vertical else (n, 1))
    for i in range(n):
        t = i / max(n - 1, 1)
        for (a, va), (b, vb) in zip(stops, stops[1:]):
            if a <= t <= b:
                m.putpixel((0, i) if vertical else (i, 0), int(va + (vb - va) * (t - a) / max(b - a, 1e-6)))
                break
    return m.resize((w, h))


def main(out, cfg_path):
    cfg = json.load(open(cfg_path, encoding="utf-8"))
    names = [caps(n) for n in cfg["names"]][:2]
    cols = [hexrgb(c) for c in cfg.get("colors", ["#c8102e", "#0055a4"])]
    while len(cols) < len(names):
        cols.append((200, 16, 46))
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    pics = [photo(n) if cfg.get("photos", True) else None for n in names]
    if len(names) == 2 and all(pics):
        for i, (n, p) in enumerate(zip(names, pics)):
            x = i * W // 2
            im.paste(p.resize((600, 630), Image.LANCZOS), (x, 0))
            im.paste(Image.new("RGB", (600, 630), tuple(int(v * .45) for v in cols[i])), (x, 0), ramp(600, 630, [(0, 90), (.16, 0), (.6, 0), (.84, 235), (1, 255)], True))
        d = ImageDraw.Draw(im)
        d.rectangle([W // 2 - 5, 0, W // 2 + 5, H], fill="white")
        for i, n in enumerate(names):
            f = fit(d, n, F_BLACK, W // 2 - 70, 74)
            d.text((W // 4 + i * W // 2, H - 146), n, font=f, fill="white", anchor="mm")
        r = 52
        d.ellipse([W // 2 - r, 250 - r, W // 2 + r, 250 + r], fill=(200, 16, 46), outline="white", width=6)
        d.text((W // 2, 248), "VS", font=ImageFont.truetype(F_BLACK, 48), fill="white", anchor="mm")
    elif len(names) == 1 and pics[0]:
        im.paste(grad(cols[0], W, H), (0, 0))
        im.paste(pics[0].resize((600, 630), Image.LANCZOS), (W - 600, 0), ramp(600, 630, [(0, 0), (.3, 255), (1, 255)]))
        im.paste(Image.new("RGB", (W, H), (14, 16, 22)), (0, 0), ramp(W, H, [(0, 0), (.68, 0), (1, 190)], True))
        d = ImageDraw.Draw(im)
        parts = names[0].split()
        lines = [" ".join(parts[:-1]), parts[-1]] if len(parts) > 1 else parts
        f = min((fit(d, l, F_BLACK, 560, 112) for l in lines), key=lambda f: f.size)
        y0 = H // 2 - 20 - (len(lines) - 1) * f.size * .55
        for k, l in enumerate(lines):
            d.text((52, y0 + k * f.size * 1.1), l, font=f, fill="white", anchor="lm")
    elif len(names) == 2:
        im.paste(grad(cols[0], W // 2, H), (0, 0))
        im.paste(grad(cols[1], W - W // 2, H, flip=True), (W // 2, 0))
        d = ImageDraw.Draw(im)
        d.polygon([(W // 2 - 6, 0), (W // 2 + 6, 0), (W // 2 + 6, H), (W // 2 - 6, H)], fill=(255, 255, 255))
        for i, n in enumerate(names):
            f = fit(d, n, F_BLACK, W // 2 - 150, 96)
            cx = (W // 2 - 70) // 2 if i == 0 else W - (W // 2 - 70) // 2
            d.text((cx, H // 2 - 10), n, font=f, fill="white", anchor="mm")
        r = 58
        d.ellipse([W // 2 - r, H // 2 - 10 - r, W // 2 + r, H // 2 - 10 + r], fill=(200, 16, 46), outline="white", width=6)
        d.text((W // 2, H // 2 - 12), "VS", font=ImageFont.truetype(F_BLACK, 54), fill="white", anchor="mm")
    else:
        im.paste(grad(cols[0], W, H), (0, 0))
        d = ImageDraw.Draw(im)
        f = fit(d, names[0], F_BLACK, W - 120, 140)
        d.text((W // 2, H // 2 - 10), names[0], font=f, fill="white", anchor="mm")
    sub = cfg.get("sub", "")
    if sub:
        fs = fit(d, sub, F_BOLD, W - 160, 46)
        tw = d.textlength(sub, font=fs)
        y = H - (66 if len(names) == 2 and all(pics) else 120)
        d.rectangle([W // 2 - tw / 2 - 24, y - 34, W // 2 + tw / 2 + 24, y + 34], fill=(255, 255, 255))
        d.text((W // 2, y), sub, font=fs, fill=(14, 16, 22), anchor="mm")
    fb = ImageFont.truetype(F_BLACK, 36)
    bw = d.textlength("SKG News", font=fb)
    d.rounded_rectangle([36, 32, 36 + bw + 32, 32 + 56], radius=8, fill=(200, 16, 46))
    d.text((52, 60), "SKG News", font=fb, fill="white", anchor="lm")
    lab = cfg.get("label", "ΠΟΛΙΤΙΚΗ")
    d.text((36 + bw + 56, 60), lab, font=ImageFont.truetype(F_BOLD, 30), fill="white", anchor="lm")
    im.save(out, "JPEG", quality=88)
    print("ok", out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
