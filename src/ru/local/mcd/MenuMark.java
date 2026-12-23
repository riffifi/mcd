package ru.local.mcd;

import android.content.Context;
import android.graphics.*;
import android.util.AttributeSet;
import android.widget.ImageView;

public final class MenuMark extends ImageView {
    private final PriceMode.Watch watch=new PriceMode.Watch(this,this::invalidate);
    private final Paint text=new Paint(Paint.ANTI_ALIAS_FLAG);
    public MenuMark(Context c,AttributeSet a){
        super(c,a);
        text.setTypeface(getResources().getFont(0x7f090003));
        text.setColor(0xff292929);
        text.setTextAlign(Paint.Align.CENTER);
    }
    @Override protected void onAttachedToWindow(){super.onAttachedToWindow();watch.attach();}
    @Override protected void onDetachedFromWindow(){watch.detach();super.onDetachedFromWindow();}
    @Override protected void onDraw(Canvas c){
        if(!PriceMode.active(getContext())){super.onDraw(c);return;}
        float x=getWidth()/2f,h=getHeight();
        c.save();
        c.translate(0,-.14f*h);
        c.scale(.72f,.72f,x,h/2);
        super.onDraw(c);
        c.restore();
        text.setTextSize(h*.225f);
        c.drawText("Тестовые цены",x,h*.90f,text);
    }
}
