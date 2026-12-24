"""Motor 2D de monitos de palitos para Shorts verticales (1080x1920, 30 fps).

Uso:  python palitos.py NN                    (muestra de 10 s del estilo NN, 01-15)
      python palitos.py ruta/mi_video.py       (un video propio hecho a partir de un estilo)
      SOLO="1.5,4.2" python palitos.py NN      (sólo fotos de prueba en esos segundos, sin video)
Video terminado -> <carpeta de trabajo>/listos/ ; temporales -> <carpeta de trabajo>/trabajo/estilos_2d/
(la carpeta de trabajo es ~/VideosAnimados o la variable VIDEOS_ANIMADOS; ver ../ajustes.py)
Cada estilo vive en estilos/eNN.py y define:
  CFG = dict(num, nombre, voz, rate, pitch, texto, sub=dict(...))
        opcionales: max_voz (s de voz permitidos, 9.6 por defecto: si la voz dura más se acelera),
                    max_dur (duración máxima del video), lead, tail, min_dur
  setup(ctx)            -> precalcula fondos/texturas
  frame(ctx, t)         -> devuelve (canvas 2x PIL RGB, cam) ; cam=(zoom, cx, cy) en coords 1x
  post(ctx, t, img)     -> opcional, efectos sobre el cuadro 1x antes de subtítulos
  audio(ctx)            -> (musica np.array, [(t, sonido np.array, gain), ...])
"""
import asyncio, importlib, importlib.util, json, math, os, random, re, subprocess, sys, unicodedata
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import imageio_ffmpeg

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.dirname(AQUI))
import ajustes
ajustes.parchear_fuentes()

FF = imageio_ffmpeg.get_ffmpeg_exe()
W, H, FPS, SS = ajustes.W, ajustes.H, 30, 2
SR = 44100
SALIDA = ajustes.LISTOS
TMP = os.path.join(ajustes.TRABAJO, "estilos_2d")
SUP = "/System/Library/Fonts/Supplemental/"
FONTS = {
    "arialblack": SUP + "Arial Black.ttf", "rounded": SUP + "Arial Rounded Bold.ttf",
    "impact": SUP + "Impact.ttf", "chalk": SUP + "Chalkduster.ttf",
    "marker": "/System/Library/Fonts/MarkerFelt.ttc", "noteworthy": "/System/Library/Fonts/Noteworthy.ttc",
    "bradley": SUP + "Bradley Hand Bold.ttf", "georgia_b": SUP + "Georgia Bold.ttf",
    "georgia_i": SUP + "Georgia Italic.ttf", "times_b": SUP + "Times New Roman Bold.ttf",
    "courier_b": SUP + "Courier New Bold.ttf", "futura": SUP + "Futura.ttc",
    "copperplate": SUP + "Copperplate.ttc", "papyrus": SUP + "Papyrus.ttc",
    "trattatello": SUP + "Trattatello.ttf", "herculanum": SUP + "Herculanum.ttf",
    "rockwell": SUP + "Rockwell.ttc", "typewriter": SUP + "AmericanTypewriter.ttc",
    "chalkboard": SUP + "ChalkboardSE.ttc", "avenir": "/System/Library/Fonts/Avenir Next.ttc",
    "silom": SUP + "Silom.ttf", "helvb": "/System/Library/Fonts/HelveticaNeue.ttc",
}
_fcache = {}


def font(name, size, index=0):
    size = max(1, int(size))
    k = (name, size, index)
    if k not in _fcache:
        _fcache[k] = ImageFont.truetype(FONTS.get(name, name), int(size), index=index)
    return _fcache[k]


# ---------------------------------------------------------------- utilidades
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def lerp(a, b, k):
    return a + (b - a) * k


