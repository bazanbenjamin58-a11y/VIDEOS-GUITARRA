"""408 La guitarra que le robó las efes al violín."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=408, nombre='La guitarra que le robó las efes al violín', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 66),
           texto='¿Por qué algunas guitarras tienen agujeros de violín? Lloyd Loar trabajaba en Gibson, y quería una que se oyera en la orquesta. En mil novecientos veintidós copió al violín: tapa curvada, y dos agujeros en forma de efe. ¡Nació la L cinco! ¿Preferís el redondo o la efe?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "LE ROBÓ LAS EFES", AC, m=40)
    B, mad = (58, 32, 16), (206, 128, 58)
    u = max(P.paso(t, TT, "v", "l", 0.7), P.paso(t, TT, "e", dur=0.7))

    def efe(x, y, s, d, col, ang=0):
        f = P.giro(x, y, s, ang)
        tp.line(P.suave([f(d * 10, -30), f(d * 6, -39), f(d * -3, -36), f(d * -4, -20), f(0, 0), f(d * 4, 20), f(d * 3, 36), f(d * -6, 39), f(d * -10, 30)])[:49], 6 * s, col)
        tp.circle(*f(d * 10, -29), 6 * s, fill=col)
        tp.circle(*f(d * -10, 29), 6 * s, fill=col)
        tp.line([f(-8, 0), f(8, 0)], 4 * s, col)

    def cuerpo(x, y, s, pts, col, borde):
        m = [(x + a * s, y + b * s) for a, b in pts] + [(x - a * s, y + b * s) for a, b in pts[::-1]]
        tp.poly(P.suave(m), fill=col, outline=borde, w=5)
    G = [(14, -92), (56, -84), (66, -50), (50, -18), (72, 22), (86, 58), (66, 96), (24, 106)]
    V = [(10, -76), (42, -72), (50, -46), (34, -26), (32, 4), (52, 26), (54, 58), (18, 72)]
    tp.rect(132, 74, 156, 190, fill=(74, 42, 24), outline=B, w=4)
    cuerpo(144, 244, 1.05, G, mad, B)
    cuerpo(144, 244, 0.94, G, P.lerp3(mad, (238, 176, 92), 0.55), None)
    tp.rect(134, 74, 154, 206, fill=(74, 42, 24))
    r = 30 * (1 - u)
    if r > 2:
        tp.circle(144, 228, r + 5, fill=(240, 214, 160))
        tp.circle(144, 228, r, fill=B)
    tp.rect(356, 78, 372, 190, fill=(50, 30, 20), outline=B, w=3)
    cuerpo(364, 268, 1.0, V, (176, 78, 34), B)
    cuerpo(364, 268, 0.88, V, (204, 104, 50), None)
    tp.rect(357, 80, 371, 246, fill=(50, 30, 20))
    for d in (-1, 1):
        efe(364 + d * 24, 276, 0.72, d, (120, 50, 20))
        x0, y0, x1, y1 = 364 + d * 24, 276, 144 + d * 46, 252
        if u > 0.02:
            efe(x0 + (x1 - x0) * u, y0 + (y1 - y0) * u - 70 * math.sin(math.pi * u), 0.72 + 0.34 * u, d, B, 30 * math.sin(math.pi * u))
    for cx, y in ((144, 292), (364, 292)):
        tp.rect(cx - 22, y, cx + 22, y + 8, fill=B, r=3)
    for i in range(4):
        x = 138 + i * 4
        tp.line([(x, 80), (x, 296)], 1.6, (250, 236, 206))
        x = 359 + i * 3.4
        tp.line([(x, 84), (x, 294)], 1.4, (250, 236, 206))
    tp.poly(P.suave([(136, 296), (152, 296), (158, 334), (130, 334)]), fill=(226, 180, 80), outline=B, w=3)
    if u > 0.9:
        P.notas(tp, t, 226, 300, 210, 110, 3, AC, 0.8)


SPEC = P.spec(
    408, "lacre", "blues", ['LE ROBÓ LOS', 'AGUJEROS A', '¡UN VIOLÍN!'], 'Lloyd', 'violin', '¡DE VIOLÍN!',
    fondos=[(None, 80), ('copio', 142), ('Nacio', 91)],
    poses=[(None, 'señala'), ('violin', 'susto'), ('Lloyd', 'explica'), ('copio', 'explica'), ('Nacio', 'festeja'), ('Preferis', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Lloyd', 'copio', 'LLOYD LOAR QUERÍA', 'MÁS SONIDO'), ('copio', 'Nacio', 'TAPA CURVADA Y', 'DOS EFES'), ('Nacio', 'Preferis', 'GIBSON L-5,', 'AÑO 1922')],
    preg=('Preferis', '¿Redondo', 'o efe?'),
    lado='izq', transicion='fundido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'v': 'violin', 'l': 'trabajaba', 'e': 'copio'})
