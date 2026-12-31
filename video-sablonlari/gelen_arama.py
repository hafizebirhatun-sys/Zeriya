# "Gelen Arama" videosu -> ornek/gelen_arama.mp4 (1080x1920, 30fps, sentez zil sesi)
import math, random, struct, subprocess, sys, wave
from pathlib import Path
from playwright.sync_api import sync_playwright
d=Path(__file__).parent.resolve()
css=''.join(p.read_text() for p in sorted((d/'fonts').glob('local*.css')))
css=css.replace('url(','url(') 
# (başlangıç, süre, red anı, arayan, alt yazı, not, renk1, renk2, ikon harfi)
CALLS=[(0.0,4.0,2.9,'EZAN','Namaza davet','Bugün 5 kez arayacak','#00a38c','#0bd18a','E'),
 (4.0,4.0,2.9,'ANNEM','“Sesini duyayım dedim”','3. kez arıyor','#ff6a3d','#ff3f81','A'),
 (8.0,4.0,2.9,'VİCDANIM','“O kalbi kırdın, biliyorsun”','Yine arıyor','#3a5bff','#8b3dff','V'),
 (12.0,4.0,2.9,'KUR’AN','“Beni en son ne zaman açtın?”','Rafta bekliyor','#e08a00','#f5b800','K'),
 (16.0,6.0,None,'ÖLÜM','Bu arama reddedilemez','Vakti geldiğinde','#8e0f23','#3d0610','Ö')]
