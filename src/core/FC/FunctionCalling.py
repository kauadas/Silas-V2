from ...tools import tools


class FunctionCalling:
    def __init__(self):
        self.tools = tools

    def call(self, function_name, *args, **kwargs):
        try:
            return self.tools[function_name](*args, **kwargs)
        
        except Exception as e:
            return f"Error: {e}"