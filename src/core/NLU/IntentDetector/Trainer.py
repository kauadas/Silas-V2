from pathlib import Path
from sys import path
path.append(str(Path(__file__).parent.parent))

from ...Yaml import Intents
from ...PreProcessor import PreProcessor
from ...Vocab import Vocab
from .IntentGRU import IntentGRU, list_to_tensor

import torch
import random

class Trainer:
    def __init__(self, intents: Intents, preprocessor: PreProcessor, vocab: Vocab, intent_detector: IntentGRU):
        self.intents = intents.intents
        self.preprocessor = preprocessor
        self.vocab = vocab
        self.intent_detector = intent_detector

        if not self.preprocessor.vocab:
            self.preprocessor.vocab = self.vocab

    def gen_samples(self):
        samples = []
        for intent in self.intents:
            for phrase in intent.phrases:
                samples.append((self.preprocessor.process(phrase), intent.name))
        return samples

    def train(self, number_of_epochs):
        samples = self.gen_samples()
        
        for epoch in range(number_of_epochs):
            random.shuffle(samples)
            for sample in samples:
                x = sample[0].ids
                
                x = list_to_tensor(x)
                
                y = self.vocab.get_intent_index(sample[1])
                y = list_to_tensor(y)
                loss = self.intent_detector.train_step(x, y)

            if epoch % 10 == 0:
                print(f"Epoch {epoch} {epoch / number_of_epochs * 100}%: {loss}", end="\r", flush=True)

    def accuracy(self):
        samples = self.gen_samples()
        correct = 0
        total = 0
        for sample in samples:
            x = sample[0].ids
            x = torch.tensor([x], dtype=torch.long)
            y = self.vocab.get_intent_index(sample[1])
            y = torch.tensor([y], dtype=torch.long)
            y_pred = self.intent_detector.forward(x)
            y_pred = torch.argmax(y_pred, dim=1)
            if y_pred == y:
                correct += 1
            total += 1
        return correct / total

    def save(self, model_path: str):
        torch.save(self.intent_detector.state_dict(), model_path)
