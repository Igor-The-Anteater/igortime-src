// Regole delle leghe online di Igor Soccer Stars. Nessun accesso alla rete: tutto entra come argomento, così si può provare da solo.
export const H = 3600e3, DAY = 24 * H;
const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
const err = (it, en) => { const e = new Error(it); e.user = [it, en]; throw e };
const NOMI = 'Leo,Mia,Tito,Nina,Ugo,Zoe,Milo,Ada,Gino,Lia,Rino,Eva,Pippo,Iris,Dino,Olga,Bruno,Luce,Elio,Rosa,Nico,Alma,Teo,Gaia,Vito,Dora,Ezio,Lola,Aldo,Noa,Beppe,Cleo,Otto,Ines,Lino,Vera,Ciro,Maya,Oscar,Penny'.split(',');
const COGN = 'Miso,Tofu,Ravanello,Zenzero,Basilico,Fungo,Lucciola,Fiocco,Cavolo,Mirtillo,Pistacchio,Nocciola,Carota,Origano,Sesamo,Lenticchia,Brina,Ghiacciolo,Conchiglia,Porcino,Mandorla,Prugna,Ceci,Finocchio,Paprica,Cannella,Rapanello,Zucca,Farro,Timo,Cometa,Marea,Salvia,Pinolo,Melone,Sedano,Lampone,Alga,Crostino,Muschio'.split(',');
const CITTA = 'Tofuvilla,Formicola,Bassona,Luccanto,Fungopoli,Gelaria,Kalimba,Abissona,Mollezia,Brodino,Cremona Sud,Pistacchia,Sorbeto,Vortice,Zuffolandia,Grillara,Piovasca,Nebbiola,Scogliera,Trampolia,Saldana,Ruzzola,Trottola,Pignata'.split(',');
const PREF = ['AC ', 'Real ', 'Atletico ', 'Sporting ', 'Dinamo ', 'Union ', 'Virtus ', 'Racing ', 'Stella ', 'Rapid '];
const NAZ = ['tof', 'for', 'aby', 'kal', 'bas', 'fun', 'luc', 'gel'];
// stessa qualità per tutte le squadre: 16 posti, 16 valori fissi
const ROSA = [['POR', .98], ['POR', .82], ['DIF', 1], ['DIF', .95], ['DIF', .91], ['DIF', .87], ['DIF', .8], ['CEN', 1.01], ['CEN', .92], ['CEN', .82], ['ALA', .98], ['ALA', .92], ['ALA', .8], ['ATT', 1.02], ['ATT', .93], ['ATT', .8]];
export const ovr = p => p.pos === 'POR' ? p.gks : p.spd * .35 + p.sht * .4 + p.ctl * .25;
export const pval = p => Math.round(30 + 900 * Math.pow(Math.max(0, ovr(p) - .68), 1.6));
const pick = (R, a) => a[Math.floor(R() * a.length)], r3 = v => Math.round(v * 1e3) / 1e3;
function player(L, pos, q, R) {
  // le tre doti si spostano fra loro, la media resta q
  const a = (R() - .5) * .22, b = (R() - .5) * .18; let name;
  for (let i = 0; i < 60; i++) { name = pick(R, NOMI) + ' ' + pick(R, COGN); if (!L.names[name]) break } L.names[name] = 1;
  const p = { id: 'p' + (++L.pid), name, pos, form: .55, sta: r3(.9 + R() * .2) };
  if (pos === 'POR') Object.assign(p, { spd: r3(.8 + a), sht: r3(.6 + b), ctl: r3(.8 - a), gks: r3(q) });
  else { const s = pos === 'ATT' ? .07 : pos === 'DIF' ? -.08 : 0, v = pos === 'ALA' ? .07 : 0, spd = q + a + v, sht = q + b + s; Object.assign(p, { spd: r3(clamp(spd, .6, 1.35)), sht: r3(clamp(sht, .5, 1.4)), gks: r3(.35 + R() * .15) }); p.ctl = r3(clamp((q - p.spd * .35 - p.sht * .4) / .25, .6, 1.3)) }
  p.v = pval(p); return p
}
function team(L, i, R, used) {
  let c; do c = pick(R, CITTA); while (used.has(c)); used.add(c); const hue = Math.round((i * 137.5 + 20) % 360);
  return { id: 't' + i, name: pick(R, PREF) + c, short: c.slice(0, 10), nat: NAZ[i % 8], hue: hue - 75, col: `hsl(${hue},80%,58%)`, uid: null, un: '', bot: true, miss: 0, money: 300, squad: ROSA.map(([p, q]) => player(L, p, q, R)), lineup: null, keep: [], min: {}, seen: 0 }
}
export const clean = (s, n) => String(s == null ? '' : s).normalize('NFC').replace(/[^\p{L}\p{N} .'’-]/gu, '').replace(/\s+/g, ' ').trim().slice(0, n);
// squadra del mondo nuovo: identità (nome, stemma, colori, giocatori) mandata dal gioco e ripulita qui; la qualità resta uguale per tutti
function dress(L, t, w) {
  if (!Array.isArray(w) || !/^w\d{1,2}$/.test(w[2]) || !/^#[0-9a-f]{6}$/i.test(w[3]) || !(Math.abs(w[4]) < 999) || !Array.isArray(w[5])) return false;
  const name = clean(w[0], 28), short = clean(w[1], 16), N = w[5].slice(0, 16).map(x => clean(x, 26)); if (!name || !short || N.length < 16 || N.some(x => !x) || L.teams.some(x => x !== t && x.name === name)) return false;
  Object.assign(t, { name, short, nat: w[2], col: w[3], hue: w[4] - 75 }); t.squad.forEach((p, i) => { p.name = N[i]; L.names[N[i]] = 1 }); return true
}
const SIZES = { lg: [4, 6, 8, 10, 12, 16], cup: [4, 8, 16] }, RIT = [1, 2, 3, 7];
export function create(o, now, R) {
  const kind = o.kind === 'cup' ? 'cup' : 'lg', L = { v: 1, code: o.code, name: clean(o.name, 24) || (kind === 'cup' ? 'Coppa' : 'Lega') + ' ' + o.code, kind, fmt: ['5', '11', 'in'].includes(o.fmt) ? o.fmt : '5', mins: [2, 4, 6].includes(+o.mins) ? +o.mins : 4, days: RIT.includes(+o.days) ? +o.days : 1, legs: kind === 'lg' && +o.legs === 2 ? 2 : 1, market: o.market !== false, size: SIZES[kind].includes(+o.size) ? +o.size : 8, owner: null, state: 'open', season: 1, round: 0, deadline: 0, teams: [], rounds: [], news: [], offers: [], free: [], pid: 0, oid: 0, names: {}, made: now, past: [] };
  const used = new Set(); for (let i = 0; i < L.size; i++) L.teams.push(team(L, i, R, used));
  if (Array.isArray(o.tms) && o.tms.length === L.size) { L.w = 1; L.teams.forEach((t, i) => dress(L, t, o.tms[i])) }
  for (let i = 0; i < 14; i++) L.free.push(player(L, ['POR', 'DIF', 'DIF', 'CEN', 'ALA', 'ATT', 'ATT'][i % 7], .84 + R() * .2, R)); return L
}
const T = (L, id) => L.teams.find(t => t.id === id), mineT = (L, uid) => L.teams.find(t => t.uid === uid);
const news = (L, now, it, en) => { L.news.unshift({ t: now, it, en }); L.news.length = Math.min(L.news.length, 40) };
export function join(L, uid, un, tname, now, tm) {
  let t = mineT(L, uid); if (t) { back(L, t, now); return t } t = L.teams.find(x => !x.uid); if (!t) err('La lega è al completo', 'The league is full'); if (L.state === 'done') err('Questa lega è finita', 'This league is over');
  t.uid = uid; t.un = clean(un, 14) || 'Mister'; if (L.w && L.state === 'open' && tm) dress(L, t, tm);
  const n = L.w ? '' : clean(tname, 18); if (n && !L.teams.some(x => x !== t && x.name.toLowerCase() === n.toLowerCase())) { t.name = n; t.short = n.slice(0, 10) } t.bot = false; t.miss = 0; t.seen = now; if (!L.owner) L.owner = uid; news(L, now, `${t.un} guida ${t.name}`, `${t.un} is in charge of ${t.name}`); return t
}
function back(L, t, now) { t.seen = now; if (t.bot) { t.bot = false; t.miss = 0; news(L, now, `${t.un} è tornato a guidare ${t.name}`, `${t.un} is back in charge of ${t.name}`) } }
export function leave(L, uid, now) { const t = mineT(L, uid); if (!t) return; news(L, now, `${t.un} ha lasciato ${t.name}`, `${t.un} left ${t.name}`); t.uid = null; t.un = ''; t.bot = true; L.offers = L.offers.filter(o => o.from !== t.id && o.to !== t.id); if (L.owner === uid) { const n = L.teams.find(x => x.uid); L.owner = n ? n.uid : null } }
/* ---------- calendario ---------- */
function rr(ids, legs) { const a = ids.slice(), n = a.length, out = []; for (let r = 0; r < n - 1; r++) { const m = []; for (let i = 0; i < n / 2; i++)m.push(r % 2 ? [a[n - 1 - i], a[i]] : [a[i], a[n - 1 - i]]); out.push(m); a.splice(1, 0, a.pop()) } return legs === 2 ? out.concat(out.map(m => m.map(([h, w]) => [w, h]))) : out }
const mk = ([h, a]) => ({ h, a, s: null, how: null, w: null, st: null, rep: {}, room: null });
const shuf = (a, R) => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(R() * (i + 1));[a[i], a[j]] = [a[j], a[i]] } return a };
export function start(L, uid, now, R) {
  if (L.owner !== uid) err('Può iniziare solo chi ha creato la lega', 'Only the league creator can start'); if (L.state === 'run') err('È già iniziata', 'Already started');
  if (L.state === 'done') { L.past.push({ s: L.season, w: L.winner }); L.season++ } L.winner = null; L.round = 0;
  let ids = shuf(L.teams.map(t => t.id), R); if (L.kind === 'cup') { const hum = ids.filter(i => T(L, i).uid), bot = ids.filter(i => !T(L, i).uid), o = []; /* gli amici si incontrano il più tardi possibile solo se ci sono posti */ while (hum.length || bot.length) { if (hum.length) o.push(hum.shift()); if (bot.length) o.push(bot.pop()) } ids = o }
  L.rounds = L.kind === 'lg' ? rr(ids, L.legs).map(r => r.map(mk)) : [Array.from({ length: ids.length / 2 }, (_, i) => mk([ids[2 * i], ids[2 * i + 1]]))];
  L.state = 'run'; L.deadline = now + L.days * DAY; news(L, now, `Si comincia! Giornata ogni ${L.days === 1 ? 'giorno' : L.days + ' giorni'}`, `Here we go! One round every ${L.days === 1 ? 'day' : L.days + ' days'}`)
}
export const copyFrom = L => L.deadline - Math.min(12 * H, L.days * DAY * .35);
/* ---------- simulazione: la stessa della Carriera ---------- */
export function strength(t) { const ps = lineup(t), gk = ps[0], out = ps.slice(1); return (ovr(gk) * .8 + out.reduce((s, p) => s + ovr(p), 0) + Math.max(0, 10 - out.length) * .55) / 10.8 }
export function lineup(t) {
  const by = id => t.squad.find(p => p.id === id), L = (t.lineup || []).map(by).filter(Boolean); if (L.length === 11 && L[0].pos === 'POR') return L;
  const S = t.squad.slice().sort((a, b) => ovr(b) - ovr(a)), gk = S.filter(p => p.pos === 'POR')[0] || S[0], out = [gk]; for (const [pos, n] of [['DIF', 4], ['CEN', 2], ['ALA', 2], ['ATT', 2]]) out.push(...S.filter(p => p.pos === pos && p !== gk).slice(0, n)); for (const p of S) if (out.length < 11 && !out.includes(p) && p.pos !== 'POR') out.push(p); return out.slice(0, 11)
}
const pois = (l, R) => { const e = Math.exp(-l); let k = 0, p = 1; do { k++; p *= R() } while (p > e); return k - 1 };
export function sim(A, B, R) { const a = strength(A) * 1.03, b = strength(B); return [pois(clamp(1.5 * Math.pow(a / b, 2.2), .2, 4.5), R), pois(clamp(1.5 * Math.pow(b / a, 2.2), .2, 4.5), R)] }
function setRes(L, m, s, how, now, R) {
  m.s = s; m.how = how; m.room = null; const A = T(L, m.h), B = T(L, m.a); if (L.kind === 'cup') { if (s[0] !== s[1]) m.w = s[0] > s[1] ? m.h : m.a; else { const a = strength(A), b = strength(B); m.w = R() < a / (a + b) ? m.h : m.a; m.pens = 1 } }
  A.money += s[0] > s[1] ? 40 : s[0] === s[1] ? 15 : 5; B.money += s[1] > s[0] ? 40 : s[0] === s[1] ? 15 : 5
}
function absent(L, t, now) { t.miss++; if (t.miss >= 3) { t.bot = true; news(L, now, `${t.un} manca da 3 giornate: ${t.name} la guida il computer, finché non torna`, `${t.un} missed 3 rounds: the computer runs ${t.name} until they return`) } }
const cur = L => L.rounds[L.round] || [];
export const myMatch = (L, t) => t && L.state === 'run' ? cur(L).find(m => m.h === t.id || m.a === t.id) : null;
export function table(L) { const X = {}; for (const t of L.teams) X[t.id] = { id: t.id, p: 0, w: 0, d: 0, l: 0, gf: 0, ga: 0, pts: 0 }; if (L.kind === 'lg') for (const r of L.rounds) for (const m of r) { if (!m.s) continue; for (const [i, id] of [[0, m.h], [1, m.a]]) { const x = X[id], f = m.s[i], g = m.s[1 - i]; x.p++; x.gf += f; x.ga += g; if (f > g) { x.w++; x.pts += 3 } else if (f < g) x.l++; else { x.d++; x.pts++ } } } return Object.values(X).sort((a, b) => b.pts - a.pts || (b.gf - b.ga) - (a.gf - a.ga) || b.gf - a.gf || (a.id < b.id ? -1 : 1)) }
/* ---------- partite ---------- */
export function presence(L, uid, now) { const t = mineT(L, uid); if (t) back(L, t, now); return t }
const online = (t, now) => !!t && !!t.uid && now - t.seen < 25000;
/* chi gioca in casa apre la stanza, l'altro entra */
export function room(L, uid, code, now) { const t = mineT(L, uid), m = myMatch(L, t); if (!m || m.s) err('Partita già giocata', 'Match already played'); if (m.h !== t.id) err('La stanza la apre chi gioca in casa', 'The home side opens the room'); m.room = code ? { c: String(code).replace(/[^A-Z0-9]/g, '').slice(0, 12), t: now } : null }
/* si comincia: da qui chi abbandona perde */
export function begin(L, uid, how, now) {
  const t = mineT(L, uid), m = myMatch(L, t); if (!m || m.s) err('Partita già giocata', 'Match already played'); const o = T(L, m.h === t.id ? m.a : m.h);
  if (how === 'live') { if (!online(o, now)) err('L’avversario non è collegato', 'Your opponent is not online'); if (!m.st || m.st.how !== 'live') m.st = { how: 'live', t: now, by: t.id }; return m }
  if (m.st) err('Questa partita è già cominciata', 'This match has already started'); if (o.uid && !o.bot && now < copyFrom(L)) err('Contro la copia si gioca solo nelle ultime ore della giornata', 'You can face the copy only in the last hours of the round');
  if (online(o, now) && !o.bot) err('L’avversario è collegato: giocate in diretta', 'Your opponent is online: play live'); m.st = { how: 'copy', t: now, by: t.id }; return m
}
const okS = s => Array.isArray(s) && s.length === 2 && s.every(x => Number.isInteger(x) && x >= 0 && x <= 40);
export function report(L, uid, s, now, R, round) {
  const t = mineT(L, uid); if (!t) err('Non sei in questa lega', 'You are not in this league'); const m = (L.rounds[round] || []).find(x => x.h === t.id || x.a === t.id); if (!m) err('Partita non trovata', 'Match not found'); if (m.s) return m; if (!okS(s)) err('Risultato non valido', 'Invalid score'); if (!m.st) err('La partita non è cominciata', 'The match has not started');
  if (now - m.st.t < L.mins * 60e3 * .5) err('Risultato arrivato troppo presto', 'Score sent too early'); t.miss = 0;
  if (m.st.how === 'copy') { if (m.st.by !== t.id) err('Partita non trovata', 'Match not found'); setRes(L, m, s, 'copy', now, R); const z = T(L, m.h === t.id ? m.a : m.h); if (z.uid && !z.bot) absent(L, z, now) }
  else { m.rep[t.id] = s; m.rt = m.rt || now; const o = m.h === t.id ? m.a : m.h, z = m.rep[o]; if (z) { if (z[0] === s[0] && z[1] === s[1]) setRes(L, m, s, 'live', now, R); else { setRes(L, m, sim(T(L, m.h), T(L, m.a), R), 'sim', now, R); news(L, now, 'Due risultati diversi per la stessa partita: ha deciso il motore', 'Two different scores for the same match: the engine decided') } } }
  advance(L, now, R); return m
}
const LIVE_MAX = L => (L.mins * 4 + 15) * 60e3;
/* cose che scadono: partite lasciate a metà, offerte, giornata */
export function tick(L, now, R) {
  if (L.state === 'run') for (const m of cur(L)) { if (m.s || !m.st) continue; const reps = Object.values(m.rep); if (m.rt && now - m.rt > 90e3 && reps.length === 1) { setRes(L, m, reps[0], 'live', now, R); continue }
    if (now - m.st.t > LIVE_MAX(L)) { if (m.st.how === 'copy') setRes(L, m, m.st.by === m.h ? [0, 3] : [3, 0], 'ff', now, R); else m.st = null } }
  for (const o of L.offers.slice()) if (now >= o.exp) autoOffer(L, o, now);
  advance(L, now, R)
}
function advance(L, now, R) {
  for (let g = 0; g < 80 && L.state === 'run'; g++) {
    const C = cur(L), late = now >= L.deadline; for (const m of C) { if (m.s) continue; const A = T(L, m.h), B = T(L, m.a), hum = t => t.uid && !t.bot; if (late && !(m.st && now - m.st.t <= LIVE_MAX(L))) { for (const t of [A, B]) if (hum(t)) absent(L, t, now); setRes(L, m, sim(A, B, R), 'sim', now, R) } else if (!hum(A) && !hum(B)) setRes(L, m, sim(A, B, R), 'sim', now, R) }
    if (C.some(m => !m.s)) return;
    if (L.kind === 'cup') { const w = C.map(m => m.w); if (w.length === 1) { finish(L, w[0], now); return } L.rounds.push(Array.from({ length: w.length / 2 }, (_, i) => mk([w[2 * i], w[2 * i + 1]]))) }
    L.round++; if (L.round >= L.rounds.length) { finish(L, table(L)[0].id, now); return }
    L.deadline = Math.max(late ? L.deadline : now, now - L.days * DAY + 60e3) + L.days * DAY; if (!L.teams.some(t => t.uid)) { L.state = 'done'; L.winner = null; return }
  }
}
function finish(L, id, now) { L.state = 'done'; L.winner = id; const t = T(L, id); t.money += 200; if (L.kind === 'lg') table(L).forEach((x, i) => { T(L, x.id).money += Math.max(0, 100 - i * 12) }); news(L, now, `${t.name} vince ${L.name}!`, `${t.name} win ${L.name}!`) }
export const nextAlarm = (L, now) => { const c = []; if (L.state === 'run') { c.push(L.deadline); for (const m of cur(L)) if (!m.s && m.st) c.push(m.st.t + LIVE_MAX(L) + 1000, ...(m.rt ? [m.rt + 91e3] : [])) } for (const o of L.offers) c.push(o.exp); const f = c.filter(x => x > now); return f.length ? Math.min(...f) : c.length ? now + 60e3 : null };
/* ---------- squadra e mercato ---------- */
export function setTeam(L, uid, o) { const t = mineT(L, uid); if (!t) err('Non sei in questa lega', 'You are not in this league'); const has = id => t.squad.some(p => p.id === id); if (Array.isArray(o.lineup)) { const l = [...new Set(o.lineup)].filter(has); if (l.length !== 11 || t.squad.find(p => p.id === l[0]).pos !== 'POR') err('Servono 11 giocatori, il primo portiere', 'You need 11 players, keeper first'); t.lineup = l } if (o.auto) t.lineup = null; if (Array.isArray(o.keep)) t.keep = [...new Set(o.keep)].filter(has); if (o.min && typeof o.min === 'object') { t.min = {}; for (const k of Object.keys(o.min).slice(0, 40)) if (has(k) && +o.min[k] > 0) t.min[k] = Math.min(9999, Math.round(+o.min[k])) } }
const MAXS = 22, MINS = 13, pv = l => l.reduce((s, p) => s + p.v, 0), canM = L => { if (!L.market) err('In questa lega il mercato è chiuso', 'The market is closed in this league') };
function squadOk(l) { return l.length >= MINS && l.length <= MAXS && l.filter(p => p.pos === 'POR').length >= 1 }
const side = (t, ids) => (ids || []).map(id => t.squad.find(p => p.id === id));
/* niente regali: quello che si dà e quello che si prende devono avvicinarsi */
export const fair = (give, get) => { const a = Math.max(1, give), b = Math.max(1, get); return a / b >= .6 && a / b <= 1 / .6 };
function parts(L, o) { const A = T(L, o.from), B = T(L, o.to), g = side(A, o.give), w = side(B, o.want); if (g.some(p => !p) || w.some(p => !p)) return null; return { A, B, g, w, va: pv(g) + (o.pay > 0 ? o.pay : 0), vb: pv(w) + (o.pay < 0 ? -o.pay : 0) } }
function valid(L, o) { const P = parts(L, o); if (!P) return ['Un giocatore non è più lì', 'A player is no longer there']; const { A, B, g, w } = P; if (!w.length && !g.length) return ['L’offerta è vuota', 'The offer is empty']; if (A.money - o.pay < 0 || B.money + o.pay < 0) return ['Non ci sono abbastanza soldi', 'Not enough money']; if (!fair(P.va, P.vb)) return ['Scambio troppo sbilanciato: non si fanno regali', 'Too one-sided: no gifts allowed']; if (!squadOk(A.squad.filter(p => !g.includes(p)).concat(w)) || !squadOk(B.squad.filter(p => !w.includes(p)).concat(g))) return ['Ogni rosa deve avere da 13 a 22 giocatori e almeno un portiere', 'Each squad needs 13 to 22 players and at least one keeper']; return null }
export function offer(L, uid, o, now) {
  canM(L); const t = mineT(L, uid); if (!t) err('Non sei in questa lega', 'You are not in this league'); const to = T(L, o.to); if (!to || to === t) err('Scegli un’altra squadra', 'Pick another team'); if (L.offers.filter(x => x.from === t.id).length >= 6) err('Hai già 6 offerte aperte', 'You already have 6 open offers');
  const ids = a => Array.isArray(a) ? [...new Set(a.map(String))].slice(0, 4) : [], O = { id: 'o' + (++L.oid), from: t.id, to: to.id, give: ids(o.give), want: ids(o.want), pay: Math.round(clamp(+o.pay || 0, -9999, 9999)), t: now, exp: now + Math.min(DAY, L.days * DAY * .5) }, bad = valid(L, O); if (bad) err(...bad); L.offers.push(O); if (!to.uid || to.bot) return autoOffer(L, O, now); return 'sent'
}
function doOffer(L, o, now) { const { A, B, g, w } = parts(L, o); A.squad = A.squad.filter(p => !g.includes(p)).concat(w); B.squad = B.squad.filter(p => !w.includes(p)).concat(g); A.money -= o.pay; B.money += o.pay; for (const t of [A, B]) { t.lineup = null; const h = new Set(t.squad.map(p => p.id)); t.keep = t.keep.filter(i => h.has(i)); for (const k in t.min) if (!h.has(k)) delete t.min[k] } L.offers = L.offers.filter(x => x.id !== o.id && !valid(L, x)); const n = l => l.map(p => p.name).join(', '), m = o.pay ? ` ${Math.abs(o.pay)}` : ''; news(L, now, `Mercato: ${A.name} prende ${n(w) || 'soldi' + m}, ${B.name} riceve ${n(g)}${g.length && o.pay > 0 ? ' e' : ''}${o.pay > 0 ? m + ' monete' : ''}`, `Market: ${A.name} get ${n(w) || 'money' + m}, ${B.name} get ${n(g)}${g.length && o.pay > 0 ? ' and' : ''}${o.pay > 0 ? m + ' coins' : ''}`) }
/* se non risponde nessuno decide il computer, con le regole lasciate dal proprietario */
export function autoOffer(L, o, now) { const P = parts(L, o), B = P && P.B; let ok = !!P && !valid(L, o); if (ok) { const need = P.w.reduce((s, p) => s + (B.min[p.id] || Math.round(p.v * 1.15)), 0) + (o.pay < 0 ? -o.pay : 0); ok = !P.w.some(p => B.keep.includes(p.id)) && P.va >= need } if (ok) { doOffer(L, o, now); return 'yes' } L.offers = L.offers.filter(x => x.id !== o.id); if (P) (P.A.msg = P.A.msg || []).push([`${B.name} ha detto no alla tua offerta`, `${B.name} turned down your offer`]); return 'no' }
export function answer(L, uid, id, yes, now) { const t = mineT(L, uid), o = L.offers.find(x => x.id === id); if (!t || !o) err('L’offerta non c’è più', 'The offer is gone'); if (o.from === t.id) { L.offers = L.offers.filter(x => x !== o); return } if (o.to !== t.id) err('Non è un’offerta per te', 'Not your offer'); if (yes) { const bad = valid(L, o); if (bad) err(...bad); doOffer(L, o, now) } else { L.offers = L.offers.filter(x => x !== o); (T(L, o.from).msg = T(L, o.from).msg || []).push([`${t.name} ha detto no alla tua offerta`, `${t.name} turned down your offer`]) } }
export function buy(L, uid, pid, now) { canM(L); const t = mineT(L, uid), p = L.free.find(x => x.id === pid); if (!t || !p) err('Giocatore già preso', 'Player already taken'); if (t.money < p.v) err('Non ci sono abbastanza soldi', 'Not enough money'); if (t.squad.length >= MAXS) err('La rosa è piena (22)', 'Your squad is full (22)'); t.money -= p.v; t.squad.push(p); L.free = L.free.filter(x => x !== p); news(L, now, `${t.name} prende ${p.name}, svincolato`, `${t.name} sign free agent ${p.name}`) }
export function sell(L, uid, pid, now) { canM(L); const t = mineT(L, uid), p = t && t.squad.find(x => x.id === pid); if (!p) err('Giocatore non trovato', 'Player not found'); const r = t.squad.filter(x => x !== p); if (!squadOk(r)) err('Devono restare almeno 13 giocatori e un portiere', 'At least 13 players and a keeper must stay'); t.squad = r; t.lineup = null; t.money += Math.round(p.v / 2); L.free.unshift(p); L.free.length = Math.min(L.free.length, 30); L.offers = L.offers.filter(x => !valid(L, x)); news(L, now, `${t.name} lascia andare ${p.name}`, `${t.name} release ${p.name}`) }
/* ---------- quello che vede un giocatore: regole di mercato e offerte altrui restano segrete ---------- */
export function view(L, uid, now) {
  const t = mineT(L, uid), msg = t && t.msg || []; if (t) t.msg = []; const m = myMatch(L, t), o = m && T(L, m.h === t.id ? m.a : m.h);
  return { code: L.code, name: L.name, kind: L.kind, fmt: L.fmt, mins: L.mins, days: L.days, legs: L.legs, market: L.market, size: L.size, state: L.state, season: L.season, round: L.round, deadline: L.deadline, copyFrom: L.state === 'run' ? copyFrom(L) : 0, now, winner: L.winner || null, past: L.past, me: t ? t.id : null, owner: !!t && L.owner === uid, free: L.free, news: L.news, msg, seats: L.teams.filter(x => !x.uid).length,
    teams: L.teams.map(x => ({ id: x.id, name: x.name, short: x.short, nat: x.nat, hue: x.hue, col: x.col, un: x.un, bot: x.bot, on: online(x, now), squad: x.squad, xi: lineup(x).map(p => p.id), str: r3(strength(x)), ...(x === t ? { money: x.money, keep: x.keep, min: x.min, own: !!x.lineup } : {}) })),
    rounds: L.rounds.map(r => r.map(x => ({ h: x.h, a: x.a, s: x.s, how: x.how, w: x.w, pens: x.pens }))), table: L.kind === 'lg' ? table(L) : null, offers: t ? L.offers.filter(x => x.from === t.id || x.to === t.id) : [],
    match: m ? { h: m.h, a: m.a, s: m.s, st: m.st, room: m.room && now - m.room.t < 60000 ? m.room.c : null, opOn: online(o, now), opHum: !!o.uid && !o.bot, sent: !!m.rep[t.id] } : null }
}
