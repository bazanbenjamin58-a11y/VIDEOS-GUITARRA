# 21 Ruta 3D: la ruta de la lluvia en un mapa 3D: techo -> canaleta 8 m (0,5 cm/m) -> bajada -> filtro -> tanque
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from comun import *

WD, STILLS, SAMPLES, VZ = args()
NF = VZ["frames"]
sc = reset(NF, SAMPLES, look="AgX - Punchy", exposure=0.05)
cielo(top="#5FA8E8", mid="#A9D2F2", bottom="#EAF2F8", strength=1.0, luz=("#DCE8F6", 0.55))
sl = sol(energy=4.2, rot=(48, 0, -38), col="#FFF2DD", angle=4)
random.seed(21)
WT = {}
for (w, o, d) in VZ["words"]:
    WT.setdefault(w.strip("¿?¡!,.").lower(), o)
T_TECHO = WT["techo"] - 0.2
T_CAN = WT["canaleta"] - 0.1
T_BAJ = WT["bajada"] - 0.15
T_FIL = WT["filtro"] - 0.15
T_TAN = [o for (w, o, d) in VZ["words"] if w.lower().startswith("tanque")][-1] - 0.3


def mate(c, r=0.85):
    return M(c, rough=r, spec=0.3)


# ---------- mesa/mapa ----------
TAM = 26.0
box((TAM, TAM, 1.4), (0, 0, -0.7), mate("#9CCB7A"), bevel=0.35)
box((TAM - 0.6, TAM - 0.6, 0.06), (0, 0, 0.0), mate("#A8D686"), bevel=0.02)
# capas del borde
for k, c in enumerate(("#C9A27A", "#B58B62", "#9F7752")):
    box((TAM + 0.02, TAM + 0.02, 0.3), (0, 0, -0.55 - k * 0.3), mate(c), bevel=0.3)
# parcelas de cultivo y camino
for (x, y, w, d, c) in ((-7.5, 6.5, 7, 5, "#D9C27A"), (-7.5, 0.5, 7, 4.5, "#B9D97A"), (7.5, 7.5, 6, 5, "#CFE08F"),
                        (-6.5, -7.5, 6, 5, "#E0CF8F")):
    box((w, d, 0.08), (x, y, 0.06), mate(c), bevel=0.04)
    for k in range(int(d / 0.6)):
        box((w - 0.4, 0.08, 0.05), (x, y - d / 2 + 0.3 + k * 0.6, 0.12), mate("#A88B55"), bevel=0)
box((2.4, TAM - 0.6, 0.06), (-2.2, 0, 0.06), mate("#E9DDC2"), bevel=0.02)
# árboles low-poly
for k in range(26):
    x, y = random.uniform(-12, 12), random.uniform(-12, 12)
    if -4 < x < 11 and -6 < y < 4.5:
        continue
    if -3.6 < x < -0.8:
        continue
    s = random.uniform(0.7, 1.2)
    cil(0.12 * s, 0.7 * s, (x, y, 0.35 * s), mate("#8A6A4A"), verts=8)
    cil(0.6 * s, 1.5 * s, (x, y, 1.3 * s), mate(random.choice(["#5FA55A", "#6DB563", "#4E9A4F"])), verts=7, r2=0.0, smooth=False)

# ---------- casa con techo a dos aguas (8 m) ----------
HL, HW, HZ, RZ = 8.0, 5.0, 2.6, 4.1
pared = mate("#F4ECDD")
box((HL, HW, HZ), (0, 0, HZ / 2), pared, bevel=0.03)
# hastiales
for sx in (-1, 1):
    v = [(sx * HL / 2, -HW / 2, HZ), (sx * HL / 2, HW / 2, HZ), (sx * HL / 2, 0, RZ - 0.05)]
    malla("hastial", v, [(0, 1, 2)], pared)
techo_m = mate("#D46A4C", 0.6)
for sy in (-1, 1):
    ang = math.atan2(RZ - HZ, HW / 2)
    L = math.hypot(HW / 2 + 0.5, RZ - HZ + 0.33)
    box((HL + 0.5, L, 0.12), (0, sy * (HW / 4 + 0.25), (RZ + HZ) / 2 - 0.12), techo_m, bevel=0.02,
        rot=(sy * -ang, 0, 0))
box((1.0, 0.08, 1.9), (-1.8, -HW / 2 - 0.02, 0.95), mate("#7A9CC6"), bevel=0.02)
for x in (0.6, 2.6):
    box((1.2, 0.08, 0.9), (x, -HW / 2 - 0.02, 1.5), mate("#BFE3F5", 0.2), bevel=0.02)
