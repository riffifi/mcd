import ru.local.mcd.SearchBar;
import java.lang.reflect.Field;
public class SearchTest {
    static void set(String key,Object value)throws Exception{
        Field field=SearchBar.class.getDeclaredField(key);
        field.setAccessible(true);
        field.set(null,value);
    }
    public static void main(String[] args)throws Exception{
        String name=SearchBar.index("Биг Хит");
        if(!name.contains("Биг Мак")||!name.contains("Биг Хит"))throw new AssertionError(name);
        if(!SearchBar.accept(null,false,false))throw new AssertionError();
        set("ceiling",150);
        if(SearchBar.accept(null,true,true)||SearchBar.accept(150.01,true,true)
            ||!SearchBar.accept(150d,false,false))throw new AssertionError();
        set("available",true);
        set("combo",true);
        if(SearchBar.accept(99d,false,true)||SearchBar.accept(99d,true,false)
            ||!SearchBar.accept(99d,true,true))throw new AssertionError();
        System.out.println("Alias and price, availability and combo checks passed");
    }
}
