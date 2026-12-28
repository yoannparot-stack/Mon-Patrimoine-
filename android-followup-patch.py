"""Local PDF rendering and explicit Android share sheet. No mail service or automatic sends."""
from pathlib import Path
import sys
p=Path(sys.argv[1])/'app/src/main/java/com/monpatrimoine/app/MainActivity.java'
s=p.read_text()
anchor='@JavascriptInterface public void printBankSummary() {'
assert s.count(anchor)==1 and 'renderFollowupPdf(' not in s
s=s.replace(anchor,'''@JavascriptInterface public void openFollowupContact(String kind,String value){
                runOnUiThread(() -> {if(!immoptimaRentalOrigin()||value==null)return;try{
                    android.content.Intent intent;
                    if("email".equals(kind)&&value.length()<=254&&android.util.Patterns.EMAIL_ADDRESS.matcher(value).matches())intent=new android.content.Intent(android.content.Intent.ACTION_SENDTO,android.net.Uri.fromParts("mailto",value,null));
                    else if("phone".equals(kind)&&value.matches("[+0-9 ().-]{3,40}"))intent=new android.content.Intent(android.content.Intent.ACTION_DIAL,android.net.Uri.fromParts("tel",value.replaceAll("[^+0-9]",""),null));
                    else return;
                    startActivity(intent);
                }catch(Exception e){android.widget.Toast.makeText(MainActivity.this,"Aucune application adaptée n’est disponible.",android.widget.Toast.LENGTH_LONG).show();}});
            }
            @JavascriptInterface public void renderFollowupPdf(String html,String title,String requestId){
                runOnUiThread(() -> {if(immoptimaRentalOrigin()) beginFollowupPdf(html,title,requestId);});
            }
            @JavascriptInterface public void shareFollowupPdf(String data,String filename,String email,String subject,String body){
                runOnUiThread(() -> {if(immoptimaRentalOrigin()) shareFollowupPdfFile(data,filename,email,subject,body);});
            }
            '''+anchor,1)
