import pandas   # for reading reading and working with CSV files
from aco import TSP_Colony, TSP_constrained_Colony
from graphics import GUI


# Read the parameters and CSV paths for algorithm
params = {}
with open("parameters.txt", "r") as f:
    lines = f.readlines()
    for i in range(len(lines)):
        line = lines[i].strip()
        if "=" not in line:
            continue
        key, value = line.split("=")
        params[key.strip()] = value.strip()


pheromone_power = float(params["pheromone_power"])
distance_power = float(params["distance_power"])
pheromone_evaporation_rate = float(params["pheromone_evaporation_rate"])
pheromone_intensity = float(params["pheromone_intensity"])
number_of_generations = int(params["number_of_generations"])
number_of_ants_per_generation = int(params["number_of_ants_per_generation"])
limit = int(params.get("population_limit", 0))

cities_csv_path = params.get("cities_path")
distance_matrix_path = params.get("distance_matrix_path")

# Load the data from a CSV file
citiesCSV = pandas.read_csv(cities_csv_path)
distance_matrix = pandas.read_csv(distance_matrix_path)
number_of_cities = len(citiesCSV)

# Construct a distance matrix
dist_matrix_csv = pandas.read_csv(distance_matrix_path)
dist_matrix = []
for i in range(len(dist_matrix_csv)):
    row = []
    for dist in dist_matrix_csv.loc[i][1:]:
        row.append(int(dist))
    dist_matrix.append(row)


# For constrained TSP - extract populations of cities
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

