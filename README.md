# Conversor de Números Romanos 🏛️

Um script de linha de comando simples e interativo, escrito em Python, para converter números inteiros (de 1 a 3999) em seus equivalentes em algarismos romanos.

O projeto é estruturado com uma clara separação de responsabilidades, utilizando pacotes para tornar o código limpo, legível e de fácil manutenção.

## ✨ Funcionalidades Atuais

  * **Conversão Direta**: Converte números inteiros para o formato romano.
  * **Interface Interativa**: Guia o usuário através do processo de conversão no terminal.
  * **Validação de Entrada**: Garante que apenas números inteiros válidos no intervalo de 1 a 3999 sejam processados.
  * **Múltiplas Conversões**: Permite que o usuário realize quantas conversões desejar em uma única sessão.
  * **Código Organizado**: A lógica é separada em módulos para validação (`validate.py`) e conversão (`converter.py`).

## 🔮 Próximos Passos

O desenvolvimento deste projeto continua\! A próxima grande funcionalidade a ser implementada é:

  * **Conversão Inversa**: Adicionar a capacidade de converter algarismos romanos de volta para números inteiros.

## 📂 Estrutura do Projeto

O código está organizado da seguinte maneira para garantir a modularidade:

```
conversor-romano/
├── main.py             # Ponto de entrada da aplicação e interface com o usuário
└── package/
    ├── __init__.py     # Inicializador que define o diretório como um pacote Python
    ├── converter.py    # Contém a lógica de conversão de arábico para romano
    └── validate.py     # Contém as funções para validar as entradas do usuário
```

## 🚀 Como Usar

Para executar o programa, siga os passos abaixo:

1.  **Pré-requisito**: Certifique-se de ter o **Python 3** instalado em sua máquina.

2.  Clone ou baixe os arquivos do projeto para o seu computador.

3.  Abra um terminal e navegue até o diretório raiz do projeto.

4.  Execute o script principal com o seguinte comando:

    ```bash
    python main.py
    ```

5.  Pronto\! Agora é só seguir as instruções que aparecerão no terminal.

## 🎮 Demonstração de Uso

Veja um exemplo de como o programa funciona na prática:

```
$ python main.py
================================================================================
Calculadora de números romanos
================================================================================
Insira o 1º número que deseja converter(até 3999): 1994
********************************************************************************
O equivalente de 1994 em algarismo romano é MCMXCIV
********************************************************************************
Deseja inserir mais números? S/N s
Insira o 2º número que deseja converter(até 3999): 42
********************************************************************************
O equivalente de 42 em algarismo romano é XLII
********************************************************************************
Deseja inserir mais números? S/N n
Programa finalizado. Até a próxima!
```

## 🛠️ Tecnologias Utilizadas

  * **Python 3**