"""262 El instrumento que se toca sin tocarlo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=262, nombre='El instrumento que se toca sin tocarlo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 66),
           texto='¡Este instrumento se toca sin tocarlo! Se llama theremin, y lo inventó un ruso hace más de cien años. Una mano, cerca de la antena, maneja la nota, y la otra, el volumen. Neil Armstrong llevó un casete con su música… ¡a la Luna! ¿Te animarías a probarlo?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "THEREMIN", COLOR)
    a = 0.5 + 0.5 * math.sin(t * 1.9)
    b = 0.5 + 0.5 * math.sin(t * 1.3 + 1)
    tp.rect(132, 236, 356, 316, fill=(140, 84, 44), outline=WHITE, w=4, r=8)
    tp.rect(148, 250, 262, 302, fill=(168, 104, 56), r=4)
    for i in range(3):
        tp.circle(284 + i * 24, 276, 8, fill=(255, 214, 110), outline=(60, 34, 20), w=2)
    for x in (160, 328):
        tp.line([(x, 316), (x - 4 + 8 * (x > 200), 356)], 9, (110, 64, 34))
    tp.line([(338, 238), (338, 88)], 9, (214, 220, 232))
    tp.circle(338, 86, 8, fill=(214, 220, 232))
    tp.line([(134, 262), (96, 262)], 7, (214, 220, 232))
    tp.ellipse(38, 246, 102, 278, outline=(214, 220, 232), w=7)
    for i in range(4):
        r = 26 + i * 17 + 8 * a
        tp.arc(338, 160, r, 100, 260, 4, P.lerp3(COLOR, (20, 24, 36), i / 4.5))
    def mano(x, y, s, ang):
        f = P.giro(x, y, s, ang)
        tp.poly([f(-17, 60), f(-20, 6), f(20, 6), f(17, 60)], fill=(240, 196, 158), outline=WHITE, w=3)
        for i, h_ in enumerate((-36, -44, -40, -28)):
            tp.line([f(-15 + i * 10, 8), f(-16 + i * 10.6, h_)], 10 * s, WHITE)
            tp.line([f(-15 + i * 10, 8), f(-16 + i * 10.6, h_)], 7 * s, (240, 196, 158))
        tp.line([f(18, 28), f(34, 4)], 9 * s, (240, 196, 158))
    mano(410 - 22 * a, 178, 0.95, -20 - 12 * a)
    mano(74, 206 - 34 * b, 0.95, 172)
    P.onda(tp, 116, 300, 148, 8 + 26 * b, t, (255, 214, 110), 6, 0.05 + 0.07 * a)


SPEC = P.spec(
    262, "cian", "epica", ['SE TOCA', 'SIN', 'TOCARLO'], 'llama', 'tocarlo', '¡SIN TOCARLO!',
    fondos=[(None, 87), ('antena', 111), ('Luna', 125)],
    poses=[(None, 'señala'), ('tocarlo', 'susto'), ('llama', 'explica'), ('antena', 'explica'), ('Luna', 'festeja'), ('animarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('llama', 'mano', 'SE LLAMA', 'THEREMIN'), ('mano', 'Armstrong', 'UNA MANO: LA NOTA', 'LA OTRA: EL VOLUMEN'), ('Armstrong', 'animarias', 'SU MÚSICA', 'VIAJÓ A LA LUNA')],
    preg=('animarias', '¿Te animarías', 'a probarlo?'),
    lado='izq', transicion='circulo', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
