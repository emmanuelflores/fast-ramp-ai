// Optional: node tests/test_store_lab.js. Test JS handlers with a minimal DOM stand-in.
const fs = require('node:fs'), vm = require('node:vm'), assert = require('node:assert/strict');
const path = require('node:path');
const html = fs.readFileSync(path.join(__dirname,'../cases/learning-webmcp/store-lab.html'),'utf8');
class Element {
  constructor(){ this.children=[];this.events={};this.textContent=''; }
  append(...items){ this.children.push(...items); }
  replaceChildren(){ this.children=[]; }
  addEventListener(kind, fn){ this.events[kind]=fn; }
}
const elems={};
for(const m of html.matchAll(/\bid="([^"]+)"/g)) elems[m[1]]=new Element();
for(const [k,v] of Object.entries({price:70,size:15,days:3,toolPrice:70,toolSize:15,toolDays:3,detailId:'R103'})) elems[k].value=String(v);
elems.water.checked=elems.toolWater.checked=true;
vm.runInNewContext(html.match(/<script>([\s\S]*?)<\/script>/)[1],{document:{
  getElementById:k=>elems[k],createElement:()=>new Element()
}});
const click=k=>elems[k].events.submit({preventDefault(){}});
click('shopForm');
assert.match(elems.manualSummary.textContent,/1 matches/);
assert.match(elems.manualResults.children[0].children[2].textContent,/R103/);
click('toolForm');
assert.equal(JSON.parse(elems.toolOutput.textContent).result.products[0].id,'R103');
elems.toolPrice.value='60';click('toolForm');
assert.equal(JSON.parse(elems.toolOutput.textContent).result.count,0);
elems.price.value='60';click('shopForm');
assert.match(elems.manualSummary.textContent,/0 matches/);
click('detailsForm');
assert.equal(JSON.parse(elems.detailOutput.textContent).result.product.id,'R103');
elems.detailId.value='R999';click('detailsForm');
assert.equal(JSON.parse(elems.detailOutput.textContent).result.product,null);
console.log('PASS: ordinary search, simulated exact matching, no match, detail lookup and unknown ID. DOM stand-in, not native WebMCP or browser rendering.');