END=26.5
phone='<svg viewBox="0 0 24 24" width="92" height="92" fill="#fff"><path d="M6.6 10.8a15.1 15.1 0 006.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 013 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>'
html='''<meta charset="utf-8"><style>'''+css+'''
*{box-sizing:border-box}body{margin:0;width:1080px;height:1920px;overflow:hidden;color:#fff;font-family:'Baloo 2';text-align:center}
.a{position:absolute;left:0;width:1080px}
#top{top:245px;font-size:66px;line-height:1.1;text-shadow:0 4px 18px rgba(0,0,0,.25)}
#kind{top:420px;font-size:40px;letter-spacing:8px;opacity:.85}
.ring{position:absolute;border-radius:50%;border:6px solid #fff;left:390px;top:500px;width:300px;height:300px}
#av{position:absolute;left:390px;top:500px;width:300px;height:300px;border-radius:50%;background:#fff;font-size:170px;line-height:318px}
#name{top:850px;font-family:'Oswald';font-weight:700;font-size:150px;line-height:1.15}
#sub{top:1045px;font-size:54px;padding:0 90px;line-height:1.2}
#note{top:1190px;font-size:40px;opacity:.85}
.btn{position:absolute;top:1300px;width:200px;height:200px;border-radius:50%;display:flex;align-items:center;justify-content:center}
#no{left:200px;background:#ff2d3f;box-shadow:0 0 0 8px #fff}#yes{left:680px;background:#19c95a;box-shadow:0 0 0 8px #fff}
#no svg{transform:rotate(135deg)}
#touch{position:absolute;width:150px;height:150px;border-radius:50%;background:rgba(255,255,255,.55);border:6px solid #fff}
#stamp{top:1190px;font-family:'Oswald';font-weight:700;font-size:58px}
#stamp span{background:#fff;color:#d3122a;padding:8px 36px;border-radius:18px}
#end{position:absolute;inset:0;background:#fbf3e2;color:#1f2a5c}
#end div{position:absolute;width:1080px;padding:0 90px}
</style><body><div id="top" class="a">Bugün kaç aramayı<br>reddettin?</div><div id="kind" class="a">GELEN ARAMA</div>
<div class="ring"></div><div class="ring"></div><div id="av"></div><div id="name" class="a"></div><div id="sub" class="a"></div><div id="note" class="a"></div>
<div id="stamp" class="a"><span>REDDEDİLDİ</span></div>
<div id="no" class="btn">'''+phone+'''</div><div id="yes" class="btn">'''+phone+'''</div><div id="touch"></div>
<div id="end"><div id="e1" style="top:470px;font:700 112px/1.2 'Oswald'">Bunu<br>reddedemezsin.</div>
<div id="e2" style="top:850px;font:600 68px/1.3 'Cormorant Garamond'">“Her canlı ölümü tadacaktır.”<br><span style="font-size:46px">(Âl-i İmrân, 185)</span></div>
<div id="e3" style="top:1200px;font:700 96px/1.15 'Caveat';color:#c0392b">Hâlâ açabileceklerini<br>aç.</div></div>
<script>
const C=%CALLS%,$=i=>document.getElementById(i),cl=x=>Math.max(0,Math.min(1,x)),out=x=>1-Math.pow(1-cl(x),3);
function setT(t){
 const c=[...C].reverse().find(c=>t>=c[0]),[s,dur,rej,name,sub,note,c1,c2,ic]=c,u=t-s,death=rej===null;
 document.body.style.background=`linear-gradient(165deg,${c1},${c2})`;
 $('av').textContent=ic;$('av').style.color=death?'#8e0f23':c1;$('name').textContent=name;$('sub').textContent=sub;$('note').textContent=note;
 $('top').style.opacity=death?0:1;
 const pop=out(u/.35);
 for(const id of ['name','sub','note']){$(id).style.transform=`translateY(${(1-pop)*60}px)`;$(id).style.opacity=s==0&&id=='name'?1:pop;}
 if(s==0){$('name').style.transform='none';}
 const rejected=!death&&u>=rej, ringing=!rejected&&!(death&&u>4.2);
 $('av').style.transform=`scale(${1+(ringing?.04*Math.sin(u*(death?5:14)):0)}) rotate(${ringing&&!death&&(u%1.3)<.6?5*Math.sin(u*55):0}deg)`;
 document.querySelectorAll('.ring').forEach((r,i)=>{const p=(u*(death?.6:.9)+i*.5)%1;r.style.transform=`scale(${1+p*.7})`;r.style.opacity=ringing?(1-p)*.7:0});
 $('stamp').style.opacity=rejected?1:0;$('stamp').style.transform=`scale(${1+(1-out((u-(rej||0))/.2))*.8}) rotate(-4deg)`;
 $('note').style.opacity=rejected?0:$('note').style.opacity;
 const gone=death?out((u-1.3)/.8):0;
 $('no').style.opacity=1-gone;$('no').style.transform=`scale(${(1-gone*.6)*(rejected?1-.12*(1-cl((u-rej)/.3)):1)})`;
 $('yes').style.left=(680-240*gone)+'px';$('yes').style.transform=`scale(${1+(death&&u>1.3&&u<4.2?.08*Math.sin(u*9):0)+(death&&u>=4.2&&u<4.5?.2:0)})`;
 const tc=$('touch');let x=0,y=0,o=0,sc=1;
 if(!death){const m=out((u-(rej-.8))/.8);x=560-(560-225)*m;y=1650-(1650-1325)*m;o=u>rej-.8?1-cl((u-rej-.25)/.2):0;sc=u>=rej&&u<rej+.15?.75:1;}
 else if(u>1.6&&u<3.6){x=225+25*Math.sin(u*11);y=1325;o=.9;sc=(u*3%1)<.3?.75:1;}
 tc.style.left=x+'px';tc.style.top=y+'px';tc.style.opacity=o;tc.style.transform=`scale(${sc})`;
 $('kind').textContent=death&&u>=4.4?'ARAMA BAĞLANDI':'GELEN ARAMA';
 const e=t-22;$('end').style.opacity=cl(e/.5);
 [['e1',.3],['e2',1.3],['e3',2.6]].forEach(([i,a])=>{const p=out((e-a)/.5);$(i).style.opacity=p;$(i).style.transform=`translateY(${(1-p)*40}px)`});
}
</script>'''
import json
html=html.replace('%CALLS%',json.dumps(CALLS,ensure_ascii=False))
out=d/'ornek'; wav=d/'_arama.wav'; tmp=d/'_arama.html'; tmp.write_text(html)
# ses: zil (iki nota), red bip, ölümde kalp atışı ve uğultu
R=44100; a=[0.0]*int(END*R); random.seed(1)
def tone(t0,dur,freqs,vol,decay=0):
    for i in range(int(dur*R)):
        k=int(t0*R)+i
        if k>=len(a): break
        t=i/R; env=min(1,t/.01,(dur-t)/.03)*(math.exp(-t*decay) if decay else 1)
        a[k]+=vol*env*sum(math.sin(2*math.pi*f*t) for f in freqs)/len(freqs)
RING=[(880,1175),(740,988),(622,932),(988,1319)]
for n,c in enumerate(CALLS[:4]):
    s,rej=c[0],c[2]; t=s
    while t<s+rej-.3:
        for j in range(3): tone(t+j*.16,.14,RING[n],.32,9)
        t+=.95
    tone(s+rej,.06,(1500,),.4)
    for j in range(2): tone(s+rej+.2+j*.28,.18,(425,),.25)
for k in range(5):
    t=16.0+k*.95; tone(t,.18,(58,),.9,14); tone(t+.24,.18,(52,),.7,14)
tone(16.0,6.0,(73,110.5),.18); tone(20.2,.08,(1500,),.35)
tone(22.3,3.8,(220,277.2,329.6),.12,.8)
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
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-i','-','-i',str(wav),'-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-c:a','aac','-b:a','160k','-movflags','+faststart','-shortest',str(out/'gelen_arama.mp4')],stdin=subprocess.PIPE)
        for f in range(int(END*30)):
            g.evaluate(f'setT({f/30})'); ff.stdin.write(g.screenshot(type='jpeg',quality=93))
        ff.stdin.close(); assert ff.wait()==0
    b.close()
tmp.unlink(); wav.unlink()
