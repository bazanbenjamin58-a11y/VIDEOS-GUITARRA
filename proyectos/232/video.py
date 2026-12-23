"""232 La canción que investigó el FBI."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=232, nombre='La canción que investigó el FBI', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 60),
           texto='¡El FBI investigó esta canción durante dos años! En Louie Louie no se entiende lo que canta, y en mil novecientos sesenta y cuatro corrió el rumor de que decía groserías. La escucharon rápida, lenta y al derecho. ¿El veredicto? Imposible de entender. ¿Qué tema cantás sin saber la letra?')


def dibujo(tp, w, h, t, ki):
    i = int(t * 0.8) % 3
    P.tit(tp, w, ("NORMAL", "MÁS LENTO", "MÁS RÁPIDO")[i], COLOR)
    P.disco(tp, 162, 224, 122, (226, 70, 60), t, (0.5, 0.18, 1.6)[i])
    x = 170 + 62 * math.sin(t * 1.3)
    y = 214 + 40 * math.cos(t * 1.7)
    q = math.radians(48)
    tp.line([(x + 62 * math.cos(q), y + 62 * math.sin(q)), (x + 126 * math.cos(q), y + 126 * math.sin(q))], 26, (30, 24, 18))
    tp.line([(x + 62 * math.cos(q), y + 62 * math.sin(q)), (x + 124 * math.cos(q), y + 124 * math.sin(q))], 17, (190, 120, 60))
    tp.circle(x, y, 60, fill=(150, 196, 224), outline=(255, 240, 200), w=10)
    tp.text(x, y, "¿?", "arialblack", 44, WHITE)
    f = P.giro(376, 196, 1, 5)
    tp.poly([f(-72, -94), f(-20, -94), f(-8, -78), f(74, -78), f(74, 96), f(-72, 96)], fill=(222, 184, 116), outline=(60, 44, 20), w=5)
    tp.text(*f(0, -44), "CASO", "arialblack", 28, (60, 44, 20))
    for j in range(3):
        tp.line([f(-50, -10 + j * 24), f(50 - j * 16, -10 + j * 24)], 6, (150, 116, 62))
    if (t * 0.8) % 1 > 0.35:
        P.cartel(tp, *f(0, 66), 126, 38, "SECRETO", (222, 184, 116), (200, 36, 30), -8, 24, (200, 36, 30))


SPEC = P.spec(
    232, "oro", "blues", ['EL FBI INVESTIGÓ', 'ESTA CANCIÓN', 'DOS AÑOS'], 'Louie', 'investigo', '¡CASO ABIERTO!',
    fondos=[(None, 117), ('rumor', 107), ('veredicto', 86)],
    poses=[(None, 'señala'), ('investigo', 'susto'), ('Louie', 'explica'), ('rumor', 'explica'), ('veredicto', 'festeja'), ('sin saber', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Louie', 'escucharon', 'LOUIE LOUIE', 'NO SE ENTENDÍA NADA'), ('escucharon', 'veredicto', 'LA ESCUCHARON A', 'TODA VELOCIDAD'), ('veredicto', 'sin saber', 'VEREDICTO: IMPOSIBLE', 'DE ENTENDER')],
    preg=('sin saber', '¿Qué tema cantás', 'sin saber la letra?'),
    lado='izq', transicion='circulo', ambiente='luces', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
