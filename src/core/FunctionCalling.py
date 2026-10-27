from ..tools import tools
from .Context import Context


class FunctionCalling:
    def __init__(self):
        self.tools = tools

    def call(self, function_name, context: Context):
        try:
            tool = self.tools[function_name]
            args = tool["args"]
            kwargs = {}
            for arg in args:
                if arg in context.last_entities:
                    kwargs[arg] = context.last_entities[arg]

            return tool["function"](context, **kwargs)
        
        except Exception as e:
            return f"Error: {e}"