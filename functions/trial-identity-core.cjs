'use strict';
const {createHmac}=require('node:crypto');
const DAYS=90,DAY=86400000;
function identityKey(identity,secret){
 if(identity?.email_verified!==true||identity?.firebase?.sign_in_provider!=='google.com'||typeof identity.email!=='string')throw Error('VERIFIED_EMAIL_REQUIRED');
 const email=identity.email.trim().toLowerCase();
 if(email.length>254||!/^[^\s@<>/]+@[^\s@<>/]+\.[^\s@<>/]+$/.test(email)||typeof identity.uid!=='string'||!identity.uid||identity.uid.length>128||/[\x00-\x20\x7f/]/.test(identity.uid))throw Error('VERIFIED_EMAIL_REQUIRED');
 if(typeof secret!=='string'||Buffer.byteLength(secret)<32)throw Error('NOT_CONFIGURED');
 return 'v1-'+createHmac('sha256',secret).update(email,'utf8').digest('hex');
}
function millis(v){const n=v?.toMillis?.();if(!Number.isSafeInteger(n)||n<=0)throw Error('INVALID_TRIAL');return n}
// All writes occur atomically, through Admin SDK, using only the verified token identity.
// A missing/invalid policy or key fails closed. No client-supplied email or date is used.
async function trial({db,identity,secret,start=false,now,stamp}){
 const key=identityKey(identity,secret),uid=identity.uid;
 return db.runTransaction(async tx=>{
  const refs={cfg:db.doc('trialService/config'),lock:db.doc('accountDeletions/'+uid),trial:db.doc('rentalTrials/'+uid),identity:db.doc('trialIdentities/'+key)};
  const [settings,lock,account,marker]=await Promise.all([tx.get(refs.cfg),tx.get(refs.lock),tx.get(refs.trial),tx.get(refs.identity)]);
  const cfg=settings.data()||{};
  if(!settings.exists||cfg.enabled!==true||!Number.isInteger(cfg.retentionDays)||cfg.retentionDays<90||cfg.retentionDays>3650||typeof cfg.privacyVersion!=='string'||!cfg.privacyVersion.trim())throw Error('NOT_CONFIGURED');
  if(lock.exists)throw Error('ACCOUNT_DELETING');
  const times=[];
  if(account.exists)times.push(millis(account.data().startedAt));
  if(marker.exists)times.push(millis(marker.data().startedAt));
  if(times.some(t=>t>now))throw Error('INVALID_TRIAL');
  if(!times.length&&!start)return {allowed:false,code:'NOT_STARTED',startedAt:0};
  const startedAt=times.length?Math.min(...times):now;
  const expectedRetention=startedAt+(DAYS+cfg.retentionDays)*DAY;
  // Repeated reads, reinstalls and new UIDs cannot advance the trial or retention date.
  if(!marker.exists||millis(marker.data().startedAt)!==startedAt)tx.set(refs.identity,{startedAt:stamp(startedAt),retainUntil:stamp(expectedRetention),privacyVersion:cfg.privacyVersion});
  if(!account.exists||millis(account.data().startedAt)!==startedAt||account.data().identityBound!==true)tx.set(refs.trial,{startedAt:stamp(startedAt),identityBound:true});
  return {allowed:now-startedAt<DAYS*DAY,code:now-startedAt<DAYS*DAY?'ACTIVE':'EXPIRED',startedAt};
 });
}
module.exports={identityKey,trial,millis,DAYS,DAY};
