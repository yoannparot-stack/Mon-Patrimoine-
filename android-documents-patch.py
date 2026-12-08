"""Local OOXML export and fixed public mortgage-rate source; no customer upload."""
from pathlib import Path
import sys
p=Path(sys.argv[1])/'app/src/main/java/com/monpatrimoine/app/MainActivity.java';s=p.read_text()
anchor='@JavascriptInterface public void printBankSummary() {'
pos=s.index(anchor)
bridge='''@JavascriptInterface public void saveWordDocument(String data, String filename) {
                runOnUiThread(() -> { if (immoptimaRentalOrigin()) beginSaveWord(data, filename); });
            }
            @JavascriptInterface public void refreshMortgageRates() {
                runOnUiThread(() -> {
                if (!immoptimaRentalOrigin()) return;
                new Thread(() -> {
                    String html = "", url = "", error = "";
                    try {
                        String index = readRatePage("https://lobservatoire.creditlogement.fr/analyses-mensuelles/");
                        java.util.regex.Matcher m = java.util.regex.Pattern.compile("https://lobservatoire[.]creditlogement[.]fr/publications/analyse-marche-immobilier-[a-z-]+-20[0-9]{2}/").matcher(index);
                        if (!m.find()) throw new java.io.IOException("Publication mensuelle introuvable");
                        url = m.group(); html = readRatePage(url);
                    } catch (Exception e) { error = "Actualisation indisponible : dernier repère daté conservé."; }
                    final String a = html, b = url, c = error;
                    runOnUiThread(() -> { if (immoptimaRentalOrigin()) webView.evaluateJavascript("window.ioMortgageRateResult && window.ioMortgageRateResult(" + org.json.JSONObject.quote(a) + "," + org.json.JSONObject.quote(b) + "," + org.json.JSONObject.quote(c) + ")", null); });
                }).start();
                });
            }
            '''
s=s[:pos]+bridge+s[pos:]
marker='    private void beginSaveFile(String content, String filename, String mimeType) {'
methods='''    private byte[] pendingExportBytes;
    private void beginSaveWord(String data, String filename) {
        if (pendingExportContent != null || pendingExportBytes != null) { reportSaveResult(false, "Un enregistrement est déjà en cours."); return; }
        try {
            if (data == null || data.length() > 4000000 || filename == null || !filename.matches("[a-zA-Z0-9_-]+[.]docx")) throw new IllegalArgumentException("Document Word invalide");
            byte[] binary = android.util.Base64.decode(data, android.util.Base64.DEFAULT);
            if (binary.length < 4 || binary[0] != 80 || binary[1] != 75) throw new IllegalArgumentException("Document Word invalide");
            pendingExportBytes = binary;
            Intent intent = new Intent(Intent.ACTION_CREATE_DOCUMENT);
            intent.addCategory(Intent.CATEGORY_OPENABLE);
            intent.setType("application/vnd.openxmlformats-officedocument.wordprocessingml.document");
            intent.putExtra(Intent.EXTRA_TITLE, filename);
            startActivityForResult(intent, REQUEST_SAVE_FILE);
        } catch (Exception e) { pendingExportBytes = null; reportSaveResult(false, e.getMessage()); }
    }
    private String readRatePage(String address) throws Exception {
        java.net.URL url = new java.net.URL(address);
        if (!"https".equals(url.getProtocol()) || !"lobservatoire.creditlogement.fr".equals(url.getHost())) throw new java.io.IOException("Source non autorisée");
        javax.net.ssl.HttpsURLConnection c = (javax.net.ssl.HttpsURLConnection) url.openConnection();
        c.setConnectTimeout(8000); c.setReadTimeout(8000); c.setInstanceFollowRedirects(false);
        c.setRequestProperty("User-Agent", "ImmOptima/1.3 public-rate-reader");
        try {
            int status = c.getResponseCode();
            if (status != 200) throw new java.io.IOException("Source indisponible");
            try (java.io.InputStream in = c.getInputStream(); java.io.ByteArrayOutputStream out = new java.io.ByteArrayOutputStream()) {
                byte[] buffer = new byte[8192]; int n;
                while ((n = in.read(buffer)) != -1) { if (out.size() + n > 2000000) throw new java.io.IOException("Publication trop volumineuse"); out.write(buffer, 0, n); }
                return out.toString("UTF-8");
            }
        } finally { c.disconnect(); }
    }
'''
s=s.replace(marker,methods+marker,1)
s=s.replace('out.write((pendingExportContent == null ? "" : pendingExportContent).getBytes(StandardCharsets.UTF_8));','out.write(pendingExportBytes != null ? pendingExportBytes : (pendingExportContent == null ? "" : pendingExportContent).getBytes(StandardCharsets.UTF_8));')
s=s.replace('pendingExportContent = null;', 'pendingExportContent = null; pendingExportBytes = null;')
# Preserve both payloads until the selector returns; reject overlapping text saves.
s=s.replace(marker,marker+'\n        if (pendingExportBytes != null || pendingExportContent != null) { reportSaveResult(false, "Un enregistrement est déjà en cours."); return; }',1)
p.write_text(s)
