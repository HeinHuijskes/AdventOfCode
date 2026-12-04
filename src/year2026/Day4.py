from src.PythonFramework.Day import Day


class Solver(Day):
    test_answers = [31, 16]
    answers = [7924, 1872]

    def parse(self, data: list[str]):
        return [[0 if x == '?' else ord(x) for x in line] for line in data]

    def checkAhead(self, barcode, step):
        """
        Look ahead at `step` intervals for each letter in the instruction `barcode[:step]`.
        Return False if there are multiple letters in some set of intervals.
        """
        for offset in range(step):
            the_letter = barcode[offset]  # The one letter for this set of intervals
            for index in range(0, len(barcode)-offset, step):
                letter = barcode[index+offset]
                if letter == 0:
                    continue
                if the_letter == 0:
                    the_letter = letter
                if letter != the_letter:
                    return False
        return True

    def checkBarcode(self, barcode):
        """Find the shortest length for an instruction that repeats to form `barcode`"""
        for inst_len in range(1, len(barcode)+1):
            if self.checkAhead(barcode, inst_len):
                return inst_len
        return inst_len

    def solvePartOne(self, data):
        return sum([self.checkBarcode(barcode) for barcode in data])

    def solvePartTwo(self, data):
        return self.checkBarcode([x for line in data for x in line])
