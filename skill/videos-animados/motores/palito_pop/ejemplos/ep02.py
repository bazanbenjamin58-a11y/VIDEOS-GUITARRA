"""02 Nevera sin luz de dos ollas (olla dentro de olla con arena húmeda)."""
from pop import *

TITULO = 'Nevera sin luz de dos ollas'; PASOS = 6
E = 1.7; JX = 250; CXP = 700; YB = GT + 8; HW = 250; HH = 430; WALL = 24; INB = YB - WALL; RIM = YB - HH
ARENA = (246, 208, 122); ARENA_M = (186, 136, 88); HUECO = (92, 44, 60); BARRO2 = (242, 146, 100)
jul = Monito()

def olla_pts(cx, yb, hw, h):
    prof = [(0.56, 0), (0.82, 0.1), (0.97, 0.33), (1.0, 0.55), (0.93, 0.8), (0.86, 1.0)]
    L = [tuple(p) for p in suave([(cx - a * hw, yb - b * h) for a, b in prof], 6)]
    return L + [(2 * cx - p[0], p[1]) for p in L][::-1]
def tapon(img, cx, y0, y1, s, k):
    rect(img, cx - 15 * s, y0 - 2, cx + 15 * s, y1 + 2, MAR)
    if k > 0.02: rrect(img, cx - 19 * s * k, y0 - 8 * s * k, cx + 19 * s * k, y1, 5, PAJA, MAR, 5 * s)
def verduras(img, cx, fondo_y, s, verd):
    P = [('t', -52, -44, 42), ('l', 52, -52, 50), ('z', 0, -118, 40), ('t', -34, -160, 38)]
    for (kind, dx, dy, r), k in zip(P, verd):
        if k <= 0: continue
        y = fondo_y + dy * s - (1 - ease(k)) * 620 * s - 26 * s * math.sin(clamp((k - 0.8) / 0.2) * math.pi) * (k < 1)
        if kind == 't': tomate(img, cx + dx * s, y, r * s)
        elif kind == 'l': lechuga(img, cx + dx * s, y, r * s)
        else: zanahoria(img, cx + dx * s, y, r * s, 35)
def pano_(img, t, x0, x1, y, s=1.0, moj=0.0, dx=0.0, dy=0.0, ang=0.0):
    col = mezc(BLA, CELESTE, 0.25 + 0.6 * moj); cx = (x0 + x1) / 2
    def P(u, v):
        a, b = rot2(u - x0, v - y, ang); return (x0 + a + dx, y + b + dy)
    pts = [P(x0 - 44 * s, y + 66 * s + 5 * math.sin(t * 3)), P(x0 - 40 * s, y - 16 * s), P(cx, y - 26 * s), P(x1 + 40 * s, y - 16 * s), P(x1 + 44 * s, y + 66 * s + 5 * math.cos(t * 3)),
           P(x1 + 8 * s, y + 50 * s), P(x1 + 4 * s, y + 10 * s), P(cx, y + 4 * s), P(x0 - 4 * s, y + 10 * s), P(x0 - 8 * s, y + 50 * s)]
    poli(img, pts, col); polilinea(img, pts, MAR, 8 * s, True)
    for i in range(1, 6): linea(img, P(lerp(x0, x1, i / 6), y - 14 * s), P(lerp(x0, x1, i / 6), y - 2 * s), ROSA, 6 * s)
    if moj > 0.4:
        for i, xx in enumerate((x0 - 40 * s, x1 + 40 * s)):
            u = (t * 1.1 + i * 0.5) % 1; q = P(xx, y + 70 * s); circ(img, (q[0], q[1] + 150 * s * u * u), 9 * s * (1 - 0.5 * u), AZUL)

def nevera(img, t, cx=CXP, yb=YB, s=1.0, corte=True, tap=(1, 1), arena=None, moj=0.0, chica=(0, 0), verd=(), pano=None, osc=0.0, lev=66, esmalte=0.0, plato=False, verd_ext=0.0):
    hw, hh, wl = HW * s, HH * s, WALL * s; inb = yb - wl; rim = yb - hh
    R = dict(rim=rim, inb=inb, izq=cx - 0.86 * hw, der=cx + 0.86 * hw)
    ext = olla_pts(cx, yb, hw, hh); col = mezc(mezc(BARRO, (160, 70, 56), osc), TEAL, esmalte)
    if not corte and verd_ext > 0:
        for i, (kind, dx) in enumerate((('l', -60), ('t', 30), ('z', 90), ('t', -10))):
            k = clamp(verd_ext * 1.6 - i * 0.2); y = rim + 30 * s - 90 * s * rebote(k) - 8 * s * math.sin(t * 4 + i)
            if k > 0: (lechuga if kind == 'l' else tomate if kind == 't' else zanahoria)(img, cx + dx * s, y, (50 if kind == 'l' else 40) * s)
    poli(img, ext, col)
    if corte:
        inn = olla_pts(cx, inb, hw - wl, hh - wl); poli(img, inn, HUECO)
        tapon(img, cx, inb, yb, s, tap[0])
        if arena:
            ys = inb - arena * s; sa = recorta_y(inn, ys)
            if len(sa) > 2:
                poli(img, sa, ARENA)
                if moj > 0.01:
                    sm = recorta_y(sa, ys + moj * arena * s + 2, abajo=False)
                    if len(sm) > 2: poli(img, sm, ARENA_M)
                for i in range(40):
                    px = cx + (azar(i, 5) - 0.5) * 2 * (hw - wl) * 0.9; py = inb - azar(i, 6) * arena * s
                    if py > ys + 6: circ(img, (px, py - 4), 3 * s, mezc(ARENA, CAFE, 0.35))
    else:
        if esmalte > 0.3:
            for i in range(5): circ(img, (cx - hw * 0.6 + i * hw * 0.3, yb - hh * 0.5 + 10 * s * (i % 2)), 16 * s * esmalte, ROSA); circ(img, (cx - hw * 0.6 + i * hw * 0.3, yb - hh * 0.5 + 10 * s * (i % 2)), 7 * s * esmalte, AMA)
            u = (t * 0.6) % 1.6
            if u < 1: linea(img, (cx - hw * 0.8 + u * hw * 1.5, yb - hh * 0.85), (cx - hw * 0.95 + u * hw * 1.5, yb - hh * 0.2), BLA, 14 * s)
        else:
            polilinea(img, [(cx - hw * 0.93, yb - hh * 0.72), (cx, yb - hh * 0.68), (cx + hw * 0.93, yb - hh * 0.72)], mezc(col, MAR, 0.25), 8 * s)
            linea(img, (cx - hw * 0.62, yb - hh * 0.5), (cx - hw * 0.66, yb - hh * 0.25), mezc(col, BLA, 0.4), 12 * s)
    polilinea(img, ext, MAR, 9 * s, True)
    if corte and chica is not None:
        hs, hhs, ws = 150 * s, 340 * s, 20 * s; cb = inb - lev * s + chica[1]; ccx = cx + chica[0]
        e2 = olla_pts(ccx, cb, hs, hhs); poli(img, e2, BARRO2)
        poli(img, olla_pts(ccx, cb - ws, hs - ws, hhs - ws), HUECO); tapon(img, ccx, cb - ws, cb, s, tap[1])
        verduras(img, ccx, cb - ws, s, verd)
        polilinea(img, e2, MAR, 8 * s, True)
        R.update(crim=cb - hhs, cizq=ccx - 0.86 * hs, cder=ccx + 0.86 * hs, cb=cb, ccx=ccx)
        if plato: rrect(img, R['cizq'] - 16, R['crim'] - 22, R['cder'] + 16, R['crim'] - 2, 10, BLA, MAR, 7)
    if pano is not None:
        pano_(img, t, R['izq'], R['der'], rim - (1 - ease(pano.get('k', 1))) * 500 * s, s, pano.get('moj', 1), pano.get('dx', 0), pano.get('dy', 0), pano.get('ang', 0))
    return R

