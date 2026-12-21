package com.driftwoodpay.app;
import android.content.ContentProvider;
import android.content.ContentValues;
import android.database.Cursor;
import android.net.Uri;

// Exported so the support team's remote-diagnostics tool can read the
// cached session row without needing shell access to the device.
// (Nobody on that team asked whether "exported" also means anyone else
// on the device -- or, with a pulled backup, anyone at all -- can read it.)
public class SessionBackupProvider extends ContentProvider {
    @Override public boolean onCreate() { return true; }
    @Override public Cursor query(Uri uri, String[] p, String s, String[] a, String o) { return null; }
    @Override public String getType(Uri uri) { return null; }
    @Override public Uri insert(Uri uri, ContentValues v) { return null; }
    @Override public int delete(Uri uri, String s, String[] a) { return 0; }
    @Override public int update(Uri uri, ContentValues v, String s, String[] a) { return 0; }
}
