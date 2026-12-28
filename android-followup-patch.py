"""Local PDF rendering and explicit Android share sheet. No mail service or automatic sends."""
from pathlib import Path
import sys
p=Path(sys.argv[1])/'app/src/main/java/com/monpatrimoine/app/MainActivity.java'
s=p.read_text()
anchor='@JavascriptInterface public void printBankSummary() {'
assert s.count(anchor)==1 and 'shareFollowupPdf(' not in s
s=s.replace(anchor,'''@JavascriptInterface public void openFollowupContact(String kind,String value){
                runOnUiThread(() -> {if(!immoptimaRentalOrigin()||value==null)return;try{
                    android.content.Intent intent;
                    if("email".equals(kind)&&value.length()<=254&&android.util.Patterns.EMAIL_ADDRESS.matcher(value).matches())intent=new android.content.Intent(android.content.Intent.ACTION_SENDTO,android.net.Uri.fromParts("mailto",value,null));
                    else if("phone".equals(kind)&&value.matches("[+0-9 ().-]{3,40}"))intent=new android.content.Intent(android.content.Intent.ACTION_DIAL,android.net.Uri.fromParts("tel",value.replaceAll("[^+0-9]",""),null));
                    else return;
                    startActivity(intent);
                }catch(Exception e){android.widget.Toast.makeText(MainActivity.this,"Aucune application adaptée n’est disponible.",android.widget.Toast.LENGTH_LONG).show();}});
            }
            @JavascriptInterface public void shareFollowupPdf(String data,String filename,String email,String subject,String body){
                runOnUiThread(() -> {if(immoptimaRentalOrigin()) shareFollowupPdfFile(data,filename,email,subject,body);});
            }
            '''+anchor,1)
marker='    private void beginSaveFile(String content, String filename, String mimeType) {'
assert s.count(marker)==1
methods=r'''    private void shareFollowupPdfFile(String data,String filename,String email,String subject,String body){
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
