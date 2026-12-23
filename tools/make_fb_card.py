"""Εικόνες για το Facebook (1080x1350) σε στυλ «φωτογραφία + μεγάλος τίτλος».

Για κάθε πρόσφατο άρθρο χωρίς img/fb/<slug>.jpg φτιάχνει εικόνα:
- η φωτογραφία του άρθρου (img.u) γεμίζει το καρέ, σκοτεινό ντεγκραντέ κάτω,
- κόκκινη ετικέτα (fb_tag, αλλιώς η κατηγορία),
- μεγάλος λευκός τίτλος (fb_title, αλλιώς title) με κίτρινες λέξεις-έμφαση (fb_hl),
- λογότυπο SKG News κάτω δεξιά.
Τρέχει στο GitHub Actions (εκεί κατεβαίνουν οι φωτογραφίες του Commons).

Χρήση: python3 tools/make_fb_card.py [--days 2] [--slug <slug>] [--force]
"""
import json, os, sys, io, re, time, datetime, urllib.request, unicodedata
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT_DIRS = [os.path.join(ROOT, "tools", "fonts"), "/usr/share/fonts/truetype/google-fonts/ofl/firasans"]
W, H = 1080, 1350
UA = "SKGNewsBot/1.0 (https://skgnews24.gr; vathiotis99@users.noreply.github.com)"
RED = (214, 18, 38)
YEL = (255, 214, 0)


def font(name, size):
    for d in FONT_DIRS:
        p = os.path.join(d, name)
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    raise SystemExit("λείπει γραμματοσειρά " + name)


def caps(t):
    t = unicodedata.normalize("NFD", t)
    t = "".join(ch for ch in t if unicodedata.category(ch) != "Mn")
    return unicodedata.normalize("NFC", t).upper()


def load_photo(u):
    if not u:
        return None
    if u.startswith("/"):
        p = os.path.join(ROOT, u.lstrip("/"))
        return Image.open(p).convert("RGB") if os.path.exists(p) else None
    for i in range(4):
        try:
            req = urllib.request.Request(u, headers={"User-Agent": UA})
            data = urllib.request.urlopen(req, timeout=30).read()
            return Image.open(io.BytesIO(data)).convert("RGB")
        except Exception as e:
            print("  προσπάθεια", i + 1, "απέτυχε:", e)
            time.sleep(3 * (i + 1))
    return None


def cover(im, w, h):
    r = max(w / im.width, h / im.height)
    im = im.resize((max(w, int(im.width * r + 0.5)), max(h, int(im.height * r + 0.5))), Image.LANCZOS)
    x = (im.width - w) // 2
    y = max(0, int((im.height - h) * 0.35))
    return im.crop((x, y, x + w, y + h))


def tokens(title, hls):
    """Λίστα (λέξη, κίτρινη?) — οι φράσεις του fb_hl χρωματίζονται."""
    words = title.split()
    flags = [False] * len(words)
    norm = lambda s: re.sub(r"[«»\"'.,:;!?()–-]", "", s).lower()
    for ph in hls or []:
        pw = [norm(x) for x in ph.split()]
        n = len(pw)
        for i in range(len(words) - n + 1):
            if [norm(w) for w in words[i:i + n]] == pw:
                for k in range(i, i + n):
                    flags[k] = True
    return list(zip(words, flags))


def layout(d, toks, f, maxw):
    lines, cur = [], []
    for w, y in toks:
        test = " ".join(x for x, _ in cur + [(w, y)])
        if cur and d.textlength(test, font=f) > maxw:
            lines.append(cur)
            cur = [(w, y)]
        else:
            cur.append((w, y))
    if cur:
        lines.append(cur)
    return lines


