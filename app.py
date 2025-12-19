from modelos.restaurante import Restaurante
from modelos.cardapio.bebida import Bebida
from modelos.cardapio.prato import Prato

sucesso = Restaurante('sucessos','barzinho')

suco_laranja = Bebida('suco de Laranja',5.00,'grande')
lasanha = Prato('Lasanha de 2 queijos',20.0,'lasanha assada no formo')

def main():
    print(vars(suco_laranja))

if __name__ == '__main__':
    main()