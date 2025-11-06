import pandas   # for reading reading and working with CSV files
from aco import TSP_Colony, TSP_constrained_Colony
from graphics import GUI


# Load the data from a CSV file
citiesCSV = pandas.read_csv('cities.csv')
distance_matrix = pandas.read_csv("city_distance_matrix.csv")
number_of_cities = len(citiesCSV)

# Construct a distance matrix
dist_matrix_csv = pandas.read_csv("city_distance_matrix.csv")
dist_matrix = []
for i in range(len(dist_matrix_csv)):
    row = []
    for dist in dist_matrix_csv.loc[i][1:]:
        row.append(int(dist))
    dist_matrix.append(row)

# Constants for algorithm
pheromone_power = 1
distance_power = 1
pheromone_evaporation_rate = 0.3
pheromone_intensity = 1
number_of_ants_per_generation = 20
number_of_generations = 50

limit = 1500
populations = [int(citiesCSV.loc[i]["Population"]) for i in range(len(citiesCSV))]


def construct_final_solution(path):
    city_sequence = ""
    for city in path[:-1]:
        city_sequence += citiesCSV.loc[city]["City Name"] + " => " 
    city_sequence += citiesCSV.loc[path[0]]["City Name"]
    return city_sequence


if input("Do you want to run clasic or constrained TSP? \nEnter 1 for classic TSP, 2 for constrained: ") == "1":
    colony = TSP_Colony(dist_matrix, pheromone_power, distance_power, 
                pheromone_evaporation_rate, pheromone_intensity)
    path, path_length = colony.run_colony(number_of_generations, number_of_ants_per_generation)
    print("The best path found is: " + construct_final_solution(path) + "\n")
    print(f"The total distance travelled is: {path_length:,}\n")
else:
    colony = TSP_constrained_Colony(dist_matrix, pheromone_power, distance_power, 
                pheromone_evaporation_rate, pheromone_intensity)
    path, path_population = colony.run_colony(number_of_generations, number_of_ants_per_generation, limit, populations)
    print("The best path found is: " + construct_final_solution(path) + "\n")
    print(f"The total population gathered is: {path_population:,}\n")


if input("Do you want graphical output in form of map? \nEnter y/n for Yes or No: ") == "y":
    gui = GUI(citiesCSV)
    gui.draw_route(path)

