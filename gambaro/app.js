'use strict';
{
const D = window.DADOS, G = window.GEO;
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const chao = s => String(s ?? '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
const P = new Map(D.pessoas.map(p => [p.id, p]));
const C = new Map(D.docs.map(d => [d.id, d]));
const L = new Map(D.lugares.map(l => [l.id, l]));
const VISTAS = ['arvore', 'acervo', 'tempo', 'lugares', 'historia'];
const calmo = matchMedia('(prefers-reduced-motion: reduce)').matches;
let vista = 'arvore';

/* ---------- parentesco ---------- */
const filhosDe = id => D.pessoas.filter(p => p.pai === id || p.mae === id).sort((a, b) => (a.n?.ano ?? 9999) - (b.n?.ano ?? 9999));
const conjugesDe = id => {
  const s = new Set((P.get(id)?.conj || []));
  for (const p of D.pessoas) if ((p.conj || []).includes(id)) s.add(p.id);
  return [...s].filter(x => P.has(x));
};
const DIRETA = new Set();
(function sobe(id) { const p = P.get(id); if (!p || DIRETA.has(id)) return; DIRETA.add(id); sobe(p.pai); sobe(p.mae); })(D.voce);
const mini = d => d.rec ? `img/r/${d.rec}` : `img/t/${d.img}`;
const docsDe = id => D.docs.filter(d => (d.gente || []).includes(id));
const iniciais = n => { const w = n.replace(/\(.*?\)/g, '').trim().split(/\s+/); return (w[0]?.[0] || '') + (w.length > 1 ? w[w.length - 1][0] : ''); };
const datas = p => {
  if (p.vivo) return '';
  const n = p.n?.txt, m = p.m?.txt;
  const quando = t => t.startsWith('c. ') ? 'por volta de ' + t.slice(3) : 'em ' + t;
  if (n && m) return `${n} – ${m}`.replaceAll('c. ', 'por volta de ');
  if (n) return (p.sexo === 'f' ? 'nascida ' : 'nascido ') + quando(n);
  if (m) return (p.sexo === 'f' ? 'morta ' : 'morto ') + quando(m);
  return '';
};
const NIVEL = {
  3: ['Comprovado por documento', '<circle cx="7" cy="7" r="6" fill="currentColor"/>'],
  2: ['Provável', '<circle cx="7" cy="7" r="5.2" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M7 1.8a5.2 5.2 0 0 1 0 10.4z" fill="currentColor"/>'],
  1: ['Hipótese', '<circle cx="7" cy="7" r="5.2" fill="none" stroke="currentColor" stroke-width="1.6" stroke-dasharray="2 2.4"/>'],
  0: ['Informado pela família', '<path d="M7 1.4l5.2 9.4H1.8z" fill="none" stroke="currentColor" stroke-width="1.6"/>'],
};
const selo = n => NIVEL[n] ? `<span class="selo"><svg viewBox="0 0 14 14" aria-hidden="true">${NIVEL[n][1]}</svg>${NIVEL[n][0]}</span>` : '';

/* texto com marcas: {p:id|texto}, {d:id|texto}, {^id} */
const rico = (t, notas) => esc(t)
  .replace(/\{p:([\w-]+)\|([^}]+)\}/g, (_, id, x) => P.has(id) ? `<a class="link" href="#p-${id}" data-p="${id}">${x}</a>` : x)
  .replace(/\{d:([\w-]+)\|([^}]+)\}/g, (_, id, x) => C.has(id) ? `<a class="link" href="#d-${id}" data-d="${id}">${x}</a>` : x)
  .replace(/\{\^([\w-]+)\}/g, (_, id) => {
    if (!C.has(id)) return '';
    let i = notas.indexOf(id); if (i < 0) i = notas.push(id) - 1;
    return `<button class="nota" data-d="${id}" aria-label="Nota ${i + 1}: ${esc(C.get(id).titulo)}">${i + 1}</button>`;
  });

