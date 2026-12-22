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
        if not session.gen_intent and intent.responses:
            session.gen_intent = intent.responses
            
        elif not session.gen_intent:
            session.gen_intent = intent.name

        print(session.gen_intent)
        response = self.textGenerator.generate_text(session.gen_intent, session.variables)
        if response:
            return Message("bot", response)

    def session(self, id):
        id = str(id)
        if id not in self.sessions:
            self.sessions[id] = Session()
        
        return self.sessions[id]

        
    def handle_entity(self, session: Session, processedText):
        name, type = session.variables["entity"]
        entity = self.naturalUnderstanding.entity_identifier.identify(type, processedText)
        session.last_entities[name] = entity
        session.variables["missing_entities"].pop(name)

        return self.process_intent(session, session.last_entities,
                                    session.variables["missing_entities"], session.last_message,
                                    session.last_intent)


    def await_entity(self,session, missing_entities):
        first = list(missing_entities.keys())[0]
        type_ = missing_entities[first]
        session.gen_intent = f"handle_{type_}"
        session.state = "await_entity"
        session.variables["entity"] = [first, type_]
        session.variables["missing_entities"] = missing_entities


    def process_intent(self, session, entities, missing_entities, message, intent):
        if isinstance(intent, Intent):
            session.update(intent, entities, message, "")

            print(entities, missing_entities)
            if len(missing_entities):
                self.await_entity(session, missing_entities)
            else:
                self.call_functions(session, intent)

            return self.gen_response(session, intent)

    def process(self, session_id: str, message: Message):
        session = self.session(session_id)
        Processed = self.preprocessor.process(message.content)

        if session.state == "await_entity":
            return self.handle_entity(session, Processed)

        Understood = self.naturalUnderstanding.understand(Processed)
        missing_entities = Understood.missing_entities
        intents = Understood.intents
        intent = None

        if intents and intents[0][1] > 0.6:
            intent = intents[0][0]

            response = self.process_intent(session, Understood.entities, missing_entities, message, intent)
        
            return response

        

        
        