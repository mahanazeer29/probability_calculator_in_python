import copy
import random


class Hat:
    def __init__(self, **kwargs):
        self.contents = []
        for color, count in kwargs.items():
            self.contents.extend([color] * count)

    def draw(self, num_balls):
        # If asking for more balls than are present, return (and remove) all of them.
        if num_balls >= len(self.contents):
            drawn = self.contents
            self.contents = []
            return drawn

        drawn = random.sample(self.contents, num_balls)
        for ball in drawn:
            self.contents.remove(ball)
        return drawn


def experiment(hat, expected_balls, num_balls_drawn, num_experiments):
    success_count = 0

    for _ in range(num_experiments):
        hat_copy = copy.deepcopy(hat)
        drawn_balls = hat_copy.draw(num_balls_drawn)

        # Count how many of each color were drawn
        drawn_counts = {}
        for ball in drawn_balls:
            drawn_counts[ball] = drawn_counts.get(ball, 0) + 1

        # Check whether the draw satisfies the expected_balls requirement
        # (at least the specified count for every required color)
        success = True
        for color, needed_count in expected_balls.items():
            if drawn_counts.get(color, 0) < needed_count:
                success = False
                break

        if success:
            success_count += 1

    return success_count / num_experiments
