package ru.local.mcd;

import android.app.AlertDialog;
import android.content.Context;
import android.content.SharedPreferences;
import android.graphics.Typeface;
import android.graphics.drawable.GradientDrawable;
import android.os.Build;
import android.text.InputType;
import android.util.TypedValue;
import android.view.Gravity;
import android.view.View;
import android.widget.*;

final class DevMenu {
    private final Context context;
    private final SharedPreferences prefs;
    private final View root;
    private View logo;
    private LinearLayout demo;
    private TextView amount;
    DevMenu(View root) {
        this.root=root;
        context=root.getContext();
        prefs=context.getSharedPreferences("local_demo",Context.MODE_PRIVATE);
    }
    private int dp(int value) {
        return Math.round(value*context.getResources().getDisplayMetrics().density);
    }
    void attach() {
        if(logo==null) {
            logo=root.findViewById(0x7f0b03e1);
            if(logo!=null) logo.setOnLongClickListener(v->{open();return true;});
        }
        int points=prefs.getInt("preview",-1);
        if(points<0) {
            if(demo!=null) demo.setVisibility(View.GONE);
            return;
        }
        FrameLayout card=root.findViewById(0x7f0b0164);
        if(card==null || root.findViewById(0x7f0b03fa)==null) return;
        if(demo==null || demo.getParent()!=card) {
            demo=new LinearLayout(context);
            demo.setOrientation(LinearLayout.VERTICAL);
            demo.setGravity(Gravity.CENTER_VERTICAL);
            demo.setPadding(dp(14),dp(10),dp(12),dp(10));
            demo.setBackgroundResource(0x7f08069d);
            TextView marker=label("Демо · бонусы",13);
            marker.setTypeface(context.getResources().getFont(0x7f090003));
            amount=label("",32);
            amount.setCompoundDrawablesWithIntrinsicBounds(0,0,0x7f080413,0);
            amount.setCompoundDrawablePadding(dp(3));
            amount.setLayoutParams(new LinearLayout.LayoutParams(-1,0,1));
            amount.setGravity(Gravity.CENTER_VERTICAL);
            amount.setAutoSizeTextTypeUniformWithConfiguration(12,32,1,TypedValue.COMPLEX_UNIT_SP);
            label("Не списываются",11).setTypeface(context.getResources().getFont(0x7f090004));
            demo.setOnClickListener(v->open());
            card.addView(demo,new FrameLayout.LayoutParams(-1,-1));
        }
        String value=Integer.toString(points);
        if(!value.contentEquals(amount.getText())) amount.setText(value);
        demo.setVisibility(View.VISIBLE);
    }
    private TextView label(String text,int sp) {
        TextView v=new TextView(context);
        v.setText(text);
        v.setTextSize(sp);
        v.setTextColor(0xff292929);
        v.setTypeface(context.getResources().getFont(0x7f090001));
        v.setSingleLine();
        demo.addView(v,new LinearLayout.LayoutParams(-1,-2));
        return v;
    }
    private void set(int n) {
        prefs.edit().putInt("preview",n).apply();
        attach();
        Toast.makeText(context,n<0?"Показан реальный баланс":"Демо-баланс: "+n,Toast.LENGTH_SHORT).show();
    }
    private AlertDialog.Builder dialogBuilder() {
        return new AlertDialog.Builder(context,PlayMenu.night(context)?android.R.style.Theme_Material_Dialog_Alert:android.R.style.Theme_Material_Light_Dialog_Alert) {
            @Override public AlertDialog create() {
                AlertDialog d=super.create();
                d.setOnShowListener(dialog->{
                    for(int which:new int[]{AlertDialog.BUTTON_NEGATIVE,AlertDialog.BUTTON_POSITIVE}) {
                        Button button=d.getButton(which);
                        if(button!=null) button.setTextColor(PlayMenu.night(context)&&which==-2?0xffffbc0d:0xff292929);
                    }
                    Button ok=d.getButton(AlertDialog.BUTTON_POSITIVE);
                    if(ok!=null && ok.getVisibility()==View.VISIBLE) {
                        GradientDrawable bg=new GradientDrawable();
                        bg.setColor(0xffffbc0d);
                        bg.setCornerRadius(dp(14));
                        ok.setBackground(bg);
                        ok.setPadding(dp(16),0,dp(16),0);
                    }
                });
                return d;
            }
        };
    }
    private void open() {
        dialogBuilder().setTitle("Меню разработчика")
            .setItems(new String[]{"Добавить бонусы · демо","Вернуть реальный баланс","Проверить название блюда","Информация о сборке",PriceMode.active(context)?"Выключить 1 ₽ · вернуть оплату":"Все цены по 1 ₽ · демо","Значок приложения",PlayMenu.night(context)?"Включить светлую тему":"Включить тёмную тему"},(d,i)->{
                if(i==4) root.post(()->PriceMode.toggle(root));
                if(i==5) dialogBuilder().setTitle("Значок приложения").setItems(new String[]{"Классика · белый","Полночь · графит","Ваниль · кремовый"},(dialog,n)->PlayMenu.icon(context,n)).show();
                if(i==6) PlayMenu.theme(context);
                if(i==0) input(true);
                if(i==1) set(-1);
                if(i==2) input(false);
                if(i==3) dialogBuilder().setTitle("О сборке")
                    .setMessage("Неофициальная сборка 1.3.4\nОснова 15.2.0 · Android "+Build.VERSION.RELEASE+
                        "\nПлотность экрана "+context.getResources().getDisplayMetrics().densityDpi+" dpi\n"+
                        (prefs.getInt("preview",-1)<0?"Демо выключено":"Демо включено"))
                    .setPositiveButton("Готово",null).show();
            }).setNegativeButton("Закрыть",null).show();
    }
    private void input(boolean bonus) {
        EditText field=new EditText(dialogBuilder().getContext());
        field.setSingleLine();
        field.setInputType(bonus?InputType.TYPE_CLASS_NUMBER:InputType.TYPE_CLASS_TEXT);
        field.setHint(bonus?"0–999999":"Биг Хит Комбо");
        FrameLayout wrap=new FrameLayout(context);
        wrap.setPadding(dp(22),dp(6),dp(22),dp(4));
        wrap.addView(field);
        AlertDialog dialog=dialogBuilder()
            .setTitle(bonus?"Добавить бонусы":"Проверить название")
            .setMessage(bonus?"Введите демо-баланс для главной карточки. Реальные бонусы и QR-код не изменятся.":"Проверка на устройстве")
            .setView(wrap)
            .setNegativeButton("Отмена",null).setPositiveButton(bonus?"Показать":"Проверить",null).create();
        dialog.show();
        dialog.getButton(-1).setOnClickListener(v->{
            String s=field.getText().toString().trim();
            if(bonus) {
                if(!s.matches("[0-9]{1,6}")) {field.setError("Введите число от 0 до 999999");return;}
                set(Integer.parseInt(s));
            } else {
                if(s.isEmpty() || s.length()>160) {field.setError("Введите от 1 до 160 символов");return;}
                dialogBuilder().setTitle("Название в меню").setMessage(CatalogNames.display(s))
                    .setPositiveButton("Готово",null).show();
            }
            dialog.dismiss();
        });
    }
}
