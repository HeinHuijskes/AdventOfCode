from src.PythonFramework.Day import Day
import z3


class Solver(Day):
    test_answers = [1853455, 2663193]
    answers = [7988213261, 8711660565]
    # test=True
    testOnly = True

    def parse(self, data: list[str]):
        return [[x for x in line] for line in data]
    
    def shapeOptions(self, x, y):
        '''Return shape options in cell based on neighbouring cells'''
        left, right, up, down = self.deduceShape(x, y)
        shapes = []
        if not (left == -1 or right == -1 or up == 1 or down == 1):
            shapes.append('-')
        if not (left == 1 or right == 1 or up == -1 or down == -1):
            shapes.append('|')
        if not (left == -1 or right == 1 or up == 1 or down == -1):
            shapes.append('7')
        if not (left == -1 or right == 1 or up == -1 or down == 1):
            shapes.append('J')
        if not (left == 1 or right == -1 or up == -1 or down == 1):
            shapes.append('L')
        if not (left == 1 or right == -1 or up == 1 or down == -1):
            shapes.append('F')
        return shapes

    def deduceShape(self, x, y):
        '''Determine neighbouring walls or passages of cell. -1 == wall, 0 == unknown, 1 == passage.
        '''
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

    def timeToPrint(self, grid):
        time = {'.': 0, '#': 0, '|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
        return sum([time[grid[y][x]] *(1+y+1000*x) for x in range(len(grid[0])) for y in range(len(grid))])

    def updateGrid(self, grid):
        change = True
        while change:
            change = False

            for x in range(len(grid[0])):
                for y in range(len(grid)):
                    cell = grid[y][x]

                    if len(cell) > 1 or cell == '.':
                        options = self.shapeOptions(x, y)
                        if len(options) == 1:
                            grid[y][x] = options[0]
                            change = True
        return

    def solvePartOne(self, data):
        self.grid = data
        self.updateGrid(self.grid)
        return self.timeToPrint(self.grid)

    def startDirection(self, x, y):
        if self.grid[y][x] in ['-', 'L', 'F']:
            return (x,y), (0, 1, 0, 0)
        else:
            return (x,y), (1, 0, 0, 0)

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

    def checkLoop(self, grid, sx=0, sy=0):
        (sx,sy), (l, r, u, d) = self.startDirection(sx, sy)
        self.loop = [(sx,sy)]
        x,y = sx-l+r, sy-u+d
        l,r,u,d = self.nextDir(l,r,u,d,grid[y][x])
        counter = 1
        while not (x == sx and y == sy):
            self.loop.append((x,y))
            x,y = x-l+r, y-u+d
            l,r,u,d = self.nextDir(l,r,u,d,grid[y][x])
            counter += 1
        return counter + self.hashtags == self.size

    def leftConstraint(self, z3_var, z3_left):
        return z3.Or([z3.And(  # Left is a wall, so right must be a wall
            z3.Or([z3_left == self.shapeMap[s] for s in ['#', '|', 'J', '7']]),
            z3.Or([z3_var == self.shapeMap[s] for s in ['#', '|', 'F', 'L']])),
            z3.And(  # Left is a pass, so right must be a pass
            z3.Or([z3_left == self.shapeMap[s] for s in ['-', 'F', 'L']]),
            z3.Or([z3_var == self.shapeMap[s] for s in ['-', 'J', '7']])
        )])

    def upConstraint(self, z3_var, z3_up):
        return z3.Or([z3.And(  # Up is a wall, so down must be a wall
            z3.Or([z3_up == self.shapeMap[s] for s in ['#', '-', 'J', 'L']]),
            z3.Or([z3_var == self.shapeMap[s] for s in ['#', '-', 'F', '7']])),
            z3.And(  # Up is a pass, so down must be a pass
            z3.Or([z3_up == self.shapeMap[s] for s in ['|', 'F', '7']]),
            z3.Or([z3_var == self.shapeMap[s] for s in ['|', 'J', 'L']])
        )])

    def neighbourConstraints(self, s):
        for x in range(len(self.z3_grid[0])):
            for y in range(len(self.z3_grid)):
                z3_var = self.z3_grid[y][x]
                shape = self.grid[y][x]
                if x > 0: left = self.grid[y][x-1]
                if y > 0: up = self.grid[y-1][x]
                if x == 0:
                    s.add(z3.Or([z3_var == self.shapeMap[s] for s in ['#', '|', 'F', 'L']]))
                if x == len(self.z3_grid[0])-1:
                    s.add(z3.Or([z3_var == self.shapeMap[s] for s in ['#', '|', '7', 'J']]))
                if x > 0 and not (shape != '.' and left != '.'):
                    s.add(self.leftConstraint(z3_var, self.z3_grid[y][x-1]))
                if y == 0:
                    s.add(z3.Or([z3_var == self.shapeMap[s] for s in ['#', '-', 'F', '7']]))
                if y == len(self.z3_grid)-1:
                    s.add(z3.Or([z3_var == self.shapeMap[s] for s in ['#', '-', 'J', 'L']]))
                if y > 0 and not (shape != '.' and up != '.'):
                    s.add(self.upConstraint(z3_var, self.z3_grid[y-1][x]))
        return

    def z3GridToGrid(self, model):
        grid = []
        for y in range(len(self.z3_grid)):
            grid.append([])
            for x in range(len(self.z3_grid[0])):
                grid[-1].append(self.shapes[model[self.z3_grid[y][x]].as_long()])
        return grid

    def addLoopConstraint(self, s):
        s.add(z3.Not(z3.And([
            self.z3_grid[y][x] == self.shapeMap[self.grid[y][x]] for x,y in self.loop
        ])))

    def restrictAllLoops(self, s):
        known = []
        for x in range(len(self.grid[0])):
            for y in range(len(self.grid)):

                if self.grid[y][x] == '#':
                    known.append((x,y))
                    continue
                if (x,y) in known:
                    continue

                self.checkLoop(self.grid,x,y)
                self.addLoopConstraint(s)
                for lx, ly in self.loop:
                    known.append((lx,ly))
        return

    def solvePartTwo(self, data):
        self.hashtags = sum([sum([cell == '#' for cell in line]) for line in self.grid])
        self.size = len(self.grid[0]) * len(self.grid)
        self.shapes = ['#', '-', '|', '7', 'J', 'L', 'F']
        self.z3_shapes = [i for i in range(len(self.shapes))]
        self.shapeMap = {self.shapes[i]: i for i in self.z3_shapes}
        self.z3_grid = [[z3.Int(f'x{x}y{y}') for x in range(len(self.grid[0]))] for y in range(len(self.grid))]
        s = z3.Solver()

        for x in range(len(self.grid[0])):
            for y in range(len(self.grid)):
                cell = self.grid[y][x]

                z3_var = self.z3_grid[y][x]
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
        
        return self.timeToPrint(self.grid)
