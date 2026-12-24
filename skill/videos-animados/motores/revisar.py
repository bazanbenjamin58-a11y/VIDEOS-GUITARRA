"""Revisión completa de un video antes de subirlo.

Uso: python revisar.py VIDEO.mp4 CARPETA_REVISION [--timeline timeline.json] [--min 600]

Genera en OUTDIR:
  hoja.jpg          contact sheet (1 cuadro cada ~duración/25 s)
  tira_NN_MMmSS.jpg tiras de movimiento: 10 cuadros seguidos en 2,5 s
  informe.txt       todo lo detectado (imagen quieta >2,5 s, negros, silencios, volumen, duración)
Las tiras se hacen en: puntos repartidos por el video + cada congelado/negro/silencio
detectado + los cambios de paso del timeline (si se pasa --timeline).
"""
import json, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

import imageio_ffmpeg
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ajustes
ajustes.parchear_fuentes()
FF = imageio_ffmpeg.get_ffmpeg_exe()


def run(args):
    return subprocess.run([FF, "-hide_banner", *args], capture_output=True, text=True).stderr


def mmss(t):
    return f"{int(t // 60)}:{int(t % 60):02d}"


def main():
    a = sys.argv[1:]
    video, out = a[0], a[1]
    tl = a[a.index("--timeline") + 1] if "--timeline" in a else None
    minimo = float(a[a.index("--min") + 1]) if "--min" in a else 0
    os.makedirs(out, exist_ok=True)
    font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 22)

    info = run(["-i", video])
    dur = sum(float(x) * m for x, m in zip(re.search(r"Duration: (\d+):(\d+):([\d.]+)", info).groups(), (3600, 60, 1)))
    res = re.search(r"Video:.*?(\d{3,5})x(\d{3,5})", info).groups()
    fps = float(re.search(r"([\d.]+) fps", info).group(1))

    # Un solo pase de análisis: congelados, negros, silencios y volumen
    an = run(["-i", video,
              "-vf", "scale=320:-2,freezedetect=n=0.002:d=2.5,blackdetect=d=0.4:pix_th=0.08",
              "-af", "silencedetect=n=-45dB:d=1.5,loudnorm=print_format=summary",
              "-f", "null", "-"])
    congel = [(float(s), float(d)) for s, d in re.findall(
        r"freeze_start: ([\d.]+).*?freeze_duration: ([\d.]+)", an, re.S)]
    negros = [(float(s), float(e)) for s, e in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", an)]
    silen = [(float(e) - float(d), float(d)) for e, d in re.findall(
        r"silence_end: ([\d.]+) \| silence_duration: ([\d.]+)", an)]
    lufs = re.search(r"Input Integrated:\s+([-\d.]+)", an)
    pico = re.search(r"Input True Peak:\s+([-\d.]+)", an)

    # Hoja de contacto (con LIVIANO=1 van solo los controles automáticos: las hojas se miran aparte)
    liviano = bool(os.environ.get("LIVIANO"))
    paso = max(dur / 25, 1)
    liviano or run(["-i", video, "-vf", f"fps=1/{paso:.3f},scale=384:-2,tile=5x5", "-frames:v", "1", "-y", f"{out}/hoja.jpg"])

    # Momentos para tiras de movimiento
    puntos = [dur * k / 7 for k in range(1, 7)]
    puntos += [s for s, _ in congel] + [s for s, _ in negros] + [s for s, _ in silen]
    if tl:
        T = json.load(open(tl))
        for l in T.get("lines", []):
            if l.get("paso") or l.get("card") or l.get("fin_pasos"):
                puntos.append(l["start"])
    puntos = sorted({round(max(0, min(p - 0.5, dur - 3)), 1) for p in puntos})
    limpio = []
    for p in puntos:  # sin tiras casi repetidas
        if not limpio or p - limpio[-1] > 3:
            limpio.append(p)

    limpio = [] if liviano else limpio
    for i, t in enumerate(limpio[:24]):
        tmp = f"{out}/_t.jpg"
        run(["-ss", f"{t}", "-i", video, "-t", "2.5", "-vf", "fps=4,scale=400:-2,tile=5x2",
             "-frames:v", "1", "-y", tmp])
        if not os.path.exists(tmp):
            continue
        im = Image.open(tmp)
        d = ImageDraw.Draw(im)
        d.rectangle((0, 0, 110, 30), fill=(0, 0, 0))
        d.text((6, 3), mmss(t), font=font, fill=(255, 220, 0))
        im.save(f"{out}/tira_{i:02d}_{mmss(t).replace(':', 'm')}s.jpg", quality=85)
        os.remove(tmp)

    malos = []
    if minimo and dur < minimo:
        malos.append(f"DURACIÓN {mmss(dur)} < mínimo {mmss(minimo)}")
    if lufs and not (-18 <= float(lufs.group(1)) <= -13):
        malos.append(f"VOLUMEN {lufs.group(1)} LUFS (ideal -14 a -16)")
    if pico and float(pico.group(1)) > -0.1:
        malos.append(f"PICO {pico.group(1)} dBTP (satura)")
    if congel:
        malos.append(f"{len(congel)} tramos con la imagen quieta 2,5 s o más (agrega movimiento)")
    if negros:
        malos.append(f"{len(negros)} tramos negros")
    if [s for s in silen if s[0] > 1 and s[0] + s[1] < dur - 2]:
        malos.append("silencios a mitad del video")

    txt = [f"VIDEO: {video}",
           f"Duración {mmss(dur)} ({dur:.1f} s) · {res[0]}x{res[1]} · {fps:g} fps",
           f"Volumen {lufs.group(1) if lufs else '?'} LUFS · pico {pico.group(1) if pico else '?'} dBTP",
           "",
           "IMAGEN QUIETA (≥2,5 s):"] + [f"  {mmss(s)} durante {d:.1f} s" for s, d in congel] + [
           "NEGROS:"] + [f"  {mmss(s)}–{mmss(e)}" for s, e in negros] + [
           "SILENCIOS (≥1,5 s, < -45 dB):"] + [f"  {mmss(s)} durante {d:.1f} s" for s, d in silen] + [
           "",
           f"Tiras de movimiento: {len(limpio[:24])} (en {out})",
           "",
           "ALERTAS: " + ("; ".join(malos) if malos else "ninguna automática — falta revisar a ojo hoja y tiras")]
    open(f"{out}/informe.txt", "w").write("\n".join(txt) + "\n")
    print("\n".join(txt))


main()
