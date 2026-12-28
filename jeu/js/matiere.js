// Matières : textures photo, relief, éclairage précalculé (carte de lumière, sommets ou sondes), reflets.
import * as THREE from 'three';
import { MATERIAUX } from './materiaux.js';
export const G = { env: { value: null }, sol: { value: 1 }, lm: { value: null }, sun: { value: null }, ech: { value: 4 }, base: 'tex/', aniso: 4, simple: false };
const L = new THREE.TextureLoader(), T = {}, cache = new Map(); let attente = [];
export const charge = () => { const a = attente; attente = []; return Promise.all(a); };
export function image(u, srgb = true, rep = true) { if (T[u]) return T[u]; let ok; attente.push(new Promise(r => ok = r)); const t = T[u] = L.load(u, ok, undefined, ok); if (srgb) t.colorSpace = THREE.SRGBColorSpace; if (rep) t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = G.aniso; return t; }
function dessin(n) { // feuillages dessinés
  if (T[n]) return T[n]; const c = document.createElement('canvas'); c.width = c.height = 512; const q = c.getContext('2d'); let s = 7; const r = () => (s = (s * 16807) % 2147483647) / 2147483647; q.lineCap = 'round';
  if (n === '@sapin') { q.strokeStyle = '#4a3524'; q.lineWidth = 9; q.beginPath(); q.moveTo(256, 512); q.lineTo(256, 20); q.stroke(); for (let y = 500; y > 14; y -= 21) for (const d of [-1, 1]) { const w = (y / 512) * 215 + 18, x1 = 256 + d * w, y1 = y - w * .5; q.strokeStyle = '#4a3a24'; q.lineWidth = 3.4; q.beginPath(); q.moveTo(256, y); q.lineTo(x1, y1); q.stroke(); for (let i = 0; i < w * .75; i++) { const k = i / (w * .75), x = 256 + d * w * k, Y = y - w * .5 * k; for (const e of [-1, 1]) { q.strokeStyle = `hsl(${128 + r() * 26},${22 + r() * 16}%,${13 + r() * 17}%)`; q.lineWidth = 2.6; q.beginPath(); q.moveTo(x, Y); q.lineTo(x + d * (8 + r() * 9), Y - 4 + e * (9 + r() * 13)); q.stroke(); } } } }
  else if (n === '@palme') { q.strokeStyle = '#8c8a4e'; q.lineWidth = 8; q.beginPath(); q.moveTo(256, 512); q.lineTo(256, 8); q.stroke(); for (let y = 506; y > 6; y -= 8) for (const d of [-1, 1]) { const w = Math.sin(Math.min(1, (540 - y) / 160) * 1.57) * 235 * Math.min(1, .25 + y / 260); q.fillStyle = `hsl(${74 + r() * 26},${32 + r() * 18}%,${22 + r() * 18}%)`; q.beginPath(); q.moveTo(256, y); q.quadraticCurveTo(256 + d * w * .5, y - 46, 256 + d * w, y - 30 + r() * 26); q.quadraticCurveTo(256 + d * w * .5, y - 26, 256, y + 8); q.fill(); } }
  else { q.strokeStyle = '#5a4a2c'; q.lineWidth = 6; q.beginPath(); q.moveTo(256, 512); q.lineTo(256, 60); q.stroke(); for (let i = 0; i < 34; i++) { const y = 470 - i * 12.6, d = i & 1 ? 1 : -1, l = 95 + r() * 60, a = -.5 - r() * .5; q.save(); q.translate(256, y); q.scale(d, 1); q.rotate(a); q.fillStyle = `hsl(${86 + r() * 30},${36 + r() * 18}%,${20 + r() * 18}%)`; q.beginPath(); q.moveTo(0, 0); q.quadraticCurveTo(l * .5, -34, l, 0); q.quadraticCurveTo(l * .5, 34, 0, 0); q.fill(); q.strokeStyle = 'rgba(210,220,150,.35)'; q.lineWidth = 1.6; q.beginPath(); q.moveTo(4, 0); q.lineTo(l * .9, 0); q.stroke(); q.restore(); } }
  const t = T[n] = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t;
}
const LUM = { lampe: ['#ffe2b0', 5], lampeF: ['#dcebff', 4.5], neonR: ['#ff4a2c', 4], neonB: ['#3fa8ff', 4], ecranA: ['#5f9fd8', 1.1] };
/* branche l'éclairage maison sur un matériau standard. mode : lm | vx | dyn */
export function eclaire(m, mode, dn) {
  const U = mode === 'dyn' ? m.userData.u = m.userData.u || { uHaut: { value: new THREE.Color(.5, .5, .5) }, uBas: { value: new THREE.Color(.3, .3, .3) }, uSol: { value: 1 } } : null;
  m.defines = { ...m.defines, ['M_' + mode.toUpperCase()]: 1 }; if (dn) m.defines.M_RELIEF = 1;
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, { tLm: G.lm, tSun: G.sun, uEch: G.ech, uReflet: G.sol }, U || {});
    s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>
