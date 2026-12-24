"""191 La oración que pedía cuerdas."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=191, nombre='La oración que pedía cuerdas', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 58),
           texto='Este profeta terminó su oración… ¡con una nota para los músicos! Se llama Habacuc. Dice que aunque no haya higos, ni uvas, ni ovejas, igual se va a alegrar. Y la última línea pide que la toquen… ¡con instrumentos de cuerda! ¿Qué canción te levanta en un mal día?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "HABACUC 3:19", AC)
    c, o = (196, 132, 60), (96, 54, 24)
    pts = [(150, 330), (128, 250), (140, 170), (178, 118)]
    ptd = [(330, 330), (352, 250), (340, 170), (302, 118)]
    for q in (pts, ptd):
        tp.line(q, 26, o)
        tp.line(q, 17, c)
    tp.line([(166, 126), (314, 126)], 18, o)
    tp.line([(166, 126), (314, 126)], 10, c)
    tp.rect(138, 312, 342, 350, fill=c, outline=o, w=5, r=12)
    u = t * 2.5
    act = int(u) % 7
    for i in range(7):
        x = 180 + i * 20
        a = 7 * math.exp(-(u % 1) * 3) if i == act else 0
        tp.line([(x + a * math.sin(math.pi * k / 14) * math.sin(t * 50 + k), 130 + k * 13) for k in range(15)], 4, (255, 210, 90) if i == act else (120, 90, 70))
    P.notas(tp, t, 380, 445, 320, 95, 3, AC, 0.9)
    P.notas(tp, t + 1, 30, 95, 320, 95, 3, AC, 0.9)


SPEC = P.spec(
    191, "rojo", "folk", ['TERMINÓ SU ORACIÓN', 'CON UNA NOTA', 'PARA LOS MÚSICOS'], 'Habacuc', 'nota', '¡PARA MÚSICOS!',
    fondos=[(None, 112), ('Habacuc', 159), ('instrumentos', 80)],
    poses=[(None, 'señala'), ('nota', 'susto'), ('Habacuc', 'explica'), ('alegrar', 'festeja'), ('cuerda', 'festeja'), ('levanta', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Habacuc', 'igual', 'SIN HIGOS, SIN UVAS,', 'SIN OVEJAS'), ('igual', 'ultima', 'IGUAL SE IBA', 'A ALEGRAR'), ('ultima', 'levanta', 'HABACUC 3:19', 'CON CUERDAS')],
    preg=('levanta', '¿Qué canción', 'te levanta?'),
    lado='der', transicion='fundido', ambiente='hojas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
