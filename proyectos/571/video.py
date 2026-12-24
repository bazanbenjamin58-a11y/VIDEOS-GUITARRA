"""571 El cassette nació de un pedazo de madera."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=571, nombre='El cassette nació de un pedazo de madera', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 64),
           texto='¡El cassette nació de un pedacito de madera! El ingeniero Lou Ottens hizo cortar un bloque justo del tamaño del bolsillo de su saco: así de chico tenía que ser. Salió en mil novecientos sesenta y tres. ¿Y el bloque? ¡Lo usó para calzar el auto, cambiando una rueda, y lo perdió! ¿Llegaste a usar cassettes?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("s", "a"), 2.3)
    B = (30, 40, 44)
    P.tit(tp, w, ("¿ENTRA O NO ENTRA?", "¡ENTRÓ LA MÚSICA!", "ADIÓS, BLOQUECITO")[k], AC, m=34)
    if k < 2:
        tp.rect(44, 82, 450, 360, fill=(150, 116, 90))
        for i in range(24):
            for j in range(16):
                if (i + j) % 2:
                    tp.rect(44 + i * 17, 82 + j * 17.4, min(450, 61 + i * 17), min(360, 99.4 + j * 17.4), fill=(140, 106, 82))
        tp.poly([(44, 82), (132, 82), (212, 360), (44, 360)], fill=(128, 96, 74), outline=B, w=4)
        tp.poly([(132, 82), (190, 82), (222, 170), (180, 196)], fill=(116, 86, 66), outline=B, w=4)
        c = (t * 0.55) % 1
        u = smooth(min(1, c / 0.4)) if c < 0.7 else 1 - smooth((c - 0.7) / 0.3)
        x, y = 336, 168 + 66 * u
        if k == 0:
            tp.rect(x - 62, y - 42, x + 62, y + 42, fill=(222, 176, 116), outline=B, w=5, r=5)
            for i in range(4):
                tp.line([(x - 54, y - 28 + i * 18), (x - 10, y - 32 + i * 18), (x + 54, y - 26 + i * 18)], 3, (190, 140, 84))
            tp.text(x, y - 4, "10 × 6 cm", "arialblack", 16, (120, 78, 44))
        else:
            tp.rect(x - 62, y - 42, x + 62, y + 42, fill=(240, 240, 236), outline=B, w=5, r=7)
            tp.rect(x - 52, y - 34, x + 52, y + 14, fill=(240, 120, 80), outline=B, w=3, r=4)
            tp.rect(x - 46, y - 30, x + 46, y - 16, fill=WHITE)
            tp.text(x, y - 23, "TEMAS LENTOS", "arialblack", 9.5, B)
            tp.rect(x - 34, y - 12, x + 34, y + 10, fill=(60, 50, 54), outline=B, w=2, r=8)
            for d in (-1, 1):
                tp.circle(x + d * 22, y - 1, 9, fill=WHITE, outline=B, w=2)
                for j in range(3):
                    a = t * 4 + j * 2.094
                    tp.line([(x + d * 22, y - 1), (x + d * 22 + 7 * math.cos(a), y - 1 + 7 * math.sin(a))], 2.5, B)
            tp.poly([(x - 32, y + 40), (x - 26, y + 22), (x + 26, y + 22), (x + 32, y + 40)], fill=(206, 206, 202), outline=B, w=3)
            P.notas(tp, t, 250, 430, 122, 176, 4, (255, 236, 170), 0.8)
        tp.poly([(256, 236), (416, 236), (416, 330), (336, 350), (256, 330)], fill=(160, 124, 96), outline=B, w=5)
        tp.rect(250, 226, 422, 252, fill=(172, 136, 106), outline=B, w=5, r=4)
        tp.circle(336, 240, 6, fill=(96, 70, 54), outline=B, w=2)
        for i in range(9):
            tp.line([(264 + i * 17, 262), (272 + i * 17, 262)], 2.5, (206, 172, 136))
    else:
        tp.rect(44, 82, 450, 360, fill=(170, 216, 232))
        tp.rect(44, 296, 450, 360, fill=(120, 122, 132))
        for i in range(4):
            tp.line([(60 + i * 104, 346), (110 + i * 104, 346)], 5, (240, 226, 140))
        b = 1.4 * math.sin(t * 7)
        x, y = 250, 262 + b
        tp.poly(P.suave([(x - 160, y + 14), (x - 162, y - 16), (x - 130, y - 32), (x - 84, y - 38), (x - 48, y - 84), (x + 56, y - 86), (x + 92, y - 38), (x + 150, y - 26), (x + 160, y - 2), (x + 154, y + 14)]), fill=(70, 150, 160), outline=B, w=5)
        tp.poly([(x - 66, y - 42), (x - 40, y - 74), (x, y - 75), (x, y - 42)], fill=(226, 244, 250), outline=B, w=4)
        tp.poly([(x + 10, y - 42), (x + 10, y - 75), (x + 48, y - 74), (x + 74, y - 42)], fill=(226, 244, 250), outline=B, w=4)
        tp.circle(x + 104, y + 18, 25, fill=(40, 42, 54), outline=B, w=3)
        tp.circle(x + 104, y + 18, 13, fill=(226, 230, 236))
        tp.circle(x - 98, y + 6, 27, outline=(40, 60, 66), w=7)
        tp.line([(x - 98, y + 18), (x - 98, 300)], 11, (90, 94, 106))
        tp.line([(x - 118, 300), (x - 78, 300)], 9, (90, 94, 106))
        tp.rect(x - 134, 302, x - 62, 326, fill=(222, 176, 116), outline=B, w=4, r=3)
        for i in range(2):
            tp.line([(x - 126, 309 + i * 9), (x - 72, 308 + i * 9)], 2, (190, 140, 84))
        P.rayos(tp, x - 98, 310, 38, 48, 12, (255, 230, 120), t, 5)
        tp.circle(70, 320, 23, fill=(40, 42, 54), outline=B, w=3)
        tp.circle(70, 320, 11, fill=(226, 230, 236))
        tp.rect(290, 96, 442, 146, fill=WHITE, outline=B, w=4, r=12)
        tp.text(366, 112, "¿DÓNDE LO", "arialblack", 17, B)
        tp.text(366, 132, "DEJÉ?", "arialblack", 17, (206, 60, 50))


SPEC = P.spec(
    571, "turquesa", "rock", ['EL CASSETTE', 'NACIÓ DE UNA', 'MADERITA'], 'ingeniero', 'madera', '¿¡MADERA!?',
    fondos=[(None, 120), ('bolsillo', 80), ('Salio', 87)],
    poses=[(None, 'señala'), ('madera', 'susto'), ('ingeniero', 'explica'), ('cortar', 'explica'), ('Salio', 'festeja'), ('Llegaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('ingeniero', 'bolsillo', 'LOU OTTENS,', 'DE PHILIPS'), ('bolsillo', 'Salio', 'TENÍA QUE ENTRAR', 'EN EL BOLSILLO'), ('Salio', 'Llegaste', 'EL CASSETTE,', 'AÑO 1963')],
    preg=('Llegaste', '¿Llegaste a', 'usar cassettes?'),
    lado='der', transicion='barrido', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'s': 'Salio', 'a': 'calzar'})
