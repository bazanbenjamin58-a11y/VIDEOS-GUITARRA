# 18 Terror de bloques: de noche algo se mueve... la lámpara solar con sensor se enciende: ¡era una zarigüeya!
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from comun import *
import pixtex as px
from personajes import Bloque, pix_cara, uv_frente

WD, STILLS, SAMPLES, VZ = args()
NF = VZ["frames"]
sc = reset(NF, SAMPLES, look="AgX - Base Contrast" if True else "None", exposure=0.6)
mundo = cielo(top="#05070F", mid="#0B1426", bottom="#1A2638", strength=1.0, luz=("#22355A", 0.55))
niebla = niebla_mundo(0.022, "#8EA4C8", 0.2)
luna = sol(energy=1.1, rot=(62, 0, 150), col="#9DB6E8", angle=1.0)
random.seed(18)
WT = {}
for (w, o, d) in VZ["words"]:
    WT.setdefault(w.strip("¿?¡!,.").lower(), o)
T_B = WT["una"] - 0.15 if WT["una"] < 4 else 2.9       # corte a la lámpara
T_ON = WT["enciende"] + 0.05
T_C = WT["se"] if False else None
T_ERA = WT["era"] - 0.1

# ---------- materiales de bloques (oscurecidos de noche) ----------
MT = {}
MT["pasto"] = (px.mat("pasto_top", px.pasto_top()), px.mat("pasto_lado", px.pasto_lado()), px.mat("tierra", px.tierra()))
t = px.mat("tierra2", px.tierra())
MT["tierra"] = (t, t, t)
s_ = px.mat("piedra", px.piedra())
MT["piedra"] = (s_, s_, s_)
MT["tronco"] = (px.mat("tronco_top", px.tronco_top()), px.mat("tronco_lado", px.tronco_lado()), px.mat("tronco_top2", px.tronco_top()))
h = px.mat("hojas", px.hojas("#2F6E2A"))
MT["hojas"] = (h, h, h)
tb = px.mat("tablas", px.tablas())
MT["tablas"] = (tb, tb, tb)

# ---------- terreno ----------
celdas = {}
N = 22


def altura(i, j):
    if abs(i) < 7 and -8 < j < 9:
        return 0
    v = 0.9 * math.sin(i * 0.35) + 0.8 * math.cos(j * 0.3 + 1) + 0.6 * math.sin((i + j) * 0.2)
    return max(0, int(round(v + 0.6)))


for i in range(-N, N):
    for j in range(-N + 6, N + 8):
        hh = altura(i, j)
        celdas[(i, j, hh - 1)] = "pasto"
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
                if c not in celdas and random.random() > 0.08:
                    celdas[c] = "hojas"


for (i, j, a) in ((-6, 9, 5), (7, 11, 4), (-12, 4, 5), (12, 3, 4), (-9, 15, 5), (3, 17, 5), (15, 14, 4), (-16, 12, 4),
                  (10, -6, 4), (-11, -5, 5), (17, 7, 5), (-3, 20, 4)):
    arbol(i, j, a)
voxeles("mundo", celdas, MT, s=1.0)

# arbusto (donde se esconde) como objeto aparte para poder sacudirlo
arbusto = vacio("arbusto", (2.0, 5.0, 0))
arb = {}
for di in range(-1, 2):
    for dj in range(-1, 1):
        for dk in range(0, 2):
            if dk == 1 and di != 0 and random.random() < 0.5:
                continue
            arb[(di, dj, dk)] = "hojas"
voxeles("arbusto_m", arb, MT, s=0.8, origen=(-0.4, -0.4, 0), parent=arbusto)
# ojos brillando en el arbusto
ojos_arb = vacio("ojos_arb", (2.0, 3.72, 0.95))
m_ojo = M_emit("#FFE36B", 6.0)
for sx in (-1, 1):
    box((0.09, 0.02, 0.07), (sx * 0.13, 0, 0), m_ojo, ojos_arb)
ojos_arb.scale = (0.001,) * 3

# cerca de madera
for x in range(-6, 7):
    if x in (-1, 0):
        continue
    box((0.25, 0.25, 1.4), (x + 0.5, -2.0 + 9.5, 0.7), tb, bevel=0)
