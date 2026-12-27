package prototype;

import android.app.Dialog;
import android.content.Context;
import android.content.SharedPreferences;
import android.graphics.Color;
import android.graphics.drawable.ColorDrawable;
import android.graphics.drawable.Drawable;
import android.text.Editable;
import android.text.TextWatcher;
import android.util.AttributeSet;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.view.Window;
import android.widget.Button;
import android.widget.EditText;
import android.widget.ImageButton;
import android.widget.ImageView;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;
import android.widget.Toast;

import java.util.Arrays;

/** Local favorites only. Finding a place fills the existing search without selecting a restaurant. */
public final class SavedPlaces extends TextView
        implements TextWatcher, SharedPreferences.OnSharedPreferenceChangeListener {
    private static final int MATCH = ViewGroup.LayoutParams.MATCH_PARENT;
    private static final int WRAP = ViewGroup.LayoutParams.WRAP_CONTENT;
    private final boolean picker;
    private final SharedPreferences store;
    private final Drawable star, filled;
    private TextView address, city;
    private String last;
    private Dialog dialog;

    private int dp(int value) {
        return Math.round(value * getResources().getDisplayMetrics().density);
    }

    private int resource(String type, String name) {
        return getResources().getIdentifier(name, type, getContext().getPackageName());
    }

    private Drawable icon(String name) {
        Drawable image = getContext().getDrawable(resource("drawable", name));
        image.setBounds(0, 0, dp(26), dp(26));
        return image;
    }

    public SavedPlaces(Context context, AttributeSet attrs) {
        super(context, attrs);
        picker = "saved_list".equals(getTag());
        store = context.getSharedPreferences("prototype_places", Context.MODE_PRIVATE);
        star = icon("shell_favorite");
        filled = icon("shell_favorite_selected");
        setGravity(Gravity.CENTER);
        setCompoundDrawablePadding(dp(8));
        setTextAppearance(resource("style", "Shell_label"));
        setFocusable(true);
        if (picker) {
            setPadding(dp(11), 0, dp(11), 0);
            setContentDescription("Избранные рестораны");
            setOnClickListener(v -> showPlaces());
        } else {
            setAccessibilityLiveRegion(ACCESSIBILITY_LIVE_REGION_POLITE);
            setOnClickListener(v -> toggle());
        }
    }

    @Override public CharSequence getAccessibilityClassName() {
        return Button.class.getName();
    }

    private String read(TextView view) {
        return view == null ? "" : view.getText().toString().trim();
    }

    private String key() {
        String a = read(address), c = read(city);
        if (a.isEmpty()) return "";
        return c.isEmpty() || a.startsWith(c) ? a : c + ", " + a;
    }

    private void refresh() {
        if (picker) {
            setCompoundDrawablesRelative(store.getAll().isEmpty() ? star : filled, null, null, null);
            return;
        }
        String key = key();
        if (key.equals(last)) return;
        last = key;
        boolean saved = store.contains(key);
        setEnabled(!key.isEmpty());
        setText(saved ? "Убрать из избранного" : "В избранное");
        setCompoundDrawablesRelative(saved ? filled : star, null, null, null);
    }

    private void toggle() {
        String key = key();
        if (key.isEmpty()) return;
        if (store.contains(key)) store.edit().remove(key).apply();
        else store.edit().putString(key, read(address)).apply();
        last = null;
        refresh();
    }

    @Override protected void onAttachedToWindow() {
        super.onAttachedToWindow();
        store.registerOnSharedPreferenceChangeListener(this);
        if (!picker) {
            ViewGroup group = (ViewGroup) getParent();
            address = group.findViewById(resource("id", "tvAddress"));
            city = group.findViewById(resource("id", "tvCity"));
            if (address != null) address.addTextChangedListener(this);
            if (city != null) city.addTextChangedListener(this);
        }
        last = null;
        refresh();
    }

    @Override protected void onDetachedFromWindow() {
        store.unregisterOnSharedPreferenceChangeListener(this);
        if (dialog != null) dialog.dismiss();
        if (address != null) address.removeTextChangedListener(this);
        if (city != null) city.removeTextChangedListener(this);
        address = city = null;
        super.onDetachedFromWindow();
    }

    @Override public void onSharedPreferenceChanged(SharedPreferences prefs, String changed) {
        last = null;
        refresh();
    }
    @Override public void afterTextChanged(Editable text) { refresh(); }
    @Override public void beforeTextChanged(CharSequence text, int start, int count, int after) {}
    @Override public void onTextChanged(CharSequence text, int start, int before, int count) {}

    private String query(String key) {
        return PlaceLabel.display(store.getString(key, "").trim());
    }

    private void find(String key) {
        if (!(getParent() instanceof ViewGroup)) return;
        ViewGroup group = (ViewGroup) getParent();
        EditText field = group.findViewById(resource("id", "search_src_text"));
        String address = query(key);
        if (field == null || !field.isEnabled() || address.isEmpty()) {
            Toast.makeText(getContext(), "Поиск пока недоступен", Toast.LENGTH_SHORT).show();
            return;
        }
        dialog.dismiss();
        field.requestFocus();
        field.setText(address);
        field.setSelection(field.length());
    }

    private void showPlaces() {
        if (dialog != null || !isAttachedToWindow()) return;
        dialog = new PlacesDialog();
        dialog.setOnDismissListener(d -> dialog = null);
        dialog.show();
    }

    /** A single floating panel keeps its scroll position while a removal is confirmed. */
    private final class PlacesDialog extends Dialog {
        private final LinearLayout sheet;
        private final ScrollView scroll;
        private int listPosition;
        private boolean restoreList;

        PlacesDialog() {
            super(SavedPlaces.this.getContext(), android.R.style.Theme_Material_Light_Dialog_NoActionBar);
            Window window = getWindow();
            window.setBackgroundDrawable(new ColorDrawable(Color.TRANSPARENT));
            window.setGravity(Gravity.BOTTOM | Gravity.CENTER_HORIZONTAL);
            window.setDimAmount(0.32f);
            window.getAttributes().y = dp(12);
            setCanceledOnTouchOutside(true);
            View host = SavedPlaces.this.getRootView();
            int maxHeight = (int) (host.getHeight() * .76f);
            scroll = new ScrollView(getContext()) {
                @Override protected void onMeasure(int widthSpec, int heightSpec) {
                    int height = Math.min(maxHeight, MeasureSpec.getSize(heightSpec));
                    if (MeasureSpec.getMode(heightSpec) == MeasureSpec.UNSPECIFIED) height = maxHeight;
                    super.onMeasure(widthSpec, MeasureSpec.makeMeasureSpec(height, MeasureSpec.AT_MOST));
                }

                @Override protected void onLayout(boolean changed, int l, int t, int r, int b) {
                    super.onLayout(changed, l, t, r, b);
                    if (restoreList) {
                        restoreList = false;
                        scrollTo(0, listPosition);
                    }
                }
            };
            scroll.setBackgroundResource(resource("drawable", "shell_paper"));
            scroll.setClipToOutline(true);
            sheet = column();
            sheet.setPadding(dp(16), dp(12), dp(16), dp(16));
            scroll.addView(sheet, MATCH, WRAP);
            setContentView(scroll);
            window.setLayout(Math.min(dp(520), host.getWidth() - dp(24)), WRAP);
            list();
        }

        private LinearLayout column() {
            LinearLayout view = new LinearLayout(getContext());
            view.setOrientation(LinearLayout.VERTICAL);
            return view;
        }

        private TextView label(String role, String text) {
            TextView view = new TextView(getContext());
            view.setTextAppearance(resource("style", "Shell_" + role));
            view.setText(text);
            if (role.equals("detail")) view.setTextColor(getContext().getColor(resource("color", "shell_secondary")));
            return view;
        }

        private ImageButton iconButton(String icon, String description, View.OnClickListener click) {
            ImageButton view = new ImageButton(getContext());
            view.setBackgroundResource(resource("drawable", "shell_touch"));
            view.setImageResource(resource("drawable", icon));
            view.setContentDescription(description);
            view.setPadding(dp(12), dp(12), dp(12), dp(12));
            view.setOnClickListener(click);
            return view;
        }

        private TextView action(String text, String background, View.OnClickListener click) {
            TextView button = new TextView(getContext()) {
                @Override public CharSequence getAccessibilityClassName() { return Button.class.getName(); }
            };
            button.setTextAppearance(resource("style", "Shell_button"));
            button.setGravity(Gravity.CENTER);
            button.setText(text);
            button.setBackgroundResource(resource("drawable", background));
            button.setMinHeight(dp(48));
            button.setPadding(dp(12), dp(12), dp(12), dp(12));
            button.setFocusable(true);
            button.setOnClickListener(click);
            return button;
        }

        private void header(String title) {
            sheet.removeAllViews();
            sheet.setAccessibilityPaneTitle(title);
            LinearLayout row = new LinearLayout(getContext());
            row.setGravity(Gravity.CENTER_VERTICAL);
            TextView heading = label("section", title);
            heading.setAccessibilityHeading(true);
            row.addView(heading, new LinearLayout.LayoutParams(0, WRAP, 1));
            row.addView(iconButton("shell_clear", "Закрыть", v -> dismiss()), dp(48), dp(48));
            sheet.addView(row, MATCH, WRAP);
        }

        private void list() {
            header("Избранные рестораны");
            String[] names = store.getAll().keySet().toArray(new String[0]);
            Arrays.sort(names, String.CASE_INSENSITIVE_ORDER);
            if (names.length == 0) {
                ImageView image = new ImageView(getContext());
                image.setImageResource(resource("drawable", "shell_favorite_selected"));
                image.setImportantForAccessibility(IMPORTANT_FOR_ACCESSIBILITY_NO);
                LinearLayout.LayoutParams size = new LinearLayout.LayoutParams(dp(48), dp(48));
                size.gravity = Gravity.CENTER_HORIZONTAL;
                size.setMargins(0, dp(12), 0, dp(12));
                sheet.addView(image, size);
                TextView empty = label("heading", "Здесь пока нет ресторанов");
                empty.setGravity(Gravity.CENTER);
                sheet.addView(empty, MATCH, WRAP);
                TextView hint = label("detail", "Открой ресторан на карте и нажми «В избранное». Адрес сохранится на этом устройстве.");
                hint.setGravity(Gravity.CENTER);
                hint.setPadding(dp(8), dp(8), dp(8), dp(24));
                sheet.addView(hint, MATCH, WRAP);
                sheet.addView(action("К карте", "shell_action", v -> dismiss()), MATCH, WRAP);
            } else {
                TextView hint = label("detail", "Нажми на адрес, чтобы найти ресторан на карте.");
                hint.setPadding(0, 0, dp(12), dp(12));
                sheet.addView(hint, MATCH, WRAP);
                for (String key : names) restaurant(key);
            }
            restoreList = true;
        }

        private void restaurant(String key) {
            View divider = new View(getContext());
            divider.setBackgroundResource(resource("color", "shell_line"));
            sheet.addView(divider, MATCH, dp(1));
            String address = PlaceLabel.display(key);
            LinearLayout row = new LinearLayout(getContext());
            row.setGravity(Gravity.CENTER_VERTICAL);
            TextView place = label("body", address);
            place.setGravity(Gravity.CENTER_VERTICAL);
            place.setMinHeight(dp(60));
            place.setPadding(0, dp(12), dp(8), dp(12));
            place.setCompoundDrawablesRelativeWithIntrinsicBounds(resource("drawable", "shell_location"), 0, 0, 0);
            place.setCompoundDrawablePadding(dp(12));
            place.setContentDescription("Найти на карте. " + address);
            place.setFocusable(true);
            place.setBackgroundResource(resource("drawable", "shell_touch"));
            place.setOnClickListener(v -> find(key));
            row.addView(place, new LinearLayout.LayoutParams(0, WRAP, 1));
            ImageButton remove = iconButton("shell_delete", "Убрать из избранного. " + address, v -> confirm(key));
            remove.setColorFilter(getContext().getColor(resource("color", "shell_secondary")));
            row.addView(remove, dp(48), dp(48));
            sheet.addView(row, MATCH, WRAP);
        }

        private void confirm(String key) {
            listPosition = scroll.getScrollY();
            header("Убрать из избранного?");
            TextView address = label("body", PlaceLabel.display(key));
            address.setPadding(0, dp(8), 0, dp(20));
            sheet.addView(address, MATCH, WRAP);
            sheet.addView(action("Убрать ресторан", "shell_action", v -> {
                store.edit().remove(key).apply();
                list();
            }), MATCH, WRAP);
            sheet.addView(action("Отмена", "shell_touch", v -> list()), MATCH, WRAP);
            scroll.scrollTo(0, 0);
        }
    }
}