# canaleta (con caída hacia +x), bajada, filtro, tubo y tanque
YG, ZG0, ZG1 = -HW / 2 - 0.62, 2.62, 2.5
canal = mate("#9AA6B2", 0.4)
segmento((-HL / 2 - 0.2, YG, ZG0), (HL / 2 + 0.2, YG, ZG1), 0.13, canal)
XB = HL / 2 + 0.15
segmento((XB, YG, ZG1), (XB, YG, 1.75), 0.09, canal)
filtro = box((0.6, 0.6, 0.5), (XB, YG, 1.5), mate("#5C7A8C", 0.5), bevel=0.05)
segmento((XB, YG, 1.3), (XB + 2.4, YG, 1.15), 0.08, canal)
TX = XB + 3.4
base_t = box((2.4, 2.4, 0.3), (TX, YG, 0.15), mate("#C9C4BA"), bevel=0.05)
tanque = cil(1.0, 1.0, (TX, YG, 0.8), mate("#2F4A5A", 0.5), verts=40, bevel=0.04)
cil(0.35, 0.08, (TX, YG, 1.34), mate("#22323C", 0.5), verts=24)
agua_t = cil(0.92, 0.9, (TX, YG, 0.78), M("#4FB3F0", rough=0.1, emit=0.2), verts=40)
agua_t.scale = (1.0001, 1.0001, 0.001)

# ---------- ruta ----------
RUTA = [Vector(p) for p in (
    (-2.0, -0.6, RZ - 0.45), (-2.0, -1.6, RZ - 0.85), (-2.0, -2.6, HZ + 0.45), (-2.0, YG + 0.05, ZG0 + 0.12),
    (0.0, YG, ZG0 + 0.06), (HL / 2, YG, ZG1 + 0.06), (XB, YG - 0.02, ZG1 - 0.1), (XB, YG - 0.02, 1.85),
    (XB, YG - 0.02, 1.5), (XB + 1.2, YG - 0.02, 1.32), (TX - 0.6, YG, 1.2), (TX, YG, 1.55))]
# subir un poco la ruta para que flote sobre la geometría
RUTA = [p + Vector((0, -0.18, 0.18)) for p in RUTA]
LS = [0.0]
for a, b in zip(RUTA, RUTA[1:]):
    LS.append(LS[-1] + (b - a).length)
LT = LS[-1]


def punto_en(f):
    d = f * LT
    for k in range(len(RUTA) - 1):
        if d <= LS[k + 1] or k == len(RUTA) - 2:
            u = (d - LS[k]) / max(1e-6, LS[k + 1] - LS[k])
            return RUTA[k].lerp(RUTA[k + 1], clamp(u))
    return RUTA[-1]


def f_de(idx):
    return LS[idx] / LT


cd = bpy.data.curves.new("ruta", "CURVE")
cd.dimensions = "3D"
cd.bevel_depth = 0.07
cd.bevel_resolution = 4
cd.use_fill_caps = True
sp = cd.splines.new("POLY")
sp.points.add(len(RUTA) - 1)
for k, p in enumerate(RUTA):
    sp.points[k].co = (p.x, p.y, p.z, 1)
cd.bevel_factor_mapping_end = "SPLINE"
ruta = bpy.data.objects.new("ruta", cd)
bpy.context.scene.collection.objects.link(ruta)
ruta.data.materials.append(M_emit("#FF8A1F", 3.5, name="linea"))
cd2 = cd.copy()
cd2.bevel_depth = 0.16
ruta2 = bpy.data.objects.new("ruta_glow", cd2)
bpy.context.scene.collection.objects.link(ruta2)
ruta2.data.materials.clear()
ruta2.data.materials.append(M("#FFC07A", rough=1.0, alpha=0.3, emit=1.5))
cabeza = esfera(0.17, (0, 0, 0), M_emit("#FFF1C2", 6.0), seg=16, ring=10)

# ---------- pines ----------
def pin(nombre, loc, col):
    g = vacio(nombre, loc)
    esfera(0.32, (0, 0, 0.95), M(col, rough=0.35, coat=0.6), g)
    esfera(0.13, (0, -0.0, 0.95), M("#FFFFFF", rough=0.4), g, scale=(1, 1, 1)).location = (0, -0.25, 0.97)
    cil(0.3, 0.75, (0, 0, 0.45), M(col, rough=0.35, coat=0.6), g, r2=0.02, rot=(0, 0, 0), verts=24)
    g.scale = (0.001,) * 3
    return g


