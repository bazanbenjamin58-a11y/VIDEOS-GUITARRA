# 16 Animado 3D: la bodega bajo tierra se mantiene fresca (diorama en corte)
# blender -b -P escena_16.py -- WD [stills=1,50] [samples=24]
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from comun import *
from personajes import Tierna

WD, STILLS, SAMPLES, VZ = args()
NF = VZ["frames"]
sc = reset(NF, SAMPLES)
cielo(top="#1F6FD8", mid="#5FB0FF", bottom="#D8F0FF", strength=1.0, luz=("#CFE3FF", 0.6))
sc.view_settings.exposure = 0.25
sol(energy=4.2, rot=(48, 0, -28), col="#FFF0D6", angle=4)
random.seed(16)

PIEL, VESTIDO = "#F2C29B", "#E8574A"
FY = -3.0                      # plano del corte
ZF = -2.0                      # piso de la bodega (2 m)
ZT = -0.35                     # techo de la bodega
ZB = -6.5                      # fondo del diorama


# ---------- material de capas de suelo ----------
def M_suelo():
    m = bpy.data.materials.new("suelo")
    m.use_nodes = True
    nt = m.node_tree
    p = nt.nodes["Principled BSDF"]
    p.inputs["Roughness"].default_value = 0.9
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(geo.outputs["Position"], sep.inputs[0])
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 1.6
    nz.inputs["Detail"].default_value = 4
    nt.links.new(geo.outputs["Position"], nz.inputs["Vector"])
    mz = nt.nodes.new("ShaderNodeMath")
    mz.operation = "MULTIPLY_ADD"
    mz.inputs[1].default_value = 0.25
    nt.links.new(nz.outputs["Fac"], mz.inputs[0])
    nt.links.new(sep.outputs["Z"], mz.inputs[2])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.interpolation = "CONSTANT"
    mp = nt.nodes.new("ShaderNodeMapRange")
    mp.inputs["From Min"].default_value = ZB
    mp.inputs["From Max"].default_value = 0.5
    nt.links.new(mz.outputs[0], mp.inputs["Value"])
    nt.links.new(mp.outputs[0], ramp.inputs[0])
    capas = [(0.0, "#6B5546"), (0.474, "#8A5E3C"), (0.660, "#A86F43"), (0.817, "#7A4E31"), (0.929, "#5DBB46")]
    els = ramp.color_ramp.elements
    for k, (pos, hx) in enumerate(capas):
        e = els[k] if k < 2 else els.new(pos)
        e.position = pos
        e.color = (*lin(hx), 1)
    vo = nt.nodes.new("ShaderNodeTexVoronoi")
    vo.inputs["Scale"].default_value = 7
    nt.links.new(geo.outputs["Position"], vo.inputs["Vector"])
    r2 = nt.nodes.new("ShaderNodeValToRGB")
    r2.color_ramp.elements[0].position = 0.0
    r2.color_ramp.elements[0].color = (0.82, 0.82, 0.82, 1)
    r2.color_ramp.elements[1].position = 0.6
    r2.color_ramp.elements[1].color = (1, 1, 1, 1)
    nt.links.new(vo.outputs["Distance"], r2.inputs[0])
    mul = nt.nodes.new("ShaderNodeMix")
    mul.data_type = "RGBA"
    mul.blend_type = "MULTIPLY"
    mul.inputs["Factor"].default_value = 1.0
    nt.links.new(ramp.outputs[0], mul.inputs[6])
    nt.links.new(r2.outputs[0], mul.inputs[7])
    nt.links.new(mul.outputs[2], p.inputs["Base Color"])
    return m


SUELO = M_suelo()
PASTO = M("#5DBB46", rough=0.8)


def bloque(x0, x1, y0, y1, z0, z1, m=SUELO, name="tierra"):
    return box((x1 - x0, y1 - y0, z1 - z0), ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), m, name=name)


