# 20 Mundo de cubos: ¿por dónde empezar en tu terreno? Por el cerco (límites, animales, vecinos)
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
import numpy as np
from comun import *
import pixtex as px
from personajes import Bloque, pix_cara, uv_frente

WD, STILLS, SAMPLES, VZ = args()
NF = VZ["frames"]
sc = reset(NF, SAMPLES, look="AgX - Punchy", exposure=0.3)
cielo(top="#2F7BE0", mid="#79BDF5", bottom="#D9F0FF", strength=1.05, luz=("#D0E4FF", 0.65))
sl = sol(energy=4.2, rot=(45, 0, -30), col="#FFF4E0", angle=2)
random.seed(20)
WT = {}
for (w, o, d) in VZ["words"]:
    WT.setdefault(w.strip("¿?¡!,.").lower(), o)
T_CERCO = WT["cerco"] - 0.25
T_MARCA = WT["marca"] - 0.2
T_FRENA = WT["frena"] - 0.2
T_EVITA = WT["evita"] - 0.3

MT = {}
MT["pasto"] = (px.mat("pasto_top", px.pasto_top("#62B83E")), px.mat("pasto_lado", px.pasto_lado("#62B83E")), px.mat("tierra", px.tierra()))
t_ = px.mat("tierra2", px.tierra())
MT["tierra"] = (t_, t_, t_)
ar = px.mat("arada", px.ruido("#6E4A2E", 0.1, motas=(("#5A3A22", 0.3),)))
MT["arada"] = (ar, t_, t_)
s_ = px.mat("piedra", px.piedra())
MT["piedra"] = (s_, s_, s_)
MT["tronco"] = (px.mat("tronco_top", px.tronco_top()), px.mat("tronco_lado", px.tronco_lado()), px.mat("tronco_top2", px.tronco_top()))
h = px.mat("hojas", px.hojas("#3F9A30"))
MT["hojas"] = (h, h, h)
ag = px.mat("agua", px.agua(), rough=0.1)
MT["agua"] = (ag, ag, ag)
TB = px.mat("tablas", px.tablas("#B9874E"))

# ---------- terreno ----------
celdas = {}
N = 26
PX0, PX1, PY0, PY1 = -5, 5, -5, 5        # parcela (cerco en el borde)


def altura(i, j):
    if -9 <= i <= 9 and -9 <= j <= 9:
        return 0
    v = 1.1 * math.sin(i * 0.3) + 0.9 * math.cos(j * 0.27 + 1) + 0.7 * math.sin((i - j) * 0.17)
    return max(0, int(round(v + 0.8)))


for i in range(-N, N):
    for j in range(-N, N + 10):
        hh = altura(i, j)
        top = "pasto"
        if PX0 < i < PX1 - 1 and PY0 < j < PY1 - 1 and hh == 0:
            top = "arada"
        if (i - 13) ** 2 + (j + 7) ** 2 < 10 and hh == 0:
            celdas[(i, j, -1)] = "agua"
            celdas[(i, j, -2)] = "tierra"
            continue
        celdas[(i, j, hh - 1)] = top
        for k in range(hh - 2, -3, -1):
            celdas[(i, j, k)] = "tierra" if k > hh - 4 else "piedra"


def arbol(i, j, alto=4):
    hh = altura(i, j)
    for k in range(alto):
        celdas[(i, j, hh + k)] = "tronco"
    for di in range(-2, 3):
        for dj in range(-2, 3):
            for dk in range(alto - 2, alto + 1):
                if abs(di) == 2 and abs(dj) == 2:
                    continue
                if dk == alto and (abs(di) > 1 or abs(dj) > 1):
                    continue
                c = (i + di, j + dj, hh + dk)
                if c not in celdas:
                    celdas[c] = "hojas"


for (i, j, a) in ((-12, 6, 5), (11, 9, 4), (-15, -6, 5), (14, 2, 4), (-8, 16, 5), (6, 18, 5), (18, 15, 4), (-20, 12, 4),
                  (-3, -14, 4), (9, -15, 5), (-22, -2, 5), (22, -10, 4)):
    arbol(i, j, a)
