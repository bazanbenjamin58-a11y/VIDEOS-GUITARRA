"""440 El artista revelación de setenta y dos años."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=440, nombre='El artista revelación de setenta y dos años', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 66),
           texto='¡Ganó el premio al mejor artista nuevo… a los setenta y dos años! Ibrahim Ferrer cantaba en Cuba desde chico, pero ya se había retirado, y lustraba zapatos. Un día lo buscaron para grabar con Buena Vista Social Club. ¡Y el mundo lo descubrió! ¿Todavía creés que es tarde?')


def dibujo(tp, w, h, t, ki):
    c = t % 5
    a = t < TT["x"] - 0.1 if TT else c < 2.4
    P.tit(tp, w, "ANTES" if a else "¡DESPUÉS!", AC)
    B, piel = (24, 18, 14), (112, 74, 50)
    if a:
        tp.rect(34, 82, 446, 360, fill=(250, 214, 150))
        for x, col in ((34, (90, 180, 190)), (171, (240, 150, 110)), (308, (240, 200, 90))):
            tp.rect(x, 90, x + 138, 300, fill=col, outline=B, w=3)
            tp.rect(x + 42, 170, x + 96, 300, fill=P.lerp3(col, B, 0.45), outline=B, w=3, r=20)
            for d in (30, 84):
                tp.rect(x + d, 106, x + d + 24, 146, fill=(250, 244, 230), outline=B, w=3)
        tp.rect(34, 300, 446, 360, fill=(206, 176, 140))
        x, y = 150, 214
        tp.rect(x - 34, 292, x + 24, 318, fill=(120, 76, 44), outline=B, w=4, r=4)
        tp.line([(x - 6, 286), (x + 44, 296), (x + 40, 340), (x + 62, 342)], 17, B)
        tp.line([(x - 6, 286), (x + 44, 296), (x + 40, 340), (x + 58, 342)], 11, (110, 90, 70))
        tp.rect(x - 28, 226, x + 24, 294, fill=(250, 246, 236), outline=B, w=4, r=12)
        tp.circle(x + 4, 202, 25, fill=piel, outline=B, w=4)
        tp.poly(P.suave([(x - 24, 196), (x - 12, 172), (x + 14, 170), (x + 28, 186), (x + 44, 194), (x + 20, 198)]), fill=(90, 110, 130), outline=B, w=3)
        tp.circle(x + 14, 204, 3, fill=B)
        tp.arc(x + 12, 210, 8, 20, 130, 3, B)
        m = 15 * math.sin(t * 13)
        tp.line([(x + 6, 240), (x + 46, 268), (x + 96 + m, 292)], 14, B)
        tp.line([(x + 6, 240), (x + 46, 268), (x + 96 + m, 292)], 9, piel)
        tp.rect(262, 322, 372, 346, fill=(150, 98, 56), outline=B, w=4, r=4)
        z = P.suave([(262, 312), (268, 286), (300, 284), (316, 298), (352, 300), (362, 314), (360, 322), (264, 322)])
        tp.poly(z, fill=(70, 40, 30), outline=B, w=4)
        tp.line([(284, 294), (300, 292)], 5, (200, 160, 130))
        tp.rect(x + 84 + m, 280, x + 122 + m, 296, fill=(236, 200, 70), outline=B, w=3, r=6)
        if math.cos(t * 13) > 0.4:
            for i in range(4):
                q = i * math.pi / 2 + 0.4
                tp.line([(338 + 5 * math.cos(q), 282 + 5 * math.sin(q)), (338 + 14 * math.cos(q), 282 + 14 * math.sin(q))], 4, WHITE)
    else:
        tp.rect(34, 82, 446, 360, fill=(60, 26, 40))
        P.rayos(tp, 240, 214, 66, 118, 18, (120, 56, 50), t * 0.5, 14)
        tp.rect(34, 330, 446, 360, fill=(130, 74, 44))
        P.monigote(tp, 178, 346, 1.52, (250, 246, 236), pelo=(112, 74, 50), piel=piel, brazos=(20, 128 + 5 * math.sin(t * 5)), boca=0.4 + 0.5 * abs(math.sin(t * 7)), pant=(50, 50, 66))
        x, y = 178, 346 - 116 * 1.52
        tp.poly(P.suave([(x - 32, y - 6), (x - 26, y - 34), (x + 14, y - 40), (x + 32, y - 18), (x + 44, y - 8), (x + 10, y - 10)]), fill=(90, 110, 130), outline=B, w=4)
        tp.line([(x - 14, y + 13), (x + 14, y + 13)], 4, (240, 240, 240))
        g = 5 * math.sin(t * 4)
        x, y = 330, 236 + g
        tp.poly([(x - 26, y + 66), (x + 26, y + 66), (x + 34, y + 88), (x - 34, y + 88)], fill=(90, 56, 36), outline=B, w=4)
        tp.poly([(x - 9, y + 30), (x + 9, y + 30), (x + 16, y + 66), (x - 16, y + 66)], fill=(230, 170, 60), outline=B, w=3)
        tp.poly(P.suave([(x - 12, y + 34), (x - 20, y + 10), (x - 54, y - 34), (x - 40, y - 54), (x - 8, y - 48), (x + 34, y - 60), (x + 58, y - 40), (x + 22, y + 8), (x + 12, y + 34)]), fill=(255, 206, 80), outline=B, w=5)
        tp.ellipse(x - 38, y - 52, x + 44, y - 26, fill=(190, 130, 40), outline=B, w=3)
        tp.text(x, y + 78, "NUEVO", "arialblack", 14, (255, 226, 130))
        for i in range(7):
            u = (t * 0.6 + i / 7) % 1
            q = i * 0.9
            tp.circle(x + (30 + 56 * u) * math.cos(q), y - 20 + (30 + 56 * u) * math.sin(q) * 0.8, 4 * (1 - u) + 1, fill=(255, 236, 160))


SPEC = P.spec(
    440, "oro", "bossa", ['ARTISTA NUEVO', '¡A LOS SETENTA', 'Y DOS AÑOS!'], 'Ibrahim', 'nuevo', '¡A LOS 72!',
    fondos=[(None, 98), ('lustraba', 100), ('mundo', 91)],
    poses=[(None, 'señala'), ('nuevo', 'susto'), ('Ibrahim', 'explica'), ('lustraba', 'explica'), ('mundo', 'festeja'), ('Todavia', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Ibrahim', 'lustraba', 'IBRAHIM FERRER,', 'CANTANTE CUBANO'), ('lustraba', 'mundo', 'LUSTRABA ZAPATOS', 'Y LO LLAMARON'), ('mundo', 'Todavia', 'LATIN GRAMMY 2000:', 'ARTISTA NUEVO')],
    preg=('Todavia', '¿Todavía creés', 'que es tarde?'),
    lado='izq', transicion='circulo', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'mundo'})
