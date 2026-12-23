package ru.local.mcd;

import android.content.Context;
import android.os.Build;
import android.util.AttributeSet;
import android.view.View;
import android.view.ViewTreeObserver;
import android.view.WindowInsetsController;

/** Keep system icons legible while the main white header is visible. */
public final class StatusIcons extends View implements ViewTreeObserver.OnGlobalLayoutListener {
    private static boolean announced;
    public StatusIcons(Context context, AttributeSet attrs){super(context,attrs);}
    @Override protected void onAttachedToWindow(){
        super.onAttachedToWindow();
        getViewTreeObserver().addOnGlobalLayoutListener(this);
    }
    @Override protected void onDetachedFromWindow(){
        getViewTreeObserver().removeOnGlobalLayoutListener(this);
        super.onDetachedFromWindow();
    }
    @Override public void onWindowFocusChanged(boolean active){
        super.onWindowFocusChanged(active);
        if(active)post(this::onGlobalLayout);
    }
    @Override public void onGlobalLayout(){
        if(!isShown() || !hasWindowFocus())return;
        if(!announced){
            announced=true;
            android.widget.Toast.makeText(getContext(),"Неофициальная сборка · Не связана с McDonald’s",android.widget.Toast.LENGTH_LONG).show();
        }
        if(Build.VERSION.SDK_INT>=30){
            WindowInsetsController controller=getWindowInsetsController();
            int light=WindowInsetsController.APPEARANCE_LIGHT_STATUS_BARS;
            if(PlayMenu.night(getContext())){
                if(controller!=null && (controller.getSystemBarsAppearance() & light)!=0)controller.setSystemBarsAppearance(0,light);
                return;
            }
            if(controller!=null && (controller.getSystemBarsAppearance() & light)==0)
                controller.setSystemBarsAppearance(light,light);
        }else{
            View root=getRootView();
            int old=root.getSystemUiVisibility();
            if((old&SYSTEM_UI_FLAG_LIGHT_STATUS_BAR)==0)
                root.setSystemUiVisibility(old|SYSTEM_UI_FLAG_LIGHT_STATUS_BAR);
        }
    }
}
