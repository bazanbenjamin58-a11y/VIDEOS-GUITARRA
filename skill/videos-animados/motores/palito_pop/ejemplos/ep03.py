"""03 Nivel de manguera."""
from pop import *

TITULO = 'Nivel de manguera'; PASOS = 6; COLA = 2.5
X1, X2 = 250, 850; M100 = 308
def gy(x): return 1160 + (x - 250) * 92 / 600
def su(x): return gy(x) + 20
YM = gy(X1) - M100             # altura absoluta de las marcas (852)
jul = Monito(); ana = Monito(relleno=(255, 178, 200), paja=TEAL, banda=AMA, fase=1.4)
TINTA = (255, 80, 150)

def terreno(img, tema='dia'):
    poli(img, [(0, gy(0)), (W, gy(W)), (W, H), (0, H)], suelo_col(tema))
def escena_campo(t, tema='dia'):
    img = fondo(t, tema, suelo=False, forma=None); terreno(img, tema); return img
def estaca(img, x, alto, hund=0.0, marca=0.0, ym=YM):
    top = gy(x) - alto + hund
    palo(img, (x, gy(x) + 6), (x, top), 24)
    if marca > 0.02: linea(img, (x - 26 * marca, ym), (x + 26 * marca, ym), ROJO, 10)
    return top
def mazo(img, mano, dir):
    m = np.asarray(mano, float); f = m + (dir * 84, 14)
    palo(img, m - (dir * 20, 4), f, 12, NAR, MAR, 5); rrect(img, f[0] - 26, f[1] - 40, f[0] + 26, f[1] + 34, 8, PLOMO, MAR, 7)
def golpes(t, t0, n, per=0.42):
    """-> (fase 0..1 del golpe actual o None, golpes dados)"""
    for i in range(n): fxr(t0 + (i + 0.5) * per, 'martillo', 0.7)
    u = (t - t0) / per
    if u < 0: return None, 0
    if u >= n: return None, n
    f = u - int(u); return f, int(u) + (1 if f >= 0.5 else 0)
def pose_mazo(per, x, top, f, dir, s):
    yy = top - 130 if f is None else top - 130 + 96 * (ease(rampa(f, 0.2, 0.5)) - ease(rampa(f, 0.6, 1.0)))
    obj = (x + dir * 88, yy)
    base = dict(torso=dir * (4 + (10 * ease(rampa(f, 0.2, 0.5)) if f is not None else 0)))
    return per.manos(x, base, d=obj if dir > 0 else None, i=None if dir > 0 else obj, suelo=s)
def nivel_ic(im, cx, cy, off=0.0, e=1.0):
    rrect(im, cx - 110 * e, cy - 26 * e, cx + 110 * e, cy + 26 * e, 12, AMA, MAR, 7); rrect(im, cx - 46 * e, cy - 14 * e, cx + 46 * e, cy + 14 * e, 14, CELESTE, MAR, 5)
    circ(im, (cx + off * 28 * e, cy), 11 * e, BLA)
def rollo(img, x, y, t, e=1.0, agua=0.0):
    for i, r in enumerate((86, 64, 42)):
        circ(img, (x, y), r * e, MAR, 26 * e); circ(img, (x, y), r * e, (228, 240, 255), 14 * e)
        if agua > 0:
            a0 = (t * 140 + i * 90) % 360; elipse(img, (x, y), (r * e, r * e), AZUL, 8 * e, 0, a0, a0 + 200 * agua)

def e_gancho(S, t):
    img = escena_campo(t)
    cp = S.w('pendiente'); cc = S.w('cuánta'); cv = S.w('vista'); ce = S.w('engaña'); x = 260
    tr = max(0, t - 0.55); bx = 400 + 26 * tr + 300 * tr * tr; rot = bx * 1.6
    pone = jul.manos(x, dict(P_AGACHA, torso=30), d=(400, gy(400) - 40), suelo=su(x))
    pose = pose_t(t, [(0, pone), (0.5, pone), (0.9, dict(P_PIENSA)), (cv - 0.2, dict(P_PIENSA, ad=165 + 10 * math.sin(t * 8))), (cv + 0.1, p_habla(t))])
    jul.dib(img, x, pose, t, S.K, expr='duda' if t < cv else 'feliz', mira=0.7, suelo=su(x))
    if bx < 1200:
        by = gy(bx) - 34; circ(img, (bx, by), 34, ROSA); circ(img, (bx, by), 34, MAR, 8)
        for a in (0, 90): linea(img, (bx - 30 * math.cos(math.radians(rot + a)), by - 30 * math.sin(math.radians(rot + a))), (bx + 30 * math.cos(math.radians(rot + a)), by + 30 * math.sin(math.radians(rot + a))), BLA, 7)
    fxr(0.55, 'baja', 0.4, d=1.2); fxr(cp, 'pop', 0.6)
    pildora(img, 700, 900, '¿CUÁNTA?', kpop(t, cc, cv), MAR, AMA, 60); flecha(img, (480, 1080), (900, 1080 + 64), AMA, 12, 30, sube(t, cp - 0.2, cp + 0.3) * (t < cv))
    def ojo(im, cx, cy):
        pts = suave([(cx - 80, cy), (cx, cy - 48), (cx + 80, cy), (cx, cy + 48), (cx - 80, cy)], 8); poli(im, pts, BLA); polilinea(im, pts, MAR, 8, True)
        circ(im, (cx + 26 * math.sin(t * 3), cy), 28, TEAL); circ(im, (cx + 26 * math.sin(t * 3), cy), 12, MAR); sello(im, cx + 80, cy - 46, kpop(t, ce), False, 30)
    ficha(S, t, cv - 0.1, 740, 520, 440, 210, 'A SIMPLE VISTA', 'engaña', ojo, tam=50); fxr(ce, 'error', 0.4)
    S.cam = (1.25 - 0.25 * sube(t, 0.4, 1.4), 480, 960)
    return img

