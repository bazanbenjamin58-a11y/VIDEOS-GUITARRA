"""349 La canción con final sorpresa."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=349, nombre='La canción con final sorpresa', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 74),
           texto='¡Isaías empezó cantando una canción de amor, y terminó siendo un reto! Contaba de un amigo que cuidó su viña como nadie: sacó las piedras, plantó lo mejor, y esperó uvas ricas. ¡Pero salieron agrias! Recién al final reveló el secreto: la viña eran ellos. ¿Qué canción te hizo pensar así?')


def dibujo(tp, w, h, t, ki):
    u = P.paso(t, TT, "x")
    P.tit(tp, w, "SALIÓ ESTO..." if u > 0.55 else "ESPERABA ESTO", AC)
    tp.line([(40, 108), (440, 100)], 13, (120, 78, 46))
    for x in (64, 416):
        tp.line([(x, 88), (x, 352)], 13, (150, 104, 62))
    x0 = 240
    tp.line([(x0, 104), (x0 + 6, 138)], 8, (120, 78, 46))
    dulce, agria = (130, 60, 170), (150, 190, 70)
    r = 21 - 7 * u
    filas = (5, 4, 4, 3, 2, 1)
    for f, n in enumerate(filas):
        for i in range(n):
            dx = (i - (n - 1) / 2) * r * 1.72 + 2 * math.sin(t * 2 + f)
            dy = 152 + f * r * 1.5
            c = P.lerp3(dulce, agria, u)
            tp.circle(x0 + dx, dy, r, fill=c, outline=TINTA, w=3)
            tp.circle(x0 + dx - r * 0.3, dy - r * 0.3, r * 0.24, fill=P.lerp3(c, (255, 255, 255), 0.6))
    for s in (-1, 1):
        x = x0 + s * 128
        b = 5 * math.sin(t * 1.8 + s)
        tp.poly(P.suave([(x, 108), (x + 30, 122 + b), (x + 54, 150 + b), (x + 30, 168 + b), (x + 24, 194 + b), (x, 180 + b), (x - 24, 194 + b), (x - 30, 168 + b), (x - 54, 150 + b), (x - 30, 122 + b)]), fill=P.lerp3((80, 170, 80), (170, 160, 70), u), outline=TINTA, w=4)
        tp.line([(x, 112), (x, 172 + b)], 3, P.lerp3((50, 120, 50), (120, 110, 40), u))
    P.carita(tp, 372, 292, 42, P.lerp3((255, 214, 80), (190, 210, 90), u), 1 - 2 * u)
    P.notas(tp, t, 90, 140, 340, 230, 2, AC, 0.8)


SPEC = P.spec(
    349, "verde", "folk", ['UNA CANCIÓN DE', 'AMOR QUE ERA', 'UN RETO'], 'Contaba', 'reto', '¡UN RETO!',
    fondos=[(None, 139), ('Pero salieron', 130), ('Recien', 112)],
    poses=[(None, 'señala'), ('reto', 'susto'), ('Contaba', 'explica'), ('Pero salieron', 'susto'), ('Recien', 'festeja'), ('Que cancion', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Contaba', 'Pero salieron', 'CUIDÓ SU VIÑA', 'COMO NADIE'), ('Pero salieron', 'Recien', 'ESPERABA DULCES,', 'SALIERON AGRIAS'), ('Recien', 'Que cancion', 'ISAÍAS 5:', 'LA VIÑA ERAN ELLOS')],
    preg=('Que cancion', '¿Qué canción te', 'hizo pensar así?'),
    lado='der', transicion='persiana', ambiente='hojas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'Pero salieron'})
