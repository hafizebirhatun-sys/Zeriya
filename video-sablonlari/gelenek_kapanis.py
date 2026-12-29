# Gelenek ve din Part 2 kapanışı (IMG_9608): sessizlik kırpma + birleştirme + simge/altyazı animasyonu.
# Kullanım: python3 gelenek_kapanis.py  ->  ornek/kapanis_ham.mp4 + kapanis_overlay.html + kapanis_timing.json
import json,subprocess
from themes import DEFS,noise,torn
U='/root/.claude/uploads/cc4715fe-f315-5271-8587-33af6c547878/297eb248-IMG_9608.mp4'
TR=json.load(open('/tmp/claude-0/-home-user-Zeriya/cc4715fe-f315-5271-8587-33af6c547878/scratchpad/m/tr.json'))['9608']
GAP,PRE,POST,CUT_AFTER=0.40,0.12,0.18,28.0   # 28 sn sonrası: aynı cümlenin tekrar çekimi, atılıyor
ws=[w for s in TR for w in s[3] if w[1]<CUT_AFTER]
groups=[[ws[0]]]
for w in ws[1:]: (groups[-1].append(w) if w[1]-groups[-1][-1][2]<=GAP else groups.append([w]))
iv=[(max(0,g[0][1]-PRE),g[-1][2]+POST) for g in groups]
mp=[];pos=0
for a,b in iv: mp.append((a,b,pos)); pos+=b-a
TOTAL=pos
def M(t):
    for a,b,p in mp:
        if a<=t<=b: return p+t-a
    for a,b,p in mp:
        if t<a: return p
    return TOTAL
fc=[];
for i,(a,b,p) in enumerate(mp):
    fc.append(f"[0:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS,fps=30,scale=1080:1920,setsar=1[v{i}];[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,aresample=44100,afade=t=in:d=0.02,afade=t=out:st={b-a-0.02:.3f}:d=0.02[a{i}]")
# aynı girdiyi çok kez kullanmak için split
n=len(mp)
head=f"[0:v]split={n}"+''.join(f'[s{i}]' for i in range(n))+f";[0:a]asplit={n}"+''.join(f'[t{i}]' for i in range(n))
fc=[f.replace('[0:v]',f'[s{i}]').replace('[0:a]',f'[t{i}]') for i,f in enumerate(fc)]
cat=''.join(f'[v{i}][a{i}]' for i in range(n))+f'concat=n={n}:v=1:a=1[v][a]'
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',U,'-filter_complex',head+';'+';'.join(fc)+';'+cat,'-map','[v]','-map','[a]','-c:v','libx264','-crf','17','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','ornek/kapanis_ham.mp4'],check=True)
# sahneler (eski zaman): (bas, bit, sol, sağ, orta, tik, etiket)
SC=[(4.3,9.9,None,("🍵👴🏘️",78),None,True,"GÜZEL GELENEK"),
    (10.0,12.4,("🍵👴🏘️",70),("📖",130),"=",True,"DİNLE ÖRTÜŞÜR"),
    (12.6,17.2,("🏺",130),("📖",130),"⚡",False,""),
    (17.3,23.8,None,("⚖️❓",110),None,False,"HESAP GÜNÜ"),
    (23.75,28.2,("🏺❤️",96),("📖❤️",96),"<",False,"")]
