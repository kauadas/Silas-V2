import spacy
from ..Types import ProcessedText

class PreProcessor:
    """Pré-processador de texto.
    model_name: Nome do modelo do spacy,
    vocab: Vocabulário,
    retorna um dicionário com as informações processadas.
    """
    def __init__(self, model_name, vocab=None):
        self.nlp = spacy.load(model_name)
        self.vocab = vocab

    def process(self, text):
        doc = self.nlp(text)

        ids = []
        if self.vocab:
            for token in doc:
                ids.append(self.vocab.get_index(token.text))

        pt = ProcessedText(
            original=text,
            normalized=text.lower().strip(),
            tokens=[token.text for token in doc],
            lemmas=[token.lemma_ for token in doc],
            ids=ids
        )

        return pt

    def get_lemmas(self, text):
        doc = self.nlp(text.lower().strip())
        return [token.lemma_ for token in doc]