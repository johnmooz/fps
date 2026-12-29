// Relais des parties en ligne de Brèche (Cloudflare Worker + Durable Object).
// Une salle par code. Le relais fait passer les messages sans les lire, et nomme un nouvel hôte quand l'ancien s'en va.
// Trames : invité « =msg » ; hôte « *msg » (tous), « -id|msg » (tous sauf id), « >id|msg » (un seul) ; réglages « !… » ; reçu « id|msg » ou « !{…} ».
import { DurableObject } from 'cloudflare:workers';
const MAX = 10, MUET = 5000, SEUL = 600000, SALON = 90000;
const origineOk = o => ['https://johnmooz.github.io', 'jeu://app', 'null'].includes(o) || /^http:\/\/(localhost|127\.0\.0\.1)(:\d+)?$/.test(o || '');
export default {
  async fetch(q, env) {
    const u = new URL(q.url), code = u.pathname.slice(1); if (!/^[A-Z]{4}$/.test(code)) return new Response('Relais des parties de Brèche');
    if (q.headers.get('Upgrade') !== 'websocket') return new Response('WebSocket attendu', { status: 426 }); if (!origineOk(q.headers.get('Origin'))) return new Response('Origine refusée', { status: 403 });
    return env.SALLES.getByName(code).fetch(q);
  }
};
export class Salle extends DurableObject {
  constructor(ctx, env) {
    super(ctx, env); ctx.setWebSocketAutoResponse(new WebSocketRequestResponsePair('ping', 'pong')); this.tH = Date.now();
    this.j = new Map(); for (const w of ctx.getWebSockets()) { const c = w.deserializeAttachment(); if (c) this.j.set(w, c); }
  }
  hote() { for (const [w, c] of this.j) if (c.hote) return w; return null; }
  garde(w) { w.serializeAttachment(this.j.get(w)); }
  dit(w, m) { try { w.send(typeof m === 'string' ? m : '!' + JSON.stringify(m)); } catch (e) { } }
  liste(sauf) { return [...this.j].filter(([w]) => w !== sauf).map(([, c]) => ({ id: c.id, nom: c.nom })); }
  async fetch(q) {
    const p = new URL(q.url).searchParams, role = p.get('role'), cle = (p.get('cle') || '').slice(0, 40), nom = (p.get('nom') || '').slice(0, 14); const siege = await this.ctx.storage.get('siege');
    const [client, w] = Object.values(new WebSocketPair()), refuse = type => { w.accept(); this.dit(w, { t: 'non', type }); w.close(1000, type); return new Response(null, { status: 101, webSocket: client }); };
    let hote = false, id = null; if (cle.length < 16) return refuse('cle');
    for (const [v, c] of [...this.j]) if (c.cle === cle) { if (c.hote) { hote = true; id = c.id; this.j.delete(v); } else await this.depart(v, true); v.serializeAttachment(null); try { v.close(4001, 'remplacé'); } catch (e) { } }
    if (!hote && siege && siege.cle === cle && !this.hote()) { hote = true; id = siege.id; }
    if (!hote) { if (role === 'h') { if (this.j.size || siege) return refuse('pris'); hote = true; } else if (!this.j.size && !siege) return refuse('absent'); else if (this.j.size >= MAX) return refuse('full'); }
    if (hote && siege) { await this.ctx.storage.delete('siege'); await this.ctx.storage.deleteAlarm(); }
    this.ctx.acceptWebSocket(w); const c = { id: id || 'p' + crypto.randomUUID().slice(0, 6), cle, nom, hote, apt: 0, jeu: false, n: Date.now() }; this.j.set(w, c); this.garde(w); if (hote) this.tH = Date.now();
    this.dit(w, { t: 'wel', id: c.id, hote, j: hote ? this.liste(w) : undefined }); if (!hote) { const h = this.hote(); if (h) this.dit(h, { t: 'arrive', id: c.id, nom }); }
    return new Response(null, { status: 101, webSocket: client });
  }
  async webSocketMessage(w, m) {
    const c = this.j.get(w); if (!c || typeof m !== 'string' || m.length > 100000) return; const k = m[0];
    if (c.hote) {
      this.tH = Date.now(); if (k === '*') { const s = 'h|' + m.slice(1); for (const v of this.j.keys()) if (v !== w) this.dit(v, s); return; }
      if (k === '-' || k === '>') { const i = m.indexOf('|'), id = m.slice(1, i), s = 'h|' + m.slice(i + 1); for (const [v, d] of this.j) if (v !== w && (d.id === id) === (k === '>')) this.dit(v, s); return; }
    } else if (k === '=') { const h = this.hote(); if (!h) return; if (this.j.get(h).jeu && Date.now() - this.tH > MUET) return this.migre(h); return this.dit(h, c.id + '|' + m.slice(1)); }
    if (k !== '!') return; if (m[1] === 'a') { c.apt = +m[2] || 0; this.garde(w); } else if (m[1] === 'j') { c.jeu = m[2] === '1'; this.garde(w); }
    else if (m === '!cede' && c.hote) this.migre(w, true);
  }
  async webSocketClose(w, code, raison) { try { w.close(code === 1005 || code === 1006 ? 1000 : code); } catch (e) { } await this.depart(w, raison === 'bye'); }
  async webSocketError(w) { await this.depart(w, false); }
  async depart(w, voulu) {
    const c = this.j.get(w); if (!c) return; this.j.delete(w);
    if (!c.hote) { const h = this.hote(); if (h) this.dit(h, { t: 'part', id: c.id }); return; }
    if (this.j.size && (voulu || c.jeu)) return this.migre(null, false, c); if (voulu) return this.ctx.storage.deleteAll();
    await this.ctx.storage.put('siege', { cle: c.cle, id: c.id, nom: c.nom }); await this.ctx.storage.setAlarm(Date.now() + (this.j.size ? SALON : SEUL)); // coupure : on lui garde sa place
  }
  async alarm() { await this.ctx.storage.delete('siege'); if (this.j.size && !this.hote()) this.migre(null); }
  /* w : hôte encore connecté, qui devient invité ; c : hôte parti */
  migre(w, siMieux, c) {
    const old = w ? this.j.get(w) : c; let m = null, d = null; for (const [v, e] of this.j) if (v !== w && (!d || e.apt > d.apt || e.apt === d.apt && e.n < d.n)) { m = v; d = e; } if (!m || siMieux && !d.apt) return;
    if (w) { old.hote = old.jeu = false; this.garde(w); } d.hote = true; d.jeu = false; this.garde(m); this.tH = Date.now();
    for (const v of this.j.keys()) this.dit(v, { t: 'hote', id: d.id, nom: d.nom, ancien: old ? old.id : null, j: v === m ? this.liste(m) : undefined });
  }
}
