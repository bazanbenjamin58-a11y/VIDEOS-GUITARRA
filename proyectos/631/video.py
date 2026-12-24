"""631 Una sola toma y quince minutos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=631, nombre='Una sola toma y quince minutos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 72),
           texto='¡El arpegio que todos aprendemos se grabó de una sola vez! Los Animals venían tocando La casa del sol naciente en cada show de su gira. Entraron al estudio, probaron el sonido, y listo: una toma, unos quince minutos. ¿El problema? Duraba más de cuatro minutos, y las radios pasaban temas de tres. ¡Fue número uno igual! ¿Lo sabés tocar?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("p", "u"), 2.3)
    B = (64, 36, 24)
    P.tit(tp, w, ("TOMA 1… ¡Y LISTO!", "¡MUY LARGA, NENE!", "¡NÚMERO UNO!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(255, 226, 184))
        n = 6
        for i in range(n):
            y = 128 + i * 25
            g = (t * 5) % 10
            j = int(g)
            sec = (5, 3, 2, 1, 0, 1, 2, 3, 3, 3)
            on = sec[j % 8] == i
            tp.line([(52, y), (428, y)], 2.4 + i * 0.7, (150, 100, 60)) if not on else P.vibra(tp, 52, 428, y, 6 * (1 - g % 1), t, 3 + i * 0.7, (240, 110, 40))
        g = (t * 5) % 8
        for j, i in enumerate((5, 3, 2, 1, 0, 1, 2, 3)):
            x = 82 + j * 46
            y = 128 + i * 25
            on = int(g) == j
            tp.circle(x, y, 13 if on else 10, fill=(240, 110, 40) if on else (255, 206, 130), outline=B, w=3)
        for i, nm in enumerate(("Am", "C", "D", "F")):
            x = 90 + i * 100
            on = int(t * 5 / 8) % 4 == i
            tp.rect(x - 36, 288, x + 36, 336, fill=(240, 110, 40) if on else (255, 246, 230), outline=B, w=5, r=10)
            tp.text(x, 312, nm, "arialblack", 28, WHITE if on else B)
        tp.text(240, 104, "ARPEGIO EN SEIS", "arialblack", 18, B)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(255, 226, 184))
        for i, (tx, m_, c) in enumerate((("LO NORMAL", 3.0, (110, 190, 120)), ("LA CASA…", 4.5, (240, 90, 60)))):
            y = 138 + i * 78
            tp.text(48, y - 26, tx, "arialblack", 18, B, anchor="lm")
            tp.rect(46, y - 12, 434, y + 26, fill=WHITE, outline=B, w=4, r=8)
            q = m_ / 4.7
            tp.rect(50, y - 8, 50 + 380 * q * min(1, P.tramo(t, TT, "p", 1.0, 2.2) * 1.6 + 0.02), y + 22, fill=c, r=6)
            tp.text(424, y - 26, ("3:00", "4:30")[i], "arialblack", 20, c, anchor="rm")
        tp.rect(150, 262, 330, 350, fill=(170, 100, 60), outline=B, w=6, r=12)
        tp.circle(196, 308, 28, fill=(70, 48, 40), outline=B, w=4)
        for i in range(3):
            tp.arc(196, 308, 8 + i * 8, 0, 360, 2, (150, 110, 80))
        tp.rect(238, 280, 314, 306, fill=(255, 240, 190), outline=B, w=3, r=3)
        tp.line([(264 + 10 * s, 283), (264 + 10 * s, 303)], 4, (220, 50, 40))
        for x in (254, 298):
            tp.circle(x, 328, 10, fill=(255, 206, 110), outline=B, w=3)
        tp.text(388, 300 + 4 * s, "¡UFA!", "arialblack", 28, (210, 60, 40))
    else:
        tp.rect(28, 82, 452, 360, fill=(255, 190, 110))
        P.rayos(tp, 240, 212, 106, 128, 22, (255, 230, 150), t, 11)
        tp.circle(240, 212, 92, fill=(255, 220, 90), outline=B, w=6)
        tp.text(240, 208, "1", "arialblack", 116, B)
        for i, x in enumerate((64, 114, 366, 416)):
            P.monigote(tp, x, 352 - 7 * abs(math.sin(t * 5 + i)), 0.86, ((70, 110, 180), (200, 70, 70), (90, 160, 110), (150, 90, 170))[i], pelo=((60, 40, 30), (120, 70, 40))[i % 2], brazos=(150, 150), boca=0.9, borde=B)
        tp.text(240, 340, "LONDRES, 1964", "arialblack", 18, B)


SPEC = P.spec(
    631, "naranja", "rock", ['ESTE ARPEGIO', 'SE GRABÓ EN', 'UNA SOLA TOMA'], 'Los Animals', 'sola vez', '¡A LA PRIMERA!',
    fondos=[(None, 87), ('listo', 96), ('El problema', 117)],
    poses=[(None, 'señala'), ('sola vez', 'susto'), ('Los Animals', 'explica'), ('listo', 'festeja'), ('El problema', 'susto'), ('Fue numero', 'festeja'), ('Lo sabes', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Los Animals', 'El problema', 'THE ANIMALS, 1964:', '15 MINUTOS'), ('El problema', 'Fue numero', 'DURABA MÁS', 'DE 4 MINUTOS'), ('Fue numero', 'Lo sabes', '¡NÚMERO 1', 'IGUAL!')],
    preg=('Lo sabes', '¿Lo sabés', 'tocar?'),
    lado='der', transicion='persiana', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'p': 'El problema', 'u': 'Fue número'})
