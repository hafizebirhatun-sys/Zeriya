# "Sepete Ekle" videosu -> ornek/sepet.mp4 (1080x1920, 30fps, sentez ses)
import math, random, struct, subprocess, sys, wave
from pathlib import Path
from playwright.sync_api import sync_playwright
d=Path(__file__).parent.resolve()
css=''.join(p.read_text() for p in sorted((d/'fonts').glob('local*.css')))
css=css.replace('url(','url(') 
END=27.0
# (ad, etiket, açıklama, renk, sepete eklenir mi)
P=[('GIYBET','BEDAVA','Faturası sonra gelir','#ff3f81',True),
 ('KİBİR','HER BEDENE UYAR','Aynada görünmez','#8b3dff',True),
 ('ERTELEME','ÇOK SATAN','“Yarın başlarım” paketi','#ff7a1a',True),
 ('SABIR','BİRAZ PAHALI','Ömürlük, eskimez','#0fa37f',False),
 ('ÖZÜR','GURURLA ÖDENİR','Kırık kalp onarır','#2f6bff',False)]
html='<meta charset="utf-8"><style>'+css+"""
*{box-sizing:border-box}body{margin:0;width:1080px;height:1920px;overflow:hidden;font-family:'Baloo 2';text-align:center;background:#fff4dc;color:#1f2a5c}
.a{position:absolute;left:0;width:1080px}.s{position:absolute;inset:0}
#top{top:245px;font:700 76px/1.15 'Oswald'}
#cart{position:absolute;left:300px;top:450px;width:480px;height:100px;border-radius:60px;background:#1f2a5c;color:#fff;font-size:48px;line-height:104px}
#card{position:absolute;left:140px;top:600px;width:800px;height:850px;border-radius:60px;background:#fff;box-shadow:0 30px 60px rgba(31,42,92,.18)}
#pic{position:absolute;left:40px;top:40px;width:720px;height:380px;border-radius:40px;color:#fff;font:700 150px/380px 'Oswald'}
#tag{position:absolute;width:800px;top:455px;font-size:44px;letter-spacing:4px}
#desc{position:absolute;width:800px;top:530px;font-size:54px;padding:0 30px}
#btn{position:absolute;left:100px;top:670px;width:600px;height:130px;border-radius:70px;color:#fff;font-size:56px;line-height:138px}
#touch{position:absolute;width:140px;height:140px;border-radius:50%;background:rgba(31,42,92,.28);border:6px solid #1f2a5c}
#cartScr div.r{position:absolute;left:140px;width:800px;height:150px;border-radius:40px;background:#fff;font:700 70px/150px 'Oswald';box-shadow:0 12px 30px rgba(31,42,92,.14)}
.line{position:absolute;left:60px;top:74px;height:12px;border-radius:6px;background:#0fa37f}
#end{background:#1f2a5c;color:#fff}#end div{position:absolute;width:1080px;padding:0 90px}
</style><body>
<div id="shop" class="s"><div id="top" class="a">Bugün sepetine<br>ne attın?</div><div id="cart"></div>
<div id="card"><div id="pic"></div><div id="tag"></div><div id="desc"></div><div id="btn"></div></div><div id="touch"></div></div>
<div id="cartScr" class="s"><div class="a" id="ct" style="top:260px;font:700 96px 'Oswald'">SEPETİN</div>
<div class="r" style="top:470px"><span>GIYBET</span><i class="line"></i></div><div class="r" style="top:650px"><span>KİBİR</span><i class="line"></i></div><div class="r" style="top:830px"><span>ERTELEME</span><i class="line"></i></div>
<div class="a" id="pay" style="top:1060px;font-size:58px;line-height:1.3">Ödeme şekli:<br><b style="font:700 100px 'Oswald';color:#d3122a">HESAP GÜNÜ</b></div>
<div class="a" id="tv" style="top:1360px"><span style="background:#0fa37f;color:#fff;border-radius:70px;padding:22px 60px;font-size:56px">TÖVBE İLE ÇIKAR</span></div></div>
<div id="end" class="s"><div id="e1" style="top:430px;font:600 66px/1.35 'Cormorant Garamond'">“Kim zerre kadar hayır yaparsa onu görür.<br>Kim de zerre kadar şer işlerse onu görür.”<br><span style="font-size:46px">(Zilzâl, 7–8)</span></div>
<div id="e2" style="top:1080px;font:700 108px/1.2 'Oswald';color:#ffc93c">Sipariş kapanmadan<br>sepetine bak.</div></div>
<script>
const P=%P%,$=i=>document.getElementById(i),cl=x=>Math.max(0,Math.min(1,x)),out=x=>1-Math.pow(1-cl(x),3);
function setT(t){
 const i=Math.min(4,Math.floor(t/3.2)),u=t-i*3.2,[n,tag,desc,col,add]=P[i];
 let count=0;for(let k=0;k<5;k++)if(P[k][4]&&t>=k*3.2+2.1)count++;
 $('cart').textContent='Sepet: '+count;const bump=P.some((p,k)=>p[4]&&t>=k*3.2+2.1&&t<k*3.2+2.35);$('cart').style.transform=`scale(${bump?1.12:1})`;
 $('pic').textContent=n;$('pic').style.background=col;$('tag').textContent=tag;$('tag').style.color=col;$('desc').textContent=desc;
 const done=u>=2.1;$('btn').textContent=add?(done?'Sepete eklendi':'Sepete ekle'):(done?'Sonra bakarım':'Sepete ekle');
 $('btn').style.background=done&&!add?'#9a9aa8':col;$('btn').style.transform=`scale(${u>=2.1&&u<2.25?.92:1})`;
 const inn=i==0?1:out(u/.3),exit=i<4?out((u-2.9)/.3):0;
 $('card').style.transform=`translateX(${(1-inn)*1100-exit*1100}px)`;
 const tc=$('touch');let x,y,o;
 if(add){const m=out((u-1.3)/.8);x=900-430*m;y=1600-260*m;o=u>1.3&&u<2.45?1:0;}
 else{const m=out((u-1.4)/.7);x=250+600*m;y=1150;o=u>1.4&&u<2.3?1:0;}
 tc.style.left=x+'px';tc.style.top=y+'px';tc.style.opacity=o;tc.style.transform=`scale(${add&&u>=2.1&&u<2.3?.7:1})`;
 $('shop').style.opacity=t<16?1:0;
 const c=t-16;$('cartScr').style.opacity=c>=0&&t<23?1:0;
 document.querySelectorAll('.r').forEach((r,k)=>{const p=out((c-.2-k*.35)/.4),q=cl((c-4.4-k*.45)/.3),g=out((c-4.75-k*.45)/.3);
  r.style.opacity=p*(1-g*.75);r.style.transform=`translateX(${(1-p)*-900}px)`;r.querySelector('.line').style.width=(q*680)+'px';});
 $('pay').style.opacity=out((c-1.8)/.4)*(1-out((c-5.9)/.4));$('pay').style.transform=`scale(${1+(1-out((c-1.8)/.3))*.3})`;
 $('tv').style.opacity=out((c-3.2)/.4);$('tv').style.transform=`scale(${c>=4.1&&c<4.3?.9:1})`;$('ct').textContent=c>6?'SEPET BOŞ':'SEPETİN';
 const e=t-23;$('end').style.opacity=cl(e/.4);
 [['e1',.3],['e2',2]].forEach(([id,a])=>{const p=out((e-a)/.5);$(id).style.opacity=p;$(id).style.transform=`translateY(${(1-p)*40}px)`});
}
</script>"""
import json
html=html.replace('%P%',json.dumps(P,ensure_ascii=False))
out=d/'ornek'; wav=d/'_sepet.wav'; tmp=d/'_sepet.html'; tmp.write_text(html)
# ses: zil (iki nota), red bip, ölümde kalp atışı ve uğultu
R=44100; a=[0.0]*int(END*R); random.seed(1)
def tone(t0,dur,freqs,vol,decay=0):
    for i in range(int(dur*R)):
        k=int(t0*R)+i
        if k>=len(a): break
        t=i/R; env=min(1,t/.01,(dur-t)/.03)*(math.exp(-t*decay) if decay else 1)
        a[k]+=vol*env*sum(math.sin(2*math.pi*f*t) for f in freqs)/len(freqs)
