# Posproducción: brillo (bloom), viñeta, etiquetas, subtítulos karaoke, música y efectos -> mp4
# Uso: python -I post.py WORK_DIR NN SALIDA.mp4 [--prueba]  (--prueba: sólo stills/ con subtítulos de muestra)
import json, sys, os, subprocess, re, math
import numpy as np, imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFont, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import ajustes
ajustes.parchear_fuentes()
import musica

WORK, NN, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
PRUEBA = "--prueba" in sys.argv
WD = os.path.join(WORK, NN)
VZ = json.load(open(os.path.join(WD, "voz.json")))
ESC = json.load(open(os.path.join(WD, "escena.json"))) if os.path.exists(os.path.join(WD, "escena.json")) else {}
FF = imageio_ffmpeg.get_ffmpeg_exe()
FPS, SR = 30, 44100
W, H = ajustes.W, ajustes.H
FD = "/System/Library/Fonts/Supplemental/"

ESTILOS = {
    "16": dict(font="Arial Rounded Bold.ttf", size=92, col=(255, 255, 255), hi=(255, 214, 64), stroke=(70, 40, 25),
               sw=12, y=0.765, upper=False, bloom=0.35, vig=0.18, musica="tierno", sombra=True),
    "17": dict(font="Arial Black.ttf", size=86, col=(255, 255, 255), hi=(80, 220, 255), stroke=(10, 25, 50),
               sw=12, y=0.77, upper=True, bloom=0.3, vig=0.2, musica="curioso", sombra=True),
    "18": dict(font="Impact.ttf", size=104, col=(235, 235, 225), hi=(255, 70, 50), stroke=(0, 0, 0),
               sw=11, y=0.77, upper=True, bloom=0.55, vig=0.55, grano=10, musica="terror", sombra=True),
    "19": dict(font="Arial Black.ttf", size=88, col=(255, 255, 255), hi=(255, 225, 40), stroke=(30, 30, 90),
               sw=13, y=0.775, upper=True, bloom=0.3, vig=0.15, musica="saltarin", sombra=True, caja=True),
    "20": dict(font="Arial Black.ttf", size=88, col=(255, 255, 255), hi=(120, 235, 80), stroke=(25, 35, 20),
               sw=13, y=0.775, upper=True, bloom=0.25, vig=0.2, musica="chip", sombra=True, pixel=True),
    "21": dict(font="Arial Rounded Bold.ttf", size=90, col=(255, 255, 255), hi=(255, 196, 40), stroke=(20, 40, 60),
               sw=12, y=0.775, upper=False, bloom=0.3, vig=0.18, musica="ruta", sombra=True),
}
E = ESTILOS[NN]
FONT = ImageFont.truetype(FD + E["font"], E["size"])
NFR = VZ["frames"]

# ---------------- palabras con puntuación ----------------
orig = VZ["texto"].split()
ws = VZ["words"]
if len(orig) == len(ws):
    palabras = [(o, t, d) for o, (_, t, d) in zip(orig, ws)]
else:
    print("aviso: no alinean", len(orig), len(ws))
    palabras = [(w, t, d) for (w, t, d) in ws]
if E["upper"]:
    palabras = [(w.upper(), t, d) for (w, t, d) in palabras]

# grupos de 1 a 3 palabras, corte en puntuación
grupos, cur = [], []
for i, (w, t, d) in enumerate(palabras):
    cur.append(i)
    largo = sum(len(palabras[j][0]) + 1 for j in cur)
    fin_frase = w[-1] in ".,?!:…" or w.endswith("...")
    sig = palabras[i + 1][0] if i + 1 < len(palabras) else ""
    if fin_frase or len(cur) >= 3 or largo + len(sig) > 15:
        grupos.append(cur)
        cur = []
if cur:
    grupos.append(cur)
G = []
for k, g in enumerate(grupos):
    t0 = palabras[g[0]][1] - 0.06
    fin = palabras[g[-1]][1] + palabras[g[-1]][2] + 0.35
    t1 = min(fin, palabras[grupos[k + 1][0]][1] - 0.06) if k + 1 < len(grupos) else fin + 0.5
    G.append((t0, t1, g))


