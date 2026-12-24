"""Personajes de dibujo animado para el motor de palitos: usan las mismas poses (GESTOS) y la boca de la voz."""
import math
from palitos import *

NAVY = (27, 20, 70)
WOOD = (120, 72, 40)

CHARS = {
    "rockero": dict(nombre="A · Rockero", skin=(241, 194, 160), shirt=(35, 35, 45), sleeve_long=False,
                    pants=(52, 84, 140), shoes=(240, 240, 240), hair=(48, 32, 26)),
    "luthier": dict(nombre="B · Luthier", skin=(226, 170, 130), shirt=(178, 44, 52), sleeve_long=True,
                    pants=(70, 60, 50), shoes=(90, 55, 35), hair=(110, 70, 40), beanie=(46, 110, 120)),
    "chica": dict(nombre="C · Guitarrista", skin=(250, 210, 180), shirt=(255, 196, 40), sleeve_long=True,
                  pants=(40, 40, 60), shoes=(255, 80, 110), hair=(150, 62, 40)),
    "vos": dict(nombre="E · Vos", skin=(212, 158, 118), shirt=(24, 24, 30), sleeve_long=False,
                pants=(216, 194, 140), shoes=(24, 24, 30), hair=(30, 22, 18), stripes=True),
    "guitarrita": dict(nombre="D · Guitarrita", skin=None),
}


def _circ(cx, cy, r, n=30):
    return [(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n)) for i in range(n)]


def guitar(p, x, y, sc, ang, kind="criolla", mouth=None):
    """guitarra con el cuerpo en (x, y), mástil hacia arriba girado 'ang' grados"""
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))

    def T(pts):
        return [(x + (px * ca - py * sa) * sc, y + (px * sa + py * ca) * sc) for px, py in pts]

    def R(x0, y0, x1, y1):
        return T([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])

    ow = 7
    if kind in ("electrica", "crema"):
        body = [(-10, 40, 88), (30, 35, 80), (0, -25, 66), (-52, -85, 30), (42, -72, 26)]
        col, nw = (214, 40, 57), 24
        head = [(-12, -380), (12, -380), (30, -470), (8, -480), (-12, -440)]
        if kind == "crema":
            col = (238, 228, 192)
    else:
        body = [(0, 45, 100), (0, -65, 76)]
        col = (232, 170, 92) if kind == "criolla" else (190, 112, 52)
        nw = 32 if kind == "criolla" else 26
        head = [(-26, -378), (26, -378), (30, -455), (-30, -455)]
    for cx_, cy_, r in body:
        p.poly(T(_circ(cx_, cy_, r + ow)), fill=NAVY)
    p.poly(R(-nw / 2 - ow, -385, nw / 2 + ow, -100), fill=NAVY)
    hx = sum(a for a, _ in head) / len(head)
    hy = sum(b for _, b in head) / len(head)
    p.poly(T([(hx + (a - hx) * 1.25, hy + (b - hy) * 1.18) for a, b in head]), fill=NAVY)
    for cx_, cy_, r in body:
        p.poly(T(_circ(cx_, cy_, r)), fill=col)
    p.poly(R(-nw / 2, -385, nw / 2, -100), fill=WOOD)
    p.poly(T(head), fill=(70, 40, 25) if kind not in ("electrica", "crema") else (235, 225, 205))
    for i in range(1, 9):
        yy = -385 + i * 32
        p.line(T([(-nw / 2, yy), (nw / 2, yy)]), 2.2 * sc, (225, 225, 230))
    if kind in ("electrica", "crema"):
        p.poly(T([(-42, -72), (28, -72), (52, 18), (30, 88), (-44, 88), (-60, 18)]), fill=(248, 246, 240))
        for yy in (-40, 0, 40):
            p.poly(R(-24, yy - 7, 24, yy + 7), fill=(30, 30, 35))
        p.poly(R(-30, 62, 30, 72), fill=(160, 165, 175))
        b_y, s_col = 67, (205, 210, 220)
    else:
        if kind == "acustica":
            p.poly(T(_circ(26, -12, 28, 20)), fill=(60, 34, 22))
        p.poly(T(_circ(0, -45, 34)), fill=(245, 225, 180))
        if mouth is None:
            p.poly(T(_circ(0, -45, 27)), fill=(40, 24, 18))
        else:   # la boca de la guitarrita es la boca de la caja
            ry = 27 * (0.45 + 0.9 * clamp(mouth))
            p.poly(T([(27 * 1.0 * math.cos(2 * math.pi * i / 30), -45 + ry * math.sin(2 * math.pi * i / 30)) for i in range(30)]),
                   fill=(40, 24, 18))
        p.poly(R(-42, 68, 42, 86), fill=(70, 40, 25))
        b_y, s_col = 77, ((250, 244, 225) if kind == "criolla" else (205, 210, 220))
    for i in range(6):
        u = (i - 2.5) / 2.5
        p.line(T([(u * (nw / 2 - 4), -385), (u * 22, b_y)]), 1.6 * sc, s_col, cap=False)
    for i in range(3):
        for sgn in (-1, 1):
            p.poly(T(_circ(hx + sgn * 34, -395 - i * 24, 7, 10)), fill=(200, 200, 205))
    return T


