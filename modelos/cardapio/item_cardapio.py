from abc import ABC, abstractmethod

class ItemCardapio(ABC):
    def __init__(self,nome,preco):
        self._nome = nome
        self._preco = preco
    
    def __str__(self):
        return self._nome
    
    @property
    def preco(self):
        return f'{self._preco:.2f}'
    
    @abstractmethod
    def aplica_desconto(self):
        pass