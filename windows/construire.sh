#!/bin/sh
# Construit Breche_Windows.zip (Go installé). Depuis n'importe où : sh windows/construire.sh
set -e
cd "$(dirname "$0")"; rm -rf jeu sortie; mkdir -p jeu sortie/Breche
cp -r ../jeu/. jeu/; rm -f jeu/sw.js jeu/installer.html
python3 icone.py
GOOS=windows GOARCH=amd64 CGO_ENABLED=0 go build -trimpath -ldflags "-s -w -H=windowsgui" -o sortie/Breche/Breche.exe .
cp LISEZ-MOI.txt sortie/Breche/; rm -f ../Breche_Windows.zip
(cd sortie && zip -qr ../../Breche_Windows.zip Breche); rm -rf jeu sortie; ls -la ../Breche_Windows.zip