def smooth(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def ramp(t, t0, d):
    """0->1 suave entre t0 y t0+d"""
    return smooth((t - t0) / d) if d > 0 else float(t >= t0)


def back(x, s=1.70158):
    x = clamp(x) - 1
    return x * x * ((s + 1) * x + s) + 1


def pop(t, t0, d=0.35):
    return back((t - t0) / d) if t >= t0 else 0.0


def elastic(x):
    x = clamp(x)
    if x in (0, 1):
        return x
    return 2 ** (-10 * x) * math.sin((x * 10 - 0.75) * (2 * math.pi / 3)) + 1


def mix(c1, c2, k):
    return tuple(int(lerp(a, b, k)) for a, b in zip(c1, c2))


def hexc(h, a=None):
    h = h.lstrip("#")
    c = tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    return c + (a,) if a is not None else c


def noise2d(w, h, scale, seed=0, octaves=4):
    """ruido de valor fractal en [0,1], tamaño (h,w)"""
    import cv2
    rng = np.random.default_rng(seed)
    out = np.zeros((h, w), np.float32)
    amp, tot = 1.0, 0.0
    s = scale
    for _ in range(octaves):
        gw, gh = max(2, int(w / s) + 2), max(2, int(h / s) + 2)
        g = rng.random((gh, gw)).astype(np.float32)
        up = cv2.resize(g, (int(gw * s), int(gh * s)), interpolation=cv2.INTER_CUBIC)[:h, :w]
        out += up * amp
        tot += amp
        amp *= 0.5
        s /= 2
    out /= tot
    out -= out.min()
    out /= max(1e-6, out.max())
    return out


# ---------------------------------------------------------------- lápiz con escala 2x
class Pen:
    """Dibuja con coordenadas 1x sobre una imagen a escala ss. wob = temblor de línea (px 1x)."""

    def __init__(self, img, ss=SS, ox=0.0, oy=0.0, wob=0.0, seed=0):
        self.img, self.ss, self.ox, self.oy = img, ss, ox, oy
        self.d = ImageDraw.Draw(img, "RGBA" if img.mode in ("RGB", "RGBA") else None)
        self.wob, self.seed = wob, seed

    def P(self, x, y):
        return ((x + self.ox) * self.ss, (y + self.oy) * self.ss)

    def _wobble(self, pts, closed=False):
        if self.wob <= 0:
            return pts
        out = []
        rnd = random.Random(self.seed * 7919 + int(sum(p[0] * 3 + p[1] for p in pts[:3])))
        n = len(pts)
        segs = n if closed else n - 1
        for i in range(segs):
            (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % n]
            L = math.hypot(x1 - x0, y1 - y0)
            k = max(1, int(L / 18))
            for j in range(k):
                u = j / k
                ox = rnd.uniform(-1, 1) * self.wob if (i or j) else rnd.uniform(-.5, .5) * self.wob
                out.append((lerp(x0, x1, u) + ox, lerp(y0, y1, u) + rnd.uniform(-1, 1) * self.wob))
        if not closed:
            out.append((pts[-1][0] + rnd.uniform(-.5, .5) * self.wob, pts[-1][1] + rnd.uniform(-.5, .5) * self.wob))
        return out

    def line(self, pts, w, col, cap=True):
        pts = self._wobble([tuple(p) for p in pts])
        sp = [self.P(*p) for p in pts]
        ww = max(1, int(round(w * self.ss)))
        if len(sp) >= 2:
            self.d.line(sp, fill=col, width=ww, joint="curve")
        if cap:
            r = w * self.ss / 2
            for (x, y) in (sp[0], sp[-1]):
                self.d.ellipse((x - r, y - r, x + r, y + r), fill=col)

    def poly(self, pts, fill=None, outline=None, w=0):
        pts = self._wobble([tuple(p) for p in pts], closed=True)
        sp = [self.P(*p) for p in pts]
        if fill is not None:
            self.d.polygon(sp, fill=fill)
        if outline is not None and w > 0:
            self.line(pts + [pts[0]], w, outline, cap=False) if self.wob <= 0 else \
                self.d.line(sp + [sp[0]], fill=outline, width=max(1, int(w * self.ss)), joint="curve")

    def circle(self, x, y, r, fill=None, outline=None, w=0):
        self.ellipse(x - r, y - r, x + r, y + r, fill, outline, w)

    def ellipse(self, x0, y0, x1, y1, fill=None, outline=None, w=0):
        if self.wob > 0:
            cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2
            n = max(12, int((rx + ry) / 6))
            pts = [(cx + rx * math.cos(2 * math.pi * i / n), cy + ry * math.sin(2 * math.pi * i / n)) for i in range(n)]
            self.poly(pts, fill=fill, outline=outline, w=w)
            return
        a, b = self.P(x0, y0), self.P(x1, y1)
        self.d.ellipse((a[0], a[1], b[0], b[1]), fill=fill, outline=outline,
                       width=max(0, int(round(w * self.ss))) if outline else 0)

    def rect(self, x0, y0, x1, y1, fill=None, outline=None, w=0, r=0):
        x0, x1 = min(x0, x1), max(x0, x1)
        y0, y1 = min(y0, y1), max(y0, y1)
        r = min(r, (x1 - x0) / 2, (y1 - y0) / 2)
        if self.wob > 0:
            self.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill, outline, w)
            return
        a, b = self.P(x0, y0), self.P(x1, y1)
        ww = max(0, int(round(w * self.ss))) if outline else 0
        if r > 0:
            self.d.rounded_rectangle((a[0], a[1], b[0], b[1]), radius=r * self.ss, fill=fill, outline=outline, width=ww)
        else:
            self.d.rectangle((a[0], a[1], b[0], b[1]), fill=fill, outline=outline, width=ww)

    def arc(self, cx, cy, r, a0, a1, w, col):
        """arco en grados (0 = derecha, sentido horario de pantalla)"""
        n = max(6, int(abs(a1 - a0) / 8))
        pts = [(cx + r * math.cos(math.radians(lerp(a0, a1, i / n))), cy + r * math.sin(math.radians(lerp(a0, a1, i / n))))
               for i in range(n + 1)]
        self.line(pts, w, col)

    def text(self, x, y, s, fnt_name, size, fill, anchor="mm", stroke=0, stroke_fill=None, index=0, spacing=0):
        f = font(fnt_name, size * self.ss, index)
        self.d.text(self.P(x, y), s, font=f, fill=fill, anchor=anchor, stroke_width=int(stroke * self.ss),
                    stroke_fill=stroke_fill, spacing=spacing)

    def textsize(self, s, fnt_name, size, index=0):
        f = font(fnt_name, size, index)
        b = f.getbbox(s)
        return b[2] - b[0], b[3] - b[1]


def canvas(col=(255, 255, 255)):
    return Image.new("RGB", (W * SS, H * SS), col)


def shadow(img, draw_fn, dx=10, dy=14, blur=10, alpha=0.35, col=(0, 0, 0)):
    """dibuja una sombra difusa: draw_fn(pen, color) se llama sobre una máscara a 1/4 de resolución"""
    q = 0.5
    m = Image.new("L", (int(W * q), int(H * q)), 0)
    pen = Pen(m, q, ox=dx, oy=dy)
    draw_fn(pen, 255)
    if blur:
        m = m.filter(ImageFilter.GaussianBlur(blur * q))
    m = m.resize(img.size, Image.BILINEAR).point(lambda v: int(v * alpha))
    img.paste(col, (0, 0), m)


# ---------------------------------------------------------------- monito de palitos
PROP = dict(head=0.115, neck=0.04, torso=0.30, upper=0.165, fore=0.155, thigh=0.215, shin=0.215)
BASE = dict(lean=0, head=0, la=-14, le=0, ra=14, re=0, lt=-7, lk=0, rt=7, rk=0)


def pose(**kw):
    p = dict(BASE)
    p.update(kw)
    return p


def blend(p1, p2, k):
    return {key: lerp(p1.get(key, 0), p2.get(key, 0), k) for key in BASE}


def walk(phase, amp=1.0):
    """pose de caminata de perfil (mirando a la derecha); phase en ciclos"""
    s = math.sin(2 * math.pi * phase)
    c = math.cos(2 * math.pi * phase)
    th1, th2 = 26 * s * amp, -26 * s * amp
    k1 = -max(0, -c) * 38 * amp - 6
    k2 = -max(0, c) * 38 * amp - 6
    return pose(lean=4 * amp, la=-24 * s * amp, le=18, ra=24 * s * amp, re=18, lt=th1, lk=k1, rt=th2, rk=k2)


