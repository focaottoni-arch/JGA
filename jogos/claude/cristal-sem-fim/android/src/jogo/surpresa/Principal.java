package jogo.surpresa;

import android.app.Activity;
import android.os.Bundle;
import android.view.View;
import android.view.WindowManager;
import android.webkit.ValueCallback;
import android.webkit.WebSettings;
import android.webkit.WebView;

/** Abre o jogo, que vai inteiro dentro do APK. Não pede internet nem permissão. */
public class Principal extends Activity {
    private WebView tela;

    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        tela = new WebView(this);
        WebSettings s = tela.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setAllowFileAccess(true); // a página fica em file:///android_asset
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setTextZoom(100);
        setContentView(tela);
        tela.loadUrl("file:///android_asset/index.html");
    }

    @Override public void onWindowFocusChanged(boolean foco) {
        super.onWindowFocusChanged(foco);
        if (foco) tela.setSystemUiVisibility(View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY | View.SYSTEM_UI_FLAG_FULLSCREEN
            | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION | View.SYSTEM_UI_FLAG_LAYOUT_STABLE
            | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION);
    }

    @Override protected void onPause() { super.onPause(); tela.evaluateJavascript("pausaAuto()", null); tela.onPause(); }
    @Override protected void onResume() { super.onResume(); tela.onResume(); }
    @Override protected void onDestroy() { tela.destroy(); super.onDestroy(); }
    @Override public void onBackPressed() { 
        // na abertura o jogo responde "false": aí o botão voltar fecha o aplicativo
        tela.evaluateJavascript("voltarAndroid()", new ValueCallback<String>() {
            @Override public void onReceiveValue(String r) { if ("false".equals(r)) finish(); }
        });
    }
}
