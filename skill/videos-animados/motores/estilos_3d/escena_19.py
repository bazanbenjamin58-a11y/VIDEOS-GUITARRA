# 19 Avatar de bloques "¿Y si…?": un tanque de 1 000 L lleno pesa una tonelada (como un auto pequeño) -> base firme
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
import numpy as np
from comun import *
from personajes import Bloque, uv_frente

WD, STILLS, SAMPLES, VZ = args()
NF = VZ["frames"]
sc = reset(NF, SAMPLES, look="AgX - Punchy", exposure=0.35)
cielo(top="#1E7BEA", mid="#5CB4FF", bottom="#CDEBFF", strength=1.1, luz=("#D6E9FF", 0.7))
sl = sol(energy=4.5, rot=(42, 0, -35), col="#FFF6E6", angle=3)
random.seed(19)
WT = {}
for (w, o, d) in VZ["words"]:
    WT.setdefault(w.strip("¿?¡!,.").lower(), o)
T_B = WT["pesa"] - 0.35
T_C = WT["por"] - 0.3


def plast(c, r=0.28):
    return M(c, rough=r, coat=0.5, spec=0.6)


# ---------- caras de avatar (16x16) ----------
def cara(piel, boca="feliz"):
    b = np.array([int(piel.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)], np.float32)
    a = np.tile(b, (16, 16, 1))
    yy, xx = np.mgrid[0:16, 0:16]
    for cx in (4.5, 10.5):
        e = ((xx - cx) / 1.4) ** 2 + ((yy - 6.0) / 2.1) ** 2 < 1
        a[e] = (25, 25, 30)
        a[(xx == int(cx)) & (yy == 5)] = (255, 255, 255)
    if boca == "feliz":
        for x in range(5, 11):
            y = 11 + (1 if 6 <= x <= 9 else 0)
            a[y, x] = (40, 25, 25)
        a[10, 4] = a[10, 11] = (40, 25, 25)
    else:
        m = ((xx - 7.5) / 1.6) ** 2 + ((yy - 11.5) / 1.8) ** 2 < 1
        a[m] = (60, 20, 25)
    for cx in (3, 12):
        a[9, cx] = b * 0.85 + np.array([255, 120, 120]) * 0.15
    return a


PIEL = "#F5C9A0"
m_feliz = M_pix("cara_feliz", cara(PIEL), rough=0.35)
m_o = M_pix("cara_o", cara(PIEL, "o"), rough=0.35)

# ---------- mundo de juguete ----------
def M_base():
    m = bpy.data.materials.new("baseplate")
    m.use_nodes = True
    nt = m.node_tree
    p = nt.nodes["Principled BSDF"]
    p.inputs["Roughness"].default_value = 0.35
    tc = nt.nodes.new("ShaderNodeTexCoord")
    br = nt.nodes.new("ShaderNodeTexChecker")
    br.inputs["Scale"].default_value = 60
    br.inputs["Color1"].default_value = (*lin("#4DC247"), 1)
    br.inputs["Color2"].default_value = (*lin("#45B540"), 1)
    nt.links.new(tc.outputs["Generated"], br.inputs["Vector"])
    nt.links.new(br.outputs["Color"], p.inputs["Base Color"])
    return m


box((120, 120, 0.4), (0, 0, -0.2), M_base(), name="suelo")
# camino
for k in range(14):
    box((1.8, 1.8, 0.12), (-1.0 + 2.0 * (k % 2) * 0, -6.0 - k * 2.0 + 10, 0.06), plast("#E8E2D2", 0.5), bevel=0.06)
# casa de juguete (losa en z=3)
HZ = 3.0
casa = vacio("casa", (0, 0, 0))
box((6.0, 5.0, HZ), (0, 0, HZ / 2), plast("#F25C54"), casa, bevel=0.08)
box((1.2, 0.1, 2.0), (-1.4, -2.52, 1.0), plast("#FFFFFF"), casa, bevel=0.05)
box((1.0, 0.12, 1.8), (-1.4, -2.55, 0.95), plast("#2D7FF9"), casa, bevel=0.05)
for x in (1.2, ):
    box((1.6, 0.12, 1.2), (x, -2.55, 1.7), plast("#9BE3FF", 0.05), casa, bevel=0.05)
    box((1.8, 0.14, 0.15), (x, -2.56, 1.05), plast("#FFFFFF"), casa, bevel=0.04)