def walk_bob(phase, amp=1.0):
    return -abs(math.cos(2 * math.pi * phase)) * 0.025 * amp


GESTOS = {
    "parado": pose(),
    "saluda": pose(ra=112, re=48, la=-12),
    "señala": pose(ra=100, re=0, la=-12, head=4),
    "señala_arriba": pose(ra=128, re=12, la=-14, head=-12),
    "piensa": pose(ra=30, re=-150, la=-30, le=60, head=8),
    "brazos_arriba": pose(la=-130, le=-25, ra=130, re=25, head=-6),
    "encoge": pose(la=-70, le=-110, ra=70, re=110, head=6),
    "manos_cadera": pose(la=-40, le=100, ra=40, re=-100),
    "explica": pose(la=-40, le=-60, ra=55, re=70),
    "susto": pose(la=-120, le=-40, ra=120, re=40, lean=-6, lt=-16, rt=16),
    "carga": pose(la=60, le=-80, ra=70, re=-80, lean=6),
    "cruzado": pose(la=40, le=-110, ra=-40, re=110),
    "festeja": pose(la=-128, le=-25, ra=128, re=25, lt=-14, rt=14),
    "agachado": pose(lean=25, la=50, le=0, ra=60, re=-10, lt=45, lk=-90, rt=35, rk=-80),
    "sentado": pose(lt=80, lk=-85, rt=75, rk=-80, la=30, le=-50, ra=40, re=-60),
}


class Figura:
    """Monito de palitos. estilo: dict(col, w, head_fill, face, eye, cheek, wob, outline, ow, hat, ...)"""

    def __init__(self, estilo=None):
        e = dict(col=(20, 20, 20), w=0.03, head_fill=(255, 255, 255), face=(20, 20, 20), eye="dot",
                 cheek=None, outline=None, ow=0.0, brows=False, nose=False, hand=0.0, foot=0.0)
        e.update(estilo or {})
        self.e = e

    def joints(self, x, y, s, p, facing=1):
        """x,y = cadera (1x); s = altura total en px; devuelve dict de puntos"""
        f = facing if facing else 1

        def go(o, ang, L):
            a = math.radians(ang)
            return (o[0] + math.sin(a) * L * s * f, o[1] + math.cos(a) * L * s)

        J = {"hip": (x, y)}
        J["neck"] = go(J["hip"], 180 + p["lean"], PROP["torso"])
        J["sh"] = go(J["neck"], p["lean"], 0.025)
        J["head"] = go(J["neck"], 180 + p["lean"] + p["head"], PROP["neck"] + PROP["head"])
        J["lel"] = go(J["sh"], p["la"] + p["lean"], PROP["upper"])
        J["lha"] = go(J["lel"], p["la"] + p["le"] + p["lean"], PROP["fore"])
        J["rel"] = go(J["sh"], p["ra"] + p["lean"], PROP["upper"])
        J["rha"] = go(J["rel"], p["ra"] + p["re"] + p["lean"], PROP["fore"])
        J["lkn"] = go(J["hip"], p["lt"], PROP["thigh"])
        J["lft"] = go(J["lkn"], p["lt"] + p["lk"], PROP["shin"])
        J["rkn"] = go(J["hip"], p["rt"], PROP["thigh"])
        J["rft"] = go(J["rkn"], p["rt"] + p["rk"], PROP["shin"])
        return J

    def draw(self, pen, x, y, s, p, facing=1, mouth=0.0, blink=0.0, expr="neutral", col=None, look=0.0,
             only_mask=False, extra=None):
        e = self.e
        c = col if col is not None else e["col"]
        w = e["w"] * s
        J = self.joints(x, y, s, p, facing)
        hr = PROP["head"] * s
        limbs = [("hip", "lkn", "lft"), ("hip", "rkn", "rft"), ("hip", "neck"), ("sh", "lel", "lha"), ("sh", "rel", "rha")]
        if e["outline"] is not None and not only_mask:
            for L in limbs:
                pen.line([J[k] for k in L], w + e["ow"] * s * 2, e["outline"])
            pen.circle(*J["head"], hr + e["ow"] * s, fill=e["outline"])
        for L in limbs:
            pen.line([J[k] for k in L], w, c)
        if e["hand"]:
            for k in ("lha", "rha"):
                pen.circle(*J[k], e["hand"] * s, fill=c)
        if e["foot"]:
            ff = facing if facing else 1
            for k in ("lft", "rft"):
                fx, fy = J[k]
                pen.line([(fx - 0.01 * s * ff, fy), (fx + e["foot"] * s * ff, fy)], w, c)
        hx, hy = J["head"]
        if only_mask:
            pen.circle(hx, hy, hr + w / 2, fill=c)
            return J
        hf = e["head_fill"]
        pen.circle(hx, hy, hr, fill=hf, outline=c, w=w)
        if extra:
            extra(pen, J, s, facing)
        # cara
        fc = e["face"]
        dx = (0.32 * hr * facing) + look * hr * 0.15
        ex = 0.36 * hr
        er = max(2.0, 0.085 * s * 0.12 * 9 * 0.1 * 10) * 0.9
        er = 0.13 * hr
        eyes = [(hx + dx - ex * 0.9, hy - 0.12 * hr), (hx + dx + ex * 0.9, hy - 0.12 * hr)]
        if facing:
            eyes = [(hx + dx - ex * 0.55, hy - 0.12 * hr), (hx + dx + ex * 0.75, hy - 0.12 * hr)]
        for (ex_, ey_) in eyes:
            if expr == "feliz" and blink < 0.5:
                pen.arc(ex_, ey_ + er * 0.6, er * 1.2, 200, 340, max(1.5, w * 0.5), fc)
            elif blink > 0.5:
                pen.line([(ex_ - er * 1.1, ey_), (ex_ + er * 1.1, ey_)], max(1.5, w * 0.45), fc)
            else:
                k = 1.6 if expr == "susto" else 1.0
                if e["eye"] == "oval":
                    pen.ellipse(ex_ - er * 0.8 * k, ey_ - er * 1.4 * k, ex_ + er * 0.8 * k, ey_ + er * 1.4 * k, fill=fc)
                else:
                    pen.circle(ex_, ey_, er * k, fill=fc)
        if e["brows"] or expr in ("enojo", "preocupa"):
            for i, (ex_, ey_) in enumerate(eyes):
                sgn = -1 if i == 0 else 1
                tilt = {"enojo": 0.45, "preocupa": -0.45}.get(expr, 0.0) * sgn
                by = ey_ - er * 2.6
                pen.line([(ex_ - er * 1.3, by - tilt * er * 1.5), (ex_ + er * 1.3, by + tilt * er * 1.5)], max(1.5, w * 0.4), fc)
        if e["cheek"]:
            for (ex_, ey_) in eyes:
                pen.ellipse(ex_ - er * 1.5, ey_ + er * 2.0, ex_ + er * 1.5, ey_ + er * 3.0, fill=e["cheek"])
        mx, my = hx + dx * 0.9, hy + 0.42 * hr
        mw = 0.34 * hr
        if e.get("nomouth"):
            return J
        if expr == "susto":
            pen.ellipse(mx - mw * 0.45, my - mw * 0.5, mx + mw * 0.45, my + mw * 0.7, fill=fc)
        elif mouth > 0.08:
            o = clamp(mouth) * 0.55 * hr
            pen.ellipse(mx - mw * 0.75, my - o * 0.35, mx + mw * 0.75, my + o * 0.85, fill=fc)
        elif expr in ("feliz", "neutral"):
            pen.arc(mx, my - mw * 0.55, mw, 30, 150, max(1.5, w * 0.45), fc)
        elif expr in ("triste", "preocupa"):
            pen.arc(mx, my + mw * 0.75, mw * 0.8, 210, 330, max(1.5, w * 0.45), fc)
        else:
            pen.line([(mx - mw * 0.6, my), (mx + mw * 0.6, my)], max(1.5, w * 0.45), fc)
        return J


