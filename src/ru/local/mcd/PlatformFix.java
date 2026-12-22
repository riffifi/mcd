package ru.local.mcd;

import android.Manifest;
import android.content.Context;
import android.content.pm.PackageManager;
import android.location.*;
import android.os.*;
import android.util.Log;
import java.util.IdentityHashMap;
import java.util.WeakHashMap;
import java.util.function.Consumer;

/** Provider adapter for the existing LocationLiveData. No disk storage or network calls. */
public final class PlatformFix implements LocationListener {
    private static final Handler MAIN=new Handler(Looper.getMainLooper());
    private static final IdentityHashMap<Consumer<Location>,PlatformFix> active=new IdentityHashMap<>();
    // A view rebind can re-register the same LiveData during delivery.
    // Remember the timestamp only, never the coordinates.
    private static final WeakHashMap<Consumer<Location>,Long> emitted=new WeakHashMap<>();
    private final LocationManager manager;
    private final Consumer<Location> target;
    private final boolean once;
    private boolean closed;
    private final Runnable timeout=()->finish(null);
    private PlatformFix(LocationManager manager,Consumer<Location> target,boolean once){
        this.manager=manager;
        this.target=target;
        this.once=once;
    }
    private static boolean fresh(Location fix){
        if(fix==null)return false;
        long age=SystemClock.elapsedRealtimeNanos()-fix.getElapsedRealtimeNanos();
        return age>=0 && age<=120000000000L;
    }
    public static boolean start(Context context,Consumer<Location> target,boolean once){
        stop(target);
        boolean fine=context.checkSelfPermission(Manifest.permission.ACCESS_FINE_LOCATION)==PackageManager.PERMISSION_GRANTED;
        if(!fine && context.checkSelfPermission(Manifest.permission.ACCESS_COARSE_LOCATION)!=PackageManager.PERMISSION_GRANTED)return false;
        LocationManager manager=context.getSystemService(LocationManager.class);
        if(manager==null || !manager.isLocationEnabled())return false;
        PlatformFix listener=new PlatformFix(manager,target,once);
        Location best=null;
        boolean listening=false;
        for(String provider:new String[]{"fused","network","gps"}){
            if(!fine && provider.equals("gps"))continue;
            try {
                if(!manager.isProviderEnabled(provider))continue;
                Location candidate=manager.getLastKnownLocation(provider);
                if(fresh(candidate) && (best==null || candidate.getElapsedRealtimeNanos()>best.getElapsedRealtimeNanos()))best=candidate;
                if(once && best!=null)break;
                manager.requestLocationUpdates(provider,5000L,5f,listener,Looper.getMainLooper());
                listening=true;
                if(provider.equals("fused"))break;
            }catch(SecurityException|IllegalArgumentException ignored){}
        }
        if(!listening && (best==null || !once))return false;
        synchronized(active){active.put(target,listener);}
        if(best!=null){
            Location initial=best;
            MAIN.post(()->listener.onLocationChanged(initial));
        }
        if(once)MAIN.postDelayed(listener.timeout,12000);
        return true;
    }
    public static void stop(Consumer<Location> target){
        PlatformFix listener;
        synchronized(active){listener=active.remove(target);}
        if(listener!=null)listener.close();
    }
    private synchronized void close(){
        closed=true;
        MAIN.removeCallbacks(timeout);
        try{manager.removeUpdates(this);}catch(SecurityException|IllegalArgumentException ignored){}
    }
    private synchronized void finish(Location location){
        if(closed)return;
        stop(target);
        target.accept(location);
    }
    @Override public synchronized void onLocationChanged(Location location){
        if(closed || !fresh(location))return;
        if(!once){
            synchronized(emitted){
                Long previous=emitted.get(target);
                long stamp=location.getElapsedRealtimeNanos();
                if(previous!=null && stamp-previous<4000000000L)return;
                emitted.put(target,stamp);
            }
        }
        if(once)finish(location);
        else target.accept(location);
        Log.d("McDRuFix",once?"single fix delivered":"observer fix delivered");
    }
    @Override public void onProviderDisabled(String provider){}
    @Override public void onProviderEnabled(String provider){}
    @Override public void onStatusChanged(String provider,int status,Bundle extras){}
}
