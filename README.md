
# Sabor Express

Projeto de estudo que modela conceitos básicos de um sistema de restaurantes (exercício do curso Alura).

## Visão geral

Aplicação simples em Python que contém modelos para representar restaurantes e itens do cardápio. Não há dependências externas obrigatórias para os recursos atuais; o projeto é intencionalmente minimalista para aprendizagem.

## Estrutura do projeto

- `app.py` — ponto de entrada do projeto. Contém a função `main()` e o guard `if __name__ == '__main__'` para executar o script apenas quando chamado diretamente.
- `modelos/restaurante.py` — definição da classe `Restaurante` e comportamento relacionado.
- `modelos/cardapio/item_cardapio.py` — definição da classe `ItemCardapio`.

## Como executar

1. (Opcional) crie e ative um ambiente virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Rode o aplicativo:

```powershell
python app.py
```

## Classes e responsabilidades

**`Restaurante`** (arquivo: modelos/restaurante.py)

- Propósito: representar um restaurante e centralizar uma lista global de instâncias.
- Atributos principais:
	- `_nome` (str): nome do restaurante.
	- `_categoria` (str): categoria/tipo (ex: padaria, bar).
	- `_ativo` (bool): estado de atividade do restaurante (interno).
	- `restaurantes` (list): lista de todas as instâncias criadas (atributo de classe).
- Métodos/funcionalidades:
	- `__init__(self, nome, categoria)`: cria a instância e a adiciona a `Restaurante.restaurantes`.
	- `__str__(self)`: representação textual simples `"nome | categoria"`.
	- `@property ativo(self)`: getter que retorna um marcador visual (`☑` ou `☒`) em vez do booleano cru.
	- `@classmethod listar_restaurantes(cls)`: imprime a lista de restaurantes registrada (formato tabular).

Observação: `listar_restaurantes` é um método de classe para permitir que seja chamado tanto pela classe quanto por instâncias sem erro de assinatura.

**`ItemCardapio`** (arquivo: modelos/cardapio/item_cardapio.py)

- Propósito: representar um item do cardápio com nome e preço.
- Atributos principais:
	- `_nome` (str): nome do item.
	- `_preco` (float/Decimal): preço armazenado internamente.
- Métodos/funcionalidades:
	- `__init__(self, nome, preco)`: converte/ajusta o preço (ex.: `round(float(preco), 2)` ou usar `Decimal` para valores monetários).
	- `__str__(self)`: atualmente retorna apenas o nome; é comum incluir o preço formatado quando exibido.

Recomendação: para exibir sempre duas casas decimais, formate ao imprimir com `f"{valor:.2f}"` ou use `decimal.Decimal` para maior precisão.

## Boas práticas e próximos passos

- Se for trabalhar com valores monetários, troque `float` por `decimal.Decimal` e exponha uma propriedade `preco` formatada.
- Adicione testes simples para validar criação de objetos e saída de `listar_restaurantes`.
- Se o projeto crescer, adicione um `requirements.txt` e scripts de execução no `README`.

---

Arquivo(s) principais: `app.py`, `modelos/restaurante.py`, `modelos/cardapio/item_cardapio.py`.
