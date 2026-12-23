"""195 La grabó manejando."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=195, nombre='La grabó manejando', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 58),
           texto='Empezó a escribir esta canción… ¡manejando! Jenn Johnson iba por una ruta de campo, en pleno proceso de adopción de su hijo. Se puso a cantar lo que sentía, y lo guardó en el celular, como nota de voz. Así nació La Bondad de Dios. ¿Cuántas ideas tenés en tu celular?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "NOTA DE VOZ", AC)
    tp.rect(150, 80, 330, 352, fill=(30, 34, 46), outline=TINTA, w=6, r=24)
    tp.rect(163, 98, 317, 334, fill=(245, 250, 244), r=12)
    m = 0.5 + 0.5 * math.sin(t * 6)
    tp.circle(240, 285, 25 + 4 * m, fill=(255, 190, 190))
    tp.circle(240, 285, 19, fill=(225, 45, 55))
    s = int(t * 4) % 60
    tp.text(240, 130, "0:%02d" % s, "arialblack", 36, (20, 40, 30))
    for i in range(15):
        h = 6 + 30 * abs(math.sin(i * 1.3 + t * 5)) * abs(math.sin(i * 0.5 + t))
        tp.line([(174 + i * 9.5, 200 - h), (174 + i * 9.5, 200 + h)], 5, AC)
    P.notas(tp, t, 370, 440, 330, 100, 3, ROJO, 0.95)
    P.notas(tp, t + 0.9, 35, 105, 330, 100, 3, AC, 0.95)


SPEC = P.spec(
    195, "verde", "pop", ['EMPEZÓ ESTA', 'CANCIÓN', 'MANEJANDO'], 'Jenn', 'manejando', '¡EN LA RUTA!',
    fondos=[(None, 106), ('Jenn', 85), ('Bondad', 81)],
    poses=[(None, 'señala'), ('manejando', 'susto'), ('Jenn', 'explica'), ('guardo', 'festeja'), ('Bondad', 'festeja'), ('Cuantas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Jenn', 'cantar', 'EN PLENA ADOPCIÓN', 'DE SU HIJO'), ('guardo', 'Bondad', 'LA GUARDÓ COMO', 'NOTA DE VOZ'), ('Bondad', 'Cuantas', 'NACIÓ LA BONDAD', 'DE DIOS, 2019')],
    preg=('Cuantas', '¿Cuántas ideas', 'tenés guardadas?'),
    lado='der', transicion='barrido', ambiente='hojas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
