"""492 El baterista que toca lo mismo 169 veces."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=492, nombre='El baterista que toca lo mismo 169 veces', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 66),
           texto='¡En esta obra, un músico toca lo mismo ciento sesenta y nueve veces! Es el Bolero de Ravel, y es el redoblante. Empieza solito, casi sin sonido. Se van sumando los demás, cada vez más fuerte, ¡y él no cambia nada! Si se apura, arruina a todos. ¿Te aguantarías quince minutos así?')


def dibujo(tp, w, h, t, ki):
    B = (40, 26, 10)
    n = int(max(1, min(169, 1 + t * 11)))
    P.tit(tp, w, "VUELTA %d DE 169" % n, AC, m=38)
    e = min(1, t / 15)
    # redoblante
    x, y = 130, 250
    g = math.sin(t * 22)
    tp.line([(x - 40, y + 44), (x + 34, y + 104)], 6, (150, 154, 166))
    tp.line([(x + 40, y + 44), (x - 34, y + 104)], 6, (150, 154, 166))
    tp.rect(x - 74, y - 10, x + 74, y + 44, fill=(196, 50, 46), outline=B, w=5, r=6)
    for i in range(6):
        tp.line([(x - 62 + i * 25, y - 8), (x - 62 + i * 25, y + 42)], 4, (250, 220, 130))
    tp.ellipse(x - 78, y - 32, x + 78, y + 12, fill=(250, 246, 236), outline=B, w=5)
    for s in (-1, 1):
        k = max(0, s * g)
        px, py = x + s * 22, y - 12 - 30 * k
        tp.line([(px, py), (px + s * 58, py - 62)], 8, B)
        tp.line([(px, py), (px + s * 58, py - 62)], 5, (214, 160, 90))
        tp.circle(px, py, 7, fill=(214, 160, 90), outline=B, w=2)
        if k < 0.15:
            tp.arc(x + s * 22, y - 12, 20, 200, 340, 3, AC)
    # la orquesta va creciendo
    cols = ((90, 150, 210), (110, 180, 110), (230, 150, 60), (190, 90, 160), (220, 80, 70), (250, 200, 70))
    noms = ("FLAUTA", "OBOE", "SAXO", "CUERDAS", "TROMPETAS", "TODOS")
    for i in range(6):
        k = max(0, min(1, e * 6.6 - i))
        yy = 342 - i * 41
        tp.rect(236, yy - 30, 444, yy, fill=(238, 228, 206), r=6)
        if k > 0:
            L = (60 + 146 * (i + 1) / 6) * smooth(k)
            L += 5 * math.sin(t * 9 + i) * k
            tp.rect(238, yy - 28, 238 + max(8, min(204, L)), yy - 2, fill=cols[i], r=6)
        tp.text(296, yy - 15, noms[i], "arialblack", 15, B if k > 0.2 else (170, 156, 130))
    P.notas(tp, t, 60, 200, 186, 96, 3, AC, 0.5 + 0.5 * e)


SPEC = P.spec(
    492, "oro", "vals", ['TOCA LO MISMO', '169 VECES', 'SIN PARAR'], 'Bolero', 'sesenta', '¡169!',
    fondos=[(None, 91), ('Empieza', 129), ('fuerte', 142)],
    poses=[(None, 'señala'), ('sesenta', 'susto'), ('Bolero', 'explica'), ('Empieza', 'explica'), ('cambia', 'festeja'), ('aguantarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Bolero', 'Empieza', 'BOLERO DE RAVEL,', 'PARÍS, 1928'), ('Empieza', 'apura', 'SE SUMAN TODOS,', 'CADA VEZ MÁS FUERTE'), ('apura', 'aguantarias', 'EL REDOBLANTE', 'NO SE PUEDE APURAR')],
    preg=('aguantarias', '¿Aguantarías', '15 minutos así?'),
    lado='izq', transicion='circulo', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
