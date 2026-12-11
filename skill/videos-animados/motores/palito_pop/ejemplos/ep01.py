"""01 Lavamanos de pedal (tippy tap)."""
from pop import *

TITULO = 'Lavamanos de pedal'; PASOS = 6
PX1, PX2 = 590, 910          # postes
YF = SUELO - 500; BY = YF - 6; PIV = (730, BY); HP = 175; LARGO = 675
TILT = 38; LC = (SUELO - 78) - (BY + 20); JX = 538   # cuerda, jabón
jul = Monito()

# ------------------------------------------------------------------ objetos
def llave(img, x, y, e=1.0, t=None):
    rrect(img, x - 90 * e, y - 22 * e, x + 40 * e, y + 22 * e, 10 * e, PLOMO, MAR, 7 * e)
    rrect(img, x + 20 * e, y - 22 * e, x + 70 * e, y + 70 * e, 14 * e, PLOMO, MAR, 7 * e)
    linea(img, (x - 10 * e, y - 22 * e), (x - 10 * e, y - 60 * e), MAR, 12 * e); linea(img, (x - 50 * e, y - 62 * e), (x + 30 * e, y - 62 * e), ROSA, 16 * e)
    if t is not None:
        u = (t * 0.9) % 1; circ(img, (x + 45 * e, y + (80 + 90 * u * u) * e), 11 * e * (1 - 0.5 * u), AZUL)
def poste(img, x, ybase, ang=0.0):
    def P(u, v):
        a, b = rot2(u, v, ang); return (x + a, ybase + b)
    segs = [(P(0, 0), P(0, -LARGO + 34), 30), (P(0, -LARGO + 40), P(-38, -LARGO - 34), 18), (P(0, -LARGO + 40), P(38, -LARGO - 34), 18)]
    for a, b, w in segs: linea(img, a, b, MAR, w + 14)
    for a, b, w in segs: linea(img, a, b, NAR, w)
def bidon(img, px, py, e=1.0, ang=0.0, lleno=0.0, ag=0.0, tapa=True, col=(238, 242, 255), ag_r=5.0, ag_tapa=0.0):
    def P(u, v):
        a, b = rot2(u * e, v * e, -ang); return (px + a, py + b)
    asa = [P(q[0], q[1]) for q in suave([(-36, 48), (-32, 2), (0, -18), (32, 2), (36, 48)], 6)]
    polilinea(img, asa, MAR, 26 * e); polilinea(img, asa, col, 12 * e)
    cuerpo = [P(u, v) for u, v in rrect_pts(-75, 45, 75, 215, 24)]
    poli(img, cuerpo, col)
    if lleno > 0.01:
        ys = py + (215 - 170 * lleno) * e * math.cos(math.radians(ang))
        agua = recorta_y(cuerpo, ys)
        if len(agua) > 2: poli(img, agua, AZUL)
    poli(img, [P(40, 70), P(56, 70), P(56, 150), P(40, 150)], BLA)
    polilinea(img, cuerpo, MAR, 9 * e, True)
    if tapa:
        tp = [P(-76, 18), P(-36, 18), P(-36, 45), P(-76, 45)]; poli(img, tp, ROSA); polilinea(img, tp, MAR, 7 * e, True)
        if ag_tapa > 0.02: circ(img, P(-56, 18), 5 * e * ag_tapa + 1, MAR)
    else:
        tp = [P(-70, 32), P(-42, 32), P(-42, 45), P(-70, 45)]; poli(img, tp, col); polilinea(img, tp, MAR, 7 * e, True)
    if ag > 0.02: circ(img, P(-73, 85), ag_r * e * ag + 1, MAR)
    return dict(tapa=P(-56, 18), ag=P(-79, 85), boca=P(-56, 30), P=P)
def jabon(img, x, y, e=1.0):
    rrect(img, x - 34 * e, y - 22 * e, x + 34 * e, y + 22 * e, 14 * e, TEAL, MAR, 7 * e); rrect(img, x - 18 * e, y - 9 * e, x + 6 * e, y - 3 * e, 3, BLA)
def grava(img, x0, x1, yfondo, alto, k, seed=3, n=64):
    for i in range(n):
        lv = azar(seed, i, 2)
        if lv <= k: circ(img, (lerp(x0 + 12, x1 - 12, azar(seed, i, 1)), yfondo - 10 - lv * (alto - 14)), 12, (PLOMO, GRIS, BLA)[i % 3]);

def lavamanos(img, t, **E):
    """Dibuja el lavamanos en el estado E. Devuelve los puntos del bidón."""
    g = E.get
    h = g('hoyos', (1, 1)); r = g('rel', (1, 1)); pz = g('postes', ((0, 0, 0), (0, 0, 0)))
    for i, x in enumerate((PX1, PX2)):
        hoyo(img, x, 84, HP * h[i])
        if r[i] > 0: rect(img, x - 42, GT + HP * (1 - r[i]), x + 42, GT + HP, CAFE)
    for i, x in enumerate((PX1, PX2)):
        if pz[i] is not None: poste(img, x + pz[i][0], GT + HP - pz[i][1], pz[i][2])
    if not g('corte', False): rect(img, 0, GT, W, H, suelo_col(g('tema', 'dia')))
    kh, kg = g('grava', (0, 0))
    if kh > 0:
        hoyo(img, 640, 220, 62 * kh)
        if kg > 0: grava(img, 530, 750, GT + 62 * kh, 62, kg)
    R = None; b = g('barra'); bd = g('bid'); press = g('pedal')
    jb = g('jabon')
    if b is not None:
        bx, by = PIV[0] + b[0], PIV[1] + b[1]
        if jb is not None:
            a = math.radians(jb.get('ang', 0)); L = 135; jx, jy = bx - 192, by
            sx, sy = jx + math.sin(a) * L, jy + math.cos(a) * L
            cuerda(img, (jx, jy), (sx, sy), BLA, 5); jabon(img, sx, sy + 18)
        palo(img, (bx - 205, by), (bx + 205, by), 22)
        if bd is not None:
            R = bidon(img, bx, by, 1.0, bd.get('ang', 0), bd.get('lleno', 0.7), bd.get('ag', 1), ag_r=bd.get('ag_r', 5), ag_tapa=1)
    if R is None and bd is not None and 'pos' in bd:
        R = bidon(img, bd['pos'][0], bd['pos'][1], 1.0, bd.get('ang', 0), bd.get('lleno', 0.7), bd.get('ag', 1), ag_tapa=1)
    if R is not None:
        cap = R['tapa']
        if bd.get('cuerda'):
            atada = bd.get('atada', 1.0 if press is not None else 0.0)
            libre_y = min(cap[1] + LC - 30, GT - 6); libre = (cap[0] + 10 * math.sin(t * 2.3) * (libre_y < GT - 10), libre_y)
            fin = (cap[0] - 2, cap[1] + LC)
            e = (lerp(libre[0], fin[0], atada), lerp(libre[1], fin[1], atada))
            if press is not None:
                pa = (300, SUELO - 8); d = np.array([fin[0] - pa[0], fin[1] - pa[1]], float); d /= np.linalg.norm(d)
                pe = g('pedal_pos') or (pa, (fin[0] + d[0] * 34, fin[1] + d[1] * 34))
                palo(img, pe[0], pe[1], 20)
            cuerda(img, cap, e, BLA, 5)
            if libre_y >= GT - 10 and atada < 0.5: cuerda(img, e, (e[0] + 150, GT - 4), BLA, 5)
            circ(img, cap, 7, MAR)
            if atada > 0.9: circ(img, e, 10, BLA); circ(img, e, 10, MAR, 4)
            R['nudo'] = e
        ch = g('chorro', 0)
        if ch > 0.03 and bd.get('lleno', 0.7) > 0.05:
            R['fin'] = chorro(img, R['ag'], (-70 - 60 * ch, 20), t, g('ch_y', GT + 14), w=g('ch_w', 9) * ch + 2)
    return R

# ------------------------------------------------------------------ escenas
def mira_manos(t, sac=0.0):
    return dict(bd=30, ad=150 + sac, bi=-30, ai=-150 - sac, cabeza=10)
def mosca(img, x, y, t, i=0):
    a = t * (7 + i) + i * 2; px = x + 70 * math.cos(a) + 20 * math.sin(a * 2.3); py = y + 45 * math.sin(a * 1.3)
    al = 10 * math.sin(t * 60)
    circ(img, (px - 8, py - 9 + al * 0.3), 9, BLA); circ(img, (px + 8, py - 9 - al * 0.3), 9, BLA); circ(img, (px, py), 9, MAR)

