# 17 ¿Y si…? 3D: ¿y si tu techo guardara toda la lluvia de un año? 50 m² x 800 mm = 40 000 L = 40 tanques
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from comun import *
from personajes import Tierna

WD, STILLS, SAMPLES, VZ = args()
NF = VZ["frames"]
sc = reset(NF, SAMPLES, look="AgX - Punchy")
mundo = cielo(top="#3B4E66", mid="#7F95AD", bottom="#C9D3DC", strength=1.0, luz=("#C8D6E6", 0.7))
sl = sol(energy=1.6, rot=(55, 0, -40), col="#E8EEF5", angle=12)
random.seed(17)
WT = {}
for (w, o, d) in VZ["words"]:
    WT.setdefault(w.strip("¿?¡!,.").lower(), o)
T_CON = WT["con"] - 0.15          # corte a la azotea
T_JUNTA = WT["junta"] - 0.1
T_CUAR = 8.23 - 0.25              # "¡Cuarenta tanques…!"
for (w, o, d) in VZ["words"]:
    if w.lower().startswith("cuarenta") and o > 8:
        T_CUAR = o - 0.25

# ---------- terreno ----------
def M_pasto():
    m = bpy.data.materials.new("pasto")
    m.use_nodes = True
    nt = m.node_tree
    p = nt.nodes["Principled BSDF"]
    p.inputs["Roughness"].default_value = 0.9
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 0.4
    nz.inputs["Detail"].default_value = 6
    r = nt.nodes.new("ShaderNodeValToRGB")
    r.color_ramp.elements[0].color = (*lin("#4C9A34"), 1)
    r.color_ramp.elements[1].color = (*lin("#78B848"), 1)
    r.color_ramp.elements[0].position = 0.35
    r.color_ramp.elements[1].position = 0.7
    nt.links.new(nz.outputs["Fac"], r.inputs[0])
    nt.links.new(r.outputs[0], p.inputs["Base Color"])
    return m


box((160, 160, 0.2), (0, 0, -0.1), M_pasto(), name="suelo")
# casa de 10 x 5 m con losa plana (50 m²)
HX, HY = 0.0, 0.0
LW, LD, LZ = 10.0, 5.0, 2.8
pared = M("#EFE2C8", rough=0.85)
box((LW - 0.2, LD - 0.2, LZ), (HX, HY, LZ / 2), pared, bevel=0.03)
losa = box((LW + 0.3, LD + 0.3, 0.22), (HX, HY, LZ + 0.11), M("#B9B4AA", rough=0.8), bevel=0.02)
for (x0, x1, y0, y1) in ((-LW / 2 - 0.15, LW / 2 + 0.15, -LD / 2 - 0.15, -LD / 2 - 0.0), (-LW / 2 - 0.15, LW / 2 + 0.15, LD / 2, LD / 2 + 0.15),
                         (-LW / 2 - 0.15, -LW / 2, -LD / 2, LD / 2), (LW / 2, LW / 2 + 0.15, -LD / 2, LD / 2)):
    box((x1 - x0, y1 - y0, 0.3), ((x0 + x1) / 2, (y0 + y1) / 2, LZ + 0.37), M("#D9CBB0", rough=0.8), bevel=0.02)
# puerta y ventanas
box((1.0, 0.08, 2.0), (-2.5, -LD / 2 + 0.06, 1.0), M("#3E7CB1", rough=0.5), bevel=0.02)
esfera(0.06, (-2.15, -LD / 2 - 0.0, 1.0), M("#E0B040", metal=0.8, rough=0.3))
for x in (0.6, 3.2):
    box((1.5, 0.08, 1.1), (x, -LD / 2 + 0.06, 1.55), M("#A8D8F0", rough=0.05, coat=1.0), bevel=0.02)
    box((1.7, 0.12, 0.12), (x, -LD / 2 + 0.02, 0.95), M("#FFFFFF"), bevel=0.02)
    box((0.06, 0.1, 1.1), (x, -LD / 2 + 0.03, 1.55), M("#FFFFFF"))
