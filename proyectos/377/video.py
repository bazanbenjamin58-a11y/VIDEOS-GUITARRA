"""377 La media para practicar de noche."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=377, nombre='La media para practicar de noche', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 68),
           texto='¡Una media te deja practicar de noche sin despertar a nadie! Metela abajo de las cuerdas, bien pegada al puente. El sonido queda seco y cortito, como de violín pellizcado. Vos escuchás cada nota, y los vecinos ni se enteran. ¡Y encima se nota enseguida si tocás desparejo! ¿A qué hora practicás vos?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "MODO NOCHE", AC)
    tp.rect(24, 84, 456, 356, fill=(206, 146, 84))
    for i in range(7):
        tp.line([(24, 104 + i * 40), (456, 108 + i * 40 + 5 * math.sin(i))], 2, (188, 128, 68))
    for r, c in ((78, (110, 66, 34)), (71, (240, 206, 150)), (64, (110, 66, 34)), (57, (40, 24, 18))):
        tp.circle(78, 220, r, fill=c) if r < 60 else tp.ellipse(max(24, 78 - r), 220 - r, 78 + r, 220 + r, fill=c)
    tp.rect(392, 146, 424, 294, fill=(74, 42, 26), outline=TINTA, w=4, r=6)
    m = 6 * math.sin(t * 2)
    tp.poly(P.suave([(300, 128 + m * 0.3), (340, 122 + m * 0.3), (356, 160), (352, 230), (366, 288), (344, 318), (298, 312), (274, 296), (300, 270), (308, 210), (298, 158)]), fill=(236, 80, 90), outline=TINTA, w=4)
    for y in (150, 182, 214, 246):
        tp.line([(306, y), (350, y - 2)], 9, (255, 240, 226))
    tp.poly(P.suave([(276, 296), (300, 286), (308, 312), (290, 314)]), fill=(255, 240, 226), outline=TINTA, w=2)
    n = int(t * 4) % 6
    f = (t * 4) % 1
    for s in range(6):
        y = 166 + s * 21.6
        a = 5 * max(0, 1 - f * 2.4) if s == n else 0
        tp.line([(24 + k * 19, y + a * math.sin(math.pi * k / 20) * math.sin(t * 60 + k)) for k in range(21)], 2 + s * 0.7, (250, 244, 226))
    x = 198
    tp.circle(x, 166 + n * 21.6, 15 - 6 * f, fill=(255, 214, 90), outline=TINTA, w=3)
    tp.circle(414, 112, 20, fill=(255, 236, 170))
    tp.circle(423, 106, 17, fill=(206, 146, 84))
    for j in range(3):
        k = (t * 0.5 + j / 3) % 1
        tp.text(204 + 60 * k + j * 5, 136 - 34 * k, "Z", "arialblack", 16 + 16 * k, (90, 56, 34))


SPEC = P.spec(
    377, "azul", "lofi", ['UNA MEDIA PARA', 'PRACTICAR DE', 'NOCHE'], 'Metela', 'media', '¿UNA MEDIA?',
    fondos=[(None, 120), ('El sonido', 89), ('Y encima', 114)],
    poses=[(None, 'señala'), ('media', 'susto'), ('Metela', 'explica'), ('El sonido', 'explica'), ('Y encima', 'festeja'), ('A que', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Metela', 'El sonido', 'ABAJO, PEGADA', 'AL PUENTE'), ('El sonido', 'Y encima', 'SECO Y CORTITO,', 'PIZZICATO'), ('Y encima', 'A que', 'SE NOTA SI TOCÁS', 'DESPAREJO')],
    preg=('A que', '¿A qué hora', 'practicás?'),
    lado='izq', transicion='fundido', ambiente='luces', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
