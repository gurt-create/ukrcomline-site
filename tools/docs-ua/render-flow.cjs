// PDF for flowing documents: page numbers and the running footer come from <meta name="foot">.
const {chromium}=require('playwright');
(async()=>{const [src,out]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+src);await p.evaluate(()=>document.fonts.ready);
const foot=await p.$eval('meta[name=foot]',m=>m.content).catch(()=>'');
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
const [a,...rest]=foot.split(' · ');
await p.pdf({path:out,preferCSSPageSize:true,printBackground:true,displayHeaderFooter:true,headerTemplate:'<span></span>',
footerTemplate:`<div style="font-family:Archivo,Inter;font-size:7.6pt;width:100%;margin:0 16mm 6mm;display:flex;justify-content:space-between;color:#56677f;border-top:1px solid #d6e0ec;padding-top:2.2mm"><span><b style="color:#13213a">${esc(a)}</b>${rest.length?' · '+esc(rest.join(' · ')):''}</span><span>ukrcomline.com.ua · <span class="pageNumber"></span> / <span class="totalPages"></span></span></div>`});
await b.close();})();
