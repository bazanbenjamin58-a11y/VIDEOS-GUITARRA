"""606 Mejor un reto que una canción."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=606, nombre='Mejor un reto que una canción', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 72),
           texto='¡La Biblia prefiere un reto antes que una canción! Eclesiastés siete cinco dice: mejor es oír el reto del sabio, que la canción de los necios. Una te acaricia el oído; el otro te hace crecer. Preguntale a alguien que toque mejor que vos: ¿qué tengo que corregir? Duele un minuto, ¡y te ahorra un año! ¿A quién le preguntarías?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("u", "p"), 2.3)
    B = (30, 44, 40)
    P.tit(tp, w, ("¿CUÁL PREFERÍS?", "¿CUÁL SIRVE MÁS?", "ANOTÁ Y MEJORÁ")[k], AC, m=44)
    s = math.sin(t * 2.4)
    if k < 2:
        for i, (tx, col) in enumerate((("¡SOS UN GENIO!", (250, 180, 190)), ("ESTÁS APURADO", (170, 220, 250)))):
            x = 134 + i * 212
            z = P.giro(x, 118, 1 + (0.05 * s if i else -0.05 * s), 3 - 6 * i)
            tp.poly([z(-96, -26), z(96, -26), z(96, 24), z(14, 24), z(0, 44), z(-10, 24), z(-96, 24)], fill=col, outline=TIZA, w=4)
            tp.text(*z(0, -1), tx, "arialblack", 18, B)
            P.figura(tp, x, 352, 0.84, ((200, 90, 110), (90, 130, 190))[i], pelo=((90, 60, 40), (220, 218, 214))[i], brazos=(128, 128) if i == 0 else (30, 100 + 8 * s), codos=(20, 20), boca=0.9 if i == 0 else 0.3, falda=None, largo=False, pant=(80, 84, 100), barba=None if i == 0 else (220, 218, 214), lentes=bool(i), borde=(20, 30, 28))
        if k == 1:
            h = 30 + 66 * min(1, ((t - TT["u"]) if TT else t % 2.3) / 1.2)
            tp.line([(240, 336), (240, 336 - h)], 15, VERDE)
            tp.poly([(218, 340 - h), (262, 340 - h), (240, 312 - h)], fill=VERDE)
    else:
        P.figura(tp, 120, 354, 1.0, (90, 170, 120), pelo=(90, 60, 40), guita="criolla", boca=0.3, falda=None, largo=False, pant=(80, 84, 100), borde=(20, 30, 28))
        tp.rect(236, 92, 452, 352, fill=(250, 246, 230), outline=TIZA, w=4, r=6)
        tp.text(344, 116, "A CORREGIR", "arialblack", 21, (190, 60, 50))
        n = min(4, int(((t - TT["p"]) if TT else t % 2.3) * 1.9))
        for i, tx in enumerate(("EL TEMPO", "EL SI MENOR", "LA MUÑECA", "¡AFINAR!")):
            y = 156 + i * 50
            tp.rect(252, y - 14, 280, y + 14, fill=WHITE, outline=B, w=4, r=4)
            tp.text(294, y, tx, "arialblack", 17.5, B, anchor="lm")
            if i < n:
                tp.line([(257, y), (265, y + 9), (283, y - 15)], 6, (40, 160, 80))


SPEC = P.spec(
    606, "pizarra", "rock", ['MEJOR UN RETO', 'QUE UNA', 'CANCIÓN'], 'Eclesiastes', 'reto', '¿¡UN RETO!?',
    fondos=[(None, 87), ('acaricia', 96), ('Preguntale', 90)],
    poses=[(None, 'señala'), ('reto', 'susto'), ('Eclesiastes', 'explica'), ('Preguntale', 'explica'), ('ahorra', 'festeja'), ('A quien', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Eclesiastes', 'Una te', 'ECLESIASTÉS 7:5', 'LO DICE ASÍ'), ('Una te', 'Preguntale', 'EL ELOGIO GUSTA,', 'EL RETO ENSEÑA'), ('Preguntale', 'A quien', '¿QUÉ TENGO QUE', 'CORREGIR?')],
    preg=('A quien', '¿A quién le', 'preguntarías?'),
    lado='der', transicion='circulo', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'u': 'una te acaricia', 'p': 'preguntale'})
