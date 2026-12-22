package ru.local.mcd;

import android.content.Context;
import android.graphics.Canvas;
import android.graphics.Paint;
import android.text.SpannableString;
import android.text.Spanned;
import android.text.style.ReplacementSpan;
import android.util.AttributeSet;
import android.util.TypedValue;
import android.view.View;
import android.view.ViewGroup;
import android.view.ViewTreeObserver;
import android.widget.TextView;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/** Local to the home screen. No persisted user data or requests. */
public final class Greeting extends View implements ViewTreeObserver.OnGlobalLayoutListener {
    private static final Pattern LINE = Pattern.compile("^(?:Доброе утро|Добрый день|Добрый вечер|Доброй ночи)(?:,\\s*(.+?))?[!！]?$");
    private DevMenu devMenu;
    public Greeting(Context c, AttributeSet attrs) { super(c,attrs); }
    @Override protected void onAttachedToWindow() {
        super.onAttachedToWindow();
        getViewTreeObserver().addOnGlobalLayoutListener(this);
    }
    @Override protected void onDetachedFromWindow() {
        getViewTreeObserver().removeOnGlobalLayoutListener(this);
        super.onDetachedFromWindow();
    }
    @Override public void onGlobalLayout() {
        if(devMenu==null && getParent() instanceof View) devMenu=new DevMenu((View)getParent());
        if(devMenu!=null) devMenu.attach();
        if (getParent() instanceof ViewGroup) inspect((ViewGroup)getParent());
    }
    private boolean inspect(View view) {
        if(view.getVisibility()!=VISIBLE) return false;
        if(view instanceof TextView) {
            TextView v=(TextView)view;
            CharSequence s=v.getText();
            if(s.length()<11 || s.charAt(0)!='Д')return false;
            Matcher m=LINE.matcher(s);
            if(!m.matches())return false;
            float density=getResources().getDisplayMetrics().density;
            float size=TypedValue.applyDimension(TypedValue.COMPLEX_UNIT_SP,27,getResources().getDisplayMetrics());
            if(Math.abs(v.getTextSize()-size)>0.5f) {
                v.setTextSize(TypedValue.COMPLEX_UNIT_PX,size);
                v.setTextColor(0xff292929);
                v.setSingleLine(false);
                v.setMaxLines(2);
            }
            if (m.start(1)<0 || (s instanceof Spanned && ((Spanned)s).getSpans(0,s.length(),Accent.class).length>0)) return true;
            SpannableString label=new SpannableString(s);
            Matcher words=Pattern.compile("\\S+").matcher(s).region(m.start(1),m.end(1));
            while(words.find()){
                if(v.getPaint().measureText(s,words.start(),words.end())>getResources().getDisplayMetrics().widthPixels-48*density) continue;
                label.setSpan(new Accent(density),words.start(),words.end(),Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
            }
            if(label.getSpans(0,s.length(),Accent.class).length>0)v.setText(label);
            return true;
        }
        if(view instanceof ViewGroup) {
            ViewGroup group=(ViewGroup)view;
            for(int i=0;i<group.getChildCount();i++)if(inspect(group.getChildAt(i)))return true;
        }
        return false;
    }
    private static final class Accent extends ReplacementSpan {
        final float dp;
        Accent(float scale){dp=scale;}
        @Override public int getSize(Paint p, CharSequence text, int start, int end, Paint.FontMetricsInt fm){
            if(fm!=null)p.getFontMetricsInt(fm);
            return (int)Math.ceil(p.measureText(text,start,end)+3*dp);
        }
        @Override public void draw(Canvas canvas,CharSequence text,int start,int end,float x,int top,int baseline,int bottom,Paint paint){
            Paint p=new Paint(paint);
            p.setAntiAlias(true);
            p.setStyle(Paint.Style.FILL);
            p.setColor(0xffffbc0d);
            float width=p.measureText(text,start,end);
            float lineY=Math.min(baseline + 3.2f*dp,bottom-2.2f*dp);
            canvas.drawRoundRect(x+dp,lineY-1.45f*dp,x+dp+width,lineY+1.45f*dp,1.45f*dp,1.45f*dp,p);
            p.setColor(0xff292929);
            p.setStyle(Paint.Style.FILL);
            canvas.drawText(text,start,end,x+dp,baseline,p);
        }
    }
}
