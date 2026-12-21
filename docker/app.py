import os, sys, tarfile, io, time
sys.path.insert(0, "/opt")
from generate_flags import flag_for
from flask import Flask, request, jsonify, send_file, abort

CTF_SECRET = os.environ["CTF_SECRET"]
SESSION_TOKEN = "sess_r0sewood_9f2c8e41b7"
REFRESH_TOKEN = "refresh_8c1a0f3e9d2b4756"
ELEVATED_KEY = "elev_4a7c9e21b0d3f685"

app = Flask(__name__)

def build_backup_tar():
    buf = io.BytesIO()
    shared_prefs_xml = """<?xml version='1.0' encoding='utf-8' standalone='yes' ?>
<map>
    <string name="session_token">%s</string>
    <string name="account_id">acct-00231</string>
</map>
""" % SESSION_TOKEN
    with tarfile.open(fileobj=buf, mode="w") as tf:
        info = tarfile.TarInfo("apps/com.driftwoodpay.app/sp/driftwoodpay_session.xml")
        data = shared_prefs_xml.encode()
        info.size = len(data)
        info.mtime = int(time.time())
        tf.addfile(info, io.BytesIO(data))

        manifest_note = ("Provider com.driftwoodpay.app.sessionprovider is exported with "
                          "grantUriPermissions=true -- query it directly on a rooted pull, "
                          "or via the box's own /api/provider/<authority>/dump mirror of that "
                          "same content provider.").encode()
        info2 = tarfile.TarInfo("apps/com.driftwoodpay.app/_backup_manager/notes.txt")
        info2.size = len(manifest_note)
        info2.mtime = int(time.time())
        tf.addfile(info2, io.BytesIO(manifest_note))
    buf.seek(0)
    return buf

def require(header, value):
    if request.headers.get(header) != value:
        abort(401)

@app.get("/")
def index():
    return """<h1>DriftwoodPay</h1>
    <p><a href="/download/driftwoodpay.apk">Download the app</a></p>
    <p><a href="/backup/device-backup.tar">Support: pull a device backup (adb backup style)</a></p>"""

@app.get("/download/driftwoodpay.apk")
def download_apk():
    return send_file("/opt/driftwoodpay.apk", mimetype="application/vnd.android.package-archive")

@app.get("/backup/device-backup.tar")
def download_backup():
    return send_file(build_backup_tar(), mimetype="application/x-tar", download_name="device-backup.tar")

@app.get("/api/ping")
def ping():
    return jsonify(status="ok", flag_1=flag_for(1, CTF_SECRET))

@app.get("/api/session/whoami")
def whoami():
    require("X-Session-Token", SESSION_TOKEN)
    return jsonify(account_id="acct-00231", flag_2=flag_for(2, CTF_SECRET))

@app.get("/api/session/account")
def account():
    require("X-Session-Token", SESSION_TOKEN)
    return jsonify(account_id="acct-00231", owner="M. Delacroix", flag_3=flag_for(3, CTF_SECRET))

@app.get("/api/session/account/acct-00231/statements")
def statements():
    require("X-Session-Token", SESSION_TOKEN)
    return jsonify(statements=["2026-10", "2026-11"], flag_4=flag_for(4, CTF_SECRET))

@app.get("/api/session/account/acct-00231/support-notes")
def support_notes():
    require("X-Session-Token", SESSION_TOKEN)
    return jsonify(note="See the backup manager notes for the provider authority name.",
                    flag_5=flag_for(5, CTF_SECRET))

@app.get("/api/provider/<authority>/dump")
def provider_dump(authority):
    if authority != "com.driftwoodpay.app.sessionprovider":
        abort(404)
    return jsonify(refresh_token=REFRESH_TOKEN, flag_6=flag_for(6, CTF_SECRET))

@app.post("/api/session/refresh")
def refresh():
    data = request.get_json(silent=True) or {}
    if data.get("refresh_token") != REFRESH_TOKEN:
        abort(401)
    return jsonify(elevated_key=ELEVATED_KEY, flag_7=flag_for(7, CTF_SECRET))

@app.get("/api/elevated/accounts")
def elevated_accounts():
    require("X-Elevated-Key", ELEVATED_KEY)
    return jsonify(accounts=["acct-00231", "acct-00980", "acct-01523"], flag_8=flag_for(8, CTF_SECRET))

@app.get("/api/elevated/export")
def elevated_export():
    require("X-Elevated-Key", ELEVATED_KEY)
    return jsonify(export="full-ledger-2026.csv", flag_9=flag_for(9, CTF_SECRET))

@app.post("/api/elevated/admin/confirm")
def elevated_confirm():
    require("X-Elevated-Key", ELEVATED_KEY)
    data = request.get_json(silent=True) or {}
    if data.get("account_id") != "acct-00231":
        abort(403)
    return jsonify(root_flag=flag_for(10, CTF_SECRET))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