losa = vacio("losa", (0, 0, HZ))
box((6.6, 5.6, 0.35), (0, 0, 0.175), plast("#C9CDD6", 0.45), losa, bevel=0.06)
# grietas (aparecen cuando el techo sufre)
grietas = vacio("grietas", (0.6, 0.2, HZ + 0.36))
m_gr = M("#1A1A1A", rough=0.9)
pts = [(0, 0), (0.5, -0.3), (0.9, -0.2), (1.4, -0.7), (1.9, -0.6)]
for (a, b) in zip(pts, pts[1:]):
    segmento((a[0], a[1], 0), (b[0], b[1], 0), 0.035, m_gr, grietas, verts=6)
pts2 = [(0, 0), (-0.4, 0.4), (-0.6, 0.9), (-1.1, 1.1)]
for (a, b) in zip(pts2, pts2[1:]):
    segmento((a[0], a[1], 0), (b[0], b[1], 0), 0.03, m_gr, grietas, verts=6)
pts3 = [(0, 0), (-0.2, -0.6), (-0.7, -0.9), (-0.8, -1.5)]
for (a, b) in zip(pts3, pts3[1:]):
    segmento((a[0], a[1], 0), (b[0], b[1], 0), 0.03, m_gr, grietas, verts=6)
grietas.scale = (0.001,) * 3
# base firme: plataforma de concreto con columnas (aparece al final)
base = vacio("base_firme", (0.9, 0.3, HZ + 0.35))
box((1.9, 1.9, 0.3), (0, 0, 0.75), plast("#9EA4AE", 0.6), base, bevel=0.05)
for sx in (-1, 1):
    for sy in (-1, 1):
        box((0.35, 0.35, 0.62), (sx * 0.72, sy * 0.72, 0.31), plast("#8A9099", 0.6), base, bevel=0.04)
for sx in (-1, 1):
    box((1.9, 0.12, 0.12), (0, sx * 0.9, 0.62), plast("#E0782F", 0.5), base, bevel=0.02)
base.scale = (0.001,) * 3


def tanque(nombre, loc, parent=None):
    t = vacio(nombre, loc, parent)
    cil(0.62, 1.3, (0, 0, 0.65), plast("#E9F6FF", 0.1), t, verts=36).data.materials[0] = M("#E9F6FF", rough=0.08, alpha=0.35, coat=0.6)
    for z in (0.35, 0.95):
        toro(0.625, 0.04, (0, 0, z), plast("#2B2F3A"), t)
    cil(0.3, 0.1, (0, 0, 1.33), plast("#2B2F3A"), t, verts=28)
    cil(0.64, 0.06, (0, 0, 0.03), plast("#2B2F3A"), t, verts=36)
    liq = vacio(nombre + "_liq", (0, 0, 0.06), t)
    cil(0.58, 1.0, (0, 0, 0.5), M("#2A9DF4", rough=0.1, emit=0.25, coat=0.6), liq, verts=36)
    return t, liq


TQ, LIQ = tanque("tanque", (0.9, 0.3, HZ + 0.35))
# polvo del aterrizaje
polvo = []
for k in range(12):
    a = k * math.tau / 12
    o = esfera(0.18, (0.9 + math.cos(a) * 0.7, 0.3 + math.sin(a) * 0.7, HZ + 0.5), plast("#F2EEE6", 0.9), seg=12, ring=8)
    o.scale = (0.001,) * 3
    polvo.append((o, a))

# ---------- balanza (zona B, a un lado) ----------
BX = 16.0
bal = vacio("balanza", (BX, 0, 0))
box((1.2, 1.2, 0.3), (0, 0, 0.15), plast("#7A4DE0"), bal, bevel=0.06)
box((0.45, 0.45, 2.6), (0, 0, 1.6), plast("#9C6BFF"), bal, bevel=0.06)
viga = vacio("viga", (0, 0, 2.95), bal)
box((7.0, 0.35, 0.3), (0, 0, 0), plast("#FFC531"), viga, bevel=0.06)
esfera(0.32, (0, -0.2, 0), plast("#FF7A2E"), viga)
platos = []
for sx in (-1, 1):
    pl = vacio(f"plato{sx}", (BX + sx * 3.2, 0, 2.95))
    for dx in (-0.7, 0.7):
        segmento((0, 0, 0), (dx, 0, -1.4), 0.03, plast("#555A66"), pl)
    box((2.4, 1.8, 0.16), (0, 0, -1.48), plast("#4FC3F7"), pl, bevel=0.05)
    platos.append(pl)