def e_idea(S, t):
    img = escena_campo(t)
    a = S.a; cm = S.w('manguera'); cag = S.w('agua'); cb = S.w('barato'); cf = S.w('falla'); l1 = S.l(1); cpi = S.w('piso'); cce = S.w('cerca'); cca = S.w('cabaña'); x = 300
    k = kpop(t, cm - 0.1); ry = su(x) - 650 + 8 * math.sin(t * 3)
    arriba = jul.manos(x, {}, d=(x + 70, ry + 76), i=(x - 70, ry + 76), suelo=su(x))
    pa = jul.manos(x, dict(bi=-12, ai=-6), d=(560, 760), suelo=su(x))
    pose = pose_t(t, [(a, p_habla(t)), (cm - 0.25, p_habla(t)), (cm, arriba), (l1 - 0.2, arriba), (l1 + 0.1, pa)])
    if t > l1 + 0.1: pose = pa
    J = jul.dib(img, x, pose, t, S.K, expr='feliz2' if cf < t < l1 else 'feliz', mira=0.3, suelo=su(x))
    if k > 0.05:
        yy = ry if t < l1 else lerp(ry, su(x) - 120, sube(t, l1 - 0.2, l1 + 0.2)); xx = x if t < l1 else lerp(x, x - 170, sube(t, l1 - 0.2, l1 + 0.2))
        rollo(img, xx, yy, t, k, sube(t, cag - 0.1, cag + 0.3))
    fxr(cm - 0.1, 'pop', 0.7); fxr(cag, 'agua', 0.4, d=0.8); fxr(cf, 'ding', 0.5)
    ficha(S, t, cb - 0.1, 760, 520, 440, 200, 'EL NIVEL', 'más barato', lambda im, cx, cy: (circ(im, (cx, cy), 54, AMA), circ(im, (cx, cy), 54, MAR, 8), texto(im, '$', cx, cy - 2, 'round', 70, MAR)), t1=l1 - 0.1, tam=44)
    sello(img, 560, ry + 20, kpop(t, cf, l1 - 0.1))
    def i_piso(im, cx, cy):
        for i in range(3): rrect(im, cx - 78 + i * 54, cy + 14, cx - 30 + i * 54, cy + 50, 6, (PLOMO, GRIS, PLOMO)[i], MAR, 6)
        nivel_ic(im, cx, cy - 26, math.sin(t * 3) * 0.3, 0.6)
    def i_cerca(im, cx, cy):
        for i in range(4): palo(im, (cx - 66 + i * 44, cy + 54), (cx - 66 + i * 44, cy - 30), 12, NAR, MAR, 5)
        linea(im, (cx - 84, cy - 14), (cx + 84, cy - 14), ROJO, 6)
    def i_cab(im, cx, cy):
        rrect(im, cx - 60, cy - 10, cx + 60, cy + 44, 4, NAR, MAR, 7); poli(im, [(cx - 80, cy - 10), (cx, cy - 66), (cx + 80, cy - 10)], ROSA); polilinea(im, [(cx - 80, cy - 10), (cx, cy - 66), (cx + 80, cy - 10)], MAR, 7, True)
        for xx in (-50, 50): rrect(im, cx + xx - 16, cy + 44, cx + xx + 16, cy + 62, 3, PLOMO, MAR, 5)
    ficha(S, t, cpi, 770, 400, 420, 180, None, 'Piso', i_piso, tam=52); ficha(S, t, cce, 770, 610, 420, 180, None, 'Cerca', i_cerca, tam=52, fase=1); ficha(S, t, cca, 770, 820, 420, 180, 'CIMIENTOS', 'Cabaña', i_cab, tam=52, fase=2)
    S.cam = (1.0 + 0.06 * sube(t, cm, cf), 480, 960)
    return img

def e_mat(S, t):
    def i_mang(im, cx, cy): rollo(im, cx, cy, t, 0.6)
    def i_gros(im, cx, cy):
        circ(im, (cx, cy), 40, MAR, 22); circ(im, (cx, cy), 40, (228, 240, 255), 10); linea(im, (cx - 22, cy + 66), (cx + 22, cy + 66), MAR, 6)
    def i_agua(im, cx, cy):
        g = [(cx, cy - 60 + 4 * math.sin(t * 4)), (cx + 40, cy + 6), (cx + 28, cy + 44), (cx, cy + 56), (cx - 28, cy + 44), (cx - 40, cy + 6)]
        P_ = suave(g + [g[0]], 6); poli(im, P_, AZUL); polilinea(im, P_, MAR, 8, True)
    def i_est(im, cx, cy):
        for dx in (-26, 26): palo(im, (cx + dx, cy - 56), (cx + dx, cy + 40), 16, NAR, MAR, 6); poli(im, [(cx + dx - 14, cy + 40), (cx + dx + 14, cy + 40), (cx + dx, cy + 66)], MAR)
    def i_marc(im, cx, cy):
        linea(im, (cx - 40, cy + 40), (cx + 34, cy - 34), MAR, 30); linea(im, (cx - 36, cy + 36), (cx + 30, cy - 30), ROJO, 18); linea(im, (cx - 52, cy + 52), (cx - 40, cy + 40), MAR, 10)
    def i_cinta(im, cx, cy):
        rrect(im, cx - 46, cy - 40, cx + 30, cy + 40, 16, AMA, MAR, 8); rrect(im, cx + 30, cy + 14, cx + 70 + 10 * math.sin(t * 4), cy + 36, 3, BLA, MAR, 6)
    def i_ayu(im, cx, cy): ana.dib(im, cx, P_IDLE, t, None, esc=0.3, suelo=cy + 66, sombra_=False, boca=0)
    M = [(S.w('manguera'), 'TRANSPARENTE', '10 metros', i_mang), (S.w('delgada'), 'GROSOR', '1 cm', i_gros), (S.w('agua'), None, 'Agua', i_agua), (S.w('estacas'), 'ESTACAS', '2', i_est),
         (S.w('marcador'), None, 'Marcador', i_marc), (S.w('cinta'), 'CINTA', 'de medir', i_cinta), (S.w('ayudante'), None, 'Ayudante', i_ayu)]
    return materiales(S, t, jul, M, tam=50)

