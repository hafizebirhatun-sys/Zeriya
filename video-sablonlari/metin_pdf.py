# Sohbette yazılan video metinlerini tek PDF yapar (transkriptten okur)
import json,glob,re,html,base64,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
f=glob.glob('/root/.claude/projects/-home-user-Zeriya/cc4715fe-*.jsonl')[0]
items={}
for i,l in enumerate(open(f)):
    d=json.loads(l)
    if d.get('type')!='assistant' or i<811: continue
    for c in d['message'].get('content',[]):
        if c.get('type')!='text': continue
        t=c['text'].strip(); x=re.search(r'^\*\*"[^*\n]+"\*\*(?: \([^)\n]*\))?[ \t]*$',t,re.M); s=x.start() if x else -1
        if s<0 or s>450 or (s and t[s-1]!='\n'): continue
        t=t[s:]
        t=re.split(r'\n\n(?=\*\*Çekim|Son cümleni|Çekerken kameraya|Çay kısmı|"Geçen gün|"Ben de dedim"|"Ben bilirim"|Son iki kelime|Bunu da video|Sondaki soru|Yaklaşık|Ayet Kâf|İsimler örnek|Ekran görüntüsündeki)',t)[0]
        m=re.match(r'\*\*"([^*\n]+)"\*\*(?: \([^)\n]*\))?\s*\n',t)
        if not m: continue
        title=m.group(1)
        key=title+('|'+re.search(r'Bugünün ayeti: (.*)',t).group(1) if 'Bugünün ayeti' in t else '')
        items.pop(key,None); items[key]=(title,t[t.find('\n'):].strip())
# yalnız dosyada duran bahane serisi metinleri
for x in re.split(r'^# ',Path('icerikler/15_bahane_serisi.md').read_text()+Path('icerikler/16_reels.md').read_text(),flags=re.M)[1:]:
    t,b=x.split('\n',1); items.setdefault(t,(t,b.strip()))
t,b=items['Sevdiğini Kurtaramadığında']
a=b.index('Kurtaramadıklarınız için')
items['Sevdiğini Kurtaramadığında']=(t,b[:a]+'Kurtaramadıklarınız için kendinize kızmayın. Onlar hâlâ yaşıyorsa hikâye bitmedi. Elinizde hâlâ onların adıyla açtığınız o el var.\n\n**Vazgeçme. Yalvar.**')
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
for n in ['sabir','sukur','yil','haber']:
    p=Path(f'video-sablonlari/ornek/{n}_defter.png')
    imgs+=f'<div class="img"><img src="data:image/png;base64,{base64.b64encode(p.read_bytes()).decode()}"></div>'
doc=f'''<meta charset="utf-8"><style>body{{font-family:"DejaVu Serif",serif;font-size:11.5pt;line-height:1.5;color:#1c1c1c;margin:0}}
h1{{text-align:center;color:#1f2a5c}} h2{{color:#1f2a5c;border-bottom:2px solid #e0a400;padding-bottom:4px;font-size:15pt}}
section{{break-before:page}} p{{margin:0 0 9px;break-inside:avoid}} ol{{columns:1;font-size:10.5pt;line-height:1.45}}
.img{{break-before:page;text-align:center}} .img img{{height:255mm}}</style>
<h1>Video Metinleri</h1><ol>{toc}</ol>{body}{imgs}'''
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); g=br.new_page(); g.set_content(doc); g.evaluate('document.fonts.ready')
    g.pdf(path='icerikler/video_metinleri.pdf',format='A4',margin=dict(top='16mm',bottom='16mm',left='18mm',right='18mm'),display_header_footer=True,header_template='<span></span>',footer_template='<div style="font-size:8px;width:100%;text-align:center"><span class="pageNumber"></span></div>')
    br.close()
print(len(names)); print('\n'.join(n for n,_ in names))
