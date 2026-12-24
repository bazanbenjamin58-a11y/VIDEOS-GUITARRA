"""359 La ropa que sonaba al caminar."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=359, nombre='La ropa que sonaba al caminar', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 70),
           texto='¡En la Biblia hay una ropa que suena! El manto del sumo sacerdote llevaba campanitas de oro en todo el borde. Iban intercaladas: una campanita, una granada de colores, una campanita, una granada. Cuando entraba al lugar santo, ¡se lo escuchaba caminar! ¿Qué sonido te avisa que llegó alguien que querés?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "ÉXODO 28:33", AC)
    b = math.sin(t * 5)
    x = 240
    y = 6 * abs(b)
    for s in (-1, 1):
        tp.rect(x + s * 26 - 13, 318 - (10 * b * s if b * s > 0 else 0), x + s * 26 + 13, 352 - (10 * b * s if b * s > 0 else 0), fill=(226, 178, 140), outline=(20, 18, 14), w=4, r=8)
    tunica = [(x - 40, 164 - y), (x + 40, 164 - y), (x + 96 + 8 * b, 306 - y), (x - 96 + 8 * b, 306 - y)]
    tp.poly(tunica, fill=(50, 90, 190), outline=(20, 18, 14), w=5)
    for s in (-1, 1):
        tp.poly([(x + s * 36, 168 - y), (x + s * 52, 172 - y), (x + s * 96, 244 - y + 8 * b * s), (x + s * 72, 256 - y + 8 * b * s)], fill=(50, 90, 190), outline=(20, 18, 14), w=4)
        tp.circle(x + s * 88, 256 - y + 8 * b * s, 13, fill=(236, 188, 150), outline=(20, 18, 14), w=3)
    tp.rect(x - 32, 186 - y, x + 32, 240 - y, fill=(240, 196, 90), outline=(20, 18, 14), w=4, r=4)
    for i in range(12):
        c = ((220, 50, 60), (60, 180, 110), (70, 130, 230), (250, 240, 220), (160, 80, 190), (255, 150, 50))[(i * 5) % 6]
        tp.rect(x - 26 + (i % 3) * 18, 191 - y + (i // 3) * 12, x - 12 + (i % 3) * 18, 200 - y + (i // 3) * 12, fill=c, r=2)
    tp.circle(x, 128 - y, 36, fill=(236, 188, 150), outline=(20, 18, 14), w=5)
    tp.poly([(x - 30, 140 - y), (x + 30, 140 - y), (x + 18, 178 - y), (x, 188 - y), (x - 18, 178 - y)], fill=(230, 230, 226), outline=(20, 18, 14), w=3)
    tp.poly([(x - 40, 112 - y), (x - 32, 84 - y), (x + 32, 84 - y), (x + 40, 112 - y)], fill=(250, 246, 236), outline=(20, 18, 14), w=4)
    tp.rect(x - 28, 102 - y, x + 28, 112 - y, fill=(255, 206, 80))
    for s in (-1, 1):
        tp.circle(x + s * 13, 126 - y, 4.6, fill=(20, 18, 14))
    N = 11
    for i in range(N):
        u = i / (N - 1)
        px = x - 92 + 8 * b + 184 * u
        py = 312 - y + 4 * math.sin(i + t * 9)
        if i % 2 == 0:
            d = 5 * math.sin(t * 11 + i)
            tp.poly([(px - 4 + d * 0.3, py - 8), (px + 4 + d * 0.3, py - 8), (px + 11 + d, py + 13), (px - 11 + d, py + 13)], fill=(255, 206, 80), outline=(20, 18, 14), w=2)
            tp.circle(px + d * 1.3, py + 16, 4, fill=(190, 120, 20))
        else:
            tp.circle(px, py + 3, 9, fill=(214, 50, 70), outline=(20, 18, 14), w=2)
            tp.poly([(px - 4, py + 10), (px, py + 18), (px + 4, py + 10)], fill=(214, 50, 70))
    for s in (-1, 1):
        for k in range(3):
            v = (t * 1.6 + k / 3) % 1
            q = [math.radians(a) for a in range(-26, 27, 13)]
            tp.line([(x + s * (118 + 72 * v) * math.cos(a), 300 + (118 + 72 * v) * 0.8 * math.sin(a)) for a in q], 5, P.lerp3(AC, CARD, v))


SPEC = P.spec(
    359, "oro", "vals", ['UNA ROPA QUE', 'SUENA CUANDO', 'CAMINÁS'], 'El manto', 'suena', '¡TILÍN!',
    fondos=[(None, 95), ('Iban', 118), ('Cuando', 129)],
    poses=[(None, 'señala'), ('suena', 'susto'), ('El manto', 'explica'), ('Iban', 'explica'), ('se lo', 'festeja'), ('Que sonido', 'señala')],
    dibujo=dibujo,
    tarjetas=[('El manto', 'Iban', 'CAMPANITAS', 'DE ORO'), ('Iban', 'Cuando', 'CAMPANA, GRANADA,', 'CAMPANA, GRANADA'), ('Cuando', 'Que sonido', 'CADA PASO', 'SONABA')],
    preg=('Que sonido', '¿Qué sonido te', 'avisa que llegó?'),
    lado='der', transicion='circulo', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
