"""239 Escribió Bésame Mucho sin haber besado."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=239, nombre='Escribió Bésame Mucho sin haber besado', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 60),
           texto='¡Escribió Bésame Mucho sin haber dado un solo beso! Consuelo Velázquez era una adolescente mexicana que estudiaba piano. Se imaginó cómo sería, y le salió uno de los boleros más cantados del mundo. A veces no hace falta vivirlo: alcanza con imaginarlo. ¿Cuál es tu bolero favorito?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "BESOS DADOS: 0", AC, m=39)
    z = 1.05 + 0.07 * math.sin(t * 5)
    f = P.giro(246, 176, z, 4 * math.sin(t * 2))
    ab = 5 + 5 * math.sin(t * 5)
    tp.poly([f(-84, 0), f(84, 0), f(40, 26), f(-40, 26)], fill=(110, 20, 34))
    tp.poly([f(-86, 0), f(-46, -32), f(-16, -40), f(0, -28), f(16, -40), f(46, -32), f(86, 0), f(36, -8), f(0, -2 - ab / 2), f(-36, -8)], fill=(222, 40, 66), outline=TINTA, w=4)
    tp.poly([f(-86, 0), f(-36, 10 + ab), f(0, 14 + ab), f(36, 10 + ab), f(86, 0), f(50, 36 + ab), f(0, 50 + ab), f(-50, 36 + ab)], fill=(222, 40, 66), outline=TINTA, w=4)
    tp.line([f(-34, 30 + ab), f(-8, 36 + ab)], 7, (255, 150, 165))
    for j in range(6):
        u = (t * 0.4 + j / 6) % 1
        s_ = 17 * min(1, u * 4, (1 - u) * 4)
        if s_ > 2:
            P.corazon(tp, 74 + j * 70 + 12 * math.sin(u * 8 + j), 290 - 190 * u, s_, (235, 80, 110) if j % 2 else (255, 150, 170))
    P.teclado(tp, 60, 280, 440, 358, 11, [int(t * 3) % 11, (int(t * 3) + 2) % 11, (int(t * 3) + 4) % 11], (255, 170, 180))


SPEC = P.spec(
    239, "rojo", "bossa", ['ESCRIBIÓ', 'BÉSAME MUCHO', 'SIN HABER BESADO'], 'Consuelo', 'solo beso', '¡NI UN BESO!',
    fondos=[(None, 116), ('Consuelo', 90), ('imaginarlo', 91)],
    poses=[(None, 'señala'), ('solo beso', 'susto'), ('Consuelo', 'explica'), ('salio', 'festeja'), ('A veces', 'explica'), ('favorito', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Consuelo', 'salio', 'CONSUELO VELÁZQUEZ,', 'MÉXICO'), ('salio', 'A veces', 'UN BOLERO QUE', 'DIO LA VUELTA AL MUNDO'), ('A veces', 'Cual es', 'ALCANZA CON', 'IMAGINARLO')],
    preg=('Cual es', '¿Tu bolero', 'favorito?'),
    lado='der', transicion='circulo', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
