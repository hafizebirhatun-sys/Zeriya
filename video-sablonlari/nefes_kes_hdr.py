import wave,numpy as np,json,subprocess,glob
S='/tmp/claude-0/s/086437072429/scratchpad/v/'; U='/root/.claude/uploads/cc4715fe-f315-5271-8587-33af6c547878/'
SRC={'9780':U+'36384e3b-IMG_9780.mp4','9783':U+'a845e0b1-IMG_9783.mp4','9786':U+'8a673d15-IMG_9786.mp4','9789':U+'81af0eb3-IMG_9789.mp4'}
def intervals(n):
    w=wave.open(S+f'IMG_{n}.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
    h=160; r=np.array([np.sqrt(np.mean(a[i:i+h]**2)) for i in range(0,len(a)-h,h)]); r=np.convolve(r,np.ones(7)/7,'same')
    fl,ld=np.percentile(r,8),np.percentile(r,92); th=fl+(ld-fl)*0.11
    words=json.load(open(S+f'IMG_{n}.json'))
    keep=np.zeros(len(r),bool)
    for s,e,t in words:
        if n=='9786' and t.startswith('tamam'): continue
        keep[int(max(0,s-.12)*100):int((e+.12)*100)]=True
    # kelime aralıklarındaki sessizlikleri de at (0.26 sn'den uzun)
    q=r<th; i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]: j+=1
            if j-i>26: keep[i+9:j-9]=False
            i=j
        else: i+=1
    # takılma: "tam(am)" ve boşa söylenen "de"
    if n=='9786': keep[770:848]=False; keep[2352:2436]=False
    iv=[]; i=0
    while i<len(keep):
        if keep[i]:
            j=i
            while j<len(keep) and keep[j]: j+=1
            if j-i>12: iv.append((int(i*.6)/60, int(np.ceil(j*.6))/60))
            i=j
        else: i+=1
    return iv
IV={n:intervals(n) for n in SRC}
for n,v in IV.items(): print(n,len(v),'parça',round(sum(e-s for s,e in v),1),'sn')
D=S.replace('v/','drive/')
def render(order,out):
    cmd=['ffmpeg','-y','-loglevel','error']; fc=[]; lab=''
    for k,n in enumerate(order):
        cmd+=['-i',D+f'IMG_{n}.mov']; m=len(IV[n])
        fc.append(f'[{k}:v:0]fps=60,split={m}'+''.join(f'[sv{k}_{i}]' for i in range(m)))
        fc.append(f'[{k}:a:0]aresample=48000,aformat=channel_layouts=stereo,asplit={m}'+''.join(f'[sa{k}_{i}]' for i in range(m)))
        for i,(s,e) in enumerate(IV[n]):
            d=e-s
            fc.append(f'[sv{k}_{i}]trim=start={s}:end={e},setpts=PTS-STARTPTS[v{k}_{i}]')
            fc.append(f'[sa{k}_{i}]atrim=start={s}:end={e},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={d-.012}:d=0.012[a{k}_{i}]')
            lab+=f'[v{k}_{i}][a{k}_{i}]'
    fc.append(lab+f'concat=n={sum(len(IV[n]) for n in order)}:v=1:a=1[vv][a]')
    # HLG HDR -> normal (bt709) renk
    fc.append('[vv]zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:rin=tv:t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=saturation=0.92:gamma=1.15,setsar=1[v]')
    cmd+=['-filter_complex',';'.join(fc),'-map','[v]','-map','[a]','-c:v','libx264','-preset','medium','-crf','18','-maxrate','7M','-bufsize','14M','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart',out]
    subprocess.run(cmd,check=True)
    subprocess.run(['ffprobe','-v','error','-show_entries','format=duration,size:stream=width,height,r_frame_rate','-of','compact',out])
render(['9780','9783','9786'],'/home/user/Zeriya/video-sablonlari/ornek/sadece_sorduk_1080.mp4')
