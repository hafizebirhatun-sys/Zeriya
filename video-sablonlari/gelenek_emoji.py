# Gelenek ve din: baş üstü, büyük ve net simge animasyonu (yazısız). Çıktı: gelenek_overlay.html
import json
from themes import DEFS,noise,torn
FONTS=open('fonts/local.css').read()+open('fonts/local2.css').read()
INK='#2a160a'; CR='#d0261c'; GO='#f7c948'; GN='#2f9a4a'
T=[(5.6,12.1,12.1,16.5),(16.5,19.3,19.3,22.4),(22.4,25.7,25.7,29.3),(29.3,32.1,32.1,36.0),(37.3,40.3,41.0,45.6)]
SRC=["NİSÂ 7","NİSÂ 4","HADİS","NAHL 58–59","SÜNNET"]
SUBS=[[5.6,12.1,"Gelenek der ki: kız evlenip gitti, tarla erkek kardeşlerinde kalsın."],[12.1,16.5,"Ayet der ki: anne babanın bıraktığından kadınlara da pay vardır."],
[16.5,19.3,"Gelenek der ki: başlık parası babaya verilir."],[19.3,22.4,"Ayet der ki: mehir kadının kendisinindir."],
[22.4,25.7,"Gelenek der ki: babası kızı verdi, iş bitti."],[25.7,29.3,"Hadis der ki: kızın izni alınmadan evlendirilmez."],
[29.3,32.1,"Gelenek der ki: inşallah oğlan olur."],[32.1,36.0,"Ayet böyle anlatır: kız doğunca yüzü kararan babayı kınar."],
[37.3,40.3,"Gelenek der ki: dul kadın bir damgadır."],[41.0,45.6,"Sünnette ise: Peygamber Efendimiz'in evlendiği ilk kadın, dul bir kadındı."]]
# (emojiler, boyut) soldaki gelenek / sağdaki ayet
G=[("👨‍🌾🌾",120),("💰➡️👴",84),("🤝👧❓",76),("👦➡️🎉",84),("👩🚫",130)]
O=[("👩‍🌾🌾👨‍🌾",78),("💰➡️👰",84),("👧💬✅",76),("👧➡️😡",84),("💍❤️",130)]
D=340
def badge(side,n):
    left,sz=(G[n] if side=='g' else O[n])
    x=36 if side=='g' else 1080-36-D
    bg='#e4d9c3' if side=='g' else GO
    fil='grayscale(.85);opacity:.9' if side=='g' else 'none'
    extra=''
    if side=='g':
        extra=f'<svg class="xs" width="{D}" height="{D}" viewBox="0 0 200 200" style="position:absolute;left:0;top:0"><g filter="url(#rough)"><path pathLength="1" class="xp" d="M26 26 L174 174" stroke="{CR}" stroke-width="11" stroke-linecap="round" fill="none"/><path pathLength="1" class="xp" d="M174 26 L26 174" stroke="{CR}" stroke-width="11" stroke-linecap="round" fill="none"/></g></svg>'
    else:
        extra=f'<div style="position:absolute;right:-6px;top:-6px;width:84px;height:84px;border-radius:50%;background:{GN};border:6px solid {INK};display:flex;align-items:center;justify-content:center"><svg width="52" height="52" viewBox="0 0 52 52"><path d="M10 28 L22 40 L44 12" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div><div class="t b" style="position:absolute;left:0;right:0;bottom:-34px;text-align:center"><span style="display:inline-block;background:{CR};color:#fff3da;font:700 32px \'EB Garamond\';letter-spacing:4px;padding:3px 20px;border-radius:8px;border:3px solid {INK}">{SRC[n]}</span></div>'
    return f'<div class="a" id="{side}{n}" style="left:{x}px;top:150px"><div style="position:relative;width:{D}px;height:{D}px;border-radius:50%;background:{bg};border:9px solid {INK};display:flex;align-items:center;justify-content:center;overflow:visible"><div style="font-size:{sz}px;line-height:1;letter-spacing:-6px;white-space:nowrap;filter:{fil}">{left}</div>{extra}</div></div>'
