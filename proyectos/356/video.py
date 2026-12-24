"""356 La playlist de los peregrinos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=356, nombre='La playlist de los peregrinos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 68),
           texto='¡La Biblia tiene una playlist para viajar! Son quince salmos seguidos, del ciento veinte al ciento treinta y cuatro. Se cree que la gente los cantaba caminando a Jerusalén, para las fiestas. Son cortitos, y fáciles de aprender. ¡Ideales para la ruta! ¿Qué canción no puede faltar en tus viajes?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "CANTOS PARA SUBIR", AC)
    n = int(t * 2.4) % 15
    f = smooth((t * 2.4) % 1)
    paso = lambda i: (40 + i * 25, 340 - i * 11)
    for i in range(15):
        x, y = paso(i)
        tp.rect(x, y, x + 25, 358, fill=(255, 200, 120) if i == n else P.lerp3((226, 160, 90), (246, 214, 160), i / 14), outline=TINTA, w=3)
    x0 = 402
    tp.rect(x0 - 28, 118, x0 + 46, 186, fill=(250, 226, 170), outline=TINTA, w=4)
    for d in (-28, -4, 20):
        tp.rect(x0 + d, 106, x0 + d + 16, 120, fill=(250, 226, 170), outline=TINTA, w=3)
    tp.poly([(x0 - 2, 186), (x0 - 2, 156), (x0 + 9, 144), (x0 + 20, 156), (x0 + 20, 186)], fill=(150, 90, 50), outline=TINTA, w=3)
    for d in range(3):
        k = max(0, n + f - d * 1.5)
        x, y = 40 + k * 25 + 12, 340 - k * 11
        if d < 1 or k > 0:
            P.monigote(tp, x, y - 7 * math.sin(math.pi * f), 0.74, ((206, 70, 60), (70, 130, 190), (110, 170, 90))[d], pelo=((60, 36, 24), (30, 24, 22), (150, 90, 40))[d], brazos=(50 + 30 * math.sin(t * 7 + d), 50 - 30 * math.sin(t * 7 + d)), boca=0.5, pant=((206, 70, 60), (70, 130, 190), (110, 170, 90))[d])
    tp.rect(44, 92, 238, 150, fill=TINTA, r=12)
    tp.text(141, 121, "SALMO %d" % (120 + n), "arialblack", 26, (255, 220, 130))
    P.notas(tp, t, 268, 346, 170, 100, 3, AC, 0.7)


SPEC = P.spec(
    356, "naranja", "folk", ['LA BIBLIA TIENE', 'UNA PLAYLIST', 'DE VIAJE'], 'Son quince', 'viajar', '¡DE VIAJE!',
    fondos=[(None, 106), ('Se cree', 164), ('Ideales', 82)],
    poses=[(None, 'señala'), ('viajar', 'susto'), ('Son quince', 'explica'), ('Se cree', 'explica'), ('Ideales', 'festeja'), ('Que cancion', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Son quince', 'Se cree', 'DEL SALMO 120', 'AL 134'), ('Se cree', 'Ideales', 'CAMINANDO A', 'JERUSALÉN'), ('Ideales', 'Que cancion', 'CORTITOS Y', 'FÁCILES')],
    preg=('Que cancion', '¿Qué canción no', 'puede faltar?'),
    lado='izq', transicion='barrido', ambiente='hojas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
