# Global RU UI experiment

An unofficial Android resource prototype. The Russian package identifier is unchanged. Its dedicated test signature prevents replacing an existing installation signed with a different key. Use an isolated test device or emulator. Do not uninstall a working app to test this build.

The five navigation destinations retain their existing Russian handlers. Icons come from the supplied global app. The home and menu headers, catalog card typography, prices and add control have been restyled. The two Speedee fonts use the Cyrillic coverage added by fonts.py. Remaining flows use the Russian screens. This is not a complete global client.

From a fresh worktree, point the scripts at the original workspace containing apktool.jar, the original APK, both decoded trees and the extended fonts in work/res/font.

```sh
python3 global_shell.py ../mcd
python3 dashboard.py ../mcd
bash sign_shell.sh
PYTHONPATH=../mcd/.deps python3 check_shell.py ../mcd Global-RU-prototype.apk
```

The initial signed build passed APK signature, resource ID, layout structure, font and permission checks. All 64 DEX, library and assets entries matched the original Russian APK byte for byte. This does not prove that server authentication works with a different signature.
## Device check

The clean install of version 15.2.0 (143212) succeeded. Android reported a 692 ms cold activity launch and the sign-in screen rendered. Activity launch time does not measure network readiness. The installed APK matched SHA-256 `94067da59992a57a88d9d774de35e4f3fe28c63873daeee78c062d46bcd14457`. Sign-in, navigation, catalog and ordering remain unverified.

## Dashboard iteration

The home app bar now includes a scrolling greeting with a menu action and two shortcuts. A separate UI-only DEX applies the global icon set after navigation state updates. The Russian fragment classes, click handlers and all four original DEX files remain unchanged. The five tabs still correspond to Russian destinations.

The updated signed APK matched the installed SHA-256 `8398aa6f20a388c30bb718a092693a462669578ec0d908d7bbf5c1f97b8f5448`. Device checks covered the home panel, scrolling, the menu action, offers and nearby shortcuts, active navigation icons and restaurant catalog rows with ruble prices. The menu action was checked on the first dashboard build. The final build also showed the revised product cards and both shortcuts navigated to their expected tabs.

The dashboard is a custom adaptation. Lower feed modules, promotions, account, restaurant selection, product detail and transaction flows still largely use Russian layouts. Live product photography includes Russian packaging. No transaction was attempted. Loading restaurant data does not establish that all backend services work with the test signature.

## Product and interaction pass

The dashboard build also runs product_shell.py. The Russian product sheet now uses a centered image above the title, larger description text, a gold order action and larger quantity controls. Search has a separate rounded field and a clear target anchored at the end. The order-method chooser uses global restaurant and scooter artwork. Dashboard actions use native ripple and scale feedback. Scale animations follow Android's animator preference. The navigation adapter caches the bar and tabs until detached.

For device timing use `ANDROID_SERIAL=<serial> bash frame_report.sh`. This reports cumulative frames since process start. Use the same sequence, refresh rate and device for comparisons. A short run that includes launch is not comparable to a long idle session.

Device checks during development covered opening a product from the menu, rendered price and availability, returning to the catalog, entering text in search, clearing with the right-edge control and canceling search. The chooser displayed both global illustrations. An intermediate build still used the original Material button tint. The subsequent pass explicitly overrides the Material tint, updates the profile shortcuts and uses Speedee for offer headers. It preserves all offer conditions and user data.

The app contains Compose and Material code. The added layer uses platform views with the existing ConstraintLayout and Material components. It does not upgrade the original app's bundled framework or alter its obfuscated client classes.

The installed APK matched SHA-256 `c137b348e9946cbcee2aadd33e0a7d239341312eb4ca1fe617f96746f3a8cbdc`. Both chooser buttons rendered gold with dark labels. A 728-frame sample including startup reported 12 janky frames, median 6 ms, 95th percentile 9 ms and 99th percentile 40 ms. These measurements do not establish an improvement over previous versions. Profile and offer styling still need an on-device visual check. The remaining home feed, restaurant details and transaction layouts still need deeper adaptation.
