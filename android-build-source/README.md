# Mordgrund RC4 Android test source

This branch contains the exact Library RC4 Android source ZIP, split into binary parts. Reassemble with `cat android-build-source/part-* > rc4.zip`. SHA-256: `6b18e1d650a43d545930e8e8074c64a7090862d6e4dd039ef239c46b78a46ee9`.

CI produces a debug-signed APK with ID `de.mordgrund.app.debug` and an unsigned AAB candidate with ID `de.mordgrund.app`. Proposed versionCode 4, not verified against Play Console. Verify highest version code and sign with the existing upload key before any Play upload. No production release or deployment is configured.