# ---- primer plano: manguera en U entre Monito y Ana
LV = 1050
def u_pts(xa, xb, ya=980, pliegue=0.0):
    xm = (xa + xb) / 2
    pts = [(xa, ya), (xa, 1150), (xa + 50, 1236), (xm - 40 * pliegue, 1256 - 70 * pliegue), (xm, 1256), (xm + 40 * pliegue, 1256 - 70 * pliegue), (xb - 50, 1236), (xb, 1150), (xb, ya)]
    return suave(pts, 8)
def dos(img, S, t, xj, xa_, pj, pa_, ej='feliz', ea='feliz', dj=1, da=-1, col=None):
    Jj = jul.dib(img, xj, pj, t, S.K, dir=dj, expr=ej, mira=0.6, col=col)
    Ja = ana.dib(img, xa_, pa_, t, None, dir=da, expr=ea, mira=-0.6, boca=0, col=col)
    return Jj, Ja
def burbujas(img, t, xs, y0, y1, k, n=5, seed=0):
    for i in range(n):
        u = (t * (0.5 + 0.2 * azar(seed, i)) + azar(seed, i, 2)) % 1; x = xs[i % len(xs)]; y = lerp(y0, y1, u)
        if k > azar(seed, i, 3) * 0.9: circ(img, (x + 3 * math.sin(t * 9 + i), y), 6, BLA)

def e_paso1(S, t):
    img = fondo(t, 'azul', forma=None, sol=(900, 330, 240))
    a = S.a; cl = S.w('llena'); cd = S.w('despacio'); cpu = S.w('puntas'); cbu = S.w('burbuja'); l1 = S.l(1); cgo = S.w('gotas'); cco = S.w('colorante'); cve = S.w('ver')
    xa, xb = 400, 700; lleno = sube(t, cl + 0.3, cbu - 0.2); lv = lerp(1262, LV, lleno)
    palo(img, (xa + 26, GT + 6), (xa + 26, 990), 14, NAR, MAR, 5)
    tin = sube(t, cgo + 0.3, cve + 0.3); col = mezc(AZUL, TINTA, tin)
    manguera(img, u_pts(xa, xb), lv, lv, col)
    kb = (1 - sube(t, cbu + 0.1, cbu + 0.6))
    burbujas(img, t, (xa, xb, xa, xb, xb), 1200, lv + 10, lleno * kb)
    poli(img, [(xa - 40, 940), (xa + 40, 940), (xa + 8, 986), (xa - 8, 986)], AMA); polilinea(img, [(xa - 40, 940), (xa + 40, 940), (xa + 8, 986), (xa - 8, 986)], MAR, 7, True)
    kj = sube(t, cl - 0.25, cl + 0.2) - sube(t, cbu, cbu + 0.4)
    ang = 62 * ease(rampa(kj, 0.4, 1)); jx = lerp(330, xa - 20, kj); jy = lerp(1080, 900, kj)
    def JP(u, v):
        a_, b_ = rot2(u, v, ang); return (jx + a_, jy + b_)
    gota = t > l1 - 0.1
    gx, gy_ = xa - 6, 880
    pj = jul.manos(190, dict(torso=3, cabeza=6, bi=-40, ai=30), d=JP(0, 60) if not gota else (gx - 30, gy_ - 20))
    pa_ = ana.manos(830, dict(torso=-3, cabeza=-6, bd=14, ad=8), i=(xb + 8, 1070))
    Jj, Ja = dos(img, S, t, 190, 830, pj, pa_)
    linea(img, (xa - 14, 1010), (xa + 40, 1010), MAR, 8)
    if not gota:
        lip, _ = jarra(img, jx, jy, ang, 1 - 0.8 * lleno, 1.0)
        if kj > 0.9 and lleno < 1: chorro(img, lip, (30, 10), t, 960, w=10, salp=False)
    else:
        rrect(img, gx - 44, gy_ - 44, gx - 16, gy_ + 10, 8, TINTA, MAR, 6); poli(img, [(gx - 36, gy_ + 10), (gx - 24, gy_ + 10), (gx - 30, gy_ + 34)], MAR)
        for i in range(3):
            u = rampa(t, cgo + i * 0.3, cgo + i * 0.3 + 0.3)
            if 0 < u < 1: circ(img, (gx - 30 + 30 * u, lerp(gy_ + 34, 970, u * u)), 9, TINTA)
            fxr(cgo + i * 0.3 + 0.3, 'gota', 0.6)
    jul.mano(img, Jj, 'd'); ana.mano(img, Ja, 'i')
    fxr(cl + 0.3, 'agua', 0.5, d=max(0.6, cbu - cl - 0.5)); fxr(cbu + 0.3, 'pop', 0.7)
    for xx in (xa + 70, xb - 70): flecha(img, (xx, 1040), (xx, 940), AMA, 12, 28, sube(t, cpu - 0.2, cpu + 0.2) * (t < cbu))
    pildora(img, 545, 640, 'PUNTAS ARRIBA', kpop(t, cpu, cbu - 0.2), MAR, AMA, 44)
    pildora(img, 545, 760, 'SIN BURBUJAS', kpop(t, cbu + 0.3, l1), MAR, AMA, 46); sello(img, 545, 880, kpop(t, cbu + 0.4, l1))
    pildora(img, 545, 640, 'COLORANTE', kpop(t, cco), TINTA, BLA, 46); fxr(cco, 'pop', 0.6)
    S.cam = (1.0 + 0.1 * sube(t, cl, cd) + 0.06 * sube(t, l1, cgo), 545, 980)
    return img