/* ---------- navegação ---------- */
function mostra(v) {
  vista = v; document.body.dataset.vista = v;
  for (const s of VISTAS) $('#' + s).hidden = s !== v;
  $$('.abas a').forEach(a => a.getAttribute('href') === '#' + v ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current'));
  $$('.controles').forEach(c => c.hidden = c.dataset.de !== v);
  if (v === 'arvore') arvore.abre();
  if (v === 'lugares') mapa.abre();
}
function rota() {
  const h = decodeURIComponent(location.hash.slice(1));
  if (VISTAS.includes(h)) { fechaPainel(); if (visor.open) visor.close(); mostra(h); return; }
  const m = h.match(/^([pdl])-(.+)$/);
  if (visor.open && m?.[1] !== 'd') visor.close();
  if (!m) { mostra(vista); return; }
  mostra(vista);
  if (m[1] === 'p' && P.has(m[2])) pessoa(m[2]);
  else if (m[1] === 'd' && C.has(m[2])) abreDoc(m[2]);
  else if (m[1] === 'l' && L.has(m[2])) { mostra('lugares'); lugar(m[2]); }
}
const vai = h => { if (location.hash === '#' + h) rota(); else location.hash = h; };
addEventListener('hashchange', rota);

// uma falha de rede numa imagem: tenta de novo uma vez
document.addEventListener('error', e => { const i = e.target; if (i.tagName === 'IMG' && i.src && !i.dataset.outra) { i.dataset.outra = 1; const s = i.src; setTimeout(() => { if (i.src === s) i.src = s; }, 900); } }, true);
document.addEventListener('click', e => {
  const b = e.target.closest('[data-p],[data-d],[data-l],[data-ir]');
  if (!b) return;
  if (b.tagName === 'A') e.preventDefault();
  if (b.dataset.p) vai('p-' + b.dataset.p);
  else if (b.dataset.d) { listaVisor = b.dataset.lista ? b.dataset.lista.split(',') : null; vai('d-' + b.dataset.d); }
  else if (b.dataset.l) vai('l-' + b.dataset.l);
  else if (b.dataset.ir) { fechaPainel(); vai(b.dataset.ir); }
});

/* ---------- painel ---------- */
const painel = $('#painel');
let volta = null;
function abrePainel(html, rotulo) {
  if (painel.hidden) volta = document.activeElement;
  painel.innerHTML = `<button class="fecha" aria-label="Fechar">×</button>${html}`;
  painel.setAttribute('aria-label', rotulo); painel.hidden = false; painel.scrollTop = 0;
  $('.fecha', painel).onclick = () => { fechaPainel(); history.replaceState(null, '', '#' + vista); };
}
function fechaPainel() { if (painel.hidden) return; painel.hidden = true; arvore.marca(null); volta?.isConnected && volta.focus?.({ preventScroll: true }); }
const chip = id => { const p = P.get(id); return p ? `<button data-p="${id}">${esc(p.curto || p.nome)}</button>` : ''; };
const tira = ids => ids.length ? `<div class="tira">${ids.filter(i => C.get(i).img).map(i => `<button data-d="${i}" data-lista="${ids.join(',')}" aria-label="Abrir ${esc(C.get(i).titulo)}"><img src="${mini(C.get(i))}" alt="" loading="lazy"></button>`).join('')}</div>` : '';

function pessoa(id) {
  const p = P.get(id), ds = docsDe(id), pais = [p.pai, p.mae].filter(x => P.has(x)), cj = conjugesDe(id), fl = filhosDe(id);
  const linhas = [
    pais.length && [p.eloPais === 1 ? 'Pais (hipótese)' : p.eloPais === 2 ? 'Pais (prováveis)' : 'Pais', pais], cj.length && ['Casamento', cj], ...[[0, 'Filhos'], [2, 'Filhos (prováveis)'], [1, 'Filhos (hipótese)']].map(([g, t]) => { const x = fl.filter(f => (f.eloPais || 0) === g).map(f => f.id); return x.length && [t, x]; }),
  ].filter(Boolean);
  abrePainel(`
    <h2>${esc(p.nome)}</h2>
    <p class="sub">${esc([p.rel, datas(p)].filter(Boolean).join('; '))}</p>
    ${selo(p.nivel)}
    <div class="botoes" style="display:flex;gap:8px;margin-top:16px;flex-wrap:wrap">
      <button class="botao" data-ver="${id}">Ver na árvore</button>
      ${temAntepassados(id) ? `<button class="botao leve" data-leque="${id}">Abrir leque</button>` : ''}
    </div>
    <div class="texto" style="margin-top:18px">${(p.texto || []).map(t => `<p>${rico(t, [])}</p>`).join('')}</div>
    ${p.falta ? `<div class="pend"><b>O que falta</b>${rico(p.falta, [])}</div>` : ''}
    ${ds.some(d => d.img) ? `<h3>Documentos</h3>${tira(ds.map(d => d.id))}` : ''}
    ${(p.eventos || []).length ? `<h3>Vida</h3><ul class="eventos">${p.eventos.map(e => `<li><time>${esc(e.txt || e.ano)}</time><div>${rico(e.oque, [])}${e.doc && C.has(e.doc) ? ` <a class="link" href="#d-${e.doc}" data-d="${e.doc}">${C.get(e.doc).img ? 'Ver documento' : 'Ver fonte'}</a>` : ''}</div></li>`).join('')}</ul>` : ''}
    ${linhas.length ? `<h3>Família</h3><dl class="parentes">${linhas.map(([t, x]) => `<dt>${t}</dt><dd class="gente">${x.map(chip).join('')}</dd>`).join('')}</dl>` : ''}
    ${ds.length ? `<h3>Fontes</h3><ol class="fontes">${ds.map(d => `<li><a class="link" href="#d-${d.id}" data-d="${d.id}">${esc(d.titulo)}</a>. ${esc(d.ref || '')}</li>`).join('')}</ol>` : ''}
  `, p.nome);
  $('[data-ver]', painel).onclick = () => { mostra('arvore'); if (innerWidth < 860) { $('#aviso').hidden = true; fechaPainel(); } arvore.foca(id); };
  const lq = $('[data-leque]', painel); if (lq) lq.onclick = () => { mostra('arvore'); $('#aviso').hidden = true; if (innerWidth < 860) fechaPainel(); arvore.leque(id); };
  if (vista === 'arvore') arvore.marca(id);
}
/* fatos do mesmo dia e do mesmo documento viram um item só: o nascimento vale pelo filho, a chegada pela lista */
function fatos(ev, classe = '') {
  const grupos = new Map();
  [...ev].sort((a, b) => a.e.k - b.e.k).forEach(x => { const c = [x.e.k, x.e.txt, x.e.doc].join('|'); grupos.has(c) ? grupos.get(c).push(x) : grupos.set(c, [x]); });
  const nome = (p, extra = null) => `<a class="${classe}" href="#p-${p.id}" data-p="${p.id}">${esc(extra === null ? p.nome : p.curto || p.nome)}</a>${extra || ''}`;
  const viagem = x => /^(Entra na|Chega a[o ]|Está na lista)/.test(x.e.oque), idade = x => { const m = x.e.oque.match(/\b(\d+) anos?\b/); return m ? ` (${m[1]})` : ''; };
  return [...grupos.values()].map(xs => {
    if (xs.some(x => /^Nasce( em|\.)/.test(x.e.oque))) xs = xs.filter(x => !/^Nasce [oa] |quando nasce/.test(x.e.oque));
    const casa = xs.find(x => /^Casa /.test(x.e.oque)); if (casa) xs = xs.filter(x => x === casa || !/^Casa /.test(x.e.oque));
    const vai = xs.filter(viagem), resto = xs.filter(x => !viagem(x));
    const partes = [...resto.map(x => `<p>${nome(x.p)}. ${rico(x.e.oque, [])}</p>`)];
    if (vai.length) partes.push(`<p>${nome(vai[0].p)}. ${rico(vai[0].e.oque, [])}${vai.length > 1 ? ` Na mesma lista: ${vai.slice(1).map(x => nome(x.p, idade(x))).join(', ')}.` : ''}</p>`);
    return `<li><time>${esc(xs[0].e.txt || xs[0].e.ano)}</time><div>${partes.join('')}</div></li>`;
  }).join('');
}
const temAntepassados = id => { const p = P.get(id); return !!(p && (P.has(p.pai) || P.has(p.mae))); };

function lugar(id) {
  const l = L.get(id), gente = D.pessoas.filter(p => (p.eventos || []).some(e => e.lugar === id));
  const ds = D.docs.filter(d => d.lugar === id);
  abrePainel(`
    <h2>${esc(l.nome)}</h2><p class="sub">${esc(l.regiao)}</p>
    <div class="texto" style="margin-top:16px"><p>${rico(l.texto || '', [])}</p></div>
    ${ds.some(d => d.img) ? `<h3>Documentos</h3>${tira(ds.map(d => d.id))}` : ''}
    ${ds.some(d => !d.img) ? `<h3>Fontes sem imagem aqui</h3><ol class="fontes">${ds.filter(d => !d.img).map(d => `<li><a class="link" href="#d-${d.id}" data-d="${d.id}">${esc(d.titulo)}</a>. ${esc(d.data)}</li>`).join('')}</ol>` : ''}
    ${gente.length ? `<h3>Pessoas e fatos</h3><ul class="eventos">${fatos(gente.flatMap(p => p.eventos.filter(e => e.lugar === id).map(e => ({ p, e }))), 'link')}</ul>` : ''}
  `, l.nome);
}

/* ---------- árvore ---------- */
const arvore = (() => {
  const svg = d3.select('#arvore>svg'), eixo = svg.append('g').attr('class', 'eixo'), cena = svg.append('g'), faixa = svg.append('g').attr('class', 'faixa');
  const LIN = 50, Y0 = 1700;
  let PXANO = 11;
  const X = a => (a - Y0) * PXANO;
  let modo = 'linhas', ramo = D.ramos[0].id, focoLeque = D.voce, caixa = null, feito = false, pos = new Map(), T = d3.zoomIdentity;
  const zoom = d3.zoom().scaleExtent([.08, 4]).on('zoom', ev => { const k0 = T.k; T = ev.transform; cena.attr('transform', T); if (k0 !== T.k) rotula(); desenhaEixo(); $('#nivel').textContent = Math.round(T.k * 100) + '%'; });
  svg.call(zoom).on('dblclick.zoom', null);
  const tam = () => { const r = svg.node().getBoundingClientRect(); return [r.width || innerWidth, r.height || innerHeight]; };

  function ordem(r) {
    if (r.ordem) return r.ordem.filter(id => P.has(id)).map(id => [id, 0]);
    const out = [], visto = new Set();
    const visita = (id, prof) => {
      if (visto.has(id) || !P.has(id)) return; visto.add(id); out.push([id, prof]);
      for (const c of conjugesDe(id)) if (!visto.has(c) && P.get(c).ramo === r.id) { visto.add(c); out.push([c, prof]); }
      const cs = [id, ...conjugesDe(id)];
      const f = D.pessoas.filter(p => cs.includes(p.pai) || cs.includes(p.mae)).filter(p => p.ramo === r.id).sort((a, b) => (a.n?.ano ?? 9999) - (b.n?.ano ?? 9999));
      f.forEach(x => visita(x.id, prof + 1));
    };
    r.raizes.forEach(x => visita(x, 0));
    D.pessoas.filter(p => p.ramo === r.id && !visto.has(p.id)).forEach(p => visita(p.id, 0));
    return out;
  }

  function linhas() {
    cena.selectAll('*').remove(); pos.clear(); eixo.style('display', null); faixa.style('display', null);
    const rs = ramo === 'todos' ? D.ramos.filter(r => !r.atalho) : D.ramos.filter(r => r.id === ramo);
    PXANO = rs.length === 1 && rs[0].px ? (innerWidth < 860 ? rs[0].px[1] : innerWidth < 1180 ? 2.4 : rs[0].px[0]) : 11;
    let y = 0; const nos = [], titulos = [];
    for (const r of rs) {
      const os = ordem(r).map(([id]) => P.get(id));
      const xs = os.map(p => p.vivo ? 2030 : p.n?.ano).filter(Boolean), x0 = Math.min(...xs);
      titulos.push([X(x0), y, r]); y += 78;
      for (const p of os) {
        let a = p.n?.ano, b = p.m?.ano, aberto = false;
        if (p.vivo) { a = 2030 + (p.col || 0) * 26; b = a + 22; }
        else { const ult = Math.max(a || 0, p.ate || 0, ...(p.eventos || []).map(e => e.ano)); if (!b) { b = ult + 10; aberto = true; } if (!a) a = Math.min(b - 30, ...(p.eventos || []).map(e => e.ano - 20)); p.solido = Math.max(.08, Math.min(1, (ult - a) / (b - a))); }
        nos.push({ p, a, b, y, aberto }); pos.set(p.id, { x: X(a), x2: X(b), y, a, b }); y += LIN;
      }
      y += 60;
    }
    const gE = cena.append('g'), gN = cena.append('g');
    for (const [x, yy, r] of titulos) {
      gN.append('text').attr('class', 'ramo-titulo').attr('x', x).attr('y', yy + 14).text(r.nome);
      if (r.nota) gN.append('text').attr('class', 'ramo-nota').attr('x', x).attr('y', yy + 40).text(r.nota);
    }
    for (const n of nos) {
      const p = n.p, me = pos.get(p.id), pai = pos.get(p.pai) || pos.get(p.mae), ambos = pos.get(p.pai) && pos.get(p.mae);
      if (pai) {
        const ys = ambos ? Math.max(pos.get(p.pai).y, pos.get(p.mae).y) : pai.y, xx = me.x, px = Math.min(Math.max(xx, pai.x + 6), pai.x2 - 4);
        gE.append('path').attr('class', 'elo' + (DIRETA.has(p.id) ? ' dir' : '') + (p.eloPais === 1 ? ' hip' : p.eloPais === 2 ? ' prov' : '')).attr('d', p.vivo
          ? `M${pai.x2},${pai.y + 15}C${pai.x2 + 30},${pai.y + 15} ${xx - 40},${me.y + 15} ${xx},${me.y + 15}`
          : `M${px},${ys + 30}C${px},${ys + 46} ${xx},${me.y - 14} ${xx},${me.y + 6}`);
        if (p.eloPais) gN.append('text').attr('class', 'grau' + (p.eloPais === 1 ? ' hip' : '')).attr('text-anchor', 'end').attr('x', xx - 12).attr('y', me.y + 20).text(p.eloPais === 1 ? 'hipótese' : 'provável');
      }
    }
    for (const e of D.pontes || []) {
      const a = pos.get(e.de), b = pos.get(e.para); if (!a || !b) continue;
      gE.append('path').attr('class', 'elo hip').attr('d', `M${a.x2},${a.y + 15}C${a.x2 + 160},${a.y + 15} ${b.x - 160},${b.y + 15} ${b.x},${b.y + 15}`);
    }
    const g = gN.selectAll('g.vida').data(nos).join('g').attr('class', 'vida').attr('tabindex', 0).attr('role', 'button')
      .attr('data-p', d => d.p.id).attr('aria-label', d => `${d.p.nome}, ${datas(d.p) || d.p.rel || ''}`).attr('transform', d => `translate(${X(d.a)},${d.y})`);
    g.append('rect').attr('class', 'barra').attr('height', 30).attr('rx', 15).attr('width', d => Math.max(34, X(d.b) - X(d.a)))
      .attr('fill', d => cor(d)).attr('stroke', contorno).attr('stroke-dasharray', d => d.p.nivel === 1 ? '3 5' : null);
    g.append('text').attr('class', 'nm').attr('x', 14).attr('y', 21).text(d => d.p.curto || d.p.nome).each(function (d) { d.tw = this.getComputedTextLength(); d.fora = d.tw > X(d.b) - X(d.a) - 22; });
    g.append('text').attr('class', 'datas').attr('y', 20.5).attr('x', function (d) {
      const t = this.previousSibling, w = t.getComputedTextLength(); return d.fora ? Math.max(34, X(d.b) - X(d.a)) + 18 + w : Math.max(34, X(d.b) - X(d.a)) + 10;
    }).text(d => d.p.vivo ? '' : datasCurtas(d.p));
    for (const d of nos) for (const e of (d.p.eventos || [])) if (e.marco && e.ano >= d.a && e.ano <= d.b + 1)
      gN.append('circle').attr('class', 'marco').attr('cx', X(e.ano)).attr('cy', d.y + 30).attr('r', 5).attr('fill', 'var(--rio3)').attr('stroke', '#fff').attr('stroke-width', 1.8).append('title').text(`${e.ano}: ${e.oque.replace(/\{[^|}]*\|?|\}/g, '')}`);
    g.on('keydown', (ev, d) => { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); vai('p-' + d.p.id); } });
    rotula(); caixa = cena.node().getBBox();
  }
  function rotula(forca) {
    if (modo !== 'linhas') return;
    const k = T.k, longe = k < .62, fs = Math.max(17, Math.min(40, 12.8 / k)), fd = Math.max(13, Math.min(24, 13 / k));
    cena.selectAll('g.vida').each(function (d) {
      const g = d3.select(this), nome = g.select('.nm'), w = Math.max(34, X(d.b) - X(d.a)), fora = fs > 25 || d.tw * fs / 17 > w - 22;
      nome.attr('x', fora ? w + (longe ? 6 / k : 9) : 14).attr('y', 15 + fs * .35).style('font-size', fs + 'px').style('fill', fora || d.p.nivel === 1 || d.p.vivo ? 'var(--claro)' : '#3a1409');
      g.select('.datas').style('display', longe ? 'none' : null).style('font-size', fd + 'px').attr('x', w + 10 + (fora ? d.tw * fs / 17 + 8 : 0));
    });
    cena.selectAll('.ramo-titulo').style('font-size', Math.max(30, Math.min(52, 17 / k)) + 'px');
    cena.selectAll('.ramo-nota').style('display', longe ? 'none' : null).style('font-size', Math.max(15, 14 / k) + 'px');
    cena.selectAll('.grau').style('font-size', Math.max(13, Math.min(38, 12.5 / k)) + 'px'); cena.selectAll('.grau:not(.hip)').style('display', longe ? 'none' : null);
    cena.selectAll('.marco').attr('r', longe ? 7 : 5);
  }
  const curta = x => !x?.txt ? '' : /^c\./.test(x.txt) ? 'c. ' + x.ano : /^antes/.test(x.txt) ? 'até ' + x.ano : String(x.ano);
  const datasCurtas = p => { const n = curta(p.n), m = curta(p.m); return n && n === m ? n : n && m ? `${n} – ${m}` : m ? `m. ${m}` : n ? `n. ${n}` : ''; };
  const contorno = d => d.p.nivel === 1 || d.p.vivo ? 'var(--casca)' : 'none';
  const cor = d => {
    if (d.p.vivo) return 'var(--rio2)'; if (d.p.nivel === 1) return 'transparent';
    const c = DIRETA.has(d.p.id) ? '#ff9b80' : d.p.sangue === false ? '#d9c6bb' : '#f7bfa9';
    if (!d.aberto) return c;
    const id = 'g' + d.p.id; svg.select('defs').append('linearGradient').attr('id', id).selectAll('stop').data([[0, 1], [d.p.solido, 1], [1, .12]]).join('stop').attr('offset', s => s[0]).attr('stop-color', c).attr('stop-opacity', s => s[1]);
    return `url(#${id})`;
  };

  function desenhaEixo() {
    if (modo !== 'linhas') return;
    const [w, h] = tam(), a0 = Y0 + (-T.x / T.k) / PXANO, a1 = Y0 + ((w - T.x) / T.k) / PXANO, px = PXANO * T.k;
    const passo = px > 26 ? 5 : px > 9 ? 10 : px > 4 ? 25 : px > 1.6 ? 50 : 100, ts = [];
    for (let a = Math.ceil(a0 / passo) * passo; a <= Math.min(a1, 2026); a += passo) ts.push(a);
    eixo.selectAll('line').data(ts, d => d).join('line').attr('x1', d => T.applyX(X(d))).attr('x2', d => T.applyX(X(d))).attr('y1', 0).attr('y2', h);
    const cel = w < 860, alto = cel ? 98 : 104;
    faixa.selectAll('rect').data([0]).join('rect').attr('y', cel ? 0 : h - alto).attr('width', w).attr('height', alto).attr('fill', cel ? 'url(#cimo)' : 'url(#pe)');
    faixa.selectAll('text').data(ts, d => d).join('text').attr('text-anchor', 'middle').attr('x', d => T.applyX(X(d))).attr('y', cel ? 80 : h - 78).text(d => d);
  }

  const mede = (() => { const c = document.createElement('canvas').getContext('2d'); return (t, fam) => { c.font = `100px ${fam === 'sans' ? '"Archivo",Arial,sans-serif' : '"Bodoni Moda",Didot,serif'}`; return c.measureText(t).width / 100; }; })();
  /* maior corpo que cabe em W x H, quebrando o nome em até três linhas */
  function acomoda(ps, W, H, max, dt, fam) {
    let melhor = { fs: 0 };
    const tenta = (lns, data) => { const fs = Math.min(max, W / Math.max(...lns.map(l => mede(l, fam)), data ? mede(data, 'sans') * .62 : 0), H / (lns.length * 1.1 + (data ? .75 : 0))); if (fs > melhor.fs * 1.04) melhor = { fs, lns, data }; };
    const corta = (i, lns) => { if (i === ps.length) return tenta(lns, dt); for (let j = ps.length; j > i; j--) if (lns.length < 3) corta(j, [...lns, ps.slice(i, j).join(' ')]); };
    corta(0, []);
    if (dt && melhor.fs < max * .5) { const a = melhor; dt = ''; melhor = { fs: a.fs * 1.12, lns: a.lns, data: a.data }; corta(0, []); }
    return melhor;
  }
  /* leque: a cauda do gambaro. O ângulo de cada placa cresce com o que se conhece acima dela */
  function leque(id) {
    cena.selectAll('*').remove(); pos.clear(); eixo.style('display', 'none'); faixa.style('display', 'none');
    const alt = i => { const p = P.get(i); return p ? 1 + Math.max(alt(p.pai), alt(p.mae)) : 0; };
    const estreito = innerWidth < 860, p0 = P.get(id), N = Math.max(2, Math.min(estreito ? 4 : 7, alt(id) - 1)), R0 = 74, DR = 104, A = Math.PI * (estreito ? .96 : 1.08);
    const pt = (a, r) => [Math.sin(a) * r, -Math.cos(a) * r];
    const peso = (i, nv) => { const p = P.get(i); return !p ? (nv === 1 ? 1.5 : estreito ? .8 : .62) : nv >= N ? 1 : Math.max(1, peso(p.pai, nv + 1) + peso(p.mae, nv + 1)); };
    const cel = [];
    const pais = (p, de, nv, a0, a1, cert) => {
      if (nv > N) return;
      const a = peso(p.pai, nv), b = peso(p.mae, nv), m = a0 + (a1 - a0) * a / (a + b), c = Math.min(cert, p.eloPais || 3);
      for (const [pid, x0, x1, lado] of [[p.pai, a0, m, 'pai'], [p.mae, m, a1, 'mãe']]) {
        cel.push({ pid, nv, a0: x0, a1: x1, lado, de, cert: c }); if (P.has(pid)) pais(P.get(pid), pid, nv + 1, x0, x1, c);
      }
    };
    pais(p0, id, 1, -A / 2, A / 2, 3);
    const g = cena.append('g').attr('class', 'leque');
    const tons = ['#ff8a6d', '#ffa287', '#fbb79f', '#f7c6b2', '#f3d2c2', '#efdccf', '#ebe3da'];
    cel.sort((a, b) => b.nv - a.nv);
    for (const c of cel) {
      const ri = R0 + (c.nv - 1) * DR, ro = ri + DR, m = (c.a0 + c.a1) / 2, larg = (c.a1 - c.a0) * ro, ultima = !cel.some(o => o.nv === c.nv + 1 && o.a0 >= c.a0 - 1e-9 && o.a1 <= c.a1 + 1e-9), bojo = ultima ? Math.min(30, larg * .16) : 0;
      const [x0, y0] = pt(c.a0, ri), [x1, y1] = pt(c.a0, ro), [cx, cy] = pt(m, (ro + bojo) / Math.max(.72, Math.cos((c.a1 - c.a0) / 2))), [x2, y2] = pt(c.a1, ro), [x3, y3] = pt(c.a1, ri);
      const borda = c.a1 - c.a0 > .5 ? d3.range(0, 1.001, .05).map(t => 'L' + pt(c.a0 + (c.a1 - c.a0) * t, ro + Math.sin(Math.PI * t) * bojo)).join('') : `Q${cx},${cy} ${x2},${y2}`;
      const p = P.get(c.pid), grande = c.a1 - c.a0 > Math.PI ? 1 : 0;
      const el = g.append('path').attr('class', 'placa' + (!p ? ' vazia' : c.cert === 1 ? ' hip' : c.cert === 2 ? ' prov' : '')).attr('d', `M${x0},${y0}L${x1},${y1}${borda}L${x3},${y3}A${ri},${ri} 0 ${grande} 0 ${x0},${y0}Z`);
      if (p) el.attr('fill', c.cert === 1 ? null : tons[Math.min(6, c.nv - 1)]).attr('data-p', c.pid).attr('tabindex', 0).attr('role', 'button').attr('aria-label', p.nome + (c.cert === 1 ? ', hipótese' : c.cert === 2 ? ', provável' : '')).on('keydown', ev => { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); vai('p-' + c.pid); } });
      const cls = !p ? 'vtxt' : c.cert === 1 ? 'htxt' : '', dt = p && !p.vivo ? datasCurtas(p) : '', la = (c.a1 - c.a0) * (ri + DR * .5), arco = la > 104;
      const W = arco ? (c.a1 - c.a0) * (ri + DR * .34) * .93 : DR * .88, H = arco ? DR * .84 : (c.a1 - c.a0) * (ri + DR * .3) * .92;
      const vz = !p && P.get(c.de).vazio?.[c.lado], nm = (p ? p.curto || p.nome : vz || c.lado + ' ?').split(' ');
      let { fs, lns, data } = acomoda(nm, W, H, p ? (estreito ? 38 : 25) : estreito ? 26 : 15, dt, p ? 'serifa' : 'sans');
      if (!p && !vz && fs < (estreito ? 18 : 11)) { lns = ['?']; fs = estreito ? 24 : 14; }
      const fd = Math.max(fs * .62, estreito ? 21 : 11), tot = lns.length * fs * 1.1 + (data ? fd * 1.2 : 0), todas = [...lns.map((t, k) => [t, fs, tot / 2 - fs * (.84 + 1.1 * k), '']), ...(data ? [[data, fd, tot / 2 - lns.length * fs * 1.1 - fd * .95, ' dt']] : [])];
      if (arco) todas.forEach(([tx, tam, y, k2], k) => {
        const r = ri + DR * .5 + y, [ax, ay] = pt(c.a0, r), [bx, by] = pt(c.a1, r), nid = `arco-${c.nv}-${Math.round(c.a0 * 1000)}-${k}`;
        svg.select('defs').append('path').attr('id', nid).attr('d', `M${ax},${ay}A${r},${r} 0 ${grande} 1 ${bx},${by}`);
        g.append('text').attr('class', cls + k2).attr('font-size', tam).append('textPath').attr('href', '#' + nid).attr('startOffset', '50%').text(tx);
      });
      else {
        const [tx, ty] = pt(m, ri + DR * .5), giro = (m < 0 ? m + Math.PI / 2 : m - Math.PI / 2) * 180 / Math.PI, t = g.append('g').attr('transform', `translate(${tx},${ty}) rotate(${giro})`);
        todas.forEach(([x, tam, y, k2]) => t.append('text').attr('class', cls + k2).attr('font-size', tam).attr('y', -y).text(x));
      }
    }
    g.append('circle').attr('r', R0 - 5).attr('fill', '#fff').attr('data-p', id).style('cursor', 'pointer');
    const n = (p0.curto || p0.nome).split(' '), fc = n.length < 2 && estreito ? 31 : 21, t = g.append('text').attr('y', fc * .34 - (n.length - 1) * 11);
    n.forEach((s, i) => t.append('tspan').attr('x', 0).attr('dy', i ? 22 : 0).attr('font-size', fc).text(s));
    const hip = cel.some(c => P.has(c.pid) && c.cert === 1), prov = cel.some(c => P.has(c.pid) && c.cert === 2);
    if (hip || prov) {
      const l = g.append('text').attr('class', 'legenda').attr('y', R0 + (estreito ? 44 : 34)), fl = estreito ? 27 : 16;
      [hip && 'Pontilhado: hipótese, falta o documento', prov && 'Tracejado: provável'].filter(Boolean).forEach((s, i) => l.append('tspan').attr('x', 0).attr('dy', i ? '1.4em' : 0).attr('font-size', fl).text(s));
    }
    caixa = cena.node().getBBox();
  }

  function enquadra(anima = true, k0) {
    if (!caixa) return; const [w, h] = tam(), estreito = w < 860;
    const av = $('#aviso'), esq = !estreito && av && !av.hidden ? av.offsetWidth + 40 : 20, topo = estreito && av && !av.hidden ? av.offsetHeight + 78 : estreito && modo === 'linhas' ? 106 : 76, base = estreito ? 175 : w < 1180 ? 150 : 96;
    const dir = !estreito && !painel.hidden ? painel.offsetWidth + 20 : 30, lw = w - esq - dir, lh = h - topo - base;
    const kmin = modo !== 'linhas' ? .08 : ramo === 'todos' ? .3 : w < 1180 ? .55 : .7, k = Math.max(kmin, Math.min(k0 || 1.25, lw / caixa.width, lh / caixa.height));
    const x = esq + Math.max(0, (lw - caixa.width * k) / 2) - caixa.x * k, y = topo + Math.max(0, (lh - caixa.height * k) / 2) - caixa.y * k;
    (anima && !calmo ? svg.transition().duration(600) : svg).call(zoom.transform, d3.zoomIdentity.translate(x, y).scale(k));
  }
  function foca(id) {
    const p = P.get(id); if (!p) return;
    const cabe = ramo === 'todos' || ordem(D.ramos.find(r => r.id === ramo)).some(([i]) => i === id);
    if (modo !== 'linhas' || !cabe) { modo = 'linhas'; if (!cabe) ramo = p.ramo; $('#ramo').value = ramo; desenha(false); botoes(); }
    const q = pos.get(id); if (!q) return; const [w, h] = tam(), largo = w > 860, k = largo ? 1 : .8, dx = largo ? (w - 430) / 2 : w * .22, dy = largo ? h / 2 : h * .16 + 60;
    (calmo ? svg : svg.transition().duration(650)).call(zoom.transform, d3.zoomIdentity.translate(dx - (q.x + (largo ? Math.min(120, (q.x2 - q.x) / 2) : 0)) * k, dy - q.y * k).scale(k)); marca(id);
  }
  function marca(id) { cena.selectAll('g.vida').select('rect.barra').attr('stroke', d => d.p.id === id ? '#fff' : contorno(d)).attr('stroke-width', d => d.p.id === id ? 3 : 1.4); }
  function desenha(anima = true) { svg.select('defs').selectAll('*').remove(); const pe = svg.select('defs').append('linearGradient').attr('id', 'pe').attr('x2', 0).attr('y2', 1); pe.append('stop').attr('stop-color', 'var(--rio)').attr('stop-opacity', 0); pe.append('stop').attr('offset', .3).attr('stop-color', 'var(--rio)'); const cm = svg.select('defs').append('linearGradient').attr('id', 'cimo').attr('x2', 0).attr('y2', 1); cm.append('stop').attr('offset', .8).attr('stop-color', 'var(--rio)'); cm.append('stop').attr('offset', 1).attr('stop-color', 'var(--rio)').attr('stop-opacity', 0); modo === 'linhas' ? linhas() : leque(focoLeque); enquadra(anima); }
  function botoes() { $$('#modo button').forEach(b => b.setAttribute('aria-pressed', b.dataset.modo === modo)); $('#rotulo-ramo').hidden = modo !== 'linhas'; $('#rotulo-foco').hidden = modo === 'linhas'; $('#foco').value = focoLeque; }

  $('#ramo').innerHTML = D.ramos.map(r => `<option value="${r.id}">${esc(r.menu || r.nome)}</option>`).join('') + '<option value="todos">Todos os ramos</option>';
  $('#foco').innerHTML = D.pessoas.filter(p => p.id === D.voce || temAntepassados(p.id) && (temAntepassados(p.pai) || temAntepassados(p.mae))).map(p => `<option value="${p.id}">${esc(p.nome)}</option>`).join('');
  $('#ramo').onchange = e => { ramo = e.target.value; desenha(); };
  $('#foco').onchange = e => { focoLeque = e.target.value; desenha(); };
  $$('#modo button').forEach(b => b.onclick = () => { modo = b.dataset.modo; botoes(); desenha(); });
  $('#mais').onclick = () => svg.transition().duration(calmo ? 0 : 200).call(zoom.scaleBy, 1.35);
  $('#menos').onclick = () => svg.transition().duration(calmo ? 0 : 200).call(zoom.scaleBy, .74);
  $('#caber').onclick = () => enquadra();
  svg.append('defs');
  return {
    abre() { if (!feito) { feito = true; botoes(); desenha(false); document.fonts?.ready.then(() => { if (vista === 'arvore') desenha(false); }); } },
    foca, marca, leque(id) { modo = 'leque'; if (![...$('#foco').options].some(o => o.value === id)) $('#foco').add(new Option(P.get(id).nome, id)); focoLeque = id; botoes(); desenha(); }, redesenha: () => feito && enquadra(false),
    ramo(id) { modo = 'linhas'; ramo = id; $('#ramo').value = id; botoes(); desenha(); },
  };
})();