TQ2, LIQ2 = tanque("tanque2", (0, 0, -1.4), platos[0])
auto = vacio("auto", (0, 0, -1.4), platos[1])
box((2.0, 1.1, 0.5), (0, 0, 0.45), plast("#FF3D3D"), auto, bevel=0.1)
box((1.1, 1.0, 0.45), (-0.15, 0, 0.9), plast("#FF3D3D"), auto, bevel=0.1)
box((1.0, 1.02, 0.32), (-0.15, 0, 0.92), plast("#9BE3FF", 0.05), auto, bevel=0.05)
for sx in (-0.65, 0.65):
    for sy in (-0.56, 0.56):
        cil(0.24, 0.18, (sx, sy, 0.22), plast("#22252B", 0.5), auto, rot=(math.pi / 2, 0, 0), verts=24)
        cil(0.11, 0.2, (sx, sy, 0.22), plast("#D9DDE3", 0.2), auto, rot=(math.pi / 2, 0, 0), verts=16)
for sy in (-0.3, 0.3):
    box((0.06, 0.2, 0.12), (1.0, sy, 0.5), M_emit("#FFF2B0", 3.0), auto, bevel=0)
auto_alto = 6.0
# árboles de juguete
for (x, y, c) in ((-6, 4, "#2FBF5A"), (-8, -2, "#27A84E"), (7, 6, "#2FBF5A"), (-4, 9, "#38CC63"), (11, 8, "#27A84E"),
                  (22, 5, "#2FBF5A"), (21, -4, "#38CC63"), (12, 7, "#2FBF5A")):
    cil(0.25, 1.4, (x, y, 0.7), plast("#8B5A2B", 0.5), verts=16)
    esfera(1.1, (x, y, 2.1), plast(c, 0.35))
    esfera(0.8, (x + 0.3, y - 0.3, 2.8), plast(c, 0.35))
# nubes de juguete
for (x, y, z) in ((-10, 30, 14), (8, 34, 17), (24, 28, 13), (-22, 26, 18)):
    for k in range(3):
        esfera(1.8 - 0.3 * k, (x + k * 1.9, y, z + (0.5 if k == 1 else 0)), plast("#FFFFFF", 0.6))

# ---------- avatar ----------
kid = Bloque("kid", (-1.6, -0.6, HZ + 0.35), s=0.8, piel=plast(PIEL), camisa=plast("#FFC531"), pantalon=plast("#2D7FF9"),
             zapato=plast("#2B2F3A"), pelo=plast("#7A3E1D", 0.4), cara_mat=m_feliz, plastico=True, bevel=0.04)
cara_o = box((0.46, 0.01, 0.46), (0, -0.253, 0.27), m_o, kid.cabeza, bevel=0)
uv_frente(cara_o)
cara_o.scale = (0.001,) * 3
cam = camara(lens=32)
P = Pistas()
kid.pistas(P)
P.add(cam, "location", "rotation_euler")
P.add(kid.cara, "scale")
P.add(cara_o, "scale")
for o in (TQ, LIQ, LIQ2, auto, viga, grietas, base, losa, casa):
    P.add(o, "location", "scale", "rotation_euler")
for pl in platos:
    P.add(pl, "location")
for o, a in polvo:
    P.add(o, "location", "scale")


def cara_sorpresa(on):
    kid.cara.scale = (0.001,) * 3 if on else (1, 1, 1)
    cara_o.scale = (1, 1, 1) if on else (0.001,) * 3


T_TQ = WT["tanque"] - 0.1          # cae el tanque
T_LLENO = WT["lleno"]
T_AUTO = WT["auto"] - 0.25
T_BASE = WT["base"] - 0.15


