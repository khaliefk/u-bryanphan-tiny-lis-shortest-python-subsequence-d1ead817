import os,glob,bisect
f,=glob.glob('/input/*');a=map(int,open(f).read().split());os.system('mkdir /output');o=open('/output/'+f[7:-2]+'out','w')
for _ in' '*next(a):
 n=[]
 for _ in' '*next(a):v=next(a);i=bisect.bisect(n,v-1);n[i:i+1]=v,
 print(len(n),file=o)