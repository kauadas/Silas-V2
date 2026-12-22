from pathlib import Path
from sys import path
path.append(str(Path(__file__).parent.parent))

from src.Agent import Agent

agent = Agent("tests/Configs.yml")

while True:
    message = input("User: ")
    if message == "!exit":
        break
    response = agent.process("0", "user", message)
    print(response)