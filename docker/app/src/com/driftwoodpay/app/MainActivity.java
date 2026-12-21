package com.driftwoodpay.app;
import android.app.Activity;
import android.content.SharedPreferences;
import android.os.Bundle;

public class MainActivity extends Activity {
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);
        // Session token minted on login, cached locally so the app survives
        // a backend blip without forcing re-auth every launch.
        SharedPreferences prefs = getSharedPreferences("driftwoodpay_session", MODE_PRIVATE);
        SharedPreferences.Editor editor = prefs.edit();
        editor.putString("session_token", "sess_r0sewood_9f2c8e41b7");
        editor.putString("account_id", "acct-00231");
        editor.apply();
    }
}
