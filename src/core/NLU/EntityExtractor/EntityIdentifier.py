import re
from ...levenshtein import similarity
from ...Types import ProcessedText
from ...Yaml.YamlReader import Entities


class EntityIdentifier:
    def __init__(self, entities: Entities):
        self.entities = entities

    def identify_regex(self, entity_name, text, patterns):
        entities = []
        for pattern in patterns:
            for match in re.finditer(pattern, text):
                entities.append(match.group())

        return entities

    def identify_list_value(self, entity_name, text: ProcessedText, values):
        entities = []
        candidates = []
        for value in values:
            value_size = len(value.split(" "))
            for i in range(len(text.tokens) - value_size + 1):
                text_value = " ".join(text.tokens[i:i + value_size])
                similarity_value = similarity(text_value, value)
                if similarity_value > 0.8:
                    candidates.append((value,text_value, similarity_value))

        candidates = sorted(candidates, key=lambda x: x[2], reverse=True)
        for candidate in candidates:
            entities.append((candidate[0], candidate[1]))
                

        return entities

    def identify(self, entity_name, text: ProcessedText):
        entities = []
        entitie = self.entities.get_entity(entity_name)
        if entitie is None:
            return entities
        
        methods = entitie.methods
        
        for method in methods:
            method_type = method["type"]
            if method_type == "regex":
                entities_ = self.identify_regex(entitie.name, text.normalized, method["patterns"])
                entities.extend(entities_)

            elif method_type == "list":
                entities_ = self.identify_list_value(entitie.name, text, method["values"])
                entities.extend(entities_)


        return entities

