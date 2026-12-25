// Server delle leghe online di Igor Soccer Stars (Cloudflare Workers + Durable Objects).
// Un oggetto per ogni lega e uno per ogni giocatore. Non tocca Firebase né il resto di Igor Time.
import * as C from './core.js';
const HD = { 'access-control-allow-origin': '*', 'access-control-allow-methods': 'POST, OPTIONS', 'access-control-allow-headers': 'content-type', 'content-type': 'application/json', 'cache-control': 'no-store' };
const J = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: HD });
const R = () => crypto.getRandomValues(new Uint32Array(1))[0] / 4294967296;
const ABC = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789', code = n => [...crypto.getRandomValues(new Uint8Array(n))].map(x => ABC[x % 32]).join('');
const sha = async s => [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode('igs:' + s)))].slice(0, 12).map(x => x.toString(16).padStart(2, '0')).join('');
export default {
  async fetch(q, env) {
    if (q.method === 'OPTIONS') return new Response(null, { headers: HD }); if (q.method !== 'POST') return J({ ok: true, game: 'Igor Soccer Stars' });
    if (+q.headers.get('content-length') > 20000) return J({ err: ['Richiesta troppo grande', 'Request too large'] }, 413);
    let b; try { const s = await q.text(); if (s.length > 20000) throw 0; b = JSON.parse(s) } catch (_) { return J({ err: ['Richiesta non valida', 'Bad request'] }, 400) }
    const key = String(b && b.key || '').toUpperCase().replace(/[^A-Z0-9]/g, ''); if (key.length < 12 || key.length > 40) return J({ err: ['Codice segreto non valido', 'Invalid secret code'] }, 401);
    const uid = await sha(key), U = env.LEGA.get(env.LEGA.idFromName('u:' + uid)), D = c => env.LEGA.get(env.LEGA.idFromName('l:' + c));
    try {
      if (b.op === 'list') return J(await U.list()); if (b.op === 'create') { const n = await U.list(); if (n.leagues.length >= 12) return J({ err: ['Sei già in 12 leghe: lasciane una', 'You are already in 12 leagues: leave one'] }); const c = code(6), v = await D(c).make({ ...b.o, code: c }, uid, b.un, b.tn, b.tm); if (!v.err) await U.add({ c, n: v.name, k: v.kind }); return J(v) }
      const c = String(b.code || '').toUpperCase().replace(/[^A-Z0-9]/g, ''); if (c.length !== 6) return J({ err: ['Il codice della lega ha 6 lettere o numeri', 'The league code has 6 characters'] });
      const v = await D(c).act(b.op, uid, b); if (!v.err) { if (b.op === 'join') await U.add({ c, n: v.name, k: v.kind }); if (b.op === 'leave') await U.del(c) } return J(v)
    } catch (e) { console.error(e); return J({ err: ['Il server non risponde, riprova', 'The server is not answering, try again'] }, 500) }
  }
};
import { DurableObject } from 'cloudflare:workers';
export class Lega extends DurableObject {
  async list() { return { leagues: await this.ctx.storage.get('L') || [] } }
  async add(x) { const L = (await this.ctx.storage.get('L') || []).filter(y => y.c !== x.c); L.unshift(x); await this.ctx.storage.put('L', L.slice(0, 12)) }
  async del(c) { await this.ctx.storage.put('L', (await this.ctx.storage.get('L') || []).filter(y => y.c !== c)) }
  /* la lega è divisa in pezzi: ogni valore salvato resta piccolo */
  async load() { if (this.L) return this.L; const n = await this.ctx.storage.get('n'); if (!n) return null; const m = await this.ctx.storage.get(Array.from({ length: n }, (_, i) => 'j' + i)); return this.L = JSON.parse(Array.from({ length: n }, (_, i) => m.get('j' + i)).join('')) }
  async save(now) { const s = JSON.stringify(this.L), n = Math.ceil(s.length / 30000), o = { n }; for (let i = 0; i < n; i++)o['j' + i] = s.slice(i * 30000, (i + 1) * 30000); await this.ctx.storage.put(o); const a = C.nextAlarm(this.L, now); if (a) await this.ctx.storage.setAlarm(a); else await this.ctx.storage.deleteAlarm() }
  async make(o, uid, un, tn, tm) { const now = Date.now(); if (await this.load()) return { err: ['Riprova', 'Try again'] }; this.L = C.create(o, now, R); C.join(this.L, uid, un, tn, now, tm); await this.save(now); return C.view(this.L, uid, now) }
  async alarm() { const L = await this.load(); if (!L) return; const now = Date.now(); C.tick(L, now, R); await this.save(now) }
  async act(op, uid, b) {
    const L = await this.load(), now = Date.now(); if (!L) return { err: ['Nessuna lega con questo codice', 'No league with this code'] }; let res; const seen0 = (L.teams.find(t => t.uid === uid) || {}).seen || 0;
    try {
      C.tick(L, now, R); C.presence(L, uid, now);
      if (op === 'join') C.join(L, uid, b.un, b.tn, now, b.tm); else if (op === 'leave') C.leave(L, uid, now); else if (op === 'start') C.start(L, uid, now, R); else if (op === 'room') C.room(L, uid, b.room, now); else if (op === 'begin') C.begin(L, uid, b.how, now); else if (op === 'report') C.report(L, uid, b.s, now, R, b.round | 0); else if (op === 'team') C.setTeam(L, uid, b); else if (op === 'offer') res = C.offer(L, uid, b, now); else if (op === 'answer') C.answer(L, uid, b.id, !!b.yes, now); else if (op === 'buy') C.buy(L, uid, b.pid, now); else if (op === 'sell') C.sell(L, uid, b.pid, now); else if (op !== 'get') return { err: ['Richiesta non valida', 'Bad request'] };
      C.tick(L, now, R)
    } catch (e) { if (e.user) { this.L = L; return { err: e.user } } this.L = null; throw e }
    const v = C.view(L, uid, now); if (res) v.res = res; v.dirty = undefined;
    /* il semplice "ci sono" non si salva ogni volta: basta la memoria, e una scrittura ogni tanto */
    const s = JSON.stringify([L.round, L.state, L.offers.length, L.news[0]]); if (op !== 'get' || s !== this.sig || now - (this.sv || 0) > 600e3) { this.sig = s; this.sv = now; await this.save(now) } return v
  }
}
