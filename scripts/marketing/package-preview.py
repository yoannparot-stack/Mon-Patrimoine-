"""Package exact source screenshots for private visual review. Does not edit images."""
from pathlib import Path
import base64,hashlib,html,json,sys,zipfile
from PIL import Image
ROOT=Path(__file__).resolve().parents[2]
out=Path(sys.argv[1]).resolve();spec=json.loads((ROOT/'google-play-beta/visuels-etape6/SEQUENCE-FR.json').read_text());cards=[];files={}
for i,s in enumerate(spec['screens'],1):
 p=out/'captures'/s['file']
 with Image.open(p) as im:assert im.size==(1080,1920) and im.mode=='RGB',(p,im.size,im.mode)
 b=p.read_bytes();files['captures-sources/'+p.name]=b;src='data:image/png;base64,'+base64.b64encode(b).decode()
 cards.append('<article><span>'+str(i).zfill(2)+'</span><h2>'+html.escape(s['title'])+'</h2><p>'+html.escape(s['subtitle'])+'</p><img alt="'+html.escape(s['alt'],quote=True)+'" src="'+src+'"><p class="note">Capture source · données fictives</p></article>')
css='*{box-sizing:border-box}body{margin:0;background:#f2f6fa;color:#142744;font:16px/1.5 system-ui,sans-serif}header{background:#06233e;color:white;padding:28px max(18px,calc((100vw - 1300px)/2))}header h1{margin:0 0 8px}header b{color:#18d4bd}main{max-width:1340px;margin:auto;padding:20px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px}article{background:white;border:1px solid #d5e0ed;border-radius:20px;padding:20px}article>span{color:#007e83;font-size:13px;font-weight:700}h2{font-size:23px;line-height:1.2;min-height:56px}p{font-size:14px}img{width:100%;height:auto;border:1px solid #dce5ef;border-radius:12px}.note{font-size:12px;color:#5a6c85}footer{max-width:1300px;margin:0 auto 30px;padding:0 20px;font-size:14px}@media(max-width:850px){main{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:550px){main{grid-template-columns:1fr}h2{min-height:0}}'
page='<!doctype html><html lang="fr"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>ImmOptima — six écrans à regarder</title><style>'+css+'</style><header><h1>Imm<b>Optima</b> — six écrans à regarder</h1><p>Votre patrimoine. Enfin une vue claire.</p><p>Captures fidèles des sources préparées — données de démonstration — 3 décembre 2026</p></header><main>'+''.join(cards)+'</main><footer>Ces captures sont distinctes des planches commerciales générées présentées dans la conversation. Rendu Chromium mobile de la préparation client, accès Premium simulé ; aucun compte Google ni achat réel. Aucun APK généré. L’aide de l’étape 5 sera incluse dans un futur binaire. Les maquettes et les exports de publication restent à relire avant dépôt Google Play.</footer></html>'
name='ImmOptima-Six-ecrans-a-regarder.html';(out/name).write_text(page);files[name]=(out/name).read_bytes()
for p in (ROOT/'google-play-beta/visuels-etape6').iterdir():
 if p.is_file():files['presentation/'+p.name]=p.read_bytes()
files['provenance-captures.json']=(out/'captures/provenance.json').read_bytes();files['SHA256.json']=(json.dumps({n:hashlib.sha256(b).hexdigest() for n,b in sorted(files.items())},indent=2)+'\n').encode()
zpath=out/'ImmOptima-Etape6-Captures-et-Accroches.zip'
with zipfile.ZipFile(zpath,'w',zipfile.ZIP_DEFLATED) as z:
 for n,b in sorted(files.items()):z.writestr(n,b)
with zipfile.ZipFile(zpath) as z:
 for n,h in json.loads(z.read('SHA256.json')).items():assert hashlib.sha256(z.read(n)).hexdigest()==h
 assert not any(n.endswith(('.apk','.aab')) for n in z.namelist())
print(json.dumps({'screens':6,'dimensions':[1080,1920],'color':'RGB','html':str(out/name),'zip':str(zpath),'apkGenerated':False},ensure_ascii=False))
