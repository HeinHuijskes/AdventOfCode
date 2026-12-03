from src.PythonFramework.Day import Day
import src.PythonFramework.Algorithms as algs


class Solver(Day):
    test_answers = [2, 6]
    answers = [384, 1785]
    # test = True
    # testOnly = True

    def parse(self, data: list[str]):
        return [[x == '#' for x in line] for line in data]

    def solvePartOne(self, data):
        squares = 0

        for y, row in enumerate(data[:-1]):
            for x, col in enumerate(row[:-1]):
                if not col:
                    continue

                for size in range(1,len(row)-x):
                    if y+size == len(data):
                        break

                    if row[x+size] and data[y+size][x] and data[y+size][x+size]:
                        squares += 1

        return squares

    def solvePartTwo(self, data):
        squares = 0

        for y, row in enumerate(data[:-1]):
            for x, col in enumerate(row[:-1]):
                if not col:
                    continue

                for size in range(1,len(row)-1):
                    # The bottom right corner is still always on row (y+size)
                    if y+size == len(data):
                        break

                    for rot in range(size):
                        y2, x2 = y+rot, x+size-rot     # top right corner
                        y3, x3 = y+size-rot, x-rot     # bottom left corner
                        y4, x4 = y+size, x+size-2*rot  # bottom right corner

                        if x3 < 0 or y3 < 0:
                            # Further rotation is out of bounds
                            break
                        if y2 >= len(data) or x2 >= len(row):
                            # Current rotation is still out of bounds
                            continue

                        if data[y2][x2] and data[y3][x3] and data[y4][x4]:
                            squares += 1
                    
        return squares
