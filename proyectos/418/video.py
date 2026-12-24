"""418 La primera canción de una computadora."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=418, nombre='La primera canción de una computadora', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 66),
           texto='¿Cuál fue la primera canción que cantó una computadora? ¡Una de una bicicleta! Daisy Bell, en mil novecientos sesenta y uno, en los laboratorios Bell. Arthur Clarke la escuchó, y la puso en la película dos mil uno: la canta HAL cuando lo apagan. ¿Te da ternura o miedo?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "DAISY, DAISY…", AC)
    B = (12, 14, 22)
    tp.rect(34, 88, 214, 354, fill=(206, 214, 222), outline=B, w=5, r=8)
    tp.rect(46, 100, 202, 186, fill=(40, 50, 70), outline=B, w=3, r=6)
    for x in (86, 162):
        tp.circle(x, 143, 32, fill=(232, 236, 242), outline=B, w=3)
        for j in range(3):
            q = t * 3 + j * 2.094
            tp.circle(x + 17 * math.cos(q), 143 + 17 * math.sin(q), 8, fill=(40, 50, 70))
        tp.circle(x, 143, 6, fill=(230, 80, 60))
    for r in range(4):
        for k in range(8):
            on = math.sin(t * 7 + r * 2.3 + k * 1.7) > 0.1
            tp.circle(58 + k * 19, 206 + r * 18, 6, fill=((255, 90, 70), (255, 206, 80), (90, 220, 130), (70, 200, 255))[r] if on else (120, 130, 146))
    tp.rect(52, 280, 196, 340, fill=B, r=8)
    for i in range(16):
        a = 4 + 20 * abs(math.sin(t * 9 + i * 0.9)) * abs(math.sin(t * 2.2))
        tp.line([(62 + i * 8.3, 310 - a), (62 + i * 8.3, 310 + a)], 5, AC)
    tp.poly([(214, 236), (246, 250), (214, 262)], fill=(255, 255, 255))
    tp.rect(238, 92, 448, 352, fill=WHITE, outline=B, w=4, r=20)
    tp.rect(250, 316, 436, 322, fill=(180, 200, 190))
    x0 = 0
    y = 284 + 2 * math.sin(t * 8)
    for x in (286, 400):
        tp.circle(x, y, 30, outline=B, w=6)
        for j in range(4):
            q = t * 6 + j * math.pi / 4
            tp.line([(x - 27 * math.cos(q), y - 27 * math.sin(q)), (x + 27 * math.cos(q), y + 27 * math.sin(q))], 2, (150, 160, 174))
    rojo = (230, 70, 80)
    tp.line([(286, y), (320, y), (306, y - 48), (286, y)], 6, rojo)
    tp.line([(320, y), (362, y), (354, y - 48), (306, y - 48)], 6, rojo)
    tp.line([(320, y), (354, y - 48), (388, y - 46), (400, y)], 6, rojo)
    tp.line([(362, y), (388, y - 46)], 6, rojo)
    for x in (304, 352):
        tp.line([(x, y - 48), (x - 3, y - 62)], 5, B)
        tp.line([(x - 14, y - 64), (x + 8, y - 64)], 8, B)
    tp.line([(388, y - 46), (384, y - 70), (370, y - 76)], 5, B)
    tp.poly([(388, y - 62), (430, y - 62), (424, y - 36), (394, y - 36)], fill=(214, 164, 100), outline=B, w=3)
    for j, (x, yy, r) in enumerate(((396, -76, 13), (420, -80, 14), (408, -98, 14))):
        for k in range(8):
            q = k * math.pi / 4 + t * 0.6 * (1 if j % 2 else -1)
            tp.circle(x + r * 0.72 * math.cos(q), y + yy + r * 0.72 * math.sin(q), r * 0.36, fill=(255, 255, 255), outline=(150, 160, 190), w=1.6)
        tp.circle(x, y + yy, r * 0.42, fill=(255, 196, 50))
    P.notas(tp, t, 262, 356, 196, 122, 3, (40, 130, 200), 0.8)


SPEC = P.spec(
    418, "cian", "lofi", ['UNA MÁQUINA', 'CANTÓ ESTO', 'EN 1961'], 'Daisy', 'bicicleta', '¡UNA BICI!',
    fondos=[(None, 111), ('Arthur', 104), ('canta', 78)],
    poses=[(None, 'señala'), ('bicicleta', 'susto'), ('Daisy', 'explica'), ('Arthur', 'explica'), ('canta', 'festeja'), ('Te da', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Daisy', 'Arthur', 'DAISY BELL,', 'AÑO 1961'), ('Arthur', 'canta HAL', 'CLARKE LA ESCUCHÓ Y', 'LA LLEVÓ AL CINE'), ('canta HAL', 'Te da', 'LA CANTA HAL', 'CUANDO LO APAGAN')],
    preg=('Te da', '¿Te da ternura', 'o miedo?'),
    lado='izq', transicion='circulo', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
