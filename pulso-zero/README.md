# Pulso Zero

Arcade de arena em pixel art, feito em HTML5 Canvas e empacotável para Android sem conexão com a internet. A versão 1.1 aceita jogar com a tela em pé ou deitada.

No celular, mova com o direcional. No teclado, use WASD ou setas. A nave mira e atira automaticamente. Espaço ativa o pulso que rebate disparos, X faz o impulso e P pausa.

Para abrir no navegador local, sirva esta pasta com `python -m http.server 8000`. Para montar um APK, execute `android/build.sh /caminho/Pulso-Zero.apk`. O script usa Java, ECJ (ecj.jar), o android.jar da API 35 e as ferramentas Android 35 no diretório indicado por NEON_ANDROID_TOOLS, nas subpastas android-35 e android-15. Informe uma chave com PULSO_KEYSTORE e a senha com PULSO_KEYSTORE_PASSWORD. O script cria uma chave local de teste, se necessário.

[Anotações](ANOTACOES.md)
