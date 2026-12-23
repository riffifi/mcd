package ru.local.mcd;

import android.content.*;
import android.util.AttributeSet;
import android.view.*;
import android.widget.*;

/** Only browsing labels and checkout availability follow this preference. */
public final class PriceMode {
    private static final String KEY="one_ruble";
    private static SharedPreferences prefs(Context c){
        return c.getSharedPreferences("local_demo",Context.MODE_PRIVATE);
    }
    static boolean active(Context c){return prefs(c).getBoolean(KEY,false);}
    static void toggle(View home){
        Context c=home.getContext();
        boolean on=!active(c);
        prefs(c).edit().putBoolean(KEY,on).apply();
        Toast.makeText(c,on?"Демо 1 ₽ · Корзина настоящая, оплата отключена":
            "Реальные цены · Проверьте корзину перед оплатой",Toast.LENGTH_LONG).show();
        if(on){
            View menu=home.getRootView().findViewById(0x7f0b04d8);
            if(menu!=null&&menu.isShown())menu.performClick();
        }
    }
    static final class Watch implements SharedPreferences.OnSharedPreferenceChangeListener {
        final View view;
        final Runnable refresh;
        Watch(View v,Runnable r){view=v;refresh=r;}
        void attach(){
            prefs(view.getContext()).registerOnSharedPreferenceChangeListener(this);
            refresh.run();
        }
        void detach(){prefs(view.getContext()).unregisterOnSharedPreferenceChangeListener(this);}
        public void onSharedPreferenceChanged(SharedPreferences p,String key){
            if(KEY.equals(key))refresh.run();
        }
    }
    // Keep each native control's requested enabled state across asynchronous cart rebinds.
    public static final class Proceed extends LinearLayout {
        private boolean requested;
        private final Watch watch=new Watch(this,this::sync);
        public Proceed(Context c,AttributeSet a){super(c,a);requested=super.isEnabled();}
        private boolean blocked(){return active(getContext());}
        private void sync(){
            super.setEnabled(requested&&!blocked());
            setAlpha(blocked()?.46f:1f);
        }
        @Override protected void onAttachedToWindow(){super.onAttachedToWindow();watch.attach();}
        @Override protected void onDetachedFromWindow(){watch.detach();super.onDetachedFromWindow();}
        @Override public void setEnabled(boolean value){
            requested=value;
            super.setEnabled(value&&(watch==null||!blocked()));
        }
        @Override public boolean dispatchTouchEvent(MotionEvent e){return blocked()||super.dispatchTouchEvent(e);}
        @Override public boolean performClick(){return !blocked()&&super.performClick();}
        @Override public boolean callOnClick(){return !blocked()&&super.callOnClick();}
    }
    public static final class Payment extends Button {
        private boolean requested;
        private final Watch watch=new Watch(this,this::sync);
        public Payment(Context c,AttributeSet a){super(c,a);requested=super.isEnabled();}
        private boolean blocked(){return active(getContext());}
        private void sync(){
            super.setEnabled(requested&&!blocked());
            setAlpha(blocked()?.46f:1f);
        }
        @Override protected void onAttachedToWindow(){super.onAttachedToWindow();watch.attach();}
        @Override protected void onDetachedFromWindow(){watch.detach();super.onDetachedFromWindow();}
        @Override public void setEnabled(boolean value){
            requested=value;
            super.setEnabled(value&&(watch==null||!blocked()));
        }
        @Override public boolean dispatchTouchEvent(MotionEvent e){return blocked()||super.dispatchTouchEvent(e);}
        @Override public boolean performClick(){return !blocked()&&super.performClick();}
        @Override public boolean callOnClick(){return !blocked()&&super.callOnClick();}
    }
}
