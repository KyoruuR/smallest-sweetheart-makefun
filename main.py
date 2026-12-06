import os,json,re
from glob import glob
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s)if w[0].isupper()and w!='I']
M=dict(zip('happy sad tired anxious angry excited lonely bored'.split(),'yay hug nap calm vent hype alone game'.split()))
os.makedirs('/output',exist_ok=True)
for p in glob('/input/*.in'):
 c=json.load(open(p,encoding='utf-8'));q={w.lower()for w in W(c['message'])if len(w)>2};R=[]
 for h in c['history']:
  if h[:6]=='user: 'and any(len(w)>2 and w.lower()in q for w in W(h[6:])):
   for n in N(h[6:]):
    if n not in R:R.append(n)
 r='oh '+c['name']+', '+M[c['mood']]+'!'
 if R:r+=' I remember '+' and '.join(R)+'.'
 a=N(c['message'])
 open('/output/'+p[7:-2]+'out','w',encoding='utf-8').write(json.dumps({'reply':r,'remember':[' '.join(dict.fromkeys(a))]if a else[]},ensure_ascii=False)+'\n')