for z in (0.55, 1.05):
    box((13.0, 0.12, 0.18), (0.5, 7.5, z), tb, bevel=0)

# ---------- poste con lámpara solar ----------
LP = Vector((-2.2, 3.2, 0))
poste = vacio("poste", LP)
box((0.3, 0.3, 2.4), (0, 0, 1.2), tb, poste, bevel=0)
lamp = vacio("lamp", (0, -0.1, 2.15), poste)
box((0.5, 0.36, 0.34), (0, -0.1, 0), M("#2B2E33", rough=0.5, metal=0.3), lamp, bevel=0.01)
m_lente = M("#FFF6D8", rough=0.2, emit=0.0, unique=True, name="lente")
lente = box((0.42, 0.04, 0.24), (0, -0.3, -0.01), m_lente, lamp, bevel=0)
m_led = M("#FF2A1A", rough=0.3, emit=0.0, unique=True, name="led")
box((0.06, 0.03, 0.06), (0.17, -0.3, 0.13), m_led, lamp, bevel=0)
panel = box((0.62, 0.5, 0.05), (0, 0.05, 0.3), px.mat("panel", px.panel_solar(), rough=0.25), lamp, rot=(0.45, 0, 0), bevel=0)
foco = luz("SPOT", (LP.x, LP.y - 0.45, 2.15), 0.0, "#FFF4DC", size=0.15, name="foco")
foco.data.spot_size = math.radians(95)
foco.data.spot_blend = 0.4
foco.rotation_euler = (math.radians(58), 0, math.radians(-50))
relleno = luz("POINT", (LP.x + 0.4, LP.y - 0.9, 1.9), 0.0, "#FFF4DC", size=0.3, name="relleno")

relleno_luna = luz("AREA", (-6, -3, 6), 260, "#7A9CE0", size=6, name="relleno_luna", rot=(50, 0, -60), shadow=False)
# ---------- luna cuadrada ----------
lunag = box((5, 0.1, 5), (-30, 70, 34), M_emit("#E9F0FF", 4.0), bevel=0)
lunag.rotation_euler = (0, 0, -0.4)

# ---------- granjero con antorcha ----------
cara = px.mat("cara_granjero", pix_cara("#A8714A", ojos="#1A120C", boca="#5A2A1E", estilo="o", pelo="#1E1410"), rough=0.8)
import numpy as _np
_cuad = px.ruido("#A8352A", 0.06)
_cuad[::4, :] *= 0.55
_cuad[:, ::4] *= 0.55
gr = Bloque("granjero", (0.0, -4.5, 0), s=0.9, piel=px.mat("piel", px.ruido("#A8714A", 0.05)),
            camisa=px.mat("camisa", _cuad),
            pantalon=px.mat("pantalon", px.ruido("#6B5434", 0.08)), zapato=px.mat("zap", px.ruido("#2A2018", 0.1)),
            pelo=px.mat("pelo", px.ruido("#1E1410", 0.1)), cara_mat=cara, plastico=False, bevel=0)
_paja = px.mat("sombrero", px.ruido("#D8B65A", 0.12, motas=(("#B8963A", 0.25),)))
box((0.78, 0.78, 0.06), (0, 0, 0.56), _paja, gr.cabeza, bevel=0)
box((0.5, 0.5, 0.2), (0, 0, 0.68), _paja, gr.cabeza, bevel=0)
box((0.51, 0.51, 0.06), (0, 0, 0.62), M("#5A2A1E", rough=0.7), gr.cabeza, bevel=0)
mano = gr.brazos[1]
antorcha = vacio("antorcha", (0, -0.25, -0.62), mano)
antorcha.rotation_euler = (0.8, 0, 0)
box((0.09, 0.09, 0.7), (0, 0, 0.2), px.mat("palo", px.tronco_lado("#7A5530")), antorcha, bevel=0)
m_fuego = M_emit("#FFB347", 12.0, name="fuego")
fuego = box((0.12, 0.12, 0.12), (0, 0, 0.6), m_fuego, antorcha, bevel=0)
llama = luz("POINT", (0, 0, 0), 80, "#FF9A3C", size=0.15, name="llama")
llama.parent = antorcha
llama.location = (0, 0.0, 0.75)

