from src.PythonFramework.Day import Day
from src.PythonFramework.Misc import TUI
from time import sleep
from random import shuffle


class Solver(Day):
    test_answers = [1853455, 2663193]
    answers = [7988213261, 8711660565]

    def parse(self, data: list[str]):
        return [[x for x in line] for line in data]

    def timeToPrintCells(self):
        time = {
            (0,0,1,1): 2, (1,1,0,0): 3, (0,1,0,1): 5,
            (1,0,0,1): 7, (0,1,1,0): 11, (1,0,1,0): 13,
        }
        total = 0
        for x in range(self.sizex):
            for y in range(self.sizey):
                cell = self.grid[y+1][x+1]
                key = cell.free()
                if sum(cell.block()) != 4 and key in time:
                    total += time[key]*(1+y+1000*x)
        return total

    class Cell:
        # Blocked and free: left, right, up, down
        bl, br, bu, bd = 0, 0, 0, 0
        fl, fr, fu, fd = 0, 0, 0, 0
        def free(self):
            return (self.fl, self.fr, self.fu, self.fd)
        def block(self):
            return (self.bl, self.br, self.bu, self.bd)

    def updateCell(self, x, y, disjoint=False):
        cell = self.grid[y][x]
        total = sum(cell.free())+sum(cell.block())
        if total == 4:
            return False
        l, r = self.grid[y][x-1], self.grid[y][x+1] 
        u, d = self.grid[y-1][x], self.grid[y+1][x]

        if l.fr: cell.fl = 1
        if r.fl: cell.fr = 1
        if u.fd: cell.fu = 1
        if d.fu: cell.fd = 1

        if l.br: cell.bl = 1
        if r.bl: cell.br = 1
        if u.bd: cell.bu = 1
        if d.bu: cell.bd = 1

        if cell.br and cell.bl: cell.fu, cell.fd = 1, 1
        elif cell.bd and cell.bu: cell.fl, cell.fr = 1, 1
        elif cell.br and cell.bu: cell.fl, cell.fd = 1, 1
        elif cell.br and cell.bd: cell.fl, cell.fu = 1, 1
        elif cell.bl and cell.bu: cell.fr, cell.fd = 1, 1
        elif cell.bl and cell.bd: cell.fr, cell.fu = 1, 1

        if disjoint:
            self.updateSets(x,y,cell)
            if not len(self.disj_sets[(1,1)]) == self.sizex*self.sizey-self.obs:
                if self.shareSet(x,y,x-1,y) and not cell.fl: cell.bl = 1
                if self.shareSet(x,y,x+1,y) and not cell.fr: cell.br = 1
                if self.shareSet(x,y,x,y-1) and not cell.fu: cell.bu = 1
                if self.shareSet(x,y,x,y+1) and not cell.fd: cell.bd = 1

        if cell.fr and cell.fl: cell.bu, cell.bd = 1, 1
        elif cell.fd and cell.fu: cell.bl, cell.br = 1, 1
        elif cell.fr and cell.fu: cell.bl, cell.bd = 1, 1
        elif cell.fr and cell.fd: cell.bl, cell.bu = 1, 1
        elif cell.fl and cell.fu: cell.br, cell.bd = 1, 1
        elif cell.fl and cell.fd: cell.br, cell.bu = 1, 1

        return total != sum(cell.free())+sum(cell.block())

    def updateSets(self, x, y, cell):
        '''Update and potentially merge this cell with neighbours'''
        if cell.fl: self.joinSets(x,y,x-1,y)
        if cell.fr: self.joinSets(x,y,x+1,y)
        if cell.fu: self.joinSets(x,y,x,y-1)
        if cell.fd: self.joinSets(x,y,x,y+1)
        return

    def joinSets(self, x1, y1, x2, y2):
        '''Merge cell sets if they are not already the same set'''
        if self.shareSet(x1, y1, x2, y2):
            return
        new_set = self.disj_sets[(x1,y1)] + self.disj_sets[(x2,y2)]
        for x,y in new_set:
            self.disj_sets[(x,y)] = new_set
        return

    def shareSet(self, x1, y1, x2, y2):
        '''Check if two cells share a set'''
        # Don't consider wall cells
        if x2 == 0 or y2 == 0 or x2 == self.sizex+1 or y2 == self.sizey+1:
            return False
        set1, set2 = self.disj_sets[(x1,y1)], self.disj_sets[(x2,y2)]
        return set1[0] == set2[0] and set1[1] == set2[1]

    def createGrid(self, data, disjoint=False):
        '''Create a grid of cells with initial values'''
        self.grid = []

        # Pad the grid with a wall around it
        for y in range(self.sizey+2):
            row = []
            for x in range(self.sizex+2):
                cell = self.Cell()

                # Wall cells are blocked
                if x == 0 or y == 0 or x == self.sizex+1 or y == self.sizey+1:
                    cell.bl, cell.br, cell.bu, cell.bd = 1, 1, 1, 1
                else:
                    shape = data[y-1][x-1]

                    # Convert all intial shapes into directions
                    cell.fl = int(shape in '-J7')
                    cell.fr = int(shape in '-LF')
                    cell.fu = int(shape in '|JL')
                    cell.fd = int(shape in '|7F')
                    cell.bl = int(shape in '#|LF')
                    cell.br = int(shape in '#|J7')
                    cell.bu = int(shape in '#-F7')
                    cell.bd = int(shape in '#-LJ')

                    if disjoint: self.updateSets(x,y,cell)
                row.append(cell)
            self.grid.append(row)
        return

    def updateGrid(self, disjoint=False):
        change = True
        counter = 0
        while change:
            # self.printGrid(disjoint=disjoint)
            counter += 1
            change = False
            for x in range(self.sizex):
                for y in range(self.sizey):
                    if self.updateCell(x+1,y+1,disjoint=disjoint):
                        change = True
        return self.timeToPrintCells()


    def solvePartOne(self, data):
        # Pretty grid colours
        self.colours = [TUI.BLUE, TUI.CYAN, TUI.GREEN, TUI.WARN, TUI.FAIL, TUI.PURPLE, TUI.WHITE]
        shuffle(self.colours)

        self.sizex, self.sizey = len(data[0]), len(data)
        self.obs = sum([sum([cell == '#' for cell in line]) for line in data])
        self.createGrid(data)
        return self.updateGrid()

    def solvePartTwo(self, data):
        self.disj_sets = {(x+1,y+1): [(x+1,y+1)] for y in range(self.sizey) for x in range(self.sizex)}
        for x in range(self.sizex):
            for y in range(self.sizey):
                self.updateSets(x+1,y+1,self.grid[y+1][x+1])
        return self.updateGrid(disjoint=True)

    def printGrid(self, disjoint=False):
        colourMap = {(x+1,y+1): self.colours[(x+y)%len(self.colours)] for y in range(self.sizey) for x in range(self.sizex)}

        sleep(0.5)
        shapeMap = {
            (0,0,1,1): '║', (0,0,0,1): '^', (0,0,1,0): 'v', (0,1,0,0): '<', (1,0,0,0): '>',
            (1,1,0,0): '═', (0,1,1,0): '╚', (0,1,0,1): '╔', (1,0,1,0): '╝', (1,0,0,1): '╗',
        }

        for y in range(max(0,self.sizey-40),self.sizey):
            line = ''
            for x in range(self.sizex):
                cell = self.grid[y+1][x+1]
                if sum(cell.block()) == 4:
                    shape = '#'
                elif sum(cell.free()) == 0:
                    shape = ' '
                else:
                    shape = shapeMap[cell.free()]
                    if disjoint:
                        colour = colourMap[self.disj_sets[(x+1,y+1)][0]]
                        shape = colour + shape + TUI.ENDC
                line += shape
            print(line)
