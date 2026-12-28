package jogo.surpresa;

import android.app.Activity;
import android.content.ComponentCallbacks2;
import android.content.Context;
import android.hardware.input.InputManager;
import android.os.Build;
import android.os.Bundle;
import android.os.SystemClock;
import android.os.Vibrator;
import android.view.InputDevice;
import android.view.KeyEvent;
import android.view.MotionEvent;
import android.view.View;
import android.view.WindowManager;
import android.webkit.JavascriptInterface;
import android.webkit.RenderProcessGoneDetail;
import android.webkit.ValueCallback;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;

import java.util.HashMap;
import java.util.Locale;
import java.util.Map;

/** Abre o jogo, que vai inteiro dentro do APK. Não pede internet nem permissão. */
public class Principal extends Activity {
    private WebView tela;
    private long queda;

    /** O Android pode derrubar o desenhista da página por falta de memória. Em vez de o aplicativo fechar, a tela é refeita na mesma cena. */
    private class Vigia extends WebViewClient {
        @Override public void onPageFinished(WebView v, String url) { if (v == tela) ligaTodos(); } // controles que já estavam conectados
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

    // ---- controles físicos ----
    // A Gamepad API não é garantida dentro de um WebView. Aqui o Android lê o controle e entrega ao jogo (window.padNativo, em motor/controles.js)
    // sempre no mesmo formato: 17 botões na ordem padrão e os eixos. O jogo é que decide o que cada botão faz.
    private final Map<Integer, String> controles = new HashMap<Integer, String>(); // id do aparelho -> último movimento enviado
    private final Map<Integer, String> fila = new HashMap<Integer, String>();      // movimentos esperando o próximo envio
    private boolean enviando;
    private int ultimo = -1;

    private final InputManager.InputDeviceListener vigiaControles = new InputManager.InputDeviceListener() {
        @Override public void onInputDeviceAdded(int id) { liga(id); }
        @Override public void onInputDeviceChanged(int id) { if (!controles.containsKey(id)) liga(id); }
        @Override public void onInputDeviceRemoved(int id) {
            if (controles.remove(id) == null) return;
            fila.remove(id);
            js("window.padNativo&&padNativo('sai'," + id + ")");
        }
    };

    private final Runnable envia = new Runnable() {
        @Override public void run() {
            enviando = false;
            for (Map.Entry<Integer, String> e : fila.entrySet()) js("window.padNativo&&padNativo('e'," + e.getKey() + "," + e.getValue() + ")");
            fila.clear();
        }
    };

    private void js(String s) { if (tela != null) tela.evaluateJavascript(s, null); }

    private static boolean ehControle(InputDevice d) {
        if (d == null || d.isVirtual()) return false;
        int f = d.getSources();
        return (f & InputDevice.SOURCE_GAMEPAD) == InputDevice.SOURCE_GAMEPAD || (f & InputDevice.SOURCE_JOYSTICK) == InputDevice.SOURCE_JOYSTICK;
    }

    private boolean liga(int id) {
        if (controles.containsKey(id)) return true;
        InputDevice d = InputDevice.getDevice(id);
        if (!ehControle(d)) return false;
        controles.put(id, "");
        String nome = d.getName() == null ? "" : d.getName().replaceAll("[^A-Za-z0-9 ()/._-]", "");
        js("window.padNativo&&padNativo('liga'," + id + ",'" + nome + "'," + d.getVendorId() + "," + d.getProductId() + ")");
        return true;
    }

    private void ligaTodos() {
        controles.clear();
        fila.clear();
        for (int id : InputDevice.getDeviceIds()) liga(id);
    }

