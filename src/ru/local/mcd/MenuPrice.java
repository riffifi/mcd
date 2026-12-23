package ru.local.mcd;

import android.content.Context;
import android.graphics.Canvas;
import android.util.AttributeSet;
import android.view.Gravity;
import android.widget.TextView;

/** The underlying product and bound text always retain the restaurant price. */
public final class MenuPrice extends TextView {
    public MenuPrice(Context c, AttributeSet attrs){super(c,attrs);}
    @Override protected void onDraw(Canvas canvas){
        if(!MenuPreview.covers(this)||length()==0){
            super.onDraw(canvas);
            return;
        }
        float x=getPaddingLeft();
        if((getGravity()&Gravity.HORIZONTAL_GRAVITY_MASK)==Gravity.CENTER_HORIZONTAL)
            x=(getWidth()-getPaint().measureText("1 ₽"))/2;
        getPaint().setColor(getCurrentTextColor());
        canvas.drawText("1 ₽",x,getBaseline(),getPaint());
    }
}
