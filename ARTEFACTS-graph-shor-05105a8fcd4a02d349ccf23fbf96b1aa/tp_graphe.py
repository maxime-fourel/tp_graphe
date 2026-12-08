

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
    visited=set()
    visited.add(s)
    R=set()
    for k in graph[s].keys():
        visited.add(k)
        R.add(k)
    return R

for s in reach:
    print(f"depuis {s} → {reachables(reach, s)}")