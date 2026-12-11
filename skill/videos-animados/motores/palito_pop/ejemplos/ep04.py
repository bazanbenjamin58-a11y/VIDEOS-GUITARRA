"""04 Plantar un árbol frutal."""
from pop import *

TITULO = 'Plantar un arbol frutal'; PASOS = 6; COLA = 2.2
HX = 660; HW_ = 260; HD = 200; TX = HX + 10; UX = HX - 84; PL = 130; PR = 965
TRONCO = (126, 78, 56); RAIZ = (236, 196, 150); T_ARR = CAFE2; T_FON = (196, 130, 92); MEZ = (128, 76, 60); NEGRO = (58, 40, 52); PAJ = (250, 214, 110)
jul = Monito()

def tierra(t, tema='dia', capas=True, sol=(150, 300, 300)):
    img = fondo(t, tema, forma=None, sol=sol)
    if capas: rect(img, 0, GT + 74, W, H, mezc(suelo_col(tema), MAR, 0.14))
    return img
def hoyo4(img, k=1.0, ancho=HW_, prof=HD, x=HX):
    if k > 0.01: rrect(img, x - ancho * (0.5 + 0.5 * k) / 2, GT - 2, x + ancho * (0.5 + 0.5 * k) / 2, GT + prof * k, 16, (70, 36, 60)); rect(img, x - ancho * (0.5 + 0.5 * k) / 2, GT - 2, x + ancho * (0.5 + 0.5 * k) / 2, GT + min(16, prof * k), (70, 36, 60))
def relleno4(img, k, col=MEZ, x=HX, ancho=HW_, prof=HD, monton_=0.0):
    """Mezcla dentro del hoyo hasta la fracción k; monton_ = montoncito central."""
    if monton_ > 0.02: monton(img, x + 10, GT + prof, 90, 90 * monton_, col)
    if k > 0.01:
        y0 = GT + prof * (1 - k); rrect(img, x - ancho / 2, y0, x + ancho / 2, GT + prof, 14, col); rect(img, x - ancho / 2, y0, x + ancho / 2, min(GT + prof - 14, y0 + 14), col)
        for i in range(22):
            px = x + (azar(i, 1) - 0.5) * (ancho - 30); py = GT + prof - azar(i, 2) * prof * k
            circ(img, (px, py - 5), 5, PAJ if i % 3 else NEGRO)
def pila(img, x, h, col, w=110, motas=None):
    monton(img, x, GT + 6, w, h, col)
    if motas and h > 20:
        for i in range(12): circ(img, (x + (azar(i, 4) - 0.5) * w * 1.2, GT - azar(i, 5) * h * 0.6 - 4), 5, motas if i % 2 else NEGRO)
def arbol(img, t, x, yc, e=1.0, hojas=1.0, seco=0.0, bolsa=0.0, raiz_ap=1.0, frutos=0.0, injerto=True, raices=True, podr=0.0):
    if raices:
        for i, a in enumerate((-72, -42, -14, 14, 42, 72)):
            L = (112 + 22 * (i % 2)) * e; g = math.radians(a * lerp(0.3, 1.0, raiz_ap)); w_ = 4 * math.sin(t * 9 + i) * (0.2 < raiz_ap < 0.98)
            pts = suave([(x, yc + 4), (x + math.sin(g) * L * 0.5 + w_, yc + math.cos(g) * L * 0.55), (x + math.sin(g * 1.25) * L, yc + math.cos(g) * L * 0.95 + 10)], 5)
            polilinea(img, pts, MAR, 13 * e); polilinea(img, pts, RAIZ, 6 * e)
    if bolsa > 0.02:
        rrect(img, x - 72 * e, yc + 2, x + 72 * e, yc + 132 * e, 16, (44, 38, 70), MAR, 7); rrect(img, x - 40 * e, yc + 50 * e, x + 40 * e, yc + 84 * e, 6, BLA)
    sw = 4 * math.sin(t * 2) * e; top = (x + sw, yc - 330 * e); ct = mezc(TRONCO, (70, 50, 60), podr)
    pts = suave([(x, yc + 4), (x + sw * 0.3, yc - 170 * e), top], 5); polilinea(img, pts, MAR, 28 * e); polilinea(img, pts, ct, 15 * e)
    for sx, yy, L in ((-1, -230, 80), (1, -260, 84)):
        b0 = (x + sw * 0.5, yc + yy * e); b1 = (b0[0] + sx * L * e, b0[1] - 60 * e); linea(img, b0, b1, MAR, 20 * e); linea(img, b0, b1, ct, 9 * e)
    if injerto:
        circ(img, (x + 2, yc - 58 * e), 19 * e, MAR); circ(img, (x + 2, yc - 58 * e), 12 * e, mezc(TRONCO, BLA, 0.25))
    if podr > 0.05: rrect(img, x - 12 * e, yc - 70 * e * podr, x + 12 * e, yc + 4, 6, (60, 44, 56))
    ch = mezc(VERDE, (206, 160, 70), seco)
    B = [(-78, -296, 60), (70, -318, 64), (0, -392, 74), (-44, -352, 56), (50, -364, 52)]
    for dx, dy, r in B:
        if hojas > 0.05: circ(img, (x + sw + dx * e, yc + dy * e + 3 * math.sin(t * 3 + dx)), r * e * hojas + 6, MAR)
    for dx, dy, r in B:
        if hojas > 0.05: circ(img, (x + sw + dx * e, yc + dy * e + 3 * math.sin(t * 3 + dx)), r * e * hojas, ch)
    for i, (dx, dy) in enumerate(((-70, -280), (60, -300), (-10, -370), (40, -350), (-50, -340))):
        k = clamp(frutos * 5 - i)
        if k > 0: circ(img, (x + sw + dx * e, yc + dy * e), 20 * e * rebote(k) + 3, MAR); circ(img, (x + sw + dx * e, yc + dy * e), 20 * e * rebote(k), ROJO)
def tutor(img, x=UX, top=None, hund=1.0):
    top = (GT - 336) if top is None else top
    palo(img, (x, top + 616), (x, top), 22)
def mazo(img, mano, dir):
    m = np.asarray(mano, float); f = m + (dir * 84, 14)
    palo(img, m - (dir * 20, 4), f, 12, NAR, MAR, 5); rrect(img, f[0] - 26, f[1] - 40, f[0] + 26, f[1] + 34, 8, PLOMO, MAR, 7)
