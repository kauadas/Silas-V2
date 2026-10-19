![icone](/home/kstocker/Documentos/programação/Silas V2/Icon.png)

# Silas ChatBot 

O Silas deve ser um sistema conversacional autônomo que consegue
executar funções e manter uma conversação simples, deve ser
rápido e com pouco consumo de hardware.

# Objetivos
## Pré-processamento (PP):
    Ele deve receber o texto puro e tornar ele em algo
    mais fácil de processar nos próximos passos.
    normalização, tokenização, lematização, etc.

## NLU:
    Deve ser capaz de receber uma entrada de texto 
    pré-processada junto de seu contexto e retornar uma intenção
    comunicativa principal, e características adicionais da mensagem,
    como entidades e características comunicativas que serão usadas nos
    a próximos passos.

## Contexto (CTX):
    Armazena informações, estados, e entidades passadas, 
    isso pode auxilizar o Dialogue Manager a tomar decisões,
    e também na execução de operações.

## Dialogue Manager (DM):
    Escolher como presseguir, toma a decisão final em relação a intenção,
    chamada de funções, e avaliar seus resultados, antes de no fim
    mandar para a NLG, e entrega o output final.


## Function Calling (FC):
    Executar operações e devolver resultados.


## NLG

    Ela recebe as informações disponíveis e as características
    comunicativas da mensagem, e seleciona e organiza o conteúdo
    para produzir uma resposta textual satisfátoria,
    podendo sinalizar que não consequiu gerar uma resposta adequada
    e retornar isso ao DM.