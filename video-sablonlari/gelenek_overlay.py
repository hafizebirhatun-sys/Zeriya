# "Gelenek böyle der, din böyle der" - çekilen videonun üstüne binen animasyon (baş üstü bandı).
import json,sys
from themes import noise,blotch,torn,DEFS
FONTS=open('fonts/local.css').read()+open('fonts/local2.css').read()
INK='#3b2616';ACC='#8e2b1c'
# (gelenek başlangıç, gelenek bitiş, öteki başlangıç, öteki bitiş, gelenek metni, etiket, öteki metni, altyazı1, altyazı2)
ITEMS=[
 (5.6,12.1,12.1,16.5,"tarla kardeşinde kalsın","AYET · NİSÂ 7","kadınlara da pay vardır","Gelenek der ki: kız evlenip gitti, tarla erkek kardeşlerinde kalsın.","Ayet der ki: anne babanın bıraktığından kadınlara da pay vardır."),
 (16.5,19.3,19.3,22.4,"başlık parası babaya verilir","AYET · NİSÂ 4","mehir kadının kendisinindir","Gelenek der ki: başlık parası babaya verilir.","Ayet der ki: mehir kadının kendisinindir."),
 (22.4,25.7,25.7,29.3,"babası verdi, iş bitti","HADİS","kızın izni alınmadan evlendirilmez","Gelenek der ki: babası kızı verdi, iş bitti.","Hadis der ki: kızın izni alınmadan evlendirilmez."),
 (29.3,32.1,32.1,36.0,"inşallah oğlan olur","AYET · NAHL 58–59","kız doğunca yüzü kararan babayı kınar","Gelenek der ki: inşallah oğlan olur.","Ayet böyle anlatır: kız doğunca yüzü kararan babayı kınar."),
 (37.3,40.3,41.0,45.6,"dul kadın bir damgadır","SÜNNET","Peygamberimizin evlendiği ilk kadın dul bir kadındı","Gelenek der ki: dul kadın bir damgadır.","Sünnette ise: Peygamber Efendimiz'in evlendiği ilk kadın, dul bir kadındı."),
]
TOTAL=13; END=46.9
css=FONTS+f'''
.pp{{background:{noise()},{blotch()},#f3e2b4;box-shadow:inset 0 0 50px rgba(110,70,30,.5);clip-path:{torn()}}}
.pg{{background:{noise(.12)},#4a3626;box-shadow:inset 0 0 40px rgba(0,0,0,.45);clip-path:{torn()};border-bottom:0}}
.pa{{background:{noise(.14)},#f7d46a;box-shadow:inset 0 0 40px rgba(150,90,10,.45);clip-path:{torn()}}}
.pr{{background:{noise(.12)},#b3231b;box-shadow:inset 0 0 40px rgba(60,0,0,.5);clip-path:{torn()}}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;background:transparent}}
.a{{position:absolute;opacity:0;will-change:transform,opacity}} .t{{font-family:'EB Garamond',serif;color:{INK}}} .b{{font-weight:700}} .i{{font-style:italic;font-weight:500}} .acc{{color:{ACC}}}
.p{{filter:drop-shadow(0 10px 16px rgba(0,0,0,.5))}}
.tag{{left:110px;width:860px}}
#sub{{position:absolute;left:50px;right:50px;top:1560px;text-align:center;font:700 54px/1.25 'EB Garamond';color:#fff8ec;text-shadow:0 3px 0 rgba(0,0,0,.65),0 0 22px rgba(0,0,0,.75);opacity:0}}
#sub span{{background:rgba(20,10,5,.7);padding:6px 18px;border-radius:14px;box-decoration-break:clone;-webkit-box-decoration-break:clone}}
'''
els=''
for n,it in enumerate(ITEMS):
    els+=f'''<div class="a tag p" id="g{n}"><div class="t pg" style="padding:20px 30px;transform:rotate(-1.5deg);color:#f7ead0"><div class="b" style="font-size:28px;letter-spacing:5px;color:#ffb199">GELENEK</div><div class="i" style="font-size:48px;line-height:1.1;color:#f7ead0"><span style="position:relative;display:inline-block">{it[4]}<i class="strike" style="position:absolute;left:-6px;right:-6px;top:55%;height:7px;border-radius:4px;background:#ff5a47;transform:rotate(-1.2deg) scaleX(0);transform-origin:left"></i></span></div></div></div>
<div class="a tag p" id="o{n}"><div class="t pa" style="padding:20px 30px;transform:rotate(1.2deg)"><div class="b" style="display:inline-block;font-size:28px;letter-spacing:4px;color:#fff3da;background:#a3201a;padding:2px 16px;border-radius:6px">{it[5]}</div><div class="b" style="font-size:52px;line-height:1.1;margin-top:6px;color:#2a160a">{it[6]}</div></div></div>'''
els+=f'''<div class="a p" id="title" style="left:90px;width:900px"><div class="t pr" style="padding:24px 34px;text-align:center;transform:rotate(-1deg)"><div class="b" style="font-size:58px;line-height:1.1;color:#fff3da">Dinden sandığın şeylerin <span style="color:#ffd35a">kaçı</span> gerçekten dinden?</div></div></div>
<div class="a p" id="cnt" style="left:50px;top:70px"><div class="t b pr" id="cntv" style="padding:14px 26px;font-size:56px;line-height:1;color:#fff3da;transform:rotate(-2deg)">1<span style="font-size:32px;opacity:.7"> / {TOTAL}</span></div></div>
<div id="sub"></div>'''
SUBS=[]
for it in ITEMS:
    SUBS.append([it[0],it[1],it[7]]); SUBS.append([it[2],it[3],it[8]])
