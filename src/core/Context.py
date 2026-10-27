
class Context:
    def __init__(self):
        self.last_intent = None
        self.last_entities = {}
        self.last_message = None
        self.state = ""
        self.variables = {}

        self.history = []

    def update(self, last_intent, last_entities, last_message, state, variables):
        self.history.append((self.last_intent, self.last_entities, self.last_message, self.state, self.variables))
        self.last_intent = last_intent
        self.last_entities = last_entities
        self.last_message = last_message
        self.state = state
        self.variables = variables
