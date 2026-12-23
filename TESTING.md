# Макдоналдс · Russian Android test build

McDonalds-RU-15.2.0-test.apk is an unofficial visual modification of the supplied Russian 15.2.0 APK. It retains com.apegroup.mcdonaldsrussia and uses a local test certificate. Install on Android 9 or newer in a test environment without the original app. Android will reject an in-place update over the publisher-signed version. Removing the original may erase local data.

The app still communicates with the current Russian operator. Its merchant identity, legal documents, network destinations, sign-in, order processing and payment code have been retained. Server content, browser pages and checkout can display the current operator’s branding. A different signing certificate can prevent some integrations from working. Avoid real orders, account credentials and payment details in this test build.

## Rebuild and verify

Run `bash build.sh` from this directory after preparing the local work tree, Java, Apktool and Android SDK Build Tools 36.0.0. Run `python3 verify.py` to compare the final APK with the original. Keep local.jks and local.pass private. Only the signed APK is needed for testing.

## Runtime checks

1. Check the launcher, cold start, first-run permissions, onboarding and the home screen.
2. Inspect the catalog, promotions, cart, pickup options, delivery address selector and map markers. Stop before submitting an order.
3. Inspect loyalty, help, profile, widget and notification artwork, including the dark theme.
4. Check dynamic banners separately from built-in content. Record any remaining branding with a screenshot and navigation steps.

## Menu and promotion wording

The shipped product, catalog and campaign data use adapted Russian names, including Биг Мак, Биг Тейсти, МакКомбо, Хэппи Мил and МакФест. These are display adaptations. Product composition and suppliers remain those of the current operator. Network updates may overwrite the packaged content. The three *-changes.json files list the text substitutions. Official terms and merchant names remain unchanged where required for identification.

The first phone launch showed an HMS Core dependency warning. No payment or referral was sent during testing.

## Global color palette

