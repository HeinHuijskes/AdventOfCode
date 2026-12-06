from src.PythonFramework.Day import Day
from math import sqrt


class Solver(Day):
    test_answers = [6, "12,22"]
    answers = [1079, "31,40"]
    test = True
    # testOnly = True

    def parse(self, data: list[str]):
        result = []
        for line in data:
            light, connected = line.split('-')
            result.append((int(light), [int(x) for x in connected.split(',')]))
        return result

    def makeNodeMap(self, data):
        node_map = {node: [] for node, _ in data}
        for node, neighbours in data:
            for neighbour in neighbours:
                node_map[node].append(neighbour)

                if neighbour not in node_map:
                    node_map[neighbour] = []
                if node not in node_map[neighbour]:
                    node_map[neighbour].append(node)
        return node_map

    def categorizeNodes(self, nodes):
        '''Divide nodes into side, corner, or internal category'''
        sides, corners, internal = [], [], []
        for node in nodes:
            if len(self.node_map[node]) == 2:
                corners.append(node)
            elif len(self.node_map[node]) == 3:
                sides.append(node)
            else:
                internal.append(node)
        return sides, corners, internal

    def findNext(self, current, past):
        '''Find next node. Return updated `past, current`'''
        for node in self.node_map[current]:
            # Avoid past and internal nodes
            if not node == past and not len(self.node_map[node]) == 4:
                return current, node
        return

    def solvePartOne(self, data):
        self.node_map = self.makeNodeMap(data)
        internal = self.node_map.keys()
        self.rings = []
        past = 0

        # Remove the outer ring each loop [O(n)]
        while True:
            sides, corners, internal = self.categorizeNodes(internal)
            current = corners[0]
            self.rings.append([current])

            # Walk along sides of the square [O(√n)]
            side = int(sqrt(len(internal)))
            for _ in range(4*(side+1)-1):
                # Find the next node [O(1)]
                past, current = self.findNext(current, past)
                self.rings[-1].append(current)

            # Remove edges to the outside ring for the next loop [O(√n)]
            for node in sides:
                for neighbour in self.node_map[node]:
                    self.node_map[neighbour].remove(node)

            if len(internal) == 1:
                self.rings.append(internal)
                return internal[0]

    def solvePartTwo(self, data):
        return 'No part 2 solution yet'
