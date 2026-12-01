
from dataclasses import dataclass
from typing import List
from collections import deque
import math

@dataclass
class Liaison:
    a: int  # la première station reliée
    b: int  # la seconde station reliée
    canal: int  # le canal utilisé par la liaison

def monochrome(n: int, m: int, liaisons: List[Liaison]) -> None:
    """
    :param n: le nombre de stations, qui est aussi le nombre de canaux
    :param m: le nombre de liaisons
    :param liaisons: la liste des liaisons
    """
    adj = [[] for _ in range(n)]

    for i, l in enumerate(liaisons):
        adj[l.a].append((l.b, i))
        adj[l.b].append((l.a, i))
    
    if m == 0:
        print("OUI")
        return
    if n ==1 :
        egal = liaisons[0].canal
        for l in liaisons:
            if l.canal != egal:
                print("NON")
                return
        print("OUI")
        return
    for but in range(1):
        signe = [0]*n
        diff = [0]*n
        signe[0] = 1
        file = deque([0])
        while len(file)!=0:
            a = file.popleft()
            for b,i in adj[a]:
                if signe[b] == 0:
                    signe[b] = -signe[a]
                    diff[b] = (but-liaisons[i].canal-diff[a])%n
                    file.append(b)
        
        marche = True
        const_req = None
        for l in liaisons:
            appuis_necessaire = (but-l.canal) %n
            coef_but = signe[l.b]+signe[l.a]
            result_t = (appuis_necessaire-diff[l.a]-diff[l.b])%n
            if coef_but == 0:
                if result_t != 0:
                    marche = False
                    break
            elif coef_but == 2:
                val = result_t
                if const_req is None:
                    const_req = val
                elif const_req != val:
                    marche = False
                    break
            else:
                val =  (-result_t) % n
                if const_req is None:
                    const_req = val
                elif const_req != val:
                    marche = False
                    break
        if not marche :
            continue
        if const_req is not None and const_req % math.gcd(2, n) != 0:
            continue
        print("OUI")
        return
    print("NON")



if __name__ == "__main__":
    n = int(input())
    m = int(input())
    liaisons = [Liaison(*map(int, input().split())) for i in range(m)]
    monochrome(n, m, liaisons)
