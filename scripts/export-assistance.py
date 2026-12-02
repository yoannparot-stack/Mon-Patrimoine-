#!/usr/bin/env python3
"""Export customer help and a private owner support kit. No APK, network or mail."""
from pathlib import Path
import hashlib,html,json,subprocess,sys,zipfile
ROOT=Path(__file__).resolve().parents[1]
out=Path(sys.argv[1]).resolve();out.mkdir(parents=True,exist_ok=True)
data=json.loads(subprocess.check_output(['node','-e',"const h=require('./help-search.js');process.stdout.write(JSON.stringify({guide:h.guide,faq:h.faq}))"],cwd=ROOT,text=True))
esc=html.escape
body=''.join('<section id="guide-'+str(i)+'"><h2>'+str(i)+'. '+esc(t)+'</h2><p>'+esc(b)+'</p></section>' for i,(t,b) in enumerate(data['guide'],1))
body+='<h2 id="faq">Questions fréquentes</h2>'+''.join('<details><summary>'+esc(q)+'</summary><p>'+esc(a)+'</p></details>' for q,a in data['faq'])
css='*{box-sizing:border-box}body{margin:0;background:#f4f8fc;color:#122044;font:16px/1.65 system-ui,sans-serif}main{max-width:860px;margin:auto;padding:24px 18px 48px}header{background:#062c53;color:white;border-radius:20px;padding:24px;border-bottom:5px solid #08cbb0}header h1{margin:0;font-size:30px}header p{margin:8px 0 0}nav{display:flex;flex-wrap:wrap;gap:12px;padding:18px 0}a{color:#0757aa;overflow-wrap:anywhere}section,details{background:white;border:1px solid #d5e1ef;border-radius:14px;padding:16px;margin:14px 0;overflow-wrap:anywhere}h2{font-size:21px;line-height:1.35}summary{cursor:pointer;font-weight:650}footer{margin-top:24px;font-size:14px}@media print{body{background:white}header{background:white;color:#122044}details{break-inside:avoid}details>p{display:block!important}nav{display:none}}'
page='<!doctype html><html lang="fr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ImmOptima — guide client et FAQ</title><style>'+css+'</style><main><header><h1>ImmOptima</h1><p>Votre guide de démarrage et vos questions fréquentes</p><p>Un seul outil pour tout votre patrimoine</p></header><nav aria-label="Sommaire"><a href="#guide-1">Démarrage rapide</a><a href="#faq">Questions fréquentes</a><a href="mailto:immoptima12@gmail.com">Assistance par e-mail</a></nav><p>Guide du 2 décembre 2026 pour la prochaine version intégrant cette aide. Les APK V69/V70 déjà livrées ne contiennent pas encore ces ajouts. L’ouverture de ce guide n’active ni essai ni abonnement.</p>'+body+'<footer>Assistance : <a href="mailto:immoptima12@gmail.com">immoptima12@gmail.com</a>. Masquez vos données personnelles dans vos captures. Aucun mot de passe, code ni sauvegarde complète n’est nécessaire au premier contact.</footer></main></html>'
name='ImmOptima-Guide-client-et-FAQ.html';target=out/name;target.write_text(page)
files={'client/'+name:target.read_bytes()}
for f in (ROOT/'docs/assistance').iterdir():
 if f.is_file():files[('client/' if f.name in ['DEMARRAGE-RAPIDE.md','FAQ-CLIENT.md'] else 'interne-editeur/')+f.name]=f.read_bytes()
files['LIRE-EN-PREMIER.md']='''# ImmOptima — étape 5 : guide et assistance

Préparation finalisée dans les sources, sans nouveau binaire. Les APK V69/V70 restent inchangées.

Le dossier client contient le démarrage rapide et les 22 questions fréquentes, avec une version HTML autonome consultable hors connexion. Le dossier interne-editeur contient les 14 modèles d’e-mails, la procédure et un suivi vierge. Ne pas transmettre ce dossier interne comme guide public.

Assistance exclusivement par immoptima12@gmail.com. Aucun e-mail envoyé, aucun achat activé, aucun fichier APK ou AAB généré par cet export. Le fonctionnement réel de la boîte mail et les services distants ne sont pas certifiés par ces documents.
'''.encode()
files['SHA256.json']=(json.dumps({n:hashlib.sha256(b).hexdigest() for n,b in sorted(files.items())},ensure_ascii=False,indent=2)+'\n').encode()
zpath=out/'ImmOptima-Etape5-Guide-et-Assistance.zip'
with zipfile.ZipFile(zpath,'w',zipfile.ZIP_DEFLATED) as z:
 for n,b in sorted(files.items()):z.writestr(n,b)
with zipfile.ZipFile(zpath) as z:
 assert not any(n.endswith(('.apk','.aab')) for n in z.namelist())
 for n,h in json.loads(z.read('SHA256.json')).items():assert hashlib.sha256(z.read(n)).hexdigest()==h
print(json.dumps({'html':str(target),'kit':str(zpath),'files':len(files),'apkGenerated':False},ensure_ascii=False))