/* ---------- acervo ---------- */
{
  const ord = [...D.docs].sort((a, b) => a.k - b.k), ids = ord.map(d => d.id).join(',');
  const peca = (d, l) => `<button class="peca" data-d="${d.id}" data-lista="${l}">${d.img ? `<img src="${mini(d)}" width="${d.rw || d.w}" height="${d.rh || d.h}" alt="" loading="lazy">` : `<div class="sem-img">${esc(d.arquivo)}</div>`}<b>${esc(d.titulo)}</b><span>${esc(d.data)}</span></button>`;
  $('#mural').innerHTML = D.textos.grupos.map(([g, t, sub]) => { const ds = ord.filter(d => d.grupo === g), l = ds.map(d => d.id).join(','); return `<section><h2>${esc(t)}</h2><p>${esc(sub)}</p><div class="parede">${ds.map(d => peca(d, l)).join('')}</div></section>`; }).join('');
  $('#indice tbody').innerHTML = ord.map(d => `<tr><td>${esc(d.data)}</td><td><button data-d="${d.id}" data-lista="${ids}">${esc(d.titulo)}</button></td><td class="some">${esc(d.arquivo)}</td><td class="some">${esc(NIVEL[d.nivel]?.[0] || 'Contexto')}</td></tr>`).join('');
  $$('#modo-acervo button').forEach(b => b.onclick = () => { const m = b.dataset.modo; $('#mural').hidden = m !== 'mural'; $('#caixa-indice').hidden = m === 'mural'; $$('#modo-acervo button').forEach(x => x.setAttribute('aria-pressed', x === b)); });
}