for k,p in enumerate(P):
    s=k*3.2
    if k: tone(s,.16,(300,450),.15,12)
    if p[4]: tone(s+2.1,.09,(660,),.45,15); tone(s+2.19,.16,(990,),.45,12)
    else: tone(s+2.1,.22,(196,),.35,8)
for k in range(3): tone(16.2+k*.35,.15,(520+k*60,),.25,14)
tone(17.8,1.4,(98,147),.4,2)
for k in range(3): tone(20.4+k*.45,.5,(784+k*196,1175+k*196),.25,6)
tone(23.3,3.6,(220,277.2,329.6),.14,.7)
with wave.open(str(wav),'wb') as w:
    w.setnchannels(1);w.setsampwidth(2);w.setframerate(R)
    w.writeframes(b''.join(struct.pack('<h',int(max(-1,min(1,x))*32000)) for x in a))
stills=[float(x) for x in sys.argv[1:]]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); g=b.new_page(viewport={'width':1080,'height':1920})
    g.goto(tmp.as_uri()); g.evaluate('setT(0)'); g.evaluate('document.fonts.ready'); g.wait_for_timeout(500)
    if stills:
        for i,t in enumerate(stills): g.evaluate(f'setT({t})'); g.screenshot(path=f'/tmp/claude-0/s/086437072429/scratchpad/st{i}.png')
    else:
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-i','-','-i',str(wav),'-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-c:a','aac','-b:a','160k','-movflags','+faststart','-shortest',str(out/'sepet.mp4')],stdin=subprocess.PIPE)
        for f in range(int(END*30)):
            g.evaluate(f'setT({f/30})'); ff.stdin.write(g.screenshot(type='jpeg',quality=93))
        ff.stdin.close(); assert ff.wait()==0
    b.close()
tmp.unlink(); wav.unlink()
