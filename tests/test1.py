from pathlib import Path
from sys import path
path.append(str(Path(__file__).parent.parent))

from src.core.Yaml.YamlReader import ModelData
from src.core.PP.PreProcessor import PreProcessor
from src.core.Vocabulary.Vocab import Vocab
from src.core.NLU.IntentDetector.IntentGRU import IntentGRU
from src.core.NLU.IntentDetector.Trainer import Trainer



def yaml():
    model = ModelData("intents.yml")

    print(model.configs)
    print(model.intents)
    print(model.entities)
    print(model.responses)

def preprocessor():
    preprocessor = PreProcessor("pt_core_news_sm")
    processed = preprocessor.process("Oi, tudo bem?")

    print(processed.lemmas)

def vocab():
    model = ModelData("intents.yml")
    preprocessor = PreProcessor("pt_core_news_sm")
    vocab = Vocab(model.intents, preprocessor)
    preprocessor.vocab = vocab

    print(vocab.words)
    print(vocab.intents_name)

    print(vocab.get_index("oi"))
    print(preprocessor.process("Olá boa noita").ids)

def train():
    model_path = "intents.yml"
    model = ModelData(model_path)
    preprocessor = PreProcessor("pt_core_news_sm")
    vocab = Vocab(model.intents, preprocessor)
    preprocessor.vocab = vocab

    intent_detector = IntentGRU(len(vocab.words), 41, 64, len(vocab.intents))

    trainer = Trainer(model_path, preprocessor, vocab, intent_detector)
    trainer.train(10)

    print(trainer.accuracy())



if __name__ == "__main__":
    tests = {
        "yaml": yaml,
        "preprocessor": preprocessor,
        "train": train,
        "vocab": vocab
    }

    test_ = input("Test: ")
    if test_ in tests:
        tests[test_]()
        exit()

    for test in tests:
        print(f"{test}:")
        tests[test]()