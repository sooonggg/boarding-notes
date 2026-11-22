const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const path=require('node:path');process.chdir(__dirname);
const context={window:{}};vm.runInNewContext(fs.readFileSync('trip-data.js','utf8'),context);const d=context.window.BOARDING_DATA;
const wiki=JSON.parse(fs.readFileSync('wiki.json','utf8'));const anchors=new Set(wiki.flatMap(w=>[w.id,...w.claims.map(c=>c.id)]));
const targets=[...Object.values(d.countries).map(c=>c.wiki),...Object.values(d.airlines).map(c=>c.wiki),...d.groups.flatMap(g=>g.items.map(i=>i[3])).filter(Boolean),...d.stages.map(s=>s.wiki)];targets.forEach(id=>assert(anchors.has(id),'Missing Wiki: '+id));
Object.values(d.countries).forEach(c=>{assert(c.airports.length);c.airports.forEach(a=>assert(d.airports[a]));assert(c.source.startsWith('https://'));});
const ids=d.groups.flatMap(g=>g.items.map(i=>i[0]));assert.equal(new Set(ids).size,ids.length);assert.equal(d.stages.length,6);assert.equal(ids.length,27);
for (const f of ['pdf.mjs','pdf.worker.mjs','PDFJS-LICENSE.txt'])assert(fs.existsSync(f));
console.log(JSON.stringify({passed:true,wiki_references:targets.length,checklist_items:ids.length,stages:d.stages.length,countries:Object.keys(d.countries).length,airports:Object.keys(d.airports).length}));
