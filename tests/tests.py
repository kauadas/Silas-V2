from pathlib import Path
from sys import path
path.append(str(Path(__file__).parent.parent))

from src.core.Yaml.YamlReader import Configs, Intents
from src.core.PP.PreProcessor import PreProcessor
from src.core.Vocabulary.Vocab import Vocab

from src.core.NLU.IntentDetector.IntentGRU import IntentGRU
from src.core.NLU.IntentDetector.Trainer import Trainer
from src.core.NLU.IntentDetector.IntentIdentifier import IntentIdentifier
from src.core.NLU.EntityExtractor.EntityIdentifier import EntityIdentifier
from src.core.NLU.NaturalUnderstanding import NaturalUnderstanding

from src.core.NLG.TextGenerator import TextGenerator

from src.core.FC.FunctionCalling import FunctionCalling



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
    trainer.train(100)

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

    input_ = preprocessor.process("como está o clima em Pelotas?")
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
    print(functionCalling.call("add", 1, 2))

if __name__ == "__main__":
    tests = {
        "yaml": yaml,
        "preprocessor": preprocessor,
        "train_intent": trainIntent,
        "vocab": vocab,
        "intents": intentIdentifier,
        "NLU": NLU,
        "NLG": NLG,
        "FC": FC
    }

    test_ = input("Test: ")
    if test_ in tests:
        tests[test_]()
        exit()

    for test in tests:
        print(f"{test}:")
        tests[test]()