def render(a, out):
    img = a.get("img") or {}
    photo = load_photo(img.get("u", ""))
    # Γραφικό-κείμενο (οριζόντια κάρτα 1200x630): δεν το κόβουμε σαν φωτογραφία,
    # το βάζουμε ολόκληρο στο πάνω μέρος πάνω σε σκούρο φόντο.
    textcard = photo is not None and (img.get("u", "").endswith("-card.jpg") or photo.width / photo.height > 1.6)
    if textcard:
        base = Image.new("RGB", (W, H), (8, 9, 12))
        tc = photo.resize((W, round(photo.height * W / photo.width)), Image.LANCZOS)
        base.paste(tc, (0, 60))
    elif photo is None:
        base = Image.new("RGB", (W, H), (20, 24, 32))
    else:
        base = cover(photo, W, H)
    # σκοτεινό ντεγκραντέ στο κάτω μέρος
    grad = Image.new("L", (1, H))
    for y in range(H):
        t = (y - H * 0.38) / (H * 0.32)
        grad.putpixel((0, y), int(255 * max(0.0, min(1.0, t))))
    grad = grad.resize((W, H))
    dark = Image.new("RGB", (W, H), (8, 9, 12))
    im = base if textcard else Image.composite(dark, base, grad)
    d = ImageDraw.Draw(im)

    title = a.get("fb_title") or a["title"]
    toks = tokens(title, a.get("fb_hl"))
    maxw = W - 2 * 64
    size = 78
    while size > 44:
        f = font("FiraSans-Black.ttf", size)
        lines = layout(d, toks, f, maxw)
        if len(lines) <= 5:
            break
        size -= 4
    lh = int(size * 1.18)
    block = len(lines) * lh
    y0 = H - 110 - block
    # ετικέτα
    tag = caps(a.get("fb_tag") or a.get("cat", ""))
    ft = font("FiraSans-Black.ttf", 46)
    tw = d.textlength(tag, font=ft)
    ty = y0 - 112
    d.rectangle([56, ty, 56 + tw + 40, ty + 70], fill=RED)
    d.text((76, ty + 35), tag, font=ft, fill="white", anchor="lm")
    d.rectangle([64, ty + 86, 64 + min(tw + 24, 420), ty + 90], fill=RED)
    # τίτλος
    y = y0
    for ln in lines:
        x = 64
        for i, (w, hl) in enumerate(ln):
            s = w + (" " if i < len(ln) - 1 else "")
            d.text((x, y), s, font=f, fill=YEL if hl else "white")
            x += d.textlength(s, font=f)
        y += lh
    # λογότυπο
    fb = font("FiraSans-Black.ttf", 40)
    lbl = "SKG News"
    bw = d.textlength(lbl, font=fb)
    d.rounded_rectangle([W - 64 - bw - 28, H - 84, W - 64, H - 30], radius=8, fill=RED)
    d.text((W - 64 - 14, H - 57), lbl, font=fb, fill="white", anchor="rm")
    # όνομα φωτογράφου κάτω αριστερά
    au = (img.get("au") or "").strip()
    if photo is not None and au and not (textcard and au in ("SKG News", "αρχείο")):
        cr = "Φωτ.: " + au + ((" / " + img["lic"]) if img.get("src") and img.get("lic") else "")
        names = ["FiraSans-Regular.ttf", "FiraSans-Medium.ttf", "FiraSans-Bold.ttf", "FiraSans-Black.ttf"]
        fn = next(n for n in names if any(os.path.exists(os.path.join(p, n)) for p in FONT_DIRS))
        fc = font(fn, 24)
        room = W - 64 - bw - 28 - 64 - 24
        while d.textlength(cr, font=fc) > room and len(cr) > 12:
            cr = cr[:-2].rstrip() + "…"
        d.text((64, H - 57), cr, font=fc, fill=(205, 208, 214), anchor="lm")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    im.save(out, "JPEG", quality=86, optimize=True)
    print("ok", out, "(χωρίς φωτογραφία)" if photo is None else "")


def main():
    args = sys.argv[1:]
    days = int(args[args.index("--days") + 1]) if "--days" in args else 2
    only = args[args.index("--slug") + 1] if "--slug" in args else None
    force = "--force" in args
    A = json.load(open(os.path.join(ROOT, "data", "articles.json"), encoding="utf-8"))
    since = (datetime.date.today() - datetime.timedelta(days=days - 1)).isoformat()
    for a in A:
        if only and a["slug"] != only:
            continue
        if not only and a.get("date_iso", "") < since:
            continue
        out = os.path.join(ROOT, "img", "fb", a["slug"] + ".jpg")
        if os.path.exists(out) and not force:
            continue
        try:
            render(a, out)
        except Exception as e:
            print("ΣΦΑΛΜΑ", a["slug"], e)


if __name__ == "__main__":
    main()
