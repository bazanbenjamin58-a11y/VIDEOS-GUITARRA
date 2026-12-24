"""Prepara cada publicación de Mundo Guitarra (Instagram + página de Facebook) y lleva la cuenta.

python3 herramientas/publica.py                     muestra qué toca: parámetros listos para execute_action y el próximo
python3 herramientas/publica.py marca instagram 117 marca publicado (red: instagram, facebook; clave: número de video, id de carrusel o historia_NN)
No publica nada por sí sola: eso lo hace Claude con Windsor. Horas en hora de Argentina."""
import datetime as D, json, os, re, sys

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
COLA = os.path.join(RAIZ, 'cola_publicacion.json')
CARRUSELES, HISTORIAS = os.path.join(RAIZ, 'carruseles.json'), os.path.join(RAIZ, 'historias.json')  # los arma herramientas/carruseles/
HORAS = ['09:47', '12:47', '15:47', '18:47', '20:47', '22:47']
# Lo que mejor anduvo en Instagram y la página de Facebook todavía no tiene: uno extra por pasada hasta terminar.
EXTRA_FB = '123 32 04 151 03 110 120 90 02 91 17 23 48 59 34 05 49 13 21 12'.split()


def lee(archivo=COLA):
    crudo = open(archivo).read()
    return crudo, json.loads(crudo)


def graba(crudo, C, archivo=COLA):
    sangria = len(re.search(r'\n( +)', crudo).group(1))
    with open(archivo + '.n', 'w') as f:
        f.write(json.dumps(C, ensure_ascii=False, indent=sangria) + ('\n' if crudo.endswith('\n') else ''))
    os.replace(archivo + '.n', archivo)


def para_facebook(caption, aviso='Animación y voz hechas con IA.', invita='Seguí Mundo Guitarra y'):
    """Facebook y TikTok no tienen por esta vía la etiqueta de IA de Instagram: se dice en el texto. Y se invita a seguir esa cuenta."""
    lineas = [l for l in caption.split('\n') if not l.startswith('Música y efectos:') and not l.startswith('Música:')]
    tags = [l for l in lineas if l.startswith('#')]
    cuerpo = '\n'.join(l for l in lineas if not l.startswith('#'))
    cuerpo = cuerpo.replace('Seguí @mundoguitarrab y', invita)
    if invita not in cuerpo:
        cuerpo = cuerpo.rstrip() + f'\n\n{invita} aprendé algo nuevo de guitarra todos los días 🎸'
    cuerpo = re.sub(r'\n{3,}', '\n\n', cuerpo).strip()
    return cuerpo + f'\n\n{aviso}\n\n' + ' '.join(tags)


def para_tiktok(caption):
    return para_facebook(caption, invita='Seguinos y')


def fijas(ahora):
    """Carrusel (en la pasada de las 12:47 de su día, o después si quedó pendiente) e historia del día."""
    hoy, j = ahora.strftime('%Y-%m-%d'), lambda o: json.dumps(o, ensure_ascii=False)
    for c in lee(CARRUSELES)[1]:
        if 'pendiente' in (c['instagram'], c['facebook']) and (c['dia'] < hoy or (c['dia'] == hoy and ahora.hour >= 12)):
            print(f"\nCARRUSEL {c['id']}: {c['titulo']}")
            if c['instagram'] == 'pendiente':
                print('INSTAGRAM create_carousel_post (cuenta 17841427154665383):')
                print(j({'items': c['items'], 'caption': c['caption'], 'is_ai_generated': True}))
                print('Primer comentario en Instagram: ' + c['comentario'])
            if c['facebook'] == 'pendiente':
                print('FACEBOOK create_multi_photo_post (página 1477187898804599):')
                print(j({'photos': [{'image_url': i['image_url']} for i in c['items']], 'message': para_facebook(c['caption'], 'Imágenes hechas con IA.')}))
            print(f"Marcar: python3 herramientas/publica.py marca instagram|facebook {c['id']}")
            break
    for h in lee(HISTORIAS)[1]:
        if h['dia'] == hoy and 'pendiente' in (h['instagram'], h['facebook']):
            print(f"\nHISTORIA {h['id']}, acorde del día: {h['titulo']}")
            if h['instagram'] == 'pendiente': print('INSTAGRAM create_story (cuenta 17841427154665383): ' + j({'image_url': h['image_url']}))
            if h['facebook'] == 'pendiente': print('FACEBOOK create_photo_story (página 1477187898804599): ' + j({'image_url': h['image_url']}))
            print(f"Marcar: python3 herramientas/publica.py marca instagram|facebook {h['id']}")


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
    fijas(ahora)
    limite = (ahora + D.timedelta(minutes=30)).strftime('%H:%M')
    sigue = [h for h in HORAS if h > limite] if ahora.hour < 23 else []
    hora = f'a las {sigue[0]}' if sigue else f'mañana a las {HORAS[0]}'
    if len(pend) > 1: print(f"\nPRÓXIMO: #{pend[1]['num']} {pend[1]['titulo']}, {hora}")
    print(f'\nQuedan {len(pend)} en Instagram.')


if __name__ == '__main__':
    if len(sys.argv) == 4 and sys.argv[1] == 'marca':
        red, num = sys.argv[2], sys.argv[3]
        assert red in ('instagram', 'facebook'), red
        video = num.isdigit()
        archivo = COLA if video else HISTORIAS if num.startswith('historia_') else CARRUSELES
        crudo, C = lee(archivo)
        hay = [v for v in C if v['num' if video else 'id'] == num]
        assert hay, f'no existe {num}'
        hay[0][red] = 'publicado'
        if not video:
            graba(crudo, C, archivo); print(f'{num} publicado en {red}'); sys.exit()
        if red == 'instagram' and hay[0].get('facebook') != 'publicado': hay[0]['facebook'] = 'pendiente'
        graba(crudo, C); print(f'#{num} publicado en {red}')
    else: muestra()
