"""304 La melodía que tenía dueño."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=304, nombre='La melodía que tenía dueño', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 66),
           texto='¡Paul Simon creyó que esta melodía no tenía dueño! Le dijeron que era música tradicional de los Andes. Pero El Cóndor Pasa la escribió Daniel Alomía Robles, un compositor peruano, para una obra de mil novecientos trece. El hijo reclamó, ¡y ganó! ¿La sacaste alguna vez en guitarra?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "EL CÓNDOR PASA", AC, m=38)
    tp.circle(382, 128, 34, fill=(255, 208, 92))
    for pts, c in ((((46, 330), (150, 178), (252, 330)), (120, 170, 176)), (((190, 330), (312, 160), (440, 330)), (92, 146, 156)), (((46, 330), (92, 262), (170, 330)), (70, 122, 132))):
        tp.poly(pts, fill=c)
    tp.poly([(150, 178), (124, 216), (140, 210), (152, 222), (164, 208), (178, 218)], fill=WHITE)
    tp.poly([(312, 160), (276, 210), (296, 202), (312, 216), (328, 200), (350, 210)], fill=WHITE)
    tp.rect(46, 326, 450, 352, fill=(122, 172, 88), r=6)
    x = 240 + 118 * math.sin(t * 0.8)
    y = 142 + 16 * math.sin(t * 1.7)
    a = math.sin(t * 5)
    for s in (-1, 1):
        ala = [(x, y - 8), (x + s * 52, y - 20 - 26 * a), (x + s * 104, y - 8 - 44 * a)]
        for i in range(5):
            ala += [(x + s * (112 - i * 9), y + 4 + i * 5 - 40 * a + i * 6 * a), (x + s * (99 - i * 9), y + 2 + i * 4 - 36 * a + i * 6 * a)]
        ala += [(x + s * 30, y + 20), (x, y + 14)]
        tp.poly(ala, fill=(30, 32, 40))
        tp.line([(x + s * 22, y + 4 - 6 * a), (x + s * 66, y + 1 - 24 * a)], 7, (226, 228, 234))
    tp.ellipse(x - 14, y - 16, x + 14, y + 34, fill=(30, 32, 40))
    tp.poly([(x - 12, y + 26), (x + 12, y + 26), (x + 16, y + 50), (x - 16, y + 50)], fill=(30, 32, 40))
    tp.circle(x, y - 26, 9, fill=(206, 96, 84), outline=(30, 32, 40), w=3)
    tp.ellipse(x - 15, y - 23, x + 15, y - 7, fill=(236, 238, 244), outline=(30, 32, 40), w=3)
    P.notas(tp, t, 70, 420, 312, 236, 4, AC, 0.6)


SPEC = P.spec(
    304, "turquesa", "folk", ['CREYÓ QUE ESTA', 'MELODÍA NO', 'TENÍA DUEÑO'], 'Le dijeron', 'dueno', '¡TENÍA DUEÑO!',
    fondos=[(None, 79), ('Pero', 98), ('El hijo', 133)],
    poses=[(None, 'señala'), ('dueno', 'susto'), ('Le dijeron', 'explica'), ('Pero', 'explica'), ('gano', 'festeja'), ('La sacaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Le dijeron', 'Pero', 'PARECÍA', 'TRADICIONAL'), ('Pero', 'El hijo', 'ALOMÍA ROBLES,', 'PERÚ, 1913'), ('El hijo', 'La sacaste', 'EL HIJO RECLAMÓ', 'Y GANÓ')],
    preg=('La sacaste', '¿La sacaste', 'en guitarra?'),
    lado='izq', transicion='barrido', ambiente='hojas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
