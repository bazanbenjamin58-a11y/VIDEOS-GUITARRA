"""694 La música que no soportan los mosquitos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lima"]

CFG = dict(num=694, nombre='La música que no soportan los mosquitos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lima", 78),
           texto='¡Hay una canción que les arruina la cita a los mosquitos! En un laboratorio les pusieron un tema de Skrillex a todo volumen, lleno de graves. ¿Resultado? Las hembras picaron menos y tardaron más, ¡y se aparearon muchísimo menos! Ellos se buscan por el zumbido, y con tanto ruido no se encuentran. Ojo: no es repelente. ¿Qué tema los espanta en tu casa?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("r", "e"), 2.3)
    B = (20, 40, 20)
    P.tit(tp, w, ("¡WUB, WUB, WUB!", "HOY NO COMO", "¿DÓNDE ESTÁS?")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def mosq(x, y, e, d=1, cara=0, c=(120, 110, 130)):
        a = 20 * math.sin(t * 40)
        for q in (-1, 1):
            z = P.giro(x - d * 4 * e, y - 12 * e, e, d * (-28 + q * 18) + a * q * 0.5)
            tp.poly(P.suave([z(0, 0), z(-13, -26), z(-6, -52), z(8, -52), z(12, -26)]), fill=(214, 236, 246), outline=B, w=3 * e)
        for i in range(3):
            x0 = x + d * (-14 + i * 12) * e
            tp.line([(x0, y + 8 * e), (x0 - d * 12 * e, y + 26 * e), (x0 - d * 6 * e, y + 44 * e)], 3.4 * e, B)
        z = P.giro(x - d * 34 * e, y + 8 * e, e, d * 68)
        tp.ellipse(x - 27 * e, y - 13 * e, x + 22 * e, y + 14 * e, fill=c, outline=B, w=4 * e)
        tp.poly(P.suave([(x - d * 18 * e, y - 9 * e), (x - d * 50 * e, y + 5 * e), (x - d * 66 * e, y + 20 * e), (x - d * 48 * e, y + 19 * e), (x - d * 18 * e, y + 10 * e)]), fill=c, outline=B, w=4 * e)
        for i in range(3):
            tp.line([(x - d * (28 + i * 11) * e, y - 1 * e + i * 5 * e), (x - d * (31 + i * 11) * e, y + 13 * e + i * 3 * e)], 3 * e, (240, 240, 250))
        hx, hy = x + d * 32 * e, y - 5 * e
        tp.line([(hx + d * 12 * e, hy + 6 * e), (hx + d * 42 * e, hy + 22 * e)], 4 * e, B)
        for q in (-1, 1):
            tp.line([(hx + d * 6 * e, hy - 13 * e), (hx + d * (14 + q * 7) * e, hy - 32 * e)], 3 * e, B)
        tp.circle(hx, hy, 17 * e, fill=c, outline=B, w=4 * e)
        for q in (-1, 1):
            tp.circle(hx + d * 3 * e + q * 7 * e, hy - 3 * e, 6 * e, fill=WHITE, outline=B, w=2 * e)
            tp.circle(hx + d * 4 * e + q * 7 * e, hy - 2 * e, 2.6 * e, fill=B)
            if cara < 0:
                tp.line([(hx + d * 3 * e + q * 13 * e, hy - 14 * e), (hx + d * 3 * e + q * 2 * e, hy - 9 * e)], 3 * e, B)

    def corazon_roto(x, y, r):
        P.corazon(tp, x, y, r, (230, 60, 90))
        tp.line([(x, y - r * 0.7), (x - r * 0.3, y - r * 0.1), (x + r * 0.26, y + r * 0.2), (x - r * 0.05, y + r * 0.9)], 4, (20, 40, 20))
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(60, 40, 90))
        g = abs(math.sin(t * 7))
        for x in (104, 376):
            tp.rect(x - 56, 150, x + 56, 350, fill=(40, 40, 50), outline=B, w=6, r=8)
            tp.circle(x, 192, 25 + 3 * g, fill=(90, 90, 104), outline=B, w=5)
            tp.circle(x, 284, 43 + 5 * g, fill=(90, 90, 104), outline=B, w=6)
            tp.circle(x, 284, 17 + 3 * g, fill=(170, 240, 60), outline=B, w=4)
            tp.circle(x, 192, 9, fill=(170, 240, 60), outline=B, w=3)
        tp.poly([(192, 158), (288, 158), (300, 332), (180, 332)], fill=(190, 226, 236), outline=B, w=6)
        tp.rect(184, 142, 296, 162, fill=(230, 230, 220), outline=B, w=5, r=6)
        mosq(230 + 6 * math.sin(t * 31), 222 + 4 * math.sin(t * 27), 0.62, 1, -1)
        mosq(250 + 6 * math.sin(t * 29 + 1), 294 + 4 * math.sin(t * 33), 0.62, -1, -1, (150, 110, 90))
        for d, x in ((1, 164), (-1, 316)):
            for i in range(2):
                u = (t * 1.6 + i / 2) % 1
                tp.arc(x - d * 24, 240, 26 + 26 * u, -34 if d > 0 else 146, 34 if d > 0 else 214, 5, (170, 240, 60))
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(190, 230, 160))
        tp.poly([(446, 270), (330, 262), (262, 266), (250, 280), (250, 312), (262, 326), (330, 322), (446, 330)], fill=(240, 196, 160), outline=B, w=6)
        tp.line([(262, 280), (262, 312)], 12, (240, 196, 160))
        for i in range(4):
            tp.line([(262, 280 + i * 11), (232, 278 + i * 13)], 15, B)
            tp.line([(262, 280 + i * 11), (232, 278 + i * 13)], 9, (240, 196, 160))
        mosq(150 + 4 * math.sin(t * 5), 196 + 6 * s, 1.18, 1, -1)
        for q in (4, 0):
            for x, y, r in ((300, 138, 26), (344, 126, 32), (388, 138, 26), (262, 166, 7)):
                tp.circle(x, y, r + q, fill=B if q else WHITE)
        tp.text(344, 132, "¡PUAJ!", "arialblack", 23, (200, 60, 50))
    else:
        tp.rect(34, 82, 446, 360, fill=(40, 60, 110))
        tp.circle(396, 124, 21, fill=(255, 240, 190))
        for i in range(14):
            tp.circle(44 + (i * 97.3) % 390, 92 + (i * 53.1) % 120, 2, fill=WHITE)
        tp.rect(34, 336, 446, 360, fill=(60, 110, 60))
        mosq(116, 236 + 6 * s, 0.98, -1, 0)
        mosq(364, 236 - 6 * s, 0.98, 1, 0, (150, 110, 90))
        corazon_roto(240, 214 + 3 * s, 32)
        for i in range(17):
            x = 172 + i * 8.5
            h = 9 + 24 * abs(math.sin(t * 9 + i * 1.7))
            tp.line([(x, 306 - h), (x, 306 + h)], 5, (170, 240, 60))
        for x in (62, 420):
            tp.text(x + (8 if x < 100 else -8), 172, "¿?", "arialblack", 28, (255, 220, 110))


SPEC = P.spec(
    694, "lima", "pop", ['UNA CANCIÓN', 'QUE ESPANTA', 'MOSQUITOS'], 'En un lab', 'mosquitos', '¿¡MOSQUITOS!?',
    fondos=[(None, 124), ('En un lab', 111), ('Ellos se', 121)],
    poses=[(None, 'señala'), ('mosquitos', 'susto'), ('En un lab', 'explica'), ('Resultado', 'susto'), ('se aparearon', 'festeja'), ('Ellos se', 'explica'), ('Ojo', 'explica'), ('Que tema', 'señala')],
    dibujo=dibujo,
    tarjetas=[('En un lab', 'Resultado', 'SKRILLEX EN EL', 'LABORATORIO'), ('Resultado', 'Ellos se', 'PICARON MENOS', 'Y TARDARON MÁS'), ('Ellos se', 'Que tema', 'NO SE ESCUCHAN', 'ENTRE ELLOS')],
    preg=('Que tema', '¿Qué tema los', 'espanta en tu casa?'),
    lado='der', transicion='circulo', ambiente='luces', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'r': 'Resultado', 'e': 'Ellos se'})
