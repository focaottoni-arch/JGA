# Surpresa GPT 02

Abra o APK para jogar offline no Android 10 ou mais recente. Para jogar no navegador, sirva a pasta com `python -m http.server 3000` e abra o endereço local. O jogo aceita a tela em pé e deitada. No celular, toque nas opções. No teclado, use Tab e Enter.

O projeto usa HTML5 e os arquivos de arte são locais. O roteiro contém spoilers e fica em `js/historia.js`.

Para gerar um APK, execute `android/build.sh /caminho/Surpresa-GPT-02.apk`. O script usa Java, ECJ, o android.jar da API 35 e as ferramentas Android indicadas por NEON_ANDROID_TOOLS. O keystore de teste fica fora da pasta do jogo ou pode ser fornecido com SURPRESA_KEYSTORE e SURPRESA_KEYSTORE_PASSWORD.

[Anotações](ANOTACOES.md)