def dibujar_sub(img, t):
    d = ImageDraw.Draw(img)
    for (t0, t1, g) in G:
        if not (t0 <= t < t1):
            continue
        toks = [palabras[j][0] for j in g]
        esp = FONT.getlength(" ")
        info = []
        for w, j in zip(toks, g):
            wt0 = palabras[j][1]
            activa = wt0 - 0.03 <= t and (j == g[-1] or t < palabras[j + 1][1] - 0.03)
            esc = 1.0 + (0.14 * max(0.0, 1 - (t - wt0) / 0.18) if activa else 0.0)
            f = FONT if abs(esc - 1) < 0.01 else ImageFont.truetype(FD + E["font"], int(E["size"] * esc))
            info.append((w, activa, esc, f, f.getlength(w)))
        total = sum(i[4] for i in info) + esp * 1.15 * (len(info) - 1)
        x = (W - total) / 2
        yb = int(H * E["y"])
        ap = min(1, (t - t0) / 0.12)
        if E.get("caja"):
            pad = 28
            d.rounded_rectangle((x - pad, yb - 18, x + total + pad, yb + E["size"] + 30), radius=30,
                                fill=(20, 30, 90))
        for (w, activa, esc, f, aw) in info:
            col = E["hi"] if activa else E["col"]
            dy = (E["size"] * esc - E["size"]) / 2
            yy = yb - dy + (1 - ap) * 30
            if E.get("sombra"):
                d.text((x + 5, yy + 8), w, font=f, fill=(0, 0, 0), stroke_width=E["sw"], stroke_fill=(0, 0, 0))
            d.text((x, yy), w, font=f, fill=col, stroke_width=E["sw"], stroke_fill=E["stroke"])
            x += aw + esp * 1.15


# ---------------- etiquetas (de la escena) ----------------
ETQ = ESC.get("extra", {}).get("etiquetas", [])
PROY = ESC.get("proy", [])
FONT_E = {}


def fuente(sz, nombre=None):
    k = (sz, nombre)
    if k not in FONT_E:
        FONT_E[k] = ImageFont.truetype(FD + (nombre or E["font"]), sz)
    return FONT_E[k]


def dibujar_etiquetas(img, t, f):
    d = ImageDraw.Draw(img)
    for e in ETQ:
        if not (e["t0"] <= t < e["t1"]):
            continue
        a = min(1, (t - e["t0"]) / 0.2, (e["t1"] - t) / 0.2)
        pop = 1 + 0.25 * max(0, 1 - (t - e["t0"]) / 0.2)
        if "punto" in e:
            if f - 1 >= len(PROY) or e["punto"] not in PROY[f - 1]:
                continue
            px, py, pz = PROY[f - 1][e["punto"]]
            if pz <= 0:
                continue
            if e.get("ocultar_fuera") and not (0.04 < px < 0.96 and 0.03 < py < 0.72):
                continue
            cx, cy = px * W + e.get("dx", 0), py * H + e.get("dy", 0)
            cy = min(max(cy, 0.06 * H), 0.7 * H)
            cx = min(max(cx, 0.17 * W), 0.83 * W)
        else:
            cx, cy = e["x"] * W, e["y"] * H
        sz = int(e.get("size", 58) * pop)
        fnt = fuente(sz, e.get("font"))
        texto = e["texto"]
        if "contar" in e:
            u = min(1.0, max(0.0, (t - e["t0"]) / e.get("dur_contar", 0.9)))
            u = u * u * (3 - 2 * u)
            val = int(round(e["contar"] * u / 100.0)) * 100
            texto = texto.replace("{n}", f"{val:,}".replace(",", " "))
        tw = fnt.getlength(texto)
        pad = 22
        bg = tuple(e.get("bg", (255, 255, 255))) + (int(235 * a),)
        fg = tuple(e.get("fg", (30, 30, 30))) + (int(255 * a),)
        capa = Image.new("RGBA", img.size, (0, 0, 0, 0))
        cd = ImageDraw.Draw(capa)
        x0, y0 = cx - tw / 2 - pad, cy - sz / 2 - pad * 0.7
        x1, y1 = cx + tw / 2 + pad, cy + sz / 2 + pad * 0.9
        if e.get("caja", True):
            cd.rounded_rectangle((x0 + 4, y0 + 7, x1 + 4, y1 + 7), radius=int(sz * 0.45), fill=(0, 0, 0, int(90 * a)))
            cd.rounded_rectangle((x0, y0, x1, y1), radius=int(sz * 0.45), fill=bg)
            cd.text((cx - tw / 2, cy - sz * 0.55), texto, font=fnt, fill=fg)
        else:
            cd.text((cx - tw / 2, cy - sz * 0.55), texto, font=fnt, fill=fg, stroke_width=e.get("sw", 8),
                    stroke_fill=tuple(e.get("stroke", (0, 0, 0))) + (int(255 * a),))
        img.alpha_composite(capa)


