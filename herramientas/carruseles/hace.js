// node herramientas/carruseles/hace.js SALIDA [id ...]   -> SALIDA/id/01.jpg ... (1440x1800) y SALIDA/hoja_id.jpg para revisar
const fs = require('fs'), path = require('path'), { chromium } = require('playwright'), { lamina } = require('./piezas');
(async () => {
  const [salida, ...ids] = process.argv.slice(2), dir = path.join(__dirname, 'fichas');
  const b = await chromium.launch(), pg = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 4 / 3 });
  for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.js')).sort()) {
    const c = require(path.join(dir, f)); if (ids.length && !ids.includes(c.id)) continue;
    const d = path.join(salida, c.id); fs.rmSync(d, { recursive: true, force: true }); fs.mkdirSync(d, { recursive: true });
    for (let i = 0; i < c.laminas.length; i++) {
      await pg.setContent(lamina(c, i + 1, c.laminas.length, c.laminas[i])); await pg.evaluate(() => document.fonts.ready);
      // aviso si algo se sale de la hoja o del borde
      const mal = await pg.evaluate(() => { const r = []; const h = document.querySelector('.hoja'); if (h && h.scrollHeight > h.clientHeight + 2) r.push('hoja desborda ' + (h.scrollHeight - h.clientHeight)); document.querySelectorAll('.lab,.hoja *,.sello,.pie *').forEach(e => { const q = e.getBoundingClientRect(); if (q.width && (q.left < 20 || q.right > 1060)) r.push('ancho: ' + (e.className.baseVal ?? e.className) + ' ' + (e.textContent || '').slice(0, 30)); }); return r.slice(0, 4); });
      if (mal.length) console.log(c.id, i + 1, mal.join(' | '));
      await pg.screenshot({ path: path.join(d, String(i + 1).padStart(2, '0') + '.jpg'), type: 'jpeg', quality: 93 });
    }
    console.log(c.id, c.laminas.length, 'láminas');
  }
  await b.close();
})();