def _ln(p, pts, w, col, ow):
    p.line(pts, w + 2 * ow, NAVY)
    p.line(pts, w, col)


def _eyes_mouth(p, hx, hy, hr, facing, mouth, blink, expr, ow, skin=None):
    # en un lienzo con transparencia, un color translúcido haría un agujero: se mezcla con la piel
    rubor = (255, 140, 150, 120) if p.img.mode == "RGB" or skin is None else mix(skin, (255, 140, 150), 0.47)
    dx = 0.30 * hr * facing
    er = 0.13 * hr
    eyes = [(hx + dx - 0.36 * hr * 0.6, hy - 0.05 * hr), (hx + dx + 0.36 * hr * 0.8, hy - 0.05 * hr)]
    for ex, ey in eyes:
        if blink > 0.5:
            p.line([(ex - er, ey), (ex + er, ey)], ow * 0.9, NAVY)
        elif expr == "feliz":
            p.arc(ex, ey + er * 0.6, er * 1.1, 200, 340, ow * 0.9, NAVY)
        else:
            p.ellipse(ex - er * 0.75, ey - er * 1.25, ex + er * 0.75, ey + er * 1.25, fill=NAVY)
            p.circle(ex + er * 0.25, ey - er * 0.5, er * 0.3, fill=(255, 255, 255))
        p.ellipse(ex - er * 1.3, ey + er * 1.8, ex + er * 1.3, ey + er * 2.7, fill=rubor)
    if expr == "preocupa":
        for i, (ex, ey) in enumerate(eyes):
            sg = -1 if i == 0 else 1
            p.line([(ex - er * 1.2, ey - er * 2.3 - sg * er * 0.5), (ex + er * 1.2, ey - er * 2.3 + sg * er * 0.5)], ow * 0.8, NAVY)
    mx, my = hx + dx * 0.9, hy + 0.45 * hr
    mw = 0.3 * hr
    if mouth > 0.08:
        o = clamp(mouth) * 0.5 * hr
        p.ellipse(mx - mw * 0.7, my - o * 0.3, mx + mw * 0.7, my + o * 0.85, fill=(120, 30, 40), outline=NAVY, w=ow * 0.6)
    else:
        p.arc(mx, my - mw * 0.5, mw, 30, 150, ow * 0.9, NAVY)


