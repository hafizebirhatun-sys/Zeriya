const { chromium } = require('playwright'); const path=require('path'); const {spawn}=require('child_process');
(async()=>{ const FPS=30, DUR=48, OUT=path.join(__dirname,'ornek/ofke_overlay.webm');
 const b=await chromium.launch(); const pg=await b.newPage({viewport:{width:1080,height:1920}});
 await pg.goto('file://'+path.join(__dirname,'ofke_yuz_overlay.html')); await pg.evaluate(()=>window.ready); await pg.waitForTimeout(300);
 const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(FPS),'-c:v','png','-i','-','-c:v','libvpx-vp9','-pix_fmt','yuva420p','-b:v','0','-crf','28','-deadline','realtime','-cpu-used','8','-auto-alt-ref','0',OUT]);
 for(let f=0;f<FPS*DUR;f++){ await pg.evaluate(t=>setT(t),f/FPS); const buf=await pg.screenshot({type:'png',omitBackground:true}); if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r)); }
 ff.stdin.end(); await new Promise(r=>ff.on('close',r)); await b.close(); console.log('overlay ok');})();
