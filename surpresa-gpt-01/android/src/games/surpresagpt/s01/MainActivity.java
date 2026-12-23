package games.surpresagpt.s01;

import android.app.Activity;
import android.graphics.Color;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.view.WindowInsets;
import android.view.WindowInsetsController;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import java.io.IOException;

public final class MainActivity extends Activity {
    private static final String HOST = "surpresa-gpt.invalid";
    private WebView game;

    @Override
    public void onCreate(Bundle bundle) {
        super.onCreate(bundle);
        getWindow().getDecorView().setBackgroundColor(Color.rgb(10,16,22));
        if (Build.VERSION.SDK_INT >= 30) {
            getWindow().setDecorFitsSystemWindows(false);
            WindowInsetsController controller = getWindow().getInsetsController();
            if (controller != null) {
                controller.hide(WindowInsets.Type.systemBars());
                controller.setSystemBarsBehavior(WindowInsetsController.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE);
            }
        }
        game = new WebView(this);
        game.setBackgroundColor(Color.rgb(10,16,22));
        if (Build.VERSION.SDK_INT >= 30) {
            game.setOnApplyWindowInsetsListener((view, insets) -> {
                android.graphics.Insets cutout = insets.getInsets(WindowInsets.Type.displayCutout());
                view.setPadding(cutout.left, cutout.top, cutout.right, cutout.bottom);
                return insets;
            });
        }
        setContentView(game);
        game.getSettings().setJavaScriptEnabled(true);
        game.getSettings().setDomStorageEnabled(true);
        game.getSettings().setAllowFileAccess(false);
        game.getSettings().setAllowContentAccess(false);
        game.setWebViewClient(new WebViewClient() {
            @Override
            public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest request) {
                return !isGameUrl(request.getUrl());
            }

            @Override
            public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest request) {
                Uri url = request.getUrl();
                if (!isGameUrl(url)) return blocked();
                String path = url.getPath();
                if (path == null) return blocked();
                String mime;
                switch (path) {
                    case "/index.html": mime = "text/html"; break;
                    case "/style.css": mime = "text/css"; break;
                    case "/game.js": mime = "application/javascript"; break;
                    default:
                        if (!path.matches("/arte/(aki|papel|rubra|veu)-(idle|attack|guard)\\.png")) return blocked();
                        mime = "image/png";
                        break;
                }
                try {
                    return new WebResourceResponse(mime, mime.equals("image/png") ? null : "UTF-8", getAssets().open("game"+path));
                } catch (IOException missing) {
                    return blocked();
                }
            }
        });
        game.loadUrl("https://" + HOST + "/index.html");
    }

    private static boolean isGameUrl(Uri url) {
        return "https".equals(url.getScheme()) && HOST.equals(url.getHost());
    }

    private static WebResourceResponse blocked() {
        return new WebResourceResponse("text/plain", "UTF-8", 404, "Not found",
            java.util.Collections.emptyMap(), new java.io.ByteArrayInputStream(new byte[0]));
    }

    @Override
    protected void onPause() {
        if (game != null) {
            game.evaluateJavascript("if (typeof mode !== 'undefined' && mode === 'fight') pause()", null);
            game.onPause();
        }
        super.onPause();
    }

    @Override
    protected void onResume() {
        super.onResume();
        if (game != null) game.onResume();
    }

    @Override
    protected void onDestroy() {
        if (game != null) {
            setContentView(new android.view.View(this));
            game.destroy();
            game = null;
        }
        super.onDestroy();
    }
}
