"""205 Do Re Mi en una sola cuerda."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=205, nombre='Do Re Mi en una sola cuerda', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 56),
           texto='Tocá Do Re Mi… ¡con una sola cuerda! Arrancá en la segunda, traste uno: ese es Do. Después: tres, cinco, seis, ocho, diez, doce y trece. ¡Ahí está la escala completa! Casi siempre saltás dos trastes, y solo dos veces, uno. ¿Qué melodía te sale?')


def dibujo(tp, w, h, t, ki):
    fr = (1, 3, 5, 6, 8, 10, 12, 13)
    nm = ("DO", "RE", "MI", "FA", "SOL", "LA", "SI", "DO")
    k = int(t * 1.7) % 8
    P.tit(tp, w, nm[k], COLOR)
    x0, x1 = 28, 452

    def X(f):
        return x0 + (x1 - x0) * (f / 13.0)
    tp.rect(x0, 175, x1, 265, fill=(105, 65, 40), r=6)
    for f in range(14):
        tp.line([(X(f), 175), (X(f), 265)], 7 if f == 0 else 3, (215, 215, 225))
    for f in (3, 5, 7, 9):
        tp.circle(X(f - 0.5), 250, 5, fill=(240, 235, 220))
    P.vibra(tp, X(fr[k] - 0.5), x1, 215, 9 * math.exp(-((t * 1.7) % 1) * 3), t, 5, COLOR)
    tp.line([(x0, 215), (X(fr[k] - 0.5), 215)], 5, (235, 215, 170))
    for i, f in enumerate(fr):
        on = i == k
        x = X(f - 0.5)
        tp.circle(x, 215, 17 if on else 12, fill=(255, 60, 90) if on else (120, 100, 170), outline=WHITE, w=3)
        tp.text(x, 292, str(f), "arialblack", 19, COLOR if on else TINTA)
    P.nota(tp, X(fr[k] - 0.5) - 5, 140 - 8 * abs(math.sin(t * 5)), 0.9, COLOR)
    P.tit(tp, w, "2ª CUERDA", TINTA, y=342, m=28)


SPEC = P.spec(
    205, "violeta", "pop", ['DO RE MI CON', 'UNA SOLA', 'CUERDA'], 'Arranca', 'sola', '¡UNA SOLA!',
    fondos=[(None, 126), ('Arranca', 132), ('escala', 84)],
    poses=[(None, 'señala'), ('sola', 'festeja'), ('Arranca', 'explica'), ('trece', 'festeja'), ('Casi', 'explica'), ('melodia', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Arranca', 'escala', 'SEGUNDA CUERDA:', '1-3-5-6-8-10-12-13'), ('escala', 'solo', 'LA ESCALA', 'COMPLETA'), (('solo', 0, 'exact'), 'melodia', 'SALTÁS DOS, Y DOS', 'VECES SOLO UNO')],
    preg=('melodia', '¿Qué melodía', 'te sale?'),
    lado='der', transicion='barrido', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
