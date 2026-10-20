from dataclasses import dataclass

@dataclass
class Message:
    """Representa uma mensagem na conversa."""
    role: str
    content: str

    def __str__(self):
        return f"{self.role}: {self.content}"

@dataclass
class Intent:
    """Representa uma intenção na saida do Intent Recognition."""
    name: str
    score: float

    def __str__(self):
        return f"{self.name}: {self.score}"

@dataclass
class ProcessedText:
    """Armazena as informações processadas do texto."""
    original: str
    normalized: str
    tokens: list[str]
    lemmas: list[str]
    ids: list[int]

    def __str__(self):
        return self.normalized