def ocho(img, k, y):
    if k <= 0: return
    for cx_, a0 in ((UX + 4, 0), (TX - 4, 180)):
        elipse(img, (cx_ + (22 if a0 == 0 else -22), y), (40, 20), MAR, 14, 0, 0, 360 * k); elipse(img, (cx_ + (22 if a0 == 0 else -22), y), (40, 20), ROSA, 7, 0, 0, 360 * k)
def plantado(img, t, taza=1.0, agua=0.0, paja=0.0, tie=1.0, frutos=0.0, hojas=1.0, osc=0.0):
    hoyo4(img); relleno4(img, 1.0, mezc(MEZ, (96, 56, 52), osc)); tutor(img)
    arbol(img, t, TX, GT, frutos=frutos, hojas=hojas)
    if taza > 0:
        for sx in (-1, 1): monton(img, TX + sx * 190, GT + 4, 46, 34 * taza, T_FON)
    if agua > 0.02: rrect(img, TX - 150, GT - 22 * agua, TX + 150, GT + 2, 8, AZUL)
    if paja > 0.02:
        for sx in (-1, 1): rrect(img, TX + sx * 34 if sx > 0 else TX - 150, GT - 30 * paja, TX + 150 if sx > 0 else TX - 34, GT + 2, 10, PAJ, MAR, 6)
        for i in range(14): xx = TX - 140 + i * 21; (abs(xx - TX) > 40) and linea(img, (xx, GT - 6), (xx + 14, GT - 24 * paja), mezc(PAJ, CAFE, 0.4), 4)
    ocho(img, tie, GT - 200)

def e_gancho(S, t):
    img = tierra(t, capas=False)
    cs = S.w('secó'); cv = S.w('verano'); x = 330
    for i in range(10):
        a = math.radians(i * 36 + t * 30); r0 = 330 + 14 * math.sin(t * 6 + i)
        linea(img, (150 + math.cos(a) * r0, 300 + math.sin(a) * r0), (150 + math.cos(a) * (r0 + 60), 300 + math.sin(a) * (r0 + 60)), AMA, 14)
    seco = sube(t, 0.2, cs + 0.2)
    arbol(img, t, 700, GT, hojas=1 - 0.55 * seco, seco=seco, raices=False)
    for i in range(7):
        u = (t * 0.45 + i / 7) % 1; lx = 700 + (azar(i, 1) - 0.5) * 220 + 40 * math.sin(u * 6 + i); ly = GT - 320 + 310 * u
        if seco > 0.3: elipse(img, (lx, ly), (16, 9), (206, 160, 70), ang=u * 300 + i * 40)
    pose = pose_t(t, [(0, dict(bd=40, ad=120, bi=-12, ai=-6, cabeza=6)), (cs - 0.1, dict(bd=40, ad=120, bi=-12, ai=-6, cabeza=6)), (cs + 0.2, dict(P_TRISTE)), (cv, dict(P_TRISTE)), (cv + 0.3, dict(bd=115, ad=165, bi=-115, ai=-165))])
    jul.dib(img, x, pose, t, S.K, expr='triste', mira=0.7)
    pildora(img, 700, GT - 520, 'SE SECÓ', kpop(t, cs), ROJO, BLA, 54); fxr(cs, 'error', 0.5)
    S.cam = (1.25 - 0.25 * sube(t, 0.8, cv), 560, 900)
    return img

def e_hoyo(S, t):
    img = tierra(t)
    a = S.a; ch = S.w('hoyo'); cm = S.w('muestro'); cb = S.w('bien'); cpr = S.w('prenda'); x = 300
    bien = sube(t, cb - 0.2, cb + 0.2)
    if bien < 0.5:
        hoyo4(img, 1, 120, 110, 700); arbol(img, t, 700, GT + 4, hojas=0.5, seco=1, raiz_ap=0.0)
        circ(img, (700, GT + 60), 90 + 8 * math.sin(t * 8), ROJO, 9) if t > ch - 0.1 else None
        pildora(img, 900, GT + 60, 'HOYO CHICO', kpop(t, ch), ROJO, BLA, 44); sello(img, 860, GT - 120, kpop(t, ch + 0.2), False, 60)
    else:
        hoyo4(img); relleno4(img, 1.0); arbol(img, t, TX, GT, hojas=pop(t, cb, 0.4), frutos=sube(t, cpr, cpr + 0.8))
        sello(img, 880, GT - 420, kpop(t, cpr), True, 64)
    fxr(ch, 'error', 0.5); fxr(cb - 0.1, 'whoosh', 0.5); fxr(cpr, 'exito', 0.5)
    destello(img, 700, GT - 150, t, cb - 0.05, BLA, 320, 12, 0.5, 14)
    pa = jul.manos(x, dict(bi=-12, ai=-6, cabeza=8), d=(520, 1180))
    pose = pose_t(t, [(a, p_habla1(t)), (ch - 0.3, p_habla1(t)), (ch, pa), (cm - 0.1, pa), (cm + 0.2, p_habla(t)), (cpr - 0.1, p_habla(t)), (cpr + 0.2, p_fiesta(t, cpr + 0.2))])
    if t > cpr + 0.2: pose = p_fiesta(t, cpr + 0.2)
    jul.dib(img, x, pose, t, S.K, expr='feliz', mira=0.7)
    for i, txt in enumerate(('1', '2', '3')): pildora(img, 380 + i * 90, 560, txt, kpop(t, cm + 0.5 + i * 0.18, cpr), AMA, MAR, 56); fxr(cm + 0.5 + i * 0.18, 'pop', 0.5, f=500 + 80 * i)
    S.cam = (1.0 + 0.16 * sube(t, ch - 0.3, ch + 0.2) - 0.16 * sube(t, cb - 0.2, cb + 0.2), 640, 1000)
    return img

