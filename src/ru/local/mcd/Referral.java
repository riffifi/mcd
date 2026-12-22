package ru.local.mcd;

import java.util.regex.Pattern;

/** Presentation-only replacements on the Compose referral screen. */
public final class Referral {
    private static final Pattern BRAND = Pattern.compile("(?iu)вкусно[\\s\\p{Z}\\p{Pd}−,]*и[\\s\\p{Z}]+точка");
    public static String reward(String text) {
        if (text == null || text.isEmpty()) return text;
        return BRAND.matcher(text).replaceAll("Макдоналдс")
                .replace("во «Макдоналдс»", "в «Макдоналдс»").replace("во Макдоналдс", "в Макдоналдс");
    }
    public static String download(String link) {
        return "Неофициальная сборка Макдоналдс для Android (APK)\n" +
            "https://github.com/riffifi/mcd/releases/latest/download/McDonalds-RU.apk";
    }
}
