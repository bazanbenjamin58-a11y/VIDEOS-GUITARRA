# suma números a ok.txt: suma.py [--antes NN] NN NN ...  (sin --antes, después del último de los nuevos ya aprobados y antes de los viejos)
import os,sys
D=os.environ['SC']+'/t23/'; L=open(D+'ok.txt').read().split(); a=sys.argv[1:]
antes=None
if a[0]=='--antes': antes=a[1]; a=a[2:]
a=[x for x in a if x not in L]
i=L.index(antes) if antes else len(L)
L[i:i]=a; open(D+'ok.tmp','w').write(' '.join(L)+'\n'); os.replace(D+'ok.tmp',D+'ok.txt'); print('sumados',len(a),'total',len(L))