def e_mat(S, t):
    def i_arb(im, cx, cy): arbol(im, t, cx, cy + 30, 0.3, bolsa=1, raices=False)
    def i_pala(im, cx, cy): pala(im, (cx + 10, cy + 6), (cx - 30, cy - 50), 80)
    def i_comp(im, cx, cy):
        balde(im, cx, cy - 46, 0.9, TEAL, lleno=1, ccont=NEGRO)
        polilinea(im, suave([(cx - 20 + j * 12, cy - 60 - 8 * math.sin(t * 6 + j)) for j in range(5)], 4), ROSA, 8)
    def i_tutor(im, cx, cy): palo(im, (cx - 40, cy + 56), (cx + 40, cy - 56), 16, NAR, MAR, 6)
    def i_amarra(im, cx, cy):
        for sx in (-1, 1): elipse(im, (cx + sx * 26, cy), (30, 18), MAR, 14); elipse(im, (cx + sx * 26, cy), (30, 18), ROSA, 7)
    def i_agua(im, cx, cy): balde(im, cx, cy - 46, 0.9, PLOMO, lleno=1, ccont=AZUL)
    def i_paja(im, cx, cy):
        monton(im, cx, cy + 46, 70, 70, PAJ)
        for i in range(8): linea(im, (cx - 50 + i * 14, cy + 40), (cx - 44 + i * 14 + 6 * math.sin(t * 4 + i), cy - 4 - 10 * (i % 3)), mezc(PAJ, CAFE, 0.45), 5)
    M = [(S.w('arbolito'), None, 'Arbolito', i_arb), (S.w('pala'), None, 'Pala', i_pala), (S.w('compost'), 'COMPOST', 'maduro', i_comp), (S.w('tutor'), 'TUTOR', '2 metros', i_tutor),
         (S.w('amarra'), 'AMARRA', 'blanda', i_amarra), (S.w('veinte'), 'AGUA', '20 litros', i_agua), (S.w('paja'), 'PAJA U', 'hojas secas', i_paja)]
    return materiales(S, t, jul, M, tam=50)

def e_sol(S, t):
    img = tierra(t, capas=False, sol=(880, 300, 260))
    a = S.a; cso = S.w('sol'); cse = S.w('seis')
    for i in range(10):
        an = math.radians(i * 36 + t * 30); r0 = 290 + 14 * math.sin(t * 6 + i)
        linea(img, (880 + math.cos(an) * r0, 300 + math.sin(an) * r0), (880 + math.cos(an) * (r0 + 60), 300 + math.sin(an) * (r0 + 60)), AMA, 14)
    palo(img, (150, GT + 4), (150, GT - 420), 46, TRONCO)
    for dx, dy, r in ((-90, -470, 150), (60, -520, 170), (150, -420, 130)): circ(img, (150 + dx, GT + dy + 4 * math.sin(t * 2 + dx)), r, VERDE2)
    capa(img, 0.3, lambda im: poli(im, [(0, GT), (430, GT), (520, GT + 110), (0, GT + 110)], MAR))
    x, d, km, fase = ruta(t, [(a, 150), (cso, 560)])
    base = jul.manos(x, dict(torso=4), d=(x + 150, 1040), i=(x + 150, 990))
    if t > cso + 0.3: base = mezcla_pose(base, jul.manos(x, dict(bi=-12, ai=-6), d=(820, 560)), sube(t, cso + 0.3, cso + 0.6))
    pose = mezcla_pose(base, con_brazos(camina(fase, d), base), km) if km > 0 else base
    lev = 60 * (1 - sube(t, cso, cso + 0.25))
    ax = x + 150 if t < cso + 0.3 else 710
    arbol(img, t, ax, GT - 132 - lev, 0.8, bolsa=1, raices=False)
    J = jul.dib(img, x, pose, t, S.K, dir=d or 1, expr='feliz', mira=0.6)
    if t < cso + 0.3: jul.mano(img, J, 'd'); jul.mano(img, J, 'i')
    sello(img, 300, GT - 250, kpop(t, a + 0.5, cso), False, 54); pildora(img, 300, GT - 150, 'SOMBRA', kpop(t, a + 0.5, cso), ROJO, BLA, 44)
    fxr(cso + 0.25, 'tum', 0.6); destello(img, 710, GT - 200, t, cso + 0.25, AMA, 240, 12, 0.5, 12); fxr(cso + 0.3, 'ding', 0.5)
    def reloj(im, cx, cy):
        circ(im, (cx, cy), 60, AMA); circ(im, (cx, cy), 60, MAR, 8)
        elipse(im, (cx, cy), (44, 44), ROSA, -1, -90, 0, 180 * sube(t, cse - 0.2, cse + 0.6)); linea(im, (cx, cy), (cx, cy - 40), MAR, 8)
    ficha(S, t, cse - 0.2, 330, 480, 460, 210, 'SOL DIRECTO', '6 horas o más', reloj, tam=44)
    S.cam = (1.0 + 0.05 * sube(t, a, cso), 560, 960)
    return img

def e_paso1(S, t):
    img = tierra(t)
    a = S.a; cc = S.w('cava'); cs1 = S.w('sesenta'); cs2 = S.w('sesenta', 2); l1 = S.l(1); car = S.w('arriba'); cfo = S.w('fondo'); cfe = S.w('fértil'); x = HX - 270
    f, n = cavar(t, cc, l1 - 0.1, 5)
    hoyo4(img, n / 5)
    pila(img, PL, 26 * min(n, 2.5), T_ARR); pila(img, PR, 28 * max(0, n - 2.5), T_FON, 100)
    T = (l1 - 0.1 - cc) / 5
    for k in range(5):
        tt = cc + (k + 0.8) * T
        if k < 3: rafaga(img, t, tt, (x - 200, SUELO - 400), 9, T_ARR, 300, (170, 250), 10, k, 1500, 0.5)
        else: rafaga(img, t, tt - 0.25, (HX + 60, GT - 40), 9, T_FON, 520, (-70, -40), 10, k, 1500, 0.6)
    pose = pose_pala(jul, x, f) if t < l1 + 0.2 else mezcla_pose(pose_pala(jul, x, None), p_habla1(t), 0)
    J = jul.dib(img, x, pose, t, S.K, dir=1, expr='feliz', mira=0.6)
    dib_pala(img, J, 1, tierra=(f is not None and 0.45 < f < 0.8))
    cota(img, (HX - HW_ / 2, GT - 50), (HX + HW_ / 2, GT - 50), '60 cm', rampa(t, cs1, cs1 + 0.5), dy=-62, tam=50); cota(img, (HX + HW_ / 2 + 50, GT), (HX + HW_ / 2 + 50, GT + HD), '60 cm', rampa(t, cs2, cs2 + 0.5), dx=110, tam=50)
    fxr(cs1, 'pop', 0.6); fxr(cs2, 'pop', 0.6)
    k1 = kpop(t, car); k2 = kpop(t, cfo)
    if k1 > 0.05: flecha(img, (HX - 150, GT + 36), (PL + 90, GT - 70), AMA, 10, 26, min(1, k1)); pildora(img, PL + 110, GT - 190, 'DE ARRIBA', k1, T_ARR, BLA, 42)
    if k2 > 0.05: flecha(img, (HX + 110, GT + 150), (PR - 60, GT - 70), AMA, 10, 26, min(1, k2)); pildora(img, PR - 60, GT - 190, 'DEL FONDO', k2, T_FON, MAR, 42)
    fxr(car, 'pop', 0.6); fxr(cfo, 'pop', 0.6, f=440)
    for i in range(3): destello(img, PL - 40 + 40 * i, GT - 60 - 20 * (i % 2), t, cfe + i * 0.15, AMA, 50)
    pildora(img, PL + 150, GT - 300, 'LA MÁS FÉRTIL', kpop(t, cfe), MAR, AMA, 44); fxr(cfe, 'ding', 0.5)
    S.cam = (1.14 - 0.14 * sube(t, l1 - 0.4, l1 + 0.2), 620, 1040)
    return img

