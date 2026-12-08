'use strict';
const assert=require('node:assert/strict'),P=require('../property-first.js'),G=require('../guided-followup.js');
const base={id:'p',name:'Studio fictif',holder:'Propriétaire fictif',onboardingFlow:'property-first',onboardingRentalStatus:'rented',guidanceEnteredFields:['name','holder']};
assert.equal(P.next(base).goal,'setupIdentity');
const identified={...base,type:'Appartement',address:'Adresse fictive',surface:20,rooms:1,guidanceEnteredFields:['name','holder','type','address','surface','rooms']};assert.equal(P.next(identified).goal,'setupRent');
const rented={...identified,rentHC:500,recoverable:0,guidanceEnteredFields:[...identified.guidanceEnteredFields,'rentHC','recoverable']};assert.equal(P.next(rented).kind,'property');
const dossier={ownerName:'Bailleur fictif',ownerAddress:'Adresse fictive',tenantName:'Locataire fictif',address:'Adresse fictive'};
const finances={purchase:80000,notary:6000,works:0,furniture:0,otherCost:0,ownerCharges:20,tax:400,pno:10,otherMonthly:0,acquisitionDate:'2020-01-01',retainedValue:100000,guidanceCreditMode:'none'};const complete={...rented,...finances,guidanceEnteredFields:[...rented.guidanceEnteredFields,...Object.keys(finances)]};assert.equal(P.next(complete).kind,'rental','rental dossier is last, after financial setup');
const prepared={...complete,rentalManagement:{dossier,payments:[]}};assert.equal(P.next(prepared,[],'2026-11').kind,'payment');
const reviewed={...prepared,rentalManagement:{dossier,payments:[{month:'2026-11',rent:500,charges:0,paid:0,confirmed:false,paymentDate:''}]}};assert.equal(P.next(reviewed,[],'2026-11'),null,'explicit zero is a review, never a fake receipt');
for(const status of ['vacant','personal']){const p={...identified,onboardingRentalStatus:status};assert.equal(P.next(p),null);assert(!['rentHC','recoverable','occupancy','dpe','ownerCharges','tax','pno','otherMonthly'].includes(G.next(p).key),'non-rental client is not pushed into tenant data')}
assert.equal(P.next({...identified,onboardingRentalStatus:'later'}).kind,'context');assert.equal(P.next({...base,onboardingFlow:undefined}),null,'existing portfolios keep their existing route');
const snapshot=JSON.stringify(prepared);P.next(prepared);assert.equal(JSON.stringify(prepared),snapshot);console.log('PASS property-first: identity before tenancy, tenancy before receipts and finances; vacant/personal/later, zero review, existing accounts and immutable data');

assert.equal(P.next({...prepared,rentalManagement:{dossier,payments:{invalid:true}}},[],'2026-11').kind,'payment');const J=require('../client-journey.js');assert.equal(J.monthState([rented]).rows.length,0,'do not expose a payment shortcut before tenancy is prepared');assert.equal(J.monthState([prepared]).rows.length,1);

const twoTenants={...prepared,rentalManagement:{dossier,occupations:[{id:'a',start:'2026-11-01',end:'2026-11-14'},{id:'b',start:'2026-11-15',end:''}],payments:[{month:'2026-11',occupationId:'a',rent:200,charges:0,paid:0,paymentDate:'',confirmed:false},{month:'2026-11',occupationId:'b',rent:300,charges:0,paid:0,paymentDate:'',confirmed:false}]}};
assert.equal(P.next(twoTenants,[],'2026-11'),null,'two explicitly reviewed tenancies do not trap the setup');
assert.equal(P.next({...twoTenants,rentalManagement:{...twoTenants.rentalManagement,payments:twoTenants.rentalManagement.payments.slice(0,1)}},[],'2026-11').kind,'payment');
