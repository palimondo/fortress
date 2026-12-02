// Tests page.html at 400 px in both themes: no sideways scroll, the Select buttons, one item's and one section's selection.
const {chromium}=require('/opt/node22/lib/node_modules/playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();
for (const scheme of ['light','dark']) {
const p=await b.newPage({viewport:{width:400,height:900},deviceScaleFactor:1,colorScheme:scheme});
const errs=[];p.on('pageerror',e=>errs.push(String(e)));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
const html='<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"></head><body>'+fs.readFileSync(__dirname+'/page.html','utf8')+'</body></html>';
await p.setContent(html,{waitUntil:'networkidle'});
const m=await p.evaluate(()=>{
  const wide=[];document.querySelectorAll('body *').forEach(e=>{const r=e.getBoundingClientRect();if(r.right>document.documentElement.clientWidth+1)wide.push(e.tagName+'.'+e.className+':'+Math.round(r.right))});
  return {sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth,h:document.documentElement.scrollHeight,
  secbtn:document.querySelectorAll('section.part > h2 button.sel').length,itembtn:document.querySelectorAll('.item button.sel').length,items:document.querySelectorAll('.item').length,
  bg:getComputedStyle(document.body).backgroundColor,fg:getComputedStyle(document.body).color,wide:wide.slice(0,10)}});
console.log(scheme,JSON.stringify(m),errs);
await p.click('#F-19 > .ih button.sel');
let sel=await p.evaluate(()=>{const t=String(window.getSelection());return [t.length,t.slice(0,70),t.slice(-70)]});
console.log('F-19 select',JSON.stringify(sel));
await p.click('#rules h2 button.sel');
sel=await p.evaluate(()=>{const t=String(window.getSelection());return [t.length,t.slice(-90)]});
console.log('rules select',JSON.stringify(sel));
const y2=await p.evaluate((s)=>{const e=document.querySelector(s==='light'?'#F-19':'#cand-A');return Math.round(e.getBoundingClientRect().top+scrollY)},scheme);
if (process.env.SHOT_DIR) await p.screenshot({path:process.env.SHOT_DIR+'/shot-'+scheme+'.png',fullPage:true,clip:{x:0,y:Math.max(0,y2-20),width:400,height:1500}});
await p.close();}
await b.close()})();
