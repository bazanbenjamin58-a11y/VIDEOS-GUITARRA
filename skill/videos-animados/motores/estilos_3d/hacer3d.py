"""Hace un video 3D (estilos 16-21) de principio a fin: voz -> Blender -> subtítulos/música -> mp4.

Uso:
  python hacer3d.py 16                                  muestra de 10 s del estilo 16
  python hacer3d.py 16 --prueba                         sólo 3 fotos de prueba (rápido) para revisar
  python hacer3d.py 17 --nombre "Mi video" --guion guion.json --escena mi_escena_17.py
        guion.json  = {"texto": "...", "voz": "es-MX-JorgeNeural", "rate": "+10%"}
        mi_escena   = copia adaptada de escena_17.py (las escenas se sincronizan con palabras del guion)
Opciones: --samples 24 (calidad de luz; menos = más rápido)
Necesita Blender (gratis, blender.org). Si no lo encuentra, pon su ruta en la variable BLENDER.
Video terminado -> <carpeta de trabajo>/listos/ ; temporales -> <carpeta de trabajo>/trabajo/estilos_3d/
"""
import argparse, glob, json, os, platform, shutil, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.dirname(AQUI))
import ajustes
from guiones import GUIONES


def blender():
    if os.environ.get("BLENDER"):
        return os.environ["BLENDER"]
    w = shutil.which("blender")
    if w:
        return w
    if platform.system() == "Darwin":
        c = sorted(glob.glob("/Applications/Blender*.app/Contents/MacOS/Blender"))
    elif platform.system() == "Windows":
        c = sorted(glob.glob(r"C:\Program Files\Blender Foundation\Blender*\blender.exe"))
    else:
        c = []
    if not c:
        raise SystemExit("No encuentro Blender. Instálalo desde blender.org o pon su ruta en la variable BLENDER.")
    return c[-1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("nn")
    ap.add_argument("--nombre")
    ap.add_argument("--guion")
    ap.add_argument("--escena")
    ap.add_argument("--samples", type=int, default=24)
    ap.add_argument("--prueba", action="store_true")
    o = ap.parse_args()
    nn = f"{int(o.nn):02d}"
    nombre = o.nombre or GUIONES.get(nn, {}).get("nombre", f"Estilo {nn}")
    seguro = "".join(c for c in nombre if c not in '\\/:*?"<>|').strip()
    work = ajustes.carpeta(ajustes.TRABAJO, "estilos_3d", seguro)
    wd = ajustes.carpeta(work, nn)
    if o.guion:
        shutil.copy(o.guion, os.path.join(wd, "guion.json"))
    escena = os.path.abspath(o.escena) if o.escena else os.path.join(AQUI, f"escena_{nn}.py")
    if o.escena:  # la escena propia necesita a su lado los módulos del motor
        sys.path.insert(0, AQUI)
    py = sys.executable
    print("1/3 voz", flush=True)
    subprocess.run([py, os.path.join(AQUI, "voz.py"), work, nn], check=True)
    nf = json.load(open(os.path.join(wd, "voz.json")))["frames"]
    extra = [f"samples={o.samples}"]
    if o.prueba:
        extra.append(f"stills=1,{nf // 2},{nf - 5}")
    print("2/3 Blender (puede tardar varios minutos)", flush=True)
    env = dict(os.environ, PYTHONPATH=AQUI + os.pathsep + os.environ.get("PYTHONPATH", ""))
    if not o.prueba:
        for f in glob.glob(os.path.join(wd, "frames", "*.png")):
            os.remove(f)
    with open(os.path.join(wd, "blender.log"), "w") as log:
        r = subprocess.run([blender(), "-b", "-P", escena, "--", wd] + extra, stdout=log, stderr=subprocess.STDOUT, env=env)
    if r.returncode != 0:
        raise SystemExit(f"Blender falló; mira {os.path.join(wd, 'blender.log')}")
    print("3/3 subtítulos, música y video", flush=True)
    salida = os.path.join(ajustes.carpeta(ajustes.LISTOS), f"{seguro}.mp4")
    cmd = [py, os.path.join(AQUI, "post.py"), work, nn, salida] + (["--prueba"] if o.prueba else [])
    subprocess.run(cmd, check=True)
    print("Fotos de prueba en" if o.prueba else "Listo:", os.path.join(wd, "stills") if o.prueba else salida)


if __name__ == "__main__":
    main()
