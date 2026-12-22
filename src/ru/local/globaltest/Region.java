package ru.local.globaltest;
import android.app.*;
import android.content.*;
import android.content.res.*;
import android.os.*;
import android.graphics.*;
import android.graphics.drawable.*;
import android.text.*;
import android.view.*;
import android.widget.*;
import java.util.*;
import java.io.*;
import org.json.*;

public class Region extends Activity {
    static final int ink=0xff252525,gold=0xffffbc0d;
    JSONObject data;
    SharedPreferences prefs;
    LinearLayout root;
    boolean picker,places;
    ListView list;
    EditText query;
    ArrayList<JSONObject> source=new ArrayList<>(),shown=new ArrayList<>();
    String category="";
    int dp(int n){return Math.round(n*getResources().getDisplayMetrics().density);}
    @Override protected void attachBaseContext(Context base){
        Configuration conf=new Configuration(base.getResources().getConfiguration());
        conf.setLocale(Locale.forLanguageTag("ru-RU"));
        super.attachBaseContext(base.createConfigurationContext(conf));
    }
    public void onCreate(Bundle b){
        super.onCreate(b);
        prefs=getSharedPreferences("region",MODE_PRIVATE);
        getWindow().getDecorView().setSystemUiVisibility(0x2010);
        if("RU".equals(prefs.getString("market",""))) show(false); else choose();
    }
    void page(){
        root=new LinearLayout(this);root.setOrientation(1);root.setBackgroundColor(Color.WHITE);
        root.setOnApplyWindowInsetsListener((v,i)->{v.setPadding(i.getSystemWindowInsetLeft(),i.getSystemWindowInsetTop(),i.getSystemWindowInsetRight(),i.getSystemWindowInsetBottom());return i;});
        setContentView(root);
    }
    TextView text(String s,int size,boolean bold){
        TextView t=new TextView(this); t.setText(s); t.setTextSize(size); t.setTextColor(ink);
        t.setGravity(Gravity.CENTER_VERTICAL);t.setPadding(dp(18),dp(6),dp(18),dp(6));
        if(bold)t.setTypeface(Typeface.DEFAULT_BOLD); return t;
    }
    TextView button(String s,boolean active,View.OnClickListener click){
        TextView t=text(s,15,true);t.setGravity(Gravity.CENTER);t.setMinHeight(dp(46));
        GradientDrawable bg=new GradientDrawable();bg.setCornerRadius(dp(18));bg.setColor(active?gold:0xfff4f4f4);
        t.setBackground(bg);t.setOnClickListener(click);return t;
    }
    ImageView image(int id){
        ImageView v=new ImageView(this);v.setImageResource(id);v.setScaleType(ImageView.ScaleType.FIT_CENTER);return v;
    }
    void choose(){
        picker=true;page();
        root.addView(image(R.drawable.im_mcd_golden_arches),-1,dp(45));
        ImageView art=image(R.drawable.im_wide_welcome_market_ru);
        root.addView(art,new LinearLayout.LayoutParams(-1,0,1));
        art.setAlpha(0f);art.animate().alpha(1f).setDuration(320).start();
        root.addView(text(getString(R.string.apphome_select_country_label),27,true));
        root.addView(text("Неофициальный справочник · Без заказа",14,false));
        add(button("Россия   ·   Русский   ·   ₽",true,v->{prefs.edit().putString("market","RU").apply();show(false);}));
        add(button("Открыть глобальное приложение",false,v->{
            prefs.edit().remove("market").apply();
            Intent launch=getPackageManager().getLaunchIntentForPackage("com.mcdonalds.mobileapp");
            if(launch!=null)startActivity(launch);
            else Toast.makeText(this,"Глобальное приложение не установлено",Toast.LENGTH_LONG).show();
        }));
    }
    void add(View v){
        LinearLayout.LayoutParams p=new LinearLayout.LayoutParams(-1,-2);p.setMargins(dp(18),dp(7),dp(18),dp(12));root.addView(v,p);
    }
    void show(boolean mode){
        picker=false;places=mode;page();
        if(data==null){
            root.addView(text("Загружаем меню…",20,true));
            new Thread(()->{
                try(InputStream f=getAssets().open("ru.json");ByteArrayOutputStream o=new ByteArrayOutputStream()){
                    byte[] buf=new byte[32768];int n;while((n=f.read(buf))!=-1)o.write(buf,0,n);
                    JSONObject j=new JSONObject(o.toString("UTF-8"));
                    runOnUiThread(()->{if(!isDestroyed()){data=j;if(!picker)show(mode);}});
                }catch(Exception e){runOnUiThread(()->{choose();Toast.makeText(this,"Ошибка каталога",1).show();});}
            }).start(); return;
        }
        LinearLayout head=new LinearLayout(this);head.setGravity(Gravity.CENTER_VERTICAL);head.setPadding(dp(16),dp(6),dp(12),dp(6));
        head.addView(image(R.drawable.im_mcd_golden_arches),dp(42),dp(38));
        head.addView(text(places?"Рестораны":"Меню",24,true),new LinearLayout.LayoutParams(0,-2,1));
        head.addView(button("Россия ▾",false,v->choose()));root.addView(head);
        query=new EditText(this);query.setSingleLine();query.setHint(places?"Город или адрес":"Найти блюдо");query.setTextSize(16);add(query);
        category="";
        if(!places){
            HorizontalScrollView bar=new HorizontalScrollView(this);bar.setHorizontalScrollBarEnabled(false);
            LinearLayout chips=new LinearLayout(this);bar.addView(chips);root.addView(bar);
            LinkedHashSet<String> names=new LinkedHashSet<>(Arrays.asList("Все","Говядина","Курица","МакМаффин","Хэппи Мил"));
            JSONArray groups=data.optJSONArray("categories");
            for(int i=0;i<groups.length();i++){
                JSONObject g=groups.optJSONObject(i);
                if(g.optJSONArray("products").length()>0)names.add(g.optString("title"));
            }
            for(String title:names){
                TextView b=button(title,title.equals("Все"),v->{
                    category=title.equals("Все")?"":title;
                    for(int i=0;i<chips.getChildCount();i++){
                        View c=chips.getChildAt(i);((GradientDrawable)c.getBackground()).setColor(c==v?gold:0xfff4f4f4);
                    }
                    load();
                });
                LinearLayout.LayoutParams p=new LinearLayout.LayoutParams(-2,-2);p.leftMargin=dp(8);chips.addView(b,p);
            }
        }
        root.addView(text(places?"Справочник офлайн · график может измениться":"Цены в ₽ приведены для примера · заказ недоступен",12,false));
        list=new ListView(this);list.setDividerHeight(1);
        root.addView(list,new LinearLayout.LayoutParams(-1,0,1));
        TextView empty=text("Ничего не найдено",17,true);root.addView(empty);list.setEmptyView(empty);
        list.setOnItemClickListener((p,v,i,id)->detail(shown.get(i)));
        query.addTextChangedListener(new TextWatcher(){
            public void beforeTextChanged(CharSequence s,int a,int b,int c){}
            public void onTextChanged(CharSequence s,int a,int b,int c){}
            public void afterTextChanged(Editable s){filter();}
        });
        LinearLayout nav=new LinearLayout(this);nav.setPadding(dp(10),dp(6),dp(10),dp(8));
        nav.addView(button("Меню",!places,v->show(false)),new LinearLayout.LayoutParams(0,-2,1));
        nav.addView(button("Рестораны",places,v->show(true)),new LinearLayout.LayoutParams(0,-2,1));root.addView(nav);
        load();
    }
    void load(){
        source.clear();
        JSONArray a=data.optJSONArray(places?"restaurants":"categories");Set<String> seen=new HashSet<>();
        for(int i=0;i<a.length();i++){
            JSONObject row=a.optJSONObject(i);
            if(places){source.add(row);continue;}
            if(!category.isEmpty()&&!category.equals(row.optString("title")))continue;
            JSONArray ids=row.optJSONArray("products");
            for(int j=0;j<ids.length();j++){
                JSONObject item=data.optJSONObject("products").optJSONObject(ids.optString(j));
                if(seen.add(item.optString("name")))source.add(item);
            }
        }
        if(!places && category.isEmpty()){
            JSONObject prices=data.optJSONObject("prices");
            source.sort((first,b)->Integer.compare(prices.has(title(first))?0:1,prices.has(title(b))?0:1));
        }
        filter();
    }
    String title(JSONObject o){return places?o.optString("city")+" · "+o.optString("address"):o.optString("name");}
    String note(JSONObject o){
        if(places)return o.optBoolean("temporarilyClosed")?"Временно закрыт":o.optBoolean("openingSoon")?"Скоро открытие":"Посмотреть на карте";
        int price=data.optJSONObject("prices").optInt(title(o));
        return price>0?price+" ₽ · "+data.optString("priceSource"):"";
    }
    String normalized(String s){return s.toLowerCase(Locale.ROOT).replace('ё','е').trim();}
    void filter(){
        shown.clear();String key=normalized(query.getText().toString());
        for(JSONObject o:source)if(normalized(title(o)).contains(key))shown.add(o);
        list.setAdapter(new BaseAdapter(){
            public int getCount(){return shown.size();}
            public Object getItem(int i){return shown.get(i);}
            public long getItemId(int i){return i;}
            public View getView(int i,View old,ViewGroup p){
                LinearLayout row=(LinearLayout)old;
                if(row==null){
                    row=new LinearLayout(Region.this);row.setGravity(Gravity.CENTER_VERTICAL);
                    row.setPadding(dp(16),dp(9),dp(8),dp(9));
                    row.addView(new ImageView(Region.this),dp(32),dp(32));
                    LinearLayout col=new LinearLayout(Region.this);col.setOrientation(1);
                    col.addView(text("",16,true));col.addView(text("",13,false));row.addView(col,new LinearLayout.LayoutParams(0,-2,1));
                }
                String n=normalized(title(shown.get(i)));
                int icon=places?R.drawable.ic_location_color_filled_32:
                    n.matches(".*(кофе|капучино|латте|американо|чай |эспрессо).*")?R.drawable.ic_mccafe_color_filled_32:
                    n.contains("картофель")?R.drawable.ic_fries_color_filled_32:
                    n.matches(".*(бургер|биг мак|роял|биг тейсти|макчикен).*")?R.drawable.ic_single_item_hamburger_color_filled_32:R.drawable.ic_food_color_filled_32;
                ((ImageView)row.getChildAt(0)).setImageResource(icon);
                LinearLayout col=(LinearLayout)row.getChildAt(1);
                ((TextView)col.getChildAt(0)).setText(title(shown.get(i)));
                TextView sub=(TextView)col.getChildAt(1);sub.setText(note(shown.get(i)));sub.setVisibility(sub.length()==0?View.GONE:View.VISIBLE);
                return row;
            }
        });
    }
    void detail(JSONObject o){
        AlertDialog.Builder d=new AlertDialog.Builder(this).setTitle(title(o)).setNegativeButton("Закрыть",null);
        if(places){
            JSONObject l=o.optJSONObject("location");String point=l.optString("lat")+","+l.optString("lon");
            String info=point;
            for(String[] pair:new String[][]{{"breakfast","МакЗавтрак"},{"mccafe","МакКафе"},{"tableService","За столом"},{"delivery","Доставка"}})
                if(o.optBoolean(pair[0]))info+="\n"+pair[1];
            d.setMessage(info).setPositiveButton("На карте",(dialog,i)->{
                try{startActivity(new Intent(Intent.ACTION_VIEW,android.net.Uri.parse("geo:"+point+"?q="+point)));}
                catch(ActivityNotFoundException e){Toast.makeText(this,"Карты не установлены",0).show();}
            });
        }else d.setMessage(o.optString("description","")+"\n\n"+note(o));
        d.show();
    }
}
