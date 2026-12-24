"""502 El grito del rock que nació lavando platos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=502, nombre='El grito del rock que nació lavando platos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 68),
           texto='¡El grito más famoso del rock nació lavando platos! Little Richard trabajaba en la cocina de una terminal. Para no contestarle mal al jefe, inventaba sonidos con la boca. Uno imitaba una batería, ¡y así empieza Tutti Frutti, de mil novecientos cincuenta y cinco! ¿Dónde se te ocurren a vos las ideas?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("son", "tutti"), 2.2)
    B = (24, 46, 32)
    P.tit(tp, w, ("PLATOS Y MÁS PLATOS", "SONIDOS CON LA BOCA", "¡UN HIT!")[k], AC, m=34)
    tp.rect(28, 82, 452, 360, fill=(222, 240, 226))
    for i in range(9):
        for j in range(3):
            tp.rect(30 + i * 47, 84 + j * 46, 74 + i * 47, 127 + j * 46, fill=(240, 250, 242) if (i + j) % 2 else (206, 230, 212), r=3)
    # estante con ollas que saltan
    tp.rect(276, 176, 444, 188, fill=(170, 120, 70), outline=B, w=4)
    s = abs(math.sin(t * 9)) if k else 0
    for i, (x, r, h, col) in enumerate(((308, 24, 34, (206, 80, 60)), (362, 28, 42, (120, 130, 146)), (416, 22, 30, (230, 170, 60)))):
        dy = 9 * abs(math.sin(t * 9 + i * 1.1)) if k else 0
        tp.rect(x - r, 174 - h - dy, x + r, 174 - dy, fill=col, outline=B, w=4, r=6)
        tp.line([(x + r, 170 - h - dy + 8), (x + r + 9, 170 - h - dy + 8)], 6, B)
        tp.rect(x - r - 3, 170 - h - dy * 2.2 - 4, x + r + 3, 178 - h - dy * 2.2 - 4, fill=P.lerp3(col, WHITE, 0.3), outline=B, w=3, r=3)
        tp.circle(x, 164 - h - dy * 2.2, 5, fill=B)
    # pileta
    tp.rect(40, 286, 440, 360, fill=(180, 190, 200), outline=B, w=5, r=8)
    tp.rect(60, 296, 284, 344, fill=(130, 200, 230), outline=B, w=4, r=8)
    for i in range(9):
        tp.circle(74 + i * 25, 296 + 4 * math.sin(t * 3 + i), 14 + 3 * (i % 2), fill=WHITE, outline=(190, 220, 235), w=2)
    # platos apilados
    n = 7 if k == 0 else 7
    for i in range(n):
        x = 366 + 3 * math.sin(i * 1.7 + (t * 3 if k else 0))
        tp.ellipse(x - 46, 284 - i * 11, x + 46, 300 - i * 11, fill=(250, 250, 252), outline=B, w=3)
    # Little Richard
    bo = 0.15 if k == 0 else 0.5 + 0.5 * abs(math.sin(t * 9))
    x, y = 168, 296
    tp.poly([(x - 36, y), (x - 30, y - 76), (x + 30, y - 76), (x + 36, y)], fill=(250, 250, 250), outline=B, w=4)
    tp.poly([(x - 20, y), (x - 16, y - 52), (x + 16, y - 52), (x + 20, y)], fill=(90, 170, 110), outline=B, w=3)
    mo = 12 * math.sin(t * 7)
    for d in (-1, 1):
        tp.line([(x + d * 30, y - 68), (x + d * 48, y - 32), (x + d * 26 + mo, y - 6)], 13, B)
        tp.line([(x + d * 30, y - 68), (x + d * 48, y - 32), (x + d * 26 + mo, y - 6)], 8, (150, 98, 66))
    tp.ellipse(x - 34 + mo, y - 26, x + 34 + mo, y + 8, fill=(250, 250, 252), outline=B, w=4)
    tp.ellipse(x - 18 + mo, y - 18, x + 18 + mo, y, fill=(228, 236, 240))
    tp.circle(x, y - 104, 30, fill=(150, 98, 66), outline=B, w=4)
    tp.poly(P.suave([(x - 31, y - 100), (x - 36, y - 134), (x - 14, y - 160), (x + 18, y - 160), (x + 37, y - 134), (x + 31, y - 100), (x + 22, y - 122), (x - 22, y - 122)]), fill=(28, 22, 26), outline=B, w=3)
    for d in (-1, 1):
        tp.circle(x + d * 11, y - 106, 3.6, fill=B)
        tp.line([(x + d * 5, y - 117), (x + d * 17, y - 119 - 3 * bo)], 4, B)
    tp.line([(x - 11, y - 95), (x + 11, y - 95)], 3, B)
    tp.ellipse(x - 9, y - 91, x + 9, y - 89 + 15 * bo, fill=(120, 30, 40), outline=B, w=3)
    if k:
        P.notas(tp, t, 60, 118, 270, 100, 4, AC, 0.9)
        P.rayos(tp, x, y - 104, 48, 58, 12, (250, 180, 60), t, 5)


SPEC = P.spec(
    502, "verde", "rock", ['EL GRITO DEL', 'ROCK NACIÓ', 'LAVANDO PLATOS'], 'Little', 'platos', '¡AUUU!',
    fondos=[(None, 102), ('terminal', 97), ('Tutti', 91)],
    poses=[(None, 'señala'), ('platos', 'susto'), ('Little', 'explica'), ('jefe', 'explica'), ('Tutti', 'festeja'), ('ocurren', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Little', 'Para no', 'LITTLE RICHARD,', 'LAVAPLATOS'), ('Para no', 'Tutti', 'EN VEZ DE CONTESTAR,', 'INVENTABA SONIDOS'), ('Tutti', 'ocurren', 'TUTTI FRUTTI,', '1955')],
    preg=('ocurren', '¿Dónde se te', 'ocurren las ideas?'),
    lado='izq', transicion='barrido', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'son': 'inventaba', 'tutti': 'Tutti'})
