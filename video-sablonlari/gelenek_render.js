// Kullanım: node gelenek_render.js <video.mp4> <çıkış.mp4> [süre_sn]
const { chromium } = require('playwright'); const path=require('path'); const {spawn}=require('child_process');
(async()=>{ const [,,IN,OUT,D]=process.argv; const FPS=30, DUR=+(D||46.9);
 const b=await chromium.launch(); const pg=await b.newPage({viewport:{width:1080,height:1920}});
 await pg.goto('file://'+path.join(__dirname,process.argv[5]||'gelenek_overlay.html')); await pg.evaluate(()=>window.ready); await pg.waitForTimeout(300);
 const ff=spawn('ffmpeg',['-y','-loglevel','error','-i',IN,'-f','image2pipe','-framerate',String(FPS),'-c:v','png','-i','-',
  '-filter_complex','[0:v]fps=30,scale=1080:1920,setsar=1[v];[v][1:v]overlay=0:0:shortest=1[o]','-map','[o]','-map','0:a?','-c:v','libx264','-pix_fmt','yuv420p','-crf','21','-preset','fast','-c:a','aac','-movflags','+faststart',OUT]);
 ff.stderr.on('data',d=>process.stderr.write(d));
 for(let f=0;f<Math.ceil(FPS*DUR);f++){ await pg.evaluate(t=>setT(t),f/FPS); const buf=await pg.screenshot({type:'png',omitBackground:true}); if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r)); }
 ff.stdin.end(); await new Promise(r=>ff.on('close',r)); await b.close(); console.log('video ok');})();