def e_gancho(S, t):
    img = fondo(t, 'dia')
    cs = S.w('sucias'); cl = S.w('llave'); cj = S.w('lejos'); x = 400
    sac = math.sin(t * 22) * 16 * (sube(t, cs, cs + 0.15) - sube(t, cs + 0.7, cs + 0.9))
    p0 = mira_manos(t, sac + 5 * math.sin(t * 3))
    p1 = jul.manos(x, dict(bi=-30, ai=-150, cabeza=-4), d=(700, 640))
    p2 = dict(P_TRISTE, bi=-30, ai=-150 + 10 * math.sin(t * 5))
    pose = pose_t(t, [(0, p0), (cl - 0.2, p0), (cl + 0.1, p1), (cj - 0.05, p1), (cj + 0.3, p2)])
    J = jul.dib(img, x, pose, t, S.K, expr='triste', mira=0.5 * sube(t, cl - 0.2, cl), sucio=1.0)
    for i, m in enumerate(('mano_d', 'mano_i')):
        for j in range(2):
            u = (t * 1.1 + i * 0.37 + j * 0.5) % 1; circ(img, (J[m][0], J[m][1] + 30 + 260 * u * u), 10 * (1 - u) + 2, CAFE)
        mosca(img, J[m][0], J[m][1] - 30, t, i)
    mosca(img, x, 760, t, 2)
    S.cam = (1.3 - 0.3 * sube(t, cs + 0.6, cl + 0.1), 420, 880)
    fxr(cl, 'pop', 0.7); fxr(cj, 'baja', 0.6); fxr(cs, 'error', 0.35)
    def ui(im):
        k = kpop(t, cl)
        if k < 0.02: return
        far = sube(t, cj, cj + 0.5); cx = lerp(740, 890, far); cy = lerp(560, 360, far); sc = lerp(1, 0.52, far)
        if far > 0: punteado(im, (560, 900), (cx - 60, cy + 120 * sc), AMA, far, t)
        cx, cy = tarjeta(im, cx, cy, 400 * sc, 320 * sc, k, t)
        if k > 0.85:
            llave(im, cx, cy - 10 * sc, 1.25 * sc, t); texto(im, 'LLAVE', cx, cy + 122 * sc, 'round', 34 * sc, GRIS)
        pildora(im, 660, 760, 'MUY LEJOS', kpop(t, cj + 0.3), ROJO, BLA, 50)
    S.post.append(ui)
    return img

def lavar(x, t):
    return (628 + 9 * math.sin(t * 15), 986 + 7 * math.cos(t * 15)), (654 - 9 * math.sin(t * 15), 992 - 7 * math.cos(t * 15))
def pose_pisa(x, t, press, lava=True):
    d, i = lavar(x, t)
    p = jul.manos(x, dict(torso=10, cabeza=6), d=d, i=i) if lava else dict(torso=4, bd=20, ad=60, bi=-20, ai=-30)
    yp = SUELO - 8 - 0.78 * (70 - 35 * press) - 16
    return pie(jul, x, p, (x + 125, yp))

def e_demo(S, t):
    img = fondo(t, 'dia', forma=None)
    a = S.a; cp = S.w('pisas'); cs = S.w('sale'); cn = S.w('nada'); c2 = S.l(1); ct = S.w('tarde'); cc = S.w('cosas')
    press = sube(t, cp, cp + 0.22) - sube(t, c2 - 0.15, c2 + 0.1)
    fl = sube(t, cp + 0.18, cp + 0.35) * (1 - sube(t, c2 - 0.1, c2 + 0.1))
    x, d, km, fase = ruta(t, [(a, -140), (a + 1.0, 470)])
    lav = t > cp - 0.1
    lavamanos(img, t, bid=dict(ang=TILT * press, lleno=0.7, cuerda=True), barra=(0, 0), pedal=press, jabon=dict(ang=4 * math.sin(t * 2)), grava=(1, 1), chorro=fl,
              ch_y=(985 if lav and fl > 0.5 else GT + 14))
    p_suc = mira_manos(t, 4 * math.sin(t * 4))
    pose = pose_t(t, [(a, p_suc), (cp - 0.25, p_suc), (cp, pose_pisa(x, t, press)), (c2 - 0.1, pose_pisa(x, t, press)), (c2 + 0.25, p_habla(t)), (ct, p_habla(t)),
                      (ct + 0.2, jul.manos(x, dict(bi=-12, ai=-6), d=(430, 560))), (cc - 0.1, jul.manos(x, dict(bi=-12, ai=-6), d=(430, 560))), (cc + 0.2, p_habla(t))])
    if km > 0: pose = mezcla_pose(pose, dict(camina(fase, d), bd=30, ad=150, bi=-30, ai=-150), km)
    suc = 1 - sube(t, cs + 0.3, cn)
    J = jul.dib(img, x, pose, t, S.K, dir=d, expr='feliz' if t > cs else 'triste', mira=0.6 if t < c2 else 0.0, sucio=suc)
    if cs + 0.3 < t < c2:
        for i in range(4):
            u = (t * 1.6 + i / 4) % 1; circ(img, (640 + 60 * (azar(i, 1) - 0.5), 1000 + 240 * u), 8 * (1 - u) + 2, mezc(AZUL, CAFE, suc))
    for i in range(3): destello(img, J['mano_d'][0] + 40 * (i - 1), J['mano_d'][1] - 40, t, cn + 0.1 + i * 0.15, BLA, 46)
    fxr(cp, 'click', 0.7); fxr(cp + 0.2, 'agua', 0.5, d=max(0.4, c2 - cp - 0.2)); fxr(cn, 'ding', 0.5)
    S.cam = (1.0 + 0.1 * sube(t, cp - 0.3, cp + 0.5) - 0.1 * sube(t, c2 - 0.2, c2 + 0.3), 620, 950)
    def reloj(im, cx, cy):
        circ(im, (cx, cy), 62, AMA); circ(im, (cx, cy), 62, MAR, 9)
        for ang, L, w in ((t * 300, 44, 8), (t * 25 - 60, 28, 10)):
            r = math.radians(ang); linea(im, (cx, cy), (cx + math.cos(r) * L, cy + math.sin(r) * L), MAR, w)
    csl = S.w('sin')
    def sinllave(im, cx, cy): llave(im, cx, cy - 10, 0.9); sello(im, cx + 50, cy - 36, kpop(t, csl + 0.3), False, 34)
    ficha(S, t, csl, 320, 500, 460, 200, 'SIN LLAVE', 'ni tubería', sinllave, t1=cp - 0.15, tam=46)
    ficha(S, t, cn, 330, 520, 440, 150, valor='SIN TOCAR', t1=c2 - 0.1, tam=58, col_valor=VERDE2)
    ficha(S, t, ct, 300, 480, 470, 210, 'SE ARMA EN', '1 tarde', reloj, tam=62)
    def cosas_(im, cx, cy):
        for i, (dx, f) in enumerate(((-130, 0), (-20, 1), (110, 2))):
            k = kpop(t, cc + 0.12 * i); yy = cy - 14 * abs(math.sin(t * 4 + i))
            if k < 0.05: continue
            if f == 0: palo(im, (cx + dx - 30, yy + 50), (cx + dx + 30, yy - 50), 14)
            elif f == 1: bidon(im, cx + dx, yy - 62, 0.55, lleno=0.6)
            else:
                for rr in (40, 27, 14): circ(im, (cx + dx, yy), rr, PAJA); circ(im, (cx + dx, yy), rr, MAR, 6)
    ficha(S, t, cc, 300, 760, 470, 200, dib=cosas_, icono=0.0)
    return img

