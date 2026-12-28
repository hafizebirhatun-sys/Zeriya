# Gelenek ve din: baş üstünde yazısız şekil animasyonu (altyazı altta). Çıktı: gelenek_overlay.html
import json
from themes import DEFS
FONTS=open('fonts/local.css').read()+open('fonts/local2.css').read()
INK='#2a160a'; GR='#9a8b78'; CR='#d0261c'; GO='#f7c948'; DK='#3b2a1c'; GN='#3f8f4a'
# (gelenek başl., gelenek bit., öteki başl., öteki bit.)
T=[(5.6,12.1,12.1,16.5),(16.5,19.3,19.3,22.4),(22.4,25.7,25.7,29.3),(29.3,32.1,32.1,36.0),(37.3,40.3,41.0,45.6)]
SRC=["NİSÂ 7","NİSÂ 4","HADİS","NAHL 58–59","SÜNNET"]
SUBS=[[5.6,12.1,"Gelenek der ki: kız evlenip gitti, tarla erkek kardeşlerinde kalsın."],[12.1,16.5,"Ayet der ki: anne babanın bıraktığından kadınlara da pay vardır."],
[16.5,19.3,"Gelenek der ki: başlık parası babaya verilir."],[19.3,22.4,"Ayet der ki: mehir kadının kendisinindir."],
[22.4,25.7,"Gelenek der ki: babası kızı verdi, iş bitti."],[25.7,29.3,"Hadis der ki: kızın izni alınmadan evlendirilmez."],
[29.3,32.1,"Gelenek der ki: inşallah oğlan olur."],[32.1,36.0,"Ayet böyle anlatır: kız doğunca yüzü kararan babayı kınar."],
[37.3,40.3,"Gelenek der ki: dul kadın bir damgadır."],[41.0,45.6,"Sünnette ise: Peygamber Efendimiz'in evlendiği ilk kadın, dul bir kadındı."]]
def man(x,y,s=1,c=GR): return f'<g transform="translate({x} {y}) scale({s})" fill="{c}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"><circle cx="0" cy="-34" r="16"/><path d="M-26 40 L-26 -4 Q0 -14 26 -4 L26 40 Z"/></g>'
def woman(x,y,s=1,c=GR): return f'<g transform="translate({x} {y}) scale({s})" fill="{c}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"><circle cx="0" cy="-34" r="16"/><path d="M0 -12 Q-30 -6 -34 44 L34 44 Q30 -6 0 -12 Z"/></g>'
ICON={}
# 1: tarla / pay dilimi
ICON['g0']=f'<rect x="28" y="62" width="144" height="84" rx="6" fill="#7e8a5a" stroke="{INK}" stroke-width="6"/><path d="M34 86 H166 M34 106 H166 M34 126 H166" stroke="#4c5733" stroke-width="5" fill="none"/>'+man(100,70,.55,DK)
ICON['o0']=f'<circle cx="100" cy="100" r="70" fill="{DK}" stroke="{INK}" stroke-width="6"/><path d="M100 100 L100 30 A70 70 0 0 1 160.6 135 Z" fill="{CR}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'+woman(138,86,.42,'#fff3da')
# 2: para babaya / kadına
coin=f'<circle cx="100" cy="46" r="26" fill="{GO}" stroke="{INK}" stroke-width="6"/><circle cx="100" cy="46" r="14" fill="none" stroke="{INK}" stroke-width="4"/><path d="M100 80 V108 M88 98 L100 110 L112 98" stroke="{INK}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
ICON['g1']=coin+man(100,152,.9,GR)
ICON['o1']=coin+woman(100,152,.9,CR)
# 3: verildi / onay balonu
ICON['g2']=woman(66,118,1.1,GR)+f'<path d="M98 120 H138 M126 106 L140 120 L126 134" stroke="{INK}" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/><rect x="146" y="70" width="30" height="80" rx="6" fill="{DK}" stroke="{INK}" stroke-width="5"/><circle cx="168" cy="112" r="3" fill="{GO}"/>'
ICON['o2']=f'<path d="M30 60 Q30 40 50 40 H150 Q170 40 170 60 V112 Q170 132 150 132 H96 L64 164 L70 132 H50 Q30 132 30 112 Z" fill="#fff3da" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/><path d="M62 88 L90 114 L142 62" stroke="{GN}" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
# 4: oğlan kutlaması / kararan yüz
stars=''.join(f'<path d="M{x} {y} l4 10 l10 1 l-8 7 l3 10 l-9 -6 l-9 6 l3 -10 l-8 -7 l10 -1 z" fill="{GO}" stroke="{INK}" stroke-width="3" transform="scale(.9) translate({x*0.12} {y*0.12})"/>' for x,y in [(26,40),(150,36),(160,110)])
ICON['g3']=man(100,128,1.2,GR)+f'<path d="M80 70 l5 -14 l8 8 l7 -16 l7 16 l8 -8 l5 14 z" fill="{GO}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'+stars
ICON['o3']=f'<circle cx="100" cy="106" r="64" fill="{DK}" stroke="{INK}" stroke-width="6"/><circle cx="78" cy="96" r="7" fill="#fff3da"/><circle cx="122" cy="96" r="7" fill="#fff3da"/><path d="M72 138 Q100 112 128 138" stroke="#fff3da" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M62 70 L90 82 M138 70 L110 82" stroke="#fff3da" stroke-width="6" stroke-linecap="round"/><path d="M52 26 Q40 8 62 8 Q70 -6 92 6 Q112 -4 124 14 Q148 14 146 32 Q150 46 126 46 H64 Q42 46 52 26 Z" fill="{GR}" stroke="{INK}" stroke-width="5" transform="translate(0 4)"/>'
# 5: damgalı kadın / kalp ve yüzük
ICON['g4']=woman(100,120,1.3,GR)+f'<g transform="rotate(-12 100 100)"><rect x="52" y="70" width="96" height="60" fill="none" stroke="{CR}" stroke-width="9" rx="6"/><path d="M66 100 H134" stroke="{CR}" stroke-width="9"/></g>'
ICON['o4']=f'<path d="M100 150 C20 96 44 40 100 74 C156 40 180 96 100 150 Z" fill="{CR}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/><circle cx="142" cy="132" r="26" fill="none" stroke="{GO}" stroke-width="12"/><path d="M142 100 l-10 -12 h20 z" fill="#fff3da" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
els=''
for n in range(5):
    els+=f'''<div class="a" id="g{n}" style="left:80px;top:210px"><svg width="270" height="270" viewBox="0 0 200 200" style="overflow:visible"><circle cx="100" cy="100" r="104" fill="#e4d9c3" stroke="{INK}" stroke-width="6"/><g filter="url(#rough)">{ICON['g%d'%n]}</g>
<g class="x" filter="url(#rough)"><path pathLength="1" class="xs" d="M30 30 L170 170" stroke="{CR}" stroke-width="16" stroke-linecap="round" fill="none"/><path pathLength="1" class="xs" d="M170 30 L30 170" stroke="{CR}" stroke-width="16" stroke-linecap="round" fill="none"/></g></svg></div>
<div class="a" id="o{n}" style="left:730px;top:210px"><svg width="270" height="270" viewBox="0 0 200 200" style="overflow:visible"><circle cx="100" cy="100" r="104" fill="{GO}" stroke="{INK}" stroke-width="6"/><g filter="url(#rough)">{ICON['o%d'%n]}</g>
<circle cx="172" cy="30" r="30" fill="{GN}" stroke="{INK}" stroke-width="5"/><path d="M158 30 L170 42 L190 18" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div class="t b" style="position:absolute;left:0;right:0;top:270px;text-align:center"><span style="display:inline-block;background:{CR};color:#fff3da;font:700 30px 'EB Garamond';letter-spacing:4px;padding:2px 18px;border-radius:8px">{SRC[n]}</span></div></div>'''
els+=f'''<div class="a" id="mid" style="left:440px;top:290px"><svg width="200" height="110" viewBox="0 0 200 110"><path d="M20 55 H170 M138 22 L172 55 L138 88" stroke="#fff3da" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round" filter="url(#rough)"/></svg></div>
<div class="a" id="title" style="left:90px;width:900px;top:330px"><div class="pr" style="padding:24px 34px;text-align:center;transform:rotate(-1deg)"><div class="t b" style="font-size:58px;line-height:1.1;color:#fff3da">Dinden sandığın şeylerin <span style="color:#ffd35a">kaçı</span> gerçekten dinden?</div></div></div>
<div class="a" id="cnt" style="left:50px;top:70px"><div class="pr t b" id="cntv" style="padding:14px 26px;font-size:56px;line-height:1;color:#fff3da;transform:rotate(-2deg)">1<span style="font-size:32px;opacity:.7"> / 13</span></div></div><div id="sub"></div>'''
from themes import noise,blotch,torn
css=FONTS+f'''*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;background:transparent}}
.pr{{background:{noise(.12)},#b3231b;box-shadow:inset 0 0 40px rgba(60,0,0,.5);clip-path:{torn()}}}
.a{{position:absolute;opacity:0;will-change:transform,opacity;filter:drop-shadow(0 10px 14px rgba(0,0,0,.5))}} .t{{font-family:'EB Garamond',serif}} .b{{font-weight:700}}
#sub{{position:absolute;left:50px;right:50px;top:1560px;text-align:center;font:700 54px/1.25 'EB Garamond';color:#fff8ec;text-shadow:0 3px 0 rgba(0,0,0,.65),0 0 22px rgba(0,0,0,.75);opacity:0}}
#sub span{{background:rgba(20,10,5,.7);padding:6px 18px;border-radius:14px;box-decoration-break:clone;-webkit-box-decoration-break:clone}}'''
js='''const T=%s,SUBS=%s,END=46.9;
window.ready=document.fonts.ready.then(()=>{document.querySelectorAll('.xs').forEach(p=>{p.style.strokeDasharray=1;p.style.strokeDashoffset=1;});});
const cl=x=>Math.max(0,Math.min(1,x)),eo=x=>1-Math.pow(1-cl(x),3),back=x=>{x=cl(x);const c=1.8;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2);};
const $=id=>document.getElementById(id);
window.setT=function(t){
 const ti=$('title'); ti.style.opacity=Math.min(cl((t-0.4)/0.5),cl((5.3-t)/0.4)); ti.style.transform=`scale(${0.9+0.1*back((t-0.4)/0.5)})`;
 let idx=0;
 T.forEach((it,n)=>{
  const g=$('g'+n),o=$('o'+n),[gs,ge,os,oe]=it,end=oe+0.5;
  const gin=cl((t-gs)/0.45), out=cl((end-t)/0.4), mv=eo((t-os)/0.5);
  const active=t>=gs-0.05&&t<=end;
  g.style.opacity=active?Math.min(gin,out)*(1-0.35*mv):0;
  g.style.transform=`scale(${(0.7+0.3*back(gin))*(1-0.12*mv)}) rotate(${(1-eo(gin))*-12}deg)`;
  g.querySelectorAll('.xs').forEach((p,i)=>p.style.strokeDashoffset=1-eo((t-os-0.15-i*0.15)/0.3));
  const oin=cl((t-os)/0.45);
  o.style.opacity=(t>=os&&t<=end)?Math.min(oin,out):0;
  o.style.transform=`scale(${0.6+0.4*back(oin)}) rotate(${(1-eo(oin))*10}deg)`;
  if(t>=gs-0.2)idx=n+1;
 });
 const mid=$('mid'); let m=0; T.forEach(it=>{if(t>=it[2]&&t<=it[3]+0.5)m=Math.max(m,Math.min(cl((t-it[2])/0.3),cl((it[3]+0.5-t)/0.3)));}); mid.style.opacity=m;
 const c=$('cnt'); c.style.opacity=idx>0?Math.min(1,cl((t-(T[Math.max(0,idx-1)][0]-0.2))/0.3)*cl((END-t)/0.5)):0;
 $('cntv').firstChild.nodeValue=String(Math.max(idx,1));
 const s=SUBS.find(x=>t>=x[0]&&t<=x[1]); const sub=$('sub');
 if(s){sub.innerHTML='<span>'+s[2]+'</span>'; sub.style.opacity=Math.min(cl((t-s[0])/0.2),cl((s[1]-t)/0.2));} else sub.style.opacity=0;
};'''%(json.dumps(T),json.dumps(SUBS,ensure_ascii=False))
open('gelenek_overlay.html','w',encoding='utf-8').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{DEFS}{els}<script>{js}</script></body></html>')
print('ok')
