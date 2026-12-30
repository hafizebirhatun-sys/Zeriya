# "Dindar kime denir?" (Bakara 177): IMG_9691 (giriş) + IMG_9696; sessizlik kırpma + şerit altyazı + üst simge sahneleri.
# Kullanım: python3 bakara177.py  ->  ornek/b177_ham.mp4 + b177_overlay.html (render: node gelenek_render.js ornek/b177_ham.mp4 ornek/b177.mp4 <süre> b177_overlay.html)
import json,subprocess,os
from themes import DEFS,noise,torn
U='/root/.claude/uploads/cc4715fe-f315-5271-8587-33af6c547878/'
CLIPS=[('119e4deb-IMG_9691.mp4','9691',28.3),('60931550-IMG_9696.mp4','9696',42.9)]
TR=json.load(open('/tmp/claude-0/-home-user-Zeriya/cc4715fe-f315-5271-8587-33af6c547878/scratchpad/m/tr.json'))
GAP,PRE,POST=0.16,0.07,0.10
iv=[]
for f,k,dur in CLIPS:
    ws=[w for s in TR[k] for w in s[3]]
    groups=[[ws[0]]]
    for w in ws[1:]: (groups[-1].append(w) if w[1]-groups[-1][-1][2]<=GAP else groups.append([w]))
    base=[(k,max(0,g[0][1]-PRE),min(dur,g[-1][2]+POST)) for g in groups]
    import wave,numpy as np
    wv=wave.open('/tmp/claude-0/-home-user-Zeriya/cc4715fe-f315-5271-8587-33af6c547878/scratchpad/m/a%s.wav'%k);A=np.frombuffer(wv.readframes(wv.getnframes()),dtype=np.int16).astype(np.float32)/32768
    H=320;E=np.array([np.sqrt((A[i:i+H]**2).mean()) for i in range(0,len(A)-H,H)])  # 20 ms
    for _,a,b in base:
        i0,i1=int(a/0.02),int(b/0.02);cut=[];i=i0
        while i<i1:
            if E[i]<0.045:
                j=i
                while j<i1 and E[j]<0.045: j+=1
                if (j-i)*0.02>=0.22: cut.append((i*0.02+0.07,j*0.02-0.07))
                i=j
            else: i+=1
        cur=a
        for c0,c1 in cut:
            iv.append((k,cur,c0));cur=c1
        iv.append((k,cur,b))
# birleşik zaman çizgisinde ikinci geçiş: nefesli/sınırdaki boşlukları da ~0,10 sn'ye indir
ENV={}
for f,k,dur in CLIPS:
    wv=wave.open('/tmp/claude-0/-home-user-Zeriya/cc4715fe-f315-5271-8587-33af6c547878/scratchpad/m/a%s.wav'%k);A=np.frombuffer(wv.readframes(wv.getnframes()),dtype=np.int16).astype(np.float32)/32768
    e=np.array([np.sqrt((A[i:i+320]**2).mean()) for i in range(0,len(A)-320,320)])
    ENV[k]=np.array([np.median(e[max(0,i-2):i+3]) for i in range(len(e))])
fr=[(k,i) for k,a,b in iv for i in range(round(a/0.02),min(round(b/0.02),len(ENV[k])))]
q=[ENV[k][i]<0.055 for k,i in fr];keep=[True]*len(fr);i=0
while i<len(fr):
    if q[i]:
        j=i
        while j<len(fr) and q[j]: j+=1
        if j-i>6:
            for z in range(i+3,j-2): keep[z]=False
        i=j
    else: i+=1
iv=[]
for (k,i),kp in zip(fr,keep):
    if not kp: continue
    if iv and iv[-1][0]==k and iv[-1][2]==i: iv[-1][2]=i+1
    else: iv.append([k,i,i+1])
iv=[(k,round(a*0.02,2),round(b*0.02,2)) for k,a,b in iv if b-a>=3]
import math
iv=[(k,a,a+math.ceil((b-a)*30-1e-6)/30) for k,a,b in iv]  # tam kareye oturt (yazı/ses kayması olmasın)
mp=[];pos=0
for k,a,b in iv: mp.append((k,a,b,pos)); pos+=b-a
TOTAL=pos
def M(k,t):
    for kk,a,b,p in mp:
        if kk==k and a<=t<=b: return p+t-a
    for kk,a,b,p in mp:
        if kk==k and t<a: return p
    last=[p+b-a for kk,a,b,p in mp if kk==k and b<t]
    return last[-1] if last else TOTAL
inp=[];fc=[]
for i,(k,a,b,p) in enumerate(mp):
    f=[x for x,kk,_ in CLIPS if kk==k][0]
    inp+=['-i',U+f]
    fc.append(f"[{i}:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS,fps=30,scale=1080:1920,setsar=1[v{i}];[{i}:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,aresample=44100,afade=t=in:d=0.02,afade=t=out:st={b-a-0.02:.3f}:d=0.02[a{i}]")