def e_paso2(S, t):
    img = fondo(t, 'azul', forma=None, sol=(900, 330, 240))
    a = S.a; cj = S.w('junta'); ci = S.w('igual'); cs = S.w('si'); cai = S.w('aire'); cva = S.w('vacía'); cll = S.w('llenar')
    xj, dj, kmj, fj = ruta(t, [(a, 190), (a + 0.4, 270), (cj - 0.2, 270), (cj + 0.5, 395)]); xn, dn, kmn, fn = ruta(t, [(cj - 0.2, 830), (cj + 0.5, 695)])
    xa, xb = xj + 130, xn - 130
    arr = sube(t, cva - 0.1, cll + 0.3); des = 1 - arr
    la = LV - 34 * des + 8 * math.sin(t * 9) * math.exp(-max(0, t - cll) * 3) * (t > cva); lb = LV + 34 * des
    P = u_pts(xa, xb); manguera(img, P, la, lb, TINTA)
    if des > 0.05:        # burbuja de aire atrapada
        n = len(P); u = sube(t, cva, cll); idx = int(lerp(n * 0.56, n * 0.86, u));
        if P[idx][1] > lb + 10: polilinea(img, P[idx:idx + 5], (228, 240, 255), 12)
        if cai - 0.2 < t < cva: circ(img, P[idx + 2], 40 + 6 * math.sin(t * 9), AMA, 8); pildora(img, P[idx + 2][0], P[idx + 2][1] - 80, 'AIRE', kpop(t, cai), ROJO, BLA, 44)
    pj = jul.manos(xj, dict(torso=3, cabeza=6, bd=30, ad=120 + 10 * math.sin(t * 5)), i=(xa - 8, 1070), codo_i=1)
    pa_ = ana.manos(xn, dict(torso=-3, cabeza=-6, bd=14, ad=8), i=(xb + 8, 1070))
    if kmj > 0: pj = mezcla_pose(pj, con_brazos(camina(fj, dj), pj), kmj); pa_ = mezcla_pose(pa_, con_brazos(camina(fn, dn), pa_), kmn)
    Jj, Ja = dos(img, S, t, xj, xn, pj, pa_, ej='duda' if cs < t < cva else 'feliz')
    jul.mano(img, Jj, 'i'); ana.mano(img, Ja, 'i')
    if t > ci - 0.2:
        ok = arr > 0.95
        for xx, ll in ((xa, la), (xb, lb)):
            for i in range(4): linea(img, (xx - 110 + i * 60 + (t * 30) % 60 - 30, ll), (xx - 80 + i * 60 + (t * 30) % 60 - 30, ll), VERDE if ok else AMA, 8)
        sello(img, 545, 760, kpop(t, cs - 0.1, cva + 0.2), False, 64); sello(img, 545, 760, kpop(t, cll + 0.35), True, 64)
        pildora(img, 545, 650, 'IGUAL', kpop(t, cll + 0.3), MAR, AMA, 50); pildora(img, 545, 650, 'DESIGUAL', kpop(t, cs - 0.1, cva + 0.2), ROJO, BLA, 46)
    fxr(cs - 0.1, 'error', 0.5); fxr(cva, 'agua', 0.4, d=max(0.4, cll - cva)); fxr(cll + 0.35, 'exito', 0.5)
    S.cam = (1.0 + 0.18 * sube(t, cj, ci), 545, 990)
    return img

def campo_base(img, t, h1=1.0, h2=1.0, m1=0.0, m2=0.0):
    estaca(img, X1, 430, 60 * h1, m1); estaca(img, X2, 500, 60 * h2, m2)

