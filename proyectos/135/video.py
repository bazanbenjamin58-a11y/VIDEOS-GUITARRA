"""135 Supe que me amabas en guitarra — coro en Sol (solo progresión, sin melodía ni letra)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mastil_video import hacer

CANCION = dict(
    num=135,
    tipo='acordes',
    cierre='GUARDALO Y PRACTICALO',
    compas=4,
    titulo='SUPE QUE ME AMABAS',
    bajada='EL CORO EN SOL',
    bpm=66,
    estilo='balada',
    cuerpo=(214, 130, 150),
    luces=((130, 40, 90), (60, 40, 120)),
    acordes='SOL:4 DO:2 RE:2 MI_m:4 DO:4 LA_m:4 RE:4',
    golpes=((0, 'd'), (1.5, 'u'), (2, 'd'), (3, 'd'), (3.5, 'u')))
if __name__ == "__main__":
    hacer(CANCION, sys.argv[1] if len(sys.argv) > 1 else "listos/135 Supe que me amabas en guitarra.mp4")
