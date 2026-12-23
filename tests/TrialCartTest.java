package ru.local.mcd;
public class TrialCartTest {
    public static void main(String[] args){
        TrialCart cart=new TrialCart();
        cart.change("A",1);cart.change("B",1);cart.change("A",1);
        if(cart.count("A")!=2||cart.total()!=3)throw new AssertionError();
        cart.change("B",-1);cart.change("B",-1);
        if(cart.names().size()!=1||cart.total()!=2||new TrialCart().total()!=0)throw new AssertionError();
        System.out.println("Trial cart quantities, removal and session isolation passed");
    }
}
