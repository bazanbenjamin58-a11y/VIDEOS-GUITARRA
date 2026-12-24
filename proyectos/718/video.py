"""718 La oración del Big Ben."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=718, nombre='La oración del Big Ben', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 80),
           texto='¡La melodía del Big Ben tiene letra, y es una oración! Está escrita en una placa, en la sala del reloj. Dice, más o menos: Señor, guiame en esta hora, y que mi pie no resbale. Y hay más: la música ni siquiera nació en Londres. Viene de una iglesia de Cambridge, de mil setecientos noventa y tres. ¿La podés tararear?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("d", "v"), 2.3)
    B = (40, 26, 14)
    P.tit(tp, w, ("¡DIN, DAN, DON!", "¡TIENE LETRA!", "NACIÓ EN CAMBRIDGE")[k], AC, m=46)
    s = math.sin(t * 2.4)
    oro = (250, 200, 80)

    def torre(x, y, e):
        P_ = (206, 166, 104)
        tp.rect(x - 32 * e, y - 170 * e, x + 32 * e, y, fill=P_, outline=B, w=5 * e)
        for i in (-1, 0, 1):
            tp.line([(x + i * 15 * e, y - 160 * e), (x + i * 15 * e, y - 8 * e)], 4 * e, (170, 128, 74))
        tp.rect(x - 42 * e, y - 246 * e, x + 42 * e, y - 164 * e, fill=(222, 184, 120), outline=B, w=5 * e)
        tp.poly([(x - 42 * e, y - 246 * e), (x + 42 * e, y - 246 * e), (x + 16 * e, y - 284 * e), (x, y - 318 * e), (x - 16 * e, y - 284 * e)], fill=(90, 110, 104), outline=B, w=5 * e)
        tp.circle(x, y - 205 * e, 33 * e, fill=(255, 250, 230), outline=B, w=5 * e)
        for i in range(12):
            q = i * math.pi / 6
            tp.line([(x + 25 * e * math.cos(q), y - 205 * e + 25 * e * math.sin(q)), (x + 29 * e * math.cos(q), y - 205 * e + 29 * e * math.sin(q))], 2.4 * e, B)
        for r, q in ((24, t * 1.2), (15, t * 0.1 + 4)):
            tp.line([(x, y - 205 * e), (x + r * e * math.sin(q), y - 205 * e - r * e * math.cos(q))], 4.5 * e, B)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(60, 70, 120))
        for i, (x, y) in enumerate(((60, 104), (190, 96), (250, 124), (420, 98), (330, 90))):
            tp.circle(x, y, 2.6 + 1.2 * math.sin(t * 4 + i), fill=(255, 246, 210))
        torre(116, 360, 0.82)
        tp.rect(196, 138, 432, 150, fill=(130, 80, 50), outline=B, w=4)
        n = int(t * 2) % 4
        for i in range(4):
            e = (0.74, 0.86, 0.98, 1.14)[i]
            x = (222, 274, 332, 396)[i]
            z = P.giro(x, 150, e, 20 * math.sin(t * 9) if i == n else 0)
            tp.poly(P.suave([z(-9, 8), z(9, 8), z(17, 34), z(27, 58), z(-27, 58), z(-17, 34)]), fill=(255, 226, 130) if i == n else oro, outline=B, w=5)
            tp.circle(*z(0, 66), 8 * e, fill=B)
            if i == n:
                P.nota(tp, x - 6, 288 - i * 10, 1.0, (255, 236, 170))
        for i in range(5):
            tp.line([(196, 260 + i * 16), (432, 260 + i * 16)], 2, (110, 122, 176))
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(90, 70, 60))
        z = P.giro(240, 218, 1, 1.2 * s)
        tp.poly([z(-184, -112), z(184, -112), z(184, 112), z(-184, 112)], fill=oro, outline=B, w=7)
        tp.poly([z(-168, -96), z(168, -96), z(168, 96), z(-168, 96)], fill=(255, 226, 140), outline=(190, 140, 50), w=4)
        for a in (-1, 1):
            for b in (-1, 1):
                tp.circle(*z(a * 156, b * 84), 6, fill=(150, 100, 40), outline=B, w=2)
        u = 9 if not TT else (t - TT["d"]) * 1.1
        for i, (tx, y) in enumerate((("SEÑOR, GUIAME", -58), ("EN ESTA HORA,", -20), ("Y QUE MI PIE", 22), ("NO RESBALE", 60))):
            if u > 0.7 + i * 0.8:
                tp.text(*z(0, y), tx, "arialblack", 31, B)
    else:
        tp.rect(34, 82, 446, 360, fill=(150, 190, 200))
        tp.rect(34, 316, 446, 360, fill=(110, 150, 90))
        x = 128
        tp.rect(x - 70, 228, x + 78, 344, fill=(222, 206, 170), outline=B, w=5)
        tp.poly([(x - 78, 230), (x + 4, 184), (x + 86, 230)], fill=(140, 90, 70), outline=B, w=5)
        tp.rect(x - 32, 140, x + 40, 344, fill=(236, 222, 190), outline=B, w=5)
        for i in range(4):
            tp.rect(x - 34 + i * 20, 126, x - 22 + i * 20, 144, fill=(236, 222, 190), outline=B, w=4)
        tp.circle(x + 4, 178, 22, fill=WHITE, outline=B, w=4)
        tp.line([(x + 4, 178), (x + 4, 164)], 4, B)
        tp.line([(x + 4, 178), (x + 14, 184)], 4, B)
        tp.poly([(x - 12, 344), (x - 12, 300), (x + 4, 280), (x + 20, 300), (x + 20, 344)], fill=(110, 70, 50), outline=B, w=4)
        tp.text(x + 4, 106, "1793", "arialblack", 27, B)
        torre(384, 344, 0.7)
        for i in range(3):
            u = (t * 0.5 + i / 3) % 1
            P.nota(tp, 214 + 104 * u, 218 - 46 * math.sin(math.pi * u), 0.8, (190, 60, 40))
        tp.line([(216, 260), (300, 260)], 9, B)
        tp.poly([(296, 244), (324, 260), (296, 276)], fill=B)


SPEC = P.spec(
    718, "oro", "vals", ['EL BIG BEN', 'CANTA UNA', 'ORACIÓN'], 'Esta escrita', 'oracion', '¿¡UNA ORACIÓN!?',
    fondos=[(None, 108), ('Y hay mas', 157), ('Viene de', 81)],
    poses=[(None, 'señala'), ('oracion', 'susto'), ('Esta escrita', 'explica'), ('Dice', 'explica'), ('Y hay mas', 'susto'), ('Viene de', 'festeja'), ('La podes', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Esta escrita', 'Y hay mas', 'ESTÁ EN LA SALA', 'DEL RELOJ'), ('Y hay mas', 'Viene de', 'LA MÚSICA NO NACIÓ', 'EN LONDRES'), ('Viene de', 'La podes', 'UNA IGLESIA DE', 'CAMBRIDGE, 1793')],
    preg=('La podes', '¿La podés', 'tararear?'),
    lado='izq', transicion='fundido', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'d': 'Dice', 'v': 'Viene de'})
