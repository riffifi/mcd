package ru.local.mcd;

import android.app.AlertDialog;
import android.content.*;
import android.net.Uri;
import android.text.*;
import android.text.method.LinkMovementMethod;
import android.text.style.*;
import android.util.AttributeSet;
import android.view.View;
import android.widget.*;

public final class ProductDescription extends TextView {
    public ProductDescription(Context c, AttributeSet attrs){super(c,attrs);}
    @Override public void setText(CharSequence text,BufferType type){
        if(text instanceof String && !((String)text).contains("://")) {
            text=CatalogNames.display((String)text);
        }
        if(!(text instanceof String) || !ProductCopy.REFERENCE.matcher(text).find()){
            if(getMovementMethod() instanceof LinkMovementMethod) {
                setMovementMethod(null);
                setClickable(false);
                setLongClickable(false);
            }
            super.setText(text,type);
            return;
        }
        SpannableStringBuilder out=new SpannableStringBuilder();
        ProductCopy.format((String)text,(part,url)->{
            int from=out.length();
            out.append(part);
            if(url!=null)out.setSpan(new Website(url),from,out.length(),Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
        });
        super.setText(out,BufferType.SPANNABLE);
        setMovementMethod(LinkMovementMethod.getInstance());
    }
    private static final class Website extends ClickableSpan {
        private final String url;
        Website(String url){this.url=url;}
        @Override public void updateDrawState(TextPaint p){
            p.setColor(0xff754300);
            p.setUnderlineText(true);
        }
        @Override public void onClick(View v){
            Context c=v.getContext();
            new AlertDialog.Builder(c,android.R.style.Theme_Material_Light_Dialog_Alert)
                .setTitle("Открыть сайт оператора?")
                .setMessage("Адрес внешнего сайта\n"+url)
                .setNegativeButton("Отмена",null)
                .setPositiveButton("Открыть",(d,w)->{
                    try{c.startActivity(new Intent(Intent.ACTION_VIEW,Uri.parse(url)));}
                    catch(ActivityNotFoundException e){Toast.makeText(c,"Браузер не найден",Toast.LENGTH_SHORT).show();}
                }).show();
        }
    }
}
