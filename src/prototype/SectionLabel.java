package prototype;

import android.content.Context;
import android.util.AttributeSet;
import android.util.TypedValue;
import android.widget.TextView;

/** The catalog presenter computes a different size for each old icon caption.
 * Text-only tabs share the XML size, including Android's accessibility scale. */
public final class SectionLabel extends TextView {
    private boolean initialized;

    public SectionLabel(Context context, AttributeSet attrs) {
        super(context, attrs);
        setAutoSizeTextTypeWithDefaults(AUTO_SIZE_TEXT_TYPE_NONE);
        super.setTextSize(TypedValue.COMPLEX_UNIT_SP, 14);
        setSingleLine(true);
        setHorizontallyScrolling(false);
        initialized = true;
    }

    @Override protected void onMeasure(int w, int h) {
        // The presenter reapplies a 10dp TextAppearance when the tab changes.
        float target = TypedValue.applyDimension(TypedValue.COMPLEX_UNIT_SP, 14,
                                                  getResources().getDisplayMetrics());
        if (Math.abs(getTextSize() - target) > 0.5f)
            super.setTextSize(TypedValue.COMPLEX_UNIT_PX, target);
        super.onMeasure(w, h);
    }

    @Override public void setTextSize(int unit, float size) {
        if (!initialized) super.setTextSize(unit, size);
    }
}
