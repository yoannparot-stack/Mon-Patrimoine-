from pathlib import Path
import sys
p=Path(sys.argv[1])/'app/src/main/java/com/monpatrimoine/app/MainActivity.java'
s=p.read_text()
if 'immoptimaAccessCheck(' in s: sys.exit(0)
a='            @JavascriptInterface public void immoptimaCloudRead() {'
assert a in s
s=s.replace(a,'''            @JavascriptInterface public void immoptimaRentalTrial(String requestId, boolean start) {
                runOnUiThread(() -> {
                    FirebaseUser user=FirebaseAuth.getInstance().getCurrentUser();
                    if(user==null) { notifyRentalTrial(requestId,"",false,0,"AUTH_REQUIRED"); return; }
                    if (!immoptimaRentalOrigin()) return;
                    final String uid=user.getUid();
                    user.getIdToken(false).addOnSuccessListener(auth -> new Thread(() -> {
                        java.net.HttpURLConnection connection=null;
                        try {
                            connection=(java.net.HttpURLConnection)new java.net.URL("https://europe-west1-immoptima-6af3b.cloudfunctions.net/rentalTrial").openConnection();
                            connection.setConnectTimeout(15000);connection.setReadTimeout(15000);connection.setInstanceFollowRedirects(false);
                            connection.setRequestMethod("POST");connection.setDoOutput(true);
                            connection.setRequestProperty("Authorization","Bearer "+auth.getToken());
                            connection.setRequestProperty("Content-Type","application/json");
                            JSONObject payload=new JSONObject();payload.put("start",start);
                            byte[] body=payload.toString().getBytes(java.nio.charset.StandardCharsets.UTF_8);
                            try(java.io.OutputStream out=connection.getOutputStream()){out.write(body);}
                            int status=connection.getResponseCode();
                            java.io.InputStream stream=status==200?connection.getInputStream():connection.getErrorStream();
                            if(stream==null)throw new java.io.IOException();
                            java.io.ByteArrayOutputStream bytes=new java.io.ByteArrayOutputStream();
                            try(java.io.InputStream in=stream){byte[] chunk=new byte[512];int length;while((length=in.read(chunk))!=-1){if(bytes.size()+length>4096)throw new java.io.IOException();bytes.write(chunk,0,length);}}
                            JSONObject result=new JSONObject(new String(bytes.toByteArray(),java.nio.charset.StandardCharsets.UTF_8));
                            boolean allowed=status==200&&result.optBoolean("allowed",false)&&"ACTIVE".equals(result.optString("code"));
                            notifyRentalTrial(requestId,uid,allowed,result.optLong("startedAt",0),status==200?result.optString("code","UNAVAILABLE"):"UNAVAILABLE");
                        } catch(Exception error){notifyRentalTrial(requestId,uid,false,0,"UNAVAILABLE");}
                        finally {if(connection!=null)connection.disconnect();}
                    }).start()).addOnFailureListener(error -> notifyRentalTrial(requestId,uid,false,0,"UNAVAILABLE"));
                });
            }
            @JavascriptInterface public void immoptimaAccessCheck(String requestId, int count) {
                runOnUiThread(() -> {
                    FirebaseUser user=FirebaseAuth.getInstance().getCurrentUser();
                    if(user==null) { notifyImmoptimaAccess(requestId,"",false,0,false); return; }
                    final String uid=user.getUid();
                    FirebaseFirestore.getInstance().collection("accountAccess").document(uid)
                        .get(com.google.firebase.firestore.Source.SERVER).addOnSuccessListener(doc -> {
                            FirebaseUser current=FirebaseAuth.getInstance().getCurrentUser();
                            com.google.firebase.Timestamp until=doc.getTimestamp("expiresAt");
                            boolean allowed=current!=null && uid.equals(current.getUid()) &&
                                (Boolean.TRUE.equals(doc.getBoolean("owner")) ||
                                 ("active".equals(doc.getString("status")) && until!=null && until.toDate().getTime()>System.currentTimeMillis()));
                            notifyImmoptimaAccess(requestId,uid,allowed,until==null?0:until.toDate().getTime(),Boolean.TRUE.equals(doc.getBoolean("owner")));
                        }).addOnFailureListener(error -> notifyImmoptimaAccess(requestId,uid,false,0,false));
                });
            }
'''+a,1)
a='    private static final int IMMOPTIMA_LOGIN_REQUEST = 7414;'
assert a in s
s=s.replace(a,'''    private void notifyRentalTrial(String requestId,String uid,boolean allowed,long startedAt,String code) {
        FirebaseUser current=FirebaseAuth.getInstance().getCurrentUser();
        if(current==null || !uid.equals(current.getUid())) { allowed=false; code="ACCOUNT_CHANGED"; }
        try {
            JSONObject data=new JSONObject();data.put("requestId",requestId);data.put("uid",uid);data.put("allowed",allowed);data.put("startedAt",startedAt);data.put("code",code);
            runOnUiThread(() -> webView.evaluateJavascript("window.immoptimaNativeRentalTrialResult&&window.immoptimaNativeRentalTrialResult("+data.toString()+")",null));
        } catch(Exception ignored) {}
    }
    private void notifyImmoptimaAccess(String requestId,String uid,boolean allowed,long expiresAt,boolean owner) {
        try {
            JSONObject data=new JSONObject();data.put("requestId",requestId);data.put("uid",uid);data.put("allowed",allowed);data.put("expiresAt",expiresAt);data.put("owner",owner);
            runOnUiThread(() -> webView.evaluateJavascript("window.immoptimaNativeAccessResult&&window.immoptimaNativeAccessResult("+data.toString()+")",null));
        } catch(Exception ignored) {}
    }
'''+a,1)
p.write_text(s)