def blink_at(t, seed=0, every=2.7):
    """0..1 cierre de ojos, parpadeos pseudo-aleatorios"""
    rnd = random.Random(seed)
    tt = 0.6 + rnd.random()
    while tt < t + 1:
        if abs(t - tt) < 0.07:
            return 1.0
        tt += every * (0.6 + rnd.random() * 0.8)
    return 0.0


# ---------------------------------------------------------------- voz y tiempos
def _norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(ch for ch in s if ch.isalnum() and unicodedata.category(ch) != "Mn")


async def _tts(text, voice, rate, pitch, mp3):
    com = __import__("edge_tts").Communicate(text, voice, rate=rate, pitch=pitch, boundary="WordBoundary")
    bounds = []
    with open(mp3, "wb") as fh:
        async for ch in com.stream():
            if ch["type"] == "audio":
                fh.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                bounds.append((ch["offset"] / 1e7, ch["duration"] / 1e7, ch["text"]))
    return bounds


def tts(text, voice, rate, pitch, base):
    wav = base + ".wav"
    if ajustes.usar_mi_voz():   # tu voz clonada (OmniVoice); el "rate" se traduce a velocidad
        try:
            vel = 1 + int(str(rate).replace("%", "")) / 100
        except ValueError:
            vel = 1.0
        bounds = ajustes.voz_clonada(text, base + "_mia.wav", velocidad=max(0.8, min(1.3, vel)))
        bounds = [(b0, d, tx) for (tx, b0, d) in bounds]
        src = base + "_mia.wav"
    else:                       # voz gratuita (edge-tts, necesita internet)
        src = base + ".mp3"
        for intento in range(5):
            try:
                bounds = asyncio.run(_tts(text, voice, rate, pitch, src))
                break
            except Exception as e:  # a veces el servicio no responde: se reintenta
                print("edge-tts reintento", intento + 1, e)
                import time
                time.sleep(2 + 2 * intento)
        else:
            raise SystemExit("edge-tts no respondió. Revisa tu internet o actualiza:  pip install -U edge-tts")
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", src, "-ac", "1", "-ar", str(SR), "-f", "f32le", wav], check=True)
    a = np.fromfile(wav, np.float32)
    # recorta silencio inicial / final
    thr = 0.01 * np.abs(a).max()
    idx = np.where(np.abs(a) > thr)[0]
    s0 = max(0, idx[0] - int(0.02 * SR))
    s1 = min(len(a), idx[-1] + int(0.08 * SR))
    off = s0 / SR
    a = a[s0:s1]
    bounds = [(b0 - off, d, tx) for (b0, d, tx) in bounds]
    tokens = text.split()
    words = []
    bi = 0
    for tok in tokens:
        nt = _norm(tok)
        if not nt:
            continue
        acc, t0, t1 = "", None, None
        while bi < len(bounds) and len(acc) < len(nt):
            b0, d, tx = bounds[bi]
            if t0 is None:
                t0 = b0
            t1 = b0 + d
            acc += _norm(tx)
            bi += 1
        if t0 is None:
            t0 = t1 = words[-1]["t1"] if words else 0
        words.append(dict(w=tok, t0=t0, t1=t1))
    return a, words


def envelope(a, n_frames, lead):
    hop = SR // FPS
    env = np.zeros(n_frames, np.float32)
    for i in range(n_frames):
        s = int((i / FPS - lead) * SR)
        if s < 0 or s >= len(a):
            continue
        seg = a[s:s + hop]
        env[i] = np.sqrt(np.mean(seg ** 2)) if len(seg) else 0
    if env.max() > 0:
        env /= np.percentile(env[env > 0], 90) + 1e-6
    env = np.clip(env, 0, 1.2)
    sm = np.copy(env)
    for i in range(1, len(sm)):
        sm[i] = max(env[i], sm[i - 1] * 0.55)
    return sm


# ---------------------------------------------------------------- sonido sintetizado
def fft_filter(x, lo=None, hi=None):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    m = np.ones_like(f)
    if lo:
        m *= 1 / (1 + (lo / np.maximum(f, 1)) ** 4)
    if hi:
        m *= 1 / (1 + (f / hi) ** 4)
    return np.fft.irfft(X * m, len(x)).astype(np.float32)


def adsr(n, a=0.01, r=0.2):
    e = np.ones(n, np.float32)
    na, nr = min(n, int(a * SR)), min(n, int(r * SR))
    if na:
        e[:na] = np.linspace(0, 1, na)
    if nr:
        e[-nr:] *= np.linspace(1, 0, nr)
    return e


