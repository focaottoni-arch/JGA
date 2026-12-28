#!/usr/bin/env bash
# Monta o APK. Precisa de JDK e, no Ubuntu: aapt apksigner zipalign dalvik-exchange libandroid-23-java
# Uso: CHAVE=/caminho/chave.jks SENHA=... android/montar.sh saida.apk
# A chave de assinatura nunca deve entrar no repositório.
set -euo pipefail
: "${CHAVE:?defina CHAVE}" "${SENHA:?defina SENHA}"
export SENHA
saida=$(realpath -m "${1:-cao-de-caca.apk}"); aqui=$(cd "$(dirname "$0")" && pwd); raiz=$(dirname "$aqui")
jar=${ANDROID_JAR:-/usr/lib/android-sdk/platforms/android-23/android.jar}
t=$(mktemp -d); trap 'rm -rf "$t"' EXIT
mkdir -p "$t/assets" "$t/cls"; cp -r "$raiz/index.html" "$raiz/motor" "$raiz"/temporada-* "$raiz/fonte" "$t/assets/"; find "$t/assets" -name '*.md' -delete
# A android.jar 23 não conhece RenderProcessGoneDetail (Android 8): um molde vazio só para compilar, que não entra no APK
mkdir -p "$t/molde/android/webkit" "$t/moldec"; echo 'package android.webkit; public abstract class RenderProcessGoneDetail { }' > "$t/molde/android/webkit/RenderProcessGoneDetail.java"
javac -nowarn -source 8 -target 8 -encoding UTF-8 -bootclasspath "$jar" -d "$t/moldec" "$t/molde/android/webkit/RenderProcessGoneDetail.java"
javac -nowarn -source 8 -target 8 -encoding UTF-8 -bootclasspath "$jar:$t/moldec" -d "$t/cls" "$aqui/src/jogo/surpresa/Principal.java"
dalvik-exchange --dex --min-sdk-version=24 --output="$t/classes.dex" "$t/cls"
aapt package -f -M "$aqui/AndroidManifest.xml" -S "$aqui/res" -A "$t/assets" -I "$jar" -F "$t/a.apk"
(cd "$t" && aapt add a.apk classes.dex)
zipalign -f -p 4 "$t/a.apk" "$t/b.apk"
apksigner sign --ks "$CHAVE" --ks-pass env:SENHA --v4-signing-enabled false --min-sdk-version 24 --out "$saida" "$t/b.apk"
apksigner verify "$saida" && echo "Pronto: $saida"
