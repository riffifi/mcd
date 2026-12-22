package ru.local.mcd;

import android.content.Context;
import android.graphics.*;
import android.graphics.drawable.*;
import android.util.AttributeSet;
import android.widget.ImageView;

/** Limit the packaging artwork to recognized product photos, in image coordinates. */
public final class CartonImage extends ImageView {
    private final Paint face=new Paint(Paint.ANTI_ALIAS_FLAG);
    private final Path panel=new Path();
    private final Drawable logo;
    private static final int[] PAPER={0x00ffffff,0xffeeeeee,0xffe6e5e5,0xffd5d3d4,0x00c5c2c2};
    private static final int[] WARM={0x00ffecea,0xffeee9e7,0xffe0d9d7,0xffc7b8b5,0x00b4a09a};
    private static final int[] RED={0xffff6236,0xffed3018,0xffd80d08,0xffaa0804,0xff800803};
    private static final float[] STOPS={0,.17f,.5f,.83f,1};
    private void print(Canvas c,int shape){
        panel.reset();
        boolean white=true;
        float x,y,w,angle,left,right;
        int[] colors=WARM;
        switch(shape){
            case 0:
                left=52;right=108;colors=PAPER;
                panel.addRect(left,91,right,121,Path.Direction.CW);
                x=80;y=106;w=30;angle=-2;break;
            case 3:
                left=51;right=106;
                panel.addRect(left,101,right,126,Path.Direction.CW);
                x=80;y=113;w=26;angle=4;break;
            case 1:
                white=false;left=42;right=116;
                panel.moveTo(41,74);panel.quadTo(86,118,116,72);
                panel.lineTo(109,138);panel.quadTo(88,136,57,143);panel.lineTo(51,138);panel.close();
                x=84;y=117;w=31;angle=-3;break;
            case 2:
                white=false;left=48;right=116;
                panel.moveTo(48,76);panel.lineTo(55,76);panel.cubicTo(62,95,89,99,102,77);
                panel.lineTo(116,78);panel.lineTo(107,136);panel.lineTo(100,143);
                panel.quadTo(74,135,56,138);panel.close();
                x=77;y=115;w=30;angle=4;break;
            case 7:
                left=19;right=40;colors=PAPER;
                panel.moveTo(left,66);panel.lineTo(right,66);panel.lineTo(right,74);
                panel.lineTo(33,76);panel.lineTo(31,80);panel.lineTo(left,80);panel.close();
                x=27;y=72;w=11;angle=3;break;
            case 4:case 10:case 11:case 12:case 13:
                left=13;right=45;
                panel.moveTo(left,64);panel.lineTo(right,64);
                if(shape==11){
                    panel.lineTo(45,67);panel.quadTo(37,71,37,79);panel.lineTo(27,83);
                }else if(shape==10){
                    panel.lineTo(45,73);panel.quadTo(32,75,29,83);
                }else{
                    panel.lineTo(45,74);panel.quadTo(38,77,35,83);
                }
                panel.lineTo(left,81);panel.close();
                x=26;y=73;w=15;angle=4;break;
            default:
                white=false;left=10;right=52;
                panel.moveTo(10,48);panel.cubicTo(15,69,34,72,48,54);panel.lineTo(52,54);
                if(shape==6){
                    panel.lineTo(51,69);panel.quadTo(28,74,28,86);panel.lineTo(23,88);panel.lineTo(24,96);
                }else if(shape==8){
                    panel.lineTo(51,65);panel.quadTo(38,70,37,79);panel.lineTo(32,81);panel.lineTo(27,87);panel.lineTo(32,93);panel.lineTo(31,96);
                }else{
                    panel.lineTo(50,72);panel.quadTo(35,76,33,96);
                }
                panel.lineTo(15,98);panel.close();
                x=26;y=80;w=18;angle=2;
        }
        face.setShader(new LinearGradient(left,0,right,0,white?colors:RED,STOPS,Shader.TileMode.CLAMP));
        c.drawPath(panel,face);
        c.clipPath(panel);
        c.translate(x,y);
        c.rotate(angle);
        c.scale(w/144f,w/144f);
        logo.setTint(white?0xffcd1717:0xffffbc0d);
        logo.draw(c);
    }
    private Bitmap last;
    private int generation, match=-1;
    public CartonImage(Context c,AttributeSet a){
        super(c,a);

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
        print(c,match);
        c.restoreToCount(saved);
    }
    @Override protected void onDetachedFromWindow(){
        last=null;
        super.onDetachedFromWindow();
    }
}
