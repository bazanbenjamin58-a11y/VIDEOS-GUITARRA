"""187 El código de las trompetas."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=187, nombre='El código de las trompetas', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 60),
           texto='La Biblia tiene… ¡un código de trompetas! Está en Números diez. Eran dos, de plata. Si sonaban las dos, se juntaba todo el pueblo. Si sonaba una sola, venían los jefes. Y con el toque de alarma, ¡a levantar el campamento! Era como un mensaje de grupo. ¿Lo sabías?')


def dibujo(tp, w, h, t, ki):
    dos = P.fase(t, TT, ("una", "alarma")) != 1
    P.tit(tp, w, "¡TODOS!" if dos else "LOS JEFES", AC)
    n = 11 if dos else 3
    for i, y in enumerate((130, 205)):
        on = dos or i == 0
        P.trompeta(tp, 165, y, 0.95, (214, 222, 236) if on else (150, 158, 176), TINTA)
        if on:
            for j in range(3):
                tp.arc(290, y, 18 + j * 24 + 10 * math.sin(t * 9), -34, 34, 6, (255, 190, 60))
    for i in range(n):
        x = 240 + (i - (n - 1) / 2) * (38 if dos else 80)
        b = 5 * abs(math.sin(t * 6 + i))
        tp.circle(x, 288 - b, 13, fill=((225, 90, 70), (70, 150, 220), (90, 180, 110))[i % 3])
        tp.poly([(x - 16, 345), (x + 16, 345), (x + 9, 302 - b), (x - 9, 302 - b)], fill=((225, 90, 70), (70, 150, 220), (90, 180, 110))[i % 3])


SPEC = P.spec(
    187, "azul", "rock", ['LA BIBLIA TIENE', 'UN CÓDIGO DE', 'TROMPETAS'], 'Numeros', 'codigo', '¡UN CÓDIGO!',
    fondos=[(None, 94), ('Numeros', 95), ('alarma', 124)],
    poses=[(None, 'señala'), ('codigo', 'susto'), ('Numeros', 'explica'), ('jefes', 'explica'), ('alarma', 'festeja'), ('sabias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Numeros', 'jefes', 'SI SUENAN LAS DOS,', 'VIENEN TODOS'), ('jefes', 'alarma', 'SI SUENA UNA,', 'VIENEN LOS JEFES'), ('alarma', 'sabias', 'TOQUE DE ALARMA:', '¡EN MARCHA!')],
    preg=('sabias', '¿Lo', 'sabías?'),
    lado='der', transicion='barrido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={"una": "una sola", "alarma": "alarma"})
