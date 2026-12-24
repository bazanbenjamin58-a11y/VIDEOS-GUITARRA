"""332 Aserejé es un rap mal escuchado."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=332, nombre='Aserejé es un rap mal escuchado', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 74),
           texto="¡El estribillo de Aserejé es un rap mal escuchado! En la canción, Diego pide su tema preferido: Rapper's Delight, un clásico de mil novecientos setenta y nueve. Y lo canta como le suena: I said a hip hop, the hippie… ¡aserejé, ja, dejé! ¿Qué canción cantás vos en inventado?")


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "LO QUE ENTENDIÓ DIEGO", AC)
    a = 4 * math.sin(t * 6)
    tp.rect(36, 92 + a * 0.4, 218, 166 + a * 0.4, fill=(48, 44, 62), outline=TINTA, w=4, r=18)
    tp.poly([(70, 164 + a * 0.4), (98, 164 + a * 0.4), (72, 190)], fill=(48, 44, 62))
    tp.text(127, 116 + a * 0.4, "I SAID A", "arialblack", 23, (255, 214, 130))
    tp.text(127, 144 + a * 0.4, "HIP HOP...", "arialblack", 23, (255, 214, 130))
    k = 1 + 0.05 * math.sin(t * 9)
    tp.rect(262, 88 - a, 446, 170 - a, fill=(255, 176, 66), outline=TINTA, w=4, r=18)
    tp.poly([(382, 168 - a), (410, 168 - a), (408, 194)], fill=(255, 176, 66))
    tp.text(354, 129 - a, "¡ASEREJÉ!", "arialblack", 27 * k, (120, 30, 40))
    tp.line([(224, 128), (242, 128)], 7, AC)
    tp.poly([(240, 116), (257, 128), (240, 140)], fill=AC)
    f = t * 5.2
    for i, (x, c, pe) in enumerate(((112, (226, 60, 70), (60, 34, 24)), (240, (255, 196, 40), (30, 22, 20)), (368, (226, 60, 70), (110, 66, 36)))):
        b = 7 * abs(math.sin(f + i * 0.5))
        s = math.sin(f + i * 0.5)
        P.monigote(tp, x + 9 * s, 358 - b, 1.06, c, pelo=pe, brazos=(95 + 60 * s, 95 - 60 * s), boca=0.4 + 0.4 * abs(s), pant=(40, 60, 120))


SPEC = P.spec(
    332, "naranja", "pop", ['ASEREJÉ ES', 'UN RAP MAL', 'ESCUCHADO'], 'En la cancion', 'rap', '¡ES UN RAP!',
    fondos=[(None, 156), ('un clasico', 83), ('Y lo canta', 128)],
    poses=[(None, 'señala'), ('rap', 'susto'), ('En la cancion', 'explica'), ('un clasico', 'explica'), ('Y lo canta', 'festeja'), ('Que cancion', 'señala')],
    dibujo=dibujo,
    tarjetas=[('En la cancion', 'un clasico', 'DIEGO PIDE SU', 'TEMA PREFERIDO'), ('un clasico', 'Y lo canta', "RAPPER'S DELIGHT,", '1979'), ('Y lo canta', 'Que cancion', 'I SAID A HIP HOP =', 'ASEREJÉ')],
    preg=('Que cancion', '¿Qué canción cantás', 'en inventado?'),
    lado='der', transicion='circulo', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
