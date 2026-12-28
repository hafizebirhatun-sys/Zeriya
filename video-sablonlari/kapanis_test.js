const { chromium } = require('playwright'); const path=require('path');
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
await pg.goto('file://'+path.join(__dirname,'kapanis_overlay.html'));await pg.evaluate(()=>window.ready);await pg.waitForTimeout(300);
for(const t of process.argv.slice(2)){await pg.evaluate(t=>setT(t),+t);await pg.screenshot({path:`/tmp/claude-0/-home-user-Zeriya/cc4715fe-f315-5271-8587-33af6c547878/scratchpad/v2/kap_${t}.png`,omitBackground:true});}
await b.close();})();