# bajante y canaleta
segmento((LW / 2 - 0.3, -LD / 2 - 0.1, LZ + 0.25), (LW / 2 - 0.3, -LD / 2 - 0.1, 0.1), 0.06, M("#E9E9E4", rough=0.4))
# árboles y cerca
def arbol(x, y, s=1.0):
    t = vacio("arbol", (x, y, 0))
    cil(0.15 * s, 1.6 * s, (0, 0, 0.8 * s), M("#7A5030", rough=0.8), t, verts=10)
    c = random.choice(["#3F8E35", "#4FA03A", "#357A2D"])
    for k in range(4):
        esfera(random.uniform(0.7, 0.95) * s, (random.uniform(-0.5, 0.5) * s, random.uniform(-0.5, 0.5) * s,
               (2.0 + random.uniform(0, 0.8)) * s), M(c, rough=0.8), t)


for (x, y, s) in ((-9, 4, 1.3), (-12, -3, 1.1), (11, 6, 1.4), (-14, -10, 1.0), (-4, 9, 1.2), (5, 11, 1.3), (-16, 10, 1.4),
                  (18, 12, 1.2), (-20, -8, 1.3), (20, -6, 1.1)):
    arbol(x, y, s)
for k in range(30):
    x = -15 + k * 1.0
    cil(0.05, 1.1, (x, -11, 0.55), M("#8A6240", rough=0.8), verts=8)
for z in (0.5, 0.9):
    box((30, 0.03, 0.03), (0, -11, z), M("#777777", metal=0.5, rough=0.5))
# cerros lejanos
for k in range(9):
    a = -0.2 + k * 0.45
    esfera(random.uniform(14, 22), (math.cos(a + 0.6) * 75, math.sin(a + 0.6) * 75, -6),
           M(random.choice(["#6E9A5C", "#7FA868", "#5E8A50"]), rough=0.9), scale=(1.6, 1.0, 0.55))

# ---------- agua hipotética sobre la losa ----------
AZ0 = LZ + 0.22
agua_piv = vacio("agua_piv", (HX, HY, AZ0))
m_agua = M("#2E9BEA", rough=0.06, alpha=0.62, coat=0.6, emit=0.15)
agua = box((LW, LD, 1.0), (0, 0, 0.5), m_agua, agua_piv, bevel=0.03)
agua_piv.scale = (1, 1, 0.001)
# aristas brillantes del "recipiente imaginario" (0.8 m)
caja = vacio("caja", (HX, HY, AZ0))
m_ar = M_emit("#BFEFFF", 3.0)
for sx in (-1, 1):
    for sy in (-1, 1):
        cil(0.03, 0.8, (sx * LW / 2, sy * LD / 2, 0.4), m_ar, caja, verts=8)
for z in (0.8,):
    for sy in (-1, 1):
        box((LW, 0.05, 0.05), (0, sy * LD / 2, z), m_ar, caja, bevel=0)
    for sx in (-1, 1):
        box((0.05, LD, 0.05), (sx * LW / 2, 0, z), m_ar, caja, bevel=0)
caja.scale = (1, 1, 0.001)
# cotas 10 m y 5 m
m_cota = M_emit("#FFFFFF", 2.5)
cota_x = vacio("cota_x", (HX, -LD / 2 - 0.7, AZ0 + 0.05))
box((LW, 0.06, 0.06), (0, 0, 0), m_cota, cota_x, bevel=0)
for sx in (-1, 1):
    box((0.06, 0.4, 0.06), (sx * LW / 2, 0, 0), m_cota, cota_x, bevel=0)
cota_y = vacio("cota_y", (HX + LW / 2 + 0.7, HY, AZ0 + 0.05))
box((0.06, LD, 0.06), (0, 0, 0), m_cota, cota_y, bevel=0)
for sy in (-1, 1):
    box((0.4, 0.06, 0.06), (0, sy * LD / 2, 0), m_cota, cota_y, bevel=0)