def e_paso3(S, t):
    img = escena_campo(t)
    a = S.a; cc = S.w('clava'); cex = S.w('extremo'); cpr = S.w('primera'); cma = S.w('marca'); cme = S.w('metro'); csu = S.w('suelo')
    f1, n1 = golpes(t, cc, 4); f2, n2 = golpes(t, cc + 0.6, 4)
    xj = X1 - 170; xn = X2 + 170
    top1 = estaca(img, X1, 430, 60 * n1 / 4, sube(t, cme, cme + 0.2)); top2 = estaca(img, X2, 500, 60 * n2 / 4)
    mide = t > cpr - 0.1
    pj = pose_mazo(jul, xj, top1, f1, 1, su(xj)); pa_ = pose_mazo(ana, xn, top2, f2, -1, su(xn))
    if mide:
        pj = mezcla_pose(pj, jul.manos(xj, dict(torso=6), d=(X1 - 30, lerp(gy(X1) - 20, YM, sube(t, cma - 0.1, cme))), suelo=su(xj)), sube(t, cpr - 0.1, cpr + 0.2))
        pa_ = mezcla_pose(pa_, espejo(p_habla1(t)), sube(t, cpr - 0.1, cpr + 0.3))
    Jj = jul.dib(img, xj, pj, t, S.K, dir=1, expr='feliz', mira=0.6, suelo=su(xj)); Ja = ana.dib(img, xn, pa_, t, None, dir=-1, mira=-0.6, boca=0, suelo=su(xn))
    if not mide: mazo(img, Jj['mano_d'], 1); jul.mano(img, Jj, 'd')
    if t < cpr + 0.2: mazo(img, Ja['mano_i'], -1); ana.mano(img, Ja, 'i')
    for i in range(4):
        rafaga(img, t, cc + (i + 0.5) * 0.42, (X1, gy(X1)), 5, CAFE, 200, (-160, -20), 7, i, 1400, 0.35); rafaga(img, t, cc + 0.6 + (i + 0.5) * 0.42, (X2, gy(X2)), 5, CAFE, 200, (-160, -20), 7, i + 9, 1400, 0.35)
        destello(img, X1, top1, t, cc + (i + 0.5) * 0.42, AMA, 50, 6, 0.2); destello(img, X2, top2, t, cc + 0.6 + (i + 0.5) * 0.42, AMA, 50, 6, 0.2)
    cota(img, (X1 + 60, gy(X1)), (X1 + 60, YM), '1 m', rampa(t, cma, cme + 0.2), dx=90, tam=54); fxr(cme, 'pop', 0.7)
    destello(img, X1, YM, t, cme, ROJO, 70)
    pildora(img, X1 + 110, top1 - 190, 'ESTACA 1', kpop(t, cex, cpr), MAR, AMA, 40); pildora(img, X2 - 110, top2 - 190, 'ESTACA 2', kpop(t, cex + 0.2, cpr), MAR, AMA, 40)
    z = sube(t, cpr - 0.2, cpr + 0.4)
    S.cam = (1.0 + 0.3 * z, lerp(540, 330, z), 940)
    return img

def manguera_campo(img, t, ya_top, la, lb, yb_top=None):
    A = (X1 + 36, ya_top); B = (X2 - 36, yb_top if yb_top is not None else YM - 70)
    manguera(img, camino_m(A, B, gy), la, lb, TINTA); return A, B
def sostienen(img, S, t, A, B, extra_j=None, expr='feliz', ana_pose=None):
    xj = X1 - 100; xn = X2 + 100
    pj = jul.manos(xj, dict(torso=5, cabeza=4, **(extra_j or {})), d=(A[0] - 6, A[1] + 50), suelo=su(xj))
    pa_ = ana_pose or ana.manos(xn, dict(torso=-5, cabeza=-4, bd=14, ad=8), i=(B[0] + 6, B[1] + 50), suelo=su(xn))
    Jj = jul.dib(img, xj, pj, t, S.K, dir=1, expr=expr, mira=0.6, suelo=su(xj)); Ja = ana.dib(img, xn, pa_, t, None, dir=-1, mira=-0.6, boca=0, suelo=su(xn))
    jul.mano(img, Jj, 'd'); ana.mano(img, Ja, 'i')
    return Jj, Ja

def e_paso4(S, t):
    img = escena_campo(t)
    a = S.a; cpu = S.w('punta'); csb = S.w('súbela'); cbj = S.w('bájala'); cr = S.w('raya'); cay = S.w('ayudante'); cse = S.w('segunda')
    off = -60 * math.sin(clamp((t - csb + 0.2) / max(0.3, cbj - csb)) * math.pi) + 50 * math.sin(clamp((t - cbj) / max(0.3, cr - cbj)) * math.pi) * (1 - sube(t, cr - 0.3, cr))
    lv = YM - 0.6 * off + 6 * math.sin(t * 8) * (1 - sube(t, cr - 0.2, cr + 0.3))
    campo_base(img, t, 1, 1, 1, 0)
    A, B = manguera_campo(img, t, YM - 70 + off, lv, lv)
    sostienen(img, S, t, A, B)
    for i in range(5): linea(img, (X1 - 120 + i * 50, YM), (X1 - 96 + i * 50, YM), ROJO if abs(lv - YM) > 4 else VERDE, 7)
    if t < cr: flecha(img, (X1 + 110, YM + 40 * (1 if off > 0 else -1)), (X1 + 110, YM + 110 * (1 if off > 0 else -1)), AMA, 12, 28)
    sello(img, X1 + 170, YM - 20, kpop(t, cr + 0.15, cay - 0.2), True, 54); pildora(img, X1 + 200, YM - 120, 'EN LA RAYA', kpop(t, cr, cay - 0.2), MAR, AMA, 44); fxr(cr + 0.15, 'ding', 0.5)
    pildora(img, X2 - 40, YM - 210, 'AYUDANTE', kpop(t, cay), TEAL, MAR, 44); fxr(cay, 'pop', 0.6); destello(img, B[0], B[1], t, cse, AMA, 80)
    for c in (csb, cbj): fxr(c, 'whoosh', 0.3)
    z = sube(t, cay - 0.5, cay + 0.2)
    S.cam = (1.32 - 0.08 * z, lerp(340, 760, z), 930)
    return img

