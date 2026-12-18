"""colores y dibujos compartidos por la serie Navidad / Biblia (#62 en adelante)."""
import math
import comun
from comun import WHITE

TINTA = (70, 40, 20)
DORADO = (214, 160, 60)
TERRA = (180, 80, 40)
MADERA = (150, 95, 50)
ROJO_N = (200, 40, 50)
VERDE_N = (40, 130, 70)
CIELO = (40, 60, 120)
TEMA = dict(barra=(95, 52, 25), num=DORADO, num_txt=(50, 25, 10), gancho_borde=(70, 38, 18), card=(242, 228, 196),
            borde=(120, 75, 35), tinta=TINTA, estilo="pergamino", acento=TERRA)
TEMA_N = dict(TEMA, acento=ROJO_N, num=ROJO_N, num_txt=WHITE)
SUB = dict(comun.SUB, hi=(255, 196, 90), stroke_col=(60, 30, 12), shadow=(60, 30, 12))
SUB_N = dict(SUB, hi=(255, 120, 110))


def estrella(tp, cx, cy, r, col):
    pts = []
    for j in range(10):
        a = -math.pi / 2 + j * math.pi / 5
        rr = r if j % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    tp.poly(pts, fill=col)


def notas(tp, x, y, t, col, n=3, size=52, dx=60, dy=70):
    for j in range(n):
        a = (t * 1.2 + j / n) % 1
        tp.text(x + dx * a + j * 14, y - dy * a, "♪", "arialblack", size, col)