# ---------- zarigüeya de bloques ----------
zar = vacio("zarigueya", (2.0, 5.0, 0))
cuerpo_z = vacio("zar_cuerpo", (0, 0, 0.3), zar)
gris = px.mat("zar_pelo", px.ruido("#9A9AA2", 0.12, motas=(("#7E7E88", 0.25), ("#C8C8CC", 0.1))))
box((0.42, 0.7, 0.36), (0, 0.05, 0.1), gris, cuerpo_z, bevel=0)
cab_z = vacio("zar_cab", (0, -0.35, 0.15), cuerpo_z)
box((0.34, 0.3, 0.3), (0, -0.1, 0.0), px.mat("zar_cara", px.ruido("#EEEDE8", 0.06)), cab_z, bevel=0)
box((0.16, 0.22, 0.14), (0, -0.33, -0.06), px.mat("zar_hocico", px.ruido("#F2F0EA", 0.05)), cab_z, bevel=0)
box((0.08, 0.05, 0.07), (0, -0.45, -0.04), M("#F29AAE", rough=0.5), cab_z, bevel=0)
for sx in (-1, 1):
    box((0.1, 0.05, 0.12), (sx * 0.15, 0.02, 0.2), M("#1E1E22", rough=0.6), cab_z, bevel=0)
    box((0.06, 0.02, 0.06), (sx * 0.08, -0.26, 0.06), M_emit("#FFF2A0", 4.0), cab_z, bevel=0)
lengua = box((0.05, 0.08, 0.02), (0.03, -0.42, -0.12), M("#F27A9A", rough=0.4), cab_z, bevel=0)
lengua.scale = (0.001,) * 3
patas_z = []
for (sx, sy) in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
    pv = vacio("zar_pata", (sx * 0.15, sy * 0.25, -0.05), cuerpo_z)
    box((0.1, 0.1, 0.22), (0, 0, -0.11), M("#2A2A2E", rough=0.7), pv, bevel=0)
    patas_z.append(pv)
cola = vacio("zar_cola", (0, 0.4, 0.05), cuerpo_z)
prev = cola
for k in range(5):
    seg_ = vacio("cola_seg", (0, 0.16 if k else 0.0, 0), prev)
    box((0.06, 0.17, 0.06), (0, 0.08, 0), M("#E8A6B4", rough=0.5), seg_, bevel=0)
    prev = seg_
cola_segs = [o for o in bpy.data.objects if o.name.startswith("cola_seg")]

cam = camara(lens=30)
P = Pistas()
gr.pistas(P)
P.add(cam, "location", "rotation_euler")
P.add(arbusto, "rotation_euler", "scale")
P.add(ojos_arb, "scale", "location")
P.add(zar, "location", "rotation_euler")
P.add(cuerpo_z, "rotation_euler", "location")
P.add(cab_z, "rotation_euler")
P.add(lengua, "scale")
for p_ in patas_z:
    P.add(p_, "rotation_euler")
for c_ in cola_segs:
    P.add(c_, "rotation_euler")
P.add((llama.data, None), "energy")
P.add((foco.data, None), "energy")
P.add((relleno.data, None), "energy")
P.add((m_fuego.node_tree.nodes["Emission"].inputs["Strength"], None), "default_value")
P.add((principled(m_lente).inputs["Emission Strength"], None), "default_value")
P.add((principled(m_led).inputs["Emission Strength"], None), "default_value")
P.add((niebla.inputs["Density"], None), "default_value")
principled(m_lente).inputs["Emission Color"].default_value = (*lin("#FFF6D8"), 1)
principled(m_led).inputs["Emission Color"].default_value = (*lin("#FF2A1A"), 1)


def encendido(t):
    """0 apagado -> 1 encendido con parpadeo de arranque."""
    if t < T_ON:
        return 0.0
    d = t - T_ON
    if d < 0.06:
        return 1.0
    if d < 0.14:
        return 0.1
    if d < 0.2:
        return 1.0
    if d < 0.26:
        return 0.3
    return 1.0