cat=''.join(f'[v{i}][a{i}]' for i in range(len(mp)))+f'concat=n={len(mp)}:v=1:a=1[v][a]'
os.makedirs('ornek',exist_ok=True)
subprocess.run(['ffmpeg','-y','-loglevel','error']+inp+['-filter_complex',';'.join(fc)+';'+cat,'-map','[v]','-map','[a]','-c:v','libx264','-crf','17','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','ornek/b177_ham.mp4'],check=True)
# sahneler: (klip,bas,bit, sol, sağ, orta, tik, etiket, çarpı_zamanı)
SC=[('9691',4.5,9.2,None,("🧐❓",110),None,False,"",None),
    ('9691',9.5,16.2,None,("🧕🕌🧔",76),None,False,"",None),
    ('9691',16.4,18.0,None,("🧕🕌🧔",76),None,True,"",None),
    ('9691',18.1,23.4,None,("💸🤝",96),None,False,"",18.6),
    ('9691',23.5,27.0,None,("🕌❓",110),None,False,"",26.2),
    ('9696',4.4,10.2,None,("📖",130),None,False,"BAKARA 177",None),
    ('9696',10.4,15.3,None,("🧭🕋",96),None,False,"",None),
    ('9696',15.4,20.9,None,("🌅🌇",96),None,False,"",20.0),
    ('9696',21.0,28.9,None,("🤲📖🤝",72),None,True,"ASIL İYİLİK",None),
    ('9696',29.0,36.0,("🕌",130),("🤲",130),"+",True,"",None),
    ('9696',36.3,42.9,None,("🕌➡️🤲❓",70),None,False,"",None)]
SUBT=[('9691',4.5,6.7,"Arkadaşlar, biz bir insanı dindar diye tanımlarken"),('9691',6.7,9.2,"yanlış şeylere bakıyoruz."),
('9691',9.5,12.9,"Kapalı mı, namaz kılıyor mu, sakalı var mı,"),('9691',13.0,16.2,"kaç hatim indirdi, sosyal medyada ne paylaşıyor?"),
('9691',16.4,18.0,"Evet, bunların hepsi güzel."),('9691',18.1,23.4,"Ama eğer birisi size borcunu ödemiyorsa, size verdiği sözü tutmuyorsa,"),
('9691',23.5,26.0,"buna gerçekten dindar diyebilir miyiz?"),('9691',26.2,27.2,"Hayır."),
('9696',4.4,10.2,"İşte Bakara Suresi, bir tartışmanın tam ortasında bu konuya giriyor."),('9696',10.4,15.3,"O zaman insanlar hangi yöne dönüp namaz kılacağını hararetle tartışıyorlardı."),
('9696',15.4,20.9,"Ayet diyor ki: Hayır, iyilik yüzlerinizi doğuya ya da batıya çevirmeniz değildir."),('9696',21.0,23.0,"Asıl iyilikleri sayıyor Allah:"),
('9696',23.0,28.9,"ahirete, kitaba, peygamberlere inanmak, yetimlere, yoksullara, yolda kalmışa, isteyene vermek."),
('9696',29.0,36.0,"Yani ayette ibadette, insanlar bir arada: namazda var, yetimde var, birini diğeriyle değiştirmiyor."),
('9696',36.3,42.9,"Mesele şekil değil, inandığımız şeyin, namazın, orucun, haccın bize ne yaptırdı?")]
SCN=[[round(M(k,a),2),round(M(k,b),2),l,r,m,ck,lb,(round(M(k,c),2) if c else None)] for k,a,b,l,r,m,ck,lb,c in SC]
SUBS=[[round(M(k,a),2),round(M(k,b),2),t] for k,a,b,t in SUBT]
json.dump({'SC':SCN,'SUBS':SUBS,'END':TOTAL,'MP':mp},open('b177_timing.json','w'),ensure_ascii=False)
FONTS=open('fonts/local.css').read()+open('fonts/local2.css').read()
INK='#2a160a';GO='#f7c948';GN='#2f9a4a';CR='#d0261c';D=300
def badge(id,x,emo,sz,gold,check,label,cross):
    bg=GO if gold else '#e4d9c3'
    ck=f'<div style="position:absolute;right:-6px;top:-6px;width:84px;height:84px;border-radius:50%;background:{GN};border:6px solid {INK};display:flex;align-items:center;justify-content:center"><svg width="52" height="52" viewBox="0 0 52 52"><path d="M10 28 L22 40 L44 12" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div>' if check else ''
    lb=f'<div style="position:absolute;left:0;right:0;bottom:-34px;text-align:center"><span style="display:inline-block;background:{CR};color:#fff3da;font:700 32px \'EB Garamond\';letter-spacing:4px;padding:3px 20px;border-radius:8px;border:3px solid {INK};white-space:nowrap">{label}</span></div>' if label else ''
    cx=f'<svg width="{D}" height="{D}" viewBox="0 0 200 200" style="position:absolute;left:0;top:0"><g filter="url(#rough)"><path pathLength="1" class="xp" d="M26 26 L174 174" stroke="{CR}" stroke-width="12" stroke-linecap="round" fill="none"/><path pathLength="1" class="xp" d="M174 26 L26 174" stroke="{CR}" stroke-width="12" stroke-linecap="round" fill="none"/></g></svg>' if cross else ''
    return f'<div class="a" id="{id}" style="left:{x}px;top:250px"><div style="position:relative;width:{D}px;height:{D}px;border-radius:50%;background:{bg};border:9px solid {INK};display:flex;align-items:center;justify-content:center"><div style="font-size:{round(sz*D/340)}px;line-height:1;letter-spacing:-6px;white-space:nowrap">{emo}</div>{cx}{ck}{lb}</div></div>'
