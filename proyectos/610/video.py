"""610 Se enteró en el estreno."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=610, nombre='Se enteró en el estreno', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 70),
           texto='¡A este compositor le borraron toda la música, y se enteró en el estreno! Stanley Kubrick le había encargado la banda sonora de Dos mil uno, odisea del espacio. Pero para montar la película había puesto discos de música clásica, y se enamoró de ellos. Por eso las naves bailan El Danubio azul. ¿Qué película te marcó por su música?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("d", "n"), 2.3)
    B = (12, 20, 40)
    P.tit(tp, w, ("LA MÚSICA DE NORTH", "¡GANARON LOS DISCOS!", "VALS EN EL ESPACIO")[k], AC, m=44)
    s = math.sin(t * 2)
    if k == 0:
        for f_ in range(3):
            y = 184 + f_ * 57
            tp.rect(46, y - 25, 434, y + 25, fill=(236, 246, 252), outline=(110, 220, 250), w=4, r=4)
            for i in range(5):
                tp.line([(56, y - 14 + i * 7), (424, y - 14 + i * 7)], 2, (120, 140, 170))
            for i in range(9):
                u = (i / 9 + t * 0.05) % 1
                P.nota(tp, 66 + 336 * u, y + 11 + 6 * math.sin(i * 1.9 + f_), 0.5, (30, 60, 110))
        tp.rect(150, 90, 330, 142, fill=(30, 60, 100), outline=(110, 220, 250), w=5, r=8)
        tp.text(240, 116, "40 MINUTOS", "arialblack", 23, WHITE)
        tp.text(240, 347, "¡LISTOS PARA LA PELÍCULA!", "arialblack", 19, (255, 214, 90))
    elif k == 1:
        P.disco(tp, 152, 196, 88, (70, 130, 230), t, vueltas=0.5)
        tp.rect(262, 104, 430, 288, fill=(70, 130, 230), outline=WHITE, w=5, r=4)
        for i in range(4):
            tp.line(P.suave([(266, 160 + i * 28 + 5 * math.sin(t * 2 + i)), (304, 148 + i * 28), (346, 168 + i * 28), (388, 150 + i * 28), (426, 162 + i * 28)])[:-6], 6, (170, 214, 255))
        tp.text(346, 130, "EL DANUBIO", "arialblack", 21, WHITE)
        tp.text(346, 268, "AZUL", "arialblack", 28, WHITE)
        y = 330
        tp.rect(110, y - 24, 370, y + 24, fill=(40, 56, 84), outline=(120, 140, 170), w=4, r=6)
        tp.text(222, y, "MÚSICA DE NORTH", "arialblack", 17, (150, 170, 200))
        tp.line([(118, y), (326, y)], 6, (255, 80, 90))
        tp.text(348, y, "✗", "arialblack", 34, (255, 80, 90))
    else:
        for i in range(22):
            tp.circle(46 + (i * 97) % 390, 92 + (i * 53) % 260, 1.6 + 1.4 * abs(math.sin(t * 2 + i)), fill=(230, 240, 255))
        tp.circle(102, 296, 60, fill=(60, 130, 220), outline=(150, 210, 255), w=4)
        tp.poly(P.suave([(66, 270), (98, 258), (126, 280), (104, 306), (72, 300)]), fill=(90, 190, 130))
        a = t * 26
        z = P.giro(312, 190, 1, a)
        for r, c in ((88, (214, 224, 240)), (70, (14, 22, 44))):
            tp.circle(312, 190, r, fill=c, outline=(120, 220, 250), w=4)
        for i in range(4):
            tp.line([z(16 * math.cos(i * math.pi / 2), 16 * math.sin(i * math.pi / 2)), z(74 * math.cos(i * math.pi / 2), 74 * math.sin(i * math.pi / 2))], 13, (214, 224, 240))
        for i in range(12):
            tp.circle(*z(79 * math.cos(i * math.pi / 6), 79 * math.sin(i * math.pi / 6)), 4, fill=(255, 214, 90) if i % 2 else (80, 190, 240))
        tp.circle(312, 190, 24, fill=(214, 224, 240), outline=(120, 220, 250), w=4)
        u = (t * 0.16) % 1
        q = P.giro(160 + 106 * u, 250 - 44 * u, 0.9, -24 + 5 * s)
        tp.poly([q(56, 0), q(20, -12), q(-40, -14), q(-54, -34), q(-60, 0), q(-54, 14), q(20, 12)], fill=WHITE, outline=(120, 220, 250), w=4)
        for i in range(4):
            tp.circle(*q(18 - i * 14, -2), 3.4, fill=(40, 90, 160))
        P.notas(tp, t, 60, 200, 124, 210, 4, (255, 214, 90), 0.9)


SPEC = P.spec(
    610, "cian", "epica", ['LE BORRARON', 'TODA LA MÚSICA', '¡Y NADIE AVISÓ!'], 'Kubrick', 'estreno', '¿¡Y MI MÚSICA!?',
    fondos=[(None, 104), ('montar', 87), ('las naves', 78)],
    poses=[(None, 'señala'), ('estreno', 'susto'), ('Kubrick', 'explica'), ('montar', 'explica'), ('las naves', 'festeja'), ('Que pelicula', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Kubrick', 'montar', 'ALEX NORTH', 'COMPUSO TODO'), ('montar', 'las naves', 'KUBRICK SE QUEDÓ', 'CON LOS DISCOS'), ('las naves', 'Que pelicula', 'EL VALS DE', 'LAS NAVES')],
    preg=('Que pelicula', '¿Qué película', 'te marcó?'),
    lado='izq', transicion='fundido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'d': 'habia puesto', 'n': 'las naves'})
