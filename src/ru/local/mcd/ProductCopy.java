package ru.local.mcd;

import java.util.regex.Matcher;
import java.util.regex.Pattern;

/** Only match the two standalone website references used by product details. */
public final class ProductCopy {
    static final Pattern REFERENCE = Pattern.compile(
        "(?iu)(?<![\\p{L}\\p{N}_])на[\\s\\p{Z}]+(?:сайт[\\s\\p{Z}]+(promo\\.vkusnoitochka\\.ru)|(vkusnoitochka\\.ru))(?=$|[\\s\\p{Z}]|[.,!;](?=$|[\\s\\p{Z}]))");
    public interface Output {
        void append(String text,String href);
    }
    public static void format(String input,Output output) {
        Matcher m=REFERENCE.matcher(input);
        int start=0;
        while(m.find()){
            output.append(input.substring(start,m.start()),null);
            boolean promo=m.group(1)!=null;
            output.append(promo?"на сайт акции ↗":"на сайте оператора ↗",
                promo?"https://promo.vkusnoitochka.ru/":"https://vkusnoitochka.ru/");
            start=m.end();
        }
        output.append(input.substring(start),null);
    }
}
