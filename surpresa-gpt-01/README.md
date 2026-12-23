# Surpresa GPT 01

Abra o APK ou sirva esta pasta com `python -m http.server 8000` e abra o endereço local. A capa preserva a surpresa. O jogo aceita a tela em pé e deitada.

O script `android/build.sh` cria o APK. Ele usa ECJ, Java, o android.jar da API 35 e as ferramentas de build Android indicadas por NEON_ANDROID_TOOLS. A chave local é criada no primeiro build, ou pode ser fornecida por SURPRESA_KEYSTORE e SURPRESA_KEYSTORE_PASSWORD. Os recursos são locais e o APK roda offline.

[Anotações](ANOTACOES.md)
