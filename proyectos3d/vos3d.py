"""Personaje "vos" en 3D (cabezón estilo animado): pelo corto oscuro, remera negra con cuello blanco y rayas,
pantalón beige, Strato crema."""
import sys, math
sys.path.insert(0, "/home/user/videos-guitarra/skill/videos-animados/motores/estilos_3d")
from comun import *

PIEL = "#D49E76"
PELO = "#1E1510"
REMERA = "#18181E"
BLANCO = "#F2F2F2"
BEIGE = "#D8C49A"
CREMA = "#EEE4C0"


def strato(nombre, parent, loc, rot, s=1.0):
    g = vacio(nombre, loc, parent, rot)
    g.scale = (s, s, s)
    mc = M(CREMA, rough=0.25, coat=0.8)
    # cuerpo: dos lóbulos + cintura (plano XZ, espesor en Y)
    for x, z, r in ((0, -0.05, 0.2), (0.02, 0.17, 0.155), (-0.1, 0.27, 0.07), (0.12, 0.25, 0.065)):
        cil(r, 0.07, (x, 0, z), mc, g, rot=(math.pi / 2, 0, 0), verts=40)
    box((0.13, 0.012, 0.22), (0.05, -0.04, 0.02), M("#FAFAF5", rough=0.3), g, bevel=0.02)       # golpeador
    for z in (-0.06, 0.04, 0.13):
        box((0.06, 0.01, 0.014), (0.0, -0.05, z), M(BLANCO, rough=0.4), g)                    # micrófonos
    box((0.07, 0.012, 0.03), (0, -0.05, -0.16), M("#B8B8C0", metal=0.9, rough=0.25), g)       # puente
    for i in range(3):
        cil(0.017, 0.02, (0.13 + i * 0.03, -0.05, -0.12 + i * 0.03), M(BLANCO, rough=0.3), g,
            rot=(math.pi / 2, 0, 0))                                                         # perillas
    box((0.045, 0.03, 0.5), (0, 0, 0.55), M("#D9A35E", rough=0.45), g, bevel=0.01)            # mástil
    for k in range(1, 12):
        box((0.046, 0.032, 0.004), (0, -0.002, 0.32 + k * 0.04), M("#C0C0C8", metal=0.9, rough=0.3), g)
    box((0.07, 0.025, 0.16), (0.015, 0, 0.87), M("#D9A35E", rough=0.45), g, bevel=0.015)       # pala
    for j in range(6):
        x = -0.015 + j * 0.006
        segmento((x, -0.045, -0.16), (x, -0.02, 0.8), 0.0018, M("#DDDDE6", metal=1, rough=0.2), g)
    return g