def e_mat(S, t):
    def i_horq(im, cx, cy):
        for dx in (-22, 22):
            for a, b, w in (((cx + dx, cy + 62), (cx + dx, cy - 20), 12), ((cx + dx, cy - 18), (cx + dx - 16, cy - 60), 8), ((cx + dx, cy - 18), (cx + dx + 16, cy - 60), 8)): palo(im, a, b, w, NAR, MAR, 5)
    def i_recto(im, cx, cy):
        for dy in (-18, 18): palo(im, (cx - 62, cy + dy + 8), (cx + 62, cy + dy - 8), 12, NAR, MAR, 5)
    def i_bidon(im, cx, cy): bidon(im, cx, cy - 78, 0.62, lleno=0.0, ang=4 * math.sin(t * 3))
    def i_cuerda(im, cx, cy):
        for rr in (52, 37, 22): circ(im, (cx, cy), rr, PAJA); circ(im, (cx, cy), rr, MAR, 6)
        cuerda(im, (cx + 50, cy + 10), (cx + 78, cy + 50 + 6 * math.sin(t * 4)), PAJA, 8)
    def i_clavo(im, cx, cy):
        linea(im, (cx - 50, cy + 40), (cx + 36, cy - 30), MAR, 16); linea(im, (cx - 46, cy + 37), (cx + 34, cy - 28), PLOMO, 7)
        linea(im, (cx + 24, cy - 46), (cx + 52, cy - 14), MAR, 16)
    def i_jabon(im, cx, cy):
        jabon(im, cx, cy + 8, 1.5)
        for i in range(3):
            u = (t * 0.6 + i / 3) % 1; circ(im, (cx - 30 + 30 * i, cy - 30 - 50 * u), 9 * (1 - u) + 3, CELESTE);
    def i_grava(im, cx, cy):
        balde(im, cx, cy - 46, 0.9, TEAL, asa=True)
        for i in range(7): circ(im, (cx - 42 + 14 * i, cy - 50 - 8 * (i % 2) - 3 * math.sin(t * 5 + i)), 11, (PLOMO, GRIS)[i % 2]);
    M = [(S.w('palos'), 290, 330, 'CON HORQUETA', '2 × 2 m', i_horq), (S.w('palos', 2), 790, 330, 'PALOS RECTOS', '2 × 1 m', i_recto),
         (S.w('bidón'), 290, 540, 'BIDÓN CON ASA', '5 litros', i_bidon), (S.w('cuerda'), 790, 540, None, 'Cuerda', i_cuerda),
         (S.w('clavo'), 290, 750, None, 'Clavo', i_clavo), (S.w('jabón'), 790, 750, None, 'Jabón', i_jabon), (S.w('balde'), 790, 960, 'GRAVA', '1 balde', i_grava)]
    return materiales(S, t, jul, [(m[0], m[3], m[4], m[5]) for m in M])

def e_paso1(S, t):
    img = fondo(t, 'dia', forma=None)
    a = S.a; c50 = S.w('cincuenta'); csep = S.w('separados'); c60 = S.w('sesenta')
    f1, n1 = cavar(t, a + 0.45, c50 + 0.25, 4)
    f2, n2 = cavar(t, c50 + 1.0, c60 + 0.2, 3)
    x, d, km, fase = ruta(t, [(c50 + 0.4, PX1 - 262), (c50 + 0.95, PX2 - 262)])
    f = f1 if t < c50 + 0.4 else f2
    monton(img, 85, GT + 6, 100, 15 * n1); monton(img, 400, GT + 6, 90, 18 * n2)
    lavamanos(img, t, hoyos=(n1 / 4, n2 / 3), rel=(0, 0), postes=(None, None), corte=True)
    pose = pose_pala(jul, x, f)
    if km > 0: pose = mezcla_pose(pose, con_brazos(camina(fase, d), pose), km)
    J = jul.dib(img, x, pose, t, S.K, dir=1, expr='feliz', mira=0.6)
    tip = dib_pala(img, J, 1, tierra=(f is not None and 0.45 < f < 0.8))
    for k in range(7):
        tt = (a + 0.45 + (k + 0.8) * (c50 + 0.25 - a - 0.45) / 4) if k < 4 else (c50 + 1.0 + (k - 4 + 0.8) * (c60 + 0.2 - c50 - 1.0) / 3)
        xx = (PX1 - 262) if k < 4 else (PX2 - 262)
        rafaga(img, t, tt, (xx - 200, SUELO - 400), 9, CAFE, 300, (170, 250), 10, k, 1500, 0.5)
    cota(img, (PX1 + 80, GT), (PX1 + 80, GT + HP), '50 cm', rampa(t, c50, c50 + 0.5), dx=110)
    cota(img, (PX1, GT + 64), (PX2, GT + 64), '60 cm', rampa(t, c60, c60 + 0.5), dy=-4)
    fxr(c50, 'pop', 0.6); fxr(c60, 'pop', 0.6)
    S.cam = (1.12 + 0.06 * sube(t, a, c50) - 0.14 * sube(t, c50 + 0.3, c50 + 1.0), lerp(520, 600, sube(t, c50 + 0.3, c50 + 1.0)), 1040)
    return img

def e_paso2(S, t):
    img = fondo(t, 'dia', forma=None)
    a = S.a; cm = S.w('mete'); ch = S.w('horqueta'); ca = S.w('arriba'); cr = S.w('rellena'); cap = S.w('apisona'); cmu = S.w('muevan')
    x1, x2 = PX1 - 78, PX2 - 78
    xs = [(a, -160), (cm - 0.1, x1), (cm + 0.4, x1), (ch - 0.05, 1040 - 78), (ch + 0.15, 1040 - 78), (ca - 0.1, x2), (cmu - 0.5, x2), (cmu - 0.2, x2 - 30)]
    x, d, km, fase = ruta(t, xs)
    def cae(c): return ease(rampa(t, c, c + 0.22)) + 0.04 * math.sin(clamp((t - c - 0.22) / 0.25) * math.pi)
    lev = HP + 60
    # poste 1
    if t < cm: p1 = (x + 78 - PX1, lev, 0)
    else: p1 = (0, lev * (1 - cae(cm)), 0)
    # poste 2
    emp = sube(t, cmu - 0.1, cmu + 0.1) * math.sin((t - cmu) * 26) * 2.2 * math.exp(-max(0, t - cmu) * 2.5) if t > cmu - 0.1 else 0
    if t < ch + 0.05: p2 = (1040 - PX2, HP, 3)
    elif t < ca: p2 = (x + 78 - PX2, HP + 60 * sube(t, ch + 0.05, ch + 0.2), 3 * (1 - sube(t, ch + 0.05, ch + 0.2)))
    else: p2 = (0, lev * (1 - cae(ca)), emp)
    kr = sube(t, cr, cr + 0.9)
    monton(img, 85, GT + 6, 100, 60 * (1 - kr)); monton(img, 400, GT + 6, 90, 54 * (1 - kr))
    lavamanos(img, t, hoyos=(1, 1), rel=(kr, kr), postes=(p1, p2), corte=True)
    if 0 < kr < 1:
        for i in range(10):
            u = (t * 2.2 + i / 10) % 1; src, dst = ((85, PX1) if i % 2 else (400, PX2))
            circ(img, (lerp(src, dst, u), GT - 20 - 240 * math.sin(u * math.pi) * (0.6 + 0.4 * azar(i))), 11, CAFE)
    carga = t < cm or (ch + 0.05 < t < ca)
    salto = abs(math.sin((t - cap) * 9.5)) * 60 * (sube(t, cap, cap + 0.1) - sube(t, cap + 0.95, cap + 1.0)) if cap <= t <= cap + 1.0 else 0
    base = dict(p_habla(t), dy=salto) if t > cr - 0.2 else P_IDLE
    if carga: base = jul.manos(x, dict(torso=4), d=(x + 78, 1040), i=(x + 78, 950))
    if t > cmu - 0.2: base = jul.manos(x, dict(torso=16, md=-14, pd=-14, mi=20, pi=28), d=(PX2 - 12, 960), i=(PX2 - 12, 900))
    pose = base
    if km > 0: pose = mezcla_pose(base, (con_brazos(camina(fase, d), base) if carga else camina(fase, d)), km)
    J = jul.dib(img, x, pose, t, S.K, dir=d or 1, expr='feliz', mira=0.5)
    if carga or t > cmu - 0.2: jul.mano(img, J, 'd'); jul.mano(img, J, 'i')
    for c, px in ((cm, PX1), (ca, PX2)):
        fxr(c + 0.2, 'tum', 0.8); rafaga(img, t, c + 0.2, (px, GT), 8, CAFE, 260, (-160, -20), 9, int(px), 1500, 0.45)
        destello(img, px, YF - 10, t, c + 0.3, AMA, 80)
    for i in range(3):
        tt = cap + (i + 1) * math.pi / 9.5; fxr(tt, 'tum', 0.7); rafaga(img, t, tt, (x, SUELO), 6, CAFE, 200, (-170, -10), 8, i, 1400, 0.4)
    fxr(cr, 'pala', 0.5); fxr(cr + 0.4, 'pala', 0.5)
    sello(img, PX2 + 10, YF - 150, kpop(t, cmu + 0.35)); fxr(cmu + 0.35, 'exito', 0.5)
    pildora(img, 750, YF - 110, 'HORQUETA ARRIBA', kpop(t, ch + 0.1, cr), MAR, AMA, 40)
    S.cam = (1.0 + 0.06 * sube(t, cr, cap), 600, 960)
    return img

