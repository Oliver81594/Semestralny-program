from numpy import random

class Ant:
    """
    Ant class - parent class of TSP_Ant and TSP_constrained_Ant.
    ------------------------------------------------------------
    Contains: 
        common properties 
        method city_score() which calculates appeal of the route from city1 to city2
    """
    def __init__(self, pheromone_mat, dist_mat, pheromone_power, dist_power):
        """
        Initiliaze class instance with its properties.
        """
        self.number_of_cities = len(pheromone_mat)
        self.remaining_cities = [i for i in range(self.number_of_cities)]
        
        # List storing the sequence of visited cities
        self.path = []      
        
        # Total distance travelled so far                            
        self.path_length = 0

        self.pheromone_matrix = pheromone_mat
        self.distance_matrix = dist_mat

        # Set constants influencing city choice
        self.pheromone_power = pheromone_power
        self.distance_power = dist_power
        
        # Choose a starting city at random
        self.city = random.randint(0, self.number_of_cities)
        self.remaining_cities.remove(self.city)
        self.path.append(self.city)
    
    def city_score(self, c1, c2):
        """
        Evaluates the appeal of the route between two cities: c1 and c2
        ----------------------------------------------------------------
        Returns:
            - int
            - appeal of the route between c1 and c2
        """
        random_coef = random.normal(2, 0.5)
        return (self.pheromone_matrix[c1][c2] ** self.pheromone_power) * ((1.0 / self.distance_matrix[c1][c2]) ** self.distance_power) * random_coef



class TSP_Ant(Ant):
    """
    Child class of Ant suitable for general TSP problem.
    """
    def tsp(self):
        """
        Tour all the cities exactly once.
        ----------------------------------------------------------------------------------------------
        The next city is decided using the city_score() method from parent class.
        Returns: 
            path 
                - list(int)
                - sequence of visited cities
            total distance traveled
                - int
        The result for a single ant may and will probably not be the shortest route
        """
        # Continue to next city while there are unvisited cities
        while len(self.remaining_cities) != 0:
            self.city = self.next_city()
            self.remaining_cities.remove(self.city)
            self.path.append(self.city)

        # Return back to the starting city
        self.path.append(self.path[0])
        return (self.path, self.path_length)

    def next_city(self):
        """
        Choose the next city for visiting based on its appeal.
        ---------------------------------------------------------
        Calculates the appeal of the route from current city to every unvisited city and chooses the best one.
        Returns: 
            next city
                - int
        """
        c1 = self.city
        # Loop through all remaining cities and remember the best one
        best_city = self.remaining_cities[0]
        best_score = self.city_score(c1, best_city)
        for c2 in self.remaining_cities:
            if self.city_score(c1, c2) > best_score:
                best_score = self.city_score(c1, c2)
                best_city = c2

        # Update the total distance of our current path
        self.path_length += self.distance_matrix[c1][best_city]
        return best_city
    

class TSP_constrained_Ant(Ant):
    """
    Child class of Ant suitable for constrained TSP problem requiring some optimalization.
    --------------------------------------------------------------------------------------
    In this case it is designed to find a tour of some cities without travelling more than a set distance limit.
    """
    def constrained_tsp(self, limit, rewards):
        """
        Travles through cities while bellow distance limit.
        ----------------------------------------------------
        Returns:
            path 
                - list(int)
                - sequence of visited cities 
            reward
                - int 
                - the amount of something the Colony is trying to maximize
        """
        next_city = self.next_city_constrained(limit)
        while next_city != None:
            self.city = next_city
            self.remaining_cities.remove(self.city)
            self.path.append(self.city)
            next_city = self.next_city_constrained(limit)
        
        self.path.append(self.path[0])
        return (self.path, self.calc_route_reward(rewards, self.path))
    

    def next_city_constrained(self, limit):
        """
        Loops through all unvisited cities to see if there are any that can be visited without exceeding limit. 
        -------------------------------------------------------------------------------------------------------
        If multiple are available, the best one is chosen based on route appeal.
        Returns:
            the next city 
                - int
        """
        c1 = self.city
        # Loop through all remaining cities and remember the best one
        best_city = None
        best_score = 0
        for c2 in self.remaining_cities:
            # Calculate the distance from current city to next one and back to the starting point
            dist_to_c2_and_back = self.distance_matrix[c1][c2] + self.distance_matrix[c2][self.path[0]]
            if self.city_score(c1, c2) > best_score and self.path_length + dist_to_c2_and_back <= limit:
                best_score = self.city_score(c1, c2)
                best_city = c2

        # Update the total distance of our current path
        if best_city != None:
            self.path_length += self.distance_matrix[c1][best_city]
        return best_city
    
    def calc_route_reward(self, rewards, route):
        """
        Calculate the total reward for the completed constrained route.
        ----------------------------------------------------------------
        Returns:
            total reward
                - int
        """
        total_reward = 0
        for i in range(len(route)-1):
            total_reward += rewards[route[i]]
        return total_reward
        
