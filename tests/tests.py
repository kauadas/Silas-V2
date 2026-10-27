from pathlib import Path
from sys import path
path.append(str(Path(__file__).parent.parent))

from src.core.Yaml import Configs, Intents
from src.core.PreProcessor import PreProcessor
from src.core.Vocab import Vocab

from src.core.NLU.IntentDetector.IntentGRU import IntentGRU
from src.core.NLU.IntentDetector.Trainer import Trainer
from src.core.NLU.IntentDetector.IntentIdentifier import IntentIdentifier
from src.core.NLU.EntityExtractor.EntityIdentifier import EntityIdentifier
from src.core.NLU.NaturalUnderstanding import NaturalUnderstanding

from src.core.TextGenerator import TextGenerator

from src.core.FunctionCalling import FunctionCalling

from src.core.Context import Context

from src.core.DialogueManager import DialogueManager

from src.core.Types import Message


def yaml():
    model = Configs("Configs.yml")

    print(model.general_configs)
    print(model.intents)
    print(model.entities)
    print(model.responses)

def preprocessor():
    preprocessor = PreProcessor("pt_core_news_sm")
    processed = preprocessor.process("Oi, tudo bem?")

    print(processed.lemmas)

def vocab():
    intents = Configs("Configs.yml").intents
    if not intents:
        return None
    
    preprocessor = PreProcessor("pt_core_news_sm")
    vocab = Vocab(intents, preprocessor)
    preprocessor.vocab = vocab

    print(vocab.words)
    print(vocab.intents_name)

    print(vocab.get_index("oi"))
    print(preprocessor.process("Olá boa noita").ids)

def trainIntent():
    model_path = "intents.yml"
    model = Intents(model_path)
    preprocessor = PreProcessor("pt_core_news_sm")
    vocab = Vocab(model, preprocessor)
    preprocessor.vocab = vocab

    intent_detector = IntentGRU(len(vocab.words), 41, 64, len(vocab.intents_name))

    trainer = Trainer(model, preprocessor, vocab, intent_detector)
    trainer.train(int(input("Epochs: ")))

    trainer.save("intents.pt")

    print(trainer.accuracy())

def intentIdentifier():
    model_path = "intents.yml"
    model = Intents(model_path)
    preprocessor = PreProcessor("pt_core_news_sm")
    vocab = Vocab(model, preprocessor)
    preprocessor.vocab = vocab

    intent_detector = IntentGRU(len(vocab.words), 41, 64, len(vocab.intents_name))
    intent_detector.load("intents.pt")

    identifier = IntentIdentifier(model, vocab, intent_detector)
    input_ = preprocessor.process("qual o clima para hoje?")
    print(identifier.identify_intent(input_))


def NLU():
    model = Configs("Configs.yml")
    intents = model.intents
    entities = model.entities
    if not intents or not entities:
        return

    preprocessor = PreProcessor("pt_core_news_sm")
    vocab = Vocab(intents, preprocessor)
    preprocessor.vocab = vocab

    intent_detector = IntentGRU(len(vocab.words), 41, 64, len(vocab.intents_name))
    intent_detector.load("intents.pt")

    intent_identifier = IntentIdentifier(intents, vocab, intent_detector)

    entity_identifier = EntityIdentifier(entities)

    
    naturalUnderstanding = NaturalUnderstanding(intents, entity_identifier, intent_identifier)

    input_ = preprocessor.process("como está o clima em ?")
    print(naturalUnderstanding.understand(input_))


def NLG():
    model = Configs("Configs.yml")
    responses = model.responses
    if not responses:
        return

    textGenerator = TextGenerator(responses)

    print(textGenerator.generate_text("meet", {"name": "Kua"}))

def FC():
    functionCalling = FunctionCalling()
    Ctx = Context()
    Ctx.last_entities = {"a": 1, "b": 2}
    print(functionCalling.call("add", Ctx))


def DM():
    cfg = Configs("Configs.yml")
    intents = cfg.intents
    entities = cfg.entities

    preprocessor = PreProcessor("pt_core_news_sm")
    vocab = Vocab(intents, preprocessor)
    preprocessor.vocab = vocab

    intent_detector = IntentGRU(len(vocab.words), 41, 64, len(vocab.intents_name))
    intent_detector.load("intents.pt")

    entity_identifier = EntityIdentifier(entities)
    intent_identifier = IntentIdentifier(intents, vocab, intent_detector)

    naturalUnderstanding = NaturalUnderstanding(intents, entity_identifier, intent_identifier)

    textGenerator = TextGenerator(cfg.responses)

    functionCalling = FunctionCalling()

    DM = DialogueManager(Context(), preprocessor, naturalUnderstanding, functionCalling, textGenerator)

    while True:
        message = Message("user", input("User: "))
        response = DM.process(message)

        print(response)

if __name__ == "__main__":
    tests = {
        "yaml": yaml,
        "preprocessor": preprocessor,
        "train_intent": trainIntent,
        "vocab": vocab,
        "intents": intentIdentifier,
        "NLU": NLU,
        "NLG": NLG,
        "FC": FC,
        "DM": DM
    }

    test_ = input("Test: ")
    if test_ in tests:
        tests[test_]()
        exit()

    for test in tests:
        print(f"{test}:")
        tests[test]()