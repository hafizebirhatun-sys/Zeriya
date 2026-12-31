# "Şükreden mi, kıyaslayan mı?" defter sayfası -> ornek/sukur_defter.png
from pathlib import Path
from playwright.sync_api import sync_playwright
d=Path(__file__).parent.resolve()
css=(d/'fonts/local.css').read_text()
rows=[('Başkasının evine<br>bakıp iç çeker.','Kendi sofrasına<br>bakıp “elhamdülillah” der.'),
('“Onda var,<br>bende niye yok?” der.','“Allah ona da<br>bereket versin” der.'),
('Telefonu kapatınca<br>içi daralır.','Elindekini sayınca<br>içi genişler.'),
('Başkasının vitrinini<br>hayat sanır.','Herkesin görünmeyen<br>bir imtihanı olduğunu bilir.'),
('Kaybedince<br>kıymet bilir.','Elindeyken<br>kıymet bilir.'),
('Hep bir sonrakini<br>bekler.','Bugünün nimetini<br>kaçırmaz.')]
r=''.join(f'<div class="row"><div>{a}</div><div>{b}</div></div>' for a,b in rows)
html=f'''<base href="{d.as_uri()}/"><meta charset="utf-8"><style>{css}
body{{margin:0;width:1080px;height:1920px;font-family:Caveat;font-weight:500;color:#1f2a5c;
background:#fbf7ea repeating-linear-gradient(transparent 0 63px,#c9d6ea 63px 65px)}}
.wrap{{padding:120px 50px 0 110px}} .m{{position:absolute;left:80px;top:0;bottom:0;width:3px;background:#e39a9a}}
h1{{font-size:88px;text-align:center;margin:0 0 50px;font-weight:700;line-height:1}}
h1 u{{text-decoration-color:#e0a400;text-decoration-thickness:10px;text-underline-offset:10px}}
.row{{display:grid;grid-template-columns:1fr 1fr;font-size:50px;line-height:56px}}
.row>div{{padding:20px 18px;border-bottom:3px dashed #8a93b5}} .row>div+div{{border-left:4px solid #1f2a5c}}
.head div{{font-size:62px;font-weight:700;text-align:center}} .head div:first-child{{color:#b3392f}} .head div+div{{color:#2e6b3a}}
.q{{text-align:center;font-size:52px;margin-top:40px;line-height:60px}} .f{{text-align:center;font-size:64px;font-weight:700;margin-top:30px;line-height:70px}}
</style><div class="m"></div><div class="wrap"><h1>ŞÜKREDEN Mİ,<br><u>KIYASLAYAN MI?</u></h1>
<div class="row head"><div>Kıyaslayan</div><div>Şükreden</div></div>{r}
<div class="q">“Eğer şükrederseniz,<br>elbette size artırırım.” <br>(İbrâhîm, 7)</div>
<div class="f">Huzur, çok şeye sahip olmak değil;<br>olanı görebilmektir.</div></div>'''
tmp=d/'_sukur.html'; tmp.write_text(html)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); g=b.new_page(viewport={'width':1080,'height':1920})
    g.goto(tmp.as_uri()); g.evaluate('document.fonts.ready'); g.wait_for_timeout(500)
    print('yükseklik',g.evaluate('document.querySelector(".wrap").offsetHeight'))
    g.screenshot(path=str(d/'ornek/sukur_defter.png')); b.close()
tmp.unlink()
