# Gelenek ve din: kliplerdeki sessizlikleri kırpıp birleştirir, animasyon zamanlarını yeni zaman çizgisine çevirir.
# Kullanım: python3 gelenek_hazirla.py   -> ornek/gelenek_ham.mp4 + gelenek_timing.json
import json,subprocess,os
U='/root/.claude/uploads/cc4715fe-f315-5271-8587-33af6c547878/'
CLIPS=[('9fe98a92-IMG_9598.mp4','9598'),('a5a570df-IMG_9602.mp4','9602'),('b8d5ae7c-IMG_9604.mp4','9604'),('2f8d082a-IMG_9606.mp4','9606')]
TR=json.load(open('/tmp/claude-0/-home-user-Zeriya/cc4715fe-f315-5271-8587-33af6c547878/scratchpad/m/tr.json'))
DUR={'9598':46.9,'9602':24.03,'9604':40.95,'9606':65.72}
GAP,PRE,POST=0.40,0.12,0.18
LEAD={}  # giriş boşluğu yok: başlık ilk konuşmanın üstünde çıkar
# IMG_9606: sürçmeli/tekrarlı denemeler atılır; 'Ya atalarınız…' için yalnızca son temiz çekim (58.2-63.3)
KEEPW={}
# IMG_9606 elle seçilen aralıklar (nazar, 'atalarımızdan böyle gördük', '1400 yıl önce' son çekim, 'Ya atalarınız' son çekim)
EXPL={'9606':[(2.40,4.90),(5.31,12.35),(13.25,20.85),(25.72,29.25),(58.2,63.4)]}
iv=[]  # (klip, bas, bit)
for f,k in CLIPS:
    if k in EXPL:
        iv+=[(k,a,b) for a,b in EXPL[k]]; continue
    ws=[w for s in TR[k] for w in s[3]]
    if k in KEEPW: ws=[w for w in ws if any(lo<=w[1]<hi for lo,hi in KEEPW[k])]
    groups=[[ws[0]]]
    for w in ws[1:]:
        (groups[-1].append(w) if w[1]-groups[-1][-1][2]<=GAP else groups.append([w]))
    for gi,g in enumerate(groups):
        a=max(0,g[0][1]-PRE); b=min(DUR[k],g[-1][2]+POST)
        if gi==0 and k in LEAD: a=LEAD[k][0]
        iv.append((k,a,b))
# elle kesilecek yerler (ağız sürçmeleri): IMG_9604 5.62-7.42 'altınlar yaşar.. Ya.' + boşluk
CUTS={'9604':[(5.62,7.42)]}
_n=[]
for k,a,b in iv:
    for c0,c1 in CUTS.get(k,[]):
        if a<c0 and b>c1: _n.append((k,a,c0)); a=c1
    _n.append((k,a,b))
iv=_n
# başlangıç noktaları
pos=0;mp=[]
for k,a,b in iv: mp.append((k,a,b,pos)); pos+=b-a
TOTAL=pos
def M(k,t):
    for kk,a,b,p in mp:
        if kk==k and a<=t<=b: return p+t-a
    for kk,a,b,p in mp:           # boşluğa düşerse sonraki parçanın başı
        if kk==k and t<a: return p
    last=[p+b-a for kk,a,b,p in mp if kk==k and b<t]
    return last[-1] if last else TOTAL
# maddeler: (klip, gs, os, oe)
ITEMS=[('9598',7.2,12.5,16.3),('9598',16.9,19.6,22.2),('9598',22.7,26.1,28.9),('9598',29.1,32.2,35.8),('9598',37.4,41.0,45.5),
       ('9602',3.3,6.3,9.7),('9602',13.4,16.6,21.4),
       ('9604',2.4,10.4,13.9),('9604',14.5,18.5,22.7),('9604',22.7,26.9,31.7),('9604',32.3,34.9,39.7),
       ('9606',2.3,7.2,12.2),('9606',13.2,21.1,63.2)]
T=[(M(k,g),M(k,o),M(k,o),M(k,e)) for k,g,o,e in ITEMS]
T=[(g,o,o,e) for g,_,o,e in T]
T[0]=(2.8,)+T[0][1:]  # ilk simge başlık kaybolunca gelir
SUBTXT=[("Gelenek der ki: kız evlenip gitti, tarla erkek kardeşlerinde kalsın.","Ayet der ki: anne babanın bıraktığından kadınlara da pay vardır."),
("Gelenek der ki: başlık parası babaya verilir.","Ayet der ki: mehir kadının kendisinindir."),
("Gelenek der ki: babası kızı verdi, iş bitti.","Hadis der ki: kızın izni alınmadan evlendirilmez."),
("Gelenek der ki: inşallah oğlan olur.","Ayet böyle anlatır: kız doğunca yüzü kararan babayı kınar."),
("Gelenek der ki: dul kadın bir damgadır.","Sünnette ise: Peygamber Efendimiz'in evlendiği ilk kadın, dul bir kadındı."),
("Gelenek der ki: kız okuyup ne olacak?","Hadis der ki: ilim öğrenmek her Müslüman'a farzdır."),
("Gelenek der ki: kadının camide ne işi var?",None)]
SUBS=[]
for n,((k,g,o,e),(gt,ot)) in enumerate(zip(ITEMS[:7],SUBTXT)):
    SUBS.append([round(M(k,g),2),round(M(k,o),2),gt])
    if ot: SUBS.append([round(M(k,o),2),round(M(k,e)+0.15,2),ot])
EXTRA=[('9602',16.6,19.4,"Hadis der ki: Allah'ın kadın kullarını"),('9602',19.4,21.6,"Allah'ın mescitlerinden men etmeyin."),
('9604',2.4,5.8,"Gelenek der ki: borç harç düğün yapılır,"),('9604',5.8,10.4,"altınlar yarışır, gösterişler yapılır."),('9604',10.4,14.0,"Hadis der ki: en bereketli nikâh, masrafı en az olandır."),
('9604',14.5,18.5,"Gelenek der ki: cenaze evi, taziyeye gelenlere yemek verir."),('9604',18.5,22.8,"Sünnette ise: cenazeye gelenler, taziye evine yemek getirir."),
('9604',22.7,26.9,"Gelenek der ki: devletin malı deniz, yemeyen domuz."),('9604',26.9,29.5,"Ayet der ki: kim bir şey aşırırsa,"),('9604',29.5,31.9,"kıyamet günü aşırdığı şeyle gelir."),
('9604',32.3,34.9,"Gelenek der ki: töremiz böyle."),('9604',34.9,37.2,"Ayet der ki: kim bir cana kıyarsa,"),('9604',37.2,39.9,"bütün insanları öldürmüş gibi olur."),
('9606',2.3,7.2,"Gelenek der ki: bebeğe nazar boncuğu, kapıya as."),('9606',7.2,9.6,"Hadis der ki: nazar haktır,"),('9606',9.6,11.3,"ama onu koruyan boncuk değil,"),('9606',11.3,12.3,"Felak ve Nâs."),
('9606',13.2,18.6,"Ve en sonunda, bunların hepsini savunurken kullandığımız o cümle:"),('9606',18.7,21.0,"“Atalarımızdan böyle gördük.”"),
('9606',21.1,29.1,"Kur'an bu cümleye 1400 yıl önce cevap vermiş:"),('9606',58.2,63.3,"Ya atalarınız hiçbir şey düşünmeyen ve doğru yolu bulmayan kimselerse?")]
for k,a,b,t in EXTRA: SUBS.append([round(M(k,a),2),round(M(k,b),2),t])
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
