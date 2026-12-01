
repos = int(input())
nbr_case = int(input())
chemin = list(map(int, input().split()))






def calcul_endu_min(chemin):
    if len(chemin) <= 1:
        return 0
    d = 0
    max_d_c = 0
    for i in range(len(chemin)-1):
        diff = chemin[i + 1] - chemin[i]
        if abs(diff) > 2 :
            return -1
        if diff >0:
            c = diff**2
        else:
            c = -diff
        max_d_c = max(max_d_c, d + c)
        d = max(0, d + c - repos)
    return max_d_c

def update_min (min_endu,chemin):
    res = calcul_endu_min(chemin)
    if res == -1:
        return min_endu
    if min_endu == -1 or res < min_endu:
        return res
    return min_endu

min_endu_trouve = calcul_endu_min(chemin)

for i in range(nbr_case):
    ancienne_valeur = chemin[i]
    if i == 0:
        if nbr_case >1:
            deb = max(-100, chemin[i+1]-2) 
            fin = min(100, chemin[i+1]+2) 
        else:
            deb,fin = -100,100
    elif i == nbr_case-1:
        deb = max(-100, chemin[i-1]-2)
        fin = min(100, chemin[i-1]+2)
    else:
        deb = max(-100, chemin[i-1]-2, chemin[i+1]-2)
        fin = min(100, chemin[i-1]+2, chemin[i+1]+2)
    for x in range(deb, fin+1):
        chemin[i] = x
        min_endu_trouve = update_min(min_endu_trouve, chemin)
    chemin[i] = ancienne_valeur

print(min_endu_trouve)