def e_paso5(S, t):
    img = escena_campo(t)
    a = S.a; ce = S.w('esperen'); cq = S.w('quieta'); cp = S.w('prisa'); cm = S.w('marquen'); cqd = S.w('quedó')
    amp = 64 * (1 - sube(t, a + 0.3, cq + 0.2)); la = YM + amp * math.sin(t * 7); lb = YM - amp * math.sin(t * 7)
    campo_base(img, t, 1, 1, 1, sube(t, cqd - 0.1, cqd + 0.15))
    A, B = manguera_campo(img, t, YM - 70, la, lb)
    xn = X2 + 100; marca = sube(t, cm - 0.2, cm + 0.2) - sube(t, cqd + 0.5, cqd + 0.8)
    pa_ = ana.manos(xn, dict(torso=-5, cabeza=-4), i=(B[0] + 6, B[1] + 50), d=(lerp(xn + 60 + 20 * math.sin(t * 5), X2 + 70, marca), lerp(su(xn) - 300 + 30 * math.cos(t * 5), YM + 96, marca)), suelo=su(xn), codo_d=1)
    Jj, Ja = sostienen(img, S, t, A, B, ana_pose=pa_)
    if marca > 0.3:
        m = Ja['mano_d']; q = (X2 + 16, YM + 2); linea(img, m, q, MAR, 16); linea(img, m, q, ROJO, 9); ana.mano(img, Ja, 'd')
    destello(img, X2, YM, t, cqd, ROJO, 70); fxr(cqd, 'pop', 0.7); fxr(a + 0.2, 'agua', 0.35, d=max(0.5, cq - a))
    def reloj(im, cx, cy):
        circ(im, (cx, cy), 56, AMA); circ(im, (cx, cy), 56, MAR, 8)
        for ang, L, w in ((t * 300, 40, 7), (t * 25 - 60, 26, 9)):
            r = math.radians(ang); linea(im, (cx, cy), (cx + math.cos(r) * L, cy + math.sin(r) * L), MAR, w)
    ficha(S, t, ce, 300, 480, 440, 200, 'ESPERA', 'sin prisa', reloj, t1=cm - 0.2, tam=46)
    pildora(img, X2 - 170, YM - 110, 'QUIETA', kpop(t, cq + 0.2, cm), MAR, AMA, 46); pildora(img, X2 - 170, YM - 190, 'MARCA 2', kpop(t, cqd), ROJO, BLA, 46)
    if amp > 3:
        sg = 1 if math.sin(t * 7) > 0 else -1
        flecha(img, (X2 - 100, YM + 50 * sg), (X2 - 100, YM - (20 + amp) * sg), AMA, 12, 26); flecha(img, (X1 + 100, YM - 50 * sg), (X1 + 100, YM + (20 + amp) * sg), AMA, 12, 26)
    S.cam = (1.15 + 0.2 * sube(t, a, cq + 0.3), 760 - 60 * math.sin((t - a) * 0.5), 930)
    return img

def hilo(img, t, k, tens=0.0):
    a = np.array([X1, YM], float); b = np.array([X2, YM], float); e = a + (b - a) * k
    pts = [(lerp(a[0], e[0], i / 20), YM + tens * math.sin(i / 20 * math.pi) * math.sin(t * 40)) for i in range(21)]
    polilinea(img, pts, MAR, 12); polilinea(img, pts, AMA, 6)
def idle2(img, S, t, pj=None, pa_=None, ej='feliz'):
    xj = X1 - 110; xn = X2 + 110
    Jj = jul.dib(img, xj, pj or p_habla(t), t, S.K, dir=1, expr=ej, mira=0.6, suelo=su(xj)); Ja = ana.dib(img, xn, pa_ or dict(P_IDLE), t, None, dir=-1, mira=-0.6, boca=0, suelo=su(xn))
    return Jj, Ja

def e_nivel(S, t):
    img = escena_campo(t)
    a = S.a; cm = S.w('marcas'); cex = S.w('exactamente'); cn = S.w('nivel'); csu = S.w('suba'); l1 = S.l(1); ch = S.w('hilo'); cte = S.w('tenso'); cli = S.w('línea')
    campo_base(img, t, 1, 1, 1, 1)
    rollo(img, 545, gy(545) - 60, t, 0.7)
    kl = sube(t, cm - 0.1, cex + 0.3)
    for i in range(14):
        u = (i + (t * 1.2) % 1) / 14
        if u < kl and t < ch: linea(img, (lerp(X1, X2, u), YM), (lerp(X1, X2, u) + 22, YM), VERDE, 9)
    for i, xx in enumerate((400, 545, 700)):
        k = kpop(t, csu + i * 0.12, l1)
        if k > 0.1: flecha(img, (xx, gy(xx) - 30), (xx, gy(xx) - 110 if i != 1 else gy(xx) - 110), AMA, 10, 24, min(1, k)); cota(img, (xx, YM + 14), (xx, gy(xx) - 130), '', k * 0.44, col=BLA, w=5)
    kh = sube(t, ch - 0.1, cte)
    if kh > 0: hilo(img, t, kh, 10 * math.exp(-max(0, t - cte) * 3) * (t > cte))
    pj = jul.manos(X1 - 110, dict(torso=5), d=(X1 - 20, YM + 6), suelo=su(X1 - 110)); pa_ = ana.manos(X2 + 110, dict(torso=-5), i=(X2 + 20, YM + 6), suelo=su(X2 + 110))
    pj = mezcla_pose(p_habla(t), pj, sube(t, ch - 0.3, ch) - sube(t, cli, cli + 0.3)); pa_ = mezcla_pose(dict(P_IDLE), pa_, sube(t, cte - 0.4, cte) - sube(t, cli, cli + 0.3))
    idle2(img, S, t, pj, pa_)
    pildora(img, 545, YM - 110, 'MISMO NIVEL', kpop(t, cn, ch - 0.2), MAR, AMA, 50); fxr(cn, 'ding', 0.5); fxr(cte, 'click', 0.7)
    pildora(img, 545, YM - 110, 'LÍNEA DE NIVEL', kpop(t, cli), MAR, AMA, 50); fxr(cli, 'exito', 0.5)
    S.post.append(lambda im: None)
    def niv(im, cx, cy): nivel_ic(im, cx, cy, 0.9 * math.sin(t * 5) * math.exp(-max(0, t - cte) * 2), 1.0)
    ficha(S, t, cte, 545, 560, 320, 130, dib=niv, icono=0.0)
    S.cam = (1.0 + 0.05 * sube(t, a, cn), 540, 940)
    return img

