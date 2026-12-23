"""170 El ringtone que era un vals."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=170, nombre='El ringtone que era un vals', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 62),
           texto='El ringtone de Nokia… ¡es una pieza de guitarra! Se llama Gran Vals, y la escribió el español Francisco Tárrega, en mil novecientos dos. Unos noventa años después, usaron apenas un pedacito, y sonó en millones de bolsillos. ¿Tuviste uno de esos teléfonos?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "GRAN VALS", AC)
    m = 5 * math.sin(t * 40) * (1 if t % 1.6 < 0.8 else 0)
    x = 130 + m
    tp.rect(x - 62, 88, x + 62, 345, fill=(52, 70, 104), outline=TINTA, w=6, r=26)
    tp.rect(x - 44, 112, x + 44, 192, fill=(176, 208, 120), outline=(30, 40, 60), w=4, r=6)
    P.nota(tp, x - 8, 166, 0.7, (40, 60, 30))
    for i in range(12):
        tp.rect(x - 44 + (i % 3) * 31, 212 + (i // 3) * 30, x - 20 + (i % 3) * 31, 232 + (i // 3) * 30, fill=(214, 222, 236), r=7)
    if m:
        for s in (-1, 1):
            tp.arc(x, 170, 84, -20 if s > 0 else 160, 20 if s > 0 else 200, 6, AC)
    guitar(tp, 345, 286, 0.41, 8, "criolla")
    P.notas(tp, t, 250, 440, 330, 95, 4, ROJO, 0.7)


SPEC = P.spec(
    170, "verde", "folk", ['ESTE RINGTONE', 'ES UNA PIEZA', 'DE GUITARRA'], 'llama', 'guitarra', '¡DE GUITARRA!',
    fondos=[(None, 102), ('llama', 98), ('noventa', 90)],
    poses=[(None, 'señala'), ('guitarra', 'susto'), ('llama', 'explica'), ('noventa', 'festeja'), ('millones', 'festeja'), ('Tuviste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('llama', 'noventa', 'GRAN VALS', 'TÁRREGA, 1902'), ('noventa', 'millones', '90 AÑOS DESPUÉS', 'USARON UN PEDACITO'), ('millones', 'Tuviste', 'SONÓ EN MILLONES', 'DE BOLSILLOS')],
    preg=('Tuviste', '¿Tuviste uno', 'de esos?'),
    lado='izq', transicion='fundido', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
