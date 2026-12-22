"""133 Espíritu Santo ven en guitarra — coro (solo progresión, sin melodía ni letra)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mastil_video import hacer

CANCION = dict(
    num=133,
    tipo='acordes',
    cierre='GUARDALO Y PRACTICALO',
    compas=4,
    titulo='ESPÍRITU SANTO VEN',
    bajada='EL CORO: 4 ACORDES',
    bpm=70,
    estilo='pop',
    cuerpo=(236, 232, 224),
    luces=((150, 70, 20), (110, 20, 50)),
    acordes='MI_m:8 RE:8 DO:4 SI7:4',
    golpes=((0, 'd'), (1, 'd'), (1.5, 'u'), (2.5, 'u'), (3, 'd'), (3.5, 'u')))
if __name__ == "__main__":
    hacer(CANCION, sys.argv[1] if len(sys.argv) > 1 else "listos/133 Espíritu Santo ven en guitarra.mp4")
