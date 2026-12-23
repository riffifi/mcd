package ru.local.mcd;

import java.util.*;

final class TrialCart {
    private final Map<String,Integer> items=new LinkedHashMap<>();
    int count(String name){return items.getOrDefault(name,0);}
    List<String> names(){return new ArrayList<>(items.keySet());}
    void change(String name,int delta){
        int qty=count(name)+delta;
        if(qty<=0)items.remove(name);
        else items.put(name,Math.min(qty,99));
    }
    int total(){
        int sum=0;
        for(int n:items.values())sum+=n;
        return sum;
    }
}
