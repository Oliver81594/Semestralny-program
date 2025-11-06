import geopandas                    # for displaying geographical data
import matplotlib.pyplot as plt     # provides GUI

class GUI():
    """
    Simple GUI using matplotlib library
    """
    def __init__(self, citiesCSV):
        """
        Initializes properties, prepares plot and transforms geographical coordinates into graph coordinates.
        """
        # https://geopandas.org/en/latest/gallery/create_geopandas_from_pandas.html
        self.gdf = geopandas.GeoDataFrame(
            citiesCSV, geometry=geopandas.points_from_xy(citiesCSV.Longitude, citiesCSV.Latitude), crs="EPSG:4326"
        )

        # Load the map of world
        world = geopandas.read_file("ne_10m_admin_0_countries.zip")

        # Get mininimum and maximum coordinates to zoom in the map
        min_long = citiesCSV.min()["Longitude"]
        max_long = citiesCSV.max()["Longitude"]
        min_lat = citiesCSV.min()["Latitude"]
        max_lat= citiesCSV.max()["Latitude"]

        # margin for the borders of the map
        m = 0.2

        # Draw the blank map 
        ax = world.clip([min_long-m, min_lat-m, max_long+m, max_lat+m]).plot(color="white", edgecolor="black")

        # Plot geographical data - cities in this case
        self.gdf.plot(ax=ax, color="red", markersize=10)


    def draw_line(self, city1, city2):
        """
        Plots the route between two given cities.
        """
        # Takes indices of two cities and plots a line between them
        c1 = self.gdf.loc[city1]["geometry"]
        c2 = self.gdf.loc[city2]["geometry"]
        plt.plot([c1.x, c2.x], [c1.y, c2.y], c="black")

    def draw_route(self, path):
        """
        Plots the final solution as a set of routes between consecutive cities.
        """
        for i in range(1, len(path)):
            self.draw_line(path[i-1], path[i])
        plt.show()