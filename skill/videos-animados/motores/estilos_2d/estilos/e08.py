"""08 Palito trazo mínimo: línea fina, mucho blanco, un solo color de acento, título a mano."""
import math, random
from PIL import Image
from palitos import *

CFG = dict(num=8, nombre="Palito trazo mínimo", voz="es-MX-DaliaNeural", rate="+0%", pitch="+0Hz",
           texto="El compost no huele mal si lo haces bien: mezcla una parte de restos verdes con dos de "
                 "material seco, como hojas o cartón. Simple.",
           sub=dict(font="avenir", size=72, col=(30, 30, 30), hi=(32, 168, 100), stroke=0, y=1600,
                    maxw=860, pop=0.0, maxwords=5, index=2, future=(200, 200, 196)))
BG = (250, 250, 247)
INK = (28, 28, 28)
ACC = (32, 168, 100)
GROUND = 1320
fig = Figura(dict(col=INK, w=0.017, head_fill=BG, face=INK))
BX0, BX1, BY0, BY1 = 600, 920, 930, GROUND


def partial(p, pts, k, w, col):
    """dibuja la fracción k (0..1) del largo de la polilínea"""
    if k <= 0:
        return
    L = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:])]
    tot = sum(L) * k
    out = [pts[0]]
    for (a, b), l in zip(zip(pts, pts[1:]), L):
        if tot >= l:
            out.append(b)
            tot -= l
        else:
            u = tot / l if l else 0
            out.append((lerp(a[0], b[0], u), lerp(a[1], b[1], u)))
            break
    p.line(out, w, col)


def setup(ctx):
    ctx.bg = canvas(BG)


def handwrite(img, x, y, text, size, k, col, fnt="bradley"):
    """título escrito a mano: revelado de izquierda a derecha"""
    if k <= 0:
        return
    f = font(fnt, size * SS)
    w, h = int(f.getlength(text)) + 40, int(size * SS * 1.5)
    tile = Image.new("L", (w, h), 0)
    from PIL import ImageDraw
    ImageDraw.Draw(tile).text((20, h / 2), text, font=f, fill=255, anchor="lm")
    cut = int(w * k)
    tile = tile.crop((0, 0, max(1, cut), h))
    img.paste(col, (int(x * SS - w / 2), int(y * SS - h / 2)), tile)
    return w / SS


def layer(p, kind, y0, y1, t, k):
    """capa dentro del compostero, cae desde arriba"""
    if k <= 0:
        return
    off = -500 * (1 - k) ** 2
    y0 += off
    y1 += off
    if kind == "verde":
        p.rect(BX0 + 10, y0, BX1 - 10, y1, fill=ACC + (60,))
        for i in range(6):
            cx = BX0 + 45 + i * 48
            cy = (y0 + y1) / 2 + 12 * math.sin(i * 2)
            a = i * 0.8
            p.ellipse(cx - 18, cy - 9, cx + 18, cy + 9, fill=ACC)
            p.line([(cx - 22 * math.cos(a), cy - 6 * math.sin(a)), (cx + 22 * math.cos(a), cy + 6 * math.sin(a))], 2, BG)
    else:
        for i in range(int((BX1 - BX0) / 26)):
            x = BX0 + 18 + i * 26
            p.line([(x, y1 - 6), (x + 22, y0 + 6)], 2.4, INK)
        # hoja seca y cartón (contornos)
        cx = BX0 + 90
        p.ellipse(cx - 30, (y0 + y1) / 2 - 14, cx + 30, (y0 + y1) / 2 + 14, fill=BG, outline=INK, w=3)
        p.rect(BX1 - 140, (y0 + y1) / 2 - 18, BX1 - 60, (y0 + y1) / 2 + 18, fill=BG, outline=INK, w=3)