# ---------------- gradación ----------------
yy, xx = np.mgrid[0:H, 0:W]
r = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H * 0.47) / (H * 0.62)) ** 2)
VIG = (1 - E["vig"] * np.clip(r - 0.35, 0, 1) ** 1.6 / 0.42).clip(0.2, 1)[..., None].astype(np.float32)
rng = np.random.default_rng(5)


def gradar(im):
    a = np.asarray(im, np.float32)
    if E["bloom"]:
        small = im.resize((W // 4, H // 4), Image.BILINEAR)
        s = np.asarray(small, np.float32)
        br = np.clip((s.max(axis=2, keepdims=True) - 170) / 85, 0, 1) * s
        b = Image.fromarray(br.astype(np.uint8))
        b1 = np.asarray(b.filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR), np.float32)
        b2 = np.asarray(b.filter(ImageFilter.GaussianBlur(22)).resize((W, H), Image.BILINEAR), np.float32)
        a = a + E["bloom"] * (0.7 * b1 + 0.9 * b2)
    a = a * VIG
    if E.get("grano"):
        a = a + rng.normal(0, E["grano"], (H, W, 1)).astype(np.float32)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")


def cuadro(path, f):
    t = (f - 1) / FPS
    im = gradar(Image.open(path).convert("RGB"))
    dibujar_etiquetas(im, t, f)
    dibujar_sub(im, t)
    return im.convert("RGB")


if PRUEBA:
    sd = os.path.join(WD, "stills")
    for fn in sorted(os.listdir(sd)):
        if fn.startswith("s") and fn.endswith(".png"):
            f = int(re.sub(r"\D", "", fn))
            cuadro(os.path.join(sd, fn), f).save(os.path.join(sd, "post_" + fn.replace(".png", ".jpg")), quality=88)
    sys.exit()

# ---------------- audio ----------------
total = NFR / FPS
N = int(total * SR) + SR
import wave
w = wave.open(os.path.join(WD, "voz.wav"))
voz = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
vbuf = np.zeros(N)
i0 = int(VZ["lead"] * SR)
vbuf[i0:i0 + len(voz)] = voz[:N - i0]
mus = musica.pista(E["musica"], total, SR)[:N]
mus = np.pad(mus, (0, N - len(mus)))
# duck de la música bajo la voz
envv = np.convolve(np.abs(vbuf), np.ones(4410) / 4410, "same")
duck = 1 - 0.45 * np.clip(envv / 0.05, 0, 1)
fx = np.zeros(N)
for t0, kind, g in ESC.get("events", []):
    s = musica.sfx(kind, SR)
    i = int(t0 * SR)
    n = min(len(s), N - i)
    if n > 0 and i >= 0:
        fx[i:i + n] += g * s[:n]
mix = vbuf * 1.0 + mus * duck * musica.NIVEL.get(E["musica"], 0.16) + fx * 0.35
mix = mix[:int(total * SR)]
fade = int(0.4 * SR)
mix[-fade:] *= np.linspace(1, 0, fade)
mix /= max(1e-6, np.abs(mix).max()) / 0.9
wav = os.path.join(WD, "mezcla.wav")
ww = wave.open(wav, "wb")
ww.setnchannels(1)
ww.setsampwidth(2)
ww.setframerate(SR)
ww.writeframes((mix * 32767).astype(np.int16).tobytes())
ww.close()

# ---------------- video ----------------
FR = os.path.join(WD, "frames")
cmd = [FF, "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
       "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-pix_fmt", "yuv420p",
       "-af", "loudnorm=I=-16:TP=-1.5:LRA=11,alimiter=limit=0.82:level=false", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
       "-movflags", "+faststart", "-shortest", OUT]
p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
for f in range(1, NFR + 1):
    path = os.path.join(FR, f"f{f:04d}.png")
    p.stdin.write(cuadro(path, f).tobytes())
p.stdin.close()
p.wait()
print("listo", OUT)
