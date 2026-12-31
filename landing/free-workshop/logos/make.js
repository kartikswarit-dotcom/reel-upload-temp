// Renders brand logos (@iconify-json/logos) to transparent PNGs, 120px high. usage: node make.js icons.json
const {chromium}=require('playwright');const I=require(require('path').resolve(process.argv[2])).icons;
const L={shopify:'Shopify',meta:0,facebook:'Facebook','instagram-icon':'Instagram','whatsapp-icon':'WhatsApp',zoom:0};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:300}});
await p.setContent('<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@800&display=swap" rel="stylesheet"><body style="margin:20px;background:transparent">'+Object.keys(L).map(k=>{const i=I[k],w=i.width||256,h=i.height||256,t=L[k];const H=t?120:(k=='meta'?84:k=='zoom'?84:100);return `<div id="${k}" style="display:inline-flex;align-items:center;height:120px;gap:22px;font:800 84px 'Plus Jakarta Sans';letter-spacing:-.04em;color:#1a1a2e"><svg viewBox="0 0 ${w} ${h}" height="${H}" width="${H*w/h}">${i.body}</svg>${t||''}</div><br>`}).join(''),{waitUntil:'networkidle'});
await p.evaluate(()=>document.fonts.ready);
for(const k in L)await p.locator('#'+k).screenshot({path:__dirname+'/'+k+'.png',omitBackground:true});await b.close()})()