cota_x.scale = (0.001, 1, 1)
cota_y.scale = (1, 0.001, 1)
# regla 800 mm
regla = vacio("regla", (HX - LW / 2 - 0.35, HY - LD / 2 - 0.35, AZ0))
for k in range(8):
    box((0.16, 0.16, 0.1), (0, 0, 0.05 + k * 0.1), M("#F2C230" if k % 2 == 0 else "#222222", rough=0.4), regla, bevel=0.005)
regla.scale = (1, 1, 0.001)

# ---------- 40 tanques ----------
tanques = []
GX0, GY0 = HX + LW / 2 + 3.0, HY - 6.0
m_casco = M("#E8F4FB", rough=0.15, alpha=0.32, coat=0.5)
m_tapa = M("#1F2A30", rough=0.4)
m_aro = M("#A9C4D6", rough=0.3)
m_agua_t = M("#1E8FE0", rough=0.1, emit=0.25)
for i in range(5):
    for j in range(8):
        x, y = GX0 + i * 1.55, GY0 + j * 1.55
        t = vacio(f"tanque{i}_{j}", (x, y, 0))
        cil(0.56, 1.15, (0, 0, 0.575), m_casco, t, verts=28)
        cil(0.25, 0.08, (0, 0, 1.19), m_tapa, t, verts=20)
        toro(0.565, 0.025, (0, 0, 0.35), m_aro, t, seg=28, seg2=8)
        toro(0.565, 0.025, (0, 0, 0.8), m_aro, t, seg=28, seg2=8)
        liq = vacio(f"liq{i}_{j}", (0, 0, 0.02), t)
        cil(0.52, 1.0, (0, 0, 0.5), m_agua_t, liq, verts=28)
        liq.scale = (1, 1, 0.001)
        t.scale = (0.001,) * 3
        orden = j * 5 + i
        tanques.append((t, liq, orden))

# ---------- lluvia ----------
m_gota = M("#DDEEFF", rough=0.2, alpha=0.55, emit=0.4)
gotas = []
for k in range(260):
    x, y = random.uniform(-9, 9), random.uniform(-9, 6)
    o = cil(0.012, 0.42, (x, y, 10), m_gota, verts=6, smooth=False)
    gotas.append((o, x, y, random.uniform(0, 12), random.uniform(13, 16)))

# ---------- personaje ----------
nino = Tierna("nino", (-3.6, -5.2, 0), s=1.25, vestido="#3E7CB1", sombrero=False, peinado="corto", gorra="#E8574A",
              piel="#E3A97E", delantal="#2E5C88")
cam = camara(lens=30)
P = Pistas()
nino.pistas(P)
P.add(cam, "location", "rotation_euler")
P.add(agua_piv, "scale")
P.add(caja, "scale")
P.add(cota_x, "scale")
P.add(cota_y, "scale")
P.add(regla, "scale")
P.add(sl, "rotation_euler")
P.add((sl.data, None), "energy")
bg_nodes = [n for n in mundo.node_tree.nodes if n.type == "BACKGROUND"]
for n in bg_nodes:
    P.add((n.inputs[1], None), "default_value")
for t_, liq, orden in tanques:
    P.add(t_, "scale")
    P.add(liq, "scale")
for g in gotas:
    P.add(g[0], "location", "scale")

NIVEL_FIN = 0.8


def nivel(t):
    """altura del agua sobre la losa (m)."""
    if t < T_CON:
        return 0.32 * ramp(t, 0.3, T_CON, lambda x: x)
    if t < T_JUNTA + 1.2:
        return lerp(0.32, NIVEL_FIN, ramp(t, WT["ochocientos"] - 0.3, WT["milímetros"] + 0.4))
    # se vacía hacia los tanques
    return NIVEL_FIN * (1 - ramp(t, T_CUAR + 0.15, T_CUAR + 2.0, lambda x: x))


