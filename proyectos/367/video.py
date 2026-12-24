"""367 El salmo que salió de adentro de un pez."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=367, nombre='El salmo que salió de adentro de un pez', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 70),
           texto='¡Un salmo salió de adentro de un pez! Jonás escapó en barco, lo tiraron al mar, y se lo tragó un pez enorme. Estuvo tres días ahí adentro. Y en esa oscuridad, oró como en los salmos: me rodearon las aguas, y vos me sacaste. ¿Cuál fue el lugar más raro donde cantaste?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "JONÁS 2", AC)
    for j in range(5):
        tp.rect(24, 84 + j * 55, 456, 140 + j * 55, fill=P.lerp3((110, 190, 236), (16, 60, 130), j / 4))
    b = 7 * math.sin(t * 1.5)
    x, y = 224, 222 + b
    cola = 14 * math.sin(t * 3)
    tp.poly(P.suave([(x + 132, y), (x + 176, y - 30 + cola), (x + 212, y - 66 + cola), (x + 200, y - 10 + cola), (x + 212, y + 48 + cola), (x + 172, y + 24 + cola)]), fill=(60, 96, 150), outline=TINTA, w=4)
    tp.poly(P.suave([(x - 176, y + 6), (x - 140, y - 72), (x - 40, y - 100), (x + 70, y - 78), (x + 146, y - 16), (x + 146, y + 18), (x + 60, y + 72), (x - 50, y + 94), (x - 146, y + 66)]), fill=(76, 116, 176), outline=TINTA, w=5)
    tp.poly(P.suave([(x - 168, y + 20), (x - 60, y + 40), (x + 60, y + 40), (x + 120, y + 26), (x + 56, y + 68), (x - 50, y + 89), (x - 140, y + 64)]), fill=(200, 220, 240))
    tp.circle(x - 122, y - 26, 13, fill=WHITE, outline=TINTA, w=4)
    tp.circle(x - 125, y - 25, 6, fill=TINTA)
    tp.line([(x - 174, y + 14), (x - 130, y + 28), (x - 92, y + 24)], 6, TINTA)
    tp.poly(P.suave([(x - 70, y - 40), (x + 10, y - 66), (x + 78, y - 38), (x + 84, y + 16), (x + 10, y + 46), (x - 66, y + 22)]), fill=(40, 26, 44), outline=TINTA, w=4)
    g = 0.5 + 0.5 * math.sin(t * 7)
    tp.circle(x + 44, y - 22, 26, fill=(110, 70, 50))
    tp.circle(x + 44, y - 22, 14 + 3 * g, fill=(255, 200, 90))
    P.monigote(tp, x - 14, y + 38, 0.6, (200, 110, 60), pelo=(60, 36, 24), brazos=(140 + 10 * math.sin(t * 5), 140 - 10 * math.sin(t * 5)), boca=0.7, pant=(200, 110, 60))
    for j in range(4):
        v = (t * 0.45 + j / 4) % 1
        P.nota(tp, x + 30 + 26 * math.sin(v * 6 + j) - 60 * v, y - 70 - 0 * v - 54 * v, 0.6 * (1 - 0.4 * v), WHITE) if y - 70 - 54 * v - 32 > 84 else None
    for j in range(7):
        v = (t * 0.35 + j * 0.37) % 1
        tp.circle(48 + (j * 71) % 380, 350 - 250 * v, 4 + (j % 3) * 2, outline=(200, 230, 250), w=3)


SPEC = P.spec(
    367, "azul", "lofi", ['UN SALMO SALIÓ', 'DE ADENTRO DE', 'UN PEZ'], 'Jonas', 'pez', '¡DE UN PEZ!',
    fondos=[(None, 127), ('Estuvo', 122), ('me rodearon', 131)],
    poses=[(None, 'señala'), ('pez', 'susto'), ('Jonas', 'explica'), ('Estuvo', 'susto'), ('me rodearon', 'festeja'), ('Cual fue', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Jonas', 'Estuvo', 'ESCAPÓ Y TERMINÓ', 'EN EL MAR'), ('Estuvo', 'me rodearon', 'TRES DÍAS', 'ADENTRO DEL PEZ'), ('me rodearon', 'Cual fue', 'JONÁS 2: ME', 'SACASTE DE AHÍ')],
    preg=('Cual fue', '¿El lugar más raro', 'donde cantaste?'),
    lado='der', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
