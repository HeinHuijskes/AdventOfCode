from src.PythonFramework.Day import Day
import src.PythonFramework.Algorithms as algs


class Solver(Day):
    test_answers = [23, 103]
    answers = [3690, 6115]

    def parse(self, data: list[str]):
        return data[0]

    def distance(self, goal, state):
        pattern = "roygbvroygbv"
        pattern = pattern[pattern.index(state)+1:]
        return pattern.index(goal) + 1

    def solvePartOne(self, data):
        current = 'r'
        total = 0
        for goal in data:
            total += self.distance(goal, current)
            current = goal
        return total

    def solvePartTwo(self, data):
        result = ""
        for goal in "rvbgyo":
            for char in data:
                if goal == char:
                    result += char
        return self.solvePartOne(result)
