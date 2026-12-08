/* Completion cues are derived from saved data, never from a dismissed tutorial. */
(function(root,factory){
 const api=factory(typeof module==='object'&&module.exports?require('./property-readiness.js'):root.ImmOptimaReadiness,typeof module==='object'&&module.exports?require('./property-first.js'):root.ImmOptimaPropertyFirst);
 if(typeof module==='object'&&module.exports){module.exports=api;return}
 root.ImmOptimaFollowup=api;
 const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 const cueClass='io-followup-cue';let queued=false;
 function state(){return api.plan(db.properties,db.loans,db.assets)}
 root.ioFollowupNext=pid=>api.next(db.properties.find(p=>p.id===pid),db.loans);
 root.ioClientNext=p=>api.next(p,db.loans);
 root.ioClientDoNext=pid=>go(root.ioFollowupNext(pid));
 async function go(a){
  if(!a)return;
  if(a.kind==='rental'&&document.getElementById('ioRentalManagement')?.hidden===false&&document.getElementById('rmProperty')?.value===a.id){root.ioRentalManagementFocusField?.(a.key,'dossier');return}
  if(root.ioRentalManagementClose?.()===false)return;
  root.ioClientManageClose?.();
  if(a.kind==='context'){root.ioPropertyContext(a.id);
  }else if(a.kind==='rental'){await root.ioRentalManagementOpen(a.id,'dossier');root.ioRentalManagementFocusField?.(a.key,'dossier');
  }else if(a.kind==='payment'){await root.ioRentalManagementOpen(a.id,'payments');root.ioRentalManagementFocusMonth?.(a.key);
  }else if(a.goal){await root.ioFirstUseStart(a.id,a.stage||0,a.goal);root.ioSimpHighlight?.(document.querySelector('#propertyFormWrap form'),a.key);
  }else if(a.kind==='asset'){
   root.showPage('finances');root.openAssetForm(a.id);root.ioSimpHighlight?.(document.querySelector('#assetFormWrap form'),a.key);
  }else if(a.kind==='loan'){
   root.ioFirstUseLoan(a.id||'',a.loanId||null,a.stage||0);
   const form=document.querySelector('#loanFormWrap form');
   if(form)root.ioSimpHighlight?.(form,a.key==='credit'?'initial':a.key);
  }else await root.ioSimpMissing(a.id,a.key);
  schedule();
 }
 function cue(el,on,label){
  if(!el)return;el.classList.toggle(cueClass,!!on);
  if(on){el.dataset.followupHint=label;el.setAttribute('aria-description',label)}
  else{delete el.dataset.followupHint;el.removeAttribute('aria-description')}
 }
 function button(a,small='',dashboard=false){
  return '<button type="button" class="io-client-next '+cueClass+'" '+(dashboard?'data-client-next="'+esc(a.id)+'" ':'')+'data-followup-go="'+esc(JSON.stringify(a))+'">'+(root.ioIcon?.('clipboard')||'')+'<span><em>Prochaine étape</em><b>'+esc(a.label)+'</b><small>'+esc(small||a.reason)+'</small></span><span aria-hidden="true">›</span></button>';
 }
 function put(parent,id,a,small){
  if(!parent)return;let node=document.getElementById(id);
  if(!a){node?.remove();return}
  if(!node){node=document.createElement('div');node.id=id;node.className='io-followup-step';parent.prepend(node)}
  const html=button(a,small);if(node.dataset.followupSignature!==html){node.innerHTML=html;node.dataset.followupSignature=html}
 }
 function refresh(){
  queued=false;const s=state();
  for(const [page,items]of [['immobilier',s.properties],['banque',s.loans],['more',s.assets]]){
   const nav=document.querySelector('#nav [data-page="'+page+'"]');
   cue(nav,items.length,items.length+' dossier(s) à compléter. Ouvrez '+(page==='immobilier'?'Biens':page==='banque'?'Banque':'Plus')+'.');
   if(nav){nav.setAttribute('aria-label',page==='immobilier'?'Biens':page==='banque'?'Banque':'Plus');if(items.length)nav.dataset.followupCount=String(items.length);else delete nav.dataset.followupCount}
  }
  const box=document.getElementById('ioClientWelcome'),first=s.next;
  if(box&&first){box.hidden=false;const html=button(first,(db.properties.find(p=>p.id===first.id)?.name||(first.kind==='asset'?'Compte ou placement':'Crédit'))+' · '+first.reason,true);if(box.dataset.followupSignature!==html||!box.querySelector('[data-followup-go]')){box.innerHTML=html;box.dataset.followupSignature=html}}
  for(const card of document.querySelectorAll('#properties [data-property-id]')){
   const a=root.ioFollowupNext(card.dataset.propertyId),old=card.querySelector('.io-property-guided-next');
   cue(old,!!a,a?.reason||'');
   if(old&&a){if(old.textContent!==a.label+' →')old.textContent=a.label+' →'}
  }
  cue(document.querySelector('#ioMore button[onclick*=finances]'),s.assets.length,'Compléter un compte ou placement');
  put(document.getElementById('finances'),'ioFollowupSavings',s.assets[0]);
  // The bank tab is an intermediate destination: keep the trail visible there too.
  cue(document.getElementById('bankFinanceTab'),s.loans.length,'Compléter les informations des crédits');
  put(document.getElementById('bankFinancing'),'ioFollowupBank',s.loans[0]);
  for(const card of document.querySelectorAll('#loans [data-loan-id]')){
   const a=s.loans.find(a=>a.loanId===card.dataset.loanId);
   cue(card.querySelector('.loan-open'),!!a,a?.reason||'');
  }
  const detail=document.getElementById('ioPropertyDetailOverlay');
  if(detail&&!detail.hidden&&typeof ioPropertyDetailId!=='undefined')put(detail.querySelector('.io-analysis-panel'),'ioFollowupDetail',root.ioFollowupNext(ioPropertyDetailId));
  const hub=document.getElementById('ioRentalHub');
  if(hub&&!hub.hidden)put(hub.querySelector('.io-client-tools'),'ioFollowupRentalHub',root.ioFollowupNext(hub.dataset.soloPid));
  const management=document.getElementById('ioRentalManagement');if(management&&!management.hidden)put(management.querySelector('.rm-panel'),'ioFollowupManagement',root.ioFollowupNext(document.getElementById('rmProperty')?.value));
  root.ioPropertyFirstRefresh?.();
  // Keep the active stage actionable without moving focus while somebody types.
  for(const form of document.querySelectorAll('#propertyFormWrap form,#loanFormWrap form,#assetFormWrap form')){
   form.querySelectorAll('.io-followup-field').forEach(e=>e.classList.remove('io-followup-field'));
   const fields=[...form.querySelectorAll('[data-profile-required="true"],[required]')].filter(e=>e.matches('input,select,textarea')&&e.getClientRects().length&&!e.disabled);
   const missing=fields.find(e=>e.classList.contains('io-missing-target'))||fields.find(e=>!String(e.value).trim()||!e.checkValidity());
   if(missing)missing.closest('.field')?.classList.add('io-followup-field');
  }
 }
 function schedule(){if(!queued){queued=true;requestAnimationFrame(refresh)}}
 function init(){
  const style=document.createElement('style');style.textContent=`
  @keyframes ioFollowupGlow{0%,100%{outline-color:rgba(0,114,234,.22);box-shadow:inset 0 0 0 2px rgba(0,114,234,.12),0 0 0 1px rgba(0,114,234,.1)}50%{outline-color:rgba(0,114,234,.95);box-shadow:inset 0 0 0 3px rgba(0,114,234,.4),0 0 12px 2px rgba(0,114,234,.32)}}
  .io-followup-cue,.io-followup-field{outline:2px solid #1682ef;outline-offset:-2px;border-radius:12px;animation:ioFollowupGlow 2s ease-in-out infinite!important}
  #nav .io-followup-cue{position:relative;background:#eaf5ff;color:#075db1;font-weight:700}
  #nav [data-followup-count]::after{content:attr(data-followup-count);position:absolute;top:1px;right:6px;min-width:16px;height:16px;padding:0 3px;border-radius:12px;background:#096ad2;color:white;font-size:11px;line-height:16px}
  #dashboard #ioDashboardActions [data-followup-go] em,#dashboard #ioDashboardActions button[data-followup-go]>.io-icon{color:inherit}
  .io-followup-step{margin:8px 0}.io-followup-step .io-client-next{width:100%;text-align:left}
  .io-followup-step .io-client-next small{white-space:normal}
  @media(prefers-reduced-motion:reduce){.io-followup-cue,.io-followup-field{animation:none!important;outline:3px solid #0872d9;box-shadow:inset 0 0 0 2px #99cdfb}}
  @media print{.io-followup-step{display:none!important}.io-followup-cue,.io-followup-field{animation:none!important;outline:none;box-shadow:none}}
  `;document.head.appendChild(style);
  document.addEventListener('click',e=>{const b=e.target.closest('[data-followup-go]');if(b){e.preventDefault();go(JSON.parse(b.dataset.followupGo))}});
  document.addEventListener('input',schedule);document.addEventListener('change',schedule);
  for(const name of ['renderAll','showPage','ioClientDashboard','ioClientProperties','ioSoloRefresh']){
   const fn=root[name];if(typeof fn==='function')root[name]=function(...args){const result=fn.apply(this,args);schedule();return result};
  }
  new MutationObserver(schedule).observe(document.body,{childList:true,subtree:true});
  schedule();
 }
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();
})(typeof globalThis!=='undefined'?globalThis:this,function(R,PropertyFirst){
 'use strict';
 const stages=[['name','holder','type','address','surface','rooms'],['acquisitionDate','purchase','notary','works','furniture','otherCost','retainedValue'],['rentHC','recoverable','ownerCharges','tax','pno','otherMonthly','occupancy','dpe']];
 function loanNext(l,p){if(l.closed===true)return null;
  let key=!p?'propertyId':['initial','years',...(l.paymentMode==='monthly'&&Number(l.payment)>0?[]:['rate']),'remaining','startDate'].find(k=>!R.filled(l,k));
  if(!key&&!(R.filled(l,'payment')&&Number(l.payment)>0)&&!R.filled(l,'insuranceAmount')&&!R.filled(l,'insuranceRate'))key='insuranceRate';
  if(!key)return null;
  return {kind:'loan',id:p?.id||'',loanId:l.id,key,stage:['remaining','startDate'].includes(key)?1:0,label:'Compléter : '+(R.labels[key]||key).toLowerCase(),reason:'Crédit : '+(R.labels[key]||key)+' à compléter'};
 }
 function next(p,loans=[]){
  if(!p||p.archived)return null;const setup=PropertyFirst?.next(p,loans);if(setup)return setup;const profile={...p,rooms:p.optimization?.rooms??p.rooms};
  for(let stage=0;stage<stages.length;stage++)for(const key of stages[stage]){
   if(['rooms','dpe'].includes(key)&&!R.housing(profile))continue;if(p.onboardingFlow==='property-first'&&['personal','vacant'].includes(p.onboardingRentalStatus)&&['rentHC','recoverable','occupancy'].includes(key))continue;
   if(!R.filled(profile,key))return {kind:'property',id:p.id,key,stage,label:'Compléter : '+R.labels[key].toLowerCase(),reason:'Information à renseigner : '+R.labels[key].toLowerCase()};
  }
  const linked=loans.filter(l=>l.propertyId===p.id);
  if(!linked.length){
   if(!['has','none'].includes(p.guidanceCreditMode))return {kind:'property',id:p.id,key:'guidanceCreditMode',stage:3,label:'Préciser la situation du crédit',reason:'Indiquez si ce bien a un crédit'};
   if(p.guidanceCreditMode==='has')return {kind:'loan',id:p.id,key:'credit',stage:0,label:'Renseigner le crédit du bien',reason:'Votre crédit reste à compléter dans Banque'};
  }
  return linked.map(l=>loanNext(l,p)).find(Boolean)||null;
 }
 function plan(properties=[],loans=[],assets=[]){
  const pending=properties.map(p=>next(p,loans)).filter(Boolean);
  const bank=loans.map(l=>loanNext(l,properties.find(p=>p.id===l.propertyId))).filter(Boolean);
  for(const a of pending.filter(a=>a.kind==='loan'))if(!bank.some(b=>a.loanId&&b.loanId===a.loanId))bank.push(a);
  const savings=assets.map(a=>{const key=!String(a.name||'').trim()?'name':a.value===null||a.value===undefined||String(a.value).trim()===''||!Number.isFinite(Number(a.value))||Number(a.value)<0?'value':null;return key?{kind:'asset',id:a.id,key,label:'Compléter : '+(key==='name'?'nom du placement':'valeur du placement'),reason:'Une information manque dans Épargne'}:null}).filter(Boolean);
  return {properties:pending.filter(a=>a.kind!=='loan'),loans:bank,assets:savings,next:pending[0]||bank[0]||savings[0]||null};
 }
 return Object.freeze({next,plan});
});