def e_paso2b(S, t):
    img = fondo(t, 'dia', forma=None)
    a = S.a; ch = S.w('horquetas'); cq = S.w('queden'); cal = S.w('altura'); x = PX2 - 100
    baja = sube(t, cq - 0.1, cal + 0.1); dy = 22 * (1 - baja)
    lavamanos(img, t, hoyos=(1, 1), rel=(1, 1), postes=((0, 0, 0), (0, dy, 0)), corte=True)
    kl = sube(t, ch - 0.2, ch + 0.5); ok = baja > 0.97; yl = YF - 34
    col = VERDE if ok else AMA
    n = 16
    for i in range(n):
        u = (i + (t * 1.5) % 1) / n
        if u < kl: linea(img, (lerp(PX1 - 110, PX2 + 110, u), yl), (lerp(PX1 - 110, PX2 + 110, u) + 22, yl), col, 9)
    if not ok and kl > 0.9: flecha(img, (PX2 + 80, yl - dy - 70), (PX2 + 80, yl - dy - 6), ROJO, 12, 26)
    salto = abs(math.sin((t - cq + 0.1) * 9)) * 55 * (1 - baja) if t > cq - 0.1 else 0
    mano = jul.huesos(x, dict(dy=salto))['cabeza'] + (58, -22)
    pose = pose_t(t, [(a, jul.manos(x, dict(bi=-12, ai=-6, cabeza=-10), d=(PX2 - 20, YF + 60))), (cq - 0.2, jul.manos(x, dict(bi=-12, ai=-6, cabeza=-10), d=(PX2 - 20, YF + 60))),
                      (cq, dict(p_habla(t), dy=salto)), (cal, dict(p_habla(t), dy=salto)), (cal + 0.25, P_JARRAS)])
    if cq - 0.1 < t < cal + 0.1: pose = dict(pose, dy=salto)
    jul.dib(img, x, pose, t, S.K, expr='feliz', mira=0.5)
    for i in range(1, 4):
        tt = cq - 0.1 + i * math.pi / 9
        if tt < cal + 0.1: fxr(tt, 'tum', 0.7); rafaga(img, t, tt, (x, SUELO), 6, CAFE, 200, (-170, -10), 8, i, 1400, 0.4)
    sello(img, (PX1 + PX2) / 2, yl - 120, kpop(t, cal + 0.15)); fxr(cal + 0.15, 'exito', 0.5)
    pildora(img, (PX1 + PX2) / 2, yl - 240, 'MISMA ALTURA', kpop(t, cal), MAR, AMA, 46)
    def nivel(im, cx, cy):
        rrect(im, cx - 150, cy - 34, cx + 150, cy + 34, 14, AMA, MAR, 8); rrect(im, cx - 60, cy - 18, cx + 60, cy + 18, 18, CELESTE, MAR, 6)
        linea(im, (cx - 22, cy - 18), (cx - 22, cy + 18), MAR, 4); linea(im, (cx + 22, cy - 18), (cx + 22, cy + 18), MAR, 4)
        circ(im, (cx + 34 * (1 - baja) + 3 * math.sin(t * 7) * (1 - baja), cy), 15, BLA); 
    ficha(S, t, ch - 0.2, 270, 440, 440, 170, dib=nivel, icono=0.0)
    S.cam = (1.0 + 0.1 * sube(t, a, cq), 680, 900)
    return img

# ---- mesa (primer plano)
EJ = 1.7; MESA = 1180; BPIV = (800, MESA - 215 * EJ)
def mesa(img, t):
    rrect(img, 560, MESA, 1120, MESA + 34, 10, NAR, MAR, 8)
    for xx in (610, 1010): rrect(img, xx, MESA + 34, xx + 34, GT + 10, 4, NAR, MAR, 8)
def pinza(img, mano, ang, calor=0.0, clavo=True):
    d = np.array(rot2(1, 0, ang)); n = np.array([-d[1], d[0]]); m = np.asarray(mano, float)
    for s in (-1, 1):
        linea(img, m - d * 70 + n * s * 26, m + d * 34 - n * s * 8, MAR, 14)
        linea(img, m - d * 70 + n * s * 26, m - d * 20 + n * s * 10, ROSA, 8)
    if clavo:
        col = mezc(PLOMO, (255, 96, 40), calor); a = m + d * 30; b = m + d * 118
        if calor > 0.1: capa(img, 0.35 * calor, lambda im: circ(im, b - d * 20, 34, (255, 160, 60)))
        linea(img, a, b, MAR, 15); linea(img, a + d * 3, b - d * 4, col, 7); linea(img, a - n * 13, a + n * 13, MAR, 12)
    return m + d * 118
def vela(img, x, t):
    rrect(img, x - 44, MESA - 100, x + 44, MESA, 8, BARRO, MAR, 7)
    rrect(img, x - 20, MESA - 162, x + 20, MESA - 100, 6, BLA, MAR, 7); linea(img, (x, MESA - 162), (x, MESA - 174), MAR, 5)
    fuego(img, x, MESA - 170, 44, 78, t, n=2)

