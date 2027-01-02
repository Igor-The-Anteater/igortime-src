package com.igortime.footballclub;

import android.annotation.SuppressLint;
import android.app.Activity;
import android.content.ActivityNotFoundException;
import android.content.ClipData;
import android.content.ClipboardManager;
import android.content.ContentValues;
import android.content.Intent;
import android.content.pm.ApplicationInfo;
import android.graphics.Color;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.Environment;
import android.os.SystemClock;
import android.provider.MediaStore;
import android.util.Base64;
import android.view.InputDevice;
import android.view.KeyEvent;
import android.view.View;
import android.view.WindowInsets;
import android.view.WindowInsetsController;
import android.view.WindowManager;
import android.webkit.JavascriptInterface;
import android.webkit.RenderProcessGoneDetail;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.Toast;
import android.window.OnBackInvokedDispatcher;

import java.io.ByteArrayInputStream;
import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.util.HashMap;
import java.util.Map;

/** Igor Football Club: il gioco sta tutto dentro l'app (cartella assets/gioco) e si apre anche senza rete. */
public class MainActivity extends Activity {
    /** Stesso indirizzo della versione web: server delle leghe, ponte e account lo riconoscono, e i link d'invito aprono la versione web. */
    static final String HOST = "igortime.com";
    static final String DIR = "/igor-football-club-app-v94-k4t8/";
    static final String START = "https://" + HOST + DIR + "index.html";
    private static final int PICK = 7;

