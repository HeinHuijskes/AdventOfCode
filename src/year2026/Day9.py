from src.PythonFramework.Day import Day
import z3
from copy import deepcopy


class Solver(Day):
    test_answers = [1853455, 2663193]
    answers = [7988213261, 8711660565]
    test=True

    def parse(self, data: list[str]):
        return [[x for x in line] for line in data]

    def pickShape(self, directions):
        left, right, up, down = directions
        if (left == 1 and right == 1) or (up == -1 and down == -1):
            return '-'
        if (left == -1 and right == -1) or (up == 1 and down == 1):
            return '|'
        if (left == 1 and up == 1) or (right == -1 and down == -1):
            return 'J'
        if (left == -1 and up == -1) or (right == 1 and down == 1):
            return 'F'
        if (left == 1 and down == 1) or (right == -1 and up == -1):
            return '7'
        if (left == -1 and down == -1) or (right == 1 and up == 1):
            return 'L'
        if sum([dir == -1 for dir in directions]) <= -3:
            return '#'
        return '.'

    def deduceShape(self, x, y):
        size = len(self.grid)
        directions = [0, 0, 0, 0]  # left, right, up, down

        if x == 0 or self.grid[y][x-1] == '#' or self.grid[y][x-1] == '7' or self.grid[y][x-1] == 'J' or self.grid[y][x-1] == '|':
            directions[0] = -1
        else:
            neighbour = self.grid[y][x-1]
            if neighbour == 'F' or neighbour == 'L' or neighbour == '-':
                directions[0] = 1

        if y == 0 or self.grid[y-1][x] == '#' or self.grid[y-1][x] == 'L' or self.grid[y-1][x] == 'J' or self.grid[y-1][x] == '-': 
            directions[2] = -1
        else:
            neighbour = self.grid[y-1][x]
            if neighbour == 'F' or neighbour == '7' or neighbour == '|':
                directions[2] = 1

        if x == size-1 or self.grid[y][x+1] == '#' or self.grid[y][x+1] == 'L' or self.grid[y][x+1] == 'F' or self.grid[y][x+1] == '|': 
            directions[1] = -1
        else:
            neighbour = self.grid[y][x+1]
            if neighbour == '7' or neighbour == 'J' or neighbour == '-':
                directions[1] = 1

        if y == size-1 or self.grid[y+1][x] == '#' or self.grid[y+1][x] == '7' or self.grid[y+1][x] == 'F' or self.grid[y+1][x] == '-': 
            directions[3] = -1
        else:
            neighbour = self.grid[y+1][x]
            if neighbour == 'L' or neighbour == 'J' or neighbour == '|':
                directions[3] = 1

        return directions

    def timeToPrint(self):
        shapeMap = {'.': 0, '#': 0, '|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
        total = 0
        for x in range(len(self.grid[0])):
            for y in range(len(self.grid)):
                shape = self.grid[y][x]
                total += shapeMap[shape] * (1 + y + 1000*x)
        return total

    def updateGrid(self, grid):
        change = True
        while change:
            change = False

            for x in range(len(grid[0])):
                for y in range(len(grid)):
                    cell = grid[y][x]

                    if len(cell) > 1 or cell == '.':
                        directions = self.deduceShape(x, y)
                        shape = self.pickShape(directions)
                        if shape != '.':
                            grid[y][x] = shape
                            change = True

    def solvePartOne(self, data):
        self.grid = data
        self.updateGrid(self.grid)
        return self.timeToPrint()

    def shapeOptions(self, x, y):
        left, right, up, down = self.deduceShape(x, y)
        shape = self.pickShape([left, right, up, down])
        if shape != '.':
            return shape
        shapes = ['#', '-', '|', '7', 'J', 'L', 'F']
        if sum([dir == 1 for dir in [left,right,up,down]]) > 0:
            shapes.remove('#')
        if left == -1:
            shapes.remove('-')
            shapes.remove('J')
            shapes.remove('7')
        elif left == 1:
            shapes.remove('|')
            shapes.remove('L')
            shapes.remove('F')
        if right == -1:
            shapes.remove('-')
            if 'L' in shapes: shapes.remove('L')
            if 'F' in shapes: shapes.remove('F')
        elif right == 1:
            if '|' in shapes: shapes.remove('|')
            if 'J' in shapes: shapes.remove('J')
            if '7' in shapes: shapes.remove('7')
        if up == -1:
            if '|' in shapes: shapes.remove('|')
            if 'L' in shapes: shapes.remove('L')
            if 'J' in shapes: shapes.remove('J')
        elif up == 1:
            if '-' in shapes: shapes.remove('-')
            if '7' in shapes: shapes.remove('7')
            if 'F' in shapes: shapes.remove('F')
        if down == -1:
            if '|' in shapes: shapes.remove('|')
            if '7' in shapes: shapes.remove('7')
            if 'F' in shapes: shapes.remove('F')
        elif down == 1:
            if '-' in shapes: shapes.remove('-')
            if 'L' in shapes: shapes.remove('L')
            if 'J' in shapes: shapes.remove('J')
        return shapes

    def getStart(self, coords=(-1,-1)):
        if coords[0] != -1:
            x, y = coords
            cell = self.grid[y][x]
            if cell in ['-', 'L', 'F']:
                return (x,y), (0, 1, 0, 0)
            else:
                return (x,y), (1, 0, 0, 0)
        else:
            start = '#'
            for x in range(len(self.grid[0])):
                cell = self.grid[0][x]
                if cell != '#':
                    start = cell
                if start in ['-', 'L', 'F']:
                    return (x,0), (0, 1, 0, 0)
                else:
                    return (x,0), (1, 0, 0, 0)

    def nextDir(self, left, right, up, down, shape):
        if shape == '|' or shape == '-':
            return left, right, up, down
        if shape == 'F':
            if up:
                return (0, 1, 0, 0)
            return (0, 0, 0, 1)
        if shape == 'L':
            if down:
                return (0, 1, 0, 0)
            return (0, 0, 1, 0)
        if shape == '7':
            if up:
                return (1, 0, 0, 0)
            return (0, 0, 0, 1)
        if shape == 'J':
            if down:
                return (1, 0, 0, 0)
            return (0, 0, 1, 0)
        raise ValueError

    def checkLoop(self, grid, start=(-1,-1)):
        (sx,sy), (l, r, u, d) = self.getStart(coords=start)
        self.loop = [(sx,sy)]
        x,y = sx-l+r, sy-u+d
        l,r,u,d = self.nextDir(l,r,u,d,grid[y][x])
        counter = 1
        while not (x == sx and y == sy):
            self.loop.append((x,y))
            x,y = x-l+r, y-u+d
            l,r,u,d = self.nextDir(l,r,u,d,grid[y][x])
            counter += 1
        hashtags = sum([sum([cell == '#' for cell in line]) for line in grid])
        return counter + hashtags == len(grid) * len(grid[0])

    def leftConstraint(self, z3_var, z3_left):
        or_list = []
        or_list.append(
            z3.Or([
                z3.And(
                # Left is a wall, so right must be a wall
                    z3.Or([
                        z3_left == self.shapeMap['#'],
                        z3_left == self.shapeMap['|'],
                        z3_left == self.shapeMap['J'],
                        z3_left == self.shapeMap['7']
                    ]),
                    z3.Or([
                        z3_var == self.shapeMap['#'],
                        z3_var == self.shapeMap['|'],
                        z3_var == self.shapeMap['F'],
                        z3_var == self.shapeMap['L']
                    ])
                ),
                z3.And(
                # Left is a pass, so right must be a pass
                    z3.Or([
                        z3_left == self.shapeMap['-'],
                        z3_left == self.shapeMap['F'],
                        z3_left == self.shapeMap['L']
                    ]),
                    z3.Or([
                        z3_var == self.shapeMap['-'],
                        z3_var == self.shapeMap['J'],
                        z3_var == self.shapeMap['7']
                    ])
                )
        ]))
        return or_list

    def upConstraint(self, z3_var, z3_up):
        or_list = []
        or_list.append(
            z3.Or([
                z3.And(
                # Up is a wall, so down must be a wall
                    z3.Or([
                        z3_up == self.shapeMap['#'],
                        z3_up == self.shapeMap['-'],
                        z3_up == self.shapeMap['J'],
                        z3_up == self.shapeMap['L']
                    ]),
                    z3.Or([
                        z3_var == self.shapeMap['#'],
                        z3_var == self.shapeMap['-'],
                        z3_var == self.shapeMap['F'],
                        z3_var == self.shapeMap['7']
                    ])
                ),
                z3.And(
                # Up is a pass, so down must be a pass
                    z3.Or([
                        z3_up == self.shapeMap['|'],
                        z3_up == self.shapeMap['F'],
                        z3_up == self.shapeMap['7']
                    ]),
                    z3.Or([
                        z3_var == self.shapeMap['|'],
                        z3_var == self.shapeMap['J'],
                        z3_var == self.shapeMap['L']
                    ])
                )
        ]))
        return or_list

    def neighbourConstraints(self, s):
        for x in range(len(self.z3_grid[0])):
            for y in range(len(self.z3_grid)):
                z3_var = self.z3_grid[y][x]
                if x == 0:
                    s.add(z3.Or([
                        z3_var == self.shapeMap['#'],
                        z3_var == self.shapeMap['|'],
                        z3_var == self.shapeMap['F'],
                        z3_var == self.shapeMap['L']
                    ]))
                if x == len(self.z3_grid[0])-1:
                    s.add(z3.Or([
                        z3_var == self.shapeMap['#'],
                        z3_var == self.shapeMap['|'],
                        z3_var == self.shapeMap['7'],
                        z3_var == self.shapeMap['J']
                    ]))
                if x > 0:
                    s.add(self.leftConstraint(z3_var, self.z3_grid[y][x-1]))
                if y == 0:
                    s.add(z3.Or([
                        z3_var == self.shapeMap['#'],
                        z3_var == self.shapeMap['-'],
                        z3_var == self.shapeMap['F'],
                        z3_var == self.shapeMap['7']
                    ]))
                if y == len(self.z3_grid)-1:
                    s.add(z3.Or([
                        z3_var == self.shapeMap['#'],
                        z3_var == self.shapeMap['-'],
                        z3_var == self.shapeMap['L'],
                        z3_var == self.shapeMap['J']
                    ]))
                if y > 0:
                    s.add(self.upConstraint(z3_var, self.z3_grid[y-1][x]))
        return

    def printZ3(self, model):
        for y in range(len(self.z3_grid)):
            line = ''
            for x in range(len(self.z3_grid[0])):
                z3_var = self.z3_grid[y][x]
                line += self.shapes[model[z3_var].as_long()]
            print(line)

    def z3GridToGrid(self, model):
        grid = []
        for y in range(len(self.z3_grid)):
            grid.append([])
            for x in range(len(self.z3_grid[0])):
                grid[-1].append(self.shapes[model[self.z3_grid[y][x]].as_long()])
        return grid

    def addLoopConstraint(self, s):
        s.add(z3.Not(
            z3.And([
                self.z3_grid[y][x] == self.shapeMap[self.grid[y][x]] for x,y in self.loop
            ])
        ))

    def restrictAllLoops(self, s):
        known = []
        unknown = [(x,y) for y in range(len(self.grid)) for x in range(len(self.grid[0]))]
        while len(unknown) > 0:
            (x,y) = unknown.pop()
            if (x,y) in known:
                continue
            if self.grid[y][x] == '#':
                known.append((x,y))
                continue
            self.checkLoop(self.grid, start=(x,y))
            self.addLoopConstraint(s)
            for lx, ly in self.loop:
                known.append((lx,ly))
        return

    def solvePartTwo(self, data):
        s = z3.Solver()
        self.shapes = ['#', '-', '|', '7', 'J', 'L', 'F']
        self.z3_shapes = [i for i in range(len(self.shapes))]
        self.shapeMap = {self.shapes[i]: i for i in self.z3_shapes}
        self.z3_grid = [[None for x in range(len(self.grid[0]))] for y in range(len(self.grid))]

        for x in range(len(self.grid[0])):
            for y in range(len(self.grid)):
                cell = self.grid[y][x]

                z3_var = z3.Int(f'x{x}y{y}')
                self.z3_grid[y][x] = z3_var
                s.add(z3_var >= 0)
                s.add(z3_var < len(self.z3_shapes))

                if cell == '.':
                    options = self.shapeOptions(x, y)
                    s.add(z3.Or([z3_var == self.shapeMap[option] for option in options]))
                    s.add(z3.Not(z3_var == self.shapeMap['#']))
                else:
                    s.add(z3_var == self.shapeMap[cell])
        self.neighbourConstraints(s)

        s.check()
        model = s.model()
        self.grid = self.z3GridToGrid(model)
        while not self.checkLoop(self.grid):

            self.restrictAllLoops(s)
            s.check()
            model = s.model()
            self.grid = self.z3GridToGrid(model)
        
        return self.timeToPrint()
