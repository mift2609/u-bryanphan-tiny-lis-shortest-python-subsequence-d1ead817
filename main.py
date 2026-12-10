from bisect import*;from glob import*
n=glob('/input/*')[0];a=map(int,open(n).read().split());r=''
for _ in range(next(a)):
 d=[]
 for x in map(next,[a]*next(a)):
  j=bisect_left(d,x);d[j:j+1]=[x]
 r+=f'{len(d)}\n'
open('/output/'+n[7:-2]+'out','w').write(r)