/* ---------- linha do tempo ---------- */
{
  $('#relatos').innerHTML = D.relatos.map(r => { const d = C.get(r.doc); return `<li><div class="ano">${esc(r.ano)}${r.sub ? `<small>${esc(r.sub)}</small>` : ''}</div>${d?.img ? `<button class="foto" data-d="${d.id}" aria-label="Abrir ${esc(d.titulo)}"><img src="${mini(d)}" alt="" loading="lazy"></button>` : d ? `<button class="foto" data-d="${d.id}" aria-label="Abrir ${esc(d.titulo)}"><span class="sem-img">${esc(d.tipo.split(',')[0])}</span></button>` : '<span></span>'}<div><h2>${esc(r.titulo)}</h2><p>${rico(r.texto, [])}</p><div class="gente">${(r.gente || []).map(chip).join('')}</div></div></li>`; }).join('');
  $('#fatos').innerHTML = fatos(D.pessoas.flatMap(p => (p.eventos || []).map(e => ({ p, e }))));
  $$('#modo-tempo button').forEach(b => b.onclick = () => { const m = b.dataset.modo; $('#relatos').hidden = m !== 'relatos'; $('#fatos').hidden = m === 'relatos'; $$('#modo-tempo button').forEach(x => x.setAttribute('aria-pressed', x === b)); $('#tempo').scrollTop = 0; });
}

