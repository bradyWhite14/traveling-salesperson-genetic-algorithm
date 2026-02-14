Traveling Salesperson Genetic Algorithm
CS 320 - Brady White

---------------------------------------------------
OVERVIEW
---------------------------------------------------

This program uses a genetic algorithm approach to solve the 
Traveling Salesperson Problem. It solves the question of: given a list of 
cities, what is the shortest possible route that visits each city exactly
once and returns to the starting city?

To do this the genetic algorithm creates a population of random routes, 
then selects the best ones as 'parents.' Then it combines two 'parents' to
create 'children' with random mutations. Over multiple generations this
evolves the routes to get better and better.

---------------------------------------------------
HOW THE PROGRAM WORKS
---------------------------------------------------

1. Read .txt file containing city coordinates
    - Reads 9 city coordinates from hw1coord.txt
    - Each line contains x,y coordinate separated by a comma
    
2. Initial population
    - Creates 10 random routes as the starting population  
    - Each route visits all cities in a different random order
    - Calculates and displays the distance for each initial route

3. Evolution
    - Keeps the best route from the current population 
    - Selects parents using tournament selection
    - Creates 10 new child routes by combining parent routes using 
    order crossover
    - Applies mutation to children
    - Calculates distance for all new routes without recaulculating the kept
    best route

4. Stop Condition
    - Stops after 100 generation OR if no improvement is found in 8 generations

5. Output
    - Shows all initial routs and their distances
    - Shows progress every 10 generations
    - Shows the final best route, distance, and total generations


---------------------------------------------------
ALGORITHM PARAMETERS
---------------------------------------------------

Initial population size: 10 routes
Children per generation: 10 new routes
Mutation rate: 5% (each child has a 5% chance of random mutation)
Convergence threshold: 8 generations without improvement
Maximum iterations: 100 generations
Selection method: Tournament selection with tournament size of 3
Crossover method: Order crossover (preserves city order from parents)
Mutation method: Swap mutation (swaps two random cities)