import warnings
warnings.filterwarnings("ignore")

from dijkstra import dijkstra_algo
from parsing import read_map
import sys

if __name__ == "__main__" :
    if (len(sys.argv) != 2):
        print("Invalid Arguments")
        sys.exit(1)
    graph = read_map(sys.argv[1])
    graph.path = dijkstra_algo(graph.graph, graph.start, graph.end)
    graph.print_path()
    graph.show_graph()

