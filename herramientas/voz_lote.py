#!/usr/bin/env python3
"""Pide a Gemini varias voces en un solo pedido y las separa: el cupo gratis cuenta pedidos (10 por día y por modelo), no palabras.

Uso:  WHISPER_DIR=... python-con-faster-whisper herramientas/voz_lote.py 179 180 182          (un pedido con esos tres guiones)
      ... voz_lote.py --prueba 166 167 168     (no pide nada: pega voces ya guardadas y prueba que las separe bien)
Reconoce las palabras con faster-whisper, busca dónde termina cada guion y dónde arranca el siguiente, y corta en el silencio
del medio. Guarda cada voz con el mismo nombre que usaría gemini_voz.py, así que el resto del trabajo no cambia.
Un guion que no se puede separar con seguridad no se guarda (se pide solo más adelante). Sale con 3 si todos los modelos dan 429.
"""
import base64, difflib, hashlib, io, json, os, re, sys, time, unicodedata, urllib.error, urllib.request, wave

import numpy as np

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = REPO + "/trabajo/estilos_2d"
BASE = "https://generativelanguage.googleapis.com/v1beta/models/{}:generateContent"
MODELOS = os.environ.get("MODELOS", "gemini-3.1-flash-tts-preview gemini-3.8-flash-tts gemini-2.5-flash-preview-tts gemini-3.8-flash-lite-tts").split()
VOZ = "Charon"
SR = 24000
# la misma indicación que gemini_voz.py: forma parte del nombre con que se guarda cada voz
ESTILO = re.search(r'"energica": ("(?:.|\n)*?"),\n\}', open(REPO + "/herramientas/gemini_voz.py", encoding="utf-8").read()).group(1)
ESTILO = "".join(json.loads(p) for p in re.findall(r'"(?:[^"\\]|\\.)*"', ESTILO))
LOTE = ("Read these {n} separate Spanish texts from Argentina aloud, in a Rioplatense accent, like an enthusiastic, high-energy viral "
        "short-video narrator: fast pace, lively and expressive, punchy emphasis on key words, short dramatic pause before the reveal, "
        "sounding excited and talking directly to the viewer. Keep the same energy in every text and leave two seconds of silence between "
        "one text and the next. Read only the texts after the colon, nothing else:\n")


def norma(s):
    s = "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]", "", s)


def guion(n):
    s = open(f"{REPO}/proyectos/{n}/video.py", encoding="utf-8").read()
    return eval(re.search(r"texto=('.*?'|\".*?\")\)\n", s).group(1))


def archivo(texto):
    return f"{CACHE}/gemini_{VOZ}_{hashlib.sha1(f'{VOZ}|{ESTILO}{texto}'.encode()).hexdigest()[:16]}.pcm"


