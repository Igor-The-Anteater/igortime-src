// Ponte di Igor Soccer Stars (Cloudflare Workers + Durable Objects).
// Quando i browser di due amici non riescono a parlarsi direttamente, i pacchetti della partita passano da qui.
// Una stanza = un oggetto; al massimo due persone; non si salva niente.
import { DurableObject } from 'cloudflare:workers';
const okOrigin = o => { try { const h = new URL(o).hostname; return h === 'igortime.com' || h.endsWith('.igortime.com') || h.endsWith('.pages.dev') || h === 'localhost' || h === '127.0.0.1' } catch (_) { return false } };
export default {
  async fetch(q, env) {
    const u = new URL(q.url), r = (u.searchParams.get('r') || '').toUpperCase(), s = u.searchParams.get('s');
    if (q.headers.get('upgrade') !== 'websocket') return new Response(JSON.stringify({ ok: true, game: 'Igor Soccer Stars', what: 'ponte' }), { headers: { 'content-type': 'application/json', 'access-control-allow-origin': '*' } });
    if (!okOrigin(q.headers.get('origin') || '')) return new Response('origine', { status: 403 });
    if (!/^[A-Z0-9]{5,8}$/.test(r) || (s !== '0' && s !== '1')) return new Response('stanza', { status: 400 });
    return env.PONTE.get(env.PONTE.idFromName(r)).fetch(q);
  }
};
export class Ponte extends DurableObject {
  constructor(ctx, env) { super(ctx, env); ctx.setWebSocketAutoResponse(new WebSocketRequestResponsePair('.', '.')) }
  other(s) { return this.ctx.getWebSockets(s === '0' ? '1' : '0').find(w => w.readyState === 1) }
  async fetch(q) {
    const s = new URL(q.url).searchParams.get('s'), p = new WebSocketPair(), [c, w] = Object.values(p);
    if (s === '1' && !this.other('1')) { this.ctx.acceptWebSocket(w, ['x']); w.send('#no'); w.close(4004, 'no'); return new Response(null, { status: 101, webSocket: c }) }
    if (s === '1' && this.ctx.getWebSockets('1').some(x => x.readyState === 1)) { this.ctx.acceptWebSocket(w, ['x']); w.send('#full'); w.close(4005, 'full'); return new Response(null, { status: 101, webSocket: c }) }
    if (s === '0') for (const x of this.ctx.getWebSockets('0')) try { x.close(4001, 'nuovo') } catch (_) { }
    this.ctx.acceptWebSocket(w, [s]);
    const o = this.other(s); if (o) { o.send('#up'); w.send('#up') }
    return new Response(null, { status: 101, webSocket: c });
  }
  async webSocketMessage(w, m) {
    if ((m.byteLength || m.length) > 70000) { w.close(1009, 'troppo'); return }
    const s = this.ctx.getTags(w)[0]; if (s === 'x') return; const o = this.other(s); if (o) try { o.send(m) } catch (_) { }
  }
  async webSocketClose(w, code) { const s = this.ctx.getTags(w)[0]; try { w.close(1000) } catch (_) { } if (s === 'x' || code === 4001) return; const o = this.other(s); if (o) try { o.send('#bye') } catch (_) { } }
  async webSocketError(w) { return this.webSocketClose(w, 1006) }
}