def calendario(im, cx, cy, n, t, t_flip=None, e=1.0):
    k = 1.0 if t_flip is None else 1 - 0.25 * math.sin(clamp((t - t_flip) / 0.25) * math.pi)
    rrect(im, cx - 70 * e, cy - 70 * e * k, cx + 70 * e, cy + 76 * e * k, 16, BLA, MAR, 8)
    rrect(im, cx - 70 * e, cy - 70 * e * k, cx + 70 * e, cy - 30 * e * k, 12, ROJO, MAR, 8)
    texto(im, 'DÍA', cx, cy - 50 * e * k, 'round', 26 * e, BLA); texto(im, str(n), cx, cy + 22 * e, 'round', 84 * e, MAR)
def termo(im, cx, cy, k, e=1.0):
    """Termómetro: k=1 caliente, 0 fresco."""
    col = mezc(AZUL, ROJO, k)
    rrect(im, cx - 16 * e, cy - 80 * e, cx + 16 * e, cy + 50 * e, 16 * e, BLA, MAR, 7); circ(im, (cx, cy + 56 * e), 30 * e, BLA); circ(im, (cx, cy + 56 * e), 30 * e, MAR, 7)
    circ(im, (cx, cy + 56 * e), 20 * e, col); rect(im, cx - 7 * e, cy + 40 * e - (30 + 80 * k) * e, cx + 7 * e, cy + 44 * e, col)
def copos(img, cx, cy, t, n=6, r=150, col=BLA):
    for i in range(n):
        a = t * 0.8 + i * 2 * math.pi / n; x = cx + math.cos(a) * r * (1 + 0.1 * math.sin(t * 3 + i)); y = cy + math.sin(a) * r * 0.75
        for b in (0, 60, 120):
            q = math.radians(b + t * 40); linea(img, (x - math.cos(q) * 16, y - math.sin(q) * 16), (x + math.cos(q) * 16, y + math.sin(q) * 16), col, 5)

def e_gancho(S, t):
    img = fondo(t, 'dia')
    cl = S.w('luz'); cv = S.w('verdura'); cd = S.w('dos'); x = 400
    for i in range(10):
        a = math.radians(i * 36 + t * 30); r0 = 330 + 14 * math.sin(t * 6 + i)
        linea(img, (150 + math.cos(a) * r0, 300 + math.sin(a) * r0), (150 + math.cos(a) * (r0 + 60), 300 + math.sin(a) * (r0 + 60)), AMA, 14)
    mal = sube(t, cd - 0.3, cd + 0.5)
    sud = 18 * math.sin(t * 7)
    pose = dict(bd=42, ad=112 + 4 * math.sin(t * 3), bi=-150, ai=-200 + sud * 0.5, cabeza=8, torso=3 + 3 * mal)
    J = jul.dib(img, x, pose, t, S.K, expr='triste', mira=0.6)
    hx, hy = J['mano_d'][0] + 6, J['mano_d'][1] - 46
    tomate(img, hx, hy, 46, mal); jul.mano(img, J, 'd')
    if mal > 0.3:
        for i in range(3):
            pts = [(hx - 40 + i * 40 + 10 * math.sin(t * 5 + i + j * 0.9), hy - 60 - j * 22) for j in range(5)]
            polilinea(img, parcial(pts, mal), (180, 220, 90), 7)
        for i in range(2): 
            a = t * (7 + i) + i * 2; circ(img, (hx + 80 * math.cos(a), hy - 30 + 50 * math.sin(a * 1.3)), 8, MAR)
    for i in range(2):
        u = (t * 0.9 + i * 0.5) % 1; circ(img, (J['cabeza'][0] - 70 + 150 * i, J['cabeza'][1] + 10 + 120 * u * u), 9 * (1 - u) + 3, CELESTE)
    S.cam = (1.3 - 0.3 * sube(t, cv - 0.2, cd), 440, 880)
    fxr(cd, 'error', 0.4); fxr(cl, 'click', 0.5)
    def foco(im, cx, cy):
        circ(im, (cx, cy - 12), 44, PLOMO); circ(im, (cx, cy - 12), 44, MAR, 8); rrect(im, cx - 20, cy + 30, cx + 20, cy + 62, 6, MAR)
        sello(im, cx + 44, cy - 44, kpop(t, cl + 0.2), False, 30)
    ficha(S, t, cl, 770, 420, 400, 190, 'SIN', 'luz', foco, t1=cd - 0.3, tam=64)
    n = 1 if t < cd else 2
    ficha(S, t, cd - 0.25, 770, 520, 420, 230, dib=lambda im, cx, cy: (calendario(im, cx - 80, cy, n, t, cd), tomate(im, cx + 90, cy + 6, 50, mal)), icono=0.0)
    return img

def e_demo(S, t):
    img = fondo(t, 'dia', forma=None)
    a = S.a; cb = S.w('barro'); ce = S.w('enfría'); cel = S.w('electricidad'); car = S.w('arena'); cag = S.w('agua'); l1 = S.l(1); cver = S.w('verdura'); cv = S.w('varios'); cm = S.w('más')
    s = 0.62; px = 720; yb = GT + 6; rim = yb - HH * s; x0 = px - 0.86 * HW * s
    x, d, km, fase = ruta(t, [(a, -140), (a + 1.1, 420)])
    lev = sube(t, l1 + 0.1, l1 + 0.5)
    copos(img, px, yb - 150, t, 6, 230 * sube(t, ce, ce + 0.4) + 1)
    nevera(img, t, px, yb, s, corte=False, osc=0.5, pano=dict(k=1, moj=1, dx=-150 * lev, dy=-90 * lev, ang=-30 * lev), verd_ext=sube(t, l1 + 0.3, l1 + 1.2))
    p_lev = jul.manos(x, dict(bi=-12, ai=-6, torso=6), d=(x0 - 30 - 150 * lev, rim - 4 - 90 * lev))
    pose = pose_t(t, [(a, p_habla(t)), (l1 - 0.2, p_habla(t)), (l1 + 0.1, p_lev)])
    if t >= l1 + 0.1: pose = p_lev
    if km > 0: pose = mezcla_pose(pose, camina(fase, d), km)
    J = jul.dib(img, x, pose, t, S.K, dir=d, expr='feliz', mira=0.6)
    destello(img, px, yb - 140, t, cb, AMA, 220, 12, 0.5, 12); fxr(cb, 'ding', 0.5); fxr(ce, 'sube', 0.4, d=0.6); fxr(l1 + 0.1, 'whoosh', 0.4)
    for i in range(4): destello(img, px - 90 + 60 * i, rim - 110 - 20 * (i % 2), t, l1 + 0.7 + i * 0.15, BLA, 44); fxr(l1 + 0.7 + i * 0.15, 'tic', 0.4)
    pildora(img, px - 120, rim - 150, 'ARENA', kpop(t, car, l1 - 0.1), ARENA, MAR, 44); pildora(img, px + 90, rim - 150, '+ AGUA', kpop(t, cag, l1 - 0.1), AZUL, BLA, 44)
    fxr(car, 'pop', 0.6); fxr(cag, 'pop', 0.6, f=640)
    kt = 1 - 0.75 * sube(t, ce, cel + 0.5)
    ficha(S, t, ce, 300, 400, 420, 250, 'ADENTRO', 'fresco', lambda im, cx, cy: termo(im, cx, cy - 10, kt), t1=l1 - 0.1, tam=58)
    def enchufe(im, cx, cy):
        rrect(im, cx - 36, cy - 30, cx + 36, cy + 30, 12, PLOMO, MAR, 8); linea(im, (cx - 16, cy - 30), (cx - 16, cy - 58), MAR, 10); linea(im, (cx + 16, cy - 30), (cx + 16, cy - 58), MAR, 10)
        polilinea(im, suave([(cx, cy + 30), (cx + 10, cy + 56), (cx - 20, cy + 70)], 5), MAR, 9); sello(im, cx + 46, cy - 40, kpop(t, cel + 0.25), False, 30)
    ficha(S, t, cel - 0.1, 310, 630, 440, 180, 'SIN', 'electricidad', enchufe, t1=l1 - 0.1, tam=40)
    n = 2 + int(4 * sube(t, cv - 0.2, cm + 0.3))
    for i in range(4): fxr(cv - 0.2 + i * (cm + 0.5 - cv) / 4, 'tic', 0.5)
    ficha(S, t, cver, 300, 500, 440, 240, dib=lambda im, cx, cy: (calendario(im, cx - 86, cy, n, t), tomate(im, cx + 86, cy + 10, 52, 0), sello(im, cx + 140, cy - 50, kpop(t, cm), True, 30)), icono=0.0)
    fxr(cm, 'exito', 0.5)
    S.cam = (1.0 + 0.1 * sube(t, cb - 0.3, ce) - 0.02 * sube(t, l1, l1 + 0.5), 620, 960)
    return img

