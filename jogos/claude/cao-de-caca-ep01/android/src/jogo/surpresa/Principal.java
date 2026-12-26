package jogo.surpresa;

import android.app.Activity;
import android.content.ComponentCallbacks2;
import android.os.Build;
import android.os.Bundle;
import android.os.SystemClock;
import android.view.View;
import android.view.WindowManager;
import android.webkit.RenderProcessGoneDetail;
import android.webkit.ValueCallback;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;

/** Abre o jogo, que vai inteiro dentro do APK. Não pede internet nem permissão. */
public class Principal extends Activity {
    private WebView tela;
    private long queda;

    /** O Android pode derrubar o desenhista da página por falta de memória. Em vez de o aplicativo fechar, a tela é refeita na mesma cena. */
    private class Vigia extends WebViewClient {
        public boolean onRenderProcessGone(WebView v, RenderProcessGoneDetail d) {
            if (v != tela) return true;
            long agora = SystemClock.elapsedRealtime();
            boolean denovo = queda > 0 && agora - queda < 90000;
            queda = agora;
            v.destroy();
            abre(denovo ? "#leve" : "#volta"); // caiu duas vezes seguidas: volta gastando ainda menos
            return true;
        }
    }

    private void abre(String modo) {
        tela = new WebView(this);
        WebSettings s = tela.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setAllowFileAccess(true); // a página fica em file:///android_asset
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setTextZoom(100);
        tela.setWebViewClient(new Vigia());
        if (Build.VERSION.SDK_INT >= 26) { // enquanto o jogo está aberto, a página vale tanto quanto o aplicativo na hora de o Android liberar memória
            try { WebView.class.getMethod("setRendererPriorityPolicy", int.class, boolean.class).invoke(tela, 2, true); } catch (Exception e) { /* aparelho sem esse ajuste */ }
        }
        setContentView(tela);
        imersa();
        tela.loadUrl("file:///android_asset/index.html" + modo);
    }

    private void imersa() {
        tela.setSystemUiVisibility(View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY | View.SYSTEM_UI_FLAG_FULLSCREEN
            | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION | View.SYSTEM_UI_FLAG_LAYOUT_STABLE
            | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION);
    }

    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        abre("");
    }

    @Override public void onWindowFocusChanged(boolean foco) { super.onWindowFocusChanged(foco); if (foco) imersa(); }

    /** O celular avisou que a memória está acabando: o jogo fecha as imagens que não estão em uso. */
    @Override public void onTrimMemory(int nivel) {
        super.onTrimMemory(nivel);
        if (nivel >= ComponentCallbacks2.TRIM_MEMORY_RUNNING_LOW) tela.evaluateJavascript("window.soltaImg&&soltaImg(1)", null);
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