    /** Número do botão na ordem padrão, ou -1. BUTTON_1 a BUTTON_12 são os controles genéricos, sem mapa próprio no Android. */
    private static int botao(int c) {
        switch (c) {
            case KeyEvent.KEYCODE_BUTTON_A: case KeyEvent.KEYCODE_BUTTON_3: case KeyEvent.KEYCODE_DPAD_CENTER: return 0;
            case KeyEvent.KEYCODE_BUTTON_B: case KeyEvent.KEYCODE_BUTTON_2: return 1;
            case KeyEvent.KEYCODE_BUTTON_X: case KeyEvent.KEYCODE_BUTTON_4: return 2;
            case KeyEvent.KEYCODE_BUTTON_Y: case KeyEvent.KEYCODE_BUTTON_1: return 3;
            case KeyEvent.KEYCODE_BUTTON_L1: case KeyEvent.KEYCODE_BUTTON_5: return 4;
            case KeyEvent.KEYCODE_BUTTON_R1: case KeyEvent.KEYCODE_BUTTON_6: return 5;
            case KeyEvent.KEYCODE_BUTTON_L2: case KeyEvent.KEYCODE_BUTTON_7: return 6;
            case KeyEvent.KEYCODE_BUTTON_R2: case KeyEvent.KEYCODE_BUTTON_8: return 7;
            case KeyEvent.KEYCODE_BUTTON_SELECT: case KeyEvent.KEYCODE_BUTTON_9: return 8;
            case KeyEvent.KEYCODE_BUTTON_START: case KeyEvent.KEYCODE_BUTTON_10: case KeyEvent.KEYCODE_MENU: return 9;
            case KeyEvent.KEYCODE_BUTTON_THUMBL: case KeyEvent.KEYCODE_BUTTON_11: return 10;
            case KeyEvent.KEYCODE_BUTTON_THUMBR: case KeyEvent.KEYCODE_BUTTON_12: return 11;
            case KeyEvent.KEYCODE_DPAD_UP: return 12;
            case KeyEvent.KEYCODE_DPAD_DOWN: return 13;
            case KeyEvent.KEYCODE_DPAD_LEFT: return 14;
            case KeyEvent.KEYCODE_DPAD_RIGHT: return 15;
            case KeyEvent.KEYCODE_BACK: return 1; // alguns controles mandam B como "voltar"
            default: return -1;
        }
    }

    @Override public boolean dispatchKeyEvent(KeyEvent e) {
        int b = botao(e.getKeyCode());
        InputDevice d = b < 0 ? null : e.getDevice();
        if (d == null || !ehControle(d) || !liga(d.getId())) return super.dispatchKeyEvent(e);
        ultimo = d.getId();
        if (e.getRepeatCount() == 0 && (e.getAction() == KeyEvent.ACTION_DOWN || e.getAction() == KeyEvent.ACTION_UP))
            js("window.padNativo&&padNativo('b'," + ultimo + "," + b + "," + (e.getAction() == KeyEvent.ACTION_DOWN ? 1 : 0) + ")");
        return true; // consumido aqui: não chega de novo pela página nem vira "voltar"
    }

    private static boolean tem(InputDevice d, int eixo) { return d.getMotionRange(eixo) != null; }

    private static float gatilho(InputDevice d, MotionEvent e, int eixo) { // de 0 a 1, mesmo quando o repouso é -1
        InputDevice.MotionRange r = d.getMotionRange(eixo);
        if (r == null || r.getRange() <= 0) return 0;
        return (e.getAxisValue(eixo) - r.getMin()) / r.getRange();
    }

