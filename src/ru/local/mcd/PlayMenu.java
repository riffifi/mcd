package ru.local.mcd;

import android.app.*;
import android.content.*;
import android.content.pm.PackageManager;
import android.os.Build;
import android.widget.*;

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
}
