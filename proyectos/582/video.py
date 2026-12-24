"""582 La canción de Friends duraba 45 segundos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=582, nombre='La canción de Friends duraba 45 segundos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 74),
           texto='¡El tema de Friends no era una canción entera! The Rembrandts habían grabado solo unos cuarenta y cinco segundos, para la tele. Pero en una radio de Nashville la copiaron tres veces seguidas, armaron un tema completo, y explotó el teléfono. La banda tuvo que volver al estudio a escribirle el resto. ¿Te sale el aplauso del principio?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("n", "b"), 2.3)
    B = (24, 46, 52)
    P.tit(tp, w, ("0:45 Y CHAU", "COPIAR, PEGAR, PEGAR", "¡AHORA SÍ!")[k], AC, m=36)
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(190, 150, 210))
        tp.rect(44, 318, 446, 360, fill=(150, 100, 80))
        tp.rect(276, 108, 430, 222, fill=(70, 60, 70), outline=B, w=6, r=10)
        tp.rect(290, 120, 416, 210, fill=(120, 210, 230), outline=B, w=3, r=6)
        tp.poly([(320, 144), (386, 144), (394, 196), (312, 196)], fill=(236, 140, 60), outline=B, w=3)
        q = (t * 0.45) % 1 if not TT else min(1, max(0, (t - 0.6) / 5))
        tp.text(353, 170, "0:%02d" % int(45 * q), "arialblack", 26, WHITE)
        tp.line([(353, 222), (353, 250)], 7, B)
        tp.rect(300, 250, 406, 262, fill=(120, 80, 60), outline=B, w=3)
        for x in (310, 396):
            tp.line([(x, 262), (x, 330)], 7, B)
        tp.rect(66, 254, 262, 338, fill=(230, 120, 60), outline=B, w=5, r=16)
        for x in (54, 240):
            tp.rect(x, 246, x + 32, 344, fill=(240, 140, 76), outline=B, w=5, r=12)
        a = 1 if (t * 2.4) % 1 < 0.35 else 0
        for i, (x, ro, pe) in enumerate(((116, (90, 130, 200), (60, 40, 34)), (164, (240, 220, 110), (240, 200, 110)), (212, (110, 180, 130), (110, 66, 44)))):
            P.monigote(tp, x, 306, 0.86, ro, pelo=pe, brazos=(70 if a else 44, 70 if a else 44), boca=0.8, borde=B)
        if a:
            for i in range(3):
                P.rayos(tp, 116 + i * 48, 182, 12, 22, 8, (255, 236, 130), t, 4)
        tp.rect(62, 98, 250, 138, fill=WHITE, outline=B, w=4, r=10)
        tp.text(156, 118, "¡CLAP CLAP CLAP!", "arialblack", 15.5, (206, 80, 60))
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(40, 60, 84))
        n = min(3, 1 + int((t - TT["c"]) / 0.45)) if TT and t > TT["c"] else 1 if TT else 1 + int((t % 2.3) / 0.7) % 3
        for i in range(3):
            x = 60 + i * 128
            if i < n:
                tp.rect(x, 118, x + 118, 214, fill=((110, 210, 200), (255, 206, 100), (250, 140, 120))[i], outline=B, w=5, r=8)
                for j in range(12):
                    h = 8 + 24 * abs(math.sin(j * 1.3 + 0.5))
                    tp.line([(x + 12 + j * 8.6, 158 - h * 0.9), (x + 12 + j * 8.6, 158 + h * 0.9)], 4.6, B)
                tp.text(x + 59, 200, "0:45", "arialblack", 17, B)
            else:
                tp.rect(x, 118, x + 118, 214, fill=(54, 78, 104), outline=(90, 116, 144), w=3, r=8)
        tp.rect(60, 224, 434, 240, fill=(20, 32, 46), outline=B, w=3, r=6)
        u = (t * 0.4) % 1
        tp.rect(62, 226, 62 + 370 * min(u, n / 3), 238, fill=(120, 230, 210), r=4)
        P.monigote(tp, 120, 350, 0.72, (250, 200, 90), pelo=(90, 56, 40), brazos=(110, 40), boca=0.8, borde=B)
        tp.arc(120, 268, 23, 190, 350, 5, (230, 90, 80))
        for i, x in enumerate((236, 306, 376)):
            b = 3 * math.sin(t * 40 + i) if (t * 1.2 + i * 0.3) % 1 < 0.6 else 0
            tp.rect(x - 24 + b, 306, x + 24 + b, 346, fill=(230, 80, 76), outline=B, w=4, r=6)
            tp.circle(x + b, 326, 10, fill=WHITE, outline=B, w=2)
            for g_, col_ in ((15, B), (8, (230, 80, 76))):
                tp.line([(x - 27 + b, 302), (x - 20 + b, 293), (x + 20 + b, 293), (x + 27 + b, 302)], g_, col_)
        tp.text(306, 262, "¡RING, RING!", "arialblack", 19, (255, 226, 120))
    else:
        tp.rect(44, 82, 446, 360, fill=(250, 214, 150))
        tp.rect(44, 316, 446, 360, fill=(180, 120, 84))
        s = math.sin(t * 4)
        P.figura(tp, 114, 350, 0.96, (70, 90, 130), pelo=(90, 60, 44), brazos=(0, 0), boca=0.4 + 0.5 * abs(s), falda=None, largo=False, pant=(50, 54, 80), guita="acustica", lentes=True, borde=B)
        P.figura(tp, 284, 350, 0.96, (150, 70, 80), pelo=(50, 36, 34), brazos=(0, 0), boca=0.4 + 0.5 * abs(math.cos(t * 4)), falda=None, largo=False, pant=(60, 50, 60), guita="electrica", borde=B)
        tp.rect(140, 94, 340, 132, fill=WHITE, outline=B, w=4, r=10)
        q = min(1, max(0, (t - TT["b"]) / 2.0)) if TT else (t % 2.3) / 2.3
        m_ = int(45 + 143 * q)
        tp.text(240, 113, "%d:%02d" % (m_ // 60, m_ % 60), "arialblack", 27, (206, 80, 60) if q < 1 else (30, 140, 110))
        P.notas(tp, t, 180, 236, 160, 236, 3, (30, 140, 130), 0.9)


SPEC = P.spec(
    582, "turquesa", "rock", ['EL TEMA DE', 'FRIENDS NO', 'ESTABA ENTERO'], 'segundos', 'entera', '¿¡FALTABA!?',
    fondos=[(None, 102), ('Nashville', 117), ('volver', 87)],
    poses=[(None, 'señala'), ('entera', 'susto'), ('segundos', 'explica'), ('Nashville', 'explica'), ('exploto', 'festeja'), ('aplauso', 'señala')],
    dibujo=dibujo,
    tarjetas=[('segundos', 'Pero en', 'SOLO 45 SEGUNDOS', 'PARA LA TELE'), ('Pero en', 'La banda', 'UNA RADIO LA PEGÓ', 'TRES VECES'), ('La banda', 'Te sale', 'VOLVIERON A', 'TERMINARLA')],
    preg=('Te sale', '¿Te sale', 'el aplauso?'),
    lado='izq', transicion='barrido', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'n': 'Nashville', 'c': 'copiaron', 'b': 'La banda'})