class Vos:
    def __init__(self, loc=(0, 0, 0), s=1.0, guitarra=True):
        self.root = vacio("vos", loc)
        self.root.scale = (s, s, s)
        R = self.root
        mp = M(PIEL, rough=0.55, sss=0.12)
        mr = M(REMERA, rough=0.7)
        mb = M(BLANCO, rough=0.6)
        mpelo = M(PELO, rough=0.5, coat=0.15)
        self.cuerpo = vacio("vos_cuerpo", (0, 0, 0.58), R)
        C = self.cuerpo
        esfera(0.25, (0, 0, 0.2), mr, C, scale=(1.05, 0.8, 1.25))                     # torso
        toro(0.11, 0.025, (0, -0.015, 0.47), mb, C, rot=(0.15, 0, 0))                 # cuello blanco
        # cintura y pantalón
        cil(0.2, 0.1, (0, 0, -0.04), M(BEIGE, rough=0.75), C, r2=0.23)
        self.piernas = []
        for sx in (-1, 1):
            hp = vacio(f"vos_cadera{sx}", (sx * 0.1, 0, -0.06), C)
            cil(0.085, 0.42, (0, 0, -0.21), M(BEIGE, rough=0.75), hp, verts=20)
            esfera(0.1, (0, -0.05, -0.45), M("#2A2A30", rough=0.4), hp, scale=(0.9, 1.5, 0.6))   # zapatilla
            box((0.09, 0.15, 0.02), (0, -0.05, -0.5), M(BLANCO, rough=0.5), hp, bevel=0.01)       # suela
            self.piernas.append(hp)
        self.brazos = []
        for sx in (-1, 1):
            sh = vacio(f"vos_hombro{sx}", (sx * 0.25, 0, 0.36), C)
            esfera(0.085, (0, 0, -0.08), mr, sh, scale=(1, 1, 1.3))                      # manga
            for z in (-0.06, -0.12):
                toro(0.082, 0.012, (0, 0, z), mb, sh)                                     # rayas blancas
            cil(0.05, 0.24, (0, 0, -0.26), mp, sh, verts=16)
            esfera(0.065, (0, 0, -0.4), mp, sh)
            sh.rotation_euler = (0, -0.2 * sx, 0)
            self.brazos.append(sh)
        # cabeza
        self.cuello = vacio("vos_cuello", (0, 0, 0.48), C)
        H = vacio("vos_cabeza", (0, 0, 0), self.cuello)
        esfera(0.36, (0, 0, 0.33), mp, H, scale=(0.98, 0.95, 1.0))
        for sx in (-1, 1):
            esfera(0.07, (sx * 0.35, 0, 0.3), mp, H, scale=(0.5, 0.8, 1))                 # orejas
        esfera(0.37, (0, 0.05, 0.4), mpelo, H, scale=(1.0, 1.0, 0.86))                   # pelo corto
        for x, z in ((-0.18, 0.58), (-0.05, 0.62), (0.08, 0.61), (0.2, 0.56)):
            esfera(0.1, (x, -0.24, z), mpelo, H, scale=(1.2, 0.7, 0.6))                   # flequillo corto
        self.ojos = vacio("vos_ojos", (0, 0, 0.32), H)
        bl = M("#FFFFFF", rough=0.25, spec=0.6)
        iris = M("#2A1A12", rough=0.15, coat=0.6)
        br = M_emit("#FFFFFF", 3.0)
        for sx in (-1, 1):
            esfera(0.08, (sx * 0.13, -0.3, 0), bl, self.ojos, scale=(0.85, 0.45, 1.1))
            esfera(0.058, (sx * 0.13, -0.335, -0.01), iris, self.ojos, scale=(0.85, 0.35, 1.05))
            esfera(0.018, (sx * 0.13 + 0.02, -0.36, 0.025), br, self.ojos, seg=12, ring=8)
            cil(0.016, 0.1, (sx * 0.13, -0.3, 0.46), mpelo, H, rot=(0, math.pi / 2 + sx * 0.12, 0), verts=8)
        esfera(0.032, (0, -0.355, 0.24), M("#C28660", rough=0.5), H, scale=(1.1, 0.8, 0.9))   # nariz
        self.sonrisa = toro(0.065, 0.014, (0, -0.335, 0.17), M("#6A2A22", rough=0.4), H,
                            rot=(math.pi / 2 - 0.25, 0, 0), arco=0.42, seg=24, seg2=10)
        self.boca_o = esfera(0.04, (0, -0.335, 0.16), M("#6A2A22", rough=0.4), H, scale=(1, 0.5, 1.1))
        self.boca_o.scale = (0.001,) * 3
        self.cabeza = H
        self.guitarra = strato("strato", C, (0.1, -0.27, 0.08), (0, math.radians(-62), 0), 0.95) \
            if guitarra else None

    def pose(self, t, habla=0.0, toca=True, saluda=0.0):
        self.cuerpo.location = (0, 0, 0.58 + 0.008 * math.sin(t * 2.6))
        self.cuerpo.rotation_euler = (0, 0, 0.05 * math.sin(t * 0.8))
        self.cuello.rotation_euler = (0.03 * math.sin(t * 1.3), 0.05 * ruido1(t, 3, 0.7), 0.08 * ruido1(t, 5, 0.5))
        izq, der = self.brazos
        if toca:
            # mano izquierda (del personaje, a la derecha de cámara... usamos sx=-1) en el mástil, derecha rasguea
            izq.rotation_euler = (-0.75, 0.95, 0)
            der.rotation_euler = (-0.85 + 0.15 * math.sin(t * 14), 0.25, 0)
        else:
            izq.rotation_euler = (0.06 * math.sin(t * 2.6), 0.2, 0)
            der.rotation_euler = (0, -0.2 - 2.4 * saluda, 0.3 * saluda * math.sin(t * 9))
        ph = (t + 0.4) % 2.9
        self.ojos.scale = (1, 1, 0.12 if ph < 0.09 else 1)
        a = habla * (0.5 + 0.5 * math.sin(t * 17)) * (0.6 + 0.4 * math.sin(t * 5.3))
        self.boca_o.scale = (1, 1, max(0.001, a)) if a > 0.05 else (0.001,) * 3
        self.sonrisa.scale = (1, 1, 1)
