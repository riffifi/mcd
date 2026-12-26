package prototype;

import android.app.AlertDialog;
import android.content.*;
import android.graphics.drawable.Drawable;
import android.text.*;
import android.util.AttributeSet;
import android.view.*;
import android.widget.*;
import java.util.*;

/** Only explicit favorites are persisted. No location or account APIs. */
public final class SavedPlaces extends TextView implements TextWatcher, SharedPreferences.OnSharedPreferenceChangeListener {
    private final boolean picker;
    private final SharedPreferences store;
    private final Drawable star,filled;
    private TextView address,city;
    private String last;
    private int dp(int n){return Math.round(n*getResources().getDisplayMetrics().density);}
    private Drawable icon(String name){
        Drawable d=getContext().getDrawable(getResources().getIdentifier(name,"drawable",getContext().getPackageName()));
        d.setBounds(0,0,dp(26),dp(26));
        return d;
    }
    public SavedPlaces(Context c, AttributeSet attrs){
        super(c,attrs);
        picker="saved_list".equals(getTag());
        store=c.getSharedPreferences("prototype_places",Context.MODE_PRIVATE);
        star=icon("shell_star");filled=icon("shell_star_selected");
        setGravity(Gravity.CENTER);
        setCompoundDrawablePadding(dp(7));
        setTextSize(14);setTextColor(0xff242424);
        setTypeface(getResources().getFont(getResources().getIdentifier("shell_bold","font",c.getPackageName())));
        if(picker){
            setPadding(dp(11),0,dp(11),0);
            setCompoundDrawables(star,null,null,null);
            setContentDescription("Избранные рестораны");
            setOnClickListener(v->showPlaces());
        }else{
            setOnClickListener(v->toggle());
        }
    }
    private String read(TextView v){return v==null?"":v.getText().toString().trim();}
    private String key(){
        String a=read(address),c=read(city);
        if(a.isEmpty())return "";
        return c.isEmpty()||a.startsWith(c)?a:c+", "+a;
    }
    private void refresh(){
        String key=key();
        if(key.equals(last))return;
        last=key;
        boolean saved=store.contains(key);
        setEnabled(!key.isEmpty());
        setText(saved?"Убрать из избранного":"В избранное");
        setCompoundDrawables(saved?filled:star,null,null,null);
    }
    private void toggle(){
        String key=key();
        if(key.isEmpty())return;
        if(store.contains(key))store.edit().remove(key).apply();
        else store.edit().putString(key,read(address)).apply();
        last=null;refresh();
    }
    @Override protected void onAttachedToWindow(){
        super.onAttachedToWindow();
        if(picker)return;
        store.registerOnSharedPreferenceChangeListener(this);
        ViewGroup group=(ViewGroup)getParent();
        address=group.findViewById(0x7f0b0813);
        city=group.findViewById(0x7f0b0848);
        if(address!=null)address.addTextChangedListener(this);
        if(city!=null)city.addTextChangedListener(this);
        last=null;refresh();
    }
    @Override protected void onDetachedFromWindow(){
        store.unregisterOnSharedPreferenceChangeListener(this);
        if(address!=null)address.removeTextChangedListener(this);
        if(city!=null)city.removeTextChangedListener(this);
        address=city=null;
        super.onDetachedFromWindow();
    }
    public void onSharedPreferenceChanged(SharedPreferences prefs,String changed){
        last=null;refresh();
    }
    public void afterTextChanged(Editable text){refresh();}
    public void beforeTextChanged(CharSequence text,int start,int count,int after){}
    public void onTextChanged(CharSequence text,int start,int before,int count){}
    private void showPlaces(){
        String[] names=store.getAll().keySet().toArray(new String[0]);
        Arrays.sort(names,String.CASE_INSENSITIVE_ORDER);
        AlertDialog.Builder b=new AlertDialog.Builder(getContext(),android.R.style.Theme_Material_Light_Dialog_Alert)
            .setTitle("Избранные рестораны").setNegativeButton("Закрыть",null);
        if(names.length==0)b.setMessage("Откройте карточку ресторана на карте и нажмите «В избранное». Список хранится на этом устройстве.");
        else {
            ArrayAdapter<String> rows=new ArrayAdapter<String>(getContext(),android.R.layout.simple_list_item_1,names){
                @Override public View getView(int pos, View recycled, ViewGroup parent){
                    TextView row=recycled instanceof TextView?(TextView)recycled:new TextView(getContext());
                    row.setText(PlaceLabel.display(names[pos]));
                    row.setTextColor(0xff242424);
                    row.setTextSize(16);
                    row.setTypeface(getResources().getFont(getResources().getIdentifier("shell_regular","font",getContext().getPackageName())));
                    row.setPadding(dp(20),dp(16),dp(20),dp(16));
                    row.setCompoundDrawables(icon("shell_star_selected"),null,null,null);
                    row.setCompoundDrawablePadding(dp(12));
                    return row;
                }
            };
            b.setAdapter(rows,(d,i)->choose(names[i]));
        }
        b.show();
    }
    private void choose(String name){
        new AlertDialog.Builder(getContext(),android.R.style.Theme_Material_Light_Dialog_Alert)
          .setTitle(PlaceLabel.display(name)).setNegativeButton("Назад",(d,i)->showPlaces())
          .setNeutralButton("Удалить",(d,i)->{store.edit().remove(name).apply();showPlaces();})
          .setPositiveButton("Найти",(d,i)->{
              ViewGroup group=(ViewGroup)getParent();
              if(group==null)return;
              EditText field=group.findViewById(0x7f0b0612);
              if(field==null){Toast.makeText(getContext(),"Поиск пока недоступен",Toast.LENGTH_SHORT).show();return;}
              field.requestFocus();
              field.setText(PlaceLabel.display(store.getString(name,"")));
              field.setSelection(field.length());
          }).show();
    }
}
