"""Motor 'Palito pop' para videos verticales de ~2 minutos por escenas.

Un episodio (epNN.py) define:
    TITULO, PASOS (cuántos pasos numerados), ESCENAS = [(linea_inicial, funcion, opciones), ...]
Cada escena es una función  fn(S, t) -> img  (1080x1920 RGB) que dibuja TODO el cuadro en función de t.
    S.a / S.b       inicio y fin de la escena (s)
    S.w('pal', n)   momento en que se dice la n-ésima palabra que empieza por 'pal' (sólo en las líneas de la escena)
    S.l(i)          inicio de la i-ésima línea de la escena
    S.cam = (zoom, cx, cy)   cámara (se aplica después de dibujar)
    S.post.append(fn)        cosas de interfaz que se dibujan después de la cámara (tarjetas)
Los efectos de sonido se registran con fxr(t, 'pop') desde las mismas escenas (pasada en seco).
"""
import os, sys, json, math, re, wave, subprocess
from motor import *
from cosas import *

VIO = (98, 76, 230); NOCHE = (26, 22, 74); ROSA = (255, 92, 138); AMA = (255, 206, 52); TEAL = (38, 206, 190); MAR = (30, 26, 78); BLA = (255, 255, 255)
VERDE = (60, 210, 120); GRIS = (150, 150, 175); AZUL = (64, 170, 255); NAR = (255, 150, 70); CAFE = (150, 84, 62); CAFE2 = (104, 56, 50)
PAJA = (255, 238, 176); ROJO = (240, 60, 70); BARRO = (226, 112, 72); CELESTE = (170, 222, 255); VERDE2 = (30, 160, 96); PLOMO = (205, 205, 222)
SUELO = 1300          # línea de los pies
GT = SUELO - 22       # borde superior del suelo

VOZ_RMS = 10 ** (-18 / 20)      # la voz se normaliza a -18 dB RMS
RUIDOSOS = {'agua', 'grava', 'whoosh', 'soplo', 'chis', 'pala', 'rasga', 'trueno', 'estatica', 'paso'}   # efectos tipo ruido: no se usan

# ------------------------------------------------------------------ registro de sonidos
REG = None
def fxr(t, nombre, vol=0.7, **kw):
    if REG is not None: REG.add((round(float(t), 2), nombre, vol, tuple(sorted(kw.items()))))

def fx2(nombre, seed=0, **k):
    if nombre == 'agua':
        d = k.get('d', 1.0); n = blanco(d, seed); tt = np.arange(len(n)) / SR
        rng = np.random.default_rng(seed + 5); mod = np.interp(tt, np.linspace(0, d, int(d * 14) + 2), 0.55 + 0.45 * rng.random(int(d * 14) + 2))
        y = filtro(n, 900, 5200) * mod * 1.6
        for i in range(int(d * 7)): poner(y, fx('gota', seed + i) * 0.35, rng.random() * max(0.05, d - 0.15))
        return (y * env(len(y), 0.08, 0.2)).astype(np.float32)
    if nombre == 'pala':
        d = 0.24; t = np.linspace(0, 1, int(d * SR))
        return (filtro(blanco(d, seed), 500, 2600) * np.sin(np.pi * t) ** 0.7 * 1.5).astype(np.float32)
    if nombre == 'tum':
        return fx('golpe', seed, f=70)
    if nombre == 'martillo':
        a = fx('golpe', seed, f=190); b = fx('click', seed); a[:len(b)] += b * 0.6; return a
    if nombre == 'chis':
        d = k.get('d', 0.5); t = np.linspace(0, 1, int(d * SR))
        return (filtro(blanco(d, seed), 3000, 9000) * (1 - t) ** 1.5 * 1.4).astype(np.float32)
    if nombre == 'grava':
        d = k.get('d', 0.7); rng = np.random.default_rng(seed); y = np.zeros(int(d * SR), np.float32)
        for i in range(int(d * 40)): poner(y, fx('click', seed + i) * (0.3 + 0.7 * rng.random()), rng.random() * (d - 0.06))
        return y
    if nombre == 'sube':
        d = k.get('d', 0.35); t = np.arange(int(d * SR)) / SR; f = 300 + 700 * (t / d) ** 2
        return (np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), 0.02, 0.1) * 0.6).astype(np.float32)
    if nombre == 'baja':
        d = k.get('d', 0.35); t = np.arange(int(d * SR)) / SR; f = 900 - 600 * (t / d)
        return (np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), 0.02, 0.1) * 0.6).astype(np.float32)
    return fx(nombre, seed, **k)

MUS['pop_a'] = dict(bpm=108, acordes=[[60, 64, 67], [67, 71, 74], [69, 72, 76], [65, 69, 72]], pad=0.25, arp=('pluck', [0, 1, 2, 1, 0, 2, 1, 2], 0.5, 12), bajo=[0, 2], kick=[0, 2], hat=[1, 3])
MUS['pop_b'] = dict(bpm=108, acordes=[[65, 69, 72], [60, 64, 67], [62, 65, 69], [67, 71, 74]], pad=0.3, arp=('pluck', [0, None, 2, 1, None, 2, 0, 1], 0.5, 12), bajo=[0, 1.5, 2], kick=[0, 2.5], hat=[1, 2, 3])
MUS['pop_c'] = dict(bpm=108, acordes=[[57, 60, 64], [65, 69, 72], [60, 64, 67], [67, 71, 74]], pad=0.3, arp=('campana', [0, None, 1, None, 2, None, 1, 2], 0.3, 12), bajo=[0, 2], hat=[1, 3])
def musica_larga(dur):
    """Alterna tres variantes (mismo tempo) cada 8 compases con fundido."""
    bar = 4 * 60 / 108; sec = 8 * bar; n = int(dur * SR); out = np.zeros(n, np.float32)
    pistas = [musica(dur, m) for m in ('pop_a', 'pop_b', 'pop_c')]
    tt = np.arange(n) / SR
    orden = [0, 1, 0, 2, 1, 0, 2, 1, 0, 2]
    for i in range(int(dur / sec) + 1):
        a, b = i * sec, (i + 1) * sec
        g = np.clip((tt - a + 0.25) / 0.5, 0, 1) * np.clip((b + 0.25 - tt) / 0.5, 0, 1)
        out += pistas[orden[i % len(orden)]][:n] * g.astype(np.float32)
    return out

