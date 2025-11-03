import itertools

def compute_path_distance(route, matrix):
    total = 0
    for i in range(len(route) - 1):
        total += matrix[route[i]][route[i + 1]]
    total += matrix[route[-1]][route[0]]  
    return total

def tsp_solver(matrix):
    n = len(matrix)
    nodes = list(range(n))
    best_route = None
    shortest_distance = float('inf')

    for sequence in itertools.permutations(nodes):
        distance_now = compute_path_distance(sequence, matrix)
        if distance_now < shortest_distance:
            shortest_distance = distance_now
            best_route = sequence

    return best_route, shortest_distance

if __name__ == "__main__":
    matrix = []
    print("Enter the distance matrix (5x5) row-wise:")
    for _ in range(5):
        line = list(map(int, input().split()))
        matrix.append(line)

    route, min_dist = tsp_solver(matrix)
    print(f"Optimal path: {route}")
    print(f"Minimum distance: {min_dist}")