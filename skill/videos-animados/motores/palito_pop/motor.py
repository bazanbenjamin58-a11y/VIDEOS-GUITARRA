"""Motor 2D para videos de palitos (1080x1920 vertical; FORMATO=horizontal -> 1920x1080; 30 fps).

Dibujo: OpenCV (antialias) + PIL (texto).  Voz: edge-tts con WordBoundary.
Audio: música y efectos sintetizados con numpy.  Salida: ffmpeg libx264.
"""
import os, sys, json, math, asyncio, subprocess, hashlib, re, unicodedata, wave
from functools import lru_cache
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
import imageio_ffmpeg

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import ajustes
ajustes.parchear_fuentes()
W, H, FPS, SR = ajustes.W, ajustes.H, 30, 44100
TMP = os.path.join(ajustes.TRABAJO, 'palito_pop')
OUT = ajustes.LISTOS
FF = imageio_ffmpeg.get_ffmpeg_exe()
_S = '/System/Library/Fonts/Supplemental/'
_T = '/System/Library/Fonts/'
F = {
    'round': (_S + 'Arial Rounded Bold.ttf', 0), 'black': (_S + 'Arial Black.ttf', 0),
    'arialb': (_S + 'Arial Bold.ttf', 0), 'impact': (_S + 'Impact.ttf', 0),
    'marker': (_T + 'MarkerFelt.ttc', 1), 'markerfino': (_T + 'MarkerFelt.ttc', 0),
    'chalk': (_S + 'Chalkduster.ttf', 0), 'chalkb': (_S + 'ChalkboardSE.ttc', 2),
    'bask': (_S + 'Baskerville.ttc', 1), 'baski': (_S + 'Baskerville.ttc', 3),
    'hercu': (_S + 'Herculanum.ttf', 0), 'courier': (_S + 'Courier New Bold.ttf', 0),
    'typew': (_S + 'AmericanTypewriter.ttc', 2), 'futura': (_S + 'Futura.ttc', 2),
    'futurac': (_S + 'Futura.ttc', 4), 'avenir': (_T + 'Avenir Next.ttc', 8),
    'avenirm': (_T + 'Avenir Next.ttc', 5), 'avenirl': (_T + 'Avenir Next.ttc', 7),
    'menlo': (_T + 'Menlo.ttc', 1), 'bradley': (_S + 'Bradley Hand Bold.ttf', 0),
    'note': (_T + 'Noteworthy.ttc', 1), 'tratt': (_S + 'Trattatello.ttf', 0),
    'lumi': (_S + 'Luminari.ttf', 0), 'rock': (_S + 'Rockwell.ttc', 2),
    'copper': (_S + 'Copperplate.ttc', 2), 'georgiai': (_S + 'Georgia Bold Italic.ttf', 0),
}

# ------------------------------------------------------------------ utilidades
def clamp(x, a=0.0, b=1.0): return a if x < a else b if x > b else x
def lerp(a, b, k): return a + (b - a) * k
def rampa(t, a, b): return clamp((t - a) / (b - a)) if b != a else float(t >= a)
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def sube(t, a, b): return ease(rampa(t, a, b))
def rebote(x):
    """0->1 con sobrepaso (pop)."""
    x = clamp(x)
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def pop(t, a, d=0.3): return rebote(rampa(t, a, a + d))
def mezc(c1, c2, k):
    k = clamp(k); return tuple(int(round(c1[i] + (c2[i] - c1[i]) * k)) for i in range(3))
def hsh(*a):
    h = 2166136261
    for v in a:
        h = (h ^ (int(v) & 0xffffffff)) * 16777619 & 0xffffffff
    return h
def azar(*a): return (hsh(*a) % 100003) / 100003.0
def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    return re.sub(r'[^a-z0-9]', '', ''.join(c for c in s if unicodedata.category(c) != 'Mn'))

# ------------------------------------------------------------------ primitivas
SH = 4; MM = 1 << SH
def _p(p): return (int(round(p[0] * MM)), int(round(p[1] * MM)))
def _a(pts): return np.round(np.asarray(pts, dtype=np.float64) * MM).astype(np.int32)
def linea(img, a, b, col, w=6): cv2.line(img, _p(a), _p(b), col, max(1, int(round(w))), cv2.LINE_AA, SH)
def circ(img, c, r, col, w=-1):
    cv2.circle(img, _p(c), max(1, int(round(r * MM))), col, -1 if w < 0 else max(1, int(round(w))), cv2.LINE_AA, SH)
def elipse(img, c, ax, col, w=-1, ang=0, a0=0, a1=360):
    cv2.ellipse(img, _p(c), (max(1, int(ax[0] * MM)), max(1, int(ax[1] * MM))), ang, a0, a1, col,
                -1 if w < 0 else max(1, int(round(w))), cv2.LINE_AA, SH)
def poli(img, pts, col): cv2.fillPoly(img, [_a(pts)], col, cv2.LINE_AA, SH)
def polilinea(img, pts, col, w=6, cerrado=False):
    cv2.polylines(img, [_a(pts)], cerrado, col, max(1, int(round(w))), cv2.LINE_AA, SH)
def rect(img, x0, y0, x1, y1, col): cv2.rectangle(img, (int(x0), int(y0)), (int(x1), int(y1)), col, -1)
def rrect_pts(x0, y0, x1, y1, r, n=8):
    r = min(r, (x1 - x0) / 2, (y1 - y0) / 2); pts = []
    for cx, cy, a0 in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n); pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts
def rrect(img, x0, y0, x1, y1, r, col, borde=None, wb=4):
    pts = rrect_pts(x0, y0, x1, y1, r); poli(img, pts, col)
    if borde: polilinea(img, pts, borde, wb, True)
def capa(img, alpha, fn):
    """Dibuja fn(tmp) con transparencia global alpha."""
    if alpha <= 0.003: return
    if alpha >= 0.997: fn(img); return
    tmp = img.copy(); fn(tmp); cv2.addWeighted(tmp, alpha, img, 1 - alpha, 0, dst=img)
def sombra(img, pts, dx=10, dy=14, alpha=0.3, blur=15):
    """Sombra suave de un polígono (rápida, sólo en su caja)."""
    p = np.asarray(pts, dtype=np.float64) + (dx, dy)
    m = blur * 2
    x0 = int(max(0, p[:, 0].min() - m)); y0 = int(max(0, p[:, 1].min() - m))
    x1 = int(min(img.shape[1], p[:, 0].max() + m)); y1 = int(min(img.shape[0], p[:, 1].max() + m))
    if x1 <= x0 or y1 <= y0: return
    mk = np.zeros((y1 - y0, x1 - x0), np.uint8)
    cv2.fillPoly(mk, [np.round((p - (x0, y0)) * MM).astype(np.int32)], 255, cv2.LINE_AA, SH)
    if blur: mk = cv2.blur(mk, (blur, blur))
    reg = img[y0:y1, x0:x1]
    reg[:] = (reg * (1 - (mk[..., None] / 255.0) * alpha)).astype(np.uint8)
