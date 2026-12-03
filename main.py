import json,os,re
W=lambda s:re.findall(r'\w+',s)
N=lambda w:w[0].isupper()
M={'hy':'yay','sd':'hug','td':'nap','as':'calm','ay':'vent','ed':'hype','ly':'alone','bd':'game'}
i=os.listdir('/input')[0]
a,o,h,s=json.load(open('/input/'+i)).values()
g={x.lower()for x in W(s)if len(x)>2}
r=[];l=''
for t in h:
 if t[:6]=='user: ':
  U=W(t[6:])
  if set(map(str.lower,U))&g:r+=filter(N,U)
 else:l=t[11:]
w=M[o[0]+o[-1]]
j=' '.join(r)
p=a+', '+w+'!'
if r:p+=' I recall '+j+'.'
if len(p)>400:p=a+', '+w+' '+j
if l and W(p.lower())==W(l.lower()):
 if r:p=a+', '+j+' '+w
 else:p+=' truly'*2
m=[*dict.fromkeys(filter(N,W(s)))]
j=' '.join(m)
e=[j]if 0<len(j)<101 else m
os.makedirs('/output',0o777,1)
print(json.dumps({'reply':p,'remember':e[:10]}),file=open('/output/'+i[:-3]+'.out','w'))