voxeles("mundo", celdas, MT, s=1.0)
# cultivos (zanahorias) dentro de la parcela
m_hoja = M("#4FBF3A", rough=0.6)
m_zan = M("#F28A1E", rough=0.5)
for i in range(PX0 + 2, PX1 - 2):
    for j in range(PY0 + 2, PY1 - 2, 2):
        c = (i + 0.5, j + 0.5)
        box((0.14, 0.14, 0.14), (c[0], c[1], 0.07), m_zan, bevel=0)
        for (dx, dy) in ((0.1, 0), (-0.1, 0), (0, 0.1)):
            box((0.08, 0.08, 0.3), (c[0] + dx, c[1] + dy, 0.25), m_hoja, bevel=0)

# ---------- cerco (postes y travesaños que aparecen en orden) ----------
perim = []
for i in range(PX0, PX1 + 1):
    perim.append((i, PY0))
for j in range(PY0 + 1, PY1 + 1):
    perim.append((PX1, j))
for i in range(PX1 - 1, PX0 - 1, -1):
    perim.append((i, PY1))
for j in range(PY1 - 1, PY0, -1):
    perim.append((PX0, j))
piezas = []
for k, (i, j) in enumerate(perim):
    g = vacio(f"poste{k}", (i, j, 0))
    box((0.3, 0.3, 1.4), (0, 0, 0.7), TB, g, bevel=0)
    if k > 0:
        pi, pj = perim[k - 1]
        dx, dy = pi - i, pj - j
        for z in (0.55, 1.05):
            box((abs(dx) + 0.12 if dx else 0.12, abs(dy) + 0.12 if dy else 0.12, 0.14),
                (dx / 2, dy / 2, z), TB, g, bevel=0)
    g.scale = (0.001,) * 3
    piezas.append(g)
# cierre del último tramo
g = vacio("cierre", (PX0, PY0 + 1, 0))
for z in (0.55, 1.05):
    box((0.12, 1.12, 0.14), (0, -0.5, z), TB, g, bevel=0)
g.scale = (0.001,) * 3
piezas.append(g)
NP = len(piezas)
# brillo del contorno al completar
m_glow = M_emit("#FFF27A", 4.0, name="glow")
glow = vacio("glow", (0, 0, 1.5))
for (x0, y0, x1, y1) in ((PX0, PY0, PX1, PY0), (PX1, PY0, PX1, PY1), (PX1, PY1, PX0, PY1), (PX0, PY1, PX0, PY0)):
    box((abs(x1 - x0) + 0.2 or 0.2, abs(y1 - y0) + 0.2 or 0.2, 0.06), ((x0 + x1) / 2, (y0 + y1) / 2, 0.0), m_glow, glow, bevel=0)
glow.scale = (1, 1, 0.001)

# ---------- personajes ----------
cara1 = px.mat("cara1", pix_cara("#E8B48A", pelo="#1A1A1A"), rough=0.8)
yo = Bloque("yo", (0.0, -0.5, 0), s=0.85, piel=px.mat("piel1", px.ruido("#E8B48A", 0.05)),
            camisa=px.mat("camisa1", px.ruido("#E8A33A", 0.1, motas=(("#D08A28", 0.2),))),
            pantalon=px.mat("pant1", px.ruido("#5C7A3A", 0.08)), zapato=px.mat("zap1", px.ruido("#4A3420", 0.1)),
            pelo=px.mat("pelo1", px.ruido("#1A1A1A", 0.1)), cara_mat=cara1, plastico=False, bevel=0)
_gorra = px.mat("gorra1", px.ruido("#D63A2E", 0.08))
box((0.56, 0.56, 0.12), (0, 0.0, 0.57), _gorra, yo.cabeza, bevel=0)
box((0.5, 0.26, 0.05), (0, -0.36, 0.53), _gorra, yo.cabeza, bevel=0)
cara2 = px.mat("cara2", pix_cara("#8E5B3E", pelo="#1E1410"), rough=0.8)
vecino = Bloque("vecino", (PX1 + 1.3, 2.5, 0), s=0.85, piel=px.mat("piel2", px.ruido("#8E5B3E", 0.05)),
                camisa=px.mat("camisa2", px.ruido("#D9483B", 0.1, motas=(("#B83A2F", 0.2),))),
                pantalon=px.mat("pant2", px.ruido("#3A5A2A", 0.08)), zapato=px.mat("zap2", px.ruido("#333333", 0.1)),
                pelo=px.mat("pelo2", px.ruido("#1E1410", 0.1)), cara_mat=cara2, plastico=False, bevel=0)
