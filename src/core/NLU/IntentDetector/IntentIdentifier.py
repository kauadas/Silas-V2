from .IntentGRU import IntentGRU, list_to_tensor
from ...Vocabulary.Vocab import Vocab
from ...Types import Intent
import torch

class IntentIdentifier:
    def __init__(self, vocab: Vocab, intent_detector: IntentGRU):
        self.vocab = vocab
        self.intent_detector = intent_detector

    def identify_intent(self, text):
        pt = self.vocab.PP.process(text)
        x = pt.ids
        x = [i for i in x if i != -1]
        if len(x) == 0:
            return []
        
        x = list_to_tensor(x)
        y_preds = self.intent_detector.forward(x)

        if torch.max(y_preds) < 0:
            return []
        
        y_preds /= torch.max(y_preds)
        y_preds_sort = torch.argsort(y_preds, dim=1, descending=True)
        result_index = y_preds_sort.tolist()[0][:3]
        intents = [self.vocab.intents[i]["name"] for i in result_index]
        probs = [y_preds.tolist()[0][i] for i in result_index]
        result = [Intent(intent, prob) for intent, prob in zip(intents, probs)]
        return result