/* ---------- lugares ---------- */
const mapa = (() => {
  const svg = d3.select('#lugares>svg'), cena = svg.append('g'), topo = svg.append('g'), W = 4000;
  const pr = (lon, lat) => [(lon + 180) / 360 * W, (1 - Math.log(Math.tan(Math.PI / 4 + lat * Math.PI / 360)) / Math.PI) / 2 * W];
  const anel = r => { let s = ''; for (let i = 0; i < r.length; i += 2) { const [x, y] = pr(r[i], r[i + 1]); s += (i ? 'L' : 'M') + x.toFixed(2) + ',' + y.toFixed(2); } return s; };
  let feito = false, T = d3.zoomIdentity, gMun;
  const zoom = d3.zoom().scaleExtent([.5, 420]).on('zoom', ev => { T = ev.transform; cena.attr('transform', T); if (gMun) gMun.style('display', T.k > 14 ? null : 'none'); pontos(); });
  svg.call(zoom).on('dblclick.zoom', null);
  const n = l => D.docs.filter(d => d.lugar === l.id).length + D.pessoas.reduce((s, p) => s + (p.eventos || []).filter(e => e.lugar === l.id).length, 0);
  const pts = D.lugares.map(l => ({ l, xy: pr(l.lon, l.lat), n: n(l) }));
  const chefe = id => ({ noale: 2, sp: 2, campinas: 1 })[id] || 0; // quem dá nome ao grupo de pontos vizinhos
  function pontos() {
    const gs = [];
    for (const p of [...pts].sort((a, b) => chefe(b.l.id) - chefe(a.l.id) || b.n - a.n)) {
      const [x, y] = T.apply(p.xy), g = gs.find(g => Math.hypot((g.x - x) / 1.35, g.y - y) < 54);
      if (g) { g.ps.push(p); g.n += p.n; } else gs.push({ x, y, ps: [p], n: p.n, id: p.l.id });
    }
    const g = topo.selectAll('g.ponto').data(gs, d => d.id).join(e => { const g = e.append('g').attr('class', 'ponto').attr('tabindex', 0).attr('role', 'button'); g.append('circle'); g.append('text').attr('class', 'n').attr('dy', 5); g.append('text').attr('class', 'nome'); return g; });
    g.attr('transform', d => `translate(${d.x},${d.y})`).attr('aria-label', d => d.ps.map(p => p.l.nome).join(', '));
    g.select('circle').attr('r', d => 13 + Math.min(11, Math.sqrt(d.n) * 2.1));
    g.select('.n').text(d => d.n);
    g.select('.nome').attr('dy', d => 31 + Math.min(11, Math.sqrt(d.n) * 2.1)).text(d => d.ps[0].l.nome + (d.ps.length > 1 ? ` e mais ${d.ps.length - 1}` : ''));
    const abre = (ev, d) => { ev.stopPropagation(); if (d.ps.length > 1 && T.k < 300) voa(d.ps.map(p => p.l)); else vai('l-' + d.ps[0].l.id); };
    g.on('click', abre).on('keydown', (ev, d) => { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); abre(ev, d); } });
  }
  function voa(ls, anima = true) {
    const r = svg.node().getBoundingClientRect(), xs = ls.map(l => pr(l.lon, l.lat)), x0 = d3.min(xs, d => d[0]), x1 = d3.max(xs, d => d[0]), y0 = d3.min(xs, d => d[1]), y1 = d3.max(xs, d => d[1]);
    const k = Math.min(260, Math.min((r.width - 160) / Math.max(x1 - x0, .8), (r.height - 330) / Math.max(y1 - y0, .8)));
    const t = d3.zoomIdentity.translate(r.width / 2 - (x0 + x1) / 2 * k, r.height / 2 - (y0 + y1) / 2 * k).scale(k);
    (anima && !calmo ? svg.transition().duration(1100) : svg).call(zoom.transform, t);
  }
  $('#voos').innerHTML = D.voos.map((v, i) => `<button class="botao leve" data-v="${i}">${esc(v.nome)}</button>`).join('');
  $('#voos').onclick = e => { const b = e.target.closest('[data-v]'); if (b) voa(D.voos[b.dataset.v].ids.map(i => L.get(i))); };
  $('#mmais').onclick = () => svg.transition().duration(calmo ? 0 : 200).call(zoom.scaleBy, 1.7);
  $('#mmenos').onclick = () => svg.transition().duration(calmo ? 0 : 200).call(zoom.scaleBy, .6);
  return {
    abre() {
      if (feito) return; feito = true;
      cena.append('path').attr('class', 'terra').attr('d', G.land.map(r => anel(r) + 'Z').join(''));
      cena.append('path').attr('class', 'div').attr('d', G.bord.map(anel).join('') + G.uf.map(r => anel(r) + 'Z').join('') + G.itp.flatMap(p => p[1]).map(r => anel(r) + 'Z').join(''));
      gMun = cena.append('g');
      const marc = new Set(D.municipios || []);
      gMun.append('path').attr('class', 'mun').attr('d', [...G.sp.flatMap(m => marc.has(m[0]) ? [] : m[1]), ...G.ve.flatMap(m => marc.has(m[0]) ? [] : m[2])].map(r => anel(r) + 'Z').join(''));
      gMun.append('path').attr('class', 'mun marcado').attr('d', [...G.sp.flatMap(m => m[0] && marc.has(m[0]) ? m[1] : []), ...G.ve.flatMap(m => marc.has(m[0]) ? m[2] : [])].map(r => anel(r) + 'Z').join(''));
      const linha = d3.line().curve(d3.curveCatmullRom.alpha(.6));
      cena.append('path').attr('class', 'rota').attr('d', D.rotas.map(r => linha(r.map(q => pr(q[0], q[1])))).join(''));
      voa(D.voos[0].ids.map(i => L.get(i)), false);
    }, voa,
  };
})();