def suave(pts, n=10):
    """Catmull-Rom por una lista de puntos."""
    P = [np.asarray(p, dtype=np.float64) for p in pts]
    if len(P) < 3: return P
    P = [P[0]] + P + [P[-1]]; out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for j in range(n):
            u = j / n
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u * u + (-p0 + 3 * p1 - 3 * p2 + p3) * u ** 3))
    out.append(P[-2]); return out
def parcial(pts, k):
    """Primera fracción k (0..1) de una polilínea (para 'dibujar' líneas)."""
    P = [np.asarray(p, dtype=np.float64) for p in pts]
    if k >= 1: return P
    if k <= 0: return P[:1]
    L = [np.linalg.norm(P[i + 1] - P[i]) for i in range(len(P) - 1)]; tot = sum(L) * k; out = [P[0]]
    for i, l in enumerate(L):
        if tot >= l: out.append(P[i + 1]); tot -= l
        else:
            if l > 0: out.append(P[i] + (P[i + 1] - P[i]) * tot / l)
            break
    return out

# ------------------------------------------------------------------ texto
@lru_cache(maxsize=256)
def fuente(fk, tam):
    p, i = F[fk] if isinstance(fk, str) else fk
    return ImageFont.truetype(p, int(tam), index=i)
@lru_cache(maxsize=3000)
def sprite(txt, fk, tam, col, borde=0, cborde=(0, 0, 0)):
    f = fuente(fk, tam)
    l, t, r, b = f.getbbox(txt, stroke_width=borde)
    asc, desc = f.getmetrics()
    w = max(2, r - l + 8); h = asc + desc + 2 * borde + 8
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.text((4 - l, 4 + borde), txt, font=f, fill=tuple(col) + (255,), stroke_width=borde, stroke_fill=tuple(cborde) + (255,))
    return np.array(im)
