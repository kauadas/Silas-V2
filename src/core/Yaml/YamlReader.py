import yaml


class ModelData:
    def __init__(self, path):
        with open(path, "r", encoding="utf-8") as f:
            self.data = yaml.safe_load(f) or {}

        if not isinstance(self.data, dict):
            raise ValueError("A raiz do YAML deve ser um dicionário.")

        self.configs = self.data.get("configs", {})
        self.intents = self.data.get("intents", [])
        self.entities = self.data.get("entities", [])
        self.responses = self.data.get("responses", [])