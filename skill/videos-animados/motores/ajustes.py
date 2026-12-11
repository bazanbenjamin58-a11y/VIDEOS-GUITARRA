"""Ajustes comunes a todos los motores (sólo biblioteca estándar: también se carga dentro de Blender).

Variables de entorno (todas opcionales):
  VIDEOS_ANIMADOS   carpeta de trabajo. Por defecto:  <tu carpeta personal>/VideosAnimados
                    dentro se crean  trabajo/  (archivos temporales)  y  listos/  (videos terminados)
  FORMATO           "vertical" (1080x1920, por defecto) u "horizontal" (1920x1080)
  VOZ               "auto" (por defecto): usa tu voz clonada si existe mi_voz.wav + mi_voz.txt
                                          en la carpeta de trabajo; si no, la voz gratuita (edge-tts)
                    "mia"     obliga a usar tu voz clonada (OmniVoice)
                    "sistema" obliga a usar la voz gratuita (edge-tts)
  OMNIVOICE_PYTHON  el python donde instalaste omnivoice (si es otro distinto al de los motores)
  VOZ_VELOCIDAD     velocidad de la voz clonada (1.0 normal; 1.05 un poco más rápido)
"""
import os, sys, json, subprocess

AQUI = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(AQUI)
CARPETA = os.path.abspath(os.path.expanduser(os.environ.get("VIDEOS_ANIMADOS") or os.path.join("~", "VideosAnimados")))
TRABAJO = os.path.join(CARPETA, "trabajo")
LISTOS = os.path.join(CARPETA, "listos")
FORMATO = (os.environ.get("FORMATO") or "vertical").strip().lower()
HORIZONTAL = FORMATO.startswith("h")
W, H = (1920, 1080) if HORIZONTAL else (1080, 1920)

MI_VOZ_WAV = os.path.join(CARPETA, "mi_voz.wav")
MI_VOZ_TXT = os.path.join(CARPETA, "mi_voz.txt")
CLONAR = os.path.join(SKILL, "voz", "clonar_voz.py")


def carpeta(*partes):
    d = os.path.join(*partes)
    os.makedirs(d, exist_ok=True)
    return d


def usar_mi_voz():
    modo = (os.environ.get("VOZ") or "auto").strip().lower()
    hay = os.path.exists(MI_VOZ_WAV) and os.path.exists(MI_VOZ_TXT)
    if modo in ("mia", "mía", "propia", "clonada"):
        if not hay:
            raise SystemExit(f"Pediste tu voz, pero faltan {MI_VOZ_WAV} y/o {MI_VOZ_TXT}. Lee voz/COMO_CLONAR_TU_VOZ.md")
        return True
    if modo in ("sistema", "gratis", "edge"):
        return False
    return hay


def voz_clonada(texto, wav_salida, velocidad=None):
    """Genera `texto` con tu voz (OmniVoice) en wav_salida (mono 44,1 kHz).
    Devuelve [(palabra, inicio_s, duracion_s), ...] con los tiempos de cada palabra."""
    py = os.environ.get("OMNIVOICE_PYTHON") or sys.executable
    vel = velocidad or float(os.environ.get("VOZ_VELOCIDAD") or 1.0)
    js = os.path.splitext(wav_salida)[0] + ".palabras.json"
    r = subprocess.run([py, CLONAR, "--texto", texto, "--salida", wav_salida, "--json", js,
                        "--ref", MI_VOZ_WAV, "--velocidad", str(vel)])
    if r.returncode != 0 or not os.path.exists(js):
        raise SystemExit("Falló la voz clonada. Revisa que omnivoice esté instalado (voz/COMO_CLONAR_TU_VOZ.md).")
    return [tuple(x) for x in json.load(open(js, encoding="utf-8"))]


# ------------------------------------------------------------ fuentes (Mac / Windows / Linux)
_BUSCAR = [
    "/System/Library/Fonts/Supplemental", "/System/Library/Fonts", "/Library/Fonts",
    os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts"),
    os.path.join(os.path.expanduser("~"), "AppData", "Local", "Microsoft", "Windows", "Fonts"),
    "/usr/share/fonts/truetype/dejavu", "/usr/share/fonts/truetype/liberation", "/usr/share/fonts/TTF",
]
_PARECIDAS = [  # (pedazo del nombre de la fuente de Mac, alternativas en Windows/Linux)
    ("arial black", ["ariblk.ttf", "arialbd.ttf"]), ("rounded", ["arialbd.ttf"]), ("arial unicode", ["seguisym.ttf", "arial.ttf"]),
    ("arial bold", ["arialbd.ttf"]), ("impact", ["impact.ttf"]), ("chalkduster", ["comicbd.ttf"]),
    ("chalkboard", ["comicbd.ttf", "comic.ttf"]), ("marker", ["comicbd.ttf"]), ("noteworthy", ["comic.ttf"]),
    ("bradley", ["comicbd.ttf"]), ("georgia", ["georgiab.ttf"]), ("times", ["timesbd.ttf"]),
    ("courier", ["courbd.ttf"]), ("menlo", ["consolab.ttf", "courbd.ttf"]), ("typewriter", ["courbd.ttf"]),
    ("futura", ["segoeuib.ttf", "arialbd.ttf"]), ("avenir", ["segoeuib.ttf", "arialbd.ttf"]),
    ("helvetica", ["arialbd.ttf"]), ("copperplate", ["georgiab.ttf"]), ("papyrus", ["papyrus.ttf", "georgiab.ttf"]),
    ("trattatello", ["georgiai.ttf"]), ("herculanum", ["georgiab.ttf"]), ("luminari", ["georgiab.ttf"]),
    ("baskerville", ["georgiab.ttf"]), ("rockwell", ["rockb.ttf", "georgiab.ttf"]), ("silom", ["consolab.ttf"]),
]
_GENERICAS = ["arialbd.ttf", "Arial Bold.ttf", "DejaVuSans-Bold.ttf", "LiberationSans-Bold.ttf"]


def _alternativas(nombre):
    base = os.path.basename(str(nombre)).lower()
    for pedazo, alts in _PARECIDAS:
        if pedazo in base:
            yield from alts
    yield from _GENERICAS


def parchear_fuentes():
    """Si una fuente de Mac no existe (Windows/Linux), usa una parecida en vez de fallar."""
    from PIL import ImageFont
    if getattr(ImageFont.truetype, "_parcheada", False):
        return
    original = ImageFont.truetype

    def truetype(font=None, size=10, index=0, encoding="", layout_engine=None):
        try:
            return original(font, size, index=index, encoding=encoding, layout_engine=layout_engine)
        except (OSError, ValueError):
            pass
        for alt in _alternativas(font):
            for d in _BUSCAR:
                p = os.path.join(d, alt)
                if os.path.exists(p):
                    try:
                        return original(p, size)
                    except OSError:
                        pass
        return ImageFont.load_default(size)

    truetype._parcheada = True
    ImageFont.truetype = truetype
