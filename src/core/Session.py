from .Types import Message, Intent
class Session:
    def __init__(self):
        self.last_intent = None
        self.gen_intent = ""
        self.last_entities = {}
        self.last_message = None
        self.state = ""
        self.variables = {}

        self.history = []

    def update(self, last_intent: Intent, last_entities: dict, last_message: Message, state: str):
        self.history.append((self.last_intent, self.last_entities, self.last_message, self.state, self.variables))
        self.last_intent = last_intent
        self.last_entities = last_entities
        self.last_message = last_message
        self.state = state
        self.variables = {}
        self.gen_intent = ""
