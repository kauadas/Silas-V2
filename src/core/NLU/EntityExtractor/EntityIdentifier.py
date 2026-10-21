import re
from ...levenshtein import similarity
from ...Types import Entity, ProcessedText


class EntityIdentifier:
    def __init__(self, entities: dict):
        self.entities = entities

    def identify_regex(self, entity, text, patterns):
        entities = []
        for pattern in patterns:
            for match in re.finditer(pattern, text):
                entities.append(Entity(name=entity, value=match.group(0)))
        return entities

    def identify_list_value(self, entity, text: ProcessedText, values):
        entities = []
        candidates = []
        for value in values:
            value_size = len(value.split(" "))
            for i in range(len(text.tokens) - value_size + 1):
                text_value = " ".join(text.tokens[i:i + value_size])
                similarity_value = similarity(text_value, value)
                if similarity_value > 0.8:
                    candidates.append((value, text_value, similarity_value))

        candidates = sorted(candidates, key=lambda x: x[2], reverse=True)
        for candidate in candidates:
            entities.append(Entity(name=entity, value=[candidate[0], candidate[1], candidate[2]]))
                

        return entities

    def identify(self, entitie, text: ProcessedText):
        entities = []
        methods = self.entities[entitie]["methods"]
        for method in methods:
            method_type = method["type"]
            if method_type == "regex":
                entities = self.identify_regex(entitie, text.normalized, method["patterns"])

            elif method_type == "list":
                entities = self.identify_list_value(entitie, text, method["values"])

        return entities

