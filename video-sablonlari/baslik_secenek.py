# Dört başlık stili (şeffaf PNG): python baslik_secenek.py <klasor>
import base64,pathlib,sys
from playwright.sync_api import sync_playwright
F=pathlib.Path(__file__).parent/'fonts'
def face(fam,pat):
    o=''
    for sub,rng in (('latin','U+0000-00FF,U+0131'),('latin-ext','U+0100-0130,U+0132-024F')):
        p=F/pat.format(sub)
        if p.exists(): o+=f"@font-face{{font-family:{fam};font-weight:700;src:url(data:font/woff2;base64,{base64.b64encode(p.read_bytes()).decode()});unicode-range:{rng}}}"
    return o
css=(face('O','oswald-{}-700-normal.woff2')+face('B','baloo-2-{}-700-normal.woff2')
     +face('C','Caveat-700-{}.woff2')+face('G','cormorant-garamond-{}-700-italic.woff2'))
T=['Bayramınız','Mübarek','Olmadı']
def block(style,extra=('','','')):
    return ''.join(f'<div class=l><span style="{style};{extra[i]}">{t}</span></div>' for i,t in enumerate(T))
S=[block('font:700 128px/1.5 O;background:#e23b53;color:#fff;padding:0 28px;text-transform:none'),
   block('font:700 170px/1.08 B;color:#ff5c8a;-webkit-text-stroke:18px #fff;paint-order:stroke fill;text-shadow:0 7px 0 rgba(0,0,0,.25)'),
   block('font:700 180px/1.12 C;color:#c4182f;background:#fff;padding:0 34px;box-shadow:0 8px 18px rgba(0,0,0,.25)',('transform:rotate(-3deg)','transform:rotate(2deg)','transform:rotate(-2deg)')),
   block('font:italic 700 185px/1.0 G;color:#fff;text-shadow:0 4px 16px rgba(0,0,0,.6)',('','','color:#ffd23f;font-size:230px'))]
out=pathlib.Path(sys.argv[1]); out.mkdir(parents=True,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg=b.new_page(viewport={'width':1080,'height':760})
    for n,body in enumerate(S,1):
        pg.set_content(f'<style>{css}body{{margin:0;padding-top:70px;width:1080px;background:transparent}}.l{{display:flex;justify-content:center}}span{{display:inline-block}}</style>{body}')
        pg.evaluate('document.fonts.ready'); pg.screenshot(path=str(out/f'{n}.png'),omit_background=True)
    b.close()