def e_paso2(S, t):
    img = tierra(t)
    a = S.a; cmz = S.w('mezcla'); cco = S.w('compost'); cdo = S.w('dos'); cun = S.w('una'); cna = S.w('nada'); cqu = S.w('quema'); x = 400
    hoyo4(img); pila(img, PR, 70, T_FON, 100)
    mez = sube(t, cun, cna)
    pila(img, PL, 65 + 22 * mez, mezc(T_ARR, MEZ, mez), 120, PAJ if mez > 0.3 else None)
    kb = sube(t, cco - 0.3, cco + 0.1) - sube(t, cun + 0.5, cun + 0.9)
    vier = sube(t, cun - 0.3, cun) * kb
    ang = -80 * vier; bx = lerp(300, 230, kb); by = lerp(GT - 120, 940, kb)
    def BP(u, v):
        a_, b_ = rot2(u, v, ang); return (bx + a_, by + b_)
    rev = t > cun + 0.9
    if rev:
        w_ = 44 * math.sin(t * 9)
        pose = jul.manos(x, dict(torso=-16, md=-10, pd=-10, mi=14, pi=14), i=(x - 150, SUELO - 190 + w_), d=(x - 60, SUELO - 320 + w_ * 0.6))
    else:
        pose = mezcla_pose(p_habla1(t), jul.manos(x, dict(torso=-6), d=BP(46, 100), i=BP(-46, 100)), sube(t, cco - 0.4, cco - 0.1))
    J = jul.dib(img, x, pose, t, S.K, dir=-1, expr='feliz', mira=-0.6)
    if rev:
        dib_pala(img, J, -1)
        for i in range(4): rafaga(img, t, cun + 1.0 + i * 0.35, (PL + 20, GT - 70), 6, MEZ, 240, (-150, -30), 9, i, 1400, 0.4); fxr(cun + 1.0 + i * 0.35, 'pala', 0.5)
    else:
        if vier > 0.8:
            for i in range(8):
                u = (t * 2.4 + i / 8) % 1; p0 = BP(-60, 4); circ(img, (p0[0] - 40 * u, p0[1] + 250 * u * u), 12, NEGRO)
        balde(img, bx, by, 1.0, TEAL, lleno=1 - mez, ccont=NEGRO, ang=ang)
        if kb > 0.3: jul.mano(img, J, 'd'); jul.mano(img, J, 'i')
    fxr(cun - 0.1, 'grava', 0.4, d=0.7)
    def receta(im, cx, cy):
        for i in range(3):
            k = kpop(t, (cdo if i < 2 else cun) + 0.12 * (i if i < 2 else 0)); xx = cx - 150 + i * 150
            if k > 0.05:
                monton(im, xx, cy + 40, 52 * k, 60 * k, T_ARR if i < 2 else NEGRO); linea(im, (xx - 56, cy + 40), (xx + 56, cy + 40), MAR, 7)
            if i: texto(im, '+', xx - 75, cy + 6, 'round', 50, GRIS)
        texto(im, '2 de tierra  +  1 de compost', cx, cy - 76, 'round', 30, GRIS)
    ficha(S, t, cdo - 0.15, 620, 520, 560, 250, dib=receta, icono=0.0, t1=cna - 0.1); fxr(cdo, 'pop', 0.6); fxr(cun, 'pop', 0.6, f=640)
    def fresco(im, cx, cy):
        monton(im, cx, cy + 46, 60, 66, (112, 84, 40)); linea(im, (cx - 66, cy + 46), (cx + 66, cy + 46), MAR, 7)
        for i in range(3): polilinea(im, [(cx - 30 + i * 30 + 6 * math.sin(t * 6 + j + i), cy - 30 - j * 14) for j in range(4)], GRIS, 5)
        sello(im, cx + 60, cy - 30, kpop(t, cna + 0.3), False, 30)
    ficha(S, t, cna, 620, 520, 520, 220, 'ABONO FRESCO', 'quema raíces', fresco, tam=44, sfx='error')
    pildora(img, PL + 60, GT - 240, 'MEZCLA', kpop(t, cun + 0.9), MAR, AMA, 46)
    S.cam = (1.0 + 0.1 * sube(t, cco, cun), 420, 1000)
    return img

