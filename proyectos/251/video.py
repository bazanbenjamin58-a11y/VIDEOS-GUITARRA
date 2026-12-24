"""251 La sinfonía de la renuncia."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=251, nombre='La sinfonía de la renuncia', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 58),
           texto='¡Esta sinfonía termina con los músicos yéndose! El príncipe no los dejaba volver a casa con sus familias. Entonces Haydn escribió un final donde cada uno termina su parte, apaga la vela y se va. Quedaron dos violines solos. ¡El príncipe entendió la indirecta! ¿Se lo harías a tu jefe?')


def dibujo(tp, w, h, t, ki):
    u = max(0, min(0.9, 0.54 * (t - TT["a"]) / (TT["q"] - TT["a"]))) if TT else (t * 0.27) % 1
    n = max(2, 6 - int(u * 7.5))
    P.tit(tp, w, "QUEDAN %d" % n if n > 2 else "ADIÓS, HAYDN" if False else "QUEDAN 2", COLOR)
    cols = ((190, 60, 60), (70, 110, 180), (80, 150, 90), (200, 140, 50), (140, 80, 160), (60, 150, 160))
    for j in range(6):
        x, y = 72 + (j % 3) * 146, 200 + (j // 3) * 140
        orden = (0, 1, 5, 4, 3, 2)[j]
        vive = orden < n
        if vive:
            r = 46 + 3 * math.sin(t * 9 + j)
            for q in range(4):
                tp.circle(x + 44, y - 70, r - q * 10, fill=P.lerp3((34, 29, 22), (150, 106, 44), q / 3))
            a = 8 * math.sin(t * 7 + j)
            P.monigote(tp, x, y, 0.84, cols[j], pelo=(236, 232, 224), brazos=(60, 74 + a))
            f = P.giro(x - 12, y - 64, 0.5, -58)
            for q, (b, r_) in enumerate(((14, 21), (-14, 16))):
                tp.circle(*f(0, b), r_ * 0.62, fill=(176, 96, 46), outline=(40, 22, 14), w=2)
            tp.line([f(0, -22), f(0, -62)], 4, (50, 30, 20))
            tp.line([(x - 34, y - 86 + a), (x + 18, y - 54 - a)], 3, (240, 230, 210))
        else:
            v_ = 1 - min(1, max(0, (u * 7.5 - (6 - orden)) * 1.6)) if orden >= 2 else 0
            if v_ > 0:
                tp.circle(x + 44, y - 96 - 20 * (1 - v_), 7 + 6 * (1 - v_), fill=P.lerp3((34, 29, 22), (150, 150, 156), v_))
        tp.rect(x + 36, y - 60, x + 52, y - 8, fill=(238, 230, 210) if vive else (110, 104, 92), r=3)
        tp.line([(x + 44, y - 60), (x + 44, y - 68)], 3, (40, 34, 26))
        tp.rect(x + 28, y - 10, x + 60, y, fill=(214, 170, 70), r=4)
        if vive:
            k = 1 + 0.18 * math.sin(t * 15 + j * 2)
            tp.ellipse(x + 44 - 6, y - 70 - 16 * k, x + 44 + 6, y - 64, fill=(255, 170, 50))
            tp.ellipse(x + 44 - 3, y - 70 - 7 * k, x + 44 + 3, y - 65, fill=(255, 244, 180))


SPEC = P.spec(
    251, "oro", "vals", ['LOS MÚSICOS SE', 'VAN EN MEDIO DE', 'LA SINFONÍA'], 'principe', 'yendose', '¡SE VAN!',
    fondos=[(None, 132), ('Haydn', 91), ('indirecta', 100)],
    poses=[(None, 'señala'), ('yendose', 'susto'), ('principe', 'explica'), ('Haydn', 'explica'), ('Quedaron', 'susto'), ('indirecta', 'festeja'), ('jefe', 'señala')],
    dibujo=dibujo,
    tarjetas=[('principe', 'Entonces', 'NO LOS DEJABAN', 'VOLVER A CASA'), ('Entonces', 'Quedaron', 'APAGAN LA VELA', 'Y SE VAN'), ('Quedaron', 'harias', 'QUEDAN DOS VIOLINES', 'Y SILENCIO')],
    preg=('harias', '¿Se lo harías', 'a tu jefe?'),
    lado='izq', transicion='fundido', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'a': 'Entonces', 'q': 'Quedaron'})
