import re,sys
s=open('v78.html').read()
def r(a,b,n=1):
    global s
    c=s.count(a);assert c>=1 and (n==0 or c==n),(c,a[:90]);s=s.replace(a,b)
r("jmp=((M.celeb&&p.team===M.celeb.team&&!p.gk)||","CJ=typeof cJump==='function'?cJump(p):null,jmp=CJ?CJ.h*S:(M.celeb&&M.celeb.mode!=='dance'&&p.team===M.celeb.team&&!p.gk)?0:((M.celeb&&p.team===M.celeb.team&&!p.gk)||")
r("if(TR){rot=TR.r;q.x+=TR.x;q.y+=TR.y}","if(TR){rot=TR.r;q.x+=TR.x;q.y+=TR.y}if(CJ&&CJ.r)rot=CJ.r*face;")
r("jm=C.p.jump>0?Math.sin(C.p.jump/.35*Math.PI)*S*.35:0,hx=","jm=(typeof cJump==='function'&&cJump(C.p)||{h:C.p.jump>0?Math.sin(C.p.jump/.35*Math.PI)*.35:0}).h*S,hx=")
import os
add=''.join(open(f).read() for f in ['partita.js','menu3d.js','mappa79.js','carriera79.js','social.js','centra.js'] if os.path.exists(f))
m="/* <<<V78 */";assert s.count(m)==1
s=s.replace(m,m+add+"/* <<<V79 */")
v=re.search(r"APPVER\s*=\s*'78'",s);s=s.replace(v.group(0),v.group(0).replace('78','79'))
exec(open('inline.py').read()) if os.path.exists('inline.py') else None
open('/home/claude/igortime-src/rigor-prova-t3x9/index.html','w').write(s);print('ok',len(s))
