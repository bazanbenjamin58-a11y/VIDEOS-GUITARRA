"""598 La madera más rara terminó en arpas."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=598, nombre='La madera más rara terminó en arpas', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 74),
           texto='¡La madera más rara del reino terminó en instrumentos! Los barcos se la trajeron a Salomón junto con oro y piedras preciosas. Él la usó para las barandas del templo, y también para hacer arpas y salterios para los cantores. Dice la Biblia que nunca se había visto una madera así. Primera de Reyes, diez. ¿De qué madera es tu guitarra?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("a", "d"), 2.3)
    B = (58, 32, 20)
    P.tit(tp, w, ("CARGA: SÁNDALO", "DEL TRONCO AL ARPA", "¡UNA SOLA VEZ!")[k], AC, m=44)
    s = math.sin(t * 2)
    MD, MC = (170, 80, 50), (224, 130, 84)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(170, 220, 236))
        tp.circle(388, 130, 30, fill=(255, 230, 130))
        y = 3 * s
        tp.line([(230, 270 + y), (230, 98 + y)], 13, B)
        tp.line([(230, 270 + y), (230, 98 + y)], 6, (180, 120, 70))
        tp.poly(P.suave([(140, 118 + y), (320, 118 + y), (336 + 6 * s, 170 + y), (322, 226 + y), (138, 226 + y), (150 + 6 * s, 170 + y)]), fill=(255, 244, 220), outline=B, w=5)
        for i in range(3):
            tp.line([(158 + i * 60, 124 + y), (158 + i * 60 + 6, 220 + y)], 8, (214, 90, 60))
        for i in range(3):
            tp.circle(122 + i * 25, 262 + y, 14, fill=MC, outline=B, w=4)
            tp.circle(122 + i * 25, 262 + y, 6, outline=MD, w=2.4)
        for i in range(2):
            tp.circle(134 + i * 25, 240 + y, 14, fill=MC, outline=B, w=4)
            tp.circle(134 + i * 25, 240 + y, 6, outline=MD, w=2.4)
        tp.rect(268, 240 + y, 334, 276 + y, fill=(150, 90, 50), outline=B, w=4, r=4)
        for i in range(5):
            tp.circle(277 + i * 12, 238 + y - 3 * (i % 2), 7, fill=((255, 210, 70), (90, 190, 220), (255, 210, 70), (230, 80, 100), (255, 210, 70))[i], outline=B, w=2.4)
        tp.poly([(70, 268 + y), (396, 268 + y), (414, 236 + y), (428, 240 + y), (380, 326 + y), (112, 326 + y), (60, 246 + y), (72, 240 + y)], fill=(176, 108, 62), outline=B, w=5)
        tp.line([(84, 292 + y), (398, 292 + y)], 3, (140, 80, 46))
        for j in range(2):
            pts = [(28 + i * 21.2, 318 + j * 18 + 5 * math.sin(i * 0.9 + t * 2.4 + j)) for i in range(21)]
            tp.poly(pts + [(452, 360), (28, 360)], fill=(80, 160, 200) if j == 0 else (60, 136, 184))
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(250, 220, 170))
        tp.rect(28, 326, 452, 360, fill=(200, 150, 100), outline=B, w=4)
        ma = P.figura(tp, 116, 350, 1.0, (80, 130, 140), pelo=(60, 40, 30), brazos=(24, 72 + 12 * math.sin(t * 6)), codos=(20, 30), boca=0.4, falda="larga", largo=False, faja=(230, 200, 130), barba=(60, 40, 30), borde=B)
        hx, hy = ma[1]
        tp.rect(200, 288, 434, 306, fill=(176, 116, 70), outline=B, w=4)
        for x in (222, 412):
            tp.line([(x, 306), (x, 340)], 11, B)
        P.lira(tp, 290, 262, 1.02, MC, B, ang=2 * s, t=t)
        z = P.giro(hx, hy, 1, 70)
        tp.line([z(0, 10), z(0, -16)], 12, B)
        tp.line([z(0, 10), z(0, -16)], 6, (190, 120, 60))
        tp.poly([z(-6, -16), z(6, -16), z(4, -40), z(-4, -40)], fill=(220, 226, 236), outline=B, w=3)
        for i in range(6):
            u = (t * 0.9 + i / 6) % 1
            x, y = 226 - 30 * u + 9 * i, 262 + 62 * u
            tp.arc(x, y, 7, 30 + i * 40, 280 + i * 40, 4, MD)
    else:
        tp.rect(28, 82, 452, 360, fill=(120, 60, 60))
        P.rayos(tp, 240, 224, 96, 126, 22, (170, 90, 70), t, 11)
        for i, (x, y, e) in enumerate(((112, 250, 0.7), (368, 250, 0.7), (240, 226, 1.06))):
            P.lira(tp, x, y + 3 * math.sin(t * 2 + i), e, MC, B, ang=(i - 0.5) * 8 if i < 2 else 0, t=t)
        tp.rect(66, 324, 414, 352, fill=(255, 236, 190), outline=B, w=4, r=5)
        tp.text(240, 338, "SÁNDALO DE OFIR", "arialblack", 18, (150, 60, 40))


SPEC = P.spec(
    598, "naranja", "vals", ['LA MADERA', 'MÁS RARA', '¡SE HIZO ARPAS!'], 'barcos', 'rara', '¡QUÉ MADERA!',
    fondos=[(None, 153), ('barcos', 163), ('arpas', 80)],
    poses=[(None, 'señala'), ('rara', 'susto'), ('barcos', 'explica'), ('arpas', 'festeja'), ('Reyes', 'explica'), ('tu guitarra', 'señala')],
    dibujo=dibujo,
    tarjetas=[('barcos', 'arpas', 'LLEGÓ EN BARCO,', 'CON ORO Y PIEDRAS'), ('arpas', 'Dice', 'ARPAS PARA', 'LOS CANTORES'), ('Dice', 'tu guitarra', '1 REYES 10:12:', 'ERA SÁNDALO')],
    preg=('tu guitarra', '¿Y la madera', 'de la tuya?'),
    lado='izq', transicion='circulo', ambiente='hojas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'a': 'arpas', 'd': 'dice la biblia'})
