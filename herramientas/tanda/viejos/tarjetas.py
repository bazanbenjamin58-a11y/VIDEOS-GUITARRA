"""hoja para revisar las tarjetas de un video en su momento más lleno: tarjetas.py salida.jpg NN NN ...   (la voz tiene que estar guardada)
cuadros: gancho (1,0 s) y cada tarjeta justo antes de irse. ANCHO=480 por cuadro, COL=6 por fila"""
import sys, os, importlib.util, subprocess
SC = os.environ['SC']; R = '/home/user/videos-guitarra/'
os.environ['VIDEOS_ANIMADOS'] = SC + '/va'; os.environ.setdefault('PLANO', '1')
sys.path.insert(0, R + 'proyectos'); sys.path.insert(0, R + 'skill/videos-animados/motores/estilos_2d'); sys.path.insert(0, R + 'herramientas')
args = sys.argv[:]; sys.argv = ['x']
from PIL import Image, ImageDraw
AN, COL = int(os.environ.get('ANCHO', 480)), int(os.environ.get('COL', 6))


def uno(n):
    import gemini_voz as gv, palitos as p, urllib.request
    urllib.request.urlopen = None  # nunca pedir voces desde acá
    ruta = R + f'proyectos/{n}/video.py'
    gv.VOZ, gv.ESTILO = 'Charon', gv.estilo_del_video(ruta)
    import comun, glob
    of = comun.fondo
    if not hasattr(comun, '_de_prueba'):
        comun._de_prueba = True

        def fondo(n):  # si todavía no está el final, sirve la vista previa
            if glob.glob(comun.FONDOS + f'fondo_{n:02d}_*.jpg'): return of(n)
            g = glob.glob(SC + f'/f3/fondo_{n:02d}_*.jpg')
            return Image.open(g[0]).convert('RGB').resize((p.W * p.SS, p.H * p.SS), Image.LANCZOS)
        comun.fondo = fondo
    spec = importlib.util.spec_from_file_location('video', ruta); mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    cfg = mod.CFG; rate = cfg.get('rate', '+0%'); base = os.path.join(p.TMP, f'tarj_{n}')
    for _ in range(4):
        a, words = gv.tts_gemini(cfg['texto'], 'Charon', rate, '+0Hz', base); vd = len(a) / p.SR; lim = cfg.get('max_voz', 9.6)
        if vd <= lim: break
        r = int(rate.replace('%', '')) + int(-(-((vd / lim - 1) * 100) // 1)) + 2; rate = f'+{r}%' if r >= 0 else f'{r}%'
    lead = cfg.get('lead', .25); dur = min(max(cfg.get('min_dur', 9.4), lead + vd + cfg.get('tail', .7)), cfg.get('max_dur', max(10.9, lim + 1.3)))
    for w in words: w['t0'] += lead; w['t1'] += lead
    nfr = int(round(dur * p.FPS)); ctx = p.Ctx()
    ctx.num, ctx.cfg, ctx.words, ctx.dur, ctx.lead, ctx.voice_dur, ctx.nfr = n, cfg, words, dur, lead, vd, nfr
    ctx.env = p.envelope(a, nfr, lead); ctx.mouth = lambda t: float(ctx.env[min(nfr - 1, max(0, int(t * p.FPS)))])
    N = p._norm

    def wt(sub, k=0, end=False, exact=False):
        P = [N(q) for q in sub.split() if N(q)]; m = len(P)

        def va(i):
            w = [N(x['w']) for x in words[i:i + m]]
            if exact or len(w) < m: return w == P
            if m == 1: return P[0] in w[0]
            return w[0].endswith(P[0]) and w[1:-1] == P[1:-1] and w[-1].startswith(P[-1])
        h = [i for i in range(len(words)) if va(i)]
        if not h: raise KeyError(sub)
        i = h[min(k, len(h) - 1)]
        return words[i + m - 1]['t1'] if end else words[i]['t0']
    ctx.wt = wt; mod.setup(ctx); subs = p.Subs(words, cfg.get('sub', {})); out = []
    ts = [1.0] + sorted({round((c['tb'] or dur - 1.45) - .32, 2) for c in ctx.cards})
    if os.environ.get('CORTO'): ts = ts[1:-1]
    for t in ts:
        img, cam = mod.frame(ctx, t)
        if hasattr(mod, 'post'): img = mod.post(ctx, t, img) or img
        if cfg.get('subs', True): (mod.draw_subs(ctx, t, img, subs) if hasattr(mod, 'draw_subs') else subs.draw(img, t))
        if hasattr(mod, 'final'): img = mod.final(ctx, t, img) or img
        img = img.convert('RGB').resize((AN, AN * 16 // 9), Image.LANCZOS); ImageDraw.Draw(img).text((6, 6), f'{n}  {t:.1f}s', fill=(255, 255, 0)); out.append(img)
    return out


if __name__ == '__main__':
    if len(args) == 3 and args[1].endswith('.d'):  # un solo video, a una carpeta
        for i, im in enumerate(uno(int(args[2]))): im.save(f'{args[1]}/{int(args[2])}_{i}.png')
        sys.exit()
    import tempfile
    d = tempfile.mkdtemp(suffix='.d', dir=SC + '/t23'); ims = []
    for n in args[2:]:
        r = subprocess.run(['nice', '-n', '3', sys.executable, __file__, d, n], capture_output=True, text=True)
        f = sorted((x for x in os.listdir(d) if x.startswith(n + '_')), key=lambda x: int(x.split('_')[1][:-4]))
        print(n, len(f), r.stderr.strip().split('\n')[-1] if not f else '')
        ims += [Image.open(f'{d}/{x}').convert('RGB') for x in f]
    h = AN * 16 // 9; o = Image.new('RGB', (AN * COL, h * ((len(ims) + COL - 1) // COL)))
    for i, im in enumerate(ims): o.paste(im, (i % COL * AN, i // COL * h))
    o.save(args[1], quality=86)
    import shutil; shutil.rmtree(d)
