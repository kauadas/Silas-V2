from .PreProcessor import PreProcessor
from .NLU.NaturalUnderstanding import NaturalUnderstanding
from .Context import Context
from .FunctionCalling import FunctionCalling
from .TextGenerator import TextGenerator
from .Types import Message, Intent

class DialogueManager:
    def __init__(self, context: Context, preprocessor: PreProcessor, naturalUnderstanding: NaturalUnderstanding, functionCalling: FunctionCalling, textGenerator: TextGenerator):
        self.context = context
        self.preprocessor = preprocessor
        self.naturalUnderstanding = naturalUnderstanding
        self.functionCalling = functionCalling
        self.textGenerator = textGenerator

    def call_functions(self, intent: Intent):
        if intent.functions:
            for function in intent.functions:
                self.functionCalling.call(function, self.context)


    def gen_response(self, intent: Intent):
        if intent.responses:
            self.context.gen_intent = intent.responses
            
        elif not self.context.gen_intent:
            self.context.gen_intent = intent.name

        response = self.textGenerator.generate_text(self.context.gen_intent, self.context.variables)
        if response:
            return Message("bot", response)

    def process(self, message: Message):
        Processed = self.preprocessor.process(message.content)
        Understood = self.naturalUnderstanding.understand(Processed)
        intents = Understood.intents
        intent = None
            
        if intents[0][1] > 0.6:
            intent = intents[0][0]

        if isinstance(intent, Intent):
            self.context.update(intent, Understood.entities, message, "")

            self.call_functions(intent)
            return self.gen_response(intent)
            

        

        
        