# Terazi (Medyen) videosu: yüz ortada, paneller üst bantta, özgün kâğıt renkleri. Çıktı: önizleme ve overlay HTML.
import json
from themes import noise, blotch, torn, DEFS
FONTS=open('fonts/local.css').read()+open('fonts/local2.css').read()
INK='#3b2616'; ACC='#8e2b1c'
SUBS=["Markette fark ettiniz mi?","Aynı fiyat ama paket küçülmüş.","Ya da rafta bir fiyat yazar, kasada başkası çıkar.",
"Kur'an'da bu yüzden helak olmuş bir kavim vardır, biliyor musunuz?","Hz. Şuayb'ın kavmi, Medyen halkı.","Ticaretle geçinen bir şehirdi, terazide hile yaptılar.",
"Şuayb onlara şunu dedi:","Ölçüyü, tartıyı eksik yapmayın. İnsanların hakkını yemeyin.","Peki ne cevap verdiler?","Bu cümleye bayılırım, çünkü bugün de aynısını duyarız:",
"Namazın mı sana bizim malımıza karışmanı söyledi?","Yani sen namazını kıl, bizim işimize karışma.","Din ayrı, ticaret ayrı.","Mutaffifîn suresi tam bununla açılır:",
"Vay hâline hile yapanların.","Alırken tam alırlar, verirken eksik verirler.","Ama bence bu ayet sadece market sahiplerini anlatmaz.",
"Patronundan tam maaş isteyip işini yarım yapan da bunun içindedir.","Çalışanının maaşını geciktiren patron da.","Kendi hakkını kuruşuna kadar hesaplayıp başkasının hakkını hiç düşünmeyen de.",
"Mesele market değil, terazi.","Din sadece secdede değil, terazide de yaşanır.","Bu akşam kendine dürüstçe bak: kimin hakkını eksik verdin?","Peki senin terazin ne?"]
t=0.4; TS=[]
for s in SUBS:
    d=max(1.5,len(s.split())/2.6+0.35); TS.append([round(t,2),round(t+d,2),s]); t+=d+0.12
