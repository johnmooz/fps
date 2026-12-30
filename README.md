# Brèche

Jeu de tir tactique en équipe, en 3D, seul ou en ligne avec un code à 4 lettres.

**Jouer et télécharger : https://johnmooz.github.io/fps/**

- 20 cartes : Médina, Port-Acier, Fort-Givre, Vieux-Bourg, Tour Zénith, Manoir des Ombres, Aéroport Delta, Pont de Minuit, Gare Centrale, Forêt Noire, Complexe Olympe, Château-Fort, Galerie Soleil, Chantier Colosse, Dusty Creek ; et cinq petites pour le 1 contre 1 : Arène Volt, Patio Azur, Soute 7, Ruelle Lanterne, Serre Perdue
- Une histoire en solo de 12 missions (textes et réglages dans `jeu/js/histoire.js`)
- 2 camps : Sentinelles et Corbeaux
- 14 armes : mitraillettes, fusil d'assaut, mitrailleuse, fusils à pompe, snipers, pistolets, revolver, canon scié
- 4 grenades (éclats, fumigène, aveuglante, incendiaire), gilet pare-balles et casque
- 3 modes : Bombe, Élimination, Mêlée, de 1 contre 1 à 5 contre 5
- Clavier et souris, manette, tactile, casque VR

## Contenu du dépôt

| Dossier | Rôle |
| --- | --- |
| `index.html`, `images/` | page d'accueil avec les liens vers toutes les versions |
| `jeu/` | le jeu (page web, three.js) |
| `relais/` | relais des parties en ligne (Cloudflare Worker `breche-salles`) : `npx wrangler deploy` depuis ce dossier |
| `windows/` | programme Windows : `sh windows/construire.sh` crée `Breche_Windows.zip` |
| `apk/` | application Android et Quest : `bash apk/construire-apk.sh` crée `Breche.apk` |
| `outils/` | fabrication des cartes, armes et personnages (Python, Blender en module `bpy`, C) |

En ligne, les messages passent par le relais. Si le créateur s'en va, le relais nomme un autre joueur, qui reprend la partie. Si le relais ne répond pas, le jeu se connecte en direct avec PeerJS.

Pour refaire une carte : `pip install bpy opencv-python-headless`, lier `/tmp/t/tex` à `jeu/tex`, compiler `outils/cuire.c` vers `/tmp/t/cuire`, puis dans `outils/` : `python3 accessoires.py` et `python3 cartes.py manoir`. Les cartes 6 à 15 sont dans `cartes2.py`, les cartes 1 contre 1 dans `cartes3.py`, leurs objets dans `accessoires2.py`. La géométrie est compressée (`.binz`, gzip).

Après une modification du jeu : `python3 outils/sw.py`, puis refaire le zip et l'APK.
Le fichier de signature de l'APK n'est pas dans le dépôt. Sans lui, une nouvelle version demande de désinstaller l'ancienne.

## Ressources libres utilisées

- Textures et ciels : [Poly Haven](https://polyhaven.com) et [ambientCG](https://ambientcg.com) (CC0) ; ballast, sol de forêt, papier peint et paille calculés par `outils/textures.py`
- Corps et vêtements de base des personnages : [MakeHuman](http://www.makehumancommunity.org) (CC0)
- Sons d'armes : Free Firearm Sound Library (CC0) ; bruits de pas : Fantozzi (CC0)
- Polices Saira et Saira Stencil One (licence OFL)
- [three.js](https://threejs.org) et [PeerJS](https://peerjs.com) (licence MIT)

## Application iPhone et iPad

`Breche.ipa` est fabriqué par `python3 ios/construire-ipa.py` (Python et Pillow, sans Mac). Après une modification de `jeu/`, augmenter `version` dans `ios/app.json` et relancer ce script. L'IPA n'est pas signé : Sideloadly ou AltStore le signe à l'installation. `ios/programme-ios` est `ios/Application.swift` compilé avec Xcode ; il ne change pas quand le jeu change.
