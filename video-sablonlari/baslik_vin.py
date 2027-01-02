import base64,pathlib
from playwright.sync_api import sync_playwright
F=pathlib.Path('/home/user/Zeriya/video-sablonlari/fonts')
def face(fam,name):
    o=''
    for sub,rng in [x for x in (('latin','U+0000-00FF,U+0131'),('latin-ext','U+0100-0130,U+0132-024F')) if (F/f'{name}-{x[0]}-400-normal.woff2').exists()]:
        b=base64.b64encode((F/f'{name}-{sub}-400-normal.woff2').read_bytes()).decode()
        o+=f"@font-face{{font-family:{fam};src:url(data:font/woff2;base64,{b});unicode-range:{rng}}}"
    return o
html=f"""<style>{face('A','abril-fatface')}{face('M','monoton')}
body{{margin:0;width:1080px;height:760px;background:transparent}}
div{{position:absolute;white-space:nowrap;line-height:1}}
#a{{font-family:A;font-size:190px;color:#fff;left:0;width:1080px;text-align:center;top:110px;text-shadow:0 4px 18px rgba(0,0,0,.45)}}
#b,#c{{font-family:M;color:#f7dc3e;left:0;width:1080px;text-align:center;font-size:118px;-webkit-text-stroke:2px #f7dc3e;text-shadow:0 3px 10px rgba(0,0,0,.65)}}
#b{{top:345px}}#c{{top:485px}}</style><div id=a>Bayramınız</div><div id=b>MÜBAREK</div><div id=c>OLMADI</div>"""
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');pg=br.new_page(viewport={'width':1080,'height':760})
    pg.set_content(html);pg.evaluate('document.fonts.ready');pg.screenshot(path='/tmp/claude-0/s/086437072429/scratchpad/vin.png',omit_background=True);br.close()