def anima(t):
    nino.reposo(t)
    lv = nivel(t)
    agua_piv.scale = (1, 1, max(0.001, lv)) if lv > 0.01 else (0.001, 0.001, 0.001)
    caja.scale = (1, 1, max(0.001, ramp(t, 0.25, 0.8) * (1 - ramp(t, T_CUAR + 1.8, T_CUAR + 2.2))))
    # cotas y regla
    cx = ramp(t, WT["cincuenta"] - 0.1, WT["cincuenta"] + 0.4) * (1 - ramp(t, T_JUNTA, T_JUNTA + 0.3))
    cy = ramp(t, WT["metros"] - 0.1, WT["metros"] + 0.4) * (1 - ramp(t, T_JUNTA, T_JUNTA + 0.3))
    cota_x.scale = (max(0.001, cx), 1, 1)
    cota_y.scale = (1, max(0.001, cy), 1)
    rg = 0.0 if t < WT["ochocientos"] - 0.3 else lv / NIVEL_FIN
    if t > T_JUNTA + 0.4:
        rg *= 1 - ramp(t, T_JUNTA + 0.4, T_JUNTA + 0.7)
    regla.scale = (1, 1, max(0.001, rg))
    # tanques: aparecen en ola y se llenan
    for tq, liq, orden in tanques:
        t0 = T_CUAR + 0.05 + orden * 0.035
        s = rebote(t, t0, 0.35)
        tq.scale = (max(0.001, s),) * 3
        liq.scale = (1, 1, max(0.001, ramp(t, t0 + 0.25, t0 + 1.1)))
    # lluvia: amaina al final
    dens = 1.0 - ramp(t, T_CUAR - 0.2, T_CUAR + 0.8)
    for k, (o, x, y, ph, v) in enumerate(gotas):
        z = 11 - ((t * v + ph) % 11.5)
        o.location = (x, y, z)
        vis = (k / len(gotas)) < dens
        o.scale = (1, 1, 1) if vis else (0.001,) * 3
    # luz: nublado -> sale el sol para la revelación
    u = ramp(t, T_CUAR - 0.3, T_CUAR + 1.2)
    sl.data.energy = lerp(1.6, 4.5, u)
    sl.rotation_euler = (math.radians(55 - 10 * u), 0, math.radians(-40))
    for n in bg_nodes:
        n.inputs[1].default_value = lerp(1.0, 1.35, u)
    # ---- personaje ----
    p0 = Vector((-3.6, -5.2, 0))
    nino.root.location = p0
    nino.root.rotation_euler = (0, 0, 0.35)
    if t < T_CON:
        # mira hacia arriba al techo, señala
        u = ramp(t, 0.8, 1.3)
        nino.cuello.rotation_euler = (-0.45 * u, 0, -0.35 * u)
        nino.root.rotation_euler = (0, 0, 0.35 + 0.5 * ramp(t, 0.6, 1.1))
        b = nino.brazos[1]
        w = ramp(t, 1.4, 1.7)
        b.rotation_euler = (-2.4 * w, -0.22 - 0.3 * w, 0)
        nino.boca_o.scale = (1, 1, 1) if t > 1.9 else (0.001,) * 3
        nino.sonrisa.scale = (0.001,) * 3 if t > 1.9 else (1, 1, 1)
    elif t < T_CUAR:
        # da unos pasos hacia la casa mirando el agua
        u = ramp(t, T_CON, T_CON + 1.4, lambda x: x)
        nino.root.location = p0 + Vector((0.9 * u, 0.6 * u, 0))
        nino.root.rotation_euler = (0, 0, 0.6)
        if u < 1:
            nino.caminar(u * 1.08 / 0.36 * math.pi, 0.9)
        nino.cuello.rotation_euler = (-0.4, 0, -0.2)
        nino.boca_o.scale = (1, 1, 1)
        nino.sonrisa.scale = (0.001,) * 3
    else:
        # brinca de gusto con las manos arriba al ver los tanques
        nino.root.location = p0 + Vector((0.9, 0.6, 0.35 * abs(math.sin((t - T_CUAR) * 7)) * ramp(t, T_CUAR + 0.3, T_CUAR + 0.5)))
        nino.root.rotation_euler = (0, 0, lerp(0.6, -0.6, ramp(t, T_CUAR, T_CUAR + 0.4)))
        for sx, b in zip((-1, 1), nino.brazos):
            b.rotation_euler = (0, -0.22 * sx - 2.4 * sx * ramp(t, T_CUAR + 0.2, T_CUAR + 0.45), 0)
        nino.ojos.scale = (1, 1, 1.15)
        nino.sonrisa.scale = (1.4, 1, 1.6)
        nino.boca_o.scale = (0.001,) * 3
    # ---- cámara ----
    if t < T_CON:
        u = ramp(t, 0, T_CON, suave)
        pc = Vector((-4.3, -10.0, 1.3)).lerp(Vector((-3.6, -13.0, 4.4)), u)
        lk = Vector((-3.0, -2.0, 2.3)).lerp(Vector((-1.9, -2.2, 2.3)), u)
    elif t < T_CUAR:
        u = ramp(t, T_CON, T_CUAR, suave)
        a = math.radians(-120 + 50 * u)
        r = 15.5 - 2.5 * u
        pc = Vector((math.cos(a) * r, math.sin(a) * r, 9.5 - 2.0 * u))
        lk = Vector((0.4, 0, 3.0))
    else:
        u = ramp(t, T_CUAR - 0.1, T_CUAR + 1.5, suave2)
        a = math.radians(-70 + 48 * u)
        r = 13.0 + 13.0 * u
        pc = Vector((math.cos(a) * r + 3.0 * u, math.sin(a) * r, 7.5 + 10.0 * u))
        lk = Vector((0.4, 0, 3.0)).lerp(Vector((5.5, -0.8, 0.6)), u)
        pc += Vector((0.0, 0.0, 0.25 * (t - T_CUAR - 1.5))) * ramp(t, T_CUAR + 1.5, T_CUAR + 1.6)
    mirar(cam, pc, lk)


