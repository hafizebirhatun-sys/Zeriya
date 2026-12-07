from themes import noise, blotch, torn, DEFS
FONTS=open('fonts/local.css').read()+open('fonts/local2.css').read()
INK='#3b2616'; ACC='#8e2b1c'; WATER='#5b7f8f'
P=lambda: f"background:{noise()},{blotch()},#ecdfc3;box-shadow:inset 0 0 60px rgba(110,70,30,.55);clip-path:{torn()};"
css=FONTS+f'''
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#000}}
#bg{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 35%,#a8968a 0%,#6e5f57 55%,#3b322d 100%)}}
.el{{position:absolute;opacity:0;will-change:transform,opacity}}
.panel{{{P()}padding:40px 50px;color:{INK};font-family:'EB Garamond',serif;filter:drop-shadow(0 12px 18px rgba(0,0,0,.45))}}
.h{{font-weight:700;color:{INK}}} .it{{font-style:italic;font-weight:500}} .acc{{color:{ACC}}}
.ar{{font-family:'Amiri';font-weight:700;direction:rtl;color:{INK};line-height:1.7}}
#tulum{{position:absolute;left:380px;top:110px;width:320px;opacity:0}}
#sub{{position:absolute;left:60px;right:60px;top:1500px;text-align:center;font:700 58px/1.25 'EB Garamond';color:#fff8ec;text-shadow:0 3px 0 rgba(0,0,0,.6),0 0 24px rgba(0,0,0,.7)}}
#sub span{{background:rgba(30,20,12,.45);padding:6px 18px;border-radius:14px;box-decoration-break:clone;-webkit-box-decoration-break:clone}}
.step{{display:flex;align-items:center;gap:26px;margin:14px 0;opacity:0}}
.num{{font:700 90px 'EB Garamond';color:{ACC};width:70px;text-align:center}}
'''
tulum=f'''<svg id="tulum" viewBox="0 0 200 280"><defs><clipPath id="cp"><path d="M60 82 Q20 130 30 198 Q40 255 100 258 Q160 255 170 198 Q180 130 140 82 Z"/></clipPath></defs>
<g clip-path="url(#cp)"><rect id="water" x="0" y="260" width="200" height="200" fill="{WATER}" opacity=".85"/></g>
<g fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" filter="url(#rough)">
<path d="M60 82 Q20 130 30 198 Q40 255 100 258 Q160 255 170 198 Q180 130 140 82 Z" fill="rgba(239,226,198,.12)"/>
<path d="M82 82 L80 46 Q100 34 120 46 L118 82"/>
<path id="rope" d="M76 70 Q100 82 124 70" stroke="{ACC}" stroke-width="7" style="opacity:0"/>
<path d="M34 175 Q18 190 24 215 M166 175 Q182 190 176 215" stroke-width="3" opacity=".5"/></g></svg>'''
steps=[("1","Öfkeni yut.","Taşırma."),("2","Affet.","Kalbinden sil."),("3","İyilik yap.","Sana kızdıran kişiye.")]
stp=''.join(f'<div class="step" id="st{i}"><div class="num">{n}</div><div><div class="h" style="font-size:72px;line-height:1.05">{a}</div><div class="h it acc" style="font-size:52px">{b}</div></div></div>' for i,(n,a,b) in enumerate(steps))
body=f'''{DEFS}<div id="bg"></div>{tulum}
<div class="el" id="s1" style="left:70px;right:70px;top:420px"><div class="panel" style="text-align:center;transform:rotate(-1.2deg)">
 <div class="h it" style="font-size:60px">Allah'ın sevdiği insanlar</div>
 <div class="ar" style="font-size:96px;margin-top:6px">وَالْكَاظِمِينَ الْغَيْظَ</div>
 <div class="h acc" style="font-size:84px;line-height:1.05">Öfkesini yutanlar</div>
 <div class="h it" style="font-size:40px;margin-top:8px;opacity:.8">Âl-i İmrân 134</div></div></div>
<div class="el" id="s2" style="left:90px;right:90px;top:620px"><div class="panel" style="text-align:center;transform:rotate(1.2deg)">
 <div class="h acc" style="font-size:110px;line-height:1">KAZM</div>
 <div class="h it" style="font-size:54px;margin-top:8px">Su tulumunu ağzına kadar doldurup ağzını sıkıca bağlamak</div></div></div>
<div class="el" id="s3" style="left:90px;right:90px;top:660px"><div class="panel" style="text-align:center;transform:rotate(-1deg)">
 <div class="h it" style="font-size:62px">Öfke <span class="acc">yok olmuyor.</span></div>
 <div class="h it" style="font-size:62px">Hâlâ orada, ağzına kadar dolu.</div>
 <div class="h" style="font-size:70px;margin-top:6px">Ama <span class="acc">taşırmıyorsun.</span></div></div></div>
<div class="el" id="s4" style="left:90px;right:90px;top:620px"><div class="panel" style="transform:rotate(.8deg)"><div class="h it" style="font-size:44px;opacity:.8;margin-bottom:6px">Ayet üç basamak çıkıyor:</div>{stp}</div></div>
<div class="el" id="s5" style="left:90px;right:90px;top:640px"><div class="panel" style="text-align:center;transform:rotate(-1.4deg)">
 <div class="h it" style="font-size:60px">Biz genelde <span class="acc">ilk basamakta</span> kalıyoruz.</div>
 <div class="h it" style="font-size:52px;margin-top:8px;opacity:.9">Susuyoruz ama içimizde biriktiriyoruz.</div></div></div>
<div class="el" id="s6" style="left:90px;right:90px;top:640px"><div class="panel" style="text-align:center;transform:rotate(1deg)">
 <div class="h it" style="font-size:58px">Ayet "yut" deyip bırakmıyor.</div>
 <div class="h" style="font-size:66px;margin-top:8px">Tulumu boşaltmanın yolu:</div>
 <div class="h acc" style="font-size:110px;line-height:1.05">affetmek.</div></div></div>
<div class="el" id="s7" style="left:70px;right:70px;top:600px"><div class="panel" style="text-align:center;transform:rotate(-1deg)"><div class="h" style="font-size:96px;line-height:1.05">Senin <span class="acc">tulumun</span> ne kadar dolu?</div>
 <div class="h it" style="font-size:50px;margin-top:12px;opacity:.85">@zzeriyaca</div></div></div>
<div id="sub"></div>'''
js=r'''
window.ready=document.fonts.ready.then(()=>{});
const cl=x=>Math.max(0,Math.min(1,x)); const eo=x=>1-Math.pow(1-cl(x),3);
const back=x=>{x=cl(x);const c=1.6;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2);};
function show(id,t,a,b){const e=document.getElementById(id);const i=(t-a)/0.45,o=(b-t)/0.35;
 if(t<a||t>b){e.style.opacity=0;return 0}const k=Math.min(cl(i),cl(o));e.style.opacity=k;
 e.style.transform=`translateY(${(1-eo(i))*40}px) scale(${0.9+0.1*back(i)})`;return cl(i);}
const SUB=[[0.3,3.0,"Âl-i İmrân'da Allah'ın sevdiği insanlar anlatılıyor."],[3.1,5.5,"Biri: öfkesini yutanlar."],
[5.8,9.5,"Arapçada su tulumunu ağzına kadar doldurup ağzını sıkıca bağlamaya \"kazm\" denir."],
[9.7,12.0,"Yani öfke yok olmuyor. Hâlâ orada, ağzına kadar dolu."],[12.1,13.5,"Ama sen taşırmıyorsun."],
[13.8,16.5,"Ve ayet bir basamak daha çıkıyor."],[16.6,19.5,"Önce öfkeni yut. Taşırma."],[19.6,22.5,"Sonra affet. Kalbinden sil."],[22.6,26.5,"Sonra iyilik yap. Sana kızdıran kişiye."],
[27.4,30.6,"Biz genelde ilk basamakta kalıyoruz."],[30.7,34.2,"Susuyoruz, ama içimizde biriktiriyoruz. Tulum doluyor, doluyor."],
[34.8,38.0,"Ayet bunu biliyor. O yüzden \"yut\" deyip bırakmıyor."],[38.1,41.4,"Tulumu boşaltmanın yolunu da gösteriyor: affetmek."],
[42.0,46.5,"Senin tulumun ne kadar dolu?"]];
window.setT=function(t){
 // tulum: görünür 4.6-41.5; dolum 5.8-9.5, taşma 27-34, boşalma 38-41
 const tl=document.getElementById('tulum'); tl.style.opacity=cl((t-4.6)/0.6)*cl((41.9-t)/0.5);
 let L=eo((t-5.8)/3.7); if(t>27) L=1+0.0*0; if(t>38) L=1-0.85*eo((t-38)/3.2);
 let shake=0; if(t>27&&t<34.6) shake=Math.sin(t*38)*(2+4*cl((t-27)/6));
 tl.style.transform=`translateX(${shake}px) rotate(${shake*0.15}deg)`;
 document.getElementById('water').setAttribute('y',String(262-(262-78)*L));
 document.getElementById('water').setAttribute('fill',(t>27&&t<38)?'#8a4a3a':'#5b7f8f');
 document.getElementById('rope').style.opacity=cl((t-9.0)/0.5)*(t<38?1:0);
 show('s1',t,0.2,5.4); show('s2',t,5.7,9.6); show('s3',t,9.7,13.6); show('s4',t,13.8,27.0);
 [0,1,2].forEach(i=>{const e=document.getElementById('st'+i);const k=eo((t-(16.6+i*3.0))/0.5);e.style.opacity=k;e.style.transform=`translateX(${(1-k)*-60}px)`;});
 show('s5',t,27.3,34.6); show('s6',t,34.7,41.6); show('s7',t,41.9,48);
 const s=SUB.find(x=>t>=x[0]&&t<=x[1]); const sub=document.getElementById('sub');
 if(s){sub.innerHTML='<span>'+s[2]+'</span>'; sub.style.opacity=Math.min(cl((t-s[0])/0.2),cl((s[1]-t)/0.2));} else sub.style.opacity=0;
};'''
open('ofke_anim.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{body}<script>{js}</script></body></html>')
print('ok')
