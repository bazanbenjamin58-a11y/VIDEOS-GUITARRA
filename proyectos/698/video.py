"""698 El texano que ganó en Moscú."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=698, nombre='El texano que ganó en Moscú', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 80),
           texto='¡Para darle el premio a este pianista tuvieron que pedirle permiso al jefe de la Unión Soviética! Plena Guerra Fría, mil novecientos cincuenta y ocho. En Moscú hacen un concurso para lucirse… y gana un texano de veintitrés años, Van Cliburn. Lo aplauden ocho minutos. El jurado duda, y cuentan que Kruschev preguntó: ¿es el mejor? ¡Entonces dénselo! ¿Vos te hubieras animado?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("g", "j"), 2.3)
    B = (24, 34, 70)
    P.tit(tp, w, ("¡GANAMOS NOSOTROS!", "¿Y ESE QUIÉN ES?", "¡RIIING!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def copa(x, y, e):
        for d in (-1, 1):
            tp.arc(x + d * 22 * e, y - 46 * e, 13 * e, 0, 360, 7 * e, B)
            tp.arc(x + d * 22 * e, y - 46 * e, 13 * e, 0, 360, 3 * e, (255, 206, 70))
        tp.poly([(x - 24 * e, y - 66 * e), (x + 24 * e, y - 66 * e), (x + 17 * e, y - 30 * e), (x + 5 * e, y - 20 * e), (x + 5 * e, y - 8 * e), (x - 5 * e, y - 8 * e), (x - 5 * e, y - 20 * e), (x - 17 * e, y - 30 * e)], fill=(255, 206, 70), outline=B, w=4 * e)
        tp.rect(x - 18 * e, y - 9 * e, x + 18 * e, y + 3 * e, fill=(200, 80, 60), outline=B, w=4 * e)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(180, 206, 240))
        tp.rect(28, 330, 452, 360, fill=(236, 240, 248))
        for x, h, c in ((74, 86, (70, 160, 110)), (150, 118, (230, 90, 80)), (240, 160, (250, 190, 70)), (330, 118, (80, 130, 220)), (406, 86, (180, 90, 190))):
            tp.rect(x - 25, 330 - h * 0.7, x + 25, 332, fill=(250, 240, 226), outline=B, w=4)
            y = 330 - h * 0.7
            r = 29
            tp.poly(P.suave([(x - 21, y), (x - r, y - 19), (x - 15, y - 42), (x, y - 64), (x + 15, y - 42), (x + r, y - 19), (x + 21, y)]), fill=c, outline=B, w=5)
            for d in (-1, 1):
                tp.line([(x + d * 4, y - 48), (x + d * 13, y - 24), (x + d * 9, y - 4)], 4, WHITE)
            tp.line([(x, y - 60), (x, y - 76)], 5, (255, 206, 70))
        for i in range(24):
            tp.circle(36 + (i * 157.3 + 8 * math.sin(t + i)) % 408, 88 + (i * 89.7 + t * 36) % 260, 3, fill=WHITE)
        copa(240, 356 + 3 * s, 0.9)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(120, 40, 60))
        tp.poly([(170, 82), (250, 82), (350, 340), (90, 340)], fill=(176, 80, 90))
        tp.rect(28, 330, 452, 360, fill=(90, 50, 50))
        P.figura(tp, 148, 352, 0.98, (50, 56, 90), pelo=(230, 190, 110), brazos=(24, 64), codos=(40, 24), boca=0.7, falda=None, largo=False, pant=(50, 56, 90), sombrero=(200, 150, 90), borde=B)
        tp.poly([(204, 222), (404, 222), (420, 252), (420, 276), (204, 276)], fill=(40, 40, 54), outline=B, w=6)
        tp.poly([(226, 218), (408, 218), (430, 138), (262, 128)], fill=(56, 56, 74), outline=B, w=6)
        tp.line([(330, 220), (322, 160)], 6, B)
        P.teclado(tp, 200, 248, 316, 274, 9, [int(t * 7) % 9, int(t * 5 + 3) % 9], (255, 206, 70), B)
        for x in (222, 402):
            tp.line([(x, 276), (x, 346)], 12, B)
        P.notas(tp, t, 292, 436, 126, 120, 2, (255, 220, 110), 0.7)
    else:
        tp.rect(28, 82, 452, 360, fill=(250, 226, 180))
        tp.rect(28, 316, 452, 360, fill=(150, 90, 60), outline=B, w=5)
        P.figura(tp, 336, 350, 1.04, (90, 96, 110), pelo=(236, 232, 226), brazos=(24, 40), codos=(30, 60), boca=0.8, falda=None, largo=False, pant=(80, 86, 100), borde=B)
        tp.rect(28, 316, 452, 360, fill=(150, 90, 60), outline=B, w=5)
        y = 350 - 176 * 1.04
        tp.ellipse(336 - 27, y - 24, 336 + 27, y + 1, fill=(244, 206, 170))
        for d in (-1, 1):
            tp.line([(336 + d * 18, y - 3), (336 + d * 7, y - 7)], 5, (200, 196, 190))
        r = 3 * math.sin(t * 34)
        tp.poly([(92 + r, 326), (106 + r, 286), (182 + r, 286), (196 + r, 326)], fill=(200, 50, 50), outline=B, w=6)
        tp.circle(144 + r, 306, 14, fill=WHITE, outline=B, w=4)
        tp.poly(P.suave([(88 + r, 280), (92 + r, 262), (196 + r, 262), (200 + r, 280), (178 + r, 284), (168 + r, 274), (120 + r, 274), (110 + r, 284)]), fill=(200, 50, 50), outline=B, w=5)
        for i in range(3):
            u = (t * 1.3 + i / 3) % 1
            tp.arc(144, 272, 34 + 40 * u, 215, 325, 5, (220, 90, 60))
        for q in (5, 0):
            tp.rect(52 - q, 106 - q, 268 + q, 186 + q, fill=B if q else WHITE, r=17)
        tp.poly([(238, 184), (266, 184), (282, 206)], fill=WHITE)
        tp.line([(236, 188), (282, 206), (268, 180)], 5, B)
        tp.text(160, 130, "¿ES EL MEJOR?", "arialblack", 22, B)
        tp.text(160, 160, "¡DÉNSELO!", "arialblack", 26, (210, 50, 50))


SPEC = P.spec(
    698, "azul", "vals", ['UN PREMIO', 'QUE NECESITÓ', '¡PERMISO!'], 'Plena', 'pedirle permiso', '¿¡PERMISO!?',
    fondos=[(None, 107), ('En Moscu', 91), ('El jurado', 97)],
    poses=[(None, 'señala'), ('pedirle permiso', 'susto'), ('Plena', 'explica'), ('En Moscu', 'explica'), ('gana un', 'susto'), ('ocho minutos', 'festeja'), ('El jurado', 'explica'), ('Vos te', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Plena', 'gana un', 'GUERRA FRÍA,', 'AÑO 1958'), ('gana un', 'El jurado', 'VAN CLIBURN,', '23 AÑOS, DE TEXAS'), ('El jurado', 'Vos te', '«¿ES EL MEJOR?', '¡DÉNSELO!»')],
    preg=('Vos te', '¿Vos te hubieras', 'animado?'),
    lado='der', transicion='barrido', ambiente='luces', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'g': 'gana un', 'j': 'El jurado'})