def e_paso3(S, t):
    img = tierra(t)
    a = S.a; ccl = S.w('clava'); can = S.w('antes'); cda = S.w('dañar'); l1p = S.w('ponlo'); cvi = S.w('viento'); x = UX - 180
    per = 0.42; n = 5; u = (t - ccl) / per
    f = None if (u < 0 or u >= n) else u - int(u); hechos = 0 if u < 0 else n if u >= n else int(u) + (1 if f >= 0.5 else 0)
    for i in range(n): fxr(ccl + (i + 0.5) * per, 'martillo', 0.7); destello(img, UX, GT - 336 - 80 * (1 - (i + 1) / n), t, ccl + (i + 0.5) * per, AMA, 50, 6, 0.2)
    top = GT - 336 - 80 * (1 - hechos / n) - 300 * (1 - sube(t, a + 0.2, a + 0.6))
    hoyo4(img); pila(img, PL, 87, MEZ, 120, PAJ); pila(img, PR, 70, T_FON, 100)
    tutor(img, UX + (5 * math.sin(t * 9) if t > l1p else 0), top)
    viento_k = sube(t, l1p - 0.3, l1p + 0.2)
    if viento_k > 0:
        for i in range(5):
            uu = (t * 0.8 + i / 5) % 1; y = lerp(GT - 520, GT - 120, azar(i, 3)); xx = lerp(-200, 900, uu)
            pts = [(xx + j * 34, y + 14 * math.sin(j * 0.9 + t * 5 + i)) for j in range(7)]
            capa(img, viento_k * math.sin(uu * math.pi), lambda im: polilinea(im, pts, BLA, 8))
    yy = top - 130 if f is None else top - 130 + 96 * (ease(rampa(f, 0.2, 0.5)) - ease(rampa(f, 0.6, 1.0)))
    golpea = ccl - 0.3 < t < ccl + n * per + 0.2
    if t < ccl - 0.3: pose = jul.manos(x, dict(torso=4), d=(UX - 14, top + 300), i=(UX - 14, top + 380))
    elif golpea: pose = jul.manos(x, dict(torso=4 + (10 * ease(rampa(f, 0.2, 0.5)) if f is not None else 0)), d=(x + 88, yy))
    else: pose = pose_t(t, [(ccl + n * per + 0.2, p_habla(t)), (l1p - 0.2, p_habla(t)), (l1p + 0.1, jul.manos(x, dict(bd=12, ad=6), i=(x - 150 + 40 * math.sin(t * 7), 800 + 30 * math.cos(t * 7)))), (cvi + 0.9, jul.manos(x, dict(bd=12, ad=6), i=(x - 150 + 40 * math.sin(t * 7), 800 + 30 * math.cos(t * 7))))])
    J = jul.dib(img, x, pose, t, S.K, dir=1, expr='feliz', mira=0.6 if t < l1p else -0.5)
    if golpea: mazo(img, J['mano_d'], 1); jul.mano(img, J, 'd')
    elif t < ccl - 0.3: jul.mano(img, J, 'd'); jul.mano(img, J, 'i')
    pildora(img, 760, GT - 420, 'ANTES DE PLANTAR', kpop(t, can, l1p - 0.2), MAR, AMA, 44); fxr(can, 'pop', 0.6)
    flecha(img, (120, GT - 560), (420, GT - 560), BLA, 14, 34, viento_k); pildora(img, 300, GT - 640, 'VIENTO', kpop(t, cvi), BLA, MAR, 46); fxr(cvi - 0.2, 'soplo', 0.6, d=1.0)
    def raiz(im, cx, cy):
        arbol(im, t, cx - 10, cy - 20, 0.42, raices=True, hojas=0); palo(im, (cx + 34, cy - 110), (cx + 34, cy + 60), 10, NAR, MAR, 4); sello(im, cx + 70, cy - 60, kpop(t, cda + 0.2), False, 30)
    ficha(S, t, cda - 0.2, 780, 560, 380, 300, dib=raiz, icono=0.0, t1=l1p - 0.2, sfx='error')
    S.cam = (1.0 + 0.1 * sube(t, ccl, can) + 0.08 * sube(t, l1p - 0.2, cvi + 0.5), 560 - 60 * sube(t, l1p - 0.2, cvi + 0.5), 980)
    return img

def e_paso4(S, t):
    img = tierra(t)
    a = S.a; csa = S.w('saca'); csu = S.w('suelta'); cpo = S.w('ponlo'); cce = S.w('centro'); cmo = S.w('montoncito'); l1 = S.l(1); ccu = S.w('cuello'); cra = S.w('ras')
    hoyo4(img); pila(img, PL, 87 - 30 * sube(t, cmo - 0.6, cmo), MEZ, 120, PAJ); pila(img, PR, 70, T_FON, 100)
    relleno4(img, 0, monton_=sube(t, cmo - 0.6, cmo - 0.1) if t < l1 - 0.2 else 1)
    tutor(img)
    saca = sube(t, csa - 0.1, csa + 0.4); mv = ease(rampa(t, cpo - 0.1, cce + 0.1)); baja = ease(rampa(t, cce + 0.1, cce + 0.6))
    ax = lerp(470, TX, mv); ay = lerp(GT - 132, GT - 300, saca) + (GT + 18 - (GT - 300)) * baja
    ay = ay - 18 * sube(t, ccu - 0.3, cra - 0.1) if t > l1 - 0.3 else ay
    if saca > 0.02:
        hb = 132 * (1 - 0.6 * saca); rrect(img, 470 - 72, GT - hb, 470 + 72, GT, 14, (44, 38, 70), MAR, 7)
    xs = [(a, 250), (a + 0.5, 330), (cpo - 0.1, 330), (cce + 0.1, 500)]
    x, d, km, fase = ruta(t, xs)
    ra = sube(t, csu - 0.1, cpo - 0.2)
    pose = jul.manos(x, dict(torso=6), d=(ax - 8, ay - 150), i=(ax - 8, ay - 90) if not (0.02 < ra < 0.98) else (ax - 30 + 30 * math.sin(t * 12), ay + 60 + 20 * math.cos(t * 12)))
    if t > cce + 0.8: pose = mezcla_pose(pose, jul.manos(x, dict(bi=-12, ai=-6, cabeza=8), d=(TX - 60, GT - 30)) if t > l1 - 0.2 else p_habla(t), sube(t, cce + 0.8, cce + 1.1))
    if km > 0: pose = mezcla_pose(pose, con_brazos(camina(fase, d), pose), km)
    arbol(img, t, ax, ay, bolsa=1 - saca if saca < 0.05 else 0, raiz_ap=ra)
    J = jul.dib(img, x, pose, t, S.K, dir=1, expr='feliz', mira=0.6)
    if t < cce + 0.8: jul.mano(img, J, 'd'); jul.mano(img, J, 'i')
    fxr(csa, 'sube', 0.4); fxr(csu, 'rasga', 0.4, d=0.5); fxr(cce + 0.6, 'tum', 0.6)
    pildora(img, 660, GT - 600, 'SIN BOLSA', kpop(t, csa + 0.2, csu), MAR, AMA, 44); pildora(img, ax + 150, ay + 150, 'RAÍCES SUELTAS', kpop(t, csu + 0.2, cpo), MAR, AMA, 40)
    if t > l1 - 0.2:
        kc = kpop(t, ccu, S.b)
        circ(img, (TX, ay), 44 + 5 * math.sin(t * 8), AMA, 8) if kc > 0.1 else None
        pildora(img, TX + 190, ay - 90, 'CUELLO', kc, MAR, AMA, 46); flecha(img, (TX + 150, ay - 60), (TX + 50, ay - 10), AMA, 10, 24, min(1, kc))
        kr = sube(t, cra - 0.4, cra)
        for i in range(12):
            if i / 12 < kr: linea(img, (HX - 280 + i * 48, GT), (HX - 256 + i * 48, GT), VERDE if abs(ay - GT) < 3 else BLA, 8)
        sello(img, TX - 200, GT - 110, kpop(t, cra + 0.1)); pildora(img, TX - 200, GT - 220, 'AL RAS', kpop(t, cra), MAR, AMA, 46); fxr(cra + 0.1, 'ding', 0.5); fxr(ccu, 'pop', 0.6)
    z = sube(t, l1 - 0.3, ccu)
    S.cam = (1.0 + 0.45 * z, lerp(560, 680, z), lerp(960, 1160, z))
    return img

