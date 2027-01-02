# Son video: asıl HDR çekimler -> kesimler -> fazla "siz" -> papatyalı alt yazı + düşen kesme harf başlık
import sys,subprocess,pathlib
from playwright.sync_api import sync_playwright
H=pathlib.Path(__file__).resolve().parent; sys.path.insert(0,str(H))
from altyazi_papatya import html
S=pathlib.Path('/tmp/claude-0/s/086437072429/scratchpad'); W=S/'son'; W.mkdir(exist_ok=True)
a=(H/'altyazi_kagit.py').read_text()
C=a[a.index('C="""')+5:a.index('"""\ncap=')]
cap=[(float(l.split(' ',1)[0]),l.split(' ',1)[1]) for l in C.split('\n')]; END=97.42
# 2. tur: 1,2,4,5 numaralı yerler çıkar (3 kalır); kesim sınırındaki yazılar düzeltilir
d={22.90:(22.85,'“Hâlâ iş bulamadın mı yani?”'),25.78:None,27.36:(27.20,'“Sen biraz kilo mu aldın Ayşe?”'),51.62:(51.40,'Belki biri otuz yere başvurdu,')}
cap=[d.get(t,(t,x)) for t,x in cap if d.get(t,(t,x)) is not None]
SIL=[(15.35,22.88),(24.70,27.20),(48.45,51.40),(78.55,81.80)]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg=b.new_page(viewport={'width':1080,'height':420})
    pg.set_content('<body></body>'); pg.screenshot(path=str(W/'bos.png'),omit_background=True)
    for i,(t,s) in enumerate(cap):
        pg.set_content(html(s)); pg.evaluate('document.fonts.ready'); pg.screenshot(path=str(W/f'{i:02d}.png'),omit_background=True)
    b.close()
lst=["file 'bos.png'",f'duration {cap[0][0]:.3f}']
for i,(t,s) in enumerate(cap):
    e=cap[i+1][0] if i+1<len(cap) else END
    lst+=[f"file '{i:02d}.png'",f'duration {e-t:.3f}']
(W/'l.txt').write_text('\n'.join(lst+[f"file '{len(cap)-1:02d}.png'"])+'\n')
import baslik_bayram; baslik_bayram.kareler(W/'baslik2')
# başlık ekrandayken alt yazı gösterilmez
bas=4.54; lst=["file 'bos.png'",f'duration {bas:.3f}']
for i,(t,s) in enumerate(cap):
    e=cap[i+1][0] if i+1<len(cap) else END
    if e>bas: lst+=[f"file '{i:02d}.png'",f'duration {e-max(t,bas):.3f}']
(W/'l.txt').write_text('\n'.join(lst+[f"file '{len(cap)-1:02d}.png'"])+'\n')
# kesim ve renk zinciri cut_hd.py'den
c=(S/'v'/'cut_hd.py').read_text(); c=c[:c.rindex('render([')]
c=c.replace("    cmd+=['-filter_complex'","    return cmd,fc\n    cmd+=['-filter_complex'")
ns={}; exec(c,ns)
cmd,fc=ns['render'](['9780','9783','9786'],'x')
fc[-1]=fc[-1].replace('setsar=1[v]','setsar=1[renk]')
cmd+=['-f','concat','-safe','0','-i',str(W/'l.txt'),'-framerate','60','-i',str(W/'baslik2'/'%04d.png')]
fc+=["[renk]split[p][q]","[p]trim=0:66.7,setpts=PTS-STARTPTS[v0]","[q]trim=start=67.95,setpts=PTS-STARTPTS[v1]",
     "[a]asplit[r][s]","[r]atrim=0:66.7,asetpts=PTS-STARTPTS,afade=t=out:st=66.688:d=0.012[a0]","[s]atrim=start=67.95,asetpts=PTS-STARTPTS,afade=t=in:d=0.012[a1]",
     "[v0][a0][v1][a1]concat=n=2:v=1:a=1[j][au]","[3:v]fps=60,format=rgba[sub]","[j][sub]overlay=0:1100:eof_action=repeat[k]",
     "[k][4:v]overlay=0:0:eof_action=pass,format=yuv420p[tam]"]
K=[]; x=0
for a0,b0 in SIL: K.append((x,a0)); x=b0
K.append((x,END)); n=len(K)
fc+=[f"[tam]split={n}"+''.join(f"[tv{i}]" for i in range(n)), f"[au]asplit={n}"+''.join(f"[ta{i}]" for i in range(n))]
for i,(a0,b0) in enumerate(K):
    fc+=[f"[tv{i}]trim=start={a0}:end={b0},setpts=PTS-STARTPTS[kv{i}]",
         f"[ta{i}]atrim=start={a0}:end={b0},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={b0-a0-0.012:.3f}:d=0.012[ka{i}]"]
fc+=[''.join(f"[kv{i}][ka{i}]" for i in range(n))+f"concat=n={n}:v=1:a=1[v][son]"]
out=str(H/'ornek'/'sadece_sorduk_son3.mp4')
cmd+=['-filter_complex',';'.join(fc),'-map','[v]','-map','[son]','-c:v','libx264','-preset','medium','-crf','18','-maxrate','7M','-bufsize','14M','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart',out]
subprocess.run(cmd,check=True)
subprocess.run(['ffprobe','-v','error','-show_entries','format=duration,size:stream=width,height,r_frame_rate','-of','compact',out])
