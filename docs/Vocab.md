# Vocabulário

A função do vocabulário é a indexação de palavras e intents,
futuramente entitys.

# Estrutura

A classe Vocab recebe
-   Intents: list[dict] --> lista de intenções.

-  PP: PreProcessor --> Pre-Processador sem vocab de preferência.

# Métodos

- ## get_index(word) --> int
    retorna o index de uma palavra.

- ## get_intent_index(intent) --> int
    retorna o index de uma intenção.