from engine import *

def j(a, b):
    a = a.rstrip()
    return a + ("" if a[-1:] in ".!?:…“\"," else ".") + " " + b

def rd(text, base=1.6, cps=15, lo=2.0, hi=5.5):
    n = len(re.sub(r"[*]", "", text))
    return max(lo, min(hi, base + n / cps))

def top_label(layer, th):
    if not th.get("label"):
        return
    f = font(F_BOLD, 34)
    txt = th["label"].upper()
    w = f.getlength(txt) + 60
    rrect(layer, (CX - w / 2, 250, CX + w / 2, 310), 30, hexc(th["accent"], 235))
    d = ImageDraw.Draw(layer)
    d.text((CX, 280), txt, font=f, fill=hexc(th["on_accent"]), anchor="mm")

def put_emoji(layer, ch, cy, size):
    e = emoji_img(ch, size)
    layer.alpha_composite(e, (int(CX - e.width / 2), int(cy - e.height / 2)))

# ------------------------------------------------------------------ hook / cta
def hook(th, text, emoji=None, sub=None, dur=None, sfx="whoosh"):
    L = new_layer()
    f, lines, sz = fit(text, F_BOLD, 108, MAXW, 6)
    th_h = text_block_h(lines, sz)
    sub_h = 0
    if sub:
        fs, sl, ss = fit(sub, F_BOLD, 54, MAXW - 80, 2)
        sub_h = text_block_h(sl, ss) + 70
    e_h = 230 if emoji else 0
    total = e_h + th_h + sub_h
    y = 940 - total / 2
    if emoji:
        put_emoji(L, emoji, y + 95, 190); y += e_h
    d = ImageDraw.Draw(L)
    y = draw_lines(d, lines, f, sz, CX, y, (255, 255, 255, 255), hexc(th["accent2"]))
    if sub:
        y += 40
        wmax = max(fs.getlength(" ".join(w for w, _ in l)) for l in sl)
        hh = text_block_h(sl, ss)
        rrect(L, (CX - wmax / 2 - 36, y - 14, CX + wmax / 2 + 36, y + hh + 18), 28, hexc(th["accent"], 240))
        d = ImageDraw.Draw(L)
        draw_lines(d, sl, fs, ss, CX, y, hexc(th["on_accent"]), hexc(th["on_accent"]))
    L = shadowed(L)
    return dict(layer=L, dur=dur or rd(text + (sub or ""), base=1.4, cps=14, lo=2.4), anim="pop", sfx=[(0, sfx)], vo=j(text, sub) if sub else text)

def cta(th, text, emoji="👇", sub=None, dur=3.2):
    s = hook(th, text, emoji=emoji, sub=sub, dur=dur, sfx="ding")
    return s

# ------------------------------------------------------------------ card
def card(th, title, body=None, num=None, emoji=None, dur=None, sfx="pop", total=None):
    L = new_layer()
    pad = 60
    inner = MAXW - 2 * pad + 20
    ft, tl, ts = fit(title, F_BOLD, 84, inner, 4)
    hb = 0
    if body:
        fb, bl, bs = fit(body, F_MED, 60, inner, 6)
        hb = text_block_h(bl, bs, 1.3) + 30
    hn = 120 if num is not None else 0
    he = 170 if emoji else 0
    ch = pad * 2 + hn + he + text_block_h(tl, ts) + hb
    x0, x1 = CX - MAXW / 2 - 10, CX + MAXW / 2 + 10
    y0 = 960 - ch / 2
    rrect(L, (x0, y0, x1, y0 + ch), 48, hexc(th["card"], 246))
    y = y0 + pad
    d = ImageDraw.Draw(L)
    if num is not None:
        circle(L, (CX, y + 48), 50, hexc(th["accent"]))
        d = ImageDraw.Draw(L)
        lab = str(num) if total is None else f"{num}"
        d.text((CX, y + 50), lab, font=font(F_BOLD, 56), fill=hexc(th["on_accent"]), anchor="mm")
        y += hn
    if emoji:
        put_emoji(L, emoji, y + 70, 135); y += he
        d = ImageDraw.Draw(L)
    y = draw_lines(d, tl, ft, ts, CX, y, hexc(th["card_text"]), hexc(th["accent"]))
    if body:
        y += 30
        draw_lines(d, bl, fb, bs, CX, y, hexc(th["card_text2"]), hexc(th["accent"]), lh=1.3)
    L = shadowed(L, alpha=0.35)
    return dict(layer=L, dur=dur or rd(title + " " + (body or ""), base=1.5, cps=14, lo=2.6), anim="pop", sfx=[(0, sfx)], vo=j(title, body) if body else title)

