from pathlib import Path
from sys import path
path.append(str(Path(__file__).parent.parent))

from ...Yaml.YamlReader import ModelData
from ...PP.PreProcessor import PreProcessor
from ...Vocabulary.Vocab import Vocab
from .IntentGRU import IntentGRU

import torch
import random

class Trainer:
    def __init__(self, model_path: str, preprocessor: PreProcessor, vocab: Vocab, intent_detector: IntentGRU):
        self.model = ModelData(model_path)
        self.preprocessor = preprocessor
        self.vocab = vocab
        self.intent_detector = intent_detector

        if not self.preprocessor.vocab:
            self.preprocessor.vocab = self.vocab

    def gen_samples(self):
        samples = []
        for intent in self.model.intents:
            for phrase in intent["phrases"]:
                samples.append((self.preprocessor.process(phrase), intent["name"]))
        return samples

    def train(self, number_of_epochs):
        samples = self.gen_samples()
        
        for epoch in range(number_of_epochs):
            random.shuffle(samples)
            for sample in samples:
                x = sample[0].ids
                
                x = torch.tensor([x], dtype=torch.long)
                
                y = self.vocab.get_intent_index(sample[1])
                y = torch.tensor([y], dtype=torch.long)
                loss = self.intent_detector.train_step(x, y)

            if epoch % 10 == 0:
                print(f"Epoch {epoch}: {loss}")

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