PINES = [("techo", 1, "#E8443A", T_TECHO), ("canaleta", 4, "#F2A93B", T_CAN), ("bajada", 7, "#3FA7D6", T_BAJ),
         ("filtro", 9, "#7A5CC8", T_FIL), ("tanque", 11, "#2FB36B", T_TAN)]
pines = []
for nombre, idx, col, t0 in PINES:
    p = RUTA[idx]
    off = Vector((0, -0.25, 0.25)) if nombre != "techo" else Vector((0, 0, 0.2))
    pines.append((pin("pin_" + nombre, p + off, col), t0))
# indicador de pendiente (triangulito) junto a la canaleta
pend = vacio("pendiente", (HL / 2 - 0.6, YG - 0.55, ZG1 - 0.25))
m_pd = M_emit("#FFFFFF", 2.0)
box((1.6, 0.04, 0.04), (-0.8, 0, 0.0), m_pd, pend, bevel=0)
box((0.04, 0.04, 0.4), (-1.6, 0, 0.2), m_pd, pend, bevel=0)
segmento((-1.6, 0, 0.4), (0, 0, 0), 0.03, M_emit("#FFD23F", 3.0), pend)
pend.scale = (0.001,) * 3
# gotas que recorren la ruta y lluvia sobre el techo
gotas_r = [esfera(0.11, (0, 0, 0), M("#4FB3F0", rough=0.1, emit=0.6), seg=12, ring=8, scale=(1, 1, 1.25)) for _ in range(9)]
lluvia = []
m_ll = M("#CFE7FF", rough=0.2, alpha=0.6, emit=0.5)
for k in range(110):
    x, y = random.uniform(-5, 5), random.uniform(-3.5, 3)
    o = cil(0.018, 0.5, (x, y, 9), m_ll, verts=6, smooth=False)
    lluvia.append((o, x, y, random.uniform(0, 8), random.uniform(10, 13)))
nube = vacio("nube", (0, 0, 9.5))
for k in range(6):
    esfera(random.uniform(1.0, 1.6), (-3.5 + k * 1.4, random.uniform(-0.6, 0.6), random.uniform(-0.2, 0.4)), mate("#E9EEF4", 0.9), nube,
           scale=(1.3, 1, 0.75))

cam = camara(lens=32)
P = Pistas()
P.add(cam, "location", "rotation_euler")
P.add(cd, "bevel_factor_end")
P.add(cd2, "bevel_factor_end")
P.add(cabeza, "location", "scale")
P.add(agua_t, "scale")
P.add(pend, "scale")
P.add(nube, "location", "scale")
for g, t0 in pines:
    P.add(g, "scale")
for g in gotas_r:
    P.add(g, "location", "scale")
for o, *_ in lluvia:
    P.add(o, "location", "scale")

# progreso de la línea: llega a cada punto cuando se nombra
HITOS = [(T_TECHO - 0.2, 0.0), (T_CAN, f_de(4) * 0.97), (WT["metro"] + 0.2, f_de(6)), (T_BAJ + 0.5, f_de(8)),
         (T_FIL + 0.4, f_de(10)), (T_TAN + 0.4, 1.0)]


def progreso(t):
    if t <= HITOS[0][0]:
        return 0.0
    for (ta, fa), (tb, fb) in zip(HITOS, HITOS[1:]):
        if t <= tb:
            return lerp(fa, fb, suave((t - ta) / (tb - ta)))
    return 1.0


