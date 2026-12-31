const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:1600,height:1200}});
p.on('console',m=>console.log('C:',m.text()));p.on('pageerror',e=>console.log('E:',e.message));
for(const s of process.argv.slice(2)){await p.goto('http://localhost:8765/web/scene.html?s='+s);await p.waitForFunction('window.DONE',null,{timeout:180000});
await p.locator('canvas').screenshot({path:`out-${s}.png`});console.log('ok',s);}
await b.close();})();
