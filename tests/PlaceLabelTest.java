import prototype.PlaceLabel;
public class PlaceLabelTest {
    static void check(String raw,String expected){
        if(!PlaceLabel.display(raw).equals(expected))throw new AssertionError(raw);
    }
    public static void main(String[] args){
        check("г Лесной, Лесной, г. Лесной, ул. Мира, 2","Лесной, ул. Мира, 2");
        check("город Тестов, г.Тестов, пл. Мира","Тестов, пл. Мира");
        check("Лесной, Лесной проспект, 2","Лесной, Лесной проспект, 2");
        check("Гатчина, ул. Мира","Гатчина, ул. Мира");
        check("Городок","Городок");
        System.out.println("Favorite address formatting passed");
    }
}
