from .PreProcessor import PreProcessor
from .NLU.NaturalUnderstanding import NaturalUnderstanding
from .Session import Session
from .FunctionCalling import FunctionCalling
from .TextGenerator import TextGenerator
from .Types import Message, Intent

class DialogueManager:
    def __init__(self, preprocessor: PreProcessor, naturalUnderstanding: NaturalUnderstanding, functionCalling: FunctionCalling, textGenerator: TextGenerator):
        self.sessions = {}
        self.preprocessor = preprocessor
        self.naturalUnderstanding = naturalUnderstanding
        self.functionCalling = functionCalling
        self.textGenerator = textGenerator

    def call_functions(self, session: Session, intent: Intent):
        if intent.functions:
            for function in intent.functions:
                self.functionCalling.call(function, session)


    def gen_response(self, session: Session, intent: Intent):
        if intent.responses:
            session.gen_intent = intent.responses
            
        elif not session.gen_intent:
            session.gen_intent = intent.name

        response = self.textGenerator.generate_text(session.gen_intent, session.variables)
        if response:
            return Message("bot", response)

    def session(self, id):
        id = str(id)
        if id not in self.sessions:
            self.sessions[id] = Session()
        
        return self.sessions[id]

        


    def process(self, session_id: str, message: Message):
        Processed = self.preprocessor.process(message.content)
        Understood = self.naturalUnderstanding.understand(Processed)
        intents = Understood.intents
        intent = None

        session = self.session(session_id)
            
        if intents and intents[0][1] > 0.6:
            intent = intents[0][0]

        if isinstance(intent, Intent):
            session.update(intent, Understood.entities, message, "")

            self.call_functions(session, intent)
            return self.gen_response(session, intent)
            

        

        
        