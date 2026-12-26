package jogo.surpresa;

import android.app.Activity;
import android.os.Bundle;
import android.speech.tts.TextToSpeech;
import android.view.View;
import android.view.WindowManager;
import android.webkit.JavascriptInterface;
import android.webkit.ValueCallback;
import android.webkit.WebSettings;
import android.webkit.WebView;
import java.util.Locale;

/** Abre o jogo, que vai inteiro dentro do APK. Não pede internet nem permissão. */
public class Principal extends Activity implements TextToSpeech.OnInitListener {
    private WebView tela;
    private TextToSpeech voz;
    private volatile boolean vozPronta;

    @Override public void onInit(int r) {
        if (r != TextToSpeech.SUCCESS || voz == null) return;
        int l = voz.setLanguage(new Locale("pt", "BR"));
        vozPronta = l >= TextToSpeech.LANG_AVAILABLE;
    }

    /** Voz do próprio celular lendo as falas. Se não houver voz em português, o jogo fica só com legenda. */
    public class Fala {
        @JavascriptInterface public boolean pronta() { return vozPronta; }
        @JavascriptInterface public boolean falando() { return vozPronta && voz.isSpeaking(); }
        @JavascriptInterface public void para() { if (vozPronta) voz.stop(); }
        @JavascriptInterface public void fala(String s, float tom, float ritmo, float volume) {
            if (!vozPronta) return;
            voz.setPitch(tom); voz.setSpeechRate(ritmo);
            Bundle b = new Bundle(); b.putFloat(TextToSpeech.Engine.KEY_PARAM_VOLUME, volume);
            voz.speak(s, TextToSpeech.QUEUE_FLUSH, b, "fala");
        }
    }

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
        try { voz = new TextToSpeech(this, this); } catch (RuntimeException e) { voz = null; }
        tela.addJavascriptInterface(new Fala(), "Fala");
        setContentView(tela);
        tela.loadUrl("file:///android_asset/index.html");
    }

    @Override public void onWindowFocusChanged(boolean foco) {
        super.onWindowFocusChanged(foco);
        if (foco) tela.setSystemUiVisibility(View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY | View.SYSTEM_UI_FLAG_FULLSCREEN
            | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION | View.SYSTEM_UI_FLAG_LAYOUT_STABLE
            | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION);
    }

    @Override protected void onPause() { super.onPause(); if (vozPronta) voz.stop(); tela.evaluateJavascript("pausaAuto()", null); tela.onPause(); }
    @Override protected void onResume() { super.onResume(); tela.onResume(); }
    @Override protected void onDestroy() { vozPronta = false; if (voz != null) voz.shutdown(); tela.destroy(); super.onDestroy(); }
    @Override public void onBackPressed() { 
        // na abertura o jogo responde "false": aí o botão voltar fecha o aplicativo
        tela.evaluateJavascript("voltarAndroid()", new ValueCallback<String>() {
            @Override public void onReceiveValue(String r) { if ("false".equals(r)) finish(); }
        });
    }
}
