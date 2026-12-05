from src.PythonFramework.Day import Day
import src.PythonFramework.Algorithms as algs
from itertools import permutations
from sortedcontainers import SortedList


class Solver(Day):
    test_answers = [4268, 35332647]
    answers = [21505, 39105514]
    test = True

    def parse(self, data: list[str]):
        return data[0].split(' ')

    def do_operation(self, operation, current):
        if len(operation) == 3:  # Numerical
            return current*10 + int(operation[1])

        elif len(operation) == 4:
            if operation[1] == "*":  # Multiply
                return current * int(operation[2])

            else:  # Divide
                return current // int(operation[2])

        elif len(operation) == 5:  # Octal
            return int(oct(current)[2:])

        elif len(operation) == 6:
            if operation[1:5] == "bksp":  # Backspace
                return current // 10

            else:  # Replace
                return int(''.join([x if x!= operation[1] else operation[4] for x in str(current)]))

    def press_buttons(self, data, maxDepth=-1):
        known = SortedList([0])
        queue = [(0, 1)]

        while len(queue) > 0:
            current, depth = queue.pop(0)

            for operation in data:
                new = self.do_operation(operation, current)
                if new > 9999 or new in known:
                    continue

                known.add(new)
                if maxDepth < 0 or depth < maxDepth:
                    queue.append((new, depth+1))

        return sum([x for x in known])

    def solvePartOne(self, data):
        return self.press_buttons(data, maxDepth=3)

    def solvePartTwo(self, data):
        return self.press_buttons(data)