def pegar(img, spr, cx, cy, esc=1.0, rot=0.0, alpha=1.0, ancla='c'):
    if alpha <= 0.003 or esc <= 0.02: return
    if esc != 1.0:
        nw, nh = max(1, int(spr.shape[1] * esc)), max(1, int(spr.shape[0] * esc))
        spr = cv2.resize(spr, (nw, nh), interpolation=cv2.INTER_AREA if esc < 1 else cv2.INTER_LINEAR)
    if rot:
        h, w = spr.shape[:2]; M = cv2.getRotationMatrix2D((w / 2, h / 2), rot, 1)
        c, s = abs(M[0, 0]), abs(M[0, 1]); nw, nh = int(h * s + w * c) + 2, int(h * c + w * s) + 2
        M[0, 2] += nw / 2 - w / 2; M[1, 2] += nh / 2 - h / 2
        spr = cv2.warpAffine(spr, M, (nw, nh), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    h, w = spr.shape[:2]
    x0 = int(round(cx - (w / 2 if ancla == 'c' else 0 if ancla == 'l' else w))); y0 = int(round(cy - h / 2))
    X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(img.shape[1], x0 + w), min(img.shape[0], y0 + h)
    if X1 <= X0 or Y1 <= Y0: return
    s = spr[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]
    a = s[..., 3:4].astype(np.float32) * (alpha / 255.0)
    reg = img[Y0:Y1, X0:X1]
    reg[:] = (reg * (1 - a) + s[..., :3] * a).astype(np.uint8)
def texto(img, txt, cx, cy, fk='round', tam=60, col=(0, 0, 0), borde=0, cborde=(255, 255, 255), esc=1.0, rot=0.0, alpha=1.0, ancla='c'):
    pegar(img, sprite(txt, fk, int(tam), tuple(col), int(borde), tuple(cborde)), cx, cy, esc, rot, alpha, ancla)
def ancho(txt, fk, tam): return sprite(txt, fk, int(tam), (0, 0, 0)).shape[1] - 8

# ------------------------------------------------------------------ texturas / post
def ruido(shape, celda, seed=0, oct=4):
    rng = np.random.default_rng(seed); h, w = shape; out = np.zeros((h, w), np.float32); amp = 1.0; tot = 0
    for o in range(oct):
        c = max(2, int(celda / 2 ** o))
        r = rng.random((h // c + 2, w // c + 2)).astype(np.float32)
        out += amp * cv2.resize(r, (w, h), interpolation=cv2.INTER_CUBIC); tot += amp; amp *= 0.5
    return out / tot
def fondo_grad(c1, c2, vertical=True):
    k = np.linspace(0, 1, H if vertical else W, dtype=np.float32)
    c1 = np.array(c1, np.float32); c2 = np.array(c2, np.float32)
    g = c1 + (c2 - c1) * k[:, None]
    img = np.repeat(g[:, None, :], W, 1) if vertical else np.repeat(g[None, :, :], H, 0)
    return img.astype(np.uint8)
def textura(base, celda=220, fuerza=0.10, grano=0.03, seed=1):
    """Color base modulado con ruido (papel, roca, pared)."""
    n = ruido((H, W), celda, seed) - 0.5
    g = np.random.default_rng(seed + 9).normal(0, 1, (H, W)).astype(np.float32)
    k = 1 + n * 2 * fuerza + g * grano
    return np.clip(np.array(base, np.float32)[None, None, :] * k[..., None], 0, 255).astype(np.uint8)
def vineta(fuerza=0.35, pot=2.2, cx=0.5, cy=0.5):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((x / W - cx) / 0.75) ** 2 + ((y / H - cy) / 0.75) ** 2)
    return (1 - fuerza * np.clip(d, 0, 1.4) ** pot)[..., None].astype(np.float32)
def luz_radial(cx, cy, radio, pot=1.6):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt((x - cx) ** 2 + (y - cy) ** 2) / radio
    return np.clip(1 - d, 0, 1) ** pot
def multiplica(img, m):
    np.multiply(img, m, out=img, casting='unsafe') if False else None
    return np.clip(img.astype(np.float32) * m, 0, 255).astype(np.uint8)
_GR = {}
def grano(img, f, fuerza=0.06, n=5):
    if n not in _GR:
        rng = np.random.default_rng(77)
        _GR[n] = [cv2.resize(rng.integers(0, 256, (H // 2, W // 2, 1), dtype=np.uint8), (W, H), interpolation=cv2.INTER_NEAREST) for _ in range(n)]
    g = _GR[n][f % n]
    g3 = cv2.merge([g, g, g])
    return cv2.addWeighted(img, 1.0, g3, fuerza, -fuerza * 127.5)
def camara(img, zoom=1.0, cx=W / 2, cy=H / 2, rot=0.0, dx=0.0, dy=0.0, borde=cv2.BORDER_REPLICATE):
    if abs(zoom - 1) < 1e-4 and not rot and not dx and not dy and cx == W / 2 and cy == H / 2: return img
    hw, hh = W / 2 / zoom, H / 2 / zoom
    cx = clamp(cx, hw, W - hw) if zoom >= 1 else cx; cy = clamp(cy, hh, H - hh) if zoom >= 1 else cy
    M = cv2.getRotationMatrix2D((cx, cy), rot, zoom)
    M[0, 2] += W / 2 - cx + dx; M[1, 2] += H / 2 - cy + dy
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=borde)
def golpe_zoom(t, tiempos, fuerza=0.06, d=0.35):
    z = 0
    for tt in tiempos:
        if tt <= t < tt + d: z += fuerza * (1 - (t - tt) / d) ** 2
    return z

# ------------------------------------------------------------------ pluma (trazo con estilo)
class Pluma:
    def __init__(s, col=(25, 25, 25), w=10, temblor=0.0, hervor=0, seed=1, paso=42):
        s.col, s.w, s.temblor, s.hervor, s.seed, s.paso = col, w, temblor, hervor, seed, paso
        s.b = 0; s.n = 0
    def cuadro(s, f):
        s.b = int(f * s.hervor / FPS) if s.hervor else 0; s.n = 0
    def _sub(s, pts, cerrado=False):
        P = [np.asarray(p, dtype=np.float64) for p in pts]
        if cerrado: P = P + [P[0]]
        out = [P[0]]
        for i in range(len(P) - 1):
            d = np.linalg.norm(P[i + 1] - P[i]); n = max(1, int(d / s.paso))
            for j in range(1, n + 1): out.append(P[i] + (P[i + 1] - P[i]) * j / n)
        return np.array(out)
    def tiembla(s, pts, cerrado=False, amp=None):
        amp = s.temblor if amp is None else amp
        if not amp: return np.asarray(pts, dtype=np.float64)
        A = s._sub(pts, cerrado)
        s.n += 1
        rng = np.random.default_rng(hsh(s.seed, s.b, s.n))
        j = rng.normal(0, amp, A.shape)
        if cerrado: j[-1] = j[0]
        return A + j
    def linea(s, img, a, b, col=None, w=None):
        s.camino(img, [a, b], col, w)
    def camino(s, img, pts, col=None, w=None, cerrado=False):
        if len(pts) < 2: return
        A = s.tiembla(pts, cerrado)
        polilinea(img, A, col or s.col, w or s.w, False if s.temblor else cerrado)
    def curva(s, img, pts, col=None, w=None, n=8):
        s.camino(img, suave(pts, n), col, w)
    def poli(s, img, pts, relleno=None, col=None, w=None, borde=True):
        A = s.tiembla(pts, True)
        if relleno is not None: poli(img, A, relleno)
        if borde: polilinea(img, A, col or s.col, w or s.w, True)
    def circ(s, img, c, r, relleno=None, col=None, w=None, borde=True):
        if not s.temblor:
            if relleno is not None: circ(img, c, r, relleno)
            if borde: circ(img, c, r, col or s.col, w or s.w)
            return
        n = max(14, int(r / 3))
        pts = [(c[0] + r * math.cos(2 * math.pi * i / n), c[1] + r * math.sin(2 * math.pi * i / n)) for i in range(n)]
        s.n += 1; rng = np.random.default_rng(hsh(s.seed, s.b, s.n))
        A = np.array(pts) + rng.normal(0, s.temblor * 0.6, (n, 2))
        A = np.array(suave(list(A) + [A[0]], 4))
        if relleno is not None: poli(img, A, relleno)
        if borde: polilinea(img, A, col or s.col, w or s.w, True)
    def rect(s, img, x0, y0, x1, y1, relleno=None, col=None, w=None, borde=True):
        s.poli(img, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], relleno, col, w, borde)

# ------------------------------------------------------------------ esqueleto de palito
POSE0 = dict(torso=0, cabeza=0, bd=16, ad=8, bi=-16, ai=-8, md=7, pd=3, mi=-7, pi=-3, dy=0)
def vec(a, L):
    r = math.radians(a); return np.array([math.sin(r) * L, math.cos(r) * L])
def mezcla_pose(a, b, k):
    A = {**POSE0, **a}; B = {**POSE0, **b}; k = clamp(k); out = {}
    for key in set(A) | set(B):
        va, vb = A.get(key, B.get(key)), B.get(key, A.get(key))
        out[key] = va + (vb - va) * k if isinstance(va, (int, float)) and isinstance(vb, (int, float)) else (vb if k > 0.5 else va)
    return out
def pose_t(t, claves):
    """claves: [(t, pose), ...] -> pose interpolada con suavizado."""
    if t <= claves[0][0]: return {**POSE0, **claves[0][1]}
    for i in range(len(claves) - 1):
        t0, p0 = claves[i]; t1, p1 = claves[i + 1]
        if t0 <= t < t1: return mezcla_pose(p0, p1, ease((t - t0) / (t1 - t0)))
    return {**POSE0, **claves[-1][1]}
def camina(fase, dir=1, amp=30, brazos=26):
    """Ciclo de caminata. fase en radianes (2π = dos pasos)."""
    def pierna(ph):
        m = amp * math.sin(ph); dobla = 48 * max(0.0, math.cos(ph)) ** 1.3
        return dir * m, dir * (m - dobla)
    md, pd = pierna(fase); mi, pi_ = pierna(fase + math.pi)
    bd = -dir * brazos * math.sin(fase); bi = dir * brazos * math.sin(fase)
    return dict(torso=dir * 4, md=md, pd=pd, mi=mi, pi=pi_, bd=bd, ad=bd + dir * 22, bi=bi, ai=bi + dir * 22)
def ik(hombro, obj, l1, l2, codo=1):
    """Ángulos (brazo, antebrazo) para que la mano llegue a obj."""
    dx, dy = obj[0] - hombro[0], obj[1] - hombro[1]
    d = clamp(math.hypot(dx, dy), abs(l1 - l2) + 1e-3, l1 + l2 - 1e-3)
    base = math.atan2(dx, dy)
    a = math.acos(clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1))
    a1 = base + codo * a
    cx, cy = hombro[0] + l1 * math.sin(a1), hombro[1] + l1 * math.cos(a1)
    hx, hy = hombro[0] + d * math.sin(base), hombro[1] + d * math.cos(base)
    a2 = math.atan2(hx - cx, hy - cy)
    return math.degrees(a1), math.degrees(a2)

class Palito:
    def __init__(s, pluma, esc=1.0, cabeza='aro', relleno=(255, 255, 255), cara=None, manos=True, pies=True, fase=0.0, wcab=None, cabeza_r=60):
        s.pl, s.esc, s.cabeza, s.relleno, s.manos, s.pies, s.fase, s.wcab = pluma, esc, cabeza, relleno, manos, pies, fase, wcab
        s.cara = cara; s.cr = cabeza_r
    def medidas(s):
        e = s.esc
        return dict(Lt=112 * e, Ls=112 * e, T=185 * e, La=92 * e, Lf=88 * e, R=s.cr * e)
    def huesos(s, x, suelo, pose):
        P = {**POSE0, **pose}; m = s.medidas(); Lt, Ls, T, La, Lf, R = m['Lt'], m['Ls'], m['T'], m['La'], m['Lf'], m['R']
        if 'alt' in P: hy = suelo - P['alt'] * s.esc
        else:
            ext = max(math.cos(math.radians(P['md'])) * Lt + math.cos(math.radians(P['pd'])) * Ls,
                      math.cos(math.radians(P['mi'])) * Lt + math.cos(math.radians(P['pi'])) * Ls)
            hy = suelo - ext - P['dy'] * s.esc
        cad = np.array([x, hy], dtype=np.float64); J = dict(cadera=cad, R=R, P=P)
        J['rod_d'] = cad + vec(P['md'], Lt); J['pie_d'] = J['rod_d'] + vec(P['pd'], Ls)
        J['rod_i'] = cad + vec(P['mi'], Lt); J['pie_i'] = J['rod_i'] + vec(P['pi'], Ls)
        tr = math.radians(P['torso']); up = np.array([math.sin(tr), -math.cos(tr)])
        J['cuello'] = cad + up * T; J['hombro'] = cad + up * T * 0.84
        J['codo_d'] = J['hombro'] + vec(P['bd'], La); J['mano_d'] = J['codo_d'] + vec(P['ad'], Lf)
        J['codo_i'] = J['hombro'] + vec(P['bi'], La); J['mano_i'] = J['codo_i'] + vec(P['ai'], Lf)
        hr = math.radians(P['torso'] + P['cabeza'])
        J['cabeza'] = J['cuello'] + np.array([math.sin(hr), -math.cos(hr)]) * R * 0.92
        J['ang_cab'] = P['torso'] + P['cabeza']
        return J
    def apunta(s, x, suelo, pose, obj, lado='d', codo=None):
        """Devuelve pose con el brazo 'lado' llegando a obj (IK)."""
        J = s.huesos(x, suelo, pose); m = s.medidas()
        a1, a2 = ik(J['hombro'], obj, m['La'], m['Lf'], codo if codo is not None else (1 if lado == 'd' else -1))
        q = dict(pose); q['b' + lado] = a1; q['a' + lado] = a2
        return q
    def dibuja(s, img, x, suelo, pose, t=0.0, mira=0.0, boca=0.0, expr='neutral', dir=1, cara=True, J=None, ropa=None):
        pl = s.pl; J = J or s.huesos(x, suelo, pose); R = J['R']; e = s.esc; w = pl.w
        pie = 30 * e
        for lado in ('i', 'd'):
            pts = [J['cadera'], J['rod_' + lado], J['pie_' + lado]]
            if s.pies: pts.append(J['pie_' + lado] + (dir * pie if dir else (pie if lado == 'd' else -pie), 0))
            pl.camino(img, pts)
        pl.camino(img, [J['hombro'], J['codo_i'], J['mano_i']])
        pl.camino(img, [J['cadera'], J['cuello']])
        if ropa: ropa(img, J)
        c = J['cabeza']
        if s.cabeza == 'aro': pl.circ(img, c, R, relleno=s.relleno, w=s.wcab or w)
        else: pl.circ(img, c, R, relleno=pl.col, borde=bool(pl.temblor))
        if cara: s._cara(img, J, t, mira, boca, expr)
        pl.camino(img, [J['hombro'], J['codo_d'], J['mano_d']])
        if s.manos:
            circ(img, J['mano_d'], w * 0.72, pl.col); circ(img, J['mano_i'], w * 0.72, pl.col)
        return J
    def _cara(s, img, J, t, mira, boca, expr):
        R = J['R']; c = J['cabeza']; a = math.radians(J['ang_cab']); ca, sa = math.cos(a), math.sin(a)
        col = s.cara or (s.pl.col if s.cabeza == 'aro' else (255, 255, 255))
        fondo = s.relleno if s.cabeza == 'aro' else s.pl.col
        def L(u, v): return (c[0] + (u * ca - v * sa) * R, c[1] + (u * sa + v * ca) * R)
        mx = 0.26 * mira
        parp = ((t + s.fase) % 3.3) < 0.13
        ro = 0.105 * R
        for sx in (-1, 1):
            ex = L(mx + sx * 0.36, -0.12)
            if expr == 'sorpresa' and not parp:
                circ(img, ex, R * 0.2, (255, 255, 255)); circ(img, ex, R * 0.2, col, max(2, R * 0.05)); circ(img, L(mx + sx * 0.36 + 0.03 * mira, -0.12), ro * 0.9, col if s.cabeza == 'aro' else (0, 0, 0))
            elif parp or expr == 'dormido':
                linea(img, L(mx + sx * 0.36 - 0.13, -0.11), L(mx + sx * 0.36 + 0.13, -0.11), col, max(3, R * 0.07))
            elif expr == 'feliz2':
                polilinea(img, [L(mx + sx * 0.36 - 0.14, -0.06), L(mx + sx * 0.36, -0.2), L(mx + sx * 0.36 + 0.14, -0.06)], col, max(3, R * 0.075))
            else:
                circ(img, ex, ro, col)
            if expr in ('enojo', 'triste', 'sorpresa', 'duda'):
                k = {'enojo': 0.16, 'triste': -0.13, 'sorpresa': 0.0, 'duda': 0.1 if sx > 0 else -0.05}[expr]
                yb = -0.4 if expr != 'sorpresa' else -0.5
                linea(img, L(mx + sx * 0.2, yb + k), L(mx + sx * 0.54, yb - k), col, max(3, R * 0.075))
        my = 0.42
        if expr == 'sorpresa':
            elipse(img, L(mx, my + 0.05), (R * 0.15, R * (0.17 + 0.12 * boca)), col)
        elif boca > 0.1:
            elipse(img, L(mx, my), (R * (0.23 - 0.05 * boca), R * (0.05 + 0.24 * boca)), col, ang=math.degrees(a))
        elif expr in ('feliz', 'feliz2'):
            polilinea(img, [L(mx + 0.3 * math.cos(math.radians(g)), my - 0.12 + 0.2 * math.sin(math.radians(g))) for g in range(15, 166, 15)], col, max(3, R * 0.075))
        elif expr in ('triste', 'enojo'):
            polilinea(img, [L(mx + 0.25 * math.cos(math.radians(g)), my + 0.16 - 0.16 * math.sin(math.radians(g))) for g in range(15, 166, 15)], col, max(3, R * 0.075))
        else:
            linea(img, L(mx - 0.16, my), L(mx + 0.16, my), col, max(3, R * 0.075))

# ------------------------------------------------------------------ subtítulos karaoke
class Karaoke:
    def __init__(s, palabras, fk='round', tam=96, col=(255, 255, 255), hi=(255, 214, 0), borde=9, cborde=(0, 0, 0),
                 y=1480, mayus=True, caja=None, caja_alpha=0.85, hi_caja=None, max_ancho=930, max_pal=3, max_car=15, radio=28, col_hi_txt=None, fin=None):
        s.__dict__.update(locals()); s.P = palabras
        G = []; cur = []; car = 0
        for i, p in enumerate(palabras):
            n = len(p['txt'])
            if cur and (len(cur) >= max_pal or car + n > max_car): G.append(cur); cur = []; car = 0
            cur.append(i); car += n + 1
            if re.search(r'[.,:;?!…]$', p['txt']): G.append(cur); cur = []; car = 0
        if cur: G.append(cur)
        s.G = G
        s.T = [(palabras[g[0]]['t0'] - 0.06, palabras[G[k + 1][0]]['t0'] - 0.06 if k + 1 < len(G) else (fin or palabras[g[-1]]['t1'] + 0.9)) for k, g in enumerate(G)]
    def dibuja(s, img, t):
        for g, (a, b) in zip(s.G, s.T):
            if a <= t < b: break
        else: return
        P = s.P
        txts = [(P[i]['txt'].upper() if s.mayus else P[i]['txt']) for i in g]
        tam = s.tam; sp = [sprite(x, s.fk, tam, s.col, s.borde, s.cborde) for x in txts]
        gap = tam * (0.36 if s.hi_caja is not None else 0.22)
        tot = sum(x.shape[1] for x in sp) + gap * (len(sp) - 1)
        k = min(1.0, s.max_ancho / tot)
        ent = 0.86 + 0.14 * rebote(rampa(t, a, a + 0.14)); al = rampa(t, a, a + 0.07)
        k2 = k * ent
        if s.caja is not None:
            hh = tam * 0.78 * k; ww = tot * k / 2 + tam * 0.35
            capa(img, s.caja_alpha * al, lambda im: rrect(im, W / 2 - ww, s.y - hh, W / 2 + ww, s.y + hh, s.radio, s.caja))
        x = W / 2 - tot * k2 / 2
        for n, i in enumerate(g):
            w = sp[n].shape[1] * k2; cx = x + w / 2; x += w + gap * k2
            act = P[i]['t0'] - 0.03 <= t < (P[i + 1]['t0'] - 0.03 if i + 1 < len(P) else P[i]['t1'] + 0.5)
            if act:
                e = 1.05 + 0.1 * (1 - rampa(t, P[i]['t0'], P[i]['t0'] + 0.18))
                e = max(1.0, min(e, (W - 90) / max(w, 1)))
                if s.hi_caja is not None:
                    hw, hh = w / 2 + tam * 0.1, tam * 0.62 * k
                    rrect(img, cx - hw, s.y - hh, cx + hw, s.y + hh, 16, s.hi_caja)
                pegar(img, sprite(txts[n], s.fk, tam, s.col_hi_txt or s.hi, s.borde, s.cborde), cx, s.y, k2 * e, alpha=al)
            else:
                pegar(img, sp[n], cx, s.y, k2, alpha=al)

# ------------------------------------------------------------------ voz
def _tts(texto, voz, rate, pitch, mp3):
    import edge_tts
    async def go():
        com = edge_tts.Communicate(texto, voz, rate=rate, pitch=pitch, boundary='WordBoundary')
        ws = []
        with open(mp3, 'wb') as fh:
            async for ch in com.stream():
                if ch['type'] == 'audio': fh.write(ch['data'])
                elif ch['type'] == 'WordBoundary': ws.append(dict(t0=ch['offset'] / 1e7, t1=(ch['offset'] + ch['duration']) / 1e7, txt=ch['text']))
        return ws
    return asyncio.run(go())
def leer_wav(p):
    with wave.open(p) as w:
        d = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        if w.getnchannels() == 2: d = d.reshape(-1, 2).mean(1)
    return d
def voz(texto, vozn='es-MX-JorgeNeural', rate=0, pitch=0, objetivo=(8.3, 9.9)):
    """Devuelve (wav mono float, palabras). Ajusta la velocidad para caer en la duración objetivo."""
    for intento in range(3):
        key = hashlib.md5(f'{texto}|{vozn}|{rate}|{pitch}'.encode()).hexdigest()[:12]
        mp3 = f'{TMP}/voz_{key}.mp3'; js = f'{TMP}/voz_{key}.json'; wv = f'{TMP}/voz_{key}.wav'
        if not (os.path.exists(js) and os.path.exists(wv)):
            ws = _tts(texto, vozn, f'{rate:+d}%', f'{pitch:+d}Hz', mp3)
            subprocess.run([FF, '-y', '-loglevel', 'error', '-i', mp3, '-ar', str(SR), '-ac', '1', wv], check=True)
            json.dump(ws, open(js, 'w'), ensure_ascii=False)
        ws = json.load(open(js)); a = leer_wav(wv)
        idx = np.where(np.abs(a) > 0.01)[0]; fin = (idx[-1] / SR + 0.05) if len(idx) else len(a) / SR
        a = a[:int(fin * SR)]
        if objetivo[0] <= fin <= objetivo[1] or intento == 2: break
        medio = (objetivo[0] + objetivo[1]) / 2
        rate = int(round(((1 + rate / 100) * fin / medio - 1) * 100))
    toks = texto.split()
    if len(toks) == len(ws):
        for w_, tk in zip(ws, toks): w_['txt'] = tk
    return a, ws, rate

# ------------------------------------------------------------------ audio sintetizado
def midi(n): return 440.0 * 2 ** ((n - 69) / 12)
def env(n, a=0.01, r=0.1):
    e = np.ones(n, np.float32); na = min(n, max(1, int(a * SR))); nr = min(n, max(1, int(r * SR)))
    e[:na] *= np.linspace(0, 1, na); e[-nr:] *= np.linspace(1, 0, nr); return e
def nota(f, dur, onda='sin', a=0.01, r=0.1, dec=0.0):
    n = int(dur * SR); t = np.arange(n) / SR; ph = 2 * np.pi * f * t
    if onda == 'sin': y = np.sin(ph)
    elif onda == 'tri': y = 2 / np.pi * np.arcsin(np.sin(ph))
    elif onda == 'sq': y = np.sign(np.sin(ph)) * 0.5
    elif onda == 'saw': y = (2 * ((f * t) % 1) - 1) * 0.5
    elif onda == 'pluck': y = np.sin(ph) + 0.45 * np.sin(2 * ph) + 0.2 * np.sin(3 * ph) + 0.08 * np.sin(4 * ph)
    elif onda == 'campana': y = np.sin(ph) + 0.4 * np.sin(2.76 * ph) + 0.2 * np.sin(5.4 * ph)
    elif onda == 'organo': y = np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.3 * np.sin(0.5 * ph)
    elif onda == 'flauta': y = np.sin(ph + 0.3 * np.sin(2 * np.pi * 5 * t)) + 0.15 * np.sin(2 * ph)
    else: y = np.sin(ph)
    y = y.astype(np.float32) * env(n, a, r)
    if dec: y *= np.exp(-t * dec).astype(np.float32)
    return y
def filtro(x, lo=0, hi=0):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); g = np.ones_like(f)
    if lo: g *= 1 / (1 + (lo / np.maximum(f, 1)) ** 4)
    if hi: g *= 1 / (1 + (f / hi) ** 4)
    return np.fft.irfft(X * g, len(x)).astype(np.float32)
def blanco(dur, seed=0): return np.random.default_rng(seed).normal(0, 0.3, int(dur * SR)).astype(np.float32)
def poner(buf, x, t, vol=1.0):
    i = int(t * SR)
    if i >= len(buf) or i < 0: return
    n = min(len(x), len(buf) - i); buf[i:i + n] += x[:n] * vol
def fx(nombre, seed=0, **k):
    if nombre == 'whoosh':
        d = k.get('d', 0.45); n = blanco(d, seed); t = np.linspace(0, 1, len(n))
        return (filtro(n, 400, 2500) * np.sin(np.pi * t) ** 2 * 1.6).astype(np.float32)
    if nombre == 'pop':
        d = 0.09; t = np.arange(int(d * SR)) / SR; f = k.get('f', 520) * np.exp(-t * 14)
        return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 30)).astype(np.float32)
    if nombre == 'ding': return (nota(k.get('f', 1318), 0.9, 'campana', 0.002, 0.3, 5) * 0.6)
    if nombre == 'tic': return nota(k.get('f', 2200), 0.03, 'sin', 0.001, 0.02) * 0.6
    if nombre == 'golpe':
        d = 0.3; t = np.arange(int(d * SR)) / SR; f = k.get('f', 95) * np.exp(-t * 9)
        return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 11) + filtro(blanco(d, seed), 0, 900) * np.exp(-t * 40) * 0.8).astype(np.float32)
    if nombre == 'paso':
        d = 0.08; t = np.arange(int(d * SR)) / SR
        return (filtro(blanco(d, seed), 150, 1200) * np.exp(-t * 55) * 1.5).astype(np.float32)
    if nombre == 'trueno':
        d = 2.2; t = np.arange(int(d * SR)) / SR
        return (filtro(blanco(d, seed), 0, 160) * np.exp(-t * 1.8) * 6 * (0.6 + 0.4 * np.sin(2 * np.pi * 7 * t) ** 2)).astype(np.float32)
    if nombre == 'click':
        d = 0.05; t = np.arange(int(d * SR)) / SR
        return (filtro(blanco(d, seed), 1500, 6000) * np.exp(-t * 90) * 3 + np.sin(2 * np.pi * 180 * t) * np.exp(-t * 60)).astype(np.float32)
    if nombre == 'gota':
        d = 0.12; t = np.arange(int(d * SR)) / SR; f = 700 + 900 * t / d
        return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 28)).astype(np.float32)
    if nombre == 'error':
        return np.concatenate([nota(196, 0.16, 'sq', 0.005, 0.03), nota(147, 0.3, 'sq', 0.005, 0.1)]) * 0.5
    if nombre == 'exito':
        return np.concatenate([nota(659, 0.1, 'tri', 0.005, 0.03), nota(880, 0.1, 'tri', 0.005, 0.03), nota(1318, 0.35, 'tri', 0.005, 0.25)]) * 0.6
    if nombre == 'rasga':
        d = k.get('d', 0.3); t = np.linspace(0, 1, int(d * SR))
        return (filtro(blanco(d, seed), 1800, 7000) * (0.4 + 0.6 * np.random.default_rng(seed).random(len(t))) * np.sin(np.pi * t) * 1.2).astype(np.float32)
    if nombre == 'soplo':
        d = k.get('d', 0.5); t = np.linspace(0, 1, int(d * SR))
        return (filtro(blanco(d, seed), 500, 1800) * np.sin(np.pi * t) ** 1.5 * 1.5).astype(np.float32)
    if nombre == 'estatica':
        d = k.get('d', 0.4); return blanco(d, seed) * env(int(d * SR), 0.005, 0.08) * 1.2
    if nombre == 'muu':
        d = 0.8; t = np.arange(int(d * SR)) / SR; f = 150 - 40 * t / d + 8 * np.sin(2 * np.pi * 5 * t)
        y = 2 * ((np.cumsum(f) / SR) % 1) - 1
        return (filtro(y.astype(np.float32), 100, 900) * env(len(t), 0.08, 0.3) * 0.9).astype(np.float32)
    raise KeyError(nombre)
