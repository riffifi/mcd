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
    private final TrialCart cart=new TrialCart();
    private TextView cartButton;
    private FrameLayout shield;
    private LinearLayout panel;
    private int dp(int n){return Math.round(n*getContext().getResources().getDisplayMetrics().density);}
    private TextView label(String text,int size,int bg){
        TextView t=new TextView(getContext());
        t.setText(text);
        t.setGravity(Gravity.CENTER);
        t.setTextSize(size);
        t.setTypeface(getContext().getResources().getFont(0x7f090001));
        t.setTextColor(0xff222222);
        android.graphics.drawable.GradientDrawable shape=new android.graphics.drawable.GradientDrawable();
        shape.setCornerRadius(dp(22));
        shape.setColor(bg);
        t.setBackground(shape);
        t.setPadding(dp(12),dp(10),dp(12),dp(10));
        return t;
    }
    private void update(){
        cartButton.setText("Демо  ·  Корзина   "+cart.total()+" ₽");
    }
    private void select(MotionEvent e){
        int x=(int)e.getRawX(), y=(int)e.getRawY();
        android.graphics.Rect rect=new android.graphics.Rect();
        int[] origin=new int[2];
        list.getRootView().getLocationOnScreen(origin);
        x-=origin[0];y-=origin[1];
        for(int i=0;i<list.getChildCount();i++){
            View card=list.getChildAt(i);
            if(!card.getGlobalVisibleRect(rect)||!rect.contains(x,y))continue;
            if(!(card.findViewById(0x7f0b0929) instanceof MenuPrice))continue;
            TextView name=card.findViewById(0x7f0b09c2);
            if(name==null||name.length()==0)return;
            TextView size=card.findViewById(0x7f0b096f);
            String item=name.getText().toString();
            if(size!=null&&size.isShown()&&size.length()>0)item+=" · "+size.getText();
            View minus=card.findViewById(0x7f0b00e1);
            cart.change(item,minus!=null&&minus.getGlobalVisibleRect(rect)&&rect.contains(x,y)?-1:1);
            update();
            cartButton.animate().cancel();
            cartButton.setScaleX(.92f);
            cartButton.animate().scaleX(1).setDuration(180).start();
            cartButton.announceForAccessibility(item+", "+cart.count(item)+" шт.");
            return;
        }
    }
    private void showCart(){
        scroller.forceFinished(true);
        panel.setVisibility(View.VISIBLE);
        panel.removeAllViews();
        TextView back=label("‹   В меню       Корзина · Демо",19,Color.WHITE);
        back.setOnClickListener(v->panel.setVisibility(View.GONE));
        panel.addView(back,-1,dp(64));
        ScrollView scroll=new ScrollView(getContext());
        LinearLayout rows=new LinearLayout(getContext());
        rows.setOrientation(LinearLayout.VERTICAL);
        scroll.addView(rows);
        panel.addView(scroll,new LinearLayout.LayoutParams(-1,0,1));
        if(cart.total()==0)rows.addView(label("Нажмите на блюдо в меню, чтобы добавить его за 1 ₽",16,0xfff6f6f6));
        for(String name:cart.names()){
            LinearLayout row=new LinearLayout(getContext());
            row.setGravity(Gravity.CENTER_VERTICAL);
            TextView title=label(name+"\n"+cart.count(name)+" ₽",15,Color.WHITE);
            title.setGravity(Gravity.START);
            row.addView(title,new LinearLayout.LayoutParams(0,-2,1));
            for(int delta:new int[]{-1,1}){
                if(delta==1)row.addView(label(""+cart.count(name),16,Color.WHITE));
                TextView button=label(delta>0?"+":"−",19,0xffffbc0d);
                button.setOnClickListener(v->{cart.change(name,delta);update();showCart();});
                row.addView(button,dp(46),dp(46));
            }
            rows.addView(row,-1,-2);
        }
        panel.addView(label("Итого   "+cart.total()+" ₽",23,Color.WHITE),-1,-2);
        TextView disabled=label("Оплата недоступна в деморежиме",15,0xffeeeeee);
        disabled.setEnabled(false);
        disabled.setTextColor(0xff606060);
        panel.addView(disabled,-1,dp(58));
    }
    @Override public void onBackPressed(){
        if(panel.isShown())panel.setVisibility(View.GONE);
        else super.onBackPressed();
    }
    private MenuPreview(ViewGroup menu){
        super(menu.getContext(),android.R.style.Theme_Material_Light_NoActionBar);
        list=menu;
        scroller=new OverScroller(getContext());
        Window window=getWindow();
        window.setBackgroundDrawable(new ColorDrawable(Color.TRANSPARENT));
        window.clearFlags(WindowManager.LayoutParams.FLAG_DIM_BEHIND);
        shield=new FrameLayout(getContext());
        shield.setOnApplyWindowInsetsListener((v,insets)->{
            v.setPadding(0,insets.getSystemWindowInsetTop(),0,insets.getSystemWindowInsetBottom());
            return insets;
        });
        GestureDetector gestures=new GestureDetector(getContext(),new GestureDetector.SimpleOnGestureListener(){
            public boolean onSingleTapUp(MotionEvent e){select(e);return true;}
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
        LinearLayout dock=new LinearLayout(getContext());
        dock.setGravity(Gravity.CENTER);
        cartButton=label("",15,0xffffbc0d);
        update();
        cartButton.setOnClickListener(v->showCart());
        dock.addView(cartButton,-2,dp(46));
        TextView exit=label("×",22,0xff292929);
        exit.setTextColor(Color.WHITE);
        exit.setContentDescription("Выйти из деморежима");
        exit.setOnClickListener(v->dismiss());
        LinearLayout.LayoutParams close=new LinearLayout.LayoutParams(dp(46),dp(46));
        close.leftMargin=dp(8);
        dock.addView(exit,close);
        shield.addView(dock,new FrameLayout.LayoutParams(-1,dp(64),Gravity.BOTTOM));
        panel=new LinearLayout(getContext());
        panel.setOrientation(LinearLayout.VERTICAL);
        panel.setPadding(dp(14),dp(12),dp(14),dp(18));
        panel.setBackgroundColor(Color.WHITE);
        panel.setClickable(true);
        panel.setVisibility(View.GONE);
        shield.addView(panel,-1,-1);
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
