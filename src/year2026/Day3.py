from src.PythonFramework.Day import Day


class Solver(Day):
    test_answers = [2, 6]
    answers = [384, 1785]
    # test = True
    # testOnly = True

    def parse(self, data: list[str]):
        return [[x == '#' for x in line] for line in data]

    def countSquares(self, data):
        squares = 0
        # Only look at known trees [O(n²)]
        for i in range(len(self.trees)):
            x,y = self.trees[i]       # top left corner

            # Look at corners [O(n²)]
            for x2, y2 in self.trees: # top right corner
                if y2 != y or x2 <= x:
                    continue
                d = x2-x

                x3, y3 = x, y+d      # bottom left corner
                if y3 >= self.side or not data[y3][x3]:
                    continue

                x4, y4 = x+d, y+d    # bottom right corner
                if data[y4][x4]:
                    squares += 1
        return squares

    def countSquaresRotate(self, data):
        squares = 0
        for i in range(len(self.trees)):
            x,y = self.trees[i]

            for x2, y2 in self.trees:
                if x2 <= x or y2 < y:
                    continue
                dx, dy = x2-x, y2-y

                x3, y3 = x-dy, y+dx
                # Additional out of bounds checks
                if x3 < 0 or y3 >= self.side or not data[y3][x3]:
                    continue

                x4, y4 = x+dx-dy, y+dx+dy
                if x4 >= 0 and y4 < self.side and data[y4][x4]:
                    squares += 1
        return squares

    def solvePartOne(self, data):
        # Consider a side to be n for O(n) purposes
        self.side = len(data)
        self.trees = [(x,y) for x in range(self.side) for y in range(self.side) if data[y][x]]
        return self.countSquares(data)

    def solvePartTwo(self, data):
        return self.countSquaresRotate(data)