def ambiente(nombre, dur, seed=3):
    n = int(dur * SR); t = np.arange(n) / SR
    if nombre == 'lluvia': y = filtro(blanco(dur, seed), 900, 7000) * 0.8 + filtro(blanco(dur, seed + 1), 200, 900) * 0.5
    elif nombre == 'fuego':
        rng = np.random.default_rng(seed); y = filtro(blanco(dur, seed), 80, 500) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.7 * t)) * 1.2
        for _ in range(int(dur * 9)):
            i = rng.integers(0, n - 400); L = rng.integers(60, 300)
            y[i:i + L] += rng.normal(0, 0.5, L).astype(np.float32) * np.exp(-np.arange(L) / (L / 4)) * rng.random() * 1.6
    elif nombre == 'viento': y = filtro(blanco(dur, seed), 150, 700) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.23 * t + 1)) * 1.5
    elif nombre == 'grillos':
        y = np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 38 * t) > 0.2) * (np.sin(2 * np.pi * 1.7 * t) > -0.2) * 0.25
        y = y + filtro(blanco(dur, seed), 100, 500) * 0.4
    elif nombre == 'zumbido': y = np.sin(2 * np.pi * 60 * t) * 0.3 + np.sin(2 * np.pi * 120 * t) * 0.15 + blanco(dur, seed) * 0.12
    elif nombre == 'vinilo':
        rng = np.random.default_rng(seed); y = filtro(blanco(dur, seed), 2000, 9000) * 0.25
        for _ in range(int(dur * 6)): y[rng.integers(0, n - 5)] += rng.random() * 1.5
    elif nombre == 'cuarto': y = filtro(blanco(dur, seed), 60, 300) * 0.8
    else: raise KeyError(nombre)
    return (y * env(n, 0.3, 0.5)).astype(np.float32)