# ------------------------------------------------------------------ guion / tiempos
def marcados(text):
    """[(palabra_para_mostrar, es_clave, corta_grupo)] con la misma separación que usa voz_omni."""
    out = []; key = False
    for m in re.finditer(r"\*|[\wáéíóúñü°/,.]+", text):
        g = m.group()
        if g == '*': key = not key; continue
        tok = g.strip(',.')
        if not norm(tok): continue
        resto = text[m.end():]
        fin = g[-1] in ',.' or bool(re.match(r"\*?\s*[?!:;,.…]", resto))
        pre = '¿' if re.search(r"¿\*?$", text[:m.start()]) else ''
        post = '?' if re.match(r"\*?\?", resto) else ''
        out.append((pre + tok + post, key, fin))
    return out

class Escena:
    def __init__(s, K, i, l0, l1, fn, op):
        s.K, s.i, s.l0, s.l1, s.fn, s.op = K, i, l0, l1, fn, op
        s.cam = (1.0, W / 2, H / 2); s.post = []
    def w(s, pref, n=1, d=0.0):
        k = norm(pref); c = 0
        for p in s.K.P:
            if s.l0 <= p['li'] < s.l1 and norm(p['txt']).startswith(k):
                c += 1
                if c == n: return p['t0'] + d
        raise KeyError(f'escena {s.i}: palabra no encontrada: {pref} #{n}')
    def l(s, i=0): return s.K.L[min(s.l0 + i, len(s.K.L) - 1)]['a']
    def lf(s, i=0): return s.K.L[min(s.l0 + i, len(s.K.L) - 1)]['b']

class Tiempo:
    def __init__(s, wd, EP):
        tl = json.load(open(os.path.join(wd, 'timeline.json')))
        s.wd = wd; s.P = []; s.L = []
        for li, l in enumerate(tl['lines']):
            mk = marcados(l['text']); ws = l['words']
            if len(mk) != len(ws): print('AVISO: tokens distintos en línea', li, len(mk), len(ws)); mk = [(w[0], False, False) for w in ws]
            ult = l['start']
            for (txt, key, fin), (_, ts, d) in zip(mk, ws):
                t0 = max(l['start'] + ts, ult + 0.04); ult = t0
                s.P.append(dict(txt=txt, t0=t0, t1=max(t0 + 0.08, l['start'] + ts + d), key=key, li=li, fin=fin))
            s.L.append(dict(a=l['start'], b=l['start'] + l['dur'], wav=l['wav']))
        s.dur = round((s.L[-1]['b'] + getattr(EP, 'COLA', 1.6)) * FPS) / FPS
        # voz completa
        n = int(s.dur * SR) + SR; v = np.zeros(n, np.float32)
        for l in s.L:
            a = leer_wav(l['wav']); act = a[np.abs(a) > 0.01]; r = np.sqrt(np.mean(act ** 2)) if len(act) else 1.0
            a = a * (VOZ_RMS / (r + 1e-9)); poner(v, np.tanh(a / 0.9) * 0.9, l['a'])
        s.voz = v[:int(s.dur * SR)]
        nf = int(s.dur * FPS) + 2; e = np.zeros(nf, np.float32); hop = SR // FPS
        for i in range(nf):
            a = i * hop
            if a + hop <= len(s.voz): e[i] = np.sqrt(np.mean(s.voz[a:a + hop] ** 2) + 1e-9)
        s.env = np.clip(e / (np.percentile(e[e > 0.001], 90) + 1e-6), 0, 1.2)
        # escenas
        s.E = []; es = EP.ESCENAS
        for i, (l0, fn, op) in enumerate(es):
            l1 = es[i + 1][0] if i + 1 < len(es) else len(s.L)
            S = Escena(s, i, l0, l1, fn, op)
            S.a = 0.0 if i == 0 else s.L[l0]['a'] - 0.18
            s.E.append(S)
        for i, S in enumerate(s.E): S.b = s.E[i + 1].a if i + 1 < len(s.E) else s.dur
        s.sub = Sub(s.P)
        s.EP = EP
    def escena(s, t):
        for S in s.E:
            if t < S.b: return S
        return s.E[-1]
    def boca(s, t):
        i = int(t * FPS)
        if i < 1 or i >= len(s.env) - 1: return 0.0
        v = 0.5 * s.env[i] + 0.3 * s.env[i - 1] + 0.2 * s.env[i + 1]
        return clamp(v * 1.05) if v > 0.12 else 0.0

# ------------------------------------------------------------------ subtítulos
class Sub:
    def __init__(s, P, y=1500, tam=96, max_ancho=880, max_pal=3, max_car=14):
        s.P, s.y, s.tam, s.max_ancho = P, y, tam, max_ancho
        G = []; cur = []; car = 0
        for i, p in enumerate(P):
            n = len(p['txt'])
            if cur and (len(cur) >= max_pal or car + n > max_car or P[cur[-1]]['li'] != p['li']): G.append(cur); cur = []; car = 0
            cur.append(i); car += n + 1
            if p['fin']: G.append(cur); cur = []; car = 0
        if cur: G.append(cur)
        s.G = G; s.T = []
        for k, g in enumerate(G):
            fin = P[g[-1]]['t1'] + 0.7
            if k + 1 < len(G): fin = min(fin, P[G[k + 1][0]]['t0'] - 0.05)
            s.T.append((P[g[0]]['t0'] - 0.05, fin))
    def dibuja(s, img, t):
        for g, (a, b) in zip(s.G, s.T):
            if a <= t < b: break
        else: return
        P = s.P; tam = s.tam; bd = 11
        txts = [P[i]['txt'].upper() for i in g]
        sp = [sprite(x, 'round', tam, BLA, bd, MAR) for x in txts]
        gap = tam * 0.2
        tot = sum(x.shape[1] for x in sp) + gap * (len(sp) - 1)
        k = min(1.0, s.max_ancho / tot)
        ent = 0.86 + 0.14 * rebote(rampa(t, a, a + 0.14)); al = rampa(t, a, a + 0.07)
        k2 = k * ent; x = W / 2 - tot * k2 / 2
        for n, i in enumerate(g):
            w = sp[n].shape[1] * k2; cx = x + w / 2; x += w + gap * k2
            dicha = t >= P[i]['t0'] - 0.03
            act = dicha and t < (P[i + 1]['t0'] - 0.03 if i + 1 < len(P) and (i + 1) in g else P[i]['t1'] + 0.35)
            if act or (dicha and P[i]['key']):
                e = 1.0 + (0.16 if P[i]['key'] else 0.1) * (1 - rampa(t, P[i]['t0'], P[i]['t0'] + 0.2)) if act else 1.0
                pegar(img, sprite(txts[n], 'round', tam, AMA, bd, MAR), cx, s.y, k2 * e, alpha=al)
            else:
                pegar(img, sp[n], cx, s.y, k2, alpha=al)

# ------------------------------------------------------------------ Monito
def rot2(u, v, a):
    r = math.radians(a); c, s_ = math.cos(r), math.sin(r); return (u * c - v * s_, u * s_ + v * c)