X0, X1, Y1 = -7.0, 7.0, 10.0
RX0, RX1 = -4.4, -0.6          # bodega en x
SX0, SX1 = -0.6, 2.4           # escalera en x
SY1 = -1.2                     # ancho de la escalera (y de FY a SY1)
RY1 = -0.3                     # fondo de la bodega
# banda delantera con bodega y escalera
for (y0, y1, conesc) in ((FY, SY1, True), (SY1, RY1, False)):
    bloque(X0, RX0, y0, y1, ZB, 0)
    bloque(RX0, RX1, y0, y1, ZB, ZF)
    bloque(RX0, RX1, y0, y1, ZT, 0)
    if conesc:
        bloque(SX0, SX1, y0, y1, ZB, ZF)
        bloque(SX1, X1, y0, y1, ZB, 0)
    else:
        bloque(RX1, X1, y0, y1, ZB, 0)
bloque(X0, X1, RY1, Y1, ZB, 0)
# capa de pasto encima con borde redondeado
for (x0, x1, y0, y1) in ((X0, SX0, FY, Y1), (SX1, X1, FY, Y1), (SX0, SX1, SY1, Y1)):
    box((x1 - x0, y1 - y0, 0.1), ((x0 + x1) / 2, (y0 + y1) / 2, 0.0), PASTO, bevel=0.04)
# extensión delantera (solo para la toma 1, antes del corte)
ext = [bloque(-30, 30, -40, FY, -1.0, 0, m=PASTO, name="ext"),
       box((60, 37, 0.1), (0, -21.5, 0.0), PASTO, name="ext2")]
ext_esc = bloque(SX0, SX1, -6, FY, ZB, 0.05, m=PASTO, name="ext3")
ext.append(ext_esc)

# escalones
NE = 8
madera = M("#B07A45", rough=0.7)
for k in range(NE):
    xa = SX1 - (k + 1) * (SX1 - SX0) / NE
    xb = SX1 - k * (SX1 - SX0) / NE
    ztop = -(k + 1) * (-ZF) / NE
    box((xb - xa, SY1 - FY, ztop - ZF), ((xa + xb) / 2, (FY + SY1) / 2, (ztop + ZF) / 2),
        M("#B9B2A6", rough=0.85), bevel=0.02)
    box((xb - xa + 0.02, SY1 - FY - 0.05, 0.05), ((xa + xb) / 2, (FY + SY1) / 2, ztop), madera, bevel=0.015)


def escalon_z(x):
    if x >= SX1:
        return 0.05
    if x <= SX0:
        return ZF
    k = int((SX1 - x) / ((SX1 - SX0) / NE))
    return -(min(k, NE - 1) + 1) * (-ZF) / NE + 0.05


# ---------- interior de la bodega ----------
ladrillo = bpy.data.materials.new("ladrillo")
ladrillo.use_nodes = True
nt = ladrillo.node_tree
pb = nt.nodes["Principled BSDF"]
br = nt.nodes.new("ShaderNodeTexBrick")
br.inputs["Color1"].default_value = (*lin("#C9B79C"), 1)
br.inputs["Color2"].default_value = (*lin("#B8A285"), 1)
br.inputs["Mortar"].default_value = (*lin("#8C7B66"), 1)
br.inputs["Scale"].default_value = 3.0
br.inputs["Mortar Size"].default_value = 0.02
tc = nt.nodes.new("ShaderNodeTexCoord")
nt.links.new(tc.outputs["Object"], br.inputs["Vector"])
nt.links.new(br.outputs["Color"], pb.inputs["Base Color"])
pb.inputs["Roughness"].default_value = 0.9
box((RX1 - RX0, 0.08, ZT - ZF), ((RX0 + RX1) / 2, RY1 - 0.04, (ZT + ZF) / 2), ladrillo, rot=(0, 0, 0))
box((0.08, RY1 - FY, ZT - ZF), (RX0 + 0.04, (FY + RY1) / 2, (ZT + ZF) / 2), ladrillo)
box((RX1 - RX0, RY1 - FY, 0.06), ((RX0 + RX1) / 2, (FY + RY1) / 2, ZF + 0.03), M("#9C7B58", rough=0.8))
for k in range(5):      # vigas
    x = RX0 + 0.4 + k * (RX1 - RX0 - 0.8) / 4
    box((0.14, RY1 - FY, 0.14), (x, (FY + RY1) / 2, ZT - 0.07), madera, bevel=0.02)
