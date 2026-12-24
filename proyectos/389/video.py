"""389 El instrumento que se llama madera."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=389, nombre='El instrumento que se llama madera', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 72),
           texto='¡El laúd se llama, literalmente, la madera! Viene del árabe: al ud. Dicen que es por la tapa, porque otros instrumentos la tenían de cuero. Llegó a España hace más de mil años, y de ahí a toda Europa. ¡Al es la, y ud es madera! ¿Qué nombre le pondrías a tu guitarra?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "AL + UD = LAÚD", AC, m=42)
    cx, cy = 100, 236
    for r, c in ((66, (110, 70, 40)), (58, (226, 180, 116)), (46, (206, 154, 92)), (42, (226, 180, 116)), (31, (206, 154, 92)), (27, (226, 180, 116)), (16, (206, 154, 92)), (12, (226, 180, 116)), (4, (150, 100, 56))):
        tp.circle(cx + (66 - r) * 0.12, cy, r, fill=c)
    k = (t * 0.8) % 1
    for j in range(3):
        on = int(t * 4) % 3 == j
        x = 178 + j * 19
        tp.poly([(x, cy - 13), (x + 16, cy), (x, cy + 13)], fill=AC if on else (214, 176, 130))
    f = P.giro(336, 268, 0.92, 30 + 3 * math.sin(t * 2))
    tp.line([f(0, -60), f(0, -158)], 24, TINTA)
    tp.line([f(0, -60), f(0, -156)], 17, (110, 66, 36))
    tp.poly([f(-10, -154), f(10, -154), f(-44, -196), f(-60, -186)], fill=(110, 66, 36), outline=TINTA, w=3)
    for i in range(4):
        tp.line([f(-18 - i * 9, -172 - i * 5), f(-6 - i * 9, -186 - i * 5)], 4, TINTA)
    tp.poly(P.suave([f(0, -84), f(34, -58), f(62, -6), f(58, 46), f(28, 76), f(0, 82), f(-28, 76), f(-58, 46), f(-62, -6), f(-34, -58)]), fill=(226, 170, 100), outline=TINTA, w=6)
    tp.circle(*f(0, 0), 25, fill=(70, 40, 24), outline=(120, 70, 36), w=4)
    for q in range(6):
        a = q * math.pi / 3
        tp.circle(*f(12 * math.cos(a), 12 * math.sin(a)), 7, outline=(226, 170, 100), w=2)
    tp.poly([f(-28, 48), f(28, 48), f(28, 57), f(-28, 57)], fill=(70, 40, 24))
    for i in range(5):
        a = 2 * math.sin(t * 40 + i)
        tp.line([f(-12 + i * 6 + a * math.sin(math.pi * q / 8), 52 - q * 25) for q in range(9)], 2, (250, 240, 214))
    P.notas(tp, t, 236, 290, 176, 100, 2, AC, 0.8)


SPEC = P.spec(
    389, "lacre", "folk", ['SU NOMBRE', 'SIGNIFICA:', 'LA MADERA'], 'Viene', 'madera', '¡LA MADERA!',
    fondos=[(None, 123), ('Llego', 112), ('Al es', 107)],
    poses=[(None, 'señala'), ('madera', 'susto'), ('Viene', 'explica'), ('Llego', 'explica'), ('Al es', 'festeja'), ('Que nombre', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Viene', 'Llego', 'DEL ÁRABE:', 'AL + UD'), ('Llego', 'Al es', 'DE ESPAÑA A', 'TODA EUROPA'), ('Al es', 'Que nombre', 'AL = LA', 'UD = MADERA')],
    preg=('Que nombre', '¿Qué nombre le', 'pondrías?'),
    lado='izq', transicion='fundido', ambiente='hojas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