def e_paso5(S, t):
    img = tierra(t)
    a = S.a; cr = S.w('rellena'); cap = S.w('apisona'); csu = S.w('suave'); cpi = S.w('pie'); cai = S.w('aire'); x0 = 420
    f, n = cavar(t, cr, cap - 0.3, 4)
    k = n / 4
    hoyo4(img); pila(img, PL, 87 * (1 - 0.8 * k), MEZ, 120, PAJ); pila(img, PR, 70, T_FON, 100)
    relleno4(img, 0.25 + 0.75 * k - 0.06 * sube(t, cap, cai), monton_=1); tutor(img); arbol(img, t, TX, GT)
    T = (cap - 0.3 - cr) / 4
    for i in range(4): rafaga(img, t, cr + (i + 0.8) * T, (x0 + 150, SUELO - 230), 9, MEZ, 240, (-40, 20), 10, i, 1500, 0.45)
    pisa = t > cap - 0.25
    x, d, km, fase = ruta(t, [(cap - 0.25, x0), (cap + 0.15, 470)])
    if not pisa: pose = pose_pala(jul, x, f, -1)
    else:
        tap = abs(math.sin((t - cap) * 6)); pose = pie(jul, x, dict(p_habla1(t), torso=6), (x + 120, SUELO - 6 - 46 * tap))
        for i in range(6): fxr(cap + 0.15 + (i + 0.5) * math.pi / 6, 'tum', 0.35)
    if km > 0: pose = mezcla_pose(pose, camina(fase, d), km)
    J = jul.dib(img, x, pose, t, S.K, dir=1 if pisa else -1, expr='feliz', mira=0.5)
    if not pisa: dib_pala(img, J, -1, tierra=(f is not None and 0.45 < f < 0.8))
    else: palo(img, (250, GT + 20), (250, GT - 330), 14, NAR, MAR, 5); rrect(img, 220, GT - 60, 280, GT + 30, 12, PLOMO, MAR, 7)
    if t > cai - 0.4:
        for i in range(6):
            uu = (t * 0.9 + i / 6) % 1; bx = HX - 100 + i * 42; circ(img, (bx + 6 * math.sin(t * 8 + i), GT + 120 - 200 * uu), 9 * (1 - uu) + 3, BLA, 4)
    pildora(img, 800, GT - 150, 'SUAVE', kpop(t, csu, cai), MAR, AMA, 48); pildora(img, 800, GT - 150, 'SIN AIRE', kpop(t, cai), MAR, AMA, 48); fxr(csu, 'pop', 0.6); fxr(cai, 'pop', 0.6)
    S.cam = (1.0 + 0.2 * sube(t, cap - 0.3, cap + 0.3), 600, 1080)
    return img

def e_paso6(S, t):
    img = tierra(t)
    a = S.a; cta = S.w('taza'); cri = S.w('riega'); cve = S.w('veinte'); cde = S.w('despacio'); cas = S.w('asienta'); x = 400
    taza = sube(t, cta - 0.4, cta + 0.2); rg = sube(t, cri, cri + 0.3) - sube(t, cde + 0.4, cde + 0.8)
    lit = sube(t, cri + 0.3, cde + 0.3); agua = lit * (1 - sube(t, cde + 0.5, cas + 0.8))
    plantado(img, t, taza=taza, agua=agua, tie=0, osc=lit)
    pila(img, PR, 70 * (1 - 0.7 * taza), T_FON, 100)
    for sx in (-1, 1): rafaga(img, t, cta - 0.35, (TX + sx * 190, GT - 10), 7, T_FON, 220, (-160, -20), 9, sx + 3, 1400, 0.4)
    pose, bx, by, ang, BP = verter(jul, x, t, rg, (330, GT - 130), (520, 965), 70)
    forma = jul.manos(x, dict(P_AGACHA, torso=34), d=(TX - 190 + 16 * math.sin(t * 12), GT - 30), i=(TX - 220 - 16 * math.sin(t * 12), GT - 20))
    if t < cri - 0.2: pose = mezcla_pose(p_habla1(t), forma, sube(t, cta - 0.5, cta - 0.3) - sube(t, cta + 0.3, cri - 0.2))
    if t > cde + 0.8: pose = mezcla_pose(pose, p_habla(t), sube(t, cde + 0.8, cde + 1.1))
    J = jul.dib(img, x, pose, t, S.K, dir=1, expr='feliz', mira=0.6)
    if rg > 0.85 and lit < 1: chorro(img, BP(60, 4), (90, 0), t, GT - 14, w=14)
    if t > cri - 0.2: balde(img, bx, by, 1.0, PLOMO, lleno=1 - lit, ccont=AZUL, ang=ang)
    else: balde(img, 330, GT - 130, 1.0, PLOMO, lleno=1, ccont=AZUL)
    if rg > 0.3: jul.mano(img, J, 'd'); jul.mano(img, J, 'i')
    fxr(cta - 0.35, 'pala', 0.5); fxr(cri + 0.3, 'agua', 0.6, d=max(0.8, cde + 0.3 - cri - 0.3))
    pildora(img, TX, GT - 470, 'TAZA DE TIERRA', kpop(t, cta, cri), MAR, AMA, 44)
    ficha(S, t, cve - 0.2, 310, 480, 420, 230, 'RIEGO', f'{int(20 * lit)} L', lambda im, cx, cy: balde(im, cx, cy - 50, 0.9, PLOMO, lleno=1, ccont=AZUL), tam=80, col_valor=AZUL)
    for i in range(3): flecha(img, (TX - 100 + i * 100, GT + 30), (TX - 100 + i * 100, GT + 110), AZUL, 10, 24, sube(t, cas - 0.2, cas + 0.2))
    S.cam = (1.0 + 0.12 * sube(t, cta - 0.5, cta), 620, 1040)
    return img

