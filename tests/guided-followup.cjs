'use strict';
const assert=require('node:assert/strict'),R=require('../property-readiness.js'),A=require('../guided-followup.js');
const complete={id:'p',name:'Studio fictif',holder:'Fictif',type:'Studio',address:'Adresse fictive',surface:20,rooms:1,dpe:'D',acquisitionDate:'2026-01-01',purchase:50000,retainedValue:50000,notary:0,works:0,furniture:0,otherCost:0,rentHC:415,recoverable:0,ownerCharges:0,tax:0,pno:0,otherMonthly:0,occupancy:100,guidanceCreditMode:'none'};
const minimal={id:'p',name:'Studio fictif',holder:'Fictif',rentHC:415,introBalance:true,introQuickStart:true,guidanceEnteredFields:['name','holder','rentHC'],rentalManagement:{payments:[{month:'2026-11',paid:415,confirmed:true}]}};
assert.equal(A.next(minimal).key,'type');assert.equal(A.plan([minimal]).properties.length,1,'paid rent does not complete the property');
assert.equal(A.next(complete),null);assert.deepEqual(A.plan([complete]),{properties:[],loans:[],assets:[],next:null});
for(const key of R.required){if(['rooms','dpe'].includes(key))continue;const p={...complete,[key]:''};assert(A.next(p),'blank '+key+' must remain missing')}
assert.equal(A.next({...complete,notary:0}),null);assert.equal(A.next({...complete,purchase:0}).key,'purchase');
assert.equal(A.next({...complete,guidanceEnteredFields:['name','holder']}).key,'type','legacy defaults not explicitly entered remain unknown');
assert.equal(A.next({...complete,type:'Parking',rooms:'',dpe:''}),null);
const credit={id:'l',propertyId:'p',initial:50000,years:20,rate:3,remaining:40000,startDate:'2025-01-01',insuranceRate:0};
assert.equal(A.next({...complete,guidanceCreditMode:'has'},[credit]),null);
const pending={...credit,remaining:''};assert.equal(A.next(complete,[pending]).key,'remaining');assert.equal(A.next(complete,[pending]).loanId,'l');
assert.equal(A.plan([complete],[pending]).loans.length,1,'linked loan counted once');
assert.equal(A.plan([complete],[{...credit,propertyId:''}]).loans[0].key,'propertyId','orphan not silently linked');
assert.equal(A.next({...complete,guidanceCreditMode:'has'}).key,'credit');assert.equal(A.next({...complete,guidanceCreditMode:''}).stage,3);
assert.equal(A.next(complete,[{...credit,insuranceRate:'',payment:0}]).key,'insuranceRate');
const two=A.plan([complete,{...minimal,id:'p2'}]);assert.equal(two.next.id,'p2');assert.equal(two.properties.length,1);
const before=JSON.stringify([minimal,complete,credit]);A.plan([minimal,complete],[credit]);assert.equal(JSON.stringify([minimal,complete,credit]),before,'readiness does not mutate saved data');
console.log('Guided follow-up: missing property/credit paths, explicit zero, paid rent, distinct records and completion passed');

assert.equal(A.plan([],[],[{id:'a',name:'Livret',value:0}]).next,null);assert.equal(A.plan([],[],[{id:'a',name:'Livret',value:''}]).next.key,'value');assert.equal(A.plan([],[],[{id:'a',name:'',value:0}]).next.key,'name');

for(const status of ['vacant','personal']){
 const p={...complete,onboardingFlow:'property-first',onboardingRentalStatus:status,isMainResidence:status==='personal',rentHC:'',recoverable:'',occupancy:''};
 for(const field of ['ownerCharges','tax','pno','otherMonthly'])assert.equal(A.next({...p,[field]:''}).key,field,'non-rental expenses remain part of the completion trail');
 assert.equal(A.next(p),null,'no rent or occupancy is required for a non-rental property');
}
