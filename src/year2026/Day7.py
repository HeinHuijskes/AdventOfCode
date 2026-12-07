from src.PythonFramework.Day import Day
import src.PythonFramework.Algorithms as algs
import matplotlib.pyplot as plt
import z3


class Solver(Day):
    test_answers = ["10185,13797", "123,456"]
    answers = ["12663,19080", "17132,18989"]

    def parse(self, data: list[str]):
        return [line.split(' ') for line in data]

    def solveZ3(self, data, goal):
        s = z3.Solver()
        xs, ys = {}, {}

        for line in data:
            key = line[0]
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
        return self.solveZ3(data, 'SHOVEL')

    def solvePartTwo(self, data):
        return self.solveZ3(data, 'X')
