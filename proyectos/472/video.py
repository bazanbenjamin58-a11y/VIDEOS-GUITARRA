"""472 Cuando Dios no quiso escuchar las arpas."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=472, nombre='Cuando Dios no quiso escuchar las arpas', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 66),
           texto='¡Dios le dijo a su pueblo que no quería escuchar más sus arpas! En Amós cinco, la gente cantaba en el templo, y después estafaba a los pobres. Dios pidió otra música: que la justicia corra como un río. ¡Primero vivirlo, después cantarlo! ¿Qué canción te hace mejor persona?')


def dibujo(tp, w, h, t, ki):
    c = (t % 6) / 6 if not TT else 0.5 + min(0.49, (t - TT["x"]) / 6) if t > TT["x"] else (t % 2.9) / 6
    b_ = c >= 0.5
    P.tit(tp, w, "ESTO NO…" if not b_ else "¡ESTO SÍ!", (200, 50, 50) if not b_ else (24, 120, 190), m=44)
    B = (30, 40, 66)
    if not b_:
        tp.rect(28, 80, 452, 362, fill=(236, 226, 206))
        for x in (44, 404):
            tp.rect(x, 96, x + 34, 340, fill=(214, 196, 164), outline=B, w=4)
            for d in (10, 20):
                tp.line([(x + d, 110), (x + d, 326)], 3, (190, 170, 136))
        tp.rect(28, 330, 452, 362, fill=(190, 164, 124))
        for k, x in enumerate((116, 178)):
            y = 350 - 2 * abs(math.sin(t * 5 + k))
            ro = ((150, 60, 80), (70, 110, 90))[k]
            tp.poly(P.suave([(x - 19, y - 92), (x + 19, y - 92), (x + 27, y - 8), (x - 27, y - 8)], 4), fill=ro, outline=B, w=4)
            tp.circle(x, y - 112, 21, fill=(226, 180, 140), outline=B, w=4)
            tp.poly(P.suave([(x - 22, y - 112), (x - 18, y - 132), (x + 16, y - 134), (x + 22, y - 112), (x, y - 121)]), fill=((60, 40, 30), (120, 80, 50))[k])
            for d in (-7, 7):
                tp.circle(x + d, y - 114, 2.8, fill=B)
            tp.ellipse(x - 6, y - 106, x + 6, y - 102 + 6 * abs(math.sin(t * 7 + k)), fill=(140, 40, 40), outline=B, w=2)
            ax, ay = x + 8, y - 54
            tp.line([(ax - 20, ay + 22), (ax - 20, ay - 24), (ax - 6, ay - 32)], 7, (214, 150, 60))
            tp.line([(ax - 20, ay + 22), (ax + 18, ay + 10), (ax + 14, ay - 28), (ax - 6, ay - 32)], 7, (214, 150, 60))
            for i in range(4):
                tp.line([(ax - 14 + i * 8, ay + 19 - i * 2), (ax - 13 + i * 7, ay - 28)], 2, B)
            q = 5 * math.sin(t * 9 + k)
            tp.line([(x + 17, y - 84), (x + 30, y - 60), (x + 12, y - 52 + q)], 11, B)
            tp.line([(x + 17, y - 84), (x + 30, y - 60), (x + 12, y - 52 + q)], 6, (226, 180, 140))
        for i in range(4):
            u = (t * 0.5 + i / 4) % 1
            x = 208 + 78 * u
            P.nota(tp, x, 230 - 40 * u + 9 * math.sin(u * 8 + i), 0.85 * (1 - 0.35 * u), P.lerp3((200, 120, 40), (190, 180, 160), u))
        g = 1 + 0.04 * math.sin(t * 6)
        x, y = 344, 206
        tp.circle(x, y, 60 * g, fill=WHITE, outline=(210, 50, 50), w=11)
        tp.poly([(x - 32, y - 12), (x - 16, y - 12), (x + 4, y - 30), (x + 4, y + 30), (x - 16, y + 12), (x - 32, y + 12)], fill=B)
        for s in (-1, 1):
            tp.line([(x + 14, y - 12 * s), (x + 34, y + 12 * s)], 8, (210, 50, 50))
    else:
        tp.rect(28, 80, 452, 362, fill=(186, 226, 250))
        tp.poly([(28, 230), (110, 150), (170, 206), (250, 130), (330, 206), (390, 160), (452, 222), (452, 300), (28, 300)], fill=(130, 160, 190))
        tp.poly([(28, 246), (150, 226), (250, 240), (360, 222), (452, 244), (452, 362), (28, 362)], fill=(140, 200, 110))
        rio = [(236, 222), (260, 222), (300, 262), (250, 292), (330, 330), (370, 362), (120, 362), (150, 326), (196, 292), (214, 258)]
        tp.poly(P.suave(rio, 5), fill=(70, 160, 230), outline=(40, 110, 180), w=4)
        for i in range(7):
            u = (t * 0.5 + i / 7) % 1
            y = 234 + 118 * u
            x = 246 + 16 * math.sin(u * 5 + 0.6) - 4 * u
            a = 8 + 44 * u
            tp.line([(x - a, y), (x - a * 0.4, y - 4), (x + a * 0.2, y + 1), (x + a * 0.7, y - 3)], 3, (220, 242, 255))
        bal = 5 * math.sin(t * 2.2) * max(0, 1 - (c - 0.5) * 2.4)
        z = P.giro(240, 150, 1, bal)
        tp.line([(240, 146), (240, 224)], 11, B)
        tp.line([(240, 148), (240, 222)], 6, (250, 200, 80))
        tp.poly([(210, 230), (270, 230), (258, 218), (222, 218)], fill=(250, 200, 80), outline=B, w=4)
        tp.line([z(-84, 0), z(84, 0)], 12, B)
        tp.line([z(-82, 0), z(82, 0)], 6, (250, 200, 80))
        tp.circle(240, 142, 10, fill=(250, 200, 80), outline=B, w=4)
        for d in (-1, 1):
            p = z(d * 82, 0)
            for e in (-1, 1):
                tp.line([p, (p[0] + e * 28, p[1] + 48)], 3, B)
            tp.poly(P.suave([(p[0] - 34, p[1] + 48), (p[0] + 34, p[1] + 48), (p[0] + 18, p[1] + 66), (p[0] - 18, p[1] + 66)]), fill=(250, 200, 80), outline=B, w=4)
            if d < 0:
                P.corazon(tp, p[0], p[1] + 32, 13, (230, 60, 80))
            else:
                P.nota(tp, p[0] - 4, p[1] + 42, 0.8, (60, 90, 170))
        P.monigote(tp, 72, 352, 0.72, (150, 60, 80), pelo=(60, 40, 30), brazos=(110, 40), boca=1)
        P.monigote(tp, 408, 352, 0.72, (70, 110, 90), pelo=(120, 80, 50), brazos=(40, 110), boca=1)


SPEC = P.spec(
    472, "azul", "epica", ['DIOS DIJO: NO', 'QUIERO OÍR MÁS', 'SUS ARPAS'], 'Amos', 'arpas', '¡SILENCIO!',
    fondos=[(None, 153), ('pobres', 137), ('rio', 133)],
    poses=[(None, 'señala'), ('arpas', 'susto'), ('Amos', 'explica'), ('pobres', 'susto'), ('justicia', 'festeja'), ('Que cancion', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Amos', 'pidio', 'AMÓS 5: CANTABAN', 'Y ESTAFABAN'), ('pidio', 'Primero', 'QUE LA JUSTICIA', 'CORRA COMO UN RÍO'), ('Primero', 'Que cancion', 'PRIMERO VIVIRLO,', 'DESPUÉS CANTARLO')],
    preg=('Que cancion', '¿Qué canción te', 'hace mejor?'),
    lado='der', transicion='fundido', ambiente='hojas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'otra musica'})