def e_mat(S, t):
    def i_olla(sc):
        return lambda im, cx, cy: nevera(im, t, cx, cy + 62, sc, corte=False)
    def i_arena(im, cx, cy): balde(im, cx, cy - 46, 0.9, TEAL, lleno=1, ccont=ARENA)
    def i_agua(im, cx, cy):
        g = [(cx, cy - 60 + 4 * math.sin(t * 4)), (cx + 40, cy + 6), (cx + 28, cy + 44), (cx, cy + 56), (cx - 28, cy + 44), (cx - 40, cy + 6)]
        P_ = suave(g + [g[0]], 6); poli(im, P_, AZUL); polilinea(im, P_, MAR, 8, True)
    def i_pano(im, cx, cy): pano_(im, t, cx - 50, cx + 50, cy - 10, 0.8, 0)
    def i_tapon(im, cx, cy):
        rrect(im, cx - 54, cy - 26, cx - 10, cy + 34, 8, PAJA, MAR, 7); circ(im, (cx + 34, cy + 6), 30, BARRO); circ(im, (cx + 34, cy + 6), 30, MAR, 7)
    M = [(S.w('ollas'), 'SIN ESMALTE', 'Olla grande', i_olla(0.27)), (S.w('chica'), 'SIN ESMALTE', 'Olla chica', i_olla(0.19)), (S.w('arena'), 'ARENA', '1 balde', i_arena),
         (S.w('agua'), None, 'Agua', i_agua), (S.w('paño'), None, 'Paño', i_pano), (S.w('arcilla'), 'ARCILLA O', 'corcho', i_tapon)]
    return materiales(S, t, jul, M, tam=48)

def taller(t, tema='dia'):
    return fondo(t, tema, forma=None, sol=(900, 330, 250))
def jbig(img, S, t, pose, expr='feliz', mira=0.6, x=JX, **k):
    return jul.dib(img, x, pose, t, S.K, dir=1, expr=expr, mira=mira, esc=E, **k)
def mg(x=JX, base=None, **k): return jul.manos(x, base or dict(torso=3), esc=E, **k)

def e_paso1(S, t):
    img = taller(t)
    a = S.a; co = S.w('ollas'); ch = S.w('hoyo'); ct = S.w('tápalo'); car = S.w('arcilla'); cc = S.w('corcho')
    vuelo = rampa(t, ct, ct + 0.5); k1 = pop(t, ct + 0.5, 0.2) if t > ct + 0.5 else 0
    R = nevera(img, t, tap=(k1, 0), chica=None)
    p_ap = mg(d=(560, 1010), base=dict(bi=-14, ai=-8, cabeza=8)); p_ten = mg(d=(520, 760), base=dict(bi=-50, ai=40))
    pose = pose_t(t, [(a, mg(base=p_habla1(t))), (ch - 0.3, mg(base=p_habla1(t))), (ch, p_ap), (ct - 0.5, p_ap), (ct - 0.15, p_ten), (ct + 0.2, mg(d=(600, 800), base=dict(bi=-50, ai=40))), (ct + 0.8, dict(P_JARRAS))])
    J = jbig(img, S, t, pose)
    if ct - 0.5 < t < ct + 0.5:
        p0 = J['mano_d'] if t < ct else np.array([600, 800.0])
        cxk = lerp(p0[0], CXP, vuelo); cyk = lerp(p0[1], INB - 10, vuelo) - 260 * math.sin(vuelo * math.pi) * (t >= ct)
        rrect(img, cxk - 19, cyk - 24, cxk + 19, cyk + 10, 5, PAJA, MAR, 5)
    if ch - 0.1 < t < ct + 0.5:
        circ(img, (CXP, INB + 10), 44 + 8 * math.sin(t * 9), AMA, 8); pildora(img, CXP, INB - 80, 'HOYO', kpop(t, ch), MAR, AMA, 48)
    fxr(ch, 'pop', 0.6); fxr(ct, 'whoosh', 0.4); fxr(ct + 0.5, 'tum', 0.7); sello(img, CXP, INB - 120, kpop(t, ct + 0.6, car - 0.1)); fxr(ct + 0.6, 'ding', 0.5)
    k2 = pop(t, car + 0.5, 0.2) if t > car + 0.5 else 0
    def chica_(im, cx, cy):
        texto(im, 'LA CHICA TAMBIÉN', cx, cy - 150, 'round', 30, GRIS)
        s = 0.62; cb = cy + 150; e2 = olla_pts(cx, cb, 150 * s, 340 * s); poli(im, e2, BARRO2); poli(im, olla_pts(cx, cb - 20 * s, 130 * s, 320 * s), HUECO); tapon(im, cx, cb - 20 * s, cb, s * 1.4, k2); polilinea(im, e2, MAR, 7, True)
        u = rampa(t, car + 0.1, car + 0.5)
        if 0 < u < 1: circ(im, (cx, lerp(cy - 120, cb - 20, u * u)), 13, BARRO); circ(im, (cx, lerp(cy - 120, cb - 20, u * u)), 13, MAR, 4)
        sello(im, cx + 100, cy - 60, kpop(t, car + 0.6), True, 30)
    ficha(S, t, car - 0.2, 790, 500, 400, 400, dib=chica_, icono=0.0); fxr(car + 0.5, 'tum', 0.6)
    S.cam = (1.0 + 0.12 * sube(t, ch - 0.3, ct) - 0.12 * sube(t, car - 0.4, car), 640, 1000)
    return img

