from .EntityExtractor.EntityIdentifier import EntityIdentifier
from .IntentDetector.IntentIdentifier import IntentIdentifier
from ..Types import ProcessedText, NLUOutput
from ..Yaml import Intents

class NaturalUnderstanding:
    def __init__(self, intents: Intents, entity_identifier: EntityIdentifier, intent_identifier: IntentIdentifier):

        self.intents = intents

        self.entity_identifier = entity_identifier
        self.intent_identifier = intent_identifier

    def extract_entities(self, entity, text: ProcessedText):
        return self.entity_identifier.identify(entity, text)

    def identify_intent(self, text: ProcessedText):
        return self.intent_identifier.identify_intent(text)

    def calc_update_probs_with_entity(self, intent, entities):
        intent = self.intents.get_intent(intent.name)
        if intent is None:
            return 0
        
        points = 0
        ents = intent.entities_ or []
        if not ents:
            return 0

        max_ = len(ents)
        for entity in ents:
            if entity["name"] in entities and len(entities[entity["name"]]) > 0:
                points += 1

        return points / max_


    def understand(self, text: ProcessedText):
        intents = self.identify_intent(text)
        new_probs = []

        entities_dict = {}
        missing_entities = {}
        for intent, prob in intents:
            intent = self.intents.get_intent(intent.name)
            if intent is None:
                continue

            entities = intent.entities_ or []
            
            for entity in entities:
                entities_dict[entity["name"]] = self.extract_entities(entity["type"], text)

                if (not entity["opcional"]) and len(entities_dict[entity["name"]]) == 0:
                    missing_entities[entity["name"]] = entity["type"]

            prob = (prob + self.calc_update_probs_with_entity(intent, entities_dict)) if prob > 0 else 0

            new_probs.append((intent, prob))

        new_probs = sorted(new_probs, key=lambda x: x[1], reverse=True)
        return NLUOutput(new_probs, entities_dict, missing_entities)

        

    