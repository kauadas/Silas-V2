from .Yaml import Responses
import random
import re

pattern = r"\{(.+?)\}"

class TextGenerator:
    def __init__(self, responses: Responses):
        self.responses = responses

    def generate_text(self, response_intent: str, variables: dict):
        response_ = self.responses.get_response(response_intent)
        if not response_:
            return None

        possibilities = []
        for response in response_.responses:
            keys = re.findall(pattern, response)
            valid = True
            for key in keys:
                if key not in variables:
                    valid = False
                    break

            if valid:
                possibilities.append(response)
                
        placeholder_response = random.choice(possibilities)
        response = placeholder_response.format(**variables)

        return response
        