def tone(freq, dur, kind="sine", decay=None, vol=1.0):
    n = int(round(dur * SR)) if np.isscalar(freq) else len(freq)
    t = np.arange(n) / SR
    ph = 2 * np.pi * freq * t if np.isscalar(freq) else 2 * np.pi * np.cumsum(freq) / SR
    if kind == "sine":
        x = np.sin(ph)
    elif kind == "tri":
        x = 2 / np.pi * np.arcsin(np.sin(ph))
    elif kind == "saw":
        x = sum(np.sin(ph * k) / k for k in range(1, 12)) * 0.6
    elif kind == "square":
        x = sum(np.sin(ph * k) / k for k in range(1, 12, 2)) * 0.8
    x = x.astype(np.float32)
    if decay:
        x *= np.exp(-t / decay).astype(np.float32)
    return x * vol * adsr(n, 0.004, min(0.05, dur / 3))


def noise(dur, seed=0):
    return np.random.default_rng(seed).standard_normal(int(round(dur * SR))).astype(np.float32)


def sfx(name, dur=None, seed=0):
    if name == "whoosh":
        d = dur or 0.45
        n = noise(d, seed)
        t = np.linspace(0, 1, len(n))
        env = np.sin(np.pi * t) ** 2
        x = fft_filter(n, 400, 3000) * env
        return x / (np.abs(x).max() + 1e-6) * 0.7
    if name == "pop":
        d = dur or 0.12
        n = int(d * SR)
        f = np.linspace(900, 300, n)
        return tone(f, d, "sine", decay=0.04) * 0.9
    if name == "click":
        x = fft_filter(noise(0.03, seed), 1500, None) * np.exp(-np.arange(int(0.03 * SR)) / (0.004 * SR))
        return x / (np.abs(x).max() + 1e-6) * 0.6
    if name == "tick":
        return tone(2200, 0.05, "sine", decay=0.012) * 0.6
    if name == "ding":
        d = dur or 1.2
        return (tone(1318, d, "sine", 0.5) + 0.5 * tone(2637, d, "sine", 0.25) + 0.25 * tone(3950, d, "sine", 0.12)) * 0.5
    if name == "boom":
        d = dur or 1.2
        n = int(d * SR)
        f = np.linspace(90, 40, n)
        x = tone(f, d, "sine", decay=0.45)
        x = np.tanh(x * 3) * 0.8
        return x
    if name == "thunder":
        d = dur or 2.5
        n = noise(d, seed)
        x = fft_filter(n, 20, 300)
        t = np.arange(len(x)) / SR
        env = np.exp(-t / 0.9) * (0.6 + 0.4 * np.sin(t * 13) ** 2)
        x = x * env
        return x / (np.abs(x).max() + 1e-6) * 0.9
    if name == "rain":
        d = dur or 10
        x = fft_filter(noise(d, seed), 800, 7000)
        drops = np.zeros_like(x)
        rng = np.random.default_rng(seed + 1)
        for p in rng.integers(0, len(x) - 400, int(d * 60)):
            drops[p:p + 400] += np.exp(-np.arange(400) / 60) * rng.uniform(.2, 1) * rng.choice([-1, 1])
        x = x / (np.abs(x).max() + 1e-6) * 0.5 + fft_filter(drops, 1500, 9000) * 0.3
        return x
    if name == "fire":
        d = dur or 10
        x = fft_filter(noise(d, seed), 60, 500) * 0.4
        rng = np.random.default_rng(seed)
        for p in rng.integers(0, len(x) - 300, int(d * 25)):
            x[p:p + 300] += fft_filter(rng.standard_normal(300).astype(np.float32), 2000, None) * np.exp(-np.arange(300) / 40) * rng.uniform(.3, 1.5)
        return x / (np.abs(x).max() + 1e-6) * 0.8
    if name == "wind":
        d = dur or 10
        x = fft_filter(noise(d, seed), 150, 900)
        t = np.arange(len(x)) / SR
        x *= 0.6 + 0.4 * np.sin(2 * np.pi * 0.17 * t) * np.sin(2 * np.pi * 0.07 * t + 1)
        return x / (np.abs(x).max() + 1e-6) * 0.7
    if name == "hiss":
        d = dur or 10
        nn = noise(d, seed)
        t = np.arange(len(nn)) / SR
        x = fft_filter(nn, 3000, 12000) * 0.3 + 0.15 * np.sin(2 * np.pi * 60 * t) + 0.05 * np.sin(2 * np.pi * 120 * t)
        return x.astype(np.float32)
    if name == "scratch":
        d = 0.35
        n = noise(d, seed)
        t = np.arange(len(n)) / SR
        x = fft_filter(n, 300, 4000) * np.abs(np.sin(2 * np.pi * 9 * t)) * np.exp(-t / 0.2)
        return x / (np.abs(x).max() + 1e-6) * 0.8
    if name == "boing":
        d = 0.5
        t = np.arange(int(d * SR)) / SR
        f = 220 + 160 * np.sin(2 * np.pi * 14 * t) * np.exp(-t / 0.2)
        return tone(f, d, "tri", decay=0.25) * 0.8
    if name == "splash":
        d = dur or 0.6
        x = fft_filter(noise(d, seed), 300, 5000)
        t = np.arange(len(x)) / SR
        return x * np.exp(-t / 0.15) / 3
    if name == "thud":
        return tone(np.linspace(120, 50, int(0.25 * SR)), 0.25, "sine", decay=0.08) * 1.0
    if name == "paper":
        d = dur or 0.3
        x = fft_filter(noise(d, seed), 1200, 8000)
        t = np.arange(len(x)) / SR
        x *= (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 23 * t))) * np.sin(np.pi * t / d)
        return x / (np.abs(x).max() + 1e-6) * 0.5
    if name == "pencil":
        d = dur or 0.5
        x = fft_filter(noise(d, seed), 2500, 9000)
        t = np.arange(len(x)) / SR
        x *= (0.4 + 0.6 * np.abs(np.sin(2 * np.pi * 7 * t))) * np.sin(np.pi * t / d)
        return x / (np.abs(x).max() + 1e-6) * 0.35
    if name == "chime":
        out = np.zeros(int(1.4 * SR), np.float32)
        for i, f in enumerate([1046, 1318, 1568, 2093]):
            s = int(i * 0.07 * SR)
            tt = tone(f, 1.4 - i * 0.07, "sine", 0.35) * 0.35
            tt = tt[:len(out) - s]
            out[s:s + len(tt)] += tt
        return out
    if name == "magia":        # campanitas que suben de golpe y dejan destellos en el aire
        out = np.zeros(int(1.5 * SR), np.float32)
        rng = np.random.default_rng(seed)
        golpes = [(i * 0.036, f, 0.30, 0.55 + 0.03 * i) for i, f in enumerate([784, 880, 1046, 1175, 1318, 1568, 1760, 2093, 2349, 2637, 3136])]
        golpes += [(rng.uniform(0.45, 1.05), f, 0.14, 0.22) for f in rng.choice([2637, 3136, 3520, 4186, 4699], 9)]
        for s, f, dec, v in golpes:
            s = int(s * SR)
            t = np.arange(len(out) - s) / SR
            x = np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2.76 * f * t) * np.exp(-t / 0.05) + 0.15 * np.sin(2 * np.pi * 2.002 * f * t) * np.exp(-t / 0.12)
            out[s:] += (x * np.exp(-t / dec) * (1 - np.exp(-t / 0.0015)) * v).astype(np.float32)
        out *= np.minimum(1, np.arange(len(out))[::-1] / (0.12 * SR))
        return out / np.abs(out).max() * 0.9
    if name == "buzz":
        return tone(110, 0.4, "square", decay=0.3) * 0.4
    raise ValueError(name)


