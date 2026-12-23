"""204 Convertí tu guitarra en batería."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=204, nombre='Convertí tu guitarra en batería', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 58),
           texto='Convertí tu guitarra… ¡en una batería! Al rasguear para abajo, dejá caer la palma sobre las cuerdas. Suena un golpe seco, como un redoblante. Ponelo en el dos y en el cuatro, y ya tenés ritmo y percusión, todo junto. ¿Te sale seco, o se te escapa la nota?')


def dibujo(tp, w, h, t, ki):
    u = t * 1.9
    k, f = int(u) % 4, u % 1
    g = math.exp(-f * 5)
    chac = k in (1, 3)
    P.tit(tp, w, "¡CHAC!" if chac else "PUM", ROJO if chac else AC, m=46 + 8 * g)
    c = (232, 170, 92)
    tp.circle(240, 205, 112, fill=c, outline=TINTA, w=6)
    tp.circle(240, 205, 42, fill=(60, 34, 20))
    for i in range(6):
        P.vibra(tp, 100, 380, 170 + i * 14, 0 if chac else 5 * g, t, 2 + i * 0.5, (250, 246, 230))
    y = 212 if chac else 168
    y = lerp(y - 26, y, g)
    if chac:
        P.rayos(tp, 290, y, 62, 92, 10, (255, 190, 60), t, 7)
    tp.circle(290, y, 34, fill=(236, 188, 150), outline=TINTA, w=4)
    for j in range(4):
        tp.line([(268 + j * 14, y - 22), (258 + j * 18, y - 62)], 13, (236, 188, 150))
    for i in range(4):
        on = i == k
        x = 105 + i * 90
        tp.circle(x, 342, 21, fill=(ROJO if i in (1, 3) else AC) if on else (214, 220, 232))
        tp.text(x, 342, str(i + 1), "arialblack", 26, WHITE if on else TINTA)


SPEC = P.spec(
    204, "azul", "pop", ['CONVERTÍ TU', 'GUITARRA EN', 'UNA BATERÍA'], 'rasguear', 'bateria', '¡PUM - CHAC!',
    fondos=[(None, 102), ('rasguear', 128), ('percusion', 122)],
    poses=[(None, 'señala'), ('bateria', 'festeja'), ('rasguear', 'explica'), ('redoblante', 'festeja'), ('Ponelo', 'explica'), ('escapa', 'señala')],
    dibujo=dibujo,
    tarjetas=[('rasguear', 'golpe', 'DEJÁ CAER', 'LA PALMA'), ('golpe', 'Ponelo', 'SUENA SECO, COMO', 'UN REDOBLANTE'), ('Ponelo', 'escapa', 'EN EL 2', 'Y EN EL 4')],
    preg=('escapa', '¿Te sale seco o', 'se escapa la nota?'),
    lado='izq', transicion='persiana', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
