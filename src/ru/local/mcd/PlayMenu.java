package ru.local.mcd;

import android.app.*;
import android.content.*;
import android.content.pm.PackageManager;
import android.os.Build;
import android.util.JsonReader;
import android.widget.*;
import java.io.*;
import java.util.*;

final class PlayMenu {
    static boolean night(Context c){
        return (c.getResources().getConfiguration().uiMode&48)==32;
    }
    static void theme(Context c){
        if(Build.VERSION.SDK_INT>=31){
            c.getSystemService(UiModeManager.class).setApplicationNightMode(
                night(c)?UiModeManager.MODE_NIGHT_NO:UiModeManager.MODE_NIGHT_YES);
        }else Toast.makeText(c,"Тема следует настройке Android",Toast.LENGTH_LONG).show();
    }
    static void icon(Context c,int index){
        PackageManager pm=c.getPackageManager();
        String[] variants={"Classic","Night","Cream"};
        for(int i=0;i<3;i++){
            int n=(index+i)%3;
            ComponentName name=new ComponentName(c,c.getPackageName()+".Launcher"+variants[n]);
            pm.setComponentEnabledSetting(name,i==0?1:2,PackageManager.DONT_KILL_APP);
        }
        Toast.makeText(c,"Значок обновится на главном экране",Toast.LENGTH_SHORT).show();
    }
    private static List<String> products(Context c)throws IOException{
        Set<String> names=new TreeSet<>(String.CASE_INSENSITIVE_ORDER);
        try(JsonReader r=new JsonReader(new InputStreamReader(c.getResources().openRawResource(0x7f13000d),"UTF-8"))){
            r.beginObject();
            while(r.hasNext()){
                if(!r.nextName().equals("items")){r.skipValue();continue;}
                r.beginArray();
                while(r.hasNext()){
                    r.beginObject();
                    String name="";
                    boolean deleted=false;
                    while(r.hasNext()){
                        String key=r.nextName();
                        if(key.equals("name")&&r.peek()==android.util.JsonToken.STRING)name=r.nextString().trim();
                        else if(key.equals("deleted")&&r.peek()==android.util.JsonToken.BOOLEAN)deleted=r.nextBoolean();
                        else r.skipValue();
                    }
                    r.endObject();
                    if(!deleted&&!name.isEmpty())names.add(CatalogNames.display(name)+"   ·   1 ₽");
                }
                r.endArray();
            }
        }
        return new ArrayList<>(names);
    }
    static void preview(AlertDialog.Builder builder){
        Context c=builder.getContext();
        ListView list=new ListView(c);
        AlertDialog dialog=builder.setTitle("Демо · Всё по 1 ₽")
            .setMessage("Загружаем меню…").setView(list)
            .setPositiveButton("Закрыть",null).setNegativeButton("Сбросить",null).create();
        dialog.show();
        int[] count={0};
        Runnable update=()->dialog.setMessage("Заказ недоступен · Выбрано на "+count[0]+" ₽");
        dialog.getButton(-2).setOnClickListener(v->{count[0]=0;update.run();});
        list.setOnItemClickListener((a,v,i,id)->{count[0]++;update.run();});
        new Thread(()->{
            try{
                List<String> rows=products(c);
                list.post(()->{
                    if(!dialog.isShowing())return;
                    Collections.shuffle(rows);
                    list.setAdapter(new ArrayAdapter<>(c,android.R.layout.simple_list_item_1,rows));
                    update.run();
                });
            }catch(IOException|RuntimeException e){
                list.post(()->dialog.setMessage("Не удалось прочитать меню"));
            }
        }).start();
    }
}
