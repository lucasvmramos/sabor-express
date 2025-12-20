from modelos.avaliacao import Avaliacao
from modelos.cardapio.item_cardapio import ItemCardapio

class Restaurante:
    restaurantes = []
    def __init__(self,nome, categoria):
        self._nome = nome.title()
        self._categoria = categoria
        self._ativo = False
        self._avalicao = []
        self._cardapio = []
        Restaurante.restaurantes.append(self)
    
    def __str__(self):
        return f"{self._nome} | {self._categoria}"
    
    @classmethod
    def listar_restaurantes(cls):
        print(f'{"Nome do restaurante".ljust(20)} | {"Categoria".ljust(20)} | {"Media de notas".ljust(20)} | Esta ativo?')
        for restaurante in cls.restaurantes:
            print(f"{restaurante._nome.ljust(20)} | {restaurante._categoria.ljust(20)} | {restaurante.media_avaliacoes.ljust(20)} | {restaurante.ativo}")

    @property
    def ativo(self):
        return "✅" if self._ativo else "❌"

    def alterar_estado(self):
        self._ativo = not self._ativo

    def receber_avaliacoes(self,nome, nota):
        if nota > 5:
            print('sera aceitas nota de 0 a 5')
            return 0
        avaliacao = Avaliacao(nome,nota)
        self._avalicao.append(avaliacao)

    def mostrar_avaliacoes(self):
        print(f'Avaliacoes do estabelecimento {self._nome}')
        print(f'{"-" * 50}')
        for avaliacao in self._avalicao:
            print(f'cliente: {avaliacao._cliente.ljust(15)} | nota: {avaliacao._nota}')
        print(f'{"-" * 50}')
    
    @property
    def media_avaliacoes(self):
        if not self._avalicao:
            return 'nao avaliado!'
        soma_notas = sum(avaliacao._nota for avaliacao in self._avalicao)
        quant_avaliacoes = len(self._avalicao)
        media = round(soma_notas / quant_avaliacoes,2)
        return str(media)
    
    def adicionar_item_cardapio(self,item):
        if isinstance(item,ItemCardapio):
            self._cardapio.append(item)
    
    @property
    def exibir_cardapio(self):
        print(f'Cardapio do restaurante {self._nome}\n')
        print(f'Pratos\n{"-" * 40}')
        for indice, item in enumerate(self._cardapio,start=1):
            if hasattr(item,'_descricao'):
                mensagem = f'{indice}. {item._nome.ljust(20)} | Preco: {item.preco.ljust(10)} | Descricao: {item._descricao}'
                print(mensagem)
            else:
                mensagem = f'{indice}. {item._nome.ljust(20)} | Preco: {item.preco.ljust(10)} | Tamanho: {item._tamanho}'
                print(mensagem)
        print(f'{"-" * 40}')