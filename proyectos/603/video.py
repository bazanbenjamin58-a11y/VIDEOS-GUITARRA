"""603 La canción que perdió la letra."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=603, nombre='La canción que perdió la letra', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 70),
           texto='¡Esta canción se cantó por generaciones, y perdimos la letra! Cuando el rey Josías murió en una batalla, el profeta Jeremías le hizo un lamento. Cantores y cantoras lo repitieron tanto, que se volvió costumbre en todo Israel. Segunda de Crónicas dice que quedó anotado en un libro, ¡pero no nos llegó! ¿Qué canción no querés que se pierda?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("c", "l"), 2.3)
    B = (64, 38, 24)
    P.tit(tp, w, ("EL LAMENTO", "DE BOCA EN BOCA", "¿Y LA LETRA?")[k], AC, m=48)
    s = math.sin(t * 2)
    if k == 0:
        tp.rect(40, 82, 440, 360, fill=(150, 130, 150))
        tp.poly([(40, 300), (150, 262), (290, 288), (440, 250), (440, 360), (40, 360)], fill=(120, 100, 110), outline=B, w=4)
        P.figura(tp, 156, 352, 1.08, (110, 80, 70), pelo=(210, 206, 200), brazos=(30, 56), codos=(80, 60), boca=-0.8, falda="larga", largo=False, faja=(170, 140, 100), barba=(210, 206, 200), panio=(90, 70, 80), borde=B)
        P.lira(tp, 206, 270, 0.6, (190, 130, 80), B, ang=8 + 2 * s, t=t)
        for i in range(2):
            u = (t * 0.6 + i * 0.5) % 1
            tp.ellipse(145 + i * 24 - 4, 174 + 40 * u, 145 + i * 24 + 4, 185 + 40 * u, fill=(110, 190, 240), outline=B, w=2)
        x, y = 352, 268
        tp.circle(x, y, 54, fill=(200, 150, 80), outline=B, w=6)
        tp.circle(x, y, 37, fill=(150, 60, 60), outline=B, w=4)
        tp.poly([(x - 21, y + 12), (x - 25, y - 14), (x - 9, y), (x, y - 20), (x + 9, y), (x + 25, y - 14), (x + 21, y + 12)], fill=(255, 214, 80), outline=B, w=3)
        tp.line([(x + 66, 336), (x + 20, 164)], 11, B)
        tp.line([(x + 66, 336), (x + 20, 164)], 5, (170, 120, 80))
        tp.poly([(x + 10, 170), (x + 14, 134), (x + 31, 165)], fill=(210, 216, 226), outline=B, w=4)
    elif k == 1:
        tp.rect(40, 82, 440, 360, fill=(250, 220, 160))
        tp.rect(40, 326, 440, 360, fill=(214, 170, 110), outline=B, w=4)
        L = (((120, 90, 80), (210, 206, 200), 1.0), ((170, 80, 90), (120, 80, 60), 0.94), ((80, 120, 150), (60, 40, 30), 0.86), ((200, 150, 70), (90, 60, 40), 0.72))
        for i, (ro, pe, e) in enumerate(L):
            x = 90 + i * 100
            P.figura(tp, x, 350, e, ro, pelo=pe, brazos=(24, 60 + 8 * math.sin(t * 2 + i)), codos=(20, 40), boca=0.4 + 0.5 * abs(math.sin(t * 4 - i)), falda="larga", largo=bool(i % 2), barba=pe if i == 0 else None, faja=(240, 214, 150), borde=B)
        for i in range(3):
            u = (t * 0.6) % 1
            x = 104 + i * 100 + 78 * u
            P.nota(tp, x, 150 + 20 * i * 0.6 - 24 * math.sin(math.pi * u), 0.9, (170, 60, 50))
    else:
        tp.rect(40, 82, 440, 360, fill=(110, 80, 70))
        for i in range(3):
            tp.rect(48, 112 + i * 90, 432, 124 + i * 90, fill=(150, 104, 76), outline=B, w=3)
        z = P.giro(240, 222, 1, -4 + 2 * s)
        tp.poly([z(-150, -78), z(0, -66), z(0, 92), z(-150, 80)], fill=(250, 236, 200), outline=B, w=5)
        tp.poly([z(150, -78), z(0, -66), z(0, 92), z(150, 80)], fill=(250, 236, 200), outline=B, w=5)
        tp.text(*z(-76, -46), "LAMENTOS", "arialblack", 18, (150, 50, 40))
        for i in range(5):
            tp.line([z(-132, -18 + i * 18), z(-22 - 12 * (i % 2), -14 + i * 18)], 3, (170, 140, 110))
        tp.poly([z(20, -40), z(56, -52), z(84, -38), z(128, -48), z(130, 56), z(96, 66), z(70, 54), z(24, 66)], fill=(110, 80, 70), outline=B, w=3)
        tp.text(*z(76, 8), "?", "arialblack", 78 + 6 * s, (255, 214, 110))


SPEC = P.spec(
    603, "lacre", "vals", ['SE CANTÓ POR', 'GENERACIONES', '¡Y SE PERDIÓ!'], 'Josias', 'perdimos', '¿Y LA LETRA?',
    fondos=[(None, 95), ('cantoras', 164), ('anotado', 107)],
    poses=[(None, 'señala'), ('perdimos', 'susto'), ('Josias', 'explica'), ('cantoras', 'explica'), ('no nos llego', 'susto'), ('Que cancion', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Josias', 'cantoras', 'JEREMÍAS LLORÓ', 'AL REY JOSÍAS'), ('cantoras', 'Segunda', 'TODO ISRAEL', 'LA REPETÍA'), ('Segunda', 'Que cancion', '2 CRÓNICAS 35:', 'LETRA PERDIDA')],
    preg=('Que cancion', '¿Cuál no querés', 'que se pierda?'),
    lado='der', transicion='persiana', ambiente='luces', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'c': 'cantores y cantoras', 'l': 'segunda de'})
