from graph import Graph
from math import sqrt
import sys

def euclidean_distance(zone1, zone2):
    return (sqrt((zone1['x'] - zone2['x']) ** 2 + (zone1['y'] - zone2['y']) ** 2))

def parse_line(line, graph_adj):
    elements = line.split()
    elements_size = len(elements)

    if (elements_size == 0 or 
        elements_size > 5 or
        elements[0] not in ["start_hub:", "end_hub:", "hub:", "connection:"] or 
        (elements_size != 2 and elements[0] == "connection:") or
        (elements_size < 4 and elements[0] != "connection:") or
        (elements[0] == "start_hub:" and graph_adj.start != None) or
        elements[0] == "end_hub:" and graph_adj.end != None):
        raise ValueError("Invalid Map")
    if (elements[0] == "start_hub:"):
        graph_adj.start = elements[1]
    if (elements[0] == "end_hub:"):
        graph_adj.end = elements[1]
    if (elements[0] != "connection:"):
        x = int(elements[2])
        y = int(elements[3])
        graph_adj.graph[elements[1]] = {"x":x, "y":y, "zone":"normal", "connections":[]}
        if (elements_size == 5):
            zone_type = elements[4].split('=')
            if (len(zone_type) != 2 or zone_type[0] != "zone" or zone_type[1] not in ["normal", "blocked", "restricted"]):
                raise ValueError("Invalid Map")
            else:
                graph_adj.graph[elements[1]]["zone"] = zone_type[1]
    else :
        connection = elements[1].split("-")
        if (len(connection) != 2 or 
            connection[0] not in list(graph_adj.graph.keys()) or 
            connection[1] not in list(graph_adj.graph.keys())):
            raise ValueError("Invalid Map")
        else :
            if graph_adj.graph[connection[0]]["zone"] == "blocked" or graph_adj.graph[connection[1]]["zone"] == "blocked":
                graph_adj.graph[connection[0]]["connections"].append((connection[1], "inf"))
                graph_adj.graph[connection[1]]["connections"].append((connection[0], "inf"))
            else :
                distance = euclidean_distance(graph_adj.graph[connection[0]], graph_adj.graph[connection[1]])
                graph_adj.graph[connection[0]]["connections"].append((connection[1], distance))
                graph_adj.graph[connection[1]]["connections"].append((connection[0], distance))
        

def read_map(filename):
    graph_adj = Graph()
    count_lines = 0

    try :
        f = open(filename, mode="rt")
        try :
            for line in f:
                count_lines += 1
                parse_line(line.strip(), graph_adj)
            if count_lines == 0:
                raise ValueError("Invalid Map")
            f.close()
            return graph_adj
        except Exception as e:
            f.close()
            print(f"{e}")
            sys.exit(1)
    except IOError:
        print("Could not open the map")
        sys.exit(1)
