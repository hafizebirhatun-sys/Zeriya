# Harfler yukarıdan renk renk düşüp ortada birleşen başlık (şeffaf PNG kareleri)
# Kullanım: python baslik_harf.py <kare_klasoru>
import sys, base64, pathlib
from playwright.sync_api import sync_playwright
F=pathlib.Path(__file__).parent/'fonts'
def face(n,rng):
    b=base64.b64encode((F/n).read_bytes()).decode()
    return f"@font-face{{font-family:B;font-weight:700;src:url(data:font/woff2;base64,{b});unicode-range:{rng}}}"
css=face('baloo-2-latin-700-normal.woff2','U+0000-00FF,U+0131')+face('baloo-2-latin-ext-700-normal.woff2','U+0100-0130,U+0132-024F')
# Yırtık hardal kâğıt şeritler, siyah yazı
lines=['Bayramınız','Mübarek','Olmadı']
html=f"""<style>{css}
body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:transparent;font-family:B;font-weight:700;color:#14110a}}
.l{{display:flex;justify-content:center;white-space:nowrap;font-size:132px;line-height:150px;height:150px;margin-bottom:-4px}}
span{{display:inline-block;background:#d9a227;padding:0 3px;margin:0 -1px}}
#w{{position:absolute;top:1100px;width:1080px}}</style><div id=w></div>
<script>const L={lines};let n=0;
const r=(i,m)=>((i*37+11)%m);
for(const t of L){{const d=document.createElement('div');d.className='l';
for(const ch of t){{const e=document.createElement('span');e.textContent=ch;const i=n++;e.dataset.i=i;
e.style.clipPath=`polygon(0 ${{4+r(i,9)}}%,35% ${{2+r(i+3,7)}}%,70% ${{5+r(i+5,6)}}%,100% ${{3+r(i+1,8)}}%,100% ${{92+r(i+2,6)}}%,60% ${{90+r(i+4,8)}}%,25% ${{94+r(i+6,5)}}%,0 ${{91+r(i+8,7)}}%)`;
e.dataset.y=r(i,9)-4;d.appendChild(e)}}w.appendChild(d)}}
const back=p=>{{const c=1.4;return 1+(c+1)*Math.pow(p-1,3)+c*Math.pow(p-1,2)}};
window.frame=t=>{{for(const e of document.querySelectorAll('span')){{const i=+e.dataset.i;
const p=Math.min(1,Math.max(0,(t-((i*7)%n)*0.032)/0.75)),k=1-back(p);
e.style.transform=`translate(${{((i*53)%11-5)*45*k}}px,${{+e.dataset.y-(1700+(i*37)%250)*k}}px) rotate(${{((i*29)%9-4)*14*k}}deg)`;
e.style.opacity=p>0?1:0}}
w.style.opacity=t<3.7?1:Math.max(0,1-(t-3.7)/0.3)}};</script>"""
out=pathlib.Path(sys.argv[1]); out.mkdir(parents=True,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg=b.new_page(viewport={'width':1080,'height':1920})
    pg.set_content(html); pg.evaluate('document.fonts.ready')
    for i in range(240):
        pg.evaluate(f'frame({i/60})'); pg.screenshot(path=str(out/f'{i:04d}.png'),omit_background=True)
    b.close()