MUS = {
    'alegre': dict(bpm=112, acordes=[[60, 64, 67], [67, 71, 74], [69, 72, 76], [65, 69, 72]], pad=0.25, arp=('pluck', [0, 1, 2, 1, 0, 2, 1, 2], 0.5, 12), bajo=[0, 2], kick=[0, 2], hat=[1, 3]),
    'ukelele': dict(bpm=104, acordes=[[60, 64, 67], [65, 69, 72], [67, 71, 74], [60, 64, 67]], pad=0.1, arp=('pluck', [0, 2, 1, 2, 0, 2, 1, 2], 0.6, 12), bajo=[0, 2.5], hat=[1, 3]),
    'tenso': dict(bpm=70, acordes=[[45, 52, 57], [45, 52, 56], [43, 50, 55], [45, 52, 57]], pad=0.55, onda_pad='saw', lp=700, arp=('campana', [0, None, None, 2, None, None, 1, None], 0.3, 12), bajo=[0], kick=[0, 1.5], tom=[3, 3.5]),
    'noir': dict(bpm=84, acordes=[[45, 52, 55, 60], [50, 53, 57, 60], [52, 56, 59, 62], [45, 52, 55, 60]], pad=0.3, lp=1200, arp=('campana', [None, 3, None, 2, None, 1, None, None], 0.22, 12), bajo=[0, 1, 2, 3], brush=True, walk=True),
    'tribal': dict(bpm=96, acordes=[[45, 52], [45, 52], [43, 50], [45, 52]], pad=0.3, lp=900, flauta=[9, 7, 4, 7, 9, 12, 9, 7], tom=[0, 0.75, 1.5, 2, 3, 3.5], kick=[0, 2]),
    'calido': dict(bpm=76, acordes=[[60, 64, 67, 71], [65, 69, 72, 76], [57, 60, 64, 67], [65, 69, 72, 76]], pad=0.45, lp=1500, arp=('campana', [0, None, 2, None, 3, None, 1, None], 0.28, 12), bajo=[0]),
    'antiguo': dict(bpm=88, acordes=[[50, 57, 62], [48, 55, 60], [50, 57, 62], [45, 52, 57]], pad=0.2, lp=1800, arp=('pluck', [0, 2, 1, 2, 0, 1, 2, 1], 0.6, 12), bajo=[0], tom=[0, 2]),
    'chip': dict(bpm=140, acordes=[[60, 64, 67], [65, 69, 72], [67, 71, 74], [60, 64, 67]], pad=0.0, arp=('sq', [0, 1, 2, 1, 0, 1, 2, 1], 0.32, 12), bajo=[0, 1, 2, 3], onda_bajo='sq', kick=[0, 2], hat=[0.5, 1.5, 2.5, 3.5], lp=3500),
    'aventura': dict(bpm=90, acordes=[[38, 45, 50], [38, 45, 50], [36, 43, 48], [38, 45, 53]], pad=0.5, onda_pad='saw', lp=800, tom=[0, 1.5, 2, 3.5], arp=('pluck', [None, None, 0, None, None, 2, None, 1], 0.35, 12), bajo=[0]),
    'meme': dict(bpm=126, acordes=[[48, 52, 55], [53, 57, 60], [55, 59, 62], [48, 52, 55]], pad=0.0, arp=('sq', [None, 0, None, 1, None, 2, None, 1], 0.28, 12), bajo=[0, 1, 2, 3], onda_bajo='saw', kick=[0, 2], hat=[1, 3], lp=2500),
    'datos': dict(bpm=118, acordes=[[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]], pad=0.35, lp=2200, arp=('tri', [0, 1, 2, 1, 0, 1, 2, 1], 0.35, 12), bajo=[0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5], kick=[0, 1, 2, 3], hat=[0.5, 1.5, 2.5, 3.5]),
    'minimo': dict(bpm=72, acordes=[[60, 67, 76], [57, 64, 72], [53, 60, 69], [55, 62, 71]], pad=0.15, lp=2500, arp=('campana', [0, None, 1, None, 2, None, 1, None], 0.4, 0), bajo=[0]),
}
def musica(dur, modo):
    c = MUS[modo]; n = int(dur * SR); b = np.zeros(n + SR * 4, np.float32); beat = 60 / c['bpm']; bar = 4 * beat
    nb = int(dur / bar) + 1; rng = np.random.default_rng(5)
    for i in range(nb):
        ac = c['acordes'][i % len(c['acordes'])]; t0 = i * bar
        if c.get('pad'):
            for m in ac: poner(b, nota(midi(m), bar * 1.08, c.get('onda_pad', 'tri'), 0.35, 0.5), t0, c['pad'] * 0.3)
        if c.get('arp'):
            onda, pat, vol, octv = c['arp']
            for j, ix in enumerate(pat):
                if ix is None: continue
                m = ac[ix % len(ac)] + octv
                poner(b, nota(midi(m), beat * (1.6 if onda in ('pluck', 'campana') else 0.45), onda, 0.004, 0.08, 6 if onda in ('pluck', 'campana') else 0), t0 + j * beat / 2, vol * 0.5)
        for j, pos in enumerate(c.get('bajo', [])):
            m = ac[0] - 12
            if c.get('walk'): m += [0, 3, 5, 7][j % 4]
            poner(b, nota(midi(m), beat * 0.9, c.get('onda_bajo', 'tri'), 0.01, 0.12, 2) + nota(midi(m), beat * 0.9, 'sin', 0.01, 0.12, 2), t0 + pos * beat, 0.42)
        for pos in c.get('kick', []): poner(b, fx('golpe', f=85), t0 + pos * beat, 0.7)
        for pos in c.get('hat', []): poner(b, filtro(blanco(0.05, i), 5000, 0) * env(int(0.05 * SR), 0.001, 0.04), t0 + pos * beat, 0.5)
        for pos in c.get('tom', []): poner(b, fx('golpe', f=140 if int(pos * 2) % 2 else 110), t0 + pos * beat, 0.6)
        if c.get('brush'):
            for pos in (0, 1, 2, 3, 2.66): poner(b, filtro(blanco(0.16, i + int(pos * 10)), 2500, 8000) * env(int(0.16 * SR), 0.03, 0.1), t0 + pos * beat, 0.35)
        if c.get('flauta'):
            fl = c['flauta']
            for j in range(2):
                m = 69 + fl[(i * 2 + j) % len(fl)]
                poner(b, nota(midi(m), beat * 1.9, 'flauta', 0.12, 0.3), t0 + j * 2 * beat, 0.22)
    b = b[:n]
    if c.get('lp'): b = filtro(b, 0, c['lp'])
    return b * env(n, 0.25, 0.9)

