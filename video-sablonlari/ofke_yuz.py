# Yüz ortada kalsın: paneller ve tulum üst bantta (y 90-580), altyazı altta. Renkler özgün kâğıt stili.
import re,sys
h=open('ofke_anim.html',encoding='utf-8').read()
css,rest=h.split('</style>',1)
# tulum sağ üst köşeye
css=re.sub(r'#tulum\{position:absolute;left:\d+px;top:\d+px;width:\d+px',"#tulum{position:absolute;left:770px;top:70px;width:240px",css)
css=css.replace("padding:40px 50px","padding:26px 34px").replace("font:700 90px 'EB Garamond'","font:700 66px 'EB Garamond'").replace("width:70px;text-align:center","width:52px;text-align:center")
css=css.replace("top:1500px","top:1470px")
# metin boyutlarını küçült (yalnızca panellerde)
def sc(m): return f"font-size:{round(int(m.group(1))*0.74)}px"
rest=re.sub(r'font-size:(\d+)px',sc,rest)
# paneller üst banda, tulumun solunda
rest=re.sub(r'left:\d+px;right:\d+px;top:\d+px',"left:40px;right:330px;top:90px",rest)
rest=rest.replace('left:70px;top:\d+px','left:40px;top:90px')
css=css.replace(".step{display:flex;align-items:center;gap:26px;margin:14px 0",".step{display:flex;align-items:center;gap:20px;margin:8px 0")
# önizleme: siluet; overlay: şeffaf
sil='''<svg id="sil" viewBox="0 0 320 660" style="position:absolute;left:50%;top:620px;width:560px;margin-left:-280px;opacity:.85"><g fill="#3e3430"><ellipse cx="160" cy="120" rx="95" ry="112"/><path d="M10 660 C 10 380, 60 260, 160 255 C 260 260, 310 380, 310 660 Z"/></g></svg><div style="position:absolute;left:0;right:0;top:1180px;text-align:center;font:500 30px 'EB Garamond';color:rgba(255,245,230,.55);letter-spacing:2px">· SENİN GÖRÜNTÜN BURADA OLACAK ·</div>'''
prev=css+'</style>'+rest.replace('<div id="bg"></div>','<div id="bg"></div>'+sil)
open('ofke_yuz_onizleme.html','w',encoding='utf-8').write(prev)
ov=css.replace('background:#000','background:transparent')+'</style>'+rest.replace('<div id="bg"></div>','')
open('ofke_yuz_overlay.html','w',encoding='utf-8').write(ov)
print('ok')