def e_paja(S, t):
    img = tierra(t)
    a = S.a; cdi = S.w('diez'); cpj = S.w('paja'); cto = S.w('tocar'); cam_ = S.w('amarra'); coc = S.w('ocho'); cfl = S.w('flojo'); l1 = S.l(1); chm = S.w('humedad'); cmz = S.w('maleza'); x = 400
    paja = sube(t, a + 0.3, cpj + 0.3); tie = sube(t, cam_ + 0.3, coc + 0.3)
    plantado(img, t, taza=1, paja=paja, tie=tie, osc=1)
    echa = paja < 1
    if echa:
        for i in range(12):
            u = (t * 1.8 + i / 12) % 1; circ(img, (lerp(x + 100, TX - 130 + 260 * azar(i), u), GT - 260 + 240 * u * u - 80 * math.sin(u * 3)), 7, PAJ)
        pose = jul.manos(x, dict(torso=6), d=(x + 110 + 30 * math.sin(t * 9), GT - 250 + 30 * math.cos(t * 9)), i=(x + 80 - 30 * math.sin(t * 9), GT - 220))
    elif t < cam_: pose = jul.manos(x, dict(bi=-40, ai=-120 - 16 * math.sin(t * 6), cabeza=8, torso=6 + 3 * math.sin(t * 3)), d=(TX - 90 + 26 * math.sin(t * 6), GT - 70 + 20 * math.cos(t * 6)))
    else:
        w_ = 12 * math.sin(t * 13) * (tie < 1)
        pose = mezcla_pose(jul.manos(x, dict(torso=8), d=(UX - 10 + w_, GT - 200), i=(UX - 40 - w_, GT - 190)), dict(P_JARRAS), sube(t, cfl, cfl + 0.3))
    if t >= cam_ - 0.3: xj, d, km, fase = ruta(t, [(cam_ - 0.3, x), (cam_ + 0.1, UX - 150)])
    else: xj, d, km = x, 0, 0
    if t >= cam_ - 0.3 and t >= cam_:
        w_ = 12 * math.sin(t * 13) * (tie < 1)
        pose = mezcla_pose(jul.manos(xj, dict(torso=8), d=(UX - 10 + w_, GT - 200), i=(UX - 40 - w_, GT - 190)), dict(P_JARRAS), sube(t, cfl, cfl + 0.3))
    if km > 0: pose = mezcla_pose(pose, camina(fase, d), km)
    jul.dib(img, xj, pose, t, S.K, dir=1, expr='feliz', mira=0.6)
    cota(img, (TX + 190, GT), (TX + 190, GT - 32), '10 cm', rampa(t, cdi, cdi + 0.5) * (1 - sube(t, cam_ - 0.3, cam_)), dx=100, tam=46); fxr(cdi, 'pop', 0.6)
    if cto - 0.2 < t < cam_ - 0.2: circ(img, (TX, GT - 14), 50 + 5 * math.sin(t * 8), AMA, 8)
    pildora(img, TX + 60, GT + 90, 'SIN TOCAR EL TRONCO', kpop(t, cto, cam_ - 0.2), MAR, AMA, 40); fxr(cto, 'pop', 0.6)
    pildora(img, TX + 150, GT - 290, 'EN OCHO', kpop(t, coc, cfl), MAR, AMA, 44); pildora(img, TX + 150, GT - 290, 'FLOJO', kpop(t, cfl, l1), MAR, AMA, 44); fxr(coc, 'pop', 0.6); fxr(cfl, 'ding', 0.5)
    for sx in (-1, 1):
        km_ = kpop(t, cmz - 0.3); wx = TX + sx * 290
        if km_ > 0.05:
            for g in (-30, 0, 30): linea(img, (wx, GT), (wx + math.sin(math.radians(g + 8 * math.sin(t * 5))) * 60 * km_, GT - 60 * km_), VERDE2, 9)
            sello(img, wx, GT - 110, kpop(t, cmz + 0.1), False, 34)
    for i in range(3):
        u = (t * 0.8 + i / 3) % 1
        if t > chm - 0.1: circ(img, (TX - 100 + i * 100, GT - 60 + 40 * u), 12 * (1 - u) + 4, AZUL)
    pildora(img, TX + 30, GT - 470, 'GUARDA LA HUMEDAD', kpop(t, chm, cmz), AZUL, BLA, 42); pildora(img, TX + 30, GT - 470, 'FRENA LA MALEZA', kpop(t, cmz), VERDE2, BLA, 42); fxr(chm, 'pop', 0.6); fxr(cmz, 'error', 0.4)
    z = sube(t, cam_ - 0.2, coc) * (1 - sube(t, l1 - 0.2, l1 + 0.3))
    S.cam = (1.1 + 0.4 * z, lerp(620, 640, z), lerp(1040, 1010, z))
    return img