def espejo(p):
    q = {}
    for k, v in p.items():
        if k in ('dy', 'alt'): q[k] = v
        elif k[0] in 'bamp' and k[-1] in 'di' and len(k) == 2: q[k[0] + ('i' if k[1] == 'd' else 'd')] = -v
        else: q[k] = -v
    return q

P_IDLE = dict(bd=12, ad=6, bi=-12, ai=-6)
def p_habla(t, f=1.0, a=1.0):
    return dict(bd=38 * a, ad=118 * a + 16 * math.sin(t * 5.5 * f), bi=-38 * a, ai=-118 * a - 16 * math.sin(t * 5.5 * f + 1.3))
def p_habla1(t):      # una mano explica, la otra descansa
    return dict(bd=34, ad=120 + 18 * math.sin(t * 5), bi=-10, ai=-6)
def p_fiesta(t, t0=0.0):
    u = max(0, t - t0)
    return dict(bd=150, ad=172 + 8 * math.sin(t * 9), bi=-150, ai=-172 - 8 * math.sin(t * 9), dy=70 * abs(math.sin(u * 7)) * (0.35 + 0.65 * (1 - rampa(u, 0, 1.4))))
P_AGACHA = dict(md=65, pd=-40, mi=40, pi=-65, torso=24)          # mirando a la derecha
P_PIENSA = dict(bd=20, ad=165, bi=-14, ai=40, cabeza=-6)
P_JARRAS = dict(bd=50, ad=-40, bi=-50, ai=40)
P_TRISTE = dict(bd=6, ad=2, bi=-6, ai=-2, torso=10, cabeza=14)

class Monito:
    def __init__(s, esc=1.0, relleno=AMA, paja=PAJA, banda=ROSA, fase=0.0):
        s.pl = Pluma(MAR, 22); s.man = Palito(s.pl, 1.0, relleno=relleno, wcab=18, fase=fase); s.esc0 = esc; s.paja = paja; s.banda = banda
    def _esc(s, esc):
        e = esc * s.esc0; s.man.esc = e; s.pl.w = 22 * e; s.man.wcab = 18 * e; return e
    def huesos(s, x, pose, esc=1.0, suelo=SUELO):
        s._esc(esc); return s.man.huesos(x, suelo, pose)
    def manos(s, x, pose, d=None, i=None, esc=1.0, suelo=SUELO, codo_d=None, codo_i=None):
        """Pose con las manos llegando a los puntos d / i (IK)."""
        s._esc(esc); q = dict(pose)
        if d is not None: q = s.man.apunta(x, suelo, q, d, 'd', codo_d)
        if i is not None: q = s.man.apunta(x, suelo, q, i, 'i', codo_i)
        return q
    def dib(s, img, x, pose, t, K=None, dir=0, expr='feliz', mira=None, esc=1.0, suelo=SUELO, boca=None, sombra_=True, vivo=True, sucio=0.0, col=None, sombrero_=True):
        e = s._esc(esc); s.pl.col = col or MAR
        p = dict(pose)
        if vivo:
            p['torso'] = p.get('torso', 0) + 1.6 * math.sin(t * 2.1); p['cabeza'] = p.get('cabeza', 0) + 3.0 * math.sin(t * 1.4 + 1)
        if mira is None: mira = 0.7 * dir
        if boca is None: boca = K.boca(t) if K is not None else 0.0
        if sombra_: elipse(img, (x, suelo + 10 * e), (105 * e, 18 * e), mezc(img[min(H - 1, int(suelo + 10))][int(clamp(x, 0, W - 1))].tolist(), MAR, 0.3))
        J = s.man.dibuja(img, x, suelo, p, t, mira=mira, boca=boca, expr=expr, dir=dir)
        if sucio > 0.02:
            for m in ('mano_d', 'mano_i'):
                circ(img, J[m], 22 * e * sucio + 4, CAFE); circ(img, J[m] + (9 * e, -12 * e), 9 * e * sucio, CAFE2)
        if sombrero_: s.sombrero(img, J)
        return J
    def sombrero(s, img, J):
        c = J['cabeza']; R = J['R']; a = J['ang_cab']; w = max(4, s.pl.w * 0.55)
        def L(u, v):
            x, y = rot2(u * R, v * R, a); return (c[0] + x, c[1] + y)
        copa = [L(0.8 * math.cos(math.radians(g)), -0.62 - 0.78 * math.sin(math.radians(g))) for g in range(0, 181, 12)]
        poli(img, copa, s.paja); polilinea(img, copa, s.pl.col, w, True)
        poli(img, [L(-0.79, -0.86), L(0.79, -0.86), L(0.8, -0.64), L(-0.8, -0.64)], s.banda)
        ala = [L(1.62 * math.cos(math.radians(g)), -0.6 + 0.2 * math.sin(math.radians(g))) for g in range(0, 360, 15)]
        poli(img, ala, s.paja); polilinea(img, ala, s.pl.col, w, True)
    def mano(s, img, J, lado='d'):
        circ(img, J['mano_' + lado], s.pl.w * 0.72, s.pl.col)

def ruta(t, xs, esc=1.0, paso=170):
    """xs=[(t,x),...] -> (x, dir, k_mov, fase).  Registra pasos como sonido."""
    if REG is not None:
        for (t0, x0), (t1, x1) in zip(xs, xs[1:]):
            if x1 != x0:
                n = max(1, int(abs(x1 - x0) / (paso * esc)))
                for i in range(n): fxr(t0 + (i + 0.5) * (t1 - t0) / n, 'paso', 0.45)
    if t <= xs[0][0]: return xs[0][1], 0, 0.0, 0.0
    for (t0, x0), (t1, x1) in zip(xs, xs[1:]):
        if t0 <= t < t1:
            if x1 == x0: return x0, 0, 0.0, 0.0
            u = (t - t0) / (t1 - t0); x = lerp(x0, x1, u)
            k = clamp(min((t - t0) / 0.12, (t1 - t) / 0.12))
            return x, (1 if x1 > x0 else -1), k, x * math.pi / (paso * esc)
    return xs[-1][1], 0, 0.0, 0.0
def andar(t, xs, pose, esc=1.0, amp=26, brazos=26):
    """Devuelve (x, pose, dir): camina mientras x cambia y si no usa 'pose'."""
    x, d, k, f = ruta(t, xs, esc)
    if k > 0: pose = mezcla_pose(pose, camina(f, d, amp, brazos), k)
    return x, pose, d

def con_brazos(cam, base, cuales=('bd', 'ad', 'bi', 'ai')):
    """Pose de caminar 'cam' pero con los brazos de 'base' (para llevar cosas)."""
    return dict(cam, **{k: base.get(k, POSE0[k]) for k in cuales})

