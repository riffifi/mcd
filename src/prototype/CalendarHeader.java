package prototype;

import android.content.Context;
import android.graphics.Canvas;
import android.util.AttributeSet;
import android.view.LayoutInflater;
import android.view.View;
import android.widget.ImageView;
import android.widget.TextView;

/**
 * The original calendar adapter binds an ImageView. Keep that contract while
 * laying out the two real text views at the user's current font scale.
 */
public final class CalendarHeader extends ImageView {
    private final View content;

    public CalendarHeader(Context context, AttributeSet attrs) {
        super(context, attrs);
        String pkg = context.getPackageName();
        int layout = getResources().getIdentifier("shell_calendar_intro", "layout", pkg);
        content = LayoutInflater.from(context).inflate(layout, null, false);
        TextView title = content.findViewWithTag("title");
        TextView body = content.findViewWithTag("body");
        setContentDescription(title.getText() + ". " + body.getText());
        setImportantForAccessibility(IMPORTANT_FOR_ACCESSIBILITY_YES);
    }

    @Override protected void onMeasure(int widthSpec, int heightSpec) {
        content.measure(widthSpec, heightSpec);
        setMeasuredDimension(content.getMeasuredWidthAndState(), content.getMeasuredHeightAndState());
    }

    @Override protected void onLayout(boolean changed, int l, int t, int r, int b) {
        content.layout(0, 0, r - l, b - t);
    }

    @Override protected void onDraw(Canvas canvas) {
        content.draw(canvas);
    }
}