/* ---------- história ---------- */
{
  const notas = [];
  $('#capitulos').innerHTML = D.capitulos.map((c, i) => `<section id="cap-${i + 1}"><h2>${esc(c.titulo)}</h2><p class="quando">${esc(c.quando)}</p>${c.blocos.map(b => {
    if (typeof b === 'string') return `<p>${rico(b, notas)}</p>`;
    const d = C.get(b.doc); if (!d?.img) return '';
    return `<figure><button data-d="${d.id}" aria-label="Abrir ${esc(d.titulo)}"><img src="img/${b.recorte || d.img}" alt="${esc(b.alt || d.titulo)}" loading="lazy"></button><figcaption>${rico(b.legenda, notas)}</figcaption></figure>`;
  }).join('')}</section>`).join('');
  $('#notas').innerHTML = notas.map(id => { const d = C.get(id); return `<li><a class="link" href="#d-${id}" data-d="${id}">${esc(d.titulo)}</a>, ${esc(d.arquivo)}. ${esc(d.ref || '')}</li>`; }).join('');
  $('#pendencias').innerHTML = D.pendencias.map(p => `<li><b>${esc(p.titulo)}</b>${rico(p.texto, [])}</li>`).join('');
  $('#trilho').innerHTML = D.capitulos.map((c, i) => `<a href="#historia" data-cap="${i + 1}" aria-label="${esc(c.titulo)}" title="${esc(c.titulo)}"></a>`).join('');
  $('#trilho').onclick = e => { const a = e.target.closest('[data-cap]'); if (a) { e.preventDefault(); $('#cap-' + a.dataset.cap).scrollIntoView({ behavior: calmo ? 'auto' : 'smooth' }); } };
  const vigia = new IntersectionObserver(es => es.forEach(x => { if (x.isIntersecting) $$('#trilho a').forEach(a => a.setAttribute('aria-current', '#' + x.target.id === '#cap-' + a.dataset.cap)); }), { root: $('#historia'), rootMargin: '-30% 0px -60%' });
  $$('#capitulos section').forEach(s => vigia.observe(s));
}