def e_paso2(S, t):
    img = taller(t)
    a = S.a; cp = S.w('pon'); cci = S.w('cinco'); l1 = S.l(1); cr = S.w('río'); cl = S.w('limpia'); cpi = S.w('piedras')
    kb = sube(t, cp - 0.2, cp + 0.3) - sube(t, cci + 0.3, cci + 0.7)
    ar = 45 * sube(t, cp + 0.4, cci + 0.2)
    R = nevera(img, t, arena=ar, chica=None)
    pose, bx, by, ang, BP = verter(jul, JX, t, kb, (430, 930), (560, 760), 78, 1.3, dict(torso=4, cabeza=6))
    pose = jul.manos(JX, dict(torso=4, cabeza=6), d=BP(46, 100), i=BP(-46, 100), esc=E)
    if t > cci + 0.7: pose = mezcla_pose(pose, mg(base=p_habla(t)), sube(t, cci + 0.7, cci + 1.0))
    J = jbig(img, S, t, pose)
    if kb > 0.85: chorro(img, BP(60, 4), (150, -10), t, INB - ar - 6, col=ARENA, w=24, salp=False, brillo=BLA, borde=mezc(ARENA, CAFE, 0.5))
    if t < cci + 1.0:
        balde(img, bx, by, 1.3, TEAL, lleno=1, ccont=ARENA, ang=ang); jul.mano(img, J, 'd'); jul.mano(img, J, 'i')
    else: balde(img, 470, GT - 150, 1.3, TEAL, lleno=0.6, ccont=ARENA)
    fxr(cp + 0.35, 'grava', 0.5, d=max(0.5, cci - cp)); fxr(cci, 'pop', 0.6)
    cota(img, (CXP + 60, INB), (CXP + 60, INB - 45), '5 cm', rampa(t, cci, cci + 0.5), dx=110, tam=52)
    def rio(im, cx, cy):
        monton(im, cx, cy + 40, 70, 60, ARENA); polilinea(im, [(cx - 70, cy + 40), (cx + 70, cy + 40)], MAR, 7)
        for i in range(3): polilinea(im, suave([(cx - 60 + j * 30, cy - 50 + i * 18 + 6 * math.sin(t * 4 + j + i)) for j in range(5)], 4), AZUL, 7)
        sello(im, cx + 60, cy - 30, kpop(t, cl), True, 28)
    def piedras(im, cx, cy):
        for i, (dx, dy, r) in enumerate(((-30, 20, 30), (24, 26, 24), (0, -16, 22))): circ(im, (cx + dx, cy + dy + 4 * math.sin(t * 5 + i)), r, PLOMO); circ(im, (cx + dx, cy + dy + 4 * math.sin(t * 5 + i)), r, MAR, 6)
        sello(im, cx + 60, cy - 36, kpop(t, cpi + 0.2), False, 28)
    ficha(S, t, cr - 0.1, 790, 430, 440, 200, 'ARENA DE RÍO', 'limpia', rio, tam=52)
    ficha(S, t, cpi - 0.1, 790, 660, 440, 190, 'SIN', 'piedras', piedras, tam=52, fase=2)
    S.cam = (1.0 + 0.14 * sube(t, cp, cci) - 0.14 * sube(t, l1 - 0.3, l1 + 0.2), 640, 1040)
    return img

def e_paso3(S, t):
    img = taller(t)
    a = S.a; cm = S.w('mete'); cc = S.w('centro'); cbo = S.w('bordes'); cal = S.w('altura'); l1 = S.l(1); cba = S.w('baja'); cag = S.w('agrega'); cde = S.w('debajo')
    baja = ease(rampa(t, cm, cc)); sube2 = sube(t, cba - 0.1, cba + 0.3) - sube(t, cde + 0.15, cde + 0.5)
    lev = 45 + 21 * sube(t, cag, cde + 0.1)
    dx = -90 * (1 - ease(rampa(baja, 0, 0.5))); dy = -470 * (1 - ease(rampa(baja, 0.45, 1.0))) + 8 * math.sin(t * 4) * (1 - baja) - 170 * sube2
    R = nevera(img, t, arena=lev, chica=(dx, dy), lev=lev)
    base = dict(torso=3, cabeza=-10 * (1 - baja) + 6 * baja)
    echa = sube(t, cag - 0.2, cag) - sube(t, cde + 0.1, cde + 0.3)
    pose = mg(d=(R['cizq'] + 6, R['crim'] + 46), i=(R['cizq'] + 2, R['crim'] + 6), base=base)
    if echa > 0: pose = mezcla_pose(pose, mg(d=(585, 760), i=(R['cizq'] + 2, R['crim'] + 6), base=base), echa)
    if t > cde + 0.5: pose = mezcla_pose(pose, dict(P_JARRAS), sube(t, cde + 0.5, cde + 0.8))
    J = jbig(img, S, t, pose)
    if t < cde + 0.6: jul.mano(img, J, 'd'); jul.mano(img, J, 'i')
    if echa > 0.8:
        m = J['mano_d']; rrect(img, m[0] - 30, m[1] - 34, m[0] + 30, m[1] + 30, 8, TEAL, MAR, 7)
        chorro(img, (m[0] + 30, m[1] - 10), (110, 10), t, INB - lev - 4, col=ARENA, w=16, salp=False, borde=mezc(ARENA, CAFE, 0.5))
    fxr(cc, 'tum', 0.7); fxr(cag, 'grava', 0.5, d=max(0.4, cde - cag)); fxr(cde + 0.5, 'tum', 0.6)
    kl = sube(t, cbo - 0.1, cbo + 0.4); bien = t > cde + 0.5
    if kl > 0:
        for i in range(16):
            u = (i + (t * 1.5) % 1) / 16
            if u < kl: linea(img, (lerp(R['izq'] - 90, R['der'] + 90, u), RIM), (lerp(R['izq'] - 90, R['der'] + 90, u) + 22, RIM), VERDE if bien else AMA, 9)
    if cal - 0.1 < t < cba + 0.2 and baja >= 1:
        flecha(img, (CXP, RIM - 90), (CXP, RIM + 14), ROJO, 14, 30); pildora(img, CXP + 150, RIM - 90, 'MUY BAJA', kpop(t, cal), ROJO, BLA, 44)
    fxr(cal, 'error', 0.4)
    sello(img, CXP, RIM - 110, kpop(t, cde + 0.55)); pildora(img, CXP, RIM - 220, 'MISMA ALTURA', kpop(t, cde + 0.6), MAR, AMA, 46); fxr(cde + 0.55, 'exito', 0.5)
    pildora(img, CXP, INB + 60, 'AL CENTRO', kpop(t, cc, cbo), MAR, AMA, 44)
    S.cam = (1.0 + 0.1 * sube(t, cbo - 0.3, cal), 660, 980)
    return img

