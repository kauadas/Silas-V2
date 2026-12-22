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
    phrases: list[str]
    entities_: list[dict] | None = None
    functions: list[str] | None = None
    responses: str | None = None

    def __str__(self):
        return self.name

    def __repr__(self):
        return self.name
    
@dataclass
class Entity:
    """Representa uma entidade na saida do Entity Recognition."""
    name: str
    methods: list

@dataclass
class Response:
    """Representa uma lista de respostas."""
    name: str
    responses: list[str]

@dataclass
class NLUOutput:
    intents: list[tuple[Intent, float]]
    entities: dict
    missing_entities: dict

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
