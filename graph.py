from pprint import pprint
from os import environ
import pygame


class Graph:
    graph = {}
    start = None
    end = None
    path = None

    def __init__(self):
        pass

    def print_graph(self):
        print(f"start: {self.start}")
        print(f"end: {self.end}")
        pprint(self.graph)

    def __path(self):
        path_connections = []
        node_count = len(self.path)
        for i in range(node_count):
            if (i + 1 < node_count):
                path_connections.append([self.path[i], self.path[i + 1]])
        return path_connections

    def print_path(self):
        print(self.path)
    def show_graph(self):
        environ["PYGAME_HIDE_SUPPORT_PROMPT"] = '1'
        pygame.init()
        screen = pygame.display.set_mode((600, 600))
        screen.fill((0, 0, 0))
        run = True
        while run:
            for event in pygame.event.get():
                if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                    run = False
            for node in self.graph:
                for connection in self.graph[node]["connections"]:
                    if [node, connection[0]] not in self.__path() and [connection[0], node] not in self.__path():
                        node1 = (self.graph[connection[0]]["x"] * 600 / 10, self.graph[connection[0]]["y"] * 600 / 10)
                        node2 = (self.graph[node]["x"] * 600 / 10, self.graph[node]["y"] * 600 / 10)
                        pygame.draw.line(screen, (128, 128, 128), node1, node2, 7)
            for connection in self.__path():
                node1 = (self.graph[connection[0]]["x"] * 600 / 10, self.graph[connection[0]]["y"] * 600 / 10)
                node2 = (self.graph[connection[1]]["x"] * 600 / 10, self.graph[connection[1]]["y"] * 600 / 10)
                pygame.draw.line(screen, (0, 100, 20), node1, node2, 7)
            for node in self.graph:
                if node == self.start:
                    pygame.draw.circle(screen, (0, 100, 180), (self.graph[node]["x"] * 600 / 10, self.graph[node]["y"] * 600 / 10), 20, 0)
                elif node == self.end:
                    pygame.draw.circle(screen, (0, 100, 20), (self.graph[node]["x"] * 600 / 10, self.graph[node]["y"] * 600 / 10), 20, 0)
                elif self.graph[node]["zone"] == "normal":
                    pygame.draw.circle(screen, (128, 128, 128), (self.graph[node]["x"] * 600 / 10, self.graph[node]["y"] * 600 / 10), 20, 0)
                elif self.graph[node]["zone"] == "blocked":
                    pygame.draw.circle(screen, (200,  10 , 0), (self.graph[node]["x"] * 600 / 10, self.graph[node]["y"] * 600 / 10), 20, 0)
                elif self.graph[node]["zone"] == "restricted":
                    pygame.draw.circle(screen, (255, 165, 20), (self.graph[node]["x"] * 600 / 10, self.graph[node]["y"] * 600 / 10), 20, 0)
            pygame.display.update()
        pygame.quit()
