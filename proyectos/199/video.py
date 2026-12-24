"""199 El dedo que hace bailar al Re."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=199, nombre='El dedo que hace bailar al Re', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 58),
           texto='Este truco está en miles de canciones: ¡un dedo que entra y sale! Hacé un Re mayor, y apoyá el meñique en la primera cuerda, traste tres. Sacalo. Ahora levantá el dedo del traste dos. ¡El acorde baila! Se llama Re suspendido. ¿Te suena a algún tema?')


def dibujo(tp, w, h, t, ki):
    f = P.fase(t, TT, ("sus4", "re", "sus2", "baila"), 0.7)
    q = f if f < 4 else int(t * 1.5) % 4
    P.tit(tp, w, ("RE", "RE SUS4", "RE", "RE SUS2")[q], AC)
    arr = [(6, "X", ROJO), (5, "X", ROJO), (4, "O", VERDE)]
    pts = [(3, 2, "1", AC), (2, 3, "3", AC)]
    if q == 3:
        arr.append((1, "O", VERDE))
    P.diagrama(tp, pts, TINTA, arriba=arr)
    x = 130 + 5 * 44
    if q in (0, 2):
        tp.circle(x, 115 + 1.5 * 58, 23, fill=ROJO)
        tp.text(x, 115 + 1.5 * 58, "2", "arialblack", 26, WHITE)
    if q == 1:
        tp.circle(x, 115 + 1.5 * 58, 21, fill=(170, 176, 190))
        tp.text(x, 115 + 1.5 * 58, "2", "arialblack", 24, WHITE)
        tp.circle(x, 115 + 2.5 * 58, 25, fill=ROJO)
        tp.text(x, 115 + 2.5 * 58, "4", "arialblack", 26, WHITE)
    P.notas(tp, t, 395, 450, 330, 110, 3, COLOR, 0.8)
    P.notas(tp, t + 1, 30, 85, 330, 110, 3, COLOR, 0.8)


SPEC = P.spec(
    199, "azul", "pop", ['EL TRUCO QUE', 'ESTÁ EN MILES', 'DE CANCIONES'], 'Hace', 'dedo', '¡ENTRA Y SALE!',
    fondos=[(None, 92), ('Hace', 93), ('suspendido', 127)],
    poses=[(None, 'señala'), ('dedo', 'festeja'), ('Hace', 'explica'), ('levanta', 'explica'), ('baila', 'festeja'), ('suena', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Hace', 'Sacalo', 'RE MAYOR Y EL', 'MEÑIQUE AL 3'), ('Sacalo', 'baila', 'LEVANTÁ EL DEDO', 'DEL TRASTE 2'), ('baila', 'suena', 'RE SUSPENDIDO:', 'RESUS4 Y RESUS2')],
    preg=('suena', '¿Te suena', 'a algún tema?'),
    lado='der', transicion='barrido', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'sus4': 'apoya', 're': 'Sacalo', 'sus2': 'levanta', 'baila': 'baila'})
