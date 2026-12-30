# Bakara 177 — referans tarzı kurgu: iki katmanlı başlık, bulanık arka plan + kartlar, krem liste sahnesi + yuvarlak yüz, küçük kelime vurgulu altyazı.
# Sıra: python3 bakara177.py (ham + timing)  ->  python3 bakara177_ref.py  ->  node gelenek_render.js ornek/b177_base.mp4 ornek/b177.mp4 <süre> b177_overlay.html
import json,re,subprocess
from PIL import Image,ImageDraw
T=json.load(open('b177_timing.json')); MP=T['MP']; SUBS=T['SUBS']; END=T['END']
def M(k,t):
    for kk,a,b,p in MP:
        if kk==k and a<=t<=b: return p+t-a
    for kk,a,b,p in MP:
        if kk==k and t<a: return p
    last=[p+b-a for kk,a,b,p in MP if kk==k and b<t]
    return round(last[-1],3) if last else END
m=lambda k,t:round(M(k,t),2)
A,B='9691','9696'
# ---- arka plan efektleri (çıkış zamanı) ----
BLUR=[(m(B,4.4),m(B,10.2)),(m(B,10.4),m(B,20.9)),(m(B,29.0),m(B,36.0)),(m(A,18.1),m(A,23.4))]
CREAM=[(m(A,9.5),m(A,17.9))]
GRAY=[(0.9,2.4),(m(A,26.2),m(A,27.2))]
# ---- ögeler: (html, a, b, tür) ----
EL=[]
def el(html,a,b,kind='up',x=None): EL.append((html,a,b,kind,x))
def hl(t): return f'<span class="hl">{t}</span>'
# 1 kanca başlığı
a=m(A,4.5);b=m(A,9.2)
el(f'<div class="h1">{hl("Dindar kime denir?")}</div><div class="h2">YANLIŞ BAKIYORUZ</div>',a,b,'pop')
# 2 krem liste A
def cream(title1,title2,rows,a,b,k,check=None):
    html=f'<div class="ct"><span class="ci">{title1}</span><br><span class="cb">{title2}</span></div>'
    el(html,a,b,'up')
    for i,(tx,t) in enumerate(rows):
        h=f'<div class="row" style="top:{690+i*ROWP}px"><b>{i+1:02d}</b><span>{tx}</span>'+('<svg class="rk" viewBox="0 0 60 60"><path class="ck" pathLength="1" d="M14 31 L25 42 L46 17" stroke="#2f9a4a" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>' if check else '')+'</div>'
        el(h,m(k,t),b,'slide',m(k,check) if check else None)
ROWP=92
cream("Dindar sanılan","ŞEYLER",[("Kapalı mı?",9.5),("Namaz kılıyor mu?",10.4),("Sakalı var mı?",11.6),("Kaç hatim indirdi?",13.0),("Sosyal medyada ne paylaşıyor?",14.2)],m(A,9.5),m(A,17.9),A,check=17.0)
ROWP=76
# 3 not kartları (bulanık sahne)
def card(lbl,tx,a,b,top,left,rot,w=520):
    el(f'<div class="card" style="top:{top}px;left:{left}px;width:{w}px;transform:rotate({rot}deg)"><i>· {lbl}</i><p>{tx}</p></div>',a,b,'card',rot)

# ---- başın etrafında dönen kartlar ----
import math
ORB=[];ORBH=''
OCOL=['#35e06f','#4dd8ff','#ff7ad9','#ffb020','#b388ff','#6fe3ff','#ffe100']
CHK='<svg class="ic" viewBox="0 0 60 60"><circle cx="30" cy="30" r="27" fill="#2a160a"/><path d="M16 31 L26 41 L45 18" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
BADX='<svg class="xq" data-t="%s" viewBox="0 0 100 100" preserveAspectRatio="none"><path pathLength="1" d="M4 12 L96 88" stroke="#ff1744" stroke-width="8" stroke-linecap="round" fill="none"/><path pathLength="1" d="M96 12 L4 88" stroke="#ff1744" stroke-width="8" stroke-linecap="round" fill="none"/></svg>'
def orbit(items,k,end,cy=760,rx=320,ry=105):
    global ORBH
    N=len(items)
    for i,(tx,kind,t,xt) in enumerate(items):
        id=f'o{len(ORB)}'
        if kind=='ok': ORBH+=f'<div class="ob" id="{id}" style="background:{OCOL[i%7]}">{CHK}<span>{tx}</span></div>'
        else: ORBH+=f'<div class="ob bad" id="{id}"><span>{tx}</span>{BADX%m(k,xt)}</div>'
        ORB.append([id,m(k,t),end,2*math.pi*i/N,540,cy,rx,ry])
