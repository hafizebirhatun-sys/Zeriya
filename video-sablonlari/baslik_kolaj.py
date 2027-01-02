# Dört kolaj başlık stili: python baslik_kolaj.py <klasor>
import base64,pathlib,sys,random
from playwright.sync_api import sync_playwright
F=pathlib.Path(__file__).resolve().parent/'fonts'
def face(fam,pat):
    o=''
    for sub,rng in (('latin','U+0000-00FF,U+0131'),('latin-ext','U+0100-0130,U+0132-024F')):
        o+=f"@font-face{{font-family:{fam};font-weight:700;src:url(data:font/woff2;base64,{base64.b64encode((F/pat.format(sub)).read_bytes()).decode()});unicode-range:{rng}}}"
    return o
css=(face('I','inter-{}-900-normal.woff2')+face('E','EBGaramond-normal-700-{}.woff2')
     +face('O','oswald-{}-700-normal.woff2')+face('C','Caveat-700-{}.woff2'))
random.seed(4)
def torn(n=9,a=7):
    p=[f'{i*100/n}% {random.uniform(0,a):.1f}%' for i in range(n+1)]
    p+=[f'{i*100/n}% {100-random.uniform(0,a):.1f}%' for i in range(n,-1,-1)]
    return 'clip-path:polygon('+','.join(p)+')'
def svg(x,y,s,body,r=0):
    return f'<svg style="position:absolute;left:{x}px;top:{y}px;transform:rotate({r}deg);filter:drop-shadow(3px 5px 3px #0005)" width="{s}" height="{s}" viewBox="0 0 100 100">{body}</svg>'
star=lambda c:f'<path d="M50 4l13 30 33 3-25 22 8 33-29-18-29 18 8-33L4 37l33-3z" fill="{c}" stroke="#a97b12" stroke-width="3"/>'
flower=''.join(f'<ellipse cx="50" cy="24" rx="12" ry="23" fill="#fff" stroke="#ccc" transform="rotate({k*45} 50 50)"/>' for k in range(8))+'<circle cx="50" cy="50" r="15" fill="#f0b323"/>'
button='<circle cx="50" cy="50" r="46" fill="#f29bb4" stroke="#d96a8c" stroke-width="6"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="#b84a6d"/>' for x in (39,61) for y in (39,61))
bead=lambda c,h:f'<circle cx="50" cy="50" r="44" fill="{c}"/><circle cx="36" cy="34" r="13" fill="{h}"/>'
seal='<circle cx="50" cy="50" r="45" fill="#8e2a1c" stroke="#8e2a1c" stroke-width="8" stroke-dasharray="14 5"/><circle cx="50" cy="50" r="28" fill="none" stroke="#5e170d" stroke-width="4"/><path d="M50 32l5 13h14l-11 8 4 14-12-9-12 9 4-14-11-8h14z" fill="#5e170d"/>'
leaf='<path d="M62 2C95 25 90 75 45 92C12 70 20 25 62 2z" fill="#a97a34"/><path d="M62 6L40 98M57 30L35 42M53 48L76 40M48 62L30 66M46 74L68 64" stroke="#6d4a1a" stroke-width="3" fill="none"/>'
def line(t,st,sp=''):
    return f'<div class=l><span style="{st}">{t}</span></div>'
A=(line('Bayramınız','font:700 132px/1.3 I;letter-spacing:-6px;background:#bcd9f5;color:#111;padding:0 22px;transform:rotate(-2deg)')
  +line('Mübarek','font:700 150px/1.25 I;letter-spacing:-7px;background:#fbf0a6;color:#111;padding:0 26px;transform:rotate(1.5deg)')
  +line('Olmadı','font:700 150px/1.25 I;letter-spacing:-7px;background:#bcd9f5;color:#111;padding:0 26px;transform:rotate(-1deg)')
  +svg(60,70,120,star('#e8b83a'),-12)+svg(900,55,120,flower)+svg(915,330,70,bead('#1d2a8f','#7f8ee0'))+svg(95,520,105,button)+svg(860,560,90,star('#f3d57a'),18))
def par(): return f'background:radial-gradient(circle at 30% 40%,#e8d3a4,#d2b57c);color:#3a2312;padding:0 44px;{torn()}'
B=(line('Bayramınız','font:700 158px/1.22 E;'+par()+';transform:rotate(-2deg)')
  +line('Mübarek','font:700 168px/1.2 E;'+par()+';transform:rotate(1deg)')
  +line('Olmadı','font:700 168px/1.2 E;'+par()+';transform:rotate(-1.5deg)')
  +svg(45,80,135,seal)+svg(900,40,140,leaf,8)+svg(920,380,75,bead('#0f5a44','#6fc3a6'))
  +svg(110,540,110,'<path d="M50 12C75 8 92 30 85 55C90 80 60 95 40 85C12 85 8 55 18 42C14 20 34 14 50 12z" fill="#2c1a0f"/><circle cx="93" cy="22" r="5" fill="#2c1a0f"/>')+svg(850,575,90,star('#c79a2c'),10))
pal=[('#ead9ac','#2c1a0f'),('#dcc591','#1c2a5e'),('#1c2a5e','#ead9ac'),('#f2ead3','#2c1a0f'),('#5b3a1f','#f2e4c0'),('#8e2a1c','#f2e4c0'),('#f2ead3','#7a1d14')]
def ransom(t,size,off):
    o=''
    for i,ch in enumerate(t):
        bg,fg=pal[(i*3+off)%7]; fam=['E','E','I','E','O'][(i+off)%5]
        o+=f'<b style="display:inline-block;font:700 {size}px/1.18 {fam};background:{bg};color:{fg};min-width:.72em;text-align:center;padding:0 5px;margin:0 2px;transform:rotate({random.uniform(-5,5):.1f}deg) translateY({random.randint(-8,8)}px);{torn(3,5)};box-shadow:0 4px 8px #0004">{ch}</b>'
    return f'<div class=l style="margin-bottom:24px">{o}</div>'
Cc=ransom('BAYRAMINIZ',92,0)+ransom('MÜBAREK',120,2)+ransom('OLMADI',130,4)
D=('<div class=l><span style="font:700 178px/1.15 O;color:#f3e6c4;text-shadow:0 8px 16px #0009">BAYRAMINIZ</span></div>'
   '<div class=l><span style="font:700 215px/1.2 O;color:#f3e6c4;text-shadow:0 8px 16px #0009">MÜBAREK</span></div>'
   '<div class=l style="margin-top:-75px"><span style="font:700 270px/1 C;color:#eab84a;transform:rotate(-7deg);text-shadow:0 6px 10px #000b">olmadı</span></div>')
out=pathlib.Path(sys.argv[1]); out.mkdir(parents=True,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg=b.new_page(viewport={'width':1080,'height':760})
    for n,body in enumerate((A,B,Cc,D),1):
        pg.set_content(f'<style>{css}body{{margin:0;padding-top:90px;width:1080px;height:760px;box-sizing:border-box;background:transparent}}.l{{display:flex;justify-content:center;position:relative}}span{{display:inline-block}}</style>{body}')
        pg.evaluate('document.fonts.ready'); pg.screenshot(path=str(out/f'{n}.png'),omit_background=True)
    b.close()
