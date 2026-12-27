package prototype;

import android.content.Context;
import android.graphics.*;
import android.graphics.drawable.BitmapDrawable;
import android.graphics.drawable.Drawable;
import android.util.AttributeSet;
import android.view.View;
import android.view.ViewGroup;
import android.widget.ImageView;
import java.util.concurrent.Executor;
import java.util.concurrent.Executors;

/** Only the known referral banner is composited. Never replace a new campaign
 * with cached terms. Both printed lines are extracted from the current bitmap. */
public final class ReferralArt extends View {
    private static final Executor worker = Executors.newSingleThreadExecutor();
    private ImageView target;
    private final Banner banner = new Banner();

    public ReferralArt(Context context, AttributeSet attrs) { super(context, attrs); }
    private int res(String type, String name) {
        return getResources().getIdentifier(name, type, getContext().getPackageName());
    }
    @Override protected void onAttachedToWindow() {
        super.onAttachedToWindow();
        target = ((ViewGroup)getParent()).findViewById(res("id", (String)getTag()));
        if (target != null && target.getForeground() == null) target.setForeground(banner);
    }
    @Override protected void onDetachedFromWindow() {
        if (target != null && target.getForeground() == banner) target.setForeground(null);
        target = null;
        banner.last = null;
        banner.lines = null;
        super.onDetachedFromWindow();
    }

    private static final int W = 996, H = 426;
    private static final int[] MARKS = {
        33,32,0x264f36, 367,98,0x264f36, 52,99,0x264f36, 229,36,0x264f36,
        690,94,0xfb471f, 661,174,0xfb471f, 726,212,0xfb471f, 799,40,0x264f36,
        892,29,0x264f36, 897,69,0xffffff, 849,146,0xee7403, 912,137,0x245338,
        532,198,0x335e3d, 550,240,0x455c3d, 869,254,0xffffff, 951,139,0x90a8b0,
        56,316,0xe4c498, 439,310,0xd8ae7c, 707,350,0xd49e69, 889,374,0xdca870
    };

    private static Bitmap lettering(Bitmap image, Matrix transform) {
        Bitmap copy = null, scaled = null;
        try {
            if (image.isRecycled() || image.getWidth() < 420 || image.getAllocationByteCount() > 8000000)
                return null;
            if (image.getConfig() == Bitmap.Config.HARDWARE) {
                copy = image.copy(Bitmap.Config.ARGB_8888, false);
                if (copy == null) return null;
                image = copy;
            }
            scaled = Bitmap.createBitmap(W, H, Bitmap.Config.ARGB_8888);
            new Canvas(scaled).drawBitmap(image, transform, new Paint(Paint.FILTER_BITMAP_FLAG));
            int misses = 0;
            for (int i = 0; i < MARKS.length; i += 3) {
                int a = scaled.getPixel(MARKS[i], MARKS[i+1]), b = MARKS[i+2];
                int delta = Math.abs(Color.red(a) - Color.red(b)) +
                        Math.abs(Color.green(a) - Color.green(b)) + Math.abs(Color.blue(a) - Color.blue(b));
                if (delta > 100 && ++misses > 2) return null;
            }
            // The source contains the actual amount and the validity interval.
            // Preserve the letter edges and reject clipped or additional copy.
            int width = 460, height = 124;
            int[] text = new int[width*height];
            scaled.getPixels(text, 0, width, 20, 113, width, height);
            int first = 0, second = 0;
            for (int i = 0; i < text.length; i++) {
                int x = i % width, y = i / width, v = Color.green(text[i]);
                if (v < 96) {
                    if (x < 4 || x >= width-4 || y < 3 || y > height-4 || (y > 59 && y < 72))
                        return null;
                    if (y < 60) first++; else second++;
                }
                int alpha = Math.max(0, Math.min(255, (167-v)*2));
                text[i] = Color.argb(alpha, 41, 41, 41);
            }
            if (first < 3200 || second < 2100) return null;
            return Bitmap.createBitmap(text, width, height, Bitmap.Config.ARGB_8888);
        } catch (RuntimeException unavailable) {
            return null;
        } finally {
            if (scaled != null) scaled.recycle();
            if (copy != null) copy.recycle();
        }
    }

    private final class Banner extends Drawable {
        private final Paint paint = new Paint(Paint.ANTI_ALIAS_FLAG | Paint.FILTER_BITMAP_FLAG);
        private final Drawable bag = getContext().getDrawable(res("drawable", "shell_reward_bag")).mutate();
        private final String heading = getContext().getString(res("string", "feature_start_referral_block_title"));
        private Bitmap last, lines;
        private int version, width, height;
        Banner() {
            paint.setTypeface(getResources().getFont(res("font", "shell_bold")));
        }
        @Override public void draw(Canvas canvas) {
            if (target == null) return;
            Drawable d = target.getDrawable();
            if (!(d instanceof BitmapDrawable)) return;
            Bitmap current = ((BitmapDrawable)d).getBitmap();
            int w = target.getWidth(), h = target.getHeight();
            if (w < 1 || Math.abs(h/(float)w - 0.425f) > 0.012f || current.isRecycled()) return;
            int id = current.getGenerationId();
            if (last != current || version != id || width != w || height != h) {
                last = current;
                version = id;
                width = w;
                height = h;
                lines = null;
                Matrix m = new Matrix();
                m.setRectToRect(new RectF(0, 0, current.getWidth(), current.getHeight()),
                                new RectF(d.getBounds()), Matrix.ScaleToFit.FILL);
                m.postConcat(target.getImageMatrix());
                m.postTranslate(0, (w*H/(float)W-h)/2);
                m.postScale(W/(float)w, W/(float)w);
                worker.execute(() -> {
                    Bitmap result = lettering(current, m);
                    if (result != null) post(() -> {
                        if (last != current || id != version || w != width || h != height) return;
                        lines = result;
                        invalidateSelf();
                    });
                });
            }
            if (lines == null) return;
            boolean compact = "referralBannerImage".equals(getTag());
            int save = canvas.save();
            canvas.scale(w/(float)W, h/(float)H);
            paint.setColor(0xfffff2cc);
            canvas.drawRoundRect(0, 0, W, H, 41, 41, paint);
            paint.setColor(0xff292929);
            paint.setTextSize(compact ? 60 : 70);
            canvas.drawText(heading, 47, compact ? 81 : 155, paint);
            int top = compact ? 96 : 182;
            canvas.drawBitmap(lines, null, new Rect(34, top, 540, top + 136), paint);
            if (compact) bag.setBounds(663, 12, 817, 242);
            else bag.setBounds(655, 37, 890, 387);
            bag.draw(canvas);
            canvas.restoreToCount(save);
        }
        @Override public int getOpacity() { return PixelFormat.TRANSLUCENT; }
        @Override public void setAlpha(int value) {}
        @Override public void setColorFilter(ColorFilter value) {}
    }
}