def anima(t):
    kid.reposo(t)
    cara_sorpresa(False)
    TQ.location = (0.9, 0.3, HZ + 0.35)
    TQ.scale = (1, 1, 1)
    TQ.rotation_euler = (0, 0, 0)
    grietas.scale = (0.001,) * 3
    base.scale = (0.001,) * 3
    losa.location = (0, 0, HZ)
    losa.rotation_euler = (0, 0, 0)
    casa.rotation_euler = (0, 0, 0)
    LIQ.scale = (1, 1, max(0.001, ramp(t, T_LLENO - 0.6, T_LLENO + 0.5)))
    # ---- A: cae el tanque al techo ----
    if t < T_B:
        d = t - T_TQ
        if d < 0:
            TQ.location = (0.9, 0.3, HZ + 14)
        elif d < 0.35:
            TQ.location = (0.9, 0.3, HZ + 0.35 + 14 * (1 - (d / 0.35) ** 2))
            TQ.scale = (0.9, 0.9, 1.15)
        else:
            sq = math.exp(-(d - 0.35) * 9) * math.cos((d - 0.35) * 30)
            TQ.scale = (1 + 0.18 * sq, 1 + 0.18 * sq, 1 - 0.25 * sq)
        for o, a in polvo:
            u = clamp((d - 0.35) / 0.7)
            if 0 < u < 1:
                s_ = 1.4 * math.sin(math.pi * u)
                o.scale = (s_,) * 3
                o.location = (0.9 + math.cos(a) * (0.7 + 1.0 * u), 0.3 + math.sin(a) * (0.7 + 1.0 * u), HZ + 0.45 + 0.3 * u)
            else:
                o.scale = (0.001,) * 3
        # avatar: mira arriba, se asusta y brinca
        kid.root.rotation_euler = (0, 0, -0.5)
        kid.cuello.rotation_euler = (-0.5 * ramp(t, 0.4, 0.8) * (1 - ramp(t, T_TQ + 0.3, T_TQ + 0.5)), 0, 0)
        if d > 0.3:
            cara_sorpresa(True)
            j = pulso(t, T_TQ + 0.35, 0.35)
            kid.root.location = (-1.6, -0.6, HZ + 0.35 + 0.6 * j)
            for sx, b in zip((-1, 1), kid.brazos):
                b.rotation_euler = (0, -sx * (2.5 * ramp(t, T_TQ + 0.35, T_TQ + 0.5)), 0)
        if t > T_LLENO + 0.3:
            cara_sorpresa(False)
            kid.brazos[1].rotation_euler = (-1.4, 0.1, 0.0)     # señala el tanque
            kid.brazos[0].rotation_euler = (0, 0.05, 0)
            kid.root.rotation_euler = (0, 0, -0.5 + 0.9 * ramp(t, T_LLENO + 0.2, T_LLENO + 0.5))
        u = ramp(t, 0, T_B, suave)
        pc = Vector((-2.4, -6.8, HZ + 1.2)).lerp(Vector((-4.2, -9.5, HZ + 3.2)), u)
        lk = Vector((-0.6, 0, HZ + 1.0)).lerp(Vector((0.2, 0, HZ + 0.6)), u)
        mirar(cam, pc, lk)
    # ---- B: balanza ----
    elif t < T_C:
        # la balanza: primero inclinada por el tanque, al caer el auto queda pareja
        inc = 0.22 * (1 - ramp(t, T_AUTO + 0.35, T_AUTO + 1.0, lambda x: 1 - math.exp(-5 * x) * math.cos(9 * x)))
        viga.rotation_euler = (0, inc, 0)
        for sx, pl in zip((-1, 1), platos):
            pl.location = (BX + sx * 3.2 * math.cos(inc), 0, 2.95 - sx * 3.2 * math.sin(inc))
        d = t - T_AUTO
        if d < 0:
            auto.location = (0, 0, -1.4 + auto_alto + 40)
        else:
            auto.location = (0, 0, -1.4 + auto_alto * (1 - clamp(d / 0.35) ** 2))
        LIQ2.scale = (1, 1, 1)
        kid.root.location = (BX + 1.5, -3.2, 0)
        kid.root.rotation_euler = (0, 0, 0)
        mira = math.sin((t - T_B) * 2.2) * 0.6 if t < T_AUTO else -0.5 * (1 - ramp(t, T_AUTO + 0.7, T_AUTO + 1.0))
        kid.cuello.rotation_euler = (-0.25, 0, mira)
        if t > T_AUTO + 0.6:
            cara_sorpresa(True)
            for sx, b in zip((-1, 1), kid.brazos):
                b.rotation_euler = (0, -sx * 2.6 * ramp(t, T_AUTO + 0.6, T_AUTO + 0.8), 0)
            kid.root.location = (BX + 1.5, -3.2, 0.5 * abs(math.sin((t - T_AUTO - 0.6) * 8)))
        u = ramp(t, T_B, T_C, suave)
        pc = Vector((BX - 1.5, -17.5, 3.6)).lerp(Vector((BX + 0.6, -16.0, 3.0)), u)
        mirar(cam, pc, Vector((BX, 0, 3.1)))
    # ---- C: el techo sufre -> base firme ----
    else:
        LIQ.scale = (1, 1, 1)
        kid.root.location = (-1.7, -1.1, HZ + 0.35)
        kid.root.rotation_euler = (0, 0, -0.35)
        sufre = ramp(t, T_C + 0.1, T_C + 0.4) * (1 - ramp(t, T_BASE, T_BASE + 0.15))
        grietas.scale = (max(0.001, ramp(t, T_C + 0.15, T_C + 0.5) * (1 - ramp(t, T_BASE, T_BASE + 0.1))),) * 3
        wob = sufre * math.sin(t * 38) * 0.012
        losa.location = (0, 0, HZ - 0.12 * sufre)
        losa.rotation_euler = (wob, -wob, 0)
        TQ.location = (0.9, 0.3, HZ + 0.35 - 0.12 * sufre)
        TQ.rotation_euler = (wob * 2, wob, 0)
        if sufre > 0.05:
            cara_sorpresa(True)
            for sx, b in zip((-1, 1), kid.brazos):          # manos a la cabeza
                b.rotation_euler = (-0.4, -sx * 2.7, 0)
            kid.root.location = (-1.7, -1.1, HZ + 0.35 + 0.05 * abs(math.sin(t * 20)))
            kid.cuello.rotation_euler = (0, 0.1 * math.sin(t * 18), 0)
        # base firme aparece y sube el tanque
        b = rebote(t, T_BASE, 0.4)
        base.scale = (max(0.001, b),) * 3
        sube = ramp(t, T_BASE + 0.05, T_BASE + 0.45, suave2)
        if t > T_BASE:
            TQ.location = (0.9, 0.3, HZ + 0.35 + 0.9 * max(b, sube))
        if t > T_BASE + 0.5:     # baile de festejo
            v = t - T_BASE - 0.5
            kid.root.rotation_euler = (0, 0, -0.35 + 0.35 * math.sin(v * 6))
            for sx, b_ in zip((-1, 1), kid.brazos):
                b_.rotation_euler = (0, -sx * (1.6 + 0.9 * math.sin(v * 12 + sx)), 0)
            kid.root.location = (-1.7, -1.1, HZ + 0.35 + 0.25 * abs(math.sin(v * 6)))
        u = ramp(t, T_C, NF / 30, suave)
        a = math.radians(-115 + 35 * u)
        r = 9.5 - 1.2 * u
        pc = Vector((math.cos(a) * r, math.sin(a) * r, HZ + 3.6 - 0.8 * u))
        sh = Vector((ruido1(t, 2, 8), 0, ruido1(t, 5, 8))) * 0.05 * ramp(t, T_C + 0.1, T_C + 0.3) * (1 - ramp(t, T_BASE, T_BASE + 0.2))
        mirar(cam, pc + sh, Vector((-0.3, 0, HZ + 0.9)))