# ------------------------------------------------------------------ fondos
TEMAS = {
    'dia': dict(bg=VIO, sol=AMA, forma=TEAL, suelo=ROSA, pt=(140, 120, 250), x1=ROSA, x2=TEAL, nube=(128, 108, 245)),
    'teal': dict(bg=(24, 176, 168), sol=AMA, forma=VIO, suelo=(86, 62, 214), pt=(90, 220, 205), x1=BLA, x2=AMA, nube=(60, 200, 190)),
    'rosa': dict(bg=(236, 70, 120), sol=AMA, forma=VIO, suelo=NOCHE, pt=(255, 130, 165), x1=BLA, x2=AMA, nube=(250, 105, 150)),
    'noche': dict(bg=NOCHE, sol=(240, 240, 255), forma=(30, 90, 130), suelo=(150, 50, 110), pt=(70, 64, 140), x1=ROSA, x2=TEAL, nube=(44, 38, 110)),
    'azul': dict(bg=(52, 120, 240), sol=AMA, forma=ROSA, suelo=(34, 30, 110), pt=(110, 165, 255), x1=BLA, x2=AMA, nube=(90, 150, 250)),
}
def fondo(t, tema='dia', suelo=True, sol=(150, 300, 300), forma=(1010, 1010, 300), seed=0):
    T = TEMAS[tema]; img = np.full((H, W, 3), T['bg'], np.uint8)
    if sol: circ(img, (sol[0] + 12 * math.sin(t * 0.7), sol[1] + 8 * math.cos(t * 0.5)), sol[2], T['sol'])
    for i in range(3):      # nubes tipo píldora que pasan
        y = 250 + i * 210 + 90 * azar(seed, i); v = 22 + 12 * i; x = ((t * v + azar(seed, i, 7) * 1500) % 1500) - 210; w = 150 + 60 * i
        rrect(img, x - w / 2, y - 26, x + w / 2, y + 26, 26, T['nube'])
    if forma: elipse(img, (forma[0], forma[1]), (forma[2], forma[2]), T['forma'], a0=90, a1=270)
    for i in range(6):
        for j in range(5):
            circ(img, (70 + i * 44, 1010 + j * 44 + 6 * math.sin(t * 2 + i)), 7, T['pt'])
    for i, (x, y) in enumerate(((560, 250), (80, 880), (1000, 660))):
        a = t * 40 + i * 30; s = 26
        for b in (0, 90):
            r = math.radians(a + b); linea(img, (x - math.cos(r) * s, y - math.sin(r) * s), (x + math.cos(r) * s, y + math.sin(r) * s), T['x1'] if i != 1 else T['x2'], 12)
    if suelo: rect(img, 0, GT, W, H, T['suelo'])
    return img
def suelo_col(tema='dia'): return TEMAS[tema]['suelo']

# ------------------------------------------------------------------ interfaz
def tarjeta(img, cx, cy, w, h, k, t, fase=0.0, col=BLA, flota=10):
    cy = cy + flota * math.sin(t * 1.8 + fase) + (1 - k) * 60
    w2, h2 = w * k / 2, h * k / 2
    pts = rrect_pts(cx - w2, cy - h2, cx + w2, cy + h2, 40 * k)
    sombra(img, pts, 0, 22, 0.28, 31); poli(img, pts, col)
    return cx, cy
def kpop(t, t0, t1=None, d=0.3):
    if t < t0: return 0.0
    k = pop(t, t0, d)
    if t1 is not None and t > t1: k *= 1 - sube(t, t1, t1 + 0.1)
    return k
def ficha(S, t, t0, cx, cy, w=440, h=230, titulo=None, valor=None, dib=None, t1=None, fase=0.0, tam=64, col_valor=MAR, sfx='pop', icono=0.27):
    """Tarjeta blanca flotante (después de la cámara): icono a la izquierda, rótulo gris y valor grande."""
    if sfx: fxr(t0, sfx, 0.7)
    k = kpop(t, t0, t1)
    def f(im):
        if k < 0.02: return
        x, y = tarjeta(im, cx, cy, w, h, k, t, fase)
        if k < 0.85: return
        tx = x + (w * 0.2 if dib else 0)
        if dib: dib(im, x - w * icono, y)
        cabe = (w * (0.52 if dib else 0.86)) / max(1, ancho(valor, 'round', tam)) if valor else 1.0
        if titulo and valor:
            texto(im, titulo, tx, y - h * 0.2, 'round', 30, GRIS, esc=min(1.0, (w * (0.52 if dib else 0.86)) / max(1, ancho(titulo, 'round', 30))))
            texto(im, valor, tx, y + h * 0.1, 'round', tam, col_valor, esc=min(1.0, cabe, pop(t, t0 + 0.12, 0.25)))
        elif valor: texto(im, valor, tx, y, 'round', tam, col_valor, esc=min(1.0, cabe))
        elif titulo: texto(im, titulo, tx, y, 'round', 34, GRIS)
    S.post.append(f)
def pildora(img, cx, cy, txt, k=1.0, col=MAR, ctxt=BLA, tam=44, fk='round', borde=None):
    if k < 0.03: return
    w = ancho(txt, fk, tam) / 2 + tam * 0.55; h = tam * 0.78
    rrect(img, cx - w * k, cy - h * k, cx + w * k, cy + h * k, h * k, col, borde, 6)
    if k > 0.5: texto(img, txt, cx, cy - tam * 0.04, fk, tam, ctxt, esc=min(1.0, k))
def cota(img, a, b, txt, k, col=BLA, tam=46, dx=0, dy=0, w=8, pc=MAR, pt=AMA):
    """Línea de medida con topes y etiqueta. k 0..1 (se dibuja y luego aparece la etiqueta)."""
    if k <= 0.01: return
    a = np.asarray(a, float); b = np.asarray(b, float); kk = ease(rampa(k, 0, 0.6)); m = (a + b) / 2
    p = m + (a - m) * kk; q = m + (b - m) * kk; d = (b - a) / (np.linalg.norm(b - a) + 1e-6); n = np.array([-d[1], d[0]])
    linea(img, p, q, col, w)
    for e in (p, q): linea(img, e - n * 18, e + n * 18, col, w)
    pildora(img, m[0] + dx, m[1] + dy, txt, rebote(rampa(k, 0.45, 1.0)), pc, pt, tam)