SUBT=[(1.9,4.25,"Yanlış anlamayın,"),(4.3,6.4,"geleneklerimizin çoğu çok güzel:"),(6.4,9.8,"misafirperverlik, büyüğe saygı, komşuluk."),
(10.0,12.4,"Bunlar dinle tamamen örtüşüyor."),(12.6,17.2,"Ama gelenekle din çatıştığında hangisini seçeceğimizi bilmeliyiz."),
(17.3,19.6,"Çünkü bir gün Allah bize soracak,"),(19.9,23.7,"“Atalarımız öyle yapıyordu” cevabı yetmeyecek bize."),(23.75,28.15,"Geleneği seviyorum, ama Rabbimi daha çok seviyorum.")]
SCN=[[round(M(a),2),round(M(b),2)]+list(r) for a,b,*r in SC]
SUBS=[[round(M(a),2),round(M(b),2),t] for a,b,t in SUBT]
json.dump({'SC':SCN,'SUBS':SUBS,'END':TOTAL},open('kapanis_timing.json','w'),ensure_ascii=False)
FONTS=open('fonts/local.css').read()+open('fonts/local2.css').read()
INK='#2a160a';GO='#f7c948';GN='#2f9a4a';CR='#d0261c';D=300  # Instagram güvenli alan: üst çubuğun altı (TOP), sağ butonlardan uzak
def badge(id,x,emo,sz,gold,check,label):
    bg=GO if gold else '#e4d9c3'
    ck=f'<div style="position:absolute;right:-6px;top:-6px;width:84px;height:84px;border-radius:50%;background:{GN};border:6px solid {INK};display:flex;align-items:center;justify-content:center"><svg width="52" height="52" viewBox="0 0 52 52"><path d="M10 28 L22 40 L44 12" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div>' if check else ''
    lb=f'<div style="position:absolute;left:0;right:0;bottom:-34px;text-align:center"><span style="display:inline-block;background:{CR};color:#fff3da;font:700 32px \'EB Garamond\';letter-spacing:4px;padding:3px 20px;border-radius:8px;border:3px solid {INK};white-space:nowrap">{label}</span></div>' if label else ''
    return f'<div class="a" id="{id}" style="left:{x}px;top:250px"><div style="position:relative;width:{D}px;height:{D}px;border-radius:50%;background:{bg};border:9px solid {INK};display:flex;align-items:center;justify-content:center"><div style="font-size:{round(sz*D/340)}px;line-height:1;letter-spacing:-6px;white-space:nowrap">{emo}</div>{ck}{lb}</div></div>'
els=''
for n,(s,e,l,r,m,ck,lb) in enumerate(SC):
    if l: els+=badge(f'l{n}',36,l[0],l[1],False,False,'')
    rx=36+D+0 if False else (1080-36-D if l else (1080-D)//2)
    els+=badge(f'r{n}',rx,r[0],r[1],True,ck,lb)
    if m: els+=f'<div class="a" id="m{n}" style="left:380px;top:320px;width:320px;text-align:center;font:700 150px/1 \'Baloo 2\';color:#fff3da;-webkit-text-stroke:10px {INK};paint-order:stroke fill">{m}</div>'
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
window.ready=document.fonts.ready;
const cl=x=>Math.max(0,Math.min(1,x)),eo=x=>1-Math.pow(1-cl(x),3),back=x=>{x=cl(x);const c=1.8;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2);};
const $=id=>document.getElementById(id);
window.setT=function(t){
 SC.forEach((s,n)=>{const [a,b]=s,end=b+0.3,inn=cl((t-a)/0.45),out=cl((end-t)/0.35),op=(t>=a&&t<=end)?Math.min(inn,out):0;
  [['l',-12],['r',10],['m',0]].forEach(([p,rot])=>{const el=$(p+n);if(!el)return;el.style.opacity=op;el.style.transform=`scale(${0.65+0.35*back(inn)}) rotate(${(1-eo(inn))*rot}deg)`;});});
 const s=SUBS.find(x=>t>=x[0]&&t<=x[1]); const sub=$('sub');
 if(s){$('subt').textContent=s[2]; sub.style.opacity=Math.min(1,cl((t-s[0])/0.08)*3,cl((s[1]-t)/0.1)*3); sub.style.transform=`translateY(${(1-eo((t-s[0])/0.25))*24}px)`;} else sub.style.opacity=0;
};'''%(json.dumps(SCN,ensure_ascii=False),json.dumps(SUBS,ensure_ascii=False))
open('kapanis_overlay.html','w',encoding='utf-8').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{DEFS}{els}<script>{js}</script></body></html>')
print('toplam',round(TOTAL,2),SCN)
