"""Local opt-in reminders and supporting-file export. Prepares sources; never builds an APK."""
from pathlib import Path
import sys
root=Path(sys.argv[1]);p=root/'app/src/main/java/com/monpatrimoine/app/MainActivity.java';s=p.read_text()
assert 'setPilotReminders(' not in s
anchor='@JavascriptInterface public void printBankSummary() {'
assert s.count(anchor)==1
s=s.replace(anchor,'''@JavascriptInterface public void setPilotReminders(String data) {
                runOnUiThread(() -> { if(immoptimaRentalOrigin()) {try{ImmOptimaReminders.replace(MainActivity.this,data);}catch(Exception e){pilotNotificationStatus();}} });
            }
            @JavascriptInterface public void clearPilotReminders() {
                runOnUiThread(() -> {if(immoptimaRentalOrigin())ImmOptimaReminders.clear(MainActivity.this);});
            }
            @JavascriptInterface public void requestPilotReminderPermission() {
                runOnUiThread(() -> {
                    if(!immoptimaRentalOrigin())return;
                    if(android.os.Build.VERSION.SDK_INT>=33 && checkSelfPermission("android.permission.POST_NOTIFICATIONS")!=android.content.pm.PackageManager.PERMISSION_GRANTED)
                        requestPermissions(new String[]{"android.permission.POST_NOTIFICATIONS"},7091);
                    else pilotNotificationStatus();
                });
            }
            @JavascriptInterface public void consumePilotReminderTap() {
                runOnUiThread(() -> {
                    if(!immoptimaRentalOrigin())return;
                    boolean value=getIntent().getBooleanExtra("immoptimaPilotOpen",false);
                    getIntent().removeExtra("immoptimaPilotOpen");
                    if(value)webView.evaluateJavascript("window.ioPilotOpen && window.ioPilotOpen('reminders')",null);
                });
            }
            @JavascriptInterface public void savePilotAttachment(String data,String filename,String mime) {
                runOnUiThread(() -> {if(!immoptimaRentalOrigin())return;
                    if(pendingExportContent!=null||pendingExportBytes!=null){Toast.makeText(MainActivity.this,"Un enregistrement est déjà en cours.",Toast.LENGTH_LONG).show();return;}
                    try{
                    if(data==null||data.length()>7000000||filename==null||!filename.matches("[a-zA-Z0-9_-]+[.](pdf|jpg|png)")||!("application/pdf".equals(mime)||"image/jpeg".equals(mime)||"image/png".equals(mime)))throw new IllegalArgumentException();
                    byte[] bytes=android.util.Base64.decode(data,android.util.Base64.DEFAULT);
                    boolean valid="application/pdf".equals(mime)&&bytes.length>=5&&new String(bytes,0,5,java.nio.charset.StandardCharsets.US_ASCII).equals("%PDF-")
                        ||"image/jpeg".equals(mime)&&bytes.length>=3&&(bytes[0]&255)==255&&(bytes[1]&255)==216
                        ||"image/png".equals(mime)&&bytes.length>=4&&(bytes[0]&255)==137&&bytes[1]==80&&bytes[2]==78&&bytes[3]==71;
                    if(!valid||bytes.length>5242880)throw new IllegalArgumentException();
                    pendingExportBytes=bytes;Intent intent=new Intent(Intent.ACTION_CREATE_DOCUMENT);intent.addCategory(Intent.CATEGORY_OPENABLE);intent.setType(mime);intent.putExtra(Intent.EXTRA_TITLE,filename);startActivityForResult(intent,REQUEST_EXPORT_DOCUMENT);
                }catch(Exception e){pendingExportBytes=null;Toast.makeText(MainActivity.this,"Pièce indisponible ou enregistrement déjà en cours.",Toast.LENGTH_LONG).show();}});
            }
            '''+anchor,1)
