"""675 Once personas para un órgano."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=675, nombre='Once personas para un órgano', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 78),
           texto='¡Para tocar este órgano hacían falta once personas! Una en las teclas, y diez pisando los fuelles. Pasó en Halberstadt, Alemania, en mil trescientos sesenta y uno: tenía veinte fuelles para mandarles aire a los tubos. Si los pisadores se cansaban, ¡el órgano se quedaba mudo! Así fue durante siglos, hasta que llegó el motor eléctrico. ¿Vos tocarías o pisarías?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("c", "m"), 2.3)
    B = (70, 26, 26)
    P.tit(tp, w, ("¡UNO TOCA, DIEZ PISAN!", "¡NO DAMOS MÁS!", "¡ENCHUFALO!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def tubos(x, y, on=True):
        H = (70, 92, 112, 128, 112, 92, 70)
        for i, h in enumerate(H):
            xx = x + (i - 3) * 22
            tp.poly([(xx - 9, y), (xx - 9, y - h), (xx + 9, y - h), (xx + 9, y)], fill=(214, 220, 232) if i % 2 else (190, 198, 214), outline=B, w=3)
            tp.poly([(xx - 7, y - 16), (xx + 7, y - 16), (xx, y - 25)], fill=B)
        tp.rect(x - 84, y, x + 84, y + 12, fill=(150, 90, 56), outline=B, w=4)
        tp.rect(x - 70, y + 12, x + 70, y + 66, fill=(170, 106, 66), outline=B, w=4)
        P.teclado(tp, x - 50, y + 34, x + 50, y + 48, 10, [int(t * 5) % 10] if on else [], (255, 206, 90), B)

    def chico(x, y, e, ropa, pelo, d=0.0, cansado=False):
        piel = (244, 206, 170)
        if cansado:
            tp.ellipse(x - 30 * e, y - 16 * e, x + 14 * e, y, fill=ropa, outline=B, w=3 * e)
            tp.circle(x + 24 * e, y - 11 * e, 13 * e, fill=piel, outline=B, w=3 * e)
            tp.poly([(x + 20 * e, y - 23 * e), (x + 36 * e, y - 20 * e), (x + 38 * e, y - 6 * e), (x + 31 * e, y - 13 * e)], fill=pelo, outline=B, w=2 * e)
            tp.line([(x + 17 * e, y - 11 * e), (x + 23 * e, y - 11 * e)], 2.4 * e, B)
            return
        tp.line([(x - 6 * e, y - 24 * e), (x - 7 * e, y - d * 0.4)], 8 * e, B)
        tp.line([(x + 6 * e, y - 24 * e), (x + 8 * e, y - 12 * e + d), (x + 6 * e, y + d - 2)], 8 * e, B)
        tp.poly([(x - 12 * e, y - 24 * e), (x - 9 * e, y - 50 * e), (x + 9 * e, y - 50 * e), (x + 12 * e, y - 24 * e)], fill=ropa, outline=B, w=3 * e)
        for q in (-1, 1):
            tp.line([(x + q * 9 * e, y - 46 * e), (x + q * 15 * e, y - 62 * e)], 5 * e, B)
        tp.circle(x, y - 62 * e, 13 * e, fill=piel, outline=B, w=3 * e)
        tp.poly([(x - 13 * e, y - 62 * e), (x - 10 * e, y - 75 * e), (x + 10 * e, y - 75 * e), (x + 13 * e, y - 62 * e), (x, y - 69 * e)], fill=pelo, outline=B, w=2 * e)
        for q in (-1, 1):
            tp.circle(x + q * 4.6 * e, y - 60 * e, 1.8 * e, fill=B)
    R = ((90, 130, 190), (200, 80, 60), (110, 160, 90), (220, 160, 60), (140, 90, 160))
    H_ = ((90, 60, 40), (60, 40, 30), (190, 140, 80), (120, 70, 40), (50, 40, 40))
    if k == 0:
        tp.rect(40, 82, 440, 360, fill=(230, 206, 176))
        tubos(136, 218)
        tp.rect(40, 296, 440, 360, fill=(170, 130, 96))
        chico(136, 316, 0.98, (60, 70, 110), (110, 70, 40), 0)
        for f in range(2):
            for i in range(5 if f else 5):
                x = 262 + i * 38 - (0 if f else 0)
                y = 214 + f * 122
                u = 0.5 + 0.5 * math.sin(t * 5 + i * 1.3 + f * 2)
                h = 9 + 17 * u
                tp.poly([(x - 16, y + 20), (x + 16, y + 20), (x + 16, y + 20 - h), (x - 16, y + 17)], fill=(200, 140, 90), outline=B, w=3)
                tp.line([(x - 16, y + 17), (x + 17, y + 19 - h)], 6, (120, 70, 44))
                chico(x, y + 15 - h * 0.6, 0.92, R[(i + f * 2) % 5], H_[(i * 2 + f) % 5], 3 * u)
        tp.line([(212, 238), (440, 238)], 5, (120, 70, 44))
    elif k == 1:
        tp.rect(40, 82, 440, 360, fill=(190, 176, 170))
        tubos(136, 218, False)
        tp.rect(40, 296, 440, 360, fill=(140, 110, 90))
        chico(136, 316, 0.98, (60, 70, 110), (110, 70, 40), 0)
        tp.text(334, 108 + 2 * s, "¿Y EL AIRE?", "arialblack", 25, (190, 50, 40))
        for f in range(3):
            for i in range(2):
                chico(292 + i * 86 + (f % 2) * 14, 226 + f * 56 + 1.6 * math.sin(t * 3 + i + f), 1.0, R[(i * 2 + f) % 5], H_[(i + f) % 5], 0, True)
        tp.line([(232, 232), (440, 232)], 5, (120, 70, 44))
        for i in range(3):
            u = (t * 0.5 + i / 3) % 1
            tp.text(310 + 80 * u, 192 - 44 * u, "Z", "arialblack", 16 + 14 * u, (90, 60, 90))
    else:
        tp.rect(40, 82, 440, 360, fill=(250, 226, 170))
        tubos(136, 218)
        tp.rect(40, 296, 440, 360, fill=(190, 140, 96))
        chico(136, 316, 0.98, (60, 70, 110), (110, 70, 40), 0)
        g = 1.6 * math.sin(t * 40)
        tp.line([(220, 270), (252, 270 + g)], 26, B)
        tp.line([(220, 270), (252, 270 + g)], 18, (190, 198, 214))
        tp.rect(250, 226 + g, 392, 318 + g, fill=(70, 140, 130), outline=B, w=6, r=14)
        for i in range(5):
            tp.line([(274 + i * 24, 238 + g), (274 + i * 24, 306 + g)], 5, (50, 110, 104))
        tp.circle(392, 272 + g, 25, fill=(214, 220, 232), outline=B, w=5)
        for i in range(3):
            a = t * 14 + i * 2.09
            tp.line([(392, 272 + g), (392 + 21 * math.cos(a), 272 + g + 21 * math.sin(a))], 7, B)
        for x in (274, 368):
            tp.rect(x - 13, 318, x + 13, 330, fill=B)
        tp.line([(322, 226), (322, 176), (372, 176), (372, 156)], 6, B)
        tp.rect(354, 126, 390, 158, fill=WHITE, outline=B, w=4, r=5)
        for q in (-7, 7):
            tp.line([(372 + q, 126), (372 + q, 112)], 5, B)
        if int(t * 6) % 2:
            for q in (-26, 0, 26):
                tp.line([(372 + q, 106), (372 + q * 1.4, 92)], 4, (230, 140, 30))
        P.notas(tp, t, 220, 320, 126, 190, 3, (190, 50, 40), 0.9)


SPEC = P.spec(
    675, "lacre", "epica", ['HACÍAN FALTA', 'ONCE PERSONAS', 'PARA TOCARLO'], 'Una en las', 'once personas', '¿¡ONCE!?',
    fondos=[(None, 108), ('Si los pisa', 157), ('Asi fue', 81)],
    poses=[(None, 'señala'), ('once personas', 'susto'), ('Una en las', 'explica'), ('Paso en', 'explica'), ('Si los pisa', 'susto'), ('Asi fue', 'explica'), ('motor', 'festeja'), ('Vos tocarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Una en las', 'Si los pisa', 'VEINTE FUELLES,', 'AÑO 1361'), ('Si los pisa', 'Asi fue', 'SIN AIRE NO', 'HAY MÚSICA'), ('Asi fue', 'Vos tocarias', 'HASTA QUE LLEGÓ', 'EL MOTOR')],
    preg=('Vos tocarias', '¿Vos tocarías', 'o pisarías?'),
    lado='izq', transicion='fundido', ambiente='notas', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'c': 'Si los pisad', 'm': 'motor el'})