els=''
for n,(s,e,l,r,m,ck,lb,cr) in enumerate(SCN):
    if lb: els+=f'<div class="a" id="r{n}" style="left:0;right:0;top:250px;text-align:center"><span style="display:inline-block;background:{CR};color:#fff3da;font:700 56px \'EB Garamond\';letter-spacing:6px;padding:8px 36px;border-radius:12px;border:5px solid {INK}">{lb}</span></div>'
    if False: els+=f'<div class="a" id="m{n}" style="left:380px;top:320px;width:320px;text-align:center;font:700 150px/1 \'Baloo 2\';color:#fff3da;-webkit-text-stroke:10px {INK};paint-order:stroke fill">{m}</div>'
petals=''.join(f'<ellipse cx="50" cy="26" rx="12" ry="24" fill="#fff" stroke="#e3dcc0" stroke-width="2" transform="rotate({a} 50 50)"/>' for a in range(0,360,45))
DAISY='<svg class="daisy" style="@" width="100" height="100" viewBox="0 0 100 100">'+petals+'<circle cx="50" cy="50" r="13" fill="#f2c430" stroke="#d99a10" stroke-width="2"/></svg>'
els+=f'<div id="sub"><div class="strip"><span id="subt"></span></div><div class="tape"></div>{DAISY.replace("@","left:-16px;bottom:-34px")}{DAISY.replace("@","right:-14px;top:-40px")}</div>'
css=FONTS+f'''*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;background:transparent}}
.a{{position:absolute;opacity:0;will-change:transform,opacity;filter:drop-shadow(0 10px 14px rgba(0,0,0,.55))}}
#sub{{position:absolute;left:30px;right:150px;top:1290px;opacity:0;filter:drop-shadow(0 8px 12px rgba(0,0,0,.4))}}
.strip{{background:{noise(.10)},#ecebdb;clip-path:{torn()};padding:22px 70px 30px;text-align:center;font:700 66px/1.0 'Caveat';color:#a3208c;min-height:120px;display:flex;align-items:center;justify-content:center}}
.tape{{position:absolute;left:46px;top:-18px;width:150px;height:38px;background:#99a952;transform:rotate(-7deg);clip-path:polygon(0 8%,4% 0,8% 10%,100% 0,96% 100%,92% 90%,88% 100%,0 92%)}}
.daisy{{position:absolute}}'''
js='''const SC=%s,SUBS=%s;
window.ready=document.fonts.ready.then(()=>{document.querySelectorAll('.xp').forEach(p=>{p.style.strokeDasharray=1;p.style.strokeDashoffset=1;});});
const cl=x=>Math.max(0,Math.min(1,x)),eo=x=>1-Math.pow(1-cl(x),3),back=x=>{x=cl(x);const c=1.8;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2);};
const $=id=>document.getElementById(id);
window.setT=function(t){
 SC.forEach((s,n)=>{const [a,b,,,,,,cr]=s,end=b+0.3,inn=cl((t-a)/0.45),out=cl((end-t)/0.35),op=(t>=a&&t<=end)?Math.min(inn,out):0;
  [['l',-12],['r',10],['m',0]].forEach(([p,rot])=>{const el=$(p+n);if(!el)return;el.style.opacity=op;el.style.transform=`scale(${0.65+0.35*back(inn)}) rotate(${(1-eo(inn))*rot}deg)`;
   if(p=='r'&&cr!==null)el.querySelectorAll('.xp').forEach((q,i)=>q.style.strokeDashoffset=1-eo((t-cr-i*0.15)/0.3));});});
 const s=SUBS.find(x=>t>=x[0]&&t<=x[1]); const sub=$('sub');
 if(s){$('subt').textContent=s[2]; sub.style.opacity=Math.min(1,cl((t-s[0])/0.08)*3,cl((s[1]-t)/0.1)*3); sub.style.transform=`translateY(${(1-eo((t-s[0])/0.25))*24}px)`;} else sub.style.opacity=0;
};'''%(json.dumps(SCN,ensure_ascii=False),json.dumps(SUBS,ensure_ascii=False))
open('b177_overlay.html','w',encoding='utf-8').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{DEFS}{els}<script>{js}</script></body></html>')
print('toplam',round(TOTAL,2))
