"""132 No me soltarás en guitarra — coro, llevado a Sol (solo progresión, sin melodía ni letra)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mastil_video import hacer

CANCION = dict(
    num=132,
    tipo='acordes',
    cierre='GUARDALO Y PRACTICALO',
    compas=4,
    titulo='NO ME SOLTARÁS',
    bajada='ROCK CON 4 ACORDES',
    bpm=88,
    estilo='rock',
    cuerpo=(170, 26, 34),
    luces=((140, 30, 40), (40, 40, 60)),
    acordes='SOL:8 MI_m:8 RE:8 DO:2 SOL:2 RE:2 DO:2',
    golpes=((0.0, 'd'), (0.5, 'u'), (1.0, 'd'), (1.5, 'u'), (2.0, 'd'), (2.5, 'u'), (3.0, 'd'), (3.5, 'u')))
if __name__ == "__main__":
    hacer(CANCION, sys.argv[1] if len(sys.argv) > 1 else "listos/132 No me soltarás en guitarra.mp4")
