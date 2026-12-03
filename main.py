import json,os,re,sys
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'calm','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
def W(s):return re.findall(r'[^\W_]+',s)
def N(s):return[w for w in W(s)if w!='I'and w[0].isupper()]
def f(d):
 n=d['name'];w=M[d['mood']];g=d['message'];m={x.lower()for x in W(g)if len(x)>2}
 R=[]
 for h in d['history']:
  if h[0]=='u'and any(x.lower()in m for x in W(h[6:])if len(x)>2):R+=N(h[6:])
 R=list(dict.fromkeys(R))
 q=list(dict.fromkeys(N(g)))
 L=[h[11:]for h in d['history']if h[0]=='c']
 l=' '.join(x.lower()for x in W((L or[''])[-1]))
 j=', '.join(R[:-1])+(' and 'if len(R)>1 else'')+R[-1]if R else''
 s=' I remember '+j+'.'if R else''
 for t in[n+', '+w+'!',w+', '+n+'!',n+', '+w+' again!',n+', so '+w+'!']:
  r=t+s
  if' '.join(x.lower()for x in W(r))!=l and len(r)<401:return r,q
 return n+', '+w+' '+' '.join(R),q
def r(i,o):
 d=json.load(open(i,encoding='utf-8'));a,b=f(d)
 os.makedirs(o[:o.rfind('/')+1]or'.',exist_ok=True)
 open(o,'w',encoding='utf-8').write(json.dumps({'reply':a,'remember':b},ensure_ascii=False)+'\n')
a=sys.argv[1:]
if a:
 b=a[0].split('/')[-1];r(a[0],a[1]if len(a)>1 else'/output/'+(b[:-3]if b[-3:]=='.in'else b)+'.out')
else:
 os.makedirs('/output',exist_ok=True)
 for p in os.listdir('/input'):
  if p[-3:]=='.in':r('/input/'+p,'/output/'+p[:-3]+'.out')
