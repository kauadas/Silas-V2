from dataclasses import dataclass

@dataclass
class Message:
    role: str
    content: str

    def __str__(self):
        return f"{self.role}: {self.content}"

@dataclass
class Intent:
    name: str
    score: float