def personaje(p, kind, x, hip, s, ps, facing=1, mouth=0.0, blink=0.0, expr="neutral", holding=None, t=0.0):
    """Dibuja el personaje con la pose 'ps' (de GESTOS). 'holding' = tipo de guitarra en las manos o None."""
    C = CHARS[kind]
    J = Figura().joints(x, hip, s, ps, facing)
    ow = 0.011 * s
    if kind == "guitarrita":
        return _guitarrita(p, J, s, ps, facing, mouth, blink, expr, ow)
    nx, ny = J["neck"]
    hx0, hy0 = J["hip"]
    L = math.hypot(nx - hx0, ny - hy0) or 1
    ux, uy = (nx - hx0) / L, (ny - hy0) / L
    vx, vy = -uy, ux
    shw, hpw = 0.085 * s, 0.065 * s

    def off(pt, k):
        return (pt[0] + vx * k, pt[1] + vy * k)

    def tr(pts, k):
        return [off(q, k) for q in pts]

    # piernas
    for side, (kn, ft) in ((-1, ("lkn", "lft")), (1, ("rkn", "rft"))):
        pts = tr([J["hip"], J[kn], J[ft]], hpw * 0.5 * side)
        _ln(p, pts, (0.075 if kind == "vos" else 0.058) * s, C["pants"], ow)
        fx, fy = pts[-1]
        p.ellipse(fx - 0.03 * s + facing * 0.015 * s - 0.022 * s, fy - 0.02 * s,
                  fx + 0.03 * s + facing * 0.015 * s + 0.022 * s, fy + 0.024 * s, fill=C["shoes"], outline=NAVY, w=ow)
        if C.get("stripes"):
            for k in (-0.02, 0.0, 0.02):
                cx_ = fx + facing * 0.015 * s + k * s
                p.line([(cx_ - facing * 0.008 * s, fy - 0.015 * s), (cx_ + facing * 0.008 * s, fy + 0.016 * s)], 0.005 * s, (245, 245, 245))

    def arm(side, el, ha):
        pts = tr([J["sh"], J[el], J[ha]], shw * 0.78 * side)
        _ln(p, pts[:2], 0.054 * s, C["shirt"], ow)
        if C.get("stripes"):
            (ax_, ay_), (bx_, by_) = pts[0], pts[1]
            ll = math.hypot(bx_ - ax_, by_ - ay_) or 1
            qx, qy = -(by_ - ay_) / ll, (bx_ - ax_) / ll
            for k in (-0.013, 0.013):
                p.line([(ax_ + qx * k * s, ay_ + qy * k * s), (bx_ + qx * k * s, by_ + qy * k * s)], 0.007 * s, (245, 245, 245))
        _ln(p, pts[1:], 0.044 * s, C["shirt"] if C["sleeve_long"] else C["skin"], ow)
        p.circle(*pts[2], 0.03 * s, fill=C["skin"], outline=NAVY, w=ow)

    arm(-1, "lel", "lha")          # brazo de atrás
    # pelo largo por detrás (rockero / chica)
    hr = PROP["head"] * s * 1.18
    hx, hy = J["head"]
    if kind == "rockero":
        p.poly([(hx - hr * 1.05, hy - hr * 0.2), (hx + hr * 1.05, hy - hr * 0.2), (hx + hr * 1.0, hy + hr * 1.55),
                (hx - hr * 1.1, hy + hr * 1.6)], fill=C["hair"], outline=NAVY, w=ow)
    if kind == "chica":
        sw = math.sin(t * 5) * 0.15
        tx, ty = hx - facing * hr * 1.1, hy - hr * 0.3
        p.poly([(tx, ty - hr * 0.3), (tx - facing * hr * (0.7 + sw), ty + hr * 0.6), (tx - facing * hr * (0.3 + sw), ty + hr * 1.5),
                (tx + facing * hr * 0.2, ty + hr * 0.4)], fill=C["hair"], outline=NAVY, w=ow)
    # torso
    top, bot = J["neck"], (hx0 - ux * 0.03 * s, hy0 - uy * 0.03 * s)
    torso = [off(top, -shw), off(top, shw), off(bot, hpw * 1.05), off(bot, -hpw * 1.05)]
    p.poly(torso, fill=C["shirt"], outline=NAVY, w=ow)
    if kind == "rockero":   # estampa: estrella
        cx, cy = lerp(top[0], bot[0], 0.42), lerp(top[1], bot[1], 0.42)
        r = 0.035 * s
        p.poly([(cx + r * (1 if i % 2 == 0 else 0.45) * math.sin(i * math.pi / 5),
                 cy - r * (1 if i % 2 == 0 else 0.45) * math.cos(i * math.pi / 5)) for i in range(10)], fill=(255, 214, 10))
    if kind == "luthier":   # camisa a cuadros + delantal
        for k in (-0.5, 0, 0.5):
            p.line([off(top, shw * k), off(bot, hpw * k)], ow * 0.7, (120, 20, 30))
        ap = [off(lerp2(top, bot, 0.3), -shw * 0.6), off(lerp2(top, bot, 0.3), shw * 0.6),
              off(bot, hpw * 0.8), off(bot, -hpw * 0.8)]
        p.poly(ap, fill=(196, 160, 110), outline=NAVY, w=ow * 0.8)
    if kind == "vos":       # cuello de chomba blanco
        c0 = lerp2(top, bot, 0.24)
        for sg in (-1, 1):
            p.poly([off(top, sg * shw * 0.02), off(top, sg * shw * 0.75), off(c0, sg * shw * 0.1)], fill=(245, 245, 240), outline=NAVY, w=ow * 0.6)
    if kind == "chica":     # buzo con bolsillo
        a, b = lerp2(top, bot, 0.62), bot
        p.poly([off(a, -hpw * 0.6), off(a, hpw * 0.6), off(b, hpw * 0.7), off(b, -hpw * 0.7)], outline=NAVY, w=ow * 0.6)
    # cuello y cabeza
    _ln(p, [J["neck"], (hx, hy + hr * 0.6)], 0.035 * s, C["skin"], ow)
    if holding:
        gx = lerp(J["hip"][0], J["neck"][0], 0.3) + facing * 0.05 * s
        gy = lerp(J["hip"][1], J["neck"][1], 0.3) + 0.01 * s
        guitar(p, gx, gy, 0.5 * s / 560, 58 * facing, holding)
    arm(1, "rel", "rha")           # brazo de adelante
    p.circle(hx, hy, hr, fill=C["skin"], outline=NAVY, w=ow)
    # oreja
    p.circle(hx - facing * hr * 0.55, hy + hr * 0.05, hr * 0.2, fill=C["skin"], outline=NAVY, w=ow * 0.8)
    if kind == "rockero":   # flequillo
        p.poly([(hx - hr * 1.05, hy - hr * 0.15), (hx - hr * 0.9, hy - hr * 0.8), (hx - hr * 0.2, hy - hr * 1.12),
                (hx + hr * 0.6, hy - hr * 0.95), (hx + hr * 1.05, hy - hr * 0.35), (hx + hr * 0.3, hy - hr * 0.6),
                (hx - hr * 0.4, hy - hr * 0.45)], fill=C["hair"], outline=NAVY, w=ow)
    if kind == "vos":
        pelo_vos(p, hx, hy, hr, facing, C, ow)
    if kind == "chica":
        p.poly([(hx - hr * 1.05, hy + hr * 0.2), (hx - hr * 0.95, hy - hr * 0.75), (hx - hr * 0.1, hy - hr * 1.1),
                (hx + hr * 0.8, hy - hr * 0.8), (hx + hr * 1.05, hy - hr * 0.25), (hx + hr * 0.5, hy - hr * 0.55),
                (hx - hr * 0.2, hy - hr * 0.5), (hx - hr * 0.6, hy - hr * 0.1)], fill=C["hair"], outline=NAVY, w=ow)
        p.circle(hx - facing * hr * 0.75, hy - hr * 0.75, hr * 0.18, fill=(255, 80, 110), outline=NAVY, w=ow * 0.7)
    _eyes_mouth(p, hx, hy, hr, facing, mouth, blink, expr, ow, C["skin"])
    if kind == "luthier":   # barba, anteojos, gorro
        dx = 0.3 * hr * facing
        p.poly([(hx - hr * 0.55, hy + hr * 0.3), (hx - hr * 0.1, hy + hr * 0.42), (hx + hr * 0.55, hy + hr * 0.3), (hx + hr * 0.98, hy + hr * 0.3),
                (hx + hr * 0.8, hy + hr * 0.9), (hx + dx * 0.5, hy + hr * 1.18), (hx - hr * 0.45, hy + hr * 0.85)], fill=C["hair"], outline=NAVY, w=ow)
        mx, my = hx + dx * 0.9, hy + 0.45 * hr
        o = clamp(mouth) * 0.5 * hr
        p.ellipse(mx - hr * 0.2, my - hr * 0.08 - o * 0.2, mx + hr * 0.2, my + hr * 0.08 + o * 0.7, fill=(120, 30, 40))
        er = 0.13 * hr
        for ex in (hx + dx - 0.22 * hr, hx + dx + 0.29 * hr):
            p.circle(ex, hy - 0.05 * hr, er * 2.1, outline=NAVY, w=ow * 0.8)
        p.line([(hx + dx - 0.22 * hr + er * 2.1, hy - 0.05 * hr), (hx + dx + 0.29 * hr - er * 2.1, hy - 0.05 * hr)], ow * 0.8, NAVY)
        p.poly([(hx - hr * 1.02, hy - hr * 0.35)] + [(hx + hr * 1.02 * math.cos(a), hy - hr * 0.35 - hr * 0.95 * math.sin(a))
                                                    for a in [i * math.pi / 14 for i in range(15)]],
               fill=C["beanie"], outline=NAVY, w=ow)
        p.rect(hx - hr * 1.08, hy - hr * 0.5, hx + hr * 1.08, hy - hr * 0.25, fill=C["beanie"], outline=NAVY, w=ow, r=hr * 0.1)
        p.circle(hx, hy - hr * 1.38, hr * 0.18, fill=(240, 240, 240), outline=NAVY, w=ow * 0.8)
    return J


