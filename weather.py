from calculator import Calculator


class Weather(Calculator):
    file_path = "data/weather.dat"
    max_row = 1
    min_row = 2
    to_return = 0

    def min_temp_spread(self):
        return self.calculate(
            self.file_path, self.max_row, self.min_row, self.to_return
        )


weather = Weather()
print(weather.min_temp_spread())
