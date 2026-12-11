class DataAnalyzer:
    def __init__(self, rows):
        self.rows = rows

    def analyze(self, max_row, min_row, to_return):
        give = ""
        min_val = float("inf")
        for row in self.rows:
            if len(row) > 1 and (row[0].replace(".", "")).isdigit():
                subtrahend = float(row[max_row].replace("*", ""))
                minuend = float(row[min_row].replace("*", ""))
                difference = abs(subtrahend - minuend)
                if min_val > difference:
                    min_val = difference
                    give = row[to_return].replace(".", "")
        return give
