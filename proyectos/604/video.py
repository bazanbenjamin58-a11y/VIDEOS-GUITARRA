"""604 El título más agrandado de la Biblia."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=604, nombre='El título más agrandado de la Biblia', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 70),
           texto='¡Esta canción se llama a sí misma la mejor de todas! En hebreo, cuando algo es lo máximo, se repite: rey de reyes, santo de los santos. Entonces, Cantar de los Cantares quiere decir: la mejor canción que existe. Y es de amor: ella y él se van cantando por turnos. ¿Cuál es tu cantar de los cantares?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("e", "d"), 2.3)
    B = (60, 20, 26)
    P.tit(tp, w, ("SE REPITE = LO MÁXIMO", "¡LA N.º 1!", "ELLA Y ÉL")[k], AC, m=44)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(250, 226, 200))
        for i, (a, b_) in enumerate((("REY", "DE REYES"), ("SANTO", "DE LOS SANTOS"), ("CANTAR", "DE LOS CANTARES"))):
            y = 130 + i * 92
            e = 1 + 0.05 * math.sin(t * 4 - i)
            tp.rect(58, y - 38, 432, y + 38, fill=((255, 214, 110), (200, 220, 250), (255, 180, 170))[i], outline=B, w=5, r=12)
            tp.text(74, y, a, "arialblack", 31 * e, B, anchor="lm")
            tp.text(418, y, b_, "arialblack", (26, 20, 17.5)[i], (170, 40, 50), anchor="rm")
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(150, 40, 60))
        P.rayos(tp, 245, 206, 100, 128, 22, (200, 80, 80), t, 12)
        tp.rect(150, 326, 340, 352, fill=(120, 70, 50), outline=B, w=5, r=4)
        tp.rect(222, 282, 268, 328, fill=(240, 180, 60), outline=B, w=5)
        for d in (-1, 1):
            tp.arc(245 + d * 74, 176, 32, 250 if d > 0 else 70, 110 if d > 0 else 290, 17, B)
            tp.arc(245 + d * 74, 176, 32, 250 if d > 0 else 70, 110 if d > 0 else 290, 9, (255, 206, 80))
        tp.poly([(172, 116), (318, 116), (310, 200), (284, 256), (264, 286), (226, 286), (206, 256), (180, 200)], fill=(255, 206, 80), outline=B, w=6)
        tp.rect(164, 104, 326, 126, fill=(255, 226, 130), outline=B, w=5, r=6)
        P.nota(tp, 238, 232, 2.1, (150, 40, 60))
        for i in range(5):
            u = (t * 0.7 + i / 5) % 1
            tp.text(70 + i * 88, 110 + 190 * u, "*", "arialblack", 30, (255, 236, 160))
    else:
        tp.rect(44, 82, 446, 360, fill=(255, 196, 180))
        tp.poly([(44, 300), (180, 276), (320, 296), (446, 270), (446, 360), (44, 360)], fill=(150, 180, 110), outline=B, w=4)
        q = math.sin(t * 2)
        P.figura(tp, 134, 352, 1.02, (200, 70, 100), pelo=(50, 34, 34), brazos=(24, 74 + 8 * q), codos=(20, 26), boca=0.9 if q > 0 else 0.1, falda="larga", largo=True, faja=(255, 220, 150), borde=B)
        P.figura(tp, 354, 352, 1.06, (80, 110, 160), pelo=(60, 40, 30), brazos=(74 - 8 * q, 24), codos=(26, 20), boca=0.9 if q <= 0 else 0.1, falda="larga", largo=False, barba=(60, 40, 30), faja=(240, 210, 130), borde=B)
        for i in range(5):
            u = (t * 0.45 + i / 5) % 1
            x = 180 + 130 * u if q > 0 else 310 - 130 * u
            P.corazon(tp, x, 176 - 46 * math.sin(math.pi * u), 11 + 5 * math.sin(math.pi * u), (230, 50, 80))


SPEC = P.spec(
    604, "rojo", "bossa", ['LA CANCIÓN MÁS', 'AGRANDADA DE', 'LA BIBLIA'], 'hebreo', 'mejor', '¡QUÉ HUMILDE!',
    fondos=[(None, 97), ('Entonces', 91), ('de amor', 159)],
    poses=[(None, 'señala'), ('mejor', 'susto'), ('hebreo', 'explica'), ('Entonces', 'explica'), ('de amor', 'festeja'), ('Cual es', 'señala')],
    dibujo=dibujo,
    tarjetas=[('hebreo', 'Entonces', 'REY DE REYES =', 'EL MÁS GRANDE'), ('Entonces', 'de amor', 'CANTAR DE CANTARES', '= LA MEJOR'), ('de amor', 'Cual es', 'ES UN DÚO', 'DE AMOR')],
    preg=('Cual es', '¿Cuál es', 'la tuya?'),
    lado='izq', transicion='fundido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'e': 'entonces', 'd': 'es de amor'})