def pad(chords, dur, kind="tri", vol=0.18, bar=None, cutoff=1800):
    """acordes sostenidos (listas de Hz) repartidos en dur"""
    n = int(round(dur * SR))
    out = np.zeros(n, np.float32)
    bar = bar or dur / len(chords)
    for i, ch in enumerate(chords * int(math.ceil(dur / (bar * len(chords))) + 1)):
        s = int(i * bar * SR)
        if s >= n:
            break
        L = min(n - s, int((bar + 0.4) * SR))
        if L < int(0.05 * SR):
            break
        seg = np.zeros(L, np.float32)
        for f in ch:
            for det in (0.998, 1.002):
                seg += tone(f * det, L / SR, kind) * 0.5
        seg *= adsr(L, 0.35, 0.4)
        out[s:s + L] += seg
    out = fft_filter(out, 60, cutoff)
    return out / (np.abs(out).max() + 1e-6) * vol


def pluck(freq, dur=0.6, seed=0):
    n = int(dur * SR)
    p = max(2, int(SR / freq))
    buf = np.random.default_rng(seed).uniform(-1, 1, p).astype(np.float32)
    out = np.zeros(n, np.float32)
    for i in range(n):
        out[i] = buf[i % p]
        buf[i % p] = 0.996 * 0.5 * (buf[i % p] + buf[(i + 1) % p])
    return out * 0.6


def seq(notes, dur, step, maker, vol=0.2):
    """notes: lista de Hz o None; maker(f)->array"""
    out = np.zeros(int(round(dur * SR)), np.float32)
    cache = {}
    i, t = 0, 0.0
    while t < dur:
        f = notes[i % len(notes)]
        if f:
            if f not in cache:
                cache[f] = maker(f)
            s = int(t * SR)
            x = cache[f][:len(out) - s]
            out[s:s + len(x)] += x
        i += 1
        t += step
    return out / (np.abs(out).max() + 1e-6) * vol


def drums(dur, bpm, pattern="k.h.s.h.", vol=0.15):
    step = 60 / bpm / 2
    out = np.zeros(int(round(dur * SR)), np.float32)
    kick = tone(np.linspace(150, 45, int(0.25 * SR)), 0.25, "sine", decay=0.09)
    hat = fft_filter(noise(0.06, 3), 6000, None) * np.exp(-np.arange(int(0.06 * SR)) / (0.012 * SR)) * 0.4
    snare = (fft_filter(noise(0.18, 4), 1200, 8000) * np.exp(-np.arange(int(0.18 * SR)) / (0.05 * SR)) * 0.6
             + tone(190, 0.18, "sine", 0.05) * 0.5)
    snd = {"k": kick, "h": hat, "s": snare}
    i, t = 0, 0.0
    while t < dur:
        c = pattern[i % len(pattern)]
        if c in snd:
            s = int(t * SR)
            x = snd[c][:len(out) - s]
            out[s:s + len(x)] += x
        i += 1
        t += step
    return out / (np.abs(out).max() + 1e-6) * vol


NOTE = {n: 440 * 2 ** ((i - 9) / 12) for i, n in enumerate(["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"])}


def hz(name):
    m = re.match(r"([A-G]#?)(-?\d)", name)
    return NOTE[m.group(1)] * 2 ** (int(m.group(2)) - 4)


def chord(*names):
    return [hz(n) for n in names]


