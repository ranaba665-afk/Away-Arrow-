import os, re
p = 'android/app/src/main/AndroidManifest.xml'
app_id = os.environ.get('ADMOB_APP_ID') or 'ca-app-pub-3940256099942544~3347511713'  # Google test app ID
s = open(p, encoding='utf-8').read()
if 'com.google.android.gms.ads.APPLICATION_ID' not in s:
    m = re.search(r'<application[^>]*>', s)
    tag = '\n        <meta-data android:name="com.google.android.gms.ads.APPLICATION_ID" android:value="%s"/>' % app_id
    s = s[:m.end()] + tag + s[m.end():]
    open(p, 'w', encoding='utf-8').write(s)
print('manifest ok:', app_id)
