// node herramientas/carruseles/arma_json.js SUBIDOS.json   -> carruseles.json e historias.json en la raíz (conserva lo ya publicado)
// SUBIDOS.json: [[archivo, media_id, url], ...] con nombres fichaN_01.jpg y historia_01.jpg
const fs = require('fs'), path = require('path'), RAIZ = path.join(__dirname, '..', '..');
process.env.PERSONAJES = process.env.PERSONAJES || '';
const url = Object.fromEntries(JSON.parse(fs.readFileSync(process.argv[2])).map(([n, , u]) => [n, u]));
const lee = f => { try { return JSON.parse(fs.readFileSync(path.join(RAIZ, f))); } catch { return []; } };
const graba = (f, o) => fs.writeFileSync(path.join(RAIZ, f), JSON.stringify(o, null, 2) + '\n');
const antes = Object.fromEntries(lee('carruseles.json').map(c => [c.id, c])), dir = path.join(__dirname, 'fichas');
const C = fs.readdirSync(dir).filter(f => f.endsWith('.js')).sort().map(f => {
  const c = require(path.join(dir, f)), n = +c.ficha.split(' ')[1], v = antes[c.id] || {};
  const items = c.laminas.map((l, i) => ({ image_url: url[`ficha${n}_${String(i + 1).padStart(2, '0')}.jpg`] || (v.items || [])[i]?.image_url, alt_text: l.alt }));
  if (items.some(i => !i.image_url || !i.alt_text)) throw new Error('falta imagen o texto alternativo en ' + c.id);
  return { id: c.id, dia: c.dia, titulo: c.texto.split('\n')[0], caption: c.texto, comentario: c.comentario, items, instagram: v.instagram || 'pendiente', facebook: v.facebook || 'pendiente' };
}).sort((a, b) => a.dia < b.dia ? -1 : 1);
graba('carruseles.json', C);
const T = JSON.parse(fs.readFileSync(process.argv[3])), hAntes = Object.fromEntries(lee('historias.json').map(h => [h.id, h])), base = new Date(process.argv[4] + 'T12:00:00Z');
graba('historias.json', T.map((h, i) => { const id = `historia_${String(h.n).padStart(2, '0')}`, v = hAntes[id] || {}; return { id, dia: new Date(+base + i * 864e5).toISOString().slice(0, 10), titulo: h.titulo, image_url: url[id + '.jpg'] || v.image_url, instagram: v.instagram || 'pendiente', facebook: v.facebook || 'pendiente' }; }));
console.log(C.map(c => `${c.dia} ${c.id} (${c.items.length})`).join('\n'), '\nhistorias:', T.length);