# The existing file-save bridge defines this code. Reuse its exact request constant.
import re
m=re.search(r'startActivityForResult\(intent,\s*([A-Z_]+)\)',s[s.index('private void beginSaveWord'):])
assert m,'Existing binary document-save flow missing'
s=s.replace('REQUEST_EXPORT_DOCUMENT',m.group(1))
marker='    private void beginSaveFile(String content, String filename, String mimeType) {'
methods='''    private void pilotNotificationStatus(){
        boolean allowed=android.os.Build.VERSION.SDK_INT<33||checkSelfPermission("android.permission.POST_NOTIFICATIONS")==android.content.pm.PackageManager.PERMISSION_GRANTED;
        android.app.NotificationManager nm=(android.app.NotificationManager)getSystemService(NOTIFICATION_SERVICE);
        if(android.os.Build.VERSION.SDK_INT>=24)allowed=allowed&&nm.areNotificationsEnabled();
        final String value=allowed?"allowed":"denied";
        if(immoptimaRentalOrigin())webView.evaluateJavascript("window.ioPilotNotificationStatus && window.ioPilotNotificationStatus("+org.json.JSONObject.quote(value)+")",null);
    }
    @Override public void onRequestPermissionsResult(int code,String[] permissions,int[] results){
        super.onRequestPermissionsResult(code,permissions,results);
        if(code==7091)pilotNotificationStatus();
    }
    @Override protected void onNewIntent(Intent intent){
        super.onNewIntent(intent);setIntent(intent);
        if(intent.getBooleanExtra("immoptimaPilotOpen",false)&&webView!=null&&immoptimaRentalOrigin()){
            intent.removeExtra("immoptimaPilotOpen");webView.evaluateJavascript("window.ioPilotOpen && window.ioPilotOpen('reminders')",null);
        }
    }
'''
assert 'void onRequestPermissionsResult(' not in s and 'void onNewIntent(' not in s
s=s.replace(marker,methods+marker,1);p.write_text(s)
receiver=r'''package com.monpatrimoine.app;
public class ImmOptimaReminders extends android.content.BroadcastReceiver {
    private static final String STORE="immoptima_local_reminders";
    private static android.content.SharedPreferences prefs(android.content.Context c){return c.getSharedPreferences(STORE,0);}
    private static android.app.PendingIntent alarm(android.content.Context c){return android.app.PendingIntent.getBroadcast(c,7092,new android.content.Intent(c,ImmOptimaReminders.class).setAction("immoptima.reminder"),android.app.PendingIntent.FLAG_UPDATE_CURRENT|android.app.PendingIntent.FLAG_IMMUTABLE);}
    public static void clear(android.content.Context c){((android.app.AlarmManager)c.getSystemService(android.content.Context.ALARM_SERVICE)).cancel(alarm(c));((android.app.NotificationManager)c.getSystemService(android.content.Context.NOTIFICATION_SERVICE)).cancel(7093);prefs(c).edit().clear().apply();}
    public static void replace(android.content.Context c,String data)throws Exception{
        if(data==null||data.length()>500000)throw new IllegalArgumentException();org.json.JSONObject in=new org.json.JSONObject(data);
        if(!in.optBoolean("enabled",false)){clear(c);return;}String owner=in.optString("owner");if(!owner.matches("[a-zA-Z0-9_:-]{1,200}"))throw new IllegalArgumentException();
        org.json.JSONArray rows=in.getJSONArray("rows");if(rows.length()>500)throw new IllegalArgumentException();org.json.JSONArray checked=new org.json.JSONArray();
        for(int i=0;i<rows.length();i++){org.json.JSONObject r=rows.getJSONObject(i);String id=r.getString("id");long at=r.getLong("at");if(id.length()>400||at<0||at>System.currentTimeMillis()+315576000000L)throw new IllegalArgumentException();checked.put(new org.json.JSONObject().put("id",id).put("at",at));}
        if(!prefs(c).getString("owner","").equals(owner))clear(c);
        java.util.Set<String> keep=new java.util.HashSet<>(prefs(c).getStringSet("sent",new java.util.HashSet<>()));java.util.Set<String> active=new java.util.HashSet<>();for(int i=0;i<checked.length();i++)active.add(checked.getJSONObject(i).getString("id"));keep.retainAll(active);
        prefs(c).edit().putString("owner",owner).putString("rows",checked.toString()).putStringSet("sent",keep).putBoolean("enabled",true).apply();if(checked.length()==0)((android.app.NotificationManager)c.getSystemService(android.content.Context.NOTIFICATION_SERVICE)).cancel(7093);schedule(c);
    }
    private static boolean ownerValid(android.content.Context c){String o=prefs(c).getString("owner","");if(o.startsWith("signed_in:")){com.google.firebase.auth.FirebaseUser u=com.google.firebase.auth.FirebaseAuth.getInstance().getCurrentUser();return u!=null&&o.equals("signed_in:"+u.getUid());}return o.startsWith("signed_out:");}
    private static void schedule(android.content.Context c){try{
        android.app.AlarmManager a=(android.app.AlarmManager)c.getSystemService(android.content.Context.ALARM_SERVICE);a.cancel(alarm(c));if(!prefs(c).getBoolean("enabled",false)||!ownerValid(c))return;
        org.json.JSONArray rows=new org.json.JSONArray(prefs(c).getString("rows","[]"));java.util.Set<String> sent=prefs(c).getStringSet("sent",new java.util.HashSet<>());long next=Long.MAX_VALUE;
        for(int i=0;i<rows.length();i++){org.json.JSONObject r=rows.getJSONObject(i);if(!sent.contains(r.getString("id")))next=Math.min(next,r.getLong("at"));}
        if(next!=Long.MAX_VALUE)a.setWindow(android.app.AlarmManager.RTC_WAKEUP,Math.max(next,System.currentTimeMillis()+1000),3600000,alarm(c));
    }catch(Exception ignored){}}
    @Override public void onReceive(android.content.Context c,android.content.Intent intent){
        if(!"immoptima.reminder".equals(intent.getAction())){schedule(c);return;}if(!ownerValid(c)){clear(c);return;}
        try{org.json.JSONArray rows=new org.json.JSONArray(prefs(c).getString("rows","[]"));java.util.Set<String> sent=new java.util.HashSet<>(prefs(c).getStringSet("sent",new java.util.HashSet<>()));int due=0;
            for(int i=0;i<rows.length();i++){org.json.JSONObject r=rows.getJSONObject(i);if(r.getLong("at")<=System.currentTimeMillis()+1000&&!sent.contains(r.getString("id"))){sent.add(r.getString("id"));due++;}}
            if(due>0){boolean allowed=android.os.Build.VERSION.SDK_INT<33||c.checkSelfPermission("android.permission.POST_NOTIFICATIONS")==android.content.pm.PackageManager.PERMISSION_GRANTED;
                android.app.NotificationManager nm=(android.app.NotificationManager)c.getSystemService(android.content.Context.NOTIFICATION_SERVICE);
                if(allowed&&(android.os.Build.VERSION.SDK_INT<24||nm.areNotificationsEnabled())){
                    String channel="immoptima_reminders";if(android.os.Build.VERSION.SDK_INT>=26)nm.createNotificationChannel(new android.app.NotificationChannel(channel,"Échéances de mes locations",android.app.NotificationManager.IMPORTANCE_DEFAULT));
                    android.content.Intent open=c.getPackageManager().getLaunchIntentForPackage(c.getPackageName());open.putExtra("immoptimaPilotOpen",true);open.addFlags(android.content.Intent.FLAG_ACTIVITY_CLEAR_TOP|android.content.Intent.FLAG_ACTIVITY_SINGLE_TOP);
                    android.app.PendingIntent tap=android.app.PendingIntent.getActivity(c,7094,open,android.app.PendingIntent.FLAG_UPDATE_CURRENT|android.app.PendingIntent.FLAG_IMMUTABLE);
                    android.app.Notification.Builder b=android.os.Build.VERSION.SDK_INT>=26?new android.app.Notification.Builder(c,channel):new android.app.Notification.Builder(c);
                    b.setSmallIcon(android.R.drawable.ic_popup_reminder).setContentTitle("ImmOptima · Votre suivi locatif").setContentText("Une ou plusieurs échéances sont à vérifier dans votre suivi.").setVisibility(android.app.Notification.VISIBILITY_PRIVATE).setContentIntent(tap).setAutoCancel(true);nm.notify(7093,b.build());
                    prefs(c).edit().putStringSet("sent",sent).apply();
                }else{prefs(c).edit().putBoolean("enabled",false).apply();}
            }
        }catch(Exception ignored){}schedule(c);
    }
}
'''
(p.parent/'ImmOptimaReminders.java').write_text(receiver)
manifest=root/'app/src/main/AndroidManifest.xml';s=manifest.read_text();s=s.replace('<application','<uses-permission android:name="android.permission.POST_NOTIFICATIONS"/>\n    <uses-permission android:name="android.permission.RECEIVE_BOOT_COMPLETED"/>\n    <application',1).replace('</application>','<receiver android:name="com.monpatrimoine.app.ImmOptimaReminders" android:exported="false"><intent-filter><action android:name="android.intent.action.BOOT_COMPLETED"/><action android:name="android.intent.action.MY_PACKAGE_REPLACED"/><action android:name="android.intent.action.TIMEZONE_CHANGED"/><action android:name="android.intent.action.TIME_SET"/></intent-filter></receiver>\n</application>');manifest.write_text(s)
