# Personajes: niña tierna de cabeza grande (estilo animado 3D) y muñeco de bloques (avatar / cubos)
import math
from comun import esfera, cil, box, toro, vacio, M, M_emit, M_pix, ruido1, Vector
import numpy as np


class Tierna:
    """Niña cabezona con sombrero de palma. Mira hacia -Y. Partes con pivotes para caminar y gesticular."""

    def __init__(self, nombre="nina", loc=(0, 0, 0), s=1.0, piel="#F2C29B", vestido="#E8574A",
                 pelo="#3B2417", zapato="#5B3A2A", sombrero=True, peinado="chongos", gorra=None,
                 delantal="#F6E7C8"):
        self.root = vacio(nombre, loc)
        self.root.scale = (s, s, s)
        R = self.root
        mp = M(piel, rough=0.55, sss=0.15)
        mv = M(vestido, rough=0.6)
        mpelo = M(pelo, rough=0.45, coat=0.2)
        self.cuerpo = vacio(nombre + "_cuerpo", (0, 0, 0.30), R)
        C = self.cuerpo
        esfera(0.27, (0, 0, 0.2), mv, C, scale=(1, 0.88, 1.12))            # torso / vestido
        cil(0.3, 0.16, (0, 0, 0.04), mv, C, r2=0.25)                       # falda
        box((0.28, 0.02, 0.2), (0, -0.235, 0.18), M(delantal, rough=0.7), C, bevel=0.03)   # delantal
        for sx in (-1, 1):
            esfera(0.025, (sx * 0.06, -0.25, 0.3), M("#F2C230", rough=0.3), C)            # botones
        # piernas
        self.piernas = []
        for sx in (-1, 1):
            hp = vacio(nombre + f"_cadera{sx}", (sx * 0.11, 0, 0.02), C)
            cil(0.07, 0.24, (0, 0, -0.12), mp, hp, verts=20)
            esfera(0.1, (0, -0.05, -0.27), M(zapato, rough=0.4, coat=0.3), hp, scale=(0.95, 1.4, 0.7))
            self.piernas.append(hp)
        # brazos
        self.brazos = []
        for sx in (-1, 1):
            sh = vacio(nombre + f"_hombro{sx}", (sx * 0.25, 0, 0.33), C)
            esfera(0.075, (0, 0, -0.13), mv, sh, scale=(1, 1, 1.5))           # manga
            cil(0.055, 0.16, (0, 0, -0.24), mp, sh, verts=16)
            esfera(0.075, (0, 0, -0.34), mp, sh)                              # mano
            sh.rotation_euler = (0, -0.22 * sx, 0)
            self.brazos.append(sh)
        # cabeza
        self.cuello = vacio(nombre + "_cuello", (0, 0, 0.44), C)
        H = vacio(nombre + "_cabeza", (0, 0, 0), self.cuello)
        self.cabeza = H
        esfera(0.42, (0, 0, 0.36), mp, H, scale=(1.04, 0.96, 0.95))
        esfera(0.435, (0, 0.07, 0.42), mpelo, H, scale=(1.05, 1.0, 0.94))     # pelo
        for k, (x, z) in enumerate(((-0.2, 0.62), (-0.05, 0.66), (0.1, 0.65), (0.23, 0.6)) if not gorra else ()):
            esfera(0.13, (x, -0.27, z), mpelo, H, scale=(1.2, 0.8, 0.7))      # fleco
        if peinado == "chongos":
            for sx in (-1, 1):
                esfera(0.15, (sx * 0.43, 0.12, 0.3), mpelo, H)                     # chongos
                toro(0.06, 0.025, (sx * 0.36, 0.08, 0.38), M("#F2C230", rough=0.4), H, rot=(0, math.pi / 2, 0))
        if gorra:
            mg = M(gorra, rough=0.5)
            esfera(0.445, (0, 0.05, 0.45), mg, H, scale=(1.03, 1.0, 0.85))
            cil(0.3, 0.03, (0, -0.42, 0.6), mg, H, verts=32, rot=(0.25, 0, 0)).scale = (1.0, 0.75, 1.0)
            esfera(0.05, (0, 0.05, 0.83), mg, H)
        # ojos
        self.ojos = vacio(nombre + "_ojos", (0, 0, 0.33), H)
        blanco = M("#FFFFFF", rough=0.25, spec=0.6)
        iris = M("#2A1A12", rough=0.15, coat=0.6)
        brillo = M_emit("#FFFFFF", 3.0)
        for sx in (-1, 1):
            esfera(0.105, (sx * 0.155, -0.345, 0), blanco, self.ojos, scale=(0.85, 0.45, 1.15))
            esfera(0.08, (sx * 0.155, -0.385, -0.01), iris, self.ojos, scale=(0.85, 0.35, 1.1))
            esfera(0.026, (sx * 0.155 + 0.025, -0.415, 0.035), brillo, self.ojos, seg=12, ring=8)
            esfera(0.012, (sx * 0.155 - 0.02, -0.415, -0.035), brillo, self.ojos, seg=10, ring=6)
            # cejas
            cil(0.016, 0.1, (sx * 0.16, -0.335, 0.5), mpelo, H, rot=(0, math.pi / 2 + sx * 0.2, 0), verts=8)
            esfera(0.07, (sx * 0.27, -0.33, 0.2), M("#F28C8C", rough=0.7), H, scale=(1.2, 0.35, 0.75))   # cachetes
        esfera(0.035, (0, -0.405, 0.25), M("#E9A27E", rough=0.5), H, scale=(1.2, 0.8, 0.9))           # nariz
        self.sonrisa = toro(0.07, 0.016, (0, -0.39, 0.18), M("#7A2E25", rough=0.4), H, rot=(math.pi / 2 - 0.25, 0, 0),
                            arco=0.42, seg=24, seg2=10)
        self.boca_o = esfera(0.045, (0, -0.39, 0.17), M("#7A2E25", rough=0.4), H, scale=(1, 0.5, 1.1))
        self.boca_o.scale = (0.001, 0.001, 0.001)
        if sombrero:
            paja = M("#E9C46A", rough=0.75)
            cil(0.66, 0.035, (0, 0.03, 0.74), paja, H, verts=48, rot=(-0.12, 0, 0))
            cil(0.33, 0.22, (0, 0.04, 0.84), paja, H, verts=40, r2=0.29, rot=(-0.12, 0, 0))
            cil(0.335, 0.06, (0, 0.035, 0.77), M("#E8574A", rough=0.5), H, verts=40, rot=(-0.12, 0, 0))
        self.gota = esfera(0.05, (0.38, -0.3, 0.5), M("#9AD8FF", rough=0.05, coat=1.0), H, scale=(0.8, 0.8, 1.2))
        self.gota.scale = (0.001,) * 3

    def pistas(self, P):
        P.add(self.root, "location", "rotation_euler")
        P.add(self.cuerpo, "location", "rotation_euler")
        P.add(self.cuello, "rotation_euler")
        P.add(self.ojos, "scale")
        P.add(self.sonrisa, "scale")
        P.add(self.boca_o, "scale")
        P.add(self.gota, "location", "scale")
        for o in self.piernas + self.brazos:
            P.add(o, "rotation_euler")

    def reposo(self, t):
        """Pose base con respiración y parpadeo."""
        self.cuerpo.location = (0, 0, 0.30 + 0.008 * math.sin(t * 2.6))
        self.cuerpo.rotation_euler = (0, 0, 0)
        self.cuello.rotation_euler = (0.03 * math.sin(t * 1.3), 0.04 * ruido1(t, 3, 0.7), 0.05 * ruido1(t, 5, 0.5))
        for sx, b in zip((-1, 1), self.brazos):
            b.rotation_euler = (0.06 * math.sin(t * 2.6 + sx), -0.22 * sx - 0.03 * math.sin(t * 2.6), 0)
        for p in self.piernas:
            p.rotation_euler = (0, 0, 0)
        # parpadeo cada ~2.7 s
        ph = (t + 0.4) % 2.7
        self.ojos.scale = (1, 1, 0.12 if ph < 0.09 else 1)
        self.sonrisa.scale = (1, 1, 1)
        self.boca_o.scale = (0.001,) * 3

    def caminar(self, fase, k=1.0):
        """fase en radianes (un paso = pi). k = intensidad."""
        s = math.sin(fase)
        for sx, p in zip((-1, 1), self.piernas):
            p.rotation_euler = (0.55 * k * s * sx, 0, 0)
        for sx, b in zip((-1, 1), self.brazos):
            b.rotation_euler = (-0.6 * k * s * sx, -0.22 * sx, 0)
        self.cuerpo.location = (0, 0, 0.30 + k * 0.035 * abs(math.cos(fase)))
        self.cuerpo.rotation_euler = (0.06 * k, 0, 0.07 * k * s)
        r = self.cuello.rotation_euler
        self.cuello.rotation_euler = (r[0] - 0.04 * k, r[1], r[2] - 0.05 * k * s)