petals=''.join(f'<ellipse cx="50" cy="26" rx="12" ry="24" fill="#fff" stroke="#e3dcc0" stroke-width="2" transform="rotate({a} 50 50)"/>' for a in range(0,360,45))
DAISY='<svg class="daisy" style="@" width="100" height="100" viewBox="0 0 100 100">'+petals+'<circle cx="50" cy="50" r="13" fill="#f2c430" stroke="#d99a10" stroke-width="2"/></svg>'
els=''.join(badge('g',n)+badge('o',n) for n in range(5))
els+=f'''<div class="a" id="mid" style="left:440px;top:262px"><svg width="200" height="120" viewBox="0 0 200 120"><path d="M20 60 H168 M132 24 L170 60 L132 96" stroke="#fff3da" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round" filter="url(#rough)"/></svg></div>
<div class="a" id="title" style="left:90px;width:900px;top:330px"><div class="pr" style="padding:24px 34px;text-align:center;transform:rotate(-1deg)"><div class="t b" style="font-size:58px;line-height:1.1;color:#fff3da">Dinden sandığın şeylerin <span style="color:#ffd35a">kaçı</span> gerçekten dinden?</div></div></div>
<div class="a" id="cnt" style="left:50px;top:62px"><div class="pr t b" id="cntv" style="padding:12px 24px;font-size:52px;line-height:1;color:#fff3da;transform:rotate(-2deg)">1<span style="font-size:30px;opacity:.7"> / 13</span></div></div><div id="sub"><div id="strip"><span id="subt"></span></div><div class="tape"></div>{DAISY.replace('@','left:-16px;bottom:-34px')}{DAISY.replace('@','right:-14px;top:-40px')}</div>'''
css=FONTS+f'''*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;background:transparent}}
.pr{{background:{noise(.12)},#b3231b;box-shadow:inset 0 0 40px rgba(60,0,0,.5);clip-path:{torn()}}}
.a{{position:absolute;opacity:0;will-change:transform,opacity;filter:drop-shadow(0 10px 14px rgba(0,0,0,.55))}} .t{{font-family:'EB Garamond',serif}} .b{{font-weight:700}}
#sub{{position:absolute;left:0;right:0;top:1400px;opacity:0;filter:drop-shadow(0 8px 12px rgba(0,0,0,.4))}}
#strip{{background:{noise(.10)},#ecebdb;clip-path:{torn()};padding:26px 70px 32px;text-align:center;font:700 58px/1.05 'Baloo 2';color:#b02d8a;-webkit-text-stroke:8px #fff;paint-order:stroke fill;text-shadow:0 3px 0 rgba(0,0,0,.12);min-height:130px;display:flex;align-items:center;justify-content:center}}
.tape{{position:absolute;left:46px;top:-18px;width:150px;height:38px;background:#99a952;transform:rotate(-7deg);clip-path:polygon(0 8%,4% 0,8% 10%,100% 0,96% 100%,92% 90%,88% 100%,0 92%)}}
.daisy{{position:absolute}}'''
js='''const T=%s,SUBS=%s,END=46.9;
window.ready=document.fonts.ready.then(()=>{document.querySelectorAll('.xp').forEach(p=>{p.style.strokeDasharray=1;p.style.strokeDashoffset=1;});});
const cl=x=>Math.max(0,Math.min(1,x)),eo=x=>1-Math.pow(1-cl(x),3),back=x=>{x=cl(x);const c=1.8;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2);};
const $=id=>document.getElementById(id);
window.setT=function(t){
 const ti=$('title'); ti.style.opacity=Math.min(cl((t-0.4)/0.5),cl((5.3-t)/0.4)); ti.style.transform=`scale(${0.9+0.1*back((t-0.4)/0.5)})`;
 let idx=0;
 T.forEach((it,n)=>{
  const g=$('g'+n),o=$('o'+n),[gs,ge,os,oe]=it,end=oe+0.5;
  const gin=cl((t-gs)/0.45), out=cl((end-t)/0.4), mv=eo((t-os)/0.5);
  g.style.opacity=(t>=gs-0.05&&t<=end)?Math.min(gin,out)*(1-0.2*mv):0;
  g.style.transform=`scale(${(0.7+0.3*back(gin))*(1-0.1*mv)}) rotate(${(1-eo(gin))*-12}deg)`;
  g.querySelectorAll('.xp').forEach((p,i)=>p.style.strokeDashoffset=1-eo((t-os-0.15-i*0.15)/0.3));
  const oin=cl((t-os)/0.45);
  o.style.opacity=(t>=os&&t<=end)?Math.min(oin,out):0;
  o.style.transform=`scale(${0.6+0.4*back(oin)}) rotate(${(1-eo(oin))*10}deg)`;
  if(t>=gs-0.2)idx=n+1;
 });
 const mid=$('mid'); let m=0; T.forEach(it=>{if(t>=it[2]&&t<=it[3]+0.5)m=Math.max(m,Math.min(cl((t-it[2])/0.3),cl((it[3]+0.5-t)/0.3)));}); mid.style.opacity=m;
 const c=$('cnt'); c.style.opacity=idx>0?Math.min(1,cl((t-(T[Math.max(0,idx-1)][0]-0.2))/0.3)*cl((END-t)/0.5)):0;
 $('cntv').firstChild.nodeValue=String(Math.max(idx,1));
 const s=SUBS.find(x=>t>=x[0]&&t<=x[1]); const sub=$('sub');
 if(s){$('subt').textContent=s[2]; sub.style.opacity=Math.min(1,cl((t-s[0])/0.08)*3,cl((s[1]-t)/0.1)*3); sub.style.transform=`translateY(${(1-eo((t-s[0])/0.25))*24}px)`;} else sub.style.opacity=0;
};'''%(json.dumps(T),json.dumps(SUBS,ensure_ascii=False))
open('gelenek_overlay.html','w',encoding='utf-8').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{DEFS}{els}<script>{js}</script></body></html>')
print('ok')