# repisas con frascos
FR = ["#E8574A", "#F2A541", "#7CC36B", "#B65FCF", "#F2D541"]
for j, z in enumerate((ZF + 0.55, ZF + 1.05)):
    box((1.75, 0.32, 0.05), (-3.35, RY1 - 0.2, z), madera, bevel=0.01)
    for i in range(5):
        x = -4.0 + i * 0.33
        c = FR[(i + j * 2) % len(FR)]
        cil(0.1, 0.24, (x, RY1 - 0.2, z + 0.145), M("#DDEFF5", rough=0.05, alpha=0.35), verts=20)
        cil(0.085, 0.19, (x, RY1 - 0.2, z + 0.12), M(c, rough=0.4), verts=20)
        cil(0.105, 0.04, (x, RY1 - 0.2, z + 0.28), M("#C9A227", rough=0.3, metal=0.7), verts=20)
# barriles y canasta de papas
for x, y in ((-1.15, -0.75), (-0.95, -1.35)):
    cil(0.32, 0.7, (x, y, ZF + 0.38), madera, verts=28, r2=0.3, bevel=0.02)
    for z in (0.15, 0.6):
        cil(0.33, 0.05, (x, y, ZF + z + 0.03), M("#555555", metal=0.6, rough=0.4), verts=28)
cajon = box((0.62, 0.42, 0.2), (-2.6, -1.55, ZF + 0.1), madera, bevel=0.02)
cil(0.3, 0.3, (-3.7, -1.0, ZF + 0.15), M("#C9A06A", rough=0.9), verts=24, r2=0.36)
for k in range(7):
    esfera(0.08, (-3.7 + 0.15 * math.cos(k), -1.0 + 0.15 * math.sin(k), ZF + 0.33), M("#B98E5A", rough=0.8))
# luz fresca de la bodega
luz("AREA", (-2.5, -2.0, ZT - 0.15), 60, "#9FD3FF", size=2.5, name="luz_bodega", rot=(0, 0, 0))
luz("POINT", (-1.0, -1.6, -1.0), 25, "#BFE6FF", size=0.5, name="luz_bodega2")
# vaho frío (motas que flotan dentro)
motas = []
for k in range(14):
    o = esfera(random.uniform(0.018, 0.03), (random.uniform(RX0 + 0.3, RX1 - 0.2), random.uniform(-2.6, -0.8),
               random.uniform(ZF + 0.3, ZT - 0.2)), M_emit("#BFE6FF", 0.8), seg=10, ring=6)
    motas.append((o, o.location.copy(), random.uniform(0, 6)))

# ---------- superficie ----------
# entrada: portal de piedra con puerta (mira hacia +x)
piedra = M("#A8A29A", rough=0.85)
PX = SX1 + 0.05
for y in (FY + 0.15, SY1 - 0.15):
    box((0.3, 0.3, 1.9), (PX, y, 0.95), piedra, bevel=0.05)
techo = vacio("techito", (PX - 0.6, (FY + SY1) / 2, 2.0))
for s in (-1, 1):
    box((1.6, 1.3, 0.08), (0, s * 0.0, 0), M("#C0533A", rough=0.6), techo, rot=(0, s * 0.0, 0), bevel=0.02)
box((0.3, 2.1, 0.25), (PX, (FY + SY1) / 2, 1.95), piedra, bevel=0.05)
bisagra = vacio("bisagra", (PX, SY1 - 0.3, 0.05))
puerta = box((0.08, 1.2, 1.75), (0, -0.6, 0.875), madera, bisagra, bevel=0.02)
for z in (0.3, 1.45):
    box((0.1, 1.15, 0.12), (0.02, -0.6, z), M("#8A5A30", rough=0.7), bisagra, bevel=0.01)
esfera(0.05, (0.08, -1.05, 0.9), M("#C9A227", metal=0.8, rough=0.3), bisagra)
# casita y árboles al fondo
casa = vacio("casa", (3.6, 6.2, 0))
box((3.2, 2.6, 2.0), (0, 0, 1.0), M("#F3E2C3", rough=0.8), casa, bevel=0.04)
for s in (-1, 1):
    box((3.6, 1.6, 0.12), (0, s * 0.7, 2.35), M("#C0533A", rough=0.6), casa, rot=(s * 0.62, 0, 0), bevel=0.03)
