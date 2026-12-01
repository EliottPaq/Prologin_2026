import math
import random


def fib_log(n,p):
    if n == 0:
        return (0,1)
    f_k,f_k1 = fib_log(n//2,p)
    f_2k = (f_k*(f_k1 + (f_k1-f_k)))%p
    f_2k1 = (f_k * f_k + f_k1*f_k1)%p
    if n % 2 == 1:
        return(f_2k1,(f_2k1+f_2k)%p)
    else:
        return (f_2k,f_2k1)

def expo_phi(phi,ordre_phi,x,p):
    m = ordre_phi
    val_possible = {}
    curr = 1
    for j in range(m):
        val_possible[curr] = j
        curr = curr * phi % p
    k = pow(phi,-m,p)
    curr = x
    for i in range(m+1):
        if curr in val_possible:
            return i*m+val_possible[curr]
        curr =  curr*k%p
    return None # impossible


def solve(p,a):
    if a%p == 0:
        return 0
    s5 = pow(5,(p+1)//4,p)
    demi = (p+1)//2
    phi = (1+s5)*demi % p
    ordre_phi = 4*10**5
    b = a*s5 % p
    
    det_possible = [(b*b+4)%p,(b*b-4)%p]
    
    for det in det_possible :
        racine = pow(det,(p+1)//4,p)
        if racine*racine%p != det :
            continue
        x_possible = [((b+racine)*demi)%p,((b-racine)*demi)%p]
        for x in x_possible:
            if x == 0: continue
            n = expo_phi(phi,ordre_phi,x,p)
            if n is None:
                continue
            else:
                candidat = [n] #dépend de la parité de n
                for c in candidat:
                    if fib_log(c,p)[0]%p ==a :
                        return c 
p = int(input())
a = int(input())
print(solve(p,a))