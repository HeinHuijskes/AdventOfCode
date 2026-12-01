from src.PythonFramework.Day import Day
import src.PythonFramework.Algorithms as algs
from math import prod


class Solver(Day):
    test_answers = [186276, 193050]
    answers = [50516100, 65444400]

    def parse(self, data: list[str]):
        lines = [int(x) for x in data]
        d = {line: 0 for line in lines}
        for line in lines:
            d[line] += 1
        return sorted(d.items(), key=lambda t: t[1])

    def solvePartOne(self, data):
        return prod([x[0] for x in data[-3:]])

    def solvePartTwo(self, data):        
        return prod([x[0] for x in data[:3]])