The final theme uses the supplied global app’s gold (#FFBC0D) for the primary accent and charcoal (#292929) for text. Red remains on the launcher, certain illustrations, promotional graphics and errors. The global and historical APKs supply artwork and reference copy. The current Russian APK supplies the underlying app.

For regeneration from the decoded reference directories use `bash regenerate.sh`. Keep the original names and vn index files alongside the scripts. Python dependencies include Pillow, CairoSVG and fontTools. The image sheets under inspection are intermediate work files and may show earlier colors.

## Typography

Both bundled global Speedee App faces have 392 mapped characters and no Russian alphabet. The custom fonts retain Speedee for its supported characters. Missing characters come from the older Russian app’s Aktiv Grotesk and then the current Russian typeface for symbols such as ₽. The build keeps original resource filenames for compatibility. The font preview uses sample text and illustrative prices.

## Images

Two dedicated referral image views now use local McDonald’s artwork as foregrounds. This keeps the referral controls intact and replaces the banner artwork, including the amount and dates baked into the remote image. The local design avoids hardcoding a reward or expiration. See the live terms for current details. General offer photos and menu images remain server-controlled. Original cup branding was visible in a coffee offer on the phone.

## Verification records

- final-build.log records signature checks, version, launcher and SHA-256.
- audit.txt compares the packaged resources, program files, fonts and bundled menu data with the supplied APKs.
- install.log and phone-check.txt record launch status and the installed APK checksum.
- inspection/final-vectors.jpg is an approximate contact sheet for inspecting paths. Android handles vector groups, clipping, tints and animations at runtime.
- The observed rotating winter promotion includes the current operator’s URL in the artwork. Network pictures and titles outside supported layouts can retain the original branding.

## Home card, navigation and QR artwork

The home loyalty card now uses a larger stacked wordmark. The five pairs of selected and unselected tab icons come from the global app. The loading and success GIFs are copied from the original Russian app and verified frame by frame. Only the artwork changed in this flow. No QR code is generated for testing. See inspection/navigation.png for an asset preview and inspection/gifs.png for the original comparison sheet.

## Launch animation

The Lottie composition uses 67 frames at 60 fps. Filled cubic shapes trace both arches through frame 52 without a clipping mask. The final size is 85% of the prior build's settled width. launch-preview.gif is a cropped preview of the artwork. Rendering the preview uses rlottie-python. The additional grayscale icon review is in inspection/extra-vectors.jpg and inspection/secondary.png.

## Presentation code

The home view places a short gold underline below the displayed name without storing it. The referral screen keeps its promo code and expiry, adapts the restaurant name and supplies an explicitly unofficial APK link. The original third DEX is reassembled with two calls in the referral screen state constructor. A separate DEX contains these UI helpers. The verification script compares the packaged files to the build outputs and checks all other original DEX files and native libraries byte for byte.

## Visible controls

The white app bar uses the global Golden Arches vector alone. The catalog uses dark icons on gold for the active mode. Dine-in and location details use the table, pickup, delivery, locker and night-window illustrations. The menu and loyalty buttons keep their original actions.

The live image carousel and product photos come from the operator and may contain branding. The display changes in the referral preview apply to its text and share link only. Always verify the promotion terms with the provider.

## Display names in 1.1.0

The build generates a Java matcher from the bundled Russian naming rules. Six Android layouts apply it when binding plain string titles on category chips, section headers, catalog cards, product headings, reward cards and offer cards. Styled text, photos, order models and checkout are outside this feature. The same product can therefore appear under the operator’s original name during checkout. The campaign partner and legal fields retain the operator’s identity.

The build runs tests against normalized titles from all three supplied Russian catalog data files and additional cases for Unicode spaces, repeated formatting, casing and URLs. The APK check verifies the six layouts and scans the three packaged JSON files for the old name outside partner and legal fields. These tests do not cover every server response.

## Offer and story titles in 1.1.1

Twelve additional layouts use the same title formatter, for 18 total. These include story previews, home categories, offer sections, promotion cards and product headings in offer details. The test corpus includes 4,813 cases. The installed build opened the offers tab and showed prices and validity dates. A live coffee promotion still displayed the operator’s cup graphics inside a photo. The carousel uses a single image without separate text fields for the offer. Replacing that image wholesale would also replace the advertised offer.

## Coffee offer artwork in 1.1.2

The offer card checks a small local sample of its own image against two known coffee photos. For matching compositions it draws red sleeves and the supplied global app arches on the cups. The offer text, price badges, dates and click targets remain in place. The matcher does not access the screen or transmit anything. Different crops, new campaigns and other layouts may still show the original images. The sample check is approximate and an incorrect match is possible.

## Installed v1.1.2 audit

The APK installed on the test phone matched SHA-256 `a435481fb1523aff2b8d970e0e0adfc35bdf1c44d31611c7f790860ae9a66cc9`. Opening a restaurant's details on the map showed a hash brown and coffee for breakfast, a steaming cup for McCafé, a counter for counter pickup and a table for table service. The map opened without changing permissions or choosing a new ordering location. The start tab showed МакКалендарь. The live winter promotion included a registration URL and branding in its image.

The compiled manifest comparison checks all entries in order. It ignores source line numbers, resolves the original scheme string to its literal value and handles two names for the same attribute ID in the Play splits declaration. The 43 permission declarations, 31 activities, 17 receivers, 15 services and 8 providers matched. This does not verify integrations that rely on the publisher certificate.

Account sign-in, live QR generation, payment and order submission were outside the device checks. Replacing the merchant name, partner identities or registration links would misidentify the operator or lead users away from the promotion.

## Clean rebuild comparison

From a fresh checkout with the supplied inputs, run `bash prepare.sh`. Verify the downloaded release against its published SHA-256 before comparing it with the independently signed test build.

```sh
python3 tests/compare_builds.py McDonalds-RU.apk McDonalds-RU-15.2.0-test.apk
```

The v1.1.2 comparison using source commit 8b611d9 found 6,071 byte-identical entries. Two fonts differed only in modification timestamps and checksum adjustments. The comparison excludes the three local signing entries and ZIP metadata. It accepts differently encoded still WebP images only when their dimensions and decoded RGBA pixels agree. This is a payload comparison, not a signature check. As a negative control, comparing v1.1.2 with v1.0.0 flagged 24 changed entries.

The packaged products and catalog had no matches for the Russian operator name pattern. In the campaign data, 7 occurrences in legal, 4 in info_legal and 2 in partner_name remain. This test does not evaluate images or future server content.

## Rewards and developer menu in 1.2.0

The eight VPN reminder containers are hidden. Network behavior and device VPN settings are unchanged. The rewards strip uses charcoal text and a contrasting count badge. The awards toolbar applies a dark tint to its original navigation button.

Long-press the arches on the home screen for the developer menu. The local demo shows the entered number on the signed-in home spending card and marks it as unspendable. Tap the demo card or long-press the arches again to restore the actual balance. Only the preview number is stored locally. The menu also tests display-name substitutions and displays build and screen information.

## Location in 1.2.1

The tested phone had Android location enabled and both coarse and fine permissions granted. The previous location repository used the Huawei fused client. Repeated failed location lookups were observed, but the SDK failure cause was not established.

The adapter in PlatformFix uses the system location manager when permission is already available. It tries fused location, then network and GPS where available, and retains the original provider path when registration fails. It accepts fixes up to two minutes old and uses a 12-second timeout for single requests. It stops continuous registration when LiveData becomes inactive. The duplicate filter retains a timestamp per observer. The adapter does not log coordinates, persist locations or request additional permissions. The existing app still receives the resulting locations.

The first development build repeatedly forwarded a cached fix during observer rebinding. It was stopped and replaced. On the release candidate the first five seconds produced eight deliveries. Entering the map brought the total to three continuous and seven single deliveries. After tapping the location control, two restaurant rows showed distance units and no location error was displayed. Geographic accuracy, a cold GPS fix outdoors and other device models remain unverified. The application label now explicitly identifies the mod.

## Product descriptions in 1.2.2

Plain text in the product detail description now uses the catalog display names. For two recognized bare addresses the description provides a link to the campaign or operator site. A confirmation dialog shows the full HTTPS destination before the browser opens. Existing styled text and the underlying JSON addresses are preserved.

Tests covered 36 bundled description and snippet references plus four nonmatching URL cases. Only the detail description widget was changed. On the phone, the winter combo description displayed Биг Мак and Зимнее МакКомбо. Tapping the campaign link showed the original address. Cancel dismissed the dialog. The winter combo photos still show original packaging. Two prize-results references outside the product detail widget remain in the campaign data.

## Fries cartons and seasoning names in 1.2.3

The shared product image and the customization choice image now draw the arches on recognized fries cartons. The mask is clipped on several overlapping burger layouts. The overlays are illustrative. Actual packaging may differ. New packaging, different crops, other widgets and labels embedded in the photographs may still show the original design. The seasoning display names omit the old slogan in four catalog records.

Run `bash tests/check_cartons.sh` with the JDK, Python and Pillow. The test fetches any missing public product photos from the catalog CDN and checks each SHA-256 before use. At four input sizes the Java matcher recognized 20 target photos and rejected 15 controls, for 140 passing checks. This tests identification rather than pixel-perfect placement. A winter combo visibly showed the arches on the phone during testing. The final installed APK hash was `b47462f625814cebdcfbf354ca4659fe87f1921ecb9b63ff37737587303ef133`.

## Packaging revision in 1.2.4

The circular overlays in 1.2.3 looked like stickers. The revised Android view draws red arches on shaded paper and gold arches on contoured red cartons. The matcher distinguishes additional burger overlaps. The photo checks now compare the exact expected shape for each target, with 140 checks across four sizes. On the phone, the winter Big Mac combo showed the red arches on white paper. Other compositions were checked for shape selection only. This does not change the promotional wording embedded in the photos or actual packaging.

## 1.3.0 test build

The launcher filter now lives on one of three aliases targeting the original main activity. Verification checks the alias attributes, default enablement and original filter, then compares the rest of the compiled manifests. The phone resolved LauncherClassic. The APK label was Макдоналдс, with #FFFFFF behind #FFBC0D arches. The signed APK installed on the test device matched SHA-256 `ece201befa1baea6c87f690873276733ffdff3ca85befb736aef13c2933b9c71`.

SearchTest covers original and displayed names, missing prices, the inclusive price limit and combined availability and combo filters. The price demo reads the raw local catalog, with no checkout integration. The first candidate launched on the device. The final update installed in the background. The final calendar layout, theme contrast, result refresh, launcher switching and demo taps still need visual device checks. Server photos can still contain operator branding. No sign-in, orders, payment or changes to device permissions were tested.

## 1.3.1 test build

The signed APK installed on the phone matched SHA-256 `9816a972a56140a9e0db2819267c8022845e02dd253de44896974718ce5f23cc`. The developer option opened a modal, read-only view over the real restaurant grid. Both visible product prices showed 1 ₽ after scrolling. The bottom banner stayed visible. Closing it restored 376 ₽ and 189 ₽ on those same cards. The dialog handles swipes by scrolling the list directly and does not forward taps to the underlying ordering controls. No order or payment was attempted.

SearchTest passed for aliases, inclusive price limits, missing prices and combining availability with combo filtering. The revised search controls and clear-icon alignment still need a visual check on the phone.

## 1.3.2 test build

The signed APK installed in the background matched SHA-256 `539da571794d443442b08ed64326ee1f8f1a0ed2b7609201c6ad792cce9a7feb`. TrialCartTest checked addition, combined quantities, removal, totals and empty state in a new session. TrialCart holds names and counts in memory. The demo window consumes touches directly and the cart panel has no checkout handler. It groups cards by displayed name and size. The cart controls and restyled bonus card have not been visually verified on the phone.

## 1.3.3 test build

The installed APK matched SHA-256 `7079f314bd49d778101c3dad5b5d602aa0413eed740d51b761716302c35f25d8` and MainActivity launched. The packaged layout audit checks both existing cart proceed controls and the checkout and retry buttons. It also confirms removal of the separate cart classes. The menu drawing override has no effect on product models or cart totals.

`python3 tests/price_mode.py` runs the actual guard classes against inert Android test doubles. It checks touch and click handling, state updates, reattachment, opening another payment view while blocked, and restoration of disabled and enabled states. No live payment or server-side cart change was attempted. This is a client-side UI restriction in this build, not a server restriction or a change to existing orders.

## 1.3.4 test build

The installed APK matched SHA-256 `8dae1098e4f86ffffc5790e4017fe295cfc4acd8ff337581625341a70735cb7f`. The compiled resource audit covers the menu header, details, extras, recommendations, cart rows and summary fields. The two existing cart quantity observers copy their summed counts to the UI without changing their return values. PriceMode tests with inert Android doubles checked 1 ₽ units, a three-unit row, missing counts, counts of 1, 3, 12 and 2, restoration and the existing checkout blocks.

The device installation ran in the background. The new totals have not been tested with a live cart. The sum uses top-level quantities. Options bundled inside a product are not extra units. A dash indicates no count yet. Fees, promotional images, historical orders, receipts and real transaction data are outside the preview. The drawing overrides do not change accessibility text or server filters.
