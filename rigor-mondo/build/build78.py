import re
s=open('v77.html').read();m="/* <<<V77 */";assert s.count(m)==1
s=s.replace(m,open('passa.js').read()+"/* <<<V78 */"+m)
v=re.search(r"APPVER\s*=\s*'77'",s);s=s.replace(v.group(0),v.group(0).replace('77','78'))
open('/home/claude/igortime-src/rigor-prova-t3x9/index.html','w').write(s);print('ok')
