# Bakara 177 videosu: emojisiz, kelime kartı + çizilen tik/çarpı animasyonu + kelime kelime vurgulu altyazı.
# Önce bakara177.py (ham video + timing), sonra bu dosya -> b177c_overlay.html
import json,re
from themes import DEFS
T=json.load(open('b177_timing.json')); MP=T['MP']; SUBS=T['SUBS']; END=T['END']
def M(k,t):
    for kk,a,b,p in MP:
        if kk==k and a<=t<=b: return p+t-a
    for kk,a,b,p in MP:
        if kk==k and t<a: return p
    last=[p+b-a for kk,a,b,p in MP if kk==k and b<t]
    return last[-1] if last else END
# grup: (klip, bas, bit, [(metin, tür, zaman, çarpı_zamanı|None)], büyük_mü)
G=[('9691',4.5,9.2,[("DİNDARLIĞI",'gold',4.75,None),("YANLIŞ",'bad',5.35,None),("BİLİYORUZ",'gold',5.95,None)],True),
('9691',9.5,17.9,[("DİNDAR SANILAN ŞEYLER",'gold',9.4,None),("KAPALI",'ok',9.5,None),("NAMAZ",'ok',10.4,None),("SAKAL",'ok',11.6,None),("HATİM",'ok',13.2,None),("SOSYAL MEDYA",'ok',14.2,None)],False),
('9691',18.1,23.4,[("BORCUNU ÖDEMİYOR",'bad',19.6,None),("SÖZÜNÜ TUTMUYOR",'bad',21.9,None)],False),
('9691',23.5,27.2,[("DİNDAR?",'gold',24.0,None),("HAYIR",'bad',26.2,None)],True),
('9696',4.4,10.2,[("BAKARA 177",'gold',5.3,None)],True),
('9696',10.4,20.9,[("KIBLE TARTIŞMASI",'plain',11.9,None),("DOĞU",'plain',18.3,20.0),("BATI",'plain',19.0,20.25)],False),
('9696',21.0,28.9,[("GERÇEK DİNDARLIK",'gold',21.0,None),("AHİRET",'ok',23.0,None),("KİTAP",'ok',23.7,None),("PEYGAMBERLER",'ok',24.4,None),("YETİM",'ok',25.7,None),("YOKSUL",'ok',26.2,None),("YOLCU",'ok',26.7,None),("İSTEYEN",'ok',27.7,None)],False),
('9696',29.0,36.0,[("NAMAZ",'ok',32.1,None),("+",'plain',32.8,None),("YETİM",'ok',33.1,None)],True),
('9696',36.3,42.9,[("ŞEKİL",'bad',36.7,37.3),("NAMAZ",'ok',38.6,None),("ORUÇ",'ok',39.1,None),("HAC",'ok',39.6,None),("NE YAPTIRDI?",'gold',40.4,None)],False)]
GR=[];html='';ci=0
for gi,(k,a,b,chips,big) in enumerate(G):
    ch=[]
    for tx,kind,t,x in chips:
        ch.append([f'c{ci}',round(M(k,t),2),round(M(k,x),2) if x else None]);
        ic=''
        if kind=='ok': ic='<svg class="ic" viewBox="0 0 60 60"><circle cx="30" cy="30" r="27" fill="#2a160a" stroke="#2a160a" stroke-width="5"/><path class="ck" pathLength="1" d="M16 31 L26 41 L45 18" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        if kind=='bad': ic='<svg class="ic" viewBox="0 0 60 60"><circle cx="30" cy="30" r="27" fill="#2a160a" stroke="#2a160a" stroke-width="5"/><path class="ck" pathLength="1" d="M19 19 L41 41 M41 19 L19 41" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round"/></svg>'
        xs='<svg class="xs" viewBox="0 0 100 100" preserveAspectRatio="none"><path class="xp" pathLength="1" d="M4 8 L96 92" stroke="#ff1744" stroke-width="8" stroke-linecap="round" fill="none"/><path class="xp" pathLength="1" d="M96 8 L4 92" stroke="#ff1744" stroke-width="8" stroke-linecap="round" fill="none"/></svg>' if x else ''
        html+=f'<div class="chip {kind}{" big" if big else ""}" id="c{ci}">{ic}<span>{tx}</span>{xs}</div>'
        ci+=1
    GR.append([round(M(k,a),2),round(M(k,b),2),ch,big])
    html=html.replace(f'<div class="chip',f'<div class="chip',1)
# grupları saran div'ler
out='';idx=0
for gi,(k,a,b,chips,big) in enumerate(G):
    n=len(chips); inner=''.join(re.findall(r'<div class="chip.*?</div>(?=<div class="chip|$)',html[html.find(f'id="c{idx}"')-len('<div class="chip gold" ')+0:],flags=re.S)[:0])
    idx+=n
# daha basit: grupları ayrı ayrı kur
html='';ci=0
for gi,(k,a,b,chips,big) in enumerate(G):
    inner=''
    for tx,kind,t,x in chips:
        ic=''
        if kind=='ok': ic='<svg class="ic" viewBox="0 0 60 60"><circle cx="30" cy="30" r="27" fill="#2a160a" stroke="#2a160a" stroke-width="5"/><path class="ck" pathLength="1" d="M16 31 L26 41 L45 18" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        if kind=='bad': ic='<svg class="ic" viewBox="0 0 60 60"><circle cx="30" cy="30" r="27" fill="#2a160a" stroke="#2a160a" stroke-width="5"/><path class="ck" pathLength="1" d="M19 19 L41 41 M41 19 L19 41" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round"/></svg>'
        xs='<svg class="xs" viewBox="0 0 100 100" preserveAspectRatio="none"><path class="xp" pathLength="1" d="M4 8 L96 92" stroke="#ff1744" stroke-width="8" stroke-linecap="round" fill="none"/><path class="xp" pathLength="1" d="M96 8 L4 92" stroke="#ff1744" stroke-width="8" stroke-linecap="round" fill="none"/></svg>' if x else ''
        inner+=f'<div class="chip {kind}{" big" if big else ""}" id="c{ci}">{ic}<span>{tx}</span>{xs}</div>'+('<div style="flex-basis:100%;height:0;margin-top:-22px"></div>' if tx in ("DİNDAR SANILAN ŞEYLER","GERÇEK DİNDARLIK") else ''); ci+=1
    html+=f'<div class="grp" id="g{gi}">{inner}</div>'
