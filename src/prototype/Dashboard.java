package prototype;

import android.content.Context;
import android.graphics.drawable.GradientDrawable;
import android.view.*;
import android.widget.*;
import android.util.AttributeSet;
import java.util.Calendar;

/** Standalone presentation layer. Route through the original bottom navigation. */
public final class Dashboard extends LinearLayout {
    private int dp(int n){ return Math.round(n*getResources().getDisplayMetrics().density); }
    private int res(String type,String name){
        return getResources().getIdentifier(name,type,getContext().getPackageName());
    }
    private GradientDrawable shape(int color,int radius){
        GradientDrawable g=new GradientDrawable();
        g.setColor(color); g.setCornerRadius(dp(radius));return g;
    }
    private TextView text(String label,int size,boolean bold){
        TextView v=new TextView(getContext());
        v.setTypeface(getResources().getFont(res("font",bold?"shell_bold":"shell_regular")));
        v.setTextSize(size);v.setTextColor(0xff252525);v.setText(label);
        v.setIncludeFontPadding(false);
        return v;
    }
    private void feedback(View view,int radius){
        view.setForeground(new android.graphics.drawable.RippleDrawable(
            android.content.res.ColorStateList.valueOf(0x20000000),null,shape(0xffffffff,radius)));
        view.setOnTouchListener((v,event)->{
            if(!android.animation.ValueAnimator.areAnimatorsEnabled())return false;
            int action=event.getActionMasked();
            if(action==MotionEvent.ACTION_DOWN||action==MotionEvent.ACTION_UP||action==MotionEvent.ACTION_CANCEL){
                float scale=action==MotionEvent.ACTION_DOWN?.975f:1f;
                v.animate().scaleX(scale).scaleY(scale).setDuration(scale==1f?160:80).start();
            }
            return false;
        });
    }
    private void route(String id){
        View tab=getRootView().findViewById(res("id",id));
        if(tab!=null && tab.isEnabled())tab.performClick();
    }
    private ImageView art(String name){
        ImageView image=new ImageView(getContext());
        image.setImageResource(res("drawable",name));
        image.setScaleType(ImageView.ScaleType.FIT_CENTER);
        return image;
    }
    private void tile(LinearLayout row,String title,String image,String destination){
        LinearLayout tile=new LinearLayout(getContext());
        tile.setGravity(Gravity.CENTER);
        tile.setBackground(shape(0xfff5f5f5,12));
        tile.addView(art(image),dp(36),dp(36));
        TextView label=text(title,14,true);
        label.setPadding(dp(6),0,0,0);
        tile.addView(label);
        feedback(tile,12);
        tile.setOnClickListener(v->route(destination));
        LayoutParams lp=new LayoutParams(0,dp(56),1);
        if(row.getChildCount()>0)lp.leftMargin=dp(10);
        row.addView(tile,lp);
    }
    public Dashboard(Context c,AttributeSet attrs){
        super(c,attrs);
        setOrientation(VERTICAL);
        setBackgroundColor(0xffffffff);
        setPadding(dp(16),dp(8),dp(16),dp(12));
        FrameLayout hero=new FrameLayout(c);
        hero.setBackground(shape(0xffffbc0d,18));
        hero.setClipToOutline(true);
        FrameLayout.LayoutParams pic=new FrameLayout.LayoutParams(dp(124),dp(124),Gravity.END|Gravity.CENTER_VERTICAL);
        pic.rightMargin=dp(3);
        hero.addView(art("shell_bag"),pic);
        LinearLayout copy=new LinearLayout(c);
        copy.setOrientation(VERTICAL);
        copy.setPadding(dp(17),dp(18),dp(121),dp(18));
        int hour=Calendar.getInstance().get(Calendar.HOUR_OF_DAY);
        TextView headline=text(hour<5?"Доброй ночи!":hour<12?"Доброе утро!":hour<18?"Добрый день!":"Добрый вечер!",25,true);
        headline.setAutoSizeTextTypeUniformWithConfiguration(16,25,1,android.util.TypedValue.COMPLEX_UNIT_SP);
        headline.setMaxLines(1);
        copy.addView(headline,-1,dp(35));
        TextView order=text("Сделать заказ",15,true);
        order.setTextColor(0xffffffff);
        order.setBackground(shape(0xff242424,9));
        order.setGravity(Gravity.CENTER);
        order.setPadding(dp(16),0,dp(16),0);
        LayoutParams button=new LayoutParams(-2,dp(44));button.topMargin=dp(16);
        copy.addView(order,button);
        hero.addView(copy,-1,-2);
        feedback(hero,18);
        hero.setOnClickListener(v->route("menuMenu"));
        addView(hero,-1,-2);
        LinearLayout row=new LinearLayout(c);
        tile(row,"Акции","shell_deal","menuOffers");
        tile(row,"Рядом","shell_place","menuMap");
        LayoutParams actions=new LayoutParams(-1,-2);actions.topMargin=dp(10);
        addView(row,actions);
    }
}
