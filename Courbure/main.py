
from dataclasses import dataclass
from typing import List
from collections import deque,defaultdict

import sys
sys.setrecursionlimit(2*100*1000+1)

class Noeud():
    def __init__(self,id):
        self.id = id
        self.enfants = []
        self.s = set()
    def get_id (self):
        return self.id
    
    def ajoute_enfants(self,c):
        self.s = self.s.union(c.s)
        
    
    def get_set(self):
        return self.s



class Planète():
    def __init__(self,id):
        self.gisements = {}
        self.id = id
        self.profondeur = -1
        
        self.noeud = Noeud(self.id)
        self.dico = defaultdict(int)
    def ajoute_gisement(self,gisement):
        if gisement in self.gisements.keys():
            self.gisements[gisement]  = self.gisements[gisement] + 1
        else:
            self.gisements[gisement] = 1
    
    def __repr__(self):
        return "La planète : " +str(self.id) +" de profondeur : " +str(self.profondeur) +"\n"

class Graphe():
    def __init__(self,couloirs:List[Couloir],n,gisements:List[Gisement],valeurs):
        self.to_parents = defaultdict(list)
        self.to_child = defaultdict(list)
        self.capitale = 0
        for c in couloirs:
                self.to_parents[c.arrivee-1].append(c.depart-1)
                self.to_child[c.depart-1].append(c.arrivee-1)
        self.planetes  = []
        for i in range(n):
            self.planetes.append(Planète(i))
        
        for g in gisements : 
            self.planetes[g.planete-1].ajoute_gisement(g.ressource-1)
        
        self.n = n
        
        self.ordre_profondeur = deque([])
        
        self.valeurs = valeurs
    
    
    def clean_graph (self,couloirs):
        self.to_parents = defaultdict(list)
        self.to_child = defaultdict(list)
        self.capitale = 0
        for c in couloirs:
            if self.planetes[c.arrivee-1].profondeur != -1 and self.planetes[c.depart-1].profondeur !=-1:
                self.to_parents[c.arrivee-1].append(c.depart-1)
                if c.arrivee -1 != self.capitale:
                    self.to_child[c.depart-1].append(c.arrivee-1)
    
    def bfs (self):
        self.planetes[0].profondeur = 0
        a_voir = deque([self.planetes[0]])
        while len(a_voir) != 0:
            curr = a_voir.popleft()
            for j in self.to_child[curr.id]:
                if self.planetes[j].profondeur == -1:
                    self.planetes[j].profondeur = curr.profondeur +1
                    a_voir.append(self.planetes[j])
            self.ordre_profondeur.appendleft(curr)
    
    
    
    def merge_child(self,enfant:Planète,parent:Planète,N:Noeud,d:dict[int,int]):
        #print("Pour le couple : " + str(parent.id)  + " " +str(enfant.id)+ "\n")
        #print(N.get_set())
        print("le set de la planète " + str(enfant.id) + " a été ajouté à la planète : " +str(parent.id) + "\n")
        #print(parent.id,parent.dico)
        #print(enfant.id,enfant.dico)
        N.ajoute_enfants(self.planetes[enfant.id].noeud)
        #print(self.planetes[enfant.id].noeud.get_set())
        if enfant.id in self.set_maximaux_inclusion.keys():
            self.set_maximaux_inclusion.pop(enfant.id)
        
        for a,b in enfant.dico.items():
            if a == 0:
                continue
            d[a] += b
            if d[a] == len(self.to_parents[a]):
                print(a,d[a])
                d.pop(a)
                N.ajoute_enfants(self.planetes[enfant.id].noeud)
                #print(self.planetes[enfant.id].noeud.get_set())
                if enfant.id in self.set_maximaux_inclusion.keys():
                    self.set_maximaux_inclusion.pop(enfant.id)
                #print(N.get_set())
                #print("le set de la planète " + str(enfant.id) + " a été ajouté à la planète : " +str(parent.id)+ "\n")
        
        
        #print(N.get_set())
    def calcul_set(self):
        self.set_maximaux_inclusion = {}
        for sommet_actuel in list(self.ordre_profondeur)[:-1] :
            N = sommet_actuel.noeud
            d = sommet_actuel.dico
            for enfant_id in self.to_child[sommet_actuel.id]:
                self.merge_child(self.planetes[enfant_id],sommet_actuel,N,d)
            sommet_actuel.noeud = N
            sommet_actuel.dico = d
            self.set_maximaux_inclusion[sommet_actuel.id] = N
    
    def calcul_max(self):
        maxi = -1
        for _,n in self.set_maximaux_inclusion.items():
            
            curr_sum = 0
            gisi = n.get_set()
            ressources = defaultdict(int)
            for i in gisi:
                for r,c in self.planetes[i].gisements.items():
                    ressources[r] +=c
            for r,c in ressources.items():
                curr_sum += self.valeurs[r]*(c**2)
            if curr_sum >maxi:
                maxi = curr_sum
        return maxi

@dataclass
class Couloir:
    """un couloir hyperspatial à sens unique"""

    depart: int  # la planète de départ du couloir
    arrivee: int  # la planète d'arrivée du couloir


@dataclass
class Gisement:
    """un gisement de ressource"""

    planete: int  # la planète où se trouve le gisement
    ressource: int  # le type de ressource du gisement


def coupure_hyperspatiale(
    n: int,
    m: int,
    r: int,
    q: int,
    valeurs: List[int],
    couloirs: List[Couloir],
    gisements: List[Gisement],
) -> None:
    """
    :param n: le nombre de planètes
    :param m: le nombre de couloirs hyperspatiaux
    :param r: le nombre de types de ressources
    :param q: le nombre de gisements
    :param valeurs: la valeur unitaire de chaque type de ressource
    :param couloirs: la liste des couloirs hyperspatiaux
    :param gisements: la liste des gisements
    """
    g = Graphe(couloirs,n,gisements,valeurs)
    g.bfs()
    g.clean_graph(couloirs)
    g.calcul_set()
    result = g.calcul_max()
    if result != -1:
        print(result)
    else:
        print(0)

if __name__ == "__main__":
    n = int(input())
    m = int(input())
    r = int(input())
    q = int(input())
    valeurs = list(map(int, input().split()))
    couloirs = [Couloir(*map(int, input().split())) for _ in range(m)]
    gisements = [Gisement(*map(int, input().split())) for _ in range(q)]
    coupure_hyperspatiale(n, m, r, q, valeurs, couloirs, gisements)