# ------------------------------------------------------------------ contexto y render
class Ctx:
    def __init__(s, palabras, dur, voz_wav, lead):
        s.P, s.dur, s.lead = palabras, dur, lead; s.f = 0; s.t = 0.0
        n = int(dur * FPS) + 2; e = np.zeros(n, np.float32); hop = SR // FPS
        for i in range(n):
            a = int((i / FPS - lead) * SR)
            if a < 0 or a >= len(voz_wav): continue
            e[i] = np.sqrt(np.mean(voz_wav[a:a + hop] ** 2) + 1e-9)
        e = e / (np.percentile(e[e > 0.001], 90) + 1e-6) if (e > 0.001).any() else e
        s.env = np.clip(e, 0, 1.2)
    def w(s, pref, n=1, d=0.0):
        k = norm(pref); c = 0
        for p in s.P:
            if norm(p['txt']).startswith(k):
                c += 1
                if c == n: return p['t0'] + d
        raise KeyError(f'palabra no encontrada: {pref} #{n}  ({[p["txt"] for p in s.P]})')
    def boca(s, t):
        i = int(t * FPS)
        if i < 0 or i >= len(s.env) - 1: return 0.0
        v = 0.5 * s.env[i] + 0.3 * s.env[max(0, i - 1)] + 0.2 * s.env[i + 1]
        return clamp(v * 1.05) if v > 0.12 else 0.0