js='''const ITEMS=%s,SUBS=%s,TOTAL=%d,END=%s;
window.ready=document.fonts.ready.then(()=>{});
const cl=x=>Math.max(0,Math.min(1,x)),eo=x=>1-Math.pow(1-cl(x),3),back=x=>{x=cl(x);const c=1.6;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2);};
const $=id=>document.getElementById(id);
window.setT=function(t){
 // başlık
 const ti=$('title'); let k=Math.min(cl((t-0.4)/0.5),cl((5.3-t)/0.4)); ti.style.opacity=k; ti.style.top='330px'; ti.style.transform=`scale(${0.9+0.1*back((t-0.4)/0.5)})`;
 ITEMS.forEach((it,n)=>{
  const g=$('g'+n),o=$('o'+n),st=g.querySelector('.strike');
  const gs=it[0],os=it[2],oe=it[3]+0.5;
  // gelenek etiketi: gelenek bölümünde ortada, öteki başlayınca yukarı kayıp küçülür
  const gin=cl((t-gs)/0.45), gout=cl((oe-t)/0.4);
  const mv=eo((t-os)/0.5);  // 0->1
  g.style.opacity=(t<gs||t>oe)?0:Math.min(gin,gout);
  const y=340-190*mv, sc=1-0.28*mv;
  g.style.top=y+'px'; g.style.transform=`translateY(${(1-eo(gin))*40}px) scale(${(0.9+0.1*back(gin))*sc})`; g.style.transformOrigin='center top';
  st.style.transform=`rotate(-1.2deg) scaleX(${eo((t-os-0.3)/0.4)})`;
  const oin=cl((t-os)/0.45),oout=cl((oe-t)/0.4);
  o.style.opacity=(t<os||t>oe)?0:Math.min(oin,oout);
  o.style.top='370px'; o.style.transform=`translateY(${(1-eo(oin))*50}px) scale(${0.9+0.1*back(oin)})`;
 });
 // sayaç
 let idx=0; ITEMS.forEach((it,n)=>{if(t>=it[0]-0.2)idx=n+1;});
 const c=$('cnt'); c.style.opacity=idx>0?Math.min(1,cl((t-(ITEMS[Math.max(0,idx-1)][0]-0.2))/0.3)*cl((END-t)/0.5)):0;
 $('cntv').firstChild.nodeValue=String(Math.max(idx,1));
 const s=SUBS.find(x=>t>=x[0]&&t<=x[1]); const sub=$('sub');
 if(s){sub.innerHTML='<span>'+s[2]+'</span>'; sub.style.opacity=Math.min(cl((t-s[0])/0.2),cl((s[1]-t)/0.2));} else sub.style.opacity=0;
};'''%(json.dumps(ITEMS,ensure_ascii=False),json.dumps(SUBS,ensure_ascii=False),TOTAL,END)
open('gelenek_overlay.html','w',encoding='utf-8').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{DEFS}{els}<script>{js}</script></body></html>')
print('ok')