el(f'<div class="h1">{hl("Asıl iyilik")}</div>',m(B,21.0),m(B,28.9),'pop')
orbit([("Ahirete inanmak",'ok',23.0,None),("Kitaba inanmak",'ok',23.7,None),("Peygamberlere inanmak",'ok',24.4,None),("Yetimlere vermek",'ok',25.7,None),("Yoksullara vermek",'ok',26.2,None),("Yolda kalmışa vermek",'ok',26.7,None),("İsteyene vermek",'ok',27.7,None)],B,m(B,28.9))
orbit([("Borcunu ödemiyorsa",'bad',19.6,20.3),("Sözünü tutmuyorsa",'bad',21.9,22.5)],A,m(A,23.4),rx=250)
# 4 "dindar denir mi? Hayır"
el(f'<div class="h1">{hl("buna gerçekten")}</div><div class="h2">DİNDAR DENİR Mİ?</div>',m(A,23.5),m(A,26.1),'pop')
el('<div class="h2 big">HAYIR.</div>',m(A,26.2),m(A,27.2),'pop')
# 5 kaynak kartı
a=m(B,4.4);b=m(B,10.2)
el('<div class="src"><i>Kur\'an-ı Kerim</i><h3>Bakara Suresi</h3><div class="n">177<span>. ayet</span></div></div>',m(B,5.0),b,'card',0)
# 6 kıble tartışması + doğu/batı
card('O gün tartışılan','Hangi yöne dönüp namaz kılınacak?',m(B,11.9),m(B,15.3),300,110,-2.5,w=640)
card('İyilik sanılan 01','Yüzünü doğuya çevirmek',m(B,18.2),m(B,20.9),290,80,-3)
card('İyilik sanılan 02','Yüzünü batıya çevirmek',m(B,18.9),m(B,20.9),480,190,2.5)
el('<div class="stamp">İYİLİK DEĞİL</div>',m(B,20.0),m(B,20.9),'pop')
# 8 namaz + yetim
card('Birlikte 01','Namaz kılmak',m(B,32.1),m(B,36.0),290,80,-3)
card('Birlikte 02','Yetime sahip çıkmak',m(B,33.1),m(B,36.0),470,190,2.5)
el('<div class="stamp g">BİRİ ÖTEKİNİN YERİNE GEÇMEZ</div>',m(B,34.6),m(B,36.0),'pop')
# 9 final
a=m(B,36.3)
el(f'<div class="h1">{hl("Mesele şekil değil")}</div>',a,END,'pop')
for tx,t,lf in [("namaz",38.6,60),("oruç",39.1,290),("hac",39.6,480)]: el(f'<div class="pill" style="left:{lf}px">{tx}</div>',m(B,t),END,'up')
el('<div class="h2" style="top:610px">NE YAPTIRDI?</div>',m(B,40.3),END,'pop')
# ---- altyazı parçaları (<=3 kelime) ----
CH=[]
for a,b,t in SUBS:
    ws=t.split(); g=[]; cur=[]
    for w in ws:
        if cur and (len(cur)>=3 or len(' '.join(cur+[w]))>24): g.append(cur);cur=[]
        cur.append(w)
    if cur:g.append(cur)
    L=[sum(len(w)+1 for w in x) for x in g]; tot=sum(L); c=a
    for x,l in zip(g,L):
        d=(b-a)*l/tot; CH.append([round(c,2),round(c+d,2),x]); c+=d
# ---- ham video efektleri ----
def sel(rs): return '+'.join(f"between(t,{a},{b})" for a,b in rs) or '0'
img=Image.new('RGB',(1080,1920));px=img.load()
for y in range(1920):
    for x in range(1080):
        d=min(1,((x-540)**2+(y-700)**2)**.5/1300); px[x,y]=(int(240-60*d),int(100-50*d),int(30-16*d))
