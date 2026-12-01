import math
N = int(input())
l = []

for i in range(N):
    l.append([int(input()),i])
l.sort()

maxl = max(l)
soluce = []
f_deci = 1
n = 1
i = 0
while int(f_deci) < maxl[0]:
    while l[i][0] == int(f_deci):
        soluce.append(n)
        i+=1
    n+=1
    f_deci += math.log2(n)
nmax = n    
while i<len(l) and l[i][0] == int(f_deci):
    soluce.append(n)
    i+=1

ppfp = list( i for i in range(nmax+1))
for i in range(2,int(nmax**0.5)+1):
    if ppfp[i] == i:
        for j in range(i*i,nmax+1,i):
            if ppfp[j] ==j:
                ppfp[j] = i

exp = [0] * (nmax+1)
d = [1] * (nmax+1)
curr = 1
for n in range(2,nmax+1):
    m = n
    while m>1:
        p = ppfp[m]
        c = 0
        while m%p == 0:
            c+=1
            m//=p
        e = exp[p]
        curr = curr*(e+c+1)%1000000007*pow(e+1,-1,1000000007)%1000000007
        exp[p] = e+c
    d[n] = curr
ans = [0 for i in range(len(l))]
for k in range(len(l)) :
    ans[l[k][1]] = d[soluce[k]]
for i in ans:
    print(i)