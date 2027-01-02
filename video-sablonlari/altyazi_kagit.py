# "Sadece Sorduk" tam hâl: yarım "siz" kesilir; kesme harfli düşen başlık + kâğıt alt yazı
import base64,pathlib,subprocess,sys
from playwright.sync_api import sync_playwright
H=pathlib.Path(__file__).resolve().parent; F=H/'fonts'; W=pathlib.Path(sys.argv[1]); W.mkdir(parents=True,exist_ok=True)
C="""0.94 Bir bayram sabahı
2.30 Elif mutfakta musluğu açıyor.
4.54 Ama bulaşık için değil,
6.70 ağladığı duyulmasın diye.
9.06 Siz ne yaptınız?
10.76 “Sadece sorduk” dediniz.
12.74 Ya işte senin
13.72 neden çocuğun olmuyor?
16.20 Yani sıkıntı sende mi,
17.38 eşinde mi?
18.82 Sonra dönüp burada dediniz ki:
20.78 “Sen o kadar üniversite okudun,
22.90 hâlâ iş bulamadın mı yani?
24.84 Hâlâ işsiz misin?”
25.78 Sonra Ayşe’ye:
27.36 “Sen biraz kilo mu aldın Ayşe?”
30.50 Sonra dönüp dediniz ki:
32.34 “Ya ne zararı var ki yani?
34.34 Akrabalık böyle olmuyor mu zaten?”
37.08 Biraz merak, biraz şaka,
39.18 biraz da “senin iyiliğin için”.
41.14 Oysa o soruların her biri
43.76 bir yaraya değiyor.
45.64 Biri üç yıldır belki
46.88 çocuk tedavisi görüyor.
48.94 Belki daha yeni
49.92 yüzüğünü çıkardı.
51.62 Belki biri otuz yere başvurdu,
54.14 otuzunda da ses çıkmadı.
55.60 Belki biri o sabah
56.90 kilosundan dolayı
58.42 aynaya bakamadı.
59.96 Ve hepsi size gülümsüyor.
62.30 Size diyor ki
62.84 “Kısmet, inşallah.”
64.44 Sonra musluğu açıp ağlıyor.
66.80 Siz ise çayınızı içip
68.38 unutuyorsunuz.
69.50 O ise gelecek bayram
71.24 size gelmemek için
72.46 bahane arıyor.
73.68 Efendimiz buyurur ki:
75.34 “Ya hayır söyle ya sus.”
77.06 Biz ikisini de yapamıyoruz.
79.32 Yine de bırak,
80.06 meraklı sansınlar sizi.
81.52 Ama bu sefer
82.52 merakınız başka olsun.
84.72 Yani “Ne zaman?” değil,
86.92 “Nasılsın? İyi misin?”
88.92 “Ya seni çok özledik,
90.42 çok uzun zaman oldu görüşmeyeli.”
94.16 Ve sonra sus.
96.00 Ve gerçekten dinle."""
cap=[(float(l.split(' ',1)[0]),l.split(' ',1)[1]) for l in C.split('\n')]
cap[0]=(0.0,cap[0][1]); END=97.42
def face(sub,rng):
    b=base64.b64encode((F/f'cormorant-garamond-{sub}-700-italic.woff2').read_bytes()).decode()
    return f"@font-face{{font-family:G;font-weight:700;font-style:italic;src:url(data:font/woff2;base64,{b});unicode-range:{rng}}}"
