"""254 Cantar el Feliz Cumpleaños costaba plata."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=254, nombre='Cantar el Feliz Cumpleaños costaba plata', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 60),
           texto='¡Cantar el Feliz Cumpleaños costaba plata! Durante décadas, si aparecía en una película, había que pagar. Juntaba unos dos millones de dólares por año. Hasta que un juez dijo basta, y en dos mil dieciséis quedó libre para todos. ¿Ya lo sacaste en la guitarra?')


def dibujo(tp, w, h, t, ki):
    k = P.paso(t, TT, "x")
    P.tit(tp, w, "¡QUE LOS CUMPLAS!", COLOR)
    tp.ellipse(56, 330, 336, 360, fill=(210, 214, 230), outline=WHITE, w=3)
    tp.rect(84, 254, 308, 344, fill=(255, 176, 200), outline=WHITE, w=4, r=8)
    tp.rect(116, 184, 276, 256, fill=(190, 226, 255), outline=WHITE, w=4, r=8)
    for i in range(8):
        a = 98 + i * 28
        tp.circle(a, 262, 15, fill=(255, 250, 244))
        if i < 6:
            tp.circle(a + 28, 192, 13, fill=(255, 250, 244))
    for i, c in enumerate(((255, 110, 110), (255, 210, 90), (120, 220, 140), (130, 170, 255))):
        x = 142 + i * 36
        tp.rect(x - 6, 136, x + 6, 184, fill=c)
        z = 1 + 0.2 * math.sin(t * 13 + i * 2)
        tp.ellipse(x - 8, 128 - 24 * z, x + 8, 134, fill=(255, 170, 50))
        tp.ellipse(x - 4, 130 - 12 * z, x + 4, 133, fill=(255, 246, 180))
    s = abs(1 - 2 * k)
    f = P.giro(384, 212, 1, 8 + 5 * math.sin(t * 3))
    c = (255, 90, 90) if k < 0.5 else (110, 220, 130)
    tp.poly([f(0, -92 * s - 4), f(62, -52 * s), f(62, 82 * s), f(-62, 82 * s), f(-62, -52 * s)], fill=c, outline=WHITE, w=5)
    tp.circle(*f(0, -62 * s), 8 * s + 1, fill=(32, 20, 52))
    if s > 0.3:
        tp.text(*f(0, 16 * s), "$ $ $" if k < 0.5 else "GRATIS", "arialblack", (40 if k < 0.5 else 27) * s, WHITE if k < 0.5 else (24, 60, 34))


SPEC = P.spec(
    254, "violeta", "pop", ['CANTAR EL', 'FELIZ CUMPLEAÑOS', 'COSTABA PLATA'], 'Durante', 'plata', '¡A PAGAR!',
    fondos=[(None, 128), ('pelicula', 104), ('juez', 107)],
    poses=[(None, 'señala'), ('plata', 'susto'), ('Durante', 'explica'), ('Juntaba', 'susto'), ('libre', 'festeja'), ('sacaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Durante', 'Juntaba', 'EN UNA PELÍCULA,', 'HABÍA QUE PAGAR'), ('Juntaba', 'juez', '2 MILLONES', 'POR AÑO'), ('juez', 'sacaste', 'DESDE 2016', 'ES DE TODOS')],
    preg=('sacaste', '¿Ya lo sacaste', 'en la guitarra?'),
    lado='der', transicion='persiana', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'un juez'})
