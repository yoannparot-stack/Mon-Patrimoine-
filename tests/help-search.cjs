const assert=require('node:assert/strict'),H=require('../help-search.js');
for(const [query,id]of [['crédit','credit'],['emprunt','credit'],['mensualité','credit'],['quittance','receipt'],['ÉPARGNE','savings'],['livret','savings'],['assurance vie','savings'],['PDF banque','bank'],['changer de téléphone','restore'],['sauvegarde Drive','backup'],['IRL','irl'],['résilier','premium'],['FAQ','guide'],['problème assistance','guide'],['démarrer','guide'],['récapitulatif annuel','annual']])assert(H.search(query).some(a=>a.id===id),query);
assert.equal(H.search('qzxw inconnu').length,0);assert.equal(H.search('').length,4);assert.equal(new Set(H.actions.map(a=>a.id)).size,H.actions.length);
console.log('PASS local help: accents, synonyms, multiword queries, unknown words, defaults and unique destinations');

assert.equal(H.guide.length,8);assert.equal(H.faq.length,22);const fs=require('node:fs');for(const [file,rows] of [['DEMARRAGE-RAPIDE.md',H.guide],['FAQ-CLIENT.md',H.faq]]){const text=fs.readFileSync('docs/assistance/'+file,'utf8');for(const [title,body] of rows){assert(text.includes(title));assert(text.includes(body),'standalone guide agrees with app: '+title)}}
