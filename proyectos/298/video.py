"""298 Grabó el disco él solo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=298, nombre='Grabó el disco él solo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 66),
           texto='¡Grabó un disco entero él solo, en seis días! En mil novecientos noventa y cuatro, Dave Grohl tocó la batería, el bajo, las guitarras, y también cantó. Repartió unos casetes, y para que nadie supiera que era él, lo firmó como una banda: ¡Foo Fighters! ¿Qué instrumento tocarías vos?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "BANDA DE UNO", AC)
    k = 1 + int((t % 4.2) / 0.55)
    ropa, pelo = (214, 62, 70), (74, 48, 32)
    for j, c in enumerate(((70, 220, 255), (255, 120, 200), (255, 214, 90))):
        x = 92 + j * 148
        tp.poly([(x - 10, 78), (x + 10, 78), (x + 58, 356), (x - 58, 356)], fill=P.lerp3(c, CARD, 0.82))
    g = 10 * math.sin(t * 11)
    if k >= 1:
        P.monigote(tp, 92, 330, 1.0, ropa, pelo, brazos=(62 + g, 62 - g), boca=0.2, borde=(12, 14, 20))
        for dx, dy, r in ((-46, 282, 20), (46, 282, 20)):
            tp.ellipse(92 + dx - r, dy - 9, 92 + dx + r, dy + 9, fill=(240, 240, 244), outline=(90, 200, 230), w=4)
        tp.circle(92, 322, 34, fill=(240, 240, 244), outline=(90, 200, 230), w=6)
        tp.text(92, 322, "1", "arialblack", 30, (30, 40, 60))
        for s in (-1, 1):
            tp.ellipse(92 + s * 56 - 22, 236 + s * 0.4 * g - 5, 92 + s * 56 + 22, 236 + s * 0.4 * g + 5, fill=(255, 210, 90))
    if k >= 2:
        P.monigote(tp, 240, 352, 1.12, ropa, pelo, brazos=(30, 150 + g), boca=0.5 + 0.4 * math.sin(t * 13), borde=(12, 14, 20))
        tp.line([(266, 352), (266, 232), (256, 222)], 5, (190, 196, 210))
        tp.circle(253, 219, 9, fill=(120, 126, 140))
    if k >= 3:
        P.monigote(tp, 388, 352, 1.12, ropa, pelo, brazos=(70, 40 + g), boca=0.3, borde=(12, 14, 20))
        guitar(tp, 384, 286, 0.18, 50, "crema")
    P.notas(tp, t, 150, 340, 200, 96, 4, AC, 0.6)


SPEC = P.spec(
    298, "cian", "rock", ['GRABÓ UN DISCO', 'ÉL SOLO, EN', 'SEIS DÍAS'], 'Dave', 'solo', '¡ÉL SOLO!',
    fondos=[(None, 96), ('Repartio', 117), ('Foo', 103)],
    poses=[(None, 'señala'), ('solo', 'susto'), ('Dave', 'explica'), ('Repartio', 'explica'), ('Foo', 'festeja'), ('Que instrumento', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Dave', 'Repartio', 'DAVE GROHL TOCÓ', 'CASI TODO'), ('Repartio', 'lo firmo', 'REPARTIÓ CASETES', 'DE INCÓGNITO'), ('lo firmo', 'Que instrumento', 'PARECÍA UNA BANDA:', 'FOO FIGHTERS')],
    preg=('Que instrumento', '¿Qué instrumento', 'tocarías vos?'),
    lado='izq', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
