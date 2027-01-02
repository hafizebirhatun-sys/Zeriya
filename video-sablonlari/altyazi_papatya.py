# Papatyalı, yeşil bantlı krem yırtık kâğıt alt yazı (HTML parçası)
import base64,pathlib,random
F=pathlib.Path(__file__).resolve().parent/'fonts'
def face(sub,rng):
    b=base64.b64encode((F/f'patrick-hand-{sub}-400-normal.woff2').read_bytes()).decode()
    return f"@font-face{{font-family:P;src:url(data:font/woff2;base64,{b});unicode-range:{rng}}}"
random.seed(7)
pts=[f'{i*100/16:.1f}% {random.uniform(0,9):.1f}%' for i in range(17)]+[f'{i*100/16:.1f}% {100-random.uniform(0,9):.1f}%' for i in range(16,-1,-1)]
leaf=lambda x,y,r:f'<ellipse cx="{x}" cy="{y}" rx="9" ry="22" fill="#7f9a3e" transform="rotate({r} {x} {y})"/>'
daisy=('<svg class="{c}" width="130" height="130" viewBox="0 0 140 140">'+leaf(24,52,-55)+leaf(108,30,40)+
       ''.join(f'<ellipse cx="70" cy="48" rx="11" ry="23" fill="#fff" stroke="#d8d4c8" transform="rotate({k*40} 70 72)"/>' for k in range(9))+
       '<circle cx="70" cy="72" r="13" fill="#f2bb2a"/></svg>')
css=(face('latin','U+0000-00FF,U+0131,U+2018-201D')+face('latin-ext','U+0100-0130,U+0132-024F')+
 "body{margin:0;width:1080px;height:420px;display:flex;align-items:center;justify-content:center;font-family:P}"
 ".k{position:relative;filter:drop-shadow(0 7px 8px #0004)}"
 f".t{{min-width:420px;max-width:760px;text-align:center;font-size:78px;line-height:1.08;color:#c81e28;background:#f6f0dd;padding:36px 62px;clip-path:polygon({','.join(pts)})}}"
 ".bant{position:absolute;left:105px;top:-18px;width:130px;height:40px;background:#8c9a45;transform:rotate(-5deg);opacity:.93}"
 ".a{position:absolute;left:-62px;bottom:-52px}.b{position:absolute;right:-56px;top:-60px}")
def html(s):
    return f'<style>{css}</style><div class=k><div class=t>{s}</div><div class=bant></div>{daisy.format(c="a")}{daisy.format(c="b")}</div>'
