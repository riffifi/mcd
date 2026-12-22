import ru.local.mcd.Referral;
public class ReferralTest {
 public static void main(String[] args) {
  for(String name : new String[]{"Вкусно – и точка","Вкусно — и точка","Вкусно и точка","ВКУСНО-И ТОЧКА"}) {
    String sample="Введи ABC123 во «"+name+"» до 31.12 и получи 50 бонусов!";
    if(!Referral.reward(sample).equals("Введи ABC123 в «Макдоналдс» до 31.12 и получи 50 бонусов!"))throw new AssertionError(name);
  }
  if(!Referral.download("example").contains("https://github.com/riffifi/mcd/releases/latest/download/McDonalds-RU.apk"))throw new AssertionError();
  if(!Referral.reward("Активируй в приложении").equals("Активируй в приложении"))throw new AssertionError();
  System.out.println("Referral message examples passed");
 }
}
