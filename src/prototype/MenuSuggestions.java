package prototype;

import android.content.Context;
import android.graphics.drawable.Drawable;
import android.text.Editable;
import android.text.TextWatcher;
import android.util.AttributeSet;
import android.view.Gravity;
import android.view.ViewGroup;
import android.widget.EditText;
import android.widget.LinearLayout;
import android.widget.TextView;

/** Shortcuts fill the existing catalog search. No stored queries or parallel index. */
public final class MenuSuggestions extends LinearLayout implements TextWatcher {
    private EditText input;
    private int dp(int value) {
        return Math.round(getResources().getDisplayMetrics().density * value);
    }
    private int res(String kind, String name) {
        return getResources().getIdentifier(name, kind, getContext().getPackageName());
    }

    public MenuSuggestions(Context context, AttributeSet attrs) {
        super(context, attrs);
        setOrientation(VERTICAL);
        setPadding(dp(16), dp(16), dp(16), dp(8));
        TextView header = new TextView(context);
        header.setTextAppearance(res("style", "Shell_heading"));
        header.setText("Быстрый поиск");
        header.setPadding(0, 0, 0, dp(4));
        if (android.os.Build.VERSION.SDK_INT >= 28) header.setAccessibilityHeading(true);
        addView(header);
        LinearLayout first = row();
        addChoice(first, "Бургеры", "бургер", "burger");
        addChoice(first, "Комбо", "комбо", "combo");
        LinearLayout second = row();
        addChoice(second, "Картофель", "картофель", "fries");
        addChoice(second, "Кофе", "кофе", "coffee");
    }

    private LinearLayout row() {
        LinearLayout row = new LinearLayout(getContext());
        row.setBaselineAligned(false);
        LayoutParams params = new LayoutParams(LayoutParams.MATCH_PARENT, LayoutParams.WRAP_CONTENT);
        params.topMargin = dp(10);
        addView(row, params);
        return row;
    }

    private void addChoice(LinearLayout row, String title, String query, String icon) {
        TextView label = new TextView(getContext());
        label.setTextAppearance(res("style", "Shell_label"));
        label.setText(title);
        label.setBackgroundResource(res("drawable", "shell_soft_card"));
        label.setGravity(Gravity.CENTER);
        label.setPadding(dp(6), dp(10), dp(6), dp(12));
        Drawable picture = getContext().getDrawable(res("drawable", "shell_find_" + icon));
        picture.setBounds(0, 0, dp(54), dp(54));
        label.setCompoundDrawables(null, picture, null, null);
        label.setCompoundDrawablePadding(dp(5));
        label.setFocusable(true);
        label.setOnClickListener(v -> {
            if (input == null) return;
            input.setText(query);
            input.setSelection(input.length());
            input.requestFocus();
        });
        LayoutParams params = new LayoutParams(0, LayoutParams.MATCH_PARENT, 1f);
        if (row.getChildCount() > 0) params.setMarginStart(dp(10));
        row.addView(label, params);
    }

    @Override protected void onAttachedToWindow() {
        super.onAttachedToWindow();
        input = ((ViewGroup)getParent()).findViewById(res("id", "etSearch"));
        if (input == null) {
            setVisibility(GONE);
            return;
        }
        input.addTextChangedListener(this);
        afterTextChanged(input.getText());
    }
    @Override protected void onDetachedFromWindow() {
        if (input != null) input.removeTextChangedListener(this);
        input = null;
        super.onDetachedFromWindow();
    }
    @Override public void afterTextChanged(Editable value) {
        setVisibility(value.length() == 0 ? VISIBLE : GONE);
    }
    @Override public void beforeTextChanged(CharSequence s, int start, int count, int after) {}
    @Override public void onTextChanged(CharSequence s, int start, int before, int count) {}
}
