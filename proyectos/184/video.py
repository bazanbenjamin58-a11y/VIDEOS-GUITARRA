"""184 Se te pegó una canción."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=184, nombre='Se te pegó una canción', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 60),
           texto='¿Se te pegó una canción y no se va? ¡Masticá chicle! Lo probaron en la Universidad de Reading, en Inglaterra. Al masticar usás los mismos músculos que para hablar, y a tu cabeza le cuesta seguir cantando. Y la canción sonó un tercio menos. ¿Cuál tenés pegada ahora?')


def dibujo(tp, w, h, t, ki):
    k = 0.5 + 0.5 * math.sin(t * 7)
    P.tit(tp, w, "¡A MASTICAR!", AC)
    tp.circle(180, 218, 108, fill=(255, 205, 120), outline=(60, 30, 50), w=6)
    for x in (142, 208):
        tp.circle(x, 186, 14, fill=(50, 26, 46))
        tp.circle(x + 5, 181, 5, fill=WHITE)
    tp.ellipse(140, 246 - 6 * k, 222, 266 + 14 * k, fill=(120, 30, 60))
    tp.circle(208 + 2, 256, 14 + 26 * ((t * 0.45) % 1), fill=(255, 130, 200), outline=(255, 190, 230), w=4)
    for j in range(3):
        u = (t * 0.6 + j / 3) % 1
        x, y = 318 + 100 * u, 130 + 70 * j - 14 * math.sin(u * 6)
        P.nota(tp, x, y, 1.0 * (1 - 0.6 * u), COLOR if u < 0.5 else (110, 80, 130))


SPEC = P.spec(
    184, "violeta", "pop", ['¿SE TE PEGÓ', 'UNA CANCIÓN?', 'HACÉ ESTO'], 'probaron', 'chicle', '¡CHICLE!',
    fondos=[(None, 82), ('probaron', 111), ('tercio', 83)],
    poses=[(None, 'señala'), ('chicle', 'festeja'), ('probaron', 'explica'), ('musculos', 'explica'), ('tercio', 'festeja'), ('Cual', 'señala')],
    dibujo=dibujo,
    tarjetas=[('probaron', 'masticar', 'LO PROBARON EN', 'UNA UNIVERSIDAD'), ('masticar', ('cancion', 1), 'TU CABEZA NO PUEDE', 'SEGUIR CANTANDO'), (('cancion', 1), 'Cual', 'SONÓ UN TERCIO', 'MENOS')],
    preg=('Cual', '¿Cuál tenés', 'pegada ahora?'),
    lado='izq', transicion='persiana', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