def e_paso6(S, t):
    img = escena_campo(t)
    a = S.a; cmi = S.w('mide'); csg = S.w('segunda'); ctr = S.w('treinta'); cba = S.w('baja'); c30 = S.w('treinta', 2); l1 = S.l(1); cme = S.w('menos'); csb = S.w('sube')
    campo_base(img, t, 1, 1, 1, 1); hilo(img, t, 1)
    xn = X2 + 110; mk = sube(t, cmi - 0.1, ctr)
    pa_ = ana.manos(xn, dict(torso=-6, cabeza=-6, bi=-14, ai=-8), d=(X2 - 44, YM + 4), suelo=su(xn), codo_d=1)
    Jj, Ja = idle2(img, S, t, p_habla(t) if t > l1 - 0.2 else dict(p_habla1(t)), pa_)
    m = Ja['mano_d']; rrect(img, m[0] - 34, m[1] - 30, m[0] + 22, m[1] + 30, 12, AMA, MAR, 7); ana.mano(img, Ja, 'd')
    yt = lerp(YM, gy(X2 - 44), mk); linea(img, (X2 - 50, YM + 30), (X2 - 50, yt), MAR, 14); linea(img, (X2 - 50, YM + 30), (X2 - 50, yt), BLA, 8)
    pildora(img, X2 - 190, (YM + gy(X2)) / 2, '1,30 m', kpop(t, ctr - 0.1), MAR, AMA, 52); fxr(ctr, 'pop', 0.7)
    cota(img, (X1 + 70, YM), (X1 + 70, gy(X1)), '1 m', rampa(t, cmi, cmi + 0.5), dx=90, tam=50)
    kb = sube(t, cba - 0.2, cba + 0.3)
    for i in range(12):
        u = i / 12
        if u < kb: linea(img, (lerp(X1, X2 + 60, u), gy(X1)), (lerp(X1, X2 + 60, u) + 24, gy(X1)), BLA, 7)
    cota(img, (X2 + 50, gy(X1)), (X2 + 50, gy(X2)), '30 cm', rampa(t, cba, c30 + 0.1), dx=10, dy=-96, col=ROJO, pc=ROJO, pt=BLA, tam=52)
    fxr(c30, 'ding', 0.5)
    def sube_(im, cx, cy):
        g0, g1 = cy + 70, cy + 20
        poli(im, [(cx - 170, g0), (cx + 170, g1), (cx + 170, cy + 110), (cx - 170, cy + 110)], ROSA)
        for xx, gg in ((cx - 120, g0 - 7), (cx + 120, g1 + 7)): palo(im, (xx, gg), (xx, cy - 90), 10, NAR, MAR, 4)
        linea(im, (cx - 120, cy - 60), (cx + 120, cy - 60), AMA, 6)
        cota(im, (cx - 84, cy - 60), (cx - 84, g0 - 10), '1 m', 1, col=MAR, tam=30, dx=-2, w=5); cota(im, (cx + 84, cy - 60), (cx + 84, g1 + 4), '0,80 m', 1, col=MAR, tam=30, dx=2, w=5)
        flecha(im, (cx + 20, cy + 60), (cx + 60, cy + 10 - 8 * abs(math.sin(t * 5))), VERDE2, 10, 22)
        texto(im, 'MENOS DE 1 m = SUBE', cx, cy - 126, 'round', 36, MAR)
    ficha(S, t, cme - 0.1, 400, 520, 480, 330, dib=sube_, icono=0.0)
    z = sube(t, cmi - 0.2, cmi + 0.3) - sube(t, cba - 0.4, cba + 0.1)
    S.cam = (1.0 + 0.28 * z, lerp(540, 760, z), 940)
    return img

