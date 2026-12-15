"""Prueba 3D: el personaje en un cuarto, tocando y con una tarjeta flotante. Uso: python3 prueba.py [stills|anim]"""
import sys, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vos3d import *
modo = sys.argv[1] if len(sys.argv) > 1 else "stills"
OUT = "/tmp/claude-0/-home-user/69e3fcde-a3a3-5e4a-93f7-8c2410ca1e7c/scratchpad/p3d"
os.makedirs(OUT, exist_ok=True)
NF = 150
SAMP = int(os.environ.get("SAMP", 16)); RES = float(os.environ.get("RES", 1))
sc = reset(NF, samples=SAMP, w=int(1080 * RES), h=int(1920 * RES))
cielo(top="#2A2440", mid="#5A4A6A", bottom="#E8B98A", strength=0.4)
# cuarto
box((6, 6, 0.1), (0, 1, -0.05), M("#9A6A42", rough=0.6))                       # piso de madera
box((6, 0.1, 8), (0, 2.2, 4), M("#C9A27A", rough=0.9))                         # pared
box((0.1, 6, 8), (-2.4, 1, 4), M("#B88E68", rough=0.9))                        # pared lateral
cil(0.9, 0.02, (0.2, 0.2, 0.01), M("#7A3B4A", rough=0.95), verts=48)           # alfombra
box((0.9, 0.35, 0.05), (1.5, 2.0, 1.5), M("#6B4A30"))                          # estante
for i, col in enumerate(("#3A6EA5", "#E8574A", "#F2C230")):
    box((0.08, 0.25, 0.3), (1.2 + i * 0.12, 2.0, 1.68), M(col))                 # libros
# amplificador
box((0.55, 0.35, 0.5), (1.1, 1.2, 0.25), M("#222228", rough=0.6), bevel=0.03)
box((0.45, 0.01, 0.32), (1.1, 1.02, 0.22), M("#3A3A40", rough=0.9))
# luces
luz("AREA", (-1.5, -2.5, 3.2), 500, "#FFE2C0", size=3, rot=(55, 0, -30))
luz("POINT", (1.8, 1.6, 2.6), 120, "#FFB070", size=0.4)
luz("AREA", (1.5, -1, 1.2), 60, "#9FB8FF", size=2, rot=(80, 0, 60))
vos = Vos((0, 0.2, 0))
# tarjeta flotante
card = vacio("card", (0, -0.3, 2.45))
box((1.5, 0.06, 0.5), (0, 0, 0), M("#FFFFFF", rough=0.35), card, bevel=0.08)
box((1.5, 0.04, 0.5), (0.03, 0.05, -0.04), M("#FF006E", rough=0.4), card, bevel=0.08)
bpy.ops.object.text_add(location=(0, -0.04, -0.07))
tx = bpy.context.object
tx.data.body = "¡AHORA EN 3D!"
tx.data.align_x = "CENTER"
tx.data.size = 0.2
tx.data.extrude = 0.01
tx.rotation_euler = (math.pi / 2, 0, 0)
tx.data.materials.append(M("#1B2340", rough=0.4))
tx.parent = card
cam = camara(lens=40, dof=None)


def frame(f):
    t = (f - 1) / FPS
    vos.pose(t, habla=1.0 if 1 < t < 4 else 0.0, toca=t < 2.5, saluda=ramp(t, 3.2, 3.7) if t > 2.5 else 0)
    k = rebote(t, 0.6, 0.45)
    card.scale = (k, k, k) if k > 0.001 else (0.001,) * 3
    card.rotation_euler = (0, 0.04 * math.sin(t * 2), 0.05 * math.sin(t * 1.4))
    a = t * 0.08
    mirar(cam, (math.sin(a) * 1.0 - 0.3, -5.6 + 0.4 * t / 5, 1.75), (0, 0.2, 1.45))


P = Pistas()
P.add(vos.cuerpo, "location", "rotation_euler"); P.add(vos.cuello, "rotation_euler"); P.add(vos.ojos, "scale")
P.add(vos.boca_o, "scale")
for o in vos.brazos + vos.piernas:
    P.add(o, "rotation_euler")
P.add(card, "scale", "rotation_euler"); P.add(cam, "location", "rotation_euler")
P.correr(NF, lambda t: frame(int(round(t * FPS)) + 1))
t0 = time.time()
if modo == "stills":
    for f in [int(x) for x in os.environ.get("CUADROS", "20,100").split(",")]:
        sc.frame_set(f)
        sc.render.filepath = f"{OUT}/s{f}.png"
        bpy.ops.render.render(write_still=True)
        print("cuadro", f, round(time.time() - t0, 1), "s"); t0 = time.time()
else:
    sc.render.filepath = f"{OUT}/f"
    bpy.ops.render.render(animation=True)
    print("total", round(time.time() - t0, 1))
