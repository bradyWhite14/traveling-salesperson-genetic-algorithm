import random
import math

def read_cities(filename):
    cities = []
    f = open(filename, 'r')
    for line in f:
        line = line.strip()
        if line and not line.startswith('#'):
            x, y = line.split(',')
            cities.append((float(x), float(y)))
    f.close()
    return cities

def distance(city1, city2):
    return math.sqrt((city1[0] - city2[0]) ** 2 + (city1[1] - city2[1]) ** 2)

def total_distance(route, cities):
    total = 0
    for i in range(len(route)):
        total += distance(cities[route[i]], cities[route[(i + 1) % len(route)]])
    return total

def create_population(cities, pop_size):
    population = []
    for i in range(pop_size):
        route = list(range(len(cities)))
        random.shuffle(route)
        population.append(route)
    return population

def select_parent(population, distances):
    # pick 3 random routes and return the best one
    best = None
    best_dist = float('inf')
    for i in range(3):
        idx = random.randint(0, len(population) - 1)
        if distances[idx] < best_dist:
            best = population[idx]
            best_dist = distances[idx]
    return best

def crossover(parent1, parent2):
    size = len(parent1)
    start = random.randint(0, size - 1)
    end = random.randint(start, size - 1)
    
    child = [None] * size
    for i in range(start, end + 1):
        child[i] = parent1[i]
    
    idx = 0
    for city in parent2:
        if city not in child:
            while child[idx] is not None:
                idx += 1
            child[idx] = city
    
    return child

def mutate(route):
    if random.random() < 0.05:
        i = random.randint(0, len(route) - 1)
        j = random.randint(0, len(route) - 1)
        route[i], route[j] = route[j], route[i]
    return route

def genetic_algorithm(cities):
    pop_size = 10
    num_children = 10
    max_generations = 100
    convergence_threshold = 8
    
    population = create_population(cities, pop_size)
    distances = [total_distance(route, cities) for route in population]
    
    # print initial population
    print("Initial Population:")
    for i in range(len(population)):
        print(f"Route {i+1}: {population[i]}, Distance: {distances[i]:.2f}")
    print()
    
    best_distance = min(distances)
    no_improvement_count = 0
    gen = 0
    
    while gen < max_generations and no_improvement_count < convergence_threshold:
        gen += 1
        
        # find best route in current population
        best_idx = 0
        for i in range(len(distances)):
            if distances[i] < distances[best_idx]:
                best_idx = i
        
        # create new population - keep best route
        new_population = [population[best_idx]]
        new_distances = [distances[best_idx]]
        
        # generate 10 children
        for i in range(num_children):
            parent1 = select_parent(population, distances)
            parent2 = select_parent(population, distances)
            child = crossover(parent1, parent2)
            child = mutate(child)
            new_population.append(child)
            new_distances.append(total_distance(child, cities))
        
        population = new_population
        distances = new_distances
        
        # check for improvement
        current_best = min(distances)
        if current_best < best_distance:
            best_distance = current_best
            no_improvement_count = 0
        else:
            no_improvement_count += 1
        
        if gen % 10 == 0:
            print(f"Generation {gen}: Best Distance = {current_best:.2f}")
    
    # get final best route
    best_idx = distances.index(min(distances))
    
    return population[best_idx], distances[best_idx], gen

# run the program
cities = read_cities("hw1coord.txt")
print(f"Loaded {len(cities)} cities\n")

best_route, best_dist, generations = genetic_algorithm(cities)

print("\n=== FINAL RESULTS ===")
print(f"Final Route: {best_route}")
print(f"Final Distance: {best_dist:.2f}")
print(f"Number of Generations: {generations}")