def e_error(S, t):
    img = fondo(t, 'rosa', forma=None, sol=(900, 320, 220))
    a = S.a; cta = S.w('tapar'); cde = S.w('dedo'); cmu = S.w('mueve'); cmal = S.w('mal'); l1 = S.l(1); cdo = S.w('doblada'); cpi = S.w('pisada')
    xa, xb = 390, 700; suelto = sube(t, cmal + 0.3, cmal + 0.6)
    sub_b = 90 * (0.5 - 0.5 * math.cos((t - cta) * 2.2)) * (t > cta) * (1 - suelto)
    la = lerp(LV - 25, LV, suelto) + 14 * math.sin(t * 10) * math.exp(-max(0, t - cmal - 0.4) * 3) * (t > cmal + 0.3); lb = lerp(LV + 60, LV, suelto)
    pl = sube(t, cdo - 0.2, cdo + 0.1) - sube(t, S.b - 0.9, S.b - 0.6)
    P = u_pts(xa, xb, 980, pl)
    Pb = [p if i < len(P) * 0.75 else (p[0], p[1] - sub_b * rampa(i / len(P), 0.75, 1.0)) for i, p in enumerate(P)]
    manguera(img, Pb, la, lb + (0 if t < l1 else 40 * pl), AZUL)
    tapa = sube(t, cta - 0.2, cta + 0.1) * (1 - suelto)
    pj = jul.manos(260, dict(torso=3, cabeza=6, bd=30, ad=120), i=(xa - 4, lerp(1070, 972, tapa)), codo_i=1)
    pa_ = ana.manos(830, dict(torso=-3, cabeza=-6, bd=14, ad=8), i=(xb + 8, 1070 - sub_b))
    Jj, Ja = dos(img, S, t, 260, 830, pj, pa_, ej='duda' if cmu < t < cmal + 0.3 else 'feliz', col=BLA)
    jul.mano(img, Jj, 'i'); ana.mano(img, Ja, 'i')
    if tapa > 0.5: circ(img, (xa, 972), 44 + 5 * math.sin(t * 9), AMA, 8)
    for xx, ll in ((xa, la), (xb, lb)):
        if cmu - 0.2 < t < l1:
            for i in range(3): linea(img, (xx - 80 + i * 60, ll), (xx - 50 + i * 60, ll), BLA if suelto < 0.9 else VERDE, 8)
    sello(img, 545, 760, kpop(t, cmu, cmal + 0.3), False, 64); pildora(img, 545, 650, 'NO TAPES', kpop(t, cde, cmal + 0.3), BLA, ROJO, 48); fxr(cmu, 'error', 0.6)
    sello(img, 545, 760, kpop(t, cmal + 0.6, l1), True, 64); fxr(cmal + 0.6, 'ding', 0.5)
    xm = 545
    if pl > 0.3: circ(img, (xm, 1210), 70 + 6 * math.sin(t * 9), AMA, 8); pildora(img, xm, 1090, 'DOBLADA', kpop(t, cdo, S.b - 0.9), BLA, ROJO, 46)
    kp = sube(t, cpi - 0.15, cpi + 0.05) - sube(t, S.b - 0.9, S.b - 0.7)
    if kp > 0.02:
        bx, by = 610, 1232 - 300 * (1 - kp)
        rrect(img, bx - 30, by - 110, bx + 30, by - 10, 10, CAFE, MAR, 8); rrect(img, bx - 34, by - 40, bx + 70, by, 14, CAFE, MAR, 8)
    fxr(cdo, 'error', 0.5); fxr(cpi, 'tum', 0.7); sello(img, 545, 760, kpop(t, S.b - 0.6), True, 64); fxr(S.b - 0.6, 'ding', 0.5)
    S.cam = (1.0 + 0.1 * sube(t, cta, cde) + 0.08 * sube(t, cdo - 0.3, cdo), lerp(480, 545, sube(t, l1 - 0.3, l1)), lerp(960, 1010, sube(t, cdo - 0.3, cdo)))
    return img

def e_cta(S, t):
    img = escena_campo(t)
    a = S.a; cla = S.w('láser'); cex = S.w('exacto'); l1 = S.l(1); cc = S.w('comentarios')
    campo_base(img, t, 1, 1, 1, 1); hilo(img, t, 1); rollo(img, 545, gy(545) - 60, t, 0.7)
    fi = t > cc + 0.2
    pj = p_fiesta(t, cc + 0.2) if fi else p_habla(t); pa_ = p_fiesta(t + 0.3, cc + 0.35) if t > cc + 0.35 else dict(P_IDLE, bd=14 + 100 * sube(t, cex, cex + 0.3), ad=8 + 150 * sube(t, cex, cex + 0.3))
    idle2(img, S, t, pj, pa_, ej='feliz2' if fi else 'feliz')
    def laser(im, cx, cy):
        rrect(im, cx - 44, cy - 30, cx + 20, cy + 40, 10, PLOMO, MAR, 8); linea(im, (cx + 20, cy), (cx + 90 + 8 * math.sin(t * 20), cy), ROJO, 6); texto(im, '$$$', cx - 12, cy + 4, 'round', 30, MAR)
    ficha(S, t, cla - 0.1, 300, 480, 420, 190, 'ANTES DEL', 'láser', laser, t1=l1 + 0.3, tam=52)
    ficha(S, t, cex - 0.1, 780, 480, 420, 190, 'IGUAL DE', 'exacto', lambda im, cx, cy: (rollo(im, cx, cy, t, 0.5), sello(im, cx + 50, cy - 40, kpop(t, cex + 0.2), True, 28)), t1=l1 + 0.3, tam=52, fase=2)
    comentarios(S, t, cc, xs=(300, 545, 760, 420, 640, 500, 700))
    confeti(img, t, cc + 0.25, 70, cx=540, cy=640)
    S.cam = (1.0 + 0.04 * sube(t, a, cc), 540, 940)
    return img

ESCENAS = [
    (0, e_gancho, {}), (1, e_idea, {}), (3, e_mat, dict(chip=('mat', 'MATERIALES'))),
    (5, e_paso1, dict(chip=('paso', 1))), (7, e_paso2, dict(chip=('paso', 2))), (8, e_paso3, dict(chip=('paso', 3))),
    (9, e_paso4, dict(chip=('paso', 4))), (10, e_paso5, dict(chip=('paso', 5))), (11, e_nivel, dict(chip=('paso', 5))),
    (13, e_paso6, dict(chip=('paso', 6))), (15, e_error, dict(chip=('error', 'ERROR COMÚN'))), (17, e_cta, {}),
]