sfx(0.0, "lluvia", 0.8)
sfx(2.6, "lluvia", 0.8)
sfx(5.2, "lluvia", 0.7)
sfx(0.5, "sube", 0.5)
sfx(1.9, "uy", 0.7)
sfx(T_CON, "whoosh", 0.7)
sfx(WT["cincuenta"], "pop", 0.8)
sfx(WT["metros"], "pop", 0.8)
sfx(WT["ochocientos"] - 0.3, "sube", 0.7)
sfx(T_JUNTA + 0.1, "ding", 0.6)
sfx(T_CUAR, "whoosh", 0.8)
for k in range(10):
    sfx(T_CUAR + 0.08 + k * 0.14, "pop", 0.5)
sfx(T_CUAR + 0.3, "agua", 0.7)
sfx(T_CUAR + 1.2, "ok", 0.8)

proy = P.correr(NF, anima, proyectar=lambda t: {
    "cx": (HX, -LD / 2 - 0.7, AZ0 + 0.1), "cy": (HX + LW / 2 + 0.7, HY, AZ0 + 0.1),
    "regla": (HX - LW / 2 - 0.35, HY - LD / 2 - 0.35, AZ0 + 0.8), "centro": (HX, HY, AZ0 + 0.8),
    "tanques": (GX0 + 3.1, GY0 - 1.2, 1.3)})
etiquetas = [
    dict(t0=WT["cincuenta"], t1=T_JUNTA, punto="cx", texto="10 m", size=56, dy=50),
    dict(t0=WT["metros"], t1=T_JUNTA, punto="cy", texto="5 m", size=56, dx=60),
    dict(t0=WT["cuadrados"], t1=T_JUNTA, punto="centro", texto="50 m²", size=78, dy=-70, bg=(255, 214, 64)),
    dict(t0=WT["ochocientos"], t1=T_JUNTA + 0.4, punto="regla", texto="800 mm", size=60, dy=-60, bg=(40, 40, 40), fg=(255, 214, 64)),
    dict(t0=T_JUNTA + 0.1, t1=T_CUAR + 0.6, punto="centro", texto="{n} litros", size=88, dy=-120, bg=(30, 140, 230), fg=(255, 255, 255), contar=40000),
    dict(t0=T_CUAR + 0.7, t1=NF / 30, x=0.5, y=0.16, texto="40 tanques × 1 000 L", size=70, bg=(255, 255, 255), fg=(20, 60, 120)),
]
guardar(WD, proy, dict(etiquetas=etiquetas))
render(WD, STILLS)
