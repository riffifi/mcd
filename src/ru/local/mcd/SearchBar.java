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
    private void chip(String text,boolean on,Runnable click){
        TextView t=new TextView(getContext());
        boolean dark=PlayMenu.night(getContext());
        if(android.os.Build.VERSION.SDK_INT>=29)t.setForceDarkAllowed(false);
        t.setText(text);
        t.setTextSize(14);
        t.setTypeface(getResources().getFont(0x7f090003));
        t.setTextColor(dark&&!on?0xfffafafa:0xff242424);
        t.setGravity(android.view.Gravity.CENTER);
        t.setSelected(on);
        t.setPadding(dp(13),0,dp(13),0);
        GradientDrawable bg=new GradientDrawable();
        bg.setColor(on?0xffffbc0d:dark?0xff303030:0xfff6f6f6);
        bg.setCornerRadius(dp(14));
        if(!on)bg.setStroke(dp(1),dark?0xff505050:0xffe4e4e4);
        t.setBackground(bg);
        t.setOnClickListener(v->click.run());
        LinearLayout.LayoutParams lp=new LinearLayout.LayoutParams(-2,dp(40));
        lp.setMargins(dp(8),dp(2),0,dp(6));
        strip.addView(t,lp);
    }
    private void apply(){
        render();
        scrollTo(0,0);
        EditText query=getRootView().findViewById(0x7f0b02aa);
        if(query==null||query.length()==0)return;
        int cursor=Math.max(0,query.getSelectionStart());
        String before=query.getText().toString();
        query.setText("");
        query.setText(before);
        query.setSelection(Math.min(cursor,query.length()));
    }
    private android.app.AlertDialog.Builder dialog(){
        return new android.app.AlertDialog.Builder(getContext(),PlayMenu.night(getContext())?
            android.R.style.Theme_Material_Dialog_Alert:android.R.style.Theme_Material_Light_Dialog_Alert);
    }
    private void price(){
        int[] amounts={0,100,150,200,250,300,400,500};
        String[] labels=new String[amounts.length];
        int selected=0;
        for(int i=0;i<amounts.length;i++){
            labels[i]=i==0?"Любая цена":"До "+amounts[i]+" ₽";
            if(ceiling==amounts[i])selected=i;
        }
        dialog().setTitle("Цена блюда").setSingleChoiceItems(labels,selected,(d,i)->{
            ceiling=amounts[i];server=false;d.dismiss();apply();
        }).setNegativeButton("Отмена",null).show();
    }
    private void filters(){
        boolean[] flags={available,combo};
        dialog().setTitle("Фильтры меню")
            .setMultiChoiceItems(new String[]{"Только в наличии","Только МакКомбо"},flags,
                (d,i,on)->flags[i]=on)
            .setPositiveButton("Применить",(d,i)->{
                available=flags[0];combo=flags[1];server=false;apply();
            }).setNegativeButton("Отмена",null).show();
    }
    private void render(){
        strip.removeAllViews();
        if(PriceMode.active(getContext()))chip("Тестовые цены",true,()->Toast.makeText(getContext(),"1 ₽ за единицу · Оплата отключена",Toast.LENGTH_SHORT).show());
        int count=(available?1:0)+(combo?1:0);
        chip(ceiling==0?"Цена  ▾":"До "+ceiling+" ₽  ▾",ceiling!=0,this::price);
        chip(count==0?"Фильтры  ▾":"Фильтры · "+count,count>0,this::filters);
        if(ceiling!=0||count>0||server)chip("Сбросить",false,()->{
            server=combo=available=false;ceiling=0;apply();
        });
        else chip("Поиск на сервере",false,()->{server=true;apply();});
        if(server)chip("На сервере ✓",true,()->{server=false;apply();});
    }
}