def e_paso3(S, t):
    img = fondo(t, 'azul', forma=None, sol=(960, 330, 230))
    a = S.a; cc = S.w('calienta'); cpz = S.w('pinza'); cpf = S.w('perfora'); ctp = S.w('tapa'); cq = S.w('quema')
    l1 = S.l(1); co = S.w('otro'); cam_ = S.w('amarra'); cnu = S.w('nudo'); e = 1.25
    x, d, km, fase = ruta(t, [(l1 + 0.05, 350), (l1 + 0.55, 520)], esc=e)
    hole = (BPIV[0] - 79 * EJ, BPIV[1] + 85 * EJ); cap = (BPIV[0] - 56 * EJ, BPIV[1] + 18 * EJ)
    ag1 = sube(t, cpf + 0.3, cpf + 0.5); ag2 = sube(t, co + 0.9, co + 1.1)
    mesa(img, t); vela(img, 600, t)
    R = bidon(img, BPIV[0], BPIV[1], EJ, lleno=0.0, ag=ag1, ag_tapa=ag2)
    # mano con pinza: (t, hx, hy, ang)
    pk = 16 * math.sin((t - cpf) * 18) * (sube(t, cpf, cpf + 0.15) - sube(t, cpf + 0.7, cpf + 0.9))
    pk2 = 14 * math.sin((t - co - 0.7) * 18) * (sube(t, co + 0.7, co + 0.8) - sube(t, co + 1.3, co + 1.5))
    H1 = [(a, 470, 880, -50), (cc - 0.1, 470, 880, -50), (cc + 0.25, 486, 986, 0), (cpz + 0.5, 486, 986, 0), (cpf, hole[0] - 122, hole[1], 0), (cq - 0.1, hole[0] - 122, hole[1], 0),
          (cq + 0.2, 500, 1010, -20), (l1, 500, 1010, -20), (co + 0.7, cap[0] - 40, cap[1] - 111, 70), (cam_ - 0.2, cap[0] - 40, cap[1] - 111, 70), (cam_ + 0.1, 600, 930, 20)]
    hx, hy, ha = H1[0][1:]
    for (t0, x0, y0, a0), (t1, x1, y1, a1) in zip(H1, H1[1:]):
        if t >= t0: u = ease(rampa(t, t0, t1)); hx, hy, ha = lerp(x0, x1, u), lerp(y0, y1, u), lerp(a0, a1, u)
    dd = np.array(rot2(1, 0, ha)); hx += dd[0] * (pk + pk2); hy += dd[1] * (pk + pk2)
    calor = sube(t, cc + 0.3, cc + 1.1)
    atando = cam_ <= t
    kc = sube(t, cam_, cam_ + 0.7)
    if kc > 0:
        pts = suave([cap, (cap[0] - 40, cap[1] - 70), (cap[0] - 110, cap[1] - 20), (cap[0] - 150, cap[1] + 120), (cap[0] - 140 + 12 * math.sin(t * 3), cap[1] + 300)], 8)
        P_ = parcial(pts, kc); polilinea(img, P_, MAR, 13); polilinea(img, P_, PAJA, 7)
    base = dict(bi=-14, ai=-8, cabeza=4, torso=4)
    if atando:
        w_ = 10 * math.sin(t * 13)
        pose = jul.manos(x, base, d=(cap[0] - 30 + w_, cap[1] - 26), i=(cap[0] - 70 - w_, cap[1] - 8), esc=e)
    else: pose = jul.manos(x, base, d=(hx, hy), esc=e)
    if t > cq and t < l1: pose['bi'] = -70; pose['ai'] = -150 + 10 * math.sin(t * 12)
    if km > 0: pose = mezcla_pose(pose, con_brazos(camina(fase, d), pose, ('bd', 'ad')), km)
    J = jul.dib(img, x, pose, t, S.K, dir=1, expr='sorpresa' if cq < t < l1 else 'feliz', mira=0.7, esc=e)
    if not atando: pinza(img, J['mano_d'], ha, calor); jul.mano(img, J, 'd')
    humo(img, hole[0], hole[1], t, cpf + 0.25); humo(img, cap[0], cap[1], t, co + 0.9, seed=4)
    fxr(cpf + 0.25, 'chis', 0.8, d=0.7); fxr(co + 0.9, 'chis', 0.7, d=0.5); fxr(cc + 0.3, 'sube', 0.3, d=0.7)
    if ag1 > 0.5:
        kf = kpop(t, ctp - 0.3, l1 - 0.1)
        if kf > 0.1: flecha(img, (hole[0] - 150, hole[1] + 150), (hole[0] - 22, hole[1] + 22), AMA, 12, 30, min(1, kf)); pildora(img, hole[0] - 170, hole[1] + 190, 'AGUJERO', kf, MAR, AMA, 44)
    pildora(img, 300, 1150, 'CON PINZA', kpop(t, cpz, cpf - 0.1), MAR, AMA, 44); fxr(cpz, 'pop', 0.6)
    S.cam = (1.0 + 0.1 * sube(t, cc, cpf) + golpe_zoom(t, [cpf + 0.3, co + 0.9], 0.04, 0.3), 620, 900)
    def aviso(im, cx, cy):
        tri = [(cx, cy - 56), (cx + 62, cy + 46), (cx - 62, cy + 46)]; poli(im, tri, AMA); polilinea(im, tri, MAR, 9, True)
        texto(im, '!', cx, cy + 6, 'round', 70, MAR)
    ficha(S, t, cq, 330, 430, 460, 200, None, '¡Quema!', aviso, t1=l1 - 0.05, tam=62, col_valor=ROJO, sfx='error')
    def nudo(im, cx, cy):
        cy += 14
        texto(im, 'NUDO POR DENTRO', cx, cy - 128, 'round', 32, GRIS)
        tp = [(cx - 90, cy + 70), (cx - 90, cy - 50), (cx + 90, cy - 50), (cx + 90, cy + 70)]
        polilinea(im, tp, MAR, 30); polilinea(im, tp, ROSA, 16)
        linea(im, (cx - 12, cy - 50), (cx + 12, cy - 50), BLA, 34)
        k = sube(t, cnu + 0.1, cnu + 0.5)
        cuerda(im, (cx, cy - 100), (cx, cy - 100 + 115 * k), PAJA, 9)
        if k > 0.95:
            r = 24 * pop(t, cnu + 0.5, 0.25); circ(im, (cx, cy + 24), r + 5, MAR); circ(im, (cx, cy + 24), r, PAJA); linea(im, (cx - 10, cy + 16), (cx + 10, cy + 32), MAR, 5)
    ficha(S, t, cnu - 0.15, 310, 470, 440, 330, dib=nudo, icono=0.0)
    return img

def e_paso4a(S, t):
    img = fondo(t, 'azul', forma=None, sol=(960, 330, 230))
    a = S.a; cl = S.w('llena'); cd = S.w('debajo'); e = 1.25; x = 390
    lleno = 0.7 * sube(t, cl + 0.3, cd + 0.4)
    mesa(img, t)
    R = bidon(img, BPIV[0], BPIV[1], EJ, lleno=lleno, ag=1, tapa=False)
    tp = [(610, MESA - 26), (660, MESA - 26), (660, MESA), (610, MESA)]; poli(img, tp, ROSA); polilinea(img, tp, MAR, 8, True)
    cuerda(img, (636, MESA - 26), (590, MESA + 60 + 6 * math.sin(t * 3)), PAJA, 7, comba=-30)
    kb = sube(t, cl - 0.25, cl + 0.25) - sube(t, cd + 0.45, cd + 0.8)
    ang = 72 * kb; bx = lerp(600, 670, kb); by = lerp(960, 740, kb)
    def BP(u, v):
        a_, b_ = rot2(u, v, ang); return (bx + a_, by + b_)
    pose = jul.manos(x, dict(torso=4, cabeza=6), d=BP(46, 100), i=BP(-46, 100), esc=e)
    J = jul.dib(img, x, pose, t, S.K, dir=1, expr='feliz', mira=0.7, esc=e)
    if kb > 0.9 and lleno < 0.69:
        chorro(img, BP(60, 4), (40, 30), t, R['boca'][1] + 6, w=16, salp=False)
    balde(img, bx, by, 1.0, TEAL, lleno=1 - kb * 0.8, ang=ang)
    jul.mano(img, J, 'd'); jul.mano(img, J, 'i')
    fxr(cl + 0.25, 'agua', 0.6, d=max(0.5, cd + 0.4 - cl - 0.25))
    kl = kpop(t, cd)
    if kl > 0.05:
        ys = BPIV[1] + (215 - 170 * 0.7) * EJ
        for i in range(8):
            xx = BPIV[0] - 190 + i * 50 + (t * 40) % 50
            if xx < BPIV[0] + 170: linea(img, (xx, ys), (xx + 26, ys), AMA, 8)
        pildora(img, 880, ys - 62, 'HASTA AQUÍ', kl, MAR, AMA, 44)
        circ(img, R['ag'], 22 + 4 * math.sin(t * 8), ROJO, 7)
    fxr(cd, 'pop', 0.6)
    S.cam = (1.1 + 0.08 * sube(t, cl, cd), 680, 880)
    return img

def e_paso4b(S, t):
    img = fondo(t, 'dia', forma=None)
    a = S.a; cas = S.w('asa'); cu = S.w('cuélgalo'); ch = S.w('horquetas')
    x, d, km, fase = ruta(t, [(a, -160), (cas - 0.05, 180), (cu, 180), (ch - 0.15, 530), (ch + 0.6, 530), (ch + 0.9, 440)])
    y0 = GT - 215
    sub_ = sube(t, cas + 0.1, cu - 0.02); baja = sube(t, ch - 0.1, ch + 0.12)
    by = lerp(y0, 748, sub_) + (BY - 748) * baja
    bx = x + 200 if t < ch + 0.6 else 730
    osc = 12 * math.sin((t - ch) * 9) * math.exp(-(t - ch) * 2.2) if t > ch else 5 * math.sin(fase * 2) * km
    fijo = t > ch + 0.1
    R = lavamanos(img, t, barra=(bx - PIV[0], by - PIV[1]), bid=dict(ang=osc, lleno=0.7, cuerda=True))
    if t < cas + 0.1: base = jul.manos(x, dict(torso=6), d=(x + 40, y0 + 6))
    elif not fijo: base = jul.manos(x, dict(torso=2), d=(x + 78, by + 4), i=(x + 16, by + 4))
    else: base = mezcla_pose(jul.manos(x, {}, d=(x + 78, by + 4), i=(x + 16, by + 4)), P_JARRAS, sube(t, ch + 0.15, ch + 0.45))
    pose = base
    if km > 0: pose = mezcla_pose(base, con_brazos(camina(fase, d), base), km)
    J = jul.dib(img, x, pose, t, S.K, dir=d or 1, expr='feliz', mira=0.6)
    if not fijo or t < ch + 0.3: jul.mano(img, J, 'd'); jul.mano(img, J, 'i')
    destello(img, 380, y0 + 10, t, cas - 0.05, AMA, 90); fxr(cas - 0.05, 'click', 0.7); fxr(cas + 0.1, 'sube', 0.4)
    fxr(ch + 0.1, 'tum', 0.8); destello(img, PX1, YF, t, ch + 0.1, AMA, 70); destello(img, PX2, YF, t, ch + 0.1, AMA, 70)
    sello(img, 730, 600, kpop(t, ch + 0.45)); fxr(ch + 0.45, 'exito', 0.5)
    S.cam = (1.0 + 0.08 * sube(t, cu, ch), 620, 950)
    return img

