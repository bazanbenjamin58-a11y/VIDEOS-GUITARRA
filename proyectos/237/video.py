"""237 Los tres Grammy de Elvis."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=237, nombre='Los tres Grammy de Elvis', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 62),
           texto='¡El rey del rock ganó tres Grammy, y ninguno fue por el rock! Los tres de Elvis fueron por música góspel, la que cantaba de chico en la iglesia. Y dos de esos premios fueron por el mismo himno: Cuán Grande es Él. ¿Sabías que Elvis cantaba góspel?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "3 DE 3: GÓSPEL", AC)
    i = int(t * 1.2) % 3
    for j, (x, a) in enumerate(((92, "1967"), (240, "1972"), (388, "1974"))):
        on = i == j
        z = 1.12 if on else 0.96
        f = P.giro(x, 226, z, 3 * math.sin(t * 8) if on else 0)
        if on:
            P.rayos(tp, x, 196, 74, 92, 10, (255, 205, 80), t, 6)
        oro, som = (244, 194, 66), (186, 130, 30)
        tp.poly([f(-40, 48), f(40, 48), f(46, 84), f(-46, 84)], fill=(66, 44, 30), outline=TINTA, w=4)
        tp.poly([f(-26, 26), f(26, 26), f(30, 48), f(-30, 48)], fill=som, outline=TINTA, w=4)
        tp.line([f(0, 26), f(6, 6), f(-6, -10)], 11 * z, TINTA)
        tp.line([f(0, 26), f(6, 6), f(-6, -10)], 6 * z, oro)
        tp.poly([f(-6, 0), f(-16, -14), f(2, -74), f(52, -60), f(46, -20)], fill=oro, outline=TINTA, w=4)
        q = f(28, -50)
        tp.circle(q[0], q[1], 27 * z, fill=som, outline=TINTA, w=4)
        tp.circle(q[0], q[1], 13 * z, fill=(110, 74, 20))
        tp.text(x, 338, a, "arialblack", 27 * z, AC if on else (140, 150, 146))


SPEC = P.spec(
    237, "verde", "blues", ['EL REY DEL ROCK', 'NO GANÓ NI UN', 'GRAMMY DE ROCK'], 'Los tres', 'ninguno', '¡NINGUNO!',
    fondos=[(None, 91), ('chico', 81), ('himno', 108)],
    poses=[(None, 'señala'), ('ninguno', 'susto'), ('Los tres', 'explica'), ('chico', 'explica'), ('himno', 'festeja'), ('Sabias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Los tres', 'dos de', 'LOS TRES FUERON', 'POR GÓSPEL'), ('dos de', 'himno', 'DOS, POR EL', 'MISMO HIMNO'), ('himno', 'Sabias', 'CUÁN GRANDE', 'ES ÉL')],
    preg=('Sabias', '¿Sabías que', 'cantaba góspel?'),
    lado='der', transicion='fundido', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
