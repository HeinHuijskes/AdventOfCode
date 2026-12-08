from src.PythonFramework.Day import Day
import src.PythonFramework.Algorithms as algs


class Solver(Day):
    test_answers = ["dceacbed", "edebcaac"]
    answers = ["tpnvcjwbjtbvcjtp", "vbtjwbpnjcjwbpnv"]

    def parse(self, data: list[str]):
        return data[0][6:], int(data[1][16:]), int(data[2][17:])

    def getSeq(self, nr, seed):
        N = 0
        track = len(seed)
        while track+N < nr:
            N += 1
            track += N
        return N, track

    def findPassword(self, seed, start, length):
        start -= 1
        password = [start+i for i in range(length)]
        N, seq = self.getSeq(start, seed)

        change = True
        while change:
            change = False
            new_password = []

            for letter in password:
                if 0 <= letter < len(seed):
                    new_password.append(letter)
                    continue
                change = True
                
                if not (seq <= letter <= seq + N):
                    N, seq = self.getSeq(letter, seed)
                new_password.append(2*N + seq - letter)

            password = new_password

        return ''.join([seed[letter] for letter in password])

    def solvePartOne(self, data):
        seed, start, length = data
        return self.findPassword(seed, start, length)

    def solvePartTwo(self, data):
        seed, start, length = data
        return self.findPassword(seed, start+100000000000000, length)
