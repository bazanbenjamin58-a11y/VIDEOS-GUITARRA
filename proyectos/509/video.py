"""509 El concierto que se tocó con campanas."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=509, nombre='El concierto que se tocó con campanas', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 68),
           texto='¡Dio un concierto con las campanas de una iglesia! El Cuchi Leguizamón, el de las grandes zambas salteñas, lo hizo en Tucumán, en mil novecientos ochenta y uno. Desde el campanario de La Merced sonaron una baguala, un carnavalito, una chacarera y una cueca. ¿Qué tema tocarías vos con campanas?')


def dibujo(tp, w, h, t, ki):
    B = (52, 26, 22)
    k = P.fase(t, TT, ("bag", "car", "cha", "cue"), 1.2) if TT else int(t / 1.2) % 5
    P.tit(tp, w, ("LA MERCED, 1981", "BAGUALA", "CARNAVALITO", "CHACARERA", "CUECA")[k], (150, 40, 30), m=40)
    tp.rect(40, 82, 440, 360, fill=(250, 214, 160))
    tp.poly([(40, 262), (110, 214), (176, 252), (250, 206), (330, 250), (440, 212), (440, 360), (40, 360)], fill=(214, 160, 120))
    # campanario
    tp.rect(116, 132, 364, 360, fill=(250, 240, 220), outline=B, w=5)
    tp.poly([(102, 134), (240, 84), (378, 134)], fill=(200, 90, 60), outline=B, w=5)
    tp.rect(102, 130, 378, 144, fill=(236, 214, 180), outline=B, w=4)
    vel = (2.2, 3.0, 5.4, 6.4, 5.0)[k]
    notas_ = []
    for i, (x, y, s) in enumerate(((170, 176, 0.92), (240, 176, 1.1), (310, 176, 0.92))):
        tp.poly([(x - 34, 268), (x - 34, 184)] + [(x - 34 * math.cos(math.pi * q / 10), 184 - 34 * math.sin(math.pi * q / 10)) for q in range(11)] + [(x + 34, 268)], fill=(110, 70, 60), outline=B, w=4)
        fa = t * vel + i * 1.3
        a = 24 * math.sin(fa)
        g = P.giro(x, y, s, a)
        tp.rect(x - 30, y - 5, x + 30, y + 3, fill=(120, 80, 50), outline=B, w=3)
        tp.circle(*g(2.2 * a * 0.4, 68), 8, fill=(110, 80, 50), outline=B, w=3)
        tp.poly(P.suave([g(-9, 6), g(9, 6), g(18, 36), g(32, 62), g(-32, 62), g(-18, 36)]), fill=(240, 180, 60), outline=B, w=4)
        tp.line([g(-9, 18), g(-18, 50)], 5, (255, 226, 140))
        if abs(math.sin(fa)) > 0.86:
            for d in (-1, 1):
                tp.arc(x, y + 40, 46, -24 if d > 0 else 156, 24 if d > 0 else 204, 4, (200, 60, 40))
    for i in range(6):
        for j in range(2):
            tp.rect(126 + i * 40 + 10 * j, 282 + j * 22, 156 + i * 40 + 10 * j, 298 + j * 22, fill=(238, 222, 194)) if 126 + i * 40 + 10 * j < 326 else None
    # el Cuchi dirige
    x, y = 74, 356
    d = 34 * math.sin(t * vel)
    P.monigote(tp, x, y, 0.98, (60, 60, 84), pelo=(210, 210, 214), brazos=(30, 118 + d), pant=(46, 44, 60))
    for s in (-1, 1):
        tp.circle(x + s * 7, y - 88, 6, outline=B, w=2)
    P.notas(tp, t, 384, 432, 330, 130, 4, (200, 60, 40), 0.7)
    P.notas(tp, t + 0.7, 52, 104, 230, 100, 3, (200, 60, 40), 0.7)


SPEC = P.spec(
    509, "lacre", "folk", ['UN CONCIERTO', 'CON CAMPANAS', 'DE IGLESIA'], 'Leguizamon', 'campanas', '¡TALÁN!',
    fondos=[(None, 81), ('Tucuman', 98), ('baguala', 138)],
    poses=[(None, 'señala'), ('campanas', 'susto'), ('Leguizamon', 'explica'), ('Tucuman', 'explica'), ('chacarera', 'festeja'), ('tocarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Leguizamon', 'Tucuman', 'EL CUCHI LEGUIZAMÓN,', 'ZAMBAS SALTEÑAS'), ('Tucuman', 'baguala', 'IGLESIA LA MERCED,', 'TUCUMÁN, 1981'), ('baguala', 'tocarias', 'BAGUALA, CHACARERA,', 'CARNAVALITO Y CUECA')],
    preg=('tocarias', '¿Qué tema con', 'campanas?'),
    lado='izq', transicion='barrido', ambiente='hojas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'bag': 'baguala', 'car': 'carnavalito', 'cha': 'chacarera', 'cue': 'cueca'})