marker='    private void beginSaveFile(String content, String filename, String mimeType) {'
assert s.count(marker)==1
methods=r'''    private android.webkit.WebView followupPdfView;
    private void followupPdfResult(String id,String data,String error){
        if(immoptimaRentalOrigin())webView.evaluateJavascript("window.ioFollowupPdfResult && window.ioFollowupPdfResult("+org.json.JSONObject.quote(id)+","+org.json.JSONObject.quote(data)+","+org.json.JSONObject.quote(error)+")",null);
    }
    private void beginFollowupPdf(String html,String title,String requestId){
        if(requestId==null||!requestId.matches("[a-zA-Z0-9_-]{1,100}"))return;
        if(followupPdfView!=null){followupPdfResult(requestId,"","Un PDF est déjà en cours de préparation.");return;}
        if(html==null||html.length()>4000000||!html.startsWith("<!doctype html>")){followupPdfResult(requestId,"","Document invalide ou trop volumineux.");return;}
        final android.webkit.WebView paper=new android.webkit.WebView(this);followupPdfView=paper;
        paper.getSettings().setJavaScriptEnabled(false);paper.getSettings().setAllowFileAccess(false);paper.getSettings().setAllowContentAccess(false);paper.getSettings().setBlockNetworkLoads(true);
        final String job=title==null?"Document ImmOptima":title.substring(0,Math.min(title.length(),150));
        final java.util.concurrent.atomic.AtomicBoolean finished=new java.util.concurrent.atomic.AtomicBoolean(false);
        final android.os.Handler handler=new android.os.Handler(android.os.Looper.getMainLooper());
        final java.util.function.BiConsumer<String,String> finish=(data,error)->{
            if(!finished.compareAndSet(false,true))return;
            if(followupPdfView==paper)followupPdfView=null;
            followupPdfResult(requestId,data,error);paper.stopLoading();paper.destroy();
        };
        handler.postDelayed(()->finish.accept("","La préparation du PDF a expiré. Réessayez."),30000);
        paper.setWebViewClient(new android.webkit.WebViewClient(){
            boolean started=false;
            @Override public boolean shouldOverrideUrlLoading(android.webkit.WebView view,String url){return true;}
            @Override public void onPageFinished(android.webkit.WebView view,String url){
                if(started||finished.get())return;started=true;
                try{
                    final android.print.PrintDocumentAdapter adapter=paper.createPrintDocumentAdapter(job);
                    final android.print.PrintAttributes attrs=new android.print.PrintAttributes.Builder().setMediaSize(android.print.PrintAttributes.MediaSize.ISO_A4).setResolution(new android.print.PrintAttributes.Resolution("pdf","PDF",300,300)).setMinMargins(android.print.PrintAttributes.Margins.NO_MARGINS).setColorMode(android.print.PrintAttributes.COLOR_MODE_COLOR).build();
                    adapter.onStart();
                    adapter.onLayout(null,attrs,new android.os.CancellationSignal(),new android.print.PrintDocumentAdapter.LayoutResultCallback(){
                        @Override public void onLayoutFailed(CharSequence error){adapter.onFinish();finish.accept("","Création du PDF impossible.");}
                        @Override public void onLayoutCancelled(){adapter.onFinish();finish.accept("","Préparation du PDF annulée.");}
                        @Override public void onLayoutFinished(android.print.PrintDocumentInfo info,boolean changed){
                            if(finished.get())return;
                            try{
                                final java.io.File file=java.io.File.createTempFile("immoptima-pdf-",".pdf",getCacheDir());
                                final android.os.ParcelFileDescriptor fd=android.os.ParcelFileDescriptor.open(file,android.os.ParcelFileDescriptor.MODE_READ_WRITE|android.os.ParcelFileDescriptor.MODE_TRUNCATE);
                                adapter.onWrite(new android.print.PageRange[]{android.print.PageRange.ALL_PAGES},fd,new android.os.CancellationSignal(),new android.print.PrintDocumentAdapter.WriteResultCallback(){
                                    private void done(String message){try{fd.close();}catch(Exception ignored){}adapter.onFinish();try{if(!message.isEmpty())throw new java.io.IOException(message);if(file.length()<5||file.length()>5242880)throw new java.io.IOException("PDF trop volumineux (5 Mo maximum).");byte[] bytes=java.nio.file.Files.readAllBytes(file.toPath());finish.accept(android.util.Base64.encodeToString(bytes,android.util.Base64.NO_WRAP),"");}catch(Exception e){finish.accept("",e.getMessage()==null?"PDF indisponible.":e.getMessage());}finally{file.delete();}}
                                    @Override public void onWriteFinished(android.print.PageRange[] pages){done("");}
                                    @Override public void onWriteFailed(CharSequence error){done("Création du PDF impossible.");}
                                    @Override public void onWriteCancelled(){done("Préparation du PDF annulée.");}
                                });
                            }catch(Exception e){adapter.onFinish();finish.accept("","Création du PDF impossible.");}
                        }
                    },new android.os.Bundle());
                }catch(Exception e){finish.accept("","Création du PDF impossible.");}
            }
        });
        paper.loadDataWithBaseURL(null,html,"text/html","UTF-8",null);
    }
    private void shareFollowupPdfFile(String data,String filename,String email,String subject,String body){
        try{
            if(email==null||email.length()>254||email.contains("\n")||email.contains("\r")||!android.util.Patterns.EMAIL_ADDRESS.matcher(email).matches())throw new IllegalArgumentException();
            if(data==null||data.length()>7000000||filename==null||!filename.matches("[a-zA-Z0-9_-]+[.]pdf"))throw new IllegalArgumentException();
            byte[] bytes=android.util.Base64.decode(data,android.util.Base64.DEFAULT);
            if(bytes.length<5||bytes.length>5242880||!new String(bytes,0,5,java.nio.charset.StandardCharsets.US_ASCII).equals("%PDF-"))throw new IllegalArgumentException();
            java.io.File dir=new java.io.File(getCacheDir(),"shared_backups");if(!dir.exists()&&!dir.mkdirs())throw new java.io.IOException();
            java.io.File file=java.io.File.createTempFile("ImmOptima-document-",".pdf",dir);
            try(java.io.FileOutputStream out=new java.io.FileOutputStream(file)){out.write(bytes);}
            android.net.Uri uri=androidx.core.content.FileProvider.getUriForFile(this,getPackageName()+".backupfileprovider",file);
            android.content.Intent send=new android.content.Intent(android.content.Intent.ACTION_SEND);send.setType("application/pdf");send.putExtra(android.content.Intent.EXTRA_EMAIL,new String[]{email});send.putExtra(android.content.Intent.EXTRA_SUBJECT,subject==null?"Document ImmOptima":subject.substring(0,Math.min(subject.length(),300)));send.putExtra(android.content.Intent.EXTRA_TEXT,body==null?"":body.substring(0,Math.min(body.length(),4000)));send.putExtra(android.content.Intent.EXTRA_STREAM,uri);send.setClipData(android.content.ClipData.newUri(getContentResolver(),"Document ImmOptima",uri));send.addFlags(android.content.Intent.FLAG_GRANT_READ_URI_PERMISSION);startActivity(android.content.Intent.createChooser(send,"Choisir votre messagerie · vérifier puis envoyer"));
        }catch(Exception e){android.widget.Toast.makeText(this,"Partage impossible : vérifiez le courriel, le PDF et la présence d’une messagerie.",android.widget.Toast.LENGTH_LONG).show();}
    }
'''
s=s.replace(marker,methods+marker,1)
p.write_text(s)
print('PASS local PDF and explicit mail handoff installed')
