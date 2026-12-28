# Gelenek ve din: kliplerdeki sessizlikleri kırpıp birleştirir, animasyon zamanlarını yeni zaman çizgisine çevirir.
# Kullanım: python3 gelenek_hazirla.py   -> ornek/gelenek_ham.mp4 + gelenek_timing.json
import json,subprocess,os
U='/root/.claude/uploads/cc4715fe-f315-5271-8587-33af6c547878/'
CLIPS=[('9fe98a92-IMG_9598.mp4','9598'),('a5a570df-IMG_9602.mp4','9602')]
TR=json.load(open('/tmp/claude-0/-home-user-Zeriya/cc4715fe-f315-5271-8587-33af6c547878/scratchpad/m/tr.json'))
DUR={'9598':46.9,'9602':24.03}
GAP,PRE,POST=0.40,0.12,0.18
LEAD={'9598':(4.7,7.08)}  # başlık için konuşmasız kısa giriş
iv=[]  # (klip, bas, bit)
for f,k in CLIPS:
    ws=[w for s in TR[k] for w in s[3]]
    groups=[[ws[0]]]
    for w in ws[1:]:
        (groups[-1].append(w) if w[1]-groups[-1][-1][2]<=GAP else groups.append([w]))
    for gi,g in enumerate(groups):
        a=max(0,g[0][1]-PRE); b=min(DUR[k],g[-1][2]+POST)
        if gi==0 and k in LEAD: a=LEAD[k][0]
        iv.append((k,a,b))
# başlangıç noktaları
pos=0;mp=[]
for k,a,b in iv: mp.append((k,a,b,pos)); pos+=b-a
TOTAL=pos
def M(k,t):
    for kk,a,b,p in mp:
        if kk==k and a<=t<=b: return p+t-a
    for kk,a,b,p in mp:           # boşluğa düşerse sonraki parçanın başı
        if kk==k and t<a: return p
    return TOTAL
# maddeler: (klip, gs, os, oe)
ITEMS=[('9598',7.2,12.5,16.3),('9598',16.9,19.6,22.2),('9598',22.7,26.1,28.9),('9598',29.1,32.2,35.8),('9598',37.4,41.0,45.5),
       ('9602',3.3,6.3,9.7),('9602',13.4,16.6,21.4)]
T=[(M(k,g),M(k,o),M(k,o),M(k,e)) for k,g,o,e in ITEMS]
T=[(g,o,o,e) for g,_,o,e in T]
SUBTXT=[("Gelenek der ki: kız evlenip gitti, tarla erkek kardeşlerinde kalsın.","Ayet der ki: anne babanın bıraktığından kadınlara da pay vardır."),
("Gelenek der ki: başlık parası babaya verilir.","Ayet der ki: mehir kadının kendisinindir."),
("Gelenek der ki: babası kızı verdi, iş bitti.","Hadis der ki: kızın izni alınmadan evlendirilmez."),
("Gelenek der ki: inşallah oğlan olur.","Ayet böyle anlatır: kız doğunca yüzü kararan babayı kınar."),
("Gelenek der ki: dul kadın bir damgadır.","Sünnette ise: Peygamber Efendimiz'in evlendiği ilk kadın, dul bir kadındı."),
("Gelenek der ki: kız okuyup ne olacak?","Hadis der ki: ilim öğrenmek her Müslüman'a farzdır."),
("Gelenek der ki: kadının camide ne işi var?",None)]
SUBS=[]
for n,((k,g,o,e),(gt,ot)) in enumerate(zip(ITEMS,SUBTXT)):
    SUBS.append([round(M(k,g),2),round(M(k,o),2),gt])
    if ot: SUBS.append([round(M(k,o),2),round(M(k,e)+0.15,2),ot])
SUBS+= [[round(M('9602',16.6),2),round(M('9602',19.4),2),"Hadis der ki: Allah'ın kadın kullarını"],[round(M('9602',19.4),2),round(M('9602',21.4)+0.2,2),"Allah'ın mescitlerinden men etmeyin."]]
json.dump({'T':T,'SUBS':SUBS,'END':TOTAL},open('gelenek_timing.json','w'),ensure_ascii=False)
# ffmpeg birleştirme
inp=[];fc=[]
for i,(k,a,b,p) in enumerate(mp):
    f=[x for x,kk in CLIPS if kk==k][0]
    inp+=['-i',U+f]
    fc.append(f"[{i}:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS,fps=30,scale=1080:1920,setsar=1[v{i}];[{i}:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,aresample=44100,afade=t=in:d=0.02,afade=t=out:st={b-a-0.02:.3f}:d=0.02[a{i}]")
cat=''.join(f'[v{i}][a{i}]' for i in range(len(mp)))+f'concat=n={len(mp)}:v=1:a=1[v][a]'
os.makedirs('ornek',exist_ok=True)
subprocess.run(['ffmpeg','-y','-loglevel','error']+inp+['-filter_complex',';'.join(fc)+';'+cat,'-map','[v]','-map','[a]','-c:v','libx264','-crf','17','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','ornek/gelenek_ham.mp4'],check=True)
print('toplam',round(TOTAL,2),'parça',len(mp)); print(T); 