# altyazı: kelime başına zaman (harf uzunluğuna göre)
SW=[]
for a,b,t in SUBS:
    ws=t.split(); L=[len(w)+1 for w in ws]; tot=sum(L); c=a; tt=[]
    for w,l in zip(ws,L): tt.append([w,round(c,2)]); c+=(b-a)*l/tot
    SW.append([a,b,tt])
css=open('fonts/local.css').read()+open('fonts/local2.css').read()+'''
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:transparent}
.grp{position:absolute;left:40px;width:1000px;top:400px;display:flex;flex-wrap:wrap;justify-content:center;gap:22px 20px;opacity:0}
.chip{position:relative;display:flex;align-items:center;gap:14px;padding:12px 30px 12px 22px;border-radius:22px;border:6px solid #2a160a;background:#fff3da;box-shadow:9px 9px 0 #2a160a;font:800 54px/1 'Baloo 2';color:#2a160a;opacity:0;white-space:nowrap}
.chip.ok{background:#35e06f}.chip.ok:nth-of-type(5n+2){background:#4dd8ff}.chip.ok:nth-of-type(5n+3){background:#ff7ad9}.chip.ok:nth-of-type(5n+4){background:#ffb020}.chip.ok:nth-of-type(5n+5){background:#b388ff}.chip.bad{background:#ff4d5e}.chip.bad span{color:#fff}.chip.gold{background:#ffe100}.chip.plain{background:#6fe3ff}
.chip.big{font-size:96px;padding:16px 44px;border-radius:30px;box-shadow:12px 12px 0 #2a160a}
.chip.plain:not(.big){padding:12px 30px}
.ic{width:56px;height:56px;flex:none}.big .ic{width:84px;height:84px}
.xs{position:absolute;left:-4%;top:-8%;width:108%;height:116%;pointer-events:none}
#sub{position:absolute;left:40px;right:150px;top:1285px;text-align:center;font:800 62px/1.12 'Baloo 2';color:#fff;-webkit-text-stroke:12px #1a0f08;paint-order:stroke fill;opacity:0;filter:drop-shadow(0 6px 8px rgba(0,0,0,.5))}
#sub .w{display:inline-block;margin:0 .26em;transition:none}
#g0 .chip.big{font-size:84px;padding:14px 32px;gap:12px}#g0 .ic{width:72px;height:72px}
'''
js='''const GR=%s,SW=%s;
window.ready=document.fonts.ready.then(()=>{document.querySelectorAll('.ck,.xp').forEach(p=>{p.style.strokeDasharray=1;p.style.strokeDashoffset=1;});});
const cl=x=>Math.max(0,Math.min(1,x)),eo=x=>1-Math.pow(1-cl(x),3),back=x=>{x=cl(x);const c=2.0;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2);};
const $=id=>document.getElementById(id);
let lastSub=-1;
window.setT=function(t){
 GR.forEach((g,i)=>{const [a,b,chips]=g,el=$('g'+i);const end=b+0.3;el.style.opacity=(t>=a-0.05&&t<=end)?Math.min(1,cl((end-t)/0.3)*2):0;
  chips.forEach(([id,ct,xt])=>{const c=$(id),p=cl((t-ct)/0.4);c.style.opacity=t>=ct?1:0;
   c.style.transform=`scale(${0.4+0.6*back(p)}) rotate(${(1-eo(p))*-6}deg)`;
   c.querySelectorAll('.ck').forEach(q=>q.style.strokeDashoffset=1-eo((t-ct-0.15)/0.3));
   if(xt!==null)c.querySelectorAll('.xp').forEach((q,j)=>q.style.strokeDashoffset=1-eo((t-xt-j*0.12)/0.25));});});
 const s=SW.find(x=>t>=x[0]&&t<=x[1]),sub=$('sub');
 if(s){const key=SW.indexOf(s);if(key!==lastSub){sub.innerHTML=s[2].map((w,j)=>`<span class="w" id="w${j}">${w[0]}</span>`).join(' ');lastSub=key;}
  s[2].forEach((w,j)=>{const e=$('w'+j),nx=j+1<s[2].length?s[2][j+1][1]:s[1];const act=t>=w[1]&&t<nx,done=t>=nx;
   e.style.color=act?'#ffe100':'#fff';const q=cl((t-w[1])/0.18);e.style.transform=act?`scale(${1+0.16*back(q)}) translateY(${-4*back(q)}px)`:'scale(1)';e.style.opacity=(t>=w[1]-0.0)?1:0.55;});
  sub.style.opacity=Math.min(1,cl((t-s[0])/0.1)*3,cl((s[1]-t)/0.1)*3);} else {sub.style.opacity=0;lastSub=-1;}
};'''%(json.dumps(GR,ensure_ascii=False),json.dumps(SW,ensure_ascii=False))
open('b177c_overlay.html','w',encoding='utf-8').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{DEFS}{html}<div id="sub"></div><script>{js}</script></body></html>')
print('ok',END)
