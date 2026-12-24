"""391 El baño donde se afinó la bossa nova."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=391, nombre='El baño donde se afinó la bossa nova', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 70),
           texto='¡João Gilberto se encerraba horas a tocar en el baño de su hermana! Los azulejos le daban un eco perfecto. Ahí fue puliendo su manera: cantar bajito, con la guitarra haciendo el ritmo del samba. ¡Y el mundo la conoció como bossa nova! ¿En qué lugar de tu casa suena mejor?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "ECO DE AZULEJOS", AC, m=42)
    for i in range(12):
        for j in range(6):
            x, y = 24 + i * 36, 84 + j * 36
            r = math.hypot(x + 18 - 230, y + 18 - 230)
            k = 0.5 + 0.5 * math.sin(r * 0.05 - t * 5)
            tp.rect(x + 1, y + 1, x + 35, y + 35, fill=P.lerp3((90, 150, 190), (150, 214, 236), k))
    tp.rect(24, 300, 456, 356, fill=(70, 60, 96))
    tp.poly(P.suave([(270, 262), (300, 252), (420, 252), (448, 262), (436, 318), (408, 336), (308, 336), (284, 318)]), fill=(250, 250, 252), outline=(40, 30, 60), w=5)
    for x in (308, 410):
        tp.line([(x, 336), (x - 4, 350)], 9, (220, 180, 80))
    tp.line([(424, 252), (424, 214), (400, 214), (400, 226)], 8, (206, 212, 224))
    for j in range(5):
        k = (t * 0.5 + j / 5) % 1
        tp.circle(296 + j * 28 + 5 * math.sin(k * 6), 254 - 48 * k, 6 + (j % 3) * 3, outline=WHITE, w=3)
    b = 2 * math.sin(t * 4)
    P.monigote(tp, 150, 344, 1.4, (240, 236, 226), pelo=(40, 28, 22), brazos=(66, 60), boca=0.25, pant=(60, 70, 110))
    guitar(tp, 156, 272 + b * 0.3, 0.3, 64, "criolla")
    for k in range(3):
        r = 40 + (t * 46 + k * 40) % 120
        tp.line([(172 + r * math.cos(q), 190 + r * 0.8 * math.sin(q)) for q in [math.radians(a) for a in range(-52, -7, 9)]], 5, P.lerp3(WHITE, (120, 180, 212), r / 160))


SPEC = P.spec(
    391, "violeta", "bossa", ['SE ENCERRABA A', 'TOCAR HORAS EN', 'EL BAÑO'], 'Los azulejos', 'baño', '¡EN EL BAÑO!',
    fondos=[(None, 92), ('Los azulejos', 115), ('Y el mundo', 89)],
    poses=[(None, 'señala'), ('baño', 'susto'), ('Los azulejos', 'explica'), ('Ahi fue', 'explica'), ('Y el mundo', 'festeja'), ('En que', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Los azulejos', 'Ahi fue', 'AZULEJOS =', 'ECO PERFECTO'), ('Ahi fue', 'Y el mundo', 'CANTAR BAJITO,', 'RITMO DE SAMBA'), ('Y el mundo', 'En que', 'NACE LA', 'BOSSA NOVA')],
    preg=('En que', '¿En qué lugar', 'suena mejor?'),
    lado='izq', transicion='persiana', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
