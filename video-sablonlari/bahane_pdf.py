# Bahane serisi metinlerini PDF yapar
import json,glob,re,html,base64,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
src=Path('icerikler/15_bahane_serisi.md').read_text()
items={t:(t,b.strip()) for t,b in (x.split('\n',1) for x in re.split(r'^# ',src,flags=re.M)[1:])}
def md(x):
    x=html.escape(x.replace('ﷺ','(s.a.v.)'),quote=False)
    x=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',x,flags=re.S)
    x=re.sub(r'\*\((.+?)\)\*',r'<i>(\1)</i>',x)
    out=[]
    for p in x.split('\n\n'):
        p='<br>'.join(re.sub(r'^> ?','',q) for q in p.split('\n'))
        out.append(f'<p>{p}</p>')
    return ''.join(out)
names=[(a.replace('ﷺ','(s.a.v.)'),b) for a,b in items.values()]
toc=''.join(f'<li>{html.escape(n,quote=False)}</li>' for n,_ in names)
body=''.join(f'<section><h2>{n+1}. {html.escape(t,quote=False)}</h2>{md(b)}</section>' for n,(t,b) in enumerate(names))
imgs=''
doc=f'''<meta charset="utf-8"><style>body{{font-family:"DejaVu Serif",serif;font-size:11.5pt;line-height:1.5;color:#1c1c1c;margin:0}}
h1{{text-align:center;color:#1f2a5c}} h2{{color:#1f2a5c;border-bottom:2px solid #e0a400;padding-bottom:4px;font-size:15pt}}
section{{break-before:page}} p{{margin:0 0 9px;break-inside:avoid}} ol{{columns:1;font-size:10.5pt;line-height:1.45}}
.img{{break-before:page;text-align:center}} .img img{{height:255mm}}</style>
<h1>Bahane Serisi</h1><ol>{toc}</ol>{body}{imgs}'''
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); g=br.new_page(); g.set_content(doc); g.evaluate('document.fonts.ready')
    g.pdf(path='icerikler/bahane_serisi.pdf',format='A4',margin=dict(top='16mm',bottom='16mm',left='18mm',right='18mm'),display_header_footer=True,header_template='<span></span>',footer_template='<div style="font-size:8px;width:100%;text-align:center"><span class="pageNumber"></span></div>')
    br.close()
print(len(names)); print('\n'.join(n for n,_ in names))
