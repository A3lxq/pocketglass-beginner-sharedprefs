# Case File 2: Shared Prefs

Support wanted a way to see a customer's cached session without asking
them to screen-share. Mobile built it as an exported ContentProvider so
the internal diagnostics tool could read it without shell access to the
device. Nobody scoped who else "exported" actually includes -- on a
pulled backup, that's anyone holding the file.