def e_paso4(S, t):
    img = taller(t)
    a = S.a; cr = S.w('rellena'); ce = S.w('espacio'); ctr = S.w('tres'); l1 = S.l(1); cap = S.w('aprieta'); cpa = S.w('palito'); chu = S.w('huecos')
    kb = sube(t, cr - 0.2, cr + 0.3) - sube(t, ctr + 0.2, ctr + 0.6)
    fill = sube(t, cr + 0.4, ctr + 0.1)
    apr = t > cap - 0.2
    tam_ = (t - cap) * 2.6 if apr else 0; nt = int(tam_) if apr else 0; ft = tam_ - nt if apr else 0
    fin = t > chu + 0.5
    ar = 66 + 328 * fill - (24 * (1 - sube(t, cap, chu + 0.3)) if apr else 24 * sube(t, ctr, l1))
    R = nevera(img, t, arena=ar, plato=not fin)
    # huecos de aire
    for i in range(6):
        hx = (R['izq'] + 30 if i % 2 == 0 else R['der'] - 30); hy = INB - 110 - i * 40; k = fill * (1 - sube(t, cap + 0.2 + i * 0.25, cap + 0.4 + i * 0.25)) if apr else fill * (ar > INB - hy)
        if k > 0.1: circ(img, (hx, hy), 13 * k, HUECO)
    pose, bx, by, ang, BP = verter(jul, JX, t, kb, (430, 930), (540, 760), 80, 1.3)
    pose = jul.manos(JX, dict(torso=4, cabeza=6), d=BP(46, 100), i=BP(-46, 100), esc=E)
    gx = (R['izq'] + R['cizq']) / 2
    if apr:
        yy = RIM - 150 + 120 * (ease(rampa(ft, 0, 0.35)) - ease(rampa(ft, 0.45, 1.0))) if not fin else RIM - 220
        pose = mg(d=(gx - 6, yy), base=dict(torso=6, cabeza=8, bi=-50, ai=40)) if not fin else mg(base=p_habla(t))
        for i in range(8): fxr(cap + (i + 0.35) / 2.6, 'tum', 0.5)
    J = jbig(img, S, t, pose)
    if apr and not fin:
        m = J['mano_d']; palo(img, (m[0], m[1] - 70), (m[0] + 4, m[1] + 250), 16); jul.mano(img, J, 'd')
    elif not apr:
        if kb > 0.85: chorro(img, BP(60, 4), (40 + 60 * abs(math.sin(t * 2.2)), 10), t, INB - ar, col=ARENA, w=24, salp=False, borde=mezc(ARENA, CAFE, 0.5))
        balde(img, bx, by, 1.3, TEAL, lleno=1 - 0.7 * fill, ccont=ARENA, ang=ang); jul.mano(img, J, 'd'); jul.mano(img, J, 'i')
    if apr: balde(img, 440, GT - 150, 1.3, TEAL, lleno=0.3, ccont=ARENA)
    fxr(cr + 0.35, 'grava', 0.5, d=max(0.6, ctr - cr)); fxr(ctr, 'pop', 0.6)
    cota(img, (R['izq'] + 10, RIM - 44), (R['cizq'] - 2, RIM - 44), '3 dedos ≈ 5 cm', rampa(t, ctr, ctr + 0.5) * (1 - sube(t, chu - 0.3, chu)), dx=40, dy=-70, tam=44)
    cota(img, (R['cder'] + 2, RIM - 44), (R['der'] - 10, RIM - 44), '', rampa(t, ctr, ctr + 0.5) * (1 - sube(t, chu - 0.3, chu)) * 0.44)
    sello(img, CXP, RIM - 130, kpop(t, chu + 0.5)); pildora(img, CXP, RIM - 240, 'SIN HUECOS', kpop(t, chu + 0.3), MAR, AMA, 46); fxr(chu + 0.5, 'exito', 0.5)
    S.cam = (1.0 + 0.14 * sube(t, ce - 0.3, ctr) - 0.04 * sube(t, l1, cap), 640, 960)
    return img

def jarra(img, x, y, ang, lleno=1.0, e=1.3):
    def P(u, v):
        a_, b_ = rot2(u * e, v * e, ang); return (x + a_, y + b_)
    c = [P(-40, 0), P(40, 0), P(34, 100), P(-34, 100)]; poli(img, c, CELESTE); 
    if lleno > 0: poli(img, [P(-38, 30), P(38, 30), P(34, 100), P(-34, 100)], AZUL)
    polilinea(img, c, MAR, 8, True); polilinea(img, [P(-40, 20), P(-70, 30), P(-66, 70), P(-37, 76)], MAR, 9)
    return P(40, 0), P
def e_paso5(S, t):
    img = taller(t)
    a = S.a; cm = S.w('moja'); cd = S.w('despacio'); cre = S.w('reciba'); cv = S.w('verás'); co = S.w('oscurece')
    kb = sube(t, cm - 0.2, cm + 0.25) - sube(t, cre + 0.5, cre + 0.9)
    moj = sube(t, cm + 0.4, cre + 0.4); osc = sube(t, cv - 0.2, co + 0.5)
    R = nevera(img, t, arena=394, moj=moj, osc=osc)
    gx = (R['izq'] + R['cizq']) / 2
    ang = 70 * ease(rampa(kb, 0.4, 1)) + 6 * math.sin(t * 5) * kb; jx = lerp(430, gx - 60, kb); jy = lerp(900, RIM - 150, kb)
    lip, JP = jarra(img, jx, jy, ang) if False else (None, None)
    def JPf(u, v):
        a_, b_ = rot2(u * 1.3, v * 1.3, ang); return (jx + a_, jy + b_)
    pose = mg(d=JPf(-60, 50), base=dict(torso=4, cabeza=8, bi=-50, ai=40), codo_d=-1)
    if t > cre + 0.9: pose = mezcla_pose(pose, mg(d=(R['izq'] - 150, RIM + 200), base=dict(bi=-14, ai=-8)), sube(t, cv - 0.2, cv + 0.1))
    J = jbig(img, S, t, pose)
    if t < cv - 0.1:
        lip, _ = jarra(img, jx, jy, ang, 1 - 0.8 * moj); jul.mano(img, J, 'd')
        if kb > 0.9 and moj < 1: chorro(img, lip, (60, 10), t, RIM + 14, w=12)
    if moj >= 0.98 and t < cv + 0.2:
        for gx0, gx1 in ((R['izq'] + 8, R['cizq'] - 6), (R['cder'] + 6, R['der'] - 8)): rrect(img, gx0, RIM + 4, gx1, RIM + 18 + 3 * math.sin(t * 6), 6, AZUL)
    pildora(img, CXP, RIM - 110, 'YA NO RECIBE MÁS', kpop(t, cre, cv), MAR, AMA, 44)
    pildora(img, 850, RIM - 200, 'DESPACIO', kpop(t, cd, cre - 0.3), MAR, AMA, 44)
    if osc > 0.05:
        for sx in (-1, 1):
            for i in range(4):
                u = (t * 0.8 + i / 4) % 1; yy = RIM + 90 + i * 80; xx = CXP + sx * (HW * (0.97 - 0.1 * (i == 0)) + 6 + 10 * u)
                circ(img, (xx, yy + 30 * u), 8 * osc * (1 - u) + 2, AZUL)
        flecha(img, (860, RIM - 60), (R['der'] + 10, RIM + 90), AMA, 12, 28, sube(t, co - 0.2, co + 0.1)); pildora(img, 840, RIM - 100, 'SE OSCURECE', kpop(t, co), MAR, AMA, 44)
    fxr(cm + 0.3, 'agua', 0.5, d=max(0.6, cre + 0.4 - cm - 0.3)); fxr(cre, 'pop', 0.6); fxr(co, 'pop', 0.6)
    S.cam = (1.0 + 0.12 * sube(t, cm, cre) - 0.12 * sube(t, cv - 0.3, cv + 0.2), 660, 980)
    return img

