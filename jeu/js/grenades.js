// Grenades (éclats, fumigène, aveuglante, incendiaire), fumée, feu, gilet et casque.
import * as THREE from 'three';
import { modeleArme } from './armes.js'; import * as S from './sons.js';
const V3 = THREE.Vector3, R = Math.random, PI = Math.PI, _d = new V3(), _v = new V3(), GR = 12, r2 = v => Math.round(v * 100) / 100;
export const GRENADES = {
  g_frag: { nom: 'Grenade', type: 'À éclats', desc: 'Explose au bout de 2,5 secondes', n: 2, meche: 2.5 },
  g_fumee: { nom: 'Fumigène', type: 'Écran de fumée', desc: 'Cache la vue pendant 14 secondes', n: 2, meche: 1.6 },
  g_eclair: { nom: 'Aveuglante', type: 'Éclair', desc: 'Éblouit ceux qui la regardent', n: 2, meche: 1.6 },
  g_feu: { nom: 'Incendiaire', type: 'Feu au sol', desc: 'Barre un passage pendant 7 secondes', n: 1, meche: 1.9 },
};
export const PROTEGE = { gilet: { nom: 'Gilet pare-balles', type: 'Protection', desc: 'Absorbe 40 % des coups au corps, un peu plus lent', max: 100 }, casque: { nom: 'Casque lourd', type: 'Protection', desc: 'Réduit de moitié un tir à la tête', max: 60 } };
const LU = { h: new THREE.Color(), b: new THREE.Color(), s: 0 };
let p_ = .3;
export class Grenades {
  constructor(P) { this.P = P; this.L = []; this.F = []; this.X = []; }
  net() { for (const g of this.L) g.m.removeFromParent(); this.L = []; this.F = []; this.X = []; }
  ajoute(g) { const m = modeleArme(g.k); m.scale.setScalar(1.25); m.rotation.set(R() * 6, R() * 6, 0); this.P.scene.add(m); Object.assign(g, { m, t: 0, w: 9 + R() * 6, pose: false }); this.L.push(g); }
  /* vitesse pour retomber de a sur b */
  parabole(a, b) { const dx = b.x - a.x, dz = b.z - a.z, d = Math.hypot(dx, dz), T = .5 + d * .045; return new V3(dx / T, (b.y - a.y + .5 * GR * T * T) / T, dz / T); }
  maj(dt) {
    const P = this.P, M = P.M;
    for (const g of [...this.L]) {
      g.t += dt; const n = Math.max(1, Math.ceil(dt / .017)), h = dt / n; for (let i = 0; i < n && !g.pose; i++) this.pas(g, h); g.m.position.copy(g.p); const s = Math.hypot(g.v.x, g.v.z); if (!g.pose) { g.m.rotateX(g.w * dt * Math.min(1, s / 3 + (g.au ? 0 : 1))); }
      if (((g.tl = (g.tl || 0) - dt) <= 0)) { g.tl = .1; const l = M.sonde(g.p.x, g.p.y + .15, g.p.z, LU), u = g.m.userData.mat.userData.u; u.uHaut.value.copy(l.h); u.uBas.value.copy(l.b); u.uSol.value = l.s; }
      const f = GRENADES[g.k].meche; if (g.t > f || g.k === 'g_feu' && g.touche && g.au) { if (P.hote) { const m = { t: 'grx', n: g.n, k: g.k, i: g.i, p: [r2(g.p.x), r2(g.p.y), r2(g.p.z)] }; if (P.enLigne) P.tousG(m); this.eclate(m); } else if (g.t > f + 1.5) this.eclate({ n: g.n, k: g.k, i: g.i, p: g.p.toArray() }); }
    }
    for (const f of this.F) { f.t -= dt; f.a += dt; f.r = Math.min(3.6, .4 + f.a * 2.4) * (f.t < 2 ? .6 + f.t * .2 : 1); f.e = (f.e || 0) + dt * (f.a < 1.4 ? 34 : f.t > 1.6 ? 15 : 0); if ((f.tl = (f.tl || 0) - dt) <= 0) { f.tl = .5; const l = M.sonde(f.x, f.y + 1.4, f.z, LU); f.c = [0, 1, 2].map(i => Math.min(.72, .10 + .34 * (l.h.toArray()[i] + l.b.toArray()[i]) * .5 + l.s * .22) * Math.min(1, 1.15 / (P.expoVue || 1)) * (M.J.ciel === 'nuit' ? .5 : 1)); } while (f.e > 1) { f.e--; p_ = .62 + R() * .42; const a = R() * 6.28, q = Math.sqrt(R()) * f.r * .8, p = P.fx.part(f.x + Math.cos(a) * q, f.y + .3 + R() * 2.1, f.z + Math.sin(a) * q, (R() - .5) * .3, .06 + R() * .12, (R() - .5) * .3, 3 + R() * 1.4, .9 + R() * .4, .5, f.c.map(v => v * p_), .62, 0, 0, .3); p.f = .6; } }
    this.F = this.F.filter(f => f.t > 0);
    for (const x of this.X) { x.t -= dt; const q0 = Math.min(1, (7 - x.t) * 3) * x.r; x.e = (x.e || 0) + dt * (x.t > .5 ? (P.fx.nP < 600 ? 60 : 110) : 10); while (x.e > 1) { x.e--; const a = R() * 6.28, q = Math.sqrt(R()) * q0; P.fx.part(x.x + Math.cos(a) * q, x.y + .28, x.z + Math.sin(a) * q, (R() - .5) * .3, .3 + R() * .8, (R() - .5) * .3, .4 + R() * .4, .42 + R() * .34, -.25, [2.7 + R() * 1.2, .62 + R() * .45, .05], 1, 3, -.8, 1); if (R() < .12) P.fx.part(x.x + Math.cos(a) * q, x.y + .8, x.z + Math.sin(a) * q, 0, 1.1, 0, 1.6, .3, .7, [.05, .05, .05], .3, 0, -.2, 1); } const l = P.fx.lum; if (l.intensity < 4) { l.position.set(x.x, x.y + .7, x.z); l.intensity = 5 + R() * 2; } if ((x.s = (x.s || 0) - dt) <= 0) { x.s = .22; S.crepite(x); }
      if (P.hote && (x.d = (x.d || 0) - dt) <= 0) { x.d = .4; const par = P.J.get(x.i); for (const c of P.J.values()) if (!c.mort && Math.hypot(c.x - x.x, c.z - x.z) < q0 + .2 && Math.abs(c.y - x.y) < 1.2 && (!par || c === par || c.eq !== par.eq)) P.degats(c, par === c ? null : par, 9, 'g_feu', 2, new V3(0, 1, 0)); } }
    this.X = this.X.filter(x => x.t > 0);
  }
  pas(g, h) {
    const M = this.P.M, v = g.v, p = g.p; v.y -= GR * h; let s = v.length() * h; if (s < 1e-5) return; _d.copy(v).normalize(); const r = M.rayon(p.clone(), _d.clone(), s + .05); if (!r) { p.addScaledVector(_d, s); g.au = false; if (p.y < -15) g.t = 99; return; }
    if (r.vitre) { if (v.length() > 4) { M.casser(r.vitre.i, _d.clone()); v.multiplyScalar(.75); p.addScaledVector(_d, Math.max(0, r.t) + .03); return; } }
    if (r.mob) M.pousser(r.mob, v.x * 1.5, 0, v.z * 1.5, .2); const n = r.n, vn = v.x * n.x + v.y * n.y + v.z * n.z, f = Math.abs(vn); p.addScaledVector(_d, Math.max(0, r.t - .05)); g.touche = true; if (vn < 0) v.addScaledVector(n, -vn * (f > 1.2 ? 1.42 : 1)); const k = n.y > .5 ? .74 : .82; if (f > 1.2) { v.x *= k; v.z *= k; S.rebond(p, Math.min(1, f / 7)); } else if (n.y > .5) { const q = Math.exp(-h * 3.2); v.x *= q; v.z *= q; g.au = true; if (Math.hypot(v.x, v.z) < .18) { g.pose = true; v.set(0, 0, 0); } } g.w *= .8; if (n.y > .5) g.au = true;
  }
  /* même effet sur tous les appareils ; seul l'hôte compte les dégâts */
  eclate(m) {
    const P = this.P, M = P.M, g = this.L.find(g => g.n === m.n); if (g) { g.m.removeFromParent(); this.L.splice(this.L.indexOf(g), 1); } if (this.vus && this.vus.has(m.n)) return; (this.vus || (this.vus = new Set())).add(m.n); const p = new V3(...m.p), par = P.J.get(m.i), haut = p.clone(); haut.y += .25; const voit = c => M.voit(haut, new V3(c.x, c.y + c.h * .6, c.z)) || M.voit(haut, new V3(c.x, c.y + c.h - .15, c.z));
    if (m.k === 'g_frag') { P.fx.explose(p, .42); S.boum(p, .5); P.souffle(p, 6, .3); P.surBoum && P.surBoum(p, .45); if (P.hote) for (const c of [...P.J.values()]) { if (c.mort || par && c !== par && c.eq === par.eq) continue; const d = Math.hypot(c.x - p.x, c.y + .9 - p.y, c.z - p.z); if (d < 7 && voit(c)) P.degats(c, c === par ? null : par, 150 * Math.pow(1 - d / 7, .9), 'g_frag', 0, new V3(c.x - p.x, 1.2, c.z - p.z).normalize()); } }
    else if (m.k === 'g_eclair') { P.fx.eclair(p); S.eclair(p); P.souffle(p, 2.5, 0); for (const c of P.J.values()) { if (c.mort || !(c === P.moi || c.bot && P.hote) || !voit(c)) continue; const dx = p.x - c.x, dz = p.z - c.z, d = Math.hypot(dx, dz); if (d > 20) continue; const a = (dx * -Math.sin(c.yaw) + dz * -Math.cos(c.yaw)) / (d || 1); let t = 3.4 * (1 - d / 24) * (a > .55 ? 1 : a > 0 ? .55 : .22) * (par && c !== par && c.eq === par.eq ? .3 : 1); if (c === P.moi) P.surAveugle && P.surAveugle(t); if (c.bot && c.ia && t > .4) { c.ia.aveugle = P.t + t; c.ia.vu = null; } } }
    else { const y = Math.max(-1, M.appui(p.x, p.y + .3, p.z, .08, .4, false)); if (m.k === 'g_fumee') { this.F.push({ x: p.x, y, z: p.z, t: 14, a: 0, r: .4 }); S.fumee(p); } else { this.X.push({ x: p.x, y, z: p.z, t: 7, r: 2.6, i: m.i }); P.fx.explose(p, .16); S.feu(p); P.souffle(p, 1.6, 0); } }
  }
  /* la fumée cache-t-elle b depuis a ? */
  cache(a, b) { for (const f of this.F) { if (f.r < 1) continue; const cx = f.x - a.x, cy = f.y + 1.2 - a.y, cz = f.z - a.z, dx = b.x - a.x, dy = b.y - a.y, dz = b.z - a.z, L = dx * dx + dy * dy + dz * dz || 1, k = Math.max(0, Math.min(1, (cx * dx + cy * dy + cz * dz) / L)), q = f.r * .82; if ((cx - dx * k) ** 2 + ((cy - dy * k) * 1.4) ** 2 + (cz - dz * k) ** 2 < q * q) return true; } return false; }
  dedans(p) { let k = 0; for (const f of this.F) { const d = Math.hypot(p.x - f.x, (p.y - f.y - 1.2) * 1.3, p.z - f.z); k = Math.max(k, Math.min(1, (f.r - d) / 1.1) * Math.min(1, f.t / 2)); if (f.r - d > 0) this.teinte = f.c; } return Math.max(0, k); }
  /* danger tout proche : direction pour s'en éloigner */
  fuite(b) { for (const g of this.L) if (g.k === 'g_frag' && g.t > .5) { const dx = b.x - g.p.x, dz = b.z - g.p.z, d = Math.hypot(dx, dz); if (d < 5.5 && Math.abs(b.y - g.p.y) < 2.4) return [dx / (d || 1), dz / (d || 1)]; } for (const x of this.X) { const dx = b.x - x.x, dz = b.z - x.z, d = Math.hypot(dx, dz); if (d < x.r + .4 && Math.abs(b.y - x.y) < 1.4) return [dx / (d || 1), dz / (d || 1)]; } return null; }
}
