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

    def appendRing(self, ring, coords, side, offset=0):
        '''Place one ring into the proper coordinates on a grid'''
        start, end = offset, side+offset
        for i in range(start, end):
            # Top left to top right
            coords[start][i] = ring[i-offset]
            # Top right to bottom right
            coords[i][end] = ring[i-offset+side]
            # Bottom right to bottom left
            coords[end][end+offset-i] = ring[i-offset+2*side]
            # Bottom left to top left
            coords[end+offset-i][start] = ring[i-offset+3*side]

    def fixRing(self, ring, side, previousRing):
        '''Align the ring properly'''
        for i in range(0, side*4, side):
            topLeft = previousRing[-1]
            if ring[i] in self.node_map[topLeft]:
                # Reshape the ring
                ring = ring[i:] + ring[:i]
                # If necessary, reverse rotation of the ring
                if not ring[-1] in self.node_map[previousRing[-2]]:
                    ring = [ring[0]] + list(reversed(ring[1:]))
                return ring
        return

    def repairRings(self):
        # The rings making up the square are currently still unordered
        # So connect them to the right coords
        side = int(sqrt(len(self.node_map)))
        coords = [[None for x in range(side)] for y in range(side)]

        for offset, ring in enumerate(self.rings):
            # Order the ring by aligning it with the previous ring
            if offset > 0 and len(ring) > 1:
                ring = self.fixRing(ring, side-1, previous)
            previous = ring
            self.appendRing(ring, coords, side-1, offset)
            side -= 2
        coords[offset][offset] = self.rings[-1][0]
        return coords

    def solvePartTwo(self, data):
        coordinates = self.repairRings()
        side = len(coordinates)

        # Skip test case
        if side == 3:
            return

        for y in range(len(coordinates)):
            for x in range(len(coordinates[0])):
                node = coordinates[y][x]
                if node == 1:
                    x1, y1 = x, y
                if node == 2:
                    x2, y2 = x, y
                if node == 3:
                    x3, y3 = x, y
                if node == 2026:
                    x4, y4 = x, y

        dx1, dy1 = (47,30)
        dx2, dy2 = (29,59)
        dx3, dy3 = (56,35)

        while not (dx1-x1 == dx2-x2 == dx3-x3 and dy1-y1 == dy2-y2 == dy3-y3):
            # Rotate
            x1, x2, x3, x4, y1, y2, y3, y4 = [2*(side//2)-y for y in [y1, y2, y3, y4 ]] + [x1, x2, x3, x4]
            if dx1-x1 == dx2-x2 == dx3-x3 and dy1-y1 == dy2-y2 == dy3-y3:
                break
            # Flip
            x1, x2, x3, x4 = [side-x for x in [x1, x2, x3, x4]]

        return f'{x4+dx1-x1},{y4+dy1-y1}'