def prepara(E):
    """E: módulo/objeto de estilo con TEXTO, VOZ, RATE, PITCH. Devuelve Ctx."""
    lead = 0.3
    a, ws, rate = voz(E.TEXTO, E.VOZ, getattr(E, 'RATE', 0), getattr(E, 'PITCH', 0))
    for w_ in ws: w_['t0'] += lead; w_['t1'] += lead
    dur = clamp(lead + len(a) / SR + 0.75, 9.2, 10.9)
    dur = round(dur * FPS) / FPS
    K = Ctx(ws, dur, a, lead); K.voz = a; K.rate = rate
    return K

def mezcla_audio(E, K, wav_out):
    n = int(K.dur * SR); v = np.zeros(n, np.float32); poner(v, K.voz, K.lead)
    v = v / (np.abs(v).max() + 1e-6) * 0.85
    rv = np.sqrt(np.mean(K.voz ** 2)) / (np.abs(K.voz).max() + 1e-6) * 0.85
    m = musica(K.dur, E.MUSICA); m = m / (np.sqrt(np.mean(m ** 2)) + 1e-6) * rv * getattr(E, 'VOL_MUSICA', 0.2)
    s = np.zeros(n, np.float32)
    amb, ev = E.sonido(K) if hasattr(E, 'sonido') else ([], [])
    for am in amb:
        nombre, vol = am[:2]
        x = ambiente(nombre, K.dur); x = x / (np.sqrt(np.mean(x ** 2)) + 1e-6) * rv * vol; x = x[:n]
        if len(am) > 2:
            tt = np.arange(n) / SR; x = x * np.clip((tt - am[2]) / 0.4, 0, 1) * np.clip((am[3] - tt) / 0.4, 0, 1)
        s[:len(x)] += x
    for i, e in enumerate(ev):
        t, nombre, vol = e[:3]; kw = e[3] if len(e) > 3 else {}
        x = fx(nombre, seed=i, **kw); x = x / (np.abs(x).max() + 1e-6)
        poner(s, x, t, vol * 0.35)
    mix = v + m + s
    mix = np.tanh(mix * 1.0)
    st = np.stack([mix, mix], 1)
    with wave.open(wav_out, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(st, -1, 1) * 32767).astype(np.int16).tobytes())

