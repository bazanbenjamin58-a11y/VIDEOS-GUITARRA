"""113 Por qué tu acorde suena apagado — práctica de guitarra."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=113, nombre="Por qué tu acorde suena apagado", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 74),
           texto='Tu acorde suena apagado… ¡y la culpa es de un solo dedo! Tocá las cuerdas de a una y encontrá la que no suena. Muchas veces hay un dedo acostado que la está tapando. Arqueá ese dedo y apoyá la punta. ¿A vos cuál te cuesta?')


def dibujo(tp, w, h, t, ki):
    ok = t > TT["arq"] + 0.4
    act = int(t * 3.2) % 7
    for i in range(6):
        y = 60 + i * 46
        mala = i == 3 and not ok
        on = act == i
        amp = 7 if on and not mala else 0
        pts = [(40 + j * (w - 150) / 24, y + amp * math.sin(t * 60 + j * 1.3) * math.sin(math.pi * j / 24)) for j in range(25)]
        tp.line(pts, 7 if on else 4, ROJO if mala else (VERDE if on else (150, 130, 120)))
        if mala:
            tp.line([(w - 78, y - 16), (w - 46, y + 16)], 8, ROJO)
            tp.line([(w - 46, y - 16), (w - 78, y + 16)], 8, ROJO)
        elif on or act > i:
            tp.line([(w - 80, y), (w - 66, y + 13), (w - 42, y - 14)], 8, VERDE)
    tp.text(w / 2, 345, "¡TODAS SUENAN!" if ok else "¿CUÁL NO SUENA?", "arialblack", 36, VERDE if ok else AC)


SPEC = P.spec(
    113, "rojo", "blues", ['TU ACORDE SUENA', 'APAGADO POR', 'UN SOLO DEDO'], 'Toca', 'dedo', '¡UN DEDO!',
    fondos=[(None, 90), ('veces', 96)],
    poses=[(None, 'encoge'), ('dedo', 'susto'), ('Toca', 'explica'), ('veces', 'piensa'), ('Arquea', 'festeja'), ('cuesta', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Toca', 'veces', 'TOCÁ LAS CUERDAS', 'DE A UNA'), ('veces', 'Arquea', 'UN DEDO ACOSTADO', 'TAPA LA CUERDA'), ('Arquea', 'cuesta', 'ARQUEÁ EL DEDO', 'APOYÁ LA PUNTA')],
    preg=('cuesta', '¿Qué acorde', 'te cuesta más?'),
    lado='der', transicion='barrido', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'arq': 'Arquea'})
