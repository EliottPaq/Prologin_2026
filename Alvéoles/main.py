
from typing import List


def alveoles_lumineuses(n: int, m: int, cases_allumees: List[int]) -> None:
    """
    :param n: le nombre de lignes du triangle
    :param m: le nombre d'alvéoles initialement allumées
    :param cases_allumees: les indices des alvéoles initialement allumées
    """
    
    if m == 0:
        print( "-1")
        return
    
    def to_pos(i,j):
        return (i*(i+1))//2+j
    
    def get(i,j):
        if 0<=i< n and 0<=j<=i:
            return tab_dyna[to_pos(i,j)]
        else:
            return zero
    
    def xor(a,b):
        
        return [a[0]^b[0],a[1]^b[1]]
    zero = (0,0)
    b = [0] * (n * (n + 1) // 2)    
    tab_dyna = []
    cases = set(cases_allumees)
    for i in range(n):
        for j in range(i+1):
            p = to_pos(i, j)
            allumee = int(p in cases)
            b[p] = allumee
            tab_dyna.append((allumee, 1 << i))
            
    for i in range(n-1):
        for j in range(i+1):
            d = [b[to_pos(i,j)],0]
            terme = [
                get(i,j),
                get(i-1,j),
                get(i-1,j-1),
                get(i,j-1),
                get(i,j+1)] 
            for term in terme:
                d = xor(d,term)
            tab_dyna[to_pos(i+1,j+1)] = xor(tab_dyna[to_pos(i+1,j)],d)
    
    equations = []

    for j in range(n):
        d = [b[to_pos(n-1,j)], 0]
        terme = [
            get(n-1,j),
            get(n-1,j-1),
            get(n-1,j+1),
            get(n-2,j-1),
            get(n-2,j)
        ]
        for term in terme:
            d = xor(d, term)
        equations.append(d)
    
    r = 0
    colonne = []
    for c in range(n):
        p = -1
        for i in range(r,n):
            if p ==-1 and (equations[i][1]>>c)&1:
                p = i
                break
        
        if p ==-1:
            continue
        
        equations[r],equations[p] = equations[p],equations[r]
        for i in range(n):
            if i != r and (equations[i][1]>>c)&1:
                equations[i] = xor(equations[i],equations[r])
        colonne.append(c)
        r+=1
    t = 0
    
    soluce = []
    
    for k,c in enumerate(colonne):
        if equations[k][0]:
            t |= 1<<c
    
    for i in range(n):
        for j in range(i+1):
        
            const,tab = get(i,j)
            if const^((tab&t).bit_count()&1):
                soluce.append(to_pos(i,j))
    
    string = ""
    for i in soluce:
        if string == "":
            string+= str(i)
        else:
            string += " " + str(i)
    print(string)
    return
    
    
if __name__ == "__main__":
    n = int(input())
    m = int(input())
    cases_allumees = list(map(int, input().split()))
    alveoles_lumineuses(n, m, cases_allumees)
