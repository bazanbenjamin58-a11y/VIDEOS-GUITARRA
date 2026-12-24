"""Prepara cada publicación de Mundo Guitarra (Instagram + página de Facebook) y lleva la cuenta.

python3 herramientas/publica.py                     muestra qué toca: parámetros listos para execute_action y el próximo
python3 herramientas/publica.py marca instagram 117 marca publicado (red: instagram, facebook)
No publica nada por sí sola: eso lo hace Claude con Windsor. Horas en hora de Argentina."""
import datetime as D, json, os, re, sys

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
COLA = os.path.join(RAIZ, 'cola_publicacion.json')
HORAS = ['09:47', '12:47', '15:47', '18:47', '20:47', '22:47']
# Lo que mejor anduvo en Instagram y la página de Facebook todavía no tiene: uno extra por pasada hasta terminar.
EXTRA_FB = '123 32 04 151 03 110 120 90 02 91 17 23 48 59 34 05 49 13 21 12'.split()


def lee():
    crudo = open(COLA).read()
    return crudo, json.loads(crudo)


def graba(crudo, C):
    sangria = len(re.search(r'\n( +)', crudo).group(1))
    with open(COLA + '.n', 'w') as f:
        f.write(json.dumps(C, ensure_ascii=False, indent=sangria) + ('\n' if crudo.endswith('\n') else ''))
    os.replace(COLA + '.n', COLA)


def para_facebook(caption):
    """La página no tiene la etiqueta de IA de Instagram: se dice en el texto. Y se invita a seguir la página."""
    lineas = [l for l in caption.split('\n') if not l.startswith('Música y efectos:') and not l.startswith('Música:')]
    tags = [l for l in lineas if l.startswith('#')]
    cuerpo = '\n'.join(l for l in lineas if not l.startswith('#'))
    cuerpo = re.sub(r'Seguí @mundoguitarrab y', 'Seguí Mundo Guitarra y', cuerpo)
    if 'Seguí Mundo Guitarra' not in cuerpo:
        cuerpo = cuerpo.rstrip() + '\n\nSeguí Mundo Guitarra y aprendé algo nuevo de guitarra todos los días 🎸'
    cuerpo = re.sub(r'\n{3,}', '\n\n', cuerpo).strip()
    return cuerpo + '\n\nAnimación y voz hechas con IA.\n\n' + ' '.join(tags)


def muestra():
    _, C = lee()
    pend = [v for v in C if v['instagram'] == 'pendiente']
    d = {v['num']: v for v in C}
    if not pend:
        print('NO QUEDAN PENDIENTES EN INSTAGRAM')
    else:
        v = pend[0]
        print(f"TOCA: #{v['num']} {v['titulo']}\n")
        print('INSTAGRAM create_video_post (cuenta 17841427154665383):')
        print(json.dumps({'video_url': v['url'], 'caption': v['caption'], 'share_to_feed': True, 'is_ai_generated': True}, ensure_ascii=False))
        print('\nFACEBOOK create_reel (página 1477187898804599):')
        if v.get('facebook') == 'publicado': print('ya publicado')
        else: print(json.dumps({'video_url': v['url'], 'description': para_facebook(v['caption'])}, ensure_ascii=False))
    # si algo salió en Instagram y falló en Facebook, se recupera acá
    debe = [v for v in C if v['instagram'] == 'publicado' and v.get('facebook') == 'pendiente']
    extra = debe[:1] or [d[n] for n in EXTRA_FB if n in d and d[n]['instagram'] == 'publicado' and d[n].get('facebook') != 'publicado'][:1]
    if extra:
        e = extra[0]
        print(f"\nFACEBOOK EXTRA create_reel (página 1477187898804599), #{e['num']} {e['titulo']}:")
        print(json.dumps({'video_url': e['url'], 'description': para_facebook(e['caption'])}, ensure_ascii=False))
    ahora = D.datetime.now(D.timezone(D.timedelta(hours=-3)))
    limite = (ahora + D.timedelta(minutes=30)).strftime('%H:%M')
    sigue = [h for h in HORAS if h > limite] if ahora.hour < 23 else []
    hora = f'a las {sigue[0]}' if sigue else f'mañana a las {HORAS[0]}'
    if len(pend) > 1: print(f"\nPRÓXIMO: #{pend[1]['num']} {pend[1]['titulo']}, {hora}")
    print(f'\nQuedan {len(pend)} en Instagram.')


if __name__ == '__main__':
    if len(sys.argv) == 4 and sys.argv[1] == 'marca':
        red, num = sys.argv[2], sys.argv[3]
        assert red in ('instagram', 'facebook'), red
        crudo, C = lee()
        hay = [v for v in C if v['num'] == num]
        assert hay, f'no existe #{num}'
        hay[0][red] = 'publicado'
        if red == 'instagram' and hay[0].get('facebook') != 'publicado': hay[0]['facebook'] = 'pendiente'
        graba(crudo, C); print(f'#{num} publicado en {red}')
    else: muestra()
