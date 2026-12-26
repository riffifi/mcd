"""Run the exact key and toggle methods against a local fake preference store."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess

source=Path('src/prototype/SavedPlaces.java').read_text()
def method(name):
 start=source.index(name)
 end=source.index('\n    }',start)+6
 return source[start:end]
test="""import java.util.*;
class PlacesTest {
 static class Store extends HashMap<String,String>{
  Store edit(){return this;}
  void apply(){}
  Store putString(String key,String value){put(key,value);return this;}
  Store remove(String key){super.remove(key);return this;}
  boolean contains(String key){return containsKey(key);}
 }
 Store store=new Store();
 String address="",city="",last;
 String read(String s){return s.trim();}
 void refresh(){}
"""+method('private String key()')+method('private void toggle()')+"""
 void run(){
  toggle();assert store.isEmpty();
  city="Город А";address="Улица 1";toggle();
  assert store.get("Город А, Улица 1").equals("Улица 1");
  city="Город Б";toggle();assert store.size()==2;
  toggle();assert store.size()==1;
  city="Город А";address="Город А, Улица 1";toggle();assert store.isEmpty();
  city="";address="  Улица 2 ";toggle();assert store.get("Улица 2").equals("Улица 2");
 }
 public static void main(String[] args){new PlacesTest().run();}
}
"""
with TemporaryDirectory() as d:
 p=Path(d)/'PlacesTest.java'
 p.write_text(test)
 subprocess.run(['javac',p],check=True)
 subprocess.run(['java','-ea','-cp',d,'PlacesTest'],check=True)
print("Synthetic favorite keys, city distinction, save, remove and empty state passed")
