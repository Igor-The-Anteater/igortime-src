s=open('/home/claude/v84/v83.html').read();m="/* <<<V83 */";assert s.count(m)==1
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:110]);s=s.replace(a,b)
R("s=window.RC&&RC.user&&RC.user.displayName||localStorage.getItem('rigor_coachname')||''","s=PF.nick||localStorage.getItem('rigor_coachname')||''")
R("const CUPK='rigor_cup';let CUP","let CUPK='rigor_cup';let CUP")
R("function psPack(){let cup=null;try{cup=JSON.parse(localStorage.getItem(CUPK))","function psPack(){let cup=null;try{cup=JSON.parse(localStorage.getItem('rigor_cup'))")
R("try{const old=localStorage.getItem(CUPK);if(old&&old!=='null')put(CUPK+'_prev',old)}catch(_){}CUP=o.cup;put(CUPK,JSON.stringify(CUP))}","rmUse(null);try{const old=localStorage.getItem(CUPK);if(old&&old!=='null')put(CUPK+'_prev',old)}catch(_){}CUP=o.cup;put(CUPK,JSON.stringify(CUP))}")
R("const APPVER='83'","const APPVER='84'")
s=s.replace(m,m+"\n"+open('/home/claude/v84/profilo84.js').read()+open('/home/claude/v84/stanze84.js').read()+"/* <<<V84 */")
i=s.index("/* Rigor · account di Igor Time (stesso progetto Firebase");j=s.index("</script>",i)
s=s[:i]+open('/home/claude/v84/cloud84.js').read()+s[j:]
open('/home/claude/igortime-src/rigor-prova-t3x9/index.html','w').write(s);print(len(s))
