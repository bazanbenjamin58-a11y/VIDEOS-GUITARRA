"""185 El colegial del rock."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=185, nombre='El colegial del rock', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 58),
           texto='¿Por qué Angus Young toca vestido de colegial? ¡Por su hermana! Antes había probado disfraces de gorila, de Zorro y de Superman. Margaret le propuso el uniforme de la escuela. ¡Y el nombre de la banda también fue idea de ella! ¿Vos de qué te disfrazarías?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "EL UNIFORME", AC)
    m = 3 * math.sin(t * 5)
    az, bl = (40, 56, 120), (246, 246, 250)
    tp.poly([(150, 150), (205, 118), (275, 118), (330, 150), (350, 300), (300, 306), (292, 200), (292, 322), (188, 322), (188, 200), (180, 306), (130, 300)], fill=az, outline=(180, 200, 255), w=4)
    tp.poly([(212, 118), (268, 118), (240, 200)], fill=bl)
    tp.poly([(233, 128), (247, 128), (254 + m, 214), (240 + m, 236), (226 + m, 214)], fill=ROJO)
    for i in range(4):
        tp.line([(230 + m * i / 4, 150 + i * 18), (250 + m * i / 4, 142 + i * 18)], 5, (255, 220, 90))
    tp.rect(262, 226, 284, 250, fill=(255, 220, 90), r=4)
    for y in (250, 284):
        tp.circle(240, y, 7, fill=(255, 220, 90))
    tp.ellipse(196, 78, 284, 118, fill=az, outline=(180, 200, 255), w=4)
    tp.line([(262, 108), (308, 118)], 11, az)
    guitar(tp, 405, 268, 0.33, 8 * math.sin(t * 6), "electrica")
    guitar(tp, 72, 268, 0.33, -8 * math.sin(t * 6), "electrica")


SPEC = P.spec(
    185, "cian", "rock", ['¿POR QUÉ TOCA', 'VESTIDO DE', 'COLEGIAL?'], 'gorila', 'hermana', '¡LA HERMANA!',
    fondos=[(None, 103), ('gorila', 91), ('banda', 104)],
    poses=[(None, 'señala'), ('hermana', 'festeja'), ('gorila', 'susto'), ('Margaret', 'explica'), ('banda', 'festeja'), ('disfrazarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('gorila', 'Margaret', 'PROBÓ DE GORILA,', 'ZORRO Y SUPERMAN'), ('Margaret', 'banda', 'MARGARET LE HIZO', 'EL UNIFORME'), ('banda', 'disfrazarias', 'EL NOMBRE AC/DC', 'TAMBIÉN FUE DE ELLA')],
    preg=('disfrazarias', '¿Vos de qué te', 'disfrazarías?'),
    lado='der', transicion='barrido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