# sombrero de paja para el vecino
box((0.75, 0.75, 0.06), (0, 0, 0.6), px.mat("paja", px.ruido("#E2C060", 0.1)), vecino.cabeza, bevel=0)
box((0.45, 0.45, 0.2), (0, 0, 0.7), px.mat("paja2", px.ruido("#E2C060", 0.1)), vecino.cabeza, bevel=0)

# cabra de bloques
blanco = px.mat("cabra", px.ruido("#EDEBE4", 0.07, motas=(("#D6D2C8", 0.2),)))
cabra = vacio("cabra", (-3.0, -11.0, 0))
cb = vacio("cabra_cuerpo", (0, 0, 0.75), cabra)
box((0.6, 1.0, 0.6), (0, 0, 0), blanco, cb, bevel=0)
cab_c = vacio("cabra_cab", (0, -0.55, 0.25), cb)
box((0.42, 0.5, 0.42), (0, -0.15, 0.05), blanco, cab_c, bevel=0)
box((0.3, 0.2, 0.22), (0, -0.45, -0.04), px.mat("hocico", px.ruido("#D9C9B8", 0.06)), cab_c, bevel=0)
for sx in (-1, 1):
    box((0.07, 0.07, 0.3), (sx * 0.12, 0.0, 0.38), M("#8C8270", rough=0.6), cab_c, bevel=0, rot=(0.4, 0, 0))
    box((0.07, 0.02, 0.07), (sx * 0.12, -0.41, 0.12), M("#1A1A1A"), cab_c, bevel=0)
box((0.1, 0.06, 0.18), (0, -0.48, -0.22), blanco, cab_c, bevel=0)      # barba
patas_c = []
for (sx, sy) in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
    pv = vacio("cabra_pata", (sx * 0.18, sy * 0.35, -0.3), cb)
    box((0.16, 0.16, 0.45), (0, 0, -0.22), blanco, pv, bevel=0)
    patas_c.append(pv)
# corazón pixelado (emote)
corazon = vacio("corazon", (PX1 + 0.5, 1.2, 3.2))
patron = ["0110110", "1111111", "1111111", "0111110", "0011100", "0001000"]
m_cor = M("#FF4D6D", rough=0.4, emit=0.6)
for r, fila in enumerate(patron):
    for c, ch in enumerate(fila):
        if ch == "1":
            box((0.12, 0.12, 0.12), ((c - 3) * 0.12, 0, (5 - r) * 0.12), m_cor, corazon, bevel=0)
corazon.scale = (0.001,) * 3
# polvo de bloque al colocar
chispas = []
for k in range(10):
    o = box((0.1, 0.1, 0.1), (0, 0, 0), px.mat(f"chispa{k}", px.ruido("#C9A06A", 0.1)), bevel=0)
    o.scale = (0.001,) * 3
    chispas.append(o)

cam = camara(lens=30)
P = Pistas()
yo.pistas(P)
vecino.pistas(P)
P.add(cam, "location", "rotation_euler")
for g in piezas:
    P.add(g, "scale")
P.add(glow, "scale")
P.add(cabra, "location", "rotation_euler")
P.add(cb, "location", "rotation_euler")
P.add(cab_c, "rotation_euler")
for p_ in patas_c:
    P.add(p_, "rotation_euler")
P.add(corazon, "scale", "location", "rotation_euler")
for o in chispas:
    P.add(o, "location", "scale")

T0P, T1P = T_CERCO, T_MARCA + 0.6          # tiempo en que se colocan las piezas


def t_pieza(k):
    return T0P + (T1P - T0P) * k / (NP - 1)