box((0.7, 0.06, 1.2), (-0.6, -1.32, 0.6), madera, casa, bevel=0.02)
box((0.7, 0.06, 0.6), (0.8, -1.32, 1.2), M("#9AD8FF", rough=0.1), casa, bevel=0.02)


def arbol(x, y, s=1.0):
    t = vacio("arbol", (x, y, 0))
    cil(0.12 * s, 1.2 * s, (0, 0, 0.6 * s), M("#8B5A33", rough=0.8), t, verts=12)
    c = random.choice(["#4FAE3B", "#5DBB46", "#3E9E3A"])
    for k in range(4):
        esfera(random.uniform(0.45, 0.6) * s, (random.uniform(-0.3, 0.3) * s, random.uniform(-0.3, 0.3) * s,
               (1.4 + random.uniform(0, 0.5)) * s), M(c, rough=0.75), t)
    return t


for (x, y, s) in ((-5.2, 3.5, 1.3), (-3.0, 7.5, 1.1), (6.0, 2.5, 1.0), (0.5, 8.5, 1.2), (-6.2, 8.0, 1.0),
                  (6.2, 8.8, 1.1), (-1.0, 4.0, 0.8)):
    arbol(x, y, s)
for k in range(70):
    x, y = random.uniform(X0 + 0.3, X1 - 0.3), random.uniform(FY - 8 if k < 30 else FY + 0.2, Y1 - 0.3)
    if SX0 - 0.3 < x < SX1 + 1.0 and y < SY1 + 0.3:
        continue
    c = random.choice(["#FFFFFF", "#F7D046", "#F28CB8", "#FF8A5C"])
    cil(0.012, 0.18, (x, y, 0.13), M("#3E9E3A"), verts=6)
    esfera(0.055, (x, y, 0.24), M(c, rough=0.6), seg=12, ring=8)
for k in range(28):
    x, y = random.uniform(X0 + 0.3, X1 - 0.3), random.uniform(FY + 0.2, Y1 - 0.3)
    if SX0 - 0.3 < x < SX1 + 1.0 and y < SY1 + 0.5:
        continue
    esfera(random.uniform(0.18, 0.3), (x, y, 0.08), M("#4CAF3E", rough=0.8), scale=(1.2, 1, 0.7))
# piedritas en el corte
for k in range(40):
    x, z = random.uniform(X0 + 0.2, X1 - 0.2), random.uniform(ZB + 0.2, -0.6)
    if RX0 - 0.1 < x < SX1 + 0.1 and z > ZF - 0.1:
        continue
    esfera(random.uniform(0.06, 0.14), (x, FY + 0.02, z), M(random.choice(["#9A948C", "#B5AFA6", "#7E776F"]), rough=0.8),
           scale=(1.3, 0.5, 0.9))
# raíces
for k in range(10):
    x = random.choice([-5.6, -6.0, 5.5, 6.2, 4.6, -5.0])
    z0 = -0.15
    segmento((x, FY + 0.01, z0), (x + random.uniform(-0.5, 0.5), FY + 0.01, z0 - random.uniform(0.4, 1.0)),
             0.025, M("#C59A6A", rough=0.8))
# sol grande con rayos
solg = vacio("solg", (8, 30, 16))
esfera(2.2, (0, 0, 0), M_emit("#FFD54A", 4.0), solg)
rayos = vacio("rayos", (0, 0, 0), solg)
for k in range(12):
    a = k * math.tau / 12
    box((0.5, 0.2, 1.4), (math.cos(a) * 3.2, 0, math.sin(a) * 3.2), M_emit("#FFC23A", 3.0), rayos, rot=(0, -a + math.pi / 2, 0))