css=face('latin','U+0000-00FF,U+0131,U+2018-201D')+face('latin-ext','U+0100-0130,U+0132-024F')
clip='polygon(0 12%,8% 4%,21% 9%,37% 2%,52% 8%,68% 3%,83% 9%,94% 3%,100% 11%,99% 52%,100% 90%,90% 97%,76% 91%,61% 98%,45% 92%,29% 97%,14% 91%,1% 95%,2% 55%)'
base=f'<style>{css}body{{margin:0;width:1080px;height:420px;display:flex;align-items:center;justify-content:center}}div{{max-width:860px;text-align:center;font:italic 700 74px/1.08 G;color:#2c1a0f;background:#f2ead3;padding:30px 46px;clip-path:{clip}}}</style>'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg=b.new_page(viewport={'width':1080,'height':420})
    pg.set_content(base+'<div></div>'); pg.screenshot(path=str(W/'bos.png'),omit_background=True)
    for i,(t,s) in enumerate(cap):
        pg.set_content(base+f'<div>{s}</div>'); pg.evaluate('document.fonts.ready'); pg.screenshot(path=str(W/f'{i:02d}.png'),omit_background=True)
    k=(H/'baslik_kolaj.py').read_text()
    ns={'base64':base64,'F':F,'random':__import__('random')}; ns['random'].seed(4)
    exec(k[k.index('def face'):k.index('B=(line')],ns); exec(k[k.index('pal=['):k.index("D=('<div")],ns)
    tp=b.new_page(viewport={'width':1080,'height':1920})
    tp.set_content(f"<style>{ns['css']}body{{margin:0;padding-top:230px;width:1080px;height:1920px;box-sizing:border-box;overflow:hidden;background:transparent}}.l{{display:flex;justify-content:center}}#w b{{will-change:transform}}</style><div id=w>{ns['Cc']}</div>")
    tp.evaluate("""()=>{const L=[...document.querySelectorAll('#w b')],n=L.length;L.forEach(e=>e.dataset.t=e.style.transform);
    const back=p=>1+2.4*Math.pow(p-1,3)+1.4*Math.pow(p-1,2);
    window.frame=t=>{L.forEach((e,i)=>{const p=Math.min(1,Math.max(0,(t-((i*7)%n)*0.032)/0.75)),k=1-back(p);
    e.style.transform=`translate(${((i*53)%11-5)*45*k}px,${-(900+(i*37)%250)*k}px) rotate(${((i*29)%9-4)*14*k}deg) `+e.dataset.t;e.style.opacity=p>0?1:0});
    document.getElementById('w').style.opacity=t<3.9?1:Math.max(0,1-(t-3.9)/0.4)}}""")
    tp.evaluate('document.fonts.ready'); (W/'baslik').mkdir(exist_ok=True)
    for i in range(260):
        tp.evaluate(f'frame({i/60})'); tp.screenshot(path=str(W/'baslik'/f'{i:04d}.png'),omit_background=True)
    b.close()
lst=[]
for i,(t,s) in enumerate(cap):
    e=cap[i+1][0] if i+1<len(cap) else END
    if i==0: lst.append("file 'bos.png'\nduration 4.540")
    if t<4.5: continue
    lst.append(f"file '{i:02d}.png'\nduration {e-t:.3f}")
(W/'l.txt').write_text('\n'.join(lst)+f"\nfile '{len(cap)-1:02d}.png'\n")
fc=("[0:v]split[a][b];[a]trim=0:66.7,setpts=PTS-STARTPTS[v0];[b]trim=start=67.95,setpts=PTS-STARTPTS[v1];"
    "[0:a]asplit[c][d];[c]atrim=0:66.7,asetpts=PTS-STARTPTS,afade=t=out:st=66.688:d=0.012[a0];[d]atrim=start=67.95,asetpts=PTS-STARTPTS,afade=t=in:d=0.012[a1];"
    "[v0][a0][v1][a1]concat=n=2:v=1:a=1[j][au];[1:v]fps=60,format=rgba[s];[j][s]overlay=0:250:eof_action=repeat[k];[k][2:v]overlay=0:0:eof_action=pass,format=yuv420p[v]")
out=str(H/'ornek'/'sadece_sorduk_altyazili.mp4')
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',str(H/'ornek'/'sadece_sorduk_1080.mp4'),'-f','concat','-safe','0','-i',str(W/'l.txt'),'-framerate','60','-i',str(W/'baslik'/'%04d.png'),'-filter_complex',fc,'-map','[v]','-map','[au]','-t',str(END),'-c:v','libx264','-preset','medium','-crf','19','-maxrate','4500k','-bufsize','9M','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-b:a','160k','-movflags','+faststart',out],check=True)
subprocess.run(['ffprobe','-v','error','-show_entries','format=duration,size:stream=width,height','-of','compact',out])