def e_error(S, t):
    img = tierra(t, 'rosa', sol=(900, 320, 220))
    a = S.a; cen = S.w('enterrarlo'); cho = S.w('hondo'); ccu = S.w('cuello'); cin = S.w('injerto'); cpu = S.w('pudre'); l1 = S.l(1); cnu = S.w('nudo'); cso = S.w('sobre'); x = 180
    xm, xb = 480, 860
    hund = 80 * sube(t, cen - 0.2, cho + 0.2); podr = sube(t, cpu - 0.6, cpu + 0.3)
    for xx, dy in ((xm, hund), (xb, 0)):
        hoyo4(img, 1, 220, HD, xx); relleno4(img, 1.0, MEZ, xx, 220)
    arbol(img, t, xm, GT + hund, 0.9, hojas=1 - 0.4 * podr, seco=podr, podr=podr); arbol(img, t, xb, GT, 0.9)
    rect(img, xm - 110, GT, xm + 110, GT + hund + 2, MEZ) if hund > 2 else None
    linea(img, (xm, GT + 2), (xm, GT + hund), MAR, 26); linea(img, (xm, GT + 2), (xm, GT + hund), mezc(TRONCO, (70, 50, 60), podr), 14)
    for i in range(22): linea(img, (300 + i * 36, GT), (322 + i * 36, GT), BLA, 6)
    flecha(img, (xm + 120, GT - 60), (xm + 120, GT + 50), BLA, 14, 30, sube(t, cen - 0.2, cho))
    sello(img, xm, GT - 520, kpop(t, cho + 0.1), False, 64); sello(img, xb, GT - 520, kpop(t, cho + 0.3), True, 64); fxr(cho + 0.1, 'error', 0.6)
    if t < l1 - 0.1:
        pildora(img, xm, GT + 120, 'CUELLO TAPADO', kpop(t, ccu, cin), BLA, ROJO, 40); pildora(img, xm, GT + 120, 'INJERTO TAPADO', kpop(t, cin, cpu), BLA, ROJO, 40); pildora(img, xm, GT + 120, 'SE PUDRE', kpop(t, cpu, l1 - 0.1), BLA, ROJO, 46)
    else:
        yi = GT - 58 * 0.9; circ(img, (xb, yi), 46 + 5 * math.sin(t * 8), AMA, 8)
        pildora(img, xb - 190, yi - 70, 'INJERTO', kpop(t, cnu - 0.4), BLA, VERDE2, 46); flecha(img, (xb + 130, GT - 6), (xb + 130, yi - 30), AMA, 12, 28, sube(t, cso - 0.2, cso + 0.1)); pildora(img, xb + 30, GT + 120, 'SOBRE LA TIERRA', kpop(t, cso), BLA, VERDE2, 42)
    fxr(ccu, 'pop', 0.5); fxr(cin, 'pop', 0.5); fxr(cso, 'ding', 0.5)
    pa = jul.manos(x, dict(bi=-12, ai=-6), d=(360, 1080)); pb = jul.manos(x, dict(bi=-12, ai=-6), d=(400, 900))
    pose = pose_t(t, [(a, p_habla1(t)), (cen - 0.2, p_habla1(t)), (cen + 0.1, pa), (cpu - 0.3, pa), (cpu, dict(bd=115, ad=165 + 10 * math.sin(t * 9), bi=-115, ai=-165 - 10 * math.sin(t * 9))), (l1 - 0.2, p_habla(t)), (cnu - 0.4, pb), (cso + 0.3, pb), (cso + 0.6, p_habla(t))])
    jul.dib(img, x, pose, t, S.K, dir=1, expr='sorpresa' if cpu - 0.2 < t < l1 - 0.2 else 'feliz', mira=0.7, col=BLA)
    z = sube(t, l1 - 0.3, cnu)
    S.cam = (1.0 + 0.35 * z + 0.06 * sube(t, a, cho) * (1 - z), lerp(560, 780, z), lerp(960, 1080, z))
    return img

def e_cta(S, t):
    img = tierra(t)
    a = S.a; cve = S.w('verano'); cun = S.w('una'); cse = S.w('semana'); l1 = S.l(1); cco = S.w('cosecha'); cc = S.w('comentarios'); x = 330
    rg = sube(t, cun - 0.4, cun) - sube(t, cse + 0.2, cse + 0.6)
    plantado(img, t, taza=1, paja=1, tie=1, osc=1, frutos=sube(t, l1 + 0.4, cco + 0.4), agua=0)
    pose, bx, by, ang, BP = verter(jul, x, t, rg, (300, GT - 130), (470, 965), 70)
    if t > cse + 0.6: pose = p_fiesta(t, cc + 0.2) if t > cc + 0.2 else p_habla(t)
    if t < cun - 0.5: pose = p_habla(t)
    J = jul.dib(img, x, pose, t, S.K, dir=1 if t < l1 else 0, expr='feliz2' if t > cc else 'feliz', mira=0.5 if t < l1 else 0)
    if rg > 0.85: chorro(img, BP(60, 4), (90, 0), t, GT - 30, w=12)
    if cun - 0.5 <= t <= cse + 0.6: balde(img, bx, by, 1.0, PLOMO, lleno=0.8, ccont=AZUL, ang=ang); jul.mano(img, J, 'd'); jul.mano(img, J, 'i')
    fxr(cun, 'agua', 0.5, d=max(0.5, cse - cun))
    def sem(im, cx, cy):
        for i in range(7):
            xx = cx - 150 + i * 50; on = i in (1, 4); rrect(im, xx - 20, cy - 4, xx + 20, cy + 40, 8, AZUL if on and t > cun + 0.15 * i else PLOMO, MAR, 5)
            texto(im, 'LMXJVSD'[i], xx, cy + 18, 'round', 26, BLA if on else MAR)
        texto(im, '1 a 2 riegos por semana', cx, cy - 46, 'round', 30, GRIS)
    ficha(S, t, cve, 330, 470, 480, 200, dib=sem, icono=0.0, t1=l1 + 0.2)
    for i in range(5): fxr(l1 + 0.4 + i * (cco - l1) / 5, 'pop', 0.4, f=500 + 70 * i)
    pildora(img, TX, GT - 520, 'PRIMERA COSECHA', kpop(t, cco, cc - 0.3), MAR, AMA, 46)
    comentarios(S, t, cc, xs=(110, 520, 900, 180, 960, 480, 860))
    confeti(img, t, cc + 0.25, 70, cx=760, cy=560)
    S.cam = (1.0 + 0.05 * sube(t, a, cc), 560, 960)
    return img

ESCENAS = [
    (0, e_gancho, {}), (1, e_hoyo, {}), (2, e_mat, dict(chip=('mat', 'MATERIALES'))), (3, e_sol, dict(chip=('info', 'EL LUGAR'))),
    (4, e_paso1, dict(chip=('paso', 1))), (6, e_paso2, dict(chip=('paso', 2))), (7, e_paso3, dict(chip=('paso', 3))), (8, e_paso4, dict(chip=('paso', 4))),
    (10, e_paso5, dict(chip=('paso', 5))), (11, e_paso6, dict(chip=('paso', 6))), (12, e_paja, dict(chip=('paso', 6))),
    (14, e_error, dict(chip=('error', 'ERROR COMÚN'))), (16, e_cta, {}),
]
