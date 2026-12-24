"""498 La canción argentina que escuchó el Papa."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=498, nombre='La canción argentina que escuchó el Papa', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 66),
           texto='¡Esta canción argentina la escuchó el Papa! Color esperanza salió en dos mil uno, en plena crisis. Diego Torres la hizo con Coti y Cachorro López. Dos años después la cantó en Madrid, frente a Juan Pablo Segundo y cientos de miles de jóvenes. ¡Todos cantando! ¿A vos cuándo te levantó?')


def dibujo(tp, w, h, t, ki):
    c = P.paso(t, TT, "x", dur=1.4)
    B = (48, 34, 30)
    P.tit(tp, w, "DEL GRIS AL COLOR", P.lerp3((150, 150, 156), AC, c), m=40)
    G = lambda col: P.lerp3((lambda v_: (v_, v_, v_ + 4))(int(0.3 * col[0] + 0.55 * col[1] + 0.12 * col[2])), col, c)
    tp.rect(34, 82, 446, 360, fill=G((255, 196, 120)))
    for i, col in enumerate(((236, 90, 80), (250, 170, 60), (250, 220, 90), (110, 200, 120), (90, 170, 230), (160, 110, 210))):
        r = 196 - i * 17
        tp.arc(240, 292, r * (0.55 + 0.45 * smooth(c)), 180, 360, 18, G(col))
    tp.rect(34, 288, 446, 360, fill=G((120, 90, 130)))
    tp.rect(96, 268, 384, 300, fill=G((150, 96, 60)), outline=B, w=4)
    # cantante
    P.monigote(tp, 196, 272, 1.0, G((70, 110, 180)), pelo=(40, 28, 24), piel=(236, 190, 156), brazos=(140 + 16 * math.sin(t * 4) * c, 62), boca=0.5 + 0.5 * abs(math.sin(t * 7)), pant=G((60, 60, 80)))
    tp.line([(221, 214), (212, 196)], 8, B)
    tp.circle(210, 192, 7, fill=(90, 94, 110), outline=B, w=2)
    # el Papa, sentado y de blanco
    x, y = 318, 268
    tp.rect(x - 32, y - 92, x + 32, y, fill=G((170, 60, 50)), outline=B, w=4, r=10)
    tp.poly(P.suave([(x - 20, y - 58), (x + 20, y - 58), (x + 30, y - 4), (x - 30, y - 4)]), fill=(250, 250, 248), outline=B, w=4)
    tp.circle(x, y - 72, 16, fill=(240, 206, 180), outline=B, w=3)
    tp.poly(P.suave([(x - 15, y - 78), (x - 8, y - 90), (x + 8, y - 90), (x + 15, y - 78)]), fill=(250, 250, 248), outline=B, w=3)
    for s in (-1, 1):
        tp.arc(x + s * 6, y - 71, 4, 200, 340, 2, B)
    tp.arc(x, y - 70, 7, 30, 150, 3, B)
    tp.line([(x, y - 48), (x, y - 26)], 4, G((220, 180, 70)))
    tp.line([(x - 7, y - 40), (x + 7, y - 40)], 4, G((220, 180, 70)))
    # la gente con banderas
    for i in range(10):
        px = 56 + i * 41
        py = 352 + 5 * (i % 2)
        a = 34 + 12 * math.sin(t * 4 + i * 0.8)
        col = G(((236, 90, 80), (90, 170, 230), (250, 220, 90), (110, 200, 120), (250, 250, 250))[i % 5])
        ox = 10 * math.sin(t * 4 + i * 0.8)
        tp.line([(px + 8, py - 8), (px + 14 + ox * 0.5, py - 20 - a)], 4, B)
        tp.poly([(px + 14 + ox * 0.5, py - 20 - a), (px + 42 + ox * 0.5, py - 14 - a + 4 * math.sin(t * 8 + i)), (px + 13 + ox * 0.5, py - 2 - a)], fill=col, outline=B, w=2) if px < 400 else None
        tp.circle(px, py - 14, 12, fill=(44, 34, 46))
        tp.rect(px - 16, py - 4, px + 16, 360, fill=(44, 34, 46), r=6)
    P.notas(tp, t, 60, 140, 240, 110, 3, G((230, 70, 70)), 0.8)


SPEC = P.spec(
    498, "naranja", "pop", ['ESTA CANCIÓN', 'ARGENTINA LA', 'ESCUCHÓ EL PAPA'], 'Color', 'argentina', '¡TODOS!',
    fondos=[(None, 103), ('crisis', 147), ('Madrid', 103)],
    poses=[(None, 'señala'), ('argentina', 'susto'), ('Color', 'explica'), ('Diego', 'explica'), ('todos', 'festeja'), ('levanto', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Color', 'Diego', 'COLOR ESPERANZA,', 'AÑO 2001'), ('Diego', 'Dos años', 'DIEGO TORRES, COTI Y', 'CACHORRO LÓPEZ'), ('Dos años', 'vos', 'MADRID,', '3 DE MAYO DE 2003')],
    preg=('vos', '¿Cuándo te', 'levantó a vos?'),
    lado='izq', transicion='fundido', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'canto en Madrid'})