def anima(t):
    f = progreso(t)
    cd.bevel_factor_end = max(0.0005, f)
    cd2.bevel_factor_end = max(0.0005, f)
    h = punto_en(f)
    cabeza.location = h
    cabeza.scale = (1, 1, 1) if 0.001 < f < 0.999 else (0.001,) * 3
    for g, t0 in pines:
        s = rebote(t, t0, 0.4)
        g.scale = (max(0.001, 0.62 * s),) * 3
    pend.scale = (max(0.001, ramp(t, WT["caída"] - 0.3, WT["caída"] + 0.1)),) * 3
    agua_t.scale = (1, 1, max(0.001, 0.15 + 0.85 * ramp(t, T_TAN + 0.3, T_TAN + 2.2)) if t > T_TAN + 0.3 else 0.001)
    # gotas: recorren la parte ya dibujada de la ruta
    for k, g in enumerate(gotas_r):
        ff = ((t * 0.16 + k / len(gotas_r)) % 1.0)
        if f > 0.02 and ff < f:
            g.location = punto_en(ff) + Vector((0, 0, 0.0))
            g.scale = (1, 1, 1.25)
        else:
            g.scale = (0.001,) * 3
    # lluvia al inicio
    dens = 1 - ramp(t, T_CAN, T_CAN + 1.0)
    for k, (o, x, y, ph, v) in enumerate(lluvia):
        z = 9 - ((t * v + ph) % 9)
        o.location = (x, y, z)
        o.scale = (1, 1, 1) if k / len(lluvia) < dens and z > 0.3 else (0.001,) * 3
    nube.location = (0, 0.5, 9.5 + 3 * ramp(t, T_CAN, T_CAN + 1.2))
    nube.scale = (max(0.001, 1 - ramp(t, T_CAN + 0.3, T_CAN + 1.2)),) * 3
    # ---- cámara: vuelo sobre el mapa siguiendo la punta de la ruta ----
    hs = punto_en(clamp(f))
    seg = pc_seg = None
    pa = Vector((math.cos(math.radians(-120)) * 24 + 2, math.sin(math.radians(-120)) * 24, 19.0))
    pb = Vector((-4.0, -12.5, 9.5))
    if t < T_TECHO:
        u = ramp(t, 0, T_TECHO, suave)
        pc = pa.lerp(pb, u)
        lk = Vector((2.0, -1.0, 1.5)).lerp(RUTA[0] + Vector((0.5, 0, -0.5)), u)
    else:
        seguir = hs + Vector((-1.7, -8.4, 5.6))
        lk_s = hs + Vector((0.6, 4.2, -1.4))
        u = ramp(t, T_TECHO, T_TECHO + 0.8, suave)
        pc = pb.lerp(seguir, u)
        lk = (RUTA[0] + Vector((0.5, 0, -0.5))).lerp(lk_s, u)
        w = ramp(t, T_TAN + 0.2, NF / 30 - 0.2, suave2)
        pc = pc.lerp(Vector((-1.0, -17.5, 14.5)), w)
        lk = lk.lerp(Vector((2.6, -1.8, 1.0)), w)
    mirar(cam, pc, lk)


sfx(0.0, "lluvia", 0.7)
sfx(2.4, "lluvia", 0.5)
for nombre, idx, col, t0 in PINES:
    sfx(t0, "pin", 0.9)
sfx(T_TECHO, "trazo", 0.6)
sfx(T_CAN + 0.1, "trazo", 0.6)
sfx(WT["caída"] - 0.3, "pop", 0.6)
sfx(T_BAJ, "agua", 0.5)
sfx(T_FIL, "trazo", 0.5)
sfx(T_TAN + 0.3, "agua", 0.8)
sfx(T_TAN + 0.5, "ok", 0.7)

proy = P.correr(NF, anima, proyectar=lambda t: {
    nombre: tuple(RUTA[idx] + Vector((0, -0.25, 1.75 if nombre != "techo" else 1.7))) for nombre, idx, col, t0 in PINES} | {
    "canal_mid": (0.0, YG - 0.3, ZG0 - 0.45), "pend": (HL / 2 - 1.4, YG - 0.55, ZG1 - 0.75)})
NOMB = dict(techo="Techo", canaleta="Canaleta", bajada="Bajada", filtro="Filtro", tanque="Tanque")
COL = dict(techo=(232, 68, 58), canaleta=(242, 169, 59), bajada=(63, 167, 214), filtro=(122, 92, 200), tanque=(47, 179, 107))
etiquetas = []
for nombre, idx, col, t0 in PINES:
    off = dict(bajada=(-85, -30), filtro=(0, 150), tanque=(70, -30)).get(nombre, (0, -30))
    etiquetas.append(dict(t0=t0 + 0.1, t1=NF / 30, punto=nombre, texto=NOMB[nombre], size=48, dx=off[0], dy=off[1],
                          bg=COL[nombre], fg=(255, 255, 255), ocultar_fuera=True))
etiquetas.append(dict(t0=WT["ocho"], t1=T_TAN + 0.5, punto="canal_mid", texto="8 m", size=60, dy=40, bg=(255, 255, 255), fg=(40, 40, 40), ocultar_fuera=True))
etiquetas.append(dict(t0=WT["caída"] - 0.2, t1=T_TAN, punto="pend", texto="0,5 cm por metro", size=50, dy=40,
                      bg=(40, 40, 40), fg=(255, 210, 63), ocultar_fuera=True))
guardar(WD, proy, dict(etiquetas=etiquetas))
render(WD, STILLS)
