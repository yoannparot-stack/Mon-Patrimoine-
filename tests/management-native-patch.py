"""Exercise native source integration only; deliberately no Gradle build or APK."""
import tempfile,pathlib,subprocess,xml.etree.ElementTree as ET
with tempfile.TemporaryDirectory() as d:
 root=pathlib.Path(d);p=root/'app/src/main/java/com/monpatrimoine/app/MainActivity.java';p.parent.mkdir(parents=True)
 p.write_text('class MainActivity {\n @JavascriptInterface public void printBankSummary() { }\n private void beginSaveWord(String a,String b){startActivityForResult(intent, REQUEST_CREATE_FILE);}\n    private void beginSaveFile(String content, String filename, String mimeType) { }\n}')
 m=root/'app/src/main/AndroidManifest.xml';m.write_text('<manifest xmlns:android="http://schemas.android.com/apk/res/android"><application></application></manifest>')
 subprocess.run(['python','android-management-patch.py',str(root)],check=True)
 s=p.read_text();r=(p.parent/'ImmOptimaReminders.java').read_text();ET.fromstring(m.read_text())
 assert 'onRequestPermissionsResult' in s and '7091' in s
 assert 'REQUEST_EXPORT_DOCUMENT' not in s and 'startActivityForResult(intent,REQUEST_CREATE_FILE)' in s
 assert 'immoptimaRentalOrigin()' in s and 'bytes.length>5242880' in s
 assert 'setWindow(' in r and 'setExact' not in r and 'SCHEDULE_EXACT_ALARM' not in m.read_text()
 assert 'getCurrentUser()' in r and 'VISIBILITY_PRIVATE' in r
 assert 'retainAll(active)' in r and 'ownerValid(c)' in r
 assert 'POST_NOTIFICATIONS' in m.read_text() and 'RECEIVE_BOOT_COMPLETED' in m.read_text()
 assert 'r.getString("label")' not in r and 'r.getString("name")' not in r
 print('PASS native management source patch: consent, private reminders, account guard, inexact alarm, boot receiver, bounded binary save and existing request code; no APK built')
