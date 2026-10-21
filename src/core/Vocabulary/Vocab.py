from ..levenshtein import similarity
from ..PP.PreProcessor import PreProcessor
from ..Yaml.YamlReader import Intents
class Vocab:
    def __init__(self, intents: Intents, PP: PreProcessor):
        self.intents_name = [str(intent) for intent in intents.intents]
        self.PP = PP

        self.words = []
        for intent in intents.intents:
            for phrase in intent.phrases:
                for word in self.PP.get_lemmas(phrase):
                    if word not in self.words:
                        self.words.append(word)

    def get_index(self, word):
        word = self.PP.get_lemmas(word)[0]
        if word not in self.words:
            candidates = [(w, similarity(word, w)) for w in self.words]
            candidate = max(candidates, key=lambda x: x[1])
            if candidate[1] > 0.6:
                return self.words.index(candidate[0])
            
            return -1
        
        return self.words.index(word)

    def get_intent_index(self, intent):
        return self.intents_name.index(intent)