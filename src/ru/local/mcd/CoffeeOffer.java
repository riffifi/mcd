package ru.local.mcd;

import android.content.Context;
import android.graphics.*;
import android.graphics.drawable.*;
import android.util.AttributeSet;
import android.widget.ImageView;

/** Match two known 120 by 200 dp promotions. Never draw over other campaigns. */
public final class CoffeeOffer extends ImageView {
    private final Drawable arches;
    private final Paint paint = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final Path rear = new Path(), front = new Path();
    private final Shader rearInk = ink(38,145), frontInk = ink(144,266);
    private Drawable checked;
    private int variant;
    private final Path tall=new Path(), small=new Path(), back=new Path();
    private final Shader tallInk=ink(32,158), smallInk=ink(149,275), backInk=ink(156,266);
    private int w,h;
    private static Shader ink(int left,int right) {
        return new LinearGradient(left,0,right,0,new int[]{0xffff7760,0xffe51914,0xffc00b05,0xff710d06},
                new float[]{0,.25f,.66f,1},Shader.TileMode.CLAMP);
    }
    public CoffeeOffer(Context c, AttributeSet a) {
        super(c,a);
        arches=c.getDrawable(0x7f080125).mutate();
        back.moveTo(164,180); back.quadTo(218,191,268,173);
        back.lineTo(263,238); back.quadTo(214,229,158,239); back.close();
        tall.moveTo(29,197); tall.quadTo(94,216,164,196);
        tall.lineTo(160,238); tall.quadTo(130,244,147,260);
        tall.lineTo(153,318); tall.lineTo(144,390); tall.quadTo(97,406,49,389); tall.close();
        small.moveTo(146,266); small.quadTo(212,288,280,265);
        small.lineTo(261,423); small.quadTo(211,441,165,423); small.close();
        rear.moveTo(32,213); rear.cubicTo(54,230,109,234,151,214);
        rear.lineTo(152,217); rear.cubicTo(130,227,119,244,130,263);
        rear.lineTo(138,327); rear.cubicTo(110,343,65,340,47,324); rear.close();
        front.moveTo(134,281); front.cubicTo(160,302,238,305,272,280);
        front.lineTo(258,407); front.cubicTo(236,428,170,427,152,402); front.close();
    }
    private static final int[] POINTS={
        28,38,0x8d5d3e,270,31,0x793d20,190,110,0xfb4820,260,176,0xfb4d26,
        90,191,0x80817f,98,164,0xeadfce,58,224,0xfa9b33,96,246,0xc15d14,
        91,288,0x603625,92,343,0x978b82,190,227,0xd3ccc7,221,267,0xe4d4bb,
        174,299,0xfba240,200,323,0x633625,193,363,0x6e4332,219,401,0x432115,
        211,432,0x837468,291,307,0x846a5a,101,378,0x543c2f,39,465,0x916f5a,287,490,0x705341};
    private static final int[] THREE={
        38,24,0xe4e7a9,224,55,0xfcf7ed,78,82,0xfb471f,132,96,0xfb471f,65,103,0xfb471f,
        80,184,0x8c8a87,193,160,0xe5d6b0,233,192,0xb64d18,59,217,0xed8c50,105,264,0x5f453b,
        79,268,0x7a6156,112,331,0x4e382e,113,367,0x4e382e,82,404,0xefefef,202,255,0xd5c8ba,
        231,285,0xc0621c,198,324,0x6c4737,227,377,0x472619,237,413,0x472619,216,439,0xd1d0d0,
        36,458,0xdeb692,272,490,0xdcb591};
    private int recognizes(Drawable d) {
        if (!(d instanceof BitmapDrawable) || Math.abs((float)w/h-.6f)>.008f) return 0;
        Bitmap bitmap=((BitmapDrawable)d).getBitmap();
        if(bitmap==null || bitmap.isRecycled() || bitmap.getWidth()<100) return 0;
        Bitmap sample=null, copy=null;
        try {
            sample=Bitmap.createBitmap(157,262,Bitmap.Config.ARGB_8888);
            Canvas c=new Canvas(sample);
            c.scale(157f/w,262f/h);
            c.concat(getImageMatrix());
            if(bitmap.getConfig()==Bitmap.Config.HARDWARE){
                if(bitmap.getAllocationByteCount()>4000000) return 0;
                copy=bitmap.copy(Bitmap.Config.ARGB_8888,false);
                if(copy==null) return 0;
                c.drawBitmap(copy,null,d.getBounds(),null);
            } else d.draw(c);
            return matches(sample,POINTS)?2:matches(sample,THREE)?3:0;
        } catch(RuntimeException ignored){return 0;}
        finally {
            if(sample!=null) sample.recycle();
            if(copy!=null) copy.recycle();
        }
    }
    private static boolean matches(Bitmap sample,int[] points) {
            int errors=0,total=0;
            for(int i=0;i<points.length;i+=3){
                int a=sample.getPixel(points[i]/2,points[i+1]/2), b=points[i+2];
                int diff=Math.abs(Color.red(a)-Color.red(b))+Math.abs(Color.green(a)-Color.green(b))+Math.abs(Color.blue(a)-Color.blue(b));
                total+=diff;
                if(diff>106) errors++;
            }
            return errors<=2 && total<1050;
    }
    @Override protected void onDraw(Canvas c) {
        super.onDraw(c);
        Drawable d=getDrawable();
        if(d==null || getHeight()==0 || getWidth()==0) return;
        if(d!=checked || w!=getWidth() || h!=getHeight()){
            checked=d; w=getWidth(); h=getHeight();
            variant=recognizes(d);
        }
        if(variant==0) return;
        int save=c.save();
        c.scale(w/314f,h/524f);
        if(variant==3){
            paint.setShader(backInk); c.drawPath(back,paint);
            arches.setBounds(192,190,236,229); arches.draw(c);
            paint.setShader(tallInk); c.drawPath(tall,paint);
            arches.setBounds(59,265,131,328); arches.draw(c);
            paint.setShader(smallInk); c.drawPath(small,paint);
            arches.setBounds(177,317,249,380); arches.draw(c);
        } else {
        paint.setShader(rearInk); c.drawPath(rear,paint);
        arches.setBounds(56,246,120,302); arches.draw(c);
        paint.setShader(frontInk); c.drawPath(front,paint);
        arches.setBounds(167,319,241,384); arches.draw(c);
        }
        c.restoreToCount(save);
    }
}
