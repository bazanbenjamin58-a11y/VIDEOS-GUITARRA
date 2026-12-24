"""311 El himno que parecía aburrido."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=311, nombre='El himno que parecía aburrido', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 68),
           texto='¡León Gieco pensó que su canción más famosa era aburrida y monótona! La escribió en mil novecientos setenta y ocho, y casi no la graba. Charly García la escuchó, y le dijo que la grabara. Se llamaba Sólo le pido a Dios, ¡y la cantó el mundo entero! ¿La sabés tocar?')


def dibujo(tp, w, h, t, ki):
    u = P.paso(t, TT, "x")
    P.tit(tp, w, "¡UN HIMNO!" if u > 0.5 else "¿ABURRIDA?", (36, 150, 70) if u > 0.5 else AC)
    P.carita(tp, 122, 216, 76, P.lerp3((170, 186, 210), (255, 210, 80), u), -0.7 + 1.7 * u)
    if u < 0.5:
        for j in range(3):
            k = (t * 0.6 + j / 3) % 1
            tp.text(186 + 34 * k + j * 4, 150 - 46 * k, "Z", "arialblack", 18 + 16 * k, (120, 140, 176))
    else:
        for s in (-1, 1):
            P.corazon(tp, 122 + s * 74, 126 + 6 * math.sin(t * 6 + s), 13, (232, 60, 80))
    tp.rect(238, 108, 448, 322, fill=(24, 32, 50), outline=TINTA, w=5, r=14)
    for i in range(13):
        a = 5 + (16 + 62 * u) * abs(math.sin(i * 1.3 + t * (3 + 5 * u))) * (0.15 + 0.85 * u)
        tp.rect(252 + i * 14.4, 200 - a, 261 + i * 14.4, 200 + a, fill=P.lerp3((110, 130, 160), (90, 220, 130), u), r=4)
    on = math.sin(t * 6) > -0.3
    tp.circle(272, 298, 11, fill=(236, 50, 60) if on else (90, 30, 40))
    tp.text(322, 298, "REC", "arialblack", 26, WHITE)


SPEC = P.spec(
    311, "azul", "folk", ['LE PARECIÓ', 'ABURRIDA Y FUE', 'UN HIMNO'], 'La escribio', 'aburrida', '¿ABURRIDA?',
    fondos=[(None, 138), ('Charly', 87), ('Solo le', 121)],
    poses=[(None, 'señala'), ('aburrida', 'susto'), ('La escribio', 'explica'), ('Charly', 'explica'), ('la canto', 'festeja'), ('La sabes', 'señala')],
    dibujo=dibujo,
    tarjetas=[('La escribio', 'Charly', 'LEÓN GIECO', 'CASI NO LA GRABA'), ('Charly', 'Solo le', 'CHARLY GARCÍA:', 'GRABALA'), ('Solo le', 'La sabes', 'SÓLO LE PIDO', 'A DIOS')],
    preg=('La sabes', '¿La sabés', 'tocar?'),
    lado='der', transicion='circulo', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'Se llamaba'})