    private WebView web;
    private ValueCallback<Uri[]> picker;
    private long lastBack;

    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        if (Build.VERSION.SDK_INT >= 30) getWindow().setDecorFitsSystemWindows(false);
        makeWeb();
        if (Build.VERSION.SDK_INT >= 33)
            getOnBackInvokedDispatcher().registerOnBackInvokedCallback(OnBackInvokedDispatcher.PRIORITY_DEFAULT, this::back);
    }

    @SuppressLint("SetJavaScriptEnabled")
    private void makeWeb() {
        WebView.setWebContentsDebuggingEnabled((getApplicationInfo().flags & ApplicationInfo.FLAG_DEBUGGABLE) != 0);
        web = new WebView(this);
        web.setBackgroundColor(Color.rgb(7, 22, 50));
        web.setOverScrollMode(View.OVER_SCROLL_NEVER);
        web.setHapticFeedbackEnabled(false);
        web.setOnLongClickListener(v -> true);
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setAllowFileAccess(false);
        s.setAllowContentAccess(false);
        s.setSupportZoom(false);
        s.setTextZoom(100);
        web.addJavascriptInterface(new Bridge(), "IgorAndroid");
        web.setWebViewClient(new Client());
        web.setWebChromeClient(new WebChromeClient() {
            @Override
            public boolean onShowFileChooser(WebView v, ValueCallback<Uri[]> cb, FileChooserParams p) {
                if (picker != null) picker.onReceiveValue(null);
                picker = cb;
                try {
                    // alcuni telefoni non conoscono .csv: si lascia scegliere qualunque file, il gioco controlla il contenuto
                    startActivityForResult(new Intent(Intent.ACTION_GET_CONTENT).addCategory(Intent.CATEGORY_OPENABLE).setType("*/*"), PICK);
                } catch (ActivityNotFoundException e) {
                    picker = null;
                    return false;
                }
                return true;
            }
        });
        setContentView(web);
        web.requestFocus();
        web.loadUrl(START);
    }

    /* ---------- file del gioco: dall'app, mai dalla rete ---------- */
    private static final Map<String, String> MIME = new HashMap<>();

    static {
        String[] m = {"html", "text/html", "js", "text/javascript", "css", "text/css", "svg", "image/svg+xml", "webp", "image/webp", "png", "image/png",
                "mp3", "audio/mpeg", "flac", "audio/flac", "json", "application/json"};
        for (int i = 0; i < m.length; i += 2) MIME.put(m[i], m[i + 1]);
    }

    private final class Client extends WebViewClient {
        @Override
        public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) {
            Uri u = r.getUrl();
            String p = u.getPath();
            if (!HOST.equals(u.getHost()) || p == null || !p.startsWith(DIR)) return null;
            // il gioco chiede l'ora al sito per sapere se c'è rete: questa domanda deve uscire davvero
            if ("HEAD".equals(r.getMethod())) return null;
            String f = p.substring(DIR.length());
            if (f.isEmpty()) f = "index.html";
            String type = MIME.get(f.substring(f.lastIndexOf('.') + 1));
            Map<String, String> h = new HashMap<>();
            h.put("Cache-Control", "no-cache");
            try {
                InputStream in = getAssets().open("gioco/" + f);
                boolean text = type != null && (type.startsWith("text/") || type.equals("application/json") || type.endsWith("xml"));
                return new WebResourceResponse(type == null ? "application/octet-stream" : type, text ? "utf-8" : null, 200, "OK", h, in);
            } catch (IOException e) {
                return new WebResourceResponse("text/plain", "utf-8", 404, "Not Found", h, new ByteArrayInputStream(new byte[0]));
            }
        }

        @Override
        public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) {
            Uri u = r.getUrl();
            if (HOST.equals(u.getHost()) && u.getPath() != null && u.getPath().startsWith(DIR)) return false;
            if (!r.isForMainFrame()) return false;
            open(u);
            return true;
        }

        @Override
        public boolean onRenderProcessGone(WebView v, RenderProcessGoneDetail d) {
            // il telefono ha chiuso la pagina per liberare memoria: si riparte dalla Home, i salvataggi restano
            if (v == web) {
                web.destroy();
                makeWeb();
            }
            return true;
        }
    }

    private void open(Uri u) {
        String s = u.getScheme();
        if (!"https".equals(s) && !"mailto".equals(s)) return;
        try {
            startActivity(new Intent(Intent.ACTION_VIEW, u));
        } catch (ActivityNotFoundException ignored) {
        }
    }

    @Override
    protected void onActivityResult(int code, int result, Intent data) {
        super.onActivityResult(code, result, data);
        if (code != PICK || picker == null) return;
        Uri u = result == RESULT_OK && data != null ? data.getData() : null;
        picker.onReceiveValue(u == null ? null : new Uri[]{u});
        picker = null;
    }

    /* ---------- quello che una pagina dentro un'app non sa fare da sola ---------- */
    private final class Bridge {
        @JavascriptInterface
        public void copy(String t) {
            runOnUiThread(() -> ((ClipboardManager) getSystemService(CLIPBOARD_SERVICE)).setPrimaryClip(ClipData.newPlainText("Igor Football Club", t)));
        }

        @JavascriptInterface
        public void link(String t) {
            runOnUiThread(() -> MainActivity.this.open(Uri.parse(t)));
        }

        @JavascriptInterface
        public void save(String name, String mime, String b64) {
            boolean ok;
            try {
                byte[] d = Base64.decode(b64, Base64.DEFAULT);
                String n = name.replaceAll("[^A-Za-z0-9._-]", "_");
                if (Build.VERSION.SDK_INT >= 29) {
                    ContentValues c = new ContentValues();
                    c.put(MediaStore.Downloads.DISPLAY_NAME, n);
                    c.put(MediaStore.Downloads.MIME_TYPE, mime);
                    Uri u = getContentResolver().insert(MediaStore.Downloads.EXTERNAL_CONTENT_URI, c);
                    try (OutputStream o = getContentResolver().openOutputStream(u)) {
                        o.write(d);
                    }
                } else {
                    // Android 8 e 9: cartella dell'app, così non serve il permesso di scrivere dappertutto
                    try (OutputStream o = new FileOutputStream(new File(getExternalFilesDir(Environment.DIRECTORY_DOWNLOADS), n))) {
                        o.write(d);
                    }
                }
                ok = true;
            } catch (Exception e) {
                ok = false;
            }
            int m = ok ? R.string.saved : R.string.not_saved;
            runOnUiThread(() -> Toast.makeText(MainActivity.this, m, Toast.LENGTH_SHORT).show());
        }
    }

    /* ---------- Indietro: una schermata indietro; dalla Home, due volte per uscire ---------- */
    private void back() {
        web.evaluateJavascript("window.igorBack?igorBack():history.length>1?(history.back(),'ok'):'esci'", r -> {
            if (!"\"esci\"".equals(r)) return;
            long n = SystemClock.elapsedRealtime();
            if (n - lastBack < 2500) {
                moveTaskToBack(true);
                lastBack = 0;
            } else {
                lastBack = n;
                Toast.makeText(this, R.string.again_to_exit, Toast.LENGTH_SHORT).show();
            }
        });
    }

    @SuppressLint("GestureBackNavigation")
    @Override
    public void onBackPressed() {
        back();
    }

    /** Su alcuni controller il tasto B arriva anche come "Indietro" del telefono: lo usa già il gioco. */
    @SuppressLint({"GestureBackNavigation", "RestrictedApi"})
    @Override
    public boolean dispatchKeyEvent(KeyEvent e) {
        if (e.getKeyCode() == KeyEvent.KEYCODE_BACK && (e.getSource() & InputDevice.SOURCE_GAMEPAD) == InputDevice.SOURCE_GAMEPAD) return true;
        return super.dispatchKeyEvent(e);
    }

    /* ---------- schermo intero, pausa ---------- */
    @SuppressWarnings("deprecation")
    private void full() {
        if (Build.VERSION.SDK_INT >= 30) {
            WindowInsetsController c = getWindow().getInsetsController();
            if (c != null) {
                c.setSystemBarsBehavior(WindowInsetsController.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE);
                c.hide(WindowInsets.Type.systemBars());
            }
        } else {
            getWindow().getDecorView().setSystemUiVisibility(View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY | View.SYSTEM_UI_FLAG_FULLSCREEN | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION
                    | View.SYSTEM_UI_FLAG_LAYOUT_STABLE | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION);
        }
    }

    @Override
    public void onWindowFocusChanged(boolean has) {
        super.onWindowFocusChanged(has);
        if (has) full();
    }

    @Override
    protected void onPause() {
        // prima la pausa della partita e del suono, poi si ferma la pagina
        web.evaluateJavascript("typeof bgOff94==='function'&&bgOff94()", r -> {
            if (isPaused) web.onPause();
        });
        isPaused = true;
        super.onPause();
    }

    private boolean isPaused;

    @Override
    protected void onResume() {
        super.onResume();
        isPaused = false;
        web.onResume();
        web.evaluateJavascript("typeof bgOn94==='function'&&bgOn94()", null);
        full();
    }

    @Override
    protected void onDestroy() {
        web.destroy();
        super.onDestroy();
    }
}
