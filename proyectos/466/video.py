"""466 El rey que no quiso música."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=466, nombre='El rey que no quiso música', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 66),
           texto='¡Un rey apagó la música por una noche entera! Daniel estaba en el foso de los leones, y Darío no podía dormir. No quiso comer, ni oír instrumentos. A la mañana salió corriendo… ¡y Daniel estaba vivo! ¿A vos la preocupación también te apaga la música?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "NOCHE SIN MÚSICA", AC, m=38)
    B = (20, 14, 36)
    tp.rect(34, 82, 446, 360, fill=(50, 38, 88))
    for i in range(6):
        for j in range(3):
            tp.rect(34 + i * 69 + (34 if j % 2 else 0), 82 + j * 40, min(446, 102 + i * 69 + (34 if j % 2 else 0)), 122 + j * 40, outline=(62, 48, 104), w=2) if 34 + i * 69 + (34 if j % 2 else 0) < 440 else None
    tp.rect(48, 96, 140, 206, fill=(24, 26, 64), outline=(206, 150, 80), w=6, r=40)
    tp.circle(106, 132, 15, fill=(255, 244, 206))
    for x, y in ((70, 126), (82, 164), (118, 176)):
        tp.circle(x, y, 2.4, fill=(230, 230, 255))
    tp.rect(34, 322, 446, 360, fill=(70, 46, 70))
    tp.rect(150, 246, 172, 344, fill=(206, 150, 80), outline=B, w=4, r=6)
    tp.rect(150, 296, 440, 330, fill=(206, 150, 80), outline=B, w=4, r=6)
    tp.poly(P.suave([(176, 262), (226, 252), (240, 270), (232, 296), (178, 298)]), fill=(250, 246, 252), outline=B, w=4)
    re = 2.5 * math.sin(t * 2)
    tp.poly(P.suave([(222, 298), (232, 262 - re), (300, 250 - re), (380, 262 - re), (434, 276), (438, 300)], 5), fill=(170, 50, 90), outline=B, w=4)
    for i in range(4):
        tp.line([(254 + i * 48, 260 - re), (262 + i * 48, 296)], 4, (240, 190, 90))
    x, y = 212, 256
    tp.circle(x, y, 27, fill=(226, 176, 134), outline=B, w=4)
    tp.poly(P.suave([(x - 24, y + 8), (x - 14, y + 26), (x + 4, y + 36), (x + 22, y + 26), (x + 26, y + 8), (x + 6, y + 18)]), fill=(50, 34, 36), outline=B, w=3)
    tp.poly([(x - 26, y - 14), (x - 30, y - 38), (x - 14, y - 27), (x, y - 44), (x + 14, y - 27), (x + 30, y - 38), (x + 26, y - 14)], fill=(255, 206, 80), outline=B, w=4)
    par = (t % 2.6) > 2.45
    look = 4 * math.sin(t * 1.4)
    for d in (-10, 10):
        if par:
            tp.line([(x + d - 7, y - 1), (x + d + 7, y - 1)], 4, B)
        else:
            tp.circle(x + d, y - 1, 8.5, fill=WHITE, outline=B, w=3)
            tp.circle(x + d + look, y - 1, 3.6, fill=B)
        tp.arc(x + d, y + 8, 7, 20, 160, 2, (170, 110, 90))
    tp.line([(x - 5, y + 14), (x + 6, y + 12)], 3, B)
    for j, r in enumerate((4, 6.5)):
        tp.circle(236 + j * 13, 212 - j * 12, r, fill=WHITE, outline=B, w=2)
    tp.poly(P.suave([(262, 180), (262, 116), (300, 94), (380, 94), (430, 118), (430, 178), (390, 198), (300, 198)]), fill=WHITE, outline=B, w=4)
    lx, ly = 316, 148
    for a in range(0, 360, 36):
        q = math.radians(a + 5 * math.sin(t * 2))
        tp.circle(lx + 27 * math.cos(q), ly + 25 * math.sin(q), 12, fill=(196, 110, 40), outline=B, w=2)
    tp.circle(lx, ly, 25, fill=(250, 190, 90), outline=B, w=3)
    for d in (-9, 9):
        tp.circle(lx + d, ly - 5, 3, fill=B)
    tp.poly([(lx - 6, ly + 2), (lx + 6, ly + 2), (lx, ly + 9)], fill=B)
    ab = 5 + 5 * abs(math.sin(t * 2.4))
    tp.ellipse(lx - 9, ly + 10, lx + 9, ly + 12 + ab, fill=(150, 40, 50), outline=B, w=2)
    P.monigote(tp, 392, 190, 0.6, (90, 120, 200), pelo=(90, 60, 40), piel=(226, 176, 134), brazos=(150, 150))
    ax = 86
    tp.poly([(ax - 30, 338), (ax + 22, 338), (ax + 16, 346), (ax - 28, 346)], fill=(150, 100, 60), outline=B, w=3)
    tp.line(P.suave([(ax - 26, 338), (ax - 30, 280), (ax - 14, 246), (ax + 12, 258), (ax + 30, 244)])[:33], 9, B)
    tp.line(P.suave([(ax - 26, 338), (ax - 30, 280), (ax - 14, 246), (ax + 12, 258), (ax + 30, 244)])[:33], 5, (230, 170, 80))
    tp.line([(ax + 18, 338), (ax + 30, 246)], 7, (230, 170, 80))
    for i in range(5):
        tp.line([(ax - 20 + i * 8, 336), (ax - 14 + i * 9, 262 - (i % 2) * 2)], 2, (250, 244, 230))
    k = 1 + 0.06 * math.sin(t * 5)
    for d in (-1, 1):
        tp.line([(ax - 30 * k, 296 - d * 32 * k), (ax + 32 * k, 296 + d * 32 * k)], 11, (230, 50, 80))


SPEC = P.spec(
    466, "violeta", "lofi", ['ESTE REY APAGÓ', 'LA MÚSICA POR', 'UNA NOCHE'], 'Daniel', 'musica', '¡SILENCIO!',
    fondos=[(None, 154), ('dormir', 150), ('corriendo', 151)],
    poses=[(None, 'señala'), ('musica', 'susto'), ('Daniel', 'explica'), ('dormir', 'explica'), ('vivo', 'festeja'), ('A vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Daniel', 'quiso', 'DANIEL 6: EN EL', 'FOSO DE LOS LEONES'), ('quiso', 'corriendo', 'SIN COMIDA, SIN', 'SUEÑO, SIN MÚSICA'), ('corriendo', 'A vos', '¡DANIEL', 'ESTABA VIVO!')],
    preg=('A vos', '¿A vos te', 'pasa igual?'),
    lado='izq', transicion='circulo', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
