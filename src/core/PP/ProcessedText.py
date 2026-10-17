
class ProcessedText:
    def __init__(self, original):
        self.original = original
        self.normalized = None
        self.tokens = []
        self.lemmas = []
        self.ids = []