# ------------------------------------------------------------------ stat
def stat(th, big, label, dur=None, sfx="pop", emoji=None):
    L = new_layer()
    fb, bl, bs = fit(big, F_BOLD, 190, MAXW, 2, minsize=80)
    fl, ll, ls = fit(label, F_MED, 66, MAXW - 40, 5)
    he = 200 if emoji else 0
    total = he + text_block_h(bl, bs, 1.05) + 50 + text_block_h(ll, ls, 1.3)
    y = 950 - total / 2
    if emoji:
        put_emoji(L, emoji, y + 80, 160); y += he
    d = ImageDraw.Draw(L)
    y = draw_lines(d, bl, fb, bs, CX, y - bs * 0.1, hexc(th["accent2"]), hexc(th["accent2"]), lh=1.05)
    y += 50
    draw_lines(d, ll, fl, ls, CX, y, (255, 255, 255, 255), hexc(th["accent2"]), lh=1.3)
    L = shadowed(L)
    return dict(layer=L, dur=dur or rd(big + " " + label, base=1.6, cps=14, lo=2.6), anim="pop", sfx=[(0, sfx)], vo=j(big, label) if big not in ("Du hast",) else big + " " + label)

# ------------------------------------------------------------------ build-up list (checklist / letter / ranking)
def buildlist(th, heading, items, style="check", item_sfx="check", head_emoji=None):
    """returns list of slides: heading then each item added (previous items in base)."""
    slides = []
    letter = style == "letter"
    if letter:
        fh, hl, hs = fit(heading, F_SERIF, 60, MAXW - 100, 1)
    else:
        fh, hl, hs = fit(heading, F_BOLD, 84, MAXW, 3)
    head_h = text_block_h(hl, hs) + (140 if head_emoji else 0) + 40
    avail = 1540 - 400 - head_h - (40 if letter else 0)
    size = 64 if not letter else 62
    while True:
        heights = []
        for it in items:
            if letter:
                f, ls, s = fit(it, F_SERIF, size, MAXW - 120, 4, minsize=26)
                heights.append(text_block_h(ls, s, 1.25) + 22)
            else:
                f, ls, s = fit(it, F_MED, size, MAXW - 150, 3, minsize=26)
                heights.append(max(text_block_h(ls, s, 1.25), 84) + 38)
        if sum(heights) <= avail or size <= 30:
            break
        size -= 2
    total = head_h + sum(heights)
    y = max(400 + (60 if letter else 0), 960 - total / 2)
    head_layer = new_layer()
    if letter:
        rrect(head_layer, (CX - MAXW / 2 - 20, y - 70, CX + MAXW / 2 + 20, y + total + 50), 30, hexc("#FFF8EC", 252))
    d = ImageDraw.Draw(head_layer)
    if head_emoji:
        put_emoji(head_layer, head_emoji, y + 60, 110); y += 140
        d = ImageDraw.Draw(head_layer)
    if letter:
        y = draw_lines(d, hl, fh, hs, CX, y, hexc("#7A1E1E"), hexc("#7A1E1E"), align="left", x0=CX - MAXW / 2 + 50)
    else:
        y = draw_lines(d, hl, fh, hs, CX, y, (255, 255, 255, 255), hexc(th["accent2"]))
    y += 40
    slides.append(dict(layer=shadowed(head_layer) if not letter else shadowed(head_layer, alpha=0.3),
                       dur=rd(heading, base=1.2, lo=1.8), anim="pop", sfx=[(0, "whoosh")], vo=heading))
    base = slides[0]["layer"]
    for i, it in enumerate(items):
        L = new_layer()
        d = ImageDraw.Draw(L)
        if style == "letter":
            f, ls, s = fit(it, F_SERIF, size, MAXW - 120, 4, minsize=26)
            draw_lines(d, ls, f, s, CX, y, hexc("#2B2420"), hexc("#B3261E"), lh=1.25, align="left", x0=CX - MAXW / 2 + 50)
        else:
            f, ls, s = fit(it, F_MED, size, MAXW - 150, 3, minsize=26)
            hh = max(text_block_h(ls, s, 1.25), 80)
            bx = CX - MAXW / 2 + 10
            rrect(L, (bx - 10, y - 12, CX + MAXW / 2 + 10, y + hh + 12), 26, hexc(th["card"], 236))
            # checkbox / number
            if style == "check":
                rrect(L, (bx + 10, y + hh / 2 - 30, bx + 70, y + hh / 2 + 30), 14, hexc(th["accent"]))
                d = ImageDraw.Draw(L)
                pts = [(bx + 22, y + hh / 2), (bx + 36, y + hh / 2 + 15), (bx + 60, y + hh / 2 - 16)]
                d.line(pts, fill=hexc(th["on_accent"]), width=9, joint="curve")
            else:
                circle(L, (bx + 40, y + hh / 2), 32, hexc(th["accent"]))
                d = ImageDraw.Draw(L)
                d.text((bx + 40, y + hh / 2 + 2), str(i + 1), font=font(F_BOLD, 38), fill=hexc(th["on_accent"]), anchor="mm")
            d = ImageDraw.Draw(L)
            draw_lines(d, ls, f, s, CX, y + (hh - text_block_h(ls, s, 1.25)) / 2, hexc(th["card_text"]), hexc(th["accent"]),
                       lh=1.25, align="left", x0=bx + 100)
        y += heights[i]
        L = shadowed(L, alpha=0.25, radius=6, off=(0, 4)) if style != "letter" else L
        slides.append(dict(layer=L, base=base, dur=rd(it, base=1.3, cps=15, lo=2.2), anim="slide", sfx=[(0, item_sfx)], vo=it))
        base = base.copy(); base.alpha_composite(L)
    return slides