sfx(0.5, "salto", 0.5)
sfx(T_TQ, "whoosh", 0.8)
sfx(T_TQ + 0.35, "boom", 0.9)
sfx(T_TQ + 0.45, "uy", 0.6)
sfx(T_LLENO - 0.6, "agua", 0.7)
sfx(T_B, "whoosh", 0.6)
sfx(WT["tonelada"], "thunk", 0.8)
sfx(T_AUTO, "whoosh", 0.7)
sfx(T_AUTO + 0.35, "boom", 0.8)
sfx(T_AUTO + 0.6, "ok", 0.6)
sfx(T_C, "whoosh", 0.5)
sfx(T_C + 0.15, "crujido", 1.0)
sfx(T_C + 0.6, "crujido", 0.8)
sfx(T_BASE, "pop", 1.0)
sfx(T_BASE + 0.1, "thunk", 0.8)
sfx(T_BASE + 0.45, "brillo", 0.8)
sfx(T_BASE + 0.5, "ok", 0.7)

proy = P.correr(NF, anima, proyectar=lambda t: {
    "tq": (0.9, 0.3, HZ + 2.0 + (0.9 if t > T_BASE + 0.3 else 0)), "tq2": (BX - 3.2, 0, 3.5), "auto": (BX + 3.2, 0, 3.4)})
etiquetas = [
    dict(t0=T_LLENO + 0.2, t1=T_B, punto="tq", texto="1 000 L", size=64, dy=-40, bg=(42, 157, 244), fg=(255, 255, 255)),
    dict(t0=WT["tonelada"], t1=T_C, punto="tq2", texto="1 000 kg", size=64, dy=-60, bg=(255, 255, 255), fg=(30, 30, 30)),
    dict(t0=T_AUTO + 0.45, t1=T_C, punto="auto", texto="≈ 1 000 kg", size=64, dy=-60, bg=(255, 61, 61), fg=(255, 255, 255), font="Arial Bold.ttf"),
    dict(t0=T_BASE + 0.4, t1=NF / 30, punto="tq", texto="¡BASE FIRME!", size=66, dy=-70, bg=(76, 200, 80), fg=(255, 255, 255),
         font="Arial Black.ttf"),
]
guardar(WD, proy, dict(etiquetas=etiquetas))
render(WD, STILLS)
