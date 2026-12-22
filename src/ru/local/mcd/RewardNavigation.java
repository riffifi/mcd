package ru.local.mcd;

import android.content.Context;
import android.graphics.PorterDuff;
import android.util.AttributeSet;
import android.view.View;
import android.view.ViewGroup;
import android.view.ViewTreeObserver;
import android.widget.ImageButton;

/** Keep the original toolbar navigation target after the awards screen applies its tint. */
public final class RewardNavigation extends View implements ViewTreeObserver.OnGlobalLayoutListener {
    public RewardNavigation(Context context, AttributeSet attrs) { super(context,attrs); }
    @Override protected void onAttachedToWindow() {
        super.onAttachedToWindow();
        getViewTreeObserver().addOnGlobalLayoutListener(this);
    }
    @Override protected void onDetachedFromWindow() {
        getViewTreeObserver().removeOnGlobalLayoutListener(this);
        super.onDetachedFromWindow();
    }
    @Override public void onGlobalLayout() {
        if (!(getParent() instanceof ViewGroup)) return;
        ViewGroup toolbar=(ViewGroup)getParent();
        for (int i=0;i<toolbar.getChildCount();i++) {
            View child=toolbar.getChildAt(i);
            if (child instanceof ImageButton) {
                ImageButton back=(ImageButton)child;
                back.setColorFilter(0xff292929, PorterDuff.Mode.SRC_IN);
                return;
            }
        }
    }
}
