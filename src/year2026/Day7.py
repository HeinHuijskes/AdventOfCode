from src.PythonFramework.Day import Day
import src.PythonFramework.Algorithms as algs
import matplotlib.pyplot as plt
import z3


class Solver(Day):
    test_answers = ["10185,13797", "123,456"]
    answers = ["12663,19080", "17132,18989"]

    def parse(self, data: list[str]):
        return [line.split(' ') for line in data]

    def addNodes(self, nodeMap, nodes):
        for node in nodes:
            if node not in nodeMap:
                nodeMap[node] = []
        for i in range(len(nodes)-1):
            node = nodes[i]
            for j in range(i, len(nodes)):
                # Currently still doubling some nodes
                # Consider mapping to the specific line rather than nodes?
                node2 = nodes[j]
                nodeMap[node].append(node2)
                nodeMap[node2].append(node)

    def getNodes(self, data):
        nodeMap = {}
        for line in data:
            node = line[0]
            nodes = [node]
            if line[2] == 'at':
                pass
            elif line[3] == 'from':
                nodes.append(line[4])
            else:
                nodes += [line[3], line[5]]
            self.addNodes(nodeMap, nodes)
        return nodeMap

    def BFS(self, start):
        queue = [start]
        nodes = []

        while len(queue) > 0:
            node = queue.pop()
            nodes.append(node)
            new_nodes = self.nodeMap[node]
            for new_node in new_nodes:
                if new_node not in nodes:
                    queue.append(new_node)
        return nodes

    def solveZ3(self, data, goal):
        s = z3.Solver()
        nodes = self.BFS(goal)
        xs, ys = {}, {}

        for line in data:
            key = line[0]
            if key not in nodes:
                continue
            xs[key] = z3.Real(f'x{key}')
            ys[key] = z3.Real(f'y{key}')

            if line[2] == 'at':
                x, y = tuple(int(x) for x in line[3].split(','))
                s.add(xs[key] == x)
                s.add(ys[key] == y)

            elif line[3] == 'from':
                key2 = line[4]
                x, y = tuple(int(x) for x in line[2].split(','))
                if not key2 in xs:
                    xs[key2] = z3.Real(f'x{key2}')
                    ys[key2] = z3.Real(f'y{key2}')
                s.add(xs[key] == xs[key2] + x)
                s.add(ys[key] == ys[key2] + y)

            else:
                key3, key4 = line[3], line[5]
                if not key3 in xs:
                    xs[key3] = z3.Real(f'x{key3}')
                    ys[key3] = z3.Real(f'y{key3}')
                if not key4 in xs:
                    xs[key4] = z3.Real(f'x{key4}')
                    ys[key4] = z3.Real(f'y{key4}')
                s.add(2 * xs[key] == (xs[key3]+xs[key4]))
                s.add(2 * ys[key] == (ys[key3]+ys[key4]))

        result = s.check()
        if result == z3.sat:
            model = s.model()
            return f'{model[xs[goal]]},{model[ys[goal]]}'
        return

    def solvePartOne(self, data):
        self.nodeMap = self.getNodes(data)
        return self.solveZ3(data, 'SHOVEL')

    def solvePartTwo(self, data):
        return self.solveZ3(data, 'X')