# ---------------------------------------------------------------- subtítulos karaoke
class Subs:
    def __init__(self, words, cfg):
        c = dict(font="arialblack", size=74, col=(255, 255, 255), hi=(255, 214, 0), stroke=8, stroke_col=(0, 0, 0),
                 y=int(H * 0.78), maxw=900 if H > W else 1500, lines=2, upper=False, box=None, box_pad=26, box_r=22, shadow=None, pop=0.12,
                 past=None, future=None, gap=14, line_h=1.12, index=0, maxwords=4, hi_box=None)
        c.update(cfg)
        self.c = c
        self.words = words
        self.pages = self._paginate()

    def _txt(self, w):
        return w.upper() if self.c["upper"] else w

    def _paginate(self):
        c = self.c
        f = font(c["font"], c["size"], c["index"])
        sp = f.getlength(" ") + c["stroke"] * 0.8 + c["size"] * c["pop"] * 1.5
        wl = [f.getlength(self._txt(w["w"])) for w in self.words]
        # 1) cortar en páginas: puntuación o maxwords o ancho > lines*maxw
        groups, cur = [], []
        for i, w in enumerate(self.words):
            cand = cur + [i]
            width = sum(wl[k] for k in cand) + sp * (len(cand) - 1)
            if cur and (len(cand) > c["maxwords"] or width > c["maxw"] * c["lines"] * 0.92):
                groups.append(cur)
                cand = [i]
            cur = cand
            if w["w"][-1] in ".!?:;,":
                groups.append(cur)
                cur = []
        if cur:
            groups.append(cur)
        # une páginas de 1 palabra con la anterior si cabe
        g2 = []
        for g in groups:
            if g2 and len(g) == 1 and len(g2[-1]) < c["maxwords"] + 1:
                g2[-1] = g2[-1] + g
            else:
                g2.append(g)
        out = []
        for g in g2:
            width = sum(wl[k] for k in g) + sp * (len(g) - 1)
            if width <= c["maxw"] or len(g) == 1:
                lines = [g]
            else:  # dos líneas equilibradas
                best, bl = 1e9, None
                for cut in range(1, len(g)):
                    a = sum(wl[k] for k in g[:cut]) + sp * (cut - 1)
                    b = sum(wl[k] for k in g[cut:]) + sp * (len(g) - cut - 1)
                    sc = max(a, b) + (1e5 if max(a, b) > c["maxw"] else 0)
                    if sc < best:
                        best, bl = sc, [g[:cut], g[cut:]]
                lines = bl
            largo = max(sum(wl[k] for k in ln) + sp * (len(ln) - 1) for ln in lines)
            out.append(dict(lines=lines, t0=self.words[g[0]]["t0"], ids=g, esc=min(1, (c["maxw"] + 60) / largo)))  # renglón muy largo: letra más chica
        for i in range(len(out)):
            out[i]["t1"] = out[i + 1]["t0"] if i + 1 < len(out) else 99
        return out

    def draw(self, img, t):
        c = self.c
        pg = None
        for p in self.pages:
            if p["t0"] - 0.05 <= t < p["t1"]:
                pg = p
        if pg is None:
            return
        d = ImageDraw.Draw(img, "RGBA")
        tam = c["size"] * pg["esc"]
        f = font(c["font"], tam, c["index"])
        sp = f.getlength(" ") + c["stroke"] * 0.8 + tam * c["pop"] * 1.5
        asc, desc = f.getmetrics()
        lh = tam * c["line_h"]
        nl = len(pg["lines"])
        y0 = c["y"] - (nl - 1) * lh / 2
        appear = clamp((t - pg["t0"] + 0.05) / 0.12)
        layout = []
        for li, line in enumerate(pg["lines"]):
            widths = [f.getlength(self._txt(self.words[k]["w"])) for k in line]
            tot = sum(widths) + sp * (len(line) - 1)
            x = W / 2 - tot / 2
            for k, wd in zip(line, widths):
                layout.append((k, x, y0 + li * lh, wd))
                x += wd + sp
        if c["box"] is not None:
            xs = [l[1] for l in layout] + [l[1] + l[3] for l in layout]
            pad = c["box_pad"]
            d.rounded_rectangle((min(xs) - pad, y0 - asc * 0.62 - pad * 0.6, max(xs) + pad,
                                 y0 + (nl - 1) * lh + asc * 0.5 + pad * 0.6), radius=c["box_r"], fill=c["box"])
        for k, x, y, wd in layout:
            w = self.words[k]
            s = self._txt(w["w"])
            cur = max([j for j in pg["ids"] if self.words[j]["t0"] - 0.03 <= t] or [-1])
            active = k == cur and t < self.words[k]["t1"] + 0.6
            past = t >= w["t1"] and not active
            col = c["col"]
            if active:
                col = c["hi"]
            elif past and c["past"]:
                col = c["past"]
            elif not past and c["future"]:
                col = c["future"]
            sc = 1.0
            if active and c["pop"]:
                k2 = clamp((t - w["t0"]) / 0.12)
                sc = 1 + c["pop"] * math.sin(math.pi * min(1, k2 * 0.999 + 0.0)) if k2 < 1 else 1 + c["pop"] * 0.35
            yy = y + (1 - appear) * 20
            if active and c["hi_box"]:
                d.rounded_rectangle((x - 12, yy - asc * 0.62, x + wd + 12, yy + asc * 0.62), radius=14, fill=c["hi_box"])
            if sc != 1.0:
                ff = font(c["font"], tam * sc, c["index"])
            else:
                ff = f
            if c["shadow"]:
                d.text((x + wd / 2 + 6, yy + 7), s, font=ff, fill=c["shadow"], anchor="mm",
                       stroke_width=c["stroke"], stroke_fill=c["shadow"])
            d.text((x + wd / 2, yy), s, font=ff, fill=col, anchor="mm", stroke_width=c["stroke"],
                   stroke_fill=c["stroke_col"] if c["stroke"] else None)


# ---------------------------------------------------------------- contexto y render
class Ctx:
    pass