    @Override public boolean dispatchGenericMotionEvent(MotionEvent e) {
        InputDevice d = e.getDevice();
        if (d == null || (e.getSource() & InputDevice.SOURCE_JOYSTICK) != InputDevice.SOURCE_JOYSTICK || e.getActionMasked() != MotionEvent.ACTION_MOVE || !liga(d.getId())) return super.dispatchGenericMotionEvent(e);
        ultimo = d.getId();
        boolean l = tem(d, MotionEvent.AXIS_LTRIGGER), f = tem(d, MotionEvent.AXIS_BRAKE), rx = tem(d, MotionEvent.AXIS_RX) && tem(d, MotionEvent.AXIS_RY);
        boolean sony = d.getVendorId() == 0x054c;
        float x2, y2, g1, g2;
        if (l || f || !rx || sony) { x2 = e.getAxisValue(MotionEvent.AXIS_Z); y2 = e.getAxisValue(MotionEvent.AXIS_RZ); } else { x2 = e.getAxisValue(MotionEvent.AXIS_RX); y2 = e.getAxisValue(MotionEvent.AXIS_RY); }
        if (l) { g1 = gatilho(d, e, MotionEvent.AXIS_LTRIGGER); g2 = gatilho(d, e, MotionEvent.AXIS_RTRIGGER); }
        else if (f) { g1 = gatilho(d, e, MotionEvent.AXIS_BRAKE); g2 = gatilho(d, e, MotionEvent.AXIS_GAS); }
        else if (rx && sony) { g1 = gatilho(d, e, MotionEvent.AXIS_RX); g2 = gatilho(d, e, MotionEvent.AXIS_RY); }
        else if (rx) { g1 = gatilho(d, e, MotionEvent.AXIS_Z); g2 = gatilho(d, e, MotionEvent.AXIS_RZ); }
        else g1 = g2 = 0;
        String v = String.format(Locale.US, "%.2f,%.2f,%.2f,%.2f,%.2f,%.2f,%.0f,%.0f", e.getAxisValue(MotionEvent.AXIS_X), e.getAxisValue(MotionEvent.AXIS_Y), x2, y2, g1, g2,
            e.getAxisValue(MotionEvent.AXIS_HAT_X), e.getAxisValue(MotionEvent.AXIS_HAT_Y));
        if (v.equals(controles.get(d.getId()))) return true;
        controles.put(d.getId(), v);
        fila.put(d.getId(), v);
        if (!enviando) { enviando = true; tela.postOnAnimation(envia); } // no máximo um envio por quadro
        return true;
    }

    /** Vibração, chamada pelo jogo. Só treme o controle, nunca o celular. */
    private class Ponte {
        @JavascriptInterface public void vibra(int ms, int forca) {
            try {
                InputDevice d = InputDevice.getDevice(ultimo);
                Vibrator v = d == null ? null : d.getVibrator();
                if (v != null && v.hasVibrator()) v.vibrate(Math.max(10, Math.min(ms, 600)));
            } catch (Exception e) { /* controle sem motor */ }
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
        tela.addJavascriptInterface(new Ponte(), "Ponte");
        setContentView(tela);
        tela.setFocusable(true);
        tela.setFocusableInTouchMode(true);
        tela.requestFocus(); // para o teclado físico chegar à página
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
        ((InputManager) getSystemService(Context.INPUT_SERVICE)).registerInputDeviceListener(vigiaControles, null);
    }

    @Override public void onWindowFocusChanged(boolean foco) { super.onWindowFocusChanged(foco); if (foco) imersa(); }

    /** O celular avisou que a memória está acabando: o jogo fecha as imagens que não estão em uso. */
    @Override public void onTrimMemory(int nivel) {
        super.onTrimMemory(nivel);
        if (nivel >= ComponentCallbacks2.TRIM_MEMORY_RUNNING_LOW) tela.evaluateJavascript("window.soltaImg&&soltaImg(1)", null);
    }

    @Override protected void onPause() { super.onPause(); tela.evaluateJavascript("pausaAuto()", null); tela.onPause(); }
    @Override protected void onResume() { super.onResume(); tela.onResume(); }
    @Override protected void onDestroy() { ((InputManager) getSystemService(Context.INPUT_SERVICE)).unregisterInputDeviceListener(vigiaControles); tela.destroy(); super.onDestroy(); }
    @Override public void onBackPressed() { 
        // na abertura o jogo responde "false": aí o botão voltar fecha o aplicativo
        tela.evaluateJavascript("voltarAndroid()", new ValueCallback<String>() {
            @Override public void onReceiveValue(String r) { if ("false".equals(r)) finish(); }
        });
    }
}
