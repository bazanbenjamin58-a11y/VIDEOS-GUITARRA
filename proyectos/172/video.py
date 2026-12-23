"""172 El riff que salió probando sonido."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=172, nombre='El riff que salió probando sonido', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 60),
           texto='Uno de los riffs más cantados en español… ¡salió en una prueba de sonido! Soda Stereo estaba de gira por México, y Gustavo Cerati se puso a improvisar antes del show. Como grababan todas las pruebas, quedó guardado. Era De Música Ligera. ¿La sabés tocar?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "GRABANDO", AC)
    if t % 1 < 0.6:
        tp.circle(60, 46, 14, fill=(255, 50, 50))
    tp.rect(45, 95, 435, 330, fill=(44, 48, 66), outline=AC, w=5, r=18)
    tp.rect(75, 120, 405, 285, fill=(236, 230, 214), r=10)
    P.tit(tp, w, "PRUEBA DE SONIDO", (40, 44, 60), y=145, m=26)
    tp.rect(120, 168, 360, 262, fill=(30, 32, 44), r=44)
    for x in (172, 308):
        tp.circle(x, 215, 36, fill=(250, 246, 235))
        for j in range(3):
            q = t * 3 + j * 2.094
            tp.line([(x + 12 * math.cos(q), 215 + 12 * math.sin(q)), (x + 33 * math.cos(q), 215 + 33 * math.sin(q))], 8, (30, 32, 44))
    P.onda(tp, 218, 262, 215, 9, t, COLOR, 4, 0.3)
    for i in range(24):
        h = 8 + 22 * abs(math.sin(i * 1.7 + t * 7))
        tp.line([(60 + i * 15.6, 352 - h / 2), (60 + i * 15.6, 352 + h / 2)], 6, AC)


SPEC = P.spec(
    172, "cian", "rock", ['SALIÓ EN UNA', 'PRUEBA DE SONIDO', 'Y ES UN HIMNO'], 'Soda', 'salio', '¡IMPROVISANDO!',
    fondos=[(None, 103), ('Soda', 91), ('grababan', 87)],
    poses=[(None, 'señala'), ('salio', 'susto'), ('Soda', 'explica'), ('improvisar', 'festeja'), ('grababan', 'explica'), ('Musica', 'festeja'), ('sabes', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Soda', 'improvisar', 'SODA STEREO', 'DE GIRA EN MÉXICO'), ('improvisar', 'grababan', 'CERATI IMPROVISÓ', 'ANTES DEL SHOW'), ('grababan', 'sabes', 'GRABABAN TODAS', 'LAS PRUEBAS')],
    preg=('sabes', '¿La sabés', 'tocar?'),
    lado='izq', transicion='persiana', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