def render(cual):
    sys.path.insert(0, os.path.join(AQUI, "estilos"))
    if str(cual).isdigit():
        mod = importlib.import_module(f"e{int(cual):02d}")
    else:  # archivo propio (copia adaptada de un estilo)
        ruta = os.path.abspath(cual)
        sys.path.insert(0, os.path.dirname(ruta))
        spec = importlib.util.spec_from_file_location(os.path.splitext(os.path.basename(ruta))[0], ruta)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
    cfg = mod.CFG
    num = int(cfg.get("num", 0))
    os.makedirs(SALIDA, exist_ok=True)
    os.makedirs(TMP, exist_ok=True)
    base = os.path.join(TMP, f"voz_{num:02d}")
    rate = cfg.get("rate", "+0%")
    for _ in range(4):
        a, words = tts(cfg["texto"], cfg["voz"], rate, cfg.get("pitch", "+0Hz"), base)
        vd = len(a) / SR
        lim = cfg.get("max_voz", 9.6)
        if vd <= lim:
            break
        r = int(rate.replace("%", "")) + int(math.ceil((vd / lim - 1) * 100)) + 2
        rate = f"+{r}%" if r >= 0 else f"{r}%"
        print("voz larga", round(vd, 2), "-> rate", rate)
    lead = cfg.get("lead", 0.25)
    dur = max(cfg.get("min_dur", 9.4), lead + vd + cfg.get("tail", 0.7))
    dur = min(dur, cfg.get("max_dur", max(10.9, lim + 1.3)))
    for w in words:
        w["t0"] += lead
        w["t1"] += lead
    nfr = int(round(dur * FPS))
    ctx = Ctx()
    ctx.num, ctx.cfg, ctx.words, ctx.dur, ctx.lead, ctx.voice_dur, ctx.nfr = num, cfg, words, dur, lead, vd, nfr
    ctx.env = envelope(a, nfr, lead)
    ctx.mouth = lambda t: float(ctx.env[min(nfr - 1, max(0, int(t * FPS)))])

    def wt(sub, k=0, end=False, exact=False):
        partes = [_norm(p) for p in sub.split() if _norm(p)]  # también acepta frases ("Los otros")
        n, m = partes[0], len(partes)

        def va(i):
            w = [_norm(x["w"]) for x in words[i:i + m]]
            if exact or len(w) < m:
                return w == partes
            if m == 1:
                return n in w[0]
            return w[0].endswith(n) and w[1:-1] == partes[1:-1] and w[-1].startswith(partes[-1])
        hits = [i for i in range(len(words)) if va(i)]
        if not hits:
            raise KeyError(sub)
        i = hits[min(k, len(hits) - 1)]
        return words[i + m - 1]["t1"] if end else words[i]["t0"]

    ctx.wt = wt
    json.dump(dict(words=words, dur=dur, rate=rate), open(base + ".json", "w"), ensure_ascii=False, indent=1)
    print(f"{num:02d}: voz {vd:.2f}s, video {dur:.2f}s, rate {rate}")
    for w in words:
        print(f"   {w['t0']:.2f} {w['w']}")
    mod.setup(ctx)
    subs = Subs(words, cfg.get("sub", {}))

    # audio
    music, events = mod.audio(ctx)
    n = int(dur * SR)
    mixb = np.zeros(n, np.float32)
    if music is not None:
        m = np.asarray(music, np.float32)[:n]
        mixb[:len(m)] += m
    for (te, snd, g) in events:
        s = int(te * SR)
        if s >= n or s + len(snd) < 0:
            continue
        x = snd * g
        if s < 0:
            x, s = x[-s:], 0
        x = x[:n - s]
        mixb[s:s + len(x)] += x
    # ducking leve de música/sfx bajo la voz
    vs = int(lead * SR)
    voice = np.zeros(n, np.float32)
    voice[vs:vs + len(a)] = a[:n - vs]
    ve = np.convolve(np.abs(voice), np.ones(4410) / 4410, "same")
    duck = 1 - 0.35 * np.clip(ve / (ve.max() + 1e-6) * 3, 0, 1)
    out = voice / (np.abs(voice).max() + 1e-6) * 0.8 + mixb * duck
    fade = int(0.35 * SR)
    out[-fade:] *= np.linspace(1, 0, fade)
    out[:int(0.02 * SR)] *= np.linspace(0, 1, int(0.02 * SR))
    out = out / max(1.0, np.abs(out).max() / 0.95)
    wav = os.path.join(TMP, f"mix_{num:02d}.wav")
    pcm = (out * 32767).astype(np.int16)
    import wave
    with wave.open(wav, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())

    final = os.path.join(SALIDA, f"{num:02d} {cfg['nombre']}.mp4")
    parcial = os.path.join(TMP, f"{num:02d}_parcial.mp4")  # recién al terminar pasa a la carpeta de listos
    cmd = [FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", cfg.get("preset", os.environ.get("X264", "fast")), "-crf", os.environ.get("CRF", "17"), "-maxrate", "16M", "-bufsize", "32M",
           "-profile:v", "high", "-level", "4.2", "-g", "30", "-pix_fmt", "yuv420p", "-color_primaries", "bt709",
           "-color_trc", "bt709", "-colorspace", "bt709",
           "-threads", "4", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ac", "2", "-ar", "44100", "-c:a", "aac",
           "-b:a", "192k",
           "-shortest", "-movflags", "+faststart", parcial]
    only = os.environ.get("SOLO")  # SOLO="1.5,4.2" -> guarda pngs de prueba y no codifica (ni toca el video terminado)
    tests = [float(x) for x in only.split(",")] if only else None
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE) if tests is None else None
    frames = range(nfr) if tests is None else [int(x * FPS) for x in tests]
    for i in frames:
        t = i / FPS
        img2, cam = mod.frame(ctx, t)
        z, cx, cy = cam if cam else (1.0, W / 2, H / 2)
        if img2.size == (W, H):  # ya viene en el tamaño final, con la cámara puesta
            img = img2
        elif abs(z - 1) < 1e-4 and abs(cx - W / 2) < 1e-3 and abs(cy - H / 2) < 1e-3:
            img = img2.reduce(SS)
        else:
            hw, hh = W / 2 / z, H / 2 / z
            cx = clamp(cx, hw, W - hw)
            cy = clamp(cy, hh, H - hh)
            box = (max(0, (cx - hw) * SS), max(0, (cy - hh) * SS), min(W * SS, (cx + hw) * SS), min(H * SS, (cy + hh) * SS))
            img = img2.resize((W, H), Image.BICUBIC, box=box, reducing_gap=2.0)
        if hasattr(mod, "post"):
            img = mod.post(ctx, t, img) or img
        if cfg.get("subs", True):
            if hasattr(mod, "draw_subs"):
                mod.draw_subs(ctx, t, img, subs)
            else:
                subs.draw(img, t)
        if hasattr(mod, "final"):
            img = mod.final(ctx, t, img) or img
        if tests is not None:
            img.save(os.path.join(TMP, f"test_{num:02d}_{t:.2f}.png"))
            continue
        pr.stdin.write(img.convert("RGB").tobytes())
    if tests is not None:
        print("pruebas guardadas")
        return
    pr.stdin.close()
    if pr.wait():
        raise SystemExit("ffmpeg falló")
    os.replace(parcial, final)
    print("OK", final)


if __name__ == "__main__":
    render(sys.argv[1])