def anima(t):
    gr.reposo(t)
    # antorcha que titila
    fl = 0.75 + 0.18 * ruido1(t, 1, 9) + 0.1 * ruido1(t, 7, 23)
    llama.data.energy = 110 * fl
    m_fuego.node_tree.nodes["Emission"].inputs["Strength"].default_value = 6 * fl
    on = encendido(t)
    foco.data.energy = 1400 * on
    relleno.data.energy = 120 * on
    principled(m_lente).inputs["Emission Strength"].default_value = 30 * on
    principled(m_led).inputs["Emission Strength"].default_value = (6 if (t * 2.2) % 1 < 0.5 else 0.5) if on < 0.5 else 8
    niebla.inputs["Density"].default_value = 0.022 - 0.006 * ramp(t, T_ON, T_ON + 0.5)
    # granjero: camina despacio y nervioso con la antorcha al frente
    brazo = mano
    if t < 2.2:
        u = t / 2.2
        gr.root.location = (0.0, -4.5 + 3.2 * u, 0)
        gr.caminar(3.2 * u / 0.4 * math.pi, 0.55)
        gr.cuello.rotation_euler = (0, 0, 0.35 * math.sin(t * 2.2))
    else:
        gr.root.location = (0.0, -1.3, 0)
        gr.cuello.rotation_euler = (0.05, 0, 0.32 * ramp(t, 2.2, 2.6))
        if t > T_ON + 0.15:   # susto: brinca hacia atrás
            v = ramp(t, T_ON + 0.15, T_ON + 0.45)
            gr.root.location = (-0.4 * v, -1.3 - 0.9 * v, 0.45 * pulso(t, T_ON + 0.15, 0.4))
            gr.cuello.rotation_euler = (-0.15 * v, 0, 0.45)
            gr.brazos[0].rotation_euler = (-2.6 * v, -0.4 * v, 0)
        if t > T_ERA + 0.1:   # se acerca a ver
            v = ramp(t, T_ERA + 0.1, T_ERA + 1.1, lambda x: x)
            a_ = Vector((-0.4, -2.2, 0))
            b_ = Vector((0.0, 1.1, 0))
            gr.root.location = a_.lerp(b_, v)
            if v < 1:
                gr.caminar(v * 3.3 / 0.4 * math.pi, 0.6)
            gr.cuello.rotation_euler = (0.2, 0, 0.0)
        if t > T_ERA + 1.1:   # se calma y se rasca la cabeza
            v = ramp(t, T_ERA + 1.1, T_ERA + 1.4)
            gr.brazos[0].rotation_euler = (lerp(-2.6, -0.35, v), lerp(-0.4, 2.75, v) + 0.12 * math.sin(t * 18) * v, 0)
            gr.cuello.rotation_euler = (0.25 * v, 0.15 * v, -0.1 * v)
    # temblor de la mano y antorcha al frente
    brazo.rotation_euler = (-1.1 + 0.04 * math.sin(t * 31), -0.05, 0.03 * math.sin(t * 27))
    rz = math.pi
    if t > T_ERA + 0.1:
        rz = lerp(math.pi, 3.02, ramp(t, T_ERA + 0.1, T_ERA + 0.3))
        rz = lerp(rz, 2.9, ramp(t, T_ERA + 1.0, T_ERA + 1.3))
    gr.root.rotation_euler = (0, 0, rz)
    # arbusto se sacude
    sac = pulso(t, 1.2, 0.6) + pulso(t, 2.0, 0.5)
    arbusto.rotation_euler = (0.06 * sac * math.sin(t * 40), 0, 0.05 * sac * math.sin(t * 33))
    # ojos en el arbusto
    oj = ramp(t, 1.6, 1.75) * (1 - ramp(t, 3.4, 3.5))
    parp = 0.1 if 2.5 < t < 2.6 else 1
    ojos_arb.scale = (max(0.001, oj), 1, max(0.001, oj * parp))
    # zarigüeya: sale del arbusto (3.7–5.1), queda congelada con la luz, se hace la muerta
    if t < 3.7:
        zar.location = (2.0, 5.6, -1.0)
    else:
        u = ramp(t, 3.7, 5.2, lambda x: x)
        zar.location = (2.0 - 1.0 * u, 5.0 - 2.2 * u, 0)
        zar.rotation_euler = (0, 0, -0.42)
        for k, p_ in enumerate(patas_z):
            p_.rotation_euler = (0.6 * math.sin(t * 14 + k * 1.6) * (1 - ramp(t, 5.0, 5.2)), 0, 0)
    cab_z.rotation_euler = (0, 0, 0.25 * math.sin(t * 2))
    for k, c_ in enumerate(cola_segs):
        c_.rotation_euler = (0.1, 0, 0.25 * math.sin(t * 3 + k * 0.7))
    if t > T_ON:
        cab_z.rotation_euler = (0.1, 0, 0.0)
        zar.rotation_euler = (0, 0, -0.42 + 0.42 * ramp(t, T_ON, T_ON + 0.15))
    if t > T_ERA + 0.25:   # ¡se hace la muerta!
        v = ramp(t, T_ERA + 0.25, T_ERA + 0.55, suave2)
        zar.location = (1.0, 2.8, 0.38 * v)
        zar.rotation_euler = (0, math.pi * v, 0)
        for k, p_ in enumerate(patas_z):
            p_.rotation_euler = (0.0, 0.0, 0.0)
        lengua.scale = (1, 1, 1) if v > 0.9 else (0.001,) * 3
    else:
        lengua.scale = (0.001,) * 3
    # ---- cámara ----
    sh = Vector((ruido1(t, 3, 2.0), 0, ruido1(t, 4, 2.0))) * 0.03
    if t < T_B:
        u = ramp(t, 0, T_B, suave)
        g = Vector(gr.root.location)
        if t < 1.7:   # de frente: el granjero avanza hacia la cámara con la antorcha
            pc = g + Vector((0.9 - 0.2 * t, 3.0 - 0.15 * t, 1.45))
            lk = g + Vector((0.15, 0, 1.2))
        else:         # corte: empuje lento hacia el arbusto con ojos
            v = ramp(t, 1.7, T_B, suave)
            pc = Vector((0.4, -2.0, 1.4)).lerp(Vector((1.2, 0.2, 1.1)), v)
            lk = Vector((2.0, 4.0, 0.9))
    elif t < T_ON:
        u = ramp(t, T_B, T_ON, suave)
        a = math.radians(-60 + 35 * u)
        pc = LP + Vector((math.cos(a) * 3.0, math.sin(a) * 3.0, 1.9 - 0.2 * u))
        lk = LP + Vector((0.3 * u, 0, 1.95))
    elif t < T_ERA:
        u = ramp(t, T_ON, T_ON + 0.6, suave2)
        pc = Vector((-3.4, -7.2, 2.0)).lerp(Vector((-3.1, -6.5, 1.8)), ramp(t, T_ON + 0.6, T_ERA, suave))
        lk = Vector((0.6, 1.8, 0.7))
        sh = sh * (1 + 6 * pulso(t, T_ON + 0.1, 0.5))
    else:
        u = ramp(t, T_ERA, T_ERA + 2.5, suave)
        pc = Vector((-1.7, 6.4, 2.4)).lerp(Vector((-1.3, 5.7, 2.05)), u)
        lk = Vector((0.5, 1.9, 0.75))
    mirar(cam, pc + sh, lk)


