"""Exercise the actual checkout view subclasses against inert Android test doubles."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess

sources={
'android/util/AttributeSet':'public interface AttributeSet {}',
'android/view/MotionEvent':'public class MotionEvent {}',
'android/content/SharedPreferences':'''public class SharedPreferences {
 public interface OnSharedPreferenceChangeListener {void onSharedPreferenceChanged(SharedPreferences p,String key);}
 final java.util.Set<OnSharedPreferenceChangeListener> listeners=new java.util.HashSet<>();
 boolean value;
 public boolean getBoolean(String k,boolean fallback){return value;}
 public SharedPreferences edit(){return this;}
 public SharedPreferences putBoolean(String k,boolean v){value=v;return this;}
 public void apply(){for(OnSharedPreferenceChangeListener l:listeners)l.onSharedPreferenceChanged(this,"one_ruble");}
 public void registerOnSharedPreferenceChangeListener(OnSharedPreferenceChangeListener l){listeners.add(l);}
 public void unregisterOnSharedPreferenceChangeListener(OnSharedPreferenceChangeListener l){listeners.remove(l);}
}''',
'android/content/Context':'''public class Context {
 public static final int MODE_PRIVATE=0;
 final SharedPreferences prefs=new SharedPreferences();
 public SharedPreferences getSharedPreferences(String key,int mode){return prefs;}
}''',
'android/view/View':'''public class View {
 final android.content.Context c;
 boolean enabled=true;
 public View(android.content.Context c){this.c=c;}
 public android.content.Context getContext(){return c;}
 public View getRootView(){return this;}
 public View findViewById(int id){return null;}
 public boolean isShown(){return true;}
 public void setEnabled(boolean b){enabled=b;}
 public boolean isEnabled(){return enabled;}
 public void setAlpha(float a){}
 public boolean dispatchTouchEvent(MotionEvent e){return false;}
 public boolean performClick(){return true;}
 public boolean callOnClick(){return true;}
 protected void onAttachedToWindow(){}
 protected void onDetachedFromWindow(){}
 public void attach(){onAttachedToWindow();}
 public void detach(){onDetachedFromWindow();}
}''',
'android/widget/Toast':'''public class Toast {
 public static final int LENGTH_LONG=1;
 public static Toast makeText(android.content.Context c,String s,int n){return new Toast();}
 public void show(){}
}''',
'ru/local/mcd/GuardTest':'''import android.view.View;
public class GuardTest {
 static void blocked(View v){
  if(v.isEnabled()||v.performClick()||v.callOnClick()||!v.dispatchTouchEvent(null))throw new AssertionError();
 }
 public static void main(String[] args){
  android.content.Context c=new android.content.Context();
  View home=new View(c);
  View a=new PriceMode.Payment(c,null),b=new PriceMode.Payment(c,null);
  a.attach();b.attach();
  if(!a.isEnabled()||!b.isEnabled())throw new AssertionError();
  PriceMode.toggle(home);
  a.setEnabled(true);b.setEnabled(false);
  blocked(a);blocked(b);
  View retry=new PriceMode.Payment(c,null);
  retry.attach();blocked(retry);
  a.detach();a.attach();blocked(a);
  PriceMode.toggle(home);
  if(!a.isEnabled()||b.isEnabled()||!retry.isEnabled()||!a.performClick())throw new AssertionError();
  System.out.println("Payment guard passed activation, rebind, reattach, retry and restoration checks");
 }
}'''
}
for tag in ['LinearLayout','Button']:
 sources['android/widget/'+tag]=f'''public class {tag} extends android.view.View {{
  public {tag}(android.content.Context c,android.util.AttributeSet a){{super(c);}}
 }}'''
sources['android/view/View']=sources['android/view/View'].replace('public View findViewById(int id){return null;}','''public <T extends View> T findViewById(int id){return null;}
 public int id;
 public int getId(){return id;}
 public ViewParent parent;
 public ViewParent getParent(){return parent;}
 public void invalidate(){}
 public void postInvalidate(){}''')
sources['android/view/ViewParent']='public interface ViewParent { ViewParent getParent(); }'
sources['android/view/ViewGroup']='''public class ViewGroup extends View implements ViewParent {
 public ViewGroup(android.content.Context c){super(c);}
 public View qty;
 @SuppressWarnings("unchecked") public <T extends View> T findViewById(int id){return (T)qty;}
}'''
sources['android/view/Gravity']='''public class Gravity {
 public static final int HORIZONTAL_GRAVITY_MASK=7,CENTER_HORIZONTAL=1,RIGHT=5;
 public static int getAbsoluteGravity(int a,int b){return a;}
}'''
sources['android/graphics/Paint']='''public class Paint {
 public void set(Paint p){}
 public void setColor(int c){}
 public float measureText(String s){return 10;}
 public float getTextSize(){return 12;}
 public void setTextSize(float size){}
}'''
sources['android/graphics/Canvas']='''public class Canvas {
 public String text="";
 public void drawText(String s,float x,float y,Paint p){text=s;}
}'''
sources['android/widget/TextView']='''import android.graphics.*;
public class TextView extends android.view.View {
 public TextView(android.content.Context c,android.util.AttributeSet a){super(c);}
 public String text="120 ₽";
 public String getText(){return text;}
 public int length(){return text.length();}
 public int getWidth(){return 100;}
 public int getPaddingLeft(){return 0;}
 public int getPaddingRight(){return 0;}
 public int getGravity(){return 0;}
 public int getLayoutDirection(){return 0;}
 public int getCurrentTextColor(){return 0;}
 public int getBaseline(){return 20;}
 public Paint getPaint(){return new Paint();}
 protected void onDraw(Canvas c){c.text=text;}
}'''
sources['ru/local/mcd/GuardTest']=sources['ru/local/mcd/GuardTest'].replace('  a.setEnabled(true);','''  MenuPrice price=new MenuPrice(c,null);
  android.graphics.Canvas out=new android.graphics.Canvas();
  price.id=0x7f0b0929;price.onDraw(out);
  if(!"1 ₽".equals(out.text))throw new AssertionError();
  android.view.ViewGroup row=new android.view.ViewGroup(c);
  android.widget.TextView qty=new android.widget.TextView(c,null);
  qty.text="3";row.qty=qty;price.parent=row;
  price.id=0x7f0b081a;price.onDraw(out);
  if(!"3 ₽".equals(out.text))throw new AssertionError();
  for(int id:new int[]{0x7f0b0872,0x7f0b08e5,0x7f0b0983,0x7f0b09d2,0x7f0b09d4,0x7f0b09d3}){
   price.id=id;
   for(int n:new int[]{0,1,3,12,2}){
    MenuPrice.observeUnits(n);price.onDraw(out);
    if(!(n==0?"—":n+" ₽").equals(out.text))throw new AssertionError();
   }
  }
  a.setEnabled(true);''').replace('  if(!a.isEnabled()||b.isEnabled()', '''  price.onDraw(out);
  if(!"120 ₽".equals(out.text))throw new AssertionError();
  System.out.println("Unit, row, pickup, delivery, subtotal and original price checks passed");
  if(!a.isEnabled()||b.isEnabled()''')
with TemporaryDirectory() as d:
 root=Path(d)
 for name,body in sources.items():
  p=root/(name+'.java')
  p.parent.mkdir(parents=True,exist_ok=True)
  p.write_text('package '+name.rsplit('/',1)[0].replace('/','.')+';\n'+body)
 subprocess.run(['javac','--release','8','-d',d,'src/ru/local/mcd/PriceMode.java','src/ru/local/mcd/MenuPrice.java',*map(str,root.rglob('*.java'))],check=True)
 subprocess.run(['java','-cp',d,'ru.local.mcd.GuardTest'],check=True)
