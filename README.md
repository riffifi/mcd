# Global RU

An **unofficial Android UI experiment** on the Russian client, version 15.2.0 (143212). It uses live Russian services and keeps the merchant, account, price, legal and order information from that client. McDonald’s and the Russian operator have not endorsed this build.

The fork uses the Russian package ID `com.apegroup.mcdonaldsrussia` with a separate test signing key. It shares that ID with the earlier mod. Android rejects an update over an installation signed with a different key. Use an isolated test device or emulator and keep your existing installation and data.

## What’s in this branch

| Area | Changes |
| --- | --- |
| Navigation | White chrome, a short arches animation, five native destinations with full-color active icons and matching outline states |
| Home and offers | Live greeting, calendar, loyalty card, reward reminders, offers, ordering tiles and scrolling feed |
| Menu | Order-method picker, section labels, product cards, customization controls and search with illustrated quick picks |
| Restaurants | Map controls, service and pickup artwork, restaurant information and a saved-places sheet |
| Account | Profile shortcuts, contact actions and an unofficial build notice alongside the original version and legal information |
| Cart and checkout | Original basket, quantities, totals, pickup, delivery, payment and error states with common type, spacing and button colors |

Search shortcuts fill the existing search field. Results, availability and prices still come from the Russian client. Saved restaurants are local to this installation and shared across logins. Tapping one fills map search. It does not submit the search or switch the order location. Deleting an entry requires confirmation.

The global app supplies the illustrations, icon pairs and Speedee fonts. Glyphs missing from Speedee come from the supplied Russian fonts. The older Russian McDonald’s app also supplies loyalty and QR artwork. Only recognized packaging photos and referral artwork receive a local visual treatment. Unrecognized server images, partner campaigns and merchant information can retain the operator’s branding.

## Build

Use Python 3.11 or newer, Cairo, a JDK with `javac` and `keytool`, OpenSSL and the Android SDK with platform 36 and Build Tools 36.0.0. Set `ANDROID_SDK_ROOT` if the SDK is outside `~/Android/Sdk`. Keep the three original APKs and apktool JAR together in a private directory. The expected filenames and hashes are in [input.sha256](input.sha256).

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 build_shell.py /path/to/inputs
```

The build checks input hashes and decodes resources without disassembling the client. It compiles a separate UI DEX, aligns, signs and verifies the APK. It writes `Global-RU-prototype.apk` only after verification passes. Use `--keep` to inspect generated resources. Delete the local `.shell-inputs` cache to force a fresh decode.

The first build generates a private `shell.jks` and `shell.pass`. Keep both private and backed up if you need compatible updates. A clean build with its own key produces a different APK hash.

Use [the verification notes](TESTING.md) for checks and remaining gaps. The repository also contains earlier mod tooling. Only `build_shell.py` and its dependencies build this fork. It excludes the developer menu, price simulations, loyalty simulations and client patches.