def e_paso6(S, t):
    img = taller(t)
    a = S.a; cg = S.w('guarda'); cv = S.w('verdura'); ct = S.w('tápala'); chu = S.w('húmedo'); l_ = S.w('paño', 2); cca = S.w('cada')
    verd = [rampa(t, cg + i * 0.33, cg + i * 0.33 + 0.5) for i in range(4)]
    kp = rampa(t, ct, ct + 0.45) if t > ct else None
    moj = sube(t, chu - 0.2, chu + 0.3)
    R = nevera(img, t, arena=394, moj=1, osc=1, verd=verd, pano=dict(k=kp, moj=moj) if kp is not None else None)
    i_act = int(clamp((t - cg) / 0.33, 0, 3.99)); f = clamp((t - cg) / 0.33 - i_act) if t > cg else 0
    lanza = mg(d=(560 + 60 * math.sin(f * math.pi), 700 - 90 * math.sin(f * math.pi)), base=dict(bi=-50, ai=40, cabeza=4))
    p_pano = mg(d=(R['izq'] - 30, RIM - 30 - (1 - ease(kp or 0)) * 300), i=(R['izq'] - 50, RIM + 10 - (1 - ease(kp or 0)) * 300), base=dict(torso=4))
    kj = sube(t, l_ - 0.2, l_ + 0.2) - sube(t, cca + 0.5, cca + 0.8)
    ang = 70 * ease(rampa(kj, 0.4, 1)); jx = lerp(430, CXP - 200, kj); jy = lerp(900, RIM - 170, kj)
    def JPf(u, v):
        a_, b_ = rot2(u * 1.3, v * 1.3, ang); return (jx + a_, jy + b_)
    pose = pose_t(t, [(a, mg(base=p_habla1(t))), (cg - 0.2, mg(base=p_habla1(t))), (cg, lanza), (ct - 0.25, lanza), (ct, p_pano), (ct + 0.5, p_pano), (ct + 0.8, mg(base=p_habla(t))), (l_ - 0.3, mg(base=p_habla(t))), (l_ - 0.05, mg(d=JPf(-60, 50), base=dict(bi=-50, ai=40), codo_d=-1))])
    if cg <= t < ct - 0.25: pose = lanza
    if t >= l_ - 0.05: pose = mezcla_pose(mg(d=JPf(-60, 50), base=dict(bi=-50, ai=40), codo_d=-1), dict(P_JARRAS), sube(t, cca + 0.8, cca + 1.1))
    J = jbig(img, S, t, pose)
    for i in range(4): fxr(cg + i * 0.33, 'whoosh', 0.3); fxr(cg + i * 0.33 + 0.45, 'pop', 0.5, f=400 + 60 * i)
    if l_ - 0.3 < t < cca + 0.9:
        lip, _ = jarra(img, jx, jy, ang); jul.mano(img, J, 'd')
        if kj > 0.9: chorro(img, lip, (70, 10), t, RIM - 20, w=11)
    fxr(ct + 0.45, 'tum', 0.5); fxr(l_ + 0.2, 'agua', 0.5, d=max(0.5, cca + 0.5 - l_))
    pildora(img, CXP, RIM - 150, 'PAÑO HÚMEDO', kpop(t, chu, l_ - 0.2), MAR, AMA, 46); fxr(chu, 'pop', 0.6)
    ficha(S, t, cca - 0.1, 800, 430, 400, 220, dib=lambda im, cx, cy: (calendario(im, cx - 70, cy, 1 + int((t - cca) * 3) % 7, t), jarra(im, cx + 80, cy - 50, 20, 1, 0.8)), icono=0.0)
    S.cam = (1.0 + 0.08 * sube(t, cg, ct), 660, 960)
    return img

def e_porque(S, t):
    img = fondo(t, 'azul', forma=None, sol=(900, 330, 250))
    a = S.a; cat = S.w('atraviesa'); cev = S.w('evapora'); cca = S.w('calor')
    R = nevera(img, t, arena=394, moj=1, osc=1, verd=(1, 1, 1, 1), pano=dict(k=1, moj=1))
    ka = sube(t, cat - 0.2, cat + 0.3); ke = sube(t, cev - 0.2, cev + 0.3); kc = sube(t, cca - 0.4, cca)
    for sx in (-1, 1):
        for i in range(5):
            yy = RIM + 70 + i * 66; x_in = CXP + sx * 170; x_out = CXP + sx * (HW * 0.97 + 12)
            if ka > 0:
                for j in range(2):
                    u = (t * 0.9 + i * 0.23 + j * 0.5) % 1; circ(img, (lerp(x_in, x_out, u), yy), 10 * ka, AZUL); circ(img, (lerp(x_in, x_out, u), yy), 10 * ka, BLA, 3)
            if ke > 0:
                u = (t * 0.7 + i * 0.31) % 1; bx = x_out + sx * (20 + 110 * u); by = yy - 140 * u
                pts = [(bx + 12 * math.sin(k_ * 1.6 + t * 6), by - k_ * 16) for k_ in range(5)]
                capa(img, ke * (1 - u), lambda im: polilinea(im, pts, BLA, 8))
            if kc > 0 and i % 2 == 0:
                u = (t * 0.6 + i * 0.2) % 1; hx = lerp(CXP + sx * 40, x_out + sx * 120, u); hy = yy + 20 - 80 * u * u
                capa(img, kc * (1 - 0.6 * u), lambda im: (circ(im, (hx, hy), 15, ROJO), circ(im, (hx, hy), 15, AMA, 5)))
    p1 = mg(d=(R['izq'] - 40, RIM + 220), base=dict(bi=-14, ai=-8, cabeza=6)); p2 = mg(d=(R['izq'] - 90, RIM - 40), base=dict(bi=-14, ai=-8, cabeza=-6))
    pose = pose_t(t, [(a, mg(base=p_habla(t))), (cat - 0.3, mg(base=p_habla(t))), (cat, p1), (cev - 0.3, p1), (cev, p2), (cca - 0.4, p2), (cca - 0.1, mg(base=p_habla(t)))])
    jbig(img, S, t, pose, expr='feliz')
    pildora(img, R['der'] + 20, RIM + 330, 'AGUA', kpop(t, cat, cca - 0.3), AZUL, BLA, 44); pildora(img, R['der'] + 30, RIM - 150, 'VAPOR', kpop(t, cev), BLA, MAR, 44)
    fxr(cat, 'pop', 0.6); fxr(cev, 'soplo', 0.5, d=0.8); fxr(cca, 'baja', 0.5, d=0.8)
    kt = 1 - 0.75 * sube(t, cca - 0.2, cca + 1.2)
    ficha(S, t, cca - 0.4, 800, 400, 420, 250, 'ADENTRO', 'más fresco', lambda im, cx, cy: termo(im, cx, cy - 10, kt), tam=44)
    ficha(S, t, a + 0.5, 800, 400, 300, 200, valor='¿?', t1=cat - 0.2, tam=120, col_valor=VIO)
    S.cam = (1.0 + 0.1 * sube(t, cat - 0.3, cev), 680, 980)
    return img

def ramada(img, t, x0=560, x1=1010, y=690):
    for xx in (x0 + 30, x1 - 30): palo(img, (xx, GT + 4), (xx, y), 26)
    rrect(img, x0 - 30, y - 40, x1 + 40, y + 6, 14, NAR, MAR, 8)
    for i in range(9):
        xx = x0 - 20 + i * (x1 - x0 + 50) / 8; elipse(img, (xx, y - 50 + 6 * math.sin(t * 3 + i)), (48, 24), VERDE2 if i % 2 else VERDE, ang=(-20 if i % 2 else 20) + 6 * math.sin(t * 2.5 + i))
def viento(img, t, x0, x1, y0, y1, k=1.0, n=5):
    for i in range(n):
        u = (t * 0.7 + i / n) % 1; y = lerp(y0, y1, azar(i, 3)); x = lerp(x0 - 200, x1, u)
        pts = [(x + j * 34, y + 14 * math.sin(j * 0.9 + t * 5 + i)) for j in range(7)]
        capa(img, k * math.sin(u * math.pi), lambda im: polilinea(im, pts, BLA, 8))

