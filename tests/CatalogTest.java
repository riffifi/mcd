import ru.local.mcd.CatalogNames;
import java.io.*;
public class CatalogTest {
    public static void main(String[] args) throws Exception {
        BufferedReader in = new BufferedReader(new InputStreamReader(System.in,"UTF-8"));
        int count=0;
        if(!"Биг Мак в Зимнем МакКомбо".equals(CatalogNames.display("Биг Хит в Зимнем Комбо"))) throw new AssertionError("Winter promo");
        for (String name; (name=in.readLine())!=null; ) {
            String expected=in.readLine();
            String actual=CatalogNames.display(name);
            if (!actual.equals(expected) || !actual.equals(CatalogNames.display(actual)))
                throw new AssertionError(name+" -> "+actual+" expected "+expected);
            count++;
        }
        System.out.println(count+" title cases passed");
    }
}
