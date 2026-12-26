import re
s=open('v79.html').read();m="/* <<<V79 */";assert s.count(m)==1
s=s.replace(m,m+open('leghe80.js').read()+"/* <<<V80 */")
v=re.search(r"APPVER\s*=\s*'79'",s);s=s.replace(v.group(0),v.group(0).replace('79','80'))
open('/home/claude/igortime-src/rigor-prova-t3x9/index.html','w').write(s);print('ok')
