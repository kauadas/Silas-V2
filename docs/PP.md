# Pré-processamento.

O pré-processamento tem o dever de normalizar, tokenizar e lematizar os
textos que serão usados nos módulos mais internos da pipeline do Silas.

Atualmente, o pré-processamento utiliza a biblioteca Spacy para tokenizar e lematizar as palavras,
além de um vocabulário para identificar IDS.

# Estrutura

A classe PreProcessor recebe
- model_name: str --> o modelo do Spacy que será usado. (instalar conforme passo a passo do spacy.)

- vocab: Vocab (Opcional) --> O vocabulário atual. (Ler sobre o vocabulário.)


# Métodos

- ## process(text) --> ProcessedText
    Processa um texto normalizando, lematizando e indexando no vocabulário (Se disponível.)

- ## get_lemmas(text) --> list[str]
    retorna a lista de palavras lematizadas de um texto.