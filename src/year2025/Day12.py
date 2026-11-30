from src.PythonFramework.Day import Day
import src.PythonFramework.Algorithms as algs
import numpy as np


def permute(matrix: np.matrix, i: int):
    # 8 possible permutations
    match i:
        case 0:  # Identity
            return matrix
        case 1:  # Rotate 90 degrees
            return np.rot90(matrix)
        case 2:  # Rotate 180 degrees
            return np.rot90(matrix, 2)
        case 3:  # Rotate 270 degrees
            return np.rot90(matrix, 3)
        case 4:  # Horizontal flip
            return np.flip(matrix, 0)
        case 5:  # Vertical flip
            return np.flip(matrix, 1)
        case 6:  # 90 degrees + vertical flip
            return np.flip(np.rot90(matrix), 1)
        case 7:  # 270 degrees + vertical flip
            return np.flip(np.rot90(matrix, 3), 1)


def get_permutations(matrix: np.matrix):
    '''Find all unique permutations for this matrix'''
    results = []
    for i in range(8):
        results.append(permute(matrix, i))
    return np.unique(results, axis=0)


def naive_1(shapes, regions):
    ## Check 1: Can the presents never tile the plane
    options = []
    for region in regions:
        (x,y), counts = region
        size = x*y
        tile_size = sum([shapes[i].size*count for i, count in enumerate(counts)])

        if tile_size <= size:
            options.append(region)

    # print(f"Computed {len(regions)-len(options)} out of {len(regions)} options. ({len(options)} left)")
    regions = options
    return regions


def naive_2(regions):
    ## Check 2: Can the presents always tile the plane
    options = []
    for region in regions:
        (x,y), counts = region
        # Cap x and y to multiples of 3, to naively fit the tiles
        x, y = x - x % 3, y - y % 3
        size = x*y
        tile_size = 9*sum(counts)

        if tile_size > size:
            options.append(region)

    result = len(regions)-len(options)
    # print(f"Computed {result} out of {len(regions)} options. ({len(options)} left)")
    regions = options
    return result, regions


class Solver(Day):
    test_answers = [2, None]
    answers = [510, None]
    test = True
    # testOnly = True


    class Shape():
        mask: np.matrix
        permutations: np.typing.NDArray
        size: int
        def __init__(self, mask: np.matrix):
            self.mask = mask
            self.permutations = get_permutations(mask)
            self.size = sum([np.sum(row) for row in self.mask])


    def parse(self, data: list[str]):
        presents = [np.matrix([[x == '#' for x in line] for line in data[i:i+3]]) for i in range(1, 6*5+1, 5)]
        regions = []
        for line in data[6*5:]:
            dim, am = line.split(': ')
            x, y = dim.split('x')
            amounts = [int(x) for x in am.split()]
            regions.append(((int(x),int(y)), amounts))
        return presents, regions


    def solvePartOne(self, data):
        masks, regions = data
        shapes = [self.Shape(mask) for mask in masks]
        regions = naive_1(shapes, regions)
        result, regions = naive_2(regions)

        return result + len(regions)


    def solvePartTwo(self, data):
        return 'No part 2 solution yet'
