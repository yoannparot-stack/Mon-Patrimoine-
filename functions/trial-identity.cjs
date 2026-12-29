'use strict';
const {onRequest}=require('firebase-functions/v2/https');
const {defineSecret}=require('firebase-functions/params');
const {getAuth}=require('firebase-admin/auth');
const {getFirestore,Timestamp}=require('firebase-admin/firestore');
const C=require('./trial-identity-core.cjs');
const key=defineSecret('TRIAL_IDENTITY_KEY');
exports.rentalTrial=onRequest({region:'europe-west1',secrets:[key],timeoutSeconds:30,maxInstances:2,cors:false},async(req,res)=>{
 res.set('Cache-Control','no-store');res.set('X-Content-Type-Options','nosniff');
 if(req.method!=='POST')return res.status(405).json({code:'METHOD_NOT_ALLOWED'});
 if(!req.is('application/json')||!req.body||typeof req.body.start!=='boolean'||Object.keys(req.body).some(k=>k!=='start'))return res.status(400).json({code:'INVALID_REQUEST'});
 let identity;
 try{const m=String(req.headers.authorization||'').match(/^Bearer (\S+)$/);if(!m)throw Error();identity=await getAuth().verifyIdToken(m[1],true)}catch{return res.status(401).json({code:'AUTH_REQUIRED'})}
 try{return res.json(await C.trial({db:getFirestore(),identity,secret:key.value(),start:req.body.start,now:Date.now(),stamp:Timestamp.fromMillis}))}
 catch(e){const code=['VERIFIED_EMAIL_REQUIRED','ACCOUNT_DELETING','NOT_CONFIGURED'].includes(e.message)?e.message:'UNAVAILABLE';return res.status(code==='VERIFIED_EMAIL_REQUIRED'?403:503).json({code,allowed:false,startedAt:0})}
});
