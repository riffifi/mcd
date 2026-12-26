package prototype;

import java.util.regex.Pattern;

public final class PlaceLabel {
    private static final Pattern CITY=Pattern.compile("^(?:г\\.\\s*|г\\s+|город\\s+)",Pattern.CASE_INSENSITIVE|Pattern.UNICODE_CASE);
    private static String bare(String s){return CITY.matcher(s.trim()).replaceFirst("").trim();}
    public static String display(String label){
        String[] parts=label.split(",\\s*");
        if(parts.length<2)return label;
        String city=bare(parts[0]);
        int first=1;
        while(first<parts.length-1&&city.equalsIgnoreCase(bare(parts[first])))first++;
        if(first==1||city.isEmpty())return label;
        StringBuilder result=new StringBuilder(city);
        while(first<parts.length)result.append(", ").append(parts[first++]);
        return result.toString();
    }
}
