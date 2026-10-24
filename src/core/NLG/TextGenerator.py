from ..Yaml.YamlReader import Responses
import random

class TextGenerator:
    def __init__(self, responses: Responses):
        self.responses = responses

    def generate_text(self, response_intent: str, variables: dict):
        response_ = self.responses.get_response(response_intent)
        if not response_:
            return None

        possibilities = []
        for response in response_.responses:
            valid = True
            for key in variables.keys():
                if key not in response:
                    valid = False
                    break

            if valid:
                possibilities.append(response)

        if not possibilities:
            return None

        placeholder_response = random.choice(possibilities)
        response = placeholder_response.format(**variables)

        return response
        