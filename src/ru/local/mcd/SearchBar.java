package ru.local.mcd;

import android.content.Context;
import android.util.AttributeSet;
import android.widget.*;
import android.graphics.drawable.GradientDrawable;
import java.util.*;

public final class SearchBar extends HorizontalScrollView {
    private static volatile boolean server,available,combo;
    private static volatile int ceiling;
    private final LinearLayout strip;
    private static final Map<String,String> cache=Collections.synchronizedMap(
        new LinkedHashMap<String,String>() {
            protected boolean removeEldestEntry(Map.Entry<String,String> e){return size()>2048;}
        });
    public static boolean local(){return !server;}
    public static boolean accept(Double price,boolean stock,boolean meal){
        int max=ceiling;
        return (!available||stock)&&(!combo||meal)&&(max==0||price!=null&&price>0&&price<=max);
    }
    public static String index(String name){
        if(name==null)return "";
        String value=cache.get(name);
        if(value==null){
            String alias=CatalogNames.display(name);
            value=name.equals(alias)?name:name+" "+alias;
            cache.put(name,value);
        }
        return value;
    }
    public SearchBar(Context c,AttributeSet attrs){
        super(c,attrs);
        setHorizontalScrollBarEnabled(false);
        strip=new LinearLayout(c);
        addView(strip);
        render();
    }
    private int dp(int v){return Math.round(v*getResources().getDisplayMetrics().density);}
    private void chip(String text,boolean on,Runnable change){
        TextView t=new TextView(getContext());
        t.setText(text);
        t.setTextSize(14);
        t.setTypeface(getResources().getFont(0x7f090003));
        boolean dark=PlayMenu.night(getContext());
        if(android.os.Build.VERSION.SDK_INT>=29)t.setForceDarkAllowed(false);
        t.setTextColor(dark&&!on?0xfffafafa:0xff242424);
        t.setGravity(android.view.Gravity.CENTER);
        t.setSelected(on);
        t.setPadding(dp(14),0,dp(14),0);
        GradientDrawable bg=new GradientDrawable();
        bg.setColor(on?0xffffbc0d:dark?0xff353535:0xffefefef);
        bg.setCornerRadius(dp(20));
        t.setBackground(bg);
        t.setOnClickListener(v->{
            change.run();
            render();
            EditText query=getRootView().findViewById(0x7f0b02aa);
            if(query==null||query.length()==0)return;
            String textBefore=query.getText().toString();
            query.setText("");
            query.setText(textBefore);
            query.setSelection(query.length());
        });
        LinearLayout.LayoutParams lp=new LinearLayout.LayoutParams(-2,dp(38));
        lp.setMargins(dp(7),dp(3),0,dp(7));
        strip.addView(t,lp);
    }
    private void render(){
        strip.removeAllViews();
        chip("По меню",!server&&ceiling==0&&!combo&&!available,()->{
            server=combo=available=false;ceiling=0;
        });
        for(int max:new int[]{150,250,400})
            chip("До "+max+" ₽",ceiling==max,()->{server=false;ceiling=ceiling==max?0:max;});
        chip("В наличии",available,()->{server=false;available=!available;});
        chip("МакКомбо",combo,()->{server=false;combo=!combo;});
        chip("На сервере",server,()->{server=true;combo=available=false;ceiling=0;});
    }
}
