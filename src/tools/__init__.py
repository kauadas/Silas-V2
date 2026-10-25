import os
from pathlib import Path
from importlib import import_module

__all__ = ["tools"]

tools = {}

path = Path(__file__).parent
print(path / "plugins")

for file in os.listdir(path / "plugins"):
    if file.endswith(".py") and not file.startswith("__"):
        print(file)
        file_ = import_module(f".plugins.{file[:-3]}", __name__)
        tools.update(file_.tools)
        print(tools)