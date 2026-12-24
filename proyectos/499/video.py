"""499 El recital a 303 metros bajo el mar."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=499, nombre='El recital a 303 metros bajo el mar', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 68),
           texto='¡Este recital fue a trescientos tres metros bajo el mar! Katie Melua cantó adentro de una plataforma de gas, en Noruega. Las patas son huecas y llegan hasta el fondo: bajaron por una, en un ascensor. ¡Tarda como nueve minutos! Antes, todos hicieron un curso de supervivencia. ¿Bajarías a tocar ahí?')


def dibujo(tp, w, h, t, ki):
    B = (8, 22, 40)
    if TT:
        u = min(1, max(0, (t - TT["baja"]) / 3.4))
    else:
        u = min(1, (t % 5) / 3.4)
    u = smooth(u)
    P.tit(tp, w, "%d METROS" % int(303 * u), AC, m=46)
    tp.rect(34, 82, 446, 360, fill=(30, 120, 170))
    tp.rect(34, 82, 446, 142, fill=(150, 214, 240))
    for i in range(5):
        tp.rect(34, 142 + i * 44, 446, 188 + i * 44 if i < 4 else 360, fill=P.lerp3((30, 130, 180), (10, 36, 74), i / 4))
    pts = [(34 + k * 10.3, 142 + 4 * math.sin(k * 0.8 + t * 3)) for k in range(41)]
    tp.line(pts, 5, (220, 244, 255))
    # plataforma
    for x in (196, 236, 276):
        tp.rect(x - 13, 138, x + 13, 344, fill=(170, 176, 186), outline=B, w=4)
    tp.rect(300, 138, 352, 344, fill=(200, 206, 214), outline=B, w=4)
    tp.rect(308, 146, 344, 344, fill=(26, 34, 54))
    tp.rect(174, 118, 366, 144, fill=(250, 190, 60), outline=B, w=4, r=4)
    tp.rect(190, 96, 238, 120, fill=(240, 240, 244), outline=B, w=3)
    tp.line([(268, 118), (300, 88), (332, 118)], 5, B)
    tp.line([(300, 88), (352, 92)], 5, B)
    tp.poly([(34, 344), (446, 344), (446, 360), (34, 360)], fill=(120, 104, 80))
    # el ascensor baja
    y = 150 + 146 * u
    tp.line([(326, 146), (326, y)], 3, (180, 190, 200))
    tp.rect(310, y, 342, y + 46, fill=(255, 226, 130), outline=B, w=4, r=3)
    tp.circle(326, y + 16, 7, fill=(240, 202, 170), outline=B, w=2)
    tp.rect(319, y + 23, 333, y + 42, fill=(210, 60, 90), outline=B, w=2, r=3)
    # regla de profundidad
    for i in range(4):
        yy = 142 + i * 66.7
        tp.line([(408, yy), (440, yy)], 3, WHITE)
        tp.text(386, yy + (8 if i == 0 else 0), str(i * 100), "arialblack", 17, WHITE)
    tp.poly([(402, y + 23), (416, y + 15), (416, y + 31)], fill=(255, 226, 130), outline=B, w=2)
    # peces
    for i, (yy, v_, col) in enumerate(((212, 26, (255, 160, 80)), (262, 20, (250, 220, 100)), (316, 32, (240, 120, 150)))):
        x = 50 + (t * v_ + i * 47) % 116
        c = 4 * math.sin(t * 10 + i)
        tp.poly([(x - 14, yy), (x - 27, yy - 9 + c), (x - 27, yy + 9 + c)], fill=col, outline=B, w=2)
        tp.ellipse(x - 17, yy - 9, x + 15, yy + 9, fill=col, outline=B, w=3)
        tp.circle(x + 7, yy - 2, 2.4, fill=B)
    for i in range(5):
        b = (t * 0.35 + i * 0.2) % 1
        tp.arc(60 + i * 26, 340 - 180 * b, 4 + 2 * (i % 2), 0, 360, 2, (190, 230, 250))
    if u > 0.98:
        for i in range(3):
            q = (t * 0.8 + i / 3) % 1
            P.nota(tp, 330 + 16 * math.sin(q * 7 + i), 300 - 120 * q, 0.62, (255, 226, 130))


SPEC = P.spec(
    499, "cian", "folk", ['UN RECITAL A', '303 METROS', 'BAJO EL MAR'], 'Katie', 'trescientos', '¡GLUP!',
    fondos=[(None, 127), ('plataforma', 100), ('ascensor', 127)],
    poses=[(None, 'señala'), ('trescientos', 'susto'), ('Katie', 'explica'), ('patas', 'explica'), ('supervivencia', 'festeja'), ('Bajarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Katie', 'patas', 'KATIE MELUA,', 'NORUEGA, 2006'), ('patas', 'Antes', 'UNA PATA HUECA', 'CON ASCENSOR'), ('Antes', 'Bajarias', 'EL RECITAL MÁS', 'PROFUNDO DEL MUNDO')],
    preg=('Bajarias', '¿Bajarías a', 'tocar ahí?'),
    lado='der', transicion='circulo', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'baja': 'bajaron'})
