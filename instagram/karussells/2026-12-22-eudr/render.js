// node render.js -> eudr_1.jpg ... eudr_8.jpg (1080x1350)
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+__dirname+'/karussell.html');await p.evaluate(()=>document.fonts.ready);const s=await p.$$('section');
for(let i=0;i<s.length;i++){const o=await s[i].evaluate(e=>{const f=e.querySelector('footer').getBoundingClientRect().top;const k=[...e.children].filter(c=>c.tagName!='FOOTER');return Math.round(f-Math.max(...k.map(c=>c.getBoundingClientRect().bottom)))});
console.log(i+1,'Abstand zur Fußzeile:',o);await s[i].screenshot({path:`${__dirname}/eudr_${i+1}.jpg`,type:'jpeg',quality:93});}await b.close()})();