/* ---------- visor ---------- */
const visor = $('#visor'), tela = $('#visor .tela'), foto = $('#visor .tela img'), realce = $('#visor .realce');
let listaVisor = null, doc = null, nat = [1, 1], foco = null;
const zv = d3.zoom().scaleExtent([.02, 12]).on('zoom', ev => { const t = ev.transform; foto.style.transform = `translate(${t.x}px,${t.y}px) scale(${t.k})`; poeRealce(t); });
d3.select(tela).call(zv).on('dblclick.zoom', null);
function poeRealce(t) { if (!foco) { realce.hidden = true; return; } const [x, y, w, h] = foco; realce.hidden = false; realce.style.transform = `translate(${t.x + x * nat[0] * t.k}px,${t.y + y * nat[1] * t.k}px)`; realce.style.width = w * nat[0] * t.k + 'px'; realce.style.height = h * nat[1] * t.k + 'px'; }
function enquadraFoto(cx, anima = true) {
  const r = tela.getBoundingClientRect(), [x, y, w, h] = cx || [0, 0, 1, 1], m = cx ? .84 : 1, topo = cx ? 0 : 64, base = cx ? 0 : 74;
  const k = Math.min(r.width * m / (w * nat[0]), (r.height - topo - base) * m / (h * nat[1])) * (cx ? 1 : .97);
  const t = d3.zoomIdentity.translate(r.width / 2 - (x + w / 2) * nat[0] * k, (r.height + topo - base) / 2 - (y + h / 2) * nat[1] * k).scale(k);
  (anima && !calmo ? d3.select(tela).transition().duration(650) : d3.select(tela)).call(zv.transform, t);
}
function abreDoc(id) {
  const d = C.get(id); doc = d; foco = null;
  const lst = (listaVisor || D.docs.map(x => x.id)).filter(x => C.has(x)), i = lst.indexOf(id);
  $('#visor .conta').textContent = i >= 0 ? `${i + 1} de ${lst.length}` : '';
  const viz = p => lst[(i + p + lst.length) % lst.length];
  $('#ant').onclick = () => { history.replaceState(null, '', '#d-' + viz(-1)); abreDoc(viz(-1)); };
  $('#prox').onclick = () => { history.replaceState(null, '', '#d-' + viz(1)); abreDoc(viz(1)); };
  const ls = Object.keys(d.texto || {});
  $('#ficha').innerHTML = `
    <p class="sub">${esc([d.tipo, d.data].filter(Boolean).join(', '))}</p><h2>${esc(d.titulo)}</h2>
    <p>${rico(d.resumo || '', [])}</p>${selo(d.nivel)}
    ${(d.focos || []).length ? `<div class="focos">${d.focos.map((f, i) => `<button data-f="${i}" aria-pressed="false">${esc(f.nome)}</button>`).join('')}</div>` : ''}
    ${ls.length ? `<h3>Texto lido</h3>${ls.length > 1 ? `<div class="linguas">${ls.map((l, i) => `<button data-l0="${i}" aria-pressed="${i === 0}">${esc(l)}</button>`).join('')}</div>` : ''}<div class="lido">${esc(d.texto[ls[0]])}</div>` : ''}
    ${(d.gente || []).length ? `<h3>Pessoas</h3><div class="gente">${d.gente.map(chip).join('')}</div>` : ''}
    <h3>Fonte</h3><p>${esc(d.arquivo)}${d.ref ? '. ' + esc(d.ref) : ''}</p>${d.url ? `<p style="margin-top:8px"><a class="link" href="${esc(d.url)}" target="_blank" rel="noopener">Abrir no arquivo de origem</a></p>` : ''}
    ${d.licenca ? `<p class="sub" style="margin-top:10px">${esc(d.licenca)}</p>` : ''}`;
  $('#ficha').scrollTop = 0;
  $$('[data-l0]', visor).forEach(b => b.onclick = () => { $('.lido', visor).textContent = d.texto[ls[b.dataset.l0]]; $$('[data-l0]', visor).forEach(x => x.setAttribute('aria-pressed', x === b)); });
  const mira = i => { foco = d.focos[i].cx; $$('[data-f]', visor).forEach((x, j) => x.setAttribute('aria-pressed', j === +i)); enquadraFoto(foco); };
  $$('[data-f]', visor).forEach(b => b.onclick = () => mira(b.dataset.f));
  if (!visor.open) visor.showModal();
  realce.hidden = true;
  if (d.img) {
    foto.hidden = false; foto.alt = d.titulo; foto.style.opacity = 0;
    foto.onload = () => { if (doc !== d) return; nat = [foto.naturalWidth, foto.naturalHeight]; foto.style.opacity = 1; enquadraFoto(null, false); if (d.focos?.length) setTimeout(() => { if (doc === d && !foco && visor.open) mira(0); }, 700); };
    foto.src = 'img/' + d.img;
  } else foto.hidden = true;
  $('#sem-foto').hidden = !!d.img; ['#vmenos', '#vtudo', '#vmais'].forEach(x => $(x).hidden = !d.img); $('#sem-foto').textContent = 'Sem imagem neste acervo. O link para a fonte está na ficha.';
}
$('#fecha-visor').onclick = () => visor.close();
$('#vmais').onclick = () => d3.select(tela).transition().duration(calmo ? 0 : 180).call(zv.scaleBy, 1.5);
$('#vmenos').onclick = () => d3.select(tela).transition().duration(calmo ? 0 : 180).call(zv.scaleBy, .67);
$('#vtudo').onclick = () => { foco = null; $$('[data-f]', visor).forEach(x => x.setAttribute('aria-pressed', false)); enquadraFoto(null); };
visor.addEventListener('close', () => { if (location.hash.startsWith('#d-')) history.replaceState(null, '', '#' + vista); });
visor.addEventListener('click', e => { if (e.target.closest('[data-p],[data-l]')) visor.close(); }, true);
visor.addEventListener('keydown', e => { if (e.key === 'ArrowLeft') $('#ant').click(); if (e.key === 'ArrowRight') $('#prox').click(); });

