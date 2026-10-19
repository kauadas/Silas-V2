# YamlReader

Este módulo é responsável por controlar a leitura de arquivos yaml,
estes que são usados para customização do sistema.

# Classe Configs(path: str)

Está classe carrega o arquivo de configurações gerais, onde temos:
- Configs: Dict --> configurações gerais, como o modelo do spacy.
- IntentsPath: str --> Arquivo que armazena a lista de intenções, com frases de treinamento.
- EntitiesPath: str --> Lista de entidades, sem formato definido ainda.
- ResponsesPath: str --> Lista de respostas, sem formato definido ainda.

e depois instância as classes correspondentes a cada tipo de dado:

- Intents --> para intenções.
- Entities (não está presente ainda)
- Responses (não está presente ainda)

## informações armazenadas na classe

- general_configs: dict --> Configurações gerais.
- intents_path: str --> arquivo de intenções.
- entities_path: str --> arquivo de entidades.
- ResponsesPath: str --> arquivo de respostas.
- intents: Intents --> classe que armazena as intenções.

# Classe Intents(path: str)
Está classe carrega o arquivo de intenções, onde temos uma lista de dicionários.

## informações armazenadas

- intents: list[dict] --> lista de intenções.