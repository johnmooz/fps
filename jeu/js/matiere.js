// Matières : textures photo, relief, éclairage précalculé (carte de lumière, sommets ou sondes), reflets.
import * as THREE from 'three';
import { MATERIAUX } from './materiaux.js';
export const G = { env: { value: null }, sol: { value: 1 }, lm: { value: null }, sun: { value: null }, ech: { value: 4 }, base: 'tex/', aniso: 4, simple: false, nL: 4,
  det: { value: null }, toit: { value: null }, zt: { value: new THREE.Vector4(0, 0, 1, 1) }, mouille: { value: 0 }, t: { value: 0 }, sd: { value: new THREE.Vector3(0, 1, 0) }, sc: { value: new THREE.Color(0, 0, 0) }, fo: { value: new THREE.Vector4(0, 0, 0, 0) },
  lp: { value: Array.from({ length: 6 }, () => new THREE.Vector4(0, -99, 0, 0)) }, lc: { value: Array.from({ length: 6 }, () => new THREE.Color(0, 0, 0)) } };
const L = new THREE.TextureLoader(), T = {}, cache = new Map(); let attente = [];
export const charge = () => { const a = attente; attente = []; return Promise.all(a); };
export function image(u, srgb = true, rep = true) { if (T[u]) return T[u]; let ok; attente.push(new Promise(r => ok = r)); const t = T[u] = L.load(u, ok, undefined, ok); if (srgb) t.colorSpace = THREE.SRGBColorSpace; if (rep) t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = G.aniso; return t; }
function dessin(n) { // feuillages dessinés
  if (T[n]) return T[n]; const c = document.createElement('canvas'); c.width = c.height = 512; const q = c.getContext('2d'); let s = 7; const r = () => (s = (s * 16807) % 2147483647) / 2147483647; q.lineCap = 'round';
  if (n === '@sapin') { q.strokeStyle = '#4a3524'; q.lineWidth = 9; q.beginPath(); q.moveTo(256, 512); q.lineTo(256, 20); q.stroke(); for (let y = 500; y > 14; y -= 21) for (const d of [-1, 1]) { const w = (y / 512) * 215 + 18, x1 = 256 + d * w, y1 = y - w * .5; q.strokeStyle = '#4a3a24'; q.lineWidth = 3.4; q.beginPath(); q.moveTo(256, y); q.lineTo(x1, y1); q.stroke(); for (let i = 0; i < w * .75; i++) { const k = i / (w * .75), x = 256 + d * w * k, Y = y - w * .5 * k; for (const e of [-1, 1]) { q.strokeStyle = `hsl(${128 + r() * 26},${22 + r() * 16}%,${13 + r() * 17}%)`; q.lineWidth = 2.6; q.beginPath(); q.moveTo(x, Y); q.lineTo(x + d * (8 + r() * 9), Y - 4 + e * (9 + r() * 13)); q.stroke(); } } } }
  else if (n === '@palme') { q.strokeStyle = '#8c8a4e'; q.lineWidth = 8; q.beginPath(); q.moveTo(256, 512); q.lineTo(256, 8); q.stroke(); for (let y = 506; y > 6; y -= 8) for (const d of [-1, 1]) { const w = Math.sin(Math.min(1, (540 - y) / 160) * 1.57) * 235 * Math.min(1, .25 + y / 260); q.fillStyle = `hsl(${74 + r() * 26},${32 + r() * 18}%,${22 + r() * 18}%)`; q.beginPath(); q.moveTo(256, y); q.quadraticCurveTo(256 + d * w * .5, y - 46, 256 + d * w, y - 30 + r() * 26); q.quadraticCurveTo(256 + d * w * .5, y - 26, 256, y + 8); q.fill(); } }
  else if (n === '@brin') { for (let i = 0; i < 46; i++) { const x = 40 + r() * 432, h = 210 + r() * 290, d = (r() - .5) * 150; q.fillStyle = `hsl(${72 + r() * 34},${30 + r() * 20}%,${17 + r() * 20}%)`; q.beginPath(); q.moveTo(x - 7, 512); q.quadraticCurveTo(x + d * .25, 512 - h * .6, x + d, 512 - h); q.quadraticCurveTo(x + d * .3 + 6, 512 - h * .55, x + 8, 512); q.fill(); } }
  else { q.strokeStyle = '#5a4a2c'; q.lineWidth = 6; q.beginPath(); q.moveTo(256, 512); q.lineTo(256, 60); q.stroke(); for (let i = 0; i < 34; i++) { const y = 470 - i * 12.6, d = i & 1 ? 1 : -1, l = 95 + r() * 60, a = -.5 - r() * .5; q.save(); q.translate(256, y); q.scale(d, 1); q.rotate(a); q.fillStyle = `hsl(${86 + r() * 30},${36 + r() * 18}%,${20 + r() * 18}%)`; q.beginPath(); q.moveTo(0, 0); q.quadraticCurveTo(l * .5, -34, l, 0); q.quadraticCurveTo(l * .5, 34, 0, 0); q.fill(); q.strokeStyle = 'rgba(210,220,150,.35)'; q.lineWidth = 1.6; q.beginPath(); q.moveTo(4, 0); q.lineTo(l * .9, 0); q.stroke(); q.restore(); } }
  const t = T[n] = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t;
}
const LUM = { lampe: ['#ffe2b0', 5], lampeF: ['#dcebff', 4.5], neonR: ['#ff4a2c', 4], neonB: ['#3fa8ff', 4], ecranA: ['#5f9fd8', 1.1] };
/* branche l'éclairage maison sur un matériau standard. mode : lm | vx | dyn */
const LIEUX = `
vec3 versOeil=(vec4(vViewPosition,0.)*viewMatrix).xyz, wP=cameraPosition-versOeil; float dOeil=length(vViewPosition);`;
export function eclaire(m, mode, dn) {
  const U = mode === 'dyn' ? m.userData.u = m.userData.u || { uHaut: { value: new THREE.Color(.5, .5, .5) }, uBas: { value: new THREE.Color(.3, .3, .3) }, uSol: { value: 1 } } : null;
  m.defines = { ...m.defines, ['M_' + mode.toUpperCase()]: 1 }; if (dn) m.defines.M_RELIEF = 1; m.defines.TACHES = '.2'; if (dn && mode !== 'dyn' && G.nL) m.defines.N_LAMPES = G.nL;
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, { tLm: G.lm, tSun: G.sun, uEch: G.ech, uReflet: G.sol, tDet: G.det, tToit: G.toit, uZt: G.zt, uMouille: G.mouille, uTps: G.t, uSd: G.sd, uSc: G.sc, uFo: G.fo, uLp: G.lp, uLc: G.lc }, U || {});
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
uniform float uEch,uReflet,uMouille,uTps; uniform sampler2D tDet,tToit; uniform vec4 uZt,uFo; uniform vec3 uSd,uSc;
#ifdef N_LAMPES
uniform vec4 uLp[6]; uniform vec3 uLc[6];
#endif
float dehors(vec3 p){ return step(texture2D(tToit,(p.xz-uZt.xy)/uZt.zw).r*20.,p.y+.35); }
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
      .replace('#include <map_fragment>', `#include <map_fragment>
${LIEUX}
#if defined(M_RELIEF)&&!defined(M_DYN)
vec3 nPl=normalize(cross(dFdx(wP),dFdy(wP))); vec3 aPl=abs(nPl); vec2 qPl=aPl.y>.6?wP.xz:aPl.x>aPl.z?wP.zy:wP.xy;
vec4 fin=texture2D(tDet,qPl*2.7),gros=texture2D(tDet,qPl*.083); float kFin=smoothstep(8.,.8,dOeil);
vec2 grain=(fin.rg*2.-1.)*.42*kFin*min(1.,normalScale.x); diffuseColor.rgb*=1.+(gros.b-.5)*TACHES+(fin.r-fin.g)*.30*kFin*min(1.,normalScale.x);
float eau=0.; if(uMouille>0.&&aPl.y>.75){ float fl=texture2D(tDet,wP.xz*.047+.3).b; eau=uMouille*dehors(wP)*mix(.55,1.,smoothstep(.52,.66,fl)); diffuseColor.rgb*=1.-.38*eau; grain*=1.-eau; if(eau>.9){ vec2 o=wP.xz*3.1; grain+=vec2(sin(o.x*2.3+uTps*3.1)*sin(o.y*1.7+uTps*2.3),cos(o.x*1.9-uTps*2.7)*sin(o.y*2.6+uTps*3.7))*.035; } }
#else
vec2 grain=vec2(0.); float eau=0.;
#endif`)
      .replace('#include <normal_fragment_maps>', `#ifdef M_RELIEF
vec3 mapN; mapN.xy=texture2D(normalMap,vNormalMapUv).xy*2.-1.; mapN.xy*=normalScale; mapN.xy*=1.-.9*smoothstep(.8,1.,eau); mapN.xy+=grain; mapN.z=sqrt(max(.05,1.-dot(mapN.xy,mapN.xy))); vec3 nGeo=normal; normal=normalize(tbn*mapN);
#else
#include <normal_fragment_maps>
vec3 nGeo=normal;
#endif`)
      .replace('#include <roughnessmap_fragment>', `float roughnessFactor=roughness;
#ifdef USE_ROUGHNESSMAP
vec4 texelRoughness=texture2D(roughnessMap,vRoughnessMapUv); roughnessFactor*=texelRoughness.${dn ? 'b' : 'g'};
#endif
roughnessFactor=mix(roughnessFactor,.06+.22*(1.-smoothstep(.8,1.,eau)),step(.01,eau)*min(1.,eau*1.25));`)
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
#endif
#ifdef N_LAMPES
{ vec3 nM=inverseTransformDirection(normal,viewMatrix),vM=normalize(versOeil); float al=max(.0036,material.roughness*material.roughness),lE=dot(lumiere,vec3(.34));
for(int i=0;i<N_LAMPES;i++){ vec3 L=uLp[i].xyz-wP; float d2=dot(L,L); vec3 r=reflect(-vM,nM); vec3 ce=dot(L,r)*r-L; L+=ce*clamp(uLp[i].w/max(length(ce),1e-3),0.,1.); float dd=length(L); L/=dd; float nl=dot(nM,L); if(nl>0.){ vec3 h=normalize(L+vM); float nh=max(dot(nM,h),0.),vh=max(dot(vM,h),0.),a2=al*al,dn=nh*nh*(a2-1.)+1.,k=al*.5; float nv=max(dot(nM,vM),.05); float D=a2/(3.1416*dn*dn),Vi=1./(4.*(nl*(1.-k)+k)*(nv*(1.-k)+k)); vec3 F=material.specularColor+(1.-material.specularColor)*pow(1.-vh,5.); vec3 E=uLc[i]/(d2+.08); float vis=smoothstep(.25,.85,lE/max(1e-4,dot(E,vec3(.34))*nl)); reflectedLight.directSpecular+=min(E*nl*D*Vi*vis,vec3(14.))*F; } } }
#endif`)
      .replace('#include <opaque_fragment>', `#include <opaque_fragment>
#ifdef USE_FOG
{ float bf=smoothstep(fogNear,fogFar,vFogDepth); vec3 dir=-versOeil/max(dOeil,1e-3); if(uFo.x>0.){ float h0=cameraPosition.y,h1=wP.y,k=uFo.y; float m=abs(h1-h0)>.05?(exp(-k*min(h0,h1))-exp(-k*max(h0,h1)))/(k*abs(h1-h0)):exp(-k*h0); bf=1.-(1.-bf)*exp(-uFo.x*dOeil*m); } float so=pow(max(dot(dir,uSd),0.),7.); gl_FragColor.rgb=mix(gl_FragColor.rgb,fogColor*uFo.z+uSc*so*uFo.w,bf); }
#endif`).replace('#include <fog_fragment>', '');
  };
  m.customProgramCacheKey = () => mode + (dn ? 'r' : '') + G.nL + 'v2'; return m;
}
export function matiere(id, mode = 'dyn', seul = false) {
  const k = id + mode; if (!seul && cache.has(k)) return cache.get(k); const d = MATERIAUX[id]; let m;
  if (!d) throw Error('matière inconnue ' + id);
  if (id === 'ville') { const c = document.createElement('canvas'); c.width = 512; c.height = 1024; const q = c.getContext('2d'); q.fillStyle = '#05070b'; q.fillRect(0, 0, 512, 1024); let s = 5; const r = () => (s = (s * 16807) % 2147483647) / 2147483647; for (let y = 0; y < 32; y++) { const et = r() < .14; for (let x = 0; x < 16; x++) { const on = r() < (et ? .75 : .13), l = 26 + r() * 34; q.fillStyle = on ? `hsl(${r() < .75 ? 34 + r() * 14 : 210},${28 + r() * 30}%,${l}%)` : `rgb(${7 + r() * 7},${10 + r() * 7},${16 + r() * 9})`; q.fillRect(x * 32 + 4, y * 32 + 7, 24, 18); } } const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; m = new THREE.MeshBasicMaterial({ map: t }); }
  else if (LUM[id]) { m = new THREE.MeshBasicMaterial({ color: new THREE.Color(LUM[id][0]).multiplyScalar(LUM[id][1]) }); }
  else if (d.t[0] === '@') m = eclaire(new THREE.MeshStandardMaterial({ map: dessin(d.t), alphaTest: .42, side: THREE.DoubleSide, roughness: .85 }), mode);
  else { const c = image(G.base + d.t + '_c.webp'), n = image(G.base + d.t + '_n.webp', false); m = eclaire(new THREE.MeshStandardMaterial({ map: c, normalMap: n, roughnessMap: n, color: d.c, roughness: d.r, metalness: d.k, normalScale: new THREE.Vector2(d.n, d.n) }), mode, true); m.defines.TACHES = /stucco|plaster_02|marble|veneer/.test(d.t) ? '.07' : '.26'; const e = 1 / d.m; if (e !== 1) { /* les UV sont en mètres : on les met à l'échelle à la construction */ } }
  m.userData.son = d.s; m.userData.id = id; if (!seul) cache.set(k, m); return m;
}
/* choisit les lampes les plus présentes autour de la caméra, avec passage en douceur */
const choix = []; export function lampesProches(L, p, dt) { if (!L.length) { for (let i = 0; i < 6; i++) G.lc.value[i].setRGB(0, 0, 0); return; } const n = G.nL; if (!n) return; lampesProches.t = (lampesProches.t || 0) - dt; if (lampesProches.t <= 0) { lampesProches.t = .2; const t = L.map(l => [l, (l[3] + l[4] + l[5]) / ((l[0] - p.x) ** 2 + (l[1] - p.y) ** 2 * 1.6 + (l[2] - p.z) ** 2 + 3)]).sort((a, b) => b[1] - a[1]).slice(0, n).map(a => a[0]); for (let i = 0; i < n; i++) { const c = choix[i]; if (c && t.includes(c.l)) { c.b = 1; t.splice(t.indexOf(c.l), 1); } else if (c) c.b = 0; } for (let i = 0; i < n && t.length; i++) if (!choix[i] || (!choix[i].b && choix[i].k < .02)) choix[i] = { l: t.shift(), k: 0, b: 1 }; }
  for (let i = 0; i < n; i++) { const c = choix[i]; if (!c) { G.lc.value[i].setRGB(0, 0, 0); continue; } c.k += (c.b - c.k) * Math.min(1, dt * 7); const l = c.l; G.lp.value[i].set(l[0], l[1], l[2], l[6] || .08); G.lc.value[i].setRGB(l[3] * c.k, l[4] * c.k, l[5] * c.k); } }
export const oublieLampes = () => { choix.length = 0; };
export const echelle = id => { const d = MATERIAUX[id]; return d.t && d.t[0] !== '@' ? 1 / d.m : 1; };
export function vider() { for (const m of cache.values()) m.dispose(); cache.clear(); }
