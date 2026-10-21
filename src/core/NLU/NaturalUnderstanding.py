from .EntityExtractor.EntityIdentifier import EntityIdentifier
from .IntentDetector.IntentIdentifier import IntentIdentifier
from .IntentDetector.IntentGRU import IntentGRU
from ..Vocabulary.Vocab import Vocab
from ..Types import ProcessedText, NLUOutput
from ..Yaml.YamlReader import Intents

class NaturalUnderstanding:
    def __init__(self, intents: Intents, entities, vocab: Vocab, intent_detector: IntentGRU):
        self.entities = entities
        self.vocab = vocab
        self.intents = intents
        self.intent_detector = intent_detector
        self.entity_identifier = EntityIdentifier(entities)
        self.intent_identifier = IntentIdentifier(intents, vocab, intent_detector)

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
                pass

        

    