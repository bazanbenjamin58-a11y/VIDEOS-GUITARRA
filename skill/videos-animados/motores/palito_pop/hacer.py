"""Motor de producción "Palito pop" (videos de ~2 min).  NN = número del episodio (01, 02, ...)

Uso:  python hacer.py NN voz                 voz línea por línea (lineas.json -> timeline.json)
      python hacer.py NN seco                valida palabras clave y lista escenas
      python hacer.py NN esc I [n]           n fotos repartidas en la escena I  -> trabajo/palito_pop/epNN/esc_I.jpg
      python hacer.py NN fotos t1,t2,...     fotos en esos segundos
      python hacer.py NN render [procesos]   video final -> listos/NN TITULO/NN TITULO.mp4
      python hacer.py NN audio               sólo la mezcla de audio (para medir)
      python hacer.py NN parte i f0 f1       (interno)
Dónde busca el episodio (epNN.py y epNN_lineas.json):
  1) <carpeta de trabajo>/episodios/   (aquí van los tuyos)
  2) ejemplos/ de esta skill           (01-04, de muestra)
La carpeta de trabajo es ~/VideosAnimados o la variable VIDEOS_ANIMADOS (ver ../ajustes.py)."""
import sys, os, importlib, subprocess, json, glob
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.dirname(AQUI))
import ajustes
EPISODIOS = os.path.join(ajustes.CARPETA, 'episodios')
for d in (os.path.join(AQUI, 'ejemplos'), EPISODIOS):
    sys.path.insert(0, d)
import pop
from pop import *

BASE = ajustes.LISTOS
RW = os.path.join(ajustes.TRABAJO, 'palito_pop')

def buscar(nn):
    for d in (EPISODIOS, os.path.join(AQUI, 'ejemplos')):
        if os.path.exists(os.path.join(d, f'ep{nn}.py')):
            return d
    raise SystemExit(f'No encuentro ep{nn}.py ni en {EPISODIOS} ni en ejemplos/')

def main():
    nn = sys.argv[1]; modo = sys.argv[2]
    wd = ajustes.carpeta(RW, f'ep{nn}'); d = buscar(nn)
    if modo == 'voz':
        lin = os.path.join(d, f'ep{nn}_lineas.json')
        subprocess.run([sys.executable, os.path.join(AQUI, 'voz.py'), lin, wd], check=True); return
    if not os.path.exists(os.path.join(wd, 'timeline.json')):
        raise SystemExit(f'Primero la voz:  python hacer.py {nn} voz')
    EP = importlib.import_module(f'ep{nn}')
    K = Tiempo(wd, EP)
    if hasattr(EP, 'inicio'): EP.inicio(K)
    if modo == 'seco':
        ev = en_seco(K)
        print(f'dur={K.dur:.2f}s  sonidos={len(ev)}')
        for S in K.E: print(f'  esc {S.i:2d} {S.a:6.2f}-{S.b:6.2f} ({S.b - S.a:5.2f}s) {S.fn.__name__}')
    elif modo == 'esc':
        S = K.E[int(sys.argv[3])]; n = int(sys.argv[4]) if len(sys.argv) > 4 else 6
        ts = [S.a + 0.25 + (S.b - S.a - 0.5) * i / (n - 1) for i in range(n)]
        print(fotos(K, ts, f'{wd}/esc_{S.i}.jpg'))
    elif modo == 'fotos':
        ts = [float(x) for x in sys.argv[3].split(',')]
        print(fotos(K, ts, f'{wd}/fotos.jpg'))
    elif modo == 'parte':
        render_parte(K, int(sys.argv[4]), int(sys.argv[5]), f'{wd}/parte_{int(sys.argv[3]):02d}.mp4')
    elif modo in ('render', 'audio'):
        procs = int(sys.argv[3]) if len(sys.argv) > 3 else 3
        ev = en_seco(K); wav = f'{wd}/mix.wav'; med = mezcla(K, ev, wav)
        vid = f'{wd}/video.mp4'
        if modo == 'render':
            N = int(round(K.dur * FPS)); cortes = [N * i // procs for i in range(procs + 1)]
            for p in glob.glob(f'{wd}/parte_*.mp4'): os.remove(p)
            ps = [subprocess.Popen([sys.executable, os.path.abspath(__file__), nn, 'parte', str(i), str(cortes[i]), str(cortes[i + 1])]) for i in range(procs)]
            for p in ps:
                if p.wait() != 0: raise SystemExit('falló una parte')
            with open(f'{wd}/lista.txt', 'w') as fh:
                for i in range(procs): fh.write(f"file '{wd}/parte_{i:02d}.mp4'\n")
            subprocess.run([FF, '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{wd}/lista.txt', '-c', 'copy', vid], check=True)
        r = subprocess.run([FF, '-hide_banner', '-i', wav, '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
        j = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
        af = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:"
              f"measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
        carpeta = ajustes.carpeta(BASE, f'{nn} {EP.TITULO}')
        out = f'{carpeta}/{nn} {EP.TITULO}.mp4'; tmp = f'{wd}/final_tmp.mp4'
        subprocess.run([FF, '-y', '-loglevel', 'error', '-i', vid, '-i', wav, '-af', af, '-ar', '48000', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
                        '-t', f'{K.dur:.3f}', '-movflags', '+faststart', tmp], check=True)
        os.replace(tmp, out)
        # medir el archivo final: durante la voz vs en las pausas
        raw = subprocess.run([FF, '-loglevel', 'error', '-i', out, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
        a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768; m_ = mascara(K, len(a)); g = ~m_; g[:int(0.3 * SR)] = False
        print('FINAL  durante la voz %.1f dB RMS | en pausas %.1f dB RMS | diferencia %.1f dB' % (db(a[m_]), db(a[g]), db(a[m_]) - db(a[g])))
        print('OK ->', out, f'{K.dur:.1f}s')

if __name__ == '__main__':
    main()
