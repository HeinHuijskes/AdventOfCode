from src.PythonFramework.Day import Day
from math import sqrt


class Solver(Day):
    test_answers = ["dceacbed", "edebcaac"]
    answers = ["tpnvcjwbjtbvcjtp", "vbtjwbpnjcjwbpnv"]

    def parse(self, data: list[str]):
        return data[0][6:], int(data[1][16:]), int(data[2][17:])

    def posToN(self, pos):
        N = int(sqrt(2*pos + 1/4)-1/2) + 1
        offset = int(1/2*(N**2+N)) - pos - 1
        return N + offset - 1

    def findPassword(self, seed, start, length):
        password = [start-1+i for i in range(length)]
        result = ''
        for letter in password:
            while letter >= len(seed):
                letter -= len(seed)
                letter = self.posToN(letter)
            result += seed[letter]
        return result

    def solvePartOne(self, data):
        seed, start, length = data
        return self.findPassword(seed, start, length)

    def solvePartTwo(self, data):
        seed, start, length = data
        return self.findPassword(seed, start+100000000000000, length)