def lerp2(a, b, k):
    return (lerp(a[0], b[0], k), lerp(a[1], b[1], k))


def _guitarrita(p, J, s, ps, facing, mouth, blink, expr, ow):
    """mascota: una guitarra criolla con brazos, piernas, ojos y la caja como boca"""
    sc = s / 560 * 0.78
    hx0, hy0 = J["hip"]
    ang = ps["lean"] * facing * 0.8
    cy = hy0 - 0.1 * s
    # piernas (palitos) desde abajo del cuerpo
    for side, (kn, ft) in ((-1, ("lkn", "lft")), (1, ("rkn", "rft"))):
        bx, by = hx0 + side * 0.05 * s, hy0
        pts = [(bx, by), (bx + J[kn][0] - hx0, by + J[kn][1] - hy0), (bx + J[ft][0] - hx0, by + J[ft][1] - hy0)]
        p.line(pts, 0.03 * s, NAVY)
        fx, fy = pts[-1]
        p.ellipse(fx - 0.04 * s + facing * 0.02 * s, fy - 0.022 * s, fx + 0.04 * s + facing * 0.02 * s, fy + 0.024 * s,
                  fill=(255, 80, 110), outline=NAVY, w=ow)
    # brazos desde la cintura de la guitarra
    sx, sy = J["sh"]
    for side, (el, ha) in ((-1, ("lel", "lha")), (1, ("rel", "rha"))):
        bx, by = hx0 + side * 0.13 * s * facing, cy - 0.02 * s
        pts = [(bx, by), (bx + J[el][0] - sx, by + J[el][1] - sy), (bx + J[ha][0] - sx, by + J[ha][1] - sy)]
        p.line(pts, 0.026 * s, NAVY)
        p.circle(*pts[-1], 0.034 * s, fill=(255, 255, 255), outline=NAVY, w=ow)
    T = guitar(p, hx0, cy, sc, ang, "criolla", mouth=mouth)
    # ojos en la parte de arriba de la caja
    er = 13
    for ex in (-28, 28):
        (px_, py_), = T([(ex + 8 * facing, -108)])
        if blink > 0.5:
            p.line([(px_ - er * sc, py_), (px_ + er * sc, py_)], 4 * sc, NAVY)
        elif expr == "feliz":
            p.arc(px_, py_ + 6 * sc, 13 * sc, 200, 340, 5 * sc, NAVY)
        else:
            p.ellipse(px_ - 11 * sc, py_ - 17 * sc, px_ + 11 * sc, py_ + 17 * sc, fill=(255, 255, 255), outline=NAVY, w=3 * sc)
            p.ellipse(px_ - 6 * sc + 3 * facing * sc, py_ - 9 * sc, px_ + 6 * sc + 3 * facing * sc, py_ + 9 * sc, fill=NAVY)
    for ex in (-60, 60):
        (px_, py_), = T([(ex, -60)])
        p.ellipse(px_ - 14 * sc, py_ - 7 * sc, px_ + 14 * sc, py_ + 7 * sc, fill=(255, 120, 130, 150))
    return J


