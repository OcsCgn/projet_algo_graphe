import numpy.random as rd
import numpy as np



def init_map(size):
	list = []
	for i in range(size):
		coord = (rd.random(), rd.random())
		if coord not in list:
			list.append(coord)	
	return list


def print_map(map, size):
	for i in range(size):
		print (map[i],"\n")


def distance_hamiltonian(map):
	distance = np.zeros((len(map), len(map)))
	size = len(map)
	for i in range(size):
		for j in range(size):
			if i != j:
				x1, y1 = map[i]
				x2, y2 = map[j]
				distance[i][j] = abs(x2 - x1)  + abs(y2 - y1)
	return distance


def euclide(p1, p2):
    return np.sqrt((p1[0]-p2[0])**2 + (p1[1]-p2[1])**2)	

def PPP(points,init):
	
    points = points.copy()
    cycle = []

    # init
    q1 = points.pop(init - 1)  # car sommet_init commence à 1
    cycle = [q1]

    # boucle principale
    while points:
        best_q = None
        best_dist = float('inf')
        best_pos = None

        # Étape 1 : trouver Qi le plus proche du cycle
        for q in points:
            for i in range(len(cycle)):
                d = euclide(q, cycle[i])
                if d < best_dist:
                    best_dist = d
                    best_q = q
                    best_pos = i
        
        # Étape 2 : tester insertion avant / après best_pos
        before_cost = after_cost = None

        i = best_pos
        prev = (i - 1) % len(cycle)
        nxt = (i + 1) % len(cycle)

        # coût insertion AVANT i
        before_cost = (euclide(cycle[prev], best_q)
                       + euclide(best_q, cycle[i])
                       - euclide(cycle[prev], cycle[i]))

        # coût insertion APRÈS i
        after_cost = (euclide(cycle[i], best_q)
                      + euclide(best_q, cycle[nxt])
                      - euclide(cycle[i], cycle[nxt]))

        # étape 3 : choisir meilleure insertion
        if before_cost < after_cost:
            cycle.insert(i, best_q)
        else:
            cycle.insert(i + 1, best_q)

        points.remove(best_q)

    return cycle


def print_cycle(cycle):
	cpt = 1
	for point in cycle:
		print(cpt," : ",point,"->")
		cpt += 1
		print("\n")


def OptPPP(cycle):
    improved = True
    size = len(cycle)

    while improved:
        improved = False
        for i in range(size - 3):
            for j in range(i + 2, size - 1):
                
                d_before = (
                    euclide(cycle[i], cycle[i + 1]) +
                    euclide(cycle[j], cycle[j + 1])
                )
                
                d_after = (
                    euclide(cycle[i], cycle[j]) +
                    euclide(cycle[i + 1], cycle[j + 1])
                )

                if d_after < d_before:
                    cycle[i+1:j+1] = reversed(cycle[i+1:j+1])
                    improved = True

    return cycle
