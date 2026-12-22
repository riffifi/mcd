package ru.local.mcd;

import android.content.Context;
import android.graphics.*;
import android.graphics.drawable.*;
import android.util.AttributeSet;
import android.widget.ImageView;

/** Limit the printed badge to recognized product photos, in image coordinates. */
public final class CartonImage extends ImageView {
    private final Paint red=new Paint(Paint.ANTI_ALIAS_FLAG);
    private final Drawable logo;
    private static Path edge(float begin,float cx,float cy,float end){
        Path path=new Path();
        path.moveTo(-110,-110);path.lineTo(110,-110);path.lineTo(110,begin);
        path.quadTo(cx,cy,end,110);path.lineTo(-110,110);path.close();
        return path;
    }
    private static final Path LOW=edge(2,42,38,40);
    private static final Path HIGH=edge(-60,-14,-13,-22);
    private static final Path STACK=edge(-91,71,2,-25);
    private Bitmap last;
    private int generation, match=-1;
    public CartonImage(Context c,AttributeSet a){
        super(c,a);
        red.setColor(0xffdb0007);
        logo=c.getDrawable(0x7f080125).mutate();
        logo.setBounds(-72,-63,72,63);
    }
    private static int identify(Bitmap bitmap){
        if(bitmap.getWidth()!=bitmap.getHeight() || bitmap.getWidth()<100)return -1;
        Bitmap small=null, readable=null;
        try{
            small=Bitmap.createScaledBitmap(bitmap,160,160,true);
            readable=small.getConfig()==Bitmap.Config.HARDWARE?small.copy(Bitmap.Config.ARGB_8888,false):small;
            if(readable==null)return -1;
            int[] pixels=new int[160*160];
            readable.getPixels(pixels,0,160,0,0,160,160);
            return CartonPatterns.match(pixels);
        }catch(IllegalArgumentException|IllegalStateException ignored){return -1;}
        finally{
            if(readable!=null && readable!=small)readable.recycle();
            if(small!=null && small!=bitmap)small.recycle();
        }
    }
    @Override protected void onDraw(Canvas c){
        super.onDraw(c);
        Drawable d=getDrawable();
        if(!(d instanceof BitmapDrawable)){last=null;return;}
        Bitmap bitmap=((BitmapDrawable)d).getBitmap();
        if(bitmap==null || bitmap.isRecycled())return;
        if(last!=bitmap || generation!=bitmap.getGenerationId()){
            last=bitmap;
            generation=bitmap.getGenerationId();
            match=identify(bitmap);
        }
        if(match<0)return;
        int saved=c.save();
        c.translate(getPaddingLeft(),getPaddingTop());
        c.concat(getImageMatrix());
        Rect bounds=d.getBounds();
        c.translate(bounds.left,bounds.top);
        c.scale(bounds.width()/160f,bounds.height()/160f);
        int[] p=CartonPatterns.SAMPLES[match];
        c.translate(p[0],p[1]);
        c.scale(p[2]/100f,p[2]/100f);
        if(match==5 || match==9)c.clipPath(LOW);
        if(match==6)c.clipPath(HIGH);
        if(match==8)c.clipPath(STACK);
        c.drawCircle(0,0,100,red);
        logo.draw(c);
        c.restoreToCount(saved);
    }
    @Override protected void onDetachedFromWindow(){
        last=null;
        super.onDetachedFromWindow();
    }
}
