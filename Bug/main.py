from functools import lru_cache

n = int(input())
noeuds = list(int(a) for a in input().split(" "))

@lru_cache(None)
def calcul_erreur_recu(debut,fin):
    if len(noeuds[debut:fin]) <= 2:
        return 0
    else:
        racine = noeuds[debut]
        mini = 10**14
        for i in range(debut+1,fin+1):
            hypo = 0
            for j in range(debut+1,i):
                if noeuds[j] > racine:
                    hypo+=1
            for j in range(i,fin):
                if noeuds[j] < racine:
                    hypo+=1
            hypo = hypo + calcul_erreur_recu(debut+1,i) + calcul_erreur_recu(i,fin)
            if hypo < mini:
                mini = hypo
        return mini
    
    
print(calcul_erreur_recu(0,len(noeuds)))