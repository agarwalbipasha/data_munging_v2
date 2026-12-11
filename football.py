from calculator import Calculator


class Football(Calculator):
    file_path = "data/football.dat"
    max_row = -4
    min_row = -2
    to_return = 1

    def min_goal_difference(self):
        return self.calculate(
            self.file_path, self.max_row, self.min_row, self.to_return
        )


football = Football()
print(football.min_goal_difference())