def pide(textos):
    cuerpo = LOTE.format(n=len(textos)) + "\n\n\n".join(textos) if len(textos) > 1 else ESTILO + textos[0]
    body = json.dumps({"contents": [{"parts": [{"text": cuerpo}]}], "generationConfig": {"responseModalities": ["AUDIO"],
                       "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOZ}}}}}).encode()
    agotados = 0
    for m in MODELOS:
        for intento in (0, 1):
            try:
                r = json.load(urllib.request.urlopen(urllib.request.Request(BASE.format(m), data=body, headers={"Content-Type": "application/json"}), timeout=280))
                p = r["candidates"][0]["content"]["parts"][0]["inlineData"]
            except urllib.error.HTTPError as e:
                det = e.read().decode("utf-8", "replace")
                if e.code == 429 and "PerDay" not in det and not intento:
                    time.sleep(45)          # límite por minuto: vuelve enseguida
                    continue
                print(f"   {m}: {e.code} {'cupo del día' if 'PerDay' in det else det[:90]!r}", flush=True)
                agotados += e.code == 429
                break
            except (KeyError, IndexError, TimeoutError, urllib.error.URLError) as e:
                print(f"   {m}: sin audio ({type(e).__name__})", flush=True)
                continue
            d = base64.b64decode(p["data"])
            if "wav" in p.get("mimeType", ""):
                with wave.open(io.BytesIO(d)) as w:
                    assert (w.getsampwidth(), w.getnchannels(), w.getframerate()) == (2, 1, SR), "formato wav inesperado"
                    d = w.readframes(w.getnframes())
            return np.frombuffer(d[:len(d) // 2 * 2], "<i2"), m
    if agotados == len(MODELOS):
        print("CORTO: sin cupo en ningún modelo", flush=True)
        sys.exit(3)
    sys.exit("ningún modelo dio audio")


def separa(a, textos):
    """devuelve [(pcm o None, motivo)] por guion"""
    from faster_whisper import WhisperModel
    M = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=2, download_root=os.environ.get("WHISPER_DIR"))
    x = a.astype(np.float32) / 32768
    x = np.interp(np.arange(0, len(x), 1.5), np.arange(len(x)), x).astype(np.float32)
    W = [w for s in M.transcribe(x, language="es", word_timestamps=True, condition_on_previous_text=False)[0] for w in s.words]
    oido = [norma(w.word) for w in W]
    todo, de = [], []
    for i, t in enumerate(textos):
        for p in t.split():
            if norma(p):
                todo.append(norma(p))
                de.append(i)
    par = [(b.a + k, b.b + k) for b in difflib.SequenceMatcher(None, todo, oido, autojunk=False).get_matching_blocks() for k in range(b.size)]
    H = SR // 100
    e = np.sqrt(np.convolve(a.astype(float) ** 2, np.ones(H) / H, "same"))[::H]
    umbral = max(60, .02 * np.percentile(e, 99))

    def pausa(t0, t1):
        """la pausa más larga entre dos momentos: (centésimas, inicio)"""
        k0, k1 = max(0, int(t0 * 100)), min(len(e), int(t1 * 100))
        mejor, i, q = (0, k0), 0, e[k0:k1] < umbral
        while i < len(q):
            j = i
            while j < len(q) and q[j]:
                j += 1
            mejor = max(mejor, (j - i, k0 + i))
            i = j + 1
        return mejor
    datos = []
    for i, t in enumerate(textos):
        idx = [k for k, d in enumerate(de) if d == i]
        m = [(p, q) for p, q in par if idx[0] <= p <= idx[-1]]
        datos.append(dict(n=len(idx), ok=len(m) / len(idx), ini=m[0][0] - idx[0] if m else 99, fin=idx[-1] - m[-1][0] if m else 99,
                          t0=W[m[0][1]].start if m else None, t1=W[m[-1][1]].end if m else None))
    cortes = []
    for i in range(len(textos) + 1):
        if i == 0:
            t0, t1 = 0, datos[0]["t0"]
            largo, k = pausa(max(0, (t1 or 0) - 1.6), (t1 or 0) + .12) if t1 else (0, 0)
            cortes.append((max(0, (k + largo) * H - int(.05 * SR)) if largo >= 12 else 0, True))
        elif i == len(textos):
            cortes.append((len(a), True))
        else:
            p, q = datos[i - 1], datos[i]
            if p["t1"] is None or q["t0"] is None:
                cortes.append((None, False))
                continue
            largo, k = pausa(p["t1"] - .35, q["t0"] + .35)
            cortes.append(((k + largo // 2) * H, largo >= 28))
    sale = []
    for i, d in enumerate(datos):
        (c0, b0), (c1, b1) = cortes[i], cortes[i + 1]
        if d["ok"] < .7 or d["ini"] > 3 or d["fin"] > 3:
            sale.append((None, f"no coincide con el guion ({d['ok']:.0%}, faltan {d['ini']} al principio y {d['fin']} al final)"))
        elif not (b0 and b1):
            sale.append((None, "no hay una pausa clara en el borde"))
        else:
            v = a[c0:c1]
            on = np.where(np.abs(v) > .01 * np.abs(v).max())[0]
            v = v[max(0, on[0] - int(.05 * SR)):on[-1] + int(.12 * SR)]
            r = len(v) / SR / d["n"]
            sale.append((v, f"{len(v) / SR:.1f}s, coincide {d['ok']:.0%}") if .22 <= r <= .50 else (None, f"ritmo raro: {r:.2f} s por palabra"))
    return sale


if __name__ == "__main__":
    prueba = "--prueba" in sys.argv
    nums = [x for x in sys.argv[1:] if x.isdigit()]
    if not prueba:
        nums = [n for n in nums if not os.path.exists(archivo(guion(n)))]
    if not nums:
        sys.exit(0)
    textos = [guion(n) for n in nums]
    if prueba:
        s = np.zeros(int(.7 * SR), "<i2")
        partes = [np.fromfile(archivo(t), "<i2") for t in textos]
        a, m = np.concatenate([z for p in partes for z in (p, s)]), "prueba"
    else:
        a, m = pide(textos)
    print(f"{m}: {len(a) / SR:.1f}s para {len(nums)} guiones", flush=True)
    malos = 0
    for k, (n, t, (v, nota)) in enumerate(zip(nums, textos, separa(a, textos))):
        malos += v is None
        if prueba:
            nota += f" (original {len(partes[k]) / SR:.1f}s)"
        elif v is not None:
            v.astype("<i2").tofile(archivo(t) + ".tmp")
            os.replace(archivo(t) + ".tmp", archivo(t))
        print(f"  {n}: {'BIEN' if v is not None else 'NO SE GUARDA'}, {nota}", flush=True)
    if malos and not prueba:
        os.makedirs(REPO + "/trabajo/lotes", exist_ok=True)
        a.astype("<i2").tofile(f"{REPO}/trabajo/lotes/lote_{'_'.join(nums)}.pcm")   # queda para revisarla a mano
    sys.exit(9 if malos else 0)
