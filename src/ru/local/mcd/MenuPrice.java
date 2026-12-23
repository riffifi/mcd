package ru.local.mcd;

import android.content.Context;
import android.graphics.Canvas;
import android.graphics.Paint;
import android.util.AttributeSet;
import android.view.*;
import android.widget.TextView;
import java.util.concurrent.CopyOnWriteArraySet;

/** Draw a local preview without replacing bound restaurant data or touching orders. */
public final class MenuPrice extends TextView {
    private static volatile int units;
    private static final CopyOnWriteArraySet<MenuPrice> totals=new CopyOnWriteArraySet<>();
    private final PriceMode.Watch watch=new PriceMode.Watch(this,this::invalidate);
    private final Paint ink=new Paint();
    public MenuPrice(Context c,AttributeSet a){super(c,a);}
    public static void observeUnits(int value){
        if(value==units)return;
        units=value;
        for(MenuPrice v:totals)v.postInvalidate();
    }
    @Override protected void onAttachedToWindow(){
        super.onAttachedToWindow();
        watch.attach();
        if(isTotal())totals.add(this);
    }
    @Override protected void onDetachedFromWindow(){
        watch.detach();
        totals.remove(this);
        super.onDetachedFromWindow();
    }
    private boolean isTotal(){
        int id=getId();
        return id==0x7f0b0872||id==0x7f0b08e5||id==0x7f0b0983||id==0x7f0b09d3
            ||id==0x7f0b09d2||id==0x7f0b09d4;
    }
    private int quantity(int id){
        ViewParent parent=getParent();
        for(int i=0;i<4 && parent instanceof ViewGroup;i++,parent=parent.getParent()){
            ViewGroup group=(ViewGroup)parent;
            if(group.getClass().getName().contains("RecyclerView"))break;
            TextView field=group.findViewById(id);
            if(field==null)continue;
            try{return Math.max(1,Integer.parseInt(field.getText().toString().trim()));}
            catch(NumberFormatException ignored){break;}
        }
        return 1;
    }
    private String preview(){
        if(isTotal())return units>0?units+" ₽":"—";
        switch(getId()){
            case 0x7f0b0871: case 0x7f0b08e4:return "Без оплаты";
            case 0x7f0b09d5:return "Демо";
            case 0x7f0b09da: case 0x7f0b0984:return "Тестовая сумма";
            case 0x7f0b08f7:return "";
            case 0x7f0b081a:return quantity(0x7f0b085d)+" ₽";
            case 0x7f0b09d9:return quantity(0x7f0b094b)+" ₽";
            case 0x7f0b0811:return "+1 ₽";
            default:return "1 ₽";
        }
    }
    @Override protected void onDraw(Canvas canvas){
        if(!PriceMode.active(getContext())||length()==0){super.onDraw(canvas);return;}
        String label=preview();
        float width=getWidth()-getPaddingLeft()-getPaddingRight();
        if(label.isEmpty()||width<=0)return;
        ink.set(getPaint());
        ink.setColor(getCurrentTextColor());
        ink.setTextSize(ink.getTextSize()*Math.min(1f,width/ink.measureText(label)));
        float x=getPaddingLeft();
        int align=Gravity.getAbsoluteGravity(getGravity(),getLayoutDirection())&Gravity.HORIZONTAL_GRAVITY_MASK;
        if(align==Gravity.CENTER_HORIZONTAL)x+=(width-ink.measureText(label))/2;
        else if(align==Gravity.RIGHT)x+=width-ink.measureText(label);
        canvas.drawText(label,x,getBaseline(),ink);
    }
}