def e_paso5a(S, t):
    img = fondo(t, 'dia', forma=None)
    a = S.a; cam_ = S.w('amarra'); cpa = S.w('palo'); cpe = S.w('pedal'); cpm = S.w('palmo')
    x, d, km, fase = ruta(t, [(a, -200), (cam_ - 0.1, 470), (cpe - 0.2, 470), (cpe + 0.3, 330)])
    pone = sube(t, cam_ - 0.1, cam_ + 0.3); ata = sube(t, cpa - 0.5, cpa)
    fin = (PIV[0] - 56 - 2, BY + 18 + LC); pa = (300, SUELO - 8); dv = np.array([fin[0] - pa[0], fin[1] - pa[1]], float); dv /= np.linalg.norm(dv)
    pf0 = (pa, (fin[0] + dv[0] * 34, fin[1] + dv[1] * 34)); pc = ((x, SUELO - 240), (x + 400, SUELO - 240))
    pp = tuple((lerp(pc[i][0], pf0[i][0], pone), lerp(pc[i][1], pf0[i][1], pone)) for i in (0, 1))
    R = lavamanos(img, t, barra=(0, 0), bid=dict(ang=0, lleno=0.7, cuerda=True, atada=ata), pedal=0.0, pedal_pos=pp)
    ag = sube(t, cam_ - 0.15, cam_ + 0.2) - sube(t, cpe - 0.3, cpe - 0.05)
    wx, wy = 24 * math.cos(t * 11), 20 * math.sin(t * 11)
    p_ata = jul.manos(x, dict(P_AGACHA, torso=40 + 3 * math.sin(t * 5.5), cabeza=8 * math.sin(t * 5.5)), d=(fin[0] - 6 + wx, fin[1] - 10 + wy), i=(fin[0] - 44 - wx, fin[1] - 4 - wy))
    p_lleva = jul.manos(x, dict(torso=4), d=(x + 60, SUELO - 236))
    p_fin = jul.manos(x, dict(bi=-12, ai=-6), d=(480, 1100))
    pose = pose_t(t, [(a, p_lleva), (cam_ - 0.15, p_lleva), (cam_ + 0.2, p_ata), (cpe - 0.3, p_ata), (cpe, p_fin), (cpm - 0.1, p_fin), (cpm + 0.2, p_habla1(t))])
    if km > 0: pose = mezcla_pose(pose, con_brazos(camina(fase, d), pose, ('bd', 'ad')), km)
    J = jul.dib(img, x, pose, t, S.K, dir=d or 1, expr='feliz', mira=0.6)
    if ag > 0.5: jul.mano(img, J, 'd'); jul.mano(img, J, 'i')
    for i in range(3):
        kv = sube(t, cam_ + 0.3 + i * (cpa - cam_ - 0.3) / 3, cam_ + 0.5 + i * (cpa - cam_ - 0.3) / 3)
        if kv > 0: elipse(img, (fin[0] - 14 + i * 12, fin[1] + 2), (9, 20 * kv), BLA, 6, ang=20); fxr(cam_ + 0.4 + i * (cpa - cam_ - 0.3) / 3, 'tic', 0.5)
    fxr(cpa - 0.2, 'click', 0.6); fxr(cam_ + 0.25, 'tum', 0.5)
    pildora(img, 470, 1150, 'PEDAL', kpop(t, cpe), MAR, AMA, 50); destello(img, 470, 1230, t, cpe, AMA, 90); fxr(cpe, 'pop', 0.7)
    cota(img, (fin[0] + 70, GT), (fin[0] + 70, fin[1]), '1 palmo ≈ 20 cm', rampa(t, cpm, cpm + 0.5), dx=40, dy=-78, tam=40); fxr(cpm, 'pop', 0.6)
    S.cam = (1.0 + 0.5 * sube(t, cam_ - 0.4, cam_ + 0.3) - 0.22 * sube(t, cpe - 0.3, cpe + 0.1), 600, 1090)
    return img

def e_paso5b(S, t):
    img = fondo(t, 'dia', forma=None)
    a = S.a; cj = S.w('jabón'); cc = S.w('cuerda'); ce = S.w('ensucie')
    x, d, km, fase = ruta(t, [(a, -150), (cj - 0.1, 400), (ce - 0.3, 400), (ce + 0.1, 330)])
    col = sube(t, cj, cj + 0.35)       # sube la mano a la barra
    suelto = t > cc
    u = t - cc
    ang = 40 * math.cos(u * 6.5) * math.exp(-u * 1.6) if suelto else None
    R = lavamanos(img, t, barra=(0, 0), bid=dict(ang=0, lleno=0.7, cuerda=True), pedal=0.0, jabon=dict(ang=ang) if suelto else None)
    mano = (lerp(x + 70, JX - 14, col), lerp(1000, BY + 16, col))
    p_t = jul.manos(x, dict(bi=-12, ai=-6, cabeza=-8), d=mano)
    pose = pose_t(t, [(a, p_t), (cc + 0.1, p_t), (cc + 0.45, P_JARRAS)])
    if km > 0: pose = mezcla_pose(pose, con_brazos(camina(fase, d), pose, ('bd', 'ad')), km)
    J = jul.dib(img, x, pose, t, S.K, dir=d or 1, expr='feliz', mira=0.5)
    if not suelto:
        m = J['mano_d']; cuerda(img, m, (m[0] + 8 * math.sin(t * 6), m[1] + 110), BLA, 5); jabon(img, m[0] + 8 * math.sin(t * 6), m[1] + 128); jul.mano(img, J, 'd')
    fxr(cc, 'click', 0.6); fxr(cc + 0.1, 'whoosh', 0.4)
    for i in range(4):
        uu = (t * 0.7 + i / 4) % 1
        if t > cc + 0.3: circ(img, (JX + 40 * math.sin(i * 2 + uu * 4), BY + 150 - 160 * uu), 10 * (1 - uu) + 3, CELESTE, 4)
    sello(img, JX - 150, 700, kpop(t, ce)); fxr(ce, 'exito', 0.5)
    pildora(img, JX - 150, 810, 'LIMPIO', kpop(t, ce + 0.1), MAR, AMA, 44)
    S.cam = (1.0 + 0.25 * sube(t, cj - 0.3, cj + 0.4), 520, 930)
    return img

def e_paso6(S, t):
    img = fondo(t, 'dia', forma=None)
    a = S.a; cl = S.w('llénalo'); cg = S.w('grava'); cb = S.w('barro'); cmq = S.w('mosquitos')
    x = 640 - 266
    f, n = cavar(t, a + 0.7, cl - 0.25, 3)
    kg = sube(t, cl + 0.35, cg + 0.9)
    monton(img, 110, GT + 6, 90, 14 * n)
    R = lavamanos(img, t, barra=(0, 0), bid=dict(ang=0, lleno=0.7, cuerda=True), pedal=0.0, jabon=dict(ang=3 * math.sin(t * 2)), grava=(n / 3, kg))
    cava = t < cl - 0.2
    kb = sube(t, cl - 0.1, cl + 0.3) - sube(t, cg + 1.0, cg + 1.3)
    ang = 80 * sube(t, cl + 0.15, cl + 0.45) * kb; bx = lerp(240, x + 200, kb); by = lerp(GT - 120, 1010, kb)
    def BP(u, v):
        a_, b_ = rot2(u, v, ang); return (bx + a_, by + b_)
    if cava:
        pose = pose_pala(jul, x, f)
    else:
        pose = mezcla_pose(jul.manos(x, dict(P_AGACHA, torso=30), d=BP(46, 100), i=BP(-46, 100)), jul.manos(x, dict(torso=8), d=BP(46, 100), i=BP(-46, 100)), sube(t, cl, cl + 0.25))
        pose = mezcla_pose(pose, p_habla(t), sube(t, cg + 1.1, cg + 1.4))
    if cava: balde(img, 240, GT - 120, 1.0, TEAL, lleno=1, ccont=PLOMO)
    else: palo(img, (130, GT + 20), (130, GT - 330), 14, NAR, MAR, 5); rrect(img, 100, GT - 60, 160, GT + 30, 12, PLOMO, MAR, 7)
    J = jul.dib(img, x, pose, t, S.K, dir=1, expr='feliz', mira=0.6)
    if cava: dib_pala(img, J, 1, tierra=(f is not None and 0.45 < f < 0.8))
    else:
        if kb > 0.5 and kg < 1:
            for i in range(9):
                uu = (t * 2.6 + i / 9) % 1; p0 = BP(60, 4)
                circ(img, (p0[0] + 50 * uu + 14 * azar(i), p0[1] + 260 * uu * uu + 20 * uu), 11, (PLOMO, GRIS, BLA)[i % 3])
        balde(img, bx, by, 1.0, TEAL, lleno=1 - kg, ccont=PLOMO, ang=ang)
        if kb > 0.3: jul.mano(img, J, 'd'); jul.mano(img, J, 'i')
    for k in range(3):
        rafaga(img, t, a + 0.7 + (k + 0.8) * (cl - 0.95 - a) / 3, (x - 200, SUELO - 400), 8, CAFE, 300, (170, 250), 10, k, 1500, 0.5)
    fxr(cl + 0.4, 'grava', 0.7, d=max(0.5, cg + 0.9 - cl - 0.4))
    def i_barro(im, cx, cy):
        elipse(im, (cx, cy + 20), (70, 30), CAFE); circ(im, (cx - 20, cy + 10), 12, CAFE2); sello(im, cx + 50, cy - 30, kpop(t, cb + 0.25), False, 34)
    def i_mosq(im, cx, cy):
        mx, my = cx - 24 + 8 * math.sin(t * 5), cy + 12 + 6 * math.cos(t * 7); al = 12 * math.sin(t * 50)
        for sg in (-1, 1): elipse(im, (mx + sg * 20, my - 22), (20, 10), CELESTE, ang=sg * (30 + al)); elipse(im, (mx + sg * 20, my - 22), (20, 10), MAR, 4, ang=sg * (30 + al))
        elipse(im, (mx, my), (30, 13), MAR); linea(im, (mx + 26, my), (mx + 58, my + 12), MAR, 5)
        for dx in (-14, 0, 14): linea(im, (mx + dx, my + 8), (mx + dx - 6, my + 34), MAR, 4)
        sello(im, cx + 56, cy - 40, kpop(t, cmq + 0.25), False, 28)
    ficha(S, t, cb, 300, 520, 420, 190, 'SIN', 'barro', i_barro, tam=54)
    ficha(S, t, cmq, 770, 600, 500, 190, 'SIN', 'mosquitos', i_mosq, tam=42, fase=2)
    S.cam = (1.22 - 0.2 * sube(t, cb - 0.4, cb + 0.2), 520, 1040)
    return img