def sello(img, x, y, k, ok=True, r=70):
    """Círculo verde con palomita o rosa con X."""
    if k < 0.02: return
    kk = min(1.15, k); circ(img, (x, y), r * kk + 8, BLA); circ(img, (x, y), r * kk, VERDE if ok else ROJO)
    if ok: palomita(img, x, y, r * 0.9, clamp(k), BLA, r * 0.24)
    elif k > 0.4:
        s = r * 0.42
        linea(img, (x - s, y - s), (x + s, y + s), BLA, r * 0.24); linea(img, (x - s, y + s), (x + s, y - s), BLA, r * 0.24)
def globo(img, x, y, txt, k, col=BLA, ctxt=MAR, tam=50, lado=-1):
    """Globito de texto con piquito hacia abajo."""
    if k < 0.03: return
    w = ancho(txt, 'round', tam) / 2 + 36; h = tam * 0.85
    pts = rrect_pts(x - w * k, y - h * k, x + w * k, y + h * k, 30 * k)
    sombra(img, pts, 0, 14, 0.22, 21); poli(img, pts, col)
    poli(img, [(x + lado * 30 * k, y + h * k - 4), (x + lado * 70 * k, y + h * k + 40 * k), (x + lado * 80 * k, y + h * k - 4)], col)
    if k > 0.6: texto(img, txt, x, y - 2, 'round', tam, ctxt, esc=min(1.0, k))

def chip(img, K, S, t):
    c = S.op.get('chip')
    if not c: return
    prev = K.E[S.i - 1].op.get('chip') if S.i > 0 else None
    k = pop(t, S.a + 0.2, 0.3) if (prev != c and t >= S.a + 0.2) else (1.0 if prev == c else 0.0)
    if k < 0.03: return
    x0, cy, h = 44, 176, 40
    if c[0] == 'paso':
        n, N = c[1], K.EP.PASOS; txt = f'PASO {n}'; tw = ancho(txt, 'round', 42); w = tw + 54 + N * 30 + 16
        x1 = x0 + w * k
        rrect(img, x0, cy - h * k, x1, cy + h * k, h * k, MAR, BLA, 5)
        if k > 0.8:
            texto(img, txt, x0 + 28, cy - 2, 'round', 42, AMA, ancla='l')
            for i in range(N):
                cx = x0 + 28 + tw + 34 + i * 30
                circ(img, (cx, cy), 9 if i + 1 != n else 11 + 2 * math.sin(t * 6), AMA if i < n else (95, 88, 160))
    else:
        txt = c[1]; col = {'mat': TEAL, 'error': ROJO, 'info': VIO}.get(c[0], MAR); ct = MAR if c[0] == 'mat' else BLA
        tw = ancho(txt, 'round', 42); x1 = x0 + (tw + 60) * k
        rrect(img, x0, cy - h * k, x1, cy + h * k, h * k, col, BLA, 5)
        if k > 0.8: texto(img, txt, x0 + 30, cy - 2, 'round', 42, ct, ancla='l')

CT = [AMA, TEAL, ROSA, VIO]
def transicion(img, K, t, d=0.2):
    for S in K.E[1:]:
        c = S.a
        if abs(t - c) < d and not S.op.get('corte'):
            fxr(c - 0.12, 'whoosh', 0.45)
            u = (t - c) / d; k = (u + 1) / 2; i = S.i; c1 = CT[i % 4]; c2 = CT[(i + 1) % 4]; m = i % 4
            if m == 0: x0 = lerp(W, -1.6 * W, k); rect(img, x0, 0, x0 + 1.6 * W, H, c1); rect(img, x0, 0, x0 + 90, H, c2)
            elif m == 1: y0 = lerp(H, -1.6 * H, k); rect(img, 0, y0, W, y0 + 1.6 * H, c1); rect(img, 0, y0, W, y0 + 120, c2)
            elif m == 2: x0 = lerp(-1.6 * W, W, k); rect(img, x0, 0, x0 + 1.6 * W, H, c1); rect(img, x0 + 1.6 * W - 90, 0, x0 + 1.6 * W, H, c2)
            else: y0 = lerp(-1.6 * H, H, k); rect(img, 0, y0, W, y0 + 1.6 * H, c1); rect(img, 0, y0 + 1.6 * H - 120, W, y0 + 1.6 * H, c2)
            return True
    return False

# ------------------------------------------------------------------ efectos visuales
def chorro(img, p0, v0, t, yfin, col=CELESTE, w=12, g=2200, salp=True, brillo=BLA, borde=AZUL):
    """Chorro parabólico animado desde p0 con velocidad v0 hasta yfin. Devuelve el punto final."""
    pts = []; tt = 0.0
    while True:
        x = p0[0] + v0[0] * tt; y = p0[1] + v0[1] * tt + 0.5 * g * tt * tt
        pts.append((x, y))
        if y >= yfin or tt > 2: break
        tt += 0.015
    if len(pts) > 1:
        polilinea(img, pts, borde, w + 8); polilinea(img, pts, col, w)
        n = len(pts)
        for i in range(3):      # brillos que bajan
            j = int(((t * 2.4 + i / 3) % 1) * (n - 1)); circ(img, pts[j], w * 0.3, brillo)
    fin = pts[-1]
    if salp:
        for i in range(5):
            u = (t * 3 + i / 5) % 1; a = math.radians(-150 + 30 * i)
            circ(img, (fin[0] + math.cos(a) * 46 * u, fin[1] + math.sin(a) * 40 * u + 60 * u * u), w * 0.36 * (1 - u) + 1, col)
    return fin
def rafaga(img, t, t0, p, n=8, col=CAFE, vel=420, ang=(-150, -30), r=9, seed=0, g=1600, dur=0.7):
    """Partículas balísticas (tierra, chispas, gotas) lanzadas en t0 desde p."""
    u = t - t0
    if u < 0 or u > dur: return
    for i in range(n):
        a = math.radians(lerp(ang[0], ang[1], azar(seed, i, 1))); v = vel * (0.5 + 0.7 * azar(seed, i, 2))
        x = p[0] + math.cos(a) * v * u; y = p[1] + math.sin(a) * v * u + 0.5 * g * u * u
        circ(img, (x, y), r * (0.6 + 0.8 * azar(seed, i, 3)) * (1 - 0.5 * u / dur), col)
def destello(img, x, y, t, t0, col=AMA, r=70, n=8, dur=0.45, w=9):
    u = (t - t0) / dur
    if u < 0 or u > 1: return
    for i in range(n):
        a = 2 * math.pi * i / n; r0 = r * (0.3 + 0.7 * u); r1 = r * (0.55 + 0.75 * u)
        linea(img, (x + math.cos(a) * r0, y + math.sin(a) * r0), (x + math.cos(a) * r1, y + math.sin(a) * r1), col, w * (1 - u) + 1)
