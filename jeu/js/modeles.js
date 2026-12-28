// Lecture des modèles compacts (objets mobiles, armes…).
import * as THREE from 'three';
import { matiere, echelle } from './matiere.js';
export const OBJ = {}; let D = null, B = null;
export async function chargeObjets(base = 'modeles/objets') { [D, B] = await Promise.all([fetch(base + '.json').then(r => r.json()), fetch(base + '.bin').then(r => r.arrayBuffer())]); for (const n in D) OBJ[n] = 1; }
const geos = {};
export function geometries(n) {
  if (geos[n]) return geos[n]; const o = {}; for (const m in D[n]) { let [a, v, i] = D[n][m]; const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(B, a, v * 3), 3)); a += v * 12; g.setAttribute('normal', new THREE.BufferAttribute(new Int8Array(B, a, v * 3), 3, true)); a += v * 3; a += (4 - a % 4) % 4; const u = new Float32Array(B, a, v * 2).slice(), e = echelle(m); for (let k = 0; k < u.length; k++) u[k] *= e; g.setAttribute('uv', new THREE.BufferAttribute(u, 2)); a += v * 8; g.setIndex(new THREE.BufferAttribute(new Uint16Array(B, a, i), 1)); o[m] = g; } return geos[n] = o;
}
/* un objet mobile : son propre éclairage par sondes */
export function creer(n) { const G = new THREE.Group(); G.userData.mats = []; const g = geometries(n); for (const m in g) { const mat = matiere(m, 'dyn', true); if (mat.userData.u) G.userData.mats.push(mat.userData.u); const M = new THREE.Mesh(g[m], mat); M.castShadow = !/^(lampe|neon|ecranA)/.test(m); M.receiveShadow = true; G.add(M); } return G; }
