from src.core.NLU.IntentDetector.Trainer import Trainer

from src.core.Yaml import Configs
from src.core.PreProcessor import PreProcessor
from src.core.Vocab import Vocab

from src.core.NLU.IntentDetector.IntentGRU import IntentGRU

class VersionControl:
    def __init__(self, model_cfg: Configs):
        self.cfg = model_cfg
        if not self.cfg:
            return ValueError("Configs not found")
        
        self.intents = self.cfg.intents
        self.preprocessor = PreProcessor("pt_core_news_sm")
        self.vocab = Vocab(self.intents, self.preprocessor)
        self.preprocessor.vocab = self.vocab

    def validate(self):
        model_params = self.cfg.general_configs.get("model_params", {})
        vocab_size = model_params.get("vocab_size", 0)
        num_intents = model_params.get("num_intents", 0)

        if vocab_size != len(self.vocab.words) or num_intents != len(self.vocab.intents_name):
            print("Model incompatible with actual structure retraining...")
            return self.trainIntent()

        else:
            intent_detector = IntentGRU(len(self.vocab.words), len(self.vocab.intents_name))
            intent_detector.load(self.cfg.general_configs["model_intents"])
            return intent_detector

    def trainIntent(self):
        intent_detector = IntentGRU(len(self.vocab.words), len(self.vocab.intents_name))

        trainer = Trainer(self.intents, self.preprocessor, self.vocab, intent_detector)
        trainer.train(500)

        trainer.save(self.cfg.general_configs["model_intents"])

        print(trainer.accuracy())

        self.cfg.general_configs['model_params'] = {
            "vocab_size": len(self.vocab.words),
            "num_intents": len(self.vocab.intents_name)
        }

        self.cfg.save(self.cfg.path)

        return intent_detector