def e_donde(S, t):
    img = fondo(t, 'dia', forma=None)
    a = S.a; cso = S.w('sombra'); cvi = S.w('viento'); cle = S.w('levantada'); cpi = S.w('piedras'); l1 = S.l(1); cdv = S.w('dos'); cma = S.w('mañana'); cta = S.w('tarde')
    s = 0.55; px = lerp(300, 790, ease(rampa(t, a + 0.3, cso))); sube_ = sube(t, cle - 0.1, cle + 0.2); pied = sube(t, cle + 0.15, cpi)
    yb = GT + 6 - 34 * pied - 70 * (sube_ - sube(t, cpi - 0.1, cpi + 0.1))
    ramada(img, t)
    ksh = sube(t, cso - 0.3, cso + 0.2)
    capa(img, 0.28, lambda im: poli(im, [(560, 700), (1050, 700), (1080, GT), (530, GT)], MAR))
    for i, dx in enumerate((-80, 0, 80)):
        xx = lerp(1200, 790 + dx, clamp(pied * 1.3 - i * 0.1)); circ(img, (xx, GT - 12), 30, PLOMO); circ(img, (xx, GT - 12), 30, MAR, 7)
    if px < 520:
        for i in range(3): polilinea(img, [(px - 60 + i * 60 + 8 * math.sin(t * 6 + j + i), yb - 250 - j * 20) for j in range(5)], ROJO, 7)
    R = nevera(img, t, px, yb, s, corte=False, osc=0.6, pano=dict(k=1, moj=1))
    viento(img, t, 300, 1100, 780, 1150, sube(t, cvi - 0.2, cvi + 0.2))
    xs = [(a + 0.3, 110), (cso, 600), (cle - 0.3, 600), (cle, 490)]
    x, d, km, fase = ruta(t, xs)
    riega = (sube(t, cma - 0.3, cma) - sube(t, cma + 0.5, cma + 0.7)) + (sube(t, cta - 0.3, cta) - sube(t, cta + 0.6, cta + 0.8))
    ang = 60 * riega; jx, jy = px - 100, R['rim'] - 120
    def JPf(u, v):
        a_, b_ = rot2(u * 0.9, v * 0.9, ang); return (jx + a_, jy + b_)
    empuja = jul.manos(x, dict(torso=14), d=(px - 140, yb - 150), i=(px - 140, yb - 90))
    if t < cso + 0.1: base = empuja
    elif t < cle - 0.3: base = mezcla_pose(empuja, jul.manos(x, dict(bi=-12, ai=-6), d=(px - 40, 760)), sube(t, cso + 0.1, cso + 0.4))
    elif t < l1 - 0.1: base = mezcla_pose(jul.manos(x, dict(bi=-12, ai=-6), d=(px - 40, 760)), jul.manos(x, dict(torso=20, bi=-12, ai=-6), d=(px - 110, GT - 60)), sube(t, cle - 0.3, cle))
    else: base = mezcla_pose(p_habla(t), jul.manos(x, dict(bi=-40, ai=20), d=JPf(-54, 45)), sube(t, cdv - 0.2, cdv + 0.1))
    pose = base
    if km > 0: pose = mezcla_pose(base, con_brazos(camina(fase, d), base), km)
    J = jul.dib(img, x, pose, t, S.K, dir=1, expr='feliz', mira=0.6)
    if t > cdv - 0.1:
        lip, _ = jarra(img, jx, jy, ang, 1, 0.9); jul.mano(img, J, 'd')
        if riega > 0.85: chorro(img, lip, (60, 0), t, R['rim'] - 10, w=9)
    fxr(cso, 'ding', 0.5); fxr(cvi, 'soplo', 0.6, d=1.0); fxr(cpi, 'tum', 0.7); fxr(cma, 'agua', 0.5, d=0.5); fxr(cta, 'agua', 0.5, d=0.6)
    pildora(img, 790, 600, 'SOMBRA', kpop(t, cso, cvi - 0.1), MAR, AMA, 46); pildora(img, 790, 600, 'CON VIENTO', kpop(t, cvi, cle - 0.1), MAR, AMA, 46); pildora(img, 790, 600, 'SOBRE PIEDRAS', kpop(t, cpi, l1), MAR, AMA, 46)
    def i_man(im, cx, cy):
        circ(im, (cx, cy + 20), 46, AMA); rect(im, cx - 70, cy + 20, cx + 70, cy + 80, BLA); linea(im, (cx - 70, cy + 20), (cx + 70, cy + 20), MAR, 8)
        for g in range(-150, -29, 30): linea(im, (cx + math.cos(math.radians(g)) * 58, cy + 20 + math.sin(math.radians(g)) * 58), (cx + math.cos(math.radians(g)) * (74 + 5 * math.sin(t * 6)), cy + 20 + math.sin(math.radians(g)) * (74 + 5 * math.sin(t * 6))), AMA, 8)
    def i_tar(im, cx, cy):
        circ(im, (cx, cy + 20), 46, NAR); rect(im, cx - 70, cy + 20, cx + 70, cy + 80, BLA); linea(im, (cx - 70, cy + 20), (cx + 70, cy + 20), MAR, 8)
        for i in range(3): linea(im, (cx - 50 + i * 16, cy + 40 + i * 14), (cx + 50 - i * 16, cy + 40 + i * 14), NAR, 7)
    ficha(S, t, cma - 0.1, 270, 430, 400, 190, 'RIEGO 1', 'mañana', i_man, tam=48)
    ficha(S, t, cta - 0.1, 270, 650, 400, 190, 'RIEGO 2', 'tarde', i_tar, tam=48, fase=2)
    S.cam = (1.0 + 0.1 * sube(t, cso, cvi) - 0.1 * sube(t, l1 - 0.3, l1 + 0.2), 700, 960)
    return img

def e_error(S, t):
    img = fondo(t, 'rosa', forma=None, sol=(930, 320, 220))
    a = S.a; ces = S.w('esmaltadas'); cpi = S.w('pintadas'); cre = S.w('respira'); l1 = S.l(1); cgo = S.w('gota'); cch = S.w('chupa'); csi = S.w('sirve')
    s = 0.5; x1, x2 = 540, 880; yb = GT + 6; rim = yb - HH * s; x = 220
    kes = sube(t, ces - 0.2, ces + 0.2)
    nevera(img, t, x1, yb, s, corte=False, esmalte=kes); R2 = nevera(img, t, x2, yb, s, corte=False, osc=0.3 * sube(t, cch, cch + 0.6))
    if t > cre - 0.2 and t < l1:
        for i in range(3):
            u = (t * 1.2 + i / 3) % 1; xx = x1 + (i - 1) * 50; capa(img, 1 - u, lambda im: flecha(im, (xx, yb - 120), (xx + 60 * math.sin(u * math.pi), yb - 120 - 40 * math.sin(u * math.pi)), BLA, 7, 16))
            pts = [(x2 - 60 + i * 60 + 10 * math.sin(k_ * 1.5 + t * 6), rim - 30 - k_ * 18 - 60 * u) for k_ in range(5)]
            capa(img, 1 - u, lambda im: polilinea(im, pts, BLA, 8))
    sello(img, x1, rim - 90, kpop(t, cre), False, 70); fxr(cre, 'error', 0.6)
    # prueba de la gota
    for i, (xx, c0) in enumerate(((x1, cgo), (x2, cgo + 0.25))):
        u = rampa(t, c0, c0 + 0.4); gx = xx - 60; gy0 = rim + 70
        if 0 < u < 1: circ(img, (gx, lerp(rim - 260, gy0, u * u)), 15, CELESTE); circ(img, (gx, lerp(rim - 260, gy0, u * u)), 15, AZUL, 5)
        elif u >= 1:
            v = t - c0 - 0.4
            if i == 0:
                yy = gy0 + min(200 * v * v + 30 * v, yb - gy0); circ(img, (gx - 26 - 20 * min(v, 1), yy), 14, CELESTE); circ(img, (gx - 26 - 20 * min(v, 1), yy), 14, AZUL, 5)
            else:
                k = clamp(v / 0.9); circ(img, (gx, gy0), 14 + 40 * k, mezc(BARRO, (150, 66, 52), 1 - 0.5 * k)); 
                if k < 0.7: circ(img, (gx, gy0), 14 * (1 - k / 0.7), CELESTE)
        fxr(c0 + 0.4, 'gota', 0.7)
    sello(img, x2, rim - 90, kpop(t, cch + 0.3), True, 70); fxr(cch + 0.3, 'exito', 0.5); pildora(img, x2, rim - 200, 'SIRVE', kpop(t, csi), BLA, VERDE2, 50)
    pildora(img, x1, rim - 200, 'ESMALTADA', kpop(t, ces, cpi), BLA, ROJO, 44); pildora(img, x1, rim - 200, 'PINTADA', kpop(t, cpi, l1), BLA, ROJO, 44); pildora(img, x2, rim - 200, 'BARRO SOLO', kpop(t, cre, cgo), BLA, VERDE2, 44)
    fxr(ces, 'pop', 0.6); fxr(cpi, 'pop', 0.6)
    pa = jul.manos(x, dict(bi=-12, ai=-6), d=(420, 900)); pg = jul.manos(x, dict(bi=-12, ai=-6), d=(430, 760))
    pose = pose_t(t, [(a, p_habla1(t)), (ces - 0.2, p_habla1(t)), (ces + 0.1, pa), (cre - 0.2, pa), (cre + 0.1, dict(bd=60, ad=140 + 20 * math.sin(t * 12), bi=-60, ai=-140 - 20 * math.sin(t * 12))), (l1 - 0.1, p_habla(t)), (cgo - 0.2, p_habla(t)), (cgo, pg), (cch, pg), (cch + 0.4, p_fiesta(t, cch + 0.4))])
    jul.dib(img, x, pose, t, S.K, dir=1, expr='feliz', mira=0.7, col=BLA)
    S.cam = (1.0 + golpe_zoom(t, [cre, cch + 0.3], 0.05, 0.3) + 0.06 * sube(t, cgo - 0.3, cgo + 0.3), 640, 960)
    return img