def recorta_y(pts, y, abajo=True):
    """Recorta un polígono dejando la parte con y >= y (abajo) o y <= y."""
    out = []; n = len(pts)
    for i in range(n):
        a = pts[i]; b = pts[(i + 1) % n]; ia = (a[1] >= y) == abajo; ib = (b[1] >= y) == abajo
        if ia: out.append(tuple(a))
        if ia != ib and b[1] != a[1]:
            u = (y - a[1]) / (b[1] - a[1]); out.append((a[0] + (b[0] - a[0]) * u, y))
    return out
def cuerda(img, a, b, col=BLA, w=6, comba=0.0, borde=MAR):
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + comba)
    pts = suave([a, m, b], 8) if comba else [a, b]
    if borde: polilinea(img, pts, borde, w + 6)
    polilinea(img, pts, col, w)
def palo(img, a, b, w=26, col=NAR, borde=MAR, wb=7):
    linea(img, a, b, borde, w + 2 * wb); linea(img, a, b, col, w)
def monton(img, x, y, w, h, col=CAFE):
    if h < 2 or w < 2: return
    elipse(img, (x, y), (w, h), col, a0=180, a1=360)
def hoyo(img, x, ancho_, prof, col=CAFE2, y0=GT):
    if prof < 1: return
    rrect(img, x - ancho_ / 2, y0, x + ancho_ / 2, y0 + prof, min(18, prof / 2), col); rect(img, x - ancho_ / 2, y0, x + ancho_ / 2, y0 + min(18, prof / 2), col)

# ------------------------------------------------------------------ herramientas en la mano
def pala(img, mano_baja, mano_alta, largo=330, col=NAR):
    """Pala cuyo mango pasa por las dos manos; la hoja queda más allá de la mano baja. Devuelve la punta."""
    a = np.asarray(mano_alta, float); b = np.asarray(mano_baja, float); d = (b - a) / (np.linalg.norm(b - a) + 1e-6); n = np.array([-d[1], d[0]])
    ini = a - d * 50; fin = ini + d * largo
    palo(img, ini, fin, 14, col, MAR, 5)
    h0 = fin; h1 = fin + d * 80
    pts = [h0 - n * 34, h0 + n * 34, h1 + n * 30, h1 + d * 22, h1 - n * 30]
    poli(img, pts, PLOMO); polilinea(img, pts, MAR, 7, True)
    return h1 + d * 22
def balde(img, x, y, esc=1.0, col=TEAL, lleno=0.0, ccont=AZUL, ang=0.0, asa=True):
    """Balde (x,y = centro del borde superior). Devuelve la boca."""
    def P(u, v):
        a, b = rot2(u * esc, v * esc, ang); return (x + a, y + b)
    if asa: polilinea(img, [P(-58 + 116 * i / 12, -52 * math.sin(math.pi * i / 12)) for i in range(13)], MAR, 7 * esc)
    cuerpo = [P(-60, 0), P(60, 0), P(46, 120), P(-46, 120)]
    poli(img, cuerpo, col); polilinea(img, cuerpo, MAR, 8 * esc, True)
    if lleno > 0.02:
        poli(img, [P(-52, 6), P(52, 6), P(50, 6 + 22 * lleno), P(-50, 6 + 22 * lleno)], ccont)
    poli(img, [P(-48, 34), P(48, 34), P(45, 50), P(-45, 50)], mezc(col, BLA, 0.45))
    return P(-60, 0)

# ------------------------------------------------------------------ render
def cuadro(K, t):
    S = K.escena(t); S.cam = (1.0, W / 2, H / 2); S.post = []; S.t = t
    img = S.fn(S, t)
    z, cx, cy = S.cam
    img = camara(img, z, cx, cy)
    for f in S.post: f(img)
    transicion(img, K, t)
    chip(img, K, S, t)
    K.sub.dibuja(img, t)
    return img

def en_seco(K):
    """Recorre todas las escenas para validar palabras clave y juntar los sonidos."""
    global REG
    REG = set(); t = 0.0
    while t < K.dur:
        cuadro(K, t); t += 0.1
    ev = sorted(REG); REG = None
    return ev

def db(x): return 20 * math.log10(float(np.sqrt(np.mean(np.asarray(x, np.float64) ** 2))) + 1e-9)
def mascara(K, n):
    """True donde hay una línea de voz sonando."""
    m = np.zeros(n, bool)
    for l in K.L: m[int(l['a'] * SR):int(l['b'] * SR)] = True
    return m
def mezcla(K, ev, wav_out, mus_db=-24.0, fx_pico_db=-22.0):
    """Voz a -18 dB RMS; música y efectos (sólo tonales y cortos) al menos 18 dB por debajo. Devuelve las medidas."""
    n = int(K.dur * SR); v = K.voz[:n].copy(); m_ = mascara(K, n)
    rv = np.sqrt(np.mean(v[m_] ** 2))
    m = musica_larga(K.dur)[:n]; m = m / (np.sqrt(np.mean(m ** 2)) + 1e-6) * rv * 10 ** (mus_db / 20)
    s = np.zeros(n, np.float32); pico = rv * 10 ** (fx_pico_db / 20) / 0.7
    for i, (t, nombre, vol, kw) in enumerate(ev):
        if nombre in RUIDOSOS: continue
        x = fx2(nombre, seed=i, **dict(kw)); x = x / (np.abs(x).max() + 1e-6)
        poner(s, x, max(0, t), min(vol, 0.8) * pico)
    cama = m + s
    mix = np.tanh((v + cama) / 0.95) * 0.95
    st = np.stack([mix, mix], 1)
    with wave.open(wav_out, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(st, -1, 1) * 32767).astype(np.int16).tobytes())
    g = ~m_; g[:int(0.3 * SR)] = False
    med = dict(voz=db(v[m_]), cama_en_voz=db(cama[m_]), cama_en_pausas=db(cama[g]), mezcla_en_voz=db(mix[m_]), mezcla_en_pausas=db(mix[g]))
    print('AUDIO  voz %.1f dB | música+efectos durante la voz %.1f dB (%.1f dB por debajo) | en pausas %.1f dB (%.1f dB por debajo)' % (
        med['voz'], med['cama_en_voz'], med['voz'] - med['cama_en_voz'], med['cama_en_pausas'], med['voz'] - med['cama_en_pausas']), flush=True)
    return med

def render_parte(K, f0, f1, vid):
    pr = subprocess.Popen([FF, '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-threads', '3', vid], stdin=subprocess.PIPE)
    for f in range(f0, f1):
        im = cuadro(K, f / FPS)
        pr.stdin.write(np.ascontiguousarray(im, dtype=np.uint8).tobytes())
    pr.stdin.close(); pr.wait()