def render(num, nombre, E, fotos=None):
    os.makedirs(TMP, exist_ok=True)
    K = prepara(E)
    print(f'[{num}] dur={K.dur:.2f}s rate={K.rate} palabras:', ' '.join(f"{p['txt']}@{p['t0']:.2f}" for p in K.P), flush=True)
    E.inicio(K)
    if fotos is not None:
        ims = []
        for t in fotos:
            K.t = t; K.f = int(t * FPS); ims.append(E.cuadro(K, t))
        hoja = np.concatenate([cv2.resize(i, (W // 3, H // 3), interpolation=cv2.INTER_AREA) for i in ims], 1)
        p = f'{TMP}/fotos_{num}.jpg'; Image.fromarray(hoja).save(p, quality=88); print('fotos ->', p); return p
    wav = f'{TMP}/mix_{num}.wav'; mezcla_audio(E, K, wav)
    vid = f'{TMP}/vid_{num}.mp4'
    pr = subprocess.Popen([FF, '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-threads', '4', vid], stdin=subprocess.PIPE)
    N = int(round(K.dur * FPS))
    for f in range(N):
        K.f = f; K.t = f / FPS
        im = E.cuadro(K, K.t)
        pr.stdin.write(np.ascontiguousarray(im, dtype=np.uint8).tobytes())
    pr.stdin.close(); pr.wait()
    # loudnorm en dos pasadas
    r = subprocess.run([FF, '-hide_banner', '-i', wav, '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    j = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
    af = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:"
          f"measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
    out = f'{OUT}/{num} {nombre}.mp4'
    subprocess.run([FF, '-y', '-loglevel', 'error', '-i', vid, '-i', wav, '-af', af, '-ar', '48000', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
                    '-t', f'{K.dur:.3f}', '-movflags', '+faststart', out], check=True)
    print('OK ->', out, flush=True)
    return out