def e_uso(S, t):
    img = fondo(t, 'dia', forma=None)
    a = S.a; cp = S.w('pisa'); ci = S.w('inclina'); cch = S.w('chorrito'); csu = S.w('sueltas'); cci = S.w('cierra')
    l1 = S.l(1); cpo = S.w('poca'); cll = S.w('llave'); cen = S.w('ensuciar'); x = 470
    press = (sube(t, cp, cp + 0.25) - sube(t, csu, csu + 0.18)) + (sube(t, l1 + 0.1, l1 + 0.3) - sube(t, cll - 0.3, cll - 0.1))
    reb = 5 * math.sin((t - csu) * 16) * math.exp(-(t - csu) * 4) if csu < t < l1 else 0
    fl = sube(t, cp + 0.2, cp + 0.4) * (1 - sube(t, csu, csu + 0.15)) + sube(t, l1 + 0.3, l1 + 0.45) * (1 - sube(t, cll - 0.3, cll - 0.15))
    lava = press > 0.5
    R = lavamanos(img, t, barra=(0, 0), bid=dict(ang=TILT * press + reb, lleno=0.7, cuerda=True), pedal=clamp(press), jabon=dict(ang=3 * math.sin(t * 2)), grava=(1, 1), chorro=fl,
                  ch_y=(985 if lava else GT + 14))
    pp = pose_pisa(x, t, clamp(press)); pq = pose_pisa(x, t, 0, lava=False)
    lim = dict(bd=40, ad=150 + 8 * math.sin(t * 6), bi=-40, ai=-150 - 8 * math.sin(t * 6))
    pose = pose_t(t, [(a, pq), (cp - 0.05, pq), (cp + 0.2, pp), (csu, pp), (csu + 0.25, dict(p_habla1(t), torso=0)), (l1, dict(p_habla1(t), torso=0)), (l1 + 0.3, pp), (cll - 0.3, pp), (cll, p_habla(t)), (cen - 0.2, p_habla(t)), (cen + 0.1, lim)])
    J = jul.dib(img, x, pose, t, S.K, dir=1, expr='feliz2' if t > cen else 'feliz', mira=0.6 if t < cll else 0.0)
    if lava:
        for i in range(4):
            u = (t * 1.6 + i / 4) % 1; circ(img, (640 + 60 * (azar(i, 1) - 0.5), 1000 + 240 * u), 8 * (1 - u) + 2, AZUL)
    kf = kpop(t, ci, csu)
    if kf > 0.1:
        arc = [(PIV[0] - 150 + 130 * math.cos(math.radians(g)), BY + 30 - 130 * math.sin(math.radians(g))) for g in range(100, 181, 10)]
        polilinea(img, parcial(arc, min(1, kf)), AMA, 12); flecha(img, arc[-2], arc[-1], AMA, 12, 30)
    for i in range(3): destello(img, J['mano_d'][0] - 30 + 60 * i, J['mano_d'][1] - 50, t, cen + 0.1 + i * 0.12, BLA, 50)
    fxr(cp, 'click', 0.7); fxr(cp + 0.2, 'agua', 0.5, d=max(0.3, csu - cp - 0.2)); fxr(csu, 'click', 0.6); fxr(l1 + 0.1, 'click', 0.6); fxr(l1 + 0.3, 'agua', 0.5, d=max(0.3, cll - l1 - 0.6))
    sello(img, PIV[0] + 20, 620, kpop(t, cci, l1)); fxr(cci, 'ding', 0.5)
    def gota(im, cx, cy):
        g = [(cx, cy - 60), (cx + 40, cy + 6), (cx + 28, cy + 44), (cx, cy + 56), (cx - 28, cy + 44), (cx - 40, cy + 6)]
        P_ = suave(g + [g[0]], 6); poli(im, P_, AZUL); polilinea(im, P_, MAR, 8, True)
    ficha(S, t, cpo, 300, 500, 440, 200, 'GASTA', 'poca agua', gota, t1=cll - 0.1, tam=44)
    def sinllave(im, cx, cy): llave(im, cx, cy - 10, 0.9); sello(im, cx + 50, cy - 36, kpop(t, cll + 0.25), False, 34)
    ficha(S, t, cll, 300, 500, 440, 200, 'SIN TOCAR', 'la llave', sinllave, tam=46)
    S.cam = (1.1 + 0.08 * sube(t, cp, ci) - 0.1 * sube(t, cll - 0.2, cll + 0.3), 620, 960)
    return img

