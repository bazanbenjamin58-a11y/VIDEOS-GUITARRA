"""415 La canción que puede salvar una vida."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=415, nombre='La canción que puede salvar una vida', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 66),
           texto="¡Esta canción puede salvar una vida! Si alguien sufre un paro cardíaco, llamá a emergencias y comprimí fuerte en el centro del pecho, a cien o ciento veinte por minuto. ¿Cómo medís esa velocidad? Cantando Stayin' Alive, de los Bee Gees: ¡tiene ese ritmo! ¿Qué otra canción usarías?")


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "100 POR MINUTO", AC)
    B = (30, 34, 44)
    f = (t * 100 / 60) % 1
    p = max(0, 1 - f * 3.2)
    tp.rect(30, 82, 450, 362, fill=(224, 244, 232), r=16)
    r = 96 - 11 * p
    P.corazon(tp, 240, 246 + 9 * p, r + 7, (150, 24, 34))
    P.corazon(tp, 240, 246 + 9 * p, r, (232, 54, 62))
    tp.ellipse(240 - r * 0.62, 246 - r * 0.62, 240 - r * 0.32, 246 - r * 0.32, fill=(255, 160, 160))
    y = 140 + 26 * p
    for d, dy in ((-1, 14), (1, 0)):
        tp.line([(240 + d * 74, y - 50 + dy * 0), (240 + d * 20, y + 2 + dy)], 34, B)
        tp.line([(240 + d * 74, y - 50 + dy * 0), (240 + d * 20, y + 2 + dy)], 26, (60, 120, 200))
    tp.poly(P.suave([(206, y + 18), (212, y - 2), (240, y - 10), (270, y - 2), (276, y + 18), (262, y + 38), (220, y + 38)]), fill=(240, 196, 160), outline=B, w=4)
    for i in range(4):
        tp.line([(222 + i * 12, y + 12), (222 + i * 12, y + 32)], 3, (196, 140, 110))
    if p > 0.3:
        for d in (-1, 1):
            for j in range(3):
                q = math.radians(-24 + j * 24)
                tp.line([(240 + d * 108 * math.cos(q), 236 + 108 * math.sin(q)), (240 + d * 128 * math.cos(q), 236 + 128 * math.sin(q))], 6, (232, 54, 62))
    pts = []
    for i in range(103):
        x = 36 + i * 4
        u = (i / 34 - t * 100 / 60 * 0.75) % 1
        e = -30 * math.exp(-((u - 0.5) / 0.03) ** 2) + 14 * math.exp(-((u - 0.57) / 0.03) ** 2) - 6 * math.exp(-((u - 0.75) / 0.06) ** 2)
        pts.append((x, 334 + e * 0.8))
    tp.line(pts, 5, (30, 150, 80))
    for d, x in ((-1, 66), (1, 414)):
        P.nota(tp, x, 210 + 10 * math.sin(t * 100 / 60 * 2 * math.pi + d), 0.95, AC)


SPEC = P.spec(
    415, "verde", "pop", ['ESTA CANCIÓN', 'PUEDE SALVAR', 'UNA VIDA'], 'alguien', 'vida', '¡UNA VIDA!',
    fondos=[(None, 102), ('comprimi', 116), ('velocidad', 91)],
    poses=[(None, 'señala'), ('vida', 'susto'), ('alguien', 'explica'), ('comprimi', 'explica'), ('velocidad', 'festeja'), ('Que otra', 'señala')],
    dibujo=dibujo,
    tarjetas=[('alguien', 'comprimi', 'PARO CARDÍACO:', 'LLAMÁ A EMERGENCIAS'), ('comprimi', 'velocidad', 'CENTRO DEL PECHO:', '100 A 120 POR MINUTO'), ('velocidad', 'Que otra', 'AL RITMO DE', "STAYIN' ALIVE")],
    preg=('Que otra', '¿Qué otra', 'canción usarías?'),
    lado='der', transicion='barrido', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