img.save('ornek/cream.png')
mk=Image.new('L',(1320,1320),0);ImageDraw.Draw(mk).ellipse((0,0,1319,1319),fill=255);mk.resize((330,330),Image.LANCZOS).save('ornek/mask.png')
fc=("[0:v]split=4[a][b][c][d];[b]eq=brightness=0.0[bl];[c]hue=s=0,eq=contrast=1.1[gr];"
 f"[a][bl]overlay=enable='{sel(BLUR)}'[x1];[x1][gr]overlay=enable='{sel(GRAY)}'[x2];[x2][1:v]overlay=enable='{sel(CREAM)}'[x3];"
 "[d]crop=600:600:240:640,scale=330:330,format=rgba[f];[f][2:v]alphamerge[fa];"
 f"[x3][fa]overlay=700:400:enable='{sel(CREAM)}'[o]")
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','ornek/b177_ham_g.mp4','-loop','1','-i','ornek/cream.png','-loop','1','-i','ornek/mask.png','-filter_complex',fc,'-map','[o]','-map','0:a','-c:v','libx264','-crf','17','-preset','fast','-pix_fmt','yuv420p','-c:a','copy','-t',str(END),'ornek/b177_base.mp4'],check=True)
# ---- HTML ----
html=''.join(f'<div class="e" id="e{i}">{h}</div>' for i,(h,a,b,k,x) in enumerate(EL))+ORBH
EV=[[i,a,b,k,x] for i,(h,a,b,k,x) in enumerate(EL)]
ring=''.join(f'<div class="ring" id="ring{i}" style="left:{700-8}px;top:{400-8}px"></div>' for i in range(1))
css=open('fonts/local.css').read()+open('fonts/local2.css').read()+open('fonts/local3.css').read()+'''
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:transparent}
.e{position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:0;pointer-events:none}
.h1{position:absolute;left:60px;right:60px;top:400px;font:italic 700 84px/1.15 'Cormorant Garamond';color:#fff;text-shadow:0 4px 18px rgba(0,0,0,.45)}
.hl{background:rgba(210,78,22,.94);padding:0 14px;border-radius:6px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.h2{position:absolute;left:60px;right:60px;top:510px;font:700 118px/1 'Oswald';color:#fff;letter-spacing:-1px;text-shadow:0 6px 24px rgba(0,0,0,.5)}
.h2.big{top:640px;font-size:200px;color:#fff;text-align:center;left:0;right:0}
.ct{position:absolute;left:70px;top:400px;width:600px;line-height:1.05;color:#fff1d6}
.ci{font:italic 700 82px 'Cormorant Garamond'}.cb{font:700 100px 'Oswald';text-transform:uppercase;color:#ffc65c}
.row{position:absolute;left:70px;right:70px;height:70px;border-radius:16px;background:#fff;box-shadow:0 6px 18px rgba(120,80,10,.18);display:flex;align-items:center;gap:18px;padding:0 22px;font:500 38px 'Oswald';color:#2a160a}
.row b{font:700 24px 'Oswald';color:#c2481b;width:36px}.rk{margin-left:auto;width:42px;height:42px}
.ob{position:absolute;left:0;top:0;display:flex;align-items:center;gap:10px;padding:9px 24px 9px 14px;border-radius:40px;border:5px solid #2a160a;box-shadow:6px 6px 0 #2a160a;font:700 48px/1 'Oswald';color:#2a160a;white-space:nowrap;opacity:0}
.ob.bad{background:#ff4d5e;color:#fff;padding:9px 28px;position:absolute}.ob .ic{width:46px;height:46px;flex:none}.ob svg.xq{position:absolute;left:-2%;top:-10%;width:104%;height:120%}
.ring{position:absolute;width:346px;height:346px;border-radius:50%;border:8px solid #ffd9a0;box-shadow:0 10px 28px rgba(60,20,5,.5)}
.card{position:absolute;background:#fffaf0;border:6px solid #e8923a;border-radius:22px;padding:22px 30px 26px;box-shadow:0 14px 34px rgba(0,0,0,.35);color:#1d1208}
.card i{display:block;font:500 26px 'Oswald';font-style:normal;color:#c2481b;margin-bottom:6px}
.card p{font:700 50px/1.12 'Oswald'}
.src{position:absolute;left:150px;right:150px;top:450px;background:#fbf7ee;border-radius:26px;padding:30px 44px 34px;box-shadow:0 16px 40px rgba(0,0,0,.4);text-align:center;color:#1d1208}
.src i{font:500 30px 'Oswald';font-style:normal;color:#d9772b;letter-spacing:3px}.src h3{font:italic 700 76px 'Cormorant Garamond';margin-top:6px}.src .n{font:700 190px/1 'Oswald'}.src .n span{font:italic 700 60px 'Cormorant Garamond';margin-left:10px}
.stamp{position:absolute;left:0;right:0;top:850px;text-align:center;font:700 84px 'Oswald';color:#ff4a3d;-webkit-text-stroke:2px #5a0b06;letter-spacing:2px;text-shadow:0 6px 20px rgba(0,0,0,.5);transform:rotate(-4deg)}
.stamp.g{color:#ffc65c;font-size:60px;-webkit-text-stroke:2px #3a2503}
.pill{position:absolute;top:760px;padding:8px 34px;border-radius:40px;background:#fff;font:500 50px 'Oswald';color:#1d1208;box-shadow:0 8px 22px rgba(0,0,0,.35)}
#sub{position:absolute;left:50px;right:160px;top:1262px;text-align:center;font:500 64px/1.1 'Oswald';color:#fff;text-shadow:0 3px 14px rgba(0,0,0,.65),0 0 3px rgba(0,0,0,.5);opacity:0}
#sub b{font-weight:700;color:#ffe100}#sub s{text-decoration:none;opacity:.55}
.strike{position:absolute;height:9px;background:#ff4a3d;border-radius:5px;transform-origin:left}
'''
js='''const EV=%s,CH=%s,ORB=%s;
const cl=x=>Math.max(0,Math.min(1,x)),eo=x=>1-Math.pow(1-cl(x),3),back=x=>{x=cl(x);const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2);};
const $=id=>document.getElementById(id);let lastC=-1;
window.ready=document.fonts.ready.then(()=>{document.querySelectorAll('.ck').forEach(p=>{p.style.strokeDasharray=1;p.style.strokeDashoffset=1;});
 // sahne ve hazırlık: halka
});
const CREAM=%s;
window.setT=function(t){
 EV.forEach(([i,a,b,k,x])=>{const e=$('e'+i),inn=cl((t-a)/0.4),out=cl((b+0.25-t)/0.25);const op=(t>=a&&t<=b+0.25)?Math.min(inn*2,out):0;e.style.opacity=op;
  if(k=='up'||k=='slide'){e.style.transform=`translateY(${(1-eo(inn))*(k=='slide'?40:24)}px)`;}
  else if(k=='pop'){e.style.transform=`scale(${0.92+0.08*back(inn)}) translateY(${(1-eo(inn))*18}px)`;e.style.transformOrigin='50%% 20%%';}
  else if(k=='card'){e.style.transform=`translateY(${(1-eo(inn))*-60}px) scale(${0.85+0.15*back(inn)})`;}
  if(x!==null&&x!==undefined&&k=='slide')e.querySelectorAll('.ck').forEach(q=>q.style.strokeDashoffset=1-eo((t-x)/0.3));});
 ORB.forEach(([id,t0,t1,phi,cx,cy,rx,ry])=>{const e=$(id),inn=cl((t-t0)/0.4),out=cl((t1+0.25-t)/0.25),ang=phi+0.95*t,dp=(Math.sin(ang)+1)/2;
  e.style.opacity=(t>=t0&&t<=t1+0.25)?Math.min(inn*2,out)*(0.7+0.3*dp):0;e.style.zIndex=Math.round(dp*10);
  e.style.transform=`translate(${cx+rx*Math.cos(ang)}px,${cy+ry*Math.sin(ang)}px) translate(-50%%,-50%%) scale(${(0.72+0.28*dp)*(0.5+0.5*back(inn))})`;
  e.querySelectorAll('.xq').forEach(q=>{const xt=+q.dataset.t;q.querySelectorAll('path').forEach((p,j)=>p.style.strokeDashoffset=1-eo((t-xt-j*0.12)/0.25));});});
 const r=$('ring0');r.style.opacity=CREAM.some(c=>t>=c[0]&&t<=c[1])?1:0;
 const c=CH.findIndex(x=>t>=x[0]&&t<x[1]),sub=$('sub');
 if(c>=0){const ch=CH[c],n=ch[2].length,d=(ch[1]-ch[0])/n;if(c!==lastC||true){const act=Math.min(n-1,Math.floor((t-ch[0])/d));
  sub.innerHTML=ch[2].map((w,j)=>j==act?`<b>${w}</b>`:(j<act?w:`<s>${w}</s>`)).join(' ');lastC=c;}
  const q=cl((t-ch[0])/0.14);sub.style.opacity=Math.min(1,q*2,cl((ch[1]-t)/0.04)*2);sub.style.transform=`translateY(${(1-eo(q))*10}px) scale(${0.96+0.04*back(q)})`;}else sub.style.opacity=0;
};'''%(json.dumps(EV),json.dumps(CH,ensure_ascii=False),json.dumps(ORB),json.dumps(CREAM))
open('b177_overlay.html','w',encoding='utf-8').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{html}{ring}<div id="sub"></div><script>{js}</script></body></html>')
print('ok',END,BLUR,CREAM,GRAY)
