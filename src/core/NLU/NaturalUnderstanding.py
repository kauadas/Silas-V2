from .EntityExtractor.EntityIdentifier import EntityIdentifier
from .IntentDetector.IntentIdentifier import IntentIdentifier
from ..Types import ProcessedText, NLUOutput
from ..Yaml.YamlReader import Intents

class NaturalUnderstanding:
    def __init__(self, intents: Intents, entity_identifier: EntityIdentifier, intent_identifier: IntentIdentifier):

        self.intents = intents

        self.entity_identifier = entity_identifier
        self.intent_identifier = intent_identifier

    def extract_entities(self, entity, text: ProcessedText):
        return self.entity_identifier.identify(entity, text)

    def identify_intent(self, text: ProcessedText):
        return self.intent_identifier.identify_intent(text)

    def understand(self, text: ProcessedText):
        intents = self.identify_intent(text)

        entities_dict = {}
        for intent, prob in intents:
            intent = self.intents.get_intent(intent.name)
            if intent is None:
                continue

            entities = intent.entities_ or []
            for entity in entities:
                entities_dict[entity] = self.extract_entities(entity, text)
                

        return NLUOutput(intents, entities_dict)

        

    