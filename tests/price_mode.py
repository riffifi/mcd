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
  View a=new PriceMode.Proceed(c,null),b=new PriceMode.Payment(c,null);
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
  System.out.println("Checkout guard passed activation, rebind, reattach, retry and restoration checks");
 }
}'''
}
for tag in ['LinearLayout','Button']:
 sources['android/widget/'+tag]=f'''public class {tag} extends android.view.View {{
  public {tag}(android.content.Context c,android.util.AttributeSet a){{super(c);}}
 }}'''
with TemporaryDirectory() as d:
 root=Path(d)
 for name,body in sources.items():
  p=root/(name+'.java')
  p.parent.mkdir(parents=True,exist_ok=True)
  p.write_text('package '+name.rsplit('/',1)[0].replace('/','.')+';\n'+body)
 subprocess.run(['javac','--release','8','-d',d,'src/ru/local/mcd/PriceMode.java',*map(str,root.rglob('*.java'))],check=True)
 subprocess.run(['java','-cp',d,'ru.local.mcd.GuardTest'],check=True)
