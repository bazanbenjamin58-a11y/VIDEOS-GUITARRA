"""165 La escribió en diez minutos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=165, nombre='La escribió en diez minutos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 60),
           texto='Escribió la letra en diez minutos… ¡pero la llevaba adentro hacía años! Bart Millard, de MercyMe, había perdido a su papá. Una noche, en el micro de la gira, le salió I Can Only Imagine. Hoy es una de las canciones cristianas más vendidas de la historia. ¿La escuchaste?')


def dibujo(tp, w, h, t, ki):
    tp.text(w / 2, 46, "10 MINUTOS", "arialblack", 44, AC)
    tp.rect(40, 90, 270, 345, fill=(250, 244, 225), r=8)
    k = (t * 0.32) % 1 * 6
    for i in range(6):
        y = 128 + i * 36
        tp.line([(60, y), (250, y)], 2, (190, 200, 215))
        f = max(0, min(1, k - i))
        if f > 0:
            tp.line([(62 + j * 6, y - 7 + 5 * math.sin(j * 1.7 + i)) for j in range(int(2 + 28 * f))], 4, (40, 60, 130))
            if f < 1:
                x = 62 + 170 * f
                tp.line([(x, y - 6), (x + 34, y - 44)], 9, (250, 180, 60))
    tp.circle(370, 215, 82, fill=(30, 34, 50), outline=AC, w=8)
    for j in range(12):
        q = math.radians(j * 30)
        tp.line([(370 + 62 * math.cos(q), 215 + 62 * math.sin(q)), (370 + 72 * math.cos(q), 215 + 72 * math.sin(q))], 4, WHITE)
    q = math.radians(-90 + (t * 60) % 360)
    tp.line([(370, 215), (370 + 58 * math.cos(q), 215 + 58 * math.sin(q))], 6, (255, 90, 90))
    tp.line([(370, 215), (370 + 36 * math.cos(q / 5 - 1), 215 + 36 * math.sin(q / 5 - 1))], 8, WHITE)


SPEC = P.spec(
    165, "cian", "lofi", ['LA ESCRIBIÓ EN', '10 MINUTOS', 'E HIZO HISTORIA'], 'Bart', 'anos', '¡AÑOS!',
    fondos=[(None, 82), ('salio', 89), ('Hoy', 91)],
    poses=[(None, 'señala'), ('anos', 'susto'), ('Bart', 'explica'), ('salio', 'festeja'), ('Hoy', 'explica'), ('escuchaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Bart', 'noche', 'HABÍA PERDIDO', 'A SU PAPÁ'), ('noche', 'Hoy', 'LE SALIÓ EN EL', 'MICRO DE LA GIRA'), ('Hoy', 'escuchaste', 'DE LAS CRISTIANAS', 'MÁS VENDIDAS')],
    preg=('escuchaste', '¿La', 'escuchaste?'),
    lado='der', transicion='barrido', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
