import yaml
from .Types import Intent, Entity, Response


def dump_yaml(data, path: str):
    with open(path, "w", encoding="utf-8") as f:
        yaml.safe_dump(data, f, indent=4, allow_unicode=True, sort_keys=False, line_break="\n\n")

class Configs:
    def __init__(self, path: str):
        self.path = path
        with open(path, "r", encoding="utf-8") as f:
            self.data = yaml.safe_load(f) or {}

        if not isinstance(self.data, dict):
            raise ValueError("A raiz do YAML deve ser um dicionário.")

        self.general_configs = self.data.get("Configs", {})
        self.intents_path = self.data.get("IntentsPath")
        self.entities_path = self.data.get("EntitiesPath")
        self.responses_path = self.data.get("ResponsesPath")

        if self.intents_path:
            self.intents = Intents(self.intents_path)
        else:
            raise AttributeError("IntentsPath not found")

        if self.entities_path:
            self.entities = Entities(self.entities_path)
        else:
            self.entities = None

        if self.responses_path:
            self.responses = Responses(self.responses_path)
            
        else:
            raise AttributeError("ResponsesPath not found")

    def save(self, path: str):
        if self.intents and self.intents_path:
            self.intents.save(self.intents_path)

        if self.entities and self.entities_path:
            self.entities.save(self.entities_path)

        if self.responses and self.responses_path:
            self.responses.save(self.responses_path)

        dump_yaml(self.data, path)



class Intents:
    def __init__(self, path):
        with open(path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)

        if not isinstance(data, list):
            raise ValueError("A raiz do YAML deve ser uma lista.")

        self.intents = [Intent(intent["name"], phrases=intent["phrases"],entities_=intent.get("entities", []),
                                functions=intent.get("functions", []), responses=intent.get("response", None)) for intent in data]
        

    def get_intent(self, name) -> Intent | None:
        for intent in self.intents:
            if intent.name == name:
                return intent

    def save(self, path: str):
        data = []
        
        for intent in self.intents:
            intent_data = {
                "name": intent.name,
                "phrases": intent.phrases,
            }

            if intent.entities_:
                intent_data["entities"] = intent.entities_

            if intent.functions:
                intent_data["functions"] = intent.functions

            if intent.responses:
                intent_data["response"] = intent.responses

            data.append(intent_data)
        

        dump_yaml(data, path)

    def __repr__(self) -> str:
        return f"Intents({len(self.intents)} intents)"


class Entities:
    def __init__(self, path):
        with open(path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)

        if not isinstance(data, list):
            raise ValueError("A raiz do YAML deve ser uma lista.")

        self.entities = [Entity(entity["name"], methods=entity["methods"]) for entity in data]

    def get_entity(self, name) -> Entity | None:
        for entity in self.entities:
            if entity.name == name:
                return entity

    def save(self, path: str):
        data = []
        for entity in self.entities:
            entity_data = {
                "name": entity.name,
                "methods": entity.methods
            }
            data.append(entity_data)

        dump_yaml(data, path)

    def __repr__(self) -> str:
        return f"Entities({len(self.entities)} entities)"


class Responses:
    def __init__(self, path):
        with open(path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)

        if not isinstance(data, list):
            raise ValueError("A raiz do YAML deve ser uma lista.")
        

        self.responses = [Response(response["name"], responses=response["responses"]) for response in data]

    def get_response(self, name) -> Response | None:
        for response in self.responses:
            if response.name == name:
                return response

    def save(self, path: str):
        data = [response.__dict__ for response in self.responses]
        
        dump_yaml(data, path)

    def __repr__(self) -> str:
        return f"Responses({len(self.responses)} responses)"


