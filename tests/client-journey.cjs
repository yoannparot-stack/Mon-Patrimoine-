const assert=require('node:assert/strict'),A=require('../client-journey.js');
const now=new Date(),month=A.monthKey(now),date=[now.getFullYear(),String(now.getMonth()+1).padStart(2,'0'),String(now.getDate()).padStart(2,'0')].join('-');
const base={id:'p',name:'Studio fictif',type:'Studio',rentHC:500,occupancy:100};
const full={month,rent:500,charges:35,paid:535,paymentDate:date,confirmed:true};
const p=extra=>({...base,...extra});
let state=A.monthState([p()],now);assert.equal(state.pending,1);assert.equal(state.rows[0].state,'unknown');assert(!state.headline.includes('impayé'));
state=A.monthState([p({rentalManagement:{payments:[full]}})],now);assert(state.complete);assert.equal(state.rows[0].documentReady,false,'a confirmed payment does not invent tenant identity');
const partial={...full,paid:100};state=A.monthState([p({rentalManagement:{payments:[partial]}})],now);assert.equal(state.rows[0].state,'partial');assert(!state.complete);assert.equal(state.pending,1);
state=A.monthState([p({rentalManagement:{payments:[{...full,paid:0,confirmed:false,paymentDate:''}]}})],now);assert.equal(state.rows[0].state,'zero');assert(!state.complete);
state=A.monthState([p({rentalManagement:{payments:[full,full]}})],now);assert.equal(state.rows[0].state,'invalid','duplicate imports never imply that the month is done');
state=A.monthState([p({rentalManagement:{payments:{bad:true}}})],now);assert.equal(state.rows[0].state,'invalid');
state=A.monthState([p({occupancy:0}),p({isMainResidence:true})],now);assert.equal(state.rows.length,0);assert(!state.complete,'no eligible dwelling is not an all-clear statement');
const previous=new Date(now.getFullYear(),now.getMonth()-1,15);state=A.monthState([p({rentalManagement:{payments:[{...full,month:A.monthKey(previous)}]}})],now);assert.equal(state.rows[0].state,'unknown');
const original=JSON.stringify(base);A.monthState([base],now);assert.equal(JSON.stringify(base),original);assert(A.propertyFeedback({...base,surface:20},['surface']).includes('Surface enregistrée'));assert(!A.propertyFeedback(base,['surface']).includes('Surface enregistrée'));
assert.deepEqual(A.GOALS.map(x=>x.id),['rental','bank','complete']);
console.log('PASS client journey: missing versus partial/zero/confirmed, duplicates, scope, calendar rollover, preserved data, truthful feedback and goals');

state=A.monthState([p({occupancy:0,guidanceEnteredFields:['name','type','rentHC']})],now);assert.equal(state.rows.length,1,'an unentered occupancy converted to zero is not a declaration of vacancy');

state=A.monthState([p({type:'Parking',rentHC:50})],now);assert.equal(state.rows.length,1,'rented parking is included in the monthly follow-up');

// A tenant change can produce two valid, independent rent periods in one month.
const splitMonth='2026-11',splitNow=new Date(2026,10,20),splitData={occupations:[{id:'old',start:'2026-01-01',end:'2026-11-14'},{id:'new',start:'2026-11-15',end:''}],payments:[{...full,month:splitMonth,id:'nov-old',occupationId:'old',periodStart:'2026-11-01',periodEnd:'2026-11-14',paymentDate:'2026-11-05'},{...full,month:splitMonth,id:'nov-new',occupationId:'new',periodStart:'2026-11-15',periodEnd:'2026-11-30',paymentDate:'2026-11-16'}]};
const snapshot=JSON.stringify(splitData);
state=A.monthState([p({rentalManagement:splitData})],splitNow);assert(state.complete,'distinct fully paid tenancies are not duplicate imports');assert.equal(state.rows[0].documentReady,false,'two receipts cannot be merged');
state=A.monthState([p({rentalManagement:{...splitData,payments:splitData.payments.slice(0,1)}})],splitNow);assert.equal(state.rows[0].state,'unknown','a missing new tenancy is not marked paid');
state=A.monthState([p({rentalManagement:{...splitData,payments:[splitData.payments[0],{...splitData.payments[0],id:'different-id'}]}})],splitNow);assert.equal(state.rows[0].state,'invalid','different IDs cannot hide duplicate tenancy/month entries');
state=A.monthState([p({rentalManagement:{...splitData,payments:[splitData.payments[0],{...splitData.payments[1],paid:0,confirmed:false,paymentDate:''}]}})],splitNow);assert.equal(state.rows[0].state,'partial','a paid tenancy does not hide an unpaid one');
assert.equal(JSON.stringify(splitData),snapshot);
console.log('PASS tenant change: independent periods, incomplete review, duplicate scope, separate documents and preserved data');

const archivedInput=p({archived:true,rentalManagement:{payments:[full]}}),archivedSnapshot=JSON.stringify(archivedInput);state=A.monthState([archivedInput],now);assert.equal(state.rows.length,0);assert.equal(state.complete,false);assert.equal(JSON.stringify(archivedInput),archivedSnapshot);state=A.monthState([archivedInput,p({id:"active"})],now);assert.deepEqual(state.rows.map(r=>r.id),["active"]);assert.equal(A.monthState([{...archivedInput,archived:false}],now).rows.length,1);