END=round(t+3.2,1)
SC={'sA':(0,2),'sB':(3,5),'sC':(6,7),'sD':(8,12),'sE':(13,15),'sF':(16,19),'sG':(20,21),'sH':(22,22),'sI':(23,23)}
SCT={k:[TS[a][0]-0.1,TS[b][1]+0.25] for k,(a,b) in SC.items()}; SCT['sI'][1]=END
# terazi eğimi: (başlangıç sn, hedef derece)
TILT=[[0,10],[TS[3][0],-9],[TS[8][0],7],[TS[13][0],-10],[TS[16][0],9],[TS[20][0],0]]
P=lambda: f"background:{noise()},{blotch()},#ecdfc3;box-shadow:inset 0 0 60px rgba(110,70,30,.55);clip-path:{torn()};"
css=FONTS+f'''
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:BGCOLOR}}
.el{{position:absolute;opacity:0;will-change:transform,opacity;left:40px;right:330px;top:90px}}
.panel{{{P()}padding:26px 34px;color:{INK};font-family:'EB Garamond',serif;filter:drop-shadow(0 12px 18px rgba(0,0,0,.45))}}
.h{{font-weight:700;color:{INK}}} .it{{font-style:italic;font-weight:500}} .acc{{color:{ACC}}}
.ar{{font-family:'Amiri';font-weight:700;direction:rtl;color:{INK};line-height:1.7}}
.ref{{font:italic 500 30px 'EB Garamond';opacity:.75;margin-top:6px}}
#scale{{position:absolute;left:770px;top:70px;width:250px;opacity:0}}
#sub{{position:absolute;left:60px;right:60px;top:1470px;text-align:center;font:700 58px/1.25 'EB Garamond';color:#fff8ec;text-shadow:0 3px 0 rgba(0,0,0,.6),0 0 24px rgba(0,0,0,.7)}}
#sub span{{background:rgba(30,20,12,.45);padding:6px 18px;border-radius:14px;box-decoration-break:clone;-webkit-box-decoration-break:clone}}
.row{{display:flex;gap:16px;align-items:center;margin:9px 0;opacity:0}}
.dot{{width:18px;height:18px;border-radius:50%;background:{ACC};flex:none}}
'''
scale=f'''<svg id="scale" viewBox="0 0 200 210"><g fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" filter="url(#rough)">
<path d="M100 40 L100 188 M62 190 L138 190 M82 190 Q100 176 118 190"/><circle cx="100" cy="36" r="7" fill="{ACC}" stroke="{INK}"/>
<g id="beam"><path d="M22 40 L178 40"/></g>
<g id="panL"><path d="M0 0 L-22 52 M0 0 L22 52 M-26 52 Q0 74 26 52 Z" fill="rgba(239,226,198,.5)"/></g>
<g id="panR"><path d="M0 0 L-22 52 M0 0 L22 52 M-26 52 Q0 74 26 52 Z" fill="rgba(239,226,198,.5)"/></g></g></svg>'''
body=f'''{DEFS}<div id="bgx"></div>{scale}
<div class="el" id="sA"><div class="panel" style="transform:rotate(-1deg)"><div class="h it" style="font-size:52px">Markette fark ettiniz mi?</div>
 <div class="h" style="font-size:44px;margin-top:8px">Aynı fiyat, <span class="acc">küçülmüş paket.</span></div><div class="h" style="font-size:44px">Rafta başka, <span class="acc">kasada başka.</span></div></div></div>
<div class="el" id="sB"><div class="panel" style="transform:rotate(1deg);text-align:center"><div class="h it" style="font-size:40px">Hz. Şuayb'ın kavmi</div><div class="h acc" style="font-size:78px;line-height:1.05">MEDYEN</div>
 <div class="h it" style="font-size:42px">Ticaretle geçinen şehir. <span class="acc">Terazide hile.</span></div></div></div>
<div class="el" id="sC"><div class="panel" style="transform:rotate(-1.2deg)"><div class="h" style="font-size:54px;line-height:1.1">Ölçüyü, tartıyı <span class="acc">eksik yapmayın.</span></div>
 <div class="h it" style="font-size:44px;margin-top:6px">İnsanların hakkını yemeyin.</div><div class="ref">Hûd 84</div></div></div>
<div class="el" id="sD"><div class="panel" style="transform:rotate(1.2deg)"><div class="h it" style="font-size:44px;line-height:1.15">"Namazın mı sana bizim malımıza karışmanı söyledi?"</div>
 <div class="h acc" style="font-size:54px;margin-top:8px">Din ayrı, ticaret ayrı.</div><div class="ref">Hûd 87</div></div></div>
<div class="el" id="sE"><div class="panel" style="transform:rotate(-1deg);text-align:center"><div class="ar" style="font-size:78px">وَيْلٌ لِّلْمُطَفِّفِينَ</div>
 <div class="h" style="font-size:42px">Vay hâline hile yapanların.</div><div class="h it acc" style="font-size:44px">Alırken tam, verirken eksik.</div><div class="ref">Mutaffifîn 1–3</div></div></div>
<div class="el" id="sF"><div class="panel" style="transform:rotate(.8deg)"><div class="h it" style="font-size:36px;opacity:.8;margin-bottom:4px">Sadece market değil:</div>
 <div class="row" id="r0"><i class="dot"></i><div class="h" style="font-size:38px;line-height:1.1">Tam maaş isteyip <span class="acc">işi yarım yapan</span></div></div>
 <div class="row" id="r1"><i class="dot"></i><div class="h" style="font-size:38px;line-height:1.1">Maaşı <span class="acc">geciktiren</span> patron</div></div>
 <div class="row" id="r2"><i class="dot"></i><div class="h" style="font-size:38px;line-height:1.1">Hakkını kuruşuna kadar hesaplayıp <span class="acc">ötekini düşünmeyen</span></div></div></div></div>
<div class="el" id="sG"><div class="panel" style="transform:rotate(-1.2deg)"><div class="h it" style="font-size:44px">Din sadece secdede değil,</div><div class="h acc" style="font-size:70px;line-height:1.05">terazide de.</div></div></div>
<div class="el" id="sH"><div class="panel" style="transform:rotate(1deg)"><div class="h" style="font-size:54px;line-height:1.1">Kimin hakkını <span class="acc">eksik verdin?</span></div></div></div>
<div class="el" id="sI"><div class="panel" style="transform:rotate(-1deg);text-align:center"><div class="h" style="font-size:72px;line-height:1.05">Senin <span class="acc">terazin</span> ne?</div>
 <div class="h it" style="font-size:36px;margin-top:6px;opacity:.85">Alırken tam, verirken eksik davrandığın yer</div><div class="h it" style="font-size:34px;margin-top:6px;opacity:.8">@zzeriyaca</div></div></div>
<div id="sub"></div>'''
js='''
const SUB=%s, SCT=%s, TILT=%s, END=%s;
window.ready=document.fonts.ready.then(()=>{});
const cl=x=>Math.max(0,Math.min(1,x)); const eo=x=>1-Math.pow(1-cl(x),3);
const back=x=>{x=cl(x);const c=1.6;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2);};
function show(id,t,a,b){const e=document.getElementById(id);const i=(t-a)/0.45,o=(b-t)/0.35;
 if(t<a||t>b){e.style.opacity=0;return}const k=Math.min(cl(i),cl(o));e.style.opacity=k;
 e.style.transform=e.dataset.r+` translateY(${(1-eo(i))*40}px) scale(${0.9+0.1*back(i)})`;}
document.addEventListener('DOMContentLoaded',()=>{document.querySelectorAll('.el .panel').forEach(p=>{const e=p.parentElement;e.dataset.r='';});});
function tilt(t){let a=TILT[0][1];for(let i=1;i<TILT.length;i++){if(t>=TILT[i][0]){const k=eo((t-TILT[i][0])/1.2);a=TILT[i-1][1]+(TILT[i][1]-TILT[i-1][1])*k;}}return a;}
window.setT=function(t){
 const sc=document.getElementById('scale'); sc.style.opacity=cl(t/0.6)*cl((END-t)/0.5);
 const a=tilt(t)+(t<TILT[5][0]?Math.sin(t*2.2)*1.5:Math.sin(t*1.4)*0.8);
 document.getElementById('beam').setAttribute('transform',`rotate(${a} 100 40)`);
 // kefeler: kolun uçlarında, ters döndürülmüş
 const r=a*Math.PI/180, cx=100,cy=40, L=78;
 const lx=cx-L*Math.cos(r), ly=cy-L*Math.sin(r), rx=cx+L*Math.cos(r), ry=cy+L*Math.sin(r);
 document.getElementById('panL').setAttribute('transform',`translate(${lx} ${ly}) rotate(${-a})`);
 document.getElementById('panR').setAttribute('transform',`translate(${rx} ${ry}) rotate(${-a})`);
 for(const k in SCT){show(k,t,SCT[k][0],SCT[k][1]);}
 [0,1,2].forEach(i=>{const e=document.getElementById('r'+i);const st=SUB[17+i][0];const k=eo((t-st)/0.4);e.style.opacity=k;e.style.transform=`translateX(${(1-k)*-50}px)`;});
 const s=SUB.find(x=>t>=x[0]&&t<=x[1]); const sub=document.getElementById('sub');
 if(s){sub.innerHTML='<span>'+s[2]+'</span>'; sub.style.opacity=Math.min(cl((t-s[0])/0.2),cl((s[1]-t)/0.2));} else sub.style.opacity=0;
};''' % (json.dumps(TS,ensure_ascii=False),json.dumps(SCT),json.dumps(TILT),END)
sil='''<svg style="position:absolute;left:50%;top:620px;width:560px;margin-left:-280px;opacity:.85" viewBox="0 0 320 660"><g fill="#3e3430"><ellipse cx="160" cy="120" rx="95" ry="112"/><path d="M10 660 C 10 380, 60 260, 160 255 C 260 260, 310 380, 310 660 Z"/></g></svg><div style="position:absolute;left:0;right:0;top:1180px;text-align:center;font:500 30px 'EB Garamond';color:rgba(255,245,230,.55);letter-spacing:2px">· SENİN GÖRÜNTÜN BURADA OLACAK ·</div>'''
bg='<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 35%,#a8968a 0%,#6e5f57 55%,#3b322d 100%)"></div>'
def page(css_,b): return f'<!doctype html><html><head><meta charset="utf-8"><style>{css_}</style></head><body>{b}<script>{js}</script></body></html>'
open('terazi_onizleme.html','w',encoding='utf-8').write(page(css.replace('BGCOLOR','#000'),body.replace('<div id="bgx"></div>',bg+sil)))
open('terazi_overlay.html','w',encoding='utf-8').write(page(css.replace('BGCOLOR','transparent'),body))
open('terazi_sure.txt','w').write(str(END))
print('ok',END, 'son altyazı',TS[-1][1])
