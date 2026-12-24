"""112 El reto de un minuto — práctica de guitarra."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=112, nombre="El reto de un minuto", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 74),
           texto='Un minuto por día… ¡y tus cambios de acorde mejoran! Elegí dos acordes, poné un minuto en el reloj y contá cuántos cambios limpios te salen. Anotá el número y mañana intentá superarlo. ¿Cuántos hacés vos en un minuto?')


def dibujo(tp, w, h, t, ki):
    n = int(t * 1.6)
    comun.clock(tp, 125, 150, 88, t * 2.5)
    tp.text(125, 285, "1 MINUTO", "arialblack", 36, TINTA)
    for i, a in enumerate(("SOL", "DO")):
        on = n % 2 == i
        y = 95 + i * 95
        tp.rect(260, y - 38, w - 30, y + 38, fill=AC if on else (50, 54, 70), r=18)
        tp.text((230 + w) / 2, y, a, "arialblack", 46, OSCURO if on else TINTA)
    tp.text((230 + w) / 2, 285, f"{n + 1}", "arialblack", 66, AC)
    tp.text((230 + w) / 2, 338, "CAMBIOS", "arialblack", 26, TINTA)


SPEC = P.spec(
    112, "cian", "rock", ['1 MINUTO POR DÍA', 'PARA CAMBIAR', 'MEJOR DE ACORDE'], 'Elegi', 'mejoran', '¡RETO!',
    fondos=[(None, 146), ('reloj', 97)],
    poses=[(None, 'señala'), ('mejoran', 'festeja'), ('Elegi', 'explica'), ('reloj', 'explica'), ('Anota', 'piensa'), ('haces', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Elegi', 'reloj', 'ELEGÍ', '2 ACORDES'), ('reloj', 'Anota', 'CONTÁ LOS CAMBIOS', 'QUE SALEN LIMPIOS'), ('Anota', 'haces', 'ANOTÁ EL NÚMERO', 'Y MAÑANA SUPERALO')],
    preg=('haces', '¿Cuántos hacés vos', 'en un minuto?'),
    lado='izq', transicion='persiana', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
