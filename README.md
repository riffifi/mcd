# Global RU UI experiment

An unofficial Android resource prototype. The Russian package identifier is unchanged. Its dedicated test signature prevents replacing an existing installation signed with a different key. Use an isolated test device or emulator. Do not uninstall a working app to test this build.

The five navigation destinations retain their existing Russian handlers. Icons come from the supplied global app. The home and menu headers, catalog card typography, prices and add control have been restyled. The two Speedee fonts use the Cyrillic coverage added by fonts.py. Remaining flows use the Russian screens. This is not a complete global client.

From a fresh worktree, point the scripts at the original workspace containing apktool.jar, the original APK, both decoded trees and the extended fonts in work/res/font.

```sh
python3 global_shell.py ../mcd
bash sign_shell.sh
PYTHONPATH=../mcd/.deps python3 check_shell.py ../mcd Global-RU-prototype.apk
```

The initial signed build passed APK signature, resource ID, layout structure, font and permission checks. All 64 DEX, library and assets entries matched the original Russian APK byte for byte. This does not prove that server authentication works with a different signature. No runtime or order tests were performed.
