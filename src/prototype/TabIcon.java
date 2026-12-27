package prototype;

import android.content.Context;
import android.graphics.drawable.Drawable;
import android.util.AttributeSet;
import android.view.View;
import android.view.ViewParent;
import android.widget.ImageView;

/** Material passes a tinted copy to each icon. Install the original state list
 * once per tab and let duplicateParentState handle changes on the UI thread. */
public final class TabIcon extends ImageView {
    private Drawable original;

    public TabIcon(Context context, AttributeSet attrs) {
        super(context, attrs);
    }

    @Override protected void onAttachedToWindow() {
        super.onAttachedToWindow();
        String resource = null;
        for (ViewParent p = getParent(); p instanceof View; p = p.getParent()) {
            switch (((View) p).getId()) {
                case 0x7f0b04db: resource = "ic_start_selector"; break;
                case 0x7f0b04da: resource = "ic_offers_selector"; break;
                case 0x7f0b04d8: resource = "ic_menu_selector"; break;
                case 0x7f0b04d7: resource = "ic_map_selector"; break;
                case 0x7f0b04d9: resource = "ic_more_selector"; break;
            }
            if (resource != null) break;
        }
        if (resource == null) return;
        int id = getResources().getIdentifier(resource, "drawable", getContext().getPackageName());
        original = getContext().getDrawable(id).mutate();
        setImageTintList(null);
        clearColorFilter();
        super.setImageDrawable(original);
    }

    @Override public void setImageDrawable(Drawable drawable) {
        super.setImageDrawable(original != null ? original : drawable);
    }

    @Override protected void onDetachedFromWindow() {
        original = null;
        super.onDetachedFromWindow();
    }
}
