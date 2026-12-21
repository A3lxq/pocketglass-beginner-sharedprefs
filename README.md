# Pocketglass -- DriftwoodPay (Shared Prefs)

![banner](banner.jpeg)

**Difficulty: Beginner tier.** Second box of **Pocketglass**.
DriftwoodPay now caches its session token in plaintext `SharedPreferences`,
and ships an exported `ContentProvider` (`grantUriPermissions=true`) meant
for a support team's remote-diagnostics tool. No emulator needed -- pull
the box's own simulated device backup (same shape as `adb backup`/a rooted
`/data/data` pull), read the cached session token straight out of the XML,
and use it against the real backend. 10 real flags, no decoys.
