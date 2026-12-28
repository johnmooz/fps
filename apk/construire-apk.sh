#!/bin/bash
# Fabrique Breche.apk (téléphone Android et casque Quest). Outils : aapt, dalvik-exchange, zipalign, apksigner, libandroid-23-java, un JDK.
# CLE : fichier de signature à garder d'une version à l'autre (jamais dans le dépôt).
set -e
cd "$(dirname "$0")";JAR=/usr/lib/android-sdk/platforms/android-23/android.jar;CLE="${CLE:-$HOME/cle-breche.jks}";SO=/tmp/apk-breche
rm -rf "$SO";mkdir -p "$SO/classes" "$SO/assets/jeu";cp -r ../jeu/. "$SO/assets/jeu/";rm -f "$SO/assets/jeu/sw.js" "$SO/assets/jeu/installer.html"
javac -encoding UTF-8 -nowarn -source 8 -target 8 -bootclasspath $JAR -d "$SO/classes" java/fr/jojo/breche/*.java 2>&1 | grep -v "warning\|JAVA_TOOL" || true
(cd "$SO/classes"&&dalvik-exchange --dex --min-sdk-version=24 --output="$SO/classes.dex" .)
aapt package -f -0 "" -M AndroidManifest.xml -S res -A "$SO/assets" -I $JAR -F "$SO/brut.apk"
(cd "$SO"&&aapt add brut.apk classes.dex>/dev/null);zipalign -f 4 "$SO/brut.apk" "$SO/aligne.apk"
[ -f "$CLE" ]||keytool -genkeypair -keystore "$CLE" -storepass jojo-breche -keypass jojo-breche -alias breche -keyalg RSA -keysize 2048 -validity 12000 -dname "CN=Breche"
apksigner sign --ks "$CLE" --ks-pass pass:jojo-breche --out ../Breche.apk "$SO/aligne.apk";rm -f ../Breche.apk.idsig
apksigner verify --print-certs --min-sdk-version 24 ../Breche.apk|head -2;ls -la ../Breche.apk
