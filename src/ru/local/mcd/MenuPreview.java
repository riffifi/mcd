package ru.local.mcd;

import android.app.Dialog;
import android.graphics.Color;
import android.graphics.drawable.ColorDrawable;
import android.view.*;
import android.widget.*;
import java.lang.ref.WeakReference;

/** A modal window keeps all taps and keyboard events away from the live order UI. */
final class MenuPreview extends Dialog {
    private static WeakReference<MenuPreview> current=new WeakReference<>(null);
    private final ViewGroup list;
    private final OverScroller scroller;
    private int last;
    static boolean covers(View price){
        MenuPreview d=current.get();
        if(d==null||!d.isShowing())return false;
        for(ViewParent v=price.getParent();v!=null;v=v.getParent())if(v==d.list)return true;
        return false;
    }
    static void open(View home){
        View root=home.getRootView();
        View menu=root.findViewById(0x7f0b04d8);
        if(menu==null||!menu.isShown()||!menu.performClick()){
            Toast.makeText(home.getContext(),"Меню недоступно",Toast.LENGTH_SHORT).show();
            return;
        }
        root.postDelayed(()->awaitMenu(root,20),300);
    }
    private static void awaitMenu(View root,int tries){
        if(!root.isAttachedToWindow())return;
        View list=root.findViewWithTag("OrderingMenuFragment");
        if(list instanceof ViewGroup && list.isShown() && root.hasWindowFocus()){
            new MenuPreview((ViewGroup)list).show();
        }else if(tries>0){
            root.postDelayed(()->awaitMenu(root,tries-1),150);
        }else Toast.makeText(root.getContext(),"Откройте меню ресторана и повторите",Toast.LENGTH_LONG).show();
    }
    private void refresh(View v){
        if(v instanceof MenuPrice)v.invalidate();
        if(v instanceof ViewGroup){
            ViewGroup group=(ViewGroup)v;
            for(int i=0;i<group.getChildCount();i++)refresh(group.getChildAt(i));
        }
    }
    private final Runnable animate=new Runnable(){
        public void run(){
            if(!isShowing()||!scroller.computeScrollOffset())return;
            int y=scroller.getCurrY();
            list.scrollBy(0,y-last);
            last=y;
            list.postOnAnimation(this);
        }
    };
    private final ViewTreeObserver.OnGlobalLayoutListener check=()->checkList();
    private void checkList(){if(!list.isShown())dismiss();}
    private MenuPreview(ViewGroup menu){
        super(menu.getContext(),android.R.style.Theme_Material_Light_NoActionBar);
        list=menu;
        scroller=new OverScroller(getContext());
        Window window=getWindow();
        window.setBackgroundDrawable(new ColorDrawable(Color.TRANSPARENT));
        window.clearFlags(WindowManager.LayoutParams.FLAG_DIM_BEHIND);
        FrameLayout shield=new FrameLayout(getContext());
        shield.setOnApplyWindowInsetsListener((v,insets)->{
            v.setPadding(0,insets.getSystemWindowInsetTop(),0,insets.getSystemWindowInsetBottom());
            return insets;
        });
        GestureDetector gestures=new GestureDetector(getContext(),new GestureDetector.SimpleOnGestureListener(){
            public boolean onDown(MotionEvent e){scroller.forceFinished(true);return true;}
            public boolean onScroll(MotionEvent a,MotionEvent b,float dx,float dy){
                list.scrollBy(0,Math.round(dy));return true;
            }
            public boolean onFling(MotionEvent a,MotionEvent b,float vx,float vy){
                last=0;
                scroller.fling(0,0,0,(int)-vy,0,0,-100000,100000);
                list.postOnAnimation(animate);
                return true;
            }
        });
        shield.setOnTouchListener((v,e)->{gestures.onTouchEvent(e);return true;});
        TextView exit=new TextView(getContext());
        exit.setText("ДЕМО   ·   1 ₽     Заказ недоступен     Выйти ×");
        exit.setGravity(Gravity.CENTER);
        exit.setTextSize(15);
        exit.setTypeface(getContext().getResources().getFont(0x7f090001));
        exit.setTextColor(0xff242424);
        exit.setBackgroundColor(0xffffbc0d);
        exit.setOnClickListener(v->dismiss());
        int height=Math.round(64*getContext().getResources().getDisplayMetrics().density);
        shield.addView(exit,new FrameLayout.LayoutParams(-1,height,Gravity.BOTTOM));
        setContentView(shield);
        window.setLayout(-1,-1);
        setOnShowListener(d->{
            current=new WeakReference<>(this);
            list.getViewTreeObserver().addOnGlobalLayoutListener(check);
            refresh(list);
        });
        setOnDismissListener(d->{
            if(current.get()==this)current.clear();
            list.removeCallbacks(animate);
            list.getViewTreeObserver().removeOnGlobalLayoutListener(check);
            refresh(list);
        });
    }
}
