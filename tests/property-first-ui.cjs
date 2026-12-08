'use strict';

const fs=require('fs'),http=require('http'),path=require('path'),assert=require('assert/strict');

const {chromium}=require(process.env.CODEX_PRIMARY_RUNTIME_NODE_MODULES?process.env.CODEX_PRIMARY_RUNTIME_NODE_MODULES+'/playwright':'playwright');

(async()=>{let server,browser,page;
const root=path.resolve(process.argv[2]||'.'),out=process.argv[2]?'qa-out/beta/property-first':'qa-out/property-first';
fs.mkdirSync(out,{recursive:true});
try{
 server=http.createServer((q,r)=>{const n=q.url.split('?')[0].slice(1)||'index.html';
if(!/^[\w.-]+$/.test(n)||!fs.existsSync(root+'/'+n)){r.writeHead(404);
return r.end()}r.setHeader('Content-Type',n.endsWith('.js')?'application/javascript':'text/html');
r.end(fs.readFileSync(root+'/'+n))});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port;

 browser=await chromium.launch({headless:true,executablePath:process.env.IMMOPTIMA_CHROMIUM||undefined});
page=await browser.newPage({viewport:{width:393,height:851},reducedMotion:'reduce'});
page.setDefaultTimeout(12000);
const errors=[];
page.on('pageerror',e=>errors.push(e.message));
page.on('dialog',d=>d.accept());
await page.route('**/*',r=>r.request().url().startsWith(base)?r.continue():r.abort());

 await page.goto(base);
await page.locator('[data-entry-free]').click();
await page.locator('[data-beginner-start]').click();
assert((await page.locator('#ioSolo h2').textContent()).includes('Ajouter mon premier logement'));
const form=page.locator('#ioSoloForm');
await form.locator('[name=name]').fill('Logement fictif');
await form.locator('[name=holder]').fill('Propriétaire fictif');
await page.locator('[data-solo-next]').click();
assert.equal(await form.locator('[name=rentHC]').isVisible(),false,'no rent requested before the situation is chosen');
await form.locator('[name=onboardingRentalStatus]').selectOption('rented');
assert.equal(await form.locator('[name=rentHC]').count(),0);assert.equal(await form.locator('[name=type]').inputValue(),'');await form.locator('[name=type]').selectOption('Appartement');await form.locator('[name=address]').fill('Adresse fictive du logement');await form.locator('[name=surface]').fill('24');await form.locator('[name=rooms]').fill('1');
await form.locator('details summary').click();await form.locator('[name=dpe]').fill('Z');await page.locator('[data-solo-next]').click();assert((await page.locator('[data-solo-error]').textContent()).includes('DPE de A à G'));assert.equal(await page.evaluate(()=>db.properties.length),0,'invalid optional DPE does not create a property');await form.locator('[name=dpe]').fill('d');
await page.locator('[data-solo-next]').click();
await page.waitForSelector('[data-property-continue]');
assert.equal(await page.locator('.solo-result').count(),0);
assert.equal(await page.locator('[data-solo-payment]').count(),0,'payment is not the immediate next task');
await page.screenshot({path:out+'/01-logement-ajoute.png',fullPage:true});
await page.locator('[data-property-later]').click();
await page.locator('#nav [data-page=dashboard]').click();
await page.waitForFunction(()=>document.getElementById('dashboard').classList.contains('io-property-first-pending'));
assert(await page.locator('#dashboardGraph').isHidden());
assert(await page.locator('#ioPropertyStartProgress').isVisible());assert(await page.locator('#ioJourneyMonthEntry').isHidden(),'monthly payments are suggested only after the rental file is prepared');
await page.screenshot({path:out+'/02-tableau-de-bord-guide.png',fullPage:true});
// Finances and rent are completed before the rental dossier is suggested.
assert.equal(await page.evaluate(()=>ioClientNext(db.properties[0]).goal),'setupRent');
await page.evaluate(()=>{const p=db.properties[0];Object.assign(p,{rentHC:500,recoverable:0,purchase:80000,notary:6000,works:0,furniture:0,otherCost:0,ownerCharges:20,tax:400,pno:10,otherMonthly:0,retainedValue:100000,acquisitionDate:'2020-01-01',guidanceCreditMode:'none',occupancy:100});p.guidanceEnteredFields=Object.keys(p);save();renderAll()});
assert.equal(await page.evaluate(()=>ioClientNext(db.properties[0]).kind),'rental');
await page.evaluate(()=>ioClientDoNext(db.properties[0].id));
const dossier=page.locator('#rmDossierForm');for(const[k,v]of Object.entries({ownerName:'Bailleur fictif',ownerAddress:'Adresse fictive du bailleur',tenantName:'Locataire fictif',address:'Adresse fictive du logement'}))await dossier.locator('[name='+k+']').fill(v);
await dossier.locator('button.primary').click();await page.waitForFunction(()=>db.properties[0].rentalManagement?.dossier?.tenantName==='Locataire fictif');
await page.evaluate(()=>ioRentalManagementClose());await page.evaluate(()=>ioClientDoNext(db.properties[0].id));
const payment=page.locator('#rmPaymentForm'),date=await page.evaluate(()=>ImmOptimaRentalManagement.today());
await payment.locator('[name=paid]').fill('500');
await payment.locator('[name=paymentDate]').fill(date);
await payment.locator('[name=confirmed]').check();
await payment.locator('button[type=submit]').click();
await page.waitForFunction(()=>db.properties[0].rentalManagement?.payments?.length===1);
const ledger=await page.evaluate(()=>JSON.stringify(db));
await page.locator('[data-rm-document]').click();
await page.waitForSelector('#rmPreview:not([hidden])');
const full=await page.evaluate(()=>ImmOptimaRentalManagement.period(db.properties[0].rentalManagement.payments[0].month));
assert((await page.locator('#rmPreview .io-doc').textContent()).includes('Période du '+full.periodStart.split('-').reverse().join('/')+' au '+full.periodEnd.split('-').reverse().join('/')));

 await page.locator('[data-rm-add-notice]').click();
const notice=page.locator('#rmNoticeForm');
const next=await notice.locator('[name=month]').inputValue();
await notice.locator('[name=dueDate]').fill(next+'-05');
await notice.locator('[name=periodEnd]').fill(next+'-14');
await notice.locator('[name=confirmed]').check();
await notice.locator('button[type=submit]').click();
assert((await page.locator('#rmPreview .doc-notice').textContent()).includes('14/'+next.split('-').reverse().join('/')));

 await page.locator('[data-rm-sign]').click();
const canvas=page.locator('#ioSignaturePad canvas'),box=await canvas.boundingBox();
await page.mouse.move(box.x+20,box.y+30);
await page.mouse.down();
await page.mouse.move(box.x+box.width*.7,box.y+box.height*.6,{steps:10});
await page.mouse.up();
await page.locator('#ioSignaturePad [name=consent]').check();
await page.locator('[data-pad-confirm]').click();
assert.equal(await page.locator('#rmPreview .doc-signature img').count(),1);
await page.locator('[data-rm-period]').click();
const period=page.locator('#rmPeriodForm');
const customEnd=full.periodStart.slice(0,7)+'-15';await period.locator('[name=periodEnd]').fill(customEnd);
await period.locator('[name=confirmed]').check();
await period.locator('button[type=submit]').click();
assert.equal(await page.locator('#rmPreview .doc-signature img').count(),0,'changed dates invalidate the previous signature');
assert.equal(await page.locator('#rmPreview .doc-notice').count(),0,'changed coverage requires a new confirmation before any future notice');
assert.equal(await page.evaluate(()=>JSON.stringify(db)),ledger,'export edits do not rewrite the payment ledger');
await page.evaluate(()=>ioRentalManagementPreparePrint());
assert((await page.locator('#rmPrint').textContent()).includes(customEnd.split('-').reverse().join('/')));
await page.pdf({path:out+'/quittance-periode-personnalisee.pdf',format:'A4',printBackground:true});
await page.evaluate(()=>{document.body.classList.remove('rm-printing');
ioRentalManagementClose();
showPage('dashboard')});

 // The alternative first-run situations do not route the client into a tenant payment form.
 for(const status of ['vacant','personal']){await page.evaluate(status=>{const p=db.properties[0];
p.onboardingRentalStatus=status;
p.isMainResidence=status==='personal';
p.rentHC='';
p.guidanceEnteredFields=p.guidanceEnteredFields.filter(k=>k!=='rentHC');
save();
showPage('dashboard')},status);
assert.equal(await page.evaluate(()=>ImmOptimaJourney.monthState(db.properties).rows.length),0);
assert(!['rental','payment'].includes(await page.evaluate(()=>ioClientNext(db.properties[0])?.kind)));
await page.evaluate(()=>ioPropertyWelcome(db.properties[0].id));const pathText=await page.locator('.io-property-path').textContent();assert(pathText.includes('dépenses'));if(status==='personal')assert(!/locataire|loyers|paiements reçus/.test(pathText));await page.locator('[data-property-later]').click();
}
 for(const width of [320,393,430]){await page.setViewportSize({width,height:851});
assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1))}assert.deepEqual(errors,[]);
fs.writeFileSync(out+'/checks.json',JSON.stringify({firstPropertyBeforeBalance:true,identityBeforeRent:true,rentalFileBeforePayments:true,completeAndCustomDates:true,signatureAndNoticeInvalidation:true,ledgerUnchanged:true,vacantAndPersonal:true,errors},null,2));
console.log('PASS first property to rental file to actual payment; no premature balance; complete/custom periods, future notice, signature invalidation and non-rental paths');

 }catch(e){if(page){await page.screenshot({path:out+'/failure.png',fullPage:true}).catch(()=>{});
fs.writeFileSync(out+'/failure.html',await page.content().catch(()=>''))}throw e}finally{await browser?.close();
await new Promise(r=>server?server.close(r):r())}})().catch(e=>{console.error(e);
process.exitCode=1});

