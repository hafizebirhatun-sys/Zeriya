# Sarı "BAYRAMINIZ" (harfler yukarıdan düşer) + papatyalı şeritte "Mübarek olmadı."
import base64,pathlib,sys
from playwright.sync_api import sync_playwright
H=pathlib.Path(__file__).resolve().parent; sys.path.insert(0,str(H))
from altyazi_papatya import css as serit, daisy
F=H/'fonts'
def yuzler():
    o=''
    for p,rng in ((F/'chewy-latin-400-normal.woff2','U+0000-00FF,U+0131'),(F/'chewy-latin-ext-400-normal.woff2','U+0100-0130,U+0132-024F')):
        if p.exists(): o+=f"@font-face{{font-family:W;src:url(data:font/woff2;base64,{base64.b64encode(p.read_bytes()).decode()});unicode-range:{rng}}}"
    return o
html=(f"<style>{serit}{yuzler()}"
 "body{display:block;width:1080px;height:1920px;overflow:hidden;position:relative}"
 "#a{position:absolute;top:915px;width:1080px;display:flex;justify-content:center;font:150px/1.1 W;color:#f7cb12;white-space:nowrap}"
 "#a span{display:inline-block;-webkit-text-stroke:24px #101010;paint-order:stroke fill;margin:0 1px}"
 "#s{position:absolute;top:1105px;width:1080px;display:flex;justify-content:center}.t{font-size:96px!important;min-width:640px!important}</style>"
 "<div id=a>"+''.join(f'<span>{c}</span>' for c in 'BAYRAMINIZ')+"</div>"
 f"<div id=s><div class=k><div class=t>Mübarek olmadı.</div><div class=bant></div>{daisy.format(c='a')}{daisy.format(c='b')}</div></div>"
 """<script>const L=[...document.querySelectorAll('#a span')],n=L.length,back=p=>1+2.4*Math.pow(p-1,3)+1.4*Math.pow(p-1,2),
 cl=v=>Math.min(1,Math.max(0,v));
 window.frame=t=>{L.forEach((e,i)=>{const p=cl((t-((i*7)%n)*0.07)/0.75),k=1-back(p);
 e.style.transform=`translate(${((i*53)%11-5)*40*k}px,${-(1100+(i*37)%250)*k}px) rotate(${((i*29)%9-4)*14*k}deg)`;e.style.opacity=p>0?1:0});
 const q=cl((t-1.1)/0.45),s=document.getElementById('s');s.style.opacity=q>0?1:0;s.style.transform=`scale(${0.6+0.4*back(q)})`;
 const o=cl(1-(t-3.9)/0.4);document.getElementById('a').style.opacity=o;if(t>3.9)s.style.opacity=o}</script>""")
def kareler(out):
    out.mkdir(parents=True,exist_ok=True)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg=b.new_page(viewport={'width':1080,'height':1920})
        pg.set_content(html); pg.evaluate('document.fonts.ready')
        for i in range(260):
            pg.evaluate(f'frame({i/60})'); pg.screenshot(path=str(out/f'{i:04d}.png'),omit_background=True)
        b.close()
