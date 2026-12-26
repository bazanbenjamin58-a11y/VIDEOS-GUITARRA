"""Control del audio en TikTok: baja la copia publicada y la compara con nuestro archivo, medio segundo por medio segundo.

python3 herramientas/tiktok_audio.py           controla todos los "enviado" de la cola y marca "publicado" los que están limpios
python3 herramientas/tiktok_audio.py 32 48     controla esos números (no marca nada)
Nació porque el 11/12/2026 al #48 se le pegó un sonido ajeno ("Vacuum cleaner… sucking sound") y la voz quedó 6 dB más baja.
Se compara hasta 4000 Hz: más arriba TikTok reconstruye los agudos al comprimir y nunca coinciden."""
import json, os, re, subprocess, sys, tempfile, time, unicodedata
from concurrent.futures import ThreadPoolExecutor
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import publica as P

PERFIL, SR, CORTE, MINIMO = 'https://www.tiktok.com/@mundo.guitarrab', 44100, 4000, .9


def corre(*a, t=90):
    return subprocess.run(a, capture_output=True, timeout=t)


def yt(*a):
    return corre(sys.executable, '-m', 'yt_dlp', '-q', '--no-warnings', *a)


def limpio(s):
    s = unicodedata.normalize('NFD', s.lower())
    return re.sub(r'[^a-z0-9]+', ' ', ''.join(c for c in s if not unicodedata.combining(c))).strip()


def onda(origen):
    return np.frombuffer(corre('ffmpeg', '-v', 'error', '-i', origen, '-vn', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-').stdout, np.float32).astype(float)


def graves(x):
    X = np.fft.rfft(x); X[np.fft.rfftfreq(len(x), 1 / SR) > CORTE] = 0
    return np.fft.irfft(X, len(x))


def compara(o, t):
    """(volumen en dB contra el nuestro, [(segundo, parecido)]) sin contar los silencios."""
    n = 1 << int(np.ceil(np.log2(len(o) + len(t))))
    c = np.fft.irfft(np.fft.rfft(t, n) * np.conj(np.fft.rfft(o, n)), n)
    k = int(np.argmax(np.abs(c))); k = k if k < n / 2 else k - n
    o, t = (o, t[k:]) if k >= 0 else (o[-k:], t)
    m, H, bajo = min(len(o), len(t)), SR // 2, 10 ** (-38 / 20)
    o, t = graves(o[:m]), graves(t[:m]); filas = []
    for i in range(m // H):
        a, b = o[i * H:(i + 1) * H], t[i * H:(i + 1) * H]
        if a.std() > bajo or b.std() > bajo: filas.append((i / 2, float(np.corrcoef(a, b)[0, 1])))
    return 20 * np.log10(abs((o * t).sum() / (o * o).sum())), filas


def controla(v, lista):
    """(estado, texto): 'limpio', 'alerta' o 'falta' (todavía no está en el perfil o no se pudo bajar)."""
    nom = f"#{v['num']} {v['titulo']}"
    vid = next((i for i, t in lista if limpio(t).startswith(limpio(v['titulo'])[:30])), None)
    if not vid: return 'falta', f'{nom}: todavía no aparece en el perfil'
    url = f'{PERFIL}/video/{vid}'
    with tempfile.TemporaryDirectory() as d:
        for i in range(5):  # TikTok a veces responde sin los formatos: se insiste
            q = yt('-J', '--no-simulate', '-f', 'b[ext=mp4]/b', '-o', d + '/tt.mp4', url)
            if q.returncode == 0 and os.path.exists(d + '/tt.mp4'): break
            time.sleep(2)
        info = json.loads(q.stdout or b'{}'); corre('curl', '-s', '-o', d + '/o.mp4', v['url'])
        o, t = onda(d + '/o.mp4'), onda(d + '/tt.mp4')
    if not len(t) or not len(o): return 'falta', f'{nom}: no pude bajar la copia de TikTok {url}'
    vol, filas = compara(o, t); malos = [s for s, c in filas if c < MINIMO]
    dato = f"{nom}\n   {url} | sonido: {info.get('track')} (de {info.get('artist')}) | parecido mínimo {min(c for _, c in filas):.2f} | volumen {vol:+.1f} dB | vistas {info.get('view_count')}"
    if malos or vol < -4: return 'alerta', f"ALERTA, el audio no es el nuestro en los segundos {malos or 'de todo el video (volumen)'}: {dato}"
    return 'limpio', 'AUDIO LIMPIO ' + dato


if __name__ == '__main__':
    try: import yt_dlp  # noqa: F401
    except ImportError: corre(sys.executable, '-m', 'pip', 'install', '-q', '--break-system-packages', 'yt-dlp', t=180)
    crudo, C = P.lee(); pedidos = sys.argv[1:]
    V = [v for v in C if (v['num'] in pedidos if pedidos else v.get('tiktok') == 'enviado')]
    if not V: sys.exit('No hay nada para controlar en TikTok.')
    crudas = [l.split('\t', 2) for l in yt('--flat-playlist', '--playlist-end', '40', '--print', '%(id)s\t%(view_count)s\t%(title)s', PERFIL).stdout.decode().splitlines() if l.count('\t') > 1]
    lista = [(i, t) for i, _, t in crudas]
    if crudas: print('Vistas de los últimos en TikTok: ' + ' | '.join(f'{n} {t[:28]}' for _, n, t in crudas[:6]))
    with ThreadPoolExecutor(3) as ex: R = list(ex.map(lambda v: controla(v, lista), V))
    for _, texto in R: print(texto)
    if not pedidos and any(e != 'falta' for e, _ in R):
        crudo, C = P.lee(); d = {v['num']: e for v, (e, _) in zip(V, R) if e != 'falta'}
        for v in C:
            if v['num'] in d: v['tiktok'] = 'publicado' if d[v['num']] == 'limpio' else 'audio_mal'
        P.graba(crudo, C); P.sube('TikTok: audio controlado de ' + ', '.join('#' + n for n in d))
