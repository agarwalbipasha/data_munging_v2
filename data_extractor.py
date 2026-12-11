class DataExtractor:
    def __init__(self, file_path):
        self.file_path = file_path

    def file_read(self):
        with open(self.file_path, mode="r", encoding="utf-8") as file:
            for line in file:
                yield line.split()
