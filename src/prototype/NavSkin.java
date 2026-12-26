package prototype;

import android.content.Context;
import android.view.*;
import android.widget.*;
import android.util.AttributeSet;
import android.graphics.drawable.Drawable;

public final class NavSkin extends View implements ViewTreeObserver.OnGlobalLayoutListener {
    private View bar;
    private final View[] tabs=new View[5];
    private final String[] names={"start","offers","menu","map","more"};
    private final int[] ids={0x7f0b04db,0x7f0b04da,0x7f0b04d8,0x7f0b04d7,0x7f0b04d9};
    private final Drawable[][] icons=new Drawable[5][2];
    public NavSkin(Context c,AttributeSet a){
        super(c,a);
        for(int i=0;i<5;i++)for(int k=0;k<2;k++){
            int id=getResources().getIdentifier("shell_"+names[i]+(k==0?"_default":"_color_filled"),"drawable",c.getPackageName());
            icons[i][k]=c.getDrawable(id).mutate();
        }
    }
    protected void onAttachedToWindow(){super.onAttachedToWindow();getViewTreeObserver().addOnGlobalLayoutListener(this);}
    protected void onDetachedFromWindow(){getViewTreeObserver().removeOnGlobalLayoutListener(this);super.onDetachedFromWindow();}
    private void style(View v,int index,boolean selected){
        if(v instanceof ImageView){
            ImageView image=(ImageView)v;
            Drawable target=icons[index][selected?1:0];
            if(image.getDrawable()!=target){
                image.setImageTintList(null);image.clearColorFilter();image.setImageDrawable(target);
            }
        }else if(v instanceof TextView){
            TextView label=(TextView)v;
            if(label.getCurrentTextColor()!=0xff242424)label.setTextColor(0xff242424);
            if(index==0 && "Начало".contentEquals(label.getText()))label.setText("Главная");
        }else if(v instanceof ViewGroup){
            ViewGroup g=(ViewGroup)v;
            for(int i=0;i<g.getChildCount();i++)style(g.getChildAt(i),index,selected);
        }
    }
    public void onGlobalLayout(){
        if(bar==null || !bar.isAttachedToWindow())bar=getRootView().findViewById(0x7f0b00a8);
        if(bar==null||!bar.isShown())return;
        for(int i=0;i<ids.length;i++){
            View tab=tabs[i];
            if(tab==null||!tab.isAttachedToWindow())tabs[i]=tab=bar.findViewById(ids[i]);
            if(tab!=null)style(tab,i,tab.isSelected());
        }
    }
}
