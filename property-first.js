/* New clients build a useful property file before seeing a financial balance. */
(function(root,factory){
 const api=factory(typeof module==='object'&&module.exports?require('./property-readiness.js'):root.ImmOptimaReadiness,typeof module==='object'&&module.exports?require('./rental-management.js'):root.ImmOptimaRentalManagement);
 if(typeof module==='object'&&module.exports){module.exports=api;return}root.ImmOptimaPropertyFirst=api;
 const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 root.ioPropertyWelcome=function(pid){const p=db.properties.find(p=>p.id===pid);if(!p)return;root.ioSoloBack?.();root.showPage('immobilier');const next=root.ioClientNext?.(p),ready=root.ImmOptimaReadiness.assess(p,db.loans).ready.cash;
  const el=root.ioSoloSurface(ready?'Votre suivi est prêt à être consulté':'Votre logement est enregistré',
   '<div class="solo-first-win"><h3>'+esc(p.name)+'</h3><p>'+esc(api.message(p))+'</p></div><ol class="io-property-path"><li>Identifier le logement</li><li>Préparer le suivi adapté à sa situation</li><li>Compléter les finances pour découvrir le bilan</li></ol><div class="backup-choice-actions">'+(next?'<button class="primary io-next-spotlight" type="button" data-property-continue>'+esc(next.label)+' →</button>':'<button class="primary" type="button" data-property-view>Voir mon logement</button>')+'<button class="secondary" type="button" data-property-later>Reprendre depuis mes biens</button></div><p class="hint">Une étape à la fois. Aucun paiement n’est supposé reçu et aucun bilan n’est affiché sans les informations nécessaires.</p>');
  el.querySelector('[data-property-continue]')?.addEventListener('click',()=>{root.ioSoloBack();root.ioClientDoNext(pid)});
  el.querySelector('[data-property-view]')?.addEventListener('click',()=>{root.ioSoloBack();root.immoptimaOpenPropertyDetail(pid)});
  el.querySelector('[data-property-later]').onclick=()=>root.ioSoloBack();
 };
 root.ioPropertyAnnotate=function(form){const p=db.properties.find(p=>p.id===form?.dataset.propertyId);if(p?.onboardingFlow!=='property-first'||form.elements.onboardingRentalStatus)return;const field=document.createElement('div');field.className='field';field.innerHTML='<label>Situation du logement<select name="onboardingRentalStatus"><option value="later">À préciser</option><option value="rented">Déjà loué</option><option value="vacant">Vacant ou en préparation</option><option value="personal">Occupé par moi</option></select></label>';field.querySelector('select').value=p.onboardingRentalStatus||'later';form.querySelector('.grid3')?.append(field)};
 root.ioPropertyContext=function(pid){const p=db.properties.find(p=>p.id===pid);if(!p)return;const el=root.ioSoloSurface('La situation de votre logement','<p>Choisissez le suivi utile aujourd’hui. Vous pourrez modifier cette situation depuis la fiche.</p><form id="ioPropertyContextForm"><label>Situation<select name="onboardingRentalStatus"><option value="later">Je préciserai plus tard</option><option value="rented">Déjà loué</option><option value="vacant">Vacant ou en préparation</option><option value="personal">J’y habite</option></select></label><p role="alert"></p><button class="primary" type="submit">Enregistrer la situation</button></form>');const form=el.querySelector('form');form.elements.onboardingRentalStatus.value=p.onboardingRentalStatus||'later';const account=immoptimaAuthState.status+':'+immoptimaAuthState.uid;
  form.onsubmit=async e=>{e.preventDefault();try{if(!await ioAccessAuthorize(db))return;if(account!==immoptimaAuthState.status+':'+immoptimaAuthState.uid||!db.properties.includes(p))throw Error('Le compte ou le bien a changé.');const previous=structuredClone(db);p.onboardingRentalStatus=form.elements.onboardingRentalStatus.value;p.isMainResidence=p.onboardingRentalStatus==='personal';try{save()}catch(error){db=previous;throw error}root.ioPropertyWelcome(pid)}catch(error){form.querySelector('[role=alert]').textContent=error.message}};
 };
 root.ioPropertyFirstRefresh=function(){
  const dashboard=document.getElementById('dashboard');if(!dashboard)return;
  const pending=db.properties.length>0&&db.properties.every(p=>p.onboardingFlow==='property-first')&&!db.properties.some(p=>{const r=root.ImmOptimaReadiness.assess(p,db.loans);return p.onboardingRentalStatus==='rented'?r.ready.cash:r.ready.curves});
  dashboard.classList.toggle('io-property-first-pending',pending);let block=document.getElementById('ioPropertyStartProgress');
  if(pending){if(!block){block=document.createElement('section');block.id='ioPropertyStartProgress';block.className='card';block.innerHTML='<h2>Votre patrimoine prend forme</h2><p>Votre prochaine étape apparaît en bleu au-dessus. Commencez par votre logement et son suivi ; les chiffres du bilan viendront ensuite.</p><ol><li>Identifier le logement</li><li>Préparer le suivi adapté</li><li>Compléter les finances</li></ol><p class="hint">Les montants et rendements incomplets restent masqués pendant ce démarrage.</p>';document.getElementById('ioDashboardActions')?.after(block)}block.hidden=false}else if(block)block.hidden=true;
 };
 function init(){const style=document.createElement('style');style.textContent='#dashboard.io-property-first-pending>#dashboardGraph,#dashboard.io-property-first-pending>#dashboardCompact,#dashboard.io-property-first-pending>#dashboardDetailed,#dashboard.io-property-first-pending>.io-top{display:none!important}#ioPropertyStartProgress{padding:20px;background:#f2f8ff}#ioPropertyStartProgress h2{font-size:21px}#ioPropertyStartProgress p,#ioPropertyStartProgress li,.io-property-path{font-size:14px;line-height:1.6}.io-property-path li{margin:9px 0}';document.head.appendChild(style);root.ioPropertyFirstRefresh()}
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();
})(typeof globalThis!=='undefined'?globalThis:this,function(R,RM){
 'use strict';
 function next(p,loans=[],month=RM.today().slice(0,7)){
  if(p?.onboardingFlow!=='property-first')return null;
  for(const key of ['name','holder','type','address'])if(!R.filled(p,key))return {kind:'property',id:p.id,key,stage:0,goal:'setupIdentity',label:'Compléter : '+R.labels[key].toLowerCase(),reason:'Identifions le logement avant de préparer son suivi'};
  if(!['rented','vacant','personal'].includes(p.onboardingRentalStatus))return {kind:'context',id:p.id,key:'onboardingRentalStatus',label:'Préciser la situation du logement',reason:'Loué, vacant ou occupé par vous : le parcours s’adapte'};
  if(p.onboardingRentalStatus!=='rented')return null;
  for(const key of ['rentHC','recoverable'])if(!R.filled(p,key))return {kind:'property',id:p.id,key,stage:0,goal:'setupRent',label:'Préparer : '+R.labels[key].toLowerCase(),reason:'Préparons les montants du bail avant les paiements reçus'};
  const missing=RM.missingIdentity(p.rentalManagement?.dossier);
  if(missing.length)return {kind:'rental',id:p.id,key:missing[0].key,label:'Préparer le dossier locatif',reason:'Bailleur, locataire et adresse : les informations utiles à vos documents'};
  const records=(p.rentalManagement?.payments||[]).filter(x=>x.month===month);let reviewed=false;if(records.length===1){try{RM.payment(records[0]);reviewed=true}catch{}}
  if(!reviewed)return {kind:'payment',id:p.id,key:month,label:'Vérifier les encaissements du mois',reason:'Indiquez seulement les paiements réellement reçus, même nuls'};
  return null;
 }
 function message(p){return p.onboardingRentalStatus==='rented'?'Votre logement est ajouté. Préparons sa fiche et les informations de location avant de suivre les loyers.':p.onboardingRentalStatus==='vacant'?'Votre logement est ajouté. Complétez sa fiche ; les paiements et quittances attendront sa mise en location.':p.onboardingRentalStatus==='personal'?'Votre logement est ajouté. Le parcours se concentre sur votre bien, sans vous demander un loyer de locataire.':'Votre logement est ajouté. Identifions-le, puis choisissez le suivi qui vous convient.'}
 return Object.freeze({next,message});
});
