"""Read fixed public RSS sources outside WebView CORS. No customer data or arbitrary URL input."""
from pathlib import Path
import sys
p=Path(sys.argv[1])/'app/src/main/java/com/monpatrimoine/app/MainActivity.java'
s=p.read_text()
if 'public void refreshRealEstateNews(' in s:
    raise SystemExit('News bridge already present; use a clean source project.')
anchor='@JavascriptInterface public void printBankSummary() {'
assert s.count(anchor)==1
bridge='''@JavascriptInterface public void refreshRealEstateNews(String token) {
                runOnUiThread(() -> {
                    if (!immoptimaRentalOrigin() || token == null || !token.matches("[a-zA-Z0-9.-]{1,100}")) return;
                    if (newsRefreshInProgress) {
                        webView.evaluateJavascript("window.ioNewsFeedResult && window.ioNewsFeedResult("+org.json.JSONObject.quote(token)+",[],1)",null);
                        return;
                    }
                    newsRefreshInProgress=true;
                    new Thread(() -> {
                        org.json.JSONArray rows=new org.json.JSONArray(); int failures=0;
                        String[][] feeds={
                            {"service-public","https://www.service-public.gouv.fr/abonnements/rss/actu-actualites-particuliers.rss"},
                            {"economie","https://www.economie.gouv.fr/rss/toutesactualites"},
                            {"logement","https://ecologie.gouv.fr/rss-actualites.xml"}
                        };
                        for(String[] feed:feeds){
                            try { org.json.JSONObject row=new org.json.JSONObject();row.put("id",feed[0]);row.put("xml",readNewsFeed(feed[1]));rows.put(row); }
                            catch(Exception error){ failures++; }
                        }
                        final String data=rows.toString(); final int errors=failures;
                        runOnUiThread(() -> {
                            newsRefreshInProgress=false;
                            if(immoptimaRentalOrigin()) webView.evaluateJavascript("window.ioNewsFeedResult && window.ioNewsFeedResult("+org.json.JSONObject.quote(token)+","+data+","+errors+")",null);
                        });
                    }).start();
                });
            }
            '''
s=s.replace(anchor,bridge+anchor,1)
marker='    private void beginSaveFile(String content, String filename, String mimeType) {'
assert marker in s
methods='''    private boolean newsRefreshInProgress=false;
    private String readNewsFeed(String location) throws Exception {
        String firstHost=new java.net.URL(location).getHost();
        for(int redirect=0;redirect<4;redirect++){
            java.net.URL url=new java.net.URL(location);
            String host=url.getHost();
            if(!"https".equals(url.getProtocol()) || url.getUserInfo()!=null || url.getPort()!=-1
                || !(host.equals(firstHost) || firstHost.equals("ecologie.gouv.fr") && host.equals("www.ecologie.gouv.fr"))) throw new java.io.IOException("Source non admise");
            javax.net.ssl.HttpsURLConnection c=(javax.net.ssl.HttpsURLConnection)url.openConnection();
            c.setInstanceFollowRedirects(false);c.setConnectTimeout(8000);c.setReadTimeout(10000);
            c.setRequestProperty("User-Agent","ImmOptima-News/1.0");c.setRequestProperty("Accept","application/rss+xml, application/atom+xml, application/xml, text/xml");
            try {
                int code=c.getResponseCode();
                if(code>=300&&code<400){String next=c.getHeaderField("Location");if(next==null)throw new java.io.IOException("Redirection invalide");location=new java.net.URL(url,next).toString();continue;}
                if(code!=200)throw new java.io.IOException("Source indisponible");
                try(java.io.InputStream in=c.getInputStream();java.io.ByteArrayOutputStream out=new java.io.ByteArrayOutputStream()){
                    byte[] buffer=new byte[8192];int n;
                    while((n=in.read(buffer))!=-1){if(out.size()+n>750000)throw new java.io.IOException("Flux trop volumineux");out.write(buffer,0,n);}
                    return out.toString("UTF-8");
                }
            } finally {c.disconnect();}
        }
        throw new java.io.IOException("Trop de redirections");
    }
'''
s=s.replace(marker,methods+marker,1)
p.write_text(s)
