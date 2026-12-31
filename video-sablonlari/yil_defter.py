# "Yıl mı bitti, ömür mü?" defter sayfası -> ornek/yil_defter.png
from pathlib import Path
from playwright.sync_api import sync_playwright
d=Path(__file__).parent.resolve()
css=(d/'fonts/local.css').read_text()
rows=[('Gece yarısını<br>sayar.','Geçen ömrünü<br>sayar.'),
('“Yeni yıl bana<br>ne getirecek?” der.','“Ben bu yıl<br>ne götürdüm?” der.'),
('Uzun bir hedef<br>listesi yazar.','Küçük ama devamlı<br>bir amel seçer.'),
('Kırdıklarını<br>eski yılda bırakır.','Gidip<br>helallik ister.'),
('“Seneye<br>başlarım” der.','Bu gece iki rekât<br>ile başlar.'),
('Takvimi<br>değiştirir.','Kendini<br>değiştirir.')]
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
</style><div class="m"></div><div class="wrap"><h1>YIL MI BİTTİ,<br><u>ÖMÜR MÜ?</u></h1>
<div class="row head"><div>Takvime bakan</div><div>Kendine bakan</div></div>{r}
<div class="q">“Herkes yarın için<br>ne hazırladığına baksın.” <br>(Haşr, 18)</div>
<div class="f">Bir yıl daha kazanmadık,<br>bir yılımız daha gitti.</div></div>'''
tmp=d/'_yil.html'; tmp.write_text(html)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); g=b.new_page(viewport={'width':1080,'height':1920})
    g.goto(tmp.as_uri()); g.evaluate('document.fonts.ready'); g.wait_for_timeout(500)
    print('yükseklik',g.evaluate('document.querySelector(".wrap").offsetHeight'))
    g.screenshot(path=str(d/'ornek/yil_defter.png')); b.close()
tmp.unlink()
