package prototype;
import android.content.Context;
import android.graphics.*;
import android.util.AttributeSet;
import android.widget.ImageView;

public final class CalendarHeader extends ImageView {
    private final Paint p=new Paint(Paint.ANTI_ALIAS_FLAG);
    private final Typeface bold,regular;
    private final String[] tips={"Изучи календарь скидок","Следи за сюрпризами","со 100% кэшбэком","Планируй свой месяц"};
    public CalendarHeader(Context c,AttributeSet a){
        super(c,a);
        bold=getResources().getFont(getResources().getIdentifier("shell_bold","font",c.getPackageName()));
        regular=getResources().getFont(getResources().getIdentifier("shell_regular","font",c.getPackageName()));
        setContentDescription("МакКалендарь. "+android.text.TextUtils.join(" ",tips));
        if(android.os.Build.VERSION.SDK_INT>=29)setForceDarkAllowed(false);
    }
    private void box(Canvas c,float x,float y,float w,float h,float r,int color){
        p.setColor(color);
        c.drawRoundRect(x,y,x+w,y+h,r,r,p);
    }
    @Override protected void onDraw(Canvas c){
        c.save();
        c.scale(getWidth()/376f,getHeight()/189f);
        p.setShader(new LinearGradient(20,15,354,174,0xfffff3cb,0xffffbc0d,Shader.TileMode.CLAMP));
        box(c,10,7,356,175,23,0xffffffff);
        p.setShader(null);
        p.setTypeface(bold);
        p.setColor(0xff25221d);
        p.setTextSize(26);
        c.drawText("МакКалендарь",28,45,p);
        int[] ys={71,103,151};
        for(int i=0;i<3;i++){
            box(c,28,ys[i]-11,22,22,11,0xff292929);
            p.setTextSize(13);
            p.setColor(0xffffcf45);
            c.drawText(""+(i+1),35,ys[i]+5,p);
        }
        p.setColor(0xff292929);
        p.setTypeface(regular);
        p.setTextSize(14);
        for(int i=0;i<4;i++)c.drawText(tips[i],59,new int[]{76,108,125,156}[i],p);
        c.rotate(-11,295,95);
        box(c,248,55,96,97,16,0x25292000);
        box(c,248,48,96,97,16,0xffdb0007);
        box(c,248,77,96,68,15,0xfffffdf7);
        box(c,248,77,96,17,0,0xfffffdf7);
        for(int x:new int[]{266,315})box(c,x,39,10,25,5,0xff292929);
        p.setTypeface(bold);
        p.setTextSize(52);
        p.setColor(0xffcf100b);
        c.drawText("%",296-p.measureText("%")/2,130,p);
        c.restore();
    }
}
