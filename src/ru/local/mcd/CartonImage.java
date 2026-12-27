package ru.local.mcd;

import android.content.Context;
import android.graphics.*;
import android.graphics.drawable.*;
import android.util.AttributeSet;
import android.widget.ImageView;
import java.lang.ref.WeakReference;
import java.util.WeakHashMap;
import java.util.concurrent.ArrayBlockingQueue;
import java.util.concurrent.ThreadPoolExecutor;
import java.util.concurrent.TimeUnit;

/** Limit the packaging artwork to recognized product photos, in image coordinates. */
public final class CartonImage extends ImageView {
    private final Paint face=new Paint(Paint.ANTI_ALIAS_FLAG);
    private final Path panel=new Path();
    private final Drawable logo;
    private static final int[] PAPER={0x00ffffff,0xffeeeeee,0xffe6e5e5,0xffd5d3d4,0x00c5c2c2};
    private static final int[] WARM={0x00ffecea,0xffeee9e7,0xffe0d9d7,0xffc7b8b5,0x00b4a09a};
    private static final int[] RED={0xffff6236,0xffed3018,0xffd80d08,0xffaa0804,0xff800803};
    private static final float[] STOPS={0,.17f,.5f,.83f,1};
    private final Shader drink = new LinearGradient(9, 0, 39, 0, RED, STOPS, Shader.TileMode.CLAMP);
    private final Shader bag = new LinearGradient(120, 0, 137, 0, PAPER, STOPS, Shader.TileMode.CLAMP);

    private void box(Canvas c) {
        // Only the cup wall and the mark on the fries carton. The sandwich,
        // collectible, box art, promotional labels and price remain untouched.
        panel.reset();
        panel.moveTo(9.4f,84);
        panel.quadTo(24,87,38.5f,83.6f);
        panel.lineTo(34,119.5f);
        panel.quadTo(24,122,13.2f,119.5f);
        panel.close();
        face.setShader(drink);
        c.drawPath(panel, face);
        logo.setTint(0xffffbc0d);
        logo.setBounds(16,95,32,109);
        logo.draw(c);
        face.setShader(bag);
        c.drawRect(119.5f,101,137.5f,113,face);
        logo.setTint(0xffce1b18);
        logo.setBounds(125,102,135,111);
        logo.draw(c);
        logo.setBounds(-72,-63,72,63);
    }

    // Paper colors sampled along the clean rows immediately above the print.
    // Use the coffee-bean ink for the arches, directly on the curved wall.
    private static final Shader AMBER = new LinearGradient(64,0,96,0,new int[]{
        0xfff88924,0xfff9912c,0xfff78b28,0xfff2801e,0xffe97112,
        0xffdf670e,0xffd2600f,0xffcc5f10,0xffce6818},null,Shader.TileMode.CLAMP);
    private static final Shader ORANGE = new LinearGradient(64,0,96,0,new int[]{
        0xfff68a37,0xfff79342,0xfff78f3d,0xfff08230,0xffe77323,
        0xffda681d,0xffce611b,0xffcc601b,0xffcd6823},null,Shader.TileMode.CLAMP);

    private void cup(Canvas c, int shape) {
        boolean large = shape == CartonPatterns.CUP_LARGE;
        boolean medium = shape == CartonPatterns.CUP_MEDIUM;
        boolean shortCup = shape == CartonPatterns.CUP_SHORT;
        float y = shortCup ? 112.5f : large ? 82.5f : medium ? 91.5f : 100.5f;
        float left = large ? 64 : 67, right = large ? 94 : 93;
        face.setShader(medium ? ORANGE : AMBER);
        if (shortCup) c.drawRoundRect(69, 105, 90, 119, 2, 2, face);
        else c.drawRoundRect(left,y-10.5f,right,y+10.5f,3,3,face);
        c.translate(80,y);
        float width = shortCup ? 15 : large ? 23 : 21;
        c.scale(width/144f,width/144f);
        logo.setTint(0xff5f3221);
        logo.draw(c);
    }

    private void print(Canvas c,int shape){
        if (shape >= CartonPatterns.CUP_LARGE && shape <= CartonPatterns.CUP_SHORT) {
            cup(c,shape);
            return;
        }
        if (shape == CartonPatterns.SUPER_BOX) {
            box(c);
            return;
        }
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
    // Sampling a hardware bitmap can stall the render thread. Keep one
    // bounded background queue and retain only the match, never a bitmap copy.
    private static final ThreadPoolExecutor worker = new ThreadPoolExecutor(
        0, 1, 12, TimeUnit.SECONDS, new ArrayBlockingQueue<>(16),
        r -> new Thread(r, "Menu artwork"), new ThreadPoolExecutor.DiscardOldestPolicy());
    private static final WeakHashMap<Bitmap, int[]> cache = new WeakHashMap<>();
    private Bitmap last;
    private int generation, match=-1;
    public CartonImage(Context c,AttributeSet a){
        super(c,a);

        logo=c.getDrawable(0x7f080125).mutate();
        logo.setBounds(-72,-63,72,63);
    }
    private static int identify(Bitmap bitmap){
        if (bitmap.isRecycled() || bitmap.getWidth() != bitmap.getHeight()
                || bitmap.getWidth() < 100 || bitmap.getWidth() > 2048) return -1;
        Bitmap small=null, readable=null;
        try{
            small=Bitmap.createScaledBitmap(bitmap,160,160,true);
            readable=small.getConfig()==Bitmap.Config.HARDWARE?small.copy(Bitmap.Config.ARGB_8888,false):small;
            if(readable==null)return -1;
            int[] pixels=new int[160*160];
            readable.getPixels(pixels,0,160,0,0,160,160);
            return CartonPatterns.match(pixels);
        }catch(RuntimeException ignored){return -1;}
        finally{
            if(readable!=null && readable!=small)readable.recycle();
            if(small!=null && small!=bitmap)small.recycle();
        }
    }
    private void classify(Bitmap image) {
        int id = image.getGenerationId();
        generation = id;
        last = image;
        int[] known = cache.get(image);
        if (known != null && known[0] == id) {
            match = known[1];
            return;
        }
        match = -1;
        WeakReference<CartonImage> target = new WeakReference<>(this);
        worker.execute(() -> {
            int found = identify(image);
            CartonImage view = target.get();
            if (view == null) return;
            view.post(() -> {
                if (image.isRecycled() || image.getGenerationId() != id) return;
                cache.put(image, new int[]{id, found});
                if (view.last == image && view.generation == id && view.isAttachedToWindow()) {
                    view.match = found;
                    if (found >= 0) view.invalidate();
                }
            });
        });
    }

    @Override protected void onDraw(Canvas c){
        super.onDraw(c);
        Drawable d=getDrawable();
        if(!(d instanceof BitmapDrawable)){last=null;return;}
        Bitmap bitmap=((BitmapDrawable)d).getBitmap();
        if(bitmap==null || bitmap.isRecycled())return;
        if(last!=bitmap || generation!=bitmap.getGenerationId()){
            classify(bitmap);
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