# ------------------------------------------------------------------ quiz
def quiz(th, qnum, qtotal, question, options, correct, think=3.0):
    def render(reveal):
        L = new_layer()
        d = ImageDraw.Draw(L)
        d.text((CX, 420), f"FRAGE {qnum}/{qtotal}", font=font(F_BOLD, 44), fill=hexc(th["accent2"]), anchor="mm")
        fq, ql, qs = fit(question, F_BOLD, 66, MAXW - 40, 5)
        hq = text_block_h(ql, qs)
        rrect(L, (CX - MAXW / 2 - 10, 480, CX + MAXW / 2 + 10, 480 + hq + 90), 40, hexc(th["card"], 246))
        d = ImageDraw.Draw(L)
        draw_lines(d, ql, fq, qs, CX, 525, hexc(th["card_text"]), hexc(th["accent"]))
        y = 480 + hq + 140
        for i, o in enumerate(options):
            ok = reveal and i == correct
            bad = reveal and i != correct
            fill = hexc("#22C55E") if ok else (hexc("#FFFFFF", 110) if bad else hexc("#FFFFFF", 235))
            rrect(L, (CX - MAXW / 2 + 20, y, CX + MAXW / 2 - 20, y + 120), 60, fill)
            d = ImageDraw.Draw(L)
            letter = "ABC"[i]
            circle(L, (CX - MAXW / 2 + 90, y + 60), 38, hexc(th["accent"]) if not ok else hexc("#FFFFFF"))
            d = ImageDraw.Draw(L)
            d.text((CX - MAXW / 2 + 90, y + 62), letter, font=font(F_BOLD, 40),
                   fill=hexc(th["on_accent"]) if not ok else hexc("#16A34A"), anchor="mm")
            fo, ol, os_ = fit(o, F_BOLD, 50, MAXW - 220, 1, minsize=28)
            d.text((CX - MAXW / 2 + 150, y + 62), " ".join(w for w, _ in ol[0]), font=fo,
                   fill=hexc("#FFFFFF") if ok else hexc("#1F1A24", 255 if not bad else 150), anchor="lm")
            y += 150
        return shadowed(L, alpha=0.3)
    q = dict(layer=render(False), dur=think + 0.6, anim="pop", sfx=[(0, "whoosh")] + [(0.6 + k, "tick") for k in range(int(think))],
             countdown=(0.6, think), vo=question + " " + ", ".join(options) + "?")
    r = dict(layer=render(True), dur=2.0, anim="none", sfx=[(0, "ding")], vo="Richtig: " + options[correct] + ".")
    return [q, r]