def pelo_vos(p, hx, hy, hr, facing, C, ow, estilo=None):
    """pelo corto oscuro: arriba un poco más largo, costados rebajados (degradé)"""
    est = estilo or C.get("pelo", "corto")
    f = facing
    def P(a, rx, ry, cy=0.0):
        r = math.radians(a)
        return (hx + f * hr * rx * math.cos(r), hy + hr * (cy + ry * math.sin(r)))
    # degradé de los costados: sombra suave sobre la piel, por detrás de la oreja
    outer = []
    for a in range(168, 334, 6):
        k = 1.0
        if est == "texturado":
            k += 0.05 * abs(math.sin(math.radians(a) * 9))
        outer.append(P(a, 1.07 * k, 1.13 * k, -0.02))
    if est == "costado":    # flequillo peinado hacia adelante
        front = [(hx + f * hr * 1.0, hy - hr * 0.5), (hx + f * hr * 0.84, hy - hr * 0.4), (hx + f * hr * 0.6, hy - hr * 0.5),
                 (hx + f * hr * 0.15, hy - hr * 0.42)]
    else:
        front = [(hx + f * hr * 0.88, hy - hr * 0.45), (hx + f * hr * 0.62, hy - hr * 0.56), (hx + f * hr * 0.2, hy - hr * 0.5)]
    back = [(hx - f * hr * 0.35, hy - hr * 0.4), (hx - f * hr * 0.72, hy - hr * 0.2), (hx - f * hr * 0.9, hy + hr * 0.12)]
    p.poly(outer + front + back, fill=C["hair"], outline=NAVY, w=ow)
    # brillo
    p.arc(hx + f * hr * 0.05, hy - hr * 0.35, hr * 0.62, 215 if f > 0 else 255, 265 if f > 0 else 325, ow * 0.9, (90, 75, 70))
