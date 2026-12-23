#!/usr/bin/env bash
set -euo pipefail
android="$(cd "$(dirname "$0")" && pwd)"
game="$(dirname "$android")"
android_tools="${NEON_ANDROID_TOOLS:-$(dirname "$game")/scratch/android-tools}"
build_tools="$android_tools/android-15"
platform="$android_tools/android-35/android.jar"
output="${1:-$(dirname "$game")/Surpresa-GPT-01.apk}"
staging="$(mktemp -d)"
trap 'rm -rf "$staging"' EXIT
mkdir -p "$staging/assets/game" "$staging/classes"
cp "$game"/{index.html,style.css,game.js} "$staging/assets/game/"
cp -r "$game/arte" "$staging/assets/game/"
"$build_tools/aapt2" compile --dir "$android/res" -o "$staging/res.zip"
"$build_tools/aapt2" link -I "$platform" --manifest "$android/AndroidManifest.xml" -A "$staging/assets" -o "$staging/unsigned.apk" "$staging/res.zip"
java -jar "$android_tools/ecj.jar" -proc:none -source 8 -target 8 -classpath "$platform"   -d "$staging/classes" "$android/src/games/surpresagpt/s01/MainActivity.java"
(cd "$staging/classes" && zip -qr "$staging/classes.jar" .)
"$build_tools/d8" --lib "$platform" --min-api 29 --output "$staging" "$staging/classes.jar"
zip -qj "$staging/unsigned.apk" "$staging/classes.dex"
"$build_tools/zipalign" -f 4 "$staging/unsigned.apk" "$staging/aligned.apk"
keystore="${SURPRESA_KEYSTORE:-$android_tools/surpresa-gpt-debug.p12}"
export SURPRESA_KEYSTORE_PASSWORD="${SURPRESA_KEYSTORE_PASSWORD:-android}"
if [[ ! -f "$keystore" ]]; then
  keytool -genkeypair -keystore "$keystore" -storetype PKCS12 -storepass:env SURPRESA_KEYSTORE_PASSWORD \
    -alias surpresa-gpt-debug -dname 'CN=Surpresa GPT Local Build' -keyalg RSA -keysize 2048 -validity 10000
fi
"$build_tools/apksigner" sign --ks "$keystore" --ks-pass env:SURPRESA_KEYSTORE_PASSWORD \
  --v4-signing-enabled false --out "$output" "$staging/aligned.apk"
"$build_tools/apksigner" verify --verbose "$output"
