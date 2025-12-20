from modelos.restaurante import Restaurante
from modelos.cardapio.bebida import Bebida
from modelos.cardapio.prato import Prato

sucesso = Restaurante('sucessos','barzinho')

suco_laranja = Bebida('suco de Laranja', 5.00, 'grande')
suco_laranja.aplica_desconto()
lasanha = Prato('Lasanha de 2 queijos', 20.0, 'lasanha assada no formo')
lasanha.aplica_desconto()

sucesso.adicionar_item_cardapio(suco_laranja)
sucesso.adicionar_item_cardapio(lasanha)

def main():
    sucesso.exibir_cardapio

if __name__ == '__main__':
    main() 