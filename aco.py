# Ant Colony Optimization Algorithm

class Colony:
    """
    Colony class simulating multiple generations of instances of ant agents.
    -------------------------------------------------------------------------
    Parent class for TSP_Colony and TSP_constrained_Colony classes
    Contains common properties and methods.
    """
    def __init__(self, dist_matrix, pheromone_pow, dist_pow, evaporation_rate, pheromone_intensity):
        """
        Initialize class instance and assign its properties.
        """
        self.distance_matrix = dist_matrix
        self.number_of_cities = len(dist_matrix)

        # Create empty pheromone matrix with every value set to 1
        self.pheromone_matrix = [[1 for i in range(self.number_of_cities)] for j in range(self.number_of_cities)]
        
        # Assign the constants influencing the pheromone and city choice
        self.pheromone_pow = pheromone_pow
        self.dist_pow = dist_pow
        self.evap_rate = evaporation_rate
        self.pheromone_intensity = pheromone_intensity


    def add_pheromone_for_path(self, path):
        """
        Adds pheromone to a route between consecutive cities in the path.
        """
        for j in range(1, len(path[0])):
            c1, c2 = path[0][j], path[0][j-1]
            added_pheromone = (1/self.distance_matrix[c1][c2])*self.pheromone_intensity
            #added_pheromone = (1/path[1])*self.pheromone_intensity
            self.pheromone_matrix[c1][c2] += added_pheromone
            self.pheromone_matrix[c2][c1] += added_pheromone        
    

    def evaporate_pheromone(self):
        """
        Evaporates part of pheromone from each route to prevent getting stuck at local optima.
        """
        for i in range(self.number_of_cities):
            for j in range(self.number_of_cities):
                self.pheromone_matrix[i][j] *= self.evap_rate
    
    def update_pheromone(self, paths):
        # Add pheromone to the best half of solutions
        for i in range(len(paths)//2):
            self.add_pheromone_for_path(paths[i])

        # Globally evaporate pheromone to escape local minima
        self.evaporate_pheromone()

class TSP_Colony(Colony):
    """Child class of Colony suitable for running classic TSP problem."""
    def run_generation_tsp(self, n):
        """
        Creates n ants, let them run their routes and updates the pheromone matrix based on the best solutions.
        --------------------------------------------------------------------------------------------------------
        Uses TSP_Ant instances.
        """
        from ant import TSP_Ant
        paths = []
        # Run n ants and remember their paths
        for i in range(n):
            ant = TSP_Ant(self.pheromone_matrix, self.distance_matrix, self.pheromone_pow, self.dist_pow)
            paths.append(ant.tsp())

        # Sort the paths based on their total distance travelled
        paths.sort(key=lambda x: x[1])
        
        self.update_pheromone(paths)

        # Remember the best path found
        if paths[0][1] < self.best_path_tsp[1]:
            self.best_path_tsp = paths[0]
        

    
    def run_colony(self, generations, ants_per_gen):
        """
        Run x generations of n ants, remembering and returning the best path.
        ----------------------------------------------------------------------
        Returns:
            best path ever found in form of tuppe(path, total_distance)
                - tupple(list(int), int)
        """
        self.best_path_tsp = ([], 10**99)
        for i in range(generations):
            self.run_generation_tsp(ants_per_gen)
        return self.best_path_tsp
        
class TSP_constrained_Colony(Colony):
    """
    Child class of Colony suitable for running constrained TSP problem with distance limit and maximising some variable.
    """
    def run_generation_constrained_tsp(self, n, limit, rewards):
        """
        Creates n ants, lets them run their routes and then updates pheromone matrix.
        ------------------------------------------------------------------------------
        Uses TSP_constrained_Ant instances
        """
        from ant import TSP_constrained_Ant
        paths = []
        # Run n ants and remember the path of each one
        for i in range(n):
            ant = TSP_constrained_Ant(self.pheromone_matrix, self.distance_matrix, self.pheromone_pow, self.dist_pow)
            paths.append(ant.constrained_tsp(limit, rewards))
        
        # Sort the paths based on the rewards (variable we are trying to maximize) achieved
        paths.sort(reverse=True ,key=lambda x: x[1])
        
        self.update_pheromone(paths)

        # Remember the best solution found
        if paths[0][1] > self.best_path_constrained[1]:
            self.best_path_constrained = paths[0]
        
        #print(f"{self.best_path_constrained[1]:,}")
    


    def run_colony(self, generations, ants_per_gen, limit, rewards):
        """
        Run x generations of n ants, remembering and returning the best path.
        ----------------------------------------------------------------------
        Returns:
            best path ever found in form of tupple(path, total reward)
                - tupple(list(int), int)
        """
        self.best_path_constrained = ([], 0)
        for i in range(generations):
            self.run_generation_constrained_tsp(ants_per_gen, limit, rewards)
        
        return self.best_path_constrained
        