#ifdef M_LM
attribute vec2 uv1; varying vec2 vLmUv;
#endif
#ifdef M_VX
attribute vec4 aL; varying vec4 vL;
#endif
#ifdef M_INS
attribute vec4 iH; attribute vec3 iB; varying vec4 vH; varying vec3 vB;
#endif`).replace('#include <begin_vertex>', `#include <begin_vertex>
#ifdef M_LM
vLmUv=uv1;
#endif
#ifdef M_VX
vL=aL;
#endif
#ifdef M_INS
vH=iH; vB=iB;
#endif`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
uniform float uEch,uReflet;
#ifdef M_LM
varying vec2 vLmUv; uniform sampler2D tLm,tSun;
#endif
#ifdef M_VX
varying vec4 vL;
#endif
#ifdef M_DYN
uniform vec3 uHaut,uBas; uniform float uSol;
#endif
#ifdef M_INS
varying vec4 vH; varying vec3 vB;
#endif`)
      .replace('#include <normal_fragment_maps>', `#ifdef M_RELIEF
vec3 mapN; mapN.xy=texture2D(normalMap,vNormalMapUv).xy*2.-1.; mapN.xy*=normalScale; mapN.z=sqrt(max(.05,1.-dot(mapN.xy,mapN.xy))); vec3 nGeo=normal; normal=normalize(tbn*mapN);
#else
#include <normal_fragment_maps>
vec3 nGeo=normal;
#endif`)
      .replace('#include <roughnessmap_fragment>', `float roughnessFactor=roughness;
#ifdef USE_ROUGHNESSMAP
vec4 texelRoughness=texture2D(roughnessMap,vRoughnessMapUv); roughnessFactor*=texelRoughness.${dn ? 'b' : 'g'};
#endif`)
      .replace('#include <lights_fragment_begin>', `
#ifdef M_LM
vec3 lumiere=pow(texture2D(tLm,vLmUv).rgb,vec3(2.2))*uEch; float solVis=texture2D(tSun,vLmUv).r;
#elif defined(M_VX)
vec3 lumiere=vL.rgb*vL.rgb*uEch; float solVis=vL.a;
#elif defined(M_INS)
vec3 nW=inverseTransformDirection(normal,viewMatrix); vec3 lumiere=mix(vB,vH.rgb,nW.y*.5+.5); float solVis=vH.a;
#else
vec3 nW=inverseTransformDirection(normal,viewMatrix); vec3 lumiere=mix(uBas,uHaut,nW.y*.5+.5); float solVis=uSol;
#endif
#if defined(M_LM)||defined(M_VX)
lumiere*=clamp(1.+.9*dot(normal-nGeo,normalize((viewMatrix*vec4(.35,.8,.45,0.)).xyz)),.35,1.6);
#endif
` + THREE.ShaderChunk.lights_fragment_begin.replace('getDirectionalLightInfo( directionalLight, directLight );', 'getDirectionalLightInfo( directionalLight, directLight ); directLight.color*=solVis;'))
      .replace('#include <lights_fragment_maps>', `
#if defined(RE_IndirectDiffuse)
irradiance=lumiere;
#endif
#if defined(USE_ENVMAP)&&defined(RE_IndirectSpecular)
{ float occ=clamp(dot(lumiere,vec3(.3,.5,.2))*uReflet+solVis*.35,0.,1.35); radiance+=getIBLRadiance(geometryViewDir,geometryNormal,material.roughness)*occ; }
#endif`);
  };
  m.customProgramCacheKey = () => mode + (dn ? 'r' : '') + '1'; return m;
}
export function matiere(id, mode = 'dyn', seul = false) {
  const k = id + mode; if (!seul && cache.has(k)) return cache.get(k); const d = MATERIAUX[id]; let m;
  if (!d) throw Error('matière inconnue ' + id);
  if (id === 'ville') { const c = document.createElement('canvas'); c.width = 512; c.height = 1024; const q = c.getContext('2d'); q.fillStyle = '#05070b'; q.fillRect(0, 0, 512, 1024); let s = 5; const r = () => (s = (s * 16807) % 2147483647) / 2147483647; for (let y = 0; y < 32; y++) { const et = r() < .14; for (let x = 0; x < 16; x++) { const on = r() < (et ? .75 : .13), l = 26 + r() * 34; q.fillStyle = on ? `hsl(${r() < .75 ? 34 + r() * 14 : 210},${28 + r() * 30}%,${l}%)` : `rgb(${7 + r() * 7},${10 + r() * 7},${16 + r() * 9})`; q.fillRect(x * 32 + 4, y * 32 + 7, 24, 18); } } const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; m = new THREE.MeshBasicMaterial({ map: t }); }
  else if (LUM[id]) { m = new THREE.MeshBasicMaterial({ color: new THREE.Color(LUM[id][0]).multiplyScalar(LUM[id][1]) }); }
  else if (d.t[0] === '@') m = eclaire(new THREE.MeshStandardMaterial({ map: dessin(d.t), alphaTest: .42, side: THREE.DoubleSide, roughness: .85 }), mode);
  else { const c = image(G.base + d.t + '_c.webp'), n = image(G.base + d.t + '_n.webp', false); m = eclaire(new THREE.MeshStandardMaterial({ map: c, normalMap: n, roughnessMap: n, color: d.c, roughness: d.r, metalness: d.k, normalScale: new THREE.Vector2(d.n, d.n) }), mode, true); const e = 1 / d.m; if (e !== 1) { /* les UV sont en mètres : on les met à l'échelle à la construction */ } }
  m.userData.son = d.s; m.userData.id = id; if (!seul) cache.set(k, m); return m;
}
export const echelle = id => { const d = MATERIAUX[id]; return d.t && d.t[0] !== '@' ? 1 / d.m : 1; };
export function vider() { for (const m of cache.values()) m.dispose(); cache.clear(); }
