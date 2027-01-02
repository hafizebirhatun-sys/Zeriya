# Harfler yukarıdan renk renk düşüp ortada birleşen başlık (şeffaf PNG kareleri)
# Kullanım: python baslik_harf.py <kare_klasoru>
import sys, base64, pathlib
from playwright.sync_api import sync_playwright
F=pathlib.Path(__file__).parent/'fonts'
def face(n,rng):
    b=base64.b64encode((F/n).read_bytes()).decode()
    return f"@font-face{{font-family:B;font-weight:700;src:url(data:font/woff2;base64,{b});unicode-range:{rng}}}"
css=face('baloo-2-latin-700-normal.woff2','U+0000-00FF')+face('baloo-2-latin-ext-700-normal.woff2','U+0100-024F')
lines=[('BAYRAMINIZ',150),('MÜBAREK',170),('OLMADI',195)]
colors=['#e6396b','#f28c0f','#f2c200','#1fa85b','#1597d4','#7a4fd6']
html=f"""<style>{css}
body{{margin:0;width:1080px;height:760px;overflow:hidden;background:transparent;font-family:B;font-weight:700}}
.l{{display:flex;justify-content:center;line-height:1.02;white-space:nowrap}}
span{{display:inline-block;paint-order:stroke fill;-webkit-text-stroke:16px #fff;text-shadow:0 5px 0 rgba(0,0,0,.28)}}
#w{{position:absolute;top:110px;width:1080px}}</style><div id=w></div>
<script>const L={[list(x) for x in lines]},C={colors};let n=0;
for(const [t,s] of L){{const d=document.createElement('div');d.className='l';d.style.fontSize=s+'px';
for(const ch of t){{const e=document.createElement('span');e.textContent=ch;e.style.color=C[n%C.length];e.dataset.i=n++;d.appendChild(e)}}w.appendChild(d)}}
const back=p=>{{const c=1.4;return 1+(c+1)*Math.pow(p-1,3)+c*Math.pow(p-1,2)}};
window.frame=t=>{{for(const e of document.querySelectorAll('span')){{const i=+e.dataset.i;
const p=Math.min(1,Math.max(0,(t-((i*7)%n)*0.032)/0.75)),k=1-back(p);
e.style.transform=`translate(${{((i*53)%11-5)*45*k}}px,${{-(750+(i*37)%250)*k}}px) rotate(${{((i*29)%9-4)*14*k}}deg)`;
e.style.opacity=p>0?1:0}}
w.style.opacity=t<3.7?1:Math.max(0,1-(t-3.7)/0.3)}};</script>"""
out=pathlib.Path(sys.argv[1]); out.mkdir(parents=True,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg=b.new_page(viewport={'width':1080,'height':760})
    pg.set_content(html); pg.evaluate('document.fonts.ready')
    for i in range(240):
        pg.evaluate(f'frame({i/60})'); pg.screenshot(path=str(out/f'{i:04d}.png'),omit_background=True)
    b.close()