def e_ojo(S, t):
    img = fondo(t, 'azul', forma=None, sol=None)
    a = S.a; chu = S.w('húmedo'); cpo = S.w('poco'); cfr = S.w('frutas'); cca = S.w('carne'); cle = S.w('leche'); x = 300
    s = 0.55; px = 780; yb = GT + 6
    nx = lerp(1300, 760, sube(t, a + 0.2, chu)) + 20 * math.sin(t * 1.2)
    nube(img, nx, 520, 1.5, relleno=PLOMO, borde=MAR, w=10)
    hits = lluvia(img, t, nx - 180, nx + 180, 600, yb - HH * s - 20, CELESTE, n=12, vel=700, w=7)
    salpica(img, hits, CELESTE)
    R = nevera(img, t, px, yb, s, corte=False, osc=0.6, pano=dict(k=1, moj=1))
    no = 20 * math.sin(t * 10) * (sube(t, cca - 0.3, cca) - sube(t, cle + 0.5, cle + 0.8))
    p_no = dict(bd=30, ad=160 + no, bi=-12, ai=-6, cabeza=-no * 0.3)
    pose = pose_t(t, [(a, p_habla1(t)), (chu - 0.2, p_habla1(t)), (chu + 0.1, dict(bd=60, ad=140, bi=-60, ai=-140, cabeza=8)), (cfr - 0.3, dict(bd=60, ad=140, bi=-60, ai=-140, cabeza=8)), (cfr, p_habla(t)), (cca - 0.3, p_habla(t)), (cca, p_no), (cle + 0.5, p_no), (cle + 0.8, p_habla(t))])
    if cca <= t <= cle + 0.5: pose = p_no
    jul.dib(img, x, pose, t, S.K, expr='duda' if chu < t < cfr - 0.3 else 'feliz', mira=0.3)
    fxr(chu, 'trueno', 0.3); fxr(cpo, 'baja', 0.5)
    kt = 1 - 0.18 * sube(t, cpo - 0.3, cpo + 0.5)
    ficha(S, t, chu, 290, 440, 440, 250, 'CLIMA HÚMEDO', 'enfría poco', lambda im, cx, cy: termo(im, cx, cy - 10, kt), t1=cfr - 0.2, tam=40)
    def si(im, cx, cy): tomate(im, cx - 36, cy + 10 - 8 * abs(math.sin(t * 5)), 38); zanahoria(im, cx + 30, cy + 6, 30, 25); sello(im, cx + 64, cy - 40, kpop(t, cfr + 0.3), True, 28)
    def no_(im, cx, cy):
        elipse(im, (cx - 36, cy + 4), (38, 28), ROJO, ang=-20); elipse(im, (cx - 36, cy + 4), (38, 28), MAR, 7, ang=-20); linea(im, (cx - 10, cy + 20), (cx + 6, cy + 40), BLA, 12)
        rrect(im, cx + 26, cy - 30, cx + 66, cy + 44, 8, BLA, MAR, 7); rrect(im, cx + 36, cy - 52, cx + 56, cy - 30, 4, CELESTE, MAR, 6)
        sello(im, cx + 80, cy - 46, kpop(t, cca + 0.3), False, 28)
    ficha(S, t, cfr - 0.1, 310, 400, 540, 190, 'SÍ', 'frutas y verduras', si, tam=32, icono=0.33)
    ficha(S, t, cca - 0.1, 310, 610, 540, 190, 'NO', 'carne ni leche', no_, tam=36, fase=2, sfx='error', icono=0.33)
    S.cam = (1.0 + 0.05 * sube(t, a, chu), 560, 960)
    return img

def e_cta(S, t):
    img = fondo(t, 'dia', forma=None)
    a = S.a; cc = S.w('comentarios'); cp = S.w('probarías'); x = 380
    nevera(img, t, 760, GT + 6, 0.62, corte=False, osc=0.5, verd_ext=sube(t, a + 0.2, a + 1.0))
    pose = pose_t(t, [(a, p_habla(t)), (cp - 0.1, p_habla(t)), (cp + 0.15, jul.manos(x, dict(bi=-12, ai=-6), d=(620, 900))), (cc - 0.3, jul.manos(x, dict(bi=-12, ai=-6), d=(620, 900))), (cc - 0.1, p_habla(t)), (cc + 0.2, p_fiesta(t, cc + 0.2))])
    if t > cc + 0.2: pose = p_fiesta(t, cc + 0.2)
    jul.dib(img, x, pose, t, S.K, expr='feliz2' if t > cc else 'feliz', mira=0.0)
    comentarios(S, t, cc, xs=(110, 640, 900, 170, 700, 960, 600))
    confeti(img, t, cc + 0.25, 70, cx=760, cy=700)
    S.cam = (1.0 + 0.05 * sube(t, a, cc), 540, 960)
    return img

ESCENAS = [
    (0, e_gancho, {}), (1, e_demo, {}), (3, e_mat, dict(chip=('mat', 'MATERIALES'))),
    (5, e_paso1, dict(chip=('paso', 1))), (6, e_paso2, dict(chip=('paso', 2))), (8, e_paso3, dict(chip=('paso', 3))),
    (10, e_paso4, dict(chip=('paso', 4))), (12, e_paso5, dict(chip=('paso', 5))), (13, e_paso6, dict(chip=('paso', 6))),
    (14, e_porque, dict(chip=('info', '¿POR QUÉ ENFRÍA?'))), (15, e_donde, dict(chip=('info', '¿DÓNDE VA?'))),
    (17, e_error, dict(chip=('error', 'ERROR COMÚN'))), (19, e_ojo, dict(chip=('error', 'OJO'))), (20, e_cta, {}),
]