def e_error(S, t):
    img = fondo(t, 'rosa', forma=None, sol=(930, 320, 220))
    a = S.a; cg = S.w('grande'); cac = S.w('acaba'); l1 = S.l(1); cdl = S.w('delgado'); cal = S.w('alcanza'); c50 = S.w('cincuenta')
    l2 = S.l(2) - 0.1; cgo = S.w('gotear'); f3 = t >= l2
    bien = t >= l1 - 0.05; e = 1.5; pv = (720, 560)
    if not bien: lleno = 0.72 - 0.66 * sube(t, cg - 0.2, l1 - 0.3); agr = 15; chw = 30
    elif not f3: lleno = 0.72 - 0.05 * rampa(t, l1, l2); agr = 4; chw = 8
    else: lleno = 0.66 + 0.26 * sube(t, l2 + 0.1, l2 + 0.7) - 0.2 * sube(t, cgo + 0.8, cgo + 1.3); agr = 4; chw = 8
    tilt = TILT * (1 - sube(t, l2 - 0.1, l2 + 0.15))
    palo(img, (pv[0] - 330, pv[1]), (pv[0] + 400, pv[1]), 26)
    R = bidon(img, pv[0], pv[1], e, ang=tilt, lleno=lleno, ag=1, ag_r=agr, ag_tapa=1)
    cuerda(img, R['tapa'], (R['tapa'][0], GT), BLA, 6)
    if lleno > 0.1 and not f3: chorro(img, R['ag'], (-150 if not bien else -90, 20), t, GT + 10, w=chw)
    if f3:
        gotea = lleno > 0.75
        for i in range(8):
            xx = pv[0] - 150 + i * 44 + (t * 36) % 44; linea(img, (xx, R['ag'][1]), (xx + 22, R['ag'][1]), AMA, 7)
        if gotea:
            for i in range(3):
                u = (t * 1.3 + i / 3) % 1; circ(img, (R['ag'][0] - 8, R['ag'][1] + (GT - R['ag'][1]) * u * u), 12 * (1 - 0.4 * u), AZUL)
                if REG is not None: fxr(l2 + 0.7 + i * 0.26, 'gota', 0.5); fxr(l2 + 1.5 + i * 0.26, 'gota', 0.5)
        pildora(img, pv[0] + 40, R['ag'][1] - 60, 'NO PASAR', kpop(t, l2 + 0.4), MAR, AMA, 40)
        sello(img, R['ag'][0] - 130, R['ag'][1] + 120, kpop(t, cgo, cgo + 0.8), False, 70); fxr(cgo, 'error', 0.5)
        sello(img, R['ag'][0] - 130, R['ag'][1] + 120, kpop(t, cgo + 1.3), True, 70); fxr(cgo + 1.3, 'exito', 0.5)
    rect(img, 0, GT, W, H, suelo_col('rosa'))
    if not bien: elipse(img, (500, GT + 10), (60 + 240 * sube(t, cg - 0.2, l1 - 0.3), 16), AZUL)
    if f3: elipse(img, (R['ag'][0] - 8, GT + 10), (20 + 70 * sube(t, l2 + 0.7, cgo + 0.8), 12), AZUL)
    x = 220
    p_mal = dict(bd=150, ad=200 + 8 * math.sin(t * 9), bi=-150, ai=-200 - 8 * math.sin(t * 9), cabeza=8)
    p_ok = jul.manos(x, dict(bi=-12, ai=-6), d=(560, 760))
    pose = pose_t(t, [(a, p_habla1(t)), (cg - 0.2, p_habla1(t)), (cg + 0.1, p_mal), (l1 - 0.1, p_mal), (l1 + 0.2, p_habla(t)), (cal - 0.1, p_habla(t)), (cal + 0.2, p_ok), (l2 - 0.1, p_ok), (l2 + 0.2, jul.manos(x, dict(bi=-12, ai=-6), d=(560, 680))), (cgo, jul.manos(x, dict(bi=-12, ai=-6), d=(560, 680))), (cgo + 0.3, p_habla(t))])
    jul.dib(img, x, pose, t, S.K, dir=1, expr=('sorpresa' if cg < t < l1 else 'feliz'), mira=0.7, col=BLA)
    sello(img, R['ag'][0] - 120, R['ag'][1] - 90, kpop(t, cg, l1 - 0.1), False, 80); fxr(cg, 'error', 0.6)
    pildora(img, R['ag'][0] - 110, R['ag'][1] + 30, 'MUY GRANDE', kpop(t, cg + 0.15, l1 - 0.1), BLA, ROJO, 44)
    fxr(cg - 0.2, 'agua', 0.7, d=max(0.5, l1 - cg - 0.1)); fxr(l1, 'whoosh', 0.5); fxr(l1 + 0.15, 'agua', 0.3, d=max(0.5, l2 - l1 - 0.2))
    if bien: destello(img, pv[0], pv[1] + 200, t, l1, BLA, 260, 12, 0.5, 14)
    S.cam = (1.0 + golpe_zoom(t, [cg, l1, l2 + 0.1], 0.05, 0.3) + 0.04 * sube(t, a, cg), 600, 900)
    def clavo(im, cx, cy):
        linea(im, (cx - 50, cy + 30), (cx + 40, cy - 30), MAR, 13); linea(im, (cx - 46, cy + 27), (cx + 37, cy - 28), PLOMO, 5); linea(im, (cx + 30, cy - 44), (cx + 52, cy - 14), MAR, 11)
        sello(im, cx + 56, cy + 30, kpop(t, cdl + 0.3), True, 30)
    ficha(S, t, cdl - 0.1, 310, 420, 470, 190, 'CLAVO', 'delgado', clavo, tam=52, t1=l2)
    nn = int(52 * sube(t, cal, c50 + 0.3))
    ficha(S, t, cal, 310, 650, 470, 210, 'LAVADAS', f'{nn}+' if nn >= 50 else str(nn), None, tam=92, col_valor=VERDE2, t1=l2)
    for i in range(6): fxr(cal + 0.1 + i * (c50 + 0.2 - cal) / 6, 'tic', 0.4)
    fxr(c50 + 0.3, 'exito', 0.5)
    return img

def e_cta(S, t):
    img = fondo(t, 'dia', forma=None)
    a = S.a; chu = S.w('huerta'); cb = S.w('baño'); cc = S.w('comentarios'); x = 330
    pr = sube(t, cc + 0.6, cc + 0.8)
    lavamanos(img, t, barra=(0, 0), bid=dict(ang=TILT * 0, lleno=0.7, cuerda=True), pedal=0.0, jabon=dict(ang=5 * math.sin(t * 2)), grava=(1, 1))
    pa = jul.manos(x, dict(bi=-12, ai=-6), d=(300, 560)); pb = jul.manos(x, dict(bd=12, ad=6), i=(200, 700))
    pose = pose_t(t, [(a, p_habla(t)), (chu - 0.15, p_habla(t)), (chu + 0.1, pa), (cb - 0.15, pa), (cb + 0.1, p_habla(t, 1.2)), (cc - 0.1, p_habla(t)), (cc + 0.2, p_fiesta(t, cc + 0.2))])
    if t > cc + 0.2: pose = p_fiesta(t, cc + 0.2)
    jul.dib(img, x, pose, t, S.K, expr='feliz2' if t > cc else 'feliz', mira=0.0)
    def i_huerta(im, cx, cy):
        rrect(im, cx - 70, cy + 26, cx + 70, cy + 56, 12, CAFE)
        for i in (-1, 0, 1):
            h = 46 + 8 * math.sin(t * 3 + i); linea(im, (cx + i * 44, cy + 28), (cx + i * 44, cy + 28 - h), VERDE2, 9)
            elipse(im, (cx + i * 44 - 14, cy + 28 - h), (18, 10), VERDE, ang=-30); elipse(im, (cx + i * 44 + 14, cy + 22 - h), (18, 10), VERDE, ang=30)
    def i_bano(im, cx, cy):
        rrect(im, cx - 44, cy - 62, cx + 44, cy + 60, 8, NAR, MAR, 8); circ(im, (cx + 22, cy + 4), 8, MAR); poli(im, [(cx - 60, cy - 62), (cx, cy - 96), (cx + 60, cy - 62)], ROSA)
    ficha(S, t, chu, 290, 430, 420, 200, 'EN LA', 'huerta', i_huerta, tam=52)
    ficha(S, t, cb, 790, 500, 420, 200, 'JUNTO AL', 'baño', i_bano, tam=52, fase=2)
    def com(im):
        for i in range(7):
            t0 = cc + i * 0.22
            if t < t0: continue
            u = t - t0; xx = 120 + 150 * i + 30 * math.sin(u * 2 + i); yy = 1380 - 330 * u - 60 * i % 200
            k = pop(t, t0, 0.25) * (1 - sube(u, 1.6, 2.2))
            if k > 0.05 and yy > 200: globo(im, xx % 1000 + 40, yy, ('💬', '...', '!', '?')[1 + i % 3] if False else ('...', '¡Yo!', '?')[i % 3], k, (BLA, AMA, TEAL)[i % 3], MAR, 44, lado=(-1 if i % 2 else 1))
    for i in range(7): fxr(cc + i * 0.22, 'pop', 0.5, f=520 + 60 * i)
    S.post.append(com)
    confeti(img, t, cc + 0.25, 70, cx=540, cy=800)
    fxr(cc + 0.25, 'exito', 0.6)
    S.cam = (1.0 + 0.05 * sube(t, a, cc), 540, 960)
    return img

ESCENAS = [
    (0, e_gancho, {}),
    (1, e_demo, {}),
    (3, e_mat, dict(chip=('mat', 'MATERIALES'))),
    (5, e_paso1, dict(chip=('paso', 1))),
    (6, e_paso2, dict(chip=('paso', 2))),
    (7, e_paso2b, dict(chip=('paso', 2))),
    (8, e_paso3, dict(chip=('paso', 3))),
    (10, e_paso4a, dict(chip=('paso', 4))),
    (11, e_paso4b, dict(chip=('paso', 4))),
    (12, e_paso5a, dict(chip=('paso', 5))),
    (13, e_paso5b, dict(chip=('paso', 5))),
    (14, e_paso6, dict(chip=('paso', 6))),
    (15, e_uso, dict(chip=('info', 'ASÍ SE USA'))),
    (17, e_error, dict(chip=('error', 'ERROR COMÚN'))),
    (20, e_cta, {}),
]
