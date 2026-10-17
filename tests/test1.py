from pathlib import Path
from sys import path
path.append(str(Path(__file__).parent.parent))

from src.core.Yaml.YamlReader import ModelData


def test1():
    model = ModelData("intents.yml")
    print(model.intents)
    


if __name__ == "__main__":
    test1()