# termómetros
def termometro(nombre, loc, col, alto=1.0):
    t = vacio(nombre, loc)
    box((0.26, 0.06, alto + 0.3), (0, 0.04, alto / 2), M("#FFFFFF", rough=0.4), t, bevel=0.04)
    cil(0.05, alto, (0, -0.02, alto / 2 + 0.05), M("#E8F4FA", rough=0.1, alpha=0.6), t, verts=16)
    esfera(0.1, (0, -0.02, -0.02), M(col, rough=0.3, emit=0.4), t)
    liq = vacio(nombre + "_liq", (0, -0.02, 0.0), t)
    cil(0.032, 1.0, (0, 0, 0.5), M(col, rough=0.3, emit=0.4), liq, verts=12)
    for k in range(6):
        box((0.06, 0.02, 0.012), (0.09, -0.0, 0.15 + k * alto / 6), M("#555555"), t, bevel=0)
    t.scale = (0.001,) * 3
    return t, liq


term_a, liq_a = termometro("term_afuera", (-2.2, FY + 0.35, 0.05), "#E53935", 1.1)
term_b, liq_b = termometro("term_bodega", (-1.95, RY1 - 0.12, ZF + 0.62), "#2E88E5", 0.9)
term_b.rotation_euler = (0, 0, 0)
# cota "2 m"
cota = vacio("cota", (-0.35, FY - 0.08, 0))
mc = M_emit("#FFFFFF", 2.0)
cil(0.025, -ZF, (0, 0, ZF / 2), mc, cota, verts=10)
for z in (0, ZF):
    box((0.4, 0.03, 0.04), (0, 0, z), mc, cota, bevel=0)
cil(0.08, 0.16, (0, 0, -0.1), mc, cota, r2=0.0, rot=(math.pi, 0, 0), verts=12)
cil(0.08, 0.16, (0, 0, ZF + 0.1), mc, cota, r2=0.0, verts=12)
cota.scale = (1, 1, 0.001)
# vapor fresco que sale de la puerta
vaho = []
for k in range(30):
    o = esfera(random.uniform(0.12, 0.2), (PX, -2.1, 0.3), M("#E2F5FF", rough=1.0, alpha=0.55, emit=0.5, spec=0.0), seg=16, ring=10)
    o.scale = (0.001,) * 3
    vaho.append((o, k))

# ---------- personaje ----------
nina = Tierna("nina", (6.0, -2.1, 0.05), s=0.95)
cam = camara(lens=32)
P = Pistas()
nina.pistas(P)
P.add(bisagra, "rotation_euler")
P.add(cam, "location", "rotation_euler")
P.add(cota, "scale")
P.add(term_a, "scale")
P.add(term_b, "scale")
P.add(liq_a, "scale")
P.add(liq_b, "scale")
P.add(rayos, "rotation_euler")
for o, k in vaho:
    P.add(o, "location", "scale")
for o, base, ph in motas:
    P.add(o, "location")
for o in ext:
    P.add(o, "hide_render")

T1, T2 = 3.62, 7.75               # cortes
WT = {w.strip("¿?,.").lower(): o for (w, o, d) in reversed(VZ["words"])}


def pos_nina(t):
    """Trayectoria: camina a la puerta, baja la escalera, camina al cajón y se sienta."""
    if t < 2.2:
        u = (t / 2.2) * 0.88 + suave(t / 2.2) * 0.12
        return Vector((3.15, 1.6 - 3.7 * u, 0.05)), 0.0, (3.7 * u) / 0.36 * math.pi, 1.0
    if t < T1:
        return Vector((3.15, -2.1, 0.05)), -math.pi / 2 * ramp(t, 2.2, 2.5), 0, 0.0
    # toma 2: baja de x=2.6 a x=-0.6 en 2.4 s
    if t < T1 + 2.4:
        u = (t - T1) / 2.4
        x = 2.6 - 3.2 * u
        return Vector((x, -2.1, escalon_z(x))), -math.pi / 2, (3.2 * u) / 0.36 * math.pi, 1.0
    if t < T1 + 3.4:
        u = (t - T1 - 2.4) / 1.0
        u = 0.85 * u + 0.15 * suave(u)
        a = Vector((-0.6, -2.1, ZF + 0.05))
        b = Vector((-2.6, -2.05, ZF + 0.05))
        return a.lerp(b, u), -math.pi / 2, 2.0 * u / 0.36 * math.pi, 1.0
    u = suave((t - T1 - 3.4) / 0.55)
    return Vector((-2.6, -2.05 + 0.43 * u, ZF + 0.05)), (-math.pi / 2) * (1 - u), 0, 0.0


