"""234 Hallelujah te dicta los acordes."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=234, nombre='Hallelujah te dicta los acordes', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 60),
           texto='¡La letra de Hallelujah te dicta los acordes! Escuchala bien: nombra la cuarta, la quinta, la menor que cae y la mayor que sube. Y justo ahí suenan Fa, Sol, La menor y Fa. Leonard Cohen escondió una clase de armonía adentro de la canción. ¿Te animás a tocarla?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "EN DO MAYOR", AC)
    i = P.fase(t, TT, ("b", "c", "d"), 1.05) if not TT or t < TT["e"] else int((t - TT["e"]) * 1.6) % 4
    u = (t * 0.95) % 1
    for j, (a, b, c) in enumerate((("4ª", "FA", (240, 170, 50)), ("5ª", "SOL", (60, 160, 90)), ("MENOR", "LAm", (90, 110, 200)), ("MAYOR", "FA", (226, 80, 60)))):
        x = 74 + j * 111
        on = i == j
        y = 196 + (22 if j == 2 else (-22 if j == 3 else 0)) - (12 * math.sin(math.pi * u) if on else 0)
        z = 1.1 if on else 0.94
        tp.rect(x - 48 * z, y - 52 * z, x + 48 * z, y + 52 * z, fill=c if on else tuple(int(v * 0.35 + 165) for v in c), outline=TINTA, w=6 if on else 4, r=16)
        tp.text(x, y - 4, b, "arialblack", 36 * z, WHITE)
        tp.text(x, y - 80, a, "arialblack", 25 if len(a) < 4 else 21, TINTA if on else (150, 130, 116))
        if on:
            P.notas(tp, t, x - 30, x + 30, 330, 270, 2, c, 0.8)
    P.vibra(tp, 40, 440, 336, 7 * math.exp(-u * 2.4), t, 5, TINTA)


SPEC = P.spec(
    234, "naranja", "vals", ['HALLELUJAH', 'TE DICTA SUS', 'ACORDES'], 'Escuchala', 'acordes', '¡ESCUCHÁ LA LETRA!',
    fondos=[(None, 108), ('suenan', 157), ('Leonard', 89)],
    poses=[(None, 'señala'), ('acordes', 'festeja'), ('Escuchala', 'explica'), ('suenan', 'explica'), ('Leonard', 'festeja'), ('animas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Escuchala', 'suenan', 'CUARTA, QUINTA,', 'MENOR Y MAYOR'), ('suenan', 'Leonard', 'FA - SOL - LAm - FA', 'EN TONO DE DO'), ('Leonard', 'animas', 'UNA CLASE ADENTRO', 'DE LA CANCIÓN')],
    preg=('animas', '¿Te animás a', 'tocarla?'),
    lado='izq', transicion='fundido', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'b': 'la quinta', 'c': 'la menor', 'd': 'la mayor', 'e': 'suenan'})
