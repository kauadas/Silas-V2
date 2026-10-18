from ..levenshtein import similarity
from ..PP.PreProcessor import PreProcessor

class Vocab:
    def __init__(self, intents: list, PP: PreProcessor):
        self.intents = intents
        self.intents_name = [intent["name"] for intent in intents]
        self.PP = PP

        self.words = []
        for intent in intents:
            for phrase in intent["phrases"]:
                for word in phrase.split(" "):
                    if word not in self.words:
                        self.words.append(PP.get_lemmas(word)[0])

    def get_index(self, word):
        word = self.PP.get_lemmas(word)[0]
        if word not in self.words:
            candidates = [(w, similarity(word, w)) for w in self.words]
            candidate = min(candidates, key=lambda x: x[1])
            if candidate[1] > 0.6:
                return self.words.index(candidate[0])
            
            return -1
        
        return self.words.index(word)

    def get_intent_index(self, intent):
        return self.intents_name.index(intent)