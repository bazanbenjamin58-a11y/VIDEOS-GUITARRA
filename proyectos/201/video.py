"""201 Grabate treinta segundos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=201, nombre='Grabate treinta segundos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 58),
           texto='¿Querés mejorar más rápido? ¡Grabate treinta segundos! Con el celular, hoy. Cuando tocás, tu cabeza está ocupada y no escucha los errores. Cuando mirás el video, los ves todos. Guardalo, y grabá lo mismo dentro de un mes. ¡No lo vas a poder creer! ¿Te animás a escucharte?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "HOY Y EN UN MES", AC)
    k = P.ida_vuelta(t, 1.1, 0.4)
    for i, (x, s) in enumerate(((135, "HOY"), (345, "1 MES"))):
        on = (k > 0.5) == (i == 1)
        tp.rect(x - 78, 84, x + 78, 312, fill=(40, 30, 40), outline=(210, 45, 45) if on else (150, 120, 120), w=7, r=18)
        tp.rect(x - 64, 102, x + 64, 294, fill=(250, 222, 200) if i == 0 else (206, 236, 214), r=8)
        guitar(tp, x - 24, 222, 0.2, 60 + (9 * math.sin(t * 7) if on else 0), "acustica")
        if on and t % 0.8 < 0.5:
            tp.circle(x - 46, 120, 8, fill=(225, 40, 50))
        for j in range(5):
            tp.circle(x - 40 + j * 20, 278, 7, fill=(235, 160, 40) if j < (2 if i == 0 else 5) else (190, 180, 170))
        tp.text(x, 338, s, "arialblack", 28, TINTA)


SPEC = P.spec(
    201, "rojo", "pop", ['MEJORÁ RÁPIDO', 'CON ESTOS', '30 SEGUNDOS'], 'celular', 'Grabate', '¡GRABATE!',
    fondos=[(None, 99), ('celular', 87), ('mes', 102)],
    poses=[(None, 'señala'), ('Grabate', 'festeja'), ('celular', 'explica'), ('errores', 'susto'), ('creer', 'festeja'), ('animas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('celular', 'miras', 'TOCANDO NO OÍS', 'TUS ERRORES'), ('miras', 'Guardalo', 'EN EL VIDEO', 'LOS VES TODOS'), ('Guardalo', 'animas', 'REPETILO EN', 'UN MES')],
    preg=('animas', '¿Te animás a', 'escucharte?'),
    lado='der', transicion='persiana', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
