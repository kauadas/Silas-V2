from .core.Yaml import Configs
from .core.PreProcessor import PreProcessor
from .core.Vocab import Vocab

from .core.NLU.IntentDetector.IntentGRU import IntentGRU

from .core.VersionControl import VersionControl

from .core.NLU.IntentDetector.IntentIdentifier import IntentIdentifier
from .core.NLU.EntityExtractor.EntityIdentifier import EntityIdentifier
from .core.NLU.NaturalUnderstanding import NaturalUnderstanding

from .core.TextGenerator import TextGenerator

from .core.FunctionCalling import FunctionCalling

from .core.Session import Session

from .core.DialogueManager import DialogueManager

from .core.Types import Message

class Agent:
    def __init__(self, model_path: str):
        cfg = Configs(model_path)
        configs = cfg.general_configs
        intents = cfg.intents
        entities = cfg.entities
        responses = cfg.responses

        if not intents or not entities:
            return "Intents or entities not found"

        preprocessor = PreProcessor(configs["model_spacy"])
        vocab = Vocab(intents, preprocessor)
        preprocessor.vocab = vocab

        versioncontrol = VersionControl(cfg)
        intent_detector = versioncontrol.validate()

        entity_identifier = EntityIdentifier(entities)
        intent_identifier = IntentIdentifier(intents, vocab, intent_detector)

        naturalUnderstanding = NaturalUnderstanding(intents, entity_identifier, intent_identifier)

        if not responses:
            return "Responses not found"
        
        textGenerator = TextGenerator(responses)

        functionCalling = FunctionCalling()

        self.DM = DialogueManager(preprocessor, naturalUnderstanding, functionCalling, textGenerator)

    def process(self,session_id, role_name: str, text: str):
        message = Message(role_name, text)
        return self.DM.process(session_id, message)