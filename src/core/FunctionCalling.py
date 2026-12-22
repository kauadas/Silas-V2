from ..tools import tools
from .Session import Session


class FunctionCalling:
    def __init__(self):
        self.tools = tools

    def call(self, function_name, Session: Session):
        try:
            tool = self.tools[function_name]
            args = tool["args"]
            kwargs = {}
            for arg in args:
                if arg in Session.last_entities:
                    kwargs[arg] = Session.last_entities[arg]

            return tool["function"](Session, **kwargs)
        
        except Exception as e:
            print("error", e)
            return f"Error: {e}"