def anima(t):
    nina.reposo(t)
    p, rz, fase, k = pos_nina(t)
    nina.root.location = p
    nina.root.rotation_euler = (0, 0, rz)
    if k > 0:
        nina.caminar(fase, k)
    # ---- toma 1: calor ----
    if t < T1:
        for o in ext:
            o.hide_render = False
        if 0.3 < t < 2.2:     # se abanica con la mano derecha
            w = ramp(t, 0.3, 0.55) * (1 - ramp(t, 1.95, 2.2))
            b = nina.brazos[1]
            b.rotation_euler = (lerp(b.rotation_euler[0], -2.0, w), lerp(b.rotation_euler[1], 0.5 + 0.4 * math.sin(t * 17), w), 0)
            nina.cuello.rotation_euler = (0.1 * w, nina.cuello.rotation_euler[1], 0.0)
        nina.gota.scale = (1, 1, 1) if t < 2.9 else (0.001,) * 3
        nina.gota.location = (0.33, -0.26, 0.62 - ((t * 0.3) % 0.22))
        if t > 2.3:             # abre la puerta
            u = ramp(t, 2.3, 2.55) * (1 - ramp(t, 2.95, 3.2))
            nina.brazos[1].rotation_euler = (-1.45 * u, -0.22, 0)
        abre = ramp(t, 2.5, 2.95, suave2)
        bisagra.rotation_euler = (0, 0, -1.75 * abre)
        if t > 2.95:            # alivio: brazos arriba, ojos cerrados, voltea a cámara
            u = ramp(t, 3.0, 3.25)
            nina.root.rotation_euler = (0, 0, lerp(-math.pi / 2, -0.35, ramp(t, 2.95, 3.3)))
            nina.root.location = p + Vector((0, 0, 0.12 * pulso(t, 3.0, 0.3)))
            for sx, b in zip((-1, 1), nina.brazos):
                b.rotation_euler = (0, -0.22 * sx - 1.25 * sx * u + 0.15 * math.sin(t * 11 + sx) * u, 0)
            nina.cuello.rotation_euler = (-0.18 * u, 0.1 * math.sin(t * 6) * u, 0)
            nina.ojos.scale = (1, 1, 1 - 0.85 * u)
            nina.sonrisa.scale = (1 + 0.3 * u, 1, 1 + 0.4 * u)
        for o, k2 in vaho:
            t0 = 2.6 + k2 * 0.03
            u = clamp((t - t0) / 1.2)
            if u <= 0 or u >= 1:
                o.scale = (0.001,) * 3
            else:
                s_ = (0.5 + 1.6 * u) * math.sin(math.pi * min(1, u * 1.3 + 0.15))
                o.scale = (s_ * 1.2, s_, s_ * 0.75)
                o.location = (PX + 0.15 + 1.7 * u, -2.1 + ((k2 % 7) - 3) * 0.16 * (0.4 + u),
                              0.15 + 0.12 * (k2 % 4) + 0.15 * math.sin(k2 + u * 3))
        # cámara: de frente mientras camina hacia nosotros, luego de perfil con la puerta
        cam_y = p.y - 3.5 if t < 2.2 else -5.6
        a_pos = Vector((3.55, cam_y, 1.1))
        a_look = Vector((3.15, p.y, 0.85))
        b_pos, b_look = Vector((3.45, -6.3, 1.3)), Vector((2.8, -2.0, 0.85))
        u = ramp(t, 2.0, 2.9)
        mirar(cam, a_pos.lerp(b_pos, u), a_look.lerp(b_look, u))
    else:
        for o in ext:
            o.hide_render = True
        bisagra.rotation_euler = (0, 0, -1.75)
        nina.gota.scale = (0.001,) * 3
        for o, k2 in vaho:
            o.scale = (0.001,) * 3
        # cámara: grúa que baja y se aleja para mostrar el corte, luego se acerca a la bodega
        u = ramp(t, T1, 6.4, suave2)
        a_pos, a_look = Vector((3.8, -7.6, 0.7)), Vector((1.9, -2.1, 0.1))
        b_pos, b_look = Vector((-1.7, -11.2, -0.5)), Vector((-1.6, -2.0, -0.9))
        c_pos, c_look = Vector((-2.3, -7.2, -0.6)), Vector((-2.45, -1.6, -0.85))
        if t < 6.4:
            pc, lk = a_pos.lerp(b_pos, u), a_look.lerp(b_look, u)
        else:
            v = ramp(t, 7.1, 10.6, suave)
            pc, lk = b_pos.lerp(c_pos, v), b_look.lerp(c_look, v)
        mirar(cam, pc, lk)
        # se sienta y disfruta
        if t > T1 + 3.4:
            u = ramp(t, T1 + 3.4, T1 + 3.9)
            nina.cuerpo.location = (0, 0, 0.30 - 0.05 * u + 0.008 * math.sin(t * 2.6))
            for sx, pg in zip((-1, 1), nina.piernas):
                pg.rotation_euler = (-1.35 * u, 0, 0)
            # vaivén feliz
            if t > 8.6:
                w = ramp(t, 8.6, 8.9)
                nina.cuerpo.rotation_euler = (0, 0.08 * w * math.sin((t - 8.6) * 6), 0)
                nina.cuello.rotation_euler = (-0.15 * w, 0.12 * w * math.sin((t - 8.6) * 6), 0)
                nina.ojos.scale = (1, 1, 1 - 0.85 * w)
                nina.sonrisa.scale = (1 + 0.35 * w, 1, 1 + 0.5 * w)
                for sx, b in zip((-1, 1), nina.brazos):
                    b.rotation_euler = (-0.5 * w, -0.22 * sx - 0.9 * sx * w, 0)
    # cota y termómetros
    cota.scale = (1, 1, max(0.001, ramp(t, WT["dos"] - 0.1, WT["dos"] + 0.5)))
    for tm, t0 in ((term_a, WT["cambia"] - 0.3), (term_b, WT["cambia"] - 0.1)):
        s = rebote(t, t0, 0.45)
        tm.scale = (max(0.001, s),) * 3
    # afuera sube y baja mucho, en la bodega casi no cambia
    ta = max(0, t - WT["cambia"])
    liq_a.scale = (1, 1, max(0.05, 0.55 + 0.38 * math.sin(ta * 3.2)))
    liq_b.scale = (1, 1, max(0.05, 0.36 + 0.025 * math.sin(ta * 3.2)))
    rayos.rotation_euler = (0, t * 0.4, 0)
    for o, base, ph in motas:
        o.location = base + Vector((0.15 * math.sin(t * 0.8 + ph), 0.1 * math.cos(t * 0.6 + ph), 0.12 * math.sin(t * 0.5 + ph)))


