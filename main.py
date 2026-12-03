import json,os,sys
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'calm','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
def W(s):return''.join(c if c.isalnum()else' 'for c in s).split()
def N(s):return[w for w in W(s)if w!='I'and w[0].isupper()]
def f(d):
 n=d['name'];w=M[d['mood']];g=d['message'];m={x.lower()for x in W(g)if len(x)>2}
 R=[]
 for h in d['history']:
  if h[:6]=='user: ':
   l=h[6:]
   if any(x.lower()in m for x in W(l)if len(x)>2):R+=[x for x in N(l)if x not in R]
 q=[]
 for x in N(g):
  if x not in q:q.append(x)
 L=[h[11:]for h in d['history']if h[:11]=='companion: ']
 l=' '.join(x.lower()for x in W(L[-1]))if L else''
 j=', '.join(R[:-1])+(' and 'if len(R)>1 else'')+R[-1]if R else''
 s=[' I remember '+j+'.',' I remember '+j+' too.',' '+j+'!']if R else['']
 for t in[n+', '+w+'!',w+', '+n+'!',n+', '+w+' again!',n+', so '+w+'!']:
  for u in s:
   r=t+u
   if len(r)<401and' '.join(x.lower()for x in W(r))!=l:return r,q
 return n+', '+w+' '+' '.join(R),q
def r(i,o):
 d=json.load(open(i,encoding='utf-8'));a,b=f(d);p=os.path.dirname(o)
 if p:os.makedirs(p,exist_ok=True)
 open(o,'w',encoding='utf-8').write(json.dumps({'reply':a,'remember':b},ensure_ascii=False)+'\n')
a=sys.argv[1:]
if a:
 b=a[0].rsplit('/',1)[-1];r(a[0],a[1]if len(a)>1 else'/output/'+(b[:-3]if b.endswith('.in')else b)+'.out')
else:
 os.makedirs('/output',exist_ok=True)
 for p in sorted(os.listdir('/input')):
  if p.endswith('.in'):r('/input/'+p,'/output/'+p[:-3]+'.out')
