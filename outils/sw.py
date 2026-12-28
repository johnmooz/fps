"""Régénère jeu/sw.js. À lancer après chaque modification du jeu : python3 outils/sw.py
Le coeur du jeu est gardé dès l'installation, chaque carte l'est la première fois qu'on y joue."""
import os, hashlib, json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../jeu'));L=[];h=hashlib.sha1()
for d,_,F in os.walk('.'):
    for f in sorted(F):
        p=os.path.join(d,f)
        if f in('sw.js','three.LICENSE','peerjs.LICENSE','OFL-Saira.txt','OFL-SairaStencilOne.txt'): continue
        h.update(open(p,'rb').read())
        if '/cartes' not in d and 'ciel_' not in f: L.append('./'+os.path.relpath(p,'.').replace(os.sep,'/'))
L.sort()
open('sw.js','w').write('''// Garde le jeu pour jouer sans internet : réseau d'abord, copie locale sinon. (généré par outils/sw.py)
const NOM = 'breche-%s', FICHIERS = %s;
self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(caches.open(NOM).then(c => c.addAll(['./', ...FICHIERS]))); });
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(k => Promise.all(k.filter(n => n.startsWith('breche-') && n !== NOM).map(n => caches.delete(n)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => { const u = new URL(e.request.url); if (e.request.method !== 'GET' || u.origin !== location.origin) return; e.respondWith(fetch(e.request).then(r => { if (r.ok && r.status === 200) { const c = r.clone(); caches.open(NOM).then(k => k.put(e.request, c)).catch(() => {}); } return r; }).catch(() => caches.match(e.request, { ignoreSearch: true }))); });
''' % (h.hexdigest()[:10],json.dumps(L)))
print(len(L),'fichiers',sum(os.path.getsize(x) for x in L)//1024,'Ko')