for k in range(7):
    sfx(0.1 + k * 0.33, "paso", 0.5)
sfx(2.5, "puerta", 0.8)
sfx(2.65, "aire", 0.9)
sfx(3.05, "brillo", 0.6)
for k in range(8):
    sfx(T1 + 0.05 + k * 0.3, "paso", 0.55)
sfx(WT["dos"] - 0.1, "whoosh", 0.6)
sfx(WT["cambia"] - 0.3, "pop", 0.8)
sfx(WT["cambia"] - 0.1, "pop", 0.8)
sfx(8.6, "ok", 0.6)

proy = P.correr(NF, anima, proyectar=lambda t: {"cota": (-0.35, FY - 0.08, ZF / 2),
                                                "ta": (-2.2, FY + 0.3, 1.55), "tb": (-1.95, RY1 - 0.15, ZF + 1.62)})
etiquetas = [
    dict(t0=WT["dos"] + 0.1, t1=T1 + 4.1, punto="cota", texto="2 m", size=70, dx=-95, bg=(255, 255, 255), fg=(40, 40, 40)),
    dict(t0=WT["cambia"], t1=NF / 30, punto="ta", texto="Afuera", size=50, dy=-40, bg=(229, 57, 53), fg=(255, 255, 255)),
    dict(t0=WT["cambia"] + 0.2, t1=NF / 30, punto="tb", texto="Bodega", size=50, dy=-40, bg=(46, 136, 229), fg=(255, 255, 255)),
]
guardar(WD, proy, dict(etiquetas=etiquetas))
render(WD, STILLS)