/* ---------- busca ---------- */
{
  const dlg = $('#busca'), campo = $('#termo'), lista = $('#busca ul');
  const nomeDe = (lista, id) => lista.find(x => x.id === id)?.nome || '', liso = t => String(t || '').replace(/\{\w:[^|}]*\|([^}]*)\}/g, '$1');
  // t: título; c: o essencial; k: tudo o que está ligado ao item (gente, lugares, datas, texto lido)
  const item = (h, t, s, curto, longo) => ({ h, t, s, tt: chao(t), c: chao([t, s, ...curto].join(' ')), k: chao([t, s, ...curto, ...longo].map(liso).join(' ')) });
  const itens = [
    ...D.lugares.map(l => item('l-' + l.id, l.nome, l.regiao, [], [l.texto])),
    ...D.pessoas.map(p => item('p-' + p.id, p.nome, datas(p) || p.rel || '', [p.rel, datas(p), D.ramos.find(r => r.id === p.ramo)?.nome], p.eventos.flatMap(e => [e.txt, e.oque, nomeDe(D.lugares, e.lugar)]))),
    ...D.docs.map(d => item('d-' + d.id, d.titulo, d.data, [d.arquivo, d.resumo, nomeDe(D.lugares, d.lugar)], [...d.gente.map(id => nomeDe(D.pessoas, id)), ...Object.values(d.texto || {})])),
  ];
  const peso = (i, q) => q.every(w => i.tt.includes(w)) ? 0 : q.every(w => i.c.includes(w)) ? 1 : 2;
  let sel = 0, res = [];
  const pinta = () => { const q = chao(campo.value).split(/\s+/).filter(Boolean); res = itens.filter(i => q.every(w => i.k.includes(w))).sort((a, b) => peso(a, q) - peso(b, q)).slice(0, 40); sel = 0; lista.innerHTML = res.length ? res.map((r, i) => `<li><button data-i="${i}" ${i ? '' : 'data-sel'}>${esc(r.t)}<span>${esc(r.s)}</span></button></li>`).join('') : '<li style="padding:14px">Nada encontrado. Tente só o primeiro nome, uma cidade ou um ano.</li>'; };
  const abre = () => { campo.value = ''; pinta(); dlg.showModal(); campo.focus(); };
  const usa = i => { if (!res[i]) return; dlg.close(); if (visor.open) visor.close(); listaVisor = null; vai(res[i].h); };
  $('#abre-busca').onclick = abre; campo.oninput = pinta;
  lista.onclick = e => { const b = e.target.closest('[data-i]'); if (b) usa(+b.dataset.i); };
  campo.onkeydown = e => {
    if (e.key === 'Enter') { e.preventDefault(); usa(sel); }
    if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); sel = Math.max(0, Math.min(res.length - 1, sel + (e.key === 'ArrowDown' ? 1 : -1))); $$('button', lista).forEach((b, i) => { b.toggleAttribute('data-sel', i === sel); if (i === sel) b.scrollIntoView({ block: 'nearest' }); }); }
  };
  dlg.onclick = e => { if (e.target === dlg) dlg.close(); };
  addEventListener('keydown', e => {
    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); abre(); }
    if (e.key === 'Escape' && !painel.hidden && !visor.open && !dlg.open) { fechaPainel(); history.replaceState(null, '', '#' + vista); }
  });
}

/* textos fixos */
$('#aviso-texto').innerHTML = D.textos.aviso;
$('#acervo-texto').textContent = D.textos.acervo;
$('#hist-titulo').textContent = D.textos.histTitulo;
$('#hist-abre').textContent = D.textos.histAbre;
$('#legenda').innerHTML = [3, 2, 1, 0].filter(n => D.pessoas.some(p => p.nivel === n || p.eloPais === n)).map(n => `<span><svg width="14" height="14" viewBox="0 0 14 14" aria-hidden="true">${NIVEL[n][1]}</svg>${NIVEL[n][0]}</span>`).join('') + '<span>n. = nascimento; m. = morte; c. = por volta de</span>';
$('#fecha-aviso').onclick = () => { $('#aviso').hidden = true; arvore.redesenha(); };
$('#ver-leque')?.addEventListener('click', () => { if (innerWidth < 860) $('#aviso').hidden = true; arvore.leque(D.voce); });
let larg = innerWidth; addEventListener('resize', () => { if (Math.abs(innerWidth - larg) > 40) { larg = innerWidth; arvore.redesenha(); } });
rota();
}
