from data_analyzer import DataAnalyzer
from data_extractor import DataExtractor


class Calculator:
    def __init__(self, extractor_cls=DataExtractor, analyzer_cls=DataAnalyzer):
        self.extractor_cls = extractor_cls
        self.analyzer_cls = analyzer_cls

    def calculate(self, file_path, max_row, min_row, to_return):
        extractor = self.extractor_cls(file_path)
        rows = extractor.file_read()
        analyzer = self.analyzer_cls(rows)
        return analyzer.analyze(max_row, min_row, to_return)