def anima(t):
    yo.reposo(t)
    vecino.reposo(t)
    # ---- A: duda ----
    yo.root.location = (0.0, -0.5, 0)
    if t < T_CERCO:
        yo.root.rotation_euler = (0, 0, 0.6 * math.sin(t * 1.6))
        w = ramp(t, 0.5, 0.8)
        yo.brazos[1].rotation_euler = (-2.9 * w, 0.4 * w + 0.15 * math.sin(t * 16) * w, 0)   # se rasca la cabeza
        yo.cuello.rotation_euler = (0.1, 0.15 * w, 0.3 * math.sin(t * 1.6))
    # ---- B/C: coloca el cerco ----
    for k, g in enumerate(piezas):
        s = rebote(t, t_pieza(k), 0.28)
        g.scale = (max(0.001, s),) * 3
    if T_CERCO <= t < T1P + 0.3:
        # gira hacia la pieza que se está colocando y "golpea"
        kk = min(NP - 1, max(0, int((t - T0P) / (T1P - T0P) * (NP - 1))))
        pi, pj = perim[min(kk, len(perim) - 1)]
        ang = math.atan2(pj + 0.5, pi) + math.pi / 2
        yo.root.rotation_euler = (0, 0, ang)
        f = ((t - T0P) / ((T1P - T0P) / (NP - 1))) % 1.0
        yo.brazos[1].rotation_euler = (-1.6 + 0.8 * math.sin(f * math.pi), 0, 0)
        yo.brazos[0].rotation_euler = (-0.3, 0, 0)
    for n, o in enumerate(chispas):
        k = int((t - T0P) / ((T1P - T0P) / (NP - 1))) if t >= T0P else -1
        if 0 <= k < NP and t < T1P + 0.2:
            pi, pj = perim[min(k, len(perim) - 1)]
            d = (t - t_pieza(k)) / 0.3
            a = n * math.tau / len(chispas)
            if 0 <= d < 1:
                o.location = (pi + math.cos(a) * 0.4 * (0.5 + d), pj + math.sin(a) * 0.4 * (0.5 + d), 0.5 + 0.8 * d - 1.4 * d * d)
                o.scale = ((1 - d),) * 3
            else:
                o.scale = (0.001,) * 3
        else:
            o.scale = (0.001,) * 3
    _g = pulso(t, T1P + 0.05, 0.8)
    glow.scale = (1, 1, _g) if _g > 0.01 else (0.001, 0.001, 0.001)
    # ---- D: la cabra llega, choca con el cerco y se va ----
    cabra.rotation_euler = (0, 0, math.pi)
    if t < T_FRENA:
        cabra.location = (-1.5, -12.0, 0)
        pat = 0
    elif t < T_FRENA + 1.0:
        u = (t - T_FRENA) / 1.0
        cabra.location = (-1.5, -12.0 + 5.8 * u, 0)
        pat = 1
    elif t < T_FRENA + 1.4:
        u = ramp(t, T_FRENA + 1.0, T_FRENA + 1.4)
        cabra.location = (-1.5, -6.2 - 0.9 * math.sin(math.pi * min(1, u * 1.0)) * (1 - u * 0.5), 0.2 * pulso(t, T_FRENA + 1.0, 0.3))
        pat = 0
    else:
        u = ramp(t, T_FRENA + 1.4, T_FRENA + 3.6, lambda x: x)
        cabra.rotation_euler = (0, 0, math.pi + math.pi * ramp(t, T_FRENA + 1.4, T_FRENA + 1.8))
        cabra.location = (-1.5, -6.65 - 5.0 * ramp(t, T_FRENA + 1.8, T_FRENA + 3.6, lambda x: x), 0)
        pat = 1 if t > T_FRENA + 1.8 else 0
    for k, p_ in enumerate(patas_c):
        p_.rotation_euler = (0.5 * math.sin(t * 13 + (k % 2) * math.pi + (k // 2) * math.pi) * pat, 0, 0)
    cb.location = (0, 0, 0.75 + 0.04 * abs(math.sin(t * 13)) * pat)
    cab_c.rotation_euler = (0, 0, 0.5 * math.sin((t - T_FRENA - 1.0) * 25) * pulso(t, T_FRENA + 1.05, 0.5))
    if t > T_FRENA + 0.3 and t < T_EVITA:     # el jugador voltea a ver a la cabra
        yo.root.rotation_euler = (0, 0, lerp(yo.root.rotation_euler[2], 0.0, ramp(t, T_FRENA + 0.3, T_FRENA + 0.6)))
        wv = ramp(t, T_FRENA + 0.2, T_FRENA + 1.0, lambda x: x)
        yo.root.location = Vector((0.0, -0.5, 0)).lerp(Vector((-1.5, -3.7, 0)), wv)
        if 0 < wv < 1:
            yo.caminar(wv * 3.5 / 0.42 * math.pi, 0.9)
        if t > T_FRENA + 1.1:
            yo.brazos[1].rotation_euler = (-2.0, 0.2, 0)        # ¡alto!
    # ---- E: vecino saluda ----
    vecino.root.rotation_euler = (0, 0, -math.pi / 2 - 0.25)
    if t > T_EVITA:
        vecino.root.rotation_euler = (0, 0, -math.pi / 2 + 0.5 * ramp(t, T_EVITA + 1.2, T_EVITA + 1.5))
        u = t - T_EVITA
        vecino.brazos[1].rotation_euler = (0, -2.7 + 0.35 * math.sin(u * 12), 0)
        vecino.brazos[1].rotation_euler = (0, 2.7 * (-1) + 0.35 * math.sin(u * 12), 0)
        w = ramp(t, T_EVITA + 0.1, T_EVITA + 0.35)
        yo.root.rotation_euler = (0, 0, lerp(yo.root.rotation_euler[2], math.pi / 2, w) - 0.5 * ramp(t, T_EVITA + 1.4, T_EVITA + 1.7))
        yo.root.location = Vector((-1.5, -3.7, 0)).lerp(Vector((PX1 - 0.9, 2.5, 0)), ramp(t, T_EVITA + 0.3, T_EVITA + 1.4))
        if T_EVITA + 0.3 < t < T_EVITA + 1.4:
            yo.caminar(ramp(t, T_EVITA + 0.3, T_EVITA + 1.4) * 8.5 / 0.42 * math.pi, 1.0)
        if t > T_EVITA + 1.4:
            yo.brazos[0].rotation_euler = (0, 2.7 + 0.35 * math.sin(u * 12 + 1), 0)
        cs = rebote(t, T_EVITA + 1.6, 0.4)
        corazon.scale = (max(0.001, cs),) * 3
        corazon.location = (PX1 + 0.2, 2.5, 2.5 + 0.12 * math.sin(t * 4))
        corazon.rotation_euler = (0, 0, 0.3 * math.sin(t * 2))
    # ---- cámara ----
    if t < T_CERCO:
        u = ramp(t, 0, T_CERCO, suave)
        a = math.radians(-100 + 25 * u)
        r = 22 - 13 * u
        pc = Vector((math.cos(a) * r, math.sin(a) * r, 16 - 11 * u))
        lk = Vector((0, 0, 1.0))
    elif t < T_MARCA:
        u = ramp(t, T_CERCO, T_MARCA, suave)
        a = math.radians(-80 + 45 * u)
        r = 11.0 - 1.0 * u
        pc = Vector((math.cos(a) * r, math.sin(a) * r, 7.0 - 0.8 * u))
        lk = Vector((0, 0, 0.2))
    elif t < T_FRENA:
        u = ramp(t, T_MARCA, T_FRENA, suave)
        pc = Vector((3.0, -10.0, 9.0)).lerp(Vector((1.0, -3.0, 17.0)), u)
        lk = Vector((0, 0, 0)).lerp(Vector((0, 0.5, 0)), u)
    elif t < T_EVITA:
        u = ramp(t, T_FRENA, T_EVITA, suave)
        pc = Vector((-8.2, -7.6, 2.1)).lerp(Vector((-7.5, -6.9, 1.8)), u)
        lk = Vector((-1.5, -5.2, 0.85))
    else:
        u = ramp(t, T_EVITA, NF / 30, suave)
        pc = Vector((PX1 + 0.5, -5.2, 3.6)).lerp(Vector((PX1 + 0.3, -4.0, 3.1)), u)
        lk = Vector((PX1 + 0.2, 2.5, 1.3))
    mirar(cam, pc, lk)


for k in range(NP):
    if k % 2 == 0:
        sfx(t_pieza(k), "bloque", 0.8)
sfx(0.6, "uy", 0.4)
sfx(T1P + 0.05, "brillo", 0.8)
sfx(T1P + 0.1, "ok", 0.6)
for k in range(5):
    sfx(T_FRENA + k * 0.2, "paso", 0.4)
sfx(T_FRENA + 1.0, "thunk", 0.9)
sfx(T_FRENA + 1.05, "balido", 1.0)
sfx(T_EVITA + 1.6, "pop", 0.8)
sfx(T_EVITA + 1.65, "brillo", 0.6)

proy = P.correr(NF, anima, proyectar=lambda t: {"centro": (0, 0, 1.6), "huerto": (0, -2.0, 0.5)})
etiquetas = [
    dict(t0=T1P + 0.1, t1=T_FRENA, x=0.5, y=0.2, texto="LÍMITES MARCADOS", size=70, bg=(255, 242, 122), fg=(40, 50, 20)),
]
guardar(WD, proy, dict(etiquetas=etiquetas))
render(WD, STILLS)
