from src.PythonFramework.Day import Day


class Solver(Day):
    answers = [4372, 4]
    test_answers = [4, 3]

    def parse(self, data):
        containers = list(sorted([int(line) for line in data]))
        return containers

    def fillContainers(self, find_small=False):
        options = 0

        queue = [[i] for i in self.container_indices]
        while len(queue) > 0:
            array = queue.pop(0)

            total = sum([self.containers[i] for i in array])
            if total > self.goal:
                # Overshot the goal, prune
                continue

            elif total == self.goal:
                # Hit the target!
                if len(array) < self.smallest:
                    self.smallest = len(array)
                options += 1
                continue

            if find_small and len(array) == self.smallest:
                # Prune any branch that would get too large (part 2)
                continue

            # Take only from after the last element to preserve ordering
            containers_left = self.container_indices[array[-1]+1:]
            if sum([self.containers[i] for i in containers_left]) + total < self.goal:
                # Can't ever reach the goal, prune
                continue

            for new_container in containers_left:
                queue.append(array+[new_container])

        return options

    def solvePartOne(self, data):
        self.goal = 150
        # Start with large containers first
        self.containers = list(sorted(data, reverse=True))
        self.container_indices = [i for i in range(len(self.containers))]
        self.smallest = self.goal
        return self.fillContainers()

    def solvePartTwo(self, data):
        return self.fillContainers(find_small=True)
