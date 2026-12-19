# Mordgrund Android test build

This branch is separate from main. The `android-build-source/part-*` files are ordered binary chunks of the reviewed source snapshot, SHA-256 a69fc0e3a4d2d1254ef27c209f2f19c281bc5e746b3ee7f8e442f3efe91feb67. Concatenate and unzip to obtain the editable Android Gradle project. The workflow validates the snapshot, checks the game source/assets and compiles an unsigned release bundle and a separate debug APK.

No Play Console upload or release signing happens in GitHub Actions. No private signing credentials are present. Test candidate: embedded Android WebView with bundled game assets, application ID de.mordgrund.app, versionCode 2 (verify highest uploaded version before release). Shop and advertising intentionally disabled for the technical test. Device-level checks and Play Console validation are required before closed testing.
