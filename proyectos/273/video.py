"""273 El director que casi tira todo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=273, nombre='El director que casi tira todo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 66),
           texto='¡Doce salmos llevan la firma de Asaf! Era el director de música del templo, y tocaba los címbalos. En uno cuenta que casi tira todo, porque veía que a los malos les iba bien. ¡Y lo hizo canción! Es el salmo setenta y tres. ¿Vos escribís lo que te pasa?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "SALMOS 50 Y 73 AL 83", COLOR)
    a = abs(math.sin(t * 2.6))
    ch = a < 0.24
    d = 12 + 86 * a
    if ch:
        P.rayos(tp, 240, 190, 94, 114, 18, COLOR, t, 7)
    for s in (-1, 1):
        x = 240 + s * d
        tp.ellipse(x - 22, 104, x + 22, 276, fill=(240, 190, 70), outline=(255, 236, 170), w=5)
        tp.ellipse(x - 13 + s * 4, 146, x + 13 + s * 4, 234, fill=(214, 158, 46))
        tp.ellipse(x + s * 10 - 10, 172, x + s * 10 + 10, 208, fill=(250, 214, 110), outline=(180, 126, 30), w=3)
        tp.line([(x + s * 16, 190), (x + s * 54, 214)], 16, (120, 66, 38))
        tp.circle(x + s * 56, 216, 15, fill=(236, 188, 150), outline=TIZA, w=3)
    u = (t * 0.45) % 1
    n = int(u * 13)
    for i in range(12):
        x = 58 + i * 33
        on = i < n
        tp.rect(x - 13, 312, x + 13, 346, fill=COLOR if on else (58, 88, 72), outline=TIZA, w=3, r=4)
        for j in range(3):
            tp.line([(x - 7, 321 + j * 8), (x + 7, 321 + j * 8)], 2, (60, 50, 30) if on else (110, 140, 122))


SPEC = P.spec(
    273, "pizarra", "folk", ['EL MÚSICO QUE', 'CASI TIRA', 'TODO'], 'director', 'Asaf', '¡CASI ABANDONA!',
    fondos=[(None, 107), ('tira', 89), ('salmo setenta', 81)],
    poses=[(None, 'señala'), ('Asaf', 'susto'), ('director', 'explica'), ('tira', 'susto'), ('cancion', 'festeja'), ('setenta', 'explica'), ('escribis', 'señala')],
    dibujo=dibujo,
    tarjetas=[('director', 'tira', 'ASAF: CÍMBALOS', 'Y DIRECCIÓN'), ('tira', 'cancion', 'A LOS MALOS', 'LES IBA BIEN'), ('cancion', 'escribis', 'SALMO 73: LO', 'CONVIRTIÓ EN CANCIÓN')],
    preg=('escribis', '¿Vos escribís', 'lo que te pasa?'),
    lado='der', transicion='persiana', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
