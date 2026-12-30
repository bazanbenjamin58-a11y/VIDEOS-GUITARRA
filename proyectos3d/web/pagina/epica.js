// La página: película que avanza con el deslizado, cuerdas que suenan y el cuaderno que se abre.
export default function arranca(raiz) {
  const $ = (s) => raiz.querySelector(s), $$ = (s) => [...raiz.querySelectorAll(s)], quieto = matchMedia("(prefers-reduced-motion:reduce)").matches;
  const fin = new AbortController(), oye = (o, e, f, x) => o.addEventListener(e, f, { signal: fin.signal, passive: true, ...x });
  const lim = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), sua = (x) => x * x * (3 - 2 * x);

  let pid = 0, antes = 0; const pide = () => { pid ||= requestAnimationFrame(tic); };

  // ---- película
  const cv = $("#cine"), g = cv.getContext("2d", { alpha: false }), peli = $(".peli"), caps = $$(".cap"), N = 240;
  let red = "", cu = [], paso = 2, meta = 0, va = 0, ult = "", hechas = 0;
  const orden = (p) => { const v = [], ya = new Set(); for (let s = 32; s >= p; s /= 2) for (let i = 0; i <= N; i += s) if (!ya.has(i)) { ya.add(i); v.push(i); } return v; };
  function carga() {
    const r = innerWidth > innerHeight ? "h" : "v"; if (r === red) return; red = r; cu = []; hechas = 0; ult = "";
    paso = 2;
    const L = orden(paso), mio = cu; let i = 0;
    const sig = () => { if (i >= L.length || cu !== mio) return; const n = L[i++], im = new Image(); im.decoding = "async"; const sigue = () => { hechas++; $(".carga").style.cssText = `transform:scaleX(${hechas / L.length});opacity:${hechas >= L.length ? 0 : 1}`; sig(); }; im.onload = () => { mio[n] = im; ult = ""; pide(); sigue(); }; im.onerror = sigue; im.src = `/f/${r}/${String(n).padStart(3, "0")}.webp`; };
    for (let k = 0; k < 6; k++) sig();
  }
  const cerca = (f, d) => { for (let i = Math.round(f); i >= 0 && i <= N; i += d) if (cu[i]) return i; return -1; };
  function pinta(im, al) { const W = cv.width, H = cv.height, e = Math.max(W / im.naturalWidth, H / im.naturalHeight), w = im.naturalWidth * e, h = im.naturalHeight * e; g.globalAlpha = al; g.drawImage(im, (W - w) / 2, (H - h) / 2, w, h); }
  function cuadro(p) {
    const f = p * N, a = cerca(Math.floor(f), -1), b = cerca(Math.ceil(f), 1), i = a < 0 ? b : a; if (i < 0) return;
    const m = b > a && a >= 0 ? (f - a) / (b - a) : 0, k = `${a} ${b} ${m.toFixed(2)} ${cv.width}`; if (k === ult) return; ult = k;
    pinta(cu[i], 1); if (m > .04 && b - a <= 4) pinta(cu[b], m); else if (m > .5) pinta(cu[b], 1); g.globalAlpha = 1;
  }
  const mide = () => { const d = Math.min(devicePixelRatio || 1, 2), r = cv.getBoundingClientRect(); cv.width = Math.min(1920, r.width * d); cv.height = cv.width * r.height / r.width; ult = ""; carga(); medir(); };

  // ---- cuerdas
  const cc = $("#cuerdas"), k = cc.getContext("2d"), placa = new Image(); placa.src = "/f/placa.webp"; placa.onload = () => { sucio = true; pide(); };
  const A = [["Em9", "Mi menor 9", [0, 2, 0, 0, 0, 2], [0, 2, 0, 0, 0, 3]], ["Cmaj9", "Do mayor 7 con novena", [-1, 3, 0, 0, 0, 0], [0, 3, 0, 0, 0, 0]], ["Dmaj7", "Re mayor 7", [-1, -1, 0, 2, 2, 2], [0, 0, 0, 1, 2, 3]], ["Bm7", "Si menor 7, sin cejilla", [-1, 2, 0, 2, 0, 2], [0, 1, 0, 2, 0, 3]], ["Gmaj7", "Sol mayor 7", [3, 2, 0, 0, 0, 2], [3, 2, 0, 0, 0, 1]], ["Fmaj7#11", "Fa que queda flotando", [-1, -1, 3, 2, 0, 0], [0, 0, 3, 2, 0, 0]], ["Am(add9)", "La menor con novena", [-1, 0, 2, 4, 1, 0], [0, 0, 2, 4, 1, 0]], ["Em", "Mi menor, para empezar", [0, 2, 2, 0, 0, 0], [0, 2, 3, 0, 0, 0]]];
  const AIRE = [40, 45, 50, 55, 59, 64], XP = [-26, -15.6, -5.2, 5.2, 15.6, 26], XC = [-17.6, -10.56, -3.52, 3.52, 10.56, 17.6], GR = [1.72, 1.38, 1.09, .83, .58, .46], TR = (n) => 645 * 2 ** (-n / 12);
  const vib = Array.from({ length: 6 }, () => ({ t: -1e9, a: 0 })); let ac = A[0], sucio = true, ctx, sal, bufs = {};
  const mm = (y) => (663 - y) / 150, xs = (i, y) => (XP[i] + (XC[i] - XP[i]) * y / 645 + 42.1875) / 84.375;
  function audio() {
    if (!ctx) {
      const C = window.AudioContext || window.webkitAudioContext; if (!C) return; ctx = new C(); const r = ctx.sampleRate;
      const cuerpo = ctx.createBiquadFilter(); cuerpo.type = "peaking"; cuerpo.frequency.value = 190; cuerpo.gain.value = 5; cuerpo.Q.value = .9;
      const alto = ctx.createBiquadFilter(); alto.type = "highshelf"; alto.frequency.value = 3800; alto.gain.value = -5; const comp = ctx.createDynamicsCompressor();
      const sala = ctx.createConvolver(), b = ctx.createBuffer(2, r * 2.2, r); for (let c = 0; c < 2; c++) { const d = b.getChannelData(c); let l = 0; for (let i = 0; i < d.length; i++) { l += .28 * ((Math.random() * 2 - 1) - l); d[i] = l * Math.exp(-i / r * 3.1); } } sala.buffer = b;
      const m = ctx.createGain(); m.gain.value = .5; sal = cuerpo; cuerpo.connect(alto); alto.connect(comp); alto.connect(sala); sala.connect(m); m.connect(comp); const fu = ctx.createGain(), tope = ctx.createDynamicsCompressor(); fu.gain.value = 2; tope.threshold.value = -4; tope.ratio.value = 20; tope.knee.value = 0; tope.attack.value = .002; tope.release.value = .12; comp.connect(fu); fu.connect(tope); tope.connect(ctx.destination);
      ctx.onstatechange = anda;
    }
    altavoz(); if (ctx.state !== "running") { const p = ctx.resume(); if (p && p.then) p.then(anda, () => {}); } else anda();
  }
  // el iPhone en silencio apaga WebAudio salvo que la página se declare "reproductor"; en los que no tienen audioSession lo logra un audio mudo sonando
  const iOS = /iP(hone|ad|od)/.test(navigator.userAgent) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1); let mudo, espera = false; const act = $(".activa");
  function altavoz() {
    try { if (navigator.audioSession && navigator.audioSession.type !== "playback") navigator.audioSession.type = "playback"; } catch (e) {}
    if (!iOS) return;
    if (!mudo) { const n = 4000, v = new DataView(new ArrayBuffer(44 + n)), w = (o, t) => [...t].forEach((c, i) => v.setUint8(o + i, c.charCodeAt(0))); w(0, "RIFF"); v.setUint32(4, 36 + n, true); w(8, "WAVEfmt "); v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 1, true); v.setUint32(24, 8000, true); v.setUint32(28, 8000, true); v.setUint16(32, 1, true); v.setUint16(34, 8, true); w(36, "data"); v.setUint32(40, n, true); for (let i = 0; i < n; i++) v.setUint8(44 + i, 128); mudo = new Audio(URL.createObjectURL(new Blob([v], { type: "audio/wav" }))); mudo.loop = true; mudo.setAttribute("playsinline", ""); }
    if (mudo.paused) { const p = mudo.play(); if (p && p.catch) p.catch(() => {}); }
  }
  // cuando el navegador habilita el sonido: se va el botón y suena lo que se había tocado
  function anda() { const si = !!ctx && ctx.state === "running"; act.hidden = si; if (si && espera) { espera = false; rasgueo(); } }
  function nota(n) { // cuerda pulsada (Karplus-Strong), afinada con retardo fraccionario
    if (bufs[n]) return bufs[n]; const r = ctx.sampleRate, fr = 440 * 2 ** ((n - 69) / 12), T = r / fr - .5, L = Math.floor(T), fz = T - L, out = ctx.createBuffer(1, r * 4, r), d = out.getChannelData(0), z = new Float32Array(L + 1);
    let l = 0; for (let i = 0; i <= L; i++) { l += .55 * ((Math.random() * 2 - 1) - l); z[i] = l; } const q = Math.max(1, Math.floor(L * .17)), z2 = z.map((v, i) => v - z[(i + q) % (L + 1)]);
    const baja = .9985 - Math.max(0, n - 52) * .00004; let p = 0, an = 0, pic = 0;
    for (let i = 0; i < d.length; i++) { const a = z2[p], b = z2[(p + 1) % (L + 1)], y = a + (b - a) * (1 - fz); d[i] = y; z2[p] = baja * .5 * (y + an); an = y; p = (p + 1) % (L + 1); pic = Math.max(pic, Math.abs(y)); }
    for (let i = 0; i < d.length; i++) d[i] *= .7 / pic * Math.min(1, (d.length - i) / (r * .4)); return (bufs[n] = out);
  }
  const suena = [];
  function pulsa(i, esp = 0, v = 1) {
    if (ac[2][i] < 0) return; audio(); vib[i] = { t: performance.now() + esp * 1000, a: v }; pide(); if (!ctx) return; if (ctx.state !== "running") { espera = true; return; }
    const t = ctx.currentTime + .01 + esp; if (suena[i]) { suena[i].gain.cancelScheduledValues(t); suena[i].gain.setTargetAtTime(0, t, .012); }
    const s = ctx.createBufferSource(), w = ctx.createGain(), pn = ctx.createStereoPanner ? ctx.createStereoPanner() : null; s.buffer = nota(AIRE[i] + ac[2][i]); w.gain.value = .55 * v; s.connect(w); if (pn) { pn.pan.value = (i - 2.5) * .12; w.connect(pn); pn.connect(sal); } else w.connect(sal); s.start(t); suena[i] = w;
  }
  const rasgueo = () => { audio(); let n = 0; for (let i = 0; i < 6; i++) if (ac[2][i] >= 0) pulsa(i, .052 * n++, 1 - n * .03); };
  function elige(a, toca) { ac = a; $$(".acs button").forEach((b, i) => b.setAttribute("aria-pressed", A[i] === a)); $(".cual b").textContent = a[0]; $(".cual span").textContent = a[1]; sucio = true; if (toca) rasgueo(); pide(); }
  $(".acs").replaceChildren(...A.map((a) => { const b = document.createElement("button"); b.type = "button"; b.textContent = a[0]; oye(b, "click", () => elige(a, true)); return b; })); elige(A[0]);
  let px = null; const donde = (e) => { const r = cc.getBoundingClientRect(), al = r.width / (9 / 16); return [(e.clientX - r.left) / r.width, 663 - (e.clientY - r.top) / al * 150]; };
  const barre = (e) => { const [x, y] = donde(e); if (px !== null) for (let i = 0; i < 6; i++) { const s = xs(i, y); if ((px - s) * (x - s) < 0) pulsa(i, 0, lim(.55 + Math.abs(x - px) * 5, 0, 1)); } px = x; };
  oye(cc, "pointerdown", (e) => { audio(); const [x, y] = donde(e); let m = 0; for (let i = 1; i < 6; i++) if (Math.abs(xs(i, y) - x) < Math.abs(xs(m, y) - x)) m = i; if (Math.abs(xs(m, y) - x) < .06) pulsa(m); px = x; });
  oye(cc, "pointermove", (e) => { if (e.pointerType === "mouse" && !ctx) { px = donde(e)[0]; return; } for (const q of e.getCoalescedEvents ? [...e.getCoalescedEvents(), e] : [e]) barre(q); }); for (const e of ["pointerleave", "pointercancel"]) oye(cc, e, () => { px = null; });
  for (const e of ["touchend", "pointerup"]) oye(cc, e, () => audio()); oye(act, "click", () => { espera = true; audio(); });
  oye(document, "visibilitychange", () => { if (document.hidden) { if (mudo) mudo.pause(); } else if (ctx && ctx.state !== "running") act.hidden = false; });
  function dibuja(t) {
    const r = cc.getBoundingClientRect(); if (r.bottom < 0 || r.top > innerHeight) return false; const viva = vib.some((v) => t - v.t < 3200); if (!viva && !sucio) return false; sucio = false;
    const d = Math.min(devicePixelRatio || 1, 2), W = Math.round(r.width * d), H = Math.round(r.height * d); if (cc.width !== W || cc.height !== H) { cc.width = W; cc.height = H; } const L = W * 16 / 9, Y = (y) => mm(y) * L, u = L / 150;
    k.clearRect(0, 0, W, H); if (placa.complete && placa.naturalWidth) k.drawImage(placa, 0, 0, W, L);
    for (let i = 0; i < 6; i++) {
      const tr = ac[2][i], yp = tr > 0 ? TR(tr) : 645, v = vib[i], dt = (t - v.t) / 1000, am = dt < 0 || dt > 3.2 || tr < 0 ? 0 : v.a * Math.exp(-dt * 1.7) * (2.6 - i * .22) * u, gr = GR[i] * u, tono = i < 4 ? ["#4d2a10", "#f3bd77", "#8a5422"] : ["#5a5754", "#ffffff", "#9b958c"];
      const traza = (des, an, al, co) => { k.beginPath(); for (let y = 666; y >= 505; y -= 4) { const s = y < yp ? Math.sin(Math.PI * y / yp) + .35 * Math.sin(2 * Math.PI * y / yp) * Math.cos(dt * 9) : 0, x = xs(i, Math.min(y, 645)) * W + (y > 645 ? (y - 645) * (i < 3 ? -.25 : .25) * u : 0) + des * s; y === 666 ? k.moveTo(x, Y(y)) : k.lineTo(x, Y(y)); } k.strokeStyle = co; k.globalAlpha = al; k.lineWidth = an; k.stroke(); };
      k.lineJoin = "round"; k.save(); k.translate(gr * .9, gr * .5); traza(0, gr * 1.3, .5, "#000"); k.restore();
      if (am > .3) { const f = Math.cos(dt * (62 + i * 13)) * am; for (const [q, al] of [[1, .12], [-1, .12], [.6, .14], [-.6, .14]]) traza(am * q, gr, al, tono[1]); traza(f, gr, .85, tono[2]); traza(f, gr * .4, 1, tono[1]); } else { traza(0, gr, 1, tono[0]); traza(0, gr * .75, 1, tono[2]); traza(-gr * .12, gr * .3, .95, tono[1]); }
      if (i < 4 && am <= .3) { k.setLineDash([u * .16, u * .2]); traza(0, gr * .95, .35, "#1d0c02"); k.setLineDash([]); }
      k.globalAlpha = 1; k.textAlign = "center"; k.textBaseline = "middle";
      if (tr > 0) { const y = (TR(tr) + TR(tr - 1)) / 2 - 3, x = xs(i, y) * W, R = 3.5 * u, br = 1 + am / (6 * u), h = k.createRadialGradient(x, Y(y), 0, x, Y(y), R * 3.4 * br); h.addColorStop(0, "#ff9a2ecc"); h.addColorStop(.3, "#ff7a1455"); h.addColorStop(1, "#ff6a0000"); k.fillStyle = h; k.beginPath(); k.arc(x, Y(y), R * 3.4 * br, 0, 7); k.fill(); const q = k.createRadialGradient(x - R * .35, Y(y) - R * .4, 0, x, Y(y), R); q.addColorStop(0, "#ffe2ad"); q.addColorStop(.5, "#f7a53a"); q.addColorStop(1, "#c25a08"); k.fillStyle = q; k.beginPath(); k.arc(x, Y(y), R, 0, 7); k.fill(); k.fillStyle = "#2a1200"; k.font = `600 ${R * 1.15}px "Instrument Sans",sans-serif`; k.fillText(ac[3][i], x, Y(y) + R * .06); }
      if (tr < 0) { const x = xs(i, 645) * W, y = Y(655), q = 1.7 * u; k.strokeStyle = "#ff6a4a"; k.lineWidth = .8 * u; k.beginPath(); k.moveTo(x - q, y - q); k.lineTo(x + q, y + q); k.moveTo(x + q, y - q); k.lineTo(x - q, y + q); k.stroke(); }
    }
    return viva;
  }

  // ---- cuaderno
  $$(".abanico img").forEach((m, i) => { m.style.setProperty("--g", [-17, -8.5, 8.5, 17, 0][i]); m.style.setProperty("--z", i * 14); });
  const T = ["Cómo leer los dibujos", "Tus primeros 8 acordes", "Fa y Si menor, versión fácil", "Acordes lindos", "Acordes con personalidad", "Acordes que van juntos", "Cambiar sin cortar", "5 ritmos para casi todo", "Afinar y cuidarla", "Tus 15 minutos", "Tu primer mes"];
  $(".tira").replaceChildren(...T.map((t, i) => { const f = document.createElement("figure"); f.innerHTML = `<a href="/c/${i + 2}.jpg"><img loading="lazy" src="/c/${i + 2}.jpg" alt="Página ${i + 2}: ${t}"></a><figcaption>${t}</figcaption>`; return f; }));

  // ---- todo junto
  function medir() { const r = peli.getBoundingClientRect(); meta = lim(-r.top / (r.height - innerHeight)); pide(); }
  function tic(t) {
    pid = 0; const dt = Math.min(50, t - antes); antes = t; const d = meta - va; va = quieto || Math.abs(d) < .0004 ? meta : va + d * (1 - Math.exp(-dt / 110)); cuadro(va);
    const afuera = peli.getBoundingClientRect().bottom < innerHeight * .98;
    for (const c of caps) { const de = +c.dataset.de, a = +c.dataset.a, o = afuera ? 0 : Math.min(de === 0 ? 1 : lim((va - de) / .035), lim((a - va) / .035)); c.style.opacity = o; c.style.visibility = o > .01 ? "visible" : "hidden"; if (!quieto) c.style.transform = `translateY(${(1 - sua(o)) * (va < (de + a) / 2 ? 40 : -40)}px)`; }
    const ab = $(".abanico"), r = ab.getBoundingClientRect(); if (r.top < innerHeight && r.bottom > 0) ab.style.setProperty("--k", quieto ? 1 : sua(lim((innerHeight * .95 - r.top) / (innerHeight * .75))));
    const v = dibuja(t); if (v || va !== meta) pide();
  }
  oye(window, "scroll", () => { sucio = true; medir(); }); oye(window, "resize", () => { sucio = true; mide(); }); mide(); va = meta; if (document.fonts) document.fonts.ready.then(() => { sucio = true; pide(); });
  return () => { fin.abort(); cancelAnimationFrame(pid); if (mudo) mudo.pause(); if (ctx) { ctx.onstatechange = null; ctx.close(); } };
}