def fotos(K, ts, salida, cols=6, cw=300):
    ims = []
    for t in ts:
        im = cv2.resize(cuadro(K, t), (cw, int(cw * H / W)), interpolation=cv2.INTER_AREA)
        cv2.putText(im, f'{t:.1f}', (6, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2); ims.append(im)
    while len(ims) % cols and len(ims) > cols: ims.append(np.zeros_like(ims[0]))
    filas = [np.concatenate(ims[i:i + cols], 1) for i in range(0, len(ims), cols)]
    Image.fromarray(np.concatenate(filas, 0)).save(salida, quality=85)
    return salida

# ------------------------------------------------------------------ acciones reutilizables
def pie(jul, x, pose, obj, lado='d', esc=1.0, suelo=SUELO, rod=1):
    """Pose con el pie 'lado' puesto en obj (IK de pierna)."""
    jul._esc(esc); J = jul.man.huesos(x, suelo, pose); m = jul.man.medidas()
    a1, a2 = ik(J['cadera'], obj, m['Lt'], m['Ls'], rod)
    q = dict(pose); q['m' + lado] = a1; q['p' + lado] = a2
    return q
def cavar(t, t0, t1, n):
    """n paladas entre t0 y t1 -> (fase 0..1 o None, progreso 0..n). Registra los sonidos."""
    T = (t1 - t0) / n
    for i in range(n): fxr(t0 + i * T + 0.33 * T, 'pala', 0.6); fxr(t0 + i * T + 0.84 * T, 'tum', 0.3)
    if t < t0: return None, 0.0
    if t >= t1: return None, float(n)
    i = int((t - t0) / T); f = (t - t0) / T - i
    return f, i + sube(f, 0.3, 0.5)
_PALA = [(0.0, (150, -300), (70, -390), 4, 0.0), (0.35, (190, -200), (150, -320), 28, 0.55), (0.55, (161, -266), (71, -386), 14, 0.3),
         (0.8, (-40, -300), (100, -240), -8, 0.0), (1.0, (150, -300), (70, -390), 4, 0.0)]
def pose_pala(jul, x, f, dir=1, esc=1.0, suelo=SUELO):
    """Pose de palear en la fase f (None = descanso con la pala plantada). El hoyo queda a ~270*esc delante."""
    if f is None:
        b, a, tor, ag = (95, -235), (95, -330), 0, 0.0
    else:
        for i in range(len(_PALA) - 1):
            f0, b0, a0, t0, g0 = _PALA[i]; f1, b1, a1, t1, g1 = _PALA[i + 1]
            if f0 <= f <= f1:
                u = ease((f - f0) / (f1 - f0)); b = (lerp(b0[0], b1[0], u), lerp(b0[1], b1[1], u)); a = (lerp(a0[0], a1[0], u), lerp(a0[1], a1[1], u))
                tor = lerp(t0, t1, u); ag = lerp(g0, g1, u); break
    base = mezcla_pose(dict(torso=tor), dict(P_AGACHA, torso=tor), ag)
    if dir < 0: base = espejo(base)
    pd = (x + dir * b[0] * esc, suelo + b[1] * esc); pa = (x + dir * a[0] * esc, suelo + a[1] * esc)
    return jul.manos(x, base, d=pd if dir > 0 else None, i=pa if dir > 0 else pd, esc=esc, suelo=suelo) if dir > 0 else jul.manos(x, base, d=pa, i=pd, esc=esc, suelo=suelo)
def dib_pala(img, J, dir=1, tierra=False, esc=1.0):
    baja, alta = (J['mano_d'], J['mano_i']) if dir > 0 else (J['mano_i'], J['mano_d'])
    p = pala(img, baja, alta, 300 * esc)
    if tierra: circ(img, p - (0, 16), 28 * esc, CAFE)
    circ(img, J['mano_d'], 16 * esc, MAR); circ(img, J['mano_i'], 16 * esc, MAR)
    return p
def punteado(img, p0, p1, col, k, t, r=8, paso=34):
    d = math.hypot(p1[0] - p0[0], p1[1] - p0[1]); n = max(1, int(d / paso))
    for i in range(n):
        u = (i + (t * 2.2) % 1) / n
        if u < k: circ(img, (lerp(p0[0], p1[0], u), lerp(p0[1], p1[1], u)), r, col)
def humo(img, x, y, t, t0, dur=1.2, n=5, col=BLA, seed=0):
    for i in range(n):
        u = (t - t0 - i * 0.12) / dur
        if 0 < u < 1: capa(img, 0.8 * (1 - u), lambda im: circ(im, (x + 26 * math.sin(u * 6 + i) + 20 * (azar(seed, i) - 0.5), y - 150 * u), 10 + 22 * u, col))

# ------------------------------------------------------------------ escenas genéricas
def materiales(S, t, jul, M, tema='teal', x=150, e=0.8, w=460, h=186, tam=56):
    """M = [(t_cue, titulo|None, valor, icono_fn)]. Rejilla de 2 columnas; Monito camina y lanza cada tarjeta a su sitio."""
    img = fondo(t, tema, forma=None, sol=(930, 1120, 240))
    N = len(M); xs = [(S.a, 160)]; pos = []
    for i, (c, ti, va, ic) in enumerate(M):
        cx = 290 if i % 2 == 0 else 790; cy = 330 + 210 * (i // 2)
        if i == N - 1 and N % 2 == 1: cx = 790
        pos.append((cx, cy)); xj = 200 if i % 2 == 0 else 420
        if xs[-1][1] != xj: xs += [(max(xs[-1][0] + 0.02, c - 0.45), xs[-1][1]), (c - 0.08, xj)]
    xj, d, km, fase = ruta(t, xs, e)
    claves = [(S.a, p_habla(t))]
    for i, (c, ti, va, ic) in enumerate(M):
        cx, cy = pos[i]; u = ease(rampa(t, c, c + 0.38)); x0 = 200 if i % 2 == 0 else 420
        px = lerp(x0 + 150, cx, u); py = lerp(SUELO - 720 * e, cy, u) - 120 * math.sin(u * math.pi)
        ficha(S, t, c, px, py, w, h, ti, va, ic, fase=i * 1.3, tam=tam, sfx='pop'); fxr(c, 'whoosh', 0.35)
        lanza = jul.manos(x0, dict(bi=-14, ai=-8, cabeza=-8), d=(cx - 60, cy + 120), esc=e)
        claves += [(c - 0.15, dict(bd=60, ad=30, bi=-14, ai=-8)), (c + 0.1, lanza), (c + 0.45, lanza), (c + 0.7, p_habla1(t))]
    claves.sort(key=lambda q: q[0])
    pose = pose_t(t, claves)
    if km > 0: pose = mezcla_pose(pose, camina(fase, d), km)
    hop = sum(46 * math.sin(clamp((t - m[0]) / 0.3) * math.pi) for m in M if 0 <= t - m[0] <= 0.3)
    jul.dib(img, xj, dict(pose, dy=hop), t, S.K, dir=d, expr='feliz', mira=0.4 if not d else None, esc=e)
    n = sum(1 for m in M if t >= m[0]); ult = max([m[0] for m in M if t >= m[0]] or [0])
    S.cam = (1.0 + golpe_zoom(t, [m[0] for m in M], 0.018, 0.25), 540, 960)
    S.post.append(lambda im: pildora(im, 940, 1200, f'{n}/{N}', kpop(t, M[0][0]) * (1 + 0.2 * max(0, 1 - (t - ult) * 5)), MAR, AMA, 54))
    return img
def comentarios(S, t, cc, xs=(110, 660, 880, 180, 760, 960, 620), txts=('...', '¡Yo!', '?')):
    """Globitos de comentario que suben + confeti + sonido, desde cc."""
    def com(im):
        for i, x0 in enumerate(xs):
            t0 = cc + i * 0.22
            if t < t0: continue
            u = t - t0; xx = x0 + 24 * math.sin(u * 2 + i); yy = 1330 - 330 * u - (60 * i) % 200
            k = pop(t, t0, 0.25) * (1 - sube(u, 1.6, 2.2))
            if k > 0.05 and yy > 200: globo(im, xx, yy, txts[i % len(txts)], k, (BLA, AMA, TEAL)[i % 3], MAR, 44, lado=(-1 if i % 2 else 1))
    for i in range(len(xs)): fxr(cc + i * 0.22, 'pop', 0.5, f=520 + 60 * i)
    S.post.append(com); fxr(cc + 0.25, 'exito', 0.6)
def verter(jul, x, t, k, p0, p1, ang1=75, esc=1.0, base=None, suelo=SUELO):
    """Balde en las manos de Monito que va de p0 (reposo) a p1 (volcado) según k. Devuelve (pose, bx, by, ang, BP)."""
    ang = ang1 * ease(rampa(k, 0.35, 1.0)); bx = lerp(p0[0], p1[0], k); by = lerp(p0[1], p1[1], k)
    def BP(u, v, s=esc):
        a_, b_ = rot2(u * s, v * s, ang); return (bx + a_, by + b_)
    pose = jul.manos(x, base or dict(torso=4, cabeza=6), d=BP(46, 100), i=BP(-46, 100), esc=esc, suelo=suelo)
    return pose, bx, by, ang, BP
def tomate(img, x, y, r, mal=0.0):
    c = mezc(ROJO, CAFE, mal); circ(img, (x, y + r * 0.15 * mal), r, c); circ(img, (x, y + r * 0.15 * mal), r, MAR, max(3, r * 0.14))
    circ(img, (x - r * 0.35, y - r * 0.35), r * 0.18, mezc(BLA, c, mal))
    for a in (-140, -90, -40): linea(img, (x, y - r * 0.85), (x + math.cos(math.radians(a)) * r * 0.5, y - r * 0.85 + math.sin(math.radians(a)) * r * (0.45 - 0.5 * mal)), VERDE2 if mal < 0.5 else CAFE2, max(3, r * 0.16))
def zanahoria(img, x, y, r, ang=0.0):
    def P(u, v):
        a, b = rot2(u * r, v * r, ang); return (x + a, y + b)
    p = [P(-0.45, -1), P(0.45, -1), P(0, 1.3)]; poli(img, p, NAR); polilinea(img, p, MAR, max(3, r * 0.14), True)
    for dx in (-0.3, 0, 0.3): linea(img, P(dx * 0.6, -1), P(dx * 1.6, -1.7), VERDE2, max(3, r * 0.18))
def lechuga(img, x, y, r, mal=0.0):
    c = mezc(VERDE, (150, 150, 70), mal)
    for dx, dy, rr in ((-0.5, 0.1, 0.62), (0.5, 0.1, 0.62), (0, -0.3 + 0.3 * mal, 0.72), (0, 0.3, 0.6)):
        circ(img, (x + dx * r, y + dy * r), rr * r + max(2, r * 0.07), MAR)
    for dx, dy, rr in ((-0.5, 0.1, 0.62), (0.5, 0.1, 0.62), (0, -0.3 + 0.3 * mal, 0.72), (0, 0.3, 0.6)):
        circ(img, (x + dx * r, y + dy * r), rr * r, c)
    linea(img, (x, y + r * 0.6), (x, y - r * 0.2), mezc(VERDE2, CAFE, mal), max(3, r * 0.12))

def manguera(img, pts, ya, yb, col=AZUL, w=20, tubo=(228, 240, 255)):
    """Manguera transparente por pts con agua hasta el nivel ya (primera mitad) e yb (segunda mitad)."""
    P = [np.asarray(p, float) for p in pts]; n = len(P); h = n // 2
    polilinea(img, P, MAR, w + 10); polilinea(img, P, tubo, w)
    for i0, i1, lv in ((0, h, ya), (h, n - 1, yb)):
        run = []
        for i in range(i0, i1):
            a, b = P[i], P[i + 1]; ia, ib = a[1] >= lv, b[1] >= lv
            if ia and ib:
                if not run: run.append(a)
                run.append(b)
            elif ia != ib:
                m = a + (b - a) * ((lv - a[1]) / (b[1] - a[1]))
                if ia: run += ([a] if not run else []) + [m]; polilinea(img, run, col, w - 8); run = []
                else: run = [m, b]
            elif run: polilinea(img, run, col, w - 8); run = []
        if len(run) > 1: polilinea(img, run, col, w - 8)
def camino_m(A, B, gyf, n=8):
    xa, xb = A[0], B[0]; pts = [A, (xa, gyf(xa) - 70)]
    for i in range(1, n):
        x = lerp(xa, xb, i / n); pts.append((x, gyf(x) - 12))
    pts += [(xb, gyf(xb) - 70), B]
    return suave(pts, 8)
def jarra(img, x, y, ang, lleno=1.0, e=1.3, col=AZUL):
    def P(u, v):
        a_, b_ = rot2(u * e, v * e, ang); return (x + a_, y + b_)
    c = [P(-40, 0), P(40, 0), P(34, 100), P(-34, 100)]; poli(img, c, CELESTE)
    if lleno > 0: poli(img, [P(-38, 30), P(38, 30), P(34, 100), P(-34, 100)], col)
    polilinea(img, c, MAR, 8, True); polilinea(img, [P(-40, 20), P(-70, 30), P(-66, 70), P(-37, 76)], MAR, 9)
    return P(40, 0), P
