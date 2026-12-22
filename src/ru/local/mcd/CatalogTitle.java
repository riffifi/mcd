package ru.local.mcd;

import android.content.Context;
import android.util.AttributeSet;
import android.widget.TextView;

/** Limit title substitutions to the six browsing layouts. Preserve styled text. */
public final class CatalogTitle extends TextView {
    public CatalogTitle(Context context, AttributeSet attrs) {
        super(context, attrs);
    }

    @Override public void setText(CharSequence text, BufferType type) {
        super.setText(text instanceof String ? CatalogNames.display((String) text) : text, type);
    }
}
