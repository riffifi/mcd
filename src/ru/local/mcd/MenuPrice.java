package ru.local.mcd;

import android.content.Context;
import android.graphics.Canvas;
import android.util.AttributeSet;
import android.view.Gravity;
import android.widget.TextView;

/** The underlying product and bound text always retain the restaurant price. */
public final class MenuPrice extends TextView {
    public MenuPrice(Context c, AttributeSet attrs){super(c,attrs);}
    private final PriceMode.Watch watch=new PriceMode.Watch(this,this::invalidate);
    @Override protected void onAttachedToWindow(){super.onAttachedToWindow();watch.attach();}
    @Override protected void onDetachedFromWindow(){watch.detach();super.onDetachedFromWindow();}
    @Override protected void onDraw(Canvas canvas){
        if(!PriceMode.active(getContext())||length()==0){
            super.onDraw(canvas);
            return;
        }
        String label="1 ₽ · демо";
        android.graphics.Paint paint=getPaint();
        float size=paint.getTextSize();
        float width=getWidth()-getPaddingLeft()-getPaddingRight();
        if(width<=0)return;
        paint.setTextSize(size*Math.min(1f,width/paint.measureText(label)));
        float x=getPaddingLeft();
        if((getGravity()&Gravity.HORIZONTAL_GRAVITY_MASK)==Gravity.CENTER_HORIZONTAL)
            x=(getWidth()-paint.measureText(label))/2;
        getPaint().setColor(getCurrentTextColor());
        canvas.drawText(label,x,getBaseline(),paint);
        paint.setTextSize(size);
    }
}
