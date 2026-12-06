from src.PythonFramework.Day import Day
import networkx as nx
import matplotlib.pyplot as plt



class Solver(Day):
    test_answers = [6, None]
    answers = [None, None]
    test = True
    # testOnly = True

    def parse(self, data: list[str]):
        result = []
        for line in data:
            light, connected = line.split('-')
            result.append((int(light), [int(x) for x in connected.split(',')]))
        return result

    def solvePartOne(self, data):
        connections = {}

        G = nx.Graph()

        for light, connected in data:
            G.add_node(light)

        for light, connected in data:
            for connection in connected:
                G.add_edge(light, connection)

        colours = []
        for node in G:
            if node in [1, 2, 3, 2026]:
                colours.append("lightgreen")
            else:
                colours.append("lightblue")

        pos = nx.spring_layout(G, k=1.0, iterations=500)
        nx.draw(G, pos, with_labels=True, node_color=colours, node_size=150, font_size=5)
        plt.show()


    def solvePartTwo(self, data):
        return 'No part 2 solution yet'
