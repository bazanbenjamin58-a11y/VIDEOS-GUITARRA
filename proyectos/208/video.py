"""208 Sacá un tema de oído."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=208, nombre='Sacá un tema de oído', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 58),
           texto='Sacá un tema de oído… ¡en tres pasos! Uno: cantá la nota más grave, la que hace el bajo. Dos: buscala en la sexta cuerda, traste por traste. Tres: probá el acorde mayor y el menor de esa nota. ¡Uno de los dos casi siempre encaja! ¿Qué tema querés sacar?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "DE OÍDO", AC)
    k = P.fase(t, TT, ("b", "c"), 1.4)
    pal = (236, 188, 150)
    tp.ellipse(38, 95, 178, 300, fill=pal, outline=TINTA, w=6)
    tp.arc(112, 185, 50, 150, 400, 9, (180, 120, 90))
    tp.arc(108, 205, 24, 100, 330, 8, (180, 120, 90))
    for j in range(3):
        u = (t * 0.7 + j / 3) % 1
        P.nota(tp, 420 - 230 * u, 330 - 30 * math.sin(u * 6) - 20 * j, 0.75 * (1 - 0.4 * u), ROJO)
    for i, s in enumerate(("EL BAJO", "6ª CUERDA", "¿MAYOR O MENOR?")):
        y = 118 + i * 58
        on = i == k
        tp.rect(200, y - 24, 462, y + 24, fill=AC if on else (222, 232, 222), r=14)
        tp.circle(224, y, 17, fill=WHITE if on else (190, 206, 190))
        tp.text(224, y, str(i + 1), "arialblack", 24, TINTA)
        tp.text(352, y, s, "arialblack", min(26, 200 / (0.7 * len(s))), WHITE if on else TINTA)


SPEC = P.spec(
    208, "verde", "lofi", ['SACÁ UN TEMA', 'DE OÍDO EN', '3 PASOS'], 'Uno', 'tres', '¡TRES PASOS!',
    fondos=[(None, 83), ('Dos', 99), ('encaja', 117)],
    poses=[(None, 'señala'), ('tres', 'festeja'), ('Uno', 'explica'), ('Dos', 'explica'), ('encaja', 'festeja'), ('queres', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Uno', 'Dos', '1. CANTÁ LA NOTA', 'DEL BAJO'), ('Dos', ('Tres', 1), '2. BUSCALA EN', 'LA SEXTA CUERDA'), (('Tres', 1), 'queres', '3. PROBÁ MAYOR', 'Y MENOR')],
    preg=('queres', '¿Qué tema', 'querés sacar?'),
    lado='izq', transicion='circulo', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'b': 'Dos', 'c': ('Tres', 1)})
