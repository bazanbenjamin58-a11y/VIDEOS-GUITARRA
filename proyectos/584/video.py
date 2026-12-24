"""584 La sinfonía para pedir vacaciones."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=584, nombre='La sinfonía para pedir vacaciones', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 62),
           texto='¡Esta sinfonía se escribió para pedir vacaciones! El príncipe Esterházy no dejaba que sus músicos volvieran a casa, y ya extrañaban. Entonces Haydn inventó un final distinto: uno por uno, cada músico apagaba su vela y se iba. Al final quedaron dos violines solos. Cuentan que el príncipe entendió, ¡y al otro día volvieron todos! ¿Vos cómo lo pedirías?')


def dibujo(tp, w, h, t, ki):
    B = (60, 36, 24)
    if TT:
        n = 0 if t < TT["u"] else min(4, 1 + int((t - TT["u"]) / max(0.3, (TT["d"] - TT["u"]) / 4)))
        fin = t > TT["f"]
    else:
        n = int(t * 1.1) % 6
        fin = n == 5
        n = min(4, n)
    P.tit(tp, w, "¡A CASA!" if fin else ("QUEDAN DOS…" if n == 4 else "SEIS MÚSICOS" if n == 0 else "QUEDAN %d" % (6 - n)), AC, m=42)
    if fin:
        tp.rect(40, 82, 440, 360, fill=(250, 216, 150))
        P.rayos(tp, 350, 140, 34, 50, 14, (255, 240, 190), t, 7)
        tp.circle(350, 140, 27, fill=(255, 226, 120))
        tp.poly([(40, 250), (150, 210), (280, 244), (440, 200), (440, 360), (40, 360)], fill=(150, 180, 100))
        tp.rect(40, 316, 440, 360, fill=(200, 160, 110))
        s = t * 5
        y = 262 - 2 * abs(math.sin(t * 6))
        tp.rect(130, y - 62, 360, y + 40, fill=(120, 60, 60), outline=B, w=5, r=14)
        for i in range(4):
            x = 164 + i * 54
            tp.rect(x - 20, y - 46, x + 20, y + 4, fill=(255, 236, 190), outline=B, w=4, r=5)
            tp.circle(x, y - 18, 13, fill=(244, 204, 170), outline=B, w=2.6)
            tp.arc(x, y - 20, 11, 180, 360, 7, (240, 236, 230))
            for d in (-1, 1):
                tp.circle(x + d * 4.4, y - 18, 1.8, fill=B)
            tp.arc(x, y - 15, 5, 10, 170, 2.6, B)
        for x in (176, 314):
            tp.circle(x, 320, 31, fill=(180, 120, 70), outline=B, w=5)
            for j in range(4):
                a = s + j * math.pi / 4
                tp.line([(x - 27 * math.cos(a), 320 - 27 * math.sin(a)), (x + 27 * math.cos(a), 320 + 27 * math.sin(a))], 4, B)
            tp.circle(x, 320, 7, fill=B)
        P.notas(tp, t, 60, 300, 180, 116, 5, (190, 60, 50), 0.9)
        return
    tp.rect(40, 82, 440, 360, fill=(74, 48, 58) if n < 4 else (52, 34, 46))
    for x in (78, 402):
        tp.line([(x, 82), (x, 118)], 4, (190, 140, 70))
        tp.poly([(x - 20, 118), (x + 20, 118), (x + 12, 134), (x - 12, 134)], fill=(214, 160, 80), outline=B, w=3)
    tp.rect(40, 322, 440, 360, fill=(120, 76, 54))
    orden = (0, 5, 1, 4)
    for i in range(6):
        x = 70 + i * 62
        ido = i in orden[:n]
        y = 340
        luz = not ido
        if luz:
            tp.circle(x + 22, 226, 27 + 2 * math.sin(t * 9 + i), fill=(140, 90, 66))
        if not ido:
            P.monigote(tp, x - 6, y, 0.74, ((80, 100, 160), (150, 70, 70), (90, 130, 90), (140, 90, 150), (190, 120, 60), (70, 120, 140))[i], pelo=(240, 236, 230), brazos=(34 + 10 * math.sin(t * 5 + i), 40), boca=-0.2, borde=B)
            z = P.giro(x - 2, y - 56, 0.5, 60 + 5 * math.sin(t * 5 + i))
            tp.poly(P.suave([z(-14, 20), z(-9, 0), z(-13, -18), z(0, -26), z(13, -18), z(9, 0), z(14, 20), z(0, 28)]), fill=(190, 110, 60), outline=B, w=3)
            tp.line([z(0, -24), z(0, -58)], 5, B)
        else:
            tp.rect(x - 24, 296, x + 12, 302, fill=(160, 104, 70), outline=B, w=3)
            for d in (-20, 8):
                tp.line([(x + d, 302), (x + d, 340)], 5, B)
        tp.line([(x + 22, 262), (x + 22, 340)], 5, (190, 140, 70))
        tp.rect(x + 17, 240, x + 27, 264, fill=(250, 240, 216), outline=B, w=2.6)
        if luz:
            f = 2 * math.sin(t * 13 + i * 2)
            tp.poly(P.suave([(x + 17, 236), (x + 22 + f, 216), (x + 27, 236), (x + 22, 241)]), fill=(255, 200, 80))
        else:
            for j in range(3):
                u = (t * 0.5 + j / 3 + i * 0.1) % 1
                tp.circle(x + 22 + 5 * math.sin(u * 7), 234 - 46 * u, 3 + 5 * u, fill=(120, 100, 110))


SPEC = P.spec(
    584, "lacre", "vals", ['PIDIÓ LAS', 'VACACIONES CON', 'UNA SINFONÍA'], 'Esterhazy', 'vacaciones', '¡VACACIONES!',
    fondos=[(None, 91), ('Haydn', 157), ('volvieron todos', 101)],
    poses=[(None, 'señala'), ('vacaciones', 'susto'), ('Esterhazy', 'explica'), ('uno por uno', 'explica'), ('volvieron todos', 'festeja'), ('Vos como', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Esterhazy', 'Haydn', 'EL PRÍNCIPE NO', 'LOS DEJABA IR'), ('Haydn', 'Cuentan', 'SOPLAN LA VELA', 'Y SE VAN'), ('Cuentan', 'Vos como', '¡AL OTRO DÍA,', 'A CASA!')],
    preg=('Vos como', '¿Cómo lo', 'pedirías vos?'),
    lado='der', transicion='fundido', ambiente='luces', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'u': 'uno por uno', 'd': 'dos violines', 'f': 'al otro dia'})
