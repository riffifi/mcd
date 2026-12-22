import ru.local.mcd.ProductCopy;
import java.io.*;
public class ProductCopyTest {
    public static void main(String[] args) throws Exception {
        BufferedReader in=new BufferedReader(new InputStreamReader(System.in,"UTF-8"));
        int count=0;
        for(String s;(s=in.readLine())!=null;){
            StringBuilder result=new StringBuilder();
            int[] links={0};
            ProductCopy.format(s,(part,href)->{
                if(href!=null)links[0]++;
                if(href==null) result.append(part);
                else if(href.equals("https://promo.vkusnoitochka.ru/"))result.append("на сайт promo.vkusnoitochka.ru");
                else if(href.equals("https://vkusnoitochka.ru/"))result.append("на\u00a0vkusnoitochka.ru");
                else throw new AssertionError(href);
            });
            if(links[0]!=1 || !result.toString().equals(s))throw new AssertionError(s);
            count++;
        }
        if(count!=36) throw new AssertionError(count);
        for(String s:new String[]{"на сайт promo.vkusnoitochka.ru.evil","на vkusnoitochka.ru/path","https://vkusnoitochka.ru","на vkusnoitochka.ru?query"}){
            ProductCopy.format(s,(part,href)->{if(href!=null)throw new AssertionError(part);});
        }
        System.out.println(count+" product references checked");
    }
}
