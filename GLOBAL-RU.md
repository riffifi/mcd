# Russian region experiment

The supplied global app 3.55.1 includes a Russian welcome illustration and 3,411 ru-RU strings. The source-built test added a selector before the global startup flow. It installed separately, displayed the selector and catalog and then stopped at a Google Play installation requirement. Native integration remains blocked. The original global app was left in place.

## Independent offline companion

The working test package is `ru.local.globaltest`, labelled McD RU · Справочник. It uses a separate Android activity and selected artwork and translations from the supplied global app. It does not contain global application code. The other countries button opens the installed global app. The Russia choice persists locally. A map action delegates coordinates to an external map app.

Run `bash global_companion.sh` after the Russian build has prepared the local input tree, adapted catalog and local signing key. The output is `McD-RU-Companion.apk`. This archive declares no Android permissions. The installed APK matched SHA-256 `0e2661734ebe09c03b023325f16e535506b81b9259f3f87fa62024461ddd4bb0`.

The catalog contains 2,013 non-deleted product records. Category membership and deduplication by name yield 528 distinct menu entries. All 1,007 non-deleted restaurants have coordinates and city labels. Four dated example prices come from observed menu cards at one location. There is no live pricing feed. Example prices are not quotes for other restaurants. The menu, country selection, cold start, restaurant list and a restaurant detail were checked on the phone. No online sign-in, ordering, QR or rewards services are connected.
