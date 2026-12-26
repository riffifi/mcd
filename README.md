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

## Restaurant, rewards and cart pass

The installed signed prototype matched SHA-256 `3b69c826af6d9327a8e90f3d9847da8f3beb2c3c0cf2e4a99f3088dd63f7afe4`. The verifier compares all 35 changed layout structures with their original bindings, accounting for the two added presentation views and the calendar header subclass. It checks 13 vector replacements, the original code and native libraries, all packaged assets, resource IDs and permissions. It compares declared action flags and text bindings in cart, checkout and loyalty layouts. These checks cover static resources, not runtime order submission.

The order panel now asks «Что закажем?» so the original personalized greeting appears once. The app launched and the phone displayed the rewards catalog. Live restaurant photography still shows operator packaging. The calendar header, service artwork, cart and checkout have not all been inspected on the device. No account changes, payments or orders were performed.

## Local restaurant favorites

Use «В избранное» in a restaurant header and the star beside the map search field to browse saved places. Selecting «Найти» fills the original search field with the saved address. It does not select a restaurant or change the order location. Saved labels use the city and address shown by the Russian client. These are device-local, shared across logins on that installation, and removable from the list. They do not sync to an account.

The installed build matched SHA-256 `90fd66e8a776f0dc84409f681f98c9c06a974b64d7079b83d96fc6b25ccdb9f0`. The map view hierarchy exposed the original search field and one «Избранные рестораны» control. The verifier checked 36 modified layouts. Run `python3 tests/saved_places.py` for synthetic address key and toggle checks. Full tap-through of saving a real restaurant and reopening it from the list remains unverified.

## Customization and saved list pass

The original star control opened the saved list on the phone. A repeated city prefix appeared in the restaurant labels. The new formatting strips repeated city prefixes from display and search strings only. The stored keys and addresses remain untouched. The list shows the global star alongside each entry. The detail action listens for deletions from the list while the restaurant remains open.

Customization rows, size states, add-on prices and cart quantity controls now use the fork typography and colors. The signed update installed with SHA-256 `4c3b97ad7f6bcdc4b5d14dbeb83785dec79d48ad1ff1bab68f4aa93ef2321e11`. The verifier checked 44 modified layouts and preserved choice-selector references. The phone exposed the map search and favorites control after updating. Visual verification of the corrected list and editing a live cart remain outstanding. No restaurant selection or order change was made during this check.

Run the formatting regression tests with

```sh
javac -d .dashboard src/prototype/PlaceLabel.java tests/PlaceLabelTest.java
java -cp .dashboard PlaceLabelTest
python3 tests/saved_places.py
```
