

## Pour modéliser un graphe en Python, on peut utiliser une matrice (numpy), un dictionnaire de dictionnaires, une liste de (sommet départ, sommet fin, poids) ou en objet. 


## On utilise les dictionnaires d'adjacence pour représenter le graphe afin d'accédeder rapidment aux sommets et aux arcs qui les relient. 

def parse_graph(file_path):
    G={}
    with open(file_path,'r') as f: 
        for line in f: 
            lignesep=line.split(',')
            lignesep[2]=int(lignesep[2])
            lignenettoye=lignesep
            if lignenettoye[0] not in G:
                G[lignenettoye[0]]={}
                G[lignenettoye[0]][lignenettoye[1]]=lignenettoye[2]
            else : 
                G[lignenettoye[0]][lignenettoye[1]]=lignenettoye[2]
            if lignenettoye[1] not in G:
                G[lignenettoye[1]]={}
        return G 

#print(parse_graph("data/graph.csv"))
G = {
    'a': {'b': 7, 'd': 9, 'c': 14},
    'b': {'d': 10, 'e': 15},
    'c': {'d': 2, 'f': 9},
    'd': {'e': 11},
    'e': {'f': 6},
    # et on s'arrête là, car 'f' n'a pas d'arête de sortie
}
# print(parse_graph("data/graph.csv") == G) # On a bien True 

import json

with open("data/graph-2.json") as f:
    g2ref = json.load(f) 
#print(g2ref==parse_graph("data/graph-2.csv")) #On obtient bien True après avoir modifié le code


with open("data/graph-3.json") as f:
    g3ref = json.load(f) 
#print(g3ref == parse_graph("data/graph-3.csv")) # On obtient True. 

def number_vertices(graph):
    sommets=list(graph.keys())
    N=len(sommets)
    for k in graph.keys():
        for i in graph[k].keys():
            if i not in sommets:
                N+=1
                sommets.append(i)
    return N
    #return len(graph.keys()) - cette ligne seule suffit si on suit le code adapté à la méthode json. Cependant, le graphe G n'a en clés que les sommets qui sont à l'origine d'un arc. 

#print(number_vertices(G)) # 6
# print( ( number_vertices(G) == 6
# and number_vertices(g2ref) == 6
# and number_vertices(g3ref) == 7)) # True

# reach = parse_graph("data/reach.csv")

# from IPython.display import display
# from data.graphs import to_graphviz
# with open("data/reach.json") as f:
#     reach = json.load(f)
# display(to_graphviz(reach, "neato")
# # except Exception as exc:
# #     print("graphical output not available, but no worries....")
# #     # print(f"{type(exc)}: {exc}")


#Atteignabilité : pour éviter de boucler à l'infini on marque les sommets sur lesquels on est déjà passé. 
# On s'arrête quand tous les graphes sont marqués. 

reach = parse_graph("data/reach.csv")

def reachables(graph, s):
    a_visiter=set()
    a_visiter.add(s)
    atteint=set()
    atteint.add(s)

    while len(a_visiter)>0:
        encours=a_visiter.pop()
        if encours in graph.keys(): #pour le cas où le sommet n'a pas d'arêtes sortantes, dans le code hors json. 
            for voisins in graph[encours].keys():
                if voisins not in atteint:
                    a_visiter.add(voisins)
                    atteint.add(voisins)    
    return atteint

for s in reach:
    print(f"depuis {s} → {reachables(reach, s)}")

G_expected_reachables = [
    ('a', {'a', 'b', 'c', 'd', 'e', 'f'}),
    ('b', {'b', 'd', 'e', 'f'}),
    ('c', {'c', 'd', 'e', 'f'}),
    ('d', {'d', 'e', 'f'}),
    ('e', {'e', 'f'}),
    ('f', {'f'})]
for (vertex, expected_reachables) in G_expected_reachables:
    computed = reachables(G, vertex)
    if computed != expected_reachables:
        print(f"ERROR since {vertex}: found {computed} != {expected_reachables}")
    else:
        print(f"OK since {vertex} → {computed}")

#Tous les tests sont OK

def shortest_distance(graph,start,end):
    visité={start:0}
    à_visiter={0:start} #cela permet d'ordonner les sommets à visiter par distance croissante
    if start==end:
        return 0
    if end not in reachables(graph,start): #permet de vérifier si il existe un chemin. 
        return None
    while len(à_visiter)>0 and end!=start:
        dist_min = min(à_visiter)
        encours=à_visiter.pop(dist_min)
        for voisin, weight in graph.get(encours, {}).items():
            if voisin not in visité:
                somme=visité[encours]+weight
                if somme<visité.get(voisin, float('inf')):
                    visité[voisin]=somme
                    à_visiter[visité[voisin]]=voisin
        if encours==end:
                    return visité[encours]

            
print(shortest_distance(G, 'a', 'f'))
print(shortest_distance(G, 'c', 'b')) 
print(shortest_distance(G, 'a', 'e'))#donne bien True