sfx(0.2, "paso", 0.5); sfx(0.75, "paso", 0.5); sfx(1.3, "paso", 0.5); sfx(1.85, "paso", 0.5)
sfx(1.2, "crujido", 1.0)
sfx(2.0, "crujido", 0.8)
sfx(1.65, "susto", 0.45)
sfx(T_B, "whoosh", 0.4)
sfx(4.0, "crujido", 0.6)
sfx(T_ON, "click", 1.0)
sfx(T_ON + 0.02, "zumbido_luz", 0.8)
sfx(T_ON + 0.12, "susto", 0.9)
sfx(T_ON + 0.25, "chillido", 0.5)
sfx(T_ERA + 0.3, "thunk", 0.8)
sfx(T_ERA + 0.6, "cometa", 0.9)

proy = P.correr(NF, anima, proyectar=lambda t: {"lamp": (LP.x, LP.y - 0.3, 2.6)})
etiquetas = [
    dict(t0=WT["sensor"] - 0.1, t1=T_ON - 0.05, punto="lamp", texto="SENSOR + PANEL SOLAR", size=46, dy=-120,
         bg=(20, 20, 20), fg=(255, 230, 120), font="Impact.ttf"),
]
guardar(WD, proy, dict(etiquetas=etiquetas))
render(WD, STILLS)