def frame(ctx, t):
    img = ctx.bg.copy()
    p = Pen(img)
    T_hue, T_bien, T_ver, T_dos, T_hoj, T_sim = (ctx.wt("huele"), ctx.wt("bien"), ctx.wt("verdes"), ctx.wt("dos"),
                                                 ctx.wt("hojas"), ctx.wt("simple"))
    # título a mano
    kt = clamp(t / 0.9) * (1 - ramp(t, ctx.wt("mezcla") - 0.2, 0.3))
    if kt > 0:
        handwrite(img, 540, 430, "compost", 150, kt, INK)
        partial(p, [(360, 520), (720, 510)], min(kt, clamp((t - 0.6) / 0.4)), 6, ACC)
    # suelo mínimo
    partial(p, [(120, GROUND), (980, GROUND)], clamp(t / 0.6), 3, INK)
    # compostero (se dibuja)
    kb = clamp((t - 0.25) / 0.8)
    partial(p, [(BX0, BY0), (BX0, BY1), (BX1, BY1), (BX1, BY0)], kb, 4, INK)
    if kb >= 1:
        for x in (BX0 + 80, BX0 + 160, BX0 + 240):
            p.line([(x, BY1 - 8), (x, BY1 - 30)], 2, INK)
    # olor: líneas onduladas y tachado
    ks = ramp(t, T_hue - 0.2, 0.4) * (1 - ramp(t, ctx.wt("mezcla") - 0.1, 0.3))
    if ks > 0:
        for j in range(3):
            x0 = BX0 + 80 + j * 80
            pts = [(x0 + 14 * math.sin(yy / 22 + t * 6 + j), yy) for yy in range(BY0 - 30, BY0 - 230, -10)]
            partial(p, pts, ks, 3, INK)
        kx = clamp((t - T_bien) / 0.25)
        partial(p, [(BX0 + 40, BY0 - 250), (BX1 - 40, BY0 - 20)], kx, 9, ACC)
        partial(p, [(BX1 - 40, BY0 - 250), (BX0 + 40, BY0 - 20)], clamp((t - T_bien - 0.12) / 0.25), 9, ACC)
    # capas: seco, verde, seco
    unit = 95
    layer(p, "seco", BY1 - unit, BY1 - 4, t, clamp((t - T_dos + 0.05) / 0.35))
    layer(p, "verde", BY1 - 2 * unit, BY1 - unit, t, clamp((t - T_ver + 0.3) / 0.35))
    layer(p, "seco", BY1 - 3 * unit, BY1 - 2 * unit, t, clamp((t - T_dos - 0.25) / 0.35))
    # etiquetas a mano
    k1 = clamp((t - T_ver) / 0.4)
    if k1 > 0:
        partial(p, [(BX1 + 20, BY1 - 1.5 * unit), (BX1 + 70, BY1 - 1.5 * unit)], k1, 3, ACC)
        handwrite(img, BX1 + 110, BY1 - 1.5 * unit, "1", 80, k1, ACC)
    k2 = clamp((t - T_dos - 0.3) / 0.4)
    if k2 > 0:
        partial(p, [(BX0 - 20, BY1 - 3 * unit + 10), (BX0 - 40, BY1 - 3 * unit + 10), (BX0 - 40, BY1 - 10), (BX0 - 20, BY1 - 10)], k2, 3, INK)
        handwrite(img, BX0 - 80, BY1 - 1.5 * unit, "2", 80, k2, INK)
    # razón grande 1 : 2
    kr = clamp((t - T_hoj) / 0.6)
    if kr > 0:
        handwrite(img, 470, 560, "1 verde", 90, kr, ACC)
        handwrite(img, 470, 690, "2 secos", 90, clamp((t - T_hoj - 0.3) / 0.6), INK)
    # palomita final
    kc = clamp((t - T_sim) / 0.35)
    if kc > 0:
        partial(p, [(BX0 + 110, BY0 - 120), (BX0 + 150, BY0 - 80), (BX0 + 230, BY0 - 190)], kc, 10, ACC)
    # monito mínimo
    s = 470
    x = 330
    ps = GESTOS["parado"]
    face = 1
    if T_hue - 0.2 < t < ctx.wt("mezcla"):
        ps = blend(ps, pose(lean=10, la=-10, ra=40, re=-120, head=8), ramp(t, T_hue - 0.2, 0.3))  # se tapa la nariz
        if t > T_bien:
            ps = blend(ps, GESTOS["encoge"], ramp(t, T_bien, 0.3))
    elif t >= ctx.wt("mezcla"):
        ps = blend(GESTOS["encoge"], GESTOS["señala"], ramp(t, ctx.wt("mezcla"), 0.3))
        ps = dict(ps, ra=ps["ra"] + 6 * math.sin(t * 3))
        if t > T_hoj - 0.2:
            ps = blend(ps, GESTOS["explica"], ramp(t, T_hoj - 0.2, 0.3))
            ps = dict(ps, re=ps["re"] + 15 * math.sin(t * 5))
        if t > T_sim - 0.2:
            ps = blend(ps, pose(ra=60, re=-100, la=-15), ramp(t, T_sim - 0.2, 0.3))
    ps = dict(ps, head=ps["head"] + 3 * math.sin(t * 2.1))
    kf = clamp((t - 0.1) / 0.5)
    hip = GROUND - 0.43 * s
    if kf > 0:
        J = fig.draw(p, x, hip, s, ps, facing=face, mouth=ctx.mouth(t), blink=blink_at(t, 8),
                     expr="feliz" if t > T_sim else "neutral", col=mix(BG, INK, kf))
        if t > T_sim:  # pulgar arriba
            hx, hy = J["rha"]
            p.line([(hx, hy), (hx, hy - 34)], 5, INK)
    z = 1.0 + 0.04 * ramp(t, 0, ctx.dur)
    return img, (z, 560, 980)


def audio(ctx):
    d = ctx.dur
    mus = seq([hz("A4"), None, hz("E5"), None, hz("C#5"), None, hz("B4"), None], d, 0.3,
              lambda f: tone(f, 0.9, "sine", decay=0.35), vol=0.06)
    mus += pad([chord("A2", "E3", "C#4"), chord("F#2", "C#3", "A3")], d, kind="sine", vol=0.05)
    ev = [(0.0, sfx("pencil", 0.9), 0.3), (0.25, sfx("pencil", 0.8, 2), 0.2), (ctx.wt("bien"), sfx("pencil", 0.4, 3), 0.35),
          (ctx.wt("verdes") - 0.3, sfx("whoosh", 0.4), 0.18), (ctx.wt("verdes"), sfx("thud"), 0.25),
          (ctx.wt("dos"), sfx("thud"), 0.25), (ctx.wt("dos") + 0.3, sfx("thud"), 0.25),
          (ctx.wt("hojas"), sfx("pencil", 0.6, 4), 0.25), (ctx.wt("simple"), sfx("chime"), 0.2)]
    return mus, ev
