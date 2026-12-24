"""721 La última trompeta."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=721, nombre='La última trompeta', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 78),
           texto='¡En un abrir y cerrar de ojos! Esa frase está en la Biblia… y habla de una trompeta. La escribió Pablo, en la primera carta a los Corintios: en un momento, en un abrir y cerrar de ojos, a la final trompeta. En otra carta la llama: trompeta de Dios. O sea que, para Pablo, el gran final ¡va a tener música! ¿Cómo te la imaginás?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("e", "o"), 2.3)
    B = (76, 34, 26)
    P.tit(tp, w, ("¡PARPADEÁ!", "LA CARTA DE PABLO", "¡TA-TA-TÁ!")[k], AC, m=44)
    s = math.sin(t * 2.4)
    oro = (246, 196, 90)
    if k == 0:
        tp.rect(40, 82, 440, 360, fill=(240, 204, 150))
        q = (t * 0.75) % 1
        a = 1 if q < 0.6 else abs(q - 0.8) / 0.2
        for d in (-1, 1):
            cx, cy = 240 + d * 96, 214
            h = 48 * a
            tp.poly([(cx + 74 * math.cos(i * math.pi / 20), cy - (h if i <= 20 else h) * math.sin(i * math.pi / 20)) for i in range(40)], fill=WHITE, outline=B, w=6)
            if h > 14:
                r = min(28, h - 6)
                tp.circle(cx, cy, r, fill=(120, 76, 44), outline=B, w=4)
                tp.circle(cx, cy, r * 0.5, fill=(26, 20, 22))
                tp.circle(cx + 7, cy - 8, 5, fill=WHITE)
            for i in range(-2, 3):
                x = cx + i * 26
                y = cy - h * math.sqrt(max(0, 1 - (i * 26 / 74) ** 2)) if a > 0.3 else cy + 4
                tp.line([(x, y), (x + i * 5, y - 20 if a > 0.3 else y + 18)], 6, B)
            tp.line(P.suave([(cx - 66, cy - 74), (cx, cy - 92), (cx + 66, cy - 74), (cx, cy - 90)])[:-9], 13, B)
        tp.text(240, 316, "UN MOMENTO…" if a > 0.5 else "¡YA!", "arialblack", 34, (190, 50, 40))
    elif k == 1:
        tp.rect(40, 82, 440, 360, fill=(120, 80, 70))
        tp.rect(300, 100, 416, 214, fill=(60, 60, 110), outline=B, w=6)
        tp.circle(380, 134, 14, fill=(255, 240, 200))
        P.figura(tp, 150, 350, 1.02, (170, 80, 60), pelo=(110, 100, 94), brazos=(24, 40 + 4 * s), codos=(30, 50), boca=0.0, falda="larga", largo=False, barba=(110, 100, 94), faja=oro, borde=B)
        tp.rect(66, 286, 430, 360, fill=(160, 104, 64), outline=B, w=6)
        P.rollo(tp, 200, 236, 330, 292, ["A LA FINAL", "TROMPETA"], B, 15)
        x, y = 206 + 8 * math.sin(t * 7), 232 + 3 * math.cos(t * 7)
        tp.line([(x, y), (x + 20, y - 40)], 6, WHITE)
        tp.rect(372, 250, 390, 288, fill=(250, 240, 210), outline=B, w=4)
        f = 3 * math.sin(t * 13)
        tp.poly(P.suave([(381, 216 + f), (390, 236), (381, 248), (372, 236)]), fill=(255, 190, 70), outline=(230, 110, 40), w=3)
        P.nota(tp, 262, 176 + 5 * s, 1.0, oro)
        P.nota(tp, 224, 156 - 5 * s, 0.8, oro)
    else:
        tp.rect(40, 82, 440, 360, fill=(120, 170, 220))
        for i in range(14):
            q = i * math.pi / 7 + t * 0.25
            tp.poly([(min(440, max(40, 240 + r * math.cos(a))), min(360, max(82, 206 + r * math.sin(a)))) for r, a in ((0, 0), (330, q), (330, q + 0.2))], fill=(250, 226, 150))
        for x, y, r in ((70, 330, 30), (110, 340, 36), (160, 346, 30), (330, 344, 32), (380, 336, 38), (420, 330, 28)):
            tp.ellipse(max(40, x - r), y - r * 0.8, min(440, x + r), min(360, y + r * 0.8), fill=WHITE)
        a = 1 + 0.03 * math.sin(t * 9)
        P.trompeta(tp, 236, 216, 1.12 * a, oro, B, -16)
        for i in range(3):
            u = (t * 0.8 + i / 3) % 1
            tp.arc(352, 184, 30 + 46 * u, -60, 34, 6, (190, 50, 40))
        P.notas(tp, t, 90, 200, 176, 128, 3, (190, 50, 40), 0.85)


SPEC = P.spec(
    721, "lacre", "epica", ['UN ABRIR Y', 'CERRAR DE OJOS', '… Y SUENA'], 'La escribio', 'de una trompeta', '¿¡UNA TROMPETA!?',
    fondos=[(None, 129), ('En otra carta', 107), ('O sea', 164)],
    poses=[(None, 'señala'), ('de una trompeta', 'susto'), ('La escribio', 'explica'), ('en un momento', 'explica'), ('En otra carta', 'explica'), ('O sea', 'festeja'), ('Como te', 'señala')],
    dibujo=dibujo,
    tarjetas=[('La escribio', 'En otra carta', '1 CORINTIOS 15:52:', 'LA FINAL TROMPETA'), ('En otra carta', 'O sea', '1 TESALONICENSES 4:', 'TROMPETA DE DIOS'), ('O sea', 'Como te', '¡EL GRAN FINAL', 'TIENE MÚSICA!')],
    preg=('Como te', '¿Cómo te', 'la imaginás?'),
    lado='der', transicion='barrido', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'e': 'La escribió', 'o': 'O sea'})