def pix_cara(base, ojos="#1C1C2A", boca="#7A2E25", n=8, estilo="feliz", pelo=None):
    """Cara pixelada 8x8 para muñecos de bloques."""
    b = np.array([int(base.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)], np.float32)
    a = np.tile(b, (n, n, 1))
    oj = np.array([int(ojos.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)], np.float32)
    bo = np.array([int(boca.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)], np.float32)
    if pelo:
        pc = np.array([int(pelo.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)], np.float32)
        a[0:2, :] = pc
        a[2, 0] = pc
        a[2, 7] = pc
    a[3:5, 1:3] = (255, 255, 255)
    a[3:5, 5:7] = (255, 255, 255)
    a[4, 2] = oj
    a[4, 5] = oj
    a[3, 2] = oj
    a[3, 5] = oj
    if estilo == "feliz":
        a[6, 2:6] = bo
        a[5, 2] = bo
        a[5, 5] = bo
    elif estilo == "o":
        a[5:7, 3:5] = bo
    else:
        a[6, 2:6] = bo
    return a


class Bloque:
    """Muñeco de bloques (cabeza cúbica, torso, brazos y piernas rectangulares). Mira hacia -Y.
    tamaño de referencia: alto 2 unidades * s."""

    def __init__(self, nombre="bloque", loc=(0, 0, 0), s=1.0, piel="#F0B98A", camisa="#2F8CF0",
                 pantalon="#2B3A8C", zapato="#3A2A20", pelo="#5A3A1E", cara_mat=None, plastico=True,
                 pix=False, bevel=0.03):
        rough = 0.32 if plastico else 0.85
        coat = 0.4 if plastico else 0.0
        self.root = vacio(nombre, loc)
        self.root.scale = (s, s, s)
        R = self.root

        def mat(c):
            if isinstance(c, str):
                return M(c, rough=rough, coat=coat)
            return c
        self.cuerpo = vacio(nombre + "_cuerpo", (0, 0, 0.75), R)
        C = self.cuerpo
        box((0.5, 0.28, 0.72), (0, 0, 0.36), mat(camisa), C, bevel=bevel)
        self.piernas = []
        for sx in (-1, 1):
            hp = vacio(nombre + f"_cadera{sx}", (sx * 0.125, 0, 0.0), C)
            box((0.24, 0.26, 0.62), (0, 0, -0.31), mat(pantalon), hp, bevel=bevel)
            box((0.25, 0.28, 0.13), (0, -0.01, -0.69), mat(zapato), hp, bevel=bevel)
            self.piernas.append(hp)
        self.brazos = []
        for sx in (-1, 1):
            sh = vacio(nombre + f"_hombro{sx}", (sx * 0.37, 0, 0.64), C)
            box((0.22, 0.24, 0.3), (0, 0, -0.08), mat(camisa), sh, bevel=bevel)
            box((0.2, 0.22, 0.42), (0, 0, -0.43), mat(piel), sh, bevel=bevel)
            self.brazos.append(sh)
        self.cuello = vacio(nombre + "_cuello", (0, 0, 0.72), C)
        H = vacio(nombre + "_cabeza", (0, 0, 0), self.cuello)
        self.cabeza = H
        cab = box((0.5, 0.5, 0.5), (0, 0, 0.27), mat(piel), H, bevel=bevel)
        self.cara = None
        if cara_mat is not None:
            # placa con la cara pixelada en el frente
            self.cara = box((0.46, 0.01, 0.46), (0, -0.252, 0.27), cara_mat, H, bevel=0)
            uv_frente(self.cara)
        if pelo:
            box((0.54, 0.54, 0.14), (0, 0.0, 0.51), mat(pelo), H, bevel=bevel)
            box((0.54, 0.16, 0.36), (0, 0.2, 0.37), mat(pelo), H, bevel=bevel)

    def pistas(self, P):
        P.add(self.root, "location", "rotation_euler")
        P.add(self.cuerpo, "location", "rotation_euler")
        P.add(self.cuello, "rotation_euler")
        for o in self.piernas + self.brazos:
            P.add(o, "rotation_euler")

    def reposo(self, t):
        self.cuerpo.location = (0, 0, 0.75 + 0.006 * math.sin(t * 2.4))
        self.cuerpo.rotation_euler = (0, 0, 0)
        self.cuello.rotation_euler = (0.03 * math.sin(t * 1.2), 0, 0.06 * ruido1(t, 2, 0.5))
        for sx, b in zip((-1, 1), self.brazos):
            b.rotation_euler = (0.05 * math.sin(t * 2.4 + sx), -0.05 * sx, 0)
        for p in self.piernas:
            p.rotation_euler = (0, 0, 0)

    def caminar(self, fase, k=1.0):
        s = math.sin(fase)
        for sx, p in zip((-1, 1), self.piernas):
            p.rotation_euler = (0.6 * k * s * sx, 0, 0)
        for sx, b in zip((-1, 1), self.brazos):
            b.rotation_euler = (-0.65 * k * s * sx, -0.05 * sx, 0)
        self.cuerpo.location = (0, 0, 0.75 + k * 0.04 * abs(math.cos(fase)))
        self.cuerpo.rotation_euler = (0, 0, 0.05 * k * s)


def uv_frente(o):
    """UV de una placa: la cara -Y ocupa todo el 0..1 (las demás también, da igual)."""
    me = o.data
    if not me.uv_layers:
        me.uv_layers.new(name="UVMap")
    uv = me.uv_layers[0]
    for poly in me.polygons:
        for li in poly.loop_indices:
            v = me.vertices[me.loops[li].vertex_index].co
            n = poly.normal
            if abs(n.y) > 0.5:
                u = (v.x / 0.46 + 0.5) if n.y < 0 else (0.5 - v.x / 0.46)
                uv.data[li].uv = (u, v.z / 0.46 + 0.5)
            else:
                uv.data[li].uv = (0.5, 0.5)
